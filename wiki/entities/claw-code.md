---
name: claw-code
description: claw-code(ultraworkers/claw-code, 실행 파일 claw). Claude Code npm 소스맵 유출이 알려진 2026-03-31에 시작된 Rust CLI 에이전트 하네스와, 모델 대신 `PARITY_SCENARIO:` 표시로 대본을 골라 답하는 목 서버(`mock-anthropic-service`)·패리티 하네스. claw의 권한 모드·세션·설정 우선순위·지침 파일·HOME에 쓰는 파일, API 키 없이 목 서버로 도구 호출과 승인 흐름을 재현한 결과, LLM 기능 E2E 테스트 패턴, "에이전트가 관리하는 박물관 전시물"이라는 자기소개가 증거로 어디까지 맞는지 볼 때 읽는다.
aliases: ["claw-code", "Claw Code", "claw", "ultraworkers/claw-code", "rusty-claude-cli", "mock-anthropic-service", "mock parity harness", "목 패리티 하네스", "PARITY_SCENARIO", "run_mock_parity_harness.sh", "run_mock_parity_diff.py", "claw doctor", "CLAW_CONFIG_HOME", ".claw/sessions", "클로 코드"]
metadata:
  type: tool
  repo: ultraworkers/claw-code
  homepage: none
  license: MIT
  tags: [AI, 에이전트, 터미널, 테스트, E2E 테스트, Rust]
  status: partly-tried
  last_verified: 2026-12-09
  sources: [2026-12-09-claw-code]
  goals: [llm-app, fe-qa, agent-ops]
  use_when: "LLM이나 에이전트 기능을 진짜 모델 없이 E2E로 시험하는 방법(요청 속 표시로 대본을 고르는 상태 없는 목 서버 + 진짜 실행 파일 + 깨끗한 환경 + 출력·디스크·요청 수 검사)을 배우거나 가져다 쓸 때. 에이전트의 권한 승인·거부 흐름과 실제로 API에 실리는 요청(도구 57개, 22.7KB)을 키 없이 보여 줄 때. 하네스 12개 시나리오 2.16초, 전체 테스트 1,848개 통과(1회)."
  avoid_when: "매일 쓸 코딩 에이전트를 고를 때(README 스스로 진지한 제품이 아니라고 하고, 구독 로그인이 없으며 문서가 코드를 못 따라간다). macOS에서 샌드박스 격리가 필요할 때(Enabled true·Active false). 홈 폴더 아래 저장소에서 다른 에이전트용 스킬이 섞이면 안 될 때. 모델 답의 품질을 평가하려 할 때(목 서버는 흐름만 시험)."
  install_risk: medium
  cost: "`cargo build --workspace` 48.33초(첫 빌드), 디버그 `claw` 52,307,080바이트, 빌드·테스트 뒤 `rust/target` 4.9GB, `~/.cargo/registry` 약 150MB 증가, `cargo test --workspace` 39초(1,848 통과·1 건너뜀), 패리티 하네스 16.3초(시나리오 12개 2.16초), 모델 비용은 목 서버라 없음(1회)"
  evidence: one-run
---

## Current picture

