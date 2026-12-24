---
name: 2026-12-02-orca-herdr
description: "원문 글: Orca와 Herdr, 계층이 다른 두 에이전트 작업 환경 비교와 병행 검증. Orca는 작업마다 git worktree와 에이전트 터미널, 브라우저 탭을 결합하는 데스크톱 IDE이고 Herdr는 임의의 터미널 안에서 에이전트 pane을 유지하고 상태를 추적하는 단일 Rust 바이너리입니다. 동작 계층이 달라 Orca 터미널 내부에 Herdr를 띄워 병행하는 사례도 확인됩니다."
metadata:
  type: "article"
  title: "Orca와 Herdr, 계층이 다른 두 에이전트 작업 환경 비교와 병행 검증"
  date: "2026-12-02"
  repo: "stablyai/orca"
  tags: ["AI", "에이전트", "오케스트레이션", "터미널", "Claude Code", "문서 정리"]
  reading_minutes: 34
  byline: "github.com/stablyai/orca github.com/herdrdev/herdr 읽는 데 34분 Orca 1.4.286 (main ec56b6a), herdr 0.9.5 (master e8d7d97)"
  human_page: "../../site/2026-12-02-orca-herdr.html"
---

# Orca와 Herdr, 계층이 다른 두 에이전트 작업 환경 비교와 병행 검증

Orca는 작업마다 git worktree와 에이전트 터미널, 브라우저 탭을 결합하는 데스크톱 IDE이고 Herdr는 임의의 터미널 안에서 에이전트 pane을 유지하고 상태를 추적하는 단일 Rust 바이너리입니다. 동작 계층이 달라 Orca 터미널 내부에 Herdr를 띄워 병행하는 사례도 확인됩니다.

## 요약

작업별 git worktree와 내장 브라우저 및 diff 리뷰를 묶은 데스크톱 IDE Orca와, 임의의 터미널에서 에이전트 pane의 실행과 상태를 유지하는 단일 Rust 바이너리 Herdr를 비교했습니다. 동작 계층이 달라 Orca 터미널 내부에 Herdr를 중첩 구동하는 실제 운용 방식과 마찰 지점까지 함께 검증했습니다.

**판정: 로컬 리뷰는 Orca 단독, 원격 상주는 서버 측 Herdr 권장** 서너 개의 에이전트로 화면과 코드를 함께 다듬는 프런트엔드 개발자라면 Orca 하나로 시작하고, 원격 SSH 서버의 장기 세션을 여러 단말에서 오가야 할 때 서버 측에 Herdr를 두기를 권합니다. Herdr는 격리 환경에서 직접 구동했고 Orca는 문서와 CLI 도움말로 대조했습니다.

### Orca 터미널 내부에 Herdr를 중첩 구동할 때의 4계층 구조

1. **Orca 데스크톱 앱**: 워크트리 단위 코드 diff 리뷰, 내장 브라우저 탭, PR 생성 흐름을 담당합니다.
2. **Orca 내장 터미널 탭**: 표준 xterm.js 터미널이므로 내부 셸에서 `herdr` 클라이언트를 실행할 수 있습니다.
3. **Herdr 백그라운드 서버**: 하위 pane과 프로세스를 보유해 터미널 화면을 분리해도 에이전트 실행을 유지합니다.
4. **개별 에이전트 pane**: `pane report-agent` 보고와 화면 감지로 working, blocked, idle 상태를 사이드바에 올립니다.

### 자주 비교되는 두 멀티에이전트 작업 환경의 계층 차이와 중첩 사례를 점검했습니다

여러 코딩 에이전트를 병렬로 돌릴 때 무거운 통합 데스크톱 앱을 쓸지 가벼운 터미널 멀티플렉서를 쓸지 의견이 갈리며, 아예 Orca 터미널 안에서 Herdr를 띄워 쓰는 사용자들도 있습니다.

코드 diff 검토와 브라우저 화면 확인이 잦은 프런트엔드 개발 관점에서 두 도구의 역할 경계와 병행 시 발생하는 기술적 간섭을 확인했습니다.

*[그림] 단일 워크트리에 에이전트, 브라우저, 터미널, diff를 나란히 둔 Orca 공식 분할 화면입니다.*

*[그림] 좌측 사이드바에 에이전트별 상태를 집계하고 우측에서 세션을 돌리는 Herdr 공식 화면입니다.*

### 데스크톱 통합 IDE와 터미널 런타임으로 위치하는 계층이 서로 다릅니다

Orca는 git worktree마다 터미널과 브라우저 탭, 인라인 diff 리뷰를 묶어 주는 Electron 데스크톱 앱이고, Herdr는 tmux 자리에 위치하되 내부 에이전트 상태를 식별해 사이드바와 소켓 API로 노출하는 네이티브 런타임입니다.

계층이 다르기 때문에 상호 대체뿐 아니라 Orca의 터미널 탭 안에서 `herdr` 클라이언트를 연결하는 상하 중첩 배치가 성립합니다.

*[그림] Orca 단독, Herdr 단독, Orca 터미널 내 Herdr 중첩의 세 가지 배치를 비교한 자체 도식입니다.*

**Orca 1.4.286, 문서 기준**

- Electron 앱과 PTY 유지 백그라운드 데몬 결합
- 워크트리별 인라인 diff 리뷰, 내장 브라우저, Design Mode
- 모바일 앱, 메신저 봇, 예약 자동화 올인원 내장
- 지원 에이전트에 전권 우회 플래그를 기본 부여함

**Herdr 0.9.5, TUI 실측 및 문서**

- 약 22MB 단일 Rust 바이너리에 서버와 TUI 통합
- pane별 상태 집계 및 `agent wait` 소켓 동기화
- 스마트폰에서는 일반 SSH 앱으로 동일 세션 접속
- 에이전트 무래핑 순정 실행, 내장 diff 및 브라우저 없음

### 모의 에이전트 3종으로 상태 전파와 승인 대기 창 오입력 차단 동작을 실증했습니다

해시를 검증한 Herdr 0.9.5 바이너리를 격리 HOME과 가상 터미널에서 띄우고 `pane report-agent`로 working, blocked, idle을 보고하는 스크립트 3종을 구동하자 좌측 사이드바와 상위 워크스페이스 줄에 상태가 즉시 반영되었습니다.

승인 대기 상태인 blocked 에이전트에 `agent prompt`를 보내면 입력을 거부해 자동화 오조작을 막아 주었으며 저수준 `pane send-keys`로 응답을 넘겨 재개 흐름을 확인했습니다.

*[그림] 가상 터미널에서 추출한 실행 화면이며 좌측 하단에 3종 에이전트의 상태가 각각 집계되어 있습니다.*

### 화면을 분리한 8초 동안 백그라운드 실행이 지속되었고 기동 시 외부 조회 2건을 포착했습니다

클라이언트를 분리해 화면이 없는 8초 뒤 재접속하자 내부 작업이 step 9에서 22까지 중단 없이 진행되어 있었고 메모리 점유량도 서버 약 25MB, 클라이언트 약 15MB에 불과했습니다.

별도 사용 통계 설정은 없으나 서버 기동 직후 하위 `curl`을 호출해 `herdr.dev`로 버전 및 감지 규칙 조회 2건을 시도했으며 가짜 래퍼와 설정 옵션으로 차단 가능함을 확인했습니다.

*[그림] 클라이언트 분리 후 재접속한 화면이며 백그라운드 출력과 생성해 둔 워크트리가 그대로 보존되었습니다.*

- 9 → 18 step: 클라이언트 화면을 분리한 8초 동안 백그라운드에서 진행된 단계, 1회
- 1.08 초: `agent wait --until blocked` 호출 후 상태 감지 반환 시간, 1회
- 25,440 KB: 모의 에이전트 3종 구동 중 측정된 Herdr 서버 메모리 RSS, 1회
- 2 건: 서버 기동 직후 가짜 `curl`이 포착해 차단한 `herdr.dev` 조회 수

### 중첩 구동 시 최초 서버를 띄운 터미널의 ORCA 환경변수가 모든 하위 pane에 고착됩니다

