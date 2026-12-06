"""카드뉴스 '초안'을 여러 개 만들어 저장소에 보관하는 CLI (인스타에 올리지 않음).

사용 예)
    python cli_draft.py --keywords "경제:2,AI:2,수도권 청약:3,부동산 분양:2,KBO:1"

만들어진 초안은 저장소 첫 화면(README.md)에서 카드 사진과 캡션으로 확인할 수 있고,
cli_publish.py 로 원하는 번호만 골라 발행한다.
"""

from __future__ import annotations

import argparse
import base64
import os
import sys
import traceback
from io import BytesIO
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from PIL import Image

from services.card_renderer import render_panel_png
from services.draft_store import (
    clear_pending,
    now_kst,
    repo_root,
    save_draft,
    write_drafts_md,
)
from services.gemini_studio import (
    InsufficientFactsError,
    generate_panel_image_base64,
    generate_reels_script,
    generate_storyboard,
)
from services.news_collector import collect_article_bundle, fetch_google_news
from services.photo_finder import attach_images

MIN_ARTICLE_CHARS = 600
DEFAULT_KEYWORDS = "경제:2,AI:2,수도권 청약:3,부동산 분양:2,KBO:1"


def parse_keywords(spec: str) -> list[tuple[str, int]]:
    """'경제:2,AI:2' → [('경제', 2), ('AI', 2)]"""
    pairs: list[tuple[str, int]] = []
    for chunk in (spec or "").split(","):
        chunk = chunk.strip()
        if not chunk:
            continue
        if ":" in chunk:
            name, _, count = chunk.rpartition(":")
            try:
                pairs.append((name.strip(), max(1, int(count))))
                continue
            except ValueError:
                pass
        pairs.append((chunk, 1))
    return pairs


def make_one_draft(
    number: int,
    keyword: str,
    candidates: list[dict[str, Any]],
    used_links: set[str],
    panel_count: int,
    root: Path,
    date_dir: str,
) -> dict[str, Any] | None:
    """후보 기사들을 차례로 시도해 초안 1개를 만든다. 실패하면 None."""
    for item in candidates:
        link = (item.get("link") or "").split("?")[0]
        if not link or link in used_links:
            continue
        used_links.add(link)

        bundle = collect_article_bundle(
            title=item["title"],
            summary=item.get("summary", ""),
            link=item.get("link", ""),
            source=item.get("source", ""),
            published=item.get("published", ""),
        )
        if bundle["total_chars"] < MIN_ARTICLE_CHARS:
            print(f"      본문 {bundle['total_chars']}자로 짧음 → 다음 기사", flush=True)
            continue

        try:
            data = generate_storyboard(
                news_title=item["title"],
                news_summary=item.get("summary", ""),
                panel_count=panel_count,
                article_text=bundle["text"],
            )
        except InsufficientFactsError as exc:
            print(f"      {exc} → 다음 기사", flush=True)
            continue

        panels = data.get("storyboard", [])
        credits = attach_images(panels, generate_panel_image_base64)

        img_dir = root / "cards" / date_dir
        img_dir.mkdir(parents=True, exist_ok=True)
        image_paths: list[str] = []
        for panel in panels:
            idx = int(panel.get("panel_number", len(image_paths) + 1))
            rel = f"cards/{date_dir}/draft{number:02d}_{idx:02d}.png"
            render_panel_png(
                panel=panel,
                series_title=data.get("series_title", item["title"][:18]),
                total_panels=len(panels),
                image_data_url=panel.get("image_data_url"),
                output_path=root / rel,
            )
            image_paths.append(rel)

        hashtags = " ".join(data.get("hashtags", []))
        caption = data.get("caption", "")
        if credits:
            caption = caption + "\n" + "\n".join(f"📷 {c}" for c in credits)
        caption = f"{caption}\n\n{hashtags}".strip()

        # 릴스 배경: 카드에 쓴 실제 사진(있으면)을 9:16 배경으로 같이 저장한다
        reels_bg: list[str] = []
        for idx, panel in enumerate(panels[:3], start=1):
            data_url = panel.get("image_data_url") or ""
            if "base64," not in data_url:
                continue
            try:
                raw = base64.b64decode(data_url.split("base64,", 1)[1])
                rel_bg = f"cards/{date_dir}/draft{number:02d}_bg{idx}.jpg"
                Image.open(BytesIO(raw)).convert("RGB").save(root / rel_bg, quality=88)
                reels_bg.append(rel_bg)
            except Exception:
                continue

        # 릴스 대본 (2줄 헤드라인 + 4~5문장 나레이션·자막·표정). 실패해도 초안은 만든다
        reels = None
        if os.getenv("REELS_SCRIPT", "1").strip().lower() not in ("0", "false", "no"):
            try:
                reels = generate_reels_script(
                    item["title"], panels, data.get("facts"), log=lambda m: print("      " + m, flush=True)
                )
            except Exception as exc:
                print(f"      릴스 대본 실패: {str(exc)[:80]}", flush=True)
        if reels:
            reels["backgrounds"] = reels_bg
            # 출처는 AI가 지어내지 않게 기사 출처로 고정한다
            reels["credit"] = f"자료: {item.get('source', '')}".strip()[:40]

        warnings = list(data.get("quality_warnings", []))
        if reels and reels.get("warning"):
            warnings.append(reels["warning"])

        from services.draft_store import raw_url

        return {
            "number": number,
            "keyword": keyword,
            "title": item["title"],
            "source": item.get("source", ""),
            "link": item.get("link", ""),
            "series_title": data.get("series_title", ""),
            "used_model": data.get("used_model", ""),
            "article_count": data.get("article_count", len(bundle["articles"])),
            "article_chars": bundle["total_chars"],
            "warnings": warnings,
            "card_titles": [p.get("headline", "") for p in panels],
            "caption": caption,
            "reels": reels,
            "alt_texts": [
                f"{p.get('headline', '')}. {' / '.join(p.get('points') or [])}".strip() for p in panels
            ],
            "image_paths": image_paths,
            "image_urls": [raw_url(root, p) for p in image_paths],
            "created_at": now_kst().isoformat(timespec="seconds"),
        }
    return None


