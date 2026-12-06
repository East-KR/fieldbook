---
name: herdr
description: Herdr(herdrdev/herdr, 옛 ogulcancelik/herdr). 2026-12-05 기준 Herdr는 데스크톱 앱(herdr-app)·런타임 herdr-core(`hc`)·모바일 앱·원래의 Herdr TUI 넷이고, 이 노드의 2026-12-02 사실은 TUI 이야기다(앱·core·모바일은 Herdr app, core and mobile 섹션). 코딩 에이전트를 터미널 pane에 살려 두고 pane마다 working·blocked·idle 상태를 알려 주는 Rust 터미널 런타임(멀티플렉서)으로, 서버 + TUI 클라이언트 구조라 떼었다 다시 붙일 수 있고 CLI·소켓 API로 에이전트끼리 서로를 기다리게 한다. 공식 릴리스 바이너리를 가짜 HOME에서 가짜 에이전트 셋으로 돌린 결과, 바깥 연결(herdr.dev 업데이트·감지 규칙 확인), macOS launchd 동작, Orca 터미널 안에서 겹쳐 쓸 때의 방법·이점·문제가 필요할 때 읽는다.
aliases: ["herdr", "Herdr", "herdrdev/herdr", "ogulcancelik/herdr", "허더", "herdr.dev", "terminal workspace manager", "에이전트 터미널 멀티플렉서", "the runtime your coding agents live on"]
metadata:
  type: tool
  repo: herdrdev/herdr
  homepage: https://herdr.dev
  license: Apache-2.0
  tags: [AI, 에이전트, 오케스트레이션, 터미널, Claude Code]
  status: tried
  last_verified: 2026-12-06
  sources: [2026-12-02-orca-herdr, 2026-12-06-rex-orca-herdr]
  goals: [agent-ops]
  use_when: "오픈소스 경량 네이티브 앱(62 MB, 2 pane 211 MB RSS)에 워크트리·Changes diff 패널과 JS mod UI 개조를 원할 때(Herdr 앱). 또는 GUI 없이 SSH 서버·아무 터미널 안에서 19.8 MB 서버로 에이전트를 기다리고 붙이고 싶을 때(Herdr TUI)."
  avoid_when: "diff 줄 메모·PR·내장 브라우저·모바일 푸시까지 한 앱에서 원할 때(orca 쪽). 익명 통계 기본 ON과 mod 샌드박스 부재를 검토하기 전에 사내 PC에 깔 때(Herdr 앱)."
  install_risk: medium
  cost: "Herdr 앱 62 MB(+herdr-core 별도), 실측 RSS 대기 144.5 MB / 2 pane 211.4 MB; Herdr TUI 24.6 MB, 격리 서버 RSS 19.8 MB (1회)"
  evidence: one-run
---

## Current picture

