---
name: 2026-12-02-orca-herdr
description: "원문 글: Orca와 Herdr 같이 쓰기. Orca는 작업마다 워크트리와 에이전트 터미널, 브라우저 탭을 붙여 주는 데스크톱 앱이에요. Herdr는 어느 터미널에서든 에이전트 pane을 살려 두고 그 상태를 알려 주는 Rust 바이너리고요. 둘이 사는 층이 다르다 보니 Herdr를 Orca 터미널 안에서 돌리는 사람도 있어요."
metadata:
  type: "article"
  title: "Orca와 Herdr 같이 쓰기"
  date: "2026-12-02"
  repo: "stablyai/orca"
  tags: ["AI", "에이전트", "오케스트레이션", "터미널", "Claude Code", "문서 정리"]
  reading_minutes: 34
  byline: "github.com/stablyai/orca 읽는 데 34분 github.com/herdrdev/herdr Orca 1.4.286 (main ec56b6a) · herdr 0.9.5 (master e8d7d97)"
  human_page: "../../site/2026-12-02-orca-herdr.html"
---

# Orca와 Herdr 같이 쓰기

Orca는 작업마다 워크트리와 에이전트 터미널, 브라우저 탭을 붙여 주는 데스크톱 앱이에요. Herdr는 어느 터미널에서든 에이전트 pane을 살려 두고 그 상태를 알려 주는 Rust 바이너리고요. 둘이 사는 층이 다르다 보니 Herdr를 Orca 터미널 안에서 돌리는 사람도 있어요.

## 요약

Orca는 작업마다 워크트리와 에이전트 터미널, 브라우저 탭을 붙여 주는 데스크톱 앱이고, Herdr는 어느 터미널에서든 에이전트 pane을 살려 두고 상태를 알려 주는 Rust 바이너리예요. 둘이 사는 층이 달라서 Herdr를 Orca 터미널 안에서 돌리는 사람도 있어요.

**판정: 조건부로 추천해요** 에이전트를 두세 개에서 다섯 개쯤 돌리는 FE 개발자라면 Orca 하나로 시작하고, SSH 서버에서 오래 도는 세션이 필요할 때 Herdr를 서버 쪽에 두길 권해요. Herdr는 가짜 에이전트로 직접 돌려 봤고 Orca는 문서와 도움말로만 봤어요.

### Orca 안에서 Herdr를 돌리면 이렇게 쌓여요

1. **Orca 앱**: 워크트리마다 diff 리뷰와 브라우저 탭, PR 흐름을 맡아요.
2. **Orca 터미널 탭**: 그냥 터미널이라 그 안에서 `herdr`를 띄울 수 있어요.
3. **Herdr 서버**: pane과 프로세스를 들고 있어서 화면을 떼어도 에이전트가 계속 돌아요.
4. **에이전트 pane**: `pane report-agent`로 working·blocked·idle을 사이드바에 올려요.

### 둘은 왜 자주 같이 나올까요

여러 에이전트를 한곳에서 다루는 도구는 Fieldbook에서 이미 두 번 봤어요. 이번 둘은 그보다 한 층 아래, 에이전트가 실제로 도는 터미널과 작업 공간 쪽이에요. 저도 Orca에서 에이전트를 돌리고 있다 보니 궁금했거든요. 둘은 뭐가 다를까, Herdr를 Orca 안에서 돌린다는 사람들은 어떻게 쓰고 있을까.

해커뉴스 댓글에서도 둘은 같이 나와요. "herdr를 쓰다가 Orca로 완전히 갈아탔다"는 사람도, "Orca는 너무 무겁고 느려서 herdr로 옮겼다"는 사람도 있죠. "Orca가 VS Code라면 herdr는 Sublime Text 같다"는 비유도 있고요.

*[그림] Orca의 분할 화면이에요. 한 워크트리에 에이전트와 브라우저, dev 서버 터미널, diff를 나란히 둬요 (공식 README).*

*[그림] Herdr 공식 스크린샷이에요. 왼쪽 사이드바에 워크스페이스와 에이전트 상태가 보이고 오른쪽 pane에서 Claude Code가 돌아요.*

FE 개발자는 diff를 꼼꼼히 보고 브라우저로 화면을 확인하는 일이 많아요. 그래서 그 일을 어느 층이 맡느냐가 고르는 기준이 돼요.

### 사는 층이 달라요

Orca는 작업 하나에 git worktree 하나와 에이전트 터미널, 브라우저 탭을 붙여 주고 diff 리뷰와 PR까지 앱 안에서 끝내는 데스크톱 앱이에요. Herdr는 tmux와 같은 자리에 있어요. 백그라운드 서버가 pane과 프로세스를 들고 있고 터미널 UI는 붙었다 떨어졌다 하는데, pane 안의 에이전트를 알아보고 그 상태를 사이드바로 올려 준다는 점이 다르죠.

그래서 둘은 서로를 대신하기보다 위아래로 쌓여요. Orca의 터미널 탭도 그냥 터미널이니 그 안에서 `herdr`를 띄울 수 있거든요.

*[그림] 왼쪽부터 Orca만, Herdr만, Orca 터미널 안의 Herdr예요. "추정"은 실제 Orca 터미널에서 해 보지 않은 부분이에요 (직접 그린 그림).*

**Orca**

- Electron 데스크톱 앱과 PTY를 드는 데몬
- 워크트리마다 diff 리뷰, 브라우저 탭, Design Mode
- iOS·Android 앱, 봇, 예약 자동화까지 한 제품에
- 지원 에이전트를 기본으로 전권 플래그로 띄워요

**Herdr**

- Rust 바이너리 하나, 서버와 TUI 클라이언트
- pane마다 상태 표시, `agent wait`로 서로 기다리기
- 폰에서는 SSH 앱으로 붙여요
- 에이전트를 감싸지 않고 diff 리뷰·브라우저는 없어요

### 가짜 에이전트 셋으로 Herdr를 돌려 봤어요

Herdr 0.9.5 릴리스 바이너리를 받아 체크섬을 맞춘 뒤 가짜 HOME과 가상 터미널 안에서 돌렸어요. 진짜 Claude Code 대신 자기 상태를 `pane report-agent`로 알리는 bash 스크립트 셋을 짰고요. builder는 계속 일하고, deployer는 "Approve deploy to staging? (y/n)"에서 멈추고, helper는 처음부터 쉬어요.

*[그림] 텍스트로 옮긴 Herdr 화면이에요. 왼쪽 아래 agents 목록에 builder·deployer·helper가 working·blocked·idle로 보여요 (직접 실행).*

스크립트 열 줄 남짓으로 가짜 에이전트가 사이드바의 정식 에이전트가 됐고, blocked는 워크스페이스 줄까지 올라갔어요.

막힌 deployer에게 답도 보내 봤어요. `agent prompt`는 blocked 에이전트에 입력을 보내지 않는데, 문서에 적힌 그대로예요. 자동화가 승인 창에 엉뚱한 프롬프트를 쳐 넣는 사고를 막으려는 거죠. 답이 들어간 건 한 단계 낮은 `pane send-keys`였어요.

