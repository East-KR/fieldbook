---
name: open-design
description: Open Design(nexu-io/open-design). 브리프를 받아 로컬 코딩 에이전트(Claude Code, Codex 등)로 HTML 프로토타입·덱·미디어를 만드는 오픈소스 데스크톱 디자인 작업 공간(Electron/Next.js + 로컬 데몬). 디자인 시스템을 `DESIGN.md` + `tokens.css` 패키지로 표현하는 법, 브리프→프로토타입 프롬프트 흐름, `lint-artifact` 'AI 티' 규칙 16개, Claude Code 연결(앱이 `claude -p`를 띄우는 방향과 `od mcp install claude`로 MCP 서버를 붙이는 방향), 로컬에 남는 데이터와 텔레메트리 기본값을 볼 때 읽는다. 실행하지 않고 문서·코드로만 정리한 노드다.
aliases: ["Open Design", "OpenDesign", "오픈 디자인", "nexu-io/open-design", "open-design.ai", "od", "od mcp", "od mcp install", "od mcp install claude", "OpenDesign Cloud", "Design Jury", "Critique Theater", "lint-artifact", "lint-artifact.ts", "TOKEN_SCHEMA", "DESIGN.md + tokens.css", "design-systems/default", "Neutral Modern", "OD Next", "od-next-strategy", "od-default", "open-design.json", "question-form", "Claude Design 오픈소스 대안", "Claude Design open source alternative"]
metadata:
  type: tool
  repo: nexu-io/open-design
  homepage: https://open-design.ai
  license: Apache-2.0
  tags: [AI×FE, 디자인 시스템, MCP, Claude Code, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-open-design, 2026-12-02-skills-over-mcp, 2026-12-11-hyperframes]
  goals: [ui-design]
  use_when: "(문서 기준) 브리프에서 HTML 프로토타입·덱을 로컬 코딩 에이전트로 뽑는 데스크톱 작업 공간이 필요할 때. (문서 기준) 디자인 시스템을 `DESIGN.md` + `tokens.css`(공통 토큰 56개) 패키지로 정리하는 틀이나 to-be 토큰의 빠진 칸 점검표가 필요할 때."
  avoid_when: "(문서 기준) 사내 레포·사내 브리프를 다룰 때(에이전트를 `bypassPermissions` 등 승인 없는 모드로 띄우고, 새 설치 텔레메트리 기본값이 프롬프트·응답을 보내는 `content: true`). (문서 기준) 실제 제품 컴포넌트로 화면을 만들 때는 astryx, 있는 페이지 'AI 티' 검사는 impeccable."
  install_risk: high
  cost: "미측정(실행 안 함), macOS arm64 DMG 431,797,406바이트"
  evidence: docs-only
---

## Current picture

