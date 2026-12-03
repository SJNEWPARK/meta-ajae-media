"""골라 놓은 초안을 인스타그램에 발행하는 CLI.

사용 예)
    python cli_publish.py --numbers 1,3,7
    python cli_publish.py --numbers all
    python cli_publish.py --queue housing --numbers 2   # 청약 공고 카드(HOUSING.md)
"""

from __future__ import annotations

import argparse
import sys
import time

from dotenv import load_dotenv

from services.draft_store import load_pending, move_to_published, repo_root, write_drafts_md
from services.instagram_publisher import InstagramPublisher

WAIT_BETWEEN_POSTS_SEC = 40


def parse_numbers(spec: str, available: list[int]) -> list[int]:
    spec = (spec or "").strip().lower()
    if spec in ("all", "전체", "*"):
        return available
    picked: list[int] = []
    for chunk in spec.replace(" ", "").split(","):
        if not chunk:
            continue
        if "-" in chunk:  # 1-3 같은 범위
            start, _, end = chunk.partition("-")
            try:
                picked.extend(range(int(start), int(end) + 1))
            except ValueError:
                continue
            continue
        try:
            picked.append(int(chunk))
        except ValueError:
            continue
    return [n for n in dict.fromkeys(picked) if n in available]


def _rewrite_list(root, queue: str) -> None:
    if queue == "housing":
        from housing.store import write_housing_md

        write_housing_md(root)
    else:
        write_drafts_md(root)


def run(numbers_spec: str, queue: str = "news") -> int:
    load_dotenv()
    root = repo_root()
    drafts = load_pending(root, queue)
    if not drafts:
        where = "청약 공고 카드 만들기" if queue == "housing" else "카드뉴스 초안 만들기"
        print(f"[발행] 기다리는 초안이 없습니다. 먼저 '{where}'를 실행하세요.", flush=True)
        return 2

    available = [d["number"] for d in drafts]
    targets = parse_numbers(numbers_spec, available)
    if not targets:
        print(
            f"[발행] 올릴 번호를 찾지 못했습니다. 지금 있는 번호: {', '.join(map(str, available))}",
            flush=True,
        )
        return 2

    print(f"[발행] 대상 {len(targets)}개: {', '.join(map(str, targets))}", flush=True)
    publisher = InstagramPublisher()
    try:
        info = publisher.check_connection()
        print(f"[발행] 인스타 계정: @{info.get('username') or '(확인 불가)'} (ID {info.get('ig_user_id')})", flush=True)
    except Exception as exc:
        print(f"[발행] 인스타 연결 확인 실패: {exc}", flush=True)
        return 1

    by_number = {d["number"]: d for d in drafts}
    ok, fail = 0, 0
    for i, num in enumerate(targets):
        draft = by_number[num]
        print(f"\n[{num}] {draft.get('series_title')} 발행 중...", flush=True)
        try:
            result = publisher.publish_carousel(
                image_urls=draft["image_urls"],
                caption=draft["caption"],
                alt_texts=draft.get("alt_texts"),
            )
            media_id = str(result.get("published_media_id", ""))
            move_to_published(root, draft, media_id, queue)
            ok += 1
            print(f"[{num}] 발행 완료! Media ID: {media_id}", flush=True)
        except Exception as exc:
            fail += 1
            print(f"[{num}] 발행 실패: {exc}", flush=True)
        if i < len(targets) - 1:
            time.sleep(WAIT_BETWEEN_POSTS_SEC)

    _rewrite_list(root, queue)
    print(f"\n[발행] 성공 {ok}개 / 실패 {fail}개", flush=True)
    return 0 if fail == 0 else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="초안을 골라 인스타그램에 발행")
    parser.add_argument("--numbers", type=str, required=True, help="예: 1,3,7 / 1-5 / all")
    parser.add_argument("--queue", type=str, default="news", choices=["news", "housing"],
                        help="news=뉴스 초안(DRAFTS.md) / housing=청약 공고 카드(HOUSING.md)")
    args = parser.parse_args()
    sys.exit(run(args.numbers, args.queue))


if __name__ == "__main__":
    main()
