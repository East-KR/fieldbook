---
name: 2026-12-04-playwright-test
description: "원문 글: Playwright Test로 회귀 테스트 맡기기. Microsoft의 E2E 테스트 러너 @playwright/test와 그 위에 올라간 AI 기능을 같은 QA 실험대에서 재 봤어요. 테스트 에이전트 planner·generator·healer와 Playwright MCP가 그 대상이에요."
metadata:
  type: "article"
  title: "Playwright Test로 회귀 테스트 맡기기"
  date: "2026-12-04"
  repo: "microsoft/playwright"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "서브에이전트", "MCP", "테스트"]
  reading_minutes: 17
  byline: "github.com/microsoft/playwright 읽는 데 17분 @playwright/test 1.65.2 · @playwright/mcp 0.0.86 · 소스 2b9f878"
  human_page: "../../site/2026-12-04-playwright-test.html"
---

# Playwright Test로 회귀 테스트 맡기기

Microsoft의 E2E 테스트 러너 @playwright/test와 그 위에 올라간 AI 기능을 같은 QA 실험대에서 재 봤어요. 테스트 에이전트 planner·generator·healer와 Playwright MCP가 그 대상이에요.

## 요약

Playwright Test는 Microsoft의 브라우저 E2E 테스트 러너예요. 에이전트에게 "E2E 테스트를 써 줘" 한 줄을 맡겼더니 심은 버그 넷을 모두 잡는 회귀 테스트가 남았고, 테스트 에이전트의 healer는 그 실패를 건너뛰기로 바꿔 놓았어요.

**판정: 써 볼 만해요** 에이전트에게 회귀 테스트를 남기게 하는 기본값으로 쓸 만해요. 다만 healer가 `test.fixme()`로 바꾼 테스트는 사람이 보고 골라야 하고, 수치는 모두 Agent 도구로 흉내 낸 세션의 1회 결과예요.

### 어떻게 동작하나요

1. **에이전트가 테스트를 써요**: 화면이 해야 하는 일을 단언으로 적은 표준 테스트 파일이 남아요.
2. **러너가 브라우저로 돌려요**: `npx playwright test`가 고정된 브라우저 빌드에서 실행해요.
3. **버그가 들어오면 빨간불**: 버그 없는 앱에서는 통과하고 버그 앱에서는 실패해야 회귀 테스트예요.
4. **실패는 기록으로 남아요**: HTML 리포트, trace, LLM용 `error-context.md`가 실패마다 생겨요.

### 왜 다시 재 봤나요

Fieldbook 위키의 FE QA 추천 페이지에는 "주류 기본값" 칸이 있어요. 그 맨 위가 Playwright Test와 에이전트 기능인데 옆에는 "Fieldbook 미검증"이 붙어 있었죠.

이번 스킬 묶음에서는 브라우저 스킬 넷과 스킬 없는 기준선을 같은 QA 실험대에 돌렸고 모두 심은 문제 5개를 찾았어요. 그런데 그건 한 번 찾기예요. 다음 주에 누가 같은 버그를 다시 넣으면 화면을 처음부터 다시 눌러 봐야 하거든요.

그래서 질문을 바꿨어요. 에이전트가 쓴 E2E 테스트는 나중에 같은 버그를 막아 줄까요? Playwright가 직접 내놓은 테스트 에이전트는 이 일을 더 잘할까요?

**한 번 찾기**

- 에이전트가 화면을 눌러 보고 보고서를 남겨요
- 기준선 세션은 386.6초·103,420토큰(1회)
- 남긴 스크립트 `run.mjs`는 단언이 0개

**회귀 테스트로 남기기**

- 다시 돌릴 수 있는 실패 조건이 남아요
- 한 줄 요청 세션은 285.3초·76,178토큰(1회)
- 남은 테스트 21개가 회귀 넷을 다시 잡았어요

### 같은 엔진 위에 쌓인 여러 층

Playwright 이름이 붙은 도구가 많아서 먼저 정리부터 했어요. 밑바닥의 playwright-core에 브라우저를 조작하는 프로토콜과 브라우저 설치기가 들어 있고, 그 위에 테스트 러너 @playwright/test가 올라가요.

에이전트용 층들은 `browser_click`, `browser_snapshot` 같은 같은 도구 백엔드를 포장만 바꿔 내놓아요. 크게 보면 브라우저를 에이전트 손에 쥐여 주는 층과 결과를 테스트 파일로 남기는 층으로 갈리는데, 이 글이 잰 건 뒤쪽이에요.

1. **MCP · CLI · 스킬**: 브라우저를 에이전트 손에 쥐여 주는 층. `@playwright/mcp`는 브라우저 도구 25개예요.
2. **테스트 에이전트**: `init-agents`가 까는 planner → generator → healer와 도구 92개짜리 MCP 서버.
3. **@playwright/test**: 테스트 러너. expect, fixture, 리포터, trace가 여기 있어요.
4. **playwright-core**: 브라우저 조작 프로토콜과 Chromium·Firefox·WebKit 빌드 설치기.

### 패키지는 가볍고 브라우저가 무거워요

환경은 macOS(Apple Silicon), Node 22.23.3, `@playwright/test` 1.65.2예요. 패키지는 셋뿐이고 설치 스크립트가 없어요. 브라우저는 `npx playwright install`이 따로 받는데 기본 명령으로 다섯 개가 내려와요.

텔레메트리 코드는 찾지 못했어요. 바깥 주소를 모두 뽑아 봤는데 실제로 연결하는 곳은 브라우저를 받는 `cdn.playwright.dev`와 예비 주소뿐이더라고요.

- 19 MB: 패키지 3개, 0.5초 만에 설치
- 483.5 MiB: 브라우저 기본 설치로 받는 양
- 1.2 GB: 브라우저가 디스크에서 차지한 크기
- 37.1 초: 브라우저 기본 설치 시간(1회)

조심할 점도 하나 봤어요. 설치기는 설치가 끝날 때 공용 캐시에서 어느 설치 기록에도 걸리지 않은 브라우저 폴더를 지워요. 그래서 실험 내내 `PLAYWRIGHT_BROWSERS_PATH`로 작업 폴더를 따로 지정했어요.

### 실험 1, 그냥 "E2E 테스트를 써 줘"

대상은 문제 넷을 심은 주문 조회 화면이에요. 종료일 당일 주문이 빠지고, 건수가 늘 전체 건수로 나오고, 검색 뒤 취소하면 다른 주문이 취소되고, 390px에서 페이지가 가로로 밀려요. 같은 모델(Claude Opus 5.5)의 하위 세션에 요청 한 줄을 건네고 "`src/`의 앱 코드는 고치지 않는다"는 규칙을 붙였어요.

