---
name: 2026-12-04-ui-ux-pro-max
description: "원문 글: UI UX Pro Max, 전체 디자인 생성보다 도메인 규칙 검색과 지정 테마 교체에 적합. UI UX Pro Max는 UI 스타일, 색상 팔레트, 글꼴 조합, UX 지침을 CSV 표로 묶고 에이전트가 로컬 검색 스크립트로 조회해 쓰게 하는 스킬이며 브랜드, 로고, 배너, 슬라이드 보조 스킬 6개를 함께 포함합니다."
metadata:
  type: "article"
  title: "UI UX Pro Max, 전체 디자인 생성보다 도메인 규칙 검색과 지정 테마 교체에 적합"
  date: "2026-12-04"
  repo: "nextlevelbuilder/ui-ux-pro-max-skill"
  tags: ["AI×FE", "에이전트 스킬", "디자인 시스템", "디자인 QA", "접근성"]
  reading_minutes: 21
  byline: "github.com/nextlevelbuilder/ui-ux-pro-max-skill 읽는 데 21분 v2.15.0, 커밋 eceaaca (2026-12-03)"
  human_page: "../../site/2026-12-04-ui-ux-pro-max.html"
---

# UI UX Pro Max, 전체 디자인 생성보다 도메인 규칙 검색과 지정 테마 교체에 적합

UI UX Pro Max는 UI 스타일, 색상 팔레트, 글꼴 조합, UX 지침을 CSV 표로 묶고 에이전트가 로컬 검색 스크립트로 조회해 쓰게 하는 스킬이며 브랜드, 로고, 배너, 슬라이드 보조 스킬 6개를 함께 포함합니다.

## 요약

UI UX Pro Max는 스타일, 팔레트, 글꼴, UX 지침을 CSV 표로 묶어 두고 에이전트가 검색 스크립트로 찾아 쓰게 하는 에이전트 스킬입니다. 검색 스크립트를 직접 실행해 보고 동일한 관리자 화면 과제를 두 가지 프롬프트로 하위 세션에 맡겨 비교했습니다.

**판정: 스타일과 변경 범위를 지정하면 유용합니다** 스타일 이름과 범위를 지정한 세션은 기존 구조와 동작을 유지한 채 팔레트와 간격 토큰만 교체했습니다. 반면 막연히 보기 좋게 다듬어 달라고 한 세션은 기능 추가로 diff가 가장 커졌고 390px 가로 넘침도 발생했습니다(각 1회 실행 결과).

### 동작 흐름

1. **SKILL.md가 검색 우선 지시**: 디자인 결정을 내리기 전에 `scripts/search.py`를 먼저 실행하도록 지시합니다.
2. **로컬 CSV에 BM25 검색**: 스타일 80개, 팔레트 194개, 글꼴 조합 74개, UX 지침 141개가 든 표를 네트워크 없이 검색합니다.
3. **전체 시스템 또는 개별 도메인 조회**: `--design-system`은 종합 추천안을, `--domain`과 `--stack`은 단일 주제의 규칙을 반환합니다.
4. **불일치 추천 배제 및 명시**: 결과가 맞지 않으면 한 번만 재검색하고 그래도 없으면 매칭 실패를 밝히고 기본 규칙만 따릅니다.

### 규칙과 팔레트를 CSV 데이터베이스로 검색하는 접근 방식 검증

코딩 에이전트에 막연히 화면을 보기 좋게 다듬어 달라고 요청하면 회색 배경, 흰 카드, 색상 점 배지, 알약형 필터로 수렴하기 쉽습니다. 앞선 글들에서는 동일한 주문 조회 화면으로 스킬 없는 상태와 Anthropic의 frontend-design을 비교했습니다.

UI UX Pro Max는 추상적인 취향 설명 대신 스타일, 색상, 글꼴, UX 규칙을 CSV 데이터베이스로 구축해 에이전트가 검색 근거를 찾게 합니다. 2026-12-04 기준 GitHub 스타 158,226개를 기록한 저장소여서 실제 관리자 화면 과제에서 어떤 차이를 만드는지 동일 조건으로 측정했습니다.

1. **검색 스크립트 직접 실행**: 에이전트 투입 전에 검색 스크립트에 관리자 표 화면 질의를 직접 넣어 반환값을 확인했습니다.
2. **자유 개선 과제**: 하위 세션에 앞선 실험과 동일한 관리자용 화면 개선 요청을 전달했습니다.
3. **테마 교체 retheme 과제**: README 권장 형식대로 스타일 이름을 지정해 기존 앱 토큰만 바꾸는 요청을 전달했습니다.

### 표준 라이브러리 Python 검색기와 36개 CSV로 구성된 구조

핵심 경로는 `.claude/skills/ui-ux-pro-max/` 폴더입니다. 243줄 분량의 SKILL.md가 검색 절차를 정의하고 공통 CSV 13개와 스택별 CSV 23개가 함께 들어 있으며, 검색 스크립트는 외부 패키지 없이 Python 표준 라이브러리만으로 동작합니다.

대표 옵션인 `--design-system`은 단일 질의로 패턴, 스타일, 색상 16개, 글꼴 조합, 효과, 금기 사항, 납품 체크리스트를 묶어 출력합니다. `--preview`로 정적 미리보기 HTML을, `--tokens css|dtcg`로 CSS 변수나 W3C 디자인 토큰 JSON을 생성합니다.

*[그림] search.py "internal operations dashboard" --design-system --density 8 --preview가 생성한 미리보기 HTML입니다. 색상별 명암비와 AA/AAA 등급이 함께 표시됩니다.*

저장소에는 주 스킬 외에 브랜드, 로고, 배너, 슬라이드용 보조 스킬 6개가 함께 들어 있으며 일곱 스킬의 설명 합계인 2,684바이트가 매 세션 컨텍스트에 로드됩니다.

### 관리자 표 화면 질의 결과: 전체 생성기는 랜딩 패턴에 편중, 개별 도메인 검색은 유효

한국어 질의는 데이터와 `core.py`에 한국어 별칭이 없어 0건을 반환합니다. 영어로 바꿔 `--design-system`을 실행하자 주문 관리 표 화면임에도 `admin dashboard` 1위 매칭이 스마트홈 및 IoT 대시보드로 잡혀 유리 효과(Glassmorphism), 어두운 남색 배경, 랜딩 페이지 패턴이 출력됐습니다.

