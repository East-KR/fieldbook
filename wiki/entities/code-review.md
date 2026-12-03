---
name: code-review
description: AI 코드 리뷰. LLM이 diff를 읽고 줄 단위 지적을 남기게 하는 방식과 도구. 리뷰 대상 선별, 내장 규칙의 실체, 팀 규칙 파일, 위임(호스트 에이전트) 방식, 커버리지 확인, 지적 재현, LLM 리뷰와 결정적 탐지기를 함께 쓰는 디자인 리뷰(Impeccable critique, Hallmark 렌더 린트), 군더더기·의존성 리뷰(Ponytail), 사람이 단 리뷰를 에이전트에게 넘기는 방식과 코드 전 계획 리뷰(Plannotator), 프롬프트 회귀 테스트를 PR 게이트로 쓰는 법(promptfoo), 리뷰 역할 파일(agency-agents), 역할 플러그인의 code-review 스킬(knowledge-work-plugins), 구현 전 명세를 맥락 없는 서브에이전트가 리뷰하는 방식(Elephant-Goldfish Model), 계약부터 리뷰하자는 아이디어(Truss)를 볼 때 읽는다.
aliases: ["코드 리뷰", "AI 코드 리뷰", "code review", "AI code review", "PR 리뷰", "LLM 리뷰", "위임 리뷰", "delegate review", "리뷰 커버리지", "디자인 리뷰", "design critique", "렌더 린트", "Code Reviewer 역할"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [코드 리뷰, AI]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-open-code-review, 2026-12-01-modern-web-guidance-src, 2026-12-01-astryx, 2026-12-01-impeccable, 2026-12-01-understand-anything, 2026-12-01-ponytail, 2026-12-01-plannotator, 2026-12-01-hallmark, 2026-12-01-promptfoo, 2026-12-01-agency-agents, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-ecc, 2026-12-01-truss, 2026-12-01-distilly, 2026-12-01-thinkrail]
---

## Current picture

