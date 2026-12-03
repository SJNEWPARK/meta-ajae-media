"""인스타 연결 상태와 '어느 계정에 올라갔는지'를 확인하는 CLI."""

from __future__ import annotations

import sys

from dotenv import load_dotenv

from services.instagram_publisher import InstagramPublisher


def main() -> None:
    load_dotenv()
    pub = InstagramPublisher()
    try:
        info = pub.check_connection()
    except Exception as exc:
        print(f"[실패] 인스타 연결 확인 실패: {exc}")
        sys.exit(1)

    print("=" * 56)
    print("  인스타그램 연결 확인")
    print("=" * 56)
    print(f"토큰 종류   : {info.get('token_type')}")
    print(f"API 주소    : {info.get('api_base')}")
    print(f"올리는 계정 : @{info.get('username') or '(이름 확인 불가)'}  (계정 ID {info.get('ig_user_id')})")

    try:
        accounts = pub.list_accounts()
        if len(accounts) > 1:
            print("\n[주의] 이 토큰에 연결된 인스타 계정이 여러 개입니다:")
            for a in accounts:
                mark = " ← 지금 올리는 계정" if a["id"] == info.get("ig_user_id") else ""
                print(f"  - @{a['username']} (ID {a['id']}, 페이지: {a['page']}){mark}")
            print("  다른 계정에 올리려면 Secrets 의 IG_USER_ID 에 그 계정 ID를 넣으세요.")
    except Exception as exc:
        print(f"\n[안내] 계정 목록은 확인하지 못했습니다: {exc}")

    try:
        limit = pub.check_publishing_limit()
        quota = (limit.get("data") or [{}])[0]
        if quota:
            print(f"\n오늘 발행 수 : {quota.get('quota_usage', '?')} / {quota.get('config', {}).get('quota_total', 25)}")
    except Exception:
        pass

    try:
        media = pub.recent_media(6)
    except Exception as exc:
        print(f"\n[안내] 최근 게시물은 확인하지 못했습니다: {exc}")
        return

    print(f"\n이 계정의 최근 게시물 {len(media)}개")
    print("-" * 56)
    if not media:
        print("(이 계정에는 올라간 게시물이 없습니다)")
    for m in media:
        first_line = str(m.get("caption") or "").splitlines()[0][:34]
        print(f"- {m.get('timestamp', '')[:16]} [{m.get('media_type', '')}] {first_line}")
        print(f"  {m.get('permalink', '')}")


if __name__ == "__main__":
    main()
