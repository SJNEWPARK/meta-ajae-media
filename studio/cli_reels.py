"""고른 초안을 릴스(9:16 MP4)로 만드는 CLI. 인스타에는 올리지 않는다.

사용 예)
    python cli_reels.py --numbers 1          # 1번 초안 릴스 1개
    python cli_reels.py --numbers 1,3        # 여러 개 (한 번에 3개 권장)
    python cli_reels.py                      # 기다리는 초안 중 앞 3개
    python cli_reels.py --numbers 1 --preview   # 음성 없이 화면만 확인 (PNG)
    python cli_reels.py --numbers 1 --script-only   # 대본 JSON만 확인

만들어진 영상은 reels/<날짜>/draftNN.mp4 이고, 초안 JSON에 주소가 기록돼
cli_publish.py --media reels 로 인스타 릴스에 올릴 수 있다.
"""

from __future__ import annotations

import argparse
import json
import sys
import time

from dotenv import load_dotenv

from services.draft_store import load_pending, now_kst, raw_url, repo_root, save_draft, write_drafts_md
from services.reels_renderer import _shorten, normalize_script, render_preview, render_reels

MAX_PER_RUN = 3
CHECK_WORDS = ("확인", "check", "0")


def parse_numbers(spec: str, available: list[int]) -> list[int]:
    spec = (spec or "").strip().lower()
    if spec in ("all", "전체", "*"):
        return available
    picked: list[int] = []
    for chunk in spec.replace(" ", "").split(","):
        if not chunk:
            continue
        if "-" in chunk:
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


def _fallback_from_draft(draft: dict) -> dict:
    """초안에 대본이 없을 때 카드 제목·설명만으로 임시 대본을 만든다."""
    titles = [t for t in (draft.get("card_titles") or []) if t]
    alts = [a for a in (draft.get("alt_texts") or []) if a]
    headline = [(draft.get("series_title") or draft.get("title") or "오늘의 소식")[:18]]
    tail = f"{draft.get('keyword') or '오늘'} 뉴스 · {len(titles) or 5}장 요약"
    if len(headline[0]) + len(tail) <= 34:
        headline.append(tail[:20])
    sentences = []
    emotions = ["surprised", "thinking", "serious", "angry", "worried"]
    for i, alt in enumerate((alts or titles)[:5]):
        head, _, rest = alt.partition(". ")
        points = [p.strip() for p in rest.split(" / ") if p.strip()]
        if not points:
            text = f"{head} 소식입니다."
        elif len(points) == 1:
            text = f"{head}. {points[0].rstrip('. ')}."
        else:
            text = f"{head}. {points[0].rstrip('. ')}."
            if len(text) + len(points[1]) <= 52:
                text = f"{head}. {points[0].rstrip('. ')}. {points[1].rstrip('. ')}."
        sentences.append({"text": _shorten(text, 70),
                          "caption": [_shorten(head, 18)] + ([_shorten(points[0], 18)] if points else []),
                          "emotion": emotions[min(i, 4)], "badge": _shorten(head, 14)})
    return {"headline": headline, "sentences": sentences, "source": "fallback",
            "warning": "대본이 없어 카드 내용으로 임시 대본을 만들었습니다. 문장을 확인해 주세요."}


def main() -> None:
    parser = argparse.ArgumentParser(description="초안을 릴스(9:16 MP4)로 만들기")
    parser.add_argument("--numbers", type=str, default="", help="예: 1 / 1,3 / all (비우면 앞 3개)")
    parser.add_argument("--preview", action="store_true", help="음성 없이 화면 PNG만 만들기")
    parser.add_argument("--script-only", action="store_true", help="대본 JSON만 출력")
    args = parser.parse_args()

    load_dotenv()
    root = repo_root()
    drafts = load_pending(root)
    if not drafts:
        print("[릴스] 기다리는 초안이 없습니다. 먼저 '카드뉴스 초안 만들기'를 실행하세요.", flush=True)
        sys.exit(2)

    available = [d["number"] for d in drafts]
    if not (args.numbers or "").strip():
        targets = available[:MAX_PER_RUN]
    else:
        targets = parse_numbers(args.numbers, available)
    if not targets:
        print(f"[릴스] 번호를 찾지 못했습니다. 지금 있는 번호: {', '.join(map(str, available))}", flush=True)
        sys.exit(2)
    if len(targets) > MAX_PER_RUN and not (args.preview or args.script_only):
        print(f"[릴스] 한 번에 {MAX_PER_RUN}개까지만 만듭니다. 이번엔 {', '.join(map(str, targets[:MAX_PER_RUN]))}번.", flush=True)
        targets = targets[:MAX_PER_RUN]

    by_number = {d["number"]: d for d in drafts}
    date_dir = now_kst().strftime("%Y%m%d")
    made, failed = 0, 0
    for num in targets:
        draft = by_number[num]
        script = draft.get("reels") if isinstance(draft.get("reels"), dict) else None
        if not script or not script.get("sentences"):
            script = _fallback_from_draft(draft)
            draft["reels"] = script
        if not script.get("backgrounds"):
            # 카드에 쓴 사진이 없으면 카드 이미지를 배경으로 쓴다 (카드는 화면 가운데에 선명하게, 뒤에만 흐리게)
            script["backgrounds"] = [p for p in (draft.get("image_paths") or [])[:3] if p]
            script.setdefault("background_blur", 26)
        if args.script_only:
            print(json.dumps(script, ensure_ascii=False, indent=2), flush=True)
            continue
        script = normalize_script(script, draft.get("series_title") or draft.get("title") or "")
        if not script.get("credit"):
            script["credit"] = ""

        out_dir = root / "reels" / date_dir
        mp4 = out_dir / f"draft{num:02d}.mp4"
        cover = out_dir / f"draft{num:02d}_cover.jpg"
        print(f"\n[{num}] {draft.get('series_title')} · {len(script['sentences'])}문장", flush=True)
        try:
            if args.preview:
                paths = render_preview(script, out_dir / f"preview{num:02d}", root=root)
                print(f"[{num}] 화면 {len(paths)}장 → {paths[0].parent}", flush=True)
                continue
            t0 = time.time()
            info = render_reels(script, mp4, cover, root=root, log=lambda m: print("  " + m, flush=True))
            reels = dict(draft.get("reels") or {})
            reels.update({
                "video_path": f"reels/{date_dir}/draft{num:02d}.mp4",
                "video_url": raw_url(root, f"reels/{date_dir}/draft{num:02d}.mp4"),
                "cover_path": f"reels/{date_dir}/draft{num:02d}_cover.jpg",
                "cover_url": raw_url(root, f"reels/{date_dir}/draft{num:02d}_cover.jpg"),
                "duration": info["duration"],
                "rendered_at": now_kst().isoformat(timespec="seconds"),
            })
            draft["reels"] = reels
            save_draft(root, draft)
            made += 1
            print(f"[{num}] 완료: {info['duration']}초 · {mp4.name} ({time.time() - t0:.0f}초 걸림)", flush=True)
            if info["duration"] > 40:
                print(f"[{num}] ※ {info['duration']}초로 깁니다. 릴스는 20~30초가 가장 잘 봅니다 — 대본 문장을 줄여 보세요.", flush=True)
        except Exception as exc:
            failed += 1
            print(f"[{num}] 실패: {exc}", flush=True)

    write_drafts_md(root)
    if not (args.preview or args.script_only):
        print(f"\n[릴스] 성공 {made}개 / 실패 {failed}개", flush=True)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
