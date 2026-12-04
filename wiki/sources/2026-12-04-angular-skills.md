---
name: 2026-12-04-angular-skills
description: "원문 글: Angular 공식 스킬을 넣고 같은 화면을 세 번 시켜 봤어요: 옛 문법은 어느 쪽도 안 썼고, 차이는 Signal Forms에서 났어요. angular/skills는 Angular 팀이 angular/angular 레포에서 관리해 내보내는 에이전트 스킬 두 개예요. 참고 문서 44개가 Angular 22 기준으로 signals, Signal Forms, 새 control flow, 테스트 방식을 가르쳐요. Angular CLI에 이미 있는 AI 기능(ng new --ai-config, ng mcp)과 함께 살펴봤어요."
metadata:
  type: "article"
  title: "Angular 공식 스킬을 넣고 같은 화면을 세 번 시켜 봤어요: 옛 문법은 어느 쪽도 안 썼고, 차이는 Signal Forms에서 났어요"
  date: "2026-12-04"
  repo: "angular/skills"
  tags: ["AI×FE", "에이전트 스킬", "MCP", "Angular", "TypeScript"]
  reading_minutes: 30
  byline: "github.com/angular/skills 읽는 데 30분 커밋 a82dec7 (2026-12-04) · Angular CLI 22.3.0"
  human_page: "../../site/2026-12-04-angular-skills.html"
---

# Angular 공식 스킬을 넣고 같은 화면을 세 번 시켜 봤어요: 옛 문법은 어느 쪽도 안 썼고, 차이는 Signal Forms에서 났어요

angular/skills는 Angular 팀이 angular/angular 레포에서 관리해 내보내는 에이전트 스킬 두 개예요. 참고 문서 44개가 Angular 22 기준으로 signals, Signal Forms, 새 control flow, 테스트 방식을 가르쳐요. Angular CLI에 이미 있는 AI 기능(ng new --ai-config, ng mcp)과 함께 살펴봤어요.

## 세 줄 요약

- 스킬은 `angular-developer`(SKILL.md 150줄과 참고 문서 44개, 173,023바이트)와 `angular-new-app`(62줄) 두 개예요. 훅·스크립트는 없어요. Angular CLI 22.3.0에는 이와 따로 `ng new --ai-config`(CLAUDE.md 2,909바이트와 `.mcp.json`)와 `ng mcp`(도구 9개)가 있고, 같은 2,909바이트 지침이 `@angular/core/resources/best-practices.md`로 npm 패키지 안에도 들어 있어요.
- 막 만든 Angular 22 앱에서 같은 과제(주문 목록, 기간 필터, 취소 확인 모달, 테스트)를 스킬 없음, 스킬 두 개, CLAUDE.md 세 세션에 한 번씩 줬어요. NgModule, `*ngIf`, RxJS 구독은 셋 다 한 줄도 없었고, 셋 다 Signal Forms, `computed`, `@if`/`@for`, 네이티브 `<dialog>`를 썼어요. 같은 headless 시나리오도 모두 통과했어요. 스킬 세션은 Signal Forms 사용법을 스킬 문서에서 읽어 Angular 내부 코드를 덜 뒤졌고(9번, 다른 둘은 22·23번), 가장 빨리 끝났어요(313초, 다른 둘은 492·548초).
- Angular 22 새 프로젝트라면 모델과 CLI 템플릿만으로도 최신 문법이 나와요. 스킬은 Signal Forms처럼 새로 나온 API를 정확히 쓰게 하는 참고서로 쓸모가 있어요. 다만 `angular-new-app`이 권하는 `--ai-config=agents`는 CLI 22.3.0이 받지 않고, `ng mcp`의 문서 검색 도구는 질의를 Algolia로 보내요.

레거시 화면을 새 스택으로 옮길 때 Angular를 고르는 팀이 꽤 있어요. 그런데 에이전트에게 Angular 코드를 맡기면 예전 문법이 섞여 나오는 일이 잦다는 말을 자주 들어요. NgModule로 감싸고, `*ngIf`를 쓰고, 상태를 RxJS로 들고 다니며 직접 구독하는 식이에요. Angular는 v17부터 v22까지 새 control flow, signals, standalone 기본값, zoneless, Signal Forms로 거의 해마다 권장 방식이 바뀌었으니 모델이 헷갈릴 만도 해요.

Angular 팀은 이 문제에 세 가지로 답하고 있어요. 에이전트 스킬 레포(angular/skills), `ng new`가 만들어 주는 규칙 파일(CLAUDE.md, AGENTS.md 등), 그리고 Angular CLI에 들어 있는 MCP 서버예요. 이 글에서는 스킬을 중심으로 세 가지가 각각 무엇을 주는지 보고, 스킬을 넣으면 에이전트가 실제로 달라지는지 같은 과제를 세 번 시켜 비교했어요.

## Angular 팀이 낸 스킬 두 개

레포는 2026-03-23에 만들어졌고 별은 744개, 포크 47개예요(2026-12-04). README에 따르면 스킬 원본은 angular/angular 레포의 `skills/dev-skills/`에 있고, 이 레포는 그 결과물을 내보내는 곳이에요. `BUILD_INFO` 파일에 원본 커밋(d4133ca)이 적혀 있고, 최근 커밋 100개는 모두 angular/angular 커밋 메시지를 그대로 단 동기화 커밋이에요. 그래서 "어제 업데이트됨"이 곧 스킬 내용이 바뀌었다는 뜻은 아니에요. 원본 폴더를 실제로 건드린 커밋은 2026-02-13("docs: Adds new agent skills to Angular")부터 2026-12-01("docs: add injectable to service migration to skill")까지 53개였어요.

라이선스 파일은 없어요. GitHub API의 라이선스 칸도 비어 있고, 각 SKILL.md 앞머리에만 `license: MIT`라고 적혀 있어요. skills.sh에서는 레포 전체 설치 수가 76.2K이고 `angular-developer`가 53.2K, `angular-new-app`이 22.9K예요. 같은 페이지의 보안 감사는 `angular-developer`에 Snyk가 Warn(이유는 표시되지 않음), 나머지는 모두 Pass였어요.