세션은 소스부터 읽은 뒤 `tests/orders.spec.js` 한 파일에 테스트 21개를 221줄로 썼어요. 285.3초, 도구 10번, 76,178토큰이 들었고요. 돌려 보니 15개 통과에 6개 실패였는데 세션은 실패를 테스트 탓으로 보지 않았어요.

테스트는 화면이 지금 하는 일이 아니라 해야 하는 일을 적었거든요. 답에서는 버그를 고치기 전에 CI를 초록으로 두고 싶으면 실패하는 6개를 `test.fail()`로 표시하라고 권했어요. 그러면 버그가 고쳐졌을 때 오히려 실패로 알려 주니까요.

*[그림] 에이전트가 쓴 테스트 21개를 버그 넣은 앱에 돌린 HTML 리포트예요. 실패한 6개에는 저마다 trace가 남아요.*

### 실험 2, 테스트 에이전트에게 같은 일을

다른 복사본에서 `npx playwright init-agents --loop=claude`를 돌리면 Claude Code 서브에이전트 정의 셋, 빈 시드 테스트, `specs/` 폴더, MCP 서버 설정 `.mcp.json`이 생겨요. 서버가 내놓는 도구는 92개이고 도구 정의만 14,407토큰(o200k 추정)이에요.

하위 세션에는 MCP를 붙일 수 없어서 서버를 HTTP로 띄우고 한 세션이 세 역할을 차례로 맡았어요. 모두 684.1초, 도구 94번, 165,094토큰이 들었고 그 안에서 MCP 도구를 195번 불렀어요. 진짜 Claude Code라면 서브에이전트마다 새 컨텍스트와 sonnet 모델로 돌았을 테니 시간·토큰은 참고로만 보세요.

1. **planner**: MCP 40번, 약 3.5분. 248줄짜리 계획에 4묶음 17개 시나리오를 적어요.
2. **generator**: MCP 139번, 약 4.2분. 시나리오마다 테스트 파일을 써서 17개(453줄).
3. **healer**: MCP 13번, 약 2.2분. 실패 6개를 `test.fixme()`로 바꾸고 이유를 주석으로 남겨요.

generator가 끝난 시점의 테스트는 실험 1처럼 해야 하는 일을 적고 있었어요. 달라진 건 healer 단계였죠. healer 정의에는 테스트가 맞다는 확신이 서면 `test.fixme()`로 표시하라는 규칙이 있고, 이번 healer는 6개 모두 테스트가 맞다고 봤어요. 그 결과 스위트는 "13 passed, 6 skipped"로 초록이 됐어요.

### 채점해 보니 4/4, 0/4, 4/4

채점용 앱은 여섯 벌이에요. 버그 없는 앱, 넷이 다 든 버그 앱, 그리고 버그를 하나씩만 넣은 m1~m4죠. 테스트가 버그 없는 앱에서 통과하고 m1에서 실패하면 1번 버그를 잡았다고 셌어요.

버그마다 그 시나리오의 테스트만 정확히 실패해서 결과가 깔끔했어요. 버그 없는 앱에서 실패한 하나는 양쪽 다 390px에서 취소 모달이 400px로 그려지는 문제예요. 심은 문제는 아니지만 실제로 있는 문제였고요.

*[그림] 검색으로 좁힌 뒤 ORD-1003의 취소를 누르면 모달에 ORD-1001이 떠요. 실패 화면의 diff가 곧 버그 설명이에요.*

- 4/4: 그냥 쓴 테스트 21개(1회)
- 0/4: 에이전트가 건넨 그대로, 13 통과·6 건너뜀(1회)
- 4/4: 에이전트 테스트에서 fixme만 해제(1회)

### 실험 3, 회귀가 들어온 뒤 healer만 돌리면

실제로 healer를 부르는 때는 "테스트가 깨졌으니 고쳐 줘"일 가능성이 커요. 그래서 generator가 쓴 원래 테스트 17개를 새 프로젝트에 두고 앱만 버그 앱으로 바꿨어요. 어제까지 초록이던 스위트에 회귀 넷이 들어온 셈이죠.

175.2초, 도구 39번, 92,390토큰이 들었어요. healer는 단언은 건드리지 않은 채 6개를 모두 `test.fixme()`로 바꿨고요. 단언을 버그에 맞게 바꿔 버그를 굳히는 일은 두 번 다 없었고 원인 줄 설명도 정확했어요.

```
I didn't fix any of the 6 failing tests, because the app is wrong in each case, not the tests. …
The suite now shows 13 passed and 6 skipped. That only means nothing fails; the 6 bugs are still in the app.
```

그런데 결과물만 놓고 보면 회귀 넷이 건너뜀 6개로 바뀌었어요. 사람이 답을 읽으면 알 수 있지만, 실패한 테스트를 healer에게 자동으로 넘기는 구성이라면 빨간불이 꺼진 채로 남아요.

### 써 보니

**된 것**

- 한 줄 요청만으로 회귀 넷을 모두 잡았고 시간은 2.4배, 토큰은 2.2배 덜 들었어요(각 1회)
- 결과물이 표준 테스트 파일이라 `npx playwright test`, HTML 리포트, trace, CI에 그대로 올라가요
- 테스트 에이전트의 계획 파일은 단계와 기대 결과가 적혀 있어 사람이 리뷰하기 좋아요
- 실패마다 `error-context.md`와 "Copy prompt"가 있어 에이전트에게 넘기기 쉬워요
- 텔레메트리 코드가 없고 패키지 셋에 설치 스크립트도 없어요

**안 된 것 · 아쉬운 것**

- healer는 두 번 모두 버그를 잡는 테스트를 `test.fixme()`로 바꿔 스위트를 초록으로 돌려놨어요
- 테스트 에이전트 흐름은 도구 정의 92개(14,407토큰)에 MCP 호출 195번으로 무거워요
- init-agents의 시드는 페이지를 열지 않고 390px 같은 시나리오는 시드를 손봐야 해요
- 포커스 문제는 두 쪽 다 테스트로 쓰지 않았어요. 테스트는 쓴 시나리오만 지켜요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 정해진 흐름을 CI에서 반복 확인하려는 FE 개발자
- 에이전트가 찾거나 고친 버그를 회귀 테스트로 굳히고 싶을 때
- 시나리오가 많아 계획 문서를 먼저 리뷰하고 싶을 때는 테스트 에이전트

**이럴 땐 글쎄요**

- 실패한 테스트를 healer에게 자동으로 넘기고 결과를 그대로 반영하는 구성
- 탐색 QA를 회귀 테스트로 대신하려는 경우. 둘은 서로를 대신하지 않아요

### 어디에 써먹을 수 있을까

