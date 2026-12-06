---
name: vercel-ui
description: Vercel Labs의 무의존 헤드리스 UI 행동 엔진 및 에이전트 제어 런타임(vercel-labs/ui, @ui-sdk/*, v0.1.0-beta.24, commit fc21eb1, Apache-2.0). 21개 Foundation 잡 모듈과 51종 프리미티브를 단일 definePrimitive 계약으로 묶어 React·Vue·Svelte·Solid·Web Components·Angular 6개 프레임워크에 공급하고, @ui-sdk/core/testing(checkPattern·checkDirection·checkServer)과 @ui-sdk/core/agent(snapshot·query·act·WebMCP)를 내장한다. 멀티 프레임워크 헤드리스 설계, 에이전트 UI 제어, Zag.js·Base UI·Radix·React Aria·Ark UI·shadcn/ui 비교가 필요할 때 읽는다.
aliases: ["vercel-labs/ui", "ui-sdk", "UI SDK", "@ui-sdk/core", "@ui-sdk/react", "@ui-sdk/vue", "@ui-sdk/svelte", "@ui-sdk/solid", "@ui-sdk/web", "@ui-sdk/angular"]
metadata:
  type: tool
  repo: vercel-labs/ui
  homepage: https://ui-sdk.dev
  license: Apache-2.0
  tags: [에이전트 UI, 디자인 시스템, 접근성, React, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-vercel-ui]
  goals: [ui-design, fe-qa, framework-skills]
  use_when: "6개 웹 프레임워크(React·Vue·Svelte·Solid·Web Components·Angular)에서 단일 접근성·행동 코어를 공유하거나, AI 에이전트가 커스텀 위젯을 조립·검증(`checkPattern`)·저토큰 조작(`snapshot`/`act`/WebMCP)하게 만들 때."
  avoid_when: "당장 베타 API 변경 위험 없는 React 단일 스택 안정 1.x 프로덕션 프리미티브(Base UI·Radix·React Aria), 4개 프레임워크 안정 5.x(Ark UI+Zag.js), 스타일 완성품 복사-붙여넣기(shadcn/ui), 또는 React 18·Solid 1.x·Angular 18/19 레거시 환경일 때."
  install_risk: medium
  cost: "소비자 최소 설치 5패키지 21 MB(2.12초, 외부 런타임 의존성 0) · 모노레포 1.2 GB(10.03초) · 7패키지 빌드 21.12초 · 7패키지 Vitest 928파일 12,962통과 · 6프레임워크 Playwright 402/402(1.2분) · React 12종 통합 gzip 114.18 kB(단일 `button` 12.57 kB, `agent` 24.16 kB)(1회)"
  evidence: one-run
---

## Current picture

- `vercel-labs/ui`(`@ui-sdk/*`, v0.1.0-beta.24, commit `fc21eb1`, Apache-2.0, ★ 8,674, 포크 314, 오픈 이슈 250)는 스타일 라이브러리가 아니라 키보드·포커스·선택·닫힘·Top Layer 팝업(`popover="manual"`)·드래그·WAI-ARIA 행동을 외부 런타임 의존성 0개의 21개 Foundation 잡 모듈과 51종 프리미티브로 묶어 React·Vue·Svelte·Solid·Web Components·Angular 6개 프레임워크에 공급하는 UI 행동 엔진이다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- `@ui-sdk/core/testing`(`checkPattern` 15종 APG, `checkDirection` RTL, `checkServer` SSR), `@ui-sdk/core/agent`(`snapshot`·`query`·`act` 4,550B 스키마, WebMCP `registerTools`, 보안 마크 `data-agent-confirm`/`secret`/`hidden`), 패키지 내장 `docs/llms.txt`와 공식 스킬(`npx skills@latest add vercel-labs/ui --skill ui-sdk`)이 한 아키텍처에 통합돼 있다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- Apple M4 Pro(24 GB)에서 React 최소 설치는 5패키지 21 MB(2.12초, 런타임 의존성 0), 모노레포 14개 프로젝트는 1.2 GB(10.03초), 7패키지 빌드 21.12초, `pnpm lint` 0오류, `pnpm docs:packages` 후 `pnpm check:packages` 474엔트리 0오류, 7패키지 Vitest 928파일 12,962/12,962 통과, Chrome Playwright 6프레임워크 402/402 통과를 확인했다(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 공식 `apps/docs`·Kitchen Sink(`/sink` 145 tiles)·`@ui-sdk/core/web.css` `light-dark(oklch())`, `apps/playground` 6프레임워크 동시 Menu·390px 터치 바텀 시트·무프로바이더 RTL, `benchmarks/agent` 라이브 `window.__agent.act()`(클릭 0회 3탭 제어, 초기 `snapshot` 940자), 커스텀 프로브(`checkPattern` 고의 오류 3건 탐지, 보안 마크 3종, `details.cancel()`, WebMCP 모의 등록)를 실증했다(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- Claude Sonnet 3회 토큰/비용 벤치마크(293.8k → 21.8k `-92.6%`, `$0.140 → $0.021` `-85%`)는 유료 키 재실행 없이 `benchmarks/agent/README.md` 공식 수치를 인용했고, 393개 전체 스펙·Firefox/WebKit·실제 스크린리더·실제 Chrome 네이티브 WebMCP는 미실측이다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 가장 중요한 주의점: `v0.1.0-beta.24`(Vercel Public Beta Terms)이며 React 19+·Solid 2.0+·Angular 21/22+ 피어 요구가 높고, `agent.snapshot()`은 UI SDK 파트만 인식하며 `minLength`가 에이전트 API 입력에 발동하지 않고, `pnpm size`에서 단일 엔트리가 `size-budget.json`을 15~29%(`agent` +104.7%) 초과한다. [[cautions-medium-2]] 238번, [[cautions-low-2]] 503번. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 6개 웹 프레임워크 단일 행동 코어, AI 에이전트 기반 커스텀 위젯 제작+자동 WAI-ARIA 검증(`checkPattern`), 또는 저토큰 브라우저 에이전트/WebMCP 제어가 필요한 프로젝트에 1순위로 추천한다(1회 실측: 외부 의존성 0, 12,962 Vitest·402 Playwright 6프레임워크 패리티·클릭 0회 `window.__agent.act()` 실증). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- (판정) React 단일 스택 안정 1.x 프로덕션은 Base UI·Radix Primitives·React Aria, 4프레임워크 안정 5.x는 Ark UI+Zag.js, 스타일 완성품 복사-붙여넣기는 상위 계층인 shadcn/ui([[shadcn-skills]])가 더 적합하다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- (판정) install_risk medium: 외부 런타임 의존성 0개·Apache-2.0에 전역 설정 변경이 없으나, Vercel Public Beta 약관(`v0.1.0-beta.24`), 높은 최신 피어 버전 요구(React 19+·Solid 2+·Angular 21+), 그리고 `data-agent-confirm` 오배치·`minLength` 미작동 등 에이전트 보안 경계 설정 실수 위험을 주의해야 한다. [[cautions-medium-2]] 238번, [[cautions-low-2]] 503번. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## What it is

- Kernel(`definePrimitive`, `store`, 무재렌더 `live`/`direct`, `selects`, `whenKept`) → Platform(자체 `position.ts`, `layers`, `announce`, `isRTL`, CSP 안전 `writeStyle`) → 21개 Foundation 잡 모듈 → 51종 컴포넌트 → 6개 범용 프레임워크 어댑터(`createParts`, Angular 신호 디렉티브) 5계층 단방향 구조다(`contributing/architecture.md`). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 팝업은 Portal 대신 HTML Top Layer(`popover="manual"` 클라이언트 `bind` 부착)를 기본으로 쓰며, 모바일 터치 화면에서는 `presentation="auto"`로 Drawer 시트를 동적 `import()`(약 14.3 kB gzip lazy)한다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- `@ui-sdk/core/agent`(`packages/core/src/page/agent/agent.ts`)는 `createAgent({ allow })`, `agentTools`(`act`·`query`·`snapshot`, 4,550B), `registerTools()`(WebMCP `document.modelContext`)를 제공하고, `marks.ts`가 `data-agent-confirm`·`data-agent-secret`·`data-agent-hidden`을 강제한다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 모든 npm 패키지에 해당 버전 `docs/llms.txt`와 컴포넌트 마크다운 74~75파일을 동봉하고, `@ui-sdk/core/skills/ui-sdk` 공식 스킬과 `@ui-sdk/core/web.css`(`oklch`·`light-dark()`)·`layer.css`(`@layer ui-sdk`)를 함께 배포한다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## How to run

- 소비자 React 19+ 앱 최소 설치: `npm install @ui-sdk/core @ui-sdk/react` (글로벌 CSS 최상단 `@import "@ui-sdk/core/layer.css";`). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 코딩 에이전트 스킬 설치: `npx skills@latest add vercel-labs/ui --skill ui-sdk`. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 모노레포 빌드·검증·라이브 앱 실행: `git clone https://github.com/vercel-labs/ui.git && cd ui && pnpm install --frozen-lockfile && pnpm build && pnpm docs:packages && pnpm check:packages && pnpm --filter examples build` 후 `PLAYGROUND_PORT=5331 pnpm playground`, `DOCS_PORT=5431 pnpm --filter docs dev`, `BENCHMARK_PORT=5432 pnpm --filter agent-benchmark dev`. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## Observed results

- 설치·빌드·패키지 검증(Apple M4 Pro, Node v24.16.0): 최소 설치 5패키지 21 MB(2.12초, `@ui-sdk/core` 8.4M 중 `docs` 1.6M / `@ui-sdk/react` 4.0M 중 `docs` 3.0M), 모노레포 1,167패키지 1.2 GB(10.03초), 7패키지 빌드 21.12초, `pnpm lint` 19.22초(0오류), `pnpm docs:packages` 21.82초(363 Web Components 매니페스트), `pnpm check:packages` 24.47초(474엔트리 0오류)(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 테스트 스위트: 7패키지 Vitest 928/928파일 12,962통과(core 5,382 · react 1,662 · vue 1,445 · svelte 1,416 · solid 1,398 · web 1,448 · angular 211, 총 94건너뜀, 0실패) 및 Chrome Playwright 6프레임워크(`tabs.spec.ts` + `dialog.a11y.spec.ts`) 402/402통과(1.2분, axe 0위반)(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 라이브 앱·프로브 실증: `apps/docs`(`/`, `/sink` 145 tiles, 4종 컴포넌트)·`web.css` 라이트/다크 전환, `apps/playground` 6프레임워크 동시 Menu(`popover="manual"`, 오류 0건)·390px 터치 시트·RTL 자동 반전, `benchmarks/agent` 라이브 `window.__agent.act()`(초기 `snapshot` 940자, 클릭 0회 3탭 제어 및 저장), 커스텀 프로브(`checkPattern` 고의 ARIA 오류 3건 탐지, `data-agent-hidden`/`secret`/`confirm`, `details.source === "agent"` 취소, WebMCP 모의 등록)(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 번들 실측(`pnpm size`, esbuild minify + gzip level 9, 31.32초): dev 코드 유출 0건·트리셰이킹 누수 0건, `@ui-sdk/react/primitive` 8.37 kB · `button` 12.57 kB · `tabs` 23.61 kB · `agent` 24.16 kB · `dialog` 36.55 kB · `menu` 50.59 kB · `select` 59.33 kB · `combobox` 62.47 kB, 12종 `perf pages`는 React 114.18 kB · Vue 118.55 kB · Angular 119.60 kB · Web 126.22 kB · Solid 126.57 kB · Svelte 127.34 kB(+13.31 kB lazy)(1회). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## Limits and gotchas

- `v0.1.0-beta.24`는 Vercel Public Beta 약관이 적용되며 피어 요구가 React 19+·Vue 3.5+·Svelte 5.33+·Solid 2.0+·Angular 21/22+로 높다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 현재 `main`(`fc21eb1`)의 대다수 엔트리가 `size-budget.json` 기준선을 15~29%(`agent` +104.7%) 초과해 있으며, `pnpm size`는 `--strict` 없이 종료 코드 0으로 경고만 출력한다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- `pnpm docs:packages`를 먼저 실행하지 않고 `pnpm check:packages`를 돌리면 7개 패키지에서 8개 `docs/llms.txt` 누락 오류가 발생한다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- `agent.snapshot()`은 UI SDK 파트로 구성한 컨트롤만 인식해 일반 `<button>`/`<input>`이 보이지 않으며, `agent.act()`가 `ok: true`여도 `onValueChange`의 `details.cancel()`로 값이 취소될 수 있고, 브라우저 `minLength`는 에이전트 API 입력에 작동하지 않는다. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## Security and privacy

- `data-agent-confirm` 승인 게이트, `data-agent-secret`(`"[redacted]"`), `data-agent-hidden`(완전 은닉), `details.source === "agent"` + `details.cancel()`, 그리고 WebMCP `registerTools()`의 필수 `allow` 콜백과 `untrustedContentHint: true` 어노테이션으로 프롬프트 인젝션과 무단 조작을 방어한다(`packages/core/src/page/agent/agent.ts:3954-3978`, `marks.ts`). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- `data-agent-confirm`을 다이얼로그 트리거나 컨텐츠 전체에 달면 Cancel 버튼까지 막히므로 최종 확인 버튼(`AlertDialogClose`)에만 달아야 하며, `createAgent({ allow })`와 `registerTools(agent, { allow })` 양쪽에 모두 확인 UI를 걸면 두 번 묻게 된다. [[cautions-medium-2]] 238번. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## Use cases

- React·Vue·Svelte·Solid·Web Components·Angular 멀티 프레임워크 조직의 단일 헤드리스 접근성·행동 엔진(6프레임워크 Playground·402 Playwright 실증). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 코딩 에이전트(`ui-sdk` 스킬 + 내장 `docs/llms.txt`)로 커스텀 복합 UI를 조립하고 `@ui-sdk/core/testing`으로 WAI-ARIA·RTL·SSR 자동 감사(커스텀 프로브 실증). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
- 백오피스·SaaS 설정 화면에 저토큰 에이전트 조작 API(`snapshot`/`query`/`act`)와 승인/비밀 경계 적용(`benchmarks/agent` 라이브 실증, 실제 WebMCP 호스트 연동은 아이디어). [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]

## Related

- [[json-render]], [[shadcn-skills]], [[vercel-agent-skills]], [[agent-skills]], [[mcp]], [[vitest]]. [source: 2026-12-06-vercel-ui | as-of: 2026-12-06]
