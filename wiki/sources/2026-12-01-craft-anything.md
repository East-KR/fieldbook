---
name: 2026-12-01-craft-anything
description: "원문 글: Craft Anything으로 목록 화면을 세 너비에서 재고, 헤더 한 조각을 다시 만들어 비교해 봤어요. 웹사이트·앱·게임을 조사 도구로 살펴보고, 코딩 에이전트가 다시 만든 결과를 원본과 비교하게 해 주는 Rust 앱이에요. 같은 도구가 CLI 명령과 MCP 도구로도 나와요."
metadata:
  type: "article"
  title: "Craft Anything으로 목록 화면을 세 너비에서 재고, 헤더 한 조각을 다시 만들어 비교해 봤어요"
  date: "2026-12-01"
  repo: "storytold/craft-anything"
  tags: ["AI×FE", "MCP", "레거시 현대화", "화면 비교"]
  reading_minutes: 22
  byline: "2026년 12월 1일 읽는 데 22분 github.com/storytold/craft-anything 0.7.0 · 클론 5eb87e3 직접 빌드"
  human_page: "../../site/2026-12-01-craft-anything.html"
---

# Craft Anything으로 목록 화면을 세 너비에서 재고, 헤더 한 조각을 다시 만들어 비교해 봤어요

웹사이트·앱·게임을 조사 도구로 살펴보고, 코딩 에이전트가 다시 만든 결과를 원본과 비교하게 해 주는 Rust 앱이에요. 같은 도구가 CLI 명령과 MCP 도구로도 나와요.

## 세 줄 요약

- Craft Anything은 대상을 조사(Study)하고, 코딩 에이전트에게 새로 만들게(Build) 한 뒤, 원본과 비교(Check)하는 Rust 앱이에요. 도구 332개가 그대로 CLI 명령이자 MCP 도구라서 앱 창 없이도 쓸 수 있어요.
- CLI만 빌드(3분 40초)해서 MCP로 Fieldbook 목록 화면을 조사했어요. 1440·768·390px 스크린샷과 디자인 토큰, 너비별 레이아웃이 7.6초 만에 파일로 나왔어요. 다만 가짜 HOME에서는 Chrome이 키체인을 기다리다 멈춰서 우회가 필요했고, 공식 다시 만들기는 코딩 에이전트 로그인이 필요해 해 보지 못했어요. 대신 제가 에이전트 역할을 맡아 헤더와 필터 바를 다시 만들고 같은 비교 도구로 재 보니, 그 영역만 잘라 비교했을 때 평균 98점이 나왔어요.
- 레거시 화면을 옮기기 전에 as-is를 너비별로 남겨 두고, to-be를 숫자로 비교해 보고 싶은 FE 개발자에게 맞아요.

레거시 화면을 새 스택으로 옮길 때 가장 먼저 하는 일은 지금 화면이 어떻게 생겼는지 남기는 거예요. 보통은 화면을 열어 캡처하고, 개발자 도구로 여백과 색을 하나씩 재요. 너비를 바꿔 가며 같은 일을 반복하다 보면 금방 지쳐요.

Craft Anything은 이 일을 도구로 해 준다고 해요. 웹사이트를 열어 여러 너비로 찍고, 글꼴·색·여백 같은 값을 재서 파일로 남기고, 코딩 에이전트가 다시 만든 결과를 원본과 세 너비에서 비교해 얼마나 닮았는지 숫자로 알려 준대요. as-is 기록과 to-be 검증을 한 도구로 할 수 있을지 궁금했어요.

이번에는 데스크톱 앱 창을 띄우지 않고, CLI와 MCP 도구만으로 Fieldbook의 글 목록 화면을 조사했어요. 다시 만들기 단계는 제가 에이전트 역할을 맡아 화면 한 조각으로 작게 흉내 내 봤어요.

## 조사하고, 다시 만들고, 비교하는 엔진

Craft Anything은 ArtCraft 팀이 만든 오픈소스 앱이에요. README가 설명하는 흐름은 네 단계예요. 대상을 정하고 원하는 것을 말하면 Study(원본 조사), Build(코딩 에이전트가 새 프로젝트를 만듦), Check(원본과 비교해 다른 점을 나열), Ready(결과를 열거나 고칠 점을 요청) 순서로 진행해요. 웹사이트 말고도 데스크톱 앱, 모바일 앱, 게임, 파일을 다룬다고 해요.