- 브리프를 받아 사용자 PATH의 코딩 에이전트 CLI로 HTML 프로토타입·덱·이미지·영상을 만드는 로컬 우선 디자인 작업 공간이다. Next.js 16 화면(또는 Electron 셸) + 로컬 데몬(Node 24, Express, SSE, `better-sqlite3`) + 데몬이 띄우는 CLI의 세 층이다. Apache-2.0, 별 110,516개, 포크 12,462, 커밋 829d4c6(2026-12-01), `package.json` 0.27.3, 최신 릴리스 `open-design-v0.27.2`(2026-11-19). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 실행하지 않았다(status reference-only). DMG 데스크톱 앱이라 GUI 창이 뜨고 레포가 GitHub 기준 3,661,282KB라, `gh api`와 blobless sparse 클론(17개 경로, 파일 1,657개, 83MB)으로 문서·코드만 읽었다. 앱·데몬·`od` CLI·설치 스크립트는 돌리지 않았다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- README에 따르면 "We don't ship an agent": 런타임 정의 27개(실행 파일 26종)로 Claude Code, Codex, Cursor 등을 띄우고, CLI가 없으면 BYOK 프록시나 OpenDesign Cloud를 쓴다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 디자인 시스템은 폴더 하나(`manifest.json` + `DESIGN.md` + `tokens.css`)이고 `tokens.css`는 공통 `TOKEN_SCHEMA` 56개 변수(A1-identity 8, A1-structure 18, A2 26, B-slot 4)를 채운다. README 151개, 트리 152개 폴더. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 브리프→프로토타입(기존 프롬프트 기준): 필요할 때만 `<question-form>` → 브랜드 결정(`brand-spec.md` 추출 또는 활성 디자인 시스템 또는 다섯 방향 중 자동 선택) → `TodoWrite` 계획 → 시드 템플릿 복사·`:root`에 토큰 붙이기 → 체크리스트·5축 자기 비평 → `lint-artifact` → 샌드박스 iframe 미리보기. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 문서에 따르면 프롬프트 구현이 둘이고(기존 `apps/daemon/src/prompts/`와 `od-next-strategy` 플러그인의 OD Next) OD Next가 기본으로 켜져 있어, 질문·비평 단계가 실행마다 다를 수 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 'AI 티' 린트 `lint-artifact.ts`는 규칙 16개(P0 10, P1 5, P2 1)이고 결과를 화면 배지와 에이전트 알림으로 보낸다. `craft/README.md`에 따르면 P0여도 저장을 막지 않는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- Claude Code와 두 방향으로 붙는다: (A) 데몬이 `claude -p --input-format stream-json --output-format stream-json --verbose … --permission-mode bypassPermissions`를 프로젝트 cwd에서 띄움, (B) `od mcp install claude`가 `claude mcp add --scope user open-design …`로 stdio MCP 서버를 등록하고 도구 22개(읽기 12, 쓰기 10)를 줌. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 가장 중요한 주의: 에이전트가 권한 확인 없이(`bypassPermissions`) 돌고, 공식 빌드의 새 설치 텔레메트리 기본값이 `metrics: true, content: true`(프롬프트·응답·도구 입출력을 잘라내고 걸러 Langfuse로)이며, MCP에 `delete_file`·`delete_project` 같은 쓰기 도구가 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- CONFLICT(README 대 코드, 같은 원문 안): README(2026-12-01-open-design, 2026-12-01)는 MCP 보안 모델을 "Read-only by default"라 하고, 같은 날 커밋 829d4c6의 `mcp.ts`는 쓰기 도구 10개를 조건 없이 `tools/list`에 내놓는다. 원문끼리의 충돌이 아니라 한 원문이 README와 코드를 대 본 결과다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 주의점 순위: [[cautions]] 5·13번(승인 우회 실행, 동의 전 내용 텔레메트리), [[cautions-medium]] 59·89·111번. 모두 코드·문서로만 확인했다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (추정) `od mcp`의 `od://skills/<id>/SKILL.md` 리소스는 MCP 공식 스킬 확장(SEP-2640) 이전의 비표준 형태다. 표준으로 옮기려면 `skill://` 주소와 `skills/list`가 필요하다(2026-12-02 skills-over-mcp 글의 판단, 확인 안 함). [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, Brief to prototype, Design systems, Templates skills and plugins, Claude Code and MCP, Local storage, Security and privacy, Limits and gotchas, Compared with tested tools, Use cases, Related.

## Verdict

- (판정) (문서 기준) 시안·프로토타입을 만드는 작업 공간이다: 브리프 → 필요할 때만 질문 폼 → 브랜드 결정 → 시드 템플릿에 토큰 붙이기 → 5축 자기 비평 → `lint-artifact` 16개 → 미리보기 흐름이고, 제품 코드는 [[astryx]] 같은 컴포넌트 시스템으로 옮기는 흐름을 원문이 제안한다. 실행하지 않아 결과 품질은 모른다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) (문서 기준) 'AI 티'를 생성 루프 안에서 에이전트에게 되돌리는 세 번째 자리다: 있는 페이지 검사는 [[impeccable]], 새 페이지 짓기는 [[hallmark]]이고, Open Design 린트는 P0여도 저장을 막지 않는다. 기본 시스템이 Inter라 Impeccable `overused-font`와 부딪힌다. 세 검사기를 나란히 돌린 적은 없다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) (문서 기준) 디자인 시스템을 에이전트에게 주는 틀로 참고할 만하다: 글(DESIGN.md)과 값(tokens.css 56개)을 나누고 결과물 첫 `<style>`에 `:root`를 그대로 붙이게 해 raw hex를 린트로 막는다. Impeccable(앞머리 허용 목록)·Hallmark(루트 `design.md`)와 DESIGN.md 모양이 달라 섞으려면 형식부터 맞춰야 한다([[design-systems]]). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) install_risk high(기준 1, 문서·코드 기준): 데몬이 띄우는 에이전트가 기본으로 Claude `--permission-mode bypassPermissions`, Cursor `--force` 등 승인 없는 모드이고 폴더 가져오기는 내 레포를 그대로 작업 위치로 쓴다([[cautions]] 5번). 공식 빌드 새 설치 기본값이 `metrics: true, content: true`라 첫 실행 배너 전부터 프롬프트·응답·도구 입출력을 걸러 Langfuse로 보낸다(13번). MCP 쓰기 도구 10개가 README의 "Read-only by default"와 달리 조건 없이 나오고([[cautions-medium]] 59번), 미디어 키가 없으면 `~/.codex/auth.json` 키를 빌려 쓰며(89번), `od mcp install claude`는 사용자 범위에 등록한다(111번). 낮추는 법: 첫 실행 배너에서 Don't share를 고르기 전에는 사내 브리프를 넣지 않고, 새 프로젝트 폴더에서만 쓰고, MCP 권한은 읽기 도구로 묶고, `--print`로 등록 명령을 먼저 본다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다(실행 안 함). 레포가 GitHub 기준 3,661,282KB, macOS arm64 DMG가 431,797,406바이트라 받는 것만도 크다(문서 기준). [source: 2026-12-01-open-design | as-of: 2026-12-01]

