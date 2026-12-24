---
name: 2026-12-01-craft-anything
description: "원문 글: Craft Anything으로 화면 재고 다시 만들기. 웹사이트, 앱, 게임을 조사 도구로 측정하고 코딩 에이전트가 재구현한 결과를 원본과 비교하는 Rust 엔진이며 모든 도구를 CLI와 MCP로 함께 호출합니다."
metadata:
  type: "article"
  title: "Craft Anything으로 화면 재고 다시 만들기"
  date: "2026-12-01"
  repo: "storytold/craft-anything"
  tags: ["AI×FE", "MCP", "레거시 현대화", "화면 비교"]
  reading_minutes: 22
  byline: "github.com/storytold/craft-anything 읽는 데 22분 0.7.0, 클론 5eb87e3 직접 빌드"
  human_page: "../../site/2026-12-01-craft-anything.html"
---

# Craft Anything으로 화면 재고 다시 만들기

웹사이트, 앱, 게임을 조사 도구로 측정하고 코딩 에이전트가 재구현한 결과를 원본과 비교하는 Rust 엔진이며 모든 도구를 CLI와 MCP로 함께 호출합니다.

## 요약

웹 화면을 해상도별로 조사해 디자인 수치를 추출하고 코딩 에이전트의 재구현 결과를 원본과 점수 비교하는 Rust 기반 CLI 및 MCP 도구입니다.

**판정: 현행 화면 다중 해상도 조사 도구로 조건부 권장** 레거시 이관 전 화면을 세 너비로 촬영해 토큰과 레이아웃을 파일로 남기는 조사 도구는 AI 없이도 7.6초 만에 깔끔하게 동작합니다. 다만 자동 재구현은 에이전트 로그인이 필수이고 가짜 HOME 격리 시 macOS Chrome 키체인 우회가 필요합니다.

### Craft Anything 4단계 구조와 이번 검증 범위

1. **원본 조사 `Study`**: 세 너비 캡처와 글꼴, 색상, 여백 추출을 직접 실행해 검증했습니다.
2. **재구현 `Build`**: 공식 명령은 에이전트 로그인에서 멈춰 상단 헤더 영역만 직접 재작성했습니다.
3. **픽셀 대조 `Check`**: `web_pixels_compare` MCP 도구를 직접 호출해 너비별 유사도를 측정했습니다.
4. **반복 수렴 `Ready`**: 목표 90점 도달까지 차이 노트로 재수정하는 루프는 문서와 코드로 확인했습니다.

### 레거시 화면의 다중 해상도 기록과 픽셀 대조 자동화 가능성을 확인했습니다

화면 현대화 전 현행 화면을 너비별로 캡처하고 개발자 도구로 여백과 색상을 일일이 재는 수작업은 시간이 많이 듭니다.

데스크톱 GUI 창을 띄우는 대신 CLI와 MCP 도구만으로 Fieldbook 글 목록 화면을 조사하고 상단 영역 재작성본의 픽셀 유사도를 측정했습니다.

**직접 실행해 검증한 범위**

- CLI 단독 빌드 및 332개 도구 목록 확인
- 목록 화면 Clean room 및 Deep 모드 조사
- 상단 헤더 재작성 및 크롭 전후 픽셀 유사도 비교

**문서와 소스로만 확인한 범위**

- egui 데스크톱 GUI 앱 구동
- 코딩 에이전트 자동 호출 기반 `Build` 단계
- 점수 미달 시 차이 노트 피드백 자동 반복

### 단일 Rust 엔진의 332개 도구를 CLI와 MCP가 공유하고 두 가지 조사 모드를 둡니다

392개 크레이트를 3분 40초 만에 컴파일해 단일 CLI 바이너리를 얻었으며 조사 단계는 별도 LLM 없이 로컬 브라우저만으로 동작합니다.

MCP 연결 시 초기에는 Essentials 31개만 노출하고 필요할 때 `enable_toolset`으로 웹사이트 도구를 열어 컨텍스트 낭비를 막습니다.

**Clean room 모드, 기본값**

- 스크린샷과 노출 텍스트, 계산된 스타일만 수집
- 웹사이트 도구 24개 중 9개만 허용
- 페이지 로드 중 네트워크 오류는 미보고

**Deep 모드**

- 렌더링 HTML, CSS 규칙, 스크립트, 요청 전체 수집
- CSS 브레이크포인트 700px 및 1100px과 실패 요청 기록
- 1.1MB 분량의 렌더링 스냅샷 `page.html` 저장

Clean room은 OS 샌드박스가 아니라 수집 범위 규칙이며, 이관 전 현행 기록 용도에는 브레이크포인트와 404까지 남기는 Deep 모드가 적합했습니다.

### 가짜 HOME 격리 시 macOS Chrome 키체인 대기로 발생한 95초 타임아웃을 해결했습니다

초기 격리 실행에서 브라우저 연결까지는 0.29초에 끝났으나 `Page.navigate` 단계에서 응답 없이 멈췄습니다.

가짜 HOME에 로그인 키체인이 없어 Chrome 네트워크 스택이 대기한 것이 원인이었으며 `--use-mock-keychain` 플래그 래퍼를 지정하자 즉시 3ms에 통과했습니다.

1. **가짜 HOME 격리**: `env -i`로 HOME과 설정 폴더를 작업 경로 안으로 분리했습니다.
2. **`web_site_open` 멈춤**: `the browser did not answer in time` 타임아웃이 발생했습니다.
3. **CDP 명령 단계별 추적**: 설정 호출은 1ms 안에 끝났고 `Page.navigate`만 대기했습니다.
4. **`--use-mock-keychain`**: 래퍼 스크립트로 플래그를 주입해 격리 상태를 유지한 채 해결했습니다.

### 7.6초 만에 세 너비 스크린샷과 서체, 색상, 패딩 변화가 파일로 정리됩니다

목록 화면 열기 2.6초와 1440, 768, 390px 캡처 4.5초를 합쳐 총 7.6초에 끝났고 스크린샷 3장과 `capture.json`, 요약 `README.md`가 생성되었습니다.

