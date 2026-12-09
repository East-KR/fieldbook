---
name: msw
description: MSW(Mock Service Worker, mswjs/msw) v3. 브라우저에서는 서비스 워커, Node·Vitest에서는 인터셉터로 요청을 네트워크 층에서 가로채 정해 둔 응답을 주는 API 목킹 라이브러리. 백엔드 없이 오류·로딩·빈 목록 화면을 재현할 때, 에이전트에게 상태 검증을 맡길 때 MSW를 권한 세션과 안내 없는 세션의 비교, `npx msw init`이 public에 쓰는 파일, v3 Vite 플러그인(`msw/vite`), v2→v3에서 조용히 무시되는 옵션 이름, as-is(XHR)/to-be(fetch)에 같은 응답 주기를 볼 때 읽는다.
aliases: ["msw", "MSW", "Mock Service Worker", "mswjs", "mswjs/msw", "목 서비스 워커", "API 목킹", "API mocking", "API 모킹", "mockServiceWorker.js", "npx msw init", "msw init", "msw/vite", "virtual:msw", "setupWorker", "setupServer", "msw/browser", "msw/node", "msw/http", "HttpResponse", "onUnhandledFrame", "onUnhandledRequest", "msw.workerDirectory", "defineNetwork", "@mswjs/interceptors", "msw v3", "msw 3.0.8"]
metadata:
  type: tool
  repo: mswjs/msw
  homepage: https://mswjs.io
  license: MIT
  tags: [AI×FE, 테스트, React, 레거시 현대화]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-msw, 2026-12-09-claw-code]
  goals: [fe-qa, dev-workflow, legacy-modernization]
  use_when: "백엔드 없이 화면의 오류·느린 응답·빈 목록 상태를 만들고 확인할 때, 그리고 개발 모드·Vitest가 같은 응답 정의를 쓰게 하고 싶을 때. 가짜 응답이 브라우저 네트워크 기록에 남아(서비스 워커) Playwright·DevTools로 확인하는 에이전트에게 보인다. 에이전트 과제에 MSW를 권하자 목업 층이 표준 도구로 남고 코드가 129줄 적었다(1회). as-is(XHR)·to-be(fetch) 화면에 같은 응답을 줄 때(데모)."
  avoid_when: "화면 상태 처리 품질 자체를 올리려는 목적만일 때(안내 없는 세션도 같은 7가지 브라우저 확인을 통과했다, 1회). 의존성을 늘리기 싫은 작은 프로젝트(테스트까지 갖추면 개발 의존성 5개, node_modules 39MB→85MB). Node 22 미만·CJS 전용 프로젝트(v3는 ESM 전용, Node 22+, 문서 기준). E2E 한 곳에서만 응답을 바꾸면 되는 경우(Playwright `page.route`로 충분했다)."
  install_risk: low
  cost: "설치 3초(49 packages, msw 3.9MB + @mswjs 2.2MB), 워커 파일 17,333바이트. 에이전트 비교(2턴 합, 각 1회): MSW 권함 604.2초·도구 48회, 안내 없음 529.9초·26회. 둘째 턴은 v3 소스 읽기 때문에 390.6초 대 223.9초"
  evidence: one-run
---

## Current picture

