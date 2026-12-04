---
name: 2026-12-04-lighthouse-ci
description: "원문 글: Lighthouse CI로 에이전트 결과물을 5번씩 재 보니, 번들이 두 배여도 100점이었어요. Lighthouse를 같은 조건으로 여러 번 돌려 결과를 모으고(collect), 기준과 비교하고(assert), 보고서를 올리는(upload) GoogleChrome의 CI 도구예요."
metadata:
  type: "article"
  title: "Lighthouse CI로 에이전트 결과물을 5번씩 재 보니, 번들이 두 배여도 100점이었어요"
  date: "2026-12-04"
  repo: "GoogleChrome/lighthouse-ci"
  tags: ["FE", "성능", "CI", "접근성", "번들 분석", "개인정보"]
  reading_minutes: 30
  byline: "github.com/GoogleChrome/lighthouse-ci 읽는 데 30분 @lhci/cli 0.16.1(Lighthouse 13.6.0 포함) · Lighthouse 13.7.0 · 커밋 947c579"
  human_page: "../../site/2026-12-04-lighthouse-ci.html"
---

# Lighthouse CI로 에이전트 결과물을 5번씩 재 보니, 번들이 두 배여도 100점이었어요

Lighthouse를 같은 조건으로 여러 번 돌려 결과를 모으고(collect), 기준과 비교하고(assert), 보고서를 올리는(upload) GoogleChrome의 CI 도구예요.

## 세 줄 요약

- Lighthouse CI는 `lhci autorun` 한 줄로 점검 → 수집(기본 3회) → 단언 → 업로드를 이어 돌려요. 업로드는 설정해야만 돌고, 시작 가이드가 권하는 `temporary-public-storage`는 보고서 HTML(이번엔 632,943B, 전체 화면 스크린샷과 화면 속 글자 포함)을 링크만 있으면 누구나 여는 주소에 올려요. 로컬에만 두려면 `--upload.target=filesystem`이에요.
- Fieldbook 결과물 8곳을 모바일·데스크톱·실제 스로틀링으로 5번씩, 모두 130회 재 보니 로컬에서는 점수가 거의 흔들리지 않았어요(성능 점수 표준편차 0~0.7점). 문제는 점수가 실제 차이를 못 보여 준 거예요. 첫 화면 JS 290KB 앱과 149KB로 줄인 앱이 둘 다 100점이었고, 412px에서 페이지가 684px로 밀리는 화면이 접근성 100점이었고, 1.8초 걸리는 렌더 차단 스크립트의 예상 절감은 190~730ms로 나왔어요.
- CI 게이트로는 점수보다 `resource-summary:script:size` 같은 "사실" 예산이 맞았어요. 두 배 번들을 잡은 건 이것뿐이었어요. 문서의 `budgetPath` + `performance-budget` 예제는 Lighthouse 13에서 조용히 통과하니 피하고, 레이아웃·포커스는 브라우저 QA와 짝으로 두세요.

스킬 묶음 마지막 차례는 "주류 기준 도구"예요. Fieldbook의 FE 검증 가이드에는 흔히 쓰는 도구를 적는 "주류 기본값" 칸이 있는데, Lighthouse는 접근성 자동 검사 줄에 "(Fieldbook 미검증)"으로만 올라 있었어요. 성능 측정도 지금까지는 chrome-devtools-mcp 트레이스 몇 번이 전부였고요. 이번 글은 그 칸을 직접 잰 숫자로 채우려고 썼어요.

마침 앞선 글들에 비교할 거리가 쌓여 있었어요. nextjs-skills 글에서는 `next-bundle-optimizer` 스킬이 첫 화면 JS를 gzip 323,338B에서 181,043B로 44% 줄였어요. react-doctor 글에서는 100점을 받은 결과물이 취소 뒤 포커스를 `body`로 떨어뜨렸고요. chrome-devtools-mcp 글에서는 1.8초 걸리는 렌더 차단 스크립트를 성능 트레이스가 짚었지만 예상 절감은 137ms라고 했어요. 그렇다면 가장 널리 쓰는 성능 점수인 Lighthouse는 이런 차이를 보여 줄까요? 그리고 CI에 넣을 때 보고서는 어디로 가고, 같은 페이지를 다시 재면 점수가 얼마나 흔들릴까요?

## Lighthouse를 CI에서 여러 번 돌리는 도구

