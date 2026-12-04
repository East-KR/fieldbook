---
name: mcp-integration
description: 코딩 에이전트에 사내 API·데이터·도구를 MCP로 붙이거나 MCP 서버를 직접 만들 때 읽는다. 벤더 공식 서버·공식 SDK·검사 도구·레지스트리·원격 서버 인증 규칙을 먼저 두고, Fieldbook이 직접 띄운 서버 14개에서 본 프로토콜 개정, 도구 정의 크기, 노출 범위와 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-astryx, 2026-12-01-bifrost, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-ecc, 2026-12-01-fast-anything, 2026-12-01-headroom, 2026-12-01-knowledge-work-plugins, 2026-12-01-mastra, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-pipelock, 2026-12-01-promptfoo, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-02-code-mode, 2026-12-02-orca-herdr, 2026-12-02-skills-over-mcp, 2026-12-04-gstack, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-nextjs-skills, 2026-12-04-angular-skills, 2026-12-04-expo-skills, 2026-12-04-playwright-cli, 2026-12-04-agent-browser, 2026-12-04-dev-browser, 2026-12-04-storybook, 2026-12-04-playwright-test, 2026-12-04-engram, 2026-12-04-mempalace, 2026-12-04-claude-mem, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-beads, 2026-12-04-hindsight, 2026-12-04-graphiti, 2026-12-04-mem0, 2026-12-04-cognee, 2026-12-04-openviking, 2026-12-04-letta]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 첫 선택은 벤더 공식 서버가 있으면 그것, 없으면 공식 MCP SDK로 에이전트가 실제로 할 일에 맞춘 도구 몇 개를 만들고 Inspector로 확인하는 것이다. Fieldbook에는 OpenAPI→MCP 변환기, 벤더 서버 비교, 원격 서버 인증 실험이 없으니 이 칸은 주류 기본값(일반 지식)으로 채운다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Fieldbook은 서버 14개를 직접 띄웠지만 실제 에이전트에 등록하지 않고 스크립트 클라이언트·curl·MCP Inspector CLI로 목록과 호출을 확인했다. stdio나 로컬 HTTP로만 띄웠다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 프로토콜 개정판이 갈린다: 대부분 `2025-06-18`로 답했지만 Mastra `MCPServer`는 `2026-07-28`만 받아 `2025-06-18`을 -32022로 거절했고, MCP TypeScript SDK 2.4.0으로 만든 실험 서버는 `server/discover`(2026-07-28)와 `initialize`(2025-11-25)에 모두 답했다. 클라이언트가 지원하는 판부터 확인한다. [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 도구 정의 크기는 서버마다 30배 넘게 달랐다(rea 82,922 대 qmd 2,745토큰, 2026-12-02). 줄인 것은 TypeScript 변환이 아니라 다 싣지 않기(서버 쪽 도구 묶음, 이름 목록, 검색)였다. 지금 호스트가 정의를 언제 싣는지는 공식 문서로 확인한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 가장 큰 주의점은 서버가 넘기는 범위다: chrome-devtools-mcp는 브라우저 내용 전체를, qmd HTTP와 Mastra dev 내장 서버는 인증 없이, Bifrost는 서버 `instructions`와 도구 결과를 모델 공급자로 넘겼다. 서버가 보내는 스킬은 서버 운영자가 쓴 지침이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- AgentShield·Bifrost·Pipelock·Mastra는 MCP와 닿지만 사내 API 연결의 첫 도구가 아니다. 아래 (b)에서 좁은 조건으로만 두거나 (c)로 뺐다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 가장 큰 빈칸: 원격 서버 인증은 knowledge-work-plugins `.mcp.json`에서 원격 서버 185개 중 Slack 하나에 `oauth` 설정이 있는 것을 읽었을 뿐 띄우지 않았다. OAuth·토큰 패스스루 금지·audience 검증, OpenAPI 변환기, 벤더 공식 서버는 시험하지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 벤더 공식 서버 먼저 — GitHub, Atlassian, Sentry, Notion처럼 벤더가 직접 내는 서버(대개 OAuth 원격 서버)가 있으면 그것을 쓰고, 커뮤니티 서버는 코드와 요구 권한을 읽은 뒤 버전을 고정한다. MCP 공식 레지스트리로 찾되 등재가 검증은 아니다. [[chrome-devtools-mcp]]는 Chrome DevTools 팀의 서버이고 Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 공식 MCP SDK로 직접 만들기 — TypeScript·Python 공식 SDK(Python은 FastMCP 계열도 흔함)로, 에이전트에게 시킬 질문 몇 개에 맞춘 읽기 도구부터 만든다. 도구 annotations(`readOnlyHint` 등), 작은 기본 `limit`, 필요한 필드만 돌려주기, 다음 행동을 알려 주는 에러 문구. Anthropic mcp-builder 스킬이 설계 지침을 준다. Fieldbook 결과는 아래([[skills-over-mcp]] 실험 서버). [일반 지식 | as-of: 2026-12-04]
- OpenAPI → MCP 변환기 — 스펙이 있는 사내 REST API는 FastMCP의 OpenAPI 변환 같은 도구로 프로토타입을 빨리 만들되, 엔드포인트를 통째로 내지 말고 GET 몇 개만 남겨 손으로 다듬는다. SDK 생성기(Stainless, Speakeasy 등)도 MCP 서버를 낸다(공식 문서 확인). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 검사 도구 — MCP Inspector로 스키마·응답을 확인하고, 에이전트에 시킬 질문 몇 개로 정답률·호출 수·응답 크기를 잰다. Inspector는 최신 버전을 쓰고 인증을 끄는 옵션은 켜지 않는다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 원격 서버 인증 규칙 — 스펙의 OAuth 기반 인가를 따른다: 보호 리소스 메타데이터를 내고, 받은 토큰의 audience(자기 서버 앞으로 발급됐는지)를 검증하고, 받은 토큰을 백엔드로 그대로 넘기는 토큰 패스스루는 하지 않는다(백엔드는 토큰 교환이나 별도 자격 증명으로 사용자 권한대로 부른다). scope는 읽기부터 최소로. 클라이언트 등록 방식(DCR, CIMD)과 최신 개정판의 바뀐 점은 공식 스펙으로 확인한다. stdio 서버는 자격 증명을 환경에서 읽는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 등록 범위와 조직 통제 — 한 프로젝트만이면 local 범위, 팀 공유면 프로젝트 `.mcp.json`(토큰은 변수 참조로), 조직은 관리형 설정의 허용 서버 목록. 무인 실행(`-p`, CI)에서 프로젝트 서버가 승인 없이 뜨는지 확인한다. [[claude-code]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- MCP 대신 CLI + 스킬 — 혼자 쓰는 조회나 출력이 큰 작업은 CLI와 스킬로 충분할 때가 많다. 인증·감사를 한곳에서 관리해야 할 때 MCP 서버로 간다. Fieldbook 실측(각 1회): [[storybook]] 같은 새 화면 과제에서 같은 기능의 스킬(CLI)이 MCP보다 쌌고(142.4초·76,119토큰 대 197.3초·90,451토큰, 결과는 같은 4/4) 공식 문서도 스킬을 먼저 권한다. [[playwright-cli]]는 명령별 출력이 Playwright MCP와 같았고 차이는 도구 정의 4,589토큰이었다. [source: 2026-12-04-storybook | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 서버를 직접 만들 때 SDK·Inspector 동작을 미리 볼 때 → [[skills-over-mcp]] 실험 서버: MCP TypeScript SDK 2.4.0 `loadSkills` + `serveStdio`로 도구 1개·스킬 1개를 냈고 2026-07-28과 2025-11-25 둘 다 응답했다. Inspector CLI 2.17.0이 `skills/list`와 `--verify`(바꿔치기 서버면 exit 7)를 지원했고 연결부터 닫기까지 193ms였다. 근거 하나(1회). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 서버가 도구와 함께 스킬을 보낼 때 → [[skills-over-mcp]]: 목록과 파일을 같이 바꾼 "새 버전"은 digest 검증을 통과했고, Claude Code는 서버 스킬의 `allowed-tools`·`hooks`·`!` 명령을 무시하지만 본문 문장은 막지 못한다(문서). 꼭 볼 서버는 `Skill(mcp__<server>__*)`를 ask로 둔다. 근거 one-run(실험 서버) + 문서. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 브라우저 디버깅 서버를 붙일 때 → [[chrome-devtools-mcp]]: 콘솔·응답 본문·스택으로 500 → TypeError 인과를 도구 호출 몇 번에 짚었다. 공식 등록 명령은 `--scope user`에 `@latest`라 버전 고정과 `--headless --isolated --no-usage-statistics --no-performance-crux`, 사내 화면엔 `--no-javascript-evaluation`·`--allowedUrlPattern`을 설정에 박는다. 비용 설치 709ms, install_risk high, 근거 one-run(1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 도구가 많은 서버를 붙일 때 → 서버 쪽에서 좁힌다: [[rea]] `REA_MCP_TOOL_FAMILIES`(274 → `application` 35개), [[craft-anything]] Essentials 31개 + `enable_toolset`(`notifications/tools/list_changed`), [[agentmemory]] `AGENTMEMORY_TOOLS=core`(9개, README). [[astryx]]는 56개 21,200토큰이라 CLI `--json`이 낫다고 봤다(추정). 근거 one-run. [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 로컬 문서나 지난 작업 기록을 MCP로 줄 때 → [[qmd]](도구 5개 2,745토큰, HTTP는 인증 없이 localhost·Origin/Host 검사)나 [[agentmemory]](도구 48개, HTTP는 토큰 없으면 401이지만 뷰어 포트가 세션을 내줌). 고르는 법은 guides/context-cost.md. install_risk 둘 다 medium, 근거 one-run(각 1회). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 이미 Mastra로 만든 TypeScript 앱의 일부 도구를 코딩 에이전트에 내줄 때만 → [[mastra]] `MCPServer`: 고른 도구만 냈고 curl·`MCPClient`로 불렀다. 내장 `/api/mcp`는 44개 17,558토큰을 통째로 내니 쓰지 않는다. MCP 서버를 만들려고 Mastra를 새로 들이지는 않는다. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 이미 Bifrost를 팀 LLM 게이트웨이로 쓰는 경우에만 → [[bifrost]] `/mcp`: 가상 키가 허용한 도구만 `tools/list`에 냈고 나머지 호출은 거절했다. 하지만 MCP를 허용한 키의 요청에는 질문과 상관없이 도구 정의와 서버 `instructions`가 붙어(240/240) 모델 공급자로 갔다. install_risk high, 근거 one-run(1회). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 출처를 다 믿기 어려운 서드파티 stdio 서버를 시험할 때만 → [[pipelock]] `mcp proxy`: 영어 도구 설명 오염, 설명 변경(`definition-drift`), 인자 속 비밀값, 결과 속 인젝션을 잡았고 한국어 오염 설명과 이름을 아는 도구의 직접 호출은 통과했다. 기본 `tools=warn`이라 첫 목록의 오염 설명은 그대로 전달됐다. install_risk medium, 근거 one-run(가짜 서버, 1회). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- Claude Code에 등록할 때 → [[claude-code]](문서 기준): 한 프로젝트만이면 `claude mcp add --scope local`, `--scope project`는 `.mcp.json`을 저장소에 쓴다. [[craft-anything]]·[[rea]] setup은 사용자 범위(`~/.claude.json`)에 쓰니 `--dry-run`부터 본다. 근거 docs-only(setup은 dry-run만). [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 프레임워크가 dev 서버·CLI로 내는 MCP를 쓸 때 → [[mcp]]의 Framework dev servers and CLIs: Next.js 16.5 `next dev`의 `/_next/mcp`(도구 9개, `get_errors`는 브라우저 세션이 붙어야 값)는 스킬 없는 세션도 `AGENTS.md`를 따라 찾아 썼고, Angular `ng mcp`(도구 9개)는 `--read-only --local-only`로 띄우면 도구 5개만 남아 지침·프로젝트 정보에는 충분했다. Expo MCP는 계정이 필요해 문서로만 봤다. 인증 없는 `/_next/mcp`([[cautions-medium-2]] 152번), 질의를 Algolia로 보내는 `search_documentation`([[cautions-low-2]] 366번), `ng new --ai-config`의 버전 없는 `.mcp.json`(367번)을 조심한다. 근거 one-run. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 브라우저 조작을 MCP로 줄지 CLI + 스킬로 줄지 정할 때 → [[mcp]]의 Browser automation servers vs CLIs: Playwright MCP 기본 도구 25개 정의가 4,589토큰이고, 같은 모달 확인 10단계의 출력은 [[playwright-cli]] 3,296토큰 대 MCP 3,262토큰으로 같았다. 차이는 정의를 매 세션 싣는 몫뿐이었고 실제 QA 세션 토큰은 스크립트 기준선과 CLI가 비슷했다. [[agent-browser]] `mcp`는 기본 33개(all 64), [[dev-browser]] `mcp`는 스크립트 한 덩어리를 받는 도구 5개다(모델이 호출마다 `connect`를 고를 수 있어 [[cautions]] 26번). 근거 one-run. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 컴포넌트 문서·스토리·테스트를 MCP로 줄 때 → [[storybook]] `@storybook/addon-mcp`: 개발 서버 `/mcp`에 도구 8개(docs·stories·test·review)를 내놓고 `initialize`의 `instructions`로 작업 절차를 주며, 단계마다 셸 명령(`npx storybook skills <id> --mcp`)을 읽게 하는 혼합형이다. 도구 설명 19,707바이트, 개발 서버 필수. 같은 과제에서 같은 기능의 스킬 쪽이 토큰·시간이 적었다(셸 다리로 실제 `/mcp`를 부른 흉내 세션, 1회). install_risk medium(텔레메트리 기본 켜짐), 근거 one-run. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 테스트 러너를 에이전트에게 MCP로 줄 때 → [[playwright-test]] `playwright run-test-mcp-server`(init-agents가 `.mcp.json`에 넣음): 브라우저 도구에 planner·generator·`test_run`·`test_debug`를 더해 도구 92개 14,407토큰을 내고 `--port`로 Streamable HTTP(`/mcp`)와 SSE를 연다. 테스트 에이전트 흐름은 generator까지 4/4였지만 healer가 실패를 건너뛰기로 바꿔 0/4였다(HTTP + CLI 다리, 1회). Playwright MCP(`@playwright/mcp` 0.0.86)는 도구 목록·기본값만 봤다(25개 4,640토큰). install_risk medium, 근거 one-run. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- stdio MCP 서버를 에이전트 없이 스크립트로 몰아 보는 예: [[engram]] `engram mcp`에 JSON-RPC를 한 줄씩 보내 27개 도구를 확인했다. install_risk medium, 근거 one-run. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 도구가 많은 서버의 정의를 줄여 붙일 때의 예 → [[mempalace]]: stdio 서버는 도구 47개에 `tools/list` 스키마 37,082바이트이고 같은 패키지의 `mempalace-light-mcp`는 3개 10,239바이트다(72% 감소). `mempalace serve`(HTTP)는 루프백에서 토큰 없이 열리니 `--token`을 준다. install_risk medium, 근거 one-run. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 메모리 서버를 MCP로 붙일 때의 예 → [[hindsight]] `/mcp/<bank>/`(streamable HTTP, 도구 36개·정의 68,069자, `HINDSIGHT_API_MCP_ENABLED_TOOLS`로 줄임, 문서 기준)와 [[graphiti]] 참고 서버(도구 13개 27,851바이트, `add_memory`는 `queued`만 돌려주고 뒤에서 처리해 1회 290.8초). 둘 다 기본 인증이 없다. install_risk medium, 근거 one-run. [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[agentshield]] — MCP 설정 문자열을 정적으로 훑는 검사기다(agent-safety). 서버를 만들거나 연결하는 도구가 아니고 `@latest` 패키지도 놓쳤다. guides/agent-safety.md. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[page-agent]] — MCP 없이 페이지 안에서 OpenAI 호환 API를 직접 부르는 도우미다(llm-app). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[headroom]] — MCP 서버가 있지만 도구 결과 압축 도구다(context-cost). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[orca]], [[openagents]] — 여러 에이전트 운영 도구다. OpenAgents MCP 서버는 문서로만 봤고 승인·공개 터널 도구가 들어 있다. guides/agent-ops.md. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[ecc]], [[gstack]], [[superpowers]] — 개발 절차·QA 스킬 묶음이다. MCP 연결과 무관하다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[shadcn-skills]] — shadcn MCP 서버는 컴포넌트 레지스트리용이다(framework-skills, ui-design). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[promptfoo]] — `promptfoo mcp` 명령이 있지만 실행하지 않았고, LLM 출력 평가 도구다(llm-app). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[claude-mem]], [[deja-vu]], [[ai-memory]], [[beads]] — 세션 기억·작업 그래프 도구다(context-cost, agent-ops). MCP는 붙이는 길일 뿐이고(도구 수·정의 크기는 [[mcp]]의 Agent memory servers) guides/context-cost.md에서 고른다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-beads | as-of: 2026-12-04]
- [[mem0]], [[cognee]], [[openviking]], [[letta]] — 메모리 플랫폼이다(context-cost, llm-app, agent-ops). MCP는 붙이는 길의 하나일 뿐이고 guides/context-cost.md에서 고른다. [source: 2026-12-04-mem0 | as-of: 2026-12-04] [source: 2026-12-04-cognee | as-of: 2026-12-04] [source: 2026-12-04-openviking | as-of: 2026-12-04] [source: 2026-12-04-letta | as-of: 2026-12-04]

