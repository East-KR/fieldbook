---
name: thinkrail
description: ThinkRail(JetBrains/thinkrail). pi 코딩 에이전트를 프로세스 안에서 돌리는 JetBrains 인큐베이터의 에이전트 IDE(데스크톱 앱 또는 브라우저). 코드 옆 SPEC.md 스펙 그래프와 `spec_*` 도구, brainstorming 워크플로 스킬(task-spec → 구현 → 스펙 고치기), git worktree 워크스페이스, pi 패키지·ThinkRail 확장(API 1.0), "gets better every time" 주장의 실체, 기본 PostHog 이벤트와 로컬 저장 위치를 알고 싶을 때 읽는다. 실행하지 않고 문서·코드로만 본 노드다.
aliases: ["ThinkRail", "thinkrail", "JetBrains/thinkrail", "씽크레일", "thinkrail.ai", "pi-spec-graph", "spec graph", "스펙 그래프", "SPEC.md", "spec_search", "spec_create", "spec_update", "spec_validate", "task-spec", "pi-thinkrail-workflow", "brainstorming", "amending-specs", "choosing-a-workflow", "importing-a-codebase", "reviewing-a-pr", "making-thinkrail-extensions", "@thinkrail/extension-sdk", "thinkrail-extension", "~/.thinkrail", "THINKRAIL_DATA_DIR", ".thinkrail/context", "agentic IDE", "에이전트 IDE"]
metadata:
  type: tool
  repo: JetBrains/thinkrail
  homepage: https://thinkrail.ai/
  license: Apache-2.0
  tags: [AI, 에이전트, 에이전트 스킬, 플랜 리뷰, 에이전트 메모리, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-thinkrail]
  goals: [dev-workflow, code-understanding]
  use_when: "(문서 기준) pi를 쓰거나 에이전트 여러 개를 git worktree로 나눠 돌리면서 설계 결정을 코드 옆 SPEC.md 스펙 그래프로 세션 너머에 남기고 싶을 때. Claude Code가 주 도구라면 앱보다 스펙 규칙과 brainstorming 흐름만 `AGENTS.md`로 빌려 오는 편이 가볍다."
  avoid_when: "(문서 기준) 설계 승인을 실제로 막는 장치가 필요할 때(훅 없이 스킬 문장뿐, plannotator 쪽)나 끌 수 없는 사용 이벤트 전송과 리뷰 없는 확장 실행이 문제 되는 회사 PC. 한국어 스펙 검색에 기대는 팀(비ASCII 어간 처리 없음)."
  install_risk: high
  cost: "미측정(실행 안 함). 배포 크기는 CLI 바이너리 darwin-arm64 235,276,352바이트, DMG arm64 66,522,309바이트, 얕은 클론 74MB."
  evidence: docs-only
---

## Current picture

