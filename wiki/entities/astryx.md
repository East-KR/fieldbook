---
name: astryx
description: Meta가 공개한 React 19 디자인 시스템(컴포넌트 174개, 테마, 페이지 템플릿 58개)과 에이전트용 CLI·MCP 서버. Astryx로 관리 화면을 만들거나 에이전트에게 맡길 때 읽는다.
aliases: ["Astryx", "아스트릭스", "@astryxdesign/core", "@astryxdesign/cli", "meta/astryx"]
metadata:
  type: design-system
  repo: meta/astryx
  homepage: https://astryx.atmeta.com
  license: MIT
  tags: [AI×FE, 디자인 시스템, MCP]
  status: tried
  last_verified: 2026-12-02
  sources: [2026-12-01-astryx, 2026-12-01-open-design, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode, 2026-12-04-storybook]
  goals: [ui-design, legacy-modernization]
  use_when: "레거시식 관리 화면(조회 조건 + 그리드 + 팝업)을 React 19 디자인 시스템으로 다시 만들고 규칙 준수를 `doctor`로 검사하고 싶을 때(회원 관리 화면 266줄, `doctor --built` pass 27). 여러 화면을 테마 하나로 맞출 때(화면 코드 수정 없이 테마 적용)."
  avoid_when: "번들 크기가 빠듯한 앱(화면 하나에 JS 1,052.59 kB). 베타 변경을 감당하기 어려운 프로젝트(0.7.17, experimental 테마 에디터). 엑셀식 그리드 편집이 핵심인 화면(확인 안 함). 'AI 티' 검사는 impeccable."
  install_risk: medium
  cost: "새 앱 설치~init 약 20초, 데모 앱 node_modules 317MB, 화면 하나 JS 1,052.59 kB(gzip 336.49), MCP 도구 정의 21,200토큰(각 1회)"
  evidence: one-run
---

## Current picture

