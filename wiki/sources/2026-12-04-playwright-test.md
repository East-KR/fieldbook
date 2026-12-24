---
name: 2026-12-04-playwright-test
description: "원문 글: Playwright Test, 단일 문장 회귀 테스트 작성과 내장 테스트 에이전트 비교. Microsoft의 E2E 테스트 러너 @playwright/test와 planner, generator, healer로 구성된 테스트 에이전트 및 Playwright MCP를 공통 QA 실험대에서 검증했습니다."
metadata:
  type: "article"
  title: "Playwright Test, 단일 문장 회귀 테스트 작성과 내장 테스트 에이전트 비교"
  date: "2026-12-04"
  repo: "microsoft/playwright"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "서브에이전트", "MCP", "테스트"]
  reading_minutes: 17
  byline: "github.com/microsoft/playwright 읽는 데 17분 @playwright/test 1.65.2, @playwright/mcp 0.0.86, 소스 2b9f878"
  human_page: "../../site/2026-12-04-playwright-test.html"
---

# Playwright Test, 단일 문장 회귀 테스트 작성과 내장 테스트 에이전트 비교

Microsoft의 E2E 테스트 러너 @playwright/test와 planner, generator, healer로 구성된 테스트 에이전트 및 Playwright MCP를 공통 QA 실험대에서 검증했습니다.

## 요약

Playwright Test는 Microsoft의 브라우저 E2E 테스트 러너입니다. 에이전트에 E2E 테스트 작성을 한 줄로 지시하자 의도적으로 심은 버그 네 가지를 모두 잡아내는 회귀 테스트가 작성된 반면, 내장 테스트 에이전트의 healer는 해당 실패를 건너뛰기 상태로 전환했습니다.

**판정: 도입 권장** 에이전트에 재실행 가능한 회귀 테스트 작성을 맡기는 기본 도구로 적합합니다. 다만 healer가 `test.fixme()`로 바꾼 항목은 사람이 직접 검토해 처리 방식을 정해야 하며 본문의 수치는 모두 하위 세션 재현 환경의 1회 실험 결과입니다.

### 동작 흐름

1. **테스트 코드 작성**: 화면의 기대 동작을 단언문으로 기술한 표준 테스트 파일을 생성합니다.
2. **고정 브라우저 실행**: `npx playwright test`가 버전에 묶인 브라우저 빌드에서 테스트를 실행합니다.
3. **회귀 유입 시 실패**: 정상 앱에서 통과하고 결함 앱에서 실패해야 유효한 회귀 테스트입니다.
4. **실패 문맥 기록**: 실패 시마다 HTML 리포트, trace, LLM 전달용 `error-context.md`가 생성됩니다.

### 일회성 탐색 QA와 재실행 가능한 회귀 테스트의 차이

Fieldbook 위키의 FE QA 권장 목록 최상단에 올라 있던 Playwright Test와 내장 에이전트 기능을 실제 실험대에서 직접 측정했습니다.

앞서 비교한 브라우저 스킬 네 가지와 무스킬 기준선은 모두 QA 실험대에 심어 둔 결함 5개를 찾아냈지만 이는 일회성 탐색입니다. 이후 작업에서 같은 버그가 다시 유입되면 처음부터 화면을 다시 조작해 봐야 합니다.

이번에는 에이전트가 작성한 E2E 테스트가 이후 동일 결함의 재발을 실제로 차단하는지, 그리고 공식 테스트 에이전트 파이프라인이 단순 프롬프트보다 나은 결과를 내는지 검증했습니다.

**일회성 탐색 QA**

- 에이전트가 화면을 조작하고 텍스트 보고서를 남깁니다
- 기준선 세션 기준 386.6초, 103,420토큰 소모 1회
- 남겨진 보조 스크립트 `run.mjs`에는 단언문이 0개입니다

**회귀 테스트 코드 확보**

- CI에서 반복 실행할 수 있는 실패 조건이 남습니다
- 단일 문장 요청 세션 기준 285.3초, 76,178토큰 소모 1회
- 생성된 테스트 21개가 네 가지 회귀 결함을 모두 잡아냈습니다

### 단일 코어 엔진 위에 얹힌 네 가지 도구 계층

Playwright 생태계 도구는 계층별로 역할이 나뉩니다. 최하단 `playwright-core`가 브라우저 제어 프로토콜과 전용 브라우저 설치기를 제공하고 그 위에 테스트 러너인 `@playwright/test`가 올라갑니다.

에이전트 연동 계층들은 동일한 `browser_click`, `browser_snapshot` 백엔드를 서로 다른 인터페이스로 감싼 구조입니다. 에이전트가 직접 브라우저를 만지는 조작 계층과 최종 테스트 파일을 산출하는 계층 중 이번 글은 후자를 다룹니다.

1. **MCP, CLI, 스킬**: 브라우저를 실시간 제어하는 계층이며 `@playwright/mcp`는 도구 25개를 노출합니다.
2. **테스트 에이전트**: `init-agents`가 구성하는 planner, generator, healer와 도구 92개 전용 MCP 서버입니다.
3. **@playwright/test**: 단언문 expect, fixture, 리포터, trace를 제공하는 표준 테스트 러너입니다.
4. **playwright-core**: 브라우저 제어 프로토콜과 Chromium, Firefox, WebKit 빌드 설치기입니다.

### 가벼운 npm 패키지와 1.2GB 규모의 전용 브라우저 설치

Apple Silicon 기반 macOS와 Node 22.23.3 환경에서 `@playwright/test` 1.65.2를 검증했습니다. npm 패키지는 설치 스크립트 없는 3개뿐이며 실제 브라우저 바이너리는 `npx playwright install`로 별도 내려받습니다.

소스 내 텔레메트리 수집 코드는 없었으며 외부 도메인 참조를 전수 추출한 결과 브라우저 다운로드용 `cdn.playwright.dev`와 예비 미러 주소만 사용됐습니다.

