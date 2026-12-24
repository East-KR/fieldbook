---
name: 2026-12-01-chrome-devtools-mcp
description: "원문 글: chrome-devtools-mcp로 망가진 화면 진단하기. Chrome DevTools 팀이 공개한 MCP 서버로 코딩 에이전트가 Chrome을 띄워 콘솔, 네트워크, 성능 트레이스를 텍스트로 읽어 가게 합니다."
metadata:
  type: "article"
  title: "chrome-devtools-mcp로 망가진 화면 진단하기"
  date: "2026-12-01"
  repo: "ChromeDevTools/chrome-devtools-mcp"
  tags: ["AI×FE", "MCP", "Chrome DevTools"]
  reading_minutes: 18
  byline: "github.com/ChromeDevTools/chrome-devtools-mcp 읽는 데 18분 npm 1.14.0, 클론 b4a7e6b"
  human_page: "../../site/2026-12-01-chrome-devtools-mcp.html"
---

# chrome-devtools-mcp로 망가진 화면 진단하기

Chrome DevTools 팀이 공개한 MCP 서버로 코딩 에이전트가 Chrome을 띄워 콘솔, 네트워크, 성능 트레이스를 텍스트로 읽어 가게 합니다.

## 요약

Chrome DevTools 팀이 공개한 공식 MCP 서버로 코딩 에이전트가 Chrome을 띄워 콘솔 오류, 네트워크 응답, 성능 트레이스를 텍스트로 조회합니다.

**판정: 격리 및 통계 차단 플래그 설정 후 도입 권장** 프런트엔드 런타임 버그 추적과 이관 화면 대조에 즉시 활용할 수 있습니다. 심어 둔 404, 500, TypeError, 렌더 차단 리소스를 정확히 짚어냈으며 창 표시와 사용 통계, CrUX 전송이 기본 켜져 있으므로 등록 시 플래그로 잠가야 합니다.

### 도구 응답만으로 결함 원인을 좁혀 간 순서

1. **페이지 접속**: `navigate_page` 응답 끝에 로드 중 발생한 404, 500, TypeError가 자동 첨부됩니다.
2. **예외 스택 확인**: 콘솔 오류 단건을 열어 `renderRows ((index):56:28)` 줄과 열 위치를 특정합니다.
3. **실패 본문 열람**: `/api/orders` 500 응답의 `{"error":"DB connection timeout"}` 본문을 확인합니다.
4. **성능 트레이스 수집**: 새로고침 트레이스로 LCP 지연과 렌더 차단 `/slow.js`를 찾아냅니다.

### 브라우저 런타임 오류와 네트워크 응답을 에이전트에 마크다운으로 전달합니다

코딩 에이전트에 화면 버그를 맡기면 코드는 읽어도 브라우저 콘솔 예외나 실패한 API 응답 본문을 직접 열람하지 못해 원인을 짐작하게 됩니다.

chrome-devtools-mcp는 Puppeteer로 Chrome을 띄우고 DevTools 프로토콜로 연결해 콘솔, 네트워크, 접근성 스냅샷, 성능 트레이스를 텍스트 도구로 노출합니다.

1. **코딩 에이전트**: Claude Code, Cursor, Codex 등 MCP 클라이언트가 진단 도구를 호출합니다.
2. **MCP 서버**: 기본 33개 도구를 노출하고 수집 데이터를 마크다운으로 변환합니다.
3. **headless Chrome**: Puppeteer와 DevTools 프로토콜로 실제 페이지를 실행합니다.

### 다섯 가지 결함을 심은 로컬 주문 화면에 격리 플래그로 연결했습니다

검출 정확도를 확인하기 위해 로컬 서버에 결함 다섯 가지를 심은 주문 관리 화면을 띄우고 소규모 MCP 클라이언트 스크립트로 도구를 호출했습니다.

전역 에이전트 설정은 건드리지 않았고 `--headless`, `--isolated`, `--no-usage-statistics`, `--no-performance-crux` 플래그를 모두 지정해 실행했습니다.

*[그림] 진단 대상 데모 화면입니다. 오류 배너 한 줄과 불러오는 중… 상태에서 멈춘 표만 표시됩니다.*

- 1.8초 지연되는 렌더 차단 스크립트 `/slow.js`
- 404 배너 이미지와 500을 반환하는 `/api/orders`
- 실패 응답을 그대로 `items.map`으로 호출해 나는 TypeError
- 2.2초 지연 `/api/summary`와 450ms 메인 스레드 동기 루프

npm 배포본 1.14.0은 기본 옵션에서 33개 도구를 노출하며 컨텍스트 절약이 필요할 때는 3개 도구만 남기는 `--slim` 모드도 지원합니다.

### 접속 즉시 에러 목록이 따라오고 500 본문에서 TypeError까지 인과가 이어집니다

`navigate_page` 응답 끝에 별도 요청 없이도 로드 중 발생한 404, 500, TypeError 요약이 함께 반환되어 이상 징후를 첫 호출에서 감지합니다.

이어서 콘솔 스택과 실패 요청 본문을 열람하자 `/api/orders` 500 응답에 `items` 배열이 없어 `renderRows` 56번째 줄에서 TypeError가 발생한 인과가 도구 응답만으로 완결되었습니다.

1. **`/api/orders` 500 응답**: 응답 본문에서 `DB connection timeout`을 확인합니다.
2. **`data.items` 누락**: 에러 JSON이라 `items` 필드가 undefined가 됩니다.
3. **`renderRows` TypeError**: 56번째 줄 `map` 호출 지점의 스택 위치가 특정됩니다.

`take_snapshot`으로 멈춘 표와 오류 배너 텍스트도 이미지 없이 읽을 수 있었으나, 네트워크 목록에 소요 시간 필드가 없어 2.2초 걸린 `/api/summary` 지연은 드러나지 않았습니다.

### 성능 트레이스가 렌더 차단 스크립트를 지목했으나 메인 스레드 루프는 놓쳤습니다

`performance_start_trace`로 7.6초간 수집한 새로고침 트레이스에서 LCP 2,302ms와 RenderBlocking 등 6개 인사이트가 요약되었습니다.

상세 분석이 `/slow.js` 1,803ms 차단을 정확히 지목했으나 예상 절감치는 137ms로 작게 계산되었고, 입력 없는 로드 트레이스라 450ms 동기 루프는 별도 항목으로 잡히지 않았습니다.

