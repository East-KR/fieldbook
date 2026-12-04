---
name: modern-web-guidance
description: Chrome 팀이 낸 에이전트용 웹 플랫폼 가이드 213개와 CLI(search, retrieve, legacy-scan, set-baseline). 코딩 에이전트에 최신 HTML/CSS/JS 패턴을 읽히거나 레거시 화면의 네이티브 대체 후보를 뽑을 때 읽는다.
aliases: ["modern-web-guidance-src", "Modern Web Guidance", "모던 웹 가이던스", "GoogleChrome/modern-web-guidance", "npm modern-web-guidance"]
metadata:
  type: agent-skill
  repo: GoogleChrome/modern-web-guidance-src
  homepage: https://github.com/GoogleChrome/modern-web-guidance-src
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-modern-web-guidance-src, 2026-12-01-ponytail, 2026-12-01-knowledge-work-plugins, 2026-12-04-addyosmani-agent-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-shadcn-skills]
  goals: [legacy-modernization, framework-skills, code-review]
  use_when: "레거시 HTML·JS·CSS를 옮기기 전에 네이티브 대체 후보를 파일·줄 단위로 뽑거나(`legacy-scan`, 5개 파일 27건 0.6초) 에이전트가 만든 to-be 코드를 PR 전에 점검할 때(한글 IME `isComposing` 누락을 잡음, 1회). (문서 기준) 에이전트가 HTML·CSS·JS를 짜기 전에 `search` → `retrieve`로 최신 패턴과 Baseline 지원을 읽게 할 때."
  avoid_when: "JSP·ERB 같은 서버 템플릿 화면(0건), 0건을 문제 없음으로 읽으려 할 때(XHR·`var`·jQuery·div 모달은 규칙이 없어 놓침), 한국어 질의(`[]`만 돌아옴). `DISABLE_TELEMETRY=1`을 걸지 못하는 회사 코드."
  install_risk: medium
  cost: "npx 첫 실행에 17MB 받기(수 초), `search` 0.4초 안팎, `legacy-scan` 파일 5개 0.6초, 프로젝트 스킬 설치 2.5MB(1회)."
  evidence: one-run
---

## Current picture

