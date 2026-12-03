"""메타아재 카드뉴스 자동화 웹 스튜디오 (FastAPI 백엔드)."""

from __future__ import annotations

import base64
import os
from datetime import datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from services.gemini_studio import (
    InsufficientFactsError,
    generate_panel_image_base64,
    generate_storyboard,
)
from services.image_host import upload_image_base64
from services.instagram_publisher import InstagramPublisher
from services.news_collector import collect_article_bundle, fetch_google_news
from services.photo_finder import attach_images, find_real_photo

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
OUTPUT_DIR = BASE_DIR / "output_cards"
PUBLIC_MEDIA_DIR = BASE_DIR / "public_media"
OUTPUT_DIR.mkdir(exist_ok=True)
PUBLIC_MEDIA_DIR.mkdir(exist_ok=True)

app = FastAPI(
    title="메타아재 & 뚱냥 카드뉴스 스튜디오",
    description="Google News RSS 수집 + Gemini 무료 대본 + Cloudflare 무료 이미지 + Instagram 캐러셀 업로드",
    version="1.3.0",
)

# 참고: 예전에 있던 CORS 전체 허용(allow_origins=["*"])은 제거했습니다.
# 스튜디오 화면은 같은 주소(127.0.0.1:8000)에서 열리므로 필요 없고,
# 열어 두면 다른 웹사이트가 내 PC의 인스타 발행 API를 호출할 수 있습니다.


class StoryboardRequest(BaseModel):
    title: str = Field(..., min_length=2)
    summary: str = Field(default="")
    link: str = Field(default="")
    source: str = Field(default="")
    published: str = Field(default="")
    find_related: bool = Field(default=True)
    panel_count: int = Field(default=5, ge=4, le=6)
    generate_images: bool = Field(default=True)


class PanelImageRequest(BaseModel):
    image_prompt: str = Field(..., min_length=5)


class FindPhotoRequest(BaseModel):
    subject: str = Field(..., min_length=1)
    subject_en: str = Field(default="")


class PublishInstagramRequest(BaseModel):
    images_base64: list[str] = Field(..., min_length=2, max_length=20)
    caption: str = Field(default="")
    alt_texts: list[str] = Field(default_factory=list)
    dry_run: bool = Field(default=False)


def _is_configured(env_name: str) -> bool:
    val = os.getenv(env_name, "").strip()
    return bool(val and "여기에_" not in val and "내아이디/" not in val)


def _is_image_gen_configured() -> bool:
    provider = os.getenv("IMAGE_GEN_PROVIDER", "cloudflare").strip().lower()
    if provider == "cloudflare":
        return _is_configured("CLOUDFLARE_ACCOUNT_ID") and _is_configured(
            "CLOUDFLARE_API_TOKEN"
        )
    return _is_configured("GEMINI_API_KEY")


def _is_image_host_configured() -> bool:
    provider = os.getenv("IMAGE_HOST_PROVIDER", "github").strip().lower()
    if provider == "local_tunnel":
        return _is_configured("PUBLIC_BASE_URL")
    if provider == "cloudinary":
        return _is_configured("CLOUDINARY_CLOUD_NAME") and _is_configured(
            "CLOUDINARY_UPLOAD_PRESET"
        )
    return _is_configured("GITHUB_TOKEN") and _is_configured("GITHUB_IMAGE_REPO")


@app.get("/")
def serve_studio() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/api/config")
def get_config() -> dict[str, Any]:
    raw_keywords = os.getenv("DEFAULT_KEYWORDS", "경제,부동산,AI 반도체,KBO 야구")
    keywords = [k.strip() for k in raw_keywords.split(",") if k.strip()]
    return {
        "gemini_configured": _is_configured("GEMINI_API_KEY"),
        "image_gen_configured": _is_image_gen_configured(),
        "image_gen_provider": os.getenv("IMAGE_GEN_PROVIDER", "cloudflare").strip().lower(),
        "instagram_configured": _is_configured("IG_USER_ID")
        and _is_configured("IG_ACCESS_TOKEN"),
        "image_host_configured": _is_image_host_configured(),
        "image_host_provider": os.getenv("IMAGE_HOST_PROVIDER", "github").strip().lower(),
        "default_keywords": keywords,
        "text_model": os.getenv("GEMINI_TEXT_MODEL", "gemini-3.5-flash-lite"),
    }


@app.get("/api/news")
def api_get_news(
    keywords: str = Query(default=""),
    limit: int = Query(default=4, ge=1, le=10),
) -> dict[str, Any]:
    raw = keywords or os.getenv("DEFAULT_KEYWORDS", "경제,부동산,AI 반도체,KBO 야구")
    kw_list = [k.strip() for k in raw.split(",") if k.strip()]
    items = fetch_google_news(kw_list, limit_per_keyword=limit, fallback_to_demo=True)
    return {"count": len(items), "keywords": kw_list, "items": items}


