---
name: paperclip
description: Paperclip(npm `paperclipai`). Claude Code·Codex 같은 AI 에이전트를 조직도·목표·예산·결재로 묶어 관리하는 오픈소스 Node.js 서버와 React 대시보드. 로컬 모드(내장 PostgreSQL) 설치 크기와 기동, 에이전트를 실행하지 않고 가짜 조직을 만든 결과, 에이전트 생성 시 검증·작업 배정 시 깨우기 같은 자동 동작, 텔레메트리와 바깥 통신, 예산이 구독 사용량을 세지 않는 점이 필요할 때 읽는다.
aliases: ["paperclip", "Paperclip", "paperclipai", "paperclipai/paperclip", "@paperclipai/server", "페이퍼클립", "에이전트 오케스트레이션 서버", "AI agent company"]
metadata:
  type: tool
  repo: paperclipai/paperclip
  homepage: https://paperclip.ing
  license: MIT
  tags: [AI, 에이전트, 오케스트레이션, 셀프호스팅, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-01-paperclip, 2026-12-01-openagents, 2026-12-01-git-ai, 2026-12-02-skills-over-mcp]
  goals: [agent-ops]
  use_when: "여러 코딩 에이전트를 조직도·목표·작업 트리로 묶어 한 화면에서 배정과 기록을 보고 싶을 때(로컬 모드 기동 11초, REST API로 가짜 조직·작업 트리를 만들어 봄). (문서 기준) 보드가 채용·전략을 결재하고 에이전트를 멈추는 구조가 필요할 때."
  avoid_when: "(문서 기준) 예산으로 구독 에이전트 비용을 막으려 할 때(구독 사용량은 $0으로 기록, 상한은 llm-gateway 쪽). 만든 에이전트를 바로 멈춰 둘 수 없을 때(스케줄러를 꺼도 `todo` 배정이 담당자를 깨웠고 생성 직후 어댑터 검증이 돈다)."
  install_risk: medium
  cost: "설치 442 packages 48초, node_modules 2.5GB(에이전트 CLI 약 820MB 포함) + npm 캐시 1.8GB, 기동 11초, 인스턴스 DB 91MB(1회, 에이전트 실행 안 함)"
  evidence: one-run
---

## Current picture

