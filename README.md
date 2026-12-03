# meta-ajae-media

메타아재(@metamon.zip) 카드뉴스를 만들고 인스타그램에 올리는 저장소입니다.

| 폴더 | 내용 |
| --- | --- |
| `studio/` | 카드뉴스 스튜디오 프로그램 (PC 화면 + 자동 발행) |
| `cards/` | 인스타 업로드용 카드 이미지. 프로그램이 자동으로 올립니다 (발행이 끝난 이미지는 지워도 됩니다) |
| `drafts/` | 발행을 기다리는 초안과 발행 기록 |
| `DRAFTS.md` | **초안 목록 (여기서 카드와 캡션을 확인)** |
| `.github/workflows/` | 초안 만들기 / 발행 자동화 |

> ⚠️ **공개 저장소**라서 코드·카드 이미지·Actions 실행 기록이 누구에게나 보입니다. API 키는 아래 Secrets에만 넣고 파일에는 절대 쓰지 마세요.

## 1. GitHub에서 자동 발행 설정 (처음 한 번)

**Settings → Secrets and variables → Actions → Secrets 탭 → New repository secret** 에서 키를 등록합니다. 두 방법 중 하나만 하면 됩니다.

**방법 A (간단): `.env`를 통째로 하나에**
- Name: `ENV_FILE`
- Secret: PC 스튜디오 폴더의 `.env`를 메모장으로 열어 **전체 선택(Ctrl+A) → 복사 → 붙여넣기**
- `.env` 파일 자체는 저장소에 올리지 마세요. 실행할 때만 GitHub 서버 안에서 잠깐 만들어 씁니다.

**방법 B: 키를 하나씩**

| 이름 | 값 |
| --- | --- |
| `GEMINI_API_KEY` | Google AI Studio API 키 |
| `CLOUDFLARE_ACCOUNT_ID` | Cloudflare 계정 ID (AI 사진용) |
| `CLOUDFLARE_API_TOKEN` | Cloudflare Workers AI 토큰 |
| `IG_ACCESS_TOKEN` | 인스타 토큰 (Instagram 로그인 방식 `IG…` 토큰 권장, 60일마다 갱신) |
| `IG_USER_ID` | (선택) 숫자 인스타 계정 ID. 비워 두면 자동으로 찾습니다 |

GitHub 토큰은 필요 없습니다. 카드 이미지는 이 저장소에 자동으로 올라갑니다 (`.env`에 적힌 GitHub 설정은 무시되고 이 저장소가 쓰입니다).

선택 사항: **Variables 탭**에 `DRAFT_KEYWORDS`(매일 만들 초안의 키워드와 개수), `GEMINI_TEXT_MODEL`을 넣으면 바뀝니다.

## 2. 매일 쓰는 법 — 초안 보고 고른 것만 올리기

### ① 초안 만들기 (자동 / 수동)

매일 **오전 7시(한국시간)** 에 자동으로 초안 10개가 만들어집니다.
바로 만들고 싶으면 **Actions → 카드뉴스 초안 만들기 → Run workflow**.

- 키워드는 `키워드:개수` 를 쉼표로 적습니다. 기본값: `경제:2,AI:2,수도권 청약:3,부동산 분양:2,KBO:1`
- 기본 키워드를 바꾸려면 **Settings → Secrets and variables → Actions → Variables** 에 `DRAFT_KEYWORDS` 를 등록하세요.
- 10개를 만드는 데 보통 20~40분 걸립니다. 이때는 인스타에 아무것도 올라가지 않습니다.

### ② 내용 확인하기

저장소 맨 위 **[`DRAFTS.md`](DRAFTS.md)** 를 열면 초안마다 카드 5장 사진과 인스타 캡션이 보입니다. 휴대폰에서도 그대로 읽힙니다.

### ③ 고른 것만 발행하기

**Actions → 카드뉴스 발행 → Run workflow** 에서 번호를 적습니다.

| 입력 예 | 뜻 |
| --- | --- |
| `1,3,7` | 1·3·7번만 올리기 |
| `1-5` | 1~5번 올리기 |
| `all` | 전부 올리기 |

올린 초안은 `DRAFTS.md` 에서 사라지고 `drafts/published/` 에 기록이 남습니다. 올리지 않은 초안은 다음 초안을 만들 때 교체됩니다.

> **카드뉴스 한 건 즉시 발행 (수동)** 워크플로도 남아 있습니다. 확인 없이 1건을 바로 올리고 싶을 때만 쓰세요.

## 3. 알아두면 좋은 점

- **무료 사용량**: AI 사진(Cloudflare)은 하루 한도가 있어 초안을 많이 만들면 뒷 카드가 기본 배경으로 나옵니다. 위키미디어 실제 사진은 한도가 없습니다.
- **인스타 한도**: API로는 하루 25개까지 올릴 수 있습니다.
- **카드 이미지**: `cards/` 폴더에 쌓입니다. 용량이 커지면 오래된 날짜 폴더를 지워도 됩니다 (이미 올라간 인스타 게시물에는 영향 없음).

## 4. PC에서 카드 보면서 고치기 (스튜디오)

**Code → Download ZIP** → 압축 해제 → `studio` 폴더의 `스튜디오_실행.bat` 실행 → `.env.example`을 참고해 `.env`를 설정합니다. 자세한 내용은 [`studio/README.md`](studio/README.md)를 보세요.