- 2,302 ms: 측정된 LCP, 그중 Render delay 2,300ms, 1회
- 1,803 대 137 ms: `/slow.js` 실제 차단 시간 대 예상 절감치, 1회
- 122 줄: 트레이스 응답 길이, 형식 안내문 56줄 포함, 1회
- 9 초: as-is와 to-be 두 탭 동시 비교 소요 시간, 1회

### 두 탭에 as-is와 to-be를 띄워 누락된 버튼과 컬럼, 런타임 오류를 대조했습니다

레거시 화면과 신규 화면을 1번과 2번 탭에 각각 열고 `evaluate_script`로 버튼, 컬럼, 행 수를 수집해 콘솔 에러 및 실패 요청과 함께 비교했습니다.

*[그림] as-is 화면 캡처입니다. 버튼 3개, 컬럼 5개, 데이터 3건이 정상 표시됩니다.*

*[그림] to-be 화면 캡처입니다. 버튼 1개, 컬럼 4개, 데이터 0건이며 두 파일 모두 take\_screenshot으로 저장했습니다.*

누락된 버튼 2개와 컬럼 1개, 콘솔 에러 4건, 실패 요청 2건을 9초 만에 추출했습니다. 정형 시나리오 반복은 Playwright가 빠르고, 이 도구는 차이 발견 직후 원인을 파고들 때 유용합니다.

### MCP 서버 기본값은 창이 뜨고 통계를 보내므로 격리 플래그 지정이 필수입니다

플래그 없이 실행하면 브라우저 창이 화면에 열리고 프로필이 캐시 폴더에 남으며 Google 사용 통계와 CrUX URL 전송이 활성화됩니다.

반면 동봉된 `chrome-devtools` CLI는 headless와 isolated가 기본값이며 5.7초 만에 동일 진단을 수행해 배포 전 셸 스모크 체크에 쓰기 좋습니다.

**플래그 미지정 시, MCP 기본값**

- 화면에 가시적 Chrome 창 실행
- `~/.cache/chrome-devtools-mcp/chrome-profile` 영구 유지
- 사용 통계 수집 및 CrUX URL 외부 전송 활성

**이번 검증에 적용한 격리 설정**

- `--headless`로 백그라운드 구동
- `--isolated`로 종료 시 지워지는 임시 프로필 사용
- `--no-usage-statistics` 및 `--no-performance-crux` 지정

### 검증 결과

**된 것**

- 페이지 접속 응답에 초기 콘솔 에러가 자동 첨부되어 즉시 감지됨
- 500 응답 본문부터 TypeError 발생 코드 줄까지 텍스트로 추적됨
- as-is와 to-be 탭 비교로 누락 요소와 실패 요청을 한 번에 수집함

**안 된 것과 아쉬운 점**

- 네트워크 목록에 소요 시간이 없어 2.2초 지연 API가 드러나지 않음
- 초기 로드 트레이스에서 450ms 메인 스레드 동기 루프를 놓침
- 기본 도구 33개 정의와 122줄 트레이스 안내문이 컨텍스트를 점유함

### 적합한 상황

**적합한 경우**

- 프런트엔드 런타임 버그 원인 추적을 에이전트에 맡길 때
- 화면 이관 후 차이점의 네트워크 및 콘솔 원인을 파고들 때

**맞지 않는 경우**

- 고정된 회귀 시나리오만 빠르게 반복 실행할 때, Playwright 권장
- 상태 코드 200인 느린 API나 짧은 메인 스레드 루프를 찾을 때

### 활용 시나리오

- **이관 전후 화면의 요소 누락과 런타임 오류를 대조할 때** [직접 확인]: 두 화면을 같은 브라우저 탭에 띄워 빠진 버튼과 컬럼, 500 오류, TypeError를 한 번에 수집했습니다. 로그인 세션 화면은 별도 확인이 필요합니다.
- **에이전트에 프런트엔드 버그 원인 추적을 맡길 때** [일부 확인]: 클라이언트 스크립트로 500 응답 본문부터 `renderRows` 예외 줄 특정까지 검증했으며 수정 후 재확인 루프는 아이디어 단계입니다.
- **초기 로딩의 LCP 지연과 렌더 차단 리소스를 찾을 때** [직접 확인]: 트레이스 1회로 LCP와 차단 스크립트를 잡아냈으며 `emulate` 기반 저속 환경 측정은 아이디어 단계입니다.
- **이관 화면의 스타일 덮어쓰기와 CSS 충돌을 추적할 때** [아이디어]: `get_css_styles`로 요소의 계산된 스타일과 매칭 규칙을 조회하는 구상이며 이번 검증에서는 호출하지 않았습니다.
- **배포 전 주요 화면의 콘솔과 실패 요청을 스모크 체크할 때** [일부 확인]: 내장 CLI로 접속과 실패 요청 수집, 캡처를 단일 스크립트로 실행했으며 CI 파이프라인 결합은 아이디어 단계입니다.

### 설치 전 확인 사항

- [높음] 쿠키와 화면 데이터가 MCP 클라이언트로 전달되고 `evaluate_script`가 임의 JS를 실행하므로 사내 화면에서는 `--no-javascript-evaluation`과 `--allowedUrlPattern` 제한을 권합니다.
- [중간] 기본값에서 Google 사용 통계와 CrUX API URL 전송이 켜져 있으므로 `--no-usage-statistics`와 `--no-performance-crux`로 꺼야 합니다.
- [중간] 플래그 미지정 시 Chrome 창이 열리고 프로필이 `~/.cache/chrome-devtools-mcp/chrome-profile`에 남으므로 `--headless --isolated`를 붙입니다.

### 시작 명령

공식 문서 등록 명령에 검증한 격리 및 전송 차단 플래그를 추가한 구성입니다.

```
claude mcp add chrome-devtools --scope project -- \
  npx -y chrome-devtools-mcp@latest --headless --isolated \
  --no-usage-statistics --no-performance-crux
```

## 세 줄 요약