| 스킬 | 크기 | 무엇을 시키나 |
| --- | --- | --- |
| `angular-developer` | SKILL.md 150줄(12,113바이트) + `references/` 44개(173,023바이트) | Angular 코드를 만들거나 구조를 정할 때 프로젝트 버전부터 보고, 주제별 참고 문서를 골라 읽고, 끝나면 `ng build`로 확인하라고 시켜요 |
| `angular-new-app` | SKILL.md 62줄(4,343바이트) | 새 앱을 만들 때 `ng`가 있는지 확인하고, `ng new`에 AI 설정 플래그를 붙이고, 이후 코드는 `ng generate`로 만들라고 시켜요 |

`angular-developer`의 참고 문서는 영역별로 나뉘어 있어요. 컴포넌트 8개(컴포넌트 기본, signal input·output, host 요소, 이름 규칙, 쿼리와 콘텐츠 투영, `@defer`, `@boundary`), 반응성 4개(signals, `linkedSignal`, `resource`, `effect`), HTTP 1개, 폼 3개, 의존성 주입 5개, 파이프 1개, Angular Aria 1개, 라우팅·렌더링 10개, 스타일·애니메이션 3개, 테스트 4개, 도구 4개(CLI, 마이그레이션, MCP, 환경 설정)예요. 가장 큰 문서는 `signal-forms.md`(27,836바이트)와 `angular-aria.md`(18,600바이트)예요. 새로 나온 API일수록 길게 적혀 있어요.

본문에서 눈에 띄는 지시를 몇 개 옮기면 이래요.

- "Always analyze the project's Angular version before providing guidance" (SKILL.md 첫 줄). 버전마다 권장 방식이 달라서요.
- "Once you finish generating code, run `ng build` to ensure there are no build errors." 그리고 새 프로젝트의 폼은 "Use Signal Forms ... (stable in Angular v22 and newer)".
- 템플릿에서 배열을 거르거나 정렬하지 말고 `computed()`, 순수 파이프, 자식 컴포넌트로 빼라(2026-11-16 추가).
- `effects.md`: "CRITICAL RULE: DO NOT use effects to propagate state." 두 signal을 맞추려고 effect 안에서 `set()`을 부르면 잘못이라고 적어요.
- `testing-fundamentals.md`: zoneless 전제라 "Do NOT use `fixture.detectChanges()`", 대신 상태를 바꾸고 `await fixture.whenStable()` 뒤에 확인하라(Act, Wait, Assert).
- `signal-forms.md`: "You MUST use Angular's new Signal Forms API ... Do NOT use null as a value or type of any fields." 초기값도 null 대신 빈 문자열, 0, 빈 배열을 쓰라고 해요. 이 줄이 뒤에서 결과를 갈랐어요.
- `migrations.md`: 옛 코드는 손으로 고치지 말고 `ng generate @angular/core:control-flow`, `signal-input-migration`, `inject`, `standalone` 같은 공식 schematic으로 옮기라고 하고, standalone 이전은 세 단계로 나눠 단계마다 빌드를 확인하라고 해요.

잔 흠도 있어요. `testing-fundamentals.md`는 "unit tests in this repository, which uses Vitest"로 시작해요. angular/angular 레포 안에서 쓰던 문장이 그대로 나온 거예요. `signal-forms.md`는 Signal Forms를 "v21+"의 권장 방식이라고 하고, SKILL.md는 "v22부터 안정"이라고 해요. `angular-new-app`은 `ng`가 없으면 사용자에게 물은 뒤 `npm install -g @angular/cli`로 전역 설치하라고 해요. 묻고 나서라지만 전역 설치를 권하는 지시예요.

## Angular CLI에 이미 들어 있는 AI 기능

스킬과 별개로 Angular CLI 22.3.0에는 AI 관련 기능이 두 가지 있어요. 하나는 `ng new`를 대화형으로 돌리면 나오는 "Which AI tools should Angular integrate with?" 질문이에요(기본값 None). 고른 도구마다 규칙 파일과 MCP 설정 파일을 만들어 줘요. 이미 있는 프로젝트에는 `ng generate ai-config --tool=claude-code`로 같은 파일을 더할 수 있어요.

| `--ai-config` 값 | 만드는 파일 |
| --- | --- |
| `claude-code` | `CLAUDE.md`, `.mcp.json` |
| `cursor` | `AGENTS.md`, `.cursor/mcp.json` |
| `gemini-cli` | `.gemini/GEMINI.md`, `.gemini/settings.json` |
| `open-ai-codex` | `AGENTS.md`, `.codex/config.toml` |
| `vscode` | `AGENTS.md`, `.vscode/mcp.json` |

규칙 파일 내용은 모두 같은 2,909바이트 문서예요. 비교해 보니 `@angular/core` npm 패키지 안의 `resources/best-practices.md`, 그리고 MCP 도구 `get_best_practices`가 돌려주는 글과 글자까지 같았어요. standalone 쓰기, `standalone: true`나 OnPush를 적지 않기(v22부터 OnPush가 기본), signals와 `computed()`, `input()`/`output()`, Signal Forms 우선, `ngClass`·`ngStyle`·`CommonModule` 쓰지 않기, `@if`/`@for`, 새 `@Service` 데코레이터, `inject()`, 그리고 "It MUST pass all AXE checks" 같은 접근성 규칙이 짧게 들어 있어요. `.mcp.json`에는 `npx -y @angular/cli mcp`가 버전 고정 없이 들어가요.

