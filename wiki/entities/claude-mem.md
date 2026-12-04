---
name: claude-mem
description: 훅으로 받은 도구 호출을 두 번째 모델(관찰자)이 요약해 SQLite FTS5 + Chroma에 쌓고 다음 세션에 색인을 주입하는 코딩 에이전트 메모리 플러그인. 설치 전에 기본값(분석·자동 업데이트·광고·비밀값 가리기)과 설치기 동작을 확인하거나 agentmemory·agentsview와 견줄 때 읽는다.
aliases: ["claude-mem", "Claude-Mem", "클로드 멤", "thedotmack/claude-mem", "cmem", "CMEM Pro", "npx claude-mem install", "mem-search", "worker-service.cjs", "get_observations"]
metadata:
  type: tool
  repo: thedotmack/claude-mem
  homepage: https://docs.claude-mem.ai/
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, MCP, Claude Code, 개인정보]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-claude-mem]
  goals: [context-cost]
  use_when: "비밀값 없는 개인 프로젝트에서 세션 사이 기억을 요약된 색인으로 이어 가고 싶고, 계정 없이 설치해 분석·자동 업데이트·비밀값 가리기 기본값을 바꿔 쓸 수 있을 때. 실제 에이전트 연결과 진짜 관찰자 모델은 써 보지 않았다(1회)."
  avoid_when: "업무 코드가 외부 모델로 나가면 안 되는 장비, 스스로 업데이트되는 도구를 두기 어려운 환경, 지난 세션을 찾아보기만 하면 되는 경우(agentsview·agentmemory가 LLM 없이 더 단순)."
  install_risk: high
  cost: "설치기 미실행. 관찰자 요청은 도구 호출마다 1번(세션 1개 6번·본문 합 84,636자, 대역 모델 1회), Chroma를 켜면 캐시 약 1GB(uv 825MB + Chroma 167MB + Python 70MB), 훅 한 건 114~428ms"
  evidence: one-run
---

## Current picture

