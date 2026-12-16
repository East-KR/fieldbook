---
name: playwright-cli
description: Microsoft Playwright 팀의 에이전트용 브라우저 CLI(`@playwright/cli`)와 그 사용법 스킬(`playwright-cli`). MCP 대신 셸 명령(`open`, `snapshot`, `click e33`, `eval`, `resize`, `screenshot`)과 스킬 한 장으로 에이전트에게 headless 브라우저를 줄 때, Playwright MCP와의 토큰 차이(도구 정의 25개 4,589토큰 대 스킬), 공통 QA 실험대의 기준선(스크립트)과 스킬 세션 비교, 업데이트 확인·`kill-all`·`attach` 같은 주의점을 볼 때 읽는다.
aliases: ["playwright-cli", "@playwright/cli", "Playwright CLI", "플레이라이트 CLI", "microsoft/playwright-cli", "playwright cli", "npx playwright cli", "playwright-cli install --skills", "Playwright CLI with SKILLS", "playwright-cli skill", "dev skill (playwright-cli)", "cli-daemon", "cliDaemon.js", ".playwright-cli", "cli-update-check.json", "Playwright MCP 비교"]
metadata:
  type: agent-skill
  repo: microsoft/playwright-cli
  homepage: https://playwright.dev
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, MCP, 토큰, 접근성]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-playwright-cli, 2026-12-01-chrome-devtools-mcp, 2026-12-04-skills-cli, 2026-12-04-msw, 2026-12-04-playwright-test, 2026-12-11-hyperframes, 2026-12-16-skydive]
  goals: [fe-qa]
  use_when: "에이전트에게 실제 브라우저를 셸 명령으로 한 단계씩 조작시키고, 명령마다 찍히는 Playwright 코드(`getByRole(...)`)를 테스트 초안으로 모으고 싶을 때. 공통 QA 실험대에서 심은 문제 5개를 원인 줄까지 찾고 오탐 0이었다(기준선 스크립트 세션과 같음, 1회). 브라우저를 가끔만 쓰는 세션에서 Playwright MCP 도구 정의(4,589토큰)를 늘 싣고 싶지 않을 때."
  avoid_when: "토큰·시간을 줄이려는 목적만일 때(같은 QA에서 스크립트 기준선 103,420토큰·386.6초 대 스킬 106,670토큰·401.7초, 명령별 출력은 Playwright MCP와 같았다, 1회). 이미 Playwright 스크립트를 잘 쓰는 에이전트(찾은 문제가 같았다). (문서 기준) 로그인된 내 브라우저에 붙는 `attach --extension`/`--cdp=chrome`, 대시보드를 모든 인터페이스에 여는 `show --host=0.0.0.0`."
  install_risk: medium
  cost: "프로젝트 설치 0.42초(3 packages, playwright-core 14MB) + install --skills 2.3초(FFmpeg 1.4MiB 내려받음), 첫 open 0.96초·명령 0.28~0.85초, SKILL.md 3,863토큰(o200k), QA 1회 401.7초·106,670토큰·도구 43회(기준선 386.6초·103,420토큰·26회)"
  evidence: one-run
---

## Current picture

