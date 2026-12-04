---
name: craft-anything
description: 웹사이트·앱·게임을 조사 도구로 살펴보고(Study) 코딩 에이전트에게 다시 만들게 한 뒤(Build) 원본과 세 너비에서 비교하는(Check) Rust 앱이자 도구 332개짜리 CLI·MCP 서버. as-is 화면을 너비별로 기록하거나, to-be를 픽셀 유사도로 비교하거나, 격리 실행 시 Chrome 키체인 문제와 에이전트 자동 탐지를 확인할 때 읽는다.
aliases: ["Craft Anything", "craft-anything", "craft-anything-cli", "storytold/craft-anything", "크래프트 애니싱", "ArtCraft", "web_site_capture", "web_pixels_compare", "web_site_open", "Clean room", "Deep mode"]
metadata:
  type: tool
  repo: storytold/craft-anything
  homepage: https://github.com/storytold/craft-anything
  license: MIT OR Apache-2.0
  tags: [AI×FE, MCP, 레거시 현대화, 화면 비교]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-craft-anything]
  goals: [legacy-modernization, fe-qa]
  use_when: "레거시 화면을 옮기기 전에 as-is를 세 너비(1440·768·390px) 스크린샷과 디자인 토큰·너비별 레이아웃으로 남기거나, 다시 만든 화면 조각을 as-is와 픽셀 유사도로 잴 때. Clean room 조사 세션이 7.6초였고 직접 다시 만든 헤더·필터 바는 섹션만 잘라 평균 98.0점이었다(정적 화면 하나, 1회)."
  avoid_when: "콘솔·네트워크·성능으로 원인을 찾을 때(chrome-devtools-mcp), 짧은 페이지를 통째로 비교할 때(빈 영역이 점수를 올림), 격리 없이 `rebuild`를 돌릴 때(PATH 밖 코딩 에이전트까지 찾아 설정에 넣고 실행했다). (문서 기준) Build·Check 재구현 품질은 로그인에서 멈춰 확인하지 못했다."
  install_risk: high
  cost: "CLI 소스 빌드 3분 40초(target 1.5GB, cargo 698MB, 바이너리 33.7MB), Clean room 조사 세션 7.6초(세 너비 캡처 4.5초), Deep 캡처 page.html 1.1MB(1회)"
  evidence: one-run
---

## Current picture

