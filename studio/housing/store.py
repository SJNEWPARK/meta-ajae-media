"""청약 카드 초안 보관함 (drafts/housing/...) 과 목록 파일 HOUSING.md."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from services.draft_store import load_pending, now_kst, queue_cfg

STATE_FILE = "drafts/housing/state.json"


def load_state(root: Path) -> dict[str, Any]:
    p = root / STATE_FILE
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except ValueError:
            return {}
    return {}


def save_state(root: Path, state: dict[str, Any]) -> None:
    p = root / STATE_FILE
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(state, ensure_ascii=False, indent=1, sort_keys=True), encoding="utf-8")


def published_keys(root: Path) -> set[str]:
    folder = root / queue_cfg("housing")["published"]
    keys = set()
    if folder.exists():
        for f in folder.glob("*.json"):
            try:
                keys.add(json.loads(f.read_text(encoding="utf-8")).get("notice_key", ""))
            except ValueError:
                continue
    return {k for k in keys if k}


def write_housing_md(root: Path, run_info: dict[str, Any] | None = None) -> Path:
    drafts = load_pending(root, "housing")
    repo = os.getenv("GITHUB_IMAGE_REPO", "").strip()
    actions_url = f"https://github.com/{repo}/actions" if repo else "Actions 탭"
    info = run_info
    info_path = root / "drafts/housing/last_run.json"
    if info is None and info_path.exists():
        try:
            info = json.loads(info_path.read_text(encoding="utf-8"))
        except ValueError:
            info = None
    if run_info is not None:
        info_path.parent.mkdir(parents=True, exist_ok=True)
        info_path.write_text(json.dumps(run_info, ensure_ascii=False, indent=1), encoding="utf-8")

    lines = [f"# 청약·임대 공고 4컷 카드 ({now_kst().strftime('%Y-%m-%d %H:%M')} 기준)", ""]
    lines += [
        "수도권(서울·경기·인천)에서 **접수 중이거나 곧 접수하는** 공고를 모아 4컷 카드(돈 · 자격 · 입지 · 일정)로 만든 목록입니다.",
        "",
    ]
    if info:
        lines += ["<details><summary>데이터 연결 상태 (펼쳐 보기)</summary>", "", "| 경로 | 상태 |", "| --- | --- |"]
        for k, v in (info.get("status") or {}).items():
            lines.append(f"| {k} | {str(v).replace('|', '/')} |")
        lines += ["", f"공고 {info.get('active', 0)}건 중 카드 {info.get('made', 0)}개 · 이미 발행한 공고 {info.get('skipped_published', 0)}건 제외", "", "</details>", ""]

    if not drafts:
        lines += [
            "지금은 기다리는 카드가 없습니다.",
            "",
            f"[Actions]({actions_url}) → **청약 공고 카드 만들기** → Run workflow 를 누르면 새로 만듭니다.",
            "",
        ]
    else:
        lines += [
            f"**카드 {len(drafts)}세트**가 발행을 기다리고 있습니다.",
            "",
            "## 올리는 방법",
            "",
            f"1. [Actions]({actions_url}) → 왼쪽 **카드뉴스 발행** → 오른쪽 **Run workflow** 클릭",
            "2. **어떤 목록?** 칸에서 `청약 공고 (HOUSING.md)` 선택",
            "3. 올릴 번호를 적습니다. 예: `1` / `1,3` (하루 2~3개 권장)",
            "4. 초록색 **Run workflow** 클릭",
            "",
            "> 카드의 대출·규제 문구는 `studio/housing/config/rules.json` 기준(추정)입니다. 올리기 전에 공고문과 한 번 대조하세요.",
            "",
            "---",
            "",
        ]
        for d in drafts:
            lines += [
                f"## {d['number']}. [{d.get('badge', '')}] {d.get('region_text', '')} {d.get('series_title', '')}",
                "",
                f"- {d.get('schedule_text', '')}{' · ' + d['dday'] if d.get('dday') else ''} · 출처 {d.get('source', '')}"
                + (f" · [공고 보기]({d['link']})" if d.get('link') else ""),
            ]
            for fact in d.get("facts") or []:
                lines.append(f"- {fact}")
            warn = d.get("warnings") or []
            if warn:
                lines.append("- ⚠️ 확인 필요: " + " / ".join(str(w)[:70] for w in warn[:4]))
            lines += ["", "<p>"]
            for url in d.get("image_urls", []):
                lines.append(f'<img src="{url}" width="180">')
            lines += ["</p>", "", "<details><summary>인스타 캡션 보기</summary>", "", "```",
                      str(d.get("caption", "")).strip(), "```", "", "</details>", "", "---", ""]

    rest = (info or {}).get("list_only") or []
    if rest:
        lines += ["## 카드 없이 목록만 (정보 부족·개수 제한)", "", "| 유형 | 공고 | 지역 | 일정 | 출처 |", "| --- | --- | --- | --- | --- |"]
        for r in rest[:40]:
            title = str(r.get("name", "")).replace("|", "/")[:40]
            link = f"[{title}]({r['url']})" if r.get("url") else title
            lines.append(f"| {r.get('category', '')} | {link} | {r.get('region', '')} | {r.get('schedule', '')} | {r.get('source', '')} |")
        lines.append("")

    out = root / queue_cfg("housing")["md"]
    out.write_text("\n".join(lines), encoding="utf-8")
    return out