- 위키에서 직접 돌린 AI 리뷰는 넷이다(was 둘 until 2026-12-01, per 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model; 그 전에는 하나, per 2026-12-01-open-code-review): [[open-code-review]] 위임 모드 한 번(파일과 규칙은 `ocr`가 정하고 지적은 Claude Code가 함), [[ponytail]] `/ponytail-review` 두 번(SKILL.md 절차를 새 하위 세션이 따름), [[knowledge-work-plugins]] engineering `code-review` 한 번(합성 React diff, 새 하위 세션), [[elephant-goldfish-model]] 구현 전 명세 리뷰 두 라운드(Goldfish 서브에이전트 2명씩). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 버그를 심은 브랜치(13개 파일)에서 8개를 리뷰했고 커버리지 8/8, 코멘트 18건(critical 2, high 7, medium 6, low 3)이었다. 심은 문제 6종은 모두 critical이나 high로 잡혔다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 파일 선별(lock, dist, 테스트, 비밀 파일, 바이너리 제외)은 LLM 없이 결정적으로 되고, 줄 단위 지적만 LLM이 맡는 구조였다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- "내장 규칙"은 정적 분석기가 아니라 LLM에게 주는 마크다운 체크리스트라 지적의 질은 모델에 달려 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 결과 JSON은 CLI가 검증하지 않아 커버리지 검사 스크립트를 따로 만들었다. 지적 가운데 XSS 2건은 브라우저에서 재현했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 리뷰를 돕는 결정적 검사도 있다: [[modern-web-guidance]] `legacy-scan`(PR 전 점검), [[astryx]] `doctor --built`(디자인 시스템 규칙 위반), [[impeccable]] `detect`(LLM 없는 디자인 규칙 62개). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 디자인 리뷰로는 [[impeccable]] critique를 한 번 돌렸다. LLM 리뷰와 결정적 탐지기가 서로 놓친 것을 잡았다: 끊긴 링크·폰 가로 스크롤은 리뷰만, Inter 글꼴·키커는 탐지기만. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[hallmark]] 렌더 린트는 고치다 생긴 회귀(클래스 이름 충돌)를 바로 잡았고, 맥락 없는 서브에이전트 리뷰 두 번은 린트로 나올 수 없는 지적(시그니처가 부제에 묻힘, 섹션 제목이 흔함)을 냈다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- LLM 리뷰의 빈틈: `/ponytail-review`는 plain 쪽의 모달 닫은 뒤 포커스 유실을 줄 번호와 함께 찾았지만 같은 문제가 있는 다른 쪽에는 "Looks good. Ship."을 냈다. headless 브라우저 테스트로 보완해야 한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 사람 → 에이전트 방향: [[plannotator]]는 사람이 diff나 에이전트 계획에 단 줄 코멘트를 마크다운·훅 결정 JSON으로 에이전트에게 돌려준다. LLM이 지적을 만드는 [[open-code-review]]와 반대 방향이다. 줄 코멘트 3개와 계획 거절·승인으로 해 봤다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[knowledge-work-plugins]]의 engineering `code-review` 스킬(커넥터 없이 동작)을 합성 React diff(67줄)에 돌리니 심은 문제 8개를 모두 찾았다(Critical 5, Suggestions 12, Request Changes). 리뷰 축(Security, Performance, Correctness, Maintainability)에 접근성이 없어 접근성 문제는 Maintainability로 분류됐다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 구현 전 명세 리뷰: [[elephant-goldfish-model]] review-loop는 라운드마다 새 Goldfish를 띄우고, Elephant가 CONTEST(리뷰어가 읽을 수 있는 근거 필요)/ESCALATE/PROPOSE FIX/DECLINE로 정리한다. 2라운드 새 리뷰어가 1라운드 수정 안의 틀린 근거와 재조회 버그를 찾았다. 40행 명세에 두 라운드 35건이라 고르는 사람이 필요하다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 가장 중요한 주의점: `ocr`는 설정이 없으면 환경변수와 셸 설정 파일의 `ANTHROPIC_*` 키까지 찾아 쓴다. [[cautions]]의 high 항목이다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 확인하지 못한 것: 키가 필요한 전체 모드의 품질, README 벤치마크, 호스트 모델을 바꿨을 때의 차이. 위임 리뷰도 한 번만 돌렸다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- LLM 출력 검사를 PR 게이트로: [[promptfoo]]는 프롬프트 회귀 테스트를 종료 코드(실패 시 100)·JUnit XML·필터로 CI에 붙인다(키 없이 해 봄). 파일 선별은 CLI가, 지적은 LLM이 하는 [[open-code-review]]처럼 출력 조건 검사는 결정적 어서션이, 모델 채점은 채점 모델이 맡는다([[llm-evals]]). [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[agency-agents]]에는 Code Reviewer, Accessibility Auditor, Section 508 Accessibility Specialist, Reality Checker 같은 리뷰 역할 파일이 있다. 돌려 보지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 문서로만 본 새 리뷰 구조: [[thinkrail]] `reviewing-a-pr`은 단계를 형제 문서로 나누고 지적마다 재현·반박을 시도하며 사람 확인 뒤에만 `gh`로 올린다. (아이디어) [[distilly]] `work_analyzer.md`의 프론트엔드 항목을 사람 대신 팀 문서·머지된 PR 리뷰에 적용해 팀 리뷰 기준을 뽑는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-distilly | as-of: 2026-12-01]

다른 섹션: Lessons from open-code-review, Lean review with ponytail, Human review handed to the agent, LLM review plus detector, Other review aids, Reviewing specs and contracts, Related.

## Lessons from open-code-review

- 리뷰 도구는 "무엇을 리뷰하고 무엇을 건너뛰는지"와 "내장 규칙이 실제로 무엇인지"를 먼저 확인할 만하다. lock 파일이나 빌드 결과물에 코멘트를 달면 신뢰하기 어렵다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 파일 선별(lock, dist, 테스트, 비밀 파일, 바이너리 제외)은 LLM 없이 결정적으로 할 수 있다. 줄 단위 지적만 LLM이 맡는 구조로 나눌 수 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 방식은 리뷰할 파일 목록을 미리 정하므로 에이전트가 파일을 건너뛰면 커버리지(reviewed/total)에서 바로 드러난다. 예제에서는 8/8, 18건. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- "내장 규칙"이 정적 분석기가 아니라 LLM에게 주는 마크다운 체크리스트인 도구도 있다(open-code-review). 지적의 질은 모델에 달려 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 팀 규칙을 경로별로 저장소에 커밋하면(`.opencodereview/rule.json`) 누가 돌려도 같은 기준이 붙는다. 예제에서 FE 보안 규칙(DOMPurify, encodeURIComponent, useEffect 의존성)이 실제 지적의 근거가 됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 호스트 LLM이 낸 지적은 브라우저에서 재현해 "재현됨"과 "불확실"로 나눌 수 있다. 예제의 XSS 2건은 `onerror`가 실제로 실행됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 이 도구의 위임 리뷰는 같은 diff에서 심은 문제 6종을 모두 critical 또는 high로 잡았고 심지 않은 문제도 4가지 찾았다. 단 모델은 호스트 에이전트(Claude Code)였고 한 번만 돌렸다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 기본으로 `*.test.ts`, `__tests__/`, `__snapshots__/`는 리뷰하지 않는 도구도 있다(open-code-review). 테스트 코드 리뷰가 필요하면 따로 설정해야 한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 레거시 JSP 같은 미지원 확장자는 `include` 패턴으로 리뷰 대상에 넣을 수 있다. 전용 규칙은 따로 적어야 하고 `.vue`, `.svelte`는 일반 규칙이 적용된다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Lean review with ponytail

