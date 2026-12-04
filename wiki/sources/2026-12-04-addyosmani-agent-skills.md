---
name: 2026-12-04-addyosmani-agent-skills
description: "원문 글: Addy Osmani의 agent-skills 26개. 스펙부터 출시까지, 개발 단계마다 시니어 엔지니어가 밟는 절차를 SKILL.md로 적어 둔 에이전트 스킬 모음이에요."
metadata:
  type: "article"
  title: "Addy Osmani의 agent-skills 26개"
  date: "2026-12-04"
  repo: "addyosmani/agent-skills"
  tags: ["AI×FE", "에이전트 스킬", "접근성", "플랜 리뷰"]
  reading_minutes: 25
  byline: "github.com/addyosmani/agent-skills 읽는 데 25분 v0.6.19 · 소스 57d90c8"
  human_page: "../../site/2026-12-04-addyosmani-agent-skills.html"
---

# Addy Osmani의 agent-skills 26개

스펙부터 출시까지, 개발 단계마다 시니어 엔지니어가 밟는 절차를 SKILL.md로 적어 둔 에이전트 스킬 모음이에요.

## 요약

agent-skills는 스펙부터 출시까지 단계마다 시니어 엔지니어의 절차를 SKILL.md로 적어 둔 스킬 26개 모음이에요. 같은 주문 화면 과제를 하위 세션으로 다시 시켜 보니 뼈대는 기준선과 같았고, 차이는 포커스·오류 안내 같은 마무리에서 났어요.

**판정: 조건부로 추천해요** 화면의 접근성·완성도나 스펙·테스트 습관이 중요하다면 frontend-ui-engineering과 spec-driven-development 두 개부터 넣어 볼 만해요. 대신 토큰은 1.7~2.5배, 시간은 3배 넘게 들고 코드도 늘어요. 실제 Claude Code 런타임이 아니라 하위 세션으로 흉내 낸 1회 실험이에요.

### 어떻게 동작하나요

1. **설명만 먼저**: 에이전트는 스킬 26개의 이름과 설명 목록을 보고 과제에 맞는 스킬을 골라요.
2. **SKILL.md 따르기**: 고른 스킬의 절차와 핑계·반박 표, Red Flags를 읽고 그대로 일해요.
3. **`/spec`이면 멈춤**: 코드 전에 SPEC.md와 질문을 쓰고 사람이 승인할 때까지 기다려요.
4. **Verification**: 마지막 체크리스트로 다 됐는지 확인해요.

### 돌아가는 코드와 다 된 화면 사이

코딩 에이전트에게 화면 하나를 맡기면 대개 "돌아가는" 코드가 와요. 그런데 날짜를 거꾸로 넣으면 아무 말 없이 0건이 뜨고, 모달을 닫으면 키보드 포커스가 페이지 맨 위로 사라지곤 하죠. 이런 건 리뷰에서 잡히거나 사용자가 먼저 겪어요.

agent-skills는 이 거리를 절차로 메우려는 스킬 모음이에요. README는 에이전트가 "가장 짧은 길"로 가면서 스펙, 테스트, 보안 리뷰를 건너뛴다고 보거든요. 만든 사람이 Chrome 팀의 Addy Osmani라서 UI, 접근성 같은 FE 쪽 스킬이 특히 궁금했어요.

- 26 개: `skills/` 아래 SKILL.md 수
- 364 KB: SKILL.md 26개를 합친 크기, 가장 큰 것이 22.2KB
- 122,444 개: GitHub 별 (2026-12-04 기준)

### 스킬마다 뼈대가 같아요

모든 SKILL.md가 같은 순서로 적혀 있어요. 눈에 띄는 건 Common Rationalizations인데, 에이전트가 단계를 건너뛸 때 대는 핑계와 그 반박을 모은 표예요. 메타 스킬 using-agent-skills는 "새 기능이면 spec-driven-development, UI면 frontend-ui-engineering" 식의 흐름도로 스킬을 고르게 해 주고요.

스킬 말고도 Claude Code용 명령 10개, 리뷰 페르소나 5개, 체크리스트 7개, 훅 스크립트 3종이 딸려 와요. 라이선스는 MIT예요.

1. **개요**: 무엇을 하는 스킬인지 적어요.
2. **언제 쓰나**: 쓸 때와 쓰지 말 때를 나눠요.
3. **절차**: 시니어가 밟는 순서를 단계로 적어요.
4. **Common Rationalizations**: 건너뛸 때 대는 핑계와 반박 표예요.
5. **Red Flags**: 잘못 가고 있다는 신호를 모아요.
6. **Verification**: 마지막에 다 됐는지 보는 체크리스트예요.

### 예제 프로젝트에만 넣고, 설치물부터 살폈어요

Claude Code 플러그인 설치는 제 에이전트 설정을 바꾸니까 하지 않았어요. 대신 공통 예제 order-admin을 복사해 skills CLI로 26개를 프로젝트 범위로 넣었죠. React 19.3.1과 Vite 8.3.8로 된 주문 조회 화면이에요.

레포 루트에 `package.json`이 없으니 npm 설치 스크립트도 없고, 텔레메트리 코드도 찾지 못했어요. 훅은 `hooks/`에 있지만 플러그인 매니페스트에 연결돼 있지 않더라고요. 다만 skills CLI는 스킬만 옮겨서 `/spec` 같은 명령이나 페르소나는 따라오지 않아요.

레포가 스스로 돌리는 라우팅 검사도 돌려 봤어요. 스킬 설명과 예문이 단어로 얼마나 겹치는지 재는 방식인데, 토크나이저가 a-z와 숫자만 남겨서 한국어 문장은 단어가 하나도 남지 않아요.

- 2.5 초: skills CLI로 26개 설치 (1회)
- 55개 · 708 KB: `.claude/skills/` 아래에 생긴 파일
- 0.05 초: 라우팅 검사 `run-evals.js` 통과 (1회)

### 스킬 목록만 줬더니 frontend-ui-engineering을 골랐어요

실험은 실제 Claude Code 런타임이 아니라 그 흉내예요. Claude Opus 5.5로 새 하위 세션을 띄워 스킬 26개의 이름과 설명 목록을 주고, 맞는 스킬이 있으면 SKILL.md를 먼저 읽으라고 했어요. 스킬 없는 쪽은 Ponytail 글의 기준선을 그대로 썼고요.

기간 필터 과제를 주자 세션은 test-driven-development를 훑은 뒤 frontend-ui-engineering을 읽었어요. 코드 뼈대는 기준선과 같았는데 그 위에 덧붙인 게 많았죠. 거꾸로 된 기간에 오류 문구를 띄우고 `role="alert"`와 `aria-describedby`까지 챙겼어요. 빈 상태 줄, 건수 알림, "기간 초기화" 버튼도 달았는데 일부는 세션도 "요청하지 않은 작은 추가"라고 밝혔어요.

*[그림] 시작일을 종료일보다 늦게 넣은 상태. 기준선은 0건만, 스킬 목록 세션은 오류 문구·빈 결과 줄·초기화 버튼, /spec 세션은 오류 문구만 보여요.*

TDD는 건너뛰었어요. frontend-ui-engineering은 "검사하려고 테스트 러너를 설치하지 말라"고 하고 TDD는 "실패하는 테스트부터"라고 하는데, 세션은 앞쪽을 따랐거든요.

### headless로 견주니 한 줄이 달랐어요

21줄을 확인하는 공통 시나리오 스크립트를 기준선과 스킬 세션 결과에 똑같이 돌렸어요. 20줄이 같았고 딱 한 줄, "주문 취소 뒤 포커스"만 달랐죠. 키보드로 취소하고 Tab을 누르면 기준선은 맨 위 고객명 칸으로 가는데, 스킬 세션은 다음 행의 '취소' 버튼으로 가요.

