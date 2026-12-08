---
name: code-mode
description: 코드 모드(Code Mode). 모델이 MCP·내장 도구를 하나씩 호출하는 대신 도구 API를 부르는 코드를 쓰고, 샌드박스나 세션이 그 코드를 돌려 마지막 결과만 모델에게 돌려주는 방식. Cloudflare Code Mode, Claude API 프로그래매틱 도구 호출(PTC), Claude Code Code Mode(`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`), Codex `code_mode`의 차이, 도구 정의를 TypeScript로 바꿨을 때의 토큰 크기, 직접 호출 대비 컨텍스트 절감 측정, 코드가 어디서 돌고 무엇에 닿는지(보안)를 볼 때 읽는다.
aliases: ["Code Mode", "code mode", "코드 모드", "codemode", "@cloudflare/codemode", "createCodeTool", "DynamicWorkerExecutor", "codeMcpServer", "openApiMcpServer", "generateTypesFromJsonSchema", "Programmatic tool calling", "프로그래매틱 도구 호출", "PTC", "allowed_callers", "code_execution_20260120", "code execution with MCP", "CLAUDE_CODE_EXPERIMENTAL_CODE_MODE", "REPL", "code_mode", "features.code_mode.enabled", "code_mode_only", "exec", "Worker Loader", "globalOutbound"]
metadata:
  type: concept
  repo: cloudflare/agents
  homepage: https://blog.cloudflare.com/code-mode/
  license: none
  tags: [AI, MCP, 코드 모드, 토큰, Claude Code]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-02-code-mode, 2026-12-04-playwright-cli, 2026-12-04-dev-browser, 2026-12-08-mcpfs]
---

## Current picture

- 코드 모드는 MCP 도구를 TypeScript API로 보여 주고 모델에게 "코드 실행" 도구 하나만 준다. 모델이 그 API를 부르는 스크립트를 쓰면 샌드박스가 돌리고, 스크립트가 돌려준 값이나 `console.log`만 모델에게 간다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 구현 넷: Cloudflare Code Mode(Agents SDK `@cloudflare/codemode` 0.5.6, 실험), Claude API 프로그래매틱 도구 호출(정식, Python, `code_execution_20260120` 이상), Claude Code Code Mode(v2.1.323 실험, `REPL` 도구, 로컬 세션), Codex `code_mode`(codex-cli 0.172.0에서 under development, 기본 꺼짐). 이 넷은 실행하지 않고 공식 문서·코드·CHANGELOG로 정리했다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 직접 해 본 것 1: Fieldbook이 띄웠던 MCP 서버 다섯 개의 `tools/list`를 Cloudflare `generateTypesFromJsonSchema`로 TypeScript로 바꿔 `o200k_base` 토큰을 셌다. 모델용 JSON 대비 rea는 −12%, Mastra +24%, chrome-devtools-mcp +40%, qmd +22%, Astryx +42%였다. 다섯 합계 JSON 131,317 → TS 137,463토큰. 이름+첫 문장 목록은 9,863토큰(4.2~9.0%). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- TS가 커진 이유: 생성기가 인자 설명을 입력 타입 필드 주석과 JSDoc `@param`에 두 번 쓴다. `@param` 줄을 빼면 JSON과 비슷하거나 작다. 출력 타입은 `outputSchema`가 없으면 `unknown`이고, 다섯 서버 도구 412개 중 `outputSchema`가 있는 것은 Mastra의 1개뿐이었다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 직접 해 본 것 2: chrome-devtools-mcp 모양을 흉내 낸 가짜 DevTools MCP 서버(요청 120개 중 실패 7개, 콘솔 61개)로 "실패한 요청 정리"를 두 방식으로 했다. MCP 호출은 둘 다 18번. 마지막 답을 쓸 때 컨텍스트는 직접 호출 12,800토큰(도구 결과 11,948), 코드 모드 1,845토큰(코드 616 + 결과 443). 모델은 부르지 않았고 호출과 스크립트는 글쓴이가 모델 역할로 만들었다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 도구 정의 고정 비용은 코드 모드가 더 컸다: 도구 4개 서버에서 직접 458토큰, 코드 도구 1개(설명에 TS 포함) 732토큰. 단건 조회에서는 모델 호출 수가 같았다(2번). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Node `vm`은 샌드박스가 아니다: 전역은 `console`·`codemode`뿐이었지만 함수 바인딩의 `constructor.constructor`로 호스트 `process`에 닿았다. Node 문서도 "not a security mechanism"이라고 한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 셸을 언어로 쓰는 이웃: [[mcpfs]]는 도구를 TypeScript API 대신 `--help`가 붙은 실행 파일로 마운트하고, 모델은 코드 대신 `ls`·`grep`·`jq` 파이프를 쓴다. 중간 결과를 모델 밖에 두는 점은 같다(524,879토큰 참조 문서 → `grep` 371토큰, 1회). Anthropic "Code execution with MCP"의 서버별 폴더·도구별 파일 구상을 실제 파일 시스템으로 만든 모양이다. 격리는 샌드박스가 아니라 마운트를 어디에 두느냐(FUSE·VM 게스트 virtio-fs)에 달렸다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 가장 중요한 주의점: 코드가 도는 곳이 구현마다 다르다. Cloudflare는 네트워크 없는 Worker isolate, PTC는 Anthropic 컨테이너, Codex는 V8 isolate, Claude Code는 내 터미널 세션에서 내장 도구와 MCP에 그대로 닿고 auto 모드 분류기는 코드 한 덩어리를 실행 전에 한 번만 본다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 주의점 순위(정리 담당이 2026-12-02에 매김): 코드 모드는 위험을 도구 호출 하나하나에서 스크립트 한 덩어리로 옮긴다. 직접 만든 Node `vm` 실행기는 격리가 아니고([[cautions-medium]] 54번, 관찰), Claude Code Code Mode는 분류기가 코드를 한 번만 보고 샌드박스는 셸에만 적용되며(55번, 문서), 실패한 스크립트 앞의 호출은 남고(244번, 관찰), PTC 컨테이너는 30일 보관·ZDR 아님이다(252번, 문서). [source: 2026-12-02-code-mode | as-of: 2026-12-02]