엔진은 Rust로 쓰였고, egui 데스크톱 앱과 CLI, MCP 서버가 같은 엔진을 써요. 모든 도구가 CLI 하위 명령(`web-site-capture`)이자 MCP 도구(`web_site_capture`)라서, Claude Code 같은 에이전트가 앱 없이 엔진을 직접 부를 수 있어요. 조사에는 AI가 필요 없고, 다시 만들기에만 코딩 에이전트가 필요해요. README는 Claude Code를 먼저 지원한다고 적고 있어요.

조사 방식은 두 가지예요. 기본값인 Clean room은 방문자가 보는 것(스크린샷, 보이는 글자, 잰 레이아웃, 색, 글꼴, 여백)만 쓰고 페이지 소스나 스크립트는 읽지 않아요. Deep은 모든 도구를 써서 HTML, CSS 규칙, 스크립트, 요청까지 읽어요. README는 Clean room이 OS 샌드박스가 아니라 무엇을 제공하고 거절할지에 대한 규칙일 뿐이라고 분명히 적어 두었어요. 프로젝트 상태는 early alpha예요.

*[그림] web\_site\_capture가 저장한 Fieldbook 목록 화면 스크린샷 세 장이에요. 실제 파일은 페이지 전체 높이(1358·1912·3459px)인데, 여기서는 윗부분만 잘라 나란히 붙였어요.*

## 직접 써 봤어요

macOS 26.6.2, Apple M5 Pro 맥에서 Rust 1.97.1로 CLI를 빌드하고, 설치된 Chrome 158을 headless로 띄워 썼어요. 데스크톱 앱은 창이 뜨기 때문에 실행하지 않았어요. 대신 작은 MCP 클라이언트 스크립트(`client/mcp_run.py`)가 에이전트처럼 도구를 불렀어요. CLI는 `env -i`로 환경 변수를 비우고, HOME과 설정 폴더, 임시 폴더를 모두 작업 폴더 안으로 돌린 래퍼(`client/ca.sh`)로 실행했어요. 조사 대상은 Fieldbook 목록 화면(`site/index.html`)을 작업 폴더에 복사해 5550 포트에 띄운 것이고, 다시 만든 화면은 5551 포트에 띄웠어요. 출력의 긴 경로는 `…`로 줄였어요.

### CLI만 빌드하기

설치 전에 빌드 스크립트부터 훑었어요. `build.rs`는 cfg 별칭 설정, Windows 전용 리소스, 번역 파일 합치기뿐이었고, 원격 스크립트를 받아 실행하는 단계는 없었어요. 의존성은 crates.io와 GitHub의 craft-libs에서 받아요. README는 `cargo install`로 전역 설치를 안내하지만, 데스크톱 앱(egui)은 빼고 CLI 패키지만, 캐시와 결과물은 작업 폴더 안에 두도록 빌드했어요.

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

크레이트 392개를 컴파일하는 데 3분 40초 걸렸어요. 바이너리는 33.7MB인데, 빌드 결과물(target) 1.5GB와 받은 의존성(cargo-home) 698MB가 작업 폴더에 남아요. 릴리스 페이지에 서명된 macOS CLI zip(0.6.1)도 있지만, 클론과 같은 코드(0.7.0 준비 커밋)를 쓰려고 직접 빌드했어요.

### 도구 332개와 기본 모드 확인하기

`commands`로 도구 목록을, `capabilities`로 지금 쓸 수 있는 도구와 찾은 외부 엔진을 봤어요.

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

README의 320개, `docs/tools.md`의 311개(엔진 도구만)와 달리 이 커밋에서는 332개였어요. 기본 모드는 Clean room이고, 웹사이트 도구 24개 가운데 9개만 쓸 수 있어요. 열기, 캡처, 메뉴 상태 캡처, 스크린샷, 픽셀 비교, 닫기, 로그인 관련 도구예요. 페이지 소스를 보는 `web_page_show` 같은 도구는 Deep에서만 열려요. Ghidra, adb, Frida 같은 외부 엔진은 없어도 되고, 웹사이트 조사에는 Chromium 계열 브라우저 하나면 돼요.

