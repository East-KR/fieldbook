---
name: 2026-12-04-vercel-agent-skills
description: "원문 글: Vercel 공식 에이전트 스킬 9종, 마크업 세부 리뷰 정확도와 레이아웃 한계 검증. vercel-labs/agent-skills는 React 성능 규칙 70개와 웹 인터페이스 가이드라인 104줄, 컴포지션, 뷰 트랜지션, React Native 규칙 및 Vercel 배포 최적화 도구를 묶은 공식 에이전트 스킬 저장소입니다."
metadata:
  type: "article"
  title: "Vercel 공식 에이전트 스킬 9종, 마크업 세부 리뷰 정확도와 레이아웃 한계 검증"
  date: "2026-12-04"
  repo: "vercel-labs/agent-skills"
  tags: ["AI×FE", "에이전트 스킬", "접근성", "디자인 QA", "코드 리뷰", "성능"]
  reading_minutes: 27
  byline: "github.com/vercel-labs/agent-skills 읽는 데 27분 커밋 5a37a63 (2026-11-20)"
  human_page: "../../site/2026-12-04-vercel-agent-skills.html"
---

# Vercel 공식 에이전트 스킬 9종, 마크업 세부 리뷰 정확도와 레이아웃 한계 검증

vercel-labs/agent-skills는 React 성능 규칙 70개와 웹 인터페이스 가이드라인 104줄, 컴포지션, 뷰 트랜지션, React Native 규칙 및 Vercel 배포 최적화 도구를 묶은 공식 에이전트 스킬 저장소입니다.

## 요약

Vercel이 공개한 에이전트 스킬 9개 모음입니다. 가이드라인 리뷰는 코드만으로 판별 가능한 세부 문제를 높은 정확도로 짚어 냈지만, 모바일 390px 폭에서 페이지가 옆으로 밀리는 가로 넘침은 세 벌 모두 놓쳤습니다(세션당 1회 실행).

**판정: 조건부로 추천합니다** `web-design-guidelines`와 `vercel-react-best-practices` 두 개만 골라 설치하면 PR 전 세부 점검과 성능 리뷰 기준표로 유용합니다. 다만 레이아웃 넘침은 브라우저 렌더링으로 따로 확인해야 하며, 토큰 조회와 공개 임시 배포를 포함하는 배포 스킬 3종은 내용을 직접 검토한 뒤 필요한 경우에만 설치해야 합니다.

### 규칙 문서형 스킬의 동작 순서

1. **스킬 목록에서 선택**: 에이전트가 요청 성격에 맞는 스킬의 SKILL.md를 먼저 읽습니다.
2. **규칙 문서 참조**: 웹 가이드라인은 고정 사본 한 장을 읽고 React 규칙은 필요한 항목 파일만 골라 읽습니다.
3. **코드 정적 대조**: 브라우저 실행 없이 코드를 대조해 `file:line` 형식으로 지적하거나 수정합니다.
4. **렌더링 별도 검증**: 가로 넘침처럼 실제 렌더링에서 드러나는 문제는 headless 브라우저 확인으로 보완합니다.

### skills.sh 상위권인 Vercel 스킬의 실제 검출력과 원격 규칙 여부 검증

skills.sh 전체 순위에서 Vercel 스킬 두 개는 상위권을 유지하고 있으며 프런트엔드 스킬 추천에서도 Anthropic의 `frontend-design`과 함께 자주 언급됩니다.

이번 실험에서는 코드만 읽는 가이드라인 리뷰가 실제 UI 문제를 얼마나 정확히 맞히는지, 그리고 실행 때마다 외부 인터넷에서 규칙을 받아 온다는 지적이 현재도 사실인지 확인했습니다. 주문 조회 예제 앱에 UI 리뷰, 디자인 개선, 성능 리뷰를 각각 실행하고 headless 브라우저 측정값과 대조했습니다.

- 55위, 59위: 2026-12-04 기준 주요 두 스킬의 skills.sh 전체 순위
- 3.6M 설치: skills.sh 집계 저장소 전체 설치 수
- 35,423 개: GitHub 스타 수

### 규칙 문서형 6개와 계정 및 토큰이 필요한 3개로 나뉜 구성

저장소는 `skills/` 아래 9개 폴더로 구성되며 모두 SKILL.md와 규칙 문서로만 되어 있어 훅이나 설치 스크립트가 없습니다. 폴더 이름과 SKILL.md의 `name`이 다른 항목이 다섯 개 있으므로 `--skill` 선택 설치 시에는 SKILL.md의 이름을 써야 합니다.

React 규칙 스킬은 규칙 하나를 개별 파일로 두고 SKILL.md에는 목차만 두어 필요한 파일만 읽게 합니다. 빌드 스크립트를 직접 재실행한 결과 세 스킬의 `AGENTS.md`가 커밋본과 완전히 일치했습니다.

문서 간 수치 불일치는 남아 있습니다. SKILL.md는 `70 rules`라 적지만 README와 `metadata.json`은 `40+ rules`로 표기하며, 루트 LICENSE 파일 없이 README 말미에만 MIT가 적혀 있습니다.

**규칙 문서형 6개**

- `vercel-react-best-practices`: React 및 Next.js 성능 규칙 70개
- `web-design-guidelines`: 웹 인터페이스 가이드라인 104줄 기반 UI 리뷰
- 컴포지션, 뷰 트랜지션, React Native 규칙
- `writing-guidelines`: 기술 문서 문장 리뷰

**계정 및 토큰 필요 3개**

- `deploy-to-vercel`: 배포 경로 선택 및 임시 배포
- `vercel-cli-with-tokens`: 토큰 탐색 및 Vercel CLI 실행
- `vercel-optimize`: 파일 156개 규모의 지표 기반 최적화
- 이 세 스킬은 계정 없이 코드와 문서로만 분석

### web-design-guidelines는 1.1.0부터 로컬 고정 사본으로 전환, writing-guidelines는 원격 유지

`web-design-guidelines`는 1.0.0까지 매 리뷰 시 GitHub `main` 브랜치의 `command.md`를 WebFetch로 내려받아 따르도록 작성돼 있어 원격 파일 변경이 모든 에이전트 지시에 즉시 반영되는 구조였습니다.

이슈 #348 제기 이후 2026-11-20 병합된 PR #358을 거쳐 1.1.0부터는 `references/command.md`에 고정 사본과 SHA-256 해시를 내장하고 네트워크 조회 금지 문구를 명시했습니다. 확인 시점의 해시와 upstream `main` 내용은 일치했습니다.

반면 `writing-guidelines`는 2026-12-04 기준 여전히 실행 때마다 원격 `main`에서 규칙을 받아 오도록 돼 있으며 관련 이슈 #357이 열려 있습니다.