다른 섹션: Implementations, Claude Code Code Mode, Codex code_mode, Observed results, Security and isolation, When it pays off, Limits and gotchas, Use cases, Related.

## Implementations

- Cloudflare 첫 글 "Code Mode: the better way to use MCP"(Kenton Varda, Sunil Pai, 2025-09-26): Agents SDK가 MCP 스키마로 doc comment 달린 TypeScript를 만들고, 코드는 실행마다 새 Worker isolate(Worker Loader API)에서 돈다. `globalOutbound: null`이면 `fetch()`·`connect()`가 에러를 낸다. 벤치마크 숫자는 없다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Cloudflare 두 번째 글(Matt Carey, 2026-02-20): Cloudflare API 엔드포인트 2,500여 개를 도구로 내면 200만 토큰 이상(코드 모드 없는 비슷한 서버로 117만), `search()`·`execute()` 두 도구로 약 1,000토큰. 측정은 tiktoken. 클라이언트 쪽과 서버 쪽 코드 모드를 나눈다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Cloudflare MCP server portals(2026-03-26 변경 기록): 코드 모드 기본 켜짐, `code` 도구 하나, URL에 `?codemode=search_and_execute`. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- `@cloudflare/codemode` 0.5.6(MIT, README "Experimental"): `createCodeTool`, `DynamicWorkerExecutor`(`timeout` 기본 60000ms, `globalOutbound` 기본 `null`), `codeMcpServer()`(도구 `code` 하나), `openApiMcpServer()`(`search`·`execute`), 최종 응답 약 6,000토큰에서 `--- TRUNCATED ---`. 승인은 업스트림 핸들러나 요청 콜백에서 직접 해야 한다(문서). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 패키지 본 진입점은 Node에서 `Received protocol 'cloudflare:'` 에러로 열리지 않는다. 타입 생성기는 `dist/json-schema-types-D_m9tVnI.js` 조각에서 직접 가져와 Node로 돌렸다(0.5.6 빌드 기준. (추정) 해시가 붙은 파일 이름이라 버전마다 바뀔 수 있다). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- README의 `NodeVMExecutor` 예시는 이름과 달리 `new AsyncFunction(...)`으로 코드를 격리 없이 실행한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Anthropic "Code execution with MCP"(2025-11-04): 서버마다 폴더, 도구마다 `.ts` 파일(`servers/google-drive/getDocument.ts`), 단계적 공개, `search_tools`. 예시 작업 150,000 → 2,000토큰(98.7%). 비용으로 "a secure execution environment with appropriate sandboxing, resource limits, and monitoring"을 든다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Anthropic "advanced tool use"(2025-11-24): PTC 발표. 복잡한 조사 작업 평균 43,588 → 27,297토큰(37%), 예산 예시 200KB → 1KB. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- PTC 문서(정식): 코드에서 부를 도구에 `allowed_callers: ["code_execution_20260120"]`, 코드가 도구를 부르면 `caller` 필드가 붙은 `tool_use`와 컨테이너 ID로 멈추고 앱이 실행한다. 그 결과는 컨텍스트와 토큰 사용량에 들어가지 않는다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- PTC 제약: MCP 커넥터 도구·computer/browser use·`strict: true` 도구 불가, 컨테이너 데이터 최대 30일 보관, ZDR 대상 아님. 내부 숫자: 도구 75개 벤치마크 청구 입력 토큰 약 −38%, τ²-bench 점수 같고 비용 약 +8%, 도구 10~49개 요청 보통 20~40% 절감. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Claude Code Code Mode

