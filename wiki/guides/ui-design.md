---
name: ui-design
description: UI 디자인 품질·디자인 시스템·컴포넌트 라이브러리·애니메이션 도구를 고를 때 읽는다. 주류 기본값(디자인 도구, 컴포넌트 라이브러리, 토큰, Storybook(실측), 모션)을 먼저 두고, 같은 관리자 화면에 돌린 디자인 스킬 다섯 세션과 'AI 티' 검사기의 결과·주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agency-agents, 2026-12-01-astryx, 2026-12-01-bifrost, 2026-12-01-ecc, 2026-12-01-gpui, 2026-12-01-hallmark, 2026-12-01-impeccable, 2026-12-01-mastra, 2026-12-01-open-design, 2026-12-01-page-agent, 2026-12-01-qmd, 2026-12-02-orca-herdr, 2026-12-04-anthropic-skills, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-gstack, 2026-12-04-mattpocock-skills, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-04-storybook]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- Fieldbook에서 직접 써 본 디자인 시스템은 astryx 하나이고, 실제 에이전트에게 여러 화면을 맡겨 디자인 시스템 규칙 준수를 잰 적은 없다. 디자인 도구·컴포넌트 라이브러리 선택은 주류 기본값에서 시작한다. [source: 2026-12-01-astryx | as-of: 2026-12-01] 2026-12-04에 Storybook으로 한 화면만 재 봤다: 공통 컴포넌트 재사용은 스킬·MCP 유무와 상관없이 4/4였다(1회, [[storybook]]). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 같은 관리자 화면 "보기 좋게 다듬어 주세요" 다섯 세션(각 1회)에서 범위를 지킨 것은 anthropic-skills frontend-design(코드 167줄)과 vercel-agent-skills(174줄)였고, ui-ux-pro-max(452)·taste-skill(350)·스킬 없음(282)은 검색·필터·확인 창을 더했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 디자인 스킬은 렌더링 확인을 대신하지 못했다: 브라우저 없는 네 세션이 같은 390px 넘침을 냈고 화면을 찍어 본 세션만 고쳤다. 다듬기 뒤에는 너비별 headless 확인을 붙인다(guides/fe-qa.md). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 'AI 티' 검사는 있는 페이지는 impeccable, 새 페이지는 hallmark·taste-skill로 나뉘고 효과는 마케팅·랜딩 페이지에서만 봤다. 관리자 화면에서 impeccable은 0건, taste-skill 검사기는 랜딩으로 읽어 FAIL 26이었다. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 라이브러리를 지금 판으로 쓰게 하는 효과는 shadcn-skills에서 분명했다(스킬 없는 세션은 기억으로 옛 `new-york`·Radix). 모션 스킬은 짜는 효과가 작았고 점검 스킬이 더 쓸모 있었다(각 1회). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 한국어 주의: 디자인 스킬 대부분이 라틴 글꼴만 다루고 한국어 질의는 0건이었다. 한글 글꼴과 `word-break: keep-all`을 먼저 정한다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- Figma — 시안·핸드오프의 기본값. Dev Mode와 Figma MCP 서버로 디자인 정보를 에이전트에 넘긴다(맹검 평가에서 빠뜨린 도구). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 컴포넌트 라이브러리·디자인 시스템 — MUI, Ant Design, Mantine, Chakra UI 같은 완성형이나 팀 디자인 시스템 하나를 정하고 에이전트가 그 컴포넌트만 쓰게 한다. 스타일은 Tailwind CSS나 CSS Modules. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- shadcn/ui(Radix·Base UI 위) — 코드를 프로젝트에 복사해 고쳐 쓰는 방식. Fieldbook 결과는 아래([[shadcn-skills]]). [일반 지식 | as-of: 2026-12-04]
- 디자인 토큰 — CSS 변수 테마, W3C DTCG 형식과 Style Dictionary 같은 변환 도구. 색·간격·글꼴을 토큰으로만 바꾸게 한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- Storybook — 컴포넌트를 상태별로 보고 문서화하며, Chromatic 같은 시각 리뷰를 붙인다. Fieldbook 실측([[storybook]] 11, 1회): 공통 컴포넌트 4개에 스토리가 있는 작은 저장소에서 새 화면을 맡기자 스킬 없음·Storybook 스킬·Storybook MCP 셋 다 공통 컴포넌트 4/4를 재사용했고, 다른 것은 테스트 경로(스킬·MCP는 Storybook 테스트로 접근성 경고를 알림)와 비용이었다. 텔레메트리가 기본으로 켜져 에이전트 이름을 보낸다([[cautions-medium-2]] 175번). Chromatic 시각 리뷰는 계정이 필요해 Fieldbook 미검증. [source: 2026-12-04-storybook | as-of: 2026-12-04] [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 모션 — CSS transition·`@starting-style`·View Transitions API를 먼저 쓰고, 복잡하면 Motion(옛 Framer Motion)이나 GSAP. `prefers-reduced-motion`을 지킨다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 렌더링 확인 — Playwright 스크린샷으로 여러 너비를 찍어 본다. 디자인 작업의 마지막 단계로 둔다(guides/fe-qa.md). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 있는 관리자·업무 화면을 기능·라벨 그대로 다듬기 → [[anthropic-skills]] frontend-design: 다섯 세션 중 가장 작은 167줄이었고 필터·검색을 "기능이지 다듬기가 아니라서" 뺐다. 넘침은 막지 못했고 답장이 영어였다. 비용 175.8초·66,827토큰(스킬 없음 287.7초·77,096), install_risk high(example-skills 통째일 때, 이 스킬만이면 낮음), 근거 one-run(1회). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- PR 전 UI 세부(포커스·대비·`tabular-nums`·`role="status"`) → [[vercel-agent-skills]] web-design-guidelines: 기능을 더하지 않았고 지적이 측정과 맞았지만 미감 지침이 없어 모양은 기준선과 비슷했다. 비용 191.8초·82,678토큰, install_risk high(9개 통째일 때), 근거 one-run(1회). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 스타일 이름과 "구조·동작은 그대로, 토큰만"을 정해 준 retheme → [[ui-ux-pro-max]]: 구조를 두고 팔레트·간격 토큰만 옮겼고 넘침이 없었다. 넓은 요청에서는 452줄로 범위가 가장 많이 늘었고 관리자 질의에 랜딩·IoT 색·한글 없는 Fira를 추천했다. 비용 394.2초·117,286토큰, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 회사·가게 소개 페이지를 빈 폴더에서 → [[taste-skill]]: 사진이 이끄는 페이지로 게이트 PASS에 닿았지만 5,979.3초·617,037토큰(스킬 없음의 시간 10.7배·토큰 6.0배)이 들었고 대역 사진 10장·가정 가격 8개가 표시 없이 들어갔다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 새 마케팅 페이지에서 처음부터 'AI 티'를 막기 → [[hallmark]]: 히어로 린트 3 FAIL 2 REFLEX에서 0 FAIL 0 REFLEX까지 갔고 렌더 린트(1.5~3.4초)가 회귀를 숫자로 잡았다. 한국어는 글꼴 토큰과 `keep-all`을 먼저 둔다. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 있는 랜딩 페이지의 'AI 티'·팀 DESIGN.md 규칙 위반 찾기 → [[impeccable]]: 렌더링 검사 34건이 critique·polish 한 번 뒤 1건이 됐고 DESIGN.md 규칙으로 77건을 냈다. 관리자 화면에서는 0건. 비용 정적 0.27초·렌더링 5.0초, install_risk medium, 근거 repeated. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 관리 화면을 디자인 시스템 컴포넌트로 다시 만들고 규칙 준수를 검사 → [[astryx]]: 사람이 따라가 `App.tsx` 266줄, `doctor --built` pass 27이었다. 화면 하나 JS 1,052.59 kB, 0.7.17 베타, 타입 오류 8건. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 사내 공통 컴포넌트를 에이전트에게 알려 주고 상태별 스토리로 고정할 때 → [[storybook]] 11: JSDoc 한국어 설명이 `docs list`/`docs show` 매니페스트에 그대로 실렸고(JSX 프로젝트는 props 타입 `any`), 스토리 테스트가 기존 접근성 문제(`empty-table-header`)와 주입한 버그를 잡았다. 작은 저장소에서 스킬·MCP는 재사용을 늘리지 않았다(세 세션 모두 4/4). 로컬 시각 비교는 Vitest `toMatchScreenshot` + CSF Factories `Story.run()`으로 버튼 여백 변화(799px 차이)를 잡았다. 비용 `init` 39.5초·`node_modules` 39 → 150MB·Playwright +586MB, 세션 스킬 142.4초·76,119토큰 / MCP 197.3초·90,451 / 없음 146.1초·69,986. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 화면을 shadcn/ui로 옮기거나 컴포넌트를 더할 때 → [[shadcn-skills]]: CLI로 지금 기본인 Base UI·`base-nova`를 받았고 한글 글꼴(Pretendard)을 챙겼다. 대가는 +660줄·의존성 8·`node_modules` 195MB(네이티브 `<dialog>`는 +48줄). 비용 488.6초·150,267토큰, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 짠 모션의 시간·곡선 점검 → [[emilkowalski-skills]] `/review-animations`: 닫힘 150ms·`ease-in-out`을 Block했다. 짜는 스킬은 스킬 없는 세션과 같은 곡선을 냈고 토큰만 1.35배였다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- (문서 기준) 브리프에서 시안·덱을 뽑는 작업 공간이나 DESIGN.md + `tokens.css` 패키지 틀 → [[open-design]]: 실행하지 않아 결과 품질은 모른다. install_risk high, 근거 docs-only. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (문서 기준) Rust 데스크톱 사내 도구에 완성된 컴포넌트와 JSON 토큰 테마 → [[gpui-kit]]: 웹 제품에는 고르지 않는다(WASM은 showcase-only). install_risk low, 근거 docs-only. [source: 2026-12-01-gpui | as-of: 2026-12-01]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[gstack]] — 브라우저 QA·리뷰·위험 명령 가드 묶음(fe-qa, code-review, agent-safety)이다. 디자인 스킬이 아니고 setup이 2.2GB에 전역 훅을 넣는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[superpowers]]·[[ecc]]·[[mattpocock-skills]] — 개발 절차(dev-workflow) 묶음이다. 화면 모양을 바꾼다는 근거가 없다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[claude-plugins-official]] code-simplifier·ralph-loop — 다듬은 화면에 code-simplifier를 돌리자 코드가 282 → 295줄로 늘고 390px 넘침은 그대로였다. ralph-loop는 반복 실행 훅이다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[agency-agents]] Frontend Developer 페르소나 — 핵심 설계를 바꾸지 않고 추가 줄만 +45% 늘렸다(1회). goals가 없다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[page-agent]] — 페이지 안 자연어 도우미(llm-app, legacy-modernization)라 디자인과 무관하다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[orca]]·[[bifrost]]·[[mastra]]·[[qmd]] — 에이전트 운영, LLM 게이트웨이·앱 프레임워크, 문서 검색 도구다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[gpui]]·[[gpui-ce]] — Rust 데스크톱 UI 프레임워크(goals 없음)이고 웹 빌드가 캔버스 한 장이다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Avoid or be careful