요약본에는 사용 빈도순 서체, 색상, 여백과 함께 390px에서 좌우 패딩이 40px에서 20px로 줄어든 반응형 변화까지 기록되었습니다.

*[그림] web\_site\_capture가 저장한 1440, 768, 390px 세 너비 스크린샷 상단 비교입니다.*

다만 390px 화면의 column 폭이 `max-width` 값인 1360px로 표기되거나 `capture.json` 533KB 중 505KB를 인라인 data URI 썸네일이 차지하므로 에이전트 주입 전 정제가 필요합니다.

### `rebuild` 명령은 PATH 밖의 에이전트까지 탐색해 로그인 여부를 확인합니다

PATH를 최소 경로로 좁히고 `rebuild`를 실행하자 고정 앱 경로를 뒤져 ChatGPT.app 내부의 Codex CLI를 찾아 실행한 뒤 미로그인을 감지하고 멈췄습니다.

문서 기준 정식 루프는 `claude -p`로 `app/` 폴더 내 코드를 작성하고 세 너비 픽셀 점수가 90점에 도달할 때까지 최대 2~6회 자동 수정합니다.

1. **`Study` 직접 확인**: 세 너비 캡처와 디자인 토큰 추출을 완료했습니다.
2. **`Build` 문서 확인**: `claude -p`를 호출하되 `app/` 폴더 편집만 기본 허용합니다.
3. **`Check` 도구 확인**: `(layout + detail) × 50` 공식으로 유사도 점수를 산출합니다.
4. **재수정 루프 문서 확인**: 90점 미달 시 차이 노트를 돌려주어 앱 6회, CLI 2회까지 반복합니다.

### 상단 영역을 재작성해 비교한 결과 빈 여백을 잘라 내야 정확한 점수가 나옵니다

추출된 토큰과 좌표만 참고해 상단 헤더와 필터 바를 58줄 HTML로 재작성하고 세 너비에서 `web_pixels_compare`를 실행했습니다.

900px 전체 화면 비교에서는 하단 흰 여백 때문에 점수가 부풀려졌고, 실제 요소가 있는 상단만 잘라 재측정하자 평균 98.0점(390px 최저 96.9점)으로 산출되었습니다.

*[그림] 390px 너비의 원본, 재작성본, 채널 오차 24 초과 픽셀(빨간색) 비교입니다. 자간 차이로 인한 1px 테두리 오차가 주를 이룹니다.*

- 7.6 초: 페이지 열기부터 3개 너비 캡처 및 종료까지 시간, 1회
- 98.0 점: 상단 헤더와 필터 바 영역만 잘라 측정한 평균 점수, 1회
- 98.8 → 96.9 점: 390px 기준 900px 전체 대 상단 크롭 시 점수 변화, 1회
- 2.2 GB: CLI 릴리스 빌드 완료 후 작업 폴더 점유 용량

일부 컴포넌트나 상단 바만 검증할 때는 반드시 해당 높이만큼 이미지를 잘라 비교해야 여백 착시를 피할 수 있습니다.

### 검증 결과

**된 것**

- 호출 두 번으로 세 너비 캡처와 디자인 토큰, 레이아웃 요약이 생성됨
- Deep 모드에서 CSS 브레이크포인트와 로드 실패 요청까지 함께 기록됨
- 전체 도구가 CLI와 MCP로 동시 제공되어 GUI 없이 자동화 가능함
- Clean room 응답마다 `limitations`에 미수집 항목을 투명하게 명시함

**안 된 것과 아쉬운 점**

- 공식 `rebuild` 실행에는 로그인된 코딩 에이전트가 필수임
- 가짜 HOME 격리 시 macOS Chrome 키체인 대기 우회 설정이 필요함
- `capture.json`에 인라인 data URI가 그대로 담겨 533KB로 비대해짐
- early alpha 단계로 문서 도구 수 320개와 실제 수 332개가 다름

### 적합한 상황

**적합한 경우**

- 레거시 화면 이관 전 해상도별 as-is 상태와 토큰을 기록할 때
- 재작성한 화면 영역을 잘라 기존 화면과 정량 점수로 비교할 때

**맞지 않는 경우**

- 에이전트 자동 재구현 품질부터 즉시 검증하려 할 때, 로그인 필수
- 별도 격리 없이 사내 로그인 프로필을 그대로 다뤄야 할 때

### 활용 시나리오

- **이관 전 레거시 화면의 해상도별 현행 상태를 기록할 때** [일부 확인]: `web_site_capture`로 세 너비 스크린샷과 서체, 색상, 여백 수치를 남겼으며 로그인이 필요한 화면은 별도 확인이 필요합니다.
- **신규 구현 화면을 기존 화면과 픽셀 유사도로 비교할 때** [일부 확인]: `web_pixels_compare`로 영역 크롭 후 평균 98.0점을 확인했으며 outline 기반 구조 차이 대조는 아이디어 단계입니다.
- **에이전트에 화면 재구현과 90점 달성 반복 수정을 맡길 때** [아이디어]: `rebuild`가 Study, Build, Check 루프를 자동 수행하는 구조이며 에이전트 로그인 제약으로 직접 실행하지는 않았습니다.
- **현행 화면의 색상 및 여백 빈도를 신규 디자인 토큰에 매핑할 때** [아이디어]: `capture.json`에 집계된 스타일 사용 빈도를 새 디자인 시스템 토큰과 일대일로 대조하는 구상입니다.

### 설치 전 확인 사항

- [높음] `rebuild`가 PATH 바깥의 ChatGPT.app 내부 Codex까지 탐색해 사용자 권한으로 실행하며 Clean room은 OS 샌드박스가 아닙니다.
- [중간] `setup` 명령은 `~/.claude.json`과 `~/.claude/skills` 전역 경로를 수정하므로 먼저 `--dry-run`으로 확인해야 합니다.
- [중간] `--allow-run` 플래그를 켜면 페이지 스크립트가 도는 도구를 클라이언트 승인 없이 즉시 실행합니다.
- [중간] Deep 모드의 `page.html`에는 화면 원문이, 설정 폴더에는 복사된 로그인 프로필이 그대로 저장됩니다.