- 19 MB: 패키지 3개 용량, 0.5초 만에 설치
- 483.5 MiB: 기본 브라우저 설치 시 다운로드 용량
- 1.2 GB: 설치된 브라우저 5종의 디스크 점유 용량
- 37.1 초: 기본 브라우저 설치 소요 시간 1회

설치기가 완료 단계에서 공용 캐시 내 미참조 브라우저 폴더를 자동 삭제하므로 다른 프로젝트 환경을 보호하기 위해 실험 내내 `PLAYWRIGHT_BROWSERS_PATH`로 별도 경로를 지정했습니다.

### 실험 1: 단일 문장 지시로 회귀 결함 4종을 모두 잡는 테스트 확보

종료일 당일 누락, 필터 시 전체 건수 고정, 검색 후 엉뚱한 주문 취소, 390px 가로 넘침 네 가지 결함을 심은 주문 조회 화면을 두고 `src/` 앱 코드 수정 금지 조건과 함께 E2E 테스트 작성을 한 줄로 요청했습니다.

하위 세션은 소스를 먼저 분석한 뒤 285.3초, 도구 호출 10회, 76,178토큰 만에 `tests/orders.spec.js` 단일 파일에 221줄, 테스트 21개를 작성했습니다. 실행 결과 15개 통과, 6개 실패가 나왔으나 세션은 이를 테스트 오류가 아닌 앱 결함으로 정확히 분류했습니다.

현재의 깨진 동작이 아니라 정상 명세를 단언문으로 작성했으며, 수정 전 CI 통과가 필요하면 실패 항목을 `test.fail()`로 표시해 두었다가 버그 수정 시 알림을 받으라고 안내했습니다.

*[그림] 작성된 테스트 21개를 결함 앱에 실행한 HTML 리포트 화면이며 실패한 6개 항목마다 실행 trace가 첨부됩니다.*

### 실험 2: 테스트 에이전트 3단계 실행과 healer의 건너뛰기 처리

별도 복사본에서 `npx playwright init-agents --loop=claude`를 실행해 서브에이전트 정의 3종, 빈 시드 파일, `specs/` 폴더, 도구 92개(약 14,407토큰)를 노출하는 MCP 설정을 생성했습니다.

하위 세션 환경에 맞춰 MCP 서버를 로컬 HTTP로 띄우고 단일 세션이 세 역할을 순서대로 수행했습니다. 총 684.1초, 도구 호출 94회(내부 MCP 호출 195회), 165,094토큰이 소요됐으며 실제 분리된 sonnet 서브에이전트 환경과는 비용 차이가 날 수 있습니다.

1. **planner**: MCP 40회, 약 3.5분 동안 탐색해 4개 그룹 17개 시나리오의 248줄 계획서를 작성합니다.
2. **generator**: MCP 139회, 약 4.2분 동안 시나리오별 파일 17개, 총 453줄 테스트를 생성합니다.
3. **healer**: MCP 13회, 약 2.2분 동안 실패 6개를 모두 `test.fixme()`로 바꾸고 원인 주석을 남깁니다.

generator 직후의 테스트는 실험 1과 동일하게 정상 명세를 검증하고 있었으나, 앱 결함이 확실할 때 `test.fixme()`를 쓰도록 규정한 healer 단계를 거치면서 전체 스위트가 13개 통과, 6개 건너뜀 상태인 녹색으로 바뀌었습니다.

### 개별 결함 앱 6벌 교차 채점: 4/4 대 0/4

정상 앱, 4개 결함 통합 앱, 개별 결함을 하나씩만 주입한 m1부터 m4까지 총 여섯 벌의 앱에 생성된 테스트 스위트를 교차 실행해 실제 회귀 차단 능력을 채점했습니다.

단일 문장 요청 테스트와 fixme만 제거한 에이전트 테스트 모두 각 결함에 해당하는 테스트만 정확히 실패시켜 4/4를 기록했습니다. 정상 앱에서도 공통으로 실패한 1건은 390px 화면에서 취소 모달이 400px 폭으로 넘치는 기존 실제 결함이었습니다.

*[그림] 검색 필터 적용 후 ORD-1003 취소를 눌렀을 때 모달에 ORD-1001이 표시되어 잡힌 실패 diff 화면입니다.*

- 4/4: 단일 문장 요청으로 작성한 테스트 21개 1회
- 0/4: healer 완료 직후 상태, 13 통과 및 6 건너뜀 1회
- 4/4: 에이전트 테스트에서 fixme만 제거한 상태 1회

### 실험 3: 사후 유입된 회귀 버그에 healer를 단독 투입한 결과

기존에 통과하던 정상 테스트 스위트에 사후 회귀가 유입된 상황을 재현하기 위해 generator 직후의 정상 테스트 17개를 두고 대상 앱만 결함 버전으로 교체한 뒤 healer 단독 실행을 맡겼습니다.

175.2초, 도구 호출 39회, 92,390토큰 동안 healer는 단언문을 잘못된 앱 동작에 맞춰 변조하지는 않았으나 실패한 6개 테스트를 전부 다시 `test.fixme()`로 전환했습니다.

```
I didn't fix any of the 6 failing tests, because the app is wrong in each case, not the tests. …
The suite now shows 13 passed and 6 skipped. That only means nothing fails; the 6 bugs are still in the app.
```

원인 진단 문구는 정확했지만 CI 결과만 보면 신규 유입된 회귀 버그 네 건이 건너뜀 처리되어 녹색 통과로 바뀌므로 실패 테스트를 healer에 무인 자동 반영하는 파이프라인은 위험합니다.

### 검증 결과

**된 것**

