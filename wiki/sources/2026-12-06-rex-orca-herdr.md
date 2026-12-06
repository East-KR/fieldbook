---
name: 2026-12-06-rex-orca-herdr
description: "원문 글: Rex·Orca·Herdr, 에이전트 터미널 직접 써 보고 비교. 새로 나온 Rex와 Orca, Herdr(앱·TUI)를 같은 Mac에 직접 깔아 띄워 보고, 화면 캡처와 실측 숫자로 나란히 비교했어요."
metadata:
  type: "article"
  title: "Rex·Orca·Herdr, 에이전트 터미널 직접 써 보고 비교"
  date: "2026-12-06"
  repo: "stablyai/orca"
  tags: ["AI", "터미널", "에이전트", "오케스트레이션", "Claude Code"]
  reading_minutes: 26
  byline: "superlogical.com/rex stablyai/orca herdrdev/herdr-app 읽는 데 26분 Rex 1.0.0 / 1.0.1 · Orca 1.4.291 · Herdr 앱 0.1.20 (hc 0.1.23) · Herdr TUI 0.9.5"
  human_page: "../../site/2026-12-06-rex-orca-herdr.html"
---

# Rex·Orca·Herdr, 에이전트 터미널 직접 써 보고 비교

새로 나온 Rex와 Orca, Herdr(앱·TUI)를 같은 Mac에 직접 깔아 띄워 보고, 화면 캡처와 실측 숫자로 나란히 비교했어요.

## 요약

Rex 1.0, Orca 1.4.291, Herdr 앱 0.1.20(hc 0.1.23)과 Herdr TUI 0.9.5를 같은 Mac에 직접 깔아 띄워 보고 화면 캡처와 실측 숫자로 비교했어요. 터미널 품질과 원격은 Rex, diff 리뷰·브라우저·봇까지 한 앱은 Orca, 경량 오픈소스와 UI 개조는 Herdr 앱이 갈려요.

**판정: 쓰임에 따라 골라요** FE 리뷰·PR·내장 브라우저가 중요하면 Orca(1.04GB 코어·권한 기본값 주의), 원격 Linux와 네이티브 터미널 품질이 먼저면 Rex(337MB·비공개 소스), 오픈소스 경량 앱에 UI를 직접 개조하고 싶으면 Herdr 앱(211MB·통계 기본 ON)이 맞아요. 아무 SSH 세션 안에서나 붙어야 하면 19.8MB Herdr TUI고요.

### 터미널 바깥의 일을 어디까지 앱이 맡나요

1. **Rex 1.0**: libghostty 터미널, 꺼도 도는 서버, 원격 Linux·포트 포워딩까지 맡고 git·브라우저는 비워 뒀어요.
2. **Herdr 앱 0.1.20**: Ghostty+GPUI에 워크트리·Changes·Files 패널을 더했고, 24개 JS mod로 화면 전체를 개조해요.
3. **Orca 1.4.291**: 워크트리, Annotate AI Diff, PR, 내장 브라우저·Design Mode, 22종 훅, 오케스트레이션·봇까지 한 앱이에요.
4. **Herdr TUI 0.9.5**: 창 없이 아무 터미널·SSH 안에서 도는 19.8MB 초경량 서버예요. Herdr 앱과는 완전히 별개 프로그램이에요.

### 네 도구를 같은 Mac에 직접 깔아 봤어요

12월 3일에 Ghostty 창시자의 회사 Superlogical이 Rex를 공개했어요. 이번에는 문서만 읽지 않고 Rex 1.0.0, Herdr 앱 0.1.20(herdr-core 0.1.23), Herdr TUI 0.9.5를 Mac에 직접 설치하고, 이미 실행 중인 Orca 1.4.291의 CLI·훅·메모리 진단까지 한자리에서 검증했어요.

네 도구 모두 창을 닫아도 에이전트가 안 죽지만, 터미널 바깥의 일을 어디까지 앱이 책임지느냐가 완전히 달라요.

*[그림] 직접 설치·실행한 결과를 기준으로 네 도구가 맡는 범위를 16개 항목으로 그렸어요 (직접 그린 그림).*

직접 깔아 보니 문서만 볼 때는 놓치기 쉬운 차이도 바로 보였어요. Herdr 앱은 첫 실행 때 herdr-core를 따로 깔아야 하고, Rex는 macOS에서 서버를 재시작하면 pane은 돌아오지만 이전 출력은 비워졌어요.

### Rex 1.0: 설정 없이 뜨는 libghostty와 깔끔한 Activity 보기

DMG(77MB → 설치 204MB)로 깐 Rex는 첫 화면부터 비터미널 온보딩 블록으로 반겼고, 별도 설정 없이 바로 분할·한글 UTF-8·리가처가 선명하게 나왔어요.

실제로 표준 OSC 7501 상태 신호를 보내자 오른쪽 위 Activity 보기(`⌘.`)에 Blocked(Waiting for permission), Working(65% 원형 파이), Done이 실시간으로 묶였어요. `Rex.app`을 완전히 종료해도 `Rex Server`(71.5MB)가 살아 있어 출력이 그대로 남았고요.

*[그림] Rex 1.0.0에서 builder·reviewer·shell-info 세 pane을 분할해 띄운 실제 화면이에요 (직접 캡처).*

*[그림] Activity 보기(⌘.)를 열면 OSC 7501 신호가 Blocked·Working(65% 파이)·Done으로 분류돼요 (직접 캡처).*

```
rex run -s fieldbook-lab --label test-run --split=right --wait -- sh -c 'exit 3'  # exit=3
rex block call -s fieldbook-lab -b builder program_status  # OSC 7501 JSON 조회
```

다만 소스가 비공개고, git·diff·브라우저가 전혀 없어요. 안정판 1.0.1에 문서의 `rex send --submit`이 빠져 있거나 동명 세션이 중복 생성되는 엣지도 확인했어요.

### Orca 1.4.291: 310개 CLI, 22종 훅, diff 줄 메모까지 올인원

Orca는 작업 하나마다 git worktree, 터미널, 내장 브라우저, Monaco 에디터, diff·PR 화면을 묶어 주는 MIT 오픈소스 ADE예요. 바뀐 코드 줄에 메모를 달아 에이전트에게 돌려보내는 Annotate AI Diff와 브라우저 요소 찍기(Design Mode)는 넷 가운데 Orca에만 있어요.

실행 중인 1.4.291에서 CLI를 직접 확인해 보니 하위 명령이 310개였고, `orca agent hooks status`는 Claude Code·Codex·Cursor·Amp·Antigravity 등 22종 에이전트 훅을 자동 관리하고 있었어요. `orca terminal read --screen --json`은 실제 렌더링된 화면 프레임과 커서 페이징을 돌려줬고요.

*[그림] diff 줄에 메모를 달아 한꺼번에 에이전트에게 보내는 Annotate AI Diff예요 (출처: stablyai/orca, MIT).*

*[그림] Orca 1.4.291에서 22종 훅, diagnostics memory, terminal create/read --screen을 실측한 출력이에요 (직접 실행).*

대가는 무게와 기본 권한이에요. 앱 번들이 637MB이고, `orca diagnostics memory` 기준 앱 코어만 1,041MB(여러 워크트리 실사용 전체 2,419MB)였어요. 새 에이전트가 권한 우회 플래그로 뜨니 회사 레포 전에 Manual로 꼭 바꾸세요.

### Herdr 앱 0.1.20과 TUI 0.9.5: 가볍고 무한 개조, 대신 두 세계가 분리

Homebrew로 깐 `Herdr.app`(62MB)은 처음 열면 런타임 `herdr-core`(`hc 0.1.23`)를 `~/.local/bin`에 따로 설치하는 창부터 떠요. 설치 뒤 아까 Rex에 쏜 똑같은 OSC 7501 신호를 보내자 왼쪽 Agents 사이드바에 `Needs you`와 `Working`이 즉시 떴어요.

