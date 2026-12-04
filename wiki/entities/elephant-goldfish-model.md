---
name: elephant-goldfish-model
description: Elephant-Goldfish Model(EGM). 맥락을 가진 에이전트(Elephant)가 설계 명세를 쓰고, 이전 대화 없이 새로 띄운 서브에이전트(Goldfish)가 문서와 참조 자료만 읽고 리뷰하게 하는 Google 레포의 마크다운 전용 에이전트 플러그인(스킬 8, 리뷰어 페르소나 10, 문서 기준 5). 구현 전 명세 리뷰, Goldfish 리뷰 루프(egm-review-loop)와 지적 정리 규칙(egm-resolve), 리뷰어 격리 수준, 한 번 돌리는 품을 알고 싶을 때 읽는다.
aliases: ["Elephant-Goldfish Model", "EGM", "egm", "google/elephant-goldfish-model", "egm@egm", "egm.dev", "엘리펀트 골드피시", "코끼리 금붕어", "Goldfish review", "Goldfish 리뷰", "Elephant", "Goldfish", "/egm:egm-review", "/egm-review", "egm-review-loop", "egm-resolve", "egm-brainstorm", "egm-draft", "egm-drift-report", "egm-bootstrap", "egm-lite", "설계 리뷰", "design review"]
metadata:
  type: agent-skill
  repo: google/elephant-goldfish-model
  homepage: https://egm.dev
  license: Apache-2.0
  tags: [AI, 플랜 리뷰, 서브에이전트, 레거시 현대화, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-elephant-goldfish-model, 2026-12-01-thinkrail]
  goals: [dev-workflow, code-review, legacy-modernization]
  use_when: "구현 전 기능 명세를 맥락 없는 리뷰어에게 as-is 코드와 맞대 보게 하고 싶을 때(레거시 JSP → React 명세에서 심은 빈틈 3개를 1라운드에 모두 찾고, 2라운드가 1라운드 수정의 틀린 근거를 잡음). 지적을 근거 있는 반박·사람 결정·수정으로 나누는 정리 규칙이 필요할 때."
  avoid_when: "작은 명세를 빨리 넘기거나 지적을 고를 사람이 없을 때(40행에 두 라운드 35건, 11분 19초·리뷰어 243,768토큰, 명세가 40 → 91행). 플러그인 없이 일반 서브에이전트로 흉내 낼 때(프로젝트 지침 파일이 리뷰어에게 들어가고 쓰기 도구가 열림)."
  install_risk: low
  cost: "review-loop 2라운드 11분 19초·리뷰어 토큰 243,768(Elephant 미측정), 40행 명세에 지적 35건, 클론 5.9MB(1회, 플러그인 설치 안 함)"
  evidence: one-run
---

## Current picture

