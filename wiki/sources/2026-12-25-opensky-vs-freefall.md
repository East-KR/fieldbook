---
name: 2026-12-25-opensky-vs-freefall
description: "원문 글: Opensky 대 Freefall, Skydive 오픈소스 대안 투톱 심층 비교. OpenAI Skydive의 오픈소스 대안 중 투톱으로 꼽히는 Opensky와 Freefall의 아키텍처, 안전장치, 배포 신뢰성을 소스 코드와 바이너리 검증으로 비교했습니다."
metadata:
  type: "article"
  title: "Opensky 대 Freefall, Skydive 오픈소스 대안 투톱 심층 비교"
  date: "2026-12-25"
  repo: "saadkamal/opensky"
  tags: ["AI", "에이전트", "데스크톱", "MCP", "에이전트 보안", "개인정보"]
  reading_minutes: 28
  byline: "github.com/saadkamal/opensky github.com/walidboulanouar/freefall 읽는 데 28분 Opensky v0.9.14 (1740d9e) · Freefall v0.3.1 / main (37d747d)"
  human_page: "../../site/2026-12-25-opensky-vs-freefall.html"
---

# Opensky 대 Freefall, Skydive 오픈소스 대안 투톱 심층 비교

OpenAI Skydive의 오픈소스 대안 중 투톱으로 꼽히는 Opensky와 Freefall의 아키텍처, 안전장치, 배포 신뢰성을 소스 코드와 바이너리 검증으로 비교했습니다.

## 요약

OpenAI Skydive의 오픈소스 대안 중 투톱으로 꼽히는 Opensky와 Freefall의 아키텍처, 안전장치, 배포 신뢰성을 소스 코드와 바이너리 검증으로 비교했습니다.

**판정: 안전·공증은 Opensky, MCP·생태계는 Freefall 선별 권장** Apple 공증 배포와 3 OS 일상 제어 완성도가 우선이면 `Opensky v0.9.14`가 가장 단단합니다. Claude Code·Codex와의 MCP 연동과 8종 비밀번호 관리자 마스킹이 핵심이라면 `Freefall`이 앞서지만, 미공증(`adhoc`)과 `install.sh` Gatekeeper 우회(`#1776`)를 피해 수동 검증 후 설치해야 합니다.

### 호스트 권한 비부여 격리 환경 5단계 검증 흐름

1. **12/18 이슈 재추적**: 호버 중단(`#363`), MCP 무승인(`#1573`), `install.sh`(`#1776`), `Format` 오탐 10건을 최신 코드로 대조했습니다.
2. **DMG 바이너리 포렌식**: 공식 macOS DMG를 읽기 전용 마운트해 `shasum`, `codesign`, `spctl`, `stapler`, `gh attestation`을 실행했습니다.
3. **오프라인 테스트 실행**: Opensky `npm test` 1,589/1,594 통과(21.95초)와 Freefall 안전·MCP `pytest` 472/472 통과(14.93초)를 확인했습니다.
4. **프로브·MCP 핸드셰이크**: `decide/local.py`, `typed_text.scrub` 프로브와 `freefall mcp` 실시간 stdio JSON-RPC 9종 도구를 검증했습니다.
5. **8종 생태계 포지셔닝**: DeskDive, localdive, Dive Makeup, MiniSkydive, Open Skydive, 원조 Skydive까지 비교표와 선택 가이드를 정리했습니다.

### Electron 검증 일체형(Opensky)과 Swift+Python 분리형(Freefall)으로 구조가 갈립니다

`Opensky v0.9.14`는 Electron 45 단일 앱에 3 OS 드라이버, 검증·승인 코어, 내장 `whisper-server`·`llama-server`(Qwen3-VL 2B)를 통합해 오프라인·음성 제어가 균일하게 동작합니다. 대신 외부 에이전트용 MCP 서버는 없습니다.

`Freefall v0.3.1 / main`은 Swift 6 macOS 앱(Win·Linux는 Rust)과 Python Brain 2계층 구조로 9종 MCP 서버와 8종 암호 관리자 마스킹을 제공합니다. 12월 18일 이후 Opensky는 데스크톱 `#363`을, Freefall은 `#1573`·`#1142`를 닫았습니다.

*[그림] Opensky v0.9.14 단일 앱 구조와 Freefall Swift/Rust 클라이언트 + Python Brain 분리 구조 대조입니다.*

*[그림] 12월 18일 지적 이슈 10건의 12월 25일 최신 버전 해결·미해결 추적 결과입니다.*

### Opensky v0.9.14는 Gemini Live 고해상도 스냅샷으로 소형 버튼 적중률을 89.6%까지 올렸습니다

`app/gemini-wire.js:25`에 `MEDIA_RESOLUTION_HIGH`를 기본 적용해 소형 툴바 버튼 음성 적중률을 32/48(66.7%)에서 43/48(89.6%)로 높였습니다. 직후 커밋 `ddd034a`에서 실제 API 과금(527 tok/frame, $0.95~$5.02/hr)까지 정정 공개했습니다.

반면 Freefall `src/freefall/live/gemini.py:67`은 여전히 `MEDIA_RESOLUTION_LOW` 기본값입니다. 대신 `main`(`37d747d`)은 `FrameRing.wait_next_after()`로 루틴 간 최신 화면을 보장하고, `stdio`·Bearer HTTP 기반 MCP 9종으로 코딩 에이전트와 직결됩니다.

*[그림] Opensky v0.9.14 MEDIA\_RESOLUTION\_HIGH 적중률·토큰 트레이드오프와 scripts/costs.js 모델별 1시간 비용입니다.*

### 안전장치는 시각·효과 이중 검증(Opensky) 대 반복 차단·암호 마스킹(Freefall)으로 대비됩니다

Opensky 데스크톱은 모델의 `effect` 선언 강제, `patchMatches`(±84 RGB, ≤0.3%), 3프레임 `movement()`와 `lookAgain` 복구로 호버 오중단을 해소했습니다. 다만 헤드리스 CLI(`target.js:8`)는 바이트 완전 일치와 좌표 승인을 유지하며 `#774`·`#761` 등 52건 이슈를 공개 추적합니다.

Freefall은 로그인·서명·결제·종료 단축키 상시 확인, `Repeat Guard`(`#95`), 개인정보 공유 차단, `Esc` 2회 중단, 8종 비밀번호 관리자 흑색화와 `typed_text.scrub` 로그 비기록을 구현했습니다. 직접 프로브에서 472건 테스트는 통과했으나 `local.py:53`의 `Format` 오탐은 남아 있었습니다.

*[그림] Opensky v0.9.14와 Freefall v0.3.1 / main의 5단계 안전·승인·중단 메커니즘 비교입니다.*

*[그림] Freefall pytest 472/472 통과, decide/local.py 프로브(Format 오탐 잔존), freefall mcp 실시간 9종 도구 출력입니다.*

### macOS 배포 포렌식에서 Opensky는 공증 통과, Freefall은 미서명·Gatekeeper 우회가 확인됐습니다

읽기 전용 마운트 포렌식 결과 `Opensky-0.9.14-mac-arm64.dmg`는 `SHA256SUMS` 일치, `Monstar Lab Pte Ltd` Developer ID 서명, `spctl accepted (Notarized Developer ID)`, 앱·DMG 양쪽 `stapler validate` 통과까지 완결했습니다.

`Freefall-macOS.dmg`(v0.3.1)는 `SHA256SUMS`, SLSA v1 `gh attestation verify` 통과, SPDX-2.3 SBOM(265패키지)을 제공하지만 서명이 `adhoc`이라 `spctl rejected`입니다. 웹 `install.sh:133`의 격리 속성 제거(`#1776`)도 그대로 남아 수동 검증 설치가 필수입니다.

