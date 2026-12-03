# 메타아재 & 뚱냥 4~6컷 카드뉴스 자동화 스튜디오 (완전 무료 0원 스택)

## v1.3 변경 사항 (카드 내용이 부실하게 나오던 문제 수정)

| 문제 | 원인 | 수정 |
| --- | --- | --- |
| 카드에 단어만 나옴 ("96세", "1일 별세") | Gemini 응답이 12초를 넘으면 결과를 버리고 Cloudflare Llama(70B→8B)로 다시 만듦. 화면엔 계속 "Gemini"로 표시 | 타임아웃 120초 + 자동 재시도, 붐비면 다른 Gemini 모델로 자동 전환, Llama 폴백은 기본 끔, 대체 모델이 쓰면 ⚠️ 표시 |
| 기사 내용이 거의 안 들어감 | 본문 추출이 `<p>` 위주라 한국 언론사 페이지를 자주 놓침, 최대 2,400자 | JSON-LD 본문·본문 영역 우선 추출, 6,000자, **같은 사건 다른 매체 기사 2건 추가 수집** |
| 같은 숫자 반복, 역할과 안 맞는 카드 | 뉴스 종류와 무관한 고정 5장 구성, 최소 글자 수 없음 | 뉴스 유형(사건·정책 / 인물 / 시장·실적)별 구성, bullet 15~28자, 중복 금지 |
| 규칙을 안 지켜도 그대로 출력 | 결과 검사 없음 | **코드로 품질 검사** → 문제 목록을 붙여 1회 재작성 → 남은 문제는 실행 로그에 노란색으로 표시 |
| 팩트가 없어도 억지로 생성 | — | 팩트가 부족하면 멈추고 "본문 붙여넣기"를 안내 |
| 제목·부제·출처가 잘림 | 레이아웃이 18~20자에서 자름 | 줄바꿈/자동 축소, 내용 길이에 맞춰 사진 높이 조절 |
| 메타아재가 사진에 없음 / 늘 같은 표정 | 캐릭터를 이미지 AI가 매번 다르게 그림 | 보도사진(실존 인물·군중)은 AI가 그리고, **실제 메타아재를 합성**. 카드마다 AI가 표정을 골라(기본·기쁨·놀람·슬픔·추모·진지·걱정·화남·생각) 기울기·효과(반짝이, !!, 땀, 눈물, 근조 리본, ?)·말풍선까지 바꿔 줌. 카드 편집 창에서 표정·말풍선 직접 수정 가능. AI 사진엔 "AI 생성 이미지" 표기 |
| 뉴스와 상관없는 사진 | AI가 그린 가짜 장면만 사용 | **실제 사진 우선**: 카드마다 AI가 고른 인물·기관·장소 이름으로 위키백과/위키미디어 공용의 **자유 라이선스 사진**(CC0·퍼블릭 도메인·CC BY·CC BY-SA)을 찾아 넣고, 카드와 캡션에 출처 자동 표기. 못 찾으면 AI 사진. 카드 편집 창의 **실제 사진 찾기** 버튼으로 직접 검색도 가능 |
| 자동 발행(CLI)이 RSS 요약만 사용 | 본문 수집 없음 | 본문 수집 + **품질 게이트**(미달이면 발행 보류, PNG만 저장) |
| 인스타 업로드 오류 190 (Cannot parse access token) | Facebook 로그인 토큰(EAA…)을 graph.instagram.com 주소로 보냄, IG_USER_ID가 숫자 ID가 아님 | 토큰 종류를 보고 API 주소 자동 선택, 숫자 계정 ID 자동 조회, **인스타 연결 확인** 버튼 추가, Meta 오류를 한국어로 안내 |

새 `.env` 옵션 (없으면 기본값 사용)
- `GEMINI_TIMEOUT_SEC=120` : Gemini 응답 대기 시간
- `GEMINI_FALLBACK_MODELS=` : 기본 모델이 붐빌 때(503) 대신 쓸 Gemini 모델 (비워 두면 내 키로 쓸 수 있는 flash 모델을 자동으로 찾음)
- `ALLOW_GEMMA_FALLBACK=1` : 모든 Gemini가 붐비면 같은 API 키의 Gemma 모델로 대신 작성
- `GEMINI_BUSY_RETRY_ROUNDS=2` / `GEMINI_BUSY_WAIT_SEC=20` : 모두 붐비면 20초 기다렸다가 한 바퀴 더 시도
- `ALLOW_LLM_FALLBACK=0` : Gemini가 모두 실패하면 Cloudflare Llama 70B로 대체할지 (AI 이미지와 같은 무료 사용량을 써서 기본은 끔)
- `IMAGE_SOURCE=real_first` : 사진 방식 (real_first=실제 사진 우선 / real_only=실제 사진만 / ai_only=AI만)
- `ALLOW_CC_BY_SA=1` : CC BY-SA 사진 허용 여부 (0이면 CC0·퍼블릭 도메인·CC BY만)
- `META_CHAR=1` / `AI_IMAGE_LABEL=1` : 자동 발행(CLI) 카드에 메타아재 합성 / AI 이미지 표기 (0이면 끔. 웹 스튜디오는 화면 체크박스로 조절)

> 기사에 실린 보도사진(연합·AP 등)은 저작권 때문에 자동으로 가져오지 않습니다. 권리가 있는 사진은 **내 사진 넣기**로 넣고 출처를 적어 주세요.

> 표정 이미지는 `static/assets/ajae/` 폴더에 있습니다 (원본 프로필에서 입·눈썹만 바꿔 만든 8종).

> ⚠️ `.env`에는 API 키가 들어 있으니 zip으로 공유할 때 빼고 보내세요.

