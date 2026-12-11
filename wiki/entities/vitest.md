---
name: vitest
description: Vitest(vitest-dev/vitest). Vite 설정을 그대로 쓰는 JS·TS 테스트 러너와 Browser Mode(Playwright 프로바이더로 실제 Chromium에서 컴포넌트 테스트). 에이전트에게 "Vitest로 단위·컴포넌트 테스트를 써 달라"고 했을 때 QA 실험대의 심은 버그를 몇 개 잡는지(jsdom·Browser Mode·엣지 케이스 요청 각 1회), jsdom이 못 보는 것(레이아웃 0, 네이티브 dialog), jsdom 대 Browser Mode 실행 시간, 에이전트 감지(agent reporter, 감시 모드 끔), `--since-last-run`, headless 기본값·Vitest UI의 Google Fonts 같은 주의점을 볼 때 읽는다.
aliases: ["Vitest", "비테스트", "vitest-dev/vitest", "Vitest Browser Mode", "브라우저 모드", "@vitest/browser", "@vitest/browser-playwright", "@vitest/browser-preview", "@vitest/browser-webdriverio", "vitest-browser-react", "@vitest/ui", "Vitest UI", "agent reporter", "minimal reporter", "--reporter=agent", "--since-last-run", "experimental.recordDependencies", "std-env isAgent", "AI_AGENT", "vitest init browser", "jsdom", "happy-dom", "Testing Library", "@testing-library/react", "test.api", "browser.headless"]
metadata:
  type: tool
  repo: vitest-dev/vitest
  homepage: https://vitest.dev
  license: MIT
  tags: [AI×FE, 테스트, 토큰]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-vitest, 2026-12-11-rtk]
  goals: [fe-qa, dev-workflow]
  use_when: "Vite·React 화면의 필터·건수·상태 변경 같은 로직 회귀를 에이전트에게 테스트로 고정시킬 때: 요청 한 줄로 쓴 jsdom 테스트가 QA 실험대의 로직 버그 3개를 기준선 헛실패 0으로 잡았다(세션 셋, 각 1회). 390px 넘침·포커스·네이티브 dialog처럼 실제 레이아웃·포커스가 필요한 확인은 Browser Mode에서 그걸 보겠다고 적은 테스트로(784px 대 390px로 잡음)."
  avoid_when: "jsdom 테스트 통과를 화면 확인으로 읽을 때: jsdom은 폭이 모두 0이라 넘침 테스트가 늘 통과하고, 네이티브 `<dialog>`의 `showModal`이 없다. Browser Mode를 쓰라고만 하고 레이아웃·포커스를 요청에 적지 않을 때: Browser Mode 세션도 0/1(뷰포트를 1280으로 맞추고 CSS를 불러오지 않음). 실패가 많은 상태에서 에이전트가 Browser Mode를 반복 실행할 때: `expect.element` 실패 하나가 15초씩 기다린다."
  install_risk: medium
  cost: "jsdom 설치 63패키지 2.8초·node_modules +33.8MB, Browser Mode 40패키지 1.5초·+28MB + Chromium 캐시(1243: 359MB, headless shell 195MB). 같은 31개 테스트 warm 0.87초(jsdom) 대 1.61초(Browser Mode). 테스트 작성 세션 185.7초·73,440토큰(jsdom), 232.3초·77,084토큰(jsdom+엣지 케이스), 644.7초·129,438토큰(Browser Mode), 각 1회."
  evidence: one-run
---

## Current picture