Lighthouse는 Chrome을 띄워 페이지를 한 번 로드하고 성능·접근성·권장사항·SEO 점수를 매겨요. 기본값은 모바일 화면(412×823, 배율 1.75)과 `simulate` 스로틀링이에요. 빠른 회선과 CPU로 한 번 로드한 기록을 가지고, 느린 4G와 4배 느린 CPU였다면 어땠을지 계산하는 방식(Lantern)이에요. 실제로 회선과 CPU를 늦추는 `devtools` 방식도 고를 수 있어요. 성능 점수는 지표 다섯 개의 가중합이에요. 보고서 JSON에서 확인한 가중치는 FCP 10, Speed Index 10, LCP 25, TBT 30, CLS 25였어요. TTI나 JS 크기는 점수에 직접 들어가지 않아요. 접근성 감사 76개는 axe-core 4.14 규칙이고, 그중 base 앱에 적용된 것 중 점수에 가중치가 있는 것은 17개였어요.

13.6.0과 13.7.0 보고서에는 다섯 번째 카테고리 **Agentic Browsing**이 있었어요. "AI 에이전트가 탐색하기 좋은 사이트"를 본다는 카테고리로, 접근성 트리, WebMCP 도구 등록·스키마 세 가지, CLS, `/llms.txt`, ARD 매니페스트(`/.well-known/ard.json`)를 봐요. 설명에 "still under development and subject to change"라고 적혀 있어요.

Lighthouse CI(LHCI)는 이 Lighthouse를 CI에서 여러 번 돌리고, 결과를 기준과 비교하고, 어딘가에 보관하는 도구예요. 명령은 `healthcheck`, `collect`, `assert`, `upload`, `server`, `wizard`, `open`이 있고, 보통은 이것들을 이어 돌리는 `autorun`을 써요. 업로드 대상은 세 가지예요. 기본값 `lhci`는 직접 띄운 LHCI 서버(`http://localhost:9001/`)이고, `temporary-public-storage`는 무료 공개 저장소, `filesystem`은 로컬 폴더예요. 결과를 오래 쌓아 비교하는 대시보드는 별도 패키지 `@lhci/server`인데, 이번에는 띄우지 않았어요.

`autorun`이 무엇을 언제 돌리는지는 코드가 가장 정확해요(`packages/cli/src/autorun/autorun.js`).

```
// We'll run assertions if there's assert options OR they haven't configured anything to do with the results
if (ciConfiguration.assert || (!ciConfiguration.assert && !ciConfiguration.upload)) {
  const assertArgs = ciConfiguration.assert ? [] : [`--preset=lighthouse:recommended`];
  …
}
// We'll run upload only if they've configured the upload command
if (ciConfiguration.upload) { … }
```

정리하면 설정이 아무것도 없으면 `lighthouse:recommended` 프리셋으로 단언만 하고 업로드는 하지 않아요. 업로드만 설정하고 단언을 설정하지 않으면 단언을 건너뛰어요. 이 둘째 줄이 뒤에서 함정이 돼요.

레포는 Apache-2.0, 별 7,173개(Lighthouse 본체는 31,299개, 2026-12-04)이고, 마지막 커밋은 947c579(2026-11-17)예요. npm 최신은 `@lhci/cli` 0.16.1(2026-11-11)인데 의존성에 `lighthouse`가 `13.6.0`으로 정확히 고정돼 있어요. Lighthouse 최신은 13.7.0이라, 최신 Lighthouse는 따로 깔아 돌렸어요.

*[그림] --upload.target=filesystem으로 로컬에 남긴 보고서(chrome-devtools-mcp 글의 데모 페이지, 5회 중 대표 실행). 이 페이지의 /slow.js는 실제로 1,802ms 걸렸는데 렌더 차단 예상 절감은 300ms로 나왔어요. 모든 카테고리가 100점이면 보고서가 어두운 테마로 바뀌고 폭죽이 터져서, 대표 화면은 67점짜리로 골랐어요.*

## 직접 써 봤어요