*[그림] 키보드로 ORD-1003을 취소한 직후. 왼쪽 기준선은 포커스가 <body>로 떨어지고, 오른쪽 스킬 세션은 취소한 행으로 옮겨요.*

그대로 믿기 어려운 말도 있었어요. 세션은 "Tab도 모달 안에서만 돕니다"라고 답했지만 실제로는 기준선처럼 포커스가 브라우저 UI로 나갔다가 돌아오더라고요. 스킬을 넣었다고 "확인했다"는 말까지 정확해지지는 않았던 거죠.

### `/spec`으로 시키면 코드 전에 멈춰요

두 번째 세션에는 같은 과제를 `/spec-driven-development`로 보냈다고 알려 줬어요. 세션은 코드를 건드리지 않은 채 130줄짜리 SPEC.md만 쓰고 멈췄어요. 질문 가운데 둘은 예제 README의 "레거시 화면을 React로 옮기는 중"이라는 한 줄을 보고 레거시 화면의 [조회] 버튼과 기본 기간을 묻는 것이었는데, 현대화 작업에서 빠뜨리기 쉬운 숨은 동작이죠.

승인 뒤에는 스펙에 없는 기능을 넣지 않았어요. 기간 초기화 버튼과 건수 알림은 이유와 함께 "Out of Scope (Deferred)"로 남겼고요. 다만 금지해 둔 `git status`를 실수로 한 번 실행했다고 스스로 털어놨어요.

1. **SPEC.md**: 130줄에 질문 5개와 완료 조건 11개를 적고 멈춰요.
2. **승인**: 개발자 역할로 답하고 한 번에 승인했어요.
3. **계획**: `tasks/plan.md`와 `tasks/todo.md`를 써요.
4. **테스트 먼저**: 설치 없는 `node --test`로 13개를 먼저 썼다고 해요.
5. **구현**: 스펙에 적은 오류 문구까지만 넣어요.

### 감사는 axe가 못 본 문제를 찾았고, 값은 비쌌어요

세 번째 세션에서는 기준선 코드에 accessibility-engineering을 불러 점검만 시켰어요. 취소 뒤 포커스 소실, `role="alert"`와 `aria-live` 없음, 모달 설명 연결 빠짐을 찾아냈는데 제가 Playwright로 다시 확인해 보니 맞더라고요. 같은 화면에 axe-core 4.13.0을 돌리면 위반은 0건이에요. 전부 흐름의 문제라 정적 규칙으로는 안 잡히거든요.

대신 비용이 커요. 스킬 목록 세션은 코드가 과제 1에서 4~5배 늘었고, `/spec` 세션은 과제 1 하나에 6분 21초를 썼어요. 기준선은 같은 과제를 28.6초에 끝냈는데요. 그래서 26개를 다 넣기보다 차이를 낸 스킬부터 골라 넣는 쪽을 권해요.

- 4 건: axe 위반 0건 화면에서 감사 세션이 찾은 흐름 문제 (1회)
- 56,550 → 97,748 토큰: 세션 누적 토큰, 기준선 → 스킬 목록 (1회)
- 109.7 → 348.0 초: 세션 누적 시간, 기준선 → 스킬 목록 (1회)

### 써 보니

**된 것**

- 화면 과제엔 frontend-ui-engineering을 정확히 골랐어요
- 기준선이 놓친 취소 뒤 포커스를 챙겼어요
- `/spec`은 코드 없이 SPEC.md와 질문 5개에서 멈췄어요
- 승인 뒤 설치 없는 `node:test`로 테스트 13개를 먼저 썼어요

**안 된 것 · 아쉬운 것**

- 코드가 늘고 요청하지 않은 기능도 붙었어요
- TDD와 UI 스킬 지시가 부딪혀 테스트를 건너뛰었어요
- 확인 안 한 Tab 동작을 확인한 듯 답했어요
- 레포의 라우팅 평가는 한국어 문장에서 단어가 0개예요

### Ponytail과 나란히 놓고 보면

**Ponytail**

- "덜 짜라"는 규칙 한 장
- 모달 과제 추가 줄 33줄, 기준선보다 줄었어요

**agent-skills**

- "빠뜨리지 말라"는 절차 26장
- 같은 과제 추가 줄 86줄, 기준선보다 늘었어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트가 짠 화면의 접근성을 끌어올리고 싶을 때
- 레거시 화면을 옮기며 숨은 동작을 먼저 묻고 싶을 때
- PR 전에 axe가 못 보는 흐름 문제를 감사할 때

**이럴 땐 글쎄요**

- 토큰과 시간을 아껴야 할 때
- 코드 양을 줄이는 게 목표일 때

### 어디에 써먹을 수 있을까

- **새 화면 과제에 frontend-ui-engineering 하나만 넣을 때** [해 봤어요]: 오류·빈 상태, aria 연결, 포커스 처리가 기본으로 따라와요. 요청 밖 기능이 붙을 수 있어서 리뷰에서 확인해야 해요.
- **옮길 화면마다 /spec으로 숨은 동작을 물을 때** [해 봤어요]: /spec이 조회 버튼과 기본 기간 같은 질문을 먼저 던졌고 완료 조건 11개가 남았어요. 작은 필터 하나에 6분이 넘게 걸렸어요.
- **PR 전에 접근성 감사를 하고 headless로 확인할 때** [해 봤어요]: 감사가 axe가 못 보는 흐름 문제를 잡았고 Playwright로 한 줄씩 맞춰 봤어요. `audit-a11y.sh`는 브라우저 바이너리를 받아야 해요.
- **Ponytail과 짝으로 쓸 때** [아이디어]: Ponytail로 무엇을 쓸지 고르고 Verification 목록으로 다 됐는지 보는 조합이에요. 두 규칙을 같이 켠 결과는 돌려 보지 않았어요.

### 설치 전에 알아 둘 것

- [중간] `audit-a11y.sh`의 `npx --yes`는 chromedriver와 Chrome을 묻지 않고 내려받아요 (npm 메타데이터로 확인, 실행 안 함)
- [중간] 권장 `chrome-devtools-mcp@latest` 설정은 버전이 안 고정되고 사용 통계·CrUX 전송이 켜져 있어요
- [낮음] 선택 훅 `simplify-ignore`는 소스 파일을 고쳐 썼다가 되돌려요. 켜기 전에 커밋해 두세요

### 바로 시작하려면

처음이라면 26개를 다 넣기보다 두 개만 프로젝트 범위로 넣어 보세요.