- Chrome DevTools 팀의 공식 MCP 서버이며 에이전트가 headless Chrome을 구동해 콘솔, 네트워크, 성능 트레이스를 마크다운 텍스트로 조회합니다. 별도 API 키는 필요하지 않습니다.
- 데모 화면에 심어 둔 404 및 500 응답, TypeError, 렌더 차단 스크립트는 도구 호출 몇 번으로 모두 찾아냈으나 2.2초 지연 API와 450ms 메인 스레드 루프는 놓쳤습니다. 브라우저 창 표시와 사용 통계 및 CrUX 전송이 기본 활성화되어 있어 플래그로 끄고 써야 합니다.
- 프런트엔드 런타임 버그 원인 추적이나 현대화 화면의 as-is와 to-be 상태 대조를 에이전트에 맡기려는 FE 개발자에게 적합합니다.

코딩 에이전트에 화면 버그 수정을 맡기면 소스 코드는 읽어도 실제 브라우저 콘솔 에러나 실패한 네트워크 응답을 직접 보지 못해 추정에 의존하게 됩니다.

chrome-devtools-mcp는 에이전트가 Chrome을 직접 띄워 DevTools의 진단 데이터를 텍스트로 가져가게 하는 공식 MCP 서버입니다. 레거시 화면 현대화 과정에서 as-is와 to-be 화면 차이를 검증하는 용도로도 쓸 수 있는지 함께 확인했습니다.

결함을 의도적으로 심은 로컬 주문 관리 화면을 띄우고 에이전트의 도구 호출 순서를 소규모 MCP 클라이언트 스크립트로 재현했습니다. 로컬 에이전트 전역 설정은 건드리지 않았으며 등록 명령은 마지막 절에 정리했습니다.

## Puppeteer와 DevTools 프로토콜 결과를 마크다운으로 반환하는 구조

Claude Code, Cursor, Codex 같은 MCP 클라이언트와 Chrome 사이를 중계합니다. Puppeteer로 Chrome을 띄우고 DevTools 프로토콜로 연결해 페이지 이동, 클릭과 입력, 스크린샷, 접근성 트리 스냅샷, 콘솔, 네트워크, 성능 트레이스를 개별 도구로 노출합니다.

반환값은 에이전트가 파싱하기 쉬운 마크다운 텍스트입니다. 콘솔 오류는 `msgid=4 [error] ...`, 네트워크 요청은 `reqid=5 GET ... [500]` 형태로 요약되며 성능 트레이스는 RenderBlocking, LCPBreakdown 같은 DevTools Insights 항목을 텍스트로 정리해 줍니다. 동일 npm 패키지에 셸 단독 실행용 `chrome-devtools` CLI도 포함되어 있습니다.

*[그림] 진단 대상 데모 화면입니다. 화면상에는 오류 배너 한 줄과 불러오는 중… 상태에서 멈춘 표만 보이며 Playwright로 별도 캡처했습니다.*

## 결함 주입 데모와 MCP 클라이언트를 이용한 진단 검증

Apple M5 Pro 맥의 Node 22.23.3과 기존 설치된 Chrome 158을 headless 모드로 연결했습니다. 최소 요구 환경은 Node 20.19+ 또는 22.12+와 Chrome이며 API 키는 불필요합니다. MCP SDK 기반 클라이언트 `client/demo-client.mjs`로 도구를 호출했고 출력 로그의 긴 경로는 `…`로 생략했습니다.

### 설치 스크립트 없는 단일 번들 패키지의 로컬 설치

전역 설치 없이 작업 폴더 내부 `client`에만 설치했습니다. 배포본에 자체 의존성이 번들링되어 있고 설치 스크립트도 없어 함께 설치된 96개 패키지는 대부분 클라이언트용 MCP SDK 몫이었습니다.

```
npm install --ignore-scripts --no-audit --no-fund \
  chrome-devtools-mcp@1.14.0 @modelcontextprotocol/sdk
```

*실행 결과*

```
added 96 packages in 709ms
npm install --ignore-scripts --no-audit --no-fund chrome-devtools-mcp@1.14.0   0.76s user 0.99s system 230% cpu 0.763 total
cdm-demo-client@ …/_work/chrome-devtools-mcp/client
├── @modelcontextprotocol/sdk@1.32.2
└── chrome-devtools-mcp@1.14.0
```

설치는 1초 미만에 끝났습니다. 저장소 소스를 직접 빌드하려면 GN과 ninja, `npm run sync` 기반 devtools-frontend 동기화가 필요하므로 npm 배포본 1.14.0을 사용했습니다.

### 5가지 런타임 및 성능 결함을 심은 데모 페이지 구성

검출 범위를 정확히 가리기 위해 로컬 5410 포트에 주문 관리 화면을 띄우고 다섯 가지 문제를 미리 심었습니다.

- 1.8초 지연되는 렌더 차단 스크립트 `/slow.js`
- 404가 발생하는 배너 이미지와 500 오류를 반환하는 `/api/orders`
- 실패 응답 객체를 그대로 `items.map`으로 순회해 발생하는 TypeError
- 2.2초 걸리는 `/api/summary` 응답과 450ms 동안 메인 스레드를 점유하는 동기 루프

```
node demo/server.mjs
```

*실행 결과*

```
demo server on http://localhost:5410 (pid 97837)
```

브라우저 화면에는 오류 배너만 표시되며 아래부터는 오직 MCP 도구 응답만으로 원인을 추적한 결과입니다.

### 격리 플래그를 적용한 서버 기동과 기본 33개 도구 목록

stdio로 서버를 띄우며 MCP roots로 작업 폴더를 전달하고 창 표시를 막는 `--headless`, 일회성 임시 프로필을 쓰는 `--isolated`, 사용 통계 및 CrUX 비활성 플래그를 모두 붙였습니다.

```
const transport = new StdioClientTransport({
  command: 'npx',
  args: ['chrome-devtools-mcp',
    '--headless=true', '--isolated=true',
    '--viewport=1280x800',
    '--no-usage-statistics', '--no-performance-crux'],
});
client.setRequestHandler(ListRootsRequestSchema, async () => ({
  roots: [{uri: pathToFileURL(WORK).href, name: 'work'}],
}));
await client.connect(transport);
const {tools} = await client.listTools();
```

*실행 결과*