- 디자인 스킬 결과를 렌더링 확인 없이 받지 않는다. 지침에 "No horizontal scroll"이 있어도 넘침이 났고 답장은 "375px에서 봐 주세요"로 넘겼다. 답장에 적힌 "행 36px"도 실측 45px였다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 스킬을 프로젝트 `.claude/skills/`에 두면 Tailwind v4가 스킬 마크다운의 클래스까지 CSS에 넣었다(32.11 → 53.05 kB, [[cautions-low-2]] 372번). `@source not "../.claude";`를 둔다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- shadcn 스킬은 `npx shadcn@latest`를 버전 고정·확인 없이 실행한다([[cautions-medium-2]] 149번). 주입·허용 명령을 버전으로 고치고 `.npmrc`에 `ignore-scripts=true`. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- ui-ux-pro-max `uipro update`는 묻지 않고 `npm install -g`를 돌리고([[cautions-medium-2]] 147번) 함께 깔리는 `design` 스킬은 `~/.claude/.env` 등에서 이미지 API 키를 읽어 외부로 프롬프트를 보낸다(146번). `--skill ui-ux-pro-max`만 프로젝트 범위로 넣는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- hallmark README 설치는 `-g`로 홈 스킬 폴더에 쓰고 `install-hook.mjs --global`은 `~/.claude/settings.json`을 고친다([[cautions-medium]] 118번). 프로젝트 범위 설치와 `CHROME_PATH`를 쓴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[open-design]] 데몬은 에이전트를 `bypassPermissions` 같은 승인 없는 모드로 띄우고([[cautions]] 5번) 새 설치 기본값이 프롬프트·응답 내용까지 보낸다(13번). 첫 실행 배너에서 끄기 전에는 사내 브리프를 넣지 않는다(문서 기준). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[impeccable]] live 모드 Apply는 승인 우회 플래그로 에이전트를 띄우고([[cautions]] 3번) 설치 텔레메트리 질문의 기본 답이 yes다([[cautions-medium]] 104번). `DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1`, `IMPECCABLE_LIVE_COPY_AGENT=chat`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- taste-skill은 사진이 없으면 영어 검색어를 Wikimedia로 보내고 대역 사진·가정 가격을 표시 없이 넣는다([[cautions-low-2]] 364번). 답장의 STAND-IN·`data-assumed` 목록을 확인한다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 이번 디자인 스킬들을 넣은 skills CLI는 사용 기록을 보낸다. `DISABLE_TELEMETRY=1`로 끈다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[storybook]] `init --yes`는 devDependencies 5개를 `"latest"`로 쓰고 스킬을 `npx skills@latest`로 받으며 Playwright 브라우저 586MB를 받는다([[cautions-medium-2]] 176번). 설치 직후 판으로 고정하고, 텔레메트리는 `STORYBOOK_DISABLE_TELEMETRY=1`로 끈다(175번, 설정의 `core.disableTelemetry`는 `boot` 이벤트를 남김). 출시 직후 판의 스킬 출력은 한 번 읽고 쓴다(JSX 프로젝트를 TypeScript로 봄, [[cautions-low-2]] 423번). [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Compared on the same bench

- 조건: 같은 `order-admin`에 "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요", 같은 모델 하위 세션 흉내, 각 1회. taste-skill 세션만 headless Chrome을 허용받았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 코드 줄·시간·토큰·390px 페이지 폭: 스킬 없음 282·287.7초·77,096·573, frontend-design 167·175.8초·66,827·684, vercel 174·191.8초·82,678·681, ui-ux-pro-max 452·428.8초·131,086·681, taste-skill 350·468.8초·128,272·390(캡처로 찾아 고침). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 모양: vercel·ui-ux-pro-max·taste-skill 세션은 스킬 없음과 비슷한 회색 바탕·흰 카드·색 배지에 닿았고, 기능을 줄인 것은 frontend-design 하나였다. impeccable 탐지기는 원본 포함 다섯 벌 모두 0건이었다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 컴포넌트 라이브러리로 다시 짜기: shadcn 스킬 488.6초·+660줄(Base UI) 대 스킬 없음 387.4초·+543줄(`new-york`·Radix), 기준선 네이티브 `<dialog>` +48줄. 모달 동작은 셋 다 같은 headless 시나리오를 통과했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 모션: 스킬 67줄·378.8초·120,326토큰 대 스킬 없음 89줄·377.9초·89,420토큰, 같은 곡선 `cubic-bezier(0.23, 1, 0.32, 1)`. 스킬 없는 쪽 경로에 도구 이름이 있어 영향을 분리하지 못했다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 새 페이지(카페 의뢰): taste-skill 5,979.3초·617,037토큰·게이트 PASS 대 스킬 없음 557.4초·103,171토큰(그 스킬 검사기로 FAIL 46). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 새 화면(반품 요청) 과제, 공통 컴포넌트 4개와 Storybook을 넣은 order-admin: 스킬 없음·Storybook 스킬·Storybook MCP 모두 공통 컴포넌트 4/4 재사용, 날 태그 0, 스토리 6개. 차이는 테스트 경로와 비용(토큰 1.00 / 1.09 / 1.29배, 각 1회). 표는 [[agent-skills-bench]]. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Not covered

- Figma·디자인 핸드오프, Chromatic 같은 시각 리뷰 서비스, MUI·Ant Design 같은 주류 디자인 도구와 Motion·GSAP 같은 모션 라이브러리를 Fieldbook에서 평가하지 않았다(Storybook은 2026-12-04에 작은 저장소에서 1회 실측). 일반 지식·웹 검색으로 보완한다.
- 사람이 본 디자인 품질(사용성 테스트, 디자이너 리뷰)은 없다. 판단은 원문 분석자 채점과 검사기 숫자다. 일반 지식·웹 검색으로 보완한다.
- 에이전트에게 여러 화면을 맡겨 디자인 시스템 준수를 잰 기록(Storybook으로 작은 저장소의 한 화면만 1회), 다크 모드·토큰 파이프라인 검증이 없다. 일반 지식·웹 검색으로 보완한다.
- 한국어 타이포그래피(한글 글꼴 짝, 줄바꿈)는 주의점만 있고 검증된 도구가 없다. 일반 지식·웹 검색으로 보완한다.