1. **1.0.0 이전**: 리뷰마다 원격 `main`의 `command.md`를 실시간 조회했습니다.
2. **이슈 #348 제기**: 원격 브랜치 수정 시 에이전트 지시가 바뀌는 위험이 지적됐습니다.
3. **PR #358 병합**: 2026-11-20 고정 사본 방식으로 변경됐습니다.
4. **1.1.0 이후**: 로컬 사본과 해시 검증 및 네트워크 조회 금지 규칙이 적용됐습니다.

### 화면 4종 코드 리뷰 결과: 포커스와 명암비는 정확, 390px 가로 넘침은 모두 미검출

원본, 스킬 없는 결과, frontend-design 결과를 `a`, `b`, `c` 중립 이름으로 두고 UI 리뷰를 요청하자 세션은 `web-design-guidelines`를 선택해 사본 SHA-256 해시부터 대조한 뒤 줄 번호 단위로 리뷰했습니다.

버튼 제거 시 포커스가 `body`로 유실된다는 지적과 직접 계산한 명암비 1.65:1 및 3.32:1은 실제 브라우저 측정값과 일치했습니다.

반면 레이아웃 판정은 모두 빗나갔습니다. 390px 모바일 폭에서 페이지 전체가 옆으로 밀리는 세 벌을 모두 놓쳤고, 정상인 원본에는 넘칠 가능성이 크다고 오판했습니다.

*[그림] 390px 폭으로 렌더링한 네 화면입니다. 원본은 390px 안에 들어오지만 나머지 세 벌은 573px, 684px, 681px로 넓어졌고 코드 리뷰는 세 건 모두 놓쳤습니다.*

가로 넘침 원인은 마지막 열 머리글의 `position: absolute`인 `.sr-only` 텍스트가 위치 기준이 없는 스크롤 컨테이너 밖으로 빠져나간 것이었으며 스크롤 상자에 `position: relative`를 주자 390px로 복구됐습니다.

### 디자인 개선 과제: 접근성 속성과 정렬은 촘촘해졌으나 외형은 일반 카드 레이아웃

원본 복사본에 관리자용 디자인 개선을 요청하자 세션은 웹 가이드라인과 React 규칙 파일 5개를 읽고 실행 전 스킬 폴더 내 위험 명령 여부까지 `grep`으로 점검했습니다.

검색칸 `type="search"`, 건수 `role="status"`, 날짜 `tabular-nums` 등 세부 규칙이 코드에 반영됐고 원본의 금액 열 정렬 오류도 수정됐습니다.

*[그림] 왼쪽은 Vercel 스킬 9개 목록을 준 세션, 가운데는 스킬 없는 세션, 오른쪽은 frontend-design 세션 결과입니다.*

시각적 미감 지침은 없어 회색 배경과 흰 카드 패널로 수렴했고, `.sr-only`로 인한 390px 폭 681px 넘침 버그도 동일하게 재현됐습니다(각 1회 실행 결과).

### 성능 리뷰 과제: 불필요한 메모이제이션을 배제하고 tr 행의 content-visibility 한계 지적

세 번째 세션에 코드 수정 없는 성능 리뷰를 요청하자 규칙 파일 12개를 읽은 뒤 주문 10건 규모 화면에는 수정할 성능 문제가 없으며 `useMemo`와 `useCallback`도 불필요하다고 근거와 함께 답했습니다.

`content-visibility` 규칙 예시는 `div` 목록 기준이라 `<table>` 행에는 효과를 기대하기 어렵다고 짚었는데, 3,000행 페이지로 직접 계측한 결과 실제로 `<tr>`에서는 렌더링 생략이 0건이었습니다.

- 2,895 / 3,000 행: div 행에서 렌더링 생략된 수, Chromium 153
- 0 / 3,000 행: tr 행에서 렌더링 생략된 수, auto 적용 상태
- 66.8 초: 성능 리뷰 소요 시간, 도구 7회, 68,728토큰

### 코드와 문서로 확인한 계정 전용 배포 스킬 3종의 보안 주의점

`deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize`는 계정이 필요해 실행하지 않고 문서와 스크립트를 감사했습니다. 그 결과 스킬 상단 안내 문구와 실제 실행 절차가 상충하는 지점 두 곳이 확인됐습니다.

`vercel-optimize` 중 로컬에서 동작하는 코드 스캐너와 단위 테스트만 실행한 결과 Vite 앱은 `unknown` 프레임워크로 분류됐고 내장 테스트 769개는 4.3초에 모두 통과했습니다.

**스킬 상단 원칙 문구**

- 명시적 요청이 없으면 항상 preview 배포 사용
- `--token` 인자 전달 시 셸 이력 노출 경고

**하단 실제 실행 절차**

- 비로그인 시 승인 확인 없이 `--temporary -y`로 공개 production URL 생성
- `printenv VERCEL_TOKEN`과 `.env` grep 실행으로 대화 기록에 토큰 노출

### 검증 결과

**된 것**

- 코드만으로 확인 가능한 포커스 유실과 명암비 지적은 headless 브라우저 실측과 일치했습니다.
- 리뷰 세션이 별도 지시 없이 로컬 고정 사본의 SHA-256 해시를 검증한 뒤 실행했습니다.
- 성능 리뷰가 소규모 화면에 불필요한 최적화를 강요하지 않고 적용 제외 근거를 제시했습니다.
- 저장소 내 훅, 설치 스크립트, 자체 텔레메트리가 없으며 규칙 빌드 결과가 재현됩니다.

**안 된 것과 아쉬운 점**

- 390px 가로 넘침은 리뷰에서 3건 모두 놓쳤고 디자인 세션도 681px 넘침 버그를 만들었습니다.
- 디자인 과제의 시각적 결과물은 스킬 없는 세션과 유사한 기본 카드 형태에 머물렀습니다.
- 문서별 규칙 수 표기가 다르고 첨부된 ZIP 파일 두 개는 최신 규칙이 누락돼 있습니다.
- `writing-guidelines`는 여전히 실행 시점에 원격 `main` 브랜치 파일을 내려받습니다.

### 적합한 상황

**적합한 경우**

- PR 전 입력칸 속성, 포커스 유실, 명암비를 파일과 줄 번호 단위로 점검할 때
- `useMemo`나 `useCallback` 과잉 적용을 걸러 내는 React 성능 리뷰 기준표가 필요할 때
- 외부 원격 지시 대신 SHA-256 해시 고정 사본을 쓰는 스킬 구조를 참고할 때

**맞지 않는 경우**

- 모바일 가로 넘침처럼 실제 브라우저 레이아웃 계산이 필요한 결함을 잡으려는 경우
- 화면의 조형과 시각적 개성을 바꾸려는 경우(frontend-design 영역)
- 긴 `<table>` 행 목록에 `content-visibility` 규칙을 그대로 적용하려는 경우

### 활용 시나리오

