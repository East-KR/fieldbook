---
name: axe-core
description: axe-core(dequelabs/axe-core)와 @axe-core/playwright. 브라우저 안에서 도는 웹 접근성 규칙 엔진(규칙 105개, WCAG 2.0~2.2 A/AA·best-practice·AAA·experimental 태그)으로, E2E·CI에 넣어 WCAG 위반을 자동으로 찾는다. 규칙·태그별 기본값(target-size 꺼짐, best-practice는 태그 없을 때만), Fieldbook 주문 조회 결과물 61벌(서로 다른 코드 29벌)에 돌린 결과, 사람·에이전트가 찾은 접근성 문제 15가지와의 대조("axe 0건 ≠ 접근성 통과"), 외부 전송 0건, @axe-core/cli의 chromedriver 설치, Axe MCP Server·axe DevTools(계정 필요)를 볼 때 읽는다.
aliases: ["axe", "axe-core", "액스", "dequelabs/axe-core", "@axe-core/playwright", "AxeBuilder", "axe.run", "axe-core-npm", "@axe-core/cli", "axe CLI", "Deque axe", "Axe MCP Server", "axe DevTools", "접근성 자동 검사"]
metadata:
  type: tool
  repo: dequelabs/axe-core
  homepage: https://www.deque.com/axe/
  license: MPL-2.0
  tags: [FE, 접근성, E2E 테스트, 테스트, CI]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-axe-core, 2026-12-04-lighthouse-ci]
  goals: [fe-qa]
  use_when: "E2E·CI에서 상태(처음 화면·모달·오류·좁은 폭)마다 부르는 접근성 바닥 검사로 쓸 때. 글자 대비·이름 없음·ARIA 오용·빈 표 머리글 같은 규칙 위반을 0.2초 남짓에 찾고, 실험대에서 낸 위반은 실측과 맞춰 본 것 모두 실제 문제였으며(오탐 0) 검사 중 외부 요청은 0건이었다."
  avoid_when: "'0건'을 접근성 통과나 개선 지표로 읽을 때. 주문 조회 결과물 29벌 중 26벌이 WCAG 태그로 0건이었지만 그중 25벌에 취소 뒤 포커스 body·390px 넘침·같은 이름 버튼 중 하나 이상이 있었고, 포커스·알림을 고친 화면과 안 고친 화면의 숫자가 같았다. @axe-core/cli는 설치 때 chromedriver를 받으니 Playwright 통합을 쓴다."
  install_risk: low
  cost: "npm 5개 패키지 2초·node_modules 35MB(Playwright 포함, axe-core 3.3MB), 분석 1회 0.18~0.27초, 7곳×27상태×태그 5벌 135회 40.1초, 코퍼스 61벌 빌드 24.0초 + 검사 171.0초"
  evidence: repeated
---

## Current picture

