---
name: rex
description: Rex(Superlogical). Ghostty의 libghostty 위에 네이티브 터미널 앱(macOS·iOS)과 멀티플렉서 서버(macOS·Linux·FreeBSD·Windows)를 합친 비공개 소스 무료 터미널로, 2026-12-03 공개됐다. 프로그램 상태(OSC 7501)·재개(OSC 7577) 규격, `rex run/wait/capture` CLI, Lua 설정, SSH·내장 Tailscale 원격, git·diff·브라우저가 없다는 점, Docker에서 서버·CLI만 돌린 결과와 Orca·Herdr 앱·Herdr TUI와의 기능 비교가 필요할 때 읽는다.
aliases: ["Rex", "rex", "렉스", "Rex terminal", "Rex by Superlogical", "Superlogical", "superlogical.com/rex", "xterm-rex", "OSC 7501", "OSC 7577", "Program Status Protocol", "Program Resume Protocol", "the multiplexer for all work"]
metadata:
  type: tool
  repo: none
  homepage: https://www.superlogical.com/rex
  license: none
  tags: [AI, 터미널, 에이전트, Claude Code, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-rex-orca-herdr]
  goals: [agent-ops]
  use_when: "(문서 기준) Mac·iPhone을 쓰고 원격 Linux 서버에서 에이전트를 오래 돌릴 때(`rex server install ssh://user@host`, localhost 링크 자동 포워딩). 스크립트가 옆 pane의 명령을 기다려야 할 때(`rex run --wait`·`rex wait`가 종료 코드 3·7을 그대로 전달, 1회)."
  avoid_when: "소스를 확인할 수 있어야 하는 환경(비공개). (문서 기준) 워크트리·diff 리뷰·PR·내장 브라우저를 한 앱에서 원할 때(없음, orca 쪽). Mac·iPhone이 없을 때(Linux·Android 앱 없음, Windows 앱 알파)."
  install_risk: medium
  cost: "Linux arm64 tarball 17.7MB(바이너리 하나), 컨테이너 실행 두 번 합쳐 1분 미만(1회). Mac 앱 자원은 미측정"
  evidence: one-run
---

## Current picture

- Rex는 Superlogical(Mitchell Hashimoto 등 창업)이 만든 터미널로, 문서 정의는 "a native terminal app, built around the libghostty core, with a powerful multiplexer"다. 셸과 프로그램은 Rex 서버가 돌리고 앱은 붙었다 떨어진다. 접두키와 `attach` 명령이 없다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 무료, 계정 없음, 소스 비공개(창업자 HN 답글 "its not open"). 2026-10-05 초대제 베타, 2026-12-03 전체 공개. Server 1.0.1, iOS 1.0.0, Mac 1.0.0(빌드 2275). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 화면 앱은 macOS 15+와 iPhone·iPad(iOS 26+)만 정식이다. Windows 앱은 알파, Linux·Android 앱은 없다. 서버는 macOS·Linux·FreeBSD·Windows. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 직접 돌린 것은 Linux 서버 바이너리 1.0.1뿐이다(`debian:stable-slim` 컨테이너, 읽기 전용 마운트). Mac·iOS 앱은 실행하지 않아 화면·단축키·한글 입력은 문서와 공식 스크린샷 기준이다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 실행 결과: 설정 없이 서버가 Unix 소켓으로 떴고 `tailscale: disabled`였다. `rex run --wait`는 종료 코드 3, `rex wait`는 7을 그대로 돌려줬고 `rex capture`가 `bg-done`을 읽었다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 문서에 있는 `rex send --submit`은 안정판 1.0.1에서 `Error: unknown flag: --submit`이었다(1.0.2-preview.1에 들어온 기능). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 가장 중요한 주의점: 소스가 없어 "텔레메트리 없음" 약속을 코드로 확인할 수 없고, 자체 인증이 없어 접속 경로(SSH·Tailscale)만 믿는다. 재개용 명령은 평문으로 저장된다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