- Modern Web Guidance는 코딩 에이전트가 HTML·CSS·JS를 짜기 전에 꺼내 읽는 웹 플랫폼 가이드 213개와 CLI다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 에이전트는 `search "<짧은 영어 질의>"`로 가이드 ID 10개를 받고 `retrieve <id>`로 읽는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- API 키 없이 로컬에서 돈다. 검색은 0.4초 안팎, 샘플 스캔은 0.6초였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 직접 `npx`로 npm 1.0.3을 실행했다. 소스 레포는 빌드하지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 영어 검색은 주제에 잘 맞았다. 한국어 질의는 `[]`와 영어 안내 한 줄만 돌아왔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `legacy-scan`은 가이드 38개(전체의 약 20%)의 정적 규칙 52개만 쓴다. 2015년식 샘플에서 27건(가이드 19개)을 찾았지만 XHR·`var`·jQuery·div 모달은 놓쳤다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- React 샘플에서 한글 입력을 깨뜨리는 `isComposing` 누락을 `ime-safe-enter-submit`로 잡았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- JSP는 지원하지 않는다. `.jsp`로 복사한 같은 마크업은 0건이었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 주의(medium): 사용 기록 전송(검색어, 가이드 ID, 에이전트 이름)이 기본 켜짐이고 1.0.3에서는 `DISABLE_TELEMETRY=1`만 끈다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 결과가 있어도 종료 코드는 0이라 CI 차단에는 별도 스크립트가 필요하다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 다른 글: [[ponytail]] 비교의 두 세션(규칙 있음·없음) 모두 dialog 가이드가 권하는 네이티브 `<dialog>`를 골랐고 가이드가 하지 말라는 포커스 트랩·Esc 핸들러는 쓰지 않았다. 무엇을 쓸지는 Ponytail, 어떻게 쓸지는 이 가이드라는 조합 후보다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Guide structure, Search quality, legacy-scan coverage, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 레거시 화면 이관에서 네이티브로 바꿀 곳 목록을 뽑는 데 맞다: 2015년식 샘플 5개 파일에서 27건(가이드 19개)을 0.6초에 찾았고, `--json`에 `keepWhen`/`dropWhen`과 바로 칠 `retrieveCommand`가 붙어 에이전트가 거르고 고치기 좋다(1회). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (판정) 결과는 후보일 뿐이다: 규칙이 가이드 38개(약 20%)의 52개뿐이라 XHR·`var`·jQuery·div 모달·Esc 핸들러를 놓쳤고, JSP는 같은 마크업도 0건이며, 결과가 있어도 종료 코드 0이다. ESLint·stylelint와 브라우저 확인을 같이 쓴다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (판정) 에이전트 출력 점검에도 쓸 만하다: 에이전트 출력을 흉내 낸 React 샘플에서 한글 입력을 깨는 `isComposing` 누락을 `ime-safe-enter-submit`로 잡았다(1회). 에이전트가 스스로 `search` → `retrieve`를 돌려 처음부터 최신 패턴으로 짜는지는 계정이 없어 확인하지 못했고, 레포 자체 평가(통과율 49~56% → 85~97%)도 직접 검증하지 않았다(문서 기준). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (판정) 다른 스킬과 겹쳐 쓸 자리: [[ponytail]] 비교의 두 세션은 이 가이드가 권하는 네이티브 `<dialog>`를 골랐고, [[addyosmani-agent-skills]] 예시의 `<dialog open>`은 headless에서 모달이 아니었다. 무엇을 넣을지는 그 스킬들, 네이티브 기능을 어떻게 쓸지는 이 가이드를 기준으로 삼는다(추정, 같은 실험대에서 이 도구를 돌리지는 않음). [[vercel-agent-skills]] web-design-guidelines가 10KB 체크리스트를 통째로 읽는 것과 달리 이 도구는 검색으로 필요한 가이드만 꺼낸다(`retrieve dialog` 13KB). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (판정) install_risk medium: 기본으로 켜진 사용 기록 전송이 근거다. 검색어·꺼낸 가이드 ID·에이전트 이름을 Google로 보내고([[cautions-medium]] 97번, cautions는 이를 사용 기록으로 분류), 검색어가 작업에서 나온 질의라 high와의 경계에 있다. 스킬로 깔면 에이전트가 묻지 않고 검색을 부르니 사내 코드에서는 `DISABLE_TELEMETRY=1`부터 건다(npm 1.0.3에서 끄는 길은 이것뿐이고 README의 `--telemetry=false`와 `.mwgrc` 설정은 배포 코드에 없다). `install`은 기본으로 사용 기록을 보내는 skills CLI로 GitHub에서 받고([[cautions-medium]] 102번) 스킬은 전체 에이전트 권한으로 돈다(94번). 권장 실행이 `npx -y modern-web-guidance@latest`라 실행 때 최신판을 받는다. 그 밖에 [[cautions-low]] 301번(`$TMPDIR` 임시 파일), 322번(npx 캐시 17MB), 333번(렌더링 때 `<dialog>` 태그). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (판정) `set-baseline 2023`으로 팀 지원 기준을 `.mwgrc`에 적으면 `retrieve`가 대체 코드를 빼라는 안내를 붙였다(1회, [[baseline]]). `--help`에 없는 명령이라 팀 문서에 적어 둔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## What it is