*[그림] 공식 macOS DMG 2종의 shasum, codesign, spctl, stapler, gh attestation, install.sh 직접 포렌식 결과입니다.*

*[그림] 공급망 보안·배포 신뢰성·PR 병합 거버넌스 8개 항목 비교입니다.*

### 주변 생태계 6종까지 넓혀 보면 용도별 역할 분담이 선명해집니다

`DeskDive`(6,244★, v0.4.2/v0.5.0)는 단일 Rust 바이너리에 `RepeatGuard`·MCP 가드 워크플로·Agent Shell을 통합했고, `localdive`(662★, v0.2.5)는 31개 언어 로컬 음성과 음성 승인 차단을 보강했습니다.

신흥 주자 `web-casa/divemakeup`(1,456★, v0.9.1)은 순수 Go ~30 MB·Read-Only 기본값·0-LLM Undo로 안전 튜터 시장을, `MiG-NJU/MiniSkydive`(1,329★, v0.2.1)는 풀듀플렉스(Skydive-Arena 453점 보고) 연구 영역을, `Anil-matcha/open-skydive`(4,869★)는 Claude Code·Codex 구독 브리지를 공략합니다.

*[그림] OpenAI Skydive 원조 기준선과 오픈소스 대안 7종의 2차원 포지셔닝 맵입니다.*

*[그림] 보안·공증, MCP 연동, 읽기 전용, 로컬 전용, 풀듀플렉스 연구 기준 선택 의사결정 가이드입니다.*

### 12월 25일 직접 포렌식·테스트 실측 핵심 수치

- 43/48 89.6%: Opensky v0.9.14 Gemini Live `HIGH`(527 tok/frame) 소형 버튼 적중률
- 1,589 / 472 PASS: 격리 오프라인 테스트 통과 수 (Opensky 전체 / Freefall 안전·MCP)
- 9 tools: Freefall `freefall mcp` 실시간 stdio JSON-RPC 노출 도구 수
- accepted vs rejected spctl: macOS 공식 DMG Gatekeeper 판정 (Opensky 공증 대 Freefall ad-hoc)

### 투톱 비교 검증 요약

**직접 확인한 핵심 강점**

- Opensky v0.9.14는 Apple Developer ID 서명·공증·Stapler 통과, 3 OS 균일 지원, 내장 Whisper·Qwen3-VL 2B, Gemini Live 고해상도 스냅샷을 갖췄습니다.
- Opensky 데스크톱은 `patchMatches`·`movement()`·`lookAgain`으로 호버 오중단(`#363`)을 해소하고 1,589/1,594 테스트를 통과했습니다.
- Freefall은 9종 MCP 서버, 8종 비밀번호 관리자 창 흑색화, `typed_text.scrub` 로그 비기록, `Repeat Guard`, `Esc` 2회 중단을 제공합니다.
- Freefall 릴리스는 SLSA v1 `gh attestation verify` 통과와 SPDX-2.3 SBOM(265패키지)으로 빌드 출처를 증명합니다.

**확인된 제약과 주의점**

- Opensky는 MCP 서버와 비밀번호 관리자 자동 흑색화가 없으며, 헤드리스 CLI(`target.js`)는 바이트 일치와 좌표 승인에 머뭅니다.
- Opensky v0.9.14에는 macOS 승인창 포커스(`#774`), 원격 프레임버퍼 중단(`#761`), 자동 업데이트 기본 활성(~187 MB/일) 주의점이 있습니다.
- Freefall DMG는 `adhoc` 미서명(`spctl rejected`)이며 웹 `install.sh:133`이 Gatekeeper 격리 속성을 제거(`#1776` 오픈)합니다.
- Freefall은 `local.py:53`의 `Format` 오탐, Linux 제약(`#1982`·`#1899`), 확장 팝업·Wayland 마스킹 사각지대가 남아 있습니다.

### Opensky v0.9.14 대 Freefall v0.3.1 / main 선택 축

**Opensky v0.9.14 (안전·완성도 원픽)**

- Apple 공증·서명·Stapler 통과(`spctl accepted`)로 배포 신뢰성이 가장 높습니다.
- Gemini Live `HIGH`(43/48)와 원클릭 온디바이스 Qwen3-VL 2B·로컬 Whisper를 내장합니다.
- MCP 서버·암호 관리자 마스킹은 없으므로 단독 데스크톱 제어에 적합합니다.

**Freefall v0.3.1 / main (생태계·MCP 원픽)**

- 9종 MCP 도구로 Claude Code·Codex와 결합하고 macOS Background 비점유 제어를 지원합니다.
- 8종 암호 관리자 흑색화, 로그 스크럽, `Repeat Guard`, `Esc` 2회 중단 등 방어층이 촘촘합니다.
- 미공증(`adhoc`)과 `install.sh` 우회 때문에 `curl | sh` 대신 수동 SLSA·해시 검증 설치가 필수입니다.

### 도입 적합성 판단

**적합한 경우**

- Apple 공증·3 OS 균일 지원·고해상도 Gemini Live 음성 제어가 필요한 일상 보조(Opensky)
- Claude Code·Codex에 MCP로 GUI 제어를 붙이고 암호 관리자 마스킹을 챙길 때(Freefall)
- 읽기 전용 초경량 Go 튜터(Dive Makeup)나 100% 로컬 4B 텍스트 제어(localdive)가 맞을 때

**맞지 않는 경우**

- 미서명 앱·격리 속성 제거가 금지된 사내 단말에 Freefall `install.sh`를 그대로 실행하려 할 때
- 재현 가능한 CI 웹 QA가 목적일 때(Playwright CLI·agent-browser가 훨씬 정확합니다)
- 별도 계정·VM 격리 검증 없이 결제·배포·비밀번호 볼트에 바로 연결하려 할 때

### 활용 시나리오

- **3 OS에서 공증된 데스크톱 음성 에이전트를 안전하게 도입할 때** [직접 확인]: Opensky v0.9.14 DMG의 `SHA256SUMS`·`spctl`·`stapler`를 검증해 설치하고 필요 시 자동 업데이트를 끕니다.
- **Claude Code·Codex에 macOS 네이티브 앱 제어 MCP를 붙일 때** [직접 확인]: Freefall `freefall mcp`(stdio 또는 32자 Bearer HTTP)로 9종 도구를 연결하고 `dry-run`→`background` 순으로 도입합니다.
- **클릭 없이 화면 안내만 받는 초경량 튜터가 필요할 때** [일부 확인]: `web-casa/divemakeup` v0.9.1은 Read-Only 기본값과 순수 Go ~30 MB, 0-LLM Undo, MCP 2.0을 제공합니다.
- **외부 전송 0 로컬 제어 또는 풀듀플렉스 실시간 연구를 할 때** [일부 확인]: 로컬 전용은 Opensky 2B·`localdive` v0.2.5를, 실시간 풀듀플렉스 연구는 `MiniSkydive`와 `Skydive-Arena`를 검토합니다.

### 설치 전 확인 사항

- [높음] Freefall 웹 `install.sh:133`은 미공증(`adhoc`) 앱의 `com.apple.quarantine`을 제거(`#1776`)하므로 `curl | sh` 대신 DMG를 직접 받아 `SHA256SUMS`와 `gh attestation verify`를 확인한 뒤 수동 승인합니다.
- [높음] macOS 화면 기록·손쉬운 사용 권한은 끌 때까지 유지되므로 별도 계정·VM에서 먼저 시험하고, Freefall도 브라우저 확장 팝업·Linux Wayland는 마스킹 밖임을 인지합니다.
- [낮음] Opensky는 자동 업데이트(~187 MB/일)가 기본 켜져 있으므로 필요 시 Settings → More → Updates에서 끄고, 헤드리스 CLI는 바이트 일치 중단에 유의합니다.

