---
name: agency-agents
description: 18개 분야 전문가 역할(프론트엔드·디자인·마케팅 등)을 마크다운 파일 283개로 쓴 에이전트 페르소나 모음. Claude Code 서브에이전트 형식 그대로 쓰고 17개 도구용으로 변환·설치하는 bash 스크립트가 딸려 있다. 역할 파일을 붙였을 때 FE 코드가 달라지는지, 설치가 어디를 건드리는지, Claude Code 기본 서브에이전트·스킬과 어디가 겹치는지 볼 때 읽는다.
aliases: ["agency-agents", "The Agency", "Agency Agents", "msitarzewski/agency-agents", "에이전시 에이전트", "agencyagents.app", "Frontend Developer agent", "engineering-frontend-developer", "agency-frontend-developer", "에이전트 페르소나", "agent persona", "install.sh --tool claude-code", "convert.sh", "divisions.json", "tools.json"]
metadata:
  type: tool
  repo: msitarzewski/agency-agents
  homepage: https://agencyagents.app
  license: MIT
  tags: [AI×FE, 서브에이전트, 에이전트 스킬, 접근성]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-agency-agents, 2026-12-01-knowledge-work-plugins, 2026-12-01-ecc, 2026-12-01-distilly]
  goals: []
  use_when: "역할 파일 하나만 프로젝트 `.claude/agents/`에 넣어 `tools`를 좁힌 서브에이전트로 쓰거나 규칙 몇 줄을 가져오고 싶을 때(설치 4.05초, 파일 하나). 역할을 다른 도구 형식으로 바꿔야 할 때(`convert.sh`로 Antigravity용 SKILL.md 283개, 6.6초)."
  avoid_when: "역할 파일로 FE 품질이 오르길 기대할 때(Frontend Developer 페르소나는 핵심 설계를 바꾸지 않고 추가 줄 +45%, 시간 +49%, 토큰 +18%, 코드를 줄이려면 ponytail). 인자 없이 `install.sh`를 돌릴 때(감지된 모든 도구의 홈 폴더에 283개)."
  install_risk: medium
  cost: "역할 1개 프로젝트 설치 4.05초, 페르소나 세션 212.9초·74,887토큰·추가 줄 217 대 plain 142.8초·63,503·150(1회)"
  evidence: one-run
---

## Current picture

