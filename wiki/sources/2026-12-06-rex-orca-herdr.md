---
name: 2026-12-06-rex-orca-herdr
description: "원문 글: Rex, Orca, Herdr 에이전트 터미널 4종 설치 및 실측 비교. 새로 공개된 Rex와 Orca, Herdr 앱 및 TUI를 동일한 Mac에 직접 설치해 실행하고 화면 캡처와 실측 수치로 비교했습니다."
metadata:
  type: "article"
  title: "Rex, Orca, Herdr 에이전트 터미널 4종 설치 및 실측 비교"
  date: "2026-12-06"
  repo: "stablyai/orca"
  tags: ["AI", "터미널", "에이전트", "오케스트레이션", "Claude Code"]
  reading_minutes: 26
  byline: "superlogical.com/rex stablyai/orca herdrdev/herdr-app 읽는 데 26분 Rex 1.0.0 / 1.0.1, Orca 1.4.291, Herdr 앱 0.1.20 / hc 0.1.23, Herdr TUI 0.9.5"
  human_page: "../../site/2026-12-06-rex-orca-herdr.html"
---

# Rex, Orca, Herdr 에이전트 터미널 4종 설치 및 실측 비교

새로 공개된 Rex와 Orca, Herdr 앱 및 TUI를 동일한 Mac에 직접 설치해 실행하고 화면 캡처와 실측 수치로 비교했습니다.

## 요약

세 도구 모두 코딩 에이전트 여러 개를 띄워 두고 사람 확인이 필요한 세션을 모아 보여 줍니다. Rex는 터미널과 원격 세션에 집중하고, Orca는 diff 리뷰와 브라우저 및 봇까지 한 앱에 담았으며, Herdr는 가볍고 화면 전체를 JS mod로 개조할 수 있습니다.

**판정: 리뷰 범위와 메모리 여유, 오픈소스 여부에 맞춰 선택합니다** FE 리뷰와 PR, 내장 브라우저가 중요하면 코어 1.04GB와 기본 권한 설정을 감안해 Orca를 쓰고, 원격 Linux와 네이티브 터미널 품질이 우선이면 337MB 비공개 소스인 Rex가 맞습니다. 오픈소스 경량 앱에서 UI를 직접 개조하려면 211MB에 통계 기본 ON인 Herdr 앱을, 임의 SSH 세션 안에서 붙어야 하면 19.8MB Herdr TUI를 선택합니다.

### 터미널 바깥 영역을 각 도구가 맡는 범위

1. **Rex 1.0**: libghostty 터미널, 창을 닫아도 도는 서버, 원격 Linux와 포트 포워딩까지 맡고 git과 브라우저는 비워 두었습니다.
2. **Herdr 앱 0.1.20**: Ghostty와 GPUI 위에 워크트리, Changes, Files 패널을 더했고 24개 JS mod로 화면 전체를 개조합니다.
3. **Orca 1.4.291**: 워크트리, Annotate AI Diff, PR, 내장 브라우저와 Design Mode, 22종 훅, 오케스트레이션과 봇을 한 앱에 통합했습니다.
4. **Herdr TUI 0.9.5**: 별도 창 없이 아무 터미널이나 SSH 안에서 도는 19.8MB 경량 서버이며 Herdr 앱과는 별개 프로그램입니다.

### 동일한 Apple Silicon Mac에 네 프로그램을 설치해 비교

12월 3일 Ghostty 창시자의 회사 Superlogical이 Rex를 공개했습니다. 문서 비교에 그치지 않고 Rex 1.0.0, herdr-core 0.1.23을 포함한 Herdr 앱 0.1.20, Herdr TUI 0.9.5를 Mac에 직접 설치하고, 이미 실행 중인 Orca 1.4.291의 CLI와 훅, 메모리 진단까지 한자리에서 검증했습니다.

네 도구 모두 창을 닫아도 에이전트 프로세스가 유지되지만, 터미널 바깥의 작업을 어디까지 앱이 처리하는지는 뚜렷하게 다릅니다.

*[그림] 직접 설치하고 실행한 결과를 기준으로 네 도구의 지원 범위를 16개 항목으로 정리한 표입니다.*

직접 설치해 보니 문서만 볼 때는 놓치기 쉬운 차이도 확인됐습니다. Herdr 앱은 첫 실행 때 herdr-core를 별도로 설치해야 하고, Rex는 macOS에서 서버를 재시작하면 pane은 복원되지만 이전 스크롤백 출력은 비워졌습니다.

### Rex 1.0: 별도 설정 없이 뜨는 libghostty와 OSC 7501 Activity 보기

77MB DMG로 내려받아 204MB로 설치한 Rex는 첫 화면부터 비터미널 온보딩 블록을 띄웠고, 설정 파일 없이 분할 화면과 한글 UTF-8, 리가처가 선명하게 표시됐습니다.

표준 OSC 7501 상태 신호를 보내자 오른쪽 위 `⌘.` Activity 보기에 권한 대기 Blocked, 65% 원형 파이를 그리는 Working, Done 항목이 실시간으로 묶였습니다. `Rex.app`을 종료해도 71.5MB `Rex Server`가 살아 있어 출력이 그대로 유지됐습니다.

*[그림] Rex 1.0.0에서 builder, reviewer, shell-info 세 pane을 분할해 띄운 실제 화면입니다.*

*[그림] Activity 보기를 열면 OSC 7501 신호가 Blocked, 65% 원형 파이 Working, Done으로 분류됩니다.*

```
rex run -s fieldbook-lab --label test-run --split=right --wait -- sh -c 'exit 3'  # exit=3
rex block call -s fieldbook-lab -b builder program_status  # OSC 7501 JSON 조회
```

소스가 비공개이고 git, diff, 브라우저 기능은 없습니다. 안정판 1.0.1에 문서상 `rex send --submit` 플래그가 빠져 있거나 같은 이름의 세션이 중복 생성되는 점도 확인했습니다.

### Orca 1.4.291: 310개 CLI, 22종 관리형 훅, diff 줄 메모 통합

Orca는 작업마다 git worktree, 터미널, 내장 브라우저, Monaco 에디터, diff와 PR 화면을 묶어 주는 MIT 오픈소스 ADE입니다. 변경된 코드 줄에 메모를 달아 에이전트에 전달하는 Annotate AI Diff와 브라우저 요소를 선택하는 Design Mode는 네 도구 중 Orca에만 있습니다.

실행 중인 1.4.291에서 CLI를 확인해 보니 하위 명령이 310개였고, `orca agent hooks status`는 Claude Code, Codex, Cursor, Amp, Antigravity 등 22종 에이전트 훅을 자동 관리하고 있었습니다. `orca terminal read --screen --json`은 실제 렌더링된 화면 프레임과 커서 페이징 정보를 반환했습니다.

*[그림] diff 줄에 메모를 달아 한꺼번에 에이전트에 전달하는 Annotate AI Diff 화면입니다. 출처: stablyai/orca, MIT.*

*[그림] Orca 1.4.291에서 22종 훅, diagnostics memory, terminal create 및 read --screen을 실행한 출력입니다.*

앱 번들이 637MB이고 `orca diagnostics memory` 기준 앱 코어만 1,041MB, 다중 워크트리 실사용 전체는 2,419MB였습니다. 새 에이전트가 권한 우회 플래그로 실행되므로 업무 저장소를 열기 전에 Manual로 바꾸어야 합니다.