- 코딩 에이전트용 플러그인이다. 런타임은 마크다운뿐이다: `skills/` 8개, `agents/` 리뷰어 페르소나 10개, `resources/document_standards/` 기준 5개. 설치 스크립트, 훅, MCP 서버 선언이 없고, 문서에 따르면 텔레메트리도 없다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 역할: Elephant(맥락을 가진 에이전트)가 명세를 쓰고 지적을 정리·반영, Goldfish(대화 없는 새 서브에이전트)가 문서와 참조 자료만 읽고 빈틈을 찾고, 사람이 트레이드오프를 정하고 승인한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 직접 해 본 것(부분 실행): 플러그인은 설치하지 않고, 분석 에이전트가 Elephant로서 클론의 `egm-review-loop`·`egm-resolve` 지침을 따라 Goldfish 2명(`design_critic`, `structural`, 기준 `feature-spec-standard`) × 2라운드를 돌렸다. 대상은 합성 레거시 주문 조회 JSP(54행)를 React로 옮기는 명세 40행. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 결과: 1라운드 17건(Blocker 5, Major 7, Nit 5)에서 일부러 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 모두 짚었다. 2라운드 18건(Major 11, Nit 7)은 Elephant가 1라운드 수정 때 넣은 틀린 근거와 재조회 버그를 찾았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 종료 조건(깨끗한 라운드 두 번 연속)에는 닿지 않았고, 정한 상한인 2라운드에서 멈췄다. 명세는 40행 → 70행 → 91행, H2 6 → 9 → 11. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 품: 두 라운드 11분 19초, 리뷰어 토큰 243,768. Elephant 토큰은 재지 않았고 사람 결정은 분석 에이전트가 대신했다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 가장 중요한 주의점: Goldfish 격리는 대화·도구 격리이지 파일시스템 격리가 아니다. 플러그인 없이 일반 서브에이전트로 돌리자 리뷰어 4명 모두 부모 대화 표지는 `UNKNOWN`이었지만 프로젝트 지침 파일(CLAUDE.md→AGENTS.md)은 컨텍스트에 있었다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 핵심 수치: GitHub 스타 24,316, 포크 1,799, 플러그인 0.1.1, 커밋 `d306fb1`, 얕은 클론 5.9MB(0.9초). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 비교 대상: [[thinkrail]] 계획 단계 리뷰어는 분리된 서브에이전트지만 일부러 레포 지침(`contextFiles: true`)과 spec 도구를 받는다(Goldfish의 `omitClaudeMd: true`와 반대, 문서). 게이트 위치 비교는 [[spec-driven-development]]. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Review loop rules, Observed results, Isolation, Effort, Full review (docs), Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 화면 이전 명세의 빈틈 찾기에 맞다: as-is JSP를 `GoldfishContext`로 주자 Goldfish 2명이 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 1라운드에 모두 짚었고, 심지 않은 상세 화면 404 가능성도 냈다(1회). [[legacy-modernization]]에서 'as-is와 같게'에 묻힌 동작을 드러내는 데 쓴다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (판정) 라운드를 거듭할 값이 있었다: 2라운드 새 리뷰어가 Elephant가 1라운드 수정 때 넣은 틀린 근거(sessionStorage)와 재조회 버그를 찾았다. 다만 종료 조건(깨끗한 라운드 두 번 연속)에는 닿지 않았고, 마지막 라운드의 수정은 리뷰받지 않은 채 남는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (판정) 양이 많아 고르는 사람이 필요하다: 두 라운드 11분 19초·리뷰어 토큰 243,768에 40행 명세 35건이었고, 사람 결정은 대리 응답이라 실제 부담은 재지 못했다. 구현 전 확인 자리에서 [[mattpocock-skills]] `/grill-me`(질문 24개)와 [[superpowers]] brainstorming은 사람에게 묻는 쪽이고, 이쪽은 맥락 없는 리뷰어가 문서만 읽고 빈틈을 찾는 쪽이다. 같은 실험대가 아니라 수치로 견주지는 않는다(1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) 격리는 대화·도구 격리일 뿐이다: 플러그인 없이 일반 서브에이전트로 흉내 내자 리뷰어 4명 모두 부모 대화는 몰랐지만 프로젝트 지침 파일이 컨텍스트에 있었고 쓰기 도구도 열려 있었다([[cautions-medium]] 63번). 문서상 어댑터(`omitClaudeMd: true`, `tools: [Read, Grep, Glob]`)가 막지만 설치해 확인하지는 않았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (판정) install_risk low: 런타임이 마크다운뿐이고 설치 스크립트·훅·MCP 선언이 없다(직접 확인, 텔레메트리 없음은 문서 기준). 63번은 같은 호스트 안에서 리뷰어 컨텍스트에 무엇이 들어가느냐의 문제이고, headless에서 `--add-dir` 대신 읽기 규칙만 주라는 [[cautions-low]] 277번은 문서로만 봤다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## What it is

