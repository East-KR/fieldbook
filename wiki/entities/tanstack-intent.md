---
name: tanstack-intent
description: TanStack Intent(`@tanstack/intent`). 라이브러리 메인테이너가 에이전트 스킬을 npm 패키지의 `skills/<name>/SKILL.md`에 넣어 코드와 같은 버전으로 배포하게 하는 CLI와, 소비 프로젝트에서 node_modules의 스킬을 찾아(`intent list`·`intent load`) 허용 목록·AGENTS.md 블록·Claude Code/Codex 훅으로 에이전트에 잇는 방식. 라이브러리 스킬의 버전 맞춤, SKILL.md 예제 타입 검사(`maintainer validate`), TanStack 패키지가 실제로 싣는 스킬, skills CLI `experimental_sync`·Skills over MCP와의 차이를 볼 때 읽는다.
aliases: ["TanStack Intent", "@tanstack/intent", "intent CLI", "tanstack intent", "Intent skills", "intent list", "intent load", "intent install", "intent hooks install", "intent maintainer", "maintainer validate", "maintainer stale", "intent.skills", "intent.exclude", "tanstack-intent keyword", "intent-skills block", "intent-claude-gate.mjs", "Agent Skills Registry", "npm 패키지 스킬", "패키지에 실린 스킬", "라이브러리 공식 스킬", "버전별 스킬"]
metadata:
  type: tool
  repo: TanStack/intent
  homepage: https://tanstack.com/intent/latest
  license: MIT
  tags: [AI×FE, 에이전트 스킬, React, TypeScript]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-tanstack-intent]
  goals: [framework-skills, skill-authoring]
  use_when: "라이브러리를 npm으로 배포하는 팀이 스킬을 패키지에 싣고, SKILL.md 예제를 라이브러리 타입으로 CI에서 검사하고 싶을 때. 소비 쪽에서는 설치된 의존성에 어떤 스킬이 들어왔는지 `intent list`로 보고 허용 목록으로 거를 때."
  avoid_when: "스킬을 싣지 않은 라이브러리(TanStack Query·Form·Virtual 등)만 쓸 때, 또는 편집을 막는 강제 장치를 기대할 때(훅 게이트는 advisory). 이번 TanStack Table 과제에서는 소비자 설정이 결과를 바꾸지 않았다."
  install_risk: low
  cost: "@tanstack/intent 0.5.7 1.1MB·의존성 0, TypeScript 포함 설치 0.5초, validate 0.43초. Table v9 과제 첫 편집까지 스킬 읽음 125~126초 vs 스킬 없음 171초(각 1회)"
  evidence: one-run
---

## Current picture

