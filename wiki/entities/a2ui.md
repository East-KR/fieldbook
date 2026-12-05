---
name: a2ui
description: 에이전트가 코드 대신 컴포넌트 목록과 데이터를 JSON으로 보내면 앱이 카탈로그에 등록된 컴포넌트로만 그리는 프로토콜과 렌더러 묶음. A2UI 메시지 형식, 렌더러, 키 없이 돌린 방법, A2A 왕복, 주의점이 필요할 때 읽는다.
aliases: ["A2UI", "Agent-to-UI", "a2ui-project/a2ui", "@a2ui/web_core", "@a2ui/react", "에이전트 UI 프로토콜", "generative UI", "제너레이티브 UI", "A2UI Explorer", "A2UI Composer", "a2ui-composer", "a2ui-web-core"]
metadata:
  type: protocol
  repo: a2ui-project/a2ui
  homepage: https://github.com/a2ui-project/a2ui
  license: Apache-2.0
  tags: [AI×FE, 에이전트 UI, A2A, React, Lit]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-01-a2ui, 2026-12-01-qmd, 2026-12-05-json-render]
---

## Current picture

- A2UI는 에이전트가 `createSurface`, `updateComponents`, `updateDataModel` 같은 JSON 메시지만 보내고, 앱은 카탈로그에 등록된 컴포넌트로만 화면을 그리는 프로토콜과 렌더러 묶음이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 분석 버전은 780bb6f (2026-11-30), 스펙 v1.0, `@a2ui/react` 0.16.1이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 모델 키 없이 Explorer, 스크립트 테스트 에이전트(`e2e/`), Composer Theater로 JSON → React·Lit 화면, 폼 바인딩, `@checks` 검증, A2A 3턴 왕복까지 돌았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 모델 연동(공식 퀵스타트, `restaurant_finder`)과 Composer의 Create는 `GEMINI_API_KEY` 또는 OpenAI 키가 필요해 건너뛰었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- React와 Lit 캡처 6장이 파일 해시까지 같았다. 둘 다 `@a2ui/web_core`의 같은 웹 컴포넌트 카탈로그를 마운트하기 때문이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 설치는 2,111개 패키지 +1.69 GiB, 46.8초, 클론은 4.9GB, `~/.yarn/berry`에 1.7GB가 폴더 밖에 남는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 가장 중요한 주의점: 버튼 `action` context와 `sendDataModel: true` 화면의 `a2uiRendererDataModel`로 화면 값(비밀번호 포함)이 에이전트에 그대로 간다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 스펙이 v0.8 → v0.9 → v0.9.1 → v1.0으로 자주 바뀌었고 Composer Theater는 아직 v0.8 데이터를 쓴다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

다른 섹션: What it is, Message format, Renderers, Generative UI, How to run, CopilotKit and Composer, A2A exchange, Data binding and validation, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## What it is

- 에이전트는 어떤 컴포넌트를 어떻게 놓고 어떤 값을 채울지만 JSON으로 말하고, 그리는 일은 앱이 미리 등록한 컴포넌트가 맡는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 모델이 만든 HTML/JS를 실행하는 대신 데이터를 보내는 방식이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[ag-ui]]와의 관계: 프로토콜 문서(`specification/v1_0/docs/a2ui_protocol.md`)는 A2UI를 전송과 무관한 "무엇을 그릴지" 메시지 형식으로 두고 AG-UI를 표준 전송 바인딩 중 하나로 소개한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 전송은 [[a2a]], [[mcp]], SSE, WebSocket으로도 가능하다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 연동 가이드에 따르면 CopilotKit 런타임에서 A2UI를 켜면 A2UI 화면이 AG-UI 이벤트에 실려 간다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 레포는 `a2ui-project/a2ui`, 라이선스 Apache-2.0, 스타 19,126(2026-12-01)이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Message format