### 시작 명령

CLI 크레이트만 단독 빌드한 뒤 `doctor`와 `setup --dry-run`으로 동작과 설정 경로를 먼저 확인합니다.

```
git clone --depth 1 https://github.com/storytold/craft-anything && cd craft-anything
cargo build --release -p craft-anything-cli
./target/release/craft-anything-cli doctor
./target/release/craft-anything-cli setup --dry-run --client claude_code   # 변경 예정 항목만 확인
```

## 세 줄 요약

- 대상을 조사(Study)하고 코딩 에이전트로 재구현(Build)한 뒤 원본과 점수 비교(Check)하는 Rust 엔진이며 332개 도구가 각각 CLI 하위 명령이자 MCP 도구로 동작합니다.
- CLI를 3분 40초 만에 빌드해 MCP로 Fieldbook 목록 화면을 조사하자 1440, 768, 390px 스크린샷과 디자인 토큰, 너비별 레이아웃이 7.6초 만에 생성되었습니다. 가짜 HOME 격리 시 macOS Chrome 키체인 대기 우회가 필요했고 공식 자동 재구현은 에이전트 로그인이 필요해 멈췄으나, 직접 헤더와 필터 바를 재작성해 동일 비교 도구로 측정한 결과 해당 영역 평균 98점이 확인되었습니다.
- 레거시 화면 이관 전에 너비별 as-is 상태와 디자인 토큰을 기록해 두고 to-be 결과물을 정량 비교하려는 FE 개발자에게 적합합니다.

레거시 화면을 새 스택으로 옮길 때는 현행 화면을 해상도별로 캡처하고 개발자 도구로 여백과 색상, 서체를 일일이 측정해 기록하는 수작업이 반복됩니다.

Craft Anything은 웹사이트를 여러 너비로 자동 촬영해 글꼴, 색상, 여백 수치를 파일로 남기고 재구현 결과를 세 너비에서 원본과 대조해 유사도 점수를 산출합니다. 하나의 도구로 as-is 기록과 to-be 픽셀 검증을 처리할 수 있는지 확인했습니다.

가시적 데스크톱 앱 창은 띄우지 않고 CLI와 MCP 서버만으로 Fieldbook 글 목록 화면을 조사했으며, 재구현 단계는 직접 헤더 영역을 작성해 비교 도구를 호출하는 방식으로 검증했습니다.

## 앱, CLI, MCP가 공유하는 332개 도구 기반 Rust 조사 및 비교 엔진

ArtCraft 팀이 공개한 오픈소스 프로젝트로 README 기준 원본을 조사하는 Study, 코딩 에이전트가 재구현하는 Build, 원본과 대조해 차이를 기록하는 Check, 결과를 검토하고 수정을 반복하는 Ready 4단계로 구성되며 웹 외에도 데스크톱, 모바일, 게임, 파일을 지원 범위로 삼습니다.

단일 Rust 엔진을 egui 데스크톱 앱과 CLI, MCP 서버가 공유하므로 CLI의 `web-site-capture`가 MCP에서는 그대로 `web_site_capture`로 노출됩니다. 조사 단계에는 AI 모델이 필요 없고 재구현 단계에만 Claude Code 등의 코딩 에이전트가 쓰입니다.

조사 모드는 두 단계로 나뉩니다. 기본 Clean room 모드는 스크린샷과 노출 텍스트, 계산된 레이아웃, 색상, 서체, 여백만 수집하고 HTML 소스나 스크립트는 읽지 않으며, Deep 모드는 HTML, CSS 규칙, 스크립트, 네트워크 요청까지 모두 수집합니다. README는 Clean room이 OS 수준 샌드박스가 아니라 도구 허용 범위 규칙임을 명시하며 프로젝트 상태는 early alpha입니다.

*[그림] web\_site\_capture가 저장한 Fieldbook 목록 화면 세 너비 스크린샷입니다. 실제 파일은 전체 문서 높이인 1358, 1912, 3459px로 촬영되었으며 상단 영역만 잘라 나란히 배치했습니다.*

## CLI 단독 빌드와 MCP 조사 및 픽셀 비교 검증

macOS 26.6.2, Apple M5 Pro 맥에서 Rust 1.97.1로 CLI만 빌드하고 Chrome 158을 headless로 연결했습니다. 소규모 클라이언트 `client/mcp_run.py`로 MCP 도구를 호출했고 모든 실행은 `env -i`로 HOME, 설정, 임시 폴더를 작업 폴더 내부로 격리한 `client/ca.sh` 래퍼로 감쌌으며 원본 화면 `site/index.html`은 5550 포트, 재작성 화면은 5551 포트에 띄웠습니다(긴 경로는 `…`로 생략).

### 원격 실행 스크립트 없는 build.rs 확인과 3분 40초 CLI 빌드

사전 점검한 `build.rs`는 cfg 별칭 지정, Windows 리소스 처리, 번역 파일 병합만 수행하고 외부 스크립트 실행은 없었습니다. 전역 `cargo install`과 데스크톱 GUI 빌드를 피하고 CLI 크레이트만 작업 폴더 내 캐시로 빌드했습니다.

```
CARGO_HOME=$W/cargo-home CARGO_TARGET_DIR=$W/target \
  cargo build --release -p craft-anything-cli --locked
```

*실행 결과*

```
   Compiling craft-anything-mcp v0.7.0 (…/repos/craft-anything/crates/mcp)
warning: `craft-anything-engine` (lib) generated 1 warning
    Finished `release` profile [optimized] target(s) in 3m 40s
real 220.80
user 592.48
sys 43.23
```

392개 크레이트 컴파일에 3분 40초가 걸려 33.7MB 바이너리가 생성되었고 작업 폴더에는 target 1.5GB와 cargo-home 698MB가 남았습니다. 릴리스 페이지의 0.6.1 서명 바이너리 대신 클론 최신 커밋(0.7.0 준비본)을 직접 빌드했습니다.

### 전체 332개 도구 구성과 Clean room 기본 허용 범위

`commands`와 `capabilities` 명령으로 등록 도구 수와 외부 엔진 탐지 상태를 조회했습니다.

