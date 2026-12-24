---
name: 2026-12-04-lighthouse-ci
description: "원문 글: Lighthouse CI, 점수 대신 JS 크기 예산으로 걸어야 회귀를 잡는 도구. Lighthouse를 동일 조건에서 반복 실행해 기준과 비교하고 보고서를 보관하는 GoogleChrome 공식 CI 도구로 collect, assert, upload 단계로 동작합니다."
metadata:
  type: "article"
  title: "Lighthouse CI, 점수 대신 JS 크기 예산으로 걸어야 회귀를 잡는 도구"
  date: "2026-12-04"
  repo: "GoogleChrome/lighthouse-ci"
  tags: ["FE", "성능", "CI", "접근성", "번들 분석", "개인정보"]
  reading_minutes: 30
  byline: "github.com/GoogleChrome/lighthouse-ci 읽는 데 30분 @lhci/cli 0.16.1, 내장 Lighthouse 13.6.0, Lighthouse 13.7.0, 커밋 947c579"
  human_page: "../../site/2026-12-04-lighthouse-ci.html"
---

# Lighthouse CI, 점수 대신 JS 크기 예산으로 걸어야 회귀를 잡는 도구

Lighthouse를 동일 조건에서 반복 실행해 기준과 비교하고 보고서를 보관하는 GoogleChrome 공식 CI 도구로 collect, assert, upload 단계로 동작합니다.

## 요약

Lighthouse를 CI에서 반복 실행해 기준과 대조하고 보고서를 보관하는 GoogleChrome 도구입니다. 예제 결과물 8곳을 130회 실측한 결과 점수 재현성은 높았으나 번들이 두 배인 앱과 412px에서 가로로 넘치는 화면 모두 100점을 받았습니다.

**판정: 정량 자산 예산 게이트 조건으로 권장** FE 검증의 기본 도구로 쓸 만하지만 단순 종합 점수 게이트로는 번들 비대화나 레이아웃 파손을 걸러내지 못했습니다. JS 전송 크기 같은 정량 사실 예산으로 단언을 걸고 레이아웃과 포커스 검증은 브라우저 QA와 함께 두어야 합니다.

### `lhci autorun` 실행 4단계

1. **환경 점검**: `.lighthouseci/` 쓰기 권한과 Chrome 실행 경로를 확인합니다.
2. **반복 수집**: 동일 URL을 기본 3회 로드해 점수와 세부 지표를 기록합니다.
3. **기준 단언**: 지정 예산이나 `lighthouse:recommended`와 대조하며 업로드만 적으면 생략됩니다.
4. **보고서 보관**: `lhci` 서버, `temporary-public-storage`, `filesystem` 중 지정 위치에 저장합니다.

### 종합 점수 100점이 실제 품질 차이를 반영하는지 검증

앞선 검증에서 JS 번들을 44% 줄인 앱, 취소 후 포커스가 유실된 화면, 1.8초 렌더 차단 데모 페이지가 확보되어 Lighthouse 점수가 이 차이들을 실제로 잡아내는지 확인했습니다.

기본 `simulate` 모드는 빠른 1회 로드 기록에 느린 4G와 4배 감속 CPU를 대입해 계산하며 실제 감속인 `devtools` 모드도 선택할 수 있습니다.

1. **초기 페이지 로드**: Chrome이 412×823 모바일 뷰포트로 대상 URL을 엽니다.
2. **감속 환경 시뮬레이션**: `simulate` 모드가 수집 기록에 느린 4G와 4배 감속 CPU를 대입합니다.
3. **5개 지표 가중 합산**: FCP 10, Speed Index 10, LCP 25, TBT 30, CLS 25 비중이며 TTI와 JS 용량은 제외됩니다.

### 로컬 130회 반복 측정에서 표준편차 0~0.7점의 안정성 확인

작업 폴더에 `@lhci/cli@0.16.1`을 고정 설치하고 가짜 HOME과 소켓 로깅 환경에서 예제 화면 8곳을 모바일, 데스크톱, 실제 스로틀링으로 5회씩 총 130회 측정했습니다.

동일 대상의 성능 점수와 LCP 모두 좁은 범위 안에 머물렀으나 외부 스크립트가 없는 로컬 localhost 측정이라는 점은 감안해야 합니다.

- 130 회: 5회 묶음 26개 누적 측정 횟수
- 0~0.7 점: 동일 대상 5회 측정 내 성능 점수 표준편차
- 3,654~4,594: 실행별 CPU 지수 `benchmarkIndex` 변동에도 점수 유지
- 약 10 초: 단일 측정 시간, devtools 모드는 약 21초

### 번들이 두 배여도 점수는 100점이고 크기 예산만 회귀 포착

무거운 Next.js 앱과 최적화 앱의 JS 전송량은 289,659B 대 148,901B로 두 배였으나 세 가지 측정 방식 모두 성능 점수 100점이 나왔습니다.

서버 사전 렌더링 덕분에 LCP가 JS를 기다리지 않기 때문이며, 점수 계산에서 빠진 실제 스로틀링 TTI는 27% 벌어졌고 직접 지정한 스크립트 크기 예산만이 무거운 앱을 정확히 차단했습니다.

**무거운 앱 next-before**

- JS 전송량 289,659B
- 성능 점수 100 / 100 / 100
- 모바일 devtools TTI 2,818ms
- `resource-summary:script:size ≤ 250000` 실패

**경량화 앱 next-after**

- JS 전송량 148,901B
- 성능 점수 100 / 100 / 100
- 모바일 devtools TTI 2,044ms
- 동일 스크립트 크기 예산 통과

```
✘  resource-summary.script.size failure for maxNumericValue assertion
        expected: <=250000
           found: 289659
```

### 412px 폭에서 684px로 넘치는 화면도 접근성 100점 통과

가로 넘침이 있는 디자인 결과 세 화면을 412px 뷰포트에서 측정하자 실제 문서 폭이 최대 684px까지 밀렸음에도 접근성 점수는 96, 100, 100점이었고 넘침을 지적한 감사는 없었습니다.

기본 감사에 가로 폭 검사가 없고 클릭 상호작용도 수행하지 않으므로 레이아웃과 포커스 결함은 별도 브라우저 테스트가 필수입니다.