`doctor`는 설치 상태를 한 번에 점검해 줘요.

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

### MCP로 붙어서 도구 묶음 켜기

에이전트가 하듯 stdio로 `craft-anything-cli mcp`를 띄웠어요. 처음에는 Essentials 묶음만 보여서 도구가 31개예요. 웹사이트 도구는 `enable_toolset`으로 켜야 목록에 나타나요. 도구 정의 332개를 처음부터 다 올리지 않아서 에이전트 컨텍스트를 아끼는 구조예요.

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

`--allow-run`은 페이지 스크립트를 실행하는 도구를 묻지 않고 허용하는 플래그예요. 이 플래그 없이 부르면 `web_site_open`은 바로 `consent_required`를 돌려주고, 판단은 클라이언트의 승인 흐름에 맡겨요. 제 페이지만 열 거라서 이번에는 켰어요.

*실행 결과*

```
→ web_site_open {"url": "http://127.0.0.1:5550/hello/index.html", "signed_in": false}  (0 ms)
isError: … "code":"consent_required" … "message":"Open a website runs code or changes a device, so it needs your OK first."
```

### 첫 시도는 95초 타임아웃: 키체인을 기다리던 Chrome

그런데 처음 돌렸을 때는 페이지가 열리지 않았어요.

*실행 결과*

```
→ web_site_open {"url": "http://127.0.0.1:5550/original/index.html", "width": 1440, "height": 900, "signed_in": false}  (95003 ms)
isError: … "code":"timed_out","message":"the browser did not answer in time." …
```

브라우저는 떴고, 연결만 확인하는 `web-browser-connect`는 0.29초 만에 답했어요. 그래서 Craft Anything이 Chrome에 보내는 CDP 명령을 작은 파이썬 스크립트(`client/cdp_probe.py`)로 같은 순서대로 보내 봤어요. 설정 명령은 모두 1ms 안에 답했는데 `Page.navigate`만 답이 없었어요. 정적 서버 로그에도 요청이 오지 않았어요.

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

환경 변수를 그대로 물려주면 같은 명령이 3ms에 끝났어요. 차이는 가짜 HOME이었어요. macOS Chrome은 쿠키를 암호화하려고 로그인 키체인을 쓰는데, 가짜 HOME에는 키체인이 없으니 네트워크 쪽이 그걸 기다리며 멈춘 것으로 보여요. Chrome의 `--use-mock-keychain` 플래그를 붙이자 바로 풀렸어요.

*실행 결과*

```
Page.navigate                              3 ms  events=6  {"frameId": "4391…", "loaderId": "3C51…", "isDownload": false}
Page.loadEventFired after 6 ms
```

Craft Anything은 macOS에서는 이 플래그를 붙이지 않아요(Linux에서는 `--password-store=basic`을 붙여요). 그래서 플래그를 붙여 Chrome을 실행하는 셸 스크립트를 작업 폴더에 두고, 설정에서 브라우저 경로를 그 스크립트로 바꿨어요. 설정 파일도 `CRAFT_ANYTHING_CONFIG_DIR`로 작업 폴더 안에 있어요.

```
# bin/chrome-mock-keychain
exec "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --use-mock-keychain "$@"

./client/ca.sh settings-set --key engines.tools.chromium \
  --value '"…/work/craft-anything/bin/chrome-mock-keychain"'
```

평소처럼 실제 HOME으로 쓰면 생기지 않을 문제예요. 대신 그때는 Chrome이 이 맥 사용자의 로그인 키체인에 접근해요. 격리해서 돌리려면 이 우회가 필요하다는 점을 알아 두면 좋겠어요.

### 목록 화면을 열고 세 너비로 캡처하기

이제 Clean room 그대로 목록 화면을 열고, Check 단계의 기본값과 같은 세 너비(1440·768·390px)로 캡처했어요. 메뉴·팝업 상태 캡처와 페이지 소스 보기도 함께 불러 봤어요.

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

