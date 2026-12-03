# meta-ajae-media

메타아재(@metamon.zip) 카드뉴스를 만들고 인스타그램에 올리는 저장소입니다.

| 폴더 | 내용 |
| --- | --- |
| `studio/` | 카드뉴스 스튜디오 프로그램 (PC 화면 + 자동 발행) |
| `cards/` | 인스타 업로드용 카드 이미지. 프로그램이 자동으로 올립니다 (발행이 끝난 이미지는 지워도 됩니다) |
| `.github/workflows/daily-autopost.yml` | GitHub에서 매일 자동 발행 |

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

선택 사항: **Variables 탭**에 `AUTOPOST_KEYWORD`(매일 수집할 키워드, 기본 `경제`), `GEMINI_TEXT_MODEL`을 넣으면 바뀝니다.

## 2. 직접 실행해 보기

**Actions → 메타아재 카드뉴스 자동 발행 → Run workflow**
- 키워드·카드 수를 고르고 실행합니다.
- 처음엔 **"인스타에 올리지 않고 카드만 만들기"** 를 체크해서 테스트하세요.
- 끝나면 실행 화면 맨 아래 **Artifacts** 에서 카드 PNG와 `caption.txt`를 내려받을 수 있습니다.

## 3. 매일 자동 발행

매일 **오전 8시(한국시간)** 에 자동으로 실행됩니다 (GitHub 사정에 따라 조금 늦을 수 있음).
- 기사 팩트 부족, 대체 모델 사용, 품질 경고가 많으면 **발행하지 않고 빨간 ✗(실패)** 로 표시되며 이메일 알림이 옵니다.
- 이때는 Artifacts의 카드를 확인한 뒤 직접 올리거나, Run workflow에서 **"품질 검사에서 걸려도 발행하기"** 를 체크해 다시 실행하세요.

## 4. PC에서 카드 보면서 고치기 (스튜디오)

**Code → Download ZIP** → 압축 해제 → `studio` 폴더의 `스튜디오_실행.bat` 실행 → `.env.example`을 참고해 `.env`를 설정합니다. 자세한 내용은 [`studio/README.md`](studio/README.md)를 보세요.