- `createSurface`가 그릴 영역(surface)을 만든다. `updateComponents`가 컴포넌트를 보내고 `updateDataModel`이 값을 채운다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 컴포넌트는 중첩하지 않고 `id`를 붙여 평평하게 나열한다. 트리는 `children`에 다른 컴포넌트 id를 적어 만든다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 단일 자식 컴포넌트(`Card`)는 `child`에 id를 적는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 같은 id를 다시 보내면 그 컴포넌트만 교체된다. 예: `left_panel`만 다시 보내면 왼쪽 자리표시자만 카드로 바뀐다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 구조와 데이터를 따로 보낼 수 있다. `List`의 `children`을 `{"path": "/logs", "componentId": "log_template"}`로 묶으면 `/logs`가 비어 있는 동안 리스트가 비고, `updateDataModel`로 채우면 줄이 나타난다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 값 바인딩은 `{"@path": "/username"}` 형태다. 템플릿 안에서는 `{"@path": "message"}`처럼 항목 기준 상대 경로를 쓴다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 함수 호출은 `{"@call": "formatDate", "args": {...}}` 형태이고 렌더러가 계산한다. 에이전트가 "Mon, Dec 15" 같은 문자열을 만들지 않는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 버튼은 `action.event`에 `name`과 `context`를 가진다. `context` 안의 `@path`는 클릭 때 실제 값으로 풀린다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- v1.0 메시지는 `{"version": "1.0", "updateComponents": {"surfaceId": ..., "components": [...]}}` 모양이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 컴포넌트 예: `Column`, `Row`, `Text`(`variant`: caption, body; markdown), `Card`, `List`, `TextField`, `DateTimeInput`(`enableDate`, `enableTime`), `Button`(`variant: primary`). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `Column`/`Row`는 `weight`, `align` 속성을 쓴다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 메시지는 카탈로그 스키마로 검증된다는 것이 README의 설명이다. was 카탈로그에 없는 컴포넌트 미시험 until 2026-12-05, per json-render 보강; 아래 비교에서 기본 설정 허용·strict 거절을 확인했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 렌더러가 보내는 요청 메타데이터에 `a2uiRendererCapabilities`로 `supportedCatalogIds`를 실어 어떤 카탈로그를 지원하는지 알린다. 기본 카탈로그 id는 `https://a2ui.org/specification/v1_0/catalogs/basic/catalog.json`이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- v0.8 형식은 `beginRendering`, `surfaceUpdate`를 쓰며 deprecated다. v1.0과 메시지 이름이 다르다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Renderers

- `@a2ui/web_core`가 메시지를 받아 상태를 만들고 React·Lit·Angular·Flutter·SwiftUI·Compose용 어댑터가 그린다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 이번에 확인한 렌더러는 React와 Lit(웹)뿐이다. Angular, Flutter, SwiftUI, Compose는 돌려 보지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- v1.0 기본 카탈로그는 `@a2ui/web_core` 안의 웹 컴포넌트로 들어 있다(`a2ui-basic-column`, `a2ui-basic-text`, `a2ui-basic-row`, `a2ui-card`, `a2ui-list`). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Lit 렌더 DOM에는 `local-gallery`, `a2ui-surface`와 `a2ui-basic-column`, `a2ui-basic-text`, `a2ui-basic-row`, `a2ui-card`, `a2ui-list` 커스텀 엘리먼트가 있었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- A2UI Lit Explorer(`typescript/renderers/lit/a2ui_explorer`)는 React와 같은 `@a2ui/web_core` 웹 컴포넌트 카탈로그를 마운트해서 캡처 6장이 파일 해시까지 같았다. 빌드 4.8초. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 어댑터는 얇고 화면 모양은 카탈로그와 `--a2ui-color-*`, `--a2ui-spacing-*` 같은 `--a2ui-*` CSS 변수가 정한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `@a2ui/react` 0.16.1은 `MessageProcessor`와 `<A2uiSurface surface={s} />`로 surface를 그린다. 카탈로그 컴포넌트는 `createComponentImplementation`으로 등록한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- React 통합: `MessageProcessor([basicCatalog], action => sendToAgent(action))`, `processor.processMessages(messages)`, `processor.model.surfacesMap.values()`, 각 surface를 `<A2uiSurface surface={s} />`로 그린다. 버튼 액션은 생성자 두 번째 인자 콜백으로 받는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- import 경로: `@a2ui/web_core`, `@a2ui/web_core/catalogs/basic/v1`, `@a2ui/react`. 이 코드 자체는 실행하지 않았지만 e2e 셸(`e2e/web/src/react-shell.tsx`, `a2a-session.ts`)이 같은 구조로 돌았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 자체 컴포넌트는 Zod 스키마 + 구현으로 카탈로그에 넣는다(`createComponentImplementation(MyProfileApi, ({props}) => <MyCard {...props} />)`). 커스텀 카탈로그는 Explorer 소스(`custom-slider.tsx`)로 구조만 확인했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Text의 markdown을 쓰려면 `@a2ui/markdown-it`를 연결해야 한다. Explorer에는 연결되어 있고 e2e 셸에는 없다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- A2UI React Explorer 프로덕션 번들은 min 1,339.68 kB(gzip 379.76 kB)로 Vite 500 kB 청크 경고가 났다. MCP 카탈로그 등을 함께 실은 값이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Generative UI