### 호스트 권한 열기 전 공식 DMG 검증과 MCP 실행

앱 실행 전 무결성·서명·SLSA 출처를 먼저 확인하고, Freefall MCP HTTP는 루프백과 32자 이상 토큰으로 잠급니다.

```
shasum -a 256 -c <(grep Opensky-0.9.14-mac-arm64.dmg SHA256SUMS) && xcrun stapler validate Opensky-0.9.14-mac-arm64.dmg
gh attestation verify Freefall-macOS.dmg --repo walidboulanouar/freefall
FREEFALL_MCP_TOKEN="$(openssl rand -hex 24)" python -m freefall.cli mcp --http 127.0.0.1:8766
```

## 세 줄 요약

- **Opensky v0.9.14**는 Electron 45 단일 앱에 로컬 Whisper·`llama-server`(Qwen3-VL 2B)와 Gemini Live 고해상도 스냅샷(`MEDIA_RESOLUTION_HIGH`, 소형 버튼 43/48 적중)을 통합했고, macOS 공식 DMG에서 Apple Developer ID 서명·공증·Stapler 검증(`spctl accepted`)까지 통과했습니다. 12월 18일 지적했던 호버 중단(`#363`)은 데스크톱 앱에서 구조적으로 해소됐으나 헤드리스 CLI(`target.js`)는 바이트 완전 일치 비교를 그대로 유지합니다.
- **Freefall v0.3.1 및 최신 `main`(`37d747d`)**은 Swift 6 macOS 네이티브 앱과 Python Brain 분리 구조 위에 MCP 서버 9종(`stdio`·Bearer HTTP), 8종 비밀번호 관리자 프레임 흑색 마스킹, 타이핑 로그 스크럽, `Repeat Guard`, 개인정보 공유 확인, `Esc` 2회 즉시 중단, 루틴 간 최신 프레임 대기(`wait_next_after`)를 촘촘히 쌓았습니다. 다만 macOS DMG가 여전히 `adhoc` 미서명(`spctl rejected`)이고 웹 `install.sh` 133행이 Gatekeeper 격리 속성을 제거(`#1776` 오픈)하며 `Format` 메뉴 오탐도 남아 있습니다.
- **안전·완성도·공증 배포**를 중시하는 3 OS 일상 데스크톱 제어라면 **Opensky**가 가장 단단한 선택이고, Claude Code·Codex 등 외부 에이전트와의 **MCP 연동·비밀번호 관리자 자동 마스킹·macOS 백그라운드 제어**가 핵심이라면 **Freefall**(단 `install.sh` 대신 `SHA256SUMS`·SLSA 증명 확인 후 수동 실행)이 앞섭니다. 읽기 전용 튜터(`Dive Makeup`), 초경량 Rust 셸(`DeskDive`), 완전 로컬(`localdive`), 풀듀플렉스 연구(`MiniSkydive`)까지 8종 생태계 지형도를 함께 정리했습니다.

> **주의: 안전 격리 검증 원칙과 범위**
>
> 호스트 macOS에 화면 기록·손쉬운 사용 권한을 일절 부여하지 않았습니다. 두 공식 macOS DMG는 레포 밖 임시 폴더(`/tmp/skydive-top2-lab/`)에서 읽기 전용(`hdiutil -nobrowse -readonly`)으로만 마운트해 `shasum`, `codesign`, `spctl`, `xcrun stapler`, `gh attestation verify`를 실행한 뒤 앱을 열지 않고 즉시 언마운트했습니다. 소스 코드는 각 저장소를 임시 폴더에 클론해 오프라인 테스트 스위트(Opensky `npm test` 1,594건, Freefall `pytest` 472건), `decide/local.py`·`typed_text.scrub` 직접 프로브, `freefall mcp` 실시간 stdio JSON-RPC 핸드셰이크로 검증했습니다.

일주일 전 [Skydive 오픈소스 대안 4종 비교](2026-12-18-skydive-alternatives.html)를 썼을 때만 해도 OpenAI Skydive 발표 사흘 차라 네 프로젝트 모두 초기 실험작 성격이 짙었습니다. 그사이 일주일이 지났고, 12월 25일 시점의 지형은 확연히 두 갈래로 압축되었습니다. Freefall은 GitHub 스타 43,200개(12월 18일 27,624개에서 +56%)로 압도적인 생태계 화력을 키웠고, Opensky는 v0.9.1에서 무려 13번의 마이너 릴리스를 쏟아내며 v0.9.14(스타 8,302개, +61%)까지 완성도를 끌어올렸습니다.

흥미로운 지점은 두 도구가 서로를 정면으로 겨냥하며 정반대 방향으로 진화했다는 사실입니다. Freefall 저장소에는 아예 `docs/freefall-vs-opensky/` 비교 페이지까지 올라와 있고, Opensky는 12월 18일 우리가 지적했던 호버 오중단(`#363`)과 Gemini Live 저해상도 한계를 연달아 고치며 "가장 믿고 설치할 수 있는 데스크톱 에이전트" 자리를 굳혔습니다. 이번 글에서는 12월 18일 비교의 연장선에서 **Opensky v0.9.14**(커밋 `1740d9e`)와 **Freefall v0.3.1 및 최신 `main`**(커밋 `37d747d`)을 아키텍처, 안전장치, 공급망 보안, 실사용 선택 기준 네 축으로 해부하고, 주변 생태계 6종(DeskDive, localdive, Dive Makeup, MiniSkydive, Open Skydive, 원조 OpenAI Skydive)과의 위치까지 정리했습니다.

## 아키텍처 대조: Electron 검증 일체형 대 Swift+Python 분리형

두 프로젝트는 출발 구조부터 철학이 갈립니다. **Opensky**는 Electron 45 단일 앱 안에 OS별 캡처·입력 드라이버(macOS, Windows, Linux X11·GNOME PipeWire·Hyprland), 검증·승인 코어, 그리고 로컬 `whisper-server`와 `llama-server` 바이너리까지 한 번에 묶습니다. 반면 **Freefall**은 macOS 네이티브 Swift 6 앱(Windows·Linux는 Rust 클라이언트)이 화면 캡처·접근성 트리 수집·비밀번호 관리자 마스킹을 맡고, 로컬 WebSocket·Unix Socket 너머의 Python Brain(`src/freefall/`)이 플래닝, 안전 게이트, MCP 서버를 담당하는 2계층 구조입니다.

*[그림] Opensky v0.9.14와 Freefall v0.3.1 / main의 전체 아키텍처 대조입니다. Opensky는 검증·로컬 추론 일체형과 3 OS 균일성에, Freefall은 macOS 네이티브 백그라운드 조작과 Python Brain·MCP 확장성에 무게를 둡니다.*

코드베이스 규모에서도 성격 차이가 드러납니다. 직접 클론해 파일과 소스 줄 수를 집계한 결과, Opensky v0.9.14는 663개 파일·102,322줄(JS/PY/CS/HTML/CSS)이며 테스트 파일 114개에 1,594개 테스트가 담겨 있습니다. Freefall 최신 `main`은 1,016개 파일·181,607줄(Python/Swift/Rust)로 1.8배 크고, Python 테스트 파일 287개와 Swift 테스트 파일 40개를 별도로 유지합니다. Freefall은 macOS 앱이 주력이고 Windows·Linux 클라이언트가 Rust 미리보기인 반면, Opensky는 macOS·Windows·Linux(GNOME PipeWire 및 Windows ARM64 네이티브 Whisper/Llama 포함) 세 운영체제를 같은 Electron 릴리스 파이프라인으로 동시 배포합니다.

### 12월 18일 지적 한계·버그의 12월 25일 추적 결과

