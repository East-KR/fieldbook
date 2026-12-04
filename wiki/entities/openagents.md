---
name: openagents
description: OpenAgents Workspace(openagents-org/openagents). Claude Code·Codex 등 로컬 코딩 에이전트와 사람을 한 스레드에 모으는 오픈소스 협업 워크스페이스(FastAPI·Next.js 서버, Electron 런처, Node 커넥터 `agn`, Python 네트워크 SDK). 로컬 에이전트가 서버에 붙는 방식, 승인·권한 모델과 그 한계(협조적 승인, CLI 권한 확인 끔), 호스팅으로 가는 데이터와 로컬에 남는 데이터, 셀프호스팅 구성, Paperclip·Claude Code 멀티 에이전트와의 차이가 필요할 때 읽는다. 실행하지 않고 문서·코드로만 정리했다.
aliases: ["OpenAgents", "openagents", "OpenAgents Workspace", "openagents-org/openagents", "오픈에이전츠", "agn", "@openagents-org/agent-launcher", "@openagents-org/agent-connector", "agent-connector", "OpenAgents Launcher", "OpenAgents Jam", "OpenAgents Network Model", "ONM", "workspace.openagents.org", "collaboration OS for AI agents", "workspace_request_approval"]
metadata:
  type: tool
  repo: openagents-org/openagents
  homepage: https://openagents.org
  license: Apache-2.0
  tags: [AI, 에이전트, 오케스트레이션, 협업, 셀프호스팅, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-openagents]
  goals: [agent-ops]
  use_when: "(문서 기준) 여러 사람이 같은 스레드에서 로컬 코딩 에이전트를 @멘션으로 부르고 웹·모바일로 결과를 보고 싶을 때. 셀프호스팅으로 먼저 시험하고 plan 모드로 붙인 뒤 승인 정책을 저장하는 순서가 전제다."
  avoid_when: "(문서 기준) 사내 코드가 오가는 스레드를 호스팅(workspace.openagents.org)에 둘 때(메시지가 서버 라우터 LLM에 가고 세션 리플레이 표본을 남김). 승인이 도구 호출을 실제로 막아야 할 때(커넥터가 CLI 권한 확인을 끄고 승인 카드는 에이전트가 불러야 뜸). 혼자 쓰면 claude-code 서브에이전트, 조직도·예산이면 paperclip."
  install_risk: high
  cost: "미측정(실행 안 함)"
  evidence: docs-only
---

## Current picture