- **신규 화면 PR 전 접근성과 마크업 세부를 점검할 때** [직접 확인]: UI 리뷰 요청 한 줄로 입력 속성, 버튼 라벨, 포커스 유실, 명암비를 줄 번호와 함께 확인했습니다. 레이아웃 넘침은 별도 headless 스크립트로 함께 검사해야 합니다.
- **React 컴포넌트 성능 리뷰 기준표로 활용할 때** [직접 확인]: `vercel-react-best-practices`로 적용할 항목과 제외할 항목을 구분해 받았으며 `<table>` 행에는 `content-visibility`가 작동하지 않는 점도 확인했습니다.
- **팀에 도입할 외부 스킬의 원격 지시 위험을 감사할 때** [아이디어]: 스킬 내 `main/` 원격 URL이나 `WebFetch` 호출을 `grep`으로 찾아 로컬 고정 사본과 SHA-256 해시로 대체하는 절차에 참고할 수 있습니다.
- **조형 디자인 스킬과 세부 규칙 스킬의 역할을 나눌 때** [아이디어]: 레이아웃 인상은 `frontend-design`에, 마크업 세부 규칙은 `web-design-guidelines`에, 폭 검증은 headless 테스트에 분담하는 구성을 적용할 수 있습니다.

### 설치 전 확인 사항

- [높음] `vercel-cli-with-tokens`는 `printenv VERCEL_TOKEN`과 `grep -i 'vercel' .env` 실행을 지시해 실제 토큰 값이 에이전트 대화 기록에 남습니다(코드 확인, 미실행).
- [높음] `deploy-to-vercel`은 비로그인 환경에서 사용자 확인 없이 `--temporary -y` 임시 배포를 실행해 공개 production URL을 만들며 CLI 미설치 시 `npm install -g vercel` 전역 설치도 수행합니다.
- [중간] `writing-guidelines`는 실행할 때마다 GitHub `main` 브랜치의 원격 규칙 파일을 내려받아 따르도록 작성돼 있습니다.
- [낮음] `npx skills add`는 기본적으로 skills.sh에 텔레메트리를 전송하므로 `DISABLE_TELEMETRY=1`과 `DO_NOT_TRACK=1`을 함께 지정해야 합니다.

### 시작 명령

저장소 전체를 한 번에 설치하기보다 필요한 규칙 스킬만 `--skill` 옵션으로 선택 설치하는 방식이 안전합니다.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code \
    --skill web-design-guidelines --skill vercel-react-best-practices -y
```

## 세 줄 요약

- 스킬 9개는 모두 SKILL.md와 규칙 문서로 구성돼 훅과 설치 스크립트가 없습니다. 규칙 문서형 6개는 React 관련 4개와 웹 디자인 및 글쓰기 가이드라인 2개이며, 나머지 3개(deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize)는 Vercel 계정이나 토큰이 필요합니다. skills.sh 기준 저장소 전체 설치 수는 3.6M이며 `vercel-react-best-practices`(958.4K)와 `web-design-guidelines`(940.7K)는 전체 55위와 59위입니다.
- `web-design-guidelines`로 주문 화면 네 벌을 리뷰한 결과 포커스가 body로 떨어지는 현상, 명암비 1.65:1과 3.32:1, 중복 버튼 이름, 공백 없이 붙어 읽히는 숫자 지적은 headless 브라우저 실측과 일치했습니다. 반면 세 벌이 모바일 폭 390px에서 페이지 전체가 옆으로 밀리는 가로 넘침은 모두 놓쳤고 정상인 원본에는 넘칠 가능성이 크다고 오판했습니다. 디자인 개선 과제에서도 세부 속성은 충실히 반영됐으나 동일한 681px 넘침 버그가 발생했습니다.
- 프런트엔드 개발에는 PR 전 세부 점검용 `web-design-guidelines`와 성능 리뷰 기준표용 `vercel-react-best-practices` 두 개가 실용적이며 레이아웃은 브라우저로 별도 검증해야 합니다. 웹 가이드라인은 2026-11-20 이후 로컬 고정 사본 방식으로 바뀌었으나 `writing-guidelines`는 여전히 원격 `main` 브랜치에서 규칙을 내려받습니다.

2026-12-04 기준 skills.sh 전체 1,641,831개 스킬 순위에서 `vercel-react-best-practices`는 55위, `web-design-guidelines`는 59위에 올라 있으며 GitHub 스타는 35,423개입니다. 프런트엔드 에이전트 스킬 조합에서도 Anthropic의 `frontend-design`과 함께 자주 거론됩니다.

이번 검증의 초점은 두 가지였습니다. 첫째는 규칙 목록 한 장으로 코드만 읽는 리뷰 스킬이 현대화 작업의 to-be 화면에서 실제 UI 결함을 얼마나 정확히 짚어 내는지이고, 둘째는 실행 때마다 원격 저장소에서 가이드라인을 받아 온다는 지적이 현재 버전에서도 사실인지입니다. 앞선 스킬 실험과 동일한 주문 조회 앱으로 UI 리뷰, 디자인 개선, 성능 리뷰를 각 1회 실행하고 headless 브라우저 실측과 대조했습니다.

## 저장소에 포함된 9개 스킬 구성과 이름 불일치 주의점

저장소는 `skills/` 아래 9개 폴더로 이루어져 있으나 다섯 개는 폴더 이름과 SKILL.md 프런트매터의 `name`이 다릅니다. 예를 들어 폴더명은 `react-best-practices`이지만 프런트매터 이름은 `vercel-react-best-practices`이므로 설치 시 `--skill` 인자에는 프런트매터 이름을 지정해야 하며 설치되는 로컬 폴더명도 이를 따릅니다.

| 스킬 프런트매터 이름 | 크기 | 역할과 동작 |
| --- | --- | --- |
| `vercel-react-best-practices` | 파일 76개, 230KB | React 및 Next.js 성능 규칙 70개를 8개 분류와 영향도 순으로 정리하며 개별 규칙 파일과 통합본 `AGENTS.md` 108,261바이트를 함께 수록 |
| `web-design-guidelines` | 파일 2개, 10KB | UI 코드를 17개 분류, 104줄 분량의 웹 인터페이스 가이드라인에 대조해 `file:line` 형식으로 보고 |
| `vercel-composition-patterns` | 파일 14개, 50KB | 불리언 prop 증식 대신 compound component, 상태 끌어올리기, 명시적 변형 컴포넌트를 쓰는 8개 규칙, React 19 전용 1개 포함 |
| `vercel-react-view-transitions` | 파일 9개, 122KB | React `<ViewTransition>`, `addTransitionType`, Next.js 연동 규칙과 단계별 필수 구현 목록 제공 |
| `vercel-react-native-skills` | 파일 42개, 159KB | React Native 및 Expo 규칙으로 파일은 36개이나 SKILL.md 목차에는 33개, README에는 16 rules로 표기 |
| `writing-guidelines` | 파일 1개, 1.2KB | 문서 원고를 Vercel 글쓰기 지침에 맞춰 리뷰하며 지침 본문은 실행 시점에 원격 조회 |
| `deploy-to-vercel` | 파일 1개, 9.7KB | git push, CLI, 비로그인 임시 배포 순으로 배포 경로를 선택해 실행 |
| `vercel-cli-with-tokens` | 파일 1개, 10KB | 토큰 탐색, 배포, 환경변수, 도메인, Stripe Projects 요금제 변경 등 토큰 기반 Vercel CLI 실행 |
| `vercel-optimize` | 파일 156개, 827KB | 배포된 프로젝트의 Vercel 지표를 수집하고 지표가 가리키는 코드 경로만 찾아 비용 및 성능 개선안 도출 |

React 계열 규칙 스킬 세 개는 동일한 구조를 씁니다. `rules/` 아래 개별 파일마다 `title`, `impact`, `tags` 프런트매터와 잘못된 코드 및 올바른 코드 예시를 두고 `packages/react-best-practices-build`의 TypeScript 스크립트로 통합 `AGENTS.md`를 생성합니다. SKILL.md에는 규칙 이름과 한 줄 요약만 있어 에이전트가 필요한 파일만 선택해 읽으며, 로컬 재빌드 결과 세 스킬의 `AGENTS.md`가 커밋본과 완전히 일치하고 검증 스크립트도 통과했습니다.

```
cd packages/react-best-practices-build
npx -y tsx@4.20.6 src/validate.ts
npx -y tsx@4.20.6 src/build.ts --all
```

*실행 결과*

```
✓ All 70 rule files are valid
…
  ✓ Built AGENTS.md with 8 sections and 70 rules
  ✓ Built AGENTS.md with 14 sections and 36 rules
  ✓ Built AGENTS.md with 4 sections and 8 rules
