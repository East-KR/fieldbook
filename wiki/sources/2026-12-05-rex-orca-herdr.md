---
name: 2026-12-05-rex-orca-herdr
description: "원문 글: Rex·Orca·Herdr, 에이전트 터미널 비교. 코딩 에이전트를 여러 개 돌리는 터미널 앱 셋을 기능 하나하나 나란히 놓고, 쓰는 사람 눈으로 봤어요."
metadata:
  type: "article"
  title: "Rex·Orca·Herdr, 에이전트 터미널 비교"
  date: "2026-12-05"
  repo: "stablyai/orca"
  tags: ["AI", "터미널", "에이전트", "Claude Code", "문서 정리"]
  reading_minutes: 29
  byline: "superlogical.com/rex 읽는 데 29분 Rex 1.0.1 · Orca 1.4.290 · Herdr 앱 0.1.20 · Herdr TUI 0.9.5"
  human_page: "../../site/2026-12-05-rex-orca-herdr.html"
---

# Rex·Orca·Herdr, 에이전트 터미널 비교

코딩 에이전트를 여러 개 돌리는 터미널 앱 셋을 기능 하나하나 나란히 놓고, 쓰는 사람 눈으로 봤어요.

## 요약

Rex는 터미널과 원격에만 집중한 새 터미널이고, Orca는 워크트리부터 리뷰·PR·브라우저까지 넣은 앱이에요. Herdr는 이제 데스크톱 앱과 TUI가 따로 있고요. 앱은 띄우지 않고 문서와 코드로 비교했고, Rex의 CLI만 Docker에서 돌려 봤어요.

**판정: 쓰임에 따라 골라요** 터미널 품질과 원격이 먼저면 Rex, 리뷰와 PR까지 한 앱에서 끝내려면 Orca, 오픈소스에 내 맘대로 바꾸고 싶으면 Herdr 앱이 맞아요. 아무 SSH 세션에서나 붙어야 하면 Herdr TUI고요. 화면 체감은 직접 써 본 게 아니라 문서와 이슈에서 읽은 거예요.

### 터미널 밖의 일을 어디까지 앱이 맡나요

1. **Rex**: 터미널, 꺼도 도는 세션, 원격 머신까지 맡아요. git과 브라우저는 일부러 비워 뒀어요.
2. **Herdr 앱**: 거기에 워크트리와 변경 사항·파일 패널을 더했고, 나머지 화면은 에이전트에게 만들게 해요.
3. **Orca**: diff 리뷰, PR, 내장 브라우저, 에디터, 작업 분배, 봇까지 한 앱에 넣었어요.
4. **Herdr TUI**: 따로 창이 없고 아무 터미널이나 SSH 세션 안에서 도는 원래의 Herdr예요.

### 왜 셋을 한 표에 놓았나요

12월 3일에 Rex라는 터미널이 대기 명단 없이 풀렸어요. Ghostty를 만든 Mitchell Hashimoto의 회사 Superlogical이 낸 제품이라 해커뉴스 출시 글이 이틀 만에 1,000점을 넘겼죠. Fieldbook은 사흘 전에 Orca와 Herdr를 같이 쓰는 글을 썼던 터라, 셋을 나란히 놓으면 어떻게 보일지 궁금했어요.

셋 다 코딩 에이전트를 여러 개 띄워 놓고 누가 나를 기다리는지 보는 터미널이에요. 다른 건 터미널 바깥의 일을 어디까지 앱이 맡느냐예요.

*[그림] 세 앱이 맡는 범위를 15개 항목으로 그렸어요. 초록 원은 앱에 들어 있는 것, 빈 원은 없는 거예요 (직접 그린 그림).*

쓰다가 지난 글을 고칠 일도 생겼어요. Herdr에 데스크톱 앱과 모바일 앱이 따로 있다는 걸 그때 놓쳤거든요. 앱과 TUI는 서로의 에이전트를 보지 못하는 별개 프로그램이라 표에서도 칸을 나눴어요.

### Rex는 터미널과 원격에만 집중해요

Rex는 libghostty 엔진 위에 네이티브 터미널 앱과 멀티플렉서 서버를 합친 제품이에요. 셸과 프로그램은 서버가 돌리고 Mac이나 iPhone 앱은 거기 붙었다 떨어지는 화면이죠. tmux와 닮았지만 접두키도 `attach` 명령도 없어요. 앱을 닫으면 떼는 것이고 다시 열면 붙는 거예요.

무료이고 계정이 없지만 소스는 비공개예요. 화면 앱은 macOS 15 이상과 iPhone·iPad만 정식이고, Windows는 알파, Linux·Android 앱은 아직 없어요.

*[그림] Rex for Mac이에요. 사이드바가 호스트, 세션, 탭 순서로 묶이고 원격 머신의 탭도 같은 목록에 있어요 (출처: superlogical.com/rex).*

*[그림] 접이식 iPhone에서 연 Rex예요. 터미널 아래에 키 바가 붙어요 (출처: Superlogical 출시 글).*

가장 공을 들인 곳은 원격이에요. `rex server install ssh://user@host` 한 줄로 원격 Linux에 서버를 깔고, 원격 터미널의 localhost 링크를 ⌘-클릭하면 포트를 이어 내 브라우저에 띄워 줘요. 스크린샷을 붙여 넣으면 원격으로 올린 뒤 경로를 입력해 주고요. 반대로 워크트리, diff, 리뷰, PR, 내장 브라우저는 없어요. 그 자리는 lazygit 같은 터미널 프로그램이나 커뮤니티 플러그인이 메워요.

### Orca는 리뷰와 PR까지 한 앱에서 끝내요

Orca는 작업 하나마다 git worktree와 에이전트 터미널, 브라우저 탭, 에디터, diff 화면을 붙여 주는 Electron 앱이에요. MIT 라이선스고 데스크톱 세 플랫폼에 iOS·Android 앱도 있어요. 11월 한 달에 안정판이 35개 나왔을 만큼 빨리 바뀌어요.

에이전트가 쓴 코드의 diff 줄에 메모를 달아 한꺼번에 돌려보내고, 옆 탭 브라우저에서 화면 요소를 찍어 에이전트에게 넘기는 흐름은 넷 가운데 Orca에만 있어요. 작업 분배, 예약 실행, Slack이나 GitHub에서 일을 받는 봇도 제품 안에 들어 있고요.

*[그림] 코디네이터 에이전트가 워커 둘에게 일을 나눠 주고, 같은 대화를 폰에서도 봐요 (출처: stablyai/orca README).*

*[그림] diff 줄에 메모를 달아 에이전트에게 보내는 Annotate AI Diff예요 (출처: stablyai/orca 문서 그림).*

대가는 무게와 기본값이에요. 문서도 브라우저 탭과 워크트리 감시기가 메모리를 많이 쓴다고 적었어요. 새 에이전트는 권한 우회 플래그를 달고 뜨는데, Claude Code라면 `--dangerously-skip-permissions`예요. 문서가 직접 Manual로 바꾸라고 권해요.

### Herdr는 이제 프로그램이 넷이에요

herdr.dev 첫 화면은 이제 데스크톱 앱이에요. 그 밑에 터미널을 들고 있는 런타임 herdr-core가 있고, iPhone·Android 앱이 거기에 SSH로 직접 붙어요. 원래의 Herdr는 Herdr TUI라는 이름으로 남았고요. 넷 모두 Apache-2.0이에요.

Herdr 앱은 Rex와 같은 Ghostty 엔진을 쓰고 워크트리와 변경 사항 패널, 파일 패널까지 기본으로 줘요. 그 이상은 레이아웃 파일과 mod로 만드는데, 설명서가 `~/.config/herdr-app/AGENTS.md`라는 약 94KB 파일이라 사실상 에이전트에게 시켜서 바꾸는 앱이에요.

*[그림] 공식 예시 레이아웃 "Code"예요. 레이아웃 파일을 바꾸면 VS Code처럼도 만들 수 있어요 (출처: herdr.dev).*

