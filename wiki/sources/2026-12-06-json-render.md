---
name: 2026-12-06-json-render
description: "원문 글: json-render, JSON 스펙으로 안전하게 그리는 Generative UI. Vercel Labs의 오픈소스 vercel-labs/json-render(v0.23.2, commit edab026, Apache-2.0, ★ 19,977)를 소스 끝까지 해부하고, Apple M4 Pro에서 31개 패키지 빌드·1,582개 테스트·3개 라이브 웹 앱(no-ai·4대 프레임워크 동시 실행·devtools 로컬 모의 스트림)과 가드레일·YAML 포맷을 실측한 뒤, Google A2UI·CopilotKit(AG-UI)·Thesys OpenUI·assistant-ui·Tambo·MCP Apps와 정면 비교했어요."
metadata:
  type: "article"
  title: "json-render, JSON 스펙으로 안전하게 그리는 Generative UI"
  date: "2026-12-06"
  repo: "vercel-labs/json-render"
  tags: ["에이전트 UI", "React", "디자인 시스템", "MCP", "TypeScript"]
  reading_minutes: 22
  byline: "github.com/vercel-labs/json-render 읽는 데 22분 v0.23.2 (commit edab026 · 2026-12-06)"
  human_page: "../../site/2026-12-06-json-render.html"
---

# json-render, JSON 스펙으로 안전하게 그리는 Generative UI

Vercel Labs의 오픈소스 vercel-labs/json-render(v0.23.2, commit edab026, Apache-2.0, ★ 19,977)를 소스 끝까지 해부하고, Apple M4 Pro에서 31개 패키지 빌드·1,582개 테스트·3개 라이브 웹 앱(no-ai·4대 프레임워크 동시 실행·devtools 로컬 모의 스트림)과 가드레일·YAML 포맷을 실측한 뒤, Google A2UI·CopilotKit(AG-UI)·Thesys OpenUI·assistant-ui·Tambo·MCP Apps와 정면 비교했어요.

## 요약

Vercel Labs의 오픈소스 `vercel-labs/json-render`(v0.23.2, commit edab026, Apache-2.0, ★ 19,977)를 소스 끝까지 해부하고, Apple M4 Pro에서 31패키지 빌드·1,582테스트·3개 라이브 앱(`no-ai`, 4대 프레임워크 동시 실행·상태 동기화, `devtools` 점진 스트리밍·인스펙터)과 프로덕션 방어 패턴(카탈로그 분할 -84.2%·프로토타입 방어·MCP CSP 강화)을 실측한 뒤 6종 대안과 비교했어요.

**판정: 목적에 맞으면 바로 써 볼 만해요** Vercel AI SDK 기반 웹 앱이나 멀티 타깃(웹+이메일+PDF+TUI+MCP Apps)에서 사내 디자인 시스템을 깨지 않고 안전한 동적 UI를 스트리밍할 때 가장 실용적이에요. 원격 에이전트 표준(A2A)은 Google A2UI, LangGraph 코파일럿은 CopilotKit+AG-UI, 고정 도구 카드 채팅은 assistant-ui가 더 맞아요.

### json-render가 자연어 요청을 안전한 UI로 바꾸는 4단계

1. **1. 도메인별 Zod 4 카탈로그 선언**: `defineCatalog()`로 허용 컴포넌트·Props·Actions를 도메인별 5~8종으로 분할 선언하고 `prompt()`·`validate()`를 한 곳에서 뽑아요.
2. **2. SpecStream(JSONL RFC 6902) / YAML 스트리밍**: 모델이 줄 단위 패치를 뱉으면 `pipeJsonRender()`가 텍스트와 `spec` 블록을 분리해 증분 패치를 흘려보내요.
3. **3. 스키마 검증 · 2단계 자동 복구 · 바인딩**: `catalog.validate()`와 `autoFixSpec()`(무손실/손실 분리)이 환각을 거르고 `$bindState`·`visible`·`watch`를 해석해요.
4. **4. 격리 런타임 & 15+ 멀티 타깃 렌더링**: Null-Proto 레지스트리로 등록 컴포넌트만 마운트하고, `ElementErrorBoundary`·64스텝 상한·DevTools로 운영해요.

### 코드 실행 0건, 문법과 어휘를 분리한 34-패키지 멀티 타깃 설계

`vercel-labs/json-render`(v0.23.2, ★ 19,977)는 LLM에게 Raw HTML/JSX를 생성시키지 않아요. 개발자가 Zod 4로 등록한 카탈로그 안에서만 평탄화 JSON 스펙(`{ root, elements, state }`)을 RFC 6902 패치 줄 단위로 스트리밍해 화면을 점진 조립해요.

모델 호출을 분리해 Vercel AI SDK v6(`pipeJsonRender`) 등 어떤 모델 SDK에도 붙일 수 있고, 코어 의존성은 `zod@^4.3.6` 하나뿐이지만 React·Vue·Svelte·Solid·shadcn 36종·RN·SwiftUI·Ink·PDF·이메일·영상·3D·MCP Apps·DevTools까지 34개 패키지를 갖췄어요.

*[그림] examples/devtools 로컬 pipeJsonRender 모의 스트림 실화면이에요. Fitness Tracker 렌더링·ScriptInjector 차단·실시간 패치 스트림이 함께 보여요 (직접 실행).*

*[그림] packages/core/src/ 근거로 정리한 4계층 아키텍처와 15+ 출력 타깃·보안 가드레일 구조도예요 (직접 제작).*

후속 수정은 전체 재생성 대신 RFC 6902 `patch`, RFC 7396 `merge`, POSIX `diff` 3종 Edit Mode로 변경분만 반영해요.

### AI 키 없이 검증한 shadcn 36종, 4대 프레임워크 상태 동기화, 점진 스트림

Apple M4 Pro에서 최소 설치(`core`+`react`+`zod`)는 6패키지 18 MB(1.73초), 모노레포 전체는 4.2 GB(41.31초)였어요. 31패키지 선빌드(11.68초) 후 Vitest 94파일 1,582/1,582가 6.57초 만에 통과했고, `examples/no-ai`에서 shadcn Status Dashboard와 `validateForm` 인라인 검증을 확인했어요.

`examples/vite-renderers`에서는 같은 `spec.ts`로 React 19·Vue 3·Svelte 5·SolidJS를 동시 실행했고, `+` 10회 클릭 시 조건부 가시성(`visible: gte 10`) Milestone 배지 출현과 Todo 3/3 완료가 React·Svelte에서 동일하게 반응함을 실캡처했어요.

*[그림] examples/vite-renderers 조건부 가시성(visible: gte 10)·Todo 인터랙션 전/후 실캡처예요. React 19와 Svelte 5 모두 10회 클릭 즉시 Milestone 배지가 나타나요 (직접 실행).*

*[그림] examples/devtools에서 260ms/줄 SpecStream 패치가 도착하며 Spec 2 → 8 → 12로 점진 조립되고 ScriptInjector가 차단되는 3단계 실캡처예요 (직접 실행).*

- 1,582 통과: Vitest 94파일 100% 통과 (31패키지 빌드 11.68초)
- 18 MB: 최소 소비자 설치 6패키지 (모노레포 전체 4.2 GB)
- -84.2 %: shadcn 36→6종 분할 시 컴포넌트 스키마 절감 (8,373→1,319자)
- 0.19 ms: JSONL 852B 스트림 파싱 (YAML 773B는 12.46ms)

`<JsonRenderDevtools />`에서 `+500 Steps` 클릭 직후 `Actions`(`setState 0ms`)·`Spec` 트리+Props·`State`(`steps: 8920`)·`Catalog`(17종)를 라이브 확인했어요.

### 프로덕션 도입 아키텍처: 카탈로그 분할·프로토타입 방어·MCP CSP·스트림 복구

빈 카탈로그(0종)의 `catalog.prompt()` 고정 프리앰블이 16,091자(~4,023토큰), shadcn 36종 전체는 24,464자(~6,116토큰)예요. 고정 프리앰블을 Prompt Caching으로 묶고 도메인별 6종 서브 카탈로그로 쪼개면 전체 프롬프트가 17,410자(-28.8%), 컴포넌트 정의부는 84.2% 줄어요.

보안·안정성은 `catalog.validate(spec, { directives })` 강제, `renderer.tsx:675` 일반 객체 조회를 막는 `Object.create(null)` 레지스트리, `@json-render/mcp` 검증 실패 거부 + CSP Allowlist, `<Renderer loading={isStreaming} />` + `autoFixSpec` 2단계 복구로 보강하고 `verify-production-patterns.mjs`로 실증했어요.

*[그림] 프로덕션 도입 4단계 방어 아키텍처와 shadcn 카탈로그 분할 실측 차트·체크리스트예요 (직접 제작 · Apple M4 Pro 실측).*

*[그림] verify-production-patterns.mjs 실측 터미널이에요. 카탈로그 분할·Zod 4 차단·Object.create(null) 방어·스트림 복구·MCP 정책을 검증했어요 (직접 실행).*

`@json-render/yaml`은 바이트를 9.3% 줄이지만(773B vs 852B) 매 줄 재파싱+diff로 JSONL보다 65배 느려(12.46ms vs 0.19ms) 대형 스펙엔 JSONL이 유리해요.

### 메이저 Generative UI 오픈소스 6종 와이어 페이로드·선택 플로우차트 비교

2026년 Generative UI는 4계층으로 나뉘어요. UI 포맷(`json-render` ★19,977 · `Google A2UI` ★19,404 · `Thesys OpenUI` ★18,672), 전송(`AG-UI` ★22,675 · `Vercel AI SDK` ★28,397), 채팅·코파일럿 SDK(`CopilotKit` ★39,153 · `assistant-ui` ★13,554 · `Tambo` ★11,225), 외부 호스트 표준(`MCP Apps` ★3,203)이에요.