- Deque의 오픈소스 웹 접근성 규칙 엔진이다. 페이지에 `axe.min.js`를 넣고 `axe.run()`을 부르면 규칙마다 violations·passes·incomplete·inapplicable로 돌려준다. 테스트 도구용 래퍼는 axe-core-npm 저장소(@axe-core/playwright, puppeteer, webdriverjs, cli 등)에 있다. 둘 다 MPL-2.0, axe-core 별 7,968, axe-core-npm 별 743(2026-12-04), npm 4.14.1. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 규칙 105개: WCAG 2.0 A·AA 60, 2.1 A·AA 3, 2.2 A·AA 1(`target-size`, 기본 꺼짐), best-practice 27, AAA 3(꺼짐), experimental 6, deprecated 5. 규칙에 붙은 WCAG 성공 기준 태그는 29종이다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- README 주장: "on average 57% of WCAG issues automatically", 확신 없는 요소는 incomplete로 사람 확인, "It returns zero false positives (bugs notwithstanding)". [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- Fieldbook 주문 조회 결과물 61벌(소스 해시로 서로 다른 코드 29벌)에 @axe-core/playwright를 돌리니 WCAG 2.0~2.2 A/AA 태그로 모든 상태에서 0건이 26/29벌이었다. 그 26벌 중 24벌은 취소 뒤 포커스 `BODY`, 23벌은 행 버튼 이름이 모두 "취소", 3벌은 390px 넘침이었고 셋 다 없는 것은 1벌뿐이었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 앞선 글에서 사람·에이전트가 찾은 접근성 문제 15가지 중 WCAG 태그로 잡은 것은 2가지(글자 대비 둘), 태그 없이 4가지(+빈 표 머리글, 랜드마크·h1)였다. 실측과 맞춰 본 위반 중 틀린 것은 없었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- "0건"이 태그 설정에 크게 흔들린다: 같은 29벌이 WCAG 태그로는 26벌, 태그 없이(best-practice 포함)는 3벌이 0건이었다. Playwright 문서 예시 태그(`wcag2a, wcag2aa, wcag21a, wcag21aa`)는 best-practice와 WCAG 2.2 규칙을 뺀다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 설치 스크립트 없음, 검사 중 외부 요청 0건, 텔레메트리 없음. 주의점은 @axe-core/cli가 설치 때 chromedriver를 받는 것과, 유료 Axe MCP Server·axe DevTools가 계정을 요구한다는 것이다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Cross-check with known issues, Tag sensitivity, Corpus run, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) E2E·CI의 접근성 바닥 검사로 쓴다: 실험대 7곳·27상태·태그 5벌 135회 분석에서 낸 WCAG·best-practice 위반(`color-contrast` 3.31:1·2.84:1, `empty-table-header`, `landmark-one-main`·`page-has-heading-one`·`region`)을 실측과 맞춰 보니 모두 실제 문제였고 오탐이 없었다(AAA 노드와 코퍼스의 `label-content-name-mismatch`는 하나씩 확인하지 않음). 분석 1회 0.18~0.27초. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (판정) "axe 0건"을 접근성 통과로 읽지 않는다: 같은 화면에서 사람·에이전트가 찾은 문제 15가지 중 WCAG 태그로 2가지만 잡았고, 취소 뒤 포커스(2.4.3), 오류·건수 알림(3.3.1, 4.1.3), 390px 넘침(1.4.10), 입력 테두리 대비(1.4.11), 같은 이름 버튼, 키보드로 못 가는 `div` 행(2.1.1), `outline: none`(2.4.7)은 모든 태그에서 못 잡았다(29벌로 반복). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (판정) 개선 측정 지표로 쓰지 않는다: 포커스를 행으로 옮기고 `aria-live`·`role="alert"`를 넣은 [[addyosmani-agent-skills]] 결과와 넣지 않은 기준선이 모든 상태에서 같은 axe 결과였다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (판정) 흐름 문제는 감사 스킬·브라우저 QA와 짝으로 둔다: axe 0건 화면에서 [[addyosmani-agent-skills]] `/accessibility-engineering`이 4건, [[knowledge-work-plugins]] accessibility-review가 키보드·색 문제를 더 찾았고, 브라우저 QA 세션들([[playwright-cli]] 기준선, [[agent-browser]], [[playwright-skill]], [[dev-browser]])이 취소 뒤 포커스를 찾았다. 반대로 [[vercel-agent-skills]] 리뷰가 코드로 계산한 칩 숫자 대비 3.31:1은 axe가 분석 한 번에 같은 숫자로 짚었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (판정) 태그는 `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa` + `best-practice`로 정하고 결과와 함께 기록한다: best-practice를 빼면 빈 머리글(23/29벌)을 놓치고, AAA·experimental을 켜면 `color-contrast-enhanced`가 화면당 수십 노드 쌓였지만 새 문제는 없었다(1회 설정 비교). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (판정) install_risk low: axe-core·@axe-core/playwright는 배포 패키지에 설치 스크립트가 없고 검사 중 외부 요청이 0건이었다. 단 @axe-core/cli는 chromedriver 설치 스크립트와 README의 전역 설치 안내가 있어 medium으로 본다(addyosmani 원문의 [[cautions-medium-2]] 131번과 같은 경로, 4.14.1은 `chromedriver: ~154.0.0`으로 고정됨). Axe MCP Server는 Axe 계정이 필요하다(문서 기준, [[cautions-low-2]] 359번). [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## What it is

- `axe.min.js` 하나를 페이지(모든 iframe)에 넣고 `axe.run(context, options)`을 부른다. 결과는 violations, passes, incomplete(사람 확인 필요), inapplicable. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 규칙 정의는 `lib/rules/*.json` 105개, 목록 문서는 `doc/rule-descriptions.md`. 묶음별: WCAG 2.0 A·AA 60, 2.1 A·AA 3(`autocomplete-valid`, `avoid-inline-spacing`, `label-content-name-mismatch`), 2.2 A·AA 1(`target-size`), best-practice 27, AAA 3(`color-contrast-enhanced`, `identical-links-same-purpose`, `meta-refresh-no-exceptions`), experimental 6(`css-orientation-lock`, `focus-order-semantics`, `hidden-content`, `p-as-heading`, `table-fake-caption`, `td-has-header`), deprecated 5. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 다른 기준 태그도 붙어 있다: EN-301-549 69개, RGAAv4 67개, TTv5 38개, ACT 26개, section508 22개. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- `enabled: false` 규칙 9개: `target-size`, AAA 3개, deprecated 5개 전부(`aria-roledescription`, `audio-caption`, `duplicate-id`, `duplicate-id-active`, `landmark-complementary-is-top-level`). 기본 제외 태그는 `experimental`, `deprecated`(`lib/core/base/audit.js`의 `tagExclude`). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- `runOnly`의 태그 매칭(`lib/core/utils/rule-should-run.js`)은 태그가 맞으면 `enabled: false` 규칙도 돌린다. 그래서 `wcag22aa` 태그를 주면 `target-size`가 돈다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- @axe-core/playwright `AxeBuilder`: `withTags`, `withRules`, `disableRules`, `include`, `exclude`, `options`, `setLegacyMode`. 기본은 프레임마다 `axe.runPartial()`을 돌리고 같은 컨텍스트의 빈 페이지에서 `axe.finishRun()`으로 합친다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- @axe-core/playwright는 axe-core의 major.minor를 따르는 버전이라 SemVer가 아니라고 README가 밝힌다(4.14.x는 axe-core 4.14.x). 의존성 `axe-core: ~4.14.1`, 피어 `playwright-core >= 1.0.0`. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 유료·계정 제품: README가 소개하는 Axe MCP Server는 공식 문서상 "you need an Axe account", `AXE_API_KEY` 또는 OAuth, 무료 등급 "unlimited analyze scans with the standard axe-core ruleset", 유료가 Advanced Rules·Intelligent Guided Tests·`remediate` 추가(문서 기준, 실행 안 함). 공개 npm에 `@axe-devtools/cli`·`@axe-devtools/playwright`는 404였다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 레포에는 기여자용 `AGENTS.md`(8.5KB)와 그것을 가리키는 `CLAUDE.md`가 있다. 기본 브랜치 develop, 커밋 b1f3ffc(2026-12-02), 클론 57MB. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## How to run

- 설치(프로젝트, 가짜 HOME): `npm install --ignore-scripts --no-audit --no-fund @axe-core/playwright@4.14.1 playwright@1.63.0 axe-core@4.14.1` → `added 5 packages in 2s`, node_modules 35MB. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 실행 예: `await new AxeBuilder({ page }).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']).analyze()`. 페이지는 `browser.newContext()` → `context.newPage()`로 만든다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- `browser.newPage()`로 만든 페이지를 넘기면 `Error: Please use browser.newContext()`로 실패한다(finishRun이 같은 컨텍스트에 빈 페이지를 연다). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- npm `playwright@1.63.0`은 Chromium 1255(159.0.8154.6)를, Python `playwright==1.63.0`은 1243(153.0.8010.12)을 찾는다. 캐시의 1243 headless shell을 `chromium.launch({ executablePath })`로 줘서 새로 받지 않고 돌렸다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 스크립트: `work/axe-core/runner/run.mjs`(7곳×상태×태그 5벌 + 포커스·이름·대비·폭 probe), `corpus.mjs`(코퍼스 61벌), `detail.mjs`(실패 노드), `helpurl.mjs`(요청 기록), `scripts/corpus_build.sh`, `scripts/summarize.py`, `scripts/corpus_sum.py`. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Observed results

- 대상 7곳: 공통 base, 기준선(task1+2), 디자인 과제 plain·fd(`design-baseline/49-plain.diff`, `44-fd.diff`를 base에 적용), QA 실험대 `qa-bench/app`, addyosmani 스킬 결과 app-b(addyb, 포커스·알림 고친 쪽), knowledge-work-plugins 합성 회원 검색 화면(kwp). 상태: 처음, 뒤집힌 기간, 모달(1280·390px), 취소 직후, 390px. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 주문 조회 화면 여섯 곳은 WCAG 태그(wcag21, wcag22)로 모든 상태 0건, 예외는 plain의 `color-contrast`(1). 태그 없이는 빈 머리글이 있는 앱에서 `empty-table-header`(1, minor). `target-size`는 모두 통과. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- plain의 위반: `<span class="chip-count">10</span>` 흰 글자 / `#5a8ce6` 배경 3.31:1, 12px, 4.5:1 필요. [[vercel-agent-skills]] 원문에서 web-design-guidelines 리뷰가 "3.32:1"로 짚고 headless로 3.31로 잰 것과 같다. [source: 2026-12-04-axe-core | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- kwp: 태그 없이 `color-contrast`(3, `#999` 금액 2.84:1), `landmark-one-main`, `page-has-heading-one`, `region`. WCAG 태그만이면 `color-contrast`(3)만. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 기준선과 addyb의 axe 결과는 모든 상태에서 같았다(default `empty-table-header(1)`, WCAG 0). 실측은 취소 뒤 포커스 `BODY` 대 `TR`, 뒤집힌 기간 안내 0개 대 `role="alert"` 1개·`aria-invalid` 2개, 건수 `aria-live` 없음 대 `polite`. 뒤집힌 기간에서 기준선에만 incomplete `th-has-data-cells`(1, 빈 표)가 있었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 평가된 규칙 수(base 화면): wcag21 63, 태그 없음 91, wcag22+bp 92, all(AAA·experimental 포함) 102. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- incomplete는 색 대비 보류(정렬 화살표 ▼·등급 점 ● 같은 기호 글자 "non-text characters", 390px fd 화면에서 "partially obscured" 20노드)와 빈 표의 `th-has-data-cells`뿐이었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 네이티브 `<dialog>` 모달 안에서 Tab 8번 중 3번은 `BODY`(브라우저 UI 자리)였고 뒤 페이지 요소로는 가지 않았다. axe에는 이것을 보는 규칙이 없다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Cross-check with known issues

- 대조한 15가지와 axe: 취소 뒤 포커스 body(2.4.3) 못 잡음, 행 버튼 이름 모두 "취소" 못 잡음(`button-name`은 이름 존재만 봄), 빈 `<th>` 태그 없이·best-practice로만 `empty-table-header`, 입력 테두리 대비 1.52:1(회색 바탕)·1.65:1(흰 바탕)(1.4.11) 못 잡음, 390px 페이지 넘침 qa 784·plain 573·fd 684px(1.4.10) 못 잡음, 390px 모달 오른쪽 끝 400(1.4.10) 못 잡음, 뒤집힌 기간 무안내(3.3.1) 못 잡음, 건수 변화 미알림(4.1.3) 못 잡음, 모달 `aria-describedby` 없음 못 잡음. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- kwp 쪽: `div` 행 Tab 가능 0/3(2.1.1) 못 잡음, `outline: none`(2.4.7) 못 잡음, 색으로만 등급(1.4.1) 못 잡음(●는 incomplete만), 회색 글자 2.84:1 잡음, main·h1 없음 태그 없이만 잡음. 칩 숫자 3.31:1 잡음. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 합계: 15가지 중 WCAG 태그 2, 태그 없이 4. README의 57%는 문제 건수 기준 평균이고 이 표는 이미 알려진 문제만 센 것이라 바로 견주지 않는다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 못 잡은 11가지 중 4가지(포커스, 페이지 넘침, 이름 중복, 테두리 대비)는 Playwright probe(`document.activeElement`, `scrollWidth`, 접근 이름 중복 수, 대비 계산)로 기계 확인이 됐다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Tag sensitivity

- Playwright 문서 예시 `.withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])`는 best-practice(`empty-table-header`, `region`, `landmark-one-main`, `page-has-heading-one`, `aria-dialog-name` 등)와 WCAG 2.2(`target-size`)를 빼고 돈다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- QA 실험대 기준선 세션은 `axe.run(document, { resultTypes: [...] })`로 태그 없이 돌려 `empty-table-header`를 찾았다. 같은 화면이 WCAG 태그로는 0건이다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- AAA·experimental을 켜면 `color-contrast-enhanced`가 fd 27노드, plain 취소 뒤 33노드, base 6노드였고 experimental `td-has-header`가 빈 머리글 열을 다시 짚었다. 새로 드러난 문제는 없었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Corpus run

- 대상: [[react-doctor]] 원문이 모은 코퍼스 86벌 중 React + Vite로 base 의존성만으로 빌드되는 61벌(Next.js·Vue·Angular·shadcn·TanStack Table 제외). 소스만 복사, base `node_modules` 심볼릭 링크, `vite build --base ./`(24.0초), 정적 서버 하나(127.0.0.1:5248), 검사 171.0초. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 소스 해시(테스트 제외)로 묶으면 서로 다른 코드 29벌(base 복사본 14벌, QA 실험대 복사본 6벌 등). 같은 해시끼리 결과가 모두 같았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 29벌 결과: WCAG 태그로 모든 상태 0건 26, 태그 없이 처음 화면 0건 3, 취소 뒤 포커스 `BODY` 26·`DIV` 2·`TR` 1, 390px 넘침 6(그중 WCAG 0건 3), 행 버튼 이름 모두 같음 24, 빈 `<th>` 23, 모달 12개 중 `aria-describedby` 2, live 영역 없음 23. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- WCAG 0건 26벌 중 취소 뒤 포커스 body·390px 넘침·같은 이름 버튼이 모두 없는 것은 [[taste-skill]] 관리자 화면 1벌이었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 위반이 나온 3벌: 상태 칩 대비(2벌), [[ui-ux-pro-max]] 결과의 `label-content-name-mismatch`(5노드, 보이는 "전체"·"10"과 `aria-label="전체 10건"`). 뒤의 것은 음성 입력으로 확인하지 않았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Limits and gotchas

- 정적 DOM·스타일 규칙만 본다: 포커스 이동, 상태 알림, 오류 안내, 폭 넘침, 비텍스트 대비(1.4.11), 이름 중복은 규칙 밖이었다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 돌린 순간의 DOM만 본다. 모달·오류·좁은 폭은 상태마다 따로 불러야 하고 그 상태를 만드는 것은 테스트 몫이다. 390px 창에서 돌려도 넘침은 나오지 않았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- `target-size`(2.5.8)는 `enabled: false`라 태그 없이 돌리면 안 돈다. `wcag22aa` 태그를 줘야 한다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- `AxeBuilder`에 `browser.newPage()` 페이지를 넘기면 실패한다(`Please use browser.newContext()`). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- README에 따르면 JSDOM 지원은 제한적이고 `color-contrast`는 JSDOM에서 동작하지 않는다(실행 안 함). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- @axe-core/cli 4.14.1은 `chromedriver: ~154.0.0`·`selenium-webdriver: ~4.50.0`에 의존하고 chromedriver 설치 스크립트(`node install.js`)가 드라이버를 받는다. 4.13.0은 `chromedriver: 'latest'`였다(was 'latest' until 4.14.x, per 2026-12-04-axe-core). README는 `npm install @axe-core/cli -g`와 `npm install -g browser-driver-manager`를 안내한다. 실행하지 않았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Security and privacy

- axe-core 배포 패키지 scripts에 preinstall·install·postinstall·prepare가 없다. @axe-core/playwright의 `prepare`(`pnpm exec playwright install && pnpm run build`)는 레포 개발용이다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- axe-core 소스에서 네트워크를 쓰는 곳은 `lib/core/utils/parse-crossorigin-stylesheet.js` 하나다. `preload`(기본 true)의 cssom 자산을 위해 페이지가 쓰는 다른 출처 스타일시트를 `XMLHttpRequest`로 다시 받는다. Deque로 가는 요청은 코드에 없다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- Playwright 컨텍스트 요청을 기록하며 `analyze()`를 돌린 동안 요청 0건(`requests during analyze: []`). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 결과의 `helpUrl`은 `https://dequeuniversity.com/rules/axe/4.14/<rule>?application=playwright` 형태다. 링크를 누를 때만 Deque에 도구 이름이 간다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- Axe MCP Server는 Axe 계정(`AXE_API_KEY` 또는 OAuth)이 필요하고, 무엇을 Deque로 보내는지는 공식 문서의 Security & Privacy FAQ로 넘긴다(읽지 않음). [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Use cases

- E2E 시나리오의 지점마다(처음, 모달, 오류, 좁은 폭) `AxeBuilder.analyze()`를 부르고 위반이 있으면 실패로 둔다. 실험대 위반은 재 본 것 모두 실제였다(해 봄). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 태그 `wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa, best-practice`로 CI를 돌리고 AAA·experimental은 리포트에만 남긴다(해 봄, 설정 비교 1회). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- axe 뒤에 `document.activeElement`, 390px `scrollWidth`, 접근 이름 중복, 테두리 대비 probe를 붙인다(해 봄, `runner/run.mjs`). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (아이디어) 에이전트 접근성 감사에 axe 결과를 먼저 주고 axe 밖의 흐름 문제를 찾게 한다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- (아이디어) 현대화 as-is/to-be에 같은 태그로 돌려 위반 목록 차이만 본다. 포커스·알림 차이는 숫자에 안 나오니 시나리오로 따로 본다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Related

- [[addyosmani-agent-skills]] — `/accessibility-engineering`이 axe 0건 화면에서 흐름 문제 4건을 찾았다. `audit-a11y.sh`가 @axe-core/cli를 `npx --yes`로 부른다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[knowledge-work-plugins]] — accessibility-review가 axe 위반 4종을 모두 포함해 13건을 냈다(axe-core 4.14.0). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[agent-browser]] — dogfood QA가 내장 `a11y`(axe)로 빈 머리글을 짚었다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[vercel-agent-skills]] — web-design-guidelines 리뷰의 칩 숫자 대비 지적을 axe가 같은 숫자로 확인. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- [[react-doctor]] — 같은 코퍼스를 정적 분석으로 훑은 도구. QA 실험대 0/5였다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[playwright-cli]] — QA 실험대 기준선(Playwright 스크립트 + 태그 없는 axe)과 비교 숫자. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[deque]] — 제작사. [[axe-mcp-server]] — 같은 회사의 계정 필요 MCP 서버(문서만). [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- [[lighthouse-ci]] — Lighthouse 13 접근성 감사 76개가 axe-core 4.14 규칙이다. 같은 디자인 결과에서 Lighthouse 접근성은 스킬 없음 96(`color-contrast`), frontend-design·Vercel 스킬 결과 100이었고 412px 넘침은 짚지 않았다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
