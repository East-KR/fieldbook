---
name: playwright-skill
description: lackeyjb/playwright-skill. 코딩 에이전트가 Playwright 스크립트를 직접 짜서 작은 실행기(run.js)로 돌리게 하는 에이전트 스킬 하나(헬퍼 6개, Claude Code 플러그인 포장). 기본값(보이는 창, OS 임시 폴더, en-US·뉴욕 시간대, 고정 포트 10개 서버 찾기), npm run setup이 사용자 Playwright 캐시에 받는 브라우저 552M, frontmatter의 node·npm 사전 허용, 심은 버그 5개 QA 실험대 결과(5/5, 오탐 0, 스킬 없는 기준선과 같음), playwright-cli와의 차이를 볼 때 읽는다.
aliases: ["lackeyjb/playwright-skill", "playwright skill", "Playwright Skill", "플레이라이트 스킬", "run.js", "PW_HEADLESS", "PW_SCRIPT_DIR", "PW_ARTIFACT_DIR", "detectDevServers", "playwright-skill@playwright-skill"]
metadata:
  type: agent-skill
  repo: lackeyjb/playwright-skill
  homepage: https://github.com/lackeyjb/playwright-skill
  license: MIT
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, 접근성]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-playwright-skill]
  goals: [fe-qa]
  use_when: "프로젝트 package.json을 건드리지 않고 에이전트에게 Playwright 스크립트로 화면 확인을 맡기고, 그 재현 스크립트를 남겨 다시 돌리고 싶을 때. 심은 버그 5개를 원인 줄까지 찾았다(1회). 지침에 headless와 산출물 폴더(.cjs)를 적어 둔다."
  avoid_when: "QA 품질을 올리려는 목적이면 이득이 없었다(스킬 없는 기준선도 5/5, 이 스킬이 시간 11%·토큰 9% 더 씀, 1회). 한 동작씩 대화형으로 볼 때는 playwright-cli 쪽. 창을 띄우면 안 되는 환경에서 지침 없이 쓸 때(기본이 보이는 창)."
  install_risk: medium
  cost: "skills CLI 1.87초, npm run setup 31.1초(node_modules 18M + 브라우저 552M를 ~/Library/Caches/ms-playwright에), QA 세션 429.2초·도구 30회·112,572토큰 대 기준선 386.6초·26회·103,420토큰(1회)"
  evidence: one-run
---

## Current picture