- AI 에이전트를 직원으로, 사람을 보드(board)로 두고 조직도·목표·작업·월 예산·결재를 얹는 오케스트레이션 서버와 React UI다. 에이전트 자체는 만들지 않고 Claude Code, Codex, Cursor, Gemini CLI, OpenCode, HTTP 웹훅 등을 어댑터로 붙인다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 직접 해 본 범위: npm `paperclipai` 2026.1117.0을 작업 폴더에 설치, 로컬 모드 서버 기동(127.0.0.1:5730, 내장 PostgreSQL 5731), REST API로 가짜 조직(CEO 1, 엔지니어 2, 목표 3, 작업 5) 생성, headless 화면 캡처, 1초 간격 소켓 관찰. 에이전트는 한 번도 실행하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서로만 정리한 범위: 하트비트 실행, 실제 비용 집계, Claude Code·Codex 어댑터, `test-drive`, authenticated 모드와 Docker 배포(키·구독 로그인 필요, 토큰 사용). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 핵심 수치: 설치 442 packages 48초, `node_modules` 2.5GB(에이전트 CLI 바이너리 약 820MB 포함), 기동 11초, 마이그레이션 450개, 관찰 중 바깥 소켓 0개. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 가장 중요한 주의점: 에이전트를 만들면 곧바로 검증 단계가 어댑터 환경 테스트를 돌리고(Claude Code 어댑터는 코드 기준 `claude` CLI로 hello 프롬프트), `todo` 작업을 배정하면 하트비트 스케줄러를 꺼도 서버가 즉시 담당자를 깨운다. `paused` 에이전트는 409로 거절했다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 텔레메트리는 기본으로 켜져 있다(`telemetry.paperclip.ing`). 문서에 따르면 구독 계정으로 돈 사용량은 예산에 $0으로 기록돼 예산으로 막을 수 없다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 다른 오케스트레이터와의 비교(문서·코드로만 본 [[openagents]], Claude Code 서브에이전트·에이전트 팀)는 [[agent-orchestration]], 여러 에이전트의 결과를 한 브랜치에 착륙시키는 쪽은 [[git-ai]]에 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- Skills over MCP 호스트 쪽(문서로만, 2026-12-02): `doc/connections/MCP-SKILLS.md`(커밋 6678554a)는 연결한 앱의 스킬을 보드가 검토하고, 승인을 manifest digest에 묶고, manifest가 바뀌면 다시 검토로 돌리는 호스트 구현을 설명한다. 실행하지 않았다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, Observed results, Agent lifecycle and wakeups, UI, Budgets and costs (docs), Heartbeats (docs), Network and telemetry, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 위키에서 직접 띄워 본 유일한 오케스트레이터라 판단 근거가 가장 많다: 로컬 모드(내장 PostgreSQL)가 11초에 떴고 REST API로 CEO 1·엔지니어 2·목표 3·작업 5를 만들어 조직도·작업 트리·대시보드가 그려졌다. 에이전트는 한 번도 실행하지 않아 실제 작업 품질과 비용은 모른다(1회). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (판정) 자동으로 깨우는 지점을 먼저 막아야 한다: 에이전트를 만들면 곧바로 검증 단계가 어댑터 환경 테스트를 돌고(Claude Code 어댑터는 코드 기준 `claude`에 hello probe, [[cautions]] 12번), `todo` 배정은 `HEARTBEAT_SCHEDULER_ENABLED=false`여도 담당자를 깨웠다(멈춘 에이전트라 409, 11번). UI 마법사는 "Choose adapter"를 누르는 순간 에이전트를 만든다([[cautions-low]] 236번). 만든 즉시 `POST /api/agents/:id/pause`, 작업은 `backlog`로 넣는다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (판정) (문서 기준) 예산은 비용 안전장치가 아니다: 청구 비용 `billed_cents`만 세서 `ANTHROPIC_API_KEY`·`OPENAI_API_KEY` 없이 도는 구독 에이전트는 $0으로 기록되고 상한에 닿지 않는다([[cautions-medium]] 64번). 상한이 필요하면 호출 길목([[llm-gateway]])에서 건다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (판정) [[openagents]]와 견주면 Paperclip은 보드 한 명·내 컴퓨터의 내장 PostgreSQL·월 예산(청구 달러만)이고 OpenAgents는 여러 사람·스레드·서버 기록이다. 혼자 터미널에서 에이전트 몇 개면 [[claude-code]] 서브에이전트가 가볍다는 것이 openagents 글의 판단이고, 결과를 한 브랜치에 넣는 쪽은 [[git-ai]]다([[agent-orchestration]]). [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (판정) install_risk medium(기준 2): README 빠른 시작이 `npx paperclipai@latest onboard --yes`(실행 때 최신판)이고, 텔레메트리·업데이트 확인·공지 피드가 기본으로 켜져 있으며(README상 프롬프트·이슈 내용 없음, [[cautions-medium]] 105번), `local_trusted`는 로그인 없이 127.0.0.1 요청을 보드 권한으로 받고(79번), 에이전트를 안 써도 `node_modules`가 2.5GB다(128번). 인스턴스 폴더의 비밀값 파일은 권한 600이다([[cautions-low]] 298번). [[cautions]] 11·12번(high)은 고른 에이전트가 예상보다 일찍 도는 문제라 기준 1에 넣지 않았고, 어댑터가 `claude`를 어떤 권한 플래그로 띄우는지는 위키에 없다. 낮추는 법: 버전 고정, `PAPERCLIP_TELEMETRY_DISABLED=1`·`PAPERCLIP_UPDATE_CHECK=0`·`PAPERCLIP_ANNOUNCEMENTS_ENABLED=false`(끈 뒤 1초 간격 233회 관찰에서 바깥 소켓 0개), `PAPERCLIP_HOME`을 작업 폴더로. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (판정) 비용은 설치 쪽이 크다: 442 packages 48초, `node_modules` 2.5GB(Codex 325MB·Claude Agent SDK 192MB 등 에이전트 CLI 약 820MB), 가짜 HOME npm 캐시 1.8GB, 기동 11초, 끝난 뒤 인스턴스 DB 91MB(1회). [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## What it is

- GitHub `paperclipai/paperclip`, 라이선스 MIT, 스타 118,599, 포크 19,755(2026-12-01, GitHub API), 레포 생성 2026-03-02. 클론 HEAD 6678554(2026-12-01), `--depth 1` 클론 348MB. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- npm `paperclipai` latest 2026.1117.0(2026-11-18 배포). 서버 `/api/health`는 version 2026.1117.0, commit c0f1328을 보고했다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- README 문구: "If OpenClaw is an employee, Paperclip is the company", "If it can receive a heartbeat, it's hired". 네 기둥은 Agentic Task Manager, Org Chart for Agents, Agent Employee Training, Agentic OS. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서(Core Concepts)에 따르면 회사는 목표와 월 예산, 에이전트는 어댑터·역할·상사·월 예산·상태를 가진다. 에이전트는 CEO를 꼭짓점으로 하는 엄격한 트리이고, 작업(이슈)은 한 번에 한 에이전트만 맡으며 부모 작업과 목표를 따라 회사 목표로 이어진다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 로컬에서는 Node 프로세스 하나가 내장 PostgreSQL(`embedded-postgres`)과 로컬 파일 저장소를 관리한다. 운영은 자기 Postgres(`DATABASE_URL`)와 Docker 등을 안내한다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 어댑터 종류(코드 `AGENT_ADAPTER_TYPES`): `process`, `http`, `claude_local`, `codex_local`, `paperclip_runner`, `cursor_cloud`, `gemini_local`, `grok_local`, `hermes_gateway`, `hermes_local`, `kimi_local`, `opencode_local`, `pi_local`, `cursor`, `openclaw_gateway`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 역할(`AGENT_ROLES`): ceo, cto, cmo, cfo, security, engineer, designer, pm, qa, devops, researcher, general. 목표 `level`은 이번에 `company`, `team`을 썼다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## How to run

- Node: `engines`가 `>=24.11.0`. nodejs.org 공식 v24.22.1(darwin-arm64)을 `SHASUMS256.txt`로 확인해 작업 폴더 `node/`에 풀어 썼다(SHA-256 89c68259…c0a7, `OK`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 격리 래퍼 `sandbox.sh`: `env -i`, `HOME=work/paperclip/home`, 작업 폴더 TMPDIR, `PATH=work/paperclip/node/bin:/usr/bin:/bin:/usr/sbin:/sbin`, `PAPERCLIP_TELEMETRY_DISABLED=1 DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1`, `NODE_EXTRA_CA_CERTS` 전달. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- Paperclip 스위치 래퍼 `pc.sh`: `PAPERCLIP_UPDATE_CHECK=0 PAPERCLIP_ANNOUNCEMENTS_ENABLED=false HEARTBEAT_SCHEDULER_ENABLED=false PAPERCLIP_NO_BROWSER=1 PAPERCLIP_OPEN_ON_LISTEN=false PORT=5730`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 설치: `npm install --ignore-scripts --no-audit --no-fund paperclipai@2026.1117.0` → `added 442 packages in 48s`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 설치 스크립트: `@paperclipai/server` postinstall(`node scripts/install-copilot-assets.mjs`, Copilot 바이너리를 npm 패키지에서 복사만, 주석 "never execute it"), `opencode-ai` postinstall(플랫폼 바이너리 선택), `esbuild` postinstall, `@embedded-postgres/darwin-arm64` postinstall(`scripts/hydrate-symlinks.js`, `native/pg-symlinks.json`대로 dylib 링크 17개). 마지막 것만 손으로 돌렸다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 빠른 시작은 README의 `npx paperclipai@latest onboard --yes`. `--yes`는 trusted local loopback 기본값으로 설정을 쓰고 곧바로 서버를 띄운다. `--no-install-service`로 백그라운드 서비스 설치를 끈다(doctor: `Background service: Not installed for instance default (optional)`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 포트: 서버는 `PORT`(기본 3100), 내장 PostgreSQL은 설정 `database.embeddedPostgresPort`(기본 54329)로만 바뀌고 환경변수가 없다. 이번에는 onboard 빠른 시작 기본값과 같은 `~/.paperclip/instances/default/config.json`을 가짜 HOME에 먼저 써서 5730/5731, `telemetry.enabled: false`, `updates.checkEnabled: false`로 정했다. 설정이 있으면 onboard는 `Existing Paperclip install detected; keeping the current configuration unchanged.`를 출력하고 그대로 띄운다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 실행: `../pc.sh npx paperclipai onboard --yes --no-install-service`. doctor 12개 통과, `Applying 450 pending migrations`, `Server listener bound on 127.0.0.1:5730`, `Server startup recovery complete`까지 11초(21:02:09→21:02:20). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 인스턴스 폴더: `~/.paperclip/instances/default/`(`PAPERCLIP_HOME`으로 바꿈) 아래 `config.json`, `.env`(`PAPERCLIP_AGENT_JWT_SECRET`, `PAPERCLIP_TOOL_ACTION_SIGNING_SECRET`), `secrets/master.key`, `db/`, `data/backups`, `data/storage`, `logs/`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 조직은 REST API(`local_trusted`, 로그인 없음)로 만들었다: `POST /api/companies`, `POST /api/companies/:id/agents`, `POST /api/agents/:id/pause`, `POST /api/companies/:id/goals`, `POST /api/companies/:id/issues`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 실행 기록 확인: `npx paperclipai run list --company-id <id> --api-base http://127.0.0.1:5730`, `run live` → 둘 다 `(empty)`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 종료: 서버 프로세스에 SIGINT → 종료 단계 후 `Stopping embedded PostgreSQL`. 이후 5730~5739 리스너·프로세스 없음. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Observed results

- `node_modules` 2.5GB: `@paperclipai/server` 1.1GB, `@openai/codex-darwin-arm64` 325MB, `@anthropic-ai/claude-agent-sdk-darwin-arm64` 192MB, `@github/copilot-darwin-arm64` 161MB, `@embedded-postgres/darwin-arm64` 146MB, `opencode-darwin-arm64` 145MB. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 서버는 127.0.0.1:5730, PostgreSQL은 127.0.0.1:5731과 [::1]:5731에만 열렸다. 배너: `Mode embedded-postgres | static-ui`, `Deploy local_trusted (private)`, `Bind loopback (127.0.0.1)`, `Heartbeat disabled`(스케줄러를 끈 결과). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 회사 Fieldbook Labs에는 `issuePrefix: FIE`가 붙고 작업은 `FIE-1`…로 번호가 매겨졌다. UI 경로도 `/FIE/dashboard`처럼 접두어로 시작한다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 조직을 만드는 동안 인스턴스 폴더 `skills/<회사 id>/__packages__`에 `paperclip-skill-package/v1` JSON 10개가 생겼다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 끝난 뒤 인스턴스 DB 91MB. 작업 폴더는 정리 전 4.6GB(가짜 HOME npm 캐시 1.8GB 포함), 캐시를 지운 뒤 2.8GB. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Agent lifecycle and wakeups

- API로 만든 에이전트는 `status: paused`, `lifecycleState: preparing`, `runtimeConfig.heartbeat.enabled: false`(타이머 하트비트 기본 꺼짐), `permissions: {canCreateAgents: true, canCreateSkills: true}`로 시작했다(엔지니어 포함 셋 다). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 만든 직후 서버 로그: `Agent lifecycle operation failed {"phase":"verifying", … "failureCode":"harness_test_failed"}`. 검증은 어댑터 `testEnvironment`를 부른다(`server/src/services/agent-harness-verification.ts`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `http` 어댑터의 환경 테스트는 설정 URL에 HEAD 요청을 보낸다. 대상이 닫힌 로컬 포트(127.0.0.1:5739)라 실패했다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (코드 기준, 실행 안 함) Claude Code 어댑터의 환경 테스트는 `claude` CLI에 표준 입력 `Respond with hello.`를 보내는 hello probe를 돌린다(로컬 타임아웃 45초, `packages/adapters/claude-local/src/server/test.ts`). `claude`가 호스트에 없으면 `claude_hello_probe_skipped_unresolved_command`로 건너뛴다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `POST /api/agents/:id/pause` → `status: paused`, `pauseReason: manual`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `todo` 작업을 멈춘 에이전트에 배정하자 `failed to wake assignee on issue assignment`, `Agent is not invokable in its current state`, `status: 409`, `details.reason: paused`가 로그에 남았고 작업 생성은 201이었다. `HEARTBEAT_SCHEDULER_ENABLED=false`여도 배정 깨우기는 시도됐다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `backlog` 작업 배정에서는 깨우기 로그가 없었다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `HEARTBEAT_SCHEDULER_ENABLED=false`면 서버의 타이머 스케줄러(`heartbeatService`)가 만들어지지 않지만, 라우트들은 각자 `heartbeatService`를 만들어 깨우기를 호출한다(코드 기준). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- UI 새 에이전트 마법사는 1단계(이름)에서 "Choose adapter"를 누르는 순간 에이전트를 만든다. 닫은 뒤에도 "Preview only"가 `adapterType: process`, `status: paused`, `pauseReason: setup`으로 남았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## UI

- 빈 인스턴스 첫 화면은 "What is the name of your organization?" 4단계 마법사다. 요청 스키마에 `onboardingFirstAgent`, `onboardingFirstTask` 표시가 있다. (추정) 마법사가 첫 에이전트와 첫 작업을 함께 만든다. 다음 단계는 진행하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 대시보드: 에이전트가 모두 멈추면 "All agents in this organization are paused — nothing will run." 배너. Agents Enabled 3(0 running, 3 paused), Tasks In Progress 0(5 open), Month Spend $0.00(0% of $300.00), Pending Approvals 0. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- Agents 화면은 목록과 조직도를 버튼 하나로 바꾼다. 목록 열은 Status, Harness, Connection, Default model. 조직도는 `reportsTo` 트리로 카드에 어댑터와 capabilities 앞부분을 보인다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 작업 상세는 채팅 스레드 모양이고 입력창이 "Message Jun — describe what you want done…"처럼 담당 에이전트에게 말을 거는 형태다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 예산은 Audit > Budgets. "Budget control plane"(hard-stop), 회사 예산 카드 "Soft alert at 80%". 직접 멈춘 에이전트 카드에 "manual pause"와 함께 "Heartbeats are paused for this scope until the budget block is resolved."가 나오고, 요약 칸 "Paused agents 3" 아래 "Agent heartbeats blocked by budget"이라고 적힌다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 새 에이전트 마법사의 어댑터 선택 화면: Claude Code, Codex, Cursor, Cursor Cloud, Gemini CLI, Grok Build, Hermes Gateway, Hermes, Kimi Code, OpenCode, Pi, GitHub Copilot 등. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- Costs 화면을 열면 `POST /companies/:id/costs/subscriptions/refresh`(202)가 나간다. AI 구독 연결이 없으면 대상이 없다(코드 `services/subscription-refresh.ts`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Budgets and costs (docs)

- 문서(Costs and Budgets)에 따르면 예산은 기록된 청구 비용 `billed_cents` 하나만 센다. 토큰·실행 횟수 예산은 없다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서에 따르면 `subscription_included` 사용량은 항상 $0이다. Claude Code를 `ANTHROPIC_API_KEY` 없이, Codex를 `OPENAI_API_KEY` 없이 돌리면 구독으로 잡혀 경고·상한에 닿지 않는다. 구독 사용량을 줄이려면 에이전트를 멈추라고 안내한다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서에 따르면 API 청구 작업이 회사·프로젝트 예산에 닿으면 그 범위의 구독 에이전트도 멈추고, 실행마다 잡는 예약분(reserve per run)이 한도에 안 들어가면 실행이 거절된다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서에 따르면 범위는 회사·에이전트가 UTC 달력 월, 프로젝트는 프로젝트 화면에서 정하면 lifetime이다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Heartbeats (docs)

- 문서에 따르면 에이전트는 계속 돌지 않고 하트비트에만 깨어난다. 계기: 일정(타이머), 작업 배정, 댓글 @멘션, 수동 Invoke, 결재 결과. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서에 따르면 하트비트 프로토콜은 정체 확인 → 배정 확인 → 작업 선택 → 체크아웃 → 작업 → 상태 갱신이다. `in_progress` 전환은 원자적 체크아웃이라 동시에 잡으면 하나가 `409 Conflict`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- README의 `test-drive`는 CEO 에이전트가 든 격리 인스턴스를 띄우고 서비스·첫 작업을 만들지 않지만 `ANTHROPIC_API_KEY`/`OPENAI_API_KEY`/`OPENROUTER_API_KEY` 중 하나가 필요하다. 실행하지 않았다(키 필요). [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Network and telemetry

- 관찰: 서버 기동부터 종료까지 1초 간격 233회 `lsof -i` 스냅숏에서 바깥 소켓 0개. Playwright 브라우저 요청 호스트는 `127.0.0.1:5730`뿐(외부 글꼴·분석 없음). 자식 프로세스는 `initdb`, `postgres`, `esbuild`뿐. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 이 관찰은 텔레메트리·업데이트 확인·공지 피드를 끈 상태의 결과다. 1초 간격이라 아주 짧은 연결은 놓쳤을 수 있다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 텔레메트리(기본 켜짐): `https://telemetry.paperclip.ing/ingest`, 연결 실패나 502·503·504면 `https://rusqrrg391.execute-api.us-east-1.amazonaws.com/ingest`로 넘어간다. `PAPERCLIP_TELEMETRY_ENDPOINT`로 바꾼다. 끄기: `PAPERCLIP_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`, `CI=true`, 설정 `telemetry.enabled: false`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- onboard가 새로 쓰는 설정에는 항상 `telemetry: {enabled: true}`가 들어간다(`cli/src/commands/onboard.ts`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 클론 기준 텔레메트리 이벤트 종류 28개(`agent.created`, `agent.first_heartbeat`, `agent.task_completed` 등). README는 개인정보·이슈 내용·프롬프트·파일 경로·비밀값을 보내지 않고 비공개 레포 참조는 설치별 솔트로 해시한다고 적는다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- CLI 업데이트 확인(기본 켜짐, 24시간에 한 번): `https://registry.npmjs.org/paperclipai`. 끄기: `PAPERCLIP_UPDATE_CHECK=0`, 설정 `updates.checkEnabled: false`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 공지 피드(기본 켜짐): `https://pages.paperclip.ing/announcements/v1/current.json`. 끄기: `PAPERCLIP_ANNOUNCEMENTS_ENABLED=false`. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- OpenTelemetry와 Sentry는 엔드포인트·DSN 환경변수를 줄 때만 켜진다(README). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 설치 단계의 바깥 통신: nodejs.org(Node 타르볼·SHASUMS256), registry.npmjs.org(패키지 442개). [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Limits and gotchas

- 에이전트를 쓰지 않아도 에이전트 CLI 바이너리(Codex 325MB, Claude Agent SDK 192MB, Copilot 161MB, OpenCode 145MB)가 선택 의존성으로 설치된다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- `onboard --yes`는 설정을 쓰자마자 서버를 띄운다(`shouldRunNow = … opts.yes`). 내장 PostgreSQL 포트를 미리 정하려면 설정 파일을 먼저 써야 했다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- doctor의 서버 포트 검사는 사용 중이어도 `warn`이라 기동을 막지 않는다(`cli/src/checks/port-check.ts`). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 예산 화면 문구가 수동 일시정지를 예산 차단처럼 안내한다(UI 절 참고). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- README에 따르면 소스 개발은 Paperclip Runner 빌드용 Rust 툴체인(또는 `PAPERCLIP_RUNNER_BINARY`)이 필요하고, 로컬 Claude·Codex 구독 로그인은 Python 3과 해당 CLI가 필요하다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Security and privacy

- `local_trusted` 모드는 로그인이 없고 127.0.0.1로 들어온 API 요청을 보드(`local-board`) 권한으로 처리했다. 같은 맥의 다른 프로세스도 에이전트를 만들고 작업을 배정해 깨울 수 있다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 에이전트 생성 직후 검증 단계가 어댑터 테스트를 돈다. `http` 어댑터는 설정 URL에 HEAD 요청, Claude Code 어댑터는 (코드 기준) `claude` CLI로 hello 프롬프트를 보낸다. 실행 전에 모델 호출·외부 요청이 생길 수 있다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 인스턴스 폴더에 비밀값 파일이 생긴다: `.env`(JWT·도구 서명 비밀, 권한 600), `secrets/master.key`와 `secrets/decision-signing.key`(각 44바이트, 권한 600, 폴더 700). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 텔레메트리, 업데이트 확인, 공지 피드가 기본으로 바깥에 나간다(Network and telemetry 절). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 문서에 따르면 구독 사용량은 예산에 $0으로 잡혀 예산이 비용 안전장치가 되지 못한다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- README에 따르면 회사 내보내기 패키지는 참조된 비밀값은 빼지만 평문 환경값과 로컬 경로는 남을 수 있어 공유 전에 검토하라고 한다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Use cases

- 레거시 화면 이관을 회사 목표 → 팀 목표 → 화면별 작업 트리로 쪼개 API로 넣는 구조는 만들어 봤다. 에이전트에게 실제로 맡기는 것은 해 보지 않았다. [[legacy-modernization]] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (아이디어) 여러 [[claude-code]]·[[codex]] 세션을 어댑터로 붙여 작업·실행 기록·비용을 한 화면에서 본다. 구독 사용량은 예산에 안 잡힌다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 사내 에이전트 작업판 UI 참고: 작업 상세를 채팅 스레드로, 전역 "nothing will run" 배너, 목록/조직도 토글, 관찰값/한도 예산 카드. 화면으로 확인했다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (아이디어) `http` 어댑터로 사내 웹훅형 봇(예: as-is/to-be 화면 비교 스크립트)을 직원으로 붙인다. 요청 본문 형식은 확인하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- Paperclip `doc/connections/MCP-SKILLS.md`(커밋 6678554a)는 Skills over MCP 호스트 구현을 설명한다: 연결한 앱의 스킬을 보드가 검토하고, 승인을 manifest digest에 묶고, manifest가 바뀌면 다시 검토로 돌린다. 문서로만 읽었다. 앱 연결 기능 자체는 시험하지 않았다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Related

- [[claude-code]], [[codex]]: 내장 어댑터 `claude_local`, `codex_local`로 붙는 호스트 에이전트. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[agent-skills]]: 회사별 스킬 패키지가 인스턴스 폴더에 생기고, README는 Skill Studio·공유 스킬을 내세운다(Skill Studio는 해 보지 않음). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[mcp]]: README는 MCP 도구 게이트웨이와 앱 연결(Allowed, Ask first, Off)을 내세운다. 해 보지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[llm-gateway]], [[bifrost]]: 예산·한도를 모델 호출 길목에서 거는 다른 방식. Paperclip 예산은 기록된 청구 비용만 센다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[agent-egress]]: 기본 텔레메트리·업데이트 확인·공지 피드와 이를 끈 뒤 소켓 0개 관찰. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[mastra]]: 에이전트를 만드는 프레임워크. Paperclip은 만들어진 에이전트를 조직으로 관리하는 쪽이다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[agent-orchestration]] — 여러 에이전트를 묶는 방식 비교 노드(2026-12-01에 만듦; was 아직 없는 노드, 사례는 이 노드뿐 until 2026-12-01, per 2026-12-01-openagents). [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[openagents]] — 같은 "여러 코딩 에이전트를 한곳에서" 문제를 스레드·여러 사람·서버 기록으로 푸는 대안(승인은 에이전트 협조, 비용 상한 기능 없음, 문서·코드로만). openagents 글의 비교 표는 Paperclip을 "보드 한 명, 내 컴퓨터의 내장 PostgreSQL, 월 예산(청구 달러만)"으로 요약한다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[git-ai]] — 나란히 놓으면 paperclip이 에이전트에게 일을 나누고 깨우는 쪽, gitai는 여러 에이전트의 결과를 한 브랜치에 서버가 rebase·compare-and-swap으로 착륙시키는 쪽. 함께 써 보지 않았다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- [[cautions]] 11·12번(배정 즉시 깨우기, 생성 직후 검증), [[cautions-medium]] 64·79·105·128번(구독 사용량 $0, `local_trusted`, 텔레메트리, 디스크), [[cautions-low]] 236·298번(UI 마법사 초안, 인스턴스 비밀값 파일).
- [[skills-over-mcp]] — 연결한 앱의 스킬을 manifest digest 단위로 검토하는 호스트 구현(문서).