열기 2.6초, 세 너비 캡처 4.5초, 서버를 띄우고 닫기까지 모두 7.6초였어요. 결과 폴더에는 스크린샷 세 장과 `capture.json`, 사람이 읽는 `README.md`가 생겨요. 상태 캡처는 `aria-expanded`, `aria-haspopup`, 탭, `<summary>`를 찾아 하나씩 열어 보는데, 이 화면의 태그 칩은 `aria-pressed` 버튼이라 열 것이 없다고 나왔어요. `web_page_show`는 Clean room이 거절하면서 Deep을 켜는 방법을 알려 줬어요.

캡처 폴더의 `README.md`는 이렇게 생겼어요.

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

글꼴, 글자 크기, 글자색, 배경색, 모서리 반경, 여백 값을 많이 쓰인 순서로 모으고, 너비마다 블록별 패딩과 한 줄에 놓인 개수(per row)를 적어 줘요. 390px에서 본문 좌우 패딩이 40에서 20으로 줄어든 것도 잡혔어요. `capture.json`에는 여기에 더해 요소 79개의 위치(box), 글꼴, 색을 담은 outline과 링크, 헤딩, 보이는 글자 전체가 들어 있어요.

그대로 믿기 어려운 값도 있었어요. 390px 화면인데 column이 "1360 px"로 적혀 있는데, 실제 너비가 아니라 `max-width` 값으로 보여요. 여백 목록에는 `0.015625px`, `49.2656px` 같은 계산 중간값도 섞여 있었어요. 그리고 `capture.json`이 533KB였는데, 그중 약 505KB가 outline에 통째로 들어간 썸네일 5장의 `data:` URI였어요. 이미지를 data URI로 넣은 화면이라면 이 파일을 에이전트에게 넘기기 전에 줄이는 게 좋겠어요.

### Clean room과 Deep의 차이 보기

같은 화면을 `--deep`으로 다시 조사했어요. 도구 호출은 같고, 출력 폴더만 다르게 했어요.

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

Deep에서는 렌더링된 HTML(`page.html`, 1.1MB), CSS가 레이아웃을 바꾸는 지점(700px, 1100px), 로드 중 실패한 요청(favicon 404), 접근성 요약이 더해졌어요. `capture.json`에는 `breakpoints`, `health`, `meta`, 읽지 못한 스타일시트 수(1개, 외부 CDN의 글꼴 CSS로 보여요)가 늘어 1MB가 됐어요. `web_page_show`는 DOM 요약, 스크립트 목록, 접근성 트리, 콘솔 항목을 줬고, 쿠키와 저장소 값은 남기지 않는다고 적혀 있어요. Clean room은 같은 페이지를 열어도 로드 오류를 보고하지 않으니, as-is 기록이 목적이라면 브레이크포인트와 실패 요청까지 나오는 Deep이 더 쓸모 있었어요.

### 공식 다시 만들기는 에이전트 로그인에서 멈췄어요

CLI의 `rebuild`는 Study부터 Ready까지 한 번에 돌리는 명령이에요. 코딩 에이전트 없이 어디까지 가는지 봤어요.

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

PATH를 `/usr/bin:/bin`으로 좁혔는데도 ChatGPT 앱 안에 든 Codex CLI를 찾아 백엔드로 추가했어요. 소스를 보니 알려진 앱 설치 위치를 따로 뒤져요. 찾은 Codex를 실제로 실행해 로그인 여부를 확인했고(가짜 HOME에 `.codex/tmp`가 생겼어요), 로그인이 안 돼 있어서 Study 전에 멈췄어요. 프로젝트 폴더에는 `craft.json`(상태 `needs_you`), `inbox/`, 실행 로그만 남았어요. 계정 로그인이 필요한 단계라 더 진행하지 않았어요.

문서(`docs/claude-code.md`, `docs/STATUS.md`)와 소스로 본 나머지 흐름은 이래요. 직접 해 보지 않은 부분이에요.