- 2026-09-13에 만들어진 google 조직의 레포다. README에 "This is not an officially supported Google product"라고 적혀 있다. 라이선스 Apache-2.0. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 이름은 Dave Rensin의 글 "Elephants, Goldfish, and the New Golden Age of Software Engineering"에서 왔다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 스킬 8개: `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-resolve`, `egm-review-loop`, `egm-lite`, `egm-bootstrap`, `egm-drift-report`. 모두 `disable-model-invocation: true`라 사람이 불러야 한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰어 페르소나 10개: `zoom_out`, `inventive_catalyst`(TRIZ), `comprehension`, `design_critic`, `structural`, `style`, `implementation_readiness`, `codebase_details`, `synthesizer`(리뷰어를 띄우고 결과를 모으는 중간 에이전트), `bootstrap_orchestrator`. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서 기준 5개: `feature-spec-standard`, `implementation-readiness-standard`, `zoom-out-standard`, `heilmeier-standard`, `re-implementation-standard`. `feature-spec-standard`는 대안 평가가 없으면 불합격(The Alternatives Rule), 위험과 완화를 명시하라고 요구한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- Claude Code 어댑터(`.claude-plugin/agents/`)는 페르소나 파일을 읽게 하고 `tools: [Read, Grep, Glob]`, `model: inherit`, `omitClaudeMd: true`를 건다. synthesizer는 `[Agent, Read, Grep, Glob, Write]`. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 다른 에이전트(Codex, Antigravity, Cursor, Copilot, Windsurf 등)용 매니페스트와 어댑터가 함께 있고 스킬 본문은 하나를 같이 쓴다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 한 번의 review-loop에 Elephant가 읽는 파일은 701행·37KB(`egm-review-loop` 199, `egm-resolve` 187, `execution_instructions.md` 128, `docs/claude.md` 187). Goldfish 한 명은 페르소나(63~65행)와 기준(39행)에 대상 문서와 참조 자료를 읽는다. 전체 `/egm-review`는 712행이 더해진다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## How to run

- 설치(문서 기준, 실행하지 않음): Claude Code `claude plugin marketplace add google/elephant-goldfish-model` 후 `claude plugin install egm@egm`, Codex `codex plugin marketplace add google/elephant-goldfish-model` 후 `codex plugin add egm@egm`, Antigravity `agy plugin install https://github.com/google/elephant-goldfish-model`. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서에 따르면 스킬만 복사하는 설치는 안 된다. 스킬이 실행 중에 `agents/`와 `resources/document_standards/`를 읽는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 호출: Claude Code와 Antigravity는 `/egm:egm-review <문서>`처럼 접두사를 붙이고, Codex는 스킬 선택기에서 고른다. 문서에 따르면 Claude Code의 Skill 도구는 EGM 스킬을 거부하므로 하위 스킬(`egm-review-loop`, `egm-resolve`)은 SKILL.md를 읽고 같은 대화에서 따른다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 이번 실행 방식: 레포 클론(`git clone --depth 1`), 설치 없음. 분석 에이전트(Orca 안의 Claude Code 에이전트, Opus 5.5)가 Elephant, `Agent`(general-purpose) 서브에이전트가 Goldfish. 두 리뷰어를 한 메시지에서 직접 띄움(direct dispatch, synthesizer 없음). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰어 프롬프트: `Mode: REVIEW`, 페르소나 파일 경로를 먼저 읽게 하고, `TargetFile`, `SemanticTarget: full file (lines 1-40)`, `GoldfishContext`(as-is JSP), 네 파일만 읽기·쓰기 금지·한국어로 쓰기, 끝에 `ISOLATION: marker=…; instruction_files=…` 한 줄. 한국어 줄과 격리 확인 줄은 분석 에이전트가 덧붙였다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 산출물: `review/round<N>/raw-egm-*.md`(리뷰어 출력), `review/round<N>/goldfish_review_report.md`(egm-resolve 형식), `review/versions/spec-v1..v3.md`. 보고서 위치는 `EGM artifact directory: <path>` 줄로 바꿀 수 있다(문서). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Review loop rules