*[그림] Herdr 모바일 앱에서 에이전트의 승인 질문에 답하는 화면이에요 (출처: herdr.dev/mobile).*

앱은 아직 0.1.20이에요. macOS 알림 센터 알림이나 창 여러 개 같은 기본기가 요청 목록에 있고, 사용 통계가 기본으로 켜져 있어요. TUI는 반대로 10월 14일의 0.9.5 뒤로 안정판이 없어요.

### 꺼도 도는 건 같고, 재부팅 뒤가 달라요

넷 다 창을 닫아도 에이전트는 계속 돌아요. 갈리는 건 컴퓨터를 껐다 켠 다음이에요. Rex는 프로그램이 자기를 다시 띄울 명령을 터미널에 알려 두는 OSC 7577이라는 규격을 냈는데, 지금 실제로 되는 건 Claude Code와 Pi뿐이라고 문서에 적혀 있어요.

상태 표시도 방식이 갈려요. Herdr TUI는 화면 글자를 읽어 23종을 알아보지만 틀릴 수 있고, Rex와 Herdr 앱은 프로그램이 OSC 7501로 직접 보고할 때만 표시해요. 틀리지는 않는 대신 내 에이전트가 그 신호를 보내는지부터 확인해야 해요.

**재부팅 뒤 대화 복구**

- Rex: Claude Code(훅 설치)와 Pi
- Orca: 기록에서 Resume, 18종 (수동)
- Herdr 앱: 문서상 Pi
- Herdr TUI: 통합을 깐 18종

**폰에서**

- Rex: iPhone·iPad, 푸시 없음
- Orca: 답장·커밋·에이전트 실행, 푸시 있음
- Herdr 앱: SSH 직결, 푸시 못 찾음
- Herdr TUI: 폰의 SSH 앱으로

폰에서 할 수 있는 일은 Orca가 가장 많아요. 다만 페어링한 폰은 워크스페이스 파일을 읽고 터미널에 입력할 수 있다고 문서가 적었고, 밖에서 쓰려면 Orca 계정과 중계 서버를 거쳐요.

### Rex CLI를 Docker 안에서 돌려 봤어요

Rex는 서버와 CLI가 한 바이너리라 화면 없이도 돌릴 수 있었어요. 공식 페이지가 계정 없이 주는 17.7MB짜리 Linux tarball을 `debian:stable-slim` 컨테이너에 읽기 전용으로 물렸어요. 설정 파일 없이 서버가 떴고 리스너는 Unix 소켓뿐이었어요.

옆 pane에서 명령을 돌리고 끝나길 기다렸다가 화면을 읽는 흐름이 한 줄씩이었어요. `run --wait`와 `wait`가 pane 안 프로그램의 종료 코드 3과 7을 그대로 돌려줬고요.

*[그림] 앱에서는 이런 pane들의 상태가 Activity 보기에 모여요 (출처: superlogical.com/rex).*

```
rex run -s demo --label bg --keep-open -- sh -c 'sleep 2; echo bg-done; exit 7'
rex wait bg -s demo        # exit=7
rex capture -b bg -s demo --trim   # bg-done
```

어긋난 곳도 하나 봤어요. 문서에 실린 `rex send --submit`이 안정판 1.0.1에서는 `unknown flag`였어요. 하루 뒤 프리뷰에 들어온 기능이더라고요. 서버를 껐다 켜니 세션과 창은 같은 ID로 돌아왔지만 끄기 전의 출력은 `capture`에 없었어요.

### 한눈에

**좋은 점**

- Rex: 설정 없이 뜨고 접두키가 없어요. 원격 서버 설치가 한 줄이에요.
- Orca: diff 리뷰, PR, 브라우저, 봇이 한 앱에 있어요.
- Herdr 앱: 소스가 열려 있고 화면을 통째로 바꿀 수 있어요.
- Herdr TUI: 아무 터미널에서나 돌고 대화 복구가 가장 넓어요.

**아쉬운 점**

- Rex: 소스가 비공개고 git·리뷰·브라우저가 없어요. Mac과 iPhone 밖은 반쪽이에요.
- Orca: 무겁고 배울 게 많아요. 기본 권한이 전권이에요.
- Herdr 앱: 0.1대라 기본기가 덜 찼고 통계가 기본으로 켜져 있어요.
- Herdr TUI: 11월 20일 뒤로 저장소가 조용해요.

### 어디에 써먹을 수 있을까

- **원격 서버에서 에이전트를 오래 돌릴 때** [아이디어]: Rex는 서버 설치가 한 줄이고 원격 dev 서버를 링크 클릭으로 열어요. Docker에서 서버와 CLI까지만 확인했고 SSH 연결은 해 보지 않았어요.
- **에이전트가 쓴 FE 코드를 리뷰할 때** [아이디어]: Orca는 diff 줄 메모와 내장 브라우저의 요소 찍기가 한 앱에 있어요. 권한 기본값은 먼저 Manual로 바꾸길 권해요.
- **스크립트로 pane을 띄우고 기다릴 때** [일부만 해 봤어요]: `rex run --wait`와 `rex wait`가 종료 코드를 그대로 돌려주는 걸 확인했어요. Orca와 Herdr 앱 쪽은 도움말로만 봤어요.
- **회사 PC에 깔기 전에** [아이디어]: 소스 확인이 필요하면 Rex는 빠져요. Orca와 Herdr 앱은 통계를 끄고 시작해야 하고, Herdr TUI가 가장 무난해요.
- **폰으로 에이전트에 답할 때** [아이디어]: 푸시가 필요하면 지금은 Orca뿐이에요. 계정 없이 쓰려면 Herdr 모바일이나 Rex iOS를 Tailscale과 함께 써요.

### 설치 전에 알아 둘 것

- [높음] Orca는 새 에이전트를 권한 우회 플래그로 띄워요. 회사 레포를 열기 전에 Agent Permissions를 Manual로 바꾸세요.
- [중간] Rex는 소스가 비공개라 텔레메트리가 없다는 문서의 약속을 코드로 확인할 수 없어요. 재개용 명령도 평문으로 저장돼요.
- [중간] Herdr 앱은 사용 통계가 기본으로 켜져 있고 mod에 샌드박스가 없어요. 남의 레이아웃은 내 권한으로 돌아요.
- [낮음] Orca 모바일을 페어링하면 폰이 워크스페이스 파일을 읽고 터미널에 입력할 수 있어요.

### 바로 시작하려면

셋 다 무료예요. Rex만 소스가 닫혀 있어요.

```
# Rex: superlogical.com/rex/download 에서 DMG, 원격 서버는
rex server install ssh://user@host

# Orca
brew install --cask stablyai/orca/orca

# Herdr 앱 / Herdr TUI
brew install --cask herdr-app
brew install herdr
```

## 세 줄 요약

- Rex는 Ghostty를 만든 Mitchell Hashimoto의 회사 Superlogical이 12월 3일에 공개한 터미널이에요. 네이티브 앱과 멀티플렉서 서버를 합친 제품이고, 원격 머신을 로컬처럼 쓰는 데 힘을 쏟았어요. git·diff·브라우저는 일부러 넣지 않았고요.
- Orca는 워크트리, diff 리뷰, PR, 브라우저, 봇까지 한 앱에 넣은 쪽이고, Herdr는 이제 데스크톱 앱과 TUI가 따로 있어요. Herdr 앱은 화면을 에이전트에게 시켜 뜯어고치는 데 초점을 뒀더라고요.
- 터미널 자체가 좋고 원격이 많으면 Rex, 리뷰와 PR까지 한곳에서 끝내려면 Orca, 오픈소스에 가볍고 내 맘대로 바꾸고 싶으면 Herdr 앱이 맞아요. 아무 SSH 세션에서나 붙어야 하면 Herdr TUI고요.