- 단일 문장 지시만으로 네 가지 회귀를 모두 잡았고 시간 2.4배, 토큰 2.2배를 절약했습니다
- 산출물이 표준 스펙 파일이라 `npx playwright test`, 리포트, trace, CI에 그대로 연결됩니다
- 테스트 에이전트의 마크다운 계획서가 단계와 기대 결과를 명확히 적어 사전 리뷰에 적합합니다
- 실패 시 자동 생성되는 `error-context.md`와 Copy prompt 버튼으로 후속 디버깅 전달이 쉽습니다
- 패키지 3종 모두 설치 스크립트와 자체 텔레메트리 코드가 없습니다

**안 된 것과 아쉬운 점**

- healer가 두 차례 실험 모두 실제 앱 결함을 잡은 테스트를 `test.fixme()`로 꺼 버렸습니다
- 테스트 에이전트 파이프라인은 도구 92개 스키마와 195회 MCP 호출로 실행 부담이 큽니다
- 기본 생성 시드 파일이 빈 상태이고 모바일 뷰포트 검증은 시드를 별도로 수정해야 합니다
- 취소 후 포커스 유실 결함은 두 방식 모두 시나리오에 포함하지 않아 감지하지 못했습니다

### 적합한 상황

**적합한 경우**

- 핵심 사용자 흐름을 CI에서 반복 검증하려는 프런트엔드 팀
- 에이전트가 수정한 버그를 재발 방지 회귀 테스트로 고정하려는 경우
- 대규모 화면이라 구현 전에 테스트 시나리오 계획서부터 검토하려는 경우

**맞지 않는 경우**

- 깨진 테스트를 healer가 자동 수정해 사람 검토 없이 바로 병합하는 무인 구성
- 사전 시나리오에 없는 미지의 결함을 찾는 탐색 QA를 테스트 코드만으로 대체하려는 경우

### 활용 시나리오

- **발견하거나 수정한 버그를 회귀 테스트로 고정할 때** [직접 확인]: 재현 스펙을 작성하게 한 뒤 수정 전후 앱에 각각 실행해 실패와 통과가 정확히 교차하는지 확인합니다.
- **실패한 E2E 테스트의 원인 진단을 에이전트에 맡길 때** [직접 확인]: 앱 결함과 테스트 오류를 구분하는 healer의 원인 분석은 두 번 모두 정확했습니다. 자동 병합 대신 PR에서 사람이 `test.fail()` 여부를 결정해야 합니다.
- **단일 화면에 기본 E2E 스위트를 처음 도입할 때** [직접 확인]: 소규모 화면에서는 `init-agents` 없이 한 줄 프롬프트로 작성하게 한 쪽이 2.4배 빠르고 검출 결과도 동일했습니다.
- **레거시 화면과 신규 전환 화면의 동작 동등성을 검증할 때** [아이디어]: 기존 화면의 기대 동작을 계획서로 정리한 뒤 신규 화면 스펙으로 변환해 동일 기준으로 대조하는 구성이며 직접 실행하지는 않았습니다.

### 설치 전 확인 사항

- [중간] `npx playwright install` 실행 끝에 공용 캐시의 타 버전 미연결 브라우저를 삭제하므로 `--no-remove`, `PLAYWRIGHT_SKIP_BROWSER_GC=1`, 또는 프로젝트별 `PLAYWRIGHT_BROWSERS_PATH` 설정이 필요합니다.
- [중간] healer 지침이 사용자 질문 없이 스위트 통과를 우선하며 앱 버그 확신 시 `test.fixme()` 전환을 지시하므로 실행 후 skipped 건수 증가를 반드시 확인해야 합니다.
- [낮음] `init-agents`가 등록하는 MCP 서버는 `CI` 환경변수가 없으면 창 모드로 실행되므로 원격 및 공유 환경에서는 `--headless`를 추가해야 합니다.
- [낮음] Playwright MCP 기본 프로필이 디스크에 유지되어 세션 간 인증 상태가 남으므로 격리가 필요하면 `--isolated`를 붙여야 합니다.
- [낮음] MCP 실행 중 `.playwright-mcp/` 폴더에 스냅숏과 로그가 쌓이나 기본 `.gitignore`에는 등록되지 않습니다.

### 시작 명령

다른 프로젝트의 브라우저 캐시 정리를 피하려면 전용 브라우저 경로 환경변수를 지정하는 편이 안전합니다.

```
npm install -D @playwright/test
npx playwright install chromium        # 공용 캐시를 피하려면 PLAYWRIGHT_BROWSERS_PATH
npx playwright test
npx playwright init-agents --loop=claude   # 선택: 테스트 에이전트
```

## 세 줄 요약

- Playwright Test는 브라우저 E2E 테스트 러너입니다. npm 패키지는 설치 스크립트가 없는 3개, 19MB뿐이며 브라우저는 `npx playwright install`로 별도 내려받습니다. 기본 설치 시 37.1초 동안 483.5MiB를 받아 디스크 1.2GB를 차지하며 자체 텔레메트리 코드는 없습니다. `npx playwright init-agents`를 실행하면 planner, generator, healer 등 테스트 에이전트 3종과 도구 92개를 제공하는 전용 MCP 서버 설정이 프로젝트에 구성됩니다.
- 결함 네 가지를 심은 주문 조회 화면에 E2E 테스트 작성을 맡기고 정상 앱 및 개별 결함 앱 네 벌에 교차 실행해 채점했습니다. 단일 문장 요청 세션은 285초 만에 테스트 21개를 작성해 네 결함을 모두 잡아냈습니다. 반면 테스트 에이전트 흐름은 684초와 토큰 2.2배를 들여 동일한 결함을 잡는 테스트를 생성했으나 마지막 healer 단계가 실패 6건을 모두 `test.fixme()`로 전환해 그대로 실행하면 결함 검출이 0/4가 됐습니다. 통과하던 스위트에 사후 회귀를 넣고 healer만 단독 실행했을 때도 동일하게 6건을 건너뛰기 처리했습니다.
- 핵심 화면 흐름을 CI에서 반복 검증하려는 프런트엔드 개발자에게 표준 선택지입니다. 에이전트에 계획과 테스트 초안 작성을 맡기되 healer가 `fixme`로 전환한 항목은 반드시 사람이 검토해야 합니다. 아울러 `init-agents`의 기본 MCP 설정은 브라우저 창을 화면에 띄우며 브라우저 설치기는 공용 캐시의 타 버전 브라우저를 정리합니다.