다른 섹션: Verdict, What it is (docs), How to run, Observed results, Sessions and resume (docs), Remote and mobile (docs), Agent status (docs), Automation, Not included, Config and keys (docs), Security and privacy, Compared, Use cases, Related.

## Verdict

- (판정) (문서 기준) 터미널 품질과 원격이 먼저인 Mac 사용자에게 맞다. 원격 서버 설치 한 줄, localhost 링크 자동 포워딩, 스크린샷 붙여넣기 업로드가 근거다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- (판정) 리뷰·PR·브라우저까지 한 앱에서 끝내려는 FE 작업에는 [[orca]]가 낫다. Rex에는 워크트리·diff·리뷰·PR·내장 브라우저가 없다(문서). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- (판정) 아무 터미널·SSH 세션 안에서 붙어야 하면 [[herdr]] TUI다. Rex는 전용 클라이언트가 필요하다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- (판정) install_risk medium: 설치는 DMG나 패키지지만 소스 비공개, Mac 앱의 업데이트 확인을 끌 수 없음, `rex skill setup`이 `~/.claude/settings.json`·`~/.codex/hooks.json`에 훅을 넣는다(문서). [[cautions-low-2]] 487·488번. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## What it is (docs)

- 용어: session > window(앱에서는 tab) > block(앱에서는 pane). CLI·API는 window/block, 앱 UI는 tab/pane을 쓰고 앱의 "window"는 macOS 창이다. 블록은 지금 터미널뿐이다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 터미널: libghostty, 내장 테마 41개, 리가처, Kitty graphics, vi 키 복사 모드(`⇧⌘C`), 스크롤백 터미널당 약 64MiB 고정, 스크롤·선택·검색이 앱 네이티브. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 화면: 탭 위치(위·아래·좌우 사이드바), Best Fit 분할(`⌘↩`), 플로팅 pane(`⌥⌘↩`)과 최소화, Quick Terminal, Undo Close(`⇧⌘T`, 최대 10분), Activity 보기(`⌘.`). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 한글: Mac은 IME 조합 글자를 커서 자리에 표시하고 changelog에 한국어·중국어 입력 관련 수정이 있다. iOS는 2026-11-03 빌드부터 한중일 키보드 지원. 직접 입력해 보지 않았다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 수익 모델은 미공개다. 창업자는 클라이언트·서버를 팔지 않겠다고 했고 기업용 접근 제어와 빌려 쓰는 원격 머신을 방향 예로 들었다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 릴리스 속도: 2026-09-09~12-04에 changelog 릴리스 항목 132개(Mac 39, Server 38, iOS 30, Windows 25). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## How to run

- Mac은 `superlogical.com/rex/download`의 DMG, iOS는 App Store. Linux 서버는 `curl -fsSL https://pkgs.superlogical.com/rex/install.sh | sh`(문서, 실행하지 않음) 또는 tarball. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 실제로 동작한 방법: `https://blob.superlogical.com/download/rex/stable/latest/rex-linux-arm64.tar.gz`를 받아 풀고 `docker run --rm -v <폴더>:/rexbin:ro debian:stable-slim`에서 `rex server start`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 원격 서버(문서): `rex server install ssh://user@host`가 원격 Linux(systemd)에 서버를 깔고 hosts에 추가한다. 실행할 명령을 먼저 보여 주고 확인받는다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- Linux 개인 서버는 로그아웃하면 세션이 죽을 수 있어 `loginctl enable-linger`가 필요하다(`rex server install`이 가능하면 켜 준다, 문서). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Observed results