- claude-mem v17.2.2(커밋 1b4532d)는 Claude Code 등의 훅이 넘긴 프롬프트와 도구 호출을 로컬 Bun 워커가 받아 관찰자 모델에게 요약시키고, 관찰과 세션 요약을 `~/.claude-mem/claude-mem.db`에 쌓는다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 설치기 `npx claude-mem install`은 실행하지 않았다. 레포의 `plugin/scripts/worker-service.cjs`를 가짜 HOME에서 직접 띄우고 합성 훅 이벤트 세션을 넣어 확인했다. 실제 에이전트는 붙이지 않았다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 관찰자는 가짜 HOME에 로그인이 없어 쓸 수 없었고, OpenAI 호환 제공자를 127.0.0.1의 대역 서버(미리 쓴 XML을 돌려줌)로 돌려 파이프라인만 확인했다. 진짜 모델의 관찰 품질은 보지 못했다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 저장, 세션 시작 주입, MCP 검색 3단계(`search` → `timeline` → `get_observations`)는 동작했다. 세 번째 세션에 들어온 색인은 801자였다(관찰 3건·요약 2건, 1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 가장 중요한 주의점: 도구 입력·출력이 통째로 관찰자 모델에 가고 `tool_uses` 표에 원문으로 남는다. 비밀값 가리기 `CLAUDE_MEM_REDACT_ENABLED`는 기본 `false`다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 기본값: 익명 분석 on(PostHog), `CLAUDE_MEM_AUTO_UPDATE` `true`, 세션 시작 메시지의 유료 체험 안내 on. 설치기는 유료 관찰자 CMEM Pro를 미리 선택해 둔다(코드 확인). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- README 끝에 제3자 암호화폐 토큰 CMEM 소개와 Base 체인 계약 주소가 있다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 색인만 먼저 주고 본문은 번호로 꺼내는 설계는 말한 대로 동작했다(세 번째 세션 주입 801자, 훅 114~428ms, 1회). 그러나 분석·자동 업데이트·광고가 기본으로 켜져 있고 비밀값 가리기는 꺼져 있어, 이 기본값을 바꿔 쓸 때만 권한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (판정) 한계: 관찰자(LLM) 없이는 관찰과 요약이 0건이었다. 원문을 그대로 쌓는 [[agentmemory]]·[[agentsview]]와 달리 LLM 호출이 필수이고 도구 호출마다 1번 나간다(1회). 셋을 같은 과제로 나란히 잰 적은 없다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (판정) 근거 강도: 합성 훅 이벤트 4세션, 대역 관찰자, 관찰 3~4건짜리 1회 실험이다. 실제 Claude Code 연결, 진짜 관찰자 모델, 수백 건 기록에서의 주입 크기와 검색 순위는 판단 밖이다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (판정) install_risk high: 설치기가 Bun·uv를 `curl | bash`로 설치하고, `~/.local/bin`에 실행 파일을 두고 셸 rc에 PATH 줄을 더하고, 에이전트마다 훅을 등록한다(코드 확인, 미실행). 자동 업데이트와 분석이 기본 on이다. 순위는 [[cautions]] 28·29번, [[cautions-medium-2]] 183~185번, [[cautions-low-2]] 426·427번. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (판정) 비용: 세션 1개(도구 호출 5건 + 요약)에 관찰자 요청 6번, 본문이 9,403자에서 19,640자로 커져 합 84,636자였다(시스템 프롬프트 7,612자, 대역 모델 1회). Chroma를 켜면 캐시가 약 1GB 생긴다. MCP 도구 21개 정의는 16,808자다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## What it is

- 흐름: 훅 → 로컬 워커(Bun HTTP 서비스) → 관찰자 모델이 관찰(`<observation>`)과 세션 요약(`<summary>`) XML 작성 → SQLite FTS5 + Chroma → 다음 세션 SessionStart에 색인 주입. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- Claude Code용 `plugin/hooks/hooks.json`은 이벤트 아홉 개를 건다: Setup, SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SubagentStop, SessionEnd. 훅 명령은 `claude-mem hook claude-code <event>` 꼴이다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 관찰자 제공자 기본값은 `CLAUDE_MEM_PROVIDER` `claude`(Claude Code 로그인 사용, `CLAUDE_MEM_CLAUDE_AUTH_METHOD` `subscription`), 모델 `haiku`다. 다른 제공자: gemini, openrouter, openai-compatible, 호스팅 CMEM Pro(cmem-gateway). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- MCP 서버 `plugin/scripts/mcp-server.cjs`(stdio)의 `tools/list`는 21개를 돌려줬다. README가 소개하는 것은 `search`, `timeline`, `get_observations` 세 개다. 나머지에 `save_memory`, `get_tool_uses`, `dumb_search`, `work_state_write`, `smart_search`, `build_corpus` 등이 있다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 뷰어는 워커 주소의 `/`(My Work)와 `/viewer`(Memory timeline)다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- README 기준으로 Claude Code, Codex, Cursor, OpenCode와 11개 에이전트를 지원한다. 플러그인에 스킬 30개가 들어 있다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 관찰 언어·유형은 모드(`CLAUDE_MEM_MODE`, 기본 `code`)가 정한다. README에 따르면 `code--ko`가 관찰을 한국어로 쓴다(써 보지 않음). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## How to run

- 실제로 동작한 기동(설치기 없이): `env -i HOME=<가짜 HOME> CLAUDE_MEM_DATA_DIR=<가짜 HOME>/.claude-mem CLAUDE_MEM_WORKER_PORT=37877 CLAUDE_MEM_WORKER_HOST=127.0.0.1 DO_NOT_TRACK=1 CLAUDE_MEM_TELEMETRY=0 bun plugin/scripts/worker-service.cjs start`, 종료는 `... worker-service.cjs stop`. Bun 1.4.5 릴리스 바이너리를 썼다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 합성 훅 이벤트: Claude Code 형식 JSON(`session_id`, `cwd`, `transcript_path`, `hook_event_name`, `prompt`, `tool_name`, `tool_input`, `tool_response`)을 `bun plugin/scripts/worker-service.cjs hook claude-code <context|session-init|observation|file-context|summarize|session-end>`의 stdin에 넣었다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 대역 관찰자 설정: `"CLAUDE_MEM_PROVIDER": "openai-compatible"`, `"CLAUDE_MEM_OPENAI_COMPAT_BASE_URL": "http://127.0.0.1:37878/v1"`, `"CLAUDE_MEM_OPENAI_COMPAT_MODEL": "mock-observer"`. 스트리밍 `/chat/completions` 요청이 왔다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 자동 업데이트는 환경변수로 끌 수 없고 `settings.json`의 `"CLAUDE_MEM_AUTO_UPDATE": "false"`로만 꺼진다(코드 주석과 실행 설정). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (문서·코드 기준, 미실행) 계정 없는 설치: `DO_NOT_TRACK=1 CLAUDE_MEM_ONLINE_OPTIN=false npx claude-mem install --provider claude`, 분석 끄기 `npx claude-mem telemetry disable`. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 프로젝트 이름은 git 루트 폴더 이름으로 잡혔다. git 저장소 안의 하위 폴더에서 돌리자 상위 저장소 이름이 프로젝트가 됐다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## Observed results

- 관찰자가 준비되지 않은 상태(`claude_cli` `setup_required`)에서 세션을 넣으면 훅은 모두 exit 0, 프롬프트 1건과 `tool_uses` 5건은 저장됐지만 관찰과 요약은 0건이었다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 대역 관찰자로 세션 두 개를 넣자 관찰 3건(discovery, bugfix, feature)과 요약 2건이 생겼다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 세 번째 세션 SessionStart의 `additionalContext`는 801자였다: 지침 파일 경로 한 줄, 관찰 번호·시각·유형 기호·제목 한 줄씩, 가장 최근 요약의 Investigated/Learned/Completed/Next Steps/Notes. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 첫 세션 SessionStart의 `additionalContext`(594자)에는 "30 Day Free Trial ... https://cmem.ai/pro?from=welcome-hint" 문구가 들어 있었다. 첫 관찰이 생긴 뒤에는 `systemMessage`에만 남았다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `search`는 번호·제목·읽기 토큰 어림값 표를, `timeline`은 앵커 앞뒤의 프롬프트·관찰·요약을, `get_observations`는 고른 번호의 본문·사실·파일 목록을 돌려줬다. 응답 2~75ms. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `save_memory`로 한국어 메모를 저장했고 제목으로 검색해 찾았다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 한국어로 바꿔 말한 질의 "요청이 실패할 때 다시 시도": Chroma 끔(FTS5만) 0건, Chroma 켬 관찰 3건 전부(재시도 관찰이 위). 관찰이 영어이고 3건뿐이라 순위 판단은 어렵다([[korean-search]]). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- Chroma는 `uvx --python 3.13 ... --from chroma-mcp==0.2.6 chroma-mcp`로 뜬다. 준비 시작부터 연결까지 16초, 가짜 HOME에 uv 캐시 825MB·Chroma 캐시 167MB·Python 70MB가 생겼다(1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `<private>`로 감싼 프롬프트 부분은 `user_prompts`에 저장되지 않았고 DB 파일과 관찰자 요청 기록에서 0건이었다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 훅 한 건은 114~428ms였다(합성 이벤트). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## Limits and gotchas

- 관찰자 요청은 도구 호출마다 1번이고 같은 세션에서는 앞 대화가 누적된다: 요청 본문 9,403자 → 19,640자, 세션 합 84,636자, 세 세션 11번에 147,101자(대역 모델, 1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `CLAUDE_MEM_FILE_READ_GATE_ENABLED` 기본 `true`: 코드상 관찰 이력이 있는 32KB 이상 파일을 1행부터 통으로 읽으려 하면 PreToolUse 훅이 막을 수 있다(8줄 파일로는 발동하지 않았고 직접 보지 못함). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 워커가 쓰는 `~/.claude-mem/RULES-AND-TOOLS.md`는 할 일 목록을 내장 도구 대신 `work_state_write`로 관리하라고 에이전트에게 지시한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `/api/settings`가 돌려준 설정 키는 271개였다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- Cloud Sync는 `CLAUDE_MEM_CLOUD_SYNC_HUB_URL`이 비어 있어 꺼져 있지만 `CLAUDE_MEM_CLOUD_SYNC_DEVICE_ID`는 첫 기동에 만들어 settings.json에 적혔다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- README Quick Start 첫 문단은 AI 에이전트에게 설치 방법(`npx claude-mem install --setup browser`)을 일러 준다. 레포를 읽는 에이전트가 따라 하지 않게 주의한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## Security and privacy

- 관찰자 프롬프트에는 사용자 요청, 도구 이름, 작업 폴더 절대 경로, 도구 입력·출력 원문(읽은 파일 내용 포함)이 들어간다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 기본 설정에서 `cat .env.local` 출력의 가짜 키 `sk-live-FAKE…`가 관찰자 요청에 실렸고 `tool_uses.tool_response`에 원문으로 남았으며 MCP `get_tool_uses({"ids":[3]})`로 다시 나왔다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- `CLAUDE_MEM_REDACT_ENABLED`를 `true`로 바꾸자 같은 키가 요청과 DB에서 `<redacted type='openai_key'/>`로 바뀌었다. 함께 넣은 가짜 `ghp_FAKE…` 값은 남았다(지어낸 값이 실제 형식과 달랐을 수 있음). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 분석: `src/services/telemetry/consent.ts`의 판단 순서는 `DO_NOT_TRACK` → `CLAUDE_MEM_TELEMETRY` → `telemetry.json` → 기본 on. 호스트 `https://us.i.posthog.com`, `disableGeoip: false`, 가린 오류 메시지·스택 포함(`CLAUDE_MEM_TELEMETRY_ERRORS=0`으로 끔). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 분석 호스트를 로컬 서버로 돌려 받은 `worker_started` 이벤트의 속성: version, os, os_version, arch, runtime, locale, provider, mode, ide, db_observation_count, db_session_count, db_project_count, db_size_mb, obs_count_7d 등과 설치 UUID. 프롬프트·경로·프로젝트 이름은 없었다. 다른 이벤트는 받아 보지 못했다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 설치기(`src/npx-cli/commands/install.ts`, 미실행): 대화형이면 업무용 이메일을 묻고(Enter로 건너뜀, 입력 시 `https://cmem.ai/api/waitlist`로 전송), 관찰자 선택에서 `initialValues: ['cmem']`로 CMEM Pro가 미리 선택된다. CMEM Pro는 브라우저 로그인 뒤 결제 페이지로 간다(README: 결제 수단 요구, 30일 체험). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 설치기 로그인 조건: `--provider claude`·`--provider host`·비대화형 기본값은 로그인 없음. `--provider gemini|openrouter|codex`는 `providerNeedsAccount`가 로그인을 요구한다. 로그인 시작 요청에 `device_name`, `install_state`, 최근 28일 날짜별 관찰 수·토큰 합(`usage_summary`)이 실린다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 설치기는 Bun을 `curl -fsSL https://bun.sh/install | bash`, uv를 `curl -LsSf https://astral.sh/uv/install.sh | sh`로 설치하고, 실행 파일을 `~/.local/bin`에 두며 PATH에 없으면 `.zshrc`/`.bashrc`에 export 줄을 더한다(코드 확인). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 자동 업데이트: 워커가 하루 한 번 `https://raw.githubusercontent.com/thedotmack/claude-mem/main/releases/promoted-release.json`을 확인한다. 코드 주석에 따르면 이 과정에서 Claude Code의 thedotmack 마켓플레이스 백그라운드 업데이트를 끈다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 홍보 문구 출처는 `src/shared/pro-promo.ts`: 세션 시작 배너, 컨텍스트 배너, 첫 세션 안내, 설치기, 뷰어 머리말에 싣는다고 주석에 있다. 뷰어에도 Cloud Sync 30일 안내 카드가 기본으로 떴다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 워커는 127.0.0.1에 묶였고, `Origin: https://evil.example` 요청은 403, 토큰 없는 로컬 `GET /api/settings`는 200이되 키 값은 `****`였다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- README 끝 "What About CMEM?" 절: 제3자가 만든 토큰을 제작자가 공식으로 받아들였다는 설명과 Base 체인 계약 주소. `docs/i18n/README.ko.md`에도 있다. `plugin/modes/meme-tokens.json`(Solana 밈코인 감시 모드)도 들어 있으나 기본 모드가 아니다. 주입 결과에 토큰 문구는 없었다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 기본 `true`인 다른 수집: `CLAUDE_MEM_MEDIA_CAPTURE_ENABLED`(스크린샷 보관), `CLAUDE_MEM_DELIVERABLES_ENABLED`(산출물 복사). 직접 보지는 않았다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## Use cases

- (아이디어) 비밀값 없는 개인 프로젝트에서 분석·자동 업데이트를 끄고 세션을 이어 가기. 실제 에이전트에 붙여 보지 않았다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] 작업에서 세션마다 생기는 발견·결정을 관찰로 남기기. 업무 코드와 화면 데이터가 관찰자로 나가므로 관찰자 위치와 비밀값 가리기를 먼저 정해야 한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 관찰자를 로컬 OpenAI 호환 서버로 돌려 이 도구가 모델에 보내는 내용을 전부 기록해 보는 점검 절차(직접 해 봄). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## Related

- [[agent-memory]]: 같은 자리의 비교 노드. claude-mem은 LLM 요약형이다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[agentmemory]]: 훅 + 상주 서버는 같지만 키 없이 원문을 쌓는다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[agentsview]]: 훅·서버 없이 세션 파일을 사후 색인한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[qmd]]: 문서 검색으로 메모리를 대신한다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[mcp]], [[hybrid-search]], [[korean-search]], [[claude-code]]. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
