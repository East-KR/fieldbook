---
name: 2026-12-01-chrome-devtools-mcp
description: "원문 글: chrome-devtools-mcp로 망가진 화면 진단하기. Chrome DevTools 팀이 만든 MCP 서버로, 코딩 에이전트가 Chrome을 띄워 콘솔·네트워크·성능 트레이스를 텍스트로 읽어 가게 해 줘요."
metadata:
  type: "article"
  title: "chrome-devtools-mcp로 망가진 화면 진단하기"
  date: "2026-12-01"
  repo: "ChromeDevTools/chrome-devtools-mcp"
  tags: ["AI×FE", "MCP", "Chrome DevTools"]
  reading_minutes: 18
  byline: "github.com/ChromeDevTools/chrome-devtools-mcp 읽는 데 18분 npm 1.14.0 · 클론 b4a7e6b"
  human_page: "../../site/2026-12-01-chrome-devtools-mcp.html"
---

# chrome-devtools-mcp로 망가진 화면 진단하기

Chrome DevTools 팀이 만든 MCP 서버로, 코딩 에이전트가 Chrome을 띄워 콘솔·네트워크·성능 트레이스를 텍스트로 읽어 가게 해 줘요.

## 요약

Chrome DevTools 팀의 MCP 서버로, 에이전트가 Chrome을 띄워 콘솔·네트워크·성능 트레이스를 텍스트로 읽어 가요. 데모에 심은 404·500·TypeError·렌더 차단 스크립트는 다 찾았고 느린 API와 메인 스레드 루프는 놓쳤어요.

**판정: 써 볼 만해요** FE 버그 원인 찾기나 as-is/to-be 확인을 에이전트에게 맡기려는 FE 개발자에게 맞아요. 단, 기본값 대신 플래그부터 챙기세요.

### 도구 응답만으로 원인을 따라간 순서

1. **페이지 열기**: `navigate_page` 응답 끝에 404·500·TypeError가 같이 붙어 와요.
2. **스택 읽기**: 콘솔 에러 한 건을 열면 `renderRows ((index):56:28)`처럼 줄과 열까지 나와요.
3. **응답 본문 열기**: `/api/orders`의 500 본문 `{"error":"DB connection timeout"}`이 그대로 보여요.
4. **성능 트레이스**: 새로고침하며 기록하면 LCP와 렌더 차단 `/slow.js`를 찾아 줘요.

### 에이전트는 브라우저 앞에서 멈춰요

코딩 에이전트에게 화면 버그를 맡기면 브라우저 앞에서 멈춰요. 코드는 읽을 수 있어도 콘솔에 무슨 에러가 찍혔는지, 어떤 요청이 실패했는지는 직접 볼 수가 없거든요.

chrome-devtools-mcp는 그 자리를 메우는 MCP 서버예요. Puppeteer로 Chrome을 띄운 다음 DevTools 프로토콜로 붙어서 페이지 이동, 클릭과 입력, 스크린샷, 콘솔, 네트워크, 성능 트레이스를 도구로 내놓아요. 돌아오는 결과는 대부분 마크다운 텍스트고요. 마침 레거시 화면을 새 스택으로 옮기며 as-is와 to-be를 비교하던 참이라 그 확인에도 쓸 수 있을지 궁금했어요.

1. **에이전트**: Claude Code, Cursor, Codex 같은 MCP 클라이언트가 도구를 골라 불러요.
2. **MCP 서버**: 기본 옵션에서 도구 33개를 내놓고 결과를 텍스트로 정리해요.
3. **Chrome**: Puppeteer가 띄우고 DevTools 프로토콜로 붙어요.

### 답이 정해진 문제를 심어 뒀어요

도구가 뭘 찾아내는지 보려면 답이 정해진 문제가 있어야겠죠. 그래서 로컬에 '주문 관리' 화면을 띄우고 문제를 미리 심었어요. 브라우저로 열면 오류 배너 한 줄과 '불러오는 중…'에서 멈춘 표만 보여요.

도구는 에이전트 대신 MCP SDK로 짠 작은 클라이언트 스크립트가 불렀어요. 평소 쓰는 에이전트 설정은 건드리지 않았고, 설치도 작업 폴더에만 했는데 1초가 안 걸렸어요. 서버는 `--headless`와 `--isolated`를 붙이고 사용 통계와 CrUX 조회를 끈 채로 띄웠고요.

*[그림] 진단할 데모 화면이에요. 겉으로는 오류 배너와 '불러오는 중…'에 멈춘 표만 보여요.*