- Meta 사내에서 8년간 키워 13,000개 넘는 앱에서 쓴다고 llms.txt가 소개하는 React 19 디자인 시스템이다. 컴포넌트 174개, 테마 패키지, 페이지 템플릿 58개, CLI가 한 묶음이다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 새 Vite 앱에 깔아 회원 관리 화면(검색 폼, 정렬·페이지 이동 테이블, 수정 다이얼로그)을 `App.tsx` 266줄로 만들었고 `doctor --built`는 pass 27, warn 0, fail 0이었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- "agent ready"는 에이전트가 따를 순서(AGENTS.md 규칙)와 결과 검사 도구(`doctor`)를 프로젝트에 깔아 준다는 뜻이었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마를 말로 부탁해(`theme editor how`) 만든 brand 테마는 `App.tsx`를 고치지 않고 적용됐다. 다만 선택 상태 6곳은 닿지 않았다(missed 6). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 베타다. npm latest는 0.7.17, 레포 HEAD는 0.7.18(canary)이고 테마 에디터는 experimental이다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 화면 하나짜리 앱인데 JS 번들이 1,052.59 kB(gzip 336.49 kB)로 Vite의 500 kB 경고가 났다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 추천 템플릿(`table-filter`)은 StyleX 컴파일러 플러그인이 필요해 기본 Vite 설정에서는 쓰지 못했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 주의: `TableColumn.width`는 숫자가 아니라 `pixel()`/`proportional()` 값이고, 없는 아이콘 이름은 오류 없이 조용히 무시된다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 주의: 설치 전 `npx astryx`는 다른 패키지로 연결되므로 `npx @astryxdesign/cli`로 시작하고, `init --user`는 홈 폴더에 쓴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (아이디어) [[open-design]]으로 HTML 시안을 만들고 Astryx 같은 컴포넌트 시스템으로 구현하는 흐름을 Open Design 글이 제안한다(문서·코드로만). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 2026-12-02 다시 띄운 stdio 서버(0.7.17, `tools/list`만, 가짜 HOME): 도구 56개 93,678바이트 229ms, 모델용 JSON 정의 21,200토큰(`o200k_base`), TypeScript로 바꾸면 30,128토큰(+42%). (아이디어) 호스팅 MCP `astryx.atmeta.com/mcp`에 플러그인 스킬("`astryx build`부터")을 Skills over MCP로 실으면 설치 없이 둘 다 받는다. [[code-mode]] [[skills-over-mcp]] [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, StyleX, Storybook, CLI workflow and AGENTS.md rules, Component API gotchas, Theme editing, MCP server, llms.txt, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 관리 화면을 디자인 시스템으로 다시 만드는 데 맞다: 사람이 AGENTS.md 흐름(`astryx build` → 템플릿 → `component`)을 따라 검색 폼·정렬·페이지 이동 표·수정 다이얼로그를 `App.tsx` 266줄(div·CSS 파일 없음)로 만들었고 `doctor --built`는 pass 27·fail 0이었다. 실제 에이전트에게 여러 화면을 맡겨 규칙 준수를 잰 적은 없다(1회). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (판정) 타입과 조용한 실패가 걸림돌이다: `TableColumn.width`는 숫자가 아니라 `pixel()`·`proportional()`이라 tsc 오류 8건이 났고(문서 요약에 타입이 빠짐), 없는 아이콘 이름은 경고 없이 무시됐다([[cautions-low]] 271번). 추천 템플릿 `table-filter`는 StyleX 컴파일러가 필요해 기본 Vite에서 쓰지 못했고, 새 create-vite의 TypeScript 7에서는 `doctor`의 props 검사가 빠진다. `tsc -b`를 마지막 방어선으로 둔다(1회). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (판정) 다른 디자인 도구와 자리가 다르다: [[impeccable]]은 디자인 시스템 없이 'AI 티'를 찾고 Astryx `doctor`는 raw 요소·하드코딩 값을 막는 디자인 시스템 준수 검사다. [[open-design]]이 글·토큰·견본 HTML로 시안을 만드는 것과 달리 실제 React 컴포넌트 174개로 제품 코드를 만든다(open-design 쪽은 문서 기준). 2026-12-04 관리자 다듬기 비교([[agent-skills]])에는 들어가지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) MCP는 붙지만 무겁다: `npx astryx mcp` stdio는 도구 56개로 `search`가 동작했지만 `tools/list`가 93,678바이트, 모델용 정의 21,200토큰이고 llms.txt도 문서 대신 CLI를 쓰라고 한다. 컨텍스트가 빠듯하면 CLI(`--json`, `--dense`)를 쓴다(추정). MCP 연결 용도만으로 고를 근거는 약하다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (판정) install_risk medium(기준 2): 라이브러리는 프로젝트 의존성이고 `init`은 프로젝트에 AGENTS.md·GEMINI.md를 쓰며 폴더 밖은 CLI 캐시 11MB였다. 다만 `init --user`는 켜면 홈 `~/.agents/skills`에 쓰고 `~/.claude/skills`에 링크하고([[cautions-medium]] 111번, 문서 기준), 설치 전 `npx astryx`는 이름만 같은 다른 패키지로 간다(85번). 레포·Storybook을 받으면 GB 단위 디스크(`node_modules` 1.2GB, pnpm 저장소 2.0GB, [[cautions-low]] 257·260번)와 Storybook 텔레메트리(205번)가 따라온다. 낮추는 법: `npx @astryxdesign/cli`로 시작, 프로젝트 범위 `init`, 버전 고정(268번), 라이브러리만 쓸 거면 클론하지 않는다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (판정) 설치는 빠르지만 결과가 무겁다: 새 앱 설치~init 약 20초인데 화면 하나짜리 앱의 JS가 1,052.59 kB(gzip 336.49 kB)로 Vite 500 kB 경고가 났다(코드 분할 미시도, 1회). [source: 2026-12-01-astryx | as-of: 2026-12-01]

## What it is