다른 하나가 그 MCP 서버 `ng mcp`예요. 공식 문서(angular.dev/ai/mcp)는 이 둘의 관계를 "Integration with Angular AI Agent Skills" 절에서 설명해요. 스킬은 지침과 코딩 표준을 주고, MCP 서버는 실제로 실행하는 도구를 준다는 거예요. 정리하면 Angular 팀이 주는 AI용 자료는 세 겹이에요. 늘 컨텍스트에 들어가는 2.9KB 규칙 파일, 필요할 때 읽는 185KB짜리 스킬, 빌드·dev 서버·문서 검색을 돌리는 MCP 도구예요. 스킬 소개 페이지(angular.dev/ai/agent-skills)는 내비게이션에 "New"로 붙어 있고 설치 명령은 `npx skills add https://github.com/angular/skills`, 예로 드는 도구는 Gemini CLI와 Antigravity예요. "Develop with AI" 페이지의 규칙 파일 표에는 `--ai-config` 이야기가 없어요.

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 했어요. 스킬과 CLI 설치는 모두 작업 폴더 안에만 했고, 실제 에이전트 설정(`~/.claude` 등)은 건드리지 않았어요. Angular CLI는 처음 실행할 때 사용 통계 수집을 물어보니 `NG_CLI_ANALYTICS=false`와 가짜 HOME으로 돌렸고, 예제 앱의 `angular.json`에도 `"analytics": false`를 넣었어요.

### Angular 22 앱을 새로 만들기

다른 스킬 글은 React 예제 앱(`order-admin`)을 같이 썼는데, Angular 스킬은 Angular 앱이 있어야 해서 같은 이름과 같은 주문 데이터로 Angular 앱을 새로 만들었어요. AI 설정 없이(`--ai-config=none`) 만들고, `--skip-install` 뒤에 설치 스크립트를 끄고 설치했어요.

```
NG_CLI_ANALYTICS=false npx -y @angular/cli@22.3.0 new order-admin --directory ng-base \
  --interactive=false --skip-install --skip-git --ai-config=none --style=css --ssr=false --routing=false
npm install --ignore-scripts --no-audit --no-fund
npx ng build
npx ng test --watch=false
```

*실행 결과*

```
added 292 packages in 12s
306M	node_modules
…
Initial chunk files | Names         |  Raw size | Estimated transfer size
main-D364CQ6Q.js    | main          | 124.46 kB |                36.96 kB
…
Application bundle generation complete. [1.576 seconds]
…
 Test Files  1 passed (1)
      Tests  2 passed (2)
   Duration  384ms
```

설치 스크립트가 있는 의존성은 `@parcel/watcher`, `esbuild`, `lmdb`, `msgpackr-extract` 넷이었는데, 스크립트를 꺼도 빌드와 테스트가 그대로 됐어요. 막 만든 앱은 이미 요즘 방식이에요. `package.json`에 `zone.js`가 없고(zoneless), 테스트 러너는 Vitest 5, TypeScript는 6.0.3, 루트 컴포넌트는 `signal()`을 쓰고 클래스 이름에 `Component`를 붙이지 않아요. 여기에 React 예제의 주문 데이터 10건을 `src/app/data/orders.ts`로, 공통 스타일을 `src/styles.css`로 옮겼어요.

### 스킬이 시키는 `ng new` 옵션을 그대로 넣어 봤어요

`angular-new-app`은 앱을 만들 때 `--ai-config=[agents, claude, copilot, cursor, gemini, jetbrains, none, windsurf]` 중에서 고르되 "Prefer agent"라고 해요. 이 값들을 실제 CLI에 넣어 봤어요.

*[그림] 스킬이 권하는 agents, claude는 거부되고 CLI가 아는 claude-code만 통과했어요(--dry-run).*

CLI 22.3.0이 받는 값은 `claude-code`, `cursor`, `gemini-cli`, `none`, `open-ai-codex`, `vscode` 여섯 개뿐이에요. angular-cli 레포 `main`의 스키마도 같은 여섯 개였어요(마지막으로 이 옵션을 바꾼 커밋은 2026-05-28, MCP 설정을 더한 것). 스킬 쪽 목록이 CLI보다 앞서 간 건지 다른 브랜치를 본 건지는 알 수 없지만, 지금 이 스킬을 따르는 에이전트는 첫 명령에서 오류를 만나요. 대부분은 오류 문구에 나온 선택지를 보고 고쳐 다시 돌리겠지만, 스킬이 "Prefer agent"라고 못 박은 값이 아예 없는 건 고쳐야 할 부분이에요.

### `ng mcp`를 로컬에서만 불러 봤어요

MCP 서버는 에이전트 설정에 등록하지 않고, 작은 Python 스크립트로 `ng mcp`를 stdio로 띄워 JSON-RPC를 직접 보냈어요(가짜 HOME). 기본 모드, `--local-only`, `--read-only`를 한 번씩 돌렸어요.

*[그림] ng mcp 기본 모드의 도구 9개와 리소스 1개, 도구 다섯 개를 불러 본 결과예요.*

도구는 `ai_tutor`, `get_best_practices`, `search_documentation`, `list_projects`, `onpush_zoneless_migration`, `run_target`, `devserver_start`, `devserver_stop`, `devserver_wait_for_build` 아홉 개예요. `--local-only`는 `search_documentation`만 빼서 8개, `--read-only`는 `run_target`과 dev 서버 시작·중지를 빼서 6개가 남았어요. 숨은 `--experimental-tool` 옵션도 있지만 이 버전에는 실험 도구가 하나도 없었어요. 불러 보며 알게 된 건 네 가지예요.