### Herdr 앱 0.1.20과 TUI 0.9.5: 경량 구조와 JS 개조, 분리된 두 런타임

Homebrew로 설치한 62MB `Herdr.app`을 처음 열면 런타임인 `hc 0.1.23` 버전 `herdr-core`를 `~/.local/bin`에 따로 설치하는 창이 먼저 뜹니다. 설치 후 Rex에 보냈던 것과 동일한 OSC 7501 신호를 보내자 왼쪽 Agents 사이드바에 `Needs you`와 `Working`이 즉시 표시됐습니다.

오른쪽 Changes 패널에서 수정한 `index.js`의 unified diff와 일괄 커밋 상자를 바로 썼고, `herdr-app do app.restart`를 실행해도 터미널 세션이 끊기지 않았습니다. `layout.switch --name win98` 명령 한 줄로 앱 화면 전체를 Windows 98 테마로 바꿀 만큼 24개 JS mod 개조 범위가 넓었습니다.

*[그림] Herdr 앱 0.1.20에서 OSC 7501 상태 감지와 오른쪽 Changes 패널의 실시간 diff를 확인한 화면입니다.*

*[그림] Settings의 Privacy 화면에서 익명 통계가 기본 ON 상태이나 실제 전송되는 today.json 내용을 그대로 공개합니다.*

기존 Herdr TUI 0.9.5는 격리 서버 기준 RSS 19.8MB로 가볍지만 Herdr 앱과 세션을 공유하지 않습니다. 104바이트를 넘는 긴 HOME 경로에서 Unix 소켓 `sun_path` 초과 오류가 나는 점도 확인했습니다.

### 프로세스 아키텍처와 실측 메모리 비교

동일한 Apple Silicon Mac에서 네 프로그램을 실행해 측정한 메모리 RSS는 Herdr TUI 서버 단독 19.8MB, 2 pane 기준 Herdr 앱과 core 합산 211MB, 4 pane 기준 Rex와 Server 합산 337MB, Orca 앱 코어 1,041MB 및 실사용 전체 2,419MB 순서였습니다.

네 도구 모두 백그라운드 서버나 데몬이 PTY를 유지해 창을 닫아도 에이전트가 살아남지만, OSC 7501과 22종 훅 및 화면 매니페스트로 나뉘는 상태 감지 방식과 재부팅 뒤 복구 범위가 다릅니다.

*[그림] 네 도구의 클라이언트, 백그라운드 서버, PTY 및 상태 신호 흐름을 비교한 아키텍처 도식입니다.*

*[그림] 동일한 Mac에서 직접 측정한 설치 용량, 프로세스 RSS 메모리, CLI 자동화 응답 비교 차트입니다.*

- 211 MB: 2 pane 실행 기준 Herdr 앱과 herdr-core 합산 RSS
- 337 MB: 4 pane 실행 기준 Rex 앱과 Server 합산 RSS
- 1,041 MB: diagnostics memory로 측정한 Orca 앱 코어
- 19.8 MB: Herdr TUI 0.9.5 백그라운드 서버 단독 RSS

### 단독 사용과 하이브리드 조합 선택 기준

터미널 밖의 코드 리뷰, 브라우저 확인, 자동화를 앱에 맡길지 여부가 핵심 기준입니다. FE 화면 확인과 diff 주석이 잦으면 Orca, 원격 Linux와 네이티브 터미널 품질이 우선이면 Rex, 오픈소스 경량 앱과 UI 개조가 필요하면 Herdr 앱, SSH 점프 서버 내부라면 Herdr TUI를 선택합니다.

*[그림] 작업 방식에 맞춰 네 도구 중 하나나 하이브리드 조합을 고르는 선택 기준도입니다.*

### 직접 실행하고 정리한 장단점

**좋았던 점**

- Rex: 별도 설정 없이 선명한 libghostty 품질, 65% 진행률 파이와 권한 대기 카드가 보이는 Activity 보기, 종료 코드를 전달하는 `rex run --wait`.
- Orca: Annotate AI Diff, 내장 브라우저 Design Mode, 22종 관리형 훅, 310개 CLI, 오케스트레이션과 봇 및 모바일 푸시 통합.
- Herdr 앱: 62MB 설치와 211MB RSS의 가벼운 Apache-2.0 앱, 워크트리와 Changes 패널 내장, 24개 JS mod와 `herdr-app do/shot` 개조성.
- Herdr TUI: 19.8MB 서버로 임의 터미널과 SSH에서 실행, 텔레메트리 없음, 23종 화면 감지와 18종 재부팅 대화 복구.

**아쉬웠던 점**

- Rex: 비공개 소스, git과 diff 및 브라우저 미제공, 안정판 1.0.1의 `--submit` 누락과 동명 세션 중복 및 서버 재시작 시 스크롤백 초기화.
- Orca: 번들 637MB, 앱 코어 1.04GB, 실사용 2.42GB에 달하는 Electron 자원 사용량과 새 설치 기본값인 에이전트 전권 우회 플래그.
- Herdr 앱: 첫 실행 `herdr-core` 별도 설치, macOS 알림센터와 다중 창 미지원, 익명 통계 기본 ON, mod 샌드박스 부재.
- Herdr TUI: Herdr 앱과 세션 비공유, 긴 HOME 경로 `sun_path` 104B 제한, 2026-10-14 이후 안정판 릴리스 정체.

### 활용 시나리오

- **에이전트가 작성한 FE 코드를 리뷰하고 브라우저 화면까지 확인할 때** [직접 확인]: Orca는 Annotate AI Diff와 내장 브라우저 Design Mode, 22종 관리형 훅을 한 앱에 갖췄습니다. 1.4.291 CLI와 훅 상태를 직접 확인했으며 권한 기본값은 Manual 변경을 권장합니다.
- **원격 Linux 서버에서 에이전트를 장시간 실행할 때** [일부 확인]: Rex는 원격 서버 한 줄 설치와 localhost ⌘-클릭 자동 포워딩을 제공합니다. Mac GUI와 Activity 보기, 서버 유지는 직접 확인했고 원격 SSH 연결은 문서 기준입니다.
- **오픈소스 경량 앱에서 워크트리와 diff 확인 및 UI 개조가 필요할 때** [직접 확인]: Herdr 앱의 211MB 메모리 점유량, OSC 7501 상태 감지, Changes 패널, 24개 JS mod를 직접 확인했습니다. Settings의 Privacy에서 익명 통계를 끄고 시작합니다.
- **스크립트로 pane을 띄우고 종료 코드와 화면 결과를 자동 검증할 때** [직접 확인]: 종료 코드 3을 반환한 `rex run --wait`, 종료 코드 7을 반환한 `hc exec`, 화면 프레임을 반환한 `orca terminal read --screen --json` 차이를 실행해 확인했습니다.
- **GUI를 설치할 수 없는 점프 서버나 SSH 환경에서 에이전트를 관리할 때** [일부 확인]: Herdr TUI 0.9.5를 격리 환경에서 띄워 19.8MB RSS와 상태 보고를 확인했습니다. 로컬은 Orca나 Rex를 쓰고 원격 점프 서버에는 Herdr TUI를 두는 조합도 실용적입니다.