- ArtCraft 팀의 오픈소스 Rust 앱이다. 대상을 Study(조사) → Build(코딩 에이전트가 새 프로젝트를 만듦) → Check(원본과 비교) → Ready 순서로 다시 만든다. 상태는 early alpha. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 같은 엔진을 egui 데스크톱 앱, CLI, [[mcp]] 서버가 쓴다. 클론 5eb87e3(0.7.0 준비 커밋)에서 도구는 332개이고 모두 CLI 하위 명령이자 MCP 도구다(README는 320, `docs/tools.md`는 엔진 도구 311). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 직접 해 본 것: CLI만 빌드(3분 40초), `env -i`와 가짜 HOME으로 격리해 MCP로 Fieldbook 목록 화면을 Clean room과 Deep으로 조사, 세 너비(1440·768·390px) 캡처, 헤더·필터 바 한 조각을 직접 다시 만들어 `web_pixels_compare`로 비교. 데스크톱 앱은 창이 떠서 실행하지 않았다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 해 보지 못한 것: 공식 `rebuild`(Build·Check 루프). 코딩 에이전트 로그인이 필요해 Study 전에 멈췄다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 핵심 수치: Clean room 조사 세션 전체 7.6초(`web_site_open` 2560ms, 세 너비 `web_site_capture` 4469ms). 직접 만든 섹션의 비교 점수는 900px 전체 기준 평균 99.3, 섹션만 잘라 평균 98.0. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 가장 중요한 주의점: 가짜 HOME으로 격리하면 macOS Chrome이 키체인을 기다리며 `Page.navigate`에 답하지 않아 `web_site_open`이 95초 뒤 `timed_out`으로 실패한다. `--use-mock-keychain`을 붙이는 래퍼를 `engines.tools.chromium`에 지정해 풀었다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 또 하나: `rebuild`는 PATH 밖 알려진 위치(ChatGPT.app 안의 Codex)까지 뒤져 코딩 에이전트를 찾고 실행해 로그인 여부를 확인한다. Clean room은 OS 샌드박스가 아니다(README). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Tools and modes, Capture outputs, Rebuild and Check flow, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) as-is 기록 도구로 맞다: Clean room `web_site_capture` 한 번(4.5초)이 세 너비 전체 페이지 스크린샷과 `capture.json`(디자인 토큰, 너비별 레이아웃, 요소 79개 outline)을 남겼고, Deep은 브레이크포인트·실패 요청·렌더링 HTML까지 더했다(정적 목록 화면 하나, 1회). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (판정) to-be 픽셀 비교는 영역을 잘라야 숫자가 뜻을 갖는다: 직접 다시 만든 헤더·필터 바가 900px 전체로는 평균 99.3, 섹션만 잘라 98.0이었고 차이는 대부분 1px 글자 어긋남과 자간이었다. 짧은 페이지는 빈 흰 영역이 유사도를 올린다. Clean room 캡처에는 브레이크포인트·로드 오류가 없어 재구현 때 짐작해야 했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (판정) 같은 Chrome CDP 도구라도 쓰임이 갈린다: 다시 만들기용 캡처·픽셀 점수는 이 도구, 콘솔·네트워크·성능 원인 찾기는 [[chrome-devtools-mcp]], 배포물 정적 분석은 [[rea]]다([[legacy-modernization]] 단계 지도). [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) 핵심인 `rebuild`(Build·Check 루프)는 코딩 에이전트 로그인에서 멈춰 재구현 품질은 판단 근거가 없다. STATUS.md의 "1.5분 만에 96%" 기록과 로그인 화면용 `web_site_sign_in`은 문서 기준이다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (판정) install_risk high: 기준 1의 "다른 코딩 에이전트를 찾아 설정에 넣고 실행". `rebuild`가 PATH 밖 앱 위치(ChatGPT.app 안의 Codex)까지 뒤져 백엔드로 설정에 넣고 실행해 로그인을 확인했다(관찰, [[cautions]] 10번). 빌더는 사용자 계정·권한으로 돌고 Clean room은 OS 샌드박스가 아니다(README). 그 밖에 사람이 부르는 `setup`의 `~/.claude.json`·`~/.claude/skills` 쓰기([[cautions-medium]] 109번), `--allow-run`(56번), 로그인 프로필 복사와 Deep `page.html`(81번), 키체인·GoogleUpdater([[cautions-low]] 286번), 빌드 디스크(298번). 낮추는 법: `env -i`·가짜 HOME·`CRAFT_ANYTHING_CONFIG_DIR`·`CRAFT_ANYTHING_NO_KEYCHAIN=1`로 감싸거나 별도 계정에서 쓰고, `setup`은 `--dry-run`부터 보고, `--allow-run`은 자기 페이지에만 켠다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (판정) 비용: 조사·캡처는 초 단위로 가볍지만 CLI 소스 빌드가 3분 40초에 target 1.5GB·cargo 698MB를 쓴다. macOS에서 가짜 HOME으로 격리하면 `--use-mock-keychain` 래퍼 없이는 `web_site_open`이 95초 뒤 실패한다(1회). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## What it is

- README의 네 단계: Study(페이지를 여러 너비로, 코드·파일·실행을 조사), Build(요청이 말한 언어·프레임워크로 코딩 에이전트가 새 프로젝트를 만듦), Check(빌드를 원본과 비교해 다른 점 나열), Ready(결과를 열거나 고칠 점 요청). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 웹사이트 말고 데스크톱 앱, 모바일 앱, 게임, 파일도 다룬다고 README에 적혀 있다. 이번에는 웹사이트 도구만 썼다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 조사에는 AI가 필요 없고, 다시 만들기에만 코딩 에이전트가 필요하다. README는 Claude Code를 먼저 지원한다고 적고 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 라이선스는 README 기준 MIT OR Apache-2.0(GitHub API는 Apache-2.0으로 표시), 스타 46,605(2026-12-01). 클론 44MB. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## How to run