- `rex version` → `rex 1.0.1`, `api: revision 31 (supports 0 to 31)`, 빌드 2026-12-03T16:21:45Z. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `rex new demo --cwd /tmp` 뒤 `rex ls`에 `demo` 세션, `rex block ls`에 flavor `com.superlogical.terminal.shell`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `rex run -s demo --label tests --split=below --wait -- sh -c '...; exit 3'` → `Error: exit status 3`, 종료 코드 3. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `rex run --label bg --keep-open -- sh -c 'sleep 2; echo bg-done; exit 7'` 뒤 `rex wait bg` → 종료 코드 7, `rex capture -b bg --trim` → `bg-done`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `rex block types`는 블록 5종(shell, fs, tunnel.dial, tunnel.listen, onboarding)을 냈고 `rex config check`는 내장 재개 규칙 8개(claude, codex, copilot, crush, gemini, opencode, pi, vibe)를 냈다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 서버 재시작: `rex server stop` → `rex server start` 뒤 세션 `proj`가 같은 ID로, 창 1개가 복원됐다. `rex capture`에는 새 프롬프트만 있고 이전 출력은 없었다(컨테이너 root, 1회). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `rex server stop --discard` → "Deleted its saved sessions.", 서버 없이 `rex --autostart=false ls` → 종료 코드 4. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Sessions and resume (docs)

- 앱을 닫거나 재시작하면 세션이 히스토리째 그대로다. 서버가 재시작되면 세션·탭·pane·label·ID를 복원하고, pane 안은 Program Resume Protocol(OSC 7577)을 지원하는 프로그램이면 다시 띄우고 아니면 마지막 폴더에서 새 셸이다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 프로그램별 재개(문서 표): Claude Code 됨(`rex skill setup`의 hook 필요), Pi 1.6.1 이후 됨, Codex·OpenCode·Gemini CLI·Copilot CLI·Crush는 규칙만 있고 안 됨. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- `init.lua`의 `rex.set("resume.trust.<프로그램>...")`으로 재개 신뢰 규칙을 조정한다. `--dangerously-skip-permissions`를 빼고 재개하게 할 수 있다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 자동으로 뜬 개인 서버는 마지막 세션과 연결이 닫히고 약 10초 뒤 종료한다. 계속 두려면 `rex server start`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Remote and mobile (docs)

- 원격은 SSH(`ssh://[USER@]HOST`, 시스템 ssh와 기존 키 사용) 또는 내장 Tailscale(`rex server start --tailscale`, 머신에 Tailscale 설치 불필요)이다. 기본은 로컬 Unix 소켓만 듣는다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 자체 인증·인가는 아직 없다: "Rex trusts a caller based only on how they connect today". 인증 시스템은 계획이라고 적는다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 편의 기능: 원격 터미널의 localhost 링크 ⌘-클릭 자동 포워딩, `rex forward`, `rex cp`, `rex open`(`BROWSER=rex-open`), 스크린샷·파일 붙여넣기 업로드, SSH agent 포워딩. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- iOS 앱: QR 페어링, 내장 Tailscale·SSH 클라이언트, 키 바, Composer(사진·파일 첨부). 모바일 푸시 알림은 아직 없다(계획). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Agent status (docs)

- 상태는 프로그램이 OSC 7501(Program Status Protocol)로 직접 보고한다: `idle`, `working`, `done`, `blocked`(kind permission/question/auth), `error`. 화면 스크래핑은 하지 않아 보고하지 않는 프로그램은 상태가 안 보인다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 어떤 에이전트가 OSC 7501을 보내는지의 공식 표는 찾지 못했다. `rex skill setup` 대상은 Claude Code·Codex(skill + hook), OpenCode·Pi(skill). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 알림: macOS 시스템 알림, Dock 배지, 소리를 상태별(Working·Blocked·Error·Done)로 켜고 끈다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- [[herdr]] 앱·core도 같은 OSC 7501·7577을 받아 쓰고 앱 README가 Rex 문서를 링크한다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Automation

