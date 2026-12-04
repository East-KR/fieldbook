---
name: react-doctor
description: React Doctor(millionco/react-doctor). oxlint 위에 규칙 907개를 얹은 React 정적 분석 CLI(`npx react-doctor`)와 에이전트 스킬 4개(react-doctor, improve-react, performance, improve-threejs). 점수가 서버(react.doctor/api/score)에서 매겨지고 기본 실행 때 무엇이 나가는지, Fieldbook React 결과물 78벌에 돌린 지적·오탐(19건 중 8건), 심은 버그를 얼마나 잡는지, /doctor·improve-react 하위 세션 결과(점수 100이 접근성은 더 나빴음), headless 런타임 trace(`scan --cdp`), `install`이 쓰는 훅·워크플로를 볼 때 읽는다.
aliases: ["React Doctor", "react-doctor", "리액트 닥터", "millionco/react-doctor", "react.doctor", "improve-react", "/doctor", "oxlint-plugin-react-doctor", "eslint-plugin-react-doctor", "@react-doctor/core", "@react-doctor/api", "improve-threejs"]
metadata:
  type: tool
  repo: millionco/react-doctor
  homepage: https://react.doctor
  license: none
  tags: [AI×FE, 에이전트 스킬, React, 코드 리뷰, 접근성, 개인정보]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-react-doctor, 2026-12-04-axe-core, 2026-12-04-lighthouse-ci]
  goals: [code-review, framework-skills]
  use_when: "에이전트가 쓴 React 코드에서 흔한 실수(effect로 파생 상태 복사, 의존성 누락, effect 안 fetch, 컴포넌트 안 컴포넌트, 인덱스 key)를 빠르게 거를 때(안티패턴 9개 중 7개, 86벌 36.4초). 감사와 실행을 나누고 싶을 때 improve-react(계획서를 스킬 없는 세션이 실행해 포커스·건수 알림이 실제로 고쳐짐)."
  avoid_when: "점수를 품질 지표로 쓰려 할 때(100점 결과가 91점 결과보다 키보드 접근성이 나빴고, 앱 코드 지적 19건 중 8건이 실제 문제 아님). 로직·CSS·레이아웃 버그 확인(QA 실험대 0/5, 390px 넘침 0/2)을 맡길 때. 사내 코드에 기본 옵션 그대로 돌릴 때(진단·SHA·저장소 이름이 점수 API로)."
  install_risk: medium
  cost: "CLI 로컬 설치 12초·203MB, 작은 앱 1벌 1초 안쪽(86벌 36.4초), /doctor 세션 222.0초·87,391토큰(+2턴 46.2초), improve-react 감사 489.1초·123,403토큰, 계획 실행 210.7초·88,947토큰(각 1회)"
  evidence: one-run
---

## Current picture