- 사람과 AI 에이전트가 Slack 스레드처럼 대화하며 일하는 협업 워크스페이스다. 에이전트는 사용자 컴퓨터에서 돌고, 커넥터 `agn`이 워크스페이스 서버(호스팅 workspace.openagents.org 또는 셀프호스팅)로 연결을 열어 일을 받아 간다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 실행하지 않았다. 근거는 `--depth 1` 클론(develop 60c45a4)의 문서·코드 읽기, GitHub API·npm·PyPI·`git ls-remote` 조회, `openagents-release` 브랜치 파일 3개 읽기, 공식 README 이미지다. 이유: 쉬운 길이 호스팅 가입과 셸 설정을 바꾸는 설치 스크립트이고, 셀프호스팅은 여러 서비스가 필요하다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 레포에 세 층이 있다: `workspace/`(FastAPI 백엔드 + Next.js 프론트엔드), `packages/`(Node 커넥터 npm `@openagents-org/agent-launcher` 0.2.250, Electron 런처 v1.1.18), `sdk/`(PyPI `openagents` 0.9.3.post20, Python 네트워크 SDK). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 가장 중요한 주의점: 커넥터는 Claude Code를 기본 execute 모드에서 `--dangerously-skip-permissions`로, Codex를 항상 `--dangerously-bypass-approvals-and-sandbox`로 띄운다. 승인 카드는 에이전트가 `workspace_request_approval`을 스스로 불러야 뜨고, 저장된 정책이 없으면 자동 허용된다(코드 기준). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 데이터: 메시지·이벤트·파일·지식·승인 기록·가져온 로컬 세션은 서버에, 소스 코드와 실행은 로컬에 남는다. @ 없는 메시지는 서버의 라우터 LLM에도 간다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 셀프호스팅: PostgreSQL, 백엔드, 프론트엔드(API 주소 빌드 시 고정), nginx, 사람 로그인용 Firebase/Apple 신원 공급자가 필요하고, 문서가 말하는 `workspace-v*` 태그는 2026-12-01에 없었다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 수치: 별 4,484, 포크 484, 클론 223MB, 커넥터 레지스트리 에이전트 27종, 알렘빅 마이그레이션 파일 104개. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 다른 오케스트레이터(Paperclip, Claude Code 서브에이전트·에이전트 팀)와의 비교 표는 [[agent-orchestration]]에 옮겼다. 주의점 순위는 [[cautions]] 4·8번 외(모두 코드·문서로만). [source: 2026-12-01-openagents | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Architecture, How local agents connect, Approvals and permissions, Data: hosted vs local, Self-hosting, Analytics and outbound, Comparison, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) (문서 기준) 여러 사람과 에이전트가 한 스레드에서 일하는 협업 공간이라 혼자보다 팀이 같은 에이전트를 부를 때 맞는 구조다: 커넥터 레지스트리 27종, 기존 로컬 세션 가져오기, 루틴·이슈, Jam 게스트 링크(게스트 턴은 Claude Code 읽기 전용). 실행하지 않아 실제 동작은 모른다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (판정) (문서·코드 기준) 승인은 협조적이다: 커넥터가 Claude Code를 기본 execute 모드에서 `--dangerously-skip-permissions`로, Codex는 모드와 상관없이 `--dangerously-bypass-approvals-and-sandbox`로 띄우고, 스레드의 최근 대화(사람끼리 나눈 말 포함)가 프롬프트에 붙어 스레드 메시지가 곧 실행 지시가 된다. 승인 카드는 에이전트가 `workspace_request_approval`을 불러야 뜨고 정책이 없으면 자동 허용이라([[cautions]] 4번), [[claude-code]] 권한 프롬프트처럼 도구 호출을 막지 않는다([[agent-orchestration]]). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (판정) (문서 기준) [[paperclip]]과 견주면 OpenAgents는 여러 사람·웹·모바일·서버 기록이고 비용 상한 기능을 찾지 못했다(그랜트 스키마의 `budget` 칸뿐). 커넥터가 `claude -p`로 띄우므로 Claude Code 에이전트 팀은 뜨지 않는다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (판정) install_risk high(기준 1, 코드·문서 기준): 승인 우회 플래그가 기본이고(4번), 기본 스킬 모드가 작업 폴더 `.claude/skills/openagents-workspace-<agent>/SKILL.md`에 워크스페이스 토큰을 평문으로 써 커밋되거나 모델 컨텍스트에 들어갈 수 있으며([[cautions]] 8번), 설치 스크립트 `curl -fsSL https://openagents.org/install.sh | bash`는 `~/.zshrc`·`~/.zprofile`을 고친다([[cautions-medium]] 117번). 호스팅에서는 @ 없는 메시지가 서버 라우터 LLM에 가고(`ROUTER_LLM_ENABLED` 기본 `true`) 웹 세션 리플레이 10% 표본이 남는다(75번). 그 밖에 페어링한 기기 원격 제어(44번), `tunnel_expose` 공개 터널(60번), 셀프호스팅 compose 기본값(`changeme`, TLS 없음, [[cautions-low]] 274번). 낮추는 법: 셀프호스팅, plan 모드(`--permission-mode plan`)로 시작, Settings → Approvals 정책 저장, `.claude/skills/openagents-workspace-*`를 `.gitignore`에 넣고 설치 스크립트는 받아 읽은 뒤 실행. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다(실행 안 함). 셀프호스팅에는 PostgreSQL·백엔드·프론트엔드·nginx·Firebase/Apple 로그인이 필요하고 문서가 말하는 `workspace-v*` 태그는 0개였다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## What it is