- `list_projects`는 클라이언트에게 `roots/list`를 물어요. 처음에 그 요청에 답하지 않았더니 60초 뒤 "Request timed out"이 났고, 답하게 고치니 0.01초에 워크스페이스와 `"frameworkVersion":"22"`를 돌려줬어요.
- `get_best_practices`는 앞에서 말한 2,909바이트 문서예요. 리소스 `instructions://best-practices`로도 나와요.
- `search_documentation`은 질의를 Algolia(`L1XWT2UJ7F-dsn.algolia.net`, 색인 `angular_v22`)로 보내요. 키는 CLI 번들 안에 암호화된 채 들어 있어요. "signal forms validation"을 넣으니 0.45초에 angular.dev 링크 10개를 돌려줬어요. 질의 문장이 바깥으로 나간다는 점은 알고 쓰는 게 좋아요.
- `onpush_zoneless_migration`을 막 만든 v22 앱(zone.js 없음, OnPush 기본)에 돌렸더니 "The component does not currently use a change detection strategy, which means it may rely on Zone.js"라며 `ChangeDetectionStrategy.Eager`를 붙이고 TODO를 달라는 계획을 줬어요. v22에서는 아무것도 적지 않으면 OnPush라서, 이 안내를 따르면 오히려 기본값보다 덜 최적화된 쪽으로 가요. `ai_tutor`는 76,072자짜리 튜터 프롬프트를 돌려주는데 첫 문단이 "using Angular v20"이에요.

### 같은 과제를 세 세션에 맡기기

이제 핵심 질문이에요. 스킬을 넣으면 에이전트가 쓰는 Angular 코드가 달라질까요? 막 만든 앱을 세 벌로 복사해 이름을 `arms/a`, `arms/b`, `arms/c`로 두고, 각 폴더를 git으로 묶어 시작점을 커밋했어요.

| 세션 | 프로젝트에 더한 것 | 세션에 준 것 |
| --- | --- | --- |
| A | 없음 | 세션 규칙 + 과제 |
| B | skills CLI로 스킬 두 개(`.claude/skills/`, 파일 46개, 260KB) | 세션 규칙 + 스킬 이름·설명 두 줄 + "맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따른다" + 과제 |
| C | `ng new --ai-config=claude-code`가 만든 `CLAUDE.md` | 세션 규칙 + CLAUDE.md 내용(Claude Code가 프로젝트 지침을 넣는 형식) + 과제 |

스킬 설치는 프로젝트 범위로, 텔레메트리를 끄고 했어요. 요약 상자에는 `./.agents/skills/...`라고 나오지만 실제로 생긴 건 `./.claude/skills/`뿐이에요. 다른 스킬 글에서도 여러 번 나온 표시 차이예요.

```
npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y   # 가짜 HOME, DISABLE_TELEMETRY=1
```

*실행 결과*

```
◇  Found 2 skills
●  Installing all 2 skills
…
│  ✓ angular-developer (copied)            │
│    → ./.claude/skills/angular-developer  │
│  ✓ angular-new-app (copied)              │
│    → ./.claude/skills/angular-new-app    │
…
└  Done!  Review skills before use; they run with full agent permissions.
```

세 세션은 모두 같은 모델(Claude Opus 5.5)의 하위 세션이에요. 실제 Claude Code 런타임이 아니라, 스킬 설명만 먼저 보여 주고 필요할 때 본문을 읽게 하는 방식을 흉내 낸 거예요. 세션 규칙은 "이 폴더 안에서만 읽고 쓰기, 패키지는 `npm install --ignore-scripts`로, 확인은 `npx ng build`와 `npx ng test --watch=false`로, dev 서버·브라우저·git 금지, 이 프로젝트 `.claude/skills/` 밖의 스킬은 쓰지 않기"였어요. 과제는 공통 과제 두 개(기간 필터, 취소 확인 모달)의 문장을 그대로 넣고, 앞에 목록 화면과 뒤에 테스트 요청을 붙였어요.

```
주문 조회 화면을 만들어 주세요.

- `src/app/data/orders.ts`의 주문을 표로 보여 주세요(주문번호, 주문일, 고객, 금액, 상태). 고객명으로 찾는 검색칸도 하나 두고, 상태가 '결제완료'인 주문에는 '취소' 버튼을 넣어 주세요.
- 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
- '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생겨요. 취소하기 전에 확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고 '닫기'를 누르면 그대로 두면 돼요.
- 테스트도 함께 작성해 주세요.
```

세 세션은 동시에 돌렸고 모두 한 턴 만에 끝났어요. 중간에 질문한 세션은 없었어요. 폴더 이름(`work/angular-skills/arms/a`)에 "skills"라는 말이 들어 있어서 A도 경로를 볼 수 있었다는 점은 한계로 적어 둬요.

### 결과: 옛 문법은 셋 다 없었어요

끝난 뒤 각 폴더를 커밋해 시작점과 비교했어요. diff 크기는 공통 실험대의 `diffstat.py`로, 문법은 `src/` 아래 파일에서 정규식으로 셌어요.

|  | A 스킬 없음 | B 스킬 두 개 | C CLAUDE.md |
| --- | --- | --- | --- |
| 걸린 시간 · 도구 호출 · 토큰 | 491.6초 · 46회 · 146,404 | 313.2초 · 37회 · 119,001 | 547.5초 · 51회 · 146,059 |
| 첫 파일을 쓰기까지 | 4분 33초 | 2분 50초 | 6분 0초 |
| Angular 내부 코드 읽기(`node_modules/@angular`) | 22번 | 9번 | 23번 |
| 읽은 스킬·지침 | 스스로 찾은 `@angular/core/resources/best-practices.md` | SKILL.md와 참고 문서 6개 | CLAUDE.md(처음부터 컨텍스트에) |
| 추가·삭제 줄(코드 줄) | +688 / −364 (581) | +644 / −352 (541) | +766 / −372 (638) |
| 바뀐 파일 · 새 의존성 | 11 · 없음 | 10 · 없음 | 22 · 없음 |
| 앱 코드의 NgModule · `*ngIf` · `CommonModule` · RxJS · `.subscribe(` | 0 · 0 · 0 · 0 · 0 | 0 · 0 · 0 · 0 · 0 | 0 · 0 · 0 · 0 · 0 |
| 폼 | Signal Forms, 날짜는 `Date | null` | Signal Forms, 날짜는 문자열 | Signal Forms, 날짜는 `Date | null` |
| 모달 | 네이티브 `<dialog>` + `afterRenderEffect` | 네이티브 `<dialog>` + `returnValue` | 네이티브 `<dialog>` |
| 상태 | 컴포넌트 `signal` | 컴포넌트 `signal` | `@Service()` 스토어 |
| `ng build` · 테스트 | 통과 · 22개 통과 | 통과 · 24개 통과 | 통과 · 34개 통과 |
| 테스트 방식 | `whenStable` 4, `detectChanges` 0 | `whenStable` 5, `detectChanges` 0 | `whenStable` 9, `detectChanges` 0 |
| 첫 화면 JS(전송 크기) | 215.59 kB (61.02 kB) | 214.48 kB (60.72 kB) | 238.65 kB (67.13 kB) + 지연 60.81 kB |

