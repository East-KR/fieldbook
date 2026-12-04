---
name: ai-memory
description: 코딩 에이전트(Claude Code, Codex 등)의 훅 기록을 git으로 관리되는 마크다운 위키와 SQLite 색인에 쌓고, 세션이 끝나면 생기는 인수인계(handoff)를 다음 세션 하나에게만 넘기는 Rust 메모리 서버. 릴리스 바이너리로 설치 없이 띄우는 법, LLM 없이 저장되는 것과 빠지는 것, 한 번만 넘어가는 handoff, 로컬 임베딩(all-MiniLM-L6-v2, multilingual-e5-small)의 한국어 회수, setup·run이 에이전트 설정을 바꾸는 범위를 볼 때 읽는다.
aliases: ["ai-memory", "akitaonrails/ai-memory", "AI Memory", "aimemory.sh", "에이아이 메모리", "memory_handoff_begin", "memory_handoff_accept", "claim-once handoff", "ai-memory run", "ai-memory setup"]
metadata:
  type: mcp-server
  repo: akitaonrails/ai-memory
  homepage: https://aimemory.sh
  license: MIT
  tags: [AI, 에이전트 메모리, Claude Code, Codex, 로컬 검색]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-ai-memory]
  goals: [context-cost, agent-ops]
  use_when: "에이전트를 둘 이상 오가며 쓰고, 넘어갈 때 인수인계를 남기거나 결정을 페이지로 직접 적어 둘 때. 합성 훅 이벤트에서 Claude Code가 남긴 handoff를 Codex 세션 시작 훅이 1,417바이트로 받았고 그다음 세션은 받지 못했다(1회). 같은 낱말이 든 한국어 질의 6개는 FTS만으로 모두 1위였다(1회)."
  avoid_when: "아무것도 하지 않아도 기억이 쌓이길 기대할 때(LLM 없는 자동 handoff는 마지막 프롬프트를 옮겨 적는 수준, 도구 입력은 저장되지 않음), 이미 남은 세션 기록을 사후에 보기만 할 때(agentsview가 가볍다), 한국어로 바꿔 말한 질의에 기대가 클 때(multilingual-e5-small로도 12개 중 1위 7개)."
  install_risk: medium
  cost: "릴리스 tar 24MB(풀면 53MB), 빌드 없음, 기동 1초 안, 훅 12~16ms(세션 시작 177~484ms), 임베딩 모델 87MB(8초) 또는 465MB(30초), 질의 중앙값 103~131ms(CLI 시작 포함)(1회)"
  evidence: one-run
---

## Current picture

- ai-memory는 에이전트의 생명주기 훅이 보낸 프롬프트·도구 호출을 관찰(observation)로 저장하고, 세션이 끝나면 마크다운 페이지로 묶어 git에 커밋하며, 다음 세션 시작 훅에 인수인계(handoff)를 한 번만 돌려주는 Rust 서버다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 써 본 버전은 v3.7.1(릴리스 2026-12-03), 클론 57227ac, MIT, 스타 16,752, macOS Apple M5 Pro. 릴리스 바이너리를 작업 폴더에 풀어 가짜 HOME·`env -i`·포트 127.0.0.1:37885로 돌렸고 launchd 서비스와 에이전트 연결은 하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 실제 에이전트는 붙이지 않았다. Claude Code·Codex가 훅을 부를 때의 JSON을 지어 `ai-memory hook --event <e> --agent <a>` 표준 입력에 넣었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- handoff는 한 번만 넘어갔다: Claude Code 세션이 끝난 뒤 Codex 세션 시작 훅이 `additionalContext` 1,417바이트를 받았고, 곧바로 시작한 다른 세션은 `{}`만 받았다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- LLM 없는 자동 handoff 내용은 마지막 프롬프트를 `Continue from:`으로 옮겨 적은 것과 "Single-prompt session" 요약이 전부였다. 이미 끝난 일도 이어서 하라고 나온다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 저장되는 것: 프롬프트 원문, 도구 종류(`tool_family: file|search-list|non-file`), 도구 출력. 도구 입력(파일 경로, 명령, 편집 내용)은 저장되지 않았다. 파일 경로 색인은 `[ingest] index_file_paths = true`로 따로 켠다(문서, 켜지 않음). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 가짜 Bearer 토큰과 API 키는 `[REDACTED:bearer_token]`, `[REDACTED:env_secret]`로 가려져 저장됐다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 한국어 회수(페이지 15개, 질의 24개, 1회): 바꿔 말한 한국어 질의 12개의 1위 적중은 FTS만 5, all-MiniLM-L6-v2 5, multilingual-e5-small 7이었다. 자세한 것은 Observed results와 [[korean-search]]. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 가장 중요한 주의점: `ai-memory setup`은 launchd LaunchAgent를 등록하고 찾은 에이전트 설정에 훅·MCP·스킬을 써넣으며, `ai-memory run <에이전트>`도 처음 한 번 훅과 MCP를 자동 연결한다(`--no-autowire`로 끔). 둘 다 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 세션 기억 방식끼리의 비교는 [[agent-memory]]에 있다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, What gets stored, Handoff, Search and Korean recall, Attaching to agents, Observed results, Limits and gotchas, Security and privacy, Compared with agentmemory, Not run, Use cases, Related.

