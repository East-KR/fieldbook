---
name: storybook
description: Storybook(storybookjs/storybook) 11, 주류 컴포넌트 워크숍. `init`이 쓰는 파일·의존성·브라우저, Vitest 애드온·접근성(axe)·`play` 상호작용 테스트, Vitest `toMatchScreenshot` 시각 회귀, 11의 에이전트 기능(스킬 7개·`AGENTS.md` 섹션·`storybook skills`/`storybook tools` CLI·`@storybook/addon-mcp` MCP 서버·매니페스트·UI 리뷰), 텔레메트리 기본값과 보내는 값, 같은 새 화면 과제의 스킬 없음/스킬/MCP 세 세션 비교를 볼 때 읽는다.
aliases: ["Storybook", "스토리북", "storybook 11", "storybookjs/storybook", "npx storybook init", "storybook init", "create-storybook", "@storybook/react-vite", "@storybook/addon-vitest", "@storybook/addon-a11y", "@storybook/addon-docs", "@storybook/addon-mcp", "addon-mcp", "Storybook MCP", "storybookjs/mcp", "storybookjs/skills", "storybook skills", "storybook tools", "storybook tools test run", "storybook tools docs list", "component-docs", "write-stories", "test-stories", "ui-review", "storybook-setup", "storybook-upgrade", "storybook-init", "CSF Factories", "definePreview", "play function", "interaction test", "a11y.test", "components manifest", "manifests/components.json", "agentic review", "review-create", "STORYBOOK_DISABLE_TELEMETRY", "disableTelemetry", "STORYBOOK_TELEMETRY_URL", "Chromatic", "@chromatic-com/storybook", "toMatchScreenshot"]
metadata:
  type: tool
  repo: storybookjs/storybook
  homepage: https://storybook.js.org/docs/ai
  license: MIT
  tags: [AI×FE, 에이전트 스킬, MCP, 테스트, 접근성, 디자인 시스템]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-storybook]
  goals: [fe-qa, ui-design, mcp-integration]
  use_when: "React·Vue·Angular(Vite) 앱의 공통 컴포넌트에 상태별 스토리와 `play` 상호작용·axe 접근성 테스트를 붙이고, 에이전트 작업의 마지막 검증을 `npx storybook tools test run`으로 돌릴 때(실패 스토리·접근성 위반·행동 지침이 한 출력에 나오고, 스킬·MCP 세션은 이것으로 기존 접근성 경고를 찾아 알렸다). 사내 컴포넌트 설명(JSDoc)을 에이전트에게 `docs list`/`docs show`로 줄 때."
  avoid_when: "컴포넌트가 몇 개뿐이고 한 폴더에 스토리까지 있는 작은 저장소에서 '재사용을 늘리려고' 스킬·MCP를 넣는 것(세 세션 모두 4/4 재사용, 차이 없음, 1회). MCP는 개발 서버를 띄워 두고 도구 설명 19,707바이트를 컨텍스트에 넣는다. 디스크·의존성을 늘리기 어려운 프로젝트(`init` 기본값으로 node_modules 39→150MB, 브라우저 캐시 +586MB)."
  install_risk: medium
  cost: "init 39.5초·파일 49개·devDeps +11(5개 latest)·node_modules 39→150MB·Playwright 캐시 +586MB, 스토리 18개 테스트 5.2초, 새 화면 과제 스킬 142.4초·76,119토큰 / MCP 197.3초·90,451토큰 / 없음 146.1초·69,986토큰(각 1회)"
  evidence: one-run
---

## Current picture

