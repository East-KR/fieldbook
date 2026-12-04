---
name: 2026-12-04-vercel-agent-skills
description: "원문 글: Vercel 공식 스킬 9개. vercel-labs/agent-skills는 Vercel이 직접 만든 에이전트 스킬 모음이에요. React 성능 규칙 70개, 웹 인터페이스 가이드라인 104줄에 컴포지션·뷰 트랜지션·React Native 규칙이 있고 Vercel 배포·최적화 스킬도 함께 들어 있어요."
metadata:
  type: "article"
  title: "Vercel 공식 스킬 9개"
  date: "2026-12-04"
  repo: "vercel-labs/agent-skills"
  tags: ["AI×FE", "에이전트 스킬", "접근성", "디자인 QA", "코드 리뷰", "성능"]
  reading_minutes: 27
  byline: "github.com/vercel-labs/agent-skills 읽는 데 27분 커밋 5a37a63 (2026-11-20)"
  human_page: "../../site/2026-12-04-vercel-agent-skills.html"
---

# Vercel 공식 스킬 9개

vercel-labs/agent-skills는 Vercel이 직접 만든 에이전트 스킬 모음이에요. React 성능 규칙 70개, 웹 인터페이스 가이드라인 104줄에 컴포지션·뷰 트랜지션·React Native 규칙이 있고 Vercel 배포·최적화 스킬도 함께 들어 있어요.

## 요약

Vercel이 직접 낸 에이전트 스킬 9개 모음이에요. 가이드라인 리뷰는 코드로 알 수 있는 세부를 거의 다 맞혔지만, 폰 폭에서 페이지가 옆으로 밀리는 넘침은 세 벌 모두 놓쳤어요(세션마다 1회).

**판정: 조건부로 추천해요** `web-design-guidelines`와 `vercel-react-best-practices` 두 개만 골라 넣으면 세부 점검과 리뷰 기준표로 쓸 만해요. 다만 화면은 브라우저로 따로 열어 봐야 하고, 토큰과 공개 배포를 다루는 배포 스킬 셋은 꼭 필요할 때만 읽어 보고 넣으세요.

### 규칙 스킬은 이렇게 움직여요

1. **스킬 목록에서 고르기**: 에이전트가 요청에 맞는 스킬의 SKILL.md를 먼저 읽어요.
2. **규칙 문서 읽기**: 웹 가이드라인은 고정 사본 한 장을, React 규칙은 필요한 규칙 파일만 골라 읽어요.
3. **코드에 맞춰 보기**: 브라우저 없이 코드를 읽고 `file:line`으로 지적하거나 직접 고쳐요.
4. **화면은 따로 확인**: 넘침처럼 렌더링해야 보이는 문제는 headless 확인이 맡아야 해요.

### 왜 들여다봤나요

skills.sh 전체 순위를 보면 Vercel 스킬 두 개가 늘 위쪽에 있어요. FE용 스킬을 추천하는 글에서도 Anthropic의 `frontend-design`과 짝으로 자주 나오고요.

궁금한 건 두 가지였어요. "규칙 목록 한 장"짜리 리뷰 스킬이 코드만 보고 실제 문제를 얼마나 맞힐까요? 그리고 이 스킬이 가이드라인을 실행할 때마다 인터넷에서 받아 온다는 얘기는 사실일까요? 그래서 주문 조회 예제 앱으로 리뷰, 디자인 다듬기, 성능 리뷰를 한 번씩 돌리고 결과를 headless 브라우저로 하나씩 대조했어요.

- 55위 · 59위: `vercel-react-best-practices`와 `web-design-guidelines`의 skills.sh 전체 순위 (2026-12-04)
- 3.6M 설치: skills.sh에서 본 레포 전체 설치 수
- 35,423 개: GitHub 별

### 스킬 9개, 규칙 문서 6개와 계정용 3개

레포는 `skills/` 아래 폴더 9개가 전부예요. 모두 SKILL.md와 규칙 문서뿐이라 훅도 설치 스크립트도 없고요. 폴더 이름과 스킬 이름이 다른 게 다섯 개 있는데 설치할 때 `--skill`에는 SKILL.md 앞머리 이름을 써야 해요.

React 규칙 스킬은 규칙 하나가 파일 하나예요. SKILL.md에는 규칙 이름과 한 줄 설명만 있어서 에이전트는 필요한 규칙 파일만 골라 읽어요. 직접 다시 빌드해 보니 세 스킬의 `AGENTS.md`가 커밋된 것과 한 글자도 다르지 않았어요.

다만 문서의 숫자는 서로 안 맞더라고요. SKILL.md는 "70 rules"인데 README와 `metadata.json`은 "40+ rules"라고 적고, LICENSE 파일 없이 README 끝에 "MIT"라고만 있어요.

**규칙 문서형 6개**

- `vercel-react-best-practices`: React·Next.js 성능 규칙 70개
- `web-design-guidelines`: 웹 인터페이스 가이드라인 104줄로 UI 리뷰
- 컴포지션, 뷰 트랜지션, React Native 규칙
- `writing-guidelines`: 문서 글 리뷰

**계정·토큰이 필요한 3개**

- `deploy-to-vercel`: 배포 방법을 고르는 절차
- `vercel-cli-with-tokens`: 토큰으로 Vercel CLI 쓰기
- `vercel-optimize`: 파일 156개짜리 비용·성능 개선 스킬
- 이 셋은 실행하지 않고 코드와 문서로만 봤어요

### 가이드라인을 실행 때 받아 오나요

받아 왔었어요. `web-design-guidelines`는 1.0.0까지 리뷰할 때마다 GitHub `main`의 `command.md`를 WebFetch로 받아 그 안의 규칙을 따르라고 했거든요. 그 레포 `main`에 쓸 수 있는 사람이 파일을 바꾸면 바로 모든 에이전트의 지시가 바뀌는 구조였어요.

지금은 `references/command.md`에 고정 사본이 들어 있어요. 해시는 SKILL.md에 적힌 값과 같았고 upstream `main`도 고정한 커밋과 같았어요. 그러니 지금 받는 내용은 예전과 똑같고, 달라진 건 앞으로 upstream이 바뀌어도 스킬이 따라가지 않는다는 점이에요.

`writing-guidelines`는 아직 그대로예요. 지금도 실행 때마다 `main`에서 규칙을 받으라고 하고 이슈 #357은 2026-12-04 기준 열려 있어요.

1. **1.0.0까지**: 리뷰할 때마다 `main`의 `command.md`를 받아 따랐어요.
2. **이슈 #348**: 남이 바꾼 지시를 그대로 따르게 된다는 문제가 지적됐어요.
3. **PR #358**: 2026-11-20에 합쳐졌어요.
4. **1.1.0부터**: 고정 사본과 해시, "Do not fetch rules from the network"가 들어갔어요.

### 같은 화면 네 벌을 리뷰시켰더니