def run(keywords_spec: str, panel_count: int, keep_old: bool) -> int:
    load_dotenv()
    root = repo_root()
    date_dir = now_kst().strftime("%Y%m%d")
    pairs = parse_keywords(keywords_spec)
    total_wanted = sum(c for _, c in pairs)
    print(f"[초안] 저장소: {root} · 목표 {total_wanted}개 ({keywords_spec})", flush=True)

    if not keep_old:
        removed = clear_pending(root)
        if removed:
            print(f"[초안] 이전 초안 {removed}개를 지웠습니다", flush=True)

    used_links: set[str] = set()
    number = 0
    made = 0
    for keyword, count in pairs:
        print(f"\n[{keyword}] 뉴스 수집 중...", flush=True)
        try:
            news = fetch_google_news([keyword], limit_per_keyword=count * 4 + 4, fallback_to_demo=False)
        except Exception as exc:
            print(f"  뉴스 수집 실패: {exc}", flush=True)
            continue
        print(f"  {len(news)}건 수집", flush=True)

        pool = list(news)
        for _ in range(count):
            number += 1
            print(f"  [{number}] 초안 만드는 중...", flush=True)
            try:
                draft = make_one_draft(number, keyword, pool, used_links, panel_count, root, date_dir)
            except Exception:
                traceback.print_exc()
                draft = None
            if draft is None:
                print(f"  [{number}] 쓸 만한 기사를 찾지 못해 건너뜁니다", flush=True)
                number -= 1
                break
            save_draft(root, draft)
            made += 1
            warn = len(draft["warnings"])
            print(
                f"  [{number}] 완료: {draft['series_title']} "
                f"({draft['used_model']}{', 경고 ' + str(warn) + '건' if warn else ''})",
                flush=True,
            )
            pool = [p for p in pool if (p.get("link") or "").split("?")[0] not in used_links]

    out = write_drafts_md(root)
    print(f"\n[초안] {made}/{total_wanted}개 완성 → {out.name} 에서 확인하세요", flush=True)
    return 0 if made else 2


def main() -> None:
    parser = argparse.ArgumentParser(description="메타아재 카드뉴스 초안 만들기")
    parser.add_argument(
        "--keywords",
        type=str,
        default=os.getenv("DRAFT_KEYWORDS", DEFAULT_KEYWORDS),
        help="'키워드:개수' 를 쉼표로 (예: 경제:2,AI:2,수도권 청약:3)",
    )
    parser.add_argument("--panels", type=int, choices=[4, 5, 6], default=5, help="카드 수")
    parser.add_argument("--keep-old", action="store_true", help="이전 초안을 지우지 않고 추가")
    args = parser.parse_args()
    sys.exit(run(args.keywords, args.panels, args.keep_old))


if __name__ == "__main__":
    main()