오른쪽 Changes 패널에서 수정한 `index.js`의 unified diff와 일괄 커밋 상자를 바로 쓸 수 있었고, `herdr-app do app.restart`를 해도 터미널이 안 끊겼어요. 심지어 `layout.switch --name win98` 한 줄로 앱 화면 전체를 Windows 98 스타일로 바꿀 만큼 24개 JS mod 개조 자유도가 높았어요.

*[그림] Herdr 앱 0.1.20에서 OSC 7501 상태 감지와 오른쪽 Changes 패널의 실시간 diff를 확인한 화면이에요 (직접 캡처).*

*[그림] Settings → Privacy에서 익명 통계가 기본 ON이지만, 실제 나가는 today.json 내용을 그대로 보여 줘요 (직접 캡처).*

원래의 Herdr TUI 0.9.5는 격리 서버 기준 RSS 19.8MB로 초경량이지만 Herdr 앱과 세션을 전혀 공유하지 않아요. 긴 HOME 경로(>104B)에서 Unix 소켓 `sun_path` 초과 에러가 나는 점도 실측으로 확인했어요.

### 아키텍처와 실측 메모리: 숫자로 보면 성격이 갈려요

같은 Apple Silicon Mac에서 네 프로그램을 직접 띄워 잰 용량과 메모리(RSS) 차이는 분명해요. Herdr TUI 서버 19.8MB, Herdr 앱+core 211MB(2 pane), Rex+Server 337MB(4 pane), Orca 앱 코어 1,041MB(실사용 전체 2,419MB) 순이에요.

네 도구 모두 백그라운드 서버·데몬 덕분에 앱 창을 닫아도 에이전트가 살지만, 상태 감지(OSC 7501 vs 22종 훅 vs 화면 매니페스트)와 재부팅 뒤 복구 범위가 서로 달라요.

*[그림] 네 도구의 클라이언트·백그라운드 서버·PTY 및 상태 신호 흐름을 비교한 아키텍처 도식이에요 (직접 그린 그림).*

*[그림] 같은 Mac에서 직접 잰 설치 용량, 실측 RSS 메모리, CLI 자동화 응답 비교 차트예요 (직접 그린 그림).*

- 211 MB: Herdr 앱 + herdr-core (2 pane 실측 RSS)
- 337 MB: Rex 앱 + Server (4 pane 실측 RSS)
- 1,041 MB: Orca 앱 코어 (diagnostics memory 실측)
- 19.8 MB: Herdr TUI 0.9.5 서버 단독 RSS

### 30초 선택 가이드: 단독 또는 하이브리드 조합

어느 하나가 절대 우위가 아니라, 터미널 밖의 리뷰·브라우저·자동화를 앱에 맡길지 여부가 기준이에요. FE 화면 확인과 diff 주석이 잦다면 Orca, 원격 Linux와 네이티브 터미널 품질이 우선이면 Rex, 오픈소스 경량 앱과 UI 개조를 원하면 Herdr 앱, SSH 점프 서버 안이라면 Herdr TUI를 고르면 돼요.

*[그림] 작업 방식에 따라 네 도구 중 하나나 하이브리드 조합을 고르는 30초 선택 가이드예요 (직접 그린 그림).*

### 직접 써 보고 정리한 장단점

**좋았던 점**

- Rex: 설정 없이 뜨는 libghostty 품질, 65% 진행률 파이·권한 대기 카드가 보이는 Activity 보기, 종료 코드를 돌려주는 `rex run --wait`.
- Orca: Annotate AI Diff, 내장 브라우저 Design Mode, 22종 관리형 훅, 310개 CLI, 오케스트레이션·봇·모바일 푸시까지 올인원.
- Herdr 앱: 62MB·211MB 경량 Apache-2.0, 워크트리·Changes 패널 기본 제공, 24개 JS mod와 `herdr-app do/shot` 개조 자유도.
- Herdr TUI: 19.8MB 서버로 아무 터미널·SSH에서 실행, 텔레메트리 없음, 23종 감지와 18종 재부팅 대화 복구.

**아쉬웠던 점**

- Rex: 비공개 소스, git·diff·브라우저 부재, 안정판 1.0.1의 `--submit` 누락·동명 세션 중복·서버 재시작 시 스크롤백 초기화.
- Orca: Electron 무게(번들 637MB, 앱 코어 1.04GB, 실사용 2.42GB)와 새 설치 기본값인 에이전트 전권 우회 플래그.
- Herdr 앱: 첫 실행 `herdr-core` 분리 설치, 0.1대라 macOS 알림센터·다중 창 미지원, 익명 통계 기본 ON, mod 샌드박스 없음.
- Herdr TUI: Herdr 앱과 세션 비공유, 긴 HOME 경로 `sun_path` 104B 제한, 2026-10-14 이후 안정판 릴리스 정체.

### 어디에 써먹을 수 있을까

- **에이전트가 쓴 FE 코드를 리뷰하고 화면까지 볼 때** [해 봤어요]: Orca는 Annotate AI Diff와 내장 브라우저 Design Mode, 22종 관리형 훅이 한 앱에 있어요. 1.4.291 CLI와 훅 상태를 직접 확인했고, 권한 기본값은 Manual로 바꾸길 권해요.
- **원격 Linux 서버에서 에이전트를 오래 돌릴 때** [일부만 해 봤어요]: Rex는 원격 서버 한 줄 설치와 localhost ⌘-클릭 자동 포워딩이 강점이에요. Mac GUI·Activity 보기·서버 유지까지 직접 확인했고 원격 SSH 연결은 문서 기준이에요.
- **오픈소스 경량 앱에 워크트리·diff와 UI 개조를 원할 때** [해 봤어요]: Herdr 앱은 211MB 실측 메모리에 OSC 7501 상태 감지, Changes 패널, 24개 JS mod를 직접 확인했어요. Settings → Privacy에서 익명 통계를 끄고 시작하세요.
- **스크립트로 pane을 띄우고 결과를 자동 검증할 때** [해 봤어요]: `rex run --wait`(종료 코드 3), `hc exec`(종료 코드 7), `orca terminal read --screen --json`의 차이를 직접 실행해 확인했어요.
- **GUI를 못 까는 점프 서버·SSH 환경에서 에이전트를 묶을 때** [일부만 해 봤어요]: Herdr TUI 0.9.5를 격리 환경에서 돌려 19.8MB RSS와 상태 보고를 확인했어요. 로컬은 Orca나 Rex, 원격 점프 서버는 Herdr TUI 조합도 깔끔해요.

### 설치 전에 알아 둘 것

- [높음] Orca는 새 에이전트를 권한 우회 플래그(`--dangerously-skip-permissions` 등)로 띄워요. 회사 레포를 열기 전에 Settings → Agents → Agent Permissions를 Manual로 바꾸세요.
- [중간] Rex는 소스가 비공개라 텔레메트리가 없다는 약속을 코드로 확인할 수 없고, 자체 인증 없이 SSH·Tailscale 연결을 신뢰하며 재개 명령을 평문 저장해요.
- [중간] Herdr 앱은 익명 사용 통계(`today.json`)가 기본 ON이고 JS mod에 샌드박스가 없어요. 남이 만든 레이아웃·mod는 내 권한으로 실행돼요.
- [낮음] Orca 모바일을 페어링하면 폰이 워크스페이스 파일을 읽고 터미널에 입력할 수 있고, Herdr TUI는 긴 HOME 경로(>104B)에서 Unix 소켓 생성에 실패해요.

### 바로 시작하려면

넷 다 무료예요. Rex만 소스가 닫혀 있고, Orca와 Herdr 앱은 첫 실행 뒤 권한·통계 설정부터 확인하세요.

```
# Rex (macOS 15+)
brew install --cask rex-app

# Orca
brew install --cask stablyai/orca/orca

# Herdr 앱 (첫 실행 시 herdr-core 설치) / Herdr TUI
brew install --cask herdr-app
brew install herdr
```

