---
name: knowledge-work-plugins
description: Anthropic이 Claude Cowork·Claude Code용으로 공개한 역할별 플러그인 모음(영업, 지원, PM, 법무, 재무, engineering, design 등). 플러그인 하나가 스킬·슬래시 명령·MCP 커넥터 설정을 마크다운과 JSON으로 묶는다. Claude 플러그인 형식(plugin.json, skills/, .mcp.json, CONNECTORS.md, marketplace.json)의 실제 쓰임, `claude plugin validate`·`details`로 설치 없이 재는 법, 커넥터 없이 도는 스킬(code-review, accessibility-review)의 결과, 팀 스킬을 같은 틀로 묶는 법을 볼 때 읽는다.
aliases: ["knowledge-work-plugins", "anthropics/knowledge-work-plugins", "Knowledge Work Plugins", "지식 노동 플러그인", "Cowork plugins", "Cowork 플러그인", "CONNECTORS.md", "~~ placeholder", "cowork-plugin-management", "create-cowork-plugin", "cowork-plugin-customizer", "engineering plugin", "design plugin", "/engineering:code-review", "/design:accessibility-review"]
metadata:
  type: agent-skill
  repo: anthropics/knowledge-work-plugins
  homepage: https://claude.com/plugins
  license: Apache-2.0
  tags: [AI×FE, 플러그인, 에이전트 스킬, MCP, 접근성, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-knowledge-work-plugins]
  goals: [code-review, fe-qa, skill-authoring]
  use_when: "커넥터 없이 PR diff 리뷰나 정적 HTML 접근성 감사를 스킬로 돌리고 싶을 때(code-review가 심은 문제 8/8, accessibility-review가 axe-core 위반 4종에 axe가 못 잡은 키보드·색 문제를 더 찾음, 각 1회). 팀 스킬을 플러그인 하나로 묶을 틀이 필요할 때(같은 틀의 예제 FE 팀 플러그인이 validate 통과, Always-on ~93토큰)."
  avoid_when: "FE 팀 기준으로 손보지 않고 그대로 쓸 때(code-review에 접근성 축이 없고 accessibility-review 표에 AAA인 2.5.5가 AA로 섞임). 역할 플러그인(sales 원격 MCP 23개, small-business 35개)을 커넥터 권한을 정하지 않고 켜거나 여러 개를 한꺼번에 켤 때(small-business Always-on ~8,847토큰)."
  install_risk: medium
  cost: "code-review 162.9초·63,025토큰, accessibility-review 212.6초·69,672토큰(각 1회, 하위 세션 흉내), Always-on engineering ~695·design ~495토큰, validate 한 번 0.09~0.18초"
  evidence: one-run
---

## Current picture