신용카드 등록이나 유료 결제 없이 **100% 무료**로 운영할 수 있도록 구성한 통합 스튜디오입니다.

| 단계 | 사용 서비스 | 비용 |
| --- | --- | --- |
| 뉴스 수집 | Google News RSS | 무료 |
| 4~6컷 대본 JSON | Gemini API 무료 티어 (`gemini-2.5-flash`) | 무료 (카드 불필요) |
| 1:1 캐릭터 이미지 생성 | Cloudflare Workers AI (`flux-1-schnell`) | 무료 (카드 불필요, 매일 10,000 Neurons) |
| 공개 이미지 호스팅 | GitHub Public 저장소 또는 Cloudflare Quick Tunnel | 무료 |
| 인스타그램 업로드 | Instagram Platform API (개발 모드, 본인 계정) | 무료 |

---

## 1. 빠른 설치 및 웹 스튜디오 실행 (Windows CMD 기준)

```bat
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m uvicorn app:app --port 8000
```

실행 후 브라우저에서 `http://127.0.0.1:8000` 에 접속합니다.

---

## 2. 100% 무료 API 키 & 토큰 발급 가이드 (신용카드 등록 없음)

### A. 대본 생성용 Gemini 무료 API 키 발급
1. [Google AI Studio API 키 페이지](https://aistudio.google.com/apikey)에서 **Create API key**를 클릭해 무료 키를 생성합니다.
2. `.env` 파일의 `GEMINI_API_KEY`에 붙여넣습니다. (텍스트 생성 무료 티어는 결제 수단 등록이 필요 없습니다.)

### B. 이미지 생성용 Cloudflare Workers AI 무료 토큰 발급
[Cloudflare Workers AI](https://www.cloudflare.com/products/workers-ai/)는 신용카드 등록 없이 매일 10,000 Neurons 무료 할당량을 제공하며([가격 문서](https://developers.cloudflare.com/workers-ai/platform/pricing/)), FLUX 모델로 하루 수십 장 이상의 1:1 일러스트를 무료로 생성할 수 있습니다.
1. [Cloudflare 대시보드](https://dash.cloudflare.com/)에 무료 가입 후 로그인합니다.
2. 좌측 메뉴 **AI → Workers AI → Use REST API**를 클릭합니다.
3. **Create a Workers AI API Token**을 눌러 토큰을 생성하고 복사합니다.
4. 같은 화면에 표시된 **Account ID**도 함께 복사합니다.
5. `.env` 파일에 아래처럼 입력합니다.
   ```env
   IMAGE_GEN_PROVIDER=cloudflare
   CLOUDFLARE_ACCOUNT_ID=복사한_ACCOUNT_ID
   CLOUDFLARE_API_TOKEN=복사한_API_TOKEN
   ```

### C. 무료 공개 이미지 호스팅 설정 (택 1)
Instagram API는 공개 `image_url`을 요구합니다([Content Publishing 가이드](https://developers.facebook.com/documentation/instagram-platform/content-publishing)).

* **방식 1 (기본값 · 추천): GitHub Public 저장소 (`IMAGE_HOST_PROVIDER=github`)**
  1. GitHub에 이미지 보관용 Public 저장소 생성 (예: `내아이디/meta-ajae-media`)
  2. **Settings → Developer settings → Personal access tokens → Fine-grained tokens**에서 해당 저장소 **Contents: Read and write** 권한 토큰 발급
  3. `.env`에 `GITHUB_TOKEN`, `GITHUB_IMAGE_REPO=내아이디/meta-ajae-media` 입력
* **방식 2 (외부 가입 0개): Cloudflare Quick Tunnel (`IMAGE_HOST_PROVIDER=local_tunnel`)**
  1. [cloudflared](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/do-more-with-tunnels/trycloudflare/) 설치 후 `cloudflared tunnel --url http://127.0.0.1:8000` 실행
  2. 출력된 `https://xxxx.trycloudflare.com` 주소를 `.env`의 `PUBLIC_BASE_URL`에 입력

### D. Instagram API 토큰 발급 (본인 계정용 · 심사 불필요 · 무료)
본인 프로페셔널(비즈니스/크리에이터) 계정 1개용이라면 개발 모드에서 바로 무료 발급됩니다([Instagram Platform 개요](https://developers.facebook.com/documentation/instagram-platform/overview), [Unified Login 시작 가이드](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-unified-login/get-started)).
1. 인스타그램 앱에서 계정을 **프로페셔널 계정**으로 전환 (페이스북 페이지 불필요)
2. [Meta for Developers](https://developers.facebook.com/) → 앱 만들기 → **Instagram에서 메시지 및 콘텐츠 관리** 선택
3. **Instagram → API setup with Unified login** (또는 Instagram login) → **Generate access tokens → Add account**로 본인 계정 초대
4. 웹 인스타그램 **설정 → 웹사이트 권한 → 앱 및 웹사이트 → 테스터 초대**에서 수락
5. Meta 대시보드에서 **Generate token** 클릭 후 발급된 60일 토큰을 `.env`의 `IG_ACCESS_TOKEN`에 입력([Instagram Login 가이드](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/get-started))
6. 아래 명령으로 `id`를 확인해 `IG_USER_ID`에 입력:
   ```bat
   curl "https://graph.instagram.com/v22.0/me?fields=id,username&access_token=발급받은_토큰"
   ```

---

## 3. CLI 무인 실행 및 매일 자동 발행 (GitHub Actions)

```bat
python cli_autopost.py --keyword "경제" --panels 5 --dry-run
```

GitHub에서 매일 자동 발행하는 설정은 저장소 맨 위 [README](../README.md)를 보세요.