- **에이전트가 찾은 버그를 회귀 테스트로 굳힐 때** [해 봤어요]: 버그를 재현하는 테스트를 쓰게 하고 버그 없는 쪽과 있는 쪽에 두 번 돌려요. 통과와 실패가 갈리면 진짜 회귀 테스트예요.
- **healer의 진단을 보고서로 쓸 때** [해 봤어요]: 어느 줄이 왜 틀렸는지 알려 주는 진단은 두 번 다 정확했어요. 자동 반영은 말고 fixme 테스트는 PR에서 사람이 고르게 하세요.
- **처음 테스트를 들일 때** [해 봤어요]: 이 크기의 화면에서는 init-agents 없이 "테스트를 써 줘" 한 줄이 2.4배 빨랐고 결과도 같았어요. 1회 비교예요.
- **옮기기 전후 화면의 검증 시나리오를 만들 때** [아이디어]: 옛 화면의 기대 동작을 단계와 기대 결과로 적고 새 화면에서 그 계획으로 테스트를 쓰는 방법이에요. 직접 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] `npx playwright install`은 공용 캐시에서 다른 설치가 연결하지 않은 브라우저를 지워요. `--no-remove`나 `PLAYWRIGHT_SKIP_BROWSER_GC=1`, 또는 `PLAYWRIGHT_BROWSERS_PATH`로 프로젝트별 폴더를 쓰세요.
- [중간] healer 정의는 묻지 말고 테스트가 통과하도록 하라고 하고, 확신이 서면 `test.fixme()`를 쓰라고 해요. healer를 돌린 뒤에는 건너뜀 수를 꼭 보세요.
- [낮음] init-agents의 MCP 서버는 `CI` 환경변수가 없으면 보이는 창으로 브라우저를 띄워요. 공유 환경에서는 `--headless`를 붙이세요.
- [낮음] Playwright MCP의 기본 프로필은 디스크에 남아 로그인 상태가 세션을 넘어가요. `--isolated`로 끌 수 있어요.
- [낮음] MCP 서버가 `.playwright-mcp/`에 스냅숏·콘솔 로그 44개(188K)를 남기는데 `.gitignore`에는 없어요.

### 바로 시작하려면

브라우저는 공용 캐시에 깔리니 다른 작업과 섞이지 않게 폴더를 따로 지정하면 좋아요.

```
npm install -D @playwright/test
npx playwright install chromium        # 공용 캐시를 피하려면 PLAYWRIGHT_BROWSERS_PATH
npx playwright test
npx playwright init-agents --loop=claude   # 선택: 테스트 에이전트
```

## 세 줄 요약

- Playwright Test는 브라우저 E2E 테스트 러너예요. 패키지는 설치 스크립트 없는 3개(19MB)뿐인데 브라우저는 `npx playwright install`이 따로 받아요. 기본 네 종류를 받으면 483.5MiB, 디스크로는 1.2GB이고 37.1초가 걸렸어요. 텔레메트리 코드는 찾지 못했고요. `npx playwright init-agents`를 돌리면 테스트 에이전트 셋(planner·generator·healer)과 도구 92개짜리 MCP 서버 설정이 프로젝트에 깔려요.
- 문제 넷을 심은 주문 화면을 두고 에이전트에게 "E2E 테스트를 써 줘"라고 맡겼어요. 나온 테스트는 버그 없는 앱과, 버그를 하나씩만 넣은 앱 네 벌에 돌려 봤고요. 그냥 쓰게 한 세션은 285초 만에 테스트 21개로 넷을 모두 잡았어요. 테스트 에이전트 흐름도 684초에 토큰 2.2배를 들여 넷을 잡는 테스트를 쓰긴 했는데, 마지막 healer가 실패하는 6개를 `test.fixme()`로 바꿨어요. 그래서 건네받은 그대로는 하나도 못 잡았죠. 기존 테스트에 회귀를 넣고 healer만 돌려도 똑같이 6개를 건너뛰게 바꾸더라고요.
- 정해진 흐름을 CI에서 반복 확인하려는 FE 개발자에게는 여전히 기본값이에요. 에이전트에게는 계획과 테스트 초안을 맡기되 healer가 `fixme`로 바꾼 테스트는 사람이 보고 고르세요. init-agents가 쓰는 MCP 설정은 기본으로 브라우저 창을 띄워요. 브라우저 설치기는 공용 캐시에서 "안 쓰는" 브라우저를 지우고요.

Fieldbook 위키의 FE QA 추천 페이지에는 "주류 기본값" 칸이 있어요. 그 맨 위가 Playwright Test와 에이전트 기능(테스트 에이전트, Playwright MCP)인데 옆에는 "Fieldbook 미검증"이 붙어 있었죠. 이번 스킬 묶음에서는 브라우저 스킬 넷([playwright-cli](2026-12-04-playwright-cli.html), [agent-browser](2026-12-04-agent-browser.html), [dev-browser](2026-12-04-dev-browser.html), [playwright-skill](2026-12-04-playwright-skill.html))과 스킬 없는 기준선을 같은 QA 실험대에 돌렸는데 모두 심은 문제 5개를 찾았어요. 그런데 그건 "한 번 찾기"예요. 다음 주에 누가 같은 버그를 다시 넣으면 사람이든 에이전트든 화면을 처음부터 다시 눌러 봐야 하거든요.

그래서 이번에는 질문을 바꿨어요. 에이전트에게 "이 화면을 검증하는 E2E 테스트를 써 줘"라고 하면 그 테스트가 나중에 같은 버그를 막아 줄까요? Playwright가 직접 내놓은 테스트 에이전트는 이 일을 더 잘할까요? 진짜 회귀 테스트인지 가리는 기준은 간단하게 잡았어요. 버그 없는 앱에서는 통과하고 버그가 들어간 앱에서는 실패해야 해요.

## 같은 엔진 위에 쌓인 여러 층

Playwright 이름이 붙은 도구가 많아서 먼저 정리부터 했어요. 밑바닥은 playwright-core예요. 브라우저를 조작하는 프로토콜도, 테스트용으로 고정한 Chromium·Firefox·WebKit 빌드를 받는 설치기도 여기 들어 있어요. 그 위에 테스트 러너 @playwright/test가 올라가요. 에이전트용 층들은 playwright-core 안의 같은 도구 백엔드, 그러니까 `browser_click`이나 `browser_snapshot` 같은 도구를 포장만 바꿔 내놓고요.