## 세 줄 요약

- Rex 1.0(Superlogical)은 libghostty 기반 네이티브 터미널과 멀티플렉서 서버를 합친 비공개 소스 앱이에요. 첫 실행부터 설정 없이 뜨고 Activity 보기(OSC 7501)와 원격 워크플로가 아주 매끈하지만, git·diff·브라우저는 일부러 비워 뒀어요.
- Orca 1.4.291(MIT)은 워크트리·diff 줄 메모(Annotate AI Diff)·PR·내장 브라우저·Design Mode·22종 관리형 훅·오케스트레이션·봇까지 한 앱에 다 넣은 올인원 ADE예요. 대신 앱 용량(637 MB)과 Electron 메모리 점유(코어 1.04 GB), 기본 전권 실행 플래그를 감안해야 해요.
- Herdr(Apache-2.0)는 이제 데스크톱 앱(`Herdr.app 0.1.20` + 별도 설치 `herdr-core 0.1.23`)과 원래의 `Herdr TUI 0.9.5`가 완전히 별개 프로그램이에요. 앱은 62 MB·실측 211 MB로 가볍고 24개 JS mod로 화면을 통째로 뜯어고칠 수 있지만, 첫 실행 때 런타임을 따로 깔아야 하고 익명 통계가 기본으로 켜져 있어요.

2026년 12월 3일에 Ghostty를 만든 Mitchell Hashimoto의 회사 Superlogical이 **Rex**를 대기 명단 없이 공개했어요. Fieldbook에서는 이미 [Orca와 Herdr를 같이 쓰는 글](2026-12-02-orca-herdr.html)을 올렸던 터라, 이번에는 문서를 읽는 데서 멈추지 않고 **Rex, Orca, Herdr 앱, Herdr TUI 네 프로그램을 같은 Apple Silicon Mac에 직접 설치하고 실행**해 봤어요.

직접 깔아 띄워 보니 문서만 읽을 때는 보이지 않던 사실이 여럿 튀어나왔어요. Herdr 앱은 Homebrew로 깔고 처음 열면 런타임이 빠져 있다며 `herdr-core` 설치 창부터 떴고, Rex는 macOS에서 GUI만 껐을 때와 서버를 재시작했을 때 스크롤백 복원 결과가 갈렸어요. 반대로 Orca는 `orca agent hooks status`를 쳐 보니 무려 22종 에이전트의 훅을 직접 관리하고 있었고, `orca diagnostics memory`로 앱 코어와 워크트리 메모리를 따로 재 볼 수 있었죠.

이 글은 실제 앱 화면 캡처, 같은 OSC 7501 상태 신호를 쏴서 확인한 실시간 알림 화면, 실측 디스크·메모리(RSS) 차트, 그리고 4장의 구조·선택 다이어그램을 중심으로 세 제품(Herdr 앱·TUI 분리 4칸)을 공정하게 비교한 기록이에요.

> **주의: 직접 해 본 범위와 한계부터 밝혀요**
>
> Rex 1.0.0(서버 1.0.1), Herdr 앱 0.1.20(`herdr-core 0.1.23`), Herdr TUI 0.9.5는 이 Mac에 새로 설치해 GUI와 CLI를 모두 직접 실행하고 캡처했어요. Orca 1.4.291은 이미 실사용 중인 앱이라 기존 워크스페이스를 건드리지 않도록 CLI(`status`, `agent hooks status`, `diagnostics memory`, `terminal create/read/close`)와 프로세스 RSS를 직접 검증하고, GUI 화면은 개인 저장소가 노출되지 않도록 공식 MIT 저장소 그림을 썼어요. 원격 SSH 리눅스 호스트 접속과 iOS·Android 모바일 앱은 외부 기기가 필요해 문서 기준으로 구분해 적었어요.

## 한눈에 보는 역할 스펙트럼과 16개 기능 매트릭스

셋 다 "코딩 에이전트를 여러 개 띄워 놓고 누가 나를 기다리는지 한눈에 보는 도구"라는 출발점은 같아요. 갈리는 지점은 **터미널 바깥의 일을 어디까지 앱이 책임지느냐**예요. Rex는 터미널과 원격 세션에 선을 긋고, Herdr 앱은 거기에 워크트리·파일·변경 사항 패널과 JS 개조 층을 얹었으며, Orca는 리뷰·PR·브라우저·봇·오케스트레이션까지 한 앱으로 끌어안았어요. 원래의 Herdr TUI는 창 없이 아무 터미널이나 SSH 세션 안에서 돌고요.

*[그림] 직접 설치·실행한 결과를 기준으로 16개 기능을 네 칸으로 정리한 비교표예요. Herdr 앱과 Herdr TUI는 세션과 에이전트를 공유하지 않는 별개 프로그램이라 칸을 나눴어요 (직접 그린 그림).*

## Rex 1.0 직접 설치하고 써 봤어요

Rex는 `superlogical.com/rex/download`에서 계정 없이 77 MB짜리 `Rex-1.0.0-2275.dmg`를 받아 `/Applications/Rex.app`에 복사했어요(Homebrew에도 `brew install --cask rex-app`가 올라와 있더라고요). 앱 번들 크기는 **204 MB**였고, 안에 Swift 네이티브 GUI(78.1 MB), `swift-ghostty_GhosttyRender.bundle`, 그리고 `Rex Server.rex/Contents/MacOS/rex`(서버·CLI 겸용 1.0.1)가 한 번에 들어 있었어요.

### 첫 실행: 터미널이 아닌 블록으로 만든 온보딩

`Rex.app`을 처음 띄우자마자 셸 프롬프트 대신 깔끔한 온보딩 화면이 떴어요. 흥미로웠던 건 `rex block types`로 확인해 보니 이 화면 자체가 터미널이 아니라 `com.superlogical.onboarding.onboarding`이라는 **비터미널 네이티브 블록**이라는 점이었어요. 창업자가 예고한 "터미널이 아닌 블록"의 첫 실물이 이미 온보딩과 파일시스템·터널 블록(5종)으로 들어와 있었죠.

*[그림] Mac에 처음 깐 Rex 1.0.0 화면이에요. 상단 탭 바와 분할·줌·닫기 버튼 틀 안에 비터미널 온보딩 블록이 떠 있어요 (직접 캡처).*

### 멀티-pane, 한글 렌더링, 그리고 OSC 7501 Activity 보기

테스트용 `demo-repo`에서 `fieldbook-lab` 세션을 만들고, 왼쪽에 작업 중인 `builder`(OSC 7501 `working`, 진행률 65%), 오른쪽 위에 권한 승인을 기다리는 `reviewer`(`blocked:permission`), 오른쪽 아래에 일반 셸(`shell-info`), 두 번째 탭에 완료된 `qa-done`(`done`)을 띄웠어요.

눈에 먼저 띈 건 `libghostty`의 또렷한 렌더링이었어요. 한글 UTF-8 출력(`한글 조합·렌더링 확인: 가나다라마바사`)과 리가처 기호가 뭉개짐 없이 깔끔하게 나왔고, 상단 탭 바에는 방금 보고된 권한 질문 문구가 파란 알림 점과 함께 흘러갔어요. 오른쪽 위 눈 아이콘(`⌘.` Activity 보기)을 누르자 **Blocked · Working · Done** 세 묶음으로 탭과 pane이 정리됐고, `builder` 아이콘에는 65% 진행률이 작은 원형 파이로 실시간 그려졌어요.

*[그림] Rex에서 builder·reviewer·shell-info 세 pane을 분할해 띄운 실제 화면이에요. 별도 설정 파일 없이 바로 분할과 한글 출력이 깔끔하게 동작했어요 (직접 캡처).*

*[그림] 오른쪽 위 눈 아이콘(⌘.)을 눌러 연 Rex Activity 보기예요. 표준 OSC 7501 신호를 쏘자 Blocked(Waiting for permission), Working(65% 원형 파이), Done이 실시간으로 분류됐어요 (직접 캡처).*

