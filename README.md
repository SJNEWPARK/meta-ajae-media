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

## 오늘의 카드뉴스 (2026-12-27 11:51 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 한은 지방 이전 추진에 오세훈 시장 반발

- 기사: [오세훈, 한은 지방 이전에 "경제수도 서울이라면서 중앙은행은 빼나"](https://www.news1.kr/local/moi/6393704) · 뉴스1
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6959자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft01_05.png" width="150">
</p>

▶ [릴스 23초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 한은 지방 이전 추진에 오세훈 시장 반발 |
| 2 | 한은 지방 이전 추진에 명단 제외 촉구 |
| 3 | 경제수도 약속 석 달 만에 이전 논란 |
| 4 | 정부의 이전 강행과 총재들의 반대 |
| 5 | 경제수도 공약 신뢰 타격과 향후 일정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 한은 지방 이전 추진에 / 오세훈 시장 강력 반발
- 1. 오세훈 서울시장이 정부의 한국은행 지방 이전 추진에 반대하고 나섰습니다.  _(자막: 한국은행 지방 이전 반대 / 오세훈 서울시장 반발 · 표정: `serious`)_
- 2. 정부가 사전 협의 없이 공공기관 이전 계획을 강행하고 있다는 비판인데요.  _(자막: 사전 협의 없는 / 공공기관 이전 강행 · 표정: `angry`)_
- 3. 이재명 대통령이 경제수도 서울을 약속한 지 석 달 만에 논란이 불거졌습니다.  _(자막: 경제수도 약속 / 석 달 만에 논란 · 표정: `thinking`)_
- 4. 특히 새 본점 건설에 1조 원과 최소 8년이 걸린다는 지적이 이어졌습니다.  _(자막: 새 본점 1조 원 / 최소 8년 소요 · 표정: `worried`)_
- 5. 결국 오는 23일 정부의 공공기관 이전 최종 명단 발표에 관심이 쏠립니다.  _(자막: 23일 공공기관 이전 / 최종 명단 발표 주목 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 한은 지방 이전 추진에 오세훈 시장 반발
23일 공공기관 이전 발표 명단에서 제외 촉구

✔️ 한은 지방 이전 추진에 명단 제외 촉구
✔️ 경제수도 약속 석 달 만에 이전 논란
✔️ 정부의 이전 강행과 총재들의 반대
✔️ 경제수도 공약 신뢰 타격과 향후 일정

💬 메타아재 한마디: 중앙은행 이전을 두고 갈등이 커지고 있다.
🗞️ 출처: 뉴스1 · 2026-12-20 / 뉴스핌 · 2026-12-21 / 이데일리 · 2026-12-21
📷 사진: Jjsehoon / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Republic of Korea/플리커 / 대한민국 청와대 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #시사정책 #카드뉴스 #뉴스정리 #오세훈서울시장 #이재명대통령
```

</details>

---

### 2. [경제] 미중 무역휴전 연장에 뉴욕증시 산타랠리

- 기사: [[경제읽기] 미중 무역휴전 연장…뉴욕증시, 연말 산타랠리 재개](https://www.msn.com/ko-kr/money/경제/경제읽기-미중-무역휴전-연장-뉴욕증시-연말-산타랠리-재개/vi-AA2keFoY) · 연합뉴스TV on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 12204자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft02_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미중 무역휴전 연장에 뉴욕증시 산타랠리 |
| 2 | 미중 무역휴전 6개월 연장으로 뉴욕증시 상승 |
| 3 | 관세 인하와 희토류 유예로 무역 갈등 진정 |
| 4 | 물가 오름세와 지수 상승으로 보는 시장 지표 |
| 5 | 금리와 반도체 규제 변동성 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미중 무역휴전 6개월 연장 / 다우 5만 돌파·산타랠리 시작
- 1. 미중이 무역휴전을 6개월 연장하며 뉴욕증시에 산타랠리가 시작됐습니다.  _(자막: 미중 무역휴전 6개월 연장 / 뉴욕증시 산타랠리 시작 · 표정: `happy`)_
- 2. 중국의 희토류 통제 유예와 미국의 관세 인하 합의가 시장을 움직였습니다.  _(자막: 희토류 통제 유예하고 / 중국산 관세 낮추기로 · 표정: `thinking`)_
- 3. 그래서 다우지수는 사상 처음 5만 선을 돌파하며 5만539.15로 올랐어요.  _(자막: 다우 5만539.15 마감 / 사상 첫 5만 선 돌파 · 표정: `surprised`)_
- 4. S&P500도 0.71% 오르며 주요 지수가 일제히 상승 마감했습니다.  _(자막: S&P500 0.71% 상승 / 주요 지수 일제히 상승 · 표정: `smile`)_
- 5. 그런데 11월 근원 물가가 3.4% 오르고 금리 인상 확률도 85%에 달합니다.  _(자막: 근원 물가 3.4% 상승 / 금리 인상 확률 85% · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미중 무역휴전 연장에 뉴욕증시 산타랠리
주요 지수 일제히 상승하며 2주 연속 주간 상승 확정

✔️ 미중 무역휴전 6개월 연장으로 뉴욕증시 상승
✔️ 관세 인하와 희토류 유예로 무역 갈등 진정
✔️ 물가 오름세와 지수 상승으로 보는 시장 지표
✔️ 금리와 반도체 규제 변동성

💬 메타아재 한마디: 금리 인상 우려와 반도체 규제를 차분히 지켜보자
🗞️ 출처: 뉴스핌 · 2026-12-25
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Ajay Suresh / CC BY 4.0 / Wikimedia Commons
📷 사진: Jeffrey Zeldman from Manhattan, USA / CC BY 2.0 / Wikimedia Commons

#메타아재 #증권경제 #카드뉴스 #뉴스정리 #미국정부 #중국정부
```

</details>

---

### 3. [AI] 최시원 탄핵 반대 집회 사진 공유

- 기사: [최시원, ‘탄핵 반대 대학생 행진’ AI 조작 사진 공유?](https://www.msn.com/ko-kr/news/other/최시원-탄핵-반대-대학생-행진-ai-조작-사진-공유/ar-AA2kmMtZ) · 미디어오늘 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1075자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft03_05.png" width="150">
</p>

▶ [릴스 20초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261227/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 최시원 탄핵 반대 집회 사진 공유 |
| 2 | 집회 사진 올렸다가 AI 워터마크 포착 |
| 3 | 실제 보도사진과 비교해보니 |
| 4 | 조작 의혹 해명과 최시원의 반응 |
| 5 | 게시물 교체로 일단락된 해프닝 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 최시원 탄핵반대 집회 / AI 워터마크 논란
- 1. 가수 겸 배우 최시원이 대법원장 탄핵 반대 행진 사진을 공유했습니다.  _(자막: 탄핵 반대 행진 사진 공유 / 최시원 SNS 게시물 논란 · 표정: `surprised`)_
- 2. 그런데 사진 하단에서 구글 제미나이 AI 워터마크가 발견됐습니다.  _(자막: 사진 하단에서 포착된 / 구글 제미나이 워터마크 · 표정: `thinking`)_
- 3. 이 때문에 인파를 합성한 게 아니냐는 조작 의혹이 불거졌습니다.  _(자막: 인파를 합성한 것일까? / 일각에서 조작 의혹 제기 · 표정: `serious`)_
- 4. 알고 보니 밝기와 선명도만 보정한 실제 사진으로 밝혀졌습니다.  _(자막: 밝기만 보정한 실제 사진 / 인파 조작은 없었습니다 · 표정: `smile`)_
- 5. 결국 최시원은 게시물을 내려 실제 보도사진으로 교체했습니다.  _(자막: 보도사진으로 교체하며 / 일단락된 해프닝 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 최시원 탄핵 반대 집회 사진 공유
AI 워터마크 논란에 보도사진으로 교체

✔️ 집회 사진 올렸다가 AI 워터마크 포착
✔️ 실제 보도사진과 비교해보니
✔️ 조작 의혹 해명과 최시원의 반응
✔️ 게시물 교체로 일단락된 해프닝

💬 메타아재 한마디: AI 보정 기능이 불러온 작은 해프닝
🗞️ 출처: 미디어오늘 · 2026-12-26 / 파이낸셜뉴스 · 2026-12-27
📷 사진: Google / Public domain / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #최시원 #조희대
```

</details>

---

### 4. [AI] AI의 자체 진화 RSI, 인간 통제 위기

- 기사: [[테크톡노트] 도대체 'RSI'가 뭐길래…스스로 진화하는 AI에 우려 증폭](https://www.yna.co.kr/view/AKR20261224158100017) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1689자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 5장에 금지 표현 '중요한'이 있다. 이 뉴스의 구체적인 사실로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI의 자체 진화 RSI, 인간 통제 위기 |
| 2 | 스스로 성능 높이는 재귀적 자기개선 등장 |
| 3 | 이미 시작된 AI의 연구개발 자동화 실험 |
| 4 | 앤트로픽과 오픈AI의 안전성 확보 대책 |
| 5 | 발전 속도보다 중요한 인간의 통제권 유지 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 스스로 진화하는 AI 'RSI' / 인간 통제 위기 우려 증폭
- 1. 스스로 성능을 높이는 재귀적 자기개선인 RSI가 새로운 화두로 떠올랐습니다.  _(자막: 스스로 성능 높이는 RSI / 새로운 화두로 등장 · 표정: `thinking`)_
- 2. 개선된 AI가 후속 모델 개발을 주도하면서 초지능 등장 시기를 앞당길 수 있습니다.  _(자막: 후속 모델 개발 주도 / 초지능 등장 앞당겨 · 표정: `surprised`)_
- 3. 구글 딥마인드는 이미 제미나이 기반 알파 이볼브를 공개해 반도체 설계 등에 활용하고 있어요.  _(자막: 알파 이볼브 공개 / 반도체 설계 등 활용 · 표정: `serious`)_
- 4. 그런데 앤트로픽이 21일 14일간의 연구 활용 제한 대책을 공개하고 오픈AI도 완전한 RSI 추구 방침을 철회했습니다.  _(자막: 앤트로픽 14일 대기 / 오픈AI RSI 철회 · 표정: `worried`)_
- 5. 결국 발전 과정에서 AI 판단을 통제하기 어려워질 수 있어 인간의 통제권 유지가 관건입니다.  _(자막: 통제 어려워질 수도 / 인간의 통제권 유지 관건 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI의 자체 진화 RSI, 인간 통제 위기
스스로 진화하는 AI에 글로벌 업계 우려 증폭

✔️ 스스로 성능 높이는 재귀적 자기개선 등장
✔️ 이미 시작된 AI의 연구개발 자동화 실험
✔️ 앤트로픽과 오픈AI의 안전성 확보 대책
✔️ 발전 속도보다 중요한 인간의 통제권 유지

💬 메타아재 한마디: 얼마나 뛰어나냐보다 통제할 수 있느냐가 핵심!
🗞️ 출처: 연합뉴스 · 2026-12-26
📷 사진: The wub / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #테크 #카드뉴스 #뉴스정리 #앤트로픽 #오픈AI
```

</details>

---

### 5. [수도권 청약] 공급은 늘었는데 청약은 줄었다

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 10331자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급은 늘었는데 청약은 줄었다 |
| 2 | 물량 늘었지만 청약 접수는 33% 급감 |
| 3 | 강남권 공급 급감과 대출 규제 영향 |
| 4 | 지역별 엇갈린 성적과 자금 중심 시장 |
| 5 | 내년 분양시장 가를 핵심 변수들 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공급 늘었는데 / 청약 접수는 33% 급감
- 1. 올해 수도권 일반공급은 늘었지만 1순위 청약 접수는 크게 줄었습니다.  _(자막: 일반공급 늘었지만 / 청약 접수 33% 급감 · 표정: `thinking`)_
- 2. 특히 강남 3구 일반분양 물량이 크게 줄어들었는데요.  _(자막: 강남 3구 분양 물량 / 크게 줄어들었어요 · 표정: `serious`)_
- 3. 여기에 분양가 상승과 대출 규제가 겹쳐 자금 부담이 커졌습니다.  _(자막: 분양가 상승과 대출 규제 / 자금 부담 커져 · 표정: `worried`)_
- 4. 결국 입지와 분양가에 따라 지역별 성적이 엇갈리고 있습니다.  _(자막: 입지와 분양가 따라 / 지역별 성적 엇갈려 · 표정: `thinking`)_
- 5. 이제는 상환 능력을 따지는 자금 중심 시장으로 변하고 있어요.  _(자막: 상환 능력 따지는 / 자금 중심 시장으로 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급은 늘었는데 청약은 줄었다
2026년 수도권 아파트 분양시장 대변화

✔️ 물량 늘었지만 청약 접수는 33% 급감
✔️ 강남권 공급 급감과 대출 규제 영향
✔️ 지역별 엇갈린 성적과 자금 중심 시장
✔️ 내년 분양시장 가를 핵심 변수들

💬 메타아재 한마디: 청약도 이제 철저한 자금 계산이 필수인 시대!
🗞️ 출처: 조세금융신문 · 2026-12-11 / ETODAY · 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: 안우석 / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #한국부동산원청약홈
```

</details>

---

### 6. [수도권 청약] 서울은 31개월 만에 최저

- 기사: [“서울은 청약 흥행, 경기는 미달되거나 쏠림”…11월 분양시장 ‘온도차’](https://www.msn.com/ko-kr/news/other/서울은-청약-흥행-경기는-미달되거나-쏠림-11월-분양시장-온도차/ar-AA2iEOOP) · 매일경제 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3854자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 서울은 31개월 만에 최저 |
| 2 | 전국 아파트 10곳 중 6곳 1순위 미달 |
| 3 | 금리 인상과 집값 둔화로 관망세 확산 |
| 4 | 경기 청약 경쟁률 역대 최저 |
| 5 | 내년 초까지 이어질 청약시장 관망세 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권마저 얼어붙은 / 11월 아파트 청약시장
- 1. 지난달 전국 아파트 10곳 중 6곳이 1순위 미달을 기록했습니다.  _(자막: 전국 아파트 10곳 중 6곳 / 1순위 미달 기록 · 표정: `serious`)_
- 2. 전국 청약 경쟁률이 5.21대 1로 떨어진 가운데, 서울은 31개월 만에 최저치를 기록했어요.  _(자막: 전국 경쟁률 5.21대 1 / 서울은 31개월 만에 최저 · 표정: `thinking`)_
- 3. 특히 경기의 청약 경쟁률은 1.65대 1로 조사 이래 가장 낮았습니다.  _(자막: 경기 청약 경쟁률 1.65대 1 / 조사 이래 가장 낮아 · 표정: `serious`)_
- 4. 결국 올해 기준금리가 세 차례 오르고 집값 상승세가 둔화되면서 관망세가 확산된 건데요.  _(자막: 기준금리 세 차례 인상 / 집값 둔화로 관망세 확산 · 표정: `worried`)_
- 5. 이런 미분양 증가 흐름은 내년 초까지 이어질 것으로 전망됩니다.  _(자막: 미분양 증가 흐름 / 내년 초까지 지속 전망 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 서울은 31개월 만에 최저
수도권마저 얼어붙은 11월 분양시장

✔️ 전국 아파트 10곳 중 6곳 1순위 미달
✔️ 금리 인상과 집값 둔화로 관망세 확산
✔️ 경기 청약 경쟁률 역대 최저
✔️ 내년 초까지 이어질 청약시장 관망세

💬 메타아재 한마디: 금리 부담에 수도권도 얼어붙었다오
🗞️ 출처: 파이낸셜뉴스 · 2026-12-18 / 더팩트 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #리얼하우스 #국토교통부
```

</details>

---

### 7. [수도권 청약] 경기 청약 2대 1 붕괴

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9367자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 경기 청약 2대 1 붕괴 |
| 2 | 전국 청약 단지 절반 이상이 미달 |
| 3 | 금리 인상 여파에 17개월째 한 자릿수 |
| 4 | 대출 부담 커진 실수요와 분양시장 |
| 5 | 내년 초까지 이어질 청약 관망세 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 경기 청약 2대 1 붕괴 / 서울은 31개월 만에 최저
- 1. 11월 전국 아파트 1순위 평균 경쟁률이 5.21대 1을 기록했습니다.  _(자막: 11월 전국 청약 경쟁률 / 5.21대 1 기록 · 표정: `serious`)_
- 2. 그런데 수도권인 경기 지역은 경쟁률이 1.65대 1로 떨어져 사상 처음 2대 1 아래로 무너졌습니다.  _(자막: 경기 지역 경쟁률 1.65대 1 / 사상 첫 2대 1 붕괴 · 표정: `surprised`)_
- 3. 서울 역시 평균 69.02대 1로 둔화하며 31개월 만에 최저치를 기록했습니다.  _(자막: 서울 평균 69.02대 1 / 31개월 만에 최저 · 표정: `thinking`)_
- 4. 이 때문에 전국 모집공고 단지의 58.6퍼센트가 모집 가구 수를 채우지 못하고 미달됐습니다.  _(자막: 전국 모집 단지 중 / 58.6%가 미달 · 표정: `worried`)_
- 5. 결국 올해 기준금리가 세 차례 오른 여파로 실수요자들이 청약 시장에서 관망세를 택하고 있습니다.  _(자막: 올해 기준금리 3회 인상 / 이어지는 청약 관망세 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 경기 청약 2대 1 붕괴
서울마저 31개월 만에 최저치 기록한 이유는

✔️ 전국 청약 단지 절반 이상이 미달
✔️ 금리 인상 여파에 17개월째 한 자릿수
✔️ 대출 부담 커진 실수요와 분양시장
✔️ 내년 초까지 이어질 청약 관망세

💬 메타아재 한마디: 금리 인상과 대출 부담에 청약시장 얼어붙어
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원청약홈
```

</details>

---

### 8. [부동산 분양] 10대 건설사 분양 목표 65% 그쳐

- 기사: [10대 건설사 분양 목표 65% 그쳐…내년 공급도 ‘안갯속’](https://www.dt.co.kr/article/12102482) · 디지털타임스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1738자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 10대 건설사 분양 목표 65% 그쳐 |
| 2 | 올해 계획 대비 공급률 3년째 하락 |
| 3 | 공사비 상승과 각종 규제로 미뤄져 |
| 4 | 대형사 내년 물량 확대와 주요 계획 |
| 5 | 분양가 상승 압박과 시장 활기 한계 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 10대 건설사 분양 목표 / 65% 그쳐…내년 공급도 안갯속
- 1. 10대 건설사의 올해 분양 물량이 당초 계획한 13만 가구의 65.5% 수준에 그쳤습니다.  _(자막: 10대 건설사 올해 분양 / 계획의 65.5% 그쳐 · 표정: `serious`)_
- 2. 공급률은 3년째 하락하고 있는데, 2020년 대비 올해 9월 건설공사비 지수가 39.5%나 급등했습니다.  _(자막: 3년째 하락하는 공급률 / 건설공사비 39.5% 급등 · 표정: `thinking`)_
- 3. 여기에 이주비 대출 제한과 조합원 지위양도 제한 규정까지 겹치면서 민간 분양이 크게 위축됐습니다.  _(자막: 대출 제한과 각종 규제 / 민간 분양 시장 위축 · 표정: `worried`)_
- 4. 결국 같은 공사를 해도 더 비싼 값에 팔아야 하는 구조라 분양가 올라갈 가능성이 큽니다.  _(자막: 더 비싼 값에 팔아야 / 분양가 상승 가능성 · 표정: `serious`)_
- 5. 이 때문에 전문가들은 내년에도 분양시장이 활기를 띠거나 공급이 대폭 늘어나긴 어렵다고 봅니다.  _(자막: 내년에도 공급 대폭 / 증가 기대는 힘든 시점 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 10대 건설사 분양 목표 65% 그쳐
공사비 상승과 규제에 내년 공급도 안갯속

✔️ 올해 계획 대비 공급률 3년째 하락
✔️ 공사비 상승과 각종 규제로 미뤄져
✔️ 대형사 내년 물량 확대와 주요 계획
✔️ 분양가 상승 압박과 시장 활기 한계

💬 메타아재 한마디: 공사비와 규제가 풀리지 않으면 공급 가뭄은 계속된다
🗞️ 출처: 디지털타임스 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산 #카드뉴스 #뉴스정리 #디지털타임스 #부동산R114
```

</details>

---

### 9. [부동산 분양] 내년 민간아파트 18만6천호 분양

- 기사: [내년 전국 민간아파트 분양 18만6천호…올해보다 3.5% 감소](https://www.yna.co.kr/view/AKR20261226048400003) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6686자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 민간아파트 18만6천호 분양 |
| 2 | 100대 건설사 내년 분양 18만6천가구 |
| 3 | 과거 평균에 못 미치는 공급 수준 |
| 4 | 금리 인상과 정비사업 쏠림 현상 |
| 5 | 분양 계획이 실제 공급으로 이어질까 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 민간분양 18만 가구 / 올해보다 3.5% 줄어 공급 가뭄
- 1. 내년 100대 건설사의 전국 민간 아파트 분양이 18만 6천여 가구에 그칩니다.  _(자막: 내년 민간 아파트 분양 / 18만 6,461가구 그쳐 · 표정: `surprised`)_
- 2. 올해 실적보다 3.5% 줄었고 과거 5년 연평균 실적의 70%에도 못 미쳐요.  _(자막: 올해보다 3.5% 감소 / 과거 평균 70% 미만 · 표정: `thinking`)_
- 3. 그런데 전체 물량의 53.5%가 수도권이고, 재개발·재건축 비중이 절반을 넘습니다.  _(자막: 수도권 비중 53.5% / 정비사업만 55.8% · 표정: `serious`)_
- 4. 특히 서울은 전체 분양 물량 가운데 무려 87.8%가 정비사업에 집중됐습니다.  _(자막: 서울 분양 물량 중 / 87.8%가 재개발·재건축 · 표정: `worried`)_
- 5. 결국 기준금리가 연 3.25%까지 오른 데다 대출 규제로 실제 공급은 바뀔 수 있습니다.  _(자막: 기준금리 연 3.25% / 실제 분양 변동 가능성 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 민간아파트 18만6천호 분양
올해보다 3.5% 줄고 수도권·정비사업에 집중

✔️ 100대 건설사 내년 분양 18만6천가구
✔️ 과거 평균에 못 미치는 공급 수준
✔️ 금리 인상과 정비사업 쏠림 현상
✔️ 분양 계획이 실제 공급으로 이어질까

💬 메타아재 한마디: 금리와 대출 규제 속 실제 공급을 지켜보자
🗞️ 출처: 연합뉴스 · 2026-12-27 / 조선비즈 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Unknown author Unknown author or not pro / Public domain / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #연합뉴스 #부동산114
```

</details>

---

### 10. [KBO] KIA 퇴출 위즈덤, 한신행

- 기사: [35홈런 치고도 KIA서 퇴출, 그런데 일본행… 美도 우려 "공격 생산성 떨어졌었어, KBO리그서 삼진율 29.2%"](https://www.msn.com/ko-kr/sports/baseball/35홈런-치고도-kia서-퇴출-그런데-일본행-美도-우려-공격-생산성-떨어졌었어-kbo리그서-삼진율-29-2/ar-AA2koe9d) · SPOTV NEWS on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 2389자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261227/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | KIA 퇴출 위즈덤, 한신행 |
| 2 | 한신 타이거즈와 1년 계약 |
| 3 | KIA 35홈런 뒤 미국 복귀 |
| 4 | 삼진율과 계약 규모 수치 |
| 5 | 아시아 양대 리그 기록 도전 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: KIA서 35홈런 치고 퇴출 / 위즈덤, 일본 한신행
- 1. KIA에서 35홈런을 치고도 퇴출당했던 패트릭 위즈덤이 일본 무대로 향했습니다.  _(자막: KIA서 35홈런 치고 퇴출 / 패트릭 위즈덤 일본행 · 표정: `surprised`)_
- 2. 한신 타이거즈는 위즈덤과 1년 계약을 체결하고 등번호 26번을 달 예정이라고 발표했습니다.  _(자막: 한신 타이거즈 1년 계약 / 등번호 26번 확정 · 표정: `thinking`)_
- 3. 하지만 미국 매체에서는 KBO리그 시절 삼진율이 29.2%에 달했다며 공격 생산성을 우려했습니다.  _(자막: KBO리그 삼진율 29.2% / 미국 매체 공격력 우려 · 표정: `worried`)_
- 4. 결국 아시아 양대 리그에서 30홈런을 달성하는 기록을 세울지 관심이 모이고 있습니다.  _(자막: 양국 30홈런 기록 / 새로운 도전 시작 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 KIA 퇴출 위즈덤, 한신행
35홈런 치고도 떠났던 타자의 일본 무대 입성

✔️ 한신 타이거즈와 1년 계약
✔️ KIA 35홈런 뒤 미국 복귀
✔️ 삼진율과 계약 규모 수치
✔️ 아시아 양대 리그 기록 도전

💬 메타아재 한마디: 타이거즈 인연 안에서 새 역사 쓸까
🗞️ 출처: SPOTV NEWS on MSN · 2026-12-26 / 머니투데이 · 2026-12-26
📷 사진: 百楽兎 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: MyName ( Cacophony ) / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: 작자 미상 / Public domain / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #패트릭위즈덤 #한신타이거즈
```

</details>

---