- lackeyjb/playwright-skill은 스킬 하나(`skills/playwright-skill/`)다. SKILL.md 7,741바이트(215줄), 필요할 때 읽는 API_REFERENCE.md 16,461바이트(651줄), 실행기 `run.js` 3,685바이트, 헬퍼 `lib/helpers.js`, `package.json`(playwright ^1.62.0, 잠금 1.62.1). 훅·하위 에이전트·텔레메트리 코드는 없다. MIT, 별 3,339(2026-12-04). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 흐름: `detectDevServers()`로 서버 찾기 → `$TMP_DIR/playwright-test-*.js`에 스크립트 쓰기 → `node "$SKILL_DIR/run.js" <script.js>`로 실행 → 한 일·실패·산출물 경로 보고. 기본은 보이는 창("Use a visible browser by default"). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `npm run setup`(`npm install && npx playwright install chromium`)은 31.1초에 스킬 폴더 node_modules 18M와 브라우저(chromium-1234 356M, chromium_headless_shell-1234 196M, ffmpeg-1011 2.5M)를 `$HOME/Library/Caches/ms-playwright`, 즉 사용자 Playwright 캐시에 받았다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- QA 실험대(심은 버그 5개, 공통 요청 문장, 같은 모델 하위 세션 1회, headless 강제): 5/5를 재현 단계와 원인 줄까지 찾았고 오탐 0, 정답 밖 6건은 모두 실제 문제였다. 스킬 없는 기준선도 5/5·오탐 0·같은 6건이었다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 비용: 429.2초, 도구 30회, 112,572토큰. 기준선 386.6초·26회·103,420토큰, [[playwright-cli]] 401.7초·43회·106,670토큰(같은 시간대에 겹쳐 돎). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 가장 중요한 주의점: 기본이 보이는 창이고 `PW_HEADLESS=true`는 `launchBrowser()` 헬퍼에만 먹는다. frontmatter `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`는 Claude Code 문서 기준으로 스킬이 켜진 동안 node·npm을 묻지 않고 쓰게 한다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, QA bench, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) QA 품질은 기준선과 같았다: 심은 버그 5개 모두 원인 줄까지, 오탐 0, 정답 밖 지적 6건까지 스킬 없는 기준선과 겹쳤고 [[playwright-cli]] 세션도 5/5·오탐 0이었다. 이 실험대에서 이 스킬이 찾는 능력을 올리지는 않았다(1회). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) 비용은 기준선보다 조금 더 든다: 429.2초·112,572토큰 대 386.6초·103,420토큰(시간 +11%, 토큰 +9%). SKILL.md·`run.js`·`helpers.js`를 읽는 몫과 ESM 프로젝트에서 `.js` 스크립트가 한 번 깨진 몫이다(1회, 세 세션이 같은 시간대에 겹침). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) 이 스킬의 실제 값은 준비 쪽이다: 프로젝트에 Playwright를 넣지 않고도 스크립트가 돌았고(실행 15번 모두 `run.js`), 재현 스크립트 8개가 프로젝트 `qa-work/`에 남았다. 기준선은 개발자가 프로젝트에 `playwright@1.63.0`을 미리 깔아 줘야 했다. Python 쪽 같은 계열은 [[anthropic-skills]] webapp-testing(서버도 띄움). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) 쓰기 전에 지침 두 줄이 필요하다: "브라우저는 headless로", "스크립트·스크린샷은 프로젝트의 정해진 폴더에, `.cjs`로". 기본값(보이는 창, OS 임시 폴더, CommonJS 예제)은 Vite 같은 `"type": "module"` 프로젝트와 창을 띄우면 안 되는 환경에 맞지 않는다(1회 관찰). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) install_risk medium: 묻지 않는 전역 설치나 사용자 설정 변경은 없다. 대신 setup이 브라우저 552M를 사용자 Playwright 캐시(`~/Library/Caches/ms-playwright`)에 받고(스킬이 잠근 1.62.1의 chromium v1234라 다른 버전 브라우저가 있어도 새로 받음), 기본이 보이는 창이며, `allowed-tools`가 `node:*`·`npm:*`를 미리 허용한다. 모두 피하거나 고칠 수 있다(지침, SKILL.md 한 줄 수정). 주의점 번호: [[cautions-medium-2]] 155번(브라우저 552M), 156번(`allowed-tools`), [[cautions-low-2]] 347번(보이는 창 기본), 348번(임시 폴더 산출물), 349번(개발 서버 탐지). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) 대화형 탐색이 목적이면 [[playwright-cli]](headless 기본, 명령 단위, 세션 유지)나 Playwright MCP([[playwright-test]]의 Playwright MCP and init-skills)가 결이 맞고, 이 스킬은 "자동화 코드가 산출물"인 경우다. README도 같은 구분을 적는다(문서 기준). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## What it is