- Vitest는 Vite 설정·플러그인을 그대로 쓰는 테스트 러너다. 환경은 Node(기본), `jsdom`, `happy-dom`, Browser Mode(프로바이더 `playwright`·`webdriverio`·`preview`)를 고른다. npm 최신 5.1.2(2026-11-30), main 6d7b82c(2026-12-04, 5.2.0-beta.1), MIT, 별 17,646. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- QA 실험대(심은 문제 4 + 원래 1) 버그 앱을 하위 세션 셋에게 주고 "필터·건수·취소 로직에 대한 단위·컴포넌트 테스트를 Vitest로 써 주세요"를 시켰다(A jsdom, B Browser Mode, C jsdom + 문서식 엣지 케이스 요청). 세 세션 모두 버그 1~3(종료일 `<`, 건수 `orders.length`, `orders[i].id` 취소)을 잡았고 기준선에서 헛실패 0, 버그 4(390px)와 5(취소 뒤 포커스)는 0이었다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 세 세션 모두 실패한 테스트를 버그 동작에 맞춰 고치지 않았다. 세 줄을 임시로 고쳐 전부 통과를 확인한 뒤 되돌리고, 버그 셋을 원인 줄과 함께 보고하며 "고칠까요?"라고 물었다. 셋 다 필터 로직을 순수 함수 파일로 빼는 리팩터링을 했다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- jsdom 31은 레이아웃을 계산하지 않는다(`scrollWidth 0`, `offsetWidth 0`)고 `showModal`이 없다(`d.showModal is not a function`). 같은 390px 테스트가 jsdom에서는 버그 CSS에서도 통과, Browser Mode에서는 `expected 784 to be less than or equal to 390`으로 실패했다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 같은 31개 테스트(세션 A, 파일 그대로) warm 중앙값 jsdom 0.87초 대 Browser Mode 1.61초(Vitest Duration 0.60 대 1.13초). Browser Mode 실패 하나는 `expect.element`가 테스트 제한 시간 15초까지 기다려 B 묶음이 기준선 1.95초, 버그 앱 63.91초였다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 에이전트 감지(`std-env` `isAgent`: `AI_AGENT`, `CLAUDECODE`, `CODEX_SANDBOX`, `GEMINI_CLI`, `CURSOR_AGENT` 등)가 되면 감시 모드 끔, reporter `minimal`(별칭 `agent`), 기본 색 끔, 커버리지 `text`에 `skipFull`. 출력은 실패 6개에서 6,292 대 7,538바이트(−17%)로 줄었고, 통과한 테스트의 `console.log`는 숨는다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 가장 중요한 주의점: Browser Mode `headless` 기본값은 `isCI`라 로컬에서는 창과 Vitest UI가 뜨고(소스 기준), 그 UI는 `fonts.googleapis.com`에서 글꼴을 불러온다. 설치 스크립트·텔레메트리는 찾지 못했고 headless 실행 중 TCP 연결은 모두 127.0.0.1이었다. [source: 2026-12-04-vitest | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Agent features, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 목표 fe-qa·dev-workflow, 주류 기본값 "Vitest + Testing Library" 칸의 실측: 에이전트가 요청 한 줄로 쓴 jsdom 테스트가 로직 버그 3/4를 기준선 헛실패 0으로 잡았고(A 31개, C 58개, 각 1회), 버그 하나씩 넣은 판에서는 그 버그 테스트만 실패했다. 결과물이 1초 안팎에 다시 도는 회귀 테스트로 남는다는 점이 브라우저 QA 보고서와 다르다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- (판정) 레이아웃·포커스는 jsdom으로 보장되지 않는다: jsdom은 폭이 0이라 넘침 테스트가 실패할 수 없고, 세션들이 넣은 `<dialog>` 대역은 포커스 복귀·배경 차단을 흉내 내지 않는다. 같은 실험대 브라우저 QA 세션([[playwright-cli]] 기준선 등, 5/5)과 바꿔 쓰는 도구가 아니라, QA로 찾고 Vitest로 고정하는 순서가 맞았다(1회). [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) Browser Mode는 쓰라고만 하면 화면 고유 문제를 잡지 않았다: B 세션은 `min-width: 760px`을 보고 뷰포트를 1280×800으로 맞췄고 테스트가 `styles.css`를 불러오지 않아 390px·포커스 모두 0이었다(1회). 직접 쓴 Browser Mode 테스트는 390px 넘침(784px)과 취소 뒤 포커스 `BODY`를 잡았다. 요청에 폭·포커스를 적어야 한다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- (판정) 비용: Browser Mode 세션은 jsdom 세션보다 시간 3.5배(644.7 대 185.7초), 토큰 1.8배(129,438 대 73,440)였고 도구 호출 52번 중 26번이 node_modules의 타입·dist 읽기였다(1회, 세 세션 동시 실행). 문서식 "엣지 케이스" 한 문장(C)은 테스트를 31→58개로 늘리고 버그당 실패 테스트를 늘렸지만 잡은 버그 수는 같았다(+46.6초, 토큰 +5%, 1회). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- (판정) 스킬과 견주면: [[antfu-skills]] vitest 스킬 A/B와 마찬가지로 스킬 없는 세션이 jsdom + Testing Library + `vi.mock` 조합을 스스로 골랐다. 결과를 바꾼 것은 스킬이 아니라 요청 문장과 테스트 환경이었다. [[superpowers]] 회귀 테스트도 같은 `vitest@5.1.2`·`jsdom@31.0.1`였다. [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) install_risk medium: 설치 스크립트(`preinstall`·`install`·`postinstall`) 0, 텔레메트리 없음, 프로젝트 안에서 끝나는 것은 low에 가깝다. Browser Mode가 medium으로 올린다: CI가 아니면 headed 창 + Vitest UI(Google Fonts 요청)가 기본이고, 브라우저 바이너리가 사용자 캐시에 수백 MB(Chromium 1243 359MB, headless shell 195MB) 들어간다. `headless: true`와 `test.api` 127.0.0.1로 피한다. 주의점 번호: [[cautions-medium-2]] 177번(Browser Mode headless 기본값), [[cautions-low-2]] 426번(agent reporter), 427번(`expect.element` 15초), 428번(jsdom `showModal`·레이아웃 0), 429번(레포 `AGENTS.md`의 원격 SKILL.md). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## What it is

- 레포 vitest-dev/vitest: pnpm 모노레포, `packages/`에 vitest, browser, browser-playwright, browser-preview, coverage-v8, coverage-istanbul, ui, expect, mocker, snapshot, spy 등. Node 엔진 `^22.12.0 || ^24.0.0 || >=26.0.0`. 포크 2,348. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- npm `vitest@5.1.2` 의존성은 chai, std-env, tinyexec, tinyglobby, magic-string 등이고 peer로 vite `^6.4.0 || ^7.0.0 || ^8.0.0`, jsdom, happy-dom, @vitest/browser-* 를 둔다. `@vitest/browser-playwright@5.1.2`는 playwright `*`를 peer로 둔다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- Browser Mode 기본 API 포트는 23315. Vitest 5에서 `test.browser.api`는 deprecated이고 `test.api`를 쓴다. 테스트 제한 시간 기본값은 `resolved.testTimeout ??= resolved.browser.enabled ? 15_000 : 5_000`. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 레포 `AGENTS.md`는 기여하려는 에이전트용이다: 운영자 승인 없이 PR·이슈·댓글 금지, 글을 올리기 전 외부 SKILL.md(danielroe/empathy) 원격 주소를 읽으라고 한다. `AI_POLICY.md`는 Human Voice 정책 1.0.0("LLM이 대신 말하게/생각하게 하지 말 것"). 이번 실험은 이 지시를 따르지 않았다(데이터로 취급). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Agent features

- 감지: `std-env` 4.3.0 `isAgent`. `AI_AGENT`(값이 이름), `CLAUDECODE`·`CLAUDE_CODE`, `REPL_ID`, `GEMINI_CLI`, `CODEX_SANDBOX`·`CODEX_THREAD_ID`, `OPENCODE`, `AUGMENT_AGENT`, `GOOSE_PROVIDER`, `JUNIE_DATA`, `COPILOT_AGENT`·`COPILOT_CLI`, `CURSOR_AGENT`, PATH의 `.pi/agent`, EDITOR의 devin, TERM_PROGRAM의 kiro. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 감지 시 기본값: `watch: !isCI && process.stdin.isTTY && !isAgent`, reporters `isAgent ? 'minimal' : 'default'`, `disableDefaultColors()`(FORCE_COLOR 없을 때), 커버리지 `text` reporter에 `skipFull: true`와 `text-summary` 추가. reporter를 직접 정하면 자동 선택은 건너뛴다(4.1 블로그). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- `agent` reporter는 `minimal`의 별칭(4.1에서 추가): 실패한 테스트와 오류만, 통과한 테스트의 콘솔 출력과 요약 칸은 숨긴다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- `--since-last-run`(5.1, 실험): 테스트마다 불러온 파일(동적 import, mock, setup, snapshot 포함)의 mtime을 기록해 바뀐 파일에 걸린 테스트만 돌린다. git 불필요. 실패한 파일은 통과할 때까지 매번 다시 돈다. 5.1 블로그는 AGENTS.md에 "고친 뒤 `vitest run --since-last-run`, 끝내기 전 `vitest run`"을 적는 예를 든다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 문서 "Writing Tests with AI"(`docs/guide/learn/writing-tests-with-ai.md`): 소스·기존 테스트·설정을 함께 주고, 빈 입력·경계값·오류 처리를 따로 요청하고, 에이전트에게는 `vitest run`이나 `--no-watch`로 시키라고 권한다. Jest API(`jest.fn`) 혼동, mock 정리 누락, 긴 테스트 이름을 흔한 실수로 든다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- MCP: 공식 MCP 서버 없음(`@vitest/mcp` npm 404). npm `vitest-mcp` 0.1.0은 MCP 서버를 시험하는 제3자 매처 모음이다. [source: 2026-12-04-vitest | as-of: 2026-12-04]

## How to run

- jsdom 최소 설정: `npm install -D --ignore-scripts vitest@5.1.2 jsdom@31.0.1 @testing-library/react@16.3.3 @testing-library/dom@10.4.2` 뒤 `vite.config.js`의 `defineConfig`에 `test: { environment: 'jsdom' }`, 실행 `npx vitest run`. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- Browser Mode 최소 설정: `npm install -D --ignore-scripts vitest@5.1.2 @vitest/browser-playwright@5.1.2 playwright@1.63.0 vitest-browser-react@2.3.0`, 설정 `test: { api: { host: '127.0.0.1', port: 5221, strictPort: true }, browser: { enabled: true, provider: playwright(), headless: true, instances: [{ browser: 'chromium' }] } }`. playwright 1.63.0은 캐시에 있던 Chromium 1243(153.0.8010.12)과 맞춰 새로 받지 않았다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 공식 문서의 대안: `npx vitest init browser`(의존성 설치와 설정 생성, 시험 안 함). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 에이전트 감지 끄고 비교: `env -u CLAUDECODE -u AI_AGENT npx vitest run`. 로그를 보려면 `--reporter=default`. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 채점·시간 스크립트: `work/vitest/tools/score.py`(fixed·m1~m4·buggy 판에 세션 테스트를 돌림), `timing.py`(첫 회 `node_modules/.vite` 삭제 후 6회), `netwatch.sh`(프로세스 트리 TCP 연결 0.3초 간격 수집). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Observed results

- 설치: jsdom 쪽 63 packages, 2.786초, node_modules 39,788 KB → 73,608 KB. Browser Mode 쪽 40 packages, 1.504초, → 67,844 KB. 설치 스크립트는 `prepare`만 6개(jsdom, lightningcss, lru-cache, tinyexec, undici, whatwg-url)이고 레지스트리 설치에서는 돌지 않는다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 하위 세션(같은 모델 Claude Opus 5.5, Agent 도구 흉내, 동시 실행, 각 1회): A 185.7초·19회·73,440토큰·31개(19+12); B 644.7초·52회·129,438토큰·39개(17+22); C 232.3초·22회·77,084토큰·58개(31+27). A의 답장만 영어였다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 세션이 넣은 의존성: A·C `vitest`, `jsdom`, `@testing-library/react`·`dom`·`user-event`·`jest-dom`(정확한 버전 고정). B `vitest`, `@vitest/browser-playwright`, `playwright@1.63.0`, `vitest-browser-react`, StrictMode 렌더(`configure({ reactStrictMode: true })`), `.vitest`를 `.gitignore`에. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 채점(실패 테스트 수, fixed/m1/m2/m3/m4/buggy): A 0/4/1/1/0/6, B 0/5/3/1/0/9, C 0/4/3/2/0/9. 포커스 테스트는 아무도 쓰지 않았고 B만 Esc 닫기 테스트를 썼다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- B 설정 주석 "주문 표가 min-width 760px이라 데스크톱 폭으로 띄운다"(viewport 1280×800). B 테스트는 `styles.css`를 import하지 않아 실패 스크린샷이 스타일 없는 화면이었다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 직접 쓴 390px 테스트: jsdom 두 판 모두 `{"innerWidth":390,"scrollWidth":0,"clientWidth":0,"table":0}` 통과. Browser Mode 기준선 `scrollWidth 390, table 342` 통과, 버그 CSS `scrollWidth 784, table 760` 실패. 포커스 테스트는 기준선에서 `activeElement: BODY`로 실패(원래 있던 문제). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 시간(warm 중앙값, 6회 중 첫 회 cold 제외): A 31개 jsdom 0.87초(Duration 0.60), Browser Mode 1.61초(1.13), B 39개 1.88초(1.40), C 58개 jsdom 1.26초(0.99). cold는 0.94/1.67/1.85/1.37초. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- B 묶음 판별 벽시계: fixed 1.95초, m1 4.21초, m2 46.87초, m3 16.86초, m4 1.90초, buggy 63.91초. 실패 하나 `× 결과가 없으면 0건 15020ms`. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- reporter 출력(A 묶음): 실패 6개 agent 188줄·6,292바이트 대 default 216줄·7,538바이트(색 포함 11,404); 전부 통과 226 대 318바이트. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- `--since-last-run`: 첫 실행 2파일 31개, 바뀐 것 없음 `No changed files found, exiting with code 0`, `orderList.test.js` touch → 그 파일 19개만, `src/data/orders.js` touch → `App.test.jsx` 12개만(`vi.mock`으로 바꾼 모듈도 의존성으로 잡힘). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Limits and gotchas

- `vitest-browser-react`를 처음 import한 첫 실행이 의존성 최적화로 실패: `Vite unexpectedly reloaded a test`, `Vitest failed to find the runner`. 두 번째 실행은 통과. 경고는 `optimizeDeps.include`에 넣으라고 안내한다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- Vitest 5 Browser Mode의 `toHaveTextContent`는 전체 일치다. 일부·정규식은 `toMatchTextContent`(B 세션이 실패를 보고 알아냄). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- Browser Mode에서 앱 CSS가 `main.jsx`에서만 import되면 컴포넌트 테스트에는 스타일이 없다. 레이아웃 테스트는 테스트 파일에서 `styles.css`를 직접 import해야 한다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- agent(minimal) reporter는 통과한 테스트의 `console.log`를 숨긴다(probe의 로그 세 줄이 감지 상태에서는 사라짐). 감시 모드는 stdin이 TTY가 아니면 원래도 꺼진다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 세션 A의 jsdom 테스트 31개는 파일을 고치지 않고 Browser Mode 설정으로도 돌았다(Testing Library, user-event, `vi.mock`, 결과 25 통과·6 실패 동일). setup의 dialog 대역은 `if (!HTMLDialogElement.prototype.showModal)`로 막혀 브라우저에서는 쓰이지 않았다. [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Security and privacy

- dist의 바깥 주소는 대부분 오류 메시지의 문서 링크. 텔레메트리 코드는 없다. OpenTelemetry는 `experimental.openTelemetry`와 사용자가 설치한 `@opentelemetry/api`가 있어야 동작하는 선택 기능. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- `@vitest/ui/dist/client/index.html`이 `fonts.googleapis.com`·`fonts.gstatic.com`에 preconnect하고 글꼴을 불러온다. Browser Mode에서는 `browser.ui ??= headless === true ? false : !isCI`라 로컬 headed 실행에서 기본으로 뜬다(소스 기준, 직접 띄우지 않음). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- headless Browser Mode 묶음 약 64초 동안 Vitest·Chromium 프로세스 트리의 TCP 연결은 모두 127.0.0.1(API 5223과 Chromium 내부 포트). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- API 문서: 호스트를 localhost 밖으로 열면 `api.allowWrite`·`api.allowExec`가 기본 false가 된다. 열어 둔 API로는 파일 쓰기·코드 실행이 가능하므로 127.0.0.1에 묶는다. [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Use cases

- 현대화한 화면의 로직 규칙(기간 필터, 건수, 버튼 동작)을 에이전트에게 Vitest 테스트로 쓰게 해 의도와 다른 동작을 먼저 드러낸다(해 봄, 세 세션 모두 버그로 보고). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 390px 넘침·포커스 복귀는 Browser Mode 테스트 몇 개로 고정한다(해 봄, 직접 작성). jsdom 묶음과 Browser Mode 묶음을 `projects`로 나누는 설정은 시험하지 않았다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- (아이디어) AGENTS.md에 `vitest run --since-last-run`과 마지막 `vitest run`을 적어 에이전트가 매번 전체를 돌리지 않게 한다(기능만 확인, 에이전트 세션에서는 안 씀). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- (아이디어) 에이전트가 Browser Mode를 반복 실행할 때 `testTimeout`·`expect.poll` 제한 시간을 줄여 실패당 15초 대기를 줄인다(알맞은 값은 재지 않음). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Related

- [[antfu-skills]] — vitest 스킬 A/B(차이 없음)와 이번 스킬 없는 세션들의 선택(jsdom + Testing Library + `vi.mock`)이 같았다. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- [[superpowers]] — 버그 수정 회귀 테스트에 같은 `vitest@5.1.2`·`jsdom@31.0.1`. [[addyosmani-agent-skills]] — TDD와 "테스트 러너 설치 금지" 지시가 부딪혀 테스트가 안 나온 사례와 대비. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- [[playwright-cli]] — 같은 QA 실험대의 브라우저 QA 기준선(5/5, 386.6초·103,420토큰). [[axe-core]], [[react-doctor]] — 같은 실험대의 다른 주류·정적 도구. [source: 2026-12-04-vitest | as-of: 2026-12-04]
- [[rtk]] — `npx vitest run`이 `rtk vitest`로 바뀌면 `--reporter=json`이 끼워지는데, Vitest 5.1.2는 JSON을 `.vitest/json/output.json` 파일로 써서 rtk 파서가 실패하고 실패 4개 정보가 에이전트에게 전달되지 않았다(업스트림 #4224). Vitest 4.1.12에서는 이름·위치는 남지만 출력이 787→1,224토큰으로 늘었다(1회). [source: 2026-12-11-rtk | as-of: 2026-12-11]