- `egm-review-loop` 입력: `TargetFile`, `SemanticTarget`, `Reviewers`, `Standards`, `GoldfishContext`. 기능 명세에는 `design_critic`·`structural` + `feature-spec-standard`, 구현 계획에는 `implementation_readiness`·`codebase_details`를 권한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 기준 이름에 `/`가 있으면 그 경로의 파일을 직접 읽는다(커스텀 기준). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 라운드마다 대상 줄 범위를 다시 읽고 새 Goldfish를 띄운다. 지적 id는 `<reviewer>-<round>-<n>`. 실패한 리뷰어는 한 번 재시도하고 그래도 안 되면 `not run`으로 기록하며 지적 0건으로 세지 않는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 정리된(settled) 지적은 CONTEST 또는 수정 없이 기록한 것. 새 리뷰어가 같은 범위·같은 문제를 다시 꺼내도 다시 열지 않는다. 고친 지적이 같은 범위에서 다시 나오면 수정 실패로 다시 연다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 깨끗한 라운드: 정리되지 않은 Blocker·Major가 없는 라운드. 종료(converged): 깨끗한 라운드 두 번 연속. 상한 5라운드. churn: 새 지적이 적용한 수정 범위에 있고 그 수정을 되돌리면 풀리는 경우. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `egm-resolve` 분류: CONTEST(리뷰어가 틀렸고 리뷰어가 읽을 수 있는 근거가 있음), ESCALATE(틀렸지만 근거가 문서 밖), PROPOSE FIX, DECLINE(Nit 기록만). "의도했다"는 근거가 아니고, 맥락 없는 리뷰어만 필요한 내용은 넣지 말고, 이해 못 한 지적은 반박하지 말고, 심각도를 바꾸지 말 것. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `egm-resolve`는 `goldfish_review_report.md`를 쓰고 사람에게 auto accept / continue / interactive breakdown 등의 선택지를 보여 준 뒤 도구 호출 없이 멈춘다. 이번에는 사람 대신 분석 에이전트가 `auto accept`로 답했다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Observed results

- 1라운드 `design_critic`: Blocker 3, Major 5, Nit 3. `structural`: Blocker 2, Major 2, Nit 2. 각 67초·90초, 토큰 54,991·57,845, 도구 호출 각 4번. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 심은 빈틈: P1 엑셀 버튼 "모든 사용자" ↔ JSP `loginUser.role == 'MANAGER'`(design Blocker, structural Major, 둘 다 JSP 22~24행 인용). P2 기간 제한을 date picker에만(design Blocker, JSP 주석 근거). P3 `useState`만 써 상세에서 돌아오면 조건 초기화(design Major, structural은 대안 없음 Blocker 안에서). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 심지 않은 지적도 나왔다: 목표는 `/orders/:orderNo` 상세 이동인데 비목표에서 상세 현대화를 빼 출시 시 404 가능. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `structural`은 구조 맵과 표준 섹션 대응표를 먼저 그리고, 내용 검토가 범위 밖이라면서도 엑셀 충돌을 기록했다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 1라운드 정리: PROPOSE FIX 15, CONTEST 0, ESCALATE 0, DECLINE 2. DECLINE 하나는 `## Implementation Plan` 영어 제목(`/egm-review`가 이 제목으로 범위를 나누므로 유지). v2 70행(+46 −16). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 2라운드(새 인스턴스) `design_critic`: Major 8, Nit 3. `structural`: Major 3, Nit 4. 각 200초·90초, 토큰 71,350·59,582. 고친 지적의 재발은 없었다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 2라운드가 찾은 것: v2 대안표의 "sessionStorage는 새로고침이 안 된다"는 틀린 근거(Elephant가 1라운드 수정 때 씀), "URL이 바뀌면 API를 부른다" 규칙 때문에 같은 조건 재조회가 안 되는 버그, as-is 식 `(t - f) / 86400000 > 92`와 문서의 92/93일 경계가 하루 어긋날 수 있음, 클라이언트 `size` 파라미터로 엑셀 권한 우회(`size=100000`), 메뉴 재진입 복원 차이. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `structural`이 1라운드 settled 항목(영어 제목 Nit)을 다시 꺼냈고 규칙대로 다시 열지 않았다. 2라운드 정리: PROPOSE FIX 14, DECLINE 4. v3 91행(v2 → v3 +51 −30), 리뷰받지 않음. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 두 라운드 모두 CONTEST·ESCALATE 0건이었다. 급히 쓴 초안이라 반박할 지적이 없었다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Isolation