```
./client/ca.sh commands --json        # toolset별로 셌어요
./client/ca.sh capabilities --json
./client/ca.sh --deep capabilities --json
```

*실행 결과*

```
332
Counter({'native': 55, 'core': 38, 'formats': 37, 'projects': 31, 'browser': 24, 'adb': 24, 'setup': 22, 'application': 17, 'runtime': 14, 'apple': 14, 'android': 14, 'javascript': 11, 'frida': 9, 'managed': 8, 'build': 7, 'java': 6, 'database': 1})

version 0.7.0 | mode clean-room | tools 332 | host macos-aarch64
  core          29/38  available  Essentials
  …
  browser        9/24  available  Websites
  …
engines:
  …
  chromium     found=True  /Applications/Google Chrome.app/Contents/MacOS/Google Chrome  (Studying websites in a live browser)
  …

mode deep
  core         38/38
  browser      24/24
```

문서에는 320개 또는 `docs/tools.md` 기준 311개로 적혀 있으나 현재 커밋에서는 총 332개였습니다. 기본 Clean room 모드에서는 웹사이트 도구 24개 중 열기, 캡처, 상태 캡처, 스크린샷, 픽셀 비교, 닫기, 로그인 등 9개만 열리며 소스 조회용 `web_page_show`는 Deep 모드에서만 허용됩니다. 웹사이트 조사에는 Ghidra, adb, Frida 없이 Chromium 브라우저 하나만 있으면 됩니다.

환경 준비 상태는 `doctor` 명령 한 번으로 확인합니다.

```
./client/ca.sh doctor --format text
```

*실행 결과*

```
[ok] binary: craft-anything-cli is at …/work/craft-anything/target/release/craft-anything-cli
[info] engine:ghidra: Ghidra not found (optional; Deep mode: richer decompiled code).
…
[ok] engine:chromium: a Chromium-based browser: /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
…
[ok] mcp:self-test: MCP server answered (protocol 2025-06-18, 31 tools listed).
[info] ai: No AI backend is set up (optional).
       → Run `craft-anything-cli ai detect`, then `ai add`.
healthy
```

### 컨텍스트 절약을 위한 Essentials 31개 초기 노출과 동적 활성화

stdio로 띄운 `craft-anything-cli mcp`는 초기에 Essentials 묶음 31개만 노출하며 `enable_toolset`을 호출해야 웹사이트 도구들이 목록에 추가되어 에이전트 컨텍스트 소모를 줄입니다.

```
python3 -I client/mcp_run.py client/plan-study-clean.json logs/20-mcp-study-clean.txt \
  -- ./client/ca.sh --allow-run mcp
```

*실행 결과*

```
server: craft-anything 0.7.0  protocol 2025-06-18  (10 ms)

→ tools/list  (1 ms)
tools: 31
  core_target_close              Close
  …
  rebuild_check                  Check my build
  list_toolsets                  List toolsets
  enable_toolset                 Enable a toolset
  (notification notifications/tools/list_changed)

→ enable_toolset {"toolset": "browser"}  (0 ms)
…
→ tools/list  (1 ms)
tools: 40
  …
  web_pixels_compare             Compare two screenshots
  web_site_open                  Open a website
  web_site_capture               Capture a website for rebuilding
  web_page_states_capture        Capture menus, dialogs and tabs
  web_site_close                 Close the website
  …
```

`--allow-run` 플래그를 빼면 페이지 스크립트가 도는 `web_site_open` 호출 시 즉시 `consent_required`를 반환해 클라이언트 승인을 요구하며, 이번에는 로컬 자체 페이지만 열기 위해 플래그를 켰습니다.

*실행 결과*

```
→ web_site_open {"url": "http://127.0.0.1:5550/hello/index.html", "signed_in": false}  (0 ms)
isError: … "code":"consent_required" … "message":"Open a website runs code or changes a device, so it needs your OK first."
```

### 가짜 HOME 환경의 macOS 키체인 대기 타임아웃과 래퍼 우회

초기 실행에서는 페이지 열기가 95초 타임아웃으로 멈췄습니다.

*실행 결과*

```
→ web_site_open {"url": "http://127.0.0.1:5550/original/index.html", "width": 1440, "height": 900, "signed_in": false}  (95003 ms)
isError: … "code":"timed_out","message":"the browser did not answer in time." …
```

브라우저 프로세스 기동과 0.29초에 응답한 `web-browser-connect`는 통과했으나 `client/cdp_probe.py`로 동일 CDP 시퀀스를 재현한 결과 1ms 미만의 설정 명령들 뒤 `Page.navigate`에서만 응답이 멈췄고 로컬 정적 서버에도 요청이 도달하지 않았습니다.

*실행 결과*

```
Page.enable                                1 ms  events=0  {}
Runtime.enable                             0 ms  events=1  {}
Log.enable                                 0 ms  events=0  {}
Network.enable                             0 ms  events=0  {}
Emulation.setDeviceMetricsOverride         1 ms  events=1  {}
Emulation.setEmulatedMedia                 0 ms  events=0  {}
Page.navigate                        NO ANSWER in 10s (events seen 3)
no Page.loadEventFired in 20 s
```

원인은 가짜 HOME 격리였습니다. macOS Chrome이 쿠키 암호화용 로그인 키체인을 찾지 못해 네트워크 스택이 대기 상태에 빠진 것이며 Chrome 실행 인자에 `--use-mock-keychain`을 추가하자 3ms 만에 통과했습니다.

*실행 결과*

```
Page.navigate                              3 ms  events=6  {"frameId": "4391…", "loaderId": "3C51…", "isDownload": false}
Page.loadEventFired after 6 ms
```

리눅스의 `--password-store=basic`과 달리 macOS에서는 해당 플래그를 기본 부여하지 않으므로, 플래그를 붙인 Chrome 실행 셸 래퍼를 작업 폴더에 두고 `CRAFT_ANYTHING_CONFIG_DIR` 설정 파일에서 브라우저 경로를 지정해 해결했습니다.

```
# bin/chrome-mock-keychain
exec "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --use-mock-keychain "$@"

./client/ca.sh settings-set --key engines.tools.chromium \
  --value '"…/work/craft-anything/bin/chrome-mock-keychain"'
```

