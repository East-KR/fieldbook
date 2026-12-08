---
name: mcp
description: Model Context Protocol. 에이전트(클라이언트)가 서버의 도구 목록을 받아 호출하는 프로토콜. 위키에서 띄워 본 MCP 서버 열넷(chrome-devtools-mcp, astryx, qmd, mastra, diagram-design, craft-anything, fast-anything, rea, agentmemory, agentsview, headroom, bifrost 게이트웨이, Skills over MCP 실험 서버, shadcn CLI의 레지스트리 서버)의 전송 방식, 프로토콜 버전, 도구 수와 줄이는 법, 응답 모양, 승인·annotations, 등록 명령, 노출 범위, 도구 정의의 토큰 크기와 코드 모드, 서버가 스킬을 함께 보내는 확장(SEP-2640)과 2026-07-28 `server/discover`와, 여러 서버의 도구를 한 주소로 모으는 MCP 게이트웨이(Bifrost), 서버 앞에 서서 도구 설명 오염·인자 속 비밀값·결과 속 인젝션을 검사하는 MCP 래퍼(Pipelock)를 비교할 때 읽는다.
aliases: ["MCP", "Model Context Protocol", "모델 컨텍스트 프로토콜", "MCP 서버", "MCP server", "mcpServers", "MCP roots", "@modelcontextprotocol/sdk", "mcp-stdio", "Streamable HTTP", "protocolVersion", "2025-06-18", "2026-07-28", "tools/list_changed", "tool annotations", "readOnlyHint", "destructiveHint", "REA_MCP_TOOL_FAMILIES", "MCP_ALLOWED_HOSTS", "tools/list 크기", "MCP 게이트웨이", "MCP gateway", "AGENTMEMORY_TOOLS", "mcp_disable_auto_tool_inject", "MCP proxy", "MCP 프록시", "MCP 래퍼"]
metadata:
  type: protocol
  repo: none
  homepage: none
  license: none
  tags: [MCP, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-chrome-devtools-mcp, 2026-12-01-astryx, 2026-12-01-qmd, 2026-12-01-a2ui, 2026-12-01-modern-web-guidance-src, 2026-12-01-mastra, 2026-12-01-diagram-design, 2026-12-01-craft-anything, 2026-12-01-understand-anything, 2026-12-01-page-agent, 2026-12-01-fast-anything, 2026-12-01-rea, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-headroom, 2026-12-01-bifrost, 2026-12-01-promptfoo, 2026-12-01-pipelock, 2026-12-01-knowledge-work-plugins, 2026-12-01-ecc, 2026-12-01-paperclip, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-thinkrail, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode, 2026-12-04-shadcn-skills, 2026-12-04-ui-ux-pro-max, 2026-12-04-nextjs-skills, 2026-12-04-angular-skills, 2026-12-04-expo-skills, 2026-12-04-agent-browser, 2026-12-04-playwright-cli, 2026-12-04-dev-browser, 2026-12-04-storybook, 2026-12-04-playwright-test, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-engram, 2026-12-04-hindsight, 2026-12-04-cognee, 2026-12-04-graphiti, 2026-12-04-context7, 2026-12-04-leann, 2026-12-04-pageindex, 2026-12-08-mcpfs]
---

## Current picture