```
# 예제 프로젝트에 필요한 스킬만 (텔레메트리 끄고, 프로젝트 범위)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code \
    --skill frontend-ui-engineering --skill spec-driven-development -y
# Claude Code 플러그인 (명령 10개와 페르소나까지. 이번에는 실행하지 않았어요)
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## 세 줄 요약

- agent-skills는 Chrome 팀의 Addy Osmani가 만든 스킬 26개 모음이에요. 스펙, 계획, 구현, 테스트, 리뷰, 출시 단계마다 밟을 절차와 함께 "에이전트가 단계를 건너뛸 때 대는 핑계와 반박" 표를 SKILL.md에 담았어요. 설치 스크립트와 텔레메트리는 없고 훅도 기본으로는 연결돼 있지 않아요.
- 같은 React 주문 화면에 기간 필터와 취소 확인 모달을 다시 시켰어요. 스킬 목록만 준 세션은 frontend-ui-engineering을 골라 읽더니 오류 문구·빈 결과 문구·건수 알림·취소 뒤 포커스 이동까지 넣었고, 기준선이 놓친 "주문 취소 뒤 포커스가 사라지는" 문제도 없었어요. 대신 코드가 3~5배 늘고 요청하지 않은 기능까지 붙었죠. /spec으로 시킨 세션은 질문 5개를 담은 SPEC.md부터 쓰고 멈췄다가, 승인 뒤에는 테스트 13개와 꼭 필요한 것만 넣었어요.
- 에이전트가 짠 화면의 접근성과 완성도를 끌어올리고 싶은 FE 개발자나, 작은 기능에도 스펙과 테스트를 남기는 습관을 팀에 들이고 싶은 사람에게 맞아요. 대신 토큰은 1.7~2.5배, 시간은 3배 넘게 더 들어요.

코딩 에이전트에게 화면 하나를 맡기면 대개 "돌아가는" 코드가 와요. 그런데 돌아가는 것과 다 된 것 사이에는 거리가 있어요. 날짜를 거꾸로 넣으면 아무 말 없이 0건이 뜨고 모달을 닫으면 키보드 포커스가 페이지 맨 위로 사라지는 식이죠. 이런 건 리뷰에서 잡히거나, 아니면 사용자가 먼저 겪어요.

agent-skills는 이 거리를 절차로 메우려는 스킬 모음이에요. README는 에이전트가 "가장 짧은 길"로 가면서 스펙, 테스트, 보안 리뷰를 건너뛴다고 봐요. 그 해법으로 시니어가 단계마다 하는 확인을 스킬로 강제한다고 하고요. 별은 2026-12-04 기준 122,444개예요. 만든 사람이 Chrome 팀의 Addy Osmani라서 FE 쪽 스킬이 특히 궁금했어요. UI, 접근성, 웹 성능, DevTools 같은 것들이요.

그래서 [Ponytail 글](2026-12-01-ponytail.html)에서 쓴 주문 조회 예제와 과제를 그대로 가져와 스킬 없이 돌린 기준선과 견줘 봤어요. 결과부터 말하면 화면 동작의 핵심은 같았어요. 차이는 "요청 바깥의 마무리"와 "일하는 순서"에서 크게 났고요.

## 단계마다 절차를 적어 둔 스킬 26개

레포의 중심은 `skills/` 아래 SKILL.md 26개예요. 다 합쳐 364KB이고, 가장 작은 accessibility-engineering이 7.8KB, 가장 큰 constraint-driven-development가 22.2KB예요. 뼈대는 모든 스킬이 같아요. 개요, 언제 쓰나, 절차, **Common Rationalizations**, **Red Flags**가 차례로 오고 마지막에 **Verification** 체크리스트가 붙죠. Common Rationalizations는 에이전트가 단계를 건너뛸 때 대는 핑계와 그 반박을 모은 표예요. 메타 스킬 `using-agent-skills`는 "새 기능이면 spec-driven-development, UI면 frontend-ui-engineering" 식의 흐름도로 스킬을 고르게 해 줘요.

이번에 살펴본 스킬만 추려 보면 이래요. 따옴표 안은 각 SKILL.md에서 그대로 옮긴 문장이에요.

| 스킬 | 무엇을 시키나 |
| --- | --- |
| `spec-driven-development` | 코드 전에 목표·명령·구조·코드 스타일·테스트·경계(Always / Ask first / Never) 여섯 영역의 스펙을 쓴다. 스펙을 저장하면 "STOP YOUR TURN IMMEDIATELY", 사람이 승인한 다음 턴에 계획을 시작한다. |
| `frontend-ui-engineering` | 컴포넌트 구조, 상태 관리 선택, "AI 같은 화면" 피하기 표, WCAG 2.1 AA 접근성, 로딩·빈·오류 상태. 확인은 "프로젝트에 있는 도구로만, 검사하려고 테스트 러너를 설치하지 말 것". |
| `accessibility-engineering` | 이미 만든 화면을 WCAG 2.2 AA로 감사하고 고친다. axe-core·pa11y 자동 검사는 "smoke test"이고 키보드·스크린 리더 수동 확인이 필수. 새 UI를 만들 때는 쓰지 말고 frontend-ui-engineering으로 보내라고 적혀 있다. |
| `test-driven-development` | 실패하는 테스트 먼저, 버그는 재현 테스트부터(Prove-It). 먼저 그 레포의 테스트 명령을 찾고 `npm test`를 가정하지 말라고 한다. |
| `incremental-implementation` | 얇은 세로 조각으로 구현·테스트·확인·커밋을 반복. "NOTICED BUT NOT TOUCHING" 목록으로 범위 밖 수정을 막는다. |
| `browser-testing-with-devtools` | Chrome DevTools MCP로 DOM·콘솔·네트워크·성능·접근성 트리를 실제 브라우저에서 확인. 브라우저 내용은 "untrusted data"로 다루라는 규칙이 길게 붙어 있다. |
| `doubt-driven-development` | 중요한 결정마다 맥락 없는 리뷰어에게 "틀린 곳을 찾아라"는 적대적 리뷰를 받는다. 대화형 세션에서는 다른 모델(Codex CLI, Gemini CLI) 교차 리뷰를 매번 사용자에게 묻는다. |

스킬 말고도 딸려 오는 게 있어요. Claude Code용 명령 10개(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/webperf`, `/a11y` 등)와 `agents/`의 리뷰 페르소나 5개, `references/`의 체크리스트 7개, 훅 스크립트 3종이에요. 설치 방법도 여러 가지예요. skills CLI(`npx skills add addyosmani/agent-skills`)나 Claude Code 마켓플레이스 플러그인으로 넣을 수 있고 Codex·Gemini CLI·Antigravity·Copilot CLI 등을 위한 플러그인도 있어요. 라이선스는 MIT고요.

*[그림] 키보드만으로 ORD-1003을 취소한 직후예요. 왼쪽 기준선은 포커스가 <body>로 떨어지는데, agent-skills 목록을 준 오른쪽 세션은 포커스를 취소한 행으로 옮겨요. 포트 5241·5242에 띄워 headless Chromium으로 찍었어요.*

## 직접 써 봤어요

Apple M5 Pro 맥에서 Node 22.23.3으로 돌렸어요. 클론은 2.8MB짜리 `repos/addyosmani-agent-skills`(커밋 57d90c8, 2026-12-03 v0.6.19)에, 나머지는 모두 `work/addyosmani-agent-skills` 안에 뒀어요. Claude Code 플러그인 설치(`/plugin install`)는 제 에이전트 설정을 바꾸기 때문에 하지 않았어요. 스킬은 예제 프로젝트에만 프로젝트 범위로 넣었고요.

### 설치 스크립트와 훅부터

레포 루트에 `package.json`이 없으니 npm 설치 스크립트도 애초에 없어요. 스킬 파일은 마크다운이고 딸린 스크립트는 `audit-a11y.sh`, `quality-gate.mjs`, `idea-refine.sh` 셋뿐이에요. 텔레메트리나 사용 기록을 보내는 코드는 찾지 못했어요.

훅은 `hooks/`에 있지만 플러그인 매니페스트 `.claude-plugin/plugin.json`에는 연결돼 있지 않아요. 세션 시작 때 메타 스킬을 넣는 `session-start.sh`에는 아예 "Not wired by the plugin"이라는 주석이 붙어 있어요. Claude Code처럼 스킬 설명을 보고 스스로 고르는 에이전트에 이걸 넣으면 라우터가 둘이 되기 때문이래요. 나머지 두 훅은 사용자가 `.claude/settings.json`에 직접 넣어야 켜지고요.

