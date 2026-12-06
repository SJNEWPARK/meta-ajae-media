"""카드뉴스 '초안'을 저장소에 보관하고, 저장소 첫 화면(README.md)에 카드 미리보기 목록을 쓰는 모듈.

흐름
1) cli_draft.py 가 초안을 만들어 drafts/pending/NN.json 과 cards/<날짜>/*.png 에 저장
2) GitHub 저장소 첫 화면(README.md)에 카드 사진과 캡션이 보임
3) cli_publish.py 가 고른 번호만 인스타에 발행하고 drafts/published/ 로 옮김
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

KST = timezone(timedelta(hours=9))
PENDING_DIR = "drafts/pending"
PUBLISHED_DIR = "drafts/published"
DRAFTS_MD = "README.md"  # 저장소 첫 화면
CHEONGYAK_REPO_URL = "https://github.com/SJNEWPARK/meta-ajae-cheongyak"


def repo_root(start: str | Path | None = None) -> Path:
    """저장소 최상위 폴더(.git 이 있는 곳)를 찾는다. 못 찾으면 studio의 상위 폴더."""
    here = Path(start or Path(__file__).resolve().parent.parent)
    for path in [here, *here.parents]:
        if (path / ".git").exists():
            return path
    return here.parent


def now_kst() -> datetime:
    return datetime.now(KST)


def pending_path(root: Path) -> Path:
    return root / PENDING_DIR


def load_pending(root: Path) -> list[dict[str, Any]]:
    folder = pending_path(root)
    if not folder.exists():
        return []
    drafts = []
    for file in sorted(folder.glob("*.json")):
        try:
            drafts.append(json.loads(file.read_text(encoding="utf-8")))
        except Exception:
            continue
    return sorted(drafts, key=lambda d: d.get("number", 0))


def clear_pending(root: Path) -> int:
    folder = pending_path(root)
    if not folder.exists():
        return 0
    removed = 0
    for file in folder.glob("*.json"):
        file.unlink()
        removed += 1
    return removed


def save_draft(root: Path, draft: dict[str, Any]) -> Path:
    folder = pending_path(root)
    folder.mkdir(parents=True, exist_ok=True)
    out = folder / f"{draft['number']:02d}.json"
    out.write_text(json.dumps(draft, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def move_to_published(root: Path, draft: dict[str, Any], media_id: str) -> None:
    src = pending_path(root) / f"{draft['number']:02d}.json"
    folder = root / PUBLISHED_DIR
    folder.mkdir(parents=True, exist_ok=True)
    draft = {**draft, "published_at": now_kst().isoformat(timespec="seconds"), "media_id": media_id}
    stamp = now_kst().strftime("%Y%m%d_%H%M%S")
    (folder / f"{stamp}_{draft['number']:02d}.json").write_text(
        json.dumps(draft, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    if src.exists():
        src.unlink()


def raw_url(root: Path, rel_path: str) -> str:
    """저장소 안 파일의 공개 이미지 주소 (raw.githubusercontent.com)."""
    repo = os.getenv("GITHUB_IMAGE_REPO", "").strip()
    branch = (os.getenv("GITHUB_IMAGE_BRANCH", "") or "main").strip()
    if not repo:
        return rel_path
    return f"https://raw.githubusercontent.com/{repo}/{branch}/{rel_path}"


def write_drafts_md(root: Path) -> Path:
    """저장소 첫 화면(README.md)에 오늘의 카드뉴스 초안 미리보기를 쓴다."""
    drafts = load_pending(root)
    repo = os.getenv("GITHUB_IMAGE_REPO", "").strip()
    actions_url = f"https://github.com/{repo}/actions" if repo else "Actions"

    lines: list[str] = [
        "# 메타아재 카드뉴스",
        "",
        "메타아재(@metamon.zip) 카드뉴스를 매일 아침 7시에 만들고, 고른 것만 인스타그램에 올리는 저장소입니다.",
        f"청약 카드는 [meta-ajae-cheongyak]({CHEONGYAK_REPO_URL}) 저장소에 있어요.",
        "",
        "> 처음 설정(키 넣기)과 자세한 사용법은 **[사용법.md](사용법.md)** 를 보세요.",
        "",
        "## 인스타에 올리는 법",
        "",
        f"1. 위쪽 **[Actions]({actions_url})** → 왼쪽 **카드뉴스 발행**",
        "2. 오른쪽 **Run workflow** → 올릴 **번호** 입력 (예: `1` 또는 `1,3` — 한 번에 2개까지, 하루 2~3개 권장)",
        "3. **올릴 형식**에서 `카드뉴스(여러 장)` 또는 `릴스(9:16 영상)` 선택",
        "4. 초록색 **Run workflow** 클릭",
        "",
        f"> 릴스 영상은 **[Actions]({actions_url})** → **릴스 만들기** 로 먼저 만듭니다 (초안마다 20~30초).",
        "> Actions 목록에 **릴스 만들기**가 안 보이면 `studio/workflows/README.md` 를 보고 워크플로를 설치하세요.",
        "",
        "> 인스타가 막지 않도록 한 번에 2개까지만, 5분 간격으로 올립니다. 최근 24시간 동안 청약 카드를 포함해 5개를 올렸으면 멈춥니다.",
        "> 번호 대신 `확인` 을 넣으면 아무것도 올리지 않고 토큰 상태와 최근 올린 개수만 보여 줍니다.",
        "",
        "---",
        "",
        f"## 오늘의 카드뉴스 ({now_kst().strftime('%Y-%m-%d %H:%M')} 기준)",
        "",
    ]
    if not drafts:
        lines += [
            "지금은 올리기를 기다리는 초안이 없습니다.",
            "",
            f"매일 아침 7시에 자동으로 만들어집니다. 바로 만들려면 [Actions]({actions_url}) → **카드뉴스 초안 만들기** → Run workflow.",
            "",
        ]
        out = root / DRAFTS_MD
        out.write_text("\n".join(lines), encoding="utf-8")
        return out

    lines += [
        f"**초안 {len(drafts)}개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.",
        "",
    ]

    for d in drafts:
        warn = d.get("warnings") or []
        lines += [
            f"### {d['number']}. [{d.get('keyword', '')}] {d.get('series_title') or d.get('title', '')}",
            "",
            f"- 기사: [{d.get('title', '')}]({d.get('link', '')}) · {d.get('source', '')}",
            f"- 작성 모델: `{d.get('used_model', '')}` · 기사 {d.get('article_count', 1)}건 / 본문 {d.get('article_chars', 0)}자",
        ]
        if warn:
            lines.append(f"- ⚠️ 확인 필요 {len(warn)}건: " + " / ".join(str(w)[:60] for w in warn[:3]))
        lines += ["", "<p>"]
        for url in d.get("image_urls", []):
            lines.append(f'<img src="{url}" width="150">')
        lines += ["</p>", ""]

        reels = d.get("reels") or {}
        if reels.get("video_url"):
            length = f"{reels['duration']:.0f}초" if isinstance(reels.get("duration"), (int, float)) else ""
            cover_url = reels.get("cover_url") or ""
            cover = '<img src="%s" width="110">' % cover_url if cover_url else ""
            lines += [f"▶ [릴스 {length} 영상 보기]({reels['video_url']}) {cover}", ""]
        elif reels:
            lines += ["▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)", ""]

        titles = d.get("card_titles") or []
        if titles:
            lines += ["<details><summary>장별 제목 보기</summary>", "", "| 장 | 제목 |", "| --- | --- |"]
            lines += [f"| {i + 1} | {t} |" for i, t in enumerate(titles)]
            lines += ["", "</details>", ""]

        if reels.get("sentences"):
            lines += [
                "<details><summary>🎬 릴스 대본 보기</summary>",
                "",
                f"- 헤드라인: {' / '.join(reels.get('headline') or []) or '-'}",
            ]
            for i, sen in enumerate(reels.get("sentences") or [], start=1):
                lines.append(f"- {i}. {sen.get('text', '')}  _(자막: {' / '.join(sen.get('caption') or [])} · 표정: `{sen.get('emotion', '')}`)_")
            lines += ["", "</details>", ""]

        lines += [
            "<details><summary>인스타 글(캡션) 보기</summary>",
            "",
            "```",
            str(d.get("caption", "")).strip(),
            "```",
            "",
            "</details>",
            "",
            "---",
            "",
        ]

    out = root / DRAFTS_MD
    out.write_text("\n".join(lines), encoding="utf-8")
    return out
