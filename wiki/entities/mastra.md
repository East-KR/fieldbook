---
name: mastra
description: 에이전트, 워크플로, 도구, RAG, 모델 라우팅, 평가, MCP를 TypeScript와 Zod로 정의하고 로컬 Studio에서 실행·추적하는 프레임워크. 키 없이 돌린 결정적 워크플로, Studio 트레이스, 내장 MCP 엔드포인트, 텔레메트리·바인딩 기본값, FE 앱에서 부르는 법이 필요할 때 읽는다.
aliases: ["Mastra", "mastra-ai/mastra", "마스트라", "Mastra Studio", "mastra dev", "create-mastra", "npm create mastra", "@mastra/core", "@mastra/mcp", "@mastra/client-js", "MastraClient", "MCPServer", "createWorkflow", "createStep", "createTool", "Mastra 워크플로", "TypeScript AI framework", "agent framework", "에이전트 프레임워크"]
metadata:
  type: tool
  repo: mastra-ai/mastra
  homepage: https://mastra.ai
  license: Apache-2.0
  tags: [AI×FE, 에이전트 프레임워크, 워크플로, MCP, TypeScript]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-01-mastra, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode]
  goals: [llm-app, mcp-integration]
  use_when: "TypeScript 앱의 결정적 서버 로직(검증 → 변환 → 분기)을 워크플로로 떼어 Studio에서 입력을 바꿔 돌리고 단계별 트레이스를 남기거나, 고른 도구만 `MCPServer`로 코딩 에이전트에 내줄 때. 키 없이 세 입력이 모두 맞는 갈래로 갔고 워크플로 실행은 2~7ms였다(1회)."
  avoid_when: "LLM 에이전트·RAG·평가 기능을 근거로 고를 때(에이전트는 정의만 하고 부르지 않아 위키에 근거가 없다). 무거운 기본 템플릿을 그대로 쓰거나 `MASTRA_TELEMETRY_DISABLED=1`·`MASTRA_HOST=localhost` 없이 `mastra dev`를 띄울 때. LLM 호출을 한곳에 모으는 일은 bifrost, 출력 채점은 promptfoo 쪽이다."
  install_risk: medium
  cost: "프로젝트 생성 8.1초, npm install 396개 16.8초·node_modules 378MB, dev 준비 2.9초(재시작 0.6초), 워크플로 실행 2~7ms, 내장 MCP 도구 44개 정의 17,558토큰(1회)"
  evidence: one-run
---

## Current picture