웹 DX·shadcn·15+ 멀티 타깃은 `json-render`, 원격 에이전트(A2A)·Flutter/Compose는 `Google A2UI`, LangGraph 풀스택 코파일럿은 `CopilotKit+AG-UI`, 압축 DSL은 `Thesys OpenUI`, 고정 도구 카드 채팅은 `assistant-ui`가 맞아요. `Tambo`는 2026-10-31 Tambo Cloud가 종료돼 셀프호스팅만 남았어요.

*[그림] <JsonRenderDevtools /> 인스펙터 3개 탭(Spec 트리+Props · State steps: 8920 · Catalog 17종) 실캡처예요 (직접 실행).*

*[그림] 동일 KPI 카드의 6종 와이어 페이로드 비교와 팀 상황별 스택 선택 의사결정 플로우차트예요 (직접 제작).*

`MCP Apps`는 경쟁 도구가 아니라 Claude·ChatGPT·Cursor 안 iframe 임베드 표준이며, `@json-render/mcp`가 이 규격을 구현해요.

### Apple M4 Pro 로컬 빌드·3개 앱·프로덕션 패턴 실측 요약

**좋았던 점**

- 가벼운 최소 설치(6패키지 18 MB, 1.73초)와 압도적인 출력 타깃 폭(React·Vue·Svelte·Solid·shadcn 36종·RN·SwiftUI·Ink·PDF·Email·Image·Remotion·R3F·MCP Apps).
- 실전 방어 계층: Zod 4 화이트리스트, 도메인 분할(-84.2% 스키마), `Object.create(null)` 방어, `autoFixSpec` 2단계 복구, `ElementErrorBoundary`, 64스텝 상한.
- 4대 웹 프레임워크 동일 스펙 패리티(`visible: gte 10`·Todo 동기화 포함)와 Spec·State·Actions·Stream·Catalog을 한눈에 보는 `<JsonRenderDevtools />`.
- 모델 호출을 분리한 깔끔한 경계 덕분에 Vercel AI SDK(`pipeJsonRender`), Zustand/Redux/Jotai/XState, 정적 `no-ai` 렌더링까지 자유롭게 조합 가능해요.

**아쉬웠던 점 · 미실측**

- 빈 카탈로그(0종)도 `catalog.prompt()`가 16,091자, shadcn 36종은 24,464자로 커서 프롬프트 캐싱과 도메인 분할이 필수예요.
- `@json-render/yaml`은 바이트를 9.3% 줄이지만 매 줄 재파싱+diff로 JSONL보다 65배 느려요(12.46ms vs 0.19ms).
- `@json-render/mcp` 서버의 검증 실패 fallback 통과와 기본 CSP `https:` 전체 허용은 운영 전 강화가 필요해요.
- 유료 `AI_GATEWAY_API_KEY` 없이 로컬 모의 스트림으로 검증해 실제 클라우드 LLM 1회 통과율과 OpenUI Lang 실측 토큰 비교는 재지 않았어요.

### 어디에 써먹을 수 있을까

- **Vercel AI SDK 웹 앱에서 사내 디자인 시스템을 지키며 동적 대시보드·폼을 스트리밍할 때** [해 봤어요]: `@json-render/shadcn` 36종(`no-ai`), 6종 분할, `pipeJsonRender` 3단계 점진 스트림(`devtools`), `validateForm`, `ScriptInjector` 차단을 직접 검증했어요.
- **같은 AI UI 스펙을 React·Vue·Svelte·Solid와 이메일·PDF·코드 생성까지 멀티 타깃으로 재활용할 때** [해 봤어요]: `vite-renderers` 4대 프레임워크 실행 및 `visible: gte 10`·Todo 동기화(오류 0건), `react-email`(1,373B)·`codegen`을 직접 확인했어요.
- **Claude·ChatGPT·Cursor 안에 인터랙티브 대시보드를 띄우는 MCP Apps 서버를 만들 때** [아이디어]: `@json-render/mcp` 구조와 검증 실패 거부·CSP 화이트리스트 래퍼 패턴을 확인했어요(외부 MCP 호스트 실연동은 미실행).
- **원격 멀티 에이전트(A2A) 표준·기존 LangGraph 코파일럿·고정 도구 카드 채팅만 필요할 때** [일부만 해 봤어요]: 각각 `Google A2UI`, `CopilotKit + AG-UI`, `assistant-ui`가 목적에 더 정확히 맞아요.

### 설치 전에 알아 둘 것

- [중간] `packages/mcp/src/server.ts:52-53`은 검증 실패 시에도 원본 `spec`을 그대로 iframe에 넘기고 95-98줄 기본 CSP는 `["https:"]` 전체를 허용해요. 운영 시 `isError: true` 거부와 사내 도메인 화이트리스트로 강화하세요.
- [중간] `packages/react/src/renderer.tsx:675`는 `Object.hasOwn` 없이 `registry[type]`을 조회해요. 렌더링 전 `catalog.validate()`를 강제하고 `registry`를 `Object.create(null)` 프록시로 감싸세요.
- [낮음] `catalog.prompt()`는 기본 16,091자(shadcn 36종 24,464자)이고 `jsonSchema({ strict: true })`는 `elements`를 빈 객체로 내보내요. 프롬프트 캐싱+도메인 분할을 쓰고, 모노레포 4.2 GB·선빌드·`portless`도 유의하세요.

### 바로 시작하려면

Node 24+, React 18/19, Zod 4가 필요해요. 모노레포 `pnpm dev` 대신 각 예제의 `next dev`/`vite`를 직접 실행하면 전역 `portless` 없이 바로 떠요.

```
# 내 React/Next.js 앱에 최소 설치 (6개 패키지 · 18 MB)
npm install @json-render/core @json-render/react zod

# AI 키 없이 공식 예제(shadcn 36종 · 4대 프레임워크) 바로 실행
git clone https://github.com/vercel-labs/json-render.git && cd json-render
pnpm install --frozen-lockfile && pnpm turbo run build --filter='./packages/*'
(cd examples/no-ai && ./node_modules/.bin/next dev --port 3411)
(cd examples/vite-renderers && ./node_modules/.bin/vite --port 3412)
```

## 세 줄 요약

- **무엇인가:** LLM이 임의의 HTML/JSX 코드를 뱉게 두는 대신, 개발자가 Zod 4로 등록한 **컴포넌트·액션 카탈로그** 안에서만 JSONL 패치(RFC 6902)나 YAML 스펙을 스트리밍해 **React·Vue·Svelte·Solid·React Native·SwiftUI·Ink TUI·PDF·이메일·영상·3D·MCP Apps**까지 그리는 Generative UI 프레임워크예요.
- **직접 돌려 보니:** Apple M4 Pro에서 최소 설치는 6개 패키지 18 MB(1.73초), 전체 모노레포 31개 패키지 빌드 11.68초 후 Vitest **94파일 1,582/1,582 통과**를 확인했어요. `examples/no-ai`(shadcn 36종), `examples/vite-renderers`(React 19·Vue 3·Svelte 5·SolidJS 동일 스펙 동시 실행), 로컬 모의 `pipeJsonRender` 스트림 + `<JsonRenderDevtools />`에서 점진 패치 렌더링, 미등록 `ScriptInjector` 차단, `setState` 액션(8,420 → 9,420), 64스텝 무한 루프 상한, 프로토타입 오염 방어까지 실증했어요. 단 실모델 API 키 없이 모의 스트림으로 검증해 실제 LLM 생성 정확도와 TTFT는 재지 않았어요.
- **누구에게 맞나:** Vercel AI SDK 기반 웹 앱이나 멀티 타깃(웹+이메일+PDF+TUI+MCP Apps)에서 사내 디자인 시스템을 깨지 않고 안전한 동적 UI를 스트리밍하고 싶은 팀에 잘 맞아요. 반대로 원격 멀티 에이전트 표준(A2A)은 **Google A2UI**, 기존 LangGraph/ADK 에이전트에 풀스택 코파일럿을 빠르게 얹을 땐 **CopilotKit + AG-UI**, 출력 토큰을 극한으로 줄이고 싶을 땐 **Thesys OpenUI**, 완성형 채팅 UX 위 고정 도구 카드만 필요할 땐 **assistant-ui**가 더 적합해요.

LLM에게 대시보드나 입력 폼을 실시간으로 그려 달라고 시켜 본 프런트엔드 개발자라면 금방 같은 딜레마에 빠져요. 모델에게 Raw HTML이나 JSX 코드를 통째로 생성시키면 자유도는 높지만, 존재하지 않는 컴포넌트를 지어내거나(환각), 사내 디자인 토큰을 무시하거나, `onerror` 같은 스크립트 주입 보안 구멍이 뚫리고, 스트리밍 도중 닫히지 않은 태그 때문에 화면이 깨져요. 반대로 고정된 도구 결과 카드 몇 개만 미리 만들어 두면 안전하지만, 사용자의 질문에 맞춰 레이아웃을 조합하는 유연성이 사라지죠.

`vercel-labs/json-render`(v0.23.2, Apache-2.0, ★ 19,977)는 이 사이를 정확히 파고드는 오픈소스예요. 핵심 아이디어는 단순해요. **모델은 코드가 아니라 "어떤 컴포넌트를 어떤 값으로 배치할지"만 선언형 JSON 패치(또는 YAML)로 스트리밍하고, 앱은 개발자가 미리 등록한 카탈로그 컴포넌트로만 화면을 그린다**는 거예요. 모델 호출은 직접 하지 않기 때문에 Vercel AI SDK든 OpenAI/Anthropic SDK든 원하는 파이프라인에 끼워 넣을 수 있고, 같은 JSON 스펙 하나로 React·Vue·Svelte·Solid 웹 앱은 물론 PDF, 이메일, 터미널(Ink), 3D(R3F), 영상(Remotion), MCP Apps까지 15개가 넘는 타깃으로 렌더링할 수 있어요.

