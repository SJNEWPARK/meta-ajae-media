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

## 오늘의 카드뉴스 (2026-12-07 13:35 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 내년 경제 3.9% 성장 전망

- 기사: [한경연 "내년 韓 경제성장률 3.9% 전망…반도체 빼면 1.6%"](https://www.news1.kr/industry/general-industry/6377468) · 뉴스1
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6865자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft01_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 경제 3.9% 성장 전망 |
| 2 | 16년 만에 2년 연속 3.5% 성장 도전 |
| 3 | 반도체 슈퍼사이클이 만든 착시와 쏠림 |
| 4 | 한경연이 발표한 내년 경제 지표 핵심 3가지 |
| 5 | 반도체 쏠림 속에서 지켜봐야 할 리스크 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 경제 3.9% 성장 / 반도체 빼면 1.6%로 뚝
- 1. 내년 한국 경제성장률이 3.9%까지 오른다는 깜짝 전망이 나왔습니다.  _(자막: 내년 성장률 3.9% 전망 / 16년 만의 대기록 · 표정: `surprised`)_
- 2. 반도체 슈퍼사이클 덕분에 수출은 7%, 설비투자는 7.1%나 늘어난 덕분인데요.  _(자막: 반도체 호황 덕분 / 수출 7%·투자 7.1% 증가 · 표정: `thinking`)_
- 3. 그런데 반도체를 쏙 빼고 보면 내년 성장률은 1.6%로 뚝 떨어집니다.  _(자막: 반도체 빼면 1.6%로 뚝 / 체감경기는 제자리걸음 · 표정: `worried`)_
- 4. 결국 반도체와 다른 업종 사이의 성장률 격차가 2.3%포인트까지 벌어지는 셈이죠.  _(자막: 반도체 쏠림 심화 / 성장률 격차 2.3%p · 표정: `serious`)_
- 5. 반도체 가격이 급락하면 제조업 전체가 흔들릴 수 있어 철저한 대비가 필요합니다.  _(자막: 반도체 가격 급락하면 / 제조업 타격 우려 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 경제 3.9% 성장 전망
반도체 빼면 체감경기는 1.6%로 뚝

✔️ 16년 만에 2년 연속 3.5% 성장 도전
✔️ 반도체 슈퍼사이클이 만든 착시와 쏠림
✔️ 한경연이 발표한 내년 경제 지표 핵심 3가지
✔️ 반도체 쏠림 속에서 지켜봐야 할 리스크

💬 메타아재 한마디: 성장의 높이를 넓이로 바꾸는 투자가 시급하다
🗞️ 출처: 뉴스1 · 2026-12-06 / 뉴시스 · 2026-12-07 / 머니투데이 · 2026-12-07
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: kallerna / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Andrus Uuetalu / CC BY-SA 3.0 ee / Wikimedia Commons
📷 사진: STMicroelectronics (original work) Una t / CC BY 3.0 / Wikimedia Commons

#메타아재 #경제전망 #카드뉴스 #뉴스정리 #한국경제연구원 #정철
```

</details>

---

### 2. [경제] 수중드론 띄워 뱃속까지 뒤진다

- 기사: ["10년째 못 팔고 있다"...김치로 3100억 번 홍진경 "주식은 -97%" 충격 고백](https://www.fnnews.com/section/002008000) · 파이낸셜뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 1건 / 본문 6000자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft02_05.png" width="150">
</p>

▶ [릴스 24초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수중드론 띄워 뱃속까지 뒤진다 |
| 2 | 외항선 바닥까지 수색 나선 해경 |
| 3 | 톤 단위로 커진 은밀한 바다 밀수 |
| 4 | 통계로 드러난 해상 마약 실태 |
| 5 | 바닷길 틀어막아 유입 원천 봉쇄 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수중드론 띄워 뱃속 뒤진다 / 1.7톤 코카인 밀수에 해경 전면전
- 1. 해경이 수중드론과 잠수대원을 투입해 외항선 바닥까지 뒤지기로 했습니다.  _(자막: 수중드론·잠수대원 투입 / 외항선 바닥 불시 검색 · 표정: `surprised`)_
- 2. 배 밑바닥 해수 유입구에 마약을 숨겨 들여오는 수법이 늘었기 때문인데요.  _(자막: 선박 바닥 해수 유입구에 / 은밀히 마약 숨겨 밀수 · 표정: `thinking`)_
- 3. 코카인 적발량은 부산항 35kg에서 지난해 강릉 옥계항 1.7t까지 폭증했습니다.  _(자막: 35kg서 1.7t으로 / 톤 단위로 커진 밀수 · 표정: `worried`)_
- 4. 결국 단속이 710건으로 급증하자 내년 1분기 전담 마약수사과도 신설합니다.  _(자막: 단속 173건서 710건으로 / 전담 마약수사과 신설 · 표정: `serious`)_
- 5. 하만식 청장은 바다를 통한 마약 유입을 원천 봉쇄하겠다고 밝혔습니다.  _(자막: 해상 마약 유입 원천 봉쇄 / 바닷길 밀수 전면전 선포 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수중드론 띄워 뱃속까지 뒤진다
해경, 대형화된 해상 마약 밀수와 전면전 선포

✔️ 외항선 바닥까지 수색 나선 해경
✔️ 톤 단위로 커진 은밀한 바다 밀수
✔️ 통계로 드러난 해상 마약 실태
✔️ 바닷길 틀어막아 유입 원천 봉쇄

💬 메타아재 한마디: 바다를 통한 대규모 마약 밀수, 확실히 뿌리뽑길
🗞️ 출처: 파이낸셜뉴스 · 2026-12-07
📷 사진: Narubaru7 / CC BY 4.0 / Wikimedia Commons
📷 사진: U.S. Navy photo by Chief Photographer's  / Public domain / Wikimedia Commons
📷 사진: Bergmann from jawp / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #해양경찰청 #하만식해양경찰청장
```

</details>

---

### 3. [AI] SK브로드밴드, 전 과정 AI로 재설계

- 기사: [고객 검색부터 사내 업무까지 AI로...SK브로드밴드의 AX 전환](https://www.msn.com/ko-kr/news/other/고객-검색부터-사내-업무까지-ai로-sk브로드밴드의-ax-전환/ar-AA2iZp2a) · 인사이트 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1581자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft03_05.png" width="150">
</p>

▶ [릴스 32초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261207/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | SK브로드밴드, 전 과정 AI로 재설계 |
| 2 | SK브로드밴드, 2027년 AX추진실 신설 |
| 3 | 고객 접점 혁신 위한 AI 적용 확대 |
| 4 | 네트워크 품질 관리와 사내 업무 혁신 |
| 5 | CEO 직속 AI 보드로 조직 전환 가속 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: SK브로드밴드 전사 AI 전환 / 상품부터 조직까지 AX 추진
- 1. SK브로드밴드가 상품부터 조직까지 전 과정을 인공지능 중심으로 바꾸는 AX 전환에 나섭니다.  _(자막: SK브로드밴드 / 전사 AI 전환 · 표정: `smile`)_
- 2. 이에 따라 2027년에는 AX추진실을 신설하고 온라인 고객 서비스에 AI 검색을 도입하기로 했어요.  _(자막: 2027년 AX추진실 신설 / AI 검색 도입 · 표정: `thinking`)_
- 3. 실제로 AI 챗봇이 전체 문의의 약 93%를 직접 처리하고, B tv 에이닷 누적 이용은 1억 4000만 건을 돌파했습니다.  _(자막: AI 챗봇 93% 처리 / 에이닷 1억 4천만 건 · 표정: `surprised`)_
- 4. 또한 AQUA 시스템이 매일 22억 건의 데이터를 분석하며 네트워크 품질을 관리하고 있어요.  _(자막: AQUA 시스템 / 매일 22억건 분석 · 표정: `serious`)_
- 5. 결국 CEO 직속 AI 보드와 함께 50여 개의 AI 에이전트를 실제 업무에 적극 활용하게 됩니다.  _(자막: CEO 직속 AI 보드 / AI 에이전트 50여개 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 SK브로드밴드, 전 과정 AI로 재설계
상품부터 조직까지 AI 네이티브 전환 선언

✔️ SK브로드밴드, 2027년 AX추진실 신설
✔️ 고객 접점 혁신 위한 AI 적용 확대
✔️ 네트워크 품질 관리와 사내 업무 혁신
✔️ CEO 직속 AI 보드로 조직 전환 가속

💬 메타아재 한마디: 상품 추가를 넘어 조직 전반을 AI로 재설계하는 중
🗞️ 출처: 인사이트 on MSN · 2026-12-06 / 서울신문 · 2026-08-13
📷 사진: SK Broadband / Public domain / Wikimedia Commons
📷 사진: JPxG / Public domain / Wikimedia Commons
📷 사진: Alan Levine from United States / CC BY 2.0 / Wikimedia Commons

#메타아재 #산업기업 #카드뉴스 #뉴스정리 #SK브로드밴드 #SK브로드밴드AI보드
```

</details>

---

### 4. [AI] AI 비서 민원에 시달리는 상담사들

- 기사: [AI비서 전화 민원에 스트레스 호소하는 상담원들..."자괴감 느껴" - YTN](https://news.google.com/rss/articles/CBMiXkFVX3lxTE9nbE9NVFBCQjl2M0FiZUtFN3lVM0phT0xYaDJ4YUk3RjU4elQ1ZkhGTUVLVm9UMkp3cERSQ0Y3VmtmTVFlYVVnRnNXaFZRM3NqQXRNR3dBUkdrbmdnbHc?oc=5) · YTN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3727자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI 비서 민원에 시달리는 상담사들 |
| 2 | AI 비서 대신 통화와 한숨 소리 |
| 3 | 소모적 질문으로 통화 수 분 소요 |
| 4 | 통화 종료 소요 시간과 대응 지침 |
| 5 | 지자체 가이드라인 검토와 대책 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 상담사 울리는 AI 비서 / 악성 민원 변질에 비상
- 1. 요즘 사용자 대신 공공기관에 전화하는 AI 비서가 등장해 논란입니다.  _(자막: 공공기관에 전화하는 / AI 비서의 등장 · 표정: `surprised`)_
- 2. 그런데 이 AI가 한숨을 쉬거나 소모적인 질문을 쏟아내며 전화를 끊지 않는다고 해요.  _(자막: 한숨 쉬고 안 끊는 / AI 비서의 수법 · 표정: `angry`)_
- 3. 실제로 AI 비서 전화를 끊는 데만 3에서 5분가량이 소요되기도 했습니다.  _(자막: 통화 종료에만 / 3~5분 소요 · 표정: `serious`)_
- 4. 이 때문에 현장 상담원들은 사람이 아닌 AI를 상대하며 큰 자괴감을 호소하고 있어요.  _(자막: 상담원들이 겪는 / 극심한 자괴감 · 표정: `worried`)_
- 5. 결국 공단과 지자체들은 AI 발신 확인 시 안내 후 통화 종료 등 대응 지침을 검토하고 있습니다.  _(자막: AI 발신 확인 시 / 통화 종료 지침 마련 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI 비서 민원에 시달리는 상담사들
한숨 쉬며 안 끊는 AI 에이전트, 악성 민원으로 등극

✔️ AI 비서 대신 통화와 한숨 소리
✔️ 소모적 질문으로 통화 수 분 소요
✔️ 통화 종료 소요 시간과 대응 지침
✔️ 지자체 가이드라인 검토와 대책

💬 메타아재 한마디: 상담원 보호 대책이 함께 가야 해
🗞️ 출처: YTN · 2026-12-07 / 세계일보 · 2026-12-06
📷 사진: Petiatil ( talk ) on Wikipedia-en . / Public domain / Wikimedia Commons
📷 사진: JPxG / Public domain / Wikimedia Commons
📷 사진: Captainmorlypogi1959 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: 안우석 / CC0 / Wikimedia Commons

#메타아재 #사회이슈 #카드뉴스 #뉴스정리 #국민건강보험공단고객센터 #서울중랑구
```

</details>

---

### 5. [수도권 청약] 수도권 공공주택 5.6만가구 청약

- 기사: [인천·시흥 등 수도권 공공택지 청약 미달…높아진 분양가 발목](https://www.msn.com/ko-kr/news/news/인천-시흥-등-수도권-공공택지-청약-미달-높아진-분양가-발목/ar-AA2iGITh) · 한겨레 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 4310자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '2만'이(가) 2장과 3장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다. / 5장 bullet '25일 기준 아실 집계 서울 아파트 매물 8만3000건 기록'이 33자로 길다. 28자 

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 공공주택 5.6만가구 청약 |
| 2 | 수도권 공공주택 5만6000가구 공급 |
| 3 | 청약 미달과 공급 불안 대응 |
| 4 | 민간 미분양 매입과 서울시 협조 |
| 5 | 서울 아파트값 변동과 매물 증가 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공공주택 5만6천가구 모집 / 민간 미분양 매입확약 첫 적용
- 1. 국토교통부가 내년 수도권 공공주택 5만6000가구를 공급합니다.  _(자막: 수도권 공공주택 공급 / 5만6000가구 모집 · 표정: `surprised`)_
- 2. 최근 공사비가 오르면서 수도권 공공택지 청약이 잇따라 미달됐는데요.  _(자막: 공사비 상승 여파 / 수도권 청약 미달 · 표정: `thinking`)_
- 3. 이 때문에 LH가 민간 미분양 발생 시 분양가의 최대 90%를 직접 매입하기로 했습니다.  _(자막: LH 미분양 매입 / 분양가 최대 90% · 표정: `serious`)_
- 4. 결과적으로 최근 5년 연평균 공급 물량 대비 2배 수준으로 확대되는 것입니다.  _(자막: 최근 5년 연평균 대비 / 2배 수준으로 확대 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 공공주택 5.6만가구 청약
국토교통부, 민간 미분양 매입확약 첫 적용

✔️ 수도권 공공주택 5만6000가구 공급
✔️ 청약 미달과 공급 불안 대응
✔️ 민간 미분양 매입과 서울시 협조
✔️ 서울 아파트값 변동과 매물 증가

💬 메타아재 한마디: 공급 확대로 시장 불안 잠재울지 주목
🗞️ 출처: 아시아경제 · 2026-11-26 / 한겨레 · 2026-12-02
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Narubaru7 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산정책 #카드뉴스 #뉴스정리 #국토교통부 #김이탁국토교통부제1차관
```

</details>

---

### 6. [수도권 청약] 청약통장 불법 거래로 39채 부정 당첨

- 기사: [수도권 아파트 39세대 당첨된 청약통장 불법 거래…118명 검거](https://www.asiae.co.kr/article/2026120111322371530) · 아시아경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5525자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 4장 role이 '양측 입장'인데 입장 대비(A ▸ / B ▸)가 없다. 대비할 당사자가 없으면 role을  / 5장 ajae_line이 17자로 길다. 14자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 청약통장 불법 거래로 39채 부정 당첨 |
| 2 | 419억 상당 아파트 노린 불법 청약 |
| 3 | SNS 미끼 광고와 군인 노린 브로커 |
| 4 | 대가 받고 통장 넘긴 명의자와 브로커 |
| 5 | 공급계약 취소와 추가 전매 수사 예정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 아파트 39채 부정 당첨 / 청약통장 불법 거래 118명 검거
- 1. 수도권 아파트 39세대를 노린 청약통장 불법 거래 일당이 경찰에 붙잡혔습니다.  _(자막: 청약통장 불법 거래 / 일당 118명 검거 · 표정: `surprised`)_
- 2. 브로커들은 SNS 광고와 군인아파트 전단지를 통해 다자녀와 군인 명의를 끌어모았어요.  _(자막: SNS 광고와 전단지로 / 다자녀·군인 명의 모집 · 표정: `thinking`)_
- 3. 명의자들은 300만 원에서 2000만 원을 받고 통장을 넘겼고, 이들이 부정 당첨받은 아파트는 419억 원 상당입니다.  _(자막: 통장 팔고 받은 돈 / 300만~2000만 원 · 표정: `angry`)_
- 4. 결국 브로커와 명의자 등 총 118명이 주택법 위반 혐의로 검거됐습니다.  _(자막: 주택법 위반 혐의로 / 총 118명 검거 · 표정: `serious`)_
- 5. 정부는 아파트 공급계약을 취소하고 청약 제한 및 과세 조치에 나설 예정입니다.  _(자막: 공급계약 취소 및 / 청약 제한 조치 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 청약통장 불법 거래로 39채 부정 당첨
브로커와 명의자 등 118명 경찰 검거

✔️ 419억 상당 아파트 노린 불법 청약
✔️ SNS 미끼 광고와 군인 노린 브로커
✔️ 대가 받고 통장 넘긴 명의자와 브로커
✔️ 공급계약 취소와 추가 전매 수사 예정

💬 메타아재 한마디: 청약 자격 매매는 주택법 위반으로 엄중히 처벌돼
🗞️ 출처: 아시아경제 · 2026-12-01 / 세계일보 · 2026-12-01
📷 사진: hyolee2 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Captainmorlypogi1959 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #청약브로커
```

</details>

---

### 7. [수도권 청약] 청약 브로커 일당 118명 검거

- 기사: [다자녀·군인 특공 노린 청약 브로커…수도권아파트 39가구 부정 당첨](https://www.msn.com/ko-kr/news/national/다자녀-군인-특공-노린-청약-브로커-수도권아파트-39가구-부정-당첨/ar-AA2iALjx) · 머니투데이 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3147자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 청약 브로커 일당 118명 검거 |
| 2 | 수도권 아파트 39가구 부정 당첨 |
| 3 | 군인·다자녀 특공 노린 수법 |
| 4 | 부정청약 피해와 일당 규모 |
| 5 | 계약 취소와 추가 수사 진행 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 청약 브로커 118명 검거 / 수도권 아파트 39가구 부정당첨
- 1. 군인과 다자녀 가구의 청약통장을 불법으로 사들인 브로커 일당이 경찰에 붙잡혔습니다.  _(자막: 청약통장 불법 매입 / 브로커 일당 검거 · 표정: `serious`)_
- 2. 이들은 SNS 광고와 군인아파트 전단으로 명의자를 유인해 수도권 아파트 39가구를 가로챘습니다.  _(자막: SNS 광고와 전단으로 / 수도권 39가구 확보 · 표정: `thinking`)_
- 3. 부정 당첨된 아파트의 총 분양가는 419억 원에 달하는 것으로 드러났습니다.  _(자막: 총 분양가 무려 / 419억 원 달해 · 표정: `surprised`)_
- 4. 결국 브로커와 명의자 등 총 118명이 검거됐고 주택 공급 계약 취소 조치가 통보됐습니다.  _(자막: 총 118명 검거 / 계약 취소 조치 통보 · 표정: `angry`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 청약 브로커 일당 118명 검거
수도권 아파트 39가구 부정 당첨, 분양가 419억원

✔️ 수도권 아파트 39가구 부정 당첨
✔️ 군인·다자녀 특공 노린 수법
✔️ 부정청약 피해와 일당 규모
✔️ 계약 취소와 추가 수사 진행

💬 메타아재 한마디: 청약 자격을 거래한 범죄는 반드시 엄단해야 합니다.
🗞️ 출처: 머니투데이 on MSN · 2026-11-30 / 연합뉴스 · 2026-12-01 / 서울신문 · 2026-12-01
📷 사진: hyolee2 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Instagram / Wikimedia Foundation / Public domain / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #서울경찰청광역범죄수사대 #청약브로커26명
```

</details>

---

### 8. [부동산 분양] 12월 아파트 분양 2만3223가구 쏟아진다

- 기사: [12월 전국 아파트 2만3223가구 분양 예정…전년 동월比 49%↑](https://www.msn.com/ko-kr/news/other/12월-전국-아파트-2만3223가구-분양-예정-전년-동월比-49/ar-AA2iuWEs) · 조선비즈 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6138자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 12월 아파트 분양 2만3223가구 쏟아진다 |
| 2 | 전국 30개 단지 분양…수도권에 집중 |
| 3 | 대규모 정비사업이 분양 물량 견인 |
| 4 | 서울 일반분양 3분의 2 차지한 단지 |
| 5 | 실제 공급과 분양가 경쟁력이 변수 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 12월 아파트 분양 / 2만3223가구 쏟아진다
- 1. 12월 전국 아파트 분양 예정 물량이 2만3223가구로 집계됐습니다.  _(자막: 12월 전국 아파트 분양 / 2만3223가구 공급 예정 · 표정: `surprised`)_
- 2. 이는 전년 동월 대비 49%나 증가한 물량입니다.  _(자막: 전년 동월 대비 / 49% 증가 · 표정: `thinking`)_
- 3. 전국 30개 단지 중 수도권에 약 3분의 2가 집중됐습니다.  _(자막: 전국 30개 단지 중 / 수도권 물량 집중 · 표정: `serious`)_
- 4. 대규모 정비사업이 분양을 견인하면서 디에이치 반포 124도 분양을 준비 중입니다.  _(자막: 대규모 정비사업 견인 / 디에이치 반포 124 준비 · 표정: `smile`)_
- 5. 다만 11월 실제 공급은 56%에 그쳐 분양가 경쟁력과 대출이자 부담이 변수가 될 전망입니다.  _(자막: 분양가와 대출이자가 / 청약 성적의 변수 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 12월 아파트 분양 2만3223가구 쏟아진다
전년 동월 대비 49% 증가한 물량 공급 예정

✔️ 전국 30개 단지 분양…수도권에 집중
✔️ 대규모 정비사업이 분양 물량 견인
✔️ 서울 일반분양 3분의 2 차지한 단지
✔️ 실제 공급과 분양가 경쟁력이 변수

💬 메타아재 한마디: 실제 공급 여부를 잘 살펴야 한다
🗞️ 출처: 조선비즈 on MSN · 2026-11-29 / 스포탈코리아 · 2026-11-30 / ETODAY · 2026-11-30
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #서울서초구디에이치반포124
```

</details>

---

### 9. [부동산 분양] 전국 9666가구 청약 시작

- 기사: [[부동산캘린더] 내주 세종스마트시티 엘 수자인 등 9천666가구 분양](https://www.msn.com/ko-kr/money/일반/부동산캘린더-내주-세종스마트시티-엘-수자인-등-9천666가구-분양/ar-AA2iSMG7) · 연합뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1220자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 전국 9666가구 청약 시작 |
| 2 | 12월 둘째 주 9666가구 공급 |
| 3 | 지방 대단지와 수도권 오피스텔 집중 |
| 4 | 주요 단지별 청약 물량과 일정 |
| 5 | 스마트시티와 분양가상한제 단지 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 전국 12개 단지 9666가구 / 다음 주 대규모 청약 시작
- 1. 12월 둘째 주에 전국에서 총 9666가구의 청약이 진행됩니다.  _(자막: 12월 둘째 주 전국 청약 / 총 9666가구 분양 시작 · 표정: `happy`)_
- 2. 이번 주에는 세종과 지방 대단지, 그리고 수도권 오피스텔 공급이 집중돼 있어요.  _(자막: 지방 대단지와 수도권 / 오피스텔 공급 집중 · 표정: `thinking`)_
- 3. 특히 8일에는 2191가구 규모의 세종스마트시티 엘 수자인 1순위 청약이 시작됩니다.  _(자막: 8일 세종 엘 수자인 / 1순위 청약 접수 개시 · 표정: `smile`)_
- 4. 9일에는 용인 동일하이빌 2단지 청약이 있고, 11일에는 남한산성입구역 한신더휴 견본주택이 열립니다.  _(자막: 9일 용인 동일하이빌 / 11일 한신더휴 견본주택 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 전국 9666가구 청약 시작
세종스마트시티 등 12개 단지 분양 일정 공개

✔️ 12월 둘째 주 9666가구 공급
✔️ 지방 대단지와 수도권 오피스텔 집중
✔️ 주요 단지별 청약 물량과 일정
✔️ 스마트시티와 분양가상한제 단지

💬 메타아재 한마디: 첨단 서비스와 분양가상한제 적용 단지 눈여겨보자
🗞️ 출처: 연합뉴스 · 2026-12-04 / 중앙신문 · 2026-12-05
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Unknown author Unknown author / Public domain / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #BS한양
```

</details>

---

### 10. [KBO] 2026 일구상 수상자 발표

- 기사: [KBO 박근찬 사무총장, 일구상 리더십상](https://www.msn.com/ko-kr/sports/일반/kbo-박근찬-사무총장-일구상-리더십상/ar-AA2iZWQN) · OSEN on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 957자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261207/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 2026 일구상 수상자 발표 |
| 2 | 서울 리베라호텔서 일구상 열려 |
| 3 | 김도영·구자욱 등 부문별 수상 |
| 4 | 신인상부터 고교 MVP까지 |
| 5 | 박근찬 사무총장 리더십상 수상 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 2026 일구상 수상자 발표 / 박근찬 사무총장 리더십상
- 1. 7일 서울 청담동 리베라호텔에서 2026년 뉴트리디데이 일구상 시상식이 열렸습니다.  _(자막: 리베라호텔서 열린 / 2026 일구상 시상식 · 표정: `happy`)_
- 2. 한국 프로야구를 빛낸 주역들이 한자리에 모여 부문별 수상의 기쁨을 누렸는데요.  _(자막: 야구 빛낸 주역들이 / 한자리에 모였습니다 · 표정: `smile`)_
- 3. 일구대상에는 KIA 타이거즈 김도영 선수가 선정되는 영예를 안았습니다.  _(자막: 일구대상 영예의 주인공 / KIA 타이거즈 김도영 · 표정: `happy`)_
- 4. 그리고 KBO 박근찬 사무총장이 한 해 동안 한국 야구 발전에 이바지한 공로로 리더십상을 받았습니다.  _(자막: 야구 발전 이바지한 공로 / 박근찬 사무총장 리더십상 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 2026 일구상 수상자 발표
KIA 김도영부터 KBO 박근찬까지 영예의 주인공

✔️ 서울 리베라호텔서 일구상 열려
✔️ 김도영·구자욱 등 부문별 수상
✔️ 신인상부터 고교 MVP까지
✔️ 박근찬 사무총장 리더십상 수상

💬 메타아재 한마디: 한 해 동안 야구계를 위해 애쓴 이들의 축제
🗞️ 출처: OSEN · 2026-12-07 / 조선비즈 · 2026-12-07

#메타아재 #스포츠야구 #카드뉴스 #뉴스정리 #일구회 #KBO
```

</details>

---