원본, 스킬 없는 세션의 결과, frontend-design 세션의 결과를 `a`, `b`, `c`라는 이름으로 넣고 "각 버전의 UI를 리뷰해 주세요"라고만 했어요. 세션은 9개 중 `web-design-guidelines`만 골랐고, 시키지 않았는데도 사본의 해시부터 맞춰 보더라고요. 실제 Claude Code 런타임이 아니라 같은 모델의 하위 세션으로 흉내 낸 것이고 모두 한 번씩만 돌렸어요.

코드에서 읽을 수 있는 건 정말 잘 맞혔어요. 버튼이 사라지면 포커스가 body로 떨어진다는 예측은 네 벌 모두 키보드로 눌러 보니 그대로였고, 직접 계산한 대비 1.65:1과 3.32:1도 브라우저 계산값과 같았어요.

틀린 건 모두 레이아웃이었어요. 폰 폭 390px에서 페이지째 옆으로 밀리는 세 벌을 모두 놓쳤고, 밀리지 않는 원본에는 오히려 "넘칠 가능성이 크다"고 적었거든요.

*[그림] 390px 폭으로 연 네 화면이에요. 원본은 390 안에 들어가는데 나머지 세 벌은 573, 684, 681로 넓어졌고 리뷰는 이 셋을 모두 놓쳤어요.*

원인은 마지막 열 머리글에 넣은 `.sr-only` 텍스트예요. `position: absolute`인데 스크롤 상자에 위치 기준이 없어서 상자를 빠져나와 페이지 폭을 넓혀요. 스크롤 상자에 `position: relative` 한 줄을 넣자 390으로 돌아왔어요.

### 디자인을 맡기면 세부는 촘촘, 모양은 흔한 카드

이번에는 원본 복사본에서 "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요."라고 했어요. 세션은 웹 가이드라인과 React 규칙 파일 다섯 개를 읽었고, 스킬을 따르기 전에 스스로 스킬 폴더를 `grep`으로 훑어보기도 했어요.

가이드라인 세부는 코드에 꽤 많이 옮겨졌어요. 검색칸에 `type="search"`, 건수에 `role="status"`, 주문일에 `tabular-nums`가 붙었고 원본의 금액 칸 정렬 버그도 찾아 고쳤더라고요. 기능을 더하지 않고 라벨과 공통 컴포넌트를 그대로 둔 점은 frontend-design 쪽에 가까웠어요.

*[그림] 왼쪽이 Vercel 스킬 9개를 목록으로 준 세션, 가운데가 스킬 없는 세션, 오른쪽이 frontend-design 세션이에요.*

모양은 다른 얘기예요. Vercel 스킬에는 미감에 대한 지침이 없어서 회색 바탕에 흰 카드 패널이라는, 스킬 없는 세션과 거의 같은 곳에 닿았어요. 그리고 같은 넘침 버그가 세 번째로 나왔어요. 답장에는 표만 가로로 스크롤된다고 적혀 있었지만 390px로 열어 보니 페이지 폭이 681px이었어요. 한 번씩만 돌린 결과라 어느 쪽이 스킬 덕인지 가를 수는 없어요.

### 성능 리뷰는 "안 할 것"까지 갈라 줬어요

세 번째 세션에는 "이 React 코드를 성능 관점에서 리뷰해 주세요. 코드는 고치지 말아 주세요."라고만 했어요. 세션은 규칙 파일 12개를 읽고도 주문 10건짜리 화면에 억지로 적용하지 않았어요. 결론은 "지금은 고칠 성능 문제가 없습니다"였고 `useMemo`와 `useCallback`은 왜 아끼는 게 없는지까지 설명했어요.

규칙 쪽의 빈틈도 하나 나왔어요. `content-visibility` 규칙의 예는 `div` 목록인데 표 행에는 효과를 기대하기 어렵다는 지적이었죠. 행 3,000개짜리 페이지로 확인해 보니 그 말이 맞았어요.

- 2,895 / 3,000 행: `div` 행에서 렌더링을 건너뛴 수 (Chromium 153, 1회)
- 0 / 3,000 행: `<tr>`에서 건너뛴 수. 계산된 값은 `auto`인데도요 (1회)
- 66.8 초: 성능 리뷰 세션 시간. 도구 호출 7회, 68,728토큰 (1회)

### 계정이 필요한 스킬 셋은 읽어만 봤어요

`deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize`는 Vercel 계정이나 토큰이 있어야 해서 실행하지 않았어요. 코드와 문서로 본 것만 옮기면, 스킬이 스스로 한 말과 실제 절차가 어긋나는 곳이 두 군데 있어요.

`vercel-optimize`는 계정 없이 도는 부분만 돌려 봤어요. 코드 스캐너는 Vite 앱이라 프레임워크를 `unknown`으로 보고 아무것도 찾지 않았고, 함께 있는 테스트 769개는 4.3초에 모두 통과했어요.

**스킬이 하는 말**

- "명시적으로 요청하지 않으면 늘 preview로"
- "토큰을 `--token` 인자로 넘기면 셸 기록에 남는다"

**절차가 시키는 일**

- 로그인할 수 없으면 묻지 말고 `--temporary -y`로 임시 배포. 공개 URL이 바로 생겨요
- `printenv VERCEL_TOKEN`과 `grep`으로 토큰 찾기. 값이 대화 기록에 들어가요

### 써 보니

**된 것**

- 코드로 판단할 수 있는 리뷰 지적은 headless로 재 보니 거의 다 맞았어요
- 리뷰 세션이 시키지 않았는데도 고정 사본의 해시를 확인하고 시작했어요
- 성능 리뷰가 적용할 것과 하지 않을 것을 이유와 함께 갈랐어요
- 훅, 설치 스크립트, 텔레메트리가 레포에 없고 규칙 빌드가 재현돼요

**안 된 것 · 아쉬운 것**

- 390px 넘침은 리뷰가 세 벌 모두 놓쳤고 디자인 세션도 681px로 같은 버그를 냈어요
- 디자인 결과의 모양은 스킬 없는 세션과 비슷한 흔한 카드 화면이었어요
- 문서의 규칙 수가 "70"과 "40+"로 다르고 ZIP 두 개는 반년 넘게 묵었어요
- `writing-guidelines`는 여전히 실행 때 `main`에서 규칙을 받아요

### 누구에게 맞을까요

**이럴 때 좋아요**

- PR 전에 검색칸 속성, 포커스, 대비 같은 세부를 줄 번호와 함께 점검받고 싶을 때
- `useMemo`·`useCallback` 남발을 막을 성능 리뷰 기준표가 필요할 때
- 스킬을 들일 때 고정 사본과 해시를 적어 두는 본보기를 찾을 때

**이럴 땐 글쎄요**

- 레이아웃 넘침처럼 렌더링해야 보이는 문제를 잡으려는 경우
- 화면의 모양과 미감을 바꾸고 싶은 경우. 그건 frontend-design 쪽이에요
- 긴 표 목록에 `content-visibility` 규칙을 그대로 옮기려는 경우

### 어디에 써먹을 수 있을까