- claw-code는 Claude Code 모양의 Rust CLI 에이전트 `claw`(v0.1.17, main `45e18d3`)가 든 저장소다. README 맨 위 IMPORTANT 상자는 "Claw Code is not the serious production project here"라며 스스로를 "agent-managed exhibit"(에이전트가 관리하는 박물관 전시물)라고 부르고, 실제 일은 LazyCodex나 Gajae-Code로 하라고 안내한다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 저장소는 2026-03-31 08:58 UTC에 만들어졌고 첫 커밋들("Make the repository's primary source tree genuinely Python", "Rewriting Project Claw Code - Python port with Rust on the way", "Rust port of Claude Code CLI")도 모두 그날이다. 같은 날 Claude Code npm 2.1.88에 소스맵이 실려 소스가 드러났다(InfoQ, InfoWorld). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- "클린룸 재작성"은 소개하는 쪽의 주장이다: 지금 저장소 문서에 clean-room이라는 말이 없고, README Ownership 절은 원본 Claude Code 소스의 소유권을 주장하지 않으며 Anthropic과 관계없다고만 한다. 유출 코드 참고 정도는 확인할 수 없다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- API 키가 필요해 진짜 LLM에는 붙이지 않았다. 대신 레포의 `mock-anthropic-service`를 127.0.0.1에 띄우고 `env -i`·가짜 HOME으로 감싼 claw로 read_file, grep_search, write_file(허용·거부), bash(전체 권한·승인·거부·입력 없음)를 대본대로 돌렸다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- `run_mock_parity_harness.sh`는 시나리오 12개를 2.16초에 통과했고(요청 42개: `/v1/messages` 21 + `count_tokens` 21), `cargo test --workspace`는 39초에 1,848개 통과·0 실패·1 건너뜀이었다(1회). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 가장 중요한 주의점: 스킬을 작업 폴더의 모든 상위 폴더에서 찾아 가짜 HOME으로도 홈의 `~/.claude/skills`·`~/.codex/skills`·`~/.agents/skills`가 섞였고(122개 중 120개), 첫 실행 때 훅 스크립트가 든 번들 플러그인 둘을 묻지 않고 `~/.claw/plugins`에 깔며, macOS에서 샌드박스가 실제로 동작하지 않는다([[cautions-medium-2]] 253·254번, [[cautions-low-2]] 516번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

다른 섹션: Verdict, What it is, How to run, Observed results, Mock parity harness, Exhibit and provenance, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 가져갈 것은 claw보다 목 패리티 하네스다: 1,308줄짜리 목 서버가 프롬프트의 `PARITY_SCENARIO:<이름>` 표시로 대본을 고르고 대화 속 `tool_result` 유무로 단계를 정해 상태 없이 돌며, 하네스는 진짜 `claw`를 `env_clear()`·가짜 HOME으로 띄워 JSON 출력·표준 출력·디스크·요청 수를 검사한다. [[msw]]가 백엔드를 가짜로 두는 것처럼 모델만 가짜로 둔다(1회). [source: 2026-12-09-claw-code | as-of: 2026-12-09] [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) claw를 매일 쓸 에이전트로 권하지 않는다: 인증은 `ANTHROPIC_API_KEY`·`ANTHROPIC_AUTH_TOKEN`(또는 다른 공급자 키)뿐이고 `claw login`은 지워졌으며, 문서가 코드와 어긋난다(`rust/README.md` "~20K lines, 11 crates" 대 실제 12개 크레이트 133,083줄, README `claw acp serve` exit 0 대 실제 exit 2, `install.sh`의 `claw login` 안내). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- (판정) "사람 손 없이 에이전트가 관리한다"는 문서의 주장으로 둔다: `.omx/` 목표·기록 파일과 커밋 10.5%의 에이전트 공동 작성자 표시, PR 머지 중앙값 약 23분은 있지만, 커밋 작성자와 머지한 계정은 대부분 사람 이름이라 git 기록만으로 구분할 수 없다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- (판정) install_risk medium: 소스 빌드는 저장소 안에서 끝나지만(전역 설치 없음), 실행하면 `~/.claw/plugins`에 훅 스크립트가 든 번들 플러그인 둘을 묻지 않고 깔고 `~/.claude/cache/prompt-cache`에 쓰며, 스킬을 상위 폴더에서 찾는다([[cautions-medium-2]] 253·254번). 엉뚱한 패키지 `cargo install claw-code`는 [[cautions-medium-2]] 255번, 샌드박스·요청 헤더·종료 코드는 [[cautions-low-2]] 516~518번. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- (판정) 비교: [[claude-code]]와 겉모양(슬래시 명령, 도구 이름, `.claude-plugin/plugin.json` 플러그인, 요청 헤더)이 닮았지만 설정은 `~/.claw`·`.claw/`, 권한 모드는 `read-only`/`workspace-write`/`danger-full-access` 셋, 세션은 프로젝트 안 `.claw/sessions`, 프로젝트 훅은 무시한다. 같은 실험대 비교는 없다(Claude Code 쪽은 위키 문서 기준). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## What it is

- 정식 구현은 `rust/` 워크스페이스(크레이트 12개, `.rs` 133,083줄): `rusty-claude-cli`(실행 파일 `claw`, 33,417줄), `runtime`(대화 루프·설정·세션·권한·MCP·시스템 프롬프트, 47,045줄), `api`(공급자 클라이언트, 12,986줄), `tools`(도구 정의, 12,598줄), `commands`(7,341줄), `plugins`(4,558줄), `mock-anthropic-service`(1,308줄), `sdk`, `claw-analog`, `claw-rag-service`, `telemetry`, `compat-harness`. 루트 `src/`에는 파이썬 68개 파일 2,386줄이 참고용으로 남아 있다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 요청 한 번에 도구 정의 57개(JSON 20,253바이트)가 실린다: bash, 파일 읽기·쓰기·고치기, glob·grep, 웹 가져오기·검색, Agent, Task·Worker·Team, Cron, MCP, LSP, Git 조회 등. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 권한 모드: `read-only`(읽기·검색 25개 도구만 통과), `workspace-write`(기본, 작업 폴더 쓰기), `danger-full-access`(bash 포함 전부). 지금 모드보다 높은 권한이 필요한 도구는 `Approve this tool call? [y/N]`로 묻고, read-only에서 쓰기 도구는 묻지 않고 거절한다. 나머지 32개 도구는 막히거나 승인을 거친다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 세션은 `.claw/sessions/<해시>/session-*.jsonl`(프로젝트 안), `claw --resume latest /status /cost /history`로 다시 연다. 입력 토큰 10만을 넘으면 자동 압축(`CLAUDE_CODE_AUTO_COMPACT_INPUT_TOKENS`). 지침 파일은 git 루트까지 찾은 `CLAUDE.md`·`CLAW.md`·`AGENTS.md`를 모두 읽는다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 공급자: Anthropic, OpenAI 호환(Ollama·OpenRouter·게이트웨이), xAI, DashScope. 모델 이름 접두사(`openai/`, `qwen/` 등)로 라우팅하고 아니면 환경의 키로 고른다(USAGE.md). 재시도는 8번, 대기 1초에서 128초까지. ACP/Zed 연동은 없다(`claw acp`는 상태만). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## How to run

- 빌드: `cd rust && cargo build --workspace`(48.33초, `rust/target` 안). `install.sh`는 실행하지 않았다: 루트 `install.sh`는 `cargo build`와 안내(rustup 원격 설치 명령, `sudo apt-get`, 지워진 `claw login`)만 하고, `rust/scripts/install.sh`는 release 빌드 뒤 `~/.local/bin/claw`에 심볼릭 링크를 만든다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 깨끗한 실행 래퍼: `env -i PATH=/usr/bin:/bin HOME=<가짜> CLAW_CONFIG_HOME=<가짜>/.claw NO_COLOR=1 TERM=dumb ${NODE_EXTRA_CA_CERTS:+...} ${EXTRA_ENV} .../target/debug/claw "$@"`. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 목 서버: `cargo run -q -p mock-anthropic-service -- --bind 127.0.0.1:0`이 `MOCK_ANTHROPIC_BASE_URL=http://127.0.0.1:<port>`를 출력한다. claw에는 `ANTHROPIC_API_KEY=<아무 값>`과 `ANTHROPIC_BASE_URL=<그 주소>`를 준다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 대본 실행 예: `claw --model sonnet --permission-mode read-only --allowedTools read_file,grep_search prompt "PARITY_SCENARIO:multi_tool_turn_roundtrip ..."`, 승인은 `printf "y\n" | claw ... --permission-mode workspace-write --allowedTools bash prompt "PARITY_SCENARIO:bash_permission_prompt_approved"`. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 하네스: `./scripts/run_mock_parity_harness.sh`(= `cargo test -p rusty-claude-cli --test mock_parity_harness -- --nocapture`, `MOCK_PARITY_REPORT_PATH`로 보고서 JSON), `python3 -I scripts/run_mock_parity_diff.py`(`--no-run`이면 실행 없이 매핑만). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Observed results

- 키 없이: `claw status`(기본 모델 `anthropic/claude-opus-4-7`, `workspace-write`, 지침 파일 3개), `claw doctor`(OK 10·Warnings 3: 인증 키 없음, upstream 없음·신뢰 목록 밖, 샌드박스 비활성), `claw acp`·`claw acp serve`(exit 2), `claw login`(`removed_subcommand`, exit 1). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 시나리오 표시 없는 `claw --model sonnet prompt "say hello"`는 목 서버가 응답 없이 연결을 닫아 `api failed after 9 attempts`로 7분 47초 뒤 실패했다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- multi_tool 대본은 시험용 `fixture.txt`에서 실제로 센 "3 occurrences"로 끝났다(하네스 임시 폴더에서는 같은 대본이 "2 occurrences"). 대본은 흐름만 정하고 도구 실행은 진짜다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- write_file은 `workspace-write`에서 `generated/output.txt`를 만들고, `read-only`에서는 "requires workspace-write permission; current mode is read-only"로 묻지 않고 거절했다(파일 없음). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- bash: `danger-full-access`는 바로 실행, `workspace-write`는 승인 창(Tool, Current mode, Required mode, Reason, Input 표시). `y` 실행, `n` 거절, 입력 없음(`< /dev/null`)도 거절. 세 경우 모두 exit 0. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 요청 기록 서버로 본 평범한 요청: `count_tokens` 다음 `/v1/messages`, 모델 `claude-sonnet-4-6`, `max_tokens` 64000, 스트리밍, 도구 57개(20,253바이트), 시스템 프롬프트 3,470자, 본문 22,715바이트, User-Agent `claude-code/0.1.17`, `anthropic-beta: claude-code-20250219,prompt-caching-scope-2026-01-05`. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 설정 우선순위: 사용자 `~/.claw/settings.json` → 프로젝트 `.claw.json` → 로컬 `.claw/settings.local.json` → `--model` 플래그 순으로 뒤가 이겼다. 프로젝트 `.claw/settings.json`의 훅은 "project-hook trust approval is not supported" 경고와 함께 무시됐다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Mock parity harness

- `detect_scenario`는 메시지를 뒤에서부터 훑어 마지막 사용자 글 블록에서 `PARITY_SCENARIO:` 접두사 낱말을 찾는다. 없으면 `handle_connection`이 `missing parity scenario` 오류로 응답 없이 연결을 닫는다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 단계 판단은 상태 없이 한다: `latest_tool_result`가 대화에서 `tool_result`를 못 찾으면 SSE `tool_use`, 찾으면 그 내용으로 마지막 답을 스트리밍한다. 서버는 대본·경로별 받은 횟수를 세지만 그 숫자를 쓰는 대본은 `context_window_retry`뿐이다(첫 요청을 재시도 대상이 아닌 HTTP 400 "context_window exceeded"로 거절, `count_tokens`는 따로 셈). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 하네스 테스트 `clean_env_cli_reaches_mock_anthropic_service_across_scripted_parity_scenarios`: 시나리오마다 임시 작업 폴더와 준비 파일, `env_clear()`·`ANTHROPIC_API_KEY=test-parity-key`·`CLAW_CONFIG_HOME`·가짜 HOME, `--output-format json` 결과 검사. `/v1/messages`만 골라 21개·전부 스트리밍·시나리오 순서까지 확인한다. 매니페스트(`mock_parity_scenarios.json`)와 테스트 목록이 같아야 한다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 시나리오 12개: streaming_text, read_file_roundtrip, grep_chunk_assembly, write_file_allowed, write_file_denied, multi_tool_turn_roundtrip, bash_stdout_roundtrip, bash_permission_prompt_approved, bash_permission_prompt_denied, plugin_tool_roundtrip, auto_compact_triggered, token_cost_reporting. 모두 PASS. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- `auto_compact_triggered`는 결과 JSON에 `auto_compaction` 키가 있는지만 본다(null이어도 통과). 실제 압축 동작은 runtime 단위 테스트가 맡는다고 주석에 있다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- (아이디어) 프런트엔드 채팅 UI에 옮기기: `/v1/messages`나 `/v1/chat/completions`를 흉내 내는 대본 서버가 마지막 사용자 메시지의 표시로 스트리밍·도구 호출·오류(429, 400, 연결 끊김)를 고르고, Playwright E2E에서 모델 주소 환경변수만 바꾼다. 프런트엔드 앱에 직접 해 보지는 않았다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Exhibit and provenance

- `PHILOSOPHY.md`(문서 기준): 사람은 Discord 채널에 방향만 남기고, OmX(oh-my-codex, 작업 절차), clawhip(커밋·tmux·이슈·PR·에이전트 상태를 지켜보는 알림 라우터), OmO(oh-my-openagent, Architect·Executor·Reviewer 조율)가 계획부터 push까지 맡는다고 설명한다. 세 도구는 실행하지 않았다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 레포에 남은 흔적: `.omx/ultragoal/goals.json` 목표 13개(완료 12), `ledger.jsonl` 25줄(2026-05-14~25, 첫 줄 "279 goal(s) created"로 13개와 안 맞음), `.omx/cc2/board.md`(ROADMAP 제목 127개·할 일 542개를 732칸 보드로), `prd.json` 사용자 스토리 24개, `progress.txt` "Ralph Iteration Summary", `.claude/sessions/` 12개·`.port_sessions/` 4개(`.gitignore` 규칙보다 먼저 올라감). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- main 커밋 1,905개(merge 260): 월별 3월 152(전부 31일), 4월 843, 5월 525, 6월 175, 7~9월 12·23·15, 10월 113, 11월 39, 12월 8(9일까지). 작성자 YeonGyu-Kim 564, Yeachan-Heo 535, bellman 341(+Bellman 130), Jobdori 117, clawdbot 52. 에이전트 이름 `Co-authored-by` 200개(10.5%: Gajae Code 100, OmX 37, clawdbot 11 등), `omx(team)`·auto-checkpoint 141개. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 최근 PR 300개(2026-05-06~12-08): 머지 183개, 머지까지 중앙값 0.38시간, 머지한 계정 Yeachan-Heo 111·code-yeongyu 69. 핵심 관리자 밖 계정 89개가 연 PR 147개 중 78개 머지. "docs: document ○○ OpenAI-compatible gateway setup" 꼴 PR 20개(작성자 19명, 19개 머지), 11월 이후 merge 아닌 커밋 43개 중 15개가 이런 문서다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- GitHub 스타 194,640, 포크 106,807, MIT(2026-12-09). README의 커뮤니티 연동 목록에 [[deja-vu]](`~/.claw/sessions/`를 읽음)가 있다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Limits and gotchas

- 구독 로그인 없음: `claw login`은 `removed_subcommand`, 키(`ANTHROPIC_API_KEY`·`ANTHROPIC_AUTH_TOKEN`·OpenAI 호환 키)만 쓴다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- crates.io `claw-code` 크레이트는 이 저장소의 claw가 아니다: README에 따르면 `claw-code-deprecated.exe`를 깔고 "claw-code has been renamed to agent-code"만 출력한다. `claw doctor`도 Install source 항목에서 경고한다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 목 서버는 대본에 없는 요청에 응답하지 않아 클라이언트가 재시도로 7분 47초를 보냈다(즉시 400을 돌려주는 편이 시험 도구로 낫다는 것은 의견). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 도구 승인 거절·입력 없음도 exit 0이고 `claw acp serve`는 README(exit 0)와 달리 exit 2다. 종료 코드로 실행 여부·지원 여부를 판단하면 틀린다([[cautions-low-2]] 518번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Security and privacy

- 스킬 찾기가 작업 폴더의 모든 상위 폴더를 거슬러 올라간다: 홈 아래 시험 저장소에서 `claw skills`(쓸 수 있는 스킬 56개, JSON 항목 122개) 중 번들 2개 말고 120개가 진짜 홈의 `~/.agents/skills`(46)·`~/.claude/skills`(45)·`~/.codex/skills`(29)에서 왔다. 가짜 HOME은 사용자 홈 자리만 바꾼다([[cautions-medium-2]] 253번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 첫 실행 때 번들 플러그인 `example-bundled`·`sample-hooks`가 `hooks/pre.sh`·`hooks/post.sh`와 함께 `~/.claw/plugins/installed`에 묻지 않고 깔리고, 캐시는 `~/.claude/cache/prompt-cache/<세션>/`에 쓴다(가짜 HOME에서 봄, [[cautions-medium-2]] 254번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- macOS에서 샌드박스는 `Enabled true`·`Active false`·`Supported false`, "namespace isolation unavailable (requires Linux with `unshare`)"다. Filesystem mode workspace-only라고 나와도 프로세스 격리는 없다([[cautions-low-2]] 516번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- API 요청의 User-Agent가 `claude-code/0.1.17`, beta 헤더가 `claude-code-20250219`라 게이트웨이·프록시 로그에서 Claude Code 요청처럼 보인다([[cautions-low-2]] 517번). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 세션 대화가 프로젝트 안 `.claw/sessions`에 쌓이니 저장소 `.gitignore`에 넣어야 한다. [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Use cases

- LLM 기능 E2E 테스트에 대본 서버 두기(하네스는 직접 돌림, 프런트엔드 앱 적용은 아이디어). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 에이전트 권한 흐름 시연: 키 없이 목 서버로 bash 승인·거절·입력 없음을 재현(해 봄). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 에이전트가 보내는 요청 들여다보기: 기록 서버로 `ANTHROPIC_BASE_URL`을 돌려 도구 정의 크기·시스템 프롬프트·헤더 확인(해 봄). [source: 2026-12-09-claw-code | as-of: 2026-12-09]
- 에이전트가 운영한 저장소 사례 읽기: `.omx/`, `prd.json`, 공동 작성자 표시(파일만 읽음, OmX·clawhip은 실행 안 함). [source: 2026-12-09-claw-code | as-of: 2026-12-09]

## Related

- [[claude-code]] — 겉모양이 닮은 원래 호스트 에이전트. 설정 폴더·권한 모드·세션 위치·로그인 비교.
- [[codex]] — claw가 스킬을 찾는 `~/.codex/skills`의 주인. 다른 호스트 에이전트.
- [[msw]] — 같은 "요청을 보고 응답을 고르는 가짜 서버" 패턴의 프런트엔드판.
- [[deja-vu]] — README 커뮤니티 연동 목록에 있는 세션 메모리 도구(`~/.claw/sessions/`).
- [[harness2]] — 에이전트 하네스를 다루는 다른 접근(하네스를 정답 없이 최적화). claw-code의 하네스는 시험용 목 서버.
- [[ecc]] — Claude Code 쪽 하네스·훅 묶음. claw는 프로젝트 훅을 무시한다.
- [[agent-skills]] — 상위 폴더 스킬 탐색과 다른 에이전트용 스킬이 섞이는 문제.
- [[cautions-medium-2]], [[cautions-low-2]] — 253~255번, 516~518번.
