"""뉴스 속 실존 인물·기관·장소의 '실제 사진'을 찾는 모듈 (위키미디어 공용, 자유 라이선스만).

왜 위키미디어인가
- 기사에 실린 보도사진(연합·AP·게티 등)은 저작권이 있어 인스타에 그대로 쓰면 침해가 될 수 있다.
- 위키백과 문서 대표 사진은 대부분 CC BY / CC BY-SA / 퍼블릭 도메인이라 '출처 표기'만 하면 쓸 수 있다.
  → 카드 사진 위와 인스타 캡션에 작가·라이선스를 자동으로 적는다.

흐름: 한국어 위키백과 → 영어 위키백과 문서의 대표 사진(자유 라이선스만) → 위키미디어 공용 검색
"""

from __future__ import annotations

import base64
import html
import os
import re
from io import BytesIO
from typing import Any

import requests
from PIL import Image

USER_AGENT = os.getenv(
    "WIKIMEDIA_USER_AGENT",
    "MetaAjaeCardNewsStudio/1.3 (personal card-news tool; contact via GitHub)",
)
HEADERS = {"User-Agent": USER_AGENT}
COMMONS_API = "https://commons.wikimedia.org/w/api.php"


def _allowed_license(short_name: str) -> bool:
    """출처 표기만으로 쓸 수 있는 라이선스만 통과 (CC0, 퍼블릭 도메인, CC BY, CC BY-SA)."""
    name = (short_name or "").strip().lower()
    if not name:
        return False
    if name.startswith(("cc0", "public domain", "pd", "no restrictions")):
        return True
    if name.startswith("cc by-sa") or name.startswith("cc-by-sa"):
        return os.getenv("ALLOW_CC_BY_SA", "1").strip() not in ("0", "false", "no")
    if name.startswith("cc by") or name.startswith("cc-by"):
        # NC(비영리)·ND(변경 금지)는 카드에 합성하므로 제외
        return "nc" not in name and "nd" not in name
    return False


def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def _api_get(url: str, params: dict[str, Any]) -> dict[str, Any]:
    params = {**params, "format": "json", "formatversion": 2}
    resp = requests.get(url, params=params, headers=HEADERS, timeout=10)
    resp.raise_for_status()
    return resp.json()


def _wiki_page_image(title: str, lang: str) -> str | None:
    """위키백과 문서의 대표 사진 파일 이름 (자유 라이선스 사진만)."""
    if not title:
        return None
    data = _api_get(
        f"https://{lang}.wikipedia.org/w/api.php",
        {
            "action": "query",
            "prop": "pageimages",
            "piprop": "name",
            "pilicense": "free",
            "titles": title,
            "redirects": 1,
        },
    )
    for page in (data.get("query") or {}).get("pages") or []:
        name = page.get("pageimage")
        if name:
            return name
    return None


def _commons_file_info(file_name: str, width: int = 1280) -> dict[str, Any] | None:
    """위키미디어 공용 파일의 다운로드 주소·작가·라이선스."""
    data = _api_get(
        COMMONS_API,
        {
            "action": "query",
            "titles": f"File:{file_name}",
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|mime",
            "iiurlwidth": width,
        },
    )
    for page in (data.get("query") or {}).get("pages") or []:
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        return _parse_imageinfo(infos[0], page.get("title", f"File:{file_name}"))
    return None


def _parse_imageinfo(info: dict[str, Any], title: str) -> dict[str, Any] | None:
    meta = info.get("extmetadata") or {}
    license_name = _strip_html((meta.get("LicenseShortName") or {}).get("value", ""))
    if not _allowed_license(license_name):
        return None
    if info.get("mime") and not str(info["mime"]).startswith(("image/jpeg", "image/png", "image/webp")):
        return None
    artist = _strip_html((meta.get("Artist") or {}).get("value", "")) or "작자 미상"
    artist = artist[:40]
    return {
        "url": info.get("thumburl") or info.get("url"),
        "page_url": info.get("descriptionurl") or f"https://commons.wikimedia.org/wiki/{title.replace(' ', '_')}",
        "artist": artist,
        "license": license_name,
        "credit": f"사진: {artist} / {license_name} / Wikimedia Commons",
    }