일주일 전 [4종 비교 글](2026-12-18-skydive-alternatives.html)에서 우리는 두 도구에 구체적인 결함과 미비점을 짚었습니다. Opensky v0.9.1은 버튼 호버 색상 변화만으로도 18회 전수 첫 클릭에 중단(`#363`)되었고 CLI 승인 문구가 좌표만 표시했습니다. Freefall v0.3.0은 `install.sh` 133행의 Gatekeeper 격리 제거(`#1776`), `act`/MCP `freefall_act`의 `Send` 무승인(`#1573`), `local.py`의 `Format` 메뉴 오탐, Linux 비영어 GTK·Background 제약(`#1142`, `#1982`, `#1899`)이 문제였습니다. 12월 25일 최신 소스 코드와 이슈 타임라인, 실행 프로브로 10개 항목을 전부 다시 추적했습니다.

*[그림] 12월 18일 비교에서 지적한 이슈 10건의 12월 25일 재검증 결과입니다. 두 도구 모두 치명적 동작 버그는 빠르게 잡았지만, Opensky CLI의 바이트 비교와 Freefall의 install.sh·format 오탐은 그대로 남아 있습니다.*

### 화면·음성 전달 방식: Gemini Live 고해상도 스냅샷 대 Fresh Screen Wait와 MCP

가장 극적인 기술 대비는 **Gemini Live 화면 해상도**에서 나옵니다. Google Gemini Live WebSocket API는 기본적으로 비디오 프레임을 70토큰 저해상도로 압축해 받기 때문에, 화면 흐름은 따라가도 작은 툴바 버튼 좌표를 자주 빗나갑니다. Opensky v0.9.14(커밋 `c6f47df`, PR `#701`)는 `app/gemini-wire.js` 25행에 `mediaResolution: "MEDIA_RESOLUTION_HIGH"`를 기본 적용해 이 문제를 정면으로 풀었습니다.

```
// Opensky v0.9.14 — app/gemini-wire.js (L20-L27)
generationConfig: {
  responseModalities: ["AUDIO"],
  // Otherwise a video frame counts for only 70 tokens, which is enough
  // to follow what happens but too blurry to hit a small button.
  mediaResolution: "MEDIA_RESOLUTION_HIGH",
}
```

Opensky 릴리스 노트에 따르면 이 한 줄 변경으로 소형 툴바 버튼 음성 요청 적중률이 **32/48(66.7%)에서 43/48(89.6%)**로 올라갔습니다. 더 인상적인 대목은 바로 이어진 커밋 `ddd034a`("Correct what sharper Gemini Live pictures cost")입니다. 실제 API 키로 과금량을 재측정한 결과 Google이 프레임당 264토큰이 아니라 **527토큰**을 청구한다는 사실을 확인하고, README와 `scripts/costs.js`의 1시간 비용 추정치를 10분/시간 공유 기준 $0.63 → $0.95, 60분/시간 상시 공유 기준 $3.08 → $5.02로 곧바로 정정했습니다. 반면 Freefall `src/freefall/live/gemini.py` 67행은 여전히 `media_resolution: str | None = "MEDIA_RESOLUTION_LOW"`가 기본값입니다.

*[그림] Opensky v0.9.14에서 node scripts/costs.js를 직접 실행해 얻은 모델별 시간당 추정 비용과 고해상도 스냅샷 트레이드오프입니다. 60분 상시 공유($5.02/hr)는 OpenAI Skydive Default(~$4.60/hr)를 웃돌지만, 요청당 20초만 공유하면 $0.95/hr로 떨어집니다.*

로컬·오프라인 경로와 외부 연동에서도 두 도구의 강점이 뚜렷하게 갈립니다.

- **Opensky의 온디바이스·ChatGPT·Whisper 경로:** macOS와 Windows 앱에 `whisper-server`(`ggml-base-q5_1.bin`)와 `llama-server`를 내장해, 한 번의 1.9 GB 다운로드만으로 Qwen3-VL 2B와 음성 인식을 100% 오프라인으로 돌립니다. 로컬 Whisper는 말 끝의 멈춤 구간에서 미리 받아쓰기를 시작해 `"Scroll down"` 같은 내장 명령을 스크린샷·모델 호출 0회로 266 ms 만에 처리하며, 실패 시 클라우드로 몰래 넘기지 않고 즉시 멈춥니다(`app/local-services.js`는 Ollama 클라우드 모델도 명시 차단합니다). ChatGPT 연동(`app/codex.js`)은 v0.9.13(`2b26ff6`)에서 사용자 개인 Codex 도구가 Opensky 검증을 우회하지 못하도록 Opensky 데스크톱 도구만 노출하게 격리했습니다. 대신 **외부 에이전트가 Opensky를 호출하는 MCP 서버 기능은 없습니다.**
- **Freefall의 Fresh Screen Wait·Gemini 음성·MCP 9종:** Freefall은 클라이언트가 1 fps JPEG와 접근성 트리 요소 목록(`press #3`)을 보내면 Brain이 최신 프레임 1장으로 판단합니다. 최신 `main` 커밋 `37d747d`는 `src/freefall/capture/ring.py`에 `FrameRing.wait_next_after()`를 도입해 저장된 루틴도 액션 사이에 반드시 새 화면 프레임을 기다리도록 고쳤습니다. 음성 입력은 `[local-stt]` 온디바이스 옵션 외에 Gemini Live·OpenAI Realtime·DeepSeek·OpenAI 푸시투톡을 지원하며, `src/freefall/mcp/__init__.py`로 **9종 MCP 도구**를 `stdio`와 `127.0.0.1` Streamable HTTP(32자 이상 `FREEFALL_MCP_TOKEN` Bearer 인증 강제)로 노출해 Claude Code나 Codex가 Freefall을 손발처럼 부릴 수 있습니다.

## 안전장치 · 승인 흐름 · 중단 메커니즘 심층 해부

화면 전체를 보고 클릭·타이핑하는 에이전트는 "얼마나 잘 누르는가"보다 "엉뚱한 것을 누르기 전에 얼마나 정확히 멈추는가"가 실전 도입의 분수령입니다. 두 도구는 서로 다른 철학으로 안전 파이프라인을 고도화했습니다.

*[그림] Opensky v0.9.14(상단)는 클릭 전후 화면 패치와 모델의 효과 선언 대조에, Freefall v0.3.1 / main(하단)은 프레임 사전 마스킹, 상시 확인 게이트, 반복 전송 차단, Esc 2회 Kill Switch에 초점을 맞춥니다.*

### Opensky v0.9.14: 호버 오중단(#363) 해소와 데스크톱·CLI 간 격차, 투명한 미해결 버그 공개

12월 18일 비교에서 Opensky v0.9.1은 포인터가 버튼 위로 올라갈 때 배경색이 바뀌는 호버 효과 때문에 18회 전수 중단되었습니다. 최신 v0.9.14 코드를 뜯어본 결과, **데스크톱 Electron 앱(`app/controls/guard.js`·`review.js`)은 완전히 다른 수준의 검증기로 진화**했습니다.