작업은 `~/Desktop/Dev/OSS/work/lighthouse-ci/` 안에서만 했어요. README는 `npm install -g @lhci/cli@0.16.x`로 전역 설치를 안내하지만, 저는 작업 폴더에 버전을 고정해 설치했어요. 실행은 `env -i`와 가짜 HOME으로 감쌌고, 브라우저는 Playwright 캐시에 이미 있던 Chrome for Testing 153을 `CHROME_PATH`로 줬어요. Chrome 디버깅 포트도 무작위 대신 `--collect.settings.port=5259`로 고정했어요. 그리고 Node가 시작될 때 모든 DNS 조회와 TCP 연결을 기록하는 작은 스크립트를 `NODE_OPTIONS=--require`로 끼워, lhci와 Lighthouse가 어디에 연결하는지 봤어요. 감싸는 Fieldbook 저장소의 git 정보를 읽지 않게 `GIT_CEILING_DIRECTORIES`도 걸었어요.

잰 대상은 앞선 글들의 결과물 여덟 곳이에요. 모두 127.0.0.1의 배정 포트(5251~5258)에 띄웠어요.

| 이름 | 무엇 | 띄운 방법 |
| --- | --- | --- |
| base | 공통 예제 주문 조회 화면(React 19 + Vite 8) | `vite build` → `vite preview` |
| plain / fd | 디자인 과제("관리자용으로 보기 좋게 다듬어 주세요")의 스킬 없음 결과 / frontend-design 결과. 실험대 diff를 base 복사본에 적용 | 같음 |
| vas | vercel-agent-skills 글의 디자인 세션 결과 | 같음 |
| next-ref / next-before / next-after | nextjs-skills 글의 Next.js 16.5 기준 앱 / xlsx·lodash·moment를 넣은 무거운 앱 / `next-bundle-optimizer`가 줄인 앱 | `next build` → `next start` |
| cdm-demo | chrome-devtools-mcp 글의 데모 페이지(1.8초 렌더 차단 스크립트, 450ms 메인 스레드 루프, 2.2초 API) | 그 글의 `server.mjs` |

Next.js 앱 세 개는 APFS 복제(`cp -c`)로 가져와 다시 빌드했고, 그 글의 측정 스크립트로 첫 화면 JS(gzip)를 다시 재 보니 180,518B / 323,338B / 181,043B로 그 글의 숫자와 같았어요.

### 설치: 210MB, 설치 스크립트는 없음

`npm install --ignore-scripts`로 넣기 전에 의존성 트리의 `preinstall`·`install`·`postinstall`을 훑었는데 하나도 없었어요(`prepare`만 18개 있고, 레지스트리 설치에서는 돌지 않아요). `@lhci/cli@0.16.1`만 넣으면 6.6초, 323개 패키지, 210MB예요. 가장 큰 것은 Sentry SDK(39MB)로, Lighthouse의 오류 보고(기본 꺼짐)에 쓰여요. 그다음이 `lighthouse` 22MB, `@paulirish/trace_engine` 17MB, `puppeteer-core` 12MB예요. Lighthouse 13.7.0까지 함께 넣은 작업용 폴더는 7.2초, 380개, 331MB였어요.

### 설정 없이 autorun: 31초, 단언 실패 6건

먼저 공통 예제 base에 설정 파일 없이 URL만 주고 돌렸어요.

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

코드대로 3번 수집하고 `lighthouse:recommended`로 단언했고, 업로드는 하지 않았어요. 실패 이유를 하나씩 보면 앱의 문제라기보다 측정 환경이 섞여 있어요. `errors-in-console`은 `/favicon.ico` 404였고, `robots-txt`는 `vite preview`가 없는 경로에 `index.html`을 돌려줘서 생겼어요. `unused-javascript`는 "안 쓰는 JS가 한 줄이라도 있으면 실패"(`maxLength: 0`)라 React 앱이면 거의 걸려요. 재미있는 건 `td-has-header`예요. 이 감사는 접근성 점수 가중치가 0이라 base의 접근성 점수는 100인데, 프리셋은 실패로 잡았어요. 점수와 단언이 다른 말을 하는 첫 사례였어요.

### 업로드: 기본값과 공개 저장소

`lhci upload`의 기본 대상은 `lhci`(직접 띄운 서버)지만, Getting Started 가이드의 첫 설정은 이거예요.

```
module.exports = {
  ci: {
    upload: {
      target: 'temporary-public-storage',
    },
  },
};
```

가이드도 "링크만 있으면 누구나 볼 수 있다"고 굵게 경고하고, 서비스 안내 문서(`docs/services-disclaimer.md`)는 이 저장소를 Google이 아니라 파트너사 Eris Ventures LLC가 운영하고, 올린 데이터는 "public information"이며 3일에서 5주 보관된다고 적어요. 그래서 실제로는 올리지 않고, lhci 안의 `isomorphic-fetch`를 가로채 무엇을 보내려는지만 기록했어요. GitHub Actions처럼 저장소 이름이 잡히는 환경을 흉내 내려고 `LHCI_BUILD_CONTEXT__GITHUB_REPO_SLUG=example-org/order-admin`을 줬어요.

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