```
server: chrome_devtools 1.14.0
tools: 33

click                        Clicks on the provided element
close_page                   Closes the page by its index. The last open page cannot be closed.
drag                         Drag an element onto another element
emulate                      Emulates various features on the target page. Each call replaces all emulation settin…
evaluate_script              Evaluate JavaScript inside the target page. The source can be provided inline or load…
fill                         Type text into an input, text area or select an option from a <select> element.
fill_form                    Fill out multiple form elements (inputs, selects, checkboxes, radios) at once. ALWAYS…
get_console_message          Gets a console message by its ID. You can get all messages by calling list_console_me…
get_css_styles               Retrieve computed styles, matched CSS rules, inline styles (element.style), inherited…
get_network_request          Gets a network request by an optional reqid, if omitted returns the currently selecte…
handle_dialog                If a browser dialog was opened, use this command to handle it
hover                        Hover over the provided element
lighthouse_audit             Get Lighthouse scores, failing audits, and the DOM nodes they flag for accessibility,…
list_console_messages        List all console messages for the target page since the last navigation.
list_network_requests        Lists the most recent requests for the target page since the last navigation.
list_pages                   Get a list of pages open in the browser.
navigate_page                Go to a URL, or back, forward, or reload. Use project URL if not specified otherwise.
new_page                     Open a new tab and load a URL. Use project URL if not specified otherwise.
performance_analyze_insight  Provides more detailed information on a specific Performance Insight of an insight se…
performance_start_trace      Start a performance trace on the target webpage. Use to find frontend performance iss…
performance_stop_trace       Stop the active performance trace recording on the target webpage.
press_key                    Press a key or key combination. Use this when other input methods like fill() cannot …
resize_page                  Requests the specified page dimensions. Chrome may enforce a minimum window size, so …
screencast_start             Starts recording a screencast (video) of the target page.
screencast_stop              Stops the active screencast recording on the target page.
select_page                  Select a page as a context for future tool calls.
set_logpoints                Set the complete set of logpoints of the selected page: logpoints not in the list are…
take_heapsnapshot            Capture a heap snapshot of the target page. Use to analyze the memory distribution of…
take_screenshot              Take a screenshot of the page or element.
take_snapshot                Take a text snapshot of the target page based on the a11y tree. The snapshot lists pa…
type_text                    Type text using keyboard into a previously focused input
upload_file                  Upload a file through a provided element.
wait_for                     Wait for the specified text to appear on the selected page. By default, hidden text i…
```

서버 식별자는 chrome\_devtools 1.14.0이며 기본 옵션에서 33개 도구가 노출되었습니다. 문서상 전체 도구는 60개가 넘지만 힙 스냅샷, 확장 프로그램, PWA, 네트워크 목, WebAuthn 도구는 개별 플래그를 켜야 활성화됩니다.

### navigate\_page 응답에 자동으로 첨부되는 초기 콘솔 오류

첫 도구 호출 시점에 브라우저가 기동됩니다. `list_pages`로 페이지 ID 1을 확인한 뒤 `navigate_page`로 데모 주소에 접속하고 요약 카드 숫자 128이 나타날 때까지 `wait_for`를 실행했습니다.

```
callTool list_pages {}
callTool navigate_page {pageId: 1, type: 'url',
  url: 'http://localhost:5410/'}
callTool wait_for {pageId: 1, text: ['128']}
```

*실행 결과*

```
→ callTool list_pages {}  (455 ms)

## Pages
1: about:blank [selected]

→ callTool navigate_page {"pageId":1,"type":"url","url":"http://localhost:5410/","timeout":20000}  (2387 ms)

Successfully navigated to http://localhost:5410/.
## Pages
1: 주문 관리 (to-be) (http://localhost:5410/) [selected]
## Console errors during this call
msgid=1 [error] Failed to load resource: the server responded with a status of 404 (Not Found) (0 args)
msgid=2 [error] Failed to load resource: the server responded with a status of 500 (Internal Server Error) (0 args)
msgid=3 [error] [orders] 주문 목록 API 실패: 500 Internal Server Error (3 args)
msgid=4 [error] Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map') (0 args)

→ callTool wait_for {"pageId":1,"text":["128"],"timeout":10000}  (1639 ms)

Element matching one of ["128"] found.
## Latest page snapshot
…
```

`navigate_page` 응답 말미에 Console errors during this call 항목이 자동으로 붙어 별도 조회 없이도 로드 중 발생한 404, 500, TypeError 세 건이 즉시 드러났습니다. 호출 소요 시간은 2.4초였습니다.

### 스크린샷 저장 경로 제약과 uid 기반 접근성 스냅샷

`take_screenshot`에 `filePath`를 지정하면 1280×800 PNG 파일로 저장되고 생략하면 응답에 이미지가 인라인 첨부됩니다. 클라이언트가 MCP roots를 제공하지 않으면 OS 임시 폴더에만 저장 가능하며 다른 경로에 쓰려면 roots 전달이나 `--filesystemRoot` 설정이 필요합니다.

`take_snapshot`은 요소마다 고유 `uid`를 붙인 접근성 트리를 텍스트로 반환하며 `click`과 `fill` 도구가 이 uid를 참조합니다. 도구 안내문도 스크린샷보다 스냅샷을 우선 호출하도록 권장합니다.

```
callTool take_screenshot {pageId: 1, fullPage: true,
  filePath: '…/shots/tool-screenshot.png'}
callTool take_snapshot {pageId: 1}
```

*실행 결과*

```
→ callTool take_screenshot {"pageId":1,"fullPage":true,"filePath":"…/_work/chrome-devtools-mcp/shots/tool-screenshot.png"}  (31 ms)

Took a screenshot of the full current page.
Saved screenshot to …/_work/chrome-devtools-mcp/shots/tool-screenshot.png.

→ callTool take_snapshot {"pageId":1}  (2 ms)

## Latest page snapshot
uid=1_0 RootWebArea "주문 관리 (to-be)" url="http://localhost:5410/"
  uid=1_1 banner
    uid=1_2 "ACME 백오피스"
  uid=1_3 main
    uid=1_4 heading "주문 관리" level="1"
    uid=1_5 image "프로모션 배너" url="http://localhost:5410/img/promo-banner.png"
    uid=1_6 "전체 주문"
    uid=1_7 "128"
    uid=1_8 "결제대기"
    uid=1_9 "7"
    uid=1_10 "배송완료"
    uid=1_11 "121"
    uid=1_12 textbox "주문번호 또는 고객명"
    uid=1_13 button "조회"
    uid=1_14 "주문 목록을 불러오지 못했습니다."
    uid=1_15 "주문번호"
    uid=1_16 "고객명"
    uid=1_17 "금액"
    uid=1_18 "상태"
    uid=1_19 "불러오는 중…"
```

