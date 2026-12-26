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

## 오늘의 카드뉴스 (2026-12-26 12:22 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 미중 무역휴전 연장에 뉴욕증시 산타랠리 시작

- 기사: [[경제읽기] 미중 무역휴전 연장…뉴욕증시, 연말 산타랠리 재개](https://www.msn.com/ko-kr/money/경제/경제읽기-미중-무역휴전-연장-뉴욕증시-연말-산타랠리-재개/vi-AA2keFoY) · 연합뉴스TV on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 12204자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft01_05.png" width="150">
</p>

▶ [릴스 24초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미중 무역휴전 연장에 뉴욕증시 산타랠리 시작 |
| 2 | 미중 무역휴전 6개월 연장에 뉴욕증시 상승 |
| 3 | 미중 갈등 완화와 대형주 |
| 4 | 주요 지수와 물가 지표 |
| 5 | 금리 인상과 규제 변동 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미중 무역휴전 6개월 연장 / 뉴욕증시 산타랠리 시작
- 1. 미국과 중국의 무역휴전이 6개월 연장되면서 뉴욕증시가 상승했습니다.  _(자막: 미중 무역휴전 6개월 연장 / 뉴욕증시 상승 마감 · 표정: `happy`)_
- 2. 스콧 베센트 장관이 희토류 유예와 관세 인하를 발표했기 때문입니다.  _(자막: 희토류 유예와 관세 인하 / 베센트 장관 발표 · 표정: `thinking`)_
- 3. 이 때문에 크리스마스이브 조기 폐장일에 주요 지수가 일제히 올랐습니다.  _(자막: 크리스마스이브 조기 폐장 / 주요 지수 일제히 상승 · 표정: `smile`)_
- 4. 다우지수는 0.86% 올랐고 S&P500과 나스닥도 동반 상승했습니다.  _(자막: 다우존스 0.86% 상승 / 나스닥·S&P500 동반 상승 · 표정: `happy`)_
- 5. 다만 11월 근원 PCE가 3.4%를 기록해 금리 인상 우려는 남아있습니다.  _(자막: 11월 근원 PCE 3.4% / 금리 인상 우려 지속 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미중 무역휴전 연장에 뉴욕증시 산타랠리 시작
조기 폐장일 주요 지수 일제히 상승 마감

✔️ 미중 무역휴전 6개월 연장에 뉴욕증시 상승
✔️ 미중 갈등 완화와 대형주
✔️ 주요 지수와 물가 지표
✔️ 금리 인상과 규제 변동

💬 메타아재 한마디: 금리 우려 속 산타랠리 지속될지 주목
🗞️ 출처: 뉴스핌 · 2026-12-25
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Ajay Suresh / CC BY 4.0 / Wikimedia Commons
📷 사진: U.S. Department of the Treasury / Public domain / Wikimedia Commons
📷 사진: InvadingInvader / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jeffrey Zeldman from Manhattan, USA / CC BY 2.0 / Wikimedia Commons

#메타아재 #증권경제 #카드뉴스 #뉴스정리 #스콧베센트미국재무장관 #도널드트럼프미국대통령
```

</details>

---

### 2. [경제] 미국 3분기 4.3% 성장

- 기사: [AI와 소비로 질주한 美 경제…3년 만에 최고의 분기 '4.3% 성장'](https://www.hankyung.com/article/202612239223i) · 한국경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 2812자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft02_05.png" width="150">
</p>

▶ [릴스 23초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미국 3분기 4.3% 성장 |
| 2 | 상무부 발표한 3분기 GDP 4.3% 성장 |
| 3 | AI 장비 투자와 개인소비가 이끈 호조 |
| 4 | 지표로 본 성장 이면과 물가 압력 |
| 5 | 성장세 둔화 우려와 추가 금리 압력 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미국 3분기 4.3% 성장 / 3년 만에 최고 분기 기록
- 1. 미 상무부가 발표한 3분기 실질 GDP가 4.3% 성장했습니다.  _(자막: 미 상무부 3분기 GDP 발표 / 실질 GDP 4.3% 성장 · 표정: `surprised`)_
- 2. 직전 2분기 성장률의 두 배에 달하며 3년 만에 가장 높은 수치를 기록했어요.  _(자막: 2분기 성장률의 두 배 / 3년 만에 가장 높은 수치 · 표정: `smile`)_
- 3. AI 인프라 구축으로 기업 장비 투자가 22.0% 급증했습니다.  _(자막: AI 인프라 구축 열풍 / 기업 장비 투자 22.0% 급증 · 표정: `thinking`)_
- 4. 여기에 개인소비지출도 3.9% 증가하며 내수를 든든하게 뒷받침했어요.  _(자막: 개인소비지출 3.9% 증가 / 내수를 든든하게 뒷받침 · 표정: `happy`)_
- 5. 하지만 물가가 자극되면서 추가 금리 인상 압력이 커지고 있습니다.  _(자막: 물가 상승 자극 / 추가 금리 인상 압력 확대 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미국 3분기 4.3% 성장
AI 투자 열풍과 견조한 소비가 이끈 경제 질주

✔️ 상무부 발표한 3분기 GDP 4.3% 성장
✔️ AI 장비 투자와 개인소비가 이끈 호조
✔️ 지표로 본 성장 이면과 물가 압력
✔️ 성장세 둔화 우려와 추가 금리 압력

💬 메타아재 한마디: 성장 뒤에 숨은 인플레이션 압력을 주시해야 해
🗞️ 출처: 한국경제 · 2026-12-23 / 연합뉴스 · 2026-11-26
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #경제국제 #카드뉴스 #뉴스정리 #미국상무부경제분석국BEA #로이터
```

</details>

---

### 3. [AI] 스스로 진화하는 AI, 'RSI' 화두

- 기사: [[테크톡노트] 도대체 'RSI'가 뭐길래…스스로 진화하는 AI에 우려 증폭](https://www.yna.co.kr/view/AKR20261224158100017) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1689자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft03_05.png" width="150">
</p>

▶ [릴스 33초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261226/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 스스로 진화하는 AI, 'RSI' 화두 |
| 2 | AI가 AI 만드는 '재귀적 자기개선' |
| 3 | 통제력 확보 나선 글로벌 AI 기업들 |
| 4 | 기술 발전 기대와 통제 우려 공존 |
| 5 | 인간의 통제권 유지가 향후 관건 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI가 AI 만드는 'RSI' / 인간 통제 우려 증폭
- 1. 최근 AI가 스스로 성능을 개선해 후속 AI를 개발하는 재귀적 자기개선, 즉 RSI 기술이 화두로 떠올랐습니다.  _(자막: 스스로 진화하는 AI / RSI 기술 화두 · 표정: `surprised`)_
- 2. 이 기술은 AI 연구개발을 주도해서 초지능 등장 시기를 앞당길 수 있지만 인간 통제 우려도 함께 커지고 있습니다.  _(자막: 초지능 등장 앞당겨 / 인간 통제 우려 · 표정: `thinking`)_
- 3. 실제로 구글 딥마인드의 알파 이볼브가 대표적 사례로 꼽히며 발전 속도가 매우 빠릅니다.  _(자막: 구글 딥마인드 / 알파 이볼브 공개 · 표정: `serious`)_
- 4. 이 때문에 지난 14일 오픈AI는 완전한 RSI를 추구하지 않는다고 발표했고, 앤트로픽도 속도 제한 실험 결과를 공개했습니다.  _(자막: 오픈AI · 앤트로픽 / 통제력 확보 나서 · 표정: `worried`)_
- 5. 결국 AI가 스스로 개발을 주도하는 시대에 인간의 통제권을 어떻게 유지할지가 향후 핵심 관건입니다.  _(자막: 인간의 통제권 유지 / 향후 핵심 관건 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 스스로 진화하는 AI, 'RSI' 화두
기술 발전 기대와 함께 인간 통제 우려 증폭

✔️ AI가 AI 만드는 '재귀적 자기개선'
✔️ 통제력 확보 나선 글로벌 AI 기업들
✔️ 기술 발전 기대와 통제 우려 공존
✔️ 인간의 통제권 유지가 향후 관건

💬 메타아재 한마디: 기술 발전만큼 통제권 유지도 중요해.
🗞️ 출처: 연합뉴스 · 2026-12-26
📷 사진: The wub / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: HaeB / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Fumikas Sagisavas / CC0 / Wikimedia Commons

#메타아재 #테크 #카드뉴스 #뉴스정리 #앤트로픽 #오픈AI
```

</details>

---

### 4. [AI] 2026년 IT 대격변과 AI

- 기사: [[AI 대격변 2026] 에이전틱 AI가 바꾼 인프라 지형…CPU의 재부상](https://www.msn.com/ko-kr/news/other/ai-대격변-2026-에이전틱-ai가-바꾼-인프라-지형-cpu의-재부상/ar-AA2klafa) · IT 조선 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9411자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 2026년 IT 대격변과 AI |
| 2 | 에이전틱 AI와 SW 시장 균열 |
| 3 | 천문학적 인프라 투자의 도래 |
| 4 | 데이터로 보는 인프라 투자 현황 |
| 5 | 전력 병목과 수익성 검증이 남긴 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 빅테크 설비투자 780조 원 / AI 인프라 대격변 2026
- 1. 올해 미국 빅테크의 설비투자가 780조 원을 돌파했습니다.  _(자막: 미국 빅테크 설비투자 / 780조 원 돌파 · 표정: `surprised`)_
- 2. 그런데 에이전틱 AI 확산으로 소프트웨어 시장에 균열이 생겼습니다.  _(자막: 에이전틱 AI 확산 / 소프트웨어 시장 균열 · 표정: `thinking`)_
- 3. 이 때문에 서비스형 소프트웨어 업계에서 시총 1조 달러가 증발했습니다.  _(자막: 시총 1조 달러 증발 / 사스포칼립스 충격 · 표정: `serious`)_
- 4. 결국 자체 자금 한계로 외부 조달과 재무 부담이 확대될 우려가 나옵니다.  _(자막: 자체 자금 한계 직면 / 재무 부담 확대 우려 · 표정: `worried`)_
- 5. 가트너는 올해 전 세계 AI 지출이 2조 7000억 달러에 이를 것으로 전망합니다.  _(자막: 전 세계 AI 지출 / 2조 7000억 달러 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 2026년 IT 대격변과 AI
설비투자 780조 원 돌파와 사스포칼립스의 충격

✔️ 에이전틱 AI와 SW 시장 균열
✔️ 천문학적 인프라 투자의 도래
✔️ 데이터로 보는 인프라 투자 현황
✔️ 전력 병목과 수익성 검증이 남긴 과제

💬 메타아재 한마디: 투자가 수익으로 이어질지 봐야 해.
🗞️ 출처: IT조선 · 2026-12-20 / 아이티데일리 · 2026-11-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: HaeB / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Swilsonmc / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #IT경제 #카드뉴스 #뉴스정리 #마이크로소프트 #구글
```

</details>

---

### 5. [수도권 청약] 마지막 청약 3432가구 쏟아진다

- 기사: [[분양 한눈에] 올해 마지막 주 전국 3432가구 청약…인천·청주·진주 눈길](https://www.msn.com/ko-kr/news/other/분양-한눈에-올해-마지막-주-전국-3432가구-청약-인천-청주-진주-눈길/ar-AA2klBUS) · 글로벌이코노믹 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3728자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 bullet '수도권 5곳에서 1698가구 공급하며 전체의 49.5% 차지'이 33자로 길다. 28자 

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 마지막 청약 3432가구 쏟아진다 |
| 2 | 전국 10곳에서 진행되는 올해 마지막 청약 |
| 3 | 29일 하루에만 물량 80% 이상 집중 |
| 4 | 인천 영종·검단과 청주·진주에 공급 집중 |
| 5 | 인천 분양가상한제 적용과 청주 주상복합 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 올해 마지막 청약 3432가구 / 인천·청주·진주에 집중
- 1. 올해 마지막 주 전국 10곳에서 총 3432가구의 청약이 진행돼요.  _(자막: 올해 마지막 주 청약 / 전국 3432가구 공급 · 표정: `smile`)_
- 2. 특히 29일 하루 동안 전체 물량의 80.9퍼센트가 집중됐습니다.  _(자막: 29일 하루 동안 / 물량 80.9% 집중 · 표정: `thinking`)_
- 3. 수도권에서는 인천 영종과 검단 등에 1058가구가 공급돼요.  _(자막: 수도권 인천 지역 / 1058가구 공급 · 표정: `smile`)_
- 4. 지방에서는 진주 엘리프 진주와 청주 에르노 클래식 등이 청약을 받습니다.  _(자막: 지방 주요 단지 / 청주·진주 청약 진행 · 표정: `thinking`)_
- 5. 이번 주에는 신정 연휴를 앞두고 견본주택 개관은 없으니 일정을 잘 확인하세요.  _(자막: 신정 연휴 앞두고 / 견본주택 개관 없음 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 마지막 청약 3432가구 쏟아진다
인천·청주·진주 중심의 12월 5주 분양 일정

✔️ 전국 10곳에서 진행되는 올해 마지막 청약
✔️ 29일 하루에만 물량 80% 이상 집중
✔️ 인천 영종·검단과 청주·진주에 공급 집중
✔️ 인천 분양가상한제 적용과 청주 주상복합

💬 메타아재 한마디: 올해 마지막 분양 시장의 향방을 지켜보자
🗞️ 출처: 글로벌이코노믹 · 2026-12-25 / 위클리오늘 · 2026-12-24 / 한국금융신문 · 2026-12-24
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Batcheller, Tryphosa Bates, 1878- / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #자이에스앤디
```

</details>

---

### 6. [수도권 청약] 공급은 늘었는데 청약은 반토막 난 이유

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11872자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 2장 bullet '수도권 평균 경쟁률 10.54대 1에서 6.31대 1로 하락'이 33자로 길다. 28자 

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급은 늘었는데 청약은 반토막 난 이유 |
| 2 | 공급 12% 증가 속 청약은 33% 줄었다 |
| 3 | 분양가 상승과 대출 규제 |
| 4 | 지역별 미달률과 최고 경쟁률 |
| 5 | 내년 분양시장은 금리와 대출 규제가 좌우한다 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공급 늘었는데 / 청약은 반토막 났다?
- 1. 올해 수도권 일반공급은 늘었지만 1순위 청약 접수는 크게 줄었습니다.  _(자막: 수도권 공급은 늘었지만 / 청약 접수는 크게 감소 · 표정: `thinking`)_
- 2. 수도권 평균 경쟁률이 6.31대 1로 하락하며 엇박자를 보였어요.  _(자막: 평균 경쟁률은 하락 / 수도권 청약시장 엇박자 · 표정: `serious`)_
- 3. 서울 민간아파트 분양가가 1년 새 34% 급등한 탓입니다.  _(자막: 서울 민간아파트 분양가 / 1년 사이 34% 급등 · 표정: `surprised`)_
- 4. 여기에 대출 규제까지 겹치면서 초기 자금 마련 부담이 커졌어요.  _(자막: 대출 규제까지 겹쳐서 / 자금 마련 부담 가중 · 표정: `worried`)_
- 5. 결국 당첨 가능성보다 자금 조달 능력을 따지는 시장으로 변했습니다.  _(자막: 당첨 가능성 대신 / 자금 중심 시장으로 변화 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급은 늘었는데 청약은 반토막 난 이유
2026년 청약시장 엇박자와 자금 중심 선별 투자 흐름

✔️ 공급 12% 증가 속 청약은 33% 줄었다
✔️ 분양가 상승과 대출 규제
✔️ 지역별 미달률과 최고 경쟁률
✔️ 내년 분양시장은 금리와 대출 규제가 좌우한다

💬 메타아재 한마디: 자금 조달 계획부터 세워야 해
🗞️ 출처: 조세금융신문 · 2026-12-11 / 서울신문 · 2026-10-06 / ETODAY · 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산시장 #카드뉴스 #뉴스정리 #직방 #한국부동산원
```

</details>

---

### 7. [수도권 청약] 마지막 청약, 전국 3432가구 공급

- 기사: [[주간분양] 올해 마지막 청약 기회…전국 10곳서 3432가구 공급](https://www.msn.com/ko-kr/money/부동산/주간분양-올해-마지막-청약-기회-전국-10곳서-3432가구-공급/ar-AA2kip4V) · 데일리안 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 2182자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 제목이 25자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 마지막 청약, 전국 3432가구 공급 |
| 2 | 12월 5주 전국 10곳서 올해 마지막 청약 |
| 3 | 수도권 1698가구·비수도권 1734가구 공급 |
| 4 | 영종·진주·청주 지역별 주요 단지 청약 |
| 5 | 분양가상한제 적용 단지 중심 관심 집중 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 올해 마지막 청약 기회 / 전국 10곳서 3432가구 공급
- 1. 올해 마지막 12월 5주 차 청약이 시작됐습니다.  _(자막: 올해 마지막 청약 시작 / 전국 10곳서 공급 · 표정: `happy`)_
- 2. 전국 10개 단지에서 총 3432가구가 공급되는데요.  _(자막: 전국 10개 단지에서 / 총 3432가구 청약 · 표정: `thinking`)_
- 3. 수도권은 1698가구, 비수도권은 1734가구가 나옵니다.  _(자막: 수도권 1698가구 / 비수도권 1734가구 · 표정: `smile`)_
- 4. 인천 영종과 진주, 청주 등에서 청약 접수가 진행돼요.  _(자막: 영종·진주·청주 등 / 주요 지역 청약 진행 · 표정: `surprised`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 마지막 청약, 전국 3432가구 공급
수도권과 지방에서 진행되는 연말 마지막 청약 일정

✔️ 12월 5주 전국 10곳서 올해 마지막 청약
✔️ 수도권 1698가구·비수도권 1734가구 공급
✔️ 영종·진주·청주 지역별 주요 단지 청약
✔️ 분양가상한제 적용 단지 중심 관심 집중

💬 메타아재 한마디: 올해 마지막 청약 시장의 최종 성적이 발표된다
🗞️ 출처: 데일리안 · 2026-12-24 / 연합뉴스 · 2026-12-26 / 한국금융신문 · 2026-12-24
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Batcheller, Tryphosa Bates, 1878- / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #자이에스앤디
```

</details>

---

### 8. [부동산 분양] 분양 단지 조회수 2.5배 급증

- 기사: [집품 내 분양 단지 평균 조회수 147.7% 증가… 상위 3곳 쏠림 뚜렷](https://economist.co.kr/article/view/ecn202612230028) · 이코노미스트
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 4649자
- ⚠️ 확인 필요 2건: '3곳'이(가) 2장과 3장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다. / 4장 bullet '집품 누적 가입 중개사무소 수는 1월 대비 133.4% 증가'이 33자로 길다. 28자 

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 분양 단지 조회수 2.5배 급증 |
| 2 | 청약 열기에 조회수 폭증 |
| 3 | 무순위 줍줍과 거주 후기 확인 |
| 4 | 플랫폼 통계로 본 청약 시장 |
| 5 | 공급 조건과 거주 환경 비교 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 분양 단지 조회수 2.5배 급증 / 상위 3곳 쏠림과 무순위 청약 열풍
- 1. 부동산 플랫폼 집품에서 분양 단지 평균 조회수가 147.7% 급증했습니다.  _(자막: 집품 분양 단지 조회수 / 147.7% 급증 · 표정: `surprised`)_
- 2. 조회수 상위 3곳이 나머지 단지 평균의 14.6배에 달하며 쏠림이 뚜렷했는데요.  _(자막: 상위 3곳에 쏠림 뚜렷 / 나머지 평균의 14.6배 · 표정: `thinking`)_
- 3. 알고 보니 상위 3곳 모두 무순위나 임의공급을 진행한 단지들이었습니다.  _(자막: 상위 3곳 모두 / 무순위·임의공급 진행 · 표정: `serious`)_
- 4. 실제로 세종시 수루배마을1단지 무순위 청약에는 1만1292명이 몰렸습니다.  _(자막: 수루배마을1단지 1가구 / 1만1292명 몰려 · 표정: `surprised`)_
- 5. 이 때문에 공고문 외에도 실거주 후기를 검토하는 수요가 급증했습니다.  _(자막: 공고문 외에 / 실거주 후기 검토 급증 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 분양 단지 조회수 2.5배 급증
집품 분석서 상위 3곳 쏠림과 무순위 청약 열풍 확인

✔️ 청약 열기에 조회수 폭증
✔️ 무순위 줍줍과 거주 후기 확인
✔️ 플랫폼 통계로 본 청약 시장
✔️ 공급 조건과 거주 환경 비교

💬 메타아재 한마디: 분양 쏠림일수록 현장 실거주 정보 검토가 핵심이다
🗞️ 출처: 이코노미스트 · 2026-12-26 / 신아일보 · 2026-12-22 / beSUCCESS · 2026-12-21
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Vincent van Zeijst / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jpbarrass / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #넥스트그라운드 #집품
```

</details>

---

### 9. [부동산 분양] 올해 마지막 분양

- 기사: [올해 12월 마지막 분양…전국 3432가구 청약](https://dealsite.co.kr/articles/175325) · 딜사이트
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 2294자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 4장 role이 '양측 입장'인데 입장 대비(A ▸ / B ▸)가 없다. 대비할 당사자가 없으면 role을  / '10곳'이(가) 2장과 5장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 올해 마지막 분양 |
| 2 | 올해 마지막 주 3432가구 청약 |
| 3 | 수도권과 지방 주요 단지 청약 |
| 4 | 숫자로 보기 |
| 5 | 당첨자 발표 9곳과 정당계약 10곳 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 올해 마지막 12월 분양 / 전국 3432가구 청약 돌입
- 1. 올해 마지막 주에 전국에서 총 3432가구의 청약 접수가 시작됐습니다.  _(자막: 올해 마지막 주 / 전국 3432가구 청약 · 표정: `happy`)_
- 2. 이번 청약은 전국 10곳에서 진행되며 수도권에서는 5개 단지가 공급됩니다.  _(자막: 전국 10곳 청약 진행 / 수도권 5개 단지 공급 · 표정: `thinking`)_
- 3. 특히 29일에는 영종 에테르 자이르네와 엘리프 진주 등의 1순위 접수가 진행돼요.  _(자막: 영종 에테르 자이르네 / 엘리프 진주 1순위 접수 · 표정: `smile`)_
- 4. 이 밖에도 당첨자 발표 9곳과 정당계약 10곳의 일정이 함께 진행됩니다.  _(자막: 당첨자 발표 9곳 / 정당계약 10곳 진행 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 올해 마지막 분양
전국 3432가구 청약 돌입

✔️ 올해 마지막 주 3432가구 청약
✔️ 수도권과 지방 주요 단지 청약
✔️ 숫자로 보기
✔️ 당첨자 발표 9곳과 정당계약 10곳

💬 메타아재 한마디: 올해 마지막 청약 일정 꼼꼼히 챙기자
🗞️ 출처: 딜사이트 · 2026-12-26 / 연합뉴스 · 2026-12-26
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Wilfredo Rodríguez (Wilfredor) / CC0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #자이에스앤디
```

</details>

---

### 10. [KBO] 노시환 한화 복귀와 페어차일드 영입

- 기사: ['1년 10억' 한화와 '전격 계약' 진짜 이유 → KBO 최강 외야진 탄생하나](https://www.mt.co.kr/sports/2026/12/26/2026122514592968044) · 머니투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 4975자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261226/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 노시환 한화 복귀와 페어차일드 영입 |
| 2 | 노시환 MLB 계약 무산, 한화로 복귀 |
| 3 | 직장폐쇄 앞둔 MLB와 계약 불발 |
| 4 | 노시환 통산 성적과 페어차일드 계약 |
| 5 | 한화 이글스 외야진 재편과 전망 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 노시환 307억 한화 복귀 / 페어차일드 10억 영입
- 1. 메이저리그 도전에 나섰던 노시환 선수가 끝내 오퍼를 받지 못하고 한화로 복귀했습니다.  _(자막: 노시환 선수 / 한화로 복귀 · 표정: `thinking`)_
- 2. 이 때문에 포스팅 마감 시한을 넘기며 11년 최대 307억 원 계약이 그대로 발동됐습니다.  _(자막: 11년 최대 307억 원 / 계약 발동 · 표정: `serious`)_
- 3. 당시 MLB는 직장폐쇄 가능성으로 대형 영입이 정체되면서 계약이 불발됐습니다.  _(자막: MLB 직장폐쇄 / 계약 불발 · 표정: `worried`)_
- 4. 결국 한화는 외야수 페어차일드까지 80만 달러, 약 10억 7000만 원에 영입했습니다.  _(자막: 페어차일드 영입 / 약 10억 7000만 원 · 표정: `happy`)_
- 5. 이로써 문현빈, 페어차일드, 강백호로 이어지는 외야진이 새롭게 구축됐습니다.  _(자막: 새로운 외야진 구축 / 전력 강화 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 노시환 한화 복귀와 페어차일드 영입
메이저리그 도전 멈춘 노시환, 307억 계약 발동

✔️ 노시환 MLB 계약 무산, 한화로 복귀
✔️ 직장폐쇄 앞둔 MLB와 계약 불발
✔️ 노시환 통산 성적과 페어차일드 계약
✔️ 한화 이글스 외야진 재편과 전망

💬 메타아재 한마디: 노시환 복귀로 한화 전력 안정
🗞️ 출처: 머니투데이 · 위키트리 / 2026-12-01
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #증권경제 #카드뉴스 #뉴스정리 #한화이글스 #노시환
```

</details>

---