*[그림] fd 화면 보고서입니다. 캡처가 412px로 잘려 내부 스크롤바만 보이지만 실제 문서 폭은 684px입니다.*

### 실제 1.8초 렌더 차단을 190~730ms로 낮춰 잡는 예상 절감치

`/slow.js`가 실제로 1,802ms 지연되는 데모 페이지에서 모든 모드가 원인 파일은 정확히 지목했으나 예상 절감 시간은 실제 지연보다 훨씬 작게 나왔습니다.

450ms 동기 루프 역시 모드에 따라 TBT 1,454ms와 0ms로 갈려 원인을 좁히는 단서로만 쓰고 절감 ms 수치는 맹신하지 말아야 합니다.

*[그림] --upload.target=filesystem으로 저장한 데모 페이지 대표 보고서입니다. 성능 67점에 예상 절감은 300ms로 표시됩니다.*

- 300 ms: 모바일 simulate 렌더 차단 예상 절감치
- 190 ms: 데스크톱 simulate 예상 절감치
- 730 ms: 모바일 devtools 예상 절감치
- 67 대 89 점: 모바일 simulate 대 devtools 성능 점수, 각 5회

### 화면 데이터를 노출하는 공개 업로드와 조용히 통과하는 구형 예제

시작 가이드 첫 설정인 `temporary-public-storage`는 화면 캡처와 고객명 텍스트가 든 HTML 보고서를 외부 파트너사 서버에 공개 링크로 올리므로 전송 직전 페이로드만 확인하고 차단했습니다.

업로드만 적으면 단언 단계가 통째로 생략되고 문서의 구형 `budgetPath` + `performance-budget` 예제는 Lighthouse 13에서 아무 검사 없이 통과하므로 `budgetsFile`이나 `resource-summary` 단언을 직접 써야 합니다.

*[그림] 전송 직전 가로챈 632,943B HTML 보고서입니다. 전체 캡처와 요청 URL, 화면 속 고객명까지 들어 있습니다.*

### 검증 결과

**된 것**

- 로컬 130회 반복 측정에서 동일 대상 점수 변동 2점 이내 유지
- `filesystem` 설정 시 Node 프로세스의 외부 네트워크 통신 0건
- 스크립트 크기 예산 단언으로 두 배 번들 차단 및 경량화 통과 검증
- 스크립트와 에이전트가 파싱하기 쉬운 JSON 판정 결과 생성

**안 된 것과 아쉬운 점**

- 두 배 번들, 412px 가로 넘침, 렌더 차단 폭을 종합 점수가 반영하지 못함
- 공식 문서 예제 두 곳이 단언 생략 및 무검사로 이어지는 함정 존재
- `@lhci/cli`가 내장 Lighthouse 버전을 13.6.0으로 고정
- 저장 파일명에 포트가 빠지고 결과 파일이 이중 저장되어 40회에 81MB 점유

### 적합한 상황

**적합한 경우**

- 패키지 변경 후 JS 번들 크기 회귀를 CI에서 차단할 때
- 최적화 전후 빌드를 동일 조건에서 5회씩 정량 비교할 때
- simulate와 devtools 점수 차이로 서버 지연 유무를 가려낼 때

**맞지 않는 경우**

- 성능 종합 점수 하나만으로 배포 통과 여부를 결정하려 할 때
- 반응형 가로 넘침이나 모달 포커스 이동 같은 동작을 검증할 때

### 활용 시나리오

- **의존성 수정 후 번들 크기 회귀를 막을 때** [직접 확인]: `resource-summary:script:size`와 TTI 예산을 걸어 종합 점수가 100점으로 같아도 두 배 번들을 정확히 차단했습니다.
- **최적화 전후 성능을 동일 조건에서 비교할 때** [직접 확인]: `filesystem` 대상으로 전후 빌드를 5회씩 측정해 `manifest.json`의 중앙값 대표 보고서로 비교했습니다.
- **스로틀링 모드 차이로 병목 원인을 구분할 때** [직접 확인]: simulate 67점 대 devtools 89점 격차로 서버 응답 대기 영향을 가려냈으며 상세 분석은 성능 트레이스가 필요합니다.
- **레거시 이관 전후 화면의 자산 크기를 비교할 때** [아이디어]: 구형과 신형 화면을 5회씩 재 JS 용량과 TBT 차이를 기록하는 아이디어이며 시각 비교는 별도 도구가 맡습니다.
- **코딩 에이전트의 자동 검증 단계에 연결할 때** [아이디어]: `assertion-results.json` 실패 감사 ID를 읽게 하고 동작 결함은 Playwright 검증을 병행하는 아이디어입니다.

### 설치 전 확인 사항

- [높음] `temporary-public-storage`는 화면 캡처와 텍스트가 담긴 보고서를 외부 공개 링크에 올리므로 사내 화면은 반드시 `filesystem`이나 자체 `lhci` 서버를 써야 합니다.
- [중간] 1회 패킷 로그 기준 Chrome for Testing 153 프로세스 자체에서 `android.clients.google.com` 등 Google 서버로 백그라운드 요청이 발생했습니다.
- [낮음] HOME 아래 `~/.config/configstore/lighthouse.json`이 생성되며 README 기본 안내는 전역 설치입니다.

### 시작 명령

종합 점수 대신 중앙값 기반 스크립트 크기 예산을 걸고 보고서를 로컬 폴더에만 남기는 구성입니다.

```
npm i -D @lhci/cli@0.16.1

# lighthouserc.json
{"ci": {
  "collect": {"url": ["http://127.0.0.1:4173/"], "numberOfRuns": 5},
  "assert": {"assertions": {
    "resource-summary:script:size": ["error", {"maxNumericValue": 250000, "aggregationMethod": "median"}],
    "categories:accessibility": ["error", {"minScore": 0.95}]
  }},
  "upload": {"target": "filesystem", "outputDir": "./lhci-reports"}
}}

npx lhci autorun
```

## 세 줄 요약

