---
name: addyosmani-agent-skills
description: Addy Osmani(Chrome 팀)의 "Production-grade engineering skills" 모음. 스펙·계획·구현·테스트·리뷰·출시 단계마다 절차, 핑계와 반박 표(Common Rationalizations), Red Flags, Verification을 적은 SKILL.md 26개와 Claude Code 명령 10개·리뷰 페르소나 5개·체크리스트 7개. spec-driven-development, frontend-ui-engineering, accessibility-engineering, browser-testing-with-devtools 같은 개별 스킬이 에이전트 FE 결과를 어떻게 바꾸는지, 설치·훅·감사 스크립트의 주의점을 볼 때 읽는다.
aliases: ["addyosmani/agent-skills", "Addy Osmani agent-skills", "Addy's Agent Skills", "에디 오스마니 스킬", "agent-skills@addy-agent-skills", "addy-agent-skills", "using-agent-skills", "spec-driven-development 스킬", "frontend-ui-engineering", "accessibility-engineering", "browser-testing-with-devtools", "test-driven-development 스킬", "incremental-implementation", "doubt-driven-development", "code-review-and-quality", "security-and-hardening", "shipping-and-launch", "performance-optimization 스킬", "audit-a11y.sh", "run-evals.js", "/spec", "/plan", "/build", "/a11y", "/webperf", "/ship"]
metadata:
  type: agent-skill
  repo: addyosmani/agent-skills
  homepage: https://github.com/addyosmani/agent-skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 접근성, 플랜 리뷰]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-addyosmani-agent-skills, 2026-12-04-axe-core]
  goals: [dev-workflow, fe-qa]
  use_when: "FE 화면 과제에서 오류·빈 상태·aria 연결·포커스 처리를 빠뜨리지 않게 하고 싶을 때(frontend-ui-engineering이 기준선이 놓친 취소 뒤 포커스를 넣음). 코드 전에 스펙·질문에서 멈추는 게이트(`/spec`)나 axe가 못 보는 접근성 흐름 감사가 필요할 때."
  avoid_when: "코드 양·토큰을 줄이려 할 때(추가 줄 63 → 138, 토큰 1.7배, 덜 짜게는 ponytail·karpathy-skills). 26개를 모두 깔아 TDD와 frontend-ui-engineering 지시가 부딪히게 두거나 한국어 과제로 라우팅 평가를 돌릴 때(Tier 2 점수 0)."
  install_risk: medium
  cost: "skills CLI 설치 2.5초(55파일, 708KB), 스킬 목록 과제 1+2 추가 줄 138·누적 97,748토큰·348.0초(기준선 63·56,550·109.7초), /spec 과제 1 380.9초·121,551토큰, 접근성 감사 187.3초(각 1회)"
  evidence: one-run
---

## Current picture

