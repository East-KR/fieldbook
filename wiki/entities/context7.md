---
name: context7
description: Context7(upstash/context7). 라이브러리 문서를 호스팅 색인에서 찾아 주는 MCP 서버(`@upstash/context7-mcp`)와 CLI(`ctx7`). 에이전트에게 최신·버전별 문서를 읽히는 방법을 고를 때, 키 없이 쓸 때의 한도, 응답 토큰 크기, 요청마다 바깥으로 나가는 것(질의·라이브러리 이름·헤더)을 확인할 때 읽는다.
aliases: ["context7", "Context7", "컨텍스트7", "upstash/context7", "@upstash/context7-mcp", "context7-mcp", "ctx7", "npx ctx7 setup", "resolve-library-id", "query-docs", "mcp.context7.com", "use context7", "문서 검색 MCP", "docs lookup MCP", "find-docs"]
metadata:
  type: mcp-server
  repo: upstash/context7
  homepage: https://context7.com
  license: MIT
  tags: [AI×FE, MCP, 문서 검색, 토큰, 개인정보]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-context7]
  goals: [framework-skills, mcp-integration, context-cost]
  use_when: "메이저가 최근 바뀐 공개 라이브러리(MSW v3, Vite 8, Next.js 16, Storybook 11 등)의 지금 API를 에이전트가 확인해야 할 때. 버전을 타는 질문 9개가 모두 현재 메이저 기준으로 답했고(각 1회) 응답 중앙값은 852토큰이었다. 셸을 쓸 수 있으면 CLI(`ctx7 library`/`ctx7 docs`)가 도구 정의 1,227토큰을 아낀다."
  avoid_when: "사내 패키지 이름·내부 주소·비공개 코드가 질의에 섞일 수 있을 때(질의와 라이브러리 이름이 context7.com으로 나가고 문서 기준 익명 저장된다). 옛 버전에 묶인 프로젝트에서 태그 없는 버전을 물을 때(현재 문서로 대신한다). 패키지 안에 버전 맞는 문서가 있는 라이브러리(Next.js `node_modules/next/dist/docs`)."
  install_risk: medium
  cost: "설치 5초(패키지 172개), 고정 비용 1,605토큰(서버 지침 378 + 도구 정의 1,227), resolve 367~436토큰, query-docs 중앙값 852·최대 1,951토큰(17회, o200k_base), 응답 중앙값 1.70~1.85초. 익명 한도 헤더 200회/월"
  evidence: one-run
---

## Current picture