### CLI 자동화, 동명 세션 함정, 그리고 앱 종료 vs 서버 재시작

CLI로 `rex run --wait`와 `rex block call program_status`를 직접 돌려 보고, 마지막에는 GUI 앱을 완전히 종료(`Cmd+Q`)한 뒤 다시 켠 경우와 `rex server stop → start`로 서버 자체를 재시작한 경우를 모두 확인했어요.

```
# 1) 옆 pane에서 실행하고 종료 코드 그대로 받기
rex run -s fieldbook-lab --label test-run --split=right --wait -- sh -c 'echo "한글 테스트: 빌드 실패 재현"; exit 3'

# 2) 서버가 파싱한 OSC 7501 상태 JSON 직접 조회
rex block call -s fieldbook-lab -b builder program_status

# 3) 안정판 1.0.1에서 문서 플래그 확인
rex send -s fieldbook-lab --submit 'echo hi'
```

*실행 결과*

```
block:01a249b3-e0bd-70c3-a1ae-d5c1860f286c
Error: exit status 3        # 종료 코드 3 그대로 반환

{
  "records": [{
    "state": "working", "progress": 65, "app": "claude",
    "msg": "Running Vitest suite (14/22)", "owner": {"pid": 11197, "name": "bash"}
  }]
}

Error: unknown flag: --submit   # 1.0.1 안정판엔 없고 1.0.2-preview.1에서 추가
```

직접 써 보며 발견한 실전 포인트가 세 가지 있었어요.

- **macOS 소켓 경로와 GUI 종료 유지:** Linux와 달리 macOS에서는 `~/Library/Application Support/rex/server.sock`을 써요. `Rex.app`을 완전히 종료(`quit`)해도 `Rex Server`(71.5 MB RSS)가 살아 남아 4개 pane과 스크롤백 출력이 100% 그대로였고, 앱을 다시 켜자 즉시 붙었어요.
- **서버 재시작(재부팅과 동일) 뒤 스크롤백:** `rex server stop` 후 `rex server start`를 하자 세션(`fieldbook-lab`)·탭 2개·pane 4개와 작업 디렉토리(`demo-repo`)는 같은 ID로 복원됐지만, **이전 스크롤백 출력은 사라지고 새 zsh 프롬프트로 초기화**됐어요. Mac에서도 Linux 컨테이너와 같은 동작이었죠.
- **동명 세션 중복 허용:** `rex new fieldbook-lab`을 두 번 치면 막지 않고 같은 이름의 세션이 두 개 생겨서, 이후 `-s fieldbook-lab` 명령이 전부 `session target "fieldbook-lab" is ambiguous`로 실패해요. 스크립트에서는 세션 생성 전에 `rex ls`를 확인하거나 ID를 잡는 편이 안전해요.

## Orca 1.4.291 직접 확인해 봤어요

Orca는 이 Mac에 이미 설치돼 매일 돌아가는 **v1.4.291**(`/Applications/Orca.app`, **637 MB**)을 대상으로 기존 워크스페이스에 손대지 않는 범위에서 CLI와 런타임 내부를 직접 확인했어요. Rex와 Herdr가 "터미널 멀티플렉서"에서 출발했다면, Orca는 처음부터 **"작업 하나 = git worktree + 에이전트 터미널 + 내장 브라우저 + Monaco 에디터 + diff/PR 리뷰"**라는 올인원 ADE(Agentic Development Environment)예요.

*[그림] 코디네이터 에이전트가 워커 둘에게 일을 나눠 주고 같은 진행 상황을 모바일 앱에서도 보는 Orca 대표 화면이에요. 개인 저장소 보호를 위해 공식 MIT 이미지를 썼어요 (출처: stablyai/orca README, MIT).*

*[그림] FE 코드 리뷰에서 Orca가 가장 강력한 지점인 Annotate AI Diff예요. 바뀐 코드 줄에 직접 메모를 달아 한꺼번에 에이전트에게 돌려보내요 (출처: stablyai/orca 문서, MIT).*

### 310개 CLI 명령, 22종 관리형 훅, 그리고 메모리 진단 실측

`orca --help`를 세어 보니 하위 명령이 무려 **310개**였어요. 터미널 제어뿐 아니라 워크트리, 내장 브라우저, 오케스트레이션(코디네이터·워커·에스컬레이션), 예약 자동화, Slack·GitHub 봇, 백그라운드 GUI 제어(`orca computer`), 모바일 에뮬레이터, 메모리 진단까지 전부 `orca` CLI 하나로 열려 있었어요. 실제로 이 글을 쓰는 과정에서 Rex와 Herdr 앱을 백그라운드로 띄우고 캡처한 도구도 Orca의 `orca computer`였고요.

특히 인상적이었던 명령 셋을 직접 돌려 봤어요.

*[그림] 실행 중인 Orca 1.4.291에서 agent hooks status, diagnostics memory, terminal create/read --screen/close를 직접 돌린 결과예요 (직접 실행·렌더링).*

- **22종 에이전트 관리형 훅:** `orca agent hooks status --json`을 쳐 보니 Orca 런타임이 Claude Code(`~/.claude/settings.json`), Codex(`~/.codex/hooks.json`), Cursor, Amp, Antigravity, Copilot, Kimi, Hermes 등 **22개 에이전트**의 상태 훅을 자동 관리하고 있었어요. 에이전트가 OSC 7501을 스스로 내주길 기다리는 Rex·Herdr 앱과 정반대 접근이에요.
- **`orca terminal create`와 `--screen` 읽기:** 현재 워크트리 안에 `fieldbook-probe` 탭을 만들고 한글 출력을 돌린 뒤 `orca terminal read --screen --json`으로 읽자, 스트림 누적 문자열 대신 **실제 렌더링된 화면 프레임**(`source: "screen"`)과 줄바꿈 메타데이터(`tailRows`), 커서 페이징 토큰까지 구조화 JSON으로 돌려줬어요. 다만 대화형 셸 탭 안에서 명령을 치는 방식이라 명령이 끝나도 셸이 `status: "running"`으로 남아, 종료 코드를 바로 돌려주는 `rex run --wait`나 `hc exec`와는 결이 달랐어요.
- **메모리 무게는 진짜지만, 내장 진단이 정직해요:** `orca diagnostics memory --json`은 앱 코어(**1,041.2 MB** = Main 339.1 + Renderer 340.7 + Other 361.4 MB)와 각 워크트리 세션 메모리를 분리해서 보여 줬어요. 여러 워크트리가 열려 있는 실사용 기준 전체 23개 프로세스 RSS 합계는 **2,418.9 MB(2.42 GB)**였어요. Electron + Chromium 내장 브라우저의 대가가 분명히 숫자로 드러나요.

> **주의: Orca 쓰기 전에 꼭 바꿀 기본값: 에이전트 전권 플래그**
>
> Orca는 새 에이전트를 띄울 때 Claude Code의 `--dangerously-skip-permissions`나 Codex의 `--dangerously-bypass-approvals-and-sandbox` 같은 권한 우회 플래그를 기본으로 넣어요. 공식 문서도 "워크트리는 격리된 체크아웃이지 OS 보안 샌드박스가 아니다"라고 적고 있으니, 회사 레포를 열기 전에 **Settings → Agents → Agent Permissions**를 `Manual`로 바꾸는 편이 안전해요.

## Herdr 앱 0.1.20과 Herdr TUI 0.9.5 직접 써 봤어요

`herdr.dev`에 들어가면 이제 첫 화면의 주인공은 **Herdr 앱**(`herdrdev/herdr-app`, Apache-2.0)이에요. Homebrew로 `brew install --cask herdr-app`과 `brew install herdr`를 둘 다 깔아 확인해 보니, 앱(`0.1.20`)과 원래의 TUI(`0.9.5`)는 바이너리도, 설정 폴더도, 런타임 소켓도 완전히 따로 놀았어요.