- A2UI는 에이전트가 HTML/JS 대신 컴포넌트 목록과 데이터 JSON을 보내고 앱이 미리 등록한 카탈로그 컴포넌트로만 그리는 방식의 선언형 generative UI 구현이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 모델 키 없이 스크립트 에이전트로 JSON → 화면, 폼 바인딩, `@checks` 검증, 액션 왕복을 확인했다. 실제 모델 생성 품질은 확인하지 못했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## How to run

키 없이 동작한 명령이다. 필요한 것은 Node 20.11+와 corepack(yarn 4.13)이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

- 설치: `git clone --depth 1 https://github.com/a2ui-project/a2ui.git` 후 `YARN_ENABLE_GLOBAL_CACHE=false corepack yarn install --mode=skip-build`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `--mode=skip-build`는 `@a2ui/react` devDependency인 puppeteer 25의 설치 스크립트(Chrome을 `~/.cache/puppeteer`에 받음)를 끄기 위해 썼고, 이후 데모는 모두 정상 동작했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `corepack yarn install --mode=skip-build`로 서드파티 설치 스크립트를 끄고 설치해도(`corepack enable` 불필요) a2ui 데모는 모두 정상 동작했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `.yarnrc.yml`의 `@a2ui` 스코프는 인증이 필요한 Google Artifact Registry를 가리키지만 레포 안에서는 워크스페이스로 연결되어 토큰 없이 설치가 끝났다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 환경 변수: `YARN_ENABLE_GLOBAL_CACHE=false YARN_ENABLE_TELEMETRY=0 COREPACK_ENABLE_DOWNLOAD_PROMPT=0`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- React Explorer 빌드: `corepack yarn workspace @a2ui/react-explorer build`. wireit가 `web_core`, `markdown-it`, `react`, MCP 카탈로그를 함께 빌드한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- React Explorer 실행: `cd typescript/renderers/react/a2ui_explorer && corepack yarn vite --port 5420 --strictPort --host 127.0.0.1`, 열기 `http://127.0.0.1:5420/?version=v1.0#flight-status`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Lit Explorer: `corepack yarn workspace @a2ui/lit-explorer build` 후 `typescript/renderers/lit/a2ui_explorer`에서 같은 vite 명령(포트 5421), URL은 `?version=1.0#<예제>`(v 없음). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Explorer는 `catalogs/basic/v1/examples/*.json`을 읽어 그리는 갤러리다. URL 끝 `#파일명`으로 예제를 바로 연다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Explorer 화면은 왼쪽 목록, 가운데 렌더 결과, 오른쪽 createSurface 메시지·데이터 모델·액션 로그다. "Reset"과 "+1 Message" 버튼으로 메시지를 하나씩 흘려 볼 수 있다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- e2e 에이전트와 셸: `corepack yarn workspace @a2ui/e2e-web build`, `node e2e/agents/typescript/dist/src/main.js --port 5422 --format direct_json --chunk-delay-ms 400`, `(cd e2e/web && corepack yarn vite preview --port 5423 --strictPort)`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 셸 주소: `http://localhost:5423/react.html?agent=http://localhost:5422/&caps=v1_0` (Lit은 `lit.html`). 에이전트 요청 로그는 `http://localhost:5422/e2e/log`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Composer Theater: `cd tools/composer && node scripts/sync-gallery.mjs && NEXT_TELEMETRY_DISABLED=1 corepack yarn next dev --turbopack --port 5424 --hostname 127.0.0.1`, 열기 `http://127.0.0.1:5424/theater`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 정리: 띄운 서버 PID를 kill 하고 `lsof -i :5420-5424`로 확인한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## CopilotKit and Composer

