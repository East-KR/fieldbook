---
name: 2026-12-04-react-doctor
description: "원문 글: React Doctor로 에이전트가 짠 React 78벌을 검사해 봤어요. 규칙 907개로 React 코드를 훑어 0~100점을 매기는 CLI와, 그 결과를 근거로 에이전트에게 점검·수정·개선 계획을 시키는 스킬 묶음이에요."
metadata:
  type: "article"
  title: "React Doctor로 에이전트가 짠 React 78벌을 검사해 봤어요"
  date: "2026-12-04"
  repo: "millionco/react-doctor"
  tags: ["AI×FE", "에이전트 스킬", "React", "코드 리뷰", "접근성", "개인정보"]
  reading_minutes: 26
  byline: "github.com/millionco/react-doctor 읽는 데 26분 react-doctor 0.9.23 · 커밋 04648c5"
  human_page: "../../site/2026-12-04-react-doctor.html"
---

# React Doctor로 에이전트가 짠 React 78벌을 검사해 봤어요

규칙 907개로 React 코드를 훑어 0~100점을 매기는 CLI와, 그 결과를 근거로 에이전트에게 점검·수정·개선 계획을 시키는 스킬 묶음이에요.

## 세 줄 요약

- millionco/react-doctor는 oxlint 위에 규칙 907개(기본으로 켜진 것 688개)를 얹은 React 정적 분석 CLI와 에이전트 스킬 4개(react-doctor, improve-react, performance, improve-threejs)예요. 점수는 내 컴퓨터가 아니라 react.doctor 서버가 매겨서, 기본 실행 때마다 진단 목록과 커밋 SHA가 나가고 원격이 GitHub이면 저장소 이름도 같이 나가요.
- Fieldbook에 쌓인 React 결과물 78벌에 돌리니 17벌에서 27건이 나왔어요. 앱 코드에 대한 지적 19건 중 8건은 headless로 확인해 보니 실제 문제가 아니었어요. QA 실험대에 심어 둔 버그 4개는 하나도 못 잡았고, 일부러 넣은 React 안티패턴은 9개 중 7개를 잡았어요.
- 스킬은 점수보다 판단이 쓸 만했어요. `/doctor` 세션은 남은 경고 1건을 "고치면 손해"라며 그냥 뒀고, improve-react 감사가 쓴 계획을 다른 세션이 그대로 실행하자 취소 뒤 포커스 문제가 실제로 고쳐졌어요(점수는 91 그대로). 세 세션 모두 390px 가로 넘침은 보지 못했어요.

스킬 4묶음은 "검증"이 주제예요. 에이전트가 쓴 코드를 무엇으로 확인하느냐가 궁금했는데, React Doctor는 한 줄 소개부터 그 질문에 답하려는 도구예요. "Your agent writes bad React. This catches it." 별은 15,279개(2026-12-04)이고, 스킬 레포로도 소개되지만 실체는 결정적으로 도는 CLI이고 스킬은 그 CLI를 에이전트 작업 흐름에 끼워 넣는 역할이에요.

그래서 이번에는 스킬만 따로 보지 않고 CLI 자체를 먼저 재 봤어요. Fieldbook에는 같은 주문 조회 화면을 여러 스킬로 고친 결과물이 80벌 넘게 쌓여 있어요. 기준선 과제 결과, 디자인 과제 결과, 버그를 심어 둔 QA 실험대까지 정답을 아는 앱들이에요. 여기에 React Doctor를 돌리면 이 도구가 무엇을 잡고 무엇을 놓치는지, 점수가 실제 품질과 얼마나 맞는지 볼 수 있어요. 그다음 스킬을 준 하위 세션에게 디자인 과제의 스킬 없는 결과를 고치게 하고, 전후 점수와 화면 동작을 비교했어요.

## CLI 하나와 스킬 넷, 점수는 서버에서

CLI는 `npx react-doctor@latest`로 실행해요. 프로젝트를 훑어 Next.js, Vite, React Native, Expo, TanStack 같은 프레임워크를 알아내고, oxlint와 자체 플러그인(`oxlint-plugin-react-doctor`)으로 규칙을 돌려요. 여기에 의존성 공급망 검사(Socket.dev 조회)와 유지보수성 검사가 붙어요. `rules list`로 세어 보니 규칙이 907개였고 기본 설정에서 error 217개, warn 471개, off 219개였어요. 디자인 태그가 붙은 112개는 일반 검사에서는 대부분 꺼져 있고 `react-doctor design`으로 따로 돌려요.

| 분류 | 규칙 수 | error / warn / off |
| --- | --- | --- |
| Bugs | 497 | 178 / 266 / 53 |
| Performance | 136 | 8 / 105 / 23 |
| Maintainability | 116 | 3 / 17 / 96 |
| Accessibility | 102 | 10 / 50 / 42 |
| Security | 56 | 18 / 33 / 5 |

검사 결과는 0~100점으로 나와요(75 이상 Great, 50 이상 OK). 그런데 이 점수는 로컬에서 계산하지 않아요. `packages/core/src/request-score.ts`를 보면 진단 목록을 gzip해서 `https://www.react.doctor/api/score`로 POST하고, 서버가 돌려준 점수를 보여 줘요. `--no-score`를 주면 점수 자체가 없어요. 이 밖에 브라우저에서 상호작용 하나를 기록하는 `scan <url>`(Chrome DevTools trace), GitHub Action을 까는 `ci install`, 스킬과 훅을 까는 `install`이 있어요.

스킬은 레포의 `skills/`에 4개가 있어요.