Orca 내장 상태 훅이 탭 식별에 사용하는 `ORCA_PANE_KEY` 환경변수가 Herdr 서버를 거칠 때 어떻게 전파되는지 서로 다른 두 모의 변수 값으로 검증했습니다.

1. **모의 값 A로 서버 기동**: `ORCA_PANE_KEY=fake-orca-pane-A` 환경에서 Herdr 백그라운드 서버를 시작했습니다.
2. **모의 값 B로 신규 탭 요청**: `fake-orca-pane-B` 환경을 가진 CLI에서 새 탭 생성을 호출했습니다.
3. **하위 pane에 A 값 고착 확인**: 정화 대상에서 빠진 서버의 A 값이 그대로 상속되고 새 탭의 B 값은 무시되었습니다.

실제 중첩 환경에서는 처음 서버를 깨운 Orca 탭의 키가 다른 워크트리 pane까지 따라붙어 상태 보고가 꼬이게 되며 서드파티 도구 `herdr-in-orca` 역시 동일한 원인을 지목하고 있습니다.

### 공식 내장 통합은 거절되었으며 실제 병행 사용자들은 입력 충돌을 우회하며 씁니다

양쪽 저장소 모두 상호 전용 통합 코드는 넣지 않기로 결정해 공식 연동은 없으나, 터미널 탭 안에서 `herdr`를 직접 띄워 diff 리뷰와 외부 터미널 접속성을 동시에 챙기는 사례들이 이슈로 확인됩니다.

*[그림] 단일 워크트리 안에 터미널, 편집기, 내장 브라우저 탭을 나란히 배치한 Orca 공식 화면입니다.*

- Orca #32268 및 #32566: Herdr 내부 우클릭 시 두 도구의 컨텍스트 메뉴가 겹쳐 표시됨
- Orca #22959: Orca 터미널 내부에서 herdr 기본 접두키와 Shift+Enter가 먹히지 않음
- Orca #23215: Linux 환경 kitty 키보드 프로토콜 활성 시 Ctrl+Space 바이트 누락
- Orca #15502 댓글: 원격 relay 경유 실행 시 다중 줄 붙여넣기가 줄마다 즉시 실행됨
- Orca #38551: Orca 내장 Chat UI 기능이 Herdr 내부 에이전트와 연동되지 않음

### 프런트엔드 작업은 Orca 단독으로 시작하고 원격 장기 세션에만 Herdr를 더하는 편이 낫습니다

Herdr의 경량성과 세션 이동성, Orca의 워크트리 기반 diff 및 브라우저 검증은 각기 강점이 뚜렷하지만 두 도구를 겹치면 상태 표시 이원화와 훅 중복, 마우스 간섭 비용이 발생합니다.

따라서 로컬 화면 작업은 전권 플래그를 조정한 Orca 하나로 처리하고 외부 SSH 단말에서도 붙어야 하는 원격 서버 작업에만 워크트리별 기명 세션으로 Herdr를 두는 구성을 권합니다.

### 중첩 구동 시의 득실 요약, 문서 및 이슈 기준

**장점**

- Orca의 워크트리별 diff 리뷰, 내장 브라우저, PR 흐름을 그대로 활용함
- 동일한 에이전트 세션을 외부 터미널 앱이나 스마트폰 SSH에서도 이어받음
- 수동 실행한 에이전트에 Orca의 기본 전권 우회 플래그가 강제되지 않음

**감수할 점**

- 에이전트 상태 표시가 Herdr 사이드바와 바깥 Orca 탭으로 이원화됨
- 우클릭 메뉴 중복, 접두키 먹통, 원격 붙여넣기 충돌 이슈가 존재함
- 모든 하위 pane이 최초 서버 기동 탭의 `ORCA_*` 변수를 상속함, 모의 검증
- 워크트리 관리와 에이전트 상태 훅 설정이 두 도구 간에 중복됨

### 활용 시나리오

- **레거시 화면 이관 작업을 화면 묶음별 워크트리로 진행할 때** [아이디어]: 내장 브라우저로 화면을 대조하며 인라인 diff 코멘트를 넘기는 흐름이라 Herdr 중첩 없이 Orca 단독 구성이 가장 알맞습니다.
- **밤새 도는 회귀 테스트 수정을 원격 SSH 서버에 맡길 때** [아이디어]: 원격 서버의 Herdr 세션에 작업을 상주시키고 로컬 Orca로는 리뷰만 하며 외출 시 모바일 SSH로 대기 창을 확인하는 구상입니다.
- **자동화 스크립트에서 에이전트의 승인 대기 시점을 감지할 때** [일부 확인]: 모의 에이전트로 `herdr agent wait`가 blocked를 1.08초, idle을 3.06초에 반환함을 확인했으며 Orca는 도움말만 대조했습니다.
- **일반 사내 배포 및 E2E 스크립트에 상태 배지를 붙일 때** [일부 확인]: `pane report-agent` 한 줄로 일반 스크립트도 사이드바 상태 목록에 올리는 방식을 실증했으며 2단계 인증 대기 등에 응용할 수 있습니다.

### 설치 전 확인 사항

- [높음] Orca는 지원 에이전트를 기본 `--dangerously-skip-permissions` 등 전권 플래그로 띄우므로 사내 저장소 작업 전 Settings 내 Agents 설정을 반드시 확인해야 합니다.
- [중간] Orca는 PostHog 익명 통계가 기본 켜져 있고 페어링된 모바일 기기에 호스트 파일 읽기와 터미널 입력 권한이 부여됩니다.
- [중간] Herdr 서버는 기동 시 및 30분마다 `herdr.dev`에 버전과 감지 규칙을 조회하므로 필요 시 설정에서 `version_check`와 `manifest_check`를 `false`로 꺼야 합니다.
- [낮음] 문서상 `herdr integration install claude` 명령은 호스트의 `~/.claude/settings.json` 파일을 직접 수정합니다.

### 격리 HOME에서 Herdr 단독 체험하기

Orca 터미널 안에서 병행할 경우에는 세션 섞임을 막기 위해 워크트리마다 `herdr --session <이름>`을 지정해야 합니다.

```
# 체크섬 검증 후 업데이트 조회를 끄고 격리 HOME에서 실행
curl -fsSL -o herdr https://github.com/herdrdev/herdr/releases/download/v0.9.5/herdr-macos-aarch64
shasum -a 256 herdr     # fb77c223…a7e2 일치 확인
mkdir -p ~/herdr-try/.config/herdr
printf '[update]\nversion_check = false\nmanifest_check = false\n' > ~/herdr-try/.config/herdr/config.toml
chmod +x herdr && HOME=~/herdr-try ./herdr
```

## 세 줄 요약

- **Orca**는 MIT 라이선스에 스타 150,280개를 기록한 데스크톱 앱으로 작업 단위 git worktree와 에이전트 터미널, 내장 브라우저 탭에 더해 diff 리뷰, PR 작성, `orca` CLI, 원격 SSH, 모바일 앱, 자동화 봇까지 통합했습니다. **Herdr**는 Apache-2.0 라이선스에 스타 53,866개를 기록한 단일 Rust 바이너리 런타임으로 백그라운드 서버가 pane을 유지해 화면을 분리해도 에이전트가 계속 실행되며 working, blocked, idle 상태 추적과 소켓 API 기반 에이전트 간 대기 조율을 지원합니다.
- 공식 릴리스의 sha256 해시를 검증한 Herdr 0.9.5 바이너리를 격리 HOME에서 구동해 모의 에이전트 3종의 상태 분리와 1.08초 만의 `agent wait --until blocked` 반환, Ctrl+B q 분리 후 8초 동안의 백그라운드 연속 실행(step 9에서 18 진행)을 실증했습니다. 서버 기동 직후 발생한 `herdr.dev` 대상 업데이트 및 감지 규칙 조회 2건은 래퍼로 차단했으며, 현재 작업 환경으로 사용 중인 Orca는 상태 보호를 위해 CLI 도움말과 공식 문서 기준으로 분석했습니다.
- GitHub 이슈에 Orca 터미널 안에서 Herdr를 사용한다는 실제 보고가 다수 등록되어 있으며 주로 우클릭 컨텍스트 메뉴 중복, 접두키 충돌, 키보드 프로토콜 간섭이 다뤄집니다. 두 도구를 겹쳐 쓰면 Orca의 diff 리뷰와 브라우저에 Herdr의 터미널간 세션 이동이 결합되나 상태 표시 이원화, 기능 중복, `ORCA_*` 환경변수 오상속(모의 값으로 실증)을 감수해야 합니다. 로컬 중심의 프런트엔드 개발자라면 Orca 단독 사용으로 시작하고 원격 SSH 서버의 장기 세션 관리가 필요할 때 서버 측에 Herdr를 추가하는 구성을 권합니다.