- A2UI Composer(`tools/composer`)는 Next.js 16.3.6과 CopilotKit으로 만들어졌고, 키가 없으면 `[CopilotKit] No GEMINI_API_KEY, GOOGLE_GENERATIVE_AI_API_KEY or OPENAI_API_KEY found`를 찍는다. 키 없이도 Theater는 동작한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- CopilotKit 런타임은 익명 텔레메트리를 기본으로 켠다. 끄려면 `COPILOTKIT_TELEMETRY_DISABLED=true`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Theater는 재생 바를 끝(18청크)까지 옮기면 왼쪽에 JSONL 청크, 오른쪽에 Lit으로 그린 결과를 보여 준다. 위젯을 만드는 Create는 Gemini나 OpenAI 키가 필요해 건너뛰었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 연동 가이드에 따르면 CopilotKit 런타임에서 A2UI를 켜면 A2UI 화면이 [[ag-ui]] 이벤트에 실려 간다. 실행하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## A2A exchange

- e2e 테스트 에이전트는 모델 대신 `conformance/e2e/*.yaml` 시나리오를 재생한다. 프롬프트 → 식당 카드 목록 → Book Now → 예약 폼 → 확인의 3턴이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 첫 턴 요청은 A2A `message/stream`(JSON-RPC 2.0)이다. text part에 사용자 문장, `metadata.a2uiRendererCapabilities`에 `{"1.0": {"supportedCatalogIds": [...]}}`가 실린다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 에이전트는 SSE로 텍스트 한 줄과 `createSurface`를 보내고 셸에 카드 3장이 그려졌다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 둘째 턴: Book Now 클릭이 `kind: "data"` part의 `action`(`name: book_restaurant`, `surfaceId`, `sourceComponentId: bookButton`, `timestamp`, `context.restaurantName: "Osteria Bella"`)으로 간다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 첫 화면을 `sendDataModel: true`로 만들었기 때문에 그 surface의 데이터 모델 전체가 `a2uiRendererDataModel`(`{"version": "1.0", "surfaces": {...}}`)로 메타데이터에 함께 실린다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 에이전트는 같은 surface에 `updateComponents`로 `root`를 List에서 예약 폼 Card로 바꾸고 `updateDataModel`(`path: "/booking"`)로 기본값을 채웠다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 셋째 턴: 인원을 4로 고치고 Confirm Booking을 누르면 `submit_booking` 액션의 context(`restaurantName`, `date`, `partySize: "4"`)로 폼 값이 간다. 에이전트는 `root`를 확인 카드로 한 번 더 바꿨다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Lit 셸(`lit.html`)도 같은 3턴을 돌렸고 A2A 로그는 메시지 id와 타임스탬프만 달랐다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- CORS: 테스트 에이전트가 `http://localhost:<포트>` origin만 허용해서 셸을 `127.0.0.1`로 열면 요청이 막힌다. 셸은 `localhost`로 연다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 로그 원문은 `~/Desktop/Dev/OSS/work/a2ui/logs/13-*`, `14-*`에 있다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Data binding and validation

- `TextField`의 `value`가 `/username`, `/password`에 묶여 있어 입력하는 순간 Data Model이 바뀐다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `scaffold-simple-login-form`에서 `fe-dev`/`secret123` 입력 후 Sign In을 누르면 Action Logs에 `login_submitted`가 찍히고 `context`의 `user`, `pass`에 값이 풀려 들어간다. React와 Lit 결과가 같았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `advanced-form-validator` 예제는 필드마다 `@checks`를 단다. 이메일은 `{"@call": "email", ...}`, 제출 버튼은 `and`, `or`, `required` 조합이다("약관 동의 AND (이메일 OR 전화) AND 우편번호"). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 조건이 맞지 않으면 필드 아래 빨간 메시지가 붙고 버튼이 비활성화된다. 빈 값이면 세 필드 모두 오류, 제출 버튼 꺼짐. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 사용자가 입력한 값은 wire 메시지에 남지 않는다. 화면을 다시 띄우려면 데이터 모델 스냅샷을 따로 저장해야 한다고 문서가 경고한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Observed results