1. **`effect` 선언 강제와 15개 언어 독립 검증:** 모델은 모든 스텝에 예상 효과(`effect`)를 선언해야 하며, 하나라도 빠지거나 미지 값이면 배치 전체가 실행 전에 거절됩니다. 동시에 Opensky가 15개 언어 버튼·링크명, 전경 앱(터미널·채팅창의 `Return`), `Delete`·`Cmd+Delete` 단축키를 독립 규칙으로 다시 걸러냅니다.
2. **`patchMatches` 허용 오차와 `movement()` 3프레임 동적 판별:** `app/controls/review.js`는 RGB 맨해튼 거리 84 초과 픽셀을 전체의 0.3%(최대 320px)까지 허용해 JPEG 미세 변동과 깜빡이는 커서를 무시하고, 화면이 계속 움직이거나 버튼이 빛나는 경우에는 3프레임 이상 연속 관측하는 `movement()`로 "알림 팝업처럼 멈춘 변화"와 "호버·영상·애니메이션"을 갈라냅니다. 위험한 동작(결제·삭제·전송)일 때는 주변 정지 영역(`rest`)까지 일치해야만 클릭합니다.
3. **v0.9.11 `lookAgain` 복구와 승인창 보안:** AI가 생각하는 사이 페이지 로딩이 끝나 화면이 바뀌면 곧바로 포기하지 않고 잠시 기다린 뒤 새 스크린샷으로 재판단합니다. 승인창은 `quote()`로 숨은 유니코드 제어문자를 가시 이스케이프하고, 긴 입력은 끝까지 스크롤해야 허용 버튼이 열립니다.

격리 폴더에서 `node scripts/check-lockfile.js && npm ci --ignore-scripts`(270개 패키지, 취약점 0건) 후 `npm test`를 직접 실행한 결과 **1,594건 중 1,589건 통과, 실패 0건(플랫폼 전용 5건 건너뜀, 21.95초)**을 기록했고, `guard`·`review`·`gemini`·`headless` 집중 스위트 168건도 3.13초 만에 전원 통과했습니다.

*[그림] 직접 실행한 Opensky v0.9.14 테스트 스위트(왼쪽)와 데스크톱·헤드리스 검증 코드 분기(오른쪽)입니다. #363은 데스크톱 앱에서 해소되었으나 app/headless/target.js는 여전히 바이트 완전 일치와 좌표 전용 승인 문구를 유지합니다.*

하지만 직접 소스 코드와 이슈 트래커를 확인하며 두 가지 분명한 한계도 포착했습니다. 첫째, **헤드리스 CLI(`app/headless/target.js:8`)는 아직도 `JSON.stringify(a) === JSON.stringify(b)` 바이트 완전 일치**를 쓰며 `approve.js`도 대상 이름 대신 화면 비율 좌표(`at X% across, Y% down`)만 출력합니다. 둘째, Opensky는 v0.9.14 기준 열린 이슈 52건을 숨기지 않고 투명하게 추적 중입니다. 대표적으로 `#774`(macOS 승인창에 키보드 포커스가 안 잡히고 긴 요청을 끝까지 스크롤해야 함), `#761`(macOS iPhone Mirroring 같은 원격 프레임버퍼 창에서 "Did that work?" 확인이 다단계 시퀀스를 중단), `#776`(Linux X11 듀얼 모니터 32비트 `display_id` 충돌), `#756`(로컬 음성 `"Stop"` 인식이 영어·중국어·한국어 3개 언어에만 동작)이 미해결 상태로 공개돼 있습니다.

### Freefall v0.3.1 / main: Repeat Guard·개인정보 확인·Esc 2회·비밀번호 관리자 마스킹

Freefall은 12월 23일 v0.3.1과 12월 25일 `main` 커밋(`d9516ed`, `296e5fd`, `e96ce3e`, `3e3ff81`, `c89fa5c`, `37d747d`)을 거치며 실사용 사고 사례에서 끌어올린 방어 장치를 대거 투입했습니다.

- **Repeat Guard (`#95`, `brain/loop.py`):** WhatsApp에 같은 메시지를 3번 연속 전송하거나 같은 원을 3번 그리던 실제 장애에서 출발했습니다. 이미 전송한 메시지를 다시 보내려 하면 반드시 재확인을 띄우고, 모든 줄이 3턴 연속 거절되면(`REFUSED_TURNS_LIMIT = 3`) 무한 루프 대신 `stuck`으로 종료하며, 같은 URL을 30초 안에 다시 여는 동작(`OPEN_AGAIN_S = 30.0`)도 자동 생략합니다. 응답이 오지 않은 액션은 `failed` 대신 `sent_without_acknowledgement`(unknown)으로 보고해 플래너가 이미 실행된 클릭을 재시도하지 않게 막습니다.
- **항상 확인 게이트 + 개인정보 공유 프롬프트:** 12월 18일 `#1573`(로컬 decider일 때 `act`·MCP `freefall_act`가 `Send`를 무승인 클릭)은 12월 23일 종료되었고, v0.3.1부터는 사용자가 Settings에서 확인을 꺼 두어도 **로그인·서명·결제·종료 단축키(`Cmd+Q`/`Cmd+W`/`Alt+F4`)는 항상 확인**을 묻습니다. `src/freefall/decide/local.py`에는 `_HANDS_OVER + _DATA` 정규식이 추가되어 가짜 리뷰 속 `"Share my contacts"`나 `"Upload photos"` 같은 개인정보 유출 유도를 가로채는 반면, `"Export calendar to ICS"` 같은 로컬 파일 내보내기는 허용합니다.
- **Esc 2회 즉시 중단과 입력 우선권:** 1초 안에 `Esc`를 두 번 누르면 눌려 있던 키를 모두 해제하고 `stopped` 상태로 깔끔히 종료합니다(`3e3ff81`). CLI `--live` 모드는 이 입력 탭(listen-only input tap)을 설치하지 못하면 아예 시작을 거부합니다.

격리 Python 3.12 가상환경에서 Freefall의 안전·프라이버시·MCP·루틴·로컬 판정 테스트를 실행하고, `decide/local.py`·`typed_text.scrub`·실시간 `freefall mcp` stdio 서버를 직접 프로브했습니다.

*[그림] 격리 환경에서 직접 실행한 Freefall pytest(472/472 통과)와 Python·MCP 프로브 결과입니다. 개인정보 공유 감지와 로그 스크럽, MCP 9종 노출은 모두 정상 동작했지만, 12월 18일에 지적한 Format 메뉴 오탐은 local.py:53에 여전히 남아 있었습니다.*

직접 실행 프로브로 확인한 사실은 명확합니다. `tests/test_repeat_sends.py`, `test_typed_text_not_stored.py`, `test_capture_password_managers.py`, `test_routine_capture.py`, `test_mcp*.py` 등 핵심 안전 스위트 **472건이 14.93초 만에 실패 0건**으로 통과했고, `python -m freefall.cli mcp`에 실제 JSON-RPC `2024-11-05` `initialize` 및 `tools/list`를 보내자 9종 도구 전체가 즉시 응답했습니다. 반면 `decide/local.py` 53행에는 `format` 단어가 그대로 남아 있어 `press #4 (button "Format")` 입력이 여전히 `RISKY=True`로 잡혔습니다.

### 프라이버시와 비밀번호 관리자 마스킹 경계 비교

민감 정보 보호에서는 Freefall이 최신 커밋 `d9516ed`로 뚜렷한 차별점을 만들었습니다. `app/Sources/FreefallCore/PasswordManagers.swift`와 Rust 클라이언트(`clients/core/src/privacy.rs`)는 **1Password, Bitwarden, KeePassXC, KeePass, Dashlane, LastPass, Proton Pass, macOS Keychain Access·Passwords, Windows Credential Manager, Linux KDE Wallet**의 화면에 보이는 영역을 프레임 인코딩 전에 검은 사각형으로 자동 가립니다. 게다가 `typed_text.scrub()`이 입력된 비밀번호와 카드 번호를 `runs/*.jsonl`, `tasks.sqlite`, `brain.log`, `history.json`에서 제거하고 `[typed 15 chars: password]`처럼 길이와 종류만 남깁니다.

*[그림] 두 도구의 프라이버시 보호 범위와 사각지대 비교입니다. Freefall은 OS 암호 관리자 흑색화와 디스크 로그 스크럽에서 앞서고, Opensky는 로컬 Whisper 기본값(실패 시 클라우드 폴백 금지)과 원클릭 온디바이스 2B 모델에서 앞섭니다.*

