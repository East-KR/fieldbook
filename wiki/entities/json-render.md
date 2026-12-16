---
name: json-render
description: Vercel Labs의 선언형 Generative UI 프레임워크(vercel-labs/json-render, v0.23.2, commit edab026, Apache-2.0). 개발자가 Zod 4로 등록한 컴포넌트·액션 카탈로그 안에서만 JSONL 패치(RFC 6902)나 YAML 스펙을 스트리밍해 React·Vue·Svelte·Solid·React Native·SwiftUI·Ink·PDF·Email·Image·Remotion·R3F·MCP Apps 등 15+ 타깃으로 렌더링한다. SpecStream/YAML 비교, 가드레일·DevTools 실측, Google A2UI·CopilotKit(AG-UI)·Thesys OpenUI·assistant-ui·Tambo·MCP Apps 비교가 필요할 때 읽는다.
aliases: ["vercel-labs/json-render", "@json-render/core", "@json-render/react", "@json-render/shadcn", "@json-render/yaml", "@json-render/mcp", "@json-render/devtools", "SpecStream"]
metadata:
  type: tool
  repo: vercel-labs/json-render
  homepage: https://json-render.dev
  license: Apache-2.0
  tags: [에이전트 UI, React, 디자인 시스템, MCP, TypeScript]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-json-render, 2026-12-11-hyperframes]
  goals: [llm-app, ui-design, mcp-integration]
  use_when: "Vercel AI SDK 기반 웹 앱이나 멀티 타깃(React·Vue·Svelte·Solid·이메일·PDF·TUI·MCP Apps)에서 사내 디자인 시스템을 깨지 않고 안전한 동적 UI를 스트리밍할 때."
  avoid_when: "원격 멀티 에이전트(A2A) 크로스-조직 표준이 필요할 때([[a2ui]]), 기존 LangGraph/ADK 에이전트에 채팅·HITL·공유 상태 풀스택을 빠르게 붙일 때(CopilotKit+[[ag-ui]]), 또는 임의 레이아웃 조합 없이 고정 도구 카드와 채팅 UX만 필요할 때(assistant-ui)."
  install_risk: medium
  cost: "소비자 최소 설치 6패키지 18 MB(1.73초) · 모노레포 전체 `pnpm install` 4.2 GB(41.31초) · 31패키지 빌드 11.68초 · Vitest 94파일 1,582통과(6.57초) · `catalog.prompt()` 0종 16,091자 / shadcn 36종 24,464자 → 6종 분할 17,410자(-84.2% 컴포넌트 스키마)(1회)"
  evidence: one-run
---

## Current picture