- Build: 설치된 `claude`를 `claude -p <task> --output-format stream-json`으로 띄우고, Craft Anything의 MCP 서버를 `--mcp-config`로 붙여요. 파일 쓰기나 명령 실행은 `--permission-prompt-tool mcp__craft-anything__core_action_approve`를 거치는데, 프로젝트 `app/` 폴더 안 편집과 정해진 빌드 명령만 기본으로 허용해요.
- Check: 빌드한 사이트를 직접 띄우고 `web_site_open`과 `web_site_capture`로 같은 세 너비를 찍은 뒤, 너비마다 `web_pixels_compare`(`common_area: true`, `tolerance: 24`)로 원본과 비교해요. 점수는 (layout + detail) × 50이고, 글자·구조·디자인 값 차이를 노트로 붙여요. 기본 목표는 90점이에요.
- 고치기: 목표에 못 미치면 노트를 에이전트에게 돌려 다시 고치게 해요. 앱은 최대 6번, CLI는 기본 2번까지 돌려요.
- STATUS.md에는 2026-10-18 Windows 10 CLI에서 웹사이트 클론이 1.5분 만에 96%로 Ready에 이르렀다는 기록이 있어요.

### 제가 에이전트가 되어 헤더 한 조각 다시 만들기

공식 Build는 못 했지만, Check가 쓰는 도구는 MCP로 직접 부를 수 있어요. 그래서 제가 에이전트 역할을 맡아 아주 작게 흉내 냈어요. 대상은 목록 화면 맨 위의 헤더와 검색·태그 필터 바예요. 원본에서 카드 목록만 CSS로 숨긴 페이지(`section/index.html`)를 Clean room으로 세 너비 캡처하고, 그 캡처의 README와 outline 위치값, 디자인 토큰, 스크린샷만 보고 HTML 한 파일(58줄)을 새로 썼어요. 브레이크포인트는 Clean room 캡처에 없어서 1000px과 600px으로 짐작했어요. 다만 제 사이트라 원본 소스를 본 적이 있으니 엄밀한 클린룸은 아니에요.

그다음 Check와 같은 순서로 비교했어요. 다시 만든 화면을 5551 포트에 띄워 같은 세 너비로 캡처하고, 너비마다 `web_pixels_compare`를 불렀어요.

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

숫자가 너무 좋게 나왔어요. 페이지가 짧아서 스크린샷이 뷰포트 높이인 900px로 찍혔고, 그 대부분이 양쪽 모두 빈 흰 영역이에요. 소스 주석에도 layout 값만 보면 거의 빈 페이지에 후하다고 적혀 있어요. 그래서 실제 헤더와 필터 바가 있는 윗부분만 잘라(240·340·480px) 같은 도구로 다시 비교했어요.

| 너비 | 900px 전체 비교 layout / detail / 점수 | 섹션만 잘라 비교 layout / detail / 점수 | 다른 픽셀 |
| --- | --- | --- | --- |
| 1440px | 100% / 99.35% / 99.7 | 100% / 97.55% / 98.8 | 7,645 |
| 768px | 100% / 98.81% / 99.4 | 100% / 96.92% / 98.5 | 6,193 |
| 390px | 99.93% / 97.65% / 98.8 | 99.87% / 93.94% / 96.9 | 6,667 |

점수는 Check와 같은 식 (layout + detail) × 50으로 제가 계산했어요. 섹션만 보면 평균 98.0이고 390px이 가장 낮았어요. 다른 픽셀 수가 자르기 전후로 같으니, 차이는 모두 이 영역 안에 있었다는 뜻이에요. 도구는 픽셀 데이터를 돌려주지 않아서, 어디가 다른지는 별도 스크립트로 빨갛게 칠해 봤어요.

*[그림] 390px에서 원본(왼쪽), 다시 만든 것(가운데), 채널 차가 24를 넘는 픽셀(오른쪽, 빨강)이에요. Craft Anything이 저장한 스크린샷 두 장을 제 Pillow 스크립트(client/diffpic.py)로 겹쳤어요.*

배치와 크기, 색은 거의 맞았고, 차이는 대부분 글자가 1px 안팎 어긋난 테두리였어요. 제목 "Fieldbook"의 자간처럼 캡처에 기록되지 않는 값은 짐작할 수밖에 없었어요. Check 단계가 붙인다는 패딩·색·글꼴 차이 노트는 AI 레이어 안에서 만들어져서 MCP 도구로는 받을 수 없었어요. 고쳐서 다시 재는 두 번째 라운드는 하지 않았어요.

## 써 보니

### 좋았던 점