- Lighthouse CI는 `lhci autorun` 한 줄로 환경 점검, 기본 3회 수집, 단언 검사, 보고서 업로드를 연속 실행합니다. 시작 가이드가 안내하는 `temporary-public-storage`는 이번 측정 기준 632,943B 크기 전체 화면 스크린샷과 화면 텍스트가 담긴 HTML 보고서를 링크만으로 열리는 외부 저장소에 올리므로 로컬 보관 시에는 `--upload.target=filesystem`을 지정해야 합니다.
- Fieldbook 예제 결과물 8곳을 모바일, 데스크톱, 실제 스로틀링 조건에서 5회씩 총 130회 측정한 결과 로컬 성능 점수 표준편차는 0~0.7점으로 매우 안정적이었습니다. 반면 종합 점수는 실질적인 회귀를 가려내지 못해 첫 화면 JS가 290KB인 앱과 149KB로 줄인 앱 모두 100점, 412px 폭에서 684px로 넘치는 화면도 접근성 100점을 받았고 1.8초 지연된 렌더 차단 스크립트의 예상 절감치는 190~730ms로 과소 산출되었습니다.
- CI 품질 게이트로는 종합 점수 대신 `resource-summary:script:size` 같은 정량 자산 예산을 걸어야 두 배로 불어난 번들을 정확히 잡아냅니다. 문서의 `budgetPath`와 `performance-budget` 조합 예제는 Lighthouse 13에서 아무 검사 없이 통과하므로 피하고 레이아웃 넘침과 포커스 이동은 브라우저 QA로 보완해야 합니다.

프레임워크 스킬 검증의 마지막 순서로 주류 기준 도구인 Lighthouse CI를 직접 측정했습니다. 기존 Fieldbook FE 검증 가이드의 주류 기본값 표에 미검증 상태로만 올라 있던 항목을 실측 수치로 채우고 chrome-devtools-mcp 단발 트레이스 결과와 대조했습니다.

앞서 검증한 결과물들이 좋은 비교 대상이 되었습니다. nextjs-skills 글에서 `next-bundle-optimizer`로 초기 JS를 gzip 323,338B에서 181,043B로 44% 줄인 앱, react-doctor 글에서 100점을 받고도 취소 후 포커스가 `body`로 유실된 화면, chrome-devtools-mcp 글에서 1.8초 렌더 차단 스크립트의 예상 절감치가 137ms로 나왔던 데모 페이지입니다. Lighthouse 점수가 이 차이들을 구분하는지, 보고서 외부 전송 위험과 반복 측정 편차는 어떤지 확인했습니다.

## 반복 수집과 기준 단언, 보고서 보관을 묶은 구조

Lighthouse는 Chrome으로 페이지를 로드해 성능, 접근성, 권장사항, SEO 점수를 산출합니다. 기본값은 412×823 해상도, 배율 1.75 모바일 뷰포트와 Lantern 기반 `simulate` 스로틀링입니다. 빠르게 1회 로드한 기록에 느린 4G 회선과 4배 감속 CPU 모델을 대입해 추정하며 실제 회선과 CPU를 늦추는 `devtools` 모드도 선택할 수 있습니다. 보고서 JSON에서 확인한 성능 점수 가중치는 FCP 10, Speed Index 10, LCP 25, TBT 30, CLS 25이며 TTI와 JS 전송 크기는 점수 계산에 직접 반영되지 않습니다. 접근성 감사 76개는 axe-core 4.14 규칙이며 기본 예제에 해당하면서 가중치가 부여된 항목은 17개였습니다.

13.6.0과 13.7.0 보고서에는 다섯 번째 범주인 **Agentic Browsing**도 포함되어 있습니다. AI 에이전트 탐색 적합성을 평가하는 실험 단계 범주로 접근성 트리, WebMCP 도구 등록 및 스키마 3종, CLS, `/llms.txt`, `/.well-known/ard.json` ARD 매니페스트를 점검합니다.

Lighthouse CI인 LHCI는 이를 CI에서 여러 번 돌려 기준치와 대조하고 보관하는 래퍼입니다. 하위 명령인 `healthcheck`, `collect`, `assert`, `upload`, `server`, `wizard`, `open` 중 앞선 네 단계를 묶어 `autorun`으로 실행합니다. 업로드 대상 기본값인 `lhci`는 `http://localhost:9001/` 등 자체 호스팅 서버로, `temporary-public-storage`는 무료 외부 공개 저장소로, `filesystem`은 로컬 디렉터리로 저장합니다. 장기 이력 비교용 `@lhci/server`는 이번에 구동하지 않았습니다.

`autorun`의 단계별 실행 조건은 `packages/cli/src/autorun/autorun.js` 소스에 명확히 드러납니다.

```
// We'll run assertions if there's assert options OR they haven't configured anything to do with the results
if (ciConfiguration.assert || (!ciConfiguration.assert && !ciConfiguration.upload)) {
  const assertArgs = ciConfiguration.assert ? [] : [`--preset=lighthouse:recommended`];
  …
}
// We'll run upload only if they've configured the upload command
if (ciConfiguration.upload) { … }
```

별도 설정이 전혀 없으면 기본값으로 `lighthouse:recommended` 프리셋 단언만 실행하고 업로드는 생략합니다. 반대로 업로드만 설정하고 단언 절을 비워 두면 단언 단계 자체를 건너뛰므로 주의해야 합니다.

저장소는 Apache-2.0 라이선스에 2026-12-04 기준 스타 7,173개이며 Lighthouse 본체는 스타 31,299개, 최신 커밋은 2026-11-17자 947c579입니다. 2026-11-11 배포된 npm 최신 버전 `@lhci/cli` 0.16.1은 내부 `lighthouse` 의존성을 `13.6.0`으로 고정하고 있어 최신 13.7.0은 별도로 추가해 비교했습니다.

*[그림] chrome-devtools-mcp 데모 페이지 5회 측정 중 대표 실행본을 --upload.target=filesystem으로 로컬에 저장한 보고서입니다. 실제 1,802ms 지연된 /slow.js의 예상 절감 시간은 300ms로 표시됩니다. 전 항목 100점일 때는 보고서가 어두운 테마와 폭죽 화면으로 바뀌어 67점 보고서를 캡처했습니다.*

## 8개 실측 대상과 로컬 네트워크 격리 환경 검증