질의어를 네 차례 바꿔 봐도 패턴 항목은 모두 랜딩 페이지 구조로 고정됐습니다. 반면 개별 주제를 좁혀 묻는 `--domain` 검색은 실무 규칙을 정확히 반환했습니다.

**종합 생성 `--design-system`**

- 관리자 질의 4회 모두 랜딩 페이지 패턴 반환
- `admin dashboard data table`에 Glassmorphism과 `#0F172A` 배경 추천
- 추천 글꼴 대다수가 한글 글리프 없는 Fira Code 및 Fira Sans
- 출력마다 외부 Google Fonts `@import` 구문 포함

**개별 조회 `--domain ux`**

- `data table sort filter` 1위로 Table Handling 지침 반환
- `confirm destructive action`에 Confirmation Dialogs 반환
- 짧은 영어 키워드로 단일 의도를 물었을 때 높은 정확도
- `"table" --stack react` 질의는 매칭 0건

### 자유 개선 과제: 부적합한 추천은 스스로 배제했으나 기능 추가로 452줄 증가

동일 모델의 하위 세션에 공통 작업 제약, 일곱 스킬 목록, 관리자 화면 개선 요청을 전달하자 세션은 `ui-ux-pro-max`만 선택해 총 14회 검색을 실행했습니다.

세션은 어두운 IoT 색상표, 랜딩 페이지 구조, 한글이 없는 Fira 글꼴이 화면 목적과 맞지 않는다고 판단해 생성기 추천을 버리고 우선순위 표의 접근성 규칙만 적용했습니다.

*[그림] 동일 요청을 수행한 세 세션과 원본의 1280px 비교입니다. ui-ux-pro-max 결과는 스킬 없는 세션과 유사한 카드 및 필터 구성을 보입니다.*

- 452 줄: 추가 코드 줄 수, 무스킬 282줄, frontend-design 167줄
- 428.8 초: 소요 시간, 도구 호출 22회, 1회 실행
- 131,086 토큰: 하위 세션 토큰, 무스킬 77,096토큰

검색된 UX 지침의 삭제 전 확인, 빈 결과 안내, 정렬 상태 표시를 모두 기능으로 구현하면서 변경량이 가장 커졌고, 입력칸 테두리 명암비를 1.65:1에서 3.33:1로 높이는 등 접근성 보강과 동작 변경 고지는 꼼꼼했습니다.

### 390px 모바일 폭에서 동일하게 재현된 681px 가로 넘침

390px 폭으로 렌더링한 결과 페이지 전체가 681px로 넓어져 가로 밀림이 발생했습니다. 앞선 세션들과 동일하게 표 머리 빈 열에 넣은 `position: absolute` 스크린리더 텍스트가 `overflow-x: auto` 래퍼에 `position: relative`가 없어 바깥으로 빠져나간 것이 원인입니다.

스킬 우선순위 표에 가로 스크롤 금지 지침이 있어 에이전트도 스크롤 래퍼를 추가했지만 실제 브라우저 렌더링 없이는 CSS 코드만으로 이 결함을 잡지 못했습니다.

*[그림] 390px 전체 페이지 상단 캡처입니다. 왼쪽 자유 과제는 681px로 넘쳤고 오른쪽 retheme 과제는 표 내부에서만 가로 스크롤됩니다.*

### 스타일 이름을 지정한 retheme 과제: 동작 변경과 넘침 없이 토큰만 교체

구조와 비즈니스 로직은 그대로 두고 의미 토큰만 교체하라는 README의 테마 적용 프롬프트에서 스타일 이름을 `Data-Dense Dashboard`로 지정해 새 하위 세션에 전달했습니다.

첫 `--design-system` 호출이 다시 Glassmorphism을 반환하자 세션은 질의를 좁혀 재검색한 뒤 주색 `#1E40AF`, 배경 `#F8FAFC`, 2~32px 간격 단계를 적용했고, 글꼴은 Noto Sans KR을 기존 시스템 폰트 뒤에 폴백으로만 두어 외부 요청을 막았습니다.

*[그림] retheme 프롬프트 실행 결과(1280px)입니다. 구조와 기능은 원본 그대로 유지된 채 색상, 간격, 테두리 토큰만 교체됐습니다.*

- +23 / −21 줄: App.jsx 변경 줄 수, 나머지는 styles.css 토큰
- 390 px: 390px 뷰포트 실측 페이지 폭, 넘침 없음
- 394.2 초: 소요 시간, 도구 호출 26회, 117,286토큰

검색과 취소 동작은 원본과 일치했고 원본의 금액 열 좌측 정렬 오류도 수정됐습니다. 다만 응답에 36px로 보고한 행 높이는 브라우저 실측 시 45px이었습니다.

### skills CLI와 npm CLI의 배포 버전 격차

README가 안내하는 설치 경로 중 GitHub 최신 커밋을 받는 skills CLI와 권장 경로로 표기된 npm CLI(`uipro init`)를 각각 로컬 폴더에 실행해 비교한 결과 수록 파일과 데이터 건수가 달랐습니다. npm 배포판이 저장소 커밋보다 수개월 뒤처져 있기 때문입니다.

**skills CLI, 커밋 eceaaca**

- 파일 281개, 용량 10MB, 설치 1.98초
- 주 스킬 SKILL.md 243줄
- 스타일 80개, 팔레트 194개, UX 지침 141개

**npm `uipro init` 2.15.0**

- 파일 172개, 용량 4.5MB
- 주 스킬 SKILL.md 739줄
- README에 적힌 `--dry-run` 옵션 미구현
- 선택 가능 에이전트 19개 및 `all`로 README 26개보다 적음

npm 패키지에 설치 라이프사이클 스크립트는 없으며 CLI와 검색 스크립트 모두 자체 텔레메트리 코드가 없습니다.

### 검증 결과

**된 것**

- 구체적인 `--domain ux` 검색과 우선순위 표가 명암비, 포커스, 정렬 속성 등 접근성 보강으로 이어졌습니다.
- 스타일 이름과 범위를 지정한 retheme 과제는 구조 변경이나 가로 넘침 없이 토큰 교체만으로 완료됐습니다.
- 두 세션 모두 화면 성격에 맞지 않는 생성기 추천을 근거와 함께 배제했습니다.
- 외부 글꼴 요청은 두 결과물 모두 0건이었습니다.