스냅샷 텍스트만으로 오류 배너 문구와 불러오는 중… 상태에서 멈춘 표 구조가 그대로 확인됩니다.

### 콘솔 에러 상세 조회로 확인한 정확한 예외 발생 줄과 열

오류 목록의 msgid를 지정해 단건 상세 조회를 호출하면 전체 스택 트레이스가 반환됩니다.

```
callTool list_console_messages {pageId: 1}
callTool get_console_message {pageId: 1, msgid: 4}
```

*실행 결과*

```
→ callTool list_console_messages {"pageId":1}  (1 ms)

## Console messages
Showing 1-4 of 4 (Page 1 of 1).
msgid=1 [error] Failed to load resource: the server responded with a status of 404 (Not Found) (0 args)
msgid=2 [error] Failed to load resource: the server responded with a status of 500 (Internal Server Error) (0 args)
msgid=3 [error] [orders] 주문 목록 API 실패: 500 Internal Server Error (3 args)
msgid=4 [error] Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map') (0 args)

→ callTool get_console_message {"pageId":1,"msgid":4}  (3 ms)

ID: 4
Message: error> Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map')
### Stack trace
at renderRows ((index):56:28)
at  ((index):67:19)
--- Promise.then -----------------------
at  ((index):67:6)
Note: line and column numbers use 1-based indexing
```

`renderRows ((index):56:28)`처럼 정확한 파일 줄과 열 번호가 출력되어 수정 지점을 바로 특정할 수 있습니다. 문서상 소스맵 역매핑도 지원하나 이번 데모에는 소스맵이 없어 별도 확인하지 않았습니다.

### 500 응답 본문 확인으로 완성된 오류 인과 추적과 지연 시간 누락

네트워크 요청 목록에서 상태 코드를 확인한 뒤 단건을 열면 요청 및 응답 헤더와 본문 전체가 출력됩니다.

```
callTool list_network_requests {pageId: 1}
callTool get_network_request {pageId: 1, reqid: 5}
```

*실행 결과*

```
→ callTool list_network_requests {"pageId":1}  (1 ms)

## Network requests
Showing 1-6 of 6 (Page 1 of 1).
reqid=1 GET http://localhost:5410/ [200]
reqid=2 GET http://localhost:5410/slow.js [200]
reqid=3 GET http://localhost:5410/img/promo-banner.png [404]
reqid=4 GET http://localhost:5410/api/summary [200]
reqid=5 GET http://localhost:5410/api/orders [500]
reqid=6 GET http://localhost:5410/favicon.ico [204]

→ callTool get_network_request {"pageId":1,"reqid":5}  (1 ms)

## Request http://localhost:5410/api/orders
Status: 500
### Request Headers
…
### Response Headers
- connection:keep-alive
- date:Tue, 01 Dec 2026 07:14:59 GMT
- keep-alive:timeout=5
- transfer-encoding:chunked
- content-type:application/json
### Response Body
{"error":"DB connection timeout","code":"ORD-500"}
```

500 응답 본문인 `{"error":"DB connection timeout"}`이 확인되면서 전체 원인이 하나로 이어집니다. `/api/orders`가 500 에러 JSON을 반환해 `items`가 없으니 `data.items`가 undefined가 되었고 이를 `renderRows` 56번째 줄에서 `map`으로 호출해 TypeError가 발생한 흐름입니다.

반면 요청 목록 응답에 개별 소요 시간 필드가 빠져 있어 2.2초가 걸린 `/api/summary` 지연은 네트워크 목록만으로는 식별되지 않았습니다.

### 새로고침 성능 트레이스의 122줄 요약과 메인 스레드 루프 누락

`performance_start_trace`에 `reload`와 `autoStop`을 켜서 페이지 새로고침 트레이스를 7.6초 만에 수집했습니다.

```
callTool performance_start_trace {pageId: 1,
  reload: true, autoStop: true, ignoreCache: true}
```

*실행 결과*

```
→ callTool performance_start_trace {"pageId":1,"reload":true,"autoStop":true,"ignoreCache":true}  (7593 ms)

The performance trace has been stopped.
## Summary of Performance trace findings:
URL: http://localhost:5410/
Trace bounds: {min: 110793682503µs, max: 110800962725µs}
CPU throttling: 1x
Network throttling: none

…

## insight set id: NAVIGATION_0

URL: http://localhost:5410/
Bounds: {min: 110793683980µs, max: 110800962725µs}
Metrics (lab / observed):
  - LCP: 2302 ms, event: (eventKey: r-6377, ts: 110795985859), nodeId: 25
  - LCP breakdown:
    - TTFB: 1 ms, bounds: {min: 110793683980µs, max: 110793685389µs}
    - Render delay: 2,300 ms, bounds: {min: 110793685389µs, max: 110795985859µs}
  - CLS: 0.01, event: (eventKey: c-5864, ts: 110795957187)
Metrics (field / real users): n/a – no data for this page in CrUX
Available insights:
  - insight name: RenderBlocking
    …
    estimated metric savings: FCP 137 ms, LCP 137 ms
    …
  - insight name: LCPBreakdown
    …
  - insight name: CLSCulprits
    …
  - insight name: NetworkDependencyTree
    …
  - insight name: DocumentLatency
    …
  - insight name: Cache
    …

## Details on call tree & network request formats:
…

## Console errors during this call
msgid=5 [error] Failed to load resource: the server responded with a status of 404 (Not Found) (0 args)
msgid=6 [error] Failed to load resource: the server responded with a status of 500 (Internal Server Error) (0 args)
msgid=7 [error] [orders] 주문 목록 API 실패: 500 Internal Server Error (3 args)
msgid=8 [error] Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map') (0 args)
```

LCP 2,302ms 중 Render delay가 2,300ms로 집계되었고 RenderBlocking, LCPBreakdown, CLSCulprits, NetworkDependencyTree, DocumentLatency, Cache 여섯 가지 인사이트가 도출되었습니다.

전체 응답 122줄 가운데 56줄이 에이전트용 형식 설명문이라 컨텍스트 소모가 적지 않으며, 사용자 입력 없는 초기 로드 트레이스 특성상 450ms 메인 스레드 동기 루프는 별도 인사이트로 잡히지 않았습니다.

### RenderBlocking 상세 분석이 지목한 /slow.js와 예상 절감치 괴리

트레이스 응답의 insight set id인 `NAVIGATION_0`과 인사이트 이름을 넘겨 세부 분석을 조회했습니다.