- 역할별 플러그인 모음이다. 플러그인 하나가 스킬, 슬래시 명령, MCP 커넥터 설정을 마크다운·JSON 파일로 묶는다. 코드·빌드가 없고(일부 스킬에 파이썬 스크립트 26개), Apache-2.0, 별 37,452개, 릴리스 없음, 커밋 0f94653(2026-11-30). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- README 표는 11개를 말하지만 레포 안 플러그인은 22개(스킬 225, commands 15, MCP 서버 186, 서브에이전트 5, 훅 0)이고, `marketplace.json`에는 외부 레포를 SHA로 고정한 101개를 더해 123개가 있다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 부분 실행(partly-tried): 커넥터는 외부 계정·OAuth가 필요해 연결하지 않았고, 설치(`claude plugin install`)와 Cowork 앱은 쓰지 않았다. 구조 스캔, `claude plugin validate`·`details`(가짜 HOME), 스킬 두 개를 합성 입력으로 따라 하기, [[axe-core]]·headless 확인, 예제 팀 플러그인 검증만 했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `claude plugin validate`로 마켓플레이스와 22개 모두 통과(경고 3: 마켓플레이스 description 없음, slack의 루트 `CLAUDE.md` 미로드, brand-voice 버전 불일치). 한 번에 0.09~0.18초. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `claude --plugin-dir <폴더> plugin details <이름>`으로 설치 없이 잰 세션마다 늘 드는(Always-on) 토큰: ~133(apollo)~~8,847(small-business). engineering ~695, design ~495, sales ~3,286. MCP 도구 스키마는 빠진 추정치다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- engineering의 code-review를 커넥터 없이 새 하위 세션(Claude Opus 5.5)에 따르게 하니 합성 React diff(67줄)에 심은 문제 8개를 모두 찾았다(Critical 5, Suggestions 12, Request Changes). 접근성 항목은 리뷰 축에 없어 Maintainability로 분류됐다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- design의 accessibility-review는 같은 화면의 정적 HTML에서 13건(Critical 2, Major 5, Minor 6)을 냈고 axe-core 4.14.0이 찾은 위반 4종을 모두 포함했다. axe가 못 잡은 `div` 행 키보드, placeholder만 있는 입력칸, 색으로만 구분, `outline: none`, 테두리 대비를 더 찾았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 주의(medium): sales의 `.mcp.json`에 원격 서버 23개, small-business 35개. 문서에 따르면 영업 스킬은 메일 발송·CRM 수정·채팅 게시·회의 예약을 하고 권한은 각 커넥터의 allow·ask·block 설정에 맡긴다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 같은 틀로 만든 예제 FE 팀 플러그인(스킬 2, stdio MCP 1)은 `validate`를 통과했고 Always-on ~93 토큰이었다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Structure, Marketplace operations, How to run, Observed results, FE team plugin, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 커넥터 없이도 코드 리뷰 스킬로 쓸 만하다: engineering code-review를 새 하위 세션에 따르게 하니 합성 React diff 67줄에 심은 문제 8개를 모두 찾았다(Critical 5, 162.9초, 63,025토큰, 1회, 플러그인 런타임이 아닌 흉내). 접근성 3건은 리뷰 축이 없어 Maintainability로 분류돼, FE 팀용이면 Accessibility 축과 사내 컴포넌트 규칙을 더해 쓴다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) 접근성 감사는 axe-core를 보완한다: design accessibility-review가 정적 HTML에서 13건을 냈고 axe-core 4.14.0 위반 4종을 모두 포함하며 axe가 못 잡은 `div` 행 키보드, placeholder만 있는 입력칸, 색으로만 구분, `outline: none`을 더 찾았고 추론한 포커스·리플로는 headless로 맞았다(1회). 스킬 표의 `2.5.5`(AAA)를 AA로 둔 오류는 고쳐 쓴다. 같은 실험대에서 다른 감사 도구와 비교한 적은 없다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) 플러그인을 만들 때 기준 예로 맞다: plugin.json + `skills/` + `.mcp.json` + `CONNECTORS.md` 틀, `argument-hint`(사람이 부름)와 `user-invocable: false`(배경 지식)의 구분, `~~category` 자리표시자를 따른 예제 FE 팀 플러그인이 `claude plugin validate`를 통과했다(Always-on ~93토큰). 예제 `.mcp.json`처럼 MCP 버전을 고정하고 `--headless --no-usage-statistics --no-performance-crux`를 붙이는 쪽이 다른 스킬의 권장 예로도 인용된다([[cautions-medium-2]] 140번, [[plugin-format]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) install_risk medium(기준 2): 역할 플러그인 하나가 원격 MCP 서버를 수십 개 등록하고(sales 23, small-business 35), 문서에 따르면 영업 스킬은 메일 발송·CRM 수정을 스스로 거절하지 않고 커넥터의 allow·ask·block에 맡긴다([[cautions-medium]] 62번). 커넥터는 사용자가 OAuth로 연결해야 동작하고, 사용자가 고른 플러그인 설치 자체는 등급에 넣지 않았다. 여러 플러그인을 켜면 쓰지 않는 스킬 설명이 매 세션 들어간다([[cautions-low]] 296번). 낮추는 법: 켜기 전에 `claude plugin validate`의 `Hosts:` 줄과 `claude --plugin-dir <폴더> plugin details <이름>`으로 재고, 필요한 플러그인만 켜고, 보내기·쓰기 도구는 ask로 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) 비용: 리뷰 한 번이 162.9~212.6초·63,025~69,672토큰이었고(각 1회), 세션마다 늘 드는 토큰은 engineering ~695·design ~495로 sales ~3,286·small-business ~8,847보다 작다. 2026-12-04 실험대의 리뷰 도구([[claude-plugins-official]] review-pr 등)와는 입력이 달라 비교하지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## What it is

