---
name: 2026-12-06-json-render
description: "원문 글: json-render, 등록된 카탈로그 안에서만 JSON 스펙으로 동적 UI 렌더링. LLM이 미리 등록해 둔 컴포넌트 카탈로그 안에서만 JSON 스펙으로 화면을 그리게 하는 Vercel Labs의 Generative UI 프레임워크입니다."
metadata:
  type: "article"
  title: "json-render, 등록된 카탈로그 안에서만 JSON 스펙으로 동적 UI 렌더링"
  date: "2026-12-06"
  repo: "vercel-labs/json-render"
  tags: ["에이전트 UI", "React", "디자인 시스템", "MCP", "TypeScript"]
  reading_minutes: 22
  byline: "github.com/vercel-labs/json-render 읽는 데 22분 v0.23.2 (commit edab026, 2026-12-06)"
  human_page: "../../site/2026-12-06-json-render.html"
---

# json-render, 등록된 카탈로그 안에서만 JSON 스펙으로 동적 UI 렌더링

LLM이 미리 등록해 둔 컴포넌트 카탈로그 안에서만 JSON 스펙으로 화면을 그리게 하는 Vercel Labs의 Generative UI 프레임워크입니다.

## 요약

json-render는 LLM이 HTML이나 JSX 코드 대신 JSONL 패치와 YAML 스펙을 스트리밍하게 합니다. 같은 스펙 하나를 React, Vue, Svelte, Solid부터 React Native, PDF, 이메일까지 여러 렌더러로 그립니다.

**판정: 목적에 맞으면 바로 도입할 만합니다** Vercel AI SDK 기반 웹 앱이나 웹, 이메일, PDF, TUI, MCP Apps를 아우르는 멀티 타깃 환경에서 사내 디자인 시스템을 유지하며 안전한 동적 UI를 스트리밍할 때 실용적입니다. 원격 에이전트 표준(A2A)은 Google A2UI, LangGraph 코파일럿은 CopilotKit과 AG-UI, 고정 도구 카드 채팅은 assistant-ui가 더 맞습니다.

### 자연어 요청을 안전한 UI로 바꾸는 4단계

1. **1. 도메인별 Zod 4 카탈로그 선언**: `defineCatalog()`로 허용 컴포넌트, Props, Actions를 도메인별 5~8종으로 나눠 선언하고 `prompt()`와 `validate()`를 한곳에서 생성합니다.
2. **2. SpecStream JSONL 및 YAML 스트리밍**: 모델이 줄 단위 RFC 6902 패치를 출력하면 `pipeJsonRender()`가 일반 텍스트와 `spec` 블록을 분리해 증분 패치를 전달합니다.
3. **3. 스키마 검증, 2단계 자동 복구, 바인딩**: `catalog.validate()`와 무손실 및 손실 단계를 나눈 `autoFixSpec()`이 환각을 걸러 내고 `$bindState`, `visible`, `watch`를 해석합니다.
4. **4. 격리 런타임과 15개 이상 멀티 타깃 렌더링**: Null-Proto 레지스트리로 등록 컴포넌트만 마운트하고 `ElementErrorBoundary`, 64스텝 상한, DevTools로 운영합니다.

### 코드 실행 없이 문법과 어휘를 분리한 34개 패키지 멀티 타깃 설계

`vercel-labs/json-render`(v0.23.2, 스타 19,977개)는 LLM이 Raw HTML이나 JSX를 직접 생성하지 않게 합니다. 개발자가 Zod 4로 등록한 카탈로그 안에서만 평탄화 JSON 스펙(`{ root, elements, state }`)을 RFC 6902 패치 줄 단위로 스트리밍해 화면을 점진적으로 조립합니다.

모델 호출을 분리해 Vercel AI SDK v6(`pipeJsonRender`) 등 어떤 모델 SDK에도 붙일 수 있습니다. 코어 런타임 의존성은 `zod@^4.3.6` 하나뿐이지만 React, Vue, Svelte, Solid, shadcn 36종, React Native, SwiftUI, Ink, PDF, 이메일, 영상, 3D, MCP Apps, DevTools까지 34개 패키지를 갖췄습니다.

*[그림] examples/devtools 로컬 pipeJsonRender 모의 스트림 실행 화면입니다. Fitness Tracker 렌더링, ScriptInjector 차단, 실시간 패치 스트림이 함께 표시됩니다.*

*[그림] packages/core/src/를 근거로 정리한 4계층 아키텍처와 15개 이상 출력 타깃 및 보안 가드레일 구조도입니다.*

후속 수정은 전체 스펙을 다시 생성하지 않고 RFC 6902 `patch`, RFC 7396 `merge`, POSIX `diff` 3종 Edit Mode로 변경분만 반영합니다.

### AI 키 없이 검증한 shadcn 36종, 4대 프레임워크 상태 동기화, 점진 스트림

Apple M4 Pro에서 최소 설치(`core`, `react`, `zod`)는 6개 패키지 18 MB로 1.73초에 끝났고, 모노레포 전체는 4.2 GB로 41.31초가 걸렸습니다. 31개 패키지를 먼저 빌드한 뒤(11.68초) Vitest 94개 파일 1,582개 테스트가 6.57초 만에 모두 통과했으며, `examples/no-ai`에서 shadcn Status Dashboard와 `validateForm` 인라인 검증을 확인했습니다.

`examples/vite-renderers`에서는 같은 `spec.ts`로 React 19, Vue 3, Svelte 5, SolidJS를 동시에 실행했습니다. `+` 버튼을 10회 눌렀을 때 조건부 가시성(`visible: gte 10`) Milestone 배지가 나타나고 Todo 3/3 완료가 반영되는 동작이 React와 Svelte에서 동일하게 재현됐습니다.

*[그림] examples/vite-renderers에서 조건부 가시성(visible: gte 10)과 Todo 인터랙션 전후를 직접 실행해 캡처한 화면입니다. React 19와 Svelte 5 모두 10회 클릭 즉시 Milestone 배지가 나타납니다.*

*[그림] examples/devtools에서 줄당 260ms 간격으로 SpecStream 패치가 도착하며 Spec 2에서 8, 12로 점진 조립되고 ScriptInjector가 차단되는 3단계 실행 화면입니다.*

- 1,582 통과: Vitest 94파일 100% 통과, 31패키지 빌드 11.68초
- 18 MB: 최소 소비자 설치 6패키지, 모노레포 전체 4.2 GB
- -84.2 %: shadcn 36종에서 6종 분할 시 컴포넌트 스키마 절감
- 0.19 ms: JSONL 852B 스트림 파싱, YAML 773B는 12.46ms

`<JsonRenderDevtools />`에서 `+500 Steps` 클릭 직후 `Actions`(`setState 0ms`), `Spec` 트리와 Props, `State`(`steps: 8920`), `Catalog` 17종을 실시간으로 확인했습니다.

### 카탈로그 분할, 프로토타입 방어, MCP CSP, 스트림 복구로 구성한 운영 패턴

빈 카탈로그 0종의 `catalog.prompt()` 고정 프리앰블이 16,091자로 약 4,023토큰이고, shadcn 36종 전체는 24,464자로 약 6,116토큰입니다. 고정 프리앰블을 Prompt Caching으로 묶고 도메인별 6종 서브 카탈로그로 나누면 전체 프롬프트가 17,410자(-28.8%)로, 컴포넌트 정의부는 84.2% 줄어듭니다.

보안과 안정성은 `catalog.validate(spec, { directives })` 강제, `renderer.tsx:675` 일반 객체 조회를 막는 `Object.create(null)` 레지스트리, `@json-render/mcp` 검증 실패 거부와 CSP Allowlist, `<Renderer loading={isStreaming} />` 및 `autoFixSpec` 2단계 복구로 보강하고 `verify-production-patterns.mjs`로 검증했습니다.

*[그림] 운영 도입 4단계 방어 아키텍처와 Apple M4 Pro에서 실측한 shadcn 카탈로그 분할 차트 및 체크리스트입니다.*

*[그림] verify-production-patterns.mjs 실행 터미널입니다. 카탈로그 분할, Zod 4 차단, Object.create(null) 방어, 스트림 복구, MCP 정책을 검증했습니다.*

`@json-render/yaml`은 바이트 크기를 852B에서 773B로 9.3% 줄이지만 매 줄 재파싱과 diff 계산 때문에 JSONL보다 65배 느려서(12.46ms 대 0.19ms) 대형 스펙에는 JSONL이 유리합니다.

### 주요 Generative UI 오픈소스 6종의 와이어 페이로드와 선택 기준 비교

