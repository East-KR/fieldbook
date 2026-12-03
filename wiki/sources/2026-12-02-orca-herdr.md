---
name: 2026-12-02-orca-herdr
description: "원문 글: Orca와 Herdr: 데스크톱 ADE와 터미널 런타임, 그리고 Orca 안에서 Herdr 돌리기. Orca는 작업마다 워크트리·에이전트 터미널·브라우저 탭을 주는 데스크톱 앱이고, Herdr는 어느 터미널에서나 에이전트 pane을 살려 두고 상태를 알려 주는 Rust 바이너리예요. 둘은 사는 층이 달라서 Herdr를 Orca 터미널 안에서 돌리는 사람도 있어요."
metadata:
  type: "article"
  title: "Orca와 Herdr: 데스크톱 ADE와 터미널 런타임, 그리고 Orca 안에서 Herdr 돌리기"
  date: "2026-12-02"
  repo: "stablyai/orca"
  tags: ["AI", "에이전트", "오케스트레이션", "터미널", "Claude Code", "문서 정리"]
  reading_minutes: 34
  byline: "2026년 12월 2일 읽는 데 34분 github.com/stablyai/orca github.com/herdrdev/herdr Orca 1.4.286 (main ec56b6a) · herdr 0.9.5 (master e8d7d97)"
  human_page: "../../site/2026-12-02-orca-herdr.html"
---

# Orca와 Herdr: 데스크톱 ADE와 터미널 런타임, 그리고 Orca 안에서 Herdr 돌리기

Orca는 작업마다 워크트리·에이전트 터미널·브라우저 탭을 주는 데스크톱 앱이고, Herdr는 어느 터미널에서나 에이전트 pane을 살려 두고 상태를 알려 주는 Rust 바이너리예요. 둘은 사는 층이 달라서 Herdr를 Orca 터미널 안에서 돌리는 사람도 있어요.

## 세 줄 요약

- **Orca**(MIT, ★150,280)는 데스크톱 ADE예요. 작업마다 git worktree, 에이전트 터미널, 브라우저 탭을 주고 diff 리뷰·커밋·PR, `orca` CLI, SSH·원격 서버, 모바일 앱, 봇·자동화까지 앱 하나에 넣었어요. **Herdr**(Apache-2.0, ★53,866)는 터미널 런타임이에요. 어느 터미널에서나 띄우는 Rust 바이너리 하나로, 서버가 pane을 들고 있어 화면을 떼어도 에이전트가 계속 돌고, pane마다 working·blocked·idle을 알려 주고, CLI와 소켓 API로 에이전트끼리 서로를 기다리게 해요.
- Herdr 0.9.5는 공식 릴리스 바이너리(sha256 일치)를 가짜 HOME에서 돌렸어요. 가짜 에이전트 셋의 상태가 그대로 구분됐고(`agent wait --until blocked` 1.08초), Ctrl+B q로 화면을 뗀 8초 동안 바쁜 pane은 step 9에서 18까지 계속 돌았어요. 서버는 뜨자마자 `herdr.dev`에 업데이트 확인과 감지 규칙 확인을 한 번씩 시도했어요(가로채서 막음). Orca는 제가 지금 쓰고 있는 앱이라 CLI 도움말과 공식 문서로만 봤어요.
- Herdr를 Orca 안에서 돌리는 사람은 실제로 있어요. Orca 이슈에 "I use Herdr in Orca's terminal" 같은 보고가 여러 건 있고, 주제는 우클릭 메뉴 겹침, 접두키, 키보드 프로토콜이에요. 얻는 것은 Orca의 리뷰·브라우저·모바일 위에 Herdr의 떼었다 붙이는 세션과 pane 상태를 얹는 것이고, 대가는 상태 표시 두 겹, 겹치는 기능, 입력 충돌, 그리고 Orca 환경변수가 Herdr pane으로 엉뚱하게 넘어가는 점이에요(가짜 값으로 확인). 에이전트 몇 개를 돌리는 FE 개발자라면 Orca 하나로 시작하고, SSH 서버에서 오래 도는 세션이 필요할 때 Herdr를 서버 쪽에 두기를 권해요.

> **주의: 이 글은 일부만 직접 실행하고, 나머지는 공식 문서와 공개 이슈로 정리했어요**
>
> Herdr는 공식 릴리스 바이너리를 가짜 HOME과 가상 터미널(pty) 안에서 돌렸고, 진짜 Claude Code·Codex 대신 직접 만든 가짜 에이전트 스크립트를 썼어요. Orca는 제가 지금 작업에 쓰고 있는 앱이라서 워크트리·터미널·탭을 만들거나 닫지 않기로 했어요. 그래서 `orca --help` 같은 읽기 전용 도움말과 공식 문서(레포의 `docs/site` 소스, orca.dev/docs와 같은 내용)만 봤어요. "Orca 안의 Herdr"도 실제 Orca 터미널에서는 해 보지 않았고, 공개 이슈·서드파티 도구·Herdr 실행 결과(가짜 Orca 환경변수)로 정리했어요. 그림은 두 프로젝트의 공식 이미지, 직접 그린 구조도, 실행 화면을 텍스트로 바꾼 캡처예요.

Fieldbook에서는 여러 에이전트를 한곳에서 다루는 도구로 [Paperclip](2026-12-01-paperclip.html)(조직도·예산)과 [OpenAgents](2026-12-01-openagents.html)(사람과 에이전트가 같은 스레드)를 봤어요. 이번 둘은 그보다 한 층 아래, 에이전트가 실제로 도는 터미널과 작업 공간 쪽이에요. 저도 Orca에서 에이전트를 돌리고 있어서 두 가지가 궁금했어요. Orca와 Herdr는 어떻게 다른가, 그리고 Herdr를 Orca 안에서 돌린다는 사람들은 어떻게 하고 무엇이 좋은가.

해커뉴스 댓글만 봐도 둘은 자주 같이 나와요. "herdr를 쓰다가 Orca로 완전히 갈아탔다"(2026-10-01), "Orca는 너무 무겁고 느려서 herdr로 옮겼다"(2026-10-30), "Orca가 VS Code라면 herdr는 Sublime Text 같다"(2026-07-29). 같은 문제, 그러니까 에이전트 여러 개를 놓치지 않고 돌리는 문제를 다른 층에서 풀었기 때문이에요. FE 개발자는 diff를 꼼꼼히 보고 브라우저로 화면을 확인하는 일이 많아서, 그 일을 어느 층이 맡는지가 고르는 기준이 돼요.

## 두 도구는 사는 층이 달라요

Orca 문서는 자신을 "a desktop IDE for running multiple AI coding agents side by side"라고 소개해요. 작업 하나에 git worktree 하나, 에이전트 터미널, 브라우저 탭이 붙고, diff 리뷰와 커밋·PR까지 앱 안에서 해요. 터미널은 VS Code와 같은 xterm.js이고, 백그라운드 데몬이 PTY를 들고 있어서 Cmd-Q로 앱을 꺼도 에이전트는 계속 돌아요.

Herdr README의 한 줄은 "the runtime your coding agents live on"이에요. 문서는 "terminal workspace manager"라고 정의해요. 백그라운드 서버가 pane과 프로세스를 들고, 터미널 UI(클라이언트)는 붙었다 떨어졌다 해요. tmux와 같은 자리에 있지만 pane 안의 에이전트를 알아보고 그 상태를 사이드바로 올려 준다는 점이 달라요. Electron 없이 바이너리 하나라 Ghostty, VS Code 터미널, 폰의 SSH 앱 어디서든 돌아요.

