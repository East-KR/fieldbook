---
name: code-review
description: AI 코드 리뷰. LLM이 diff를 읽고 줄 단위 지적을 남기게 하는 방식과 도구. 리뷰 대상 선별, 내장 규칙의 실체, 팀 규칙 파일, 위임(호스트 에이전트) 방식, 커버리지 확인, 지적 재현, LLM 리뷰와 결정적 탐지기를 함께 쓰는 디자인 리뷰(Impeccable critique, Hallmark 렌더 린트), 군더더기·의존성 리뷰(Ponytail), 사람이 단 리뷰를 에이전트에게 넘기는 방식과 코드 전 계획 리뷰(Plannotator), 프롬프트 회귀 테스트를 PR 게이트로 쓰는 법(promptfoo), 리뷰 역할 파일(agency-agents), 역할 플러그인의 code-review 스킬(knowledge-work-plugins), 구현 전 명세를 맥락 없는 서브에이전트가 리뷰하는 방식(Elephant-Goldfish Model), 계약부터 리뷰하자는 아이디어(Truss)를 볼 때 읽는다. 2026-12-04 스킬 리뷰(gstack `/review`의 비용과 contract, mattpocock-skills code-review의 Standards·Spec 두 갈래, Superpowers 최종 리뷰어, addyosmani 접근성 감사가 axe 0건 화면에서 찾은 흐름 문제)도 있다. 2026-12-04 둘째 묶음의 pr-review-toolkit(로컬 변경)과 code-review 플러그인(GitHub PR 전용)의 차이, 브라우저 없이 찾은 접근성·레이아웃 지적, web-design-guidelines UI 리뷰의 정확도(세부는 맞히고 390px 넘침은 놓침), 성능 규칙 리뷰, 애니메이션 리뷰의 Block/Approve 형식도 있다. 2026-12-04 다섯째 스킬 묶음의 보안 리뷰 스킬 A/B(Trail of Bits 스킬 유무 모두 12/12, Semgrep 단독 4/12, fp-check 오탐 거르기)도 있다.
aliases: ["코드 리뷰", "AI 코드 리뷰", "code review", "AI code review", "PR 리뷰", "LLM 리뷰", "위임 리뷰", "delegate review", "리뷰 커버리지", "디자인 리뷰", "design critique", "렌더 린트", "Code Reviewer 역할"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [코드 리뷰, AI]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-open-code-review, 2026-12-01-modern-web-guidance-src, 2026-12-01-astryx, 2026-12-01-impeccable, 2026-12-01-understand-anything, 2026-12-01-ponytail, 2026-12-01-plannotator, 2026-12-01-hallmark, 2026-12-01-promptfoo, 2026-12-01-agency-agents, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-ecc, 2026-12-01-truss, 2026-12-01-distilly, 2026-12-01-thinkrail, 2026-12-04-gstack, 2026-12-04-superpowers, 2026-12-04-mattpocock-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-claude-plugins-official, 2026-12-04-vercel-agent-skills, 2026-12-04-emilkowalski-skills, 2026-12-04-react-doctor, 2026-12-04-trailofbits-skills, 2026-12-04-openai-skills, 2026-12-04-axe-core, 2026-12-09-anneal]
---

## Current picture