### 떼었다 다시 붙여도 그대로였어요

클라이언트를 떼자 클라이언트만 끝나고 서버는 남았어요. 화면이 하나도 붙어 있지 않은 8초 뒤에 새 클라이언트로 다시 붙어 보니 builder는 그사이에도 계속 찍고 있었더라고요.

*[그림] 다시 붙인 화면이에요. builder는 step 22까지 이어서 찍었고 deployer의 대화와 feat-a 워크트리도 그대로 있어요 (직접 실행).*

- 9 → 18 step: 화면을 뗀 8초 동안 builder가 계속 돈 만큼 (1회)
- 1.08 초: `agent wait --until blocked`가 돌아오기까지, 가짜 에이전트 (1회)
- 25,440 KB: 서버 RSS, 가짜 에이전트 셋 기준 (1회)
- 2 건: 서버가 뜨자마자 `herdr.dev`로 보내려던 요청, 가짜 `curl`로 막음 (1회)

이건 프로세스가 살아 있어서 생기는 지속성이에요. 서버 자체가 내려가면 프로세스는 끝나고, 문서에 따르면 그때는 레이아웃이 돌아와요. Orca도 구조는 같아서 앱이 꺼져도 데몬이 PTY를 들고 있지만 재부팅하면 프로세스는 끝나죠.

바깥 연결도 봤어요. 텔레메트리 설정은 없는데 서버가 뜨자마자 새 버전과 에이전트 감지 규칙을 `curl`로 물으려 했어요. 가짜 `curl`을 앞에 둬서 실제 요청은 나가지 않았고요.

### pane의 환경변수는 처음 띄운 터미널에서 와요

겹쳐 쓸 때 가장 궁금했던 부분이에요. Orca 터미널에는 `ORCA_PANE_KEY` 같은 변수가 붙고, Orca가 깐 에이전트 훅은 이 값으로 어느 탭의 에이전트인지를 보고해요. 진짜 Orca 터미널을 쓰는 대신 가짜 값 둘로 확인해 봤어요.

1. **서버를 A 값으로**: `ORCA_PANE_KEY=fake-orca-pane-A`를 넣고 Herdr 서버를 띄웠어요.
2. **새 탭은 B 값으로**: `fake-orca-pane-B`를 넣은 CLI로 새 탭을 열었어요.
3. **pane에는 A가**: `ORCA_*`는 서버 환경 그대로 모든 pane에 들어갔고 B 값은 쓰이지 않았어요.

실제 Orca라면 Herdr 서버를 처음 띄운 탭의 값이 모든 pane에 남는다는 얘기예요. 그 탭을 닫으면 값은 낡아 버리고, 훅은 엉뚱한 탭에 상태를 올리거나 실패할 수 있겠죠. 상속은 가짜 값으로 확인했지만 실제 보고는 해 보지 않은 추정이에요. 다만 같은 문제를 푸는 서드파티 도구 `herdr-in-orca`의 README가 정확히 이 이유를 적고 있어요.

### Orca 안에서 Herdr, 실제로 쓰는 사람들

쓰는 사람은 있어요. 다만 찾은 근거는 모두 GitHub 이슈였고 공식 통합은 없어요. Orca는 Herdr를 터미널 멀티플렉서로 넣자는 제안을 받지 않았고, Herdr 메인테이너는 특정 래퍼용 통합을 넣지 않겠다고 답했거든요. 그래서 사람들은 그냥 Orca 터미널에서 `herdr`를 치고, 생기는 문제는 이슈로 올리거나 작은 도구로 메워요.

*[그림] Orca의 탭 줄이에요. 한 워크트리 안에 터미널과 파일, 브라우저 탭이 나란히 있어요 (공식 문서 사이트).*

- #32268: Herdr에서 우클릭하면 Orca 메뉴가 Herdr 메뉴 위로 같이 열려요
- #22959: Orca 터미널에서 herdr 접두키를 쓸 수 없어요
- #23215: kitty 키보드 프로토콜이 켜져 있으면 Ctrl+Space가 바이트를 보내지 않아요
- #15502 댓글: 원격에서 여러 줄 붙여넣기가 줄마다 실행돼요
- #38551: Orca의 Chat UI가 Herdr와 함께 동작하지 않아요

얻는 것도 분명해요. 워크트리 폴더를 보는 Orca의 diff 리뷰와 브라우저 탭은 Herdr가 어디서 돌든 그대로이고, 같은 세션을 Ghostty나 폰의 SSH 앱에서도 붙일 수 있으니까요. 이 절차는 제 Orca에서 실행하지 않았어요.

### 알게 된 것

Herdr는 가볍고 상태 보고 API가 단순했어요. 떼었다 붙이기는 tmux만큼 확실했고 가짜 HOME에 남은 건 40KB가 전부였죠. 아쉬운 점도 있었는데, 서버가 뜨자마자 `herdr.dev`에 두 번 묻는다는 걸 첫 화면에서 알려 주지 않아요.

Orca는 지금 쓰고 있는 앱이라 상태를 바꾸는 명령은 치지 않고 도움말과 문서만 봤어요. 문서는 꼼꼼했어요. 앱을 끄거나 재부팅했을 때 무엇이 살아남는지, 기본 실행 플래그가 무엇인지까지 정리돼 있더라고요. 지원 에이전트를 기본으로 전권 플래그로 띄운다는 것도 거기서 읽었어요.

그래서 권하는 순서는 이래요. 에이전트 몇 개를 돌리는 FE 개발자라면 Orca 하나로 시작해요. Herdr는 터미널만으로 가볍게 일하고 싶거나 SSH 서버의 세션을 어디서든 다시 붙이고 싶을 때 더하면 되고요. 겹쳐 쓴다면 Orca 쪽 상태 표시는 그 탭에서는 포기한다고 생각하는 편이 마음 편해요.

### 겹쳐 쓰면 (문서·이슈 기준)

**좋아지는 것**

- Orca의 diff 리뷰·브라우저 탭·PR 흐름은 그대로 써요
- 같은 세션을 Ghostty나 폰의 SSH 앱에서도 붙여요
- 손으로 띄운 `claude`에는 전권 플래그가 붙지 않아요

**감수할 것**

- 상태 표시가 Herdr 사이드바와 Orca 탭으로 나뉘어요
- 우클릭 메뉴·접두키·붙여넣기 충돌이 이슈로 보고됐어요
- 모든 pane이 서버를 띄운 탭의 `ORCA_*`를 물려받아요(가짜 값으로 확인)
- 워크트리·에이전트 훅 같은 기능이 양쪽에 겹쳐요

### 어디에 써먹을 수 있을까