- README: "Plugins that turn Claude into a specialist for your role, team, and company. Built for Claude Cowork, also compatible with Claude Code." 플러그인은 "skills, connectors, slash commands, and sub-agents"를 직무 하나에 맞춰 묶는다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- README: "Every component is file-based — markdown and JSON, no code, no infrastructure, no build steps." 예외로 bio-research(25)와 data(1)의 스킬이 `scripts/`에 파이썬 스크립트를 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 문서에 따르면(Claude 블로그 "Customize Cowork with plugins", 2026-01-30) 처음 11개(Productivity, Enterprise search, Plugin Create/Customize, Sales, Finance, Data, Legal, Marketing, Customer support, Product management, Biology research)를 공개했고 유료 사용자 리서치 프리뷰였으며, 플러그인은 "saved locally to your machine", 조직 공유와 private marketplace는 뒤에 온다고 했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 레포 생성 2026-01-23, 포크 4,171. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Structure

- 마켓플레이스: 루트 `.claude-plugin/marketplace.json`(68KB)에 `name` knowledge-work-plugins, `owner` Anthropic, `plugins[]` 123개. 항목 source는 문자열(레포 안 폴더) 22, `{"source": "url", url, sha}` 59, `{"source": "git-subdir", url, path, ref, sha}` 42. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 플러그인 폴더: `.claude-plugin/plugin.json`(필수), `skills/<이름>/SKILL.md`, `commands/*.md`(옛 형식), `agents/*.md`, `hooks/hooks.json`, `.mcp.json`, `CONNECTORS.md`, `README.md`, `LICENSE`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `plugin.json`: 22개 중 16개가 `name`, `version`, `description`, `author` 네 키만 쓴다. 나머지는 `keywords`, `homepage`, `license`, `repository`, `displayName`을 더한다. `create-cowork-plugin` 참고 문서상 필수는 `name`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `SKILL.md` 머리말(최상위 225개): `name`·`description` 225, `argument-hint` 74, `allowed-tools` 44(small-business), `user-invocable` 30(false 27, true 3), `triggers` 19(zoom-plugin), `compatibility` 4, `version` 2. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 스킬 두 종류: `argument-hint`가 있으면 사람이 부르는 작업(예: `/engineering:code-review "<PR URL, diff, or file path>"`), `user-invocable: false`면 Claude가 참고하는 배경 지식(예: data `sql-queries`, productivity `memory-management`). 호출 이름은 `플러그인:스킬`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `commands/`는 product-management(1), pdf-viewer(4), slack(5), common-room(2), brand-voice(3)에만 남았다(15개). `create-cowork-plugin`은 이를 "Legacy"라 부르고 새 플러그인은 `skills/*/SKILL.md`로 쓰라고 하며, Cowork UI가 둘을 하나의 "Skills"로 보여 준다고 적었다. `claude plugin details`도 commands를 Skills 수에 합친다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `.mcp.json`: 22개 합계 186개, `"type": "http"` 185 + stdio 1(pdf-viewer `npx -y @modelcontextprotocol/server-pdf --stdio`). `google calendar`, `gmail`(sales는 `google drive`도)은 `"url": ""`로, CONNECTORS.md는 Claude 커넥터 설정에서 연결하라고 하고 참고 문서는 서버 이름이 디렉터리 항목 이름과 같으면 URL 일치로 본다고 적었다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `oauth` 블록은 Slack 서버에만 있다(`clientId` 공개값, `callbackPort: 3118`). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `CONNECTORS.md`(17개 플러그인)와 `~~` 자리표시자: 스킬 본문은 `~~source control`, `~~project tracker`처럼 범주로 도구를 부르고, CONNECTORS.md가 범주 → 포함 서버 → 다른 선택지 표를 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- engineering·design 스킬 본문은 "STANDALONE (always works)"과 "SUPERCHARGED (when you connect your tools)"를 나누고 커넥터 동작을 "If Connectors Available" 절에 모은다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- README 표에 없는 Anthropic 플러그인 6개: engineering(스킬 10), human-resources(9), design(7), operations(9), small-business(44, v1.35.3), pdf-viewer(1 + commands 4). partner-built 5개: slack-by-salesforce, apollo, common-room, brand-voice(서브에이전트 5), zoom-plugin(30). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- engineering 스킬: architecture, code-review, debug, deploy-checklist, documentation, incident-response, standup, system-design, tech-debt, testing-strategy. design 스킬: accessibility-review, design-critique, design-handoff, design-system, research-synthesis, user-research, ux-copy. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Marketplace operations

