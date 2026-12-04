---
name: lighthouse-ci
description: Lighthouse CI(GoogleChrome/lighthouse-ci, @lhci/cli)와 그 안의 Lighthouse 13. Lighthouse를 같은 조건으로 여러 번 돌려 결과를 모으고(collect) 기준과 비교하고(assert) 보관하는(upload) CI 도구. autorun 흐름과 기본값(업로드는 설정할 때만, 업로드만 설정하면 단언 건너뜀), temporary-public-storage가 보내는 것(전체 화면 스크린샷·DOM 글자가 든 HTML 보고서), 텔레메트리(lhci 없음, Lighthouse Sentry 기본 꺼짐, Chrome 백그라운드 요청), Fieldbook 결과물 8곳 × 5회 반복 편차, 번들 −44%·412px 넘침·1.8초 렌더 차단이 점수에 안 보인 결과, 예산(budgetsFile, resource-summary) 설정과 Lighthouse 13에서 조용히 통과하는 문서 예제, 새 Agentic Browsing 카테고리를 볼 때 읽는다.
aliases: ["Lighthouse CI", "LHCI", "lhci", "@lhci/cli", "@lhci/server", "lhci autorun", "lhci collect", "lhci assert", "lhci upload", "temporary-public-storage", "lighthouserc", "lighthouserc.json", "lighthouse:recommended", "budgetsFile", "budget.json", "resource-summary", "Lighthouse", "lighthouse", "Lighthouse 13", "Google Lighthouse", "라이트하우스", "Agentic Browsing", "Lantern", "simulate throttling", "devtools throttling"]
metadata:
  type: tool
  repo: GoogleChrome/lighthouse-ci
  homepage: https://github.com/GoogleChrome/lighthouse-ci
  license: Apache-2.0
  tags: [FE, 성능, CI, 접근성, 번들 분석, 개인정보]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-lighthouse-ci]
  goals: [fe-qa]
  use_when: "CI에서 같은 조건으로 Lighthouse를 여러 번 돌려 JS 크기·요청 수·특정 감사 같은 '사실' 예산(resource-summary, budgetsFile)으로 회귀를 막을 때. 두 배 번들(289,659B 대 148,901B)을 갈라낸 것은 크기 예산뿐이었고, filesystem 대상과 쓰면 lhci·Lighthouse의 Node 연결은 localhost뿐이었다."
  avoid_when: "성능·접근성 점수 하나로 에이전트 결과물 품질을 판정하려 할 때(번들 2배·412px 넘침 684px·1.8초 렌더 차단이 모두 100점이거나 작은 예상 절감으로 나옴), 사내 화면에 temporary-public-storage를 쓸 때(전체 화면 스크린샷·DOM 글자가 공개 URL로), Lighthouse 13에서 문서의 budgetPath + performance-budget 예제를 쓸 때(조용히 통과), 업로드만 설정하고 단언을 빼먹을 때(단언 건너뜀, exit 0)."
  install_risk: medium
  cost: "@lhci/cli 0.16.1 설치 6.6초·210MB(323개, Sentry SDK 39MB). 실행 1회 약 10초(모바일 simulate, localhost), devtools 스로틀링 약 21초. 8 URL × 5회 416초, 결과 폴더 81MB"
  evidence: repeated
---

## Current picture