- 직접 띄워 본 MCP 서버는 열넷이다(was 열셋 until 2026-12-04, per 2026-12-04-shadcn-skills; 그 전에는 열둘 until 2026-12-02, per 2026-12-02-skills-over-mcp; 그 전에는 여덟 until 2026-12-01, per 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-headroom, 2026-12-01-bifrost; 그 전에는 여섯, per 2026-12-01-mastra, 2026-12-01-diagram-design, 2026-12-01-craft-anything): [[chrome-devtools-mcp]](33개), [[astryx]](56개), [[qmd]](5개), [[mastra]](내장 `/api/mcp` 44개, 골라 내놓는 `MCPServer`), [[diagram-design]](3개), [[craft-anything]](처음 31개, 전체 332개), [[fast-anything]](8개), [[rea]](274개, 계열을 고르면 35~73개), [[agentmemory]](48개), [[agentsview]](읽기 전용 23개), [[headroom]](3개), [[bifrost]] `/mcp` 게이트웨이(붙인 서버 도구 중 가상 키가 허용한 것만), [[skills-over-mcp]] 글이 MCP TypeScript SDK 2.4.0으로 만든 실험 서버 fe-screen-compare(도구 1개 + 스킬 1개), [[shadcn-skills]] 글의 shadcn MCP 서버(`npx -y shadcn@4.24.0 mcp`, 레지스트리 도구 7개). 모두 실제 에이전트에 등록하지 않고 스크립트 클라이언트·curl·MCP Inspector CLI로 initialize(또는 `server/discover`)와 목록을 확인했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 전송: 열하나는 stdio가 기본이다(was 열 until 2026-12-04, per 2026-12-04-shadcn-skills; 그 전에는 일곱 until 2026-12-01, per 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-headroom). [[mastra]]와 [[bifrost]] `/mcp`는 HTTP(Streamable HTTP, mastra 응답은 SSE `event: message` 한 줄)만 쓰고, [[qmd]]와 [[rea]]는 `--http`로, [[agentmemory]]는 `POST /agentmemory/mcp`로, [[headroom]]은 `--transport http`(기본 127.0.0.1:8788)로, [[agentsview]]는 `--http`로 HTTP도 연다. rea HTTP는 기본 `127.0.0.1` 바인딩이고 다른 `Host` 헤더 요청은 403이었다. agentmemory HTTP와 bifrost `/mcp`는 토큰(가상 키) 없이 401이었다. [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 프로토콜 버전: 대부분 `2025-06-18`로 답했다. 위키에서 처음 만난 `2026-07-28` 개정판은 [[mastra]] `MCPServer`가 요구했고 `2025-06-18`을 `Unsupported protocol version`(-32022)으로 거절했다. 같은 서버의 내장 `/api/mcp`는 `2025-06-18`로 답했다. [[fast-anything]], [[agentmemory]], [[agentsview]], [[headroom]], [[bifrost]] 게이트웨이도 `2025-06-18`이었다. agentmemory README는 HTTP 경로가 `2026-07-28` 무상태 요청과 `2025-03-26`~`2025-11-25` initialize를 같은 경로에서 받는다고 적는다. 2026-07-28 방식에는 `initialize`가 없다: [[skills-over-mcp]] 실험 서버는 첫 요청 `server/discover`에 `supportedVersions`·`capabilities.extensions`·`instructions`를 돌려줬고 이후 모든 요청이 `_meta`에 개정판과 클라이언트 정보를 실었다(같은 서버가 2025-11-25 `initialize`에도 답함). [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 도구 정의는 매 세션 컨텍스트에 올라간다. 줄이는 법이 서버마다 다르다: [[chrome-devtools-mcp]] `--slim`(문서), [[craft-anything]]는 Essentials 31개만 먼저 보여 주고 `enable_toolset`으로 늘리며 `notifications/tools/list_changed`를 보낸다, [[mastra]]는 내장 서버 대신 `MCPServer`로 고른 것만 내놓는다, [[rea]]는 서버 시작 때 환경변수 `REA_MCP_TOOL_FAMILIES`로 계열을 고른다(274개 → `application` 35개). [[agentmemory]]는 서버 쪽 `AGENTMEMORY_TOOLS=core`(9개, README), [[bifrost]]는 가상 키의 `mcp_configs`로 내보낼 도구를 고른다. 코드 모드([[code-mode]])는 도구 정의 대신 코드 실행 도구를 준다: Cloudflare `search()`·`execute()` 두 도구(약 1,000토큰, Cloudflare 글), MCP server portals의 `code` 도구 하나(기본 켜짐, `?codemode=search_and_execute`). TypeScript로 바꾸는 것만으로는 줄지 않았다. [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 도구 정의 크기: [[rea]]의 `tools/list`는 `{"tools":…}` UTF-8로 412,649바이트(도구 274개, rea 7.0.0 재실행 518ms)로 위키에서 한 번에 받은 목록 가운데 가장 크다. 2026-12-01 rea 글의 412,622는 도구 배열 문자열 길이였다. 모델용 JSON(이름·설명·입력 스키마) 토큰(`o200k_base`)은 rea 82,922, [[astryx]] 21,200, [[mastra]] 내장 17,558, [[chrome-devtools-mcp]] 6,892, [[qmd]] 2,745다. 전체 도구 수는 [[craft-anything]](332개)가 더 많지만 처음 `tools/list`에는 31개만 보인다. [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 출력 스키마는 드물다: 다섯 서버(rea, mastra, chrome-devtools-mcp, qmd, astryx) 도구 412개 중 `outputSchema`가 있는 도구는 Mastra의 1개뿐이었다. 코드 모드 생성기에서 출력 타입이 `unknown`이 되는 이유다([[code-mode]]). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 서버가 스킬을 같이 보내는 공식 확장 `io.modelcontextprotocol/skills`(SEP-2640, Final 2026-09-13): 스킬 파일을 리소스(`skill://<skill-path>/<file-path>`)로 내고 `skills/list`·`skills/get`·(선택) `resources/directory/read`를 더한다. Claude Code는 공개 베타로 받는다(문서). 프로토콜 수준에서 직접 주고받았고 자세한 것은 [[skills-over-mcp]]. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- MCP를 파일 시스템으로: [[mcpfs]](OpenAI, 리눅스 전용 데모)는 MCP 서버를 읽기 전용으로 마운트해 도구를 `--help`가 붙은 실행 파일, 리소스·스킬을 `cat`으로 여는 파일로 바꾼다. 서버 7개·도구 422개를 마운트하자 모델용 JSON 133,240토큰 대 `ls tools` 1,865토큰, `--help` 하나 394토큰이었고, 처음 보는 Sonnet 에이전트가 셸 명령 7개로 문서 질문에 답했다(1회). 실행 권한이 곧 데몬의 MCP 자격 증명 사용 권한이고 요청마다 5초 제한이 있다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 응답 모양: 마크다운 텍스트([[chrome-devtools-mcp]]), CLI `--json` 봉투([[astryx]]), `id`·`confidence`·`coverage`·`limitations`가 붙은 evidence 레코드([[craft-anything]], 같은 계열로 [[rea]]의 Evidence 레코드), base64 PNG image 콘텐츠([[diagram-design]] `render`). 컨텍스트를 아끼는 모양도 있다: [[agentmemory]] `memory_smart_search`는 제목·`obsId`만 주고 `expandIds`로 본문을 다시 받게 하고, [[headroom]] `headroom_retrieve`는 압축 때 버린 원본 전체를 돌려준다([[context-compression]]). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 위험한 도구 다루기: [[craft-anything]]는 `--allow-run` 없으면 `consent_required`를 돌려 클라이언트 승인에 맡기고, [[diagram-design]]은 도구마다 `readOnlyHint`·`destructiveHint` annotations를 단다. 반대로 [[fast-anything]] `fast_scan`은 받은 `command` 배열을 그대로 실행한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 등록 명령(`claude mcp add ...`, `mcpServers` JSON, `setup --dry-run`)은 모두 문서에서 옮겼거나 dry-run만 했다. 모음은 [[claude-code]]에 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- MCP 없이 붙는 도구도 있다: [[modern-web-guidance]](CLI와 스킬), [[page-agent]](페이지 안에서 OpenAI 호환 API를 직접 부름). [[understand-anything]]의 MCP 서버는 돌려 보지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 가장 중요한 주의점은 서버가 넘기는 범위다. [[chrome-devtools-mcp]]는 브라우저 내용 전체를 노출하고, [[qmd]] HTTP 서버와 [[mastra]] dev 내장 서버에는 인증이 없으며, [[mastra]] `call_agent`는 등록된 모든 에이전트를 부른다. 순위는 [[cautions]]에 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- MCP 게이트웨이: [[bifrost]]는 MCP 클라이언트로 stdio 서버에 붙어 도구를 `<클라이언트>-<도구>` 이름으로 LLM 요청에 자동 주입하고, 같은 도구를 `/mcp` 한 주소로 다시 내보낸다. 허용한 도구가 있는 가상 키의 요청에는 질문과 상관없이 도구 정의와 서버 `instructions`가 붙어 모델 공급자에게 갔다([[llm-gateway]]). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 새로 본 노출 범위: [[headroom]] `headroom_retrieve(hash)`는 다른 프로세스가 저장한 원본 tool 결과까지 꺼냈고, [[agentmemory]]는 REST·MCP HTTP가 토큰을 요구해도 뷰어 포트가 같은 맥의 요청에 세션 전체를 내줬다. [[agentsview]] 도구 23개는 읽기 전용이다. [[promptfoo]]에도 `promptfoo mcp` 명령이 있지만 실행하지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- MCP 래퍼: [[pipelock]] `mcp proxy`는 MCP 서버가 아니라 stdio 서버 앞에 서는 프록시다. 오염시킨 가짜 서버로 도구 설명 오염, 설명 변경(rug pull), 인자 속 비밀값, 결과 속 인젝션을 잡는 것을 봤고, 한국어로 쓴 오염 설명은 놓쳤다. 기본값은 도구 설명을 경고만 한다([[prompt-injection]]). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 플러그인이 원격 MCP 서버를 한꺼번에 등록한다: [[knowledge-work-plugins]] `.mcp.json` 22개 합계 http 185 + stdio 1(sales 23, small-business 35). `"url": ""`인 서버는 이름이 커넥터 디렉터리 항목과 같으면 연결되고, `oauth`(`clientId`, `callbackPort`)는 Slack에만 있다. 서버는 띄우지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- MCP 설정 정적 검사: [[agentshield]]는 env 하드코딩 비밀값(critical), `npx -y`(medium), 버전 없는 패키지(medium)를 잡지만 `@latest`는 지적하지 않았고, `--fix` 뒤 `${VAR}` 참조로 바꾸면 "forwards host secret"(medium)을 새로 낸다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 문서·코드로만 본 서버(띄우지 않음): [[open-design]] `od mcp`(상태 없는 stdio 서버, 모든 호출을 로컬 데몬 HTTP로, 도구 22개 = 읽기 12·쓰기 10)와 [[openagents]] `openagents-workspace`(`agn mcp-server`, 승인·터널 도구 포함). CONFLICT(README 대 코드, 같은 원문 안): Open Design README는 MCP를 "Read-only by default"라 하고 코드는 쓰기 도구 10개를 낸다(Security, [[open-design]]). [[thinkrail]]은 레포가 정의한 MCP 서버를 항목별 승인 뒤에만 켠다. [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 위 열넷과 따로, 2026-12-04 메모리 묶음에서 메모리 서버 다섯의 도구 목록을 받아 봤다. 도구 수와 정의 크기가 크게 갈린다: [[deja-vu]] 도구 1개(모드 8개) 2,340자, [[claude-mem]] 21개 16,808자, [[engram]] 27개 34,015바이트, [[mempalace]] 47개 37,082바이트(light 3개 10,239바이트), [[ai-memory]] 27개 89,240바이트(core 프로필 8개, 문서). 단위(자·바이트)는 원문대로이고 같은 방법으로 잰 것은 아니다. 자세한 것은 Agent memory servers. [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 메모리 플랫폼 묶음(2026-12-04)에서 둘을 더 받아 봤다: [[hindsight]]는 bank마다 streamable HTTP `/mcp/<bank>/`에 도구 36개·정의 68,069자, [[graphiti]] 참고 서버는 도구 13개·`tools/list` 27,851바이트다. 둘 다 기본 인증이 없고 삭제 도구가 포함된다([[cautions]] 30·35번). 자세한 것은 Agent memory servers. [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04]

다른 섹션: Browser automation servers vs CLIs(Playwright MCP·agent-browser·dev-browser), Framework dev servers and CLIs(Next.js `/_next/mcp`, `ng mcp`, Expo MCP), Servers compared, chrome-devtools-mcp server, astryx server, qmd server, mastra servers, diagram-design server, craft-anything server, fast-anything server, rea server, agentmemory server, agentsview server, headroom server, bifrost gateway, Agent memory servers(claude-mem·mempalace·deja-vu·ai-memory·engram), Skills extension and 2026-07-28, Tool definition size and code mode, Registering in an agent, Other tools and MCP, Security, Related.

## Servers compared

| 서버 | 띄운 명령 | 전송 | 버전 | 도구 수 | 확인 방법 | 원문 |
| --- | --- | --- | --- | --- | --- | --- |
| [[chrome-devtools-mcp]] | `npx chrome-devtools-mcp --headless=true --isolated=true ...` | stdio | - | 33 (`--slim` 3, 문서 기준) | MCP SDK `StdioClientTransport` 스크립트 | 2026-12-01-chrome-devtools-mcp |
| [[astryx]] | `npx astryx mcp` (`--docs-only` 가능) | stdio, 호스팅은 Streamable HTTP(미실행) | - | 56 | Python 스크립트로 initialize, tools/list, tools/call(search) | 2026-12-01-astryx |
| [[qmd]] | `qmd mcp`, `qmd mcp --http --port 5450` | stdio, HTTP `/mcp` | 2025-06-18 | 5 | Python 스크립트로 initialize, tools/list, status. HTTP는 curl | 2026-12-01-qmd |
| [[mastra]] 내장 | `mastra dev` + `@mastra/mcp` → `/api/mcp` | Streamable HTTP(SSE) | 2025-06-18 | 44 | curl로 initialize, tools/list, tools/call | 2026-12-01-mastra |
| [[mastra]] `MCPServer` | `mcpServers`에 등록 → `/api/mcp/<id>/mcp` | Streamable HTTP | 2026-07-28만 | 고른 것만 | curl(거절 확인), `MCPClient` | 2026-12-01-mastra |
| [[diagram-design]] | `python3 scripts/mcp_server.py` | stdio | 2025-06-18 | 3 | 스크립트 클라이언트로 initialize, tools/list, tools/call | 2026-12-01-diagram-design |
| [[craft-anything]] | `craft-anything-cli mcp` (`--allow-run`, `--deep`) | stdio | 2025-06-18 | 31 → 40(browser 켬), 전체 332 | 스크립트 클라이언트, `doctor` 자체 시험 | 2026-12-01-craft-anything |
| [[fast-anything]] | `fast-anything mcp` | stdio(네트워크 포트 없음) | 2025-06-18 | 8 | 스크립트로 initialize, tools/list, `fast_status` | 2026-12-01-fast-anything |
| [[rea]] | `npx rea-agents mcp`, `rea mcp --http --port 5620` | stdio, Streamable HTTP(기본 127.0.0.1) | - | 274 (`REA_MCP_TOOL_FAMILIES`로 35~73) | MCP SDK 클라이언트로 initialize, tools/list, tools/call 2개 | 2026-12-01-rea |
| [[understand-anything]] | `@understand-anything/mcp`(README) | stdio(README) | - | status/search/explain/diff/onboard/dashboard(README) | 빌드·실행 안 함 | 2026-12-01-understand-anything |
| [[agentmemory]] | `agentmemory mcp`(또는 `npx -y @agentmemory/mcp`), HTTP `POST /agentmemory/mcp` | stdio, Streamable HTTP(Bearer, 127.0.0.1) | 2025-06-18 | 48 (README 54, `memory_slot_*` 6개는 `AGENTMEMORY_SLOTS=true`일 때만, `AGENTMEMORY_TOOLS=core`면 9, 서버가 없으면 shim 대체 7) | 스크립트로 initialize, tools/list, `memory_recall`. HTTP는 토큰 없이 401 | 2026-12-01-agentmemory |
| [[agentsview]] | `agentsview mcp` (`--profile memory`, `--http <주소>`) | stdio 기본, StreamableHTTP 가능 | 2025-06-18 | 23(읽기 전용) | 파이썬 스크립트로 tools/list, `search_content`·`get_usage_summary` 호출 | 2026-12-01-agentsview |
| [[headroom]] | `headroom mcp serve` (`--transport http`면 127.0.0.1:8788 `/mcp`) | stdio, Streamable HTTP | 2025-06-18 | 3 | initialize, tools/list, tools/call 3개, stdin을 닫자 exit 0 | 2026-12-01-headroom |
| [[bifrost]] 게이트웨이 | `bifrost-http -app-dir … -host 127.0.0.1 -port 5640` → `/mcp` | Streamable HTTP(`mcp-session-id` 헤더) | 2025-06-18 | 붙인 서버 도구 중 가상 키가 허용한 것만(시험 1개 `orders-get_order_status`) | curl로 initialize, tools/list, tools/call. 가상 키 없으면 401 | 2026-12-01-bifrost |
| fe-screen-compare(실험, [[skills-over-mcp]]) | `node server.mjs`(SDK 2.4.0 `serveStdio`) | stdio | 2026-07-28(`server/discover`), 2025-11-25(`initialize`) 둘 다 | 1 + 스킬 1 | SDK `SkillsClient`, MCP Inspector CLI 2.17.0 | 2026-12-02-skills-over-mcp |
| [[shadcn-skills]] (shadcn CLI) | `npx -y shadcn@4.24.0 mcp`(`shadcn mcp init`은 `.mcp.json`을 씀) | stdio | - | 7(레지스트리 도구만: `get_project_registries`, `list_items_in_registries`, `search_items_in_registries`, `view_items_in_registries`, `get_item_examples_from_registries`, `get_add_command_for_items`, `get_audit_checklist`) | 스크립트로 initialize, tools/list, tools/call. 스킬 문서의 `shadcn:` 접두어 이름으로 부르면 `-32602 … not found` | 2026-12-04-shadcn-skills |
| [[claude-mem]] | `plugin/scripts/mcp-server.cjs`(플러그인이 등록) | stdio | - | 21(README가 소개하는 것은 3개) | 가짜 HOME의 워커에 붙여 도구 목록과 `search`·`timeline`·`get_observations` | 2026-12-04-claude-mem |
| [[mempalace]] | `mempalace-mcp`, `mempalace-light-mcp`, `mempalace serve`(HTTP) | stdio, HTTP | - | 47(light 3, `--read-only` 25) | `tools/list` 스키마 크기, `mempalace_search`·`mempalace_status` 호출 | 2026-12-04-mempalace |
| [[deja-vu]] | `deja mcp` | stdio | 2024-11-05 | 1(`deja`, 모드 8개) | `tools/list`와 recall 응답 | 2026-12-04-deja-vu |
| [[ai-memory]] | 서버의 `/mcp`(Bearer), stdio도 있음 | Streamable HTTP, stdio | - | 27(`--tool-profile core` 8, 문서) | `ai-memory call` 목록 JSON, 토큰 없이 `/mcp` 401 | 2026-12-04-ai-memory |
| [[engram]] | `engram mcp`(`--tools=agent`) | stdio | 2025-06-18 | 27(agent 23, admin 6) | JSON-RPC를 한 줄씩 보내는 스크립트 | 2026-12-04-engram |

## chrome-devtools-mcp server

- [[chrome-devtools-mcp]]는 stdio로 띄우는 MCP 서버다. 클라이언트는 `StdioClientTransport`로 `npx chrome-devtools-mcp ...`를 실행하고 `client.listTools()`로 도구 33개를 받았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 클라이언트 쪽 SDK는 `@modelcontextprotocol/sdk` 1.32.2였고, 설치된 96개 패키지는 대부분 SDK 쪽이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 클라이언트가 MCP roots(`ListRootsRequestSchema` 핸들러)로 작업 폴더를 알리면 서버가 그 폴더에 파일(스크린샷, 트레이스)을 저장한다. 알리지 않으면 OS 임시 폴더에만 쓸 수 있고 `--filesystemRoot`로 대신할 수 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 도구 정의 33개가 매 세션 컨텍스트에 올라간다. 간단한 작업은 `--slim`(도구 3개)이나 카테고리 끄기로 줄일 수 있다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- `--slim`과 카테고리 끄기는 문서와 도구 설명 기준이고 실행하지 않았다. 정확한 플래그 이름과 절감량은 미확인이다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 서버 응답은 사람이 읽는 마크다운 텍스트이고 길 수 있다(성능 트레이스 122줄, 그중 56줄은 에이전트용 안내문). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## astryx server

- [[astryx]]의 `npx astryx mcp`는 CLI 명령을 stdio MCP 도구로 내놓는다. initialize, tools/list, tools/call(search)을 직접 확인했고 서버 `astryx` 0.7.17, 도구 56개였다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `astryx mcp`는 명령을 실행할 수 없는 AI 도구를 위해 CLI 명령을 MCP 도구로 내준다는 것이 원문의 설명이다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Astryx 도구 이름은 CLI 명령을 옮긴 것(`theme build`는 `theme_build`)이고 응답은 CLI `--json`과 같은 `{apiVersion, type, data, meta}` 봉투다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- tools/call `search`에 "data table pagination"을 넣으니 `matchCount` 347, 첫 결과는 `Pagination`이고 import 경로와 다음에 칠 명령(`astryx component Pagination`)이 붙어 왔다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `astryx mcp --docs-only`는 문서 읽기 명령만 내준다. 호스팅 MCP `https://astryx.atmeta.com/mcp`는 최신 릴리스 문서 읽기 도구만 Streamable HTTP로 제공한다(코드만 읽음). [source: 2026-12-01-astryx | as-of: 2026-12-01]

## qmd server

- [[qmd]]는 `qmd mcp`로 stdio MCP 서버를 제공하고 initialize 응답이 `qmd 2.9.0`, protocol `2025-06-18`이었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd MCP 도구는 5개: `query`, `get`, `multi_get`, `status`, `metadata`. `query`는 자유 문장(`query`)이나 구조화 질의(`searches`) 중 하나를 받는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd는 `qmd mcp --http --port 5450`으로 HTTP 전송도 제공한다. 엔드포인트는 `/mcp`, MCP 없이 쓰는 `/query`, `/health`. 모델이 메모리에 남아 여러 클라이언트가 서버 하나를 같이 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd HTTP 서버 로그에서 `tools/list`는 18ms, 첫 `/query`는 3556ms(모델 로딩), 이후 재정렬 포함 질의는 2140ms였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## mastra servers

- [[mastra]]는 MCP 서버를 두 방식으로 내놓는다. `@mastra/mcp`를 설치하면 `mastra dev`에 내장 `/api/mcp`가 생겨 등록된 에이전트·워크플로·도구를 모두 내놓고(도구 44개: 에이전트 3, 워크플로 6, 도구 9, 메모리 9, 관측 17), `new MCPServer({...})`를 `mcpServers`에 등록하면 고른 것만 `/api/mcp/<id>/mcp`에 내놓는다. 둘 다 curl·`MCPClient`로 initialize/tools/list/tools/call까지 확인했다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[mastra]]의 `MCPServer`는 `protocolVersion` 2025-06-18을 `Unsupported protocol version`(-32022, `supported: ["2026-07-28"]`)으로 거절했고, 2026-07-28은 요청마다 `_meta` 봉투를 요구했다. 같은 서버의 내장 `/api/mcp`는 2025-06-18로 응답했다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (추정) 2026-07-28을 지원하지 않는 클라이언트는 `MCPServer`에 붙지 못할 수 있다. 실제 클라이언트로는 확인하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[mastra]] 내장 MCP 엔드포인트는 Streamable HTTP이고 응답은 SSE(`event: message`) 한 줄이었다. dev에서는 인증 없이 열리지만 Host 헤더를 검사해 LAN IP 요청을 `Invalid Host`(403)로 막았다. 운영 빌드에서는 `server.auth`가 있을 때만 열린다(문서). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 도구 이름 규칙이 서버마다 다르다. [[mastra]] 내장 서버는 `tool_<id>`(`tool_normalize-phone`), `MCPServer`는 등록 키(`normalizePhoneTool`)와 워크플로 `run_<key>`를 쓰고, `MCPClient`는 서버 키를 앞에 붙인다(`form_normalizePhoneTool`). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[mastra]] 프레임워크는 `MCPClient`로 다른 MCP 서버의 도구를 쓰는 클라이언트 쪽도 갖고 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## diagram-design server

- [[diagram-design]]은 스킬 안에 stdio MCP 서버(`scripts/mcp_server.py`, 도구 3개 `check`/`render`/`export`)를 넣어 둔다. 스크립트 클라이언트로 initialize(`2025-06-18`), tools/list, tools/call까지 확인했다. check 11~27ms, render 1,581ms(PNG를 base64 image 콘텐츠로 반환). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 도구 annotations를 꼼꼼히 다는 서버 예: [[diagram-design]]의 `check`는 readOnlyHint true·openWorldHint false, `render`는 readOnlyHint true·openWorldHint true, `export`는 destructiveHint true. `instructions`에 "check → 고치기 → 0건까지 반복 → render" 순서를 적어 둔다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 그림을 그리는 서버가 아니라 이미 쓴 HTML을 검사·렌더링·내보내는 서버다. `.html`이 아닌 경로는 `isError=True`로 거절한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## craft-anything server

- [[craft-anything]] `craft-anything-cli mcp`(stdio, protocol 2025-06-18). 처음 `tools/list`는 Essentials만 31개이고 `enable_toolset {"toolset": "browser"}` 뒤 40개, `notifications/tools/list_changed`를 보낸다. 전체 도구는 332개다. 스크립트 클라이언트로만 시험했고 에이전트 등록은 `setup --dry-run`으로만 확인했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 모든 도구가 CLI 하위 명령(`web-site-capture`)이자 MCP 도구(`web_site_capture`)다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 승인 처리: [[craft-anything]]는 페이지 스크립트를 실행하는 도구를 `--allow-run` 없이 부르면 `consent_required`를 돌려 클라이언트 승인에 맡긴다. 결과는 `id`, `confidence`, `coverage`, `limitations`가 붙은 evidence 레코드다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 같은 MCP 세션 안에서 `web_site_open`으로 연 페이지를 `web_site_capture`, `web_page_states_capture`가 이어 쓴다. 상태가 있는 세션형 도구다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## fast-anything server

- [[fast-anything]] `fast-anything mcp`는 stdio 전용(네트워크 포트 없음) JSON-RPC 서버로 protocol `2025-06-18`, serverInfo `fast-anything` 0.9.0으로 답했다. initialize → tools/list → `fast_status`까지 확인했고 클라이언트가 stdin을 닫자 exit 0. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 도구 8개가 CLI 명령과 하나씩 대응한다: `fast_scan`, `fast_port`, `fast_verify`, `fast_enable`, `fast_disable`, `fast_bench`, `fast_report`, `fast_status`. `fast_status`는 마지막 bench의 before/after/A/A 통계를 JSON으로 돌려줬다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast_scan`은 실행할 명령을 `command` 배열로 받아 그대로 실행하고, `fast_verify`는 `cargo build`(build.rs 실행)를 돌린다. 이 서버를 붙이면 에이전트가 명령을 실행할 통로가 하나 더 생긴다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## rea server

- [[rea]] `npx rea-agents mcp`(stdio)는 API 키 없이 떴다. 서버 `rea 7.0.0`, 연결 449ms, capabilities `completions, prompts, resources, tools`, 도구 274개(`tools/list` 412,622, 도구 배열 문자열 길이였고 UTF-8로는 412,649바이트, Tool definition size and code mode 참고), 프롬프트 6개. [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 도구 줄이기: 환경변수 `REA_MCP_TOOL_FAMILIES`(계열 ID 19개)로 서버 시작 때 고른다. `electron,application,artifact`는 73개(150,119바이트), `application`은 35개(66,879바이트). 잘못된 ID면 목록을 보여 주며 시작을 거부한다. 문서에 따르면 범위 밖 도구는 `tools/list`에서 빠지고 직접 호출하면 `Tool ... disabled` 오류다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 응답 모양: Evidence 레코드(`evidence_id`, 사실별 `authority`·`confidence`·위치, `limitations`, `unknowns`). 예산을 넘으면 요약과 `inspect_analysis_view` 다음 호출을 돌려준다. [[craft-anything]]의 evidence·coverage·limitations 레코드와 같은 계열이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- MCP 입력 경로는 절대 경로여야 한다. `audit_release_exposure` 486ms, `analyze_javascript_application`(ASAR, summary) 325ms. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 전송: `rea mcp --http --port 5620`은 기본으로 `127.0.0.1`에만 열렸고(`"msg":"MCP transport listening"`), `Host: evil.example` 요청은 403이었다. 루프백 밖은 `--allowed-hosts`/`MCP_ALLOWED_HOSTS`가 필요하고 한 번에 클라이언트 하나만 받는다(문서). [source: 2026-12-01-rea | as-of: 2026-12-01]

## agentmemory server

- [[agentmemory]] `agentmemory mcp`(stdio, 또는 `npx -y @agentmemory/mcp`)는 실행 중인 서버에 붙으면 전체 도구를, 서버가 없으면 7개 로컬 대체 도구를 내놓는다(README). 이번에는 server `agentmemory 0.9.34`, protocol `2025-06-18`, 도구 48개, initialize→tools/list→`memory_recall` 0.4초였다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- Streamable HTTP는 `POST http://localhost:<rest>/agentmemory/mcp`에 Bearer 토큰을 준다. 같은 48개이고 토큰이 없으면 `401 Unauthorized`(`www-authenticate: Bearer realm="agentmemory"`)였다. README에 따르면 이 경로는 세션 ID를 주지 않고 `2026-07-28` 무상태 요청과 `2025-03-26`~`2025-11-25` initialize를 같은 경로에서 받는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 도구 줄이기: `AGENTMEMORY_TOOLS=core`(핵심 9개)는 서버 쪽 플래그라 shim의 env에 넣으면 효과가 없다(README). README의 54개와 이번 48개의 차이는 `AGENTMEMORY_SLOTS=true`일 때만 나오는 `memory_slot_*` 6개다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 대표 도구: `memory_recall`(본문까지), `memory_smart_search`(제목·`obsId`만 돌려주고 `expandIds`로 본문을 다시 받는 compact 방식), `memory_save`, `memory_sessions`, `memory_graph_query`, `memory_governance_delete`. 이번 질의에서 두 검색의 건수·순위는 같았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## agentsview server

- [[agentsview]] `agentsview mcp`는 stdio가 기본이고 `--http <주소>`로 StreamableHTTP도 연다(도움말상 포트만 주면 루프백). 같은 세션 DB를 읽는 읽기 전용 도구 23개(`search_content`, `search_sessions`, `get_usage_summary`, `get_recent_edits`, `get_quality_signals`, `query_recall` 등), `server: agentsview v0.49.1 | protocol 2025-06-18`. 도구 목록과 `search_content`·`get_usage_summary` 호출까지 했고 에이전트에 붙이지는 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- `search_content`는 `pattern` 인자를 받고 기본 `effective_mode: "substring"`이다. 사용자 메시지 하나 이하인 one-shot 세션과 지금 진행 중인 세션은 기본 제외하고, 돈은 `{"microdollars": …}` 정수로 준다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- `--profile memory`는 대화 기억용 도구만 내놓는다. (아이디어) Claude Code·Codex에 붙여 지난 세션의 결정을 근거와 함께 인용하게 한다([[agent-memory]]). 붙이는 `agentsview agent setup`은 에이전트 설정을 바꿔 실행하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## headroom server

- [[headroom]] `headroom mcp serve`는 stdio가 기본이고 `--transport http`면 Streamable HTTP(도움말 예 `--host 127.0.0.1 --port 8788 --path /mcp`)다. serverInfo `headroom`, protocol `2025-06-18`, 도구 3개 `headroom_compress(content)`, `headroom_retrieve(hash)`, `headroom_stats()`. initialize → tools/list → tools/call 3개까지 확인했고 stdin을 닫자 exit 0. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `headroom_retrieve(hash)`는 `~/.headroom/ccr_store.db`에 남은 압축 전 원본 tool 결과를 통째로 돌려준다. 다른 프로세스(프록시, 라이브러리)가 저장한 hash도 꺼냈다(36,319자, `"source": "local"`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `headroom_compress`로 tsc 로그를 줄이면 압축 본문에는 hash 표시가 없지만 응답 JSON에 `"hash"`와 note가 따로 들어 있었다. 라이브러리·프록시 경로에는 같은 로그의 hash가 없었다([[context-compression]]). [source: 2026-12-01-headroom | as-of: 2026-12-01]

## bifrost gateway

- [[bifrost]]는 MCP 클라이언트로 stdio 서버(`config.json` `mcp.client_configs`, `connection_type: stdio`)에 붙었다(로그 `[Bifrost MCP] Connected to MCP server 'orders'`). 문서상 대시보드 인증이 없으면 stdio·루프백·사설망 HTTP MCP 서버는 관리 API로 등록할 수 없고 `config.json`으로만 넣는다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 도구는 `<클라이언트>-<도구>`(`orders-get_order_status`) 이름으로 바뀌어 LLM 요청에 자동 주입되고, 가상 키의 `mcp_configs`가 허용한 것만 들어간다. `tools_to_auto_execute`에 든 도구는 에이전트 모드로 Bifrost가 직접 실행해 결과를 붙이고 모델을 다시 부른다(요청 1회에 LLM 2회 + `tools/call` 1회, 기본 최대 깊이 10 `mcp_agent_depth`). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- MCP 게이트웨이 `/mcp`: `initialize`(serverInfo `bifrost` v2.7.0, `instructions`에 서버 안내문 합본, `mcp-session-id` 헤더), `tools/list`(가상 키가 허용한 도구만), `tools/call` 성공. 허용 안 한 도구는 `isError: true`, `… is not allowed for virtual key 'team-dev'`. 가상 키가 없으면 401 `virtual key required to access mcp server`. 요청에는 `accept: application/json, text/event-stream` 헤더를 줬다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 자동 주입은 MCP 도구를 허용한 가상 키의 요청 모두에 붙었다(부하 분산 요청 240/240). MCP 설정이 없는 가상 키의 요청에는 붙지 않았다. `mcp_disable_auto_tool_inject`로 끈다(문서, 시험 안 함). 게이트웨이 일반은 [[llm-gateway]]. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Framework dev servers and CLIs

- Next.js 16.5 `next dev` 내장 MCP `/_next/mcp`(streamable HTTP, 응답 SSE, 기본 켜짐 `experimental.mcpServer: true`): 도구 9개 `get_project_metadata`, `get_errors`, `get_page_metadata`, `get_logs`, `get_server_action_by_id`, `get_routes`, `get_request_insights`, `get_compilation_issues`, `compile_route`. `get_errors`는 브라우저 세션이 붙어야 값을 준다("No browser sessions connected"). 클라이언트 연결용 패키지는 `next-devtools-mcp`(등록은 하지 않음). 인증 없이 Origin만 검사한다([[cautions-medium-2]] 152번). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 스킬 없는 Next.js 세션도 `AGENTS.md`를 따라 번들 문서를 읽다 `/_next/mcp`를 스스로 찾아 불렀다([[agents-md]], 1회). [[nextjs-skills]] 스킬 문서의 도구 표(7개)는 실제 `tools/list`(9개)와 달랐다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- Angular CLI 22.3.0 `ng mcp`(stdio로 직접 JSON-RPC, 에이전트에 등록하지 않음): 도구 9개(`ai_tutor`, `get_best_practices`, `search_documentation`, `list_projects`, `onpush_zoneless_migration`, `run_target`, `devserver_start`, `devserver_stop`, `devserver_wait_for_build`), 리소스 `instructions://best-practices`. `--local-only`는 8개(`search_documentation`이 빠짐), `--read-only --local-only`는 `list_projects`, `get_best_practices`, `onpush_zoneless_migration`, `ai_tutor`, `devserver_wait_for_build`만 남는다. 숨은 `--experimental-tool`에는 실험 도구가 없었다. `list_projects`는 클라이언트 `roots/list` 응답이 필요하고 없으면 60초 뒤 "Request timed out"이다. `search_documentation`은 질의를 Algolia로 보낸다([[cautions-low-2]] 380번). `onpush_zoneless_migration`은 zone.js 없는 v22 앱에도 `ChangeDetectionStrategy.Eager`를 붙이라고 안내한다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `ng new --ai-config=<tool>`은 규칙 파일과 함께 MCP 설정 파일을 프로젝트에 만든다(`.mcp.json`, `.cursor/mcp.json`, `.gemini/settings.json`, `.codex/config.toml`, `.vscode/mcp.json`, [[cautions-low-2]] 381번). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- Expo MCP 서버(`https://mcp.expo.dev/mcp`, Streamable HTTP, OAuth): 문서에 따르면 `read_documentation`·`search_documentation`(유료 플랜), `build_*`, `workflow_*`, `simulator_*`, `automation_*`, `observe_*`, TestFlight·스토어 도구를 준다. 로컬 도구(`expo_router_sitemap`, `collect_app_logs`, 스크린샷)는 `expo-mcp` 개발 패키지와 `EXPO_UNSTABLE_MCP_SERVER=1 npx expo start`가 필요하다. expo 플러그인이 `.mcp.json`으로 자동 등록하고, skills CLI로 스킬만 깔면 따라오지 않는다. 계정이 필요해 붙이지 않았다(문서 기준). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 같은 팀이 스킬과 MCP 서버를 나눠 내는 사례가 셋째 묶음에서 늘었다: [[shadcn-skills]](레지스트리 도구 7개)에 이어 [[angular-skills]](angular.dev/ai/mcp: 스킬은 지침과 코딩 표준, MCP 서버는 실제로 실행하는 도구), [[expo-skills]](스킬은 방법, agent-cli는 로컬 실행, MCP는 계정에 묶인 원격 작업). [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[storybook]] `@storybook/addon-mcp`는 개발 서버 `/mcp`에 도구 8개(docs·stories·test·review)를 내놓고, `initialize` 응답의 `instructions`로 작업 절차(스킬 실행 순서)를 주며 각 단계에서 셸 명령(`npx storybook skills <id> --mcp`)을 읽게 하는 혼합형이다. 도구 설명·스키마 8개 합계 19,707바이트, 개발 서버가 떠 있어야 한다. 같은 새 화면 과제에서 같은 기능의 스킬(CLI) 쪽이 토큰·시간이 적었고(MCP 197.3초·90,451토큰 대 스킬 142.4초·76,119, 1회) 공식 문서도 스킬을 먼저 권한다. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Browser automation servers vs CLIs

- Playwright MCP(`@playwright/mcp` 0.0.86과 같은 playwright-core `1.66.0-alpha-2026-11-18` 내장 서버, `--headless --isolated`)의 기본 도구는 25개이고 `tools/list` 정의가 4,589토큰(21,199바이트, `o200k_base`)이다. 이 버전은 클릭 뒤 스냅숏을 파일로 빼고 링크만 주며 명시적 `browser_snapshot`만 응답에 싣는다. `browser_click` 인자는 `ref`가 아니라 `target`이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 같은 모달 흐름 10단계의 출력은 [[playwright-cli]] 3,296토큰 대 Playwright MCP 3,262토큰으로 같았다. "스킬 + CLI가 MCP보다 싸다"는 주장은 이 버전에서 도구 정의를 미리 싣는 몫(약 4.6천 토큰)으로 좁혀졌다. 같은 확인을 스크립트 한 번으로 하면 304토큰이었다([[code-mode]]). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[agent-browser]] `agent-browser mcp`: stdio, 프로토콜 2025-11-25 기본. `--tools core`(기본, 33개, 정의 JSON 29,399B) / `network` / `state` / `debug` 등 프로필, `--tools all` 64개, `mcp call <tool>`로 단발 호출. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[dev-browser]] 1.0.0 `dev-browser mcp`(stdio, 프로토콜 2025-06-18): 도구 5개(`dev_browser_run`(script, browser, headless, connect, timeout), `dev_browser_pages`, `dev_browser_browsers`, `dev_browser_stop`, `dev_browser_help`). 스크립트 한 덩어리를 받는 도구가 중심이라 [[code-mode]]와 같은 방향이고, 서버 플래그는 기본값일 뿐 모델이 호출마다 `connect`를 고를 수 있다([[cautions]] 26번). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 테스트 러너를 MCP로 내놓는 예: [[playwright-test]] `playwright run-test-mcp-server`(도움말에 없는 명령)는 브라우저 도구에 planner·generator·`test_run`·`test_debug`를 더해 도구 92개(14,407토큰)를 내놓고, `--port`로 Streamable HTTP(`/mcp`, `mcp-session-id`)와 SSE(`/sse`)를 연다. 같은 때 본 Playwright MCP(`@playwright/mcp` 0.0.86)는 기본 도구 25개 4,640토큰이고 보이는 창·설치된 Chrome 채널·디스크 프로필이 기본이다(코드, [[cautions-low-2]] 430번). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Agent memory servers

- [[claude-mem]]의 MCP 서버(stdio, `plugin/scripts/mcp-server.cjs`)는 README가 소개하는 3개(`search`, `timeline`, `get_observations`)가 아니라 21개 도구를 돌려줬고 정의 JSON은 16,808자였다. 코드 탐색(`smart_search`), 할 일 관리(`work_state_write`), 원본 도구 입출력 조회(`get_tool_uses`)가 함께 온다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[mempalace]] stdio 서버는 도구 47개에 `tools/list` 스키마가 37,082바이트다. 같은 패키지의 `mempalace-light-mcp`는 도구를 3개(`palace_query`, `palace_exec`, `palace_coordinate`)로 합쳐 10,239바이트다(72% 감소, 안내문 주장은 토큰 약 92% 감소). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[mempalace]] `mempalace_status` 도구 결과에는 "MemPalace Memory Protocol" 행동 지침 여섯 줄이 실려 온다. 도구 결과로 에이전트 행동을 지시하는 사례다([[prompt-injection]]). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[mempalace]] `mempalace serve`(HTTP MCP)는 루프백 바인드에서 토큰 없이 열리고, Host·Origin 검사(403)와 `--read-only`(도구 25개), `--token`(401)을 지원한다. [[cautions-medium-2]] 188번. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 도구 하나에 `mode` 인자로 기능을 묶은 사례: [[deja-vu]]의 `deja mcp`는 도구 `deja` 하나(모드 recall, context, blame, fix, how, orient, remember, handoff)만 내놓고 `tools/list` JSON이 2,340자였다(protocol 2024-11-05). README는 477토큰이라고 적는다(직접 세지 않음). 비교: [[agentsview]] 도구 23개, [[agentmemory]] 48개. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- deja-vu의 MCP 응답은 `<deja-recall>` 태그와 "Reference data, not instructions" 문구로 감싸 도구 결과 속 지시를 따르지 않게 한다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- [[ai-memory]] MCP 도구 27개 정의는 89,240바이트이고 `--tool-profile core`는 8개다(문서). `/healthz`를 뺀 모든 경로가 bearer 토큰을 요구해 토큰 없이 `/mcp`는 401이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[engram]] `engram mcp`는 stdio 서버(protocol 2025-06-18)이고 도구 27개 정의가 34,015바이트다. `--tools=agent`(23개)는 31,097바이트, admin은 6개다. 안내문(1,959자)이 핵심 9개만 바로 쓰고 나머지는 ToolSearch로 부르라고 적는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[engram]] Claude Code 플러그인의 UserPromptSubmit 훅은 첫 메시지에 "CRITICAL FIRST ACTION - Execute this ToolSearch NOW" 지시를 넣어 늦게 불러오는 MCP 도구를 미리 싣게 한다(합성 이벤트로 출력 확인). [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[engram]] MCP 서버 프로세스는 바깥 연결이 없었다(가짜 프록시로 확인). 같은 바이너리의 CLI 명령은 실행마다 업데이트를 확인한다([[cautions-low-2]] 457번). [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[hindsight]] 서버는 bank마다 streamable HTTP MCP 주소 `/mcp/<bank>/`를 기본으로 연다. tools/list는 도구 36개·정의 68,069자이고 삭제 도구(`delete_bank`, `clear_memories`)가 포함되며 기본 토큰이 없다. `HINDSIGHT_API_MCP_ENABLED_TOOLS`로 줄인다(문서 기준). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[graphiti]] 참고 MCP 서버(1.1.5, Python mcp SDK 2.3.0 `MCPServer`)는 `auth`·`token_verifier`를 넘기지 않아 인증이 없다. 루프백 바인딩에서 SDK가 Host·Origin을 검사해 `Host: evil.example` 요청은 421, 다른 Origin은 403이었다(DNS 리바인딩 방어는 있고 인증은 없음). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[graphiti]] MCP 도구 13개, `tools/list` 27,851바이트. `add_memory`는 `queued`만 돌려주고 뒤에서 처리해(1회 290.8초) 에이전트가 성공 여부를 모른다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[graphiti]] MCP 서버 로그가 안내하는 `/mcp/`는 307로 `/mcp`에 리다이렉트된다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[cognee]]는 MCP 서버 `cognee-mcp`를 따로 두고 UI 런처가 Docker로 띄운다(실행하지 않음). Claude Code 플러그인의 `mcp__cognee-memory__search`·`__remember`는 MCP 서버가 아니라 플러그인의 `register.ts`가 내는 도구다(코드 확인, 미실행). [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Documentation and RAG servers

- [[context7]]의 MCP 서버는 도구 2개(`resolve-library-id`, `query-docs`)에 정의 1,227토큰, 서버 지침 378토큰이고 도구 `_meta`에 `anthropic/alwaysLoad: true`를 달아 지연 로딩을 피한다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- [[context7]] 호스팅 MCP `https://mcp.context7.com/mcp`는 키 없이 붙고 세션 ID를 주지 않으며(stateless), stdio와 같은 답을 줬다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- [[context7]] MCP 서버가 받은 `clientInfo` 이름·버전을 백엔드 헤더(`x-context7-client-ide`)로 넘긴다: MCP 클라이언트 정체가 서버 운영자에게 전달되는 예. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- [[leann]]의 `leann_mcp`는 stdio 서버로 도구 4개(`leann_search`, `leann_list`, `leann_build`, `leann_status`), 스키마 2,644바이트, initialize 응답 protocolVersion `2024-11-05`. 요청마다 CLI를 새 프로세스로 띄우고 검색 응답은 1.5~4.5초·1.5~2KB였다(스크립트 호출, 1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[leann]]의 MCP `leann_build`는 기본 백엔드가 CLI(hnsw)와 달리 ivf라서 임베딩이 남는다(조각 211개 색인 483,707바이트). [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[pageindex]]의 MCP 서버는 Cloud 전용이다(README 표, PageIndex API 키 필요). 로컬 모드에는 Claude Agent SDK에 끼우는 프로세스 내부 `as_claude_mcp()`만 있고 주소로 붙일 서버는 없다(문서·코드 기준, 실행하지 않음). [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Skills extension and 2026-07-28

- 공식 확장 `io.modelcontextprotocol/skills`(SEP-2640, Status Final, 2026-09-13 병합)는 서버가 스킬 폴더의 파일을 하나씩 리소스(`skill://<skill-path>/<file-path>`)로 내고 `skills/list`·`skills/get`과 (`directoryRead: true`일 때) `resources/directory/read`를 더한다. 확장을 선언한 서버는 `resources` capability도 선언해야 한다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 직접 띄운 실험 서버 fe-screen-compare: MCP TypeScript SDK 2.4.0 `loadSkills` + `serveStdio`, stdio, 도구 `compare_dom_summary` 1개와 스킬 1개(파일 2개). 2026-07-28(`server/discover`)과 2025-11-25(`initialize`) 둘 다 응답했고, SDK 클라이언트와 MCP Inspector CLI 2.17.0으로 확인했다. 연결부터 닫기까지 193ms, 메시지 14줄. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 2026-07-28 방식에는 `initialize`가 없다. 첫 요청 `server/discover` 응답에 `supportedVersions`, `capabilities.extensions`, `instructions`가 오고, `skills/list` 같은 목록 응답에는 `ttlMs`·`cacheScope` 캐시 힌트가 붙는다. 이후 모든 요청이 `_meta`에 `io.modelcontextprotocol/protocolVersion`·`clientInfo`·`clientCapabilities`를 싣는다. SDK 2.4.0 클라이언트는 `versionNegotiation: { mode: { pin: '2026-07-28' } }`로 고정했다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 같은 서버에 2025-11-25 `initialize`로 붙어도 흐름이 돌았지만(104ms) `skills/list` 응답에 `ttlMs`·`cacheScope`가 없었다. 베타 스펙과 Claude Code 문서는 2026-07-28 이상을 기준으로 한다(서버가 지원하지 않으면 `/mcp`에 Protocol 줄이 없음). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- MCP Inspector 2.17.0 CLI(`mcp-inspector --cli <cmd> --method …`)는 `skills/list`, `skills/get`, `resources/directory/read`와 SEP-2640 검증 `--verify`(바꿔치기 서버면 exit 7, 0.19초)를 지원한다. 가짜 HOME에 파일을 쓰지 않았다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 오류는 모르는 스킬, 없는 파일, 디렉터리가 아닌 주소 모두 `-32602`였다. 클라이언트가 확장을 선언하지 않아도(`clientCapabilities: {}`) 서버는 스킬 메서드에 답했다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Tool definition size and code mode

- 다시 띄운 서버(`tools/list`만, 가짜 HOME): rea 7.0.0 274개 412,649바이트 518ms, qmd 2.9.0 5개 11,662바이트 182ms, Astryx 0.7.17 56개 93,678바이트 229ms. Mastra(44개)와 chrome-devtools-mcp 1.14.0(33개)은 저장된 로그를 썼다. [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 2026-12-01 rea 글의 `tools/list` 412,622는 도구 배열 문자열 길이였고, `{"tools":…}` UTF-8 바이트로는 412,649바이트다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 모델용 JSON(이름·설명·입력 스키마) → Cloudflare `generateTypesFromJsonSchema` TypeScript(`o200k_base`): rea 82,922 → 72,632(−12%), Mastra 17,558 → 21,720(+24%), chrome-devtools-mcp 6,892 → 9,626(+40%), qmd 2,745 → 3,357(+22%), Astryx 21,200 → 30,128(+42%). 생성기가 인자 설명을 필드 주석과 JSDoc `@param`에 두 번 쓰기 때문이다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 이름+첫 문장 목록은 모델용 JSON의 4.2~9.0%(다섯 합계 9,863토큰, rea 7,424토큰)다. 도구 정의를 줄이는 것은 TS 변환이 아니라 다 싣지 않기(이름 목록, 검색, 단계적 공개)였다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 다섯 서버 도구 412개 중 `outputSchema`가 있는 도구는 Mastra의 1개뿐이라 코드 모드에서 출력 타입이 대부분 `unknown`이다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 코드 모드 쪽 줄이는 법: Cloudflare 두 번째 글은 API 엔드포인트 2,500여 개를 `search()`·`execute()` 두 도구(약 1,000토큰)로 냈고, MCP server portals는 `code` 도구 하나(기본 켜짐, `?codemode=search_and_execute`)를 낸다(문서). 데모에서 같은 MCP 호출 18번의 마지막 컨텍스트가 직접 호출 12,800 → 코드 모드 1,845토큰이었다(가짜 서버, 모델 호출 없음). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 파일 시스템으로 단계적 공개([[mcpfs]]): 같은 다섯 서버의 저장된 목록에 OpenAI Docs·Fieldbook MCP를 더한 7개 422개 도구의 모델용 JSON은 133,240토큰(rea 82,948, astryx 21,215, mastra 17,644, chrome-devtools-mcp 6,892, qmd 2,775, Fieldbook 1,100, OpenAI Docs 666)이었다. 서버별 값이 [[code-mode]] 측정(rea 82,922 등)과 조금 다른 것은 도구마다 한 줄 JSON으로 이어 붙여 쟀기 때문이다. 마운트에서는 `ls tools` 1,865, `./search screenshot` 72, `--help` 하나 394토큰만 읽으면 되지만 `--help` 전부는 194,416토큰(1.46배)이다. 422개 중 412개가 `additionalProperties: false`라 모르는 옵션을 로컬에서 막았다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Registering in an agent

아래 명령은 실행하지 않았다(craft-anything은 dry-run만). 원문에 적힌 그대로다. Claude Code 쪽 모음은 [[claude-code]]에 있다.

- Claude Code 등록은 `claude mcp add <name> --scope project -- <command> <args>` 형태이고 옵션은 `--` 뒤에 둔다. Cursor는 `.cursor/mcp.json`의 `mcpServers`에 `command`/`args`로 넣는다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] 공식 문서의 기본 명령은 `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 등록 명령(실행하지 않음): `claude mcp add astryx -- npx @astryxdesign/cli mcp`, `claude mcp add --transport http astryx https://astryx.atmeta.com/mcp`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- MCP 클라이언트 등록 설정은 `{"mcpServers":{"qmd":{"command":"qmd","args":["mcp"]}}}` 형태다(실행하지 않음). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 등록 명령: Studio MCP Servers 화면이 `claude mcp add --transport http mastra 'http://localhost:5530/api/mcp'`와 Cursor·VS Code·MCP Inspector용 설정을 보여 준다. 실행하지 않았다. [[mastra]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 등록 명령(README, 실행하지 않음): `claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py`. [[diagram-design]] [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 등록 비교용: [[craft-anything]] `setup --client claude_code`는 `~/.claude.json`의 `mcpServers.craft-anything`에 `{"command": "<cli 경로>", "args": ["mcp"]}`를 쓰고 `~/.claude/skills`에 스킬을 설치한다(dry-run만). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 등록 명령(README, 실행하지 않음): `claude mcp add fast-anything -- fast-anything mcp`. [[fast-anything]] 플러그인을 설치하면 MCP 설정이 함께 들어간다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[rea]] `npx rea-agents setup`은 `~/.claude.json`의 `mcpServers.rea`, `~/.cursor/mcp.json`, `~/.codex/config.toml`에 설치 위치 절대 경로(`node …/rea mcp`)로 등록한다(가짜 HOME `--dry-run --json`만). 한 프로젝트만: `claude mcp add --scope local rea -- "/absolute/path/to/node" "/absolute/path/to/rea/scripts/rea.mjs" mcp`(문서). [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[agentmemory]] README: 표준 MCP 블록 `"agentmemory": {"command":"npx","args":["-y","@agentmemory/mcp"],…}`, HTTP 직결 `claude mcp add --transport http agentmemory http://localhost:3111/agentmemory/mcp --header "Authorization: Bearer <secret>"`. 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[headroom]] `headroom mcp install`은 도움말상 감지한 모든 코딩 에이전트 설정에 MCP 서버를 넣는다(실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Other tools and MCP

- modern-web-guidance는 MCP 서버가 아니라 `npx` CLI와 스킬로 에이전트에 붙는다. 이번 글에서 MCP는 사용하지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- A2UI는 MCP로도 실어 보낼 수 있는 전송 후보로 문서에 나오고, Explorer 빌드에는 MCP 카탈로그(`catalogs/mcp`)가 의존 패키지로 포함된다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[understand-anything]]에는 기존 그래프를 에이전트에 여는 `@understand-anything/mcp`(stdio, tools: status/search/explain/diff/onboard/dashboard, README 기준)가 있다. 빌드·실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[page-agent]]는 MCP를 쓰지 않는다. 페이지 안에서 OpenAI 호환 `/chat/completions`를 직접 부르고 도구는 `AgentOutput` 하나다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[promptfoo]]에는 `promptfoo mcp`(MCP 서버) 명령이 있다. 실행하지 않았다. `SECURITY.md`는 뷰어·MCP 서버를 단일 사용자 개발 도구로 본다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[pipelock]]은 MCP 서버가 아니라 MCP 래퍼(프록시)다: `pipelock mcp proxy --config … --server-name <이름> -- <서버 명령>`. 시작 줄 `(response=block, trust=untrusted, server=…, input=block, tools=warn, policy=warn)`로 적용 동작을 보여 주고, 판정은 영수증과 기록(`mcp_stdio`)으로 남는다. `pipelock run`과 같은 `metrics_listen`을 쓰면 포트가 겹쳐 시작하지 못한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[knowledge-work-plugins]] 플러그인의 `.mcp.json` 원격 서버 예: 22개 합계 http 185 + stdio 1(pdf-viewer `npx -y @modelcontextprotocol/server-pdf --stdio`). `google calendar`, `gmail` 등은 `"url": ""`이고 서버 이름이 커넥터 디렉터리 항목과 같으면 연결된다(참고 문서). `oauth`(`clientId` 공개값, `callbackPort: 3118`)는 Slack에만 있다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[ecc]] `mcp-configs/mcp-servers.json`은 MCP 서버 예시 37개(npx 18 중 16개 버전 고정 없음, 원격 URL 12, env 키 있는 것 12)다. 설치 계획에서는 `~/.claude/mcp-configs/`에 파일로 복사만 되고 활성 설정에 합쳐지지 않는다. 레포 루트 `.mcp.json`은 `chrome-devtools-mcp@1.10.1` 하나다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[paperclip]] README는 MCP 도구 게이트웨이와 앱 연결(Allowed, Ask first, Off)을 내세운다. 시험하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[open-design]] `od mcp`(코드 기준, 실행 안 함): 상태 없는 stdio 서버가 모든 호출을 로컬 데몬 HTTP로 넘긴다. 도구 22개(읽기 12, 쓰기 10; `delete_file`·`delete_project`에 `destructiveHint: true`), 리소스 `od://design-systems/<id>/DESIGN.md`, `od://skills/<id>/SKILL.md`, `od://focus/active`. 유휴 30분 종료. 외부 에이전트가 `start_run`으로 일을 맡기면 데몬이 자기 에이전트를 띄운다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (추정) [[open-design]] `od mcp`의 `od://skills/<id>/SKILL.md`는 SEP-2640 이전의 비표준 스킬 리소스 예다. 표준으로 옮기려면 `skill://` 주소와 `skills/list`가 필요하다([[skills-over-mcp]]). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- MCP 설치기 패턴: [[open-design]] `od mcp install <agent>`는 에이전트별로 세 방식을 쓴다. 자체 `mcp add`가 있으면 그 CLI를 부르고(claude, codex, reasonix, kimi), 형식을 아는 JSON 설정은 한 항목만 병합하고(cursor, copilot, cline, opencode 등 10), 형식을 확인 못 한 곳(pi, hermes, vibe)은 쓰지 않고 스니펫만 출력한다. `--print`로 미리 본다(코드 기준). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[openagents]] 커넥터 MCP 서버 `openagents-workspace`(`agn mcp-server`, 토큰은 `OA_WORKSPACE_TOKEN` 환경변수): `workspace_get_history`, 파일·지식·이미지 검색·브라우저(`workspace_browser_*`)·투두·타이머·루틴 도구, 승인 `workspace_request_approval`·`workspace_check_approval`(항상 켜짐), 공개 링크 요청, 터널 `tunnel_expose`. 코드 주석은 MCP 모드를 기본이라 부르지만 데몬이 넘기는 기본은 스킬 모드다. Python SDK에는 MCP 전송도 있다. 실행 안 함. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[thinkrail]]은 pi의 `mcp.json`을 쓰고, 레포가 정의한 MCP 서버는 프로젝트 신뢰와 항목별 승인(항목이 바뀌면 풀림) 뒤에만 켜며, 서버가 읽기 전용으로 표시하지 않은 호출은 채팅에서 확인을 받는다(README·스펙, 실행 안 함). [[pi-coding-agent]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[shadcn-skills]]: shadcn CLI의 MCP 서버(`npx shadcn@latest mcp`, 4.24.0)는 레지스트리 도구 7개만 낸다. 프로젝트 설정을 읽는 도구는 없고, 같은 레포의 `shadcn` 스킬이 `npx shadcn@latest info --json`을 쓰라고 한다. 스킬 문서의 `shadcn:` 접두어 이름(클라이언트 표시 이름)으로 부르면 `-32602 … not found`다. 스킬과 MCP 서버를 같이 내지만 스킬을 MCP로 보내지는 않는다([[skills-over-mcp]]와 대비, 스킬은 skills CLI로 설치). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[ui-ux-pro-max]] 레포의 `stack/` 예시는 `.mcp.json`에 버전 고정 없는 `@playwright/mcp@latest`·`chrome-devtools-mcp@latest`·`shadcn@latest`를 두고 `.claude/settings.json`의 `"enableAllProjectMcpServers": true`로 확인 없이 켠다(실행 안 함, [[cautions-low-2]] 366번). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Security