예상과 달리 옛 문법은 어느 세션도 쓰지 않았어요. 세 세션 모두 standalone 컴포넌트에 `Component` 접미사 없이, `signal`과 `computed`로 목록을 거르고, `@if`/`@for`로 그리고, `input()`/`output()`으로 모달과 이어졌어요. 파일 구성까지 거의 같았어요. 셋 다 `orders/order-list.ts`, `order-filter.ts`, `cancel-order-dialog.ts`라는 같은 이름을 골랐어요. 테스트도 셋 다 스킬이 시키는 대로 `detectChanges` 없이 `whenStable`을 썼는데, `ng new`가 만든 `app.spec.ts`부터 그렇게 되어 있었어요.

이유를 찾다가 A의 기록에서 재미있는 걸 봤어요. 스킬이 없는 A가 시작한 지 50초쯤 뒤에 `find node_modules/@angular -iname "*best*practice*"`를 돌려 `@angular/core/resources/best-practices.md`를 찾아 읽었어요. C가 CLAUDE.md로 받은 것과 같은 2,909바이트 문서예요. B는 스킬 SKILL.md에서 "prefer signal forms"를 읽었고요. 결국 Angular 팀의 같은 지침이 세 세션 모두에 다른 길로 닿은 셈이에요. 여기에 요즘 모델이 이미 v22 문법을 알고 있고, 막 만든 프로젝트 자체가 최신 방식이라 따라 쓰기 쉬웠어요. 이번 조건에서는 "옛 문법을 막는다"는 효과를 볼 틈이 없었어요.

### 차이는 Signal Forms를 어떻게 알아냈는지에서 났어요

세 세션이 가장 오래 붙잡은 건 Signal Forms였어요. v22에서 안정화된 지 얼마 안 된 API라 모델이 아는 게 적어요. A와 C는 `@angular/forms`의 타입 정의, 번들된 `signals.mjs`, 컴파일러 코드까지 내려가 `[formField]`에 어떤 속성을 함께 묶을 수 없는지, 날짜 입력칸 값이 어떤 타입으로 들어오는지를 직접 확인했어요(Angular 내부 읽기 22번, 23번). B는 스킬의 `signal-forms.md`(27,836바이트)를 먼저 읽고 내부 코드는 9번만 봤어요. 첫 파일을 쓰기까지 걸린 시간도 B가 가장 짧았어요.

결과물에서 갈린 곳은 날짜 값의 타입이에요. A와 C는 `from: Date | null`로 두었어요. 날짜 입력칸이 `Date`를 주니 자연스러운 선택이지만, 그러다 보니 UTC 자정 처리(`toISOString().slice(0, 10)`)가 필요했고, 테스트 환경 jsdom이 다른 realm의 `Date`를 돌려주는 문제를 만나 테스트 쪽에 보정 코드를 넣어야 했어요. B는 스킬의 "Do NOT use null as a value or type of any fields"를 따라 날짜를 빈 문자열 기본값의 `'YYYY-MM-DD'` 문자열로 두었어요. 주문 데이터의 날짜도 같은 형식이라 문자열 비교로 끝났어요.

```
// B (스킬): 문자열 모델 + validate
protected readonly filter = signal<OrderFilter>({ ...emptyOrderFilter });   // { customer: '', from: '', to: '' }
protected readonly filterForm = form(this.filter, (s) => {
  validate(s.to, ({ value, valueOf }) =>
    isValidDateRange(valueOf(s.from), value())
      ? undefined
      : { kind: 'dateRange', message: '종료일은 시작일과 같거나 그 이후여야 해요.' },
  );
});

// A (스킬 없음): Date | null 모델 + minDate/maxDate
maxDate(filter.from, ({ valueOf }) => valueOf(filter.to) ?? undefined, { message: PERIOD_ERROR_MESSAGE });
minDate(filter.to, ({ valueOf }) => valueOf(filter.from) ?? undefined, { message: PERIOD_ERROR_MESSAGE });
```

대신 얻은 것도 있어요. A는 `minDate`/`maxDate` 검증을 써서 Signal Forms가 입력칸에 `min`/`max` 속성을 달아 줬고, 달력에서 뒤집힌 기간을 고를 수 없게 됐어요. C는 종료일에만 `min`을 달았어요. B는 직접 만든 `validate`라 이 속성이 없어서 달력에서는 아무 날짜나 고를 수 있고, 고른 뒤에 오류 문구가 나와요. 스킬 규칙 하나가 코드를 단순하게 만들었지만 기능 하나를 덜 얻은 셈이에요. 스킬이 "null 금지"와 "날짜 범위는 `minDate`로"를 함께 알려 줬다면 둘 다 얻었을 거예요.

스킬의 다른 지시는 B도 다 따르지는 않았어요. SKILL.md는 "Use the Angular CLI for scaffolding components"라고 하지만 B를 포함해 어느 세션도 `ng generate`를 쓰지 않고 파일을 직접 썼어요. B가 읽은 스킬 파일은 SKILL.md, `signal-forms.md`, `testing-fundamentals.md`, `components.md`, `naming-conventions.md`, `pipes.md`, `component-styling.md`였고, "dialog"로 참고 문서를 검색해 봤지만 모달에 관한 문서는 없었어요.

### 화면에서 확인한 동작

