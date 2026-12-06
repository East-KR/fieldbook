---
name: rex
description: Rex(Superlogical). Ghostty의 libghostty 위에 네이티브 터미널 앱(macOS·iOS)과 멀티플렉서 서버(macOS·Linux·FreeBSD·Windows)를 합친 비공개 소스 무료 터미널로, 2026-12-03 공개됐다. macOS Apple Silicon에 Rex 1.0.0(build 2275, Server 1.0.1)을 직접 설치·실행해 실측한 디스크(204 MB)·메모리(대기 263 MB·4 pane 337 MB), OSC 7501 Activity 보기, GUI 종료 vs 서버 재시작 스크롤백 비교, `rex run/wait/capture` CLI와 Orca·Herdr 앱·Herdr TUI와의 비교가 필요할 때 읽는다.
aliases: ["Rex", "rex", "렉스", "Rex terminal", "Rex by Superlogical", "Superlogical", "superlogical.com/rex", "xterm-rex", "OSC 7501", "OSC 7577", "Program Status Protocol", "Program Resume Protocol", "the multiplexer for all work"]
metadata:
  type: tool
  repo: none
  homepage: https://www.superlogical.com/rex
  license: none
  tags: [AI, 터미널, 에이전트, 오케스트레이션, Claude Code]
  status: tried
  last_verified: 2026-12-06
  sources: [2026-12-06-rex-orca-herdr]
  goals: [agent-ops]
  use_when: "Mac·iPhone을 쓰고 설정 없이 최고급 네이티브 터미널(libghostty)과 원격 Linux 서버 워크플로(한 줄 설치, localhost ⌘-클릭 자동 포워딩)가 먼저일 때. 스크립트가 옆 pane의 명령 종료 코드를 받아야 할 때(`rex run --wait` 종료 코드 3 전달, 1회)."
  avoid_when: "소스를 확인할 수 있어야 하는 환경(비공개). 워크트리·diff 리뷰·PR·내장 브라우저를 한 앱에서 원할 때(없음, orca 쪽). Mac·iPhone이 없을 때(Linux·Android 앱 없음, Windows 앱 알파)."
  install_risk: medium
  cost: "DMG 77 MB · 앱 번들 204 MB · 실측 RSS 대기 263.1 MB / 4 pane 336.6 MB (GUI 223.2 + Server 71.5 + Helper 41.8 MB, 1회)"
  evidence: one-run
---

## Current picture

- Rex는 Superlogical(Mitchell Hashimoto 등 창업)이 만든 네이티브 터미널 앱 + 멀티플렉서 서버로, 2026-12-03 전체 공개됐다. 무료·계정 없음·소스 비공개다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- macOS Apple Silicon에 공식 DMG(77 MB → `/Applications/Rex.app` 204 MB)로 Mac 1.0.0(build 2275)과 내장 Server 1.0.1을 직접 설치해 GUI와 CLI를 모두 실행·캡처했다(`brew install --cask rex-app`도 가능). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 실측 자원(1회): 대기 시 263.1 MB RSS, 4 pane(2탭) 실행 시 336.6 MB RSS(GUI 223.2 + Server 71.5 + Helper 41.8 MB). macOS 소켓은 `~/Library/Application Support/rex/server.sock`이고 기본값은 Unix 소켓 전용(`tailscale: disabled`)이다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 직접 확인한 핵심 기능: 첫 실행 온보딩은 비터미널 네이티브 블록(`com.superlogical.onboarding.onboarding`)으로 떴고, 멀티-pane 분할과 한글 UTF-8·리가처 출력이 선명했다. 표준 OSC 7501 신호(`working 65%`, `blocked:permission`, `done`)를 보내자 Activity 보기(`⌘.`)에 원형 진행률 파이와 권한 대기 카드가 실시간 분류됐고 `rex block call ... program_status` JSON 조회와 일치했다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 세션 유지 실측(1회): `Rex.app` GUI를 완전히 종료(`quit`)해도 `Rex Server`(71.5 MB)가 남아 4개 pane과 스크롤백 출력이 100% 유지됐다. 반면 `rex server stop → start`(재부팅과 동일)에서는 세션·탭·pane ID와 작업 디렉토리(`demo-repo`)가 복원됐으나 이전 스크롤백 출력은 초기화됐다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 확인한 한계·엣지: git·worktree·diff·리뷰·PR·내장 브라우저가 전혀 없다. 안정판 1.0.1에 문서의 `rex send --submit`이 없어 `Error: unknown flag`가 났고, `rex new <같은 이름>`이 중복 세션을 막지 않아 이후 `-s <이름>`이 `ambiguous`로 실패했다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 가장 중요한 주의점: 소스가 비공개라 "텔레메트리 없음" 약속을 코드로 확인할 수 없고, 자체 인증 없이 SSH·Tailscale 연결만 신뢰하며 재개용 명령이 평문 저장된다. [[cautions-low-2]] 487·488번. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Sessions and resume, Remote and mobile (docs), Automation, Not included, Security and privacy, Compared, Use cases, Related.