- Storybook은 컴포넌트를 앱과 떼어 상태(스토리)별로 그리는 워크숍이고, 11.0.2(npm latest, 2026-12-03)에서는 Vitest 애드온·접근성 애드온·`play` 상호작용 테스트와 에이전트 기능(스킬 7개, `AGENTS.md` 섹션, `storybook skills`/`storybook tools` CLI, `@storybook/addon-mcp`)이 `init` 기본값에 묶였다. MIT, 별 91,874(2026-12-04). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry`는 order-admin 예제에서 39.5초, 파일 49개(스킬 14, `.storybook/` 2, `AGENTS.md`, `skills-lock.json`, 예제 스토리 26개 등), devDependencies +11(5개 `"latest"`), `node_modules` 39MB → 150MB, Playwright 브라우저 캐시 +586MB였다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 공통 컴포넌트 4개(Button, Input, Select, ConfirmDialog)에 스토리 18개를 쓰고 `npx storybook tools test run`이 5.2초에 모두 통과, 접근성 검사가 원래 앱의 빈 표 제목 칸(`empty-table-header`, minor)을 찾았다. 일부러 넣은 버그 3개 중 핸들러 뒤바꿈과 라벨 연결 끊김은 상호작용 테스트가, 대비 2.59:1은 접근성 검사(경고)가 잡았다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 같은 '반품 요청' 새 화면 과제를 스킬 없음·스킬·MCP 세 세션에 1회씩: 셋 다 공통 컴포넌트 4/4 재사용, 날 태그 0, 스토리 6개, 동작 시나리오 동일 통과. 차이는 테스트 경로(없음은 `npx vitest`라 접근성 경고를 못 봄, 스킬·MCP는 Storybook 테스트로 기존 경고를 알림)와 비용(토큰 1.00 / 1.09 / 1.29배)이었다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 가장 중요한 주의점: 텔레메트리가 기본으로 켜져 있고 이벤트마다 `context.agent`에 에이전트 이름(`claude`)과 스토리·테스트·접근성 위반 수가 들어간다. 설정보다 먼저 나가는 `boot` 이벤트까지 막으려면 `STORYBOOK_DISABLE_TELEMETRY=1`. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 접근성 검사 기본은 경고라 실행이 실패하지 않고 평범한 `npx vitest` 출력에는 아예 안 나온다. `parameters.a11y.test: 'error'`로 막는다. [source: 2026-12-04-storybook | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Agent features, Observed results, Same bench comparison, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) FE 컴포넌트 QA(fe-qa)에는 바로 쓸 만하다: `init` 한 번에 Vitest 브라우저 테스트·axe 검사·`play`가 묶여 스토리 18개 5.2초, 기존 접근성 문제 1건 발견, 일부러 넣은 버그 3개를 모두 잡았다(상호작용 2, 접근성 경고 1, 1회). 접근성은 기본이 경고이므로 `a11y.test: 'error'`를 함께 둔다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (판정) 에이전트 스킬·MCP는 이 작은 저장소에서 재사용을 늘리지 않았다: 스킬 없는 세션도 README와 기존 스토리를 보고 공통 컴포넌트 4/4를 쓰고 같은 형식의 스토리를 썼다. 효과는 검증 습관 쪽이었다(Storybook 테스트 명령 사용, 기존 접근성 경고 보고, `/ui-review` 안내). 컴포넌트가 다른 저장소·패키지에 있거나 많을 때는 재보지 않았다(1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (판정) 스킬과 MCP 중에는 스킬이 쌌다: 스킬 142.4초·76,119토큰, MCP 197.3초·90,451토큰(없음 146.1초·69,986토큰, 각 1회). MCP는 개발 서버가 떠 있어야 하고 도구 8개 설명이 19,707바이트다. 공식 문서도 스킬을 먼저 권한다. 비교한 디자인 스킬과 역할: [[shadcn-skills]]가 공개 레지스트리 문서를 CLI로 받게 하는 데 비해 이 도구는 내 프로젝트 매니페스트(사내 컴포넌트)를 준다. 모양을 판단하는 [[impeccable]]·[[hallmark]]·[[ui-ux-pro-max]]와 겹치지 않고 그 뒤의 검증층에 가깝다. [[astryx]] `doctor`처럼 날 요소 사용을 검사하는 단계는 없다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (판정) install_risk medium(기준: 끌 수 있는 텔레메트리 기본 켜짐, 큰 디스크·네트워크): `init`이 devDeps 5개를 `"latest"`로 쓰고, 스킬을 고정되지 않은 `npx skills@latest`로 GitHub에서 받고, Playwright 브라우저 586MB를 캐시에 받는다. 텔레메트리는 에이전트 이름·패키지 판·개수를 보낸다(소스·컴포넌트 이름은 못 봄). 전역 설치나 에이전트 설정 변경은 없었다. 낮추는 법: `STORYBOOK_DISABLE_TELEMETRY=1`(skills CLI에도 `DISABLE_TELEMETRY=1`이 넘어감), 설치 뒤 `"latest"`를 판으로 고정, `PLAYWRIGHT_BROWSERS_PATH`로 기존 캐시 재사용. 주의점 번호: [[cautions-medium-2]] 175번(텔레메트리), 176번(`"latest"` devDeps·`npx skills@latest`·586MB), [[cautions-low-2]] 406번(접근성 기본 경고), 407번(포트 23315), 408번(폴더 밖 접속 토큰), 409번(문서와 다른 스킬 수·TypeScript 오인). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (판정) 시각 회귀의 기본 경로(Chromatic)는 계정이 필요하고 스토리를 클라우드로 보낸다. 로컬에서는 CSF Factories `Story.run()` + Vitest `toMatchScreenshot`으로 버튼 여백 4px 변화를 잡았다(OS별 기준 이미지, 1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]

## What it is

- 저장소 `storybookjs/storybook`, 기본 브랜치 `next`, 분석 커밋 c2dbf28(2026-12-03). 11.0.0은 2026-12-01, 11.0.1은 12-02, 11.0.2는 12-03에 npm에 올라왔다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 테스트: Vitest 애드온(`@storybook/addon-vitest`)이 스토리마다 테스트를 만들어 Vitest 브라우저 모드(Playwright Chromium, headless)에서 돌리고, 접근성 애드온(`@storybook/addon-a11y`)이 같은 실행에 axe-core 검사를 붙인다. `play` 함수가 상호작용과 단언을 한다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `parameters.a11y.test` 값은 `'off'`, `'todo'`(경고), `'error'`(실패)이고, 설정하지 않은 예제에서는 경고로 동작했다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 시각 테스트의 공식 경로는 `@chromatic-com/storybook`(Chromatic 클라우드, 계정 로그인)이고 `init --yes`가 기본으로 넣는다. 문서 기준. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 이전 저장소 `storybookjs/mcp`(MIT, 별 272)는 "10.6.0부터 storybookjs/storybook으로 옮겼다"고 적혀 있고, MCP 애드온은 `code/addons/mcp`에 있다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 스킬 원본은 `storybookjs/skills`(라이선스 표기 없음, 별 5) `v11.0.2` 태그, 스킬 7개(`component-docs`, `write-stories`, `test-stories`, `ui-review`, `storybook-setup`, `storybook-upgrade`, `storybook-init`). [source: 2026-12-04-storybook | as-of: 2026-12-04]

## How to run

- `env -i PATH=... HOME=<가짜 HOME> NODE_EXTRA_CA_CERTS=... STORYBOOK_DISABLE_TELEMETRY=1 npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry` (npm·Playwright 캐시는 `npm_config_cache`, `PLAYWRIGHT_BROWSERS_PATH`로 진짜 캐시 공유). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 테스트: `npx storybook tools test run`(개발 서버 없이, 접근성 포함), `npx storybook tools test run --changed`, `npx vitest run --project=storybook`. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 문서 도구: `npx storybook tools docs list`, `npx storybook tools docs show --id components-confirmdialog`. 스킬 지침: `npx storybook skills component-docs`(MCP용은 `--mcp`). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- MCP: `npx storybook add @storybook/addon-mcp --yes`(`npm_config_ignore_scripts=true`로 실행), `npx storybook dev -p 5231 --host 127.0.0.1 --ci --no-open --disable-telemetry` 뒤 `http://127.0.0.1:5231/mcp`에 JSON-RPC(`initialize`, `tools/list`, `tools/call`). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 시각 회귀(로컬): `vite.config.js`의 `test.projects`에 `include: ['src/**/*.visual.test.jsx']` 브라우저 프로젝트를 두고, 테스트에서 `await stories.CancelOrder.run()` 뒤 `await expect.element(page.getByRole('dialog')).toMatchScreenshot('confirm-dialog')`, `npx vitest run --project=visual`. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Agent features

