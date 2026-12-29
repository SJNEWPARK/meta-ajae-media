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

## 오늘의 카드뉴스 (2026-12-29 13:55 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 트럼프, 쿠바 전격 폭격

- 기사: [이란전과 다른 쿠바 공습…글로벌 경제 충격 제한적인 이유는](https://www.msn.com/ko-kr/money/경제/이란전과-다른-쿠바-공습-글로벌-경제-충격-제한적인-이유는/ar-AA2ktCNO) · 헤럴드경제 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 7965자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 4장 bullet '11월 13일 기준 미 국방부가 집계한 이란전 전비 483억달러'이 35자로 길다. 28

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft01_05.png" width="150">
</p>

▶ [릴스 20초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 트럼프, 쿠바 전격 폭격 |
| 2 | 아바나 공습 감행한 미국 |
| 3 | 국정 난맥 속 정치적 승리 집착 |
| 4 | 전비와 피해로 본 전쟁 실상 |
| 5 | 경제적 파장과 불투명한 출구전략 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 트럼프, 쿠바 전격 폭격 / 이란전 이어 추가 개입
- 1. 미국 트럼프 대통령이 쿠바 수도 아바나를 전격 공습했습니다.  _(자막: 미국 트럼프 대통령 / 쿠바 수도 아바나 공습 · 표정: `surprised`)_
- 2. 물가 안정 실패와 이란전 여론 악화를 덮으려는 의도입니다.  _(자막: 물가 안정 및 정책 실패 / 이란전 여론 악화 · 표정: `thinking`)_
- 3. 이란전 전비는 483억달러에 달하고 미군 11명이 숨졌습니다.  _(자막: 이란전 전비 483억달러 / 숨진 미군 병력 11명 · 표정: `serious`)_
- 4. 결국 쿠바 지도부가 단교를 선언하며 긴장이 고조됐습니다.  _(자막: 쿠바 지도부 반발 / 단교 선언 · 표정: `angry`)_
- 5. 이 때문에 카리브해 운송 차질 등 경제 파장이 우려됩니다.  _(자막: 카리브해 해상 운송 차질 / 경제 파장 확대 우려 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 트럼프, 쿠바 전격 폭격
이란전 실패 덮으려 '정권교체' 칼 빼들었다

✔️ 아바나 공습 감행한 미국
✔️ 국정 난맥 속 정치적 승리 집착
✔️ 전비와 피해로 본 전쟁 실상
✔️ 경제적 파장과 불투명한 출구전략

💬 메타아재 한마디: 제2의 이란전 우려 속 출구전략이 보이지 않는다
🗞️ 출처: 헤럴드경제 on MSN · 2026-12-28 / 뉴시안 · 2026-12-29 / 뉴스핌 · 2026-12-29
📷 사진: Daniel Torok / Public domain / Wikimedia Commons
📷 사진: From top, clockwise: File:Capitolio, Hab / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: U.S. Department of State / Public domain / Wikimedia Commons
📷 사진: Touch Of Light / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Kmusser / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #국제정치 #카드뉴스 #뉴스정리 #도널드트럼프 #마코루비오
```

</details>

---

### 2. [경제] 반도체 업고 4% 성장을 보는 한국 경제

- 기사: [[2027전망] 4%대 성장 바라보는 한국 경제…민생 회복이 관건](https://www.yna.co.kr/view/AKR20261221135100002) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 8117자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft02_05.png" width="150">
</p>

▶ [릴스 25초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 반도체 업고 4% 성장을 보는 한국 경제 |
| 2 | 수출 1조 달러 돌파와 4% 성장 기대 |
| 3 | 반도체 비중 급증과 기관별 전망 엇갈림 |
| 4 | 금리 인상과 가계 이자 부담 가중 |
| 5 | 금리와 AI 투자 향방이 가를 내년 경제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수출 1조 달러 돌파 / 4% 성장 뒤 가계이자 7조
- 1. 수출 1조 달러를 돌파하며 2027년 4%대 성장 전망이 나왔습니다.  _(자막: 사상 첫 수출 1조 달러 / 2027년 4%대 성장 기대 · 표정: `surprised`)_
- 2. AI 열풍을 탄 반도체 수요가 한국 경제 전체를 강하게 끌어올렸어요.  _(자막: AI 반도체 수요 폭발 / 한국 경제 성장 견인 · 표정: `happy`)_
- 3. 한국은행은 성장률을 4.1%로 올렸고 반도체 비중도 20%를 넘었습니다.  _(자막: 한은 전망치 4.1% 상향 / 반도체 비중 20.7% 돌파 · 표정: `thinking`)_
- 4. 그런데 대출 금리가 5%대로 오르며 가계와 기업 이자만 7조 원 늘었습니다.  _(자막: 가계대출 금리 5.02% / 연간 이자 7조 원 증가 · 표정: `worried`)_
- 5. 결국 반도체 호황 뒤에 숨은 고금리와 내수 부진을 해결하는 게 관건입니다.  _(자막: 반도체 쏠림과 고금리 / 내수 회복이 남은 과제 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 반도체 업고 4% 성장을 보는 한국 경제
수출 사상 최대 1조 달러 돌파 속 남은 과제

✔️ 수출 1조 달러 돌파와 4% 성장 기대
✔️ 반도체 비중 급증과 기관별 전망 엇갈림
✔️ 금리 인상과 가계 이자 부담 가중
✔️ 금리와 AI 투자 향방이 가를 내년 경제

💬 메타아재 한마디: 반도체 호황의 온기가 골목상권으로 퍼져야 한다
🗞️ 출처: 연합뉴스 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Mostly1 / Public domain / Wikimedia Commons

#메타아재 #경제전망 #카드뉴스 #뉴스정리 #한국은행 #한국개발연구원
```

</details>

---

### 3. [AI] AI로 논문 200편 뚝딱, 학계가 발칵 뒤집혔다

- 기사: [논문 100편으로 본 2026년, AI가 AI를 고치기 시작했다 [이승현의 AI 네이티브]](https://www.msn.com/ko-kr/news/other/논문-100편으로-본-2026년-ai가-ai를-고치기-시작했다-이승현의-ai-네이티브/ar-AA2kv0AL) · IT 조선 on MSN
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 7586자
- ⚠️ 확인 필요 16건: 1장(표지) 제목이 27자로 길다. 22자 이내로 줄인다. / 2장 제목이 29자로 길다. 22자 이내로 줄인다. / 2장 bullet '시카고대 폴슨 교수 논문 257편을 학술사이트 SSRN이 삭제'이 34자로 길다. 28자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft03_05.png" width="150">
</p>

▶ [릴스 28초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261229/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI로 논문 200편 뚝딱, 학계가 발칵 뒤집혔다 |
| 2 | 교수 1명이 9개월간 200편, 결국 논문 대량 삭제 |
| 3 | 챗GPT 등장 4년 만에 허위 참고문헌 8배 폭증 |
| 4 | 생산적인 도구 활용 vs 저품질 연구의 학계 교란 |
| 5 | 국내 우수 논문 8.8% 오염, 석박사 논문도 비상 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI로 논문 200편 뚝딱 / 학계 발칵 뒤집혔다
- 1. 시카고대 폴슨 교수가 9개월 동안 논문 200편을 쏟아내면서 학계가 발칵 뒤집혔습니다.  _(자막: 9개월간 논문 200편 / 학계 발칵 뒤집혔다 · 표정: `surprised`)_
- 2. 결국 학술사이트 SSRN은 유령 문헌 인용 등이 문제가 된 논문 257편을 삭제하고 계정을 동결했어요.  _(자막: 논문 257편 삭제 / 연구자 계정 동결 · 표정: `serious`)_
- 3. 챗GPT 등장 이후 글로벌 학술 논문 투고량이 68퍼센트나 급증했는데요.  _(자막: 논문 투고량 68% 급증 / 챗GPT 등장 이후 · 표정: `thinking`)_
- 4. 이 때문에 국내 우수학술지에서도 허위 인용이 5년 전보다 8배 이상 폭증했습니다.  _(자막: 국내 우수학술지 허위 인용 / 5년 전보다 8배 폭증 · 표정: `worried`)_
- 5. 결국 석박사 논문까지 비상이 걸리면서 학술 데이터 오염 정화가 과제로 떠올랐습니다.  _(자막: 석박사 논문까지 비상 / 학술 데이터 오염 과제 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI로 논문 200편 뚝딱, 학계가 발칵 뒤집혔다
존재하지 않는 유령 문헌 인용까지 번진 학술 오염 실태

✔️ 교수 1명이 9개월간 200편, 결국 논문 대량 삭제
✔️ 챗GPT 등장 4년 만에 허위 참고문헌 8배 폭증
✔️ 생산적인 도구 활용 vs 저품질 연구의 학계 교란
✔️ 국내 우수 논문 8.8% 오염, 석박사 논문도 비상

💬 메타아재 한마디: AI가 쓴 엉터리 각주가 지식 생태계를 흔든다
🗞️ 출처: IT조선 · 2026-09-24 / 경향신문 · 2026-11-26
📷 사진: Magdalen_College_Tower..jpg : Alexis O'C / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Daniel X. O'Neil from USA / CC BY 2.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #니콜라스폴슨시카고대교수 #SSRN
```

</details>

---

### 4. [AI] 피클·버드 대약진

- 기사: [[기획] 피클·버드 대약진… ‘AI 비서’ 토종의 반란](https://www.dt.co.kr/article/12102835) · 디지털타임스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6205자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 피클·버드 대약진 |
| 2 | 피클 300만명 돌파 |
| 3 | 마케팅과 플랫폼 효과 |
| 4 | 주요 앱 이용자 현황 |
| 5 | 공공 프로젝트와 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 토종 AI 비서 '피클' / 주간 이용자 300만 돌파
- 1. 국내 개인용 AI 비서 시장에서 토종 앱들이 거침없는 대약진을 보여주고 있습니다.  _(자막: 토종 AI 비서 대약진 / 시장 휩쓴 반란 · 표정: `surprised`)_
- 2. 특히 AI 비서 피클은 주간 이용자 314만 명을 넘어서며 선두 자리를 굳혔어요.  _(자막: 피클 주간 이용자 / 314만 명 돌파 · 표정: `smile`)_
- 3. 여기에 네이버 버드도 일주일 만에 164% 급증하며 4위로 올라섰습니다.  _(자막: 네이버 버드 급증 / 일주일 새 164%↑ · 표정: `surprised`)_
- 4. 네이버가 진행한 2천 원 포인트 마케팅과 기존 생태계 연동이 효과를 냈는데요.  _(자막: 네이버페이 이벤트 / 생태계 연동 효과 · 표정: `thinking`)_
- 5. 결국 이용자 대신 식당을 예약하는 실행력이 토종 앱들의 인기를 이끌었습니다.  _(자막: 식당 예약 실행력 / 토종 앱 인기 비결 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 피클·버드 대약진
개인용 AI 비서 시장 휩쓴 토종 앱의 반란

✔️ 피클 300만명 돌파
✔️ 마케팅과 플랫폼 효과
✔️ 주요 앱 이용자 현황
✔️ 공공 프로젝트와 과제

💬 메타아재 한마디: 토종 AI 비서가 정부 지원과 맞물린다.
🗞️ 출처: 디지털타임스 · 2026-12-28 / 매일경제 · 2026-12-28 / 연합뉴스 · 2026-12-28
📷 사진: Maskkwon / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #IT테크 #카드뉴스 #뉴스정리 #피클 #네이버
```

</details>

---

### 5. [수도권 청약] 공급은 늘었는데 청약은 줄었다

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 10395자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급은 늘었는데 청약은 줄었다 |
| 2 | 수도권 공급과 청약의 엇박자 |
| 3 | 강남권 물량 급감과 대출 규제 |
| 4 | 지역별로 갈린 청약 성적표 |
| 5 | 자금 중심 시장으로 바뀐 분양 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공급 늘었는데 / 청약은 오히려 줄었다
- 1. 올해 수도권 일반공급은 4만4509가구로 늘었지만 1순위 청약 접수는 32.9% 줄었습니다.  _(자막: 일반공급 4만4509가구 / 청약 접수 32.9% 감소 · 표정: `thinking`)_
- 2. 그런데 서울 1순위 청약 신청자는 4년 만에 최저를 기록하며 지역별로 성적표가 갈렸습니다.  _(자막: 서울 1순위 청약자 / 4년 만에 최저 기록 · 표정: `serious`)_
- 3. 이 때문에 수도권 미달 가구의 87%는 경기에서 발생했고 경쟁률도 6.31대 1로 하락했습니다.  _(자막: 경기 미달 87% 발생 / 평균 경쟁률 6.31대 1 · 표정: `worried`)_
- 4. 결국 서초구 아크로드서초는 1099대 1을 기록했지만 분양가 상승과 대출 규제로 부담이 커졌습니다.  _(자막: 아크로드서초 1099대 1 / 자금 부담 가중된 시장 · 표정: `serious`)_
- 5. 함영진 랩장은 상환 능력까지 계산하는 자금 중심의 시장으로 변했다고 평가했습니다.  _(자막: 자금 중심 시장 변화 / 상환 능력 계산 필요 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급은 늘었는데 청약은 줄었다
2026년 수도권 아파트 청약시장 진단

✔️ 수도권 공급과 청약의 엇박자
✔️ 강남권 물량 급감과 대출 규제
✔️ 지역별로 갈린 청약 성적표
✔️ 자금 중심 시장으로 바뀐 분양

💬 메타아재 한마디: 철저한 자금 계산이 필수인 시대.
🗞️ 출처: 조세금융신문 · 2026-12-11 / ETODAY · 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Unknown author Unknown author / Public domain / Wikimedia Commons
📷 사진: User:IRTC1015 / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #한국부동산원
```

</details>

---

### 6. [수도권 청약] 1월 아파트 분양 물량, 전년 대비 73% 급증

- 기사: [새해 첫 달 수도권 분양시장 '큰 장' 건설업계 내년 기상도는 '흐림'](https://www.msn.com/ko-kr/news/other/새해-첫-달-수도권-분양시장-큰-장-건설업계-내년-기상도는-흐림/ar-AA2kv6QI) · M투데이 on MSN
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 8035자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 26자로 길다. 22자 이내로 줄인다. / 5장 comment가 30자로 길다. 25자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 1월 아파트 분양 물량, 전년 대비 73% 급증 |
| 2 | 1월 전국 아파트 1만5878가구 분양 예정 |
| 3 | 연내 미뤄진 분양 일정과 수도권 정비사업 |
| 4 | 수도권 집중 공급과 공공분양 확대 계획 |
| 5 | 청약 결과가 가늠할 새해 분양시장 분위기 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 1월 아파트 분양 물량 / 전년 대비 73% 급증
- 1. 2027년 1월 전국 아파트 분양 물량이 전년 대비 73%나 급증했습니다.  _(자막: 1월 아파트 분양 물량 / 전년 대비 73% 급증 · 표정: `surprised`)_
- 2. 올해 미뤄졌던 분양 일정이 순연되면서 총 1만5878가구가 공급됩니다.  _(자막: 일정 순연으로 / 1만5878가구 공급 · 표정: `thinking`)_
- 3. 특히 수도권 물량이 전체의 73%를 차지하며 과천과 서울 강북 등에 집중됩니다.  _(자막: 수도권에 집중된 물량 / 전체의 73% 차지 · 표정: `serious`)_
- 4. 국토부도 2027년 수도권 공공분양 3만5000가구 모집을 계획하고 있어요.  _(자막: 수도권 공공분양 / 3만5000가구 모집 · 표정: `smile`)_
- 5. 다만 여전한 자금조달 부담 속에 이번 청약 결과가 새해 시장 지표가 될 전망입니다.  _(자막: 여전한 자금조달 부담 / 청약 결과가 지표 역할 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 1월 아파트 분양 물량, 전년 대비 73% 급증
경기 과천과 서울 강북 등 수도권 정비사업 단지 대거 공급

✔️ 1월 전국 아파트 1만5878가구 분양 예정
✔️ 연내 미뤄진 분양 일정과 수도권 정비사업
✔️ 수도권 집중 공급과 공공분양 확대 계획
✔️ 청약 결과가 가늠할 새해 분양시장 분위기

💬 메타아재 한마디: 수도권 청약 성적표가 시장의 바로미터가 될 전망입니다.
🗞️ 출처: 직방 · 2026-12-28
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #국토교통부
```

</details>

---

### 7. [수도권 청약] 경기 청약 2대 1 붕괴

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9350자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 경기 청약 2대 1 붕괴 |
| 2 | 전국 분양 단지 절반 이상 1순위 미달 |
| 3 | 금리 인상과 집값 둔화로 청약시장 침체 |
| 4 | 주요 지역별 1순위 청약 경쟁률 현황 |
| 5 | 지방 대단지까지 번진 미달과 전망 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 경기 청약 2대 1 붕괴 / 서울도 31개월 만에 최저
- 1. 뜨겁던 수도권 청약 시장이 차갑게 식었습니다. 경기도 청약 경쟁률이 처음으로 2대 1 아래로 떨어졌거든요.  _(자막: 경기 청약 2대 1 붕괴 / 수도권 시장도 냉랭 · 표정: `surprised`)_
- 2. 서울 역시 69.02대 1을 기록하며 31개월 만에 가장 낮은 수치를 보였습니다. 전국 분양 단지 절반 이상이 1순위 미달을 겪었죠.  _(자막: 서울 31개월 만에 최저 / 전국 단지 절반 미달 · 표정: `thinking`)_
- 3. 이 때문에 11월 전국 1순위 청약 접수 건수는 전월보다 85.9%나 급감했습니다. 금리 인상으로 금융 부담이 커진 탓이 큽니다.  _(자막: 청약 접수 85.9% 급감 / 금리 인상 부담 가중 · 표정: `worried`)_
- 4. 결국 입주 때까지 이자를 감당할 단지가 줄어들면서 관망세가 이어지고 있습니다. 실수요자분들은 더욱 신중한 접근이 필요해 보여요.  _(자막: 관망세 지속 / 신중한 접근 필요 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 경기 청약 2대 1 붕괴
전국 단지 절반 이상이 1순위 모집 가구 수 미달

✔️ 전국 분양 단지 절반 이상 1순위 미달
✔️ 금리 인상과 집값 둔화로 청약시장 침체
✔️ 주요 지역별 1순위 청약 경쟁률 현황
✔️ 지방 대단지까지 번진 미달과 전망

💬 메타아재 한마디: 금리 부담에 청약시장도 꽁꽁 얼어붙었네
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18 / 브릿지경제 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Unknown author Unknown author / Public domain / Wikimedia Commons
📷 사진: Jim.henderson / CC0 / Wikimedia Commons
📷 사진: Whiteghost.ink / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원
```

</details>

---

### 8. [부동산 분양] 새해 첫 달 전국 아파트 분양 시작

- 기사: [새해 첫 달 전국 아파트 분양 1.6만 가구…넷 중 하나는 과천에 [부동산360]](https://www.msn.com/ko-kr/money/부동산/새해-첫-달-전국-아파트-분양-1-6만-가구-넷-중-하나는-과천에-부동산360/ar-AA2krJ4S) · 헤럴드경제 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3581자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '1만'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 새해 첫 달 전국 아파트 분양 시작 |
| 2 | 작년보다 73% 늘어난 1만5878가구 공급 |
| 3 | 이월된 사업장과 수도권 정비사업 맞물려 |
| 4 | 수도권 집중 공급 속 과천 물량 눈길 |
| 5 | 전셋값 상승 속 청약 성적 엇갈릴 전망 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 새해 첫 달 아파트 분양 / 전국 1만5878가구 공급
- 1. 새해 첫 달인 2027년 1월, 전국 아파트 분양 물량이 1만5878가구로 집계됐습니다.  _(자막: 2027년 1월 아파트 분양 / 1만5878가구 공급 · 표정: `surprised`)_
- 2. 작년 동월 대비 73%나 늘어난 수치인데, 이 중 73%가 수도권에 집중됐습니다.  _(자막: 작년보다 73% 증가 / 수도권에 집중 공급 · 표정: `thinking`)_
- 3. 특히 경기 과천에서만 4071가구가 나와 전체 물량의 26%를 차지했습니다.  _(자막: 경기 과천 4071가구 / 전체의 26% 차지 · 표정: `serious`)_
- 4. 올해 계획했던 사업장 일정이 이월되고 수도권 정비사업 단지가 겹쳤기 때문입니다.  _(자막: 사업장 일정 이월 / 정비사업 단지 집중 · 표정: `thinking`)_
- 5. 다만 전셋값 상승 속에서도 금리와 대출 규제로 단지별 청약 성적은 엇갈릴 전망입니다.  _(자막: 전셋값 상승과 대출 규제 / 청약 성적 엇갈릴 전망 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 새해 첫 달 전국 아파트 분양 시작
수도권에 73% 집중, 과천이 전체 26% 차지

✔️ 작년보다 73% 늘어난 1만5878가구 공급
✔️ 이월된 사업장과 수도권 정비사업 맞물려
✔️ 수도권 집중 공급 속 과천 물량 눈길
✔️ 전셋값 상승 속 청약 성적 엇갈릴 전망

💬 메타아재 한마디: 대출 규제 속 입지가 청약 성적을 가른다
🗞️ 출처: 헤럴드경제 · 2026-12-27 / 현대경제 · 2026-12-28 / 시사경제신문 · 2026-12-28
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Oskar Alexanderson / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #국토교통부
```

</details>

---

### 9. [부동산 분양] 내년 민간 분양 18만 가구

- 기사: [내년 전국 민간아파트 분양 18만6천호…올해보다 3.5% 감소](https://www.yna.co.kr/view/AKR20261226048400003) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9920자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 민간 분양 18만 가구 |
| 2 | 내년 분양 18만 가구로 감소 |
| 3 | 수도권과 정비사업 쏠림 |
| 4 | 과거 연평균의 70% 밑돌아 |
| 5 | 금리 변수로 남은 공급 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 민간 분양 18만 가구 / 올해보다 3.5% 줄어듭니다
- 1. 내년 전국 민간 아파트 분양 계획은 18만6461가구로 집계됐습니다.  _(자막: 내년 민간 아파트 분양 / 18만6461가구 집계 · 표정: `thinking`)_
- 2. 이는 올해 분양 실적 19만3277가구보다 3.5% 줄어든 수준입니다.  _(자막: 올해 실적 19만3277가구 / 3.5% 줄어든 수치 · 표정: `serious`)_
- 3. 특히 수도권 물량이 전체의 53.5%를 차지하고 있습니다.  _(자막: 수도권 물량 9만9745가구 / 전체의 53.5% 차지 · 표정: `thinking`)_
- 4. 하지만 과거 연평균 26만9천가구와 비교하면 70%에도 미치지 못합니다.  _(자막: 과거 연평균 비교 시 / 70%에도 못 미쳐 · 표정: `worried`)_
- 5. 결국 정비사업은 이주비 대출 규제와 금리 변화에 영향을 받습니다.  _(자막: 기준금리 연 3.25% / 실제 공급 주목 필요 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 민간 분양 18만 가구
올해보다 줄어든 시공평가 100위권 분양 계획

✔️ 내년 분양 18만 가구로 감소
✔️ 수도권과 정비사업 쏠림
✔️ 과거 연평균의 70% 밑돌아
✔️ 금리 변수로 남은 공급

💬 메타아재 한마디: 금리 인상과 대출 규정 속 실제 공급을 지켜보자
🗞️ 출처: 연합뉴스 · 2026-12-27 / 뉴스핌 · 2026-12-28 / 조선비즈 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산 #카드뉴스 #뉴스정리 #부동산114 #시공능력평가100위권건설사
```

</details>

---

### 10. [KBO] 김강민, NC 코디네이터로 합류

- 기사: [“KBO리그 최초” 깜짝 발표 전했던 김강민, NC 1·2·재활군 총괄한다…‘한화행’ 진종길 코치 자리는 지석훈 코치가](https://www.sportalkorea.com/news/articleView.html?idxno=2025052909553818626) · 스포탈코리아
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1634자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261229/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 김강민, NC 코디네이터로 합류 |
| 2 | KBO 최초 외야 코디네이터 맡아 |
| 3 | 은퇴와 전력강화위원 거쳐 현장으로 |
| 4 | 데이터 접목한 맞춤형 수비 강화 |
| 5 | 진종길 이직 빈자리 지석훈이 채워 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 김강민, NC 코디네이터 합류 / KBO리그 최초 외야 총괄
- 1. NC가 KBO리그 최초로 외야 코디네이터 제도를 도입했습니다.  _(자막: KBO리그 최초 도입 / 외야 코디네이터 · 표정: `surprised`)_
- 2. 은퇴 후 해설위원과 전력강화위원으로 활동했던 김강민이 그 자리를 맡았어요.  _(자막: 김강민 코디네이터 / 1·2·재활군 총괄 · 표정: `thinking`)_
- 3. 김강민은 1군과 2군, 재활군을 오가며 외야수들의 성장을 돕게 됩니다.  _(자막: 마무리캠프부터 합류 / 맞춤형 수비 강화 · 표정: `smile`)_
- 4. 결국 풍부한 선수 경험과 분석 역량을 바탕으로 데이터 접목 육성을 이끌 예정입니다.  _(자막: 데이터 접목 육성 / 이호준 감독과 호흡 · 표정: `serious`)_
- 5. 이와 함께 한화로 이직한 진종길 코치의 빈자리는 지석훈 코치가 채우게 됐어요.  _(자막: 지석훈 1군 수비 / 코칭스태프 재편 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 김강민, NC 코디네이터로 합류
KBO리그 최초 외야 코디네이터 제도 도입

✔️ KBO 최초 외야 코디네이터 맡아
✔️ 은퇴와 전력강화위원 거쳐 현장으로
✔️ 데이터 접목한 맞춤형 수비 강화
✔️ 진종길 이직 빈자리 지석훈이 채워

💬 메타아재 한마디: 레전드 수비수의 노하우가 NC 외야를 바꿀지 주목!
🗞️ 출처: 스포탈코리아 · 2026-12-28
📷 사진: KIYOUNG KIM / CC BY 2.0 / Wikimedia Commons
📷 사진: 장지용 (Jang Jiyong) / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Rienzi / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #NC다이노스 #김강민코디네이터
```

</details>

---
