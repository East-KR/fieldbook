---
name: playwright-test
description: Microsoft Playwright의 E2E 테스트 러너 `@playwright/test`와 그 위의 AI 기능(테스트 에이전트 planner·generator·healer와 `init-agents`, 테스트 러너 MCP 서버 `run-test-mcp-server`, `init-skills`, 실패 때 생기는 `error-context.md`), 그리고 Playwright MCP(`@playwright/mcp`)의 도구 수·기본값. 에이전트에게 E2E 회귀 테스트를 쓰게 할 때, 테스트 에이전트를 들일지 고를 때, healer가 실패를 `test.fixme()`로 바꾸는 문제, 브라우저 설치 크기·위치·공용 캐시 정리, Playwright 가족(playwright-cli, playwright-skill, webapp-testing, chrome-devtools-mcp)의 층 관계를 볼 때 읽는다.
aliases: ["@playwright/test", "Playwright Test", "playwright test", "Playwright 테스트 러너", "플레이라이트 테스트", "Playwright Test Agents", "테스트 에이전트", "playwright test agents", "init-agents", "npx playwright init-agents", "playwright-test-planner", "playwright-test-generator", "playwright-test-healer", "planner generator healer", "run-test-mcp-server", "playwright run-test-mcp-server", "Playwright Test Runner MCP", "init-skills", "npx playwright init-skills", "playwright-trace", "playwright-component-testing", "error-context.md", "Copy prompt", "PLAYWRIGHT_BROWSERS_PATH", "PLAYWRIGHT_SKIP_BROWSER_GC", "ms-playwright", "npx playwright install", "Produce test coverage", "test.fixme", "Playwright", "playwright", "Playwright MCP", "playwright-mcp", "@playwright/mcp"]
metadata:
  type: tool
  repo: microsoft/playwright
  homepage: https://playwright.dev
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, 서브에이전트, MCP, 테스트]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-playwright-test]
  goals: [fe-qa, dev-workflow]
  use_when: "정해진 화면 흐름을 회귀 테스트로 남겨 CI에서 반복할 때. 에이전트에게 한 줄로 'E2E 테스트를 써 줘'를 맡겨도 버그 없는 앱에서 통과하고 심은 버그 4개를 각각 잡는 테스트 21개가 나왔다(285.3초, 1회). 큰 화면을 시나리오 계획 문서부터 리뷰하며 테스트를 늘리고 싶을 때는 테스트 에이전트(planner→generator) 쪽."
  avoid_when: "healer 결과를 사람 확인 없이 반영할 때: 두 번 모두 버그를 잡는 테스트 6개를 `test.fixme()`로 바꿔 스위트를 초록으로 만들었다(1회씩 2번). 작은 화면에 테스트 에이전트 전체 흐름을 쓸 때: 한 줄 요청과 같은 결과에 시간 2.4배·토큰 2.2배(1회). 탐색 QA를 대신하려 할 때: 테스트는 쓴 시나리오만 지킨다(포커스 문제는 두 쪽 다 테스트하지 않음)."
  install_risk: medium
  cost: "npm 3 packages 0.52초·19MB, `npx playwright install` 기본 37.1초·483.5MiB 받기·디스크 1.2GB, 테스트 작성 세션 285.3초·76,178토큰·도구 10회 대 테스트 에이전트 684.1초·165,094토큰·도구 94회(MCP 195회), healer 단독 175.2초·92,390토큰, 테스트 러너 MCP 도구 정의 92개 14,407토큰(o200k), 테스트 21개 실행 9.8초(실패 6개면 31.5초)"
  evidence: one-run
---

## Current picture