- **오래된 화면 이관을 화면 묶음별 워크트리로 나눌 때** [아이디어]: 묶음마다 워크트리와 에이전트를 붙이고 브라우저 탭에서 새 화면을 열어 diff에 메모를 달아 돌려보내는 흐름이에요. 이 용도에 Herdr는 필요 없어요.
- **밤새 도는 작업을 SSH 개발 서버에 맡길 때** [아이디어]: 긴 회귀 테스트는 서버의 Herdr 세션에 맡기고 노트북의 Orca로 리뷰만 해요. Orca relay도 원격 세션을 살려 두니 Herdr는 선택이에요.
- **스크립트로 에이전트가 끝나기를 기다릴 때** [일부만 해 봤어요]: 가짜 에이전트로 `herdr agent wait`이 blocked는 1.08초, idle은 3.06초에 돌아왔어요. Orca 쪽은 도움말로만 확인했어요.
- **내 스크립트에 상태 표시를 붙일 때** [일부만 해 봤어요]: `pane report-agent`만 부르면 어떤 스크립트든 사이드바에 working·blocked·idle로 떠요. 방식은 가짜 에이전트로 해 봤고 E2E 쓰임은 아이디어예요.

### 설치 전에 알아 둘 것

- [높음] Orca는 지원 에이전트를 기본으로 `--dangerously-skip-permissions` 같은 전권 플래그로 띄워요. 사내 레포라면 Settings → Agents부터 확인하세요(문서).
- [중간] Orca는 익명 사용 텔레메트리(PostHog)가 기본으로 켜져 있어요. 짝지은 폰은 파일을 읽고 터미널에 입력할 수 있고요(문서).
- [중간] Herdr 서버는 뜰 때와 30분마다 `herdr.dev`에 새 버전과 감지 규칙을 물어요. `version_check`·`manifest_check = false`로 꺼요.
- [낮음] `herdr integration install claude`는 `~/.claude/settings.json`을 고쳐요(문서).

### Herdr부터 써 보려면

Orca 안에서 겹쳐 쓴다면 워크트리마다 `herdr --session <이름>`을 쓰세요.

```
# Herdr를 체크섬 확인 후 써 보기 (가짜 HOME, 업데이트 확인 끔)
curl -fsSL -o herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64
shasum -a 256 herdr     # fb77c223…a7e2
mkdir -p ~/herdr-try/.config/herdr
printf '[update]\nversion_check = false\nmanifest_check = false\n' > ~/herdr-try/.config/herdr/config.toml
chmod +x herdr && HOME=~/herdr-try ./herdr
```

## 세 줄 요약

- **Orca**(MIT, ★150,280)는 작업마다 git worktree와 에이전트 터미널, 브라우저 탭을 붙여 주는 데스크톱 ADE예요. diff 리뷰·커밋·PR, `orca` CLI, SSH·원격 서버, 모바일 앱, 봇·자동화까지 앱 하나에 들어 있고요. **Herdr**(Apache-2.0, ★53,866)는 어느 터미널에서나 띄우는 Rust 바이너리 하나짜리 터미널 런타임이에요. 서버가 pane을 들고 있어서 화면을 떼어도 에이전트는 계속 돌아요. pane마다 working·blocked·idle을 알려 주는 건 물론이고 CLI와 소켓 API로 에이전트끼리 서로를 기다리게 할 수도 있죠.
- Herdr 0.9.5는 sha256이 일치하는 공식 릴리스 바이너리를 받아 가짜 HOME에서 돌렸어요. 가짜 에이전트 셋의 상태는 그대로 구분됐고 `agent wait --until blocked`도 1.08초 만에 돌아왔어요. Ctrl+B q로 화면을 뗀 8초 동안에도 바쁜 pane은 step 9에서 18까지 계속 돌았고요. 서버는 뜨자마자 `herdr.dev`에 업데이트와 감지 규칙을 한 번씩 확인하려 했는데, 이건 가로채서 막았어요. Orca는 제가 지금 쓰고 있는 앱이라 CLI 도움말과 공식 문서로만 봤어요.
- Orca 이슈에 "I use Herdr in Orca's terminal" 같은 보고가 여러 건 있을 만큼, Herdr를 Orca 안에서 돌리는 사람은 실제로 있어요. 이슈에서 다루는 건 우클릭 메뉴 겹침, 접두키, 키보드 프로토콜이에요. 이렇게 쓰면 Orca의 리뷰·브라우저·모바일에 Herdr의 떼었다 붙이는 세션과 pane 상태가 더해지는 대신 상태 표시가 두 군데로 나뉘고 기능이 겹치며 입력이 부딪혀요. Orca 환경변수가 Herdr pane으로 엉뚱하게 넘어가는 문제도 있는데, 이건 가짜 값으로 확인했어요. 에이전트 몇 개를 돌리는 FE 개발자라면 Orca 하나로 시작하길 권해요. SSH 서버에서 오래 도는 세션이 필요해지면 그때 Herdr를 서버 쪽에 두고요.

> **주의: 2026-12-05에 덧붙여요**
>
> 이 글에서 Herdr라고 부른 것은 지금 Herdr TUI라는 이름의 원래 Herdr예요. Herdr에는 따로 데스크톱 앱과 iPhone·Android 앱이 있고, 그 앱에는 변경 사항 패널과 파일 패널, 기본으로 켜진 사용 통계가 있어요. 그래서 아래의 "모바일 앱 없음, diff 보기 없음, 텔레메트리 없음"은 TUI에만 맞는 말이에요. 자세한 비교는 [Rex·Orca·Herdr, 에이전트 터미널 직접 써 보고 비교](2026-12-06-rex-orca-herdr.html)에 있어요.

> **주의: 이 글은 일부만 직접 실행했고 나머지는 공식 문서와 공개 이슈로 정리했어요**
>
> Herdr는 공식 릴리스 바이너리를 가짜 HOME과 가상 터미널(pty) 안에서 돌렸어요. 진짜 Claude Code·Codex 대신 직접 짠 가짜 에이전트 스크립트를 썼고요. Orca는 제가 지금 작업에 쓰고 있는 앱이라 워크트리·터미널·탭을 만들거나 닫지 않기로 했어요. 그래서 `orca --help` 같은 읽기 전용 도움말과 공식 문서만 봤어요. 문서는 레포의 `docs/site` 소스로 읽었는데 orca.dev/docs와 내용이 같아요. "Orca 안의 Herdr"도 실제 Orca 터미널에서는 해 보지 않았어요. 공개 이슈와 서드파티 도구, 그리고 가짜 Orca 환경변수를 넣어 돌린 Herdr 실행 결과로 정리했어요. 그림은 두 프로젝트의 공식 이미지와 직접 그린 구조도, 실행 화면을 텍스트로 바꾼 캡처예요.

여러 에이전트를 한곳에서 다루는 도구는 Fieldbook에서 이미 두 번 봤어요. 조직도와 예산이 있는 [Paperclip](2026-12-01-paperclip.html), 사람과 에이전트가 같은 스레드에 있는 [OpenAgents](2026-12-01-openagents.html)요. 이번 둘은 그보다 한 층 아래, 에이전트가 실제로 도는 터미널과 작업 공간 쪽이에요. 저도 Orca에서 에이전트를 돌리고 있다 보니 두 가지가 궁금했어요. Orca와 Herdr는 뭐가 다를까, 그리고 Herdr를 Orca 안에서 돌린다는 사람들은 어떻게 쓰고 있고 그래서 뭐가 좋을까.