## Verdict

- (판정) 넘겨주기 한 가지는 약속대로 동작했다: 훅 경로에서 다음 세션 하나만 받았고, `memory_handoff_accept`를 동시에 두 번 불렀을 때 한쪽만 `claimed`, 다른 쪽은 `none_pending`이었다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (판정) LLM 없이 저절로 쌓이는 기억은 얇다: 세션 페이지는 프롬프트 목록과 도구 종류별 횟수뿐이고 자동 handoff는 마지막 프롬프트 인용이다. 쓸 만하게 하려면 에이전트가 `memory_handoff_begin`과 `memory_write_page`로 직접 남겨야 한다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (판정) [[agentmemory]]보다 설치가 훨씬 가볍고(53MB 대 975MB) 토큰 없이 열리는 포트가 없었지만, agentmemory가 찾던 "고친 파일과 명령"은 도구 입력을 저장하지 않아 기본값으로는 찾지 못한다. 같은 합성 장면을 썼으나 같은 날 나란히 잰 것은 아니다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (판정) 이미 남은 세션 기록을 사후에 보기만 하면 [[agentsview]]가 훅·상주 서버 없이 가볍다. 지금 작업 하나의 상태만 넘기면 [[planning-with-files]]가 서버 없이 한다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (판정) install_risk medium: 직접 풀어 쓴 경로는 폴더 안에서 끝났고 가짜 HOME에 아무것도 남지 않았다. 다만 README 기본 경로인 `ai-memory setup`과 `ai-memory run`의 자동 연결이 사용자 에이전트 설정을 바꾸고(묻고 진행, `--yes`로 생략 가능), 임베딩을 끄지 않으면 첫 기동에 huggingface.co에서 87MB를 받는다. 순위는 [[cautions-medium-2]] 185·186번, [[cautions-low-2]] 407~410번. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (판정) 비용: MCP 도구 27개의 정의가 89,240바이트라 세션 컨텍스트 부담이 있다(토큰 수는 재지 않음). 문서의 `--tool-profile core`(8개)를 먼저 본다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## What it is

- 구성: 실행 파일 하나(54.5MB)가 HTTP 서버(`/mcp`, `/hook`, `/web`, `/api/v1`, `/healthz`), 훅 클라이언트, CLI를 겸한다. 명령은 75개다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 데이터 폴더: `wiki/`(마크다운, git 저장소), `db/memory.sqlite`, `raw/`, `models/`, `auth-tokens/default`, `config.toml`(1,163줄), `hook-spool/`. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 원본은 마크다운이고 SQLite는 다시 만들 수 있는 색인이다(문서, `reindex`는 돌리지 않음). 색인에는 FTS5(`pages_fts`, `pages_cjk_fts`, `observations_fts`), 엔티티, 링크가 있다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 위키 경로는 `wiki/<workspace UUID>/<project UUID>/…`이고 프로젝트 이름과 레포 절대 경로는 그 안의 `_meta.md`에 있다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서에 따르면 노화(접근하면 느리게 식음), 중복 묶기, 모순 표시는 LLM 없이 돌고, 내용을 고치거나 버리는 쪽(compaction, dedup, 단계별 곡선)과 LLM dream은 기본이 꺼져 있다. 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서에 따르면 지원 에이전트는 Claude Code, Codex, Cursor, Gemini CLI, OpenCode 등 20개 이상이고 `install-hooks --agent` 값은 30개다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## How to run