- JetBrains GitHub 조직의 인큐베이터 에이전트 IDE다. 엔진은 [[pi-coding-agent]](`@earendil-works/pi-coding-agent` 1.6.1)이고 채팅마다 pi 세션 하나를 호스트 프로세스 안에서 띄운다. 호스트(`packages/server`, `Bun.serve` HTTP+WS)와 GUI(`apps/web`, React 19)가 `packages/contracts` 프로토콜로만 이어진다. 데스크톱(Electrobun) 또는 `thinkrail` CLI(브라우저, 기본 포트 24242, `localhost`). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 직접 해 본 것: 없음(reference-only). 얕은 클론을 읽고 파일을 셌으며 GitHub API로 메타데이터만 봤다. 이유: GUI 창을 여는 데스크톱 IDE이고 에이전트 세션에 모델 키나 JetBrains AI 로그인이 필요하다. 설치 스크립트가 셸 rc 파일을 고치고 배포판은 첫 실행부터 사용 이벤트를 보낸다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스펙 그래프: frontmatter에 `id`와 `type`이 있는 마크다운이 스펙이다. `parent`가 코드 폴더를 따르는 트리, `depends-on`/`references`/`implements`가 가로 링크다. 도구 8개(`spec_search`, `spec_grep`, `spec_get`, `spec_graph`, `spec_create`, `spec_update`, `spec_delete`, `spec_validate`)는 본문을 고치지 않는다. 매 턴 `<pi-spec-graph>` 규칙 "Specs are this project's ground truth."가 시스템 프롬프트에 붙는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스펙·작업·코드 연결: `brainstorming` 스킬이 스펙 찾기 → `.thinkrail/context/TASK-<slug>.md` task-spec(`parent`: 가장 가까운 모듈) → 제품·기술 인터뷰 → 설계 승인 → 구현 → `amending-specs.md`(목표 → 아키텍처 → 모듈 순, `spec_validate`) → task-spec `status: done`. 문서에 따르면 "No runtime machinery — the system is skills-only"라 승인 게이트는 스킬 문장이고 막는 훅은 문서에 없다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 워크스페이스: ThinkRail이 만드는 것은 `~/.thinkrail/worktrees/<project-slug>/<branch>`의 git worktree(`--no-track`)이고, 안에 `*` `.gitignore`가 든 `.thinkrail/context/`를 둔다. Default(프로젝트 폴더 자체), external(기존 worktree 등록), chat(`~/.thinkrail/chats/…`, git 없음)이 더 있다. 격리 단위는 폴더·브랜치다. (추정) OS 샌드박스는 문서·코드에서 찾지 못했다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 확장: pi 패키지(`~/.pi/agent`), 번들 확장(늘 들어가는 `pi-spec-graph`·`pi-thinkrail-workflow`·`pi-todos`, 끌 수 있는 레지스트리 7개), 0.5.0부터 설치형 ThinkRail 확장(npm 패키지의 `thinkrail` 매니페스트, API 1.0, server·web 절반). 문서의 결정은 "Installing is the consent"(확인 창·격리 없음)이고 에이전트가 만든 확장은 확인 클릭 없이 설치된다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- "gets better every time you use it"은 웹사이트 스펙에 따르면 `/agentic-ide/` 페이지의 positioning test 문구이고, 근거는 living specs, reusable skills, upcoming extensions다. 모델 학습이나 숨은 기억 저장소는 없고 레포·설정의 파일(스펙, 스킬, 확장)과 로컬 Insights가 전부다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 가장 중요한 주의점: 배포판은 기본 이벤트(`app_started`, `chat_started`, `message_sent` 등)와 오류 보고를 PostHog EU(`eu.i.posthog.com`)로 늘 보내고 끄는 설정이 없다. `--no-analytics`·`THINKRAIL_NO_ANALYTICS`는 추가 데이터만 끄며, 스펙에 따르면 추가 데이터는 첫 실행 창에서 Done 전에 켜진 상태로 저장된다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 핵심 수치: 스타 8,516, 포크 545, 안정판 v0.5.0(2026-11-27), 클론 9970369(74MB, depth 1, 3.68초). 레포의 `SPEC.md` 129개(module-design 39, submodule-design 90) + 루트 스펙 5개, 합계 3,435,633바이트, 중앙값 13,607바이트, 최대 328,274바이트. CLI 바이너리 darwin-arm64 235,276,352바이트, DMG arm64 66,522,309바이트. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 엔진과 개념은 노드로 나눴다: [[pi-coding-agent]](pi 설정·패키지), [[spec-driven-development]](Plannotator·EGM과 게이트 위치 비교). 주의점은 [[cautions-medium]] 58·100번, [[cautions-low]] 270번(문서·코드로만). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Spec graph, Spec task code workflow, Workspaces and isolation, Extensions and skills, Gets better claim, Local data and egress, Comparison, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) (문서 기준) 스펙 주도 개발을 IDE 하나로 묶은 도구다: 매 턴 `<pi-spec-graph>` 규칙, `spec_*` 도구 8개, brainstorming(task-spec → 인터뷰 → 설계 승인 → 구현 → 스펙 고치기), 작업마다 git worktree가 한 흐름이다. 실행하지 않았고, 문서 스스로 두 단계 인터뷰와 스펙 자동 고치기를 "unverified by use"라 적는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (판정) (문서 기준) 게이트가 약하다: "skills-only"라 설계 승인은 스킬 문장이고 막는 훅이 없다. 같은 자리에서 [[plannotator]]는 훅 결정 JSON으로 실제로 막았고(1회), 스킬 문장 게이트인 [[superpowers]]·[[addyosmani-agent-skills]]는 하위 세션 흉내에서 지켜졌지만 시간이 들었다(673.7초, 380.9초). ThinkRail 게이트가 지켜지는지는 재지 않았다([[spec-driven-development]]). [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) (문서 기준) 코드베이스 이해 쪽으로는 `importing-a-codebase`가 `AGENTS.md`·README·매니페스트·코드 순으로 첫 스펙 그래프를 만든다. 다만 레포 자신의 SPEC.md 중앙값이 13,607바이트(최대 328,274바이트)라 "Keep specs lean"과 달리 맥락이 크게 들 수 있고(추정), `spec_search`는 비ASCII 낱말을 어간 처리하지 않는다([[korean-search]]). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (판정) install_risk high: 설치 스크립트가 `~/.zshrc` 등에 PATH 블록을 쓰는 것이 기본이다(`--no-modify-path`로 끔, [[cautions-low]] 270번). 같은 항목에 첫 실행 때 Claude Code·Codex 인증 파일을 읽는 것(문서: "suggests, never borrows")과 개수 제한·확인 없는 `start_workspace`가 있다. 배포판은 기본 이벤트와 오류 보고를 PostHog EU로 끌 수 없게 보내고([[cautions-medium]] 100번, 내용 없는 사용 이벤트라 이것만이면 medium), 설치형 확장은 확인·격리 없이 호스트 프로세스에서 돈다(58번). 낮추는 법: DMG를 쓰거나 스크립트를 받아 읽고 `--no-modify-path`, 분석은 소스 빌드(`posthogProjectKey = ""`)나 네트워크 차단, 확장은 코드를 읽고 설치한다. 모두 문서·코드로만 확인했다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다. 배포 크기만 CLI 바이너리 약 235MB, DMG 약 67MB이고, 세션을 돌리려면 모델 키나 JetBrains AI 로그인이 있어야 한다(문서 기준). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## What it is