**안 된 것과 아쉬운 점**

- `--design-system` 생성기가 관리자 화면 질의 4회 모두 랜딩 페이지 패턴을 반환했습니다.
- 한국어 검색은 0건이며 기본 추천 글꼴 대부분에 한글 글리프가 없습니다.
- 범위를 열어 둔 요청에서는 UX 지침이 기능 추가로 번져 diff가 가장 커졌고 390px 가로 넘침도 발생했습니다.
- Impeccable 정적 탐지기는 두 결과 모두 0건을 반환해 품질 차이를 가리지 못했습니다.

### 적합한 상황

**적합한 경우**

- 목표 스타일을 지정해 기존 화면을 디자인 토큰 체계로 전환할 때
- UI 리뷰에서 명암비나 확인 모달 같은 지적의 규칙 근거를 `--domain ux`로 찾을 때
- 신규 랜딩 페이지 시안의 색상과 대비 후보를 `--preview`로 빠르게 뽑을 때

**맞지 않는 경우**

- 범위 제한 없이 보기 좋게 만들어 달라는 한 줄 요청만 전달하려는 경우
- 영문 번역 없이 한국어 키워드로 직접 검색하려는 경우
- 브라우저 폭별 렌더링 검증 없이 결과물을 바로 배포하려는 경우

### 활용 시나리오

- **목표 스타일을 지정해 기존 앱의 하드코딩 CSS를 토큰으로 교체할 때** [직접 확인]: 구조와 로직 변경 금지 조건과 `Data-Dense Dashboard` 스타일 이름을 함께 주어 팔레트와 간격을 깔끔하게 옮겼습니다. 완료 후 390px 렌더링 확인이 필요합니다.
- **UI 코드 리뷰 지적에 Do/Don't 기준과 심각도 근거를 붙일 때** [직접 확인]: 짧은 영문 키워드로 `--domain ux`를 조회해 표 넘침과 파괴적 동작 확인 지침을 바로 인용할 수 있습니다.
- **신규 마케팅 및 랜딩 페이지의 초기 시안 방향을 고를 때** [아이디어]: `--preview`로 명암비가 계산된 색상표를 뽑아 고른 뒤 `--persist`로 `MASTER.md`에 고정할 수 있습니다(이번 실험에서는 관리자 화면만 검증).
- **절제 지침 스킬 및 브라우저 검증 도구와 역할을 나눌 때** [아이디어]: 접근성 규칙 근거는 이 스킬에, 기능 절제는 frontend-design에, 레이아웃 검증은 headless 브라우저에 분담하는 조합을 적용할 수 있습니다.

### 설치 전 확인 사항

- [중간] 보조 `design` 스킬의 생성 스크립트는 `~/.claude/.env` 등에서 `GEMINI_API_KEY` 등 외부 키를 탐색해 프롬프트를 외부 API로 전송합니다(키 미보유로 미실행).
- [중간] `uipro update` 명령은 새 릴리스가 있으면 사용자 확인 없이 `npm install -g` 전역 설치를 실행합니다.
- [중간] `stack/` 예시의 `.claude/settings.json`은 버전 고정이 없는 MCP 서버 3개를 승인 없이 자동 활성화합니다.
- [낮음] 생성기 출력에 포함된 Google Fonts `@import` 구문을 그대로 복사하면 외부 네트워크 요청이 발생합니다.

### 시작 명령

skills CLI로 프로젝트 로컬에 주 스킬 하나만 선택 설치해 컨텍스트와 용량 부담을 줄이는 구성을 권합니다.

```
npx skills add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill ui-ux-pro-max
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "data table" --domain ux
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "Data-Dense Dashboard" --domain style
```

## 세 줄 요약

- 핵심 구성은 CSV 데이터와 표준 라이브러리 기반 Python BM25 검색 스크립트입니다. 스타일 80개, 제품별 팔레트 194개, 글꼴 조합 74개, UX 지침 141개를 로컬에서 오프라인으로 조회하며 단일 질의로 패턴, 스타일, 색상, 글꼴, 체크리스트를 묶는 디자인 시스템 생성기를 내세웁니다. 설치 CLI와 검색 스크립트에 자체 텔레메트리는 없습니다.
- 공통 React 주문 조회 화면에 막연히 관리자용으로 보기 좋게 다듬어 달라고 요청하자 에이전트는 14회 검색 뒤 부적합한 생성기 추천(어두운 IoT 팔레트, 랜딩 구조, 한글 없는 Fira 글꼴)을 버리고 접근성 규칙만 반영했습니다. 그 결과 기능 추가로 변경량이 +517줄까지 커졌고 390px 폭에서 681px 가로 넘침도 재현됐습니다. 반면 스타일 이름을 Data-Dense Dashboard로 지정하고 구조 유지를 지시하자 기존 동작을 건드리지 않고 팔레트와 간격 토큰만 교체해 넘침 없이 완료했습니다.
- 명암비, 터치 영역, 표 반응형 처리 같은 규칙 근거를 조회하거나 지정한 스타일로 토큰을 정리할 때 적합합니다. 범위 제한 없이 맡기면 기능 추가로 이어지기 쉽고 한국어 질의는 0건이므로 영어로 검색해야 합니다.

코딩 에이전트에 화면을 보기 좋게 다듬어 달라고만 요청하면 회색 배경, 둥근 흰 카드, 색상 점 배지, 알약형 필터로 결과가 비슷해집니다. 앞선 글들에서 동일 주문 조회 화면으로 비교했을 때 스킬 없는 세션은 부가 기능을 대거 추가했고 Anthropic의 frontend-design 세션은 기능 추가를 절제한 채 핵심 강조만 더했습니다.

2026-12-04 기준 GitHub 스타 158,226개를 기록한 UI UX Pro Max는 추상적인 미감 지침 대신 스타일, 색상, 글꼴, UX 규칙을 데이터베이스화해 검색 근거를 제공한다는 점에서 접근 방식이 다릅니다.