### 설치 전 확인 사항

- [높음] Orca는 새 에이전트를 `--dangerously-skip-permissions` 등 권한 우회 플래그로 실행합니다. 업무 저장소를 열기 전에 Settings의 Agents에서 Agent Permissions를 Manual로 바꾸어야 합니다.
- [중간] Rex는 비공개 소스라 텔레메트리 미수집 안내를 코드로 검증할 수 없고, 자체 인증 없이 SSH와 Tailscale 연결을 신뢰하며 재개 명령을 평문으로 저장합니다.
- [중간] Herdr 앱은 `today.json` 익명 사용 통계가 기본 ON이고 JS mod에 샌드박스가 없습니다. 외부에서 받은 레이아웃과 mod는 사용자 계정 권한으로 실행됩니다.
- [낮음] Orca 모바일 앱을 페어링하면 휴대폰에서 워크스페이스 파일을 읽고 터미널에 입력할 수 있으며, Herdr TUI는 104바이트를 넘는 긴 HOME 경로에서 Unix 소켓 생성에 실패합니다.

### 시작 명령

네 도구 모두 무료입니다. Rex만 비공개 소스이며, Orca와 Herdr 앱은 첫 실행 뒤 권한과 통계 설정부터 확인합니다.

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

- Superlogical이 공개한 Rex 1.0은 libghostty 기반 네이티브 터미널과 멀티플렉서 서버를 결합한 비공개 소스 앱입니다. 별도 설정 없이 바로 실행되고 OSC 7501 기반 Activity 보기와 원격 연동이 정돈돼 있으나 git, diff, 브라우저는 포함하지 않습니다.
- MIT 라이선스인 Orca 1.4.291은 워크트리, Annotate AI Diff 줄 메모, PR, 내장 브라우저와 Design Mode, 22종 관리형 훅, 오케스트레이션, 봇을 한 앱에 모은 통합 환경입니다. 대신 637 MB 앱 용량과 코어 1.04 GB Electron 메모리 점유, 기본 권한 우회 플래그를 감안해야 합니다.
- Apache-2.0 라이선스인 Herdr는 데스크톱용 `Herdr.app 0.1.20` 및 별도 런타임 `herdr-core 0.1.23` 조합과 기존 `Herdr TUI 0.9.5`가 별개 프로그램으로 분리돼 있습니다. 데스크톱 앱은 62 MB 용량과 실측 211 MB 메모리로 가볍고 24개 JS mod로 화면 전체를 개조할 수 있지만, 첫 실행 시 런타임을 따로 설치해야 하고 익명 통계가 기본 활성화돼 있습니다.

2026년 12월 3일 Ghostty 창시자 Mitchell Hashimoto의 회사 Superlogical이 대기 명단 없이 **Rex**를 공개했습니다. 앞서 Fieldbook에 올린 [Orca와 Herdr 병행 사용 글](2026-12-02-orca-herdr.html)에 이어, 이번에는 **Rex, Orca, Herdr 앱, Herdr TUI 네 프로그램을 동일한 Apple Silicon Mac에 직접 설치하고 실행**해 대조했습니다.

실제 실행 과정에서 문서만으로는 드러나지 않던 차이가 확인됐습니다. Herdr 앱은 Homebrew 설치 후 처음 열 때 런타임 누락 안내와 함께 `herdr-core` 설치 창을 띄웠고, Rex는 macOS에서 GUI만 종료했을 때와 서버를 재시작했을 때 스크롤백 유지 여부가 달랐습니다. Orca는 `orca agent hooks status` 실행 결과 22종 에이전트 훅을 직접 관리하고 있었으며 `orca diagnostics memory`로 앱 코어와 워크트리 메모리를 분리 측정할 수 있었습니다.

실제 앱 화면 캡처, 동일한 OSC 7501 상태 신호 주입 결과, 실측 디스크 및 RSS 메모리 차트, 아키텍처와 선택 기준 도표 4장을 바탕으로 네 도구를 비교했습니다.

> **주의: 실행 검증 범위와 인용 기준**
>
> 서버 1.0.1을 포함한 Rex 1.0.0, `herdr-core 0.1.23`을 포함한 Herdr 앱 0.1.20, Herdr TUI 0.9.5는 이 Mac에 새로 설치해 GUI와 CLI를 모두 직접 실행하고 캡처했습니다. Orca 1.4.291은 실사용 중인 앱이라 기존 워크스페이스에 영향을 주지 않도록 `status`, `agent hooks status`, `diagnostics memory`, `terminal create/read/close` CLI와 프로세스 RSS만 직접 검증하고 GUI 화면은 공식 MIT 저장소 이미지를 인용했습니다. 원격 SSH 리눅스 호스트 접속과 iOS 및 Android 모바일 앱은 외부 기기가 필요해 문서 기준으로 정리했습니다.

## 터미널 바깥 기능 범위에 따른 16개 항목 비교

세 제품군 모두 여러 코딩 에이전트를 띄워 두고 사용자 개입이 필요한 세션을 모아 보는 목적은 같습니다. 차이는 **터미널 바깥 작업을 어디까지 앱이 담당하는가**입니다. Rex는 터미널과 원격 세션으로 범위를 좁혔고, Herdr 앱은 여기에 워크트리와 파일, 변경 사항 패널 및 JS 개조 계층을 더했으며, Orca는 리뷰와 PR, 브라우저, 봇, 오케스트레이션까지 통합했습니다. Herdr TUI는 창 없이 일반 터미널이나 SSH 세션 안에서 동작합니다.

*[그림] 직접 설치하고 실행한 결과를 기준으로 16개 기능을 네 칸으로 정리한 비교표입니다. Herdr 앱과 Herdr TUI는 세션과 에이전트 상태를 공유하지 않는 별개 프로그램이라 분리해 표기했습니다.*

## Rex 1.0 설치, Activity 보기, 서버 재시작 실측

Rex는 `superlogical.com/rex/download`에서 계정 없이 77 MB 크기 `Rex-1.0.0-2275.dmg`를 내려받아 `/Applications/Rex.app`에 복사했으며 Homebrew의 `brew install --cask rex-app`으로도 설치됩니다. 앱 번들 크기는 **204 MB**였고 내부에는 78.1 MB Swift 네이티브 GUI와 `swift-ghostty_GhosttyRender.bundle`, 서버 및 CLI 겸용 1.0.1 바이너리인 `Rex Server.rex/Contents/MacOS/rex`가 함께 들어 있었습니다.

### 첫 실행 화면을 구성하는 비터미널 네이티브 블록

`Rex.app`을 처음 실행하자 셸 프롬프트 대신 온보딩 화면이 표시됐습니다. `rex block types` 명령으로 확인해 보니 이 화면은 터미널이 아닌 `com.superlogical.onboarding.onboarding`이라는 **비터미널 네이티브 블록**이었습니다. 파일시스템과 터널 블록을 포함해 총 5종의 비터미널 블록 타입이 등록돼 있었습니다.

*[그림] Mac에 처음 설치한 Rex 1.0.0 화면입니다. 상단 탭 바와 분할, 확대, 닫기 버튼 틀 안에 비터미널 온보딩 블록이 열려 있습니다.*

### 멀티 pane 분할, 한글 렌더링, OSC 7501 Activity 보기