*[그림] 공개 저장소로 가려던 HTML 보고서 하나에 든 것. 전체 페이지 스크린샷(412×1305), 필름스트립 8장과 마지막 화면, 요청 16개의 URL, 화면 속 글자(예제 앱의 고객 이름)까지 들어 있어요. 실제 전송은 없었어요.*

올라가는 것은 URL마다 대표(중앙값) 실행 하나의 HTML 보고서예요. 그 안에 보고서 JSON이 통째로 들어 있어서, 화면 스크린샷과 DOM 조각(예제 앱의 고객 이름 "김하늘"이 그대로 있었어요)이 함께 가요. 사내 관리 화면이라면 화면에 보이는 데이터가 공개 URL로 나가는 셈이에요. 그리고 `uploadUrlMap`이 기본값 false인데도, 저장소 이름을 알 수 있으면 이전 결과를 찾으려고 `getUrlMap?slug=…`를 먼저 물어요. 마지막 오류는 제가 git 정보를 막아서 GitHub 상태 체크 단계에서 난 것이고, 업로드는 그 전에 이미 끝난 뒤였어요.

가이드의 첫 설정에는 함정이 하나 더 있어요. 업로드만 설정하면 앞에서 본 코드대로 단언을 건너뛰어요. 단언 6건에 걸리는 plain 앱에 업로드 대상만 주고 돌리면 이렇게 끝나요.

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

가이드는 다음 단계에서 단언을 더하라고 하지만, 첫 단계에서 멈추면 CI는 늘 초록불이에요. 로컬에만 남기는 `filesystem` 대상은 보고서 HTML·JSON과 `manifest.json`(URL별 대표 실행 표시와 점수 요약)을 써요. 파일 이름 패턴 `%%HOSTNAME%%-%%PATHNAME%%-%%DATETIME%%`에는 포트가 없고 시각은 UTC라서, 포트만 다른 URL 여덟 개는 `127_0_0_1--2026_12_04_05_48_33.report.html`처럼 시각으로만 구분됐어요. 수집 폴더(`.lighthouseci/`)와 업로드 폴더에 같은 내용이 두 벌 생겨서 8 URL × 5회가 81MB였어요.

### 텔레메트리와 네트워크

lhci 코드에는 텔레메트리가 없어요. Node 쪽 기록을 보면 모든 실행에서 lhci와 Lighthouse 프로세스가 연결한 곳은 `127.0.0.1:5259`(Chrome 디버깅 포트)뿐이었어요. Lighthouse 본체에는 Sentry 오류 보고가 있는데 기본은 꺼져 있어요. 터미널(TTY)에서 처음 실행하면 "May we anonymously report runtime exceptions…?"라고 묻고, TTY가 아니거나 `CI` 변수가 있으면 묻지 않고 false로 정해요. lhci는 Lighthouse를 자식 프로세스로 돌리니 늘 false인데, 그 선택을 HOME에 저장해요.

*실행 결과*

```
$ cat ~/.config/configstore/lighthouse.json   # 가짜 HOME 기준
{
	"isErrorReportingEnabled": false
}
```

Chrome 쪽은 달랐어요. 실행 중 Lighthouse가 띄운 Chrome의 소켓을 보니 Google 주소(443, 5228 포트)로 연결이 있었어요. 그래서 Lighthouse 13.7.0을 한 번 더 돌리며 `--log-net-log`로 Chrome 네트워크 로그를 받았어요. chrome-launcher 기본 플래그(`--disable-background-networking`, `--disable-component-update`, `--disable-sync` 등)가 모두 붙어 있었는데도 이런 요청이 나갔어요.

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

Lighthouse가 아니라 Chrome 자체의 백그라운드 요청이고, 측정하는 페이지 URL이 요청 URL에 들어간 경우는 없었어요(본문까지는 보지 않았어요). 일반 Chrome에서도 같은지는 재지 않았어요. 실행마다 쓰는 임시 프로필은 `TMPDIR`을 바꿔 줬는데도 시스템 임시 폴더(`/var/folders/…/T/lighthouse.XXXXXXX.…`)에 생겼고, 실행이 끝나면 지워졌어요.