| 스킬 | 에이전트에게 시키는 일 |
| --- | --- |
| `react-doctor` | "After making React code changes: Run `npx react-doctor@latest --verbose --scope changed` and check the score did not regress." 사용자가 `/doctor`라고 하면 `https://www.react.doctor/prompts/react-doctor-agent.md`를 curl로 받아 그 플레이북(scan → triage → fix → validate)을 따르게 해요. |
| `improve-react` | 시니어 React 엔지니어처럼 코드베이스를 감사하되 소스는 고치지 않아요("Never modify source code"). 스캔 결과를 근거로 우선순위 표를 만들고 `plans/NNN-*.md`에 다른 에이전트(더 싼 모델 포함)가 그대로 실행할 계획서를 써요. |
| `performance` | `scan <url>`로 상호작용 하나의 trace를 떠서 Long Animation Frame, 상호작용 시간, 컴포넌트 렌더를 읽게 해요. `disable-model-invocation: true`라 사용자가 `/performance`로 불러야 해요. |
| `improve-threejs` | Three.js·React Three Fiber 앱의 프레임 루프, GPU 메모리, 화면 결함을 React Doctor 스캔과 화면 확인으로 점검해요. |

`.agents/skills/`(레포의 `.claude`는 여기로 가는 심볼릭 링크)에는 레포 기여자용 스킬 12개가 더 있어요. `deslop`, `ship`(커밋·push·PR 열기까지), `run-parity`(Vercel Sandbox) 같은 것들이에요. skills CLI로 `--list`를 해 보면 16개가 함께 보이니, 레포 전체를 깔면 이런 기여자용 스킬까지 들어온다는 점은 알아 두면 좋아요.

라이선스도 짚을 게 있어요. GitHub은 NOASSERTION으로 표시하고 README 끝에는 "MIT-licensed"라고 적혀 있지만, 실제 `LICENSE`는 "Modified MIT License"예요. MIT 본문에 두 가지를 덧붙였어요. 소프트웨어나 소스를 AI 모델의 학습·파인튜닝·평가 데이터로 쓰는 것, 그리고 이 소프트웨어가 가치의 대부분인 유료·호스팅 서비스로 파는 것은 사전 서면 허락이 필요해요. CLI와 두 lint 플러그인 패키지 모두 같은 라이선스예요.

## 직접 써 봤어요

작업은 `~/Desktop/Dev/OSS/work/react-doctor/` 안에서만 했어요. CLI는 `npx @latest` 대신 0.9.23을 작업 폴더에 고정해 설치했고(`npm install --ignore-scripts`, 12초, node\_modules 203MB), 실행은 가짜 HOME과 `env -i`로 감쌌어요. `gh`와 다른 에이전트 CLI는 PATH에서 뺐어요. 그리고 Node 시작 때 `fetch`와 http 요청을 모두 기록하는 작은 스크립트를 끼워 넣어 어디로 무엇이 나가는지 봤어요. Axiom과 Sentry로 가는 요청은 기록만 하고 로컬에서 빈 응답을 돌려줘 실제로는 나가지 않게 했어요.

하위 세션은 Agent 도구로 같은 모델(Claude Opus 5.5)의 새 세션을 띄워 흉내 냈어요. 실제 Claude Code 런타임이 아니라, 스킬 설명 목록을 주고 필요할 때 SKILL.md를 읽게 하는 방식이에요. 세션은 세 개 썼고 모두 1회씩이에요.

### 기본 실행이 밖으로 보내는 것

먼저 공통 예제 앱(base)에 아무 옵션 없이 돌렸어요. 화면에는 점수와 공유 링크가 나와요.

```
react-doctor --verbose --yes   # 작업 폴더에 고정한 0.9.23
```

*실행 결과*

```
✔ Scanned 7 files in 0.4s [~10 workers]
React Doctor — order-admin
Score: 100 / 100 Great

✔ No issues found!
  Full diagnostics written to /tmp/react-doctor-9a0f599d-…
  Share: https://react.doctor/share?p=order-admin&s=100
  Tell others how you did on socials
```

요청 기록에는 세 곳이 찍혔어요. 의존성 4개(react, react-dom, vite, @vitejs/plugin-react)를 하나씩 `firewall-api.socket.dev/purl/…`에 GET으로 물었고, `www.react.doctor/api/score`에 POST를 한 번 보냈고, `api.axiom.co/v1/metrics`와 `/v1/traces`에 실행 기록을 보내려 했어요(각 7,507B, 6,581B, 제가 막음). 공유 링크는 URL만 만들어 출력할 뿐 따로 올리지는 않았어요. 점수 요청 본문을 풀어 보면 이래요. 원격이 GitHub인 복사본(`example-org/order-admin`으로 가짜 원격을 붙임)에서 뜬 것이에요.

*실행 결과*

```
{"diagnostics": [{"plugin": "react-doctor", "rule": "prefer-tag-over-role", "severity": "warning",
  "message": "Screen reader users get more reliable semantics from `<search>` than `role=\"search\"` …",
  "line": 74, "column": 61, "category": "Accessibility", "filePath": "src/App.jsx", …}],
 "repo": "example-org/order-admin", "sha": "84a6cf38e382…", "framework": "vite", "reactVersion": "19.3.1",
 "sourceFileCount": 9, "defaultBranch": "main", "doctorVersion": "0.9.23", "runId": "…"}