## Avoid or be careful

- `npx -y`, 버전 없는 패키지, `@latest`, env에 하드코딩한 토큰을 피한다. 토큰을 `${VAR}` 참조로 바꿔도 서드파티 서버 프로세스에 넘어간다(AgentShield 결과). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 인증 없는 HTTP 서버와 전체 인터페이스 바인딩: qmd `--host 0.0.0.0`이면 Host 검사가 꺼짐([[cautions-medium]] 106번), Mastra dev가 `*:<port>`에 열림(36번), Mastra 내장 `call_agent`가 모든 에이전트를 부름(40번). 루프백이라도 같은 맥의 프로세스는 공격면이다(78번). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 서버 `instructions`와 도구 결과는 모델 공급자로 간다: Bifrost 자동 주입([[cautions-medium]] 73번), rea README도 도구 결과는 모델 제공자의 데이터 정책을 따른다고 적는다. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01]
- 브라우저 서버의 노출: 브라우저 내용 전체와 `evaluate_script`([[cautions]] 2번), 트레이스 URL의 CrUX 전송(20번), 사용 통계([[cautions-medium]] 103번). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 쓰기·실행 도구를 내는 서버: Open Design은 README의 "Read-only by default"와 달리 쓰기 도구 10개를 낸다([[cautions-medium]] 59번, 코드), OpenAgents `tunnel_expose`는 로컬 포트를 공개 URL로 연다(60번), fast-anything `fast_scan`은 받은 명령을 그대로 실행한다. 쓰기 도구는 ask로 둔다. [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 서버 스킬: 지침을 서버가 언제든 바꾼다([[cautions-medium]] 46번), digest 검증은 보안 경계가 아니다(47번). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 사용자 범위에 등록하는 setup: craft-anything·rea·open-design([[cautions-medium]] 109·110·111번). dry-run과 가짜 HOME으로 먼저 본다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01]
- 도구 정의 토큰 수치를 "매 세션 이만큼"으로 옮기지 않는다: 2026-12-01~02 측정이고 2026-12-04 Fieldbook 평가에서 지연 로딩하는 지금 호스트 동작과 어긋난다고 지적됐다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 브라우저·테스트 MCP의 기본값: init-agents의 `.mcp.json`은 `--headless` 없이 테스트 러너 MCP를 띄워 `CI`가 없으면 보이는 창이 뜨고, Playwright MCP는 설치된 Chrome 채널·로그인이 남는 디스크 프로필이 기본이다([[cautions-low-2]] 416번, `--headless`, `--isolated`). 테스트 러너 MCP 세션은 프로젝트에 `.playwright-mcp/`를 남긴다(417번). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- [[storybook]] MCP는 개발 서버에 붙어 돌고, 개발 서버가 떠 있는 동안 `~/.storybook/instances/<uuid>.json`에 접속 토큰이 남으며([[cautions-low-2]] 408번) MCP `test-run`이 띄운 Vitest가 포트 23315를 잡아 다른 프로젝트 테스트를 막았다(407번). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 메모리 MCP 서버의 노출: [[mempalace]] `mempalace serve`는 루프백에서 토큰 없이 drawer 원문을 내주고([[cautions-medium-2]] 188번), [[engram]] 플러그인이 띄운 `engram serve`는 인증 없이 DB 전체를 내줬다(197번). `mempalace_status` 결과와 engram 훅은 에이전트에게 행동 지시를 싣는다. [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]
- 인증 없는 메모리 MCP 서버: [[graphiti]] 참고 MCP 서버는 인증이 없어 내 맥 안에서만 쓴다([[cautions]] 35번). [[hindsight]]는 기본 바인딩 `0.0.0.0`에 삭제 도구까지 인증 없이 연다(30번, `HINDSIGHT_API_HOST=127.0.0.1`, `HINDSIGHT_API_MCP_AUTH_TOKEN`). [source: 2026-12-04-graphiti | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Compared on the same bench

- 같은 방법(`tools/list` → 모델용 JSON → `o200k_base`)으로 잰 도구 정의: rea 274개 82,922, Astryx 56개 21,200, Mastra 내장 44개 17,558, chrome-devtools-mcp 33개 6,892, qmd 5개 2,745토큰. 이름+첫 문장 목록은 4.2~9.0%였고 TypeScript 변환은 rea만 −12%, 나머지는 +22~42%였다(2026-12-02, 1회). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 같은 다섯 서버의 도구 412개 중 `outputSchema`가 있는 것은 Mastra의 1개뿐이었다. 만드는 서버에는 출력 스키마를 달 만하다(추정). [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Not covered

- OpenAPI → MCP 변환기(FastMCP 등)와 SDK 생성기의 MCP 출력을 써 보지 않았다. 일반 지식·웹 검색으로 보완한다.
- GitHub·Atlassian 같은 벤더 공식 원격 서버, MCP 레지스트리, MCP 게이트웨이 제품을 비교하지 않았다. 일반 지식·웹 검색으로 보완한다.
- 원격 서버의 OAuth 흐름, 토큰 패스스루 금지, audience 검증, 토큰 교환을 실험하지 않았다. 모든 서버를 로컬·루프백에서만 띄웠다. 일반 지식·웹 검색으로 보완한다.
- 서버를 실제 Claude Code·Codex에 등록해 도구 선택 정확도와 세션 비용을 잰 적이 없다(흉내 세션이 셸·HTTP 다리로 Storybook MCP와 Playwright 테스트 러너 MCP를 부른 비교만 1회씩 있다). Python SDK·FastMCP도 쓰지 않았다. 일반 지식·웹 검색으로 보완한다.