- React 19용 컴포넌트 라이브러리이고 init이 만든 문서 기준 컴포넌트가 174개다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 안에서는 StyleX로 스타일을 짰지만 미리 빌드한 CSS를 함께 배포해, 앱은 CSS 두 개를 import하고 `<Theme>`으로 감싸면 된다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 기본 Vite 설정에서는 빌드 플러그인을 따로 넣지 않아도 동작했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 공개 테마는 neutral, butter, chocolate, matcha, stone, gothic, y2k 일곱 개이고 gothic은 배경이 어두운 테마다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마는 CSS 변수 묶음이다. 테마 에디터가 색, 간격, 모서리를 "다이얼"처럼 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 라이선스 MIT, GitHub 스타 34,168(2026-12-01 기준), 분석 커밋 `2999b15`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 필요한 것: React 19와 Node 22.13 이상(doctor가 검사하는 최소 버전). API 키나 로그인은 필요 없다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## How to run

- 새 앱 설치: `npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex`, `npm install -D @astryxdesign/cli`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 초기화: `npx @astryxdesign/cli init`, 이어서 `npx astryx theme add neutral`(`src/astryx-themes.ts` 생성). 설치부터 init까지 20초 남짓. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `init`은 아무것도 묻지 않고 `AGENTS.md`와 `GEMINI.md`(AGENTS.md를 import하는 한 줄)를 만들고 다음 할 일을 번호로 알려 준다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `main.tsx`에 `import '@astryxdesign/core/reset.css'`, `import '@astryxdesign/core/astryx.css'`를 넣고 `<Theme theme={themes[defaultThemeSlug]}>`로 앱을 감싼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `init`은 CLAUDE.md가 없는 새 프로젝트에서는 만들지 않는다. Claude Code용은 `--agent claude`를 붙이면 `.claude/CLAUDE.md`에 쓴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 대상 파일은 `--agent claude|cursor|codex|all` 또는 `--agent-docs-path .cursor/rules/astryx.mdc`로 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 레포 Storybook: `git clone --depth 1 --filter=blob:none --no-checkout`, `git sparse-checkout set --no-cone '/*' '!/apps/docsite/public/' '!/.github/visual-baseline/'`, `corepack pnpm install --frozen-lockfile`, 그다음 `apps/storybook`에서 `corepack pnpm exec storybook dev -p 5440 --host 127.0.0.1 --ci --no-open --disable-telemetry`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 레포는 `pnpm-lock.yaml`이고 `packageManager`가 pnpm 11.10.0이라 corepack으로 그 버전을 불렀다. `.nvmrc`는 Node 24지만 Node 22.23.3에서도 문제없었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Storybook URL의 `globals=astryxTheme:<이름>`으로 같은 스토리를 다른 테마로 볼 수 있다. 예: `/iframe.html?id=core-tablepagination--with-selection&globals=astryxTheme:y2k`. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## StyleX