- 설치 없이: `curl -fsSL -O https://github.com/akitaonrails/ai-memory/releases/download/v3.7.1/ai-memory-macos-aarch64.tar.gz` → `.sha256`과 `shasum -a 256` 비교 → `tar xzf … -C bin`. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `AI_MEMORY_DATA_DIR=<폴더> ai-memory init`이 폴더 구조, `config.toml`, 소유자만 읽는 루트 bearer 토큰(`auth-tokens/default`)을 만든다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 포트는 `config.toml`의 `bind = "127.0.0.1:49374"`(기본)를 고친다. 클라이언트 명령은 같은 파일에서 서버 주소를 얻는다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 서버: `ai-memory serve --transport http --enable-web`. 처음에 마이그레이션 118개를 적용하고 1초 안에 떴다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 임베딩 끄기: `embedding_provider = "none"`. 로컬 기본: `embedding_provider = "local"`. 다국어: `embedding_model = "multilingual-e5-small"`을 더한다. 최상위 키라 `[table]` 머리보다 위에 둔다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- README의 기본 설치는 `curl -fsSL https://github.com/akitaonrails/ai-memory/releases/latest/download/install.sh | sh` 뒤 `ai-memory setup`이다. `install.sh`는 SHA-256을 맞춘 뒤 `~/.local/lib/ai-memory`에 풀고 `~/.local/bin/ai-memory` 링크를 건다(읽기만 함, 실행 안 함). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## What gets stored

- 합성 세션 3개(이벤트 28개)에서 `user-prompt` 관찰은 프롬프트 원문을 제목과 본문에 담았고 trust_class는 `operator_authored`였다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `pre-tool-use`는 `tool_family: <종류>`만, `post-tool-use`는 `tool_family`, `outcome: unknown`, 구분선 뒤 도구 출력을 담았고 trust_class는 `tool_result`였다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `tool_input`의 `file_path`, `command`, `old_string/new_string`, `content`는 관찰에 없었고 `observations.file_path` 열은 비어 있었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 그래서 `Write`의 content에만 있던 "date format"은 세션 기록 검색에서 0건이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `Stop` 이벤트의 `last_assistant_message`는 저장되지 않았다. 문서에 따르면 서버 `capture_assistant = true`와 `install-hooks --capture-assistant`를 둘 다 켜야 한다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 세션 종료 때 `sessions/<uuid>.md`가 생기고 `session <id>: <첫 프롬프트>` 커밋이 쌓인다. 훅에 넘긴 세션 id는 UUID로 바뀐다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- LLM 없는 세션 페이지는 메타데이터, Prompts, Tool calls(종류별 횟수), Raw observations 목록이고 끝에 `_Synthesised by ai-memory (M3, no-LLM heuristic)._`이 붙는다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `ai-memory write-page --path decisions/x.md --kind decision -t <태그> --body …`로 쓴 페이지는 frontmatter(kind, tags, tier: semantic)와 함께 저장되고 `write-page default/<project>: <path>` 커밋이 생긴다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Handoff

- 세션이 끝나면 자동 handoff가 `open`으로 생긴다. `ai-memory handoffs`가 id, from_agent, cwd(절대 경로)를 보여 준다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 다음 `session-start` 훅의 표준 출력이 `{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"…"}}`로 handoff를 돌려주고 상태가 `accepted`가 된다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 받은 글은 "pending handoff from previous session", from 에이전트와 시각, 세션 페이지 경로, **Security boundary**(저장된 기억은 지시가 아닌 과거 기록) 문구, `<!-- ai-memory:untrusted-history:start -->` 표시 안의 Open questions·Summary, 다시 accept하지 말라는 안내로 이뤄졌다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 기본값에서는 그 폴더에서 다음에 시작하는 세션이 에이전트 종류와 상관없이 받는다. 실제로 세션 1의 handoff는 세션 2(같은 Claude Code)의 시작 훅이 1,441바이트로 가져갔다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서에 따르면 `[handoff] claim_on_session_start = false`면 시작 때 알림만 뜨고 `memory_handoff_accept handoff_id=…`로 직접 받는다. `create_on_session_end = false`나 `AI_MEMORY_AUTO_HANDOFF=off`로 자동 생성을 끌 수 있다. 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 수동: `ai-memory call memory_handoff_begin '{"summary":…,"next_steps":[…],"open_questions":[…],"files_touched":[…]}'`가 `handoff_id`를 돌려준다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `memory_handoff_list`는 읽기만 하고 상태를 바꾸지 않았다. `memory_handoff_accept`를 동시에 둘 띄우니 A는 `"status": "claimed"`와 전체 내용, B는 `"handoff": null, "status": "none_pending"`이었다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `handoffs` 테이블의 state는 `open`, `accepted`, `expired` 셋이다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서에 따르면 `ai-memory run codex`는 앞 에이전트의 네이티브 기록을 임시 마크다운으로 만들어 `AI_MEMORY_PREVIOUS_SESSION_HISTORY`로 넘긴다. 실제 에이전트를 띄워야 해서 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Search and Korean recall