테스트용 `demo-repo`에서 `fieldbook-lab` 세션을 만든 뒤 왼쪽에는 진행률 65%인 OSC 7501 `working` 상태 `builder`, 오른쪽 위에는 권한 승인을 기다리는 `blocked:permission` 상태 `reviewer`, 오른쪽 아래에는 일반 셸 `shell-info`, 두 번째 탭에는 `done` 상태 `qa-done`을 띄웠습니다.

`libghostty` 기반 렌더링에서는 `한글 조합·렌더링 확인: 가나다라마바사` UTF-8 문자열과 리가처 기호가 선명하게 출력됐고, 상단 탭 바에는 방금 보고된 권한 요청 문구가 파란 알림 점과 함께 표시됐습니다. 오른쪽 위 `⌘.` 눈 아이콘인 Activity 보기를 열자 **Blocked, Working, Done** 세 그룹으로 탭과 pane이 묶였고 `builder` 아이콘 옆에 65% 진행률이 원형 파이로 그려졌습니다.

*[그림] Rex에서 builder, reviewer, shell-info 세 pane을 분할해 띄운 화면입니다. 별도 설정 파일 없이 화면 분할과 한글 출력이 동작했습니다.*

*[그림] 오른쪽 위 ⌘. 눈 아이콘을 눌러 연 Rex Activity 보기입니다. 표준 OSC 7501 신호를 보내자 Waiting for permission 상태 Blocked, 65% 원형 파이 Working, Done이 실시간으로 분류됐습니다.*

### CLI 자동화, 동명 세션 중복, 앱 종료 대 서버 재시작 차이

CLI로 `rex run --wait`와 `rex block call program_status`를 실행한 뒤, GUI 앱만 `Cmd+Q`로 완전 종료했다가 다시 켠 경우와 `rex server stop → start`로 서버 자체를 재시작한 경우를 비교했습니다.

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

실행 과정에서 확인된 동작 특성은 세 가지입니다.

- **macOS 소켓 경로와 GUI 종료 시 세션 유지:** Linux와 달리 macOS에서는 `~/Library/Application Support/rex/server.sock` 경로를 씁니다. `Rex.app`을 `quit`으로 완전히 닫아도 71.5 MB RSS 크기 `Rex Server`가 남아서 4개 pane과 스크롤백 출력을 그대로 유지했고, 앱을 다시 열자 즉시 연결됐습니다.
- **서버 재시작 시 스크롤백 초기화:** `rex server stop` 뒤 `rex server start`를 실행하자 `fieldbook-lab` 세션과 탭 2개, pane 4개, 작업 폴더 `demo-repo`는 동일한 ID로 복원됐으나 **이전 스크롤백 출력은 비워지고 새 zsh 프롬프트로 초기화**됐습니다.
- **동명 세션 중복 생성 허용:** `rex new fieldbook-lab`을 두 번 실행하면 차단하지 않고 같은 이름의 세션을 두 개 만들어, 이후 `-s fieldbook-lab` 명령이 모두 `session target "fieldbook-lab" is ambiguous` 오류로 실패합니다. 자동화 스크립트에서는 세션 생성 전에 `rex ls`를 확인하거나 고유 ID를 지정해야 합니다.

## Orca 1.4.291의 CLI, 22종 훅, 메모리 실측

Orca는 이미 설치된 **637 MB 크기 `/Applications/Orca.app` v1.4.291**을 대상으로 기존 워크스페이스를 건드리지 않는 범위에서 CLI와 런타임 상태를 검증했습니다. Rex와 Herdr가 터미널 멀티플렉서에서 출발한 것과 달리 Orca는 **작업 하나에 git worktree, 에이전트 터미널, 내장 브라우저, Monaco 에디터, diff 및 PR 리뷰를 모두 묶는 통합 환경**입니다.

*[그림] 코디네이터 에이전트가 작업자 둘에게 업무를 나누고 모바일 앱에서도 진행 상태를 확인하는 Orca 공식 화면입니다. 개인 저장소 보호를 위해 공식 이미지를 인용했습니다. 출처: stablyai/orca README, MIT.*

*[그림] 변경된 코드 줄에 직접 메모를 달아 한꺼번에 에이전트에 전달하는 Annotate AI Diff 화면입니다. 출처: stablyai/orca 문서, MIT.*

### 310개 CLI 하위 명령, 22종 관리형 훅, 메모리 진단 결과

`orca --help` 출력을 집계한 결과 하위 명령은 총 **310개**였습니다. 터미널 제어 외에 워크트리, 내장 브라우저, 코디네이터와 작업자 및 에스컬레이션을 다루는 오케스트레이션, 예약 자동화, Slack과 GitHub 봇, 백그라운드 GUI 제어인 `orca computer`, 모바일 에뮬레이터, 메모리 진단이 모두 단일 `orca` CLI로 제공됩니다. 이번 비교에서 Rex와 Herdr 앱을 백그라운드로 조작하고 캡처할 때도 `orca computer`를 사용했습니다.

주요 상태 조회와 터미널 제어 명령 세 가지를 직접 실행해 확인했습니다.

*[그림] 실행 중인 Orca 1.4.291에서 agent hooks status, diagnostics memory, terminal create/read --screen/close를 실행한 출력입니다.*

- **22종 에이전트 관리형 훅:** `orca agent hooks status --json`을 실행해 보니 Claude Code의 `~/.claude/settings.json`, Codex의 `~/.codex/hooks.json`을 비롯해 Cursor, Amp, Antigravity, Copilot, Kimi, Hermes 등 **22개 에이전트**의 상태 훅을 Orca 런타임이 직접 관리하고 있었습니다. 에이전트가 OSC 7501 시퀀스를 출력하기를 기다리는 Rex 및 Herdr 앱과 대비되는 방식입니다.
- **`orca terminal create`와 `--screen` 화면 프레임 조회:** 현재 워크트리 안에 `fieldbook-probe` 탭을 열어 한글 출력을 실행한 뒤 `orca terminal read --screen --json`으로 읽자, 단순 누적 문자열 대신 `source: "screen"`인 **실제 렌더링 화면 프레임**과 줄바꿈 정보 `tailRows`, 커서 페이징 토큰을 구조화된 JSON으로 반환했습니다. 다만 대화형 셸 탭 안에서 명령을 실행하는 구조라 명령 종료 뒤에도 탭 상태가 `status: "running"`으로 유지되어, 프로세스 종료 코드를 곧바로 반환하는 `rex run --wait`나 `hc exec`와는 용도가 다릅니다.
- **메모리 점유량과 내장 분리 진단:** `orca diagnostics memory --json`은 Main 339.1 MB, Renderer 340.7 MB, Other 361.4 MB를 합친 앱 코어 **1,041.2 MB**와 각 워크트리 세션 메모리를 분리해 출력했습니다. 여러 워크트리가 열려 있는 실사용 상태에서 전체 23개 프로세스 RSS 합계는 **2,418.9 MB, 2.42 GB**였습니다. Electron과 Chromium 내장 브라우저 통합에 따른 메모리 비용입니다.