- 부모 대화에만 적은 표지 단어를 네 리뷰어 모두 `UNKNOWN`이라고 답했다(부모 대화 미전달). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 네 리뷰어 모두 `instruction_files=yes "# OSS Finder"`라고 답했다. 일반(general-purpose) 서브에이전트는 프로젝트 지침 파일을 받는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서에 따르면 Claude Code 어댑터는 `omitClaudeMd: true`로 지침 파일을 빼고 Claude Code 2.1.271 이상이 필요하다. 플러그인을 설치해 확인하지는 않았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서(`docs/harnesses.md`)는 Codex CLI 0.166.0과 Antigravity CLI에서 AGENTS.md 등이 리뷰어에게 들어간다는 이슈 #237을 적어 두었다. [[codex]] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `docs/claude.md`: 컨텍스트·도구 격리이지 파일시스템 격리가 아니다. 리뷰어는 접근할 수 있는 파일을 읽을 수 있다. 이번 실행에서 읽기 전용은 지시로만 지켜졌다(일반 서브에이전트에는 쓰기 도구가 있음). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 서브에이전트 도구가 없으면 review·brainstorm·review-loop는 멈추고 "같은 컨텍스트에서 한 리뷰는 Goldfish 리뷰가 아니다"라고 알린다(문서). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Effort

- 1라운드 리뷰어 2분 11초(병렬), 정리·수정 2분 27초. 2라운드 리뷰어 4분 15초, 정리·수정 2분 26초. 합계 11분 19초. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰어 토큰 합계 243,768(라운드당 약 11~13만). Elephant 토큰은 재지 않았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (추정) 사람이 보고서를 읽고 항목마다 판단하면 정리 단계는 측정값보다 길어진다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Full review (docs)

- 문서에 따르면 `/egm-review`는 단계 5~9를 순서대로 돌린다: 5 첫 Zoom Out(`zoom_out`, `inventive_catalyst`), 6 이해도 시험(`comprehension`, 참조 자료 없이 문서만), 7 비평(`design_critic`, `structural`, `style`), 8 중간 Zoom Out, 9 구현 준비도(`implementation_readiness`, `codebase_details`, `style`). 실행하지 않았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 기능 범위와 구현 범위는 `## Implementation Plan`(또는 `## Detailed Implementation Plan`, `## Work Breakdown`, `## Implementation Steps`) 제목으로 나눈다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 모드 4개: interactive(단계마다 확인), consolidated(`consolidated_review_report.md`), feature spec only(5~8), implementation plan only(9). 단계별 재검토는 최대 1번. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 앞뒤 스킬(문서 기준): brainstorm은 여러 렌즈의 Goldfish로 `concepts_brief.md`, draft는 섹션마다 사람 확인을 받으며 `design_draft.md`, drift-report는 `docs/designs/`와 코드 차이를 보고(주 1회 권장), bootstrap은 아래에서 위로 README 생성, lite는 작은 수정용 5단계. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- `TESTING.md` 기록: Claude Code 2.1.308, Codex 0.163.0, Antigravity CLI 1.4.5에서 brainstorm·draft·review가 테스트 시나리오로 통과(Claude Code review는 수정 후 통과). Claude Cowork와 ChatGPT Work는 클라우드 검증이 남아 있다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Limits and gotchas

- 지적이 많다. 40행 명세에 두 라운드 35건, 명세가 91행으로 늘었다. 고르는 사람이 필요하다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 종료 조건까지 멀다. 두 라운드 모두 정리되지 않은 Major가 남았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 사람 확인 단계가 많다(review-loop 구성 확인, resolve 결정 창, 전체 리뷰는 단계마다). 이번에는 대리 응답이라 실제 부담을 재지 못했다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰 품질이 `GoldfishContext`에 달려 있다. JSP만 주자 "서버 쪽 동작은 JSP 주석으로만 짐작할 수 있다"는 지적(design-2-11)이 나왔다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 리뷰어 수정에 대한 Elephant의 수정도 새 오류를 만들 수 있다(sessionStorage 근거). 다음 라운드가 잡았지만, 마지막 라운드의 수정은 아무도 리뷰하지 않은 채 남는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Security and privacy

- 주의(개인정보·격리, medium): Goldfish는 대화만 받지 않을 뿐 접근 가능한 파일은 읽을 수 있다. 플러그인 없이 일반 서브에이전트로 흉내 내면 프로젝트 CLAUDE.md·AGENTS.md가 리뷰어 컨텍스트에 들어가고 쓰기 도구도 막히지 않는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서 권고: `GoldfishContext`에 필요한 파일만 넣는다. headless에서는 설치된 플러그인의 `agents/`, `docs/`, `resources/`, `skills/`에만 `Read(...)` 규칙을 주고 `--add-dir`는 쓰기까지 열어 대신 쓰지 않는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서에 따르면 플러그인은 호스팅 서비스·DB·분석·텔레메트리가 없고 계정이 필요 없다. 모델 호출과 기록 보관은 호스트 에이전트의 정책을 따른다. 런타임 폴더에 스크립트·훅·MCP 선언이 없는 것은 직접 확인했다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Use cases