실제 사용자 HOME으로 실행할 때는 발생하지 않지만 그 경우 Chrome이 사용자 로그인 키체인에 접근하므로 격리 실행 시에는 이 래퍼 설정이 필수입니다.

### 7.6초 만에 완료된 3개 해상도 캡처와 디자인 토큰 추출

Clean room 모드로 목록 화면을 열어 Check 기본 규격인 1440, 768, 390px 세 너비 캡처와 인터랙티브 상태 캡처, 소스 조회 차단 동작을 확인했습니다.

```
web_site_open {url: 'http://127.0.0.1:5550/original/index.html', width: 1440, height: 900, signed_in: false}
web_site_capture {output_directory: '…/out/capture-clean', widths: [1440, 768, 390]}
web_page_states_capture {output_directory: '…/out/states-clean', max_states: 4}
web_page_show {}
web_site_close {}
```

*실행 결과*

```
→ web_site_open {…}  (2560 ms)
  "summary": "Opened http://127.0.0.1:5550/original/index.html: \"Fieldbook\"."

→ web_site_capture {…}  (4469 ms)
  "limitations": [
    {"code": "one_state", "message": "One state of the page: menus, dialogs and content behind interactions are not opened."},
    {"code": "visitor_view", "message": "Clean room: only what a visitor sees was kept (screenshots, visible text, measured layout and styles); not the page's HTML, CSS rules, scripts, requests or errors."}
  ], …

→ web_page_states_capture {…}  (506 ms)
  "summary": "http://127.0.0.1:5550/original/index.html has no menus, pop-ups, tabs or collapsed sections to open."

→ web_page_show {}  (0 ms)
isError: … "code":"feature_missing" … "message":"This looks inside the original (its code, files or page source), which Clean room never does.","remediation":"Turn on Deep mode: the switch in the title bar or Settings, `settings_set deep_mode true`, or `--deep` on the CLI." …

→ web_site_close {}  (65 ms)

server exit 0; total 7.6 s
```

페이지 열기 2.6초, 세 너비 캡처 4.5초를 합쳐 서버 기동부터 종료까지 총 7.6초가 걸렸고 스크린샷 3장과 `capture.json`, 요약본 `README.md`가 생성되었습니다. 상태 캡처는 `aria-expanded`, `aria-haspopup`, 탭, `<summary>` 요소를 찾으므로 `aria-pressed` 버튼을 쓴 태그 칩은 열 대상 없음으로 처리되었고 `web_page_show`는 Deep 활성화 안내와 함께 거절되었습니다.

생성된 `README.md` 요약 구조는 다음과 같습니다.

*실행 결과*

```
# Capture of http://127.0.0.1:5550/original/index.html

- Title: Fieldbook
- Page size at the first width: 1425×1358 CSS px

## Files

- `screenshot-1440.png` — 1440×1358 px screenshot
- `screenshot-768.png` — 768×1912 px screenshot
- `screenshot-390.png` — 390×3459 px screenshot
- `capture.json` — design tokens, the layout at each width (`layouts`), layout outline (positions in CSS px), headings, links, forms, picture sizes and visible text

Clean room: only what a visitor sees was kept. The page's HTML, CSS rules, scripts, requests and errors weren't read.

## Design at a glance

- Fonts: `Pretendard, "Apple SD Gothic Neo", system-ui, sans-serif`, `"SF Mono", Menlo, monospace`
- Text sizes: `14px`, `12.5px`, `20px`, `15.5px`, `13.5px`, `13px`, `30px`, `44px`
- Text colours: `#4a4a4f`, `#8a8a90`, `#d6002a`, `#1d1d1f`, `#ffffff`, `#c9c9cf`
- Backgrounds: `#fff3f5`, `#ffffff`, `#f5f6f8`, `#fffffff0`, `#1d1d1f`
- Corner radii: `999px`, `14px`, `12px`
- Spacing (padding, gaps, margins): `10px`, `2px`, `5px`, `14px`, `6px`, `8px`, `40px`, `12px`, `18px`, `24px`
- Content widths: `1360px`

## Layout at each width

### 1440 px (no sideways scroll)

Headings 30/20/0 px, text 16 px.

- header "Fieldbook": padding 40 0 28 0, column 1360 px at x 33
- nav: padding 0 0 0 0, gap 8, 3 per row
- main "에이전트가 보낸 JSON이 화면이 되기까지, A2UI를 모델 키 없이 돌려 봤어요": padding 0 40 0 40, 3 per row, column 1360 px at x 33
…
### 390 px (no sideways scroll)
…
- main "에이전트가 보낸 JSON이 화면이 되기까지, A2UI를 모델 키 없이 돌려 봤어요": padding 0 20 0 20, 2 per row, column 1360 px at x 0
…
```

서체, 글자 크기, 글자색, 배경색, 모서리 반경, 여백 수치가 사용 빈도순으로 집계되고 너비별 블록 패딩과 행당 카드 수(per row), 390px에서 좌우 패딩이 40px에서 20px로 줄어든 변화까지 기록됩니다. `capture.json`에는 요소 79개의 좌표 상자(box)와 스타일을 담은 outline, 링크 및 헤딩 목록, 가시 텍스트 전체가 담깁니다.

수치 해석 시 주의할 점도 있습니다. 390px 화면에서도 column 너비가 실제 렌더링 폭 대신 CSS `max-width` 값인 1360px로 기록되었고 여백 목록에 `0.015625px`나 `49.2656px` 같은 서브픽셀 계산값이 섞여 있었습니다. `capture.json` 533KB 중 약 505KB를 썸네일 5장의 인라인 `data:` URI가 차지해 에이전트에 전달하기 전 정리가 필요합니다.

### 브레이크포인트와 실패 요청까지 수집하는 Deep 모드 비교

동일 페이지를 출력 폴더만 분리해 `--deep` 플래그로 재조사했습니다.

```
python3 -I client/mcp_run.py client/plan-study-deep.json logs/21-mcp-study-deep.txt \
  -- ./client/ca.sh --deep --allow-run mcp