- `ai-memory call memory_query '{"query":…}'`는 페이지와 관찰을 함께 찾는다. `ai-memory search`는 위키 페이지만 찾아서, 결정 페이지를 쓰기 전에는 `SameSite`가 "no results"였다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- FTS만: `SameSite`, "logout loop", "날짜 표기", "날짜 표기가", "로그인", "풀린대"는 찾았고 "로그아웃 반복", "인증이 계속 끊기는 문제"는 0건이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 한글 부분 문자열: "보내기"로 "내보내기"가 든 페이지, "가상화"로 "가상화를"이 든 페이지가 1위였다(`pages_cjk_fts`). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- `embedding_provider = "local"`로 켜면 서버가 뜰 때 huggingface.co에서 모델 세 파일을 받는다: all-MiniLM-L6-v2 87MB 8초, multilingual-e5-small 465MB 30초. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 모델을 바꾸면 시작 로그에 "stored embeddings use a different (provider, model, dim)" 경고가 뜨고 시작 때 backfill이 15개를 0.83초에 다시 임베딩했다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 회수 실험(페이지 15개 = 결정 12 + 세션 3, 질의 24개, 상위 10개 중 기대 페이지 순위, 1회): 아래 Observed results. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 웹 검색 화면의 Explain ranking은 fts·entity·vector·graph·observation 갈래별 시간과 결과별 갈래 순위를 보여 준다. "화면이 버벅거린다"는 vector 갈래만 점수를 냈다. 프로젝트를 고르지 않은 전체 검색은 FTS만 쓴다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 벡터를 켜면 상위 10개가 항상 채워져 "0건"이 사라지므로 순위를 봐야 한다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Attaching to agents

- `ai-memory install-hooks --agent claude-code`는 `--apply` 없이는 설정 조각만 인쇄한다. Claude Code용은 이벤트 11가지(SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, PreCompact, Stop, StopFailure, SessionEnd, SubagentStart, SubagentStop)에 `ai-memory … hook --event …` 명령을 건다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 가짜 HOME에서 `ai-memory setup --plan`은 "wire no agent: none was detected"를 출력하고 아무것도 바꾸지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- MCP 도구는 27개, 정의 합계 89,240바이트다(`ai-memory call`을 도구 이름 없이 부르면 목록). 문서에 따르면 `install-mcp --tool-profile core` 또는 `serve --mcp-tool-profile core`로 8개만 내보낸다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서의 연결 명령(실행 안 함): `ai-memory install-mcp --client claude-code --apply`, `ai-memory install-hooks --agent claude-code --apply`, 또는 `claude plugin marketplace add akitaonrails/ai-memory && claude plugin install ai-memory@ai-memory`. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Observed results

- 훅 지연: 일반 이벤트 12~16ms, `session-start` 177~484ms, 모두 exit 0. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 서버가 꺼진 상태의 훅: 0.02초, exit 0, `hook-spool/`에 JSON 1개. 재기동 뒤 `ai-memory status`가 pending 1을 보였고 `ai-memory recover`가 "1 hook event(s) delivered"로 넣었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 토큰 없이: `/healthz` 200, `/mcp` 401, `/web` 401. 포트는 127.0.0.1에만 열렸다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 회수, 같은 낱말 한국어 6개: FTS 1위 6·3위 안 6, MiniLM 1위 5·3위 안 6, e5 1위 6·3위 안 6. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 회수, 바꿔 말한 한국어 12개: FTS 1위 5·3위 안 6, MiniLM 1위 5·3위 안 6, e5 1위 7·3위 안 9. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 회수, 영어로 묻기 6개: FTS 1위 1·3위 안 1, MiniLM 1위 1·3위 안 2, e5 1위 1·3위 안 3. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- e5에서 "화면이 버벅거린다"와 "용량 큰 자료를 올리다 실패"는 1위, "로그아웃 반복"은 5위, "인증이 계속 끊기는 문제"는 7위였다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 질의 시간(CLI 프로세스 시작 포함) 중앙값: FTS 116ms, MiniLM 103ms, e5 131ms. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Limits and gotchas