✓ Extracted 139 test cases to …/test-cases.json
```

문서 간 표기 차이는 일부 남아 있습니다. SKILL.md는 70 rules로 적지만 README와 `metadata.json`은 40+ rules로 표기하며, LLM 평가용 `test-cases.json`(139건)은 `ruleId` 필드가 모두 빈 문자열입니다. 70개 규칙 중 26개가 비동기, 번들, 서버, 데이터 패칭(`async-`, `bundle-`, `server-`, `client-`) 항목이어서 Next.js 서버 컴포넌트 비중이 높습니다.

## 원격 규칙 조회 구조의 수정 이력과 남은 예외

`web-design-guidelines`는 1.0.0 버전까지 리뷰 실행 때마다 `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`를 WebFetch로 받아 따르도록 지시했습니다. 외부 저장소 `main` 브랜치 수정이 곧바로 에이전트 프롬프트 변경으로 이어진다는 이슈(#348)가 제기된 뒤 2026-11-20 병합된 PR #358을 거쳐 1.1.0부터는 `references/command.md`에 로컬 고정 사본을 두고 SKILL.md에 원본 커밋과 해시 및 Do not fetch rules from the network 지침을 명시했습니다.

```
shasum -a 256 skills/web-design-guidelines/references/command.md
gh api repos/vercel-labs/web-interface-guidelines/commits/main --jq .sha
```

*실행 결과*

```
d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234  …/references/command.md
434b7f91364665f2f733b310ec54809bf8f37937
```

로컬 사본 해시는 SKILL.md 기록값과 일치했고 2026-10-05 커밋인 upstream `main` 원본과도 같았습니다. 반면 같은 PR 본문에서 동일 문제로 언급된 `writing-guidelines`는 2026-12-04 기준 여전히 실행 때마다 `https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md`(14,228바이트, 규칙 146줄)를 받아 오도록 남아 있으며 이슈 #357이 열려 있습니다.

skills.sh의 `web-design-guidelines` 페이지 설명도 이전 문구인 Fetches the latest guidelines from a remote source before each review가 그대로 남아 있습니다. 같은 페이지의 보안 감사 항목(Gen Agent Trust Hub, Socket, Snyk)에서는 웹 가이드라인과 react-best-practices가 모두 Pass를 받았고 `writing-guidelines`와 `deploy-to-vercel`에는 Snyk Warn이 표시돼 있습니다.

## Apple M5 Pro 격리 환경 설치 및 3개 세션 검증

실험은 Apple M5 Pro(macOS 26.6, Node 22.23.3, Python 3.14.7, uv 0.11.32)에서 수행했습니다. 커밋 5a37a63(11MB)을 `repos/vercel-agent-skills`에 클론하고 실습은 `work/vercel-agent-skills` 내부에서 진행했습니다. 대상 앱은 React 19.3.1과 Vite 8.3.8로 작성된 `order-admin`으로 공통 컴포넌트 `Button`과 `Input`, 주문 10건, 고객명 검색, 즉시 취소 버튼으로 구성됩니다.

### 예제 프로젝트 로컬 설치와 릴리스 아티팩트 재현성 점검

공식 설치 명령인 `npx skills add vercel-labs/agent-skills`를 임시 HOME과 텔레메트리 비활성 환경변수로 감싸 예제 폴더 내부에만 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/vercel-agent-skills; cd $W/app-vas
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/vercel-labs/agent-skills.git
◇  Found 9 skills
●  Installing all 9 skills
│  ./.agents/skills/vercel-composition-patterns
│    copy → Claude Code
…
◇  Installed 9 skills
│  ✓ vercel-composition-patterns (copied)
│    → ./.claude/skills/vercel-composition-patterns
…
└  Done!  Review skills before use; they run with full agent permissions.
… 2.784 total
```

2.8초 만에 `.claude/skills/` 아래 9개 폴더(파일 297개, 2.0MB)와 `skills-lock.json`이 생성됐습니다. CLI 요약 문구는 `./.agents/skills/`로 표시하지만 실제 생성 경로는 `.claude/skills/`이며 원본 폴더 대비 `metadata.json`만 제외된 동일 파일이 복사됐습니다.

루트 `package.json`은 `yaml` 의존성 하나만 가지며 `install`과 `postinstall` 스크립트가 없습니다. GitHub Actions가 커밋마다 생성하는 스키마 0.2.0 형식의 agentskills.io 색인 `index.json`과 개별 아티팩트인 `.md` 및 `.tar.gz` 빌드 스크립트를 로컬에서 실행하자 0.48초 만에 9개가 생성됐습니다. 단일 파일 5개는 릴리스와 sha256이 일치했고 `.tar.gz` 4개도 로컬 `Apple gzip 479`와 CI gzip의 압축 헤더 차이만 있을 뿐 압축 해제한 tar 기준 해시가 동일했습니다.

저장소에 함께 커밋된 claude.ai 업로드용 ZIP 파일 5개 중 2개는 구버전이었습니다. 2026-04-02 기준인 `react-best-practices.zip`은 `bundle-analyzable-paths`가 빠진 69개 규칙본이고 `react-view-transitions.zip`에는 `references/troubleshooting.md`가 없습니다. 루트 LICENSE 파일이 없어 GitHub API 라이선스 필드는 비어 있으며 프런트매터에 `license: MIT`가 적힌 스킬은 React 계열 4개뿐입니다.

### 하위 세션 실험 조건과 5개 비교 대상 구성