```
callTool performance_analyze_insight {pageId: 1,
  insightSetId: 'NAVIGATION_0', insightName: 'RenderBlocking'}
```

*실행 결과*

```
→ callTool performance_analyze_insight {"pageId":1,"insightSetId":"NAVIGATION_0","insightName":"RenderBlocking"}  (2 ms)

## Insight Title: Render-blocking requests

…

## Detailed analysis:
Here is a list of the network requests that were render-blocking on this page and their duration:

## Network request: http://localhost:5410/slow.js
…
Timings:
- Queued at: 3 ms
- Request sent at: 4 ms
- Download complete at: 1,806 ms
- Main thread processing completed at: 1,806 ms
Durations:
- Download time: 0.2 ms
- Main thread processing time: 0.5 ms
- Total duration: 1,803 ms
…
Render-blocking: Yes
…

## Estimated savings: FCP 137 ms, LCP 137 ms
```

RenderBlocking 분석이 정확히 `/slow.js`(소요 1,803ms)를 원인으로 지목했으나 FCP 및 LCP 예상 절감치는 137ms로 산출되어 실제 차단 시간 1.8초와 큰 차이를 보였습니다. 절감 추정치보다는 원인 리소스를 특정하는 용도로 해석하는 편이 정확합니다.

### headless와 isolated가 기본 적용된 내장 chrome-devtools CLI 검증

동일 패키지의 `chrome-devtools` CLI는 첫 명령 시 백그라운드 데몬을 띄워 세션을 유지하고 `stop`으로 종료하며 MCP 서버와 달리 headless와 isolated가 기본 활성화되어 있습니다. README는 `npm -g` 전역 설치를 안내하지만 로컬 `node_modules`에서 `npx`로도 정상 동작합니다.

데몬 소켓 기본 경로인 `/tmp/chrome-devtools-mcp-<uid>` 대신 `XDG_RUNTIME_DIR`을 작업 폴더 내 `rt/`로 지정해 격리 실행했습니다.

```
export XDG_RUNTIME_DIR="$WORK/rt"
npx chrome-devtools start --headless --isolated \
  --no-usage-statistics --no-performance-crux --workspace="$WORK"
npx chrome-devtools status
npx chrome-devtools navigate_page 1 --url http://localhost:5410/
npx chrome-devtools list_network_requests 1
npx chrome-devtools evaluate_script \
  "() => document.querySelector('#msg').innerText" --pageId 1
npx chrome-devtools take_screenshot 1 \
  --filePath "$WORK/shots/cli-screenshot.png"
npx chrome-devtools stop
```

*실행 결과*

```
$ npx chrome-devtools start --headless --isolated --no-usage-statistics --no-performance-crux --workspace=…/_work/chrome-devtools-mcp
turning off usage statistics. process.env['CI'] || process.env['CHROME_DEVTOOLS_MCP_NO_USAGE_STATISTICS'] is set.
chrome-devtools-mcp exposes content of the browser instance to the MCP clients allowing them to inspect,
debug, and modify any data in the browser or DevTools.
Avoid sharing sensitive or personal information that you do not want to share with MCP clients.

$ npx chrome-devtools status
chrome-devtools-mcp daemon is running.
pid=99626 socket=…/_work/chrome-devtools-mcp/rt/chrome-devtools-mcp/server.sock start-date=2026-12-01T07:15:39.400Z version=1.14.0
args=["--viaCli","--headless","--isolated","--no-performance-crux","--no-usage-statistics","--filesystem-root=…/_work/chrome-devtools-mcp"]

$ npx chrome-devtools navigate_page 1 --url http://localhost:5410/
Successfully navigated to http://localhost:5410/.
## Pages
1: 주문 관리 (to-be) (http://localhost:5410/) [selected]
## Third-party developer tools
No third-party developer tools available.
## WebMCP tools
No WebMCP tools available.
## Console errors during this call
msgid=1 [error] Failed to load resource: the server responded with a status of 404 (Not Found) (0 args)
msgid=2 [error] Failed to load resource: the server responded with a status of 500 (Internal Server Error) (0 args)
msgid=3 [error] [orders] 주문 목록 API 실패: 500 Internal Server Error (3 args)
msgid=4 [error] Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map') (0 args)

$ npx chrome-devtools list_network_requests 1
## Network requests
Showing 1-6 of 6 (Page 1 of 1).
reqid=1 GET http://localhost:5410/ [200]
reqid=2 GET http://localhost:5410/slow.js [200]
reqid=3 GET http://localhost:5410/img/promo-banner.png [404]
reqid=4 GET http://localhost:5410/api/summary [pending]
reqid=5 GET http://localhost:5410/api/orders [500]
reqid=6 GET http://localhost:5410/favicon.ico [204]

$ npx chrome-devtools evaluate_script () => document.querySelector('#msg').innerText --pageId 1
Script ran on page and returned:
```json
"주문 목록을 불러오지 못했습니다."
```

$ npx chrome-devtools take_screenshot 1 --filePath …/_work/chrome-devtools-mcp/shots/cli-screenshot.png
Took a screenshot of the current page's viewport.
Saved screenshot to …/_work/chrome-devtools-mcp/shots/cli-screenshot.png.

$ npx chrome-devtools stop

./cli-demo.sh  1.43s user 0.70s system 37% cpu 5.689 total
```

전체 진단 세션을 5.7초에 마쳤고 MCP와 동일한 텍스트 형식을 출력했습니다. 캡처 시점에 아직 끝나지 않은 2.2초 지연 `/api/summary`가 `[pending]` 상태로 표시되었으며 `start` 실행 시 브라우저 데이터 노출 경고문도 함께 출력됩니다.

### 두 탭 동시 열람과 evaluate\_script로 수행한 as-is 대 to-be 비교

화면 현대화 검증 활용성을 보기 위해 정상 동작하는 레거시 화면 `asis.html`을 함께 띄우고 1번 탭(as-is)과 `new_page`로 연 2번 탭(to-be, pageId 2)을 대조하는 `compare-client.mjs`를 실행했습니다. 아래 두 이미지는 `take_screenshot` 도구가 직접 저장한 파일입니다.

*[그림] as-is 정상 화면입니다. 상단 버튼 3개, 표 컬럼 5개, 데이터 3건이 렌더링됩니다.*