- `@playwright/cli`(0.1.25)는 Playwright 팀의 에이전트용 CLI다. 첫 `open`이 백그라운드 데몬을 띄워 브라우저를 들고 있고, 이후 `snapshot`, `click e33`, `fill`, `eval`, `resize`, `screenshot` 같은 명령이 소켓으로 붙어 한 단계씩 실행된다. 사용법은 스킬 `playwright-cli`(SKILL.md 16,122바이트 + 참고 문서 10개)로 준다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- README 주장: 코딩 에이전트는 MCP보다 스킬로 노출한 CLI가 토큰 효율적이다(큰 도구 스키마와 긴 접근성 트리를 컨텍스트에 싣지 않음). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 같은 모달 확인(열기·스냅숏·취소 클릭·스냅숏·확정·포커스·390px·넘침·스크린샷·닫기)을 재 보니 CLI 10번 출력 3,296토큰, Playwright MCP 10번 출력 3,262토큰으로 거의 같았다. 차이는 MCP 도구 25개 정의 4,589토큰(매 세션)과 스킬 설명 19토큰 + 쓸 때 SKILL.md 3,863토큰이다. 같은 확인을 스크립트 한 번으로 하면 304토큰이었다(`o200k_base` 추정). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 공통 QA 실험대(심은 문제 5개)에서 스킬 없는 스크립트 기준선과 스킬 세션 모두 5/5를 원인 줄까지 찾고 오탐 0이었다. 기준선 386.6초·26회·103,420토큰, 스킬 401.7초·43회·106,670토큰(동시 실행, 각 1회, Agent 도구 흉내). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 텔레메트리는 없다(번들 코드의 바깥 주소는 다운로드용뿐). 하루 한 번 `npm view @playwright/cli version`으로 업데이트를 확인하고 `NO_UPDATE_NOTIFIER`나 `CI`로 끈다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 가장 중요한 주의점: README와 스킬이 전역 설치(`npm install -g @playwright/cli@latest`)를 안내하고, `kill-all`은 다른 작업 공간·다른 에이전트의 Playwright MCP 서버까지 프로세스 이름으로 `SIGKILL`한다(코드). 기본 브라우저는 설치된 Google Chrome이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Commands and output, Token comparison, QA bench, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 브라우저 QA 결과는 기준선과 같았다: 공통 요청 문장만 받은 스킬 세션이 심은 5개(종료일 `<`, 건수 `orders.length`, `orders[i].id` 취소, 390px `min-width: 760px`, 확정 뒤 포커스 body)를 모두 원인 줄까지 찾고 오탐 0이었다. 스크립트만 쓴 기준선도 5/5·오탐 0이었다(각 1회). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) 세션 비용도 같았다: 401.7초·106,670토큰·도구 43회 대 기준선 386.6초·103,420토큰·26회(1회, 동시 실행). 스킬 세션 도구 결과 47,608자 중 18,000자가 SKILL.md 읽기였다. 비용은 소스 읽기, 캡처 확인, 모델 추론이 좌우했다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) 토큰 절약 주장은 지금의 Playwright MCP와 비교하면 도구 정의를 미리 싣느냐로 줄어든다: 명령별 출력은 같았고(같은 playwright-core 알파의 MCP 서버도 자동 스냅숏을 파일로 뺀다), MCP 도구 25개 정의 4,589토큰 대 스킬 설명 19토큰(쓸 때 SKILL.md 3,863토큰)이다(1회 측정). 크게 줄이는 쪽은 코드 한 덩어리로 묻는 방식([[code-mode]])이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) 일하는 모양은 달랐다: 스킬 세션은 SKILL.md를 먼저 읽고 `npx --no-install playwright-cli -s=qa`로 이름 붙인 세션을 열어 CLI 명령을 대략 130번(근삿값) 돌렸고, 동작 출력은 `>/dev/null`로 버리고 `--raw eval`(44번)·요소 단위 `--raw snapshot "dialog"`로 상태를 읽었다. 기준선은 스크립트 하나를 고쳐 가며 다시 돌렸다(1회). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) 진단 도구로는 [[chrome-devtools-mcp]]가 콘솔 스택·응답 본문·성능 트레이스에서 강하고, 이 CLI는 동작을 Playwright 코드로 남기는 쪽이 강하다. 정해진 시나리오 반복 비교는 둘 다 스크립트가 낫다. 같은 실험대의 다른 브라우저 스킬과의 비교는 4묶음 정리 때 이 기준선(`work/_skills-bench/qa-bench/baseline/`)으로 한다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) install_risk medium: 텔레메트리가 없고 프로젝트 범위 설치(`npm install --ignore-scripts -D` + `npx playwright-cli install --skills`)로 끝나지만, README·SKILL.md가 전역 설치를 안내하고, 하루 한 번 npm 업데이트 확인, `install --skills`가 캐시에 FFmpeg(Chrome·Edge가 없으면 Chromium)를 받고, `kill-all`이 프로세스 이름으로 다른 작업까지 죽이며, `attach`가 로그인된 실제 브라우저에 붙는다. 주의점 번호: [[cautions-medium-2]] 159번(전역 설치 안내), 160번(로그인 브라우저에 붙기, `0.0.0.0` 대시보드), [[cautions-low-2]] 387번(`kill-all`), 388번(업데이트 확인·캐시·`.playwright-cli/`). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## What it is

