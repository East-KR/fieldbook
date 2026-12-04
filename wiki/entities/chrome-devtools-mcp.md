---
name: chrome-devtools-mcp
description: Chrome DevTools 팀이 만든 MCP 서버. 에이전트가 Chrome을 띄워 콘솔, 네트워크, 성능 트레이스를 텍스트로 읽게 한다. FE 버그 진단, as-is/to-be 화면 비교, 로딩 성능 점검에 쓰기 전과 기본값(창, 통계, CrUX)을 끄는 플래그가 필요할 때 읽는다.
aliases: ["chrome-devtools-mcp", "Chrome DevTools MCP", "크롬 데브툴스 MCP", "chrome-devtools CLI", "chrome-devtools-cli", "ChromeDevTools/chrome-devtools-mcp", "chrome_devtools"]
metadata:
  type: mcp-server
  repo: ChromeDevTools/chrome-devtools-mcp
  homepage: https://github.com/ChromeDevTools/chrome-devtools-mcp
  license: Apache-2.0
  tags: [AI×FE, MCP, Chrome DevTools]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-chrome-devtools-mcp, 2026-12-01-knowledge-work-plugins, 2026-12-01-ecc, 2026-12-04-addyosmani-agent-skills, 2026-12-04-agent-browser, 2026-12-04-playwright-cli, 2026-12-04-msw, 2026-12-04-lighthouse-ci]
  goals: [fe-qa, mcp-integration, legacy-modernization]
  use_when: "에이전트가 FE 버그 원인을 콘솔·네트워크 응답 본문·스택 트레이스로 직접 짚게 하거나, 차이를 찾은 as-is/to-be 화면의 원인을 파고들 때. 데모에 심은 404·500·TypeError·렌더 차단 스크립트를 도구 호출 몇 번으로 찾았고 두 화면의 빠진 버튼·컬럼·실패 요청을 9초에 뽑았다(1회)."
  avoid_when: "정해진 시나리오를 반복 비교할 때(Playwright 스크립트가 빠르고 재현이 쉽다), 요청별 지연이나 메인 스레드 루프를 잡아야 할 때(2.2초 API와 450ms 루프를 놓침). 다시 만들기용 너비별 캡처·픽셀 비교는 craft-anything, 소스 없는 번들 분석은 rea."
  install_risk: high
  cost: "설치 709ms(96 packages, 작업 폴더 42MB), 기본 도구 33개 정의가 매 세션 컨텍스트에 올라감, 성능 트레이스 1회 7.6초·응답 122줄(그중 안내문 56줄), as-is/to-be 비교 9초(1회)"
  evidence: one-run
---

## Current picture