- 코딩 에이전트용 터미널 런타임이다. README 한 줄은 "the runtime your coding agents live on", 문서 정의는 "terminal workspace manager". 백그라운드 서버가 pane과 프로세스를 들고 TUI 클라이언트는 붙었다 떨어졌다 하며, pane 안의 에이전트를 알아보고 상태를 사이드바로 올린다. Electron 없는 Rust 바이너리 하나라 어느 터미널(Ghostty, VS Code, 폰 SSH 앱) 안에서나 돈다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 직접 해 본 범위: v0.9.5 macOS arm64 릴리스 바이너리(sha256 GitHub digest 일치)를 `env -i`·가짜 HOME·가짜 `curl`로 돌리고, `herdr server`를 직접 띄운 뒤 112×30 pty에 클라이언트를 붙여 pyte로 화면을 텍스트로 받았다. 진짜 Claude Code·Codex 대신 `pane report-agent`로 상태를 보고하는 가짜 에이전트 셋(working·blocked·idle)을 썼다. 서버 재시작 복원, 원격, 통합 설치, 플러그인은 해 보지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 핵심 결과: `agent wait --until blocked` 1.08초, 답한 뒤 `--until idle --until done` 3.06초, 워크스페이스 상태가 blocked로 올라감, Ctrl+B q로 뗀 8초 동안 바쁜 pane이 step 9 → 18(다시 붙였을 때 22), 서버 RSS 25,440KB·클라이언트 14,752KB, 가짜 HOME 40KB. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 바깥 연결: 서버가 뜨자마자 `curl`로 `https://herdr.dev/latest.json`과 `https://herdr.dev/agent-detection/index.toml`을 받으려 했다(가짜 `curl`로 막음, 인터넷 소켓 0개). 코드상 30분마다 다시 확인하고 `[update] version_check = false`, `manifest_check = false`로 끈다. 텔레메트리 설정은 없다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Orca 안에서 겹쳐 쓰는 사람이 있다(Orca 이슈 #32268·#32566·#38551·#22959·#23215, 서드파티 orca-link·herdr-orca-mirror). 공식 통합은 없다(Orca #10397 not_planned, Herdr 메인테이너 "herdr shouldn't have specific integrations to different wrappers"). 비교와 겹쳐 쓰기는 [[orca]]와 [[agent-orchestration]]. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 가장 중요한 주의점: pane은 서버를 처음 띄운 터미널의 환경을 물려받는다(가짜 `ORCA_PANE_KEY`로 관찰, [[cautions-low]] 337번). `herdr integration install claude`는 `~/.claude/settings.json`을 고친다([[cautions-medium]] 131번, 문서). 업데이트·감지 규칙 확인은 [[cautions-low]] 339번, macOS launchd 작업은 342번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, Observed results, Agent state and automation, Persistence and remote (docs), Network and files, Herdr inside Orca, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 에이전트끼리 기다리게 하는 터미널 런타임으로 쓸 만하다: 가짜 에이전트 셋에서 `agent wait --until blocked`가 1.08초, 답한 뒤 `--until idle --until done`이 3.06초에 돌아왔고 blocked가 워크스페이스로 올라갔으며 blocked 에이전트에는 `agent prompt`가 입력을 보내지 않았다(`agent_blocked`, 1회). 진짜 Claude Code·Codex로는 돌리지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) 떼었다 붙이기가 된다: Ctrl+B q로 뗀 8초 동안 바쁜 pane이 step 9 → 18로 계속 돌았고 다시 붙였을 때 화면과 대화가 그대로였다(1회). 서버 재시작 복원과 원격(`--remote`, `machine add`)은 해 보지 않았다(문서 기준). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) [[orca]]와는 대신하기보다 쌓는 관계다: Herdr는 에이전트를 감싸지 않아 손으로 띄운 `claude`에 Orca의 전권 플래그가 붙지 않지만 diff 리뷰·브라우저·모바일 앱은 없다. Orca 안에서 겹치면 모든 pane이 서버를 처음 띄운 탭의 `ORCA_*`를 물려받고(관찰, [[cautions-low]] 337번) 우클릭·접두키·붙여넣기 충돌이 보고됐다(이슈, 336번). 겹친다면 워크트리마다 `herdr --session <이름>`, 서버는 `ORCA_*` 없는 환경에서 띄운다([[agent-orchestration]]). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) 자동화에서 idle을 승인 신호로 쓰지 않는다: 문서가 낯선 승인 화면은 처음에 idle로 보일 수 있다고 적고([[cautions-low]] 338번), 손으로 띄운 에이전트에는 `agent send-keys`가 `agent_not_ready`라 `pane send-keys`를 써야 했다(관찰). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) install_risk medium(기준 2): 서버가 뜨자마자, 그리고 코드상 30분마다 herdr.dev에서 새 버전과 에이전트 화면 감지 규칙을 받으려 했고(가짜 `curl`로 2건 관찰) 감지 규칙은 재시작 없이 적용된다(문서, [[cautions-low]] 339번). `herdr integration install claude`는 `~/.claude/settings.json`에 훅을 넣지만 따로 골라야 깔린다(문서, [[cautions-medium]] 131번). macOS 자동 서버 시작은 사용자 GUI launchd에 한 번짜리 작업을 등록한다(코드, 342번). README가 먼저 권하는 설치는 `curl -fsSL https://herdr.dev/install.sh | sh`이고 이번에는 쓰지 않았다. 낮추는 법: `config.toml`에 `[update] version_check = false`, `manifest_check = false`, 릴리스 바이너리를 GitHub digest와 맞춰 받고, 시험 때는 `herdr server`를 직접 띄운다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) 비용이 작다: 바이너리 22,536,176바이트(내려받기 2.0초), 서버 RSS 25,440KB·클라이언트 14,752KB, 가짜 HOME 40KB였고, pane마다 스크롤백을 최대 10,000,000바이트까지 둔다(1회). Electron 앱인 [[orca]]의 자원 사용은 재지 않아 직접 비교는 없다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## What it is

- 구조: 서버가 pane·프로세스 상태를 소유하고, 클라이언트는 그 서버에 붙은 터미널 UI다. 기본 `herdr`는 기본 세션에 붙고, `--session <이름>`은 소켓·pane·저장 상태가 따로인 세션이다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 단위: 워크스페이스(프로젝트) → 탭 → pane. pane은 진짜 터미널이다. `herdr worktree create`는 git worktree를 `~/.herdr/worktrees/<repo>/<branch>`에 만들고 워크스페이스로 묶는다(관찰, 가짜 HOME 아래). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 상태 감지: 프로세스 감지 + 화면 매니페스트 규칙 + 선택 통합 + 에이전트의 자체 보고로 `working`·`blocked`·`done`·`idle`·`unknown`을 판정한다. 자체 보고가 있으면 그것을 따른다(문서). 왜 그 상태인지 `herdr agent explain`으로 설명한다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 에이전트를 감싸지 않는다: "herdr doesn't wrap or replace them"(README). pane에서 친 명령 그대로 돈다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 조작: tmux식 접두키(기본 Ctrl+B)와 마우스(클릭·드래그·우클릭 메뉴)를 둘 다 쓴다. 에이전트용 스킬 파일은 `herdr --skill`(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 플랫폼: Linux·macOS·Windows 바이너리(Windows는 ConPTY라 일부 다름). 모바일 앱은 없고 폰의 SSH 앱에서 TUI를 쓴다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 버전: 최신 안정 릴리스 v0.9.5(2026-10-14). master는 2026-11-20 커밋 e8d7d97까지 갔지만 CHANGELOG "Unreleased"는 비어 있다. ★53,866, Apache-2.0(2026-12-02). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 관련 프로젝트: DnzzL/herdr-automations(MIT, Go, ★46, 크론과 실행마다 새 워크트리로 예약 작업), missuo/herdrm(★797, PolyForm Noncommercial, macOS 14+ 네이티브 콘솔). herdrm README는 herdr가 공식 GUI 앱을 내서 개발이 멈출 수 있다고 적는다(공식 앱은 확인 안 함). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## How to run

- 받기와 확인(설치 스크립트·brew 대신): `gh api repos/herdrdev/herdr/releases/tags/v0.9.5 --jq '.assets[] | {name,digest}'`, `curl -fsSL -o bin/herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64`, `shasum -a 256 bin/herdr` → `fb77c2232a05a8035421382c894392f4174e4e38a18e48af3dd0290157c3a7e2`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 격리: `env -i HOME=$W/home PATH=$W/shim:$W/bin:/usr/bin:/bin TERM=xterm-256color HERDR_STARTUP_CWD=$W/demo herdr server &` 뒤 `herdr`로 붙였다. 설정·세션·소켓은 `~/.config/herdr`, 상태는 `~/.local/state/herdr`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 가짜 에이전트의 상태 보고(문서의 Add Herdr support 방식): `"$HERDR_BIN_PATH" pane report-agent "$HERDR_PANE_ID" --source fieldbook:fake --agent "$name" --state working|blocked|idle --seq N`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 구성 명령: `herdr pane split w1:p1 --direction right`, `herdr pane run w1:p1 "<cmd>"`, `herdr agent rename w1:p2 deployer`, `herdr agent wait deployer --until blocked --timeout 10000`, `herdr pane send-keys w1:p2 y enter`, `herdr tab create --label envcheck`, `herdr worktree create --cwd demo --branch feat-a --no-focus`, `herdr worktree remove --workspace w2 --force`, `herdr server stop`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 첫 실행: 환영 카드가 뜨고 Enter를 누르면 settings의 integrations 탭이 열린다(깨끗한 PATH라 모두 "not found"). Esc로 닫았고 설정 파일에는 `onboarding = false`만 생겼다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 화면 캡처: pyte 0.8.2가 Herdr의 비공개 장치 상태 질의(`CSI ? n`)에서 예외를 내서 그 질의를 무시하는 Screen 하위 클래스로 감쌌다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Observed results

- `herdr agent list`: builder `working`, deployer `blocked`, helper `idle`. `workspace list`의 워크스페이스 `agent_status`도 `blocked`. pyte가 읽은 사이드바 글자색은 working ● `#f9e2af`, blocked ● `#f38ba8`, idle ○ `#a6e3a1`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- `agent prompt deployer y`는 `agent_blocked`("agent deployer is blocked and requires interactive input"), `agent send-keys deployer y enter`는 `agent_not_ready`("not an active named agent"), `pane send-keys w1:p2 y enter`는 성공. 그 뒤 `agent wait --until idle --until done`이 3.06초에 `idle`(`completion_seq` 6)로 돌아왔다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- `--agent`로 보고한 이름은 표시용이다. 문서대로 손으로 띄운 에이전트는 pane ID나 `agent rename`으로 붙인 이름으로 불러야 한다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 떼기: Ctrl+B q로 클라이언트가 종료 코드 0, 서버는 계속 `status: running`. 뗀 순간 step 9, 8초 뒤 step 18, 다시 붙였을 때 step 22까지 화면과 대화가 그대로였다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 클라이언트가 켠 터미널 모드: 마우스 보고 1000·1002·1003·SGR 1006, 포커스 이벤트 1004, bracketed paste 2004, 대체 화면 1049, kitty 키보드 `CSI >7u`. 바깥 터미널 제목은 `<호스트>.local: demo`(기본 `ui.window_title = "{hostname}: {workspace}"`). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 소켓 API `{"id":"req_1","method":"ping","params":{}}` 응답에 `version` 0.9.5, `protocol` 22, capabilities(`live_handoff`, `detached_server_daemon`, `surface_interest`, `health_check`, `ssh_agent_registration`). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Agent state and automation

- CLI와 소켓 API(줄 단위 JSON, Unix 소켓 `~/.config/herdr/herdr.sock`)가 같은 기능을 낸다: `agent list/wait/prompt/read/explain`, `pane split/run/read/send-keys/report-agent`, 이벤트 구독(문서·관찰). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 문서: 낯선 승인 화면은 처음에 idle로 보일 수 있고 "idle status is not authorization to approve an action". `agent prompt`는 blocked 에이전트에 입력을 보내지 않는다(관찰). [[cautions-low]] 338번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 내장 스케줄러는 0.9.5 문서에 없다. 예약 실행은 서드파티 herdr-automations(문서·GitHub). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Persistence and remote (docs)

- 클라이언트를 떼도 서버가 프로세스를 들고 있다(관찰). 서버가 재시작되면 프로세스는 끝나고 레이아웃이 돌아오며, 통합을 깐 에이전트는 대화를 이어 받는다(기본 켜짐, 문서). 재시작 복원은 해 보지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 원격: `ssh host` 뒤 `herdr`(tmux식), `herdr --remote host`(UI만 로컬), `herdr machine add`로 여러 머신을 한 창에. 원격에 맞는 herdr가 없으면 물어보고 `~/.local/bin/herdr`에 설치한다(비대화형이면 실패, [[cautions-low]] 341번). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- macOS에서 서버를 자동으로 띄우면 사용자 GUI launchd 도메인에 한 번짜리 작업 `dev.herdr.server.<pid>.<시각>`을 등록한다(코드 `src/platform/macos/launchd_spawn.rs`, herdr#4920, 0.9.5 문서에는 없음). `herdr server`를 직접 띄우면 등록하지 않았다(`launchctl list`의 `dev.herdr` 전후 0개). [[cautions-low]] 342번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Network and files

- 가짜 `curl` 기록: `curl -sfL --retry 3 --connect-timeout 10 --max-time 20 https://herdr.dev/latest.json`, `curl -sfL --retry 2 --connect-timeout 5 --max-time 15 --max-filesize 262144 https://herdr.dev/agent-detection/index.toml`. 1초 간격 26회 `lsof -nP -i`에서 인터넷 소켓 0개. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 새 버전은 알림만 하고 설치는 `herdr update`(코드). 감지 규칙은 받으면 재시작 없이 적용된다(문서). [[cautions-low]] 339번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 가짜 HOME에 남은 것(40KB): `config.toml`(`onboarding = false`), `session.json`, `session-snapshots/` 1개, `herdr-server.log`, `herdr-client.log`, `.plugins.lock`, `~/.local/state/herdr/agent-detection/status.toml`. 서버 로그에 `pane_scrollback_limit_bytes=10000000`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Herdr inside Orca

- 근거: Orca #32268(2026-10-23, "I use Herdr in Orca's terminal", 우클릭 메뉴 겹침), #32566(SSH 너머 herdr, `ui.mouse_capture = false` 우회는 마우스 UI 전체를 끔), #38551(2026-11-05, 우클릭·Chat UI), #22959(접두키), #23215(kitty 키보드에서 Ctrl+Space), #15502 댓글(원격 relay에서 붙여넣기가 줄마다 실행), Herdr #3438(제보 환경 "Terminal: Orca"). Reddit·X·HN에서는 겹쳐 쓴다는 글을 못 찾았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 공식 통합 없음: Orca #10397(Herdr를 Orca 터미널 멀티플렉서로, PR #10384 머지 안 됨, not_planned), Herdr 토론 #1490 메인테이너 답 "herdr's server runtime is open to build on … but herdr shouldn't have specific integrations to different wrappers"(2026-07-23). 두 레포의 코드·문서는 서로를 언급하지 않는다(클론 검색 0건). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 서드파티: 92khsang/herdr-in-orca(`orca-link`, MIT)는 Herdr pane의 에이전트가 맞는 Orca 탭으로 상태를 보고하게 하고, Little-Z7/herdr-orca-mirror(herdr 플러그인)는 herdr 터미널을 Orca 워크트리 탭으로 한 방향 미러한다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 환경변수 상속(관찰): 서버를 `ORCA_PANE_KEY=fake-orca-pane-A`로 띄우고 `fake-orca-pane-B`를 가진 CLI로 탭을 만들자 그 pane에 A 값과 `ORCA_TERMINAL_HANDLE=fake-term-A`가 들어갔다. `TERM_PROGRAM`은 `herdr`로 바뀌고 iTerm·WezTerm·Kitty·tmux·Zellij 식별 변수는 지워지지만 `ORCA_*`는 남는다(코드 `src/pane.rs`). [[cautions-low]] 337번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) 절차: Orca 워크트리 터미널에서 `herdr --session <워크트리 이름>`(기본 세션은 사용자당 하나라 워크트리마다 이름 있는 세션), 같은 세션을 Ghostty·폰 SSH에서 `herdr session attach <이름>`. SSH 워크트리라면 Herdr 서버는 원격에서 돈다. Orca CLI로 탭을 만들려면 `orca terminal create --worktree active --title herdr --command "herdr --session feat-login"`(도움말에만 있는 명령, 실행 안 함). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) 설정: Orca 탭 제목을 Orca가 정하게 `ui.window_title = ""`(문서: "Empty leaves the outer title alone"), 사내망이면 업데이트 확인 끄기, Orca 훅이 맞는 탭으로 가게 서버를 `ORCA_*` 없는 환경에서 띄우기. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 이점(원문): Orca의 diff·브라우저·모바일은 그대로, 세션을 Orca 밖(Ghostty, 폰 SSH)에서도 열 수 있음, 에이전트끼리 `agent wait`로 조율, 한 탭에 여러 에이전트, 손으로 띄운 `claude`에 Orca 기본 전권 플래그가 붙지 않음. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 대가(원문): 상태 두 겹(Orca 탭은 하나로 보이고 에이전트로 못 알아볼 것, 추정), 기능 중복(워크트리·분할·알림·원격·세션 복원·에이전트 훅), 키·마우스 충돌(이슈), Orca의 휴면·세션 기록·Chat UI·모바일 목록이 안쪽 에이전트를 모름(추정, Chat UI는 #38551 보고), 자원(약 25MB·15MB + pane당 스크롤백 최대 약 10MB). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Limits and gotchas

- 직접 띄운 에이전트에는 `agent send-keys`가 `agent_not_ready`를 냈다. 낮은 수준의 `pane send-keys`를 쓴다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 첫 화면에서 바깥 요청이나 launchd 등록을 알리지 않는다(원문의 아쉬운 점). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- diff 리뷰, 브라우저, 모바일 앱은 없다(0.9.5 문서에서 못 찾음). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Security and privacy

- [[cautions-medium]] 131번: `herdr integration install claude`가 `~/.claude/settings.json`에 훅과 `hooks/herdr-agent-state.sh`를 쓴다(문서, 실행 안 함). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[cautions-low]] 336~339·341·342번: Orca 안의 입력 충돌(이슈), 환경변수 상속(관찰), idle은 승인 아님(문서), herdr.dev 확인(관찰), 원격 설치(문서), launchd 작업(코드). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Use cases

- (해 봄) 스크립트로 에이전트 기다리기: `herdr agent wait <pane> --until blocked`가 1.08초, `--until idle`이 3.06초에 돌아왔다(가짜 에이전트). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) 사내 스크립트에 상태 표시: E2E 테스트가 2단계 인증에서 사람을 기다릴 때 `pane report-agent --state blocked`를 보고해 여러 pane 중 볼 곳을 알린다. `HERDR_ENV=1`일 때만 보고. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) SSH 개발 서버의 긴 작업을 Herdr 세션에 두고 노트북 Orca는 SSH 워크트리로 리뷰, 밖에서는 폰 SSH로 blocked pane만 확인. [[legacy-modernization]] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Herdr app, core and mobile (hands-on, 2026-12-06)