```

*실행 결과*

```
→ web_site_open {…}  (2842 ms)
  "summary": "Opened http://127.0.0.1:5550/original/index.html: \"Fieldbook\". While loading: 0 error(s), 1 failed request(s)."
→ web_site_capture {…}  (4515 ms)
→ web_page_show {"with_accessibility_text": true, "with_console_text": true}  (545 ms)
  summary: Inspected http://127.0.0.1:5550/original/index.html: 1 script(s), 0 request outline(s), 1 frame origin(s).

$ diff capture-clean/README.md capture-deep/README.md
11c11,12
< - `capture.json` — design tokens, the layout at each width (`layouts`), …
---
> - `page.html` — rendered HTML (1124008 bytes)
> - `capture.json` — design tokens, breakpoints, the layout at each width (`layouts`), …
13,14d13
< Clean room: only what a visitor sees was kept. The page's HTML, CSS rules, scripts, requests and errors weren't read.
…
> - Font files: 0
24a25,28
> ## Breakpoints
>
> Its CSS switches layout at: max-width 700px, max-width 1100px
…
68a73,80
> ## Page health
>
> - failed request (404): http://127.0.0.1:5550/favicon.ico
>
> ## Accessibility
>
> Language: ko. Controls without a name: 0. Pictures without alt text: 0.
```

Deep 모드에서는 1.1MB 렌더링 스냅샷 `page.html`과 함께 CSS 브레이크포인트(700px, 1100px), 로드 중 실패한 favicon 404 요청, 접근성 요약이 추가되었고 `capture.json`도 `breakpoints`, `health`, `meta`와 외부 CDN 폰트 시트 1건의 미판독 기록이 더해져 1MB가 되었습니다. `web_page_show`도 DOM 요약과 스크립트 목록, 콘솔 로그를 반환하면서 쿠키와 스토리지는 저장하지 않음을 명시해 as-is 현행 기록 용도에는 Deep 모드가 훨씬 유용했습니다.

### PATH 외부 Codex까지 자동 탐색해 실행한 rebuild 명령 확인

Study부터 Ready까지 일괄 구동하는 `rebuild` 명령을 에이전트 미로그인 환경에서 시험했습니다.

```
./client/ca.sh rebuild http://127.0.0.1:5550/section/index.html "Recreate this website" \
  --projects-dir "$W/projects" --rounds 0 --unattended
```

*실행 결과*

```
Using Codex (Found Codex at /Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex).
Project: …/work/craft-anything/projects/127-0-0-1
Stopped: Codex isn't signed in on this computer. Run the selected Codex program with `login` in a terminal, choose Sign in with ChatGPT, then test it again in Settings → AI.
```

PATH를 `/usr/bin:/bin`으로 제한했음에도 고정 설치 경로를 뒤져 ChatGPT 앱 내부의 Codex CLI를 찾아냈고 실제로 프로세스를 실행해 로그인 상태를 조회했습니다(가짜 HOME 내 `.codex/tmp` 생성으로 확인). 미로그인 상태라 Study 진입 전 `needs_you` 상태의 `craft.json`과 `inbox/`, 로그만 남기고 멈췄으며 계정 로그인이 필요해 여기서 중단했습니다.

이후 자동 재구현 루프는 `docs/claude-code.md`, `docs/STATUS.md`와 소스 코드로만 구조를 확인했습니다.

- Build 단계는 설치된 `claude`를 `claude -p <task> --output-format stream-json`으로 띄우고 `--mcp-config`와 권한 게이트인 `--permission-prompt-tool mcp__craft-anything__core_action_approve`를 붙여 프로젝트 내 `app/` 폴더 편집과 지정된 빌드 명령만 기본 허용합니다.
- Check 단계는 재구현 사이트를 띄워 동일 세 너비로 캡처한 뒤 `web_pixels_compare`(`common_area: true`, `tolerance: 24`)로 대조해 (layout + detail) × 50 식의 점수와 차이 노트를 만들며 기본 통과 기준은 90점입니다.
- 목표 점수 미달 시 차이 노트를 에이전트에 되돌려 수정시키며 최대 반복 횟수는 데스크톱 앱 6회, CLI 기본 2회입니다.
- `STATUS.md`에는 2026-10-18 Windows 10 CLI 환경에서 웹사이트 복제가 1.5분 만에 96% 점수로 Ready에 도달했다는 내부 기록이 적혀 있습니다.

### 상단 헤더 영역 재작성과 여백 자르기 전후의 픽셀 비교 점수 차이

Check 단계의 비교 도구를 직접 검증하기 위해 목록 화면에서 카드 그리드만 숨긴 상단 헤더 및 검색 필터 바(`section/index.html`)를 Clean room으로 캡처한 뒤, 추출된 README 토큰과 outline 좌표, 스크린샷만 보고 58줄짜리 단일 HTML로 재작성했습니다(브레이크포인트는 1000px과 600px로 추정, 자체 제작 사이트라 엄밀한 블라인드 조건은 아님).

재작성 화면을 5551 포트에 띄워 동일하게 세 너비로 캡처한 뒤 너비별 `web_pixels_compare`를 호출했습니다.

```
web_site_open {url: 'http://127.0.0.1:5551/index.html', settle_ms: 1200, signed_in: false}
web_site_capture {output_directory: '…/out/capture-rebuild-r1', include_html: false, widths: [1440, 768, 390]}
web_pixels_compare {before: {path: '…/capture-section/screenshot-1440.png'},
                    after:  {path: '…/capture-rebuild-r1/screenshot-1440.png'},
                    common_area: true, tolerance: 24}
# 768, 390도 같은 방식
```

*실행 결과*

```
→ web_site_open {…}  (1747 ms)
→ web_site_capture {…}  (3509 ms)
→ web_pixels_compare {…1440…}  (16 ms)
  "summary": "Over the shared 1440×900 area the layout is 100% alike and the detail 99% (7645 pixel(s) differ exactly)."
→ web_pixels_compare {…768…}  (6 ms)
  "summary": "Over the shared 768×900 area the layout is 100% alike and the detail 99% (6193 pixel(s) differ exactly)."
