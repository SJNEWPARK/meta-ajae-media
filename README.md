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

## 오늘의 카드뉴스 (2026-12-25 12:25 기준)

**초안 10개**가 올리기를 기다리고 있습니다. 올린 초안은 이 목록에서 사라지고, 올리지 않은 초안은 다음 초안이 만들어질 때 바뀝니다.

### 1. [경제] 정부, 민생 안정에 50조 원 투입

- 기사: [[그래픽] 2027년 3대 경제정책방향](https://www.news1.kr/photos/8274578) · 뉴스1
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 2624자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft01_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft01_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft01_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft01_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft01_05.png" width="150">
</p>

▶ [릴스 22초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft01.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft01_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 정부, 민생 안정에 50조 원 투입 |
| 2 | 성장률 3.9%와 50조 원 민생 지원 |
| 3 | 수출 호조 속 민생 체감 개선으로 |
| 4 | 일자리·금융·주거 분야별 지원 확대 |
| 5 | 소비자물가 2.4%와 상반기 세부안 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 정부, 민생 안정에 / 50조 원 투입 확정
- 1. 정부가 국무회의에서 2027년 경제정책방향을 확정했습니다.  _(자막: 2027년 경제정책방향 확정 / 국무회의 결과 발표 · 표정: `serious`)_
- 2. 내년 경제성장률은 3.9%로 전망됐고 민생 안정에 50조 원이 투입됩니다.  _(자막: 경제성장률 3.9% 전망 / 민생 안정 50조 원 투입 · 표정: `thinking`)_
- 3. 이번 정책으로 약 700만 명이 지원을 받게 됩니다.  _(자막: 약 700만 명 지원 / 수혜 인원 목표 · 표정: `smile`)_
- 4. 일자리와 금융, 주거 분야별 지원이 크게 확대될 예정입니다.  _(자막: 일자리·금융·주거 / 분야별 지원 확대 · 표정: `happy`)_
- 5. 소비자물가 상승률은 2.4%로 하락할 것으로 예상됩니다.  _(자막: 소비자물가 2.4% 전망 / 내년 물가 안정 기대 · 표정: `thinking`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 정부, 민생 안정에 50조 원 투입
2027년 경제성장률 3.9%와 3대 민생 프로젝트 발표

✔️ 성장률 3.9%와 50조 원 민생 지원
✔️ 수출 호조 속 민생 체감 개선으로
✔️ 일자리·금융·주거 분야별 지원 확대
✔️ 소비자물가 2.4%와 상반기 세부안

💬 메타아재 한마디: 취업자 22만 명 증가와 물가 안정이 과제야
🗞️ 출처: 뉴스1 · 2026-12-22 / 시사저널e · 2026-12-23
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Minseong Kim / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #경제정책 #카드뉴스 #뉴스정리 #정부 #재정경제부
```

</details>

---

### 2. [경제] 당진시 경제회복지원금 17만 원 확정

- 기사: [당진시 경제회복지원금 1인당 17만 원으로 확정](https://www.msn.com/ko-kr/news/other/당진시-경제회복지원금-1인당-17만-원으로-확정/ar-AA2kfGYD) · 대전일보 on MSN
- 작성 모델: `gemini-3.1-flash-lite` · 기사 3건 / 본문 5696자
- ⚠️ 확인 필요 3건: 기본 모델이 붐벼서 gemini-3.1-flash-lite(으)로 대신 작성했어요. / 4장 bullet '2027년도 총 예산안 규모 1조 5794억 5778만 3000원'이 36자로 길다. 2 / 5장 comment가 38자로 길다. 25자 이내로 줄인다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft02_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft02_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft02_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft02_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft02_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft02.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft02_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 당진시 경제회복지원금 17만 원 확정 |
| 2 | 지원금 30만 원에서 17만 원으로 축소 |
| 3 | 근거 부족 논란에 여야 대립까지 격화 |
| 4 | 예산안 조정으로 본 주요 수치 |
| 5 | 삭감된 재원은 지역 건설 경기 활성화로 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 당진 지원금 30만 원서 / 17만 원으로 삭감 확정
- 1. 당진시민 1인당 30만 원씩 주려던 경제회복지원금이 17만 원으로 깎였습니다.  _(자막: 당진시 지원금 / 30만 원→17만 원 삭감 · 표정: `surprised`)_
- 2. 산출 근거가 부족하다는 지적과 여야 대립 끝에 지원금 예산이 대폭 깎였습니다.  _(자막: 근거 부족 논란에 / 여야 대립 격화 · 표정: `serious`)_
- 3. 이에 따라 지원금 총액은 226억여 원 줄어든 297억 5712만 원으로 확정됐습니다.  _(자막: 지원금 226억 삭감 / 총 297억 5712만 원 · 표정: `thinking`)_
- 4. 깎인 재원은 소규모 주민 숙원 사업과 지역 건설 경기 활성화에 투입될 예정입니다.  _(자막: 삭감된 예산 / 주민 숙원 사업 투입 · 표정: `thinking`)_
- 5. 당진시는 행정 절차를 조율해 내년 설 명절 전까지 지원금을 지급한다는 계획입니다.  _(자막: 내년 설 전 지급 목표 / 행정 절차 진행 중 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 당진시 경제회복지원금 17만 원 확정
당초 30만 원에서 13만 원 삭감, 설 전 지급

✔️ 지원금 30만 원에서 17만 원으로 축소
✔️ 근거 부족 논란에 여야 대립까지 격화
✔️ 예산안 조정으로 본 주요 수치
✔️ 삭감된 재원은 지역 건설 경기 활성화로

💬 메타아재 한마디: 삭감된 예산이 지역 건설 경기를 살리는 마중물이 될지 지켜봐야겠네요.
🗞️ 출처: 대전일보 · 2026-12-24 / 당진시대 · 2026-12-24 / 굿모닝충청 · 2026-12-24
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #사회경제 #카드뉴스 #뉴스정리 #당진시 #당진시의회
```

</details>

---

### 3. [AI] 6천원·13분이면 끝나는 AI 해킹

- 기사: [해킹 코드 6천원에 13분이면 됐다…AI가 연 ‘보안 악몽’](https://www.hani.co.kr/) · 한겨레
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 5667자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 3장 bullet '8개월 전 350달러·25시간 투자에도 공격 코드 개발 실패'이 33자로 길다. 28자 

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft03_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft03_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft03_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft03_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft03_05.png" width="150">
</p>

▶ [릴스 27초 영상 보기](https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft03.mp4) <img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/reels/20261225/draft03_cover.jpg" width="110">

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 6천원·13분이면 끝나는 AI 해킹 |
| 2 | 단 4달러로 해킹 코드가 완성된다 |
| 3 | AI 발전으로 공격 비용이 폭락했다 |
| 4 | 기업을 위협하는 취약점과 비용 |
| 5 | 보안 사각지대와 방어 체계 투자 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 단 4달러·13분 만에 / AI로 해킹 공격 코드 뚫렸다
- 1. 단돈 4.24달러, 약 6천 원으로 단 13분 만에 해킹 공격 코드가 완성됐습니다.  _(자막: 4.24달러·13분 만에 / 해킹 공격 코드 완성 · 표정: `surprised`)_
- 2. 8개월 전만 해도 350달러와 25시간을 쏟아붓고도 실패했던 작업이었는데요.  _(자막: 8개월 전 350달러 실패 / 비용·시간 파격 단축 · 표정: `thinking`)_
- 3. 이제는 전문가들이 소스코드의 90% 이상을 AI로 검토할 정도로 발전했습니다.  _(자막: 소스코드 90% 이상을 / AI가 직접 검토 · 표정: `serious`)_
- 4. 단 25달러로 취약점을 찾아내고, 공식 패치 7일 전부터 공격한 사례도 있습니다.  _(자막: 25달러로 취약점 탐색 / 패치 7일 전 공격 발생 · 표정: `worried`)_
- 5. 결국 기업들은 사각지대를 막기 위해 다층 방어 체계에 추가 투자를 서둘러야 합니다.  _(자막: 보안 사각지대 급증 / 다층 방어 체계 필요 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 6천원·13분이면 끝나는 AI 해킹
기업 보안 체계의 허점을 파고드는 새로운 위협

✔️ 단 4달러로 해킹 코드가 완성된다
✔️ AI 발전으로 공격 비용이 폭락했다
✔️ 기업을 위협하는 취약점과 비용
✔️ 보안 사각지대와 방어 체계 투자

💬 메타아재 한마디: 공격 비용이 낮아져 다층 방어가 필수적이다
🗞️ 출처: 조선비즈 · 2026-12-16
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Doppelmayr, Johann Gabriel, 1677-1750 Ho / Public domain / Wikimedia Commons
📷 사진: You may re-use this image under the term / CC BY 3.0 / Wikimedia Commons

#메타아재 #IT보안 #카드뉴스 #뉴스정리 #티오리
```

</details>

---

### 4. [AI] 국민이 직접 만든 AI 서비스

- 기사: [국민이 직접 AI 개발…4개월간 프로젝트 2만5천여건 탄생](https://www.yna.co.kr/view/AKR20261222171100017) · 연합뉴스
- 작성 모델: `gemini-3.8-flash` · 기사 3건 / 본문 5737자
- ⚠️ 확인 필요 3건: 3장 bullet '2026년 8월 ▸ 국민 대상 교육·개발 지원 사업 첫 출범'이 33자로 길다. 28자  / 3장 bullet '2026년 10월 ▸ 실험실 가입자 중 20·30대 비중 57.7% 달성'이 40자로 길 / 3장 bullet '2026년 12월 ▸ 경진대회 거쳐 4325건 서비스 공식 공개'이 35자로 길다. 28

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft04_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft04_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft04_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft04_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft04_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 국민이 직접 만든 AI 서비스 |
| 2 | 4개월 만에 AI 프로젝트 2만5천건 |
| 3 | 배움터에서 실험실로 이어진 여정 |
| 4 | 사회문제 해결로 이어진 현장 수치 |
| 5 | 모바일 개발 환경과 거점 확대 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 국민이 직접 만든 AI / 4개월 만에 2만5천 건
- 1. 과기정통부의 AI 프로젝트가 출범 4개월 만에 놀라운 성과를 거뒀습니다.  _(자막: 출범 4개월 만에 / 2만5천 건 돌파 · 표정: `surprised`)_
- 2. 국민이 직접 AI 개발에 나서면서 관련 프로젝트가 2만5519개나 추진됐어요.  _(자막: 국민 주도 AI 개발 / 2만5519개 추진 · 표정: `thinking`)_
- 3. 특히 실험실 가입자 중 20대와 30대가 57.7%를 차지하며 큰 호응을 얻었습니다.  _(자막: 20·30대 비중 / 57.7% 달성 · 표정: `smile`)_
- 4. 온오프라인 플랫폼 누적 방문도 71만5천여 건을 기록하며 성황을 이뤘어요.  _(자막: 플랫폼 누적 방문 / 71만5천여 건 · 표정: `happy`)_
- 5. 정부는 우수 프로젝트 10개 팀에 1억 원을 지원하고 거점을 확대할 계획입니다.  _(자막: 우수 팀 1억 원 지원 / 오프라인 거점 확대 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 국민이 직접 만든 AI 서비스
과기정통부 프로젝트 4개월 만에 2만5천건 돌파

✔️ 4개월 만에 AI 프로젝트 2만5천건
✔️ 배움터에서 실험실로 이어진 여정
✔️ 사회문제 해결로 이어진 현장 수치
✔️ 모바일 개발 환경과 거점 확대

💬 메타아재 한마디: 코딩 몰라도 폰으로 AI 만드는 세상
🗞️ 출처: 연합뉴스 · 2026-12-23 / 디지털투데이 · 2026-12-23
📷 사진: Wei-Te Wong from Taipei City, Taiwan, Re / CC BY-SA 2.0 / Wikimedia Commons
📷 사진: Europäische Kommission - Audiovisueller  / CC BY 4.0 / Wikimedia Commons

#메타아재 #IT정책 #카드뉴스 #뉴스정리 #과학기술정보통신부 #배경훈부총리겸과기정통부장관
```

</details>

---

### 5. [수도권 청약] 공급은 늘었는데 청약은 반토막

- 기사: [[부동산진단] 공급 늘고 청약 줄고…2026년 수도권 분양시장 ‘엇박자’](https://www.tfmedia.co.kr/news/article.html?no=209670) · 조세금융신문
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 11846자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft05_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft05_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft05_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft05_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft05_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 공급은 늘었는데 청약은 반토막 |
| 2 | 수도권 일반공급 늘고 청약은 급감 |
| 3 | 분양가 상승과 대출 규제 자금 부담 |
| 4 | 지역별로 갈린 청약 성적표와 미달률 |
| 5 | 자금 중심 시장으로 바뀐 분양 전략 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 분양 공급 늘었는데 / 청약은 반토막 난 엇박자
- 1. 올해 수도권 일반공급은 4만 4509가구로 늘었지만 1순위 청약 접수는 33% 가까이 줄었습니다.  _(자막: 일반공급 4만 4509가구 / 청약 접수 33% 감소 · 표정: `thinking`)_
- 2. 이 때문에 수도권 평균 1순위 청약 경쟁률도 6.31대 1로 하락했습니다.  _(자막: 평균 청약 경쟁률 / 6.31대 1로 하락 · 표정: `serious`)_
- 3. 강남 3구 일반분양 물량이 급감하고 대출 규제와 분양가 상승으로 자금 부담이 커졌기 때문입니다.  _(자막: 강남 3구 물량 급감 / 자금 마련 부담 커져 · 표정: `worried`)_
- 4. 결국 분양시장은 입지와 분양가를 따지는 선별 청약 양극화가 심화되고 있습니다.  _(자막: 선별 청약 양극화 심화 / 자금 중심 시장으로 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 공급은 늘었는데 청약은 반토막
2026년 수도권 분양시장 엇박자의 진실

✔️ 수도권 일반공급 늘고 청약은 급감
✔️ 분양가 상승과 대출 규제 자금 부담
✔️ 지역별로 갈린 청약 성적표와 미달률
✔️ 자금 중심 시장으로 바뀐 분양 전략

💬 메타아재 한마디: 청약은 입지와 자금력을 따지는 철저한 선별의 시대.
🗞️ 출처: 조세금융신문 · 2026-12-11 / 서울신문 · 2026-10-06 / ETODAY · 2026-11-15
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #직방 #한국부동산원
```

</details>

---

### 6. [수도권 청약] 연말 막바지 분양 시장

- 기사: [[분양 캘린더] 12월 다섯째 주 3432가구 청약…수도권·지방 분양 잇따라](https://www.asiatime.co.kr/article/20261224500210) · 아시아타임즈
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 8756자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 5장에 금지 표현 '주목된다'이 있다. 이 뉴스의 구체적인 사실로 바꾼다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft06_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft06_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft06_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft06_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft06_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 연말 막바지 분양 시장 |
| 2 | 수도권과 지방의 마지막 청약 |
| 3 | 진주와 청주의 분양 열기 |
| 4 | 수도권 주요 단지별 공급 현황 |
| 5 | 당첨자 발표와 정당계약 일정 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 연말 마지막 청약 / 전국 3432가구 공급
- 1. 12월 다섯째 주 전국 10곳에서 총 3432가구의 청약 접수가 진행됩니다.  _(자막: 12월 다섯째 주 청약 / 전국 3432가구 접수 · 표정: `smile`)_
- 2. 수도권 5곳에서 1698가구, 지방 5곳에서 1734가구의 신규 분양이 이어집니다.  _(자막: 수도권 1698가구 / 지방 1734가구 공급 · 표정: `thinking`)_
- 3. 인천에서는 검단 서해그랑블 라비에 620가구와 영종 에테르 자이르네 438가구가 공급됩니다.  _(자막: 인천 검단 620가구 / 영종 438가구 공급 · 표정: `smile`)_
- 4. 이 밖에 수원당수지구 B-3블록 공공분양 394가구도 청약 접수를 앞두고 있습니다.  _(자막: 수원당수지구 B-3블록 / 공공분양 394가구 접수 · 표정: `happy`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 연말 막바지 분양 시장
전국 10곳에서 3432가구 청약 접수

✔️ 수도권과 지방의 마지막 청약
✔️ 진주와 청주의 분양 열기
✔️ 수도권 주요 단지별 공급 현황
✔️ 당첨자 발표와 정당계약 일정

💬 메타아재 한마디: 올해 마지막 주 청약 시장의 향방이 주목된다
🗞️ 출처: 아시아타임즈 · 2026-12-24 / 위클리오늘 · 2026-12-24 / 한스경제 · 2026-12-25
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Kang Byeong Kee / CC BY 3.0 / Wikimedia Commons
📷 사진: Cameron Henderson / Public domain / Wikimedia Commons

#메타아재 #부동산 #카드뉴스 #뉴스정리 #리얼투데이 #자이에스앤디
```

</details>

---

### 7. [수도권 청약] 수도권 청약마저 얼어붙었다

- 기사: [수도권 청약시장도 식었다…경기 2대 1 붕괴·서울 31개월 만에 최저](https://www.etoday.co.kr/news/view/2662620) · 이투데이
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 9139자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft07_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft07_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft07_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft07_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft07_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 수도권 청약마저 얼어붙었다 |
| 2 | 전국 아파트 10곳 중 6곳 미달 |
| 3 | 금리 인상과 집값 상승세 둔화 |
| 4 | 역대 최저 기록한 주요 지역 지표 |
| 5 | 내년 초까지 이어질 청약 관망세 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 수도권 청약시장도 식었다 / 경기 2대 1 붕괴·서울 최저
- 1. 수도권마저 청약 시장이 얼어붙으면서 경기 지역 경쟁률이 역대 최저를 기록했습니다.  _(자막: 수도권 청약시장 냉각 / 경기 지역 역대 최저 · 표정: `serious`)_
- 2. 지난 11월 전국 민간 아파트 평균 경쟁률은 5.21대 1을 기록했고, 10곳 중 6곳이 1순위 미달이었습니다.  _(자막: 11월 평균 5.21대 1 / 10곳 중 6곳 미달 · 표정: `worried`)_
- 3. 결국 올해 기준금리가 세 차례 오르고 서울 집값 상승세도 둔화하면서 관망세가 짙어진 탓입니다.  _(자막: 기준금리 세 차례 인상 / 실수요자 관망세 확산 · 표정: `thinking`)_
- 4. 이 때문에 서울 청약 경쟁률도 31개월 만에 최저치로 떨어졌습니다.  _(자막: 서울 청약 경쟁률도 하락 / 31개월 만에 최저 기록 · 표정: `serious`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 수도권 청약마저 얼어붙었다
경기 2대 1 붕괴·서울 31개월 만에 최저 기록

✔️ 전국 아파트 10곳 중 6곳 미달
✔️ 금리 인상과 집값 상승세 둔화
✔️ 역대 최저 기록한 주요 지역 지표
✔️ 내년 초까지 이어질 청약 관망세

💬 메타아재 한마디: 내년 초까지는 청약보다 관망세가 우세할 전망
🗞️ 출처: ETODAY · 2026-12-18 / M이코노미뉴스 · 2026-12-18 / 더팩트 · 2026-12-18
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산청약 #카드뉴스 #뉴스정리 #리얼하우스 #한국부동산원
```

</details>

---

### 8. [부동산 분양] 분양대행 수료증마저 AI로 위조

- 기사: [한국부동산마케팅협회, 분양대행 교육 수료증 진위 확인 서비스 도입](https://www.msn.com/ko-kr/news/other/한국부동산마케팅협회-분양대행-교육-수료증-진위-확인-서비스-도입/ar-AA2kanYM) · 파이낸셜뉴스 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 1802자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft08_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft08_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft08_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft08_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft08_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 분양대행 수료증마저 AI로 위조 |
| 2 | AI 위조 수료증 적발로 확인 페이지 개설 |
| 3 | 주택사업주체들의 검증 요청으로 도입 |
| 4 | 처벌 조항과 교육 운영 현황 |
| 5 | 올해 수료 인원 1110명으로 감소 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 분양대행 수료증마저 AI 위조 / 한국부동산마케팅협회 진위 확인 도입
- 1. 인공지능으로 위조된 분양대행 교육 수료증이 잇따라 적발됐습니다.  _(자막: AI로 위조된 수료증 적발 / 온라인 진위 확인 도입 · 표정: `surprised`)_
- 2. 현장 제출 과정에서 위조본이 많이 나오자 주택사업주체들이 검증을 요청했어요.  _(자막: 위조본 다수 적발로 / 사업주체 검증 요청 · 표정: `thinking`)_
- 3. 결국 한국부동산마케팅협회가 로그인 없이 번호와 이름으로 조회하는 페이지를 열었습니다.  _(자막: 로그인 없이 번호와 / 이름으로 조회 가능 · 표정: `serious`)_
- 4. 수료증 위조와 행사는 5년 이하 징역형을 받을 수 있으니 주의해야 해요.  _(자막: 수료증 위조 및 행사 / 최대 5년 이하 징역 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 분양대행 수료증마저 AI로 위조
한국부동산마케팅협회, 온라인 진위 확인 서비스 도입

✔️ AI 위조 수료증 적발로 확인 페이지 개설
✔️ 주택사업주체들의 검증 요청으로 도입
✔️ 처벌 조항과 교육 운영 현황
✔️ 올해 수료 인원 1110명으로 감소

💬 메타아재 한마디: 위조 수료증 제출은 5년 이하 징역형 대상이야.
🗞️ 출처: 파이낸셜뉴스 · 2026-12-22 / 중앙일보 · 2026-12-23 / 건설타임즈 · 2026-12-23
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: M. Weik / Public domain / Wikimedia Commons
📷 사진: TheSanFranRacer / CC BY-SA 4.0 / Wikimedia Commons
📷 사진: Imprimerie nationale / Public domain / Wikimedia Commons

#메타아재 #부동산사회 #카드뉴스 #뉴스정리 #한국부동산마케팅협회 #주택사업주체
```

</details>

---

### 9. [부동산 분양] 대구 주택 착공 65% 급감

- 기사: [올해 대구 부동산 미분양 감소·입주물량 급감 "구조 변화" 예고](https://www.msn.com/ko-kr/money/부동산/올해-대구-부동산-미분양-감소-입주물량-급감-구조-변화-예고/ar-AA2khQPu) · 뉴스1 on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 2건 / 본문 1928자
- ⚠️ 확인 필요 2건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요. / 4장의 숫자 '3740'을(를) 기사 원문에서 그대로 찾을 수 없다. 기사 표기대로 고치거나 뺀다.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft09_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft09_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft09_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft09_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft09_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | 대구 주택 착공 65% 급감 |
| 2 | 한 달 만에 꺾인 대구 주택경기 전망 |
| 3 | 준공 후 미분양과 치솟은 공사비 부담 |
| 4 | 인허가보다 빠르게 줄어든 착공 |
| 5 | PF 건전성 강화와 자금조달 악화 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: 대구 주택 착공 65.6% 급감 / 짓고도 안 팔린 집 3055가구
- 1. 대구 주택 착공이 65.6%나 급감하며 건설 시장에 한파가 들이닥쳤습니다.  _(자막: 대구 주택 착공 / 65.6% 급감 한파 · 표정: `surprised`)_
- 2. 치솟은 공사비 부담에 다 짓고도 안 팔린 악성 미분양이 발목을 잡았습니다.  _(자막: 공사비 부담 급증 / 준공 후 미분양 적체 · 표정: `thinking`)_
- 3. 실제로 10월 대구의 준공 후 미분양은 3055가구로 최다를 기록했는데요.  _(자막: 준공 후 미분양 / 3055가구로 최다 · 표정: `worried`)_
- 4. 결국 금융권 PF 자금줄까지 막혀 1~10월 착공은 789가구에 그쳤습니다.  _(자막: PF 자금조달 경색 / 착공 실적 789가구 · 표정: `serious`)_
- 5. 이 때문에 12월 대구 주택사업경기전망지수도 84.6으로 꺾이고 말았습니다.  _(자막: 12월 경기전망 84.6 / 부정적 전망 우세 · 표정: `worried`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 대구 주택 착공 65% 급감
준공 후 미분양과 자금줄 경색이 부른 건설시장 한파

✔️ 한 달 만에 꺾인 대구 주택경기 전망
✔️ 준공 후 미분양과 치솟은 공사비 부담
✔️ 인허가보다 빠르게 줄어든 착공
✔️ PF 건전성 강화와 자금조달 악화

💬 메타아재 한마디: 자금줄 막힌 대구 주택시장, 구조 변화 직면
🗞️ 출처: 뉴스1 · 2026-12-24 / 대구일보 · 2026-12-15
※ 투자 권유가 아닌 정보 제공 목적입니다

#메타아재 #부동산경제 #카드뉴스 #뉴스정리 #주택산업연구원 #국토교통부
```

</details>

---

### 10. [KBO] KBO 떠난 야구선수들

- 기사: ['역대급 유리몸' KBO 12억 먹튀 투수, ML 복귀 노린다→에인절스와 마이너 계약 한국서 준수한 수치 기록](https://www.msn.com/ko-kr/sports/baseball/역대급-유리몸-kbo-12억-먹튀-투수-ml-복귀-노린다-에인절스와-마이너-계약-한국서-준수한-수치-기록/ar-AA2kicgA) · SPOTV NEWS on MSN
- 작성 모델: `gemini-3.5-flash-lite` · 기사 3건 / 본문 4067자
- ⚠️ 확인 필요 1건: 기본 모델이 붐벼서 gemini-3.5-flash-lite(으)로 대신 작성했어요.

<p>
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft10_01.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft10_02.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft10_03.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft10_04.png" width="150">
<img src="https://raw.githubusercontent.com/SJNEWPARK/meta-ajae-media/main/cards/20261225/draft10_05.png" width="150">
</p>

▶ 릴스 대본 준비됨 (영상은 아직 안 만듦 — Actions → **릴스 만들기**)

<details><summary>장별 제목 보기</summary>

| 장 | 제목 |
| --- | --- |
| 1 | KBO 떠난 야구선수들 |
| 2 | 로젠버그의 메이저리그 재도전 |
| 3 | 잇단 부상과 비자 발급 지연 |
| 4 | 역대급 규모 기록한 구자욱 |
| 5 | 우려 섞인 시선과 향후 과제 |

</details>

<details><summary>🎬 릴스 대본 보기</summary>

- 헤드라인: KBO 거쳐간 로젠버그 / LA 에인절스 마이너 계약
- 1. 키움에서 부상으로 20경기만 출전했던 로젠버그가 메이저리그 복귀를 노려요.  _(자막: 키움에서 20경기 출전 / ML 복귀 노린다 · 표정: `thinking`)_
- 2. 키움에서 2년간 94만 달러를 받았던 투수인데요.  _(자막: 2년간 94만 달러 / 키움 히어로즈 투수 · 표정: `serious`)_
- 3. 좌측 대퇴골두 골극 수술과 어깨 부상 등 잇단 부상을 겪었어요.  _(자막: 대퇴골두 골극 수술 / 잇단 부상 겪어 · 표정: `worried`)_
- 4. 결국 LA 에인절스와 마이너리그 계약을 맺고 빅리그 복귀에 도전합니다.  _(자막: LA 에인절스와 계약 / 마이너리그 합류 · 표정: `smile`)_

</details>

<details><summary>인스타 글(캡션) 보기</summary>

```
📌 KBO 떠난 야구선수들
로젠버그는 메이저리그 복귀, 구자욱은 역대 최고액 이적

✔️ 로젠버그의 메이저리그 재도전
✔️ 잇단 부상과 비자 발급 지연
✔️ 역대급 규모 기록한 구자욱
✔️ 우려 섞인 시선과 향후 과제

💬 메타아재 한마디: 거액의 계약 뒤에는 늘 무거운 책임감이 따른다.
🗞️ 출처: SPOTV NEWS · 2026-12-25 / 파이낸셜뉴스 · 2026-12-04
※ 투자 권유가 아닌 정보 제공 목적입니다
📷 사진: Trainholic / CC BY-SA 3.0 / Wikimedia Commons
📷 사진: WiiWii / CC BY 4.0 / Wikimedia Commons

#메타아재 #스포츠 #카드뉴스 #뉴스정리 #케니로젠버그 #LA에인절스
```

</details>

---