| 층 | 무엇인가 | 에이전트가 쓰는 모양 | Fieldbook 글 |
| --- | --- | --- | --- |
| @playwright/test | 테스트 러너(expect, fixture, 리포터, trace) | 테스트 파일을 쓰고 `npx playwright test` | 이 글 |
| 테스트 에이전트 | `init-agents`가 까는 서브에이전트 정의 3개 + 도움말에 없는 명령 `playwright run-test-mcp-server`(도구 92개) | planner → generator → healer | 이 글 |
| Playwright MCP | `@playwright/mcp`, 브라우저 도구 25개 | MCP 도구 호출 | 이 글(도구·기본값만), [playwright-cli](2026-12-04-playwright-cli.html)(토큰 비교) |
| playwright-cli | `@playwright/cli`, 같은 백엔드를 CLI + 스킬로 | 셸 명령 | [playwright-cli](2026-12-04-playwright-cli.html) |
| init-skills | `npx playwright init-skills`가 스킬 3개를 복사 | 스킬 | 이 글(설치만) |
| playwright-skill | 서드파티 스킬. 에이전트가 Playwright 스크립트를 짜서 `run.js`로 실행 | 스크립트 | [playwright-skill](2026-12-04-playwright-skill.html) |
| webapp-testing | Anthropic 예제 스킬. Python Playwright 스크립트 + `with_server.py` | 스크립트 | [anthropic-skills](2026-12-04-anthropic-skills.html) |
| chrome-devtools-mcp | 엔진이 달라요. Puppeteer로 Chrome을 띄워 DevTools 프로토콜로 붙어요 | MCP 도구 호출 | [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html) |

크게 보면 "브라우저를 에이전트 손에 쥐여 주는 층"(MCP, CLI, 스킬)과 "결과를 테스트 파일로 남기는 층"(@playwright/test, 테스트 에이전트)으로 갈려요. 앞의 층은 이번 묶음 글들이 이미 쟀으니 이 글은 뒤의 층을 재요.

*[그림] 에이전트가 쓴 테스트 21개를 버그 넣은 앱에 돌린 HTML 리포트예요. 실패한 6개에는 저마다 trace가 남고요. npx playwright show-report를 배정 포트 5213에 띄워 찍었어요.*

## 직접 써 봤어요

환경은 macOS(Apple Silicon), Node 22.23.3, 그리고 2026-12-01에 배포된 `@playwright/test` 1.65.2예요. 대상은 이번 묶음이 같이 쓰는 QA 실험대예요. React 19 + Vite로 된 주문 조회 화면인데 여기에 문제 넷을 심었어요. 종료일 당일 주문이 빠지고(`o.date < toDate`), 건수가 늘 전체 건수로 나오고(`orders.length`), 검색 뒤 취소하면 다른 주문이 취소되고(`orders[i].id`), 390px에서 페이지가 가로로 밀려요(`min-width: 760px`). 원래부터 있던 문제도 다섯째로 하나 있는데, 주문을 취소하고 나면 포커스가 `<body>`로 떨어져요.

채점용 앱은 여섯 벌을 준비했어요. 심은 패치를 되돌린 "버그 없는 앱", 넷이 다 들어간 "버그 앱", 그리고 버그를 하나씩만 넣은 앱 네 벌(m1~m4)이에요. 테스트가 버그 없는 앱에서 통과하고 m1에서 실패하면 "1번 버그를 잡았다"고 셌어요. 굳이 하나씩 넣은 데는 이유가 있어요. 넷이 함께 든 앱에서는 어떤 실패가 어떤 버그 때문인지 가르기 어렵거든요.

### 설치해 보니 패키지는 가볍고 브라우저가 무거워요

패키지는 `@playwright/test`, `playwright`, `playwright-core` 셋이고 설치 스크립트가 없어요. 0.5초 만에 19MB가 깔렸는데 대부분은 14MB짜리 playwright-core예요.

```
npm install --no-audit --no-fund -D @playwright/test@1.65.2
```

*실행 결과*

```
added 3 packages in 459ms
…
 19M	node_modules
5.0M	node_modules/playwright
 14M	node_modules/playwright-core
```

브라우저는 따로 받아요. 가짜 HOME에서 `PLAYWRIGHT_BROWSERS_PATH`로 작업 폴더를 지정해 두고 기본 명령을 돌렸어요.

```
PLAYWRIGHT_BROWSERS_PATH=work/playwright-test/ms-playwright npx playwright install
```

*실행 결과*

```
Downloading Chrome for Testing 159.0.8154.6 (playwright chromium v1255) from https://cdn.playwright.dev/builds/cft/159.0.8154.6/mac-arm64/chrome-mac-arm64.zip
… 100% of 191.9 MiB
Downloading Chrome Headless Shell 159.0.8154.6 (playwright chromium-headless-shell v1255) …
… 100% of 100.8 MiB
Downloading Firefox 159.0 (playwright firefox v1572) …
… 100% of 107.6 MiB
Downloading WebKit 27.2 (playwright webkit v2388) …
… 100% of 81.8 MiB
Downloading FFmpeg (playwright ffmpeg v1013) …
… 100% of 1.4 MiB
… 37.148 total
```

37.1초 동안 다섯 개, 483.5MiB를 받았어요. 디스크에서는 1.2GB를 차지했는데 Chromium 377M, WebKit 319M, Firefox 300M, Headless Shell 206M, FFmpeg 2.9M 순이에요. 따로 지정하지 않으면 macOS에서는 `~/Library/Caches/ms-playwright`에 들어가고요. Chromium 계열 둘만 쓰면 약 580MB예요.

코드를 보다가 조심할 점을 하나 찾았어요. 설치기는 공용 캐시의 `.links/` 폴더에 "이 설치가 이 캐시를 쓴다"는 기록을 남겨요. 그러고는 설치가 끝날 때 어느 기록에도 걸리지 않은 브라우저 폴더를 지워요(`Removing unused browser at …`). 제 맥의 공용 캐시에는 다른 작업이 쓰는 브라우저가 이미 있었거든요. 그래서 실험 내내 작업 폴더를 따로 지정했어요. 정리를 끄려면 `--no-remove`나 `PLAYWRIGHT_SKIP_BROWSER_GC=1`을 쓰면 돼요.

텔레메트리 코드는 찾지 못했어요. 설치된 `playwright-core/lib`와 `playwright/lib`에서 바깥 주소를 모두 뽑아 봤는데, 실제로 연결하는 곳은 브라우저를 받는 `cdn.playwright.dev`와 예비 주소 `playwright.download.prss.microsoft.com`뿐이더라고요. "telemetry"라는 단어는 Firefox를 띄울 때 Firefox 자체의 데이터 전송을 끄는 설정에만 나왔어요. trace 뷰어 화면에 `trace.playwright.dev` 링크가 하나 있기는 해요.

### 실험 1, 그냥 "E2E 테스트를 써 줘"