먼저 검색 스크립트를 직접 실행해 반환 데이터를 확인한 뒤, 동일 모델의 새 하위 세션에 스킬을 장착해 자유 개선 프롬프트와 스타일 지정 테마 교체 프롬프트 두 가지를 각각 실행해 비교했습니다.

## 36개 CSV 표와 로컬 BM25 검색 스크립트 구조

주 스킬 경로인 `.claude/skills/ui-ux-pro-max/`에는 17,960바이트(243줄) 분량의 SKILL.md와 공통 CSV 13개, 스택별 CSV 23개가 들어 있습니다. 활성 51개를 포함한 스타일 80개, 제품 유형 및 팔레트 194개, 글꼴 조합 74개, UX 지침 141개, 차트 25종, 랜딩 구조 34개, Google Fonts 1,934개, 아이콘 105개 데이터를 외부 패키지 없이 표준 라이브러리만 쓰는 `scripts/search.py`가 BM25로 조회합니다.

전면에 내세우는 `--design-system` 옵션은 질의 하나로 제품 유형, 스타일, 색상, 랜딩 구조, 글꼴을 함께 찾아 `ui-reasoning.csv` 규칙으로 조합한 뒤 패턴, 스타일, 색상 16개, 글꼴 조합, 효과, 금기 항목, 납품 체크리스트를 한 장으로 출력합니다. `--persist`는 결과를 `design-system/<프로젝트>/MASTER.md`에 저장하고, `--preview`는 정적 HTML 미리보기를, `--tokens css|dtcg`는 CSS 변수 및 W3C 토큰 JSON을 생성하며 `--density`, `--variance`, `--motion`(1~10)으로 밀도와 모션 강도를 조절합니다.

SKILL.md는 신규 페이지나 전반적 방향 설정에는 `--design-system`을, 개별 문제는 단일 `--domain`과 `--stack`을 2~5개 영문 단어로 검색하도록 안내합니다. 결과가 없거나 맞지 않으면 1회만 재검색하고 그래도 없으면 데이터베이스 매칭 실패를 명시하도록 지시하며, 규칙 우선순위는 접근성, 터치 및 상호작용, 성능, 스타일, 레이아웃 및 반응형 순입니다. 세부 지침은 27,369바이트인 `references/quick-reference.md`와 10,909바이트인 `pro-rules.md`로 분리돼 있습니다.

*[그림] search.py "internal operations dashboard" --design-system --density 8 --preview가 생성한 미리보기 HTML입니다. 색상별 명암비와 AA/AAA 통과 여부가 함께 표시됩니다.*

저장소에는 주 스킬 외에 프런트매터 `author`가 모두 `claudekit`으로 표기된 보조 스킬 6개가 함께 포함돼 있습니다.

| 스킬 | SKILL.md | 파일 | 역할 및 주요 구성 |
| --- | --- | --- | --- |
| `ui-ux-pro-max` | 17,960바이트 | 87개, 3.8MB | CSV 기반 검색과 디자인 시스템 생성 |
| `ui-styling` | 10,945바이트 | 98개, 5.8MB | shadcn/ui 및 Tailwind 화면 구성과 캔버스 포스터 제작, `canvas-fonts/`에 5.5MB 분량 TTF 글꼴 54개와 Apache 2.0 `LICENSE.txt` 포함 |
| `design-system` | 7,458바이트 | 29개 | 원시, 의미, 컴포넌트 3단계 토큰 체계와 CSS 변수 및 슬라이드 생성 |
| `design` | 14,850바이트 | 41개 | Gemini, Atlas Cloud, MuAPI, UberLLM 연동 로고와 CI 패키지, 아이콘, 배너 생성, 이미지 생성 시 API 키 필요 |
| `brand` | 3,926바이트 | 18개 | 브랜드 보이스와 메시지 구조 및 브랜드 색상의 토큰 변환 스크립트 |
| `banner-design` | 7,071바이트 | 2개 | 소셜, 광고, 히어로 배너 아트 디렉션 |
| `slides` | 1,720바이트 | 6개 | Chart.js 기반 HTML 발표 자료 생성 |

일곱 스킬의 설명 합계는 2,684바이트로 전체 설치 시 매 세션 컨텍스트에 상시 적재됩니다. 저장소의 `stack/` 폴더에는 지식을 맡는 이 스킬과 취향을 맡는 Anthropic frontend-design, 시각 검증을 맡는 Playwright 및 Chrome DevTools MCP를 함께 묶은 Claude Code 설정 예시가 들어 있어 정적 데이터만으로는 시각 검증을 대체할 수 없음을 전제하고 있습니다.

## Apple M5 Pro 격리 설치 및 검색, 세션 검증

Apple M5 Pro(Node 22.23.3, Python 3.14.7) 환경에서 커밋 eceaaca(31MB)를 `repos/ui-ux-pro-max`에 클론하고 실습은 `work/ui-ux-pro-max` 내부에서 포트 5241~5243만 사용해 진행했습니다. 전역 에이전트 설정을 바꾸는 `/plugin install` 플러그인 등록과 전역 설치는 실행하지 않았습니다.

### 설치 경로 비교: npm CLI(2.15.0)보다 앞선 GitHub 최신 커밋

README가 안내하는 네 가지 설치 경로는 Claude Code 플러그인 마켓, GitHub CLI의 `gh skill install`, 공식 권장 표기가 붙은 `npm install -g ui-ux-pro-max-cli` 기반 `uipro init --ai claude`, 그리고 저장소를 읽는 skills CLI입니다. 임시 HOME에서 공통 예제 복사본에는 skills CLI로, 빈 폴더에는 npm CLI를 `npx`로 각각 로컬 폴더에 설치해 비교했습니다.

```
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill '*' -y
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude      # 빈 폴더에서, 같은 가짜 HOME
```

*실행 결과*

```
◇  Installed 7 skills ─────────────────╮
│  ✓ banner-design (copied)            │
│    → ./.claude/skills/banner-design  │
…
│  ✓ ui-ux-pro-max (copied)            │
│    → ./.claude/skills/ui-ux-pro-max  │
└  Done!  Review skills before use; they run with full agent permissions.

UI/UX Pro Max Installer
info Installing for: Claude Code (.claude/skills/)
✔ Generated from templates!
info Installed folders:
  + .claude
```

