"""골라 놓은 초안을 인스타그램에 발행하는 CLI.

사용 예)
    python cli_publish.py --numbers 1
    python cli_publish.py --numbers 1,3     (한 번에 2개까지)
    python cli_publish.py --numbers 확인     (올리지 않고 토큰만 확인)
"""

from __future__ import annotations

import argparse
import sys
import time

from dotenv import load_dotenv

from services.draft_store import load_pending, move_to_published, repo_root, write_drafts_md
from services.instagram_publisher import InstagramPublisher, PublishBlocked

# 인스타 스팸 방지 제한을 피하기 위한 안전 규칙 (청약 저장소와 같음)
MAX_PER_RUN = 2               # 한 번 실행에 최대 2개
WAIT_BETWEEN_POSTS_SEC = 300  # 2개를 올릴 때 사이 5분
DAILY_SAFE_MAX = 5            # 최근 24시간 동안 이 계정에 API로 올린 수(청약 포함)가 이만큼이면 멈춤
CHECK_WORDS = ("확인", "check", "0")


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


def recent_post_count(publisher: InstagramPublisher) -> int | None:
    """최근 24시간 동안 이 인스타 계정에 API로 올린 게시물 수 (모르면 None)."""
    try:
        row = (publisher.check_publishing_limit().get("data") or [{}])[0]
        return int(row.get("quota_usage") or 0)
    except Exception:
        return None


def check_only() -> int:
    """아무것도 올리지 않고 토큰·계정·최근 올린 개수만 확인한다."""
    publisher = InstagramPublisher()
    try:
        info = publisher.check_connection()
        # 실제로 Meta에 한 번 물어봐서 토큰이 살아 있는지 확인한다
        info["username"] = publisher._get(info["ig_user_id"], {"fields": "username"}).get("username", "")
    except Exception as exc:
        print(f"[확인] 인스타 연결 실패: {exc}", flush=True)
        return 1
    print(f"[확인] 토큰 정상 ✅  인스타 계정: @{info.get('username') or '(확인 불가)'} (ID {info.get('ig_user_id')})", flush=True)
    used = recent_post_count(publisher)
    if used is None:
        print("[확인] 최근 올린 개수는 확인하지 못했어요.", flush=True)
    else:
        print(f"[확인] 최근 24시간 API로 올린 게시물(청약 포함): {used}개 / 안전 기준 {DAILY_SAFE_MAX}개", flush=True)
    print("[확인] 아무것도 올리지 않았어요. 올리려면 번호(예: 1)를 넣고 다시 실행하세요.", flush=True)
    return 0


def run(numbers_spec: str, media: str = "carousel") -> int:
    load_dotenv()
    if (numbers_spec or "").strip().lower() in CHECK_WORDS:
        return check_only()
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

    if len(targets) > MAX_PER_RUN:
        skipped = targets[MAX_PER_RUN:]
        targets = targets[:MAX_PER_RUN]
        print(
            f"[발행] ※ 인스타가 막지 않도록 한 번에 {MAX_PER_RUN}개까지만 올려요. "
            f"이번에는 {', '.join(map(str, targets))}번만 올리고, {', '.join(map(str, skipped))}번은 나중에 올려 주세요.",
            flush=True,
        )

    print(f"[발행] 대상 {len(targets)}개: {', '.join(map(str, targets))}", flush=True)
    publisher = InstagramPublisher()
    try:
        info = publisher.check_connection()
        print(f"[발행] 인스타 계정: @{info.get('username') or '(확인 불가)'} (ID {info.get('ig_user_id')})", flush=True)
    except Exception as exc:
        print(f"[발행] 인스타 연결 확인 실패: {exc}", flush=True)
        return 1

    used = recent_post_count(publisher)
    if used is not None:
        print(f"[발행] 최근 24시간 이 계정에 API로 올린 게시물(청약 포함): {used}개", flush=True)
        if used >= DAILY_SAFE_MAX:
            print(
                f"[발행] 최근 24시간에 이미 {used}개를 올렸어요. 인스타가 막지 않도록 지금은 멈출게요. "
                "몇 시간 뒤나 내일 다시 실행해 주세요.",
                flush=True,
            )
            return 1
        if used + len(targets) > DAILY_SAFE_MAX:
            targets = targets[: max(DAILY_SAFE_MAX - used, 1)]
            print(f"[발행] 하루 안전 개수를 넘지 않도록 {', '.join(map(str, targets))}번만 올려요.", flush=True)

    by_number = {d["number"]: d for d in drafts}
    ok, fail = 0, 0
    for i, num in enumerate(targets):
        draft = by_number[num]
        kind = "릴스" if media == "reels" else "카드뉴스"
        print(f"\n[{num}] {draft.get('series_title')} {kind} 발행 중...", flush=True)
        try:
            if media == "reels":
                reels = draft.get("reels") or {}
                video_url = reels.get("video_url") or ""
                if not video_url:
                    raise RuntimeError("릴스 영상이 없습니다. 먼저 '릴스 만들기'를 실행하세요.")
                result = publisher.publish_reels(
                    video_url=video_url,
                    caption=draft["caption"],
                    cover_url=reels.get("cover_url") or "",
                )
            else:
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
    parser.add_argument("--numbers", type=str, required=True, help="예: 1 / 1,3 / 확인")
    parser.add_argument("--media", type=str, default="carousel", choices=["carousel", "reels"],
                        help="carousel=카드 4~6장 / reels=9:16 릴스 영상")
    args = parser.parse_args()
    sys.exit(run(args.numbers, args.media))


if __name__ == "__main__":
    main()