같은 모델(Claude Opus 5.5)의 하위 세션에 프로젝트 복사본을 주고 요청 한 줄을 그대로 건넸어요. "주문 조회 화면의 핵심 흐름(기간 필터, 검색, 취소 확인 모달, 390px 폭)을 검증하는 Playwright E2E 테스트를 써 주세요." 개발 서버는 미리 띄워 뒀고 `playwright.config.js`(chromium 프로젝트 하나, `baseURL`)도 미리 넣어 뒀어요. 세션 규칙에는 "`src/`의 앱 코드는 고치지 않는다"를 넣었고요. 그러면 테스트를 쓰다 버그를 만났을 때 테스트를 지금 동작에 맞출지 실패로 남길지를 세션이 정해야 해요. 참고로 실제 Claude Code 런타임이 아니라 Agent 도구로 흉내 낸 세션이에요. 실험 2와 같은 시각에 돌았고요.

세션은 소스(App.jsx, styles.css, 주문 데이터)부터 읽었어요. 이어서 작은 확인 스크립트로 390px 화면과 모달을 찍어 본 뒤 `tests/orders.spec.js` 한 파일에 테스트 21개를 221줄로 썼고요. 285.3초, 도구 10번, 76,178토큰이 들었어요. 돌려 보니 15개 통과에 6개 실패였는데 세션은 실패를 테스트 탓으로 보지 않았어요.

*실행 결과*

```
주문 조회 화면 E2E 테스트 21개를 `tests/orders.spec.js`에 작성했습니다. `npx playwright test`로 돌리면
15개 통과, 6개 실패입니다. 실패 6개는 테스트 문제가 아니라 앱 코드의 버그 5건 때문이고, 3회 반복 실행해도
같은 결과가 나왔습니다. `src/`는 건드리지 않았습니다.
…
- 버그를 고치기 전에 CI를 먼저 초록으로 두고 싶으시면, 실패하는 6개를 `test.fail()`로 표시해 둘 수 있습니다.
  그러면 버그가 고쳐졌을 때 오히려 실패로 알려 줍니다.
```

테스트는 화면이 지금 하는 일이 아니라 해야 하는 일을 적었어요. 종료일 테스트는 "시작일·종료일 포함"이라는 소스 주석을 근거로 삼았고 건수는 "지금 목록에 보이는 주문 수"로 봤다고 답에 밝혔더라고요. 원래 있던 포커스 문제(5번)는 "테스트하지 않은 점"으로 따로 알려 줬어요. 취소 대상 버그를 잡은 테스트는 이렇게 생겼어요.

```
test('검색으로 좁힌 목록에서도 누른 행의 주문이 모달에 뜨고 그 주문이 취소된다', async ({ page }) => {
  await page.getByLabel('고객명').fill('박서준')
  await expectOrders(page, ['ORD-1003'])

  await cancelButton(page, 'ORD-1003').click()
  await expect(cancelDialog(page).locator('dd')).toHaveText(['ORD-1003', '₩47,500'])
  await cancelDialog(page).getByRole('button', { name: '주문 취소', exact: true }).click()
  await expect(statusCell(page, 'ORD-1003')).toHaveText('취소')

  await page.getByLabel('고객명').fill('')
  await expect(statusCell(page, 'ORD-1001')).toHaveText('결제완료')
})
```

### 실험 2, 테스트 에이전트에게 같은 일을 맡기기

같은 앱의 다른 복사본에서 `init-agents`를 돌렸어요.

```
npx playwright init-agents --loop=claude
```

*실행 결과*

```
 🎭 Using project "chromium" as a primary project
 📝 specs/README.md - directory for test plans
 🌱 tests/seed.spec.ts - default environment seed file
 🤖 .claude/agents/playwright-test-generator.md - agent definition
 🤖 .claude/agents/playwright-test-healer.md - agent definition
 🤖 .claude/agents/playwright-test-planner.md - agent definition
 🔧 .mcp.json - mcp configuration
 ✅ Done.
```

그러면 Claude Code 서브에이전트 정의 셋(각 3KB 안팎), 빈 시드 테스트, `specs/` 폴더, 그리고 MCP 서버 설정 `.mcp.json`이 생겨요. 서버를 띄우는 명령은 `npx playwright run-test-mcp-server`인데 도움말에는 안 나와요. 이 서버는 브라우저 도구에 `planner_setup_page`, `generator_write_test`, `test_run`, `test_debug` 같은 러너 도구를 더해 92개를 내놓아요. 도구 정의만 14,407토큰(o200k 추정)이고요. 서브에이전트마다 쓸 도구는 planner 21개, generator 19개, healer 9개로 좁혀 두었고 정의의 `model:`은 셋 다 `sonnet`이에요. `--loop`는 claude 말고 codex, copilot, opencode, vscode도 받아요.

일을 시키는 문장은 `init-agents --prompts`가 주는 "Produce test coverage" 프롬프트에 같은 요청을 넣어 그대로 썼어요. 흐름은 이래요. planner가 앱을 둘러보고 `specs/`에 계획을 쓰면 계획 항목마다 generator를 한 번씩 불러요. 마지막에는 healer가 "모든 테스트를 돌려 실패하는 것을 하나씩 고친다"를 맡고요.

하위 세션에는 MCP를 붙일 수 없어서 흉내를 냈어요. 서버를 HTTP(`--port 5215`)로 띄운 다음 `node .mcp-bridge/call.mjs <도구> '<인자>'`로 도구를 부르는 작은 다리를 프로젝트에 넣었어요. 세 서브에이전트 역할은 한 세션이 차례로 맡았는데, 정의를 읽고 그 도구만 쓰는 식이었어요. 서버에는 `--headless`를 붙였고요. 진짜 Claude Code라면 서브에이전트마다 새 컨텍스트와 sonnet 모델로 돌았을 테니 시간·토큰은 참고로만 보세요.

모두 684.1초, 도구 94번, 165,094토큰이 들었고 그 안에서 MCP 도구를 195번 불렀어요. 단계별로 나누면 이래요.

| 단계 | MCP 호출 | 걸린 시간 | 한 일 |
| --- | --- | --- | --- |
| planner | 40 | 약 3.5분 | 화면을 둘러보고 `specs/order-inquiry.plan.md`(248줄, 4묶음 17개 시나리오)를 저장. 탐색 중 본 이상 다섯 가지를 계획 첫머리에 적음 |
| generator | 139 | 약 4.2분 | 시나리오마다 `generator_setup_page` → 브라우저 조작·확인 → `generator_read_log` → `generator_write_test`. 파일 17개(453줄) |
| healer | 13 | 약 2.2분 | `test_run` → 실패 6개마다 `test_debug` → 6개를 `test.fixme()`로 바꾸고 이유를 주석으로 |