> **주의: 업무 저장소 열기 전 필수 변경 항목: 에이전트 권한 기본값**
>
> Orca는 새 에이전트를 실행할 때 Claude Code의 `--dangerously-skip-permissions`나 Codex의 `--dangerously-bypass-approvals-and-sandbox` 같은 권한 우회 플래그를 기본으로 붙입니다. 공식 문서에도 워크트리는 격리된 체크아웃일 뿐 OS 보안 샌드박스가 아니라고 명시돼 있으므로, 업무 저장소를 열기 전에 **Settings → Agents → Agent Permissions**를 `Manual`로 변경해야 합니다.

## Herdr 앱 0.1.20과 Herdr TUI 0.9.5 설치 및 실측

현재 `herdr.dev` 첫 화면의 중심 제품은 Apache-2.0 라이선스인 `herdrdev/herdr-app` 기반 **Herdr 앱**입니다. Homebrew로 `brew install --cask herdr-app`과 `brew install herdr`를 모두 설치해 확인한 결과, 데스크톱 앱 `0.1.20`과 기존 TUI `0.9.5`는 바이너리, 설정 폴더, 런타임 소켓이 완전히 분리된 별개 프로그램이었습니다.

### 첫 실행 단계에서 요구되는 herdr-core 별도 설치

단일 Rust 및 GPUI 바이너리인 62 MB `Herdr.app`을 설치하고 처음 열자 터미널 대신 620×488 크기의 **Herdr needs herdr-core** 안내 창이 떴습니다. Rex나 Orca처럼 백그라운드 서버가 앱 번들 안에 내장된 구조가 아니라 `curl -fsSL https://releases.herdr.dev/core/install.sh | sh` 명령으로 `hc 0.1.23` 버전 `herdr-core`를 `~/.local/bin`에 별도 설치하는 구조입니다. 안내 명령을 실행하자 2초 만에 `Herdr Core.app`이 설치되고 앱이 열렸습니다.

*[그림] brew install --cask herdr-app 설치 직후 앱을 열었을 때 나오는 첫 화면입니다. 터미널 세션을 유지하는 런타임 herdr-core(hc)를 별도로 설치해야 합니다.*

### OSC 7501 호환 감지, Changes 패널, 무중단 앱 재시작

`herdr-app do space.new`로 `demo-repo` 스페이스를 만들고 좌우 두 pane을 분할한 뒤, 앞서 Rex에 보냈던 것과 **동일한 OSC 7501 시퀀스**인 `working 65%`와 `blocked:permission`을 `hc send`로 전송했습니다. Herdr 앱과 `hc ls --table` 모두 즉시 `claude · working`과 `claude · blocked` 상태로 인식해 왼쪽 `Agents` 사이드바의 **Needs you**와 **Working** 섹션에 우선순위대로 배치했습니다. Rex와 Herdr 앱이 동일한 OSC 7501 규격을 공유함을 확인했습니다.

*[그림] Herdr App 0.1.20에서 hc로 OSC 7501 신호를 전송한 화면입니다. 왼쪽 Agents 목록에 Needs you와 Working 항목이 즉시 표시됐고 Ghostty와 GPUI 기반 한글 출력도 선명했습니다.*

이어서 `demo-repo/index.js`를 일부 수정한 뒤 `herdr-app do layout.show --id panel`과 `layout.select --stack panel-body --child changes`로 오른쪽 **Changes 패널**을 열었습니다. Rex에는 없는 변경 파일 목록 `M index.js +7 -1`과 unified diff, 하단 `Commit message` 입력창이 바로 표시됐습니다. 다만 Orca처럼 **특정 줄에 메모를 달아 에이전트에 전달하거나 파일별로 부분 스테이징하는 기능은 없고** 전체 변경분을 일괄 커밋하는 기능만 제공합니다.

*[그림] 오른쪽 Changes 패널을 연 Herdr App 화면입니다. diff 조회와 일괄 커밋을 기본 제공하나 줄 단위 리뷰 메모나 PR 연동은 없습니다.*

### 전송 내역을 공개하는 기본 통계 설정과 24개 JS Mod 개조

첫 실행 직후 생성된 `~/.config/herdr-app/` 폴더에는 92 KB 에이전트 안내서 `AGENTS.md`, 779 KB GPUI 위젯 타입 정의 `gpui-kit.d.ts`, `agents`와 `changes` 및 `files`와 `worktree`와 `win98`을 포함한 24개 내장 JS mod, 그리고 `telemetry/today.json`이 들어 있었습니다. `herdr-app do app.restart`로 앱을 재시작해도 `herdr-core`가 세션을 유지해 열려 있던 `t1`과 `t2` 터미널이 끊김 없이 1초 만에 다시 연결됐습니다.

Privacy 설정 창에서는 `Share anonymous usage data`가 기본 켜짐 상태인 대신, 전송 내용을 표시하는 버튼으로 실제 외부 전송 JSON을 그대로 보여 줍니다. 디스크의 `today.json`을 확인해 보니 실행 시간, 스페이스와 탭 수, 사용한 mod 목록만 기록돼 있고 터미널 입출력이나 파일 경로는 없었습니다. 업무용 장비에서는 첫 실행 후 옵션을 끄면 됩니다.

*[그림] Herdr App의 Settings 내 Privacy 화면입니다. 익명 통계가 기본 ON 상태지만 실제 전송되는 today.json 본문을 그대로 표시합니다.*

화면 전체가 JSON 레이아웃과 JS mod로 구성된 특성을 확인하기 위해 `herdr-app do layout.switch --name win98` 명령으로 내장 `win98` 레이아웃을 적용하자 앱 전체가 Windows 98 부팅 테마 화면으로 전환됐습니다. 탭 위치, 사이드바, 커스텀 패널까지 에이전트에 지시해 수정할 수 있는 구조입니다. 대신 JS mod에 별도 샌드박스가 없어 외부에서 내려받은 레이아웃이나 mod가 사용자 계정 권한으로 실행된다는 점을 유의해야 합니다.

*[그림] herdr-app do layout.switch --name win98 명령 한 줄로 전환한 화면입니다. 사이드바와 탭 바까지 모두 JS mod로 구현돼 화면 전체를 교체할 수 있습니다.*

### Herdr TUI 0.9.5: 19.8 MB 경량 서버와 긴 소켓 경로 제한

기존 Herdr TUI `0.9.5`도 격리된 `HOME` 경로에서 실행해 확인했습니다. 처음 깊은 하위 디렉터리를 `HOME`으로 지정했을 때는 macOS의 104바이트 Unix 소켓 `sun_path` 길이 제한에 걸려 `local socket name length exceeds capacity of sun_path` 오류로 서버가 기동되지 않았습니다. 짧은 경로인 `/tmp/fb-herdr-tui`로 바꾸자 정상 기동됐고 서버 단독 메모리 점유량은 **19.8 MB RSS**였습니다.

*[그림] Herdr TUI 0.9.5를 격리 환경에서 실행해 19.8 MB RSS와 pane split, pane report-agent, agent list 동작을 확인한 로그입니다.*

## 아키텍처 비교: 창 종료 시 유지 방식과 재부팅 후 복구 차이

네 도구를 종료하고 재시작하며 확인한 프로세스 구조와 상태 신호 흐름을 비교했습니다. 백그라운드 서버나 데몬이 PTY를 보유하므로 **앱 창을 닫아도 에이전트 프로세스가 유지되는 점**은 네 도구 모두 같습니다. 실질적인 차이는 OSC 7501 직접 보고, 22종 관리형 훅, 23종 화면 매니페스트로 나뉘는 **상태 감지 방식**과 **서버 재시작 및 재부팅 후 대화 복구 범위**에서 나타납니다.