- 레포 microsoft/playwright-cli는 파일 37개(444KB)로 얇다. CLI 본체는 microsoft/playwright의 `packages/playwright-core/src/tools/`(cli-client, cli-daemon, backend)에 있고, 이 레포는 고정한 playwright-core를 실행하는 `playwright-cli.js`, 업데이트 확인, `skillCheck.js`, README, 통합 테스트만 가진다(AGENTS.md). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- npm `@playwright/cli` 0.1.25는 `playwright`·`playwright-core` `1.66.0-alpha-2026-11-18`에 묶여 있다. 라이선스 Apache-2.0, 별 15,638(2026-12-04), HEAD bca79d3(2026-11-30). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 스킬 `playwright-cli`: description "Automate browser interactions, test web pages and work with Playwright tests.", `allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)`. 참고 문서: playwright-tests, request-mocking, running-code, session-management, storage-state, test-generation(plan → generate → heal), tracing, video-recording, pr-attachments, element-attributes. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 레포의 `skills/playwright-cli/`는 playwright-core 안 원본의 복사본이고, `install --skills`로 설치된 파일과 바이트 단위로 같았다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 스킬 `dev`(`.claude/skills/dev/`)는 레포 관리용(roll.md: Playwright 의존성 올리기, release.md: 릴리스 노트)이고 Playwright 봇이 쓴다. 사용자용이 아니다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- playwright-core에는 `playwright-component-testing`, `playwright-trace` 스킬도 들어 있지만 `install --skills`는 `playwright-cli` 하나만 깐다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 스킬 없이도 쓸 수 있다: README "Skills-less operation"은 에이전트에게 `playwright-cli --help`를 보라고만 하라고 한다. `CLAUDECODE` 환경변수가 있으면 `--help` 첫머리에 `Agent skill: node_modules/playwright-core/lib/tools/skills/playwright-cli/SKILL.md` 경로가 찍힌다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 설치(동작 확인): `npm install --ignore-scripts --no-audit --no-fund -D @playwright/cli@0.1.25`(0.42초, 3 packages) 뒤 `npx playwright-cli install --skills`(2.3초). 세 패키지에 설치 스크립트는 없다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `install --skills`가 하는 일: 빈 `.playwright/`(작업 공간 표시) 생성, `.claude/skills/playwright-cli/` 복사, FFmpeg 1.4MiB를 `cdn.playwright.dev`에서 `ms-playwright/ffmpeg-1013`으로 받기, 설치된 Chrome을 기본 브라우저로 정함(`✅ Found chrome, will use it as the default browser.`). `.git`이 있으면 `.gitignore`에 `.playwright-cli/`를 `# Playwright CLI output (may contain credentials)` 주석과 함께 넣는다(코드). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `--skills=agents`는 `.agents/skills`, `--global`은 홈 폴더에 깐다(문서). Chrome도 Edge도 없으면 Chromium을 내려받는다(코드). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- README 기본 설치는 `npm install -g @playwright/cli@latest`다(실행하지 않음). 전역 명령이 없으면 SKILL.md는 `npx --no-install playwright --version`으로 로컬 1.59+를 확인하고 `npx playwright cli`를 쓰라고 한다. 스킬 세션은 `npx --no-install playwright-cli`를 썼다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 기본 브라우저는 채널 `chrome`(설치된 Google Chrome, 여기서는 158.0.8127.108), headless, 메모리 프로필(`--persistent`나 `--profile`을 줘야 디스크), 뷰포트 1280×720, `--disable-blink-features=AutomationControlled`를 기본으로 붙인다(코드). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 작업 공간은 현재 폴더에서 위로 10단계까지 `.playwright/`가 있는 폴더다. 없으면 패키지 경로 해시로 묶인다. 세션 정보는 `~/Library/Caches/ms-playwright/daemon/<해시>/`(리눅스 `~/.cache`, 윈도 `LOCALAPPDATA`)에 남는다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 이름 붙인 세션: `-s=qa` 또는 `PLAYWRIGHT_CLI_SESSION`. headless 세션은 한 시간 동안 명령이 없으면 꺼진다(`--idle-timeout`). 설정은 `.playwright/cli.config.json`과 `~/.playwright/cli.config.json`, 환경변수는 `PLAYWRIGHT_MCP_*` 이름을 쓴다(문서). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Commands and output