> **주의: 2026-12-05 기준 보충 안내**
>
> 본문에서 다룬 Herdr는 현재 Herdr TUI로 불리는 터미널 런타임 본체입니다. 이후 별도의 Herdr 데스크톱 앱 및 iPhone, Android 모바일 앱이 출시되어 변경 사항 패널, 파일 트리, 기본 활성 사용 통계가 포함되었으므로 본문의 모바일 앱 부재, diff 뷰어 부재, 텔레메트리 없음 설명은 TUI 버전에만 해당합니다. 후속 실구동 비교는 [Rex, Orca, Herdr 에이전트 터미널 비교 글](2026-12-06-rex-orca-herdr.html)에서 다룹니다.

> **주의: 이 글은 일부만 직접 실행하고 나머지는 공식 문서와 공개 이슈로 정리했습니다**
>
> Herdr는 공식 바이너리를 격리 HOME과 가상 터미널(pty)에서 구동하되 실제 Claude Code나 Codex 대신 자체 작성한 모의 에이전트 스크립트로 검증했습니다. 현재 작업 호스트로 구동 중인 Orca는 활성 워크트리와 탭 간섭을 막기 위해 읽기 전용인 `orca --help` 출력과 저장소 내 `docs/site` 문서 소스(orca.dev/docs와 동일)만으로 확인했습니다. Orca 내부 Herdr 실행 역시 공개 이슈와 서드파티 보조 도구 분석, 그리고 모의 Orca 환경변수를 주입한 Herdr 실험 결과로 정리했으며 본문 그림은 양쪽 공식 이미지와 자체 구조도 및 텍스트 화면 캡처입니다.

다중 에이전트 조율 도구는 앞서 조직도와 예산을 관리하는 [Paperclip](2026-12-01-paperclip.html)과 공유 스레드 기반의 [OpenAgents](2026-12-01-openagents.html)를 살펴봤습니다. 이번에 비교하는 Orca와 Herdr는 그보다 한 단계 아래에서 에이전트 프로세스와 터미널 작업 공간을 직접 다루는 인프라입니다. 두 도구의 실질적인 역할 차이와 실제로 두 도구를 포개어 쓰는 사용자들의 운용 방식 및 득실을 확인했습니다.

해커뉴스 등 개발자 커뮤니티에서도 두 도구는 단골 비교 대상입니다. Herdr에서 Orca로 완전히 이주했다는 의견(2026-10-01)과 반대로 Orca가 무거워 Herdr로 옮겼다는 의견(2026-10-30), Orca가 VS Code라면 Herdr는 Sublime Text에 가깝다는 비유(2026-07-29)가 공존합니다. 여러 에이전트를 놓치지 않고 병렬 운용한다는 동일한 목표를 서로 다른 계층에서 풀었기 때문이며, 코드 diff 검토와 브라우저 화면 확인 비중이 높은 프런트엔드 업무에서는 어느 계층에 중심을 둘지가 선택 기준이 됩니다.

## 데스크톱 통합 IDE와 터미널 멀티플렉서 런타임의 계층 차이

Orca 공식 문서는 다수의 AI 코딩 에이전트를 나란히 구동하는 데스크톱 IDE를 지향합니다. 작업 하나당 독립 git worktree와 에이전트 터미널, 내장 브라우저 탭을 짝지어 제공하고 diff 줄 단위 리뷰부터 커밋 및 PR 생성까지 앱 내부에서 완결합니다. 터미널 렌더링은 xterm.js 기반이며 백그라운드 데몬이 PTY를 유지해 Cmd-Q로 창을 닫아도 에이전트 프로세스가 보존됩니다.

반면 Herdr는 코딩 에이전트가 상주하는 터미널 워크스페이스 매니저로 정의됩니다. 백그라운드 서버가 pane과 자식 프로세스를 보유하고 터미널 클라이언트가 수시로 연결 및 분리되는 구조로 tmux와 동일한 계층에 위치하되, 각 pane 내부의 에이전트 상태를 식별해 좌측 사이드바에 집계해 준다는 점이 핵심 차별점입니다. Electron 없는 단일 네이티브 바이너리여서 Ghostty, VS Code 내장 터미널, 모바일 SSH 클라이언트 등 어디서나 동일하게 구동됩니다.

따라서 두 도구는 단순 대체재라기보다 상하 계층으로 포개질 수 있습니다. Orca의 터미널 탭 역시 표준 터미널 에뮬레이터이므로 그 안에서 `herdr` 클라이언트를 실행할 수 있으며 세 가지 배치 구성을 도식으로 비교하면 아래와 같습니다.

*[그림] 세 가지 배치 구성 자체 도식입니다. 좌측부터 Orca 단독, Herdr 단독, Orca 터미널 내부 Herdr 중첩 구성이며 추정 표기는 실제 Orca 탭 대신 모의 환경으로 추론한 지점입니다.*

*[그림] Orca의 분할 작업 화면입니다. 단일 워크트리 안에 에이전트 채팅, 내장 브라우저, 개발 서버 터미널, 코드 diff가 나란히 배치되어 있으며 하단의 bypass permissions on 표기는 뒤쪽 보안 절에서 다룹니다. 출처: Orca 공식 README (Split Anything)*

*[그림] Herdr 공식 다크 테마 스크린샷입니다. 좌측 사이드바에 워크스페이스(herdr, pi-extensions)와 에이전트 상태(pi idle, claude working)가 표시되고 우측 pane에서 Claude Code가 실행 중입니다. 라이트 테마 원본이 없어 축소 수록했습니다. 출처: Herdr 공식 레포 assets/screenshot.png*

## 핵심 기능 및 아키텍처 항목별 대조표

각 항목의 확인 근거를 문서 기준, 실행 확인, 코드 확인으로 구분해 명시했습니다. Orca 열은 설치된 1.4.286 CLI 도움말과 main 커밋 ec56b6a 기준 공식 문서를 따랐고 Herdr 열은 `docs/versions/0.9.5` 문서와 실제 격리 구동 결과를 기준으로 작성했습니다.