모든 작업은 `~/Desktop/Dev/OSS/work/lighthouse-ci/` 내부로 격리했습니다. 공식 안내인 `npm install -g @lhci/cli@0.16.x` 전역 설치 대신 작업 폴더에 버전을 고정해 설치하고 `env -i`와 가짜 HOME으로 감쌌습니다. 브라우저는 Playwright 캐시의 Chrome for Testing 153을 `CHROME_PATH`로 연결했고 디버깅 포트도 `--collect.settings.port=5259`로 고정했습니다. 여기에 `NODE_OPTIONS=--require`로 모든 DNS 조회와 TCP 소켓 연결을 기록하고 상위 저장소 git 정보를 읽지 않도록 `GIT_CEILING_DIRECTORIES`를 지정했습니다.

측정 대상은 앞선 검증에서 만든 결과물 8종이며 127.0.0.1의 5251~5258 포트에 각각 띄웠습니다.

| 식별자 | 구성 내용 | 구동 방식 |
| --- | --- | --- |
| base | React 19와 Vite 8 기반 공통 예제 주문 조회 화면 | `vite build` → `vite preview` |
| plain / fd | 관리자 화면 디자인 다듬기 과제의 무스킬 결과와 frontend-design 스킬 결과로 base 복사본에 실험 diff 적용 | 동일 |
| vas | vercel-agent-skills 검증의 디자인 세션 결과물 | 동일 |
| next-ref / next-before / next-after | nextjs-skills 검증의 Next.js 16.5 기본 앱, xlsx와 lodash 및 moment를 추가한 무거운 앱, `next-bundle-optimizer` 경량화 앱 | `next build` → `next start` |
| cdm-demo | 1.8초 렌더 차단 스크립트, 450ms 메인 스레드 루프, 2.2초 API 지연을 포함한 chrome-devtools-mcp 데모 페이지 | 해당 예제의 `server.mjs` |

Next.js 앱 세 개는 `cp -c` APFS 복제로 가져와 재빌드한 뒤 초기 JS gzip 크기가 기존 실측치인 180,518B / 323,338B / 181,043B와 정확히 일치함을 확인했습니다.

### 설치 스크립트 없는 210MB 패키지와 39MB Sentry 의존성

`npm install --ignore-scripts` 실행 전 의존성 트리의 `preinstall`, `install`, `postinstall` 스크립트를 전수 점검한 결과 0건이었고 레지스트리 설치 시 실행되지 않는 `prepare`만 18개 있었습니다. `@lhci/cli@0.16.1` 단독 설치는 6.6초에 패키지 323개, 210MB를 차지하며 기본 비활성 상태인 오류 보고용 Sentry SDK가 39MB로 가장 크고 `lighthouse` 22MB, `@paulirish/trace_engine` 17MB, `puppeteer-core` 12MB 순이었습니다. Lighthouse 13.7.0을 병행 설치한 전체 폴더는 7.2초, 380개 패키지, 331MB였습니다.

### 무설정 autorun 실행 시 환경 요인을 포함한 단언 실패 6건 발생

공통 예제 base 화면에 설정 파일 없이 URL만 전달해 기본 동작을 확인했습니다.

```
lhci autorun --collect.url=http://127.0.0.1:5251/ --collect.settings.port=5259
```

*실행 결과*

```
✅  .lighthouseci/ directory writable
⚠️   Configuration file not found
✅  Chrome installation found
Healthcheck passed!

Running Lighthouse 3 time(s) on http://127.0.0.1:5251/
Run #1...done.
Run #2...done.
Run #3...done.
Done running Lighthouse!

Checking assertions against 1 URL(s), 3 total run(s)

6 result(s) for http://127.0.0.1:5251/ :
  ✘  errors-in-console failure for minScore assertion
  ✘  meta-description failure for minScore assertion
  ✘  robots-txt failure for minScore assertion
  ✘  td-has-header failure for minScore assertion
  ✘  unused-javascript failure for maxLength assertion
  ⚠️  render-blocking-insight warning for maxLength assertion
…
assert command failed. Exiting with status code 1.
exit=1 elapsed=31s
```

31초 동안 3회 수집 후 `lighthouse:recommended` 단언을 수행하고 업로드는 건너뛰었습니다. 발생한 실패 6건 중 `errors-in-console`은 `/favicon.ico` 404 응답, `robots-txt`는 미존재 경로에 `index.html`을 반환하는 `vite preview` 특성 때문이었고 `unused-javascript`는 허용치 `maxLength: 0` 조건이라 일반 React 번들이면 대부분 실패합니다. 특히 `td-has-header`는 점수 가중치가 0인 항목이라 접근성 종합 점수가 100점임에도 단언에서는 실패로 잡혀 점수와 단언 기준의 차이를 보여 주었습니다.

### 화면 텍스트와 스크린샷을 외부에 올리는 공개 저장소 주의점

`lhci upload` 기본값은 자체 서버인 `lhci`지만 공식 Getting Started 가이드 첫 예제에는 아래 설정이 제시됩니다.

```
module.exports = {
  ci: {
    upload: {
      target: 'temporary-public-storage',
    },
  },
};
```

문서에도 링크 보유자 전원 열람 가능 경고가 있고 `docs/services-disclaimer.md`는 운영 주체가 Google이 아닌 파트너사 Eris Ventures LLC이며 업로드 데이터가 public information으로 분류되어 3일에서 5주간 보관된다고 명시합니다. 실제 외부 전송을 막기 위해 내부 `isomorphic-fetch`를 가로채 전송 페이로드만 기록했고 CI 환경 재현을 위해 `LHCI_BUILD_CONTEXT__GITHUB_REPO_SLUG=example-org/order-admin` 변수를 주었습니다.

```
lhci upload --target=temporary-public-storage   # fetch를 가로채는 스크립트를 끼워 실행
```

*실행 결과*

```
Uploading median LHR of http://127.0.0.1:5256/...success!
Open the report at https://stub.invalid/reports/1234.report.html
Error: Unable to determine current hash with `git rev-parse HEAD`. …

{"method":"GET","url":"https://us-central1-lighthouse-infrastructure.cloudfunctions.net/getUrlMap?slug=example-org%2Forder-admin","bodyBytes":0}
{"method":"POST","url":"https://us-central1-lighthouse-infrastructure.cloudfunctions.net/saveHtmlReport","headers":{"content-type":"text/html"},"bodyBytes":632943}
```