### 첫 실행에서 마주친 뜻밖의 단계: herdr-core 분리 설치

`Herdr.app`(62 MB, 단일 Rust+GPUI 바이너리)을 깔고 처음 띄우자 터미널 대신 620×488 크기의 **"Herdr needs herdr-core"** 창이 떴어요. Rex나 Orca처럼 백그라운드 서버가 앱 번들 안에 들어 있는 게 아니라, `curl -fsSL https://releases.herdr.dev/core/install.sh | sh`로 `herdr-core`(명령어 `hc 0.1.23`)를 `~/.local/bin`에 따로 까는 구조였죠. 공식 안내대로 설치하니 2초 만에 `Herdr Core.app`이 깔리고 앱이 정상 가동됐어요.

*[그림] brew install --cask herdr-app 직후 앱을 열면 나오는 첫 화면이에요. 터미널을 살려 두는 런타임 herdr-core(hc)를 별도로 설치해야 해요 (직접 캡처).*

### 같은 OSC 7501 신호, Changes diff 패널, 그리고 앱 재시작 유지

`herdr-app do space.new`로 `demo-repo` 스페이스를 만들고 좌우 두 pane을 분할한 뒤, 아까 Rex에 보냈던 **똑같은 OSC 7501 시퀀스**(`working 65%`, `blocked:permission`)를 `hc send`로 쏴 봤어요. 놀랍게도 Herdr 앱과 `hc ls --table`이 둘 다 즉시 `claude · working`과 `claude · blocked`로 알아보고, 왼쪽 `Agents` 사이드바의 **Needs you**와 **Working** 아래에 우선순위대로 올려 줬어요! Rex와 Herdr 앱이 정말로 같은 표준(OSC 7501)을 공유한다는 걸 눈으로 확인한 순간이었죠.

*[그림] Herdr App 0.1.20에서 hc로 OSC 7501 신호를 보낸 화면이에요. 왼쪽 Agents 목록에 Needs you(빨간 !)와 Working(원형 링)이 즉시 떴고, Ghostty+GPUI의 한글 출력도 또렷했어요 (직접 캡처).*

그다음 `demo-repo/index.js`를 일부 수정한 뒤 `herdr-app do layout.show --id panel`과 `layout.select --stack panel-body --child changes`로 오른쪽 **Changes 패널**을 열었어요. Rex에는 없는 바뀐 파일 목록(`M index.js +7 -1`)과 unified diff, 아래쪽 `Commit message` 입력창이 깔끔하게 떴어요. 다만 Orca처럼 **특정 줄에 메모를 달아 에이전트에게 돌려보내는 기능이나 파일별 부분 스테이징은 없고**, 변경 전체를 한 번에 커밋하는 선까지예요.

*[그림] 오른쪽 Changes 패널을 연 Herdr App 화면이에요. diff 확인과 일괄 커밋은 기본으로 주지만, 줄 단위 리뷰 메모나 PR 통합은 없어요 (직접 캡처).*

### 투명하지만 기본으로 켜진 통계, 그리고 24개 JS Mod의 개조 자유도

첫 실행 직후 `~/.config/herdr-app/` 폴더를 열어 보니 Herdr 앱의 철학이 그대로 보였어요. 에이전트용 설명서인 `AGENTS.md`(92 KB), GPUI 위젯 타입 정의 `gpui-kit.d.ts`(779 KB), 24개 내장 JS mod(`agents`, `changes`, `files`, `worktree`, `win98` 등), 그리고 `telemetry/today.json`이 생겨 있었어요. `herdr-app do app.restart`로 앱을 재시작하자 `herdr-core` 덕분에 열려 있던 `t1`·`t2` 터미널이 끊기지 않고 1초 만에 다시 붙었고요.

Privacy 설정을 열어 보니 `Share anonymous usage data`가 기본으로 켜져 있는 대신, **"What we send"** 버튼으로 실제로 나가는 JSON을 그대로 보여 줬어요. 디스크의 `today.json`을 직접 열어 보니 실행 시간·스페이스/탭 수·사용한 mod 목록만 있고 터미널 내용이나 파일 경로는 없었어요. 회사 PC라면 설정에서 한 번 끄고 쓰면 돼요.

*[그림] Herdr App의 Settings → Privacy 화면이에요. 익명 통계가 기본 ON이지만, 실제로 나가는 JSON(today.json)을 그대로 보여 주는 투명한 방식이에요 (직접 캡처).*

마지막으로 Herdr 앱의 "화면 전체가 JSON 레이아웃과 JS mod"라는 특징을 체감하려고 내장 `win98` 레이아웃으로 바꿔 봤어요(`herdr-app do layout.switch --name win98`). 정말로 앱 전체가 **"Starting Herdr 98..."** 부팅 화면으로 바뀌더라고요! 재미를 넘어, 탭 위치·사이드바·커스텀 패널을 에이전트에게 말로 시켜 고치는 유연성이 어느 수준인지 한 장으로 보여 주는 장면이었어요. 반대로 mod에 샌드박스가 없어 남이 만든 레이아웃·mod를 무심코 받으면 내 권한으로 실행된다는 점은 반드시 기억해야 해요.

*[그림] herdr-app do layout.switch --name win98 한 줄로 바꾼 실제 화면이에요. Herdr 앱은 사이드바와 탭 바까지 전부 JS mod라 화면을 통째로 갈아끼울 수 있어요 (직접 캡처).*

### Herdr TUI 0.9.5: 19.8 MB 초경량 서버와 긴 경로 소켓 함정

원래의 Herdr TUI(`0.9.5`)도 격리된 `HOME`에서 직접 띄워 확인했어요. 먼저 재미있는 제약을 하나 밟았는데, 워크스페이스 깊숙한 폴더를 `HOME`으로 지정했더니 macOS의 Unix 소켓 `sun_path` 길이 제한(104바이트)에 걸려 `local socket name length exceeds capacity of sun_path` 에러로 서버가 뜨지 않았어요. 짧은 경로(`/tmp/fb-herdr-tui`)로 바꾸자 즉시 떴고, 서버 단독 메모리는 **19.8 MB RSS**에 불과했어요.

*[그림] Herdr TUI 0.9.5를 격리 환경에서 실행해 19.8 MB RSS와 pane split · pane report-agent · agent list 동작을 확인한 기록이에요 (직접 실행·렌더링).*

## 아키텍처 비교: 창을 닫았을 때와 재부팅 뒤가 다른 이유

네 도구를 직접 껐다 켜며 확인한 프로세스 구조와 상태 신호 흐름을 한 장으로 정리했어요. **"앱 창을 닫아도 에이전트가 계속 돈다"**는 점은 네 도구 모두 백그라운드 서버·데몬이 PTY를 쥐고 있어서 똑같아요. 진짜 차이는 (1) **상태를 어떻게 아느냐**(OSC 7501 직접 보고 vs 22종 관리형 훅 vs 23종 화면 매니페스트), (2) **서버 재시작·재부팅 뒤 대화를 어떻게 살리느냐**에서 벌어져요.

*[그림] 클라이언트·백그라운드 서버·PTY와 상태 신호(OSC 7501/7577·훅·화면 매니페스트)의 흐름을 나란히 그린 아키텍처 비교도예요 (직접 그린 그림).*

## Apple Silicon Mac 실측 벤치: 용량·메모리·CLI 응답

어제 문서만으로 정리할 때 가장 비어 있던 항목이 **실제 설치 용량과 메모리(RSS)**였어요. 오늘 같은 Apple Silicon Mac에서 네 프로그램을 모두 띄워 직접 잰 결과를 차트로 묶었어요. 공정하게 읽으실 수 있도록 조건도 분명히 적어요: Rex(4 pane)와 Herdr 앱(2 pane)·Herdr TUI(2 pane)는 새 테스트 세션에서 쟀고, Orca는 여러 워크트리가 열려 있는 실사용 세션에서 `orca diagnostics memory`(앱 코어 1,041 MB)와 전체 23개 프로세스 합계(2,419 MB)를 함께 쟀어요.

