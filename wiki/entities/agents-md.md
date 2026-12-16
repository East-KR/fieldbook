---
name: agents-md
description: AGENTS.md. 저장소에 두는 코딩 에이전트용 지침 파일. 도구가 AGENTS.md를 자동으로 쓰거나 고치는 동작(Astryx init의 마커 블록과 GEMINI.md·CLAUDE.md 처리, Next.js dev 서버의 재작성, Mastra 템플릿의 "학습 데이터 대신 설치된 문서를 읽어라" 지침), 규칙 파일만 읽는 에이전트용 축약판(Ponytail), 전역 규칙 파일에 스킬 설정 줄을 쓰게 하는 경우(archify), 지난 세션 실패를 지침 파일에 쓰는 명령(headroom learn), 역할 파일에서 규칙만 옮겨 쓰는 아이디어(agency-agents), 프레임워크가 넣는 지침(Next.js 16.5 `nextjs-agent-rules` 블록, Angular `ng new --ai-config`, Expo 템플릿과 `create-expo-app`, TanStack Intent 블록, npm 패키지에 든 같은 지침)과 그 지침을 따라간 스킬 없는 세션을 확인할 때 읽는다. 규칙 네 개짜리 `CLAUDE.md` 템플릿을 그대로 붙인 세션이 모호한 과제에서 어떻게 달라졌는지(karpathy-skills), 같은 규칙을 `CLAUDE.md`·SKILL.md·Cursor 규칙 세 벌로 배포하는 경우, 영어 규칙 파일과 한국어 답장 언어도 볼 때 읽는다.
aliases: ["AGENTS.md", "agents.md", "에이전트 지침 파일", "GEMINI.md", "CLAUDE.md", ".claude/CLAUDE.md", "ASTRYX:START", "ASTRYX:END", "agentRules", "@AGENTS.md", "~/.claude/CLAUDE.md", "~/.codex/AGENTS.md", "전역 규칙 파일", "CLAUDE.local.md", "headroom learn"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-astryx, 2026-12-01-a2ui, 2026-12-01-mastra, 2026-12-01-ponytail, 2026-12-01-archify, 2026-12-01-headroom, 2026-12-01-agency-agents, 2026-12-01-truss, 2026-12-01-floorplan, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-distilly, 2026-12-01-thinkrail, 2026-12-02-nvdriver, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-nextjs-skills, 2026-12-04-angular-skills, 2026-12-04-expo-skills, 2026-12-04-tanstack-intent]
---

## Current picture