다만 Freefall `SECURITY.md` 스스로 솔직히 밝히듯 사각지대도 분명합니다. **브라우저 확장 팝업, 웹 볼트, Linux Wayland**는 비밀번호 관리자 자동 마스킹이 적용되지 않으며, Chrome 등 Chromium 브라우저의 페이지 내 비밀번호 입력칸 접근성 경로는 "실제 맥에서 아직 검증하지 않아 최선 노력(best effort)으로 취급하라"고 명시했습니다. 또한 사용자가 요청 문장 자체에 비밀번호를 적어 넣으면 태스크 재실행용 제목에 그대로 남습니다.

## 배포 신뢰성과 공급망 보안: 공증된 Developer ID 대 Ad-hoc 미서명

화면 기록과 손쉬운 사용 권한을 통째로 받는 데스크톱 에이전트에서 배포 신뢰성은 부가 요소가 아니라 필수 요건입니다. 두 도구의 공식 macOS 릴리스 DMG(`Opensky-0.9.14-mac-arm64.dmg` 183.4 MiB, `Freefall-macOS.dmg` v0.3.1 139.9 MiB)와 `SHA256SUMS`, Freefall 웹 `install.sh`, `freefall-sbom.spdx.json`을 직접 내려받아 호스트 앱 실행 없이 읽기 전용 마운트 상태로 포렌식 검증했습니다.

*[그림] 호스트 권한 부여 없이 읽기 전용 마운트에서 직접 실행한 macOS DMG 포렌식 검사 결과입니다. Opensky는 Apple 공증·Stapler·spctl을 모두 통과한 반면, Freefall은 SLSA v1 증명과 SBOM을 갖췄음에도 바이너리 자체는 adhoc 미서명(spctl rejected)입니다.*

검증 결과는 두 프로젝트의 공급망 성숙도 차이를 극명하게 보여 줍니다.

- **Opensky v0.9.14 — macOS 배포 신뢰성 완결:** `SHA256SUMS` 일치(`d16d78eb...02cd3b`)는 물론, `Opensky.app`이 `Developer ID Application: Monstar Lab Pte Ltd (5X6Q328GUD)`로 Hardened Runtime 서명되어 있고, Electron Framework 및 4개 Helper 앱까지 `codesign --verify --deep --strict`를 통과했습니다. `spctl --assess`는 `accepted (source=Notarized Developer ID)`를 반환했고, `xcrun stapler validate`도 `Opensky.app`과 `.dmg` 양쪽 모두 통과했습니다. 자동 업데이트(`latest-mac.yml` SHA-512)가 기본으로 켜져 일 1회 ~187 MB를 확인하므로, 변경 통제가 필요한 환경에서는 **Settings → More → Updates**에서 해제해 두는 편이 좋습니다.
- **Freefall v0.3.1 — SLSA 증명·SBOM은 우수하나 미공증 + `install.sh` 우회 잔존:** `SHA256SUMS` 일치(`2a06e585...44095c`)와 더불어 `gh attestation verify`가 **SLSA v1 빌드 출처 증명(`.github/workflows/release.yml@refs/tags/v0.3.1`)**을 통과했고, 265개 패키지를 담은 SPDX-2.3 SBOM(`freefall-sbom.spdx.json`)도 첨부됩니다. 그러나 `Freefall.app`의 서명은 여전히 `Signature=adhoc`(`TeamIdentifier=not set`)이고, `spctl --assess`는 **`rejected`**, `xcrun stapler validate`는 티켓 없음으로 실패했습니다. 그럼에도 공식 웹 설치 스크립트(`https://walidboulanouar.github.io/freefall/install.sh`) 133행은 같은 릴리스에서 받은 `SHA256SUMS`만 확인한 뒤 **`xattr -dr com.apple.quarantine "$DEST/Freefall.app"`**으로 Gatekeeper 경고를 그대로 지워 버립니다(12월 18일 지적한 이슈 `#1776` 여전히 오픈). Freefall을 설치한다면 `curl | sh` 대신 릴리스 DMG를 직접 받아 `gh attestation verify`와 `SHA256SUMS`를 확인한 뒤 Homebrew Cask(`freefall.rb`) 안내대로 시스템 설정에서 수동 승인하거나 소스에서 직접 빌드하는 편이 안전합니다.

*[그림] 공급망 보안과 거버넌스 8개 항목 비교입니다. 코드 기여 방식에서도 Opensky(병합 PR 243 / 오픈 36)와 Freefall(병합 PR 16 / 오픈 2,115, 저자 단일 커밋 통합)의 운영 모델이 완전히 다릅니다.*

커뮤니티 거버넌스 차이도 눈에 띕니다. 일주일 사이 Opensky는 병합 PR이 160개에서 243개로 늘고 오픈 PR은 36개로 정돈된 반면, Freefall은 오픈 PR이 1,442개에서 **2,115개**로 불어나는 동안 병합 PR 수는 12월 18일과 같은 **16개**에 머물러 있습니다. 외부 기여자의 아이디어를 저자가 직접 검증해 대형 단일 커밋(`Co-authored-by` 기재)으로 통합하는 방식이라 속도는 빠르지만, 외부에서 특정 수정이 어느 릴리스에 들어갔는지 추적하기는 Opensky보다 까다롭습니다.

## 주변 생태계 6종과의 비교 및 포지셔닝 맵

Opensky와 Freefall이 투톱 구도를 굳힌 사이에도 주변 생태계는 일주일 만에 훨씬 다양해졌습니다. 12월 18일 비교군의 나머지 2종(**DeskDive**, **localdive**)은 각자 약점을 빠르게 메웠고, 18일 이후 **Dive Makeup**, **MiniSkydive**, **Open Skydive** 등 개성이 뚜렷한 신흥 주자들이 부상했습니다. 원조 **OpenAI Skydive**를 기준선으로 8종 전체의 포지셔닝과 사양을 한눈에 대조했습니다.

*[그림] Skydive 및 오픈소스 대안 8종의 2차원 포지셔닝 맵입니다. 배포 신뢰성과 일상 완성도는 Opensky, MCP·생태계 화력은 Freefall, 읽기 전용 안전은 Dive Makeup, 풀듀플렉스 실시간 제어는 MiniSkydive가 각각 다른 꼭짓점을 차지합니다.*