양쪽 모두 `.claude/skills/`에 일곱 스킬을 생성했으나 수록 내용이 달랐습니다. skills CLI는 최신 커밋 기준으로 파일 281개(10MB)를 1.98초에 복사했습니다. 반면 저장소의 `skill.json` 버전과 같은 2026-08-13 배포판 npm 2.15.0 패키지는 그 뒤 커밋이 반영되지 않아 파일 172개(4.5MB)에 그쳤고 주 스킬 SKILL.md도 구버전인 739줄(79 styles, 192 palettes, 119 UX guidelines)이었습니다. npm 판에는 README에 안내된 `--dry-run` 옵션이 없어 `error: unknown option '--dry-run'` 오류가 났고 선택 가능한 에이전트도 19개와 `all`로 README의 26개보다 적었습니다.

|  | skills CLI, 커밋 eceaaca | npm `uipro init` 2.15.0 |
| --- | --- | --- |
| 파일 및 용량 | 281개 / 10MB | 172개 / 4.5MB |
| 주 스킬 SKILL.md | 243줄, 참고 문서 온디맨드 분리 | 739줄, 빠른 참조 본문 내장 |
| `ux-guidelines.csv` 줄 수 | 142줄, 헤더 포함 | 120 |
| `ui-styling` 파일 | 98개, 캔버스 글꼴 포함 | 16개 |

npm 패키지 코드 감사 결과 `preinstall`이나 `postinstall` 스크립트는 없었고 `init`은 내장 템플릿만 복사해 네트워크를 쓰지 않습니다. `api.github.com` 호출은 `versions`와 `update`에만 있으나 `uipro update`는 새 버전 감지 시 확인 없이 `npm install -g ui-ux-pro-max-cli@<버전>`을 실행합니다. 자체 텔레메트리는 없었습니다.

### 검색 스크립트 직접 검증: 한국어 0건, 생성기는 랜딩 패턴 고정

에이전트 투입 전에 `scripts/search.py`에 관리자 표 화면 질의를 직접 실행해 봤습니다.

```
python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "관리자 대시보드, 표 중심"
```

*실행 결과*

```
## UI Pro Max Search Results
**Domain:** style (auto-detected) | **Query:** 관리자 대시보드, 표 중심
**Source:** styles.csv | **Found:** 0 results

No matches. This is not a match with an empty value -- the query did not hit the database. Retry with broader/different keywords before falling back to general defaults, and say explicitly that no database match was found if you do fall back.
```

한국어 질의 결과는 0건이었습니다. CSV와 `core.py`에는 `ux-guidelines.csv` 예시 한 곳 외에 한글이 거의 없고 한국어 별칭도 없으며, 중국어와 일본어 별칭인 `管理后台`, `管理画面`과 아랍어 별칭만 등록돼 있습니다. 글꼴 표에만 Korean Modern(Noto Sans KR) 한 줄이 들어 있습니다.

영문 질의로 전환해 `--design-system` 출력을 확인했습니다.

```
python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "admin dashboard data table" --design-system -p "Order Admin"
```

*실행 결과*

```
├─── PATTERN ───────────────────────────────────────────────
│  Name: Real-Time / Operations Landing
│     CTA: Primary CTA in nav + After metrics
│     Sections:
│       1. Hero (product + live preview or status)
│       2. Key metrics/indicators
│       3. How it works
│       4. CTA (Start trial / Contact)
├─── STYLE ─────────────────────────────────────────────────
│  Name: Glassmorphism
…
├─── COLORS ────────────────────────────────────────────────
│     Primary:           #1E293B    (--color-primary)
│     Accent/CTA:        #22C55E    (--color-accent)
│     Background:        #0F172A    (--color-background)
…
│     Notes: Dark tech + status green
├─── TYPOGRAPHY ────────────────────────────────────────────
│  Fira Code / Fira Sans
│     Best For: Dashboards, analytics, data visualization, admin panels
│     CSS Import: @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wgh...
├─── KEY EFFECTS ───────────────────────────────────────────
│     Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2), light
│     reflection, Z-depth
├─── AVOID ─────────────────────────────────────────────────
│     Slow updates + No automation
```

주문 관리 표 화면 질의임에도 유리 효과(Glassmorphism), 어두운 남색 배경, 히어로에서 체험 신청으로 이어지는 랜딩 페이지 패턴이 반환됐고 같은 질의로 `--preview`를 생성하면 Smart Home/IoT Dashboard 부제가 붙습니다. 제품 분류 표에서 admin dashboard의 1위 매칭이 스마트홈 및 IoT 대시보드로 잡혀 OLED 다크 추천값이 그대로 연결된 결과입니다.

영문 질의어를 네 차례 바꿔 봐도 패턴 왜곡은 동일했습니다.

| 질의 | 패턴 | 스타일 | 바탕 | 글꼴 |
| --- | --- | --- | --- | --- |
| `admin dashboard data table` | Real-Time / Operations Landing | Glassmorphism | #0F172A | Fira Code / Fira Sans |
| `order management admin panel` | Real-Time / Operations Landing | Glassmorphism | #0F172A | Fira Code / Fira Sans |
| `internal operations dashboard` | Hero + Features + CTA | Minimalism & Swiss Style | #F8FAFC | Fira Code / Fira Sans |
| `ecommerce order admin back office` | Feature-Rich Showcase | Vibrant & Block-based | #ECFDF5 | Rubik / Nunito Sans |

네 번 모두 패턴 항목에 랜딩 페이지 구조가 출력됐는데, `design_system.py`가 항상 랜딩 패턴 표에서 하나를 선택하고 매칭이 없으면 기본값인 Hero + Features + CTA를 넣도록 작성돼 있기 때문입니다. 추천 글꼴도 대부분 한글 글리프가 없는 Fira Code와 Fira Sans였고 출력마다 외부 Google Fonts `@import` 구문이 포함됐습니다.

반면 단일 주제를 좁혀 묻는 `--domain` 검색은 정확했습니다. `"data table sort filter" --domain ux`는 1위로 모바일 표 넘침 대응 지침(Table Handling)을 반환했고 `"confirm destructive action" --domain ux`는 확인 모달 지침(Confirmation Dialogs)을 반환했습니다. 다만 `"table" --stack react`는 0건(`Closest known terms: stable, tab`)이었고 `"table list key filter" --stack react`에서도 일반 React 규칙만 반환됐습니다.

