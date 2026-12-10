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

## 오늘의 카드뉴스 (2026-12-10 20:36 기준)

**초안 8개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 미국은 산업지원 늘리면서 한국엔 관세 압박

- 기사: [韓에 과잉생산 관세 압박하는 美…정작 자국 산업지원은 5년 새 3배 육박](https://www.fnnews.com/section/002008000) · 파이낸셜뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11381자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '2754억'이(가) 3장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft01_05.png" width="150">
</p>

▶ [릴스 30초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미국은 산업지원 늘리면서 한국엔 관세 압박 |
| 2 | 한국 등 14개국에 최대 15% 관세 제안 |
| 3 | 미국 산업지출 5년 새 3배로 급증 배경 |
| 4 | 미국의 관세 공세와 통상 지출 수치 |
| 5 | 관세 부과안 최종 확정 여부와 향후 일정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미국, 한국 등 14개국에 / 최대 15% 과잉생산 관세 제안
- 1. 미국이 한국을 포함한 14개 경제주체에 최대 15%의 관세를 부과하는 방안을 제안했습니다.  _(자막: 한국 등 14개국 대상 / 최대 15% 관세 제안 · 표정: `serious`)_
- 2. 구조적 과잉생산을 문제 삼으며 무역법 301조를 근거로 내세웠는데요.  _(자막: 구조적 과잉생산 문제 삼아 / 무역법 301조 근거 제시 · 표정: `thinking`)_
- 3. 그런데 정작 미국의 연간 산업정책 지출은 2019년 989억달러에서 2024년 2754억달러로 5년 새 3배 가까이 급증했습니다.  _(자막: 미국 산업정책 지출 / 5년 새 3배 급증 · 표정: `surprised`)_
- 4. 이 때문에 자국 산업 지원은 늘리면서 타국엔 관세 압박을 한다는 지적이 나옵니다.  _(자막: 자국 지원 늘리면서 / 타국엔 관세 압박 · 표정: `angry`)_
- 5. 결국 의견 검토를 거쳐 최종 관세 부과 여부가 결정될 예정입니다.  _(자막: 의견 검토 거쳐 / 최종 관세 결정 예정 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미국은 산업지원 늘리면서 한국엔 관세 압박
구조적 과잉생산 명분으로 최대 15% 관세 부과 제안

✔️ 한국 등 14개국에 최대 15% 관세 제안
✔️ 미국 산업지출 5년 새 3배로 급증 배경
✔️ 미국의 관세 공세와 통상 지출 수치
✔️ 관세 부과안 최종 확정 여부와 향후 일정

💬 메타아재 한마디: 최종 확정 전까지 의견수렴 과정을 지켜봐야겠어
🗞️ 출처: 파이낸셜뉴스 · 2026-12-09 / 아시아경제 · 2026-11-25
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Executive Office of the President of the / Public domain / Wikimedia Commons
📷 사진: Österreichisches Außenministerium / CC BY 4.0 / Wikimedia Commons

#메타아재 #국제경제 #카드뉴스 #뉴스정리 #미국무역대표부USTR #미국전략국제문제연구소CSIS
```

</details>

---

### 2. [경제] 테슬라와 스페이스X, 4천조 합병 무산

- 기사: [[경제읽기] 테슬라·스페이스X 합병무산…'머스크 제국' 제동](https://www.yna.co.kr/view/MYH20261208010900038) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6320자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft02_05.png" width="150">
</p>

▶ [릴스 21초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 테슬라와 스페이스X, 4천조 합병 무산 |
| 2 | SEC 공시로 밝혀진 테슬라·스페이스X 결렬 |
| 3 | 주가 급등이 발목 잡은 합병 협상 |
| 4 | 합병 무산 직후 양사 주가 타격 |
| 5 | 테라팹 프로젝트와 재협상 가능성 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 테슬라·스페이스X / 4천조 합병 무산
- 1. 테슬라와 스페이스X의 4천조 합병이 무산됐습니다.  _(자막: 테슬라·스페이스X / 4천조 합병 무산 · 표정: `surprised`)_
- 2. 합병 기대감으로 테슬라 주가가 2주간 19%나 급등했는데요.  _(자막: 테슬라 주가 19% 급등 / 합병 기대감 반영 · 표정: `thinking`)_
- 3. 기업가치 평가에 대한 이견을 좁히지 못해 결국 협상이 끝났습니다.  _(자막: 기업가치 이견 / 협상 최종 결렬 · 표정: `serious`)_
- 4. 이 때문에 테슬라는 전 거래일보다 10.4% 하락했습니다.  _(자막: 테슬라 주가 타격 / 10.4% 하락 · 표정: `worried`)_
- 5. 다만 양사는 테라팹 프로젝트 등 공동 반도체 생산은 계속 이어갑니다.  _(자막: 테라팹 프로젝트 / 협력은 계속 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 테슬라와 스페이스X, 4천조 합병 무산
기업가치 이견으로 초대형 M&A 협상 결렬

✔️ SEC 공시로 밝혀진 테슬라·스페이스X 결렬
✔️ 주가 급등이 발목 잡은 합병 협상
✔️ 합병 무산 직후 양사 주가 타격
✔️ 테라팹 프로젝트와 재협상 가능성

💬 메타아재 한마디: 완전한 끝이 아니라 잠시 숨 고르기일지도
🗞️ 출처: 연합뉴스 · 2026-12-08 / 파이낸셜뉴스 · 2026-12-08
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #증권경제 #카드뉴스 #뉴스정리 #테슬라 #스페이스X
```

</details>

---

### 3. [AI] 폰 없이 쓰는 AI, 메타 '뮤즈 참'

- 기사: [[단독]"다마고치 닮은 이거 뭐야?" 폰 없어도 AI 쓸 수 있잖아…메타 '뮤즈 참' 써보니](https://www.asiae.co.kr/article/2026121008193847222) · 아시아경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 3532자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft03_05.png" width="150">
</p>

▶ [릴스 28초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261210/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 폰 없이 쓰는 AI, 메타 '뮤즈 참' |
| 2 | 299달러에 나온 메타의 AI 전용 단말기 |
| 3 | 빅테크의 AI 하드웨어 선점 경쟁 본격화 |
| 4 | 독립 통신과 휴대성에 대한 엇갈린 평가 |
| 5 | 모바일 생태계 변화와 남은 과제들 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 폰 없이 쓰는 AI 기기 / 메타 '뮤즈 참' 출시
- 1. 메타가 폰 없이도 AI를 쓸 수 있는 전용 단말기 '뮤즈 참'을 미국 시장에 선보였습니다.  _(자막: 폰 없이 쓰는 AI / 메타 '뮤즈 참' 출시 · 표정: `surprised`)_
- 2. 12월 3일부터 판매를 시작한 이 기기는 299달러 가격에 1년 데이터 서비스가 포함되어 있어요.  _(자막: 가격은 299달러 / 1년 데이터 포함 · 표정: `thinking`)_
- 3. 배터리는 최대 24시간 동안 사용할 수 있어서 휴대성이 좋다는 평가를 받고 있습니다.  _(자막: 배터리 최대 24시간 / 휴대성 강화 · 표정: `smile`)_
- 4. 하지만 독립적인 통신 기능이 호평받는 한편, 답변 정확도 등에서는 엇갈린 평가가 나오고 있어요.  _(자막: 독립 통신은 호평 / 기능은 엇갈린 평가 · 표정: `serious`)_
- 5. 이 때문에 스마트폰 중심의 구도를 흔들고 AI 전용 단말기 경쟁이 본격화될지 주목됩니다.  _(자막: 스마트폰 구도 변화 / AI 단말기 경쟁 시작 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 폰 없이 쓰는 AI, 메타 '뮤즈 참'
다마고치 닮은 손안의 기기, 시장 반응은?

✔️ 299달러에 나온 메타의 AI 전용 단말기
✔️ 빅테크의 AI 하드웨어 선점 경쟁 본격화
✔️ 독립 통신과 휴대성에 대한 엇갈린 평가
✔️ 모바일 생태계 변화와 남은 과제들

💬 메타아재 한마디: 스마트폰 없이 AI와 연결되는 새로운 시대의 서막.
🗞️ 출처: 아시아경제 · 2026-12-10
📷 사진: InvadingInvader / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Dllu / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: KK IN HK / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #테크 #카드뉴스 #뉴스정리 #메타 #미국소비자
```

</details>

---

### 4. [AI] AI가 답 알려주면, 혼자 풀 땐 더 빨리 포기

- 기사: [AI 도움 받아 기사 작성? AI 아나운서 진행? 언론인들은 어떻게 생각할까](https://www.msn.com/ko-kr/news/other/ai-도움-받아-기사-작성-ai-아나운서-진행-언론인들은-어떻게-생각할까/ar-AA2jbHpH) · 미디어오늘 on MSN
- 작성 모델: `gemma-4-31b-it` · 기사 3건 / 본문 4284자
- ⚠️ 확인 필요 3건: Gemini가 모두 붐벼서 Gemma(gemma-4-31b-it)가 작성했어요. 문장을 한 번 더 확인해 주 / 기본 모델이 붐벼서 gemma-4-31b-it(으)로 대신 작성했어요. / 1장(표지) 제목이 26자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | AI가 답 알려주면, 혼자 풀 땐 더 빨리 포기 |
| 2 | AI 도움 후 정답률 급락, 포기 속도 증가 |
| 3 | 즉각적인 정답 환경이 '인내심' 앗아가 |
| 4 | 단 10분 AI 사용이 가져온 능력 변화 |
| 5 | 정답 제공보다 '단계적 안내'로 진화해야 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI 도움 10분 받았더니 / 혼자 풀 땐 포기 더 빨라
- 1. 미국 UC버클리 연구진이 AI 의존의 함정을 밝혔습니다.  _(자막: UC버클리 연구진 / AI 의존의 함정 발표 · 표정: `thinking`)_
- 2. 수학과 독해 문제 실험에 총 1222명이 참여했는데요.  _(자막: 수학·독해 실험 / 총 1222명 참여 · 표정: `serious`)_
- 3. 단 10분 동안 AI 도움을 받은 뒤 사용을 중단하자, 정답률이 빠르게 하락했습니다.  _(자막: 10분 AI 도움 받은 후 / 정답률 빠르게 하락 · 표정: `surprised`)_
- 4. 즉각적인 정답 환경에 익숙해져서 혼자 풀 때는 더 빨리 포기하게 된 것입니다.  _(자막: 즉각적인 정답 환경 / 혼자 풀 땐 포기 빨라져 · 표정: `worried`)_
- 5. 결국 정답만 주는 방식보다 단계적 안내로 발전할 필요가 있다는 지적입니다.  _(자막: 정답만 주는 방식 대신 / 단계적 안내 필요 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 AI가 답 알려주면, 혼자 풀 땐 더 빨리 포기
UC버클리 연구진이 밝힌 AI 의존의 함정

✔️ AI 도움 후 정답률 급락, 포기 속도 증가
✔️ 즉각적인 정답 환경이 '인내심' 앗아가
✔️ 단 10분 AI 사용이 가져온 능력 변화
✔️ 정답 제공보다 '단계적 안내'로 진화해야

💬 메타아재 한마디: 정답만 주는 AI보다 생각하게 돕는 AI가 필요함
🗞️ 출처: ZD넷 코리아 · 2026-10-28
📷 사진: Gku / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: JPxG / Public domain / Wikimedia Commons

#메타아재 #사회IT #카드뉴스 #뉴스정리 #미국UC버클리공동연구진 #브라이언크리스천연구원
```

</details>

---

### 5. [수도권 청약] 수도권 공공주택 5.6만가구 청약

- 기사: [인천·시흥 등 수도권 공공택지 청약 미달…높아진 분양가 발목](https://www.msn.com/ko-kr/news/other/인천-시흥-등-수도권-공공택지-청약-미달-높아진-분양가-발목/ar-AA2iGITh) · 한겨레 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5686자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 공공주택 5.6만가구 청약 |
| 2 | 수도권 공공주택 5.6만가구 공급 |
| 3 | 청약 미달과 집값 안정 속 공급 확대 |
| 4 | 정부 공급 확대와 서울시 입장 조율 |
| 5 | 민간택지 매입확약과 전월세 예산 대응 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 공공주택 5.6만가구 청약 / 민간택지 미분양 매입확약 첫 적용
- 1. 정부가 내년에 수도권 공공주택 5만6000가구의 입주자를 모집합니다.  _(자막: 수도권 공공주택 5.6만가구 / 내년 입주자 모집 실시 · 표정: `surprised`)_
- 2. 최근 공사비가 오르면서 일부 공공택지에서 청약 미달이 발생했는데요.  _(자막: 공사비 상승 여파로 / 일부 청약 미달 발생 · 표정: `thinking`)_
- 3. 이에 따라 LH가 수도권 민간택지 미분양을 분양가의 최대 90%까지 매입합니다.  _(자막: 민간택지 미분양 매입 / 분양가 최대 90% 보장 · 표정: `serious`)_
- 4. 공공임대 청약 시기도 입주 2년 6개월 전으로 조기화됩니다.  _(자막: 공공임대 청약 시기 / 2년 6개월 전 조기화 · 표정: `worried`)_
- 5. 결국 입주 불확실성을 줄여 미리 준비하도록 지원하려는 방침입니다.  _(자막: 입주 불확실성 줄이고 / 미리 준비하도록 지원 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 공공주택 5.6만가구 청약
민간택지까지 미분양 매입확약 첫 적용

✔️ 수도권 공공주택 5.6만가구 공급
✔️ 청약 미달과 집값 안정 속 공급 확대
✔️ 정부 공급 확대와 서울시 입장 조율
✔️ 민간택지 매입확약과 전월세 예산 대응

💬 메타아재 한마디: 내년 수도권 공공주택 5만6천가구 모집!
🗞️ 출처: 한겨레 / 아시아경제 · 2026-12-01
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Ox1997cow / Public domain / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Narubaru7 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산정책 #카드뉴스 #뉴스정리 #국토교통부 #한국토지주택공사LH
```

</details>

---

### 6. [수도권 청약] 청약통장 불법 거래로 39세대 부정 당첨

- 기사: [수도권 아파트 39세대 당첨된 청약통장 불법 거래…118명 검거](https://www.asiae.co.kr/article/2026120111322371530) · 아시아경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5582자
- ⚠️ 확인 필요 10건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 제목이 26자로 길다. 22자 이내로 줄인다. / '62건'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 청약통장 불법 거래로 39세대 부정 당첨 |
| 2 | 청약통장 사고팔아 39채 가로챈 일당 |
| 3 | SNS 미끼 광고로 통장 모으고 군인까지 노렸다 |
| 4 | 금품 주고 통장 넘긴 명의자와 브로커들 |
| 5 | 공급계약 취소 통보와 추가 수사 진행 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 아파트 39채 / 청약통장 불법거래 118명 검거
- 1. 청약통장을 불법으로 거래해서 수도권 아파트 39세대를 가로챈 일당이 붙잡혔습니다.  _(자막: 수도권 아파트 39세대 / 청약통장 불법 거래 발각 · 표정: `surprised`)_
- 2. 브로커들이 SNS 광고와 군인아파트 전단지로 통장을 모았고, 명의자들은 금품을 받았어요.  _(자막: SNS 광고와 전단지로 / 청약통장 무더기 매집 · 표정: `thinking`)_
- 3. 이들이 아파트 62건에 청약해 받아낸 부정 당첨 분양가는 무려 419억 원에 달합니다.  _(자막: 아파트 62건 청약 신청 / 분양가 기준 419억 원 · 표정: `serious`)_
- 4. 결국 서울경찰청이 주택법 위반 혐의로 총 118명을 검거했습니다.  _(자막: 서울경찰청 광역수사대 / 주택법 위반 118명 검거 · 표정: `angry`)_
- 5. 부정 당첨된 39세대에는 계약 취소와 과세 조치가 통보됐습니다.  _(자막: 부정 당첨 39세대 / 계약 취소 및 과세 조치 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 청약통장 불법 거래로 39세대 부정 당첨
브로커 등 118명 무더기 검거

✔️ 청약통장 사고팔아 39채 가로챈 일당
✔️ SNS 미끼 광고로 통장 모으고 군인까지 노렸다
✔️ 금품 주고 통장 넘긴 명의자와 브로커들
✔️ 공급계약 취소 통보와 추가 수사 진행

💬 메타아재 한마디: 불법 청약은 공급계약 취소는 물론 엄중한 처벌로 이어집니다.
🗞️ 출처: 아시아경제 · 2026-12-01 / 세계일보 · 2026-12-01 / 파이낸셜뉴스 · 2026-12-01
📷 사진: hyolee2 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #서울경찰청광역범죄수사대 #청약브로커
```

</details>

---

### 7. [수도권 청약] 서울은 청약 흥행 훈풍, 경기는 미달과 쏠림

- 기사: [“서울은 청약 흥행, 경기는 미달되거나 쏠림”…11월 분양시장 ‘온도차’](https://www.mk.co.kr/news/realestate/12223621) · 매일경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 7349자
- ⚠️ 확인 필요 13건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 2장 제목이 27자로 길다. 22자 이내로 줄인다. / 3장 bullet '2026-10-30 ㅡ 올해 1~9월 서울 청약 1순위 65대 1 기록'이 39자로 길다

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 서울은 청약 흥행 훈풍, 경기는 미달과 쏠림 |
| 2 | 서울 두 자릿수 경쟁률, 경기 외곽은 대규모 미달 |
| 3 | 신축 공급 감소와 분양가 상승이 부른 쏠림 |
| 4 | 서울 비강남 확산 vs 경기 외곽 양극화 |
| 5 | 토지임대부·지분적립형 인기와 12월 창릉 예고 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 11월 수도권 청약시장 / 서울 흥행, 경기 미달 쏠림
- 1. 11월 수도권 분양시장에서 서울과 경기의 온도 차가 극명하게 갈렸습니다.  _(자막: 수도권 분양시장 / 서울·경기 온도 차 · 표정: `thinking`)_
- 2. 서울은 종로와 중랑 등 비강남권까지 두 자릿수 경쟁률을 기록하며 훈풍이 불었어요.  _(자막: 서울 비강남권도 / 두 자릿수 경쟁률 · 표정: `happy`)_
- 3. 그런데 경기 지역은 9곳 중 5곳에서 2750가구가 미달되는 대규모 미달이 발생했습니다.  _(자막: 경기 9곳 중 5곳 / 2750가구 미달 발생 · 표정: `serious`)_
- 4. 이 때문에 파주 운정 같은 서울 접근성이 좋은 곳으로만 접수가 81% 몰렸습니다.  _(자막: 파주 운정 등 / 접수 81% 쏠림 · 표정: `worried`)_
- 5. 결국 신축 공급 감소와 분양가 상승 속에서 선별 청약이 더욱 심화되고 있습니다.  _(자막: 신축 공급 감소 / 선별 청약 심화 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 서울은 청약 흥행 훈풍, 경기는 미달과 쏠림
11월 수도권 분양시장 극명한 온도 차

✔️ 서울 두 자릿수 경쟁률, 경기 외곽은 대규모 미달
✔️ 신축 공급 감소와 분양가 상승이 부른 쏠림
✔️ 서울 비강남 확산 vs 경기 외곽 양극화
✔️ 토지임대부·지분적립형 인기와 12월 창릉 예고

💬 메타아재 한마디: 청약 시장도 이제는 철저한 입지 맞춤형 전략이 필수야.
🗞️ 출처: 매일경제 · 2026-12-02 / 파이낸셜뉴스 · 2026-10-30
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Brian242 / Public domain / Wikimedia Commons
📷 사진: Wikideas1 / CC0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #내집마련연구소홈두부 #국토교통부
```

</details>

---

### 8. [KBO] 구자욱 SSG행 여파로 2027년 개막전 대구 대진

- 기사: [‘新잠실 더비’로 시작하면→원태인-구자욱 매치도 된다…KBO ‘흥행’, 시작부터 폭발 [SS포커스]](https://www.sportsseoul.com/news/read/1655677) · 스포츠서울
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 1698자
- ⚠️ 확인 필요 15건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 31자로 길다. 22자 이내로 줄인다. / 2장 제목이 27자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261210/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 구자욱 SSG행 여파로 2027년 개막전 대구 대진 성사 |
| 2 | 2026년 1위 삼성과 6위 SSG의 대구 개막전 |
| 3 | 구자욱 308억원 이적과 원태인 195억원 잔류 |
| 4 | 팬들의 실망 속 구자욱의 정면 돌파와 라이벌전 |
| 5 | 3년 연속 1000만 관중을 노리는 KBO리그 개막전 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 구자욱 SSG행 여파로 / 2027년 대구 개막전 성사
- 1. 구자욱 선수가 8년 총액 308억원에 SSG로 이적하면서 2027년 개막전 대진이 성사됐습니다.  _(자막: 구자욱 308억원 이적 / 2027년 개막전 대진 · 표정: `surprised`)_
- 2. 2026시즌 1위 삼성과 6위 SSG가 대구에서 맞붙게 되면서 원정팀 유니폼을 입은 구자욱 선수를 보게 됩니다.  _(자막: 2026시즌 1위 삼성 / 6위 SSG와 대구 격돌 · 표정: `thinking`)_
- 3. 구자욱 선수의 이탈 속에서 삼성이 원태인 선수와 4년 총액 195억원에 계약을 체결했습니다.  _(자막: 원태인 잔류 / 4년 총액 195억원 · 표정: `serious`)_
- 4. 이 때문에 토종 에이스 원태인 선수와 구자욱 선수의 맞대결 가능성이 주목받고 있습니다.  _(자막: 원태인 선발 투수 / 특급 맞대결 주목 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 구자욱 SSG행 여파로 2027년 개막전 대구 대진 성사
삼성 원태인과 SSG 구자욱의 맞대결 가능성

✔️ 2026년 1위 삼성과 6위 SSG의 대구 개막전
✔️ 구자욱 308억원 이적과 원태인 195억원 잔류
✔️ 팬들의 실망 속 구자욱의 정면 돌파와 라이벌전
✔️ 3년 연속 1000만 관중을 노리는 KBO리그 개막전

💬 메타아재 한마디: 새 시즌 시작부터 별들의 전쟁이 펼쳐지네
🗞️ 출처: 스포츠서울 · 2026-12-10
📷 사진: WiiWii / CC BY 4.0 / Wikimedia Commons
📷 사진: Neoalpha / CC0 / Wikimedia Commons
📷 사진: Cyberdoomslayer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #KBO #삼성라이온즈
```

</details>

---