- 2026-07-08에 만들어진 JetBrains 인큐베이터 레포, 라이선스 Apache-2.0, 2026-12-01 기준 스타 8,516, 포크 545. 안정판 v0.5.0(2026-11-27), 그 뒤 v0.6.0-nightly.1~3. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 제품 스펙 원칙: "pi is the only engine"(두 번째 런타임과 `claude-agent-sdk`를 쓰지 않음), "Influence by feeding, never by assembling"(프롬프트 맥락, 파일, 스킬, 확장으로만 영향). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 제품 스펙의 문제 정의 셋: 병렬 에이전트가 한 작업 트리에서 충돌, CLI에서 에이전트 변경 리뷰가 어려움, "Intent evaporates"(결정이 세션과 함께 사라짐). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 공식 블로그에 따르면 pi 설정 폴더를 pi CLI와 같이 써서 터미널 세션과 ThinkRail 세션을 오갈 수 있다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 설치(문서, 실행 안 함): 데스크톱 DMG(macOS 14+) 또는 `curl -fsSL https://raw.githubusercontent.com/JetBrains/thinkrail/main/install.sh | bash`. 스크립트는 `~/.local/bin/thinkrail`, `~/.config/thinkrail/install.json`을 두고 `~/.zshrc` 등에 PATH 블록을 쓴다(`--no-modify-path`로 막음). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Spec graph