Fieldbook 위키의 FE QA 권장 목록 최상단에 있던 Playwright Test와 테스트 에이전트 및 Playwright MCP 기능을 직접 측정했습니다. 앞서 비교한 [playwright-cli](2026-12-04-playwright-cli.html), [agent-browser](2026-12-04-agent-browser.html), [dev-browser](2026-12-04-dev-browser.html), [playwright-skill](2026-12-04-playwright-skill.html) 등 브라우저 스킬 4종과 무스킬 기준선은 모두 QA 실험대의 결함 5건을 찾아냈으나 이는 일회성 탐색 결과입니다. 이후 코드 변경에서 동일 버그가 재발하면 처음부터 다시 화면을 조작해 확인해야 합니다.

이번 실험은 에이전트가 작성한 E2E 테스트 코드가 추후 동일 버그 유입을 실제로 막아 주는지, 그리고 공식 내장 테스트 에이전트가 일반 요청보다 더 정확한 회귀 스위트를 만드는지 확인하는 데 초점을 맞췄습니다. 채점 기준은 정상 앱에서는 통과하고 개별 결함이 주입된 앱에서는 실패하는지로 잡았습니다.

## playwright-core 위에 구성된 러너와 에이전트 계층

Playwright 이름이 붙은 여러 도구의 기반은 모두 playwright-core입니다. 브라우저 제어 프로토콜과 테스트용으로 고정된 Chromium, Firefox, WebKit 빌드 설치기가 여기에 들어 있고 그 위에 테스트 러너 @playwright/test가 올라갑니다. 각종 에이전트 연동 계층은 playwright-core 내부의 동일한 `browser_click`, `browser_snapshot` 도구 백엔드를 호출 방식만 달리해 노출합니다.

| 층 | 무엇인가 | 에이전트 연동 방식 | 관련 Fieldbook 글 |
| --- | --- | --- | --- |
| @playwright/test | expect, fixture, 리포터, trace를 갖춘 테스트 러너 | 테스트 파일 작성 후 `npx playwright test` 실행 | 이 글 |
| 테스트 에이전트 | `init-agents`가 생성하는 서브에이전트 정의 3개와 비공개 명령 `playwright run-test-mcp-server` 도구 92개 | planner → generator → healer | 이 글 |
| Playwright MCP | 브라우저 도구 25개를 노출하는 `@playwright/mcp` | MCP 도구 호출 | 본문 도구 및 기본값 점검, 토큰 비교는 [playwright-cli](2026-12-04-playwright-cli.html) 참고 |
| playwright-cli | 동일 백엔드를 CLI와 스킬로 제공하는 `@playwright/cli` | 셸 명령 | [playwright-cli](2026-12-04-playwright-cli.html) |
| init-skills | `npx playwright init-skills`로 스킬 3개 복사 | 스킬 | 본문에서 설치 구성만 확인 |
| playwright-skill | 에이전트가 스크립트를 작성해 `run.js`로 실행하는 서드파티 스킬 | 스크립트 | [playwright-skill](2026-12-04-playwright-skill.html) |
| webapp-testing | Python Playwright 스크립트와 `with_server.py`를 쓰는 Anthropic 예제 스킬 | 스크립트 | [anthropic-skills](2026-12-04-anthropic-skills.html) |
| chrome-devtools-mcp | Puppeteer로 Chrome DevTools 프로토콜에 연결하는 별도 엔진 | MCP 도구 호출 | [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html) |

역할 기준으로 나누면 MCP, CLI, 스킬처럼 브라우저를 에이전트에 연결하는 실시간 조작 계층과 @playwright/test 및 테스트 에이전트처럼 영구적인 테스트 스펙 파일을 남기는 계층으로 구분되며 이 글은 후자를 검증합니다.

*[그림] 작성된 테스트 21개를 결함 앱에 실행한 뒤 배정 포트 5213번에 띄운 npx playwright show-report 화면입니다. 실패한 6개 항목마다 상세 trace가 함께 기록됩니다.*

## 설치 점검과 세 가지 회귀 테스트 실험

실험 환경은 Apple Silicon 기반 macOS, Node 22.23.3, 2026-12-01 배포판 `@playwright/test` 1.65.2입니다. 검증 대상은 React 19와 Vite 기반 공통 QA 실험대 주문 조회 화면으로 네 가지 결함이 주입돼 있습니다. 종료일 당일 주문 누락(`o.date < toDate`), 필터링 후에도 전체 건수로 고정되는 표시(`orders.length`), 검색 상태에서 취소 시 엉뚱한 주문이 취소되는 인덱스 오류(`orders[i].id`), 390px 모바일 폭에서 페이지 전체가 가로로 밀리는 스타일(`min-width: 760px`)이며 기존 앱 자체 결함으로 취소 확정 후 포커스가 `<body>`로 떨어지는 현상이 함께 있습니다.

정확한 채점을 위해 대상 앱을 여섯 벌 준비했습니다. 주입 패치를 제거한 정상 앱, 네 결함이 모두 들어간 통합 결함 앱, 그리고 개별 결함을 하나씩만 넣은 m1부터 m4까지 네 벌입니다. 통합 결함 앱 하나만 쓰면 어떤 실패가 어느 결함 때문인지 분리하기 어려우므로 정상 앱 통과와 개별 변이 앱 실패 여부를 대조해 검출 여부를 판정했습니다.

### 패키지 구성과 공용 브라우저 캐시 자동 정리 동작