- Astryx는 내부를 StyleX로 짰지만 미리 빌드한 CSS를 배포해 기본 Vite 설정에서는 컴파일러 플러그인이 필요 없다. 앱에는 `@stylexjs/stylex` 런타임이 필요하다(peer dependency). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Astryx의 `table-filter` 같은 템플릿은 StyleX 컴파일러 플러그인이 있어야 쓸 수 있다. 설정 절차는 `npx astryx docs styling-overview stylex-own-code`(실행하지 않음). [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Storybook

- Astryx Storybook(10.6.2)은 빌드 없이 소스를 바로 읽어 30초 안에 떴고 스토리와 문서 항목이 3,305개였다. URL의 `globals=astryxTheme:<이름>`으로 테마를 고정해 headless 캡처할 수 있다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 실행 옵션 `storybook dev -p 5440 --host 127.0.0.1 --ci --no-open --disable-telemetry`와 `STORYBOOK_DISABLE_TELEMETRY=1`로 텔레메트리를 끄고 띄웠다. 실행 중 `~/.storybook/settings.json`이 생긴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 레포 자체도 Storybook 스토리를 찍어 비교하는 시각 회귀 검사를 쓴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## CLI workflow and AGENTS.md rules

- init이 만든 `AGENTS.md`는 36줄이고, `ASTRYX:START`와 `ASTRYX:END` 마커 사이 31줄이 Astryx 몫이다. CLI는 마커 안쪽만 관리하고 `astryx upgrade`가 이 블록을 갱신한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 워크플로: 모든 페이지는 템플릿에서 시작한다. 1) `astryx build "<idea>"` 2) `astryx template <name> <path>` 3) `astryx component <Name>`으로 props를 읽고 사용. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 넘기기 전에 `astryx doctor --built <dir>`를 돌리고 실패하면 넘기지 않는다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 규칙: `<div>` 금지(레이아웃과 간격은 컴포넌트가 담당). 컴포넌트 props를 먼저, 그다음 토큰(`var(--color-*|--spacing-*|--radius-*)`)을 쓰고 raw hex/px는 금지. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 규칙: 팔레트와 커스텀 색은 테마로 처리하고 `:root` 덮어쓰기는 금지. SELF-CHECK로 raw `<div>`/`<span>`, 가져온 .css/@apply, 하드코딩 #hex/px를 컴포넌트나 토큰으로 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 이름 규칙: 버튼과 배지는 텍스트를 `label`로 받고, boolean props는 `isOpen`, `isDisabled`처럼 is나 has로 시작한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `astryx build "<화면 설명>"`은 가장 가까운 템플릿 하나, 대안 템플릿, 블록 예제, 컴포넌트를 각각 실행할 명령과 함께 돌려준다. 이번에는 `table-filter`가 추천됐고 대안은 `form-wizard-dialog`, `table-page`였다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 블록 예제와 컴포넌트 읽기: `npx astryx template DialogFormDialog`, `npx astryx component Table TextInput Selector Dialog FormLayout`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `--json`은 `{apiVersion, type, data, meta}` 봉투로 답하고 오류는 `ERR_UNKNOWN_COMPONENT` 같은 고정 코드와 추천 이름으로 돌려준다. 출력을 줄이려면 `--dense`나 `--detail brief`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `doctor`는 설치와 테마 연결뿐 아니라 소스를 읽어 raw 요소, 직접 그린 아이콘, 별도 스타일까지 판단한다. 이번 결과는 `pass: 27, warn: 0, fail: 0, info: 11`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- TypeScript 7에서는 doctor의 `core-props` 검사가 건너뛰어진다(TS 7에 `createProgram` API가 없음). TS 6 API 패키지 `@typescript/typescript6` 설치 안내가 나온다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 레포의 Claude Code·Codex 플러그인(`plugins/astryx`)은 "UI 작업 때 `astryx build`부터 하라"는 스킬 하나다. 코드만 읽었고 설치하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `internal/vibe-tests`에는 AGENTS.md가 LLM 코드 품질을 얼마나 올리는지 재는 내부 테스트(프롬프트 21개)가 있다. 읽기만 했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Component API gotchas

- `TableColumn.width`는 숫자가 아니다. `pixel(110)`이나 `proportional(1)`을 `@astryxdesign/core/Table`에서 import해 써야 한다. 숫자를 넣으면 `error TS2322: Type 'number' is not assignable to type 'ColumnWidth | undefined'`가 난다(8건). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `astryx component Table` 요약에는 `width?`라고만 나와 타입을 알 수 없어 타입 정의를 열어야 했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 없는 아이콘 이름은 조용히 무시된다. `SideNavItem icon="person"`은 타입 오류도 콘솔 경고도 없이 아이콘만 빠졌다. 쓸 수 있는 이름은 `astryx docs icons`에 있고 `person`은 없다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테이블 정렬과 페이지 이동은 플러그인 방식이다. 플러그인은 헤더 표시와 버튼만 그리고, 정렬과 페이지 자르기는 앱 코드가 한다(`useTableSortableState`, `useTableSortable`, `useTablePagination`, `plugins={{sort, pagination}}`). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `<Table<Member> data columns idKey="id" density="compact" hasHover plugins=…/>` 형태로 쓴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 다이얼로그는 `Dialog`(`isOpen`, `onOpenChange`, `purpose="form"`, `width={520}`) 안에 `Layout`(header, content, footer)을 넣고 필드는 `FormLayout`으로 배치한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 문서에 따르면 `purpose="form"`이면 입력 시작 후 바깥 클릭으로 닫히지 않고 `required`면 Esc로도 닫히지 않는다. 포커스 이동과 Esc 동작은 직접 확인하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `<form>`은 raw 요소로 써도 된다고 문서가 안내한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Theme editing