- 담당 패키지는 `packages/spec-graph`(`pi-spec-graph`)이고 ThinkRail에 의존하지 않아 일반 pi에서도 돈다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 필수 필드 `id`, `type`, `title`. 선택 `status`, `parent`, `depends-on`, `references`, `implements`, `covers`, `tags`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 타입 다섯: `goal-and-requirements`, `architecture-design`, `module-design`, `submodule-design`, `task-spec`. 상태: `draft` → `active` → `stale`/`done`/`deprecated`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 예: `packages/server/src/workspaces/SPEC.md`는 `id: submodule-server-workspaces`, `type: submodule-design`, `parent: module-server`, `depends-on: [module-contracts]`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `spec_update`는 frontmatter만, 본문은 pi의 `read`/`write`/`edit`로 쓴다. `spec_validate`는 끊긴 링크, 중복 id, parent 순환을 본다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 색인은 저장하지 않고 읽을 때마다 파일시스템에서 맞추며 `.claude`, `.superpowers`, `.gsd` 등 다른 도구 폴더를 건너뛴다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `spec_search`는 임베딩 없는 BM25F(제목·id ×3, 제목 경로 ×2, 본문 ×1)다. 영어 어형은 맞추고 비ASCII 단어는 어간 처리하지 않는다. 바꿔 말하기·다른 언어는 에이전트가 표현을 바꿔 다시 찾을 일이라고 문서가 적는다. 앱 팔레트 `#` 검색도 같은 엔진. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (추정) 한국어 스펙은 조사가 붙은 어절 그대로 색인되어 검색 품질이 영어보다 낮을 것이다. 확인 안 함. [[korean-search]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- spec-graph 스킬은 "Keep specs lean"이라 하지만 ThinkRail 레포의 SPEC.md 중앙값은 13,607바이트, 최대 `apps/web/src/panels/SPEC.md` 328,274바이트다. (추정) 가장 가까운 SPEC.md를 통째로 읽으면 맥락이 크게 든다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Spec task code workflow

- `pi-thinkrail-workflow`가 매 턴 규칙으로 기능·동작 변경·버그 수정을 라우터 `choosing-a-workflow`로 보낸다. 첫 설정은 `setting-up-a-project`(`starting-a-new-project`/`importing-a-codebase`), PR은 `shipping-a-pr`/`reviewing-a-pr`. 오타·문서만 고치는 일은 바로 한다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `brainstorming` 단계: 방향 잡기(`spec_search`, `spec_graph`) → task-spec 열기(`spec_create`) → 제품 인터뷰(Product 섹션) → 기술 인터뷰(Design 섹션) → 설계 승인 → 구현 → `amending-specs.md`. 질문은 채팅 객관식 카드(`ask_user_question`). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스킬 문장: "Do not implement until the design is accepted", Red flags에 "설계 승인 전에 소스 코드를 고치고 있다". [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `amending-specs.md`는 사용자에게 수정 목록 승인을 받지 않고 고치고, task-spec은 지우지 않고 `status: done`으로 바꾼다. done task-spec은 검색에서 빠지고 Artifacts에 남는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스킬 표 상태(문서): brainstorming 진입은 라우팅 테스트로 확인했으나 "the two-phase interview and self-driven amendment are unverified by use". 규칙 14(verify by use)는 보류. 설계를 섹션별이 아니라 한꺼번에 승인하는 것은 알려진 한계. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 레포에 실제 task-spec `.thinkrail/context/TASK-1179-conflation.md`(`status: draft`, `parent: submodule-server-host`)가 커밋되어 있다. (추정) seed된 워크스페이스 밖에서 만들어졌다(본문에 `/tmp/trpi-1179` worktree). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `importing-a-codebase`는 `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*`, `GEMINI.md`를 먼저 읽고 README, 매니페스트, 코드 순으로 첫 그래프를 만든다. 추정은 확인 안 됨으로 표시. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Workspaces and isolation

- 생성: `git worktree add --no-checkout -b` 후 checkout 분리(진행률), 새 브랜치 `--no-track`(워크스페이스의 `git push`가 기준 브랜치를 향하지 않게), 실패 시 자기가 만든 것만 정리. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- PR 병합·종료나 일주일 무활동이면 Settled 선반으로 간다(README). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 에이전트 도구 `start_workspace`는 열린 프로젝트 어디에나 워크스페이스·채팅을 연다. 에이전트 스펙: "no cap or confirmation". `open_project`의 클론만 Clone · Deny 확인을 받는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 프로젝트 신뢰: 레포의 `.pi/` 설정·확장·스킬·서브에이전트 정의, 커밋된 스킬, 레포 MCP 서버는 프로젝트별 신뢰 후에만 로드. 레포 MCP 항목은 항목별 승인이 바뀌면 풀린다. 읽기 전용 표시 없는 MCP 호출은 채팅에서 확인. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 서브에이전트(`pi-subagents`): 부모 대화를 물려받지 않고, 프로젝트 지침(`AGENTS.md`)은 서브에이전트 정의에서 켤 때만 받는다. 레포의 서브에이전트 정의는 내장 이름을 덮지 못한다("repo ships `Explore.md`" 공격 대비). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- HTML 미리보기만 브라우저 CSP 샌드박스. (추정) 에이전트 셸은 사용자 권한으로 워크스페이스 밖에 닿을 수 있다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Extensions and skills

- 레지스트리 확장(Settings에서 끔): `visualize`, `ask-user-question`, `web-access`, `next-steps`, `outputs`, `session-insights`, 화면 전용 `hint-mode`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 설치형 확장 매니페스트 예(`extension-examples/palette/package.json`): `"thinkrail": {"api": "1.0", "server": "./server/index.ts", "web": "./dist/web.js", "styles": "./dist/web.css", "title": "Palette"}`, 키워드 `thinkrail-extension`. web 절반은 미리 빌드한 ESM 파일이다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 설치형 확장이 더하는 것: 에이전트 도구, 스킬, on/off 설정, 사람 답을 기다리는 도구(server 절반, 호스트 프로세스), 채팅 카드(web 절반). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 저장: `~/.thinkrail/extensions.json`(소스 목록) → `extensions/installs/<id>/`(버전마다 새 폴더) → `extensions/status.json`. 도구 이름이 겹치면 호스트 도구가 이긴다. 범위는 사용자 전역뿐. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 에이전트 경로: 호스트 스킬 `making-thinkrail-extensions` → `~/thinkrail-extensions/<slug>/` → `scripts/extensions.mjs add`. 문서: "The agent may install what it writes … with no confirmation click". [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- Browse 카탈로그는 `https://thinkrail.ai/extensions/catalog.json`(npm `thinkrail-extension` 키워드 자동 등재, README "not reviewed"). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스킬: pi·프로젝트·번들 스킬을 읽고, 켜면 `~/.claude`, `~/.codex`, `~/.copilot`, `~/.gemini`, Claude Code 플러그인 스킬도 읽는다(`otherAgentSkills` 기본 `false`). 목록은 맥락 창 2%(4K~8K 토큰)로 줄이고 `skill_search`로 찾는다. 계기: 한 컴퓨터가 요청마다 스킬 1,395개(약 165K 토큰)를 보냄. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Gets better claim

- 웹사이트 스펙(`apps/website/src/vibecoding/SPEC.md`): "gets better every time you use it"은 `/agentic-ide/`의 positioning test, 근거 living specs, reusable skills, upcoming extensions. 데모 채팅 "workflows I repeat become skills. Extensions are next." [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (추정) 반복한 워크플로를 자동으로 스킬로 만드는 장치는 코드에서 찾지 못했다. `writing-workflow-skills`는 ThinkRail 레포 안에서만 동작하게 막혀 있다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `/agentic-ide/` 페이지의 Extensions 카드는 "coming soon"인데 README는 0.5.0부터 확장 설치·에이전트 작성을 적는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- Insights: pi 세션 파일(`~/.pi/agent/sessions`)을 로컬에서 규칙 기반으로 분석("로드된 적 없는 스킬", "계속 실패하는 명령"), 네트워크·LLM 없음, "nothing is applied for you". [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 압축 뒤 스킬 본문을 다시 붙이는 `skillCarryover`와 스킬 목록 예산은 Claude Code를 본떴다고 문서가 적는다. [[agent-memory]] 기준으로는 결정을 문서로 남겨 검색으로 꺼내는 쪽이다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Local data and egress

- 로컬: `~/.thinkrail/`(앱 상태, `worktrees/`, `chats/`, `extensions/`, `logs/crash.log` 64KiB, `THINKRAIL_DATA_DIR`로 이동). 스펙에 따르면 새 JSON은 0600으로 쓴다(셸 출력이 든 `terminals.json` 포함). `~/.pi/agent/`(pi 설정·`models.json`·`mcp.json`·세션), 레포의 `SPEC.md`(커밋), `<worktree>/.thinkrail/context/`(git 밖), `~/thinkrail/`(새 프로젝트·클론), `~/thinkrail-extensions/`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 바깥 주소(코드 grep): `eu.i.posthog.com`(분석·설문), `thinkrail.ai`(확장 카탈로그, 귀속), `api.github.com`·`raw.githubusercontent.com`(업데이트, 설치 스크립트, 스타 수), `huggingface.co`(음성 모델, 사용자가 시작), `central-cli.labs.jb.gg`(JetBrains AI용 `central` CLI). 모델 호출은 고른 제공자로 간다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 분석 키는 소스에 비어 있고(`posthogProjectKey = ""`) 릴리스 빌드 Action이 채운다. 소스 빌드는 보내지 않는다. 키가 있어도 `CI`가 있거나 `NODE_ENV=test`면 보내지 않는다(`analytics/mute.ts`, 사용자용 문서화 옵션 아님). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 업데이트 확인은 CLI(설치 스크립트 위치의 배포판)·데스크톱 모두 6시간 주기(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 웹 도구(`web_search`, `fetch_content`, 번들 `web-access`)는 에이전트가 부를 때 웹으로 간다. Jina Reader 같은 외부 추출 서비스는 `web-search.json`에서 켜야 쓴다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Comparison

- [[plannotator]]는 Claude Code `PermissionRequest` 훅으로 승인 전 편집을 막는다. ThinkRail은 같은 약속을 스킬 문장으로 한다. diff 줄 코멘트를 에이전트에 보내는 기능은 둘이 비슷하다(ThinkRail Review 탭). (추정) ThinkRail은 Claude Code 플랜 모드를 쓰지 않아 Plannotator를 붙일 자리가 없다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[elephant-goldfish-model]] Goldfish는 대화와 `CLAUDE.md`를 뺀 리뷰어다. ThinkRail 계획 단계 리뷰어(`agentReviewEnabled`, 기본 `false`)는 분리된 서브에이전트지만 `contextFiles: true`와 spec 도구를 받아 레포 지침·스펙 불변식에 비춰 검사하고 JSON 판정을 낸다(틀린 형식은 실패 처리, "Model output is untrusted"). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- EGM `egm-draft`는 섹션마다 사람 확인(문서), ThinkRail은 설계를 한꺼번에 승인(알려진 한계). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[claude-code]]와는 엔진을 섞지 않는다(Claude Code·`claude-agent-sdk`를 띄우지 않음). Claude 모델은 pi 제공자로 쓴다(README 그림에 Claude Sonnet 4.5). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) brainstorming 7단계 직전에 task-spec을 EGM Goldfish에게 리뷰시키는 조합. 해 보지 않음. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Limits and gotchas

- 설계 승인 게이트와 스펙 갱신은 스킬 문장과 매 턴 규칙이고 호스트가 강제하지 않는다(문서 "skills-only"). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 워크스페이스 격리는 폴더·브랜치 수준. `start_workspace`에 개수 제한·확인 없음. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- Artifacts의 Outputs는 모델이 산출물 공개 도구를 불러야 채워진다(0.5.0 블로그, 문서가 밝힌 한계). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 레포 안 공식 블로그 스크린샷은 대부분 다크 테마다. README의 `workbench-light.png`, `specs-light.png`만 라이트 버전. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Security and privacy

- 배포판 기본 이벤트(`app_installed`, `app_started`, `chat_started`, `message_sent`, `provider_login`, 제공자·모델·인증 방식)와 오류 보고는 무작위 설치 ID로 PostHog EU에 늘 간다. README는 프롬프트·코드·파일을 넣지 않는다고 적는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 추가 데이터(Settings → Privacy "Share additional usage data")는 스펙에 따르면 첫 실행 창이 뜰 때 Done을 누르기 전부터 켜진 상태로 저장된다(코드 기본값은 `analyticsEnabled: false`). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 첫 실행 때 이미 로그인된 구독을 추천하려고(auth 스펙) Claude Code `~/.claude/.credentials.json`·`~/.claude.json`(32MiB까지), Codex `~/.codex/auth.json`, Copilot·Kimi·Grok 설정을 읽는다. 문서: "suggests, never borrows", 값은 함수 밖으로 안 나가고 OS 키체인은 읽지 않음. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 설치형 확장은 격리·추가 확인 없음, 카탈로그 리뷰 없음, 에이전트 작성 확장은 클릭 없이 로드. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `crash.log`는 전송하지 않지만 자동 가림이 못 알아본 프로젝트 텍스트가 남을 수 있다(README). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Use cases

- (아이디어) 레거시 이관 레포 `AGENTS.md`에 SDD 섹션과 frontmatter 규칙만 들여와 화면마다 `submodule-design` 스펙에 as-is 숨은 결정(권한, 서버 검증, 상태 복원)을 적고 작업마다 task-spec을 연다. Claude Code에는 `spec_*` 도구가 없어 규칙과 파일 모양만 빌린다. [[legacy-modernization]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) 화면 이관을 워크스페이스로 나눠 에이전트 여러 개에 맡긴다. 공용 토큰 파일은 병합 충돌을 각오. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) `reviewing-a-pr`의 단계 나누기(intake → measuring → mapping → hunting → challenging → assessing → brief → posting, 게시는 사람 확인 뒤)를 팀 리뷰 스킬의 예시로 읽는다. [[code-review]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Related

- [[pi-coding-agent]] — ThinkRail의 엔진(2026-12-01에 노드를 만듦).
- [[spec-driven-development]] — 스펙을 진실로 두는 개발 방식(2026-12-01에 노드를 만듦, Plannotator·EGM과 게이트 위치 비교).
- [[plannotator]] — 훅으로 계획 승인을 강제하는 사람 리뷰 도구.
- [[elephant-goldfish-model]] — 맥락 없는 서브에이전트의 명세 리뷰.
- [[claude-code]], [[codex]] — 스킬을 들여오고 인증 파일을 읽는 다른 호스트 에이전트.
- [[agent-memory]] — 세션 기억 방식 비교. ThinkRail은 문서(스펙)로 남기는 쪽.
- [[agent-skills]] — 스킬 목록 예산과 다른 에이전트 스킬 가져오기.
- [[agents-md]] — SDD 섹션을 넣는 지침 파일, `importing-a-codebase`가 먼저 읽는 파일.
- [[mcp]] — 레포 MCP 서버의 항목별 승인과 읽기 전용 외 호출 확인.
- [[korean-search]] — 단어 기반 `spec_search`와 한국어.
- [[cautions]] — 기본 분석, 리뷰 없는 확장, 다른 도구 인증 파일 읽기.
- [[agent-orchestration]] — 작업마다 git worktree로 나누는 쪽과 다른 오케스트레이터 비교.
- [[cautions-medium]] 58·100번(확인 없는 확장, 끌 수 없는 기본 분석), [[cautions-low]] 270번(다른 도구 인증 파일 읽기, `~/.zshrc` PATH, `start_workspace`). 모두 문서·코드로만 확인.