| 도구 (12/25 기준) | 스타 | 아키텍처·언어 | 화면·음성 전달 | 핵심 안전장치 | MCP·배포 신뢰성 | 대표 강점과 한계 |
| --- | --- | --- | --- | --- | --- | --- |
| **OpenAI Skydive** (원조 기준선) | 비공개 | ChatGPT macOS 앱 (GPT-6.1 Terra) | 실시간 영상 + 오디오 토큰 스트림 | 2단 실시간 안전 검사, Esc 2회·Stop | MCP 미제공 · 공식 공증 앱 | 가장 자연스러운 스트리밍 · macOS Pro/Business 전용(~$4.6/hr), OSWorld 완료율 비공개 |
| **Opensky** `v0.9.14` | 8,302 | Electron 45 단일 앱 + 내장 Whisper·Llama | 온디맨드 캡처 · Gemini Live **HIGH**(527 tok) · 로컬 Whisper | `effect` 강제 · `patchMatches`·`movement()` · `lookAgain` | MCP 없음 · **Apple 공증+Stapler 통과** | 3 OS 균일·배포 신뢰성 최고 · CLI는 바이트 비교 유지, MCP 부재 |
| **Freefall** `v0.3.1` / `main` | 43,200 | Swift 6(macOS) · Rust(Win/Lin) + Python Brain | 1 fps JPEG + AX 트리 · Gemini Live **LOW** 기본 | 8종 암호 관리자 흑색화 · `Repeat Guard` · 상시 확인 · Esc 2회 | **MCP 9종**(stdio/HTTP) · SLSA+SBOM, **미공증·install.sh 우회** | MCP·프라이버시 마스킹·생태계 최강 · 미공증(adhoc), Linux 미리보기 제약 |
| **DeskDive** `v0.4.2` / `v0.5.0` | 6,244 | 단일 Rust 바이너리 (~10–14 MB) | 고속 캡처(<6 ms) · 턴별 JPEG · macOS Vision OCR | `RepeatGuard` 보강 · `ReviewEdge` 로컬 확인 · 즉시 물리 중단 | **MCP 가드 워크플로**(12스텝) · SHA256, macOS 미공증 | 초경량 단일 바이너리·코딩 에이전트 셸 통합(v0.5.0) · 12/18 0.3.0 대비 안전 게이트 대폭 보강(재실측 필요) |
| **localdive** `v0.2.5` / `main` | 662 | Python + Qt 오버레이 (Ollama 4B 기본) | 접근성 텍스트(780 tok) · 31개 언어 로컬 음성(v0.2.5) | 음성 질문 승인 차단(`#393`) · 화면 정지 대기 · 오조작 0건 | MCP 지원 · **체크섬·서명 미제공**(로드맵) | 외부 전송 0·최소 토큰 · 설치 해시 검증 부재 |
| **Dive Makeup** `v0.9.1` | 1,456 | 순수 Go + MyGo GPU (~30 MB, `CGO_ENABLED=0`) | 실시간 음성 · 클릭스루 화면 주석 · 5종 로컬 엔진 | **Read-Only 기본값** · 격리 승인 프로세스 · **0-LLM LIFO Undo** | **MCP 2.0** · SHA256SUMS · macOS 서명·공증(문서 기준) | 초경량 Go·읽기 전용 튜터 기본값·Ed25519 서명 스킬 13종 · 12/17 신생 프로젝트 |
| **MiniSkydive** `v0.2.1` | 1,329 | 풀듀플렉스 비동기 에이전트 (Python + 3 OS UI) | HTTP VLM · OpenAI Realtime · Gemini Live + 가상 커서 | v0.2.1 로컬 API(`127.0.0.1:8790`) CSRF·DNS 리바인딩 차단 | MCP 미중심 · **Skydive-Arena** 13과제 공개 | Training-Free 풀듀플렉스(OSWorld 47.5 / Arena 453.0 논문 보고) · 연구·실험 성격 |
| **Open Skydive** `v0.1.4` | 4,869 | macOS Swift + Python (2023-11 저장소 전환) | 화면·음성 + Claude Code·Codex CLI 브리지 + `rapid-mlx` | Dry-run 기본 · `make doctor` 점검 | CLI 중심 · **macOS 미공증**(수동 열기 안내) | Claude·ChatGPT 구독 CLI 무키 연결 · 2023년 생성 저장소 전환 이력, 12/18 이후 릴리스 정체 |

*[그림] 1주일간 생태계 성장 추이(왼쪽)와 MiniSkydive 팀이 공개한 Skydive-Arena 점수(오른쪽, 저자 보고치)입니다. 12월 18일 이후 DeskDive(+148%)가 가장 가파르게 반등했고, 실시간 비블로킹 과제에서는 풀듀플렉스 구조가 턴 기반 루프 대비 뚜렷한 격차를 보였습니다.*

주변 주자 다섯 곳에서 특히 짚어 둘 최신 변화는 다음과 같습니다.

- **DeskDive (`v0.4.2` · `main` `0bf4317` v0.5.0 통합):** 12월 18일 v0.3.0에서 확인 창 없는 Delete를 연속 클릭하던 약점을 의식해 v0.4.x~v0.5.0에서 `RepeatGuard`(인접 좌표 반복 클릭 3회 차단)와 프레스·릴리스 출처 확인(`ReviewEdge`), 외부 MCP 클라이언트가 우회할 수 없는 로컬 `Confirm` 게이트, 최대 12스텝 가드 워크플로(`desktop_act.workflow`), 그리고 Claude Code·Codex·OpenCode·Cursor를 앞단에 붙이는 Foreground Agent Shell을 통합했습니다.
- **localdive (`v0.2.5` · `main` `c29ff0a`):** Parakeet TDT 0.6B v3·SenseVoice·Whisper와 Supertonic 3로 31개 언어 완전 로컬 음성을 추가했고, 커밋 `c29ff0a`(`#393`)로 "음성 질문이 승인을 대신할 수 없게" 막고 승인을 현재 화면에 바인딩했습니다. 다만 설치 파일 체크섬과 코드 서명은 여전히 로드맵 과제입니다.
- **web-casa/divemakeup (`v0.9.1`):** 12월 17일 등장한 순수 Go(~30 MB RAM, `CGO_ENABLED=0`) 프로젝트로, 아예 **Read-Only(읽기 전용)를 기본값**으로 두고 승인창(`cmd/dive-approval`)과 실행 브로커(`cmd/dive-broker`)를 별도 프로세스로 격리했습니다. 0-LLM 결정적 Undo와 Ed25519 서명 시각 스킬 13종, MCP 2.0까지 갖춰 가장 흥미로운 다크호스입니다.
- **MiG-NJU/MiniSkydive (`v0.2.1-windows-preview`):** 학계(난징대 MiG)에서 낸 Training-Free 풀듀플렉스 구조와 오프라인 13개 과제 벤치마크 **Skydive-Arena**가 핵심입니다. 논문(`arXiv:2612.35593`)에서 동일 DeepSeek-V4.1-Flash 백본 기준 Skydive-Arena 평균 453.0점(원조 Skydive 814.7, Open-Skydive 226.8, Freefall 200.4)과 OSWorld-Verified 47.5%(Freefall 19.4%, Open-Skydive 14.4%)를 보고했습니다(저자 보고치이며 Opensky는 미포함).
- **Anil-matcha/open-skydive (`v0.1.4`):** Claude Code·Codex CLI를 API 키 없이 구독으로 연결하고 `rapid-mlx:` 로컬 서버를 지원하는 점은 편리하지만, GitHub 생성일이 `2023-11-10`인 기존 저장소를 전환한 이력이 있고 macOS 앱은 미공증 상태입니다.

## 실사용 시나리오별 선택 가이드

결론은 명확합니다. 12월 25일 현재 Skydive 오픈소스 생태계는 "단 하나의 절대 승자"가 아니라 **Opensky(안전·완성도 원픽)**와 **Freefall(생태계 화력·MCP 원픽)**이 정확히 다른 요구사항을 나눠 갖는 양강 체제입니다.

*[그림] 도입 조건별 선택 의사결정 가이드입니다. 사내 보안 정책과 MCP 연동 여부가 Opensky와 Freefall 사이의 가장 선명한 분기점이 됩니다.*

### 안전·완성도·공증 배포가 최우선이라면: Opensky v0.9.14

직접 포렌식과 테스트 스위트로 검증한 경로입니다. 업무용 맥이나 윈도우·리눅스 PC에서 **Apple Developer ID 공증과 Gatekeeper 통과**가 필수이고, 클릭 전후 시각 검증과 Gemini Live 고해상도 스냅샷(소형 버튼 43/48 적중), 로컬 Whisper·Qwen3-VL 2B 원클릭 오프라인 실행까지 안정적으로 쓰고 싶다면 Opensky v0.9.14가 가장 완성도가 높습니다. 단, 자동 업데이트는 필요에 따라 Settings에서 끄고, 헤드리스 CLI를 호버 효과가 많은 웹 앱에 붙일 때는 바이트 일치 제약을 감안해야 합니다.

### 외부 코딩 에이전트(MCP) 연동과 macOS 백그라운드 화력이 필요하다면: Freefall v0.3.1 / main

