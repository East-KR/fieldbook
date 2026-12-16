---
name: orca
description: Orca(stablyai/orca). Claude Code·Codex 같은 코딩 에이전트를 작업마다 git worktree·에이전트 터미널·브라우저 탭에 붙여 나란히 돌리는 데스크톱 ADE(Electron)로, diff 리뷰·커밋·PR, `orca` CLI, SSH·Remote Orca Server·Cloud VM, 모바일 앱, 봇·자동화·오케스트레이션을 한 앱에 넣었다. 작성자가 쓰는 앱이라 실행하지 않고 CLI 도움말과 공식 문서로만 정리한 사실(세션 유지 범위, 기본 전권 실행 플래그, 텔레메트리, 모바일 페어링 권한)과 Herdr와의 비교·겹쳐 쓰기가 필요할 때 읽는다.
aliases: ["orca", "Orca", "stablyai/orca", "Orca IDE", "orca-ide", "orca.dev", "onorca.dev", "오르카", "Orca ADE"]
metadata:
  type: tool
  repo: stablyai/orca
  homepage: https://orca.dev
  license: MIT
  tags: [AI, 에이전트, 오케스트레이션, 터미널, Claude Code]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-02-orca-herdr, 2026-12-01-elephant-goldfish-model, 2026-12-01-thinkrail, 2026-12-06-rex-orca-herdr, 2026-12-16-skydive]
  goals: [agent-ops]
  use_when: "코딩 에이전트 여러 개를 작업마다 git worktree·터미널·내장 브라우저 탭으로 나눠 돌리고 diff 줄 메모(Annotate AI Diff)·PR·22종 관리형 훅·오케스트레이션·봇까지 한 앱에서 끝내고 싶을 때."
  avoid_when: "기본 권한 우회 플래그를 Manual로 바꾸기 전에 사내 레포에서 쓸 때(Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`가 기본). 200~340 MB급 경량 네이티브 터미널이나 SSH 점프 서버 환경이 주라면 rex 또는 herdr."
  install_risk: high
  cost: "앱 번들 637 MB · 실사용 중 `orca diagnostics memory` 앱 코어 1,041.2 MB(Main 339.1 + Renderer 340.7 + Other 361.4 MB) / 전체 23 프로세스 RSS 2,418.9 MB (1회)"
  evidence: one-run
---

## Current picture

- 데스크톱 ADE다. 문서는 "a desktop IDE for running multiple AI coding agents side by side"라 소개하고, 작업 하나에 git worktree 하나, 에이전트 터미널, 브라우저 탭이 붙는다. diff 리뷰·커밋·PR, `orca` CLI, SSH 호스트·Remote Orca Server·Cloud VM, iOS·Android 앱(베타), 봇·자동화·오케스트레이션까지 앱 하나에 있다. MIT, ★150,280(2026-12-02). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 해 본 범위: 실행하지 않았다(reference-only). 작성자가 작업에 쓰는 Orca라서 워크트리·터미널·탭을 만들거나 닫지 않기로 했고, 설치된 1.4.286의 `orca --version`과 `--help`류 도움말만 봤다. 나머지는 레포 문서 소스(`docs/site/content/docs`, main ec56b6a)다. onorca.dev/docs는 orca.dev/docs로 넘어간다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 세션 유지(문서): 백그라운드 데몬이 PTY를 들고 있어 Cmd-Q, 업데이트 재시작, 앱 크래시에도 에이전트가 계속 돈다. 재부팅이면 프로세스는 끝나고 레이아웃·스크롤백만 돌아온다. SSH 워크트리는 원격 relay가 PTY를 들고 "Keep terminals alive until reset"이 기본이다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 가장 중요한 주의점: 지원 에이전트를 기본으로 전권 플래그로 띄운다(Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`, "the worktree itself is the sandbox"). [[cautions]] 6번(문서). 모바일 페어링 권한은 [[cautions-medium]] 130번, 텔레메트리는 132번, SSH relay는 [[cautions-low]] 340번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Herdr를 Orca 터미널 안에서 돌리는 사람이 있다(이슈 여러 건, 공식 통합 없음). 비교표와 방법·이점·대가는 아래 Compared with Herdr, Herdr inside Orca와 [[herdr]]. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Fieldbook의 분석 에이전트 자체가 Orca 안의 Claude Code 에이전트로 돌았다(elephant-goldfish-model·thinkrail 원문의 환경 줄). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

다른 섹션: Verdict, What it is (docs), CLI (help), Agent state and launch (docs), Remote and mobile (docs), Telemetry (docs), Compared with Herdr, Herdr inside Orca, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) (문서 기준) 작업 공간 층의 데스크톱 ADE다: 에이전트마다 워크트리·터미널·브라우저 탭을 붙이고 diff 메모·커밋·PR·Design Mode로 FE 일의 뒷부분을 앱 안에서 끝내는 쪽이 강하다는 것이 원문의 판단이다. 실행하지 않고 1.4.286의 `--help`류 도움말과 레포 문서 소스만 봤다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) (문서 기준) [[herdr]]와 견주면 Orca는 리뷰·브라우저·모바일 앱이 있고, Herdr는 가볍고(서버 RSS 25,440KB, 관찰) 어느 터미널에서나 돌며 `agent wait`로 에이전트끼리 기다리게 한다. 원문은 에이전트 두세~다섯 개를 돌리는 FE 개발자에게 Orca 하나로 시작하고 SSH 서버의 오래 도는 세션은 Herdr를 서버 쪽에 두라고 본다([[agent-orchestration]]). 겹쳐 쓰면 입력 충돌과 `ORCA_*` 상속이 생긴다([[cautions-low]] 336·337번). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) (문서 기준) 상태는 OSC 제목과 Orca가 관리하는 훅으로 판단해, 에이전트 선택 상자로 띄우지 않은 바이너리는 못 알아볼 수 있고 Herdr pane 안의 에이전트도 모를 것이다(추정). 자원 사용·훅 동작은 재지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) install_risk high(기준 1, 문서 기준): 지원 에이전트를 기본으로 전권 플래그(Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`)로 띄우고 "the worktree itself is the sandbox"라 설명하지만 워크트리는 OS 샌드박스가 아니다([[cautions]] 6번). 그 밖에 익명 사용 텔레메트리 기본 켜짐([[cautions-medium]] 132번), 짝지은 모바일 앱의 파일 읽기·터미널 입력(130번), 앱을 닫아도 남는 SSH relay 원격 세션([[cautions-low]] 340번). 낮추는 법: 사내 레포 전에 Settings → Agents의 launch arguments에서 플래그를 빼고, Settings → Privacy나 `ORCA_TELEMETRY_DISABLED=1`, (아이디어) 사내 코드 호스트는 폰과 짝짓지 않는다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (판정) 비용은 재지 않았다(실행 안 함). 레포 `--depth 1` 클론만 479MB였다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## What it is (docs)