→ web_pixels_compare {…390…}  (4 ms)
  "summary": "Over the shared 390×900 area the layout is 100% alike and the detail 98% (6667 pixel(s) differ exactly)."
```

초기 전체 화면 비교에서는 점수가 과도하게 높게 나왔습니다. 짧은 내용 아래로 900px 뷰포트 높이 대부분이 양쪽 모두 흰 여백으로 채워졌기 때문이며 소스 주석에도 빈 영역 비중이 높으면 layout 점수가 후해진다고 적혀 있습니다. 실제 콘텐츠가 있는 상단 240, 340, 480px 높이만 잘라 동일 도구로 재측정했습니다.

| 화면 너비 | 900px 전체 비교 layout / detail / 점수 | 헤더 영역만 잘라 비교 layout / detail / 점수 | 차이 픽셀 수 |
| --- | --- | --- | --- |
| 1440px | 100% / 99.35% / 99.7 | 100% / 97.55% / 98.8 | 7,645 |
| 768px | 100% / 98.81% / 99.4 | 100% / 96.92% / 98.5 | 6,193 |
| 390px | 99.93% / 97.65% / 98.8 | 99.87% / 93.94% / 96.9 | 6,667 |

(layout + detail) × 50 공식으로 산출한 실제 영역 평균은 98.0점이었고 390px에서 가장 낮았습니다. 자르기 전후 차이 픽셀 수가 동일해 오차 전부가 헤더 영역 내부에 있었음을 확인했으며, 도구가 차이 마스크 이미지는 반환하지 않아 별도 스크립트로 오차 픽셀을 시각화했습니다.

*[그림] 390px 기준 왼쪽부터 원본, 재작성 화면, 채널 오차 24 초과 픽셀(빨간색)입니다. 저장된 두 스크린샷을 Pillow 스크립트 client/diffpic.py로 중첩했습니다.*

레이아웃과 색상은 일치했고 오차 대부분은 서체 자간처럼 캡처 메타데이터에 남지 않는 속성으로 인해 글자 획이 1px 안팎 어긋난 테두리였습니다. AI 계층이 생성하는 텍스트 차이 노트는 MCP 단독 호출로는 생성되지 않았습니다.

## 검증 결과로 본 장단점

### 확인한 강점

- 도구 호출 두 번으로 3개 해상도 전체 캡처와 디자인 토큰, 블록 패딩, 요소 좌표가 사람용 `README.md`와 기계용 `capture.json`으로 동시 정리됩니다.
- 332개 전체 도구가 CLI와 MCP 양쪽으로 동일하게 열려 GUI 앱 없이 자동화 가능하며 초기 31개 노출 방식으로 컨텍스트 부담도 적습니다.
- Clean room과 Deep 권한 경계가 명확하고 응답마다 `limitations` 필드에 수집 제외 항목을 명시합니다.
- 수집 결과가 고유 id, confidence, coverage가 붙은 evidence 레코드로 구조화되어 에이전트가 근거를 인용하기 좋습니다.
- `web_pixels_compare`가 서로 높이가 다른 이미지도 공통 영역 기준으로 수 ms 내에 비교해 줍니다.

### 아쉬운 점과 한계

- 가짜 HOME 격리 시 macOS Chrome 키체인 대기로 95초 타임아웃이 발생하며 오류 메시지가 단순해 `--use-mock-keychain` 래퍼를 직접 구성해야 했습니다.
- `rebuild` 명령은 코딩 에이전트 로그인이 필수이며 에이전트 없이 Study만 단독 실행하는 CLI 플래그가 따로 없습니다.
- 콘텐츠가 짧은 화면은 하단 빈 여백이 유사도 점수를 부풀리므로 부분 영역 비교 시 사전 크롭이 필요합니다.
- `capture.json`에 인라인 data URI 이미지가 그대로 포함되어 533KB로 커졌고 `max-width` 오표기(390px에서 1360px)와 서브픽셀 여백, 숨김 헤딩 잔존이 섞여 있습니다.
- CLI 빌드는 3분 40초로 빠르지만 target 1.5GB와 cargo 캐시 698MB로 작업 폴더 2.2GB를 차지합니다.
- early alpha 단계여서 README 표기 도구 수 320개와 실제 구현 수 332개 등 문서 불일치가 있습니다.

> **주의: 설치 전 주의할 점: PATH 외부 에이전트 자동 실행과 프로필 복사**
>
> `rebuild`는 PATH 바깥의 앱 경로(ChatGPT.app 내 Codex 등)까지 탐색해 사용자 권한으로 실제 실행하며 Clean room 역시 OS 샌드박스가 아닙니다. `--allow-run`은 스크립트 실행 승인을 건너뛰고, `web_site_sign_in`은 가시적 브라우저 로그인 프로필을 설정 폴더에 복제하며, `setup`은 `~/.claude.json`과 `~/.claude/skills` 전역 경로를 수정합니다. 사내 화면 조사 시에는 가짜 HOME으로 격리하고 `--allow-run` 대신 클라이언트 승인을 유지하며 Deep 모드의 `page.html`에 화면 원문이 그대로 저장된다는 점을 유의해야 합니다.

## 실무 활용 시나리오

### 레거시 화면 이관 전 해상도별 as-is 스크린샷과 디자인 수치 아카이빙

일부 검증한 경로입니다. 이관 대상 화면마다 세 너비 `web_site_capture`와 Deep 모드를 실행해 스크린샷, 서체 및 여백 빈도, 브레이크포인트, 실패 요청을 근거 파일로 남길 수 있습니다. 정적 목록 화면으로 확인했으며 로그인이 필요한 사내 화면과 JSP 서버 렌더링 화면은 별도 검증이 필요합니다.

### 동일 테스트 데이터 기준 as-is 대 to-be 영역별 픽셀 유사도 측정

일부 검증한 경로입니다. 같은 너비의 전후 캡처를 `web_pixels_compare`에 넣어 수치화하되 빈 여백 왜곡을 막기 위해 대상 섹션만 잘라 비교해야 의미가 있으며, 누락된 버튼이나 컬럼 비교는 두 `capture.json`의 outline 대조 스크립트로 보완할 수 있습니다.

### 로그인된 Claude Code와 결합한 공통 영역 자동 재구현 및 90점 수렴 루프

아이디어 단계의 활용법입니다. 에이전트 계정이 연결된 환경에서 헤더나 검색 바 같은 소규모 영역부터 `rebuild`를 실행해 자동 수정 루프의 실효성을 확인하는 방식이며 이번 검증에서는 로그인 제약으로 생략했습니다.

### 현행 화면에서 추출한 색상 및 여백 빈도표와 신규 디자인 토큰 매핑

아이디어 단계의 활용법입니다. `capture.json`의 `design` 필드에 집계된 실제 색상, 글자 크기, 반경, 여백 빈도를 신규 디자인 시스템 토큰과 대조해 누락되거나 파편화된 스타일 값을 정리하는 데 쓸 수 있습니다.

## 도입 판단과 제약

Craft Anything은 자동 복제 앱을 표방하지만 AI 없이 동작하는 조사 및 픽셀 비교 MCP 도구만 떼어 써도 레거시 화면 기록에 실용적입니다. MCP 호출 두 번으로 세 너비 캡처와 스타일 요약이 남는 반면 부분 비교 시 여백 크롭과 macOS 격리 환경의 키체인 래퍼 설정은 직접 챙겨야 합니다.

도입 시에는 CLI만 단독 빌드해 `doctor`와 가짜 HOME 기반 `--dry-run`으로 변경 파일 목록부터 확인하는 순서를 권합니다.

```
git clone --depth 1 https://github.com/storytold/craft-anything && cd craft-anything
cargo build --release -p craft-anything-cli
./target/release/craft-anything-cli doctor
./target/release/craft-anything-cli setup --dry-run --client claude_code   # 바뀔 내용만 보기
```

*실행 결과*

```
Register: …/target/release/craft-anything-cli mcp
[create] Claude Code — …/home/.claude.json
    + {
    +   "mcpServers": {
    +     "craft-anything": {
    +       "args": [
    +         "mcp"
    +       ],
    +       "command": "…/target/release/craft-anything-cli"
    +     }
    +   }
    + }