- 위키의 도구 여섯이 AGENTS.md를 직접 쓴다(was 셋 until 2026-12-04, per 2026-12-04-angular-skills, 2026-12-04-expo-skills, 2026-12-04-tanstack-intent; 그 전에는 둘 until 2026-12-01, per 2026-12-01-astryx, 2026-12-01-a2ui): [[astryx]] `init`(마커 블록 관리), [[a2ui]] Composer를 띄운 Next.js `next dev`(파일 재작성), [[mastra]] `create-mastra` 기본 템플릿(`AGENTS.md`와 `@AGENTS.md` 한 줄짜리 `CLAUDE.md`), 그리고 2026-12-04 셋째 스킬 묶음의 [[angular-skills]] `ng new --ai-config`(Cursor·Codex·VS Code 값은 `AGENTS.md`, Claude Code 값은 `CLAUDE.md`), [[expo-skills]] `create-expo-app`(템플릿 `AGENTS.md`), [[tanstack-intent]] `intent install`(`intent-skills` 블록). [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-a2ui | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- Astryx `init`이 만든 AGENTS.md는 36줄이고 그중 `ASTRYX:START`/`ASTRYX:END` 마커 사이 31줄만 CLI가 관리한다. 사람이 쓴 규칙은 마커 밖에 둔다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Astryx `init`은 `GEMINI.md`(AGENTS.md를 import하는 한 줄)도 만들지만, CLAUDE.md가 없는 새 프로젝트에서는 CLAUDE.md를 만들지 않는다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Next.js 16.3.6 `next dev`는 "Generated AGENTS.md for AI agents"를 찍고 `tools/composer/AGENTS.md`를 다시 써서 클론에 수정을 남겼다. `agentRules: false`로 끈다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 빠르게 바뀌는 프레임워크의 버전 맞춤 지침: [[mastra]] 템플릿 AGENTS.md는 "This is NOT the Mastra you know"로 시작해 학습 데이터 대신 `node_modules/@mastra/<package>/dist/docs/`를 먼저 읽게 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 규칙을 AGENTS.md로 배포하는 스킬: [[ponytail]]은 규칙 파일만 읽는 에이전트(Cursor rule, Windsurf, Cline, Copilot 등)용으로 `AGENTS.md`(2,721바이트) 축약판을 둔다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 전역 규칙 파일을 스킬 설정에 쓰는 경우: [[archify]]는 explainer 기본 모드 `proactive`를 바꾸려면 `[archify explainer: on-demand]` 한 줄을 `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` 같은 전역 규칙 파일에 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- AGENTS.md가 LLM 코드 품질을 얼마나 올리는지는 재 보지 않았다. Astryx 레포에 그런 내부 테스트가 있다는 것만 읽었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 프레임워크가 넣는 지침을 스킬 없는 세션이 따라갔다(2026-12-04 셋째 스킬 묶음, 각 1회): Next.js 앱의 하위 세션은 `AGENTS.md`가 시키는 대로 `node_modules/next/dist/docs/`를 읽다 `mcp.md`·`ai-agents.md`에서 `/_next/mcp`를 스스로 찾아 불렀고 하이드레이션도 번들 문서가 권하는 `use(browser())`로 고쳤다. Angular 앱의 하위 세션은 `find node_modules/@angular -iname "*best*practice*"`로 `@angular/core/resources/best-practices.md`(규칙 파일과 같은 2,909바이트)를 찾아 읽었다. 반대로 늘 켜진 `CLAUDE.md`만 준 Angular 세션은 과제 밖 규칙("lazy loading for feature routes", "strict type checking", "AXE checks")까지 실행했다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 지난 세션에서 지침 파일로: [[headroom]] `headroom learn`은 지난 세션의 실패를 읽어 `CLAUDE.local.md`(기본), `CLAUDE.md`, `AGENTS.md` 등에 교정 사항을 쓴다(README, 실행 안 함). 세션 기억을 손으로 쓰는 지침 파일로 남기는 방식이다([[agent-memory]]). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (아이디어) [[agency-agents]] 역할 파일 전체 대신 "Critical Rules"·"Success Metrics"에서 팀에 맞는 줄만 AGENTS.md나 `CLAUDE.md`로 옮기고, 모델이 모르는 사내 사실(컴포넌트 이름, 등급 순서)을 적는다. 페르소나 1회 비교에서 두 세션 모두 등급 순서를 짐작해 넣었다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 에이전트 작성을 전제로 한 레포: [[truss]] 루트에 `AGENTS.md`가 있고, 패키지 작성 스킬과 JSON 진단까지 레포가 에이전트 작성을 전제로 짜여 있다. 내용은 읽기만 했고 에이전트에 붙이지 않았다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 지침 파일은 서브에이전트에도 들어간다: 플러그인 없이 general-purpose 서브에이전트로 띄운 리뷰어 4명 모두 프로젝트 지침 파일(CLAUDE.md→AGENTS.md)을 컨텍스트에 받았다. 맥락 없는 리뷰어가 필요하면 [[elephant-goldfish-model]] 어댑터처럼 `omitClaudeMd: true`를 쓴다(문서). Codex는 이슈 #237에 따르면 `fork_turns: "none"`에도 AGENTS.md가 들어갔다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[floorplan]]은 첫 지도 뒤 동의하면 `CLAUDE.local.md`의 표시된 구역에 지도 조회 메모를 넣는다(`build.mjs <root> --claude-md`, 실행 안 함). 플러그인 루트의 `CLAUDE.md`는 `claude plugin validate`에 따르면 "not loaded as project context"다([[knowledge-work-plugins]]). [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 문서로만 본 새 쓰임: [[distilly]] owner 흐름은 3,000자 이하 요약을 사용자 범위 `~/.claude/CLAUDE.md`(OpenClaw는 `USER.md`)의 표지 주석 사이에 넣고(`--dry-run`, 백업, `unlink`), [[thinkrail]] 공식 블로그는 스펙 주도 개발을 `AGENTS.md`에 섹션 하나 넣는 것부터 시작하라고 한다([[spec-driven-development]]). [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 하드웨어를 만지는 에이전트용 규칙(문서로만): [[nvdriver]]의 `AGENTS.md`는 "every agent and subagent"에게 주는 규칙으로, 원래 드라이버를 먼저 역공학하고 오프라인 오라클·녹화 재생으로 검증한 뒤에야 실제 GPU에 가라는 7단계 순서, 관찰과 정적 추론을 나누는 증거 종류 표기, 실제 사고 두 건에서 나온 데이터센터 머신 안전 규칙(sysfs로 GPU 리셋 금지, 에이전트가 직접 `reboot` 금지, `/dev/nvidia*`를 여는 명령마다 짧은 `timeout`, 멈추면 비상 재부팅 절차를 사용자에게 알리기만)을 담는다. `CLAUDE.md`는 빌드 파이프라인과 실물 시험 경로를 요약한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 규칙 파일 한 장의 효과(1회): [[karpathy-skills]] `CLAUDE.md`(규칙 네 개, 2,357바이트)를 프로젝트 지침으로 붙인 세션은 모호한 과제("엑셀 파일로 내려받을 수 있게 버튼")에서 새 의존성 없이 구현하고 가정 세 개를 확인받았고, 규칙 없는 세션은 xlsx 라이브러리를 넣었다. 두 세션 모두 구현 전에 묻지는 않았다. 출처인 Karpathy의 X 글(2026-01-26)은 이 실수들이 "CLAUDE.md에 지시를 넣어 고쳐 보려는 몇 번의 간단한 시도에도 불구하고" 일어난다고 썼다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

다른 섹션: Astryx init, Next.js, Framework generators, Mastra template, Skills that use rule files, Lessons and role files, Hardware and safety rules, Related.

## Astryx init

- Astryx `init`은 `AGENTS.md`의 `ASTRYX:START`/`ASTRYX:END` 마커 사이(31줄)를 관리하고 `GEMINI.md`(AGENTS.md를 import하는 한 줄)를 만든다. CLAUDE.md는 이미 있을 때만 쓰며 없으면 `--agent claude`로 `.claude/CLAUDE.md`를 만든다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- README에는 CLAUDE.md에도 쓴다고 나오지만 새 프로젝트에서는 만들지 않았다. 문서(`astryx docs working-with-ai`)에 따르면 CLAUDE.md가 이미 있을 때 거기에도 쓰는 방식이다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 마커 안쪽만 CLI가 관리하고 `astryx upgrade`가 블록을 갱신하므로 사람이 쓴 규칙은 마커 밖에 둔다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `init`의 대상 파일은 `--agent claude|cursor|codex|all` 또는 `--agent-docs-path .cursor/rules/astryx.mdc`로 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 블록 내용: 모든 페이지는 템플릿에서 시작(`astryx build` → `astryx template` → `astryx component`), 넘기기 전 `astryx doctor --built` 통과, `<div>`와 raw hex/px 금지. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `init`은 아무것도 묻지 않고 끝나며 다음 할 일을 번호로 알려 준다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `internal/vibe-tests`에는 AGENTS.md가 LLM 코드 품질을 얼마나 올리는지 재는 내부 테스트(프롬프트 21개)가 있다. 읽기만 했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Next.js

- A2UI Composer에서 `next dev`를 띄우자 Next.js가 `Generated AGENTS.md for AI agents. Set agentRules: false in next.config to disable.`를 찍었다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 그 결과 `tools/composer/AGENTS.md`가 다시 쓰여 클론의 git status에 수정으로 남았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Next.js 16.5.0: `create-next-app`과 `next dev`가 `AGENTS.md` 관리 블록 `nextjs-agent-rules`("This is NOT the Next.js you know … Read the relevant guide in `node_modules/next/dist/docs/`")와 `nextjs-agent-upgrade`를 쓰고, 지우면 다시 쓴다(코드). 예제에서는 `CLAUDE.md`를 만들지 않았다. `agentFeedback`을 켜면 `nextjs-agent-feedback` 블록이 더해진다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `create-next-app@16.5.0 --yes`는 `cacheComponents: true`, `partialPrefetching: true`와 `AGENTS.md`를 만든다. 대화형의 "anonymized feedback" 질문 기본 선택은 Yes다(코드로 확인). PR #98582에 따르면 켜도 사용자가 양식에서 보내기 전에는 아무것도 전송되지 않는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- Next.js는 2026-06에 지식 스킬(`next-best-practices`, `next-upgrade`)을 그만두고 이 블록과 패키지 안 문서로 대신했다(패키지 문서 `ai-agents.md`: "Framework knowledge comes from the bundled docs, not from Skills"). 남은 공식 스킬은 [[nextjs-skills]]. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Framework generators

- [[angular-skills]]: `ng new --ai-config=<tool>`(기존 프로젝트는 `ng generate ai-config --tool=<tool>`)이 고른 도구마다 규칙 파일과 MCP 설정을 만든다: `claude-code` → `CLAUDE.md`·`.mcp.json`, `cursor` → `AGENTS.md`·`.cursor/mcp.json`, `gemini-cli` → `.gemini/GEMINI.md`·`.gemini/settings.json`, `open-ai-codex` → `AGENTS.md`·`.codex/config.toml`, `vscode` → `AGENTS.md`·`.vscode/mcp.json`. 내용은 모두 같은 2,909바이트 문서이고 `@angular/core/resources/best-practices.md`, MCP `get_best_practices`와 글자까지 같다. 대화형 질문 기본값은 None이다. `.mcp.json`은 버전 없는 `npx -y @angular/cli mcp`다([[cautions-low-2]] 381번). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- [[expo-skills]]: SDK 58 기본 템플릿의 `AGENTS.md` 첫 절 제목은 "Expo has changed — do not trust your training data"다. `create-expo-app`(create-expo 5.1.10)은 HOME에 `~/.claude`나 `~/.claude.json`이 있으면 `AGENTS.md`와 함께 `.claude/settings.json`(Expo 플러그인 켬)을 쓴다(`--no-agents-md`로 끔, [[cautions-low-2]] 383번). agent-cli `agents:setup`은 `AGENTS.md`에 관리 블록을, `CLAUDE.md`에 `@AGENTS.md`를 쓴다(도움말, 실행 안 함). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- [[tanstack-intent]]: `intent install`은 허용 목록이 정해지면 묻지 않고 `AGENTS.md`에 `<!-- intent-skills:start -->` 블록을 쓴다(기존 블록이 있는 파일을 우선, 없으면 `AGENTS.md`). 0.5.7 블록의 명령은 `npm exec --no -- intent …`(설치된 CLI만, 문서의 `@latest`와 다름)이다. `intent maintainer setup`은 메인테이너용 `intent-maintainer` 블록을 쓴다. Claude Code가 `AGENTS.md`를 직접 읽지 않아 원문은 `CLAUDE.md`에 `@AGENTS.md` 한 줄을 넣어 이었다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## Mastra template

- [[mastra]] 기본 템플릿은 `AGENTS.md`("This is NOT the Mastra you know", 학습 데이터 대신 `node_modules/@mastra/<package>/dist/docs/`를 먼저 읽으라고 함)와 `@AGENTS.md` 한 줄짜리 `CLAUDE.md`를 만든다. `@mastra/core`에는 SKILL.md와 참고 문서 428개가 들어 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 템플릿 `AGENTS.md`는 `mastra dev`를 직접 쓰지 말고 `dev` 스크립트를 쓰라고 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Skills that use rule files

- [[ponytail]]은 규칙 파일만 읽는 에이전트(Cursor rule, Windsurf, Cline, Copilot 등)용으로 `AGENTS.md`(2,721바이트) 축약판을 배포한다. 본체 `skills/ponytail/SKILL.md`는 3,496바이트다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) to-be 화면 과제의 기본 규칙으로 [[ponytail]] `AGENTS.md`를 복사해 "사내 컴포넌트 → 브라우저 기본 기능 → 설치된 의존성" 순서를 강제한다. 1회 비교에서는 코드 양만 줄었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[archify]] explainer 모드 전환 줄 `[archify explainer: on-demand]`은 프로젝트 AGENTS.md가 아니라 에이전트 전역 규칙 파일(`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` 등)에 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[distilly]] owner 흐름은 3,000자 이하 요약을 `~/.claude/CLAUDE.md`(OpenClaw는 `USER.md`)의 표지 주석 사이에 넣는다. `--dry-run`을 먼저 보여 주고 원 파일을 백업하며 `unlink`로 되돌린다. 사용자 범위 지침 파일이라 모든 프로젝트에 영향을 준다(문서, 실행 안 함). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- [[thinkrail]] 공식 블로그는 SDD를 `AGENTS.md`에 섹션 하나 넣는 것부터 시작하라고 한다. `importing-a-codebase` 스킬은 `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*`, `GEMINI.md`를 먼저 읽는다. ThinkRail 일반 서브에이전트는 `AGENTS.md`를 정의에서 켤 때만 받는다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 별 238,294개(2026-12-04)인 [[karpathy-skills]]는 규칙 네 개짜리 `CLAUDE.md`(2,357바이트) 템플릿이다. README Option B는 `curl -o CLAUDE.md …`로 프로젝트에 넣거나 기존 파일 뒤에 덧붙이라고 한다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 같은 규칙 본문을 `CLAUDE.md`, `SKILL.md`, Cursor `.mdc` 세 벌로 배포한다([[karpathy-skills]]). 세 파일은 frontmatter와 출처 줄만 다르고 `CURSOR.md`가 함께 고치라고 적는다. 플러그인은 스킬 쪽만 넣는다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 모호한 과제에서 이 `CLAUDE.md`를 프로젝트 지침으로 붙인 세션은 새 의존성 없이 BOM CSV를 만들고 가정 세 개를 확인받았고, 규칙 없는 세션은 `write-excel-file` 4.1.1을 넣었다(1회). 두 세션 모두 구현 전에 묻지는 않았다. Surgical Changes 규칙대로 안 쓰는 함수 함정은 지우지 않고 알렸다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (추정) 영어 규칙 파일을 붙인 세션이 한국어 과제에 영어로 답했다. 한국어 팀은 프로젝트 섹션에 답장 언어를 적어 두는 게 좋다. [[anthropic-skills]] frontend-design 세션에서도 같은 일이 있었다(1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 출처 글: Karpathy의 X 글(2026-01-26)은 이 실수들이 "CLAUDE.md에 지시를 넣어 고쳐 보려는 몇 번의 간단한 시도에도 불구하고" 일어난다고 썼다. 레포는 Karpathy가 만든 것이 아니다([[cautions-low-2]] 355번). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 스킬이 지침 파일에 쓰는 경우: [[mattpocock-skills]] `/setup-matt-pocock-skills`는 레포마다 한 번 이슈 트래커·라벨·도메인 문서 위치를 물어 `CLAUDE.md`/`AGENTS.md`의 `## Agent skills` 블록과 `docs/agents/*.md`에 적는다(이번 결과 파일 4개, 93줄). [[superpowers]] 레포의 `AGENTS.md`는 사용자 지침이 아니라 PR을 보내려는 AI 에이전트용 기여 규칙이다(모델·하네스 공개와 사람이 쓴 요약 요구). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[icm-architect]]는 루트 `AGENTS.md`를 60줄 안쪽 길 안내(카탈로그)로만 두고 다른 이름을 읽는 도구에는 `@AGENTS.md` 한 줄 `CLAUDE.md`를 두라고 한다. 스킬을 쓴 Haiku·Sonnet 실행은 23~41줄 `AGENTS.md`를 만들었고, 스킬 없는 Haiku는 `AGENTS.md` 없이 45·76줄 `CLAUDE.md`에 절차를 몰았다(각 1회). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Lessons and role files