- MSW는 요청을 앱 안에서 가짜 함수로 바꾸지 않고 네트워크 층에서 가로챈다. 브라우저는 같은 출처에 등록한 서비스 워커(`mockServiceWorker.js`)가, Node는 `@mswjs/interceptors`가 받고, 핸들러(`http.get(...)`, `HttpResponse.json(...)`)는 두 곳에서 같다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 이번에 본 버전은 v3.0.8(2026-11-26, 커밋 0f87d46, MIT, 별 18,373). v3.0.0(2026-09-28)은 ESM 전용, 최소 Node 22, `onUnhandledRequest`→`onUnhandledFrame`, Vite 플러그인 `msw/vite` 추가가 핵심이다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 설치 스크립트와 텔레메트리는 없었다. v2.15.0까지 있던 `postinstall`(워커 재복사)이 v3에서 빠졌고, 브라우저 실행에서 localhost 밖 요청은 0건이었다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 고정 배열 예제를 `/api/orders`를 부르게 바꾸고 MSW로 다섯 응답을 주자, 상태 처리 없는 원래 화면의 문제 네 가지(대기 중 "0건", 500에서 하얀 화면, 빈 목록 "0건", 처리 안 된 네트워크 오류)가 백엔드 없이 드러났다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 에이전트 비교(같은 모델 하위 세션 둘, 각 1회, Agent 도구로 흉내): MSW를 권한 A와 안내 없는 B 모두 같은 상태 처리를 했고, 운영 빌드에 Playwright `page.route`로 준 7가지 확인을 둘 다 통과했다. 차이는 목업 층이었다. A는 `msw/node` 테스트 + `msw/vite` 개발 목업, B는 jsdom 하나와 손으로 만든 확인 스크립트·`fetch` 바꿔 끼우기(110줄). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 가장 중요한 주의점: v2 옵션 이름 `onUnhandledRequest`는 v3에서 오류도 경고도 없이 무시된다. MSW 세션 A도 첫 턴 테스트에 이 이름을 남겨 "목업 없는 요청은 실패" 장치가 꺼져 있었다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `npx msw init public` 방식은 `dist/mockServiceWorker.js`(17,333바이트)를 운영 결과물에 남긴다. `msw/vite` 플러그인 방식은 남기지 않았다. [source: 2026-12-04-msw | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Agent comparison, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 에이전트에게 MSW를 권해도 화면 상태 처리 결과는 같았다: A·B 모두 `fetchOrders`가 2xx 아님·형식 오류에 예외를 던지고, `loading/error/ready` 상태, `AbortController`, "다시 시도", 검색 결과 없음 안내까지 넣었고, 운영 빌드 7가지 브라우저 확인(정상, 빈 목록, 500, 빈 본문 502, 네트워크 끊김, 응답 보류, 500 뒤 다시 시도)을 둘 다 통과했다(1회). [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) MSW가 바꾼 것은 목업 층의 재사용과 관찰 가능성이다: A의 개발 모드 테스트 8개는 개발 모드와 같은 핸들러와 `virtual:msw`를 Vitest에서 썼고, 가짜 응답이 브라우저 네트워크 기록에 `500(SW)`처럼 남았다. B의 개발 목업과 확인 스크립트의 가짜 `fetch`는 서로 다른 구현이고, 가짜 응답은 네트워크 기록에 보이지 않았다(1회). [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) 비용은 엇갈렸다: A가 코드를 129줄 덜 썼지만(코드 줄 402 대 531) 개발 의존성은 5개 대 1개, node_modules 85MB 대 64MB였다. 두 턴 합 A 604.2초·48회, B 529.9초·26회. A의 둘째 턴 32회 중 9회가 v3 소스(`msw/vite`, `defineNetwork`, 프레임) 읽기였다(1회). [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) 새 메이저 버전 위험이 실제로 나왔다: 모델이 v2 문법을 기억해 `onUnhandledRequest: 'error'`를 남겼고, v3는 이를 무시해 목업 없는 요청이 실제 네트워크로 나갔다(`ECONNREFUSED`). 에이전트에게 MSW를 시킬 때는 버전과 `onUnhandledFrame`을 함께 알려 줄 것. [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) 브라우저 QA 도구와는 보완 관계다: [[playwright-cli]]·[[chrome-devtools-mcp]] 같은 브라우저 도구로 화면을 볼 때 MSW의 가짜 응답은 서비스 워커 응답으로 보인다. 정해진 E2E 시나리오에서 응답만 바꾸려면 Playwright `page.route`로도 충분했다(이 글의 7가지 확인). [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) 레거시 현대화: 서비스 워커가 XHR도 가로채 as-is(XHR) 흉내와 to-be(fetch)에 같은 응답을 줬고, 빈 목록·오류 안내 차이를 끌어냈다(같은 Vite 서버의 데모). 실제 레거시 서버는 같은 출처 제약 때문에 확인 필요. [[legacy-modernization]] [source: 2026-12-04-msw | as-of: 2026-12-04]
- (판정) install_risk low: 설치 스크립트·텔레메트리 없음, 프로젝트 안에서 끝난다. 다만 `npx msw init --save`가 package.json을 다시 쓰고(끝 줄바꿈 사라짐), `public/` 워커가 운영 `dist`에 복사되며, `--save` 없이 입력 없는 셸에서 돌리면 `ExitPromptError`가 나지만 종료 코드는 0이다. 주의점 번호: [[cautions-low-2]] 424번(v3에서 무시되는 `onUnhandledRequest`), 425번(운영 `dist`의 워커, 종료 코드 0). [source: 2026-12-04-msw | as-of: 2026-12-04]

## What it is

- 레포 mswjs/msw, npm `msw` 3.0.8: 압축 해제 3,453,681바이트, 파일 258개, 의존성 12개(`@mswjs/interceptors`, `@msw/url`, `@inquirer/confirm`, `yargs`, `tough-cookie` 등). 클론 6.9MB. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 진입점: `msw`(핸들러·`HttpResponse`·`delay`), `msw/browser`(`setupWorker`), `msw/node`(`setupServer`), `msw/vite`(플러그인), `msw/http`, `msw/graphql`, `msw/ws`, `msw/sse`, `msw/utils/*`, `msw/experimental`(`defineNetwork`), `msw/mockServiceWorker.js`. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 마이그레이션 문서(2.x→3.x)는 `http`·`HttpResponse`를 `msw/http`, `delay`를 `msw/utils/delay`에서 가져오라고 하지만 3.0.8의 루트 `msw`도 여전히 내보낸다(세션 A와 데모에서 `from 'msw'`로 동작). [source: 2026-12-04-msw | as-of: 2026-12-04]
- v3 그 밖의 변경(릴리스 노트): `msw/native` 제거, TypeScript 5.9 이상, `worker.stop()` Promise, 이미 시작한 인스턴스에 `listen()`/`start()` 다시 부르면 throw, Node에서 쿠키 관리 중단, 테스트 러너의 가짜 타이머를 우회하지 않음, 페이지 이동·폼 제출 가로채기, GraphQL 구독. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `msw/vite` 플러그인: 개발 서버 미들웨어로 `/mockServiceWorker.js`를 `service-worker-allowed: /`, `cache-control: no-cache`로 내주고, `virtual:msw`가 클라이언트에는 `msw/browser`, 서버 소비자(Vitest 등)에는 `msw/node` 네트워크를 준다. `mode: 'auto'`에서는 `virtual:msw`를 쓴 번들에만 워커를 내보낸다(코드). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 공식 브라우저 통합 문서(2026-12-04)는 `npx msw init <PUBLIC_DIR> --save`와 `setupWorker`만 안내하고 Vite 플러그인은 다루지 않았다. 성공하면 콘솔에 `[MSW] Mocking enabled.`가 찍힌다. [source: 2026-12-04-msw | as-of: 2026-12-04]

## How to run

- 설치(동작 확인): `npm install -D --ignore-scripts msw@3.0.8` 3초, 49 packages, 가짜 HOME. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `npx msw init public --save`: `public/mockServiceWorker.js`(17,333바이트, 600줄, `PACKAGE_VERSION = '3.0.8'`, `INTEGRITY_CHECKSUM`)를 복사하고 package.json에 `"msw": { "workerDirectory": ["public"] }`를 쓴다. 패키지를 올리면 워커 파일도 다시 복사해야 한다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 브라우저: `if (import.meta.env.DEV) { const { worker } = await import('./mocks/browser.js'); await worker.start({ onUnhandledFrame: 'bypass' }) }` 뒤에 렌더. 시나리오는 주소 `?scenario=`로 골랐다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- Vite 플러그인: `plugins: [react(), msw()]` + `const { network } = await import('virtual:msw'); network.configure({ handlers }); await network.enable()`. `public/` 없이 같은 다섯 시나리오 결과가 나왔다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- Node: `setupServer(...handlers)`, `server.listen({ onUnhandledFrame: 'error' })`, 시나리오마다 `server.use(...)`, `server.resetHandlers()`. 순수 Node에서는 핸들러 경로를 `'*/api/orders'`나 절대 주소로 써야 맞았다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 시나리오 핸들러 예: `HttpResponse.json({ orders: [] })`, `HttpResponse.json({...}, { status: 500 })`, `await delay(3000)`, `HttpResponse.error()`, 끝없는 로딩은 `delay('infinite')`(세션 A). [source: 2026-12-04-msw | as-of: 2026-12-04]

## Observed results

- 원래 화면(상태 처리 없음)에 MSW 다섯 응답: ok 10행, slow 0.9초에 "0건" 뒤 10건, error 빈 화면 + `pageerror: Cannot read properties of undefined (reading 'filter')`, empty "0건"과 머리글만, network "0건" + `pageerror: Failed to fetch`. 응답은 Playwright에서 `from_service_worker=True`. [source: 2026-12-04-msw | as-of: 2026-12-04]
- Node 데모: ok 200 10건 22ms, empty 200 0건 6ms, error 500 4ms, network `fetch failed` 39ms, slow 200 10건 3,004ms. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 운영 빌드: 두 방식 모두 JS 번들 221.32kB에 MSW 흔적 0. `public/` 방식만 `dist/mockServiceWorker.js` 17,333바이트가 남았다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 옵션 이름 비교: `{"onUnhandledRequest":"error"}` → `[MSW] Warning`, 요청이 실제로 나가 `ECONNREFUSED`. `{"onUnhandledFrame":"error"}` → `[MSW] Error`, `Cannot bypass a request when using the "error" strategy for the "onUnhandledFrame" option.` [source: 2026-12-04-msw | as-of: 2026-12-04]
- 레거시 흉내: 같은 핸들러로 `legacy.html`(XHR)과 React 화면(fetch)을 열자 ok·empty·error 모두 행과 첫 주문번호가 같았고, 안내는 as-is "조회된 자료가 없습니다."/"조회 실패 (500)" 대 to-be "0건"/빈 화면으로 달랐다. XHR 응답도 `sw=True`. [source: 2026-12-04-msw | as-of: 2026-12-04]

## Agent comparison

- 준비: 공통 예제(`order-admin`)를 `/api/orders`를 부르게 바꾼 커밋 aa7051b(5개 파일 +25/−5, 상태 처리 없음, `/api` 프록시 대상 서버 없음)를 중립 이름 폴더 두 곳(`work/_arms/m4e62g` A, `work/_arms/jkvp7d` B)에 복사했다(끝난 뒤 `work/msw/arms/a-msw`, `arms/b-plain`으로 옮김). 세션 규칙은 스킬 글과 같다(dev 서버·브라우저·git 금지, `npx vite build`로 확인). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 과제: "오류·로딩·빈 목록 세 가지 상태를 화면에서 처리하고, 각 상태가 실제로 제대로 보이는지 확인해 주세요." A에만 "API 응답을 흉내 낼 때는 MSW(...)를 쓰는 걸 권해요." 둘째 턴 개발자 답(같음): 타임아웃은 빼고, 개발 모드에서 브라우저로 네 상태를 골라 볼 수 있게, 운영 빌드에는 넣지 말 것. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 첫 턴: A 213.6초·16회·83,658토큰, B 306.0초·16회·83,084토큰. 둘 다 확인 코드를 원래 코드에 먼저 돌려 실패를 봤다(A 9개 중 8개, B 9개 모두). A는 `msw/node` + Vitest + Testing Library 테스트 9개(153줄), B는 jsdom + 손으로 만든 확인 스크립트(259줄). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 둘째 턴: A 390.6초·32회·147,711토큰, B 223.9초·10회·113,117토큰. A는 `msw/vite` + `virtual:msw`, `?mock=ready|loading|error|empty|off`(기본 목업 켬), 선택 막대, 테스트 8개 추가(총 17개, 0.8초). B는 `globalThis.fetch`를 감싼 `src/dev/ordersMock.js`(110줄), `?mock=ok|loading|error|empty`(기본 실제 API), 선택 패널, 확인 8개 시나리오 추가(총 17개 시나리오·49개 확인, 2초). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 크기: A +502/−36(코드 줄 402), 새 개발 의존성 5개, node_modules 85MB. B +616/−26(코드 줄 531), 새 개발 의존성 1개(jsdom), 64MB. 원래 39MB. [source: 2026-12-04-msw | as-of: 2026-12-04]
- A는 답에서 `msw init public/` 방식이 운영 `dist`에 워커를 복사한다는 이유로 Vite 플러그인을 골랐다고 했다. 운영 빌드는 둘 다 파일 3개, 목업 흔적 0(JS A 222.44kB, B 222.84kB). [source: 2026-12-04-msw | as-of: 2026-12-04]
- A의 남은 문제: 첫 턴 `App.test.jsx`의 `onUnhandledRequest: 'error'`(v2 이름)가 그대로라 장치가 꺼져 있었다. 첫 턴 상태 테스트 9개는 `src/mocks/handlers.js`를 쓰지 않고 자체 핸들러를 들고 있다. jsdom 주소를 `http://127.0.0.1:2/`로 둬 새는 요청이 다른 로컬 서버에 닿지 않게 했다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- B는 영어로, A는 한국어로 답했다(세션 규칙 영어, 과제 한국어). 두 세션 모두 실제 브라우저로 보지 못했다고 밝혔고, 프로젝트 밖 파일 접근과 다른 스킬 호출은 없었다. [source: 2026-12-04-msw | as-of: 2026-12-04]

## Limits and gotchas

- v2→v3 옵션 이름: `onUnhandledRequest`는 v3에서 무시된다(JS에서는 아무 신호 없음). `onUnhandledFrame`을 쓴다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 순수 Node에서 상대 경로 핸들러(`'/api/orders'`)는 맞지 않아 요청이 그대로 나간다. jsdom·브라우저는 `location` 덕분에 맞는다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `npx msw init public`(`--save` 없음)은 복사 뒤 질문에서 입력 없는 셸이면 `ExitPromptError: User force closed the prompt with 0 null`을 찍고 종료 코드 0으로 끝난다. `--save`는 package.json 끝 줄바꿈을 없앤다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `public/` 워커는 Vite 빌드 때 `dist/`로 복사된다. `msw/vite` 플러그인 또는 배포 단계 제외로 피한다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `HttpResponse.error()`일 때 MSW 콘솔 로그는 `GET /api/orders (200 OK)`와 빈 본문으로 찍혔지만 페이지는 `Failed to fetch`를 받았다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 개발 모드 `StrictMode`에서는 요청이 두 번 가고 MSW 로그도 두 번 찍힌다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 서비스 워커는 같은 출처에서만 등록된다. 다른 서버의 실제 레거시 화면에 붙이려면 그 서버에 워커 파일과 MSW(번들러 없이는 `lib/iife/index.js`, 833KB)를 넣어야 한다(추정, 해 보지 않음). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 새 메이저 버전이라 모델이 API를 모른다: 세션 A는 둘째 턴 도구 호출 32회 중 9회를 `node_modules/msw` 소스 읽기에 썼다. [source: 2026-12-04-msw | as-of: 2026-12-04]

## Security and privacy

- npm 패키지 3.0.8에 설치 스크립트가 없다. v2.15.0의 `postinstall`(`msw.workerDirectory`로 워커 복사)은 v3에서 빠졌다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 소스(`src`, `cli`, `config`)의 바깥 주소는 문서 링크와 테스트 주소뿐이고 텔레메트리·분석 코드는 없었다. headless 실행에서 localhost 밖 요청 0건. CLI는 문서 주소(`https://mswjs.io/docs/quick-start`)를 출력만 한다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- `npx msw init --save`는 package.json을 다시 쓴다. 가짜 HOME에는 npm 자체의 update-notifier·로그만 생겼다. [source: 2026-12-04-msw | as-of: 2026-12-04]

## Use cases

- 백엔드보다 먼저 화면 만들기: 응답 예시를 핸들러로 옮기고 주소로 정상·느림·오류·빈 목록을 오간다. 두 세션이 만든 개발 모드가 그 모양이다(해 봄). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 에이전트에게 상태 검증 맡기기: 과제에 MSW와 버전(v3, `onUnhandledFrame`)을 적어 주면 표준 도구로 오류 종류를 늘린다(해 봄, 버전 안내는 아이디어). [source: 2026-12-04-msw | as-of: 2026-12-04]
- as-is/to-be 비교에 같은 응답 주기: 정상 데이터뿐 아니라 빈 목록·오류·느린 응답을 두 화면에 똑같이 줘 예외 화면 차이를 뽑는다(데모, 실제 레거시 서버는 아이디어). [source: 2026-12-04-msw | as-of: 2026-12-04]
- (아이디어) 핸들러 파일 하나를 Storybook 스토리, Vitest, Playwright 시나리오가 함께 쓴다. 이번에는 Vitest와 개발 모드까지만 같이 썼다. [source: 2026-12-04-msw | as-of: 2026-12-04]

## Related

- [[playwright-cli]], [[chrome-devtools-mcp]]: 화면을 보는 브라우저 도구. MSW 응답은 서비스 워커 응답으로 네트워크 기록에 보인다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[legacy-modernization]]: as-is/to-be에 같은 응답을 주는 단계. [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[storybook]], [[playwright-test]]: 같은 묶음(주류 기준 도구)의 다른 글. 핸들러를 나눠 쓰는 건 아이디어 단계. [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[claw-code]]: 같은 패턴을 모델 API에 쓴 사례. 목 서버가 프롬프트의 `PARITY_SCENARIO:` 표시와 대화 속 `tool_result` 유무로 응답을 고르고, 진짜 `claw` 실행 파일을 깨끗한 환경에서 돌려 출력·디스크·요청 수를 검사한다. LLM 기능 E2E 테스트에 옮기는 건 아이디어. [source: 2026-12-09-claw-code | as-of: 2026-12-09]