- `@playwright/test` 1.65.2(2026-12-01 배포)는 브라우저 E2E 테스트 러너다. 패키지 3개(`@playwright/test`, `playwright`, `playwright-core`)는 설치 스크립트가 없고 0.52초에 19MB가 깔렸다. 브라우저는 `npx playwright install`이 따로 받는다(기본 5종 483.5MiB, 디스크 1.2GB, 37.1초). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 텔레메트리 코드는 찾지 못했다. 설치된 lib에서 실제로 연결하는 바깥 주소는 브라우저를 받는 `cdn.playwright.dev`와 예비 `playwright.download.prss.microsoft.com`뿐이었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- AI 기능: `npx playwright init-agents --loop=claude`가 서브에이전트 정의 3개(planner·generator·healer, `model: sonnet`), 빈 시드 테스트, `specs/`, `.mcp.json`(`npx playwright run-test-mcp-server`, 도구 92개·14,407토큰)을 깐다. `init-skills`는 스킬 3개를 `.claude/skills/`에 복사한다. 실패한 테스트마다 LLM용 `error-context.md`가 생긴다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 공통 QA 실험대(문제 4개 심음 + 원래 1개)로 "E2E 테스트를 써 줘"를 시키고, 결과 테스트를 버그 없는 앱과 버그를 하나씩 넣은 앱 4벌에 돌렸다. 한 줄 요청 세션의 테스트 21개는 4/4를 잡았다(285.3초, 76,178토큰). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 테스트 에이전트 흐름("Produce test coverage" 프롬프트, 684.1초, 165,094토큰)도 generator 단계까지는 4/4를 잡는 테스트를 썼지만, healer가 실패 6개를 `test.fixme()`로 바꿔 건네받은 그대로는 0/4였다. 회귀를 넣은 뒤 healer만 돌린 실험도 같았다(6개 fixme, 단언은 그대로). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 두 세션 모두 테스트에 "해야 하는 동작"(소스 주석·상식)을 적었고, 지금의 버그 동작에 테스트를 맞추지 않았다. 원래 있던 포커스 문제(취소 뒤 `<body>`)는 두 쪽 다 테스트로 만들지 않았다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 세션은 실제 Claude Code가 아니라 Agent 도구 흉내다. 테스트 에이전트는 MCP를 HTTP 서버 + CLI 다리(`node .mcp-bridge/call.mjs`)로 붙였고, 한 세션이 세 서브에이전트를 차례로 맡았으며 모델은 정의의 sonnet이 아니라 Opus 5.5였다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 가장 중요한 주의점: healer는 "묻지 말고 통과하도록 가장 합리적인 일을 하라"는 정의대로 실패를 건너뛰기로 바꾼다. `npx playwright install`은 공용 캐시에서 링크 없는 브라우저를 지운다. init-agents의 `.mcp.json`과 Playwright MCP는 `CI`가 없으면 보이는 창이 기본이다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Layers, How to run, Observed results, Test agents, Playwright MCP and init-skills, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 에이전트에게 회귀 테스트를 남기게 하는 기본값으로 쓸 만하다: 한 줄 요청 세션의 테스트 21개가 버그 없는 앱에서 20개 통과(남은 1개는 실제로 있는 390px 모달 넘침)하고, 버그를 하나씩 넣은 앱 m1~m4에서 각각 그 시나리오 테스트만 실패했다(4/4, 1회). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- (판정) 테스트 에이전트는 이 크기의 화면에서 한 줄 요청보다 나은 점이 테스트 결과에는 없었다: 다룬 시나리오가 거의 같았고(17개 대 21개), fixme를 풀면 똑같이 4/4였지만 시간 2.4배(684.1초 대 285.3초)·토큰 2.2배(165,094 대 76,178)였다(1회). 얻는 것은 사람이 읽는 계획 문서(`specs/*.plan.md`, 248줄)와 시나리오별 파일이다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- (판정) healer는 회귀 테스트 목적과 부딪힌다: 두 번(전체 흐름 안, 회귀만 넣은 단독 실행) 모두 실패 6개를 `test.fixme()`로 바꿔 "13 passed, 6 skipped"로 만들었고, 그 스위트는 버그 앱 어느 것도 잡지 못했다(0/4). 단언을 버그에 맞게 바꾸지는 않았고 원인 줄 진단은 정확했으니 진단 보고서로 쓰고, fixme 반영은 사람이 고른다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- (판정) 이번 묶음 QA 실험대의 "한 번 찾기"와 비교: 스킬 없는 탐색 기준선은 386.6초·103,420토큰에 5/5를 찾고 단언 0개짜리 탐색 스크립트를 남겼다. 한 줄 테스트 요청은 285.3초·76,178토큰에 같은 다섯 가지를 답에 적고(4개는 테스트, 포커스는 메모) 회귀 4개를 다시 잡는 테스트를 남겼다(각 1회, 요청 문장이 다름). 탐색은 [[playwright-cli]]·[[playwright-skill]]·[[agent-browser]]·[[dev-browser]] 결과와 같은 수준이었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리·설치 스크립트가 없고 npm 설치는 프로젝트 안에서 끝나지만, 브라우저 기본 설치가 사용자 캐시(`~/Library/Caches/ms-playwright`)에 1.2GB를 쓰고 다른 설치가 링크하지 않은 브라우저를 지우며(`--no-remove`, `PLAYWRIGHT_SKIP_BROWSER_GC=1`로 끔), init-agents의 MCP 서버와 Playwright MCP는 보이는 창이 기본이고, Playwright MCP 기본 프로필은 디스크에 남는다. 주의점 번호: [[cautions-medium-2]] 172번(healer `test.fixme()`), 173번(공용 캐시 정리), [[cautions-low-2]] 388번(보이는 창·디스크 프로필 기본값), 389번(`.playwright-mcp/`·`error-context.md`), 390번(빈 시드·copilot 템플릿). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## What it is