- [[headroom]] `headroom learn`은 지난 세션의 실패를 읽어 `CLAUDE.local.md`(기본), `CLAUDE.md`, `AGENTS.md` 같은 파일에 교정 사항을 쓴다(README). 다른 에이전트 설정을 바꾸는 명령이라 실행하지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agency-agents]] 역할 파일은 규칙 목록("Critical Rules"), 성공 기준("Success Metrics"), 예시 코드를 담는다. 파일 품질이 고르지 않다(에이전트가 잴 수 없는 "Page load times are under 3 seconds on 3G networks" 같은 기준). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (아이디어) 역할 파일에서 팀에 맞는 줄만 AGENTS.md로 옮기고 사내 사실을 적는다. 1회 비교에서 규칙 없는 세션과 페르소나 세션 모두 등급 열 순서(`GRADE_RANK`)를 짐작해 넣고 확인을 요청했다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Hardware and safety rules

- [[nvdriver]] `AGENTS.md` 1절: 원래 NVIDIA 580.178.04 함수를 역공학해 구조·알고리즘을 먼저 옮기고, Unicorn 오라클·단위 테스트·QEMU로 오프라인 검증, 실제 카드에서 독점 드라이버 동작을 녹화해 `nvidia_rs.ko`로 재생 비교, 어긋나면 증상이 아니라 원래 알고리즘으로 돌아가 고치라는 7단계를 "never guess -> try -> watch it break -> patch symptom"이라는 말과 함께 강제한다. 역공학 도구는 "REA MCP tools"([[rea]] 도구 이름과 같음, 이름만 대조). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 같은 파일 2절 "Machine safety rules (geodd03)": V100 8장 서버가 데이터센터에 있어 전원 재시작이 필요한 멈춤은 약 4시간이 든다는 비용, 2026-11-18·19 사고의 경위(PCI 버스 리셋 → 원래 드라이버가 잠금을 쥔 채 죽음 → 모든 `/dev/nvidia*` 열기 `D` 상태 → `sudo reboot`도 멈춤)를 적고 "Never do these"(sysfs `reset`·`remove`나 `setpci`로 GPU 리셋 금지, `mmiotrace` 금지, `reboot`·`shutdown`을 에이전트가 직접 실행 금지, 실패하면 재부팅이 필요한 실험은 그 실험마다 사용자 동의)와 작업 전 점검(`/proc/sys/kernel/tainted`, `D` 상태 프로세스 확인, 명령마다 `timeout`, 시간 초과는 재시도 말고 중단 신호)을 둔다. 드라이버가 멈추면 `sudo sh tools/emergency_reboot.sh --confirm`을 사용자에게 알리되 직접 실행하지 말라고 한다. 에이전트에게 "무엇을 하지 마라"만이 아니라 왜 그런지와 실제 사고를 함께 주는 형식이다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 증거 종류를 섞지 말라는 규칙: 관찰한 원래 동작(`[T]`/`[O]`), 정적·에뮬레이션 분석(`[A]`/`[D]`/`[E]`), 게스트 QEMU 시험, 교체 드라이버의 실물 실행을 보고서에서 나눠 적게 한다. (아이디어) 에이전트가 "확인했다"와 "추론했다"를 섞지 않게 하는 지침으로 다른 레포에도 옮길 만하다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Related