[skill] …/home/.claude/skills
status: planned
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Rust 1.97.1(cargo 1.97.1), Chrome 158.0.8127.37 headless, Python 3 MCP 클라이언트, uv 기반 Pillow 및 websockets |
| 설치와 첫 실행 | 클론 및 CLI 빌드 약 4분(컴파일 3분 40초), 키체인 타임아웃 원인 분리 및 래퍼 구성을 포함해 첫 조사 성공까지 약 14분 소요 |
| 라이선스와 GitHub 스타 | MIT OR Apache-2.0이며 GitHub API 표기는 Apache-2.0, 스타 46,605개 (2026-12-01 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/craft-anything` (44MB, 커밋 5eb87e3, 2026-11-30 Prepare Craft Anything 0.7.0) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/craft-anything` 총 2.2GB(target 1.5GB, cargo-home 698MB), 원본 5550 포트와 재작성본 5551 포트 사용 후 종료했으며 기존 점유 포트 5555는 회피함 |
| 폴더 밖에 남은 것 | `~/.cache/uv`의 Pillow 및 websockets 캐시, 시스템 임시 폴더의 0KB 빈 `com.google.Chrome.*` 디렉터리(동시 작업과 생성 시점 중첩), Chrome 실행 시 시스템 GoogleUpdater `--wake` 호출 로그 외 없음. 모든 서버와 브라우저 프로세스 종료 확인 |

```
W=~/Desktop/Dev/OSS/work/craft-anything
git clone --depth 1 https://github.com/storytold/craft-anything repos/craft-anything
CARGO_HOME=$W/cargo-home CARGO_TARGET_DIR=$W/target cargo build --release -p craft-anything-cli --locked
# client/ca.sh: env -i HOME=$W/home PATH=/usr/bin:/bin:/usr/sbin:/sbin TMPDIR=$W/tmp/ \
#   CRAFT_ANYTHING_CONFIG_DIR=$W/config CRAFT_ANYTHING_NO_KEYCHAIN=1 $W/target/release/craft-anything-cli "$@"
./client/ca.sh --version                       # craft-anything-cli 0.7.0
./client/ca.sh commands --json                 # 332
./client/ca.sh capabilities --json; ./client/ca.sh --deep capabilities --json
./client/ca.sh doctor --format text
python3 -m http.server 5550 --bind 127.0.0.1   # demo/ (original, section, hello)
python3 -I client/mcp_run.py client/plan-study-clean.json …  -- ./client/ca.sh --allow-run mcp   # 95초 타임아웃
./client/probe.sh $W http://127.0.0.1:5550/hello/index.html                                     # Page.navigate 무응답
PROBE_ENV=env ./client/probe.sh …; PROBE_EXTRA=--use-mock-keychain ./client/probe.sh …          # 둘 다 성공
./client/ca.sh settings-set --key engines.tools.chromium --value '"$W/bin/chrome-mock-keychain"'
python3 -I client/mcp_run.py client/plan-study-clean.json …  -- ./client/ca.sh --allow-run mcp   # 7.6초
python3 -I client/mcp_run.py client/plan-study-deep.json …   -- ./client/ca.sh --deep --allow-run mcp
./client/ca.sh rebuild http://127.0.0.1:5550/section/index.html "Recreate this website" --projects-dir $W/projects --rounds 0 --unattended
python3 -I client/mcp_run.py client/plan-section.json …      -- ./client/ca.sh --allow-run mcp
python3 -m http.server 5551 --bind 127.0.0.1   # demo/rebuild (직접 쓴 58줄 HTML)
python3 -I client/mcp_run.py client/plan-check-r1.json …     -- ./client/ca.sh --allow-run mcp
python3 -I client/mcp_run.py client/plan-check-r1-crop.json … -- ./client/ca.sh mcp
python3 -I client/mcp_run.py client/plan-noconsent.json …    -- ./client/ca.sh mcp            # consent_required
./client/ca.sh setup --dry-run --client claude_code --format text
```