> **주의: 이 글은 대부분 공식 문서·코드·이미지로 정리했어요**
>
> 세 앱 모두 화면에 창을 띄워야 하는 데스크톱 앱이라 앱 자체는 실행하지 않았어요. 직접 돌린 건 Rex의 Linux 서버 바이너리뿐이고, Docker 컨테이너 안에서 CLI 기본 동작만 확인했어요. Herdr TUI 이야기 가운데 "돌려 봤다"는 부분은 12월 2일 글의 실행 기록이에요. 그래서 화면 느낌, 한글 입력, 속도 같은 체감은 문서와 공개 이슈에서 읽은 것이지 써 본 감상이 아니에요.

12월 3일에 Rex라는 터미널이 대기 명단 없이 풀렸어요. 만든 사람이 Ghostty의 Mitchell Hashimoto라 해커뉴스 출시 글이 이틀 만에 1,000점을 넘겼어요. Fieldbook에서는 사흘 전에 [Orca와 Herdr를 같이 쓰는 글](2026-12-02-orca-herdr.html)을 썼던 터라, 셋을 한 표에 놓으면 어떻게 보일지 궁금했어요.

이번에는 "어느 게 더 좋은가"보다 "하루 종일 쓰면 어떤가"에 맞췄어요. 분할 단축키가 뭔지, 창을 닫으면 에이전트가 죽는지, 폰에서 답할 수 있는지, 한글 입력에 열린 버그가 있는지 같은 자잘한 것들이요. 그런 걸 모으다 보니 표가 열두 개가 됐어요.

쓰다가 지난 글을 고쳐야 할 일도 생겼어요. Herdr에 데스크톱 앱과 모바일 앱이 따로 있다는 걸 그때 놓쳤거든요. 그 이야기부터 할게요.

## 셋은 어떤 앱인가요

셋 다 "코딩 에이전트를 여러 개 띄워 놓고 누가 나를 기다리는지 보는 터미널"이라는 점은 같아요. 다른 건 터미널 바깥의 일을 어디까지 앱이 맡느냐예요. Rex는 터미널과 세션, 원격까지만 맡아요. Orca는 그 위에 워크트리, 리뷰, PR, 브라우저, 봇을 다 얹었고요. Herdr 앱은 그 사이쯤에 있어요.

*[그림] 세 앱이 맡는 범위를 한 장으로 그렸어요. Herdr는 앱과 TUI가 별개 프로그램이라 칸을 나눴어요 (공식 문서·코드 기준으로 직접 그린 그림).*

### Rex, 터미널과 원격에만 집중해요

문서의 한 줄 정의는 "libghostty 코어 위에 만든 네이티브 터미널 앱과 멀티플렉서를 합친 새로운 종류의 터미널"이에요. 셸과 프로그램은 Rex 서버가 돌리고, Mac이나 iPhone 앱은 거기 붙었다 떨어지는 화면일 뿐이에요. tmux와 구조는 닮았는데 접두키도 `attach` 명령도 없어요. 앱을 닫는 게 떼는 것이고 다시 여는 게 붙는 것이거든요.

무료이고 계정이 없어요. 다만 소스는 공개하지 않았어요. 창업자가 해커뉴스 답글에서 직접 "its not open"이라고 적었고, 수익은 클라이언트나 서버를 파는 데서 내지 않겠다고 했어요. 화면 앱은 macOS 15 이상과 iPhone·iPad만 정식이에요. Windows 앱은 알파고 Linux·Android 앱은 아직 없어요. 서버는 macOS, Linux, FreeBSD, Windows에서 돌아요.

*[그림] Rex for Mac이에요. 왼쪽 사이드바가 호스트, 세션, 탭 순서로 묶여 있고, 원격 머신 staging-1의 탭도 같은 목록에 있어요 (출처: superlogical.com/rex).*

### Orca, 작업 하나에 필요한 걸 다 붙여요

Orca는 터미널이라기보다 문서 표현대로 "여러 AI 코딩 에이전트를 나란히 돌리는 데스크톱 IDE"예요. 작업 하나마다 git worktree 하나, 에이전트 터미널, 브라우저 탭, 에디터, diff 화면이 붙어요. Electron 앱이고 MIT 라이선스로 소스가 열려 있어요. macOS, Windows, Linux 데스크톱에 iOS·Android 앱도 있고요.

지난 글 뒤로도 사흘 사이에 릴리스가 셋 나왔어요. 11월 한 달 안정판이 35개였으니 거의 매일 바뀌는 셈이죠. 이 글은 12월 4일의 1.4.290 기준이에요.

*[그림] Orca의 README 대표 그림이에요. 코디네이터 에이전트가 워커 둘에게 일을 나눠 주고, 같은 대화를 폰에서도 보고 있어요 (출처: stablyai/orca README).*

### Herdr, 이제 프로그램이 넷이에요

12월 2일 글에서 Herdr를 "어느 터미널에서나 도는 Rust 바이너리"라고 썼는데, 그건 지금 **Herdr TUI**라고 불리는 원래 Herdr 이야기였어요. herdr.dev 첫 화면은 이제 **Herdr 앱**이라는 데스크톱 앱이고, 그 밑에 터미널을 들고 있는 런타임 **herdr-core**(명령은 `hc`)와 iPhone·Android용 **모바일 앱**이 있어요. 앱은 10월 23일에 0.1.4로 처음 나와 지금 0.1.20이에요.

중요한 건 앱과 TUI가 아무것도 나누지 않는다는 점이에요. 공식 FAQ가 "한쪽에서 띄운 에이전트는 다른 쪽에 보이지 않는다"고 적었고, 모바일 앱도 herdr-core에만 붙어요. 그래서 이 글의 표는 Herdr를 두 칸으로 나눴어요. 넷 모두 Apache-2.0이고 무료예요.

*[그림] Herdr 앱의 공식 예시 레이아웃 "Code"예요. 기본 화면은 훨씬 단순한데, 레이아웃 파일을 바꾸면 이렇게 VS Code처럼도 만들 수 있다는 걸 보여 주는 그림이에요 (출처: herdr.dev).*

*[그림] Herdr 앱 0.1.19의 기본 레이아웃 일부예요. 오른쪽 위 Files와 Changes가 파일 패널과 변경 사항 패널을 여는 버튼이에요 (출처: herdr-app 0.1.19 릴리스 노트).*

## 기능을 하나씩 나란히 놓아 봤어요

여기부터는 표가 이어져요. 칸마다 공식 문서나 코드에서 확인한 것만 적었고, 못 찾은 건 "없음"으로 뒀어요. 문서와 코드가 서로 다르게 말하는 곳은 코드 쪽을 따르고 따로 표시했어요.

### 값, 소스, 플랫폼

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 만든 곳 | Superlogical | Stably AI | Herdr, Inc. | |
| 값 | 무료, 수익 모델 미공개 | 무료, 유료 기능을 못 찾음 | 무료 | 무료 |
| 소스 | 비공개 | MIT | Apache-2.0 | Apache-2.0 |
| 계정 | 없음 | 기본은 불필요. 모바일 중계, 공개 링크, 봇 커넥터에만 | 없음 | 없음 |
| 버전 | Mac 1.0.0, Server 1.0.1 (12-03) | 1.4.290 (12-04) | 0.1.20 (12-03) | 0.9.5 (10-14) |
| 데스크톱 | macOS 15+ 정식, Windows 알파, Linux 없음 | macOS, Windows, Linux | macOS(Apple silicon), Linux, Windows x64 | macOS, Linux, Windows(바깥 터미널 안에서) |
| 모바일 | iPhone·iPad (iOS 26+) | iOS, Android (베타) | iOS, Android | 전용 앱 없음 |
| 깔기 | DMG, App Store | DMG·설치 파일, `brew install --cask stablyai/orca/orca` | DMG, `brew install --cask herdr-app` | `brew install herdr`, 설치 스크립트 |
| GitHub 스타 | (저장소 없음) | 156,453 | 3,888 | 54,246 |

Rex만 소스가 닫혀 있다는 게 가장 큰 차이예요. 터미널은 비밀번호와 키가 지나가는 곳이라 해커뉴스에서도 "오픈소스가 아닌 터미널은 못 쓰겠다"는 댓글이 여럿 달렸어요. 반대로 플랫폼은 Rex가 가장 좁아요. Mac과 iPhone이 없으면 지금은 서버와 CLI만 쓸 수 있죠.

