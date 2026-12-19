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

## 오늘의 카드뉴스 (2026-12-19 11:36 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 사라지던 추억의 버블티, 소비자가 직접 살려냈다

- 기사: ["102만명 태어난 71년생, 10만명 어디 갔나?" 55세 동갑내기 92만명[주말의 통계]](https://www.fnnews.com/section/002008000) · 파이낸셜뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 1건 / 본문 6204자
- ⚠️ 확인 필요 11건: 1장(표지) 제목이 26자로 길다. 22자 이내로 줄인다. / 1장(표지) subtitle이 33자로 길다. 30자 이내로 줄인다. / 2장 제목이 28자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft01_05.png" width="150">
</p>

▶ [릴스 24초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 사라지던 추억의 버블티, 소비자가 직접 살려냈다 |
| 2 | 보름 만에 작년 12월 전체 매출 뛰어넘은 아마스빈 |
| 3 | 팬 계정 개설에서 시작된 폐점 매장의 극적 회생 |
| 4 | 수치로 입증된 2030 공감 소비 신드롬의 위력 |
| 5 | 화제성 기댄 확장 대신 내실 다지며 전성기 준비 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 사라지던 버블티의 반전 / 소비자가 살린 아마스빈
- 1. 한때 304곳이던 아마스빈 매장이 경쟁 심화로 104곳까지 줄었습니다.  _(자막: 매장 304곳에서 / 104곳으로 급감 · 표정: `serious`)_
- 2. 그런데 지난 9월 대학생들이 팬 계정을 만들며 살리기 운동을 시작했어요.  _(자막: 대학생 팬 계정으로 / 시작된 살리기 운동 · 표정: `thinking`)_
- 3. 이 때문에 12월 상반기 동일 점포 매출이 전년 동기 대비 100% 이상 늘었습니다.  _(자막: 12월 상반기 매출 / 전년비 100% 이상 증가 · 표정: `surprised`)_
- 4. 결국 폐점을 번복한 경북대점까지 다시 문을 열었습니다.  _(자막: 폐점 번복하고 / 다시 문 연 경북대점 · 표정: `happy`)_
- 5. 본사는 무리한 확장 대신 2027년 제2의 전성기를 준비할 방침입니다.  _(자막: 내실 다지며 / 2027년 전성기 준비 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 사라지던 추억의 버블티, 소비자가 직접 살려냈다
2030세대의 자발적 응원으로 아마스빈 매출이 두 배 급증함

✔️ 보름 만에 작년 12월 전체 매출 뛰어넘은 아마스빈
✔️ 팬 계정 개설에서 시작된 폐점 매장의 극적 회생
✔️ 수치로 입증된 2030 공감 소비 신드롬의 위력
✔️ 화제성 기댄 확장 대신 내실 다지며 전성기 준비

💬 메타아재 한마디: 진심 어린 추억이 위기의 브랜드를 다시 일으켰다
🗞️ 출처: 파이낸셜뉴스 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Oqmilteashop / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Instagram / Wikimedia Foundation / Public domain / Wikimedia Commons

#메타아재 #경제 #카드뉴스 #뉴스정리 #아마스빈운영사비케이컴퍼니 #2030소비자
```

</details>

---

### 2. [경제] 한미 정상회담 개최

- 기사: [李 대통령 “트럼프 위대한 리더십에 美 경제 살아나…미국 협조로 韓 경제·안보 안정”](https://www.asiatoday.co.kr/kn/view.php?key=20261219010007892) · 아시아투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 1831자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 4장 bullet '트럼프 대통령 ▸ 이재명 대통령을 친구로 칭하며 무역적자 논의'이 34자로 길다. 28자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft02_05.png" width="150">
</p>

▶ [릴스 20초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 한미 정상회담 개최 |
| 2 | 마러라고에서 만난 한미 정상 |
| 3 | 미국 독립 250주년과 G20 계기 |
| 4 | 경제와 안보 협력 논의 |
| 5 | 한미 경제 안보 동맹 강화 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 마러라고서 만난 한미 정상 / 이재명·트럼프 회담 개최
- 1. 18일 플로리다주 마러라고 리조트에서 한미 정상회담이 열렸습니다.  _(자막: 마러라고 리조트서 / 한미 정상회담 개최 · 표정: `smile`)_
- 2. 이재명 대통령은 트럼프 대통령의 리더십으로 미국 경제가 살아났다고 말했습니다.  _(자막: 트럼프 리더십으로 / 미국 경제 성장 · 표정: `happy`)_
- 3. 이 때문에 미국의 협조를 바탕으로 한국의 경제와 안보가 안정되고 있다고 강조했습니다.  _(자막: 미국의 협조 덕분에 / 한국 경제 안보 안정 · 표정: `thinking`)_
- 4. 결국 트럼프 대통령은 이재명 대통령을 친구로 칭하며 무역적자 해소 등을 논의했습니다.  _(자막: 이 대통령을 친구로 칭하며 / 무역적자 논의 · 표정: `surprised`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 한미 정상회담 개최
이재명 대통령, 트럼프 대통령과 마러라고 회담

✔️ 마러라고에서 만난 한미 정상
✔️ 미국 독립 250주년과 G20 계기
✔️ 경제와 안보 협력 논의
✔️ 한미 경제 안보 동맹 강화

💬 메타아재 한마디: 미국 협조 속 경제와 안보 안정을 확인한 회담
🗞️ 출처: 아시아투데이 · 2026-12-19 / 연합뉴스 · 2026-12-19 / SBS 뉴스 · 2026-12-19
📷 사진: Jud McCranie / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Republic of Korea/플리커 / 대한민국 청와대 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Daniel Torok / Public domain / Wikimedia Commons
📷 사진: (top) Cezary p (bottom) MattWade / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #외교정치 #카드뉴스 #뉴스정리 #이재명대통령 #도널드트럼프미국대통령
```

</details>

---

### 3. [AI] AI의 수학 난제 정복에 사이언스 혁신 선정

- 기사: [AI가 이끈 수학 혁명…사이언스 선정 '올해의 혁신' 10선](https://www.dongascience.com/ko/news/81478) · 동아사이언스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 6875자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft03_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261219/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI의 수학 난제 정복에 사이언스 혁신 선정 |
| 2 | 167년 묵은 수학 난제까지 AI가 풀어냈다 |
| 3 | 올림피아드 입상 거쳐 연구실 점령한 AI |
| 4 | 수학계를 흔들어놓은 AI의 압도적인 수치 |
| 5 | 기계의 증명 쏟아져 인간의 검증이 병목 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 167년 난제 푼 AI / 사이언스 올해의 혁신 선정
- 1. 167년 묵은 리만가설을 AI가 풀어내며 사이언스 올해의 혁신에 선정됐습니다.  _(자막: 167년 묵은 리만가설 / AI가 풀어냈다 · 표정: `surprised`)_
- 2. 이 과정에서 오픈AI는 난제 해결을 위해 에이전트 1만 개를 88시간 동안 가동했어요.  _(자막: 오픈AI 난제 해결에 / 에이전트 1만개 투입 · 표정: `thinking`)_
- 3. 단 48일 만에 가설을 반박했고 1700만 줄이던 증명 코드도 30만 줄로 줄였습니다.  _(자막: 48일 만에 가설 반박 / 코드 30만줄로 압축 · 표정: `surprised`)_
- 4. 그런데 하루 722편이나 쏟아지면서 오픈AI 논문 3편이 철회되기도 했습니다.  _(자막: 하루 722편 쏟아져 / 논문 3편 철회 사태 · 표정: `worried`)_
- 5. 결국 기계가 만든 엄청난 증명을 인간이 제대로 검증해낼 수 있는지가 핵심 과제입니다.  _(자막: 기계의 증명 폭주 / 인간 검증이 핵심 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI의 수학 난제 정복에 사이언스 혁신 선정
사이언스가 선정한 2026 올해의 혁신

✔️ 167년 묵은 수학 난제까지 AI가 풀어냈다
✔️ 올림피아드 입상 거쳐 연구실 점령한 AI
✔️ 수학계를 흔들어놓은 AI의 압도적인 수치
✔️ 기계의 증명 쏟아져 인간의 검증이 병목

💬 메타아재 한마디: 답 내는 속도보다 검증할 인간의 역량이 시험대다
🗞️ 출처: 동아사이언스 · 2026-12-18 / 교수신문 · 2026-12-18 / 연합뉴스 · 2026-12-18
📷 사진: John Michels (editor) / Public domain / Wikimedia Commons
📷 사진: No machine-readable author provided. Con / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Institute for Pure & Applied Mathematics / CC BY 4.0 / Wikimedia Commons

#메타아재 #국제IT #카드뉴스 #뉴스정리 #사이언스 #오픈AI
```

</details>

---

### 4. [AI] 스스로 일 마치는 AI 에이전트

- 기사: [[AI 대격변 2026] 답변 넘어 업무 완결까지…AI 에이전트 시대 개막](https://www.msn.com/ko-kr/news/other/ai-대격변-2026-답변-넘어-업무-완결까지-ai-에이전트-시대-개막/ar-AA2jNRes) · IT 조선 on MSN
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 4564자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 스스로 일 마치는 AI 에이전트 |
| 2 | 단순 답변 넘어 업무 완결로 도약 |
| 3 | 분절된 시스템 한계에 맞춘 전환 |
| 4 | 수치로 확인하는 변화의 규모 |
| 5 | 통제권 설계와 비용 대비 성과가 관건 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 답변 넘어 일 끝낸다 / 일상 업무 절반 맡는 AI 에이전트
- 1. 질문에 답만 하던 AI가 이제 업무를 스스로 끝까지 완결하는 시대로 접어들었습니다.  _(자막: 질문 답변 넘어서 / 스스로 업무 완결 · 표정: `surprised`)_
- 2. AWS는 업무 대행 서비스 퀵을 공개했고, 카카오도 식당 예약까지 마치는 기술을 선보였는데요.  _(자막: AWS 퀵 공개 / 카카오 예약 대행 · 표정: `thinking`)_
- 3. AWS 전문가는 일상 업무의 최소 절반 이상을 AI에 위임하게 될 것이라고 밝혔습니다.  _(자막: 일상 업무 최소 절반 / AI에 위임 관측 · 표정: `thinking`)_
- 4. 이 때문에 카카오는 34개 기관과 협력해 이용자 500만 명과 1인 1에이전트를 노리고 있습니다.  _(자막: 협력 기업 34곳 / 목표 500만 명 · 표정: `happy`)_
- 5. 결국 인간은 고위험 판단과 통제에 집중하고, 실제 업무 완료율이 도입의 관건이 될 전망입니다.  _(자막: 인간은 통제자 역할 / 업무 완료율이 관건 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 스스로 일 마치는 AI 에이전트
AWS와 카카오가 업무 대행 기술을 공개했다

✔️ 단순 답변 넘어 업무 완결로 도약
✔️ 분절된 시스템 한계에 맞춘 전환
✔️ 수치로 확인하는 변화의 규모
✔️ 통제권 설계와 비용 대비 성과가 관건

💬 메타아재 한마디: 브레이크가 확실해야 AI도 빠르게 달린다
🗞️ 출처: IT 조선 on MSN · 2026.12.18 / 연합뉴스 · 2026.12.02 / 데일리안 · 2026.10.14
📷 사진: Vitaly Zdanevich / CC0 / Wikimedia Commons
📷 사진: Coolcaesar / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #IT기술 #카드뉴스 #뉴스정리 #아마존웹서비스AWS #카카오
```

</details>

---

### 5. [수도권 청약] 경기 청약 2대 1 붕괴 서울 31개월 최저

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 9385자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 경기 청약 2대 1 붕괴 서울 31개월 최저 |
| 2 | 전국 분양 단지 절반 이상이 1순위 미달 |
| 3 | 잇단 금리 인상에 식어버린 매수 심리 |
| 4 | 통계로 확인된 수도권 청약 냉각 신호 |
| 5 | 대형 단지도 미달 내년 초까지 관망 우세 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 경기 2대 1 붕괴·서울 급랭 / 청약 접수 한 달 새 85.9% 폭락
- 1. 수도권 청약 시장이 얼어붙으며 전국 청약 접수가 한 달 새 85.9%나 급감했습니다.  _(자막: 전국 청약 접수 건수 / 한 달 새 85.9% 급감 · 표정: `surprised`)_
- 2. 기준금리가 세 차례 오르며 대출이자 부담이 커진 데다 서울 집값 상승세도 꺾인 탓입니다.  _(자막: 금리 3차례 인상 여파 / 중도금 대출이자 부담 · 표정: `thinking`)_
- 3. 이 때문에 경기 청약 경쟁률은 1.65대 1로 추락했고 서울도 31개월 만에 최저를 기록했어요.  _(자막: 경기 경쟁률 1.65대 1 / 서울 31개월 만에 최저 · 표정: `serious`)_
- 4. 결국 분양 단지 절반 이상이 미달됐고, 1000가구 이상 대단지도 4곳 중 3곳이 외면받았습니다.  _(자막: 분양 단지 58.6% 미달 / 대단지 4곳 중 3곳 미달 · 표정: `worried`)_
- 5. 추가 금리 인상 가능성까지 거론되면서 청약보다 관망을 택하는 흐름은 내년 초까지 이어질 전망입니다.  _(자막: 추가 금리 인상 우려 / 내년 초까지 관망세 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 경기 청약 2대 1 붕괴 서울 31개월 최저
수도권 아파트 분양시장마저 급랭세로 전환

✔️ 전국 분양 단지 절반 이상이 1순위 미달
✔️ 잇단 금리 인상에 식어버린 매수 심리
✔️ 통계로 확인된 수도권 청약 냉각 신호
✔️ 대형 단지도 미달 내년 초까지 관망 우세

💬 메타아재 한마디: 이자 부담에 묻지마 청약 열풍은 끝났다
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18 / 브릿지경제 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Tdorante10 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원청약홈
```

</details>

---

### 6. [수도권 청약] 청약 한파 속 경기·부산 3900가구 풀린다

- 기사: [[분양캘린더] 연말 청약시장, 서울 비운 사이 경기·부산서 3900가구 풀린다](https://www.smartbizn.com/news/articleView.html?idxno=162964) · smartbizn
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 5698자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 청약 한파 속 경기·부산 3900가구 풀린다 |
| 2 | 서울 비운 사이 외곽 중심 3929가구 분양 |
| 3 | 금리 부담과 집값 둔화에 수도권 수요 급랭 |
| 4 | 경기 1.65대 1, 역대 최저 청약률 |
| 5 | 미분양 6만7412가구, 옥석 가리기 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 서울 청약 0곳인데 / 경기·부산 3900가구 풀린다
- 1. 서울 분양이 멈춘 사이 경기와 부산을 중심으로 3929가구가 풀립니다.  _(자막: 서울 분양 전무 / 경기·부산 3929가구 공급 · 표정: `surprised`)_
- 2. 평택 고덕 2122가구를 포함해 경기 3곳에서만 2265가구가 나옵니다.  _(자막: 평택 고덕 2122가구 / 경기 3곳 2265가구 분양 · 표정: `thinking`)_
- 3. 그런데 금리 인상 여파로 경기 청약률은 역대 최저인 1.65대 1로 주저앉았습니다.  _(자막: 이자 부담에 수요 급랭 / 경기 청약률 1.65대 1 · 표정: `worried`)_
- 4. 결국 지난달 전국 단지 절반이 넘는 17곳이 1순위에서 미달됐습니다.  _(자막: 전국 단지 58.6% / 17곳 1순위 미달 · 표정: `serious`)_
- 5. 전국 미분양이 6만7412가구까지 늘어난 만큼 분양가와 이자를 꼼꼼히 따져봐야 합니다.  _(자막: 미분양 6만7412가구 / 가격·이자 점검 필수 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 청약 한파 속 경기·부산 3900가구 풀린다
서울 분양이 멈춘 사이 평택과 부산에 청약 물량 집중

✔️ 서울 비운 사이 외곽 중심 3929가구 분양
✔️ 금리 부담과 집값 둔화에 수도권 수요 급랭
✔️ 경기 1.65대 1, 역대 최저 청약률
✔️ 미분양 6만7412가구, 옥석 가리기

💬 메타아재 한마디: 청약 경쟁률 급락세, 주변 시세 확인이 먼저다
🗞️ 출처: 스마트비즈 · 2026.12.19 / 한국금융신문 · 2026.12.18 / 더팩트 · 2026.12.18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Hankook12 / CC0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #리얼하우스
```

</details>

---

### 7. [수도권 청약] 수도권 청약마저 얼어붙었다

- 기사: [수도권도 청약 한파…경기 역대 최저·서울 31개월 만에 최저](https://news.tf.co.kr/read/economy/2402682.htm) · 더팩트
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 9821자
- ⚠️ 확인 필요 7건: 2장 bullet '경기 청약 경쟁률 1.65대 1로 2021년 조사 이래 최저 기록'이 36자로 길다. 2 / 2장 bullet '서울마저 69.02대 1로 떨어지며 31개월 만에 최저치 경신'이 34자로 길다. 28자 / 3장 bullet '올해 기준금리 세 차례 인상으로 입주 전 대출 이자 부담 급증'이 34자로 길다. 28자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 청약마저 얼어붙었다 |
| 2 | 수도권 덮친 역대급 청약 한파 |
| 3 | 청약 통장 얼어붙게 만든 세 요인 |
| 4 | 지표로 드러난 분양 시장 침체 |
| 5 | 대단지도 미달 속 옥석 가리기 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 경기 청약 1.65대 1 / 서울도 31개월 만에 최저
- 1. 경기 청약 경쟁률이 1.65대 1로 역대 최저를 기록했습니다.  _(자막: 경기 1.65대 1 / 역대 최저치 기록 · 표정: `surprised`)_
- 2. 금리가 세 번 오르면서 대출 이자 부담이 커진 탓인데요.  _(자막: 기준금리 3회 인상 / 대출 이자 부담 · 표정: `thinking`)_
- 3. 서울마저 31개월 만에 최저치로 떨어졌고 접수도 85.9% 급감했어요.  _(자막: 서울 31개월만 최저 / 접수 85.9% 급감 · 표정: `worried`)_
- 4. 결국 전국 분양 단지 스물아홉 곳 중 열일곱 곳이 미달됐습니다.  _(자막: 분양 단지 29곳 중 / 17곳 1순위 미달 · 표정: `serious`)_
- 5. 금리 추가 인상 우려로 이런 관망세는 내년 초까지 이어질 전망입니다.  _(자막: 추가 인상 우려 / 내년 초까지 관망 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 청약마저 얼어붙었다
경기 첫 2대 1 밑돌고 서울도 31개월 만에 최저

✔️ 수도권 덮친 역대급 청약 한파
✔️ 청약 통장 얼어붙게 만든 세 요인
✔️ 지표로 드러난 분양 시장 침체
✔️ 대단지도 미달 속 옥석 가리기

💬 메타아재 한마디: 묻지마 청약 끝, 이자 버틸 핵심 입지만 팔린다
🗞️ 출처: 더팩트 · 2026.12.18 / ETODAY · 2026.12.18 / 브릿지경제 · 2026.12.18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Tdorante10 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: 문형중 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원
```

</details>

---

### 8. [부동산 분양] 전국 3929가구 청약 시작

- 기사: [[부동산캘린더] 남한산성입구역 한신더휴 아르크엘 등 전국 3천900가구 분양](https://www.msn.com/ko-kr/money/topstories/부동산캘린더-남한산성입구역-한신더휴-아르크엘-등-전국-3천900가구-분양/ar-AA2jT3oY) · 연합뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6594자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 전국 3929가구 청약 시작 |
| 2 | 전국 3929가구 분양 진행 |
| 3 | 역세권 신축 선호 심화 |
| 4 | 한신더휴 아르크엘 주요 수치 |
| 5 | 교통 호재와 분양 일정 확인 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 전국 3929가구 분양 / 남한산성입구역 한신더휴
- 1. 이번 주 전국 10개 사업장에서 3929가구의 분양이 시작됩니다.  _(자막: 전국 10개 사업장 / 3929가구 분양 시작 · 표정: `thinking`)_
- 2. 특히 22일에는 남한산성입구역 한신더휴 아르크엘 1순위 청약이 진행돼요.  _(자막: 22일 1순위 청약 / 한신더휴 아르크엘 · 표정: `smile`)_
- 3. 총 236세대 중 일반분양은 140가구로 공급됩니다.  _(자막: 총 236세대 규모 / 일반분양 140가구 · 표정: `thinking`)_
- 4. 단지는 역에서 도보 200m 거리고 잠실역까지 10분대에 갈 수 있어요.  _(자막: 역세권 도보 200m / 잠실역 10분대 이동 · 표정: `happy`)_
- 5. 여기에 23일에는 평택 힐스테이트 고덕엘리스트 청약도 예정되어 있습니다.  _(자막: 23일 평택 청약 / 고덕엘리스트 진행 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 전국 3929가구 청약 시작
남한산성입구역 한신더휴 아르크엘 분양

✔️ 전국 3929가구 분양 진행
✔️ 역세권 신축 선호 심화
✔️ 한신더휴 아르크엘 주요 수치
✔️ 교통 호재와 분양 일정 확인

💬 메타아재 한마디: 역세권 입지와 추가 교통 호재를 살피세요.
🗞️ 출처: 연합뉴스 on MSN · 2026-12-18 / 파이낸셜뉴스 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: 분당선M / CC BY 3.0 / Wikimedia Commons
📷 사진: Hikaru arai / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #한신공영
```

</details>

---

### 9. [부동산 분양] 안산에 들어서는 4세대 특화 단지

- 기사: [[분양 포커스] 미술·음악에 건강관리까지 … 일상의 품격을 높이다](https://www.joongang.co.kr/article/25488714) · 중앙일보
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 2771자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 안산에 들어서는 4세대 특화 단지 |
| 2 | 미술품 구독과 웰니스 품은 대단지 |
| 3 | 달라진 주거 트렌드와 커뮤니티 경쟁 |
| 4 | 총 1354가구와 파격적인 계약 조건 |
| 5 | 교보문고 북큐레이션과 광역교통 호재 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 안산에 1354가구 / '아르뮤제자이' 분양
- 1. GS건설이 안산 성포동에 1354가구 규모 아르뮤제자이 분양에 나섰습니다.  _(자막: GS건설 안산 분양 / 1354가구 '아르뮤제자이' · 표정: `surprised`)_
- 2. 단지 안에 가나아트 미술품 구독과 49층 웰니스 건강관리 공간을 들입니다.  _(자막: 가나아트 미술품 구독 / 49층 웰니스 공간 · 표정: `thinking`)_
- 3. 여기에 교보문고 협업 도서관과 아파트 984가구, 오피스텔 370실로 꾸며집니다.  _(자막: 아파트 984가구 / 오피스텔 370실 · 표정: `happy`)_
- 4. 특히 아파트 1차 계약금은 1000만 원 정액제이고 전매제한은 6개월입니다.  _(자막: 계약금 1000만원 / 전매제한 6개월 · 표정: `smile`)_
- 5. 그래서 커뮤니티 선호도가 34%로 꼽힌 요즘 주거 트렌드를 정조준했습니다.  _(자막: 커뮤니티 선호 34% / 달라진 주거 트렌드 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 안산에 들어서는 4세대 특화 단지
미술·음악·건강을 품은 아르뮤제자이 분양

✔️ 미술품 구독과 웰니스 품은 대단지
✔️ 달라진 주거 트렌드와 커뮤니티 경쟁
✔️ 총 1354가구와 파격적인 계약 조건
✔️ 교보문고 북큐레이션과 광역교통 호재

💬 메타아재 한마디: 단지 안에서 즐기는 문화 콘텐트의 시작
🗞️ 출처: 중앙일보 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #GS건설 #한국갤럽조사연구소
```

</details>

---

### 10. [KBO] 디아즈, 만루포로 타점 2위 도약

- 기사: [KBO에서 얼마나 잘했으면… 50홈런 158타점 괴물 타자, 美 언론도 빅리그 복귀 가능성 주목](https://www.msn.com/ko-kr/sports/basketball/kbo에서-얼마나-잘했으면-50홈런-158타점-괴물-타자-美-언론도-빅리그-복귀-가능성-주목/ar-AA2jU4KT) · OSEN on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 2890자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261219/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 디아즈, 만루포로 타점 2위 도약 |
| 2 | 키움전 만루홈런으로 15대2 대승 견인 |
| 3 | 전년도 부담 털어내고 후반기 반등 성공 |
| 4 | 시즌 홈런 21개와 타점 단독 2위 기록 |
| 5 | 미국 언론까지 주목하는 빅리그 복귀 시선 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 삼성 디아즈 만루포 / 타점 2위·미국도 주목
- 1. 삼성 라이온즈의 르윈 디아즈 선수가 키움전에서 시즌 21호 만루홈런을 터뜨렸습니다.  _(자막: 디아즈 만루홈런 폭발 / 키움전 15대2 대승 견인 · 표정: `surprised`)_
- 2. 이 홈런은 비거리 130m를 기록하며 팀의 15대2 대승과 4연승을 이끌었어요.  _(자막: 비거리 130m 대형 홈런 / 팀의 4연승 이끌어 · 표정: `happy`)_
- 3. 지난 시즌 50홈런과 158타점을 기록했던 디아즈는 올해 초 부진으로 7번 타순까지 내려갔습니다.  _(자막: 지난 시즌 50홈런 / 올해 초 7번 타순까지 · 표정: `thinking`)_
- 4. 하지만 생각을 줄이고 존에 집중하면서 후반기 반등에 성공해 타점 단독 2위에 올랐습니다.  _(자막: 후반기 극적인 반등 / 타점 단독 2위 도약 · 표정: `smile`)_
- 5. 이런 맹활약 속에 미국 언론에서도 빅리그 복귀 가능성을 주목하고 있습니다.  _(자막: 미국 언론까지 주목 / 빅리그 복귀 가능성 · 표정: `surprised`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 디아즈, 만루포로 타점 2위 도약
50홈런 타자의 부활과 빅리그 복귀 가능성

✔️ 키움전 만루홈런으로 15대2 대승 견인
✔️ 전년도 부담 털어내고 후반기 반등 성공
✔️ 시즌 홈런 21개와 타점 단독 2위 기록
✔️ 미국 언론까지 주목하는 빅리그 복귀 시선

💬 메타아재 한마디: 위기를 극복한 괴물 타자의 진가
🗞️ 출처: OSEN · 2026-12-18 / 머니투데이 · 2026-08-28 / 마이데일리 · 2026-08-04
📷 사진: Bryan Green / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Trainholic / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #르윈디아즈 #삼성라이온즈
```

</details>

---