- Chrome DevTools 팀의 [[mcp]] 서버다. 에이전트가 headless Chrome을 띄우고 콘솔, 네트워크, 성능 트레이스를 마크다운 텍스트로 받는다. API 키는 필요 없다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 직접 써 봤다. npm 1.14.0을 MCP SDK 클라이언트 스크립트로 구동했고, 실제 에이전트에 등록해 보지는 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 데모 페이지에 심은 404, 500, TypeError, 렌더 차단 스크립트는 도구 호출 몇 번으로 모두 찾았다. 2.2초 걸린 `/api/summary`와 450ms 메인 스레드 루프는 놓쳤다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 기본 도구는 33개, 설치는 709ms(96 packages), 성능 트레이스 1회는 7593ms, 응답 122줄이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 가장 중요한 주의점: 기본값이 안전하지 않다. 창이 뜨고, 프로필이 디스크에 남고, 사용 통계와 CrUX 전송과 업데이트 확인이 켜져 있다. `--headless --isolated --no-usage-statistics --no-performance-crux`로 띄운다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 브라우저 내용(쿠키, 화면 데이터)이 모두 MCP 클라이언트에 노출되고 `evaluate_script`로 임의 JS를 실행할 수 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Tools, Insights and CrUX, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) FE 버그 원인 찾기에 맞다: `navigate_page` 한 번에 콘솔 에러 4건이 붙어 왔고, `get_network_request`의 500 응답 본문과 `get_console_message` 스택(`renderRows ((index):56:28)`)만으로 500 → undefined → `map` TypeError 인과가 드러났다(데모 페이지, MCP SDK 클라이언트 스크립트로 구동, 1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) as-is/to-be 비교는 차이를 찾은 뒤 원인을 추적하는 데 쓴다: 두 화면의 빠진 버튼 2·컬럼 1, 행 수, 콘솔 에러, 실패 요청을 9초에 뽑았지만 비교 로직은 직접 쓴 스크립트였다. 반복 비교는 Playwright가 낫고, 너비별 기록·픽셀 점수는 [[craft-anything]], 소스 없는 번들의 라우트·API는 [[rea]], 페이지 안 자연어 조작은 [[page-agent]] 쪽이다([[legacy-modernization]] 단계 지도)(1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (판정) 한계: 네트워크 목록에 요청별 소요 시간이 없어 2.2초 `/api/summary`를 놓쳤고, 입력 없는 로드 트레이스는 450ms 메인 스레드 루프를 인사이트로 잡지 못했다(1회). `RenderBlocking` 예상 절감(137ms)은 실제 차단(1.8초)과 맞지 않아 원인 요청을 짚는 용도로만 믿는다. 스택의 소스맵 변환은 문서로만 봤다([[source-maps]]). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) [[agent-skills]] 같은 실험대에서 UI 버그(좁은 화면 가로 넘침)를 가른 것은 스킬보다 화면을 볼 수 있었느냐였고, 코드만 읽은 리뷰는 넘침 세 건을 모두 놓쳤다(원문들의 판단, 1회씩). 이 서버는 에이전트에게 화면·콘솔을 보게 하는 수단이라 그 자리에 들어갈 만하다(추정). 그 비교에서 이 서버를 쓴 세션은 없었다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (판정) install_risk high: 기준 1의 "작업 데이터를 고르지 않은 외부 서비스로 보냄". 성능 도구가 기본으로 트레이스 URL을 CrUX API로 보내 사내 URL이 나간다([[cautions]] 20번). 그 밖에 기본 켜짐 Google 사용 통계([[cautions-medium]] 103번), `~/.cache`에 계속 남는 프로필(86번), 창 띄움·업데이트 확인·임시 폴더 잔여물·데몬 소켓([[cautions-low]] 307·266·299·302번)이 있고, 브라우저 내용 전체가 MCP 클라이언트로 가며 `evaluate_script`가 임의 JS를 돈다([[cautions]] 2번). 공식 등록 명령은 `--scope user`에 `@latest`다. 끄는 법: 버전을 고정하고 `--headless --isolated --no-usage-statistics --no-performance-crux`, `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`, 사내 화면에는 `--no-javascript-evaluation`·`--allowedUrlPattern`을 준다([[knowledge-work-plugins]] 예제 `.mcp.json`처럼 설정에 박아 둔다). [[addyosmani-agent-skills]]가 권하는 설정은 이 플래그가 빠져 있다([[cautions-medium-2]] 140번). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) 비용: 설치는 1초 안(709ms)이지만 기본 도구 33개 정의가 매 세션 컨텍스트에 올라가고(`--slim`은 3개, 문서 기준) 성능 트레이스 응답 122줄 중 56줄이 안내문이다. 진단 호출은 대부분 수 ms였고 트레이스만 7.6초였다(1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## What it is

- Claude Code, Cursor, Codex 같은 에이전트와 Chrome 사이에 서는 서버다. Puppeteer로 Chrome을 띄우고 DevTools 프로토콜로 붙는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 페이지 이동, 클릭과 입력, 스크린샷, 접근성 트리 스냅샷, 콘솔, 네트워크, 성능 트레이스를 도구로 내놓는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 결과는 대부분 마크다운 텍스트다. 콘솔은 `msgid=4 [error] ...`, 요청은 `reqid=5 GET ... [500]` 모양이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 성능 트레이스는 DevTools 성능 패널의 Insights(RenderBlocking, LCPBreakdown 등)를 글로 요약한다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 같은 npm 패키지에 MCP 없이 셸에서 쓰는 `chrome-devtools` CLI가 들어 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 라이선스 Apache-2.0, 스타 60,023(2026-12-01). 서버 이름은 `chrome_devtools 1.14.0`. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 공식 지원 브라우저는 Chrome과 Chrome for Testing뿐이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## How to run

- 요구사항: Node 20.19+ 또는 22.12+와 Chrome. 테스트 환경은 macOS, Node 22.23.3, Chrome 158.0.8127.37. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 작업 폴더에만 설치(전역 설치 없음): `npm install --ignore-scripts --no-audit --no-fund chrome-devtools-mcp@1.14.0 @modelcontextprotocol/sdk`. 배포 패키지는 의존성이 번들돼 있고 설치 스크립트가 없다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 안전한 stdio 실행 인자: `npx chrome-devtools-mcp --headless=true --isolated=true --viewport=1280x800 --no-usage-statistics --no-performance-crux`. 클라이언트는 MCP roots로 작업 폴더를 알렸다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Claude Code 등록(실행해 보지 않음): `claude mcp add chrome-devtools --scope project -- npx -y chrome-devtools-mcp@latest --headless --isolated --no-usage-statistics --no-performance-crux`. 옵션은 `--` 뒤에 서버 명령과 함께 쓴다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 공식 문서의 기본 명령은 `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 스킬까지 받으려면 Claude Code에서 `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` 후 `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`(실행해 보지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Cursor는 `Cursor Settings → MCP → New MCP Server` 또는 `.cursor/mcp.json`(전체 공통은 `~/.cursor/mcp.json`)의 `mcpServers.chrome-devtools`에 `command: npx`와 같은 args를 넣는다(실행해 보지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 로그인된 화면이 필요하면 `--isolated` 대신 `--userDataDir`나 이미 띄운 Chrome에 붙는 `--browserUrl`을 쓴다. 해 보지 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CLI 흐름(동작 확인): `export XDG_RUNTIME_DIR="$WORK/rt"`, `npx chrome-devtools start --headless --isolated --no-usage-statistics --no-performance-crux --workspace="$WORK"`, `npx chrome-devtools status`, `npx chrome-devtools navigate_page 1 --url http://localhost:5410/`, `npx chrome-devtools list_network_requests 1`, `npx chrome-devtools evaluate_script "() => document.querySelector('#msg').innerText" --pageId 1`, `npx chrome-devtools take_screenshot 1 --filePath "$WORK/shots/cli-screenshot.png"`, `npx chrome-devtools stop`. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CLI는 첫 명령 때 백그라운드 데몬이 떠서 브라우저 상태를 유지하고 `stop`으로 끈다. headless와 isolated가 기본값이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- README는 `npm -g` 설치를 안내하지만 로컬 `node_modules`에서 `npx`로도 동작했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CLI `--output-format=json`으로 기계가 읽기 좋은 결과를 받을 수 있다(사용해 보지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 클론 직접 빌드는 GN, ninja, devtools-frontend 동기화(`npm run sync`, gclient)가 필요해서 하지 않았다. 클론 HEAD b4a7e6b(11-30)는 1.14.0 이후 커밋이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Tools

- 기본 옵션의 도구 33개: `click`, `close_page`, `drag`, `emulate`, `evaluate_script`, `fill`, `fill_form`, `get_console_message`, `get_css_styles`, `get_network_request`, `handle_dialog`, `hover`, `lighthouse_audit`, `list_console_messages`, `list_network_requests`, `list_pages`, `navigate_page`, `new_page`, `performance_analyze_insight`, `performance_start_trace`, `performance_stop_trace`, `press_key`, `resize_page`, `screencast_start`, `screencast_stop`, `select_page`, `set_logpoints`, `take_heapsnapshot`, `take_screenshot`, `take_snapshot`, `type_text`, `upload_file`, `wait_for`. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 문서에는 60개가 넘는 도구가 나오는데, 힙 스냅샷 분석, 확장, PWA, 네트워크 목, WebAuthn 도구는 플래그를 켜야 나타난다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 컨텍스트 절약: `--slim`(도구 3개)이나 카테고리를 끄는 옵션이 있다. 기본 33개 정의는 매 세션 컨텍스트에 올라간다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 브라우저는 첫 도구 호출 때 뜬다. `list_pages`로 페이지 ID(1)를 받고 `navigate_page {pageId: 1, type: 'url', url: ...}`로 연다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `wait_for {pageId: 1, text: ['128']}`는 글자가 나타날 때까지 기다린다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `navigate_page` 응답 끝에 `## Console errors during this call`이 붙어, 묻지 않아도 페이지를 여는 동안의 에러가 온다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `take_snapshot`은 접근성 트리를 텍스트로 주고 요소마다 `uid`(예: `uid=1_13 button "조회"`)가 붙는다. `click`, `fill` 같은 입력 도구가 이 uid로 요소를 고른다. 도구 설명이 스크린샷보다 스냅샷을 먼저 쓰라고 한다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `take_screenshot {pageId, fullPage, filePath}`는 서버가 PNG를 저장한다. `filePath`를 빼면 이미지가 응답에 붙는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `list_console_messages {pageId, types: ['error']}`로 목록, `get_console_message {pageId, msgid}`로 스택 트레이스(줄과 열 포함)를 본다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `list_network_requests {pageId}`로 상태 코드 목록, `get_network_request {pageId, reqid}`로 요청·응답 헤더와 응답 본문을 본다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `performance_start_trace {pageId, reload: true, autoStop: true, ignoreCache: true}`는 새로고침하며 기록하고 요약을 돌려준다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `performance_analyze_insight {pageId, insightSetId: 'NAVIGATION_0', insightName: 'RenderBlocking'}`로 인사이트 상세를 받는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `evaluate_script`의 `function` 인자에 `() => ({...})` 형태의 함수를 넘겨 페이지 안에서 버튼, 컬럼, 행 수 등을 읽는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `new_page {url}`로 새 탭(pageId 2)을 열어 두 화면을 같은 브라우저에서 비교한다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Insights and CrUX

- Chrome DevTools 팀이 chrome-devtools-mcp를 만들었다. 성능 패널의 Insights(RenderBlocking, LCPBreakdown, CLSCulprits, NetworkDependencyTree, DocumentLatency, Cache)를 텍스트로 요약해 에이전트에 준다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 트레이스의 필드 데이터는 CrUX API에서 가져오며, 로컬 URL은 `n/a – no data for this page in CrUX`로 나온다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 성능 도구가 트레이스 URL을 CrUX API로 보내는 것이 기본값이라 사내 URL에는 `--no-performance-crux`를 준다([[cautions]] high). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Observed results

- `navigate_page`로 데모를 열 때 콘솔 에러 4건(404, 500, `[orders] 주문 목록 API 실패: 500 Internal Server Error`, `Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map')`)이 함께 왔다. 호출은 2387ms. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 스택 트레이스는 `renderRows ((index):56:28)`까지 나와 고칠 줄을 바로 알 수 있었다. 소스맵 변환은 데모에 소스맵이 없어 확인하지 못했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `get_network_request`로 500 응답 본문 `{"error":"DB connection timeout","code":"ORD-500"}`가 그대로 나왔다. 500 → `data.items` undefined → `renderRows`의 `map` TypeError 인과가 도구 응답만으로 드러났다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 성능 트레이스: LCP 2302ms(TTFB 1ms, Render delay 2,300ms), CLS 0.01. 인사이트 6개(RenderBlocking, LCPBreakdown, CLSCulprits, NetworkDependencyTree, DocumentLatency, Cache). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `RenderBlocking` 분석은 원인으로 `/slow.js`를 짚었고 Total duration 1,803ms였다. 그러나 예상 절감은 FCP 137ms, LCP 137ms로 실제 차단 시간보다 훨씬 작다. 계산 방식은 확인하지 못했다. 숫자보다 원인 요청을 짚는 용도로 본다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CrUX 필드 데이터는 `n/a – no data for this page in CrUX`였다(로컬 URL). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CLI 한 세션(start부터 stop까지)은 5.7초, MCP 응답과 같은 텍스트가 나왔다. CLI에서 `/api/summary`는 `[pending]`으로 보였다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- as-is/to-be 비교(`compare-client.mjs`, 9초): to-be에서 빠진 버튼 2개(엑셀 다운로드, 인쇄), 빠진 컬럼 1개(주문일자), 행 수 3 대 0, 콘솔 에러 0 대 4, 실패 요청 0 대 2를 한 번에 뽑았다. 비교 로직은 직접 쓴 스크립트고 MCP 도구는 데이터 수집만 했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 설치·첫 실행까지 약 2분(설치 709ms, 클라이언트 1회 실행 13~14초). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 같은 데모 페이지를 Lighthouse 13.6.0으로 재니 `/slow.js` 실제 요청 1,802ms에 렌더 차단 예상 절감이 모바일 simulate 300ms, 데스크톱 190ms, devtools 730ms였고, 성능 점수는 simulate 67, devtools 89로 갈렸다(각 5회, [[lighthouse-ci]]). 예상 절감이 실제보다 작다는 위 관찰과 같고, "원인 요청을 짚는 용도"라는 판정과 맞다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Limits and gotchas

- 놓친 것: 2.2초 걸린 `/api/summary`(네트워크 목록에 요청별 소요 시간이 없다), 450ms 메인 스레드 루프(입력 없는 로드 트레이스에서 인사이트로 잡히지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 출력이 길다. 성능 트레이스 응답은 122줄이고 그중 56줄은 호출 트리와 네트워크 요청 형식을 설명하는 에이전트용 안내문이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 클라이언트가 MCP roots를 알리지 않으면 스크린샷과 트레이스는 OS 임시 폴더에만 저장된다. 다른 곳에 저장하려면 roots나 `--filesystemRoot`가 필요하다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 원문에는 이 옵션이 `--filesystemRoot`(본문)와 `--filesystem-root=…`(CLI 데몬이 서버에 넘긴 인자) 두 표기로 나온다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 정해진 시나리오를 반복 비교하는 일은 Playwright 스크립트가 더 빠르고 재현하기 쉽다. 이 도구는 차이를 찾은 뒤 원인을 파고들 때 맞다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 실제 업무 화면은 로그인이 필요해서 `--userDataDir`나 `--browserUrl` 설정이 더 필요할 것이다. 해 보지 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 실행한 npm 1.14.0과 클론 HEAD는 조금 다르다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Security and privacy

- 플래그 없이 띄우면 `--headless`가 false라서 Chrome 창이 뜬다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 프로필이 `~/.cache/chrome-devtools-mcp/chrome-profile`에 계속 남는다. `--isolated`를 주면 임시 프로필을 쓰고, 브라우저가 닫히며 자동으로 지워졌다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Google 사용 통계 수집이 기본으로 켜져 있다. `--no-usage-statistics`로 끈다. 환경변수 `CI` 또는 `CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS`가 있어도 꺼진다(`turning off usage statistics.` 메시지). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 성능 도구는 트레이스 URL을 CrUX API로 보낸다. `--no-performance-crux`로 끈다. 사내 URL이 나가지 않게 반드시 켠다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- npm 레지스트리로 새 버전을 주기적으로 확인한다. `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`로 끈다. 처음 `--help`를 치면 `~/.cache/chrome-devtools-mcp/latest.json`(20B)이 생긴다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 브라우저 내용이 전부 에이전트로 넘어간다. README 경고: 쿠키와 화면 데이터가 MCP 클라이언트에 노출된다. `start` 때도 같은 경고가 찍힌다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `evaluate_script`로 임의 JS를 실행할 수 있다. 범위를 좁히려면 `--no-javascript-evaluation`과 `--allowedUrlPattern`을 쓴다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- CLI 데몬 소켓은 기본으로 `/tmp/chrome-devtools-mcp-<uid>`에 생긴다. `XDG_RUNTIME_DIR`로 위치를 바꿀 수 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 폴더 밖 잔여물: `~/.npm` 캐시, `$TMPDIR/com.google.Chrome.chrome_chrome_url_fetcher_.KRfn19`(빈 폴더, 출처 미확정). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 다른 스킬이 권하는 설정도 본다: [[addyosmani-agent-skills]] `browser-testing-with-devtools`는 `"args": ["-y", "chrome-devtools-mcp@latest", "--isolated"]`를 권한다. 버전이 고정되지 않았고 `--headless --no-usage-statistics --no-performance-crux`가 없어 이 노드의 기본값 주의점(창, 통계, CrUX)이 그대로 남는다([[cautions-medium-2]] 140번). 스킬 본문의 보안 규칙(`--autoConnect` 경계, 브라우저 내용은 untrusted data, JS 실행은 읽기 전용)은 꼼꼼하다. 실행하지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Use cases

- 현대화 화면의 as-is/to-be 확인(데모로 해 봄): 두 화면을 같은 브라우저에서 열어 버튼·컬럼·건수 차이, to-be만의 콘솔 에러, 실패한 API를 뽑는다. 차이를 찾은 뒤 원인 추적에 쓰는 편이 맞다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- FE 버그 원인 찾기(같은 호출을 스크립트로 해 봄): 증상만 주면 콘솔 에러, 스택 트레이스, 응답 본문을 읽는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (아이디어) 코드를 고친 뒤 다시 열어 에러가 사라졌는지 확인하는 반복. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 화면 로딩 성능 점검(해 봄): 트레이스 한 번으로 LCP와 렌더 차단 요청을 짚었다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (아이디어) `emulate`로 CPU나 네트워크를 느리게 하고 재 보기, 화면 전환 전후 비교. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (아이디어) 스타일이 깨진 원인 찾기: `get_css_styles`가 스냅샷 uid로 계산된 스타일, 매칭된 규칙, 덮어써진 선언, CSS 변수 값을 준다. 호출해 보지 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 배포 전 스모크 체크: CLI로 페이지 열기, 실패 요청 목록, 스크린샷을 셸 스크립트 하나로 돌려 봤다. (아이디어) CI 연동. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 등록 후 첫 프롬프트로 README의 "Check the performance of https://developers.chrome.com"을 권한다(실행해 보지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Related

- [[mcp]] — 이 서버가 구현한 프로토콜, 다른 MCP 서버와의 비교표. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[legacy-modernization]] — as-is/to-be 화면 비교에 써 본 사례와 Playwright와의 역할 나눔. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[agent-skills]] — Claude Code 플러그인으로 스킬을 함께 배포. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[claude-code]] — 등록 대상 에이전트. [[codex]]도 대상이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[page-agent]] — 이 서버는 바깥 에이전트가 Chrome을 띄워 조종하고, page-agent는 페이지 안에 스크립트로 들어가 스스로 LLM을 부르며 DOM을 텍스트로 줄여 보낸다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[craft-anything]] — 둘 다 Chrome을 CDP로 몰지만 Craft Anything은 다시 만들기용 캡처(세 너비 스크린샷, 디자인 토큰, 레이아웃)와 픽셀 비교에 맞춰져 있고, 콘솔·네트워크·성능 진단은 이 서버 쪽이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[rea]] — 둘 다 Chrome DevTools Protocol을 쓰지만 rea `analyze-web-bundle`은 이미 띄운 루프백 CDP 브라우저(`http://127.0.0.1:PORT`)에 붙어 페이지가 불러온 스크립트를 정적 분석하고 소스맵을 받아 원본 위치로 돌린다. 화면 조작·콘솔·성능은 이 서버 쪽이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[source-maps]] — 스택 트레이스의 소스맵 변환은 문서에만 있고 확인하지 못했다. 소스맵 노출 실측은 그 노드에. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[knowledge-work-plugins]] — 예제 FE 팀 플러그인 `.mcp.json`에 stdio로 넣어 `claude plugin validate`를 통과했다: `npx -y chrome-devtools-mcp@1.14.0 --headless --isolated --no-usage-statistics --no-performance-crux`(서버는 띄우지 않음). 주의점의 플래그를 플러그인 설정에 박아 두는 예다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[ecc]] — 레포 루트 `.mcp.json`의 유일한 서버가 `chrome-devtools-mcp@1.10.1`이고, [[agentshield]]는 이를 "uses npx -y (auto-install)"로 지적했다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[cautions]] — 기본값(창, 프로필, 통계, CrUX, 업데이트 확인) 주의점 순위.
- [[2026-12-01-chrome-devtools-mcp]] — 원문 글.
- [[addyosmani-agent-skills]] — `browser-testing-with-devtools` 스킬이 이 서버를 `@latest --isolated`로 권한다(플래그 빠짐).
- [[agent-browser]] — 같은 CDP 기반 에이전트용 브라우저 CLI. `agent-browser mcp` 기본 core 프로필이 도구 33개(정의 JSON 29,399B, all 64개)다. 기본값은 headless·실행마다 임시 프로필(close 때 삭제)·텔레메트리 코드 없음이고, 대신 CVE 확인 요청과 늘 켜진 로컬 스트림 포트가 있다([[cautions-medium-2]] 158번). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[playwright-cli]] — 데몬형 CLI + 스킬. 텔레메트리가 없고(업데이트 확인만, `NO_UPDATE_NOTIFIER`로 끔) 기본 브라우저는 설치된 Chrome이다. 진단(콘솔 스택·응답 본문·성능 트레이스)은 chrome-devtools-mcp, 동작을 Playwright 코드로 남기는 일은 playwright-cli 쪽. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[msw]] — MSW의 가짜 응답은 서비스 워커 응답(`from_service_worker=True`)으로 네트워크 기록에 남고, 페이지 안 `fetch` 바꿔 끼우기 목업은 남지 않았다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[lighthouse-ci]] — 같은 데모 페이지를 Lighthouse 13.6.0으로 쟀다(Observed results의 렌더 차단 비교). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