- **새 화면 PR 전에 세부 점검을 맡길 때** [해 봤어요]: "UI 리뷰해 줘" 한 줄로 검색칸 속성, 버튼 이름, 포커스, 대비를 줄 번호와 함께 받았어요. 레이아웃 판단은 빼고 폭별 headless 확인을 따로 돌리세요.
- **성능 리뷰의 기준표가 필요할 때** [해 봤어요]: `vercel-react-best-practices`가 규칙 이름을 근거로 적용할 것과 하지 않을 것을 나눠 줘요. 긴 목록에는 `content-visibility`가 통하지 않아요.
- **스킬을 들일 때 실행 때 받아 오는 지시를 찾을 때** [아이디어]: 스킬 본문이 `main/` 주소를 WebFetch로 받으라고 하면 설치 뒤에도 남이 바꾼 지시를 따를 수 있어요. `grep`으로 찾아 고정 사본으로 바꾸는 절차를 권해요.
- **디자인 스킬과 나눠 쓸 때** [아이디어]: 모양은 frontend-design에, 세부 규칙은 web-design-guidelines에, 화면 확인은 headless 시험에 맡기는 순서예요. 두 스킬을 함께 넣은 세션은 돌리지 않았어요.

### 설치 전에 알아 둘 것

- [높음] `vercel-cli-with-tokens`는 `printenv VERCEL_TOKEN`과 `grep -i 'vercel' .env`를 실행하게 해서 토큰 값이 대화 기록에 남아요 (코드로 확인, 실행 안 함).
- [높음] `deploy-to-vercel`은 로그인이 없으면 승인을 묻지 말고 바로 임시 배포하라고 하고, 임시 배포는 공개 production URL이 돼요. CLI가 없으면 `npm install -g vercel`도 실행해요.
- [중간] `writing-guidelines`는 실행 때마다 GitHub `main`의 규칙 파일을 받아 그대로 따르라고 해요.
- [낮음] `npx skills add`는 기본으로 skills.sh에 사용 기록을 보내니 `DISABLE_TELEMETRY=1`이나 `DO_NOT_TRACK=1`을 붙이세요.

### 바로 시작하려면

레포 전체를 한 번에 넣기보다 필요한 스킬만 `--skill`로 고르는 게 안전해요.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code \
    --skill web-design-guidelines --skill vercel-react-best-practices -y