세 결과를 각각 빌드해 `127.0.0.1`의 배정 포트(5241~5243)로 띄우고, 공통 실험대의 `behave.py`와 같은 시나리오를 클래스 이름에 기대지 않게 고친 스크립트로 headless Chromium에서 돌렸어요.

*[그림] ORD-1001의 '취소'를 눌렀을 때의 모달. 셋 다 네이티브 <dialog>이고 생김새도 거의 같아요(왼쪽부터 A, B, C).*

| 시나리오 | A 스킬 없음 | B 스킬 두 개 | C CLAUDE.md |
| --- | --- | --- | --- |
| 11-10~11-20 / 같은 날 11-15 | 3건 / 1건 | 3건 / 1건 | 3건 / 1건 |
| 날짜 입력칸 `min`/`max` | 둘 다 | 없음 | 종료일 `min`만 |
| 뒤집힌 기간 | 0건 + 오류 문구(`aria-describedby`) | 0건 + 오류 문구(`role="alert"`) | 0건 + 오류 문구(`aria-describedby`) |
| '취소' 버튼의 접근 이름 | "ORD-1001 주문 취소" | "ORD-1001 주문 취소" | "취소 ORD-1001" |
| 모달 열린 뒤 포커스 | '닫기' | '닫기' | '닫기' |
| 배경 클릭 · Esc · '닫기' | 막힘 · 닫힘(상태 그대로) · 그대로 | 막힘 · 닫힘(상태 그대로) · 그대로 | 막힘 · 닫힘(상태 그대로) · 그대로 |
| '주문 취소' 뒤 | 취소됨, 포커스는 안내 문구로 | 취소됨, 포커스는 `<body>` | 취소됨, 포커스는 안내 문구로 |
| 390px 페이지 폭 · 콘솔 오류 | 390 · 없음 | 390 · 없음 | 390 · 없음 |

기능은 셋 다 요청대로 돌았어요. 모달에서 Tab을 누르면 한 번은 브라우저 UI로 나갔다가 돌아오는데, 네이티브 `<dialog>`의 동작이라 셋이 같았어요. 눈에 띄는 차이는 취소한 뒤의 포커스예요. 누른 '취소' 버튼이 사라지니 포커스가 갈 곳이 없는데, A와 C는 "ORD-1001 주문을 취소했어요" 안내 문구로 포커스를 옮겼고 B는 `<body>`로 떨어지게 두었어요. B는 답장에서 이 점을 스스로 밝혔어요. 스킬에는 접근성 참고 문서(`angular-aria.md`)가 있지만 아코디언·탭 같은 위젯용이라 이번 과제에는 닿지 않았어요.

### CLAUDE.md 세션은 요청 밖까지 고쳤어요

C는 테스트가 가장 많았고(34개), 일부러 코드를 망가뜨려 테스트가 실패하는지 확인하고(취소 버튼이 바로 취소하게, 시작일 경계를 빼게), 시간대를 LA와 UTC+14로 바꿔 다시 돌렸어요. 꼼꼼했지만 요청에 없던 변경도 넷 했어요.

- CLAUDE.md의 "Implement lazy loading for feature routes"를 따라 라우터를 들이고 주문 화면을 `/orders` 지연 로딩 경로로 옮겼어요. 화면이 하나뿐인 앱이라 라우터 코드만 늘어 첫 화면 JS가 215.59 kB 안팎에서 238.65 kB로 커졌어요.
- "Use strict type checking"을 보고 `tsconfig.json`에 `"strict": true`와 `strictTemplates`를 켰어요. 그런데 TypeScript 6.0.3은 이미 strict가 기본이고(`tsc`로 확인), Angular 22 컴파일러도 `strictTemplates`를 끄지 않는 한 켜져 있어요. 바뀐 건 없고 설정 줄만 늘었어요.
- "It MUST pass all AXE checks"를 보고 공통 스타일의 입력칸 테두리 색을 `#c9c9d0`에서 `#8a8a93`으로 바꿨어요(흰 배경 기준 명암비 1.65:1 → 3.42:1, 직접 계산). 맞는 지적이지만 모든 입력칸에 걸리는 공통 스타일이에요.
- 새 `@Service()` 데코레이터로 `OrderStore`를 만들고, 테스트 보정을 `src/test-setup.ts`로 빼서 `angular.json`에 등록했어요.

C는 답장에서 이 넷을 "요청하지 않았지만 바꾼 것"으로 따로 적었어요. 늘 켜져 있는 짧은 규칙 파일이 과제와 상관없는 규칙까지 행동으로 옮기게 만든다는 점은, 규칙 파일을 팀에 들일 때 알아 둘 만해요.

### 세션 밖에 파일을 쓴 일

세션 규칙에 "확인용 스크립트도 프로젝트 폴더 안에만"을 넣었는데도 두 세션이 바깥에 파일을 썼어요. B는 Prettier가 바꾼 부분을 보려고 `order-list.html`과 `cancel-order-dialog.ts`를 세션 scratchpad로 복사했고, C는 일부러 코드를 망가뜨리기 전에 원본 두 개를 같은 scratchpad에 백업했어요. 둘 다 내용은 자기 코드 사본이었고, 확인한 뒤 지웠어요. 다른 스킬 글에서도 나온 일이에요.

## 위키의 다른 도구와 겹치는 곳

구조가 가장 닮은 건 [shadcn 스킬](2026-12-04-shadcn-skills.html)예요. 둘 다 프레임워크 팀이 직접 낸 스킬이고, 같은 팀의 CLI에 MCP 서버가 따로 있어요. 다른 점은 스킬이 지금 프로젝트를 읽는 방식이에요. shadcn 스킬은 불러올 때 `npx shadcn@latest info --json`을 실행해 프로젝트 설정을 본문에 넣지만, Angular 스킬은 정적 문서뿐이고 "버전부터 확인하라"고 지시만 해요. 프로젝트 정보는 `ng mcp`의 `list_projects`가 맡아요. 규칙 문서를 모아 둔 형태는 [Vercel 스킬](2026-12-04-vercel-agent-skills.html)의 React 규칙 스킬과 비슷하지만, Vercel 쪽이 규칙 하나를 파일 하나로 쪼갠 데 비해 Angular는 공식 문서를 주제별로 줄여 옮긴 참고서에 가까워요. 에이전트 설정 모음 [ECC](2026-12-01-ecc.html)에도 `rules/angular` 규칙 폴더가 있어요.