- README의 자리매김: 루프·단언·여러 컨텍스트·네트워크 가로채기·스크린샷·영상·다시 돌릴 스크립트가 필요할 때 쓰고, 간단한 대화형 브라우징은 `@playwright/cli`(`playwright-cli install --skills`), 접근성 스냅샷 기반 도구 제어는 `playwright-mcp`를 먼저 쓰라고 한다. "the code-first option when the automation itself is the useful artifact". [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `run.js`는 스크립트를 새 Node 자식 프로세스로 띄우며 `NODE_PATH`를 스킬 폴더 `node_modules`로, `PW_SKILL_DIR`을 스킬 경로로 넣는다. 작업 폴더는 호출한 쪽 그대로다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `node run.js -e "<코드>"`는 `chromium`·`firefox`·`webkit`·`devices`와 헬퍼를 미리 불러 둔 async 함수로 감싸 돌리고, 끝나면 출력을 비운 뒤 종료한다. stdin 실행은 v5.0.0에서 없어졌다(`Stdin execution is no longer supported. Use a script file or `-e`.`). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 헬퍼는 6개: `detectDevServers`, `getExtraHeadersFromEnv`, `launchBrowser`, `createContext`, `handleCookieBanner`, `takeScreenshot`. v5.0.0(2026-08-11)에서 Playwright 동작을 감싼 헬퍼를 걷어내고 로케이터·단언은 Playwright API를 직접 쓰게 했다(CHANGELOG). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- SKILL.md 로케이터 우선순위: `getByRole` → `getByLabel` → `getByText` → `getByTestId`. 고정 대기·`networkidle`·`waitForSelector` 대신 web-first 단언이나 `waitFor()`. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 설정 환경 변수: `PW_BROWSER`, `PW_CHANNEL`, `PW_EXECUTABLE_PATH`, `PW_HEADLESS`, `SLOW_MO`, `PW_HEADER_NAME`/`PW_HEADER_VALUE`, `PW_EXTRA_HEADERS`, `PW_SCRIPT_DIR`, `PW_ARTIFACT_DIR`. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 설치 경로: skills CLI(`npx skills add lackeyjb/playwright-skill --skill playwright-skill`, `--global`이면 사용자 범위), Claude Code 플러그인(`/plugin marketplace add lackeyjb/playwright-skill` → `/plugin install playwright-skill@playwright-skill` → `~/.claude/plugins/marketplaces/playwright-skill/skills/playwright-skill`에서 `npm run setup`), 릴리스 압축 복사. 어느 경로든 설치 뒤 `npm run setup`이 필요하다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `run.js`와 `helpers.js`의 주석 4곳이 `// ponytail:`로 시작한다. [[ponytail]] 규칙으로 다듬은 코드로 보인다(추정). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- main은 2026-08-14 커밋 dd47a6a(v5.0.0 뒤 문서 수정)이고, 2026-12-01 push는 Playwright 1.65.1로 올리는 dependabot 브랜치였다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 설치(가짜 HOME, 텔레메트리 끔): `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add lackeyjb/playwright-skill --agent claude-code --skill 'playwright-skill' -y < /dev/null` → 1.87초, `.claude/skills/playwright-skill/`에 파일 6개(클론과 같음). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 설치 뒤 스킬 폴더에서 `npm run setup` → 31.1초. 브라우저 위치는 `npx playwright install --dry-run chromium`으로 확인(`Install location: ~/Library/Caches/ms-playwright/chromium-1234`). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 실행: `TARGET_URL=http://127.0.0.1:5241 node "$SKILL_DIR/run.js" script.js`(headless로 바꾼 최소 예제 0.37초), `PW_HEADLESS=true … run.js helpers-headless.js`(0.39초), `node "$SKILL_DIR/run.js" -e "throw new Error('boom')"` → exit 1. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 레포 테스트: 설치본에 붙여 `node --test tests/*.test.js` 12/12 통과, `node skills/playwright-skill/run.js tests/smoke.js` exit 0. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## Observed results

- `PW_SCRIPT_DIR`는 실행 전에 스크립트 사본을 저장하고, 같은 이름이 있으면 `minimal-headless-1796358840198.js`처럼 타임스탬프를 붙였다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 헬퍼 컨텍스트 기본값을 찍어 보니 `{"lang":"en-US","tz":"America/New_York","viewport":"1280x720"}`였다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `detectDevServers()`는 고정 포트 10개(3000, 3001, 3002, 5173, 8080, 8000, 4200, 5000, 9000, 1234)에 HEAD를 보낸다. 5241에 뜬 Vite는 `[]`, `detectDevServers([5241])`로는 `["http://localhost:5241"]`. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 실제 HOME 캐시에 이미 chromium-1243이 있었지만 스킬이 잠근 1.62.1은 v1234를 써서 다시 받아야 했다(실제 캐시 설치 19.9초). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## QA bench

- 조건: `qa-bench/app` 복사본(중립 이름 `arms/qa1`), Agent 도구 general-purpose 하위 세션 1회(같은 모델 Claude Opus 5.5, 실제 Claude Code 런타임이 아니라 흉내). 세션 규칙에 headless 강제와 "파일은 프로젝트 안에만", 스킬 목록(이름·설명)과 공통 요청 문장. 앱은 5241 포트에 미리 띄움. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 세션 순서: SKILL.md → 앱 소스 전부 → 스킬 `run.js`·`helpers.js` → `detectDevServers()`(`[]`) → `-e` 한 줄 확인 → 스크립트 작성·실행 반복. 첫 스크립트 `.js`가 `"type": "module"` 프로젝트에서 `ReferenceError: require is not defined in ES module scope`로 깨져 `.cjs`로 바꿨다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 실행 15번 모두 `run.js`, 스크립트 8개 모두 `headless: true`, 헬퍼는 쓰지 않음. 스크린샷 25장 중 6장을 직접 열어 봤다(반응형 5장, 잘못된 모달 1장). 로케이터는 `getByRole` 46, `getByLabel` 18, `locator(` 7, `waitForTimeout` 17(대부분 Esc 경합 간격 측정). 보이는 Chromium 창은 감시 중 0번. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 채점: 1 종료일 당일(`App.jsx:20`), 2 건수(`App.jsx:37`), 3 거른 뒤 엉뚱한 취소(`App.jsx:43`, `:52`), 4 390px 넘침(`styles.css:11`, 문서 폭 784px, 768px에서도 16px), 5 확정 뒤 포커스 body(`App.jsx:51`) 모두 원인 위치까지. 오탐 0. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 정답 밖 6건(모두 사실): 0건·기간 역순 안내 없음, 같은 이름 "취소" 버튼·빈 `<th>`, 건수 `aria-live` 없음, 입력 테두리 대비 1.52:1/1.65:1, 390px 모달 바깥 폭 400~406px(`content-box`), 모바일 에뮬레이션에서 모달이 784px 기준 가운데(x 189~595). 분석자가 다시 재서 400/406px와 189~595를 확인했다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 참고로 적은 Esc 직후 경합: Esc로 닫고 20ms 안에 같은 버튼을 Enter하면 모달이 다시 열리지 않는다. 분석자 재측정 간격 0ms 0/8, 50ms 8/8 열림. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 세션은 프로젝트 소스를 바꾸지 않았다(전후 해시 같음). 남긴 것 `qa-work/` 2.2MB. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 기준선(스킬 없음, 프로젝트에 `playwright@1.63.0` 미리 설치)과 비교: 정답 밖 6건이 같고, 기준선만 axe-core로 `empty-table-header` 확인·`cancelOrder` 상태 미확인을, 이 세션만 768px 넘침·Esc 경합을 적었다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## Limits and gotchas

- SKILL.md 예제 두 개가 `headless: false`를 코드에 박아 둔다. `PW_HEADLESS`는 `launchBrowser()`만 읽으므로 `chromium.launch({ headless: false })`를 직접 쓰는 스크립트는 환경 변수로 막을 수 없다. 빈 `PW_HEADLESS=`는 보이는 창으로 간다(CHANGELOG). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 예제가 CommonJS라 `"type": "module"` 프로젝트 안에 `.js`로 저장하면 깨진다. 프로젝트에 둘 스크립트는 `.cjs`로. 기본 위치(OS 임시 폴더)에서는 문제없다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `detectDevServers()`는 고정 포트만 본다. 포트를 바꾼 프로젝트는 못 찾고, 3000·8080 등에 다른 서비스가 떠 있으면 그것을 개발 서버로 집을 수 있다(코드 기준). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 헬퍼 컨텍스트가 `en-US`·`America/New_York`이다. 한국어·한국 시간 화면 확인은 `locale: 'ko-KR', timezoneId: 'Asia/Seoul'`을 넘긴다(QA 세션은 스스로 `locale: 'ko-KR'`을 넣었다). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 브라우저 빌드는 스킬이 잠근 Playwright 버전에 묶인다. dependabot 브랜치(1.65.1)가 합쳐지면 받는 리비전이 바뀐다(아이디어: 그때 다시 잴 것). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리·훅 없음. 네트워크는 setup의 npm 레지스트리와 `cdn.playwright.dev`(브라우저·ffmpeg 받기)뿐이고, 그 밖은 에이전트가 짠 스크립트가 여는 주소다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- setup 의존성 중 install 스크립트는 맥 선택 의존성 `fsevents` 2.3.2의 `node-gyp rebuild`뿐이다(`playwright`·`playwright-core` 1.62.1은 없음). 전역 설치·셸 설정 변경 줄은 없다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`: Claude Code 문서 기준으로 스킬이 켜진 동안 묻지 않고 쓸 수 있는 도구다. node·npm이면 사실상 임의 코드 실행과 패키지 설치 범위다(실행으로 확인하지 않음). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 스크립트·스크린샷 기본 위치가 OS 임시 폴더(맥 `/var/folders/…/T/`)라 프로젝트 밖에 쌓인다. 화면에 개인정보가 있으면 `PW_ARTIFACT_DIR`로 정한 폴더에 두고 지운다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- SKILL.md의 "Connect to an existing Chrome session"(`connectOverCDP('http://127.0.0.1:9222')`)은 사용자의 쿠키·확장을 그대로 쓴다. SKILL.md도 사용자가 명시하지 않으면 비밀값에 쓰지 말라고 한다(문서 기준). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 글을 쓰며 작업 폴더 밖에 남긴 것: `~/Library/Caches/ms-playwright/chromium-1234`(356M), `chromium_headless_shell-1234`(196M)와 `.links/` 항목 하나. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## Use cases

- (해 봄) "브라우저로 써 보고 문제를 찾아 달라" 한 줄 QA를 재현 스크립트로 남기기: 심은 버그 5/5, 스크립트 8개가 `qa-work/`에 남아 수정 뒤 다시 돌릴 수 있다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] as-is/to-be 비교: 같은 시나리오를 두 URL에 돌려 행 수·합계·모달 문구를 나란히 뽑는 스크립트를 에이전트에게 짜게 한다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (아이디어) PR 전 반응형 넘침 측정: 세션이 짠 `qa-responsive.cjs`(390·768·1440px `scrollWidth`·위치·스크린샷)를 프로젝트에 두고 화면 수정 뒤마다 돌린다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## Related

- [[playwright-cli]] — Microsoft 공식 CLI와 스킬. 명령 단위·세션 유지·headless 기본. 같은 QA 실험대 5/5·오탐 0. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- [[playwright-test]] — Playwright MCP(`@playwright/mcp`): README가 접근성 스냅샷 기반 도구 제어용으로 권하는 쪽(문서 기준). 도구 수·기본값(보이는 창, Chrome 채널, 디스크 프로필)은 그 노드의 Playwright MCP and init-skills 섹션. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- [[anthropic-skills]] — webapp-testing: Python Playwright + `with_server.py`로 서버까지 띄우는 같은 계열. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- [[ponytail]] — 코드 주석 `// ponytail:` 4곳(추정: 그 규칙으로 다듬음). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[chrome-devtools-mcp]]. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