*[그림] 외부 공개 저장소로 전송될 뻔한 단일 HTML 보고서 내부입니다. 412×1305 전체 화면 캡처, 필름스트립 8장, 요청 URL 16개와 샘플 고객명 텍스트까지 포함되어 있으며 실제 네트워크 전송은 차단했습니다.*

전송 본문은 URL별 중앙값 대표 실행 HTML 보고서이며 내부 JSON에 화면 캡처와 DOM 스냅샷, 샘플 고객명 김하늘 문자열까지 그대로 담깁니다. 비공개 사내 관리자 화면에 그대로 적용하면 화면 데이터가 외부 공개 링크로 유출됩니다. 여기에 `uploadUrlMap`이 기본 false임에도 저장소 슬러그가 감지되면 `getUrlMap?slug=…` 조회 요청을 먼저 보냈습니다.

시작 가이드 첫 설정의 두 번째 함정은 업로드만 지정했을 때 단언 단계가 아예 생략된다는 점입니다. 앞서 6건 실패했던 앱에 업로드 대상만 설정해 실행하면 아래처럼 정상 통과합니다.

```
lhci autorun --collect.url=http://127.0.0.1:5252/ --collect.numberOfRuns=1 --upload.target=filesystem --upload.outputDir=./reports
```

*실행 결과*

```
Running Lighthouse 1 time(s) on http://127.0.0.1:5252/
Run #1...done.
Done running Lighthouse!

Dumping 1 reports to disk at …/runs/11-upload-only/reports...
Done writing reports to disk.

Done running autorun.
exit=0
```

단언 절을 함께 적지 않으면 CI 파이프라인이 항상 성공으로 끝납니다. 로컬 보관용 `filesystem` 대상은 보고서 HTML 및 JSON과 대표 실행 요약이 담긴 `manifest.json`을 생성합니다. 다만 기본 파일명 규칙인 `%%HOSTNAME%%-%%PATHNAME%%-%%DATETIME%%`에 포트 번호가 빠져 `127_0_0_1--2026_12_04_05_48_33.report.html`처럼 UTC 시각으로만 구분되었고 `.lighthouseci/` 수집 폴더와 업로드 폴더에 중복 저장되면서 8 URL × 5회 실행분이 81MB를 차지했습니다.

### Node 프로세스 무통신 확인과 Chrome 자체 백그라운드 연결

lhci 자체 텔레메트리는 없으며 소켓 기록에서도 lhci와 Lighthouse Node 프로세스는 로컬 디버깅 포트인 `127.0.0.1:5259`에만 연결되었습니다. Lighthouse 본체의 Sentry 오류 보고도 비대화형 실행이나 `CI` 환경변수 감지 시 자동으로 false로 고정되어 가짜 HOME에 저장됩니다.

*실행 결과*

```
$ cat ~/.config/configstore/lighthouse.json   # 가짜 HOME 기준
{
	"isErrorReportingEnabled": false
}
```

반면 Lighthouse가 띄운 Chrome 브라우저 프로세스에서는 외부 Google 서버 443 및 5228 포트 연결이 포착되었습니다. `--disable-background-networking`, `--disable-component-update`, `--disable-sync` 등 기본 차단 플래그가 모두 적용된 상태에서도 `--log-net-log` 캡처에서 외부 요청이 기록되었습니다.

*실행 결과*

```
# non-loopback URLs requested by Chrome for Testing 153 during one Lighthouse 13.7.0 run of http://127.0.0.1:5251/ (query strings removed)
21 https://www.google.com/
12 https://android.clients.google.com/c2dm/register3
4 http://clients2.google.com/time/1/current
4 https://accounts.google.com/ListAccounts
4 https://www.google.com/async/folae
4 https://update.googleapis.com/service/update2/json
4 https://android.clients.google.com/checkin
page URL inside non-loopback request URL: 0
```

이는 Chrome 바이너리 자체의 백그라운드 통신이며 요청 URL에 측정 대상 로컬 주소가 포함되지는 않았으나 패킷 본문까지는 복호화하지 않았습니다. 아울러 임시 브라우저 프로필은 `TMPDIR` 지정과 무관하게 시스템 `/var/folders/…/T/lighthouse.XXXXXXX.…` 아래 생성된 뒤 종료 시 삭제되었습니다.

### 로컬 고정 환경 130회 반복 측정에서 표준편차 0~0.7점의 높은 재현성

8개 대상을 5회씩 측정하는 구성을 `autorun`으로 실행했습니다. 모바일 simulate 40회에 416초, 데스크톱 40회에 412초, 실제 감속인 `throttlingMethod: devtools` 6개 대상 30회에 640초가 걸려 회당 약 10초, devtools 모드는 약 21초가 소요되었습니다.

```
{
  "ci": {
    "collect": {
      "url": ["http://127.0.0.1:5251/", "…", "http://127.0.0.1:5258/"],
      "numberOfRuns": 5,
      "settings": {"port": 5259}
    },
    "assert": {
      "assertions": {
        "categories:performance": ["error", {"minScore": 0.9}],
        "categories:accessibility": ["error", {"minScore": 0.95}],
        "largest-contentful-paint": ["error", {"maxNumericValue": 2500}],
        "total-blocking-time": ["warn", {"maxNumericValue": 200}],
        "resource-summary:script:size": ["error", {"maxNumericValue": 250000}]
      }
    },
    "upload": {"target": "filesystem", "outputDir": "./reports"}
  }
}
```

Lighthouse 13.6.0 모바일 기본 설정 5회 측정의 최솟값과 최댓값 범위입니다.

| 대상 | 성능 | 표준편차 | FCP ms | LCP ms | TBT ms | 접근성 / 권장 / SEO / Agentic | JS 전송 B |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base | 100 | 0 | 752~753 | 752~753 | 0 | 100 / 96 / 82 / 50 | 69,262 |
| plain | 100 | 0 | 752~755 | 752~755 | 0 | 96 / 96 / 82 / 50 | 70,751 |
| fd | 100 | 0 | 752~757 | 752~757 | 0 | 100 / 96 / 82 / 50 | 69,861 |
| vas | 100 | 0 | 753~760 | 753~760 | 0 | 100 / 96 / 82 / 50 | 69,917 |
| next-ref | 100 | 0 | 754~760 | 754~760 | 8~14 | 100 / 100 / 100 / 100 | 148,369 |
| next-before | 100 | 0 | 755~761 | 755~761 | 10~16 | 100 / 100 / 100 / 100 | 289,659 |
| next-after | 100 | 0 | 753~762 | 753~762 | 8~12 | 100 / 100 / 100 / 100 | 148,901 |
| cdm-demo | 66~67 | 0.4 | 1,052~1,055 | 3,007~3,011 | 1,454~1,514 | 100 / 96 / 91 / 100 | 217 |