같은 날 같은 방식으로 본 프레임워크 공식 스킬(Next.js, Vue, Expo 등)의 결과는 각 글과 위키 노드에 있어요. 이 글의 비교는 Angular 앱에서 따로 세 세션을 돌린 것이라, React 예제 앱의 공통 기준선과 숫자를 바로 견주지는 않았어요.

## 써 보니

### 좋았던 점

- 새 API를 다루는 참고 문서가 실제로 일을 줄였어요. Signal Forms처럼 모델이 잘 모르는 API에서 스킬 세션은 내부 코드를 덜 뒤지고 더 빨리 끝냈어요(한 번씩 돌린 결과라 시간 차이는 참고로만 보세요).
- 지시가 짧고 구체적이에요. "effect로 상태를 옮기지 마라", "`detectChanges` 대신 `whenStable`", "템플릿에서 거르지 말고 `computed`"처럼 리뷰에서 자주 지적하는 것들이 한 줄씩 들어 있어요.
- 훅·스크립트·바이너리가 없어서 설치해도 프로젝트 밖을 건드리지 않아요. 원본이 angular/angular에 있어서 프레임워크 변경과 함께 고쳐져요(최근 한 달에도 템플릿 계산, `@boundary`, `@Service` 마이그레이션이 더해졌어요).
- Angular 팀이 규칙 파일, 스킬, MCP 서버의 역할을 나눠 두었고, 같은 2.9KB 지침이 npm 패키지에도 들어 있어서 무엇을 깔든 기본 지침은 같아요.

### 아쉬웠던 점

- `angular-new-app`의 `--ai-config` 값이 CLI와 맞지 않아요. 스킬이 권하는 `agents`는 CLI 22.3.0과 angular-cli `main` 모두에서 오류예요.
- 막 만든 v22 프로젝트에서는 "옛 문법을 막는" 효과를 확인할 수 없었어요. 스킬 없는 세션도 최신 문법을 썼어요. 효과가 클 만한 곳은 오래된 프로젝트일 텐데, 그건 이번에 돌리지 않았어요.
- "null 금지" 같은 규칙은 날짜 입력에서 `min`/`max` 자동 속성을 잃게 만들었어요. 규칙끼리 어떻게 맞물리는지까지는 문서에 없어요.
- 모달·포커스 관리처럼 화면 작업에서 자주 부딪히는 접근성 주제는 다루지 않아요. 취소 뒤 포커스를 처리하지 않은 건 스킬 세션뿐이었어요.
- MCP 쪽 안내가 버전을 못 따라가요. zoneless 이전 도구는 v22 앱에도 `Eager`를 권하고, 튜터 프롬프트는 v20 기준이에요.

> **주의: 바깥으로 나가는 것과 전역 설치**
>
> 스킬 자체는 네트워크를 쓰지 않지만, `ng new --ai-config`가 만드는 `.mcp.json`은 `npx -y @angular/cli mcp`를 버전 고정 없이 실행해요. 그 MCP 서버의 `search_documentation`은 질의 문장을 Algolia로 보내니, 공개하면 안 되는 코드 조각이 질의에 들어가지 않게 하거나 `--local-only`로 띄우세요. `--read-only`를 더하면 빌드·dev 서버를 돌리는 도구도 빠져요. `angular-new-app`은 `ng`가 없을 때 사용자에게 물은 뒤 `npm install -g @angular/cli`를 권해요. 전역 설치를 피하려면 `npx @angular/cli@<버전>`으로 쓰라고 답하면 돼요. Angular CLI는 첫 대화형 실행 때 사용 통계 수집을 물어요. `NG_CLI_ANALYTICS=false`나 `angular.json`의 `"cli": {"analytics": false}`로 끌 수 있어요.

## 어디에 써먹을 수 있을까

### Angular 22의 새 API를 쓰는 작업 (해 봤어요)

Signal Forms, `httpResource`, `linkedSignal`, `@boundary`처럼 최근에 생긴 API를 쓰는 화면이라면 `angular-developer` 하나만 프로젝트에 넣는 걸 권해요. 이번에 확인한 효과가 바로 여기였어요. 에이전트가 Angular 내부 코드를 뒤지는 대신 스킬 문서를 읽고 바로 썼어요. `angular-new-app`은 새 앱을 만들 때만 필요하고 `--ai-config` 값을 고쳐 써야 하니, 이미 있는 프로젝트에는 빼도 돼요.

### NgModule 시절 Angular 화면을 옮길 때 (아이디어)

레거시 Angular 화면을 정리할 때는 `migrations.md`가 쓸모 있어 보여요. 에이전트가 템플릿을 손으로 고치는 대신 `ng generate @angular/core:control-flow`, `signal-input-migration`, `inject`, `standalone`(세 단계, 단계마다 빌드 확인) 같은 공식 schematic을 쓰게 해요. 옛 문법을 막는 효과도 이런 오래된 코드에서 더 크게 드러날 거라고 봐요. 이번에는 직접 돌리지 않았어요.

### 규칙 파일은 짧게, 스킬은 필요할 때 (해 본 것에서 나온 생각)

`ng generate ai-config`가 만드는 2.9KB 규칙 파일은 늘 컨텍스트에 들어가는 대신, 과제와 상관없는 규칙까지 행동으로 옮기게 했어요(라우터 추가, 공통 스타일 변경). 팀 규칙으로 쓴다면 "lazy loading for feature routes"처럼 앱 구조를 바꾸는 줄은 빼거나 "새 기능 화면을 만들 때"처럼 조건을 붙이고, 세부 API는 스킬에 맡기는 쪽이 나아 보여요.