### 같은 페이지를 5번씩: 로컬에서는 거의 흔들리지 않았어요

여덟 곳을 5번씩 재는 설정 파일을 만들고 `autorun`으로 돌렸어요. 모바일 기본값(simulate) 40회가 416초, 데스크톱 프리셋 40회가 412초, 실제로 회선과 CPU를 늦추는 `throttlingMethod: devtools`로 여섯 곳 30회가 640초 걸렸어요. 실행 1회에 약 10초, devtools 방식은 약 21초예요.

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

모바일 기본값 5회의 결과예요(Lighthouse 13.6.0, 값은 5회의 최소~최대).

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

다른 방식으로 재도 같았어요. 성능 점수 범위만 모으면 이래요.

| 대상 | 모바일 simulate | 데스크톱 simulate | 모바일 devtools | 13.7.0 모바일 simulate |
| --- | --- | --- | --- | --- |
| base | 100 | 100 | 99 | 100 |
| plain | 100 | 100 | 99 | - |
| fd / vas | 100 | 100 | - | - |
| next-ref | 100 | 100 | 100 | - |
| next-before / next-after | 100 | 100 | 100 | 100 |
| cdm-demo | 66~67 | 88~90 | 89 | 66~67 |

LCP 범위도 좁았어요. 모바일 simulate는 한 대상 안에서 최대 9ms, 데스크톱은 3ms 안팎이었고(fd 한 번만 202 → 324ms), devtools 방식은 실제로 늦추는 만큼 14~37ms로 조금 더 벌어졌어요. Lighthouse가 기록한 이 맥의 CPU 성능 지수(`benchmarkIndex`)는 실행마다 3,654~4,594로 움직였는데 점수는 그대로였어요. 다만 이건 같은 맥에서 localhost 페이지를 잰 결과라는 점을 꼭 감안해야 해요. LHCI 문제 해결 문서가 꼽는 편차의 원인은 느리고 바쁜 CI 머신, 광고·분석 같은 외부 스크립트, 무작위 동작이에요. 셋 다 이번 조건에는 없었고, 다른 작업과 함께 쓰는 맥이라 CPU를 일부러 꽉 채우는 실험은 하지 않았어요.

### 번들 −44%는 점수에 보였을까

nextjs-skills 글의 세 앱을 나란히 놓으면 이래요. 값은 5회 중앙값이에요.

|  | next-ref | next-before | next-after |
| --- | --- | --- | --- |
| JS 전송 크기(Lighthouse `resource-summary`) | 148,369B | 289,659B | 148,901B |
| 성능 점수(모바일 simulate / devtools / 데스크톱) | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| TTI, 모바일 simulate | 1,536ms | 1,648ms | 1,537ms |
| TTI, 모바일 devtools | 2,039ms | 2,818ms | 2,044ms |
| TBT, 모바일 devtools | 15ms | 49ms | 14ms |
| JS 실행 시간(`bootup-time`), simulate | 122ms | 161ms | 120ms |
| 안 쓰는 JS(`unused-javascript`) | 30,307B | 138,506B | 30,307B |
| `lighthouse:recommended` 실패 | 4건 | 4건(같은 항목) | 4건 |
| 예산 `resource-summary:script:size ≤ 250000` | 통과 | 실패 | 통과 |

JS가 두 배인데 점수는 모든 방식에서 100이었어요. 이 앱은 첫 화면 HTML을 미리 만들어 두는 구조라 LCP가 JS를 기다리지 않고, M5 Pro에서는 CPU를 4배 늦춘 계산으로도 TBT가 수십 ms에 그쳐요. 점수에 들어가지 않는 TTI는 실제 스로틀링에서 2,818ms → 2,044ms(−27%)로 차이가 컸어요. 권장 프리셋도 두 앱에 똑같은 실패 4건(`td-has-header`, `unused-javascript`, 경고 둘)을 냈어요. "JS가 조금이라도 남으면 실패"라 줄어든 것을 구분하지 못한 거예요. 두 배 번들을 갈라낸 건 직접 적은 크기 예산 하나였어요.

*실행 결과*

```
1 result(s) for http://127.0.0.1:5256/ :

  ✘  resource-summary.script.size failure for maxNumericValue assertion
       Resources Summary

        expected: <=250000
           found: 289659
      all values: 289659, 289659, 289659, 289659, 289659
```