- `rex` CLI는 Rex가 여는 모든 터미널의 PATH에 있고 `-s`·`-w`·`-b`로 대상을 고른다. 주요 명령: `new`, `ls`, `run`, `split`, `do`, `send`, `send-key`, `capture`, `wait`, `events`, `api`, `forward`, `cp`, `open`, `server`, `hosts`, `skill`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 종료 코드(문서): 0 성공, 1 실패, 2 잘못된 명령줄, 3 대상 없음, 4 서버 연결 불가. `rex wait`와 `rex run --wait`는 대상 프로그램의 종료 코드를 전달한다(관찰과 일치). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- Lua 5.1 스크립트(`rex do`, `init.lua`), 스스로 문서화하는 서버 API(`rex api list|describe|call`)가 있다. Rex를 조종하는 MCP 서버는 없다(문서). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 작업 분배·보드·예약 실행은 내장되지 않았다. awesome-rex에 241개 항목(rex-crew, bullpen 등)이 있다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Not included

- git·worktree·diff·리뷰·PR 기능이 없다. 공식 스크린샷의 "Git Changes" 탭은 터미널에서 돌린 lazygit이다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 내장 브라우저, 에디터, 사이드바 파일 트리가 없다. Quick Look(`⌘Y`), Insert Path(`⌃⌘I`), Go to Directory가 대신한다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 공식 플러그인 관리자가 없다. 커뮤니티가 rexdiff, git-wt, rexweb, rex-tree, LazyRex 등으로 메운다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Config and keys (docs)

- 설정이 둘로 갈린다: 앱 Settings 창(폰트·테마·알림)과 서버의 `~/.config/rex/init.lua`(키·액션·재개 규칙). `init.lua`는 `rex config reload`를 쳐야 반영되고 앱에서 기록한 단축키가 Lua 바인딩을 이긴다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- Mac 기본 단축키: 팔레트 `⇧⌘P`, 세션 전환 `⌘K`, Go to Anything `⌘P`, 분할 `⌘D`/`⇧⌘D`, 줌 `⇧⌘↩`, 사이드바 `⌘/`, 찾기 `⌘F`. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Security and privacy

- 문서: "Rex doesn't collect telemetry. It has no usage analytics, no crash reporting of its own, and no account or license checks." Mac 앱은 실행 시와 하루 한 번 업데이트 피드를 받고 끌 수 없다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 재개용으로 저장하는 명령은 평문이라 비밀이 들어갈 수 있다(문서: 암호화 계획). `--env` 값도 터미널과 함께 저장된다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- Tailscale 리스너에서는 "A connection to a server can do anything that server can"이고 세분화된 권한이 없다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Compared

- 같은 글의 비교표 기준 넷(Rex, [[orca]], [[herdr]] 앱, [[herdr]] TUI) 모두 앱을 닫아도 에이전트가 돌고 CLI로 pane을 띄우고 기다리고 읽을 수 있다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 재부팅 뒤 대화 복구: Rex는 Claude Code·Pi, Orca는 Session History에서 수동 Resume(18종), Herdr 앱은 문서상 Pi, Herdr TUI는 통합을 깐 18종. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 폰 푸시 알림은 Orca에만 있다. Rex iOS와 Herdr 모바일은 문서에서 푸시를 찾지 못했다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 소스: Rex만 비공개. Orca MIT, Herdr 앱·core·TUI Apache-2.0. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Use cases

- (아이디어) Mac에서 원격 Linux 개발 서버의 에이전트를 돌리고 dev 서버 화면을 링크 클릭으로 연다. SSH 연결은 해 보지 않았다. [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]
- 스크립트에서 `rex run --wait`로 테스트를 옆 pane에 돌리고 실패하면 `rex capture`로 읽는다(CLI 동작은 해 봄). [source: 2026-12-05-rex-orca-herdr | as-of: 2026-12-05]

## Related

- [[orca]], [[herdr]] — 같은 글에서 비교한 에이전트 터미널.
- [[agent-orchestration]], [[claude-code]], [[codex]].