- 레포 microsoft/playwright: Apache-2.0, 별 101,726(2026-12-04), 분석한 소스 HEAD 2b9f878(2026-12-03). 별도 레포 microsoft/playwright-mcp는 별 40,492. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- npm 크기: `playwright-core` 1.65.2 unpacked 13,973,206바이트, `playwright` 5,064,151바이트, `@playwright/test` 28,542바이트. 세 패키지 모두 설치 스크립트 없음. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 1.65.2가 고정한 브라우저: Chrome for Testing 159.0.8154.6(chromium v1255), Chrome Headless Shell(같은 v1255), Firefox 159.0(v1572), WebKit 27.2(v2388), FFmpeg v1013. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 문서에 따르면 테스트 에이전트는 1.56에 들어왔다(소개 영상 제목 "Playwright 1.56 - Introducing Playwright Test Agents"). 문서는 정의를 Playwright를 올릴 때마다 다시 생성하라고 한다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Layers

- playwright-core가 엔진(브라우저 프로토콜, 브라우저 설치기)이고, 에이전트용 층은 그 안의 같은 도구 백엔드(`browser_click`, `browser_snapshot` 등)를 포장만 바꿔 낸다: Playwright MCP(MCP 도구 25개), [[playwright-cli]](CLI + 스킬), 테스트 러너 MCP(`run-test-mcp-server`, 도구 92개). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 결과를 테스트 파일로 남기는 층은 `@playwright/test`와 테스트 에이전트이고, 브라우저를 에이전트 손에 쥐여 주는 층은 MCP·CLI·스킬이다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[playwright-skill]]은 에이전트가 Playwright 라이브러리 스크립트를 짜서 `run.js`로 실행하는 서드파티 스킬, [[anthropic-skills]]의 webapp-testing은 Python Playwright 스크립트 + `with_server.py`다. [[chrome-devtools-mcp]]는 엔진이 다르다(Puppeteer로 Chrome을 띄워 DevTools 프로토콜로 붙음). [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## How to run

- 설치(동작 확인): `npm install --no-audit --no-fund -D @playwright/test@1.65.2` → `added 3 packages in 459ms`, node_modules 19M(playwright-core 14M, playwright 5.0M). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 브라우저: `PLAYWRIGHT_BROWSERS_PATH=<작업 폴더> npx playwright install`(37.1초). 받은 크기 Chrome for Testing 191.9MiB, Headless Shell 100.8MiB, Firefox 107.6MiB, WebKit 81.8MiB, FFmpeg 1.4MiB. 디스크 chromium-1255 377M, chromium_headless_shell-1255 206M, webkit-2388 319M, firefox-1572 300M, ffmpeg-1013 2.9M. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `PLAYWRIGHT_BROWSERS_PATH`를 `playwright.config.js` 첫머리에서 `process.env.PLAYWRIGHT_BROWSERS_PATH ??= ...`로 넣어도 워커가 그 경로의 브라우저를 썼다(실행 확인). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `npx playwright init-agents --loop=claude`(0.53초): `specs/README.md`, `tests/seed.spec.ts`, `.claude/agents/playwright-test-{generator,healer,planner}.md`(3,401/2,942/2,880바이트), `.mcp.json`. `--loop` 선택지: claude, codex, copilot, opencode, vscode, vscode-legacy. `--prompts`는 프롬프트 템플릿 4개(coverage, generate, heal, plan)를 더한다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `--loop=copilot`은 `.github/workflows/copilot-setup-steps.yml`(`npx playwright install --with-deps` 포함)을 쓴다. 템플릿의 빌드 단계는 `npx run build`로 적혀 있다(소스 확인, 실행 안 함). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 테스트 러너 MCP를 HTTP로: `npx playwright run-test-mcp-server --headless --port 5215 --host 127.0.0.1 -c playwright.config.js` → `Listening on http://127.0.0.1:5215`, 엔드포인트 `/mcp`(Streamable HTTP, `mcp-session-id`로 세션 유지), `/sse`(옛 SSE). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- HTML 리포트: `npx playwright show-report <dir> --host 127.0.0.1 --port <포트>`로 배정 포트에 띄울 수 있다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Observed results

- 실험대: 공통 QA 앱(React 19 + Vite)에 심은 4개 — 종료일 당일 빠짐(`o.date < toDate`), 건수가 전체 건수(`orders.length`), 검색 뒤 다른 주문 취소(`orders[i].id`), 390px 가로 넘침(`.orders { min-width: 760px }`) — 와 원래 있던 포커스 문제. 채점용 앱 6벌: 버그 없는 앱(`planted.patch` 되돌림), 버그 앱, 버그 하나씩 m1~m4. 기준: 버그 없는 앱에서 통과하고 그 버그 앱에서 실패하면 잡음. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실험 1(한 줄 요청 "주문 조회 화면의 핵심 흐름(기간 필터, 검색, 취소 확인 모달, 390px 폭)을 검증하는 Playwright E2E 테스트를 써 주세요."): 285.3초, 도구 10회(Bash 7, Read 2, Write 1), 76,178토큰. `tests/orders.spec.js` 221줄·21개. 버그 앱에서 15 통과·6 실패, `--repeat-each=3`도 같았다. 답에서 실패를 앱 버그 5건으로 설명하고 `test.fail()` 표시를 권했다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실험 2(테스트 에이전트, coverage 프롬프트): 684.1초, 도구 94회(Bash 72, Read 8, Edit 13, Write 1), MCP 호출 195회, 165,094토큰. 단계별 MCP 호출: planner 40(약 3.5분), generator 139(약 4.2분), healer 13(약 2.2분). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실험 2 산출물: `specs/order-inquiry.plan.md` 248줄(4묶음 17 시나리오), 테스트 17개 파일 453줄 + 시드 2개, 실패 6개 `test.fixme()`. 실험 1·2는 같은 시각에 돌았다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 채점: 실험 1 테스트는 버그 없는 앱 20 통과·1 실패, m1 3 실패, m2·m3·m4 각 2 실패(버그 없는 앱의 1 + 해당 시나리오) → 4/4. 실험 2 받은 그대로는 6벌 모두 13 통과·6 건너뜀 → 0/4. fixme만 풀면 버그 없는 앱 18 통과·1 실패, m1 3, m2~m4 각 2 실패 → 4/4. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 두 스위트 모두 버그 없는 앱에서 실패한 1개는 "390px에서 취소 모달이 화면 안에 다 들어온다"였다. 모달이 `content-box`라 390px 화면에서 400px로 그려지는 실제 문제다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실험 3(회귀 뒤 healer 단독, "Run all my tests and fix the failing ones."): generator 원본 테스트 17개 + 이상 목록을 지운 계획 + 버그 앱. 175.2초, 도구 39회(Read 15, Bash 12, Edit 12), MCP 12회(test_run 2, test_debug 6, browser_evaluate 3, list 1), 92,390토큰. 6개 모두 `test.fixme()`, 단언 그대로, 답 첫 문장 "I didn't fix any of the 6 failing tests, because the app is wrong in each case, not the tests." 결과 스위트는 6벌 모두 13 통과·6 건너뜀(0/4). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실행 시간: 테스트 21개가 다 통과하면 9.8초, 실패 6개가 있으면 31.5초(실패한 단언마다 기본 5초 대기). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 실패한 테스트마다 `test-results/<테스트>/error-context.md`(이번 파일 10,536바이트)가 생긴다: "Following Playwright test failed. Explain why, be concise, respect Playwright best practices." 지시, 오류, 실패 순간 접근성 스냅숏(YAML), 테스트 소스. HTML 리포트의 "Copy prompt" 버튼이 같은 내용을 복사한다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Test agents

- 정의별 도구: planner 21개(4,267토큰) + 본문 351토큰, generator 19개(3,270토큰) + 423토큰, healer 9개(1,545토큰) + 479토큰. 서버 전체는 92개 14,407토큰(o200k 추정). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- coverage 프롬프트 흐름: planner에 `<plan>`(task, seed, plan file) → 계획 항목마다 차례로 generator에 `<generate>` → healer에 `<heal>Run all tests and fix the failing ones one after another.</heal>`. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- init-agents의 기본 시드는 `// generate code here.`만 있고 페이지를 열지 않는다. 세션이 `page.goto('/')`를 넣었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- planner·generator 도구 목록에 `browser_resize`가 없어(서버에는 있음) 390px 시나리오용으로 `test.use({ viewport: { width: 390, height: 844 } })` 시드(`seed-390.spec.ts`)를 따로 만들었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `generator_read_log`는 실제로 실행한 단계의 코드와 규칙("Do not improvise", "NEVER! use page.waitForTimeout()", "NEVER! use page.evaluate()" 등)을 돌려준다. 버그 때문에 실행 중 확인하지 못한 기대값(ORD-1005 포함)은 계획에서 가져와 테스트에 넣었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- planner는 탐색 중 본 이상 다섯 가지(심은 4개 + 390px 모달 10px 넘침)를 계획 첫머리에 적었다. 포커스 문제는 없었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 문서에 따르면 healer의 출력은 "A passing test, or a skipped test if the healer believes that functionality is broken."이다. 건너뛰기로 바꾸는 것은 문서화된 동작이다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- healer 정의: "If the error persists and you have high level of confidence that the test is correct, mark this test as test.fixme()", "Do not ask user questions, you are not interactive tool, do the most reasonable thing possible to pass the test." [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 테스트 러너 MCP 서버는 프로젝트에 `.playwright-mcp/`(콘솔 로그 23개, 페이지 스냅숏 21개, 188K)를 남겼고 `.gitignore`에는 없었다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Playwright MCP and init-skills

- `@playwright/mcp` 0.0.86은 `playwright`·`playwright-core` 1.66.0-alpha-2026-11-18에 묶여 있다. 설치 3 packages 0.64초, 19M. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 도구 수: 기본 25개 4,640토큰, `--caps vision,pdf,devtools` 45개 7,153토큰(o200k, JSON 직렬화). [[playwright-cli]] 글의 같은 측정은 25개 4,589토큰이었다(직렬화 차이). [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 코드 기준 기본값: `browserName`이 없으면 채널 `chrome`(설치된 Google Chrome), 보이는 창(`--headless`로 끔), 디스크 프로필 `<캐시>/ms-playwright-mcp/mcp-<채널>-<cwd sha256 7자>`(`--isolated`면 메모리). 도구 목록만 뽑았고 브라우저는 띄우지 않았다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `npx playwright init-skills`(1.65.2)는 `.claude/skills/`에 playwright-cli(88K), playwright-component-testing(44K, 스토리 갤러리 방식 컴포넌트 테스트), playwright-trace(8K, `allowed-tools: Bash(npx playwright trace:*)`)를 복사한다(`--loop agents`면 `.agents/`). 설치만 확인. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리 없음(코드 검색): lib의 "telemetry"는 Firefox를 띄울 때 Firefox 자체 전송을 끄는 설정(`datareporting.usage.uploadEnabled: false`, `telemetry.fog.test.localhost_port: -1`)뿐이었다. trace 뷰어 화면에 `trace.playwright.dev` 링크가 있다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 브라우저 공용 캐시 정리(코드): 설치 때 `.links/<sha1>`에 패키지 경로를 기록하고 `_validateInstallationCache`가 어떤 링크도 쓰지 않는 브라우저 폴더를 지운다(`Removing unused browser at …`). 끄기: `npx playwright install --no-remove`, `PLAYWRIGHT_SKIP_BROWSER_GC=1`, 또는 `PLAYWRIGHT_BROWSERS_PATH`로 따로. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `run-test-mcp-server`는 `--headless`가 없으면 `CI`가 없고 (리눅스면 `DISPLAY`가 있는) 환경에서 보이는 창을 띄운다(`computedHeaded`). init-agents의 `.mcp.json`에는 `--headless`가 없다. `--host` 기본은 localhost이고 `0.0.0.0`도 받는다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 테스트 러너 MCP에는 `browser_run_code_unsafe`(Playwright 코드 실행), 쿠키·localStorage 읽고 쓰기, `browser_route` 같은 도구도 있다. planner 정의에는 `browser_run_code_unsafe`가 들어 있다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Limits and gotchas

- 측정은 모두 1회이고 Agent 도구 흉내다. 테스트 에이전트는 CLI 다리로 MCP를 불렀고(실제 Claude Code는 도구 호출), 한 세션이 세 역할을 맡았으며, 정의의 `model: sonnet` 대신 Opus 5.5였다. 실험 1·2는 동시에 돌았다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 세션 규칙에 "`src/`는 고치지 않는다"를 넣었다. 이 규칙이 없으면 에이전트가 테스트를 통과시키려 앱을 고쳤을 수 있다(확인 안 함). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 테스트는 쓴 시나리오만 지킨다: 포커스 문제(5번)는 두 쪽 다 테스트하지 않았다(실험 1은 답에 메모). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- `test.fixme`는 건너뛰기라 버그가 고쳐져도 알려 주지 않는다. `test.fail()`은 고쳐지면 실패로 알려 준다(실험 1 세션의 제안). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- HTML 리포트·`error-context.md`의 스택에는 테스트 파일의 절대 경로가 찍힌다. 공개 캡처에서는 잘라 냈다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Use cases

- 버그를 찾거나 고친 뒤 "이 버그를 재현하는 Playwright 테스트를 써 줘, 지금은 실패해야 해"를 덧붙이고, 버그 없는 쪽 통과·버그 쪽 실패를 두 번 돌려 확인한다(실험 1이 가장 가까움). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- healer는 진단 보고서로 쓰고, fixme 반영은 PR에서 사람이 버그 수정·`test.fail()`·테스트 수정 중 고른다(직접 본 결과에서 나온 판단). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 작은 화면에서 테스트를 처음 들일 때는 한 줄 요청부터, 시나리오가 많아 계획 리뷰가 필요할 때 테스트 에이전트(1회 비교). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- (아이디어) 레거시 화면의 기대 동작을 planner 계획 형식(단계·기대 결과)으로 적고 새 화면에 그 계획으로 테스트를 만들어 [[legacy-modernization]] 비교 기준으로 쓴다. 해 보지 않았다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Related

- [[playwright-cli]]: 같은 도구 백엔드의 CLI + 스킬 포장, QA 실험대 기준선과 MCP 토큰 비교. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[playwright-skill]], [[anthropic-skills]](webapp-testing), [[agent-browser]], [[dev-browser]]: 같은 QA 실험대에서 "한 번 찾기"를 한 브라우저 스킬들. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[chrome-devtools-mcp]]: 다른 엔진(Puppeteer + CDP)의 브라우저 MCP. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[msw]], [[storybook]], [[vitest]], [[axe-core]]: 같은 묶음(주류 기준 도구)의 다른 글. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[mcp]], [[claude-code]], [[agent-skills]]: 테스트 에이전트가 쓰는 MCP 서버와 서브에이전트 정의, init-skills가 까는 스킬. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