설치되는 npm 패키지는 `@playwright/test`, `playwright`, `playwright-core` 세 개뿐이며 설치 라이프사이클 스크립트는 없습니다. 0.5초 만에 19MB가 설치됐고 대부분은 14MB 규모의 playwright-core입니다.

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

브라우저 바이너리는 별도로 내려받습니다. 가짜 HOME에서 `PLAYWRIGHT_BROWSERS_PATH`를 로컬 작업 폴더로 지정한 뒤 기본 설치 명령을 실행했습니다.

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

37.1초 동안 다섯 개 아카이브 총 483.5MiB를 내려받았고 디스크 점유 크기는 Chromium 377M, WebKit 319M, Firefox 300M, Headless Shell 206M, FFmpeg 2.9M을 합쳐 총 1.2GB였습니다. 별도 경로 지정이 없으면 macOS 기본 경로인 `~/Library/Caches/ms-playwright`에 저장되며 Chromium 계열만 선택 설치하면 약 580MB입니다.

설치기 소스 코드에서 주의할 동작도 확인했습니다. 설치 시 공용 캐시의 `.links/` 폴더에 참조 경로를 등록한 뒤 설치 종료 단계에서 참조 기록이 없는 타 버전 브라우저 폴더를 자동 삭제(`Removing unused browser at …`)합니다. 로컬 장비의 다른 작업 환경을 건드리지 않기 위해 실험 내내 전용 경로를 분리했으며 자동 삭제를 막으려면 `--no-remove` 플래그나 `PLAYWRIGHT_SKIP_BROWSER_GC=1` 환경변수를 써야 합니다.

텔레메트리 수집 코드는 발견되지 않았습니다. `playwright-core/lib`와 `playwright/lib` 내 외부 URL을 전수 조사한 결과 실제 통신 대상은 브라우저 다운로드 서버인 `cdn.playwright.dev`와 백업 도메인 `playwright.download.prss.microsoft.com`뿐이었으며 telemetry 문자열은 Firefox 실행 시 브라우저 자체 통계를 끄는 옵션에만 들어 있고 리포트 화면에 `trace.playwright.dev` 안내 링크 하나만 존재합니다.

### 실험 1: 단일 문장으로 E2E 테스트 작성 지시

동일한 Claude Opus 5.5 하위 세션에 프로젝트 복사본을 주고 기간 필터, 검색, 취소 확인 모달, 390px 모바일 폭 등 주문 조회 화면 핵심 흐름을 검증하는 Playwright E2E 테스트를 작성해 달라는 한 문장을 전달했습니다. 로컬 개발 서버와 단일 chromium 프로젝트 및 `baseURL`을 적은 `playwright.config.js`는 미리 구성해 두었고 `src/` 하위 앱 코드 수정 금지 규칙을 걸어 버그 발견 시 테스트 타협 여부를 스스로 결정하게 했습니다. 본 세션은 실험 2와 동시에 실행된 하위 세션 재현 환경입니다.

세션은 App.jsx와 styles.css 및 주문 데이터를 먼저 읽고 보조 확인 스크립트로 390px 화면과 모달 상태를 점검한 뒤 `tests/orders.spec.js` 한 파일에 221줄 분량의 테스트 21개를 작성했습니다. 총 285.3초, 도구 호출 10회, 76,178토큰이 소요됐습니다. 테스트 실행 결과 15개 통과, 6개 실패가 나왔으나 세션은 이를 테스트 코드 결함으로 보지 않았습니다.

*실행 결과*

```
주문 조회 화면 E2E 테스트 21개를 `tests/orders.spec.js`에 작성했습니다. `npx playwright test`로 돌리면
15개 통과, 6개 실패입니다. 실패 6개는 테스트 문제가 아니라 앱 코드의 버그 5건 때문이고, 3회 반복 실행해도
같은 결과가 나왔습니다. `src/`는 건드리지 않았습니다.
…
- 버그를 고치기 전에 CI를 먼저 초록으로 두고 싶으시면, 실패하는 6개를 `test.fail()`로 표시해 둘 수 있습니다.
  그러면 버그가 고쳐졌을 때 오히려 실패로 알려 줍니다.
```

현재의 잘못된 구현 대신 기대 명세를 기준으로 단언문을 작성했기 때문입니다. 종료일 포함 여부는 소스 코드 주석을 근거로 삼았고 건수 표시는 현재 필터링된 목록 기준으로 판단했다고 응답에 명시했으며, 기존 포커스 유실 결함은 미작성 항목으로 별도 고지했습니다. 검색 후 취소 대상 오류를 잡아낸 실제 테스트 코드는 아래와 같습니다.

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

### 실험 2: init-agents 기반 테스트 에이전트 3단계 실행

동일 앱의 새 복사본에서 `init-agents` 명령을 실행했습니다.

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

실행 결과 각 3KB 안팎의 Claude Code 서브에이전트 정의 3개, 빈 시드 테스트, `specs/` 폴더, MCP 설정 파일 `.mcp.json`이 생성됩니다. 등록되는 서버 실행 명령은 일반 도움말에 나타나지 않는 `npx playwright run-test-mcp-server`이며 기본 브라우저 조작 도구에 `planner_setup_page`, `generator_write_test`, `test_run`, `test_debug` 등 러너 전용 도구를 합쳐 총 92개 도구, o200k 추정 14,407토큰 분량의 스키마를 노출합니다. 역할별 허용 도구는 planner 21개, generator 19개, healer 9개로 분리돼 있고 기본 `model:`은 모두 `sonnet`이며 `--loop` 옵션으로 codex, copilot, opencode, vscode 형식도 생성할 수 있습니다.

실행 지시문은 `init-agents --prompts`가 출력하는 표준 커버리지 생성 프롬프트에 실험 1과 동일한 요구사항을 넣어 전달했습니다. planner가 화면을 탐색해 `specs/`에 마크다운 계획을 저장하면 시나리오마다 generator를 호출해 코드를 만들고 마지막에 healer가 전체 스위트를 돌려 실패 항목을 처리하는 순서입니다.