- [[ponytail]]의 `/ponytail-review`(SKILL.md 절차를 새 하위 세션이 따름)는 plain 쪽에서 "'주문 취소' 뒤 포커스가 `<body>`로 떨어진다"는 Should fix를 줄 번호와 함께 찾았고 headless 측정과 맞았다. 같은 문제가 있는 다른 쪽에는 "Looks good. Ship."을 냈다. LLM 리뷰 결과는 headless 브라우저 테스트로 보완해야 한다는 사례다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[ponytail]] 리뷰 출력 형식은 "What this change does:" → Must fix / Should fix / Nice to have 번호 목록(항목마다 What this is / Problem / Fix / If we skip it) → `Verdict:` → `Not checked:`. 쉬운 영어로 고정돼 있어 한국어로 받으려면 따로 요청해야 한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 리뷰는 두 번 모두 `Not checked:`에 "브라우저를 열지 못했다, 레포에 테스트가 없다"를 밝혔다. 리뷰가 확인하지 않은 것을 스스로 적게 하는 형식이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- `/ponytail-audit`는 같은 검사를 레포 전체에 하고 최대 20개, `Lean: -<N> lines, -<M> dependencies possible.`로 요약한다. 돌리지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Human review handed to the agent

- 사람이 단 리뷰를 에이전트에게 넘기는 방식: [[plannotator]] `review`는 diff 줄 코멘트를 `# Code Review Feedback` 마크다운(`### Line 25 (new)` 등)으로 stdout에 내고, 끝에 "Treat the findings above as unverified review input … verdict (Confirmed / Partly / Not a bug / Intended) … Do not change any code until we have discussed the verdicts" 지시를 붙인다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 계획 단계 리뷰: [[plannotator]]는 코드가 나오기 전 에이전트 계획에 줄 단위 주석(코멘트, 삭제, 전체 코멘트)을 달아 거절하고, 고친 계획을 이전 버전과의 차이(`+5/-4`)로 확인한 뒤 승인하는 흐름을 준다. 고친 계획은 직접 써서 넣었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 코드 리뷰 결정 메뉴에는 "Send with a note…", "Approve with notes"(주석이 강제 아닌 참고로 함께 감), "Approve, discard N annotations…"가 있다. 계획 리뷰는 Claude Code가 승인에 메모를 실을 수 없어 메모를 남기려면 거절해야 한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 리뷰 화면은 스크롤로 지나간 파일을 자동으로 Viewed 처리하는 것이 기본값이었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## LLM review plus detector

- [[impeccable]] critique에서 LLM 리뷰와 결정적 탐지기가 서로 놓친 것을 잡았다. 끊긴 링크·폰 가로 스크롤은 리뷰만, Inter 글꼴·키커는 탐지기만. 리뷰 A를 탐지기 결과로부터 격리하는 이유는 탐지기 결과가 리뷰 판단을 끌고 가지 않게(anchoring 방지) 하려는 것이다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `critique.md`는 A(LLM 디자인 리뷰: 닐슨 휴리스틱 10개 0~4점, 인지 부하, 감정 여정, 페르소나)와 B(탐지기+브라우저 증거)를 서로 모르게 돌리라고 한다. 이번에는 A만 격리된 서브에이전트로 돌려 보고서를 degraded로 표시했다. 결과 15/32(Poor). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 리뷰 결과는 우선순위(P0~P2)로 정리되고, 다음 단계 polish가 `critique-storage latest`로 직전 크리틱을 읽어 고친다. polish 한 번 뒤 렌더링 검사 34건이 1건이 됐다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 탐지기는 '티'까지만 본다. "분석 제품인데 데이터가 없다" 같은 지적은 LLM 리뷰가 필요했다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[hallmark]] 렌더 린트는 분석 에이전트가 고치다 만든 회귀(클래스 이름 충돌)를 바로 잡았다: `FAIL 44d`, `WARN F17`(칸 136px), `FAIL 73`(글자가 다른 요소 밑에 깔림). 서브에이전트 리뷰 두 번은 린트로 나올 수 없는 지적(시그니처가 부제에 묻힘, 섹션 제목이 흔함)을 냈다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[hallmark]] 리뷰어는 만든 스레드가 아니라 맥락 없는 서브에이전트이고, 첫 단어(fix, rebuild, recapture, ship)로 다음 행동을 정한다. 'AI 티'의 두 정의는 [[ai-slop]]에 있다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Other review aids

