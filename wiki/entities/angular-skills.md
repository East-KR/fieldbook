---
name: angular-skills
description: Angular 팀 공식 에이전트 스킬 레포 angular/skills(스킬 `angular-developer`·`angular-new-app`, angular/angular `skills/dev-skills/`에서 내보냄)와, 함께 보는 Angular CLI 22.3.0의 AI 기능(`ng new --ai-config`가 만드는 CLAUDE.md·`.mcp.json`, MCP 서버 `ng mcp` 도구 9개). 새 Angular 22 앱에서 스킬 없음·스킬·CLAUDE.md 세 세션 비교, `--ai-config` 값 불일치, `ng mcp` 로컬 확인 결과를 볼 때 읽는다.
aliases: ["angular/skills", "Angular skills", "Angular 스킬", "Angular 공식 스킬", "angular-developer", "angular-new-app", "skills/dev-skills", "ng mcp", "Angular CLI MCP", "angular-cli MCP server", "@angular/cli mcp", "ng new --ai-config", "--ai-config", "ng generate ai-config", "best-practices.md", "@angular/core/resources/best-practices.md", "get_best_practices", "onpush_zoneless_migration", "search_documentation", "Signal Forms", "@angular/forms/signals"]
metadata:
  type: agent-skill
  repo: angular/skills
  homepage: https://angular.dev/ai/agent-skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, MCP, Angular, TypeScript]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-angular-skills, 2026-12-04-skills-cli]
  goals: [framework-skills]
  use_when: "Angular 22 프로젝트에서 Signal Forms처럼 최근 생긴 API를 쓰는 작업을 에이전트에게 맡길 때 `angular-developer` 하나를 프로젝트 범위로 넣는다. 스킬 세션은 Angular 내부 코드를 9번만 읽고(스킬 없음 22번, CLAUDE.md 23번) 313초에 끝났다(492·548초, 각 1회)."
  avoid_when: "막 만든 v22 프로젝트에서 옛 문법(NgModule, *ngIf, RxJS 구독)을 막는 효과만 기대할 때는 차이가 없었다(스킬 없는 세션도 0건). `angular-new-app`은 `--ai-config=agents`를 권하는데 CLI 22.3.0이 거부하니 고치지 않고 쓰지 않는다."
  install_risk: low
  cost: "스킬 파일 46개 260KB, skills CLI 설치 1.3초. 스킬 세션 313.2초·도구 37회·119,001토큰(스킬 없음 491.6초·46회·146,404, CLAUDE.md 547.5초·51회·146,059, 각 1회)"
  evidence: one-run
---

## Current picture