- 1.8초 걸리는 렌더 차단 스크립트 `/slow.js`
- 404가 나는 배너 이미지와 500을 돌려주는 `/api/orders`
- 실패한 응답을 그대로 `items.map` 해서 나는 TypeError
- 2.2초 걸리는 `/api/summary`와 450ms 동안 메인 스레드를 잡는 루프

서버 이름은 `chrome_devtools` 1.14.0이었고 기본 옵션에서 받은 도구는 33개였어요. 문서에는 60개가 넘게 나오는데, 힙 스냅샷 분석이나 네트워크 목 같은 도구는 플래그를 켜야 나타나거든요. 간단한 작업이라면 도구를 3개로 줄이는 `--slim`도 있어요.

### 페이지를 열자마자 에러가 딸려 와요

`navigate_page`로 데모 페이지를 열었더니 응답 끝에 'Console errors during this call'이 붙어 왔어요. 따로 묻지 않았는데도 404, 500, TypeError가 같이 온 거예요. 에이전트 입장에서는 페이지를 연 순간 뭔가 잘못됐다는 걸 아는 셈이죠.

거기서부터는 한 건씩 열어 보면 돼요. 콘솔 에러를 열면 스택 트레이스에 줄과 열까지 찍혀 있고, 실패한 요청을 열면 헤더와 응답 본문이 나와요. `/api/orders`가 500을 돌려줬는데 그 응답에는 `items`가 없으니 `renderRows` 56번째 줄의 `map`에서 TypeError가 난 거였어요. 이 흐름 전체가 도구 응답만으로 드러났어요.

1. **`/api/orders` 500**: 본문은 `DB connection timeout`.
2. **`data.items`가 undefined**: 응답에 `items`가 없어요.
3. **`renderRows`에서 TypeError**: 56번째 줄의 `map`.

화면 상태도 글자로 받을 수 있어요. `take_snapshot`은 접근성 트리를 텍스트로 돌려주는데 오류 배너 문구와 멈춘 표가 그대로 보였어요. 다만 요청 목록에 요청별 소요 시간이 없어서, 2.2초 걸린 `/api/summary`가 느리다는 건 알 수 없었어요.

### 성능 트레이스는 원인 요청을 가리켜 줘요

`performance_start_trace`에 `reload`와 `autoStop`을 주면 새로고침하면서 기록하다가 끝나면 요약을 돌려줘요. 7.6초 걸렸고 인사이트는 RenderBlocking, LCPBreakdown을 비롯해 여섯 개가 나왔어요.

RenderBlocking을 파고들면 원인으로 `/slow.js`를 지목해요. 그런데 예상 절감은 137ms로, 실제 차단 시간 1.8초보다 훨씬 작게 나왔어요. 어떻게 계산했는지는 확인하지 않았으니 숫자보다는 원인 요청을 가리켜 주는 용도로 보는 게 맞겠어요. 450ms 메인 스레드 루프는 인사이트로 따로 잡히지 않았는데, 사용자 입력이 없는 로드 트레이스라서 그런 것 같아요.

- 2,302 ms: LCP, 그중 Render delay 2,300ms (1회)
- 1,803 대 137 ms: 렌더 차단 시간 대 예상 절감 (1회)
- 122 줄: 성능 트레이스 응답, 안내문만 56줄 (1회)
- 9 초: as-is/to-be 두 화면 비교 (1회)

응답이 긴 것도 알아 둘 만해요. 122줄 가운데 56줄이 형식을 설명하는 에이전트용 안내문이라 컨텍스트를 꽤 잡아먹거든요.

### as-is와 to-be를 나란히 띄워 봤어요

현대화 검증에도 쓸 수 있을지 보려고 레거시 스타일 화면을 같은 서버에 올리고 두 화면을 비교하는 스크립트를 하나 더 짰어요. as-is는 1번 탭에, to-be는 `new_page`로 연 새 탭에 띄웠고요. 화면마다 `evaluate_script`로 버튼과 컬럼, 행 수를 읽은 다음 콘솔 에러와 실패한 요청까지 모았어요.

*[그림] as-is 화면. 버튼 3개, 컬럼 5개, 데이터 3건.*

*[그림] to-be 화면. 버튼 1개, 컬럼 4개, 데이터 0건. 둘 다 take\_screenshot이 저장한 파일이에요.*

결과는 한 번에 나왔어요. to-be에서는 엑셀 다운로드·인쇄 버튼과 주문일자 컬럼이 빠져 있었고 행 수는 3 대 0이었어요. to-be에만 있는 콘솔 에러 4건과 실패 요청 2건도 함께 잡혔고요.

다만 비교 로직은 제가 쓴 짧은 스크립트이고 MCP 도구는 데이터를 모으는 역할만 했어요. 정해진 시나리오를 되풀이해 비교하는 일이라면 Playwright 스크립트가 더 빠르고 재현하기도 쉬워요. 이 도구는 차이를 찾은 다음 원인을 파고들 때 쓰는 편이 맞아요.