2026년 기준 Generative UI 생태계는 4개 계층으로 나뉩니다. UI 포맷 계층은 `json-render` 스타 19,977개, `Google A2UI` 스타 19,404개, `Thesys OpenUI` 스타 18,672개이고, 전송 계층은 `AG-UI` 스타 22,675개와 `Vercel AI SDK` 스타 28,397개이며, 채팅 및 코파일럿 SDK는 `CopilotKit` 스타 39,153개, `assistant-ui` 스타 13,554개, `Tambo` 스타 11,225개, 외부 호스트 표준은 `MCP Apps` 스타 3,203개입니다.

웹 DX와 shadcn 및 15개 이상 멀티 타깃은 `json-render`, 원격 에이전트(A2A)와 Flutter 및 Compose는 `Google A2UI`, LangGraph 풀스택 코파일럿은 `CopilotKit+AG-UI`, 압축 DSL은 `Thesys OpenUI`, 고정 도구 카드 채팅은 `assistant-ui`가 맞습니다. `Tambo`는 2026-10-31 Tambo Cloud가 종료돼 셀프호스팅만 남았습니다.

*[그림] <JsonRenderDevtools /> 인스펙터 3개 탭(Spec 트리와 Props, State steps: 8920, Catalog 17종) 실행 화면입니다.*

*[그림] 동일 KPI 카드의 6종 와이어 페이로드 비교와 팀 상황별 스택 선택 플로우차트입니다.*

`MCP Apps`는 경쟁 도구가 아니라 Claude, ChatGPT, Cursor 안의 iframe 임베드 표준이며, `@json-render/mcp`가 이 규격을 구현합니다.

### Apple M4 Pro 로컬 빌드, 3개 예제 앱, 운영 패턴 실측 요약

**좋았던 점**

- 최소 설치가 6개 패키지 18 MB, 1.73초로 가볍고, React, Vue, Svelte, Solid, shadcn 36종, RN, SwiftUI, Ink, PDF, Email, Image, Remotion, R3F, MCP Apps까지 출력 타깃 폭이 넓습니다.
- Zod 4 화이트리스트, 컴포넌트 스키마 84.2%를 줄이는 도메인 분할, `Object.create(null)` 방어, `autoFixSpec` 2단계 복구, `ElementErrorBoundary`, 64스텝 상한 등 실전 방어 계층이 갖춰져 있습니다.
- 4대 웹 프레임워크에서 `visible: gte 10`과 Todo 동기화를 포함해 같은 스펙이 동일하게 동작하고, `<JsonRenderDevtools />`로 Spec, State, Actions, Stream, Catalog을 한눈에 점검합니다.
- 모델 호출을 분리한 경계 덕분에 Vercel AI SDK(`pipeJsonRender`), Zustand/Redux/Jotai/XState, 정적 `no-ai` 렌더링까지 자유롭게 조합됩니다.

**아쉬웠던 점과 미실측 범위**

- 빈 카탈로그 0종도 `catalog.prompt()`가 16,091자이고 shadcn 36종은 24,464자라서 프롬프트 캐싱과 도메인 분할이 필수입니다.
- `@json-render/yaml`은 바이트를 9.3% 줄이지만 매 줄 재파싱과 diff 계산으로 0.19ms인 JSONL보다 65배 느린 12.46ms가 걸립니다.
- `@json-render/mcp` 서버는 검증 실패 시 원본을 통과시키고 기본 CSP로 `https:` 전체를 허용하므로 운영 전 정책을 조여야 합니다.
- 유료 `AI_GATEWAY_API_KEY` 없이 로컬 모의 스트림으로 검증해 실제 클라우드 LLM 1회 통과율과 OpenUI Lang 실측 토큰 비교는 재지 않았습니다.

### 활용 시나리오

- **Vercel AI SDK 웹 앱에서 사내 디자인 시스템을 지키며 동적 대시보드와 폼을 스트리밍할 때** [직접 확인]: `@json-render/shadcn` 36종(`no-ai`), 6종 분할, `pipeJsonRender` 3단계 점진 스트림(`devtools`), `validateForm`, `ScriptInjector` 차단을 직접 검증했습니다.
- **같은 AI UI 스펙을 React, Vue, Svelte, Solid와 이메일, PDF, 코드 생성까지 멀티 타깃으로 재활용할 때** [직접 확인]: `vite-renderers` 4대 프레임워크 실행 및 `visible: gte 10`과 Todo 동기화(오류 0건), `react-email`(1,373B), `codegen`을 직접 확인했습니다.
- **Claude, ChatGPT, Cursor 안에 인터랙티브 대시보드를 띄우는 MCP Apps 서버를 만들 때** [아이디어]: `@json-render/mcp` 구조와 검증 실패 거부 및 CSP 화이트리스트 래퍼 패턴을 코드로 확인했습니다. 외부 MCP 호스트 실연동은 실행하지 않았습니다.
- **원격 멀티 에이전트(A2A) 표준이나 기존 LangGraph 코파일럿, 고정 도구 카드 채팅만 필요할 때** [일부 확인]: 각각 `Google A2UI`, `CopilotKit + AG-UI`, `assistant-ui`가 목적에 더 맞습니다.

### 설치 전 확인 사항

- [중간] `packages/mcp/src/server.ts:52-53`은 검증 실패 시에도 원본 `spec`을 그대로 iframe에 넘기고 95-98줄 기본 CSP는 `["https:"]` 전체를 허용합니다. 운영 환경에서는 `isError: true` 거부와 사내 도메인 화이트리스트를 적용해야 합니다.
- [중간] `packages/react/src/renderer.tsx:675`는 `Object.hasOwn` 없이 `registry[type]`을 조회합니다. 렌더링 전 `catalog.validate()`를 강제하고 `registry`를 `Object.create(null)` 프록시로 감싸야 합니다.
- [낮음] `catalog.prompt()`는 기본 16,091자(shadcn 36종 24,464자)이고 `jsonSchema({ strict: true })`는 `elements`를 빈 객체로 내보냅니다. 프롬프트 캐싱과 도메인 분할을 함께 쓰고, 모노레포 크기(4.2 GB)와 선빌드 및 `portless` 요구 조건도 확인해야 합니다.

### 시작 명령

Node 24 이상, React 18/19, Zod 4가 필요합니다. 모노레포 `pnpm dev` 대신 각 예제의 `next dev`나 `vite`를 직접 실행하면 전역 `portless` 설치 없이 바로 구동됩니다.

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

- **개요:** LLM이 임의의 HTML/JSX 코드를 생성하게 두는 대신, 개발자가 Zod 4로 등록한 **컴포넌트와 액션 카탈로그** 안에서만 JSONL 패치(RFC 6902)나 YAML 스펙을 스트리밍해 **React, Vue, Svelte, Solid, React Native, SwiftUI, Ink TUI, PDF, 이메일, 영상, 3D, MCP Apps**까지 그리는 Generative UI 프레임워크입니다.
- **실행 결과:** Apple M4 Pro에서 최소 설치는 6개 패키지 18 MB, 1.73초로 끝났고, 전체 모노레포 31개 패키지 빌드 11.68초 후 Vitest **94파일 1,582/1,582 통과**를 확인했습니다. shadcn 36종을 담은 `examples/no-ai`, React 19, Vue 3, Svelte 5, SolidJS에서 동일 스펙을 동시 실행하는 `examples/vite-renderers`, 로컬 모의 `pipeJsonRender` 스트림과 `<JsonRenderDevtools />`에서 점진 패치 렌더링, 미등록 `ScriptInjector` 차단, 8,420에서 9,420으로 올리는 `setState` 액션, 64스텝 무한 루프 상한, 프로토타입 오염 방어까지 검증했습니다. 실모델 API 키 없이 모의 스트림으로 검증해 실제 LLM 생성 정확도와 TTFT는 측정하지 않았습니다.
- **적합한 환경:** Vercel AI SDK 기반 웹 앱이나 웹, 이메일, PDF, TUI, MCP Apps 멀티 타깃 환경에서 사내 디자인 시스템을 유지하며 안전한 동적 UI를 스트리밍하려는 팀에 맞습니다. 원격 멀티 에이전트 표준(A2A)은 **Google A2UI**, 기존 LangGraph/ADK 에이전트에 풀스택 코파일럿을 붙일 때는 **CopilotKit + AG-UI**, 출력 토큰 절감이 최우선이면 **Thesys OpenUI**, 완성형 채팅 UX 위의 고정 도구 카드만 필요할 때는 **assistant-ui**가 더 적합합니다.