- angular/skills는 Angular 팀이 angular/angular `skills/dev-skills/`에서 관리하고 내보내는 스킬 두 개다: `angular-developer`(SKILL.md 150줄 + `references/` 44개 173,023바이트)와 `angular-new-app`(62줄). 훅·스크립트·바이너리는 없다. 별 744(2026-12-04), 분석 커밋 a82dec7. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- Angular CLI 22.3.0은 따로 `ng new --ai-config`(Claude Code면 CLAUDE.md 2,909바이트 + `.mcp.json`)와 MCP 서버 `ng mcp`(도구 9개)를 준다. 그 2,909바이트 지침은 `@angular/core/resources/best-practices.md`와 MCP `get_best_practices` 출력과 글자까지 같다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 새 Angular 22 앱에 같은 과제(주문 목록, 기간 필터, 취소 확인 모달, 테스트)를 스킬 없음(A)·스킬 두 개(B)·CLAUDE.md(C) 세 하위 세션에 한 번씩 줬다(같은 모델 흉내). 앱 코드의 NgModule·`*ngIf`·`CommonModule`·RxJS·`.subscribe(`는 셋 다 0이었고, 셋 다 Signal Forms·`computed`·`@if`/`@for`·네이티브 `<dialog>`·`whenStable` 테스트를 썼으며 headless 시나리오를 모두 통과했다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 스킬 없는 세션 A도 시작 49초쯤에 `find node_modules/@angular -iname "*best*practice*"`로 `best-practices.md`를 스스로 찾아 읽었다. 같은 지침이 세 세션에 다른 길로 닿았다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 차이는 Signal Forms를 알아내는 방식에서 났다: B는 스킬 `signal-forms.md`를 읽고 Angular 내부 코드를 9번만 봤고(A 22, C 23), 첫 파일까지 2분 50초(A 4분 33초, C 6분), 전체 313.2초(A 491.6, C 547.5). B는 스킬의 "Do NOT use null" 규칙대로 날짜를 문자열로 두었고, A·C는 `Date | null`이었다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: `angular-new-app`이 권하는 `--ai-config=agents`·`claude`는 CLI 22.3.0과 angular-cli `main` 스키마 모두에서 `Invalid values`다. `ng mcp`의 `search_documentation`은 질의를 Algolia로 보낸다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Angular CLI AI features, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 목표 framework-skills: Angular 22에서 새 API(Signal Forms 등)를 다루는 작업이면 `angular-developer`를 넣을 만하다. 근거는 스킬 세션이 내부 코드 읽기를 9번으로 줄이고 가장 빨리 끝난 것(각 1회라 시간 차이는 참고값). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (판정) 막 만든 v22 프로젝트에서는 기준선(스킬 없음)보다 문법 면에서 나은 점이 없었다. 옛 문법 0건은 세 세션 공통이고, 그 원인에는 모델 지식, `ng new` 템플릿, `@angular/core`에 든 `best-practices.md`가 함께 있다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (판정) 스킬 규칙이 코드 모양을 실제로 바꿨지만 득실이 섞였다: B는 null 없는 문자열 날짜로 UTC 변환·jsdom 보정이 필요 없었던 대신 `minDate`/`maxDate`가 주는 `min`/`max` 속성을 잃었고, 취소 뒤 포커스를 `<body>`로 두었다(A·C는 안내 문구로 옮김). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (판정) 늘 켜진 CLAUDE.md(2.9KB)만 준 세션은 과제 밖 규칙까지 실행했다(1회, 지연 로딩 라우터 추가로 첫 화면 JS 238.65 kB, 이미 기본인 strict 켜기, 공통 입력칸 색 변경). 팀 규칙 파일로 쓸 때는 구조를 바꾸는 줄에 조건을 붙인다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (판정) install_risk low: 스킬은 프로젝트 안 마크다운뿐이다. 다만 `angular-new-app`은 `ng`가 없으면 사용자에게 물은 뒤 `npm install -g @angular/cli`를 권하고, `ng new --ai-config`의 `.mcp.json`은 버전 고정 없는 `npx -y @angular/cli mcp`를 등록한다([[cautions-low-2]] 381번). `ng mcp`의 `search_documentation`은 질의 문장을 Algolia로 보낸다(380번, `--local-only`로 뺌). 하위 세션이 프로젝트 밖에 쓴 사본(스킬이 시킨 일은 아님)은 354번. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (판정) 프로젝트 설정을 읽는 방식은 [[shadcn-skills]](불러올 때 `info --json` 주입)와 달리 정적 문서뿐이고, 프로젝트 정보는 `ng mcp` `list_projects`가 맡는다. 규칙 문서형이라는 점은 [[vercel-agent-skills]]와 닮았다. 같은 묶음의 프레임워크 스킬([[nextjs-skills]], [[vue-skills]], [[expo-skills]])과 숫자 비교는 하지 않았다(예제 앱이 다름). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## What it is