### 기본값은 꺼 두고 쓰세요

써 보고 가장 먼저 챙기게 된 건 플래그였어요. 플래그 없이 띄우면 Chrome 창이 뜨고 프로필이 계속 남아요. Google 사용 통계 수집이 켜져 있고, 성능 도구는 트레이스 URL을 CrUX API로 보내요.

같은 패키지에 든 `chrome-devtools` CLI는 반대로 headless와 isolated가 기본값이에요. 셸에서 한 세션을 통째로 돌리는 데 5.7초가 걸렸고 출력은 MCP 응답과 같은 텍스트였어요. 배포 전에 주요 화면의 콘솔 에러와 실패 요청을 훑는 용도로 쓸 수 있겠더라고요.

**플래그 없이 (MCP 서버 기본값)**

- Chrome 창이 떠요
- 프로필이 `~/.cache/chrome-devtools-mcp/chrome-profile`에 남아요
- 사용 통계 수집과 CrUX 전송이 켜져 있어요

**이번에 쓴 설정**

- `--headless`로 창 없이
- `--isolated`로 임시 프로필
- `--no-usage-statistics`, `--no-performance-crux`

### 써 보니

**된 것**

- 페이지만 열어도 콘솔 에러가 응답에 붙어 와요
- 500 응답에서 TypeError까지 도구 응답만으로 이어졌어요
- to-be의 빠진 버튼·컬럼·실패 요청을 한 번에 뽑았어요

**안 된 것 · 아쉬운 것**

- 요청별 소요 시간이 없어 2.2초 API를 놓쳤어요
- 450ms 메인 스레드 루프는 잡아내지 않았어요
- 기본 도구 33개 정의가 매 세션 컨텍스트에 올라가요

### 누구에게 맞을까요

**이럴 때 좋아요**

- FE 버그 원인 찾기를 에이전트에게 맡길 때
- as-is/to-be 차이를 찾은 뒤 원인을 파고들 때

**이럴 땐 글쎄요**

- 정해진 시나리오를 반복 비교할 때 (Playwright가 더 빨라요)
- 느린 요청이나 메인 스레드 루프를 잡아야 할 때

### 어디에 써먹을 수 있을까

- **옮기기 전후 화면을 비교할 때** [해 봤어요]: 두 화면을 같은 브라우저에 띄워 빠진 버튼 2개와 컬럼 1개, 500 API, TypeError를 한 번에 뽑았어요. 로그인이 필요한 실제 화면은 해 보지 않았어요.
- **에이전트에게 프런트 버그 원인 찾기를 맡길 때** [일부만 해 봤어요]: 스크립트로 같은 호출을 해 보니 500 응답에서 `renderRows`의 TypeError까지 이어지는 흐름이 드러났어요. 고친 뒤 재확인은 아이디어예요.
- **화면 로딩 성능을 점검할 때** [해 봤어요]: 성능 트레이스 한 번으로 LCP와 렌더 차단 요청을 찾았어요. `emulate`로 느린 환경을 걸어 재는 건 아직 아이디어예요.
- **스타일이 깨진 원인을 찾을 때** [아이디어]: `get_css_styles`로 요소의 계산된 스타일과 덮어써진 선언을 볼 수 있어요. 이번에는 호출해 보지 않았어요.
- **배포 전 스모크 체크를 할 때** [일부만 해 봤어요]: `chrome-devtools` CLI로 페이지 열기, 실패 요청 목록, 스크린샷을 셸 스크립트 하나에 담아 돌렸어요. CI 연동은 아이디어예요.

### 설치 전에 알아 둘 것

- [높음] 쿠키와 화면 데이터가 MCP 클라이언트로 넘어가고 `evaluate_script`로 임의의 JS를 실행할 수 있어요. 사내 화면이면 `--no-javascript-evaluation`과 `--allowedUrlPattern`으로 범위를 좁히세요.
- [중간] 기본값은 Google 사용 통계 수집이 켜져 있고 트레이스 URL을 CrUX API로 보내요. `--no-usage-statistics`, `--no-performance-crux`로 꺼요.
- [중간] 플래그 없이 띄우면 Chrome 창이 뜨고 프로필이 `~/.cache/chrome-devtools-mcp/chrome-profile`에 남아요. `--headless --isolated`를 주세요.

### 바로 시작하려면

Claude Code 프로젝트 등록 명령이에요. 공식 문서에 위에서 확인한 플래그를 더한 것이고, 이번에 직접 실행하지는 않았어요.