LLM으로 대시보드나 입력 폼을 실시간 렌더링할 때는 자유도와 안전성이 충돌합니다. 모델에게 Raw HTML이나 JSX 코드를 통째로 생성시키면 자유도는 높지만 없는 컴포넌트를 지어내거나 사내 디자인 토큰을 무시하고, `onerror` 같은 스크립트 주입 취약점이 생기며, 스트리밍 도중 닫히지 않은 태그 때문에 화면이 깨집니다. 반대로 고정된 도구 결과 카드 몇 개만 미리 만들어 두면 안전하지만 질문에 맞춰 레이아웃을 조합할 수 없습니다.

`vercel-labs/json-render`(v0.23.2, Apache-2.0, 스타 19,977개)는 이 문제를 선언형 스펙으로 풉니다. **모델은 코드 대신 어떤 컴포넌트를 어떤 값으로 배치할지만 JSON 패치나 YAML로 스트리밍하고, 앱은 개발자가 미리 등록한 카탈로그 컴포넌트로만 화면을 그립니다.** 모델 호출은 직접 맡지 않아 Vercel AI SDK나 OpenAI/Anthropic SDK 등 기존 파이프라인에 그대로 끼워 넣을 수 있습니다. 같은 JSON 스펙 하나로 React, Vue, Svelte, Solid 웹 앱부터 PDF, 이메일, 터미널 Ink, 3D R3F, 영상 Remotion, MCP Apps까지 15개가 넘는 타깃으로 렌더링됩니다.

*[그림] examples/devtools를 로컬 pipeJsonRender() 모의 스트림으로 구동한 실행 화면입니다. 왼쪽 채팅창에 Fitness Tracker 카드가 점진 렌더링됐고 +500 Steps 2회 클릭으로 값이 9,420으로 올랐으며, 미등록 ScriptInjector는 차단됐고 오른쪽 <JsonRenderDevtools /> Stream 패널에 RFC 6902 add 패치가 실시간으로 쌓입니다.*

## 문법과 어휘를 분리한 4계층 구조

`json-render` 저장소는 2026년 1월 공개 이후 11개월 만에 공개 `@json-render/*` 31개와 내부 설정 3개를 합친 **34개 패키지**, **24개 실행 예제**, **32개 에이전트 스킬** `skills/*/SKILL.md`, SwiftUI용 `Package.swift`까지 갖춘 모노레포로 확장됐습니다. 그럼에도 핵심 엔진인 `@json-render/core`의 런타임 의존성은 **Zod 4(`zod@^4.3.6`) 하나**뿐입니다.

`packages/core/src/schema.ts`가 전체 설계의 뼈대를 잡으며 문법에 해당하는 **Schema**와 어휘에 해당하는 **Catalog**를 분리합니다.

- **Schema (`defineSchema`):** 스펙의 구조를 정의합니다. React/Vue/Svelte/Solid용 기본 스키마는 `{ root, elements, state }` 평탄화(Flat) 맵을 쓰고, Remotion은 타임라인 스키마, Next.js/TanStack Start는 라우트, 레이아웃, 메타데이터가 포함된 풀앱 스키마를 씁니다.
- **Catalog (`defineCatalog`):** 앱에서 AI에게 허용할 컴포넌트 이름, Zod 4 `props` 스키마, `slots`, `events`, `actions` 목록을 화이트리스트로 선언합니다. 한 번 정의해 두면 시스템 프롬프트용 `catalog.prompt()`, Structured Outputs용 `catalog.jsonSchema()`, 런타임 검증용 `catalog.validate()` 세 가지를 같은 정의에서 생성합니다.

*[그림] packages/core/src/와 34개 패키지 소스 코드를 바탕으로 정리한 json-render 4계층 아키텍처입니다. 모델 호출을 분리하고 카탈로그, 와이어 스트림, 검증 및 복구, 멀티 타깃 런타임 순으로 책임을 나눕니다.*

### 줄 단위 JSONL 패치로 점진 렌더링하고 Mixed Stream으로 텍스트와 UI 분리

일반 JSON 트리는 마지막 닫는 중괄호 `}`가 도착하기 전까지 유효한 객체가 아닙니다. `json-render`는 이를 해결하려고 **평탄화된 요소 맵과 줄 단위 RFC 6902 JSON Patch(SpecStream)**를 기본 와이어 포맷으로 채택했습니다(`packages/core/src/types.ts:630-985`). 모델이 한 줄씩 패치를 출력하면 `createSpecStreamCompiler`가 개행 문자마다 즉시 `add`, `replace`, `remove`, `move`, `copy`, `test`를 적용해 UI를 점진적으로 그립니다.

```
{"op":"add","path":"/root","value":"dash"}
{"op":"add","path":"/state","value":{"region":"APAC","revenue":128450}}
{"op":"add","path":"/elements/dash","value":{"type":"Card","props":{"title":"Q4 KPI"},"children":["m1"]}}
{"op":"add","path":"/elements/m1","value":{"type":"Metric","props":{"label":"Revenue","value":{"$state":"/revenue"}},"children":[]}}
```