*[그림] examples/devtools를 로컬 pipeJsonRender() 모의 스트림으로 구동한 실화면이에요. 왼쪽 채팅창에 Fitness Tracker 카드가 점진 렌더링됐고(+500 Steps 2회 클릭 → 9,420), 미등록 ScriptInjector는 차단됐으며, 오른쪽 <JsonRenderDevtools /> Stream 패널에 RFC 6902 add 패치가 실시간으로 쌓여요 (직접 실행).*

## 아키텍처 해부: 문법과 어휘를 분리한 4계층 구조

`json-render` 저장소를 처음 열어 보고 가장 놀란 점은 규모였어요. 2026년 1월 공개 이후 11개월 만에 **34개 패키지**(공개 `@json-render/*` 31개 + 내부 설정 3개), **24개 실행 예제**, **32개 에이전트 스킬**(`skills/*/SKILL.md`), 심지어 SwiftUI용 `Package.swift`까지 갖춘 거대 모노레포로 자랐더군요. 그런데도 핵심 엔진인 `@json-render/core`의 런타임 의존성은 **Zod 4 (`zod@^4.3.6`) 단 하나**뿐이에요.

코드 구조를 뜯어보면 `packages/core/src/schema.ts`가 전체 설계의 뼈대를 잡아요. 여기서 **Schema(문법)**와 **Catalog(어휘)**를 깔끔하게 분리해 두었어요.

- **Schema (`defineSchema`):** 스펙이 어떤 모양인지 정의해요. React/Vue/Svelte/Solid용 기본 스키마는 `{ root, elements, state }` 평탄화(Flat) 맵을 쓰고, Remotion은 타임라인 스키마, Next.js/TanStack Start는 라우트·레이아웃·메타데이터가 포함된 풀앱 스키마를 써요.
- **Catalog (`defineCatalog`):** 특정 앱에서 AI에게 허락할 컴포넌트 이름, Zod 4 `props` 스키마, `slots`, `events`, `actions` 목록을 화이트리스트로 선언해요. 한 번 정의해 두면 `catalog.prompt()`(시스템 프롬프트), `catalog.jsonSchema()`(Structured Outputs), `catalog.validate()`(런타임 검증) 세 가지를 같은 진실 원천에서 뽑아 써요.

*[그림] packages/core/src/와 34개 패키지 소스 코드를 바탕으로 정리한 json-render 4계층 아키텍처예요. 모델 호출을 배제하고 카탈로그 → 와이어 스트림 → 검증·복구 → 멀티 타깃 런타임으로 책임을 분리해요 (직접 제작).*

### SpecStream(JSONL RFC 6902) vs YAML 와이어 포맷과 Mixed Stream

일반 JSON 트리는 맨 마지막 닫는 중괄호(`}`)가 도착하기 전까지 유효한 객체가 아니에요. `json-render`는 이를 풀기 위해 **평탄화된 요소 맵 + 줄 단위 RFC 6902 JSON Patch(SpecStream)**를 기본 와이어 포맷으로 채택했어요(`packages/core/src/types.ts:630-985`). 모델이 한 줄씩 패치를 뱉으면 `createSpecStreamCompiler`가 개행 문자마다 즉시 `add`·`replace`·`remove`·`move`·`copy`·`test`를 적용해 UI를 점진적으로 그려요.

```
{"op":"add","path":"/root","value":"dash"}
{"op":"add","path":"/state","value":{"region":"APAC","revenue":128450}}
{"op":"add","path":"/elements/dash","value":{"type":"Card","props":{"title":"Q4 KPI"},"children":["m1"]}}
{"op":"add","path":"/elements/m1","value":{"type":"Metric","props":{"label":"Revenue","value":{"$state":"/revenue"}},"children":[]}}
```

