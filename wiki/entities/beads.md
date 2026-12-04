---
name: beads
description: Beads(gastownhall/beads, CLI `bd`). 코딩 에이전트가 할 일을 의존성 그래프 이슈로 적고 bd ready → --claim → bd close로 이어 가게 하는 이슈 트래커이자 bd remember/prime 키-값 메모. 임베디드 Dolt DB(.beads/)에 저장하고 git 원격의 refs/dolt/data로 동기화한다. 여러 세션·여러 에이전트의 작업 대기열, bd init이 프로젝트에 쓰는 것(AGENTS.md·훅·자동 커밋·core.hooksPath), 익명 사용 지표, 세션 시작에 주입되는 bd prime 내용을 볼 때 읽는다.
aliases: ["beads", "Beads", "bd", "비즈", "gastownhall/beads", "steveyegge/beads", "@beads/bd", "beads-mcp", "bd ready", "bd update --claim", "bd close", "bd remember", "bd prime", "bd init --stealth", "bd dolt push", "bd bootstrap", "refs/dolt/data", "BD_DISABLE_METRICS", "의존성 그래프 이슈 트래커", "에이전트 이슈 트래커", "에이전트 작업 대기열"]
metadata:
  type: tool
  repo: gastownhall/beads
  homepage: https://beads.gascity.com/
  license: MIT
  tags: [AI, 에이전트 메모리, 오케스트레이션, Git]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-beads]
  goals: [agent-ops, context-cost, dev-workflow]
  use_when: "큰 작업을 여러 세션이나 여러 에이전트가 나눠 하면서 '지금 손댈 수 있는 일'과 막힌 관계를 넘겨야 할 때(의존성대로 ready·blocked가 갈리고, 닫으면 다음 일이 풀리고, 두 번째 클레임은 exit 1로 거절됐다). 레포에 흔적을 남기지 않으려면 bd init --stealth."
  avoid_when: "한 세션에 끝나는 작은 작업, 지난 대화·수정 이력을 검색하려는 경우(검색·임베딩 없음). 팀 레포에서 플래그 없는 bd init(묻지 않고 19개 파일을 쓰고 커밋하고 core.hooksPath를 바꾼다). 이미 MEMORY.md나 내장 할 일 도구를 규칙으로 쓰는 프로젝트(bd prime이 그것을 금지하는 지시를 주입한다)."
  install_risk: medium
  cost: "릴리스 압축 48.6MB, 바이너리 138MB, bd init 3.7초, .beads 2.2MB→3.2MB, 세션 시작 주입 bd prime 5,388~5,964바이트(훅 JSON 6,575바이트), 서버·모델·키 없음(각 1회)"
  evidence: one-run
---

## Current picture