- `vercel-labs/json-render`(v0.23.2, commit `edab026`, Apache-2.0, ★ 19,977, 포크 1,068, 오픈 이슈 115)는 LLM이 임의 HTML/JSX 코드를 실행하는 대신 Zod 4 카탈로그 화이트리스트 안에서 평탄화 JSON 스펙(`{ root, elements, state }`)을 RFC 6902 JSONL 패치(SpecStream)나 YAML 1.2로 스트리밍해 15개 이상 타깃으로 그리는 Generative UI 프레임워크다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 모델 호출을 직접 하지 않아 Vercel AI SDK v6(`pipeJsonRender`) 등 어떤 모델 SDK에도 결합할 수 있고, `@json-render/core` 런타임 의존성은 `zod@^4.3.6` 하나뿐이지만 모노레포는 34개 패키지·24개 예제·32개 에이전트 스킬·SwiftUI(`Package.swift`)를 포함한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- Apple M4 Pro(24 GB)에서 소비자 앱 최소 설치(`@json-render/core`+`react`+`zod`+`react-dom`)는 6패키지 18 MB(1.73초), 모노레포 전체 `pnpm install`은 4.2 GB(41.31초), 31패키지 빌드 11.68초 후 Vitest 94파일 1,582/1,582 통과(6.57초)를 확인했다(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `examples/no-ai`(shadcn 36종 Status Dashboard·`validateForm`), `examples/vite-renderers`(React 19·Vue 3·Svelte 5·SolidJS 동일 스펙 4-프레임워크 독립 상태 2/3/4/5 및 `visible: { $state: "/count", gte: 10 }` Milestone 배지·Todo 3/3 동기화), 로컬 모의 `pipeJsonRender` 스트림을 붙인 `examples/devtools`(260ms/줄 3단계 점진 조립 `Spec 2→8→12`, `+500 Steps` 8,420→9,420/8,920, 미등록 `ScriptInjector` 차단, DevTools Stream·Actions·Spec·State·Catalog 인스펙터)와 Node 엔진·프로덕션 패턴 검증(shadcn 36→6종 분할 24,464→17,410자 -84.2% 컴포넌트 스키마, JSONL 852B/0.19ms vs YAML 773B/12.46ms, `Object.create(null)`/`Object.hasOwn` 프로토타입 키 방어, 프로토타입 오염 0건, 64스텝 액션 순환 상한, 깨진 JSONL 스트림 `autoFixSpec` 2단계 복구, `react-email` 1,373B)을 실증했다(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 유료 `AI_GATEWAY_API_KEY` 없이 정적 스펙과 로컬 모의 스트림으로 검증했으므로 실제 클라우드 LLM 1회 통과율과 Thesys OpenUI Lang과의 실측 토큰 비교는 재지 않았다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 가장 중요한 주의점: `packages/mcp/src/server.ts:52-53`은 `catalog.validate(spec)` 실패 시에도 원본 `spec`을 그대로 iframe에 넘기고 95-98줄 기본 CSP가 `["https:"]` 전체를 허용하며, `packages/react/src/renderer.tsx:675`는 `Object.hasOwn` 없이 `registry[type]`을 조회한다. [[cautions-medium-2]] 236번, [[cautions-low-2]] 501번. [source: 2026-12-06-json-render | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Vercel AI SDK 기반 웹 앱이나 멀티 타깃(React·Vue·Svelte·Solid·shadcn 36종·이메일·PDF·TUI·MCP Apps)에서 사내 디자인 시스템을 깨지 않고 안전한 동적 UI를 스트리밍할 때 1순위로 추천한다(1회 실측: 18 MB 최소 설치, 1,582테스트·4대 프레임워크·모의 `pipeJsonRender`+DevTools 실증). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- (판정) 원격·멀티 에이전트(A2A) 크로스-조직 표준과 Flutter·Jetpack Compose 네이티브는 [[a2ui]], 기존 LangGraph/ADK 에이전트 풀스택 코파일럿은 CopilotKit+[[ag-ui]], 압축 DSL 토큰 절감은 Thesys OpenUI, 고정 도구 카드+채팅 UX는 assistant-ui가 더 적합하며, Tambo는 2026-10-31부로 Tambo Cloud가 종료돼 셀프호스팅 유지보수 리스크를 확인해야 한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- (판정) install_risk medium: 소비자 최소 설치는 18 MB(6패키지)로 가볍고 Apache-2.0에 임의 코드 실행이 없지만, `@json-render/mcp` 서버의 검증 실패 fallback 통과·광범위 기본 CSP(`https:`)와 모노레포 `node_modules` 4.2 GB·전역 `portless` 의존성을 주의해야 한다. [[cautions-medium-2]] 236번, [[cautions-low-2]] 501번. [source: 2026-12-06-json-render | as-of: 2026-12-06]

## What it is

- 문법(`defineSchema`)과 어휘(`defineCatalog`)를 분리해 `catalog.prompt()`(standalone/inline), `catalog.jsonSchema({ strict })`, `catalog.validate(spec, { directives })`를 단일 Zod 4 정의에서 파생한다(`packages/core/src/schema.ts`). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 기본 스트리밍 포맷은 평탄화 요소 맵 + 줄 단위 RFC 6902 JSON Patch(SpecStream)이며, 혼합 텍스트·스펙 분리(`createMixedStreamParser`, `pipeJsonRender`), YAML 1.2 와이어 포맷(`@json-render/yaml`), 3종 후속 수정 모드(`patch`·`merge`·`diff`, `edit-modes.ts`)를 지원한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 동적 Prop 표현식(`$state`·`$item`·`$index`·`$bindState`·`$bindItem`·`$cond`·`$template`·`$computed`), 8종 표준 지시어(`@json-render/directives`), 4종 외부 스토어 어댑터(Redux·Zustand·Jotai·XState), 연쇄 `watch`, `confirm`·`onSuccess`/`onError` 체이닝(상한 `DEFAULT_MAX_ACTION_STEPS = 64`), 13종 구조 검사·자동 복구(`validateSpec`·`autoFixSpec`)를 제공한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 34개 패키지 모노레포로 React·Vue·Svelte·Solid·Next.js·TanStack Start·shadcn(36종)·shadcn-svelte(36종)·React Native·SwiftUI·React PDF·React Email·Satori Image·Remotion·React Three Fiber·Ink TUI·Chat SDK·MCP Apps·Codegen·DevTools를 포괄한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]

## How to run

- 소비자 React/Next.js 앱 최소 설치: `npm install @json-render/core @json-render/react zod`. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 모노레포 클론·빌드·테스트: `git clone https://github.com/vercel-labs/json-render.git && cd json-render && pnpm install --frozen-lockfile && pnpm turbo run build --filter='./packages/*' && pnpm test`. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- AI 키 없이 공식 예제 직접 실행(전역 `portless` 우회): `(cd examples/no-ai && ./node_modules/.bin/next dev --port 3411)`, `(cd examples/vite-renderers && ./node_modules/.bin/vite --port 3412)`. [source: 2026-12-06-json-render | as-of: 2026-12-06]

## Observed results

- 설치·빌드·테스트(Apple M4 Pro, Node v24.16.0): 최소 설치 6패키지 18 MB(1.73초), 모노레포 원본 25 MB / 설치 후 4.2 GB(41.31초), 31개 패키지 Turbo 빌드 11.68초. 패키지 선빌드 전 `pnpm test`는 67/94파일 실패(`Failed to resolve entry for package "@json-render/core"`), 빌드 후 Vitest 94/94파일 1,582/1,582 통과(6.57초)(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 라이브 웹 앱 3종(Chrome Playwright, 페이지 오류 0건): `examples/no-ai` Status Dashboard 및 Registration Form `validateForm` 인라인 검증, `examples/vite-renderers` React 19(2)·Vue 3(3)·Svelte 5(4)·SolidJS(5) 동일 스펙 동시 실행 및 `+` 10회 클릭 조건부 가시성(`visible: gte 10`) Milestone 배지 출현·Todo 3/3 동기화(React 19·Svelte 5), `examples/devtools` 로컬 모의 `pipeJsonRender` 스트림(260ms/줄 3단계 점진 렌더링 `Spec 2→8→12`, `+500 Steps` 8,420→9,420/8,920, DevTools Stream·Actions `setState ok 0ms`·Spec 트리/Props·State·Catalog 17종, 미등록 `ScriptInjector` 차단 경고)(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 프로덕션 방어 패턴 실측(`verify-production-patterns.mjs`): `catalog.prompt()` 빈 카탈로그(0종) 16,091자(~4,023토큰) · `@json-render/shadcn` 전체 36종 24,464자(~6,116토큰) → Dashboard 슬라이스 6종 17,410자(-28.8%, 컴포넌트 스키마 8,373→1,319자 -84.2%) · Form 슬라이스 6종 19,695자(-19.5%) · Minimal 커스텀 2종 16,598자(-32.2%). 커스텀 Zod 4 카탈로그 정상 `KpiCard` 통과·미등록 `EvilIframe`·잘못된 props/enum 차단, `Object.create(null)`/`Object.hasOwn`으로 `toString`·`constructor`·`__proto__` 조회 `undefined` 차단, 깨진 JSONL 3청크(1깨짐) `threw=0` 스킵 후 `autoFixSpec(lossy:false→true)` 2단계 복구, 하드닝된 MCP 핸들러(`isError:true` 거부 + 사내 도메인 CSP Allowlist) 검증(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 엔진 CLI 실측(`verify-engine.mjs`): `catalog.prompt()` 1컴포넌트 16,211자(3컴포넌트 standalone 16,533자 / inline 17,099자), `jsonSchema({ strict: true }).properties.elements` 빈 객체 확인, JSONL(852B·6패치·6프레임·0.19ms) vs YAML(773B·9.3% 절감·41패치·25프레임·12.46ms), Mixed Stream 6패치 분리, `ScriptInjector` Zod 차단, `/__proto__/polluted`·`/constructor/prototype/polluted2` 오염 0건, `autoFixSpec`(lossy:false 2수정 vs lossy:true 3수정), `$format` currency `"$128,450.00"`, `DEFAULT_MAX_ACTION_STEPS=64` 순환 차단(65스텝 중단), `@json-render/codegen` 추출 및 `@json-render/react-email` 1,373B HTML·평문 생성(1회). [source: 2026-12-06-json-render | as-of: 2026-12-06]

## Limits and gotchas

- 컴포넌트 1개만 등록해도 `catalog.prompt()`가 16,211자(약 4,000토큰 이상)이므로 프롬프트 캐싱이 필수적이다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `catalog.jsonSchema({ strict: true })`는 OpenAI/Gemini `additionalProperties: false` 제약으로 동적 키 맵 `elements`를 빈 객체로 출력하므로 `catalog.prompt()`와 사후 `catalog.validate()`를 병행해야 한다(`packages/core/src/schema.ts:142-148`). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `@json-render/directives`를 쓰는 스펙은 `catalog.validate(spec, { directives })`에 지시어 배열을 넘기지 않으면 검증이 실패한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `<Renderer loading={isStreaming} />`를 생략하면 스트리밍 중 부모 패치가 자식보다 먼저 올 때 `Missing element ... referenced as child` 콘솔 경고가 반복 출력된다(`examples/devtools/app/page.tsx:112` 실측). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 모노레포 `pnpm dev`는 전역 `portless` 설치를 요구하며 `pnpm test`는 패키지 선빌드 없이 실행하면 67파일이 실패한다. [source: 2026-12-06-json-render | as-of: 2026-12-06]

## Security and privacy

- 임의 HTML/JS 실행 없이 카탈로그 등록 컴포넌트만 렌더링하고, `applySpecStreamPatch`는 `__proto__` 세그먼트 거부 + `Object.hasOwn` 중간 경로 검사로 프로토타입 오염을 차단하며(`packages/core/src/types.ts:422, 441`), 액션 체인은 64스텝 예산으로 무한 루프를 막는다. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `packages/mcp/src/server.ts:52-53`은 `catalog.validate(spec)` 실패 시에도 원본 `spec`을 그대로 반환하고, 95-98줄 기본 CSP는 `resourceDomains: ["https:"]`, `connectDomains: ["https:"]`로 모든 HTTPS 오리진을 허용한다. [[cautions-medium-2]] 236번. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- `packages/react/src/renderer.tsx:675`는 `Object.hasOwn` 없이 `registry[resolvedElement.type]`을 조회하므로 외부 입력 스펙은 렌더링 전 반드시 `catalog.validate()`를 거치고 `registry`를 `Object.create(null)` 또는 `Object.hasOwn` 프록시로 감싸 프로토타입 키 조회를 차단해야 한다. [[cautions-medium-2]] 236번. [source: 2026-12-06-json-render | as-of: 2026-12-06]

## Use cases

- Vercel AI SDK 기반 사내 백오피스·분석 챗봇에서 `@json-render/shadcn` 36종으로 안전한 KPI 대시보드·입력 폼·확인 모달 스트리밍(`no-ai`·`devtools` 로컬 모의 스트림 실증). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- 단일 JSON 스펙을 React·Vue·Svelte·Solid 멀티 프레임워크 및 이메일(`@json-render/react-email`)·PDF·OG 이미지·코드 생성(`@json-render/codegen`)으로 재활용(`vite-renderers`·CLI 실증). [source: 2026-12-06-json-render | as-of: 2026-12-06]
- (아이디어) `@json-render/mcp`로 Claude·ChatGPT·Cursor 안의 MCP Apps(`ui://`) 대시보드 서빙(검증 실패 차단·CSP 강화 필수). [source: 2026-12-06-json-render | as-of: 2026-12-06]

## Related

- [[a2ui]], [[ag-ui]], [[mcp]], [[vercel-ai-cli]], [[vercel-agent-skills]]. [source: 2026-12-06-json-render | as-of: 2026-12-06]
- [[hyperframes]] — 영상 쪽 비교 대상. json-render는 카탈로그 안 JSON 명세를 Remotion 등 대상으로 그리고, HyperFrames는 에이전트가 HTML·GSAP 컴포지션을 직접 쓰며 레지스트리 448개에서 블록을 가져온다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[openui]] — 같은 판 실측(Claude Haiku 5.5, 7과제 × 3회): json-render 화면 출력 10,045·생각 10,877토큰, 첫 화면 중앙값 9.6초(OpenUI 1.3초), 1회 통과 20/21. shadcn 36종 프롬프트는 Claude로 약 9,063토큰이라 이 노드의 ~6,116토큰 어림과 다르다. [source: 2026-12-16-openui | as-of: 2026-12-16]