채팅 앱처럼 설명 문장과 UI가 섞일 때는 `createMixedStreamParser`와 Vercel AI SDK용 `pipeJsonRender()` 및 `createJsonRenderTransform()`이 처리합니다(`types.ts:991-1300`). 내부 상태 머신 `createStreamScanner`가 일반 텍스트는 지연 없이 그대로 내보내고, `{`나 백틱으로 시작하는 후보 줄과 ```` ```spec ```` 펜스 안의 JSONL 패치만 가로채 `SPEC_DATA_PART`(`data-spec`) 청크로 분리합니다.

와이어 포맷과 수정 모드도 선택할 수 있습니다. 첫째, **`@json-render/yaml`**(`packages/yaml/src/parser.ts`)은 JSON 따옴표와 중괄호 부담을 줄이려고 YAML 1.2 스트리밍 파서를 제공합니다. 개행이 올 때마다 누적 YAML을 `yaml.parse()`로 파싱하고 직전 스냅샷과 `diffToPatches()`로 비교해 동일한 RFC 6902 패치를 내보냅니다. 둘째, 기존 UI를 후속 질문으로 고칠 때는 **Edit Mode 3종**(`packages/core/src/edit-modes.ts`)인 RFC 6902 `patch`, RFC 7396 `merge`(`__json_edit: true`), POSIX `diff` 중에서 골라 전체 UI 재생성 없이 변경분만 수정합니다.

### 데이터 바인딩, 64스텝 상한, 2단계 자동 복구 내장

`@json-render/core`는 정적 화면뿐 아니라 인터랙티브 앱을 구현하기 위한 선언형 런타임 문법과 안전장치를 내장합니다.

- **동적 Prop 표현식 (`props.ts`):** 전역 상태 읽기 `$state`, 반복 항목 `$item`과 `$index`, 양방향 폼 바인딩 `$bindState`와 `$bindItem`, 조건 분기 `$cond`/`$then`/`$else`, 문자열 보간 `$template`, 호스트 등록 함수 호출 `$computed`, `@json-render/directives`의 8종 지시어인 `$format`, `$math`, `$concat`, `$count`, `$truncate`, `$pluralize`, `$join`, `$t`를 지원합니다.
- **상태 스토어와 연쇄 반응:** 기본 `StateProvider` 외에 `@json-render/zustand`, `redux`, `jotai`, `xstate` 어댑터로 기존 앱 스토어를 그대로 연결할 수 있고, 요소의 `watch` 필드로 국가 선택 시 도시 목록을 갱신하는 식의 연쇄 상태 변경을 선언합니다.
- **액션 체이닝과 안전장치 (`actions.ts`):** `on.press` 같은 이벤트에 `confirm` 확인 모달과 `onSuccess`, `onError` 다단계 체인을 걸 수 있습니다. `watch`나 `onSuccess` 순환 참조로 무한 루프가 돌지 않도록 `WeakMap` 기반 공유 예산인 **`DEFAULT_MAX_ACTION_STEPS = 64`**(`actions.ts:170, 247`)로 실행 횟수를 제한합니다.
- **LLM 환각 자동 복구 (`spec-validator.ts`):** LLM이 `visible`, `on`, `repeat`, `watch`를 요소 최상위가 아니라 `props` 안쪽에 잘못 넣거나 없는 자식 키를 참조하는 경우를 `validateSpec()`이 13종 오류 코드로 잡아냅니다. `autoFixSpec()`은 잘못 배치된 필드만 옮기는 **무손실 수정 `lossy: false`**와 유령 자식 참조까지 제거하는 **손실 수정 `lossy: true`**를 구분해 재프롬프트 루프와 최종 복구 단계를 나눠 구성하게 합니다.
- **렌더러 격리 (`packages/react/src/renderer.tsx`):** 모든 요소를 개별 `ElementErrorBoundary`(`renderer.tsx:127-162`)로 감싸 컴포넌트 하나에서 오류가 나도 페이지 전체가 중단되지 않습니다.

### 모노레포 34개 패키지 구성

| 분류 | 패키지 `@json-render/*` | 역할 |
| --- | --- | --- |
| **코어 및 포맷** | `core`, `yaml`, `directives`, `codegen` | 스키마, 카탈로그, SpecStream, 검증, 동적 식, YAML 1.2 스트리밍, 8종 지시어, JSX 코드 생성 유틸 |
| **웹 렌더러** | `react`, `vue`, `svelte`, `solid`, `next`, `tanstack-start` | 4대 프레임워크 렌더러와 Next.js/TanStack Start 풀앱 라우트, SSR, 메타데이터 렌더러 |
| **프리빌트 UI** | `shadcn`, `shadcn-svelte` | Radix/Tailwind 기반 36종 React 컴포넌트 및 36종 Svelte 5 컴포넌트 카탈로그와 구현 |
| **모바일 및 네이티브** | `react-native`, `swift/` (`Package.swift`) | React Native 모바일 컴포넌트, SwiftUI 네이티브 패키지 |
| **문서, 미디어, 3D** | `react-pdf`, `react-email`, `image`, `remotion`, `react-three-fiber` | PDF 문서, HTML/텍스트 이메일, Satori OG 이미지(SVG/PNG), Remotion 영상, 3D 및 Gaussian Splatting |
| **에이전트 및 TUI** | `mcp`, `ink`, `chat` | MCP Apps `ui://` iframe, Ink 터미널 TUI, Slack, Teams, Discord, Google Chat 카드 |
| **상태 및 개발도구** | `redux`, `zustand`, `jotai`, `xstate`, `devtools` 외 4개 어댑터 | 외부 상태 관리 어댑터 4종과 Spec/State/Actions/Stream/Picker 실시간 DevTools |

## 설치, 빌드, 실행 검증

Apple M4 Pro(macOS 27.2.1, 24 GB RAM, Node v24.16.0) 환경의 임시 디렉토리 `/tmp/json-render-run`에 저장소를 클론해 4단계로 검증했습니다. 1) 최소 소비자 설치와 전체 모노레포 설치 및 테스트, 2) AI 키 없는 `examples/no-ai`와 4대 프레임워크 `examples/vite-renderers` 실행, 3) 로컬 모의 `pipeJsonRender` 스트림을 연결한 `examples/devtools` 검증, 4) 보안, YAML, 가드레일, 멀티 타깃 Node 검증 스크립트 실행입니다.

### 최소 설치 18 MB, 선빌드 후 Vitest 1,582개 테스트 전체 통과

일반 앱에서 `@json-render/core`, `@json-render/react`, `zod`, `react`만 새로 설치하면 **6개 패키지, `node_modules` 18 MB, 소요 시간 1.73초**로 끝납니다. 반면 34개 패키지와 24개 예제가 든 공식 모노레포를 `pnpm install --frozen-lockfile`로 설치하면 **40.5초(벽시계 41.31초), 4.2 GB**가 소요됩니다.

설치 직후 바로 `pnpm test`를 실행하면 94개 테스트 파일 중 67개가 `Failed to resolve entry for package "@json-render/core"` 오류로 실패합니다. 워크스페이스 패키지들이 `exports`를 빌드 산출물인 `./dist/index.mjs`로 가리키므로 테스트 전에 패키지를 먼저 빌드해야 합니다. `pnpm turbo run build --filter='./packages/*'`로 31개 패키지를 11.68초에 빌드한 뒤 다시 `pnpm test`를 실행하자 **94파일, 1,582개 테스트가 6.57초 만에 100% 통과**했습니다.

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

모노레포의 모든 `pnpm dev` 스크립트는 `predev`에서 전역 `portless` CLI 설치 여부를 검사해 없으면 종료됩니다(`npm i -g portless` 필요). 전역 도구를 설치하지 않으려면 각 예제 폴더에서 `./node_modules/.bin/next dev --port 3411`이나 `./node_modules/.bin/vite --port 3412`를 직접 호출하면 됩니다.

### AI 키 없이 shadcn 36종과 4대 프레임워크 동일 스펙 동작 확인

Next.js 16과 `@json-render/shadcn`으로 구성된 `examples/no-ai`를 로컬 3411 포트에 띄워 Chrome Playwright로 탭을 전환하며 검증했습니다. **Status Dashboard** 탭은 알림 배너, 지연시간 테이블, 아코디언을 정적 JSON 스펙만으로 그렸고, **Registration Form** 탭에서 빈 값으로 `Register` 버튼을 누르자 `validateForm` 액션이 실행돼 필수 입력 4개 필드의 빨간 검증 오류가 즉시 표시됐습니다(콘솔 페이지 오류 0건).

*[그림] examples/no-ai의 Status Dashboard 실행 화면입니다. LLM 호출이나 백엔드 없이 정적 JSON 스펙만으로 @json-render/shadcn 36종 중 Alert, Table, Accordion 조합이 렌더링됩니다.*

*[그림] examples/no-ai의 Registration Form에서 빈 값으로 Register를 클릭한 직후 화면입니다. $bindState, checks, validateForm 내장 검증이 인라인 오류 메시지를 표시합니다.*

이어서 Vite 7 기반 `examples/vite-renderers`를 3412 포트에 띄워 **동일한 JSON Spec**이 React 19, Vue 3, Svelte 5 Runes, SolidJS 4개 렌더러에서 똑같이 동작하는지 확인했습니다. 각 프레임워크 탭에서 `+` 버튼을 각각 2회, 3회, 4회, 5회 클릭해 Counter 값이 `2 / 3 / 4 / 5`로 독립 반응하는 것을 확인했고, 4개 모두 페이지 오류 0건으로 동일한 레이아웃과 Todo 인터랙션을 처리했습니다.

*[그림] examples/vite-renderers 4개 탭을 각각 구동해 합친 2x2 캡처입니다. 같은 spec.ts가 React(2), Vue(3), Svelte(4), Solid(5) 렌더러에서 동일한 UI와 독립 상태로 동작합니다.*

카운터 증감 외에 **조건부 가시성(`visible`)과 반복 리스트 상태 동기화**도 프레임워크 간에 동일하게 동작하는지 확인했습니다. `examples/vite-renderers/src/spec.ts`에는 `count >= 10`일 때만 나타나는 조건부 배지 `visible: { $state: "/count", gte: 10 }`와 `repeat` 및 `toggleItem` 액션이 결합된 Todo 목록이 들어 있습니다. 초기 상태 `count=0`, Todo 1/3에서 `+` 버튼을 10회 누르고 미완료 Todo 2건을 클릭하자, React 19와 Svelte 5 Runes 모두 10번째 클릭 즉시 **Milestone reached: 10!** 배지를 띄우고 Todo 3/3을 취소선 완료 상태로 바꿨습니다.

*[그림] examples/vite-renderers의 동일 spec.ts로 조건부 가시성(visible: { $state: "/count", gte: 10 })과 toggleItem Todo 인터랙션 전후를 실측한 화면입니다. React 19와 Svelte 5 모두 count=10 도달 즉시 Milestone 배지가 나타나고 Todo 3/3이 완료됩니다.*

### 로컬 모의 SpecStream으로 점진 조립과 미등록 컴포넌트 차단 검증

`examples/devtools`는 `AI_GATEWAY_API_KEY`가 없으면 `/api/chat`에서 HTTP 500을 반환합니다. 외부 유료 API 키 없이도 `ReadableStream`에서 `pipeJsonRender()`, `SPEC_DATA_PART`, `@ai-sdk/react` `useChat`, `buildSpecFromParts`, `<Renderer />`, `<JsonRenderDevtools />`로 이어지는 **스트리밍 파이프라인 전체**를 검증하려고 임시 클론의 `examples/devtools/app/api/chat/route.ts`에 RFC 6902 SpecStream 14줄을 내보내는 로컬 모의 스트림(전체 응답 검증 및 줄당 260ms 단계별 캡처)을 연결했습니다. 스트림 마지막 줄에는 카탈로그에 없는 악성 컴포넌트 `ScriptInjector` `<img src=x onerror=alert(1)>`를 의도적으로 넣었습니다.

줄당 260ms 간격으로 SpecStream 패치가 도착하는 과정을 `t ≈ 1.1s`, `2.5s`, `5.3s` 세 시점에 연속 캡처해 점진 조립 동작을 확인했습니다. Stage 1에서는 `/root`, `/state`, `Card` 패치가 도착하자마자 빈 카드 골격(`Spec 2`)이 먼저 마운트되고, Stage 2에서는 `Grid`, `Metric` 3종, `ProgressBar`, `Callout`이 채워지며 `Spec 8`이 되고, Stage 3에서는 `+500 Steps` 버튼과 `84% Goal` 배지까지 완성돼 `Spec 12`가 되는 동안 마지막 `ScriptInjector` 패치는 DOM에 주입되지 않고 차단됐습니다.

*[그림] examples/devtools에서 줄당 260ms 간격의 pipeJsonRender() 모의 스트림이 도착하며 화면이 점진 조립되는 3단계 캡처입니다. 아래 Stream 패널에 RFC 6902 add 패치가 누적될 때마다 Spec 2 → 8 → 12로 컴포넌트가 즉시 마운트됩니다.*

브라우저에서 `Dashboard` 버튼을 누르자 설명 텍스트와 Fitness Tracker 카드가 점진적으로 나타났고, 콘솔에는 `No renderer for component type: ScriptInjector` 경고만 남긴 채 스크립트는 DOM에 주입되지 않았습니다. `+500 Steps` 버튼을 두 번 눌러 상태를 8,420에서 9,420으로 올린 뒤 `{}` 배지로 `<JsonRenderDevtools />`를 열자, **Stream** 탭에는 RFC 6902 `add` 패치가, **Actions** 탭에는 `setState {"statePath":"/mgctmzv/steps",...} ok 0ms` 실행 기록 두 건이 실시간으로 남아 있었습니다.

*[그림] +500 Steps 버튼을 두 번 눌러 8420 → 9420으로 갱신한 뒤 <JsonRenderDevtools />의 Actions 패널을 연 화면입니다. setState 액션 2건과 처리 시간(0ms)이 실시간으로 기록됩니다.*

`<JsonRenderDevtools />`는 Actions와 Stream 탭 외에도 **Spec, State, Catalog 세 인스펙터 탭**을 제공합니다. `+500 Steps`를 한 번 눌러 `steps`를 `8,420 → 8,920`으로 바꾼 직후 세 탭을 차례로 확인했습니다. **Spec 탭**에서는 평탄화 `elements` 맵이 `Card → Stack → Grid → Metric` 계층 트리로 펼쳐지고 선택한 `Card` 요소가 화면에 파란 박스로 강조되며 오른쪽에 실제 Props JSON이 표시됐습니다. **State 탭**에는 메시지 ID로 네임스페이스된 `/meuygiu/steps: 8920` 등 5개 실시간 상태 값이 즉시 반영됐고, **Catalog 탭**에서는 이 앱에 등록된 17개 Zod 4 컴포넌트와 각 Props 타입 화이트리스트를 검색할 수 있었습니다.

*[그림] <JsonRenderDevtools />의 Spec, State, Catalog 3개 인스펙터 탭을 차례로 캡처한 화면입니다. 선택 요소의 Props JSON, 클릭 직후 갱신된 라이브 State(steps: 8920), 17종 허용 컴포넌트 스키마를 한 패널에서 확인할 수 있습니다.*

실행 중 확인한 주의점도 있습니다. `examples/devtools/app/page.tsx:112`가 `<Renderer spec={spec} registry={registry} />`에 `loading={isStreaming}`을 넘기지 않아, 스트리밍 도중 부모 `Card` 패치가 자식 `Stack` 패치보다 먼저 도착할 때마다 콘솔에 `[json-render] Missing element ... referenced as child of "Card"` 경고가 여러 번 출력됐습니다. 실서비스에서 스트리밍할 때는 `loading={isStreaming}`을 함께 전달해야 미도착 자식 경고를 막을 수 있습니다.

### JSONL 파싱 0.19ms 대 YAML 12.46ms, 보안 프로브 3종 전체 차단

빌드된 `@json-render/*` 패키지를 직접 불러와 핵심 엔진 동작 7가지를 `verify-engine.mjs`로 측정했습니다.

*[그림] 빌드된 @json-render/{core,react,yaml,directives,codegen,react-email}을 직접 실행한 검증 터미널 출력입니다.*

스크립트 실행으로 확인한 주요 수치는 다음과 같습니다.

1. **시스템 프롬프트 기본 크기:** 컴포넌트 1개만 등록해도 `catalog.prompt()`는 **16,211자**이며, 3개 컴포넌트 기준 `standalone`은 16,533자, `inline`은 17,099자로 약 4,000토큰 이상입니다. 내장 액션, 동적 표현식, 조건부 가시성, RFC 6902 규칙 전체가 포함되므로 운영 환경에서는 **프롬프트 캐싱(Prompt Caching)**을 켜야 반복 입력 토큰 비용을 줄일 수 있습니다.
2. **Strict JSON Schema의 `elements` 공백:** `catalog.jsonSchema({ strict: true })`를 호출하면 OpenAI/Gemini Structured Outputs의 `additionalProperties: false` 필수 제약 때문에 동적 키 맵인 `elements`가 `{"type":"object","properties":{},"required":[],"additionalProperties":false}`로 비워집니다. 이는 `schema.ts:142-148`에도 명시된 한계이므로 `strict` 스키마에만 의존하지 않고 `catalog.prompt()` 설명과 `catalog.validate()` 사후 검증을 함께 써야 합니다.
3. **JSONL SpecStream 대 YAML 와이어 포맷 비교:** 같은 6-패치 대시보드 스펙을 24바이트 청크로 스트리밍했을 때, **JSONL은 852바이트, 6패치, 6렌더 프레임, 0.19ms**였고, **YAML은 773바이트(9.3% 절감), 41 diff 패치, 25렌더 프레임, 12.46ms**였습니다. YAML이 와이어 크기는 줄이지만 개행마다 전체 YAML을 재파싱하고 diff를 계산해 CPU 시간은 약 65배, 중간 렌더 프레임은 4배 늘었습니다.
4. **지시어 검증 조건:** `$format`(`$128,450.00`으로 정상 포맷) 같은 커스텀 지시어를 쓴 스펙은 `catalog.validate(spec)`만 호출하면 `false`가 나오며, `catalog.validate(spec, { directives: standardDirectives })`로 런타임과 같은 지시어 목록을 넘겨야 `true`가 됩니다.
5. **보안 프로브 3종:** 미등록 `ScriptInjector`는 Zod가 `expected one of "Card"|"Metric"|"Button"`으로 즉시 차단했고, `applySpecStreamPatch`에 `/__proto__/polluted`와 `/constructor/prototype/polluted2`를 주입해도 `types.ts:422, 441`의 `__proto__` 거부와 `Object.hasOwn` 중간 경로 격리 덕분에 `({}).polluted === undefined`로 프로토타입 오염을 막았습니다. `onSuccess` 자기 순환 액션은 `DEFAULT_MAX_ACTION_STEPS=64` 상한에 걸려 65번째 스텝에서 경고 후 중단됐습니다.
6. **자동 복구와 멀티 타깃:** `autoFixSpec(broken, { lossy: false })`는 `props` 안에 잘못 들어간 `visible`과 `on` 2건만 무손실 이동하고 유령 자식은 남겨 `valid=false` 상태로 모델 재시도 여지를 두며, `lossy: true`는 유령 자식까지 정리해 `valid=true`로 복구했습니다. 같은 스펙 구조에서 `@json-render/codegen`은 사용 컴포넌트, 상태 경로, 액션을 추출했고, `@json-render/react-email`은 1,373바이트 HTML 이메일과 평문 텍스트를 동시에 생성했습니다.

## 운영 도입 시 토큰 절감, 보안 강화, 스트리밍 복구 패턴

실서비스에 `json-render`를 도입할 때는 4단계 실측과 소스 감사에서 확인한 4가지 지점을 보완해야 합니다. **1) 16 KB 이상 기본 프롬프트 토큰 부담**, **2) `renderer.tsx:675` 일반 객체 프로토타입 키 조회**, **3) `@json-render/mcp`의 검증 실패 fallback 통과 및 `https:` 와일드카드 CSP**, **4) 스트리밍 중 깨진 JSONL 줄과 미도착 자식 복구**를 코드 패턴으로 정리하고 `verify-production-patterns.mjs`로 재현해 검증했습니다.

*[그림] json-render를 실제 서비스에 도입할 때 적용할 4단계 방어 아키텍처와 Apple M4 Pro에서 실측한 @json-render/shadcn 카탈로그 분할 결과입니다.*

### 1. 카탈로그 6종 분할과 프롬프트 캐싱으로 컴포넌트 스키마 84.2% 절감

`@json-render/shadcn` 36종을 통째로 `defineCatalog()`에 넣으면 `catalog.prompt()` 길이가 **24,464자(약 6,116토큰)**까지 늘어납니다. 반면 0개 컴포넌트짜리 빈 카탈로그의 `catalog.prompt()`를 따로 측정하면 **16,091자**로 약 4,023토큰입니다. 전체 프롬프트의 약 2/3는 RFC 6902 패치 규칙, 동적 식, 가시성 문법을 설명하는 **고정 프리앰블**이고, 나머지 **8,373자**가 36개 컴포넌트 스키마 정의부입니다.

운영 환경에서는 두 가지를 함께 적용합니다. 첫째, **도메인별 서브 카탈로그 분할**로 대시보드, 입력 폼, 알림 카드 등 의도에 따라 5~8개 컴포넌트만 LLM에 노출합니다. 실제로 `@json-render/shadcn` 36종에서 Dashboard 6종(`Card·Stack·Grid·Heading·Text·Table`)만 분리하니 전체 프롬프트는 `24,464 → 17,410자(-28.8%)`로, 순수 컴포넌트 정의부는 **`8,373 → 1,319자(-84.2%)`**로 줄었습니다. Form 6종은 `19,695자, -19.5%`, 최소 커스텀 2종은 `16,598자, -32.2%`였습니다. 둘째, 앞쪽 고정 16.1 KB 문법 프리앰블은 **Anthropic/OpenAI Prompt Caching**으로 묶고, 후속 수정 턴에는 `editMode: "patch"`를 켜서 전체 스펙 재생성 대신 변경 패치만 받습니다.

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

### 2. Zod 4 카탈로그 검증 강제와 Null-Prototype 레지스트리로 프로토타입 조회 차단

커스텀 사내 컴포넌트를 노출할 때는 `z.enum()`, `z.string()` 같은 엄격한 Zod 4 스키마로 카탈로그를 선언하고, 모델이나 외부 API에서 넘어온 스펙을 렌더링하기 전에 항상 `catalog.validate(spec, { directives })`를 실행해야 합니다. `KpiCard`와 `AlertBanner` 2종만 등록한 커스텀 카탈로그에 정상 `KpiCard`, 미등록 `EvilIframe`, 숫자 `value: 128450`과 `trend: "hacked"`로 타입과 열거형이 깨진 `KpiCard`를 각각 통과시켜 보니 정상 스펙만 `success=true`였고 나머지 둘은 Zod 4가 경로와 허용 옵션 목록을 출력하며 차단했습니다.

아울러 `packages/react/src/renderer.tsx:675`의 `registry[resolvedElement.type]` 일반 객체 조회도 렌더러 래퍼 단계에서 막을 수 있습니다. 일반 객체 리터럴은 `plainRegistry["toString"]`과 `["constructor"]`가 `function`을, `["__proto__"]`가 `object`를 반환하지만, **`Object.create(null)` 기반 Null-Prototype 레지스트리**로 바꾸거나 `Object.hasOwn()` 검사 프록시를 씌우면 세 프로브 키 모두 `undefined`를 반환합니다.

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

### 3. @json-render/mcp 검증 실패 즉시 거부와 CSP 도메인 화이트리스트 적용

`@json-render/mcp`를 Claude Desktop, Cursor, ChatGPT용 사내 MCP Apps 서버로 쓸 때는 기본 핸들러의 두 설정을 보강해야 합니다. `packages/mcp/src/server.ts:52-53`은 `catalog.validate(spec)`가 실패해도 원본 `spec`을 fallback으로 그대로 iframe에 내려보내고, 같은 파일 95-98줄은 기본 CSP의 `resourceDomains`와 `connectDomains`에 `["https:"]` 전체를 열어 둡니다. 운영 서버에서는 검증 실패 즉시 `isError: true`를 반환해 미등록 컴포넌트가 호스트 iframe에 도달하지 못하게 막고, CSP 도메인을 사내 정적 자산 CDN과 API 오리진으로 제한해야 합니다. MCP 도구 `description`에 16 KB 프롬프트 전체를 넣으면 호스트의 모든 대화 턴 컨텍스트를 차지하므로 도메인별 5~8종 요약 스키마만 싣습니다.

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

### 4. loading 전달과 autoFixSpec 2단계 파이프라인으로 스트리밍 에러 복구

실제 네트워크와 LLM 스트림에서는 응답이 중간에 끊겨 불완전한 JSONL 줄이 들어오거나 부모 패치가 자식 패치보다 먼저 도착하고, LLM이 `visible`을 `props` 안에 잘못 넣기도 합니다. `createSpecStreamCompiler()`는 깨진 JSONL 줄을 예외 없이 건너뛰어 직전까지의 유효 UI를 유지합니다. 여기에 **1) 스트리밍 중 `<Renderer loading={isStreaming} />`를 넘겨 미도착 자식 경고를 막고**, **2) 스트림 종료 시 `autoFixSpec(spec, { lossy: false })`로 무손실 이동 후 `validateSpec()`을 실행해 실패하면 모델에 1회 패치 재요청을 보내며**, **3) 재요청도 실패하거나 타임아웃이 나면 `autoFixSpec(spec, { lossy: true })`로 유령 자식 참조를 정리해 부분 화면을 렌더링**하는 2단계 복구 파이프라인을 붙입니다.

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

*[그림] verify-production-patterns.mjs를 빌드된 @json-render/\* 패키지 위에서 실행한 터미널 출력입니다. 카탈로그 분할(-84.2% 컴포넌트 스키마), Zod 4 허용 및 차단, Object.create(null) 프로토타입 키 방어, 깨진 JSONL 스트림 복구, 강화된 MCP 정책까지 검증했습니다.*

## 주요 Generative UI 오픈소스 6종 비교

2026년 Generative UI 생태계는 담당 계층에 따라 4층 구조로 나뉩니다. `json-render`를 정확히 평가하려면 같은 포맷 계층의 직접 대안인 **Google A2UI**와 **Thesys OpenUI**뿐 아니라 전송 계층 **AG-UI**, 상위 앱 및 채팅 프레임워크인 **CopilotKit**, **assistant-ui**, **Tambo**, 외부 채팅 호스트 표준인 **MCP Apps**까지 함께 비교해야 합니다.

*[그림] 2026-12-06 GitHub API 실측 수치와 각 프로젝트 공식 README 및 스펙을 기준으로 정리한 Generative UI 4계층 지도와 6종 비교 매트릭스입니다.*

### 6개 주요 프로젝트 비교표 (2026-12-06 GitHub 기준)

| 프로젝트 및 저장소 | 스타 및 라이선스 | 프로토콜 및 포맷 | 스트리밍 방식 | 프레임워크 및 타깃 | 보안 및 가드레일 | 상태, 액션, 에이전트 |
| --- | --- | --- | --- | --- | --- | --- |
| **json-render** `vercel-labs/json-render` | 스타 19,977개 Apache-2.0 | Flat Spec + JSONL Patch(RFC 6902) / YAML 1.2 / Edit 3모드 | 줄 단위 증분 패치, `pipeJsonRender` AI SDK v6 | React, Vue, Svelte, Solid, RN, SwiftUI, Ink, PDF, Email, Image, Remotion, R3F, MCP | Zod 4 카탈로그 화이트리스트, `autoFixSpec`, 64스텝 상한, 코드 실행 0 | `$bindState`, `watch`, `confirm`, 4종 Store 어댑터, 모델 호출 비포함 |
| **Google A2UI** `a2ui-project/a2ui` | 스타 19,404개 Apache-2.0 | v1.0 평탄화 인접 리스트 `createSurface`, `updateComponents`, `updateDataModel` | JSON 메시지 스트림, AG-UI, A2A, MCP, SSE 전송 중립 | React, Angular, Lit `@a2ui/web_core`, Flutter, SwiftUI, Jetpack Compose | 선언형 카탈로그와 `@checks`, 신뢰 경계 밖 원격 에이전트 상정 | `@path` 바인딩, `@call` 함수, 버튼 `action.event`, Fieldbook [A2UI 실측 글](2026-12-01-a2ui.html) 참고 |
| **CopilotKit + AG-UI** `CopilotKit/CopilotKit` `ag-ui-protocol/ag-ui` | 스타 39,153개 + 스타 22,675개 MIT | AG-UI 1.0 양방향 이벤트 스트림 + A2UI 1.0, MCP Apps 네이티브 탑재 | SSE/WebSocket 기반 타입드 이벤트, 토큰, 툴, 상태 패치, HITL | React, Angular, Vue, RN, Slack, Teams 및 백엔드 LangGraph, ADK, CrewAI, Mastra | 등록 툴/A2UI 카탈로그 + Human-in-the-Loop 승인 게이트 | 풀스택 에이전트 런타임, 양방향 공유 상태, 서브에이전트, 지속 학습 포함 |
| **Thesys OpenUI** `thesysdev/openui` | 스타 18,672개 MIT | **OpenUI Lang** 라인 기반 압축 DSL | DSL 전용 스트리밍 파서, JSON 대비 최대 67% 토큰 절감 표방 | React, Vue, Svelte, Angular 및 React 내장 차트, 폼, 테이블, 채팅 UI | 컴포넌트 라이브러리 기반 프롬프트 생성, 화이트리스트 파싱 | 내장 컴포넌트 라이브러리 + 스트리밍 렌더러 + 채팅/코파일럿 스캐폴드 |
| **assistant-ui** `assistant-ui/assistant-ui` | 스타 13,554개 MIT | Tool-Call UI 매핑 `makeAssistantToolUI` | Vercel AI SDK, LangGraph 스트림 위 도구 인자/결과 스트리밍 | React 전용, Headless / shadcn 스타일 채팅 프리미티브 | 개발자가 작성한 정적 React 도구 UI만 마운트해 예측 가능성 확보 | 스레드, 브랜치, 파일 첨부, 승인 카드 등 완성형 채팅 UX 런타임 |
| **Tambo** `tambo-ai/tambo` | 스타 11,225개 MIT | Zod 등록 React 컴포넌트 + 대화/에이전트 백엔드 | 컴포넌트 Props 점진 스트리밍, 재연결 및 취소 내장 | React 전용 + MCP 클라이언트 연동 | Zod 스키마 기반 컴포넌트 화이트리스트 | 지속 상태 Interactable 컴포넌트, **주의: Tambo Cloud 2026-10-31 종료** |
| **MCP Apps** `modelcontextprotocol/ext-apps` | 스타 3,203개 Apache-2.0 | `ui://` HTML 리소스 + JSON-RPC `ontoolresult` 호스트 표준 | MCP 도구 결과 전달, 호스트 iframe 내 렌더링 | Claude, ChatGPT, Cursor, VS Code 등 외부 AI 채팅 호스트 | 브라우저 샌드박스 iframe + CSP 선언 | 경쟁 도구가 아닌 **임베드 타깃**이며 `@json-render/mcp`가 이 표준을 구현 |

### 계층별 역할과 오픈소스 선택 포인트 4가지

- **`json-render` 대 `Google A2UI`:** 둘 다 Apache-2.0 라이선스에 스타 약 1.9~2.0만 개 규모이며 평탄화 JSON과 카탈로그 화이트리스트 방식을 씁니다. 차이는 **앱 내부 멀티 타깃 프레임워크인지 원격 에이전트 간 오픈 프로토콜인지**에 있습니다. `json-render`는 Zod 4, Vercel AI SDK, shadcn 36종, DevTools, 이메일/PDF/TUI/영상/3D까지 웹 개발자 경험(DX)과 출력 타깃 폭이 넓습니다. 반면 **Google A2UI**는 A2A, AG-UI, MCP 전송과 분리된 스펙을 앞세워 앱 밖의 외부 원격 에이전트가 Android Jetpack Compose, Flutter, iOS, 웹 클라이언트에 네이티브 UI를 내려주는 조직 간 표준에 초점을 맞췄습니다.
- **`json-render` 대 `Thesys OpenUI`:** `json-render`는 표준 RFC 6902 JSONL과 YAML을 써서 모델 학습 분포와의 호환성을 확보한 대신 `catalog.prompt()`가 16 KB대이고 JSON 문법 오버헤드가 남습니다. 반면 **OpenUI**는 전용 `OpenUI Lang` DSL로 JSON 대비 최대 67% 토큰 절감을 내세웁니다(공식 문서 기준이며 이번 실험에서 직접 벤치마크하지는 않았습니다).
- **`json-render` 대 `CopilotKit(AG-UI)` 및 `assistant-ui`:** `json-render`는 모델 호출, 채팅 스레드, 에이전트 오케스트레이션을 맡지 않아 상위 프레임워크와 함께 쓸 수 있습니다. 이미 LangGraph, Google ADK, CrewAI, Mastra 에이전트가 있고 채팅창, 사이드바, HITL, 공유 상태까지 한 번에 붙이려면 A2UI 1.0과 MCP Apps를 포함한 **CopilotKit + AG-UI**가 빠르고, 완성형 채팅 UX와 고정 도구 카드만 필요하면 **assistant-ui**가 단순합니다. Vercel AI SDK(`vercel/ai`, 스타 28,397개)는 경쟁 도구가 아니라 `json-render`의 공식 연동 대상인 `pipeJsonRender` 파트너입니다.
- **`Tambo` 채택 시 주의사항:** `tambo-ai/tambo`는 스타 1.1만 개 이상이지만, 2026-12-06 확인한 공식 README 상단에 **Tambo Cloud가 2026년 10월 31일 종료**됐고 데이터는 11월 30일 삭제됐으며 개발 팀이 새 제품(Charming)으로 이동했다는 공지가 올라와 있습니다. 오픈소스 Docker 셀프호스팅은 유지되지만 신규 프로젝트에 도입할 때는 유지보수 지속성을 먼저 확인해야 합니다.

여섯 프로젝트의 구조 차이는 **동일한 KPI 카드 `"Q4 Revenue $128,450"`를 Wire 위로 보낼 때의 실제 페이로드**를 비교하면 분명해집니다. `json-render`는 RFC 6902 JSONL 패치로, `Google A2UI v1.0`은 Surface, DataModel, Components 3종 인접 메시지로, `CopilotKit + AG-UI`는 `STATE_DELTA`와 `TOOL_CALL_ARGS` SSE 이벤트로, `Thesys OpenUI`는 따옴표와 키를 줄인 라인 DSL로, `assistant-ui`는 고정 도구 호출 결과 매핑으로, `MCP Apps`는 `ui://` 리소스와 JSON-RPC `ontoolresult`로 전달합니다. 아래 6종 페이로드 비교와 4단계 의사결정 플로우차트로 팀 상황에 맞는 계층을 고를 수 있습니다.

*[그림] 동일한 KPI 카드를 표현하는 6종 프로토콜의 실제 와이어 페이로드 비교(Part 1)와 팀 상황별 스택 선택 플로우차트(Part 2)입니다.*

### 상황별 선택 기준 (Decision Matrix)

| 도입 상황 | 1순위 추천 | 이유 |
| --- | --- | --- |
| Next.js / React / Vue / Svelte / Solid 앱에서 **shadcn 등 사내 디자인 시스템으로 안전한 동적 UI**를 스트리밍할 때 | **json-render** | Zod 4 카탈로그, `autoFixSpec`, DevTools, 36종 shadcn, `pipeJsonRender`까지 웹 DX 구성을 고루 갖췄습니다. |
| 같은 AI 응답 스펙을 **웹 + 이메일 + PDF + OG 이미지 + 터미널 Ink + MCP Apps**로 재활용할 때 | **json-render** | 15개 이상 출력 타깃 렌더러를 하나의 Flat Spec 모델로 묶어 제공합니다. |
| 여러 팀이나 외부 벤더의 **원격 에이전트 A2A**가 웹, Flutter, Android Compose, SwiftUI에 네이티브 UI를 보낼 때 | **Google A2UI** | 전송 중립 오픈 프로토콜과 Flutter, Compose, SwiftUI 모바일 네이티브 렌더러를 제공합니다. |
| 기존 **LangGraph / ADK / Mastra 에이전트**에 채팅, 사이드바, 공유 상태, HITL 승인까지 풀스택으로 붙일 때 | **CopilotKit + AG-UI** | 백엔드 에이전트 어댑터, 양방향 이벤트 스트림, A2UI 1.0, MCP Apps를 한 번에 연결합니다. |
| 대규모 대시보드와 차트 생성에서 **출력 토큰 비용과 TTFT 지연**을 크게 줄여야 할 때 | **Thesys OpenUI** | 압축 라인 기반 `OpenUI Lang` DSL과 React 내장 차트 및 테이블 라이브러리를 제공합니다. |
| 임의 레이아웃 조립보다 **정해진 도구 카드와 스레드, 브랜치, 승인을 갖춘 완성형 채팅 UX**가 중요할 때 | **assistant-ui** | 프롬프트 크기 부담이나 스펙 환각 없이 `makeAssistantToolUI`로 예측 가능하게 동작합니다. |

## 장단점과 소스 코드 주의사항

### 좋았던 점

- **가벼운 코어와 넓은 멀티 타깃 확장성:** 소비자 앱 기준 `@json-render/core`, `@json-render/react`, `zod`는 6개 패키지 18 MB(1.73초)로 설치되며, 같은 스펙 그대로 Vue/Svelte/Solid, PDF, 이메일, 이미지, 터미널, MCP Apps까지 확장됩니다.
- **LLM 실패 모드를 반영한 방어 설계:** `autoFixSpec()`의 무손실/손실 분리, 요소별 `ElementErrorBoundary`, 64스텝 액션 순환 차단(`DEFAULT_MAX_ACTION_STEPS`), `__proto__`와 `Object.hasOwn` 프로토타입 오염 방어까지 실서비스 예외 처리가 코드에 구현돼 있습니다.
- **디버깅 시간을 줄이는 `<JsonRenderDevtools />`:** 버튼 미동작이나 스트림 패치 누락이 생겼을 때 Spec 트리, State, Actions 실행 시간, 실시간 Stream 패치를 한 패널에서 바로 추적할 수 있습니다.

### 아쉬웠던 점과 미실측 제약

- **기본 시스템 프롬프트 크기 약 16.2 KB:** 컴포넌트 1개짜리 카탈로그도 `catalog.prompt()`가 16,211자를 생성합니다. 프롬프트 캐싱이 없거나 컨텍스트가 작은 로컬 모델을 쓰면 토큰 비용과 지시 추종률이 부담됩니다.
- **YAML 스트리밍의 CPU와 리렌더 비용:** `@json-render/yaml`은 와이어 크기를 9.3% 줄이지만, 매 줄마다 전체 문서를 재파싱하고 diff를 계산해 JSONL 대비 65배 느렸고(12.46ms 대 0.19ms) 중간 패치 프레임도 4배 많았습니다. 대형 스펙에서는 JSONL SpecStream이 더 안정적입니다.
- **실제 클라우드 LLM 생성 품질 미측정:** 이번 실행은 유료 `AI_GATEWAY_API_KEY` 없이 정적 스펙인 `no-ai`와 `vite-renderers`, 그리고 로컬 모의 `pipeJsonRender` 스트림으로 엔진과 렌더러 및 가드레일을 검증했습니다. 실제 Claude/GPT/Gemini 모델의 복잡한 카탈로그 1회 통과율(First-pass validity)과 Thesys OpenUI Lang 대비 실측 토큰 및 TTFT는 측정하지 않았습니다.

> **주의: 소스 코드에서 확인한 보안 및 운영 주의점 3가지**
>
> 1) **`@json-render/mcp`의 검증 실패 Fallback 통과와 광범위 CSP:** `packages/mcp/src/server.ts:52-53`은 `catalog.validate(spec)`가 실패해도 오류를 던지지 않고 `validation.success ? validation.data : spec`로 원본 `spec`을 그대로 iframe에 넘깁니다. 같은 파일 95-98줄의 리소스 기본 CSP도 `resourceDomains: ["https:"]`, `connectDomains: ["https:"]`로 모든 HTTPS 오리진을 열어 두고 있어, 사내 MCP Apps 배포 시에는 검증 실패 거부 로직과 도메인 화이트리스트로 제한해야 합니다.  
> 2) **Plain Object 레지스트리의 프로토타입 키 조회:** `packages/react/src/renderer.tsx:675`가 `Object.hasOwn` 없이 `registry[resolvedElement.type]`를 바로 조회합니다. 신뢰되지 않은 스펙에 `type: "toString"` 같은 키가 들어오면 `Object.prototype.toString` 함수가 잡혀 `ElementErrorBoundary`가 처리하기 전까지 불필요한 에러 로그가 남습니다. 외부 입력은 항상 `catalog.validate()`를 먼저 통과시켜야 합니다.  
> 3) **스트리밍 중 `loading` prop 누락과 지시어 검증 누락:** `<Renderer loading={isStreaming} />`를 생략하면 패치 도착 순서 때문에 누락 자식 경고가 반복 출력되고, `@json-render/directives`를 쓰면서 `catalog.validate(spec, { directives })`를 빠뜨리면 정상 스펙도 검증 실패로 처리됩니다.

## 활용 시나리오

### 1. 사내 백오피스와 분석 챗봇의 동적 리포트 UI

`examples/no-ai`와 `examples/devtools`에서 확인했듯, `@json-render/shadcn` 36종 카탈로그에 사내 차트 컴포넌트 몇 개를 더하면 LLM이 SQL이나 API 조회 결과에 맞춰 KPI 카드, 테이블, 필터 폼, 알림 배너를 조합해 스트리밍할 수 있습니다. `confirm` 확인창과 `catalog.validate()`로 삭제 액션 오작동이나 미등록 태그 주입을 막습니다.

### 2. 멀티 프레임워크 디자인 시스템과 웹, 이메일, PDF 동시 출력

`examples/vite-renderers`와 `@json-render/react-email`, `codegen` 실측에서 확인했듯 조직에 React, Vue, Svelte 팀이 함께 있거나 같은 AI 분석 결과를 웹 화면, 주간 이메일 리포트, PDF 첨부, OG 카드 이미지로 동시에 생성해야 할 때 단일 JSON Spec을 공유 모델로 써서 중복 구현을 줄입니다.

### 3. Claude, ChatGPT, Cursor 안에 띄우는 MCP Apps UI (코드 확인)

`@json-render/mcp`는 카탈로그를 `@modelcontextprotocol/ext-apps` 규격의 `render-ui` 도구와 `ui://` 리소스로 감쌉니다. 이번에는 MCP 호스트 클라이언트 실구동까지는 하지 않았지만, 사내 MCP 서버가 텍스트 표 대신 인터랙티브 대시보드를 Claude/Cursor 안에 띄울 때 출발점으로 삼을 수 있습니다. 도입 시 앞서 짚은 검증 실패 통과와 CSP `https:` 기본값은 반드시 수정해야 합니다.

## 결론: 프런트엔드 제어권을 유지하며 멀티 타깃 동적 UI를 구축할 때 적합

`vercel-labs/json-render`는 LLM이 UI 구성을 제안하되 실행 제어권은 프런트엔드 코드가 유지하는 선언형 Generative UI 구조를 웹 개발 환경에 맞게 구현했습니다. 모델 호출을 분리해 Vercel AI SDK, 기존 상태 관리 스토어, shadcn 디자인 시스템과 충돌 없이 결합되며, 18 MB 최소 설치부터 15개 이상 출력 타깃까지 폭넓게 지원합니다. 도입 전에는 16 KB 기본 프롬프트에 맞춘 캐싱 전략과 `@json-render/mcp` 기본 CSP 보강을 챙기고, A2UI, CopilotKit, OpenUI, assistant-ui 중 팀에 필요한 계층이 포맷인지 전송인지 채팅 UX인지 먼저 구분해 선택해야 합니다.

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
| 대상 버전 및 커밋 | `vercel-labs/json-render` v0.23.2, commit `edab026`, 2026-12-06 기준 |
| 라이선스 및 스타 | Apache-2.0, 스타 19,977개, 포크 1,068개, 오픈 이슈 115개, 2026-12-06 GitHub API |
| 설치, 빌드, 테스트 | 최소 소비자 설치 6패키지 18 MB(1.73초), 모노레포 `pnpm install` 4.2 GB 41.31초, 31개 패키지 빌드 11.68초, Vitest 94파일 1,582/1,582 통과 6.57초 |
| 클론 및 실행 위치 | `/tmp/json-render-run/json-render` 저장소 원본 25 MB, 설치 후 4.2 GB, Fieldbook 저장소 밖 임시 폴더에서 격리 실행 |
| 미실측 항목 | 실제 클라우드 LLM `AI_GATEWAY_API_KEY` 기반 1회 통과율과 응답 지연, Thesys OpenUI Lang과의 실측 토큰 벤치마크, React Native, SwiftUI, Remotion, R3F, Ink, MCP 호스트 Claude/Cursor 실구동 |
| 이미지 출처 및 라이선스 | 총 14장: 라이브 앱 캡처 8장인 `no-ai` 2장, `vite-renderers` 4프레임워크 및 상태 동기화 전/후 2장, `devtools` 전체와 점진 스트림과 Actions와 3탭 인스펙터 4장, 터미널 실측 캡처 2장인 `verify-engine.mjs`와 `verify-production-patterns.mjs`는 로컬 직접 실행 화면이며 원본 예제 코드는 Apache-2.0, 아키텍처와 운영 방어와 6종 비교와 페이로드/의사결정 플로우차트 다이어그램 4장은 직접 제작 CC BY 4.0 |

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