- 워크트리가 기본 단위다: 시작 ref 고르기, `.worktreeinclude`·공유 폴더, 지우면 폴더와 브랜치를 함께 지운다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 터미널은 VS Code와 같은 xterm.js다. 분할, 링크 팝오버, Copy Context, 붙여넣은 이미지 칩이 있다. Cmd-T로 워크트리의 새 터미널 탭을 연다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 리뷰: diff 뷰어, 바뀐 줄 메모를 에이전트에게 보내기, 커밋·PR 초안, 실패한 체크를 에이전트에게 되돌리기. 브라우저: 워크트리마다 브라우저 탭, Design Mode(요소를 골라 에이전트 채팅에 붙이기)(문서·README). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 자동화: Automations(예약 프롬프트), Bots(Slack·Linear·GitHub에서 부르기, 스케줄·트리거), 코디네이터가 워커를 띄우는 오케스트레이션(문서·도움말). 실험 기능 휴면은 끝난 에이전트를 `claude --resume` 등으로 다시 띄운다(문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 플랫폼: macOS·Windows·Linux 데스크톱, iOS·Android 앱(README). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## CLI (help)

- `/Applications/Orca.app/Contents/Resources/bin/orca`는 셸 스크립트 런처다. `orca --version` → `1.4.286`. `--help`의 명령 줄은 28묶음 249줄(워크트리, 터미널, 오케스트레이션, 브라우저 자동화, 컴퓨터 사용, 모바일 에뮬레이터, 봇의 Slack·Gmail·캘린더 명령 등). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- `orca terminal create [--worktree <selector>] [--title <name>] [--command <text>]`: "Creates a visible terminal tab without switching focus when possible". `orca terminal wait --for exit|tui-idle`은 Herdr `agent wait`에 해당한다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- `orca serve`: 창 없는 런타임 서버, 기본 포트 6768, localhost·LAN·Tailscale 주소를 받고, `--grant-desktop-control` 없이는 짝지은 클라이언트가 이 맥의 화면(`orca computer`)을 조종하지 못한다(도움말). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- `orca agent hooks status|on|off`: Orca가 관리하는 에이전트 상태 훅을 켜고 끈다(도움말·문서). 훅이 정확히 어느 파일에 들어가는지는 확인하지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Agent state and launch (docs)

- 상태는 OSC 제목과 에이전트 훅으로 판단한다(working, 입력 대기, done, idle 등). 에이전트 선택 상자로 띄우지 않고 손으로 친 바이너리는 못 알아볼 수 있다. Orca 터미널에는 `ORCA_PANE_KEY`, `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_ENDPOINT` 같은 변수가 붙고, 훅은 이 값으로 탭을 찾는다(소스 `src/main/devin/hook-service.ts`는 `ORCA_PANE_KEY`가 없으면 보고하지 않음). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 기본 실행 플래그: 지원 에이전트를 전권 플래그로 띄운다. Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`. "The intent is that the worktree itself is the sandbox". Settings → Agents의 launch arguments에서 바꾼다. 공식 README의 Split Anything 그림에도 "bypass permissions on"이 보인다. [[cautions]] 6번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Remote and mobile (docs)

- SSH 워크트리: Settings → SSH에 호스트를 넣고 Run on으로 고르면 Orca가 첫 연결 때 원격에 relay를 설치하고 그 위에서 git worktree와 터미널을 연다. 원격 PTY는 relay가 들고 "Keep terminals alive until reset"이 기본이라 노트북 앱을 닫아도 남는다. [[cautions-low]] 340번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Remote Orca Server(`orca serve`)와 Cloud VM 레시피도 있다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 모바일 앱(베타): 상태 보기, 답장, Chat UI, 푸시 알림, 커밋. 페어링은 "not an enterprise read-only or per-repository sandbox"라 짝지은 폰은 파일을 읽고 터미널에 입력할 수 있다. [[cautions-medium]] 130번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Telemetry (docs)

- 익명 사용 텔레메트리(PostHog, 미국 리전)가 기본으로 켜져 있다. 프롬프트·출력·경로는 보내지 않는다고 적는다. Settings → Privacy, `ORCA_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`로 끈다. 전송은 관찰하지 않았다. [[cautions-medium]] 132번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Compared with Herdr

| | Orca | [[herdr]] |
| --- | --- | --- |
| 층 | 데스크톱 ADE(Electron + PTY 데몬 + CLI) | 터미널 런타임(Rust 바이너리, 서버 + TUI) |
| 워크트리 | 기본 단위 | 있으면 쓰는 기능(`herdr worktree create`) |
| 상태 감지 | OSC 제목 + Orca 훅 | 프로세스·화면 매니페스트·통합·자체 보고 |
| 재시작·끊김 | 앱 종료·크래시는 데몬이 견딤, 재부팅이면 프로세스 끝 | 클라이언트를 떼도 유지, 서버 재시작이면 레이아웃과 통합 에이전트의 대화만 |
| 원격 | SSH relay, Remote Orca Server, Cloud VM | `ssh` 뒤 `herdr`, `herdr --remote`, `herdr machine add` |
| 모바일 | iOS·Android 앱 | 폰 SSH 앱의 TUI |
| 리뷰·브라우저 | diff·메모·PR, 브라우저 탭·Design Mode | 없음 |
| 에이전트 실행 기본값 | 전권 플래그 | 감싸지 않음 |
| 라이선스 | MIT | Apache-2.0 |

- 표는 원문의 기능 비교표를 줄인 것이다. Orca 칸은 모두 문서·도움말, Herdr 칸은 문서와 가짜 에이전트 실행 결과다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 원문의 판단: Orca는 diff 리뷰·브라우저·워크트리가 FE 일의 뒷부분을 앱 안에서 끝내 주는 쪽이 강하고, Herdr는 가볍고 어디서나 돌며 떼었다 붙이기와 에이전트 간 조율 API가 강하다. HN에는 "herdr를 쓰다가 Orca로 완전히 갈아탔다"(2026-10-01), "너무 무겁고 느려서 herdr로 옮겼다"(2026-10-30), "UI 버그가 많다"(2026-11-04) 같은 댓글이 있다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Herdr inside Orca

- 실제로 쓰는 사람이 있다: Orca #32268("I use Herdr in Orca's terminal", 우클릭 메뉴 겹침), #32566, #38551(Chat UI도), #22959(접두키), #23215(Ctrl+Space), #15502 댓글(붙여넣기). 공식 통합은 없다(#10397 not_planned). 서드파티 `orca-link`, herdr-orca-mirror. 자세한 근거와 절차는 [[herdr]]의 같은 섹션. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Orca 쪽에서 보이는 것(추정): Herdr 클라이언트가 바깥 제목을 `<호스트>: <워크스페이스>`로 써서(관찰) Orca는 그 탭을 에이전트로 알아보지 못할 것이고, 휴면·세션 기록·Chat UI·모바일 목록은 Herdr pane 안의 에이전트를 모를 것이다. Herdr pane에서 손으로 띄운 `claude`에는 Orca의 기본 전권 플래그가 붙지 않는다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- Orca 변수 상속: Herdr pane은 서버를 처음 띄운 Orca 탭의 `ORCA_*`를 물려받는다(가짜 값으로 관찰). [[cautions-low]] 337번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Limits and gotchas

- 이번 글의 Orca 사실은 모두 문서·도움말 기준이다. 상태 표시·훅 동작·자원 사용은 재지 않았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 원문 기준으로 Orca의 터미널 기능(링크 팝오버, Copy Context, 이미지 칩)은 안에서 도는 TUI 멀티플렉서의 pane 단위로는 동작하지 않을 것이다(추정). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Security and privacy

- [[cautions]] 6번: 기본 전권 실행 플래그(문서). 승인 우회 플래그로 띄우는 도구 패턴의 넷째 도구다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[cautions-medium]] 130·132번(모바일 페어링 권한, 텔레메트리), [[cautions-low]] 336·337·340번(Herdr를 안에서 돌릴 때의 입력 충돌과 변수 상속, SSH relay). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Use cases

- (아이디어) 레거시 화면 이관: 화면 묶음마다 워크트리, 같은 워크트리의 브라우저 탭으로 to-be 확인, diff 메모로 되돌리기. 실행 플래그부터 바꾼다. [[legacy-modernization]] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) SSH 개발 서버의 긴 작업은 서버 쪽 Herdr 세션에 두고 Orca는 SSH 워크트리로 리뷰만. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 원문의 추천: 에이전트 두세 개에서 다섯 개를 돌리는 FE 개발자는 Orca 하나로 시작하고, 시작 전에 Settings → Agents의 기본 전권 플래그와 텔레메트리를 확인한다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Update 2026-12-06 (hands-on CLI & diagnostics)

- 실행 중인 1.4.291(`/Applications/Orca.app`, 번들 637 MB, ★158,574)에서 기존 워크스페이스를 건드리지 않는 범위로 CLI와 진단을 직접 실행했다. was 1.4.286 until 2026-12-05, per 2026-12-02-orca-herdr. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `orca --help` 하위 명령은 310개다. `orca agent hooks status --json`으로 Claude Code(`~/.claude/settings.json`), Codex(`~/.codex/hooks.json`), Cursor, Amp, Antigravity, Copilot, Kimi, Hermes 등 22종 에이전트 훅을 런타임이 자동 관리하는 것을 확인했다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `orca diagnostics memory --json` 실측(다수 워크트리 열린 실사용 중 1회): 앱 코어 1,041.2 MB(Main 339.1 + Renderer 340.7 + Other 361.4 MB), `ps -eo rss` 전체 23개 프로세스 합계 2,418.9 MB(2.42 GB). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- `orca terminal create --title "fieldbook-probe" --command "..." --json` → `orca terminal read --terminal <handle> --screen --json` → `orca terminal close --terminal <handle> --tab --json`을 직접 실행해 한글 출력, `source: "screen"` 프레임 읽기, `tailRows` 메타데이터, 커서 페이징을 확인했다. 대화형 셸 탭이라 명령 종료 뒤에도 `status: "running"`으로 남는다(1회). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 문서가 권한 기본값에 경고를 단다: "A worktree is an isolated checkout, not a security sandbox", Settings → Agents → Agent Permissions에서 Manual 권장. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 재부팅하면 에이전트 프로세스는 끝나고 워크트리·탭·분할·스크롤백만 돌아온다. 대화는 Agent Session History에서 수동 Resume(18종). [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 텔레메트리는 새 설치에서 PostHog 익명 통계가 기본 ON이며 Settings → Privacy나 `DO_NOT_TRACK=1`, `ORCA_TELEMETRY_DISABLED=1`로 끈다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]
- 넷 비교([[rex]], [[herdr]] 앱·TUI)에서 줄 메모 리뷰(Annotate AI Diff), PR, 내장 브라우저·Design Mode, 예약 자동화·봇, 폰 푸시는 Orca에만 있다. [source: 2026-12-06-rex-orca-herdr | as-of: 2026-12-06]

## Related

- [[herdr]] — 터미널 런타임. 비교와 겹쳐 쓰기.
- [[agent-orchestration]] — 작업판·협업 공간·오케스트레이터와 작업 공간 층의 비교.
- [[claude-code]], [[codex]] — Orca가 띄우는 에이전트와 기본 플래그.
- [[thinkrail]] — 작업마다 git worktree를 만드는 다른 도구.
- [[cautions]] — 6번과 승인 우회 플래그 패턴, [[cautions-medium]] 130·132번, [[cautions-low]] 336·337·340번.
- [[skydive]] — `orca computer`(앱 창 접근성 스냅숏 + 스크린샷, 요소 번호나 좌표로 배경 조작)를 Skydive·Claude computer use·브라우저 자동화와 같은 표에 놓고 비교했다(도움말 기준, 실행 안 함). [source: 2026-12-16-skydive | as-of: 2026-12-16]
