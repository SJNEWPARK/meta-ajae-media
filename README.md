# 메타아재 카드뉴스

메타아재(@metamon.zip) 카드뉴스를 매일 아침 7시에 만들고, 고른 것만 인스타그램에 올리는 저장소입니다.
청약 카드는 [meta-ajae-cheongyak](https://github.com/SJNEWPARK/meta-ajae-cheongyak) 저장소에 있어요.

> 처음 설정(키 넣기)과 자세한 사용법은 **[사용법.md](사용법.md)** 를 보세요.

## 인스타에 올리는 법

1. 위쪽 **[Actions](https://github.com/SJNEWPARK/meta-ajae-media/actions)** → 왼쪽 **카드뉴스 발행**
2. 오른쪽 **Run workflow** → 올릴 **번호** 입력 (예: `1` 또는 `1,3` — 한 번에 2개까지, 하루 2~3개 권장)
3. **올릴 형식**에서 `카드뉴스(여러 장)` 또는 `릴스(9:16 영상)` 선택
4. 초록색 **Run workflow** 클릭

> 릴스 영상은 **[Actions](https://github.com/SJNEWPARK/meta-ajae-media/actions)** → **릴스 만들기** 로 먼저 만듭니다 (초안마다 20~30초).
> Actions 목록에 **릴스 만들기**가 안 보이면 `studio/workflows/README.md` 를 보고 워크플로를 설치하세요.

> 인스타가 막지 않도록 한 번에 2개까지만, 5분 간격으로 올립니다. 최근 24시간 동안 청약 카드를 포함해 5개를 올렸으면 멈춥니다.
> 번호 대신 `확인` 을 넣으면 아무것도 올리지 않고 토큰 상태와 최근 올린 개수만 보여 줍니다.

---

## 오늘의 카드뉴스 (2026-12-11 21:20 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 햇반 30년, 1조5000억 노린다

- 기사: [[OECD 30년] ③ 성장 신화 넘어 다음 30년…한국 경제 대전환 과제](https://www.yna.co.kr/view/AKR20261210196900002) · 연합뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 10694자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft01_05.png" width="150">
</p>

▶ [릴스 23초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 햇반 30년, 1조5000억 노린다 |
| 2 | 출시 30년 맞은 햇반의 새 목표 |
| 3 | 백미 정체 뚫을 잡곡과 해외 전략 |
| 4 | 30년 동안 쌓아 올린 햇반 기록 |
| 5 | 단백쌀 신제품과 미국 생산 검토 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 출시 30년 맞은 햇반 / 2028년 1조5천억 목표
- 1. 국민 즉석밥 햇반이 출시 30년을 맞아 새로운 성장을 선언했습니다.  _(자막: 출시 30년 맞은 햇반 / 새로운 성장 선언 · 표정: `smile`)_
- 2. 그동안 판매된 누적 판매량만 무려 68억4000만개에 달해요.  _(자막: 30년간 누적 판매량 / 68억4000만개 돌파 · 표정: `surprised`)_
- 3. 그런데 국내 백미 시장이 정체되면서 잡곡밥과 미국 시장으로 눈을 돌렸습니다.  _(자막: 백미 시장 정체 극복 / 잡곡·미국 시장 공략 · 표정: `thinking`)_
- 4. 이 때문에 2028년까지 연매출 1조5000억원을 달성한다는 계획이에요.  _(자막: 2028년 연매출 목표 / 1조5000억원 달성 · 표정: `happy`)_
- 5. 결국 해외 매출 비중도 25%까지 끌어올리겠다고 밝혔습니다.  _(자막: 해외 매출 비중 확대 / 25%까지 끌어올린다 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 햇반 30년, 1조5000억 노린다
CJ제일제당 잡곡과 미국 시장 공략 선언

✔️ 출시 30년 맞은 햇반의 새 목표
✔️ 백미 정체 뚫을 잡곡과 해외 전략
✔️ 30년 동안 쌓아 올린 햇반 기록
✔️ 단백쌀 신제품과 미국 생산 검토

💬 메타아재 한마디: 포화된 내수를 넘어 찰진 밥맛으로 미국을 뚫는다
🗞️ 출처: ETODAY · 2026-10-25 / 전자신문 · 2026-10-25
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Hyeon-Jeong Suk / CC BY 2.0 / Wikimedia Commons
📷 사진: N509FZ / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #경제 #카드뉴스 #뉴스정리 #CJ제일제당
```

</details>

---

### 2. [경제] 성장률 4%대 전망과 825조 예산

- 기사: [경제·외교 성과 강조한 이재명 대통령… 양극화 극복 과제](https://www.msn.com/ko-kr/news/other/경제-외교-성과-강조한-이재명-대통령-양극화-극복-과제/ar-AA2jjgL1) · 시사위크 on MSN
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 6816자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft02_05.png" width="150">
</p>

▶ [릴스 31초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 성장률 4%대 전망과 825조 예산 |
| 2 | 국정 성과 발표와 예산안 의결 |
| 3 | 반도체 호조와 경기 격차의 누적 |
| 4 | 재정 확대와 부채 상환 시각차 |
| 5 | 수출 호조 속 민생 체감도 숙제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 연간 수출 1조 달러 / 825조 예산과 민생 과제
- 1. 언론 보도에 따르면 연간 수출 1조 달러를 넘기며 내년 성장률 4.1%가 전망됐습니다.  _(자막: 연간 수출 1조 달러 / 내년 성장률 4.1% 전망 · 표정: `happy`)_
- 2. 반도체 호조 덕분이지만, 3분기 가계 실질소득은 2.1% 감소해 체감 경기는 여전히 차갑습니다.  _(자막: 반도체 호조 속 / 가계 실질소득 2.1% 감소 · 표정: `worried`)_
- 3. 이 때문에 국회는 민생 안정을 위해 전년보다 13.3% 늘어난 825조 원 예산을 확정했어요.  _(자막: 2027년 예산 확정 / 825조 원 · 13.3% 증액 · 표정: `serious`)_
- 4. 그런데 국민의힘은 초과세수를 1,509조 원대의 국가채무 상환에 써야 한다고 맞섰어요.  _(자막: 여야 엇갈린 시각 / 국가채무 상환 우선 주장 · 표정: `thinking`)_
- 5. 결국 정부가 실용 외교와 함께 소득 격차를 줄이는 '모두의 성장'을 이끌지가 핵심 과제입니다.  _(자막: 실용 국익 외교와 / '모두의 성장' 과제 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 성장률 4%대 전망과 825조 예산
정부 국정운영 발표와 민생 지표 과제를 언론 보도로 살피다

✔️ 국정 성과 발표와 예산안 의결
✔️ 반도체 호조와 경기 격차의 누적
✔️ 재정 확대와 부채 상환 시각차
✔️ 수출 호조 속 민생 체감도 숙제

💬 메타아재 한마디: 거시 성장과 실질소득 격차 해소가 과제다
🗞️ 출처: 시사프리즘 · 2026.12.11 / 파이낸셜뉴스 · 2026.12.04 / 시사위크 · 2026.12.10
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: AnbyG / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #경제정책 #카드뉴스 #뉴스정리 #이재명대통령 #정부
```

</details>

---

### 3. [AI] 전국민 AI 경진대회 성황리 폐막

- 기사: ['500만명 참여' 전국민 AI 경진대회…내년엔 에이전트로 확대](https://www.yna.co.kr/view/AKR20261211030300017) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 3691자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft03_05.png" width="150">
</p>

▶ [릴스 18초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261211/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 전국민 AI 경진대회 성황리 폐막 |
| 2 | 목표 웃돈 500만명 참여와 축제 개막 |
| 3 | 출범부터 DDP 페스티벌까지의 과정 |
| 4 | 공공기관과 민관이 함께 만든 성과 |
| 5 | 내년 AI 에이전트 도입과 외연 확대 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 500만명 참여 AI 경진대회 / 내년엔 에이전트로 확대
- 1. 올해 3월에 출범한 전국민 AI 경진대회에 약 500만 명이 참여했습니다.  _(자막: 전국민 AI 경진대회 / 약 500만 명 참여 · 표정: `surprised`)_
- 2. 당초 목표였던 200만 명을 크게 웃도는 성과를 기록했어요.  _(자막: 당초 목표 200만 명 / 크게 웃도는 성과 · 표정: `happy`)_
- 3. 민관 기업 30여 곳이 협력해 60여 개의 대회를 성공적으로 운영했습니다.  _(자막: 민관 기업 30여 곳 협력 / 60여 개 대회 운영 · 표정: `thinking`)_
- 4. 과기정통부는 내년에 AI 에이전트 대회를 신설해 온라인 참여 기회를 넓힐 계획입니다.  _(자막: 내년 AI 에이전트 신설 / 온라인 참여 확대 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 전국민 AI 경진대회 성황리 폐막
목표치의 2배 넘는 500만명 참여

✔️ 목표 웃돈 500만명 참여와 축제 개막
✔️ 출범부터 DDP 페스티벌까지의 과정
✔️ 공공기관과 민관이 함께 만든 성과
✔️ 내년 AI 에이전트 도입과 외연 확대

💬 메타아재 한마디: 내년엔 더 깊이 있는 AI 도전에 기대가 모인다
🗞️ 출처: 연합뉴스 · 2026-12-11 / 디지털투데이 · 2026-12-11
📷 사진: Eugene Lim / CC BY 2.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #과학기술정보통신부 #배경훈부총리겸과기정통부장관
```

</details>

---

### 4. [AI] AI 열풍 뒤에 쌓인 빚, 청구일이 다가온다

- 기사: [AI 열풍 뒤에 쌓인 빚…청구일이 다가오고 있다](https://www.hani.co.kr/arti/science/future/1291563.html) · 한겨레
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 5454자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI 열풍 뒤에 쌓인 빚, 청구일이 다가온다 |
| 2 | AI 효과 보이지 않는 95%와 빚의 질주 |
| 3 | 영업 현금 흐름 대신 회사채와 순환 금융 |
| 4 | 시가총액과 설비투자에서 가장 높은 AI 비중 |
| 5 | 이자의 날 전에 던질 세 질문 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI 투자 붐 뒤에 쌓인 빚 / 2026년 청구일이 다가온다
- 1. AI 인프라 투자는 붐 시작 이후 3년 만에 네 배로 늘었습니다.  _(자막: 투자 붐 시작 3년 만에 / 네 배로 늘어난 인프라 · 표정: `thinking`)_
- 2. 하지만 조사 대상 조직의 약 95%는 AI 효과가 손익에 미미합니다.  _(자막: 조사 대상의 약 95% / 손익 효과는 미미해요 · 표정: `worried`)_
- 3. 이 때문에 2026년 8월까지 빅테크의 회사채 발행은 2200억달러를 돌파했습니다.  _(자막: 회사채 발행 급증 / 2200억달러 돌파 · 표정: `serious`)_
- 4. 결국 오픈AI는 분기 영업손실이 100억달러를 넘으며 우려를 키우고 있습니다.  _(자막: 오픈AI 분기 영업손실 / 100억달러 넘어 · 표정: `angry`)_
- 5. 이 가치가 이야기에서 오는지 현금에서 오는지 스스로 점검해야 합니다.  _(자막: 이야기에서 올까 / 현금에서 올까 점검 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI 열풍 뒤에 쌓인 빚, 청구일이 다가온다
주가 뒤에 숨겨진 빚과 투자금 회수의 진실

✔️ AI 효과 보이지 않는 95%와 빚의 질주
✔️ 영업 현금 흐름 대신 회사채와 순환 금융
✔️ 시가총액과 설비투자에서 가장 높은 AI 비중
✔️ 이자의 날 전에 던질 세 질문

💬 메타아재 한마디: 주가는 마음을 바꿔도 이자를 낼 날은 다가온다
🗞️ 출처: 한겨레 · 2026-12-11
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: IMarcoHerrera / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: JPxG / Public domain / Wikimedia Commons
📷 사진: Unknown author Unknown author / Public domain / Wikimedia Commons

#메타아재 #증권경제 #카드뉴스 #뉴스정리 #빅테크 #국제결제은행BIS
```

</details>

---

### 5. [수도권 청약] 공급 늘어도 청약 줄었다

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11846자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급 늘어도 청약 줄었다 |
| 2 | 수도권 일반공급 12% 증가 |
| 3 | 청약 신청 33% 급감한 이유 |
| 4 | 지역별로 엇갈린 청약 성적 |
| 5 | 자금 중심 시장으로 바뀐다 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 공급 느는데 청약은 뚝 / 28만 건 접수 '수도권 엇박자'
- 1. 수도권 아파트 분양 공급은 늘었는데 1순위 청약 접수는 33%나 줄어들었습니다.  _(자막: 공급 12% 늘었지만 / 청약 접수는 33% 급감 · 표정: `surprised`)_
- 2. 분양가가 오른 데다 대출 규제가 겹치면서 청약자들의 자금 부담이 커졌기 때문입니다.  _(자막: 분양가 상승·대출 규제 / 자금 부담 크게 늘어 · 표정: `thinking`)_
- 3. 실제로 일반공급은 4만 4509가구로 늘었지만 청약 신청은 28만여 건에 그쳤습니다.  _(자막: 일반공급 4만 가구 돌파 / 신청은 28만 건 그쳐 · 표정: `serious`)_
- 4. 그런데 서초구 아크로드서초는 1099.1대 1을 기록하며 쏠림이 뚜렷했습니다.  _(자막: 아크로드서초 청약 / 1099.1대 1 쏠림 심화 · 표정: `surprised`)_
- 5. 결국 분양시장은 당첨보다 대출과 상환 능력을 따지는 자금 중심 시장으로 바뀌었습니다.  _(자막: 상환 능력 따지는 / 자금 중심 시장 변화 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급 늘어도 청약 줄었다
2026년 수도권 청약시장 엇박자의 진실

✔️ 수도권 일반공급 12% 증가
✔️ 청약 신청 33% 급감한 이유
✔️ 지역별로 엇갈린 청약 성적
✔️ 자금 중심 시장으로 바뀐다

💬 메타아재 한마디: 분양가와 대출 여건이 청약을 가르는 기준
🗞️ 출처: 조세금융신문 · 서울신문 · ETODAY / 2026-12-11
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Brian242 / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #리얼투데이
```

</details>

---

### 6. [수도권 청약] 수도권에 1671가구 청약 집중

- 기사: [12월 셋째 주 전국 8곳 청약…서초·용인 등 수도권 대거 출격](https://www.msn.com/ko-kr/money/일반/12월-셋째-주-전국-8곳-청약-서초-용인-등-수도권-대거-출격/ar-AA2jjGWO) · 파이낸셜뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3793자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 ajae_line이 17자로 길다. 14자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권에 1671가구 청약 집중 |
| 2 | 전국 8곳에서 총 1821가구 청약 진행 |
| 3 | 서초 롯데캐슬부터 고덕까지 일정이 줄줄이 |
| 4 | 강남권 소형 신축과 반도체 배후단지로 관심 |
| 5 | 강남권 소형 단지와 배후단지 청약 성적 주목 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 12월 셋째 주 1821가구 청약 / 수도권 91.8% 집중 출격
- 1. 이번 주 전국 8곳에서 총 1821가구 청약이 진행됩니다.  _(자막: 전국 8곳에서 / 1821가구 청약 · 표정: `surprised`)_
- 2. 이 중 91.8%에 달하는 물량이 수도권에 집중됐어요.  _(자막: 물량의 91.8%가 / 수도권에 집중 · 표정: `thinking`)_
- 3. 특히 서초 롯데캐슬 아트팰리스와 용인반도체클러스터 단지가 포함됐습니다.  _(자막: 서초 롯데캐슬 / 용인 등 대거 출격 · 표정: `smile`)_
- 4. 분양가상한제 적용 단지와 배후단지로 관심이 쏠리고 있어요.  _(자막: 분양가상한제 단지 / 실수요자 관심 집중 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권에 1671가구 청약 집중
서초·용인 등 분양가상한제 단지 대거 출격

✔️ 전국 8곳에서 총 1821가구 청약 진행
✔️ 서초 롯데캐슬부터 고덕까지 일정이 줄줄이
✔️ 강남권 소형 신축과 반도체 배후단지로 관심
✔️ 강남권 소형 단지와 배후단지 청약 성적 주목

💬 메타아재 한마디: 연말 수도권 알짜 청약 시장의 열기가 이어지는 중
🗞️ 출처: 파이낸셜뉴스 · 2026-12-10 / 위클리오늘 · 2026-12-11
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jacob Ljørring / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: 안우석 / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #부동산청약 #카드뉴스 #뉴스정리 #리얼투데이 #롯데건설
```

</details>

---

### 7. [수도권 청약] 수도권 공공주택 5.6만가구 청약

- 기사: [내년 수도권 공공주택 5.6만가구 청약…미분양 매입확약 민간택지 첫 적용](https://www.asiae.co.kr/article/2026112613203188582) · 아시아경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 4192자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 공공주택 5.6만가구 청약 |
| 2 | 내년 수도권 공공주택 5.6만가구 모집 |
| 3 | 전세 주기 맞춘 임대 모집과 민간 공급 |
| 4 | 국토부의 공급 속도전과 서울시의 신중론 |
| 5 | 수도권 미분양 매입과 서울 아파트값 안정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공공주택 5.6만가구 청약 / 미분양 매입확약 민간택지 첫 적용
- 1. 국토교통부가 내년 수도권 공공주택 5만6000가구 입주자 모집 계획을 발표했습니다.  _(자막: 수도권 공공주택 청약 / 5만6000가구 모집 · 표정: `surprised`)_
- 2. 공공분양 3만5000가구와 공공임대 2만1000가구로 구성되어 최근 5년 평균 대비 2배 수준으로 확대됩니다.  _(자막: 분양 3만5천가구 / 임대 2만1천가구 · 표정: `thinking`)_
- 3. 이 때문에 공공임대 청약을 2년 6개월 전으로 앞당겨 입주 시기를 보장할 계획입니다.  _(자막: 공공임대 청약 시기 / 2년 6개월 앞당겨 · 표정: `serious`)_
- 4. 결국 민간 착공을 유도하기 위해 규제지역 민간택지 미분양을 최대 90%까지 LH가 매입합니다.  _(자막: LH 미분양 매입 / 분양가의 최대 90% · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 공공주택 5.6만가구 청약
민간택지 미분양 매입확약 첫 적용

✔️ 내년 수도권 공공주택 5.6만가구 모집
✔️ 전세 주기 맞춘 임대 모집과 민간 공급
✔️ 국토부의 공급 속도전과 서울시의 신중론
✔️ 수도권 미분양 매입과 서울 아파트값 안정

💬 메타아재 한마디: 공급 확대와 매입확약으로 시장 불안을 잡는다.
🗞️ 출처: 아시아경제 · 2026-11-26
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산정책 #카드뉴스 #뉴스정리 #국토교통부 #김이탁국토교통부제1차관
```

</details>

---

### 8. [부동산 분양] 알아보기만 해도 쌓인다

- 기사: [“알아보기만 해도 쌓인다”… 미들맨2.0, 분양 앱에 리워드 도입](https://www.etnews.com/20261208000125) · 전자신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1050자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 알아보기만 해도 쌓인다 |
| 2 | 분양 정보 탐색에 리워드 도입 |
| 3 | 발로 뛰며 찾은 고객의 불편함 |
| 4 | 소모적 시간 줄이고 혜택으로 |
| 5 | 12월 모바일 앱 무료 출시 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 알아보기만 해도 쌓인다 / 분양 앱 미들맨 2.0 출시
- 1. 태성에이치에스가 12월 분양 정보 탐색에 포인트를 적립해주는 미들맨 2.0을 출시했습니다.  _(자막: 분양 앱 미들맨 2.0 출시 / 알아보기만 해도 쌓인다 · 표정: `surprised`)_
- 2. 실제 분양 계약 여부와 상관없이 초기 단계부터 혜택을 받을 수 있는 구조인데요.  _(자막: 계약 여부 상관없이 / 초기부터 혜택 제공 · 표정: `thinking`)_
- 3. 태성에이치에스는 1년간 전국 현장을 순회하며 고객의 불편함을 직접 확인했습니다.  _(자막: 1년간 전국 현장 순회 / 고객 불편함 해소 · 표정: `serious`)_
- 4. 이 때문에 묻고 비교하는 활동이 그대로 돌아오는 합리적인 서비스를 경험할 수 있습니다.  _(자막: 비교하는 활동이 / 혜택으로 돌아온다 · 표정: `happy`)_
- 5. 2026년 국토교통부 우수 부동산서비스 사업자 인증을 받은 애플리케이션은 무료로 제공됩니다.  _(자막: 국토교통부 인증 획득 / 애플리케이션 무료 제공 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 알아보기만 해도 쌓인다
태성에이치에스, 분양 앱 미들맨 2.0에 리워드 도입

✔️ 분양 정보 탐색에 리워드 도입
✔️ 발로 뛰며 찾은 고객의 불편함
✔️ 소모적 시간 줄이고 혜택으로
✔️ 12월 모바일 앱 무료 출시

💬 메타아재 한마디: 국토부 인증 받은 플랫폼의 새로운 시도
🗞️ 출처: 전자신문 · 2026-12-08
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Ka Kit Pang / CC BY 3.0 / Wikimedia Commons
📷 사진: Jacob Ljørring / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산테크 #카드뉴스 #뉴스정리 #태성에이치에스 #이주희
```

</details>

---

### 9. [부동산 분양] 규제지역 미분양, LH가 최대 100% 매입

- 기사: [규제지역 미분양, LH가 사준다…분양가·감정가 중 낮은 가격 최대 100% 보장 [부동산360]](https://www.msn.com/ko-kr/news/other/규제지역-미분양-lh가-사준다-분양가-감정가-중-낮은-가격-최대-100-보장-부동산360/ar-AA2jeTsk) · 헤럴드경제 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5519자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 bullet '서울 주택분 종부세 대상 45만 9263명으로 40.1% 급증'이 34자로 길다. 28자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 규제지역 미분양, LH가 최대 100% 매입 |
| 2 | 수도권 미분양 LH 매입확약 시행 |
| 3 | 착공 부진과 세금·금리 이중 압박 |
| 4 | 사업자 안전망 확보와 적정성 심사 |
| 5 | 주택공급 통합지원센터 가동 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 규제지역 미분양 주택 / LH가 최대 100% 매입
- 1. 정부가 수도권 민간택지 미분양 주택을 LH가 최대 100% 매입하기로 했습니다.  _(자막: 수도권 민간택지 미분양 / LH가 최대 100% 매입 · 표정: `surprised`)_
- 2. 분양가와 감정가 중 낮은 가격을 기준으로 삼아 사업자들의 안전망을 확보합니다.  _(자막: 분양가·감정가 중 낮은 가격 / 사업자 안전망 확보 · 표정: `thinking`)_
- 3. 최근 수도권 착공 물량이 목표의 절반 수준에 그치고 금리 압박까지 겹쳤기 때문입니다.  _(자막: 착공 물량 목표의 절반 / 금리 압박까지 겹쳐 · 표정: `serious`)_
- 4. 결국 PF 조달이 원활해져 적기 착공이 이뤄질 수 있도록 지원을 강화합니다.  _(자막: PF 조달 원활화로 / 적기 착공 유도 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 규제지역 미분양, LH가 최대 100% 매입
정부, 주택공급 지원방안 발표와 통합지원센터 출범

✔️ 수도권 미분양 LH 매입확약 시행
✔️ 착공 부진과 세금·금리 이중 압박
✔️ 사업자 안전망 확보와 적정성 심사
✔️ 주택공급 통합지원센터 가동

💬 메타아재 한마디: 미분양 매입확약으로 공급 불안이 해소될지 지켜본다.
🗞️ 출처: 헤럴드경제 · 2026-12-09 / 서울경제 · 2026-11-27 / 파이낸셜뉴스 · 2026-12-10
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Narubaru7 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산정책 #카드뉴스 #뉴스정리 #국토교통부 #한국토지주택공사LH
```

</details>

---

### 10. [KBO] 허구연 총재, 도쿄에서 故 장훈 추모

- 기사: [KBO 허구연 총재, 불멸의 3085안타 전설 故 장훈 추도식 참석…日 NPB 사카키바라 커미셔너와 회동](https://www.msn.com/ko-kr/sports/baseball/kbo-허구연-총재-불멸의-3085안타-전설-故-장훈-추도식-참석-日-npb-사카키바라-커미셔너와-회동/ar-AA2jkqgx) · 스포츠서울 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 1994자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261211/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 허구연 총재, 도쿄에서 故 장훈 추모 |
| 2 | 허구연 총재, 1박 2일 일정으로 도쿄 방문 |
| 3 | 한국 야구 발전에 기여한 故 장훈의 발자취 |
| 4 | 한일 대표팀 교류전 정례화에 뜻 모아 |
| 5 | 아시아 야구 동반 발전의 발판 마련 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 허구연 총재, 도쿄 방문 / 故 장훈 추모와 日 회동
- 1. KBO 허구연 총재가 12월 9일부터 1박 2일 일정으로 일본 도쿄를 방문했습니다.  _(자막: 허구연 총재 도쿄 방문 / 12월 9일 일정 시작 · 표정: `thinking`)_
- 2. 재일동포 야구 영웅이자 일본 통산 3085안타의 전설인 故 장훈의 추도식에 참석했는데요.  _(자막: 故 장훈 추도식 참석 / 통산 3085안타 전설 · 표정: `sad`)_
- 3. 이후 NPB 사카키바라 커미셔너와 공식 회동을 진행했습니다.  _(자막: NPB 커미셔너 회동 / 한일 야구 교류 논의 · 표정: `smile`)_
- 4. 양국 수장은 한일 대표팀 간 교류전을 포함한 국제 경기 정례화에 뜻을 모았습니다.  _(자막: 한일 대표팀 교류전 / 국제 경기 정례화 · 표정: `happy`)_
- 5. 결국 아시아 야구의 동반 발전을 위해 지속적인 소통을 이어가기로 했습니다.  _(자막: 아시아 야구 동반 발전 / 지속적인 소통 협력 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 허구연 총재, 도쿄에서 故 장훈 추모
NPB 커미셔너와 만나 한일 야구 교류 논의

✔️ 허구연 총재, 1박 2일 일정으로 도쿄 방문
✔️ 한국 야구 발전에 기여한 故 장훈의 발자취
✔️ 한일 대표팀 교류전 정례화에 뜻 모아
✔️ 아시아 야구 동반 발전의 발판 마련

💬 메타아재 한마디: 한일 야구의 전설을 기리며 미래로 나아가는 발걸음
🗞️ 출처: 스포츠서울 · 2026-12-10 / 스페셜타임스 · 2026-12-11 / 머니투데이 · 2026-12-11

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #허구연 #장훈
```

</details>

---