LHCI 문제 해결 문서도 같은 말을 해요. "Assert facts over conclusions (start with assertions on the number and size of your JavaScript requests rather than the value of TTI)." 이번 결과가 그 문장의 실측이었어요.

### 100점과 실제 화면

디자인 과제 결과 세 벌은 앞선 글들에서 390px 가로 넘침이 확인된 화면이에요. Lighthouse 자신의 모바일 화면 폭인 412px에서도 그런지 Playwright로 다시 쟀어요.

| 대상 | 412px에서 문서 폭 | Lighthouse 접근성 | 권장사항 | 넘침을 짚은 감사 |
| --- | --- | --- | --- | --- |
| base | 412 | 100 | 96 | - |
| plain | 573 | 96(`color-contrast`) | 96 | 없음 |
| fd | 684 | 100 | 96 | 없음 |
| vas | 682 | 100 | 96 | 없음 |

*[그림] fd 결과. Lighthouse의 전체 페이지 스크린샷은 412px로 잘려서 표 안의 가로 스크롤 막대만 보이고 페이지가 밀리는 건 보이지 않아요. 같은 412px 화면의 실제 문서 폭은 684px이에요.*

Lighthouse 13에는 예전의 `content-width` 같은 "내용이 화면 폭에 맞는가" 감사가 기본 설정에 없었고, `viewport-insight`는 viewport 메타 태그만 봐서 통과했어요. 탐색(navigation) 모드는 페이지를 한 번 로드할 뿐 클릭하지 않으니, react-doctor 글에서 본 "취소 뒤 포커스가 `body`로" 같은 상호작용 문제도 볼 수 없어요. 같은 축의 결과가 axe-core 글에도 있어요. Lighthouse 접근성 감사가 axe-core 규칙이라, axe 0건이 접근성 통과가 아니듯 Lighthouse 100점도 그래요.

새 Agentic Browsing 점수도 비슷했어요. Vite 앱 네 벌은 50점, Next.js 앱 세 벌과 데모 페이지는 100점(2/2)이었는데, 이유를 보면 에이전트 친화도와는 관계가 없었어요. `vite preview`는 없는 경로에 `index.html`을 돌려주니 `/llms.txt`가 "File is missing a required H1 header", ARD 매니페스트가 "Malformed JSON in manifest: SyntaxError: Unexpected token '<', "<!doctype "..."로 실패했어요. Next.js는 404를 돌려주니 두 감사가 "해당 없음"이 돼 만점이었어요. 즉 이 화면들에서는 "모르는 경로에 HTML을 돌려주는가"를 잰 셈이에요. 같은 이유로 Vite 앱은 `robots-txt`에서도 깎였어요.

### 렌더 차단 1.8초, 예상 절감은 190~730ms

chrome-devtools-mcp 글의 데모 페이지는 `<head>`의 `/slow.js`가 1.8초 늦게 오고, 본문 끝에서 450ms 동안 메인 스레드를 붙잡아요. Lighthouse 보고서에 기록된 `/slow.js`의 요청 시간은 실제로 1,802ms였어요.

| 측정 | 성능 | FCP | LCP | TBT | 렌더 차단 예상 절감 |
| --- | --- | --- | --- | --- | --- |
| Lighthouse 모바일 simulate | 67 | 1,055ms | 3,011ms | 1,454ms | 300ms |
| Lighthouse 데스크톱 simulate | 89 | 503ms | 955ms | 221ms | 190ms |
| Lighthouse 모바일 devtools | 89 | 2,939ms | 3,019ms | 0ms | 730ms |
| chrome-devtools-mcp 트레이스(2026-12-01 글, 스로틀링 없음) | - | - | 2,302ms | - | 137ms |

네 방식 모두 `/slow.js`를 원인으로 정확히 짚었지만, 예상 절감은 실제 1.8초보다 한참 작았어요. 모바일 simulate의 FCP 1,055ms는 `/slow.js` 하나가 실제로 걸린 시간보다도 짧아요. 계산 모델이 서버가 붙잡고 있던 1.8초를 그대로 옮기지 않는 것으로 보여요(추정, 계산 코드는 따라가 보지 않았어요). 반대로 450ms 루프는 simulate에서는 4배로 계산돼 TBT 1,454ms가 됐고, devtools에서는 루프가 첫 화면 전에 끝나 TBT 0ms였어요. 같은 페이지가 스로틀링 방식에 따라 67점과 89점으로 갈린 거예요. 원인을 짚는 데는 쓸 만하고, 절감 숫자는 믿지 않는 편이 맞았어요. chrome-devtools-mcp 글에서 내린 판단과 같아요.