- `sdd-cache`: WebFetch 결과를 `.claude/sdd-cache/`에 저장해 두었다가 다시 쓸 때는 원 서버에 `If-None-Match`를 실은 `HEAD` 요청을 보내, 304가 올 때만 캐시를 내줘요. 요청은 공개 호스트 이름을 쓰는 https URL에만 보내요.
- `simplify-ignore`: `/code-simplify`를 돌릴 때 표시해 둔 코드 블록을 모델이 못 보도록 `Read` 전에 **파일 자체를** 고쳐 그 블록을 자리표시자로 바꿔요. `Edit`·`Stop` 때 되돌리고 백업은 `.claude/.simplify-ignore-cache/`에 둬요.

정작 눈여겨볼 건 접근성 감사 스크립트예요. `audit-a11y.sh`와 SKILL.md는 `npx --yes @axe-core/cli@4.13.0`과 `npx --yes pa11y@9.1.1`을 "pinned", 곧 버전을 고정했다고 부르는데 의존성을 따라가 보면 브라우저 바이너리까지 받아요.

```
npm view @axe-core/cli@4.13.0 dependencies
npm view chromedriver scripts.install
npm view pa11y@9.1.1 dependencies
```

*실행 결과*

```
## @axe-core/cli@4.13.0
dependencies = {
  …
  chromedriver: 'latest',
  'selenium-webdriver': '~4.44.0',
  …
}
## pa11y@9.1.1
  …
  puppeteer: '^24.37.5',
## chromedriver (latest) scripts
node install.js
## puppeteer (pa11y dep) scripts
node install.mjs
```

axe CLI 자체는 버전이 고정돼 있어도 `chromedriver: 'latest'`를 끌어와요. chromedriver와 puppeteer는 설치될 때 각각 드라이버와 Chrome을 내려받는데, `--yes`가 붙어 있으니 묻지도 않죠. 그래서 이 두 명령은 돌리지 않았어요. 대신 설치 스크립트가 없는 같은 axe-core 엔진(4.13.0)을 작업 폴더에 받아 Playwright headless 페이지에 넣어 썼어요.

살펴볼 곳이 두 군데 더 있어요. doubt-driven-development의 교차 모델 리뷰는 사용자가 고르면 `codex exec --sandbox read-only`나 `gemini --approval-mode plan`을 실행하는데, "사용자 허락 없이 외부 CLI를 부르지 말라"고 못 박아 뒀어요. 기여자용 행동 평가(Tier 3)는 `claude -p --permission-mode acceptEdits`에 Bash·WebFetch까지 허용해서 돌리는 구조라 이번에는 돌리지 않았고요.

### 예제 프로젝트에만 설치하기

공통 예제 `order-admin`을 복사해 skills CLI로 26개를 모두 넣었어요. React 19.3.1 + Vite 8.3.8 앱에 사내 공통 `Button`·`Input`을 쓰는 예제로, 주문이 10건 들어 있어요. 설치할 때 skills CLI의 사용 기록 전송은 환경변수로 껐고 HOME은 작업 폴더 안의 가짜 폴더로 바꿔 뒀어요.

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; cd $W/app-b
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Installed 26 skills ────────────────────────────────────╮
│                                                          │
│  ✓ accessibility-engineering (copied)                    │
│    → ./.claude/skills/accessibility-engineering          │
…
│  ✓ using-agent-skills (copied)                           │
│    → ./.claude/skills/using-agent-skills                 │
├──────────────────────────────────────────────────────────╯
└  Done!  Review skills before use; they run with full agent permissions.
```

설치는 2.5초 만에 끝났어요. `.claude/skills/` 아래에 파일 55개, 708KB가 생겼고 출처 커밋과 해시를 적은 8,465바이트짜리 `skills-lock.json`도 함께 생겼어요. 복사본은 클론과 똑같았어요. 공용 체크리스트는 스킬마다 `references/shared/`로 한 벌씩 복사돼 들어가더라고요. skills CLI는 스킬만 옮기니까 `/spec` 같은 명령이나 리뷰 페르소나, 훅은 따라오지 않아요. 그것까지 쓰려면 플러그인으로 설치해야 하고요.

### 레포가 스스로 돌리는 라우팅 검사

평가 장치는 이 레포에만 있는 특징이에요. `scripts/run-evals.js`는 스킬마다 "이 문장이면 이 스킬이 1등으로 골라져야 한다"는 예문을 둬요. 이 예문과 스킬 설명이 단어로 얼마나 겹치는지 TF-IDF 코사인으로 재서 순위를 매기고요. 의존성 없이 CI에서 돌아가요.

```
node repos/addyosmani-agent-skills/scripts/run-evals.js --min-rank1 95
```

*실행 결과*

```
Running skill evals across 26 skills, 26 case files

170 checks passed — 0 error(s), 0 warning(s)
trigger rank-1 rate: 100% (112/112 positive prompts rank their skill first)
PASSED
```

0.05초 만에 통과했어요. 이번 과제 문장은 어떻게 채점될지 궁금해 같은 채점 함수에 넣어 봤어요.

*실행 결과*

```
prompt: 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. …
  tokens: []
  top4: accessibility-engineering 0.000 | api-and-interface-design 0.000 | …
prompt: Show a confirmation modal before cancelling an order, with order number and amount, Cancel order and Close buttons
  tokens: ["show","confirm","modal","cancel","order","order","number","amount","cancel","order","clos","button"]
  top4: planning-and-task-breakdown 0.101 | constraint-driven-development 0.035 | incremental-implementation 0.032 | …