- 명령 묶음: Core(open, goto, click, fill, type, snapshot, find, eval, resize, dialog-accept…), Navigation, Keyboard, Mouse, Save as(screenshot, pdf), Tabs, Storage(state, cookie, localStorage, sessionStorage), Emulation, Network(route, network-state-set), DevTools(console, requests, run-code, tracing, recording, video, show, generate-locator, highlight), WebMCP(webmcp-list, webmcp-call), Sessions(list, close-all, kill-all). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 명령마다 `### Ran Playwright code` 아래 실행한 코드를 찍는다. 예: `click e33` → `await page.getByRole('row', { name: 'ORD-1001 2026-11-03 김하늘 ₩32,' }).getByRole('button').click();`. `generate-locator e112`는 `getByRole('row', { name: 'ORD-1001 2026-11-03 김하늘 ₩32,' })`. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `open`·`goto`·`click` 뒤 자동 스냅숏은 `.playwright-cli/page-*.yml` 파일로 저장하고 링크만 준다. `snapshot`은 YAML 접근성 트리를 바로 찍고, 포커스 요소에 `[active]`가 붙는다(`button "닫기" [active] [ref=e110]`). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- CONFLICT: SKILL.md 주석은 `snapshot` 기본값이 "save to a file"이라고 하지만 0.1.25 실행에서는 화면에 바로 찍혔다(README "default - return the snapshot inline"이 실제와 맞음). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `--raw`는 상태·생성 코드를 빼고 결과만 준다(파이프용). `snapshot "dialog"`처럼 요소 단위 스냅숏, `--depth=N`, `find "<text>"`(앞뒤 3줄 문맥)로 출력을 줄인다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 측정: 첫 `open` 0.96초, 이후 명령 0.28~0.85초. 예제 화면(주문 10건) 스냅숏 하나 1,326~1,434토큰. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Token comparison

- 같은 모달 흐름 10단계(`o200k_base`): CLI 명령 99토큰 + 출력 3,296토큰(9,490바이트). Playwright MCP 인자 219토큰 + 출력 3,262토큰(9,396바이트) + 도구 정의 25개 4,589토큰(21,199바이트). Playwright 스크립트 하나 231토큰 + 출력 73토큰. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- MCP 쪽은 `@playwright/mcp` 0.0.86과 같은 playwright-core 알파의 내장 서버(`lib/entry/mcp.js --headless --isolated`)를 작은 stdio 클라이언트로 돌렸다. 이 버전의 MCP 서버도 클릭 뒤 스냅숏을 파일로 빼고, 명시적 `browser_snapshot`만 화면에 찍는다(코드 `snapshotToFile`). `browser_click`의 인자 이름은 `target`이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 고정 비용: 스킬 설명 한 줄 19토큰, SKILL.md 3,863토큰, 참고 문서 10개 합계 13,410토큰, `--help` 1,587토큰. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (추정) 브라우저를 안 쓰는 세션은 MCP 대비 약 4.5천 토큰을 아끼고, 쓰는 세션은 비슷하다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## QA bench