그래서 둘은 서로를 대신하기보다 쌓여요. Orca의 터미널 탭은 그냥 터미널이니 그 안에서 `herdr`를 띄울 수 있어요. 아래 그림이 세 가지 배치예요.

*[그림] 직접 그린 구조도. 왼쪽부터 Orca만, Herdr만, Orca 터미널 안의 Herdr예요. "추정"은 실제 Orca 터미널에서 해 보지 않은 부분이에요.*

*[그림] Orca의 분할 화면. 에이전트, 브라우저, dev 서버 터미널, diff를 한 워크트리에 나란히 둬요. Claude 칸 아래 "bypass permissions on"이 보여요(뒤의 주의점 참고). 출처: Orca 공식 README (Split Anything)*

*[그림] Herdr 공식 스크린샷. 왼쪽 사이드바에 워크스페이스(herdr, pi-extensions)와 에이전트 상태(pi idle, claude working)가 있고, 오른쪽 pane에서 Claude Code가 돌아요. 라이트 버전이 없어 원본을 줄여 썼어요. 출처: Herdr 공식 레포 assets/screenshot.png*

## 기능 비교표

문서로 확인한 것은 (문서), 이번에 실행해서 본 것은 (관찰), 소스 코드에서 읽은 것은 (코드)로 적었어요. Orca 칸은 Orca 1.4.286의 CLI 도움말과 레포 문서(main ec56b6a), Herdr 칸은 0.9.5 문서(레포의 `docs/versions/0.9.5`)와 실행 결과 기준이에요.

|  | Orca | Herdr |
| --- | --- | --- |
| 형태 | 데스크톱 앱(Electron) + PTY를 드는 백그라운드 데몬 + `orca` CLI. 창 없이 도는 `orca serve`도 있음 (문서·도움말) | Rust 바이너리 하나(macOS arm64 22,536,176바이트). 서버 + TUI 클라이언트 (관찰) |
| 워크트리 | 기본 단위. 작업마다 git worktree, 시작 ref 고르기, `.worktreeinclude`·공유 폴더, 지우면 폴더와 브랜치를 함께 지움 (문서) | 있으면 쓰는 기능. `herdr worktree create`가 `~/.herdr/worktrees/<repo>/<branch>`에 만들고 워크스페이스로 묶음 (관찰, 가짜 HOME 아래에 생김) |
| 에이전트 상태 감지 | OSC 제목과 Orca가 설치하는 에이전트 훅으로 working, 입력 대기, done, idle 등. 손으로 친 바이너리는 못 알아볼 수 있어 에이전트 선택 상자로 띄우라고 함 (문서) | 프로세스 감지 + 화면 매니페스트 규칙 + 선택 통합 + 에이전트의 자체 보고로 working·blocked·done·idle·unknown (문서). 자체 보고로 셋을 구분했고 blocked가 워크스페이스로 올라감 (관찰) |
| 재시작·끊김 뒤 | Cmd-Q, 업데이트 재시작, 앱 크래시에도 데몬이 에이전트를 살려 둠. 재부팅이면 프로세스는 끝나고 레이아웃·스크롤백만 돌아옴. 실험 기능 휴면은 끝난 에이전트를 `claude --resume` 등으로 다시 띄움 (문서) | 클라이언트를 떼도 서버가 계속 돌림 (관찰: 뗀 8초 동안 step 9 → 18). 서버가 재시작되면 프로세스는 끝나고 레이아웃이 돌아오며, 통합을 깐 에이전트는 대화를 이어 받음(기본 켜짐) (문서) |
| 원격·SSH | SSH 호스트에 작은 relay를 깔고 원격 PTY를 relay가 들고 있어 노트북을 닫아도 유지("Keep terminals alive until reset" 기본). Remote Orca Server(`orca serve`), Cloud VM 레시피 (문서) | `ssh host` 뒤 `herdr`(tmux식), `herdr --remote host`(UI만 로컬), `herdr machine add`로 여러 머신을 한 창에. 원격에 herdr가 없으면 물어보고 `~/.local/bin/herdr`에 설치 (문서) |
| 모바일 | iOS·Android 앱(베타). 상태 보기, 답장, Chat UI, 푸시 알림, 커밋. 페어링한 폰은 파일 읽기·터미널 입력 권한을 가짐 (문서) | 앱 없음. 폰의 SSH 앱에서 `herdr`를 붙이면 좁은 화면에 맞춘 TUI (문서) |
| 자동화 | Automations(예약 프롬프트), Bots(Slack·Linear·GitHub에서 부르기, 스케줄·트리거), 코디네이터가 워커를 띄우는 오케스트레이션 (문서·도움말) | 0.9.5 문서에 내장 스케줄러는 없음. 스크립트·에이전트가 CLI로 조율(`agent wait`, `agent prompt --wait`). 예약 실행은 서드파티 플러그인 herdr-automations(MIT, ★46) (문서·GitHub) |
| 에이전트용 API·CLI | `orca` 도움말에 명령 249줄(28묶음): `worktree create --agent`, `terminal send/read/wait --for tui-idle`, `orchestration`, 브라우저 자동화, `computer` (도움말) | CLI와 같은 기능의 소켓 API(줄 단위 JSON, Unix 소켓). `agent list/wait/prompt`, `pane split/run/read/send-keys`, `pane report-agent`, 이벤트 구독. 에이전트용 스킬 파일 `herdr --skill` (문서·관찰) |
| 리뷰·diff | diff 뷰어, 바뀐 줄에 메모를 달아 에이전트에게 보내기, 커밋·PR 초안, 실패한 체크를 에이전트에게 되돌리기 (문서) | 없음. 0.9.5 문서에서 diff 리뷰 기능을 찾지 못함. 터미널 안의 git과 도구로 (문서) |
| 브라우저 | 워크트리마다 브라우저 탭, Design Mode(요소를 골라 에이전트 채팅에 붙이기), `orca tab/click/snapshot` 자동화 (문서·도움말) | 없음. 링크는 기본 브라우저로 열거나 플러그인으로 넘김 (문서) |
| 라이선스·스타 | MIT · ★150,280 (2026-12-02) | Apache-2.0 · ★53,866 (2026-12-02) |
| 플랫폼 | macOS·Windows·Linux 데스크톱, iOS·Android 앱 (README) | Linux·macOS·Windows 바이너리. Windows는 ConPTY라 일부 동작이 다름 (문서) |
| 에이전트 실행 기본값 | 지원 에이전트를 전권 플래그로 띄움: Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`. "the worktree itself is the sandbox". Settings → Agents에서 바꿈 (문서) | 에이전트를 감싸지 않음. pane에서 친 명령 그대로("herdr doesn't wrap or replace them") (README) |
| 바깥 연결 | PostHog 익명 사용 텔레메트리 기본 켜짐, `ORCA_TELEMETRY_DISABLED=1`·`DO_NOT_TRACK=1`로 끔 (문서, 실행 안 함) | 텔레메트리 설정은 없음. 서버가 뜰 때와 30분마다 `herdr.dev/latest.json`(새 버전)과 `herdr.dev/agent-detection/index.toml`(감지 규칙)을 `curl`로 확인. `[update] version_check`·`manifest_check = false`로 끔 (관찰·코드) |

## Herdr를 직접 돌려 봤어요

macOS 26.6.2(Apple M5 Pro)에서 Herdr 0.9.5를 받아, 가짜 에이전트 셋으로 상태 구분, 막힌 에이전트에 답하기, 떼었다 다시 붙이기, pane 안의 환경변수, 바깥 연결을 차례로 봤어요. 모든 명령은 Python 드라이버 하나(`work/orca-herdr/scripts/drive.py`)가 순서대로 실행했고, 출력은 `logs/herdr-run.txt`에 그대로 남겼어요. 글에 옮긴 출력은 사용자 이름만 같은 길이의 `fbuser`·`mymac`으로 바꿨어요.

### 릴리스 바이너리를 받아 체크섬 확인

README가 먼저 권하는 설치는 `curl -fsSL https://herdr.dev/install.sh | sh`이고, 다음이 `brew install herdr`예요. 둘 다 쓰지 않고 GitHub 릴리스 v0.9.5(2026-10-14, 최신 안정판)의 macOS arm64 바이너리를 작업 폴더에 받았어요. 릴리스에 체크섬 파일은 따로 없지만, GitHub API가 자산마다 sha256 digest를 줘서 그 값과 맞춰 봤어요.