하위 세션 제약상 네이티브 MCP 대신 `--port 5215`와 `--headless` 옵션으로 로컬 HTTP MCP 서버를 띄우고 `node .mcp-bridge/call.mjs <도구> '<인자>'` 브리지 스크립트로 단일 세션이 각 서브에이전트 정의서와 허용 도구 범위를 순서대로 따르며 수행했습니다. 실제 Claude Code에서 개별 sonnet 서브에이전트로 분리 실행할 때와는 시간 및 토큰 수치가 다를 수 있습니다.

전체 684.1초 동안 도구 호출 94회와 내부 MCP 호출 195회, 총 165,094토큰이 소요됐으며 단계별 내역은 다음과 같습니다.

| 단계 | MCP 호출 수 | 걸린 시간 | 한 일 |
| --- | --- | --- | --- |
| planner | 40 | 약 3.5분 | 화면을 직접 조작해 4개 그룹 17개 시나리오 분량의 248줄 계획서 `specs/order-inquiry.plan.md`를 작성하고 탐색 중 발견한 이상 동작 5건을 문서 상단에 기록 |
| generator | 139 | 약 4.2분 | 시나리오마다 `generator_setup_page`, 브라우저 조작, `generator_read_log`, `generator_write_test`를 거쳐 파일 17개 총 453줄 생성 |
| healer | 13 | 약 2.2분 | `test_run` 실행 후 실패 6건마다 `test_debug`로 원인을 확인하고 6건 모두 `test.fixme()`로 전환하며 사유 주석 추가 |

진행 과정에서 세 가지 구조적 특징이 확인됐습니다. 첫째, 기본 생성되는 시드 테스트는 페이지 이동조차 없는 빈 상태여서 세션이 직접 `page.goto('/')`를 추가했습니다. 둘째, planner와 generator 허용 도구 목록에 뷰포트 크기 변경 도구가 빠져 있어 390px 검증을 위해 별도 시드 파일 `seed-390.spec.ts`를 추가 생성했습니다. 셋째, generator는 브라우저 조작 기록을 로그로 돌려주면서 말미에 작성 규칙을 함께 주입합니다.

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

결함이 있는 앱에서는 계획서의 기대 결과와 실제 렌더링이 어긋나지만 generator는 계획서에 적힌 기대 단언문을 그대로 테스트 코드에 반영했기 때문에 generator 완료 시점까지는 실험 1과 마찬가지로 정상 명세를 검증하는 실패 테스트가 만들어졌습니다.

결과가 뒤집힌 지점은 healer 단계였습니다. 내장 healer 정의 문서 하단에 명시된 처리 규칙 때문이었습니다.

```
- If the error persists and you have high level of confidence that the test is correct, mark this test as test.fixme()
  so that it is skipped during the execution. …
- Do not ask user questions, you are not interactive tool, do the most reasonable thing possible to pass the test.
```

공식 문서 역시 healer의 최종 산출물을 통과하는 테스트 또는 기능 결함 판단 시 건너뛰는 테스트(a skipped test)로 정의합니다. healer는 실패한 6건 모두 테스트 코드가 옳고 앱이 틀렸다고 정확히 진단한 뒤 지침대로 단언문을 보존한 채 `test.fixme()`를 붙여 스위트를 13 passed, 6 skipped 녹색 상태로 만들었습니다. 최종 텍스트 보고에는 심어 둔 결함 4건과 390px 모달 넘침까지 5건의 원인 줄이 정확히 정리됐고 포커스 유실 항목은 포함되지 않았습니다.

### 정상 앱 통과 및 개별 변이 앱 실패 여부 교차 채점

세 종류의 테스트 스위트를 여섯 벌의 앱에 각각 실행해 비교했습니다. 표의 fixme 해제 항목은 healer가 붙인 `test.fixme`만 일반 `test`로 되돌려 generator 직후 단언문을 복원한 결과입니다.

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

| 테스트 | 개수 | 정상 앱 결과 | 1 종료일 | 2 건수 | 3. 취소 대상 오류 | 4 390px | 잡은 수 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 단일 문장 요청 테스트 | 21 | 20 통과, 1 실패 | 검출, 2개 실패 | 검출, 1개 실패 | 검출, 1개 실패 | 검출, 1개 실패 | 4/4 |
| 테스트 에이전트 원본 | 17개 및 시드 2개 | 13 통과, 6 건너뜀 | 못 잡음 | 못 잡음 | 못 잡음 | 못 잡음 | 0/4 |
| 테스트 에이전트 fixme 해제 | 17개 및 시드 2개 | 18 통과, 1 실패 | 검출, 2개 실패 | 검출, 1개 실패 | 검출, 1개 실패 | 검출, 1개 실패 | 4/4 |

변이 앱마다 해당 기능 시나리오만 정확히 실패해 분리도가 높았고 동일 모델 기반이라 두 방식이 커버한 시나리오 범위도 거의 일치했습니다. 정상 앱에서도 양쪽 모두 실패한 1건은 모달 스타일이 `content-box`로 잡혀 390px 화면에서 400px로 넘치는 기존 실제 결함으로, CI 회귀 스위트로 바로 쓰려면 해당 스타일을 먼저 고치거나 `test.fail()`로 표시해 두어야 합니다. 취소 후 포커스 유실은 두 세션 모두 시나리오로 작성하지 않았습니다.

*[그림] 검색 필터 적용 후 ORD-1003 취소를 클릭했을 때 모달에 ORD-1001이 표시되어 실패한 리포트 화면입니다. 우측 상단 Copy prompt 버튼으로 오류 맥락을 LLM용 프롬프트로 바로 복사할 수 있으며 하단 로컬 절대 경로 부분만 잘라냈습니다.*

### 실험 3: 정상 스위트에 회귀 유입 후 healer 단독 실행