- 새 테마: `npx astryx experimental theme editor new brand --like neutral`. 말로 요청: `npx astryx experimental theme editor how "<영어 문장>"`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `how`는 요청을 aspects(spacing, colors, corners)로 나누고 실행할 명령을 순서와 함께 돌려준다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 적용한 명령: `set brand spacing less`, `set brand accent '#166534'`, `set brand --color-accent '#2d7448' --mode dark`, `set brand corners less`, 마지막으로 `npx astryx theme add brand && npx astryx theme use brand`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 바뀐 파일은 `src/astryx-themes.ts`, `themes/brand/`, `src/themes/brand/`뿐이고 `App.tsx`는 한 줄도 고치지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `accent` 설정 뒤 `missed: 6 misses on 6 parts`가 나왔다(button variant:primary disabled, side-nav-item selected, number-input-stepper direction, pagination-item selected, segmented-control-item selected, top-nav-item selected). 해당 부분은 base 테마 모양 그대로다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 다크 모드 강조색 `#2d7448` 설정 시 `progress-bar-fill`이 트랙 `#525252` 위에서 1.38:1이라 3:1 기준 경고가 났다. 고칠 명령 `set brand background-color '#81ac91' --on progress-bar-fill --mode dark`가 제시됐지만 적용하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `editor show --png`는 Playwright나 Chrome이 필요해 쓰지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마 에디터 같은 experimental 기능은 patch 릴리스에서도 바뀔 수 있다고 표시돼 있다. 버전을 고정하고 `astryx upgrade --apply`(codemod)로 올리는 흐름을 전제로 써야 한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## MCP server

- `npx astryx mcp`(프로젝트 폴더, stdio)가 CLI 명령을 [[mcp]] 도구로 내준다. `--docs-only`는 문서 읽기 명령만. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 직접 stdio로 붙어 initialize, tools/list, tools/call(search)을 확인했다. 서버 이름 `astryx`, title `Astryx CLI`, version `0.7.17`, 도구 56개. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 도구 이름은 명령 이름을 옮긴 것(`theme build`는 `theme_build`)이고 응답은 CLI `--json`과 같은 JSON 봉투다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `search`로 "data table pagination"을 찾으니 `matchCount` 347, 첫 결과는 `Pagination`(`import: @astryxdesign/core/Pagination`, `command: astryx component Pagination`). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 호스팅 MCP `https://astryx.atmeta.com/mcp`는 최신 릴리스의 문서 읽기 도구만 Streamable HTTP로 제공한다. 코드만 읽었고 실행하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 에이전트에 붙이는 명령(실행하지 않음): `claude mcp add astryx -- npx @astryxdesign/cli mcp`, `claude mcp add --transport http astryx https://astryx.atmeta.com/mcp`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Claude Code 플러그인(실행하지 않음): `claude plugin marketplace add meta/astryx`, `claude plugin install astryx@astryx`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 2026-12-02 다시 띄움(`tools/list`만, 가짜 HOME): Astryx 0.7.17 도구 56개, `tools/list` 93,678바이트, 229ms. 모델용 JSON 정의 21,200토큰 → Cloudflare `generateTypesFromJsonSchema` TypeScript 30,128토큰(+42%, `o200k_base`). [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) 호스팅 MCP `astryx.atmeta.com/mcp`(문서 읽기 도구만)에 플러그인 스킬("`astryx build`부터")을 Skills over MCP로 실으면 설치 없이 도구와 스킬을 함께 받는다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## llms.txt

