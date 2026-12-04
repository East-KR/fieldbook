---
name: fe-qa
description: FE 화면 검증·QA·E2E·접근성 감사 도구를 고를 때 읽는다. 주류 기본값(컴포넌트 테스트, axe 계열, 시각 회귀 서비스)을 먼저 두고, Fieldbook이 같은 QA 실험대에서 돌린 Playwright 스크립트·브라우저 CLI 스킬·접근성 감사 스킬의 결과와 설치 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-ecc, 2026-12-01-impeccable, 2026-12-01-knowledge-work-plugins, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-pipelock, 2026-12-02-orca-herdr, 2026-12-04-addyosmani-agent-skills, 2026-12-04-anthropic-skills, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-gstack, 2026-12-04-mattpocock-skills, 2026-12-04-nextjs-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-04-agent-browser, 2026-12-04-playwright-cli, 2026-12-04-playwright-skill, 2026-12-04-dev-browser, 2026-12-04-react-doctor, 2026-12-04-skillspector, 2026-12-04-skills-cli]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 핵심은 "에이전트가 화면을 실제로 볼 수 있느냐"이고 어떤 브라우저 도구냐는 부차적이었다: 같은 QA 실험대(문제 5개 = 심은 4 + 원래 1)에서 브라우저 스킬 없이 Playwright 스크립트를 직접 쓴 기준선과 playwright-cli·agent-browser·dev-browser(3회)·playwright-skill이 모두 5/5·오탐 0이었고, 비용은 비슷하거나 기준선이 쌌다(386.6초·103,420토큰). 같은 프롬프트 반복 사이 차이(dev-browser A·B 약 100초·15,000토큰)가 도구 사이 차이만큼 컸다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 그래서 Playwright는 이제 Fieldbook이 써 본 쪽이다: 기준선 세션이 `playwright@1.63.0`으로 직접 스크립트를 써 원인 줄까지 찾았다. 정해진 시나리오 반복 확인은 Playwright 스크립트가 에이전트용 DevTools보다 빠르고 재현하기 쉽다는 판단도 있다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 화면을 못 보면 같은 버그를 놓쳤다: 관리자 화면 다듬기 다섯 세션 중 브라우저 없는 넷이 같은 390px 넘침을 냈고 headless Chrome을 허용받은 세션만 고쳤다. 코드만 읽는 리뷰·정적 도구도 렌더링 버그를 놓쳤다(web-design-guidelines 리뷰 네 벌, impeccable 탐지기, react-doctor는 QA 실험대 0/5)(1회씩). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 실행 중인 앱을 보며 고치는 방식이 한 단계 더 있다: Next.js 앱의 `next-dev-loop`는 dev 서버의 `/_next/mcp`(오류·로그·라우트)와 headless 브라우저를 교차해 "재현 → 수정 → 같은 화면에서 확인"하게 했고, 스킬 없는 세션은 버그는 다 고쳤지만 하이드레이션 해결을 브라우저로 확인하지 못했다(1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 접근성은 axe만으로 부족했다: axe-core 위반 0건인 화면에서 addyosmani `/accessibility-engineering`이 흐름 문제 4건을, knowledge-work-plugins accessibility-review가 axe가 못 잡은 키보드·색 문제를 더 찾았다(각 1회). 원래 있던 "취소 뒤 포커스" 문제도 브라우저 QA 세션들이 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 가장 큰 주의점은 브라우저 도구의 기본값이다: dev-browser `--connect`는 로그인된 Chrome에 붙을 수 있고, agent-browser는 로컬 스트림 포트로 쿠키를 내주며 상태 파일이 평문이고, chrome-devtools-mcp는 트레이스 URL을 CrUX로 보낸다. 브라우저 CLI 셋이 모두 전역 설치를 안내한다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Fieldbook 실험은 모두 직접 만든 작은 예제 화면에서 같은 모델 하위 세션 흉내로 돌린 것이고, 대부분 1회다(dev-browser만 같은 조건 2회). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- Playwright Test(E2E 러너) — 여러 브라우저·너비, trace, 스크린샷 비교(`toHaveScreenshot`)를 한 러너로 한다. 정해진 시나리오를 CI에서 반복할 때의 기본값이고 Cypress가 흔한 대안이다. Fieldbook은 Playwright 라이브러리 스크립트를 QA 실험대 기준선으로 썼지만 러너·trace·스크린샷 비교는 재지 않았다. [일반 지식 | as-of: 2026-12-04]
- Playwright의 에이전트용 도구 — Test Agents(planner·generator·healer, `npx playwright init-agents`)와 Playwright MCP. 어느 쪽을 권하는지는 공식 문서로 확인한다. playwright-cli는 아래 Fieldbook 결과에 있다. (Test Agents·MCP를 QA 과제로는 Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 컴포넌트 테스트 — Vitest + Testing Library(또는 Vitest 브라우저 모드), Storybook 상호작용 테스트. 상태·포커스·빈 데이터 같은 단위 동작을 빠르게 고정한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 접근성 자동 검사 — axe-core를 E2E 안에 넣기(@axe-core/playwright 등), Lighthouse 접근성 점검, eslint-plugin-jsx-a11y. 자동 검사가 못 보는 키보드·스크린리더 흐름은 수동 확인이나 아래 감사 스킬로 채운다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 시각 회귀 — Playwright 스크린샷 비교나 Chromatic·Percy·Argos 같은 서비스. 아카이브된 도구(맹검 평가에서 Lost Pixel이 2026-04 아카이브로 확인됨)는 고르지 않는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 에이전트에게 브라우저 DevTools 주기 — [[chrome-devtools-mcp]]로 콘솔·네트워크·성능을 에이전트가 직접 읽게 한다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 에이전트에게 화면을 직접 써 보게 하는 QA의 기본 → Playwright 라이브러리 스크립트(브라우저 스킬 없음, 프로젝트에 `playwright` 고정 설치): QA 실험대 기준선이 5/5를 원인 줄까지, 오탐 0, 정답 밖 6건을 냈고 비용이 가장 낮은 편이었다(386.6초·26회·103,420토큰). 아래 브라우저 스킬들은 이 숫자와 견준다. install_risk는 프로젝트 설치로 끝남(노드 없음), 근거 one-run(1회). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 단계별로 눌러 보고 명령마다 Playwright 코드를 남기고 싶을 때 → [[playwright-cli]]: 기준선과 같은 5/5·오탐 0(401.7초·43회·106,670토큰). MCP 대비 토큰 이점은 도구 정의 4,589토큰 정도로 좁았다. 프로젝트에 `--ignore-scripts -D`로 깔면 스킬이 `npx --no-install`로 간다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 탐색형 QA 보고(재현 영상·단계별 스크린숏·axe)를 원할 때 → [[agent-browser]] 스텁 + `skills get dogfood`: 5/5, 정답 밖 5건 모두 실제, 오탐 0(334.2초·44회·112,383토큰). 프로젝트에 `npm install --ignore-scripts agent-browser@0.45.0`으로 고정하고, 로그인 화면에 쓰기 전에 상태 파일 암호화·`stream disable`을 건다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 짧은 Puppeteer 스크립트로 이름 붙인 탭을 이어 쓰고 싶을 때 → [[dev-browser]]: 같은 조건 2회 모두 5/5·오탐 0(204.7초·87,882토큰, 305.6초·102,836토큰), 소스를 막은 1회는 5/5지만 원인 줄 0. 기본이 headed이고 `--connect`가 로그인된 Chrome에 붙을 수 있어 래퍼로 `--headless` 강제·붙기 차단을 둔다. install_risk medium, 근거 repeated(같은 조건 2회). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 프로젝트에 Playwright를 넣지 않고 재현 스크립트를 남기고 싶을 때 → [[playwright-skill]]: 5/5·오탐 0·정답 밖 6건이 기준선과 같았고 시간 +11%·토큰 +9%(429.2초·112,572토큰). 기본이 보이는 창·OS 임시 폴더라 지침에 headless와 산출물 폴더(`.cjs`)를 적고, setup이 사용자 캐시에 브라우저 552M를 받는다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 에이전트가 FE 버그 원인을 직접 짚게 할 때 → [[chrome-devtools-mcp]]: 심은 404·500·TypeError를 응답 본문과 스택으로 인과까지 찾았지만 요청별 소요 시간이 없어 2.2초 API와 450ms 루프는 놓쳤다. 비용 설치 709ms·기본 도구 33개 정의, install_risk high, 근거 one-run(1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- "브라우저로 확인해 줘" 한 줄 QA → [[anthropic-skills]] webapp-testing: 증상 설명 없이 심은 취소 버그를 재현 단계·원인 줄·고칠 법까지 찾았다. 비용 137.7초(재설치 33.7초 포함), install_risk high(example-skills 통째일 때, 이 스킬만 넣으면 낮음), 근거 one-run(1회). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 머지 전 QA를 재현·수정·재확인까지 맡기고 시간 여유가 있을 때만 → [[gstack]] `/qa`: 심은 버그 2개를 원인 줄까지 찾아 기준선과 같은 코드로 고쳤다. 비용 첫 답 652.1초·189,778토큰 + 수정 202.3초, setup 2.2GB, install_risk high, 근거 one-run(1회). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- Next.js 16.3+ Turbopack 앱에서 실행 중인 앱을 보며 고칠 때 → [[nextjs-skills]] `next-dev-loop`: 세션은 `/_next/mcp`의 `tools/list`·`get_compilation_issues`·`get_routes`를 부른 뒤 agent-browser로 목록을 열어 세 증상(콘솔 하이드레이션 오류, 상세 404, 취소 실패)을 그 자리에서 재현했고, 고친 뒤 같은 순서로 콘솔 오류 없음·상세 10개·취소 POST 200·없는 주문 404를 확인하고 브라우저 세션을 닫았다. 스킬 없는 세션도 `AGENTS.md`를 따라 `/_next/mcp`를 찾았지만 브라우저가 없어 `get_errors`가 "No browser sessions connected"였고 하이드레이션은 서버 HTML로만 확인했다. 비용 140.4초 대 233.0초(1회, Next.js 팀 자체 평가는 비용 +101%), install_risk medium, 근거 one-run. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- axe가 못 보는 접근성 흐름 감사 → [[addyosmani-agent-skills]] `/accessibility-engineering`: 취소 뒤 포커스, 뒤집힌 기간 무안내, 건수 미알림, 모달 설명 미연결을 WCAG 기준과 함께 찾았고 headless로 모두 맞았다. 비용 187.3초, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 정적 HTML 접근성 감사를 커넥터 없이 → [[knowledge-work-plugins]] accessibility-review: axe-core 위반 4종을 모두 포함해 13건을 냈고 `div` 행 키보드·색으로만 구분·`outline: none`을 더 찾았다. 표의 2.5.5(AAA)를 AA로 둔 오류는 고쳐 쓴다. 비용 212.6초·69,672토큰, install_risk medium, 근거 one-run(1회, 근거 하나). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 느린 네트워크의 레이아웃 밀림과 최악 데이터 시험 → [[emilkowalski-skills]] `fix-layout-shift`·`break-ui`: CLS 0.0929 → 0, 요약 API `{}`의 흰 화면을 찾았다. 고치는 모드는 묻지 않고 배치를 바꾸니 `audit only`로 부른다. 비용 899.9초·338.8초, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- PR 전 UI 세부 리뷰(포커스·대비·즉시 취소) → [[vercel-agent-skills]] web-design-guidelines: 지적은 headless 측정과 맞았지만 넘침은 놓쳤으니 리뷰 뒤 너비별 확인을 붙인다. 비용 214.1초·89,878토큰, install_risk high(9개 통째일 때), 근거 one-run(1회). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 랜딩 페이지의 대비·넘침·'AI 티' 규칙 검사를 CI에 넣을 때만 → [[impeccable]] 탐지기: 정적 0.27초·렌더링 5.0초로 빠르지만 관리자 표 화면에서는 다섯 벌 모두 0건이었다. 앱 화면 QA로는 쓰지 않는다. install_risk medium, 근거 repeated. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 레거시 이전의 너비별 기록·픽셀 비교 → [[craft-anything]]: QA보다 이관 쪽 도구다. guides/legacy-modernization.md를 본다. install_risk high, 근거 one-run. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

### 이 목표엔 필요 없는 것

- [[react-doctor]] — React 정적 분석 CLI다(code-review, framework-skills). QA 실험대의 문제 5개를 모두 놓쳤고(0/5, 약 1초) 390px 넘침도 0/2였다. 정적 패턴 거름망으로만 쓰고 화면 QA를 대신하게 하지 않는다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[skillspector]] — 스킬 폴더 보안 스캐너(agent-safety)다. 화면을 보지 않는다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- [[ecc]] — 개발 절차(dev-workflow) 묶음이다. `browser-qa` 스킬은 파일만 읽었고 돌린 적이 없으며, 프로필 설치는 `~/.claude`에 파일 435개 이상을 쓴다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[page-agent]] — 페이지 안에서 스스로 LLM을 부르는 도우미(llm-app, legacy-modernization)라 E2E로는 느리고 비싸다(8칸 폼 70초, 단계당 prompt 4천~1만 토큰). 확정 시나리오는 Playwright 쪽이라고 원문이 판단했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[superpowers]] — 개발 절차 스킬이다. 디버깅 비교에서 심은 버그는 스킬 없는 세션도 찾았고(53.0초 대 135.7초) 화면 테스트에 vitest·jsdom이 붙었다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[taste-skill]] — 회사·가게 소개 페이지를 새로 짓는 디자인 스킬이다. 검사기가 관리자 화면을 랜딩으로 읽어 FAIL 26을 냈고, 넘침을 고친 것은 브라우저를 허용받은 조건 덕이었다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[mattpocock-skills]]·[[claude-plugins-official]] ralph-loop — 개발 절차 스킬과 같은 프롬프트를 반복시키는 Stop 훅(기본 무제한)이다. 화면 QA 도구가 아니다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[orca]]·[[openagents]] — 여러 에이전트 운영(agent-ops) 도구이고 문서상 에이전트를 승인 우회 모드로 띄운다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[agentshield]]·[[pipelock]] — 에이전트 설정 정적 검사와 바깥 길목 검문소(agent-safety)다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Avoid or be careful

