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

## 오늘의 카드뉴스 (2026-12-16 02:03 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 한일 경제공동체, SK하이닉스 일본 공장으로 첫발

- 기사: [최태원의 '한·일 경제공동체' 속도 낸다](https://www.msn.com/ko-kr/news/other/최태원의-한-일-경제공동체-속도-낸다/ar-AA2jA9Nq) · 한국경제 on MSN
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 3765자
- ⚠️ 확인 필요 6건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 27자로 길다. 22자 이내로 줄인다. / 2장 ajae_line이 17자로 길다. 14자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft01_05.png" width="150">
</p>

▶ [릴스 30초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 한일 경제공동체, SK하이닉스 일본 공장으로 첫발 |
| 2 | SK하이닉스, 일본 미야기현 공장 추진 |
| 3 | 한일 협력 필요성 커진 배경 |
| 4 | 한일 경제계 기대와 현실적 과제 |
| 5 | 세계 4위 경제권 탄생 예고 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: SK하이닉스 일본 공장 추진 / 6조 달러 한일 경제권 시동
- 1. 최태원 회장이 제안한 한일 경제공동체 구상이 SK하이닉스의 일본 공장 건설로 첫발을 뗐습니다.  _(자막: 한일 경제공동체 / SK하이닉스 일본 진출 · 표정: `surprised`)_
- 2. 지정학적 리스크를 줄이고 일본의 인프라를 활용하기 위해 미야기현에 후공정 공장을 추진하는 건데요.  _(자막: 미야기현 후공정 공장 / 리스크 분산 목적 · 표정: `thinking`)_
- 3. 이 구상이 실현되면 GDP 6조 달러 규모의 세계 4위 경제권이 탄생할 것으로 전망됩니다.  _(자막: GDP 6조 달러 / 세계 4위 경제권 · 표정: `happy`)_
- 4. 실제로 한국과 일본 양국 기업인들 사이에서도 찬성 여론이 각각 70%, 60%에 달하고 있습니다.  _(자막: 한국 70% 찬성 / 일본 60% 찬성 · 표정: `smile`)_
- 5. 다만 역사 문제 등 정치적 장벽을 어떻게 넘을지가 앞으로의 중요한 과제가 될 것으로 보입니다.  _(자막: 정치적 장벽 / 신중한 접근 필요 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 한일 경제공동체, SK하이닉스 일본 공장으로 첫발
반도체부터 에너지까지, 6조 달러 규모 경제권 구상 현실화

✔️ SK하이닉스, 일본 미야기현 공장 추진
✔️ 한일 협력 필요성 커진 배경
✔️ 한일 경제계 기대와 현실적 과제
✔️ 세계 4위 경제권 탄생 예고

💬 메타아재 한마디: 민간 주도 협력이 새로운 돌파구가 될지 주목됩니다.
🗞️ 출처: 한국경제 · 2026-12-15 / 파이낸셜뉴스 · 2026-10-16 / 이데일리 · 2026-11-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #경제 #카드뉴스 #뉴스정리 #최태원SK그룹회장 #SK하이닉스
```

</details>

---

### 2. [경제] G20 첫날부터 정면 충돌한 미중, 무역 휴전 담판

- 기사: [[경제읽기] G20 첫날부터 충돌…미중 '무역휴전' 담판 주목](https://www.msn.com/ko-kr/news/other/경제읽기-g20-첫날부터-충돌-미중-무역휴전-담판-주목/vi-AA2jzw0T) · 연합뉴스TV on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 4360자
- ⚠️ 확인 필요 4건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 31자로 길다. 22자 이내로 줄인다. / 3장에 금지 표현 '긴장 고조'이 있다. 이 뉴스의 구체적인 사실로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft02_05.png" width="150">
</p>

▶ [릴스 23초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | G20 첫날부터 정면 충돌한 미중, 무역 휴전 담판 주목 |
| 2 | 마이애미 G20 회의서 관세 두고 격돌 |
| 3 | 한 달 남은 무역 휴전과 공급망 갈등 |
| 4 | 미국 투자 압박과 다자 무역 수호 |
| 5 | 관세율 40% 복귀 기로와 정상 만찬 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: G20 첫날부터 정면충돌한 미중 / 무역 휴전 담판 결과 주목
- 1. 플로리다 G20 정상회의에서 트럼프와 시진핑이 관세 정책을 두고 정면으로 충돌했습니다.  _(자막: G20 정상회의 / 미중 관세 충돌 · 표정: `serious`)_
- 2. 트럼프는 관세 정책을 자찬했지만, 시진핑은 보호주의를 강하게 비판하며 맞섰습니다.  _(자막: 트럼프 관세 자찬 / 시진핑 보호주의 비판 · 표정: `angry`)_
- 3. 내년 1월 10일 무역 휴전 만료를 앞두고 결렬 시 관세율이 40%까지 치솟을 수 있습니다.  _(자막: 무역 휴전 만료 / 관세 40% 인상 · 표정: `worried`)_
- 4. 결국 오늘 열리는 단독 만찬 회담에서 휴전 연장 여부가 최종 결정될 예정입니다.  _(자막: 15일 단독 만찬 / 휴전 연장 담판 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 G20 첫날부터 정면 충돌한 미중, 무역 휴전 담판 주목
트럼프 관세 자찬에 시진핑 보호주의 비판으로 맞받아

✔️ 마이애미 G20 회의서 관세 두고 격돌
✔️ 한 달 남은 무역 휴전과 공급망 갈등
✔️ 미국 투자 압박과 다자 무역 수호
✔️ 관세율 40% 복귀 기로와 정상 만찬

💬 메타아재 한마디: 15일 만찬 회담 결과에 전 세계 눈이 쏠려 있어
🗞️ 출처: 연합뉴스TV · 2026-12-15 / 한국일보 · 2026-12-15 / 직썰 · 2026-12-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Daniel Torok / Public domain / Wikimedia Commons
📷 사진: Cfmyers / CC0 / Wikimedia Commons
📷 사진: Coolcaesar / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #국제경제 #카드뉴스 #뉴스정리 #도널드트럼프 #시진핑
```

</details>

---

### 3. [AI] 공부 0시간 만에 대학 학위 취득?

- 기사: [“공부 0시간”…AI 에이전트로 대학 학위증 딴 개발자의 고백](https://www.hani.co.kr/arti/international/america/1292053.html) · 한겨레
- 작성 모델: `gemini-3.1-flash-lite` · 기사 2건 / 본문 2942자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 5장 bullet '대교협, 2027년 연수 141개 과정 중 AI 활용 대폭 확대'이 35자로 길다. 28

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft03_05.png" width="150">
</p>

▶ [릴스 28초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261216/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공부 0시간 만에 대학 학위 취득? |
| 2 | AI가 대신한 대학 생활 |
| 3 | 의심 피하려 쓴 AI 전략 |
| 4 | 학문 윤리 위반과 교육의 위기 |
| 5 | 대학 현장으로 파고든 AI |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 공부 0시간 만에 대학 졸업? / AI 에이전트로 학위 딴 개발자
- 1. 개발자 라일리 월츠가 AI 에이전트만으로 대학 학위를 취득했다고 고백했습니다.  _(자막: AI로 대학 졸업? / 개발자의 충격 고백 · 표정: `surprised`)_
- 2. 그는 22개 과목의 과제와 시험은 물론, 22차례의 화상 구술평가까지 AI로 완벽히 통과했죠.  _(자막: 22개 과목 통과 / 구술평가도 AI가 · 표정: `thinking`)_
- 3. 의심을 피하려고 일부러 오타를 섞고 불규칙한 휴식 패턴까지 구현하는 치밀함을 보였습니다.  _(자막: 오타 섞어 의심 회피 / 치밀한 AI 전략 · 표정: `serious`)_
- 4. 결국 그는 진짜 학위증을 얻었지만, 노력 없는 교육은 진짜가 아니라고 털어놨습니다.  _(자막: 진짜 학위증 / 가짜 교육의 현실 · 표정: `sad`)_
- 5. 이 때문에 대학 현장에서도 AI 활용 교육을 대폭 확대하는 등 변화가 가속화되고 있습니다.  _(자막: 대학 현장도 변화 / AI 활용 확대 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공부 0시간 만에 대학 학위 취득?
AI 에이전트로 대리 졸업한 개발자의 고백

✔️ AI가 대신한 대학 생활
✔️ 의심 피하려 쓴 AI 전략
✔️ 학문 윤리 위반과 교육의 위기
✔️ 대학 현장으로 파고든 AI

💬 메타아재 한마디: AI 시대, 교육의 진정성을 고민할 때입니다.
🗞️ 출처: 한겨레 · 2026-12-15 / 대학저널 · 2026-12-08
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: JPxG / Public domain / Wikimedia Commons

#메타아재 #사회교육 #카드뉴스 #뉴스정리 #라일리월츠 #뉴레인대학
```

</details>

---

### 4. [AI] 정부 '모두의 AI' 출시와 빅테크 경쟁

- 기사: [‘모두아이’ 뜬 날, 구글도 한국 진출… 개인 AI 비서 경쟁 후끈](https://www.seoul.co.kr/news/economy/IT/2026/12/16/20261216031002) · 서울신문
- 작성 모델: `gemini-3.1-flash-lite` · 기사 2건 / 본문 3378자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 정부 '모두의 AI' 출시와 빅테크 경쟁 |
| 2 | 불안하게 출발한 '모두의 AI' |
| 3 | 치열해지는 개인 AI 비서 시장 |
| 4 | 개인 AI 비서 시장 현황 |
| 5 | 시장 안착을 위한 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 정부 '모두의 AI' 출시 / 구글과 AI 비서 전쟁 시작
- 1. 정부와 국내 기업이 합작한 '모두의 AI'가 15일 정식 출시됐습니다.  _(자막: 정부 '모두의 AI' / 15일 정식 출시 · 표정: `thinking`)_
- 2. 그런데 출시 직후 접속 지연과 답변 오류가 발생하며 불안한 출발을 보였어요.  _(자막: 출시 직후 접속 지연 / 답변 생성 오류 발생 · 표정: `worried`)_
- 3. 이때 구글은 한국을 제미나이 에이전트 첫 출시 지역으로 정하며 맞불을 놨습니다.  _(자막: 구글 제미나이 / 한국 시장 정조준 · 표정: `surprised`)_
- 4. 이미 피클은 주간 이용자 117만 명을 확보하며 내년 700만 명을 목표로 달리고 있죠.  _(자막: 피클 이용자 117만명 / 내년 700만명 목표 · 표정: `smile`)_
- 5. 결국 차별화된 강점을 누가 먼저 보여주느냐가 시장 안착의 핵심이 될 전망입니다.  _(자막: 차별화된 강점 필수 / 시장 경쟁 본격화 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 정부 '모두의 AI' 출시와 빅테크 경쟁
국내외 AI 비서 서비스가 쏟아지며 시장 경쟁이 뜨거워진다

✔️ 불안하게 출발한 '모두의 AI'
✔️ 치열해지는 개인 AI 비서 시장
✔️ 개인 AI 비서 시장 현황
✔️ 시장 안착을 위한 과제

💬 메타아재 한마디: 기술 완성도가 곧 경쟁력, 차별점이 필요해.
🗞️ 출처: 서울신문 · 2026-12-16 / 전자신문 · 2026-11-23
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Takeshi Aida from Hong Kong, Hong Kong / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Asoundd / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #경제IT #카드뉴스 #뉴스정리 #정부 #국내통신플랫폼기업
```

</details>

---

### 5. [수도권 청약] 전국 1821가구 청약, 92%가 수도권

- 기사: [12월 셋째주 1821가구 청약…수도권 90% 집중](https://www.dt.co.kr/article/12100360) · 디지털타임스
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 8345자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 4장의 숫자 '898'을(를) 기사 원문에서 그대로 찾을 수 없다. 기사 표기대로 고치거나 뺀다. / 5장 comment가 29자로 길다. 25자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 전국 1821가구 청약, 92%가 수도권 |
| 2 | 전국 8개 단지 청약, 수도권 집중 |
| 3 | 강남 분양가상한제 단지 등장 |
| 4 | 주요 단지별 공급 규모 확인 |
| 5 | 청약 열기와 향후 일정 체크 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 이번 주 청약 1821가구 / 92% 수도권 쏠림… 서초도 등판
- 1. 12월 셋째 주 전국에서 1821가구가 청약에 나서는데, 91.8%가 수도권에 쏠렸습니다.  _(자막: 12월 셋째 주 1821가구 / 수도권에 91.8% 집중 · 표정: `surprised`)_
- 2. 특히 분양가상한제가 적용되는 서울 서초 롯데캐슬 아트팰리스가 15일 1순위 접수를 시작해요.  _(자막: 서초 롯데캐슬 아트팰리스 / 15일 1순위 청약 접수 · 표정: `thinking`)_
- 3. 서초 일반분양 146가구와 의정부 898가구 등 수도권 공급량만 1671가구에 달합니다.  _(자막: 수도권만 1671가구 / 서초 146·의정부 898 · 표정: `thinking`)_
- 4. 지난 4월 서초구 단지 경쟁률이 1099대 1을 기록했던 만큼 수요자 관심이 크게 쏠립니다.  _(자막: 서초 앞선 경쟁률 1099:1 / 분상제 단지 관심 집중 · 표정: `serious`)_
- 5. 이번 주에 당첨자 발표 11곳과 정당 계약 13곳도 함께 진행되니 청약 일정 잘 챙기세요.  _(자막: 11곳 발표 · 13곳 계약 / 청약 일정 꼼꼼히 체크 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 전국 1821가구 청약, 92%가 수도권
서초 롯데캐슬 아트팰리스 등 8곳 공급

✔️ 전국 8개 단지 청약, 수도권 집중
✔️ 강남 분양가상한제 단지 등장
✔️ 주요 단지별 공급 규모 확인
✔️ 청약 열기와 향후 일정 체크

💬 메타아재 한마디: 강남 청약 경쟁률이 시장의 바로미터가 될 전망입니다.
🗞️ 출처: 디지털타임스 · 2026-12-13
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Whiteghost.ink / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: 안우석 / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #롯데건설
```

</details>

---

### 6. [수도권 청약] 공급 늘어도 청약은 뚝 통장 아끼는 수도권

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 11810자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급 늘어도 청약은 뚝 통장 아끼는 수도권 |
| 2 | 분양 쏟아져도 청약 반토막 |
| 3 | 치솟은 분양가와 대출 규제 |
| 4 | 극단적 쏠림 수치로 확인 |
| 5 | 자금 여력과 입주 일정 확인 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양 12% 늘었는데 / 1순위 청약은 33% 급감
- 1. 올해 1월부터 10월까지 수도권 일반공급 물량이 전년 대비 12.2% 늘었습니다.  _(자막: 수도권 일반공급 12.2% 증가 / 물량은 늘었는데 청약은 뚝 · 표정: `thinking`)_
- 2. 그런데 같은 기간 1순위 청약 접수는 28만 687건으로 32.9% 급감했습니다.  _(자막: 1순위 청약 28만 687건 / 전년 대비 32.9% 급감 · 표정: `serious`)_
- 3. 수도권 1순위 평균 경쟁률도 6.31대 1로 하락하고 미달률은 45.42%를 기록했습니다.  _(자막: 평균 경쟁률 6.31대 1 / 미달률 45.42% 기록 · 표정: `worried`)_
- 4. 이 때문에 서울 민간아파트 3.3㎡당 평균 분양가가 6287만 원으로 치솟고 대출 규제가 겹쳤습니다.  _(자막: 평균 분양가 6287만 원 / 대출 규제로 자금 부담 · 표정: `angry`)_
- 5. 결국 수도권 전체 청약 접수의 44.7%가 상위 10개 공고에만 집중되는 쏠림 현상이 나타났습니다.  _(자막: 상위 10곳에 44.7% 집중 / 극단적 청약 쏠림 현상 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급 늘어도 청약은 뚝 통장 아끼는 수도권
분양 12% 늘었지만 1순위 접수는 33% 급감

✔️ 분양 쏟아져도 청약 반토막
✔️ 치솟은 분양가와 대출 규제
✔️ 극단적 쏠림 수치로 확인
✔️ 자금 여력과 입주 일정 확인

💬 메타아재 한마디: 청약은 당첨보다 잔금 낼 능력이 먼저다
🗞️ 출처: 조세금융신문 2026-12-11 / 서울신문 2026-10-06 / ETODAY 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Bob Harvey / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #한국부동산원청약홈 #직방
```

</details>

---

### 7. [수도권 청약] 전국 1821가구 청약, 92%가 수도권 집중

- 기사: [이번주 전국 8곳 1821가구 청약…92%가 수도권 포진](https://www.newsis.com/view/NISX20261213_0003906617) · 뉴시스
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 6323자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 25자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 전국 1821가구 청약, 92%가 수도권 집중 |
| 2 | 전국 8곳에서 새 아파트 청약 접수 시작 |
| 3 | 강남 분양가상한제 단지 등장에 관심 집중 |
| 4 | 용인과 의정부에서도 대규모 분양 이어져 |
| 5 | 모델하우스 오픈과 당첨 발표 일정 확인 필수 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 이번주 전국 1821가구 청약 / 92%가 수도권에 쏠렸다
- 1. 12월 셋째 주, 전국 8곳에서 총 1821가구의 청약 접수가 시작됩니다.  _(자막: 전국 8곳 청약 시작 / 총 1821가구 공급 · 표정: `thinking`)_
- 2. 특히 전체 물량의 92%가 수도권에 집중돼 있어 청약 열기가 뜨거울 전망인데요.  _(자막: 물량 92%가 수도권 / 청약 열기 집중 · 표정: `surprised`)_
- 3. 강남 서초 롯데캐슬 아트팰리스는 분양가상한제가 적용돼 3.3㎡당 4971만 원에 공급됩니다.  _(자막: 서초 롯데캐슬 / 분양가 4971만원 · 표정: `serious`)_
- 4. 용인반도체클러스터 라온프라이빗과 의정부법조타운 등 대규모 분양도 줄줄이 이어집니다.  _(자막: 용인·의정부 / 대규모 분양 · 표정: `smile`)_
- 5. 전국 4곳의 모델하우스 오픈과 당첨 발표가 예정돼 있으니 일정을 꼭 확인하세요.  _(자막: 모델하우스 오픈 / 일정 확인 필수 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 전국 1821가구 청약, 92%가 수도권 집중
서초 롯데캐슬 아트팰리스 등 주요 단지 분양 일정 공개

✔️ 전국 8곳에서 새 아파트 청약 접수 시작
✔️ 강남 분양가상한제 단지 등장에 관심 집중
✔️ 용인과 의정부에서도 대규모 분양 이어져
✔️ 모델하우스 오픈과 당첨 발표 일정 확인 필수

💬 메타아재 한마디: 수도권 쏠림 속 내 집 마련 전략이 필요합니다.
🗞️ 출처: 뉴시스 · 2026-12-13
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Oskar Alexanderson / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #롯데건설
```

</details>

---

### 8. [부동산 분양] 분양 정보 보면 포인트 준다, 미들맨 2.0 출시

- 기사: [“알아보기만 해도 쌓인다”… 미들맨2.0, 분양 앱에 리워드 도입](https://www.etnews.com/20261208000125) · 전자신문
- 작성 모델: `gemini-3.1-flash-lite` · 기사 1건 / 본문 1050자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 27자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 분양 정보 보면 포인트 준다, 미들맨 2.0 출시 |
| 2 | 분양 정보 보고 리워드 받는 미들맨 2.0 |
| 3 | 1년간의 현장 조사로 고객 불편 사항 파악 |
| 4 | 맞춤형 정보 제공과 상담 매칭 기능 강화 |
| 5 | 우수 사업자 인증받은 기업의 새로운 시도 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 알아보기만 해도 쌓인다 / 분양 앱 미들맨 2.0 출시
- 1. 태성에이치에스가 분양 정보 앱 미들맨 2.0을 12월 출시했습니다.  _(자막: 분양 앱 미들맨 2.0 출시 / 정보 보면 포인트 지급 · 표정: `happy`)_
- 2. 현장 확인과 상담 활동에 따라 계약 여부와 상관없이 포인트를 적립해 줍니다.  _(자막: 계약 안 해도 포인트 적립 / 상담 활동에 따라 지급 · 표정: `smile`)_
- 3. 1년간 전국의 분양 현장을 순회하며 파악한 고객의 불편을 해소하기 위해서입니다.  _(자막: 1년간 현장 조사 반영 / 고객 불편 사항 해소 · 표정: `thinking`)_
- 4. 희망 지역과 예산에 맞춘 검색은 물론 주변 신축 현장도 실시간으로 확인이 가능합니다.  _(자막: 맞춤형 검색과 실시간 확인 / 주변 신축 현장 한눈에 · 표정: `smile`)_
- 5. 일반 고객은 모바일 앱을 통해 무료로 이용할 수 있습니다.  _(자막: 모바일 앱 무료 이용 / 내 집 마련 준비 혜택 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 분양 정보 보면 포인트 준다, 미들맨 2.0 출시
태성에이치에스가 선보이는 신축 부동산 분양 매칭 플랫폼

✔️ 분양 정보 보고 리워드 받는 미들맨 2.0
✔️ 1년간의 현장 조사로 고객 불편 사항 파악
✔️ 맞춤형 정보 제공과 상담 매칭 기능 강화
✔️ 우수 사업자 인증받은 기업의 새로운 시도

💬 메타아재 한마디: 내 집 마련 준비가 혜택으로 돌아오길 기대합니다.
🗞️ 출처: 전자신문 · 2026-12-08
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Captainmorlypogi1959 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Whiteghost.ink / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #태성에이치에스 #이주희과장
```

</details>

---

### 9. [부동산 분양] 경기도, 12월 아파트 분양과 연말 소비 혜택 풍성

- 기사: ["연말 막바지 시장"…경기지역 12월 아파트 분양물량 1만112세대](https://www.fnnews.com/news/202612120605468913) · 파이낸셜뉴스
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 4433자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 28자로 길다. 22자 이내로 줄인다. / 5장 comment가 29자로 길다. 25자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 경기도, 12월 아파트 분양과 연말 소비 혜택 풍성 |
| 2 | 전국 분양 물량 42%가 경기도에 집중 |
| 3 | 연말 막바지 분양과 소비 활성화 총력 |
| 4 | 소비자는 환급받고 상인은 활력 찾고 |
| 5 | 연말 장보기 부담 덜고 문화 행사까지 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 경기도 12월 분양 1만 세대 / 연말 소비 혜택까지 챙기세요
- 1. 올해 12월, 전국 아파트 분양 물량의 42%가 경기도에 쏟아집니다.  _(자막: 전국 분양 42% 집중 / 경기도 1만 112세대 · 표정: `surprised`)_
- 2. 용인과 고양 등 주요 지역에서 대단지 분양이 이어지며 시장이 달아오르고 있어요.  _(자막: 용인·고양 등 / 대단지 분양 활발 · 표정: `thinking`)_
- 3. 이와 함께 경기도는 고물가로 위축된 상권을 살리기 위해 통큰세일을 시작했습니다.  _(자막: 경기 살리기 통큰세일 / 지역 상권 소비 촉진 · 표정: `happy`)_
- 4. 지역화폐로 결제하면 최대 20%까지 환급받을 수 있으니 꼼꼼히 확인해 보세요.  _(자막: 지역화폐 결제 시 / 최대 20% 환급 · 표정: `smile`)_
- 5. 예산이 소진되면 조기 종료될 수 있으니 서둘러 혜택을 챙기시길 바랍니다.  _(자막: 예산 소진 시 종료 / 사전 확인 필수 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 경기도, 12월 아파트 분양과 연말 소비 혜택 풍성
연말 맞이 대규모 분양과 지역화폐 환급 행사 동시 진행

✔️ 전국 분양 물량 42%가 경기도에 집중
✔️ 연말 막바지 분양과 소비 활성화 총력
✔️ 소비자는 환급받고 상인은 활력 찾고
✔️ 연말 장보기 부담 덜고 문화 행사까지

💬 메타아재 한마디: 지역화폐 환급과 문화 행사로 연말 소비가 활발하네요.
🗞️ 출처: 파이낸셜뉴스 · 2026-12-12 / 중부일보 · 2026-12-04 / 뉴스파이어 · 2026-12-07
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: 문형중 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: No machine-readable author provided. IGE / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: thunderlips36 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #경제사회 #카드뉴스 #뉴스정리 #경기도 #리얼투데이
```

</details>

---

### 10. [KBO] KBO 10개 구단 연봉 상한액 준수

- 기사: [KBO 10개 구단 모두 2026년 연봉 상한액 143억 9,723만원 넘지 않았다](https://www.specialtimes.co.kr/news/articleView.html?idxno=498643) · 스페셜타임스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 2910자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261216/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | KBO 10개 구단 연봉 상한액 준수 |
| 2 | 10개 구단 모두 상한액 이내 기록 |
| 3 | 경쟁균형세 도입과 상한액 조정 배경 |
| 4 | 구단별 연봉 총액과 선수당 평균 |
| 5 | 2027년 하한액 도입과 상한액 변화 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: KBO 10개 구단 모두 / 연봉 상한액 준수 완료
- 1. KBO 10개 구단이 올해 연봉 상한액을 모두 지켰다는 소식입니다.  _(자막: KBO 10개 구단 / 연봉 상한액 준수 · 표정: `smile`)_
- 2. 지난 15일 발표에 따르면, 모든 구단이 2026년 상한액인 143억 9,723만 원을 넘지 않았습니다.  _(자막: 2026년 상한액 / 143억 9,723만원 · 표정: `thinking`)_
- 3. 구단별로 보면 LG트윈스는 137억 2,886만 원, 키움 히어로즈는 48억 9,044만 원을 기록했는데요.  _(자막: LG 137억 2,886만 / 키움 48억 9,044만 · 표정: `serious`)_
- 4. 이번에 조사된 선수 400명의 평균 연봉은 2억 7,772만 원으로 집계되었습니다.  _(자막: 선수 400명 평균 / 2억 7,772만원 · 표정: `thinking`)_
- 5. 참고로 2027년에는 상한액이 151억 1,709만 원으로 오르고 하한액도 신설될 예정입니다.  _(자막: 2027년 상한액 / 151억 1,709만원 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 KBO 10개 구단 연봉 상한액 준수
2026년 상한액 143억 9,723만원 전 구단 통과

✔️ 10개 구단 모두 상한액 이내 기록
✔️ 경쟁균형세 도입과 상한액 조정 배경
✔️ 구단별 연봉 총액과 선수당 평균
✔️ 2027년 하한액 도입과 상한액 변화

💬 메타아재 한마디: 내년부터는 하한액도 생긴다니 주목돼.
🗞️ 출처: 스페셜타임스 · 2026-12-15 / 대전일보 · 2026-12-15
📷 사진: Christophe95 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #KBO #LG트윈스
```

</details>

---