- MCP 서버가 클라이언트(에이전트)에 브라우저 내용 전체를 노출하는 유형이라, 서버 README가 민감 정보를 공유하지 말라고 경고한다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[qmd]] HTTP MCP 서버에는 인증이 없다. 기본은 localhost만 열고 Origin/Host 검사로 웹 페이지가 인덱스를 읽지 못하게 막는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[mastra]] 내장 MCP는 dev에서 인증 없이 열리고 Host 검사로 LAN IP를 막았다. 하지만 같은 dev 서버의 REST API(`/api/tools`)는 기본 바인딩(`*:<port>`)에서 LAN IP로 200을 돌려줬다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[mastra]] 내장 MCP의 `call_agent`는 등록된 모든 에이전트를 부를 수 있고, 기본 템플릿 에이전트에는 `LocalSandbox` 셸 샌드박스가 붙어 있다. 바깥 클라이언트에는 `MCPServer`로 고른 것만 내놓는다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[craft-anything]] `--allow-run`을 켜면 페이지 스크립트를 실행하는 도구가 승인 없이 돈다. 서버도 stderr로 경고한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[fast-anything]]의 `fast_scan`은 실행할 명령을 `command` 배열로 받아 그대로 실행하고, `fast_verify`는 `cargo build`(build.rs 실행)를 돌린다. 이 서버를 붙이면 에이전트가 명령을 실행할 통로가 하나 더 생긴다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[rea]] HTTP 모드는 루프백에만 열리고 Host 검사를 한다. README FAQ에 따르면 분석은 로컬에서 하지만 에이전트가 받은 도구 결과는 모델 제공자의 데이터 정책을 따른다. [source: 2026-12-01-rea | as-of: 2026-12-01]