- `https://astryx.atmeta.com/llms.txt`는 GET으로 받아 보니 문서를 긁지 말고 CLI를 쓰라는 짧은 안내였다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `https://astryx.atmeta.com/llms.txt`는 문서를 긁지 말고 CLI(`npx @astryxdesign/cli search|docs|component`)를 쓰라고 안내하고, 설치 전 `npx astryx`는 이름만 같은 다른 패키지라고 경고한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- llms.txt는 Astryx를 "fully customizable and agent ready" 디자인 시스템이라고 소개하고, Meta 안에서 8년 동안 13,000개가 넘는 앱에서 쓴다고 적는다. 이 주장은 검증하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Observed results

- 레포 GitHub 기준 1.3GB, 현재 트리 404MB(그중 253MB가 `apps/docsite/public` 이미지). sparse 체크아웃 후 작업 트리 214MB(.git 50MB), `node_modules` 1.2GB. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `pnpm install` 15초(`Packages: +1068`, 워크스페이스 27개). 클론부터 Storybook 기동까지 약 3분. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Storybook 10.6.2는 빌드 없이 소스를 바로 읽어 30초 안에 떴다(manager 1.64 s, preview 150 ms). 스토리와 문서 항목 3,305개, Core 아래 컴포넌트 그룹 198개. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마를 바꾸면 색뿐 아니라 글꼴, 행 높이, 구분선 두께가 달라진다. y2k는 구분선이 굵고 행이 넓어 이메일이 줄바꿈된다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 데모 앱 빌드: JS 1,052.59 kB(gzip 336.49 kB), CSS 338.73 kB(gzip 51.42 kB), 2983 modules, 538ms. 코드 분할은 시도하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 상태를 "휴면"으로 바꿔 조회하면 24명이 3명이 됐다(headless Playwright로 확인). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- brand 테마: 주요 버튼과 정렬 화살표가 녹색, 테이블 행 높이 감소, 입력창·카드·다이얼로그 모서리가 각지게 바뀌었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Limits and gotchas

- 베타: README에 Beta라고 적혀 있다. 버전 고정이 전제다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 번들이 크다: 화면 하나짜리 앱에서 JS 1,052KB(gzip 336KB). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 추천 템플릿이 StyleX 컴파일러를 요구한다. 설정은 `npx astryx docs styling-overview stylex-own-code`에 있다(실행하지 않음). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 최신 create-vite 템플릿이 TypeScript 7을 넣어 새 앱이면 doctor의 props 검사가 바로 빠진다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마 변경이 선택 상태 등 6곳에 닿지 않았고, 다크 모드 진행 막대 대비 경고는 고치지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 레포가 무겁다. 라이브러리만 쓸 거라면 클론할 필요가 없다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 확인하지 않은 것: sandbox 앱(`pnpm dev:sandbox`), 문서 사이트, 다크 모드, RTL, 모바일 BottomSheet 전환. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 확인하지 않은 것: 셀 편집, 행 추가·삭제 같은 엑셀식 그리드 편집. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Security and privacy

