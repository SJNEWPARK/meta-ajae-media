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

## 오늘의 카드뉴스 (2026-12-31 12:56 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 수출 1조달러 돌파한 2026년 한국 경제

- 기사: [수출 웃고 내수 울었던 韓경제..중동전쟁 충격 딛고 반도체 질주 [2026결산]](https://www.msn.com/ko-kr/news/other/수출-웃고-내수-울었던-韓경제-중동전쟁-충격-딛고-반도체-질주-2026결산/ar-AA2kDu4R) · 파이낸셜뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3604자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '1조'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft01_05.png" width="150">
</p>

▶ [릴스 32초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수출 1조달러 돌파한 2026년 한국 경제 |
| 2 | 전쟁과 환율 위기를 딛고 세운 수출 기록 |
| 3 | 반도체 수출 급증이 지탱한 성장세 |
| 4 | 반도체 착시 속에 드러난 내수의 그림자 |
| 5 | 수출 온기가 내수로 확산할지가 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수출 1조달러 돌파 2026년 / 반도체 웃고 내수 울었다
- 1. 2026년 한국 경제가 중동전쟁 위기를 딛고 연간 누적 수출 1조달러를 돌파했습니다.  _(자막: 수출 1조달러 돌파 / 중동전쟁 위기 극복 · 표정: `surprised`)_
- 2. 상반기 미국과 이란 전쟁으로 환율이 1500원을 넘었지만 AI 투자로 반도체 수출이 162.6% 급증했어요.  _(자막: 환율 1500원 돌파 / 반도체 162.6% 급증 · 표정: `thinking`)_
- 3. 이 때문에 실질 GDP 성장률은 3.8%를 기록하며 성장세를 보였습니다.  _(자막: 실질 GDP 성장률 / 3.8% 기록 · 표정: `happy`)_
- 4. 하지만 반도체 착시 속에 3분기 가계 실질 소득은 2.1% 감소하며 내수는 큰 어려움을 겪었어요.  _(자막: 가계 실질 소득 감소 / 내수는 어려움 가중 · 표정: `worried`)_
- 5. 결국 수출의 온기가 내수로 확산해 중소기업과 고용에도 긍정적인 영향을 미칠지가 내년 과제입니다.  _(자막: 수출 온기 내수 확산 / 내년 경제 성장 과제 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수출 1조달러 돌파한 2026년 한국 경제
중동전쟁 충격과 반도체 호황이 교차한 기록

✔️ 전쟁과 환율 위기를 딛고 세운 수출 기록
✔️ 반도체 수출 급증이 지탱한 성장세
✔️ 반도체 착시 속에 드러난 내수의 그림자
✔️ 수출 온기가 내수로 확산할지가 과제

💬 메타아재 한마디: 반도체 질주 속 자영업자 한숨은 깊어졌다
🗞️ 출처: 파이낸셜뉴스 · 2026-12-31
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Sean Young (@assanges) / CC BY 4.0 / Wikimedia Commons
📷 사진: Eunmi Park / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Oskar Alexanderson / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #경제결산 #카드뉴스 #뉴스정리 #정부 #김대종세종대교수
```

</details>

---

### 2. [경제] 미·한 경제 3~4%대 고성장

- 기사: [AI와 소비로 질주한 美 경제…3년 만에 최고의 분기 '4.3% 성장'](https://www.hankyung.com/article/202612239223i) · 한국경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 7907자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft02_05.png" width="150">
</p>

▶ [릴스 26초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미·한 경제 3~4%대 고성장 |
| 2 | 미국 4.3% 성장과 KDI의 3.9% 상향 |
| 3 | AI 인프라 투자와 반도체 수출 호황 |
| 4 | 핵심 지표로 보는 2027년 경제 전망 |
| 5 | AI 투자 둔화 우려와 내수 불균형 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미국 3년 만에 최고 성장 / AI·소비로 4.3% 질주
- 1. 미국 경제가 3년 만에 최고의 분기를 기록하며 4.3% 성장했습니다.  _(자막: 미국 경제 3년 만에 최고 / 4.3% 성장 기록 · 표정: `surprised`)_
- 2. 이 때문에 KDI도 2027년 한국 경제성장률을 3.9%로 상향했습니다.  _(자막: KDI 2027년 성장률 / 3.9%로 상향 조정 · 표정: `thinking`)_
- 3. 실제로 기업의 장비 투자 증가율이 22.0%로 오르며 반도체 수출이 확대됐습니다.  _(자막: 장비 투자 22.0% 증가 / 반도체 수출 확대 · 표정: `smile`)_
- 4. 결국 산업연구원은 2027년 총수출액을 1조3,202억 달러로 전망했습니다.  _(자막: 2027년 총수출액 / 1조3,202억 달러 · 표정: `happy`)_
- 5. 다만 수출 대기업과 서민경제 체감 경기 간격이 확대되고 있어 주의가 필요합니다.  _(자막: 체감 경기 간격 확대 / 내수 불균형 주의 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미·한 경제 3~4%대 고성장
3년 만에 최고 성장 기록한 미국과 KDI 전망

✔️ 미국 4.3% 성장과 KDI의 3.9% 상향
✔️ AI 인프라 투자와 반도체 수출 호황
✔️ 핵심 지표로 보는 2027년 경제 전망
✔️ AI 투자 둔화 우려와 내수 불균형

💬 메타아재 한마디: 지표는 좋아졌지만 체감 경기는 살필 때
🗞️ 출처: 한국경제 · 2026-12-23 / 시사매거진 · 2026-12-29
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Nimal udayanga 12 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: IMarcoHerrera / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Oskar Alexanderson / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #경제시장 #카드뉴스 #뉴스정리 #미국상무부경제분석국 #한국개발연구원
```

</details>

---

### 3. [AI] 검색 대신 AI 쇼핑 에이전트 시대

- 기사: ["검색 대신 AI에 맡긴다"…NIA가 꼽은 2027년 12대 디지털 트렌드](https://www.msn.com/ko-kr/news/techandscience/검색-대신-ai에-맡긴다-nia가-꼽은-2027년-12대-디지털-트렌드/ar-AA2kEmjh) · 머니투데이 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 7599자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장의 숫자 '05'을(를) 기사 원문에서 그대로 찾을 수 없다. 기사 표기대로 고치거나 뺀다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft03_05.png" width="150">
</p>

▶ [릴스 20초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261231/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 검색 대신 AI 쇼핑 에이전트 시대 |
| 2 | 검색창 사라지고 대화로 쇼핑하는 시대 진입 |
| 3 | 이커머스 배송 경쟁에서 AI 플랫폼 경쟁으로 |
| 4 | AI 접근을 대하는 유통가의 엇갈린 전략 |
| 5 | AI 확산이 바꿀 광고시장과 유통 생태계 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 검색창 사라지고 / AI 쇼핑 시대 온다
- 1. 한국지능정보사회진흥원이 2027년 12대 디지털 트렌드를 발표했습니다.  _(자막: NIA가 꼽은 트렌드 / 2027년 12대 디지털 · 표정: `thinking`)_
- 2. 이제 소비자가 직접 쇼핑몰을 찾는 대신 AI가 상품을 제안합니다.  _(자막: 검색 대신 대화로 쇼핑 / AI가 상품 제안해요 · 표정: `smile`)_
- 3. 실제로 미국 블랙프라이데이 때 AI 도구를 통한 웹사이트 유입 트래픽이 100% 증가했습니다.  _(자막: 미국 블랙프라이데이 / AI 유입 트래픽 100%↑ · 표정: `surprised`)_
- 4. 이 때문에 유통과 광고 시장도 AI 플랫폼 중심으로 빠르게 바뀌고 있습니다.  _(자막: 유통·광고 시장도 / AI 중심으로 변화 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 검색 대신 AI 쇼핑 에이전트 시대
NIA가 꼽은 2027년 12대 디지털 트렌드

✔️ 검색창 사라지고 대화로 쇼핑하는 시대 진입
✔️ 이커머스 배송 경쟁에서 AI 플랫폼 경쟁으로
✔️ AI 접근을 대하는 유통가의 엇갈린 전략
✔️ AI 확산이 바꿀 광고시장과 유통 생태계

💬 메타아재 한마디: 광고시장도 AI 중심으로 재편 중
🗞️ 출처: 머니투데이 · 2026-12-30 / ETODAY · 2026-12-28 / 파이낸셜뉴스 · 2026-12-06
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #디지털경제 #카드뉴스 #뉴스정리 #한국지능정보사회진흥원NIA #쿠팡
```

</details>

---

### 4. [AI] AI가 해고 대상 골랐다?

- 기사: [AI가 해고 대상자까지 골랐나… 美 법원, 메타 직원 복직 신청 기각](https://www.msn.com/ko-kr/money/일반/ai가-해고-대상자까지-골랐나-美-법원-메타-직원-복직-신청-기각/ar-AA2kEeoe) · IT 조선 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1902자
- ⚠️ 확인 필요 4건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '26명'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다. / '8000명'이(가) 3장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI가 해고 대상 골랐다? |
| 2 | 직원 26명, AI 감원 소송 제기 |
| 3 | 휴가자 불이익 논란과 구조조정 |
| 4 | 소송 인원과 감원 규모 |
| 5 | 추가 증거 확보가 최대 쟁점 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI가 해고 대상 골랐나 / 8000명 감원 메타 소송 기각
- 1. 메타 직원들이 AI가 해고 대상을 골랐다며 법원에 복직 소송을 냈습니다.  _(자막: AI가 해고 대상 골랐다? / 메타 직원 26명 복직 소송 · 표정: `surprised`)_
- 2. 직원들은 메타가 생산성을 점수화하고 휴가자에게 불이익을 줬다고 주장해요.  _(자막: 생산성 점수화·AI 사용량 / 휴가 쓰자 낮은 평가 주장 · 표정: `angry`)_
- 3. 소송은 26명이 냈지만 메타의 감원 규모는 전체의 10%인 8000명에 달해요.  _(자막: 소송 제기는 26명 / 감원 목표는 10% 8000명 · 표정: `thinking`)_
- 4. 그런데 미국 법원은 AI의 부적절한 사용 증거가 부족하다며 복직 신청을 기각했습니다.  _(자막: "증거 부족하다" / 법원, 복직 신청 기각 · 표정: `serious`)_
- 5. 결국 AI 해고 논란의 향방은 8월 24일 열리는 관련 심리에서 가려질 예정입니다.  _(자막: AI 활용 다룬 첫 소송 / 8월 24일 심리 예정 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI가 해고 대상 골랐다?
미 법원, 메타 직원 복직 신청 기각

✔️ 직원 26명, AI 감원 소송 제기
✔️ 휴가자 불이익 논란과 구조조정
✔️ 소송 인원과 감원 규모
✔️ 추가 증거 확보가 최대 쟁점

💬 메타아재 한마디: AI 인사평가 첫 소송, 다음달 심리가 분수령!
🗞️ 출처: IT 조선 on MSN · 2026-12-30 / 조세일보 · 2026-07-29
📷 사진: InvadingInvader / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #사회법률 #카드뉴스 #뉴스정리 #미국캘리포니아북부연방지방법원 #메타
```

</details>

---

### 5. [수도권 청약] 분양가 폭등에 5만 명 몰렸다

- 기사: [수도권 분양가 19.78% 상승… ‘광교 자연앤 센트레빌’ 가격 경쟁력 주목](https://www.mediafine.co.kr/news/articleView.html?idxno=97704) · 미디어파인
- 작성 모델: `gemini-3.8-flash` · 기사 1건 / 본문 1846자
- ⚠️ 확인 필요 1건: 5장 comment가 32자로 길다. 25자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 분양가 폭등에 5만 명 몰렸다 |
| 2 | 수도권 분양가 1년 새 급등세 |
| 3 | 공사비 부담이 밀어올린 분양가 |
| 4 | 국내 첫 지분적립형 청약 성적 |
| 5 | 지분적립형 계약과 분양 일정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양가 19.78% 폭등 / 광교 공공분양 5만 명 몰렸다
- 1. 수도권 민간 아파트 분양가가 1년 전보다 19.78%나 급등했습니다.  _(자막: 수도권 분양가 / 19.78% 급등 · 표정: `surprised`)_
- 2. 건설 공사비가 오르면서 민간 분양가가 치솟자, 상대적으로 저렴한 공공분양에 수요가 쏠리고 있어요.  _(자막: 공사비 인상으로 / 공공분양 쏠림 · 표정: `thinking`)_
- 3. 실제로 광교 자연앤 센트레빌 청약에는 무려 5만 1,939건이 접수됐습니다.  _(자막: 광교 센트레빌 / 5만 명 청약 · 표정: `surprised`)_
- 4. 특히 국내 첫 지분적립형 주택은 124대 1의 높은 경쟁률을 기록했는데요.  _(자막: 지분적립형 주택 / 124대 1 경쟁률 · 표정: `serious`)_
- 5. 전용 59㎡ 지분적립형 계약은 내년 1월 25일부터 27일까지 진행될 예정입니다.  _(자막: 1월 25일~27일 / 정당계약 진행 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 분양가 폭등에 5만 명 몰렸다
수도권 분양가 19.78% 오르자 광교 공공분양 완판

✔️ 수도권 분양가 1년 새 급등세
✔️ 공사비 부담이 밀어올린 분양가
✔️ 국내 첫 지분적립형 청약 성적
✔️ 지분적립형 계약과 분양 일정

💬 메타아재 한마디: 내 집 마련 초기 부담은 줄었지만 10년 묶이는 조건 확인
🗞️ 출처: 미디어파인 · 2026-12-31
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: urbannomad kim / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #주택도시보증공사HUG #한국건설기술연구원
```

</details>

---

### 6. [수도권 청약] 청약 당첨보다 자금 조달

- 기사: [당첨보다 자금계획 내 집 마련 청약 전략 다시 짜라 [새해 분양지도③]](https://www.msn.com/ko-kr/money/경제/당첨보다-자금계획-내-집-마련-청약-전략-다시-짜라-새해-분양지도/ar-AA2kBiam) · 이투데이 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 5613자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 청약 당첨보다 자금 조달 |
| 2 | 고분양가와 대출 규제 강화 |
| 3 | 자금 압박 키우는 시장 요인 |
| 4 | 새해 분양시장 주요 수치 |
| 5 | 현실적인 청약 생존 전략 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 고분양가·대출 규제 강화 / 청약 전략 다시 짜라
- 1. 고분양가와 대출 규제가 맞물리면서 청약시장에서 자금 조달의 중요성이 커졌습니다.  _(자막: 고분양가·대출 규제 심화 / 자금 조달이 중요해졌습니다 · 표정: `thinking`)_
- 2. 수도권 인기 단지는 높은 경쟁률을 보여 실수요자의 청약 문턱이 높아졌는데요.  _(자막: 수도권 인기 단지 쏠림 / 청약 문턱이 높아졌습니다 · 표정: `serious`)_
- 3. 새해 첫 달 아파트 분양 물량은 1만5878가구이며 과천 지역 공급 물량은 4071가구입니다.  _(자막: 새해 첫 달 아파트 분양 / 1만5878가구 공급 · 표정: `surprised`)_
- 4. 이 때문에 당첨보다 자금 조달 계획을 먼저 세우고 감당 어려운 단지는 과감하게 포기해야 합니다.  _(자막: 당첨보다 자금 조달 계획 / 철저한 전략이 필요합니다 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 청약 당첨보다 자금 조달
고분양가와 대출 규제 속 내 집 마련 전략

✔️ 고분양가와 대출 규제 강화
✔️ 자금 압박 키우는 시장 요인
✔️ 새해 분양시장 주요 수치
✔️ 현실적인 청약 생존 전략

💬 메타아재 한마디: 잔금대출까지 꼼꼼히 따져봐야 해
🗞️ 출처: 이투데이 · 2026-12-30
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jim.henderson / CC0 / Wikimedia Commons

#메타아재 #부동산청약 #카드뉴스 #뉴스정리 #박원갑KB국민은행수석전문위원 #함영진우리은행부동산리서치랩장
```

</details>

---

### 7. [수도권 청약] 공급 늘고 청약 줄어든 수도권

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 8696자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급 늘고 청약 줄어든 수도권 |
| 2 | 공급은 늘고 청약은 준 수도권 |
| 3 | 대출 규제로 가중된 자금 부담 |
| 4 | 미달률 개선과 11조 수선충당금 |
| 5 | 관리 역량이 아파트 가치 좌우 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양 엇박자 / 공급은 늘고 청약은 준다
- 1. 올해 수도권 일반공급은 늘었지만 1순위 청약 접수는 크게 줄었습니다.  _(자막: 일반공급은 늘었지만 / 청약 접수는 감소 · 표정: `thinking`)_
- 2. 대출 규제로 자금 부담이 커지면서 수요자들이 서울 중심 인기 단지에만 몰리고 있어요.  _(자막: 대출 규제로 자금 부담 / 인기 단지에만 집중 · 표정: `worried`)_
- 3. 결국 수도권 1순위 미달률은 45.42%를 기록했습니다.  _(자막: 수도권 1순위 미달률 / 45.42% 기록 · 표정: `serious`)_
- 4. 여기에 전국 아파트 중 준공 20년을 넘은 주택이 52.89%에 달합니다.  _(자막: 준공 20년 초과 아파트 / 전체의 52.89% 차지 · 표정: `serious`)_
- 5. 이 때문에 앞으로는 투명한 관리와 노후 단지 정기 점검이 아파트 가치를 좌우하게 됩니다.  _(자막: 투명한 관리와 점검이 / 아파트 가치 좌우해요 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급 늘고 청약 줄어든 수도권
2026년 수도권 청약시장 엇박자와 노후 아파트 관리 비상

✔️ 공급은 늘고 청약은 준 수도권
✔️ 대출 규제로 가중된 자금 부담
✔️ 미달률 개선과 11조 수선충당금
✔️ 관리 역량이 아파트 가치 좌우

💬 메타아재 한마디: 집 짓는 건 3년이지만 사는 건 40년이야
🗞️ 출처: 조세금융신문 · 2026-12-11 / 이비엔뉴스센터 · 2026-11-20
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Brian242 / Public domain / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #직방 #한국부동산원청약홈
```

</details>

---

### 8. [부동산 분양] 도봉 성대부지, 2100가구 주거단지로

- 기사: [10년 멈춘 야구장이 2100가구 주거단지로…도봉 성대부지, 내년 말 공공분양](https://www.msn.com/ko-kr/news/other/10년-멈춘-야구장이-2100가구-주거단지로-도봉-성대부지-내년-말-공공분양/ar-AA2kDSm0) · 땅집고 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1028자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 도봉 성대부지, 2100가구 주거단지로 |
| 2 | 성대 야구장에 공공주택 추진 |
| 3 | 10년 소송 끝에 개발 재개 |
| 4 | 공공분양과 청년임대 공급 |
| 5 | 2031년 준공 목표로 추진 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 10년 멈춘 도봉 야구장 / 2100가구 주거단지 된다
- 1. 10년 가까이 방치됐던 도봉구 성균관대 야구장에 공공주택 2100가구가 들어섭니다.  _(자막: 10년 방치된 성대 야구장 / 공공주택 2100가구 건립 · 표정: `surprised`)_
- 2. 그런데 이곳은 2014년 개발 추진 이후 대학과 시행사의 소송전으로 멈춰 있던 곳입니다.  _(자막: 2014년 개발 추진 이후 / 10년 소송으로 중단 · 표정: `thinking`)_
- 3. 정부 대책으로 풀리면서 공공분양 1709가구와 청년특화 임대 391가구를 짓기로 했습니다.  _(자막: 공공분양 1709가구 / 청년특화 임대 391가구 · 표정: `happy`)_
- 4. 결국 LH가 사업 승인을 신청했고 현대건설 컨소시엄이 시공에 참여하게 됐습니다.  _(자막: LH 사업계획 승인 신청 / 현대건설 참여 확정 · 표정: `smile`)_
- 5. 사업은 2027년 6월 착공과 분양을 거쳐 2031년 완공을 목표로 달립니다.  _(자막: 2027년 6월 분양·착공 / 2031년 준공 목표 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 도봉 성대부지, 2100가구 주거단지로
대학과 소송으로 멈췄던 도봉구 야구장에 공공주택 들어선다

✔️ 성대 야구장에 공공주택 추진
✔️ 10년 소송 끝에 개발 재개
✔️ 공공분양과 청년임대 공급
✔️ 2031년 준공 목표로 추진

💬 메타아재 한마디: 10년 숙원 사업, 2031년 준공까지 순항할까
🗞️ 출처: 땅집고 on MSN · 2026-12-30 / 머니투데이 · 2026-10-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: 안우석 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Narubaru7 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: S h y numis / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산정책 #카드뉴스 #뉴스정리 #한국토지주택공사LH #도봉구
```

</details>

---

### 9. [부동산 분양] 내년 민간 아파트 분양 18만 가구

- 기사: [내년 전국 민간아파트 분양 18만6천호…올해보다 3.5% 감소](https://www.yna.co.kr/view/AKR20261226048400003) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 10111자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 민간 아파트 분양 18만 가구 |
| 2 | 전국 민간 분양 물량 3.5% 감소 |
| 3 | 수도권 집중과 정비사업 비중 확대 |
| 4 | 과거 평균에 못 미치는 공급 수준 |
| 5 | 실제 공급 실적으로 이어질지 주목 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 민간아파트 분양 18만 가구 / 올해보다 3.5% 줄어듭니다
- 1. 내년 전국 민간 아파트 분양 계획 물량은 총 18만6461가구로 집계됐습니다.  _(자막: 내년 민간아파트 분양 / 18만6461가구 집계 · 표정: `thinking`)_
- 2. 이는 올해 분양 실적보다 3.5% 줄어든 규모인데요.  _(자막: 올해 실적보다 / 3.5% 줄어든 규모 · 표정: `serious`)_
- 3. 특히 수도권 분양 계획 물량이 전체의 53.5%를 차지했습니다.  _(자막: 수도권 분양 계획 물량 / 전체의 53.5% 차지 · 표정: `thinking`)_
- 4. 하지만 과거 연평균 실적의 70%에도 못 미쳐 공급이 회복됐다고 보기는 이릅니다.  _(자막: 과거 연평균 실적의 / 70%에도 못 미쳐 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 민간 아파트 분양 18만 가구
올해보다 3.5% 줄어든 18만 6461가구 공급 예정

✔️ 전국 민간 분양 물량 3.5% 감소
✔️ 수도권 집중과 정비사업 비중 확대
✔️ 과거 평균에 못 미치는 공급 수준
✔️ 실제 공급 실적으로 이어질지 주목

💬 메타아재 한마디: 금리와 규제에 민감한 정비사업 비중이 관건이야
🗞️ 출처: 연합뉴스 · 2026-12-27 / 뉴스핌 · 2026-12-28 / 조선비즈 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Whiteghost.ink / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jeff Gogarty / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #부동산114 #시공능력평가100위권건설사
```

</details>

---

### 10. [KBO] KBO리그 새 외인 38명 확정

- 기사: [KBO 출신 외인, 대만행 러시 이어진다! '前 한화' 화이트도 푸방행 가능성 제기](https://www.msn.com/ko-kr/news/other/kbo-출신-외인-대만행-러시-이어진다-前-한화-화이트도-푸방행-가능성-제기/ar-AA2kCV7T) · 머니투데이 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3765자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261231/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | KBO리그 새 외인 38명 확정 |
| 2 | 새 시즌 외인 40명 중 38명 낙점 |
| 3 | 메이저리그 화려한 이력의 선수들 대거 영입 |
| 4 | 구단별 신규 외국인 선수 총액 계약 규모 |
| 5 | 대만 무대로 향하는 KBO 출신 외인들 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: KBO 새 외인 38명 확정 / 대만행 러시도 이어진다
- 1. 새 시즌 KBO리그 외국인 선수 40명 중 38명이 계약을 확정했습니다.  _(자막: 외국인 선수 40명 중 / 38명 계약 확정 · 표정: `thinking`)_
- 2. 이 가운데 KBO리그에 처음 입성하는 선수는 15명에 달합니다.  _(자막: KBO리그 첫 입성 / 신규 선수는 15명 · 표정: `surprised`)_
- 3. KT 로렌젠은 통산 57승과 노히트노런을 달성했고 최고 시속 164km의 삼성 마타도 합류했습니다.  _(자막: MLB 올스타 로렌젠 / 최고 시속 164km 마타 · 표정: `happy`)_
- 4. 그런데 한화에서 뛴 오웬 화이트의 대만 푸방 가디언스행 가능성도 제기됐습니다.  _(자막: 前 한화 오웬 화이트 / 대만 푸방행 가능성 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 KBO리그 새 외인 38명 확정
MLB 올스타부터 164km 강속구까지 총출동

✔️ 새 시즌 외인 40명 중 38명 낙점
✔️ 메이저리그 화려한 이력의 선수들 대거 영입
✔️ 구단별 신규 외국인 선수 총액 계약 규모
✔️ 대만 무대로 향하는 KBO 출신 외인들

💬 메타아재 한마디: 화려한 외인들이 바꿀 새 시즌 판도를 지켜보자
🗞️ 출처: 머니투데이 / 파이낸셜뉴스 / 스포탈코리아 · 2026-12-31
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #KT위즈 #삼성라이온즈
```

</details>

---