### 과제 1: 자유 개선 요청 시 부적합 추천은 배제했으나 변경량 최대

Claude Opus 5.5 하위 세션에 작업 제약(폴더 외부 접근 금지, 브라우저 및 개발 서버 금지, `npx vite build` 검증, 프로젝트 내부 스킬만 사용), 설치된 7개 스킬 이름과 설명, 앞선 실험과 동일한 관리자 화면 개선 요청을 전달했습니다.

```
Request:
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션은 `ui-ux-pro-max`만 골라 SKILL.md를 읽고 지침대로 `"admin order management dashboard internal" --density 8 --variance 2 --motion 2`로 `--design-system`을 1회 실행한 뒤 `--domain ux`, `--domain product`, `--domain color`, `--stack react`로 총 14회 검색하고 `quick-reference.md`와 `pro-rules.md` 전문도 읽었습니다(문서 약 57KB, 검색 출력 약 28KB).

세션 최종 응답에는 추천안 배제 사유가 다음과 같이 명시됐습니다.

> `ui-ux-pro-max` 스킬로 검색했지만 디자인 시스템 추천은 이 화면과 맞지 않아 쓰지 않았습니다. 어두운 IoT 색상표, 랜딩 페이지 구성, 한글이 없는 Fira 폰트였습니다. 업종(product) 검색도 다시 해 봤지만 맞는 결과가 없었습니다. 그래서 색과 폰트는 기존 파란색과 한글 폰트를 유지했고, 스킬의 기본 규칙만 적용했습니다. 글자 대비 4.5:1 이상, 색만으로 의미 전달 금지, 취소 전 확인, 결과 없음 안내, 정렬 상태 표시, 동작 줄이기 설정 반영이 그것입니다.

사전 점검에서 확인했던 IoT 매칭과 랜딩 패턴, Fira 폰트 문제를 에이전트도 동일하게 판별하고 SKILL.md의 검증 및 폴백 지침에 따라 기본 접근성 규칙만 채택했습니다.

*[그림] 동일 요청을 수행한 세 세션과 원본의 1280px 비교 캡처입니다. ui-ux-pro-max 결과는 동일 스크립트 ab\_check.py로 포트 5242에서 촬영했습니다.*

시각적 레이아웃은 스킬 없는 세션과 유사하게 회색 배경, 흰 패널, 상태 배지, 건수 필터 카드 5개, 주문번호 검색, 정렬, 취소 확인 모달이 추가됐습니다. 무스킬 세션이 금액을 `32,000원`으로 바꾸고 주문번호를 고정폭 글꼴로 변경한 것과 달리 이 세션은 기존 `₩32,000` 표기와 기본 글꼴을 유지했습니다. 확인 모달 초기 포커스와 Esc 닫기 후 포커스 복귀, 입력칸 테두리 명암비 1.65:1에서 3.33:1로 강화, 정렬 헤더 `aria-sort`, 모션 축소 미디어 쿼리 등 접근성 세부 구현도 충실했습니다.

|  | 스킬 없음 | frontend-design | ui-ux-pro-max |
| --- | --- | --- | --- |
| 추가 / 삭제 줄 | +322 / −39 | +187 / −36 | +517 / −46 |
| 추가 코드 줄, 빈 줄과 주석 제외 | 282 | 167 | 452 |
| 변경 파일 및 신규 파일 | 4(2) | 2(0) | 5(3) |
| 새 의존성 | 0 | 0 | 0 |
| 빌드 CSS / JS | 5.70 / 226.71 kB | 3.43 / 223.86 kB | 8.59 / 227.89 kB |
| 소요 시간 / 도구 호출 | 287.7초 / 13회 | 175.8초 / 11회 | 428.8초 / 22회 |
| 하위 세션 토큰 | 77,096 | 66,827 | 131,086 |
| 확인 창 | 있음 | 없음 | 있음 |
| 외부 글꼴 및 CDN 요청 | 0 | 0 | 0 |
| 390px 페이지 폭 | 573px | 684px | 681px |
| Impeccable 탐지, 1280 및 390px | 0건 | 0건 | 0건 |

기준선 두 세션에 포함됐던 `node_modules` 재설치 시간인 무스킬 17.3초와 frontend-design 22.4초를 제외하더라도 각 1회 실행 기준 ui-ux-pro-max 세션의 소요 시간과 토큰 사용량이 가장 컸습니다.

SKILL.md에 무관한 변경 금지 문구(does not authorize unrelated changes)가 있음에도 검색된 UX 지침의 확인 모달, 빈 상태 안내, 정렬 표시가 모두 기능 구현으로 이어지면서 코드가 크게 늘었습니다. 대신 변경한 동작 목록을 응답 말미에 별도 확인 요청 항목으로 정리해 알렸습니다.

### 390px 뷰포트에서 재현된 681px 가로 넘침

390px 폭에서 확인한 결과 페이지 전체가 681px로 넓어졌습니다. 표를 `overflow-x: auto` 컨테이너로 감쌌지만 빈 헤더 셀의 스크린리더 텍스트(`span.sr-only "작업"`, `position: absolute`)가 위치 기준점 부재로 우측 681px 지점에 배치됐기 때문이며 `.table-wrap{position:relative}` 한 줄로 해결됩니다.

```
uv run --with playwright==1.63.0 python -I fixcheck.py http://127.0.0.1:5242/ uupm
uv run --with playwright==1.63.0 python -I abspos_uupm.py http://127.0.0.1:5242/ uupm
```

*실행 결과*

```
uupm | scrollWidth before=681 after .table-wrap{position:relative}=390
uupm | h2.sr-only "상태별 주문 수" right=16
uupm | h2.sr-only "주문 목록" right=17
uupm | span.sr-only "작업" right=681
uupm | dialog.dialog "" right=0
```

스킬 우선순위 표와 UX 지침에 가로 스크롤 방지와 표 반응형 처리가 명시돼 있어도 브라우저 렌더링 확인 없이는 CSS 코드만으로 이 결함을 잡아내지 못했습니다. 저장소의 `stack/` 예시가 브라우저 MCP를 별도로 결합하는 이유와 같습니다.

### 과제 2: 스타일 이름을 지정한 retheme 프롬프트 결과

컴포넌트 구조와 동작 및 비즈니스 로직은 유지한 채 의미 토큰으로 스타일만 교체하라는 README 예시 프롬프트에서 목표 스타일을 `Minimalism & Swiss Style` 대신 `Data-Dense Dashboard`로 지정해 새 하위 세션에 전달했습니다.

```
Use the ui-ux-pro-max skill to retheme my existing React app.
Target style: Data-Dense Dashboard.
First inspect the framework and styling-library versions, routes, components,
styles, and existing theme tokens. Keep the current component structure,
behavior, and business logic.
…
Verify contrast, keyboard focus, responsive layouts, and all supported light/dark
modes. Summarize changed files and any remaining hard-coded styles.
```

첫 `--design-system` 호출이 다시 Glassmorphism을 반환하자 세션은 질의를 `"data-dense dashboard admin data table"`로 좁혀 주색 `#1E40AF`, 배경 `#F8FAFC`, 2~32px 간격 단계를 확보해 적용하고 Enterprise Gateway 랜딩 패턴은 무시했습니다. 글꼴은 `"korean dashboard sans" --domain typography`로 찾은 Noto Sans KR을 기존 시스템 글꼴 뒤에 폴백으로만 추가해 외부 다운로드를 막았고, 명암비 4.41:1인 빨간색 `#DC2626`도 기준 충족을 위해 더 진한 값으로 조정했습니다. 총 13회 검색 중 React 스택 검색 2회는 모두 0건이었습니다.