해커뉴스 댓글만 봐도 둘은 자주 같이 나와요. "herdr를 쓰다가 Orca로 완전히 갈아탔다"(2026-10-01)는 사람도, "Orca는 너무 무겁고 느려서 herdr로 옮겼다"(2026-10-30)는 사람도 있어요. "Orca가 VS Code라면 herdr는 Sublime Text 같다"(2026-07-29)는 비유도 나오고요. 같은 문제, 그러니까 에이전트 여러 개를 놓치지 않고 돌리는 문제를 서로 다른 층에서 풀었거든요. FE 개발자는 diff를 꼼꼼히 보고 브라우저로 화면을 확인하는 일이 많아요. 그래서 그 일을 어느 층이 맡느냐가 고르는 기준이 돼요.

## 두 도구는 사는 층이 달라요

Orca 문서는 자신을 "a desktop IDE for running multiple AI coding agents side by side"라고 소개해요. 작업 하나에 git worktree 하나와 에이전트 터미널, 브라우저 탭이 붙고 diff 리뷰와 커밋·PR까지 앱 안에서 끝내요. 터미널은 VS Code와 같은 xterm.js를 써요. 백그라운드 데몬이 PTY를 들고 있어서 Cmd-Q로 앱을 꺼도 에이전트는 계속 돌고요.

Herdr는 README에서 자신을 "the runtime your coding agents live on"이라고 한 줄로 소개해요. 문서에서는 "terminal workspace manager"라고 정의하고요. 백그라운드 서버가 pane과 프로세스를 들고 있고 터미널 UI, 그러니까 클라이언트는 붙었다 떨어졌다 해요. tmux와 같은 자리에 있는 도구지만 pane 안의 에이전트를 알아보고 그 상태를 사이드바로 올려 준다는 점이 다르죠. Electron 없이 바이너리 하나라서 Ghostty든 VS Code 터미널이든 폰의 SSH 앱이든 어디서나 돌아요.

그래서 둘은 서로를 대신하기보다는 위아래로 쌓여요. Orca의 터미널 탭도 그냥 터미널이니 그 안에서 `herdr`를 띄울 수 있거든요. 세 가지 배치를 아래 그림에 나란히 그려 봤어요.

*[그림] 직접 그린 구조도. 왼쪽부터 Orca만, Herdr만, Orca 터미널 안의 Herdr예요. "추정"은 실제 Orca 터미널에서 해 보지 않은 부분이에요.*

*[그림] Orca의 분할 화면. 한 워크트리에 에이전트와 브라우저, dev 서버 터미널, diff를 나란히 둬요. Claude 칸 아래에 보이는 "bypass permissions on"은 뒤의 주의점에서 다시 다뤄요. 출처: Orca 공식 README (Split Anything)*

*[그림] Herdr 공식 스크린샷. 왼쪽 사이드바에 워크스페이스(herdr, pi-extensions)와 에이전트 상태(pi idle, claude working)가 보이고 오른쪽 pane에서는 Claude Code가 돌아요. 라이트 버전이 없어서 원본을 줄여 썼어요. 출처: Herdr 공식 레포 assets/screenshot.png*

## 기능 비교표

칸마다 출처를 붙였어요. 문서로 확인한 건 (문서), 이번에 실행해서 본 건 (관찰), 소스 코드에서 읽은 건 (코드)예요. Orca 칸은 Orca 1.4.286의 CLI 도움말과 main ec56b6a 시점의 레포 문서를 기준으로 했어요. Herdr 칸은 레포의 `docs/versions/0.9.5`에 있는 0.9.5 문서와 실행 결과가 기준이고요.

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

Apple M5 Pro의 macOS 26.6.2에서 Herdr 0.9.5를 받아, 가짜 에이전트 셋을 두고 다섯 가지를 차례로 봤어요. 상태를 제대로 구분하는지, 막힌 에이전트에 답할 수 있는지, 떼었다 다시 붙여도 괜찮은지, pane 안의 환경변수는 어떤지, 바깥으로 어디에 연결하는지예요. 모든 명령은 Python 드라이버 `work/orca-herdr/scripts/drive.py` 하나가 순서대로 실행했고 출력은 `logs/herdr-run.txt`에 그대로 남겼어요. 글에 옮긴 출력에서는 사용자 이름만 같은 길이의 `fbuser`·`mymac`으로 바꿨어요.

### 릴리스 바이너리를 받아 체크섬 맞추기

README가 가장 먼저 권하는 설치 방법은 `curl -fsSL https://herdr.dev/install.sh | sh`이고 그다음이 `brew install herdr`예요. 저는 둘 다 쓰지 않고 2026-10-14에 나온 최신 안정판, GitHub 릴리스 v0.9.5의 macOS arm64 바이너리를 작업 폴더에 받았어요. 릴리스에 체크섬 파일은 따로 없어요. 대신 GitHub API가 자산마다 sha256 digest를 알려 줘서 그 값과 맞춰 봤어요.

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

22,536,176바이트짜리 바이너리를 받는 데 2.0초가 걸렸고 서명은 ad-hoc이었어요. master 브랜치는 2026-11-20 커밋 e8d7d97까지 나아갔지만 최신 릴리스는 그대로 0.9.5예요. CHANGELOG의 "Unreleased" 칸도 비어 있고요.

### 가짜 HOME, curl 가로채기, launchd 피하기

실행 전에 코드를 읽고 세 가지를 준비했어요. 먼저 Herdr는 설정·세션·소켓을 `~/.config/herdr`에, 상태를 `~/.local/state/herdr`에 둬요. 그래서 `env -i`로 환경을 비우고 HOME은 `work/orca-herdr/home`으로 바꿨어요. 다음은 네트워크예요. 텔레메트리 설정은 없지만 HTTP는 모두 `curl` 하위 프로세스로 보내요. `src/update.rs`의 주석에도 "Uses `curl` as a subprocess"라고 적혀 있고요. 이 점을 이용해 PATH 맨 앞에 가짜 `curl`을 뒀어요. 가짜 `curl`은 받은 인자를 적어 두고 종료 코드 7로 끝나기만 해요. 무엇을 부르려 했는지는 남고 실제 요청은 나가지 않죠.