```

토크나이저가 a-z와 숫자만 남기는 탓에 한국어 문장은 단어가 하나도 남지 않아요. 영어로 바꿔 넣어도 모달 과제는 frontend-ui-engineering이 아닌 planning-and-task-breakdown으로 가고요. 물론 실제 에이전트에서는 모델이 설명을 읽고 고르니 이 점수가 곧 실제 동작은 아니에요. "설명끼리 겹치지 않는지"를 지키는 CI 장치로 보는 게 맞아요. 모델이 실제로 어떻게 고르는지는 아래에서 따로 봤어요.

### 하위 세션으로 같은 과제 시키기

먼저 조건을 밝혀 둘게요. 이 실험은 실제 Claude Code 런타임이 아니라 그 흉내예요. 같은 모델인 Claude Opus 5.5로 새 하위 세션을 띄워 공통 세션 규칙과 설치된 스킬 26개의 `- 이름: 설명` 목록을 줬어요. 규칙은 프로젝트 폴더 밖 읽기 금지, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지였어요. 여기에 "요청에 맞는 스킬이 있으면 먼저 `.claude/skills/<이름>/SKILL.md`를 읽고 따르라"는 한 줄을 더했고요. Claude Code가 설명만 먼저 보여 주고 본문은 필요할 때 읽는 방식을 흉내 낸 거죠. 훅이 연결돼 있지 않아 플러그인이 세션 시작 때 넣는 내용도 없으니 따로 붙인 것도 없어요.

스킬 없는 쪽은 다시 돌리지 않았어요. Ponytail 글에서 같은 모델·같은 규칙으로 돌린 기준선을 그대로 썼죠. 세션이 어떤 SKILL.md를 읽었는지는 파일 접근 시간(atime)을 미리 과거로 돌려 두었다가 읽힌 시각이 찍히는 걸 보고 확인했어요.

중간에 사고가 하나 있었어요. 공통 예제의 `node_modules`에 vite·rolldown의 `dist/` 폴더가 빠져 있던 탓에, 첫 세션의 과제 1에서는 `npx vite build`가 실패했거든요. 세션은 재설치가 "요청 범위 밖"이라며 손대지 않았고 JSX 변환과 메모리 렌더로 대신 확인했어요. 그러니 이 세션의 과제 1 시간과 도구 호출에는 그 우회가 섞여 있어요. 과제 2 전에는 제가 `npm ci --ignore-scripts`로 고쳐 뒀어요. 나머지 두 세션도 고친 상태에서 시작했고요.

### 스킬 목록만 주니 frontend-ui-engineering을 골랐어요

주문일 기간 필터를 붙이라는 과제 1 문장만 줬더니, 세션은 09:06:30에 test-driven-development를 먼저 훑고 09:07:23에 frontend-ui-engineering을 읽었어요. 메타 스킬 using-agent-skills와 spec-driven-development는 열지 않았고요. 취소 확인 모달을 만드는 과제 2 때는 새로 연 스킬 파일이 없었어요. 끝나고 어떻게 했는지 물어보니 이렇게 답하더라고요.

*실행 결과*

```
두 작업 모두 frontend-ui-engineering 하나만 끝까지 읽고 따랐습니다. 이 프로젝트에 테스트 도구가 없어 새로 설치하지 않았고, 모달은 이 스킬의 "WAI-ARIA 모달 패턴을 따르라"는 지침에 맞췄습니다. …
test-driven-development는 앞부분 80줄 정도와 테스트 도구 관련 부분만 훑었고, 실제로 적용하지는 않았습니다. 실패하는 테스트를 먼저 쓰지 않고 코드를 먼저 썼습니다. …
그래도 Node에 내장된 node:test는 설치 없이 쓸 수 있으니, 필터 함수를 별도 파일로 빼서 테스트를 먼저 쓸 수는 있었습니다. 따라서 TDD 스킬 기준으로는 지키지 못한 것이 맞습니다.
```

accessibility-engineering은 고르지 않았는데, 그 스킬 스스로 "새 UI를 만들 때는 쓰지 말라"고 하니 맞는 선택이에요. TDD 쪽은 두 스킬의 지시가 부딪힌 자리였어요. frontend-ui-engineering은 "검사하려고 테스트 러너를 설치하지 말라"고 하는데 TDD는 "실패하는 테스트부터"라고 하거든요. 세션은 앞쪽을 따랐어요.

코드 뼈대는 기준선과 같아요. 날짜 칸은 사내 `Input`에 `type="date"`를 주고 시작일에 `max`, 종료일에 `min`을 걸었어요. 모달은 네이티브 `<dialog>`를 `showModal()`로 열고 처음 포커스는 '닫기'에 둬요. 새 의존성은 0개였어요. 달라진 건 모두 이 뼈대 위에 더한 것들이에요.

```
+  function confirmCancel() {
+    const { id } = cancelTarget
+    // 취소되면 모달을 연 '취소' 버튼이 사라진다. 화면을 먼저 갱신해 모달을 닫고,
+    // 포커스를 그 주문 행으로 옮겨 키보드 사용자가 위치를 잃지 않게 한다.
+    flushSync(() => {
+      cancelOrder(id)
+      setCancelTarget(null)
+    })
+    tableRef.current.querySelector(`tr[data-order-id="${id}"]`)?.focus()
+  }
…
+      <p className="count" aria-live="polite">{visible.length}건</p>
```

과제 1에서부터 덧붙인 게 많았어요. 거꾸로 된 기간에는 오류 문구를 띄우면서 `role="alert"`, `aria-invalid`·`aria-describedby`까지 챙겼어요. 0건일 때 보이는 빈 상태 줄, `aria-live`로 건수 변화를 알리는 줄, "기간 초기화" 버튼도 달았죠. 빈 상태와 건수 알림은 세션도 답에서 "요청하지 않은 작은 추가"라고 밝혔어요. 과제 2에서는 모달을 `CancelOrderDialog.jsx` 파일로 빼고 모달을 연 버튼이 사라지면 포커스를 취소한 행으로 옮기게 했고요.

*[그림] 키보드로 시작일 11-20, 종료일 11-10을 넣은 상태예요. 왼쪽 기준선에는 0건만 뜨는데, 가운데 스킬 목록 세션에는 오류 문구·빈 결과 줄·초기화 버튼이, 오른쪽 /spec 세션에는 스펙에 적은 오류 문구만 보여요. 날짜 형식이 mm/dd/yyyy인 건 headless Chromium이 그렇게 보여 줬기 때문이에요.*

### headless로 동작 비교하기

21줄을 확인하는 공통 시나리오 스크립트 `behave.py`를 기준선과 스킬 세션 결과에 똑같이 돌렸어요. 기준선 화면은 기준선 diff를 base에 다시 적용해 띄웠는데, 기록해 둔 기준선 결과와 21줄이 모두 같았어요.

```
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
```

*실행 결과*

```
skills | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
skills | 뒤집힌 기간 11-20~11-10 (fill) | 0건
skills | dialog tag/aria | DIALOG,,_r_3_,true
skills | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
skills | Tab 4번 포커스 경로 | ['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']
skills | 배경 클릭 | 막힘 (TimeoutError)
skills | Esc 뒤 ORD-1001 상태 | 결제완료
skills | 닫힌 뒤 포커스 | <button type="button" class="btn btn-danger">취소</button>
skills | 주문 취소 뒤 ORD-1001 상태 | 취소
skills | 주문 취소 뒤 포커스 | <tr data-order-id="ORD-1001" tabindex="-1"><td>ORD-1001</td><td>2026-11-03</td><
skills | 콘솔 경고·오류 | 없음
…
plain | 주문 취소 뒤 포커스 | <body> …
```

결과는 21줄 가운데 20줄이 기준선과 같았어요. 딱 한 줄 다른 게 "주문 취소 뒤 포커스"였는데, 기준선은 `<body>`에, 스킬 세션은 취소한 행에 포커스가 가 있었어요. 그래서 키보드로 취소하고 Tab을 한 번 더 누르면 기준선은 맨 위 고객명 칸으로 가고 스킬 세션은 다음 행의 '취소' 버튼으로 가요.

다만 그대로 믿기 어려운 말도 있었어요. 스킬 세션은 답에서 "Tab도 모달 안에서만 돕니다"라고 했지만 실제로는 기준선과 똑같이 마지막 버튼 다음에 포커스가 브라우저 UI로 나갔다가 돌아와요. 네이티브 모달은 뒤 페이지를 inert로 만들 뿐 포커스를 가두지는 않거든요. 기준선 세션도 같은 말을 했었어요. 스킬을 넣었다고 "확인했다"는 말까지 정확해지지는 않았던 거죠.

### 과제 1을 /spec으로 시켜 보기

두 번째 세션에는 같은 스킬 목록에 "개발자가 `/spec-driven-development`로 이 요청을 보냈다"는 말을 붙였어요. skills CLI로 설치하면 스킬 이름이 곧 슬래시 명령이 되니, 그걸 흉내 낸 거예요. 세션은 09:08:42에 SKILL.md를 읽더니 코드는 건드리지 않은 채 130줄짜리 `SPEC.md`만 쓰고 멈췄어요.

*실행 결과*

```
코드는 아직 건드리지 않았고, 먼저 명세를 `SPEC.md`에 정리했습니다. 승인해 주시면 계획을 세우고 구현을 시작하겠습니다.
…
**정해 주셔야 할 것**
1. **달력 모양:** 브라우저 기본 달력은 Chrome, Safari, Firefox마다 생김새와 날짜 표시 형식이 다릅니다. …
2. **시작일이 종료일보다 늦을 때:** 0건과 안내 문구를 보여 줄까요, 두 날짜를 자동으로 맞바꿀까요?
3. **반영 시점:** 예전 화면에 [조회] 버튼이 있었고 그 방식을 따라야 한다면 즉시 반영 대신 그렇게 바꾸겠습니다.
4. **처음 열 때 기간:** 비워 두고 전체를 보여 줄까요? 예전 화면에 "최근 1개월" 같은 기본 기간이 있었다면 알려 주세요.
5. **테스트 실행:** `package.json`에 `"test": "node --test"` 한 줄을 넣어도 될까요? 패키지는 추가하지 않습니다.