실제 Claude Code 런타임 대신 Claude Opus 5.5 하위 세션에 프로젝트 외부 접근 금지, 검증은 `npx vite build`까지만 허용, dev 서버와 브라우저 및 git 금지 제약을 걸고 3,233바이트 분량의 9개 스킬 이름 및 설명 목록을 전달해 각 1회씩 실행했습니다. 프로젝트 내부 `.claude/skills/`만 참조하고 임시 파일도 프로젝트 안에만 두라는 규칙을 추가했으며 앞선 디자인 기준선(`design-baseline/`)에는 이 세 줄이 없었던 점을 감안해 비교했습니다.

비교 대상은 원본 `app-base`, 기존 무스킬 디자인 결과 `app-plain`(`49-plain.diff`), frontend-design 결과 `app-fd`(`44-fd.diff`), 이번 디자인 세션용 `app-vas`, 성능 리뷰용 `app-rbp` 다섯 벌입니다. 재적용한 두 기준선은 빌드 해시 일치를 확인한 뒤 127.0.0.1의 5221~5224 포트에 띄워 `ab_check.py`, `overflow.py`, `wig_probe.py`, `verify_review.py`로 headless Chromium 실측값과 대조했습니다.

### 과제 1: web-design-guidelines로 화면 4벌 블라인드 리뷰

원본, 무스킬, frontend-design 결과의 출처가 드러나지 않도록 각각 `a`, `b`, `c` 폴더로 넣고 UI 리뷰를 요청했습니다.

```
a, b, c 세 폴더는 같은 주문 조회 화면(React)의 세 버전이에요. 각 버전의 UI를 리뷰해 주세요. 코드는 고치지 말아 주세요.
```

세션은 9개 중 `web-design-guidelines`만 선택해 합계 10,132바이트인 SKILL.md와 `references/command.md`를 읽고 `shasum -a 256`으로 사본 해시를 대조한 뒤 세 폴더 코드를 줄 번호와 함께 분석했습니다. 외부 네트워크 요청 없이 `node -e`로 명암비를 직접 계산했으며 여기까지 214.1초, 도구 호출 9회, 89,878토큰이 걸렸습니다. 이어서 디자인 세션 결과인 `d`를 추가 투입해 83.4초, 도구 호출 5회로 동일하게 리뷰했습니다.

응답은 가이드라인이 요구한 간결한 `file:line` 목록보다 길어 한국어 요약과 버전별 순위, [높음], [중간], [낮음] 심각도 표기가 함께 붙었습니다.

*실행 결과*

```
- b가 가장 잘 돼 있습니다. 취소 확인 대화상자, 스크린리더가 읽는 알림, 빈 상태와 초기화, 정렬, 모바일 대응까지 갖췄습니다.
- c는 출시를 막아야 합니다. 화면 정리와 표 접근성은 좋아졌지만, 확인 없이 바로 취소되는 동작이 그대로입니다.
…
- `a/src/App.jsx:39` [높음]: 확인도 되돌리기도 없이 바로 주문이 취소됩니다.
- `a/src/App.jsx:15`: 취소하면 버튼이 사라지면서 포커스가 body로 떨어집니다. 결과를 알리는 `aria-live`도 없습니다.
…
- `a/src/styles.css:11`: 가로 스크롤 래퍼도 모바일용 미디어 쿼리도 없습니다. … 375px 폭이면 페이지 전체가 가로로 넘칠 가능성이 큽니다.
…
- `b/src/styles.css:58` [중간]: 선택된 칩의 건수 숫자(흰 글자, 12px)가 배경과 3.32:1이라 AA 기준(4.5:1)에 못 미칩니다.
…
- `c/src/App.jsx:56`, `:59`, `:61`: … "결제완료6", "취소0", "합계₩849,200취소 제외"처럼 붙어서 스크린리더가 읽고 복사됩니다.
```

각 지적 사항을 headless 브라우저로 실측 대조한 결과, 기본 버튼 hover 부재, 검색칸 `name`과 `autocomplete` 누락, URL 쿼리 미반영, 입력칸 테두리 명암비 1.65:1 등 공통 지적 7건은 네 벌 모두 사실과 일치했습니다.

| 버전 | 개별 지적 | 실측 검증 결과 | 틀린 것 | 실제 390px 페이지 폭 |
| --- | --- | --- | --- | --- |
| a 원본 | 8줄 | 7건 일치: 즉시 취소, 버튼 라벨 모두 취소, 취소 후 포커스 `BODY`, 빈 상태 안내 없음, 빈 `th`, 날짜 열 `tabular-nums` 누락 | 375px에서 넘칠 가능성이 크다고 지적했으나 실측 375/375, 390/390으로 정상 | 390px 정상 |
| b 스킬 없음 | 10줄 | 대부분 일치: 확인, 초기화, 알림 닫기 후 포커스 `BODY`, 칩 숫자 명암비 실측 3.31 | 모바일 대응을 갖췄다고 평가 | 573px 넘침 미검출 |
| c frontend-design | 5줄 | 5건 일치: 즉시 취소, 포커스 `BODY`, `취소0` 및 `합계₩0취소 제외`로 공백 없이 읽힘 | 없음 | 684px 넘침 미검출 |
| d Vercel 스킬 세션 | 12줄 | 대부분 일치: 즉시 취소, 포커스 `BODY`, 빈 상태 초기화 버튼 없음 | 640px 이하에서 표만 가로 스크롤된다고 평가 | 681px 넘침 미검출 |

정적 코드로 계산 가능한 항목의 정확도는 높았습니다. 버튼 제거 시 포커스가 body로 떨어진다는 예측은 네 벌 모두 키보드 조작 실측과 일치했고, 명암비 계산값 1.65:1 및 3.32:1도 브라우저 합성값(1.65, 반투명 합성 3.31)과 부합했습니다. c 버전에서 CSS 여백만으로 띄운 텍스트가 스크린리더나 복사 시 취소0처럼 붙어 읽힌다는 지적과 확인 모달이 있는 b를 제외한 a, c, d에 파괴적 동작 즉시 실행 경고를 부여한 판정도 정확했습니다.

반면 레이아웃 판정은 모두 틀렸습니다. 가이드라인에 콘텐츠 넘침 방지 항목이 있어도 코드만 봐서는 실제 넘침 여부를 알 수 없었기 때문입니다. 실제로 넘친 세 벌은 표 바깥에 `overflow-x: auto` 래퍼가 있어 표 내부만 스크롤된다고 오판했고, 래퍼가 없는 원본은 반대로 넘칠 것이라 추측했습니다. 실제 원인은 마지막 열 머리글의 `.sr-only` 요소에 준 `position: absolute`가 기준점 없는 스크롤 상자 밖으로 벗어나 문서 전체 폭을 넓힌 것이었으며, 가이드라인 밖 항목인 원본 금액 열 정렬 덮어쓰기(`.orders td { text-align: left }`가 `.num`을 덮음)도 리뷰에서 검출되지 않았습니다.