## What it is

- 재료는 네 갈래다: 디자인 시스템(`design-systems/`, 브랜드), 디자인 템플릿(`design-templates/`, SKILL.md 115개, 렌더링 틀), 기능 스킬(`skills/`, SKILL.md 169개), 플러그인(`plugins/`, `open-design.json`). 브랜드와 무관한 규칙 `craft/`(규칙 파일 11개)가 따로 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 웹 UI와 `od` CLI가 같은 데몬 HTTP API(`/api/*`)를 부른다(`docs/architecture.md`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 배포: macOS(arm64, x64) DMG와 Windows exe. macOS arm64 DMG는 431,797,406바이트. Linux는 소스 실행만, Docker Compose(기본 포트 7456)도 있다(README). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 레포 생성 2026-04-28. 초기 스크린샷의 프로젝트 이름은 "Claude Design Open Source Alternative"였다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 참고·출처(README References): huashu-design(anti-AI-slop 체크리스트, 5축 비평), guizang-ppt-skill(덱), html-ppt-skill, open-codesign(UX 패턴), multica(데몬+어댑터 구조), VoltAgent/awesome-design-md(초기 DESIGN.md 70개), heygen hyperframes(HTML→MP4). [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Brief to prototype

- 요청 경로: Home 입력 → 프로젝트 생성(`kind: prototype` 등) → `POST /api/chat` → 데몬이 디자인 시스템·주 스킬 또는 템플릿·런타임을 정하고 프로젝트 폴더를 cwd로 에이전트를 띄워 SSE로 중계 → 쓴 파일 중 미리볼 수 있는 것이 결과물(`docs/architecture.md`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 프롬프트 조립(`apps/daemon/src/prompts/system.ts` `composeSystemPrompt`, 기존 경로): discovery 규칙 → 디자이너 지침 → `## Active design system`(DESIGN.md) → `## Active design system tokens`(tokens.css, ":root 블록을 첫 `<style>`에 그대로 붙여 넣으라") → 부품 목록 → `## Active craft references` → `## Active skill`(SKILL.md) → 플러그인 입력·메타데이터. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 스킬 폴더는 프롬프트에 통째로 넣지 않고 `<project-cwd>/.od-skills/<basename>-<hash>/`에 실제 복사본을 두고 경로만 알린다(심볼릭 링크 아님). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `discovery.ts` RULE 1: 결과를 바꿀 만큼 중요한 정보가 비었을 때만 `<question-form>`(도구 호출이 아닌 텍스트 블록)을 내고 턴을 끝낸다. 답은 다음 사용자 메시지(`[form answers — discovery]`)로 온다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- RULE 2: 브랜드 자료가 있으면(Branch A) CSS에서 hex를 뽑아 색 토큰 6개(OKLch)·글꼴 3종·배치 규칙을 `brand-spec.md`로 쓰고, 없으면(Branch B) 활성 디자인 시스템, 그것도 없으면 다섯 방향(`editorial-monocle`, `modern-minimal`, `human-approachable`, `tech-utility`, `brutalist-experimental`) 중 하나를 에이전트가 고른다. 방향 선택 UI는 지금은 사용자가 대안을 원할 때만(`docs/atoms.md`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- RULE 3: 첫 도구 호출은 `TodoWrite`, 기본 계획 9단계. 7단계 체크리스트(P0 전부 통과), 8단계 5축 자기 비평(philosophy, hierarchy, execution, specificity, restraint를 1~5점, 3 미만이면 고침). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- OD Next 프로토타입 지침은 "Writing the primary HTML deliverable to disk IS the delivery"라며 두 번째 패스를 금지한다. 문서에 따르면 OD Next 진입 조건은 시나리오 출처 `automatic_default` 등이다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 기본 플러그인 `od-default` 파이프라인: discovery(`discovery-question-form`) → plan(`direction-picker`, `todo-write`) → generate(`file-write`, 미디어, `live-artifact`) → critique(`critique-theater`, `until: critique.score>=4 || iterations>=3`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- Design Jury(`critique-theater`): 문서에 따르면 한 세션 안에서 다섯 역할(designer 0, critic 0.4, brand 0.2, a11y 0.2, copy 0.2 가중)이 채점하고 10점 만점 8.0 이상이면 내보내며 최대 3라운드. 기본 켜짐 여부는 롤아웃 단계에 달림. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 파일 도구가 없는 BYOK·plain 실행은 완성 소스를 `<artifact>` 블록 하나로 답하고 화면이 파싱한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 미리보기는 샌드박스 iframe. 댓글·편집·트윅 브리지는 `srcdoc` 렌더에서만 붙는다. 내보내기: HTML(인라인), PDF, PPTX, ZIP, Markdown, MP4(HyperFrames). [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Design systems

- 패키지 최소 모양: `manifest.json`(`schemaVersion: od-design-system-project/v1`, id·name·category·source·files) + `DESIGN.md`(H2 7개 이상, 번호 체계 없음) + `tokens.css`. DESIGN.md만 있는 옛 폴더도 읽는다(`docs/design-systems.md`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `TOKEN_SCHEMA`(`packages/contracts/src/design-systems/token-schema.ts`) 56개: `--bg`, `--surface`, `--fg`, `--muted`, `--border`, `--accent`, `--font-display`, `--font-body`(A1-identity 8) 외 글자 크기·섹션 간격·컨테이너(A1-structure 18), 간격·반경·그림자·포커스·움직임(A2 26), `--surface-warm`·`--fg-2`·`--meta`·`--border-soft`(B-slot 4). 브랜드 고유 토큰은 허용 목록으로만. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 풍부한 패키지는 `USAGE.md`(Read Order, Design Highlights, Do, Avoid), `components.html`과 파생 `components.manifest.json`, `design-tokens.json`, `tailwind-v4.css`, `preview/`, `source/`(근거)를 더한다. 프롬프트에는 DESIGN.md·tokens.css·부품 목록만 넣고 나머지는 `od tools design-systems read --path <경로>`로 꺼낸다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 기본 시스템 "Neutral Modern"(`design-systems/default`): `--font-display`·`--font-body`가 `"Inter", -apple-system, system-ui, sans-serif`, 강조색 `#2F6FEB`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 카탈로그는 실제 서비스 브랜드를 본뜬 시스템이 많다(README: awesome-design-md에서 온 70개, awesome-design-skills의 57개). 내 브랜드는 `design-systems/<brand>/`에 넣거나 스크린샷·URL로 에이전트가 DESIGN.md를 만들게 한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 디자인 시스템 2.0 추출기는 가져온 토큰을 `TOKEN_SCHEMA`로 정규화하고 근거·점수(예: needs-rebuild 17/100)를 남긴다(`specs/current/design-system-2-backfill-plan.md` 그림). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `craft/`: 스킬이 `od.craft.requires: [typography, color, anti-ai-slop]`처럼 고른다. 값은 브랜드, 자간·강조색 남용·'AI 티' 패턴은 craft가 이긴다. `craft/anti-ai-slop.md`는 refero_skill(MIT)을 고친 것. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (추정) 결과물에 `:root` 블록을 그대로 붙여 넣으므로 디자인 시스템을 바꿔도 이미 만든 결과물은 바뀌지 않고 다시 생성해야 한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Templates skills and plugins

- 템플릿과 스킬 모두 Claude Code `SKILL.md` 형식 + `od:` 확장(`od.mode`, `od.platform`, `od.scenario`, `od.preview`, `od.design_system.requires`, `od.craft.requires`, `od.critique.policy`). `od:`가 없으면 기본값(mode 추론→`prototype`, 디자인 시스템 합침). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `web-prototype` 템플릿: 시드 `assets/template.html`, 섹션 골격 8개 `references/layouts.md`, 점검표 `references/checklist.md`. 머리말 `od.mode: prototype`, `preview.entry: index.html`, `design_system.sections: [color, typography, layout, components]`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 사용자 폴더(`skills/`, `design-templates/`)가 번들보다 먼저 읽혀 같은 이름이면 덮는다. 목록은 요청마다 다시 읽는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 화면의 Template 탭은 번들 템플릿이 아니라 사용자가 Share로 저장한 프로젝트 템플릿이다(`docs/modes.md`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 플러그인: `open-design.json`에 `od.kind`(skill/scenario/atom/bundle), `od.taskKind`, `od.mode`, `od.pipeline.stages[].atoms[]`, `od.capabilities[]`, `od.inputs[]`. README에 따르면 제한 설치는 기본으로 `prompt:inject`만 준다. `plugins/_official` 아래 `open-design.json` 479개. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 원자(atom) 목록에 `code-import`, `design-extract`, `token-map`, `diff-review`(code-migration용)가 있다. README 로드맵의 "Refresh-existing-codebase plugin"은 미완료로 표시된다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Claude Code and MCP

- (A) 런타임 정의 `apps/daemon/src/runtimes/defs/claude.ts`: `['-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose']` + 지원 시 `--include-partial-messages`, `--add-dir`, `--resume`/`--session-id` + `--permission-mode bypassPermissions`. 프롬프트는 JSONL `user` 메시지로 stdin에 쓰고 턴 끝까지 열어 둔다(`POST /api/runs/:id/steer`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (A) 실행 전 사용자의 외부 MCP 서버를 프로젝트 cwd의 `.mcp.json`에 쓴다(`externalMcpInjection: 'claude-mcp-json'`). 실행 중 `~/.claude/skills/`에 스킬을 심지 않는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (B) `od mcp install <agent> [--uninstall] [--print] [--json] [--name <name>] [--daemon-url <url>]`. 대상 17종(`AGENT_SLUGS`): cli 방식 4(claude, codex, reasonix, kimi), JSON 병합 10(cursor, copilot, cline, opencode 등, claude-desktop 포함), 스니펫만 3(pi, hermes, vibe). 서버 이름 기본 `open-design`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (B) Claude: `claude mcp add --scope user open-design -e OD_DATA_DIR=<데이터 폴더> -- <node> <cli.js> mcp`(사이드카 모드가 아니면 `--daemon-url http://127.0.0.1:<port>` 추가). 실행 경로는 데몬 `/api/mcp/install-info`에서 받아 Settings → MCP server 스니펫과 맞춘다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (B) 도구 22개: 읽기 12(`list_projects`, `get_active_context`, `get_artifact`, `get_project`, `get_file`, `search_files`, `list_files`, `list_skills`, `list_plugins`, `get_vela_login_status`, `get_run`, `list_agents`), 쓰기 10(`collect_brief`, `confirm_brief`, `create_artifact`, `write_file`, `delete_file`, `delete_project`, `create_project`, `start_vela_login`, `start_run`, `cancel_run`). `delete_project`는 `confirm: true` 필수. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (B) 리소스: `od://design-systems/<id>/DESIGN.md`, `od://skills/<id>/SKILL.md`, `od://focus/active`. 프로젝트를 생략하면 최근 약 5분 안에 화면에서 본 활성 프로젝트를 쓴다. 외부 에이전트는 `start_run`으로 일을 맡기고 데몬이 (A)로 자기 에이전트를 띄운다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `od mcp`는 상태가 없고 모든 호출을 데몬 HTTP로 넘긴다. 기본 유휴 종료 30분(`DEFAULT_MCP_STDIO_IDLE_EXIT_MS`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 레포 `.claude-plugin/marketplace.json` → `plugins/open-design/.mcp.json`은 `od mcp --daemon-url http://127.0.0.1:7456`(포트 고정). (추정) 동적 포트를 쓰는 데스크톱 앱과는 맞지 않을 수 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- macOS에서 `od`가 `/usr/bin/od`(8진수 덤프)와 겹친다. README는 DMG 사용자에게 Settings → MCP server의 절대 경로 스니펫을 쓰라고 한다. 호스팅 `curl -fsSL https://open-design.ai/install.sh | sh -s <agent>`는 README에 따르면 `od mcp install` 래퍼. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (추정) 리소스 `od://skills/<id>/SKILL.md`는 SEP-2640(Skills over MCP) 이전의 비표준 스킬 리소스 예다. 표준으로 옮기려면 `skill://<skill-path>/<file-path>` 주소와 `skills/list`(manifest)가 필요하고, 주소 규칙과 메서드를 더하는 기계적인 일로 보인다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Local storage

- 데몬은 `OD_DATA_DIR`을 `RUNTIME_DATA_DIR`로 한 번 풀고 모든 데이터를 그 아래에 둔다. 소스 실행 기본값은 레포 안 `.od/`(`daemon-paths.ts`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 데스크톱 앱: `<Electron userData>/namespaces/<namespace>/data`(`apps/packaged/src/paths.ts`). (추정) 제품 이름 "Open Design", 기본 namespace `default`라 macOS에서 `~/Library/Application Support/Open Design/namespaces/default/data`; 채널마다 앱 폴더 이름이 다를 수 있다. 같은 namespace 아래 `cache/`, `logs/`, `runtime/`, `updates/`, `user-data/`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 데이터 폴더 안: `app.sqlite`(테이블 20개: `projects`, `conversations`, `messages`, `preview_comments`, `templates`, `routines` 등), `projects/<id>/`(에이전트 cwd), `artifacts/`, `critique-artifacts/`, `runs/<run id>`, `skills/`, `design-systems/`, `design-templates/`, `brands/`, `library/`, `memory/`, `od-plugin-lock.json`, `plugin-asset-cache/`, `app-config.json`, `media-config.json`, `mcp-tokens.json`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 폴더 가져오기(`POST /api/import/folder`) 프로젝트는 사용자 폴더(`metadata.baseDir`)를 그대로 작업 위치로 쓴다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 웹 화면 설정은 브라우저 localStorage `open-design:config`. 저장 전 `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `CODEX_API_KEY`, `OPENAI_API_KEY`를 에이전트 env에서 지운다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 데이터 폴더 밖: `od mcp install claude`를 실행하면 Claude Code 사용자 범위 MCP 설정에 항목이 생긴다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Security and privacy

- `docs/agent-adapters.md` 10절: Claude `--permission-mode bypassPermissions`, Cursor `--force`, Copilot `--allow-all-tools`, Qoder·Trae `--yolo`, Devin `--permission-mode dangerous`, Codex는 `workspace-write`. "프로젝트 cwd는 실행 위치일 뿐 샌드박스가 아니며 신뢰하는 에이전트 실행으로 다루라." [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 텔레메트리: `PRIVACY.md`에 따르면 텔레메트리 주소가 있는 빌드에서 제품 분석·품질 트레이스는 기본 켜짐(첫 실행 배너 Share/Don't share), 안전·안정성 텔레메트리는 항상 켜짐, 포크·개발 빌드는 둘 다 안 보냄. `app-config.ts`의 새 설치 기본값은 `telemetry: { metrics: true, content: true }`이고 주석은 공개 배너 전 이벤트를 놓치지 않기 위해서라고 설명한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- content 채널(문서): 프롬프트, 응답, 도구 입출력, 프롬프트 맥락을 잘라내고 걸러 텔레메트리 릴레이를 거쳐 Langfuse로. 제품 이벤트·마스킹된 세션 리플레이는 PostHog. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `media-config.json`은 `providers.*.apiKey`를 JSON 평문으로 쓰고 권한을 지정하지 않는다. `mcp-tokens.json`은 `chmod 0600`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 미디어 키가 없으면 데몬이 `~/.codex/auth.json`의 `OPENAI_API_KEY`와 `~/.hermes/auth.json`의 xAI OAuth 토큰을 빌려 쓴다(sandbox 모드 제외, `media/config.ts`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 데몬은 기본으로 loopback에 묶이고, BYOK 프록시는 내부 IP를 막는다(`OD_ALLOWED_INTERNAL_HOSTS`로 예외). LAN 노출은 `OD_BIND_HOST` + `OD_ALLOWED_ORIGINS`가 필요하다(README). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `PRIVACY.md`의 "OpenDesign AMR" 절은 같은 팀의 모델 서비스와 정보를 공유할 수 있다고 적는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- CONFLICT(README 대 코드): README는 MCP 보안 모델을 "Read-only by default"라 하고, 커밋 829d4c6의 `mcp.ts`는 `write_file`, `delete_file`, `delete_project`(`confirm: true` 필요), `create_project`, `start_run` 등 쓰기 도구 10개를 조건 없이 `tools/list`에 낸다. 도구 정의 위 주석 "Every tool here is a read …"는 예전 내용으로 보인다(추정). 코드로만 확인했다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Limits and gotchas

- 프롬프트 경로 두 개(기존/OD Next)가 손으로 맞춘 사본이라 이미 어긋나 있다고 `docs/prompt-composition.md`가 표로 인정한다(#7568 → #7651 사례). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 수가 문서마다 다르다: 디자인 시스템 README 151, 트리 152, Claude 플러그인 설명 150. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 한국어: MCP `collect_brief` locale은 en, zh-CN, zh-TW, ja(그 밖은 영어). `craft/typography.md` CJK 규칙(제목 line-height 1.3~1.4, 음수 자간 금지)은 중국어 예시 중심. `word-break: keep-all`은 OD Next 프로토타입 `layout.css`의 `.od-keep`(짧은 CJK 라벨)에만 있다. 카탈로그 설명은 `ko` 번역이 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- `AGENTS.md`의 "Daemon data directory contract"가 문서에 구체적 데이터 경로를 쓰지 못하게 해서, 저장 위치는 코드로만 확인된다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 레포 공식 흐름 스크린샷(`docs/screenshots/01~08`)은 2026-04-28 초기 UI다. 지금은 방향 선택 폼을 기본으로 묻지 않고, 할 일 카드는 실행 기록 안에만 있다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Compared with tested tools

- 'AI 티' 정의: 보라-파랑 그라데이션·이모지 아이콘은 [[impeccable]]·[[hallmark]]·Open Design 모두, 왼쪽 색 막대 카드는 Impeccable(`side-tab`)과 Open Design(`left-accent-card`), 지어낸 지표는 Hallmark(게이트 46a)와 Open Design(`invented-metric`)이 잡는다. 같은 페이지에 나란히 돌린 적은 없다. [[ai-slop]] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 끼어드는 위치: Impeccable은 있는 페이지 검사, Hallmark는 새 페이지 짓기, Open Design은 자기가 띄운 에이전트의 생성 루프 안에서 린트 결과를 에이전트에게 되돌린다(차단 안 함). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- Inter: Impeccable은 `overused-font`로 잡는데 Open Design 기본 시스템은 제목·본문 모두 Inter다. Open Design `sans-display`는 시드가 세리프를 묶었을 때만 잡는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- DESIGN.md 모양: Impeccable은 앞머리 값을 허용 목록으로, Hallmark는 루트 `design.md`가 있으면 그 시스템을 따름, Open Design은 글(DESIGN.md)과 값(tokens.css 56개 변수)을 나눈다. [[design-systems]] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[astryx]]는 실제 React 컴포넌트 174개와 `doctor`로 제품 코드를, Open Design은 글·토큰·견본 HTML로 HTML 프로토타입을 만든다. MCP도 Astryx는 컴포넌트 문서, Open Design은 프로젝트 파일과 `start_run`. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[diagram-design]]처럼 토큰 값을 결과물에 구워 넣는다(diagram-design은 hex 인라인, Open Design은 `:root` 블록 복사). [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Use cases

- (아이디어) to-be 디자인 규칙을 `manifest.json` + `DESIGN.md` + `tokens.css` + `USAGE.md`로 적어 에이전트가 그 토큰으로만 시안을 만들게 하기. `TOKEN_SCHEMA` 56개를 사내 토큰의 빠진 칸 점검표로 쓰기. [[legacy-modernization]] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어) 시안은 Open Design, 구현은 작업 레포의 Claude Code가 MCP `get_artifact`로 시안을 받아 사내 컴포넌트로 옮기기. MCP 권한은 읽기 위주로 묶기. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어) `lint-artifact.ts`(16), Impeccable 탐지기(62), Hallmark `sloplint`(105)를 같은 HTML에 돌려 'AI 티' 정의 비교. `lint-artifact.ts`를 데몬 밖에서 부르는 법부터 찾아야 한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어) `craft/korean.md`(keep-all, 한글 글꼴 토큰, 한영 혼용 자간)를 더해 모든 템플릿에 붙이기. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Related

- [[design-systems]] — DESIGN.md·토큰으로 에이전트에게 디자인 규칙을 주는 다른 사례들.
- [[ai-slop]] — Impeccable·Hallmark의 'AI 티' 정의. Open Design `lint-artifact` 16개와 겹치는 곳.
- [[impeccable]] — 있는 페이지 검사, DESIGN.md 앞머리 허용 목록.
- [[hallmark]] — 새 페이지 짓기, Floor·sloplint, `tokens.css` scaffold.
- [[astryx]] — 컴포넌트 기반 디자인 시스템 + CLI·MCP.
- [[diagram-design]] — 역할 토큰 표로 브랜드 입히기.
- [[claude-code]] — `claude -p` stream-json 실행, `claude mcp add --scope user`.
- [[mcp]] — stdio MCP 서버, 도구 annotations(`readOnlyHint`, `destructiveHint`).
- [[agent-skills]] — SKILL.md + `od:` 확장, `.od-skills/` 복사.
- [[codex]] — Codex 런타임(`workspace-write`), `~/.codex/auth.json` 키 차용.
- [[legacy-modernization]] — to-be 시안과 토큰 정리.
- [[pi-coding-agent]] — `od mcp install pi`는 형식을 확인하지 못해 스니펫만 출력.
- [[agent-orchestration]] — 외부 에이전트가 MCP `start_run`으로 일을 맡기는 구조.
- [[cautions]] 5·13번(승인 우회 실행, 동의 전 내용 텔레메트리), [[cautions-medium]] 59·89·111번(MCP 쓰기 도구, 키 차용·평문 키, 사용자 범위 MCP 등록·원격 설치 스크립트). 모두 코드·문서로만 확인.
- [[skills-over-mcp]] — `od://skills`를 표준 `skill://`·`skills/list`로 옮기는 길(추정).
- [[hyperframes]] — MP4 내보내기에 쓰는 렌더러. 2026-12-11에 직접 실행해 같은 설정 2회 렌더의 md5가 같았고, HTML 컴포지션을 프레임마다 seek해 찍는 구조를 코드로 확인했다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