*[그림] to-be 결함 화면입니다. 버튼 1개, 컬럼 4개, 데이터 0건에서 멈춰 있습니다.*

양쪽 탭에서 `evaluate_script`로 버튼, 컬럼, 행 개수를 추출하고 콘솔 에러 및 실패 요청 목록을 합산해 비교했습니다.

```
() => ({
  title: document.title,
  buttons: [...document.querySelectorAll('button')]
    .map(b => b.textContent.trim()),
  columns: [...document.querySelectorAll('thead th')]
    .map(t => t.textContent.trim()),
  dataRows: [...document.querySelectorAll('table:has(thead) tbody tr')]
    .filter(tr => !tr.querySelector('td[colspan]')).length,
})
```

```
node compare-client.mjs
```

*실행 결과*

```
→ list_pages {}
→ navigate_page {"pageId":1,"type":"url","url":"http://localhost:5410/asis.html"}
→ take_screenshot {"pageId":1,"filePath":"…/_work/chrome-devtools-mcp/shots/as-is-tool.png"}
→ evaluate_script {"pageId":1,"function":"() => ({…
→ list_console_messages {"pageId":1,"types":["error"]}
→ list_network_requests {"pageId":1}
→ new_page {"url":"http://localhost:5410/"}
→ take_screenshot {"pageId":2,"filePath":"…/_work/chrome-devtools-mcp/shots/to-be-tool.png"}
→ evaluate_script {"pageId":2,"function":"() => ({…
→ list_console_messages {"pageId":2,"types":["error"]}
→ list_network_requests {"pageId":2}

## as-is vs to-be (collected through MCP tools)
title          : 주문 관리 (as-is)  |  주문 관리 (to-be)
buttons        : 조회, 엑셀 다운로드, 인쇄  |  조회
  missing in to-be: 엑셀 다운로드, 인쇄
columns        : 주문번호, 고객명, 금액, 상태, 주문일자  |  주문번호, 고객명, 금액, 상태
  missing in to-be: 주문일자
data rows      : 3  |  0
console errors : 0  |  4
  to-be: Failed to load resource: the server responded with a status of 404 (Not Found)
  to-be: Failed to load resource: the server responded with a status of 500 (Internal Server Error)
  to-be: [orders] 주문 목록 API 실패: 500 Internal Server Error
  to-be: Uncaught (in promise) TypeError: Cannot read properties of undefined (reading 'map')
failed requests: 0  |  2
  to-be: 404 /img/promo-banner.png
  to-be: 500 /api/orders
node compare-client.mjs  1.89s user 0.84s system 30% cpu 9.028 total
```

9초 만에 완료된 비교에서 to-be 화면의 엑셀 다운로드와 인쇄 버튼 2개 누락, 주문일자 컬럼 1개 누락, 행 수 3건 대 0건 차이, 콘솔 에러 4건, 실패 요청 2건이 한 번에 집계되었습니다. 다만 비교 판정 로직은 클라이언트 스크립트가 수행했고 MCP 도구는 브라우저 상태 수집기 역할을 맡았습니다.

## 검증 결과로 본 장단점

### 확인한 강점

- 페이지 이동 응답 하나에 로드 중 발생한 콘솔 에러가 자동 첨부되어 초기 이상 유무를 즉시 감지합니다.
- 예외 스택의 줄과 열 번호부터 실패 API의 응답 본문 JSON까지 텍스트로 이어져 버그 인과를 끝까지 추적할 수 있습니다.
- 성능 트레이스를 DevTools Insights 단위로 요약해 LCP 지연과 렌더 차단 리소스를 바로 짚어 줍니다.
- API 키 없이 1초 미만에 설치되며 내장 CLI로 셸 스크립트에서도 동일한 진단을 재사용할 수 있습니다.

### 아쉬운 점과 한계

- 네트워크 요청 목록에 소요 시간이 표시되지 않아 정상 응답한 2.2초 지연 API를 목록에서 바로 찾지 못했습니다.
- 로드 트레이스 인사이트가 450ms 메인 스레드 루프를 잡지 못했고 RenderBlocking 예상 절감치(137ms)도 실제 지연(1.8초)과 차이가 컸습니다.
- 성능 트레이스 단건 응답이 122줄(안내문 56줄)이고 기본 도구 33개 스키마가 세션 컨텍스트를 차지하므로 단순 작업에는 3개 도구만 남기는 `--slim` 옵션 검토가 필요합니다.
- MCP roots 미전달 시 스크린샷과 트레이스 저장이 OS 임시 폴더로만 제한됩니다.
- 저장소 소스 직접 빌드에는 GN, ninja, gclient 기반 devtools-frontend 동기화가 요구됩니다(클론 HEAD b4a7e6b, 11-30 기준).
- 공식 지원 브라우저가 Chrome과 Chrome for Testing으로 한정됩니다.

> **주의: 설치 전 주의할 점: 창 표시, 텔레메트리, CrUX 전송 기본 활성화**
>
> 플래그 없이 MCP 서버를 띄우면 Chrome 창이 화면에 열리고 `~/.cache/chrome-devtools-mcp/chrome-profile`에 프로필이 영구 누적되며 Google 사용 통계와 성능 트레이스 URL의 외부 CrUX API 전송, npm 업데이트 확인이 모두 켜집니다. 반드시 `--headless`, `--isolated`, `--no-usage-statistics`, `--no-performance-crux`와 `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS` 환경 변수를 함께 지정해야 합니다. 브라우저 내 쿠키와 DOM 데이터가 에이전트로 전달되고 `evaluate_script`가 임의 JS를 실행하므로 사내 화면 진단 시에는 `--no-javascript-evaluation`과 `--allowedUrlPattern`으로 접근 범위를 제한해야 합니다.

## 실무 활용 시나리오

### 화면 현대화 직후 as-is와 to-be의 요소 누락 및 런타임 오류 대조

직접 검증한 경로입니다. 두 화면을 나란히 탭에 띄워 누락된 버튼 2개와 컬럼 1개, 500 오류, TypeError를 한 번에 찾아냈습니다. 반복 회귀 검사 자체는 Playwright 테스트가 더 빠르며, 이 도구는 차이가 발견된 직후 콘솔과 응답 본문을 뒤져 원인을 파고들 때 적합합니다. 로그인이 필요한 실무 화면에서 쓰는 `--userDataDir`와 `--browserUrl` 연결은 별도 확인이 필요합니다.