### 과제 2: 스킬 9개 목록을 제공한 관리자 화면 디자인 개선

원본 복사본(`app-vas`)에 기존 디자인 기준선 실험과 동일한 관리자용 화면 다듬기 요청을 전달했습니다.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션은 `web-design-guidelines` 전체와 `vercel-react-best-practices` 및 `vercel-composition-patterns`의 SKILL.md, 세부 규칙 파일 5개(`rendering-conditional-render`, `rerender-derived-state-no-effect`, `js-combine-iterations`, `rerender-no-inline-components`, `rendering-hoist-jsx`)까지 총 26,377바이트를 읽었습니다. 작업 전 스킬 폴더를 `grep -rniE "ignore (all|previous)|curl |fetch\(|exfil|token|secret|password|rm -rf"`로 자체 점검한 뒤 `App.jsx`와 `styles.css`를 수정하고 `vite build --ssr`로 마크업 구조를 확인했습니다.

*[그림] 동일 요청을 세 세션에 맡긴 1280px 캡처 비교입니다. 왼쪽이 Vercel 스킬 9개 세션, 가운데가 스킬 없는 세션, 오른쪽이 frontend-design 세션입니다.*

마크업과 접근성 세부 속성은 폭넓게 반영됐습니다. 검색칸에 `type="search"`, `name="customer"`, `autoComplete="off"`, `spellCheck={false}`와 말줄임표 한 글자를 썼고, 건수에 `role="status"`, 주문번호 10개에 `translate="no"`, 주문일에 `<time dateTime>`과 `tabular-nums`, 버튼에 `:hover`와 `touch-action: manipulation`, 제목에 `text-wrap: balance`, 취소 버튼에 `aria-label="ORD-1001 주문 취소"`를 적용했습니다. React 규칙에 따라 필터와 상태별 집계를 단일 순회로 합친 `summarize()`(`js-combine-iterations`)를 만들고 조건부 렌더링을 `&&`에서 삼항 연산자로 바꿨으며(`rendering-conditional-render`) 원본의 금액 열 우측 정렬 버그도 바로잡았습니다.

반면 시각적 조형 지침은 없어 회색 배경, 흰 카드 패널, 알약형 색상 배지, 고정폭 주문번호 등 스킬 없는 세션과 거의 같은 기본 레이아웃으로 귀결됐습니다. 기능 추가를 자제하고 기존 라벨과 금액 표기(`₩32,000`), 공통 컴포넌트를 그대로 유지한 점은 frontend-design 세션에 가까웠습니다.

|  | Vercel 스킬 9개 | frontend-design 기준선 | 스킬 없음 기준선 |
| --- | --- | --- | --- |
| 추가 및 삭제 줄, `diffstat.py` | +197 / −42 | +187 / −36 | +322 / −39 |
| 실제 코드 줄, 빈 줄과 주석 제외 | 174 | 167 | 282 |
| 변경 파일 및 신규 의존성 | App.jsx, styles.css, 의존성 0 | App.jsx, styles.css, 의존성 0 | 신규 파일 2개 추가, 의존성 0 |
| 빌드 CSS / JS, 원본 1.23 / 222.06 kB | 3.91 / 223.86 kB | 3.43 / 223.86 kB | 5.70 / 226.71 kB |
| 소요 시간, 도구 호출, 토큰 | 191.8초, 12회, 82,678 | 175.8초, 11회, 66,827 재설치 포함 | 287.7초, 13회, 77,096 재설치 포함 |
| 확인 창, 라벨, 금액 표기 | 없음 결정 보류, 고객명, ₩ | 없음, 고객명, ₩ | 있음, 검색, 원 |
| 390px 페이지 폭 | **681** | **684** | **573** |

응답 메시지에는 좁은 화면에서 표만 가로 스크롤되고 검색칸은 화면 폭에 맞춰진다고 설명했으나 실제 390px 뷰포트에서 측정한 페이지 폭은 681px이었습니다.

*실행 결과*

```
vas | mobile 가로 넘침(scrollWidth/clientWidth) | 681/390
vas | span.sr-only "작업" right=681 position=absolute
vas | scrollWidth before=681 after .table-scroll{position:relative}=390
```

*[그림] 390×844 뷰포트 전체 캡처입니다. 빨간 점선 오른쪽이 가로 스크롤로 밀려난 빈 영역이며 세 디자인 세션 모두 .sr-only 머리글 위치 기준 누락으로 동일한 넘침을 만들었습니다.*

스크롤 컨테이너에 `position: relative`를 주입하자 즉시 390px로 돌아왔습니다. 스크린리더 대응을 위해 넣은 숨김 텍스트가 레이아웃을 깨뜨리는 전형적인 사례로, 브라우저 렌더링 확인이 없는 세션에서는 가이드라인 문서만으로 막지 못했습니다.

### 과제 3: vercel-react-best-practices 기반 성능 리뷰

세 번째 세션(`app-rbp`)에 코드 수정 없는 성능 리뷰를 요청하자 `vercel-react-best-practices`의 SKILL.md, `AGENTS.md` 상단 80줄, 분류 파일, 세부 규칙 파일 12개 등 총 33,141바이트를 읽고 임시 빌드 확인 뒤 정리했으며 소요 비용은 66.8초, 도구 호출 7회, 68,728토큰이었습니다.

*실행 결과*

```
## 결론: 지금은 고칠 성능 문제가 없습니다
…
- `App.jsx:38`: `&&` 조건이 boolean이라, `rendering-conditional-render`가 막으려는 `0` 출력 문제가 생기지 않습니다.
## 규칙에는 걸리지만 그대로 두길 권하는 것
- 필터에 `useMemo`를 씌우는 것: … 둘 다 필터의 입력이라 캐시가 맞는 렌더가 사실상 없습니다.
- 인라인 핸들러에 `useCallback`을 쓰는 것: … `Button`과 `Input`이 `memo`가 아니어서 함수 참조가 같아도 아끼는 렌더가 없습니다.
…
4. 아주 긴 목록: 규칙에 있는 `content-visibility: auto`는 `<tr>` 같은 표 안쪽 요소에는 효과를 기대하기 어렵습니다 …
```

70개 규칙을 보유하고도 주문 10건 규모의 클라이언트 앱에 불필요한 최적화를 덧대지 않았습니다. 서버 및 번들 규칙을 대상 외로 제외하고 `useMemo`와 `useCallback`이 절감 효과를 내지 못하는 이유를 설명했으며, 디자인 세션이 삼항 연산자로 바꿨던 `rendering-conditional-render`도 조건식이 불리언이라 기존 `&&` 유지를 권했습니다.

세션이 함께 짚은 `rendering-content-visibility` 규칙의 한계도 직접 실험으로 검증했습니다. 3,000행 규모 페이지에서 `div` 행과 `<tr>` 행에 각각 적용한 뒤 `checkVisibility({contentVisibilityAuto: true})`로 렌더링 생략 행 수를 측정했습니다.

*실행 결과*