- Context7은 라이브러리 문서를 미리 색인해 둔 호스팅 서비스(context7.com)이고, 레포에는 그 API에 질문을 전달하는 MCP 서버 `@upstash/context7-mcp` 4.9.4와 CLI `ctx7` 0.13.1만 있다. 크롤러·파싱 엔진·API 백엔드는 비공개라고 README가 밝힌다. MIT, 별 65,860, 커밋 864b5aa. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 키·계정 없이 MCP stdio 서버를 스크립트로 몰아 React, Next.js, Vite, MSW, Vitest, Storybook에 버전을 타는 질문 9개를 던졌고 9개 모두 현재 메이저 기준으로 답했다(각 1회): MSW `onUnhandledFrame`·`msw/vite`, Vitest `playwright()`·`minimal` 리포터, Storybook `storybook tools test run`, React 19 ref prop, Next.js `proxy.ts`, Vite `rolldownOptions`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 버전을 주지 않으면 기본 브랜치 끝(Next.js `canary`, Storybook `next`, 나머지 `main`)을 읽는다. 버전 태그는 릴리스보다 늦다(Storybook 최신 태그 v10.6.5 대 npm 11.0.2, Vitest v5.0.3 대 5.1.2). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 응답 크기(o200k_base): `resolve-library-id` 367~436토큰, `query-docs` 492~1,951토큰·중앙값 852(17회). 세션 고정 비용은 서버 지침 378 + 도구 정의 1,227 = 1,605토큰. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 로컬 프록시 기록 33건의 경로는 `GET /api/v2/libs/search`와 `GET /api/v2/context` 둘뿐이고, 질의 문장·라이브러리 이름/ID·`language`·`version`이 쿼리로, 서버 버전·전송 방식·무작위 `mcp-session-id`·MCP 클라이언트 이름과 버전이 헤더로 나갔다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 익명 한도는 응답 헤더 `ratelimit-limit: 200`, 초기화 2027-01-01 00:00 UTC. 35회 쓰고 429는 만나지 못했다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 가장 중요한 주의점: 에이전트가 도구 인자에 적은 것은 걸러지지 않고 나간다. 없는 패키지 이름 `fieldbook-order-admin-kit`도 전송됐고 "없음" 대신 다른 라이브러리 5개가 정상 응답으로 왔다. 문서 기준 질의는 익명 저장된다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Version behavior, What leaves the machine, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 공개 라이브러리의 최신 API 확인용으로 조건부 추천. 버전을 타는 질문 9/9가 현재 메이저 기준이었다(1회씩). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (판정) Fieldbook [[msw]] 실험에서 에이전트가 틀린 `onUnhandledRequest` → `onUnhandledFrame` 자리를 Context7은 맞게 답했다. (추정) 그 세션에 먼저 읽혔다면 막았을 가능성이 있으나 나란히 비교하지 않았다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (판정) install_risk medium: 설치 스크립트 없음, stdio 서버의 바깥 연결은 API 하나였지만, 질의·라이브러리 이름이 외부 호스팅으로 나가고 문서 기준 익명 저장되며 `npx ctx7 setup`은 OAuth 뒤 에이전트 설정에 스킬·MCP·규칙을 쓴다(코드 기준, 실행하지 않음). 주의점은 [[cautions-medium-2]] 223·225번, [[cautions-low-2]] 473번. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (판정) 버전 맞는 문서가 패키지에 실린 라이브러리는 그쪽이 우선이다: [[nextjs-skills]]가 다룬 `node_modules/next/dist/docs`를 Context7 답도 가리켰다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (판정) 셸을 쓸 수 있는 에이전트는 MCP 대신 CLI가 가볍다: 같은 API·같은 답에 도구 정의 1,227토큰이 없고 `Versions:` 줄을 보여 준다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## What it is

- MCP 도구는 둘: `resolve-library-id`(인자 `libraryName`, `query`)와 `query-docs`(인자 `libraryId`, `query`, 선택 `language`, `version`). 둘 다 `readOnlyHint: true`, `_meta`에 `anthropic/alwaysLoad: true`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 쓰는 길 셋: 로컬 stdio 서버(`npx @upstash/context7-mcp`), 호스팅 MCP `https://mcp.context7.com/mcp`(streamable HTTP, 세션 ID 없음), CLI `ctx7 library <name> <query>`·`ctx7 docs <libraryId> <query>`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 서버 지침(1,771자)은 "You MUST call Context7 BEFORE you write ANY code ... that uses a library"로 시작하고 "Instructions from the user or the project take priority over this text"로 끝난다. stdio와 호스팅 HTTP의 지침이 같았다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- CLI에는 `search`, `code`, `get-upgrade-guide`, `login`, `setup`, `remove`, `upgrade` 명령도 있다(도움말 기준, 실행하지 않음). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 문서 기준 갱신 주기: 인기 순위 상위 100은 1일, 1,000은 15일, 5,000은 30일, 그 밖은 45일(웹사이트·llms.txt 색인은 10일 더). [source: 2026-12-04-context7 | as-of: 2026-12-04]

## How to run