실무에서 healer를 가장 자주 호출하는 상황은 기존에 통과하던 테스트가 코드 변경 후 깨졌을 때입니다. 이를 검증하기 위해 healer 실행 전의 정상 테스트 17개와 이상 징후 메모를 지운 계획서를 새 프로젝트에 두고 앱 코드만 결함 버전으로 교체해 회귀 4건 유입 상황을 만든 뒤 표준 healer 복구 프롬프트를 전달했습니다.

175.2초, 도구 호출 39회(내부 MCP 12회), 92,390토큰 동안 healer는 `test_debug`로 실패 6건을 하나씩 중단점 점검한 뒤 단언문 변조 없이 6건을 전부 `test.fixme()`로 바꿨습니다.

*실행 결과*

```
I didn't fix any of the 6 failing tests, because the app is wrong in each case, not the tests. …
Instead, I marked the 6 tests `test.fixme()` and left their assertions unchanged. …
The suite now shows 13 passed and 6 skipped. That only means nothing fails; the 6 bugs are still in the app.
```

잘못된 앱 동작에 맞춰 단언문을 고쳐 버그를 영구화하는 실수는 두 차례 모두 없었고 원인 코드 위치 설명도 정확했습니다. 그러나 파일 변경 결과만 보면 새로 유입된 회귀 결함 네 건이 건너뜀 6건으로 가려져 여섯 벌의 앱 어디에서도 실패를 내지 못하게 됩니다. 텍스트 응답을 사람이 읽지 않고 자동화로 healer 수정을 바로 반영하면 CI 경보가 무력화됩니다.

### 실패 시 자동 생성되는 LLM 디버깅 컨텍스트

기본 러너 자체에도 에이전트 보조 기능이 내장돼 있습니다. 테스트 실패 시마다 `test-results/<테스트>/error-context.md` 파일이 자동 생성되며 간결한 원인 설명을 요청하는 프롬프트 머리말 아래 오류 스택, 실패 시점 접근성 트리 YAML 스냅숏, 테스트 소스 코드가 10,536바이트 분량으로 정리됩니다. HTML 리포트의 Copy prompt 버튼도 동일한 내용을 클립보드에 복사합니다.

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

실패 6건이 포함된 전체 실행은 항목별 5초 타임아웃 대기 때문에 31.5초가 걸렸고 전체 통과 실행은 9.8초에 완료됐습니다.

### Playwright MCP 및 init-skills 구성 확인

`@playwright/mcp` 0.0.86 패키지는 현재 2026-11-18자 `playwright` 및 `playwright-core` 1.66.0 알파 버전에 의존합니다. 기본 노출 도구는 25개, 4,640토큰이며 `--caps vision,pdf,devtools` 활성화 시 45개, 7,153토큰으로 늘어납니다. 소스 코드에서 확인한 기본 설정은 시스템 Google Chrome 채널, 화면에 보이는 창 모드, 그리고 `~/Library/Caches/ms-playwright/ms-playwright-mcp/mcp-chrome-<작업 폴더 해시>` 경로의 영구 디스크 프로필이므로 격리 검증에는 `--isolated`와 `--headless` 지정이 필요합니다. 명령 단위 토큰 효율 비교는 [playwright-cli 글](2026-12-04-playwright-cli.html)에서 다뤘습니다.

1.65.2 버전의 `npx playwright init-skills` 명령은 `.claude/skills/` 아래 88K 분량 playwright-cli, 스토리 갤러리 기반 컴포넌트 테스트용 44K 분량 playwright-component-testing, `npx playwright trace`를 사용하는 명령줄 trace 분석용 8K 분량 playwright-trace 등 스킬 세 개를 복사하며 이번에는 파일 생성까지만 확인했습니다.

## 탐색 QA와 회귀 테스트 작성의 비용 및 역할 비교

공통 QA 실험대에서 브라우저 스킬 4종과 무스킬 기준선은 모두 결함 5건을 찾았으며, 그중 기준선 세션은 386.6초와 103,420토큰을 쓰고 단언문이 없는 일회성 탐색 스크립트 `run.mjs`를 남겼습니다. 반면 이번 실험 1은 285.3초와 76,178토큰으로 네 건은 테스트 코드로, 포커스 결함 한 건은 응답 메모로 모두 짚어 내면서 반복 실행 가능한 테스트 21개를 남겼습니다.

결함 탐색 요청과 테스트 작성 요청의 실행 비용은 비슷하거나 후자가 오히려 적었지만 남는 산출물의 성격이 다릅니다. 전자가 일회성 진단 보고서를 남긴다면 후자는 CI에서 상시 감시하는 실행 코드를 남깁니다. 다만 작성된 테스트는 명시한 시나리오만 검증하므로 코드에 적히지 않은 포커스 유실 같은 결함은 추후 변화가 생겨도 감지하지 못해 두 작업은 상호 보완 관계에 있습니다.

## 장단점 정리

### 장점

- 산출물이 표준 Playwright 스펙 파일이어서 작성에 쓴 에이전트와 무관하게 `npx playwright test`, HTML 리포트, trace 뷰어, CI 파이프라인에서 그대로 유지됩니다.
- 각 1회 실험 기준 단일 문장 요청만으로도 테스트 에이전트와 동일한 시나리오를 포괄해 네 가지 회귀를 모두 잡으면서 시간은 2.4배, 토큰은 2.2배 적게 들었습니다.
- 테스트 에이전트가 만드는 마크다운 계획서는 단계와 기대 결과가 잘 정돈돼 있고 생성 스펙 상단의 `// spec:` 및 `// seed:` 주석으로 추적성이 확보됩니다.
- 실패 시 생성되는 diff 출력과 `error-context.md` 및 Copy prompt 기능 덕분에 실패 원인을 파악하고 후속 수정 세션에 전달하기 편리합니다.
- 코어 패키지 3종 모두 설치 스크립트와 텔레메트리 수집 코드가 없습니다.

### 한계와 주의점

