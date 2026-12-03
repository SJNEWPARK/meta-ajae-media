"""골라 놓은 초안을 인스타그램에 발행하는 CLI.

사용 예)
    python cli_publish.py --numbers 1,3,7
    python cli_publish.py --numbers all
"""

from __future__ import annotations

import argparse
import sys
import time

from dotenv import load_dotenv

from services.draft_store import load_pending, move_to_published, repo_root, write_drafts_md
from services.instagram_publisher import InstagramPublisher, PublishBlocked

# 짧은 시간에 여러 개를 올리면 인스타가 스팸으로 보고 게시를 막는다 → 3분 간격
WAIT_BETWEEN_POSTS_SEC = 180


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


def run(numbers_spec: str) -> int:
    load_dotenv()
    root = repo_root()
    drafts = load_pending(root)
    if not drafts:
        print("[발행] 기다리는 초안이 없습니다. 먼저 '카드뉴스 초안 만들기'를 실행하세요.", flush=True)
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
    if len(targets) > 3:
        print("[발행] ※ 한 번에 4개 이상 올리면 인스타가 게시를 막을 수 있어요 (하루 2~3개 권장)", flush=True)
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
            move_to_published(root, draft, media_id)
            ok += 1
            note = f" ({result['note']})" if result.get("note") else ""
            print(f"[{num}] 발행 완료! Media ID: {media_id}{note}", flush=True)
        except PublishBlocked as exc:
            fail += 1
            print(f"[{num}] 발행 실패: {exc}", flush=True)
            rest = targets[i + 1:]
            if rest:
                print(f"[발행] 인스타가 막은 상태라 {', '.join(map(str, rest))}번은 시도하지 않고 멈췄어요.", flush=True)
            break
        except Exception as exc:
            fail += 1
            print(f"[{num}] 발행 실패: {exc}", flush=True)
        if i < len(targets) - 1:
            print(f"[발행] 다음 게시물은 {WAIT_BETWEEN_POSTS_SEC // 60}분 뒤에 올려요...", flush=True)
            time.sleep(WAIT_BETWEEN_POSTS_SEC)

    write_drafts_md(root)
    print(f"\n[발행] 성공 {ok}개 / 실패 {fail}개", flush=True)
    return 0 if fail == 0 else 1


def main() -> None:
    parser = argparse.ArgumentParser(description="초안을 골라 인스타그램에 발행")
    parser.add_argument("--numbers", type=str, required=True, help="예: 1,3,7 / 1-5 / all")
    args = parser.parse_args()
    sys.exit(run(args.numbers))


if __name__ == "__main__":
    main()