직접 MCP 핸드셰이크와 안전 스위트로 검증한 경로입니다. Claude Code나 Codex에서 `freefall_observe`·`freefall_act`·`freefall_run_task` 등 **9종 MCP 도구**로 네이티브 GUI를 제어하거나, macOS Background 모드에서 내 마우스를 뺏기지 않고 작업하면서 8종 비밀번호 관리자 창 자동 흑색화와 디스크 로그 스크럽을 쓰고 싶다면 Freefall이 독보적입니다. 다만 **`curl | sh`(`install.sh`)는 Gatekeeper 격리 속성을 지우므로 피하고**, 릴리스 DMG를 직접 내려받아 `SHA256SUMS`와 `gh attestation verify`를 확인한 뒤 수동 승인하거나 소스에서 빌드하는 절차를 권장합니다.

### 특수 목적에 맞는 주변 대안 선택

- **클릭 없이 화면 안내만 받는 초경량 튜터:** `web-casa/divemakeup` v0.9.1(Read-Only 기본값, ~30 MB 순수 Go, 0-LLM Undo).
- **100% 로컬 4B 모델·최소 토큰 텍스트 제어:** `EschatiaLabs/localdive` v0.2.5(단 설치 체크섬 미제공 주의) 또는 Opensky 온디바이스 Qwen3-VL 2B.
- **단일 Rust 바이너리·코딩 에이전트 셸 연동:** `lymvista/DeskDive` v0.4.2 / v0.5.0.
- **풀듀플렉스 실시간 제어 연구 및 오프라인 벤치마크:** `MiG-NJU/MiniSkydive` v0.2.1 + `Skydive-Arena`.

> **주의: 호스트 설치 전 반드시 확인할 체크리스트**
>
> ① macOS **화면 기록**과 **손쉬운 사용** 권한은 한 번 허용하면 직접 끄기 전까지 유지되므로 별도 계정이나 VM에서 먼저 시험합니다. ② Opensky는 `SHA256SUMS`와 `spctl --assess` 확인 후 필요 시 Settings → More → Updates에서 자동 업데이트를 끕니다. ③ Freefall은 `install.sh`를 바로 파이프 실행하지 말고 `gh attestation verify`와 `SHA256SUMS`를 확인한 뒤 수동 승인하며, 브라우저 확장 비밀번호 팝업과 Linux Wayland는 마스킹 대상 밖임을 인지합니다.

```
# 1. Opensky v0.9.14 macOS DMG 무결성 · 서명 · 공증 직접 검증 (앱 실행 전)
shasum -a 256 -c <(grep Opensky-0.9.14-mac-arm64.dmg SHA256SUMS)
xcrun stapler validate Opensky-0.9.14-mac-arm64.dmg
# 읽기 전용 마운트 후: codesign --verify --deep --strict Opensky.app && spctl --assess --type execute -vv Opensky.app

# 2. Freefall v0.3.1 macOS DMG 체크섬 · SLSA 출처 증명 확인 (install.sh 대신 수동 검증)
shasum -a 256 -c <(grep Freefall-macOS.dmg SHA256SUMS)
gh attestation verify Freefall-macOS.dmg --repo walidboulanouar/freefall

# 3. Freefall MCP 서버 단독 기동 (stdio 또는 Bearer 토큰 인증 HTTP)
python -m freefall.cli mcp
FREEFALL_MCP_TOKEN="$(openssl rand -hex 24)" python -m freefall.cli mcp --http 127.0.0.1:8766
```

이번 비교는 호스트 macOS 권한 보호 원칙에 따라 GUI 앱 실구동과 실시간 유료 API 호출을 배제하고, 공식 릴리스 DMG 포렌식, 양쪽 소스 코드 정밀 해부, 오프라인 테스트 스위트 2,066건(Opensky 1,594 + Freefall 안전·MCP 472), 그리고 실시간 MCP JSON-RPC 프로브 결과를 근거로 정리했습니다. 1주일마다 아키텍처와 안전 경계가 바뀔 만큼 빠른 영역이므로, 특히 Freefall의 Apple Developer ID 공증 도입과 Opensky의 MCP 지원·CLI 호버 허용 여부, 그리고 DeskDive v0.5.0·Dive Makeup v0.9.1의 실전 안정성은 후속 추적 과제로 남겨 둡니다.

## 부록: 실행 환경과 검증 기록

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (호스트 화면 기록·손쉬운 사용 권한 미부여), Node.js v24.16.0, Python 3.12.13 (`uv`), `codesign`, `spctl`, `xcrun stapler`, `gh` CLI |
| 검증 대상 커밋·릴리스 | Opensky `v0.9.14` (`1740d9e`, 183.4 MiB DMG) · Freefall `v0.3.1` (`88520b2`, 139.9 MiB DMG) 및 `main` (`37d747d`) |
| 실행 테스트 결과 | Opensky `npm test` 1,589/1,594 PASS(0 FAIL, 5 skipped, 21.95s) + guard/review/gemini/headless 168/168 PASS(3.13s) · Freefall 안전·프라이버시·MCP·루틴 `pytest` 472/472 PASS(14.93s) |
| 포렌식·프로브 결과 | Opensky DMG: `SHA256SUMS OK`, `Monstar Lab Pte Ltd (5X6Q328GUD)`, `spctl accepted`, `stapler OK` · Freefall DMG: `SHA256SUMS OK`, `gh attestation verify` SLSA v1 통과, SPDX-2.3 265패키지, `Signature=adhoc`, `spctl rejected`, `web-install.sh:133` `xattr -dr com.apple.quarantine` · Freefall MCP stdio 9종 도구 응답 · `local.py` `Format` 오탐 재현 |
| 생태계 조회 기준 | 2026-12-25 GitHub API 실측: Freefall 43,200★, Opensky 8,302★, DeskDive 6,244★, Open Skydive 4,869★, Dive Makeup 1,456★, MiniSkydive 1,329★, localdive 662★ |
| 임시 작업 위치 | `/tmp/skydive-top2-lab/` (레포 밖 격리, DMG 마운트 후 즉시 언마운트, 호스트 앱 미실행) |

```
git clone --depth 80 https://github.com/saadkamal/opensky.git /tmp/skydive-top2-lab/opensky
git clone --depth 80 https://github.com/walidboulanouar/freefall.git /tmp/skydive-top2-lab/freefall
cd /tmp/skydive-top2-lab/opensky && node scripts/check-lockfile.js && npm ci --ignore-scripts && npm test
cd /tmp/skydive-top2-lab/opensky && node scripts/costs.js
cd /tmp/skydive-top2-lab/freefall && uv venv --python 3.12 /tmp/skydive-top2-lab/ff-venv
uv pip install --python /tmp/skydive-top2-lab/ff-venv/bin/python -e ".[dev]" pytest
/tmp/skydive-top2-lab/ff-venv/bin/pytest tests/test_repeat_sends.py tests/test_typed_text_not_stored.py \
  tests/test_capture_password_managers.py tests/test_routine_capture.py tests/test_safety_timeout_never_yes.py \
  tests/test_takeover_idle_stop.py tests/test_mcp*.py tests/test_local_decider*.py tests/test_privacy*.py
gh attestation verify /tmp/skydive-top2-lab/releases/freefall/Freefall-macOS.dmg --repo walidboulanouar/freefall
hdiutil attach -nobrowse -readonly -mountpoint /tmp/skydive-top2-lab/mnt-opensky Opensky-0.9.14-mac-arm64.dmg
codesign -dvvv /tmp/skydive-top2-lab/mnt-opensky/Opensky.app && spctl --assess --type execute -vv /tmp/skydive-top2-lab/mnt-opensky/Opensky.app
```