*[그림] 같은 Mac에서 직접 잰 앱 용량, 프로세스 RSS, 그리고 3종 CLI 자동화 응답 차이를 한 장에 모았어요 (실측 데이터 기반 직접 그린 그림).*

숫자로 보면 체감이 확 와요. **Herdr 앱 + herdr-core**는 2개 pane이 도는데도 합계 **211.4 MB**(대기 144.5 MB)로 가장 가벼운 네이티브 GUI였고, **Rex + Server**는 4개 pane 기준 **336.6 MB**(대기 263.1 MB)였어요. 반면 **Orca**는 앱 코어만으로도 **1.04 GB**를 쓰는데, 그 안에 Chromium 기반 내장 브라우저·Monaco 에디터·diff 뷰어·워크트리 감시기가 다 들어 있으니 무게와 기능이 정직하게 맞바뀐 셈이에요.

## 항목별 상세 비교표

직접 실행해 확인한 값과 공식 문서·코드에서 교차 검증한 항목을 여섯 개 표로 정리했어요. 직접 확인한 실측값과 문서 기준 정보는 구분해 적었어요.

### 1. 가격, 라이선스, 플랫폼, 실측 크기

| 항목 | Rex | Orca | Herdr 앱 (+ core) | Herdr TUI |
| --- | --- | --- | --- | --- |
| 만든 곳 | Superlogical | Stably AI | Herdr, Inc. | Herdr, Inc. |
| 가격 · 계정 | 무료 · 계정 없음 | 무료 · 기본 무계정(모바일 중계·봇 커넥터는 계정) | 무료 · 계정 없음 | 무료 · 계정 없음 |
| 라이선스 · 스타 | 비공개 소스 (저장소 없음) | MIT · ★158,574 | Apache-2.0 · ★3,930 | Apache-2.0 · ★54,356 |
| 테스트 버전 | Mac 1.0.0 (2275) · Server 1.0.1 | 1.4.291 | App 0.1.20 · hc 0.1.23 | 0.9.5 |
| 설치 용량 (실측) | 204 MB (DMG 77 MB) | 637 MB | 62 MB (+ `herdr-core` 별도) | 24.6 MB |
| 실측 RAM (RSS) | 대기 263 MB · 4 pane 337 MB | 앱 코어 1,041 MB · 실사용 전체 2,419 MB | 대기 145 MB · 2 pane 211 MB | 서버 단독 19.8 MB |
| 데스크톱 · 모바일 | macOS 15+, iOS 26+ 정식 · Win 알파 · Linux/Android 앱 없음 | macOS·Win·Linux · iOS·Android(베타) | macOS(arm64)·Linux·Win x64 · iOS·Android | macOS·Linux·Win(바깥 터미널) · 전용 모바일 없음 |
| 설치 방법 | DMG, `brew install --cask rex-app` | DMG, `brew install --cask stablyai/orca/orca` | `brew install --cask herdr-app` + 첫 실행 `hc` 설치 | `brew install herdr` |