## Verdict

- (판정) 설정 없이 바로 손에 붙는 네이티브 터미널 품질(libghostty)과 OSC 7501 Activity 보기가 강점이다(실측, 1회). 원격 Linux 서버 워크플로(한 줄 설치, localhost ⌘-클릭 자동 포워딩)를 쓰는 Mac 사용자에게 맞다(원격은 문서 기준). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- (판정) FE 코드 diff 줄 메모·PR·내장 브라우저·22종 관리형 훅·봇까지 한 앱에서 끝내려면 [[orca]]가 낫다. Rex에는 git·diff·리뷰·브라우저가 없다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- (판정) 오픈소스가 필수이고 211 MB 경량 앱에 워크트리·Changes 패널과 UI 개조를 원하면 [[herdr]] 앱, GUI 없이 SSH 점프 서버 안에서 쓰려면 [[herdr]] TUI(19.8 MB)다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- (판정) install_risk medium: 설치는 DMG 또는 Homebrew Cask지만 소스 비공개, Mac 앱 업데이트 확인 끌 수 없음, 자체 인증 부재, 재개 명령 평문 저장. [[cautions-low-2]] 487·488번. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## What it is

- 구조: 호스트 → 세션 → 탭(CLI에서는 window) → pane(CLI에서는 block). 비터미널 블록 5종(`shell`, `fs`, `tunnel.dial`, `tunnel.listen`, `onboarding`)을 `rex block types`로 확인했다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 플랫폼: macOS 15+, iPhone·iPad(iOS 26+) 정식. Windows 앱 알파, Linux·Android 앱 없음. 서버는 macOS·Linux·FreeBSD·Windows. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 에이전트를 감싸지 않아 원본 실행 플래그를 그대로 유지한다. 상태는 OSC 7501로 직접 보고할 때만 Activity 보기(`⌘.`)에 표시된다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## How to run

- macOS 설치: `superlogical.com/rex/download`의 `Rex-1.0.0-2275.dmg`(77 MB) 또는 `brew install --cask rex-app`. 번들 안 CLI는 `/Applications/Rex.app/Contents/Helpers/Rex Server.rex/Contents/MacOS/rex`. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 원격 Linux 서버(문서): `rex server install ssh://user@host` 한 줄로 원격 systemd 서버 설치·등록. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Observed results