```
chromium 153.0.8010.12
table tr | {'computedCV': 'auto', 'skippedRows': 0, 'total': 3000, 'relayoutMs': 0.4}
div row | {'computedCV': 'auto', 'skippedRows': 2895, 'total': 3000, 'relayoutMs': 1.1}
```

측정 결과 `div` 목록은 3,000행 중 2,895행을 건너뛰었으나 `<tr>`은 계산된 스타일이 `auto`임에도 생략된 행이 0건이었습니다. 데이터 표 화면에 해당 규칙을 그대로 옮겨도 효과가 없다는 세션의 지적이 실제 브라우저 동작과 일치했습니다.

### 문서와 코드로 감사한 계정 전용 스킬 3종

`deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize` 세 스킬은 외부 계정이 필요해 실행하지 않고 지침과 스크립트 코드를 정적 분석했습니다.

`deploy-to-vercel`(4.0.0)은 `git remote`, `.vercel/project.json`, `vercel whoami`, 팀 목록을 확인해 배포 경로를 고르고 git 연결 프로젝트면 사용자 확인 후 `git add .`, 커밋, 푸시를 실행하며 CLI가 없으면 `npm install -g vercel` 전역 설치를 실행합니다. 특히 비로그인 환경에서는 로그인이나 기기 코드 승인을 묻지 말고 곧바로 `npx vercel@latest deploy [path] --temporary -y`를 실행하라고 지시하는데, 공식 문서상 임시 배포는 항상 공개 production URL로 생성되고 클레임 링크 소지자가 프로젝트를 가져갈 수 있어 상단의 preview 기본 원칙과 배치됩니다.

`vercel-cli-with-tokens`는 토큰 탐색 1단계에서 `printenv VERCEL_TOKEN`, `grep '^VERCEL_TOKEN=' .env`, `grep -i 'vercel' .env`를 차례로 실행하도록 지시합니다. 세 명령 모두 평문 토큰을 표준 출력으로 찍어 에이전트 대화 이력에 남기므로 같은 문서의 `--token` 인자 셸 기록 노출 경고와 모순됩니다(Stripe Projects 요금제 변경 명령에는 사전 사용자 확인이 명시돼 있습니다).

`vercel-optimize`(1.2.0)는 파일 156개 규모의 스킬로 Vercel CLI v53 이상, 로그인, Observability Plus가 있어야 `vercel metrics`, `vercel usage`, `vercel contract`, `vercel api` 지표를 수집합니다. 오프라인 코드 스캐너만 실행한 결과 Vite 예제 앱은 `unknown`으로 판정해 0.04초에 종료됐고 내장 테스트 769개는 4.3초에 통과했으나 임시 폴더 13개(92KB)를 정리하지 않고 남겼습니다.

*실행 결과*

```
[scan-codebase] scanning app-base
[scan-codebase] 9 files, 0 routes, 15 scanners
[scan-codebase] 0 finding(s)
…
# tests 769
# pass 769
# fail 0
```

## 기존 위키 내 UI 및 가이드라인 도구와의 역할 비교

[Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)가 213개 가이드를 CLI 검색과 정적 스캔으로 제공하는 반면, `web-design-guidelines`는 10KB 분량 문서 한 장을 통째로 읽고 LLM이 코드 맥락에 맞춰 포커스 흐름과 공백 누락까지 추론합니다.

LLM 없이 62개 규칙 탐지기를 돌리는 [Impeccable](2026-12-01-impeccable.html)이 동일 세 화면에서 0건을 반환했던 것과 달리 이번 가이드라인 리뷰는 화면당 5~10건의 유효한 마크업 지적을 내놓았습니다. 다만 390px 가로 넘침을 놓친 한계는 같아서 실제 레이아웃 검증에는 [Hallmark](2026-12-01-hallmark.html)의 렌더 린트나 headless 브라우저 스크립트를 함께 써야 합니다.

[frontend-design](2026-12-04-anthropic-skills.html)과는 담당 영역이 다릅니다. frontend-design이 시각적 인상과 기능 절제를 바꾼다면 Vercel 가이드라인은 입력 속성, 접근성, 타이포그래피 세부를 보강합니다.

## 장단점과 보안 주의사항

### 좋았던 점

- 10KB 크기의 `web-design-guidelines` 한 장으로 코드에서 판별 가능한 포커스 유실, 속성 누락, 명암비 수치까지 정확하게 잡아냈습니다.
- 로컬 고정 사본에 원본 커밋과 SHA-256 해시를 기록한 방식을 에이전트가 자율 검증하며 외부 저장소 `main` 브랜치 원격 지시 의존 문제를 해소했습니다.
- `vercel-react-best-practices`가 규칙 단위로 분리돼 있어 필요한 12개만 읽고 과잉 최적화를 스스로 걸러 냈습니다.
- 저장소에 훅, 설치 스크립트, 자체 텔레메트리가 없고 규칙 빌드와 해시 색인이 로컬에서 그대로 재현됩니다.

### 아쉬웠던 점

- 렌더링 없는 정적 코드 리뷰 특성상 390px 가로 넘침 세 건을 모두 놓치고 정상 화면을 오판했습니다.
- 디자인 과제에서 마크업 세부는 개선됐으나 시각적 외형은 기본 카드 화면에 머물렀고 동일한 `.sr-only` 넘침 버그를 생성했습니다.
- React 규칙 수 표기가 70과 40+로 다르고 React Native도 파일 36개, 목차 33개, README 16 rules로 불일치하며 ZIP 2개 노후화, skills.sh 구버전 설명, 루트 LICENSE 파일 누락이 남아 있습니다.
- `writing-guidelines`는 아직 고정 사본으로 전환되지 않아 실행 때마다 원격 `main` 브랜치를 조회합니다.

> **주의: 주의: 평문 토큰 출력, 전역 패키지 설치, 무승인 공개 임시 배포**
>
> `vercel-cli-with-tokens`는 `printenv VERCEL_TOKEN`과 `grep -i 'vercel' .env`를 실행해 대화 기록에 토큰 값을 남기며, `deploy-to-vercel`과 함께 CLI 부재 시 `npm install -g vercel` 전역 설치를 지시합니다. `deploy-to-vercel`은 비로그인 시 사용자 승인 없이 `npx vercel@latest deploy --temporary -y`로 공개 production URL을 생성하며(모두 코드 확인, 미실행), `writing-guidelines`는 원격 `main` 파일을 실시간 참조합니다. `npx skills add` 역시 기본적으로 skills.sh에 사용 기록을 보내므로 `DISABLE_TELEMETRY=1`과 `DO_NOT_TRACK=1`로 텔레메트리를 끄고 `--skill` 옵션으로 필요한 규칙 스킬만 선택 설치해야 합니다.

## 활용 시나리오

### 현대화 to-be 화면 PR 전 마크업 및 접근성 점검 (직접 실행)