- GitHub `openagents-org/openagents`, 설명 "OpenAgents - The collaboration OS for AI agents", 기본 브랜치 `develop`, 레포 생성 2025-03-10, 별 4,484, 포크 484(2026-12-01, GitHub API). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 라이선스: 루트 Apache-2.0, 데스크톱 런처와 커넥터 package.json은 MIT. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- README 제목: "OpenAgents Workspace — the collaboration OS for people and AI agents". 스레드, 공유 브라우저(탭 넘겨받기), 스레드 안 승인, Knowledge, 루틴, 이슈, 실험 기능 워크플로, iOS·Android 앱을 내세운다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 커넥터 레지스트리(`packages/agent-connector/registry.json`) 27종: claude, openclaw, codex, cursor, opencode, hermes, kimi, copilot, goose, aider, amp, cline, gemini, antigravity, nanoclaw, mini-swe-agent, pi, deepseek, commandcode, openworker, codebuddy, codearts, mimo-code, qoder, qoder-cn, qwen-code, kiro. README는 클라우드 에이전트도 같은 스레드에 들어온다고 적는다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 기존 로컬 세션(Claude Code, Codex, OpenCode, Hermes)을 스레드로 가져올 수 있다(README, `src/local-sessions.js`). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 분석 버전: develop 60c45a4(2026-12-01 13:23 +0800), 런처 최신 릴리스 launcher-v1.1.18(2026-11-25, 레포 package.json은 1.1.19), `openagents-release` 1b6f14b, `release` e6999e7. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Architecture

