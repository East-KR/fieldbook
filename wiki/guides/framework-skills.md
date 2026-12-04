---
name: framework-skills
description: 프레임워크·라이브러리(Next.js, Expo, Angular, Vue·Vite, shadcn/ui, TanStack 등)를 에이전트가 제대로 쓰게 할 방법을 고를 때 읽는다. 주류 기본값(공식 문서, 프레임워크가 넣는 에이전트 지침, 공식 MCP·플러그인, 문서 검색, 공식 업그레이드 도구)을 먼저 두고, Fieldbook에서 돌린 공식 스킬 A/B의 결과와 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-ecc, 2026-12-01-modern-web-guidance-src, 2026-12-01-openagents, 2026-12-01-ponytail, 2026-12-01-rea, 2026-12-02-orca-herdr, 2026-12-04-angular-skills, 2026-12-04-anthropic-skills, 2026-12-04-antfu-skills, 2026-12-04-claude-plugins-official, 2026-12-04-expo-skills, 2026-12-04-gstack, 2026-12-04-mattpocock-skills, 2026-12-04-nextjs-skills, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-tanstack-intent, 2026-12-04-taste-skill, 2026-12-04-vercel-agent-skills, 2026-12-04-vue-skills, 2026-12-01-impeccable, 2026-12-04-ui-ux-pro-max, 2026-12-04-emilkowalski-skills, 2026-12-04-react-doctor, 2026-12-04-vitest, 2026-12-04-lighthouse-ci, 2026-12-04-openai-skills, 2026-12-04-context7]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 프레임워크 지식은 이제 스킬보다 패키지와 생성기에서 먼저 온다: Next.js는 2026-06에 지식 스킬을 없애고 패키지 안 문서(`node_modules/next/dist/docs`)와 `next dev`가 관리하는 `AGENTS.md`로 대신했고, Angular는 같은 2,909바이트 지침을 `@angular/core/resources/best-practices.md`·`ng new --ai-config` 규칙 파일·`ng mcp`에 싣고, Expo 템플릿 `AGENTS.md`는 "do not trust your training data"로 시작하며, TanStack은 스킬을 npm 패키지에 싣는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 에이전트는 설정 없이도 그 지침을 찾았다: 스킬 없는 세션이 `AGENTS.md`를 따라 `/_next/mcp`를, `find node_modules/@angular -iname "*best*practice*"`로 `best-practices.md`를, node_modules의 TanStack `skills/`를 "지시가 아니라 패키지 문서"로 읽었다. Expo 웹 함정(`react-native-web`의 `Alert.alert` no-op)도 두 세션 모두 `node_modules`를 읽고 찾았다(각 1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 그래서 공식 스킬은 정확도보다 시간이나 스타일을 바꿨다: 정답·동작은 스킬 없는 세션과 같았고(next-dev-loop 버그 3/3, Angular 옛 문법 0건, TanStack v9 API, Vue·Expo 같은 동작), 모델이 잘 모르는 새 API에서는 탐색을 줄였으며(Angular 내부 코드 읽기 22 → 9번·313.2 대 491.6초, TanStack 첫 편집 125~126 대 171초), Vue·Expo에서는 팀 관례를 코드에 입혔다. 흔한 작업에서는 비용만 늘었다(vue 시간 2.37배, antfu vitest 토큰 +21%, expo 토큰 +28%). 모두 1회. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 스킬이 바꾼 다른 하나는 "확인 방법"과 "지금 판"이다: next-dev-loop는 실행 중인 앱을 브라우저로 열어 재현·확인하게 했고, shadcn-skills는 CLI로 현재 레지스트리를 받게 했다(각 1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬이 프레임워크보다 늦을 수 있다: expo 스킬 다섯 파일이 SDK 58에서 `@deprecated`된 경로를 쓰고, antfu의 nuxt·vitepress 스킬은 미출시 Nuxt 5·VitePress 2 알파 기준이다. 버전을 설치된 패키지에 묶는 방식은 tanstack-intent다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 가장 큰 주의점은 스킬 본문이 버전 고정 없이 CLI를 받거나 전역 설치로 이어지는 것(expo `@expo/agent-cli@latest`, next-dev-loop `npm i -g agent-browser@latest`, shadcn `npx shadcn@latest`)과, 프로젝트 생성기가 에이전트 설정을 쓰는 것(`create-expo-app`의 `.claude/settings.json`, `ng new --ai-config`의 `.mcp.json`)이다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 공식 문서와 마이그레이션 가이드·changelog — 지금 쓰는 버전에 맞는 문서(llms.txt가 있으면 그것)를 에이전트에게 먼저 읽힌다. 모델 기억보다 앞에 둔다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 프레임워크가 프로젝트·패키지에 넣는 공식 에이전트 지침 — Next.js `create-next-app`·`next dev`의 `AGENTS.md`와 패키지 안 문서, Angular `ng new --ai-config`와 `@angular/core`의 `best-practices.md`, `create-expo-app` 템플릿의 `AGENTS.md`. 새 프로젝트면 이것부터 쓰고, 스킬은 그다음에 얹는다. Fieldbook 결과는 아래([[agents-md]], [[nextjs-skills]], [[angular-skills]], [[expo-skills]]). [일반 지식 | as-of: 2026-12-04]
- 설치된 패키지의 타입 정의·소스·문서를 읽게 하기 — "설치된 버전을 확인하고 그 API를 쓰라"를 요청에 적는다. 라이브러리가 패키지에 스킬을 싣는 경우(TanStack)도 같은 자리다. Fieldbook 결과는 아래([[tanstack-intent]]). [일반 지식 | as-of: 2026-12-04]
- 공식 MCP 서버 — Next.js dev 서버의 `/_next/mcp`와 next-devtools-mcp, Angular CLI `ng mcp`, Expo MCP(계정 필요). 등록 명령은 공식 문서로 확인한다. Fieldbook 결과는 [[mcp]]의 Framework dev servers and CLIs. [일반 지식 | as-of: 2026-12-04]
- 공식 플러그인·스킬 — 프레임워크 팀이 내는 것(Expo 플러그인, Next.js `skills/`, Angular `angular-developer`)을 범용 스킬 묶음보다 앞에 두되, 지침·문서 위에 얹는 것으로 본다. 이름이 공식처럼 보여도 비공식일 수 있다(vuejs-ai). Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 문서 검색 — [[context7]]. 키 없이 버전을 타는 질문 9개(React·Next.js·Vite·MSW·Vitest·Storybook)가 모두 현재 메이저 기준으로 답했고(각 1회), 응답 중앙값 852토큰·고정 비용 1,605토큰이었다. 질의 문장과 라이브러리 이름이 context7.com으로 나간다(was "Context7 같은 문서 검색 MCP, Fieldbook 미검증" until 2026-12-04, per 2026-12-04-context7). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 공식 업그레이드 도구·codemod — `ng update`와 Angular schematic, Next.js codemod, `npx expo install --fix` 같은 기계적 변환을 에이전트 수작업보다 먼저 돌린다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 새 프로젝트를 프레임워크 생성기로 시작할 때 → 생성기·패키지가 주는 지침부터([[agents-md]]): 막 만든 Angular 22 앱에서 스킬 없는 세션도 옛 문법(NgModule, `*ngIf`, RxJS 구독) 0건으로 Signal Forms·`@if`/`@for`를 썼고, Next.js 16.5 앱의 스킬 없는 세션은 `AGENTS.md`를 따라 번들 문서와 `/_next/mcp`를 찾아 버그 3개를 모두 고쳤다. 추가 비용 없음, 근거 one-run(1회). 늘 켜진 규칙 파일(`CLAUDE.md`)만 준 Angular 세션은 과제 밖 규칙까지 실행했으니 구조를 바꾸는 줄은 조건을 붙인다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 학습 데이터보다 새 메이저의 라이브러리(TanStack Table v9 등)를 쓸 때 → 패키지에 실린 스킬([[tanstack-intent]] 방식): 설정 없는 세션도 node_modules의 SKILL.md를 스스로 찾아 v9 API를 썼고, 스킬 폴더를 지운 세션도 타입 정의로 맞혔지만 첫 편집까지 171초(스킬을 읽은 두 세션 125~126초)였다. Intent 소비 설정(허용 목록, `AGENTS.md` 블록, 훅)은 결과를 바꾸지 않았다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- Angular 22에서 Signal Forms처럼 새 API를 쓰는 작업 → [[angular-skills]] `angular-developer` 하나를 프로젝트 범위로: 스킬 세션은 `signal-forms.md`를 읽고 Angular 내부 코드 읽기를 9번(스킬 없음 22, `CLAUDE.md` 23)으로 줄여 313.2초·119,001토큰(491.6초·146,404, 547.5초·146,059)에 끝났다. 규칙 하나("Do NOT use null")가 날짜 모델을 바꿔 `min`/`max` 속성을 잃는 득실도 있었다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- Next.js 16.3+ Turbopack 앱의 버그를 실행 중인 앱에서 재현·확인 → [[nextjs-skills]] `next-dev-loop`: 둘 다 버그 3개를 고쳤지만 스킬 쪽만 `/_next/mcp`와 headless 브라우저로 증상을 재현하고 같은 화면에서 해결을 확인했다. 140.4초·84,284토큰 대 233.0초·113,341토큰(1회, 스킬 없는 쪽이 내부 코드를 파고든 탓이 크고, Next.js 팀 자체 평가는 비용 +101%·품질 개선 일관되지 않음). `agent-browser`를 미리 프로젝트에 깐다. install_risk medium, 근거 one-run. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- Next.js 첫 화면 JS를 재며 줄이기 → [[nextjs-skills]] `next-bundle-optimizer`: gzip 323,338B → 181,043B(−44.0%)에 건수·합계·엑셀 파일이 그대로였다. 518.7초·165,202토큰으로 느리니 작은 정리엔 맞지 않는다. 근거 one-run(1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] 줄인 결과(JS 전송 289,659B → 148,901B)는 Lighthouse 13 성능 점수로는 전후 모두 100이라 보이지 않았고, TTI(devtools 2,818 → 2,044ms)·`unused-javascript`(138,506 → 30,307B)·크기 예산으로 보였다. 효과 확인은 점수 대신 크기·TTI로 한다([[lighthouse-ci]], 5회씩). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Expo 앱에 Expo 팀 관례를 심거나 SDK 업그레이드를 agent-cli 절차로 → [[expo-skills]]: 인라인 스타일·`contentInsetAdjustmentBehavior`·네이티브 `Alert.alert`가 코드에 들어왔지만 기능·웹 동작은 스킬 없음과 같았고 요청 없던 탭을 지웠으니 바꿔도 되는 범위를 적는다. 업그레이드는 SDK 57→58을 템플릿과 같은 상태로 올렸지만 바뀐 코드의 근거는 공식 문서·템플릿 diff였고, 최신 SDK 정보는 스킬보다 `agent-cli docs:search`가 앞섰다. 비용 423.5초·146,834토큰 대 416.0초·115,042, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- Vue 3.5 팀 스타일(`shallowRef`, `useTemplateRef`, `useId`, 컴포넌트 분리)을 맞출 때 → [[vue-skills]]: 스타일은 분명히 바뀌었지만 동작은 같았고 시간 2.37배·출력 토큰 2.35배였다. 한글 IME 문제에서는 스킬 문서가 수정 범위를 좁혔다. 비공식 레포다. 작은 수정이 잦으면 넣지 않는다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- Vite 8·Vitest 5 같은 최신 메이저로 옮기는 Vue·Vite 프로젝트 → [[antfu-skills]]: vitest v5 변경 설명이 5.1.2와 맞았다. 흔한 테스트 작성에서는 결과가 같고 토큰만 21% 더 들었으며, 넣기 전에 SKILL.md 첫머리 기준 버전을 `package.json`과 대조한다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] vitest 스킬이 결과를 바꾸지 못한 이유를 뒷받침하는 실측: 스킬 없는 세션 셋이 모두 같은 Vitest 테스트 조합(jsdom + Testing Library + `vi.mock`)을 스스로 골랐고, 결과를 바꾼 것은 요청 문장(엣지 케이스)과 환경(jsdom 대 Browser Mode)이었다([[vitest]], 각 1회). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- shadcn/ui를 지금 판으로 쓰거나 Radix → Base UI 점진 이전 → [[shadcn-skills]]: CLI로 현재 Base UI·`base-nova`를 받았고 `migrate-radix-to-base`는 먼저 멈춰 묻고 팀 수정 폭을 지켰다. 대가는 +660줄·의존성 8, 488.6초·150,267토큰. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- React 성능 리뷰 기준표 → [[vercel-agent-skills]] react-best-practices: 고칠 것이 없다는 판단과 `useMemo`를 쓰지 말 이유를 냈고 `content-visibility` 지적이 측정과 맞았다. 정적 규칙이라 번들을 재야 아는 것은 next-bundle-optimizer 쪽이고, React Native 규칙은 Expo SDK·EAS를 다루지 않는다. 비용 66.8초·68,728토큰, install_risk high(9개 통째일 때), 근거 one-run(1회). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 네이티브 HTML·CSS·JS 패턴과 Baseline 지원 → [[modern-web-guidance]]: 에이전트가 짜기 전에 `search` → `retrieve`로 읽게 하는 쓰임은 문서 기준이고, 실측은 to-be 코드에서 IME `isComposing` 누락을 잡은 1회다. 한국어 질의는 빈 결과. install_risk medium, 근거 one-run. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- React 코드의 흔한 실수 거름망 → [[react-doctor]] CLI(`--no-score --no-supply-chain`, 1벌 1초 안쪽): 직접 만든 React 안티패턴 9개 중 7개를 잡았고 Next.js 버그 앱에서는 하이드레이션 분기만(1/3) 잡았으며, 하이드레이션 0을 확인한 `use(browser())` 수정에는 오탐 error를 냈다. 점수를 목표로 삼지 말고 `prefer-tag-over-role`처럼 프로젝트에서 의미 없는 규칙은 끈다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 메이저가 막 바뀐 공개 라이브러리 → [[context7]] → [[msw]] 실험에서 에이전트가 틀린 `onUnhandledFrame`을 맞게 답했다(나란히 비교는 아님). 버전을 안 주면 기본 브랜치(`canary`·`next`·`main`) 문서이고 태그 없는 버전은 "Version note"와 함께 현재 문서로 대신한다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 셸을 쓸 수 있으면 MCP 대신 `ctx7 library`/`ctx7 docs` → 같은 답에 도구 정의 1,227토큰이 없다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[superpowers]]·[[mattpocock-skills]]·[[ecc]] — 개발 절차(dev-workflow) 묶음이다. 프레임워크 지식이나 공식 설정을 주지 않는다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[claude-plugins-official]]의 pr-review-toolkit·security-guidance·ralph-loop·typescript-lsp — 리뷰 에이전트, 보안 리뷰 훅, 반복 실행 훅, LSP 설정이다. security-guidance는 켜면 433MB venv를 받고 typescript-lsp는 TypeScript 7에서 뜨지 않았다. 같은 마켓의 Expo 플러그인과 혼동하지 않는다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[gstack]] — 브라우저 QA·리뷰 묶음(setup 2.2GB, 전역 훅)이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[taste-skill]]·[[anthropic-skills]] frontend-design — 화면 모양·범위를 다루는 디자인 스킬(guides/ui-design.md)이고 프레임워크 사용법이 아니다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[orca]]·[[openagents]] — 여러 에이전트 운영 도구다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[source-maps]]·[[rea]] — 배포 번들·소스맵 조사(레거시 조사, 배포 전 노출 점검)다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[ponytail]] — 코드를 덜 쓰게 하는 규칙이라 프레임워크 스킬과 같이 넣으면 목표가 부딪힐 수 있다(React 63 → 33줄 대 vue-skills Vue 62 → 101줄). [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[ui-ux-pro-max]]·[[emilkowalski-skills]]·[[impeccable]] — 화면 모양·모션·'AI 티'를 다루는 디자인 도구(guides/ui-design.md)다. 프레임워크 API나 판(version)을 알려 주지 않는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[openai-skills]] — 모델 회사의 범용 스킬 카탈로그(Codex용, 2026-06 deprecated)이고 프레임워크 팀의 공식 스킬이 아니다(goals: code-review, fe-qa, skill-authoring). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Avoid or be careful