- 스킬 SKILL.md 7개 합계 8,117바이트이고 본문은 "`npx storybook skills <id>`를 실행해 그 출력을 따르라"다. 같은 파일이 `.claude/skills/`와 `.agents/skills/`에 복사된다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `storybook skills` 출력 크기(이 예제): `component-docs` 1,275바이트, `write-stories` 2,870, `test-stories` 2,161, `ui-review` 4,369, `setup` 19,355. 출력은 프로젝트 설정을 읽어 만들어진다(예: `definePreview`면 CSF Factories 규칙). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `component-docs` 지침: 파일을 고치기 전에 `docs list`를 한 번, 쓸 컴포넌트마다 `docs show`를 부르고, 문서에 있는 props만 쓰고, 명령이 아무것도 돌려주지 않을 때만 소스를 읽으라. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `AGENTS.md` 섹션(`<!-- BEGIN:storybook-skills -->` 마커): UI 변경마다 1 `/component-docs`, 2 `/write-stories`, 3 `npx storybook tools test run`, 4 "Use the /ui-review skill to see the changed components in Storybook" 안내. 마커를 지우면 업그레이드 때 덮어쓰지 않는다. `init`은 `CLAUDE.md`를 만들지 않았다(문서상 기존 `CLAUDE.md`가 `AGENTS.md`를 불러오지 않을 때만 그 파일에도 섹션을 넣음). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- MCP 도구 8개: `stories-preview`, `stories-changed`, `stories-find-by-component`, `review-create`, `test-run`, `docs-list`, `docs-show`, `docs-show-story`. `initialize`의 `instructions`가 `AGENTS.md` 섹션과 같은 네 단계를 MCP판으로 준다. 도구 설명·스키마 합계 19,707바이트. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `docs-list`(MCP)와 `docs list`(CLI) 출력은 같았다. JSDoc 첫 문장(한국어 포함)이 요약으로 나온다. JS(JSX) 컴포넌트는 props 타입이 `any`로, 기본값만 잡힌다(`tone?: string = 'primary'`). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `review-create`는 로컬 개발 서버의 `?path=/review/` 페이지에 스토리 묶음을 띄운다. 결과 끝에 세 줄(링크 포함)을 그대로 붙이라고 지시한다. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Observed results