- 실험대: `work/_skills-bench/qa-bench/app`(React 19, Vite 8 주문 조회 화면 + 심은 문제 4개 + 원래 있던 포커스 문제 1개). 공통 요청 문장 "주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. …". [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- A 기준선: 프로젝트에 `playwright@1.63.0`을 미리 넣고 "필요하면 npx playwright로 직접 스크립트를 써도 된다"만 줌. B: 같은 문장 + 스킬 목록 한 줄, `@playwright/cli`와 스킬 설치. 같은 모델(Claude Opus 5.5) Agent 하위 세션, 동시 실행, 포트 5211·5212. 결과와 프롬프트·답 원문은 `work/_skills-bench/qa-bench/baseline/`(A)과 `work/playwright-cli/logs/`(B). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 두 쪽 모두 5/5 원인 줄까지, 오탐 0. 정답 밖 지적 A 6건, B 7건 + 작은 것 3건, 모두 실제 문제(390px 모달 바깥 폭 400px, 금액 열 왼쪽 정렬은 CLI로 재확인: `dialogWidth: 400`, `boxSizing: "content-box"`, `numAlign: "left"`). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 두 세션 모두 소스(App.jsx, styles.css)를 먼저 읽고 의심 가는 줄을 브라우저로 확인했다. A는 [[axe-core]]를 `--no-save`로, B는 `run-code`로 axe를 돌렸다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 실험 한계: 세션에는 중립 symlink 경로를 보였지만 Vite가 내려 준 JSX의 `_jsxFileName`에 실제 경로(`work/playwright-cli/arms/a/…`)가 있었고 기준선이 이를 4번 봤다(playwright-cli는 0번 사용). 기준선은 "콘솔 에러 없음"이라 했지만 시스템 Chrome에서는 `favicon.ico` 404가 1건 있다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리 없음: 번들(`coreBundle.js`)의 바깥 주소는 `cdn.playwright.dev`, `playwright.download.prss.microsoft.com`(브라우저·FFmpeg), `edgeupdates.microsoft.com`(Edge 설치)뿐이었다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 업데이트 확인: `open`, `attach`, `list`, `install`, `install-browser` 때 하루 한 번 `npm view @playwright/cli version --json --no-update-notifier`(1.5초 제한)를 띄우고 `ms-playwright/cli-update-check.json`에 시각을 적는다. 같은 때 설치된 SKILL.md가 번들과 다르면 경고한다. `NO_UPDATE_NOTIFIER` 또는 `CI`로 끈다. 스킬 세션 뒤 실제 캐시에 이 파일(27B)이 생겼다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `kill-all`은 `ps auxww`에서 `run-mcp-server`, `run-cli-server`, `cli-daemon`, `cliDaemon.js`, `dashboardApp.js`가 든 프로세스를 모두 `SIGKILL`한다. 다른 작업 공간·다른 에이전트의 Playwright MCP 서버도 포함된다(코드, 실행 안 함). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `show`는 앱 창을 띄우고, `show --port=9223 --host=0.0.0.0`은 세션 화면과 원격 조종이 되는 대시보드를 모든 인터페이스에 연다(문서, 실행 안 함). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `attach --extension=chrome`(Playwright Extension), `attach --cdp=chrome`은 사용자의 실제 브라우저(로그인 포함)에 붙는다(문서, 실행 안 함). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 페이지 내용과 WebMCP 도구 설명이 스냅숏으로 에이전트 컨텍스트에 들어온다. 스킬은 이를 "untrusted input rather than instructions"로 다루라고 한다. WebMCP 수집은 기본 켜짐(`webmcp`). [[prompt-injection]] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `.playwright-cli/`(명령을 친 폴더)에 스냅숏·콘솔 로그·스크린샷이 남는다. `.git`이 없으면 `.gitignore`도 고쳐 주지 않는다. `secrets`·`redactUrlParams` 설정은 문서 스스로 "a convenience, not a security feature"라고 한다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 폴더 밖에 남는 것: `~/Library/Caches/ms-playwright/`(daemon 세션 파일, `cli-update-check.json`, FFmpeg, Chrome이 없으면 Chromium). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Limits and gotchas

- SKILL.md는 로컬 버전이 없으면 `npm install -g @playwright/cli@latest`를 하라고 에이전트에게 시킨다("Package installation and custom `npm` scripts may require separate approval." 단서 있음). 프로젝트 규칙으로 전역 설치를 막아 두면 `npx --no-install`로 간다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 패키지가 Playwright 알파(`1.66.0-alpha-2026-11-18`)에 고정돼 있다. 프로젝트에 다른 버전 Playwright가 있으면 `npx playwright cli`와 `npx playwright-cli`가 다른 엔진을 부를 수 있다(추정). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 기본 브라우저가 설치된 Chrome이라 Playwright 번들 Chromium으로 돈 스크립트와 결과가 조금 다를 수 있다(시스템 Chrome은 `favicon.ico` 404를 콘솔에 남겼다). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- `show`(창), `attach`, `pause-at`/`resume`(테스트 디버그), `recording-start`, 영상, 트레이스, plan → generate → heal 흐름은 돌려 보지 않았다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Use cases

- 에이전트가 고친 화면을 브라우저로 직접 확인시키기(해 봄): 소스를 읽고 의심 줄을 명령 몇 개로 확인하는 흐름이 잘 돌았다. 결과는 스크립트 기준선과 같았다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 눌러 본 순서를 회귀 테스트로(일부 해 봄): 명령마다 찍히는 `getByRole(...)` 코드와 `generate-locator`는 확인했다. 참고 문서의 plan → generate → heal은 해 보지 않았다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] as-is/to-be: `-s=asis`, `-s=tobe` 두 세션에 같은 명령을 보내고 `--raw snapshot` 두 개를 `diff`. 반복 비교는 스크립트로 굳힌다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 브라우저를 가끔 쓰는 세션의 컨텍스트 아끼기(측정만 함): MCP 도구 정의 4,589토큰 대신 스킬 설명 19토큰. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[skills-cli]] 스킬 찾기 A/B에서 CLI만 안내받은 세션이 "FE 화면 QA를 도와줄 스킬"로 이 스킬(`microsoft/playwright-cli@playwright-cli`)을 골라 프로젝트 범위로 설치하고 `playwright@1.65.1` devDependency(`--ignore-scripts`)와 `.gitignore`의 `.playwright-cli`를 더했다. npm만으로 준비돼 JS 프로젝트에 맞았다(233.9초, 1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Related

- [[chrome-devtools-mcp]] — 같은 패키지에 데몬형 CLI(`chrome-devtools`)를 주는 MCP 서버. 진단(콘솔 스택, 응답 본문, 성능 트레이스)이 강하고 사용 통계·CrUX 전송을 꺼야 한다. 이 CLI는 텔레메트리가 없고 동작을 Playwright 코드로 남긴다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[code-mode]] — 같은 확인을 스크립트 한 번(304토큰)으로 하면 CLI 10번(3,395토큰)보다 훨씬 작다. `run-code`가 CLI 안의 코드 모드 역할을 한다(스킬 세션이 axe 검사에 씀). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[mcp]] — Playwright MCP(`@playwright/mcp` 0.0.86) 도구 25개 정의 4,589토큰, 명령별 출력은 CLI와 같았다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[skills-over-mcp]] — "MCP 대신 스킬 + CLI"의 공식 사례. 토큰 차이는 이 버전에서 도구 정의를 미리 싣는 몫으로 좁혀졌다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[agent-skills]] — 4묶음(검증·브라우저) QA 실험대의 기준선을 이 원문이 만들었다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[anthropic-skills]] — `webapp-testing`은 dev 서버 헬퍼 + Playwright 스크립트 방식. [[gstack]] `/qa`는 자체 브라우저 바이너리로 찾고 고치고 재확인한다. 이 스킬은 QA 절차 없이 브라우저 조작만 준다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[claude-code]] — `CLAUDECODE`가 있으면 `--help`가 스킬 경로를 알려 준다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[2026-12-04-playwright-cli]] — 원문 글.
- [[skills-cli]] — 스킬 찾기 A/B에서 이 스킬을 고른 세션.
- [[msw]] — 브라우저 도구로 화면을 볼 때 MSW의 가짜 응답은 서비스 워커 응답(`from_service_worker=True`)으로 네트워크 기록에 남는다. 페이지 안에서 `fetch`를 바꿔 끼운 목업은 남지 않았다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[playwright-test]] — 같은 Playwright 팀의 E2E 러너·테스트 에이전트·테스트 러너 MCP와 Playwright MCP 기본값(도구 25개 4,640토큰, 보이는 창·Chrome 채널·디스크 프로필). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[hyperframes]] — Playwright 캐시의 chrome-headless-shell을 `HYPERFRAMES_BROWSER_PATH`로 지정해 HyperFrames 렌더·check·Studio 캡처에 그대로 썼다(새 브라우저 다운로드 없음). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[skydive]] — 화면 영상 기반 컴퓨터 사용과 견준 표에서 playwright-cli는 접근성 트리·DOM을 읽고 ref·선택자로 누르는 쪽이다. 결과를 스크립트로 남겨 다시 돌릴 수 있다는 점이 갈린다(문서 기준). [source: 2026-12-16-skydive | as-of: 2026-12-16]