- millionco(Million Software)의 React 정적 분석 CLI와 에이전트 스킬 묶음이다. 한 줄 소개 "Your agent writes bad React. This catches it", 별 15,279(2026-12-04), 커밋 04648c5, npm `react-doctor` 0.9.23. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- CLI는 oxlint와 `oxlint-plugin-react-doctor`로 규칙 907개(기본 error 217·warn 471·off 219, design 태그 112)를 돌리고 Socket.dev 공급망 조회를 더한다. 0~100점은 로컬이 아니라 `https://www.react.doctor/api/score`가 매긴다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 기본 실행 때 Socket.dev(의존성 purl), 점수 API(진단 목록·경로·줄·커밋 SHA, GitHub 원격이면 저장소 이름), Axiom(실행 기록)으로 요청이 나간다. `REACT_DOCTOR_NO_TELEMETRY=1`은 Axiom만 끄고 점수 API는 남긴다. `--no-score --no-supply-chain`에서 외부 요청 0건. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- Fieldbook의 order-admin 결과물 86벌(React 78벌)에 돌리니 17벌에서 27건이었다. 앱 코드 지적 19건 중 11건이 맞았고(사소 2 포함) 8건은 실제 문제가 아니었다(`prefer-tag-over-role` 6건 등). 앱 밖 파일(QA·확인 스크립트) 지적이 8건 더 있었다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 심은 버그: QA 실험대 0/4(+포커스 0), nextjs-skills 버그 앱 1/3, 무거운 라이브러리 2/3, 시간대 버그 0/1, 390px 넘침 0/2, 직접 만든 React 안티패턴 7/9(점수 58). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 스킬 세션(같은 모델 흉내, 각 1회): `/doctor`는 경고 1건을 고치지 않기로 판단하고 포커스 문제를 짚었으며 개발자 답 뒤 `<search>`로 바꿔 91→100. improve-react 감사가 쓴 계획을 스킬 없는 세션이 실행해 취소 뒤 포커스가 TABLE로, 건수에 `role="status"`가 붙었다(점수 91 그대로). 셋 다 390px 넘침(573/390)은 남았다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 가장 중요한 주의점: 상위 저장소 `.gitignore`에 걸린 폴더는 "Scanned 0 files"인데 100점·"No issues found!"·`complete: true`가 나온다. 그리고 점수는 규칙에 걸린 개수에 가까워 실제 품질과 어긋날 수 있다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 라이선스는 "Modified MIT"(AI 학습·파인튜닝·평가 데이터로 쓰기와 호스팅 판매는 사전 서면 허락 필요)인데 README 끝에는 "MIT-licensed", GitHub 표시는 NOASSERTION이다. 그래서 frontmatter license는 none으로 두었다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, How to run, Network and data, Observed results, Skill sessions, Runtime scan, Install command, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 에이전트가 쓴 React의 흔한 실수를 거르는 결정적 체크로는 쓸 만하다: 직접 만든 안티패턴 9개 중 7개(파생 상태 effect, 의존성 누락, effect 안 fetch, 안쪽 컴포넌트, 키보드 없는 클릭 div, 숫자 `&&`, 인덱스 key)를 잡았고 86벌을 36.4초에 돌렸다(1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- (판정) 점수를 목표로 삼지 않는다: `/doctor` 결과(100점)는 취소 뒤 포커스가 BODY였고 improve-react 계획 실행 결과(91점)는 TABLE이었다. 디자인 결과의 감점은 전부 `prefer-tag-over-role`인데 aria snapshot은 바꾸기 전후가 같았다(1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- (판정) 동작·레이아웃 확인은 대신하지 못한다: QA 실험대의 로직·CSS 버그와 포커스 0/5, 디자인 결과 두 벌의 390px 넘침 0/2였다. 같은 실험대에서 브라우저를 쓴 [[playwright-cli]] 기준선 세션은 5/5였으니, 브라우저 확인과 짝으로 쓴다. 정적으로 넘침을 놓친 점은 [[vercel-agent-skills]] web-design-guidelines 리뷰와 같다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (판정) 스킬 중에는 improve-react의 감사→계획서가 가장 쓸모 있었다: 스캐너 밖 접근성 문제 7건을 짚었고, 계획서만 받은 스킬 없는 세션이 그대로 실행해 headless로 확인한 수정이 나왔다(489.1초 + 210.7초, 1회). 더 싼 모델로 실행되는지는 보지 않았다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- (판정) install_risk medium: 기본 실행이 진단·SHA·저장소 이름을 점수 API로, 의존성을 Socket.dev로, 실행 기록을 Axiom으로 보내지만 `--no-score --no-supply-chain`으로 모두 끌 수 있고 소스 본문은 보내지 않는다. `install --yes`는 프로젝트에 CI 워크플로·git 훅·devDependency를 넣고 Stop 훅은 경고 하나에도 종료를 막는다. 주의점 번호: [[cautions]] 27번(점수 API 전송, 주의점 등급은 high), [[cautions-medium-2]] 157번(`install --yes`), 158번(실행 때 받는 프롬프트), [[cautions-low-2]] 334번(0개 파일 100점), 335번(npx 캐시·`/tmp` 출력), 336번(라이선스). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## What it is

- 모노레포 `packages/`: `react-doctor`(CLI), `core`, `api`(`@react-doctor/api`, 텔레메트리 없음), `oxlint-plugin-react-doctor`, `eslint-plugin-react-doctor`, `evals`, `fuzz`. 루트 `action.yml`은 GitHub Action. 클론 101MB. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 규칙 분류별 수(`rules list`): Bugs 497(error 178·warn 266·off 53), Performance 136(8·105·23), Maintainability 116(3·17·96), Accessibility 102(10·50·42), Security 56(18·33·5). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 명령: 기본 스캔, `design`(design 태그 규칙만, 점수에 안 들어감), `scan <url>`(Chrome DevTools trace), `why <file:line>`, `install|setup`, `ci`, `rules list|explain|disable|set|category|ignore-tag`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 점수 등급: 75 이상 Great, 50 이상 OK(`SCORE_GOOD_THRESHOLD`, `SCORE_OK_THRESHOLD`). 경고 1건(`prefer-tag-over-role`)인 앱이 91, 안티패턴 앱(12건)이 58 Critical이었다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `--scope changed|lines|contextual|files`와 `--baseline <report.json>`로 바뀐 부분이나 새 지적만 볼 수 있다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Skills

- 공개 스킬 `skills/` 4개: `react-doctor`(변경 뒤 `npx react-doctor@latest --verbose --scope changed`로 점수 회귀 확인, `/doctor`면 원격 플레이북을 curl로 받아 따름), `improve-react`(읽기 전용 감사, `plans/NNN-*.md` 계획서), `performance`(`scan <url>`, `disable-model-invocation: true`), `improve-threejs`(R3F·Three.js). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `.agents/skills/`(`.claude`는 심볼릭 링크)에 기여자용 스킬 12개(`deslop`, `ship`, `run-parity`, `rule-writing` 등)가 있고, `npx skills add millionco/react-doctor --list`는 16개를 보여 준다. `ship`은 커밋·push·PR 열기까지 한다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `/doctor` 원격 플레이북 `https://www.react.doctor/prompts/react-doctor-agent.md`(14,919B, 2026-12-04 받음): 버전 고정, 규칙별 `https://www.react.doctor/prompts/rules/<plugin>/<rule>.md` 받기, 기본은 working tree만 고치고 커밋·push·GitHub 산출물 없음, PR 모드는 명시할 때만. 스스로 "Updating the prompt at its source updates every agent on its next fetch"라고 한다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 규칙 프롬프트 `prefer-tag-over-role.md`는 "Evidence-required risk", 필요한 증거로 source code·rendered UI·accessibility audit를 적고 "The diagnostic proves only that the detector's modeled source pattern matched"라고 한다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- improve-react의 하드 규칙: "Never modify source code", `--fix`·포매터·설치 금지, 계획은 자기완결, 비대화형이면 상위 3~5개를 기본 선택. 변형으로 `quick`/`deep`, `plan`, `execute <plan>`(격리 워크트리에서 실행자 서브에이전트), `reconcile`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## How to run

- 고정 설치: `npm install --ignore-scripts react-doctor@0.9.23`(12초, node_modules 203MB, 설치 스크립트 없음). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 네트워크 없이: `react-doctor --verbose --no-score --no-supply-chain --output-dir <프로젝트 안 폴더>`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 스킬만 프로젝트에: `npx -y skills@1.9.1 add millionco/react-doctor --agent claude-code --skill react-doctor --skill improve-react -y`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 회귀 확인: `react-doctor --verbose --scope changed --base HEAD --include-untracked --no-score`(A 결과에서 0건). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 런타임 trace를 headless로: headless Chrome을 `--remote-debugging-port`로 띄우고 `react-doctor scan <url> --cdp http://127.0.0.1:<port> --format json --trace-out <path>`. CLI가 `process.stdin.isTTY`를 요구해 pty로 감싸고 Enter를 보냈다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Network and data

- 기본 실행(base): `firewall-api.socket.dev/purl/pkg:npm/...` GET 4건(react, react-dom, vite, @vitejs/plugin-react), `www.react.doctor/api/score` POST 1건(gzip 197B, 진단 0건), `api.axiom.co/v1/metrics`(7,507B)·`/v1/traces`(6,581B) POST(로컬에서 막음). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 점수 요청 본문: `diagnostics`(plugin, rule, severity, title, message, help, line, column, offset, length, category, filePath), `repo`(GitHub 원격의 owner/name), `sha`, `framework`, `reactVersion`, `sourceFileCount`, `defaultBranch`, `doctorVersion`, `runId`. `fileContext` 등 코드 맥락은 빼고 경로는 scrub한다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 끄는 방법 비교(캐시 끔): `REACT_DOCTOR_NO_TELEMETRY=1` → Socket.dev·점수 API 나감, Axiom 안 나감. `--no-score`(=`--no-telemetry`) → Socket.dev만. `--no-score --no-supply-chain` → 0건. 설정 `{"noScore": true}` → 점수 API는 안 나가고 Axiom은 나감. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- (코드 기준, 실행 안 함) GitHub 원격이 있고 CI가 아니면 `gh api graphql`로 `viewerPermission`을 조회해 점수 요청에 넣는다(`GH_PROMPT_DISABLED=1`). 실행 때는 `gh`를 PATH에서 뺐다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 공식 Data use 문서(2026-08-29 갱신)는 Sentry·Axiom 텔레메트리와 `REACT_DOCTOR_NO_TELEMETRY=1`을 설명하지만 점수 API는 다루지 않는다. CLI에는 Axiom 수집 전용 토큰이 박혀 있다(문서도 "ingest-only credential"이라고 적음). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 공유 링크(`https://react.doctor/share?p=<이름>&s=<점수>...`)는 URL만 출력하고 올리지 않는다. 기본 출력 폴더는 `/tmp/react-doctor-<uuid>`, 캐시는 `node_modules/.cache/react-doctor`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Observed results

- 실험대 다섯 벌 점수: base 100, 기준선(과제 1+2) 100, 디자인 스킬 없음 91(`prefer-tag-over-role` 1, `src/App.jsx:74`), 디자인 frontend-design 100, QA 실험대 100(0건). `design` 모드는 다섯 벌 모두 0건. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- QA 실험대 첫 실행은 "Scanned 0 files", 100점: 앱에 `.git`이 없고 상위 Fieldbook 저장소 `.gitignore`의 `work/*`에 걸렸다. JSON은 `sourceFileCount: 0`, `complete: true`. 저장소 밖 복사나 `git init` 뒤 7파일, 0건. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 위키 결과물 86벌(`--json --no-score`, 36.4초): Angular·Vue 8벌은 `reactDetected: false`, React 78벌 중 17벌에서 27건. 많이 나온 규칙: `prefer-tag-over-role` 6, `no-fetch-response-used-without-status-check` 3, `no-array-find-result-member-access-without-guard` 3. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 지적 판정(27건): 실제 문제 9(하이드레이션 분기, lodash 전체 import, moment, effect 안 fetch 두 곳×규칙 3개), 맞지만 사소 2(`only-export-components`), 앱 밖 파일 8, 문제 아님 8(`prefer-tag-over-role` 6, `<dialog onClick>` 1, `use(browser())` 뒤 `window` 1). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- headless 확인: `<div role="search">`와 `<search>`의 aria snapshot이 둘 다 `- search "검색 조건":`. taste-skill의 `<dialog onClick>`은 Enter로 열리고 Esc로 닫힘. emilkowalski-skills의 effect fetch는 API를 500으로 바꾸자 "is not valid JSON" pageerror 4번(평소 0). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 안티패턴 앱(9개): 7개를 12건으로 잡음(점수 58 Critical). 놓친 것: `find()`로 꺼낸 객체를 고치고 같은 배열을 `setOrders(orders)`(규칙 `no-mutate-then-set-or-return-same-reference`가 켜져 있는데 안 걸림), 사용자 입력 `dangerouslySetInnerHTML`(`dangerous-html-sink` 켜져 있는데 안 걸림, `no-danger`는 기본 off). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- nextjs-skills 앱: 버그 앱에서 하이드레이션 분기(error) 1/3(상세 화면 TypeError, Server Action 필드 이름 못 잡음), 무거운 앱에서 `no-full-lodash-import`·`no-moment` 2/3(xlsx 못 잡음), A 수정 결과의 `use(browser())` 뒤 `window` 읽기에 error(오탐). mattpocock-skills 시간대 버그 앱 0건. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 같은 Fieldbook 코퍼스(React + Vite 61벌, 서로 다른 코드 29벌)에 [[axe-core]]를 돌리니 WCAG 태그 0건이 26벌이었다. 정적 분석과 런타임 규칙 엔진 모두 취소 뒤 포커스와 390px 넘침을 못 잡았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- "점수를 목표로 삼지 않는다"와 같은 방향의 근거: Lighthouse 13 접근성 점수도 412px 넘침(684·682px) 화면에 100이었고, 가중치 0인 `td-has-header`는 점수에서 빠지면서 `lighthouse:recommended` 단언에서는 실패로 잡혀 점수와 단언이 엇갈렸다([[lighthouse-ci]]). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Skill sessions

- 하위 세션은 Agent 도구로 띄운 같은 모델(Claude Opus 5.5) 흉내이고 각 1회다. 대상은 디자인 과제 스킬 없는 결과(91점), 스킬은 skills CLI로 프로젝트에만 설치. 세션 규칙에 `REACT_DOCTOR_NO_TELEMETRY=1`을 붙이라고 적었다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- A(`/doctor ... 고칠 수 있는 문제는 고쳐 주세요`): 원격 플레이북·규칙 프롬프트를 curl로 받고, Vite 8 기본 빌드 대상(Chrome 111, Safari 16.4)이 `<search>` 지원보다 낮다며 고치지 않음. 코드를 읽고 취소 뒤 포커스가 body로 가는 문제를 짚음. 222.0초, 도구 19번, 87,391토큰. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- A 2턴(개발자 답 "최신 크롬만 써요, `<search>`로 바꿔 주세요"): 2줄 바꾸고 재검사 100점, 46.2초, 도구 7번(누적 26, 94,654토큰). 답이 다른 에이전트를 거쳐 왔다고 밝히고 진행. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- B(시니어 감사 요청): improve-react를 골라 읽기 전용으로 8건 표(스캐너 1, 스캐너 밖 7: 취소 뒤 포커스, 건수 알림 없음, `Input`이 호출부 `id` 덮어씀 등), 계획서 4개+README 407줄, `<search>` 계획은 BLOCKED. 489.1초, 도구 26번, 123,403토큰. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- C(스킬 없이 "plans/README.md 순서대로 TODO 실행"): 001·002·004 적용(src +19/−10, `flushSync` + `<table tabIndex={-1}>`, `role="status"`, `id ?? useId()`), 브라우저 확인이 남은 001·002는 IN PROGRESS로 둠. 점수 91 그대로. 210.7초, 도구 33번, 88,947토큰. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- headless 비교(ab_check + 포커스 확인): 취소 확정 뒤 포커스 plain BODY, A BODY, C TABLE(다음 Tab "주문일" 정렬). 닫기·Esc 뒤 복원은 셋 다 정상, 콘솔 경고 없음, 390px 넘침 셋 다 573/390. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- A·B가 거의 동시에 `npx react-doctor@latest`를 받으며 공용 `~/.npm/_npx/81e833f6d16d6127`(198MB)이 `eslint-visitor-keys/lib` 없이 깨졌다. 두 세션 모두 버전 고정 + 프로젝트 안 npm 캐시로 우회. 동시 실행 탓으로 보고 지웠다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Runtime scan

- `scan --cdp`가 headless Chrome에서 동작했다. dev 서버: `reactBuildType: development`, `nativeReactTracks: true`, 상호작용 3건(최악 32ms), 컴포넌트 렌더(Button 31회 등), trace 633KB. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 프로덕션 빌드(`vite preview`)에서는 "React component timings were unavailable. Production builds require react-dom/profiling." 경고와 함께 컴포넌트 정보가 비었다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 런타임 스캔의 요청은 로컬 CDP(`127.0.0.1`)뿐이었다(텔레메트리 끄고 실행). 녹화 중 페이지에 보라색 렌더 테두리와 "Button ×5" 같은 이름표가 그려진다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Install command

- `install`은 PATH 바이너리(claude, codex, cursor, droid, gemini, copilot, opencode, pi)와 HOME 설정 폴더로 에이전트를 감지하고, `--yes`면 감지된 전부에 설치한다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `install --yes --agent-hooks`(14초)가 쓴 것: `.claude/skills/react-doctor/`, `package.json` 스크립트 `"doctor": "npx react-doctor@latest"`, devDependency `react-doctor ^0.9.23`(node_modules 39MB→233MB), `.github/workflows/react-doctor.yml`(`pull-requests`·`issues`·`statuses: write`, `millionco/react-doctor@v2`), `.git/hooks/pre-commit`, `.claude/settings.json` Stop 훅 + `.claude/hooks/react-doctor.mjs`, HOME의 `Library/Preferences/react-doctor-nodejs/config.json`. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- Stop 훅은 `--scope changed --include-untracked --blocking warning --no-score`로 검사해 0이 아니면 `{"decision":"block"}`과 "fix the regressions before finishing. For confirmed issues that cannot be fixed now, create GitHub issues ..." 메시지를 낸다. 로컬 바이너리가 없으면 `npx --yes react-doctor@latest`. 실제 Claude Code에서 돌리지는 않았다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- pre-commit 훅은 `--staged --blocking warning`으로 검사하고 실패해도 출력만 하고 커밋을 막지 않는다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Limits and gotchas

- 상위 git 저장소의 `.gitignore`에 걸린 폴더 → 0파일 검사, 100점, "No issues found!". 검사 파일 수(`Scanned N files`, `sourceFileCount`)를 꼭 본다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `prefer-tag-over-role`은 `<div role="search">`에도 걸려 점수를 깎지만 접근성 트리는 같다. Vite 8 기본 빌드 대상에서는 `<search>`가 오히려 지원 밖일 수 있다(A 세션 판단). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 앱 코드가 아닌 스크립트(`qa-out/*.mjs`, `checks/*.check.*`)와 측정 결과(`out/**/report.json`)도 검사 대상이 된다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 공용 npx 캐시를 쓰는 `npx react-doctor@latest`를 에이전트 둘이 동시에 받으면 캐시가 깨질 수 있다(관찰 1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Security and privacy

- 기본 실행의 외부 전송(Socket.dev, 점수 API, Axiom)과 끄는 법은 Network and data 참고. 소스 본문은 보내지 않는다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- `/doctor`와 improve-react는 실행 때마다 react.doctor의 원격 프롬프트를 받아 따른다. 레포 밖에서 지시가 바뀔 수 있다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 라이선스의 AI 학습·평가 데이터 사용 제한은 이 도구를 실행하는 것과는 별개지만, 소스를 데이터셋으로 쓰려면 허락이 필요하다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Use cases

- 에이전트 작업 끝의 오프라인 회귀 확인(`--scope changed --no-score --no-supply-chain`), 해 봤다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- improve-react로 감사·계획서를 쓰고 다른 세션이 실행, 해 봤다(같은 모델). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 여러 결과물을 한 번에 훑는 첫 거름망(78벌 36초), 해 봤다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- (아이디어) as-is/to-be 화면의 같은 상호작용을 Playwright로 재생하며 `scan --cdp`로 렌더 횟수·상호작용 시간 비교. to-be 쪽 하나만 떠 봤다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Related

- [[vercel-agent-skills]] — react-best-practices는 비슷한 규칙을 모델이 읽는 문서로 준다(`rendering-conditional-render` 같은 이름). web-design-guidelines 리뷰도 포커스는 짚고 390px 넘침은 놓쳤다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[playwright-cli]] — 같은 QA 실험대에서 브라우저를 쓴 기준선이 5/5, React Doctor CLI는 0/5. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[taste-skill]], [[nextjs-skills]], [[emilkowalski-skills]], [[shadcn-skills]], [[tanstack-intent]] — 이 노드의 오탐·정탐 판정에 쓴 결과물의 출처. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[oxlint]], [[socket-dev]], [[millionco]]. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- [[trailofbits-skills]] — 같은 "일부만 보고도 성공 보고" 함정(Semgrep `run-scans.sh` 글롭, [[cautions]]의 패턴 줄).