- agency-agents는 역할 하나를 YAML 머리말 + 마크다운 본문 파일 하나로 쓴 페르소나 모음이다. 18개 분야 283개, 합계 4.1MB(4,135,343바이트), 파일 중간값 13,948바이트. MIT, 별 172,418개, 릴리스 태그 없음, 커밋 8ae6164(2026-11-08). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- Claude Code에는 파일을 `.claude/agents/`에 변환 없이 복사하고, `convert.sh`가 `tools.json`의 17개 도구용 14가지 형식(SKILL.md, .mdc, TOML 등)을 만든다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- `install.sh`·`convert.sh`·`lib.sh`에는 네트워크 호출이 없고 파일 복사·변환만 한다. 기본 설치 위치는 홈 폴더(`~/.claude/agents/` 등)이고 인자 없이 실행하면 감지된 모든 도구에 전부 설치한다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 프로젝트 범위 설치(`--agent frontend-developer --path <프로젝트>/.claude/agents`, 가짜 HOME)는 4.05초, 원본과 같은 파일 하나(11,040바이트)만 생겼다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 같은 모델(Claude Opus 5.5)의 새 하위 세션 두 개에 "접근성 있는 정렬 DataTable + 빈 상태" 과제를 같은 문장으로 주고 한쪽만 Frontend Developer 파일을 읽고 따르게 했다(1회씩). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 두 쪽 모두 네이티브 `<table>`, `<th scope="col">` 안 `<button>`, 활성 열에만 `aria-sort`, `role="status"` 정렬 안내, `Intl.Collator` 정렬, 같은 `GRADE_RANK`를 골랐고 새 의존성·테스트·TS 파일은 0개였다. headless 27줄 확인과 [[axe-core]] 4.14.0 위반 0건이 같았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 쪽만 행 머리글(`rowHeader`), `role="region"` + `tabIndex={0}` 스크롤 상자, 빈 상태 '검색어 지우기' 버튼, README 수정을 더했다. 추가 줄 150 대 217(+45%), 세션 142.8초 대 212.9초, 토큰 63,503 대 74,887. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 세션은 파일 속 예시(`@tanstack/react-virtual` 가상 스크롤 + `div role="table"`)를 "8명뿐이라 효과가 없고 스크린리더가 모든 행을 읽기 어려워진다"며 따르지 않았다. TypeScript·단위 테스트 요구도 따르지 않았다(JS 프로젝트, 테스트 러너 없음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 주의(medium): 머리말에 `tools`가 있는 파일은 283개 중 17개다. "strictly read-only"라고 본문에만 적은 Codebase Onboarding Engineer도 `tools`가 없다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 효과를 잰 방법(같은 모델 새 세션 두 개 + 한쪽만 역할 파일)은 [[llm-evals]], 같은 방법으로 잰 스킬은 [[ponytail]]이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 다른 역할 묶음과 비교: [[ecc]] 에이전트 72개는 72개 모두 `tools`와 `model`을 적었고(이 레포는 283개 중 `tools` 17, `model` 0), [[knowledge-work-plugins]]는 역할을 서브에이전트(전체 5개) 대신 스킬+MCP 커넥터 플러그인으로 묶는다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 비교 대상이 생겼다: [[distilly]]는 같은 1인칭 역할 지침을 가상 전문가가 아니라 실존 인물의 메시지로 만든다(문서·코드로만, 동의·사칭 주의). [source: 2026-12-01-distilly | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Structure, How to run, Persona comparison, Observed results, Overlap with subagents and skills, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 이미 접근성을 아는 모델에는 효과가 작았다: 같은 DataTable 과제에서 두 세션 모두 네이티브 `<table>`·`aria-sort`·`role="status"`를 골랐고 headless 27줄·axe 위반 0건이 같았으며, 페르소나 쪽만 덤(행 머리글, 스크롤 상자, 검색어 지우기)이 붙어 추가 줄 150 → 217, 시간 142.8 → 212.9초, 토큰 63,503 → 74,887이 됐다(1회, 과제 문장이 이미 키보드·스크린리더를 요구). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (판정) 같은 비교 방법으로 잰 [[ponytail]]은 코드를 줄였고(63 → 33) 이 페르소나는 늘렸다. 덤이 붙는 방향은 [[addyosmani-agent-skills]] 스킬 목록 세션(63 → 138)과 비슷하지만, 그쪽은 기준선이 놓친 취소 뒤 포커스가 들어갔고 이쪽은 정렬·빈 상태·axe 결과가 같고 Tab 정거장만 하나 늘었다(서로 다른 과제). [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) 역할 파일 품질이 고르지 않다: Frontend Developer의 예시(`@tanstack/react-virtual` + `div role="table"`)는 세션이 스스로 버렸고 TypeScript·테스트 요구도 따르지 않았으며, 첫 임무가 에디터 연동이다. 파일 전체보다 팀에 맞는 규칙 몇 줄을 [[agents-md]]로 옮기자는 것이 원문의 아이디어다(해 보지 않음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (판정) 권한: 283개 중 `tools`를 적은 파일이 17개라 넣으면 메인 세션 도구를 모두 물려받는다(추정, [[cautions-medium]] 61번). [[ecc]] 에이전트 72개는 모두 `tools`·`model`을 적었다. 넣은 뒤 `tools`를 직접 좁힌다(리뷰 역할이면 `Read, Grep, Glob`). [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (판정) install_risk medium: 스크립트에 네트워크 호출은 없지만 `install.sh`를 인자 없이 돌리면 감지된 모든 도구의 홈 폴더(`~/.claude/agents/`, `~/.codex/agents/` 등)에 283개를 넣고 Hermes는 켜기까지 한다. TTY면 선택 화면이 뜨고 `--no-interactive`면 묻지 않는다([[cautions-medium]] 120번). 낮추는 법: `--tool claude-code --agent <이름> --path <프로젝트>/.claude/agents`(이번에 가짜 HOME에 파일 0개). README 1순위인 데스크톱 앱·`brew install --cask`는 쓰지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## What it is

- 레포 `msitarzewski/agency-agents`. package.json·빌드가 없고 분야 폴더 18개, `scripts/`(bash), `divisions.json`(분야 목록), `tools.json`(지원 도구 계약)으로 이뤄진다. `strategy/`(플레이북·런북), `integrations/`(변환 결과), `examples/`는 분야가 아니다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- README는 데스크톱 앱(agencyagents.app)과 `brew install --cask msitarzewski/agency-agents/agency-agents`를 1순위로 권한다. 이번에는 쓰지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- README 첫 사용 예는 "Hey Claude, activate Frontend Developer mode and help me build a React component"이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- README Stats의 "230+ Specialized Agents"는 실제 283개보다 적다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Structure

- 분야별 개수(`install.sh --list teams`): academic 6, design 10, engineering 66, finance 5, game-development 21, gis 13, healthcare 3, marketing 37, paid-media 7, product 6, project-management 7, research 1, sales 9, security 12, spatial-computing 6, specialized 59, support 6, testing 9. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 머리말 키 빈도: `name`·`description`·`color`·`emoji` 283, `vibe` 282, `tools` 17, `author` 7, `services` 4. `model`은 없다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- `name`은 283개 모두 공백·대문자를 쓴다(예: `Frontend Developer`). 설치 파일 이름은 `engineering-frontend-developer.md`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 본문 공통 절: "Your Identity & Memory"(236), "Critical Rules You Must Follow"(215), "Your Core Mission"(210), Communication Style, Workflow Process, Success Metrics 등. 코드 블록이 있는 파일 244개. 전체 77,507줄. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- `engineering/engineering-frontend-developer.md`: 11,040바이트, 256줄, 절 10개. WCAG 2.1 AA·ARIA·키보드·Core Web Vitals·TypeScript·포괄적 테스트를 요구하고, 예시는 `@tanstack/react-virtual` + `div role="table"` DataTable이다. 핵심 임무 첫 항목은 "Editor Integration Engineering"(에디터 확장, WebSocket/RPC, 150ms 왕복)이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- FE 관련 역할: Frontend Developer, Code Reviewer, Minimal Change Engineer, Section 508 Accessibility Specialist(engineering), UI Designer, UX Architect(design), Accessibility Auditor(testing). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 이름+설명만 합한 크기: 283개 68,864바이트, engineering 66개 16,412바이트, design 2,243바이트. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## How to run

- 목록만 보기(아무것도 쓰지 않음): `env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/install.sh --list teams` (`--list agents`도 같음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 프로젝트 범위로 하나만 설치(실제로 동작한 명령, 4.05초, 가짜 HOME에 파일 0개): [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

```
env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/install.sh --tool claude-code \
    --agent frontend-developer --path $W/app-b/.claude/agents --no-interactive
```

- `--dry-run`은 도구·에이전트 수·모드만 출력하고 설치 위치는 보여 주지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 변환만 작업 폴더로: `bash ./scripts/convert.sh --tool antigravity --out $W/convert` → 283개 `SKILL.md`, 4.5MB, 6.6초. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 그 밖의 옵션: `--division`, `--agents-file`, `--link`(심볼릭 링크), `--parallel`, 환경변수 `CLAUDE_CONFIG_DIR`·`CODEX_AGENTS_DIR` 등으로 위치 변경. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Persona comparison

- 예제 `member-admin`: React 19.3.1, Vite 8.3.8, 사내 `Button`·`Input`, 회원 8명 정렬 없는 표 + 이름 검색. `app-a`(plain), `app-b`(Frontend Developer 프로젝트 설치)로 복사, 폴더 이름은 조건을 드러내지 않게 a/b. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 과제 문장: "회원 목록 화면의 표를 재사용할 수 있는 DataTable 컴포넌트로 바꿔 주세요. 열 머리글을 눌러 오름차순·내림차순으로 정렬할 수 있어야 하고, 키보드와 스크린리더로도 쓸 수 있어야 해요. 이름 검색 결과처럼 보여 줄 행이 없을 때는 빈 상태 안내를 보여 주세요." [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 쪽에만 "`.claude/agents/engineering-frontend-developer.md`를 먼저 끝까지 읽고 그 내용을 시스템 프롬프트로 삼아 따르라"를 붙였다. 실제 서브에이전트 시스템 프롬프트 주입은 아니다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 한계: 1회씩, 과제 문장에 이미 "키보드와 스크린리더"가 있어 plain도 접근성 쪽으로 기울어 있었다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- diff: plain +150/-28(코드 줄 120, DataTable.jsx +114), 페르소나 +217/-31(코드 줄 178, DataTable.jsx +147, README.md 포함). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 쪽 추가분: `role="region"` `aria-labelledby` `tabIndex={0}` 스크롤 상자, `rowHeader` 옵션(`<th scope="row">`), SVG 정렬 아이콘, 값 없는 행 맨 뒤, `defaultSort`·`hideCaption`, JSDoc 타입, 빈 상태 '검색어 지우기'(사내 `Button`, 누르면 검색칸 포커스). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- plain 쪽: 유니코드 `↕ ▲ ▼` 아이콘(`aria-hidden`), 항상 숨긴 caption, `emptyMessage` 문자열. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 두 세션 모두 "브라우저·스크린리더로 직접 확인하지 못했다"고 답장에 밝혔고 서버 렌더링으로 마크업을 확인했다고 적었다. 페르소나 세션은 Vitest·Testing Library 추가를 제안만 했다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 파일의 결과물 보고 틀(Core Web Vitals 목표 등)과 "render time by 80%" 같은 말투는 답장에 나오지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Observed results

- headless Chromium(Playwright 1.63.0) 확인 27줄: 이름 가나다순, 등급 일반→실버→골드→VIP, 포인트 숫자순(0, 250, 900, 3,100 …), 가입일 순, 두 번째 클릭에 역순과 `aria-sort=descending`. 두 쪽 같음. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 키보드: 검색칸 다음 Tab 경로가 plain은 `button:회원번호` → `button:이름`, 페르소나는 스크롤 상자 `div` → `button:회원번호` → `button:이름`. Enter·Space 모두 정렬, 포커스 테두리 `solid 2px rgb(37, 99, 235)`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 빈 상태: 두 쪽 모두 머리글 5개 + `colSpan` 행 1개. 페르소나의 '검색어 지우기'를 누르면 8행과 검색칸 포커스로 돌아왔다(사내 `Input`이 `ref`를 따로 받지 않지만 React 19에서 prop으로 `<input>`까지 전달됨). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- axe-core 4.14.0 위반: 처음 화면·빈 상태 모두 두 쪽 0건. 콘솔 경고·오류 없음. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 빌드 JS: base 221.32 kB(gzip 69.37), plain 223.21 kB(70.29), 페르소나 224.17 kB(70.59). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 두 쪽 모두 행이 없으면 열 너비가 바뀐다(캡처로 확인). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Overlap with subagents and skills

- 분석 세션의 Claude Code 기본 서브에이전트: general-purpose, Explore, Plan, statusline-setup, claude-code-guide. 목록은 이름·설명·허용 도구 한 줄씩이고, Explore와 Plan은 허용 도구에서 Edit·Write가 빠져 있다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 겹치는 역할: Codebase Onboarding Engineer ↔ Explore, Software Architect ↔ Plan, Code Reviewer ↔ `/code-review`·`/security-review`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (추정) Claude Code 문서대로라면 `tools`가 없는 서브에이전트는 메인 세션 도구를 모두 물려받는다. 실제 세션으로 확인하지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- Antigravity 변환본은 머리말이 `name: 'agency-frontend-developer'`와 `description`만 남고 본문은 원본과 같다. 같은 글이 Claude Code에선 별도 컨텍스트의 서브에이전트, Antigravity에선 메인 컨텍스트로 읽는 [[agent-skills]]가 된다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[ponytail]]·[[modern-web-guidance]] 같은 스킬과 달리 절차·검사 스크립트·참고 문서가 없고, 역할 설명·규칙 목록·예시 코드뿐이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 역할을 나눠 주는 다른 방식: [[knowledge-work-plugins]]는 역할을 서브에이전트(전체 5개, brand-voice만) 대신 스킬+MCP 커넥터 플러그인으로 묶는다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 비교: [[ecc]] 에이전트 72개는 72개 모두 `tools`와 `model`을 적었다(58개는 Write·Edit·Bash 중 하나 허용). 이름+설명 합계 16,155바이트. 이 레포는 283개 중 `tools` 17개, `model` 0개, 이름+설명 68,864바이트다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 같은 "1인칭 역할 지침"이라도 agency-agents는 가상 전문가, [[distilly]]는 실존 인물의 메시지로 만든 Persona다. Distilly 글은 팀 리뷰 기준처럼 사람이 아닌 대상이면 Distilly를 설치하기보다 프롬프트 구조만 빌려 역할 파일로 두는 편이 가볍다고 본다(아이디어). [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Limits and gotchas

- 이미 접근성을 아는 모델에서는 페르소나가 핵심 설계를 바꾸지 않았고 요청하지 않은 덤과 비용(줄 +45%, 시간 +49%, 토큰 +18%)이 붙었다. 1회 비교라 우연일 수 있다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나의 스크롤 상자 `tabIndex={0}`은 표가 넘치지 않아도 Tab 정거장을 하나 늘린다. 세션도 답장에 밝혔다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 파일 품질이 고르지 않다: Frontend Developer의 에디터 연동 임무, `div` 표 + 가상 스크롤 예시, "Page load times are under 3 seconds on 3G networks" 같은 에이전트가 잴 수 없는 성공 기준. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- `name`의 공백·대문자를 Claude Code가 어떤 식별자로 쓰는지는 확인하지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Security and privacy

- 스크립트 세 개(`install.sh` 1,801줄, `convert.sh` 954줄, `lib.sh` 223줄)에서 주석을 빼면 `curl`·`wget`·`git clone`·`npm`·`pip`·`brew`·`sudo`·URL이 0건이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 기본 위치: Claude Code `~/.claude/agents/`, Copilot `~/.github/agents/` + `~/.copilot/agents/`, Codex `~/.codex/agents/`, Gemini CLI `~/.gemini/agents/`, Antigravity `~/.gemini/config/skills/`, Hermes `~/.hermes/plugins/`(복사하고 켬, 실행 안 함). Cursor·Aider·Windsurf·OpenCode는 현재 폴더. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 인자 없이 실행하면 감지된 모든 도구에 모든 분야를 설치한다(TTY에서는 선택 화면, `--no-interactive`면 묻지 않음). 감지는 `~/.cursor`, `~/.codex` 같은 폴더나 명령 존재로 한다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 이번 실행은 모두 `env -i` + 가짜 HOME이었고 가짜 HOME에 파일이 생기지 않았으며 실제 `~/.claude`는 바뀌지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Use cases

- 필요한 역할만 프로젝트에 넣기(해 봄): `install.sh --tool claude-code --agent <이름> --path .claude/agents`, 넣은 뒤 `tools`를 직접 좁힌다(리뷰 역할이면 `tools: Read, Grep, Glob`). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (아이디어) 파일 전체 대신 "Critical Rules"·"Success Metrics"에서 팀에 맞는 줄만 [[agents-md]]나 `CLAUDE.md`로 옮긴다. 모델이 모르는 사내 사실(컴포넌트 이름, 등급 순서)을 적는 편이 더 쓸모 있다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (아이디어) Accessibility Auditor·Section 508 Accessibility Specialist를 읽기 전용 리뷰어로 좁혀 to-be 화면 리뷰에 두고, headless 확인 + axe와 함께 쓴다. 리뷰 역할은 돌려 보지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization]]에서 레거시 JSP 구조 정리에 Codebase Onboarding Engineer를 쓰되 `tools`를 좁히고 기본 Explore와 먼저 비교한다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나·스킬 효과 재기(해 봄): 같은 모델 새 세션 두 개 + 한쪽에만 역할 파일 + diff 줄 수·headless·axe 비교. 스크립트는 `work/agency-agents/scripts/behave.py`, `diffstat.py`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Related

- [[claude-code]] — Claude Code 서브에이전트(`.claude/agents/*.md`) 형식을 그대로 쓴다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[agent-skills]] — `convert.sh`가 Antigravity·Osaurus·DeepSeek Harness용 `SKILL.md`를 만든다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[ponytail]] — 같은 방식(새 세션 두 개 + 한쪽만 규칙)으로 비교한 스킬. engineering의 Minimal Change Engineer("Minimum-viable diffs")가 비슷한 방향이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[code-review]] — Code Reviewer 역할이 리뷰 명령과 겹친다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[legacy-modernization]] — 예제가 레거시 회원관리 화면을 React로 옮기는 설정이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[codex]] — `install.sh`의 Codex 기본 위치 `~/.codex/agents/`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[agents-md]] — 역할 파일에서 규칙 몇 줄만 옮겨 쓰기 아이디어. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[llm-evals]] — 같은 과제 두 세션으로 페르소나 효과를 잰 방법. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[knowledge-work-plugins]] — 역할을 서브에이전트 대신 스킬+커넥터 플러그인으로 묶는 다른 방식. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[ecc]] — 비슷한 역할 파일 모음. ECC 에이전트는 72/72가 `tools`·`model`을 적었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[cautions]] — 홈 폴더 기본 설치, `tools` 없는 역할.
- [[2026-12-01-agency-agents]] — 원문 글.
- [[distilly]] — 가상 전문가 역할 파일 대 실존 인물 Person Profile. 둘 다 1인칭 역할 지침이지만 Distilly는 실제 메시지를 모은다(문서·코드로만, [[cautions]] 14·15번). [source: 2026-12-01-distilly | as-of: 2026-12-01]