- 주의(보안, medium): 프로젝트 의존성으로 설치하기 전에는 `npx astryx`가 이름만 같은 다른 패키지로 연결된다. `npx @astryxdesign/cli`처럼 scope를 붙여 시작한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 주의(자격 증명·설정 폴더, medium): `init --user`는 `~/.agents/skills/astryx/SKILL.md`를 쓰고 `~/.claude/skills` 같은 에이전트 설정 폴더에 링크한다. 실행하지 않았다. 프로젝트 하나면 프로젝트 범위 `init`으로 충분하다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 설치 전 스크립트를 훑으니 다국어 파일 생성, husky, 안내 출력, 샌드박스 폴더의 `astryx init`뿐이었고 그대로 설치했다. `corepack enable`은 하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 폴더 밖에 남은 것: `~/Library/pnpm/store/v11`(전체 2.0GB), `~/.cache/node/corepack/v1/pnpm/11.10.0`, `~/Library/Caches/astryx`(Astryx CLI 캐시 11MB), `~/.storybook/settings.json`, `~/.npm/_npx`, `~/.cache/uv`. 에이전트 설정 폴더에는 아무것도 쓰지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Storybook은 `--disable-telemetry`와 `STORYBOOK_DISABLE_TELEMETRY=1`로 텔레메트리를 끄고 실행했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Use cases

- 레거시 관리 화면을 새 스택으로 다시 만들 때(해 봤다). "조회 조건 + 그리드 + 팝업"을 TextInput, Selector, Table, Dialog, FormLayout으로 266줄에 옮겼다. [[legacy-modernization]] [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 여러 화면을 사내 브랜드 하나로 맞출 때(해 봤다). `spacing less` 한 줄로 촘촘한 관리 화면을 만들 수 있었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 코딩 에이전트가 디자인 시스템을 지키며 화면을 만들게 할 때: 흐름은 사람이 따라가 봤다. (아이디어) 실제 에이전트에게 여러 화면을 맡겨 품질을 재는 것은 하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (아이디어) 에이전트가 만든 화면을 `doctor`로 걸러 "raw div 없음, 하드코딩 색 없음"을 리뷰 기준으로 삼는다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- MCP만 붙는 도구에서 컴포넌트 문서를 찾을 때: 로컬 stdio는 해 봤고, (아이디어) 호스팅 MCP는 코드만 읽었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (아이디어) as-is/to-be 화면 비교의 기준 이미지를 Storybook `globals`로 테마와 상태를 고정해 headless로 남긴다. 캡처 자체는 해 봤다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Related

- [[design-systems]] — 디자인 시스템 일반과 에이전트 친화 특징. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[mcp]] — `astryx mcp`가 CLI 명령 56개를 MCP 도구로 내준다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[agent-skills]] — 플러그인 스킬 하나와 `init --user` 전역 스킬. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[agents-md]] — `init`이 관리하는 AGENTS.md 마커 블록. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[legacy-modernization]] — 레거시 관리 화면을 266줄로 다시 만든 사례. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[code-review]] — `doctor`를 에이전트 화면의 리뷰 기준으로 쓰는 아이디어. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[impeccable]] — (아이디어) 비교 대상. Astryx는 디자인 시스템 규칙 준수를 `doctor`로 검사하고, Impeccable은 디자인 시스템 없이 'AI 티'를 규칙으로 찾고 DESIGN.md 앞머리로 팀 규칙도 검사한다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[claude-code]] — `claude mcp add astryx ...` 등록 명령과 Claude Code·Codex 플러그인. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[cautions]] — `npx astryx` 이름 충돌과 `init --user` 주의점 순위.
- [[2026-12-01-astryx]] — 원문 글.
- [[open-design]] — 디자인 시스템을 컴포넌트가 아닌 글·토큰·견본 HTML로 주고 HTML 프로토타입을 만든다(문서·코드로만). README도 결과를 Claude Code나 Cursor에 넘겨 React로 바꾸라고 안내한다. (아이디어) 시안은 Open Design, 구현은 Astryx 같은 컴포넌트 시스템. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[code-mode]] — `tools/list` 크기와 도구 정의 토큰 실측.
- [[skills-over-mcp]] — 호스팅 MCP에 스킬을 같이 싣는 길(아이디어).
- [[storybook]] — 이 레포가 쓰는 Storybook(10.6.2)의 11판. 11은 범용 에이전트 기능(스킬·컴포넌트 매니페스트·MCP)을 기본으로 갖는다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