```
claude mcp add chrome-devtools --scope project -- \
  npx -y chrome-devtools-mcp@latest --headless --isolated \
  --no-usage-statistics --no-performance-crux
```

## 세 줄 요약

- Chrome DevTools 팀이 만든 MCP 서버예요. 에이전트가 headless Chrome을 띄워 콘솔과 네트워크, 성능 트레이스를 마크다운 텍스트로 받아 봐요. API 키도 필요 없고요.
- 데모 페이지에 일부러 심어 둔 404·500 응답과 TypeError, 렌더 차단 스크립트는 도구 호출 몇 번 만에 다 찾았어요. 2.2초 걸린 API와 450ms 메인 스레드 루프는 놓쳤고요. 창 띄우기와 사용 통계·CrUX 전송이 기본으로 켜져 있으니 꺼 두고 써야 해요.
- FE 버그의 원인 찾기나 현대화 화면의 as-is/to-be 확인을 에이전트에게 맡기고 싶은 FE 개발자에게 맞아요.

코딩 에이전트에게 화면 버그를 맡기면 브라우저 앞에서 멈춰요. 코드는 읽을 수 있어도 콘솔에 무슨 에러가 찍혔는지, 어떤 요청이 실패했는지는 직접 볼 수가 없거든요.

chrome-devtools-mcp는 Chrome DevTools 팀이 만든 MCP 서버예요. 에이전트가 Chrome을 직접 띄워서 사람이 DevTools에서 보던 정보를 텍스트로 받아 가게 해 줘요. 마침 레거시 화면을 새 스택으로 옮기며 as-is와 to-be 화면을 비교하던 참이라 그 확인 작업에도 쓸 수 있을지 궁금했어요.

그래서 문제를 일부러 심어 둔 주문 관리 화면을 로컬에 띄우고 에이전트가 보낼 도구 호출을 작은 MCP 클라이언트 스크립트로 그대로 재현해 봤어요. 평소 쓰는 에이전트 설정은 건드리지 않았으니, 등록하는 방법은 글 끝에 명령만 적어 둘게요.

## 에이전트와 Chrome을 잇는 MCP 서버

Claude Code나 Cursor, Codex 같은 에이전트와 Chrome 사이에서 일하는 서버예요. 서버는 Puppeteer로 Chrome을 띄운 다음 DevTools 프로토콜로 붙어요. 그러고는 페이지 이동, 클릭과 입력, 스크린샷, 접근성 트리 스냅샷, 콘솔, 네트워크, 성능 트레이스를 도구(tool)로 내놓죠. 에이전트는 그중 필요한 도구를 골라 부르기만 하면 돼요.

돌아오는 결과는 대부분 에이전트가 읽기 쉬운 마크다운 텍스트예요. 콘솔 에러는 `msgid=4 [error] ...`, 요청은 `reqid=5 GET ... [500]` 같은 모양으로 오고요. 성능 트레이스는 DevTools 성능 패널의 Insights, 그러니까 RenderBlocking이나 LCPBreakdown 같은 항목을 글로 요약해 줘요. 같은 npm 패키지에는 MCP 없이 셸에서 바로 쓰는 `chrome-devtools` CLI도 들어 있어요.

*[그림] 이 글에서 진단할 데모 화면이에요. 겉으로는 오류 배너 한 줄과 '불러오는 중…'에서 멈춘 표만 보여요. Playwright로 따로 찍은 캡처예요.*

## 직접 써 봤어요

Node 22.23.3이 깔린 Apple M5 Pro 맥에서 이미 설치돼 있던 Chrome 158을 headless로 띄워 썼어요. 돌리는 데는 Node 20.19+ 또는 22.12+와 Chrome이 필요하고 API 키는 없어도 돼요. 도구는 에이전트 대신 MCP SDK로 짠 클라이언트 `client/demo-client.mjs`가 불렀어요. 아래 실행 결과는 모두 그때 저장한 출력에서 필요한 부분만 옮긴 거예요. 긴 경로와 생략한 줄은 `…`로 표시했어요.

### 작업 폴더에만 설치하기

전역 설치는 하지 않고 작업 폴더의 `client`에만 받았어요. 배포 패키지에 의존성이 번들돼 있어서 따로 딸려 오는 패키지가 없고 설치 스크립트도 없더라고요. 그러니 96개 패키지는 대부분 MCP SDK 쪽이에요.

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

설치는 1초도 안 걸렸어요. 클론을 직접 빌드하려면 GN과 ninja, 그리고 `npm run sync`로 하는 devtools-frontend 동기화까지 필요해서 이번에는 npm 배포본 1.14.0을 썼어요.

### 문제를 심은 데모 페이지 띄우기