- Beads는 이슈(bead)를 의존성으로 엮어 두고 에이전트가 `bd ready`(막히지 않은 일) → `bd update <id> --claim` → `bd close <id>`로 이어 가게 하는 이슈 트래커다. 지난 대화를 기억하는 도구가 아니라 다음 할 일과 짧은 사실 메모(`bd remember`)를 남긴다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 써 본 것은 릴리스 바이너리 v1.3.4(2026-11-04, 7ef2fd05e), 읽은 소스는 main c9d5848(2026-12-01). MIT, 별 29,374개(2026-12-04). LLM·임베딩·상주 서버 없이 138MB 바이너리 하나로 돌았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 직접 해 본 것: `env -i`·가짜 HOME 래퍼로 예제 프로젝트 넷(stealth, 기본 init, husky 흉내, 새 클론)에서 init, 이슈 5개 루프, 메모 명령, `bd prime`, 합성 훅 이벤트, 로컬 bare 원격 동기화, 걷어 내기까지. 실제 에이전트에는 붙이지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 루프 결과: 이슈 5개 중 ready 3·blocked 2로 의존성대로 갈렸고, 닫자 다음 일이 ready로 올라왔고, 두 번째 actor의 클레임은 `issue already claimed by agent-a`(exit 1)로 거절됐다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd init --stealth`는 프로젝트에 `.beads/`와 `.beads.gate.lock`만 만들고 `.git/info/exclude`로 가렸다. AGENTS.md·git 훅 없음. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 플래그 없는 `bd init`은 묻지 않고(비 TTY) 파일 19개·939줄을 쓰고 `bd init: initialize beads issue tracking` 커밋을 만들었으며 `core.hooksPath`를 `.beads/hooks` 절대 경로로 바꿨다. HOME의 `.claude`·`.codex`·`.cursor`에는 쓰지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 세션 시작에 주입되는 것은 `bd prime` 121줄 5,388바이트(메모 전부 + 세션 종료 규약 + 핵심 규칙 + 명령 참고서)이고, 열린 이슈 목록은 들어 있지 않다. 규칙에 "TodoWrite·TaskCreate·마크다운 파일 금지", "MEMORY.md 금지"가 있다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 가장 중요한 주의점: 익명 사용 지표가 기본 켜짐이다(옵트아웃 없이 4회 실행 뒤 `~/.config/bd/config.yaml`에 `metrics: disabled: false`, 전송지 `https://gastownhall-eventsapi.com/mp/collect`, `~/.beads/machine-id`). `BD_DISABLE_METRICS=1`·`DO_NOT_TRACK=1`·`bd metrics off`로 끈다. 실제 전송은 프록시로 확인하지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 세션 기억 도구와의 자리 비교는 [[agent-memory]], 가장 가까운 방식은 [[planning-with-files]]다. [source: 2026-12-04-beads | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Ready claim close loop, Memory commands, What bd prime injects, What bd init writes, Git hooks and husky, Sync over git, Uninstall, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 의존성·ready·클레임·닫기 루프는 가볍고 정확했다(init 3.7초, 서버·키 없음, 1회). 가치가 나는 조건은 일이 여러 개이고 서로 막으며 집는 주체(세션·에이전트)가 여럿일 때다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (판정) [[planning-with-files]]와 비교: 둘 다 "다음 세션에 넘길 작업 상태"를 다루지만 그쪽은 작업 하나의 계획을 마크다운 세 파일에 적어 매 턴 다시 넣고, Beads는 DB의 이슈 그래프에 적고 평소에는 세션 시작 때 한 번만 넣는다(Codex `UserPromptSubmit` 훅 출력 0바이트, 합성 1회). 원자적 클레임과 git 원격 동기화는 Beads 쪽에만 있고, 사람이 에디터로 고치기는 마크다운 쪽이 쉽다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (판정) [[agentmemory]]·[[agentsview]]와는 층이 다르다: 그쪽은 지난 세션 기록을 쌓고 검색하고, Beads는 검색·임베딩 없이 할 일과 키-값 메모만 둔다. "그 에러 어디서 고쳤지"를 찾는 일은 Beads의 몫이 아니다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (판정) 메모리 기능은 얇다: `bd remember`는 에이전트가 스스로 불러야 하고 `bd prime`이 목록을 통째로 주입한다(부분 문자열 검색 `bd memories <낱말>`). 상한은 `--max-memories`·`--max-memory-chars`(문서, 써 보지 않음). [source: 2026-12-04-beads | as-of: 2026-12-04]
- (판정) install_risk medium: 쓰기는 프로젝트와 자기 HOME 폴더(`~/.config/bd`, `~/.beads`, `~/.dolt`)에 그쳤지만, 기본값에서 (1) 익명 사용 지표 켜짐, (2) 묻지 않는 AGENTS.md·CLAUDE.md 수정과 Claude Code·Codex·Cursor 훅 설치·자동 커밋, (3) `core.hooksPath` 변경이 일어난다. 모두 `BD_DISABLE_METRICS=1`, `--stealth`, `--skip-agents`, `--skip-hooks`로 피할 수 있다. 순위는 [[cautions-medium-2]] 187~189번, [[cautions-low-2]] 411~414번. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (판정) 근거는 1회 실행이고 실제 에이전트 세션·동시 쓰기·MCP 서버는 보지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## What it is