- CHANGELOG 2.1.323: "Added Code Mode, an experimental opt-in in which Claude writes JavaScript to call its tools". npm 게시 2026-11-12T20:29Z. 문서 요구 사항 "v2.1.323 or later". [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 켜기: `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`(셸, 사용자 설정, `--settings`). 프로젝트·로컬 설정의 이 변수는 무시된다. 관리 설정에 `"0"`이면 조직 전체 차단. 첫 세션에서 "Yes, turn on Code Mode" 확인. 이번에 실행하지 않았다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 이 맥의 Claude Code 2.1.333 바이너리에 `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` 문자열이 20번 있다(`grep -a -o`). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 코드를 돌리는 도구는 `REPL`. 서브에이전트에 `tools` 목록이 있으면 `REPL`을 넣어야 코드 모드로 일한다. 코드는 `Ctrl+O` 기록 화면의 접힌 Code 줄에서 본다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 요구 사항: 모델 Opus 5.5·Sonnet 5.5·Haiku 5.5·Fable 5.2, 게이트웨이를 거치면 불가, HIPAA·ZDR 조직 불가. 코드 모드 세션에서는 Remote Control, Claude in Chrome, computer use를 쓸 수 없다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- CONFLICT: Claude Code 문서(2026-12-02)는 표면을 "an interactive `claude` session in a terminal"로 정하고 VS Code 패널·데스크톱 앱·클라우드 세션은 안 된다고 한다; CHANGELOG 2.1.332는 "Code Mode sessions in the Agent SDK and `claude -p`"를 고친 항목이 있다. `-p` 지원 여부는 확인하지 못했다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 기다리는 코드는 10분에서 멈추고, auto나 `bypassPermissions`로 시작한 세션은 백그라운드로 두 시간까지. 코드 모드 세션은 코드 모드를 켠 채로만 resume된다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- CHANGELOG에 2.1.323~2.1.334 사이 "Code Mode"가 들어간 줄이 86개다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Codex code_mode

- `codex features list`(0.172.0, 가짜 HOME): `code_mode` under development false, `code_mode_only` under development, `code_mode_tool_search` under development, `code_mode_host` stable true, `js_repl` removed. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 공식 설정 문서: `features.code_mode.enabled` "This feature is under development and off by default.", `features.code_mode.excluded_tool_namespaces`, `features.code_mode.direct_only_tool_namespaces`, `mcp_servers.<id>.omit_tools_from`에 `code_mode` 표면. hooks 문서 "Tool calls from code mode": `PreToolUse`가 막으면 스크립트 안 도구 promise가 reject. CLI 문서 app-server `--code-mode-host`(원격 host, gRPC). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 레포 코드의 `exec` 도구 설명: "Evaluates the provided JavaScript code in a fresh V8 isolate as an async module.", "Runs raw JavaScript -- no Node, no file system, no network access, no console." 중첩 도구는 전역 `tools`, 긴 실행은 `wait`, 값 넘기기는 `store`·`load`. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- PR #13418 "Add code_mode experimental feature" 2026-03-10 병합(본문 "A much narrower and more isolated (no node features) version of js_repl"), #15276 "Code mode on v8" 2026-03-21 병합. 공개 발표 글·사용 안내 페이지는 찾지 못했다. Codex에서 켜 보지 않았다(로그인 필요). [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Observed results

- 다시 띄운 서버(`tools/list`만, 가짜 HOME): rea 7.0.0 274개 412,649바이트 518ms, qmd 2.9.0 5개 11,662바이트 182ms, Astryx 0.7.17 56개 93,678바이트 229ms. Mastra(44개)와 chrome-devtools-mcp 1.14.0(33개)은 저장된 로그를 썼다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 모델용 JSON → codemode TS(`o200k_base`): rea 82,922 → 72,632, Mastra 17,558 → 21,720, chrome-devtools-mcp 6,892 → 9,626, qmd 2,745 → 3,357, Astryx 21,200 → 30,128. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 가짜 DevTools 데모: 직접 호출 모델 호출 19번(하나씩) 또는 4번(독립 호출 묶음), 코드 모드 2번(첫 스크립트 실패 포함 3번). 모델 호출마다 다시 읽는 입력 합(계산, 캐시 없음): 151,771 / 20,968 / 2,631 / 4,663. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 첫 스크립트는 `ReferenceError: URL is not defined`로 실패했다(빈 `vm` 컨텍스트에 `URL` 없음). 실패 전에 MCP 호출 10번이 이미 끝났다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 단건 조회(reqid 17): 직접 1,032토큰, 코드 728토큰. 차이는 스크립트가 헤더를 잘라서이고, 결과 모양을 미리 알았기 때문에 가능했다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Security and isolation

- Cloudflare: 키는 호스트가 쥐고 샌드박스에는 바인딩만 들어간다. 코드가 도구 결과를 전부 읽으니 결과에 비밀값을 넣지 말라고 한다. 승인은 따로 없어 핸들러에서 막아야 한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- PTC: `allowed_callers`는 "not a hard API-level block on direct calls"이며 보안 경계로 쓰지 말라고 한다. 바깥 데이터를 돌려주는 도구는 코드 인젝션 위험을 검증하라고 한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Claude Code: 권한 규칙·`PreToolUse` 훅은 코드 안 호출마다 원래 도구 이름(`Bash`, MCP 도구 이름)으로 걸린다. auto 모드 분류기는 코드를 실행 전에 한 번 보고 실행 중 계산된 값은 못 본다. `ask: ["REPL"]`이면 코드마다 승인. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Claude Code: 샌드박스 설정은 코드가 실행하는 셸 명령에만 적용되고 JavaScript와 파일·웹·MCP 호출은 샌드박스 밖에서 돈다. 셸 훅에는 `cd 'app' && git push`처럼 합쳐진 명령이 올 수 있다. 출력 가리기는 `REPL` `PostToolUse` 훅의 `updatedToolOutput`. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Node `vm`(`codeGeneration.strings: false`): `fetch`·`require`·`process`·`setTimeout` 없음, `eval` EvalError. 하지만 `codemode.get_network_request.constructor.constructor`로 호스트 `process`(node v22.23.3, env 키 66개, 개수만 셈)에 닿았다. `timeout`은 동기 루프만 200ms에 끊었다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (추정) 중간 결과가 모델에 가지 않으니 도구 결과 속 프롬프트 인젝션 문구도 출력에 넣지 않으면 모델에 덜 닿지만, 사람도 중간 결과를 덜 본다. 호출 로그를 따로 남겨야 한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## When it pays off

- 이득: 여러 항목에 같은 호출을 퍼뜨릴 때, 결과가 크고 일부만 필요할 때, 페이지 넘김·조건 분기가 있을 때. 데모에서 MCP 호출 수는 같고 컨텍스트만 12,800 → 1,845토큰. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 손해이거나 이득 없음: 도구 한두 번에 결과가 작을 때(코드 도구 정의가 고정 비용), 단계마다 모델 판단이 필요할 때, 호출 사이 사람 확인이 필요할 때, 결과 모양을 모를 때(`unknown`), 도구가 많은데 TS 변환만 할 때. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 도구 정의를 줄이는 것은 TS 변환이 아니라 "다 싣지 않기"(이름 목록, 검색, 단계적 공개)다: Cloudflare `search()`, Anthropic `search_tools`, Codex `tools.tool_search`. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 브라우저 확인 비용 비교(2026-12-04): 같은 모달 확인(열기·확정·포커스·390px 넘침)을 [[playwright-cli]] 명령 10번(명령 99 + 출력 3,296토큰), Playwright MCP 10번(정의 4,589 + 인자 219 + 출력 3,262토큰), Playwright 스크립트 1번(231 + 73토큰)으로 쟀다. 단 스크립트는 요소 이름을 이미 안다는 전제이고, 실제 QA 세션에서는 스크립트 기준선(103,420토큰)과 CLI 세션(106,670토큰)이 비슷했다. playwright-cli `run-code`가 CLI 안의 코드 모드 역할을 하고, [[dev-browser]]는 스크립트 한 덩어리를 받는 CLI·MCP다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Limits and gotchas

- 샌드박스마다 전역이 다르다(Workers에는 `URL`이 있고 빈 `vm`에는 없다). 실패한 스크립트는 모델 왕복을 하나 더 쓴다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 스크립트가 중간에 실패해도 이미 끝난 호출은 되돌리지 않는다. 쓰기 도구라면 일부만 반영된다. Claude Code 문서도 확인 창에서 아니라고 답하면 이미 끝난 호출의 변경은 남는다고 한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 측정 한계: 토큰은 OpenAI `o200k_base`로 셌고 Claude 토크나이저가 아니다. 데모 데이터는 고정 시드의 가짜다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Use cases

- (가짜 데이터로 해 봄) Chrome DevTools 다단계 디버깅: 네트워크 목록 훑기 → 실패한 요청 상세 → 콘솔 에러 짝짓기를 스크립트 하나로. chrome-devtools-mcp는 MCP 서버라 Claude Code 코드 모드에서도 코드로 부를 수 있지만(문서상 MCP 호출 허용), Claude in Chrome은 코드 모드에서 못 쓴다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) 도구가 많은 서버([[mastra]] 44개, [[rea]] 274개)는 이름 목록·검색을 먼저 적용. rea 이름+첫 문장 목록 7,424토큰(모델용 JSON의 9.0%). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) as-is/to-be 화면의 요청 목록을 스크립트 안에서 맞대고 다른 줄만 받기([[legacy-modernization]]). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) 여러 파일에 반복되는 수정(Claude Code 문서의 첫 사례 "A change that repeats across many files"). 편집이 일어나니 권한 규칙을 먼저 둔다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Related