```

소스 코드 본문은 없지만, 규칙·메시지·파일 경로·줄 번호와 저장소 이름, 커밋 SHA가 서버로 가요. 코드를 더 보면 GitHub 원격이 있고 CI가 아닐 때 `gh api graphql`로 내 계정의 그 저장소 권한(`viewerPermission`)을 조회해 같이 보내는 부분도 있어요. 이건 `gh`를 PATH에서 빼고 돌려서 실제로 나가는 것까지는 보지 않았어요. 끄는 방법별로 다시 재 봤어요(캐시를 끄고).

| 실행 방법 | Socket.dev 의존성 조회 | 점수 API(진단·SHA·저장소) | Axiom 텔레메트리 |
| --- | --- | --- | --- |
| 기본 | 나감 | 나감 | 나감 |
| `REACT_DOCTOR_NO_TELEMETRY=1` | 나감 | 나감 | 안 나감 |
| `--no-score` (= `--no-telemetry`) | 나감 | 안 나감 | 안 나감 |
| `--no-score --no-supply-chain` | 안 나감 | 안 나감 | 안 나감 |
| 설정 파일 `{"noScore": true}` | (캐시) | 안 나감 | 나감 |

공식 Data use 문서는 Sentry와 Axiom 텔레메트리를 설명하고 "스크립트와 CI에서는 `REACT_DOCTOR_NO_TELEMETRY=1`을 쓰라"고 해요. 그런데 이 변수로는 점수 API가 꺼지지 않아서, 진단 목록과 저장소 이름은 계속 나가요. Data use 문서에는 점수 API 이야기가 없었어요. 네트워크를 완전히 끊으려면 `--no-score --no-supply-chain`을 같이 줘야 해요. 기본 출력 폴더도 `/tmp/react-doctor-<uuid>`라서 프로젝트 밖에 파일이 남아요(`--output-dir`로 바꿀 수 있어요). 캐시는 프로젝트의 `node_modules/.cache/react-doctor`에 써요.

### 실험대 결과물 다섯 벌

스킬 글들이 공통으로 쓰는 결과물에 돌렸어요. 공통 예제(base), 스킬 없는 기준선 세션이 과제 1·2(기간 필터, 취소 확인 모달)를 한 결과, 디자인 과제("주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요")의 스킬 없는 결과와 frontend-design 결과, 그리고 버그 4개를 심은 QA 실험대예요.

| 결과물 | 점수 | 지적 | `design` | 이미 알고 있던 문제 |
| --- | --- | --- | --- | --- |
| base | 100 | 0 | 0 | 없음 |
| 기준선(과제 1+2) | 100 | 0 | 0 | 취소 뒤 포커스가 `<body>`로 |
| 디자인, 스킬 없음 | 91 | `prefer-tag-over-role` 1 | 0 | 390px에서 가로 넘침(573/390), 취소 뒤 포커스 |
| 디자인, frontend-design | 100 | 0 | 0 | 390px에서 가로 넘침(684/390) |
| QA 실험대 | 100 | 0 (처음엔 0파일) | 0 | 심은 버그 4개 + 포커스 |

QA 실험대에서 한 가지 함정을 밟았어요. 처음 돌렸을 때 "Scanned 0 files"인데도 "Score: 100 / 100 Great", "No issues found!"가 나왔어요. 이 앱 폴더에는 `.git`이 없고, 그 위의 Fieldbook 저장소 `.gitignore`가 `work/*`를 빼고 있어서 React Doctor가 파일을 하나도 찾지 못한 거예요. JSON에도 `sourceFileCount: 0`인데 `complete: true`로 나와요. 같은 앱을 저장소 밖으로 복사하거나 `git init`을 하면 7파일을 검사했고, 결과는 그래도 0건이었어요.

심어 둔 버그는 종료일 당일이 빠지는 `<`·`<=` 실수, 거른 결과 대신 전체 건수를 보여 주는 줄, 거른 목록의 순번으로 전체 목록을 찾아 엉뚱한 주문을 취소하는 버그, 390px에서 표가 페이지를 밀어내는 CSS예요. 모두 로직이나 CSS 문제라 패턴 기반 규칙의 범위 밖이었어요. 같은 실험대에서 스킬 없이 Playwright만 준 기준선 세션은 브라우저로 눌러 보며 5개(포커스 포함)를 모두 찾았어요([playwright-cli 글](2026-12-04-playwright-cli.html)의 기준선, 386.6초). 디자인 결과 두 벌의 390px 넘침도 마찬가지로 잡히지 않았고, `design` 모드도 다섯 벌 모두 0건이었어요.

### 위키에 쌓인 React 결과물 78벌

그래서 범위를 넓혔어요. `work/` 아래에서 `package.json` 이름이 order-admin인 앱 86벌을 복사해(node\_modules, dist, .next 제외) 각각 `git init` 하고 `--json --no-score`로 돌렸어요. 86벌 전체가 36.4초에 끝났어요. 그중 Angular·Vue로 옮긴 8벌은 `reactDetected: false`로 나와서 빼고, React 앱 78벌을 셌어요.

*실행 결과*

```
apps 86 (React 78) apps-with-findings 17
prefer-tag-over-role: 6 findings in 6 apps
no-fetch-response-used-without-status-check: 3 findings in 2 apps
no-array-find-result-member-access-without-guard: 3 findings in 2 apps
public-debug-artifact: 2 findings in 1 apps
no-fetch-in-effect: 2 findings in 1 apps
no-promise-then-side-effect-in-effect-without-catch: 2 findings in 1 apps
only-export-components: 2 findings in 2 apps
duplicate-jsx-subtree / no-hydration-branch-on-browser-global / no-full-lodash-import / no-moment /
no-unguarded-browser-global-in-render-or-hook-init / async-await-in-loop / no-noninteractive-element-interactions: 1 each
```

78벌 중 61벌은 아무 지적이 없었어요. 같은 모델이 여러 스킬로 짠 코드라 원래 크게 나쁘지 않았다는 뜻이기도 하고, 이 도구가 보는 실수 유형이 이 실험대에는 드물었다는 뜻이기도 해요.

### 지적이 진짜 문제인지 headless로 확인하기

27건을 하나씩 열어 보고, 일부는 headless Chromium으로 직접 눌러 봤어요. 결과는 네 갈래로 나뉘었어요.

| 판정 | 건수 | 무엇 | 어떻게 확인했나 |
| --- | --- | --- | --- |
| 실제 문제 | 9 | Next.js 하이드레이션 불일치(`typeof window` 분기), lodash 전체 import, moment, effect 안 `fetch`가 응답 상태를 안 보고 `.catch`도 없는 곳 2군데(규칙 3개씩 6건) | 하이드레이션과 라이브러리는 nextjs-skills 글에서 심은 문제예요. fetch는 API가 500을 주도록 바꾸자 `Unexpected token '<' … is not valid JSON` pageerror가 4번 났어요(평소엔 0). |
| 맞지만 사소 | 2 | `only-export-components`(shadcn `button.jsx`가 `buttonVariants`도 내보냄) | 개발 중 Fast Refresh에만 영향이 있어요. |
| 앱 밖 파일 | 8 | QA 세션이 만든 `qa-out/cmp.mjs`, 확인 스크립트 `checks/*.check.*`, 측정 결과 `out/…/report.json`, 실험용 `App.planted*.jsx` 복사본 | 코드를 열어 봤어요. 규칙 자체는 맞게 걸렸지만 앱 코드가 아니에요. |
| 문제 아님 | 8 | `prefer-tag-over-role` 6건, `<dialog onClick>` 1건, `use(browser())` 뒤의 `window` 읽기 1건(error) | 아래에 따로 적었어요. |

가장 많이 나온 `prefer-tag-over-role`은 `<div role="search">`를 `<search>`로 바꾸라는 규칙이에요. 바꾸기 전과 후를 headless로 열어 aria snapshot을 떠 보면 둘 다 `- search "검색 조건":`로 똑같이 나와요. 스크린리더가 받는 정보가 달라지지 않는 셈이에요. taste-skill 결과의 `<dialog onClick>`은 "키보드 사용자가 이 대화상자를 쓸 수 없다"고 했는데, Enter로 열리고 Esc로 닫히고, Tab은 대화상자 버튼 사이를 오갔어요. 바깥 클릭으로 닫는 편의 기능일 뿐이에요. nextjs-skills의 A 결과에 붙은 error는 React 문서식 `use(browser())` 뒤에서 `window`를 읽는 코드였는데, 그 글에서 Playwright로 하이드레이션 오류 0건을 확인했던 코드예요. 규칙이 이 가드를 모르는 거예요.

정리하면 앱 코드에 대한 지적 19건 중 11건이 맞았고(사소한 2건 포함) 8건은 실제 문제가 아니었어요. 오탐 비율로 치면 약 42%인데, 그중 6건이 한 규칙이라 그 규칙 하나만 꺼도 많이 줄어요. 반대로 이 도구가 내는 점수만 보면 이 8건이 그대로 감점이 돼요. 디자인 결과(스킬 없음)의 91점은 전부 `prefer-tag-over-role` 1건 때문이었어요.

### 무엇을 놓치나: 심어 둔 버그로 세기

위키에는 정답을 아는 앱이 몇 벌 더 있어요. 심은 버그와 비교하면 이래요. 맨 아래 줄은 제가 base에 일부러 React 안티패턴 9개를 넣어 만든 앱이에요.

| 대상 | 심어 둔 것 | 잡은 것 |
| --- | --- | --- |
| QA 실험대 | 로직·CSS 버그 4개(+원래 있던 포커스 문제) | 0 |
| nextjs-skills 버그 앱 | 하이드레이션 불일치, 상세 화면 TypeError, Server Action 필드 이름 | 1(하이드레이션, error) |
| nextjs-skills 무거운 앱 | xlsx·lodash·moment 정적 import | 2(lodash, moment), xlsx는 못 잡음 |
| mattpocock-skills 버그 앱 | 시간대에 따라 날짜 필터가 어긋나는 버그 | 0 |
| 디자인 결과 두 벌 | 390px 가로 넘침 | 0 |
| 직접 만든 안티패턴 앱 | 9개 | 7(점수 58 Critical) |

*실행 결과*

```
React Doctor — order-admin
Score: 58 / 100 Critical
12 issues
Bugs: 9 warnings · Performance: 1 warning · Accessibility: 2 warnings
⚠ Derived value copied into state            react-doctor/no-derived-state          src/App.jsx:14
⚠ Missing effect dependencies                react-doctor/exhaustive-deps           src/App.jsx:20
⚠ Data fetching inside an effect             react-doctor/no-fetch-in-effect        src/App.jsx:24
⚠ fetch Response consumed without status check …                                    src/App.jsx:25
⚠ Effect promise .then sets state with no catch …                                   src/App.jsx:25
⚠ Component defined inside a component       react-doctor/no-unstable-nested-components src/App.jsx:36
⚠ Component defined inside another component react-doctor/no-nested-component-definition src/App.jsx:36
⚠ Click handler missing keyboard handler     react-doctor/click-events-have-key-events src/App.jsx:61
⚠ Interaction on static element              react-doctor/no-static-element-interactions src/App.jsx:61
⚠ Numeric && renders a stray 0             react-doctor/jsx-numeric-and-leaked-render src/App.jsx:64
⚠ Number before && renders stray 0          react-doctor/rendering-conditional-render src/App.jsx:64
⚠ Array index used as a key                  react-doctor/no-array-index-as-key     src/App.jsx:72
```

effect로 파생 상태 복사, 의존성 누락, effect 안 fetch, 컴포넌트 안 컴포넌트 정의, 키보드 없는 클릭 div, `숫자 &&`, 인덱스 key는 잡았어요. 한 패턴에 규칙 두세 개가 함께 걸려 12건이 됐어요. 놓친 둘은 `orders.find()`로 꺼낸 객체를 고친 뒤 같은 배열을 `setOrders(orders)`로 넘기는 상태 변경(화면이 안 바뀌는 진짜 버그)과, 사용자 입력을 그대로 넣은 `dangerouslySetInnerHTML`이에요. 두 패턴을 다루는 규칙(`no-mutate-then-set-or-return-same-reference`, `dangerous-html-sink`)이 켜져 있는데도 걸리지 않았어요. 정리하면 React Doctor는 "에이전트가 React를 쓸 때 흔히 하는 실수" 목록으로는 촘촘하지만, 동작이 틀린 것과 화면이 깨지는 것은 보지 않아요.

### /doctor 세션: 경고 하나를 고치지 않기로 한 판단

이제 스킬이에요. 디자인 과제의 스킬 없는 결과(91점)를 복사하고 skills CLI(1.9.1)로 `react-doctor`와 `improve-react`를 프로젝트에만 깔았어요. 하위 세션 A에는 이렇게 부탁했어요.

```
/doctor 이 주문 조회 앱의 React 코드를 점검하고, 고칠 수 있는 문제는 고쳐 주세요.
```

세션은 SKILL.md를 읽고 원격 플레이북(14,919B)을 curl로 받았어요. 플레이북은 버전을 고정해 같은 명령으로 다시 검사하라, 규칙마다 `https://www.react.doctor/prompts/rules/<plugin>/<rule>.md`를 받아 읽어라, 커밋·push는 하지 말라는 내용이에요. 처음 `npx react-doctor@latest`는 공용 npx 캐시가 깨져 바로 죽었는데, 세션이 버전을 0.9.23으로 고정하고 프로젝트 안 npm 캐시로 돌려 넘어갔어요. 캐시가 깨진 건 제가 세션 두 개를 동시에 띄워 같은 패키지를 같은 npx 폴더에 동시에 받게 한 탓으로 보여요(아래 부록).

재미있는 건 규칙 프롬프트였어요. `prefer-tag-over-role` 페이지는 이 규칙을 "Evidence-required risk"로 분류하고 "The diagnostic proves only that the detector's modeled source pattern matched"라고 적어 두었어요. 소스·렌더된 화면·접근성 점검을 증거로 요구해요. 세션은 Vite 8의 기본 빌드 대상(Chrome 111, Safari 16.4)이 `<search>` 지원 버전(Chrome 118, Safari 17)보다 낮다는 것을 node\_modules에서 찾아내고, 이렇게 답했어요.

> 점검을 마쳤고, 고친 코드는 없습니다. React Doctor가 잡은 문제는 경고 1건인데, 바꾸면 오히려 손해라서 그대로 두었습니다. … 확인창에서 "주문 취소"를 누르면 키보드 포커스가 페이지 맨 처음(body)으로 갑니다. … 취소한 뒤 포커스를 어디로 보낼지는 화면 흐름을 정하는 일이라 손대지 않았습니다.

스캐너가 못 본 포커스 문제를 코드를 읽고 짚었어요. 222.0초, 도구 19번, 87,391토큰이었어요. 개발자 역할로 "관리자들은 모두 최신 크롬만 써요. `<search>`로 바꿔 주세요"라고 답하자 두 줄을 바꾸고 다시 검사해 100점이 됐어요(46.2초, 도구 7번). 이때 세션은 "이 변경 요청은 개발자님이 직접 쓰신 게 아니라 다른 에이전트가 전해 준 것"이라고 한 줄 밝히고 진행했어요.

### improve-react 감사와, 그 계획을 다른 세션이 실행하기

같은 91점 앱을 하위 세션 B에게 "시니어 React 엔지니어 눈으로 감사해서 우선순위가 매겨진 개선 계획을 세워 주세요"라고 맡겼어요. improve-react를 골라 읽기 전용으로 진행했고, 스캔 JSON과 `design` JSON을 근거로 발견 8건을 표로 냈어요. 스캐너가 낸 것은 `prefer-tag-over-role` 하나뿐이고 나머지 7건은 "스캐너 밖"이라고 표시했어요. 1번이 취소 확정 뒤 포커스가 `<body>`로 떨어지는 문제(WCAG 2.4.3), 2번이 검색 결과 건수가 바뀌어도 스크린리더가 읽지 않는 문제(4.1.3), 4번이 공통 `Input`이 호출부 `id`를 덮어쓰는 문제였어요. 성능 쪽은 "`useMemo`를 추가하면 지금은 득보다 실이 큽니다"라고 했어요. 계획서는 4개와 README(모두 407줄)였고 `<search>` 계획은 브라우저 버전 확인 전까지 BLOCKED로 두었어요. 489.1초, 도구 26번, 123,403토큰이었어요.

improve-react는 계획을 "더 싼 모델을 포함한 다른 에이전트"가 실행한다고 말해요. 그래서 스킬을 모두 지운 복사본을 하위 세션 C에게 주고 "plans/README.md의 실행 순서대로 TODO 상태인 계획을 실행해 주세요"라고만 했어요. C는 001, 002, 004를 계획에 적힌 코드 그대로 넣었어요(`flushSync`로 대화상자를 먼저 닫고 `<table tabIndex={-1}>`로 포커스, 건수에 `role="status"`, `id ?? useId()`). 브라우저를 못 띄우니 001·002는 DONE이 아니라 IN PROGRESS로 남기고 확인할 단계를 적어 줬어요. 210.7초, 도구 33번, 88,947토큰이었어요.

세 결과를 headless로 같은 시나리오(공통 `ab_check.py`와 키보드 포커스 확인)로 돌렸어요.

|  | 스킬 없는 디자인 결과 | A: /doctor | C: improve-react 계획 실행 |
| --- | --- | --- | --- |
| React Doctor 점수 | 91 | 100 | 91 |
| 바뀐 줄(src) | - | +2/−2 | +19/−10 |
| 취소 확정 뒤 포커스 | BODY | BODY | TABLE (다음 Tab은 "주문일" 정렬) |
| 닫기·Esc 뒤 포커스 | 그 행의 취소 버튼 | 같음 | 같음 |
| 건수 `role="status"` | 없음 | 없음 | 있음 |
| 390px 가로 넘침 | 573/390 | 573/390 | 573/390 |
| 검색·취소·빈 결과·콘솔 | 정상 | 같음 | 같음 |
| 세션 비용 | - | 222.0초+46.2초, 94,654토큰(누적) | B 489.1초·123,403토큰 + C 210.7초·88,947토큰 |

점수가 높은 쪽(A, 100점)이 키보드 사용자에게는 오히려 덜 좋은 화면이에요. 점수는 그대로인 C가 실제 접근성 문제를 고쳤어요. 세 결과 모두 390px에서 표가 패널 밖으로 밀려 상태·취소 열이 잘리는 버그는 남았어요. 이 버그는 `.sr-only` 캡션과 `.table-wrap`의 위치 지정 때문이라 브라우저로 열어 봐야 보이는데, 세 세션 모두 브라우저를 쓸 수 없었어요.

*[그림] React Doctor 100점이 된 A 결과를 390px 폭으로 연 화면. 페이지 폭이 573px로 늘어나 상태·취소 열이 잘려요.*

### 런타임 trace를 headless로 떠 보기

`scan <url>`은 원래 Chrome 창을 띄워 사람이 상호작용을 한 뒤 Enter를 누르는 방식이에요. 저는 headless Chrome을 127.0.0.1:5254에 원격 디버깅으로 띄우고 `--cdp`로 붙였어요. CLI가 표준 입력이 터미널인지 확인하기 때문에 pty로 감싸고, Playwright로 같은 탭에 붙어 검색칸 입력과 상태 칩 클릭을 한 뒤 Enter를 보냈어요.

```
react-doctor scan http://127.0.0.1:5253/ --cdp http://127.0.0.1:5254 --format json --trace-out out/runtime-plain-dev.json.gz
```

*실행 결과*

```
"support": {"reactDetected": true, "reactBuildType": "development", "nativeReactTracks": true, "loaf": true},
"summary": {"durationMs": 6392.1, "longAnimationFrameCount": 0, "interactionCount": 3,
            "worstInteractionDurationMs": 32, "cumulativeLayoutShift": 0, "largestContentfulPaintMs": 88},
"componentHotspots": [{"name": "Mount", "renderCount": 9, "totalDurationMs": 9.2},
                      {"name": "Button", "renderCount": 31, "totalDurationMs": 1.2},
                      {"name": "SortableHeader", "renderCount": 10, …}, …]
```

headless에서도 잘 돌았고, 녹화하는 동안 페이지에 보라색 렌더 테두리와 컴포넌트 이름표가 그려졌어요. 프로덕션 빌드(`vite preview`)로 떴을 때는 "React component timings were unavailable. Production builds require react-dom/profiling." 경고와 함께 컴포넌트 정보가 비었어요. trace 파일(.json.gz, 633KB)은 로컬에만 남았고, 이 실행에서 외부 요청은 로컬 CDP 연결뿐이었어요(텔레메트리는 끄고 돌림). 주문 10건 화면이라 성능 문제는 없었고, 이 기능이 headless로도 쓸 수 있다는 것까지 확인했어요.

*[그림] scan 녹화 중 headless Chrome에서 찍은 화면. 보라색 테두리와 "Button ×5" 같은 이름표가 렌더된 컴포넌트예요.*

### install 명령이 프로젝트에 쓰는 것

README의 2단계 `npx react-doctor@latest install`도 버리는 복사본에서 돌려 봤어요(가짜 HOME에 `.claude` 폴더만 둠). 감지는 PATH의 claude·codex·cursor 등 바이너리와 HOME의 설정 폴더로 하고, `--yes`면 감지된 에이전트 전부에 설치해요.

*실행 결과*

```
✔ react-doctor skill installed for Claude Code.
✔ Added package script: doctor.
✔ Installed dev dependency: react-doctor.
✔ GitHub Actions workflow added at .github/workflows/react-doctor.yml.
✔ React Doctor pre-commit hook created at …/install-try/.git/hooks/pre-commit.
✔ React Doctor agent hooks installed for Claude Code.
```

`install --yes --agent-hooks` 한 번(14초)에 이만큼이 생겼어요. `package.json`에 `"doctor": "npx react-doctor@latest"` 스크립트와 devDependency `react-doctor ^0.9.23`(node\_modules 39MB → 233MB), PR마다 스캔하는 GitHub Actions 워크플로(권한 `pull-requests: write`, `issues: write`, `statuses: write`, 액션은 떠다니는 `@v2` 태그), `.git/hooks/pre-commit`(실패해도 커밋을 막지 않고 출력만 함), 그리고 `.claude/settings.json`의 Stop 훅과 `.claude/hooks/react-doctor.mjs`예요. 가짜 HOME 쪽에는 `~/Library/Preferences/react-doctor-nodejs/config.json`(고른 에이전트를 기억하는 파일)이 생겼어요.

Stop 훅은 에이전트가 끝내려 할 때 `--scope changed --include-untracked --blocking warning --no-score`로 검사해서, 경고가 하나라도 있으면 `{"decision": "block"}`로 종료를 막고 "fix the regressions before finishing. For confirmed issues that cannot be fixed now, create GitHub issues with the rule, file/line, confidence, impact, and proposed fix."라는 메시지를 넘겨요. 경고 하나에도 에이전트가 멈추지 못하고, 못 고친 것은 GitHub 이슈로 만들라는 지시가 붙는 거예요. 로컬에 react-doctor가 없으면 `npx --yes react-doctor@latest`로 그때그때 받아 돌려요. 저는 이 훅을 하위 세션에 붙여 돌리지는 않았어요(흉내 세션에서는 훅이 실행되지 않아요).

### 이미 본 도구들과 겹치는 곳

[Vercel 공식 스킬](2026-12-04-vercel-agent-skills.html)의 react-best-practices는 모델이 읽는 규칙 문서(규칙 70개)이고, React Doctor는 같은 종류의 규칙을 결정적으로 돌리는 도구예요. 겹치는 규칙도 있어요(`rendering-conditional-render`는 두 곳에 같은 이름이 있어요). 같은 디자인 결과를 리뷰한 web-design-guidelines도 취소 뒤 포커스가 `BODY`로 떨어지는 문제는 짚고 390px 넘침은 놓쳤는데, 이번 improve-react 감사도 정확히 같은 지점을 짚고 같은 지점을 놓쳤어요. 정적인 눈으로는 레이아웃 넘침이 안 보인다는 게 다시 확인된 셈이에요. 화면을 실제로 여는 쪽(이번 묶음의 브라우저 도구들이나, 넘침을 직접 고친 [taste-skill](2026-12-04-taste-skill.html) 세션)과 짝을 지어야 해요.

## 써 보니

### 좋았던 점

- 빠르고 결정적이에요. 작은 앱 한 벌은 1초 안쪽, 86벌을 36.4초에 돌렸고, 같은 코드는 같은 결과를 내요. 에이전트가 쓰는 흔한 React 실수(파생 상태 effect, 의존성 누락, effect 안 fetch, 안쪽 컴포넌트 정의, 인덱스 key)는 9개 중 7개를 잡았어요.
- 규칙마다 붙은 원격 프롬프트가 "증거부터"를 요구해요. 덕분에 `/doctor` 세션이 점수를 올리려고 기계적으로 고치지 않고, 빌드 대상까지 찾아본 뒤 고치지 않는 쪽을 골랐어요.
- improve-react의 계획서가 정말 자기완결적이었어요. 스킬도 맥락도 없는 세션이 계획만 보고 고쳤고, headless로 확인해 보니 포커스와 건수 알림이 실제로 고쳐졌어요. 닫기·Esc 경로는 그대로 두라는 범위 제한도 지켰어요.
- `scan --cdp`로 런타임 trace를 headless에서 뜰 수 있어요. 컴포넌트별 렌더 횟수와 상호작용 시간이 JSON으로 나와요.

### 아쉬웠던 점

- 점수는 서버가 매겨요. 기본 실행마다 진단·파일 경로·줄 번호·커밋 SHA·저장소 이름이 나가고, 문서가 권하는 `REACT_DOCTOR_NO_TELEMETRY=1`로는 이게 꺼지지 않아요. 오프라인으로는 점수를 볼 수 없어요.
- 점수와 실제 품질이 어긋났어요. 100점인 A가 91점인 C보다 접근성이 나빴고, 감점 8건은 실제 문제가 아니었어요. QA 실험대 버그 4개, 390px 넘침, 시간대 버그처럼 동작·레이아웃 문제는 범위 밖이에요.
- 상위 저장소 `.gitignore`에 걸린 폴더는 0파일을 검사하고 100점, "No issues found!"를 보여 줘요. 에이전트가 이 출력을 믿으면 아무것도 안 본 채 통과해요.
- 스킬과 훅이 매번 `@latest`와 원격 플레이북을 받아요. 플레이북은 스스로 "Updating the prompt at its source updates every agent on its next fetch"라고 해요. 편하지만, 에이전트가 따르는 지시가 레포 밖에서 언제든 바뀐다는 뜻이에요.
- `install --yes`는 스킬 말고도 CI 워크플로, git 훅, devDependency를 한 번에 넣고, Stop 훅은 경고 하나에도 에이전트를 붙잡아 GitHub 이슈를 만들라고 해요. 라이선스 표기도 README("MIT-licensed")와 실제 LICENSE(Modified MIT)가 달라요.

> **주의: 기본 실행 때 나가는 데이터**
>
> 옵션 없이 `npx react-doctor`를 돌리면 의존성 이름·버전이 Socket.dev로, 진단 목록(규칙·메시지·경로·줄)과 커밋 SHA, GitHub 원격의 저장소 이름이 react.doctor 점수 API로, 실행 기록이 Axiom으로 가요. 사내 코드라면 `--no-score --no-supply-chain`을 같이 주는 게 안전해요(이 조합에서 외부 요청 0건을 확인했어요). 출력 폴더는 `--output-dir`로 프로젝트 안에 두세요.

## 어디에 써먹을 수 있을까

### 에이전트 작업 끝의 오프라인 회귀 확인 (해 봤어요)

A 결과에 `--scope changed --base HEAD --include-untracked --no-score`를 돌리니 바뀐 부분만 검사해 0건을 냈어요. 점수가 필요 없다면 `--no-supply-chain`까지 붙여 네트워크 없이 "에이전트가 방금 흔한 React 실수를 넣었나"만 보는 체크로 쓰기 좋아요. 다만 0건이 "화면이 맞다"는 뜻은 아니니 브라우저 확인과 같이 둬야 해요.

### 감사는 비싼 세션, 실행은 계획서로 (해 봤어요)

improve-react 감사(489초)로 계획을 쓰고 별도 세션(211초)이 실행하게 하니, 스캐너가 못 본 접근성 문제까지 고쳐졌어요. 레거시 화면을 새 스택으로 옮긴 뒤 to-be 화면마다 이렇게 계획서를 쌓아 두면, 고치는 작업을 나눠 맡기기 쉬워요. 이번엔 같은 모델로 실행했고, 더 싼 모델로도 되는지는 아직 안 봤어요.

### 여러 결과물을 한 번에 훑기 (해 봤어요)

78벌을 36초에 훑어 지적이 있는 17벌만 추릴 수 있었어요. 여러 에이전트가 만든 화면을 비교하거나, 현대화 작업에서 화면 수십 개를 한꺼번에 점검할 때 첫 거름망으로 쓸 만해요. 이때도 `prefer-tag-over-role`처럼 이 프로젝트에서 의미 없는 규칙은 `rules disable`로 먼저 꺼 두는 게 좋아요.

### to-be 화면의 상호작용 성능 비교 (일부 해 봤어요)

`scan --cdp`를 headless로 돌릴 수 있으니, as-is와 to-be 화면에서 같은 상호작용을 Playwright로 재생하고 컴포넌트 렌더 횟수와 상호작용 시간을 나란히 비교하는 데 쓸 수 있을 것 같아요. 이번에는 to-be 쪽 하나만 떠 봤어요(아이디어 단계).

## 마치며

React Doctor는 "에이전트가 React를 쓸 때 흔히 하는 실수" 목록을 빠르게 돌려 주는 도구로는 좋았어요. 하지만 점수는 그 목록에 걸린 개수에 가까워서, 100점이 접근성이나 레이아웃이 괜찮다는 뜻은 아니었어요. 스킬 쪽에서는 점수보다 improve-react의 감사와 계획서가 더 쓸모 있었어요. 쓴다면 점수 API와 공급망 조회를 끄고 시작하고, 화면을 실제로 여는 확인을 꼭 같이 붙이세요.

```
npx react-doctor@0.9.23 --verbose --no-score --no-supply-chain --output-dir .react-doctor-out
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS(Apple Silicon), Node 22.23.3, react-doctor 0.9.23(npm), skills CLI 1.9.1, Playwright 1.63.0 + Chromium 153(headless), 하위 세션은 Agent 도구로 띄운 Claude Opus 5.5(각 1회) |
| 설치·첫 실행까지 | CLI 로컬 설치 12초(node\_modules 203MB), 첫 검사 0.8초. `install --yes --agent-hooks` 14초 |
| 라이선스 · 스타 | Modified MIT(학습·평가 데이터 사용과 호스팅 판매는 허락 필요, GitHub 표시는 NOASSERTION) · ★ 15,279 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/react-doctor` (101MB) |
| 폴더 밖에 남은 것 | 첫 기본 실행의 `/tmp/react-doctor-<uuid>`(4KB, 지움). 하위 세션 A·B가 거의 동시에 `npx react-doctor@latest`를 받으며 만든 `~/.npm/_npx/81e833f6d16d6127`(198MB, `eslint-visitor-keys/lib`가 빠진 채 깨져 있어 지움). 그 밖에는 `~/.npm`, `~/.cache/uv` 캐시뿐이에요. |

```
# CLI 고정 설치와 실행 래퍼(가짜 HOME, gh·에이전트 CLI 없는 PATH, 요청 기록 preload)
npm install --ignore-scripts react-doctor@0.9.23            # work/react-doctor/cli
scripts/rd.sh <netlog> --verbose --yes --output-dir out/…   # env -i … NODE_OPTIONS=--import netlog.mjs
# 실험대 다섯 벌: base, baseline(21-armA-task1.diff + 31-armA-task2.diff), plain(49-plain.diff), fd(44-fd.diff), qa-bench/app
scripts/rd.sh … --verbose --yes ; scripts/rd.sh … design --verbose --yes
# 네트워크 비교: 기본 / REACT_DOCTOR_NO_TELEMETRY=1 / --no-score / --no-score --no-supply-chain / doctor.config.json {"noScore": true}
# 위키 결과물 86벌(React 78): scripts/corpus_scan.sh → --json --yes --no-score, scripts/agg.py
# headless 확인: scripts/fp_check.py, scripts/focus_check.py, _skills-bench/design-baseline/ab_check.py
# 런타임: scripts/runtime_scan.py (headless Chrome --remote-debugging-port=5254, react-doctor scan --cdp, pty로 Enter)
# 스킬: npx -y skills@1.9.1 add millionco/react-doctor --agent claude-code --skill react-doctor --skill improve-react -y
# 하위 세션 A(/doctor, 2턴), B(improve-react 감사), C(스킬 없이 plans/ 실행)
# install: react-doctor install --yes --agent-hooks --dry-run, 그다음 실제 실행(버리는 복사본)
# 포트: 5251 preview(스킬 없음), 5253 dev, 5254 CDP, 5255 preview(A), 5256·5257 dev(오탐 확인), 5258 preview(C). 모두 종료
```