- 스킬 26개(25개 + 메타 스킬 `using-agent-skills`) 모음이다. v0.6.19, 커밋 57d90c8, MIT, 별 122,444개·포크 12,740(2026-12-04). SKILL.md 합계 364KB, 가장 작은 `accessibility-engineering` 7.8KB, 가장 큰 `constraint-driven-development` 22.2KB. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 모든 스킬이 개요, When to Use, 절차, Common Rationalizations(단계를 건너뛸 때의 핑계와 반박), Red Flags, Verification 체크리스트 순서를 따른다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 실험(같은 모델 Claude Opus 5.5 하위 세션으로 흉내, 실제 Claude Code 런타임 아님): 스킬 설명 목록만 준 세션은 주문일 기간 필터·취소 확인 모달 과제에 `frontend-ui-engineering`을 골라 따랐고, 기준선에 없던 오류 문구(`role="alert"`, `aria-invalid`), 빈 결과 문구, 건수 `aria-live`, 기간 초기화 버튼, 주문 취소 뒤 행으로 포커스 이동을 넣었다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- headless 동작 확인 21줄 가운데 20줄이 기준선과 같았고, 다른 한 줄은 "주문 취소 뒤 포커스"(기준선 `<body>`, 스킬 세션 취소한 `<tr>`)였다. 새 의존성은 0개였다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 대가: 추가한 줄 과제 1 11 → 52, 과제 2 52 → 86, 세션 누적 토큰 56,550 → 97,748, 세션 누적 시간 109.7초 → 348.0초. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `/spec-driven-development`로 시킨 과제 1은 코드 없이 SPEC.md(130줄)와 질문 5개로 멈췄고(레거시 [조회] 버튼·기본 기간을 물음), 승인 뒤 `node --test` 테스트 13개를 먼저 쓰고 구현했다. 요청 밖 기능은 Out of Scope (Deferred)로 남겼다. 토큰 121,551, 세션 누적 시간 380.9초(기준선 과제 1은 28.6초). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `/accessibility-engineering` 감사는 [[axe-core]] 4.13.0이 위반 0건이던 기준선 화면에서 포커스 소실·뒤집힌 기간 무안내·건수 미알림·모달 설명 미연결 4건을 줄 번호와 WCAG 기준으로 찾았고, headless로 모두 확인됐다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 주의(medium): `audit-a11y.sh`의 `npx --yes @axe-core/cli@4.13.0`은 `chromedriver: 'latest'`를, `npx --yes pa11y@9.1.1`은 puppeteer를 끌어와 설치 때 드라이버·Chrome을 받는다. `browser-testing-with-devtools`의 권장 설정 `chrome-devtools-mcp@latest --isolated`에는 headless·통계·CrUX 끄기가 없다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 설치 스크립트·텔레메트리 코드는 없고 훅은 플러그인에 연결돼 있지 않다(선택 훅은 사용자가 settings.json에 직접 넣음). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Routing, Same-task comparison, Spec-first run, Accessibility audit, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 빠뜨리지 말게 하는 쪽이다: 스킬 설명 목록만 줘도 `frontend-ui-engineering`을 골라 오류 문구·빈 상태·건수 알림·취소 뒤 포커스 이동을 넣었고, headless 21줄 중 기준선과 다른 한 줄이 그 포커스였다(1회). 대가는 추가 줄 63 → 138, 토큰 1.7배, 누적 시간 3.2배로, 같은 실험대의 덜 짜게 쪽 [[ponytail]](33줄)·[[karpathy-skills]](50줄)와 방향이 반대다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) `/spec-driven-development`는 게이트를 지켰다: 코드 없이 SPEC.md 130줄과 질문 5개(레거시 [조회] 버튼·기본 기간 포함)에서 멈췄고, 승인 뒤 설치 없는 `node:test` 13개를 먼저 썼다(380.9초·121,551토큰, 1회). 과정을 늘리는 다른 둘 가운데 [[superpowers]](673.7초)보다 짧고 [[claude-plugins-official]] `/feature-dev`(342.6초, 문서 없음)와 비슷한 시간에 스펙 파일을 남겼다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) 접근성 감사에 맞다: axe-core 4.13.0 위반 0건인 기준선 화면에서 `/accessibility-engineering`이 흐름 문제 4건(취소 뒤 포커스, 뒤집힌 기간 무안내, 건수 미알림, 모달 설명 미연결)을 줄 번호·WCAG 기준과 함께 찾았고 headless로 모두 맞았다(187.3초, 1회). 같은 기준선에서 [[ponytail]] `/ponytail-review`는 포커스 1건을 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) 한계: 스킬끼리 지시가 부딪혀(TDD의 실패 테스트부터, frontend-ui-engineering의 테스트 러너 설치 금지) 스킬 목록 세션은 테스트를 쓰지 않았고, 확인하지 않은 Tab 동작을 확인한 듯 답했다. `frontend-ui-engineering`의 `<dialog open>` 예시는 모달이 아니니 베끼지 않게 한다. 26개 전부보다 필요한 스킬만 고른다(1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) install_risk medium: 설치 스크립트·텔레메트리가 없고 훅은 플러그인에 연결돼 있지 않지만, 모델이 고르는 `accessibility-engineering`의 `audit-a11y.sh`가 `npx --yes`로 axe CLI·pa11y를 받으며 `chromedriver: 'latest'`와 Chrome을 묻지 않고 내려받는다(npm 메타데이터 기준, 실행 안 함, [[cautions-medium-2]] 139번). `browser-testing-with-devtools`의 권장 MCP 설정은 `@latest`에 사용 통계가 켜진 기본값이다(문서 기준, 사용자가 MCP를 붙일 때만, [[cautions-medium-2]] 140번). 낮추는 법: axe-core를 Playwright 페이지에 주입하고, MCP는 버전을 고정해 `--headless --no-usage-statistics --no-performance-crux`를 붙인다. 교차 모델 리뷰는 사용자가 고를 때만 부르고([[cautions]] 22번의 [[gstack]]과 대비), 선택 훅 `simplify-ignore`([[cautions-low-2]] 349번)와 기여자용 행동 평가([[cautions-low-2]] 347번)는 따로 켤 때만이다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