- Mastra는 에이전트, 워크플로, 도구, RAG, 모델 라우팅, 평가, MCP를 TypeScript 코드로 정의하고 `mastra dev`가 띄우는 Studio에서 실행하고 추적하게 해 주는 프레임워크다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 분석 버전은 커밋 817595f (2026-12-01), create-mastra 1.40.2, mastra CLI 1.40.2, `@mastra/core` 1.86.0, `@mastra/mcp` 2.11.0, `@mastra/client-js` 1.62.0이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 모델 키 없이 `npm create mastra`로 만든 프로젝트에 LLM 없는 가입 폼 워크플로(검증 → 변환 → 3갈래 `.branch()`)와 도구 하나를 넣고 Studio 실행, 트레이스, 내장 MCP(`/api/mcp`), `MCPServer`, `@mastra/client-js` 호출까지 돌렸다. 에이전트는 정의만 하고 부르지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Node 22.13.0 이상이 필요하다(`create-mastra`, 템플릿, `@mastra/core`의 engines `>=22.13.0`). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 핵심 수치: 생성 8.1초, `npm install` 396개 패키지 16.8초, `node_modules` 378MB, dev 준비 2902ms(재시작 621ms), Studio 워크플로 실행 7ms/2ms/3ms, 내장 MCP 도구 44개. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 가장 중요한 주의점: 사용 통계가 CLI, Studio(브라우저), 서버 세 곳에서 PostHog로 기본 전송되고 `MASTRA_TELEMETRY_DISABLED=1`로만 꺼진다. CLI는 `machine_id`로 호스트 이름 원문을 보낸다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 두 번째 주의점: `mastra dev`는 `server.host`나 `MASTRA_HOST`가 없으면 `*:<port>`(모든 인터페이스)에 바인딩하고, REST API가 LAN IP로도 200을 돌려줬다. `MASTRA_HOST=localhost`로 `[::1]`에만 열렸다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 트레이스에는 이메일·전화번호 같은 입력이 그대로 저장된다. 기본 `SensitiveDataFilter`는 `password`, `token`, `key` 같은 키 이름만 가린다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 2026-12-02 개념 글 둘이 다시 본 것: Mastra 문서(커밋 817595fe)에 따르면 `MCPServer`의 `skills` 옵션으로 폴더의 스킬을 `skill://`로 낸다(Skills over MCP 서버 쪽, 실행 안 함). 내장 `/api/mcp` 도구 44개의 모델용 JSON 정의는 17,558토큰(`o200k_base`)이고, 위키가 띄운 다섯 서버 도구 412개 중 `outputSchema`가 있는 도구는 Mastra의 1개뿐이었다(저장된 로그로 셈). [[skills-over-mcp]] [[code-mode]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02] [source: 2026-12-02-code-mode | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, Project template, Workflows, Tools, Agents and model keys, Studio and traces, MCP, Client SDK, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 결정적 워크플로와 추적에 맞다: LLM 없는 가입 폼 워크플로(검증 → 변환 → 3갈래 `.branch()`)에 세 입력이 각각 맞는 갈래로 갔고, Studio가 `inputSchema`로 실행 폼을 만들고 단계별 입출력 트레이스를 남겼으며, `@mastra/client-js`로 HTTP 실행(0.129초)까지 됐다(1회). 스텝 안에서 직접 부른 도구는 별도 스팬으로 남지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (판정) MCP로 도구를 내줄 때는 `MCPServer`로 고른 것만 낸다: curl과 `MCPClient`로 불렀다. 내장 `/api/mcp`는 에이전트·워크플로·도구·메모리·관측 44개를 통째로 내놓고 그 정의가 17,558토큰(`o200k_base`)이라 코딩 에이전트에 붙이기엔 크다([[code-mode]]). `MCPServer`는 `2026-07-28`만 받아 `2025-06-18` 요청을 거절했으니 클라이언트 지원판을 먼저 본다([[mcp]])(1회). [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (판정) 에이전트·RAG·평가·모델 라우팅은 실행하지 않아 판단 밖이다. 키 없이 Studio 에이전트 화면이 "Set OPENAI_API_KEY to use this provider"를 띄우는 것까지만 봤다. 게이트웨이는 [[bifrost]], 출력 채점은 [[promptfoo]]가 실측 쪽이고 Mastra와 붙여 보지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "기본으로 켜진 사용 기록 텔레메트리"와 "인증 없이 모든 인터페이스에 열리는 서버". CLI·Studio·서버 세 곳이 PostHog로 사용 통계를 기본 전송하고 CLI는 호스트 이름 원문을 `machine_id`로 보낸다([[cautions-medium]] 90번, 대화·코드 내용은 없음). `mastra dev`는 `*:<port>`에 열려 인증 없는 `/api/tools`가 LAN IP로 200이었다(30번). 도구 실행·워크플로 시작·에이전트 호출 경로까지 LAN에 열리는지는 추정이라 high로 올리지 않았다. 내장 MCP `call_agent`는 셸 샌드박스가 붙은 템플릿 에이전트를 부를 수 있고(34번), 트레이스에는 이메일·전화번호가 그대로 남으며(77번), `create-mastra`는 `--no-skills`가 없으면 묻지 않고 프로젝트 폴더에서 `npx skills add … -y`를 돌린다(89번, 코드). 폴더 밖 잔여물은 `~/.mastra/analytics.json`과 npx 캐시다([[cautions-low]] 279번). 낮추는 법: 셸에서 먼저 `MASTRA_TELEMETRY_DISABLED=1`, `MASTRA_HOST=localhost`(그러면 `[::1]`에만 열림), `--no-skills`, 이름과 `--llm`을 함께 줘 플랫폼 로그인 질문을 피하고, 바깥 클라이언트에는 `MCPServer`로 고른 것만 낸다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (판정) 비용: 생성 8.1초, 설치 16.8초·378MB, dev 준비 2.9초로 시작은 가볍지만, 기본 템플릿에 셸 샌드박스·웹 검색·스케줄·Observational Memory가 켜져 있어 작은 기능부터 붙이려면 지우는 일이 먼저다. 분석 당일에도 커밋이 있었고 dist-tag가 수십 개라 버전을 고정한다(1회). [source: 2026-12-01-mastra | as-of: 2026-12-01]

## What it is

- 프로젝트의 중심은 `src/mastra/index.ts`의 `new Mastra({ ... })`이고 여기에 `agents`, `workflows`, `tools`, `mcpServers`, `storage`, `observability`를 등록한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `mastra dev`가 프로젝트를 번들링해 HTTP API(`/api`)와 Studio를 같은 포트에 띄운다. 기본 Studio 주소는 `http://localhost:4111`이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 모델은 `'openai/gpt-6.1-sol'` 같은 `제공자/모델` 문자열로 적고, 모델 라우터가 `OPENAI_API_KEY` 같은 제공자 환경변수를 찾는다. README는 40개가 넘는 제공자를 하나의 인터페이스로 연결한다고 소개한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 워크플로는 LLM 없이도 쓰는 그래프 실행 엔진이고 `.then()`, `.branch()`, `.parallel()`로 흐름을 짠다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 레포는 `mastra-ai/mastra`, 스타 29,930(2026-12-01)이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 라이선스는 대부분 Apache-2.0이고 `ee/` 폴더는 Mastra Enterprise License다. GitHub API는 `NOASSERTION`으로 표시한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 버전에 맞는 문서가 패키지에 들어 있다. `@mastra/core`의 `dist/docs/`에 SKILL.md와 참고 문서 428개가 있었다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## How to run

- 클론은 읽기용으로만 했다: `git clone --depth 1 https://github.com/mastra-ai/mastra.git` (16.9초, 449MB, 파일 27,129개). 모노레포는 빌드하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 프로젝트 생성(실제로 쓴 명령): `export MASTRA_TELEMETRY_DISABLED=1` 다음 `npm create mastra@1.40.2 mastra-app -- --llm openai --no-skills --no-git --no-install`. 8.057초. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 이름과 `--llm`을 함께 주면 "Mastra platform observability"(기본 Yes, 로그인 흐름) 질문이 나오지 않는다. 둘 중 하나라도 비우면 질문이 나온다(코드로 확인). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `--no-skills`가 없으면 PATH에서 `claude`, `codex`, `cursor-agent`, `gemini`, `opencode` 등을 찾아 프로젝트 폴더에서 `npx skills add mastra-ai/skills --agent ... -y`를 실행한다(코드로 확인, 실행 안 함). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 기본 템플릿은 `mastra-ai/template-agent-harness`이고 `npx degit`으로 받는다. 실패하면 `git clone`으로 대신한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 설치: `npm install --ignore-scripts --no-audit --no-fund` (396개, 16.759초). 설치 스크립트는 `esbuild` 0.28.2의 `postinstall: node install.js` 하나뿐이라 `npm rebuild esbuild`만 돌렸다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- DuckDB·libSQL 네이티브 바인딩은 `@duckdb/node-bindings-darwin-arm64`, `@libsql/darwin-arm64` 플랫폼 패키지로 들어와 별도 다운로드 단계가 없었다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- dev 서버: `MASTRA_TELEMETRY_DISABLED=1 PORT=5530 MASTRA_HOST=localhost npm run dev`. 템플릿 `AGENTS.md`는 `mastra dev`를 직접 쓰지 말고 `dev` 스크립트를 쓰라고 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 타입 검사: `npx tsc --noEmit -p .`가 오류 없이 통과했다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 추가 패키지: `npm install @mastra/mcp@latest --ignore-scripts`(10개, 1.2초), `npm install @mastra/client-js@latest --ignore-scripts`(2개, 1.7초). [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Project template

- 기본 템플릿 "Agent Harness" 에이전트는 `openai/gpt-6.1-sol` 모델, Observational Memory(요약 모델 `openai/gpt-6-luna`), `web_search`, `web_fetch`, `ask_user`, `start_schedule`, `stop_schedule` 도구를 쓴다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 템플릿 에이전트에는 `workspace` 폴더를 `LocalFilesystem`과 셸 샌드박스 `LocalSandbox`로 쓰는 Workspace가 붙어 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 저장소는 libSQL(`file:./mastra.db`)과 관측용 DuckDB를 함께 쓰는 `MastraCompositeStore`다. 실제 파일은 `src/mastra/public/`에 `mastra.db`, `mastra.duckdb`(+wal)로 생겼고 `.gitignore`에 들어 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 템플릿은 관측 데이터에 `SensitiveDataFilter`를 켜 둔다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `.env.example`은 `OPENAI_API_KEY=` 한 줄이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 템플릿 `AGENTS.md`는 "This is NOT the Mastra you know"로 시작해 `node_modules/@mastra/<package>/dist/docs/`를 먼저 읽게 한다. `CLAUDE.md`는 `@AGENTS.md` 한 줄이다. [[agents-md]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `--empty` 옵션으로 빈 프로젝트를 만들 수 있지만 쓰지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Workflows

- 단계는 `createStep({ id, inputSchema, outputSchema, execute })`, 워크플로는 `createWorkflow({ id, inputSchema, outputSchema }).then(...).branch([...]).commit()`으로 만든다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `.branch()`는 조건을 모두 평가하고 참인 단계를 전부 실행한다(문서). 하나만 실행되게 하려면 조건을 겹치지 않게 써야 한다. 분기 단계들은 입력·출력 스키마가 같아야 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 분기 뒤 워크플로 결과는 실행된 단계 id를 키로 한 객체다. 예: `{"create-account": {"status": "created", ...}}`. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 반려 분기가 정상 실행되면 워크플로 상태는 `success`다. 업무상 실패를 실행 실패로 만들려면 예외나 bail 같은 별도 방법이 필요하다(시험 안 함). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 스텝 안에서 도구를 `normalizePhoneTool.execute?.({ phone }, { requestContext })`로 직접 부를 수 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 직접 쓴 워크플로 파일: `work/mastra/mastra-app/src/mastra/workflows/signup-form.ts` (단계 `validate-form`, `normalize-form`, `reject-form`, `create-account`, `route-to-sales`). [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Tools

- 도구는 `createTool({ id, description, inputSchema, outputSchema, execute })`로 만든다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 직접 쓴 도구 `normalize-phone`은 정규식으로 한국 휴대폰 번호를 `+82-10-1234-5678` 형식으로 바꾼다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Studio Tools 화면의 Playground 탭에서 도구만 실행할 수 있다. 입력 칸 라벨은 `inputSchema`의 `describe()` 문구다. `010.5555.0101` → `+82-10-5555-0101`, 19ms. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Agents and model keys

- 에이전트는 `new Agent({ id, name, description, instructions, model: 'openai/gpt-6.1-sol', tools, workflows })`로 정의한다. 키는 코드에 넣지 않고 제공자 환경변수(`.env`)로 준다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 키 없이 Studio 에이전트 화면을 열면 입력창 위에 "Set OPENAI_API_KEY to use this provider"가 뜬다. Config 패널에 붙인 도구·워크플로와 시스템 프롬프트가 보인다. 메시지는 보내지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Studio의 시스템 프롬프트는 Read-only이고, Studio에서 고치려면 `@mastra/editor`를 추가하라고 안내한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Studio and traces

- 워크플로 화면은 그래프와 `inputSchema`에서 만든 실행 폼을 보여 준다. `z.enum`은 선택 상자가 된다. 분기 노드에는 조건 함수 소스가 그대로 찍힌다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 실행하면 그래프 단계마다 Completed/Not started와 시간이 표시되고, Run data의 Output 탭에서 결과를 보고, 아래에 Recent runs가 쌓인다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Traces 화면은 실행마다 트레이스 하나를 남기고 목록에 입력, 출력, 결과, 시간을 보여 준다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 트레이스 스팬 트리: `workflow run`, 단계별 `workflow step`, `conditional › 3 conditions` 아래 `condition '0'`~`'2'`와 실행된 단계 하나. 스팬마다 Input/Output 탭이 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 스텝 안에서 `execute`로 직접 부른 도구는 별도 스팬으로 남지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Studio는 `localStorage`의 `mastra-theme` 값으로 라이트/다크를 정한다. 캡처 때 `light`로 고정했다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## MCP

- 내장 MCP 서버는 `@mastra/mcp`가 설치돼 있으면 `/api/mcp`에 생기고 등록된 에이전트·워크플로·도구를 모두 내놓는다. 문서상 `mastra dev`에서는 인증 없이 열리고, 운영 빌드에서는 `server.auth`가 있을 때만 열린다. [[mcp]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 내장 서버는 `initialize`에 `protocolVersion` `2025-06-18`로 응답했고 `tools/list`는 44개였다: 에이전트 3(`list_agents`, `get_agent`, `call_agent`), 워크플로 6(`start_workflow` 등), 등록 도구 9(`tool_<id>`), 메모리 9, 관측 17. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `tools/call`로 `tool_normalize-phone`과 `start_workflow`를 실제로 불렀고 결과를 받았다. 응답은 SSE(`event: message`) 한 줄이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 내장 서버는 LAN IP로 온 요청을 `Invalid Host`(HTTP 403)로 막았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 골라 내놓는 방법은 `new MCPServer({ id, name, version, tools, workflows })`를 `mcpServers`에 등록하는 것이고 `/api/mcp/<id>/mcp`에 뜬다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `MCPServer`는 `2025-06-18`을 `Unsupported protocol version`(-32022, `supported: ["2026-07-28"]`)으로 거절했고, `2026-07-28`은 요청마다 `_meta` 봉투를 요구했다. `MCPClient`(`@mastra/mcp` 2.11.0)로는 붙었다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 이름 규칙: 내장 서버는 도구 id(`tool_normalize-phone`), `MCPServer`는 등록 키(`normalizePhoneTool`), 워크플로는 `run_<key>`, `MCPClient`는 서버 키를 앞에 붙인다(`form_normalizePhoneTool`). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Studio MCP Servers 화면은 내장 서버를 "Mastra (built-in)", "Open in dev only"로 보여 주고 Claude Code, Cursor, VS Code, MCP Inspector 연결 명령(`claude mcp add --transport http mastra 'http://localhost:5530/api/mcp'`)을 준다. 명령은 실행하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Mastra 문서(커밋 817595fe)에 따르면 `MCPServer`의 `skills` 옵션으로 폴더의 스킬을 `skill://` 리소스로 낸다. MCP 공식 확장 SEP-2640(Skills over MCP)의 서버 쪽 구현이다. 문서로만 읽었고 실행하지 않았다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 도구 정의 크기(2026-12-02, 저장된 2026-12-01 로그로 셈): 내장 서버 도구 44개의 모델용 JSON(이름·설명·입력 스키마)은 17,558토큰(`o200k_base`), Cloudflare `generateTypesFromJsonSchema` TypeScript로 바꾸면 21,720토큰(+24%)이다. 다섯 서버 도구 412개 중 `outputSchema`가 있는 도구는 Mastra의 1개뿐이었다. [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Client SDK

- `@mastra/client-js`의 `new MastraClient({ baseUrl })` → `getWorkflow('signupFormWorkflow').createRun()` → `run.startAsync({ inputData })`로 워크플로를 HTTP로 실행했다. 문서는 브라우저용 SDK라고 하며 Node 스크립트에서 돌렸다. 0.129초. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Observed results

- 세 입력(free 정상, team 정상, 다섯 군데 틀린 입력)이 각각 `create-account`, `route-to-sales`, `reject-form`으로 갔고 모두 Success였다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- normalize-form 출력에서 이름 공백 정리(`"  김  프론트 "` → `"김 프론트"`), 이메일 소문자화, 전화번호 `+82-10-1234-5678`을 확인했다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 틀린 입력의 `errors`: `name: 비어 있음`, `email: 형식 오류`, `agreeTerms: 약관 미동의`, `seats: team은 2석 이상`, `phone: 휴대폰 번호 아님`. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 수치는 [[2026-12-01-mastra]]의 metrics 파일(`metrics/2026-12-01-mastra.md`)에 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Limits and gotchas

- 기본 템플릿이 무겁다: 셸 샌드박스, 웹 검색, 스케줄, Observational Memory가 켜져 있어 작은 기능부터 붙이려면 지우는 일이 먼저다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- MCP 프로토콜 버전이 엇갈린다. 내장 서버는 2025 개정판으로 응답하고 `MCPServer`는 `2026-07-28`만 받는다. (추정) 2026-07-28을 지원하지 않는 클라이언트는 `MCPServer`에 붙지 못할 수 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 빠르게 바뀐다: 분석 당일 커밋이 있었고, `create-mastra` npm dist-tag가 기능 브랜치별로 수십 개, 알파는 1.41.0-alpha.18이었다. 버전 고정을 권한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `PORT`로 포트를 바꿀 수 있다. `MASTRA_HOST=localhost`를 주면 `[::1]`에만 바인딩됐다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Security and privacy

- 사용 통계는 세 곳에서 `us.posthog.com`으로 기본 전송되고 셋 다 `MASTRA_TELEMETRY_DISABLED`(`1`, `true`, `yes`)로 꺼진다. [[cautions]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- CLI(`create-mastra`, `mastra`) 통계: 명령과 인자 일부, OS·Node·CLI 버전, 패키지 매니저, `machine_id`로 호스트 이름 원문, `disableGeoip: false`. 고유 id는 `~/.mastra/analytics.json`에 저장한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- Studio 브라우저 통계: `posthog-js`를 초기화하고 Brave이거나 비활성화 값이면 건너뛴다. 환경변수를 주면 Studio HTML에 `window.MASTRA_TELEMETRY_DISABLED = '1'`이 들어간다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 서버 통계(`@mastra/core/telemetry`): 제공자·모델별 토큰 사용량과 기능 사용. 호스트 이름, 프로젝트 경로, git remote는 해시로 보낸다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 환경변수 없이 `npx mastra --version`을 한 번 실행했더니 `~/.mastra/analytics.json`(111바이트, `distinctId`, `sessionId`)이 생겼다. (추정) 세션 시작 이벤트도 나갔다. 네트워크는 잡아 보지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `mastra dev` 기본 바인딩은 `*:<port>`이고 `/api/tools`가 LAN IP로 200을 돌려줬다. (추정) 같은 네트워크에서 다른 REST 경로(도구 실행, 워크플로 시작, 에이전트 호출)도 열린다. 막으려면 `MASTRA_HOST=localhost` 또는 `server.host`. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 내장 MCP `call_agent`는 등록된 모든 에이전트를 부를 수 있고, 기본 템플릿 에이전트에는 `LocalSandbox` 셸 샌드박스가 붙어 있다. 키가 있을 때의 동작은 확인하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 트레이스에는 입력·출력이 그대로 저장된다(이메일, 전화번호 확인). 기본 `SensitiveDataFilter`는 `password`, `token`, `secret`, `key`, `auth`, `ssn` 같은 키 이름만 가린다. 개인정보를 다루면 필드 목록을 늘려야 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `create-mastra`는 템플릿을 받을 때 `npx degit`을, 스킬 설치 때 `npx skills add`를 실행한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Use cases

- 폼 검증·변환·분기 같은 결정적 서버 로직을 워크플로로 떼어 Studio에서 입력을 바꿔 돌리고 트레이스로 단계별 입출력을 남긴다. 해 봤다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 기존 TS 앱의 화면에서 `@mastra/client-js`로 워크플로를 부른다. 워크플로 호출까지 해 봤다. (아이디어) 문서의 Express, Hono, NestJS 서버 어댑터로 기존 서버에 붙이기는 시험하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 사내 규칙 도구를 `MCPServer`로 내놓아 코딩 에이전트가 쓰게 한다. curl과 `MCPClient` 호출까지 해 봤고 에이전트 등록은 명령만 적었다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (아이디어) 레거시 현대화에서 같은 입력을 as-is/to-be API에 보내는 비교 단계를 `.parallel()`로 묶어 실행마다 트레이스를 남긴다. 데이터셋·실험 기능과 함께 쓰는 것도 시험하지 않았다. [[legacy-modernization]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- (아이디어) 자연어 요청을 받아 결정적 워크플로를 부르는 폼 도우미 에이전트. `OPENAI_API_KEY`가 있어야 확인할 수 있다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## Related

- [[mcp]] — 내장 `/api/mcp`와 `MCPServer`로 MCP 서버를 내놓는 방식, 프로토콜 버전 차이.
- [[agent-skills]] — `create-mastra`가 기본으로 실행하는 `npx skills add mastra-ai/skills`(CLI는 [[skills-cli]]).
- [[agents-md]] — 템플릿이 넣는 `AGENTS.md`와 `CLAUDE.md`.
- [[legacy-modernization]] — as-is/to-be 비교 워크플로 아이디어.
- [[claude-code]] — Studio가 보여 주는 `claude mcp add` 등록 명령, `create-mastra`가 PATH에서 찾는 에이전트.
- [[cautions]] — 텔레메트리, 바인딩, 트레이스 개인정보 주의점 순위.
- [[2026-12-01-mastra]] — 원문 글.
- [[skills-over-mcp]] — `MCPServer` `skills` 옵션이 서버 쪽 구현(문서).
- [[code-mode]] — 내장 서버 도구 정의의 토큰 크기와 코드 모드 비교.