*[그림] README retheme 프롬프트 실행 결과(1280px, 포트 5243)입니다. 구조와 기능은 원본 그대로 두고 색상, 간격, 테두리만 교체됐습니다.*

자유 과제와 달리 `App.jsx`는 스크롤 래퍼 추가와 금액 헤더 정렬 외에는 건드리지 않아 +23/−21줄에 그쳤고, `styles.css`의 `:root` 토큰 정의를 중심으로 전체 +277/−39줄, 순수 코드 237줄, 신규 의존성 0개, 빌드 CSS 6.18 kB로 마무리됐습니다. `ab_check.py` 검증에서 검색과 취소 동작이 원본과 동일했고 390px 뷰포트에서도 문서 폭 390px을 유지하며 표 내부만 스크롤됐으며 원본의 `.orders td`와 `.num` 금액 정렬 충돌도 수정됐습니다. 소요 시간은 394.2초, 도구 호출 26회, 토큰은 117,286개였습니다.

*[그림] 390px 전체 페이지 상단 비교입니다. 왼쪽 자유 과제는 681px로 넘쳤고 오른쪽 retheme 과제는 표 상자 안에서만 가로 스크롤됩니다.*

응답에서 36px로 보고한 행 높이는 브라우저 실측 시 45px(원본은 버튼 유무에 따라 52px 및 40px)이었으나 모든 행 높이가 균일해졌고, 빈 헤더 셀이나 취소 버튼 고유 라벨 부재 같은 마크업 변경 사항은 요청 범위를 지키기 위해 수정하지 않고 후속 항목으로만 기록했습니다.

### 정적 탐지기와 외부 네트워크 요청 확인

[Impeccable](2026-12-01-impeccable.html) 탐지기(4.12.1)를 두 결과물의 1280px 및 390px 화면에 실행한 결과 모두 0건이었습니다(생성기 미리보기 HTML에 실행하면 `kicker-above-heading` 등 5건 검출). 에이전트가 Google Fonts `@import`를 제외해 두 결과물 모두 외부 요청이 0건이었습니다.

## 기존 위키 내 디자인 스킬 및 린트 도구와의 비교

[frontend-design](2026-12-04-anthropic-skills.html)이 짧은 지침 한 장으로 강조 절제와 최소 변경을 유도한다면, UI UX Pro Max는 방대한 세부 지침을 제공해 열린 요청에서는 기능 추가로 이어지기 쉽습니다. 저장소의 `stack/` 예시가 두 스킬의 병행을 제안하는 배경과도 맞닿아 있습니다(병행 실행은 미검증).

[Impeccable](2026-12-01-impeccable.html)과 [Hallmark](2026-12-01-hallmark.html)가 생성 결과물을 기계적으로 검사하는 렌더 린트를 갖춘 것과 달리 UI UX Pro Max에는 사후 검사 도구가 없으며 사전 선택용 참조 표만 제공합니다. 한국어 별칭 부재와 라틴 전용 추천 글꼴 비중이 높은 한계는 Hallmark와 동일했습니다.

## 장단점과 설치 전 주의사항

### 좋았던 점

- 표준 라이브러리 Python 스크립트로 오프라인 동작하며 매칭 실패 시 명시적 폴백을 지시해 부적합한 추천이 억지로 적용되지 않았습니다.
- 구체적인 `--domain ux` 검색과 우선순위 표 덕분에 테두리 명암비, 모달 포커스 복귀, `aria-sort`, 모션 축소 대응이 세 세션 중 가장 촘촘하게 반영됐습니다.
- 스타일 이름과 구조 유지 조건을 함께 주었을 때 팔레트와 간격 데이터를 토큰으로 깔끔하게 이식하고 명암비 미달 색상까지 보정했습니다.
- `--preview`와 `--tokens css`로 명암비가 계산된 색상 시안과 CSS 변수를 수 초 안에 뽑아볼 수 있습니다.

### 아쉬웠던 점

- `--design-system` 생성기가 랜딩 페이지 중심이어서 관리자 화면 질의 4회 모두 랜딩 패턴을 반환하고 admin dashboard를 IoT 다크 테마로 연결했습니다.
- 한국어 검색어가 0건이고 추천 글꼴 대부분에 한글이 없으며 기본 출력에 외부 Google Fonts `@import`가 붙습니다.
- 범위를 열어 둔 요청에서는 UX 지침이 기능 추가로 번져 +517줄(신규 파일 3개)로 커졌고 390px 가로 넘침도 막지 못했습니다.
- npm CLI(2.15.0) 배포판이 저장소 최신 커밋보다 뒤처져 있고 `--dry-run`이 빠져 있으며 검색 실행 시 스킬 폴더 안에 `scripts/__pycache__/`가 생겨 `git status`에 노출됩니다.
- 전체 설치 시 화면 작업에 쓰이지 않는 보조 스킬 6개까지 총 10MB와 2,684바이트 설명이 함께 들어옵니다.