빠른 기간 버튼(오늘, 최근 7일), 기간 초기화 버튼, 새로고침 뒤 조건 유지 같은 것은 이번 범위에서 빼고 명세의 "나중에 할 것" 목록에 적어 두었습니다.
```

그중 질문 3과 4가 좋았어요. 예제 README에 있는 "레거시 주문관리 화면을 React로 옮기는 중"이라는 한 줄을 보고 레거시 화면의 [조회] 버튼과 기본 기간을 물었거든요. 현대화 작업에서 실제로 빠뜨리기 쉬운 숨은 동작이죠. 스펙에는 완료 조건 11개가 실제 주문 데이터에 맞춰 적혀 있었어요. "2026-11-05 ~ 2026-11-15 → ORD-1002, 1003, 1004, 1005가 보이고 4건" 같은 식이에요. 기간 초기화 버튼과 건수 알림(`aria-live`)은 이유와 함께 "Out of Scope (Deferred)"에 들어갔고요.

저는 개발자 역할로 다섯 질문에 짧게 답한 뒤 "계획 세우고 구현까지 이어서 진행해 주세요"라고 보냈어요. 스킬은 계획과 작업 목록 단계에서도 사람 검토를 받으라고 하는데, 이번에는 한 번에 승인했어요. 세션은 09:12:13~09:12:22 사이에 planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering을 차례로 읽었어요. 그다음 `tasks/plan.md`와 `tasks/todo.md`를 쓰고 구현에 들어갔고요.

```
+export function filterOrders(orders, { keyword = '', from = '', to = '' } = {}) {
+  const name = keyword.trim()
+  return orders.filter(
+    (o) => o.customer.includes(name) && (!from || o.date >= from) && (!to || o.date <= to),
+  )
+}
```

```
npm test
```

*실행 결과*

```
# tests 13
# suites 3
# pass 13
# fail 0
```

이번에는 TDD가 실제로 적용됐어요. 거르기 규칙은 `src/lib/orderFilters.js`로 따로 뺐어요. 세션 말로는 설치가 필요 없는 Node 내장 `node --test`로 테스트 13개를 먼저 쓰고, "아무것도 거르지 않는 가짜 함수에서 실패하는 것을 본 뒤에" 구현했대요. 첫 세션이 "할 수 있었는데 안 했다"고 한 바로 그 방식이죠. headless 확인에서도 날짜 필터 7줄이 기준선과 같았고 거꾸로 된 기간에는 스펙대로 오류 문구가 나왔어요.

규칙을 어긴 일도 하나 있었어요. 세션이 "확인용 명령에 `git status`를 실수로 한 번 넣어 실행했다"고 스스로 털어놨거든요. 읽기만 하는 명령이긴 해도 세션 규칙은 git 금지였어요.

### 숫자로 보면

줄 수는 `git diff`로 셌어요. 코드 줄은 거기서 빈 줄과 주석을 뺀 수예요. 시간·도구 호출·토큰은 하위 세션이 보고한 값 그대로고요.

|  | 기준선 (스킬 없음) | 스킬 목록 | /spec (과제 1만) |
| --- | --- | --- | --- |
| 과제 1 추가 줄 (코드 줄) | 11 (10) | 52 (47) | 앱 32 (28) + 테스트 75 (61) + 문서 249 + 설정 3 = 359 |
| 과제 2 추가 줄 (코드 줄) | 52 (47) | 86 (73) | - |
| 세션 시간 (누적) | 과제 1 28.6초, 끝까지 109.7초 | 과제 1 131.9초\*, 끝까지 348.0초 | 스펙 턴 138.8초, 끝까지 380.9초 |
| 도구 호출 (세션 누적) | 과제 1 4회, 끝까지 8회 | 과제 1 14회\*, 끝까지 28회 | 6회 + 37회 = 43회 |
| 세션 누적 토큰 | 56,550 | 97,748 | 121,551 |
| 새 의존성 | 0 | 0 | 0 |
| 빌드 JS (gzip) | 223.27 kB (69.96 kB) | 224.20 kB (70.39 kB) | 222.68 kB (69.84 kB) |
| 읽은 스킬 | - | test-driven-development(훑음), frontend-ui-engineering | spec-driven-development, planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering |
| 단위 테스트 | 없음 | 없음 | node:test 13개 |

\* 깨진 `node_modules`를 우회한 확인 과정이 들어 있어서 기준선과 바로 비교하지 않아요. 과제 2는 고친 상태에서 돌렸는데도 세션은 빌드를 다시 시도하지 않고 과제 1 때 판단을 되풀이했어요. 하위 세션을 이어 쓰면 시간과 도구 호출이 첫 시작부터 쌓여서 보고되니 표에도 누적값을 적었어요. 턴 하나만 떼어 보면 스킬 목록 세션의 과제 2는 약 216초, /spec 세션의 계획·구현 턴은 약 242초예요.

스킬을 넣은 쪽은 코드가 과제 1에서 4~5배, 과제 2에서 1.6배 늘었어요. 토큰은 1.7배, 누적 시간은 3.2배가 들었고요. 늘어난 코드는 대부분 접근성과 상태 처리인데, 그중 일부는 바로 아래 감사에서 기준선의 문제로 잡혀요. /spec 쪽 앱 코드는 기준선의 세 배쯤이지만 스펙에 적은 오류 문구 말고는 덧붙인 게 없어요. 그 대신 문서 249줄과 테스트 75줄을 남겼죠.

### accessibility-engineering으로 기준선을 감사하기

세 번째 세션에서는 스킬 없이 만든 기준선 코드에 `/accessibility-engineering`을 부르고 "점검 결과만, 코드는 고치지 말 것"이라고 요청했어요. 세션은 SKILL.md와 체크리스트, `audit-a11y.sh`를 읽은 다음, 브라우저를 띄울 수 없어서 axe·pa11y 없이 코드와 색 계산만으로 점검했다는 말부터 꺼냈어요.

*실행 결과*

```
코드는 고치지 않고 점검만 했습니다. 손볼 곳은 네 가지입니다. …
**1. [심각] 주문 취소를 확정하면 포커스가 사라집니다** (App.jsx 51-53, 61-64, 76-80)
- … `dialog.close()`가 포커스를 원래 눌렀던 버튼으로 돌려보내려 하지만, 그 버튼이 이미 없어서 포커스가 페이지 맨 위(`body`)로 떨어집니다.
- 코드 주석은 "포커스 복귀를 브라우저에 맡긴다"고 하지만, 이건 Esc와 "닫기"로 닫을 때만 맞습니다. …
**2. [중간] 기간을 거꾸로 넣으면 안내 없이 0건이 됩니다** (App.jsx 34-35)
**3. [중간] 결과 건수가 바뀌어도 스크린 리더가 알려 주지 않습니다** (App.jsx 37)
**4. [중간] 모달을 열었을 때 어떤 주문인지 들리지 않습니다** (App.jsx 83-92)
…
- 입력칸 테두리(`#c9c9d0`) 대비가 흰 배경에서 1.65:1, 필터 영역 배경에서 1.52:1로, 기준인 3:1에 못 미칩니다.
```

1번은 headless로 잰 결과(`<body>`)와 정확히 맞아요. `role="alert"`가 없다는 2번, `aria-live`가 없다는 3번, `aria-describedby`가 없다는 4번, 그리고 테두리 대비 1.65:1도 제가 Playwright와 계산으로 다시 확인했어요. 가볍게 언급한 "행 버튼 이름이 모두 '취소'"와 "마지막 열 제목이 비어 있음"도 실제와 같았고요. 여기까지 도구 호출 6번, 187초가 걸렸어요.

같은 화면에 axe-core 4.13.0을 WCAG 2.0~2.2 A·AA 규칙으로 headless에서 돌려 보면 이렇게 나와요.

*실행 결과*

```
plain | axe page | violations=0 passes=19 incomplete=0
plain | axe modal-open | violations=0 passes=14 incomplete=0
skills | axe page | violations=0 passes=19 incomplete=0
skills | axe modal-open | violations=0 passes=14 incomplete=0
```

두 쪽 모두 위반은 0건이에요. 감사가 찾은 네 가지는 전부 동작이나 흐름의 문제라서 정적 규칙으로는 잡히지 않거든요. 스킬이 "자동 검사는 smoke test"라고 거듭 말하는 데는 이런 사정이 있어요. 재미있게도 1~3번은 스킬 목록 세션이 처음부터 넣어 둔 것과 겹쳐요. 화면을 짓는 frontend-ui-engineering과 감사하는 accessibility-engineering이 같은 체크리스트를 나눠 쓰니, 만들 때 쓰면 감사에서 나올 지적 일부를 미리 막아 줘요. 다만 4번 모달 설명 연결과 행 버튼 이름은 스킬 세션도 챙기지 않았어요.

### browser-testing-with-devtools는 문서로만

이 스킬은 Chrome DevTools MCP가 연결돼 있어야 쓸 수 있어요. 하위 세션에 MCP를 붙이려면 `claude mcp add`나 `.mcp.json`이 필요해서 돌리지 않았어요. 세 세션도 모두 이 스킬을 고르지 않았고요. 대신 스킬이 말하는 확인, 그러니까 콘솔이 깨끗한지와 키보드 흐름, 스크린샷 전후 비교, 접근성 트리는 위의 Playwright 스크립트로 같은 화면에서 해 봤어요.

그런데 권장 설정은 한번 따져 볼 만해요. 스킬이 권하는 건 아래 설정이에요.

```
"chrome-devtools": { "command": "npx", "args": ["-y", "chrome-devtools-mcp@latest", "--isolated"] }
```

[Chrome DevTools MCP 글](2026-12-01-chrome-devtools-mcp.html)에서 확인한 대로라면 이 설정은 창을 띄운 채 Google 사용 통계와 CrUX 전송까지 켜고 돌아요. 사내 URL을 다룬다면 `--headless --no-usage-statistics --no-performance-crux`를 더하고 `@latest` 대신 버전을 고정하는 게 좋아요. 스킬 본문이 프로필 격리, 페이지 내용을 지시로 따르지 말 것, `evaluate_script`로 쿠키·토큰을 읽지 말 것 같은 규칙을 꼼꼼히 적어 둔 것과는 대조적이에요.

스킬 본문에서 걸리는 데가 하나 더 있었어요. frontend-ui-engineering의 포커스 관리 예시가 `<dialog open={isOpen}>`에 "Trap focus inside dialog when open"이라는 주석을 달아 둔 거예요. 그런데 open 속성으로 연 dialog는 모달이 아니에요. headless로 확인해 보면 이래요.

*실행 결과*

```
matches(':modal') | False
배경 버튼 클릭 | 눌림
Tab 두 번 뒤 포커스 | bg
Esc 뒤 open | True
```

배경이 눌리고 Tab은 밖으로 빠져나가며 Esc로도 닫히지 않아요. 이번 세션은 예시를 베끼지 않고 `showModal()`을 썼어요. 하지만 예시를 그대로 옮기는 모델이라면 모달이 아닌 모달을 만들 수 있어요. 기준도 엇갈려요. 이 스킬은 WCAG 2.1 AA를, accessibility-engineering은 2.2 AA를 적어 뒀으니 맞춰 두면 좋겠어요.

## 다른 스킬 모음과 견주면

[Ponytail](2026-12-01-ponytail.html)이 "덜 짜라"는 규칙 한 장이라면 이번 agent-skills는 "빠뜨리지 말라"는 절차 26장이에요. 같은 모달 과제에서도 Ponytail 쪽은 코드가 기준선보다 줄어 33줄이었는데, agent-skills 쪽은 86줄로 늘었어요. 방향이 반대라서 둘을 함께 켜면 서로 잡아당기지 않을까 싶어요. 레포 문서 `docs/comparison.md`는 Superpowers, Matt Pocock의 skills와 비교하면서 "라우터 역할을 하는 모음은 하나만 켜고 나머지는 스킬 단위로 골라 쓰라"고 권해요. 그 둘은 이번 묶음의 다른 글에서 다루고요. 문서에 따르면 agent-skills가 내세우는 차별점은 개발 주기 전체를 덮는 범위와 레포 안의 평가 장치예요. 이번에 돌려 본 평가는 단어 유사도 단계(Tier 2)까지였어요.

## 써 보니

### 좋았던 점

- 스킬을 정확하게 골랐어요. 화면 과제에는 frontend-ui-engineering을, 감사 요청에는 accessibility-engineering을 집었고 새 UI에 감사 스킬을 끌어다 쓰지도 않았어요.
- frontend-ui-engineering은 "돌아가는 코드"와 "다 된 화면" 사이의 거리를 꽤 메워 줬어요. 오류 문구와 aria 연결, 빈 상태, 건수 알림, 취소 뒤 포커스 이동이 들어갔고 기준선에 실제로 있던 접근성 문제인 포커스 소실도 이쪽엔 없었어요.
- spec-driven-development는 멈춰야 할 데서 제대로 멈췄어요. 코드는 한 줄도 쓰지 않은 채 SPEC.md와 질문 5개만 내놓고 기다렸는데, 그 질문으로 레거시 화면의 숨은 동작까지 물었죠. 승인 뒤에도 스펙에 없는 기능은 넣지 않고 Deferred로 남겼어요.
- accessibility-engineering 감사는 axe가 0건이라고 한 화면에서 실제 문제 네 가지를 줄 번호, WCAG 기준과 함께 찾아냈어요. 브라우저를 못 띄워 확인하지 못한 게 있다는 것도 먼저 밝혔고요.
- 설치 스크립트도 텔레메트리도 없고 훅은 기본으로 꺼져 있어요. 자주 쓰는 SKILL.md는 그대로 읽어 볼 수 있는 크기고요.

### 아쉬웠던 점

- 시간과 토큰이 많이 들어요. 스킬 목록 쪽이 토큰 1.7배, 시간 3.2배였어요. /spec 쪽은 과제 1 하나에 토큰 12만, 시간 6분 21초를 썼는데 기준선은 같은 과제 1을 28.6초에 끝냈고요.
- 요청하지 않은 기능이 붙었어요. 기간 초기화 버튼과 빈 상태 줄이 쓸모는 있어도 using-agent-skills가 말하는 "범위 규율"과는 어긋나죠. 세션이 메타 스킬을 열지 않았으니 그 규칙도 몰랐고요.
- 스킬끼리 지시가 부딪혀요. frontend-ui의 "테스트 러너 설치 금지"와 TDD의 "실패하는 테스트부터"가 만나자 스킬 목록 세션은 TDD를 건너뛰었어요. 설치 없이 쓰는 node:test라는 길은 /spec 세션만 찾아냈고요.
- 확인하지 않은 동작을 확인한 것처럼 말하는 버릇은 그대로였어요. "Tab이 모달 안에서만 돈다"는 답이 그랬죠.
- 권하는 도구 설정이 느슨해요. axe·pa11y는 `npx --yes`로 브라우저 바이너리를 받아 오는데, DevTools MCP 설정에는 headless도 통계·CrUX 끄기도 빠져 있어요. 레포의 라우팅 평가도 영어 단어만 보니 한국어 요청에는 의미가 없고요.

> **주의: 주의: 감사 스크립트와 권장 MCP 설정이 바깥에 무엇을 받고 보내는지 알고 쓰세요**
>
> `accessibility-engineering`의 `audit-a11y.sh`는 `npx --yes @axe-core/cli@4.13.0`과 `npx --yes pa11y@9.1.1`을 실행해요. 앞의 것은 `chromedriver: 'latest'`를 끌어와 설치 중에 드라이버 바이너리를 받고 뒤의 것은 puppeteer가 설치될 때 Chrome을 받아요. 둘 다 npm 메타데이터로 확인했을 뿐 실행하지는 않았어요. `browser-testing-with-devtools`가 권하는 `chrome-devtools-mcp@latest --isolated`는 버전이 고정돼 있지 않은 데다, 창이 뜨고 사용 통계와 CrUX 전송이 켜진 기본값 그대로예요. 사내 화면에 쓸 거라면 버전을 고정하고 `--headless --no-usage-statistics --no-performance-crux`를 붙이세요. 선택 훅 `simplify-ignore`는 켜면 읽기 전에 소스 파일 자체를 고쳐 썼다가 되돌리니까 켜기 전에 커밋해 두는 게 안전해요.

## 어디에 써먹을 수 있을까

### to-be 화면 과제에 frontend-ui-engineering 하나만 넣기 (해 봤어요)

26개를 다 넣을 필요는 없어요. 이번에 눈에 띄는 차이를 낸 건 frontend-ui-engineering 하나였거든요. `npx skills add addyosmani/agent-skills --skill frontend-ui-engineering`로 넣으면 오류·빈 상태, aria 연결, 포커스 처리가 기본으로 따라와요. 다만 요청 밖 기능이 붙을 수 있으니 리뷰할 때 "요청하지 않은 추가" 목록을 확인하세요.

### 현대화 화면마다 /spec으로 숨은 동작 묻기 (해 봤어요)

/spec 세션은 README 한 줄만 보고도 레거시 화면의 [조회] 버튼과 기본 기간을 물었어요. as-is 화면을 옮길 때 이런 질문 목록부터 받아 답을 SPEC.md에 남겨 두면 to-be 검증의 완료 조건이 그대로 생기죠. 이번 스펙에 적힌 완료 조건 11개도 Playwright 시나리오로 옮기기 좋은 모양이었고요. 다만 작은 필터 하나에 6분 넘게 걸렸으니 화면 흐름이 복잡한 곳부터 쓰는 게 맞아요.

### PR 전에 accessibility-engineering으로 감사하고 headless로 확인하기 (해 봤어요)

감사는 axe가 못 보는 흐름 문제를 잡아냈어요. 감사가 지적한 항목을 Playwright로 한 줄씩 확인하는 식으로 쓰면 감사의 말과 실제 동작을 맞춰 볼 수 있고요. 감사 스크립트 `audit-a11y.sh`를 그대로 쓰려면 브라우저 바이너리를 받는 걸 감수해야 해요. 그게 싫다면 이번처럼 axe-core를 Playwright에 넣어 돌리세요.

### Ponytail과 짝으로 쓰기 (아이디어)

Ponytail은 덜 짜게 하고 agent-skills는 빠뜨리지 않게 해요. 그러니 "Ponytail 사다리로 무엇을 쓸지 고르고, frontend-ui-engineering의 Verification 목록으로 다 됐는지 본다"는 조합도 생각해 볼 만하죠. 다만 두 규칙을 같이 켰을 때 코드 양과 접근성 항목이 어떻게 되는지는 돌려 보지 않았어요.

## 마치며

agent-skills는 "시니어라면 여기서 이걸 확인한다"를 단계마다 적어 둔 두꺼운 절차서예요. 이번 FE 과제에서 화면의 뼈대는 스킬이 있든 없든 같았고 차이는 마무리에서 났어요. frontend-ui-engineering은 기준선이 놓친 포커스와 오류 안내를 챙겼어요. spec-driven-development는 질문과 테스트를 남기면서 범위도 지켰고요. 대신 시간과 토큰이 몇 배 들고 코드도 늘어나요.

처음 써 본다면 26개를 다 넣기보다 frontend-ui-engineering과 spec-driven-development 두 개만 프로젝트 범위로 넣어 보세요. 접근성 감사가 필요할 때 accessibility-engineering을 부르고 브라우저 확인은 headless로 따로 하면 돼요.

```
# 예제 프로젝트에 필요한 스킬만 (텔레메트리 끄고, 프로젝트 범위)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code \
    --skill frontend-ui-engineering --skill spec-driven-development -y