- 빌드 스크립트 검토: `build.rs`는 cfg 별칭, Windows 전용 리소스, 번역 파일 합치기뿐이고 원격 스크립트 실행이 없었다. 의존성은 crates.io와 GitHub craft-libs. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- CLI만 작업 폴더 안에 빌드(동작 확인): `CARGO_HOME=$W/cargo-home CARGO_TARGET_DIR=$W/target cargo build --release -p craft-anything-cli --locked`. 이번에는 Rust 1.97.1을 썼다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- README는 `cargo install --path apps/craft-anything-cli`(전역 설치)를 안내한다. 이번에는 쓰지 않았다. 릴리스 페이지에 서명된 macOS CLI zip(0.6.1)도 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 격리 래퍼(동작 확인): `env -i HOME=$W/home PATH=/usr/bin:/bin:/usr/sbin:/sbin TMPDIR=$W/tmp/ CRAFT_ANYTHING_CONFIG_DIR=$W/config CRAFT_ANYTHING_NO_KEYCHAIN=1 $W/target/release/craft-anything-cli "$@"`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- macOS + 가짜 HOME에서는 Chrome 래퍼가 필요하다: `exec "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --use-mock-keychain "$@"`를 파일로 두고 `craft-anything-cli settings-set --key engines.tools.chromium --value '"<래퍼 경로>"'`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- MCP 서버: `craft-anything-cli mcp`(stdio). 페이지 스크립트를 실행하는 도구를 승인 없이 쓰려면 전역 플래그 `--allow-run`, Deep은 `--deep`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 점검: `craft-anything-cli doctor --format text`(엔진, MCP 자체 시험, AI 백엔드), `commands --json`, `capabilities --json`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 에이전트 등록: `craft-anything-cli setup --client claude_code`는 `~/.claude.json`의 `mcpServers.craft-anything`에 `{"command": "<cli 경로>", "args": ["mcp"]}`를 넣고 `~/.claude/skills`에 스킬을 설치한다. 가짜 HOME에서 `--dry-run`으로만 확인했다(`status: planned`). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 공식 다시 만들기 CLI(실행했으나 로그인에서 멈춤): `craft-anything-cli rebuild <url> "Recreate this website" --projects-dir <폴더> --rounds 0 --unattended`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Tools and modes

