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

## 오늘의 카드뉴스 (2026-12-24 12:45 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 한국은행, 결국 서울 떠나 세종으로 간다

- 기사: [한국은행 지방 이전하면 서울 집값 떨어질까…부동산 전문가의 분석](https://www.msn.com/ko-kr/news/other/한국은행-지방-이전하면-서울-집값-떨어질까-부동산-전문가의-분석/ar-AA2kaXz4) · 파이낸셜뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 3250자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft01_05.png" width="150">
</p>

▶ [릴스 24초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 한국은행, 결국 서울 떠나 세종으로 간다 |
| 2 | 공공기관 174곳 이전, 한은은 세종행 |
| 3 | 중앙은행 독립성 논란 속 세종행 확정 |
| 4 | 이전 필요성과 독립성 훼손 우려 팽팽 |
| 5 | 지방 이전과 부동산 시장에 미칠 영향 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 한국은행 세종시로 간다 / 공공기관 174곳 이전 확정
- 1. 정부가 수도권 공공기관 174곳의 지방 이전을 발표했습니다.  _(자막: 수도권 공공기관 174곳 / 지방 이전 발표 · 표정: `surprised`)_
- 2. 이 과정에서 한국은행과 예금보험공사 등 27개 기관은 세종시로 향하게 됐습니다.  _(자막: 한국은행 포함 27개 기관 / 세종시로 배치 · 표정: `thinking`)_
- 3. 그런데 2005년 이후 21년 만에 추진되는 이번 이전을 두고 논란이 팽팽합니다.  _(자막: 21년 만의 2차 이전 / 독립성 논란 팽팽 · 표정: `serious`)_
- 4. 한은 노조와 전직 총재들은 통화정책 차질을 우려하며 반발하고 있습니다.  _(자막: 통화정책 차질 우려 / 노조와 전직 총재 반발 · 표정: `angry`)_
- 5. 결국 본점 이전을 위해서는 현행 한국은행법 제7조 개정을 거쳐야 합니다.  _(자막: 한국은행법 제7조 / 법률 개정 거쳐야 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 한국은행, 결국 서울 떠나 세종으로 간다
정부, 공공기관 174곳 제2차 지방 이전 발표

✔️ 공공기관 174곳 이전, 한은은 세종행
✔️ 중앙은행 독립성 논란 속 세종행 확정
✔️ 이전 필요성과 독립성 훼손 우려 팽팽
✔️ 지방 이전과 부동산 시장에 미칠 영향

💬 메타아재 한마디: 중앙은행 지방 이전의 파급 효과를 지켜봐야 할 때
🗞️ 출처: 파이낸셜뉴스 · 2026-12-23 / OBC 더원방송 · 2026-12-23 / 데일리안 · 2026-12-24
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Republic of Korea / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Republic of Korea/플리커 / 대한민국 청와대 / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #정책사회 #카드뉴스 #뉴스정리 #정부 #한국은행
```

</details>

---

### 2. [경제] 내년 4%대 성장의 명암

- 기사: [[2027전망] 4%대 성장 바라보는 한국 경제…민생 회복이 관건](https://www.yna.co.kr/view/AKR20261221135100002) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 10237자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / '1조'이(가) 2장과 3장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다. / '5천'이(가) 2장과 5장에 반복된다. 한 장에만 쓰고 다른 장은 새 정보로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft02_05.png" width="150">
</p>

▶ [릴스 26초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 내년 4%대 성장의 명암 |
| 2 | 한국은행 내년 성장률 4.1% 상향 |
| 3 | AI 반도체 수요 급증이 이끈 수출 |
| 4 | 통계와 다른 가계 체감 경기 |
| 5 | 반도체 낙수효과와 남은 과제들 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 한국은행 내년 성장률 4.1% / 수출 1조 달러 돌파의 명암
- 1. 한국은행이 내년 실질 GDP 성장률을 4.1%로 상향 조정했습니다.  _(자막: 한국은행 내년 성장률 / 4.1%로 상향 조정 · 표정: `surprised`)_
- 2. AI 투자 열풍에 힘입어 올해 연간 수출액은 사상 최초로 1조 달러를 돌파했어요.  _(자막: AI 반도체 수요 급증 / 수출 1조 달러 돌파 · 표정: `happy`)_
- 3. 그런데 이 통계와는 달리 가계의 체감 경기는 여전히 꽁꽁 얼어붙어 있습니다.  _(자막: 통계와는 다른 / 가계 체감 경기 · 표정: `thinking`)_
- 4. 금리 인상 여파로 가계대출 금리가 5.02%를 기록하며 이자 부담이 커졌기 때문입니다.  _(자막: 가계대출 금리 5.02% / 커지는 이자 부담 · 표정: `worried`)_
- 5. 결국 내년 경제는 수출 호조에도 불구하고 민생 회복이 최대의 관건이 될 전망입니다.  _(자막: 수출 호조 속에서도 / 민생 회복이 관건 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 내년 4%대 성장의 명암
수출 1조 달러와 4.1% 성장의 숨은 진실

✔️ 한국은행 내년 성장률 4.1% 상향
✔️ AI 반도체 수요 급증이 이끈 수출
✔️ 통계와 다른 가계 체감 경기
✔️ 반도체 낙수효과와 남은 과제들

💬 메타아재 한마디: 성장의 온기가 골목상권까지 퍼져야 진짜 회복이지
🗞️ 출처: 연합뉴스 · 2026-12-23 / 더밸류뉴스 · 2026-12-10
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Mary and Angus Hogg / CC BY-SA 2.0 / Wikimedia Commons

#메타아재 #경제전망 #카드뉴스 #뉴스정리 #한국은행 #관세청
```

</details>

---

### 3. [AI] 국민이 직접 만든 AI 서비스

- 기사: [국민이 직접 AI 개발…4개월간 프로젝트 2만5천여건 탄생](https://www.yna.co.kr/view/AKR20261222171100017) · 연합뉴스
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 5738자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft03_05.png" width="150">
</p>

▶ [릴스 32초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261224/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 국민이 직접 만든 AI 서비스 |
| 2 | 출범 4개월 만에 71만명이 찾았다 |
| 3 | 20·30대 주도로 일어난 AI 열풍 |
| 4 | 사회문제 해결 나선 국민 개발자 |
| 5 | 내년에는 라운지 20곳으로 확대 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 국민이 직접 만든 AI / 4개월간 2만5천건 돌파
- 1. 과기정통부가 개최한 모두의 AI 성과보고회에서 4개월 만에 2만 5천 건이 넘는 개발 프로젝트가 탄생했습니다.  _(자막: 모두의 AI 성과보고회 개최 / 4개월 만에 2만 5천 건 돌파 · 표정: `surprised`)_
- 2. 온·오프라인 플랫폼 방문이 71만 5천 건을 기록했고, 온라인 실험실 가입자 중 57.7%가 20·30대였습니다.  _(자막: 플랫폼 방문 71만 5천 건 / 20·30대 가입자 57.7% · 표정: `thinking`)_
- 3. 이 과정에서 지원받은 229개 중 절반이 넘는 50.7%가 사회문제 해결에 나섰습니다.  _(자막: 사회문제 해결에 나선 / 국민 개발자들 · 표정: `smile`)_
- 4. 체육시설 예약을 돕는 팀과 사칭 위험을 알리는 팀 등이 대상을 받았습니다.  _(자막: 체육시설 예약 챙겨드림 팀 / 사칭 위험 알린 안심렌즈 팀 · 표정: `happy`)_
- 5. 정부는 내년에 우수 프로젝트 10개 팀에 총 1억원을 지원하고 라운지를 20곳으로 확대할 예정입니다.  _(자막: 우수 프로젝트 10개 팀 지원 / 라운지 20곳으로 확대 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 국민이 직접 만든 AI 서비스
4개월 만에 2만 5천 건 돌파

✔️ 출범 4개월 만에 71만명이 찾았다
✔️ 20·30대 주도로 일어난 AI 열풍
✔️ 사회문제 해결 나선 국민 개발자
✔️ 내년에는 라운지 20곳으로 확대

💬 메타아재 한마디: 국민 손으로 만드는 AI 혁신이 시작됐다
🗞️ 출처: 연합뉴스 · 2026-12-23 / 디지털투데이 · 2026-12-23

#메타아재 #정부정책 #카드뉴스 #뉴스정리 #과학기술정보통신부 #배경훈부총리겸과기정통부장관
```

</details>

---

### 4. [AI] 최첨단 AI에 빗장 거는 오픈AI와 앤트로픽

- 기사: ["99%는 과거에 산다"…최첨단 AI에 빗장 거는 오픈AI·앤트로픽](https://www.hankyung.com/article/202612236542i) · 한국경제
- 작성 모델: `gemini-3.5-flash-lite` · 기사 1건 / 본문 2196자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 최첨단 AI에 빗장 거는 오픈AI와 앤트로픽 |
| 2 | 오픈AI와 앤트로픽의 최신 AI 접근 제한 |
| 3 | AI 격차 심화와 기술 독점 논란의 배경 |
| 4 | 안전 확보라는 명분과 사다리 걷어차기 비판 |
| 5 | 고액 계약 논의와 디클로드 운동의 확산 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 최첨단 AI에 빗장 건 / 오픈AI·앤트로픽
- 1. 오픈AI와 앤트로픽이 최첨단 AI 모델에 빗장을 걸었습니다.  _(자막: 최첨단 AI 빗장 / 선별적 제공 나서 · 표정: `surprised`)_
- 2. 지난 21일 오픈AI는 보이저를, 앤트로픽은 클로드 오퍼스 5.6을 발표했는데요.  _(자막: 보이저·클로드 출시 / 접근 권한 제한 · 표정: `thinking`)_
- 3. 이 때문에 후발 기업들은 구형 모델에 의존하며 기술 격차 확대 우려가 커지고 있습니다.  _(자막: 후발 기업은 구형만 / 기술 격차 우려 · 표정: `worried`)_
- 4. 기업들은 안전 확보와 무단 증류 차단 목적이라고 해명했어요.  _(자막: 안전 확보 목적 / 오용 위험 차단 · 표정: `serious`)_
- 5. 결국 개발자들 사이에서는 경쟁사에 기회를 안 주는 사다리 걷어차기라는 비판이 나옵니다.  _(자막: 사다리 걷어차기 / 개발자 비판 거세 · 표정: `angry`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 최첨단 AI에 빗장 거는 오픈AI와 앤트로픽
빅테크의 선별적 접근 제한과 숨은 속내

✔️ 오픈AI와 앤트로픽의 최신 AI 접근 제한
✔️ AI 격차 심화와 기술 독점 논란의 배경
✔️ 안전 확보라는 명분과 사다리 걷어차기 비판
✔️ 고액 계약 논의와 디클로드 운동의 확산

💬 메타아재 한마디: 기술 독점과 안전 사이의 줄다리기가 시작됐어.
🗞️ 출처: 한국경제 · 2026-12-23
📷 사진: TechCrunch / CC BY 4.0 / Wikimedia Commons
📷 사진: Coolcaesar / CC BY-SA 3.0 / Wikimedia Commons

#메타아재 #국제테크 #카드뉴스 #뉴스정리 #오픈AI #앤트로픽
```

</details>

---

### 5. [수도권 청약] 공급은 늘었는데 청약은 줄었다

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11901자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급은 늘었는데 청약은 줄었다 |
| 2 | 수도권 공급 12% 증가에도 청약 급감 |
| 3 | 분양가 상승과 대출 규제로 자금 부담 확대 |
| 4 | 지역별로 엇갈린 미달률과 최고 경쟁률 현황 |
| 5 | 내년 분양시장은 자금 조달 능력이 핵심 변수 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 분양 12% 늘었는데 / 청약 접수는 33% 급감했다
- 1. 올해 수도권 아파트 공급이 12% 늘었지만 청약 접수는 32.9%나 급감했습니다.  _(자막: 수도권 분양 12% 증가 / 청약 접수는 32.9% 급감 · 표정: `surprised`)_
- 2. 서울 아파트 분양가가 3.3㎡당 6287만 원으로 뛰고 대출 규제도 겹쳤기 때문입니다.  _(자막: 3.3㎡당 6287만 원 / 대출 규제에 자금 부담 · 표정: `thinking`)_
- 3. 이 때문에 수도권 1순위 미달 물량의 무려 87%가 경기 지역에 집중됐습니다.  _(자막: 수도권 미달 물량 중 / 87% 경기 지역 집중 · 표정: `worried`)_
- 4. 그런데 서초구 '아크로 드 서초'는 1099.1대 1을 기록하며 극단적으로 갈렸어요.  _(자막: 아크로 드 서초 / 1099.1대 1 기록 · 표정: `surprised`)_
- 5. 결국 앞으로의 청약은 당첨 가능성보다 실제 자금 조달 능력이 핵심이 될 전망입니다.  _(자막: 단순 당첨 가능성보다 / 입주 시점 자금 상환이 핵심 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급은 늘었는데 청약은 줄었다
2026년 수도권 아파트 분양시장의 엇박자 진단

✔️ 수도권 공급 12% 증가에도 청약 급감
✔️ 분양가 상승과 대출 규제로 자금 부담 확대
✔️ 지역별로 엇갈린 미달률과 최고 경쟁률 현황
✔️ 내년 분양시장은 자금 조달 능력이 핵심 변수

💬 메타아재 한마디: 분양가와 대출 여건을 꼼꼼히 따져야 할 때
🗞️ 출처: 조세금융신문 · 2026-12-11 / 서울신문 · 2026-10-06
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #직방 #한국부동산원
```

</details>

---

### 6. [수도권 청약] 수도권 청약마저 얼어붙었다

- 기사: [수도권도 청약 한파…경기 역대 최저·서울 31개월 만에 최저](https://news.tf.co.kr/read/economy/2402682.htm) · 더팩트
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 11018자

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 청약마저 얼어붙었다 |
| 2 | 경기 2대1 붕괴 서울 급락 |
| 3 | 금리 부담과 집값 둔화 여파 |
| 4 | 열 곳 중 여섯 곳 미달 사태 |
| 5 | 금리 추가 인상과 관망세 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권도 청약 한파 / 경기 최저·서울 급감
- 1. 수도권 청약마저 얼어붙으면서 경기 경쟁률이 역대 최저로 떨어졌습니다.  _(자막: 수도권 청약마저 얼어붙어 / 경기 경쟁률 역대 최저 · 표정: `serious`)_
- 2. 서울 역시 31개월 만에 가장 낮은 수치를 기록하며 전국 1순위 접수 건수가 85.9% 급감했습니다.  _(자막: 서울도 31개월 만에 최저 / 1순위 접수 85.9% 급감 · 표정: `thinking`)_
- 3. 올해 기준금리가 세 차례 오른 데다 집값 상승세도 둔화했기 때문입니다.  _(자막: 올해 기준금리 세 차례 인상 / 집값 상승세 둔화 여파 · 표정: `worried`)_
- 4. 결국 공급한 열 곳 중 여섯 곳이 미달 사태를 빚었습니다.  _(자막: 열 곳 중 여섯 곳 미달 / 미분양 주택 6만 가구 넘어 · 표정: `serious`)_
- 5. 이 때문에 금리 추가 인상 우려 속에서 당분간 관망세가 이어질 전망입니다.  _(자막: 금리 추가 인상 우려 / 당분간 관망세 지속 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 청약마저 얼어붙었다
경기 역대 최저에 서울 31개월 만의 최저치 기록

✔️ 경기 2대1 붕괴 서울 급락
✔️ 금리 부담과 집값 둔화 여파
✔️ 열 곳 중 여섯 곳 미달 사태
✔️ 금리 추가 인상과 관망세

💬 메타아재 한마디: 이자 감당 어려운 단지부터 외면받는 현실.
🗞️ 출처: 더팩트 · 2026-12-18 / ETODAY · 2026-12-18 / 이비엔(EBN)뉴스센터 · 2026-12-10
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: 문형중 / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Mostly1 / Public domain / Wikimedia Commons
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원청약홈
```

</details>

---

### 7. [수도권 청약] 수도권 청약 한파 직격탄

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9194자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 청약 한파 직격탄 |
| 2 | 전국 1순위 청약 미달 58% |
| 3 | 금리 인상과 집값 둔화 |
| 4 | 금리 인상 우려에 관망세 |
| 5 | 미분양 증가와 침체 지속 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 청약시장 한파 / 경기 2대 1 붕괴·서울 최저
- 1. 11월 전국 1순위 평균 청약 경쟁률이 5.21대 1을 기록했습니다.  _(자막: 11월 전국 1순위 평균 / 청약 경쟁률 5.21대 1 · 표정: `serious`)_
- 2. 모집공고를 낸 29개 단지 중 17곳에서 1순위 미달이 발생했어요.  _(자막: 모집공고 낸 29개 단지 중 / 17곳이 1순위 미달 · 표정: `worried`)_
- 3. 특히 경기 지역 청약 경쟁률은 1.65대 1로 역대 최저치를 경신했습니다.  _(자막: 경기 청약 경쟁률 1.65대 1 / 역대 최저치 경신 · 표정: `serious`)_
- 4. 기준금리가 세 차례 오른 데다 집값 상승세도 둔화했기 때문입니다.  _(자막: 기준금리 세 차례 인상 / 집값 상승세 둔화 · 표정: `thinking`)_
- 5. 결국 청약을 포기하고 관망하는 세력이 확산하고 있습니다.  _(자막: 청약을 포기하고 / 관망세 확산 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 청약 한파 직격탄
경기 2대 1 붕괴·서울 31개월 만에 최저

✔️ 전국 1순위 청약 미달 58%
✔️ 금리 인상과 집값 둔화
✔️ 금리 인상 우려에 관망세
✔️ 미분양 증가와 침체 지속

💬 메타아재 한마디: 금리 부담에 미분양까지 쌓이네.
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18 / 더팩트 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원청약홈
```

</details>

---

### 8. [부동산 분양] 수료증 위조에 온라인 진위 확인 도입

- 기사: [한국부동산마케팅협회, 분양대행 교육 수료증 진위 확인 서비스 도입](https://www.msn.com/ko-kr/news/other/한국부동산마케팅협회-분양대행-교육-수료증-진위-확인-서비스-도입/ar-AA2kanYM) · 파이낸셜뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 1615자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수료증 위조에 온라인 진위 확인 도입 |
| 2 | AI 수료증 위조 속출에 진위 확인 개설 |
| 3 | 주택법 개정 교육과 미교육자 우려 |
| 4 | 위조 수료증 적발 시 강력한 처벌 |
| 5 | 로그인 없는 검증으로 불법 차단 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: AI로 분양대행 수료증 위조 / 온라인 진위 확인 서비스 도입
- 1. 최근 AI로 위조된 분양대행자 법정교육 수료증이 기승을 부리고 있습니다.  _(자막: AI 위조 수료증 기승 / 진위 확인 서비스 도입 · 표정: `serious`)_
- 2. 이 때문에 한국부동산마케팅협회가 온라인 진위 확인 페이지를 새롭게 열었습니다.  _(자막: 한국부동산마케팅협회 / 온라인 진위 확인 개설 · 표정: `thinking`)_
- 3. 올해 교육을 마친 수료자는 총 1110명으로 줄었는데, 위조본 검증 요청이 잇따르고 있어요.  _(자막: 올해 수료자 1110명 / 위조본 검증 요청 잇따라 · 표정: `worried`)_
- 4. 만약 수료증을 위조하면 5년 이하 징역을 받고, 자격 미달자를 위탁하면 2000만 원의 벌금이 부과됩니다.  _(자막: 수료증 위조 5년 이하 징역 / 미달자 위탁 2천만 원 벌금 · 표정: `angry`)_
- 5. 로그인 없이 번호와 이름만으로 즉시 확인할 수 있으니 현장의 불법을 철저히 차단합니다.  _(자막: 로그인 없이 바로 확인 / 미교육 인력 현장 차단 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수료증 위조에 온라인 진위 확인 도입
AI 위조 수료증 기승에 한국부동산마케팅협회 대응

✔️ AI 수료증 위조 속출에 진위 확인 개설
✔️ 주택법 개정 교육과 미교육자 우려
✔️ 위조 수료증 적발 시 강력한 처벌
✔️ 로그인 없는 검증으로 불법 차단

💬 메타아재 한마디: 로그인 없이 바로 확인하니 위조가 사라지겠네.
🗞️ 출처: 파이낸셜뉴스 · 2026-12-22 / 서울경제 · 2026-12-23 / 건설타임즈 · 2026-12-23
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #사회정책 #카드뉴스 #뉴스정리 #한국부동산마케팅협회 #사업주체
```

</details>

---

### 9. [부동산 분양] 한화포레나 지제역 선착순 분양

- 기사: [[부동산 특집] 전 가구 남향 역세권… 잔여 선착순 분양](https://www.msn.com/ko-kr/news/other/부동산-특집-전-가구-남향-역세권-잔여-선착순-분양/ar-AA2kbIA6) · 세계일보 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 2477자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 한화포레나 지제역 선착순 분양 |
| 2 | 지하 2층 최고 27층 12개동 |
| 3 | 삼성전자와 철도 5개 노선 호재 |
| 4 | 총 1098가구 규모와 입주 시점 |
| 5 | 천장형 충전기와 홈닉 등 특화 설비 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 한화포레나 지제역 / 잔여 가구 선착순 분양
- 1. 한화 건설부문이 경기 평택시 세교동에 들어서는 한화포레나 지제역 잔여 가구 선착순 분양을 진행합니다.  _(자막: 한화포레나 지제역 / 잔여 가구 선착순 분양 · 표정: `happy`)_
- 2. 이번 단지는 지하 2층부터 최고 27층, 12개동 총 1098가구 규모로 조성됩니다.  _(자막: 지하 2층 최고 27층 / 총 1098가구 규모 · 표정: `thinking`)_
- 3. 특히 전용면적 84㎡가 전체의 80% 이상을 차지하며, 2029년 말 입주 예정입니다.  _(자막: 전용 84㎡가 80% 이상 / 2029년 말 입주 예정 · 표정: `smile`)_
- 4. 단지 반경 5㎞ 이내에 삼성전자 평택캠퍼스가 있고 평택지제역에서 철도 5개 노선을 이용할 수 있습니다.  _(자막: 삼성전자 평택캠퍼스 / 철도 5개 노선 이용 · 표정: `happy`)_
- 5. 이 때문에 경기 남부 수요자들의 관심이 집중되고 있습니다.  _(자막: 경기 남부 수요자들의 / 관심 집중 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 한화포레나 지제역 선착순 분양
총 1098가구 대단지, 평택지제역세권에 들어선다

✔️ 지하 2층 최고 27층 12개동
✔️ 삼성전자와 철도 5개 노선 호재
✔️ 총 1098가구 규모와 입주 시점
✔️ 천장형 충전기와 홈닉 등 특화 설비

💬 메타아재 한마디: 평택 최상급 생활권에 대단지가 들어선다
🗞️ 출처: 세계일보 · 2026-12-23 / 경인일보 · 2026-12-22
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: William Stairs, Son, and Morrow / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #한화건설부문 #주한화건설부문장영기분양소장
```

</details>

---

### 10. [KBO] 제주도 전지훈련장 추진

- 기사: [제주도에 전지훈련장 들어서나? KBO 허구연 총재, 위성곤 도지사와 인프라 확충 논의](https://www.mt.co.kr/sports/2026/12/24/202612241031774587O) · 머니투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 2025자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261224/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 제주도 전지훈련장 추진 |
| 2 | 제주 오라·강창학야구장 현장 점검 |
| 3 | 야구 인프라 확충 본격 추진 배경 |
| 4 | 제주 야구 인프라 협력 핵심 수치 |
| 5 | 제주 야구 저변 확대와 향후 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 제주도 전지훈련장 추진 / KBO 허구연·위성곤 면담
- 1. KBO 허구연 총재가 위성곤 제주도지사와 만나 야구 인프라 확충을 논의했습니다.  _(자막: KBO 허구연 총재와 / 제주도지사 면담 · 표정: `thinking`)_
- 2. 지난 23일 두 사람은 제주 오라야구장과 서귀포 강창학야구장 시설을 직접 점검했어요.  _(자막: 오라·강창학야구장 / 시설 현장 점검 · 표정: `serious`)_
- 3. 이 자리를 통해 2026년 실내야구장과 전지훈련장 구축 계획을 발표했습니다.  _(자막: 2026년 실내야구장 / 전지훈련장 구축 계획 · 표정: `smile`)_
- 4. 결국 지방자치단체와의 협력으로 제주 지역 야구 저변이 크게 확대될 전망입니다.  _(자막: 지자체 협력으로 / 야구 저변 확대 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 제주도 전지훈련장 추진
KBO 허구연 총재, 위성곤 제주도지사와 야구 인프라 논의

✔️ 제주 오라·강창학야구장 현장 점검
✔️ 야구 인프라 확충 본격 추진 배경
✔️ 제주 야구 인프라 협력 핵심 수치
✔️ 제주 야구 저변 확대와 향후 과제

💬 메타아재 한마디: 실내야구장 생기면 전지훈련 성지 되겠네
🗞️ 출처: 머니투데이 · 2026-12-24 / OSEN · 2026-12-24 / 스페셜타임스 · 2026-12-24
📷 사진: Trainholic / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #KBO #허구연
```

</details>

---