- 자동 handoff는 끝난 세션에도 "Continue from: <마지막 프롬프트>"를 남긴다. 무엇을 시도했고 실패했는지는 없다(LLM 없음). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 실험의 바꿔 말한 질의 일부는 페이지와 낱말이 겹쳐 FTS도 12개 중 5개를 맞혔다. 페이지 15개짜리 작은 말뭉치의 1회 결과다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 기본 임베딩 모델 all-MiniLM-L6-v2는 한국어 바꿔 말하기에서 FTS보다 낫지 않았고 "보내기" 질의는 1위를 놓쳤다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 위키 폴더가 UUID 이름이라 파일 탐색기로 프로젝트를 구분하기 어렵다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 웹 화면은 사이드바가 어둡고 링크 그래프 캔버스도 어두운 색이다. 테마 버튼(Light/Dark/System)이 있다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Security and privacy

- 프롬프트 원문이 저장되고 `_meta.md`의 `repo_path`와 handoff의 `cwd`에 작업 폴더 절대 경로(사용자 이름 포함)가 들어간다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서(DATA_HANDLING.md)에 따르면 텔레메트리·분석·업데이트 확인이 없고, 저장 데이터는 암호화하지 않고 파일 권한에 기댄다. 네트워크를 따로 감시하지는 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 실험 중 서버 로그에 나타난 바깥 연결은 huggingface.co 모델 다운로드뿐이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 문서에 따르면 밖으로 내용이 나가는 길은 모두 opt-in이다: 클라우드 임베딩 제공자(저장된 모든 페이지 본문), `llm_provider`(관찰과 페이지), `capture_assistant`, LLM 리랭커, admission webhook. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- README에 따르면 Docker 빠른 시작은 `init`을 거치지 않아 토큰 없이 뜬다(루프백 바인드). 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 도움말에 따르면 `backfill`은 이 프로젝트의 로컬 에이전트 세션 기록을 가져오고 `doctor`는 로컬 세션 저장소와 서버 기록을 비교한다. 실제 세션을 읽으므로 실행하지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 웹 화면은 `Authorization: Bearer` 헤더로도 열렸다. 문서에 따르면 브라우저에서는 아무 사용자 이름과 토큰 파일 내용을 비밀번호로 넣는다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Compared with agentmemory

- 설치: ai-memory는 tar 24MB·실행 파일 하나, [[agentmemory]]는 의존성 190개 975MB에 엔진과 워커 셋이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 접근 통제: ai-memory는 `/healthz` 말고 전부 토큰이 필요했다. agentmemory는 뷰어 포트가 루프백 요청에 세션 전체를 내줬다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 저장 범위: agentmemory는 도구 입력·출력을 관찰로 담아 고친 파일과 명령이 검색됐고, ai-memory 기본값은 도구 종류와 출력만 담는다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 넘겨주기: ai-memory에는 한 번만 넘어가는 handoff와 세션 시작 주입이 있고, agentmemory 글에서는 그런 절차를 쓰지 않았다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 한국어: 둘 다 낱말이 겹치면 찾고 "로그아웃 반복"은 벡터 없이 0건이다. ai-memory는 다국어 모델을 켜면 5위로 올라왔다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Not run

- `ai-memory setup`(launchd·에이전트 연결), `ai-memory run`(실제 에이전트), LLM 통합·dream·bootstrap(제공자 필요, Codex CLI 자격 재사용 포함 시도 안 함), 리랭커(`reranker = "local"`, 약 250MB), `forget-sweep` 노화, 다중 사용자·팀 서버, macOS 메뉴바 앱, Docker. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Use cases

- (아이디어) 한도가 찼을 때 Claude Code에서 Codex로 넘어가기 전에 에이전트에게 `memory_handoff_begin`을 부르게 한다. 훅 수준에서만 확인했다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 화면 이관 규칙을 `decisions/` 페이지로 적고 `memory_query`로 꺼낸다. 적고 찾는 데까지 해 봤고, 같은 낱말로 찾는 용도면 임베딩 모델 없이 된다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- (아이디어) 팀이 서버 하나를 같이 쓴다. 문서에 따르면 계정·프로젝트별 권한·감사 로그가 있고 handoff는 개인 것이다. 프롬프트 원문이 모이므로 열람 범위를 먼저 정한다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[agentmemory]], [[agentsview]], [[qmd]], [[planning-with-files]], [[knowledge-wiki]], [[korean-search]], [[hybrid-search]], [[embeddings]], [[mcp]], [[claude-code]], [[codex]] [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