- Chrome 팀이 GitHub에 공개한 `modern-web-guidance-src`는 가이드 원본과 평가 도구가 있는 레포다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 실제 배포는 `GoogleChrome/modern-web-guidance` 레포와 npm 패키지 `modern-web-guidance`로 나간다. 확인한 버전은 1.0.3(소스 48ba143)이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 라이선스는 Apache-2.0이고 가이드 본문은 CC-BY 4.0이다. 별은 `-src` 12,101개, 배포 레포 28,158개(2026-12-01)다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- npm 1.0.3은 의존성과 설치 스크립트가 없다. 소스 레포는 평가 도구용 의존성(`@anthropic-ai/claude-code`, `@openai/codex`, `onnxruntime` 등)과 `postinstall`이 있어 `pnpm install`을 하지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 검색은 가이드를 2,125개 조각으로 나눠 Gemini 임베딩 벡터를 패키지에 미리 넣어 두고, 질의는 2만 9천 단어 벡터 표로 그 자리에서 벡터화(약 30µs)한다. 이 점수와 BM25를 RRF로 합쳐 상위 10개를 낸다(`src/rag/`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의 단어 표가 영어 기준이라 영어 질의만 받는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## How to run

- 기본 흐름은 아래 네 줄이다. 먼저 `DISABLE_TELEMETRY=1`을 건다. 실제 동작을 확인했다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

```
export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest search "modal dialog popover"
npx -y modern-web-guidance@latest retrieve dialog
npx -y modern-web-guidance@latest legacy-scan .
```

- `--help`의 명령은 `search <query>`, `list`, `retrieve <ids>`(쉼표 구분), `legacy-scan [path] [options]`, `set-allow-origin-trials`, `set-allow-volatile-features`, `install [options]`, `uninstall`, `update`이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `search`는 `{id, description}` 10개짜리 JSON을 돌려준다. 에이전트는 `description`을 읽고 꺼낼 가이드를 고른다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `list`는 전체 가이드 목록을 내며 213개였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `retrieve dialog`는 13KB, 241줄 마크다운이다. 출력이 9.5KB를 넘고 파이프로 나가면 본문을 `$TMPDIR/mwg-guide-*.md`에 쓰고 두 줄 안내만 찍는다("to prevent CLI stdout truncation", 파일 도구로 전체를 읽고 `cat`·`head`는 쓰지 말라는 문구). 파일로 리디렉션하면 본문이 그대로 나온다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `legacy-scan [path]` 옵션은 `--json`, `--guide <guideId>`, `--include-docs-and-tests`, `--max-files <count>`(기본 5000, 0은 무제한), `-h`이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `set-baseline 2023`은 프로젝트의 `.mwgrc`에 Baseline 목표를 적는다("Set Baseline target to "2023" in …/agent-project/.mwgrc."). `--help` 목록에는 없고 코드에만 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- baseline을 정한 뒤 `retrieve`하면 맨 위에 "Project Baseline Target (`.mwgrc`): `Baseline 2023`" 안내가 붙는다. "Baseline since"가 `2023-12-31` 이하인 기능은 호환 대체 코드, `@supports not (...)`, 폴리필을 빼라는 내용이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `install`은 내부적으로 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`를 부르고 GitHub에서 레포를 받아 스킬 폴더를 복사한다. 오프라인에서는 안 된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- HOME을 임시 폴더로 바꾸고 `install -a claude-code -y`로 프로젝트 범위 설치를 했다. 결과는 `./.claude/skills/modern-web-guidance`(SKILL.md와 가이드 원본, 2.5MB)와 `skills-lock.json`이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- Claude Code 안에서 실행하면 "Agent detected — installing non-interactively"로 묻지 않고 설치된다. 터미널에서 직접 치면 에이전트와 Project/Global 범위를 묻는다(코드로 확인, 실행은 안 함). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 설치 완료 문구는 "Review skills before use; they run with full agent permissions."이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 플러그인 등록 명령 `/plugin marketplace add GoogleChrome/modern-web-guidance`, `/plugin install modern-web-guidance@googlechrome`, `codex plugin marketplace add GoogleChrome/modern-web-guidance`, `codex plugin add modern-web-guidance@googlechrome`는 실행하지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 요구 사항은 Node 22 이상이고 API 키는 필요 없다. 첫 실행에 npx가 17MB 패키지를 받는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `search`·`retrieve`·`legacy-scan`은 npx 캐시가 있으면 `npx --offline`으로 돈다고 README에 적혀 있다. 오프라인 실행은 확인하지 못했다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Guide structure

- 가이드는 소스 레포의 `guides/<분야>/<slug>/` 폴더에 하나씩 있다. 에이전트가 읽는 파일은 `guide.md`뿐이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `demo.html`(정답 구현), `expectations.md`(확인 항목), `targets/`(평가용 과제·채점 코드)는 가이드의 효과를 재는 평가용이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 소스에는 `guide.md`가 255개(초안 8개 포함)이고 npm 패키지에는 213개가 공개돼 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 분야별 개수는 ui-behaviors 45, performance 32, ui-components 28, forms 27, visual-design 27, css 20, security 17 순이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- frontmatter는 `name`, `description`, `web-feature-ids`, `guides`(함께 볼 가이드)로 이루어진다. 검색 결과의 `description`이 이 줄이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 본문 규칙은 DO/DON'T, 예제 코드, 브라우저 지원(Baseline) 정보, 끝의 "Fallback strategies"(지원이 없을 때 쓸 대체 코드)다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 빌드 때 바뀌는 매크로가 있다. `{{ BASELINE_STATUS("…") }}`는 322곳, `{{ GUIDE_REF("…") }}`는 227곳이다. 앞은 "Chrome 134, Firefox 141 지원, Safari 미지원" 같은 문장으로, 뒤는 해당 가이드의 `retrieve` 명령으로 바뀐다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 브라우저 지원 데이터는 web-features와 MDN 호환성 데이터에서 가져온다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `dialog` 가이드는 커스텀 모달 대신 `<dialog>`와 `command="show-modal"`을 쓰고 `role="dialog"`·포커스 트랩·Esc 핸들러는 직접 넣지 말라고 한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `dialog` 가이드는 `<dialog closedby>`가 Safari 미지원이라 바깥 클릭 닫기 코드를 기능 감지 뒤에만 넣으라고 한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Search quality

- 질의 `modal dialog popover`의 상위는 `declarative-dialog-popover-control`, `html`, `dialog`, `persistent-top-layer-ui` 등으로 주제와 맞았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `page view transitions`는 `cross-document-transitions`, `same-document-transitions`, `consistent-cross-document-transitions`가 나왔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `container queries responsive card`는 `card`, `css-layout`, `responsive-design`, `size-aware-styling`이 나왔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `form validation error messages`는 `forms`, `validate-input-after-interaction`, `accessible-error-announcement`가 나왔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `format dates timezone`은 Temporal API 가이드 `calculate-event-differentials`, `coordinate-global-events`가 먼저 나왔다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `lazy load images`는 이미지 지연 로딩 전용 가이드가 없어 1위가 `lazy-load-video-and-audio`였다. 이미지 `loading="lazy"` 내용은 2위 `performance`, 3위 `optimize-image-priority` 안에 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의를 `defer offscreen images loading`으로 바꿔도 1위는 같았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 한국어 질의 `모달 다이얼로그 만들기`는 `[]`와 `Note: Search queries must be in English (e.g., search "light dismiss dialog").`만 돌려줬다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 웹과 무관한 `best pizza in new york`에도 결과 10개(`accessibility`, `autofill-sign-up-form`, `html` 등)를 그대로 돌려줬다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 그래서 결과가 맞는지는 `description`을 읽고 판단해야 한다. 스킬 지침에도 그렇게 적혀 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## legacy-scan coverage

- 가이드 38개에 딸린 정적 규칙 52개로 옛 패턴을 찾고, 가이드 ID와 Keep when/Drop when 판단 기준을 붙인다. 정적 분석 결과는 잠정이라 이 기준으로 걸러야 한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 지원 형식은 .html/.htm/.php, JS/TS/JSX, CSS/SCSS/Less, Vue·Svelte·Astro, package.json이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- JSP·ERB·cshtml 같은 서버 템플릿은 지원하지 않는다(레포의 `format-support.md`에 추가 "후보"로만 적혀 있음). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `--json` 출력에는 파일·줄 번호, `keepWhen`/`dropWhen`, 바로 칠 `retrieveCommand`가 들어 있어 에이전트가 오탐을 걸러 내고 가이드를 읽은 뒤 고치도록 짜여 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 샘플 화면(2015년식 주문관리, 파일 5개)에서 27건(가이드 19개)을 0.6초에 찾았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: 반쯤 옮긴 `<dialog>`의 바깥 클릭 닫기(`dialog`, `closedby="any"`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: `input:invalid` 오류 스타일(`validate-input-after-interaction`, `:user-invalid`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: 주소·비밀번호 입력의 autocomplete 누락 3건(`autofill-address-form`, `autofill-sign-in-form`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: `max-height` 아코디언(`animate-to-intrinsic-sizes`)과 `scrollHeight` textarea(`form-fields-automatically-fit-contents`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: `::-webkit-scrollbar`와 `-webkit-mask-image`(`customize-scrollbar-color-and-thickness`, `complex-shapes`, `teaser`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: `role="progressbar"` div와 `role="switch"`(`progress`, `switch`), 다크 모드 미디어쿼리와 localStorage 토글(`dark-mode`, `dark-mode-toggle`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: JSON 복사, 쿼리스트링 파서, `createEvent`, reduce 그룹핑, `slice().sort()`, AbortController+setTimeout 6건(`structuredClone`, `URLSearchParams`, `Object.groupBy` 등). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: `moment.duration().humanize()`(`calculate-event-differentials`: Temporal, Intl.DurationFormat). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 잡은 것: jQuery 포커스 핸들러의 부모 클래스 토글, `data-spy="scroll"`, aos 의존성(`child-state-based-styling`, `scrollspy`, `scroll-entry-exit-effects`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 일부만 잡음: CDN 태그 integrity 누락은 3개 중 Bootstrap CSS 1개만 표시했다(`secure-external-subresources`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 일부러 뺌: `moment().format()`과 package.json의 moment는 잡지 않았다. 날짜 포맷은 규칙에서 일부러 뺐다고 dropWhen에 적혀 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 일부러 뺌: Enter 검사 `keyCode === 13`은 IME 조합 중 keyCode가 229라 문제없다고 보고 뺀 것이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 놓침: div로 만든 커스텀 모달, Esc 핸들러, `body{overflow:hidden}`. dialog 가이드에는 하지 말라고 적혀 있지만 스캔 규칙이 없다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 놓침: 버튼 클릭에서 `showModal()`만 부르는 리스너. 규칙(`declarative-dialog-popover-control`)은 있지만 이 코드에서는 걸리지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 놓침(규칙 없음): `XMLHttpRequest`, `var`, jQuery 자체, head의 동기 script. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 놓침(규칙 없음): float·clearfix, `-webkit-border-radius`·`-moz-box-shadow`·`display:-webkit-box`. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 그러니 결과는 "후보"로 봐야 하고 0건이 문제 없음을 뜻하지 않는다. 일반 코드 품질은 ESLint·stylelint와 같이 쓴다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Observed results

- 요즘 문법 React 샘플(`agent-output-sample`)에서 9건(가이드 8개)을 찾았다. 이 샘플은 가이드 없이 에이전트가 짤 법한 모양을 흉내 내 직접 만든 코드다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `isComposing` 발견: `ime-safe-enter-submit`가 `src/ChatPanel.jsx:34`의 `if (e.key === 'Enter' && !e.shiftKey) {`를 짚었다. `event.isComposing`이나 `event.keyCode === 229`를 보지 않고 Enter로 전송하면 CJK 입력이 깨진다는 규칙이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 한글 입력 중 Enter를 누르면 메시지가 두 번 가거나 마지막 글자가 남는 문제에 해당한다. 규칙의 dropWhen은 keyup·keypress 리스너와 `isComposing`을 확인하는 핸들러다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 같은 샘플에서 `::-webkit-scrollbar`, `:invalid`, dialog 바깥 클릭 직접 처리도 찾았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- JSX의 동적 `role="progressbar"`(`aria-valuenow={draft.uploadPercent}`)는 잡지 못했다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- JSP 샘플은 같은 `index.html`을 `WEB-INF/views/order.jsp`로 복사해 돌렸고 `0 findings from 38 qualified guides.`였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `--json --guide dialog`는 `totalFindings` 1, `js/app.js:56`의 `dialog.addEventListener('click', function (e) {`를 `closedby="any"`로 바꾸라고 했고 `scannedFileCount`는 3이었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드를 꺼낸 뒤 `retrieve` 출력의 `<dialog closedby>`가 코드 표시 없이 들어 있어, 일반 마크다운 렌더러로 HTML 변환하면 뒤 내용이 진짜 `<dialog>` 안에 들어가 사라졌다. 코드 밖의 `<`를 이스케이프해 해결했다. 에이전트가 텍스트로 읽을 때는 문제없다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 레포가 공개한 자체 평가로는 가이드를 쓴 쪽 통과율이 49~56%에서 85~97%로 올랐다고 한다. 직접 검증한 수치가 아니다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Limits and gotchas

- 검색은 영어만 받고 무관한 질의에도 10개를 돌려준다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `legacy-scan`은 결과가 있어도 종료 코드 0이다. CI에서 막으려면 JSON의 `totalFindings`를 읽는 스크립트가 필요하다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 서버 템플릿(.php 제외)은 읽지 않아 0건으로 나온다. JSP 화면에서는 분리된 .js·.css만 검사된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `set-baseline`은 `--help`에 나오지 않는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 큰 `retrieve` 출력을 파이프로 받으면 `$TMPDIR/mwg-guide-*.md` 임시 파일이 남는다. 이번에는 바로 지웠다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Security and privacy

- 주의(severity: medium): 사용 기록 전송이 기본으로 켜져 있다. 검색어, 꺼낸 가이드 ID, 에이전트 이름을 Google로 보낸다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- npm 1.0.3은 `DISABLE_TELEMETRY=1` 환경변수만 확인한다. README의 `--telemetry=false`와 `.mwgrc`의 `"telemetry": false`는 소스에는 있지만 배포된 1.0.3 코드에는 아직 없다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 회사 코드에 쓴다면 환경변수부터 건다. 이번 실행은 모두 환경변수로 껐다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `install` 후 안내처럼 스킬은 전체 에이전트 권한으로 돌아가므로 설치 전에 검토한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 폴더 밖에 남은 것: `~/.npm/_npx/1a089ac50f181916`(modern-web-guidance 1.0.3, 17MB)과 `~/.npm/_cacache` 캐시다. `~/.mwgrc`, `~/.agents`, `~/.claude/skills`는 바뀌지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 디스크: 소스 클론 177MB(src 78MB, guides 23MB), 작업 폴더 67MB(임시 HOME 34MB, tarball 26MB 포함). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Use cases

- 해 봤다: 레거시 화면 이전 전에 바꿀 곳 목록 뽑기. as-is의 HTML·JS·CSS에 `legacy-scan --json`을 돌리면 파일·줄 단위 후보가 나오고 to-be의 "네이티브로" 체크리스트로 쓸 수 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (아이디어) JSP 화면은 렌더링된 HTML을 저장해서 돌리는 방법. 직접 해 보지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 해 봤다: 에이전트가 만든 to-be 코드 점검(에이전트 출력을 흉내 낸 샘플로). IME Enter, `:invalid`, `::-webkit-scrollbar`, dialog 바깥 클릭을 찾았고 PR 전 점검에 맞다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (아이디어) CI에서 `totalFindings`를 읽어 빌드를 막는 스크립트. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (아이디어) 스킬을 붙여 에이전트가 HTML/CSS/JS 작업 전에 스스로 `search` → `retrieve`를 돌려 처음부터 최신 패턴으로 짜게 하기. 프로젝트 범위 설치까지만 했고 실제 에이전트 사용은 계정이 필요해 확인하지 못했다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 해 봤다: 사람이 직접 레퍼런스로 읽기. dialog, popover, `:user-invalid`, view transitions의 지원 현황과 대체 코드를 한 번에 본다. `set-baseline`으로 팀 기준을 적어 두면 가이드가 대체 코드 생략 안내를 붙인다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 다루지 않은 것: 가이드 작성·평가 파이프라인(`gd dev`, Gemini 임베딩 갱신)은 API 키가 필요해 건드리지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 다른 글에서 본 것: [[ponytail]] 비교의 두 세션(규칙 있음·없음) 모두 확인 모달을 네이티브 `<dialog>` + `showModal()`로 만들었고, dialog 가이드가 하지 말라는 직접 만든 `role="dialog"`·포커스 트랩·Esc 핸들러는 쓰지 않았다. 바깥 클릭 닫기는 둘 다 "요청에 없어서" 뺐으니 필요하면 가이드의 `closedby="any"`가 답이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 다른 글에서 본 것: headless Chromium에서 네이티브 모달 안 Tab은 마지막 버튼 다음 페이지 밖(브라우저 UI)으로 나갔다가 돌아왔고 페이지의 다른 요소로는 가지 않았다. 확인 버튼으로 트리거 행이 사라지면 닫힌 뒤 포커스가 `<body>`로 떨어졌다. [[ponytail]] 원문. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) 무엇을 쓸지는 [[ponytail]](사내 컴포넌트 → 플랫폼 기능 → 설치된 의존성 순서), 네이티브 기능을 어떻게 쓸지는 이 가이드에 맡기는 조합. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 다른 글에서 본 것: [[addyosmani-agent-skills]] `frontend-ui-engineering`의 포커스 관리 예시는 `<dialog open={isOpen}>`에 "Trap focus inside dialog when open" 주석을 단다. headless 확인: `matches(':modal') | False`, 배경 버튼이 눌리고, Tab이 배경으로 나가고, Esc 뒤에도 열려 있다. 실제 세션은 예시를 베끼지 않고 `showModal()`을 썼다. dialog를 어떻게 쓸지는 이 가이드 쪽 기준이 맞다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 이 도구는 `SKILL.md`로 에이전트에 설치되는 스킬이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[legacy-modernization]] — `legacy-scan`을 as-is 화면의 네이티브 대체 목록 뽑기에 썼다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[baseline]] — `set-baseline`과 가이드 매크로가 쓰는 브라우저 지원 기준이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[hybrid-search]] — 가이드 검색이 BM25와 벡터를 RRF로 합친다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[korean-search]] — 검색이 영어 질의만 받는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[embeddings]] — 가이드 조각의 Gemini 임베딩을 패키지에 미리 싣는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[code-review]] — PR 전 점검용 정적 스캔. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[mcp]] — MCP 서버가 아니라 CLI와 스킬로 붙는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[understand-anything]] — 이 글의 2015년식 주문 관리 샘플에 JSP 뷰를 더해 `/understand`로 코드베이스 그래프를 만들었다. `legacy-scan`은 바꿀 자리를, Understand-Anything은 파일 사이 관계와 읽는 순서를 준다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[claude-code]] — 플러그인 등록 대상 에이전트. [[codex]]도 대상이다(`codex plugin marketplace add GoogleChrome/modern-web-guidance`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[ponytail]] — 무엇을 쓸지(사내 컴포넌트 → 플랫폼 기능)는 Ponytail, 네이티브 기능을 어떻게 쓸지는 이 가이드가 맡는 조합 후보. Ponytail 비교의 두 세션 모두 가이드가 권하는 네이티브 `<dialog>`를 골랐다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[knowledge-work-plugins]] — `marketplace.json`에 외부 플러그인으로 올라 있다(`"source": "url"`, `https://github.com/GoogleChrome/modern-web-guidance.git`, sha `b31dc0a43ff5d19bcf386a3476a216f3b39a6f55`). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[cautions]] — 텔레메트리 기본 켜짐과 임시 파일 주의점 순위.
- [[2026-12-01-modern-web-guidance-src]] — 원문 글.
- [[addyosmani-agent-skills]] — 스킬 예시의 `<dialog open>`은 모달이 아니었다(headless 확인). 무엇을 넣을지는 그 스킬, 네이티브 기능을 어떻게 쓸지는 이 가이드.
- [[vercel-agent-skills]] — web-design-guidelines는 10KB 체크리스트를 통째로 읽고 LLM이 대조한다(검색·스캔 없음). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[shadcn-skills]] — 만든 쪽이 내는 도구 설명서형 스킬이고, 정적 문서 대신 `!` 주입과 CLI `docs`로 지금 상태를 읽게 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