*[그림] 클라이언트, 백그라운드 서버, PTY, 상태 신호인 OSC 7501/7577과 훅 및 화면 매니페스트 흐름을 비교한 아키텍처 도식입니다.*

## Apple Silicon Mac 실측: 설치 용량, RSS 메모리, CLI 응답

동일한 Apple Silicon Mac에서 네 프로그램을 모두 실행해 설치 용량과 프로세스 RSS 메모리를 측정했습니다. 측정 조건을 구분하면 4 pane 기준 Rex와 2 pane 기준 Herdr 앱 및 Herdr TUI는 신규 테스트 세션에서 측정했고, Orca는 여러 워크트리가 열린 실사용 세션에서 `orca diagnostics memory` 기준 앱 코어 1,041 MB와 전체 23개 프로세스 합산 2,419 MB를 함께 기록했습니다.

*[그림] 동일한 Mac에서 측정한 앱 설치 용량, 프로세스 RSS, 3종 CLI 자동화 응답 비교 차트입니다.*

수치 차이는 뚜렷합니다. **Herdr 앱과 herdr-core 합산**은 2개 pane 실행 중에도 대기 144.5 MB, 활성 **211.4 MB**로 네이티브 GUI 중 가장 가벼웠고, **Rex와 Server 합산**은 대기 263.1 MB, 4개 pane 활성 **336.6 MB**였습니다. 반면 **Orca**는 앱 코어만 **1.04 GB**를 사용하며 Chromium 내장 브라우저, Monaco 에디터, diff 뷰어, 워크트리 감시기를 함께 탑재한 대가가 메모리 수치에 그대로 반영됩니다.

## 항목별 상세 비교표

직접 실행해 측정한 수치와 공식 문서 및 소스 코드에서 확인한 사양을 여섯 개 표로 정리했습니다.

### 1. 가격, 라이선스, 플랫폼, 실측 크기

| 항목 | Rex | Orca | Herdr 앱과 core | Herdr TUI |
| --- | --- | --- | --- | --- |
| 만든 곳 | Superlogical | Stably AI | Herdr, Inc. | Herdr, Inc. |
| 가격과 계정 | 무료, 계정 불필요 | 무료, 기본 무계정이며 모바일 중계와 봇 커넥터만 계정 필요 | 무료, 계정 불필요 | 무료, 계정 불필요 |
| 라이선스와 스타 | 비공개 소스, 공개 저장소 없음 | MIT, 스타 158,574 | Apache-2.0, 스타 3,930 | Apache-2.0, 스타 54,356 |
| 검증 버전 | Mac 1.0.0 build 2275, Server 1.0.1 | 1.4.291 | App 0.1.20, hc 0.1.23 | 0.9.5 |
| 실측 설치 용량 | 204 MB (DMG 77 MB) | 637 MB | 62 MB 및 `herdr-core` 별도 설치 | 24.6 MB |
| 실측 RAM RSS | 대기 263 MB, 4 pane 337 MB | 앱 코어 1,041 MB, 실사용 전체 2,419 MB | 대기 145 MB, 2 pane 211 MB | 서버 단독 19.8 MB |
| 데스크톱과 모바일 | macOS 15+, iOS 26+ 정식, Win 알파, Linux와 Android 앱 없음 | macOS, Win, Linux 및 베타 iOS, Android | macOS arm64, Linux, Win x64 및 iOS, Android | 외부 터미널 기반 macOS, Linux, Win 지원 및 전용 모바일 없음 |
| 설치 방법 | DMG, `brew install --cask rex-app` | DMG, `brew install --cask stablyai/orca/orca` | `brew install --cask herdr-app` 실행 후 첫 기동 시 `hc` 설치 | `brew install herdr` |

### 2. 터미널 품질, 화면 계층, 한글 출력

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 터미널 엔진 | 네이티브 Metal libghostty | xterm.js (WebGL / DOM) | Ghostty 코어 + GPUI | 외부 터미널 그대로 사용 |
| 묶음 단위 | 호스트 → 세션 → 탭 → pane | 호스트 → 프로젝트 → 워크트리 → 탭 그룹 → 탭 | 머신 → space → 탭 → pane | 세션 → 워크스페이스 → 탭 → pane |
| 탭 수용 요소 | 터미널과 온보딩 등 비터미널 블록 5종 | 터미널, 에디터, 브라우저, diff, PR | 터미널, JS mod 패널 | 터미널만 |
| 실측 한글 출력 | UTF-8 및 조합 표시 선명, 한국어 수정 이력 있음 | 터미널 UTF-8 정상, 채팅창 등 일부 UI IME 이슈 보고됨 | UTF-8 선명, 기본 리가처 OFF이나 diff 패널은 ON | 외부 터미널 설정 추종, 0.9.5 IME 커서 설정 지원 |
| 분할과 확대 단축키 | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `⌘D` / `⇧⌘D` / `⇧⌘↩` | `prefix+v` / `-` / `z` |
| 명령 팔레트 | `⇧⌘P` | `⌘K` (Search everything) | `⇧⌘P` | `prefix+g` (Goto) |
| 다중 창 지원 | 됨 | 미지원, 이슈 #6074 | 미지원, 이슈 #475 및 #948 | 외부 터미널 창마다 개별 연결 가능 |

### 3. 세션 유지, 상태 감지, 재부팅 후 복구

| 항목 | Rex | Orca | Herdr 앱과 core | Herdr TUI |
| --- | --- | --- | --- | --- |
| 실측 앱 종료와 재시작 | 서버 생존, 출력과 스크롤백 100% 유지 | 데몬 생존, 스크롤백 복원 | `herdr-core` 생존, `app.restart` 즉시 재연결 | 서버 생존, `Ctrl+B q` 분리 후에도 유지 |
| 서버 재시작과 재부팅 | 실측 기준 세션, 탭, pane ID 복원되나 이전 출력 초기화 | 워크트리, 탭, 스크롤백 복원되며 실행 프로세스는 종료 | 기존 pane이 새 셸로 열리며 OSC 7577 등록 시 재개 | 레이아웃 복원 |
| 재부팅 후 대화 복구 | 문서 기준 OSC 7577: 훅 기반 Claude Code 및 Pi | Session History에서 18종 수동 Resume | 문서 기준 OSC 7577: Pi | 통합 설치된 18종 에이전트 자동 `--resume` |
| 상태 감지 방식 | 실측 확인한 OSC 7501 직접 보고 | 실측 22종 관리형 훅 + OSC 제목 | 실측 확인한 OSC 7501 직접 보고 | 23종 화면 매니페스트 + 훅 + 자체 보고 |
| 모아 보기와 알림 | Activity 보기 `⌘.`, 시스템 알림, Dock 배지, 소리 | 사이드바와 Activity, 시스템 알림, 배지, 모바일 푸시 | 우선순위 정렬 Agents 사이드바, 토스트, 소리 제공 및 macOS 알림센터 미지원 #120 | 사이드바 Agents, 기본 꺼짐 토스트, 소리 |
| 에이전트 실행 권한 | 원본 그대로 실행 | **권한 우회 플래그가 기본값**이므로 Manual 변경 권장 | 원본 그대로 실행하며 Codex만 `--no-daemon` 부착 | 원본 그대로 실행 |

