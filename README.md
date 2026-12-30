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

## 오늘의 카드뉴스 (2026-12-30 12:47 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 중견기업 경기전망 86.4로 하락

- 기사: [경제 허리 중견기업 내년 초 경기전망 '부정적'](https://www.yna.co.kr/view/AKR20261230063800003) · 연합뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 6811자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft01_05.png" width="150">
</p>

▶ [릴스 22초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 중견기업 경기전망 86.4로 하락 |
| 2 | 4분기 만에 꺾인 기업 체감경기 |
| 3 | 1년 내내 기준선 100 밑돌아 |
| 4 | 제조업과 비제조업 동반 위축세 |
| 5 | 자금난에 신규 투자·고용 위축 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 중견기업 경기전망 86.4 / 4분기 만에 하락세 돌아섰다
- 1. 한국중견기업연합회가 800곳을 조사한 결과 내년 1분기 경기전망지수가 86.4를 기록했습니다.  _(자막: 중견기업 경기전망지수 86.4 / 기업 800곳 대상 조사 결과 · 표정: `thinking`)_
- 2. 직전 분기보다 4.1포인트 떨어지며 4분기 만에 하락세로 꺾였습니다.  _(자막: 전분기 대비 4.1포인트 하락 / 4분기 만에 꺾인 체감경기 · 표정: `serious`)_
- 3. 제조업과 비제조업이 동반 위축된 가운데 자금전망지수가 6.6포인트 급락했습니다.  _(자막: 제조업·비제조업 동반 위축 / 자금전망지수 6.6포인트 급락 · 표정: `worried`)_
- 4. 결국 내수 부진과 자금난이 겹치면서 신규 투자와 고용이 위축될 우려가 커지고 있습니다.  _(자막: 내수 부진과 자금난 심화 / 신규 투자 및 고용 위축 우려 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 중견기업 경기전망 86.4로 하락
중견련이 800곳 조사 결과 발표

✔️ 4분기 만에 꺾인 기업 체감경기
✔️ 1년 내내 기준선 100 밑돌아
✔️ 제조업과 비제조업 동반 위축세
✔️ 자금난에 신규 투자·고용 위축

💬 메타아재 한마디: 거시 지표 훈풍에도 현장 기업 지갑은 꽁꽁
🗞️ 출처: 연합뉴스 · 2026-12-30 / 뉴스핌 · 2026-12-30 / 파이낸셜뉴스 · 2026-12-30
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #경제 #카드뉴스 #뉴스정리 #한국중견기업연합회 #중견기업800곳
```

</details>

---

### 2. [경제] 손훈모 순천시장, 첨단산업 육성 본격화

- 기사: [[신년인터뷰] 손훈모 순천시장 "방산·우주·반도체로 경제도시 성장"](https://www.yna.co.kr/view/AKR20261228105200054) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3194자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft02_05.png" width="150">
</p>

▶ [릴스 21초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 손훈모 순천시장, 첨단산업 육성 본격화 |
| 2 | 방산·우주·반도체로 경제도시 도약 |
| 3 | 정부 장관 만나 4대 현안 국비 건의 |
| 4 | 정부 재정 지원과 지역 성장의 시너지 |
| 5 | 순천사랑상품권 확대와 의료·교육 인프라 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 순천시 첨단산업 육성 / 100개 기업 1천개 일자리
- 1. 손훈모 순천시장이 방산과 우주, 반도체 산업을 육성한다고 밝혔습니다.  _(자막: 방산·우주·반도체 육성 / 미래 경제도시 도약 · 표정: `smile`)_
- 2. 소부장과 방산 클러스터를 구축해서 1천 개의 일자리를 만들 계획입니다.  _(자막: 소부장·방산 클러스터 / 일자리 1천개 창출 · 표정: `happy`)_
- 3. 특히 오는 2027년 9월에는 누리호 6호기에 큐브위성 순천 SAT가 탑재되어 발사됩니다.  _(자막: 2027년 9월 / 순천 SAT 누리호 탑재 · 표정: `surprised`)_
- 4. 이와 함께 3천억 원 규모의 순천사랑상품권 발행으로 민생경제 회복에도 나섭니다.  _(자막: 순천사랑상품권 / 3천억 원 발행 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 손훈모 순천시장, 첨단산업 육성 본격화
방산·우주·반도체로 100개 기업 유치 선언

✔️ 방산·우주·반도체로 경제도시 도약
✔️ 정부 장관 만나 4대 현안 국비 건의
✔️ 정부 재정 지원과 지역 성장의 시너지
✔️ 순천사랑상품권 확대와 의료·교육 인프라

💬 메타아재 한마디: 미래 산업과 정주 여건이 함께 크는 순천
🗞️ 출처: 연합뉴스 · 2026-12-30 / 투데이광주전남 · 2026-12-20 / KPI뉴스 · 2026-12-20
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: hyolee2 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #지역경제 #카드뉴스 #뉴스정리 #손훈모순천시장 #박홍근기획예산처장관
```

</details>

---

### 3. [AI] 인간은 멍청, 사업은 AI 몫

- 기사: [AI가 돈 벌고 인간은 노래?…메타 29세 AI 수장이 내다본 미래](https://www.msn.com/ko-kr/money/일반/ai가-돈-벌고-인간은-노래-메타-29세-ai-수장이-내다본-미래/ar-AA2kA0eZ) · 서울신문 on MSN
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 6292자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft03_05.png" width="150">
</p>

▶ [릴스 26초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261230/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 인간은 멍청, 사업은 AI 몫 |
| 2 | 실리콘밸리 비공개 행사 발언 유출 |
| 3 | 일자리는 AI에, 인간은 노래만? |
| 4 | 19세 창업부터 143억 달러 영입까지 |
| 5 | 기술 엘리트가 예고한 일자리 증발 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: "인간은 멍청, 사업은 AI 몫" / 메타 29세 수장의 폭탄 발언
- 1. 메타의 29세 AI 수장이 "인간은 멍청하다"며 비공개 폭탄 발언을 쏟아냈습니다.  _(자막: "인간은 정말 멍청하다" / 메타 29세 수장 폭탄 발언 · 표정: `surprised`)_
- 2. 외신에 따르면 그는 AI가 사업을 다 하고 인간은 노래나 부르게 될 거라 말했는데요.  _(자막: "사업은 AI가 더 잘해" / 인간은 노래나 부를 것 · 표정: `thinking`)_
- 3. 이 발언을 한 알렉산더 왕은 메타가 143억 달러를 투자해 영입한 거물입니다.  _(자막: 143억 달러 투자 영입 / 최연소 자수성가 억만장자 · 표정: `serious`)_
- 4. 그런데 다른 AI 엘리트들도 향후 사무직 일자리가 최대 절반 줄어든다고 경고했어요.  _(자막: 사무직 업무 자동화 경고 / 일자리 최대 절반 감소 · 표정: `worried`)_
- 5. 결국 청년층의 진입로가 막히면서 중산층이 텅 비게 될 거라는 우려가 커지고 있습니다.  _(자막: 청년층 진입로 차단 / 중산층 붕괴 위기 우려 · 표정: `sad`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 인간은 멍청, 사업은 AI 몫
메타 29세 AI 수장 알렉산더 왕의 폭탄 발언

✔️ 실리콘밸리 비공개 행사 발언 유출
✔️ 일자리는 AI에, 인간은 노래만?
✔️ 19세 창업부터 143억 달러 영입까지
✔️ 기술 엘리트가 예고한 일자리 증발

💬 메타아재 한마디: 기술 개발자가 먼저 일자리 종말을 경고한다
🗞️ 출처: 경향신문 · 2026-12-30 / 서울신문 · 2026-12-29
📷 사진: Meta Platforms, Inc. / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Charles Ransom Miller / Public domain / Wikimedia Commons
📷 사진: InvadingInvader / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #국제 #카드뉴스 #뉴스정리 #알렉산더왕 #메타
```

</details>

---

### 4. [AI] CES 2027 달군 K-혁신 기술

- 기사: [CES 2027 혁신상 과학학습 AI ‘에어노바’ 1월 6일 출시…"AI의 답변, 출처·근거도 확인"](https://www.dongascience.com/ko/news/81641) · 동아사이언스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 11790자
- ⚠️ 확인 필요 1건: '10만'이(가) 3장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | CES 2027 달군 K-혁신 기술 |
| 2 | 전파 로봇부터 AI까지 혁신상 수상 |
| 3 | 연구실 기술이 시장으로 나온 배경 |
| 4 | 수치로 입증한 한국 테크의 성과 |
| 5 | 글로벌 시장 진출과 교육 현장의 변화 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: CES 2027 빛낸 / 한국 테크 혁신상 휩쓸다
- 1. 미국 라스베이거스에서 열리는 CES 2027 개막을 앞두고 한국 기술들이 최고혁신상을 거머쥐었습니다.  _(자막: CES 2027 개막 앞두고 / 한국 기술 혁신상 수상 · 표정: `happy`)_
- 2. 전파 기반 센서로 3cm 정밀도를 자랑하는 밀리트랙과 AI 음원 편집 믹스룸 등이 세계적으로 인정받았어요.  _(자막: 밀리트랙과 믹스룸 등 / 세계적으로 인정받아 · 표정: `smile`)_
- 3. 특히 동아사이언스는 40년간 축적한 10만여 건의 기사를 학습한 과학 학습 AI 에어노바를 공개했습니다.  _(자막: 40년 10만 건 기사 학습 / 과학 학습 AI 에어노바 · 표정: `thinking`)_
- 4. 결국 연구실의 기술들이 시장으로 나와 글로벌 투자 유치와 교육 현장의 변화를 이끌어내고 있습니다.  _(자막: 연구실 기술이 시장으로 / 글로벌 투자 유치 타진 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 CES 2027 달군 K-혁신 기술
한국 기술이 CES 최고혁신상을 거머쥐었다

✔️ 전파 로봇부터 AI까지 혁신상 수상
✔️ 연구실 기술이 시장으로 나온 배경
✔️ 수치로 입증한 한국 테크의 성과
✔️ 글로벌 시장 진출과 교육 현장의 변화

💬 메타아재 한마디: 논문 속 연구가 산업 현장의 무기가 됐다
🗞️ 출처: 동아사이언스 · 2026-12-30 / 한국대학신문 · 2026-12-28 / 아이뉴스24 · 2026-12-29
📷 사진: Jack145945 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: revi / CC BY 2.0 kr / Wikimedia Commons

#메타아재 #IT과학 #카드뉴스 #뉴스정리 #KAIST #밀리트랙
```

</details>

---

### 5. [수도권 청약] 규제 피한 비규제지역으로 청약 136% 폭주

- 기사: [서울·경기 40곳 꽉 막혔는데…청약 136% 폭주한 지역은 어디?](https://www.mk.co.kr/news/realestate/12245011) · 매일경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11531자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 규제 피한 비규제지역으로 청약 136% 폭주 |
| 2 | 규제지역 확대되자 비규제지역으로 쏠림 |
| 3 | 대출 한도와 청약 요건에서 갈린 명암 |
| 4 | 거래량과 청약 경쟁률로 본 시장 변화 |
| 5 | 전국 미분양 증가와 내년 청약 시장 전망 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 규제 피한 비규제지역 / 청약 136% 폭주했어요
- 1. 정부가 서울과 경기 40곳을 규제지역으로 묶었습니다.  _(자막: 서울·경기 40곳 / 규제지역 지정 · 표정: `surprised`)_
- 2. 대출과 청약 문턱이 높아지면서 규제지역 거래량은 42.9% 급감했어요.  _(자막: 규제지역 거래량 / 42.9% 급감 · 표정: `worried`)_
- 3. 반면에 규제를 피한 비규제지역은 아파트 거래량이 50.8% 늘어났습니다.  _(자막: 비규제지역은 / 거래량 50.8% 증가 · 표정: `surprised`)_
- 4. 이 때문에 비규제지역의 1순위 청약 접수 건수는 136.3%나 폭주했어요.  _(자막: 1순위 청약 접수 / 136.3% 폭주 · 표정: `surprised`)_
- 5. 결국 전국 미분양 주택은 6만7412가구로 늘어나 꼼꼼한 확인이 필요합니다.  _(자막: 전국 미분양 주택 / 6만7412가구 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 규제 피한 비규제지역으로 청약 136% 폭주
수도권 규제 강화에 엇갈린 부동산 시장

✔️ 규제지역 확대되자 비규제지역으로 쏠림
✔️ 대출 한도와 청약 요건에서 갈린 명암
✔️ 거래량과 청약 경쟁률로 본 시장 변화
✔️ 전국 미분양 증가와 내년 청약 시장 전망

💬 메타아재 한마디: 금리 인상과 규제 속에 청약시장도 옥석 가리기 시작
🗞️ 출처: 매일경제 · 2026-12-29 / ETODAY · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Tdorante10 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Chongkian / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #정부 #국토교통부
```

</details>

---

### 6. [수도권 청약] 공급 늘어도 통장 안 썼다

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 12988자
- ⚠️ 확인 필요 5건: 2장 bullet '일반공급 물량은 4만4509가구로 1년 전보다 12.2% 증가'이 34자로 길다. 28자 / 4장 bullet '전체 공급의 1.2%인 상위 10개 공고에 접수 44.7% 집중'이 35자로 길다. 28 / 4장 bullet '서초구 아크로 드 서초는 30가구 모집에 1099.1대 1 기록'이 35자로 길다. 28

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급 늘어도 통장 안 썼다 |
| 2 | 공급 증가에도 청약 통장 급감 |
| 3 | 대출 문턱과 분양가 격차가 원인 |
| 4 | 상위 1% 공급에 45% 몰렸다 |
| 5 | 내년 공급 일정과 자금력 점검 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양 12% 늘었는데 / 1순위 청약은 33% 급감
- 1. 올해 수도권 일반공급 물량이 12.2% 늘어났습니다.  _(자막: 수도권 일반공급 / 12.2% 증가 · 표정: `thinking`)_
- 2. 그런데 1순위 청약 접수는 오히려 32.9%나 급감했어요.  _(자막: 1순위 청약 접수 / 32.9% 급감 · 표정: `surprised`)_
- 3. 대출 문턱이 높아지면서 초기 자금 부담이 커졌기 때문입니다.  _(자막: 대출 문턱 높아져 / 자금 부담 가중 · 표정: `serious`)_
- 4. 이 때문에 전체 공급의 1.2%에 불과한 상위 10개 공고에 접수 44.7%가 집중됐습니다.  _(자막: 상위 10개 공고에 / 청약 44.7% 집중 · 표정: `worried`)_
- 5. 결국 분양가와 대출 가능액을 꼼꼼히 따져보는 자금 중심 시장으로 변하고 있습니다.  _(자막: 자금 중심 시장으로 / 변화하는 분양시장 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급 늘어도 통장 안 썼다
수도권 분양 물량 12% 늘었지만 1순위 청약 33% 급감

✔️ 공급 증가에도 청약 통장 급감
✔️ 대출 문턱과 분양가 격차가 원인
✔️ 상위 1% 공급에 45% 몰렸다
✔️ 내년 공급 일정과 자금력 점검

💬 메타아재 한마디: 묻지마 청약 대신 내 자금력 먼저 꼼꼼히 계산할 때
🗞️ 출처: 조세금융신문 · 2026-12-11 / 아시아경제 · 2026-11-26
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mailolstar / CC0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #한국부동산원청약홈
```

</details>

---

### 7. [수도권 청약] 수도권 청약 시장 급랭

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 9385자
- ⚠️ 확인 필요 1건: 1장(표지) subtitle이 36자로 길다. 30자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 청약 시장 급랭 |
| 2 | 수도권 청약 한파 확산 |
| 3 | 금리 부담에 관망세 확산 |
| 4 | 지표로 본 분양시장 침체 |
| 5 | 내년 초까지 관망세 지속 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 청약시장 급랭 / 경기 2대 1 붕괴·서울 최저
- 1. 11월 경기 민간아파트 1순위 청약 경쟁률이 1.65대 1로 역대 최저치를 기록했습니다.  _(자막: 경기 청약 경쟁률 1.65대 1 / 역대 최저치 기록 · 표정: `surprised`)_
- 2. 서울 역시 31개월 만에 가장 낮은 경쟁률을 보이며 수도권 청약 한파가 거세지고 있어요.  _(자막: 서울 청약도 31개월 만에 최저 / 수도권 청약 한파 확산 · 표정: `serious`)_
- 3. 올해 기준금리가 3차례 오르면서 분양 이자를 감당하기 힘들어졌기 때문입니다.  _(자막: 올해 기준금리 3차례 인상 / 분양 이자 감당 곤란 · 표정: `thinking`)_
- 4. 결과적으로 전국 청약 접수 건수도 전월 대비 85.9퍼센트 급감했습니다.  _(자막: 전국 1순위 청약 접수 85.9% 급 / 관망세 확산 · 표정: `worried`)_
- 5. 추가 금리 인상 가능성 때문에 내년 초까지 실수요자들의 관망세가 이어질 전망입니다.  _(자막: 내년 초까지 관망세 지속 / 추가 인상 우려 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 청약 시장 급랭
경기 청약률 첫 2대 1 붕괴, 서울도 31개월 만에 최저치 기록

✔️ 수도권 청약 한파 확산
✔️ 금리 부담에 관망세 확산
✔️ 지표로 본 분양시장 침체
✔️ 내년 초까지 관망세 지속

💬 메타아재 한마디: 금리 부담에 청약 통장도 꽁꽁 얼어붙었다.
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18 / 브릿지경제 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원
```

</details>

---

### 8. [부동산 분양] 1월 아파트 분양 1만5878가구 쏟아진다

- 기사: [새해 분양시장 포문 '활짝'…1월 2만가구 쏟아진다](https://www.asiatime.co.kr/article/20261230500043) · 아시아타임즈
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 13505자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 1월 아파트 분양 1만5878가구 쏟아진다 |
| 2 | 새해 첫 달 23개 단지 공급 |
| 3 | 수도권 쏠림과 일정 이월 |
| 4 | 주요 지역별 공급 물량 현황 |
| 5 | 금리와 입지에 따른 청약 성적 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 새해 첫 달 1월 / 아파트 1.5만가구 쏟아진다
- 1. 새해 첫 달인 1월, 전국에 아파트 1만5878가구가 쏟아집니다.  _(자막: 1월 아파트 분양 / 1만5878가구 쏟아진다 · 표정: `happy`)_
- 2. 전년 동월과 비교하면 무려 73%나 증가한 수치인데요.  _(자막: 전년 동월 대비 / 73% 증가했습니다 · 표정: `surprised`)_
- 3. 올해 미뤄졌던 사업장 일정이 내년 초로 반영됐기 때문입니다.  _(자막: 올해 미뤄진 일정이 / 내년 초로 반영 · 표정: `thinking`)_
- 4. 특히 전체 물량의 73%가 수도권에 집중됐고 경기가 9504가구로 가장 많습니다.  _(자막: 수도권 73% 집중 / 경기가 가장 많아요 · 표정: `smile`)_
- 5. 다만 금리와 대출 규제로 단지별 입지에 따라 청약 성적은 갈릴 전망입니다.  _(자막: 금리와 대출 규제 속 / 입지별로 성적 갈려 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 1월 아파트 분양 1만5878가구 쏟아진다
수도권 중심으로 전년 동월 대비 73% 증가

✔️ 새해 첫 달 23개 단지 공급
✔️ 수도권 쏠림과 일정 이월
✔️ 주요 지역별 공급 물량 현황
✔️ 금리와 입지에 따른 청약 성적

💬 메타아재 한마디: 물량 늘어도 대출 규제와 입지 꼼꼼히 따져야 해
🗞️ 출처: 미디어스 · 2026-12-28
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #직방 #국토교통부
```

</details>

---

### 9. [부동산 분양] 내년 아파트 분양 18.6만호, 올해보다 줄어

- 기사: [내년 전국 민간아파트 분양 18만6천호…올해보다 3.5% 감소](https://www.yna.co.kr/view/AKR20261226048400003) · 연합뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 9031자
- ⚠️ 확인 필요 5건: 1장(표지) 제목이 25자로 길다. 22자 이내로 줄인다. / 4장 bullet '5007가구 - 수도권 최대인 서초구 디에이치반포124 규모'이 33자로 길다. 28자  / 5장 bullet '2017~2021년 연평균 실적인 26만9000가구의 70% 미만'이 36자로 길다. 2

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 아파트 분양 18.6만호, 올해보다 줄어 |
| 2 | 전국 민간 아파트 분양 물량 또 줄어든다 |
| 3 | 재건축 쏠림과 금리 상승이 발목 잡았다 |
| 4 | 숫자로 확인하는 내년 분양 시장 쏠림 현상 |
| 5 | 과거 평균치 미달, 착공 여부 직접 챙겨야 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 아파트 분양 18.6만호 / 올해보다 3.5% 줄어듭니다
- 1. 내년 전국 민간 아파트 분양 계획 물량이 18만6461가구로 집계됐습니다.  _(자막: 내년 분양 물량 / 18만6461가구 · 표정: `thinking`)_
- 2. 이는 올해 실제 실적인 19만3277가구보다 3.5% 감소한 수치입니다.  _(자막: 올해 실적보다 / 3.5% 감소 · 표정: `serious`)_
- 3. 기준금리가 연 3.25%로 오르고 대출 규제가 겹치면서 사업이 지연될 우려가 있습니다.  _(자막: 기준금리 연 3.25% / 대출 규제 영향 · 표정: `worried`)_
- 4. 특히 전체 물량의 55.8%가 정비사업에 집중돼 수도권 쏠림이 심해졌습니다.  _(자막: 정비사업 쏠림 심화 / 수도권 비중 절반 이상 · 표정: `thinking`)_
- 5. 결국 과거 연평균 실적의 70%에도 못 미쳐서 착공 여부를 꼼꼼히 챙겨야 합니다.  _(자막: 과거 평균의 70% 미만 / 착공 여부 점검 필요 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 아파트 분양 18.6만호, 올해보다 줄어
수도권과 정비사업 쏠림 심화로 물량 회복 지연

✔️ 전국 민간 아파트 분양 물량 또 줄어든다
✔️ 재건축 쏠림과 금리 상승이 발목 잡았다
✔️ 숫자로 확인하는 내년 분양 시장 쏠림 현상
✔️ 과거 평균치 미달, 착공 여부 직접 챙겨야

💬 메타아재 한마디: 계획 수치만 믿기보다 분기별 실착공 일정을 확인하자.
🗞️ 출처: 연합뉴스 · 2026-12-27 / 뉴스핌 · 2026-12-28 / 조선비즈 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Tdorante10 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #부동산114 #HDC랩스
```

</details>

---

### 10. [KBO] KBO 자회사 대표 해임

- 기사: [[단독] 근거도 없이 "내부고발했지?" '직장 내 괴롭힘 의혹' KBO 자회사 대표 해임, 팀장은 정직 6개월 징계](https://www.msn.com/ko-kr/news/national/단독-근거도-없이-내부고발했지-직장-내-괴롭힘-의혹-kbo-자회사-대표-해임-팀장은-정직-6개월-징계/ar-AA2kz82m) · 경향신문 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6330자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261230/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | KBO 자회사 대표 해임 |
| 2 | KBO 자회사 대표 해임과 팀장 정직 |
| 3 | 노동부 매뉴얼 개정과 조사 기준 강화 |
| 4 | 공정성 높이는 조사 절차와 기업 실무 |
| 5 | 조직 여건 점검과 내부 규정 정비 필요 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: KBO 자회사 대표 해임 / 직장 내 괴롭힘 혐의
- 1. 체육당국의 중징계 요구에 따라 KBO 자회사 대표이사가 직장 내 괴롭힘 혐의로 해임됐습니다.  _(자막: KBO 자회사 대표 해임 / 직장 내 괴롭힘 혐의 · 표정: `serious`)_
- 2. 함께 연루된 팀장도 정직 6개월 처분을 받았는데, 이 때문에 조직 내 갈등이 수면 위로 드러났습니다.  _(자막: 팀장 연루 정직 6개월 / 조직 내 갈등 발생 · 표정: `angry`)_
- 3. 고용노동부는 최근 예방 매뉴얼을 개정하고 사용자를 조사 과정에서 배제하는 등 절차를 강화했어요.  _(자막: 고용노동부 매뉴얼 개정 / 조사 과정 사용자 배제 · 표정: `thinking`)_
- 4. 결국 기업들은 개정된 기준에 맞춰 사내 규정을 점검하고 공정한 사건 처리를 마련해야 합니다.  _(자막: 기업들의 사내 규정 점검 / 공정한 사건 처리 마련 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 KBO 자회사 대표 해임
직장 내 괴롭힘 혐의로 중징계 처분

✔️ KBO 자회사 대표 해임과 팀장 정직
✔️ 노동부 매뉴얼 개정과 조사 기준 강화
✔️ 공정성 높이는 조사 절차와 기업 실무
✔️ 조직 여건 점검과 내부 규정 정비 필요

💬 메타아재 한마디: 괴롭힘 예방과 공정한 조사가 기업의 필수 과제
🗞️ 출처: 경향신문 · 2026-12-29 / 브릿지경제 · 2026-10-20

#메타아재 #사회이슈 #카드뉴스 #뉴스정리 #한국야구위원회 #조계원
```

</details>

---