### 2. 터미널 품질, 화면 구성, 한글 출력

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 터미널 엔진 | libghostty (네이티브 Metal) | xterm.js (WebGL / DOM) | Ghostty 코어 + GPUI | 바깥 터미널 그대로 |
| 묶음 단위 | 호스트 → 세션 → 탭 → pane | 호스트 → 프로젝트 → 워크트리 → 탭 그룹 → 탭 | 머신 → space → 탭 → pane | 세션 → 워크스페이스 → 탭 → pane |
| 탭에 넣는 것 | 터미널 + 비터미널 블록(온보딩 등 5종) | 터미널, 에디터, 브라우저, diff, PR | 터미널, JS mod 패널 | 터미널만 |
| 한글 출력 (실측) | UTF-8·조합 표시 선명, 한국어 수정 이력 있음 | 터미널 UTF-8 정상(단 채팅창 등 IME 이슈 다수 보고) | UTF-8 선명, 기본 리가처 OFF(diff 패널은 ON) | 바깥 터미널 따름 (0.9.5 IME 커서 설정) |
| 분할 · 확대 단축키 | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `prefix+v` / `-` / `z` |
| 명령 팔레트 | `⇧⌘P` | `⌘K` (Search everything) | `⇧⌘P` | `prefix+g` (Goto) |
| 창 여러 개 | 됨 | 안 됨 (요청 #6074) | 안 됨 (요청 #475·#948) | 터미널 창마다 붙이면 됨 |

### 3. 세션 유지, 상태 감지, 재부팅 뒤 복구

| 항목 | Rex | Orca | Herdr 앱 (+ core) | Herdr TUI |
| --- | --- | --- | --- | --- |
| 앱 종료·재시작 (실측) | 서버 생존 · 출력/스크롤백 100% 유지 | 데몬 생존 · 스크롤백 복원 | `herdr-core` 생존 · `app.restart` 즉시 재연결 | 서버 생존 · `Ctrl+B q` 떼도 유지 |
| 서버 재시작/재부팅 | 세션·탭·pane ID 복원, 이전 출력 초기화 (실측) | 워크트리·탭·스크롤백 복원(프로세스는 종료) | 남겨 둔 pane 새 셸로(OSC 7577 시 재개) | 레이아웃 복원 |
| 재부팅 뒤 대화 복구 | OSC 7577: Claude Code(훅)·Pi (문서) | Session History 수동 Resume 18종 | OSC 7577: 문서상 Pi | 통합 설치한 18종 자동 `--resume` |
| 상태 감지 방식 | OSC 7501 직접 보고 (실측 확인) | 22종 관리형 훅(실측) + OSC 제목 | OSC 7501 직접 보고 (실측 확인) | 23종 화면 매니페스트 + 훅 + 자체 보고 |
| 모아 보기 · 알림 | Activity 보기 `⌘.` · 시스템 알림·Dock 배지·소리 | 사이드바·Activity · 시스템 알림·배지·폰 푸시 | Agents 사이드바(Priority) · 토스트·소리 (macOS 알림센터 미지원 #120) | 사이드바 Agents · 토스트(기본 off)·소리 |
| 에이전트 실행 권한 | 원본 그대로 (감싸지 않음) | **기본값이 권한 우회 플래그** (Manual 변경 권장) | 원본 그대로 (Codex만 `--no-daemon`) | 원본 그대로 |

### 4. git·리뷰·브라우저·원격·모바일

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| git worktree | 없음 (외부 CLI/플러그인) | 작업 단위 자체 (설정 스크립트·자동 정리) | 생성·열기·삭제, 레포 아래 묶음 | `herdr worktree` 생성·삭제 |
| diff · 커밋 · 리뷰 | 없음 (lazygit 등 사용) | 파일별 스테이지, 이미지/3-way diff, **Annotate AI Diff** | Changes 패널 diff 확인 + 전체 일괄 커밋 (실측) | 없음 (팝업 lazygit) |
| PR · 이슈 트래커 | 없음 | PR 생성·리뷰·CI 수정 · GitHub·GitLab·Linear·Jira | 없음 | 없음 |
| 내장 브라우저 | 없음 | 워크트리별 탭·Chrome 확장·**Design Mode** | 없음 (웹뷰 요청 #1082) | 없음 |
| 원격 머신 (문서) | `rex server install ssh://...` 한 줄 · 내장 Tailscale · localhost ⌘-클릭 자동 포워딩 | SSH Relay · Remote Orca Server · Cloud VM · Ports 탭 | Machines SSH · 임의 명령 · WSL | `herdr --remote host` · `ssh` 뒤 `herdr` |
| 모바일 앱 (문서) | iPhone·iPad (QR·Tailscale·SSH, 푸시 예정) | iOS·Android (답장·커밋·실행·**푸시 있음**, 외부 중계) | iOS·Android (SSH 직결, 중계 없음) | 없음 (폰 SSH 앱으로 TUI 접속) |

### 5. CLI 자동화, 오케스트레이션, 확장성

| 항목 | Rex | Orca | Herdr 앱 · core | Herdr TUI |
| --- | --- | --- | --- | --- |
| CLI 진입점 | `rex` (30여 최상위 명령) | `orca` (실측 310개 하위 명령) | `hc` + `herdr-app` 이중 CLI | `herdr` |
| 실행·대기·읽기 | `rex run --wait`(종료코드 직결) · `rex capture` | `orca terminal create/wait/read --screen` | `hc run/exec/wait/read` · `herdr-app shot` | `herdr pane run/read` · `agent wait` |
| 오케스트레이션·봇 | 없음 (커뮤니티 플러그인) | **내장 코디네이터·워커·cron·Slack/GH 봇** | 부모·자식 서브에이전트 보고 | `agent wait` 직접 조합 |
| 확장·개조 방식 | Lua 5.1 (`init.lua`, `rex do`) | 플러그인(알파), 스킬, MCP 중앙 배포 | JSON 레이아웃 + 24개 JS mod (`AGENTS.md` 92KB) | 언어 무관 플러그인 |
| 확장 보안 | 내 권한 실행 | "신뢰하지 않는 소프트웨어로 다루라" 명시 | **샌드박스 없음** (내 권한 실행) | 샌드박스 없음 |

### 6. 밖으로 나가는 데이터와 개인정보

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 사용 통계 | 없다고 문서 명시 (비공개 소스라 코드 검증 불가) | 익명 통계(PostHog) 기본 ON | 익명 통계 기본 ON (`today.json` 투명 공개, 실측) | 없음 |
| 통계 끄기 | - | Settings → Privacy, `DO_NOT_TRACK=1` | Settings → Privacy, `DO_NOT_TRACK=1` | - |
| 업데이트 확인 | Mac 앱 하루 1회 (끌 수 없음) | Off / Check / Install 3단계 | 끌 수 없음 (#207) | 30분마다 (`config.toml`로 끔) |
| 기타 주의점 | 재개용 명령 평문 저장 · 자체 인증 없음(SSH/Tailscale 신뢰) | 전권 기본값 · 페어링 폰이 워크스페이스 파일 읽기·입력 가능 | 화면 기록 비암호화 저장 · mod 샌드박스 없음 | 긴 HOME 경로에서 `sun_path` 104B 제한 (실측) |

## 직접 써 보니: 도구별 솔직한 장단점

### Rex 1.0 — "터미널 자체의 완성도와 원격 경험은 압도적, 대신 그 밖은 전부 내 몫"

- **좋았던 점:** 설치하고 여는 순간 별도 설정이나 tmux 접두키 없이 바로 손에 붙었어요. `libghostty` 글꼴·한글·색감 표현이 셋 중 가장 매끈했고, Activity 보기(`⌘.`)의 진행률 파이와 권한 대기 카드가 에이전트 상태 UI의 모범 답안 같았어요. `rex run --wait`가 종료 코드를 그대로 돌려줘 스크립트 짜기도 깔끔했고요.
- **아쉬웠던 점:** 소스가 비공개라 "텔레메트리가 없다"는 약속을 코드로 확인할 수 없어요. 워크트리·diff·리뷰·브라우저가 전혀 없어서 FE 작업은 결국 외부 도구를 붙여야 해요. 안정판 1.0.1에 문서의 `rex send --submit`이 빠져 있거나 동명 세션이 중복 생성되는 자잘한 엣지도 아직 남아 있어요.

### Orca 1.4.291 — "FE 작업의 처음부터 PR·봇까지 한 앱, 대가는 1~2GB 메모리와 기본 권한"

- **좋았던 점:** 코딩 에이전트를 3~5개 동시에 돌리면서 코드 diff에 줄 메모를 달아 돌려보내고, 옆 탭 내장 브라우저에서 화면 요소를 찍어 넘기고, 22종 에이전트 훅과 코디네이터·워커·봇·모바일 푸시까지 한 번에 묶어 쓰는 생산성은 독보적이에요. 310개 CLI 명령과 `--screen` 읽기, `diagnostics memory` 같은 엔지니어링 디테일도 매우 탄탄해요.
- **아쉬웠던 점:** Electron 앱의 무게가 분명해요(앱 번들 637 MB, 앱 코어 1.04 GB, 여러 워크트리를 띄우면 2 GB를 넘겨요). 그리고 새 설치에서 에이전트를 권한 우회 플래그로 띄우는 기본값은 사내 레포 사용자에게 꼭 사전에 짚어 줘야 할 위험 요소예요.

### Herdr 앱 0.1.20 (+ herdr-core 0.1.23) — "62 MB·211 MB 경량 오픈소스에 무한 개조, 다만 아직 0.1대"

- **좋았던 점:** Ghostty + GPUI 네이티브 앱인데 메모리(211 MB)가 Rex보다도 가볍고, Apache-2.0 오픈소스이며, 워크트리·Files·Changes 패널을 기본으로 챙겨 줬어요. Rex와 같은 OSC 7501 표준을 받아 쓰면서도 24개 JS mod와 `herdr-app do`·`shot` CLI로 화면을 뜯어고치는 재미와 확장성이 엄청나요.
- **아쉬웠던 점:** 아직 0.1.20이라 첫 실행 때 `herdr-core`를 따로 깔아야 하고, macOS 알림 센터 알림이나 다중 창 같은 기본기가 빠져 있어요. 익명 통계가 기본 ON이라는 점(투명하게 보여 주긴 하지만)과 mod에 샌드박스가 없다는 점도 사내 환경에서는 짚고 넘어가야 해요.

### Herdr TUI 0.9.5 — "19.8 MB로 아무 터미널·SSH 안에서, 대신 릴리스 속도는 정체"

- **좋았던 점:** 서버 단독 19.8 MB, 텔레메트리 없음, 전용 GUI 앱을 못 까는 SSH 점프 서버나 원격 리눅스에서도 바로 돌고, 23종 화면 감지·18종 재부팅 대화 복구가 가장 넓어요.
- **아쉬웠던 점:** Herdr 앱과 세션을 전혀 공유하지 않아 두 세계가 갈라졌고, 2026년 10월 14일 v0.9.5 이후 새 안정판이 나오지 않아 개발 무게 중심이 확실히 Herdr 앱 쪽으로 옮겨 간 모습이에요.

## 어떤 걸 고를까? 30초 선택 가이드와 추천 조합

직접 다 써 보고 내린 결론은 단순해요. 세 제품은 우열 관계가 아니라 **"터미널 바깥의 리뷰·브라우저·자동화를 앱에 맡길 건가, 가볍게 두고 내가 조립할 건가"**의 선택이에요. 아래 플로우차트를 위에서부터 내려가면 30초 안에 답이 나와요.

*[그림] 내 작업 방식에 맞춰 네 도구 중 하나(또는 두 개 조합)를 고르는 의사결정 가이드예요 (직접 그린 그림).*

### 상황별 추천 시나리오

- **에이전트가 짠 프론트엔드 코드를 리뷰하고 브라우저 화면까지 확인할 때 (검증·추천):** **Orca**가 가장 편해요. Annotate AI Diff + 내장 브라우저 Design Mode + 22종 훅이 한 앱에 묶여 있어요. 시작 전에 Agent Permissions를 Manual로 바꾸세요.
- **원격 Linux 서버에 에이전트를 오래 띄워 두고 Mac에서 로컬처럼 쓸 때 (아이디어 + Rex 로컬 검증):** **Rex**가 가장 매끈해요. 원격 서버 한 줄 설치, localhost ⌘-클릭 자동 포워딩, libghostty 화면 품질과 Activity 보기가 깔끔하게 맞물려요.
- **오픈소스 검수가 필수이고 가벼운 네이티브 앱을 내 입맛대로 개조하고 싶을 때 (직접 검증):** **Herdr 앱**이 딱 맞아요. 211 MB 실측 메모리, Apache-2.0, 워크트리·Changes 패널, 24개 JS mod가 강점이에요. Settings → Privacy에서 통계를 끄고 시작하세요.
- **GUI 앱을 못 까는 점프 서버·SSH 환경에서 여러 에이전트를 묶을 때 (직접 검증):** **Herdr TUI**가 유일한 선택지예요. 19.8 MB 서버로 23종 감지와 18종 복구를 제공해요.
- **실전 하이브리드 조합 (아이디어):** 로컬 FE 개발·리뷰는 **Orca**, 원격 빌드·GPU 서버는 **Rex**(또는 오픈소스 필수 환경이면 **Herdr 앱 + 원격 Herdr TUI**)로 역할을 나누면 각 도구의 장점만 깔끔하게 챙길 수 있어요.

## 마치며

직접 설치해 화면을 나란히 띄워 보니, 2026년 말 에이전트 터미널 생태계가 딱 세 갈래로 정립되고 있다는 게 선명해졌어요. **Rex**는 "최고의 네이티브 터미널 + 원격 멀티플렉서"를 파고들며 OSC 7501/7577 같은 공용 규격을 밀어 올리고 있고, **Herdr 앱**은 그 OSC 7501을 곧바로 받아 쓰면서 오픈소스 경량 GPUI와 "에이전트가 앱 UI까지 고치는 mod 플랫폼"을 실험하고 있으며, **Orca**는 터미널을 넘어 리뷰·브라우저·봇·오케스트레이션까지 통합한 완전한 에이전트 IDE로 앞서가고 있어요.

다행히 넷 다 무료라 직접 깔아 보는 부담이 없어요. 아래 명령으로 바로 시작해 보고, 내 하루 작업에서 가장 자주 막히는 단계(원격 접속인가, diff 리뷰와 브라우저인가, 가벼운 오픈소스 커스터마이징인가)를 해결해 주는 쪽을 메인으로 잡으시면 돼요.

```
# Rex (macOS 15+ DMG 또는 Homebrew Cask)
brew install --cask rex-app

# Orca (MIT, macOS·Windows·Linux)
brew install --cask stablyai/orca/orca

# Herdr 앱 (첫 실행 시 herdr-core 설치 창 안내) & Herdr TUI
brew install --cask herdr-app
brew install herdr
```

## 부록: 실행 환경, 실측 기록, 이미지 출처

|  |  |
| --- | --- |
| 환경 | macOS (Apple Silicon), 2026-12-06 실측 |
| 직접 설치·실행한 것 | Rex 1.0.0(build 2275, Server 1.0.1) DMG 직접 설치·GUI/CLI/서버 재시작 테스트 · Herdr App 0.1.20 + herdr-core(`hc 0.1.23`) Homebrew·인스톨러 직접 설치·GUI/CLI/Changes/win98/재시작 테스트 · Herdr TUI 0.9.5 격리 서버 실행 · 실행 중 Orca 1.4.291 CLI(`status`, `agent hooks status`, `diagnostics memory`, `terminal create/read/close`) 실측 |
| 체험 제약 및 경계 | Orca GUI는 소유자의 실사용 개인 워크스페이스 노출을 막기 위해 공식 MIT 스크린샷을 병행했고, 원격 Linux SSH 호스트 접속·iOS/Android 모바일 앱·실제 한국어 키보드 IME 타건 조합 테스트는 외부 기기·포그라운드 입력 제약으로 문서 기준임을 본문에 명시함 |
| 라이선스 · GitHub 스타 (2026-12-06) | Rex 비공개 · Orca MIT ★158,574 · herdr-app Apache-2.0 ★3,930 · herdr(TUI) Apache-2.0 ★54,356 |
| 공식 URL | [superlogical.com/rex](https://www.superlogical.com/rex) · [orca.dev](https://orca.dev) ([stablyai/orca](https://github.com/stablyai/orca)) · [herdr.dev](https://herdr.dev) ([herdrdev/herdr-app](https://github.com/herdrdev/herdr-app), [herdrdev/herdr](https://github.com/herdrdev/herdr)) |
| 로컬 설치 및 정리 상태 | `/Applications/Rex.app`(204 MB), `/Applications/Herdr.app`(62 MB), `~/.local/bin/hc`(0.1.23), `/opt/homebrew/bin/herdr`(0.9.5) 설치됨. 테스트 세션·임시 터미널·임시 격리 `HOME`은 종료 후 정리 완료 |

**이미지 출처 및 라이선스**

| 그림 | 구분 · 출처 | 비고 |
| --- | --- | --- |
| 그림 1, 14, 15, 16 (기능 매트릭스·아키텍처·실측 벤치·선택 가이드) | 직접 제작 (Fieldbook CC BY 4.0) | 2026-12-06 실측·검증 데이터 기반 HTML/Playwright 렌더링 |
| 그림 2, 3, 4 (Rex 온보딩·멀티-pane·Activity 보기) | 직접 캡처 | macOS `Rex.app 1.0.0 (2275)` 실행 화면 (Superlogical 앱 UI) |
| 그림 5, 6 (Orca 오케스트레이션+모바일·Annotate AI Diff) | 공식 이미지 (`github.com/stablyai/orca`) | MIT 라이선스 저장소 README·문서 자산 |
| 그림 7, 13 (Orca CLI·Herdr TUI CLI 실측 기록) | 직접 실행·렌더링 | 실제 명령 출력을 `tools/capture.py term`으로 렌더링 (개인 경로 제거) |
| 그림 8, 9, 10, 11, 12 (Herdr 앱 첫 실행·멀티-pane·Changes·Privacy·win98) | 직접 캡처 | macOS `Herdr.app 0.1.20` (Apache-2.0) 실행 화면 (`herdr-app shot`·캡처) |

```
# Rex 1.0.0 / 1.0.1
curl -fSL -o Rex-stable.dmg "https://blob.superlogical.com/download/rex-app/stable/latest.dmg"
rex version; rex server status; rex block types; rex config check
rex new fieldbook-lab --cwd work/rex-orca-herdr/demo-repo
rex run -s fieldbook-lab --label test-run --split=right --wait -- sh -c 'echo "..."; exit 3'
rex block call -s fieldbook-lab -b builder program_status
rex send -s fieldbook-lab --submit 'echo hi'   # Error: unknown flag (1.0.1)
osascript -e 'tell application "Rex" to quit'; rex capture -s fieldbook-lab -b builder --trim
rex server stop; rex server start; rex capture -s fieldbook-lab -b <id> --trim

# Orca 1.4.291
orca --version; orca status --json; orca agent hooks status --json; orca diagnostics memory --json
orca terminal create --title "fieldbook-probe" --command "echo 'Orca CLI probe: 한글 출력 테스트'; sleep 1; echo 'probe-done'" --json
orca terminal read --terminal <handle> --screen --json
orca terminal close --terminal <handle> --tab --json

# Herdr App 0.1.20 + herdr-core 0.1.23 & Herdr TUI 0.9.5
brew install --cask herdr-app && brew install herdr
sh <(curl -fsSL https://releases.herdr.dev/core/install.sh)
herdr-app do space.new --name fieldbook-demo --folder work/rex-orca-herdr/demo-repo --tab agents
herdr-app do pane.split --direction right
hc send t1 "...OSC 7501 working..."; hc send t2 "...OSC 7501 blocked..."; hc ls --table
herdr-app do layout.show --id panel; herdr-app do layout.select --stack panel-body --child changes
herdr-app do app.restart; herdr-app do layout.switch --name win98; herdr-app shot out.png
HOME=/tmp/fb-herdr-tui herdr server & herdr pane split w1:p1 --direction right; herdr agent list
```