- 설치: 2,111개 패키지, +1.69 GiB, fetch 32.5초, link 12.8초, 전체 46.8초. 경고는 peer dependency 관련이었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Explorer 빌드는 스크립트 12개를 16.6초에 돌렸다. 번들 `index-DNQVfN_q.js` 1,339.68 kB(gzip 379.76 kB)로 500 kB 청크 경고가 났다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Vite dev 서버는 123ms에 ready, 첫 A2A 턴은 1.5초(스크립트 재생이라 모델 지연 없음), 3개 exchange를 저장했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- v1.0 예제는 43개다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 설치·첫 실행까지 약 3분이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 실행 결과는 성공이고 모델 키가 필요한 부분은 건너뛰었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 숫자 전체는 `metrics/2026-12-01-a2ui.md`에 있다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Limits and gotchas

- 무겁다: node_modules 2.2GB, `.yarn/cache` 1.7GB, 클론 4.9GB. 앱에는 npm의 `@a2ui/react`와 `@a2ui/web_core`만 받으면 되지만 이번에 확인하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `YARN_ENABLE_GLOBAL_CACHE=false`를 줘도 yarn 4.13.0이 `~/.yarn/berry/cache`에 1.7GB 미러를 만들었다. 정리는 `rm -rf ~/.yarn`. 텔레메트리는 `YARN_ENABLE_TELEMETRY=0`. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Explorer는 늘 어두운 배경인데 기본 카탈로그 제목 글자색이 어두워 "System Dashboard", "Login" 제목이 거의 안 보인다. CSS 변수로 맞춘다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- e2e 셸은 markdown 렌더러가 없어 `### Book a table…`가 그대로 보인다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 프로토콜이 v0.8 → v0.9 → v0.9.1 → v1.0으로 바뀌었고 v1.0에서 envelope 이름과 필드가 또 바뀌었다. 렌더러는 0.16.x다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Composer Theater 시나리오는 v0.8 형식이고 음식 사진은 외부 URL에서 불러온다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- `next dev`가 `tools/composer/AGENTS.md`를 다시 써서 클론의 git status에 수정으로 남는다. Next.js 설정 `agentRules: false`로 끈다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Explorer 번들 크기는 MCP 카탈로그 등을 함께 실은 값이라 실제 앱 크기는 따로 재야 한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 첫 `git clone --depth 1`은 RPC 연결 끊김으로 실패했고 재시도에 성공했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 공식 퀵스타트(Travel A2UI, `a2ui-project/labs`)와 `samples/agent/adk/restaurant_finder`는 `GEMINI_API_KEY`가 필요했고 공식 호스팅 데모는 쓰지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Security and privacy

- 높음: 버튼 `action` context에는 화면 값이 그대로 실린다. 로그인 예제는 비밀번호까지 context에 담는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 높음: `sendDataModel: true`로 만든 화면은 요청마다 데이터 모델 전체가 `a2uiRendererDataModel`로 에이전트에 간다. 카탈로그 설계 때 민감한 값을 context나 데이터 모델로 넘기지 않게 먼저 정한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 중간: puppeteer 설치 스크립트가 Chrome을 `~/.cache/puppeteer`에 내려받는다. `--mode=skip-build`로 막았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 중간(디스크): 클론이 4.9GB까지 커지고, 폴더 밖 `~/.yarn/berry`에도 1.7GB가 남는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 중간: `.yarnrc.yml`의 `@a2ui` 스코프는 인증이 필요한 Google Artifact Registry를 가리킨다. 레포 안에서는 워크스페이스 링크로 토큰 없이 설치됐지만, 레포 밖에서 패키지를 받을 때는 확인이 필요하다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 낮음: Composer를 띄우면 CopilotKit 런타임 익명 텔레메트리가 켜져 있다는 로그가 찍힌다. `COPILOTKIT_TELEMETRY_DISABLED=true`로 끈다. Next.js는 `NEXT_TELEMETRY_DISABLED=1`로 껐다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 낮음: 폴더 밖에 `~/.cache/node/corepack/v1/yarn` 2.9MB와 빈 `~/Library/Preferences/nextjs-nodejs`도 남는다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 허용 부모·자식 제한의 오류 케이스는 직접 시험하지 않았다. 미등록 컴포넌트 거부는 was 미시험 until 2026-12-05, per 아래 json-render 비교. 기본 설정만으로 unknown 거부를 가정하지 않는다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## Use cases