### 증상 설명만으로 프런트엔드 런타임 버그의 API 및 코드 원인 추적

일부 검증한 경로입니다. 주문 목록 미표시 상황에서 500 응답 본문 확인부터 `renderRows` 56번째 줄 TypeError 특정까지의 호출 흐름을 재현했으며, 에이전트가 코드를 수정한 뒤 재접속해 오류 소멸까지 닫는 루프는 실무 연동 단계에서 바로 이어 붙일 수 있습니다.

### 초기 화면 로딩의 LCP 지연과 렌더 차단 스크립트 점검

직접 검증한 경로입니다. 트레이스 1회 호출로 LCP 수치와 차단 리소스 `/slow.js`를 특정했습니다. `emulate` 도구로 저속 네트워크와 CPU 스로틀링을 걸어 측정하는 방식도 지원하며 사내 주소 유출을 막기 위해 `--no-performance-crux` 지정이 필수입니다.

### 이관 화면의 계산된 CSS 스타일과 우선순위 충돌 원인 조회

아이디어 단계의 활용법입니다. 스냅샷 uid를 넘겨 계산된 스타일과 매칭 규칙, 덮어써진 선언, CSS 변수 값을 반환하는 `get_css_styles` 도구를 쓰면 이관 후 간격이나 서체가 어긋난 원인을 추적할 수 있습니다(이번 검증에서는 미호출).

### 내장 CLI를 이용한 배포 전 주요 화면 콘솔 및 네트워크 스모크 체크

일부 검증한 경로입니다. `chrome-devtools` CLI로 페이지 접속, 실패 요청 수집, 스크린샷 저장을 단일 셸 스크립트로 실행했으며 `--output-format=json` 옵션을 붙여 배포 전 자동 점검에 활용할 수 있습니다.

## 도입 판단과 제약

chrome-devtools-mcp는 브라우저 DevTools의 핵심 진단 정보를 에이전트가 즉시 읽을 수 있는 텍스트로 연결해 주는 실용적인 서버입니다. HTTP 오류와 예외 스택, 렌더 차단 리소스 추적에 강점이 뚜렷한 반면 지연 API와 메인 스레드 블로킹 탐지에는 한계가 있으며 기본 보안 및 프라이버시 플래그 설정이 필수입니다.

Claude Code 프로젝트 범위 등록에는 공식 문서(`docs/client-configurations.md`) 기본 명령에 격리 및 외부 전송 차단 플래그를 더한 아래 구성을 권합니다(이번 환경에서는 미실행, 옵션 전달용 `--` 구분자 주의).

```
claude mcp add chrome-devtools --scope project -- \
  npx -y chrome-devtools-mcp@latest --headless --isolated \
  --no-usage-statistics --no-performance-crux
```

공식 문서의 기본 전역 명령은 `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`이며 동반 스킬까지 함께 받으려면 Claude Code 내부 플러그인 설치를 사용합니다.

```
/plugin marketplace add ChromeDevTools/chrome-devtools-mcp
/plugin install chrome-devtools-mcp@chrome-devtools-plugins
```

Cursor에서는 `Cursor Settings → MCP → New MCP Server` 메뉴를 쓰거나 프로젝트 내 `.cursor/mcp.json`(전역은 `~/.cursor/mcp.json`)에 등록합니다.

```
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest",
               "--headless", "--isolated",
               "--no-usage-statistics", "--no-performance-crux"]
    }
  }
}
```

등록 후에는 README 예시처럼 외부 공개 페이지 성능 점검 프롬프트로 동작을 먼저 확인하고, 로그인 세션이 필요한 화면에서는 `--isolated` 대신 `--userDataDir` 또는 기존 브라우저에 붙는 `--browserUrl` 옵션을 검토합니다(이번 검증에서는 미실행).

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Google Chrome 158.0.8127.37, chrome-devtools-mcp 1.14.0, @modelcontextprotocol/sdk 1.32.2, 캡처용 uv 및 playwright 1.63.0 |
| 설치와 첫 실행 | 약 2분 (패키지 설치 709ms, 클라이언트 1회 진단 실행 13~14초) |
| 라이선스와 GitHub 스타 | Apache-2.0, 스타 60,023개 (2026-12-01 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/chrome-devtools-mcp` (19MB), 작업 폴더 `~/Desktop/Dev/OSS/work/chrome-devtools-mcp` 42MB (node\_modules 39MB 포함) |
| 폴더 밖에 남은 것 | `~/.npm` 캐시 외에 초기 `--help` 실행 시 생성된 `~/.cache/chrome-devtools-mcp/latest.json` 20B는 정리 중 삭제 완료. `--isolated` 임시 프로필은 브라우저 종료 시 자동 삭제되었고 CLI 실행 시각인 16:15에 생성된 빈 폴더 `$TMPDIR/com.google.Chrome.chrome_chrome_url_fetcher_.KRfn19`는 동시 작업과 출처 구분이 어려워 보존 |

```
# 클론 (확인용, 빌드는 안 함)
git clone --depth 1 https://github.com/ChromeDevTools/chrome-devtools-mcp.git ~/Desktop/Dev/OSS/repos/chrome-devtools-mcp

# 작업 폴더에 설치
cd ~/Desktop/Dev/OSS/work/chrome-devtools-mcp/client
npm install --ignore-scripts --no-audit --no-fund chrome-devtools-mcp@1.14.0 @modelcontextprotocol/sdk
npx chrome-devtools-mcp --help

# 데모 서버 (포트 5410)
node ../demo/server.mjs &

# MCP 클라이언트: listTools → list_pages → navigate_page → wait_for → take_screenshot
#   → take_snapshot → list_console_messages → get_console_message
#   → list_network_requests → get_network_request
#   → performance_start_trace → performance_analyze_insight
node demo-client.mjs

# as-is / to-be 비교: navigate_page, new_page, take_screenshot, evaluate_script,
#   list_console_messages, list_network_requests
node compare-client.mjs

# CLI (XDG_RUNTIME_DIR=../rt 로 데몬 소켓을 작업 폴더 안에)
./cli-demo.sh    # start → status → navigate_page → list_network_requests
                 # → evaluate_script → take_screenshot → stop

# 캡처
uv run --quiet --with playwright==1.63.0 python -I capture.py url|term ...

# 정리
kill <데모 서버 PID>; lsof -i :5410
```