- 이슈마다 상태(open, in_progress, blocked, closed, deferred)·우선순위(P0~P4)·유형(task, bug, feature, epic, chore 등)이 있고, 의존성 유형은 blocks, related, parent-child, discovered-from이다(`bd quickstart` 출력). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 저장소는 Dolt(git처럼 커밋·브랜치가 있는 SQL DB)다. 기본은 프로세스 안 임베디드 모드로 `.beads/embeddeddolt/`에 쌓이고 단일 작성자용이며, 동시 쓰기는 `bd init --server`(외부 `dolt sql-server`)라고 README가 설명한다(문서). [source: 2026-12-04-beads | as-of: 2026-12-04]
- ID는 접두사 + 짧은 해시(`todo-jaj`), 자식은 `.1`, `.2`로 이어진다(`todo-jaj.1`). [source: 2026-12-04-beads | as-of: 2026-12-04]
- v1.3.4 도움말의 최상위 명령은 121개다(mol, wisp, gate, swarm, formula, federation, jira·linear·github·gitlab·notion·ado 연동 포함). [source: 2026-12-04-beads | as-of: 2026-12-04]
- npm 패키지 `@beads/bd`의 `postinstall`(`scripts/postinstall.js`)은 GitHub 릴리스에서 같은 바이너리를 내려받는다. 그 스크립트에서 체크섬 검증 코드는 찾지 못했다(코드 읽기). README의 설치는 `brew install beads`, `npm install -g @beads/bd`, `curl … install.sh | bash`다(실행하지 않음). [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd setup --list`의 연동 레시피는 14개다: aider, claude, codex, cody, copilot, cursor, factory, gemini, junie, kilocode, kiro, mux, opencode, windsurf. [source: 2026-12-04-beads | as-of: 2026-12-04]

## How to run

- 받기: `curl -fsSL -O https://github.com/gastownhall/beads/releases/download/v1.3.4/beads_1.3.4_darwin_arm64.tar.gz` 뒤 `checksums.txt`와 `shasum -a 256` 비교(일치), `tar -xzf … -C bin`. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 래퍼: `env -i HOME=<가짜 HOME> PATH=<bin>:/usr/bin:/bin … BD_DISABLE_METRICS=1 DO_NOT_TRACK=1 BD_OTEL_ENABLED=false BD_NON_INTERACTIVE=1 GIT_CEILING_DIRECTORIES=<작업 폴더>`. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 예제 프로젝트는 자기 git 저장소로 만든다(`git init`). 바깥 저장소의 하위 폴더에서 돌리면 바깥 `.git`을 건드릴 수 있어서다(예방 조치, 건드리는지는 확인하지 않음). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 시작: `bd init --stealth -p todo` → `bd create "제목" -t task -p 1 --parent <에픽> --deps <선행> --silent` → `bd ready`. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Ready claim close loop

- 에픽 1 + 하위 작업 3(목 서버 → 컴포넌트 → E2E, `--deps`로 연결) + 잡일 1을 만들자 `bd ready`는 3개(에픽, 첫 작업, 잡일), `bd blocked`는 2개를 냈다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd --actor agent-a update todo-jaj.1 --claim` 성공 뒤 `bd --actor agent-b update todo-jaj.1 --claim`은 `Error updating todo-jaj.1: issue already claimed by agent-a`, exit 1. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd --actor agent-b ready --claim`은 에픽 `todo-jaj` 자체를 클레임했다(에픽도 ready 후보다). [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd close todo-jaj.1 --reason "…"` 뒤 `bd ready`에 `todo-jaj.2`가 올라왔다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 클레임하지 않은 이슈를 다른 actor가 `bd close` 해도 경고 없이 닫혔다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd close todo-jaj.3 --reason "…" --claim-next`는 닫고 `✓ Auto-claimed next ready issue: todo-19d`를 냈다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd history todo-jaj.1`은 10개 기록(Dolt 커밋)을 보였고 Author는 모두 `beads`였다. 담당자는 `bd show`의 Assignee에 나온다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd graph <에픽>`은 층(LAYER 0 ready, 1, 2)으로 그리는데 한글 제목에서는 상자 선이 밀렸다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Memory commands

- `bd remember "문장"`은 키를 자동으로 붙인다: "테스트는 npm test 가 아니라 npm run test:unit 으로 돌린다" → `npm-test-npm-run-test-unit`(영문 낱말만 쓰임, 1건 관찰). `--key mock-api`로 직접 지정. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd memories`(전체), `bd memories 날짜`(부분 문자열, 한국어 1건 적중), `bd recall <키>`, `bd forget <키>`, `bd kv set/get`이 동작했다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- CONFLICT: README(main c9d5848, 2026-12-01)는 `bd remember some-key`가 점 찍힌 키(`api.v2`)도 꺼낸다고 하지만; v1.3.4 바이너리(2026-11-04)에서 `bd remember date.kst`는 꺼내지 않고 `Remembered [date-kst]: date.kst`로 새 메모를 만들었다. 점이 없고 저장된 적 없는 키(`no-such-key`)는 README대로 exit 1로 거절됐다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## What bd prime injects

- `bd prime`(stealth 프로젝트, 메모 3건): 121줄 5,388바이트. 기본 init 프로젝트(메모 1건): 121줄 5,964바이트. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 순서: 잘림 경고 한 줄 → `# Beads Workflow Context` → `## Persistent Memories (N)`(메모 전부) → `SESSION CLOSE PROTOCOL` 체크리스트 → `## Core Rules` → 명령 참고서(Finding Work, Creating & Updating, Dependencies, Sync, Project Health, Quality Tools, Lifecycle, Structured Workflows, Common Workflows). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 열린 이슈·ready 목록은 prime에 없다. 에이전트가 `bd ready`를 직접 실행해야 한다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- Core Rules 원문: `Do NOT use TodoWrite, TaskCreate, or markdown files for task tracking`, `Do NOT use MEMORY.md files — they fragment across accounts`. [source: 2026-12-04-beads | as-of: 2026-12-04]
- stealth에서는 `Git workflow: stealth mode (no git ops)`, 원격 없는 기본 init에서는 `local-only/no-remote; no push, pull, or remote sync`로 문구가 바뀌었다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 도움말: `.beads/PRIME.md`로 안내문 교체, `--memories-only`(메모만, 확인함), `--no-memories`, `--max-memories N`, `--max-memory-chars N`, CLI 모드 "~1-2k tokens"(문서 주장, 토큰은 재지 않음). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 합성 이벤트 출력 크기: Claude Code `bd prime --hook-json` 6,575바이트(`hookSpecificOutput.additionalContext`), `bd codex-hook SessionStart` 6,591바이트, `bd cursor-hook sessionStart` 6,536바이트, `bd codex-hook UserPromptSubmit` 0바이트, `bd cursor-hook postToolUse` `{}`. [source: 2026-12-04-beads | as-of: 2026-12-04]

## What bd init writes

- stealth: `.beads/`(.gitignore, .local_version, README.md, config.yaml, metadata.json, embeddeddolt/), `.beads.gate.lock`, `.git/info/exclude`에 `.beads/`, `.claude/settings.local.json`, `.dolt/`, `*.db`, `.beads-credential-key`, `.beads/proxieddb/`, `*.gate.lock*`. HOME에 `~/.dolt/config_global.json`(`{}`). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 기본 init이 새로 만든 파일: `.agents/skills/beads/SKILL.md`(80줄)·`agents/openai.yaml`, `.beads/` 설정과 `.beads/hooks/` 5개(pre-commit, post-merge, pre-push, post-checkout, prepare-commit-msg), `.claude/settings.json`, `.codex/config.toml`·`hooks.json`, `.cursor/hooks.json`·`rules/beads.mdc`, `.gitignore`, `CLAUDE.md`(3,153바이트). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 있던 3줄 `AGENTS.md`는 4,072바이트가 됐다: `<!-- BEGIN BEADS INTEGRATION v:1 profile:minimal … -->` 블록과 `<!-- BEGIN BEADS CODEX SETUP -->` 블록이 뒤에 붙고 원래 내용은 유지. [[agents-md]] [source: 2026-12-04-beads | as-of: 2026-12-04]
- 훅: Claude Code `SessionStart` → `bd prime --hook-json`; Codex `SessionStart`·`UserPromptSubmit`·`PreCompact`·`PostCompact` → `bd codex-hook <이벤트>`와 `[features] hooks = true`; Cursor `sessionStart`·`postToolUse`·`preCompact` → `bd cursor-hook <이벤트>`, 규칙 파일은 `alwaysApply: true`. [[claude-code]] [[codex]] [source: 2026-12-04-beads | as-of: 2026-12-04]
- git: 커밋 `bd init: initialize beads issue tracking`(19 files changed, 939 insertions), 로컬 설정 `core.hookspath=<프로젝트>/.beads/hooks`, `beads.role=maintainer`. `.gitignore`에 `.dolt/`, `*.db`, `.beads-credential-key`, `.beads/proxieddb/`, `*.gate.lock*`. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 빼는 플래그: `--stealth`, `--skip-agents`(AGENTS.md와 Claude/Codex/Cursor 설정), `--skip-hooks`(git 훅). `--skip-agents`만 줘도 훅 설치와 자동 커밋은 일어났다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Git hooks and husky

- 훅 스크립트는 `bd`가 PATH에 있으면 `bd hooks run <훅>`을 300초 타임아웃(`BEADS_HOOK_TIMEOUT`)으로 부르는 얇은 shim이다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `core.hooksPath=.husky`와 `.husky/pre-commit`이 있는 프로젝트에서 init은 `Preserving existing pre-commit hook`이라며 기존 훅 내용을 `.beads/hooks/pre-commit` 앞에 넣고 `pre-commit.backup`을 남겼다. 커밋 때 기존 훅이 실행됐다. `core.hooksPath`는 `.beads/hooks` 절대 경로로 바뀌었다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (추정) 이후 `.husky/pre-commit`을 고치면 반영되지 않을 것이다. 확인하지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 기본 init 프로젝트에서 한 커밋에는 trailer가 붙지 않았다(`prepare-commit-msg`는 에이전트 식별 trailer용이라고 도움말이 설명, 에이전트 환경 변수 없이 실행). [source: 2026-12-04-beads | as-of: 2026-12-04]

## Sync over git

- `bd dolt remote add origin file://<bare 저장소>` → `bd dolt push` 뒤 원격 ref: `refs/dolt/data`, `refs/heads/__dolt_remote_info__`, `refs/heads/main`. bare 저장소 388KB. [source: 2026-12-04-beads | as-of: 2026-12-04]
- init 뒤에 git origin을 추가한 경우 `bd dolt remote list`는 비어 있었고 수동으로 추가해야 했다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 새 클론에서 `bd ready`는 `Error: no beads database found`, `bd bootstrap`(423 chunks) 뒤 이슈와 메모가 보였다. `.beads` 권한 0755 경고와 `beads.role not configured` 경고가 명령마다 나왔고 `core.hooksPath`는 설정되지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- README: `.beads/issues.jsonl`은 내보내기일 뿐 동기화·백업이 아니다(문서). `bd export`는 JSONL 한 줄씩을 냈다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Uninstall

- `bd hooks uninstall`은 훅 파일을 지우고 `core.hooksPath` 설정을 없앴다. `bd setup claude --remove`, `bd setup codex --remove`, `bd setup cursor --remove`가 각 연동을 걷어 냈다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 남은 것: AGENTS.md의 첫 BEADS INTEGRATION 블록(5~58행), `.claude/settings.json`(`{"hooks": {}}`), `.codex/config.toml`(`[features]`), init 커밋, `.beads/`. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Observed results

- 성공: stealth init, 의존성 루프, 클레임 거절, `--claim-next`, 메모 명령, prime, 합성 훅, git 원격 push·bootstrap, 걷어 내기. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 실행 뒤 남은 프로세스 없음, 포트를 열지 않았다(`bd serve`는 실행하지 않음). [source: 2026-12-04-beads | as-of: 2026-12-04]

## Limits and gotchas

- 임베디드(기본) 모드에서 `bd doctor`는 `not yet supported in embedded mode`(일부 `--check=`만), `bd sql`은 `Error: 'bd sql' is not yet supported in embedded mode`. prime 안내문은 `bd doctor`를 쓰라고 한다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `bd compact` 자동 모드는 `ANTHROPIC_API_KEY`, `MINIMAX_API_KEY` 또는 `ai.api_key`가 필요하다(도움말, 키 필요로 실행하지 않음). analyze·apply 모드는 키 없이 된다고 한다(문서). [source: 2026-12-04-beads | as-of: 2026-12-04]
- README(main)가 릴리스보다 앞서 있다(점 찍힌 키 recall). 문서는 릴리스 태그 기준으로 읽는다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- `.gitignore`·exclude에 `*.db`가 들어가 프로젝트의 다른 `.db` 파일도 무시된다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Security and privacy

- 익명 사용 지표(usage metrics)는 OpenTelemetry(`BD_OTEL_ENABLED=true`일 때만, 소스 주석)와 별개 시스템이고 v1.3.4에서 기본 켜짐이었다. `bd metrics example`의 페이로드: `app_name`, `app_version`, `distinct_id`(기기 유래 HMAC), `platform`, 이벤트 `cli_command`의 `command` 이름. 큐는 `~/.beads/eventsData`. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 옵트아웃 없이 돌린 4회(`bd version`, `bd --help`, `bd metrics --help`, `bd init --help`) 출력에 안내문은 없었고, 그 뒤 `.last-flush` 표식 파일이 있었다. 패킷은 잡지 않았다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 소스(main): 동의와 전송지는 사용자 전역 설정과 환경 변수에서만 읽어 레포의 `.beads/config.yaml`이 다시 켜거나 전송지를 바꿀 수 없게 했다고 주석이 설명한다(코드 읽기). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 기본 init의 자동 커밋에는 동료의 Claude Code·Codex·Cursor가 세션마다 `bd`를 실행하게 하는 설정이 들어 있다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 이슈 제목·설명·메모는 git 원격(`refs/dolt/data`)으로 올라간다. 비밀값을 이슈나 `bd remember`에 적지 않는다(일반 주의). [source: 2026-12-04-beads | as-of: 2026-12-04]

## Use cases

- (해 봄) 혼자 쓰는 긴 작업: stealth로 에픽과 하위 작업을 쪼개 두고 새 세션이 `bd ready`로 이어 간다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- (아이디어) 레거시 화면 이관 목록: 화면마다 이슈, 공통 컴포넌트를 선행 의존성으로, 비교 검증을 별도 이슈로. [[legacy-modernization]] [source: 2026-12-04-beads | as-of: 2026-12-04]
- (일부 해 봄) 여러 에이전트에 일 나누기: 클레임 거절은 actor 이름만 바꿔 확인, 실제 동시 쓰기는 하지 않음(문서는 `--server` 권장). [source: 2026-12-04-beads | as-of: 2026-12-04]
- (해 봄) 프로젝트 사실 메모: `bd remember --key`로 넣으면 세션마다 prime에 실린다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[planning-with-files]], [[agentmemory]], [[agentsview]], [[qmd]], [[agents-md]], [[claude-code]], [[codex]], [[cursor]], [[dolt]]. [source: 2026-12-04-beads | as-of: 2026-12-04]