### 화면 구성

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 묶음 단위 | 호스트 → 세션 → 탭 → pane | 호스트 → 프로젝트 → 워크트리 → 탭 그룹 → 탭 | 머신 → space → 탭 → pane | 세션 → 워크스페이스 → 탭 → pane |
| 탭에 들어가는 것 | 터미널만 | 터미널, 에디터, 브라우저, diff, PR | 터미널, mod 패널 | 터미널만 |
| 분할 | 좌우·상하, Best Fit, 균등화, 줌 | 탭을 가장자리로 끌어 분할, 종류 섞기, 줌 | 오른쪽·아래, 끌어서 옮기기·맞바꾸기, 줌 | 오른쪽·아래, 테두리 드래그, 줌, 맞바꾸기 |
| 뜨는 창 | 플로팅 pane, 최소화하면 캡슐로. Quick Terminal | Floating Workspace (워크트리에 안 묶인 터미널·브라우저) | peek (하위 에이전트를 겹쳐 보기) | 팝업 명령 |
| 탭 위치 | 위, 아래, 좌우 사이드바 중 선택 | 위 | 레이아웃 파일이 정함 | 위 또는 아래 |
| 사이드바 | 호스트·세션·탭 목록, Activity 보기 | 워크트리 카드, Tasks, Automations, Bots. 오른쪽에 탐색기·검색·Source Control·Checks·Ports | Spaces, Agents. 오른쪽에 Files, Changes | Spaces, Agents |
| 닫은 것 되살리기 | pane·탭·세션, 최대 10분 | 닫은 탭 다시 열기 | 못 찾음 | 못 찾음 |
| 창 여러 개 | 됨 | 안 됨 (요청 이슈 #6074) | 안 됨 (요청 이슈 #475, #948) | 터미널 창마다 붙이면 됨 |

Rex는 용어가 두 벌이라 처음에 한 번 헷갈릴 수 있어요. 앱에서는 탭과 pane이라 부르는데 CLI와 API에서는 window와 block이거든요. Orca는 탭 하나가 터미널일 수도 브라우저일 수도 diff일 수도 있어서, 에이전트 터미널 옆에 바로 dev 서버 화면을 붙이는 배치가 돼요. FE 작업에는 이게 꽤 커요.

### 터미널 기본기

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 엔진 | libghostty | xterm.js (WebGL, 안 되면 DOM) | Ghostty 코어 + GPUI | 바깥 터미널이 그림 |
| 테마 | 내장 41개, 라이트·다크 따로, Ghostty·iTerm 가져오기 | 라이트·다크 따로, Ghostty·Warp·Kitty 가져오기 | 기본 2개, 라이트·다크 따로 | 내장 여럿, 라이트·다크 자동 전환 |
| 리가처 | 됨, 끌 수 있음 | 자동 (알려진 폰트만) | 됨, 기본 꺼짐 | 바깥 터미널 따름 |
| 검색 | `⌘F` | `⌘F`, 정규식 | `⌘F` | 복사 모드 안에서 `/` |
| 복사 모드 (vi 키) | 있음 `⇧⌘C` | 없음 | 기본은 없음 | 있음 `prefix+[` |
| 스크롤백 | 터미널당 약 64MiB 고정 | 5,000줄 기본, 최대 50,000줄 | "수천 줄", 설정 키 못 찾음 | pane당 10MB |
| 이미지 | Kitty 그래픽스 | Kitty, Sixel, iTerm2 | Kitty 그래픽스 | Kitty (바깥이 지원해야) |
| 링크 | ⌘-클릭, `파일:줄`, Quick Look 미리보기 | 클릭하면 "Orca 브라우저 / 시스템 브라우저" 고르기 | ⌘-클릭, 파일 경로 | Ctrl-클릭 |
| 파일·스크린샷 붙여넣기 | 원격이면 올린 뒤 경로 입력 | 원격이면 올린 뒤 경로 입력 | 원격이면 복사한 뒤 경로 입력 | `--remote`일 때 클립보드 이미지 전달 |
| 한글 입력 | 조합 글자를 커서 자리에 표시. 한국어 관련 수정 이력 있음 | 열린 버그 여럿 (macOS 채팅 입력창 #50201, Windows #41915·#38889) | Windows에서 확정 글자가 빠지는 이슈 #1461 열림 | 0.9.5에서 접두키 문제 수정, IME 커서 설정 있음 |

터미널만 놓고 보면 Rex와 Herdr 앱은 같은 Ghostty 엔진을 쓰고, Orca는 VS Code와 같은 xterm.js예요. Rex는 화면과 스크롤백을 서버가 들고 있으면서도 스크롤·선택·검색은 앱의 네이티브 기능으로 돌아가요. tmux 안에서 스크롤할 때의 그 어색함을 없앴다는 게 Rex가 내세우는 점이죠.

한글 입력은 셋 다 직접 쳐 보지 못했어요. 릴리스 노트와 이슈로만 보면 Rex는 한국어 입력 관련 수정이 여러 번 들어갔고, Orca는 열린 한글 버그가 가장 많아요. 한글로 프롬프트를 많이 쓴다면 깔고 나서 가장 먼저 확인할 부분이에요.

### 꺼도 살아 있는 세션

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 앱을 닫으면 | 서버에서 계속 실행 | 데몬에서 계속 실행 | herdr-core에서 계속 실행 | 서버에서 계속 실행 |
| 앱 업데이트·크래시 | 앱만 닫히면 영향 없음. 서버가 재시작되면 재부팅과 같음 | 영향 없음, 스크롤백도 복원 | 영향 없음 | `herdr update`가 pane을 살려 둠 |
| 재부팅 뒤 배치 | 세션·탭·pane 복원 | 워크트리·탭·분할·스크롤백 복원 | 남겨 둔 pane이 새 셸로 | 레이아웃 복원 |
| 재부팅 뒤 에이전트 대화 | Claude Code(훅 설치 필요)와 Pi만 다시 띄움 | 자동은 아님. Session History에서 Resume, 18종 | OSC 7577을 보고하는 프로그램만. 문서상 Pi | 통합을 깐 18종을 `--resume`으로 |
| 깨끗이 끄기 | `rex server stop` | Quit Completely | pane이나 탭 닫기 | `herdr session stop` |

넷 다 "창을 닫아도 에이전트는 계속 돈다"는 건 같아요. 갈리는 건 컴퓨터를 껐다 켠 다음이에요. Rex는 프로그램이 "나를 이렇게 다시 띄워라"를 터미널에 알려 두는 OSC 7577이라는 규격을 냈는데, 지금 실제로 되는 건 Claude Code와 Pi뿐이라고 문서 표에 적혀 있어요. Codex나 Gemini CLI는 규칙만 있고 셸만 돌아와요. 이 부분은 오래된 Herdr TUI가 지금 가장 넓어요.

Rex를 Linux 서버에 둘 때는 함정이 하나 있어요. 로그아웃하면 세션이 다 죽을 수 있어서 `loginctl enable-linger`가 필요해요. `rex server install`이 가능하면 대신 켜 준다고 하고요.

### 원격 머신과 폰

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 원격 붙이기 | SSH 주소 하나. 원격에 서버 설치까지 해 줌 | SSH 대상 추가. 원격에 relay와 Node.js 설치 | Settings → Machines에서 SSH 호스트 선택 | `herdr --remote host`, `machine add` |
| 그 밖의 길 | 내장 Tailscale (머신에 Tailscale 없어도 됨) | Remote Orca Server(베타), Cloud VM(실험) | 임의 연결 명령, WSL | ssh 뒤 `herdr` |
| 원격 dev 서버 열기 | localhost 링크를 ⌘-클릭하면 자동 포워딩 | Ports 탭에서 감지된 포트를 한 번 클릭 | 못 찾음 | 없음 |
| 원격에서 로컬 브라우저 열기 | `rex open`, `BROWSER=rex-open` | 브라우저 탭을 원격 호스트 경유로 | 못 찾음 | 없음 |
| 폰에서 하는 일 | 세션 보기·입력, 키 바, 사진 첨부 Composer | 답장, 커밋, 워크스페이스 만들기, 에이전트 실행 | Inbox, 터미널 입력, 받아쓰기 | SSH 앱에서 좁은 화면 배치 |
| 폰 연결 방식 | QR 페어링, 내장 Tailscale·SSH | Orca Relay(계정 필요) 또는 LAN·Tailscale | SSH 직결, 중계 없음 | SSH |
| 폰 푸시 알림 | 아직 없음 (계획) | 있음 | 문서에서 못 찾음 (앱이 열려 있을 때 배너) | 없음 |
| 인증 | SSH·Tailscale에 전부 맡김. 자체 인증은 계획 | 기기별 토큰, 취소 가능 | SSH에 맡김 | SSH에 맡김 |

원격은 Rex가 가장 공을 들인 곳이에요. `rex server install ssh://user@host` 한 줄이면 원격 Linux에 서버를 깔고 부팅 때 뜨게 해 줘요. 원격 터미널에 찍힌 `localhost:5173` 링크를 ⌘-클릭하면 포트를 이어서 내 브라우저에 띄워 주고요. 스크린샷을 원격 터미널에 붙여 넣으면 파일을 올린 뒤 경로를 입력해 줘서 Claude Code에 이미지를 넘기기도 쉬워요.

*[그림] 접이식 iPhone에서 연 Rex예요. 왼쪽이 호스트별 세션 목록이고 오른쪽 터미널 아래에 키 바가 붙어요 (출처: Superlogical 출시 글).*

폰에서 할 수 있는 일은 Orca가 가장 많아요. 답장은 물론이고 커밋, 워크스페이스 만들기, 에이전트 실행까지 되고 푸시도 와요. 대신 대가가 있어요. 문서가 직접 "페어링한 폰은 워크스페이스 파일을 읽고 터미널에 입력할 수 있다"고 적었고, 밖에서 쓰려면 Orca 계정과 중계 서버를 거쳐야 해요. Herdr 모바일은 계정도 중계도 없이 SSH로 직접 붙는 쪽을 골랐어요.

*[그림] Herdr 모바일 앱이에요. 에이전트가 승인을 기다리는 화면에 폰에서 바로 답해요 (출처: herdr.dev/mobile).*

*[그림] Orca에서 워크트리를 만들 때 어디서 돌릴지 고르는 목록이에요 (출처: stablyai/orca 문서 그림).*

### 에이전트 상태와 알림

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 상태를 아는 방법 | 프로그램이 OSC 7501로 직접 보고 | 터미널 제목 시퀀스와 에이전트 훅 | 프로그램이 OSC 7501로 직접 보고 | 화면 규칙 + 훅 + 자체 보고 |
| 상태 종류 | working, blocked(권한·질문·인증), done, error, idle | 작업 중, Needs You, 끝남, 실패, idle | Working, Blocked, Done, Idle | working, blocked, done, idle |
| 알려진 에이전트 | 공식 표 없음. skill·훅은 Claude Code, Codex, OpenCode, Pi | 선택 상자에 40개. 깊은 통합은 Claude Code, Codex, Cursor CLI 등 몇 개 | + 메뉴에 19개. 보고 여부는 에이전트에 달림 | 23종 감지 |
| 보고 안 하는 프로그램 | 상태가 안 보임 | 선택 상자로 띄우지 않으면 안 보일 수 있음 | 상태가 안 보임 | 낯선 승인 화면을 idle로 볼 수 있음 |
| 모아 보기 | Activity 보기 `⌘.` | 사이드바 에이전트 행, Activity(실험) | Agents 사이드바, Priority 정렬 | 사이드바 Agents, Goto 피커 |
| 알림 | 시스템 알림, Dock 배지, 소리. 상태별로 켜고 끔 | 시스템 알림, 소리, Dock 배지, 폰 푸시 | 소리와 앱 안 토스트. macOS 알림 센터는 없음 (#120) | 토스트(기본 꺼짐), 소리 |
| 권한 기본값 | 에이전트를 감싸지 않음 | 권한 우회 플래그를 기본으로 넣음 | 감싸지 않음 (Codex는 `--no-daemon`만) | 감싸지 않음 |

상태 표시는 철학이 둘로 갈려요. Herdr TUI는 화면 맨 아래 글자를 읽어서 23종을 알아보는데, 틀릴 수 있어요. Rex는 "더는 화면으로 추측하지 않는다"고 못 박고 프로그램이 직접 말해 줄 때만 표시해요. Herdr 앱도 같은 OSC 7501을 받아 쓰고요. 틀리지는 않지만, 내가 쓰는 에이전트가 그 신호를 보내는지부터 확인해야 해요. 어느 에이전트가 보내는지 정리한 공식 표는 Rex에도 Herdr에도 없었어요.

*[그림] Rex의 Activity 보기예요. 탭을 일하는 것과 끝난 것으로 묶고 에이전트가 보고한 한 줄 상태를 보여 줘요 (출처: superlogical.com/rex).*

> **주의: Orca는 에이전트를 전권으로 띄워요**
>
> Orca는 새 에이전트를 띄울 때 각 CLI의 권한 우회 플래그를 기본으로 넣어요. Claude Code라면 `--dangerously-skip-permissions`예요. 문서도 "워크트리는 격리된 체크아웃이지 보안 샌드박스가 아니다"라고 경고하면서 Settings → Agents → Agent Permissions에서 Manual을 고르라고 권해요. Rex와 Herdr는 에이전트 명령에 손대지 않아요.

### 에이전트가 앱을 다루는 길

|  | Rex | Orca | Herdr 앱 · core | Herdr TUI |
| --- | --- | --- | --- | --- |
| CLI | `rex` (최상위 명령 30여 개) | `orca` (명령 묶음 약 27개) | `hc`, `herdr-app` | `herdr` |
| 새 pane에서 실행 | `rex run --split -- cmd` | `orca terminal create` | `hc run cmd` | `herdr pane run` |
| 끝나기 기다리기 | `rex wait` (종료 코드 전달) | `orca terminal wait --for exit|tui-idle` | `hc wait` | `herdr agent wait --until` |
| 화면 읽기 | `rex capture` | `orca terminal read` | `hc read` | `herdr pane read` |
| 스크립트 | Lua 5.1 (`rex do`, `init.lua`) | CLI + `--json` | mod (JavaScript) | 플러그인 (언어 무관) |
| API | 스스로 문서화하는 서버 API | CLI가 창구 | 소켓 API (OpenRPC) | 소켓 API (줄 단위 JSON) |
| 에이전트용 설명서 | `rex skill setup` | `orca skills install` | `hc --skill`, `AGENTS.md` | `herdr --skill` |
| 작업 나눠 주기 | 없음 (커뮤니티: rex-crew, bullpen 등) | 오케스트레이션 (코디네이터·워커·승인 게이트) | 부모·자식 에이전트, 끝나면 부모에게 메모 | `agent wait`로 직접 엮기 |
| 예약·이벤트 실행 | 없음 | 자동화 (cron, GitHub·Linear·Slack 이벤트, 웹훅), 봇 | 없음 | 없음 |
| MCP | 조종용 MCP 서버 없음 | MCP 서버를 앱에서 한 번 등록해 에이전트에 나눠 줌 | 없음 | 없음 |
| 그 밖 | 다른 기기의 앱에 액션 시키기 | 내장 브라우저 자동화, computer use, 모바일 에뮬레이터 | `herdr-app shot`으로 창 캡처 | - |

넷 다 "에이전트가 다른 pane을 띄우고, 기다리고, 읽는다"는 기본기는 CLI로 갖췄어요. 아무도 MCP 서버로 자기를 열지 않고 CLI와 스킬 파일을 쓴다는 것도 같고요. 차이는 그 위예요. Orca만 작업 분배, 예약 실행, Slack이나 GitHub에서 일을 받는 봇까지 제품 안에 넣었어요. Rex는 그 자리를 비워 뒀고, 커뮤니티 목록 awesome-rex에 벌써 241개 항목이 올라와 있더라고요.

### git, 리뷰, PR

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 워크트리 | 없음 | 작업 단위 자체. 설정 스크립트, 공유 폴더, 자동 정리 | 만들기·열기·지우기, 사이드바에서 레포 아래로 묶음 | 만들기·열기·지우기 |
| diff 보기 | 없음 | 합친 diff, 이미지 diff, 3-way 충돌 화면 | Changes 패널 | 없음 |
| 커밋 | 없음 | 파일별 스테이지, AI 메시지, push, pull | 전부를 한 번에 커밋 | 없음 |
| 줄에 메모 달아 에이전트에게 | 없음 | Annotate AI Diff | 없음 | 없음 |
| PR | 없음 | 만들기, 체크·리뷰·댓글 보기, 깨진 체크 고치기 | 없음 | 없음 |
| 이슈 트래커 | 없음 | GitHub, GitLab, Linear, Jira | 없음 | 없음 |
| 빈자리를 메우는 법 | lazygit, 커뮤니티 플러그인(rexdiff, git-wt 등) | - | mod를 만들거나 받아서 | 팝업으로 lazygit |

*[그림] Orca의 Annotate AI Diff예요. diff 줄에 메모를 달고 한꺼번에 에이전트에게 보내요 (출처: stablyai/orca 문서 그림).*

여기서 셋의 성격이 가장 분명하게 갈려요. Rex 공식 스크린샷에 "Git Changes"라는 탭이 보이는데, 그건 내장 기능이 아니라 터미널에서 돌린 lazygit이에요. 에이전트가 쓴 코드를 줄 단위로 보고 메모를 달아 돌려보내는 흐름은 지금 Orca에만 있어요. Herdr 앱의 Changes 패널은 diff를 보고 전체를 한 번에 커밋하는 데까지예요.

### 브라우저, 에디터, 파일

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 내장 브라우저 | 없음 | 워크트리마다 탭, 프로필, Chrome 확장, DevTools | 없음 (웹뷰 요청 #1082) | 없음 |
| 화면 요소를 에이전트에게 | 없음 | Design Mode, Grab·Annotate·Draw | 없음 | 없음 |
| 에디터 | 없음 (터미널 에디터) | Monaco, 워크트리 전체 찾기. LSP는 없음 | 기본은 없음. mod 부품으로 만들 수 있음 | 없음 |
| 파일 탐색 | 트리는 없음. Insert Path, Go to Directory | 탐색기, Quick Open `⌘P` | Files 패널 (읽기 전용 미리보기) | 없음 |
| 미리보기 | Quick Look `⌘Y` | Markdown 리치 에디터, HTML, PDF, 이미지, CSV, 노트북 | Markdown 뷰 부품 | 없음 |

FE 개발자에게는 내장 브라우저가 있느냐가 꽤 커요. Orca의 Design Mode는 화면에서 요소를 클릭하면 HTML과 계산된 CSS, 잘라 낸 스크린샷을 에이전트 입력에 붙여 줘요. Rex와 Herdr는 링크를 기본 브라우저로 넘기는 데서 끝나요. Orca 에디터에 LSP가 없다는 건 알아 둘 만해요. 문서도 "IDE가 아니라 에디터 우선"이라고 적었고, 타입 검사는 터미널 pane에서 돌리라고 해요.

### 설정과 확장

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 설정하는 곳 | 앱 설정 창 + 서버의 `init.lua` | 설정 화면 (항목 40개 안팎, 검색) | `~/.config/herdr-app/`의 파일들 | `config.toml` |
| 고치면 바로 반영 | Lua는 `rex config reload`를 쳐야 함 | 바로 | 저장하면 1초 안에 | `prefix+shift+r` |
| 키 바꾸기 | `rex.bind`, 키 시퀀스, 키 모드 | Settings → Shortcuts, 동작 105개 | `keys.json` | `[keys]` |
| 명령 팔레트 | `⇧⌘P` | `⌘K` "Search everything" | `⇧⌘P` | 없음 (Goto 피커) |
| 확장 방식 | Lua 파일, CLI를 부르는 외부 프로그램. 공식 플러그인 관리자는 없음 | 플러그인(알파), 스킬 | 레이아웃(JSON)과 mod(JavaScript) | 플러그인, 마켓플레이스 |
| 확장의 권한 | 내 권한으로 실행 | "신뢰하지 않는 소프트웨어로 다루라"고 문서에 적음 | 샌드박스 없음, 권한 묻지 않음 | 샌드박스 없음 |
| 옮겨 오기 | 온보딩이 tmux·Ghostty 설정을 에이전트로 옮김 | Ghostty·Warp·Kitty 테마, Conductor 이전 문서 | TUI 설정을 에이전트에게 옮기게 함 | - |

Herdr 앱은 설정 방식이 독특해요. 사람용 문서 사이트 대신 `~/.config/herdr-app/AGENTS.md`라는 약 94KB짜리 파일이 설명서고, 가이드는 "에이전트에게 이 파일을 읽히는 게 튜토리얼의 전부"라고 해요. 사이드바도 탭 줄도 mod로 만들어져 있어서 에이전트에게 "탭을 왼쪽에 세로로 둬"라고 시키면 파일을 고쳐 줘요. 재미있는 방식이지만 에이전트 없이 손으로 설정을 찾으려면 그 긴 파일을 읽어야 해요.

Rex는 설정이 둘로 갈려 있어요. 폰트와 테마, 알림은 앱 설정 창에서 하고 키와 액션은 서버 쪽 `init.lua`에 써요. 앱에서 기록한 단축키가 Lua 바인딩을 조용히 이긴다는 것도 문서에 있어요. dotfiles 하나로 다 관리하려는 사람에게는 아직 반쪽이에요.

### 자주 쓰는 단축키 (macOS)

| 동작 | Rex | Orca | Herdr 앱 | Herdr TUI (prefix = `ctrl+b`) |
| --- | --- | --- | --- | --- |
| 새 탭 | `⌘T` | `⌘T` | `⌘T` | `prefix+c` |
| 새 세션·작업 공간 | `⌘N` | `⌘N` (워크트리) | `⌘N` (space) | `prefix+shift+n` |
| 오른쪽 / 아래 분할 | `⌘D` / `⇧⌘D` | `⌘D` / `⇧⌘D` | `⌘D` / `⇧⌘D` | `prefix+v` / `prefix+minus` |
| pane 이동 | `⌥⌘`화살표 | `⌘]` / `⌘[` | `⌥⌘`화살표 | `prefix+h/j/k/l` |
| pane 확대 | `⇧⌘↩` | `⇧⌘↩` | `⇧⌘↩` | `prefix+z` |
| 명령 팔레트 | `⇧⌘P` | `⌘K` | `⇧⌘P` | `prefix+g` (Goto) |
| 빠른 이동 | `⌘K` (세션), `⌘P` | `⌘P` (파일) | `⌘P` | `prefix+w` |
| 터미널 찾기 | `⌘F` | `⌘F` | `⌘F` | `prefix+[` 뒤 `/` |
| 사이드바 | `⌘/` | `⌘B` | `⌘B` | `prefix+b` |
| 떼기 | 앱을 닫기 | 앱을 닫기 | 앱을 닫기 | `prefix+q` |

데스크톱 앱 셋은 분할과 확대 단축키가 똑같아요. Ghostty나 iTerm을 쓰던 손이면 바로 적응할 수 있어요. Herdr TUI만 tmux식 접두키를 쓰는데, 바깥 터미널 안에서 돌다 보니 키가 부딪히지 않게 하려는 거예요. Orca는 문서와 코드가 다른 곳이 있었어요. 문서는 팔레트를 `⌘J`, 분할을 `⌘\`로 적었는데 코드의 기본값은 `⌘K`와 `⌘D`더라고요. 표에는 코드 쪽을 적었어요.

### 밖으로 나가는 데이터

|  | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 사용 통계 | 없다고 문서에 명시 | 익명 통계를 PostHog로. 새 설치는 켜진 채 시작 | 하루 한 번 보고, 기본 켜짐 | 없음 |
| 끄는 법 | - | Settings → Privacy, `DO_NOT_TRACK=1` | Settings → Privacy, `DO_NOT_TRACK=1` | - |
| 업데이트 확인 | Mac 앱이 하루 한 번. 끌 수 없음 | Off / Check / Install 세 단계 | 끌 수 없음 (#207) | 30분마다, 설정으로 끔 |
| 중계 서버 | 없음 (Tailscale을 켜면 Tailscale 쪽) | 모바일 Relay, 봇 커넥터가 Orca Cloud 경유 | 없음 | 없음 |
| 알아 둘 것 | 재개용 명령을 평문으로 저장. 암호화는 계획 | 폰 푸시에 프로젝트·에이전트 글이 들어갈 수 있음 | 화면 기록을 암호화하지 않고 저장 | 서버를 띄울 때 herdr.dev에 두 번 요청 |
| 코드로 확인 가능 | 불가 (비공개) | 가능 | 가능 | 가능 |

Rex는 문서에 "텔레메트리도, 사용 분석도, 자체 크래시 보고도, 계정이나 라이선스 확인도 없다"고 적었어요. 넷 가운데 가장 깔끔한 약속인데, 소스가 없으니 코드로 확인할 길은 없어요. Herdr는 반대로 앱이 통계를 기본으로 보내지만 무엇을 보내는지 설정 화면에서 그대로 볼 수 있고 코드도 열려 있어요. 회사 PC에 깐다면 이 줄을 먼저 보세요.

## Rex CLI를 Docker 안에서 돌려 봤어요

Rex 앱은 창을 띄워야 해서 건너뛰었지만 서버와 CLI는 한 바이너리라 화면 없이 돌릴 수 있었어요. 공식 다운로드 페이지가 계정 없이 주는 Linux arm64 tarball은 17.7MB였고, 안에는 `rex` 바이너리 하나뿐이었어요. 설치 스크립트는 실행하지 않았어요. tarball을 풀어 `debian:stable-slim` 컨테이너에 읽기 전용으로 물려서만 돌렸어요.

### 서버 띄우고 세션 만들기

```
rex version
rex server start
rex new demo --cwd /tmp
rex ls
```

*실행 결과*

```
rex 1.0.1
commit: fd6318a2a8b1aeb29f554dc25d55aaaa8febbdb0
built: 2026-12-03T16:21:45Z
api: revision 31 (supports 0 to 31)

Rex server running at unix:///root/.local/state/rex/run/server.sock (pid 33)

LABEL  ID
demo   8b4cb5
```

설정 파일 없이 바로 떴어요. `rex server status`에는 `tailscale: disabled`가 찍혔고 리스너는 Unix 소켓뿐이었어요. 문서가 말한 대로 기본값에서는 밖으로 열린 문이 없더라고요.

### 옆 pane에서 실행하고 종료 코드 받기

에이전트가 가장 많이 쓸 흐름이에요. 테스트를 옆 pane에서 돌리고, 끝나길 기다렸다가, 화면을 읽어요.

```
rex run -s demo --label tests --split=below --wait -- sh -c 'echo running tests; sleep 1; exit 3'
rex run -s demo --label bg --keep-open -- sh -c 'sleep 2; echo bg-done; exit 7'
rex wait bg -s demo
rex capture -b bg -s demo --trim
```

*실행 결과*

```
block:01a24392-4e9a-7586-89a3-20652e2a1513
Error: exit status 3
run --wait exit=3

block:01a24392-52b5-7634-83a9-7bfb5bba908a
Error: exit status 7
wait exit=7

bg-done
```

`run --wait`와 `wait` 둘 다 pane 안 프로그램의 종료 코드를 그대로 돌려줬어요. 3과 7이 그대로 나왔죠. pane에 붙인 이름 `tests`, `bg`로 대상을 가리킬 수 있어서 ID를 외울 필요도 없었고요.

### 문서에는 있는데 안정판에는 없는 플래그

```
rex send -s demo --submit 'echo hello-from-rex; uname -sm'
```

*실행 결과*

```
Error: unknown flag: --submit

Usage:
  rex send [TEXT] [flags]
```

문서에 실린 `rex send --submit`이 안정판 1.0.1에서는 없는 플래그였어요. changelog를 보니 하루 뒤 프리뷰인 1.0.2-preview.1에 들어온 기능이더라고요. Rex는 석 달 동안 릴리스 항목이 132개였고 문서가 프리뷰 기능까지 싣고 있어요. 스크립트를 짤 때는 `rex version`으로 자기 서버 버전부터 확인하는 편이 안전해요.

### 서버를 껐다 켜면

세션 `proj`를 만들어 명령을 몇 개 돌린 뒤 `rex server stop`, `rex server start`를 했어요. `rex ls`에 `proj`가 같은 ID로 돌아왔고 창도 하나 그대로였어요. 다만 `rex capture`에는 새 프롬프트만 있었고 끄기 전의 출력은 없었어요. 문서도 서버 재시작에 대해서는 "세션, 탭, pane과 이름"만 말하고 화면 기록은 말하지 않아요. 컨테이너에서 root로 한 번 돌린 결과라 Mac 앱에서도 같은지는 확인하지 못했어요.

## 사용성으로 보면

표를 다 만들고 나서 앱마다 "매일 쓰면 이럴 것 같다"를 정리했어요. 앱을 직접 쓴 감상이 아니라 문서와 릴리스 노트, 공개 이슈에서 읽은 것이라는 점은 다시 적어 둘게요.

### Rex

배울 게 가장 적어요. 설정 없이 뜨고, tmux 접두키를 외울 필요가 없고, 분할과 전환이 다 ⌘ 조합과 명령 팔레트에 있거든요. 터미널 품질은 Ghostty 그대로고 스크롤과 검색이 네이티브라 "멀티플렉서 안에 있다"는 느낌이 없을 거예요. 원격 서버에서 에이전트를 돌리는 사람이라면 localhost 자동 포워딩과 스크린샷 올리기만으로도 값어치가 있어요.

대신 터미널 밖의 일은 전부 내 몫이에요. 워크트리도 diff도 리뷰도 없어서 lazygit을 띄우거나 커뮤니티 플러그인을 골라 깔아야 해요. 플러그인 관리자도 공식 제공이 아니고요. 재부팅 뒤 에이전트 복구는 Claude Code와 Pi뿐이고, 폰 푸시는 아직 없어요. 그리고 소스가 닫혀 있다는 점은 사람에 따라 시작도 못 할 이유가 돼요.

### Orca

할 수 있는 게 가장 많고 그만큼 배울 것도 많아요. 설정 항목이 40개 안팎이고 CLI 명령 묶음이 27개쯤이에요. 문서는 "레포 추가, 워크트리, 에이전트, 지켜보기, diff, 내보내기"가 전부라고 하지만 그 위에 채팅 UI와 봇, 오케스트레이션, 자동화가 얹혀 있죠. 한번 익히면 에이전트가 쓴 코드를 보고, 메모를 달아 돌려보내고, 브라우저로 확인하고, PR을 여는 일이 앱 하나에서 끝나요.

무겁다는 건 문서도 숨기지 않아요. 워크트리마다 파일 감시기가 돌고 브라우저 탭이 RAM을 가장 많이 쓴다고 적었고, 열린 이슈에도 RAM·CPU 건이 꾸준해요. 매일 릴리스가 나오다 보니 문서가 화면과 다른 곳도 있고요. 기본 권한이 전권이라는 점은 회사 레포를 열기 전에 꼭 바꿔야 해요.

### Herdr 앱

Rex와 Orca 사이에 있어요. 터미널은 Rex와 같은 Ghostty 엔진이고, 워크트리와 변경 사항 패널, 파일 패널까지는 기본으로 줘요. 그 이상은 mod와 레이아웃으로 내가, 정확히는 내 에이전트가 만들어요. 화면을 내 일하는 방식에 맞춰 바꾸는 걸 좋아하는 사람에게는 가장 재미있는 앱일 거예요. 소스가 열려 있고 계정도 없고요.

아직 0.1대라는 건 감안해야 해요. 열린 이슈가 PR을 합쳐 993개고, macOS 알림 센터 알림이나 창 여러 개 같은 기본기가 요청 목록에 있어요. 재부팅 뒤 대화 복구는 문서상 Pi뿐이에요. mod는 샌드박스가 없어서 남이 만든 레이아웃을 깔면 그 코드가 내 권한으로, 연결된 원격 머신에서도 돌 수 있어요. 통계가 기본으로 켜져 있다는 것도요.

### Herdr TUI

넷 가운데 유일하게 아무 터미널, 아무 SSH 세션 안에서 돌아요. 폰의 SSH 앱에서도, 회사 점프 서버 너머에서도 `herdr`만 치면 붙죠. 화면을 읽어 에이전트 23종을 알아보고, 재부팅 뒤 대화 복구도 가장 넓어요. 12월 2일에 가짜 에이전트 셋으로 돌렸을 때 상태 구분과 떼었다 붙이기는 문서대로 됐어요.

걱정되는 건 속도예요. 마지막 안정판이 10월 14일이고, 11월 20일 뒤로 저장소에 머지된 PR이 없어요. 그사이 앱은 6주 동안 17번 릴리스했고요. 8월 공식 글은 TUI가 "영원히 일급"이라고 했지만, 커밋 기록만 보면 무게가 앱 쪽으로 옮겨 갔어요. 이건 기록에서 읽은 관찰이고 공식 발표는 아니에요.

## 어디에 써먹을 수 있을까

### 원격 개발 서버에서 에이전트를 오래 돌릴 때 (아이디어)

Mac을 쓰고 일은 원격 Linux에서 한다면 Rex가 가장 잘 맞아 보여요. 서버 설치가 한 줄이고, 원격 dev 서버 화면을 링크 클릭으로 열 수 있거든요. Docker에서 서버와 CLI가 문서대로 도는 것까지는 확인했고, SSH로 붙이는 건 해 보지 않았어요.

### 에이전트가 쓴 FE 코드를 리뷰하고 화면까지 볼 때 (아이디어)

diff에 줄 메모를 달아 돌려보내고, 옆 탭 브라우저에서 화면 요소를 찍어 에이전트에게 넘기는 일은 Orca만 한 앱에서 돼요. 레거시 화면을 옮기는 일처럼 "고치고, 보고, 다시 시키기"가 반복되는 작업에 맞아요. 권한 기본값은 먼저 Manual로 바꾸길 권해요.

### 스크립트로 pane을 띄우고 끝나길 기다릴 때 (Rex 쪽은 해 봄)

`rex run --wait`와 `rex wait`가 종료 코드를 그대로 돌려주는 걸 확인했어요. 테스트를 옆 pane에서 돌리고 실패하면 `rex capture`로 로그를 읽는 스크립트는 몇 줄이면 돼요. Herdr TUI의 `agent wait`는 12월 2일 글에서 해 봤고, Orca와 Herdr 앱 쪽은 도움말로만 봤어요.

### 회사 PC에 깔기 전에 볼 것 (아이디어)

소스를 확인해야 하는 곳이면 Rex는 빠지고, 밖으로 나가는 통계가 문제라면 Orca와 Herdr 앱은 설정에서 끄고 시작해야 해요. Herdr TUI는 통계가 없고 업데이트 확인도 설정으로 끌 수 있어서 제약이 많은 환경에 가장 무난해요.

### 폰으로 에이전트에 답할 때 (아이디어)

푸시가 꼭 필요하면 지금은 Orca뿐이에요. 계정과 중계 서버 없이 쓰고 싶으면 Herdr 모바일이나 Rex iOS 앱을 Tailscale과 함께 쓰는 쪽이고, 그때는 앱을 열어 봐야 누가 기다리는지 알 수 있어요.

## 마치며

셋은 같은 자리를 두고 싸우는 것처럼 보이지만 맡는 범위가 달라요. Rex는 터미널과 원격을 아주 잘 만들고 나머지는 비워 뒀어요. Orca는 에이전트 작업의 처음부터 PR까지를 다 넣었고요. Herdr 앱은 뼈대만 주고 나머지는 에이전트에게 만들게 해요. 그래서 "어느 게 제일 좋은가"보다 "터미널 밖의 일을 앱에 맡길 건가, 내가 조립할 건가"를 먼저 정하면 고르기 쉬워요.

FE 개발자에게 하나만 권하라면 여전히 Orca예요. 리뷰와 브라우저가 한 앱에 있다는 게 화면 작업에서는 크거든요. 다만 Mac에서 원격 서버를 많이 쓰고 터미널 자체의 품질을 따진다면 Rex를 깔아 볼 이유가 충분해요. 무료고 계정도 없으니까요. 저는 Rex가 "터미널이 아닌 블록"을 내놓겠다고 한 내년이 궁금해요. 창업자가 "12개월 안에 터미널이 하나도 없는 Rex 스크린샷을 보게 될 것"이라고 했거든요.

```
# Rex: superlogical.com/rex/download 에서 DMG, 원격 서버는
rex server install ssh://user@host

# Orca
brew install --cask stablyai/orca/orca

# Herdr 앱 / Herdr TUI
brew install --cask herdr-app
brew install herdr
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Docker (debian:stable-slim, arm64) |
| 직접 돌린 것 | Rex Linux 서버 바이너리 1.0.1을 컨테이너 안에서 두 번, 합쳐 1분 미만. Mac·iOS 앱, Orca, Herdr 앱은 실행하지 않음 |
| 읽은 것 | Rex 공식 문서 38쪽·changelog·출시 글·창업자의 해커뉴스 답글, Orca 저장소 main 84262c2와 문서·릴리스 노트·CLI 도움말, herdr-app a5b0c75, herdr-core 0b968a2, herdr e8d7d97과 0.9.5 문서 |
| 라이선스 · 스타 | Rex 비공개 · Orca MIT ★156,453 · herdr-app Apache-2.0 ★3,888 · herdr Apache-2.0 ★54,246 (2026-12-05) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/orca`, `repos/herdr`, `repos/herdr-app`, `repos/herdr-core` |
| 폴더 밖에 남은 것 | Docker 이미지 `debian:stable-slim`. 컨테이너는 `--rm`으로 지워짐 |

이미지 출처

| 그림 | 출처 | 비고 |
| --- | --- | --- |
| 맡는 범위 비교 | 직접 그림 | 공식 문서·코드 기준 |
| Rex for Mac, Activity 보기 | superlogical.com/rex | 공식 제품 페이지 |
| Rex 접이식 iPhone | superlogical.com/updates/rex-available-to-everyone | 공식 출시 글 |
| Orca 대표 그림, 원격 선택, Annotate AI Diff | github.com/stablyai/orca (README, docs/assets) | MIT 저장소 |
| Herdr 앱 Code 레이아웃 | herdr.dev (herdrdev/herdr-layout-examples) | 공식 예시 |
| Herdr 앱 기본 레이아웃 | herdr-app 0.1.19 릴리스 노트 | 애니메이션의 마지막 프레임 |
| Herdr 모바일 | herdr.dev/mobile | 공식 페이지 |

```
docker run --rm -v <tarball 푼 폴더>:/rexbin:ro debian:stable-slim sh -x script.sh
rex version; rex help
rex server start; rex server status; rex whoami
rex new demo --cwd /tmp; rex ls; rex window ls -s demo; rex block ls -s demo
rex send -s demo --submit ...        # unknown flag (1.0.1)
rex run -s demo --label tests --split=below --wait -- sh -c '...; exit 3'
rex run -s demo --label bg --keep-open -- sh -c 'sleep 2; echo bg-done; exit 7'
rex wait bg -s demo; rex capture -b bg -s demo --trim
rex session inspect demo; rex block types; rex api list; rex config check
rex server stop; rex server start; rex ls; rex capture -s proj --trim
rex server stop --discard
```