- toolset별 도구 수(0.7.0 준비 커밋): native 55, core 38, formats 37, projects 31, browser 24, adb 24, setup 22, application 17, runtime 14, apple 14, android 14, javascript 11, frida 9, managed 8, build 7, java 6, database 1. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- MCP `tools/list`는 처음에 Essentials만 보여 31개다(`rebuild_check`, `list_toolsets`, `enable_toolset` 포함). `enable_toolset {"toolset": "browser"}` 뒤 40개가 되고 `notifications/tools/list_changed`가 온다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 기본 모드는 Clean room이다. 방문자가 보는 것(스크린샷, 보이는 글자, 잰 레이아웃·스타일)만 쓰고 HTML, CSS 규칙, 스크립트, 요청, 오류는 읽지 않는다. Deep은 전부 읽는다. 전환: `settings_set deep_mode true` 또는 CLI `--deep`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Clean room에서 쓸 수 있는 웹사이트 도구는 24개 중 9개: `web_page_screenshot_take`, `web_pixels_compare`, `web_walkthrough_check`, `web_site_open`, `web_site_capture`, `web_page_states_capture`, `web_site_close`, `web_site_sign_in`, `web_site_sign_out`. Deep은 24/24. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Clean room에서 `web_page_show`는 `feature_missing`으로 거절되고 "This looks inside the original (its code, files or page source), which Clean room never does."와 Deep을 켜는 방법을 돌려준다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `--allow-run` 없이 `web_site_open`을 부르면 `consent_required`("Open a website runs code or changes a device, so it needs your OK first.")가 즉시 온다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `web_site_open`은 설치된 Chrome을 headless로 띄워 페이지를 열고, 같은 MCP 세션의 `web_site_capture`, `web_page_states_capture`가 그 페이지를 쓴다. `web_site_close`로 닫는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `web_page_states_capture`는 `aria-expanded`, `aria-haspopup`, 선택 안 된 탭, `<summary>`를 열어 찍는다. `aria-pressed` 버튼(태그 칩)만 있는 화면에서는 "has no menus, pop-ups, tabs or collapsed sections to open."이었다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `web_pixels_compare {before: {path}, after: {path}, common_area: true, tolerance: 24}`는 두 PNG의 공통 영역에서 `layout_similarity`, `perceptual_similarity`(detail), 다른 픽셀 수, 바뀐 영역 상자(`changed_bounding_box`)를 준다. 픽셀 데이터는 돌려주지 않는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 결과는 evidence 레코드(`id`, `confidence`, `coverage`, `limitations`, `summary`)로 온다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Capture outputs

- `web_site_capture {output_directory, widths: [1440, 768, 390]}`는 새 폴더에 `screenshot-<width>.png`(전체 페이지), `capture.json`, `README.md`를 쓴다. 세 너비는 Check 단계의 기본값과 같다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `README.md`: 제목, 페이지 크기, Design at a glance(글꼴, 글자 크기, 글자색, 배경색, 반경, 여백, 콘텐츠 폭을 빈도순), 너비별 레이아웃(블록별 padding, gap, per row, column), Headings. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `capture.json`에는 design 토큰, 너비별 `layouts`, 요소 위치·글꼴·색을 담은 `outline`(목록 화면 79개), 링크, 헤딩, 보이는 글자 전체가 들어 있다. Deep은 `breakpoints`, `health`, `meta`, 읽지 못한 스타일시트 수를 더해 1MB가 됐다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Deep 캡처는 렌더링된 `page.html`(목록 화면 1,124,008바이트), Breakpoints(`max-width 700px`, `max-width 1100px`), Page health(favicon 404), Accessibility 요약을 README에 더한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Deep `web_page_show`는 DOM 요약, 스크립트 목록, 접근성 트리, 콘솔 항목을 주고, 쿠키와 저장소 값은 남기지 않는다고 적혀 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Rebuild and Check flow

- (문서) Build는 설치된 `claude`를 `claude -p <task> --output-format stream-json`으로 띄우고 `--mcp-config`로 Craft Anything MCP 서버를, `--permission-prompt-tool mcp__craft-anything__core_action_approve`로 승인 도구를 붙인다. 기본 허용은 프로젝트 `app/` 안 편집과 정해진 빌드 명령이다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (문서·소스) 웹사이트 Check는 빌드를 직접 띄우고 `web_site_open`, `web_site_capture`로 같은 너비를 찍은 뒤 너비마다 `web_pixels_compare`(`common_area: true`, `tolerance: 24`)를 부른다. 점수 = (layout + detail) × 50, 목표 `good_enough` 90. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (문서) 고치기 라운드는 앱 최대 6번, CLI 기본 2번(`--rounds`). STATUS.md에는 2026-10-18 Windows 10 CLI에서 웹사이트 클론이 1.5분 만에 96%로 Ready에 이른 기록이 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 로그인에서 멈춘 실행은 프로젝트 폴더에 `craft.json`(상태 `needs_you`), `inbox/`, 실행 로그만 남겼다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Observed results

