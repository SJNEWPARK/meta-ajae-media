"""완성된 카드뉴스 PNG를 무료 공개 URL로 제공하는 모듈 (Instagram API image_url용).

지원 방식 (모두 무료):
1. github (기본값, 권장): GitHub Public 저장소에 업로드 후 raw.githubusercontent.com URL 반환 (카드 등록 불필요)
2. local_tunnel: 로컬 FastAPI(/public_media) + Cloudflare Quick Tunnel 등 PUBLIC_BASE_URL 사용 (외부 가입 불필요)
3. cloudinary: Cloudinary 무료 티어 Unsigned Upload Preset 사용
"""

from __future__ import annotations

import base64
import os
import uuid
from datetime import datetime
from pathlib import Path

import requests


def _strip_data_url_prefix(b64_or_data_url: str) -> str:
    if "," in b64_or_data_url and b64_or_data_url.startswith("data:"):
        return b64_or_data_url.split(",", 1)[1]
    return b64_or_data_url


def upload_base64_to_github(
    image_base64: str,
    token: str | None = None,
    repo: str | None = None,
    branch: str | None = None,
) -> str:
    """GitHub Public 저장소에 PNG를 커밋하고 raw.githubusercontent.com 공개 URL을 반환한다."""
    gh_token = (token or os.getenv("GITHUB_TOKEN", "")).strip()
    gh_repo = (repo or os.getenv("GITHUB_IMAGE_REPO", "")).strip()
    gh_branch = (branch or os.getenv("GITHUB_IMAGE_BRANCH", "") or "main").strip() or "main"

    if not gh_token or "여기에_" in gh_token:
        raise ValueError("GITHUB_TOKEN이 설정되지 않았습니다 (.env 파일을 확인하세요).")
    if not gh_repo or "/" not in gh_repo or "여기에_" in gh_repo:
        raise ValueError(
            "GITHUB_IMAGE_REPO를 '아이디/저장소명' 형식으로 설정하세요 (예: myid/meta-ajae-media)."
        )

    date_prefix = datetime.now().strftime("%Y%m%d")
    filename = f"cards/{date_prefix}/{uuid.uuid4().hex[:12]}.png"
    api_url = f"https://api.github.com/repos/{gh_repo}/contents/{filename}"

    headers = {
        "Authorization": f"Bearer {gh_token}",
        "Accept": "application/vnd.github+json",
    }
    payload = {
        "message": f"Upload cardnews image {filename}",
        "content": _strip_data_url_prefix(image_base64),
        "branch": gh_branch,
    }
    resp = requests.put(api_url, headers=headers, json=payload, timeout=30)
    if not resp.ok and resp.status_code in (404, 409, 422):
        # README 없이 만든 빈 저장소는 아직 브랜치가 없어서 실패할 수 있음 → 브랜치 지정 없이 첫 커밋으로 재시도
        retry_payload = {k: v for k, v in payload.items() if k != "branch"}
        resp = requests.put(api_url, headers=headers, json=retry_payload, timeout=30)
    if not resp.ok:
        hint = ""
        if resp.status_code in (401, 403):
            hint = " (토큰 권한 확인: 해당 저장소에 Contents: Read and write)"
        elif resp.status_code == 404:
            hint = " (GITHUB_IMAGE_REPO의 '아이디/저장소명' 철자와 토큰의 저장소 선택을 확인하세요)"
        raise RuntimeError(f"GitHub 이미지 업로드 실패: {resp.status_code}{hint} {resp.text[:300]}")

    return f"https://raw.githubusercontent.com/{gh_repo}/{gh_branch}/{filename}"


def save_base64_to_local_tunnel(
    image_base64: str,
    public_base_url: str | None = None,
    media_dir: str | Path | None = None,
) -> str:
    """로컬 public_media 폴더에 저장하고 PUBLIC_BASE_URL 기반 공개 URL을 반환한다."""
    base_url = (public_base_url or os.getenv("PUBLIC_BASE_URL", "")).strip().rstrip("/")
    if not base_url or not base_url.startswith("https://"):
        raise ValueError(
            "PUBLIC_BASE_URL을 https:// 주소로 설정하세요 "
            "(예: cloudflared tunnel --url http://127.0.0.1:8000 으로 발급된 주소)."
        )

    target_dir = Path(media_dir or os.getenv("PUBLIC_MEDIA_DIR", "public_media"))
    target_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:8]}.png"
    out_path = target_dir / filename
    out_path.write_bytes(base64.b64decode(_strip_data_url_prefix(image_base64)))

    return f"{base_url}/public_media/{filename}"


def upload_base64_to_cloudinary(
    image_base64: str,
    cloud_name: str | None = None,
    upload_preset: str | None = None,
) -> str:
    """Cloudinary 무료 티어 Unsigned Upload Preset으로 업로드하고 공개 URL을 반환한다."""
    cname = (cloud_name or os.getenv("CLOUDINARY_CLOUD_NAME", "")).strip()
    preset = (upload_preset or os.getenv("CLOUDINARY_UPLOAD_PRESET", "")).strip()
    if not cname or not preset:
        raise ValueError("CLOUDINARY_CLOUD_NAME 및 CLOUDINARY_UPLOAD_PRESET을 설정하세요.")

    file_data = (
        image_base64
        if image_base64.startswith("data:")
        else f"data:image/png;base64,{image_base64}"
    )
    url = f"https://api.cloudinary.com/v1_1/{cname}/image/upload"
    resp = requests.post(
        url,
        data={"file": file_data, "upload_preset": preset},
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["secure_url"]


def upload_image_base64(image_base64: str) -> str:
    """환경변수(IMAGE_HOST_PROVIDER)에 따라 무료 공개 이미지 URL을 생성한다."""
    provider = os.getenv("IMAGE_HOST_PROVIDER", "github").strip().lower()
    if provider == "local_tunnel":
        return save_base64_to_local_tunnel(image_base64)
    if provider == "cloudinary":
        return upload_base64_to_cloudinary(image_base64)
    return upload_base64_to_github(image_base64)


def upload_image_file(file_path: str | Path) -> str:
    """로컬 이미지 파일을 읽어 무료 공개 URL로 업로드한다."""
    raw = Path(file_path).read_bytes()
    b64 = base64.b64encode(raw).decode("utf-8")
    return upload_image_base64(b64)