- README에 따르면 기여는 angular/angular `skills/dev-skills/`로 하고, 이 레포는 그 결과물이다. `BUILD_INFO`에 원본 커밋 d4133cac…가 있고, 최근 커밋 100개는 모두 upstream 커밋 메시지를 단 동기화 커밋이다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- upstream `skills/dev-skills`를 건드린 커밋은 53개: 2026-02-13 "docs: Adds new agent skills to Angular"부터 2026-12-01 "docs: add injectable to service migration to skill"까지. 레포 생성 2026-03-23, 포크 47. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- LICENSE 파일이 없고 GitHub API 라이선스도 비어 있다. SKILL.md 앞머리에만 `license: MIT`(angular-developer `author: Copyright 2026 Google LLC`). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- skills.sh: 레포 76.2K 설치, `angular-developer` 53.2K, `angular-new-app` 22.9K. 감사는 `angular-developer`에 Snyk Warn(이유 표시 없음), 나머지 Pass. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `angular-developer` 참고 문서 영역: 컴포넌트 8, 반응성 4, HTTP 1, 폼 3, DI 5, 파이프 1, Angular Aria 1, 라우팅·렌더링 10, 스타일·애니메이션 3, 테스트 4, 도구 4. 가장 큰 문서는 `signal-forms.md` 27,836바이트, `angular-aria.md` 18,600바이트. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 주요 지시: "Always analyze the project's Angular version before providing guidance", 끝나면 `ng build`, 새 프로젝트 폼은 Signal Forms(v22 안정), 템플릿에서 거르지 말고 `computed()`, "CRITICAL RULE: DO NOT use effects to propagate state.", 테스트는 `fixture.detectChanges()` 대신 `await fixture.whenStable()`(Act, Wait, Assert). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `signal-forms.md`: "You MUST use Angular's new Signal Forms API ... Do NOT use null as a value or type of any fields." 초기값은 빈 문자열·0·빈 배열. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `migrations.md`: 공식 schematic(`ng generate @angular/core:control-flow`, `signal-input-migration`, `signal-queries-migration`, `output-migration`, `inject`, `self-closing-tag`, `standalone`, `service`)을 쓰고, standalone 이전은 세 단계로 단계마다 `ng build`. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `angular-new-app`: `which ng`로 확인, 없으면 사용자에게 물어 `npm install -g @angular/cli`, `npx ng new <app> ... --interactive=false --ai-config=[agents, claude, copilot, cursor, gemini, jetbrains, none, windsurf]`("Prefer agent"), 이후 `ng generate`로 생성, Tailwind는 `npx ng add tailwindcss`. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 잔 흠: `testing-fundamentals.md`가 "unit tests in this repository, which uses Vitest"로 시작한다(angular/angular 문맥). `signal-forms.md`는 "v21+" 권장, SKILL.md는 "v22부터 안정". 스킬에 모달·`<dialog>` 문서는 없다(grep 0). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Angular CLI AI features