def _commons_search(query: str, limit: int = 6) -> list[dict[str, Any]]:
    """위키미디어 공용 검색 (위키백과 대표 사진이 없을 때)."""
    if not query:
        return []
    data = _api_get(
        COMMONS_API,
        {
            "action": "query",
            "generator": "search",
            "gsrsearch": f"{query} filetype:bitmap",
            "gsrnamespace": 6,
            "gsrlimit": limit,
            "prop": "imageinfo",
            "iiprop": "url|extmetadata|mime",
            "iiurlwidth": 1280,
        },
    )
    pages = sorted((data.get("query") or {}).get("pages") or [], key=lambda p: p.get("index", 99))
    results = []
    for page in pages:
        infos = page.get("imageinfo") or []
        if infos:
            parsed = _parse_imageinfo(infos[0], page.get("title", ""))
            if parsed:
                results.append(parsed)
    return results


def _download_as_data_url(url: str) -> str | None:
    resp = requests.get(url, headers=HEADERS, timeout=15)
    if not resp.ok:
        return None
    img = Image.open(BytesIO(resp.content)).convert("RGB")
    if min(img.size) < 400:
        return None  # 너무 작은 사진은 카드에서 깨져 보임
    buf = BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("utf-8")


def find_real_photo(
    subject: str,
    subject_en: str = "",
    exclude_urls: set[str] | None = None,
    use_search: bool = True,
) -> dict[str, Any] | None:
    """인물·기관·장소 이름으로 자유 라이선스 실제 사진을 찾는다.

    반환: {"image_data_url", "credit", "license", "artist", "page_url", "url"} 또는 None
    """
    exclude_urls = exclude_urls or set()
    candidates: list[dict[str, Any]] = []
    try:
        for title, lang in ((subject, "ko"), (subject_en, "en"), (subject, "en")):
            if not title:
                continue
            file_name = _wiki_page_image(title.strip(), lang)
            if file_name:
                info = _commons_file_info(file_name)
                if info:
                    candidates.append(info)
                    break
        if use_search and not candidates:
            candidates.extend(_commons_search(subject_en or subject))
    except Exception:
        return None

    for cand in candidates:
        if not cand.get("url") or cand["url"] in exclude_urls:
            continue
        try:
            data_url = _download_as_data_url(cand["url"])
        except Exception:
            continue
        if data_url:
            return {**cand, "image_data_url": data_url}
    return None


def attach_images(
    panels: list[dict[str, Any]],
    generate_ai_image,
    image_source_mode: str | None = None,
) -> list[str]:
    """카드마다 사진을 붙인다. 실제 사진(위키미디어) 우선 → 없으면 AI 사진.

    image_source_mode: real_first(기본) / real_only / ai_only  (.env IMAGE_SOURCE)
    반환: 캡션에 넣을 사진 출처 목록
    """
    mode = (image_source_mode or os.getenv("IMAGE_SOURCE", "real_first")).strip().lower()
    used_urls: set[str] = set()
    used_subjects: dict[str, dict[str, Any]] = {}
    credits: list[str] = []
    ai_exhausted = False

    for panel in panels:
        panel.setdefault("image_source", "")
        subject = str(panel.get("image_subject") or "").strip()
        subject_en = str(panel.get("image_subject_en") or "").strip()

        if mode != "ai_only" and subject:
            key = (subject_en or subject).lower()
            photo = None
            if key not in used_subjects:
                photo = find_real_photo(subject, subject_en, exclude_urls=used_urls)
                used_subjects[key] = photo or {}
            if photo:
                used_urls.add(photo["url"])
                panel["image_data_url"] = photo["image_data_url"]
                panel["image_source"] = "wikimedia"
                panel["image_credit"] = photo["credit"]
                panel["image_page_url"] = photo["page_url"]
                if photo["credit"] not in credits:
                    credits.append(photo["credit"])
                continue

        if mode == "real_only" or ai_exhausted:
            panel["image_data_url"] = None
            if ai_exhausted:
                panel["image_error"] = "AI 이미지 무료 사용량을 다 써서 기본 배경을 썼어요 (내일 초기화)"
            continue

        try:
            panel["image_data_url"] = generate_ai_image(panel.get("image_prompt", ""))
            panel["image_source"] = "ai" if panel["image_data_url"] else ""
        except Exception as err:
            panel["image_data_url"] = None
            msg = str(err)
            if "4006" in msg or "daily free allocation" in msg:
                ai_exhausted = True
                msg = "Cloudflare 무료 사용량(하루 10,000 뉴런)을 다 써서 기본 배경을 썼어요 (내일 초기화)"
            panel["image_error"] = msg
    return credits