측정 모드를 바꿨을 때의 성능 점수 범위도 일관되었습니다.

| 대상 | 모바일 simulate | 데스크톱 simulate | 모바일 devtools | 13.7.0 모바일 simulate |
| --- | --- | --- | --- | --- |
| base | 100 | 100 | 99 | 100 |
| plain | 100 | 100 | 99 | - |
| fd / vas | 100 | 100 | - | - |
| next-ref | 100 | 100 | 100 | - |
| next-before / next-after | 100 | 100 | 100 | 100 |
| cdm-demo | 66~67 | 88~90 | 89 | 66~67 |

LCP 변동 폭 역시 모바일 simulate 최대 9ms, 데스크톱 3ms 안팎이었고 fd 화면에서만 1회 202 → 324ms로 뛰었으며 devtools 모드는 14~37ms 범위였습니다. 내부 CPU 성능 지수인 `benchmarkIndex`가 3,654~4,594 사이로 변했음에도 점수는 흔들리지 않았습니다. 단 공유 CI 러너나 외부 광고 스크립트가 없는 로컬 localhost 조건이므로 실제 CI 환경 도입 시에는 사전 편차 측정이 필요합니다.

### 번들 44% 감소를 구분하지 못한 종합 점수와 정량 크기 예산의 차이

nextjs-skills 검증의 세 앱 측정 중앙값(5회 기준)을 나란히 비교했습니다.

|  | next-ref | next-before | next-after |
| --- | --- | --- | --- |
| Lighthouse `resource-summary` JS 전송 크기 | 148,369B | 289,659B | 148,901B |
| 모바일 simulate / devtools / 데스크톱 성능 점수 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| 모바일 simulate TTI | 1,536ms | 1,648ms | 1,537ms |
| 모바일 devtools TTI | 2,039ms | 2,818ms | 2,044ms |
| 모바일 devtools TBT | 15ms | 49ms | 14ms |
| simulate JS 실행 시간 `bootup-time` | 122ms | 161ms | 120ms |
| 미사용 JS `unused-javascript` | 30,307B | 138,506B | 30,307B |
| `lighthouse:recommended` 실패 건수 | 4건 | 동일 항목 4건 | 4건 |
| 크기 예산 `resource-summary:script:size ≤ 250000` | 통과 | 실패 | 통과 |

JS 전송량이 두 배 차이 나는데도 세 가지 측정 모드 모두 성능 점수 100점을 기록했습니다. 서버에서 초기 HTML을 미리 그려 내려주어 LCP가 스크립트 로드를 기다리지 않고 M5 Pro 연산 성능 덕분에 4배 감속 시뮬레이션에서도 TBT가 수십 ms에 머물렀기 때문입니다. 반면 점수 가중치에서 빠진 실제 스로틀링 TTI는 2,818ms → 2,044ms로 27% 단축되었습니다. 권장 프리셋 역시 `td-has-header`, `unused-javascript` 등 똑같은 실패 4건만 냈고 직접 설정한 스크립트 크기 예산만이 두 배 번들을 정확히 걸러냈습니다.

*실행 결과*

```
1 result(s) for http://127.0.0.1:5256/ :

  ✘  resource-summary.script.size failure for maxNumericValue assertion
       Resources Summary

        expected: <=250000
           found: 289659
      all values: 289659, 289659, 289659, 289659, 289659
```

결론 지표인 TTI 대신 JS 요청 수와 크기 같은 사실을 단언하라는 LHCI 공식 문제 해결 문서의 권고가 실측 수치로 입증된 결과입니다.

### 412px 가로 넘침과 포커스 유실을 놓치는 접근성 100점

앞서 390px 가로 넘침이 확인된 디자인 과제 세 화면을 Lighthouse 기본 모바일 폭인 412px에서 Playwright로 다시 측정했습니다.

| 대상 | 412px 기준 실제 문서 폭 | Lighthouse 접근성 | 권장사항 | 가로 넘침 탐지 감사 |
| --- | --- | --- | --- | --- |
| base | 412 | 100 | 96 | - |
| plain | 573 | 96(`color-contrast`) | 96 | 없음 |
| fd | 684 | 100 | 96 | 없음 |
| vas | 682 | 100 | 96 | 없음 |

*[그림] fd 결과 보고서입니다. 전체 화면 캡처가 412px 폭으로 잘려 표 내부 스크롤바만 보일 뿐 실제 문서 폭이 684px로 밀린 현상은 드러나지 않습니다.*

Lighthouse 13 기본 감사에는 구형 `content-width`처럼 가로 넘침을 검사하는 항목이 없고 `viewport-insight`는 메타 태그 존재 여부만 확인합니다. 기본 navigation 모드는 초기 로드만 수행하고 클릭 상호작용을 하지 않으므로 취소 후 포커스가 `body`로 빠지는 결함도 잡지 못합니다.

신규 Agentic Browsing 점수 역시 Vite 앱 네 벌은 50점, Next.js 세 벌과 데모 페이지는 2/2 만점인 100점으로 갈렸으나 실제 에이전트 친화도와는 무관했습니다. 미존재 경로에 `index.html`을 돌려주는 `vite preview` 때문에 `/llms.txt` H1 누락과 ARD 매니페스트 JSON 파싱 오류가 발생한 반면 404를 반환하는 Next.js에서는 해당 없음으로 처리되어 만점을 받았기 때문입니다. Vite 앱의 `robots-txt` 감점도 동일한 원인입니다.

### 실제 1.8초 렌더 차단을 190~730ms로 과소 추정하는 절감치

`<head>` 내 `/slow.js`가 1.8초 지연 응답하고 본문 말미에서 450ms 동안 메인 스레드를 점유하는 데모 페이지입니다. 보고서 네트워크 기록에도 실제 요청 시간 1,802ms가 찍혔습니다.