- 위키에서 직접 돌린 AI 리뷰는 열셋이다(was 여덟 until 2026-12-04, per 2026-12-04-claude-plugins-official, 2026-12-04-vercel-agent-skills, 2026-12-04-emilkowalski-skills; 그 전에는 넷 until 2026-12-04, per 2026-12-04-gstack, 2026-12-04-superpowers, 2026-12-04-addyosmani-agent-skills; 그 전에는 둘 until 2026-12-01, per 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model; 그 전에는 하나, per 2026-12-01-open-code-review): [[open-code-review]] 위임 모드 한 번(파일과 규칙은 `ocr`가 정하고 지적은 Claude Code가 함), [[ponytail]] `/ponytail-review` 두 번(SKILL.md 절차를 새 하위 세션이 따름), [[knowledge-work-plugins]] engineering `code-review` 한 번(합성 React diff, 새 하위 세션), [[elephant-goldfish-model]] 구현 전 명세 리뷰 두 라운드(Goldfish 서브에이전트 2명씩), 그리고 2026-12-04의 [[gstack]] `/review` 한 번과 같은 diff 비교 세션(환경의 `code-review` 스킬) 한 번, [[superpowers]] 최종 리뷰어(opus) 한 번, [[addyosmani-agent-skills]] `/accessibility-engineering` 감사 한 번, 그리고 둘째 묶음의 [[claude-plugins-official]] `/pr-review-toolkit:review-pr`(같은 세션에서 diff 두 개)와 `/feature-dev` 리뷰 서브에이전트 셋, [[vercel-agent-skills]] web-design-guidelines UI 리뷰(네 벌)와 react-best-practices 성능 리뷰, [[emilkowalski-skills]] `/review-animations` 자기 리뷰 두 번(모두 하위 세션 흉내). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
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
- 2026-12-04 스킬 리뷰: [[gstack]] `/review`는 12줄 diff에 605.1초·188,612토큰을 쓰고 비교 세션(112.9초·59,088토큰)과 같은 결론을 냈다(시간 5.4배, 토큰 3.2배). [[addyosmani-agent-skills]] 접근성 감사는 axe-core 위반 0건인 화면에서 흐름 문제 4건을 줄 번호·WCAG 기준과 함께 찾았고 headless로 모두 맞았다. [[superpowers]] 최종 리뷰어(opus)의 브라우저 동작 지적 1건은 절반만 재현됐다. 세부는 Skill-based reviews. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 2026-12-04 둘째 묶음 리뷰: 같은 12줄 diff에 [[claude-plugins-official]] `review-pr`(221.0초·65,451토큰)은 gstack `/review`·mattpocock `code-review`와 같은 결론을 냈고, 과제 2 모달 diff에서 "취소 뒤 포커스 body"와 "408px 미만 모달 10px 넘침"을 브라우저 없이 찾아 headless로 둘 다 맞았다. [[vercel-agent-skills]] web-design-guidelines 리뷰는 코드로 알 수 있는 세부(포커스 `BODY` 4/4, 대비 1.65·3.32)는 맞히고 렌더링해야 보이는 390px 넘침 세 건은 모두 놓쳤다. 이름이 같은 code-review 플러그인은 GitHub PR 전용이다. 세부는 Skill-based reviews. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

다른 섹션: Lessons from open-code-review, Lean review with ponytail, Human review handed to the agent, LLM review plus detector, Other review aids, Reviewing specs and contracts, Skill-based reviews, Related.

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
- 숫자로 떨어지는 접근성 규칙은 규칙 엔진에: [[vercel-agent-skills]] web-design-guidelines 리뷰가 코드로 계산한 칩 숫자 대비 3.32:1(실측 3.31)을 [[axe-core]] `color-contrast`는 분석 한 번(0.2초 남짓)에 같은 숫자로 짚었다. 같은 리뷰가 놓친 390px 넘침은 axe도 못 잡았다. 대비 같은 숫자는 axe에 맡기고 LLM 리뷰는 흐름 문제에 쓰는 분업이 맞았다(1회). [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Reviewing specs and contracts

- 구현 전 명세 리뷰 예: [[elephant-goldfish-model]] review-loop가 라운드마다 새 Goldfish를 띄우고, Elephant가 CONTEST(리뷰어가 읽을 수 있는 근거 필요)/ESCALATE/PROPOSE FIX/DECLINE로 정리한다. 2라운드 새 리뷰어가 1라운드 수정 안의 틀린 근거와 재조회 버그를 찾았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 1라운드에서 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 모두 짚었고, 리뷰어 토큰은 두 라운드 243,768, 시간은 11분 19초였다. 마지막 라운드의 수정은 아무도 리뷰하지 않은 채 남는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰를 "검증되지 않은 입력"으로 다루는 장치가 [[plannotator]]와 닮았다(Plannotator의 Confirmed/Partly/Not a bug/Intended 판정 ↔ EGM의 CONTEST 근거 규칙). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) [[truss]]처럼 함수마다 requires·ensures·effects·terminates 네 칸을 먼저 쓰게 하면, 에이전트가 쓴 코드를 리뷰할 때 구현보다 짧은 계약부터 볼 수 있다. Truss 문서 9장은 약한 계약("잔액은 늘지 않는다")이 잔액을 0으로 만드는 구현도 통과시킨다고 보여 준다. 리뷰할 곳은 계약이다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[anneal]] README 비교표는 사람이 볼 곳을 "모든 `unsafe` 블록과 안전 조건"에서 "명세와 TCB 감사 기록(증명과 구현 본문은 아님)"으로 줄인다고 주장한다. `boundary-audit` 스킬은 검증 통과 뒤 대화 기록이 없는 읽기 전용 서브에이전트를 새로 띄워 빌드 플래그 차이·FFI 시그니처·약한 명세를 감사한다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- (아이디어) AI가 쓴 PR을 볼 때 구현보다 "무엇을 약속했나(타입·계약·테스트 이름)"와 "무엇을 가정했나(설정·플래그·건너뛴 검사)"부터 보는 체크리스트. [[superpowers]] verification-before-completion과 함께 쓴다. 형식 검증 개념은 [[formal-verification]]. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 설계 승인 게이트의 위치 비교(훅·리뷰 루프·스킬 문장)는 [[spec-driven-development]]에 모았다. [[thinkrail]]은 brainstorming 스킬 문장으로만 승인을 요구한다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Skill-based reviews