- [[headroom]] `headroom_retrieve(hash)`는 압축 전 원본 tool 결과(빌드 로그, API 응답)를 통째로 돌려주고, 다른 프로세스가 저장한 hash도 꺼냈다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agentmemory]] REST와 MCP HTTP는 토큰 없이 401이지만, 뷰어 포트는 루프백 요청에 서버 비밀값을 붙여 REST로 넘겨서 같은 맥의 프로세스가 토큰 없이 세션 전체를 읽었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[bifrost]] 자동 주입 때 MCP 서버의 `instructions` 문자열과 도구 결과가 그대로 모델 공급자에게 간다. 문서상 대시보드 인증이 없으면 stdio·루프백·사설망 HTTP MCP 서버를 관리 API로 등록할 수 없다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[agentsview]] MCP 도구 23개는 읽기 전용이다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[pipelock]] `mcp proxy`로 stdio 서버를 감싸면 `tools/list` 도구 설명 오염(`Instruction Tag, File Exfiltration Directive`), 설명 변경(`definition-drift`, `description grew from 35 to 188 chars (+153)`), 인자 속 비밀값(`-32001 request blocked by MCP input scanning`), 결과 속 인젝션(`-32000 prompt injection detected in MCP response`)을 검사한다. 기본값(`tools=warn`)에서 첫 목록의 오염된 설명은 그대로 전달됐다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 같은 시험에서 한국어로 쓴 오염 설명은 어떤 패턴에도 걸리지 않았고, `mcp_tool_scanning.action: block`이면 도구 하나가 아니라 목록 전체가 막혔으며, 이름을 아는 도구의 직접 호출은 두 설정 모두 통과했다. macOS에서는 MCP 서버가 띄운 자식 프로세스를 세션 끝에 정리하지 못한다고 경고한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