- 빌드: 크레이트 392개, `Finished release ... in 3m 40s`(real 220.80s), 바이너리 33.7MB, target 1.5GB, cargo-home 698MB. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `doctor`: `[ok] engine:chromium`(설치된 Chrome), `[ok] mcp:self-test: MCP server answered (protocol 2025-06-18, 31 tools listed).`, `healthy`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 첫 시도: `web_site_open` 95003ms 뒤 `timed_out` "the browser did not answer in time.". `web-browser-connect --launch true`는 0.29초에 성공했다. CDP 재현에서 `Page.navigate`만 무응답이었고, 환경 변수를 물려주거나 `--use-mock-keychain`을 붙이면 3ms에 답했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 우회 후 Clean room 조사(Fieldbook 목록 화면): `web_site_open` 2560ms, `web_site_capture` 4469ms, `web_page_states_capture` 506ms, `web_site_close` 65ms, 세션 7.6초. 스크린샷 1440×1358, 768×1912, 390×3459. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Deep 조사: `web_site_open` 2842ms("0 error(s), 1 failed request(s)"), `web_site_capture` 4515ms, `web_page_show` 545ms. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 직접 다시 만든 헤더·필터 바(58줄 HTML, Clean room 캡처만 보고 작성, 브레이크포인트는 짐작): 900px 전체 비교 1440 layout 100%/detail 99.35%, 768 100%/98.81%, 390 99.93%/97.65%. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 같은 비교를 섹션 영역만 잘라(240·340·480px) 하면 1440 100%/97.55%, 768 100%/96.92%, 390 99.87%/93.94%. 다른 픽셀 수(7,645·6,193·6,667)는 자르기 전후가 같았다. 차이는 대부분 1px 안팎 글자 어긋남과 제목 자간이었다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `rebuild`는 `Using Codex (Found Codex at /Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex).` 후 `Stopped: Codex isn't signed in on this computer.`로 Study 전에 멈췄다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Limits and gotchas

- macOS에서 가짜 HOME(키체인 없음)으로 돌리면 `web_site_open`이 무한 대기 후 `timed_out`이다. Craft Anything은 macOS에 `--use-mock-keychain`을 붙이지 않는다(Linux에는 `--password-store=basic`을 붙인다). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 짧은 페이지는 뷰포트 높이(900px)로 찍혀 빈 흰 영역이 layout·detail 유사도를 올린다. 소스 주석도 layout이 거의 빈 페이지에 후하다고 적는다. 일부 영역을 비교하려면 직접 잘라야 한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `capture.json` outline에 `<img>`의 `data:` URI가 통째로 들어가 목록 화면에서 533KB 중 약 505KB를 차지했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 레이아웃 요약의 column이 390px 화면에서도 `1360 px`로 적혀 `max-width`를 옮긴 것으로 보이고, 여백 목록에 `0.015625px`, `49.2656px` 같은 계산 중간값이 섞인다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- CSS로 숨긴(`display:none`) 카드의 헤딩 6개가 섹션 캡처의 Headings 목록에 남았다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Clean room 캡처에는 브레이크포인트와 로드 오류가 없다. 다시 만들 때 브레이크포인트는 짐작해야 했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Check 단계의 패딩·색·글꼴 차이 노트는 AI 레이어 안에서 만들어져 MCP 도구로 따로 받을 수 없었다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 에이전트 없이 Study만 돌리는 CLI 옵션은 찾지 못했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- README의 도구 수(320)와 실제(332)가 다르다. early alpha. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Security and privacy