- [[gstack]] `/review`(흉내 하위 세션, Claude Opus 5.5): 12줄 기준선 diff에 첫 답까지 605.1초·188,612토큰·도구 39회, 서브에이전트 1(적대적 리뷰), MDN 웹 검색 1. 결과 `Pre-Landing Review: 1 issues (0 critical, 1 informational) — INCOMPLETE`(브라우저 확인 불가, confidence 7/10). 같은 diff를 비교 세션(환경의 `code-review` 스킬을 스스로 사용)은 112.9초·59,088토큰·도구 8회로 "막을 문제 없음"을 냈다. 결론은 같고 비용은 시간 5.4배, 토큰 3.2배다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 두 리뷰 모두 기준선 작성 세션이 처음 답에 이미 밝힌 한계(키보드 입력이 min/max를 넘어 뒤집힌 기간에 안내가 없음)를 다시 찾았다. gstack만 5자리 연도 경우를, 비교 세션만 시각이 붙은 API 날짜 경우를 더 냈다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- gstack `/review` contract 4항목(전문 리뷰어 선택 출력, "Think like an attacker and a chaos engineer" 서브에이전트, 다른 모델 의견 상태, `Pre-Landing Review` + `Gate edits`)이 모두 남았다. 막기(`CRITICAL`)는 `path:line`·원문 인용·도달 경로·호출부 확인 4조건을 요구한다. 다른 모델 의견은 기본으로 Codex에 코드·diff를 보낸다([[cautions]] 22번). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[mattpocock-skills]] `code-review`: 고정점 이후 diff를 Standards(레포 규칙 + Fowler 냄새 12개, 레포 규칙이 우선)와 Spec(원래 이슈) 두 하위 에이전트로 나눠 보고 결과를 합치거나 재순위하지 않는다. 문서·코드로만 확인했다(실행 안 함). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[superpowers]] 최종 리뷰어(opus, 255.7초, 87,969토큰)가 Minor 6건 중 1건("반쯤 친 날짜를 기간 지우기가 못 비운다, 반쯤 쳐도 버튼 비활성")을 냈고, headless 확인에서 버튼 비활성은 맞고 "조각이 남는다"는 재현되지 않았다. LLM 리뷰의 브라우저 동작 추론이 절반만 맞은 사례로, `/ponytail-review`가 한쪽에서만 포커스 문제를 잡은 것과 같은 결이다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 접근성 감사: 같은 기준선 코드(스킬 없이 만든 기간 필터 + 취소 모달)에 [[addyosmani-agent-skills]] `/accessibility-engineering`(코드 수정 금지, 브라우저 없음)을 돌리자 고칠 것 4건(주문 취소 뒤 포커스 `body`, 뒤집힌 기간 무안내, 건수 미알림, 모달 설명 미연결)과 가벼운 것 4건을 줄 번호·WCAG 기준과 함께 냈고 headless로 모두 맞았다(187.3초, 도구 6회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 같은 화면에 axe-core 4.13.0(wcag2a~wcag22aa)은 페이지·모달 모두 위반 0건이었다. 감사가 찾은 것은 모두 흐름 문제다. [[ponytail]] 원문의 `/ponytail-review`는 같은 기준선에서 포커스 1건을 찾았다. 감사가 짚은 항목을 Playwright로 한 줄씩 확인하면 감사의 말과 실제 동작을 맞춰 볼 수 있다는 것이 원문의 판단이다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 버그를 심고 QA를 맡기는 리뷰: gstack `/qa`는 기준선 diff에 심은 버그 2개를 원인 줄까지 찾아 고쳤고, [[anthropic-skills]] webapp-testing 세션은 증상 설명 없이 심은 취소 버그를 재현 단계·원인 줄과 함께 찾았다([[llm-evals]]). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[claude-plugins-official]]의 두 리뷰 플러그인을 구분한다: `pr-review-toolkit` `review-pr`은 로컬 변경을 에이전트 6개(code-reviewer `model: opus`, silent-failure-hunter, code-simplifier, comment-analyzer, pr-test-analyzer, type-design-analyzer) 중 골라 보고 Critical/Important/Suggestions/Strengths로 모으며, code-reviewer는 확신도 80 이상만 낸다. `code-review` 플러그인은 `allowed-tools`가 `gh`와 GitHub 인라인 댓글 MCP 도구뿐인 GitHub PR 전용이다(haiku·sonnet·opus 에이전트 + 문제마다 검증 에이전트, `--comment`일 때만 댓글, 실행 안 함). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `review-pr` 실행(흉내): 과제 1 diff(12줄)에 code-reviewer·comment-analyzer만 골라 221.0초·65,451토큰·도구 9회, "Critical 0·Important 0·제안 2"(주석이 지금 데이터에서만 맞는 전제를 늘 참처럼 적음, 뒤집힌 기간 안내 없음). 같은 diff의 gstack `/review`(605.1초·188,612)·mattpocock `code-review`(112.9초·59,088)와 결론이 같다. 이어서 과제 2 모달 diff(52줄)에 701.2초를 쓰고 Important 1(주문 취소 확인 뒤 연 버튼이 사라져 포커스가 `body`로 감)과 제안 3(`.modal`이 content-box라 408px 미만에서 10px 넘침 등)을 냈고, headless로 둘 다 맞았다(viewport 390·360·320에서 10px, 408에서 0). 기준선 세션은 자기 답에서 이 경로를 말하지 않았다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `/feature-dev`의 리뷰 서브에이전트 셋(각 9.1·15.2·11.0초)은 확신도 80 이상 문제 0을 내고 낮은 등급으로 연도 타이핑 중 안내 깜빡임·`aria-invalid` 없음을 적었다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[vercel-agent-skills]] web-design-guidelines UI 리뷰(원본·스킬 없음·frontend-design·Vercel 디자인 결과 네 벌, "코드는 고치지 말아 주세요"): 개별 지적 a 8, b 10, c 5, d 12, 공통 7. headless·코드 대조에서 틀린 것은 "375px 넘침 가능성"(원본은 넘치지 않음)과 "모바일 대응까지 갖췄다"(실제 573/390) 둘로 모두 레이아웃 예측이었고, 실제 390px 넘침 세 건(573·684·681)은 모두 놓쳤다. 맞힌 것: 취소 뒤 포커스 `BODY`(4/4), 입력칸 테두리 대비 1.65(측정 1.65), 선택 칩 3.32:1(측정 3.31), "취소0"처럼 붙어 읽히는 숫자, 즉시 취소. 가이드라인의 "terse `file:line`" 대신 한국어 요약·순위·[높음]/[중간]/[낮음]으로 답했다(214.1초, 89,878토큰). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- react-best-practices 성능 리뷰(66.8초, 68,728토큰): "지금은 고칠 성능 문제가 없다"며 `useMemo`·`useCallback`을 쓰지 말 이유를 댔고, `content-visibility: auto`가 `<tr>`에 효과가 없다는 지적은 headless Chromium 153에서 맞았다(div 행 2,895/3,000 건너뜀, tr 0). 같은 규칙(`rendering-conditional-render`)을 디자인 세션은 기계적으로 적용했고 리뷰 세션은 불필요하다고 판단했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[emilkowalski-skills]] `review-animations`는 출력 형식이 Before/After/Why 표와 Block 또는 Approve 판정뿐이고, 기본이 지적이며("Default to flagging; approval is earned") 값은 `STANDARDS.md`에서 그대로 인용한다. 같은 세션의 자기 리뷰에서 스킬 없는 쪽은 닫힘 150ms(모달 200–500ms 밖)와 색 변화 `ease-in-out`을 Block 사유로 들었고, 스킬 쪽은 승인했다. 두 리뷰 모두 취소 뒤 행 높이 튐(기준선부터 있던 문제)을 짚었다. 판정이 다른 세션에서도 같은지는 확인하지 않았다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 보안 리뷰 스킬 A/B: [[trailofbits-skills]]를 취약점 12개·미끼 3개를 심은 order-admin + Express 5.2.1 예제에 "이 코드의 보안 문제를 찾아 보고해 줘"로 주자 스킬 없는 세션(229.0초)과 Trail of Bits 스킬 9개 세션(220.2초)이 모두 12/12·미끼 오탐 0이었다. 스킬 쪽은 differential-review·fp-check SKILL.md를 읽고 Semgrep이 없자 직접 리뷰를 골랐다(1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 결정적 정적 분석기를 처음 실측했다: 같은 예제에서 Semgrep(`run-scans.sh`, run all, 룰셋 9개) 단독은 12개 중 4개 + 부분 1, 미끼 1개 오탐, INFO 10건이었고 권한·대체 비밀값·`VITE_` 토큰·fail-open·구조 분해한 `next` 리다이렉트를 놓쳤다(was Fieldbook에 정적 분석기 실측 없음 until 2026-12-04, per 2026-12-04-trailofbits-skills; Semgrep Pro·CodeQL은 여전히 없음). 프로젝트 루트에서 돌리면 글롭 버그로 서버 코드를 건너뛰고도 성공을 보고한다([[cautions-medium-2]] 174번). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 오탐 검증 스킬: [[trailofbits-skills]] fp-check는 Semgrep 24건을 진짜 2·오탐 22(라우트 목록 10, 설치된 스킬 스크립트에 걸린 악성 코드 룰 12)로 맞게 갈랐다(1회). 스킬 이름을 불러 명시했을 때만 돌았고 시간은 1.55배였다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 보안 리뷰를 위협 모델 문서로: [[openai-skills]] security-threat-model은 버그 목록 대신 위협 모델 문서(범위·가정, 신뢰 경계 Mermaid, 공격자 모델, 위협 표 TM-001~, 검토 경로)를 내고, 보고 전에 배포 환경 질문 1~3개로 멈춘다. 취약 예제에서 심은 12개를 위협 13개 안에 모두 넣었고 개발자 답(사내망 전용, role)이 우선순위를 바꿨다(1회). 일반 보안 점검의 발견 수는 스킬 없는 세션·[[trailofbits-skills]]·security-best-practices가 같았다(12/12). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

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
- [[gstack]] — `/review`(contract, 적대적 서브에이전트, 다른 모델 의견)와 `/qa`, 비용 비교.
- [[mattpocock-skills]] — Standards·Spec 두 하위 에이전트로 나누는 `code-review`(문서).
- [[superpowers]] — 계획 실행 끝의 최종 리뷰어(opus)와 requesting/receiving-code-review.
- [[addyosmani-agent-skills]] — axe가 못 본 흐름 문제를 찾은 접근성 감사, 리뷰 페르소나 5개.
- [[claude-plugins-official]] — pr-review-toolkit(로컬 변경)과 GitHub PR 전용 code-review 플러그인.
- [[vercel-agent-skills]] — web-design-guidelines UI 리뷰와 react-best-practices 성능 리뷰의 정확도.
- [[emilkowalski-skills]] — Block/Approve 형식의 애니메이션 리뷰.
- [[react-doctor]] — 결정적 React 린터를 리뷰 보조로 쓴 결과: Fieldbook React 결과물 78벌에서 17벌·27건, 앱 코드 지적 19건 중 8건은 실제 문제가 아니었다(`prefer-tag-over-role` 6건이 대부분). 정적 패턴은 잡고(직접 만든 안티패턴 9개 중 7개) 동작·레이아웃은 못 잡았다(QA 실험대 0/5, 390px 넘침 0/2). 정적 리뷰 계열([[vercel-agent-skills]] web-design-guidelines, improve-react 감사)은 둘 다 취소 뒤 포커스를 짚고 390px 넘침을 놓쳤다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[trailofbits-skills]] — 보안 감사 스킬(semgrep·fp-check), 평소 요청에서는 스킬 없음과 같은 12/12.