- `ng new` 대화형 질문 "Which AI tools should Angular integrate with?"(기본 None). `--ai-config` 값과 파일: `claude-code`→`CLAUDE.md`+`.mcp.json`, `cursor`→`AGENTS.md`+`.cursor/mcp.json`, `gemini-cli`→`.gemini/GEMINI.md`+`.gemini/settings.json`, `open-ai-codex`→`AGENTS.md`+`.codex/config.toml`, `vscode`→`AGENTS.md`+`.vscode/mcp.json`. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 이미 있는 프로젝트: `ng generate ai-config --tool=claude-code`(dry-run: `CREATE CLAUDE.md (2909 bytes)`, `CREATE .mcp.json (121 bytes)`). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 규칙 파일 내용: standalone, `standalone: true`·OnPush를 적지 않기(v22 OnPush 기본), signals·`computed()`·`linkedSignal()`, `input()`/`output()`/`model()`, Signal Forms 우선, `ngClass`·`ngStyle`·`CommonModule` 금지, 네이티브 control flow, `@Service` 데코레이터, `inject()`, "It MUST pass all AXE checks", "Implement lazy loading for feature routes". [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `ng mcp` 도구 9개: `ai_tutor`, `get_best_practices`, `search_documentation`, `list_projects`, `onpush_zoneless_migration`, `run_target`, `devserver_start`, `devserver_stop`, `devserver_wait_for_build`. 리소스 `instructions://best-practices`. `--local-only` 8개(`search_documentation` 제외), `--read-only` 6개(`run_target`, `devserver_start`, `devserver_stop` 제외). 숨은 `--experimental-tool`이 있지만 실험 도구 목록은 비어 있다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- angular.dev 문서: `/ai/agent-skills`(내비 "New", `npx skills add https://github.com/angular/skills`, Gemini CLI·Antigravity 예), `/ai/mcp`의 "Integration with Angular AI Agent Skills"(스킬=지침, MCP=실행 도구)와 워크플로 3개, `/ai/develop-with-ai` 규칙 파일 표에는 `--ai-config` 언급이 없다. Claude Code용 MCP 설정 예시는 없다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## How to run

- 예제 앱: `NG_CLI_ANALYTICS=false npx -y @angular/cli@22.3.0 new order-admin --directory ng-base --interactive=false --skip-install --skip-git --ai-config=none --style=css --ssr=false --routing=false` 뒤 `npm install --ignore-scripts --no-audit --no-fund`(12.5초, 292개, 306MB), `npx ng build`(1.58초, 124.46 kB), `npx ng test --watch=false`(2개 통과). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 설치 스크립트가 있는 의존성 `@parcel/watcher`, `esbuild`, `lmdb`, `msgpackr-extract`는 스크립트를 꺼도 빌드·테스트가 됐다. 새 앱은 `zone.js` 없음(zoneless), Vitest 5.1.2, TypeScript 6.0.3. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 통계 수집 끄기: `NG_CLI_ANALYTICS=false` 또는 `angular.json`의 `"cli": {"analytics": false}`. `~/.angular-config.json`은 생기지 않았다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 스킬 설치(프로젝트 범위, 가짜 HOME, `DISABLE_TELEMETRY=1`): `npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y` → 1.3초, `.claude/skills/`에 파일 46개 260KB와 `skills-lock.json`. 요약 상자는 `./.agents/skills/...`라고 표시하지만 실제로는 `.claude/skills/`만 생긴다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- MCP 확인은 에이전트 설정에 등록하지 않고 stdio JSON-RPC로 직접(`initialize`, `tools/list`, `resources/list`, `tools/call`). `list_projects`는 서버가 `roots/list`를 물으니 클라이언트가 답해야 한다(답하지 않으면 60초 뒤 "Request timed out"). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Observed results

- `--ai-config=agents`와 `claude`는 `Error: Invalid values: Argument: ai-config, Given: "agents", Choices: "claude-code", "cursor", "gemini-cli", "none", "open-ai-codex", "vscode"`. angular-cli `main` 스키마도 같은 여섯 값(마지막 관련 변경 2026-05-28 89d7f59c, MCP 설정 추가). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `onpush_zoneless_migration`을 zone.js 없는 v22 앱에 돌리면 "The component does not currently use a change detection strategy, which means it may rely on Zone.js"라며 `ChangeDetectionStrategy.Eager` + TODO를 지시한다. v22 기본은 OnPush라 기본값보다 덜 최적화된 쪽이다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `ai_tutor`는 76,072자 튜터 프롬프트를 돌려주고 첫 문단이 "using Angular v20"이다. `search_documentation` "signal forms validation"은 0.45초에 angular.dev 링크 10개. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 세 세션 결과(A 스킬 없음 / B 스킬 / C CLAUDE.md): 추가·삭제 +688/−364, +644/−352, +766/−372, 코드 줄 581/541/638, 파일 11/10/22, 새 의존성 0, 테스트 22/24/34개 통과, 첫 화면 JS 215.59/214.48/238.65 kB(C는 지연 청크 60.81 kB 별도). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 세 세션 모두 파일 이름이 `orders/order-list.ts`, `order-filter.ts`, `cancel-order-dialog.ts`로 같았고 `ng generate`는 아무도 쓰지 않았다(스킬은 CLI 생성을 지시). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- B가 읽은 스킬 파일: SKILL.md, `signal-forms.md`, `testing-fundamentals.md`, `components.md`, `naming-conventions.md`, `pipes.md`, `component-styling.md`, "dialog" grep(0건). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- A·C는 `Date | null` 날짜 모델로 `toISOString().slice(0, 10)` UTC 처리와 jsdom 다른 realm `Date` 보정을 넣었고, B는 `'YYYY-MM-DD'` 문자열 + `validate`였다. 날짜 입력칸 `min`/`max`: A 둘 다, B 없음, C 종료일 `min`만. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- headless(127.0.0.1:5241~5243): 11-10~11-20 3건, 같은 날 1건, 뒤집힌 기간 0건과 오류 문구(B만 `role="alert"`, A·C는 `aria-describedby`), 모달 열면 '닫기'에 포커스, 배경 클릭 막힘, Esc·'닫기'는 상태 그대로, 390px 넘침 없음, 콘솔 오류 없음. '주문 취소' 뒤 포커스는 A·C 안내 문구, B `<body>`. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- C(CLAUDE.md)의 요청 밖 변경: `/orders` 지연 로딩 라우터, `tsconfig.json`에 `"strict": true`·`strictTemplates`(TypeScript 6.0.3은 strict 기본, Angular 22는 `strictTemplates !== false`로 기본 켜짐), 공통 `.input` 테두리 `#c9c9d0`→`#8a8a93`(흰 배경 1.65:1→3.42:1), `@Service()` `OrderStore`, `src/test-setup.ts`. 일부러 코드를 망가뜨려 테스트 실패 확인, TZ LA·UTC+14로 재실행. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Limits and gotchas

- 비교는 같은 모델 하위 세션 흉내로 각 1회다. 실제 Claude Code 런타임의 스킬 로딩이 아니고, 폴더 경로(`work/angular-skills/arms/a`)에 "skills"가 보였다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 새 v22 프로젝트만 돌렸다. 옛 문법이 섞인 기존 프로젝트에서 스킬이 옛 문법을 막는지는 확인하지 않았다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 세션 B·C가 규칙("프로젝트 폴더 안에만")에도 세션 scratchpad에 자기 코드 사본을 2개씩 썼다(Prettier 비교, 변이 테스트 백업). 확인 뒤 지웠다. [[llm-evals]] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 스킬 "null 금지" 규칙을 따르면 Signal Forms `minDate`/`maxDate`(Date 기반)가 주는 `min`/`max` 속성을 잃는다. 문서는 둘의 관계를 말하지 않는다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Security and privacy

- 스킬 파일에는 네트워크 호출·스크립트가 없다. `angular-new-app`은 `ng`가 없으면 사용자에게 물어 `npm install -g @angular/cli`를 권한다(묻는 전역 설치). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `ng new --ai-config=claude-code`가 만드는 `.mcp.json`은 `"command": "npx", "args": ["-y", "@angular/cli", "mcp"]`로 버전 고정이 없다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `ng mcp` `search_documentation`은 질의를 `https://L1XWT2UJ7F-dsn.algolia.net/1/indexes/angular_v22/query`로 보낸다(앱 ID `L1XWT2UJ7F`, 키는 번들 안에 AES-256-GCM으로 암호화). `--local-only`면 빠진다. `--read-only`는 `run_target`·dev 서버 시작·중지를 뺀다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- Angular CLI는 첫 대화형 실행 때 사용 통계 수집을 묻는다. `NG_CLI_ANALYTICS=false`면 꺼진다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Use cases

- Angular 22 새 API(Signal Forms, `httpResource`, `linkedSignal`, `@boundary`)를 쓰는 화면 작업에 `angular-developer`만 프로젝트 범위로(해 봤음: Signal Forms). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (아이디어) NgModule 시절 화면 정리에 `migrations.md`의 schematic 순서(standalone 세 단계)를 따르게 하기. [[legacy-modernization]] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (아이디어) 규칙 파일(CLAUDE.md)은 구조를 바꾸는 줄에 조건을 붙여 짧게, 세부 API는 스킬로 나누기. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- MCP를 붙인다면 `--read-only --local-only`로 `list_projects`·`get_best_practices`만 쓰고 빌드·테스트는 터미널로(로컬에서 도구 목록 확인함). [[mcp]] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]], [[mcp]], [[claude-code]], [[shadcn-skills]], [[vercel-agent-skills]], [[ecc]](`rules/angular`), [[nextjs-skills]], [[vue-skills]], [[expo-skills]], [[llm-evals]], [[legacy-modernization]]. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