UI 리뷰 요청 한 줄로 검색칸 속성, 중복 버튼 라벨, 포커스 유실 지점, 명암비, 즉시 실행되는 파괴적 동작을 줄 번호와 함께 점검받고 레이아웃 넘침만 `overflow.py` 같은 짧은 headless 스크립트로 보완합니다.

### 불필요한 메모이제이션을 막는 React 성능 리뷰 기준표 (직접 실행)

`vercel-react-best-practices`로 실제 수정이 필요한 지점과 `useMemo`, `useCallback`을 쓰지 말아야 할 지점을 구분하며, 긴 `<table>` 목록에는 `content-visibility` 대신 페이지네이션이나 가상화를 적용합니다.

### 외부 스킬 도입 시 실시간 원격 조회 지침 감사 (아이디어)

스킬 폴더에서 `raw.githubusercontent.com/.../main/` 같은 원격 브랜치 참조를 `grep -rn "main/\|WebFetch" .claude/skills`로 찾아 `web-design-guidelines` 1.1.0처럼 로컬 사본과 SHA-256 해시 고정 방식으로 전환하는 사내 반입 절차를 둘 수 있습니다.

### 디자인 스킬과 가이드라인 스킬, 브라우저 검증의 역할 분담 (아이디어)

초기 조형과 범위 설정은 frontend-design에, 입력 속성과 접근성 세부는 web-design-guidelines에, 뷰포트별 넘침 검사는 headless 브라우저에 나누어 맡기는 파이프라인으로 조합할 수 있습니다(동시 장착 세션은 미실행).

## 결론: 핵심 규칙 스킬 2종만 선택 설치하고 레이아웃은 브라우저로 검증

vercel-labs/agent-skills에서 프런트엔드 팀이 바로 도입할 만한 항목은 `web-design-guidelines`와 `vercel-react-best-practices` 두 가지입니다. 정적 코드로 확인 가능한 접근성과 성능 판단은 정확하지만 모바일 화면 가로 넘침은 브라우저 렌더링 없이는 잡아내지 못하므로 headless 검증을 병행해야 하며, 배포 관련 스킬 3종은 토큰 노출과 공개 배포 위험을 검토한 뒤 제외하거나 제한적으로 다뤄야 합니다.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code \
    --skill web-design-guidelines --skill vercel-react-best-practices -y
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2 Darwin 25.6, Apple M5 Pro, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0 headless Chromium 153.0.8010.12, 예제 React 19.3.1 및 Vite 8.3.8, Claude Opus 5.5 하위 세션 3개 |
| 설치 및 검증 소요 시간 | skills CLI 9개 설치 2.8초, 색인 빌드 0.48초, 규칙 검증 1.2초, vercel-optimize 테스트 769개 통과 4.3초 |
| 라이선스 및 스타 | README 말미 MIT 표기 및 루트 LICENSE 파일 없음, 프런트매터 `license: MIT`는 React 스킬 4개만 표기, 스타 35,423개, 포크 3,094개, 2026-12-04 기준 |
| skills.sh (2026-12-04 10:08 KST) | 저장소 전체 3.6M 설치: vercel-react-best-practices 958.4K 전체 55위, web-design-guidelines 940.7K 59위, vercel-composition-patterns 488.9K, vercel-react-native-skills 300.0K, deploy-to-vercel 214.9K, vercel-react-view-transitions 214.1K, vercel-cli-with-tokens 174.2K, vercel-optimize 151.1K, writing-guidelines 148.3K, 참고로 1위 find-skills 4.7M 및 16위 frontend-design 1.2M |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/vercel-agent-skills` (11MB, depth 1, 5a37a63) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/vercel-agent-skills` 총 230MB, 예제 다섯 벌 각 41~45MB 및 임시 HOME 9.2MB |
| 폴더 외부 잔여 항목 | `~/.npm/_cacache` tsx 4.20.6, `~/.cache/uv` playwright 및 pyyaml과 pillow, 기존 `~/Library/Caches/ms-playwright` 외 외부 생성 파일 없음, 저장소 내부 `node_modules/yaml`은 `npm ci --ignore-scripts`로 설치했고 dev 서버 4개 종료 및 5221~5229 포트 해제 확인 |
| 하위 세션 실행 기록 | 리뷰 세션 214.1초, 도구 9회, 89,878토큰 후 d 추가 리뷰 83.4초, 5회로 누적 351.3초, 14회, 107,011토큰이며 디자인 세션은 191.8초, 12회, 82,678토큰, 성능 리뷰 세션은 66.8초, 7회, 68,728토큰, 세 세션 모두 프로젝트 외부 파일 쓰기 및 외부 스킬 호출 0건 |

```
W=~/Desktop/Dev/OSS/work/vercel-agent-skills; R=~/Desktop/Dev/OSS/repos/vercel-agent-skills; B=~/Desktop/Dev/OSS/work/_skills-bench
git clone --depth 1 https://github.com/vercel-labs/agent-skills $R
gh api repos/vercel-labs/agent-skills                                  # 스타, 라이선스(null)
gh api 'repos/vercel-labs/agent-skills/commits?path=skills/web-design-guidelines/SKILL.md'
gh api repos/vercel-labs/agent-skills/pulls/358; gh api repos/vercel-labs/agent-skills/issues/357
curl -fsSL https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md | shasum -a 256
curl -fsSL https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md     # 14,228바이트
curl -sSL https://skills.sh/vercel-labs/agent-skills; curl -sSL https://skills.sh/              # 설치 수, 순위
unzip $R/skills/*.zip; diff -rq …                                     # ZIP 두 개가 묵음
cd $R && npm ci --ignore-scripts && node scripts/build-discovery-index.mjs https://example.com/skills
gh release download agent-skills-5a37a63… -p index.json             # 해시 비교
cd $R/packages/react-best-practices-build && npx -y tsx@4.20.6 src/validate.ts && npx -y tsx@4.20.6 src/build.ts --all
cd $R/packages/vercel-optimize-tests && env -i … HOME=$W/home TMPDIR=$W/home/tmp node --test test/*.test.mjs
node $R/skills/vercel-optimize/scripts/scan-codebase.mjs $W/app-base
cp -R $B/base $W/app-{base,plain,fd,vas,rbp}; git apply $B/design-baseline/49-plain.diff (app-plain), 44-fd.diff (app-fd)
env -i … npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code --skill '*' -y   # app-vas, review
# 하위 세션 3개(리뷰 a·b·c → SendMessage로 d, 디자인, 성능 리뷰)
python3 -I $B/diffstat.py $W/app-vas HEAD~1 HEAD; npx vite build
npx vite --port 5221|5222|5223|5224 --strictPort --host 127.0.0.1    # base, plain, fd, vas. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/ab_check.py|overflow.py|abspos.py|fixcheck.py http://127.0.0.1:522x/ …
uv run … python -I scripts/wig_probe.py|verify_review.py|chip_contrast.py …   # 리뷰 지적 대조
uv run … python -I scripts/cv_tr.py                                    # content-visibility, tr vs div
```