- [[mcp]] — 도구 정의 크기와 서버별 도구 줄이는 법. 이 노드의 측정 대상 서버들.
- [[claude-code]] — 코드 모드를 실험 기능으로 가진 호스트 에이전트, 권한 모드·훅.
- [[codex]] — `code_mode`를 개발 중인 호스트 에이전트.
- [[chrome-devtools-mcp]] — 데모 서버가 출력 모양을 흉내 낸 서버.
- [[rea]], [[mastra]], [[astryx]], [[qmd]] — 도구 정의 크기를 잰 서버.
- [[mcpfs]] — 도구를 코드 API 대신 실행 파일로 마운트해 셸 파이프라인으로 부르는 방식(리눅스 전용 데모), 도구 422개 마운트의 토큰 실측과 Sonnet 에이전트 실험.
- [[context-compression]] — 도구 결과를 줄이는 다른 방식(압축).
- [[prompt-injection]] — 도구 결과 속 지시가 모델에 닿는 통로.
- [[agent-skills]] — Anthropic 글의 "잘 된 코드를 스킬로 저장" 아이디어.
- [[cautions-medium]], [[cautions-low]] — 54번(Node `vm`은 격리가 아님, 관찰), 55번(Claude Code Code Mode의 코드 한 덩어리, 문서), 244번(실패한 스크립트 앞의 호출은 남음, 관찰), 252번(PTC 컨테이너 30일·ZDR 아님, 문서). [[cautions]]의 "격리·검증이라는 이름과 실제 경계가 다른 것", "승인·점검 단위가 바뀌는 것" 패턴.