- `bump-plugin-shas.yml`: 밤마다 외부 항목의 상류 HEAD가 고정 SHA보다 앞서면 새 SHA에서 `claude plugin validate`를 돌리고 플러그인마다 `bump/<slug>` PR을 연다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `scan-plugins.yml`: `scan`이 main의 필수 검사. Claude가 `.github/policy/prompt.md` 기준으로 플러그인 전체를 읽는 정책 검토다. 프롬프트는 "You are a security and privacy reviewer"로 시작하고 로드되지 않는 `.claude/`, `scripts/`까지 읽어 자격 증명 추출 코드를 보라고 한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `check-mcp-urls.yml`: 레포 안 플러그인의 MCP URL이 살아 있는지 매일 확인한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `close-external-prs.yml`: 쓰기 권한이 없는 사람의 PR을 모두 닫고 제출 양식(clau.de/plugin-directory-submission)을 안내한다. README의 "Fork the repo, make your changes, and submit a PR"과 다르다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## How to run

- 설치 없이 검사(실제로 동작함, 가짜 HOME): `claude plugin validate <레포 또는 플러그인 폴더>`, `claude --plugin-dir <폴더> plugin details <이름>`. `--plugin-dir`은 전역 옵션이라 `details` 뒤에 붙이면 `error: unknown option '--plugin-dir'`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 가짜 HOME 래퍼 `work/knowledge-work-plugins/scripts/cc.sh`: `env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 DISABLE_TELEMETRY=1 DISABLE_AUTOUPDATER=1 DISABLE_ERROR_REPORTING=1 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1 claude "$@"`. 가짜 HOME에 `.claude.json`(304B)과 백업 하나만 생겼다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- Claude Code 설치(README, 실행 안 함): `claude plugin marketplace add anthropics/knowledge-work-plugins` 후 `claude plugin install sales@knowledge-work-plugins`. 설치 뒤 `/sales:call-prep`, `/data:write-query` 같은 이름으로 부른다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate`의 조언(실행 안 함): Claude Code 2.1.275부터 `/plugin install bio-research --marketplace anthropics/knowledge-work-plugins`처럼 한 번에 설치한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- Cowork(문서): claude.com/plugins에서 설치. `create-cowork-plugin` 스킬은 대화로 설계한 플러그인을 zip한 `.plugin` 파일로 넘기고(`claude plugin validate`를 못 쓰면 같은 항목을 손으로 확인), `cowork-plugin-customizer`는 `mnt/.local-plugins`에서 플러그인을 찾아 `~~` 자리표시자를 바꾼다. 실행 안 함. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Observed results

- 스킬 따라 하기 방법: 같은 모델(Claude Opus 5.5)의 새 하위 세션에 `SKILL.md`, `CONNECTORS.md`, 입력 경로만 주고 "사용자가 `/engineering:code-review <경로>`를 입력했다, 커넥터 없음, 다른 파일 읽기 금지". 플러그인 런타임 주입이 아니라 세션이 파일을 읽고 따랐다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- code-review 입력: 합성 diff 67줄(`src/api/members.js` 14줄, `src/components/MemberSearch.jsx` 43줄). 심은 문제 8개: `dangerouslySetInnerHTML` XSS, N+1 `getGrade`, `useEffect` 경쟁 상태, `res.ok`·`.catch` 없음, `key={i}`, 클릭 `div` 행, placeholder만 있는 입력, 색으로만 등급. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- code-review 결과: 8개 모두 찾음. Critical Issues 5(🔴 Critical 1: XSS, 🟠 High 4: URL 미인코딩·경쟁 상태·N+1·에러 처리), Suggestions 12, Verdict Request Changes. 162.9초, 도구 4번, 토큰 63,025. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- code-review 해석 지점: `@$1`은 채워 주는 런타임이 없어 경로를 직접 읽음, 템플릿 심각도 예시가 `🔴 Critical` 하나라 `🟠 High`를 더함, 리뷰 축(Security, Performance, Correctness, Maintainability)에 접근성이 없어 접근성 3건을 Maintainability로 분류. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- accessibility-review 결과(정적 HTML, 사용자 설명 한 줄): 13건(Critical 2: `div` 행 2.1.1·4.1.2, Major 5, Minor 6). 212.6초, 도구 5번(python3 대비 계산 1), 토큰 69,672. Keyboard·Screen Reader 표는 "마크업 기반 예상치"로 표시. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- axe-core 4.14.0(headless Chromium, wcag2a/aa/21a/21aa + best-practice): 위반 4(color-contrast `#999` 2.84 3노드, landmark-one-main, page-has-heading-one, region), incomplete 1(기호만 있는 등급 점), label 규칙은 `non-empty-placeholder`로 통과. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 감사의 추론을 headless로 확인: Tab 경로 `INPUT` → `BODY`(행에 안 감), 포커스 뒤 `outlineStyle: none`·`boxShadow: none`, 입력칸 폭 378px, 320px 창에서 `scrollWidth=402`(감사 계산은 426px, 가로 스크롤 결론은 같음). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- accessibility-review 스킬 본문 오류: "WCAG 2.1 AA Quick Reference"에 `2.5.5 Touch target >= 44x44`를 넣었지만 WCAG 2.1에서 2.5.5는 AAA. 하위 세션이 짚고 Minor로 보고했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate` 디렉터리 점검(결과에 영향 없음): 22개 모두 `ICON_MISSING`, 20개 `PRIVACY_URL_MISSING`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## FE team plugin