- [[expo-skills]] 본문은 `npx --yes @expo/agent-cli@latest`·`eas-cli@latest`를 버전 고정 없이 부르고 여섯 스킬이 `allowed-tools`로 미리 허용한다([[cautions-medium-2]] 155번). agent-cli 텔레메트리는 기본 켜짐이라 `EXPO_NO_TELEMETRY=1`(156번), `eas-simulator`는 다시 묻지 않고 과금 세션을 연다(157번). `create-expo-app`은 `~/.claude`가 있으면 `.claude/settings.json`에 Expo 플러그인을 켜고(`--no-agents-md`로 끔, [[cautions-low-2]] 383번), `agents:setup`은 기본으로 홈에 깐다(384번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- [[nextjs-skills]] `next-dev-loop`는 `npm i -g agent-browser@latest`로 이어지고([[cautions-medium-2]] 150번), `next-cache-components-adoption`은 비대화형이면 묻지 말고 스킬을 깔라고 한다(151번). `/_next/mcp`는 인증 없이 Origin만 검사하니 dev 서버를 127.0.0.1에 묶고(152번), `--restore` 세션 파일은 평문 쿠키다(153번). agent-browser를 미리 프로젝트에 깔고 경로를 알려 준다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[angular-skills]] `ng new --ai-config`의 `.mcp.json`은 버전 고정 없는 `npx -y @angular/cli mcp`를 등록하고([[cautions-low-2]] 381번), `ng mcp`의 `search_documentation`은 질의를 Algolia로 보낸다(380번, `--local-only`). `angular-new-app`이 권하는 `--ai-config=agents`는 CLI 22.3.0이 거부했다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- [[tanstack-intent]]는 허용 목록(`intent.skills`)이 없으면 전이 의존성 스킬까지 띄우고 `npm update`로 바뀌어도 알리지 않는다([[cautions-medium-2]] 154번). 훅 게이트는 편집을 막지 않는다([[cautions-low-2]] 382번). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- [[shadcn-skills]]는 `npx shadcn@latest`를 확인 없이 실행하고([[cautions-medium-2]] 149번) 프로젝트 범위 스킬 폴더를 Tailwind v4가 훑는다([[cautions-low-2]] 372번). 버전을 고정하고 `@source not "../.claude";`를 둔다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- skills CLI로 넣은 스킬은 전체 에이전트 권한으로 돌고([[cautions-medium]] 94번) CLI가 사용 기록을 보낸다(102번). `DISABLE_TELEMETRY=1`로 끄고 SKILL.md를 먼저 읽는다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- [[vercel-agent-skills]] 9개를 통째로 깔면 `vercel-cli-with-tokens`가 토큰 값을 대화에 남긴다([[cautions]] 25번). 규칙 스킬만 고른다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[modern-web-guidance]]는 검색어·가이드 ID·에이전트 이름을 기본으로 Google에 보낸다([[cautions-medium]] 97번). 회사 코드에서는 `DISABLE_TELEMETRY=1`부터 건다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 스킬 판과 프레임워크 판을 맞춰 본다: expo 스킬의 옛 `unstable-native-tabs` 경로, antfu의 미출시 Nuxt 5 기준처럼 어긋나면 공식 문서·템플릿 diff를 따른다([[cautions-low-2]] 375번). [[vue-skills]]는 이름과 달리 비공식이고 원시값 `shallowRef` 같은 강한 규칙이 있다(379번). antfu-create-pr는 PR 본문에 사용자 요청 요약을 싣는다(376번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- [[react-doctor]] 기본 실행은 진단·경로·커밋 SHA·저장소 이름을 점수 API로 보낸다([[cautions]] 27번). `install --yes`는 CI 워크플로·git 훅·Stop 훅까지 쓰고([[cautions-medium-2]] 165번) 스킬은 실행마다 원격 프롬프트를 받는다(166번). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[context7]]: 사내 패키지 이름을 질의에 넣지 않게 규칙을 둔다. 없는 이름도 전송되고 다른 라이브러리 5개가 정상 응답으로 온다([[cautions-medium-2]] 223·225번). 익명 한도는 헤더 기준 200회/월([[cautions-low-2]] 473번). [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Compared on the same bench

- 셋째 묶음 프레임워크 스킬은 예제 앱이 서로 달라(Next.js 16.5 주문 화면, Vue 3.5 `vue-base`, Angular 22, SDK 58 Expo, TanStack Table v9) 노드끼리 숫자를 비교하지 않았다. 각 노드 안의 스킬 있음/없음 A/B는 1회씩이고, 표는 [[agent-skills-bench]]의 Framework official skills bench에 있다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 없음 대비 시간: next-dev-loop 140.4초 대 233.0초, angular 313.2초 대 491.6초, tanstack 첫 편집 125~126초 대 171초(전체는 설정 없음 192.1초, Intent 설정 226.4초, 스킬 폴더 지움 268.1초), expo 423.5초 대 416.0초(토큰 +28%), vue 658.3초 대 277.6초, antfu vitest 117.9초 대 108.2초(토큰 +21%). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 결과물 차이: Next.js는 확인 방법만, Angular는 코드 모양(득실 섞임), Expo는 권장 스타일(기능 같음, 탭 삭제), Vue는 스타일(동작 같음), antfu와 TanStack Intent는 거의 같은 코드였다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- shadcn-skills는 공통 React 실험대(`order-admin`)에서 돌렸다: 스킬 488.6초·150,267토큰·+660줄(Base UI) 대 스킬 없음 387.4초·95,526토큰·+543줄(옛 `new-york`·Radix). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Not covered

- React 자체, Svelte·SvelteKit, Nuxt(antfu의 nuxt 스킬은 버전만 대조), Remix·React Router, Astro, SolidJS 같은 다른 프레임워크의 공식 에이전트 지원과 React Native 일반 스킬(Callstack 스킬은 구성만 봄)은 실측이 없다. 같은 Vue 실험대에서 antfu-skills의 vue 스킬과 vue-skills를 견주지도 않았다. 일반 지식·웹 검색으로 보완한다.
- Expo MCP 서버는 계정이 필요해 붙이지 않았고, EAS 빌드·제출 흐름과 Next.js `next-devtools-mcp`를 클라이언트에 등록한 사용은 돌리지 않았다. 일반 지식·웹 검색으로 보완한다.
- Context7 같은 문서 검색 MCP와 공식 문서 직접 읽기를 공식 스킬과 나란히 비교한 기록이 없다. Context7 단독 실측은 [[context7]]. 일반 지식·웹 검색으로 보완한다.
- 큰 기존 앱에서의 효과와 Next.js·Angular 메이저 업그레이드는 재지 않았다(업그레이드 실측은 Expo SDK 57→58 한 번). 일반 지식·웹 검색으로 보완한다.