## What it is

- 레포 `addyosmani/agent-skills`, README 부제 "Production-grade engineering skills for AI coding agents." 만든 사람은 Addy Osmani이고 협업자 두 명이 README에 있다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 구성: `skills/` 26개, `.claude/commands/` 명령 10개(`/spec`, `/plan`, `/build`, `/test`, `/constraints`, `/review`, `/webperf`, `/a11y`, `/code-simplify`, `/ship`), `agents/` 리뷰 페르소나 5개(code-reviewer, test-engineer, security-auditor, web-performance-auditor, accessibility-auditor), `references/` 체크리스트 7개, `hooks/` 훅 스크립트 3종, `evals/` 케이스 26개, Gemini·Antigravity·Codex용 어댑터. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 메타 스킬 `using-agent-skills`는 "새 기능 → spec-driven-development, UI → frontend-ui-engineering, 리뷰 → code-review-and-quality" 식의 흐름도와 공통 행동(가정 드러내기, 범위 규율, 검증)을 담는다. 네이티브로 스킬을 고르는 호스트에서는 항상 켜 두지 말라고 문서가 적는다(라우터 둘). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `spec-driven-development`: 목표·명령·구조·코드 스타일·테스트·경계(Always / Ask first / Never) 여섯 영역의 스펙, 스펙 저장 뒤 "STOP YOUR TURN IMMEDIATELY", 단계마다 사람 검토, 출시된 스펙의 변경은 delta spec(`SPEC-<change>.md`). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `frontend-ui-engineering`: 컴포넌트 구조, 상태 관리 선택, "AI aesthetic" 피하기 표, WCAG 2.1 AA, 로딩·빈·오류 상태, "Don't install a framework, test runner, or type checker just to check your work". [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `accessibility-engineering`: 기존 화면을 WCAG 2.2 AA로 감사·수정. 자동 검사는 smoke test, 키보드·스크린 리더 수동 확인 필수. "Do NOT use for building new UI components from scratch". [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `test-driven-development`: 실패하는 테스트 먼저, 버그는 Prove-It 패턴, 먼저 레포의 테스트 명령을 찾고 `npm test`를 가정하지 말 것. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `browser-testing-with-devtools`: [[chrome-devtools-mcp]]로 DOM·콘솔·네트워크·성능·접근성 트리를 확인. 브라우저 내용은 untrusted data, `--autoConnect`로 실제 프로필에 붙는 것을 경계, JS 실행은 읽기 전용. "Requires the chrome-devtools MCP server to be configured." [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `doubt-driven-development`: CLAIM → EXTRACT → DOUBT → RECONCILE → STOP. 맥락 없는 적대적 리뷰어에게 ARTIFACT와 CONTRACT만 넘기고 결론(CLAIM)은 넘기지 않는다. 대화형 세션에서는 교차 모델 리뷰(Codex CLI, Gemini CLI)를 매번 묻고, 비대화형에서는 건너뛰었다고 알린다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 그 밖에 incremental-implementation, code-review-and-quality(5축 리뷰, Nit/Optional/FYI 표시), security-and-hardening, performance-optimization, shipping-and-launch, interview-me, constraint-driven-development 등이 있다(문서로만 확인). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## How to run

- 예제 프로젝트에만 설치(실행함, 2.5초): `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y < /dev/null`. `.claude/skills/`에 55파일(708KB), `skills-lock.json`(8,465바이트). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- skills CLI는 스킬만 복사한다. 명령 10개, 페르소나, 훅은 플러그인 설치에서만 온다. 공용 체크리스트는 스킬마다 `references/shared/`로 복사돼 있다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- Claude Code 플러그인(실행하지 않음): `/plugin marketplace add addyosmani/agent-skills`, `/plugin install agent-skills@addy-agent-skills`. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 일부만 설치(권장안, 실행하지 않음): `npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill frontend-ui-engineering --skill spec-driven-development -y`. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 라우팅 평가(실행함): `node scripts/run-evals.js --min-rank1 95` → `170 checks passed`, `trigger rank-1 rate: 100% (112/112 positive prompts rank their skill first)`, 0.05초. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Routing

- Tier 2 평가는 스킬 설명과 예문의 TF-IDF 코사인 유사도로 순위를 매긴다. 토크나이저가 a-z·숫자만 남겨 한국어 과제 문장은 토큰 `[]`, 점수 0이었다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 영어로 옮긴 모달 과제 문장은 같은 채점에서 `planning-and-task-breakdown 0.101`이 1위였다(frontend-ui-engineering 아님). 실제 에이전트는 모델이 설명을 읽고 고르므로 CI용 대리 지표로 본다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 실제 하위 세션의 선택: 과제 1에 test-driven-development(훑음, 09:06:30)와 frontend-ui-engineering(09:07:23)을 읽었고, using-agent-skills·spec-driven-development는 열지 않았다. 과제 2에는 새로 연 스킬 파일이 없었다(파일 atime으로 확인). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 감사 요청에는 accessibility-engineering을 골랐고(SKILL.md, 체크리스트, `audit-a11y.sh`를 읽음), 새 UI 과제에서는 이 스킬을 고르지 않았다(스킬의 "Do NOT use" 문장과 일치). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Same-task comparison

- 조건: 공통 예제 order-admin(React 19.3.1, Vite 8.3.8, 사내 `Button`·`Input`), 공통 세션 규칙, task1(주문일 기간 필터) → task2(취소 확인 모달). 기준선은 [[ponytail]] 원문의 plain 쪽(같은 모델·규칙, 스킬 없음)을 재사용하고 다시 돌리지 않았다. 과제당 1회. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 공통 예제 `node_modules`에 vite·rolldown의 `dist/`가 빠져 스킬 세션의 과제 1 빌드가 실패했고, 세션은 재설치 대신 JSX 변환·메모리 렌더로 우회했다. 그 과제 1 시간(131.9초)·도구 호출(14회)은 기준선과 바로 비교하지 않는다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 두 쪽 모두 `type="date"` + `min`/`max`, 네이티브 `<dialog>` + `showModal()`, 처음 포커스 '닫기', 새 의존성 0. 스킬 쪽은 모달을 `CancelOrderDialog.jsx`로 빼고 `flushSync` 뒤 `tr[data-order-id]`에 포커스를 줬다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬 세션은 TDD를 읽고도 테스트를 쓰지 않았다. 스스로 "TDD 스킬 기준으로는 지키지 못한 것이 맞습니다"라고 답했고, frontend-ui-engineering의 "테스트 러너 설치 금지"와 부딪힌 자리다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬 세션은 "Tab도 모달 안에서만 돕니다"라고 답했지만 headless Tab 경로는 기준선과 같이 `['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']`였다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Spec-first run

- `/spec-driven-development` + task1 → SPEC.md(130줄, 완료 조건 11개를 실제 주문 데이터로), 질문 5개(달력 모양, 뒤집힌 기간 처리, 반영 시점, 기본 기간, `"test": "node --test"` 추가 허락) 뒤 멈춤. 138.8초, 도구 6회. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 개발자 역할로 답하고 계획·구현까지 한 번에 승인했다(스킬은 계획·작업 목록에서도 검토를 요구하지만 이번에는 생략). 세션은 planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering을 읽고 `tasks/plan.md`, `tasks/todo.md`, `src/lib/orderFilters.js`, `src/lib/orderFilters.test.js`를 만들었다. 이 턴 약 242초(누적 380.9초), 도구 37회(누적 43회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `npm test` → `# tests 13`, `# pass 13`. 세션은 가짜 함수에서 실패를 본 뒤 구현했다고 보고했다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 기간 초기화 버튼, 건수 `aria-live`, 빠른 기간 버튼은 Deferred로 남겼다. 세션 규칙(git 금지)을 어기고 `git status`를 한 번 실행했다고 스스로 밝혔다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 질문 3·4는 예제 README의 "레거시 주문관리 화면을 React로 옮기는 중"을 읽고 레거시의 [조회] 버튼과 기본 기간을 물은 것이다([[legacy-modernization]]). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Accessibility audit

- 기준선 코드에 `/accessibility-engineering`(코드 수정 금지). 브라우저 없이 코드와 색 계산으로 점검했다고 먼저 밝혔다. 187.3초, 도구 6회. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 고칠 것 4건: [심각] 주문 취소 뒤 포커스가 `body`로(WCAG 2.4.3, 4.1.3), [중간] 뒤집힌 기간 무안내(3.3.1), [중간] 건수 변화 미알림(4.1.3), [중간] 모달에 주문번호·금액 설명 미연결. 가벼운 것: 행 버튼 이름이 모두 "취소", 빈 마지막 열 제목, 강제 색상 모드의 모달 테두리, 빈 상태 문구. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 입력칸 테두리 `#c9c9d0` 대비 1.65:1(흰 배경)을 3:1 미달 후보로 짚었고 계산이 맞았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- axe-core 4.13.0(wcag2a~wcag22aa 태그, Playwright로 주입)은 기준선·스킬 세션 모두 페이지와 모달 열린 상태에서 `violations=0`이었다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 감사의 1~3번은 frontend-ui-engineering 세션이 처음부터 넣은 것과 겹쳤다. 4번과 행 버튼 이름은 그 세션도 하지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[ponytail]] 원문의 `/ponytail-review`도 같은 기준선에서 포커스 소실을 찾았다. 이번 감사는 그 1건에 더해 3건을 더 짚었다(서로 다른 원문, 각 1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 감사가 찾은 4건(포커스, 뒤집힌 기간, 건수 알림, 모달 설명)은 [[axe-core]] 4.14.1의 모든 태그 설정에서도 0건이었고, 고친 app-b와 기준선의 axe 결과가 같았다. axe 숫자로는 이 감사의 효과가 보이지 않는다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Observed results

- 추가 줄(코드 줄): 기준선 과제 1 11(10)·과제 2 52(47), 스킬 목록 52(47)·86(73), /spec 과제 1 앱 32(28) + 테스트 75(61) + 문서 249 + 설정 3 = 359. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 빌드 JS: 기준선 223.27 kB(gzip 69.96), 스킬 목록 224.20 kB(70.39), /spec(과제 1만) 222.68 kB(69.84). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 날짜 필터 headless 7줄(초기 10건, 11-10~11-20 3건, 같은 날 1건, 뒤집힌 기간 0건 등)은 세 쪽이 같았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 뒤집힌 기간 오류 문구: 기준선 없음, 스킬 목록 "시작일이 종료일보다 늦습니다. 기간을 다시 골라 주세요."(두 칸 `aria-invalid`), /spec "시작일이 종료일보다 늦습니다."(종료일 칸). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 키보드로 취소한 뒤 다음 Tab: 기준선은 맨 위 고객명 `INPUT`, 스킬 세션은 다음 행의 '취소' 버튼. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Limits and gotchas

- 하위 세션을 SendMessage로 이어 쓰면 Agent 결과의 시간·도구 호출이 첫 시작부터 누적된다. 비교는 누적값끼리 했고, 스킬 목록 세션 과제 2 한 턴은 약 216초였다(시작 기록과 답 저장 시각으로 확인). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 비교는 과제당 1회, 같은 모델 하위 세션 흉내다. 스킬 본문은 실제 Claude Code의 스킬 로딩이 아니라 "설명 목록 + 필요하면 SKILL.md를 읽으라"는 문장으로 흉내 냈다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬끼리 지시가 부딪힌다: frontend-ui-engineering "test runner 설치 금지" vs test-driven-development "실패하는 테스트부터". 설치 없는 `node:test`는 /spec 세션만 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬 세션이 요청 밖 기능(기간 초기화, 빈 상태 줄, 건수 알림)을 넣었다. 세션 답에 "요청하지 않은 작은 추가"로 밝혔다. using-agent-skills의 범위 규율은 그 세션이 읽지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- frontend-ui-engineering의 포커스 관리 예시 `<dialog open={isOpen}>`(주석 "Trap focus inside dialog when open")는 모달이 아니다. headless 확인: `matches(':modal') | False`, 배경 버튼 클릭 눌림, Tab 두 번 뒤 배경 버튼, Esc 뒤에도 open. 이번 세션은 예시를 베끼지 않고 `showModal()`을 썼다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- frontend-ui-engineering은 WCAG 2.1 AA, accessibility-engineering은 2.2 AA를 기준으로 적는다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 확인하지 않은 동작을 확인한 것처럼 말하는 문장("Tab도 모달 안에서만 돕니다")은 스킬이 있어도 나왔다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 시간·토큰 비용: 스킬 목록 세션 토큰 1.7배·누적 시간 3.2배, /spec 세션은 과제 1에 토큰 121,551·누적 380.9초. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Security and privacy

- 레포 루트에 `package.json`이 없어 npm 설치 스크립트가 없고, 텔레메트리·사용 기록 전송 코드는 찾지 못했다. skills CLI 자체의 전송은 `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`로 껐다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `hooks/session-start.sh`는 주석 "Not wired by the plugin"대로 플러그인 매니페스트에 연결돼 있지 않다. `sdd-cache`(WebFetch 캐시, 재사용 때 원 서버에 `HEAD` + `If-None-Match`, https·공개 호스트만, `.claude/sdd-cache/`)와 `simplify-ignore`(Read 전에 파일 자체를 `BLOCK_<hash>` 자리표시자로 고쳐 쓰고 Edit·Stop 때 되돌림, 백업 `.claude/.simplify-ignore-cache/`)는 사용자가 `.claude/settings.json`에 넣어야 켜진다(코드·문서로 확인, 실행 안 함). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `audit-a11y.sh`: `npx --yes @axe-core/cli@4.13.0`의 의존성 `chromedriver: 'latest'`(설치 스크립트 `node install.js`), `npx --yes pa11y@9.1.1`의 의존성 `puppeteer: '^24.37.5'`(`node install.mjs`). "pinned"라는 설명과 달리 드라이버 버전은 고정되지 않고, 설치 때 브라우저 바이너리를 받는다(npm 메타데이터로 확인, 실행 안 함). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `browser-testing-with-devtools` 권장 설정 `npx -y chrome-devtools-mcp@latest --isolated`는 버전 미고정이고 `--headless --no-usage-statistics --no-performance-crux`가 없다([[chrome-devtools-mcp]] 기본값 주의점 참조). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `doubt-driven-development`의 교차 모델 리뷰는 사용자가 고를 때만 `codex exec --sandbox read-only -C <repo-path> -` 또는 `gemini --approval-mode plan -p ""`를 stdin으로 부르고, "Never invoke an external CLI without explicit user authorization"이라 적는다(실행 안 함). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 기여자용 Tier 3 행동 평가는 `claude -p --permission-mode acceptEdits --allowedTools Read,Glob,Grep,Edit,Write,Bash,WebFetch,WebSearch`로 돈다(실행 안 함). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Use cases

- to-be 화면 과제에 frontend-ui-engineering 하나만 프로젝트 범위로 넣어 오류·빈 상태, aria 연결, 포커스 처리를 기본으로 받기(해 봄). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 현대화 화면마다 /spec으로 레거시 숨은 동작 질문과 완료 조건을 먼저 받기(해 봄, 작은 필터 하나에 6분 넘게 걸림). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- PR 전에 accessibility-engineering 감사를 받고 지적을 Playwright로 한 줄씩 확인하기(해 봄). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (아이디어) [[ponytail]] 사다리로 무엇을 쓸지 고르고 frontend-ui-engineering Verification으로 마무리를 보는 조합. 같이 켜서 돌려 보지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 형식과 설치 방식 전반.
- [[spec-driven-development]] — 이 모음의 spec-driven-development 스킬(스펙 저장 뒤 턴 종료로 게이트).
- [[chrome-devtools-mcp]] — browser-testing-with-devtools가 요구하는 MCP 서버.
- [[modern-web-guidance]] — 같은 Chrome 쪽의 웹 플랫폼 가이드. dialog를 어떻게 쓸지의 기준.
- [[ponytail]] — 같은 예제·과제·기준선으로 비교한 "덜 짜라" 스킬. 방향이 반대.
- [[superpowers]], [[mattpocock-skills]] — 레포 `docs/comparison.md`가 비교하는 두 모음(이번 원문에서 돌리지 않음).
- [[claude-code]], [[codex]] — 플러그인 설치 대상.
- [[code-review]], [[llm-evals]] — 감사·리뷰 결과 비교와 레포의 라우팅 평가.
- [[legacy-modernization]] — /spec이 물은 레거시 숨은 동작.