- 예제 `work/knowledge-work-plugins/fe-team-marketplace/`: `.claude-plugin/marketplace.json`(plugins: fe-team → `./plugins/fe-team`) + `plugins/fe-team/`(plugin.json, `.mcp.json`, `skills/screen-compare/SKILL.md` + `references/checklist.md`, `skills/component-rules/SKILL.md`). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `screen-compare`: `argument-hint: "<as-is URL> <to-be URL> [screen name]"`, as-is/to-be를 같은 순서로 headless 비교하고 읽기 전용. `component-rules`: `user-invocable: false`, 사내 `Button`/`Input` 사용, 보이는 label, 행 클릭은 `<button>`/링크, 색만으로 구분 금지, `dangerouslySetInnerHTML` 금지. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `.mcp.json`: [[chrome-devtools-mcp]] stdio `npx -y chrome-devtools-mcp@1.14.0 --headless --isolated --no-usage-statistics --no-performance-crux`. 서버는 띄우지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate`: 마켓플레이스·플러그인 통과. 디렉터리 제출 기준 `README_MISSING`, `LICENSE_MISSING`(사내용이면 무관), `ICON_MISSING`, 그리고 "Hosts not declared: list what these parts reach under \"network.hosts\" in plugin.json". `details`: Always-on ~93(screen-compare ~60/~150, component-rules ~40/~80). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Limits and gotchas

- 문서가 뒤처짐: README는 11개, 모든 플러그인에 `commands/`, 포크 PR 기여를 말하지만 실제는 22개, `commands/`는 다섯 곳, 외부 PR은 자동으로 닫힌다. design README의 `/critique`, `/handoff`, `/accessibility`는 실제 스킬 이름 `design-critique`, `design-handoff`, `accessibility-review`와 다르다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- Always-on 토큰 편차가 크다: small-business ~8,847, sales ~3,286. 역할 플러그인 여러 개를 켜면 쓰지 않는 스킬 설명도 매 세션 들어간다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- code-review에 접근성 축이 없고, accessibility-review의 기준표에 AAA 항목이 AA로 섞여 있다. FE 팀용으로는 손봐야 한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 커넥터 연동(PR diff 자동 가져오기, Figma 값 읽기, 티켓 생성)은 외부 계정이 필요해 확인하지 못했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- slack-by-salesforce의 루트 `CLAUDE.md`는 `validate`에 따르면 "not loaded as project context"이고 스킬로 옮기라고 한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Security and privacy

- 원격 MCP 서버 수: sales 23, small-business 35, product-management 16, marketing 13. 대상은 Slack, HubSpot, Salesforce, GitHub(`api.githubcopilot.com/mcp/`), Datadog 등 외부 서비스다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- sales README: 스킬이 "update CRM records, create email drafts or send email, post to chat and book meetings"를 커넥터 권한 안에서 한다. 스킬 규칙은 사용자가 요청한 동작을 플러그인 스스로 거절하지 말고 권한은 커넥터의 allow·ask·block에 맡긴다. README는 예약 실행에서 보내기·쓰기 도구를 ask로 두라고 권한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate` 출력의 `Hosts:` 줄이 플러그인이 붙는 호스트를 보여 준다(engineering: `api.githubcopilot.com`, `mcp.asana.com`, `mcp.atlassian.com`, `mcp.datadoghq.com`, `mcp.linear.app`, `mcp.notion.com`, `mcp.pagerduty.com`, `mcp.slack.com`). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 이번 실행에서 실제 `~/.claude`는 바뀌지 않았고 MCP 서버·dev 서버는 띄우지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Use cases