|  | Orca | Herdr |
| --- | --- | --- |
| 비교 항목 | Electron 데스크톱 앱, PTY 유지 백그라운드 데몬, `orca` CLI 및 헤드리스 `orca serve` 제공, 문서 및 도움말 기준 | 22,536,176바이트 단일 macOS arm64 Rust 바이너리에 서버와 TUI 클라이언트 통합, 실행 확인 |
| 워크트리 관리 | 기본 작업 단위. 시작 ref 지정, `.worktreeinclude` 공유 폴더 지원, 삭제 시 폴더와 브랜치 동시 정리, 문서 기준 | 선택 기능. `herdr worktree create` 명령으로 `~/.herdr/worktrees/<repo>/<branch>`에 생성 후 워크스페이스 연결, 격리 HOME 실행 확인 |
| 에이전트 상태 감지 | OSC 터미널 제목과 자체 설치 훅으로 working, 입력 대기, done, idle 판별. 수동 실행 바이너리는 누락될 수 있어 전용 런처 사용 권장, 문서 기준 | 프로세스 트리 감지, 화면 매니페스트 규칙, 선택형 훅 통합, 에이전트 자체 보고로 working, blocked, done, idle, unknown 구분. 자체 보고 3종 및 상위 워크스페이스 전파 실행 확인 |
| 종료 및 단절 후 지속성 | Cmd-Q 종료, 앱 업데이트, 크래시 시 데몬이 프로세스 유지. OS 재부팅 시에는 레이아웃과 스크롤백만 복원되며 실험적 휴면 기능으로 `claude --resume` 재기동 지원, 문서 기준 | 클라이언트 분리 중에도 서버가 실행 유지, 8초 분리 동안 step 9에서 18 진행 실행 확인. 서버 재시작 시 레이아웃 복원 및 통합 설치 에이전트 대화 자동 재개 기본 활성, 문서 기준 |
| 원격 및 SSH 연동 | 원격 호스트에 경량 relay를 자동 설치해 노트북 절전 시에도 원격 PTY 유지(Keep terminals alive until reset 기본). `orca serve` 및 Cloud VM 레시피 지원, 문서 기준 | `ssh host` 접속 후 `herdr` 실행, 로컬 UI만 쓰는 `herdr --remote host`, 다중 호스트 통합 `herdr machine add` 지원. 원격 미설치 시 확인 후 `~/.local/bin/herdr`에 배포, 문서 기준 |
| 모바일 접근 | iOS 및 Android 베타 앱으로 상태 열람, 응답, Chat UI, 푸시 알림, 커밋 지원. 페어링 기기에 파일 읽기 및 터미널 입력 권한 부여, 문서 기준 | 전용 TUI 버전 모바일 앱 없음, 스마트폰 SSH 앱으로 접속 시 좁은 폭 반응형 TUI 렌더링, 문서 기준 |
| 자동화 및 오케스트레이션 | 예약 프롬프트 Automations, Slack 및 Linear와 GitHub 연동 Bots, 코디네이터와 워커 간 오케스트레이션 내장, 문서 및 도움말 기준 | 0.9.5 내장 스케줄러 없음. CLI의 `agent wait` 및 `agent prompt --wait`로 스크립트 조율, 크론 실행은 외부 플러그인 herdr-automations(MIT, 스타 46개) 활용, 문서 및 GitHub 기준 |
| 프로그래밍 인터페이스 | 28개 그룹, 249줄 분량의 `orca` CLI: `worktree create --agent`, `terminal send/read/wait --for tui-idle`, `orchestration`, 내장 브라우저 제어, `computer` 등, 도움말 확인 | CLI와 1대1 대응하는 Unix 소켓 줄 단위 JSON API: `agent list/wait/prompt`, `pane split/run/read/send-keys`, `pane report-agent`, 이벤트 스트림 및 `herdr --skill` 지침 출력, 실행 확인 |
| 코드 리뷰 및 diff | 내장 diff 뷰어, 변경 줄 인라인 코멘트 에이전트 전달, 커밋 및 PR 초안 작성, 실패 CI 체크 피드백 반환, 문서 기준 | 0.9.5 TUI 내장 diff 리뷰어 없음, 터미널 내부에서 별도 git 및 CLI 도구 실행, 문서 기준 |
| 브라우저 연동 | 워크트리별 내장 브라우저 탭, DOM 요소를 집어 채팅에 첨부하는 Design Mode, `orca tab/click/snapshot` 자동화 제공, 문서 및 도움말 기준 | 내장 브라우저 없음, URL 클릭 시 OS 기본 브라우저 호출 또는 외부 플러그인 전달, 문서 기준 |
| 라이선스 및 스타 | MIT, 스타 150,280개 (2026-12-02) | Apache-2.0, 스타 53,866개 (2026-12-02) |
| 지원 운영체제 | macOS, Windows, Linux 데스크톱 및 iOS, Android 모바일 앱, README 기준 | Linux, macOS, Windows 네이티브 바이너리, 단 Windows는 ConPTY 제약으로 일부 동작 상이, 문서 기준 |
| 에이전트 권한 기본값 | 워크트리 자체를 샌드박스로 간주해 Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox` 등 전권 플래그 기본 적용, Settings 내 Agents에서 변경 가능, 문서 기준 | 별도 래퍼나 권한 플래그 주입 없이 사용자가 입력한 에이전트 명령 원문 그대로 실행, README 기준 |
| 외부 네트워크 통신 | PostHog 익명 사용 텔레메트리 기본 활성, `ORCA_TELEMETRY_DISABLED=1` 또는 `DO_NOT_TRACK=1`로 차단 가능, 문서 기준 미실행 | 별도 사용 통계는 없으나 서버 기동 시 및 30분 주기로 `curl`을 띄워 `herdr.dev/latest.json` 버전과 `herdr.dev/agent-detection/index.toml` 규칙 조회, `[update] version_check` 및 `manifest_check = false`로 차단, 실행 및 코드 확인 |

## 격리 환경과 모의 에이전트로 수행한 Herdr 0.9.5 실구동 검증

Apple M5 Pro macOS 26.6.2 환경에서 Herdr 0.9.5 공식 바이너리를 내려받아 상태 식별, 대기 에이전트 응답 전달, 세션 분리 및 재연결, 내부 환경변수 상속, 외부 발신 시도의 다섯 가지 항목을 순차 검증했습니다. 전체 시나리오는 단일 자동화 스크립트 `work/orca-herdr/scripts/drive.py`로 구동해 `logs/herdr-run.txt`에 원문을 기록했으며 출력 내 로컬 계정명과 호스트명만 동일 길이의 `fbuser` 및 `mymac`으로 치환했습니다.

### GitHub API 해시 대조를 거친 단일 릴리스 바이너리 확보

공식 설치 안내인 `curl -fsSL https://herdr.dev/install.sh | sh`와 `brew install herdr` 대신 2026-10-14 배포된 최신 안정판 v0.9.5의 macOS arm64 단일 바이너리를 작업 폴더로 직접 내려받았으며, 별도 체크섬 파일 대신 GitHub API 메타데이터가 제공하는 자산별 sha256 digest 값과 일치 여부를 대조했습니다.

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

22,536,176바이트 바이너리 수신에 2.0초가 걸렸고 ad-hoc 서명이 적용되어 있었습니다. 저장소 master 브랜치는 2026-11-20 커밋 e8d7d97까지 진행되었으나 정식 릴리스는 0.9.5에 머물러 있고 CHANGELOG의 Unreleased 항목도 비어 있습니다.

### 격리 HOME 구성, 가짜 curl 래퍼 차단, macOS launchd 우회 기동

실행 전 소스 코드를 검토해 세 가지 격리 장치를 구성했습니다. 첫째, 설정과 소켓이 생성되는 `~/.config/herdr` 및 `~/.local/state/herdr` 경로를 가두기 위해 `env -i`로 환경을 비우고 HOME을 `work/orca-herdr/home`으로 지정했습니다. 둘째, `src/update.rs` 코드 확인 결과 외부 HTTP 요청을 모두 하위 프로세스 `curl` 호출로 처리하므로 PATH 최상단에 인자만 기록하고 종료 코드 7을 반환하는 가짜 `curl` 스크립트를 배치해 외부 송신을 원천 차단했습니다.