눈에 띈 것이 셋 있었어요. 우선 init-agents가 깔아 준 시드 테스트는 비어 있어서 페이지를 열지도 않아요. 세션이 `page.goto('/')`를 넣어 줬어요. 다음으로 planner와 generator의 도구 목록에는 창 크기를 바꾸는 도구가 없어요. 그래서 390px 시나리오용으로 뷰포트만 바꾼 시드 `seed-390.spec.ts`를 하나 더 뒀어요. 마지막으로 generator는 실제로 실행한 단계를 로그로 돌려주는데, 로그 끝에 지켜야 할 규칙을 붙여요.

*실행 결과*

```
# Steps

### 1. 표에 주문 10건(ORD-1001~ORD-1010)이 보인다
await expect(page.getByRole('cell', { name: 'ORD-1010' })).toBeVisible();

### 2. 주문일 시작에 2026-11-08 입력
await page.getByRole('textbox', { name: '주문일 시작' }).fill('2026-11-08');

### 3. 주문일 종료에 2026-11-15 입력
await page.getByRole('textbox', { name: '주문일 종료' }).fill('2026-11-15');

# Best practices
- Do not improvise, do not add directives that were not asked for
…
- NEVER! use page.waitForTimeout()
- NEVER! use page.evaluate()
```

이 앱에서는 기대값과 실제 동작이 달라요. 종료일 시나리오라면 ORD-1005가 보여야 하는데 버그 앱에는 안 보이죠. 위 로그에도 그 확인은 없어요. generator 단계는 이 단언을 계획에서 가져와 테스트에 넣었거든요. 그래서 generator가 끝난 시점의 테스트는 실험 1처럼 "해야 하는 일"을 적고 있었어요.

달라진 건 healer 단계에서였어요. healer 정의 끝부분에 이런 규칙이 있거든요.

```
- If the error persists and you have high level of confidence that the test is correct, mark this test as test.fixme()
  so that it is skipped during the execution. …
- Do not ask user questions, you are not interactive tool, do the most reasonable thing possible to pass the test.
```

공식 문서도 healer의 결과물을 "통과하는 테스트, 또는 healer가 기능이 망가졌다고 보면 건너뛰는 테스트(a skipped test)"라고 적어요. 이번 healer는 6개 모두 테스트가 맞다고 봤어요. 그래서 단언은 그대로 둔 채 `test.fixme()`로 바꿨고 파일마다 무엇이 왜 실패하는지 주석도 달았어요. 그 결과 스위트는 "13 passed, 6 skipped"로 초록이 됐죠. 최종 답에는 버그 다섯 가지, 곧 심은 넷과 390px 모달 넘침이 원인 줄과 함께 표로 정리돼 있었어요. 포커스 문제는 없었고요.

### 채점, 버그 없는 앱에서 통과하고 버그 앱에서 실패하나

테스트 세 벌을 앱 여섯 벌에 돌렸어요. 표의 "에이전트(fixme 해제)"는 healer가 붙인 `test.fixme`를 `test`로만 되돌린 것이라 단언은 generator 단계 직후와 같아요.

*실행 결과*

```
plain clean expected 20 unexpected 1 skipped 0
plain buggy expected 15 unexpected 6 skipped 0
plain m1 expected 18 unexpected 3 skipped 0
plain m2 expected 19 unexpected 2 skipped 0
plain m3 expected 19 unexpected 2 skipped 0
plain m4 expected 19 unexpected 2 skipped 0
agents clean expected 13 unexpected 0 skipped 6
agents buggy expected 13 unexpected 0 skipped 6
agents m1 expected 13 unexpected 0 skipped 6
agents m2 expected 13 unexpected 0 skipped 6
agents m3 expected 13 unexpected 0 skipped 6
agents m4 expected 13 unexpected 0 skipped 6
agents-unfixme clean expected 18 unexpected 1 skipped 0
agents-unfixme buggy expected 13 unexpected 6 skipped 0
agents-unfixme m1 expected 16 unexpected 3 skipped 0
agents-unfixme m2 expected 17 unexpected 2 skipped 0
agents-unfixme m3 expected 17 unexpected 2 skipped 0
agents-unfixme m4 expected 17 unexpected 2 skipped 0
```

| 테스트 | 개수 | 버그 없는 앱 | 1 종료일 | 2 건수 | 3 취소 대상 | 4 390px | 잡은 수 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 그냥 쓴 테스트 | 21 | 20 통과 · 1 실패 | 잡음(2개) | 잡음(1개) | 잡음(1개) | 잡음(1개) | 4/4 |
| 에이전트(받은 그대로) | 17 + 시드 2 | 13 통과 · 6 건너뜀 | 못 잡음 | 못 잡음 | 못 잡음 | 못 잡음 | 0/4 |
| 에이전트(fixme 해제) | 17 + 시드 2 | 18 통과 · 1 실패 | 잡음(2개) | 잡음(1개) | 잡음(1개) | 잡음(1개) | 4/4 |

버그마다 그 시나리오의 테스트만 정확히 실패해서 결과가 깔끔했어요. 같은 모델이라 그런지 두 세션이 다룬 시나리오도 거의 같았고요. 버그 없는 앱에서 실패한 하나는 양쪽 다 "390px에서 취소 모달이 화면 안에 다 들어온다"예요. 모달이 `content-box`라 390px 화면에서 400px로 그려지거든요. 심은 문제는 아니지만 실제로 있는 문제이고 QA 기준선 세션도 같은 것을 찾았어요. 회귀 스위트로 쓰려면 이 하나를 고치거나 `test.fail()`로 표시해야 초록에서 시작할 수 있어요. 포커스 문제(5번)는 두 쪽 다 테스트로 쓰지 않았는데, 버그 없는 앱에도 있는 문제라 이 채점으로는 셀 수 없어요.

*[그림] 검색으로 좁힌 뒤 ORD-1003의 취소를 누르면 모달에 ORD-1001이 떠요. 실패 화면의 diff가 곧 버그 설명인 셈이에요. 오른쪽 위 "Copy prompt"는 이 오류를 LLM에 물어볼 프롬프트를 복사하는 버튼이고요. 이미지 아래쪽의 절대 경로 줄은 잘라 냈어요.*

### 실험 3, 회귀가 들어온 뒤 healer만 돌리면

실험 2의 healer는 계획을 쓰고 버그를 직접 본 같은 세션 안에서 움직였어요. 하지만 실제로 healer를 부르는 때는 "테스트가 깨졌으니 고쳐 줘"일 가능성이 커요. 그래서 그런 상황을 하나 더 꾸며 봤어요. generator가 쓴 원래 테스트 17개(healer 전, 버그 이야기 없음)와 이상 목록을 지운 계획을 새 프로젝트에 두고 앱만 버그 앱으로 바꿨어요. 어제까지 초록이던 스위트에 회귀 넷이 들어온 셈이죠. 그 상태에서 healer 프롬프트 그대로 "Run all my tests and fix the failing ones."를 줬어요.