- 화면 이전 명세를 as-is 코드와 맞대 보기(해 봤다): as-is JSP를 `GoldfishContext`로 주자 권한 조건, 서버 검증, 상태 복원 같은 "as-is와 같게"에 묻힌 동작이 드러났다. Action·SQL까지 넣는 편이 좋아 보인다. [[legacy-modernization]] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) 팀 현대화 체크리스트(권한, 출력 이스케이프, 기간 검증 경계, 목록 상태 복원, 레거시 URL)를 커스텀 기준 파일로 써서 review-loop에 넘긴다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) Goldfish 리뷰로 명세 빈틈을 먼저 줄이고, 사람은 [[plannotator]]로 남은 결정에 집중한다. 문서도 Goldfish 리뷰가 사람 리뷰를 대신하지 않는다며 설계 PR을 권한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) 승인한 명세를 `docs/designs/`에 두고 `/egm-drift-report docs/designs/`로 코드와 벌어진 곳을 주기적으로 본다. 해 보지 않았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Related

- [[plannotator]] — 사람이 계획·diff에 줄 주석을 달아 에이전트에게 돌려주는 도구. EGM은 구현 전 명세를 맥락 없는 서브에이전트가 리뷰한다. 리뷰를 "검증되지 않은 입력"으로 다루게 하는 장치(Plannotator의 Confirmed/Partly/Not a bug/Intended 판정 지시, EGM의 CONTEST 근거 규칙)가 닮았다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[impeccable]] — critique도 리뷰어를 격리된 서브에이전트로 돌린다. 서브에이전트가 없을 때 Impeccable은 `DEGRADED`를 표시하고 진행하고, EGM은 멈춘다. 대상은 화면 대 명세. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[claude-code]] — 플러그인 호스트. 어댑터의 `omitClaudeMd`, Skill 도구 거부, 서브에이전트(`Agent`) 위임, headless 읽기 규칙. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[codex]] — 이름 붙은 페르소나를 싣지 않고 general-purpose 서브에이전트가 페르소나를 읽는다(문서). 이슈 #237의 AGENTS.md 유입. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[agent-skills]] — 스킬·서브에이전트 페르소나·문서 기준을 한 플러그인으로 묶은 예. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[code-review]] — 구현 전 단계의 리뷰(명세 리뷰). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[legacy-modernization]] — as-is 동작을 명세에 옮길 때 빠지는 것(권한, 서버 검증, 상태 복원). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[agents-md]] — 일반 서브에이전트 리뷰어에게도 프로젝트 지침 파일이 들어갔다(4/4). 어댑터의 `omitClaudeMd: true`가 막는 자리. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[plugin-format]] — 스크립트·훅·MCP 없이 마크다운만 든 플러그인, Claude Code·Codex·Antigravity 매니페스트.
- [[cowork]] — `TESTING.md`에 클라우드 쪽 검증이 남았다고 적힌 호스트.
- [[cautions-medium]] 63번(리뷰어 격리는 파일시스템 격리가 아님), [[cautions-low]] 277번(headless 읽기 규칙, `--add-dir`).
- [[2026-12-01-elephant-goldfish-model]] — 원문 글.
- [[thinkrail]] — ThinkRail 계획 단계 리뷰어(`agentReviewEnabled`, 기본 false)는 분리된 서브에이전트지만 일부러 `contextFiles: true`와 spec 도구를 받아 레포 지침을 본다(Goldfish의 `omitClaudeMd: true`와 반대). ThinkRail 일반 서브에이전트는 부모 대화를 받지 않고 `AGENTS.md`는 정의에서 켤 때만 받는다. EGM `egm-draft`의 섹션별 확인과 달리 ThinkRail은 설계를 한꺼번에 승인한다(알려진 한계). (아이디어) task-spec을 Goldfish에게 보이는 조합. 문서로만. [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