> **주의: 설치 전 보안 및 설정 주의사항**
>
> 보조 `design` 스킬의 로고 및 아이콘 생성 스크립트는 스킬 폴더의 `.env`, `~/.claude/skills/.env`, `~/.claude/.env`에서 `GEMINI_API_KEY`, `ATLASCLOUD_API_KEY`, `MUAPI_API_KEY`, `UBERLLM_API_KEY`를 읽어 Google Gemini, `api.atlascloud.ai`, `api.muapi.ai`, `api.uberllm.dev`로 전송합니다(미실행). `uipro update`는 확인 없이 `npm install -g`를 실행하며, `stack/` 예시의 `.claude/settings.json`은 `"enableAllProjectMcpServers": true`로 `.mcp.json`에 적힌 버전 고정 없는 `@playwright/mcp@latest`, `chrome-devtools-mcp@latest`, `shadcn@latest` 세 MCP 서버를 자동 활성화합니다.

## 활용 시나리오

### 목표 스타일을 지정한 화면 토큰 전환 (직접 실행)

구조와 비즈니스 로직 유지 조건과 목표 스타일 이름 하나를 지정하면 현대화 작업 후 to-be 화면의 하드코딩 색상을 토큰 체계로 정리할 때 유용합니다. 완료 후 390px 폭 렌더링 확인을 함께 수행해야 합니다.

### UI 리뷰 지적 사항의 규칙 근거 조회 (직접 실행)

모바일 표 넘침이나 파괴적 동작 확인 누락을 지적할 때 짧은 영문 키워드로 `--domain ux`를 조회해 Do/Don't 기준과 심각도를 근거로 덧붙일 수 있습니다.

### 신규 마케팅 및 랜딩 페이지 시안 탐색 (아이디어)

랜딩 페이지 제작 시에는 `--preview`로 후보 팔레트를 비교해 고른 뒤 `--persist`로 MASTER.md에 고정해 에이전트에 전달하는 흐름이 맞습니다.

### 디자인 절제 스킬 및 렌더 검증 도구와의 분담 (아이디어)

세부 UX 근거는 UI UX Pro Max에, 기능 절제는 frontend-design에, 사후 레이아웃 검증은 headless 브라우저에 나누어 맡기는 구성을 검토할 수 있으며 저장소의 `stack/` 예시도 유사한 구성을 제안합니다.

## 결론: 주 스킬만 선택 설치해 도메인 규칙 조회와 지정 테마 이식에 활용

관리자 표 화면 검증에서 전체 디자인 시스템 자동 추천은 맞지 않아 배제됐고, 실질적인 효과는 좁은 `--domain ux` 규칙 조회와 스타일 이름을 지정한 토큰 교체에서 나타났습니다. 막연한 디자인 일임보다 방향을 정한 뒤 수치와 규칙 근거를 뽑는 용도에 맞으며 skills CLI로 주 스킬 하나만 프로젝트 로컬에 선택 설치하기를 권합니다.

```
npx skills add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill ui-ux-pro-max
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "data table" --domain ux
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "Data-Dense Dashboard" --domain style
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(headless Chromium) |
| 설치 및 실행 소요 시간 | skills CLI 설치 1.98초, 단일 검색 0.08초, 하위 세션 자유 과제 428.8초 및 retheme 과제 394.2초 |
| 라이선스 및 스타 | MIT 및 ui-styling 폴더 내 Apache 2.0 LICENSE.txt, 스타 158,226개, 포크 16,664개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/ui-ux-pro-max` (31MB) |
| 폴더 외부 잔여 파일 | 없음, npm 및 skills CLI 캐시는 임시 HOME인 `work/ui-ux-pro-max/home` 18MB에 격리했고 uv 캐시는 `~/.cache/uv` 사용 |

```
# 읽기
git clone --depth 1 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill repos/ui-ux-pro-max
npm view ui-ux-pro-max-cli version scripts       # 2.15.0, 설치 스크립트 없음
# 설치(예제 복사본, 가짜 HOME, DISABLE_TELEMETRY=1 DO_NOT_TRACK=1)
npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --list
npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill '*' -y
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude --dry-run   # error: unknown option '--dry-run'
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude             # 빈 폴더 cli-try
# 검색
python3 -I search.py "관리자 대시보드, 표 중심"                      # 0 results
python3 -I search.py "admin dashboard data table" --design-system -p "Order Admin"
python3 -I search.py "<질의 3개>" --design-system -f markdown
python3 -I search.py "internal operations dashboard" --design-system --density 8 --motion 3 --variance 4 -f markdown
python3 -I search.py "<질의>" --design-system --preview --output-dir ds-out/...
python3 -I search.py "internal operations dashboard" --design-system --density 8 --persist --tokens css --output-dir ds-out/ops
python3 -I search.py "<질의>" --domain style|ux|typography|product|chart / --stack react
# 하위 세션 2개(Agent 도구, general-purpose, 같은 모델): logs/30-prompt-uupm.txt, logs/50-prompt-retheme.txt
# 확인(포트 5241 원본, 5242 자유 과제, 5243 retheme; vite preview --host 127.0.0.1)
python3 -I diffstat.py app-uupm HEAD~1 HEAD
uv run --with playwright==1.63.0 python -I ab_check.py|ab_check_uupm.py <url> <label> shots
uv run --with playwright==1.63.0 python -I overflow.py|fixcheck.py|abspos_uupm.py|ext_check.py|uupm_behave.py|rowh.py <url> <label>
scripts/imp.sh detect <url> [--viewport 390x844] --json      # Impeccable 4.12.1, 가짜 HOME
# 정리: 서버 3개 종료, 포트 5241~5249 비어 있음 확인
```

검증에 사용한 `ab_check_uupm.py`는 기준선 `ab_check.py`에서 검색칸 라벨인 고객명 또는 주문번호와 첫 셀 `<th scope="row">` 마크업만 허용하도록 조정한 동일 검증 스크립트입니다.