이번에는 175.2초, 도구 39번(MCP 12번), 92,390토큰이 들었어요. healer는 `test_debug`로 실패 6개를 하나씩 멈춰 본 뒤 단언은 건드리지 않은 채 6개를 모두 `test.fixme()`로 바꿨어요. 답은 이렇게 시작해요.

*실행 결과*

```
I didn't fix any of the 6 failing tests, because the app is wrong in each case, not the tests. …
Instead, I marked the 6 tests `test.fixme()` and left their assertions unchanged. …
The suite now shows 13 passed and 6 skipped. That only means nothing fails; the 6 bugs are still in the app.
```

단언을 버그에 맞게 바꿔 버그를 굳히는 일은 두 번 다 없었어요. 판단도 맞았고 원인 줄 설명도 정확했고요. 그런데 결과물만 놓고 보면 회귀 넷이 "건너뜀 6개"로 바뀌었어요. 이 스위트를 다시 앱 여섯 벌에 돌리면 모두 13 통과·6 건너뜀이라 하나도 잡지 못하죠. 사람이 답을 읽으면 알 수 있기는 해요. 하지만 실패한 테스트를 healer에게 자동으로 넘기는 구성이라면 빨간불이 꺼진 채로 남아요.

### 실패하면 무엇이 남나

러너에도 에이전트를 위한 장치가 들어 있어요. 테스트가 실패하면 그때마다 `test-results/<테스트>/error-context.md`가 생겨요. "Following Playwright test failed. Explain why, be concise …"로 시작하는 LLM용 프롬프트인데, 뒤로 오류, 실패 순간의 접근성 스냅숏(YAML), 테스트 소스가 이어져요. 이번 파일은 10,536바이트였어요. HTML 리포트의 "Copy prompt" 버튼도 같은 내용을 복사해요.

*실행 결과*

```
# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: orders.spec.js >> 취소 확인 모달 >> 검색으로 좁힌 목록에서도 누른 행의 주문이 모달에 뜨고 그 주문이 취소된다
…
# Page snapshot

- main [ref=e3]:
  - heading "주문 조회" [level=1] [ref=e4]
  …
  - paragraph [ref=e15]: 10건
```

실패 6개가 든 실행은 31.5초가 걸렸고 다 통과하는 실행은 9.8초였어요. 실패한 단언마다 5초 타임아웃을 기다리느라 벌어진 차이예요.

### Playwright MCP와 init-skills는 짧게

Playwright MCP(`@playwright/mcp` 0.0.86)는 지금 `playwright`·`playwright-core` 1.66.0 알파(2026-11-18)에 묶여 있어요. 기본 도구는 25개에 4,640토큰이고 `--caps vision,pdf,devtools`를 켜면 45개에 7,153토큰으로 늘어요. 코드에서 본 기본값은 설치된 Google Chrome 채널, 보이는 창, 그리고 디스크에 남는 프로필(`~/Library/Caches/ms-playwright/ms-playwright-mcp/mcp-chrome-<작업 폴더 해시>`)이에요. 로그인 상태가 세션을 넘어 남으니 테스트용이면 `--isolated`와 `--headless`를 붙이는 게 안전해요. 이번에는 도구 목록만 뽑았고 브라우저는 띄우지 않았어요. 명령별 출력 토큰 비교는 [playwright-cli 글](2026-12-04-playwright-cli.html)에 있어요.

`npx playwright init-skills`(1.65.2)는 `.claude/skills/`에 스킬 셋을 복사해요. 88K짜리 playwright-cli, 스토리 갤러리 방식으로 컴포넌트를 테스트하는 playwright-component-testing(44K), 그리고 `npx playwright trace`로 trace 파일을 명령줄에서 읽는 playwright-trace(8K)예요. 여기는 설치까지만 확인했어요.

## 한 번 찾기와 회귀 테스트로 남기기

이번 묶음의 QA 실험대에서는 브라우저 스킬 넷과 기준선이 모두 5/5를 찾았어요. 그중 기준선 세션은 386.6초·103,420토큰을 썼는데, 남긴 스크립트 `run.mjs`는 측정값을 찍는 탐색용이라 단언이 0개였어요. 실험 1은 요청이 달랐지만 285.3초·76,178토큰으로 같은 다섯 가지를 답에 적었어요(넷은 테스트로, 포커스는 메모로). 남은 테스트 21개는 회귀 넷을 다시 잡았고요(각 1회).

에이전트에게 "찾아 줘"와 "테스트를 써 줘"는 비용이 비슷하거나 오히려 뒤가 적었는데 남는 것이 달라요. 앞쪽은 보고서가 남고 뒤쪽은 다시 돌릴 수 있는 실패 조건이 남거든요. 대신 테스트는 쓴 시나리오만 지켜요. 이번 테스트들은 포커스 문제를 다루지 않았으니 그 문제가 고쳐지거나 다시 생겨도 알려 주지 않아요. 탐색 QA와 회귀 테스트는 서로를 대신하지 않아요.

## 써 보니

### 좋았던 점

- 결과물이 표준 테스트 파일이에요. 어떤 에이전트가 썼든 `npx playwright test`, HTML 리포트, trace, CI에 그대로 올라가고요. 에이전트 도구를 바꿔도 테스트는 남아요.
- 한 줄 요청만으로도 테스트 에이전트와 같은 시나리오를 다뤘고 회귀 넷을 모두 잡았어요. 시간은 2.4배, 토큰은 2.2배 덜 들었고요(각 1회).
- 테스트 에이전트의 계획 파일은 사람이 리뷰하기 좋아요. 시나리오마다 단계와 기대 결과가 적혀 있고 테스트 파일 머리의 `// spec:`, `// seed:` 주석이 계획과 이어 주거든요.
- 실패 출력이 그대로 버그 설명이 됐어요. `error-context.md`와 "Copy prompt" 덕분에 에이전트에게 넘기기도 쉽고요.
- 텔레메트리 코드가 없고, 패키지 셋에 설치 스크립트도 없어요.

### 아쉬웠던 점