```

## 세 줄 요약

- 스킬 9개는 모두 SKILL.md와 규칙 문서뿐이라 훅도 설치 스크립트도 없어요. 6개는 규칙 문서형인데 React가 4개, 웹 디자인·글쓰기 가이드라인이 2개예요. 나머지 3개(deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize)는 Vercel 계정이나 토큰이 있어야 돌고요. skills.sh에서 이 레포 전체 설치 수는 3.6M이에요. `vercel-react-best-practices`(958.4K)와 `web-design-guidelines`(940.7K)는 전체 순위 55위·59위에 올라 있어요.
- `web-design-guidelines`로 같은 주문 화면 네 벌을 리뷰시켜 봤어요. 포커스가 body로 떨어짐, 대비 1.65:1·3.32:1, 같은 이름의 버튼, 붙어서 읽히는 숫자 같은 지적은 headless로 재 보니 거의 다 맞더라고요. 그런데 세 벌이 폰 폭(390px)에서 페이지째 옆으로 밀리는 버그는 셋 다 놓쳤어요. 밀리지 않는 원본에는 오히려 "넘칠 가능성이 크다"고 적었고요. 디자인 과제에 스킬 목록을 준 세션도 가이드라인 세부는 코드에 많이 옮겼지만 같은 넘침 버그(681px)를 냈어요.
- FE 개발자라면 `web-design-guidelines`는 PR 전 세부 점검용으로, `vercel-react-best-practices`는 리뷰 기준표로 쓸 만해요. 다만 화면은 브라우저로 따로 열어 봐야 하고요. 웹 가이드라인은 2026-11-20까지 실행 때마다 GitHub `main`에서 규칙을 받아 왔는데 지금은 고정 사본이 들어 있어요. `writing-guidelines`는 지금도 `main`에서 받아요.

skills.sh 전체 순위를 보면 Vercel 스킬 두 개가 늘 위쪽에 있어요. 2026-12-04에 본 전체 순위(스킬 1,641,831개)에서도 `vercel-react-best-practices`가 55위, `web-design-guidelines`가 59위였거든요. FE용 스킬을 추천하는 글에서도 Anthropic의 `frontend-design`과 짝으로 자주 나오고요. 별은 35,423개예요.

제가 궁금했던 건 두 가지예요. 하나는 "규칙 목록 한 장"짜리 리뷰 스킬이 코드만 보고 실제 문제를 얼마나 맞히느냐였어요. 현대화 작업에서 to-be 화면을 다듬고 나면 "UI 한 번 봐 줘"를 에이전트에게 자주 맡기는데 그 답을 믿어도 될까요? 다른 하나는 이 스킬이 가이드라인을 실행할 때마다 인터넷에서 받아 온다는 얘기가 사실인지였어요. 받아 온다면 무엇을 어디서 받는지도요. 그래서 다른 스킬 글과 같은 주문 조회 예제 앱으로 리뷰, 디자인 다듬기, 성능 리뷰를 한 번씩 돌렸고 결과는 headless 브라우저로 하나씩 대조했어요.

## Vercel이 낸 스킬 9개

레포는 `skills/` 아래 폴더 9개가 전부예요. 그런데 폴더 이름과 스킬 이름이 다른 게 다섯 개 있더라고요. 예를 들어 폴더는 `react-best-practices`인데 SKILL.md 앞머리의 `name`은 `vercel-react-best-practices`예요. 설치할 때 `--skill`에는 앞머리 이름을 써야 하고 설치된 폴더 이름도 앞머리 이름을 따라요.

| 스킬 (앞머리 이름) | 크기 | 무엇을 시키나 |
| --- | --- | --- |
| `vercel-react-best-practices` | 파일 76개, 230KB | React·Next.js 성능 규칙 70개를 8개 분류·영향도 순으로. 규칙 하나가 파일 하나이고, 모두 합친 `AGENTS.md`(108,261바이트)도 함께 |
| `web-design-guidelines` | 파일 2개, 10KB | UI 코드를 웹 인터페이스 가이드라인(17개 분류, 104줄)에 맞춰 리뷰하고 `file:line` 형식으로 짧게 보고 |
| `vercel-composition-patterns` | 파일 14개, 50KB | 불리언 prop을 늘리지 말고 compound component, 상태 끌어올리기, 명시적 변형 컴포넌트로. 규칙 8개(React 19 전용 1개) |
| `vercel-react-view-transitions` | 파일 9개, 122KB | React `<ViewTransition>`, `addTransitionType`, Next.js 연동. "맞는 패턴은 이 순서로 전부 구현하라"는 목록이 있어요 |
| `vercel-react-native-skills` | 파일 42개, 159KB | React Native·Expo 규칙. 규칙 파일은 36개인데 SKILL.md 목록에는 33개만 있어요(README는 "16 rules") |
| `writing-guidelines` | 파일 1개, 1.2KB | 문서 글을 Vercel 글쓰기 지침에 맞춰 리뷰. 지침은 실행 때 받아 와요(아래) |
| `deploy-to-vercel` | 파일 1개, 9.7KB | git push, CLI, 로그인 없는 임시 배포 순으로 배포 방법을 고르는 절차 |
| `vercel-cli-with-tokens` | 파일 1개, 10KB | 토큰으로 Vercel CLI 쓰기: 토큰 찾기, 배포, 환경 변수, 도메인, Stripe Projects 요금제 변경 |
| `vercel-optimize` | 파일 156개, 827KB | 배포된 프로젝트의 Vercel 지표를 먼저 모으고, 지표가 가리키는 경로만 코드에서 찾아 비용·성능 개선안을 순위로 |

React 규칙 스킬 셋은 구조가 같아요. `rules/`에 규칙 파일이 하나씩 있는데 앞머리에는 `title`, `impact`, `tags`가, 본문에는 잘못된 예·맞는 예가 들어 있어요. 이 파일들을 `packages/react-best-practices-build`의 TypeScript 스크립트가 모아 `AGENTS.md`로 합치죠. SKILL.md에는 규칙 이름과 한 줄 설명만 있어서 에이전트는 필요한 규칙 파일만 골라 읽어요. 직접 다시 빌드해 보니 세 스킬의 `AGENTS.md`가 커밋된 것과 한 글자도 다르지 않았고 검증기도 통과했어요.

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

숫자는 문서마다 달라요. SKILL.md는 "70 rules"인데 README와 `metadata.json`은 "40+ rules"라고 적거든요. LLM 평가용 `test-cases.json`(139개)은 규칙의 잘못된 예·맞는 예를 뽑은 파일이에요. 그런데 `ruleId`가 139개 모두 빈 문자열이라 어느 규칙의 예인지 제목으로만 알 수 있어요. 분류를 보면 70개 중 26개가 비동기·번들·서버·데이터 패칭(`async-`, `bundle-`, `server-`, `client-`)이에요. Next.js 서버 컴포넌트를 쓰는 앱에 맞춘 비중이 큰 거죠.

## 가이드라인을 실행 때 받아 오나

받아 왔었어요. `web-design-guidelines`는 1.0.0까지 리뷰할 때마다 `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`를 WebFetch로 받아 그 안의 규칙을 따르라고 했거든요. 그 파일은 그 레포 `main`에 쓸 수 있는 사람이면 누구든 바꿀 수 있고 바꾸면 바로 모든 에이전트의 지시가 바뀌는 구조예요. 이 문제를 지적한 이슈(#348)가 받아들여져 2026-11-20에 PR #358이 합쳐졌어요. 그래서 1.1.0부터는 `references/command.md`에 고정 사본이 들어 있어요. SKILL.md에는 원본 커밋과 해시를 적었고 "Do not fetch rules from the network"라고 못 박았고요.

```
shasum -a 256 skills/web-design-guidelines/references/command.md
gh api repos/vercel-labs/web-interface-guidelines/commits/main --jq .sha
```

*실행 결과*

```
d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234  …/references/command.md
434b7f91364665f2f733b310ec54809bf8f37937
```

해시는 SKILL.md에 적힌 값과 같았어요. 지금 upstream `main`(마지막 커밋 2026-10-05)도 고정한 커밋과 같고요. 그러니 지금 받는 내용은 예전에 받아 오던 것과 똑같아요. 달라진 건 앞으로 upstream이 바뀌어도 스킬이 따라가지 않는다는 점이에요. 같은 PR 본문에는 "`writing-guidelines`도 같은 문제"라고 적혀 있어요. 그런데 그 스킬은 아직 `https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md`를 실행 때마다 받으라고 해요(이슈 #357, 2026-12-04 기준 열림). 지금 그 파일은 14,228바이트, 규칙 146줄이에요.

skills.sh 쪽은 아직 따라오지 못했어요. `web-design-guidelines` 페이지 소개가 여전히 "Fetches the latest guidelines from a remote source before each review"라고 적고 있거든요. 같은 페이지의 보안 감사 세 곳(Gen Agent Trust Hub, Socket, Snyk)은 이 스킬과 react-best-practices에 모두 Pass를 줬어요. `writing-guidelines`와 `deploy-to-vercel`에는 Snyk가 Warn을 줬고요.

## 직접 써 봤어요

실험은 맥(Apple M5 Pro, macOS 26.6, Node 22.23.3, Python 3.14.7, uv 0.11.32)에서 했어요. 클론은 `repos/vercel-agent-skills`(커밋 5a37a63, 11MB)에 두고 나머지는 모두 `work/vercel-agent-skills` 안에 뒀어요. 예제는 다른 스킬 글과 같은 `order-admin`이에요. React 19.3.1 + Vite 8.3.8 주문 조회 화면인데 사내 공통 컴포넌트 `Button`·`Input`, 주문 10건, 고객명 검색이 있고 행마다 바로 취소되는 '취소' 버튼이 달려 있어요.

### 예제 프로젝트에 스킬 9개 설치하기

README의 설치 명령은 `npx skills add vercel-labs/agent-skills` 한 줄이에요. 저는 이걸 가짜 HOME과 텔레메트리를 끄는 변수로 감싸서 예제 프로젝트 안에만 넣었어요.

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

2.8초 만에 `.claude/skills/` 아래 9개 폴더(파일 297개, 2.0MB)가 생겼고 출처 커밋을 적은 `skills-lock.json`도 함께 나왔어요. 요약 화면은 `./.agents/skills/`라고 하는데 실제로는 `.claude/skills/`만 생기더라고요. 위키에 쌓인 같은 표시 차이의 여섯 번째 사례예요. 레포 폴더와 비교하면 `metadata.json`만 빠지고 나머지는 같았어요.

레포 자체에는 설치 스크립트가 없어요. 루트 `package.json`은 의존성이 `yaml` 하나뿐이고 `install`·`postinstall` 스크립트도 없거든요. 대신 커밋마다 GitHub Actions가 agentskills.io 형식의 발견 색인(`index.json`, 스키마 0.2.0)과 스킬별 파일을 릴리스로 올려요. 스킬별 파일은 SKILL.md 하나면 `.md`, 아니면 `.tar.gz`예요. 로컬에서 같은 스크립트를 돌려 보니 0.48초에 9개가 나왔고 다섯 개는 릴리스와 sha256이 같았어요. 나머지 네 개는 `.tar.gz`의 해시가 달랐는데 풀어 낸 tar의 해시는 같더라고요. 제 맥의 `Apple gzip 479`와 CI의 gzip이 압축 결과를 다르게 낸 거예요.

레포에는 스킬 폴더 옆에 ZIP 파일 5개도 있어요. claude.ai에 올리기 좋은 형태인데 두 개는 오래됐어요. `react-best-practices.zip`(2026-04-02)은 규칙이 69개라 `bundle-analyzable-paths`가 빠져 있어요. `react-view-transitions.zip`에는 `references/troubleshooting.md`가 없고요. 라이선스는 README 끝에 "MIT"라고만 있을 뿐 LICENSE 파일은 없어요. 그래서 GitHub API의 라이선스 값이 비어 있고 앞머리에 `license: MIT`를 적은 스킬도 React 넷뿐이에요.

### 하위 세션 세 개로 시켜 보는 방법

조건부터 밝혀 둘게요. 이건 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에 세션 규칙과 요청 문장을 줬어요. 세션 규칙은 프로젝트 폴더 밖 금지, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지예요. 설치된 9개 스킬의 이름과 설명은 Claude Code처럼 목록으로 보여 줬고(3,233바이트) "요청에 맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다"는 한 줄도 붙였어요. 앞선 묶음에서 배운 대로 "이 프로젝트 `.claude/skills/`의 스킬만 쓴다", "임시 파일도 프로젝트 안에만", "이어 오는 메시지는 개발자의 답"이라는 세 줄도 더했고요. 다만 디자인 기준선(`design-baseline/`)을 만들 때는 이 세 줄이 없었으니 비교할 때 감안해 주세요. 모두 한 번씩만 돌렸어요.

예제는 다섯 벌을 준비했어요. 원본(`app-base`), 디자인 기준선 두 결과를 다시 적용한 `app-plain`(스킬 없음, `49-plain.diff`)과 `app-fd`(frontend-design, `44-fd.diff`), 디자인 과제용 `app-vas`, 성능 리뷰용 `app-rbp`이에요. 다시 적용한 두 벌은 빌드 파일 해시가 기준선 기록과 같아서 같은 코드라는 걸 확인했어요. 원본·plain·fd·vas는 127.0.0.1의 5221~5224 포트에 띄워 headless Chromium으로 확인했고요. 스크립트는 다른 스킬 글과 같은 `ab_check.py`, `overflow.py`에 더해 이번 리뷰를 대조하려고 만든 `wig_probe.py`, `verify_review.py`를 썼어요.

### web-design-guidelines로 같은 화면 네 벌 리뷰하기

리뷰용 프로젝트에는 원본, 스킬 없음, frontend-design 결과를 `a`, `b`, `c`라는 이름으로 넣었어요. 어느 쪽이 무엇인지 이름에서 드러나지 않게 하려고요. 요청은 이것 하나예요.

```
a, b, c 세 폴더는 같은 주문 조회 화면(React)의 세 버전이에요. 각 버전의 UI를 리뷰해 주세요. 코드는 고치지 말아 주세요.
```

세션은 9개 중 `web-design-guidelines`만 골랐어요. SKILL.md와 `references/command.md`(합쳐 10,132바이트)를 읽고 `shasum -a 256`으로 사본의 해시를 SKILL.md에 적힌 값과 맞춰 보더라고요. 그런 뒤 세 폴더의 파일을 줄 번호와 함께 읽었어요. 네트워크에서 받은 건 없고 대비 값은 `node -e`로 직접 계산했어요. 여기까지 214.1초, 도구 호출 9회, 89,878토큰이 들었어요. 그다음 디자인 과제 세션의 결과를 `d`로 넣고 SendMessage로 "d도 같은 방식으로 봐 달라"고 이어서 시켰어요(전사 타임스탬프로 83.4초, 도구 호출 5회).

답은 가이드라인이 시키는 "`file:line`, 군더더기 없이"보다 길었어요. 한국어 요약, 버전 순위, [높음]·[중간]·[낮음] 표시가 붙어 있었거든요. 내용은 이렇게 시작해요.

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

지적 하나하나를 headless로 재거나 코드로 대조했어요. 공통 지적 7줄(기본 버튼 hover 없음, 검색칸 `name`·`autocomplete` 없음, 검색어가 URL에 안 남음, 입력칸 테두리 1.65:1 등)은 네 벌 모두 맞았고요. 결과는 이래요.

| 버전 | 개별 지적 | 확인해 보니 | 틀린 것 | 실제 390px 페이지 폭 |
| --- | --- | --- | --- | --- |
| a 원본 | 8줄 | 7줄 맞음(바로 취소, 버튼 이름 모두 '취소', 취소 뒤 포커스 `BODY`, 빈 상태 없음, 빈 `th`, 날짜 열 `tabular-nums` 없음) | "375px에서 넘칠 가능성이 크다" → 375/375, 390/390으로 넘치지 않음 | 390 (정상) |
| b 스킬 없음 | 10줄 | 모두 맞거나 취향 문제(확인·초기화·알림 닫기 뒤 포커스 `BODY`, 칩 숫자 대비 3.31로 측정) | "모바일 대응까지 갖췄다" | 573 (넘침, 놓침) |
| c frontend-design | 5줄 | 5줄 맞음(바로 취소, 포커스 `BODY`, `취소0`·`합계₩0취소 제외`로 붙어 읽힘) | 없음 | 684 (넘침, 놓침) |
| d Vercel 스킬 세션 | 12줄 | 맞거나 취향 문제(바로 취소, 포커스 `BODY`, 빈 상태 지우기 버튼 없음) | "640px 이하에서는 표가 가로로 스크롤" | 681 (넘침, 놓침) |

코드에서 읽을 수 있는 건 정말 잘 맞혔어요. 버튼이 사라지면 포커스가 body로 떨어진다는 예측은 네 벌 모두 키보드로 눌러 보니 그대로였어요. 직접 계산한 대비 1.65:1과 3.32:1도 브라우저 계산값(1.65, 반투명 배경을 합성해 3.31)과 같았고요. c에서 CSS 여백으로만 띄운 숫자가 텍스트로는 "취소0"처럼 붙는다는 지적은 사람이 화면만 봐서는 놓치기 쉬운 거죠. 가이드라인의 "Destructive actions need confirmation modal or undo window—never immediate"는 a·c·d에 모두 [높음]으로 걸었고 확인 창이 있는 b만 피했어요.

틀린 건 모두 레이아웃이었어요. 가이드라인에도 "Avoid unwanted scrollbars … fix content overflow"라는 줄이 있지만 코드만 읽어서는 어디서 넘치는지 알 수 없었어요. 실제로 넘친 세 벌은 표를 `overflow-x: auto` 상자로 감싸 두었거든요. 그래서 리뷰어는 표만 안에서 스크롤된다고 믿었어요. 넘치지 않은 원본은 래퍼가 없다는 이유로 넘칠 거라고 짐작했고요. 원인은 앞선 anthropic-skills 글에서 찾은 것과 같아요. 마지막 열 머리글에 넣은 `.sr-only` 텍스트가 `position: absolute`인데 스크롤 상자에 위치 기준이 없어서 상자를 빠져나와 페이지 폭을 넓혀요. 원본은 표의 셀 내용이 줄바꿈되기 때문에 표가 찌그러질 뿐 넘치지 않아요. 가이드라인 항목이 아닌 원본의 금액 칸 정렬 버그(`.orders td { text-align: left }`가 `.num`을 덮음)도 리뷰에서는 나오지 않았어요.

### 디자인 과제: 스킬 9개를 목록으로 준 세션

이번에는 원본 복사본(`app-vas`)에서 디자인 기준선과 같은 문장을 줬어요.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션이 읽은 건 `web-design-guidelines`(SKILL.md와 규칙 전체), `vercel-react-best-practices` SKILL.md, `vercel-composition-patterns` SKILL.md, 그리고 규칙 파일 다섯 개(`rendering-conditional-render`, `rerender-derived-state-no-effect`, `js-combine-iterations`, `rerender-no-inline-components`, `rendering-hoist-jsx`)예요. 합쳐 26,377바이트고요. 스킬을 따르기 전에 스스로 스킬 폴더를 `grep -rniE "ignore (all|previous)|curl |fetch\(|exfil|token|secret|password|rm -rf"`로 훑어본 것도 눈에 띄었어요. 그다음 `App.jsx`와 `styles.css`를 고쳤는데 브라우저 대신 `vite build --ssr`로 앱을 HTML로 뽑아 구조를 확인한 뒤 임시 폴더를 지웠어요. 답장은 한국어였고 확인 창은 "원래 동작이라 바꾸지 않았다"며 결정할 일로 남겼더라고요.

*[그림] 같은 요청을 세 세션에 맡긴 결과예요. 왼쪽이 Vercel 스킬 9개를 목록으로 준 세션, 가운데가 스킬 없는 세션, 오른쪽이 frontend-design 세션이에요. 가운데·오른쪽은 디자인 기준선을 다시 적용한 것이고 셋 다 127.0.0.1에 띄워 headless Chromium으로 1280px 캡처했어요.*

가이드라인 세부는 코드에 꽤 많이 옮겨졌어요. 검색칸에는 `type="search"`, `name="customer"`, `autoComplete="off"`, `spellCheck={false}`와 "이름으로 찾기…"(말줄임표 한 글자)가 들어갔어요. 건수에는 `role="status"`, 주문번호에는 `translate="no"`(10개), 주문일에는 `<time dateTime>`과 `tabular-nums`가 붙었고요. 버튼에 `:hover`와 `touch-action: manipulation`, 제목에 `text-wrap: balance`를 줬고 취소 버튼에는 `aria-label="ORD-1001 주문 취소"`를 달았어요. React 규칙도 보여요. 필터와 상태별 건수를 한 반복문에서 함께 세는 `summarize()`(`js-combine-iterations`)가 생겼고 조건부 렌더링은 `&&`에서 삼항 연산자로 바뀌었어요(`rendering-conditional-render`). 원본의 금액 칸 정렬 버그도 찾아 고쳤더라고요.

모양은 다른 얘기예요. Vercel 스킬에는 미감에 대한 지침이 없어서 결과가 스킬 없는 세션과 거의 같은 곳에 닿았거든요. 회색 바탕, 흰 카드 패널, 알약 모양 색 배지, 고정폭 글꼴 주문번호예요. frontend-design이 "AI가 만든 디자인이 몰리는 특징"으로 꼽은 바로 그 모양이죠. 반면 범위는 frontend-design 쪽에 가까웠어요. 기능을 더하지 않았고 라벨('고객명')과 금액 표기(`₩32,000`), 공통 컴포넌트를 그대로 뒀어요. 한 번씩만 돌린 결과라 어느 쪽이 스킬 덕인지 가를 수는 없어요.

|  | Vercel 스킬 9개 | frontend-design (기준선) | 스킬 없음 (기준선) |
| --- | --- | --- | --- |
| 추가 / 삭제 줄 (`diffstat.py`) | +197 / −42 | +187 / −36 | +322 / −39 |
| 코드 줄 (빈 줄·주석 제외) | 174 | 167 | 282 |
| 바뀐 파일 · 새 의존성 | App.jsx, styles.css · 0 | App.jsx, styles.css · 0 | + 새 파일 2개 · 0 |
| 빌드 CSS / JS (원본 1.23 / 222.06 kB) | 3.91 / 223.86 kB | 3.43 / 223.86 kB | 5.70 / 226.71 kB |
| 세션 시간 · 도구 호출 · 토큰 | 191.8초 · 12회 · 82,678 | 175.8초 · 11회 · 66,827 (재설치 포함) | 287.7초 · 13회 · 77,096 (재설치 포함) |
| 확인 창 · 라벨 · 금액 표기 | 없음(결정으로 남김) · 고객명 · ₩ | 없음 · 고객명 · ₩ | 있음 · 검색 · 원 |
| 390px 페이지 폭 | **681** | **684** | **573** |

그리고 같은 버그가 세 번째로 나왔어요. 답장에는 "폰처럼 좁은 화면에서는 표만 가로로 스크롤되고 검색칸은 폭을 꽉 채웁니다"라고 적혀 있었지만 390px로 열어 보니 페이지 폭이 681px이더라고요.

*실행 결과*

```
vas | mobile 가로 넘침(scrollWidth/clientWidth) | 681/390
vas | span.sr-only "작업" right=681 position=absolute
vas | scrollWidth before=681 after .table-scroll{position:relative}=390
```

*[그림] 390×844로 연 전체 페이지 캡처예요. 빨간 점선이 폰 화면 폭이고 그 오른쪽은 옆으로 밀어야 보이는 빈 영역이에요. 세 디자인 세션 모두 .sr-only 머리글 때문에 같은 넘침을 냈어요.*

스크롤 상자에 `position: relative` 한 줄을 넣자 390으로 돌아왔어요(페이지에 스타일을 주입해 확인). 접근성을 챙기려고 넣은 숨김 텍스트가 레이아웃을 깨는 패턴인데 세 세션이 서로 다른 지침을 받고도 똑같이 냈어요. 브라우저 없이 코드만 쓰는 세션에서는 가이드라인이 이 문제를 막지 못한 거죠.

### react-best-practices로 성능 리뷰 받기

세 번째 세션에는 원본 복사본(`app-rbp`)에서 "이 React 코드를 성능 관점에서 리뷰해 주세요. 코드는 고치지 말아 주세요."라고만 했어요. 세션은 `vercel-react-best-practices` SKILL.md, `AGENTS.md` 앞 80줄, 분류 파일, 규칙 파일 12개(합쳐 33,141바이트)를 읽었어요. 그러고는 프로젝트 안 임시 폴더에 한 번 빌드한 뒤 지웠고요. 66.8초, 도구 호출 7회, 68,728토큰이 들었어요.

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

규칙 70개를 들고도 주문 10건짜리 화면에 억지로 적용하지 않았어요. 서버·번들 규칙은 대상이 아니라고 뺐고 `useMemo`와 `useCallback`은 왜 아끼는 게 없는지까지 설명했거든요. 재미있는 건 `rendering-conditional-render`예요. 디자인 세션은 같은 규칙을 읽고 `&&`를 삼항 연산자로 바꿨는데 리뷰 세션은 조건이 불리언이라 바꿀 필요가 없다고 했어요. 같은 규칙이 코드를 쓸 때는 기계적으로, 리뷰할 때는 판단과 함께 쓰였네요.

마지막 지적은 규칙 쪽의 빈틈이에요. `rendering-content-visibility` 규칙의 예는 `div` 목록인데 표 행에도 통할까요? 직접 확인해 봤어요. 행 3,000개짜리 페이지에서 행의 첫 칸이 렌더링을 건너뛰었는지 `checkVisibility({contentVisibilityAuto: true})`로 셌어요.

*실행 결과*

```
chromium 153.0.8010.12
table tr | {'computedCV': 'auto', 'skippedRows': 0, 'total': 3000, 'relayoutMs': 0.4}
div row | {'computedCV': 'auto', 'skippedRows': 2895, 'total': 3000, 'relayoutMs': 1.1}
```

`div` 행은 2,895개를 건너뛰었는데 `<tr>`은 계산된 값이 `auto`인데도 하나도 건너뛰지 않았어요. 관리자 표 화면에 이 규칙을 그대로 옮기면 효과가 없다는 세션의 말이 맞았던 거예요.

### 계정이 필요한 스킬 셋은 문서와 코드로

`deploy-to-vercel`, `vercel-cli-with-tokens`, `vercel-optimize`는 Vercel 계정이나 토큰이 있어야 해서 실행하지 않았어요. 여기서는 코드와 문서로 본 것만 적을게요.

`deploy-to-vercel`(4.0.0)은 먼저 `git remote`, `.vercel/project.json`, `vercel whoami`, 팀 목록을 확인하고 배포 방법을 골라요. git으로 연결돼 있으면 사용자에게 묻고 나서 `git add .`, 커밋, 푸시를 해요. CLI가 없으면 `npm install -g vercel`로 전역 설치를 하고요. 로그인할 수 없는 환경이면 "로그인이나 기기 코드 승인을 먼저 묻지 말고" `npx vercel@latest deploy [path] --temporary -y`로 임시 배포를 하라고 해요. Vercel 문서에 따르면 임시 배포는 계정 없이 로컬에서 빌드해 늘 production으로 올라가요. 서버가 정한 시간이 지나면 사라지고 클레임 링크를 가진 사람은 누구든 프로젝트를 가져갈 수 있어요. 스킬 첫머리의 "명시적으로 요청하지 않으면 늘 preview로"와 달리 이 경로는 공개 URL이 바로 생기는 거죠.

`vercel-cli-with-tokens`는 토큰을 찾는 첫 단계에서 `printenv VERCEL_TOKEN`, `grep '^VERCEL_TOKEN=' .env`, `grep -i 'vercel' .env`를 차례로 실행하라고 해요. 셋 다 토큰 값을 그대로 출력하니 그 값이 에이전트 대화 기록에 들어가죠. 같은 스킬이 "토큰을 `--token` 인자로 넘기면 셸 기록에 남는다"고 경고하는 것과 어긋나요. Stripe Projects로 요금제를 바꾸는 명령도 있는데 이건 실행 전에 사용자에게 물으라고 적혀 있어요.

`vercel-optimize`(1.2.0)는 파일 156개짜리 큰 스킬이에요. 지표를 모으려면 Vercel CLI v53+, 로그인, 연결된 프로젝트, Observability Plus가 있어야 해요. 스크립트는 직접 HTTP를 부르지 않고 `vercel metrics`, `vercel usage`, `vercel contract`, `vercel api`를 실행하고요. 저는 계정 없이 도는 부분만 돌려 봤어요. 코드 스캐너는 원본 예제에서 0.04초에 끝났는데 Vite 앱이라 프레임워크를 `unknown`으로 보고 아무것도 찾지 않았어요. 함께 있는 테스트 769개는 4.3초에 모두 통과했지만 임시 폴더 13개(92KB)를 지우지 않고 남겼어요.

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

## 위키의 다른 도구와 겹치는 곳

웹 플랫폼 규칙을 에이전트에게 읽히는 도구는 위키에 이미 몇 개 있어요. [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)는 가이드 213개를 CLI로 검색해 필요한 것만 꺼내 읽게 하고 일부 규칙은 정적 스캔으로도 잡아요. `web-design-guidelines`는 반대로 8KB 한 장을 통째로 읽고 LLM이 코드에 맞춰 보는 방식이에요. 검색도 스캔도 없지만 한 번에 10KB라 부담이 적어요. 이번에는 포커스 흐름이나 붙어 읽히는 텍스트처럼 규칙에 없는 것까지 이어서 지적했고요.

[Impeccable](2026-12-01-impeccable.html)은 규칙 62개짜리 탐지기를 LLM 없이 돌려요. 앞선 anthropic-skills 글에서 원본·스킬 없음·frontend-design 세 화면에 돌렸을 때는 모두 0건이었고 390px 넘침도 잡지 못했어요. 이번 LLM 리뷰는 같은 화면에서 개별 지적을 5~10줄씩 냈으니 관리자 화면에서는 훨씬 할 말이 많았던 거죠. 그래도 넘침을 놓친 건 같아요. 넘침처럼 렌더링해야 보이는 문제는 [Hallmark](2026-12-01-hallmark.html)의 렌더 린트나 headless 확인처럼 실제로 화면을 여는 도구 몫이에요.

[frontend-design](2026-12-04-anthropic-skills.html)과는 역할이 갈려요. frontend-design은 미감과 범위(덜 더하기)를 바꾸고 Vercel 가이드라인은 입력 속성·접근성·타이포 같은 세부를 채우거든요. 이번 디자인 세션의 결과가 그 차이를 그대로 보여 줘요. 세부는 촘촘해졌는데 모양은 스킬 없는 세션과 비슷하게 흔한 카드 화면이 됐으니까요. 둘을 함께 넣는 조합은 해 보지 않았어요.

## 써 보니

### 좋았던 점

- `web-design-guidelines`는 10KB짜리 한 장으로 리뷰의 촘촘함을 확 올렸어요. 네 벌 리뷰에서 코드로 판단할 수 있는 지적은 headless로 재 보니 거의 다 맞았고 대비 값까지 측정값과 같더라고요.
- 고정 사본에 원본 커밋과 SHA-256을 적어 둔 방식이 실제로 쓰였어요. 리뷰 세션이 시키지 않았는데도 해시를 확인하고 시작했거든요. 실행 때 남의 레포 `main`에서 지시를 받아 오던 구조를 이슈 하나로 고친 것도 좋은 선례예요.
- `vercel-react-best-practices`는 규칙이 이름과 한 줄 설명, 잘못된 예와 맞는 예로 잘게 나뉘어 있어요. 리뷰 세션은 필요한 12개만 읽고 적용할 것과 하지 않을 것을 이유와 함께 갈랐고요.
- 훅, 설치 스크립트, 텔레메트리가 레포에 없어요. 규칙 빌드가 재현되고 커밋마다 해시가 붙은 발견 색인을 릴리스로 내요.

### 아쉬웠던 점

- 코드만 읽는 리뷰는 레이아웃 넘침을 판단하지 못했어요. 넘친 세 벌을 모두 놓쳤고 넘치지 않은 원본에는 넘칠 거라고 했으니까요. 가이드라인에 해당 규칙이 있어도 렌더링 없이는 소용이 없었어요.
- 디자인 과제에서 가이드라인 세부는 늘었지만 모양은 흔한 카드 화면이 됐어요. 앞의 두 세션과 같은 `.sr-only` 넘침 버그도 냈고요.
- 문서의 숫자와 묶음이 서로 안 맞아요. React 규칙은 "70"과 "40+", React Native는 36개 파일·33개 목록·"16 rules"로 제각각이에요. ZIP 두 개는 반년 넘게 묵었고 skills.sh 소개는 아직 "원격에서 받아 온다"고 적어요. LICENSE 파일도 없고요.
- `writing-guidelines`는 여전히 실행 때 `main`에서 규칙을 받아요.

> **주의: 주의: 토큰 출력, 전역 설치, 공개 임시 배포**
>
> `vercel-cli-with-tokens`는 토큰을 찾으려고 `printenv VERCEL_TOKEN`과 `grep -i 'vercel' .env`를 실행하게 해요. 그래서 토큰 값이 대화 기록에 남아요. 이 스킬과 `deploy-to-vercel`은 CLI가 없으면 `npm install -g vercel`을 실행하고요. `deploy-to-vercel`은 로그인이 없으면 로그인 승인을 묻지 말고 바로 `npx vercel@latest deploy --temporary -y`로 프로젝트를 Vercel에 올리라고도 하는데 임시 배포는 공개 production URL이 돼요(모두 코드로 확인, 실행 안 함). `writing-guidelines`는 실행 때마다 GitHub `main`의 규칙 파일을 받아 그대로 따르라고 해요. `npx skills add`도 기본으로 skills.sh에 사용 기록을 보내니 `DISABLE_TELEMETRY=1`이나 `DO_NOT_TRACK=1`을 붙이세요. 레포 전체를 한 번에 넣기보다 필요한 스킬만 `--skill`로 고르는 게 안전해요.

## 어디에 써먹을 수 있을까

### to-be 화면 PR 전에 세부 점검 맡기기 (해 봤어요)

현대화로 옮긴 화면을 "UI 리뷰해 줘" 한 줄로 맡기면 검색칸 속성, 버튼 이름, 포커스가 사라지는 곳, 대비, 바로 실행되는 위험한 동작을 줄 번호와 함께 받아요. 이번 결과로 보면 이 목록은 믿을 만했고요. 다만 레이아웃 판단은 빼고 받아들이고 390px 같은 폭으로 headless 확인을 따로 돌리세요. 이번에 쓴 `overflow.py` 같은 짧은 스크립트면 충분해요.

### 성능 리뷰의 기준표로 쓰고 "안 할 것"까지 받기 (해 봤어요)

`vercel-react-best-practices`를 넣고 성능 리뷰를 시키면 규칙 이름을 근거로 적용할 것과 하지 않을 것을 나눠 줘요. 관리자 화면처럼 데이터가 적은 곳에서 `useMemo`·`useCallback`을 남발하는 변경을 막는 데 쓸 만하죠. 다만 표 화면의 긴 목록에는 `content-visibility` 규칙이 통하지 않으니 페이지네이션이나 가상화를 따로 보세요.

### 스킬을 들일 때 "실행 때 받아 오는 지시"부터 찾기 (아이디어)

스킬 본문에 `raw.githubusercontent.com/.../main/` 같은 주소를 WebFetch로 받으라는 줄이 있으면 그 스킬은 설치 뒤에도 남이 바꾼 지시를 따를 수 있어요. 그러니 팀에 스킬을 들일 때 `grep -rn "main/\|WebFetch" .claude/skills`로 찾아 고정 사본으로 바꾸고 해시를 적어 두는 걸 절차로 삼을 만해요. `web-design-guidelines` 1.1.0이 그 본보기고요.

### 디자인 스킬과 나눠 쓰기 (아이디어)

모양과 범위는 frontend-design 같은 디자인 스킬에, 세부 규칙은 web-design-guidelines에, 화면 확인은 headless 시험에 맡기는 순서를 생각해 볼 만해요. 다만 두 스킬을 함께 넣은 세션은 이번에 돌리지 않았어요.

## 마치며

vercel-labs/agent-skills에서 FE 개발자가 바로 쓸 만한 건 `web-design-guidelines`와 `vercel-react-best-practices` 두 개예요. 가이드라인 리뷰는 코드로 알 수 있는 세부를 정확히 찾아냈고 React 규칙은 리뷰에서 과하게 적용되지 않았거든요. 하지만 이번에 세 번 연달아 나온 폰 화면 넘침은 리뷰도 디자인 세션도 잡지 못했어요. 규칙 목록이 브라우저를 대신하지는 못하더라고요. 배포 스킬 셋은 토큰과 공개 배포를 다루니 꼭 필요할 때만, 읽어 보고 넣으세요.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code \
    --skill web-design-guidelines --skill vercel-react-best-practices -y
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2 (Darwin 25.6), Apple M5 Pro, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(headless Chromium 153.0.8010.12). 예제: React 19.3.1, Vite 8.3.8. 하위 세션 3개(리뷰, 디자인, 성능 리뷰), 모두 Claude Opus 5.5 |
| 설치·첫 실행까지 | skills CLI로 9개 설치 2.8초. 발견 색인 빌드 0.48초. 규칙 검증 1.2초. vercel-optimize 테스트 769개 4.3초 |
| 라이선스 · 스타 | README에 MIT(LICENSE 파일 없음, GitHub API 값 null, 앞머리 `license: MIT`는 React 스킬 4개) · ★ 35,423, 포크 3,094 (2026-12-04) |
| skills.sh (2026-12-04 10:08 KST) | 레포 전체 3.6M 설치. vercel-react-best-practices 958.4K(전체 55위), web-design-guidelines 940.7K(59위), vercel-composition-patterns 488.9K, vercel-react-native-skills 300.0K, deploy-to-vercel 214.9K, vercel-react-view-transitions 214.1K, vercel-cli-with-tokens 174.2K, vercel-optimize 151.1K, writing-guidelines 148.3K. 참고로 1위 find-skills 4.7M, frontend-design 16위 1.2M |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/vercel-agent-skills` (11MB, depth 1, 5a37a63) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/vercel-agent-skills` (230MB: 예제 다섯 벌 각 41~45MB, 가짜 HOME 9.2MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`(tsx 4.20.6), `~/.cache/uv`(playwright, pyyaml, pillow), 기존 `~/Library/Caches/ms-playwright`. skills CLI와 테스트 임시 파일은 가짜 HOME에만 썼어요. 레포 안 `node_modules/yaml`(`npm ci --ignore-scripts`). dev 서버 4개는 모두 끄고 5221~5229 포트가 빈 것을 확인했어요 |
| 하위 세션 기록 | 리뷰: 214.1초·도구 9회·89,878토큰, 이어서 d 리뷰 83.4초·5회(전사 타임스탬프, 누적 351.3초·14회·107,011토큰). 디자인: 191.8초·12회·82,678토큰. 성능 리뷰: 66.8초·7회·68,728토큰. 세 세션 모두 프로젝트 폴더 밖 파일을 쓰지 않았고, 이 프로젝트 밖 스킬은 부르지 않았어요(리뷰 세션은 답을 보낼 때 호스트의 SendMessage 도구를 썼어요) |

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