채팅 앱처럼 설명 문장과 UI가 섞여야 할 때는 `createMixedStreamParser`와 Vercel AI SDK용 `pipeJsonRender()` / `createJsonRenderTransform()`가 활약해요(`types.ts:991-1300`). 내부의 상태 머신 `createStreamScanner`가 일반 텍스트는 지연 없이 그대로 흘려보내고, `{`·백틱으로 시작하는 후보 줄이나 ```` ```spec ```` 펜스 안의 JSONL 패치만 가로채 `SPEC_DATA_PART`(`data-spec`) 청크로 분리해 보내줘요.

흥미로운 추가 기능이 두 가지 더 있어요. 첫째, **`@json-render/yaml`**(`packages/yaml/src/parser.ts`)은 JSON 따옴표와 중괄호 부담을 줄이기 위해 YAML 1.2 스트리밍 파서를 제공해요. 개행이 올 때마다 누적 YAML을 `yaml.parse()`로 파싱하고 직전 스냅샷과 `diffToPatches()`로 비교해 동일한 RFC 6902 패치를 방출해요. 둘째, 기존 UI를 후속 질문으로 고칠 때는 **Edit Mode 3종**(`packages/core/src/edit-modes.ts`) — RFC 6902 `patch`, RFC 7396 `merge`(`__json_edit: true`), POSIX `diff` — 을 골라 전체 UI를 다시 뽑지 않고 변경분만 수정할 수 있어요.

### 데이터 바인딩·동적 식·액션·구조 검증 가드레일

단순한 정적 화면을 넘어 인터랙티브 앱을 만들기 위해 `@json-render/core`는 꽤 완결된 선언형 런타임 문법을 내장하고 있어요.

- **동적 Prop 표현식 (`props.ts`):** 전역 상태 읽기(`$state`), 반복 항목(`$item`·`$index`), 양방향 폼 바인딩(`$bindState`·`$bindItem`), 조건 분기(`$cond`/`$then`/`$else`), 문자열 보간(`$template`), 호스트 등록 함수 호출(`$computed`), 그리고 `@json-render/directives`의 8종 지시어(`$format`·`$math`·`$concat`·`$count`·`$truncate`·`$pluralize`·`$join`·`$t`)를 지원해요.
- **상태 스토어 & 연쇄 반응:** 기본 `StateProvider` 외에 `@json-render/zustand`·`redux`·`jotai`·`xstate` 어댑터로 기존 앱 스토어를 그대로 물릴 수 있고, 요소의 `watch` 필드로 국가 선택 → 도시 목록 갱신 같은 연쇄 상태 변경을 선언할 수 있어요.
- **액션 체이닝 & 안전장치 (`actions.ts`):** `on.press` 같은 이벤트에 `confirm` 확인 모달, `onSuccess`·`onError` 다단계 체인을 걸 수 있어요. 특히 `watch`나 `onSuccess` 순환 참조로 무한 루프가 돌지 않도록 `WeakMap` 기반 공유 예산 **`DEFAULT_MAX_ACTION_STEPS = 64`**(`actions.ts:170, 247`)로 강제 차단해요.
- **LLM 환각 자동 복구 (`spec-validator.ts`):** LLM이 `visible`·`on`·`repeat`·`watch`를 요소 최상위가 아니라 `props` 안쪽에 잘못 넣거나 존재하지 않는 자식 키를 참조하는 일이 잦아요. `validateSpec()`이 13종 오류 코드를 잡아내고, `autoFixSpec()`은 **무손실 수정(`lossy: false`, 잘못 배치된 필드 이동)**과 **손실 수정(`lossy: true`, 유령 자식 참조 제거)**을 구분해 재프롬프트 루프와 최후 복구 전략을 나눌 수 있게 설계했어요.
- **렌더러 격리 (`packages/react/src/renderer.tsx`):** 모든 요소를 개별 `ElementErrorBoundary`(`renderer.tsx:127-162`)로 감싸 컴포넌트 하나가 터져도 페이지 전체가 죽지 않게 막아요.

### 모노레포 34개 패키지 한눈에 보기

| 분류 | 패키지 (`@json-render/*`) | 역할 |
| --- | --- | --- |
| **코어 · 포맷** | `core`, `yaml`, `directives`, `codegen` | 스키마·카탈로그·SpecStream·검증·동적 식, YAML 1.2 스트리밍, 8종 지시어, JSX 코드 생성 유틸 |
| **웹 렌더러** | `react`, `vue`, `svelte`, `solid`, `next`, `tanstack-start` | 4대 프레임워크 렌더러 + Next.js/TanStack Start 풀앱(라우트·SSR·메타데이터) 렌더러 |
| **프리빌트 UI** | `shadcn`, `shadcn-svelte` | Radix/Tailwind 기반 36종 React 컴포넌트 및 36종 Svelte 5 컴포넌트 카탈로그+구현 |
| **모바일 · 네이티브** | `react-native`, `swift/` (`Package.swift`) | React Native 모바일 컴포넌트, SwiftUI 네이티브 패키지 |
| **문서 · 미디어 · 3D** | `react-pdf`, `react-email`, `image`, `remotion`, `react-three-fiber` | PDF 문서, HTML/텍스트 이메일, Satori OG 이미지(SVG/PNG), Remotion 영상, 3D·Gaussian Splatting |
| **에이전트 · TUI** | `mcp`, `ink`, `chat` | MCP Apps(`ui://` iframe), Ink 터미널 TUI, Slack·Teams·Discord·Google Chat 카드 |
| **상태 · 개발도구** | `redux`, `zustand`, `jotai`, `xstate`, `devtools` (+4개 어댑터) | 외부 상태 관리 어댑터 4종 + Spec/State/Actions/Stream/Picker 실시간 DevTools |

## 직접 설치·빌드·실행해 봤어요

문서 설명만 믿지 않고 Apple M4 Pro(macOS 27.2.1, 24 GB RAM, Node v24.16.0) 환경에서 임시 디렉토리(`/tmp/json-render-run`)에 저장소를 클론해 ① 최소 소비자 설치 vs 전체 모노레포 설치·테스트, ② AI 키 없는 `examples/no-ai`와 4대 프레임워크 `examples/vite-renderers` 라이브 실행, ③ 로컬 모의 `pipeJsonRender` 스트림을 붙인 `examples/devtools` 실증, ④ 보안·YAML·가드레일·멀티 타깃 Node 검증 스크립트까지 4단계로 직접 돌려 봤어요.

### 1단계: 설치 무게(18 MB vs 4.2 GB), 사전 빌드 함정, 1,582개 테스트 통과

먼저 일반 앱 개발자가 `@json-render/core` + `@json-render/react` + `zod` + `react`를 새로 설치할 때 얼마나 무거운지 따로 재 봤어요. **6개 패키지, `node_modules` 18 MB, 설치 1.73초**로 아주 가벼웠어요. 반면 34개 패키지와 24개 예제가 모두 든 공식 모노레포를 `pnpm install --frozen-lockfile`로 받으면 **40.5초(체감 41.31초), 4.2 GB**가 들어가요.

설치 직후 바로 `pnpm test`를 치자마자 첫 번째 함정을 밟았어요. 94개 테스트 파일 중 67개가 `Failed to resolve entry for package "@json-render/core"`로 실패했어요. 워크스페이스 패키지들이 `exports`를 빌드 산출물(`./dist/index.mjs`)로 가리키기 때문에, 테스트 전에 반드시 패키지를 먼저 빌드해야 해요. `pnpm turbo run build --filter='./packages/*'`로 31개 패키지를 11.68초 만에 빌드한 뒤 다시 `pnpm test`를 돌리니 **94파일, 1,582개 테스트가 6.57초 만에 100% 통과**했어요.

```
# 소비자 앱 최소 설치 실측
npm install --no-audit --no-fund @json-render/core @json-render/react zod react react-dom
# 모노레포 패키지 빌드 후 전체 Vitest 실행
pnpm turbo run build --filter='./packages/*' && pnpm test
```

*실행 결과*

```
# 최소 설치: added 6 packages in 2s (real 1.73s) · node_modules 18 MB
# 모노레포 패키지 빌드: Tasks: 31 successful, 31 total · Time: 11.684s
# 빌드 전 pnpm test:  Test Files 67 failed | 27 passed (94)
# 빌드 후 pnpm test:
 Test Files  94 passed (94)
      Tests  1582 passed (1582)
   Duration  6.57s (real 11.65s)
```

또 하나 소소한 함정이 있었어요. 모노레포의 모든 `pnpm dev` 스크립트가 `predev`에서 `portless` 전역 CLI 설치 여부를 검사해 바로 종료돼요(`npm i -g portless` 요구). 전역 도구를 깔기 싫다면 각 예제 폴더에서 `./node_modules/.bin/next dev --port 3411`이나 `./node_modules/.bin/vite --port 3412`를 직접 부르면 `portless` 없이도 깔끔하게 떠요.

### 2단계: AI 키 없이 돌린 shadcn 36종(no-ai)과 4대 프레임워크 동시 실행

`examples/no-ai`(Next.js 16 + `@json-render/shadcn`)를 로컬 3411 포트에 띄워 Chrome Playwright로 탭을 전환하며 검증했어요. **Status Dashboard** 탭은 알림 배너·지연시간 테이블·아코디언을 순수 JSON 스펙만으로 매끄럽게 그렸고, **Registration Form** 탭에서 빈 값으로 `Register` 버튼을 누르자 `validateForm` 액션이 동작해 필수 입력 4개 필드의 빨간 검증 오류가 즉시 표시됐어요(콘솔 페이지 오류 0건).

*[그림] examples/no-ai의 Status Dashboard 실화면이에요. LLM 호출이나 백엔드 없이 정적 JSON 스펙만으로 @json-render/shadcn 36종 중 Alert·Table·Accordion 조합이 렌더링돼요 (직접 실행).*

*[그림] examples/no-ai의 Registration Form에서 빈 값으로 Register를 클릭한 직후예요. $bindState·checks·validateForm 내장 검증이 인라인 오류 메시지를 띄워요 (직접 실행).*

이어서 `examples/vite-renderers`(Vite 7)를 3412 포트에 띄워 **완전히 동일한 JSON Spec**이 React 19, Vue 3, Svelte 5 Runes, SolidJS 4개 렌더러에서 똑같이 동작하는지 확인했어요. 각 프레임워크 탭에서 `+` 버튼을 각각 2회·3회·4회·5회씩 클릭해 Counter 값이 `2 / 3 / 4 / 5`로 독립 반응하는 것을 검증했고, 4개 모두 페이지 오류 0건으로 동일한 레이아웃과 Todo 인터랙션을 보여 줬어요.

*[그림] examples/vite-renderers 4개 탭을 각각 실구동해 합성한 2×2 실캡처예요. 같은 spec.ts가 React(2)·Vue(3)·Svelte(4)·Solid(5) 렌더러에서 동일한 UI와 독립 상태로 동작해요 (직접 실행).*

단순한 카운터 증감을 넘어 **조건부 가시성(`visible`)과 반복 리스트 상태 동기화**까지 프레임워크 간 완전히 동일하게 동작하는지도 확인해 봤어요. `examples/vite-renderers/src/spec.ts`에는 `count >= 10`일 때만 나타나는 조건부 배지(`visible: { $state: "/count", gte: 10 }`)와 `repeat`·`toggleItem` 액션이 결합된 Todo 목록이 들어 있어요. 초기 상태(`count=0`, Todo 1/3)에서 `+` 버튼을 10회 누르고 미완료 Todo 2건을 클릭하자, React 19와 Svelte 5 Runes 모두 정확히 10번째 클릭 순간 **"Milestone reached: 10!"** 배지가 나타나고 Todo 3/3이 취소선 완료 상태로 바뀌었어요.

*[그림] examples/vite-renderers의 동일 spec.ts로 조건부 가시성(visible: { $state: "/count", gte: 10 })과 toggleItem Todo 인터랙션 전/후를 실측한 화면이에요. React 19와 Svelte 5 모두 count=10 도달 즉시 Milestone 배지가 출현하고 Todo 3/3이 완료돼요 (직접 실행).*

### 3단계: 로컬 모의 SpecStream + pipeJsonRender + DevTools 실증

`examples/devtools`는 원래 `AI_GATEWAY_API_KEY`가 없으면 `/api/chat`이 HTTP 500을 돌려줘요. 외부 유료 API 키 없이도 **실제 스트리밍 파이프라인 전체**(`ReadableStream` → `pipeJsonRender()` → `SPEC_DATA_PART` → `@ai-sdk/react` `useChat` → `buildSpecFromParts` → `<Renderer />` → `<JsonRenderDevtools />`)를 끝까지 검증하기 위해, 임시 클론의 `examples/devtools/app/api/chat/route.ts`에 RFC 6902 SpecStream 14줄을 흘려보내는 로컬 모의 스트림(전체 응답 검증 및 260ms/줄 단계별 슬로모션 캡처)을 붙였어요. 이때 스트림 마지막 줄에는 카탈로그에 없는 악성 컴포넌트 `ScriptInjector`(`<img src=x onerror=alert(1)>`)도 의도적으로 끼워 넣었어요.

한 줄에 260ms 간격으로 SpecStream 패치가 흘러들어오는 과정을 `t ≈ 1.1s`, `2.5s`, `5.3s` 세 시점에 연속 촬영해 보면 점진 조립 동작이 한눈에 드러나요. Stage 1에서는 `/root`·`/state`·`Card` 패치만 도착하자마자 빈 카드 골격(`Spec 2`)이 먼저 마운트되고, Stage 2에서는 `Grid`·`Metric` 3종·`ProgressBar`·`Callout`(`Spec 8`)이 순서대로 채워지며, Stage 3에서는 `+500 Steps` 버튼과 `84% Goal` 배지까지 완성(`Spec 12`)되는 동안 마지막 `ScriptInjector` 패치는 DOM에 한 글자도 주입되지 않고 차단돼요.

*[그림] examples/devtools에서 pipeJsonRender() 모의 스트림(260ms/줄)이 도착하며 화면이 점진적으로 조립되는 3단계 실캡처예요. 아래 Stream 패널에 RFC 6902 add 패치가 누적될 때마다 Spec 2 → 8 → 12로 컴포넌트가 즉시 마운트돼요 (직접 실행).*

브라우저에서 `Dashboard` 버튼을 누르자 설명 텍스트와 Fitness Tracker 카드가 점진적으로 나타났고, 콘솔에는 `No renderer for component type: ScriptInjector` 경고만 남긴 채 스크립트는 DOM에 한 글자도 주입되지 않았어요. `+500 Steps` 버튼을 두 번 눌러 8,420 → 9,420으로 상태를 올린 뒤 `{}` 배지로 `<JsonRenderDevtools />`를 열자, **Stream** 탭에는 RFC 6902 `add` 패치가, **Actions** 탭에는 `setState {"statePath":"/mgctmzv/steps",...} ok 0ms` 실행 기록 두 건이 실시간으로 찍혀 있었어요.

*[그림] +500 Steps 버튼을 두 번 눌러 8420 → 9420으로 갱신한 뒤 <JsonRenderDevtools />의 Actions 패널을 연 화면이에요. setState 액션 2건과 처리 시간(0ms)이 실시간으로 기록돼요 (직접 실행).*

`<JsonRenderDevtools />`의 진가는 Actions·Stream 탭을 넘어 **Spec · State · Catalog 세 인스펙터 탭**을 함께 열어 볼 때 더 분명해져요. `+500 Steps`를 한 번 눌러 `steps`를 `8,420 → 8,920`으로 바꾼 직후 세 탭을 차례로 확인해 보니, **Spec 탭**에서는 평탄화 `elements` 맵이 `Card → Stack → Grid → Metric` 계층 트리로 펼쳐지고 선택한 `Card` 요소가 화면에 파란 박스로 강조되며 오른쪽에 실제 Props JSON이 표시됐어요. **State 탭**에는 메시지 ID로 네임스페이스된 `/meuygiu/steps: 8920` 등 5개 라이브 상태 값이 즉시 반영됐고, **Catalog 탭**에서는 이 앱에 허가된 17개 Zod 4 컴포넌트와 각 Props 타입 화이트리스트를 한눈에 검색할 수 있었어요.

*[그림] <JsonRenderDevtools />의 Spec·State·Catalog 3개 인스펙터 탭을 차례로 촬영한 실캡처예요. 선택 요소의 Props JSON, 클릭 직후 갱신된 라이브 State(steps: 8920), 17종 허용 컴포넌트 스키마를 한 패널에서 추적할 수 있어요 (직접 실행).*

실행 중 눈에 띈 실전 디테일도 하나 발견했어요. `examples/devtools/app/page.tsx:112`가 `<Renderer spec={spec} registry={registry} />`에 `loading={isStreaming}`을 넘기지 않아, 스트리밍 도중 부모 `Card` 패치가 자식 `Stack` 패치보다 먼저 도착하는 찰나마다 콘솔에 `[json-render] Missing element ... referenced as child of "Card"` 경고가 여러 번 찍혔어요. 실서비스에서 스트리밍할 때는 반드시 `loading={isStreaming}`을 전달해야 불필요한 경고를 막을 수 있어요.

### 4단계: 가드레일·YAML 비교·프로토타입 보안·멀티 타깃 CLI 실측

마지막으로 빌드된 `@json-render/*` 패키지를 직접 불러와 핵심 엔진 동작 7가지를 `verify-engine.mjs`로 정밀 측정했어요.

*[그림] 빌드된 @json-render/{core,react,yaml,directives,codegen,react-email}을 직접 실행한 검증 터미널 출력이에요 (직접 실행).*

이 한 번의 스크립트에서 문서만 봐서는 알기 어려운 핵심 수치가 쏟아져 나왔어요.

1. **시스템 프롬프트 기본 무게:** 컴포넌트 1개만 등록해도 `catalog.prompt()`는 **16,211자**(3개 컴포넌트 `standalone` 16,533자, `inline` 17,099자, 대략 4,000토큰 이상)예요. 내장 액션·동적 표현식·조건부 가시성·RFC 6902 규칙 전체가 포함되기 때문이라, 프로덕션에서는 **프롬프트 캐싱(Prompt Caching)**을 켜지 않으면 매 턴 입력 토큰 비용이 꽤 쌓여요.
2. **Strict JSON Schema의 `elements` 공백:** `catalog.jsonSchema({ strict: true })`를 호출하면 OpenAI/Gemini Structured Outputs 제약(`additionalProperties: false` 필수) 때문에 동적 키 맵인 `elements`가 `{"type":"object","properties":{},"required":[],"additionalProperties":false}`로 비워져요(`schema.ts:142-148`에도 명시된 한계). 즉 `strict` 스키마에만 의존하지 말고 `catalog.prompt()` 설명과 `catalog.validate()` 사후 검증을 함께 써야 해요.
3. **JSONL SpecStream vs YAML 와이어 포맷 트레이드오프:** 같은 6-패치 대시보드 스펙을 24바이트 청크로 스트리밍했을 때, **JSONL은 852바이트 · 6패치 · 6렌더 프레임 · 0.19ms**였고, **YAML은 773바이트(9.3% 절감) · 41 diff 패치 · 25렌더 프레임 · 12.46ms**였어요. YAML이 와이어 크기는 줄여 주지만 매 개행마다 전체 YAML을 재파싱하고 diff를 계산해 CPU 시간은 약 65배, 중간 렌더 프레임은 4배 늘었어요.
4. **지시어 검증 함정:** `$format`(`$128,450.00`으로 정상 포맷) 같은 커스텀 지시어를 쓴 스펙은 `catalog.validate(spec)`만 부르면 `false`가 나오고, `catalog.validate(spec, { directives: standardDirectives })`로 런타임과 같은 지시어 목록을 넘겨야 `true`가 돼요.
5. **보안 프로브 3종:** 미등록 `ScriptInjector`는 Zod가 `expected one of "Card"|"Metric"|"Button"`으로 즉시 차단했고, `applySpecStreamPatch`에 `/__proto__/polluted`와 `/constructor/prototype/polluted2`를 주입해도 `({}).polluted === undefined`로 프로토타입 오염을 막았어요(`types.ts:422, 441`의 `__proto__` 거부 + `Object.hasOwn` 중간 경로 격리). `onSuccess` 자기 순환 액션은 `DEFAULT_MAX_ACTION_STEPS=64` 상한에 걸려 65번째 스텝에서 경고 후 중단됐어요.
6. **자동 복구 & 멀티 타깃:** `autoFixSpec(broken, { lossy: false })`는 `props` 안에 잘못 들어간 `visible`·`on` 2건만 무손실 이동하고 유령 자식은 남겨(`valid=false`) 모델 재시도 여지를 주며, `lossy: true`는 유령 자식까지 정리해 `valid=true`로 복구했어요. 같은 스펙 구조에서 `@json-render/codegen`은 사용 컴포넌트·상태 경로·액션을 정확히 추출했고, `@json-render/react-email`은 1,373바이트 HTML 이메일과 평문 텍스트를 동시에 생성했어요.

## 프로덕션 도입 아키텍처 패턴: 토큰·보안·스트리밍 복구

예제 앱을 띄우는 것과 실제 사내·고객용 프로덕션에 `json-render`를 올리는 것은 전혀 다른 문제예요. 4단계 실측과 소스 감사에서 확인한 4가지 병목 — **① 16 KB 이상 기본 프롬프트 토큰 부담**, **② `renderer.tsx:675` 일반 객체 프로토타입 키 조회**, **③ `@json-render/mcp`의 검증 실패 fallback 통과 및 `https:` 와일드카드 CSP**, **④ 스트리밍 중 깨진 JSONL 줄·미도착 자식 복구** — 을 실전 코드 패턴으로 어떻게 풀어야 하는지 정리하고, `verify-production-patterns.mjs`로 직접 재현·검증했어요.

*[그림] json-render를 실제 서비스에 도입할 때 적용할 4단계 방어 아키텍처와 @json-render/shadcn 카탈로그 분할 실측 결과예요 (직접 제작 · Apple M4 Pro 실측 반영).*

### 1. 카탈로그 분할 + 프롬프트 캐싱으로 16.2 KB 토큰 부담 줄이기

`@json-render/shadcn` 36종을 통째로 `defineCatalog()`에 넣으면 `catalog.prompt()` 길이가 **24,464자(약 6,116토큰)**까지 불어나요. 그런데 0개 컴포넌트짜리 빈 카탈로그의 `catalog.prompt()`를 따로 재 보니 **16,091자(약 4,023토큰)**였어요. 즉 전체 프롬프트의 약 2/3는 RFC 6902 패치 규칙·동적 식·가시성 문법을 설명하는 **고정 프리앰블**이고, 나머지 **8,373자**가 36개 컴포넌트 스키마 정의부예요.

따라서 프로덕션에서는 두 가지를 반드시 조합해야 해요. 첫째, **도메인별 서브 카탈로그 분할**로 의도(대시보드·입력 폼·알림 카드)에 따라 5~8개 컴포넌트만 LLM에 노출해요. 실제로 `@json-render/shadcn` 36종에서 Dashboard 6종(`Card·Stack·Grid·Heading·Text·Table`)만 떼어 내니 전체 프롬프트는 `24,464 → 17,410자(-28.8%)`, 순수 컴포넌트 정의부는 **`8,373 → 1,319자(-84.2%)`**로 줄고 모델의 컴포넌트 선택 혼선도 확 줄어들어요(Form 6종은 `19,695자, -19.5%`, 최소 커스텀 2종은 `16,598자, -32.2%`). 둘째, 앞쪽의 고정 16.1 KB 문법 프리앰블은 **Anthropic/OpenAI Prompt Caching**으로 고정하고, 후속 수정 턴에는 `editMode: "patch"`를 켜서 전체 스펙 재생성 대신 변경 패치만 받아 내세요.

```
import { defineCatalog } from "@json-render/core";
import { schema } from "@json-render/react/schema";
import { shadcnComponentDefinitions } from "@json-render/shadcn/catalog";

const pick = <K extends keyof typeof shadcnComponentDefinitions>(keys: K[]) =>
  Object.fromEntries(keys.map((k) => [k, shadcnComponentDefinitions[k]]));

// 1) 전체 36종(24,464자) 대신 의도별 6종 서브 카탈로그로 분할 (컴포넌트 스키마 -84.2%)
export const catalogs = {
  dashboard: defineCatalog(schema, {
    components: pick(["Card", "Stack", "Grid", "Heading", "Text", "Table"]),
    actions: {},
  }),
  form: defineCatalog(schema, {
    components: pick(["Card", "Stack", "Input", "Select", "Checkbox", "Button"]),
    actions: {},
  }),
} as const;

// 2) 고정 16.1 KB 문법 프리앰블은 Prompt Cache 적중 + 후속 턴은 patch 모드
export function buildCachedSystemPrompt(intent: keyof typeof catalogs, hasExistingSpec: boolean) {
  return {
    role: "system" as const,
    content: catalogs[intent].prompt({
      mode: "inline",
      editModes: hasExistingSpec ? ["patch"] : undefined,
    }),
    providerOptions: { anthropic: { cacheControl: { type: "ephemeral" } } },
  };
}
```

### 2. 커스텀 Zod 4 카탈로그 검증 & 레지스트리 프로토타입 키 조회 방어

커스텀 사내 컴포넌트를 노출할 때는 `z.enum()`·`z.string()` 같은 엄격한 Zod 4 스키마로 카탈로그를 선언하고, 모델이나 외부 API에서 넘어온 스펙을 렌더링하기 전에 항상 `catalog.validate(spec, { directives })`를 강제해야 해요. 실제로 `KpiCard`와 `AlertBanner` 2종만 등록한 커스텀 카탈로그에 정상 `KpiCard`, 미등록 `EvilIframe`, 타입·열거형이 깨진 `KpiCard`(`value: 128450` 숫자, `trend: "hacked"`)를 각각 통과시켜 보니 정상 스펙만 `success=true`였고 나머지 둘은 Zod 4가 정확한 경로와 허용 옵션 목록을 찍으며 차단했어요.

여기에 더해 앞서 소스 감사에서 짚은 `packages/react/src/renderer.tsx:675`(`registry[resolvedElement.type]` 일반 객체 조회)도 렌더러 래퍼 단계에서 원천 봉쇄할 수 있어요. 일반 객체 리터럴은 `plainRegistry["toString"]`·`["constructor"]`가 `function`을, `["__proto__"]`가 `object`를 반환하지만, **`Object.create(null)` 기반 Null-Prototype 레지스트리**로 바꾸거나 `Object.hasOwn()` 검사 프록시를 씌우면 세 프로브 키 모두 `undefined`로 깨끗하게 떨어져요.

```
import { z } from "zod";
import { defineCatalog } from "@json-render/core";
import { schema } from "@json-render/react/schema";

export const kpiCatalog = defineCatalog(schema, {
  components: {
    KpiCard: {
      props: z.object({
        label: z.string(),
        value: z.string(),
        trend: z.enum(["up", "down", "flat"]),
      }),
      description: "Read-only KPI metric card.",
    },
    AlertBanner: {
      props: z.object({ title: z.string(), severity: z.enum(["info", "warn", "error"]) }),
      description: "Status alert banner.",
    },
  },
  actions: {},
});

// renderer.tsx:675 프로토타입 체인 조회 우회(toString/constructor/__proto__) 원천 차단
export function createSafeRegistry<T extends Record<string, unknown>>(components: T): T {
  const nullProto = Object.assign(Object.create(null), components);
  return new Proxy(nullProto, {
    get(target, prop) {
      return typeof prop === "string" && Object.hasOwn(target, prop) ? target[prop] : undefined;
    },
  });
}
```

### 3. @json-render/mcp 보안 기본값 강화: 검증 실패 거부 & CSP 화이트리스트

`@json-render/mcp`를 Claude Desktop·Cursor·ChatGPT용 사내 MCP Apps 서버로 쓸 때는 기본 핸들러의 두 구멍을 반드시 막아야 해요. `packages/mcp/src/server.ts:52-53`은 `catalog.validate(spec)`가 실패해도 원본 `spec`을 fallback으로 그대로 iframe에 내려보내고, 같은 파일 95-98줄은 기본 CSP의 `resourceDomains`·`connectDomains`에 `["https:"]` 전체를 열어 둬요. 운영 서버에서는 검증 실패 즉시 `isError: true`를 반환해 미등록 컴포넌트가 호스트 iframe에 도달하지 못하게 막고, CSP 도메인을 사내 정적 자산 CDN과 API 오리진으로 좁혀 고정하세요. 또한 MCP 도구 `description`에 16 KB 프롬프트 전체를 넣으면 호스트의 모든 대화 턴 컨텍스트를 갉아먹으므로, 도메인별 5~8종 요약 스키마만 싣는 편이 좋아요.

```
// @json-render/mcp 운영 래퍼: 검증 실패 fallback 차단 + CSP 도메인 화이트리스트 고정
const HARDENED_CSP = {
  resourceDomains: ["https://cdn.company.internal"],
  connectDomains: ["https://api.company.internal"],
};

export function handleRenderUiTool(rawSpec: unknown) {
  const checked = kpiCatalog.validate(rawSpec);
  if (!checked.success) {
    return {
      isError: true,
      content: [{ type: "text", text: `Spec rejected: ${checked.error.issues[0]?.message}` }],
    };
  }
  return {
    isError: false,
    content: [{ type: "text", text: JSON.stringify(checked.data) }],
    _meta: { ui: { csp: HARDENED_CSP } },
  };
}
```

### 4. 스트리밍 에러 복구 · 부분 렌더 UX (loading + autoFixSpec 2단계 전략)

실제 네트워크와 LLM 스트림에서는 응답이 중간에 끊겨 반쪽짜리 JSONL 줄이 들어오거나, 부모 패치가 자식 패치보다 먼저 도착하거나, LLM이 `visible`을 `props` 안에 잘못 넣는 일이 흔해요. `createSpecStreamCompiler()`는 깨진 JSONL 줄을 예외로 터뜨리지 않고 안전하게 건너뛰어 직전까지의 유효 UI를 유지해 줘요. 여기에 **① 스트리밍 중에는 반드시 `<Renderer loading={isStreaming} />`를 넘겨 미도착 자식 경고를 억제하고**, **② 스트림 종료 시 `autoFixSpec(spec, { lossy: false })`로 무손실 이동 후 `validateSpec()`을 돌려 실패하면 모델에 1회 패치 재요청**, **③ 재요청도 실패하거나 타임아웃이면 `autoFixSpec(spec, { lossy: true })`로 유령 자식 참조를 가지치기해 깨지지 않는 부분 화면을 렌더링**하는 2단계 복구 파이프라인을 붙이면 UX가 매우 안정적이에요.

```
import { createSpecStreamCompiler, validateSpec, autoFixSpec } from "@json-render/core";

export function finalizeStreamedSpec(chunks: string[]) {
  const compiler = createSpecStreamCompiler();
  for (const chunk of chunks) compiler.push(chunk); // 깨진 JSONL 줄은 throw 없이 스킵
  const raw = compiler.getResult();

  // 1단계: 무손실 복구 (props 안 visible/on 등을 요소 최상위로 이동)
  const lossless = autoFixSpec(raw, { lossy: false });
  const check = validateSpec(lossless.spec);
  if (check.valid) return { spec: lossless.spec, needsRetry: false };

  // 2단계: 재프롬프트 실패 시 손실 복구(유령 자식 제거)로 안전한 부분 렌더 보장
  const lossy = autoFixSpec(lossless.spec, { lossy: true });
  return { spec: lossy.spec, needsRetry: true, issues: check.issues };
}
```

*[그림] verify-production-patterns.mjs를 빌드된 @json-render/\* 패키지 위에서 직접 실행한 실측 터미널 출력이에요. 카탈로그 분할(-84.2% 컴포넌트 스키마), Zod 4 허용/차단, Object.create(null) 프로토타입 키 방어, 깨진 JSONL 스트림 복구, 하드닝된 MCP 정책까지 한 번에 검증했어요 (직접 실행).*

## 메이저 Generative UI 오픈소스 6종 심층 비교

Generative UI 생태계는 2026년 들어 빠르게 정리되면서 **"다들 비슷해 보이지만 실제로는 맡은 계층이 다른"** 4층 구조로 분화했어요. `json-render`를 제대로 평가하려면 같은 레이어의 직접 경쟁자(**Google A2UI**, **Thesys OpenUI**)뿐 아니라 전송 계층(**AG-UI**), 상위 앱/채팅 프레임워크(**CopilotKit**, **assistant-ui**, **Tambo**), 그리고 외부 채팅 호스트 표준(**MCP Apps**)까지 한 판에 놓고 비교해야 해요.

*[그림] 2026-12-06 GitHub API 실측 수치와 각 프로젝트 공식 README·스펙을 기준으로 정리한 Generative UI 4계층 지도와 6종 비교 매트릭스예요 (직접 제작).*

### 6개 메이저 프로젝트 핵심 차이 (2026-12-06 GitHub 실측 기준)

| 프로젝트 (저장소) | 스타 · 라이선스 | 프로토콜 · 포맷 | 스트리밍 방식 | 프레임워크 · 타깃 | 보안 · 가드레일 | 상태 · 액션 · 에이전트 |
| --- | --- | --- | --- | --- | --- | --- |
| **json-render** `vercel-labs/json-render` | ★ 19,977 Apache-2.0 | Flat Spec + JSONL Patch(RFC 6902) / YAML 1.2 / Edit 3모드 | 줄 단위 증분 패치 · `pipeJsonRender` (AI SDK v6) | React·Vue·Svelte·Solid·RN·SwiftUI·Ink·PDF·Email·Image·Remotion·R3F·MCP | Zod 4 카탈로그 화이트리스트 · `autoFixSpec` · 64스텝 상한 · 코드 실행 0 | `$bindState`·`watch`·`confirm`·4종 Store 어댑터 · 모델 호출 비포함 |
| **Google A2UI** `a2ui-project/a2ui` | ★ 19,404 Apache-2.0 | v1.0 평탄화 인접 리스트 (`createSurface`, `updateComponents`, `updateDataModel`) | JSON 메시지 스트림 (AG-UI·A2A·MCP·SSE 전송 중립) | React·Angular·Lit(`@a2ui/web_core`)·Flutter·SwiftUI·Jetpack Compose | 선언형 카탈로그 + `@checks` · 신뢰 경계 밖 원격 에이전트 상정 | `@path` 바인딩·`@call` 함수·버튼 `action.event` (Fieldbook [A2UI 실측 글](2026-12-01-a2ui.html) 참고) |
| **CopilotKit + AG-UI** `CopilotKit/CopilotKit` `ag-ui-protocol/ag-ui` | ★ 39,153 + ★ 22,675 MIT | AG-UI 1.0 양방향 이벤트 스트림 + A2UI 1.0 · MCP Apps 네이티브 탑재 | SSE/WebSocket 기반 타입드 이벤트(토큰·툴·상태 패치·HITL) | React·Angular·Vue·RN·Slack·Teams (백엔드: LangGraph·ADK·CrewAI·Mastra) | 등록 툴/A2UI 카탈로그 + Human-in-the-Loop 승인 게이트 | 풀스택 에이전트 런타임·양방향 공유 상태·서브에이전트·지속 학습 포함 |
| **Thesys OpenUI** `thesysdev/openui` | ★ 18,672 MIT | **OpenUI Lang** (라인 기반 압축 DSL) | DSL 전용 스트리밍 파서 (JSON 대비 최대 67% 토큰 절감 표방) | React·Vue·Svelte·Angular (React는 차트·폼·테이블·채팅 UI 내장) | 컴포넌트 라이브러리 기반 프롬프트 생성 · 화이트리스트 파싱 | 내장 컴포넌트 라이브러리 + 스트리밍 렌더러 + 채팅/코파일럿 스캐폴드 |
| **assistant-ui** `assistant-ui/assistant-ui` | ★ 13,554 MIT | Tool-Call UI 매핑 (`makeAssistantToolUI`) | Vercel AI SDK·LangGraph 스트림 위 도구 인자/결과 스트리밍 | React 전용 (Headless / shadcn 스타일 채팅 프리미티브) | 개발자가 짠 정적 React 도구 UI만 마운트 (가장 높은 예측 가능성) | 스레드·브랜치·파일 첨부·승인 카드 등 완성형 채팅 UX 런타임 |
| **Tambo** `tambo-ai/tambo` | ★ 11,225 MIT | Zod 등록 React 컴포넌트 + 대화/에이전트 백엔드 | 컴포넌트 Props 점진 스트리밍 · 재연결·취소 내장 | React 전용 + MCP 클라이언트 연동 | Zod 스키마 기반 컴포넌트 화이트리스트 | 지속 상태 Interactable 컴포넌트 · **주의: Tambo Cloud 2026-10-31 종료** |
| **MCP Apps** `modelcontextprotocol/ext-apps` | ★ 3,203 Apache-2.0 | `ui://` HTML 리소스 + JSON-RPC `ontoolresult` (호스트 표준) | MCP 도구 결과 전달 (호스트 iframe 내 렌더링) | Claude·ChatGPT·Cursor·VS Code 등 외부 AI 채팅 호스트 | 브라우저 샌드박스 iframe + CSP 선언 | 경쟁이 아닌 **임베드 타깃** — `@json-render/mcp`가 바로 이 표준을 구현 |

### 비교에서 드러난 핵심 인사이트 4가지

- **`json-render` vs `Google A2UI` (가장 많이 헷갈리는 라이벌):** 둘 다 Apache-2.0, 스타 약 1.9~2.0만, 평탄화 JSON + 카탈로그 화이트리스트라는 철학이 매우 닮았어요. 결정적 차이는 **"앱 내부 멀티 타깃 프레임워크"냐 "원격 에이전트 간 오픈 프로토콜"이냐**예요. `json-render`는 Zod 4·Vercel AI SDK·shadcn 36종·DevTools·이메일/PDF/TUI/영상/3D까지 웹 개발자 경험(DX)과 출력 타깃 폭이 압도적으로 넓어요. 반면 **Google A2UI**는 A2A·AG-UI·MCP 전송과 분리된 스펙을 앞세워, 내 앱 밖의 제3자/원격 에이전트가 Android(Jetpack Compose)·Flutter·iOS·웹 클라이언트에 네이티브 UI를 내려주는 크로스-조직 표준에 초점을 맞췄어요.
- **`json-render` vs `Thesys OpenUI` (표준 JSONL/YAML vs 전용 DSL):** `json-render`가 표준 RFC 6902 JSONL(및 YAML)을 써서 모델 학습 분포와 호환성을 챙긴 대신 `catalog.prompt()`가 16 KB대이고 JSON 문법 오버헤드가 남는 반면, **OpenUI**는 전용 `OpenUI Lang` DSL로 JSON 대비 최대 67% 토큰 절감을 정면으로 내세워요(단 공식 주장이며 이번 실험에서는 직접 벤치마크하지 않았어요).
- **`json-render` vs `CopilotKit(AG-UI)` · `assistant-ui` (계층이 달라 함께 쓸 수 있음):** `json-render`는 모델 호출·채팅 스레드·에이전트 오케스트레이션을 하지 않아요. 이미 LangGraph·Google ADK·CrewAI·Mastra 에이전트가 있고 채팅창·사이드바·HITL·공유 상태까지 한 번에 얹고 싶다면 **CopilotKit + AG-UI**(A2UI 1.0과 MCP Apps까지 품음)가 빠르고, ChatGPT 수준의 채팅 UX와 고정 도구 카드만 필요하면 **assistant-ui**가 훨씬 단순해요. 반대로 Vercel AI SDK(`vercel/ai`, ★ 28,397)는 경쟁자가 아니라 `json-render`의 공식 짝꿍(`pipeJsonRender`)이에요.
- **`Tambo` 채택 시 주의 (2026-12-06 공식 README 확인):** `tambo-ai/tambo`는 스타 1.1만 이상으로 자주 거론되지만, 공식 README 상단에 **Tambo Cloud가 2026년 10월 31일부로 종료**되었고(데이터는 11월 30일 삭제), 개발 팀이 새 제품(Charming)으로 이동했다는 공지가 올라와 있어요. 오픈소스 Docker 셀프호스팅은 유지되지만 신규 프로젝트 채택 시에는 유지보수 지속성을 반드시 따져 봐야 해요.

여섯 프로젝트의 철학 차이는 **똑같은 KPI 카드(`"Q4 Revenue $128,450"`)를 전선(Wire) 위로 보낼 때의 실제 페이로드**를 나란히 놓아 보면 단번에 체감돼요. `json-render`는 RFC 6902 JSONL 패치로, `Google A2UI v1.0`은 Surface·DataModel·Components 3종 인접 메시지로, `CopilotKit + AG-UI`는 `STATE_DELTA`·`TOOL_CALL_ARGS` SSE 이벤트로, `Thesys OpenUI`는 따옴표와 키를 줄인 라인 DSL로, `assistant-ui`는 고정 도구 호출 결과 매핑으로, `MCP Apps`는 `ui://` 리소스 + JSON-RPC `ontoolresult`로 전달해요. 아래 상단의 6종 페이로드 비교와 하단의 4단계 의사결정 플로우차트를 따라가면 우리 팀이 어느 계층을 골라야 할지 빠르게 좁힐 수 있어요.

*[그림] 동일한 KPI 카드를 표현하는 6종 프로토콜의 실제 와이어 페이로드 비교(Part 1)와 팀 상황별 스택 선택 플로우차트(Part 2)예요 (직접 제작).*

### 상황별 선택 가이드 (Decision Matrix)

| 내가 처한 상황 | 1순위 추천 | 이유 |
| --- | --- | --- |
| Next.js / React / Vue / Svelte / Solid 앱에서 **사내 디자인 시스템(shadcn 등)으로 안전한 동적 UI**를 스트리밍하고 싶다 | **json-render** | Zod 4 카탈로그·`autoFixSpec`·DevTools·36종 shadcn·`pipeJsonRender`까지 웹 DX가 가장 완성도 높아요. |
| 같은 AI 응답 스펙을 **웹 + 이메일 + PDF + OG 이미지 + 터미널(Ink) + MCP Apps**로 재활용해야 한다 | **json-render** | 15개 이상 출력 타깃 렌더러를 하나의 Flat Spec 모델로 묶어 둔 유일한 프레임워크예요. |
| 여러 팀·외부 벤더의 **원격 에이전트(A2A)**가 웹·Flutter·Android Compose·SwiftUI에 네이티브 UI를 보내야 한다 | **Google A2UI** | 전송 중립 오픈 프로토콜과 모바일 네이티브 렌더러(Flutter·Compose·SwiftUI)가 핵심 목표예요. |
| 기존 **LangGraph / ADK / Mastra 에이전트**에 채팅·사이드바·공유 상태·HITL 승인까지 풀스택으로 빨리 붙이고 싶다 | **CopilotKit + AG-UI** | 백엔드 에이전트 어댑터·양방향 이벤트 스트림·A2UI 1.0·MCP Apps를 한 번에 묶어 줘요. |
| 대규모 대시보드·차트 생성에서 **출력 토큰 비용과 TTFT 지연**을 극단적으로 줄여야 한다 | **Thesys OpenUI** | 압축 라인 기반 `OpenUI Lang` DSL과 React 내장 차트/테이블 라이브러리가 강점이에요. |
| 임의 레이아웃 조립보다 **정해진 도구 카드 + 완성형 채팅 UX(스레드·브랜치·승인)**가 중요하다 | **assistant-ui** | 프롬프트 크기 부담이나 스펙 환각 없이 `makeAssistantToolUI`로 가장 예측 가능하게 동작해요. |

## 써 보니: 좋았던 점, 아쉬웠던 점, 소스에서 찾은 주의점

### 좋았던 점

- **놀라울 정도로 가벼운 코어와 넓은 확장성:** 소비자 앱 기준 `@json-render/core` + `@json-render/react` + `zod`는 6개 패키지 18 MB(1.73초)로 끝나면서도, 필요하면 같은 스펙 그대로 Vue/Svelte/Solid·PDF·이메일·이미지·터미널·MCP Apps까지 뻗어 나갈 수 있어요.
- **실전 LLM 실패 모드를 꿰뚫은 방어 설계:** `autoFixSpec()`의 무손실/손실 분리, 요소별 `ElementErrorBoundary`, 64스텝 액션 순환 차단(`DEFAULT_MAX_ACTION_STEPS`), `__proto__` + `Object.hasOwn` 프로토타입 오염 방어까지 실서비스에서 터질 법한 엣지 케이스가 코드 레벨에 촘촘히 박혀 있어요.
- **디버깅 경험을 바꾼 `<JsonRenderDevtools />`:** Generative UI는 "왜 이 버튼이 안 눌리지?", "패치가 어디서 끊겼지?"를 추적하기가 악명 높게 까다로운데, Spec 트리·State·Actions 실행 시간·실시간 Stream 패치를 한 패널에서 볼 수 있어 개발 속도가 확 올라가요.

### 아쉬웠던 점과 미실측 제약

- **기본 시스템 프롬프트 무게(~16.2 KB):** 컴포넌트 1개짜리 카탈로그도 `catalog.prompt()`가 16,211자를 만들어 내요. 프롬프트 캐싱이 없거나 소형 로컬 모델(컨텍스트가 좁은 모델)을 붙이면 토큰 비용과 지시 추종률이 부담될 수 있어요.
- **YAML 스트리밍의 CPU·리렌더 비용:** `@json-render/yaml`은 와이어 크기를 9.3% 줄여 주지만, 매 줄마다 전체 문서를 재파싱하고 diff를 떠서 JSONL 대비 65배 느렸고(12.46ms vs 0.19ms) 중간 패치 프레임도 4배 많았어요. 대형 스펙에서는 JSONL SpecStream이 더 안정적이에요.
- **실제 클라우드 LLM 생성 품질 미측정:** 이번 실행은 유료 `AI_GATEWAY_API_KEY` 없이 정적 스펙(`no-ai`·`vite-renderers`)과 로컬 모의 `pipeJsonRender` 스트림으로 엔진·렌더러·가드레일을 검증했어요. 실제 Claude/GPT/Gemini 모델이 복잡한 카탈로그에서 1회 통과율(First-pass validity)을 얼마나 내는지, Thesys OpenUI Lang과의 실제 토큰·TTFT 대결은 측정하지 않았어요.

> **주의: 소스 코드에서 확인한 보안·운영 주의점 3가지**
>
> ① **`@json-render/mcp`의 검증 실패 Fallback 통과 & 광범위 CSP:** `packages/mcp/src/server.ts:52-53`을 보면 `catalog.validate(spec)`가 실패해도 오류를 던지지 않고 `validation.success ? validation.data : spec`로 원본 `spec`을 그대로 iframe에 넘겨요. 게다가 같은 파일 95-98줄의 리소스 기본 CSP가 `resourceDomains: ["https:"]`, `connectDomains: ["https:"]`로 모든 HTTPS 오리진을 열어 두고 있어, 사내 MCP Apps 배포 시에는 검증 실패 거부 로직과 도메인 화이트리스트로 조여 써야 해요.  
> ② **Plain Object 레지스트리의 프로토타입 키 조회:** `packages/react/src/renderer.tsx:675`가 `Object.hasOwn` 없이 `registry[resolvedElement.type]`를 바로 조회해요. 신뢰되지 않은 스펙에 `type: "toString"` 같은 키가 들어오면 `Object.prototype.toString` 함수가 잡혀 `ElementErrorBoundary`가 삼키기 전까지 불필요한 에러 로그를 내요. 외부 입력은 항상 `catalog.validate()`를 먼저 통과시켜야 해요.  
> ③ **스트리밍 중 `loading` prop 누락 & 지시어 검증 누락:** `<Renderer loading={isStreaming} />`를 빼먹으면 패치 도착 순서 때문에 누락 자식 경고가 쏟아지고, `@json-render/directives`를 쓰면서 `catalog.validate(spec, { directives })`를 빠뜨리면 정상 스펙도 검증 실패로 떨어져요.

## 어디에 써먹을 수 있을까

### 1. 사내 백오피스·분석 챗봇의 동적 리포트 UI

`examples/no-ai`와 `examples/devtools`에서 직접 확인한 것처럼, `@json-render/shadcn` 36종 카탈로그에 회사 차트 컴포넌트 몇 개만 보태면 LLM이 SQL·API 조회 결과에 맞춰 KPI 카드·테이블·필터 폼·알림 배너를 즉석 조합해 스트리밍할 수 있어요. `confirm` 확인창과 `catalog.validate()` 덕분에 "삭제 버튼"이나 "미등록 태그"가 멋대로 실행되는 사고를 원천 차단할 수 있어요.

### 2. 멀티 프레임워크 디자인 시스템 & 멀티 채널 출력 (웹 + 이메일 + PDF)

`examples/vite-renderers`와 `@json-render/react-email`·`codegen` 실측에서 확인했듯, 조직에 React·Vue·Svelte 팀이 섞여 있거나 같은 AI 분석 결과를 웹 화면·주간 이메일 리포트·PDF 첨부·OG 카드 이미지로 동시에 뽑아야 할 때 단일 JSON Spec을 공유 모델로 쓰면 중복 개발을 크게 줄일 수 있어요.

### 3. Claude·ChatGPT·Cursor 안으로 들어가는 MCP Apps UI (아이디어 / 코드 확인)

`@json-render/mcp`는 카탈로그를 `@modelcontextprotocol/ext-apps` 규격의 `render-ui` 도구와 `ui://` 리소스로 감싸 줘요. 이번에는 MCP 호스트 클라이언트 실구동까지는 하지 않았지만, 사내 MCP 서버가 텍스트 표 대신 인터랙티브 대시보드를 Claude/Cursor 안에 띄워야 할 때 유용한 출발점이에요(단 위에서 짚은 검증 실패 통과와 CSP `https:` 기본값은 꼭 강화해야 해요).

## 마치며

`vercel-labs/json-render`는 "LLM에게 UI를 맡기되 제어권은 끝까지 프런트엔드 코드가 쥔다"는 선언형 Generative UI 철학을 2026년 현재 가장 실용적인 웹 개발자 경험으로 풀어낸 프로젝트예요. 모델 호출을 과감히 덜어낸 덕분에 Vercel AI SDK·기존 상태 관리 스토어·shadcn 디자인 시스템과 충돌 없이 녹아들고, 18 MB 최소 설치부터 15개 이상 출력 타깃까지 스펙트럼도 넓어요. 다만 16 KB 기본 프롬프트에 맞춘 캐싱 전략, `@json-render/mcp` 기본 CSP 강화, 그리고 A2UI·CopilotKit·OpenUI·assistant-ui 중 우리 팀의 레이어(포맷 vs 전송 vs 채팅 UX)에 진짜 맞는 선택이 무엇인지 먼저 따져 보고 도입하는 편이 현명해요.

```
# 내 React/Next.js 앱에 최소 설치로 시작하기 (6개 패키지 · 18 MB)
npm install @json-render/core @json-render/react zod

# AI 키 없이 공식 예제(shadcn 36종 + 4대 프레임워크) 바로 띄워 보기
git clone https://github.com/vercel-labs/json-render.git && cd json-render
pnpm install --frozen-lockfile && pnpm turbo run build --filter='./packages/*'
(cd examples/no-ai && ./node_modules/.bin/next dev --port 3411)
(cd examples/vite-renderers && ./node_modules/.bin/vite --port 3412)
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 27.2.1 (Apple M4 Pro, 24 GB RAM), Node v24.16.0, npm 11.17.0, pnpm 11.1.3, Python 3.9.6 / uv 0.11.26, Google Chrome + Playwright 1.63.0 |
| 대상 버전 · 커밋 | `vercel-labs/json-render` v0.23.2 (commit `edab026`, 2026-12-06 기준) |
| 라이선스 · 스타 | Apache-2.0 · ★ 19,977 · 포크 1,068 · 오픈 이슈 115 (2026-12-06 GitHub API) |
| 설치 · 빌드 · 테스트 | 최소 소비자 설치 6패키지 18 MB (1.73초) · 모노레포 `pnpm install` 4.2 GB (41.31초) · 31개 패키지 빌드 11.68초 · Vitest 94파일 1,582/1,582 통과 (6.57초) |
| 클론 · 실행 위치 | `/tmp/json-render-run/json-render` (저장소 원본 25 MB, 설치 후 4.2 GB) · Fieldbook 저장소 밖 임시 폴더에서 실행 후 격리 |
| 미실측 항목 | 실제 클라우드 LLM(`AI_GATEWAY_API_KEY`) 기반 1회 통과율·응답 지연, Thesys OpenUI Lang과의 실측 토큰 벤치마크, React Native·SwiftUI·Remotion·R3F·Ink·MCP 호스트(Claude/Cursor) 실구동 |
| 이미지 출처 · 라이선스 | 총 14장: 라이브 앱 캡처 8장(`no-ai` 2장·`vite-renderers` 4프레임워크 및 상태 동기화 전/후 2장·`devtools` 전체·점진 스트림·Actions·3탭 인스펙터 4장) 및 터미널 실측 캡처 2장(`verify-engine.mjs`·`verify-production-patterns.mjs`)은 로컬 직접 실행 화면(원본 예제 코드 Apache-2.0), 아키텍처·프로덕션 방어·6종 비교·페이로드/의사결정 플로우차트 다이어그램 4장은 직접 제작(CC BY 4.0) |

```
git clone https://github.com/vercel-labs/json-render.git /tmp/json-render-run/json-render
cd /tmp/json-render-run/json-render
npx -y pnpm@11.1.3 install --frozen-lockfile
npx -y pnpm@11.1.3 turbo run build --filter='./packages/*'
npx -y pnpm@11.1.3 test
node /tmp/json-render-run/verify-engine.mjs
node /tmp/json-render-run/verify-production-patterns.mjs
# 라이브 앱 3종(3411 no-ai, 3412 vite-renderers, 3413 devtools 로컬 모의 pipeJsonRender) 기동 및 Playwright 검증
```