마지막은 macOS에서만 있는 동작이에요. `herdr`는 서버를 자동으로 띄울 때 사용자 GUI launchd 도메인에 `dev.herdr.server.<pid>.<시각>`라는 한 번짜리 작업을 등록해요. 코드로는 `src/platform/macos/launchd_spawn.rs`에 있어요. 서버를 띄운 터미널 앱을 꺼도 서버가 살아남게 하려는 장치예요(herdr#4920). 끝난 작업은 로그아웃 때까지 목록에 남았다가 다음 실행 때 정리되고요. 0.9.5 문서에서는 launchd 이야기를 찾지 못했어요. 저는 제 로그인 세션을 건드리지 않으려고 `herdr server`를 직접 띄웠어요. 이러면 클라이언트는 이미 떠 있는 서버에 붙기만 하거든요.

```
env -i HOME=$W/home PATH=$W/shim:$W/bin:/usr/bin:/bin TERM=xterm-256color \
  HERDR_STARTUP_CWD=$W/demo herdr server &      # 소켓은 0.11초 만에 생김
herdr status
herdr                                          # 112x30 pty, 화면은 pyte로 텍스트로
```

TUI는 Python `pty`로 띄운 112×30 가상 터미널에 붙이고 화면은 pyte 0.8.2로 텍스트로 옮겼어요. 그런데 pyte가 Herdr의 비공개 장치 상태 질의 `CSI ? n`에서 예외를 내더라고요. 그 질의만 무시하도록 감싸서 넘어갔어요. 처음 붙으면 환영 카드가 뜨고 Enter를 누르면 설정의 integrations 탭이 열리면서 PATH에서 찾은 에이전트를 보여 줘요. 깨끗한 PATH라 pi부터 grok까지 전부 "not found"였어요. 아무것도 설치하지 않고 Esc로 닫았어요. 설정 파일에 생긴 건 `onboarding = false` 한 줄뿐이었고요.

### 가짜 에이전트 셋, pane 상태 셋

진짜 Claude Code·Codex는 돌리지 않았어요. 대신 문서의 "Add Herdr support to your agent" 방식을 따라 자기 상태를 `pane report-agent`로 알리는 bash 스크립트를 짰어요. builder는 1초마다 한 줄씩 찍으며 working 상태로 있어요. deployer는 2초 일하다가 "Approve deploy to staging? (y/n)"에서 멈춰 blocked가 돼요. helper는 처음부터 idle이고요. 네트워크도 모델도 쓰지 않는 스크립트예요.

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

*[그림] pyte로 텍스트로 바꾼 Herdr 화면(112×30). 왼쪽 아래 agents 목록에 builder·deployer·helper가 보여요. 텍스트로 옮기면서 색은 빠졌는데, pyte가 읽은 글자색은 working ● #f9e2af(노랑), blocked ● #f38ba8(분홍), idle ○ #a6e3a1(초록)이었어요. 직접 실행한 화면이에요.*

에이전트가 자기 상태를 직접 알리면 Herdr는 그 보고를 믿고 워크스페이스 줄까지 blocked로 올려요. 스크립트 열 줄 남짓으로 가짜 에이전트가 사이드바의 정식 에이전트가 된 셈이에요. 헷갈린 게 하나 있었는데, `--agent`로 보고한 이름은 표시용일 뿐 CLI에서 대상을 가리키는 이름은 아니더라고요. 문서대로 손으로 띄운 에이전트는 이름이 없어서 pane ID(`w1:p2`)로 부르거나 `agent rename`으로 이름을 붙여 줘야 해요.

### 막힌 에이전트에 답하기

blocked 상태인 deployer에게 답을 보내 봤어요. `agent prompt`, `agent send-keys`, `pane send-keys`를 차례로 써 봤어요.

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

`agent prompt`가 blocked 에이전트에 입력을 보내지 않는 건 문서에 적힌 그대로예요. 다른 에이전트나 스크립트가 승인 창에 엉뚱한 프롬프트를 쳐 넣는 사고를 막으려는 거죠. 반대 방향의 경고도 있어요. 문서는 "idle status is not authorization to approve an action"이라며, 감지가 틀려 승인 창이 idle로 보일 수 있으니 자동화가 idle만 믿고 입력하지 말라고 적어요. `agent send-keys`는 이 가짜 에이전트에 `agent_not_ready`를 돌려줬어요. 답이 들어간 건 한 단계 낮은 `pane send-keys`였어요. 그 뒤 3초짜리 "배포"가 끝나자 `agent wait`가 3.06초 만에 돌아왔어요.

### 떼었다 다시 붙이기

클라이언트에 Ctrl+B, q를 보내자 클라이언트는 종료 코드 0으로 끝났고 서버는 그대로 남았어요. 화면이 하나도 붙어 있지 않은 8초 동안 builder가 계속 돌았는지 보려고 새 클라이언트로 다시 붙었어요.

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

*[그림] 다시 붙인 화면. builder는 step 22까지 이어서 찍었어요. y로 답하고 배포가 끝난 deployer의 대화도, herdr worktree create로 만든 사이드바의 feat-a 워크트리도 그대로 있어요. 직접 실행한 화면이에요.*

이건 프로세스가 살아 있어서 생기는 지속성이에요. 재부팅을 포함해 서버 자체가 내려가면 프로세스는 끝나요. 문서에 따르면 그때는 레이아웃과 작업 폴더가 돌아오고 통합을 깐 에이전트만 대화를 이어 받는데, 서버 재시작 뒤 복원은 이번에 해 보지 않았어요. Orca도 구조는 같아요. 앱이 꺼져도 데몬이 PTY를 들고 있지만 재부팅하면 프로세스는 끝나죠. 다른 건 화면 쪽이에요. Herdr의 클라이언트는 어느 터미널이든 될 수 있는 반면, Orca의 화면은 Orca 앱과 거기에 짝지은 웹·모바일 클라이언트예요.

### pane 안의 환경변수는 처음 띄운 터미널에서 와요

Herdr를 Orca 안에서 돌릴 때 가장 궁금했던 부분이에요. Orca 터미널에는 `ORCA_PANE_KEY`, `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_ENDPOINT` 같은 변수가 붙어요. Orca가 깐 에이전트 훅은 이 값으로 "어느 탭의 에이전트인지"를 보고하고요. 예를 들어 Orca 소스의 `src/main/devin/hook-service.ts`는 `ORCA_PANE_KEY`가 없으면 보고하지 않아요. 진짜 Orca 터미널을 쓰는 대신 서버는 가짜 값 `ORCA_PANE_KEY=fake-orca-pane-A`로 띄웠어요. 그다음 다른 가짜 값 `fake-orca-pane-B`를 넣은 CLI로 새 탭을 열고 그 pane의 환경을 찍어 봤어요.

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

`src/pane.rs`를 보면 Herdr는 `TERM_PROGRAM`을 `herdr`로 바꾸고 iTerm·WezTerm·Kitty·tmux·Zellij의 식별 변수는 지워요. 그런데 `ORCA_*`는 서버 환경 그대로 모든 pane에 들어갔어요. 새 탭을 연 CLI의 B 값은 쓰이지 않았고요. 실제 Orca라면 Herdr 서버를 처음 띄운 Orca 탭의 값이 모든 Herdr pane에 남는다는 얘기예요. 그 탭을 닫거나 Orca를 다시 켜면 그 값은 낡아 버리죠. 이 부분은 실제 Orca에서 해 보지 않은 추정이에요. 다만 같은 문제를 푸는 서드파티 도구 [92khsang/herdr-in-orca](https://github.com/92khsang/herdr-in-orca)(`orca-link`, MIT)의 README가 정확히 이 이유를 적고 있어요. "Herdr panes are started by the Herdr server and inherit its environment: the Orca variables of whichever terminal started the server, if any, not those of the terminal you are looking at."

### 바깥 연결과 자원

1초 간격으로 `lsof -nP -i`를 돌려 herdr 프로세스를 26번 들여다봤는데 인터넷 소켓은 한 번도 보이지 않았어요. 대신 가짜 `curl`에는 서버가 뜨자마자 두 줄이 남았어요.

*실행 결과*

```
17:20:25 pid=99124 curl -sfL --retry 3 --connect-timeout 10 --max-time 20 https://herdr.dev/latest.json
17:20:25 pid=99123 curl -sfL --retry 2 --connect-timeout 5 --max-time 15 --max-filesize 262144 https://herdr.dev/agent-detection/index.toml
```

한 줄은 새 버전 확인이고 다른 한 줄은 에이전트 화면 감지 규칙(매니페스트) 갱신이에요. 코드를 보면 30분마다 다시 확인해요. 새 버전이 있어도 알림만 띄우니 설치하려면 사용자가 직접 `herdr update`를 쳐야 하고요. 감지 규칙은 받는 즉시 재시작 없이 적용된다고 문서에 적혀 있어요. 사내망에서 끄려면 `config.toml`에 `[update] version_check = false`, `manifest_check = false`를 넣으면 돼요. 참고로 서버를 직접 띄웠기 때문에 `launchctl list`의 `dev.herdr` 작업은 전후 모두 0개였어요.

두 번째 클라이언트가 붙어 있을 때 `ps`로 재 보니 서버 RSS는 25,440KB(CPU 0.2%), 클라이언트는 14,752KB(0.1%)였어요. 가짜 에이전트 셋을 돌린 값이라 진짜 에이전트가 쓰는 메모리는 빠져 있어요. 서버 로그에는 pane마다 스크롤백 한도가 `pane_scrollback_limit_bytes=10000000`, 약 10MB로 찍혀 있고요. 가짜 HOME에 남은 건 40KB였는데 설정과 `session.json`, 스냅숏 1개, 서버·클라이언트 로그, 감지 상태가 전부예요. Orca의 메모리는 지금 쓰고 있는 앱이라 재지 않았어요.

## Orca는 CLI 도움말과 문서로 봤어요

지금 쓰고 있는 Orca의 상태를 바꾸는 명령은 하나도 치지 않았어요. 앱 안에 든 셸 스크립트 런처 `orca`로 버전과 도움말만 확인했어요.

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

도움말에 나온 명령은 28묶음 249줄이에요. 워크트리와 터미널, 오케스트레이션, 브라우저 자동화부터 컴퓨터 사용, 모바일 에뮬레이터, 봇의 Slack·Gmail·캘린더 명령까지 들어 있어요. 이 중 Herdr를 겹쳐 쓸 때 쓸 만한 건 `terminal create`예요. 도움말은 이 명령을 "Creates a visible terminal tab without switching focus when possible"이라고 소개해요. `--command`로 시작 명령을 줄 수도 있고요. Herdr의 `agent wait`에 해당하는 건 `terminal wait --for exit|tui-idle`이에요. `serve` 도움말을 보면 기본 포트는 6768이고 localhost·LAN·Tailscale 주소를 받아요. `--grant-desktop-control` 없이는 짝지은 클라이언트가 이 맥의 화면을 조종하지 못한다고도 적혀 있어요.

비교에 중요한 사실만 문서에서 추렸어요. 처음 알고 있던 문서 주소 onorca.dev/docs는 orca.dev/docs로 넘어가더라고요.

- Cmd-Q로 끄거나 업데이트로 재시작하거나 앱이 크래시 나도 데몬이 에이전트를 살려 뒀다가 다시 붙어요. "Quit Completely"를 고르면 모든 터미널 세션을 끝내고 나가고요. 재부팅하면 프로세스는 끝나고 레이아웃과 스크롤백만 돌아와요.
- SSH 워크트리는 첫 연결 때 Orca가 원격에 자기 relay를 설치하고 그 relay가 원격 PTY를 들고 있어요. "Keep terminals alive until reset"이 기본값이라 노트북에서 앱을 닫아도 원격 세션은 남아요.
- 에이전트 상태는 OSC 제목과 에이전트 훅으로 판단해요. 훅은 Settings → Agents → Agent status hooks에서, 또는 `orca agent hooks status|on|off`로 켜고 꺼요. 에이전트 선택 상자로 띄우지 않고 손으로 친 바이너리는 못 알아볼 수 있다고 문서에 적혀 있고요.
- 지원 에이전트는 기본으로 전권 플래그를 달고 떠요. 문서는 이를 "The intent is that the worktree itself is the sandbox"라고 설명하는데, 워크트리는 폴더를 나눈 것일 뿐 OS 샌드박스는 아니에요.
- 모바일 페어링은 "not an enterprise read-only or per-repository sandbox"라고 적혀 있어요. 짝지은 폰이 파일을 읽고 터미널에 입력까지 할 수 있다는 뜻이죠.
- 미국 리전의 PostHog로 가는 익명 사용 텔레메트리가 기본으로 켜져 있어요. 앱 설정에서 끄거나 `ORCA_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`을 주면 꺼지고요. 프롬프트와 출력, 경로는 보내지 않는다고 적혀 있어요.

*[그림] Orca의 탭 줄. 한 워크트리 안에 터미널과 파일(AGENTS.md), 브라우저 탭이 나란히 있어요. 출처: Orca 공식 문서 사이트 소스 (posters/tab-split.jpg)*

## 어디가 더 강한가

### Orca가 강한 곳

FE 일의 뒷부분을 앱 안에서 끝낼 수 있어요. 에이전트가 고친 워크트리의 diff를 줄 단위로 보며 메모를 달아 되돌려 보내고 같은 워크트리의 브라우저 탭으로 화면을 확인하는 식이에요. Design Mode로 버튼 하나를 골라 에이전트 채팅에 붙일 수도 있고요. 워크트리가 기본 단위라서 "에이전트 셋에게 같은 버그를 맡기고 좋은 걸 고르기"도 클릭 몇 번이면 돼요. 모바일 앱, Slack·Linear·GitHub에서 부르는 봇, 예약 자동화, SSH·원격 서버·Cloud VM까지 한 제품에 다 있어요. 대신 앱이 크고 기능이 많다 보니 HN에는 "너무 무겁고 느리다"(2026-10-30), "UI 버그가 많다"(2026-11-04) 같은 댓글도 달려요.

### Herdr가 강한 곳

가볍고 어디서나 돌아요. 바이너리 하나에 가짜 에이전트 기준으로 서버 25MB, 클라이언트 15MB 정도였고 쓰던 터미널을 바꿀 필요도 없어요. tmux처럼 떼었다 붙이는 게 확실하고 SSH로 들어간 서버나 폰의 SSH 앱에서도 같은 세션을 그대로 열어요. 에이전트를 감싸거나 권한 플래그를 붙이지 않으면서 pane마다 상태를 알려 주고요. 문서에 따르면 왜 그 상태로 봤는지도 `herdr agent explain`으로 설명해 준대요. 에이전트끼리 조율하는 API도 단단해요. blocked 에이전트에는 프롬프트를 보내지 않고 `agent wait`는 서버가 이벤트로 기다려 주거든요. 대신 diff 리뷰와 브라우저, 모바일 앱은 없어요.

## Orca 안에서 Herdr 돌리기

### 실제로 그렇게 쓰는 사람이 있나요

있어요. 다만 찾은 근거는 모두 GitHub에 있어요. Reddit은 API가 403을 돌려줘서 보지 못했고 X와 웹 검색에서는 찾지 못했어요. 해커뉴스에도 둘을 비교한 댓글은 많은데 겹쳐 쓴다는 글은 없었고요. 두 프로젝트의 코드와 공식 문서도 서로를 언급하지 않아요. 클론에서 `herdr`·`orca` 단어를 검색한 결과가 0건이었어요.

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

"Herdr inside Orca"는 소수이긴 해도 실제로 쓰이는 방식이에요. 공식 통합은 없어요. Orca는 내장 통합을 받지 않았고(#10397 not\_planned) Herdr 메인테이너는 특정 래퍼용 통합을 넣지 않겠다고 했거든요. 그래서 사람들은 그냥 Orca 터미널에서 `herdr`를 치고 생기는 문제는 이슈로 올리거나 작은 도구로 메워요. 관련 프로젝트로 알고 있던 herdr-automations는 [DnzzL/herdr-automations](https://github.com/DnzzL/herdr-automations)(MIT, Go, ★46, "A prompt, a cron line, and a fresh git worktree per run — on Herdr")예요. herdrm은 macOS 14+ 네이티브 콘솔인 [missuo/herdrm](https://github.com/missuo/herdrm)(★797)인데, 라이선스가 PolyForm Noncommercial 1.0.0이라 GitHub에는 NOASSERTION으로 떠요. herdrm README는 herdr가 공식 GUI 앱을 내서 herdrm 개발이 멈출 수 있다고 적고 있어요. 그 공식 앱은 이번에 확인하지 않았어요.

### 어떻게 하나 (해 보지 않은 절차)

아래 절차는 문서와 이슈를 보고 쓴 거예요. 제 Orca에서는 실행하지 않았어요.

**로컬.** Orca에서 워크트리를 만든 다음 그 워크트리의 터미널 탭(Cmd-T)에서 Herdr를 띄워요. 그런데 Herdr의 기본 세션은 사용자당 하나뿐이라 그냥 `herdr`를 치면 워크트리 A의 탭과 B의 탭이 같은 세션을 보게 돼요. Orca의 구조에 맞추려면 워크트리마다 이름 있는 세션을 쓰는 편이 나아요.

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

**SSH 서버.** Orca Settings → SSH에 호스트를 넣고 워크트리를 만들 때 Run on에서 그 호스트를 고르면 Orca가 원격에 relay를 깔고 그 위에서 터미널을 열어요. 거기서 `herdr --session api`를 치면 Herdr 서버는 원격에서 돌죠. 노트북을 덮어도 Orca relay와 Herdr 서버는 각각 원격에 남아요. 폰에서는 Orca 모바일 앱 대신 SSH 앱으로 `herdr`를 붙여 같은 pane을 볼 수 있고요. 원격에 herdr가 없다면 서버에 바이너리를 직접 두거나, `herdr --remote`가 물어본 뒤 `~/.local/bin/herdr`에 설치해 주는 경로를 쓰면 돼요.

**설정 몇 가지(아이디어).** Orca 탭 제목을 Orca가 정하게 두고 싶다면 Herdr의 `ui.window_title = ""`를 써 볼 만해요. 문서도 이 값을 "Empty leaves the outer title alone"이라고 설명해요. 사내망이라면 `[update] version_check = false`, `manifest_check = false`를 넣어 두고요. Orca 훅이 맞는 탭으로 보고하게 하려면 Herdr 서버를 Orca 변수가 없는 환경에서 띄우거나 `orca-link` 같은 도구를 쓰면 돼요.

### 무엇이 좋아지나

- **Orca의 강점은 그대로 남아요.** 워크트리 단위 diff 리뷰와 브라우저 탭, Design Mode, PR 흐름은 모두 그 워크트리 폴더를 보거든요. Herdr가 어디서 돌든 상관없이 그대로 쓸 수 있어요.
- **세션을 Orca 밖에서도 열 수 있어요.** 같은 Herdr 세션을 Ghostty나 폰의 SSH 앱에서 붙이면 돼요. #10397이 바랐던 것도 바로 이 그림이었죠("the same terminals from Orca and from `herdr --session orca`").
- **에이전트끼리 조율하는 층이 하나 더 생겨요.** Herdr 스킬을 깐 에이전트는 옆 pane에 helper를 띄운 뒤 그 에이전트가 blocked가 될 때까지 `agent wait`로 기다릴 수 있어요. Orca relay가 없는 SSH 셸에서도 똑같이 돌고요.
- **탭 하나에 여러 에이전트.** Orca 탭 수를 늘리지 않고도 한 워크트리 안의 에이전트 여러 개와 dev 서버를 한 화면에 모을 수 있어요. 상태는 Herdr 사이드바 한곳에서 보면 되고요.
- **승인 창이 살아 있어요.** Herdr pane에서 손으로 띄운 `claude`에는 Orca의 기본 전권 플래그가 붙지 않아요. 그래서 승인 창이 뜨면 Herdr가 그걸 blocked로 보여 줘요.

### 무엇을 감수하나

- **상태 표시가 두 군데로 나뉘어요.** pane별 상태는 Herdr 사이드바에 있고 Orca 탭은 하나로만 보여요. 이번 실행에서 Herdr 클라이언트는 바깥 터미널 제목을 `mymac.local: demo`(호스트: 워크스페이스)로 썼어요. Orca는 OSC 제목과 훅으로 상태를 보니 이 탭을 에이전트로 알아보지 못할 거예요(추정). 거꾸로 Orca 훅이 깔린 Claude Code를 Herdr pane에서 띄우면 문제가 생길 수 있어요. 훅이 처음 서버를 띄운 탭의 `ORCA_PANE_KEY`로 보고하니 엉뚱한 탭에 상태가 뜨거나 낡은 값 때문에 실패할 수 있거든요. 상속 자체는 가짜 값으로 확인했지만 실제 보고는 추정이에요.
- **기능이 겹쳐요.** 워크트리, 분할·탭, 알림, 원격, 세션 복원, 에이전트 훅이 양쪽에 다 있어요. 워크트리만 해도 Orca 워크트리 안에서 `herdr worktree create`를 쓰면 관리자가 둘이 되죠. 특히 `herdr integration install claude`는 문서에 따르면 `~/.claude/settings.json`에 훅을 넣고 `hooks/herdr-agent-state.sh`를 만들어요. Orca도 `orca agent hooks`로 자기 에이전트 상태 훅을 따로 관리하니 한 에이전트에 두 도구의 훅이 같이 걸릴 수 있어요. Orca 훅이 정확히 어느 파일에 들어가는지는 확인하지 않았어요.
- **키와 마우스가 부딪혀요.** 보고된 것만 해도 우클릭 메뉴 두 개(#32268, #32566, #38551), 접두키(#22959), kitty 키보드 프로토콜에서 Ctrl+Space(#23215), 원격 붙여넣기(#15502 댓글)가 있어요. 이번 실행에서도 Herdr 클라이언트는 마우스 보고(1000·1002·1003·SGR 1006)와 포커스 이벤트, bracketed paste, kitty 키보드(`CSI >7u`)를 켰어요. 링크 팝오버나 Copy Context, 붙여넣은 이미지 칩 같은 Orca의 터미널 기능은 Herdr 화면 전체를 한 터미널로 보니 pane 단위로는 동작하지 않을 거예요(추정).
- **Orca의 에이전트 기능이 안쪽을 못 봐요.** 휴면·재개, 세션 기록, Chat UI, 모바일의 에이전트 목록은 Orca가 띄운 에이전트를 기준으로 해요. 그러니 Herdr pane 안의 에이전트는 빠질 거예요. Chat UI가 안 되는 건 #38551에 보고돼 있지만 나머지는 추정이에요.
- **자원이 조금 더 들어요.** 가짜 에이전트 기준으로 Herdr 서버와 클라이언트가 약 25MB·15MB를 더 쓰고 pane마다 스크롤백을 최대 약 10MB까지 잡아요. Orca 쪽 스크롤백에는 Herdr가 다시 그린 화면이 쌓여요(추정). 그래도 에이전트 자체의 메모리가 훨씬 크니 체감은 작을 거예요.

## 써 보니

### 좋았던 점

- Herdr의 상태 보고 API가 단순했어요. `pane report-agent` 한 줄이면 가짜 스크립트도 사이드바의 정식 에이전트가 되고 blocked는 워크스페이스까지 올라가더라고요.
- 자동화가 승인 창을 잘못 건드리지 않게 막는 장치가 기본으로 들어 있어요. blocked 에이전트에는 `agent prompt`가 입력을 보내지 않는 식이에요.
- 떼었다 붙이기가 tmux만큼 확실했고 남는 흔적도 작았어요. 바이너리 하나와 가짜 HOME 40KB가 전부였거든요.
- Orca 쪽은 문서가 꼼꼼했어요. 앱을 끄거나 크래시가 나거나 재부팅했을 때 무엇이 살아남는지부터 기본 실행 플래그, 텔레메트리가 보내는 내용까지 한 쪽씩 정리돼 있어요.

### 아쉬웠던 점

- Herdr는 서버가 뜨자마자 `herdr.dev`에 두 번 묻는데 첫 화면에서 그 사실을 알려 주지 않아요. 설정으로 끌 수는 있지만요.
- macOS에서 서버를 자동으로 띄울 때 사용자 launchd 도메인에 작업을 등록하는데, 이 동작이 0.9.5 문서에는 보이지 않았어요. 저는 코드와 CHANGELOG에서 봤어요.
- 직접 띄운 에이전트에는 `agent send-keys`가 `agent_not_ready`를 돌려줘서 한 단계 낮은 `pane send-keys`로 내려가야 했어요.
- Orca는 이번에 직접 써 보지 못해서 비교표의 Orca 칸은 모두 문서와 도움말 기준이에요.

> **주의: 회사 PC에서 먼저 확인할 것**
>
> Orca는 지원 에이전트를 기본으로 `--dangerously-skip-permissions`(Claude), `--dangerously-bypass-approvals-and-sandbox`(Codex) 같은 전권 플래그로 띄워요. 워크트리는 폴더를 나눌 뿐이니 사내 레포라면 Settings → Agents의 launch arguments부터 확인하세요(문서). 짝지은 폰에는 파일 읽기와 터미널 입력 권한이 생겨요(문서). Herdr는 서버가 뜰 때와 30분마다 `herdr.dev`에 버전과 감지 규칙을 물어요(관찰·코드). `herdr integration install claude`는 `~/.claude/settings.json`을 고치고요(문서). 둘을 겹치면 Herdr pane이 처음 서버를 띄운 Orca 탭의 `ORCA_*` 변수를 물려받아요(가짜 값으로 관찰).

## 어디에 써먹을 수 있을까

### 레거시 화면 이관을 화면 묶음별 워크트리로 (아이디어)

as-is/to-be 화면 비교처럼 브라우저로 결과를 확인하면서 diff를 꼼꼼히 봐야 하는 일에는 Orca가 잘 맞아요. 화면 묶음마다 워크트리를 만들어 에이전트를 붙인 다음 같은 워크트리의 브라우저 탭에서 to-be 화면을 열어 보고 diff에 메모를 달아 돌려보내는 흐름이죠. 여기엔 Herdr가 필요 없어요. 실행 플래그만 먼저 바꿔 두면 돼요.

### 밤새 도는 작업을 SSH 개발 서버에 (아이디어)

회귀 테스트를 돌리면서 고치는 긴 작업은 개발 서버의 Herdr 세션에 맡겨 두고 노트북의 Orca로는 그 서버를 SSH 워크트리로 열어 리뷰만 해요. 밖에 있을 때는 폰의 SSH 앱으로 `herdr`를 붙여 blocked인 pane만 확인하면 되고요. 사실 Orca relay도 원격 세션을 살려 두기 때문에 Herdr는 "Orca 없이도 들어가 볼 수 있는 길"이 필요할 때만 더하면 돼요.

### 스크립트로 에이전트 끝나기 기다리기 (Herdr 쪽은 해 봄)

가짜 에이전트로 해 보니 `herdr agent wait <pane> --until blocked`는 1.08초, `--until idle`은 3.06초에 정확히 돌아왔어요. 이걸로 빌드·배포 스크립트에 "에이전트가 질문하면 알림" 같은 일을 시킬 수 있어요. Orca에서는 `orca terminal wait --for tui-idle`이 같은 자리를 맡는데, 이건 도움말로만 확인했어요.

### 사내 스크립트에 상태 표시 붙이기 (방식은 해 봄, 쓰임은 아이디어)

이번 가짜 에이전트처럼 `"$HERDR_BIN_PATH" pane report-agent`만 부르면 어떤 스크립트든 Herdr 사이드바에 working·blocked·idle로 떠요. 이를테면 E2E 테스트가 2단계 인증 화면에서 사람 입력을 기다릴 때 blocked를 보고하게 해 두면, 여러 pane 가운데 어디를 봐야 하는지 바로 알 수 있죠. 보고는 `HERDR_ENV=1`일 때만 하도록 걸어 두면 Herdr 밖에서는 아무 일도 하지 않아요.

## 마치며

에이전트를 두세 개에서 다섯 개쯤 돌리는 FE 개발자라면 Orca 하나로 시작하길 권해요. 워크트리와 diff 리뷰, 브라우저 탭이 FE 일의 대부분을 덮어 주고 모바일과 SSH도 들어 있거든요. 시작하기 전에 Settings → Agents에서 기본 전권 플래그부터 확인하고 필요하면 텔레메트리도 끄세요. Herdr는 터미널만으로 가볍게 일하고 싶은 날, 또는 SSH 서버에서 오래 도는 세션을 어디서든 다시 붙이고 싶을 때 잘 맞아요. 둘을 겹쳐 쓸 생각이라면 워크트리마다 `herdr --session <이름>`을 쓰세요. Herdr 서버의 환경(`ORCA_*`)과 우클릭·접두키 문제도 미리 알고 시작하시고요. Orca 쪽 상태 표시는 그 탭에서는 포기한다고 생각하는 편이 마음 편해요.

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