- [[dev-browser]] `--connect`를 값 없이 쓰면 127.0.0.1:9222~9229에서 원격 디버깅이 열린 Chrome에 붙고 MCP에서는 모델이 `connect`를 고를 수 있다([[cautions]] 26번). 기본 headed(324번), README의 홈 허용 목록 안내(155번)와 `install-skill`의 홈 세 곳 쓰기(156번)도 피한다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- [[agent-browser]]는 데몬마다 127.0.0.1 스트림 포트를 열어 `Origin`만 맞춘 로컬 프로그램에 쿠키·`evaluate`를 내주고([[cautions-medium]] 150번), `--restore`·`state save` 상태는 평문, 보관함 키는 같은 폴더에 있다(145번). `agent-browser stream disable`, `AGENT_BROWSER_ENCRYPTION_KEY`, `AGENT_BROWSER_NO_VERSION_CHECK=1`([[cautions-low]] 305번). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[playwright-cli]] README·스킬은 `npm install -g @playwright/cli@latest`를 안내하고([[cautions-medium]] 151번), `attach --extension=chrome`은 로그인된 브라우저에 붙으며(152번), `kill-all`은 다른 에이전트의 Playwright MCP 서버까지 끈다([[cautions-low]] 319번). 프로젝트 설치와 `close-all`을 쓴다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[playwright-skill]] `npm run setup`은 사용자 캐시에 브라우저 552M를 받고([[cautions-medium]] 153번), 앞머리 `allowed-tools`가 node·npm을 미리 허용한다(154번). 기본이 보이는 창이다([[cautions-low]] 321번). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- [[chrome-devtools-mcp]]는 트레이스 URL을 CrUX API로 보내고([[cautions]] 20번) 사용 통계가 켜져 있으며([[cautions-medium]] 95번) `evaluate_script`가 임의 JS를 돈다([[cautions]] 2번). 버전을 고정하고 `--headless --isolated --no-usage-statistics --no-performance-crux`, 사내 화면엔 `--no-javascript-evaluation`·`--allowedUrlPattern`을 준다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 다른 스킬이 권하는 설정을 그대로 베끼지 않는다: addyosmani `browser-testing-with-devtools`의 MCP 설정은 `@latest`에 위 플래그가 없고([[cautions-medium]] 132번), `audit-a11y.sh`는 `npx --yes`로 axe CLI·pa11y를 받고 chromedriver `latest`를 끌어온다(131번). axe-core는 Playwright 페이지에 주입한다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[gstack]] `./setup`은 묻지 않고 `~/.claude/settings.json`에 훅 3개를 넣고([[cautions-medium]] 128번) Homebrew가 있으면 `brew install coreutils`를 돌리며(129번, 안내 한 줄은 찍음), `codex_reviews`가 기본 켜짐이다([[cautions]] 22번). 가짜 HOME, `GSTACK_SKIP_COREUTILS=1`, `gstack-config set codex_reviews disabled`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[anthropic-skills]] example-skills를 통째로 깔면 web-artifacts-builder가 `npm install -g pnpm`을 돈다([[cautions-medium]] 130번). webapp-testing만 넣고, 서버 명령에 `cd … &&`를 넣으면 vite가 포트를 잡고 남는다([[cautions-low]] 284번). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[vercel-agent-skills]] 9개를 통째로 깔면 `vercel-cli-with-tokens`가 토큰 값을 대화 기록에 남긴다([[cautions]] 25번). `--skill web-design-guidelines`만 넣는다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[nextjs-skills]] `next-dev-loop`는 `npm i -g agent-browser@latest`로 이어지고([[cautions-medium]] 142번) `/_next/mcp`는 인증 없이 Origin만 검사한다(144번). agent-browser를 미리 프로젝트에 깔고 경로를 알려 주며, dev 서버는 127.0.0.1에 묶는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[emilkowalski-skills]] `fix-layout-shift`는 묻지 않고 배치를 바꾸고([[cautions-low]] 300번) 로그인 모드의 `auth.json`에 쿠키가 평문으로 남는다([[cautions-medium]] 140번). 모션 변경은 클릭 직후 값을 읽는 E2E를 깨뜨렸으니(302번) E2E는 상태가 바뀔 때까지 기다리게 한다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 리뷰·탐지기의 "문제 없음"을 렌더링 확인으로 읽지 않는다. 지침에 "No horizontal scroll"이 있던 ui-ux-pro-max 세션도 넘침을 냈고 "375px에서 봐 주세요"로 넘겼다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- QA 스킬을 에이전트에게 찾아 깔게 하면 인기순으로 고를 수 있다: [[skills-cli]] 스킬 찾기 A/B에서 find-skills 세션은 설치 수 1위 [[anthropic-skills]] `webapp-testing`(Python Playwright 필요)을, CLI만 안내한 세션은 npm만으로 준비되는 [[playwright-cli]]를 골랐다. JS 프로젝트에는 후자가 바로 준비됐다(각 1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Compared on the same bench

- 넷째 묶음 QA 실험대(`work/_skills-bench/qa-bench/`, 공통 요청 "실제 브라우저로 열어 사용자처럼 써 보고 … 문제를 찾아 보고", 문제 5개 = 심은 4 + 원래 1): 기준선(Playwright 스크립트) 5/5·386.6초·103,420토큰, playwright-cli 5/5·401.7초·106,670, agent-browser 5/5·334.2초·112,383, playwright-skill 5/5·429.2초·112,572, dev-browser A 5/5·204.7초·87,882, B 5/5·305.6초·102,836, C(소스 금지) 5/5·원인 줄 0, react-doctor(정적) 0/5. 오탐은 모두 0. 표는 [[agent-skills-by-tool]]의 QA bench. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 정답 밖 공통 발견: 금액 칸 오른쪽 정렬이 안 되는 문제(`styles.css:12`)를 dev-browser 세 세션이 모두 짚었고 기준선 답에는 없었다. 390px 모달 바깥 폭 400px과 테두리 대비 1.65:1은 기준선도 찾았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 실험대: React 19 + Vite 주문 관리 예제 `order-admin`, 같은 과제 문장, 같은 모델 하위 세션 흉내, headless 확인 `behave.py`, 과제당 1회. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 버그 찾기(버그가 서로 달라 시간은 참고값): webapp-testing 137.7초(증상 설명 없이), gstack `/qa` 첫 답 652.1초 + 수정 202.3초(증상 설명 없이 2개), superpowers 디버깅 135.7초 대 스킬 없음 53.0초(둘 다 찾음), mattpocock `diagnosing-bugs` 68.4초(신고된 시간대 버그, 회귀 테스트 0/4 → 4/4). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 접근성: 같은 기준선 코드에 axe-core 4.13.0은 위반 0건, addyosmani `/accessibility-engineering`은 고칠 것 4건과 가벼운 것 4건(headless로 모두 맞음), ponytail `/ponytail-review`는 포커스 1건을 냈다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 390px 넘침: 브라우저 없는 넷(스킬 없음 573px, frontend-design 684, vercel 681, ui-ux-pro-max 681)이 같은 `.sr-only` 넘침을 냈고 taste-skill 세션만 390으로 고쳤다. 원인은 스크롤 상자에 `position: relative`가 없는 것이었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 코드만 읽는 리뷰가 잡은 경우도 있다: claude-plugins-official review-pr은 모달 diff에서 "408px보다 좁으면 모달 10px 넘침"과 취소 뒤 포커스 문제를 브라우저 없이 찾았고 headless로 둘 다 맞았다(701.2초, 1회). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Not covered

- Playwright Test 러너·Test Agents·Playwright MCP를 실제 QA 과제로 돌린 기록, Cypress, Storybook, 시각 회귀 서비스는 Fieldbook에서 평가하지 않았다(Playwright 라이브러리 스크립트와 playwright-cli만 QA 실험대에서 돌림). 일반 지식·웹 검색으로 보완한다.
- 로그인이 필요한 실제 업무 화면, 큰 앱, CI에서 반복한 측정이 없다. 모든 결과가 작은 예제에서 1회다. 일반 지식·웹 검색으로 보완한다.
- 스크린리더(VoiceOver·NVDA) 수동 확인, 모바일 실기기, 브라우저 엔진별 차이는 다루지 않았다. 일반 지식·웹 검색으로 보완한다.
- 성능 측정(Lighthouse, 현장 Web Vitals)은 chrome-devtools-mcp 트레이스 몇 번뿐이고, 테스트 데이터·목 서버, 불안정한 테스트 관리는 다루지 않는다. 일반 지식·웹 검색으로 보완한다.
