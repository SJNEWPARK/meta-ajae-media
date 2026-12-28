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

## 오늘의 카드뉴스 (2026-12-28 12:16 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 오세훈 시장, 한은 이전에 반대

- 기사: [오세훈, 한은 지방 이전에 "경제수도 서울이라면서 중앙은행은 빼나"](https://www.news1.kr/local/moi/6393704) · 뉴스1
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5967자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft01_05.png" width="150">
</p>

▶ [릴스 25초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 오세훈 시장, 한은 이전에 반대 |
| 2 | 23일 발표 앞두고 한은 지방 이전 추진 |
| 3 | 경제수도 약속 석 달 만에 핵심 흔들려 |
| 4 | 정부와 서울시의 팽팽한 대립 |
| 5 | 새 본점 1조 원과 최소 8년 소요되는 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 한은 지방 이전 추진에 / 오세훈 시장 강력 반대
- 1. 정부가 공공기관 이전 명단에 한국은행을 포함하려 하자 오세훈 서울시장이 강력히 반대하고 나섰습니다.  _(자막: 한국은행 지방 이전 추진 / 오세훈 서울시장 반대 · 표정: `serious`)_
- 2. 이재명 대통령이 경제수도 서울을 약속한 지 석 달 만에 핵심 기관이 흔들린다는 지적입니다.  _(자막: 경제수도 약속 석 달 만에 / 핵심 기관 이전 논란 · 표정: `thinking`)_
- 3. 특히 사전 협의 없이 추진된 데다 한국은행법 조항과도 배치된다며 23일 발표 명단에서 빼라고 촉구했습니다.  _(자막: 사전 상의 없는 추진 / 23일 발표 명단 제외 촉구 · 표정: `angry`)_
- 4. 새 본점을 짓는 데만 1조 원과 최소 8년이 걸리는 만큼 정부와 서울시의 대립은 계속될 것으로 보입니다.  _(자막: 새 본점 건립 1조 원 / 최소 8년 소요 과제 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 오세훈 시장, 한은 이전에 반대
중앙은행 빼고 경제수도라 할 수 있나

✔️ 23일 발표 앞두고 한은 지방 이전 추진
✔️ 경제수도 약속 석 달 만에 핵심 흔들려
✔️ 정부와 서울시의 팽팽한 대립
✔️ 새 본점 1조 원과 최소 8년 소요되는 과제

💬 메타아재 한마디: 1조 원과 8년, 의견 수렴이 먼저다
🗞️ 출처: 뉴스1 · 2026-12-20 / 뉴스핌 · 2026-12-21 / 이데일리 · 2026-12-21
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Republic of Korea/플리커 / 대한민국 청와대 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #시사정책 #카드뉴스 #뉴스정리 #오세훈서울시장 #이재명대통령
```

</details>

---

### 2. [경제] 미국 3분기 GDP 4.3% 성장, 3년 만에 최고

- 기사: [AI와 소비로 질주한 美 경제…3년 만에 최고의 분기 '4.3% 성장'](https://www.hankyung.com/article/202612239223i) · 한국경제
- 작성 모델: `gemini-3.1-flash-lite` · 기사 2건 / 본문 2812자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 1장(표지) 제목이 28자로 길다. 22자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft02_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 미국 3분기 GDP 4.3% 성장, 3년 만에 최고 |
| 2 | 미국 3분기 GDP 성장률 4.3%로 확정 |
| 3 | AI 투자와 소비, 둔화 조짐 나타나 |
| 4 | 지표로 보는 미국 경제의 현재와 미래 |
| 5 | 금리 인상 압력과 성장 불확실성 확인 필요 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 미국 3분기 GDP 4.3% / 3년 만에 최고 성장 기록
- 1. 미국 상무부 경제분석국이 발표한 3분기 GDP 확정치가 4.3%를 기록했습니다.  _(자막: 미국 3분기 GDP / 확정치 4.3% 기록 · 표정: `surprised`)_
- 2. 전 분기 2.2%와 비교하면 두 배 가까운 고성장세를 달성한 셈입니다.  _(자막: 전 분기 2.2% 대비 / 두 배 가까운 성장 · 표정: `thinking`)_
- 3. 특히 AI 인프라 구축 열풍이 불면서 기업 장비 투자가 22%나 늘어났습니다.  _(자막: AI 인프라 열풍 / 기업 장비 투자 22%↑ · 표정: `happy`)_
- 4. 하지만 11월 개인소비지출 물가지수는 3.8% 상승하며 인플레이션 압력을 키웠습니다.  _(자막: 개인소비지출 물가지수 / 전년 대비 3.8% 상승 · 표정: `serious`)_
- 5. 결국 연준의 추가 금리 인상 가능성과 함께 향후 경기 흐름을 계속 주시해야 합니다.  _(자막: 연준 추가 금리 인상 / 불확실성 점검 필요 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 미국 3분기 GDP 4.3% 성장, 3년 만에 최고
AI 투자와 소비가 이끈 고성장, 지속 가능할까?

✔️ 미국 3분기 GDP 성장률 4.3%로 확정
✔️ AI 투자와 소비, 둔화 조짐 나타나
✔️ 지표로 보는 미국 경제의 현재와 미래
✔️ 금리 인상 압력과 성장 불확실성 확인 필요

💬 메타아재 한마디: 고성장 뒤 물가와 금리 변수를 살필 때입니다.
🗞️ 출처: 한국경제 · 2026-12-23
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: IMarcoHerrera / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #경제 #카드뉴스 #뉴스정리 #미국상무부경제분석국BEA
```

</details>

---

### 3. [AI] 빅데이터 5억건이 가리킨 2027년

- 기사: [AI 일상화·개인 취향 중시…내년 사회문화 트렌드 7](https://www.newsis.com/view/NISX20261228_0003925557) · 뉴시스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 10432자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft03_05.png" width="150">
</p>

▶ [릴스 37초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261228/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 빅데이터 5억건이 가리킨 2027년 |
| 2 | 삶의 기준 다시 쓰는 7대 흐름 |
| 3 | 기술 범람에 인간의 검증 부각 |
| 4 | 지갑 닫고 현금흐름 챙긴다 |
| 5 | 골목과 반찬 찾는 외국인 관광 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 빅데이터 5억 건 분석 / 2027년 7대 사회문화 흐름
- 1. 문체부가 빅데이터 5억 100만여 건을 분석해 2027년을 이끌 7대 사회문화 흐름을 내놓았습니다.  _(자막: 빅데이터 5억 100만 건 분석 / 2027년 7대 사회문화 흐름 발표 · 표정: `surprised`)_
- 2. 인공지능 일상화로 관련 언급이 57.8% 늘었고, 결과물 검증을 요구하는 판단 키워드는 183.2% 폭증했어요.  _(자막: AI 언급 57.8% 증가 / '판단' 키워드는 183.2% 폭증 · 표정: `thinking`)_
- 3. 이 때문에 경제생활 언급량이 66.6% 늘며 1위를 차지했고 실용성 키워드는 무려 369.5% 급증했습니다.  _(자막: 경제생활 언급 66.6% 늘어 1위 / 소비 '실용성' 369.5% 급증 · 표정: `serious`)_
- 4. 외국인 관광에서는 동선 키워드와 함께 기본 반찬 언급량이 251.3% 증가하며 생활문화가 조명받았죠.  _(자막: 생활문화 조명한 외국인 관광 / '기본 반찬' 언급 251.3% 증가 · 표정: `happy`)_
- 5. 문체부는 다양해진 국민의 가치관과 목소리에 귀 기울여 공감과 소통을 강화하겠다고 밝혔습니다.  _(자막: 국민 관심과 가치관 다양화 / 공감과 소통 강화 약속 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 빅데이터 5억건이 가리킨 2027년
문체부가 새 사회문화 흐름을 발표했다

✔️ 삶의 기준 다시 쓰는 7대 흐름
✔️ 기술 범람에 인간의 검증 부각
✔️ 지갑 닫고 현금흐름 챙긴다
✔️ 골목과 반찬 찾는 외국인 관광

💬 메타아재 한마디: 화려한 유행보다 일상과 실속을 택한 사회
🗞️ 출처: 뉴시스 · 2026-12-28 / 청년일보 · 2026-12-28
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Jouasse / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #사회 #카드뉴스 #뉴스정리 #문화체육관광부국민소통실 #이정은디지털소통관
```

</details>

---

### 4. [AI] 엔비디아, 반도체 판매 대신 빌려준다

- 기사: [[AI 고속도로] 엔비디아는 GPU 임대, 美는 수출통제…韓 AI 업계 촉각 - 지디넷코리아](https://news.google.com/rss/articles/CBMiVkFVX3lxTE4wbnBNU0pMQjdGQzRJMDBOZ3ZFSHMyS1o2ZGswWlNoUloxd1RrUTFROGljNUFodUJmLVNCeDBJOHBLMDlITU9iVDB6eUowOWNobUhBTWpB?oc=5) · 지디넷코리아
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 4741자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 엔비디아, 반도체 판매 대신 빌려준다 |
| 2 | 판매에서 임대로, 엔비디아의 사업 모델 변화 |
| 3 | 수출 규제와 우회 반출 차단 위한 선택 |
| 4 | 폭발적인 실적 성장과 월가의 엇갈린 시선 |
| 5 | 임대 사업 확대가 가져올 재무적 부담과 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: "반도체 안 팔고 빌려준다" / 엔비디아의 파격 임대 선언
- 1. 엔비디아가 AI 반도체를 파는 대신 직접 빌려주겠다고 선언했습니다.  _(자막: AI 반도체 판매 대신 / 직접 임대 나선 엔비디아 · 표정: `surprised`)_
- 2. 중국 우회 반출을 막기 위해 장비 소유권을 끝까지 유지하려는 겁니다.  _(자막: 장비 소유권 직접 유지 / 중국 우회 반출 차단 · 표정: `serious`)_
- 3. 그런데도 3분기 매출 1158억 달러를 찍으며 103%나 폭증했어요.  _(자막: 3분기 매출 1158억 달러 / 전년 대비 103% 급증 · 표정: `happy`)_
- 4. 결국 고가 장비를 직접 떠안는 감가상각 부담을 풀 수 있을지가 관건입니다.  _(자막: 장비 직접 보유 부담 / 감가상각 해결이 과제 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 엔비디아, 반도체 판매 대신 빌려준다
미국 수출 규제 대응과 장기 매출 확보를 위한 승부수

✔️ 판매에서 임대로, 엔비디아의 사업 모델 변화
✔️ 수출 규제와 우회 반출 차단 위한 선택
✔️ 폭발적인 실적 성장과 월가의 엇갈린 시선
✔️ 임대 사업 확대가 가져올 재무적 부담과 과제

💬 메타아재 한마디: 판매에서 임대로, 거물 기업의 생존 전략 변화네
🗞️ 출처: 아이뉴스24 · 2026-12-23 / 더페어 · 2026-12-27
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Anderseidesvik / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Coolcaesar / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: (top) Cezary p (bottom) MattWade / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #증권기업 #카드뉴스 #뉴스정리 #엔비디아 #젠슨황
```

</details>

---

### 5. [수도권 청약] 수도권 분양 엇박자

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 10401자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '4만'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 분양 엇박자 |
| 2 | 수도권 청약 접수 33% 감소 |
| 3 | 강남권 공급 급감과 대출 규제 |
| 4 | 지역별로 엇갈린 청약 성적표 |
| 5 | 자금 중심 시장으로 바뀐 분양 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양 12% 늘었지만 / 청약 접수는 33% 급감했다
- 1. 2026년 수도권 아파트 분양이 늘었는데 청약 통장은 거꾸로 차갑게 식었습니다.  _(자막: 아파트 공급 늘었지만 / 청약 접수는 급감 · 표정: `surprised`)_
- 2. 분양가 상승과 대출 규제로 자금 부담이 커지면서 청약 수요가 크게 위축된 건데요.  _(자막: 분양가 상승·대출 규제 / 자금 조달 부담 가중 · 표정: `thinking`)_
- 3. 공급은 4만4509가구로 늘었지만 1순위 청약은 28만687건으로 33% 감소했습니다.  _(자막: 공급 4만4509가구 / 청약 28만687건 그쳐 · 표정: `serious`)_
- 4. 결국 서울 청약자는 4년 내 최저로 떨어졌고 경기 미달은 1만7580가구에 달했습니다.  _(자막: 서울 청약 4년래 최저 / 경기 1만7580가구 미달 · 표정: `worried`)_
- 5. 상위 열 개 단지에 44.7%가 쏠리며 입지와 분양가 양극화는 더 심해질 전망입니다.  _(자막: 상위 10곳에 44.7% 쏠림 / 분양시장 양극화 심화 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 분양 엇박자
공급은 늘었는데 청약은 줄었다

✔️ 수도권 청약 접수 33% 감소
✔️ 강남권 공급 급감과 대출 규제
✔️ 지역별로 엇갈린 청약 성적표
✔️ 자금 중심 시장으로 바뀐 분양

💬 메타아재 한마디: 당첨 가능성보다 상환 능력을 따지는 시장이야
🗞️ 출처: 조세금융신문 · 2026-12-11 / ETODAY · 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Jaehyuk Lee / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #한국부동산원청약홈
```

</details>

---

### 6. [수도권 청약] 새해 첫달 분양 물량 73% 급증

- 기사: [내년 1월 전국 아파트 1만5878가구 분양 예정…수도권에 73% 집중](https://www.hani.co.kr/arti/economy/property/1293916.html) · 한겨레
- 작성 모델: `gemini-3.8-flash` · 기사 2건 / 본문 7217자
- ⚠️ 확인 필요 2건: '73%'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다. / '1만'이(가) 2장과 4장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 새해 첫달 분양 물량 73% 급증 |
| 2 | 비수기 1월에 1만5878가구 공급 |
| 3 | 밀린 일정과 대단지 정비사업 맞물려 |
| 4 | 수도권 73% 과천만 4071가구 |
| 5 | 대출 규제와 분양가에 따른 양극화 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 내년 1월 아파트 1만5878가구 / 수도권에 73% 집중된다
- 1. 비수기인 내년 1월에 전국 23개 단지에서 아파트 1만5878가구가 분양될 예정입니다.  _(자막: 내년 1월 비수기 분양 / 총 1만5878가구 공급 · 표정: `surprised`)_
- 2. 전년 동기 대비 물량이 73%나 늘었는데, 연내에 분양하려던 일정이 해를 넘겼기 때문입니다.  _(자막: 전년 대비 73% 증가 / 일정 연기로 해를 넘겨 · 표정: `thinking`)_
- 3. 이 중 73%에 달하는 1만1583가구가 수도권에 집중됐고, 경기 과천에서만 4071가구가 공급됩니다.  _(자막: 수도권에 73% 집중 / 과천만 4071가구 공급 · 표정: `serious`)_
- 4. 하지만 금리와 대출 규제 부담이 여전해서, 입지와 분양가 경쟁력에 따라 청약 성적이 갈릴 전망입니다.  _(자막: 대출 규제와 금리 부담 / 분양가 경쟁력 확인 필수 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 새해 첫달 분양 물량 73% 급증
직방, 전국 1만5878가구 중 수도권 73% 집중 발표

✔️ 비수기 1월에 1만5878가구 공급
✔️ 밀린 일정과 대단지 정비사업 맞물려
✔️ 수도권 73% 과천만 4071가구
✔️ 대출 규제와 분양가에 따른 양극화

💬 메타아재 한마디: 공급 늘어도 대출과 분양가 따져 선별 청약할 때
🗞️ 출처: 한겨레 · 2026-12-28 / ETODAY · 2026-12-28
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Hyolee2 / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #국토교통부
```

</details>

---

### 7. [수도권 청약] 올해 마지막 주 청약에 3432가구 쏟아진다

- 기사: [올해 마지막 주 전국 3432가구 청약 29일에 2778가구 몰린다](https://www.newsclaim.co.kr/news/articleView.html?idxno=3088635) · 뉴스클레임
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6030자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 올해 마지막 주 청약에 3432가구 쏟아진다 |
| 2 | 전국 10곳서 청약 접수, 29일에 몰려 |
| 3 | 신정 연휴 앞두고 견본주택 개관은 없어 |
| 4 | 인천 검단·영종과 청주·진주에 물량 집중 |
| 5 | 청약통장 자격 조건 미리 챙겨야 할 때 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 올해 마지막 주 청약 3432가구 / 29일 하루에만 2778가구 집중
- 1. 올해 마지막 주를 맞아 전국에서 총 3432가구의 청약 접수가 진행됩니다.  _(자막: 올해 마지막 청약 / 전국 3432가구 공급 · 표정: `thinking`)_
- 2. 수도권 5곳과 지방 5곳 등 총 10곳에서 물량이 쏟아지는데요.  _(자막: 수도권 5곳 1698가구 / 지방 5곳 1734가구 · 표정: `surprised`)_
- 3. 특히 29일 하루에만 전체의 80.9퍼센트인 2778가구가 몰려 있습니다.  _(자막: 29일 하루에 집중 / 2778가구 청약 접수 · 표정: `serious`)_
- 4. 인천 검단과 영종, 청주, 진주 등에 물량이 집중될 예정입니다.  _(자막: 인천·청주·진주 / 주요 물량 집중 · 표정: `smile`)_
- 5. 신정 연휴를 앞두고 견본주택 개관은 없으니 지역별 자격 조건을 미리 챙기세요.  _(자막: 견본주택 개관 없음 / 자격 조건 사전 확인 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 올해 마지막 주 청약에 3432가구 쏟아진다
29일 하루에만 전체의 80.9% 집중

✔️ 전국 10곳서 청약 접수, 29일에 몰려
✔️ 신정 연휴 앞두고 견본주택 개관은 없어
✔️ 인천 검단·영종과 청주·진주에 물량 집중
✔️ 청약통장 자격 조건 미리 챙겨야 할 때

💬 메타아재 한마디: 전체 물량의 80.9%가 29일에 집중
🗞️ 출처: 뉴스클레임 · 2026-12-27 / 한국금융신문 · 2026-12-24
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #서해종합건설
```

</details>

---

### 8. [부동산 분양] 새해 첫 달 아파트 1만5878가구 분양

- 기사: [새해 첫 달 아파트 1만5878가구 분양…과천서만 4071가구 공급](https://www.etoday.co.kr/news/view/2665765) · 이투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 7217자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 새해 첫 달 아파트 1만5878가구 분양 |
| 2 | 연초 비수기 깬 1만5878가구 분양 |
| 3 | 일정 이월과 정비사업이 부른 공급 |
| 4 | 수도권 집중과 과천 대물량 공급 |
| 5 | 자금 조달 여건에 따라 갈리는 청약 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 새해 첫 달 아파트 / 1만5878가구 분양
- 1. 직방에 따르면 2027년 1월 전국 아파트 분양 물량은 1만5878가구로 집계됐습니다.  _(자막: 2027년 1월 분양 물량 / 1만5878가구 집계 · 표정: `thinking`)_
- 2. 이는 전년 동월 대비 73% 늘어난 수준인데, 연내 예정됐던 사업장 일정이 이월된 덕분입니다.  _(자막: 전년 동월 대비 / 73% 늘어난 물량 · 표정: `surprised`)_
- 3. 특히 수도권에 물량이 집중됐고, 과천시 두 단지에서만 4071가구가 공급됩니다.  _(자막: 수도권 물량 집중 / 과천 4071가구 공급 · 표정: `serious`)_
- 4. 결국 전셋값과 월세 상승으로 실수요자의 관심은 이어지겠지만, 금리와 대출 규제로 자금 부담은 여전합니다.  _(자막: 실수요자 관심 지속 / 자금 조달 부담 여전 · 표정: `worried`)_
- 5. 이 때문에 입지와 분양가 경쟁력에 따라 단지별 청약 성적이 갈릴 전망입니다.  _(자막: 입지와 분양가 따라 / 청약 성적 차별화 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 새해 첫 달 아파트 1만5878가구 분양
전년 동월보다 73% 늘어난 물량, 어디에 몰렸나

✔️ 연초 비수기 깬 1만5878가구 분양
✔️ 일정 이월과 정비사업이 부른 공급
✔️ 수도권 집중과 과천 대물량 공급
✔️ 자금 조달 여건에 따라 갈리는 청약

💬 메타아재 한마디: 금리랑 대출 규제 꼼꼼히 따져보고 움직여야 해
🗞️ 출처: ETODAY · 2026-12-28 / 한겨레 · 2026-12-28
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Hyolee2 / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #직방 #국토교통부
```

</details>

---

### 9. [부동산 분양] 연초부터 아파트 분양 쏟아진다

- 기사: [연초부터 아파트 분양 쏟아진다…1월 1.6만가구 공급](https://www.edaily.co.kr/News/Read?newsId=01997526645683112) · 이데일리
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3865자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '1만'이(가) 2장과 3장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 연초부터 아파트 분양 쏟아진다 |
| 2 | 내년 1월 전국 아파트 1.6만가구 분양 |
| 3 | 연초 공급 증가 이끈 과천과 수도권 |
| 4 | 지역별 분양 예정 물량 상세 분석 |
| 5 | 금리와 자금 조달 조건이 청약 갈라 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 연초부터 아파트 분양 쏟아진다 / 2027년 1월 1.6만가구 공급
- 1. 직방 조사에 따르면 2027년 1월 전국 아파트 분양 예정 물량이 1만5878가구로 집계됐습니다.  _(자막: 2027년 1월 아파트 분양 / 전국 1만5878가구 공급 · 표정: `surprised`)_
- 2. 일반분양은 9329가구로 전년 대비 140%나 급증했어요.  _(자막: 일반분양 9329가구 / 전년 대비 140% 급증 · 표정: `thinking`)_
- 3. 올해 분양 예정 물량이 이월되면서 수도권에 전체의 73%인 1만1583가구가 집중됐습니다.  _(자막: 수도권에 물량 집중 / 전체의 73%인 1.1만가구 · 표정: `serious`)_
- 4. 특히 경기도가 9504가구로 전국에서 가장 많은 물량을 선보입니다.  _(자막: 경기도 9504가구 / 전국 최다 물량 공급 · 표정: `smile`)_
- 5. 다만 금리와 대출 규제로 자금 조달 부담은 여전해서 입지와 분양가 경쟁력에 따라 성적이 갈릴 전망입니다.  _(자막: 금리와 대출 규제 지속 / 입지별 성적 갈릴 전망 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 연초부터 아파트 분양 쏟아진다
2027년 1월 전국 1.6만가구 공급

✔️ 내년 1월 전국 아파트 1.6만가구 분양
✔️ 연초 공급 증가 이끈 과천과 수도권
✔️ 지역별 분양 예정 물량 상세 분석
✔️ 금리와 자금 조달 조건이 청약 갈라

💬 메타아재 한마디: 자금 부담 속 입지 경쟁력이 핵심이네
🗞️ 출처: 이데일리 · 파이낸셜뉴스 · 중앙신문 (2026-12-28)
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Hyolee2 / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: Mobius6 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산시장 #카드뉴스 #뉴스정리 #직방 #건설사
```

</details>

---

### 10. [KBO] 4년 연속 꼴찌 키움, 55억 지갑 열었다

- 기사: [키움 4년 연속 꼴찌 지분 큰 이 선수, KBO 리턴 없었다…LAA와 마이너 계약 체결](https://www.xportsnews.com/article/2232929) · 엑스포츠뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 6712자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261228/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 4년 연속 꼴찌 키움, 55억 지갑 열었다 |
| 2 | 구단 역대 최고액으로 FA 김호령 영입 |
| 3 | 승률 3할대 추락과 샐러리캡 하한액 압박 |
| 4 | 김호령의 성적과 키움의 투자 지표 |
| 5 | 정철원·함덕주 가세와 탈꼴찌 도전 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 키움, 4년 연속 꼴찌 탈출 / 55억 지갑 열고 대수술
- 1. 키움 히어로즈가 4년 연속 꼴찌를 탈출하기 위해 FA 외야수 김호령을 영입했습니다.  _(자막: 4년 연속 꼴찌 키움 / 김호령 영입 · 표정: `thinking`)_
- 2. 계약 조건은 4년 총액 55억 원으로, 구단 역대 최고액 외부 FA 영입입니다.  _(자막: 4년 총액 55억 원 / 구단 역대 최고액 · 표정: `surprised`)_
- 3. 올해 팀은 승률 3할대에 머물렀고, 2027년 하한액 60억 6,538만 원을 맞추기 위한 대응이기도 합니다.  _(자막: 승률 3할대 추락 / 샐러리캡 하한액 대응 · 표정: `serious`)_
- 4. 여기에 좌완 투수 함덕주와 2년 총액 12억 원 계약도 체결했습니다.  _(자막: 함덕주 영입 / 2년 총액 12억 원 · 표정: `smile`)_
- 5. 결국 키움은 대대적인 전력 보강으로 탈꼴찌에 도전하게 됐습니다.  _(자막: 대대적인 전력 보강 / 탈꼴찌 도전 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 4년 연속 꼴찌 키움, 55억 지갑 열었다
김호령 영입으로 전면 개편 나선 키움

✔️ 구단 역대 최고액으로 FA 김호령 영입
✔️ 승률 3할대 추락과 샐러리캡 하한액 압박
✔️ 김호령의 성적과 키움의 투자 지표
✔️ 정철원·함덕주 가세와 탈꼴찌 도전

💬 메타아재 한마디: 김호령 영입과 투수 보강이 성적표로 이어질까
🗞️ 출처: 엑스포츠뉴스 · 2026-12-28 / 파이낸셜뉴스 · 2026-12-21 / 한국일보 · 2026-12-20
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #야구KBO #카드뉴스 #뉴스정리 #키움히어로즈 #김호령
```

</details>

---