도구가 뭘 찾아내는지 보려면 답이 정해진 문제가 있어야겠죠. 그래서 배정받은 포트 5410에 Node 서버로 '주문 관리' 화면을 띄우고 아래 문제들을 미리 심어 뒀어요.

- 1.8초 걸리는 렌더 차단 스크립트 `/slow.js`
- 404가 나는 배너 이미지와 500을 돌려주는 `/api/orders`
- 실패한 응답을 그대로 `items.map` 해서 나는 TypeError
- 2.2초 걸리는 `/api/summary`와 450ms 동안 메인 스레드를 잡는 루프

```
node demo/server.mjs
```

*실행 결과*

```
demo server on http://localhost:5410 (pid 97837)
```

브라우저로 열어 보면 위 화면처럼 오류 배너만 보여요. 지금부터는 도구 응답만 보고 원인을 따라가 볼게요.

### 에이전트처럼 서버를 띄우고 도구 목록 받기

에이전트가 하듯 stdio로 서버를 띄운 다음 MCP roots로 작업 폴더를 알려 줬어요. 창이 뜨지 않게 하는 `--headless`와 한 번 쓰고 버리는 임시 프로필을 쓰게 하는 `--isolated`를 붙였어요. 사용 통계 전송과 CrUX 조회도 꺼 뒀고요. 이 플래그들이 왜 필요한지는 뒤에서 다시 얘기할게요.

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

서버 이름은 chrome\_devtools 1.14.0이었고 기본 옵션에서 받은 도구는 33개였어요. 문서에는 60개가 넘게 나오는데, 힙 스냅샷 분석, 확장, PWA, 네트워크 목, WebAuthn 같은 도구는 플래그를 켜야 나타나거든요.

### 페이지를 열자마자 콘솔 에러 받기

브라우저는 첫 도구 호출 때 떠요. `list_pages`로 페이지 ID 1을 받은 뒤 `navigate_page`로 데모 페이지를 열었어요. 요약 카드에 숫자가 채워질 때까지는 `wait_for`로 '128'이라는 글자를 기다렸고요.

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

`navigate_page` 응답 끝에 'Console errors during this call'이 붙어 온 게 눈에 띄더라고요. 따로 묻지 않았는데도 페이지를 여는 동안 난 404, 500, TypeError가 같이 딸려 왔어요. 에이전트 입장에서는 페이지를 연 순간 뭔가 잘못됐다는 걸 아는 셈이죠. 이 호출에는 2.4초가 걸렸어요.

### 화면을 이미지와 텍스트로 받기

`take_screenshot`에 `filePath`를 주면 서버가 PNG를 저장해요. 이번에 저장된 1280×800 파일은 위 데모 화면과 같은 모습이었어요. `filePath`를 빼면 이미지가 응답에 바로 붙어서 에이전트가 직접 보고요. 다만 클라이언트가 MCP roots를 알리지 않으면 OS 임시 폴더에만 쓸 수 있어요. 다른 곳에 저장하려면 roots나 `--filesystemRoot`가 필요해요.

`take_snapshot`은 접근성 트리를 텍스트로 돌려줘요. 요소마다 `uid`가 붙어 있어서 `click`이나 `fill` 같은 입력 도구는 이 uid로 요소를 골라요. 도구 설명에도 스크린샷보다 스냅샷을 먼저 쓰라고 적혀 있더라고요.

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

오류 배너 문구도, '불러오는 중…'에 멈춘 표도 글자로 그대로 보여요. 이미지를 열어 보지 않아도 화면이 어떤 상태인지 알 수 있죠.

### 콘솔 에러에서 고칠 줄 찾기

목록에서 msgid를 골라 한 건을 열면 스택 트레이스가 나와요.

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

`renderRows ((index):56:28)`처럼 줄과 열까지 찍혀 나와서 고칠 곳을 바로 찾아갈 수 있어요. 소스맵이 있으면 원본 파일 위치로 바꿔 준다고 문서에 적혀 있긴 한데, 이 데모에는 소스맵이 없어서 확인하지는 못했어요.

### 실패한 요청의 응답 본문 열어 보기

요청 목록에는 상태 코드가 같이 붙어 오고 한 건을 열면 요청·응답 헤더에 본문까지 보여 줘요.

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

500 응답의 본문 `{"error":"DB connection timeout"}`이 그대로 나왔어요. 여기까지 오면 원인이 한 줄로 이어져요. `/api/orders`가 500을 돌려줬는데 그 응답에는 `items`가 없으니 `data.items`는 undefined가 돼요. 그 상태로 `renderRows` 56번째 줄의 `map`을 돌다가 TypeError가 난 거예요. 이 흐름 전체가 도구 응답만으로 드러났어요.