### 예산 설정의 함정

예산은 두 가지로 걸 수 있어요. 하나는 위처럼 단언에 `resource-summary:<종류>:size|count`를 직접 쓰는 것이고, 다른 하나는 `budget.json`을 `budgetsFile`로 주는 것이에요. 후자는 LHCI가 단언으로 바꿔 줘서 Lighthouse 13에서도 잘 돌았어요(KB 단위라 200은 204,800B로 바뀌어요).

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

`found`가 5회 중 가장 좋은 값인 것도 눈여겨볼 점이에요. 단언의 기본 집계 방식이 `optimistic`이라서, 한 번이라도 기준을 넘으면 통과해요. 이번처럼 편차가 작으면 상관없지만 편차가 큰 환경이라면 `median`을 명시하는 편이 낫겠어요(이번에 비교해 보지는 않았어요).

문제는 설정 문서의 "Budgets.json" 예제예요. 수집 설정에 `"budgetPath": "./path/to/budgets.json"`을 넣고 `"performance-budget": "error"`로 단언하라고 적혀 있는데, 그대로 next-before에 돌리면 이렇게 끝나요.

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

200KB 예산을 넘는 290KB인데 통과예요. Lighthouse 13에는 `performance-budget` 감사가 없고 `budgetPath`도 설정에 남지 않았어요. 그런데 LHCI는 이 감사 이름을 따로 처리하는 코드(`assertions.js`의 `getBudgetAssertionResults`)가 있어서, 결과가 없으면 아무것도 내지 않고 넘어가요. 감사 이름을 `largest-contentful-pain`처럼 틀리게 쓰면 `"largest-contentful-pain" is not a known audit.`으로 실패하는 것과 대조적이에요.

### Lighthouse 13.7.0으로 다시

LHCI 안의 13.6.0 대신 최신 13.7.0을 따로 돌려 base, next-before, next-after, cdm-demo를 5번씩 다시 쟀어요(215초). 숫자는 거의 같았어요. base 100(LCP 751~753ms), next-before·next-after 100(TBT 3~6ms, 4~5ms), cdm-demo 66~67(LCP 3,005~3,009ms, TBT 1,454~1,517ms, 렌더 차단 예상 절감 300ms). Agentic Browsing 카테고리도 같은 일곱 감사로 있었어요.

## 써 보니

### 좋았던 점

- 고정한 조건에서 반복성이 좋았어요. 130회 동안 같은 대상의 성능 점수는 최대 2점 안에서 움직였고, LCP는 simulate 방식에서 대부분 10ms 안, devtools 방식에서 14~37ms 안이었어요.
- `filesystem` 대상과 함께 쓰면 lhci·Lighthouse의 Node 프로세스는 localhost 밖으로 나가지 않았어요. 사내 화면도 로컬에서 닫아 쓸 수 있어요(Chrome 자체의 백그라운드 요청은 별개예요).
- 크기·개수 같은 "사실" 단언은 정확했어요. 두 배 번들을 잡은 것도, 줄인 뒤 통과시킨 것도 이것이었어요.
- `assertion-results.json`과 `manifest.json`이 기계가 읽기 좋은 형태라, 에이전트나 스크립트가 결과를 이어받기 쉬워요.

### 아쉬웠던 점

- 점수가 이번에 본 실제 차이 세 가지(두 배 번들, 412px 넘침, 1.8초 렌더 차단의 크기)를 보여 주지 못했어요. 로컬에서 빠른 맥으로 재면 성능 점수가 100에 몰려 변별력이 거의 없었어요.
- 문서 예제 두 곳이 조용히 통과하는 설정으로 이어졌어요. 가이드의 첫 설정(업로드만)은 단언을 건너뛰고, Budgets.json 예제는 Lighthouse 13에서 아무것도 검사하지 않아요.
- `@lhci/cli`가 Lighthouse 버전을 13.6.0으로 고정해서 최신 13.7.0을 쓰려면 따로 깔아야 했어요.
- 보고서 파일 이름에 포트가 빠지고, 수집 폴더와 업로드 폴더에 같은 결과가 두 벌 쌓여요(40회 81MB).
- 설치가 210MB이고 그중 39MB가 기본으로 꺼진 오류 보고용 Sentry SDK예요.