- [[astryx]] — `init`이 AGENTS.md 마커 블록을 관리한다.
- [[a2ui]] — Composer의 `next dev`가 AGENTS.md를 다시 썼다.
- [[agent-skills]] — 지침을 파일 대신 스킬로 주는 방식.
- [[design-systems]] — AGENTS.md로 디자인 시스템 규칙을 주는 사례.
- [[mastra]] — 템플릿이 AGENTS.md와 `@AGENTS.md` CLAUDE.md를 만든다.
- [[claude-code]] — CLAUDE.md를 읽는 호스트 에이전트.
- [[codex]] — `~/.codex/AGENTS.md`를 읽는 호스트 에이전트.
- [[ponytail]] — 규칙 파일만 읽는 에이전트용 `AGENTS.md` 축약판.
- [[archify]] — 전역 규칙 파일에 explainer 모드 줄을 쓰게 한다.
- [[headroom]] — `learn`이 지난 세션 실패를 지침 파일에 쓴다(실행 안 함).
- [[agency-agents]] — 역할 파일에서 규칙 몇 줄만 옮겨 쓰기 아이디어.
- [[agent-memory]] — 세션 기억을 지침 파일·서버·검색 색인으로 남기는 방식 비교.
- [[truss]] — 루트 `AGENTS.md`, 패키지 작성 스킬, JSON 진단으로 에이전트 작성을 전제한 레포.
- [[elephant-goldfish-model]] — 서브에이전트 리뷰어에게 들어가는 지침 파일과 `omitClaudeMd`.
- [[floorplan]] — 동의하면 `CLAUDE.local.md`에 지도 조회 메모.
- [[knowledge-work-plugins]] — 플러그인 루트 `CLAUDE.md`는 로드되지 않는다는 `validate` 경고.
- [[distilly]] — owner 요약을 `~/.claude/CLAUDE.md`에, 팀 기준을 지침 파일로 두는 대안.
- [[thinkrail]], [[spec-driven-development]] — `AGENTS.md`의 SDD 섹션과 스펙 그래프.
- [[nvdriver]] — 하드웨어를 만지는 에이전트용 `AGENTS.md`: 역공학 우선 7단계, 증거 종류 구분, 실제 사고에서 나온 머신 안전 규칙(문서로만).
- [[karpathy-skills]] — 규칙 네 개짜리 `CLAUDE.md` 템플릿, 같은 본문의 스킬·Cursor 규칙, 모호한 과제 A/B.
- [[mattpocock-skills]] — setup 스킬이 `CLAUDE.md`/`AGENTS.md`에 `## Agent skills` 블록을 쓴다.
- [[nextjs-skills]], [[angular-skills]], [[expo-skills]], [[tanstack-intent]] — 프레임워크·라이브러리가 `AGENTS.md`·`CLAUDE.md`를 쓰거나 같은 지침을 패키지에 싣는 경우.
- [[icm-architect]] — 루트 `AGENTS.md` 카탈로그 + `@AGENTS.md` 한 줄 `CLAUDE.md`, 폴더마다 `CONTEXT.md` 계약(스킬 있음·없음 A/B).