다만 목록에 요청별 소요 시간이 없어서 2.2초 걸린 `/api/summary`가 느리다는 건 이 목록으로는 알 수 없었어요.

### 새로고침하며 성능 트레이스 기록하기

`performance_start_trace`에 `reload`와 `autoStop`을 주면 새로고침하면서 기록하다가 끝나면 요약을 돌려줘요. 이번에는 7.6초 걸렸어요.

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

LCP 2,302ms 가운데 Render delay가 2,300ms였어요. 인사이트로는 RenderBlocking, LCPBreakdown, CLSCulprits, NetworkDependencyTree, DocumentLatency, Cache까지 여섯 개가 나왔고요.

응답은 122줄이나 돼요. 그중 56줄이 호출 트리와 네트워크 요청 형식을 설명하는 에이전트용 안내문이라 컨텍스트를 꽤 잡아먹어요. 450ms 메인 스레드 루프는 인사이트로 따로 잡히지 않았는데, 사용자 입력이 없는 로드 트레이스라서 그런 것 같아요.

### 렌더 차단 원인 파고들기

트레이스 결과에 있는 insight set id `NAVIGATION_0`과 인사이트 이름을 넘기면 자세한 분석이 와요.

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

RenderBlocking은 원인으로 `/slow.js`를 지목하고 총 1,803ms가 걸렸다고 보여 줘요. 그런데 예상 절감은 FCP·LCP 137ms로, 실제 차단 시간 1.8초보다 훨씬 작게 나왔어요. 어떻게 계산했는지는 따로 확인하지 않았고요. 숫자보다는 원인 요청을 가리켜 주는 용도로 보는 게 맞겠어요.

### 셸에서 CLI로 같은 일 해 보기

같은 패키지에 든 `chrome-devtools` CLI도 써 봤어요. 첫 명령을 치면 백그라운드 데몬이 떠서 브라우저 상태를 유지하고 `stop`으로 꺼요. CLI는 headless와 isolated가 기본값이에요. README는 `npm -g` 설치를 안내하지만 로컬 `node_modules`에서 `npx`로 실행해도 잘 돌아요.

데몬 소켓은 기본으로 `/tmp/chrome-devtools-mcp-<uid>`에 생기는데, 이번에는 `XDG_RUNTIME_DIR`을 작업 폴더 안의 `rt/`로 바꿔서 돌렸어요.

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

한 세션을 통째로 돌리는 데 5.7초가 걸렸고 출력은 MCP 응답과 같은 텍스트예요. 여기서는 `/api/summary`가 `[pending]`으로 보이는데, 2.2초짜리 응답이 아직 안 끝난 상태라서 그래요. `start`를 칠 때는 브라우저 내용을 MCP 클라이언트에 노출한다는 경고도 같이 찍혀요.

### as-is와 to-be 화면 차이 뽑기

현대화 검증에도 쓸 수 있을지 보려고 레거시 스타일 화면 `asis.html`을 같은 서버에 올려 두고 두 화면을 비교하는 스크립트 `compare-client.mjs`를 하나 더 짰어요. as-is는 1번 탭에, to-be는 `new_page`로 연 새 탭(pageId 2)에 띄웠어요. 아래 두 캡처는 `take_screenshot`이 직접 저장한 파일이에요.

*[그림] as-is 화면. 버튼 3개, 컬럼 5개, 데이터 3건.*

*[그림] to-be 화면. 버튼 1개, 컬럼 4개, 데이터 0건.*

화면마다 `evaluate_script`로 버튼과 컬럼, 행 수를 읽은 다음 콘솔 에러와 실패한 요청까지 모아 비교했어요. 페이지 안에서 돌린 함수는 이거예요.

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

결과는 한 번에 나왔어요. to-be에서는 엑셀 다운로드·인쇄 버튼과 주문일자 컬럼이 빠져 있었고 행 수는 3 대 0이었어요. to-be에만 있는 콘솔 에러 4건과 실패 요청 2건도 함께 잡혔고요. 실행에는 9초가 걸렸어요. 다만 비교 로직은 제가 쓴 짧은 스크립트이고 MCP 도구는 데이터를 모으는 역할만 했어요.

## 써 보니

### 좋았던 점

- 페이지를 열기만 해도 그동안 난 콘솔 에러가 응답에 붙어 와요. 따로 묻지 않아도 문제가 있다는 걸 바로 알 수 있죠.
- 스택 트레이스는 줄과 열까지, 실패한 요청은 응답 본문까지 텍스트로 와서 원인을 끝까지 따라갈 수 있었어요.
- 성능 트레이스를 DevTools Insights 단위로 요약해 주니 LCP와 렌더 차단 요청이 바로 드러났어요.
- 설치는 1초도 안 걸렸고 API 키나 계정도 필요 없었어요. 같은 패키지에 든 CLI를 쓰면 셸에서도 같은 결과를 받을 수 있고요.