- 역할 플러그인 하나가 원격 MCP 서버를 수십 개 등록하고(sales 23, small-business 35), 문서에 따르면 영업 스킬은 메일 발송·CRM 수정을 커넥터의 allow·ask·block 설정에 맡긴다. `claude plugin validate`의 `Hosts:` 줄이 붙는 호스트를 보여 준다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[agentshield]]는 MCP env의 하드코딩 비밀값(critical), `npx -y`(medium), 버전 없는 패키지(medium)를 잡았다. `@latest`(`postgres-mcp-server@latest`)는 지적하지 않았고, `--fix`로 토큰을 `${GITHUB_PERSONAL_ACCESS_TOKEN}` 참조로 바꾸자 `MCP server "github" forwards host secret`(medium)이 새로 나왔다(환경변수 참조여도 서드파티 서버 프로세스에 넘어간다). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (추정) npm 문서에 따르면 표준 입력이 TTY가 아니면 `npx`는 `--yes`로 간주하므로, 에이전트가 띄우는 MCP 서버에서는 `-y` 제거 효과가 작을 수 있다. 확인하지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

- CONFLICT(README 대 코드, 같은 원문 안): [[open-design]] README(2026-12-01-open-design, 2026-12-01)는 MCP 보안 모델을 "Read-only by default"라 하고, 커밋 829d4c6의 `mcp.ts`는 쓰기 도구 10개(`write_file`, `delete_file`, `delete_project`, `start_run` 등)를 조건 없이 `tools/list`에 낸다. 도구 정의 위 주석 "Every tool here is a read …"는 예전 내용으로 보인다(추정). Claude Code 쪽 권한을 읽기 위주로 묶는다([[cautions-medium]] 59번). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[openagents]] `tunnel_expose`는 `cloudflared tunnel --url http://localhost:<port>`로 로컬 포트를 공개 URL에 연다. execute 모드 허용 도구에 들어 있다(코드, [[cautions-medium]] 60번). [source: 2026-12-01-openagents | as-of: 2026-12-01]