@app.post("/api/generate/storyboard")
def api_generate_storyboard(req: StoryboardRequest) -> dict[str, Any]:
    # 1) AI에 넘길 <기사> 묶음: 원 기사 본문 + 같은 사건을 다룬 다른 매체 기사(최대 2개)
    print(f"[생성] 시작: {req.title[:40]}", flush=True)
    bundle = collect_article_bundle(
        title=req.title,
        summary=req.summary,
        link=req.link,
        source=req.source,
        published=req.published,
        find_related=req.find_related,
    )

    print(f"[생성] 기사 {len(bundle['articles'])}건, 본문 {bundle['total_chars']}자 확보 → 원고 작성 중", flush=True)

    # 2) 카드 원고 생성 (품질 검사 + 1회 재작성 포함)
    try:
        data = generate_storyboard(
            news_title=req.title,
            news_summary=req.summary,
            panel_count=req.panel_count,
            article_text=bundle["text"],
        )
    except InsufficientFactsError as exc:
        print(f"[생성] 중단: {exc}", flush=True)
        raise HTTPException(
            status_code=422,
            detail=(
                f"{exc} 기사 본문을 충분히 가져오지 못했어요(본문 {bundle['total_chars']}자). "
                "왼쪽 '기사 본문 직접 붙여넣기'에 기사 본문 전체(가능하면 2~3개 매체)를 넣고 다시 생성해 주세요."
            ),
        ) from exc
    except Exception as exc:
        print(f"[생성] 실패: {exc}", flush=True)
        raise HTTPException(status_code=500, detail=f"스토리보드 생성 오류: {exc}") from exc

    print(f"[생성] 원고 완료 ({data.get('used_model')}) → 사진 준비 중", flush=True)
    data["article_chars"] = bundle["total_chars"]
    data["article_count"] = len(bundle["articles"])
    data["articles"] = bundle["articles"]

    # 3) 카드별 사진: 실제 사진(위키미디어, 자유 라이선스) 우선 → 못 찾으면 AI 사진
    if req.generate_images:
        ai_gen = generate_panel_image_base64 if _is_image_gen_configured() else (lambda _prompt: None)
        credits = attach_images(data.get("storyboard", []), ai_gen)
        if credits:
            data["photo_credits"] = credits
            data["caption"] = (data.get("caption", "") + "\n" + "\n".join(f"📷 {c}" for c in credits)).strip()
    print("[생성] 완료", flush=True)
    return data


@app.post("/api/generate/panel-image")
def api_generate_panel_image(req: PanelImageRequest) -> dict[str, Any]:
    try:
        img_url = generate_panel_image_base64(req.image_prompt)
        return {
            "image_data_url": img_url,
            "mode": os.getenv("IMAGE_GEN_PROVIDER", "cloudflare") if img_url else "demo",
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"이미지 생성 오류: {exc}") from exc


@app.post("/api/find-photo")
def api_find_photo(req: FindPhotoRequest) -> dict[str, Any]:
    """인물·기관·장소 이름으로 위키미디어 공용의 자유 라이선스 실제 사진을 찾는다."""
    photo = find_real_photo(req.subject, req.subject_en)
    if not photo:
        raise HTTPException(
            status_code=404,
            detail=f"'{req.subject}'의 자유 라이선스 사진을 찾지 못했어요. 영어 이름을 넣어 보거나 '내 사진 넣기'를 이용해 주세요.",
        )
    return {
        "image_data_url": photo["image_data_url"],
        "credit": photo["credit"],
        "page_url": photo["page_url"],
    }


@app.get("/api/instagram/check")
def api_instagram_check() -> dict[str, Any]:
    """인스타 토큰 종류·계정 연결 상태를 확인한다."""
    try:
        return InstagramPublisher().check_connection()
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"인스타 연결 확인 실패: {exc}") from exc


@app.post("/api/publish/instagram")
def api_publish_instagram(req: PublishInstagramRequest) -> dict[str, Any]:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    batch_dir = OUTPUT_DIR / timestamp
    batch_dir.mkdir(parents=True, exist_ok=True)

    saved_files: list[str] = []
    for idx, b64_item in enumerate(req.images_base64, start=1):
        raw_b64 = b64_item.split(",", 1)[1] if "," in b64_item else b64_item
        out_path = batch_dir / f"panel_{idx:02d}.png"
        out_path.write_bytes(base64.b64decode(raw_b64))
        saved_files.append(str(out_path.name))

    if req.dry_run:
        return {
            "status": "dry_run_saved",
            "message": f"로컬 폴더(output_cards/{timestamp})에 {len(saved_files)}장을 저장했습니다.",
            "saved_files": saved_files,
        }

    try:
        public_urls = [upload_image_base64(img_b64) for img_b64 in req.images_base64]
        publisher = InstagramPublisher()
        result = publisher.publish_carousel(
            image_urls=public_urls,
            caption=req.caption,
            alt_texts=req.alt_texts,
        )
        return {
            "status": "published",
            "message": f"인스타그램 캐러셀({len(public_urls)}장) 발행 완료!",
            "public_urls": public_urls,
            "instagram": result,
            "saved_files": saved_files,
        }
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"인스타그램 업로드 오류: {exc}") from exc


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/public_media", StaticFiles(directory=PUBLIC_MEDIA_DIR), name="public_media")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000)