| 측정 방식 | 성능 점수 | FCP | LCP | TBT | 렌더 차단 예상 절감치 |
| --- | --- | --- | --- | --- | --- |
| Lighthouse 모바일 simulate | 67 | 1,055ms | 3,011ms | 1,454ms | 300ms |
| Lighthouse 데스크톱 simulate | 89 | 503ms | 955ms | 221ms | 190ms |
| Lighthouse 모바일 devtools | 89 | 2,939ms | 3,019ms | 0ms | 730ms |
| 2026-12-01 chrome-devtools-mcp 무스로틀링 트레이스 | - | - | 2,302ms | - | 137ms |

네 가지 측정 모두 원인 리소스로 `/slow.js`를 정확히 지목했으나 예상 절감 시간은 실제 1.8초보다 훨씬 작게 산출되었습니다. 특히 모바일 simulate FCP인 1,055ms는 스크립트 응답 시간 자체보다 짧아 시뮬레이션 모델이 순수 서버 대기 시간을 온전히 반영하지 못하는 것으로 추정됩니다. 반대로 450ms 루프는 simulate에서 4배로 불어나 TBT 1,454ms가 된 반면 devtools에서는 첫 페인트 이전에 끝나 TBT 0ms로 잡히면서 점수가 67점과 89점으로 갈렸습니다. 병목 파일 식별용으로는 유효하지만 예상 절감 ms 수치는 그대로 신뢰하기 어렵습니다.

### Lighthouse 13에서 조용히 무력화되는 구형 budgetPath 예제

정량 예산을 거는 정상 경로는 단언 절에 `resource-summary:<종류>:size|count`를 직접 적거나 `budgetsFile` 옵션으로 `budget.json`을 넘기는 두 가지이며 KB 단위로 200을 적으면 204,800B 기준이 적용되어 Lighthouse 13에서도 정상 작동합니다.

```
[{"path": "/*", "resourceSizes": [{"resourceType": "script", "budget": 200}], "timings": [{"metric": "interactive", "budget": 1600}]}]
lhci assert --budgetsFile=budget.json
```

*실행 결과*

```
2 result(s) for http://127.0.0.1:5256/ :
  ✘  interactive failure for maxNumericValue assertion
        expected: <=1600
           found: 1645.1831000000002
      all values: 1657.9953000000003, 1645.1831000000002, 1650.1932000000002, 1647.6426, 1646.5538999999999
  ✘  resource-summary.script.size failure for maxNumericValue assertion
        expected: <=204800
           found: 289659
…
exit=1
```

이때 기본 집계 방식이 `optimistic`이라 5회 중 가장 작은 값이 `found`로 채택되어 한 번이라도 기준 이하면 통과하므로 편차가 있는 CI에서는 `median` 지정을 권장합니다.

반면 공식 설정 문서의 수집 옵션 `"budgetPath": "./path/to/budgets.json"`과 단언 `"performance-budget": "error"` 조합을 무거운 앱 next-before에 그대로 적용하면 문제가 발생합니다.

*실행 결과*

```
Running Lighthouse 1 time(s) on http://127.0.0.1:5256/
Run #1...done.
Done running Lighthouse!

Checking assertions against 1 URL(s), 1 total run(s)

All results processed!

Done running autorun.
exit=0
budgetPath in configSettings: False | performance-budget audit: False | script bytes [289659]
```

200KB 상한을 훌쩍 넘긴 290KB 번들임에도 오류 없이 통과합니다. Lighthouse 13에서 `performance-budget` 감사와 `budgetPath` 옵션이 제거되었는데 LHCI 내부 `assertions.js`의 `getBudgetAssertionResults`가 해당 감사 결과가 비어 있으면 조용히 건너뛰도록 작성되어 있기 때문입니다. 일반 오타인 `largest-contentful-pain` 입력 시 즉시 `"largest-contentful-pain" is not a known audit.` 오류를 내는 것과 대비됩니다.

### 최신 Lighthouse 13.7.0 교차 검증

내장 13.6.0 대신 최신 13.7.0으로 base, next-before, next-after, cdm-demo 네 대상을 5회씩 총 215초 동안 재측정한 결과 수치는 사실상 동일했습니다. base는 100점에 LCP 751~753ms, next-before와 next-after는 100점에 TBT 각각 3~6ms 및 4~5ms, cdm-demo는 66~67점에 LCP 3,005~3,009ms, TBT 1,454~1,517ms, 예상 절감 300ms였으며 Agentic Browsing 일곱 감사도 그대로 유지되었습니다.

## 높은 측정 재현성과 종합 점수의 낮은 변별력, 문서 예제 함정의 장단점

### 장점

- 고정된 로컬 조건 130회 실행 내내 동일 대상 성능 점수가 최대 2점 이내, LCP는 simulate 10ms 이내 및 devtools 14~37ms 이내로 높은 반복 재현성을 보였습니다.
- `filesystem` 저장과 결합하면 Node 프로세스의 외부 네트워크 연결이 전혀 없어 사내 화면도 로컬 내부에서만 안전하게 점검할 수 있습니다.
- 스크립트 크기와 요청 개수 같은 정량 사실 단언이 정확히 작동해 종합 점수가 놓친 두 배 번들 회귀를 잡아냈습니다.
- `assertion-results.json`과 `manifest.json` 구조가 깔끔해 자동화 스크립트나 에이전트가 판정 결과를 파싱하기 쉽습니다.

### 한계

- 고성능 로컬 장비에서는 성능 점수가 100점에 수렴해 두 배 번들, 412px 가로 넘침, 1.8초 렌더 차단 폭을 종합 점수만으로는 구분하지 못했습니다.
- 공식 문서의 업로드 단독 예제와 구형 budgetPath 예제를 그대로 따라 하면 단언이 생략되거나 무력화되어 회귀가 조용히 통과합니다.
- `@lhci/cli`가 Lighthouse 13.6.0을 고정 의존성으로 묶어 두어 최신 패치 버전을 바로 쓰려면 별도 설치가 필요합니다.
- 저장 파일명에 포트 번호가 빠지고 수집 폴더와 업로드 폴더에 이중 저장되어 40회 실행에 81MB를 차지합니다.
- 210MB 설치 용량 중 기본 비활성 상태인 Sentry SDK가 39MB를 차지합니다.