### 아쉬웠던 점

- 네트워크 목록에 요청별 소요 시간이 없어서 2.2초 걸린 API는 목록만 봐서는 드러나지 않았어요.
- 입력이 없는 로드 트레이스에서는 450ms 메인 스레드 루프를 따로 잡아내지 않았어요. RenderBlocking이 내놓은 예상 절감 137ms도 실제 차단 시간 1.8초와 차이가 컸고요.
- 출력이 길어요. 성능 트레이스 응답 하나가 122줄이고 기본 33개 도구 정의도 세션마다 컨텍스트에 올라가요. 간단한 작업이라면 도구를 3개로 줄이는 `--slim`이나 카테고리를 끄는 옵션이 있어요.
- 클라이언트가 MCP roots를 알리지 않으면 스크린샷과 트레이스는 OS 임시 폴더에만 저장돼요. 데모 클라이언트에서는 roots로 작업 폴더를 알려 줘서 해결했어요.
- 클론을 직접 빌드하려면 GN과 ninja, gclient로 하는 devtools-frontend 동기화가 필요해서 이번에는 빌드하지 않았어요. 클론 HEAD(b4a7e6b, 11-30)는 1.14.0 이후 커밋이라 실행한 npm 배포본과는 조금 달라요.
- 공식으로 지원하는 브라우저는 Chrome과 Chrome for Testing뿐이에요. 이번에는 설치된 Chrome 158을 headless로 띄워서 창은 열리지 않았어요.

> **주의: 기본값은 안전한 쪽이 아니에요**
>
> 플래그 없이 띄우면 `--headless`가 false라서 Chrome 창이 떠요. 프로필은 `~/.cache/chrome-devtools-mcp/chrome-profile`에 계속 남는데, `--isolated`를 주면 임시 프로필을 써요. Google 사용 통계 수집도 켜져 있는데, 끌 때는 `--no-usage-statistics`를 줘요. 성능 도구는 트레이스 URL을 CrUX API로 보내는데 이건 `--no-performance-crux`로 꺼요. npm 레지스트리에서 새 버전이 나왔는지도 주기적으로 확인하는데, 이건 `CHROME_DEVTOOLS_MCP_NO_UPDATE_CHECKS`로 막아요. 브라우저 내용도 전부 에이전트로 넘어가요. README가 경고하듯 쿠키와 화면 데이터가 MCP 클라이언트에 노출되고 `evaluate_script`로는 임의의 JS까지 실행할 수 있어요. 사내 화면을 다룬다면 위 기능을 모두 꺼 두고 `--no-javascript-evaluation`과 `--allowedUrlPattern`으로 범위를 좁히세요.

## 어디에 써먹을 수 있을까

### 현대화 화면의 as-is/to-be 확인 (데모로 해 봤어요)

에이전트가 레거시 화면과 새 화면을 같은 브라우저에 띄워 놓고 버튼·컬럼·건수 차이와 to-be에서만 나는 콘솔 에러, 실패한 API를 찾아요. 데모의 두 화면에서는 빠진 버튼 2개와 빠진 컬럼 1개, 500 API, TypeError를 한 번에 뽑아냈어요. 다만 정해진 시나리오를 되풀이해 비교하는 일이라면 Playwright 스크립트가 더 빠르고 재현하기도 쉬워요. 이 도구는 차이를 찾은 다음 콘솔이나 응답 본문, CSS를 뒤져 원인을 파고들 때 쓰는 편이 맞고요. 실제 업무 화면은 로그인이 필요하니 `--userDataDir`나 `--browserUrl` 설정이 더 있어야 할 거예요. 이 부분은 해 보지 않았어요.

### 에이전트에게 FE 버그 원인 찾기 맡기기 (스크립트로 같은 호출을 해 봤어요)

"주문 목록이 안 나와" 같은 증상만 알려 줘도 에이전트가 페이지를 열어 콘솔 에러와 스택 트레이스, 실패한 요청의 응답 본문을 직접 읽을 수 있어요. 이번 데모에서도 500 응답부터 `renderRows`의 TypeError까지 이어지는 흐름이 도구 응답만으로 드러났고요. 코드를 고친 뒤 다시 열어서 에러가 사라졌는지 확인하는 반복까지는 아직 아이디어예요.

### 화면 로딩 성능 점검 (해 봤어요)