- `init` 출력: devDeps `typescript@^6`, `storybook@^11.0.2`, `@storybook/react-vite@^11.0.2`, `@chromatic-com/storybook`, `@storybook/addon-vitest`, `@storybook/addon-a11y`, `@storybook/addon-docs`, `vitest`, `@vitest/browser-playwright`, `@vitest/coverage-v8`, `playwright`, npm "added 92 packages", lock 항목 52 → 202. 해석된 판: vitest 5.1.2, playwright 1.65.2, @chromatic-com/storybook 5.6.1, typescript 6.0.3. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `init`은 `npx skills@latest add storybookjs/skills#v11.0.2 --yes --agent claude-code universal --copy`로 스킬을 받았고 7개를 깔았다(문서는 `storybook-init`이 플러그인 전용이라 함, `next` 코드는 `--skill`로 6개만 고름). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 버그 주입: 모달 '닫기'에 `onConfirm` → `components-confirmdialog--close`와 `app--close-keeps-order` 실패, `<label>`의 `htmlFor` 제거 → `components-input--typing` 실패(axe는 `placeholder` 때문에 통과), 위험 버튼 `#f08080` → `color-contrast` 2.59:1 serious 경고 5건, 실행은 실패하지 않음. `a11y.test: 'error'`로 "5 accessibility checks failed". [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 같은 상태에서 `npx vitest run --project=storybook` 출력에는 "contrast"가 0번 나왔다(접근성 경고가 안 보임). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 시각 회귀: 첫 실행은 기준을 만들며 실패, 두 번째 통과, 버튼 좌우 여백 14→18px 변경 뒤 "799 pixels (ratio 0.02) differ"와 "Expected image dimensions to be 55×31px, but received 63×31px"로 실패. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Same bench comparison

- 조건: order-admin + Storybook + 공통 컴포넌트 4개 스토리, 과제 "주문 조회 화면 아래에 '반품 요청' 화면…", 같은 모델 하위 세션 흉내(Agent 도구), 각 1회 동시 실행, 무작위 폴더. A는 스킬·MCP 없음, B는 `init` 기본(스킬 + `AGENTS.md`를 컨텍스트로 줌), C는 addon-mcp(서버 지시문·도구 설명을 주고 셸 브리지로 실제 `/mcp` 호출). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 재사용: 세 세션 모두 `Button`·`Input`·`Select`·`ConfirmDialog` 4/4, 새 화면 코드의 날 `<button>`·`<input>`·`<select>`·`<dialog>` 0, 새 스토리 화면 5 + 페이지 1, 새 의존성 0. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 크기·비용: A +214줄(코드 188)·146.1초·도구 14·69,986토큰, B +214(191)·142.4초·23·76,119, C +199(177)·197.3초·17·90,451. 프롬프트 1,466 / 4,270 / 23,353바이트. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 검증: A는 `npx vitest run --project=storybook`(접근성 경고 언급 없음), B는 `npx storybook tools test run`(기존 `<th></th>` 경고를 알리고 고칠지 물음), C는 MCP `test-run`(`changed: true`)과 프로젝트 안 Playwright 스크립트로 스토리 화면을 찍어 확인한 뒤 지움(경고는 범위 밖이라 둠). B와 C도 컴포넌트 소스를 모두 읽었다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 결과 앱 headless 시나리오(배송완료 주문만 선택, 확인 창 주문번호·사유, 닫기 시 메모 유지, 확인 시 목록 추가·선택지에서 제외)는 세 벌 모두 같았고 `storybook tools test run`은 셋 다 "Passed: 24". 셋 다 요청에 없던 중복 요청 막기를 넣고 답장에 밝혔다. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Limits and gotchas

- 접근성 기본은 경고이고 `npx vitest`에서는 보이지 않는다. 에이전트가 Storybook 명령을 쓰지 않으면 접근성 검사 존재를 모른다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `init`이 `typescript`를 넣은 뒤 `storybook skills setup` 출력은 JSX 프로젝트를 "Language: TypeScript"로 보고 `.storybook/preview.tsx`·`*.stories.tsx`를 쓰라고 했다(`write-stories` 출력은 `preview.jsx`를 맞게 짚음). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- MCP `test-run`이 띄운 개발 서버 안 Vitest가 브라우저 포트 23315를 잡고 있는 동안 다른 복사본의 `storybook tools test run`이 "Port 23315 is already in use"로 실패했다(예제 `vite.config.js`의 `strictPort: true`). 개발 서버를 끄자 통과. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `CLAUDE.md`가 없으면 섹션은 `AGENTS.md`에만 생긴다. 쓰는 에이전트가 `AGENTS.md`를 읽는지 확인해야 한다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `review-create`의 묶음은 에이전트가 고른 일부라 빠진 스토리가 있을 수 있다(페이지 문구 "AI-curated, results may be inaccurate or incomplete"). [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리(기본 켜짐)는 `https://storybook.js.org/event-log`로 간다. 로컬 수신기로 돌려 본 결과 명령 3개에 이벤트 7개(`boot`×3, `skills-get`, `tools-command`×2, `test-run`), 모두 `context.agent: {"name":"claude"}`(`CLAUDECODE=1`일 때), payload는 `componentCount`, `resultTokenCount`, `passingStoryCount`, `a11yViolationCount` 같은 수와 패키지 판·애드온 목록. 컴포넌트 이름·경로·소스는 보이지 않았다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- `npx vitest run`을 직접 돌려도 `test-run` 이벤트가 나간다. `core.disableTelemetry: true`는 설정 전 `boot` 이벤트를 막지 못한다(문서). `STORYBOOK_DISABLE_TELEMETRY=1`을 쓴다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- Storybook 텔레메트리를 끄면 `init`이 부르는 skills CLI에 `DISABLE_TELEMETRY=1`을 넘긴다(`installSkills.ts`). 켜 두면 skills CLI 텔레메트리는 그 CLI 기본값을 따른다. [[skills-cli]] [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 폴더 밖·HOME: `$XDG_CONFIG_HOME/storybook/settings.json`, 개발 서버가 떠 있는 동안 `~/.storybook/instances/<uuid>.json`(포트·프로젝트 경로·접속 토큰·MCP 상태), Vitest `~/Library/Application Support/vitest/.vitest-secret-token`, Playwright 캐시 +586MB. 가짜 HOME으로 돌려 확인했다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 개발 서버 UI를 12초 열어 둔 동안 브라우저가 localhost 밖으로 보낸 요청 0건(텔레메트리 끈 상태). `addons/mcp` 소스의 외부 `fetch`는 composition 원격 매니페스트 읽기뿐이었다. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Use cases

- 사내 공통 컴포넌트에 JSDoc("언제 쓰고 언제 쓰지 말지")과 스토리를 달아 `docs list`/`docs show`로 에이전트에게 준다. 한국어 설명이 그대로 실렸다(해 봄). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 에이전트 작업 끝에 `npx storybook tools test run --changed`로 상호작용·접근성 검사를 돌리고, 새 화면은 `a11y.test: 'error'`, 오래된 화면은 `'todo'`로 단계적으로 조인다(해 봄, 1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]]의 to-be 컴포넌트 기준 이미지를 Vitest `toMatchScreenshot`으로 남긴다(모달·버튼 두 개로만 해 봄, 같은 OS에서 기준 생성 필요). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (아이디어) 사내 디자인 시스템의 공개 Storybook을 composition으로 붙여 에이전트가 앱 쪽 중복 컴포넌트를 찾게 한다(문서 기준, 해 보지 않음). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 에이전트가 바꾼 화면을 `/ui-review`(로컬 `?path=/review/`)로 컴포넌트→페이지 순서로 훑어본다(해 봄). [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Related

- [[agent-skills]], [[skills-cli]], [[mcp]], [[design-systems]], [[shadcn-skills]], [[impeccable]], [[hallmark]], [[ui-ux-pro-max]], [[astryx]], [[playwright-cli]], [[legacy-modernization]], [[claude-code]]. [source: 2026-12-04-storybook | as-of: 2026-12-04]