- Herdr라는 이름 아래 프로그램이 넷이다: Herdr 앱(`herdrdev/herdr-app`, 0.1.20, ★3,930), 런타임 herdr-core(`hc 0.1.23`), iOS·Android 모바일 앱, Herdr TUI(`herdrdev/herdr`, 0.9.5, ★54,356). 넷 다 무료·계정 없음, Apache-2.0. 2026-12-06에 macOS Apple Silicon에서 `brew install --cask herdr-app`과 `brew install herdr`로 둘 다 직접 설치·실행해 캡처했다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 첫 실행 실측: `/Applications/Herdr.app`(62 MB, 단일 GPUI 바이너리 63.8 MB)을 처음 열면 `herdr-core`가 번들에 없어 `"Herdr needs herdr-core"` 안내 창이 뜬다. `curl -fsSL https://releases.herdr.dev/core/install.sh | sh`로 `~/.local/bin/hc`(0.1.23)를 설치한 뒤 정상 가동됐다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 실측 자원(1회): Herdr 앱 + herdr-core 대기 144.5 MB RSS(GUI 126.5 + core 18.0 MB), 2 pane 실행 시 211.4 MB RSS(GUI 152.0 + core 59.4 MB). Herdr TUI 0.9.5 격리 서버는 19.8 MB RSS였다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- OSC 7501 실측: [[rex]]에 보낸 것과 동일한 OSC 7501 시퀀스(`working 65%`, `blocked:permission`)를 `hc send`로 보내자 `hc ls --table`과 왼쪽 Agents 사이드바(Needs you / Working)에 즉시 반영됐다. `herdr-app do app.restart`로 앱을 재시작해도 `herdr-core` 덕분에 `t1`·`t2` 터미널이 끊기지 않고 1초 만에 다시 붙었다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- Changes 패널 실측: `herdr-app do layout.show --id panel`과 `layout.select --stack panel-body --child changes`로 오른쪽 Changes 패널을 열어 `demo-repo/index.js`의 unified diff(`+7 -1`)와 하단 일괄 커밋 상자를 확인했다. 줄 단위 리뷰 메모나 파일별 스테이징·PR은 없다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 개조 구조 실측: 첫 실행 시 `~/.config/herdr-app/`에 `AGENTS.md`(92 KB), `gpui-kit.d.ts`(779 KB), `herdr.d.ts`(30 KB), 내장 JS mod 24개(`agents`, `changes`, `files`, `worktree`, `win98` 등)가 생성됐다. `herdr-app do layout.switch --name win98`과 `herdr-app shot`으로 전체 화면 전환을 직접 확인했다. mod는 샌드박스가 없어 내 권한으로 실행된다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 텔레메트리 실측: Settings → Privacy에서 익명 사용 통계가 기본 ON이며 `"What we send"`로 실제 전송 JSON을 보여 준다. 디스크의 `~/.config/herdr-app/telemetry/today.json`을 열어 보니 실행 시간·스페이스/탭 수·mod 목록만 담고 터미널 내용이나 경로는 없었다. `DO_NOT_TRACK=1` 또는 Privacy 설정으로 끈다. [[cautions-low-2]] 489번. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- CLI 실측: `hc exec -- sh -c 'echo "exec-test"; exit 7'`이 종료 코드 7을 그대로 반환했고 `hc run --bg`가 백그라운드 터미널을 실행했다. Herdr TUI 0.9.5는 긴 HOME 경로(>104B)에서 macOS Unix 소켓 `sun_path` 길이 제한 에러(`local socket name length exceeds capacity of sun_path`)를 냈다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 앱과 TUI는 에이전트·소켓을 공유하지 않는다. 이 노드의 "모바일 앱 없음, diff·브라우저 없음, 텔레메트리 없음"은 was true of Herdr as a whole until 2026-12-05, per 2026-12-02-orca-herdr; 지금은 TUI에만 맞다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- (판정) 오픈소스 경량 앱(211 MB)에 워크트리·diff와 UI 개조를 원하면 Herdr 앱, 아무 터미널·SSH 세션 안에서 붙어야 하면 TUI(19.8 MB). 앱은 0.1대라 macOS 알림 센터(#120)·다중 창(#475)이 아직 없다. 비교는 [[rex]], [[orca]]. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Related

- [[orca]] — 데스크톱 ADE. 비교표와 겹쳐 쓰기.
- [[agent-orchestration]] — 작업판·오케스트레이터와 작업 공간 층 비교.
- [[claude-code]], [[codex]] — pane에서 도는 에이전트와 통합 훅.
- [[agent-skills]] — 에이전트에게 Herdr 사용법을 주는 스킬 파일(`herdr --skill`).
- [[cautions-medium]], [[cautions-low]] — 131, 329~332, 334, 342번.