- 팀 스킬을 플러그인 하나로 묶어 사내 마켓플레이스에 두기(해 봄, validate·details까지): 명령형은 `argument-hint`, 늘 참고할 규칙은 `user-invocable: false`로 나눈다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- to-be 화면 PR에 engineering code-review + design accessibility-review(합성 입력으로 해 봄): code-review에 Accessibility 축과 사내 컴포넌트 규칙을 더하고 accessibility-review의 WCAG 수준을 바로잡아 팀 버전으로 쓴다. [[legacy-modernization]] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 감사 스킬 + axe-core + headless 짝(해 봄): 스킬은 axe가 못 보는 키보드·색 문제를 채우고, headless는 스킬이 추론한 포커스·리플로를 확인한다. 스크립트 `work/knowledge-work-plugins/scripts/axe_check.py`, `verify_predictions.py`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (아이디어) CI에서 `claude plugin validate --strict`와 `details`의 Always-on 값으로 팀 플러그인 형식과 토큰 예산을 지킨다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (아이디어) 팀마다 도구가 다르면 스킬 본문에 `~~project tracker` 같은 범주만 적고 `CONNECTORS.md`에 대응표를 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Related

- [[claude-code]] — 플러그인을 설치·검사하는 호스트(`claude plugin validate`, `details`, `marketplace add`, `install`). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[agent-skills]] — 플러그인의 본체가 `skills/*/SKILL.md`이고, `user-invocable: false`·`argument-hint`로 배경 지식과 명령을 나눈다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[mcp]] — 커넥터가 `.mcp.json`의 원격 http MCP 서버다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[modern-web-guidance]] — `marketplace.json`에 외부 플러그인(`url`, SHA 고정)으로 올라 있다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] — 예제 FE 팀 플러그인의 stdio MCP 서버. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[agency-agents]] — 역할 파일을 서브에이전트로 나눠 주는 다른 방식. 이 레포의 역할 플러그인은 서브에이전트가 거의 없고(5개) 스킬과 커넥터 중심이다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[code-review]] — engineering code-review 스킬을 합성 diff로 돌려 봤다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[llm-evals]] — 새 하위 세션에 스킬 파일만 주고 결과를 심은 문제·axe와 맞춘 방법. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[legacy-modernization]] — 합성 입력과 예제 팀 플러그인이 레거시 화면 이관 설정이다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[plugin-format]] — 이 레포에서 본 플러그인 형식을 floorplan·ECC·EGM과 함께 정리한 노드.
- [[cowork]] — Claude Cowork 데스크톱 앱(이번엔 실행 안 함, 공식 이미지만).
- [[cautions-medium]] 62번(원격 MCP 서버 수와 쓰기 권한), [[cautions-low]] 296번(Always-on 토큰), [[cautions]]의 큰 하네스 판단 패턴.
- [[2026-12-01-knowledge-work-plugins]] — 원문 글.