- TanStack Intent는 "A CLI for library maintainers to generate, validate, and ship Agent Skills alongside their npm packages"다. 2026-01-23 생성, MIT, 별 366, 분석 커밋 af1a9e9(2026-12-03), npm `@tanstack/intent@0.5.7`(2026-12-04 배포). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 스킬은 라이브러리 패키지의 `skills/<name>/SKILL.md`에 들어가 패키지 버전과 함께 배포된다. 소비 쪽은 `intent list`(node_modules·워크스페이스·Yarn PnP 탐색)와 `intent load <package>#<skill>`로 읽고, 에이전트는 셸 출력으로 받는다(네이티브 `.claude/skills/` 스킬이 아님). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 가장 쓸모 있던 기능은 `intent maintainer validate`: SKILL.md의 `ts`/`js` 코드 블록을 라이브러리 타입으로 컴파일해 없어진 export(`TS2305`)와 바뀐 인자 모양(`TS2559`)을 줄 번호로 잡았다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- TanStack Table 9.3.1 정렬 표 과제(같은 모델 하위 세션 3개, 1회씩): Intent 설정 세션, 설정 없이 node_modules의 `skills/`를 스스로 찾은 세션, 스킬 폴더를 지운 세션 모두 v9 API(`useTable`, `tableFeatures`, `rowSortingFeature`)로 통과. 스킬을 읽은 두 세션은 첫 편집까지 125~126초, 없는 세션 171초. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- TanStack 최신판 중 스킬을 싣는 것: Table v9, Router·Start, DB, AI. Query·Form·Virtual·Store·Pacer는 0개(Query 스킬 PR #10879는 2026-08-17 병합 없이 닫힘). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 가장 중요한 주의점: 0.5.7에서 허용 목록(`package.json#intent.skills`)이 없으면 찾은 스킬(전이 의존성 포함)을 모두 띄우고 알림만 내며, 스킬 내용이 의존성 업데이트로 바뀌어도 알리지 않는다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
다른 섹션: Verdict, What it is, How to run, Observed results, Agent sessions, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 라이브러리 메인테이너에게 추천: `maintainer validate`의 예제 타입 검사와 `expect-error=TS…` 표시가 스킬이 라이브러리 API와 어긋나는 순간을 CI에서 잡는다(가짜 라이브러리 2.0.0→2.1.0에서 확인). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (판정) 소비 쪽 Intent 설정(허용 목록, AGENTS.md 블록, 훅)은 선택 사항으로 본다. Table v9 과제에서 설정 세션과 설정 없는 세션이 같은 스킬을 읽고 import 목록까지 거의 같은 코드를 냈다. 이득은 "패키지 안에 스킬이 있다"에서 나왔다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (판정) 스킬 자체의 효과는 정답 여부가 아니라 비용이었다: 스킬 폴더를 지운 세션도 타입 정의를 읽어 맞혔지만 첫 편집까지 45초쯤, 그때 맥락 11k~20k 토큰 더 썼다(각 1회). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (판정) 레포에서 복사하는 스킬과 달리 버전이 설치된 패키지에 묶인다. [[antfu-skills]]의 스킬 팩은 upstream 기본 브랜치를 따라가 도구 버전과 어긋났고, [[shadcn-skills]]는 실행 때 CLI로 현재 상태를 받아 같은 문제를 푼다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (판정) install_risk low: 설치·쓰기가 프로젝트 안에서 끝나고(`.claude/settings.json`, `.intent/hooks/`, `AGENTS.md`, `package.json`), 텔레메트리 코드가 없으며, 네트워크는 `maintainer stale`의 npm 레지스트리 조회뿐이다. 사용자 범위 훅은 `--scope user`를 줄 때만 쓴다. 다만 허용 목록 없는 기본값과 내용 변경 무알림은 [[cautions-medium-2]] 148번, 막지 않는 편집 게이트는 [[cautions-low-2]] 340번이다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (판정) 편집을 막는 장치로는 쓰지 않는다: 0.5.7 게이트는 SessionStart 카탈로그를 검사로 기록해 보통 세션에서 아무것도 막지 않고, Bash 편집과 heredoc 글자를 거르지 못한다([[cautions-low-2]] 340번). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## What it is

- 명령: 소비자용 `list`, `load`, `install`, `hooks install`, `exclude`; 메인테이너용 `maintainer setup|add|meta|validate|remove|status|sync|review|check|stale`; 그 밖에 `setup`(CI 템플릿), `edit-package-json`. 예전 최상위 `validate`·`stale`·`meta`·`review`도 계속 돈다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 스킬 머리말: 표준 `name`, `description`(1024자 이하), `license`, `compatibility`, `metadata`, `allowed-tools`에 Intent가 `sources`, `requires` 배열과 `metadata.library`·`library_version`·`type`·`framework`를 더한다. 파일은 500줄 이하. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 메인테이너 계획 기록 세 개: `domain_map.yaml`(도메인·개발 과제), `skill_spec.md`(범위·결정·기록), `skill_tree.yaml`(스킬 위치·소스·선행 스킬·배포 선택). 단일 패키지는 `skills/_artifacts/`, 모노레포는 루트 `_artifacts/`. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 작성 절차 메타 스킬 4개가 패키지 `meta/`에 있다: `domain-discovery`, `generate-skill`(85줄), `tree-generator`, `skill-staleness-check`. 메인테이너의 코딩 에이전트가 `intent maintainer meta generate-skill` 출력을 읽고 스킬을 쓴다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 레지스트리(tanstack.com/intent/registry)는 `tanstack-intent` keyword로 npm 패키지를 찾아 색인한다고 문서가 적는다. 2026-12-04 화면: 583 packages, 1821 skills, 15777 versions indexed. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- npm에서 `keywords:tanstack-intent` 패키지 621개, 그중 `@tanstack/` 54개(Redux Toolkit, tRPC, Apollo Client, Solid, Prisma 등 포함). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## How to run

- 메인테이너: `npm install -D --ignore-scripts @tanstack/intent@0.5.7 typescript@5.9.3` → `npx intent maintainer setup --distribution none` → `npx intent maintainer add <name> --domain <d> --description "…" --source <file> --task "…"` → SKILL.md 작성 → `npx intent maintainer validate` → `npx intent maintainer sync` → `npx intent maintainer review --json > .intent/review.json`(항목마다 `outcome`·`reason`·`evidence` 기록) → `npx intent maintainer review --record .intent/review.json` → `npx intent maintainer check` → `npm pack`. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 소비자: `npm install -D @tanstack/intent` → `npx intent list` → `package.json`에 `"intent": { "skills": ["@tanstack/react-table", "@tanstack/table-core"] }`(또는 대화형 `npx intent install`) → `npx intent install`(AGENTS.md 블록) → 필요하면 `npx intent hooks install --agents claude`. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 예제 검사 표시: ` ```ts no-check `, ` ```ts expect-error `, ` ```ts expect-error=TS2305 `. TypeScript 5.0 이상이 레포에 있어야 하고, 없으면 검사를 건너뛰었다고 알린다. TypeScript 7.0은 Node 24 이상에서만, 7.1은 미지원(문서). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Observed results

- `maintainer setup`은 묻지 않고 `skills/_artifacts/` 기록 3개, AGENTS.md `intent-maintainer` 블록, `.github/workflows/check-skills.yml`(TanStack/intent 재사용 워크플로를 SHA `ecfcc5a5…`로 고정, 잡별 최소 권한)을 썼다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- `maintainer add`는 `<!-- intent:needs-authoring -->` 표시가 든 빈 SKILL.md와 세 기록의 항목을 만든다. 본문은 사람이나 에이전트가 쓴다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- v1 API 예제: `skills/period-filter/SKILL.md:20: TS2305: Module '"@fieldbook-demo/order-period"' has no exported member 'inRange'.`(exit 1, 0.43초). v2 예제와 `expect-error=TS2305` 옛 API 블록으로 고치자 `✅ Validated 1 skill file — all passed`. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- `maintainer sync`는 `package.json`의 `files`에 `"skills/period-filter"`, `keywords`에 `"tanstack-intent"`를 넣었다. tarball 4파일(SKILL.md 1.4kB 포함), 계획 기록과 `.intent/review-state.json`은 빠졌다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 2.1.0에서 `filterByPeriod` 인자를 바꾸자: `stale` → `period-filter: version drift (2.0.0 → 2.1.0)`(exit 0), `validate` → `SKILL.md:29: TS2559 …`(exit 1), `check` → `2 pending review item(s)`(sources의 `index.js`·`index.d.ts` 변경). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 소비 프로젝트 `intent list`(허용 목록 없음): `3 intent-enabled packages, 9 skills`(직접 설치하지 않은 `@tanstack/table-core` 포함)와 `intent.skills is not set — all discovered skill sources are surfaced` 알림. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 허용 목록에서 `@tanstack/table-core`를 빼면 `intent load @tanstack/table-core#core`가 `is not listed in intent.skills`로 거부된다. react-table `getting-started`는 첫 줄에서 그 스킬을 먼저 불러오라고 시킨다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- `intent load --json`은 `version`(9.3.1)·`path`를 주고, 본문 상대 링크를 `node_modules/@tanstack/react-table/skills/…`로 바꿔 출력했다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 0.5.7이 만든 AGENTS.md 블록은 `npm exec --no -- intent list|load`를 쓴다(설치된 CLI만, 내려받지 않음). 로컬 Intent가 없는 프로젝트에서도 같았다. 문서의 `@tanstack/intent@latest` 문구와 다르다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- react-table 스킬 수: 8.21.3 0개, 9.0.0·9.1.0 6개, 9.3.1 3개(나머지는 references로 이동). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 최신판 SKILL.md 수: react-router 3, router-core 10, react-start 3, start-client-core 7, react-table 3, table-core 5, react-db 1, db 7, ai 12; react-query·query-core·react-form·form-core·react-virtual·virtual-core·react-store·pacer·react-pacer 0. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 레지스트리 카드 이상: `table-core`는 "0 skills"인데 9.3.1 tarball에 SKILL.md 5개, `router-core`는 keyword가 없는데 10 skills로 올라 있다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Agent sessions

- 과제: "주문 목록 표를 프로젝트에 설치된 @tanstack/react-table로 바꿔 주세요. 주문일과 금액 열 머리글을 누르면 오름차순·내림차순으로 정렬되게 …". 공통 예제 order-admin + `@tanstack/react-table@9.3.1`. Agent 도구 흉내(실제 Claude Code 런타임 아님), 각 1회. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- A(설정 없음, 스킬 폴더 있음): `package.json`의 `files: ["dist","skills"]`를 보고 SKILL.md 4개와 sorting 참고 문서를 `cat`으로 읽음. 192.1초, 도구 21회, 99,625 토큰, 첫 편집 17번째 호출·126.5초, diff +91/−15. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- B(Intent 설정 + SessionStart 카탈로그 2,176바이트 + AGENTS.md 블록): `intent list` 뒤 `intent load` 3번. 226.4초, 28회, 110,554 토큰, 첫 편집 17번째·124.5초, diff +199/−15(jsdom 확인 스크립트 113줄 포함). 프로젝트 밖(scratchpad)에 `package.json.bak`·`package-lock.json.bak`을 썼다(기록자가 지움). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- C(스킬 폴더 삭제): react-table README의 `npx @tanstack/intent@latest install` 권유를 "에이전트 설정을 바꾼다"며 건너뛰고 `dist` 타입·소스를 읽음. 268.1초, 26회, 122,220 토큰, 첫 편집 18번째·170.9초(맥락 107,044 토큰 vs A 86,822, B 95,795). 세 번째 클릭은 정렬 해제(라이브러리 기본). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 세 결과 모두 headless 시나리오(금액·주문일 오름↔내림, 검색 1건, 정렬 후 취소, 콘솔 오류 0)를 통과했다. 세 세션 모두 먼저 설치 버전(9.3.1)이 v8과 다르다는 점을 확인했다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Limits and gotchas

- 첫 `intent install`은 대화형 TTY가 필요하다. 없으면 `Permissions: failed: intent.skills is not configured. Run \`intent install\` in an interactive terminal …`로 아무것도 쓰지 않는다. 확인 창 기본 선택은 Cancel. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- Enable all은 `intent.skills: ["*"]`를 저장하고 `unvetted skills may be surfaced into agent guidance` 알림을 낸다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 0.5.7 Claude 훅은 `SessionStart`와 `PreToolUse`(matcher `Bash|Write|Edit|MultiEdit|NotebookEdit`)만 설치한다. 레포 문서의 `PostToolUse` 기록은 배포 뒤 커밋(#382) 내용이다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 편집 게이트 시뮬레이션: SessionStart 없는 세션의 `Edit`은 deny, `Bash` `sed -i`는 통과, `npm exec --no -- intent list`는 실행 전 PreToolUse에서 기록, heredoc 속 `intent list` 글자로도 통과, SessionStart 세션은 카탈로그 자체가 검사로 기록돼 이후 Edit 통과. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- `maintainer stale`은 `library_version`과 패키지 버전만 비교해 패치 버전에도 뜨고 exit 0(`--check`로 실패). 내용이 틀렸는지는 `validate`의 타입 검사와 사람의 검토가 본다. 메인테이너가 검사를 건너뛰면 틀린 예제가 든 스킬이 그대로 배포된다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- skills CLI `experimental_sync`와 달리 스킬이 네이티브 스킬 폴더에 들어가지 않는다. 에이전트가 안내(AGENTS.md·훅 카탈로그)를 받아야 `intent load`를 실행한다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Security and privacy

- 탐색은 파일 읽기만 한다(문서: 발견한 패키지 코드를 import·실행하지 않음, 예외는 Yarn PnP `.pnp.cjs`). 소스 grep에서 텔레메트리 코드는 없었고 `fetch`는 `staleness/check.ts`의 `https://registry.npmjs.org/<pkg>/latest` 한 곳이다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 훅 스크립트는 세션 시작마다 프로젝트의 `npm exec --no -- intent list --json --no-notices`를 `INTENT_AUDIENCE=agent`로 실행하고, 기록을 `$TMPDIR/tanstack-intent-hooks-<uid>/<sha256>.jsonl`(디렉터리 0700, 7일 뒤 삭제)에 남긴다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- `--scope user`일 때만 `~/.claude/settings.json`·`~/.codex/hooks.json`을 고치고 스크립트를 `~/.tanstack/intent/hooks/`에 둔다(코드 확인, 실행 안 함). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 스킬은 의존성과 함께 바뀌는 지시문이다. 0.5.7은 허용 목록 없이도 동작하고(향후 필수 예정이라는 알림), 허용한 패키지의 내용 변경을 알리지 않는다. `git:` 출처는 예약만 돼 있고 거부된다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Use cases

- (아이디어) 사내 공통 라이브러리에 SKILL.md를 싣고 `maintainer validate`를 CI에 넣어, API 변경 때 스킬 예제가 같이 깨지게 한다(가짜 라이브러리로 흐름은 확인). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 새 메이저 버전 이전(예: Table v8→v9): `intent list`로 `migrate-v8-to-v9` 같은 이전 스킬이 있는지 먼저 보고 에이전트에 불러오게 한다(정렬 과제에서 스킬 읽은 세션이 첫 편집까지 45초쯤 빨랐다). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (아이디어) CI에서 `npx intent list --json`으로 어떤 의존성이 에이전트 지시문을 싣고 들어왔는지 점검하고 `intent exclude`로 거른다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 일반. skills CLI(`experimental_sync`)는 [[skills-cli]]. Intent는 Agent Skills 표준 머리말에 `sources`·`requires`·`metadata.library_version`을 더한다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- [[skills-over-mcp]] — MCP 서버가 스킬을 싣는 길. Claude Code는 서버 스킬을 버전마다 승인받지만 Intent는 내용 변경을 알리지 않는다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- [[antfu-skills]] — skills CLI `experimental_sync`(skills-npm 명세)로 node_modules 스킬을 `.agents/skills/`에 링크하는 방식. 같은 소비 프로젝트에서 dry-run은 직접 의존성 스킬 4개만 찾았다(Intent는 9개). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- [[shadcn-skills]], [[mastra]] — 라이브러리가 버전 맞춤 지침을 주는 다른 방식(실행 때 CLI로 상태 주입, `node_modules/@mastra/*/dist/docs/` 안내). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- [[agents-md]], [[claude-code]], [[codex]] — `intent install`이 쓰는 안내 블록과 훅 대상. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