```
gh api repos/herdrdev/herdr/releases/tags/v0.9.5 --jq '.assets[] | {name,digest}'
curl -fsSL -o bin/herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64
shasum -a 256 bin/herdr
bin/herdr --version
```

*실행 결과*

```
fb77c2232a05a8035421382c894392f4174e4e38a18e48af3dd0290157c3a7e2  herdr
expected fb77c2232a05a8035421382c894392f4174e4e38a18e48af3dd0290157c3a7e2 (GitHub release asset digest)
herdr 0.9.5
```

내려받기는 2.0초, 크기는 22,536,176바이트였어요. 서명은 ad-hoc이에요. master 브랜치는 2026-11-20 커밋(e8d7d97)까지 갔지만 CHANGELOG의 "Unreleased"는 비어 있고 최신 릴리스는 그대로 0.9.5예요.

### 가짜 HOME, curl 가로채기, launchd 피하기

실행 전에 코드를 읽고 세 가지를 준비했어요. 첫째, Herdr는 설정·세션·소켓을 `~/.config/herdr`에, 상태를 `~/.local/state/herdr`에 둬요. `env -i`로 환경을 비우고 HOME을 `work/orca-herdr/home`으로 바꿨어요. 둘째, 텔레메트리 설정은 없지만 HTTP는 모두 `curl` 하위 프로세스로 해요(`src/update.rs` 주석 "Uses `curl` as a subprocess"). 그래서 PATH 맨 앞에, 받은 인자를 적고 종료 코드 7로 끝나는 가짜 `curl`을 뒀어요. 무엇을 부르려 했는지는 남고 실제 요청은 나가지 않아요.