셋째는 macOS 전용 백그라운드 기동 처리입니다. `src/platform/macos/launchd_spawn.rs` 코드를 보면 클라이언트가 서버를 자동 기동할 때 터미널 앱 종료 시에도 서버를 살려 두기 위해 사용자 GUI launchd 도메인에 `dev.herdr.server.<pid>.<시각>` 일회성 작업을 등록합니다(이슈 herdr#4920 반영, 0.9.5 문서에는 미기재). 호스트 로그인 세션을 건드리지 않기 위해 `herdr server` 데몬을 먼저 직접 띄운 뒤 클라이언트를 연결해 launchd 등록을 우회했습니다.

```
env -i HOME=$W/home PATH=$W/shim:$W/bin:/usr/bin:/bin TERM=xterm-256color \
  HERDR_STARTUP_CWD=$W/demo herdr server &      # 소켓은 0.11초 만에 생김
herdr status
herdr                                          # 112x30 pty, 화면은 pyte로 텍스트로
```

TUI 클라이언트는 Python `pty` 모듈의 112×30 가상 터미널에 붙이고 pyte 0.8.2로 화면 버퍼를 텍스트로 추출했습니다(비공개 상태 질의 시퀀스인 `CSI ? n` 예외만 무시 처리). 최초 접속 시 표시되는 온보딩 카드와 에이전트 통합 설정 창에서는 격리된 PATH 덕분에 pi부터 grok까지 모두 미설치로 표시되었으며 Esc로 닫자 설정 파일에 `onboarding = false` 한 줄만 기록되었습니다.

### 모의 에이전트 3종을 이용한 working, blocked, idle 실시간 상태 집계

실제 LLM CLI 대신 공식 에이전트 연동 문서의 규격에 맞춰 `pane report-agent` 명령으로 자체 상태를 보고하는 bash 스크립트 3종을 작성해 투입했습니다. builder는 1초 주기로 진행 로그를 출력하며 working을 유지하고, deployer는 2초 작업 후 스테이징 배포 승인 프롬프트(y/n)를 띄우며 blocked로 전환되고, helper는 즉시 idle 상태로 대기합니다.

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

*[그림] pyte로 추출한 112×30 Herdr 실행 화면 텍스트입니다. 좌측 하단 agents 영역에 builder, deployer, helper 세 에이전트가 나란히 집계되며 실제 버퍼 색상 속성은 working ● 노랑 #f9e2af, blocked ● 분홍 #f38ba8, idle ○ 초록 #a6e3a1으로 구분되었습니다.*

하위 스크립트가 보고한 blocked 상태가 상위 워크스페이스 행까지 즉시 전파되어 표시되었습니다. 한 가지 유의할 점은 `--agent` 인자로 넘긴 문자열은 UI 표시용 라벨일 뿐이며 수동 실행한 에이전트를 CLI에서 제어하려면 `w1:p2` 같은 pane 식별자를 쓰거나 `agent rename`으로 고유 이름을 별도 부여해야 합니다.

### 승인 대기 에이전트 대상 오입력 방어와 저수준 키 전달 검증

blocked 상태로 멈춘 deployer를 대상으로 `agent prompt`, `agent send-keys`, `pane send-keys` 세 가지 입력 명령의 동작 차이를 차례로 검증했습니다.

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

문서 명세대로 `agent prompt`는 blocked 상태의 에이전트에 프롬프트 주입을 거부해 자동화 스크립트가 사용자 승인 창에 일반 명령어를 오입력하는 사고를 막아 줍니다(반대로 감지가 빗나가 승인 창이 idle로 표시될 수 있으므로 idle 상태만으로 자동 승인하지 말라는 경고도 문서에 명시됨). `agent send-keys` 역시 수동 실행 스크립트에는 `agent_not_ready` 오류를 반환했으며, 저수준 터미널 입력인 `pane send-keys`로 y 응답을 전달하자 3초간의 모의 배포를 마치고 `agent wait`가 정확히 3.06초 만에 완료 반환되었습니다.

### 클라이언트 분리 8초 동안의 무중단 백그라운드 실행 확인

접속 중인 클라이언트에 Ctrl+B와 q 분리 키를 전달해 클라이언트를 종료 코드 0으로 닫은 뒤, 화면이 전혀 연결되지 않은 상태로 8초를 대기하고 새 클라이언트로 재접속했습니다.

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

*[그림] 재접속 직후 캡처한 화면입니다. 분리된 동안에도 builder가 step 22까지 중단 없이 출력을 이어 갔고 앞서 승인 완료된 deployer 로그와 herdr worktree create로 생성한 좌측 feat-a 워크트리도 그대로 유지되었습니다.*

이는 백그라운드 서버 프로세스가 살아 있어 유지되는 런타임 지속성이며 OS 재부팅 등으로 서버 데몬 자체가 내려가면 내부 프로세스도 종료됩니다(문서상 서버 재기동 시 레이아웃 복원 및 통합 에이전트 대화 재개 기능은 이번 실험에서 미실행). Orca 역시 앱 종료 시 데몬이 PTY를 살려 두고 재부팅 시 종료되는 동일한 프로세스 수명 구조를 가지며 차이는 임의의 터미널 에뮬레이터에서 클라이언트를 붙일 수 있는지 여부에 있습니다.

### 서버 최초 기동 터미널의 ORCA 환경변수가 모든 하위 pane에 고착되는 현상

두 도구를 중첩 사용할 때 가장 핵심적인 검증 지점은 환경변수 전파입니다. Orca 터미널은 탭마다 `ORCA_PANE_KEY`, `ORCA_TERMINAL_HANDLE`, `ORCA_AGENT_HOOK_ENDPOINT` 등의 식별 변수를 부여하며 내장 에이전트 훅(`src/main/devin/hook-service.ts`)은 `ORCA_PANE_KEY`를 기준으로 어느 탭의 상태인지 보고합니다. 이를 검증하기 위해 Herdr 서버는 모의 값 `ORCA_PANE_KEY=fake-orca-pane-A` 환경에서 기동한 뒤 다른 값인 `fake-orca-pane-B`를 가진 CLI에서 새 탭을 생성해 내부 pane 환경변수를 출력했습니다.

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

실험 결과는 명확했습니다. `src/pane.rs` 코드는 `TERM_PROGRAM`을 `herdr`로 덮어쓰고 iTerm, WezTerm, Kitty, tmux, Zellij 관련 변수는 정화하지만 `ORCA_*` 변수들은 걸러내지 않아 최초 서버를 띄운 환경의 A 값이 모든 신규 pane에 그대로 상속되었고 새 탭을 요청한 CLI의 B 값은 무시되었습니다. 실제 Orca 환경이라면 최초로 Herdr 서버를 깨운 특정 탭의 식별자가 이후 다른 워크트리에서 연 모든 Herdr pane에 박제되어 엉뚱한 탭에 상태를 덮어쓰거나 탭 종료 후 고아 키가 되는 구조입니다(실제 Orca 탭 연동은 미실행 추정이나, 동일 문제를 해결하기 위해 제작된 서드파티 도구 [92khsang/herdr-in-orca](https://github.com/92khsang/herdr-in-orca)의 `orca-link` README에 정확히 동일한 원인이 기술되어 있음).

### 기동 직후 포착된 외부 조회 시도 2건과 경량 메모리 점유율

1초 주기로 총 26회 실행한 `lsof -nP -i` 감시에서 herdr 본체 프로세스가 직접 연 외부 인터넷 소켓은 0건이었으나, 전면에 배치한 가짜 `curl` 래퍼에 서버 기동 직후 두 건의 외부 호출 시도가 기록되었습니다.

*실행 결과*

```
17:20:25 pid=99124 curl -sfL --retry 3 --connect-timeout 10 --max-time 20 https://herdr.dev/latest.json
17:20:25 pid=99123 curl -sfL --retry 2 --connect-timeout 5 --max-time 15 --max-filesize 262144 https://herdr.dev/agent-detection/index.toml
```

하나는 최신 릴리스 확인(`latest.json`)이고 다른 하나는 에이전트 화면 감지 매니페스트 갱신이며 소스상 30분 주기로 반복됩니다. 신규 버전은 알림만 표시하고 실제 교체는 `herdr update` 수동 실행 시에만 일어나며 감지 규칙은 수신 즉시 무중단 반영됩니다. 폐쇄망이나 사내 환경에서는 `config.toml`에 `[update] version_check = false` 및 `manifest_check = false`를 선언해 완전히 끌 수 있으며 서버 직접 기동 덕분에 `launchctl list` 내 `dev.herdr` 잔존 작업도 0개를 유지했습니다.

재접속 상태에서 `ps`로 측정한 메모리 점유량(RSS)은 서버 25,440KB(CPU 0.2%), 클라이언트 14,752KB(CPU 0.1%)로 매우 가벼웠습니다(실제 LLM 에이전트 메모리 제외). 서버 로그상 pane당 기본 스크롤백 한도는 `pane_scrollback_limit_bytes=10000000`인 약 10MB이며 테스트 종료 후 격리 HOME에 남은 전체 데이터는 설정, `session.json`, 스냅샷 1개, 로그를 합쳐 총 40KB뿐이었습니다.

## CLI 도움말과 공식 문서 소스로 확인한 Orca 1.4.286 구조

현재 실행 중인 호스트 Orca 세션에 영향을 주지 않도록 앱 번들 내 런처인 `orca`의 버전 및 읽기 전용 도움말 출력만 수집해 대조했습니다.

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

출력된 CLI 명령 체계는 28개 그룹, 249줄에 달하며 워크트리, 터미널, 멀티에이전트 오케스트레이션, 내장 브라우저 제어, 데스크톱 GUI 제어, 모바일 에뮬레이터, Slack 및 Gmail과 캘린더 봇 명령까지 포괄합니다. 포커스 전환 없이 새 탭을 여는 `terminal create`(`--command` 지원)와 Herdr의 대기 명령에 대응하는 `terminal wait --for exit|tui-idle`이 제공되며, 원격 서버 모드인 `serve`는 기본 6768 포트에서 localhost, LAN, Tailscale 바인딩을 지원하되 `--grant-desktop-control` 플래그 없이는 원격 클라이언트의 데스크톱 화면 조작을 차단합니다.

공식 문서 소스(구 도메인 onorca.dev/docs는 현재 orca.dev/docs로 리다이렉트됨)에서 확인한 핵심 운영 정책은 다음과 같습니다.

- 일반 Cmd-Q 종료나 자동 업데이트 재시작, 예기치 않은 크래시 후에도 백그라운드 데몬이 활성 에이전트를 유지하며 모든 터미널을 완전히 끄려면 Quit Completely 메뉴를 선택해야 합니다(OS 재부팅 시에는 프로세스가 종료되고 레이아웃과 스크롤백만 복구됨).
- 원격 SSH 워크트리 연결 시 대상 서버에 경량 relay를 자동 배포해 원격 PTY를 유지하므로 기본 설정(Keep terminals alive until reset)에서 노트북 앱을 닫아도 원격 작업이 중단되지 않습니다.
- 에이전트 상태는 OSC 타이틀 시퀀스와 전용 상태 훅(Settings 내 Agents 메뉴 또는 `orca agent hooks status|on|off`로 제어)으로 추적하며 전용 선택기 대신 셸에서 직접 타이핑해 실행한 에이전트는 상태 인식이 누락될 수 있습니다.
- 지원 에이전트 기동 시 워크트리를 격리 단위로 간주해 전권 실행 플래그를 기본 부여하나 git worktree는 단순 디렉터리 분리일 뿐 OS 수준 보안 샌드박스가 아니므로 주의가 필요합니다.
- 모바일 앱 페어링은 엔터프라이즈 읽기 전용이나 저장소별 격리 모델이 아니어서 연결된 스마트폰에서 호스트 파일 열람과 터미널 명령 입력이 모두 가능합니다.
- 미국 리전 PostHog 서버로 익명 사용 통계를 기본 전송하며 프롬프트, 출력, 파일 경로는 제외된다고 명시되어 있고 설정 메뉴나 `ORCA_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1` 환경변수로 비활성화할 수 있습니다.

*[그림] Orca의 워크트리 상단 탭 구성입니다. 단일 워크트리 내부에 에이전트 터미널, 문서 편집기(AGENTS.md), 내장 브라우저 프리뷰가 나란히 통합되어 있습니다. 출처: Orca 공식 문서 사이트 소스 (posters/tab-split.jpg)*

## 업무 성격에 따른 두 도구의 뚜렷한 강점 영역

### 프런트엔드 검증과 리뷰 후반부를 완결하는 Orca의 강점

코드 생성 이후의 시각적 확인과 리뷰 사이클을 단일 창 안에서 끝낼 수 있습니다. 워크트리별 변경 diff에 줄 단위 코멘트를 달아 에이전트로 되돌리고 바로 옆 브라우저 탭의 Design Mode로 화면 요소를 집어 수정을 지시하는 흐름이 매끄럽습니다. 동일 버그에 에이전트 3개를 각기 다른 워크트리로 붙여 경쟁시키는 작업도 간단하며 모바일 앱, 메신저 봇, 스케줄 자동화까지 올인원으로 제공됩니다. 반면 해커뉴스에서는 앱 무게(2026-10-30)와 UI 버그(2026-11-04)를 지적하는 의견도 확인됩니다.

### 저자원 환경과 원격 서버 이동성에 특화된 Herdr의 강점

데몬과 클라이언트를 합쳐 약 40MB 남짓한 메모리로 어떤 터미널 에뮬레이터에서나 즉시 동작합니다. 로컬 터미널, 원격 SSH 세션, 스마트폰 SSH 앱 사이를 tmux처럼 끊김 없이 오가며 에이전트 래핑이나 임의의 전권 플래그 주입 없이 순정 상태 그대로 pane별 상태를 집계하고 `herdr agent explain`으로 판정 근거까지 제시합니다. 차단 상태 오입력을 막는 소켓 조율 API도 견고하나 내장 diff 리뷰어와 브라우저는 제공하지 않습니다.

## Orca 터미널 내부에 Herdr를 중첩 구동하는 운용 방식 검증

### GitHub 공개 이슈와 서드파티 도구로 확인된 실제 병행 사례

실제로 두 도구를 포개어 쓰는 사용자층이 존재하며 관련 근거는 양쪽 GitHub 이슈 트래커와 서드파티 저장소에서 확인됩니다. Reddit은 API가 403을 반환해 제외했고 양 프로젝트 공식 문서 및 소스 코드 내 상호 언급은 0건이었습니다.

| 출처 자료 | 기록 일자 | 보고된 현상 및 논의 내용 |
| --- | --- | --- |
| [Orca #32268](https://github.com/stablyai/orca/issues/32268), 열림 | 2026-10-23 | Orca 터미널 내 Herdr 사용 중 우클릭 시 Herdr 메뉴 위에 Orca 컨텍스트 메뉴가 겹쳐 뜨는 현상 보고 및 우클릭 바인딩 변경 옵션 요청 |
| [Orca #32566](https://github.com/stablyai/orca/issues/32566), 중복 닫힘 | 2026-10-23 | 원격 SSH 서버의 herdr를 Orca 터미널에서 조작할 때 이중 우클릭 메뉴 발생. 유일한 우회책인 `ui.mouse_capture = false` 적용 시 좌클릭 포커스와 드래그 분할선 조절까지 불능이 되어 마우스 보고(DECSET 1000/1002/1003) 활성 앱에 우클릭 양보 제안 |
| [Orca #38551](https://github.com/stablyai/orca/issues/38551), 열림 | 2026-11-05 | 최신 버전에서 Herdr 내부 우클릭 중복 재발 및 Orca 내장 Chat UI와 Herdr 병행 불가 현상 보고 |
| [Orca #22959](https://github.com/stablyai/orca/issues/22959), 열림 | 2026-09-26 | Orca 터미널 안에서 herdr 기본 접두키 및 Shift+Enter 입력이 전달되지 않는 단축키 충돌 보고 |
| [Orca #23215](https://github.com/stablyai/orca/issues/23215), 열림 | 2026-09-26 | Linux용 Orca 1.4.212에서 kitty 키보드 프로토콜 활성 시 Ctrl+Space 바이트가 누락되어 herdr, tmux, emacs 조작이 막히는 버그 |
| [Orca #15502](https://github.com/stablyai/orca/issues/15502) 댓글 | 2026-09-26 | Orca 원격 워크스페이스 relay 위 zsh에서 herdr 0.9.1 실행 시 다중 줄 붙여넣기가 줄 단위로 개별 실행되는 현상(12시간 strace 추적에서 bracketed paste 시퀀스 0회 포착) |
| [Herdr #3438](https://github.com/herdrdev/herdr/issues/3438), 닫힘 | 2026-08-31 | 실행 환경이 Orca 터미널(TERM=xterm-256color)로 기재된 제보로 Claude Code 스피너 특정 프레임이 일시 idle로 오인된 사례 |
| [Orca #10397](https://github.com/stablyai/orca/issues/10397), 미채택 닫힘 | 2026-07-24 | Orca 내부 멀티플렉서로 Herdr를 통합해 외부 Ghostty 등에서 `herdr --session orca`로 동일 터미널을 공유하자는 기여자 제안 및 미병합 PR #10384 |
| [Herdr 토론 #1490](https://github.com/herdrdev/herdr/discussions/1490) | 2026-07-23 | 서버 런타임은 개방되어 있으나 특정 상위 래퍼 전용 통합 코드는 본체에 넣지 않겠다는 메인테이너 공식 입장 |
| 서드파티 보조 도구 | 2026-10 | Herdr pane 내부 에이전트 상태를 올바른 Orca 탭으로 중계하는 MIT 라이선스 스타 0개 프로젝트 [92khsang/herdr-in-orca](https://github.com/92khsang/herdr-in-orca) `orca-link` 및 Herdr 터미널을 Orca 워크트리 탭으로 단방향 미러링하는 MIT 라이선스 스타 0개 플러그인 [Little-Z7/herdr-orca-mirror](https://github.com/Little-Z7/herdr-orca-mirror) |

양쪽 메인테이너 모두 공식 내장 통합은 거절한 상태이며 이슈 #10397 미채택 및 토론 #1490 답변으로 확인됩니다. 병행 사용자들은 일반 터미널 탭에서 `herdr`를 직접 띄우고 마찰 지점을 설정이나 소형 래퍼로 우회하고 있습니다. 주변 생태계 도구로는 MIT 라이선스 Go 기반 스타 46개 크론 실행기인 [DnzzL/herdr-automations](https://github.com/DnzzL/herdr-automations)와 스타 797개를 기록한 macOS 14+ 네이티브 GUI 콘솔 [missuo/herdrm](https://github.com/missuo/herdrm)이 있으며, 후자는 PolyForm Noncommercial 1.0.0 비영리 라이선스라 GitHub상 NOASSERTION으로 표시되고 공식 Herdr GUI 출시로 개발 중단 가능성이 언급되어 있습니다.

### 문서와 이슈를 바탕으로 정리한 병행 구성 절차, 미실행

아래 구성법은 호스트 보호를 위해 실제 Orca 탭에서 실행하지 않고 공식 문서와 이슈 기록을 종합해 정리한 절차입니다.

**로컬 워크트리별 세션 분리:** Orca 워크트리의 터미널 탭(Cmd-T)에서 인자 없이 `herdr`를 실행하면 사용자 전역 단일 기본 세션에 연결되어 서로 다른 워크트리 탭들이 동일한 화면을 공유해 버립니다. 따라서 반드시 워크트리 이름에 맞춰 `herdr --session <이름>`으로 세션을 분리해야 합니다.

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

**원격 SSH 서버 상주 구성:** Orca의 SSH 원격 워크트리 터미널 안에서 `herdr --session api`를 기동하면 원격 서버에 Orca relay와 Herdr 서버가 함께 상주합니다. 노트북을 닫아도 작업이 지속되고 외출 시 스마트폰 SSH 앱으로 원격 `herdr`에 직접 붙어 대기 중인 pane에 응답할 수 있습니다(원격 서버 미설치 시 수동 배치 또는 `herdr --remote`의 `~/.local/bin/herdr` 자동 설치 활용).

**충돌 완화용 권장 설정, 아이디어:** 바깥 Orca 탭 제목 덮어쓰기를 막으려면 빈 문자열 시 외부 타이틀을 건드리지 않는 Herdr의 `ui.window_title = ""` 옵션을 지정하고, 사내망에서는 업데이트 확인 두 항목을 끕니다. `ORCA_*` 변수 오상속을 막으려면 최초 Herdr 서버를 Orca 외부 일반 터미널에서 먼저 띄워 두거나 `orca-link` 보조 도구를 연결합니다.

### 중첩 구성으로 얻는 실질적 이점

- **Orca의 시각적 리뷰와 프리뷰 유지:** 파일시스템의 워크트리 폴더 자체는 동일하므로 내장 diff 줄 코멘트, 브라우저 탭, Design Mode, PR 생성 흐름은 그대로 작동합니다.
- **외부 터미널과의 자유로운 세션 공유:** 기여자 제안 #10397이 의도했던 대로 동일한 에이전트 세션을 상황에 따라 Orca 탭, 외부 Ghostty 에뮬레이터, 모바일 SSH 앱에서 번갈아 열어 볼 수 있습니다.
- **소켓 기반 에이전트 간 대기 조율 추가:** Herdr 스킬을 부여받은 에이전트가 인접 pane에 보조 에이전트를 띄우고 `agent wait`로 완료나 승인 대기 시점까지 정확히 동기화할 수 있습니다.
- **단일 탭 내 다중 에이전트 집약:** 상단 Orca 탭 개수를 늘리지 않고도 단일 탭 화면 안에서 복수의 에이전트와 개발 서버를 분할 배치하고 좌측 사이드바에서 상태를 한눈에 봅니다.
- **에이전트 수동 승인 게이트 보존:** Herdr pane 내부에서 사용자가 직접 실행한 `claude`에는 Orca의 기본 전권 우회 플래그가 붙지 않으므로 위험 명령 실행 전 승인 대기와 blocked 알림이 정상 작동합니다.

### 중첩 구성 시 감수해야 할 네 가지 마찰과 한계

- **상태 알림 지점의 이원화와 오상속 위험:** 개별 에이전트 상태는 Herdr 내부 사이드바에만 갇히고 바깥 Orca 탭 타이틀은 이번 실험처럼 `mymac.local: demo` 같은 호스트 및 워크스페이스 문자열로 덮여 상태 배지가 작동하지 않을 가능성이 높습니다(추정). 반대로 Orca 상태 훅이 켜진 에이전트를 Herdr 안에서 띄우면 앞서 실증한 서버 기동 탭의 `ORCA_PANE_KEY` 상속 때문에 엉뚱한 탭에 상태가 표시되거나 오류가 날 수 있습니다.
- **양쪽 도구의 기능 및 훅 설정 중복:** 워크트리 생성, 화면 분할, 알림, 세션 복원, 상태 훅이 모두 겹칩니다. 특히 `herdr integration install claude`는 `~/.claude/settings.json`과 `hooks/herdr-agent-state.sh`를 수정하고 Orca 역시 `orca agent hooks` 체계를 별도 운영하므로 단일 에이전트에 두 계층의 훅이 중복 실행될 수 있습니다.
- **마우스 우클릭 및 특수 단축키 간섭:** 공개 이슈로 확인된 #32268, #32566, #38551의 이중 우클릭 메뉴, #22959의 접두키 먹통, #23215의 kitty 키보드 Ctrl+Space 누락, #15502의 원격 다중 줄 붙여넣기 오류가 대표적입니다. 실제 구동에서도 Herdr 클라이언트가 마우스 보고 1000, 1002, 1003, SGR 1006과 포커스 이벤트, bracketed paste, kitty 키보드 시퀀스 `CSI >7u`를 모두 활성화했으며 Orca 고유의 링크 팝오버나 이미지 칩 기능도 개별 pane 단위로는 분리되지 않는 구조로 추정됩니다.
- **Orca 상위 에이전트 관리 기능 이탈:** 자동 휴면 및 재개, 세션 히스토리, 이슈 #38551에 보고된 내장 Chat UI, 모바일 앱의 에이전트 전용 뷰는 Orca 런처로 띄운 에이전트를 전제로 하므로 Herdr 내부 pane 에이전트는 관리 대상에서 빠집니다, 일부 추정.
- **미세한 이중 메모리 및 스크롤백 점유:** 모의 에이전트 기준 약 25MB의 서버와 15MB의 클라이언트 메모리, 그리고 pane당 최대 약 10MB의 스크롤백 버퍼가 추가되며 바깥 Orca 터미널 스크롤백에는 TUI 전체 재렌더링 화면이 중복 적재됩니다(다만 에이전트 본체 메모리 대비 체감 비중은 미미함).

## 검증으로 확인한 강점과 아쉬운 점

### 확인한 강점

- Herdr의 자체 상태 보고 프로토콜이 매우 간결합니다. `pane report-agent` 한 줄 호출만으로 임의의 셸 스크립트를 사이드바의 정식 에이전트로 등록하고 워크스페이스 단위 blocked 경보까지 띄울 수 있었습니다.
- blocked 상태인 에이전트에 `agent prompt` 전송을 원천 차단해 자동화 루프가 사용자 승인 프롬프트를 오조작하는 사고를 기본 방어합니다.
- 세션 분리 후 무중단 실행이 tmux 수준으로 확실하며 단일 바이너리와 40KB의 설정 및 상태 파일만으로 동작해 시스템 흔적이 극히 적습니다.
- Orca의 공식 문서 체계가 투명하고 상세합니다. 종료 유형별 프로세스 생존 범위부터 기본 전권 실행 플래그, 텔레메트리 수집 제외 항목까지 명확히 공개되어 있습니다.

### 아쉬운 점과 한계

- Herdr 서버가 기동 즉시 별도 인앱 안내 없이 외부 `herdr.dev` 도메인으로 버전 및 매니페스트 조회 2건을 발신합니다(설정 파일로 비활성 가능).
- macOS에서 자동 서버 기동 시 사용자 launchd 도메인에 일회성 작업을 등록하는 동작이 소스 코드와 변경 이력에만 있고 0.9.5 공식 문서에는 누락되어 있습니다.
- 수동으로 띄운 스크립트 에이전트에 상위 명령인 `agent send-keys`가 `agent_not_ready`를 반환해 저수준 `pane send-keys`를 써야 했습니다.
- 호스트 작업 환경 보호를 위해 Orca 측 기능과 실제 중첩 조작은 직접 구동하지 못하고 CLI 도움말 및 문서, 공개 이슈 분석으로 갈음했습니다.

> **주의: 업무용 PC 도입 전 반드시 점검할 보안 및 환경 설정**
>
> Orca는 기본값으로 Claude에 `--dangerously-skip-permissions`, Codex에 `--dangerously-bypass-approvals-and-sandbox` 같은 전권 플래그를 붙여 실행하므로 사내 저장소 작업 전 반드시 Settings 내 Agents의 실행 인자를 수정해야 합니다(문서 기준). 페어링된 모바일 기기에 호스트 파일 열람과 터미널 입력 권한이 열린다는 점도 유의해야 합니다. Herdr는 기동 시 및 30분 주기로 `herdr.dev`에 외부 요청을 보내고 `herdr integration install claude` 실행 시 호스트 `~/.claude/settings.json`을 변경하며, 두 도구를 포개어 쓸 때는 최초 서버 기동 탭의 `ORCA_*` 환경변수가 모든 하위 pane에 상속됩니다.

## 실무 활용 시나리오와 조합 가이드

### 레거시 화면 현대화 시 화면 묶음별 워크트리 병렬 리뷰, 아이디어

구형 화면과 신규 화면을 나란히 띄워 시각적 차이와 코드 diff를 반복 대조하는 프런트엔드 이관 작업에는 Orca 단독 구성이 가장 효율적입니다. 화면 그룹별로 워크트리를 나누고 내장 브라우저 탭과 인라인 diff 코멘트로 수정 지시를 완결할 수 있어 별도로 Herdr를 겹칠 필요가 없습니다(사전 전권 플래그 해제만 필수).

### 장시간 회귀 테스트 수정을 원격 SSH 서버에 상주시키기, 아이디어

수 시간씩 걸리는 대규모 테스트 수정 루프는 원격 개발 서버의 Herdr 세션에 띄워 두고 로컬 노트북의 Orca에서는 SSH 워크트리로 연결해 코드 리뷰만 수행하는 분업 구상입니다. 외출 중에는 가벼운 모바일 SSH 앱으로 원격 `herdr`에 접속해 blocked 상태인 승인 대기 창만 처리할 수 있습니다(단 Orca 자체 relay도 원격 세션을 유지하므로 외부 터미널 접속 경로가 필요할 때만 추가).

### 빌드 및 배포 자동화 스크립트에서 에이전트 상태 전환 대기하기, 일부 확인

모의 에이전트 실험에서 `herdr agent wait <pane> --until blocked`가 1.08초, `--until idle`이 3.06초 만에 정확히 이벤트를 감지해 반환됨을 실증했습니다. 에이전트가 사용자 판단을 요청할 때 사내 알림을 보내는 래퍼 구성에 바로 쓸 수 있으며 Orca 환경에서는 `orca terminal wait --for tui-idle` 명령이 동일한 역할을 맡습니다(Orca 측은 도움말만 확인).

### 일반 사내 테스트 및 배포 스크립트를 에이전트 상태 사이드바에 통합하기, 일부 확인

모의 에이전트 구현에서 확인했듯 `"$HERDR_BIN_PATH" pane report-agent` 호출 한 줄만 넣으면 일반 셸 스크립트도 사이드바에 working, blocked, idle 배지로 표시됩니다. E2E 테스트 도중 2단계 인증 입력 대기 구간에서 blocked를 보고하게 해 두면 다수의 터미널 중 개입이 필요한 창을 즉시 식별할 수 있으며 `HERDR_ENV=1` 조건문을 걸면 일반 터미널에서는 무해하게 건너뜁니다.

## 검토 결론과 권장 선택 순서

동시에 서너 개의 에이전트를 운용하는 프런트엔드 개발자라면 워크트리 관리, 줄 단위 diff 리뷰, 내장 브라우저가 하나로 묶인 Orca 단독 환경으로 시작하기를 권합니다, 도입 직후 전권 실행 플래그와 텔레메트리 설정부터 점검. 반면 에디터 없이 가벼운 순수 터미널 환경을 선호하거나 원격 SSH 서버의 세션을 여러 단말에서 자유롭게 붙였다 떼어야 할 때는 Herdr가 적합합니다. 두 도구를 굳이 중첩해 쓰겠다면 워크트리별 `herdr --session <이름>` 분리를 원칙으로 삼고 우클릭 메뉴 및 환경변수 간섭을 감안해 해당 탭의 Orca 측 상태 표시는 포기하는 편이 현실적입니다.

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
| 환경 | macOS 26.6.2, Apple M5 Pro, uv 기반 Python 3.13, pyte 0.8.2, 헤드리스 캡처용 Playwright 1.63.0, 분석 세션은 Orca 내부 Claude Code Opus 5.5 |
| Herdr | 공식 v0.9.5 릴리스 바이너리 `herdr-macos-aarch64`, GitHub API digest와 일치한 sha256 `fb77c223…a7e2`, 22,536,176바이트 수신 2.0초 소요. 참조 클론은 master e8d7d97 (2026-11-20), 62MB |
| Orca | 호스트 설치본 1.4.286 `/Applications/Orca.app` 읽기 전용 도움말만 실행. 참조 클론은 main ec56b6a (2026-12-02), 479MB, 문서 경로 `docs/site/content/docs` |
| 라이선스 및 스타 | Orca MIT 및 스타 150,280개, Herdr Apache-2.0 및 스타 53,866개 (2026-12-02 GitHub API) |
| 실험 소요 시간 | 전체 자동화 드라이버 1회 실행 약 31초, 서버 소켓 준비 0.11초 및 화면 연결 대기 4초 포함 |
| 외부 네트워크 감시 | 1초 간격 26회 `lsof` 감시 기준 herdr 직접 인터넷 소켓 0개, 가짜 `curl` 래퍼가 차단한 기동 직후 조회 시도 2건: `herdr.dev/latest.json` 및 `herdr.dev/agent-detection/index.toml` |
| 폴더 밖에 남은 것 | 없음, 기존 공용 `~/.cache/uv` 외 호스트 파일 변경 없음, 전후 launchd `dev.herdr` 작업 0개 확인, 토론 페이지 조회용 `/tmp` 임시 파일 즉시 삭제 완료 |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/orca-herdr`: 바이너리 `bin/` 22MB, 격리 HOME 40KB, 데모 저장소 124KB, 원본 및 계정 마스킹본 `logs/redacted/`를 포함한 `logs/`, 이미지 `shots/` |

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

이미지 출처: `shots/orca-split-anything.jpg`는 stablyai/orca MIT 저장소의 공식 README 포스터 `docs/assets/readme-features/split-anything.poster.jpg`이고, `shots/orca-tab-split.jpg`는 공식 문서 소스 `docs/site/public/docs/posters/tab-split.jpg`이며, `shots/herdr-screenshot.jpg`는 herdrdev/herdr Apache-2.0 저장소의 `assets/screenshot.png` 원본 1920px PNG를 라이트 테마 부재로 1280px JPEG로 축소한 파일입니다. 배치 구조도와 실행 화면 텍스트 캡처 2장은 직접 제작했으며 전체 목록은 `work/orca-herdr/image-sources.txt`에 기록했습니다.