### 4. git, 리뷰, 브라우저, 원격, 모바일

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| git worktree | 없음, 외부 CLI 및 플러그인 사용 | 기본 작업 단위이며 설정 스크립트와 자동 정리 지원 | 생성, 열기, 삭제 및 저장소 하위 그룹화 | `herdr worktree` 생성과 삭제 |
| diff, 커밋, 리뷰 | 없음, lazygit 등 별도 실행 | 파일별 스테이지, 이미지 및 3-way diff, **Annotate AI Diff** | 실측 확인한 Changes 패널 diff 조회와 전체 일괄 커밋 | 없음, 팝업 lazygit 연동 |
| PR과 이슈 트래커 | 없음 | PR 생성, 리뷰, CI 수정 및 GitHub, GitLab, Linear, Jira 연동 | 없음 | 없음 |
| 내장 브라우저 | 없음 | 워크트리별 탭, Chrome 확장, **Design Mode** | 없음, 웹뷰 이슈 #1082 | 없음 |
| 문서 기준 원격 머신 | `rex server install ssh://...` 한 줄 설치, 내장 Tailscale, localhost ⌘-클릭 자동 포워딩 | SSH Relay, Remote Orca Server, Cloud VM, Ports 탭 | Machines SSH, 임의 명령, WSL | `herdr --remote host` 또는 `ssh` 접속 후 `herdr` |
| 문서 기준 모바일 앱 | QR, Tailscale, SSH 기반 iPhone 및 iPad 앱, 푸시 예정 | 외부 중계 기반 답장, 커밋, 실행, **푸시 알림** 지원 iOS 및 Android | 중계 없는 SSH 직결 iOS 및 Android | 없음, 모바일 SSH 앱에서 TUI 접속 |

### 5. CLI 자동화, 오케스트레이션, 확장성

| 항목 | Rex | Orca | Herdr 앱과 core | Herdr TUI |
| --- | --- | --- | --- | --- |
| CLI 진입점 | 약 30개 최상위 명령 `rex` | 실측 310개 하위 명령 `orca` | `hc` + `herdr-app` 이중 CLI | `herdr` |
| 실행, 대기, 읽기 | 종료 코드 직결 `rex run --wait` 및 `rex capture` | `orca terminal create/wait/read --screen` | `hc run/exec/wait/read` 및 `herdr-app shot` | `herdr pane run/read` 및 `agent wait` |
| 오케스트레이션과 봇 | 없음, 커뮤니티 플러그인 방식 | **내장 코디네이터, 작업자, cron, Slack 및 GH 봇** | 부모와 자식 서브에이전트 보고 | `agent wait` 직접 조합 |
| 확장과 개조 방식 | Lua 5.1 (`init.lua`, `rex do`) | 알파 플러그인, 스킬, MCP 중앙 배포 | JSON 레이아웃 + 24개 JS mod, 92KB `AGENTS.md` | 언어 무관 플러그인 |
| 확장 보안 | 사용자 권한 실행 | 신뢰하지 않는 소프트웨어 기준 취급 안내 | **샌드박스 없음**, 사용자 권한 실행 | 샌드박스 없음 |

### 6. 외부 전송 데이터와 개인정보

| 항목 | Rex | Orca | Herdr 앱 | Herdr TUI |
| --- | --- | --- | --- | --- |
| 사용 통계 | 수집 없음 문서 명시, 비공개 소스라 코드 검증 불가 | PostHog 익명 통계 기본 ON | 실측 기준 익명 통계 기본 ON, `today.json` 내용 공개 | 없음 |
| 통계 끄기 | - | Settings → Privacy, `DO_NOT_TRACK=1` | Settings → Privacy, `DO_NOT_TRACK=1` | - |
| 업데이트 확인 | Mac 앱 하루 1회 고정 | Off / Check / Install 3단계 선택 | 비활성화 옵션 없음, 이슈 #207 | 30분 주기, `config.toml`에서 비활성화 가능 |
| 기타 주의점 | 재개용 명령 평문 저장, 자체 인증 없이 SSH 및 Tailscale 신뢰 | 전권 기본값, 페어링된 휴대폰에서 워크스페이스 파일 읽기 및 입력 가능 | 화면 기록 평문 저장, mod 샌드박스 없음 | 실측 확인한 긴 HOME 경로 `sun_path` 104B 제한 |

## 도구별 실측 장단점 정리

### Rex 1.0: 터미널 렌더링과 상태 보기는 정교하나 터미널 밖 기능은 미제공

- **확인된 장점:** 설치 직후 별도 설정이나 tmux 접두키 없이 바로 쓸 수 있습니다. `libghostty` 글꼴과 한글, 색감 표현이 선명하고 `⌘.` Activity 보기의 진행률 파이와 권한 대기 카드가 직관적입니다. 종료 코드를 그대로 전달하는 `rex run --wait` 덕분에 스크립트 연동도 간단합니다.
- **한계:** 비공개 소스라 텔레메트리 미수집 안내를 코드로 확인할 수 없습니다. 워크트리, diff, 리뷰, 브라우저가 없어 프런트엔드 작업에는 외부 도구를 병행해야 하며, 안정판 1.0.1의 `rex send --submit` 누락과 동명 세션 중복 생성 문제도 남아 있습니다.

### Orca 1.4.291: 프런트엔드 리뷰와 PR 및 봇까지 통합, 1~2GB 메모리와 기본 권한 유의

- **확인된 장점:** 코딩 에이전트 3~5개를 동시에 실행하면서 코드 diff 줄 메모를 전달하고, 내장 브라우저에서 화면 요소를 집어 넘기며, 22종 에이전트 훅과 코디네이터, 작업자, 봇, 모바일 푸시까지 한 앱에서 연결됩니다. 310개 CLI 명령과 `--screen` 프레임 조회, `diagnostics memory` 진단 기능도 잘 갖춰져 있습니다.
- **한계:** 번들 637 MB, 앱 코어 1.04 GB, 다중 워크트리 실행 시 2 GB 이상을 쓰는 Electron 메모리 부담이 큽니다. 신규 설치 시 에이전트를 권한 우회 플래그로 실행하는 기본 설정은 업무 저장소 사용 전에 반드시 바꿔야 합니다.

### Herdr 앱 0.1.20 및 herdr-core 0.1.23: 211 MB 경량 오픈소스와 JS 개조, 초기 버전 제약

- **확인된 장점:** Ghostty와 GPUI 네이티브 구조라 실측 메모리 211 MB로 Rex보다 가볍고 Apache-2.0 오픈소스이며 워크트리, Files, Changes 패널을 기본 제공합니다. OSC 7501 표준을 지원하면서 24개 JS mod와 `herdr-app do`, `shot` CLI로 UI를 자유롭게 고칠 수 있습니다.
- **한계:** 0.1.20 초기 버전이라 첫 실행 시 `herdr-core`를 별도 설치해야 하고 macOS 알림 센터 연동과 다중 창을 아직 지원하지 않습니다. 내용을 투명하게 공개하지만 익명 통계가 기본 ON 상태이고 JS mod에 샌드박스가 없는 점도 확인해야 합니다.