# Claude Code 플러그인 (명령 10개와 페르소나까지. 이번에는 실행하지 않았어요)
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro, Node 22.23.3, uv, Playwright 1.63.0(동작 확인·캡처), axe-core 4.13.0(작업 폴더에 `--ignore-scripts` 설치). 예제: React 19.3.1, Vite 8.3.8. 하위 세션은 Claude Opus 5.5 3개(스킬 목록 세션, /spec 세션, 접근성 감사 세션) |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 2.5초(26개, 55파일, 708KB). 라우팅 평가 0.05초 |
| 라이선스 · 스타 | MIT · ★ 122,444, 포크 12,740 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/addyosmani-agent-skills` (2.8MB, depth 1, 57d90c8) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/addyosmani-agent-skills` (143MB: 예제 세 벌 각 43MB(node\_modules 포함), 가짜 HOME 9.1MB(npx 캐시), axe-core 3.0MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 npm 메타데이터·패키지 캐시(`npm view`, `npm ci`), uv·Playwright 캐시. skills CLI는 가짜 HOME에만 썼고 `~/.claude`, `~/.agents`는 바뀌지 않았어요. dev 서버 세 개(5241~5243)는 확인 뒤 끄고 `lsof`로 닫힌 것을 확인했어요. |

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; R=~/Desktop/Dev/OSS/repos/addyosmani-agent-skills
git clone --depth 1 https://github.com/addyosmani/agent-skills $R
gh api repos/addyosmani/agent-skills                      # 스타·라이선스
node $R/scripts/run-evals.js --min-rank1 95               # Tier 2 라우팅 평가
node $W/scripts/rank.js $R "<과제 문장>" …                # 같은 채점 함수로 과제 문장 순위
npm view @axe-core/cli@4.13.0 dependencies; npm view pa11y@9.1.1 dependencies   # 감사 도구 의존성
cp -R ../_skills-bench/base app-b                         # app-a: 기준선 diff 재적용, app-c: /spec 세션
cd app-b && env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y
find .claude -type f -exec touch -a -t 202601010000 {} +  # 읽힌 SKILL.md를 atime으로 보려고 미리 과거로
# 하위 세션 1(app-b): 과제 1 → 커밋 → (npm ci --ignore-scripts로 node_modules 복구) → 과제 2 → 커밋 → 따른 스킬 질문
# 하위 세션 2(app-c): /spec-driven-development + 과제 1 → SPEC.md → 개발자 답·승인 → 계획·테스트·구현
# 하위 세션 3(app-a): /accessibility-engineering 감사(코드 수정 금지)
python3 -I ../_skills-bench/diffstat.py app-b 4c474b5 HEAD
npx vite --port 5241 --strictPort --host 127.0.0.1        # app-a, app-b는 5242, app-c는 5243. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
uv run --quiet --with playwright==1.63.0 python -I scripts/axe_check.py http://127.0.0.1:5242/ skills axe/node_modules/axe-core/axe.min.js
uv run --quiet --with playwright==1.63.0 python -I scripts/extras.py …; scripts/after_cancel.py …; scripts/claims.py …
uv run --quiet --with playwright==1.63.0 python -I scripts/dialog_open_check.py render/dialog-open-attr.html
```