- Lighthouse를 CI에서 여러 번 돌리고 결과를 단언·보관하는 GoogleChrome의 도구다. 레포 Apache-2.0, 별 7,173(Lighthouse 본체 31,299), 커밋 947c579(2026-11-17), npm `@lhci/cli` 0.16.1(2026-11-11)이 `lighthouse` `13.6.0`을 정확히 고정한다. Lighthouse 최신은 13.7.0. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `lhci autorun`은 healthcheck → collect(기본 3회) → assert → upload. 설정이 없으면 `lighthouse:recommended`로 단언만 하고, 업로드는 설정했을 때만, 업로드만 설정하면 단언을 건너뛴다(코드 확인, 실행 확인). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Fieldbook 결과물 8곳(base, 디자인 결과 3벌, Next.js 3벌, chrome-devtools-mcp 데모)을 모바일 simulate·데스크톱·devtools 스로틀링·13.7.0으로 5회씩 26묶음(130회) 쟀다. 로컬에서는 성능 점수 표준편차 0~0.7점, LCP 범위 simulate 최대 9ms(데스크톱 fd 한 번 324ms 제외), devtools 14~37ms. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 점수가 실제 차이를 못 보였다: 첫 화면 JS 289,659B(next-before)와 148,901B(next-after)가 모든 방식에서 100점, 412px 문서 폭 684·682·573px인 디자인 결과가 접근성 100·100·96점, 실제 1,802ms 걸린 렌더 차단 스크립트의 예상 절감이 190~730ms였다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 두 배 번들을 갈라낸 것은 `resource-summary:script:size` 예산(또는 `budgetsFile`)뿐이었다. `lighthouse:recommended`는 두 앱에 같은 실패 4건을 냈다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 가장 중요한 주의점: Getting Started의 첫 설정 `upload.target: 'temporary-public-storage'`는 대표 실행의 HTML 보고서(632,943B, 전체 페이지 스크린샷 412×1305, 필름스트립 8장, 요청 URL 16개, DOM 글자)를 누구나 여는 URL에 올린다(파트너사 Eris Ventures LLC 운영, 3일~5주 보관). 저장소 이름을 알면 `getUrlMap?slug=`도 묻는다(가로채 확인, 실제 전송 없음). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 문서의 Budgets.json 예제(`budgetPath` + `"performance-budget": "error"`)는 Lighthouse 13에서 감사가 없어 290KB가 200KB 예산을 넘는데도 exit 0으로 통과했다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Lighthouse 13 scoring, How to run, Upload and privacy, Telemetry and network, Variance, Score vs reality, Budgets and assertions, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) FE 성능 회귀 게이트로는 점수 대신 사실 예산으로 쓴다: next-before(JS 289,659B)와 next-after(148,901B)는 모바일 simulate·devtools·데스크톱 모두 100점이었고 `lighthouse:recommended`도 같은 실패 4건이었지만, `resource-summary:script:size ≤ 250000`은 before만 실패시켰다. 점수에 들어가지 않는 TTI는 devtools에서 2,818ms 대 2,044ms(−27%)로 갈렸다(5회 중앙값, 3가지 방식으로 반복). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (판정) 레이아웃·상호작용 확인은 맡기지 못한다: 412px에서 문서 폭 684·682·573px인 디자인 결과가 접근성 100·100·96, 권장사항 96이었고 넘침을 짚은 감사가 없었다(Lighthouse 13 기본 설정에 `content-width` 없음, 전체 페이지 스크린샷도 412px로 잘림). 탐색 모드는 클릭하지 않아 취소 뒤 포커스도 볼 수 없다. 같은 한계를 [[axe-core]](Lighthouse 접근성 감사와 같은 axe 4.14 규칙)·[[react-doctor]]·[[vercel-agent-skills]] 리뷰가 보였고, 넘침은 브라우저 QA([[playwright-cli]] 등)로 잡는다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (판정) 성능 인사이트는 원인 요청을 짚는 데 쓰고 절감 숫자는 믿지 않는다: 실제 1,802ms인 `/slow.js`의 렌더 차단 예상 절감이 모바일 simulate 300ms, 데스크톱 190ms, devtools 730ms였다([[chrome-devtools-mcp]] 트레이스 137ms와 같은 방향). 같은 페이지가 simulate 67점, devtools 89점으로 갈렸다(각 5회). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) 반복성은 로컬 고정 조건에서는 충분했다: 130회 동안 같은 대상의 성능 점수는 최대 2점 안, `benchmarkIndex`가 3,654~4,594로 움직여도 점수는 같았다. CI 머신 부하·외부 스크립트·원격 사이트 조건은 재지 않았으니 새 환경에서는 같은 페이지 5회로 편차부터 잰다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (판정) Agentic Browsing 카테고리 점수는 아직 에이전트 친화도 지표로 쓰지 않는다: Vite SPA 4벌은 없는 경로에 HTML을 돌려줘 `/llms.txt`·ARD 매니페스트가 실패(50점), Next.js 3벌은 404라 "해당 없음"으로 100점(2/2)이었다. 카테고리 설명도 "still under development". [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (판정) install_risk medium: 기본 `autorun`은 업로드하지 않고 lhci·Lighthouse의 Node 연결은 `127.0.0.1:5259`뿐이었지만(695회 기록), (1) Getting Started의 첫 설정이 보고서를 공개 저장소에 올리고(끌 수 있음, 문서가 경고) (2) Lighthouse가 띄운 Chrome for Testing 153이 기본 플래그에도 Google 주소(`android.clients.google.com`, `update.googleapis.com`, `accounts.google.com` 등)로 백그라운드 요청을 보내며 (3) Lighthouse가 HOME에 `~/.config/configstore/lighthouse.json`을 쓴다. README 설치 명령은 `npm install -g @lhci/cli@0.16.x`(전역). 주의점 번호: [[cautions-medium-2]] 172번(temporary-public-storage), [[cautions-low-2]] 373번(업로드만 있으면 단언 건너뜀), 374번(`budgetPath` 예제), 375번(Chrome for Testing 요청), 376번(configstore·전역 설치 안내). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## What it is

- 명령: `healthcheck`, `collect`, `assert`, `upload`, `server`, `wizard`, `open`, 그리고 이어 돌리는 `autorun`. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 업로드 대상 세 가지: 기본 `lhci`(직접 띄운 LHCI 서버, `http://localhost:9001/`), `temporary-public-storage`(무료 공개 저장소), `filesystem`(로컬 폴더). 서버 대시보드는 별도 패키지 `@lhci/server`(이번에 띄우지 않음). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `autorun.js`: 단언은 `ciConfiguration.assert`가 있거나 assert·upload 둘 다 없을 때만(없으면 `--preset=lighthouse:recommended`), 업로드는 `ciConfiguration.upload`가 있을 때만. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- lhci는 Lighthouse를 자식 프로세스(`node lighthouse/cli`)로 돌리고, 기본으로 `--headless=new`를 붙인다. Chrome 경로는 `CHROME_PATH`로 준다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 설치: 의존성 트리에 `preinstall`·`install`·`postinstall` 없음(`prepare` 18개는 레지스트리 설치에서 안 돎). `@lhci/cli@0.16.1`만 6.6초, 323개, 210MB. 큰 것: `@sentry` 39MB, `lighthouse` 22MB, `@paulirish/trace_engine` 17MB, `puppeteer-core` 12MB. Lighthouse 13.7.0까지 함께 넣으면 7.2초, 380개, 331MB. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Lighthouse 13 scoring

- 기본값: 모바일(412×823, 배율 1.75) + `simulate` 스로틀링(빠른 환경에서 한 번 로드한 기록으로 느린 4G·4배 느린 CPU를 계산, Lantern). `devtools`는 실제로 늦춘다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 성능 점수 가중치(보고서 JSON): FCP 10, Speed Index 10, LCP 25, TBT 30, CLS 25. TTI·JS 크기는 점수에 직접 들어가지 않는다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 접근성 감사 76개는 axe-core 4.14 규칙(문서 링크 `dequeuniversity.com/rules/axe/4.14/…`). base 앱에서 가중치가 있는 적용 감사는 17개였고, `td-has-header`·`table-fake-caption`은 가중치 0이다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 13.6.0·13.7.0 보고서에 Agentic Browsing 카테고리: `agent-accessibility-tree`, `webmcp-form-coverage`, `webmcp-registered-tools`, `webmcp-schema-validity`, `cumulative-layout-shift`, `llms-txt`(`/llms.txt`), `ard-schema`(`/.well-known/ard.json`, 옛 경로 `/.well-known/ai-catalog.json`). 설명: "This category is still under development and subject to change." Chrome은 `--enable-features=DevToolsWebMCPSupport`로 떴다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 모든 카테고리가 100이면 HTML 보고서가 어두운 테마로 바뀌고 폭죽 효과가 나온다(캡처에서 확인). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## How to run

- 실제로 쓴 래퍼: `env -i` + 가짜 HOME + `TMPDIR` + `CHROME_PATH=<Playwright chromium-1243의 Google Chrome for Testing>` + `GIT_CEILING_DIRECTORIES` + `NODE_OPTIONS=--require net-trace.cjs`. Chrome 디버깅 포트는 `--collect.settings.port=5259`(Lighthouse는 `--port=5259`). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 설정 없이: `lhci autorun --collect.url=http://127.0.0.1:5251/ --collect.settings.port=5259` → 31초, 3회, 단언 실패 6건(`errors-in-console`, `meta-description`, `robots-txt`, `td-has-header`, `unused-javascript`, 경고 `render-blocking-insight`), exit 1. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 반복 측정: `lighthouserc.json`에 URL 8개, `"numberOfRuns": 5`, `"settings": {"port": 5259}`(데스크톱은 `"preset": "desktop"`, 실제 스로틀링은 `"throttlingMethod": "devtools"`), `"upload": {"target": "filesystem", "outputDir": "./reports"}`. 모바일 40회 416초, 데스크톱 40회 412초, devtools 30회 640초. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Lighthouse 13.7.0 단독: `lighthouse <url> --port=5259 --quiet --output=json --output=html --output-path=<name>`, 4 URL × 5회 215초(1회 약 9.7초, 데모 13.6초). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Upload and privacy

- Getting Started의 첫 설정은 `upload: { target: 'temporary-public-storage' }`뿐이다. 가이드와 `docs/services-disclaimer.md`: 링크가 있으면 누구나 볼 수 있음, 운영은 Google이 아닌 Eris Ventures LLC, "public information", 3일~5주 보관. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `isomorphic-fetch`를 가로챈 `lhci upload --target=temporary-public-storage`(저장소 이름 `LHCI_BUILD_CONTEXT__GITHUB_REPO_SLUG=example-org/order-admin`): `GET https://us-central1-lighthouse-infrastructure.cloudfunctions.net/getUrlMap?slug=example-org%2Forder-admin` 뒤 `POST …/saveHtmlReport`(`content-type: text/html`, 632,943B). 실제 전송 없음. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 올라가는 것은 URL마다 대표(중앙값) 실행의 HTML 보고서 하나. 안에 보고서 JSON 전체가 들어 있어 전체 페이지 스크린샷(webp, 412×1305), 필름스트립 8장 + 마지막 화면, 요청 URL 16개, DOM 조각(예제 앱 고객 이름)이 함께 간다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `uploadUrlMap` 기본값 false여도 저장소 이름을 알 수 있으면(`GITHUB_REPOSITORY` 등 환경변수나 github.com git 원격) `getUrlMap`을 묻는다(코드 확인 + 가로채 확인). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 업로드만 설정한 `lhci autorun --collect.url=http://127.0.0.1:5252/ --upload.target=filesystem …`은 단언 없이 `Done running autorun.` exit 0(같은 앱은 recommended 실패 6건). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `filesystem` 대상: 보고서 HTML·JSON과 `manifest.json`(`isRepresentativeRun`, 점수 요약). 기본 이름 `%%HOSTNAME%%-%%PATHNAME%%-%%DATETIME%%`에 포트가 없고 시각은 UTC(`127_0_0_1--2026_12_04_05_48_33.report.html`). `.lighthouseci/`와 출력 폴더에 두 벌, 8 URL × 5회 81MB. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Telemetry and network

- lhci 코드에 텔레메트리 없음. 모든 실행에서 Node 프로세스(lhci, Lighthouse)의 연결은 `127.0.0.1:5259` 695회뿐, DNS 조회 0건. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Lighthouse 오류 보고(Sentry, `sentry.io` DSN)는 기본 꺼짐. TTY에서 처음 실행하면 "May we anonymously report runtime exceptions to improve the tool over time?"를 묻고(20초 무응답이면 false), TTY가 아니거나 `CI`가 있으면 false. 선택을 `~/.config/configstore/lighthouse.json`(`{"isErrorReportingEnabled": false}`)에 저장한다. `--[no-]enable-error-reporting`으로 덮는다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Lighthouse가 띄운 Chrome for Testing 153의 `--log-net-log`(1회): `https://www.google.com/` 21, `https://android.clients.google.com/c2dm/register3` 12, `http://clients2.google.com/time/1/current` 4, `https://accounts.google.com/ListAccounts` 4, `https://www.google.com/async/folae` 4, `https://update.googleapis.com/service/update2/json` 4, `https://android.clients.google.com/checkin` 4. 측정 페이지 URL이 요청 URL에 든 경우 0. 본문은 보지 않았다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 그때 Chrome 플래그에는 `--disable-background-networking`, `--disable-component-update`, `--disable-sync`, `--disable-client-side-phishing-detection`, `--disable-domain-reliability`, `--metrics-recording-only` 등 chrome-launcher 1.2.3 기본값이 모두 있었다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Chrome 임시 프로필은 `TMPDIR`을 줘도 시스템 임시 폴더(`/var/folders/…/T/lighthouse.XXXXXXX.…`)에 생겼고 실행마다 지워졌다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Variance

- 모바일 simulate 5회(13.6.0): base·plain·fd·vas·next-ref·next-before·next-after 성능 100(표준편차 0), FCP·LCP 752~762ms 범위 안에서 대상마다 최대 9ms 차, cdm-demo 66~67(표준편차 0.4), LCP 3,007~3,011ms, TBT 1,454~1,514ms. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 데스크톱 simulate 5회: 7곳 100, FCP·LCP 202~206ms(fd만 202~324ms), cdm-demo 88~90(표준편차 0.7). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 모바일 devtools 5회(6곳): base·plain 99, Next 3벌 100, cdm-demo 89. FCP 범위 14~42ms. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 13.7.0 모바일 simulate 5회: base 100(LCP 751~753ms), next-before 100(TBT 3~6ms), next-after 100(TBT 4~5ms), cdm-demo 66~67(TBT 1,454~1,517ms). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `benchmarkIndex`는 실행마다 3,654~4,594로 움직였다. `runWarnings` 0. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (추정) 편차가 작은 이유는 같은 맥의 localhost 페이지, 외부 스크립트 없음, 빠른 CPU다. LHCI troubleshooting 문서는 느린·버스트 CI 머신, 외부 의존성, 무작위 동작을 편차 원인으로 든다. CPU 부하 실험은 하지 않았다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Score vs reality

- nextjs-skills 세 앱(5회 중앙값): JS 전송 148,369 / 289,659 / 148,901B, 성능 100 / 100 / 100(세 방식 모두), TTI simulate 1,536 / 1,648 / 1,537ms, TTI devtools 2,039 / 2,818 / 2,044ms, TBT devtools 15 / 49 / 14ms, `bootup-time` 122 / 161 / 120ms, `unused-javascript` 30,307 / 138,506 / 30,307B. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `lighthouse:recommended` 단언은 next-ref·before·after에 같은 4건(`td-has-header`, `unused-javascript`, 경고 `legacy-javascript-insight`, `render-blocking-insight`). `unused-javascript`가 `maxLength: 0`이라 줄어든 것을 구분하지 못한다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 디자인 결과(Playwright 412px 문서 폭 / Lighthouse 접근성): base 412 / 100, plain 573 / 96(`color-contrast`), fd 684 / 100, vas 682 / 100. 권장사항은 모두 96(favicon 404). `viewport-insight`·`meta-viewport` 통과. 전체 페이지 스크린샷은 412px 폭으로 잘린다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- cdm-demo(`/slow.js` 실제 1,802ms): 모바일 simulate 67점·FCP 1,055ms·LCP 3,011ms·TBT 1,454ms·예상 절감 300ms, 데스크톱 89점·503·955·221ms·190ms, devtools 89점·2,939·3,019·0ms·730ms. [[chrome-devtools-mcp]] 트레이스(스로틀링 없음)는 LCP 2,302ms·137ms. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (추정) simulate FCP 1,055ms가 `/slow.js` 실제 시간보다 짧은 것은 계산 모델이 서버 대기 1.8초를 그대로 옮기지 않기 때문으로 보인다(계산 코드 미확인). 450ms 루프는 simulate에서 4배로 계산돼 TBT 1,454ms, devtools에서는 FCP 전에 끝나 TBT 0ms. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Agentic Browsing: Vite 4벌 50점(`llms-txt` "File is missing a required H1 header", `ard-schema` "Malformed JSON in manifest: SyntaxError: Unexpected token '<'"), Next.js 3벌·데모 100점(404라 notApplicable). SEO도 Vite는 82(`robots-txt`, `meta-description`). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Budgets and assertions

- 단언 형식: `"<감사 id>": ["error"|"warn", {minScore|maxNumericValue|maxLength, aggregationMethod}]`, 카테고리는 `categories:<id>`, 자원은 `resource-summary:<종류>:size|count`(바이트). 옵션이 없으면 `{"aggregationMethod": "optimistic", "minScore": 1}`. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `optimistic`은 5회 중 가장 좋은 값으로 판정한다(`interactive` found 1645.18 = 5회 최솟값). 편차가 큰 환경에서 `median`과 비교하지는 않았다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `budgetsFile`(`[{"path": "/*", "resourceSizes": [{"resourceType": "script", "budget": 200}], "timings": [{"metric": "interactive", "budget": 1600}]}]`)은 LHCI가 단언으로 바꿔 Lighthouse 13에서도 동작: next-before `interactive` 1645 > 1600, `resource-summary.script.size` 289659 > 204800, exit 1. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 문서 "Budgets.json" 예제(`collect.settings.budgetPath` + `"performance-budget": "error"`)는 next-before에서 `All results processed!` exit 0. 보고서에 `budgetPath`도 `performance-budget` 감사도 없었다. `assertions.js`가 `performance-budget`을 따로 처리(`getBudgetAssertionResults`)해 결과가 없으면 아무것도 내지 않는다. 철자가 틀린 감사(`largest-contentful-pain`)는 `"largest-contentful-pain" is not a known audit.`으로 실패한다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `lighthouse:recommended`: 성능 밖 감사는 만점, 성능 기회 항목은 0개, 지표는 90점 아래면 경고(문서). 8곳에 4~9건, 가중치 0인 `td-has-header`도 실패로 잡아 접근성 100점과 어긋났다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Limits and gotchas

- `@lhci/cli` 0.16.1은 Lighthouse 13.6.0 고정이라 13.7.0은 따로 설치해 돌렸다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `vite preview`처럼 없는 경로에 `index.html`을 돌려주는 서버는 `robots-txt`·`llms-txt`·`ard-schema`에서 깎인다. favicon 404는 `errors-in-console`. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- git 해시를 못 찾으면 temporary-public-storage 업로드 뒤 GitHub 상태 체크 단계에서 `Unable to determine current hash with \`git rev-parse HEAD\``로 멈춘다(업로드는 이미 끝남). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- `staticDistDir` 모드는 자체 정적 서버를 띄운다. 이번에는 배정 포트를 지키려고 쓰지 않고 `collect.url`로 직접 띄운 서버를 쟀다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Security and privacy

- temporary-public-storage는 화면 스크린샷·DOM 글자·요청 URL을 공개 URL로 보낸다. 사내 화면에는 `filesystem`이나 직접 띄운 `lhci` 서버. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Chrome 자체가 Google 주소로 백그라운드 요청을 보낸다(Chrome for Testing 153, 일반 Chrome은 재지 않음). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- Lighthouse가 HOME에 configstore 파일을 쓴다. lhci 실행에서는 늘 `isErrorReportingEnabled: false`. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (문서 기준) `collect.method=psi`는 PageSpeed Insights API로 측정해 URL을 Google로 보내고 키가 필요하다. 실행하지 않았다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Use cases

- 에이전트가 의존성을 바꾼 뒤 번들 회귀 게이트(해 봄): `resource-summary:script:size`, `unused-javascript`, TTI 예산. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 같은 조건 전후 비교 보고서(해 봄): `filesystem` + `manifest.json` 대표 실행. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 스로틀링 방식 비교로 서버 대기·렌더 차단 가르기(해 봄): 데모 67점 대 89점. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] as-is/to-be 화면을 같은 설정으로 5회씩 재 JS·요청 수·TBT 차이를 남긴다. 업로드는 `filesystem`. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- (아이디어) 에이전트 확인 단계에서 점수 대신 `assertion-results.json`의 실패 감사 ID를 읽게 하고, 레이아웃·포커스는 Playwright 확인과 함께 둔다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Related

- [[chrome-devtools-mcp]]: 같은 데모 페이지의 성능 트레이스(예상 절감 137ms)와 비교했다. 그 서버의 `lighthouse_audit` 도구도 Lighthouse를 부른다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- [[nextjs-skills]]: `next-bundle-optimizer` 전후 앱(−44%)을 Lighthouse로 다시 쟀다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- [[react-doctor]]: 점수 100과 실제 품질이 어긋나는 같은 문제. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- [[axe-core]]: Lighthouse 접근성 감사의 규칙 엔진(axe 4.14). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- [[vercel-agent-skills]], [[anthropic-skills]]: 디자인 결과(vas, fd)를 쟀다. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- [[playwright-cli]], [[playwright-test]]: 넘침·포커스 같은 동작은 브라우저 QA 쪽. [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