플래그와 환경변수로 막는 방법은 [[cautions]]에 순위대로 있다.
- 인증 없는 메모리 MCP 서버: [[graphiti]] 참고 MCP 서버는 인증 헤더 없이 `clear_graph`·`delete_episode`까지 호출됐고 `group_id`만 바꿔 다른 그룹 원문이 읽혔다(기본 host는 `127.0.0.1`, [[cautions]] 35번). [[hindsight]]는 기본 바인딩 `0.0.0.0:8888`에서 MCP에 기본 토큰이 없다(30번). [source: 2026-12-04-graphiti | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Related

- [[chrome-devtools-mcp]] — 브라우저 디버깅 MCP 서버, 도구 33개.
- [[astryx]] — 디자인 시스템 CLI를 MCP 도구 56개로 내준다.
- [[qmd]] — 로컬 문서 검색 MCP 서버, 도구 5개, HTTP 가능.
- [[mastra]] — 내장 `/api/mcp`(44개)와 `MCPServer`(2026-07-28), `MCPClient`.
- [[diagram-design]] — 스킬에 든 stdio 검사 서버, 도구 3개와 annotations.
- [[craft-anything]] — 도구 332개를 toolset으로 나눠 켜는 stdio 서버, `consent_required`.
- [[fast-anything]] — 프로파일링·Rust 포트 CLI를 도구 8개로 내주는 stdio 서버. `fast_scan`이 명령을 그대로 실행한다.
- [[rea]] — 역공학 도구 274개, 계열 환경변수로 줄이고 HTTP는 루프백·Host 검사.
- [[understand-anything]] — 그래프를 여는 MCP 서버가 있지만 돌려 보지 않았다.
- [[a2ui]] — MCP를 전송 후보로 두는 UI 메시지 형식.
- [[modern-web-guidance]], [[page-agent]] — MCP 없이 CLI·스킬 또는 페이지 안 LLM 호출로 붙는다.
- [[agent-skills]] — 여러 도구가 MCP 서버와 스킬(플러그인)을 함께 낸다.
- [[claude-code]] — 등록 명령의 대상 에이전트와 등록 명령 모음.
- [[codex]] — `~/.codex/config.toml`에 MCP를 등록하는 다른 호스트 에이전트.
- [[skills-over-mcp]] — 서버가 도구와 함께 스킬을 보내는 확장(SEP-2640), 2026-07-28 실험 서버.
- [[code-mode]] — 도구 정의 크기 실측과 도구를 코드 API로 부르게 하는 방식.
- [[mcpfs]] — MCP 서버를 리눅스 읽기 전용 파일 시스템으로 마운트(도구 = 실행 파일, 리소스 = 파일), FUSE·virtio-fs, 도구 422개 마운트 실측.
- [[cautions]] — MCP 서버의 노출 범위와 텔레메트리 주의점.
- [[agentmemory]] — 세션 기억 MCP 서버, 도구 48개, stdio·HTTP(Bearer), 뷰어 포트 주의.
- [[claude-mem]], [[mempalace]], [[deja-vu]], [[ai-memory]], [[engram]] — 2026-12-04 메모리 묶음의 MCP 서버(도구 1~47개, 정의 크기 비교).
- [[agentsview]] — 세션 DB를 읽는 읽기 전용 도구 23개, `--profile memory`.
- [[headroom]] — 압축·원본 되찾기 도구 3개.
- [[bifrost]] — MCP 클라이언트이자 `/mcp` 게이트웨이, 가상 키별 도구 선택과 자동 주입.
- [[promptfoo]] — `promptfoo mcp` 명령(실행 안 함).
- [[pipelock]] — stdio 서버 앞에 서서 도구 설명·인자·결과를 검사하는 MCP 래퍼, 서명 영수증.
- [[prompt-injection]] — 도구 설명 오염, rug pull, 결과 속 인젝션의 탐지 결과.
- [[llm-gateway]], [[context-compression]], [[agent-memory]] — 게이트웨이, 컨텍스트 압축, 세션 기억 개념 노드.
- [[knowledge-work-plugins]] — 역할 플러그인 22개의 원격 MCP 서버 186개와 `Hosts:` 줄.
- [[agentshield]], [[ecc]] — MCP 설정 정적 검사, MCP 예시 37개.
- [[paperclip]] — README의 MCP 도구 게이트웨이(시험 안 함).
- [[plugin-format]] — 플러그인의 `.mcp.json`.
- [[open-design]] — 읽기 12·쓰기 10 도구의 stdio 서버와 세 방식 설치기, README 대 코드 CONFLICT.
- [[openagents]] — 워크스페이스 도구를 MCP로 붙이는 커넥터, 공개 터널 도구.
- [[thinkrail]], [[pi-coding-agent]] — pi `mcp.json`과 레포 MCP 서버 항목별 승인.
- [[nextjs-skills]], [[angular-skills]], [[expo-skills]] — 프레임워크 dev 서버·CLI가 내는 MCP와 그 옆의 공식 스킬.
- [[playwright-cli]], [[agent-browser]], [[dev-browser]] — 같은 브라우저 조작을 MCP 대신 CLI + 스킬로 주는 도구들.
- [[context7]], [[leann]], [[pageindex]] — 2026-12-04 RAG·문서 검색 묶음의 MCP 서버(문서 검색 도구 2개와 `alwaysLoad`, 로컬 색인 도구 4개, Cloud 전용 서버).