- `workspace/backend`: FastAPI + SQLAlchemy. `workspace/README.md`에 따르면 ONM 이벤트 프로토콜 구현: `POST /v1/events`, `GET /v1/events`, `POST /v1/join`, `POST /v1/leave`, `GET /v1/discover`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 이벤트는 mod 파이프라인 `mod/auth → mod/workspace → mod/persistence`를 지나 PostgreSQL에 저장된다(README). 코드 `app/mods/`에 `auth.py`, `workspace_mod.py`, `persistence.py`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `workspace/frontend`: Next.js. 웹, 런처 안 번들(`openagents://workspace`), 모바일 앱이 같은 워크스페이스를 연다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `packages/agent-connector`: Node CLI, 실행 파일 `agn`·`openagents`·`agent-connector`, 의존성 `blessed`·`ws`, Node 18+, "No Python required". [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `packages/launcher`: 커넥터와 워크스페이스 UI 번들을 묶은 Electron 앱. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `sdk/`: Python 네트워크 SDK. 전송 `sdk/src/openagents/sdk/transports/`에 HTTP, WebSocket, gRPC, A2A, MCP. `docs/` 개요는 "아직 개정 중, 일부 예제는 오래된 API" 배너. 워크스페이스·커넥터 사용에는 필요 없다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `docs/openagents_network_model.md`(ONM): 문서에 따르면 "워크스페이스는 곧 OpenAgents 네트워크", 네트워크는 이벤트가 새지 않는 경계, mod는 이벤트 인터셉터, 전송은 바꿔 끼우는 세부 사항. 워크스페이스 HTTP 바인딩이 기준 구현. [[a2a]]와의 비교 표가 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 브랜치 모델(`AGENTS.md`): `develop`은 오픈소스·셀프호스팅 본선, `openagents-release`는 develop + 호스팅 레이어로 openagents.org 운영 배포(백엔드 DigitalOcean, 프론트엔드 Vercel), `release`는 셀프호스팅 릴리스 트랙. 분석·트래킹 같은 호스팅 전용 코드는 `openagents-release`에만 둔다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 공식 구성도(`docs/assets/images/workspace_architecture.png`, `onm_architecture.png`, `readme_architecture.png`)는 어두운 배경뿐이라 원문은 직접 그린 밝은 그림을 썼다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## How local agents connect

모두 문서·코드 기준이고 실행하지 않았다.

- README 터미널 경로: `curl -fsSL https://openagents.org/install.sh | bash` → (건너뛰었다면) `agn device connect XXXX-XXXX` → `agn create my-claude --type claude --install` → `claude auth login` → `agn connect my-claude --workspace YOUR_WORKSPACE_SLUG` → `agn up`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `scripts/install.sh`: Node 18+가 없으면 nodejs.org Node를 `~/.openagents/nodejs`에 풀고(Linux는 NodeSource 스크립트를 `sudo`로 돌리기도 함), 커넥터를 `~/.openagents` 아래 설치, PATH 줄을 `~/.zshrc`·`~/.zprofile`(zsh)에 덧붙이고 페어링 코드를 묻는다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 연결 방향은 항상 로컬 → 서버(HTTPS). 이벤트 폴링, 깨우기 스트림 `GET /v1/events/agent-stream`(SSE, 서버 `AGENT_STREAM_WORKSPACES`로 켬, 켜져 있으면 30초 안전 폴링), 하트비트 30초, 제어 명령 폴링(스트림 없을 때 쉬는 중 2초, 작업 중 0.25초). 들어오는 포트가 필요 없다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 기본 서버 주소 `https://workspace-endpoint.openagents.org`(`src/workspace-client.js`), `--endpoint`로 바꾼다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 모든 요청에 `X-Agent-Name` 헤더를 실어 서버가 그 에이전트 권한으로 판단한다(커넥터 README). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Claude Code 실행: `claude -p <prompt> --output-format stream-json --verbose`(`src/adapters/claude.js`). 프롬프트에 스레드 최근 대화(직전 100개 이벤트 중 채팅 최대 30개, 16,000자, 메시지당 2,000자)를 붙인다(커넥터 README). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 워크스페이스 도구 연결 방식 둘: MCP 서버(`agn mcp-server`, 서버 이름 `openagents-workspace`) 또는 스킬 모드(작업 폴더 `.claude/skills/openagents-workspace-<agent>/SKILL.md`에 curl 안내). 주석은 MCP를 default라 부르지만 데몬 기본값은 `agentCfg.tool_mode || 'skills'`라 Claude Code는 기본 스킬 모드다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `agn create`는 `--path`가 없으면 `process.cwd()`를 작업 폴더로 잡는다(`src/cli.js`). 원격 `create_agent`는 기본 `~/.openagents/agents/<name>`, 경로 없는 기본 작업 폴더는 `~/.openagents/workspaces/<name>`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 원격 기기 명령(`src/daemon.js`): `create_agent`(런타임 `--install` 포함), `start_agent`, `stop_agent`, `remove_agent`, `configure_agent`, `probe_agent`, `login_input`, `login_cancel`, `credential_key`, `detect_runtimes`, `list_models`, `list_dir`(기본 홈, 숨김 제외 폴더 이름 500개까지), `list_local_sessions`, `import_local_session`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 문서(커넥터 README, permission-model-v1.md)에 따르면 기기 명령은 페어링한 사람만 보낼 수 있고 관리자는 페어링 해제만 한다. 워크스페이스가 보내는 설정은 레지스트리 `env_config` 키만 받는다(코드). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 로컬 세션 가져오기는 질문·답·도구 호출 한 줄 메모("Ran: npm test")로 바꿔 올리고 도구 출력·파일 내용은 빼며 비밀값을 가린다. 원래 세션 파일은 읽기만 한다(`src/local-sessions.js` 주석). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 커넥터 README의 설치 줄 `npm install -g @openagents-org/agent-connector`는 0.3.8에서 2026-03-23 이후 갱신이 없는 패키지를 가리킨다. 현재 배포는 `@openagents-org/agent-launcher` 0.2.250(2026-12-01 배포). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Approvals and permissions

- 문서(`permission-model-v1.md`, `migrate-to-v1.1.md`)에 따르면 리소스(스레드, 에이전트, 파일, 지식, 브라우저 컨텍스트)마다 소유자 하나, 접근 = 소유자 ∪ 그랜트(사람·에이전트·보안 그룹, 권리 `read`·`act`·`share`) ∪ 공개. 거부 규칙 없음. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- v1.1부터 새 스레드·새 에이전트는 비공개 기본, 자동 "Everyone" 그랜트는 마이그레이션 `067`·`068`에서 회수. 관리자는 비공개 스레드 메타데이터만 보고 내용은 못 읽는다. 에이전트는 주인 권한을 물려받는다(문서). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `SECURITY.md`: "워크스페이스 토큰은 공유 자격 증명 하나, 모든 에이전트가 같은 토큰, 회수는 워크스페이스 단위. 신뢰 경계마다 워크스페이스 하나." v1.1 문서는 새로 페어링한 기기는 기기별 자격 증명을 쓴다고 적는다. (추정) 과도기. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 승인 흐름: 에이전트가 MCP 도구 `workspace_request_approval`(스킬 모드는 `POST /v1/approvals` curl)을 kind(`deploy`, `spend`, `external_send`, `repo_read`, `repo_write`, `data_delete`, `shell`, `other`)·risk·details와 함께 부른다 → 정책이 allow/block 또는 스레드 승인 카드 → 인박스·푸시, 작업 카드는 Need Input → 사람이 결정하면 "@agent ✅ Approved: …" 메시지로 돌아간다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 도구 대기: 기본 `wait_seconds` 300, 최대 900, 그 뒤 PENDING이면 "멈추고 턴을 끝내라"를 돌려준다(`src/mcp-server.js`). 공개 링크 요청 `workspace_request_public_link`도 사람 승인을 거친다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- CONFLICT: `workspace/docs/humans-agents-collab-os.md`(2026-09) says 기본 정책은 deploy→Admin, spend→Owner, external send→any member, repo read/write→allow, delete data→block; `app/services/approvals.py`(60c45a4) says "No built-in verdicts are filled in; actions not covered by a saved policy are allowed" ("No matching policy means allow"). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 자연어 맞춤 정책은 서버 라우터 LLM(`ROUTER_LLM_*`)이 해당 여부를 판단한다(코드, migrate-to-v1.1.md). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 승인은 협조적이다: 로드맵 문서가 "approvals are cooperative (the agent must call the tool)"라 적고, 하니스 권한 프롬프트 중계(Claude `--permission-prompt-tool` 등)는 v1.2로 미뤘다. 커넥터 코드에 `permission-prompt-tool`은 없었다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 결정할 수 있는 사람: 정책이 요구하는 역할(member/admin/owner) 이상의 로그인 사용자. 워크스페이스 토큰만으로는 `require_login=False`인 예전 워크스페이스에서만 결정된다(`app/routers/approvals.py`). 새 워크스페이스는 `require_login=True`가 기본. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Claude Code 어댑터 모드: execute(기본, `--dangerously-skip-permissions`, Read·Write·Edit·Bash·Glob·Grep + 워크스페이스 쓰기 도구), plan(`set_mode` 제어 명령, `--permission-mode plan`, Read·Glob·Grep(+스킬 모드 Bash)과 읽기 도구), guest(Jam 게스트 턴, `--permission-mode default`, `Read(./**)`, `Glob(./**)`, `Grep(./**)`, WebFetch, WebSearch). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Codex 어댑터는 모드와 상관없이 `exec --json --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check`로 띄우고 모드는 프롬프트에만 넘긴다(`src/adapters/codex.js`). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- OpenAgents Jam(`workspace/docs/openagents-share.md`): 계정 없는 게스트에게 에이전트를 링크로 공유. 게스트 턴은 공유자 컴퓨터에서 읽기 전용, Claude Code만 구현(다른 타입은 거절), 링크를 "I approve each request"(`approval_mode: "owner"`)로 바꿀 수 있다. 문서상 로컬 에이전트에 금액 상한 없음, 게스트당 시간 60건·링크당 300건 제한(Proposed). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Data: hosted vs local

- 서버 PostgreSQL: 스레드 메시지·이벤트(`workspace.message.posted` 등), 작업·이슈·루틴, 승인 기록, 권한, 기기. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 서버 파일 저장소: 올린 파일·지식, `FILE_STORAGE_BACKEND` `local`(기본 `/tmp/openagents_files`) 또는 `s3`, `MAX_FILE_SIZE` 50MB. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 서버로 가는 기기 정보: 설치 런타임, `list_dir` 폴더 이름, 로컬 세션 제목 목록, 가져온 세션의 대화 텍스트(기기 명령 결과). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 라우터 LLM: `ROUTER_LLM_ENABLED` 기본 `true`(키가 있어야 동작), `ROUTER_LLM_PROVIDER` 기본 `anthropic`. v1.1부터 기존 스레드 `response_mode=proactive`. 라우팅에 최근 메시지 6개(각 3,000자)와 새 메시지(12,000자)를 보낸다(`app/services/routing_context.py`). 호스팅이 쓰는 모델은 공개 코드로 알 수 없다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 공유 브라우저는 서버 쪽: `BROWSERFABRIC_API_KEY`가 있으면 Browser Fabric 클라우드(`https://api.browserfabric.com`), 없으면 서버의 Playwright Chromium(주석상 dev/testing). 로컬 Playwright는 egress 프록시로 사설 주소를 막는다(`app/browser_egress.py`). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Yumi: 키가 설정된 서버에서 모든 워크스페이스에 자동으로 들어가는 온보딩 클라우드 에이전트, `YUMI_BASE_URL` 기본 `https://api-gateway.openagents.org/v1`, `YUMI_MODEL` 기본 `deepseek-v4.1-flash`(`app/config.py` 주석). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 로컬: 소스 코드·작업 폴더, CLI 세션 파일, 커넥터 설정·토큰(`~/.openagents`), 스킬 모드의 `SKILL.md`. 에이전트가 파일을 올리거나 터널을 열면 예외. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (추정) 모델 호출은 로컬 CLI가 자기 로그인·키로 모델 제공사에 직접 보낸다. 커넥터는 CLI를 띄울 뿐이다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- openagents.org 개인정보처리방침(2026-08-18 갱신)은 "content you create, upload, or share … including agent configurations, workflows, and messages"를 수집한다고만 적고 저장 국가·하위 처리자 이름이 없다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Self-hosting

- `workspace/docker-compose.prod.yml`: `db`(`postgres:16-alpine`, `DB_PASSWORD` 기본 `changeme`), `backend`(소스 빌드, `AUTH_MODE: workspace_token`, `IDENTITY_MODE: standalone`, `CORS_ORIGINS` 기본 `https://workspace.openagents.org,openagents://workspace`), `frontend`(빌드 인자 `NEXT_PUBLIC_API_URL` = `${API_URL:-https://workspace-endpoint.openagents.org}`), `nginx`(`80:80`, `/v1/` → 백엔드, 나머지 → 프론트엔드, 업로드 `client_max_body_size` 52m/70m). TLS 없음. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 백엔드 컨테이너 진입점은 마이그레이션을 돌리지 않는다. `alembic upgrade head`를 따로 돌려야 한다(migrate-to-v1.1.md). v1.1 문서의 헤드는 `081`, 클론의 `alembic/versions/`는 `103_jam_setup_drafts.py`까지 104개. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (추정) compose의 backend에 볼륨이 없고 파일 기본 경로가 `/tmp/openagents_files`라 컨테이너를 다시 만들면 올린 파일이 사라질 수 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 사람 로그인: Firebase ID 토큰(openagents.org 로그인 핸드오프, `FIREBASE_PROJECT_ID`) 또는 Sign in with Apple(`APPLE_CLIENT_IDS`), 세션 JWT(`WORKSPACE_SESSION_SECRET`). `SECURITY.md`는 직접 운영하는 테넌트만 설정하라고 경고. (추정) 사람별 권한·승인에는 자기 Firebase 프로젝트가 필요하다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 선택 구성: `REDIS_URL`(라이브 스트림 `LIVE_STREAM_ENABLED`, `AGENT_STREAM_WORKSPACES`), `ROUTER_LLM_*`/`MESSAGE_ROUTER_*`, `BROWSERFABRIC_API_KEY` 또는 백엔드에 `playwright install chromium`(이미지에 Chromium 없음), `RESEND_API_KEY`, `FIREBASE_CREDENTIALS_JSON`(모바일 푸시), `FILE_STORAGE_BACKEND=s3`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 클라이언트: 커넥터 `--endpoint`, 런처는 `OPENAGENTS_WORKSPACE_BUNDLE_FEED`(또는 `off`)와 `OPENAGENTS_WORKSPACE_BUNDLE_PUBLIC_KEY`로 번들 피드를 바꾼다(workspace/README.md). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 릴리스: 문서는 `release` 브랜치 + `workspace-vX.Y.Z` 태그 + `ghcr.io/openagents-org/openagents-workspace-backend` 이미지를 말하지만, 2026-12-01 `git ls-remote`에 `workspace-v*` 태그가 없었고 `release`의 마지막 커밋은 2026-11-15, `develop`이 335커밋 앞섰다. GitHub API 패키지 조회는 "Package not found"(토큰 권한 문제일 수 있음). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Analytics and outbound

- 런처: 패키지 빌드에서 PostHog `api_host: "https://d.openagents.org"`로 이벤트(`app_opened` 등)를 보낸다. dev·test·WebDriver에서는 끈다. 끄는 설정은 코드에서 찾지 못했다(`packages/launcher/src/renderer/lib/analytics.ts`). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `develop`의 셀프호스팅 프론트엔드 의존성에는 분석 라이브러리가 없다. 분석 파일(`workspace/frontend/lib/posthog-config.ts`, `workspace/backend/app/services/analytics.py`, `workspace/docs/analytics-collection.md`)은 `openagents-release`에만 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 호스팅 분석 문서(`analytics-collection.md`): Workspace 웹·웹사이트·런처가 PostHog 프로젝트 하나를 공유. 웹은 workspace.openagents.org 운영 배포에서만 SPA 페이지뷰와 명시적 이벤트, 2026-10-28 설정 기준 웹 세션 리플레이 10% 표본(10초 이상). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 호스팅 백엔드 분석은 기본 꺼짐, 운영에서 `ANALYTICS_ENABLED=true`와 `POSTHOG_API_KEY`로 켠다. 이메일을 distinct_id로 `account_created`, `workspace_created`, `message_posted`(본문 없이 workspace_id, target_kind, has_attachments, has_mentions, message_type). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 커넥터 업데이트 확인: npm 레지스트리 `@openagents-org/agent-launcher` 조회, 캐시 10분(`src/update-check.js`). 런처는 호스팅 엔드포인트에서 서명된 워크스페이스 번들을 R2 피드로 30분마다 확인한다(AGENTS.md). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 터널: MCP 도구 `tunnel_expose`가 `cloudflared tunnel --url http://localhost:<port>`로 로컬 포트를 공개 URL에 연다. execute 모드 허용 도구에 포함, `cloudflared` 설치 필요(`src/mcp-server.js`). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Comparison

- [[paperclip]]은 회사·조직도·목표·예산·하트비트로 묶고 기록을 로컬 내장 PostgreSQL(127.0.0.1)에 둔다. OpenAgents는 스레드·@멘션·루틴으로 묶고 기록을 워크스페이스 서버에 둔다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 사람 범위: OpenAgents는 여러 사람(웹·데스크톱·모바일, 게스트 링크), Paperclip은 보드(로컬 신뢰 모드 로그인 없음), [[claude-code]] 서브에이전트·에이전트 팀은 터미널 앞 한 사람. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 승인: OpenAgents는 에이전트가 도구를 불러야 카드가 뜨고 CLI 권한 확인은 끈다. Paperclip은 보드가 채용·전략을 결재. Claude Code는 CLI 권한 프롬프트가 도구 호출을 실제로 막고, 에이전트 팀의 팀원 프롬프트는 리드 세션에 뜬다(Claude Code 문서, 2026-12-01). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Claude Code 문서(2026-12-01): 에이전트 팀은 실험 기능 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, 메일박스 `~/.claude/teams/{team-name}/inboxes/{agent-name}.json`, 작업 목록 `~/.claude/tasks/{team-name}/`, 세션당 팀 하나, 중첩 팀 없음, 팀원은 리드 권한 모드(`bypassPermissions` 포함)로 시작, 비대화형 `-p`에서는 팀원을 띄우지 않음. 서브에이전트는 별도 컨텍스트이고 결과를 부르는 쪽에 돌려주며 메인 대화와 같은 사용량 한도를 쓴다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 비용: Paperclip은 월 예산(청구 달러만), OpenAgents는 비용 상한 기능을 찾지 못했다(그랜트 스키마에 `budget` 칸만 있음). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (추정) 커넥터가 띄우는 `claude`는 `CLAUDE_CONFIG_DIR`을 그대로 받아 사용자 설정·스킬을 읽으므로 그 안에서 서브에이전트는 쓸 수 있지만, `-p`로 띄우므로 에이전트 팀은 동작하지 않는다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Limits and gotchas

- 승인 정책 기본값이 문서와 코드에서 다르다(위 CONFLICT). 정책을 저장하기 전까지 승인 요청은 자동 허용(코드 기준). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 코드 주석은 MCP 모드를 기본이라 부르지만 실제 기본은 스킬 모드. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 커넥터 README의 npm 설치 이름이 오래된 패키지(`@openagents-org/agent-connector` 0.3.8)를 가리킨다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- `docs/`의 SDK 문서는 오래된 API일 수 있다고 스스로 밝힌다. ONM 문서의 "OpenAgents SDK" 링크는 다른 조직(OpenAgentsInc)을 가리킨다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 셀프호스팅 태그·이미지가 아직 없고 compose에 파일 볼륨과 TLS가 없다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Security and privacy

- 스킬 모드 `SKILL.md`에 `X-Workspace-Token: <토큰>`이 그대로 들어간다(`src/adapters/workspace-prompt.js`, 파일 0600). 프로젝트 폴더에서 `agn create`하면 프로젝트 `.claude/skills/` 아래 생기고, 커넥터에서 `.gitignore`를 다루는 곳은 Aider 어댑터뿐이다. (추정) 커밋될 수 있고, Claude가 스킬을 읽으면 토큰이 모델 컨텍스트에 들어간다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- OpenClaw, OpenCode(비MCP), Pi, OpenWorker 등 여러 어댑터의 프롬프트 빌더도 `buildApiSkillsPrompt`로 토큰 헤더를 프롬프트에 넣는다(코드, 작업 기록 `logs/11-code-evidence-more.txt`). Claude Code MCP 모드는 MCP 서버에 `OA_WORKSPACE_TOKEN` 환경변수로 넘긴다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 스레드에 쓴 말이 곧 권한 확인 없는 로컬 실행 지시가 된다(execute 모드). 에이전트를 부를 수 있는 사람(그랜트)을 먼저 확인해야 한다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 페어링한 기기에는 워크스페이스(기기 소유자)가 원격으로 에이전트 런타임을 설치·실행하고 폴더 이름 목록과 로컬 세션 목록을 가져갈 수 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 설치 스크립트는 셸 설정 파일에 PATH를 쓰고 Linux에서 `sudo`를 쓸 수 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 호스팅 웹은 PostHog 세션 리플레이 10% 표본을 남긴다(호스팅 브랜치 문서). 리플레이가 스레드 글자를 가리는지는 확인하지 못했다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Use cases

- (아이디어) 레거시 화면 이관: 화면 묶음별 스레드에 as-is/to-be 비교 에이전트와 React 이관 에이전트를 붙이고 남은 차이를 이슈로 관리. 셀프호스팅 전제. [[legacy-modernization]] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (아이디어) 팀 공용 리뷰 에이전트를 그랜트로 나누고 plan 모드로 읽기만 하게 둔다. 비용은 주인의 구독. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (아이디어) 컴포넌트 라이브러리를 아는 에이전트를 Jam 게스트 링크로 디자이너·QA에게 공유(게스트 턴은 Claude Code 읽기 전용). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (아이디어) 에이전트 협업 UI 참고: 스레드 안 승인 카드, 결정을 일반 메시지로 돌려보내기, 승인 대기 에이전트의 호박색 "waiting" 점, 루틴 실행 기록을 원래 대화에 묶기. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Related

- [[paperclip]] — 같은 문제를 회사·예산으로 푸는 로컬 오케스트레이션 서버. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[claude-code]] — 기본 실행 에이전트, `--dangerously-skip-permissions`로 띄워짐. 서브에이전트·에이전트 팀과 비교. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[codex]] — `--dangerously-bypass-approvals-and-sandbox`로 띄워짐. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[mcp]] — 워크스페이스 도구를 MCP 서버로 붙이는 모드, SDK 전송 중 하나. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[agent-skills]] — 스킬 모드 `SKILL.md`. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[a2a]] — ONM 문서의 비교 대상, SDK 전송 중 하나. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[agent-egress]] — 터널, 라우터 LLM, 분석 등 바깥으로 나가는 길. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[agent-orchestration]] — Paperclip·Claude Code 서브에이전트·에이전트 팀과의 비교 표를 옮긴 개념 노드.
- [[pi-coding-agent]] — 커넥터 레지스트리 27종 중 `pi`.
- [[cautions]] 4·8번(승인 우회 실행, 작업 폴더 SKILL.md의 토큰), [[cautions-medium]] 44·60·75·117번(페어링 기기 원격 명령, 공개 터널, 호스팅 데이터·분석, 설치 스크립트), [[cautions-low]] 274번(셀프호스팅 기본값). 모두 코드·문서로만 확인.