- `rex version` → `rex 1.0.1`, `api: revision 31 (supports 0 to 31)`, built `2026-12-03T16:21:45Z`. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `rex run -s fieldbook-lab --label test-run --split=right --wait -- sh -c 'echo "..."; exit 3'` → `Error: exit status 3`, 종료 코드 3을 그대로 반환(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `rex send -s fieldbook-lab --submit 'echo hi'` → 안정판 1.0.1에서 `Error: unknown flag: --submit`(1.0.2-preview.1에서 추가). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `rex block call -s fieldbook-lab -b builder program_status` → OSC 7501로 송출한 `state: "working"`, `progress: 65`, `app: "claude"`, `msg: "Running Vitest suite (14/22)"`를 JSON으로 반환했고 GUI Activity 보기에 동일하게 표시됐다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 동명 세션 중복: `rex new fieldbook-lab`을 두 번 호출하면 둘 다 생성되어 이후 `-s fieldbook-lab`이 `Error: session target "fieldbook-lab" is ambiguous`로 실패했다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `rex config check` → `~/.config/rex/init.lua` 없음 상태에서도 내장 재개 규칙 8개(claude, codex, copilot, crush, gemini, opencode, pi, vibe) 확인. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Sessions and resume

- 앱 종료(`osascript -e 'tell application "Rex" to quit'`): `Rex Server`(71.5 MB)가 살아 남아 `rex capture`에 이전 출력이 그대로 남았고 앱 재실행 시 즉시 복구됐다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 서버 재시작(`rex server stop` → `rex server start`): 세션 `fieldbook-lab`, 탭 2개(`agents-split`, `qa-done`), pane 4개가 같은 ID와 작업 디렉토리로 돌아왔으나 이전 스크롤백 출력은 사라지고 새 zsh 프롬프트로 초기화됐다(macOS 1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 재부팅 뒤 에이전트 대화 복구(문서): OSC 7577 기반이며 현재 Claude Code(훅 필요)와 Pi만 동작한다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Remote and mobile (docs)

- SSH(`ssh://user@host`)와 내장 Tailscale 지원, 원격 터미널의 localhost 링크 ⌘-클릭 자동 포워딩, 스크린샷 붙여넣기 업로드. 외부 원격 호스트 연결은 직접 실행하지 않았다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- iPhone·iPad 앱(QR 페어링·Tailscale·SSH). 모바일 푸시 알림은 아직 없다(계획). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Automation

- `rex` CLI(30여 최상위 명령: `new`, `ls`, `run`, `split`, `do`, `send`, `send-key`, `capture`, `wait`, `block`, `api`, `server` 등)와 Lua 5.1(`init.lua`, `rex do`) 지원. MCP 서버는 없다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Not included

- git worktree, diff 뷰어, 코드 리뷰, PR, 이슈 트래커, 내장 브라우저, 에디터, 파일 트리, 내장 오케스트레이션·봇이 없다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Security and privacy

- 문서상 텔레메트리·분석·크래시 보고·계정 없음. 단 비공개 소스라 코드 검증 불가이며 Mac 앱 하루 1회 업데이트 확인은 끌 수 없다. [[cautions-low-2]] 487·488번. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 자체 인증·인가가 없어 SSH·Tailscale 연결만 신뢰하며 재개용 명령은 평문 저장된다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Compared

- 같은 Apple Silicon Mac 실측 RSS: [[herdr]] TUI 서버 19.8 MB < [[herdr]] 앱+core 211.4 MB(2 pane) < Rex+Server 336.6 MB(4 pane) < [[orca]] 앱 코어 1,041.2 MB(실사용 전체 2,418.9 MB). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- Rex와 [[herdr]] 앱은 동일한 OSC 7501 표준 신호를 실시간 수신·표시함을 실측 확인했다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Use cases

- (아이디어) Mac에서 원격 Linux 개발 서버의 에이전트를 오래 돌리고 localhost ⌘-클릭으로 dev 서버를 연다(로컬 GUI·CLI까지 검증, SSH 연결 미실행). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- (해 봄) 스크립트에서 `rex run --wait`로 옆 pane 명령의 종료 코드를 받고 `rex block call program_status`로 OSC 7501 상태를 읽는다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Related

- [[orca]], [[herdr]] — 같은 글에서 직접 설치·비교한 에이전트 터미널.
- [[agent-orchestration]], [[claude-code]], [[codex]].