### Herdr TUI 0.9.5: 19.8 MB로 임의 SSH 안에서 실행, 앱과 분리 및 릴리스 정체

- **확인된 장점:** 서버 단독 19.8 MB에 텔레메트리가 없고 GUI 설치가 불가능한 SSH 점프 서버나 원격 리눅스에서도 바로 동작하며, 23종 화면 감지와 18종 재부팅 대화 복구 범위가 가장 넓습니다.
- **한계:** Herdr 앱과 세션을 공유하지 않아 별도로 운영해야 하며, 2026년 10월 14일 v0.9.5 이후 새 안정판 출시가 멈추고 개발 중심이 데스크톱 앱으로 이동했습니다.

## 작업 방식에 따른 선택 기준과 조합

세 제품군의 선택 기준은 **터미널 바깥의 리뷰, 브라우저, 자동화를 앱에 통합할지 아니면 터미널을 가볍게 두고 외부 도구를 조합할지**입니다.

*[그림] 작업 방식에 맞춰 네 도구 중 하나 또는 두 개 조합을 고르는 의사결정 기준도입니다.*

### 상황별 권장 시나리오

- **에이전트가 작성한 프런트엔드 코드를 리뷰하고 브라우저 화면까지 확인할 때 (직접 확인):** Annotate AI Diff, 내장 브라우저 Design Mode, 22종 훅이 한 앱에 묶인 **Orca**가 적합합니다. 시작 전에 Agent Permissions를 Manual로 변경합니다.
- **원격 Linux 서버에 에이전트를 장시간 띄워 두고 Mac에서 연결할 때 (문서 및 로컬 확인):** 원격 서버 한 줄 설치, localhost ⌘-클릭 자동 포워딩, libghostty 화면 품질과 Activity 보기를 갖춘 **Rex**가 맞습니다.
- **오픈소스 코드 검수가 필수이고 가벼운 네이티브 앱 UI를 직접 개조할 때 (직접 확인):** 211 MB 실측 메모리, Apache-2.0 라이선스, 워크트리와 Changes 패널, 24개 JS mod를 제공하는 **Herdr 앱**이 알맞습니다. Settings의 Privacy에서 통계를 끄고 시작합니다.
- **GUI 앱을 설치할 수 없는 점프 서버나 SSH 환경에서 여러 에이전트를 묶을 때 (직접 확인):** 19.8 MB 서버로 23종 감지와 18종 복구를 지원하는 **Herdr TUI**를 선택합니다.
- **로컬과 원격 역할 분담 조합 (아이디어):** 로컬 FE 개발과 리뷰는 **Orca**에 맡기고 원격 빌드 및 GPU 서버는 **Rex**로 연결하거나, 오픈소스가 필수인 환경에서는 **Herdr 앱과 원격 Herdr TUI**로 나누어 쓸 수 있습니다.

## 결론: 세 갈래로 분화한 에이전트 터미널 생태계

동일한 장비에 네 프로그램을 설치해 비교해 보면 역할 분담이 명확합니다. **Rex**는 네이티브 터미널 품질과 원격 멀티플렉서에 집중하며 OSC 7501/7577 같은 공용 규격을 확산시키고 있고, **Herdr 앱**은 같은 OSC 7501을 수용하면서 경량 오픈소스 GPUI와 에이전트 기반 UI 개조 플랫폼을 지향하며, **Orca**는 리뷰와 브라우저, 봇, 오케스트레이션까지 결합한 통합 에이전트 개발 환경으로 발전하고 있습니다.

네 도구 모두 무료로 배포됩니다. 원격 세션 유지, diff 리뷰와 내장 브라우저, 경량 오픈소스 커스터마이징 중 본인의 작업에서 가장 자주 병목이 생기는 영역에 맞춰 주력 도구를 고르면 됩니다.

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
| 환경 | Apple Silicon macOS, 2026-12-06 실측 |
| 직접 설치하고 실행한 범위 | build 2275 및 Server 1.0.1 기반 Rex 1.0.0 DMG 설치와 GUI, CLI, 서버 재시작 검증 / Homebrew 및 인스톨러 기반 Herdr App 0.1.20과 `hc 0.1.23` 설치 및 GUI, CLI, Changes, win98, 재시작 검증 / Herdr TUI 0.9.5 격리 서버 실행 / 실행 중인 Orca 1.4.291의 `status`, `agent hooks status`, `diagnostics memory`, `terminal create/read/close` CLI 실측 |
| 검증 제외 범위 | 실사용 개인 워크스페이스 노출을 막기 위해 Orca GUI는 공식 MIT 스크린샷을 인용했으며, 원격 Linux SSH 호스트 접속, iOS 및 Android 모바일 앱, 물리 키보드 한국어 IME 조합 입력은 외부 기기와 포그라운드 입력 제약으로 문서 기준임을 명시함 |
| 2026-12-06 기준 라이선스와 GitHub 스타 | Rex 비공개 소스 / Orca MIT, 스타 158,574 / herdr-app Apache-2.0, 스타 3,930 / herdr TUI Apache-2.0, 스타 54,356 |
| 공식 URL | [superlogical.com/rex](https://www.superlogical.com/rex), [orca.dev](https://orca.dev) ([stablyai/orca](https://github.com/stablyai/orca)), [herdr.dev](https://herdr.dev) ([herdrdev/herdr-app](https://github.com/herdrdev/herdr-app) 및 [herdrdev/herdr](https://github.com/herdrdev/herdr)) |
| 로컬 설치 및 정리 상태 | 204 MB `/Applications/Rex.app`, 62 MB `/Applications/Herdr.app`, 0.1.23 버전 `~/.local/bin/hc`, 0.9.5 버전 `/opt/homebrew/bin/herdr` 설치 확인 후 테스트 세션과 임시 터미널, 임시 격리 `HOME` 모두 종료 및 정리 완료 |

**이미지 출처 및 라이선스**

| 그림 | 구분과 출처 | 비고 |
| --- | --- | --- |
| 그림 1, 14, 15, 16: 기능 매트릭스, 아키텍처, 실측 벤치, 선택 가이드 | 직접 제작, Fieldbook CC BY 4.0 | 2026-12-06 실측 및 검증 데이터 기반 HTML/Playwright 렌더링 |
| 그림 2, 3, 4: Rex 온보딩, 멀티 pane, Activity 보기 | 직접 캡처 | macOS `Rex.app 1.0.0 (2275)` 실행 화면, Superlogical 앱 UI |
| 그림 5, 6: Orca 오케스트레이션과 모바일, Annotate AI Diff | 공식 이미지 `github.com/stablyai/orca` | MIT 라이선스 저장소 README와 문서 자산 |
| 그림 7, 13: Orca CLI와 Herdr TUI CLI 실측 기록 | 직접 실행 및 렌더링 | 개인 경로를 제거한 실제 명령 출력을 `tools/capture.py term`으로 렌더링 |
| 그림 8, 9, 10, 11, 12: Herdr 앱 첫 실행, 멀티 pane, Changes, Privacy, win98 | 직접 캡처 | Apache-2.0 macOS `Herdr.app 0.1.20` 실행 화면, `herdr-app shot` 및 캡처 |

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