- [[modern-web-guidance]] `legacy-scan`은 에이전트가 만든 to-be 코드를 PR 전에 한 번 돌리는 점검용으로 맞다는 것이 원문의 판단이다. 결과가 있어도 종료 코드가 0이라 CI에서 막으려면 `totalFindings`를 읽는 스크립트가 필요하다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[astryx]] `doctor --built`는 소스를 읽어 raw 요소, 직접 그린 아이콘, 별도 스타일이 있는지 판단한다. 데모 앱 결과는 `pass: 27, warn: 0, fail: 0, info: 11`이었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (아이디어) 에이전트가 만든 화면을 `doctor`로 걸러 "raw div 없음, 하드코딩 색 없음"을 리뷰 기준으로 삼는다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[impeccable]] `detect`의 종료 코드는 0 깨끗함, 2 문제 있음, 1 검사 실패다. (아이디어) README 설명대로 `--sarif` 출력을 GitHub 코드 스캐닝에 올려 PR의 새 지적만 실패로 본다. 해 보지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (아이디어) PR 리뷰에 [[impeccable]] 명령 이름("quieter가 필요")을 써서 리뷰어와 에이전트가 같은 말을 쓰게 한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (아이디어) to-be PR 리뷰에 [[understand-anything]] `/understand-diff`와 대시보드 Diff 토글로 영향 범위를 본다. 실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) [[open-code-review]]의 `action.yml`(GitHub Actions)로 PR에 인라인 코멘트와 고정 요약 코멘트를 남긴다. 키가 필요해 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) CI에서 바뀐 화면을 [[hallmark]] `sloplint --render --json`이나 `--url`로 검사하고 종료 코드(FAIL이 있으면 1)로 막는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[promptfoo]] CI 게이트(해 봄): `--filter-providers`, `--filter-prompts`, 종료 코드(실패 시 100), JUnit XML, 또는 vitest·Node 테스트 안의 `promptfoo.evaluate()`로 PR마다 프롬프트 회귀 테스트를 돌린다. (아이디어) 공식 GitHub Action `promptfoo/promptfoo-action@v1`로 바뀐 프롬프트의 전후 비교를 PR 댓글로 남긴다(모델 키가 필요해 해 보지 않음). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[agency-agents]] 리뷰 역할(Code Reviewer, Accessibility Auditor, Section 508 Accessibility Specialist, Reality Checker)은 돌려 보지 않았다. Code Reviewer는 `/code-review`·`/security-review`와 겹친다. (아이디어) `tools: Read, Grep, Glob`로 좁혀 to-be 화면 리뷰어로 두고 headless 확인 + axe와 함께 쓴다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[ecc]] `/code-review`는 code-reviewer 에이전트로 넘기고, `react-reviewer`(tools: Read, Grep, Glob, Bash)가 React 레인을 맡는다(파일만 읽음). [[agentshield]]는 에이전트 설정 파일 리뷰 게이트로 쓸 수 있다(`--baseline … --gate`, 문서에 따르면). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (아이디어) [[knowledge-work-plugins]] code-review에 Accessibility 축과 사내 컴포넌트 규칙을 더하고 design `accessibility-review`의 WCAG 수준(2.5.5는 AAA)을 바로잡아 팀 버전으로 쓴다. 감사 결과는 axe-core·headless로 확인한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[thinkrail]]의 `reviewing-a-pr` 스킬은 intake → measuring → mapping → hunting → challenging → assessing → brief → posting 단계를 형제 문서로 나누고, 지적마다 재현·반박을 시도하며, GitHub 리뷰는 사람 확인 뒤에만 `gh`로 올린다(문서). 계획 단계 리뷰어의 JSON 판정은 형식이 틀리면 승인이 아니라 실패로 처리된다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) [[distilly]] `work_analyzer.md`의 프론트엔드 항목(컴포넌트 분리, 성능, API 오류 처리, ESLint·Prettier, 테스트, 접근성·반응형·호환성 CR 관점)을 사람 대신 팀 컨벤션·ADR·머지된 PR 리뷰에 적용해 팀 리뷰 기준을 정리하는 체크리스트로 쓴다. 사람이 아니라 팀이 대상이라 Persona가 필요 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Reviewing specs and contracts