> **주의: 비공개 사내 화면에는 temporary-public-storage를 절대 사용하면 안 됩니다**
>
> Getting Started 첫 예제인 `upload.target: 'temporary-public-storage'`를 쓰면 전체 화면 캡처, 필름스트립, 요청 URL, DOM 내 고객명 텍스트까지 담긴 보고서가 외부 파트너사 서버에 공개 링크로 업로드되며 `GITHUB_REPOSITORY` 같은 저장소 이름도 함께 조회됩니다. 반드시 로컬 `filesystem`이나 자체 구축한 `lhci` 서버를 지정하고 업로드 설정 시 단언 절도 함께 명시해야 합니다.

## 활용 시나리오

### 에이전트 작업 후 번들 크기 회귀 차단 게이트: 직접 확인

의존성 변경 작업 뒤에 `resource-summary:script:size`, `unused-javascript`, TTI 단언을 걸어 두면 종합 점수가 100점으로 같더라도 불어난 번들은 차단하고 최적화 결과는 통과시킵니다.

### 동일 조건 다회 측정 기반 개선 전후 로컬 비교: 직접 확인

`filesystem` 대상으로 변경 전후 빌드를 5회씩 측정하면 `manifest.json`이 자동으로 중앙값 대표 보고서를 골라 주어 스킬 A/B 비교 실험에 유용합니다.

### simulate와 devtools 교차 실행으로 병목 유형 분리: 직접 확인

동일 페이지가 두 스로틀링 모드에서 67점 대 89점으로 크게 벌어지면 서버 응답 지연이나 초기 페인트 전 동기 루프가 섞여 있다는 신호로 활용할 수 있으며 세부 분석은 성능 트레이스로 이어 갑니다.

### 레거시 현대화 전후 화면의 정량 지표 비교: 아이디어

구형 화면과 이관 화면을 동일 설정으로 5회씩 측정해 JS 용량, 요청 수, TBT 변화를 기록하되 업로드는 `filesystem`으로 고정하고 시각적 일치 여부는 별도 화면 비교 도구로 검증합니다.

### 코딩 에이전트 완료 검증 루프 연결: 아이디어

에이전트가 종합 점수 대신 `assertion-results.json`의 실패 감사 ID 목록을 읽도록 연결하고 가로 넘침과 포커스 이동은 Playwright 테스트와 짝지어 보완합니다.

## 점수 게이트 대신 정량 크기 예산과 로컬 파일 저장 조합으로 도입 권장

Lighthouse CI는 반복 실행과 정량 단언을 자동화하는 표준 도구로 적합하지만 성능 점수 90점 이상 같은 단순 점수 게이트로만 두면 실질적인 번들 비대화와 레이아웃 파손을 걸러내지 못합니다. 스크립트 용량과 요청 수 같은 사실 예산 위주로 단언을 구성하고 보고서는 로컬이나 자체 서버에만 보관하며 시각 및 상호작용 검증은 브라우저 QA와 함께 운영하기를 권합니다.

```
npm i -D @lhci/cli@0.16.1

# lighthouserc.json
{"ci": {
  "collect": {"url": ["http://127.0.0.1:4173/"], "numberOfRuns": 5},
  "assert": {"assertions": {
    "resource-summary:script:size": ["error", {"maxNumericValue": 250000, "aggregationMethod": "median"}],
    "categories:accessibility": ["error", {"minScore": 0.95}]
  }},
  "upload": {"target": "filesystem", "outputDir": "./lhci-reports"}
}}

npx lhci autorun
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Playwright 캐시 chromium-1243 내 Chrome for Testing 153.0.8010.12 |
| 설치 및 첫 실행 | `@lhci/cli@0.16.1` 패키지 323개, 210MB 설치 6.6초 및 기본 3회 첫 `autorun` 31초 |
| 라이선스와 스타 | Apache-2.0, 스타 7,173개 및 Lighthouse 본체 스타 31,299개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/lighthouse-ci` (93MB) |
| 폴더 밖에 남은 파일 | `~/.npm` 캐시 외 없음. `/var/folders/…/T/lighthouse.*` 임시 프로필은 매 실행 종료 시 삭제되었고 Lighthouse `configstore` 설정은 가짜 HOME인 `work/lighthouse-ci/home` 내부에만 생성됨 |
| 총 측정 횟수 | 5회 반복 묶음 26개 합산 130회 + 기본 3회, 네트워크 점검 4회, 예산 설정 점검 2회 |

```
# 설치(작업 폴더, 스크립트 끔)
npm install --ignore-scripts @lhci/cli@0.16.1 lighthouse@13.7.0

# 대상 띄우기(배정 포트 5251~5258)
vite build && vite preview --host 127.0.0.1 --port 5251 --strictPort      # base, plain, fd, vas
NEXT_TELEMETRY_DISABLED=1 next build && next start -H 127.0.0.1 -p 5255     # next-ref, before, after
PORT=5258 node server.mjs                                                  # cdm-demo

# 실행 래퍼: env -i, 가짜 HOME, CHROME_PATH=Chrome for Testing 153, GIT_CEILING_DIRECTORIES,
#            NODE_OPTIONS=--require net-trace.cjs (DNS·TCP 연결 기록)
lhci autorun --collect.url=http://127.0.0.1:5251/ --collect.settings.port=5259     # 기본
lhci autorun                                   # runs/02-mobile/lighthouserc.json (8 URL × 5)
lhci autorun                                   # runs/03-desktop (preset: desktop)
lhci collect                                   # runs/07-devtools (throttlingMethod: devtools, 6 URL × 5)
lighthouse <url> --port=5259 --output=json --output=html          # 13.7.0, 4 URL × 5
lighthouse http://127.0.0.1:5251/ --chrome-flags="--headless=new --log-net-log=netlog.json"
lhci upload --target=temporary-public-storage  # isomorphic-fetch를 가로채는 스크립트로, 전송 없음
lhci autorun --collect.url=http://127.0.0.1:5252/ --upload.target=filesystem   # 단언 건너뜀 확인
lhci assert --preset=lighthouse:recommended
lhci assert --budgetsFile=budget.json
lhci autorun                                   # runs/12-budgetpath (budgetPath + performance-budget)

# 412px 문서 폭
uv run --with playwright==1.63.0 python -I scripts/overflow412.py
```