- (아이디어) 사내 디자인 시스템을 Zod 스키마 + `createComponentImplementation`(React) 또는 Universal Web Component로 감싸 에이전트용 카탈로그로 내놓는다. README에 따르면 허용 부모·자식을 제한할 수 있다. 오류 케이스는 시험하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 일부 해 봄: 폼·조회조건 화면을 데이터로 내려받아 그리기. 양방향 바인딩, `@checks`, context 액션은 확인했다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- (아이디어) 입력 화면이 많은 어드민에서 LLM 없이 서버의 고정 로직이 A2UI JSON을 내려보내는 서버 주도 UI. 문서가 결정 로직·테스트용 에이전트를 언급한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 해 봄(적용은 아이디어): 같은 YAML 시나리오를 React 셸과 Lit 셸에서 재생하고 Playwright가 `expectViewTree`(화면 트리)와 `expectOutbound`(나가는 액션)로 비교하는 구조. as-is/to-be 비교 도구의 참고 패턴이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- (아이디어) 채팅·코파일럿 패널에 목록 카드와 확인 화면을 띄우고 클릭을 action으로 되돌린다. 식당 3턴이 이 모양이나 스크립트 에이전트로만 확인했다. 실제 모델은 Python/TypeScript Agent SDK나 CopilotKit(AG-UI) 경로와 모델 키가 필요하다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- (아이디어) 같은 JSON을 React 웹과 Flutter·SwiftUI·Compose 앱이 네이티브로 그린다는 것이 설계 목표다. 모바일 렌더러는 돌려 보지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Related

- [[ag-ui]] — A2UI 문서가 드는 표준 전송 바인딩, CopilotKit 런타임 경유. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[a2a]] — e2e 3턴 왕복에 쓰인 전송. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[mcp]] — 전송 후보이자 Explorer에 MCP 카탈로그가 포함됨. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[design-systems]] — 사내 디자인 시스템을 에이전트용 카탈로그로 감싸는 아이디어. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[legacy-modernization]] — 같은 시나리오로 두 구현을 비교하는 e2e 구조. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[agents-md]] — Composer의 `next dev`가 AGENTS.md를 다시 썼다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[qmd]] — qmd 검색 시험에서 "render UI from agent JSON"의 1위 문서가 A2UI README였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[cautions]] — 액션 context·데이터 모델 전송과 설치 주의점 순위.
- [[2026-12-01-a2ui]] — 원문 글.

## json-render comparison

- [[json-render]]와 같은 의미의 고정 답변을 공식 React/web_core 0.16.1 basicCatalog에 다섯 단계로 실제 재생했다. 기존 780bb6f 빌드를 재사용했고 프로토콜1.0, 모델 호출0회였다. was 기존 기록의 구조 비교 only until 이번 보강, per 2026-12-05-json-render. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 첫 카드·제목은 양쪽 논리 단계2, 본문 변경은 단계4였고 TextField `@path:/note`의 실제 입력이 data model과 echo에 반영됐다. 다른 payload 수를 같은 의미의 UI 상태로 묶었으며 속도·토큰 비교가 아니다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 기본 MessageProcessor는 literal `Text.text:42`를 `Validation failed`로 거절하지만 unknown `Script`는 받아 빈 화면이었다. `validationConfig:{allowUnknownElements:false}`를 명시하면 unknown을 `Unknown component type`으로 거절했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 정상 Text를 경로에 연결한 뒤 data model 값만42로 바꾸면42가 표시됐다. 리터럴 스키마와 상태 값 검사는 다른 경계다. createSurface 전 updateComponents는 `Surface not found for message: fieldbook-answer`였다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- Markdown renderer 미설정 경고가 있었고 평문만 확인했다. HTTP(S) 차단 중 요청 시도0건·uncaught page error0건이었다. 메시지는 파싱된 객체로 주어 전송 청크 조립·재연결·모바일은 비교하지 않았다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