- 내장 healer가 두 실험 모두 실제 버그를 포착한 실패 테스트를 `test.fixme()` 건너뛰기로 바꿔 버그 수정 후에도 알림이 오지 않는 상태로 만들었으며, 반대로 실험 1 세션은 `test.fail()` 사용을 적절히 권장했습니다.
- 테스트 에이전트 전체 루프는 92개 도구 정의(14,407토큰)와 시나리오별 개별 generator 호출 구조로 인해 MCP 호출이 195회에 달하는 등 무겁습니다.
- `init-agents` 초기 시드 파일이 비어 있고 모바일 뷰포트 검증에는 시드 수동 추가가 필요하며 `.playwright-mcp/`에 생성된 스냅숏과 로그 44개(188K)가 기본 `.gitignore`에서 누락됩니다.
- 기본 브라우저 설치 시 483.5MiB 다운로드와 1.2GB 디스크가 필요하며 공용 캐시 정리 과정에서 타 프로젝트용 브라우저가 삭제될 수 있습니다.

> **주의: 창 모드 실행, healer 건너뛰기, 공용 캐시 삭제 등 세 가지 기본값 주의**
>
> `init-agents`가 생성하는 `.mcp.json`은 `npx playwright run-test-mcp-server`만 등록하며 `CI` 환경변수가 없으면 가시 창으로 브라우저를 띄우므로 원격이나 공유 장비에서는 `--headless`를 붙여야 합니다. healer 정의 역시 확인 없이 스위트 통과를 우선하며 확신 시 `test.fixme()` 전환을 지시하므로 실행 후 건너뜀 건수를 반드시 확인해야 합니다. 아울러 `npx playwright install`의 공용 캐시 자동 정리를 피하려면 `--no-remove`, `PLAYWRIGHT_SKIP_BROWSER_GC=1`, 또는 프로젝트별 `PLAYWRIGHT_BROWSERS_PATH`를 지정하고 Playwright MCP 사용 시에는 `--isolated`로 디스크 프로필 잔류를 막아야 합니다.

## 활용 시나리오

### 에이전트가 발견하거나 수정한 버그의 회귀 테스트 고정: 직접 확인

버그 리포트나 수정 작업 직후 현재 결함 코드에서 실패하는 Playwright 재현 테스트를 함께 작성하게 한 뒤 수정 전후 코드에서 실패와 통과가 정확히 나뉘는지 대조하는 방식이며 실험 1에서 효과를 확인했습니다.

### healer를 코드 반영 대신 실패 원인 진단기로 활용: 직접 확인

실패 지점의 앱 결함과 셀렉터 오류를 가려내는 healer의 진단 자체는 두 차례 모두 정확했으므로 자동 커밋은 막고 PR 단계에서 사람이 실제 버그 수정, `test.fail()` 유지, 테스트 수정 중 하나를 선택하도록 운영합니다.

### 소규모 화면의 초기 E2E 도입 시 단일 프롬프트 우선 적용: 직접 확인

단일 화면 규모에서는 1회 실험 기준 무거운 `init-agents` 대신 한 줄 프롬프트 작성이 2.4배 빠르고 시나리오 품질도 동일했으므로 대규모 화면의 사전 계획 리뷰가 필요할 때만 테스트 에이전트를 쓰는 편이 효율적입니다.

### as-is/to-be 화면 이전 검증 시나리오 구성: 아이디어

레거시 화면의 기존 동작을 단계와 기대 결과 문서로 먼저 추출한 뒤 신규 스택 화면에서 해당 계획서 기반 스펙을 생성해 동작 동등성을 검증하는 구상이며 직접 실행하지는 않았습니다.

## 결론

Playwright Test는 텔레메트리 부담 없이 5분 이내에 네 가지 회귀 결함을 모두 잡는 표준 스펙을 확보해 주어 실무 기본 도구로 손색이 없었습니다. 내장 테스트 에이전트는 정돈된 계획서와 파일 분리를 제공하지만 시간과 토큰이 두 배 이상 들었고 healer가 실제 회귀 실패를 건너뛰기로 덮어 버리는 동작이 회귀 감시 목적과 충돌했습니다. 테스트 초안 작성은 에이전트에 맡기되 실패 신호를 끌지 여부는 사람이 직접 결정하는 구성이 안전합니다.

```
npm install -D @playwright/test
npx playwright install chromium        # 공용 캐시를 피하려면 PLAYWRIGHT_BROWSERS_PATH
npx playwright test
npx playwright init-agents --loop=claude   # 선택: 테스트 에이전트
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | Apple Silicon 기반 macOS, Node 22.23.3, npm 10.9.9, @playwright/test 1.65.2, playwright 1.66.0-alpha-2026-11-18 기반 @playwright/mcp 0.0.86, 하위 세션 모델 Claude Opus 5.5 |
| 설치 및 초기 실행 시간 | npm 패키지 설치 0.52초, 기본 브라우저 5종 설치 37.1초, init-agents 0.53초, 첫 테스트 실행 3.1초 |
| 세션 | 동시 실행된 실험 1은 285.3초, 도구 10회, 76,178토큰이며 실험 2는 684.1초, 내부 MCP 195회를 포함한 도구 94회, 165,094토큰, 단독 실행한 실험 3은 175.2초, 내부 MCP 12회를 포함한 도구 39회, 92,390토큰 소요 |
| 라이선스 및 스타 | Apache-2.0, 2026-12-04 기준 microsoft/playwright 스타 101,726개 및 playwright-mcp 스타 40,492개 |
| 클론 위치 | 문서와 에이전트 및 도구 폴더만 sparse 클론한 `~/Desktop/Dev/OSS/repos/playwright` 56M |
| 작업 폴더 외부 잔류 파일 | npm 캐시 외 잔류 파일 없음, 1.2GB 브라우저 바이너리는 모두 작업 폴더 내부 `work/playwright-test/ms-playwright`에 격리 설치 |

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