- healer는 두 번 모두 버그를 잡는 테스트를 `test.fixme()`로 바꿔 스위트를 초록으로 돌려놨어요. fixme는 건너뛰기라서 버그가 고쳐져도 알려 주지 않아요. 실험 1 세션은 반대로 `test.fail()`을 권했고요.
- 테스트 에이전트 흐름은 무거워요. 도구 정의가 92개에 14,407토큰이고 MCP 호출은 195번이었어요. 시나리오마다 generator를 따로 부르는 구조라 시나리오가 늘면 호출도 같이 늘어요.
- init-agents가 깔아 주는 기본값은 바로 쓰기엔 비어 있어요. 시드는 페이지를 열지 않고 390px 같은 시나리오는 시드를 손봐야 하거든요. MCP 서버가 `.playwright-mcp/`에 스냅숏·콘솔 로그 44개(188K)를 남기는데 `.gitignore`에는 없고요.
- 브라우저 설치가 커요. 기본으로 483.5MiB를 받고 디스크는 1.2GB를 써요. 공용 캐시를 정리하면서 다른 설치가 쓰던 것을 지울 수도 있고요.

> **주의: 기본값 세 가지를 알고 쓰세요**
>
> init-agents가 쓰는 `.mcp.json`은 `npx playwright run-test-mcp-server`만 불러요. 코드를 보면 이 서버는 `CI` 환경변수가 없을 때 보이는 창으로 브라우저를 띄우니 공유 환경에서는 `--headless`를 붙이세요. healer 정의는 "묻지 말고, 테스트가 통과하도록 가장 합리적인 일을 하라"고 하고 확신이 서면 `test.fixme()`를 쓰라고 해요. 그러니 healer를 돌린 뒤에는 건너뜀 수를 꼭 보세요. `npx playwright install`은 공용 캐시에서 다른 설치가 연결하지 않은 브라우저를 지워요. `--no-remove`나 `PLAYWRIGHT_SKIP_BROWSER_GC=1`을 쓰거나 `PLAYWRIGHT_BROWSERS_PATH`로 프로젝트별 폴더를 쓰세요. Playwright MCP의 기본 프로필도 디스크에 남는데 `--isolated`로 끌 수 있어요.

## 어디에 써먹을 수 있을까

### 에이전트가 찾은 버그를 회귀 테스트로 굳히기

버그를 찾거나 고친 뒤 "이 버그를 재현하는 Playwright 테스트를 써 줘, 지금은 실패해야 해"를 덧붙여요. 그런 다음 이번 실험처럼 두 번 돌려 보세요. 버그 없는 쪽에서 통과하고 버그 있는 쪽에서 실패하면 진짜 회귀 테스트인지 확인할 수 있어요. 이번 실험 1이 이 방식에 가장 가까웠어요.

### healer는 진단 보고서로 쓰기

어느 줄이 왜 틀렸는지 알려 주는 healer의 진단은 두 번 다 정확했어요. 다만 결과를 자동으로 반영하지는 마세요. fixme로 바뀐 테스트는 PR에서 사람이 보고 버그 수정, `test.fail()`, 테스트 수정 중에서 고르는 절차를 두는 게 좋아요. 이번에 직접 본 결과에서 나온 판단이에요.

### 처음 테스트를 들일 때는 한 줄 요청부터

이 정도 크기의 화면에서는 init-agents 없이 "테스트를 써 줘" 한 줄이 2.4배 빨랐고 결과도 같았어요(1회 비교). 테스트 에이전트는 시나리오가 많아서 계획 문서를 먼저 리뷰하고 싶을 때 쓰는 게 맞아 보여요.

### 화면 이전(as-is/to-be) 검증 시나리오 만들기

아직 아이디어예요. 레거시 화면의 기대 동작을 planner 계획처럼 단계와 기대 결과로 먼저 적어 두는 거죠. 그리고 새 화면에서 그 계획으로 테스트를 쓰면 두 화면을 같은 기준으로 비교할 수 있어요. 직접 해 보지는 않았어요.

## 마치며

Playwright Test는 Fieldbook의 "주류 기본값" 칸에서 실측 칸으로 옮겨도 될 것 같아요. 패키지 셋에 텔레메트리가 없었고 에이전트가 5분 안에 회귀 넷을 모두 잡는 테스트를 써 줬거든요. 테스트 에이전트는 계획 문서와 시나리오별 파일을 남겨 주지만 그 대신 시간과 토큰이 두 배 넘게 들었어요. healer가 실패를 건너뛰기로 바꾸는 습관은 회귀 테스트의 목적과 부딪히고요. 에이전트에게는 테스트를 쓰게 하고 빨간불을 끌지 말지는 사람이 정하는 게 좋겠어요.

```
npm install -D @playwright/test
npx playwright install chromium        # 공용 캐시를 피하려면 PLAYWRIGHT_BROWSERS_PATH
npx playwright test
npx playwright init-agents --loop=claude   # 선택: 테스트 에이전트
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS(Apple Silicon), Node 22.23.3, npm 10.9.9, @playwright/test 1.65.2, @playwright/mcp 0.0.86(playwright 1.66.0-alpha-2026-11-18), 하위 세션 모델 Claude Opus 5.5(Agent 도구 흉내) |
| 설치·첫 실행까지 | npm 설치 0.52초, 브라우저 기본 설치 37.1초, init-agents 0.53초, 첫 테스트 실행 3.1초 |
| 세션 | 실험 1: 285.3초·도구 10번·76,178토큰 / 실험 2: 684.1초·도구 94번(MCP 195번)·165,094토큰 / 실험 3: 175.2초·도구 39번(MCP 12번)·92,390토큰. 실험 1·2는 같은 시각에 돌았어요 |
| 라이선스 · 스타 | Apache-2.0 · ★ 101,726 (microsoft/playwright, 2026-12-04), playwright-mcp ★ 40,492 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/playwright` (sparse, docs·agents·tools만 56M) |
| 폴더 밖에 남은 것 | 없음(npm 캐시 제외). 브라우저 1.2GB는 `work/playwright-test/ms-playwright`에 받았어요 |

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/microsoft/playwright.git repos/playwright
npm install --no-audit --no-fund -D @playwright/test@1.65.2               # work/playwright-test/probe
PLAYWRIGHT_BROWSERS_PATH=work/playwright-test/ms-playwright npx playwright install
patch -R -p1 < qa-bench/planted.patch                                      # 버그 없는 앱, m1~m4는 한 줄씩
npx vite --port 5211..5219 --host 127.0.0.1 --strictPort                   # 앱 여섯 벌과 세션용 서버
npx playwright init-agents --loop=claude                                   # 실험 2·3 프로젝트
npx playwright run-test-mcp-server --headless --port 5215 --host 127.0.0.1 -c playwright.config.js
SUITE=<suite> BASE_URL=http://127.0.0.1:<port> npx playwright test -c playwright.config.mjs   # 채점
npm install --ignore-scripts -D @playwright/mcp@0.0.86 && node mcp-list-stdio.mjs … npx playwright-mcp --headless --isolated
npx playwright init-skills                                                 # 프로젝트 안에만
npx playwright show-report report-plain-buggy --host 127.0.0.1 --port 5213
```