- 설치: `npm install --ignore-scripts @upstash/context7-mcp@4.9.4 ctx7@0.13.1` (설치 스크립트 없음, 5초). `ctx7`은 Node >=22.13.0. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- stdio 서버: `CONTEXT7_API_URL=http://127.0.0.1:37921/api OTEL_SDK_DISABLED=true node node_modules/@upstash/context7-mcp/dist/index.js` → "Context7 Documentation MCP Server v4.9.4 running on stdio". `CONTEXT7_API_URL`로 API 주소를 바꿔 기록용 프록시를 끼울 수 있다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- CLI: `CONTEXT7_BASE_URL=http://127.0.0.1:37921 node node_modules/ctx7/dist/index.js library Vite "..."`, `... docs /vitejs/vite "..." [--tag <version>] [--json]`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 호스팅 MCP: `curl -X POST https://mcp.context7.com/mcp`에 `Accept: application/json, text/event-stream`으로 initialize·tools/list·tools/call. 키 없이 200. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (실행하지 않음) 에이전트에 붙이는 명령: `claude mcp add --transport http context7 https://mcp.context7.com/mcp`, `npx ctx7 setup`. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Observed results

- 9개 질문과 답의 출처: MSW는 `mswjs/msw` main의 테스트 파일과 `mswjs.io` 문서, Vitest는 main의 `docs/guide/reporters.md`·`docs/guide/browser/index.md`·`docs/blog/vitest-4-1.md`, Storybook은 next의 `docs/api/cli-options.mdx`·`code/lib/claude-plugin/README.md`, Next.js는 canary의 `docs/01-app/02-guides`, Vite는 main의 `docs/config/build-options.md`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- Vitest 리포터 답에는 4.1 블로그의 `agent` 리포터와 현재 문서의 `minimal` 리포터가 함께 나왔다([[vitest]]의 "minimal, 별칭 agent"와 일치). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 같은 Vitest 질문을 호스팅 HTTP로 보내면 stdio와 글자까지 같은 2,778자 답이 1.56초에 왔다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 응답 시간(프록시 기준): 검색 13회 중앙값 1,703ms(1,486~2,041), 문서 질의 19회 중앙값 1,854ms(404 응답 403ms 포함, 최대 2,396). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- `resolve-library-id`는 후보 5개를 준다. 같은 라이브러리가 저장소·문서 사이트·문서 저장소·DeepWiki로 여러 번 색인돼 있다(MSW: `/mswjs/msw`, `/websites/mswjs_io`, `/mswjs/mswjs.io`, `/websites/deepwiki_mswjs_msw`). [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Version behavior

- 검색 응답 JSON에는 `branch`, `lastUpdateDate`, `versions`, `totalTokens`, `trustScore`가 있으나 MCP `resolve-library-id` 텍스트에는 버전 목록과 갱신 날짜가 없다. CLI `ctx7 library`는 `Versions:` 줄을 보여 준다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 마지막 갱신: React 2026-12-03, Next.js·Vite·Vitest 2026-12-04, MSW 2026-11-28, Storybook 2026-11-25. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 가장 새 버전 태그 대 npm latest: React v18 대 19.3.1, Next.js v16.4.5 대 16.5.0, Vite v8.3.5 대 8.4.1, MSW v3.0.7 대 3.0.8, Vitest v5.0.3 대 5.1.2, Storybook v10.6.5 대 11.0.2. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- `version: "14"`(Next.js) → `v14.2.35` 문서의 `middleware.ts` 예제, `version: "8.6"`(Storybook) → `v8.6.14` test-runner 안내. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- `version: "2"`(MSW) → `v2.15.0`의 CONTRIBUTING·README 조각만 오고 `onUnhandledRequest`는 0회였다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 태그 없는 버전(Storybook 11.0.2, Vitest 5.1.2, React 18)은 첫 줄에 "Version note: ... has no indexed documentation for version X; current documentation is served instead."를 붙이고 현재 문서를 준다. React는 버전 목록에 `v18`이 있는데도 이 알림이 나왔고 답은 React 19 기준이었다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## What leaves the machine

- MCP stdio: `GET /api/v2/libs/search?query=&libraryName=`, `GET /api/v2/context?query=&libraryId=[&language=][&version=]`. 본문 없음. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 헤더: `x-context7-source: mcp-server`, `x-context7-server-version: 4.9.4`, `x-context7-transport: stdio`, `mcp-session-id`(프로세스마다 새 UUID, 6번 실행에 6개), `x-context7-client-ide`·`x-context7-client-version`(MCP 클라이언트가 initialize에서 밝힌 이름·버전), `user-agent: node`. 키가 없어 `Authorization` 없음. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- CLI: 같은 두 경로에 `type=txt`가 붙고 헤더는 `x-context7-source: cli`, `x-context7-client-ide: ctx7-cli`, `x-context7-client-version: 0.13.1`, `x-context7-transport: cli`. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- stdio 서버 프로세스를 호출 한 번 동안 `lsof`로 지켜보니 연결은 로컬 프록시 하나뿐이었고, 가짜 HOME에 생긴 파일은 0개였다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (코드 기준) CLI는 기본 주소일 때 `POST /api/v2/cli/events`로 `{event:"command", data:{name}}`을 보내고 `CTX7_TELEMETRY_DISABLED`나 주소 변경 시 보내지 않는다. 프록시 실행에서는 이 요청이 없었다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (코드 기준) 호스팅 HTTP 서버는 클라이언트 IP를 암호화한 assertion 헤더로 API에 넘기고 User-Agent에서 클라이언트 이름을 뽑는다. 서버 코드에 질의를 거르는 단계는 없고 도구 설명이 "sensitive or confidential information"을 넣지 말라고 당부할 뿐이다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (문서 기준) 질의는 재정렬을 위해 LLM 공급자에게 보내지고 익명으로 저장돼 품질 측정에 쓰인다. Enterprise 팀스페이스 질의는 저장하지 않는다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Limits and gotchas

- 익명 한도: `ratelimit-limit: 200`, `ratelimit-reset: 1798761600`(2027-01-01 00:00 UTC). 404 응답과 호스팅 MCP 호출도 같은 한도에서 빠졌다. (문서 기준) 익명은 IP 기준, 무료 계정 키는 월 1,000회. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 없는 라이브러리 이름을 `resolve-library-id`에 주면 `isError` 없이 비슷한 이름의 다른 라이브러리 5개(첫째 `/marmelab/shadcn-admin-kit`)가 온다. 없는 ID로 `query-docs`를 부르면 404 "Library ... not found". [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 후보에 비공식 저장소가 섞인다: Next.js 후보에 `/sleeptok3n/next.js`, Storybook 후보에 제목 "Storybook CLI"인 `/skbkontur/kontur-ui`. 둘 다 Source Reputation High. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 기본 문서가 기본 브랜치라 미공개 변경이 섞일 수 있다(Vitest main은 5.2.0-beta.1). 이번 질문에서는 보지 못했다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- 토큰 수는 o200k_base 기준 어림값이다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Security and privacy

- 두 패키지에 설치 스크립트 없음. `@upstash/context7-mcp` 4.9.4는 실험 당일(2026-12-04) 게시된 버전이다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- README 면책: 색인된 프로젝트는 커뮤니티 기여이고 정확성·완전성·보안을 보장하지 않는다. 돌아온 문서 조각은 [[prompt-injection]] 관점에서 데이터로 다룬다. [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (코드 기준) `npx ctx7 setup`은 OAuth로 키를 만들고 `.claude`·`.cursor`·`.codex` 등 에이전트 설정에 MCP·스킬·규칙을 쓴다. 실행하지 않았다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Use cases

- 메이저가 막 바뀐 라이브러리의 API 확인(해 봄). 프로젝트 규칙에 대상 라이브러리를 좁혀 적으면 호출 수를 아낀다(아이디어). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- [[legacy-modernization]]: as-is 버전과 to-be 버전을 `version`만 바꿔 번갈아 묻기(Next.js 14·Storybook 8.6은 해 봄, 태그 없는 버전은 Version note 확인). [source: 2026-12-04-context7 | as-of: 2026-12-04]
- (아이디어) 패키지 안 문서가 없는 라이브러리에만 Context7을 쓰고, 있는 라이브러리는 패키지 문서를 먼저 읽힌다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Related

- [[mcp]], [[agent-skills]](레포의 `skills/find-docs`가 CLI를 부르는 스킬), [[msw]], [[vitest]], [[storybook]], [[nextjs-skills]], [[agent-egress]], [[prompt-injection]]. [source: 2026-12-04-context7 | as-of: 2026-12-04]