셋째는 macOS에서만 있는 동작이에요. `herdr`가 서버를 자동으로 띄울 때 사용자 GUI launchd 도메인에 한 번짜리 작업(`dev.herdr.server.<pid>.<시각>`)을 등록해요(`src/platform/macos/launchd_spawn.rs`). 서버를 띄운 터미널 앱을 꺼도 서버가 살아남게 하려는 것이고(herdr#4920), 끝난 작업은 로그아웃 때까지 목록에 남았다가 다음 실행 때 정리돼요. 0.9.5 문서에서는 launchd 이야기를 찾지 못했어요. 제 로그인 세션을 건드리지 않으려고 `herdr server`를 직접 띄웠고, 그러면 클라이언트는 떠 있는 서버에 붙기만 해요.

```
env -i HOME=$W/home PATH=$W/shim:$W/bin:/usr/bin:/bin TERM=xterm-256color \
  HERDR_STARTUP_CWD=$W/demo herdr server &      # 소켓은 0.11초 만에 생김
herdr status
herdr                                          # 112x30 pty, 화면은 pyte로 텍스트로
```

TUI는 Python `pty`로 만든 112×30 가상 터미널에 붙이고, 화면은 pyte 0.8.2로 텍스트로 바꿨어요. pyte가 Herdr의 비공개 장치 상태 질의(`CSI ? n`)에서 예외를 내서 그 질의만 무시하게 감쌌어요. 처음 붙으면 환영 카드가 뜨고, Enter를 누르면 설정의 integrations 탭이 열려 PATH에서 찾은 에이전트를 보여 줘요. 깨끗한 PATH라 pi부터 grok까지 모두 "not found"였고, 아무것도 설치하지 않고 Esc로 닫았어요. 설정 파일에는 `onboarding = false` 한 줄만 생겼어요.

### 가짜 에이전트 셋, pane 상태 셋

진짜 Claude Code·Codex는 돌리지 않았어요. 대신 문서의 "Add Herdr support to your agent" 방식대로 자기 상태를 `pane report-agent`로 알리는 bash 스크립트를 만들었어요. builder는 1초마다 한 줄을 찍으며 working, deployer는 2초 일하다가 "Approve deploy to staging? (y/n)"에서 blocked, helper는 처음부터 idle이에요. 네트워크도 모델도 쓰지 않아요.

```
# scripts/fake-agent.sh 중 상태 보고 부분
"$HERDR_BIN_PATH" pane report-agent "$HERDR_PANE_ID" --source fieldbook:fake --agent "$name" \
  --state "$1" ${2:+--message "$2"} --seq "$seq"
```

```
herdr pane split w1:p1 --direction right        # → w1:p2
herdr pane split w1:p2 --direction down         # → w1:p3
herdr pane run w1:p1 "bash scripts/fake-agent.sh busy builder"
herdr pane run w1:p2 "bash scripts/fake-agent.sh wait deployer"
herdr pane run w1:p3 "bash scripts/fake-agent.sh idle helper"
herdr agent rename w1:p2 deployer
herdr agent wait deployer --until blocked --timeout 10000
herdr agent list
herdr workspace list
```

*실행 결과*

```
$ herdr agent wait deployer --until blocked --timeout 10000    # t+  8.4s, exit 0, 1.08s
{"id":"cli:agent:wait","result":{"agent":{"agent":"deployer","agent_status":"blocked",…,"name":"deployer","pane_id":"w1:p2",…},"type":"agent_info"}}

$ herdr agent list
{"id":"cli:agent:list","result":{"agents":[{"agent":"builder","agent_status":"working",…,"pane_id":"w1:p1",…},
 {"agent":"deployer","agent_status":"blocked",…,"name":"deployer","pane_id":"w1:p2",…},
 {"agent":"helper","agent_status":"idle",…,"pane_id":"w1:p3",…}],"type":"agent_list"}}

$ herdr workspace list
{"id":"cli:workspace:list","result":{"type":"workspace_list","workspaces":[{"active_tab_id":"w1:t1","agent_status":"blocked","focused":true,"label":"demo","number":1,"pane_count":3,"tab_count":1,"workspace_id":"w1"}]}}
```

*[그림] pyte로 텍스트로 바꾼 Herdr 화면(112×30). 왼쪽 아래 agents 목록에 builder·deployer·helper가 있어요. 텍스트로 바꾸며 색이 빠졌는데, pyte가 읽은 글자색은 working ● #f9e2af(노랑), blocked ● #f38ba8(분홍), idle ○ #a6e3a1(초록)이었어요. 직접 실행한 화면이에요.*

에이전트가 자기 상태를 직접 알리면 Herdr는 그 보고를 믿고, 워크스페이스 줄까지 blocked로 올려요. 스크립트 열 줄 남짓으로 가짜 에이전트가 사이드바의 정식 에이전트가 됐어요. 한 가지는 헷갈렸어요. `--agent`로 보고한 이름은 표시용이고, CLI의 대상 이름은 아니에요. 문서대로 손으로 띄운 에이전트는 이름이 없어서 pane ID(`w1:p2`)로 부르거나 `agent rename`으로 이름을 붙여야 해요.

### 막힌 에이전트에 답하기

blocked인 deployer에게 답을 보내 봤어요. 순서대로 `agent prompt`, `agent send-keys`, `pane send-keys`를 썼어요.

*실행 결과*

```
$ herdr agent prompt deployer y    # exit 1
[stderr] {"error":{"code":"agent_blocked","message":"agent deployer is blocked and requires interactive input"},"id":"cli:agent:prompt"}

$ herdr agent send-keys deployer y enter    # exit 1
[stderr] {"error":{"code":"agent_not_ready","message":"agent deployer is not an active named agent"},"id":"cli:agent:send-keys"}

$ herdr pane send-keys w1:p2 y enter    # exit 0

$ herdr agent wait deployer --until idle --until done --timeout 20000    # exit 0, 3.06s
{"id":"cli:agent:wait","result":{"agent":{"agent":"deployer","agent_status":"idle","completion_seq":6,…,"pane_id":"w1:p2",…},"type":"agent_info"}}
```

`agent prompt`가 blocked 에이전트에 입력을 보내지 않는 건 문서에 적힌 대로예요. 다른 에이전트나 스크립트가 승인 창에 엉뚱한 프롬프트를 쳐 넣는 사고를 막는 장치예요. 문서는 반대로 "idle status is not authorization to approve an action"이라며, 감지가 틀려 승인 창이 idle로 보일 수 있으니 자동화가 idle만 믿고 입력하지 말라고 적어요. `agent send-keys`는 이 가짜 에이전트에는 `agent_not_ready`를 냈고, 낮은 수준의 `pane send-keys`로 답이 들어갔어요. 그 뒤 3초짜리 "배포"가 끝나자 `agent wait`가 3.06초 만에 돌아왔어요.

### 떼었다 다시 붙이기

클라이언트에 Ctrl+B, q를 보냈어요. 클라이언트는 종료 코드 0으로 끝났고 서버는 그대로였어요. 화면이 하나도 붙어 있지 않은 8초 동안 builder가 계속 돌았는지 보고, 새 클라이언트로 다시 붙였어요.

*실행 결과*

```
# detached with ctrl+b q t+ 15.7s: client exit status 0; server alive: True
# busy pane at detach: [builder] step 9: building chunk 9/999 ...
$ herdr status server    # t+ 23.8s, exit 0
status: running
…
# busy pane 8s after detach (no client attached): [builder] step 18: building chunk 18/999 ...
# busy pane after reattach: [builder] step 22: building chunk 22/999 ...
```

*[그림] 다시 붙인 화면. builder는 step 22까지 이어서 찍었고, deployer의 대화(y 답, 배포 끝)와 사이드바의 feat-a 워크트리(herdr worktree create로 만든 것)가 그대로 있어요. 직접 실행한 화면이에요.*

이건 프로세스가 살아 있는 지속성이에요. 서버 자체가 내려가면(재부팅 포함) 프로세스는 끝나고, 문서에 따르면 레이아웃과 작업 폴더가 돌아오고 통합을 깐 에이전트만 대화를 이어 받아요. 서버 재시작 뒤 복원은 이번에 해 보지 않았어요. Orca도 구조는 같아요. 앱이 꺼져도 데몬이 PTY를 들고 있고, 재부팅이면 프로세스는 끝나요. 차이는 Herdr의 클라이언트는 어느 터미널이든 될 수 있고, Orca의 화면은 Orca 앱(과 짝지은 웹·모바일 클라이언트)이라는 점이에요.

### pane 안의 환경변수는 처음 띄운 터미널에서 와요

Herdr를 Orca 안에서 돌릴 때 가장 궁금했던 부분이에요. Orca 터미널에는 `ORCA_PANE_KEY`, `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_ENDPOINT` 같은 변수가 붙고, Orca가 깐 에이전트 훅은 이 값으로 "어느 탭의 에이전트인지" 보고해요(예: Orca 소스 `src/main/devin/hook-service.ts`는 `ORCA_PANE_KEY`가 없으면 보고하지 않아요). 진짜 Orca 터미널 대신, 서버를 가짜 값 `ORCA_PANE_KEY=fake-orca-pane-A`로 띄우고 다른 가짜 값(`fake-orca-pane-B`)을 가진 CLI로 새 탭을 만든 뒤 그 pane의 환경을 찍었어요.

```
herdr tab create --label envcheck              # 이 CLI는 ORCA_PANE_KEY=fake-orca-pane-B
herdr pane run w1:p4 "env | grep -E '^(TERM|TERM_PROGRAM|COLORTERM|ORCA_[A-Z_]+|HERDR_[A-Z_]+)=' | sort"
herdr pane read w1:p4 --source recent --lines 14
```

*실행 결과*

```
COLORTERM=truecolor
HERDR_BIN_PATH=/Users/fbuser/Desktop/Dev/OSS/work/orca-herdr/bin/herdr
HERDR_ENV=1
HERDR_PANE_ID=w1:p4
HERDR_SOCKET_PATH=/Users/fbuser/Desktop/Dev/OSS/work/orca-herdr/home/.config/herdr/he
rdr.sock
HERDR_TAB_ID=w1:t2
HERDR_WORKSPACE_ID=w1
ORCA_PANE_KEY=fake-orca-pane-A
ORCA_TERMINAL_HANDLE=fake-term-A
TERM_PROGRAM=herdr
TERM=xterm-256color
```

Herdr는 `TERM_PROGRAM`을 `herdr`로 바꾸고 iTerm·WezTerm·Kitty·tmux·Zellij의 식별 변수는 지워요(`src/pane.rs`). 하지만 `ORCA_*`는 서버 환경 그대로 모든 pane에 들어갔고, 새 탭을 만든 CLI의 B 값은 쓰이지 않았어요. 실제 Orca라면 Herdr 서버를 처음 띄운 Orca 탭의 값이 모든 Herdr pane에 남는다는 뜻이고, 그 탭을 닫거나 Orca를 다시 켜면 값이 낡아요. 이 부분은 실제 Orca에서 해 보지 않은 추정이에요. 다만 같은 문제를 푸는 서드파티 도구 [92khsang/herdr-in-orca](https://github.com/92khsang/herdr-in-orca)(`orca-link`, MIT)의 README가 정확히 이 이유를 적어요. "Herdr panes are started by the Herdr server and inherit its environment: the Orca variables of whichever terminal started the server, if any, not those of the terminal you are looking at."

### 바깥 연결과 자원

1초마다 `lsof -nP -i`로 herdr 프로세스를 26번 봤고, 인터넷 소켓은 한 번도 없었어요. 가짜 `curl`에는 서버가 뜨자마자 두 줄이 남았어요.

*실행 결과*

```
17:20:25 pid=99124 curl -sfL --retry 3 --connect-timeout 10 --max-time 20 https://herdr.dev/latest.json
17:20:25 pid=99123 curl -sfL --retry 2 --connect-timeout 5 --max-time 15 --max-filesize 262144 https://herdr.dev/agent-detection/index.toml
```

첫째는 새 버전 확인, 둘째는 에이전트 화면 감지 규칙(매니페스트) 갱신이에요. 코드상 30분마다 다시 확인해요. 새 버전이 있어도 알림만 띄우고, 설치는 사용자가 `herdr update`를 쳐야 해요. 감지 규칙은 받으면 재시작 없이 바로 적용된다고 문서가 적어요. 사내망에서 끄려면 `config.toml`에 `[update] version_check = false`, `manifest_check = false`를 넣으면 돼요. 서버를 직접 띄웠기 때문에 `launchctl list`의 `dev.herdr` 작업은 전후 모두 0개였어요.

두 번째 클라이언트가 붙어 있을 때 `ps` 기준 서버 RSS는 25,440KB(CPU 0.2%), 클라이언트는 14,752KB(0.1%)였어요. 가짜 에이전트 셋을 돌린 값이라 진짜 에이전트의 메모리는 들어 있지 않아요. 서버 로그에는 pane마다 스크롤백 한도 `pane_scrollback_limit_bytes=10000000`(약 10MB)이 찍혀 있어요. 가짜 HOME에는 40KB가 남았어요(설정, `session.json`, 스냅숏 1개, 서버·클라이언트 로그, 감지 상태). Orca의 메모리는 지금 쓰고 있는 앱이라 재지 않았어요.

## Orca는 CLI 도움말과 문서로 봤어요

쓰고 있는 Orca의 상태를 바꾸는 명령은 하나도 치지 않았어요. 앱 안의 `orca` 런처(셸 스크립트)로 버전과 도움말만 봤어요.

```
O=/Applications/Orca.app/Contents/Resources/bin/orca
$O --version; $O --help; $O terminal --help; $O worktree --help
$O terminal create --help; $O terminal wait --help; $O serve --help; $O agent hooks --help
```

*실행 결과*

```
1.4.286
orca

Usage: orca <command> [options]

Startup:
  open                      Launch Orca and wait for the runtime to be reachable
  serve                     Start a headless Orca runtime server
…
Terminals:
  terminal list             List live Orca-managed terminals
  …
  terminal wait             Wait for a terminal condition (exit, tui-idle)
  terminal create           Create a terminal session in a worktree
…
Orchestration:
  orchestration run-create  Create and bind a lightweight orchestration Run
  …
```

도움말의 명령 줄은 28묶음 249줄이에요(워크트리, 터미널, 오케스트레이션, 브라우저 자동화, 컴퓨터 사용, 모바일 에뮬레이터, 봇의 Slack·Gmail·캘린더 명령까지). Herdr를 겹쳐 쓸 때 쓸 만한 건 `terminal create`예요. 도움말은 "Creates a visible terminal tab without switching focus when possible"이라 적고, `--command`로 시작 명령을 줄 수 있어요. `terminal wait --for exit|tui-idle`은 Herdr의 `agent wait`에 해당하는 명령이에요. `serve` 도움말은 기본 포트 6768, localhost·LAN·Tailscale 주소를 받고, `--grant-desktop-control` 없이는 짝지은 클라이언트가 이 맥의 화면을 조종하지 못한다고 적어요.

문서에서 비교에 중요한 사실을 추리면 이래요. 처음 알고 있던 문서 주소 onorca.dev/docs는 orca.dev/docs로 넘어가요.

- Cmd-Q, 업데이트 재시작, 앱 크래시에는 데몬이 에이전트를 살려 두고 다시 붙어요. "Quit Completely"는 모든 터미널 세션을 끝내고 나가요. 재부팅이면 프로세스는 끝나고 레이아웃·스크롤백만 돌아와요.
- SSH 워크트리는 첫 연결 때 Orca가 원격에 자기 relay를 설치하고, 원격 PTY를 relay가 들고 있어요. "Keep terminals alive until reset"이 기본이라 노트북 앱을 닫아도 원격 세션이 남아요.
- 에이전트 상태는 OSC 제목과 에이전트 훅으로 판단하고, 훅은 Settings → Agents → Agent status hooks(`orca agent hooks status|on|off`)로 켜고 꺼요. 에이전트 선택 상자로 띄우지 않고 손으로 친 바이너리는 못 알아볼 수 있다고 적어요.
- 지원 에이전트를 전권 플래그로 띄우는 것이 기본이에요. 문서는 "The intent is that the worktree itself is the sandbox"라고 설명해요. 워크트리는 폴더 분리이지 OS 샌드박스가 아니에요.
- 모바일 페어링은 "not an enterprise read-only or per-repository sandbox"라서, 짝지은 폰은 파일을 읽고 터미널에 입력할 수 있어요.
- 익명 사용 텔레메트리(PostHog, 미국 리전)가 기본으로 켜져 있고, 앱 설정이나 `ORCA_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`로 꺼요. 프롬프트·출력·경로는 보내지 않는다고 적어요.

*[그림] Orca의 탭 줄. 터미널, 파일(AGENTS.md), 브라우저 탭이 한 워크트리 안에 나란히 있어요. 출처: Orca 공식 문서 사이트 소스 (posters/tab-split.jpg)*

## 어디가 더 강한가

### Orca가 강한 곳

FE 일의 뒷부분을 앱 안에서 끝낼 수 있다는 점이에요. 에이전트가 고친 워크트리의 diff를 줄 단위로 보고 메모를 달아 되돌려 보내고, 같은 워크트리의 브라우저 탭으로 화면을 확인하고, Design Mode로 버튼 하나를 골라 에이전트 채팅에 붙일 수 있어요. 워크트리가 기본 단위라서 "에이전트 셋에게 같은 버그를 맡기고 좋은 걸 고르기"가 클릭 몇 번이에요. 모바일 앱, Slack·Linear·GitHub에서 부르는 봇, 예약 자동화, SSH·원격 서버·Cloud VM까지 한 제품에 있어요. 대신 앱이 크고 기능이 많아서, HN에는 "너무 무겁고 느리다"(2026-10-30), "UI 버그가 많다"(2026-11-04) 같은 댓글도 있어요.

### Herdr가 강한 곳

가볍고 어디서나 돈다는 점이에요. 바이너리 하나, 서버 25MB·클라이언트 15MB 정도(가짜 에이전트 기준)였고, 쓰던 터미널을 바꿀 필요가 없어요. tmux처럼 떼었다 붙이는 게 확실하고, SSH로 들어간 서버나 폰의 SSH 앱에서 같은 세션을 그대로 열어요. 에이전트를 감싸거나 권한 플래그를 붙이지 않고, pane마다 상태를 알려 주며, 문서에 따르면 왜 그 상태로 봤는지 `herdr agent explain`으로 설명해 줘요. 에이전트끼리 조율하는 API도 단단해요. blocked 에이전트에는 프롬프트를 보내지 않고, `agent wait`는 서버가 이벤트로 기다려요. 대신 diff 리뷰, 브라우저, 모바일 앱은 없어요.

## Orca 안에서 Herdr 돌리기

### 실제로 그렇게 쓰는 사람이 있나요

있어요. 찾은 근거는 모두 GitHub에 있어요. Reddit은 API가 403을 돌려줘 보지 못했고, X와 웹 검색에서는 찾지 못했어요. 해커뉴스에는 둘을 비교한 댓글이 많지만 겹쳐 쓴다는 글은 없었어요. 두 프로젝트의 코드와 공식 문서는 서로를 언급하지 않아요(클론에서 `herdr`·`orca` 단어 검색 0건).

| 자료 | 날짜 | 내용 |
| --- | --- | --- |
| [Orca #32268](https://github.com/stablyai/orca/issues/32268) (열림) | 2026-10-23 | "I use Herdr in Orca's terminal." Herdr에서 우클릭하면 Orca의 메뉴가 Herdr 메뉴 위로 열려요. 붙여넣기 옵션을 꺼도 두 메뉴가 같이 떠서 메뉴를 여는 방식을 설정으로 바꾸게 해 달라는 요청 |
| [Orca #32566](https://github.com/stablyai/orca/issues/32566) (닫힘, #32268 중복) | 2026-10-23 | SSH 너머 서버의 herdr를 Orca 터미널에서 씀. 우클릭에 두 메뉴. 유일한 우회인 herdr `ui.mouse_capture = false`는 왼쪽 클릭과 드래그 리사이즈까지 끔. 마우스 보고(DECSET 1000/1002/1003)를 켠 앱에는 우클릭을 넘겨 달라는 제안 |
| [Orca #38551](https://github.com/stablyai/orca/issues/38551) (열림) | 2026-11-05 | 예전 버전에서는 Herdr 안의 우클릭이 됐는데 최근에는 두 메뉴가 같이 뜸. Orca의 Chat UI가 Herdr와 함께 동작하지 않음 |
| [Orca #22959](https://github.com/stablyai/orca/issues/22959) (열림) | 2026-09-26 | "Cannot use the herdr key prefix in the Orca terminal", Shift+Enter도 안 됨 |
| [Orca #23215](https://github.com/stablyai/orca/issues/23215) (열림) | 2026-09-26 | Linux Orca 1.4.212에서 kitty 키보드 프로토콜이 켜져 있으면 Ctrl+Space가 바이트를 보내지 않음. herdr·tmux·emacs 등이 영향 |
| [Orca #15502](https://github.com/stablyai/orca/issues/15502) 댓글 | 2026-09-26 | Orca 원격 워크스페이스의 relay가 띄운 zsh에서 herdr 0.9.1을 실행. 여러 줄 붙여넣기가 줄마다 실행됨. 12시간 strace에서 bracketed paste 표시가 0번 |
| [Herdr #3438](https://github.com/herdrdev/herdr/issues/3438) (닫힘) | 2026-08-31 | 제보 환경이 "Terminal: Orca (TERM=xterm-256color)". Claude Code 스피너 한 프레임이 idle로 읽힘. Orca가 원인은 아님 |
| [Orca #10397](https://github.com/stablyai/orca/issues/10397) (닫힘, not\_planned) | 2026-07-24 | Herdr를 Orca의 터미널 멀티플렉서로 넣자는 기여자 제안과 PR #10384(머지 안 됨). 목표: "use the same terminals from Orca and from `herdr --session orca` in another emulator (for example Ghostty)" |
| [Herdr 토론 #1490](https://github.com/herdrdev/herdr/discussions/1490) | 2026-07-23 | 메인테이너 답: "herdr's server runtime is open to build on. … but herdr shouldn't have specific integrations to different wrappers." |
| 서드파티 도구 | 2026-10 | [92khsang/herdr-in-orca](https://github.com/92khsang/herdr-in-orca)(`orca-link`, MIT, ★0): Herdr pane의 에이전트가 맞는 Orca 탭으로 상태를 보고하게 함. [Little-Z7/herdr-orca-mirror](https://github.com/Little-Z7/herdr-orca-mirror)(herdr 플러그인, MIT, ★0): herdr 터미널을 맞는 Orca 워크트리의 탭으로 한 방향 미러 |

정리하면 "Herdr inside Orca"는 소수지만 실제로 쓰는 방식이고, 공식 통합은 없어요. Orca는 내장 통합을 받지 않았고(#10397 not\_planned), Herdr 메인테이너는 특정 래퍼용 통합을 넣지 않겠다고 했어요. 그래서 사람들은 그냥 Orca 터미널에서 `herdr`를 치고, 생기는 문제를 이슈로 올리거나 작은 도구로 메워요. 관련 프로젝트로 알고 있던 herdr-automations는 [DnzzL/herdr-automations](https://github.com/DnzzL/herdr-automations)(MIT, Go, ★46, "A prompt, a cron line, and a fresh git worktree per run — on Herdr")이고, herdrm은 [missuo/herdrm](https://github.com/missuo/herdrm)(★797, PolyForm Noncommercial 1.0.0이라 GitHub에는 NOASSERTION, macOS 14+ 네이티브 콘솔)이에요. herdrm README는 herdr가 공식 GUI 앱을 내서 herdrm 개발이 멈출 수 있다고 적어요(공식 앱은 이번에 확인하지 않았어요).

### 어떻게 하나 (해 보지 않은 절차)

아래는 문서와 이슈를 바탕으로 쓴 절차예요. 제 Orca에서는 실행하지 않았어요.

**로컬.** Orca에서 워크트리를 만들고, 그 워크트리의 터미널 탭(Cmd-T)에서 Herdr를 띄워요. Herdr의 기본 세션은 사용자당 하나라서, 그냥 `herdr`를 치면 워크트리 A의 탭과 B의 탭이 같은 세션을 보게 돼요. 워크트리마다 이름 있는 세션을 쓰는 편이 Orca의 구조와 맞아요.

```
# Orca 워크트리의 터미널 탭에서
herdr --session feat-login          # 워크트리마다 세션 하나
# Herdr 안에서 Ctrl+B v 로 나누고, 각 pane에서
claude                              # Orca 기본값과 달리 승인 플래그 없이 뜸
codex
pnpm dev
# 같은 세션을 Orca 밖(Ghostty, 폰 SSH 앱)에서 열기
herdr session attach feat-login

# 탭을 CLI로 만들고 싶다면 (도움말에 있는 명령, 실행 안 함)
orca terminal create --worktree active --title herdr --command "herdr --session feat-login"
```

**SSH 서버.** Orca Settings → SSH에 호스트를 넣고 워크트리를 만들 때 Run on에서 그 호스트를 고르면, Orca가 원격에 relay를 깔고 그 위에서 터미널을 열어요. 그 터미널에서 `herdr --session api`를 치면 Herdr 서버는 원격에서 돌아요. 노트북을 덮어도 Orca relay와 Herdr 서버가 각각 원격에 남고, 폰에서는 Orca 모바일 앱 대신 SSH 앱으로 `herdr`를 붙여 같은 pane을 볼 수 있어요. 원격에 herdr가 없다면 서버에 직접 바이너리를 두거나, `herdr --remote`가 묻고 설치하는 경로(`~/.local/bin/herdr`)를 쓰면 돼요.

**설정 몇 가지(아이디어).** Orca 탭 제목을 Orca가 정하게 두려면 Herdr의 `ui.window_title = ""`(문서: "Empty leaves the outer title alone")를 써 볼 만해요. 사내망이면 `[update] version_check = false`, `manifest_check = false`. Orca 훅이 맞는 탭으로 보고하게 하려면 Herdr 서버를 Orca 변수가 없는 환경에서 띄우거나 `orca-link` 같은 도구를 써요.

### 무엇이 좋아지나

- **Orca의 강점은 그대로 남아요.** 워크트리 단위 diff 리뷰, 브라우저 탭, Design Mode, PR 흐름은 Herdr가 어디서 돌든 그 워크트리 폴더를 보니까 그대로 써요.
- **세션을 Orca 밖에서도 열 수 있어요.** 같은 Herdr 세션을 Ghostty나 폰의 SSH 앱에서 붙일 수 있어요. #10397이 원한 것도 이 그림이었어요("the same terminals from Orca and from `herdr --session orca`").
- **에이전트끼리 조율하는 층이 하나 더 생겨요.** Herdr 스킬을 깐 에이전트는 옆 pane에 helper를 띄우고, 그 에이전트가 blocked가 될 때까지 `agent wait`로 기다릴 수 있어요. Orca relay가 없는 SSH 셸에서도 똑같이 돌아요.
- **탭 하나에 여러 에이전트.** Orca 탭 수를 늘리지 않고 한 워크트리 안에서 에이전트 여러 개와 dev 서버를 한 화면에 모으고, 상태는 Herdr 사이드바 한곳에서 봐요.
- **승인 창이 살아 있어요.** Herdr pane에서 손으로 띄운 `claude`에는 Orca의 기본 전권 플래그가 붙지 않아요. Herdr는 그 승인 창을 blocked로 보여 줘요.

### 무엇을 감수하나

- **상태가 두 겹이에요.** pane별 상태는 Herdr 사이드바에 있고, Orca 탭은 하나로 보여요. 이번 실행에서 Herdr 클라이언트는 바깥 터미널 제목을 `mymac.local: demo`(호스트: 워크스페이스)로 썼어요. Orca는 OSC 제목과 훅으로 상태를 보니, 이 탭을 에이전트로 알아보지 못할 거예요(추정). 거꾸로 Orca 훅이 깔린 Claude Code를 Herdr pane에서 띄우면, 훅이 처음 서버를 띄운 탭의 `ORCA_PANE_KEY`로 보고해 엉뚱한 탭에 상태가 뜨거나 낡은 값으로 실패할 수 있어요(가짜 값으로 상속은 확인, 실제 보고는 추정).
- **기능이 겹쳐요.** 워크트리(Orca 워크트리 안에서 `herdr worktree create`를 쓰면 관리자가 둘), 분할·탭, 알림, 원격, 세션 복원, 에이전트 훅이 양쪽에 있어요. 특히 `herdr integration install claude`는 문서에 따르면 `~/.claude/settings.json`에 훅을 넣고 `hooks/herdr-agent-state.sh`를 만들어요. Orca도 자기 에이전트 상태 훅을 따로 관리하니(`orca agent hooks`), 한 에이전트에 두 도구의 훅이 같이 걸릴 수 있어요. Orca 훅이 정확히 어느 파일에 들어가는지는 확인하지 않았어요.
- **키와 마우스가 부딪혀요.** 보고된 것만 해도 우클릭 메뉴 두 개(#32268, #32566, #38551), 접두키(#22959), kitty 키보드 프로토콜에서 Ctrl+Space(#23215), 원격 붙여넣기(#15502 댓글)예요. 이번 실행에서도 Herdr 클라이언트는 마우스 보고(1000·1002·1003·SGR 1006), 포커스 이벤트, bracketed paste, kitty 키보드(`CSI >7u`)를 켰어요. Orca의 터미널 기능(링크 팝오버, Copy Context, 붙여넣은 이미지 칩)은 Herdr 화면 전체를 한 터미널로 보니 pane 단위로는 동작하지 않을 거예요(추정).
- **Orca의 에이전트 기능이 안쪽을 못 봐요.** 휴면·재개, 세션 기록, Chat UI, 모바일의 에이전트 목록은 Orca가 띄운 에이전트를 기준으로 하니 Herdr pane 안의 에이전트는 빠질 거예요(추정, Chat UI는 #38551에서 보고).
- **자원이 조금 더 들어요.** Herdr 서버·클라이언트가 약 25MB·15MB(가짜 에이전트 기준)를 더 쓰고, pane마다 스크롤백을 최대 약 10MB까지 잡아요. Orca 쪽 스크롤백에는 Herdr가 다시 그린 화면이 쌓여요(추정). 에이전트 자체의 메모리가 훨씬 크니 체감은 작을 거예요.

## 써 보니

### 좋았던 점

- Herdr의 상태 보고 API가 단순했어요. `pane report-agent` 한 줄로 가짜 스크립트가 사이드바의 정식 에이전트가 됐고, blocked가 워크스페이스까지 올라갔어요.
- blocked 에이전트에 `agent prompt`가 입력을 보내지 않는 등, 자동화가 승인 창을 잘못 건드리지 않게 막는 장치가 기본으로 있어요.
- 떼었다 붙이기가 tmux만큼 확실했고, 흔적이 작았어요. 바이너리 하나와 가짜 HOME 40KB가 전부였어요.
- Orca 쪽은 문서가 꼼꼼했어요. 무엇이 앱 종료·크래시·재부팅을 견디는지, 기본 실행 플래그가 무엇인지, 텔레메트리가 무엇을 보내는지 한 쪽씩 정리돼 있어요.

### 아쉬웠던 점

- Herdr는 서버가 뜨자마자 `herdr.dev`에 두 번 묻고, 첫 화면에서 그걸 알려 주지 않아요. 설정으로 끌 수는 있어요.
- macOS에서 서버를 자동으로 띄울 때 사용자 launchd 도메인에 작업을 등록하는 동작이 0.9.5 문서에 보이지 않았어요(코드와 CHANGELOG에서 봤어요).
- 직접 띄운 에이전트에는 `agent send-keys`가 `agent_not_ready`를 내서 `pane send-keys`로 내려가야 했어요.
- Orca는 이번에 직접 써 보지 못했어요. 비교표의 Orca 칸은 모두 문서와 도움말 기준이에요.

> **주의: 회사 PC에서 먼저 확인할 것**
>
> Orca는 지원 에이전트를 기본으로 `--dangerously-skip-permissions`(Claude), `--dangerously-bypass-approvals-and-sandbox`(Codex) 같은 전권 플래그로 띄워요. 워크트리는 폴더 분리일 뿐이라, 사내 레포라면 Settings → Agents의 launch arguments부터 확인하세요(문서). 짝지은 폰은 파일 읽기와 터미널 입력 권한을 가져요(문서). Herdr는 서버가 뜰 때와 30분마다 `herdr.dev`에 버전·감지 규칙을 묻고(관찰·코드), `herdr integration install claude`는 `~/.claude/settings.json`을 고쳐요(문서). 둘을 겹치면 Herdr pane이 처음 서버를 띄운 Orca 탭의 `ORCA_*` 변수를 물려받아요(가짜 값으로 관찰).

## 어디에 써먹을 수 있을까

### 레거시 화면 이관을 화면 묶음별 워크트리로 (아이디어)

as-is/to-be 화면 비교처럼 브라우저로 결과를 확인하고 diff를 꼼꼼히 봐야 하는 일은 Orca가 잘 맞아요. 화면 묶음마다 워크트리를 만들고 에이전트를 붙인 뒤, 같은 워크트리의 브라우저 탭으로 to-be 화면을 열고 diff에 메모를 달아 돌려보내는 흐름이에요. 여기에는 Herdr가 필요 없어요. 실행 플래그만 먼저 바꿔 두면 돼요.

### 밤새 도는 작업을 SSH 개발 서버에 (아이디어)

회귀 테스트를 돌리며 고치는 긴 작업은 개발 서버의 Herdr 세션에 두고, 노트북의 Orca는 그 서버를 SSH 워크트리로 열어 리뷰만 해요. 밖에서는 폰의 SSH 앱으로 `herdr`를 붙여 blocked인 pane만 확인하면 돼요. Orca relay도 원격 세션을 살려 두니, Herdr는 "Orca 없이도 들어가 볼 수 있는 길"이 필요할 때만 더하면 돼요.

### 스크립트로 에이전트 끝나기 기다리기 (Herdr 쪽은 해 봄)

`herdr agent wait <pane> --until blocked`는 가짜 에이전트로 1.08초, `--until idle`은 3.06초에 정확히 돌아왔어요. 빌드·배포 스크립트가 "에이전트가 질문하면 알림" 같은 일을 하게 만들 수 있어요. Orca에서는 같은 자리에 `orca terminal wait --for tui-idle`이 있어요(도움말로만 확인).

### 사내 스크립트에 상태 표시 붙이기 (방식은 해 봄, 쓰임은 아이디어)

이번 가짜 에이전트처럼 `"$HERDR_BIN_PATH" pane report-agent`만 부르면 어떤 스크립트든 Herdr 사이드바에 working·blocked·idle로 보여요. 예를 들어 E2E 테스트가 2단계 인증 화면에서 사람 입력을 기다릴 때 blocked를 보고하면, 여러 pane 중 어디를 봐야 하는지 바로 보여요. 보고는 `HERDR_ENV=1`일 때만 하게 하면 Herdr 밖에서는 아무 일도 안 해요.

## 마치며

에이전트 두세 개에서 다섯 개쯤을 돌리는 FE 개발자라면 Orca 하나로 시작하길 권해요. 워크트리, diff 리뷰, 브라우저 탭이 FE 일의 대부분을 덮고, 모바일과 SSH도 들어 있어요. 시작 전에 Settings → Agents에서 기본 전권 플래그를 확인하고, 필요하면 텔레메트리를 끄세요. Herdr는 터미널만으로 가볍게 일하고 싶은 날, 또는 SSH 서버에서 오래 도는 세션을 어디서든 다시 붙이고 싶을 때 좋아요. 둘을 겹친다면 워크트리마다 `herdr --session <이름>`을 쓰고, Herdr 서버의 환경(`ORCA_*`)과 우클릭·접두키 문제를 알고 시작하세요. Orca 쪽 상태 표시는 그 탭에서 포기한다고 보는 편이 마음 편해요.

```
# Herdr를 체크섬 확인 후 써 보기 (가짜 HOME, 업데이트 확인 끔)
curl -fsSL -o herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64
shasum -a 256 herdr     # fb77c223…a7e2
mkdir -p ~/herdr-try/.config/herdr
printf '[update]\nversion_check = false\nmanifest_check = false\n' > ~/herdr-try/.config/herdr/config.toml
chmod +x herdr && HOME=~/herdr-try ./herdr
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro. Python 3.13(uv), pyte 0.8.2, Playwright 1.63.0(캡처). 분석에 쓴 에이전트는 Orca 안의 Claude Code(Opus 5.5) |
| Herdr | v0.9.5 릴리스 바이너리 `herdr-macos-aarch64`, sha256 `fb77c223…a7e2`(GitHub digest와 일치), 22,536,176바이트, 내려받기 2.0초. 클론 master e8d7d97(2026-11-20), 62MB |
| Orca | 설치된 앱 1.4.286(`/Applications/Orca.app`), 도움말만 실행. 클론 main ec56b6a(2026-12-02), 479MB, 문서 소스 `docs/site/content/docs` |
| 라이선스 · 스타 | Orca MIT · ★150,280, Herdr Apache-2.0 · ★53,866 (2026-12-02, GitHub API) |
| 실행 시간 | 드라이버 한 번 약 31초(서버 소켓 0.11초, 화면 붙이기 4초 대기 포함) |
| 바깥 연결 | herdr 프로세스 인터넷 소켓 0개(1초 간격 26회 `lsof`). 가짜 `curl`로 막은 시도 2건: `herdr.dev/latest.json`, `herdr.dev/agent-detection/index.toml` |
| 폴더 밖에 남은 것 | 없음. 캐시: uv의 pyte·playwright 캐시(`~/.cache/uv`). launchd `dev.herdr` 작업 전후 0개. GitHub 토론 페이지를 확인하려 임시 파일 하나를 `/tmp`에 받았다가 바로 지웠어요 |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/orca-herdr`: `bin/` 22MB, 가짜 HOME 40KB, 데모 레포 124KB, `logs/`(원본과 사용자 이름을 가린 `logs/redacted/`), `shots/` |

```
# Herdr (모두 env -i, HOME=work/orca-herdr/home, PATH 맨 앞에 가짜 curl)
gh api repos/herdrdev/herdr/releases/tags/v0.9.5 --jq '.assets[] | {name,size,digest}'
curl -fsSL -o bin/herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64
shasum -a 256 bin/herdr; herdr --version; herdr --help
git init demo (README 한 줄, 커밋 하나)
uv run --quiet --with pyte==0.8.2 python -I scripts/drive.py
  # herdr server → status → 클라이언트(pty 112x30) → Enter, Esc(환영 카드)
  # pane split ×2 → rename ×3 → pane run fake-agent.sh busy|wait|idle
  # agent list → agent rename w1:p2 deployer → agent wait --until blocked
  # agent prompt / agent send-keys / pane send-keys → agent wait --until idle --until done
  # tab create(다른 가짜 ORCA_PANE_KEY) → env 확인 → tab close
  # worktree create --branch feat-a → worktree list
  # Ctrl+B q → 8초 → status server, agent list → 두 번째 클라이언트 → 소켓 ping → ps
  # Ctrl+B q → worktree remove --force → server stop
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py term ... (화면 텍스트 2장)
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html work/orca-herdr/layers.html ...

# Orca (읽기 전용)
orca --version; orca --help; orca terminal --help; orca worktree --help
orca terminal create --help; orca terminal wait --help; orca serve --help; orca agent hooks --help

# 근거 확인 (읽기만)
gh api repos/stablyai/orca/issues/{32268,32566,38551,22959,23215,10397,15502}
gh api repos/herdrdev/herdr/issues/3438; curl https://github.com/herdrdev/herdr/discussions/{1490,1048}
gh api repos/{92khsang/herdr-in-orca,Little-Z7/herdr-orca-mirror,DnzzL/herdr-automations,missuo/herdrm}
curl https://hn.algolia.com/api/v1/items/{49926533,50303232,50371064,49103008}
```

이미지 출처: `shots/orca-split-anything.jpg`는 Orca 공식 README의 Split Anything 포스터(stablyai/orca, MIT 레포, `docs/assets/readme-features/split-anything.poster.jpg`), `shots/orca-tab-split.jpg`는 Orca 공식 문서 사이트 소스(`docs/site/public/docs/posters/tab-split.jpg`), `shots/herdr-screenshot.jpg`는 Herdr 공식 레포의 `assets/screenshot.png`(herdrdev/herdr, Apache-2.0 레포, 1920px PNG를 1280px JPEG로 줄임, 라이트 버전 없음)예요. 구조도와 화면 텍스트 캡처 두 장은 직접 만들었어요. 목록은 `work/orca-herdr/image-sources.txt`에도 있어요.