성능 트레이스 한 번으로 LCP와 렌더 차단 요청을 찾아냈어요. `emulate`로 CPU나 네트워크를 느리게 걸어 놓고 재 보거나 화면 전환 전후를 비교하는 건 아직 아이디어예요. 사내 URL이 CrUX API로 새 나가지 않도록 `--no-performance-crux`는 꼭 켜 두세요.

### 스타일이 깨진 원인 찾기 (아이디어)

`get_css_styles`는 스냅샷 uid로 요소를 골라 계산된 스타일과 매칭된 규칙, 덮어써진 선언, CSS 변수 값을 돌려줘요. 새 스택으로 옮긴 화면에서 간격이나 폰트가 달라졌을 때 어느 규칙이 이겼는지 에이전트가 확인할 수 있을 거예요. 이번에는 호출해 보지 않았어요.

### 배포 전 스모크 체크 (CLI는 해 봤고, CI 연동은 아이디어)

`chrome-devtools` CLI로 페이지 열기와 실패 요청 목록, 스크린샷까지 셸 스크립트 하나에 담아 돌렸어요. 배포 전에 주요 화면의 콘솔 에러와 실패 요청을 훑어보는 데 쓸 수 있어요. `--output-format=json`을 주면 결과를 기계가 읽기 좋은 형태로 받을 수도 있고요.

## 마치며

chrome-devtools-mcp를 붙이면 사람이 DevTools에서 보던 것을 에이전트가 텍스트로 읽어 가요. 일부러 심어 둔 404와 500, TypeError, 렌더 차단 스크립트는 도구 호출 몇 번 만에 다 찾았지만 느린 API와 메인 스레드 루프는 놓쳤어요. FE 버그 원인 찾기나 as-is/to-be 화면 확인을 에이전트에게 맡기고 싶은 FE 개발자라면 써 볼 만해요. 다만 기본값 그대로 쓰지 말고 플래그부터 챙기세요.

Claude Code라면 아래 명령으로 이 프로젝트에만 등록할 수 있어요. 창 없이 임시 프로필로 띄우고 통계와 CrUX는 끈 설정이에요. 공식 문서 `docs/client-configurations.md`에 위에서 확인한 플래그를 더한 명령인데, 이번에 직접 실행하지는 않았어요. 옵션을 붙일 때는 `--` 뒤에 서버 명령을 써요.

```
claude mcp add chrome-devtools --scope project -- \
  npx -y chrome-devtools-mcp@latest --headless --isolated \
  --no-usage-statistics --no-performance-crux
```

공식 문서의 기본 명령은 `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`예요. 스킬까지 같이 받고 싶다면 Claude Code 안에서 플러그인으로 설치하면 돼요.

```
/plugin marketplace add ChromeDevTools/chrome-devtools-mcp
/plugin install chrome-devtools-mcp@chrome-devtools-plugins
```

Cursor에서는 `Cursor Settings → MCP → New MCP Server`로 추가하거나 프로젝트의 `.cursor/mcp.json`에 넣어요. 모든 프로젝트에 공통으로 쓰려면 `~/.cursor/mcp.json`에 넣으면 되고요.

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

등록하고 나면 README의 첫 프롬프트처럼 "Check the performance of https://developers.chrome.com"을 시켜 보면 돼요. 로그인된 화면을 봐야 한다면 `--isolated` 대신 `--userDataDir`를 주거나, 이미 띄워 둔 Chrome에 붙는 `--browserUrl`을 써요. 이 방법은 이번에 해 보지 않았어요.

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Google Chrome 158.0.8127.37, chrome-devtools-mcp 1.14.0, @modelcontextprotocol/sdk 1.32.2, 캡처용 uv + playwright 1.63.0 |
| 설치·첫 실행까지 | 약 2분 (설치 709ms, 클라이언트 1회 실행 13~14초) |
| 라이선스 · 스타 | Apache-2.0 · ★ 60,023 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/chrome-devtools-mcp` (19MB). 작업 폴더 `~/Desktop/Dev/OSS/work/chrome-devtools-mcp`는 42MB, 그중 node\_modules 39MB |
| 폴더 밖에 남은 것 | `~/.npm` 캐시. `~/.cache/chrome-devtools-mcp/latest.json`(20B, 업데이트 확인 결과)이 처음 `--help`를 칠 때 생겼고, 정리하면서 지웠어요. `--isolated` 임시 프로필은 브라우저가 닫히며 자동으로 지워졌어요. `$TMPDIR/com.google.Chrome.chrome_chrome_url_fetcher_.KRfn19`(빈 폴더)가 CLI 실행 시각(16:15)에 생겼는데, 다른 분석이 동시에 돌고 있어 출처를 확정하지 못해 남겨 뒀어요. |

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