> **주의: temporary-public-storage는 사내 화면에 쓰지 마세요**
>
> Getting Started의 첫 설정이 `upload.target: 'temporary-public-storage'`예요. 올라가는 HTML 보고서에는 전체 페이지 스크린샷, 필름스트립, 요청 URL, 화면 속 글자가 모두 들어 있고, 링크를 아는 누구나 볼 수 있으며, 운영은 Google이 아닌 파트너사가 해요. 저장소 이름을 알 수 있는 환경(GitHub Actions의 `GITHUB_REPOSITORY` 등)에서는 저장소 이름도 함께 물어요. 로컬은 `filesystem`, 오래 쌓으려면 직접 띄운 `lhci` 서버를 쓰고, 업로드를 설정할 때는 단언도 함께 설정하세요.

## 어디에 써먹을 수 있을까

### 에이전트가 고친 앱의 번들 회귀 게이트 (해 봄)

nextjs-skills의 번들 최적화처럼 에이전트가 의존성을 바꾸는 작업 뒤에 `resource-summary:script:size`와 `unused-javascript`, TTI 예산을 걸어 두면, 점수가 100에 머물러도 두 배 번들은 막고 줄인 결과는 통과시켜요. 이번에 그대로 확인한 조합이에요.

### 개선 전후를 같은 조건으로 비교하는 로컬 보고서 (해 봄)

`filesystem` 대상으로 전후 두 벌을 5번씩 재면 `manifest.json`에 대표 실행이 표시돼요. 스킬 A/B 비교처럼 "같은 조건, 여러 번"이 필요한 실험대에 쓰기 좋았어요.

### 스로틀링 방식을 바꿔 원인 가르기 (해 봄)

같은 페이지가 simulate와 devtools에서 크게 갈리면(데모 페이지 67점 대 89점) 서버 대기나 렌더 차단이 섞여 있다는 신호였어요. 숫자보다 어느 요청이 원인인지 보는 용도로 쓰고, 자세한 건 성능 트레이스로 넘어가면 돼요.

### 레거시 현대화의 as-is/to-be 비교 (아이디어)

같은 화면의 옛 버전과 새 버전을 같은 설정으로 5번씩 재면 JS·요청 수·TBT 차이를 숫자로 남길 수 있어요. 사내 화면이니 업로드는 반드시 `filesystem`으로 두고요. 화면이 같은지는 Lighthouse가 아니라 화면 비교 도구의 몫이에요.

### 에이전트 확인 단계에 붙이기 (아이디어)

에이전트에게 점수 대신 `assertion-results.json`의 실패 감사 ID를 읽게 하면 "100점이니 끝"이라는 판단을 피할 수 있을 것 같아요. 레이아웃 넘침과 포커스 같은 동작은 Playwright 확인을 함께 붙여야 하고요.

## 마치며

Lighthouse CI는 FE 검증의 주류 기본값으로 둘 만해요. 다만 "성능 점수 90 이상" 같은 점수 게이트로 쓰면 이번 실험대에서는 아무것도 걸러 내지 못했어요. JS 크기·요청 수·특정 감사 같은 사실 예산으로 쓰고, 업로드는 로컬이나 직접 띄운 서버로, 레이아웃과 상호작용은 브라우저 QA와 짝으로 두는 게 이번 결과에서 나온 결론이에요. 편차는 로컬 고정 조건에서는 작았으니, CI 머신에서 처음 붙일 때 같은 페이지를 5번 돌려 그 환경의 편차부터 재 보길 권해요.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Chrome for Testing 153.0.8010.12(Playwright 캐시의 chromium-1243) |
| 설치·첫 실행까지 | `@lhci/cli@0.16.1` 설치 6.6초(210MB, 323개), 첫 `autorun` 31초(3회) |
| 라이선스 · 스타 | Apache-2.0 · ★ 7,173 (Lighthouse ★ 31,299, 2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/lighthouse-ci` (93MB) |
| 폴더 밖에 남은 것 | 없음. npm 캐시(`~/.npm`)만 썼고, Chrome 임시 프로필(`/var/folders/…/T/lighthouse.*`)은 실행마다 지워졌어요. Lighthouse의 `configstore` 파일은 가짜 HOME(`work/lighthouse-ci/home`)에 생겼어요. |
| 측정 횟수 | 5회 묶음 26개(130회) + 기본 3회, 네트워크 확인 4회, 설정 확인 2회 |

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