- 세 너비 스크린샷과 디자인 토큰, 너비별 레이아웃, 요소 위치가 도구 두 번 호출로 파일에 남아요. 사람이 읽는 `README.md`와 에이전트가 읽는 `capture.json`이 함께 나와요.
- 모든 도구가 CLI 명령이자 MCP 도구라서 앱 없이 스크립트나 에이전트로 그대로 쓸 수 있었어요. 처음에는 Essentials만 보이고 필요한 묶음을 켜는 방식이라 도구 목록도 가벼워요.
- Clean room과 Deep의 경계가 분명해요. Clean room에서 소스를 보는 도구는 이유와 켜는 방법을 담아 거절하고, 결과마다 `limitations`로 무엇을 보지 않았는지 적어 줘요.
- 결과가 id, confidence, coverage가 붙은 evidence 레코드로 와서, 에이전트가 근거를 인용하기 좋아요.
- `web_pixels_compare`는 높이가 다른 두 이미지도 공통 영역으로 비교하고, 몇 ms 만에 끝나요.

### 아쉬웠던 점

- 가짜 HOME으로 격리하면 macOS Chrome이 키체인을 기다리며 멈춰요. 오류는 "the browser did not answer in time." 한 줄뿐이라, `--use-mock-keychain`을 붙이는 래퍼를 직접 찾아 만들어야 했어요.
- 공식 다시 만들기는 로그인된 코딩 에이전트가 있어야 시작돼요. 에이전트 없이 Study만 돌리는 CLI 옵션은 이번에 찾지 못했어요.
- 짧은 페이지는 뷰포트 높이로 찍혀서 빈 영역이 점수를 올려요. 일부만 비교하려면 직접 잘라야 해요.
- `capture.json`에 data URI 이미지가 통째로 들어가 533KB까지 커졌어요. 390px에서 column이 1360px로 적히는 것처럼 `max-width`를 그대로 옮긴 값과 계산 중간값 여백이 섞여 있고, CSS로 숨긴 요소의 헤딩도 Headings 목록에 남았어요.
- 빌드는 3분 40초로 빨랐지만 작업 폴더가 2.2GB로 커졌어요(target 1.5GB, cargo 캐시 698MB).
- early alpha예요. README의 도구 수(320)와 실제 수(332)도 맞지 않았어요.

> **주의: 주의: 코딩 에이전트를 스스로 찾아 실행하고, 브라우저 내용은 에이전트에게 넘어가요**
>
> `rebuild`는 PATH 밖의 알려진 위치(이번에는 ChatGPT.app 안의 Codex)까지 뒤져 코딩 에이전트를 찾고, 찾은 프로그램을 실행해 로그인 여부를 확인해요. 그 에이전트는 이 맥 사용자의 계정과 권한으로 돌고, README도 Clean room이 OS 샌드박스가 아니라고 적고 있어요. `--allow-run`을 켜면 페이지 스크립트를 실행하는 도구가 승인 없이 돌아요. `web_site_sign_in`은 보이는 브라우저 창을 띄워 로그인하게 하고, 그 프로필을 설정 폴더에 복사해 두었다가 다음 조사에 써요. `setup`은 `~/.claude.json`에 MCP 서버를 넣고 `~/.claude/skills`에 스킬도 설치해요. 사내 화면에 쓸 거라면 가짜 HOME이나 별도 계정에서 돌리고, `--allow-run` 대신 클라이언트 승인을 거치고, Deep 캡처의 `page.html`에는 화면에 보인 내용이 그대로 저장된다는 점을 기억하세요.

## 어디에 써먹을 수 있을까

### 레거시 화면을 옮기기 전에 as-is 기록하기 (목록 화면으로 해 봤어요)

옮길 화면마다 `web_site_capture`를 세 너비로 돌려 두면 스크린샷과 함께 글꼴·색·여백 값, 너비별 패딩과 배치가 파일로 남아요. Deep으로 돌리면 브레이크포인트와 로드 중 실패한 요청까지 남아서, 옮기기 전 화면이 원래 어떤 상태였는지 보여 주는 근거가 돼요. 이번에는 정적인 목록 화면 하나로만 해 봤어요. 로그인이 필요한 사내 화면은 `web_site_sign_in`으로 보이는 창에서 직접 로그인해야 해서 해 보지 않았어요. JSP 같은 서버 렌더링 화면도 브라우저로 여는 방식이라 같은 도구로 될 것 같지만 확인하지 않았어요.