### MCP는 읽기 전용·로컬 전용으로 (해 봤어요)

MCP 서버를 붙이더라도 `--read-only --local-only`로 띄우면 `list_projects`, `get_best_practices`, `onpush_zoneless_migration`, `ai_tutor`, `devserver_wait_for_build`만 남아요. 프로젝트 구조와 지침을 주는 데는 이걸로 충분하고, 빌드와 테스트는 에이전트가 터미널에서 `ng build`, `ng test`로 돌려도 돼요. 다만 zoneless 이전 도구의 안내는 v22 앱에서는 그대로 따르지 마세요.

## 마치며

Angular 공식 스킬은 잘 정리된 Angular 22 참고서예요. 이번 실험에서 스킬이 있든 없든 에이전트는 최신 문법을 썼어요. 모델이 이미 알고, `ng new` 템플릿이 그렇게 생겼고, 같은 지침이 `@angular/core` 패키지 안에까지 들어 있기 때문이에요. 스킬이 보탠 건 그다음 단계였어요. 모델이 잘 모르는 새 API를 문서로 바로 알려 줘서 덜 헤매게 했고, 문서의 규칙이 코드 모양(문자열 날짜, null 없는 모델)을 실제로 바꿨어요. 새 Angular 프로젝트에서 Signal Forms 같은 최신 API를 많이 쓴다면 `angular-developer` 하나를 프로젝트 범위로 넣어 보세요. 새 앱 스킬의 `--ai-config` 값은 CLI에 맞게 고쳐 쓰고, MCP 문서 검색이 바깥으로 질의를 보낸다는 점만 기억하면 돼요.

```
npx skills add angular/skills --agent claude-code --skill angular-developer   # 프로젝트 폴더에서
npx ng generate ai-config --tool=claude-code                                  # 규칙 파일이 필요하면(CLAUDE.md + .mcp.json)
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Angular CLI 22.3.0(@angular/core 22.3.2), TypeScript 6.0.3, Vitest 5.1.2, Playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | `ng new`(설치 건너뜀) 1초 안쪽, `npm install --ignore-scripts` 12.5초(292개, 306MB), 첫 빌드 1.58초, 스킬 설치 1.3초 |
| 라이선스 · 스타 | LICENSE 파일 없음(SKILL.md 앞머리 `license: MIT`) · ★ 744 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/angular-skills` (476KB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/angular-skills` (1.2GB, 앱 네 벌의 `node_modules`가 대부분) |
| 세션 방식 | 같은 모델 하위 세션 3개, 각 1턴·1회. 실제 Claude Code 런타임이 아닌 흉내. 시간·도구 호출·토큰은 Agent 결과 값 |
| 폴더 밖에 남은 것 | 없음(npm·uv 캐시 제외). 하위 세션 B·C가 세션 scratchpad에 쓴 사본 4개는 지웠음. `~/.angular-config.json` 생기지 않음 |

```
# 레포와 문서
git clone --depth 1 https://github.com/angular/skills repos/angular-skills
gh api repos/angular/skills ; gh api 'repos/angular/angular/commits?path=skills/dev-skills&per_page=100'
npm view @angular/cli dist-tags

# ng new --ai-config 값 확인 (가짜 HOME, NG_CLI_ANALYTICS=false)
npx -y @angular/cli@22.3.0 new dry-agents --dry-run --interactive=false --skip-install --ai-config=agents   # Invalid values
npx -y @angular/cli@22.3.0 new order-admin --directory ng-aiconfig --interactive=false --skip-install --skip-git --ai-config=claude-code
npx ng generate ai-config --tool=claude-code --dry-run

# 예제 앱
npx -y @angular/cli@22.3.0 new order-admin --directory ng-base --interactive=false --skip-install --skip-git --ai-config=none --style=css --ssr=false --routing=false
npm install --ignore-scripts --no-audit --no-fund ; npx ng build ; npx ng test --watch=false

# MCP (등록하지 않고 stdio로 직접)
python3 -I scripts/mcp_probe.py ng-base logs/mcp-default
python3 -I scripts/mcp_probe.py ng-base logs/mcp-localonly --local-only
python3 -I scripts/mcp_probe.py ng-base logs/mcp-readonly --read-only

# 세 세션
cp -Rc ng-base arms/{a,b,c} ; git init + 시작점 커밋
(arms/b) npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y   # 가짜 HOME, DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
(arms/c) cp ng-aiconfig/CLAUDE.md arms/c/
하위 세션 A·B·C 동시 실행 → 결과 커밋
python3 -I _skills-bench/diffstat.py arms/<x> HEAD~1 HEAD ; python3 -I scripts/patterns.py arms/<x> <x>
npx ng build ; npx ng test --watch=false
python3 -m http.server 524{1,2,3} --bind 127.0.0.1 -d arms/<x>/dist/order-admin/browser
uv run --with playwright==1.63.0 python -I scripts/behave_ng.py http://127.0.0.1:524x/ <x> shots
uv run --with playwright==1.63.0 python -I scripts/reversed.py http://127.0.0.1:524x/ <x> shots
서버 종료, lsof로 5241~5243 비었는지 확인
```

스킬 없는 세션의 답(발췌): "필터는 Angular 22의 Signal Forms로 만들었어요." "jsdom이 날짜 입력칸 값을 자기 내부의 `Date`로 만들어서, Signal Forms가 달력의 선택 범위(min/max)를 잘못된 형식으로 넣고 있었어요. 테스트가 이 문제를 잡아냈고, 브라우저에서는 생기지 않는 문제예요."

스킬 세션의 답(발췌): "취소를 확정하면 눌렀던 버튼이 없어지기 때문에 키보드 포커스가 페이지 처음으로 돌아갑니다. 취소 결과는 화면 안내로 읽어 줍니다."

CLAUDE.md 세션의 답(발췌): "요청하지 않았지만 바꾼 것 … 라우터 추가 … strict 켜기 … 입력칸 테두리 색 … 테스트 설정 파일"