- 구현 전 명세 리뷰 예: [[elephant-goldfish-model]] review-loop가 라운드마다 새 Goldfish를 띄우고, Elephant가 CONTEST(리뷰어가 읽을 수 있는 근거 필요)/ESCALATE/PROPOSE FIX/DECLINE로 정리한다. 2라운드 새 리뷰어가 1라운드 수정 안의 틀린 근거와 재조회 버그를 찾았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 1라운드에서 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 모두 짚었고, 리뷰어 토큰은 두 라운드 243,768, 시간은 11분 19초였다. 마지막 라운드의 수정은 아무도 리뷰하지 않은 채 남는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰를 "검증되지 않은 입력"으로 다루는 장치가 [[plannotator]]와 닮았다(Plannotator의 Confirmed/Partly/Not a bug/Intended 판정 ↔ EGM의 CONTEST 근거 규칙). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) [[truss]]처럼 함수마다 requires·ensures·effects·terminates 네 칸을 먼저 쓰게 하면, 에이전트가 쓴 코드를 리뷰할 때 구현보다 짧은 계약부터 볼 수 있다. Truss 문서 9장은 약한 계약("잔액은 늘지 않는다")이 잔액을 0으로 만드는 구현도 통과시킨다고 보여 준다. 리뷰할 곳은 계약이다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 설계 승인 게이트의 위치 비교(훅·리뷰 루프·스킬 문장)는 [[spec-driven-development]]에 모았다. [[thinkrail]]은 brainstorming 스킬 문장으로만 승인을 요구한다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Related

- [[open-code-review]] — 파일 선별은 CLI, 지적은 LLM이 하는 리뷰 도구.
- [[agent-skills]] — 위임 리뷰 절차가 SKILL.md로 호스트 에이전트에 들어간다.
- [[legacy-modernization]] — JSP를 포함한 to-be PR 검토.
- [[modern-web-guidance]] — PR 전 정적 점검(`legacy-scan`).
- [[astryx]] — 디자인 시스템 규칙 검사(`doctor`).
- [[impeccable]] — LLM 디자인 리뷰와 결정적 탐지기를 함께 쓰는 critique.
- [[understand-anything]] — `/understand-diff`로 PR 영향 범위를 보는 아이디어.
- [[ponytail]] — 군더더기·의존성 기준 리뷰(`/ponytail-review`)와 레포 감사(`/ponytail-audit`).
- [[plannotator]] — 사람이 계획·diff에 단 줄 코멘트를 에이전트에게 "검증되지 않은 입력"으로 넘긴다.
- [[hallmark]] — 렌더 린트와 맥락 없는 서브에이전트 리뷰.
- [[ai-slop]] — 디자인 리뷰 규칙의 'AI 티' 정의 비교.
- [[claude-code]] — 위임 모드의 호스트 에이전트, Plannotator 훅.
- [[codex]] — 위임 모드가 지원하는 다른 호스트 에이전트.
- [[cautions]] — `ocr` 키 자동 탐색 주의점.
- [[promptfoo]] — 프롬프트 회귀 테스트를 PR 게이트로(종료 코드, JUnit XML, GitHub Action).
- [[agency-agents]] — 리뷰 역할 파일(돌려 보지 않음).
- [[llm-evals]] — 결정적 어서션과 모델 채점, 리뷰 결과 검증 스크립트.
- [[knowledge-work-plugins]] — engineering code-review 스킬(심은 문제 8/8), design accessibility-review.
- [[elephant-goldfish-model]] — 구현 전 명세를 맥락 없는 서브에이전트가 리뷰하는 review-loop.
- [[ecc]], [[agentshield]] — `/code-review`·`react-reviewer` 에이전트, 설정 파일 리뷰 게이트.
- [[truss]] — 계약을 먼저 쓰고 계약을 리뷰하자는 아이디어.
- [[thinkrail]] — `reviewing-a-pr` 단계 스킬과 계획 단계 리뷰어(문서).
- [[distilly]] — Work 갈래의 CR 관점 추출을 팀 기준 정리에 빌리는 아이디어.
- [[spec-driven-development]] — 구현 전 설계를 확인하는 게이트 비교.
