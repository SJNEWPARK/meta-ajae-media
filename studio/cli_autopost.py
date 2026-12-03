"""매일 정해진 시간에 무인으로 실행하는 CLI 자동 발행 스크립트 (표지 1 + 요약 N, 메타아재 단독).

v1.3 변경
- RSS 요약 한두 줄만 넣던 것을 기사 본문 + 같은 사건 다른 매체 기사까지 모아서 넣는다.
- 품질 게이트: 아래 경우엔 인스타에 올리지 않고 PNG만 저장한 뒤 종료 코드 2로 끝낸다.
  · 기사 팩트 부족으로 원고를 못 만든 경우 (다음 순위 뉴스로 최대 3건까지 재시도)
  · Gemini 대신 대체 모델이 쓴 경우
  · 품질 검사에서 남은 문제가 3건 이상인 경우
  --force 를 붙이면 게이트를 무시하고 올린다.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv

from services.card_renderer import render_panel_png
from services.gemini_studio import InsufficientFactsError, generate_panel_image_base64, generate_storyboard
from services.image_host import upload_image_file
from services.instagram_publisher import InstagramPublisher
from services.news_collector import collect_article_bundle, fetch_google_news
from services.photo_finder import attach_images

MAX_WARNINGS_TO_PUBLISH = 2
DAILY_SAFE_MAX = 5  # 최근 24시간 동안 이 계정에 API로 올린 수가 이만큼이면 올리지 않음
MIN_ARTICLE_CHARS = 600


def run_pipeline(keyword: str, panel_count: int = 5, dry_run: bool = False, force: bool = False) -> int:
    load_dotenv()

    print(f"[1/5] 뉴스 수집 중... (키워드: {keyword})")
    news_items = fetch_google_news([keyword], limit_per_keyword=5, fallback_to_demo=False)
    if not news_items:
        print("[중단] 뉴스를 찾지 못했습니다.")
        return 2

    storyboard_data = None
    top_news = None
    bundle = None
    for candidate in news_items[:3]:
        print(f"      후보 기사: {candidate['title']} ({candidate['source']})")
        bundle = collect_article_bundle(
            title=candidate["title"],
            summary=candidate.get("summary", ""),
            link=candidate.get("link", ""),
            source=candidate.get("source", ""),
            published=candidate.get("published", ""),
        )
        print(f"      → 기사 {len(bundle['articles'])}건, 본문 {bundle['total_chars']}자 확보")
        if bundle["total_chars"] < MIN_ARTICLE_CHARS and not force:
            print("      → 본문이 너무 짧아 다음 기사로 넘어갑니다.")
            continue

        print(f"[2/5] {panel_count}장 원고 생성 + 품질 검사 중...")
        try:
            storyboard_data = generate_storyboard(
                news_title=candidate["title"],
                news_summary=candidate.get("summary", ""),
                panel_count=panel_count,
                article_text=bundle["text"],
            )
            top_news = candidate
            break
        except InsufficientFactsError as exc:
            print(f"      → {exc} 다음 기사로 넘어갑니다.")

    if storyboard_data is None or top_news is None:
        print("[중단] 팩트가 충분한 기사를 찾지 못해 발행하지 않았습니다.")
        return 2

    mode = storyboard_data.get("mode")
    warnings = storyboard_data.get("quality_warnings", [])
    print(f"      작성 모델: {storyboard_data.get('used_model')} ({mode})")
    for w in warnings:
        print(f"      [품질 경고] {w}")

    panels = storyboard_data.get("storyboard", [])
    series_title = storyboard_data.get("series_title", top_news["title"][:18])
    hashtags = " ".join(storyboard_data.get("hashtags", []))
    caption = f"{storyboard_data.get('caption', '')}\n\n{hashtags}".strip()

    out_dir = Path("output_cards") / datetime.now().strftime("cli_%Y%m%d_%H%M%S")
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"[3/5] 카드 사진(실제 사진 우선 → AI) 준비 및 1080x1080 합성 중... (출력: {out_dir})")
    credits = attach_images(panels, generate_panel_image_base64)
    if credits:
        caption = caption.replace(hashtags, "").strip()
        caption = f"{caption}\n" + "\n".join(f"📷 {c}" for c in credits) + f"\n\n{hashtags}"
    rendered_paths: list[Path] = []
    alt_texts: list[str] = []
    for panel in panels:
        idx = int(panel.get("panel_number", len(rendered_paths) + 1))
        img_data_url = panel.get("image_data_url")
        source = {"wikimedia": "실제 사진", "ai": "AI 사진"}.get(panel.get("image_source", ""), "기본 배경")
        print(f"      {idx}번 카드: {source} {panel.get('image_credit', '')}".rstrip())
        if panel.get("image_error"):
            print(f"      [경고] {idx}번 카드 이미지 생성 실패(기본 배경 사용): {panel['image_error']}")

        out_file = out_dir / f"card_{idx:02d}.png"
        render_panel_png(
            panel=panel,
            series_title=series_title,
            total_panels=len(panels),
            image_data_url=img_data_url,
            output_path=out_file,
        )
        rendered_paths.append(out_file)
        points = " / ".join(panel.get("points") or [])
        alt_texts.append(f"{panel.get('headline', '')}. {points}".strip())
        print(f"      저장 완료: {out_file}")
    (out_dir / "caption.txt").write_text(caption, encoding="utf-8")

    if dry_run:
        print("[완료] --dry-run 모드이므로 인스타그램 업로드는 건너뛰었습니다.")
        print(f"캡션 미리보기:\n{caption}")
        return 0

    # 품질 게이트: 부실한 결과는 자동으로 올리지 않는다
    gate_reasons = []
    if mode != "gemini":
        gate_reasons.append(f"Gemini 대신 '{storyboard_data.get('used_model')}'이(가) 작성함")
    if len(warnings) > MAX_WARNINGS_TO_PUBLISH:
        gate_reasons.append(f"품질 경고 {len(warnings)}건")
    if gate_reasons and not force:
        print("[보류] 자동 발행하지 않았습니다: " + ", ".join(gate_reasons))
        print(f"       {out_dir} 의 PNG와 caption.txt를 확인한 뒤 직접 올리거나 --force로 다시 실행하세요.")
        return 2

    # 인스타 스팸 방지 제한: 최근 24시간에 이미 많이 올렸으면 이번에는 올리지 않는다
    publisher = InstagramPublisher()
    try:
        row = (publisher.check_publishing_limit().get("data") or [{}])[0]
        used = int(row.get("quota_usage") or 0)
        if used >= DAILY_SAFE_MAX:
            print(
                f"[보류] 최근 24시간에 이미 {used}개를 올려서, 인스타가 막지 않도록 이번에는 올리지 않았습니다. "
                "몇 시간 뒤나 내일 다시 실행하세요."
            )
            return 2
    except Exception:
        pass

    print("[4/5] 완성된 PNG를 무료 이미지 호스팅에 업로드 중...")
    public_urls = [upload_image_file(p) for p in rendered_paths]

    print("[5/5] Instagram API 캐러셀 발행 중...")
    result = publisher.publish_carousel(
        image_urls=public_urls,
        caption=caption,
        alt_texts=alt_texts,
    )
    print(f"[성공] 인스타그램 캐러셀 발행 완료! Media ID: {result.get('published_media_id')}")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description="메타아재 카드뉴스 자동 발행 CLI")
    parser.add_argument(
        "--keyword",
        type=str,
        default=os.getenv("DEFAULT_KEYWORDS", "경제").split(",")[0].strip(),
        help="수집할 뉴스 키워드",
    )
    parser.add_argument(
        "--panels",
        type=int,
        choices=[4, 5, 6],
        default=5,
        help="생성할 총 카드 수 (기본 5장: 표지1+요약4)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="인스타그램에 올리지 않고 로컬 PNG만 생성",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="품질 게이트(본문 부족·대체 모델·경고 다수)를 무시하고 발행",
    )
    args = parser.parse_args()
    sys.exit(run_pipeline(keyword=args.keyword, panel_count=args.panels, dry_run=args.dry_run, force=args.force))


if __name__ == "__main__":
    main()