### to-be 화면을 as-is와 숫자로 비교하기 (한 조각 해 봤어요)

같은 너비의 as-is와 to-be 스크린샷을 `web_pixels_compare`에 넣으면 layout과 detail 유사도가 나와요. 이번처럼 화면 일부만 비교하려면 그 영역을 잘라야 숫자에 의미가 생겨요. 데이터가 다르면 픽셀도 달라지니, 같은 테스트 데이터로 두 화면을 띄우는 준비가 먼저 필요해요. 빠진 버튼이나 컬럼 같은 구조 차이는 두 `capture.json`의 outline을 비교하는 편이 맞을 것 같은데, 이건 아이디어예요.

### 에이전트에게 화면 재구현을 맡기고 스스로 재게 하기 (아이디어)

Claude Code가 로그인된 환경이라면 `rebuild`가 Study, Build, Check를 돌리며 목표 점수(90점)에 닿을 때까지 고치게 해요. 헤더나 검색 바 같은 작은 공통 영역부터 맡겨 보고, 점수와 노트가 쓸 만한지 보는 게 좋겠어요. 이번에는 로그인이 필요해 해 보지 않았어요.

### as-is 디자인 토큰을 새 디자인 시스템에 맞춰 보기 (아이디어)

`capture.json`의 `design` 항목은 실제로 쓰인 색, 글자 크기, 반경, 여백을 쓰인 횟수와 함께 줘요. as-is에서 뽑은 값을 to-be 디자인 시스템 토큰에 대응시켜 보면, 옮긴 뒤 빠지거나 새로 생긴 값을 찾을 수 있을 거예요.

## 마치며

Craft Anything은 다시 만들기 앱으로 소개되지만, 이번에 써 보니 조사 도구만으로도 쓸모가 있었어요. 화면 하나를 세 너비로 찍고 값을 재서 파일로 남기는 일이 MCP 호출 두 번이면 끝났어요. 다시 만들기는 코딩 에이전트 로그인이 있어야 해서 직접 확인하지 못했고, 제가 흉내 낸 한 조각에서는 비교 점수가 빈 영역을 넣느냐에 따라 달라졌어요. 레거시 화면을 옮기기 전에 as-is를 남겨 두고 싶은 FE 개발자라면 CLI만 빌드해서 써 볼 만해요. 아직 early alpha이고, 격리해서 돌릴 때는 Chrome 키체인 우회가 필요해요.

시작하려면 CLI를 빌드하고 `doctor`로 확인한 다음 에이전트에 등록해요. 이번에는 가짜 HOME에서 `--dry-run`으로 무엇이 바뀌는지만 봤고, 실제 등록은 하지 않았어요.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Rust 1.97.1(cargo 1.97.1), Chrome 158.0.8127.37 headless, Python 3 MCP 클라이언트, uv(Pillow, websockets) |
| 설치·첫 실행까지 | 클론부터 빌드 완료까지 약 4분(빌드 3분 40초). 첫 조사 성공까지 약 14분이었고, 대부분 키체인 문제를 찾는 데 썼어요. |
| 라이선스 · 스타 | MIT OR Apache-2.0(README 기준, GitHub API는 Apache-2.0으로 표시) · ★ 46,605 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/craft-anything` (44MB), 커밋 5eb87e3 (2026-11-30, "Prepare Craft Anything 0.7.0") |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/craft-anything` (2.2GB: target 1.5GB, cargo-home 698MB). 포트 5550(원본), 5551(다시 만든 것). 5555는 이미 다른 프로세스가 쓰고 있어 피했어요. |
| 폴더 밖에 남은 것 | uv 캐시(`~/.cache/uv`, Pillow·websockets). 시스템 임시 폴더의 빈 `com.google.Chrome.*` 폴더 여러 개(각 0KB, 생긴 시각이 이번 실행과 겹치지만 동시에 돌던 다른 분석과 구분하지 못했어요). Chrome을 띄울 때 Chrome이 이 맥 사용자 Library의 GoogleUpdater를 깨웠어요(`--wake` 로그). 띄운 서버와 브라우저는 모두 껐어요. |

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