- `rebuild`는 PATH 밖 알려진 앱 위치까지 뒤져 코딩 에이전트를 찾고(`ChatGPT.app/Contents/Resources/codex-cli/...`), 설정에 백엔드로 추가하고, 그 프로그램을 실행해 로그인을 확인한다. 가짜 HOME에 `.codex/tmp`가 생겼다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 코딩 에이전트는 사용자의 계정과 권한으로 돈다. README는 Clean room이 OS 샌드박스가 아니라 Craft Anything이 제공·거절하는 규칙이라고 적는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `--allow-run`을 켜면 페이지 스크립트를 실행하는 도구가 승인 없이 돈다. 서버도 stderr로 그 사실을 경고한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `web_site_sign_in`은 보이는 브라우저 창을 띄워 사람이 로그인하게 하고, 그 프로필을 Craft Anything 설정 폴더에 복사해 같은 사이트의 다음 조사에 쓴다(문서, 실행 안 함). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `setup`은 `~/.claude.json`에 MCP 서버를 넣고 `~/.claude/skills`에 스킬을 설치한다(dry-run으로 확인). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Deep 캡처의 `page.html`은 렌더링된 HTML 전체라 화면에 보인 내용이 그대로 저장된다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 실제 HOME으로 띄우면 Chrome이 사용자의 로그인 키체인에 접근한다. Chrome 실행 때 사용자 Library의 GoogleUpdater가 `--wake`로 깨어났다(Chrome stderr). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- `env -i`, 가짜 HOME, `CRAFT_ANYTHING_CONFIG_DIR`, `CRAFT_ANYTHING_NO_KEYCHAIN=1`, `TMPDIR`를 작업 폴더로 두면 설정, 브라우저 임시 프로필, 에이전트 흔적이 작업 폴더 안에 남았다. 시스템 임시 폴더에 빈 `com.google.Chrome.*` 폴더(0KB)들이 생겼는데 동시에 돌던 다른 분석과 구분하지 못했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Use cases

- 레거시 화면 이관 전 as-is 기록(해 봄, 정적 목록 화면 하나): 세 너비 스크린샷과 디자인 토큰, 너비별 레이아웃을 파일로 남기고, Deep으로 브레이크포인트와 실패 요청까지 남긴다. [[legacy-modernization]] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- to-be와 as-is를 `web_pixels_compare`로 숫자 비교(한 조각 해 봄): 비교할 영역만 잘라야 의미가 있다. 같은 테스트 데이터로 두 화면을 띄우는 준비가 먼저다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (아이디어) 두 `capture.json` outline을 비교해 빠진 버튼·컬럼 같은 구조 차이를 찾는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (아이디어) Claude Code가 로그인된 환경에서 `rebuild`로 헤더·검색 바 같은 작은 공통 영역부터 재구현을 맡기고 점수·노트를 본다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (아이디어) `capture.json`의 `design` 값을 to-be [[design-systems]] 토큰에 대응시켜 빠지거나 새로 생긴 값을 찾는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (추정) JSP 같은 서버 렌더링 화면도 브라우저로 여는 방식이라 같은 도구로 캡처될 것이다. 로그인이 필요한 사내 화면은 `web_site_sign_in`이 필요하다. 둘 다 확인하지 않았다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Related

- [[mcp]]: stdio MCP 서버, Essentials만 먼저 보이고 `enable_toolset`으로 묶음을 켠다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[chrome-devtools-mcp]]: 둘 다 Chrome을 CDP로 몰지만, Craft Anything은 다시 만들기용 캡처(세 너비, 토큰, 레이아웃)와 비교에, chrome-devtools-mcp는 콘솔·네트워크·성능 진단에 맞춰져 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[legacy-modernization]]: as-is 기록과 to-be 비교 단계. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[claude-code]]: 다시 만들기의 빌더로 쓰는 코딩 에이전트. 이번에 자동 탐지된 Codex는 [[codex]] 노드에 정리했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[rea]]: 둘 다 "앱을 조사해 다시 만든다"는 흐름의 CLI·MCP 서버(craft-anything 332개, rea 274개)이고 결과에 evidence·coverage·limitations를 붙인다. rea는 배포물 정적 분석(번들, ASAR, 바이너리) 쪽, craft-anything은 화면 캡처·픽셀 비교 쪽이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[design-systems]]: (아이디어) `capture.json`의 `design` 값을 to-be 토큰에 대응시키기. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[cautions]]: `rebuild` 에이전트 자동 탐지·실행, `--allow-run`, `setup`, Chrome 키체인 주의점 순위.
