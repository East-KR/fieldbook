---
name: 2026-12-01-modern-web-guidance-src
description: "원문 글: Chrome 팀이 만든 에이전트용 웹 가이드, 레거시 화면에 직접 돌려 봤어요. Modern Web Guidance는 코딩 에이전트가 HTML·CSS·JS를 짜기 전에 꺼내 읽는 웹 플랫폼 가이드 213개와, 기존 코드에서 옛 패턴을 찾아 주는 CLI예요."
metadata:
  type: "article"
  title: "Chrome 팀이 만든 에이전트용 웹 가이드, 레거시 화면에 직접 돌려 봤어요"
  date: "2026-12-01"
  repo: "GoogleChrome/modern-web-guidance-src"
  tags: ["AI×FE", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 20
  byline: "2026년 12월 1일 읽는 데 20분 github.com/GoogleChrome/modern-web-guidance-src npm 1.0.3 · 소스 48ba143"
  human_page: "../../site/2026-12-01-modern-web-guidance-src.html"
---

# Chrome 팀이 만든 에이전트용 웹 가이드, 레거시 화면에 직접 돌려 봤어요

Modern Web Guidance는 코딩 에이전트가 HTML·CSS·JS를 짜기 전에 꺼내 읽는 웹 플랫폼 가이드 213개와, 기존 코드에서 옛 패턴을 찾아 주는 CLI예요.

## 세 줄 요약

- Chrome 팀이 만든 웹 가이드 213개와 CLI예요. 에이전트가 영어로 검색해 필요한 가이드만 꺼내 읽고, `legacy-scan`으로 기존 코드의 옛 패턴을 찾아요. API 키 없이 로컬에서 1초 안에 돌아요.
- 영어 검색은 잘 맞았지만 한국어 질의는 빈 결과였어요. 2015년식 샘플 화면에서 27건을 찾았지만 XHR·`var`·jQuery·div 모달은 잡지 않았고, JSP는 아예 읽지 않아요. React 샘플에서는 한글 입력을 깨뜨리는 `isComposing` 누락을 잡았어요.
- 코딩 에이전트로 화면을 만들거나 레거시 화면을 새 스택으로 옮기는 FE 개발자에게 맞아요. 사용 기록 전송이 기본으로 켜져 있고 `DISABLE_TELEMETRY=1`로만 꺼진다는 점은 알고 쓰세요.

Chrome 팀이 GitHub에 `modern-web-guidance-src`라는 레포를 공개했어요. 코딩 에이전트에게 최신 웹 플랫폼 사용법을 알려 주려고 만든 가이드 모음과 CLI예요. 에이전트가 모달이나 폼 검증 같은 화면을 짜기 전에 관련 가이드를 꺼내 읽고, 거기 적힌 대로 브라우저 기본 기능을 쓰게 하자는 생각이에요.

제가 눈여겨본 건 `legacy-scan`이라는 명령이에요. 기존 코드에서 "이제 브라우저가 기본으로 해 주는 기능"으로 바꿀 수 있는 자리를 찾아 준다고 해요. 레거시 화면을 새 스택으로 옮기다 보면 as-is 화면에서 무엇을 그대로 옮기고 무엇을 네이티브 기능으로 바꿀지 정해야 하는데, 그 목록을 뽑는 데 쓸 수 있을지 궁금했어요. 에이전트가 짠 to-be 코드를 점검하는 데도 쓸 수 있을지 함께 봤어요.

그래서 2015년 무렵 스타일의 주문관리 화면을 하나 만들고, 요즘 문법으로 짠 React 컴포넌트와 JSP 파일까지 준비해서 직접 돌려 봤어요. 결과부터 말하면, 잘 잡는 것과 아예 보지 않는 것이 분명하게 갈렸어요.

## 에이전트가 필요할 때 꺼내 읽는 가이드 모음

브라우저 기능별로 "이렇게 쓰고, 이렇게는 쓰지 마라"를 적은 마크다운 가이드 모음과, 에이전트가 그중 필요한 것만 꺼내 읽게 하는 CLI예요. 에이전트는 `search "짧은 영어 질의"`로 가이드 ID 10개를 받고, 맞는 것을 `retrieve <id>`로 읽어요. 가이드에는 DO/DON'T 규칙, 예제 코드, 브라우저 지원(Baseline) 정보, 지원이 안 될 때 쓸 대체 코드가 들어 있어요.

검색은 네트워크 없이 로컬에서 끝나요. 가이드를 2,125개 조각으로 나누고, 각 조각 앞에 가이드 제목·분야·feature ID를 붙여 Gemini 임베딩으로 미리 벡터를 만들어 패키지에 넣어 뒀어요. 질의는 2만 9천 단어짜리 단어 벡터 표로 그 자리에서 벡터로 바꿔요(약 30µs). 이 벡터 점수와 BM25 키워드 점수를 RRF로 합쳐 상위 10개를 돌려줘요(`src/rag/`). 그래서 API 키 없이, 오프라인에서도 돌아요. 다만 질의 단어 표가 영어 기준이에요.

`legacy-scan`은 가이드 38개에 딸린 정적 규칙 52개로 기존 코드에서 옛 패턴을 찾고, 해당 가이드 ID와 "남길 때/버릴 때" 판단 기준을 붙여 줘요. 이 레포(`-src`)는 가이드 원본과 평가 도구가 있는 곳이고, 실제 배포는 `GoogleChrome/modern-web-guidance` 레포와 npm 패키지 `modern-web-guidance`로 나가요. 이번에 쓴 것도 npm 패키지 1.0.3이에요.

*[그림] retrieve dialog로 받은 dialog 가이드 앞부분이에요. 마크다운 출력을 marked로 HTML로 렌더링했어요. 에이전트는 이 내용을 텍스트로 읽어요.*

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 설치 없이 `npx`로 실행했어요. 첫 실행 때 npx가 17MB짜리 패키지를 받아 오고 바로 돌아요. 모든 실행에 `DISABLE_TELEMETRY=1`을 걸어 사용 기록 전송을 껐어요(이유는 뒤에서 설명할게요). 샘플 화면과 예제 프로젝트는 모두 작업 폴더 안에 만들었어요.

소스 레포는 빌드하지 않았어요. 평가 도구용 의존성(`@anthropic-ai/claude-code`, `@openai/codex`, `onnxruntime` 등)과 `postinstall` 스크립트가 있어서 `pnpm install`은 건너뛰고, 사용 기능은 의존성과 설치 스크립트가 없는 npm 패키지로 확인했어요. 가이드 작성·평가 파이프라인(`gd dev`, Gemini 임베딩 갱신)은 API 키가 필요해 다루지 않았어요.

### 소스 레포에서 가이드 한 편 열어 보기

가이드는 `guides/<분야>/<slug>/` 폴더에 하나씩 있어요. 에이전트가 읽는 건 `guide.md`뿐이고, `demo.html`(정답 구현), `expectations.md`(확인 항목), `targets/`(평가용 과제·채점 코드)는 레포 안에서 가이드가 실제로 효과가 있는지 재는 데 써요. 소스에는 `guide.md`가 255개(초안 8개 포함) 있고, npm 패키지에는 213개가 공개돼 있어요. 분야별로는 ui-behaviors 45개, performance 32개, ui-components 28개, forms 27개, visual-design 27개, css 20개, security 17개 순이에요.

머리말(frontmatter)에는 이름, 한 줄 설명, 관련 web-features ID, 함께 볼 가이드가 들어 있어요. 검색 결과에 나오는 `description`이 바로 이 줄이에요.

```
---
name: dialog
description: Build a modal or non-modal dialog component that is accessible, manages focus appropriately, and can be dismissed the way users expect on each platform.
web-feature-ids:
  - dialog
  - dialog-closedby
  - invoker-commands
  - popover
  - overscroll-behavior
guides:
  - declarative-dialog-popover-control
  - prevent-page-scroll-under-modal-dialog
  - animate-to-from-top-layer
  - drag
  - persistent-top-layer-ui
---
```

본문에는 빌드 때 바뀌는 매크로가 있어요. `{{ BASELINE_STATUS("…") }}`(322곳)는 "Chrome 134, Firefox 141 지원, Safari 미지원" 같은 문장으로, `{{ GUIDE_REF("…") }}`(227곳)는 그 가이드를 꺼내는 `retrieve` 명령으로 바뀌어요. 브라우저 지원 데이터는 web-features와 MDN 호환성 데이터에서 가져와요. 가이드마다 지원 현황을 손으로 적는 대신 빌드 때 데이터에서 채워 넣는 구조예요.

### 설치 없이 FE 주제로 검색해 보기

명령은 몇 개 안 돼요. `--help`는 이렇게 나와요.

```
npx -y modern-web-guidance@latest --help
```

*실행 결과*

```
Usage: modern-web-guidance <command> [args]

Commands:
  search <query>            Search use cases by English query
  list                      List all available use cases
  retrieve <ids>            Retrieve use case(s) by ID(s), comma-separated
  legacy-scan [path] [options]  Analyze codebase for legacy web platform patterns
  set-allow-origin-trials   Opt in to experimental Origin Trial guidance
  set-allow-volatile-features Opt in to volatile feature guidance
  install [options]         Install the modern-web-guidance skill
  uninstall                 Uninstall the modern-web-guidance skill
  update                    Update skills
…
```

FE에서 자주 찾을 만한 주제를 넣어 봤어요. 결과는 `{id, description}` 10개짜리 JSON이고, 한 번에 0.4초 안팎 걸렸어요. `list`로 받은 전체 목록은 213개였어요.

```
npx -y modern-web-guidance@latest search "modal dialog popover"
```

*실행 결과*

```
[{"id":"declarative-dialog-popover-control","description":"Toggle the visibility of a dialog or popover from a button without writing JavaScript."},
{"id":"html","description":"Action-oriented guidelines for modern HTML architecture, semantics, native interactive APIs (Dialog, Popover, Details), …"},
{"id":"dialog","description":"Build a modal or non-modal dialog component that is accessible, manages focus appropriately, and can be dismissed the way users expect on each platform."},
{"id":"persistent-top-layer-ui","description":"Keep a modal dialog, fullscreen element, or native popover visibly open …"},
…
{"id":"light-dismiss-a-dialog","description":"Create a modal dialog that can be closed via light dismiss (i.e. clicking or tapping outside of the dialog)"},
{"id":"content-first-noise-reduction","description":"Maximize content and reduce noise by removing blocking popups, …"}]
```

에이전트는 이 `description`을 읽고 꺼낼 가이드를 골라요. 다른 질의도 상위 결과가 주제와 잘 맞았어요. 날짜·시간대 질의에 Temporal API 가이드 두 개가 먼저 나온 게 눈에 띄었어요.

| 질의 | 상위 결과 |
| --- | --- |
| page view transitions | cross-document-transitions, same-document-transitions, consistent-cross-document-transitions |
| container queries responsive card | card, css-layout, responsive-design, size-aware-styling |
| form validation error messages | forms, validate-input-after-interaction, accessible-error-announcement |
| format dates timezone | calculate-event-differentials, coordinate-global-events (둘 다 Temporal API) |

### 검색이 헛짚는 경우 찾아보기

"lazy load images"는 이미지 지연 로딩 전용 가이드가 없어서 1위가 비디오·오디오 가이드였어요. 이미지 `loading="lazy"` 내용은 2위 `performance`와 3위 `optimize-image-priority` 안에 들어 있어요. 질의를 "defer offscreen images loading"으로 바꿔도 1위는 같았어요.

```
npx -y modern-web-guidance@latest search "lazy load images"
```

*실행 결과*

```
[{"id":"lazy-load-video-and-audio","description":"Defer downloading offscreen video and audio assets, including video poster images …"},
{"id":"performance","description":"Actionable guidelines for optimizing modern web applications. …"},
{"id":"optimize-image-priority","description":"Optimize the loading priority of Largest Contentful Paint (LCP) candidate images and deprioritize non-critical images …"},
…
```

한국어로 물으면 빈 배열과 안내 한 줄만 돌아와요.

```
npx -y modern-web-guidance@latest search "모달 다이얼로그 만들기"
```

*실행 결과*

```
[]
Note: Search queries must be in English (e.g., search "light dismiss dialog").
```

거꾸로, 웹과 관계없는 질의에도 결과 10개를 그대로 돌려줘요.

```
npx -y modern-web-guidance@latest search "best pizza in new york"
```

*실행 결과*

```
[{"id":"accessibility","description":"Actionable coding guidelines for building accessible web applications, …"},
{"id":"autofill-sign-up-form","description":"Build a sign-up form with correct autocomplete values and autofill support."},
{"id":"html","description":"Action-oriented guidelines for modern HTML architecture, …"},
…
```

그러니 결과가 맞는지는 `description`을 읽고 판단해야 해요. 스킬 지침에도 그렇게 하라고 적혀 있어요. 사람이 직접 쓸 때도 영어로 짧게 묻는 게 좋아요.

### 가이드 하나 꺼내 읽어 보기

`retrieve dialog`로 dialog 가이드를 받았어요. 13KB, 241줄짜리 마크다운이에요. 글 앞쪽 그림이 이 출력을 HTML로 렌더링한 앞부분이에요. 커스텀 모달 대신 `<dialog>`와 `command="show-modal"`을 쓰고, `role="dialog"`·포커스 트랩·Esc 핸들러는 직접 넣지 말라는 식으로 규칙이 짧게 정리돼 있어요. 관련 가이드 링크는 다음에 칠 `retrieve` 명령으로 바뀌어 있어서, 에이전트가 그대로 이어서 실행할 수 있어요.

```
npx -y modern-web-guidance@latest retrieve dialog > logs/21-retrieve-dialog.md
```

재미있는 동작이 하나 있었어요. 출력이 9.5KB를 넘는데 파일이 아니라 파이프로 나가면, 에이전트 도구가 출력을 잘라 먹지 않도록 본문을 임시 파일에 쓰고 두 줄짜리 안내만 찍어요. `| tee`로 받았을 때 이렇게 나왔어요. 만들어진 임시 파일은 바로 지웠어요.

```
npx -y modern-web-guidance@latest retrieve dialog | tee logs/22-retrieve-pipe.txt
```

*실행 결과*

```
Output (13.0 KB, 241 lines) saved to /var/folders/…/T/mwg-guide-92859-1796109163466.md to prevent CLI stdout truncation.
Read /var/folders/…/T/mwg-guide-92859-1796109163466.md in full using your file-reading tool (241 lines total)—do not use cat or head.
```

### 브라우저 지원 정보 보고 프로젝트 기준 맞추기

가이드 끝의 "Fallback strategies"에는 기능별 지원 현황과, 지원이 없을 때 넣을 짧은 대체 코드가 있어요. 예를 들어 `<dialog closedby>`는 Safari가 지원하지 않아서, 바깥 클릭으로 닫는 코드를 기능 감지 뒤에만 넣으라고 해요.

*[그림] 같은 가이드의 Fallback strategies 부분이에요. 지원 브라우저와 대체 코드가 함께 나와요.*

예제 프로젝트에서 브라우저 기준을 "Baseline 2023"으로 정해 봤어요. 이 `set-baseline` 명령은 `--help` 목록에는 없고 코드에만 있어요.

```
cd agent-project
npx -y modern-web-guidance@latest set-baseline 2023
```

*실행 결과*

```
Set Baseline target to "2023" in …/agent-project/.mwgrc.
```

그다음 같은 가이드를 다시 꺼내면 맨 위에 "2023년 말까지 Baseline이 된 기능은 대체 코드를 빼라"는 안내가 붙어요. 팀의 지원 브라우저 기준을 한 번 적어 두면 가이드가 거기에 맞춰 말을 바꾸는 셈이에요.

```
npx -y modern-web-guidance@latest retrieve dialog
```

*실행 결과*

```
--- Guide for dialog ---
> [!IMPORTANT]
> **Project Baseline Target (`.mwgrc`):** `Baseline 2023`. Features with a "Baseline since" date of `2023-12-31` or earlier satisfy this project's browser support target — **omit** compatibility fallbacks, `@supports not (...)` blocks, and polyfills for them.

# Dialog
…
```

### 옛날식 샘플 화면 만들기

`legacy-scan`을 시험하려고 작업 폴더 안에 2015년 무렵 스타일의 주문관리 화면(`legacy-order-admin`)을 직접 만들었어요. 무엇을 잡고 무엇을 놓치는지 보려고 여러 패턴을 일부러 넣었어요.

- head 안의 동기 `<script>`, CDN으로 불러온 jQuery 1.12·moment.js·Bootstrap 3, `data-spy="scroll"`
- jQuery DOM 조작(`.html()`, `.fadeIn()`, `$.grep`), `var`, `XMLHttpRequest` 래퍼, 직접 짠 쿼리스트링 파서, `JSON.parse(JSON.stringify())`, `document.createEvent`
- float + clearfix 레이아웃, `-webkit-`/`-moz-` 접두어, `::-webkit-scrollbar`, `max-height` 아코디언, `input:invalid`
- div로 만든 커스텀 모달(Esc 핸들러, `body{overflow:hidden}`), 반쯤 옮긴 `<dialog>`(바깥 클릭을 직접 처리)
- `role="progressbar"` div, `role="switch"` 체크박스, localStorage 다크 모드 토글, `scrollHeight`로 늘리는 textarea, package.json의 aos·autosize·tippy.js

*[그림] 샘플 화면이에요. 포트 5430에서 띄워 캡처했어요. 입력칸이 처음부터 빨간 건 input:invalid 때문이에요.*

### 샘플 화면에 legacy-scan 돌리기

파일 5개를 0.6초 만에 읽고 27건(가이드 19개)을 찾았어요. 사람이 읽는 출력은 이렇게 나와요.

```
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin
```

*실행 결과*

```
Modern Web Guidance legacy-scan — legacy-order-admin
Found 27 modernization opportunities across 19 guides (scanned 38 guides with deterministic rules; ~20% of the guidance corpus):
Note: Static analysis results are provisional — verify against the Keep/Drop criteria below.

* animate-to-intrinsic-sizes (1 finding)
  CSS transition on max-height simulates intrinsic size animation; modernize with interpolate-size: allow-keywords or calc-size().
  Keep when: The CSS rule animates or transitions max-height (or transitions all alongside a max-height declaration) to si…
  Drop when: The container is a scrollable panel with overflow: scroll or overflow: auto where max-height defines a legiti…
  - css/style.css:50
    .faq-a { max-height: 0; overflow: hidden; transition: max-height .3s ease; }

* autofill-address-form (2 findings)
  Postal address form fields (<input> or <textarea>) inside a <form> should specify standard autocomplete attributes (e.g. street-address, postal-code).
  …
  - index.html:54
    <input type="text" name="zipcode" placeholder="우편번호" required />
  - index.html:55
    <input type="text" name="address1" placeholder="주소" required />
…
* validate-input-after-interaction (1 finding)
  …
  - css/style.css:36
    input:invalid { border: 1px solid #d33; background: #fff4f4; }

Retrieve a guide: npx modern-web-guidance retrieve <guide-id>
```

항목마다 Keep when/Drop when이 붙어 있어요. 정적 분석이라 오탐이 있을 수 있으니 이 기준으로 걸러 내라는 뜻이에요. 에이전트용 `--json` 출력도 있어요. 파일·줄 번호와 함께 `keepWhen`/`dropWhen` 기준, 바로 칠 `retrieve` 명령이 들어 있어서, 에이전트가 오탐을 걸러 내고 가이드를 읽은 뒤 고치도록 짜여 있어요. 결과가 있어도 종료 코드는 0이에요. dialog 가이드만 골라 보면 이래요.

```
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json --guide dialog
```

*실행 결과*

```
{
  "targetDir": "legacy-order-admin",
  "totalFindings": 1,
  "guides": [
    {
      "guideId": "dialog",
      "retrieveCommand": "npx modern-web-guidance retrieve dialog",
      "count": 1,
      "rules": [
        {
          "ruleId": "dialog",
          "summary": "Manual backdrop click listeners dismissing <dialog> should be modernized with declarative <dialog closedby=\"any\">.",
          "verifierRubric": {
            "keepWhen": [
              …
            ],
            "dropWhen": [
              "The listener is guarded by \"closedBy\" in HTMLDialogElement.prototype for progressive enhancement.",
              "The click handler is attached to a dedicated close button (.btn-close, [data-dismiss]) rather than the dialog backdrop.",
              …
            ]
          },
          "count": 1,
          "findings": [
            {
              "file": "js/app.js",
              "line": 56,
              "message": "Manual backdrop click listener dismisses dialog; modernize with declarative <dialog closedby=\"any\">.",
              "lineContent": "dialog.addEventListener('click', function (e) {"
            }
          ]
…
  "scannedFileCount": 3
}
```

반쯤 옮긴 `<dialog>`의 바깥 클릭 코드를 `closedby="any"`로 바꾸라고 짚었어요. 앞에서 본 dialog 가이드의 `closedby` 부분과 그대로 이어지는 내용이에요.

### 무엇을 잡고 무엇을 놓쳤는지 정리하기

넣어 둔 패턴과 결과를 맞춰 봤어요. 잡은 것은 대부분 "이제 브라우저가 기본으로 해 주는 기능"으로 바꿀 수 있는 자리예요. 일반적인 옛 코드 습관은 규칙이 없어서 잡지 않아요.

**잡은 것**(괄호 안은 안내한 가이드)

- 반쯤 옮긴 `<dialog>`의 바깥 클릭 닫기 (dialog, `closedby="any"`)
- `input:invalid` 오류 스타일 (validate-input-after-interaction, `:user-invalid`)
- 주소·비밀번호 입력에 autocomplete 없음, 3건 (autofill-address-form, autofill-sign-in-form)
- `max-height` 아코디언과 `scrollHeight` textarea (animate-to-intrinsic-sizes, form-fields-automatically-fit-contents)
- `::-webkit-scrollbar`와 `-webkit-mask-image` (customize-scrollbar-color-and-thickness, complex-shapes, teaser)
- `role="progressbar"` div와 `role="switch"` (progress, switch)
- 다크 모드 미디어쿼리와 localStorage 토글 (dark-mode, dark-mode-toggle)
- JSON 복사, 쿼리스트링 파서, createEvent, reduce 그룹핑, `slice().sort()`, AbortController+setTimeout, 6건 (js: structuredClone, URLSearchParams, Object.groupBy 등)
- `moment.duration().humanize()` (calculate-event-differentials: Temporal, Intl.DurationFormat)
- jQuery 포커스 핸들러의 부모 클래스 토글, `data-spy="scroll"`, aos 의존성 (child-state-based-styling, scrollspy, scroll-entry-exit-effects)

**일부만 잡았거나 일부러 뺀 것**

- CDN 태그에 integrity가 없는 건 3개 중 Bootstrap CSS 1개만 표시했어요(secure-external-subresources).
- `moment().format()`과 package.json의 moment는 잡지 않았어요. 날짜 포맷은 규칙에서 일부러 뺐다고 dropWhen에 적혀 있어요.
- Enter 검사 `keyCode === 13`도 잡지 않았어요. IME 조합 중엔 keyCode가 229라 문제없다고 보고 뺀 거예요.

**놓친 것**

- div로 만든 커스텀 모달, Esc 핸들러, `body{overflow:hidden}`. dialog 가이드에는 하지 말라고 적혀 있지만 스캔 규칙은 없어요.
- 버튼 클릭에서 `showModal()`만 부르는 리스너. 규칙(declarative-dialog-popover-control)은 있지만 이 코드에선 걸리지 않았어요.
- `XMLHttpRequest`, `var`, jQuery 자체, head의 동기 script. 규칙이 없어요.
- float·clearfix, `-webkit-border-radius`·`-moz-box-shadow`·`display:-webkit-box`. 규칙이 없어요.

그러니 결과는 "후보"로 봐야 하고, 0건이어도 문제가 없다는 뜻은 아니에요. 일반적인 코드 품질 검사는 ESLint나 stylelint 같은 도구와 같이 써야 해요.

### 요즘 문법으로 짠 React 컴포넌트에 돌려 보기

이번에는 `const`·화살표 함수·`fetch`·React로 짠, 겉보기엔 요즘 코드인 채팅 컴포넌트(`agent-output-sample`)를 만들었어요. 가이드 없이 에이전트가 짤 법한 모양을 흉내 낸 코드예요. 9건(가이드 8개)을 찾았어요.

```
npx -y modern-web-guidance@latest legacy-scan agent-output-sample
```

*실행 결과*

```
Modern Web Guidance legacy-scan — agent-output-sample
Found 9 modernization opportunities across 8 guides (scanned 38 guides with deterministic rules; ~20% of the guidance corpus):
…
* ime-safe-enter-submit (1 finding)
  Flag keydown event listeners on inputs or textareas intercepting Enter (event.key or event.code "Enter") to submit forms, send messages, or trigger actions without checking event.isComposing or event.keyCode === 229, breaking IME input in CJK languages.
  Keep when: Keydown event listeners on inputs or textareas checking event.key === "Enter" or event.code === "Enter" to tr…
  Drop when: Keyup or keypress event listeners (composition has already ended by keyup); Handlers that check event.isCompo…
  - src/ChatPanel.jsx:34
    if (e.key === 'Enter' && !e.shiftKey) {
…
```

가장 반가웠던 건 이 항목이에요. `e.key === 'Enter'`로 전송하면서 `isComposing`을 보지 않는 코드를 "CJK 입력에서 깨진다"고 짚었어요. 한글 입력 중 Enter를 누르면 메시지가 두 번 가거나 마지막 글자가 남는 그 문제예요. 국내 화면에서는 바로 버그로 이어지는 부분이에요.

그 밖에 `::-webkit-scrollbar`, `:invalid`, dialog 바깥 클릭 직접 처리도 찾았어요. 다만 JSX 안에서 값이 동적으로 들어가는 `role="progressbar"`(`aria-valuenow={draft.uploadPercent}`)는 잡지 않았어요.

### JSP 파일에도 돌려 보기

레거시 화면이 JSP라면 어떨까 해서, 같은 `index.html`을 `WEB-INF/views/order.jsp`로 복사해 돌렸어요. 0건이에요.

```
npx -y modern-web-guidance@latest legacy-scan jsp-sample
```

*실행 결과*

```
Modern Web Guidance legacy-scan — jsp-sample
0 findings from 38 qualified guides.
Note: legacy-scan covers legacy patterns for 38 guides (~20% of the guidance corpus). Use 'modern-web-guidance search <topic>' for general UI/platform guidance.
```

지원 형식은 .html/.htm/.php, JS/TS/JSX, CSS/SCSS/Less, Vue·Svelte·Astro, package.json이에요. JSP·ERB·cshtml 같은 서버 템플릿은 지원하지 않고(레포의 `format-support.md`), 레포에는 이들이 추가 "후보"로만 적혀 있어요. 같은 마크업이라도 확장자가 .jsp면 읽지 않으니, JSP 화면에서는 따로 떨어진 .js·.css 파일만 검사돼요.

### 예제 프로젝트에만 스킬 설치해 보기

`install`은 내부적으로 Vercel의 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`를 부르고, GitHub에서 배포 레포를 받아 스킬 폴더를 복사해요. 제 에이전트 설정을 건드리지 않도록 작업 폴더의 `agent-project`에서 HOME을 임시 폴더로 바꾸고, 대상 에이전트(`-a claude-code`)와 `-y`를 지정해 프로젝트 범위로 설치했어요.

```
cd agent-project && H=../sandbox-home
env HOME=$H CLAUDE_CONFIG_DIR=$H/.claude XDG_STATE_HOME=$H/.state XDG_CONFIG_HOME=$H/.config XDG_CACHE_HOME=$H/.cache \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y modern-web-guidance@latest install -a claude-code -y < /dev/null
```

*실행 결과*

```
│
●   claude  Agent detected — installing non-interactively
│
◇  Source: https://github.com/GoogleChrome/modern-web-guidance.git
│
◇  Repository cloned
│
◇  Found 2 skills
│
●  Selected 1 skill: modern-web-guidance
…
◇  Installed 1 skill ────────────────────────╮
│                                            │
│  ✓ modern-web-guidance (copied)            │
│    → ./.claude/skills/modern-web-guidance  │
│                                            │
├────────────────────────────────────────────╯

│
└  Done!  Review skills before use; they run with full agent permissions.
```

결과물은 `./.claude/skills/modern-web-guidance`(SKILL.md와 가이드 원본, 2.5MB)와 `skills-lock.json`이에요. Claude Code 안에서 실행해서 "Agent detected — installing non-interactively"로 묻지 않고 설치됐어요. 터미널에서 직접 치면 에이전트 선택과 Project/Global 범위를 물어요(코드로 확인했어요).

`install`은 GitHub에서 레포를 받아 오기 때문에 오프라인에서는 안 돼요. `search`·`retrieve`·`legacy-scan`은 npx 캐시가 있으면 `npx --offline`으로 돈다고 README에 적혀 있지만, 오프라인 실행은 직접 확인하지 않았어요. 자기 환경에 붙이려면 이렇게 등록해요. 이번에는 실행하지 않았어요.

```
DISABLE_TELEMETRY=1 npx modern-web-guidance@latest install   # 대화형 마법사
/plugin marketplace add GoogleChrome/modern-web-guidance       # Claude Code 플러그인
/plugin install modern-web-guidance@googlechrome
codex plugin marketplace add GoogleChrome/modern-web-guidance # Codex
codex plugin add modern-web-guidance@googlechrome
```

## 써 보니

### 좋았던 점

- API 키도 네트워크도 없이 돌아요. 검색은 0.4초 안팎, 샘플 화면 스캔은 0.6초였어요. npm 패키지 1.0.3은 의존성과 설치 스크립트가 없어요.
- 가이드가 짧고 실용적이에요. DO/DON'T 규칙, 예제 코드, 브라우저 지원 현황, 대체 코드가 한 문서에 있어서 사람이 레퍼런스로 읽어도 좋아요.
- `legacy-scan` 결과마다 Keep/Drop 기준과 `retrieve` 명령이 붙어 있어서, 에이전트가 오탐을 거르고 바로 가이드를 읽게 돼 있어요.
- 한글 입력 Enter 문제(`isComposing` 누락)를 잡았어요. 국내 화면에서는 바로 버그로 이어지는 문제예요.
- `set-baseline`으로 지원 브라우저 기준을 적어 두면 가이드가 그 기준에 맞춰 대체 코드를 빼라고 안내해요.

### 아쉬웠던 점

- `legacy-scan`의 범위가 좁아요. 정적 규칙이 있는 가이드는 38개(전체의 약 20%)뿐이라 XHR, `var`, jQuery, float, 일반 vendor prefix, head의 동기 script, div 커스텀 모달은 잡지 않아요.
- 규칙이 있어도 일부만 걸렸어요. CDN 태그 3개 중 1개만 표시됐고, `showModal()`만 부르는 리스너와 JSX의 동적 `role="progressbar"`는 잡히지 않았어요.
- .php를 뺀 서버 템플릿(.jsp, .erb, .cshtml 등)은 읽지 않아서 0건으로 나와요.
- 검색은 영어만 받아요. 한국어 질의는 빈 결과고, 관계없는 질의에도 결과 10개를 돌려줘요.
- 결과가 있어도 종료 코드가 0이라, CI에서 막으려면 따로 스크립트가 필요해요. `set-baseline`은 `--help`에 나오지 않아요.
- 가이드를 HTML로 바꿀 땐 조심해야 해요. `retrieve` 출력에 `<dialog closedby>`가 코드 표시 없이 들어 있어서, 일반 마크다운 렌더러로 그대로 바꾸면 그 뒤 내용이 진짜 `<dialog>` 안에 들어가 사라졌어요. 코드 밖의 `<`를 이스케이프해서 다시 렌더링했어요. 에이전트가 텍스트로 읽을 때는 문제없어요.

> **주의: 사용 기록 전송이 기본으로 켜져 있어요**
>
> 검색어, 꺼낸 가이드 ID, 에이전트 이름을 Google로 보내요. npm 1.0.3은 `DISABLE_TELEMETRY=1` 환경변수만 확인해요. README에 적힌 `--telemetry=false`와 `.mwgrc`의 `"telemetry": false`는 소스에는 있지만 배포된 1.0.3 코드에는 아직 없어요. 회사 코드에 쓴다면 환경변수부터 걸어 두세요. 이번 실행은 모두 환경변수로 껐어요.

## 어디에 써먹을 수 있을까

### 레거시 화면을 옮기기 전에 바꿀 곳 목록 뽑기 (해 봤어요)

as-is 화면의 HTML·JS·CSS에 `legacy-scan --json`을 돌리면 "브라우저 기본 기능으로 바꿀 수 있는 자리"가 파일·줄 단위로 나와요. 샘플에서는 autocomplete 누락, `:invalid` 즉시 오류, 커스텀 스크롤바, 다크 모드, dialog 처리 등 27건이 나왔어요. to-be를 설계할 때 "이 부분은 네이티브로" 체크리스트로 쓸 수 있어요. 다만 JSP 마크업은 읽지 않으니 분리된 .js·.css만 대상이 돼요. 렌더링된 HTML을 저장해서 돌리는 방법은 아이디어로만 남겨 둘게요.

### 에이전트가 만든 to-be 코드 점검하기 (해 봤어요)

에이전트가 짠 듯한 React 컴포넌트에 돌렸더니 IME Enter 문제, `:invalid`, `::-webkit-scrollbar`, dialog 바깥 클릭 직접 처리를 찾았어요. 특히 한글 입력 Enter 문제는 국내 화면에서 바로 버그로 이어져요. PR 전에 한 번 돌리는 점검용으로 맞아요. 종료 코드는 항상 0이라, CI에서 막으려면 JSON의 `totalFindings`를 읽는 스크립트가 필요해요. 이건 아이디어 단계예요.

### 코딩 에이전트에 스킬로 붙여 처음부터 최신 패턴으로 짜게 하기 (아이디어)

스킬을 붙이면 에이전트가 HTML/CSS/JS 작업 전에 스스로 `search` → `retrieve`를 돌려요. 저는 프로젝트 범위 설치까지만 해 봤고, 실제 에이전트가 이 스킬을 써서 코드를 짜는 것은 계정이 필요해 확인하지 않았어요. 레포가 공개한 자체 평가로는 가이드를 쓴 쪽 통과율이 49~56%에서 85~97%로 올랐다고 해요. 직접 검증한 수치는 아니에요.

### 사람이 직접 레퍼런스로 쓰기 (해 봤어요)

`retrieve` 결과는 사람이 읽어도 짧고 실용적이에요. dialog, popover, `:user-invalid`, view transitions 같은 기능을 쓸 때 브라우저 지원 현황과 대체 코드를 한 번에 볼 수 있어요. 팀의 지원 브라우저 기준을 `.mwgrc`(`set-baseline`)에 적어 두면 가이드가 그 기준에 맞춰 "대체 코드 생략" 안내를 붙여 줘요.

## 마치며

Modern Web Guidance는 "브라우저가 이제 기본으로 해 주는 기능"을 에이전트에게 알려 주는 데 집중한 도구예요. 가이드는 짧고 실용적이었고, 영어 검색은 잘 맞았어요. `legacy-scan`은 범위가 좁아서 일반적인 옛 코드는 지나치지만, 네이티브로 바꿀 자리와 한글 입력 Enter 같은 문제는 짚어 줬어요. 코딩 에이전트로 화면을 만들거나 레거시 화면을 옮기는 FE 개발자라면 ESLint·stylelint 옆에 두고 써 볼 만해요. JSP 마크업 검사나 한국어 검색을 기대한다면 아직은 맞지 않아요.

시작하려면 텔레메트리부터 끄고, 영어로 검색해 가이드를 하나 읽어 본 뒤 내 코드에 `legacy-scan`을 돌려 보세요.

```
export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest search "modal dialog popover"
npx -y modern-web-guidance@latest retrieve dialog
npx -y modern-web-guidance@latest legacy-scan .
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0(캡처), marked 18.0.3(가이드 렌더링) |
| 설치·첫 실행까지 | 수 초 (npx가 17MB 패키지를 받아 바로 실행) |
| 필요한 것 | Node 22 이상. API 키 없음 (첫 실행에 npm 다운로드) |
| 라이선스 · 스타 | Apache-2.0 (가이드 본문 CC-BY 4.0) · ★ 12,101, 배포 레포 ★ 28,158 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/modern-web-guidance-src` (177MB, depth 1. src 78MB, guides 23MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/modern-web-guidance-src` (67MB: 샘플 3개, 예제 설치 프로젝트, 임시 HOME 34MB, 패키지 확인용 tarball 26MB) |
| 폴더 밖에 남은 것 | `~/.npm/_npx/1a089ac50f181916` (modern-web-guidance 1.0.3, 17MB), `~/.npm/_npx/13100fd7cd531035` (marked, 472KB), `~/.npm/_cacache`의 패키지 캐시, uv·Playwright 캐시. `retrieve`가 만든 임시 파일 1개(`$TMPDIR/mwg-guide-*.md`)는 바로 지웠어요. `~/.mwgrc`, `~/.agents`, `~/.claude/skills`는 바뀌지 않았어요. |

```
W=~/Desktop/Dev/OSS/work/modern-web-guidance-src
git clone --depth 1 https://github.com/GoogleChrome/modern-web-guidance-src ~/Desktop/Dev/OSS/repos/modern-web-guidance-src
npm view modern-web-guidance …            # 1.0.3, 의존성·설치 스크립트 없음 확인
cd $W/pkg && npm pack modern-web-guidance@1.0.3 && tar -xzf …   # 코드 확인(텔레메트리, install 동작)
npm pack skills@1.9.1 && tar -xzf …       # install이 부르는 skills CLI의 쓰기 위치 확인
cd $W && export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest --help
npx -y modern-web-guidance@latest search "modal dialog popover"            # 외 7개 질의
npx -y modern-web-guidance@latest list
npx -y modern-web-guidance@latest retrieve dialog > logs/21-retrieve-dialog.md
npx -y modern-web-guidance@latest retrieve dialog | tee logs/22-retrieve-pipe.txt   # 임시 파일 생성 확인 후 삭제
npx -y marked@18.0.3 --gfm -i render/dialog-escaped.md -o render/dialog-body.html
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json --guide dialog
npx -y modern-web-guidance@latest legacy-scan agent-output-sample
npx -y modern-web-guidance@latest legacy-scan jsp-sample
cd $W/agent-project && H=../sandbox-home
env HOME=$H CLAUDE_CONFIG_DIR=$H/.claude XDG_STATE_HOME=$H/.state XDG_CONFIG_HOME=$H/.config XDG_CACHE_HOME=$H/.cache \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y modern-web-guidance@latest install -a claude-code -y < /dev/null
npx -y modern-web-guidance@latest set-baseline 2023 && npx -y modern-web-guidance@latest retrieve dialog
python3 -I -m http.server 5430 --bind 127.0.0.1 -d legacy-order-admin   # 캡처 후 kill, lsof로 확인
uv run --quiet --with playwright==1.63.0 python -I capture.py url|html …   # 화면 캡처
# 글 개정 때: render/*.html의 상단 띠만 밝은 색으로 바꾼 사본을 capture.py html로 다시 캡처
```
