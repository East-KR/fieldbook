---
name: engram
description: Engram(Gentleman-Programming/engram). 코딩 에이전트가 MCP 도구(mem_save, mem_search, mem_context, mem_session_summary 등 27개)로 직접 적은 기억을 ~/.engram/engram.db(SQLite FTS5 trigram)에 넣는 Go 단일 바이너리. LLM·임베딩 없이 가장 가벼운 에이전트 메모리 기준선이 필요할 때, 한국어 검색이 조사에 어떻게 걸리는지, engram setup claude-code와 플러그인 훅이 무엇을 쓰고 저장하는지, Engram Cloud와 업데이트 확인으로 무엇이 밖으로 나가는지 알고 싶을 때 읽는다.
aliases: ["engram", "Engram", "엔그램", "Gentleman-Programming/engram", "engram mcp", "engram setup claude-code", "engram tui", "engram serve", "engram sync", "Engram Cloud", "mem_save", "mem_search", "mem_context", "mem_session_summary", "mem_judge", "topic_key", "~/.engram/engram.db", "ENGRAM_NO_UPDATE_CHECK", "gentle-engram"]
metadata:
  type: tool
  repo: Gentleman-Programming/engram
  homepage: https://engram.gentlemanprogramming.com/
  license: MIT
  tags: [AI, 에이전트 메모리, MCP, Claude Code, 로컬 검색]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-engram]
  goals: [context-cost, mcp-integration]
  use_when: "에이전트가 고른 결정·버그 원인·규칙만 적어 두는 가벼운 메모리 기준선이 필요할 때. 바이너리 하나(압축 8.0MB)이고 MCP만 쓰면 상주 서버·모델이 없으며 저장 12~14ms, 검색 11~20ms였다(합성 기억 6건, 스크립트로 MCP 호출, 1회)."
  avoid_when: "한국어 문장이나 뜻이 비슷한 말로 찾아야 할 때(조사·어미 붙은 검색어와 문장 질문이 0건), 세션을 자동으로 전부 기록하고 싶을 때, 프롬프트가 로컬 DB에 쌓이면 안 되는데 Claude Code 플러그인을 그대로 쓰려 할 때."
  install_risk: medium
  cost: "다운로드와 압축 풀기 6.8초, 바이너리 21MB(압축 8.0MB), initialize 17ms, 도구 정의 JSON 34,015바이트(27개), 기억 7건·프롬프트 2건 뒤 가짜 HOME 2.5MB(1회)"
  evidence: one-run
---

## Current picture

- Engram은 Go 단일 바이너리이고 에이전트가 MCP stdio(`engram mcp`)로 적은 기억을 `~/.engram/engram.db`(SQLite FTS5)에 넣는다. 같은 DB를 CLI, TUI(`engram tui`), 로컬 HTTP API(`engram serve`)로도 본다. LLM과 임베딩은 쓰지 않는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- v3.7.2 릴리스 바이너리를 가짜 HOME에서 돌려 MCP 저장·검색·세션 요약·다음 세션 컨텍스트, HTTP API, TUI, 자가 시험까지 확인했다. 실제 에이전트에는 붙이지 않았고 MCP 호출은 스크립트가 보냈다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 속도: `initialize` 17ms, `mem_save` 12~14ms, `mem_search` 11~20ms, `mem_context` 1ms 안팎(합성 기억 6건, 1회). [source: 2026-12-04-engram | as-of: 2026-12-04]
- 한국어 검색은 부분 문자열 맞추기다: "장바구니"가 "장바구니는"을, "로그인"이 "로그인이"를 찾았지만 "장바구니가", "접근성은", "갱신했다", "가상스크롤", 문장 질문은 0건이었다([[korean-search]]). [source: 2026-12-04-engram | as-of: 2026-12-04]
- 가장 중요한 주의점: Claude Code 플러그인의 UserPromptSubmit 훅이 사용자 프롬프트를 원문 그대로 로컬 DB에 저장하고, SessionStart 훅이 띄운 `engram serve`가 세션이 끝난 뒤에도 남는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- `engram mcp`는 바깥 연결이 없었고, `engram stats`·`search`·`context` 같은 CLI 명령은 실행마다 `api.github.com`에 업데이트를 확인했다. Engram Cloud는 자체 호스팅이고 기본은 미설정이다. [source: 2026-12-04-engram | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Korean search, Setup and hooks, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 에이전트가 직접 적는 메모리의 가벼운 기준선으로 맞다. 릴리스 바이너리 하나로 저장·검색·세션 요약·다음 세션 컨텍스트가 됐고 저장 12~14ms, 검색 11~20ms였다. 실제 에이전트가 얼마나 잘 적는지는 붙여 보지 않아 판단 밖이다(1회). [source: 2026-12-04-engram | as-of: 2026-12-04]
- (판정) 같은 주제 관리가 실용적이다: `topic_key`가 같으면 덮어쓰고 이력이 남으며, 제목이 비슷한 기억은 `judgment_required: true`와 후보로 돌려주고 에이전트가 `mem_judge`로 판정한다. Engram 쪽에 LLM이 필요 없다(1회). [source: 2026-12-04-engram | as-of: 2026-12-04]
- (판정) 한국어는 조사 뺀 명사로만 찾는다: trigram과 `LIKE` 폴백 덕에 명사 검색은 조사에 안 걸리지만, 조사·어미가 붙은 검색어와 문장 질문은 0건이고 `match_mode: "any"`는 한 글자 "때"에 걸린 엉뚱한 결과를 냈다. 뜻으로 찾는 검색은 없다([[korean-search]])(1회). [source: 2026-12-04-engram | as-of: 2026-12-04]
- (판정) 다른 방식과의 자리([[agent-memory]]): 훅이 전부 기록하고 상주 서버가 필요한 [[agentmemory]](975MB)보다 훨씬 가볍고, 이미 남은 세션 파일을 색인하는 [[agentsview]]와 달리 에이전트가 고른 것만 남는다. 낱말 단위 FTS인 agentsview 웹 검색이 놓친 "명사 + 조사"를 Engram trigram은 찾았다. 셋을 같은 과제로 나란히 잰 적은 없다(1회). [source: 2026-12-04-engram | as-of: 2026-12-04] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "끄거나 피할 수 있는 동작". 바이너리와 `engram mcp`만 쓰면 폴더 밖 변화는 `~/.engram`뿐이고 바깥 연결이 없었다. `engram setup claude-code`는 따로 부르면 Claude CLI로 마켓·플러그인·사용자 범위 MCP를 등록하고, 질문에 y면 `~/.claude/settings.json` 허용 목록에 46줄을 쓴다(기본 N). 플러그인 훅은 프롬프트 원문 저장과 상주 HTTP 서버를 가져온다. CLI의 업데이트 확인은 `ENGRAM_NO_UPDATE_CHECK=1`로 끈다. 순위는 [[cautions-medium-2]] 190~192번, [[cautions-low-2]] 415·416번. [source: 2026-12-04-engram | as-of: 2026-12-04]
- (판정) 비용은 작다: 다운로드와 풀기 6.8초, 21MB, 모델 다운로드 없음. 다만 도구 정의 JSON이 27개 34,015바이트, `--tools=agent` 23개 31,097바이트로 세션마다 실린다(토큰으로는 재지 않음, 1회). [source: 2026-12-04-engram | as-of: 2026-12-04]

## What it is

- 저장 단위는 observation이다: 제목, 종류(decision, architecture, bugfix, pattern, config, discovery, learning, 기본 manual), 본문. 도구 설명은 본문을 `**What**`, `**Why**`, `**Where**`, `**Learned**` 네 줄로 쓰라고 안내한다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 세션 끝에는 `mem_session_summary`로 Goal, Instructions, Discoveries, Accomplished, Next Steps, Relevant Files 틀의 요약을 남기고, 다음 세션은 `mem_context`로 최근 세션과 기억 목록을 받는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 프로젝트 이름은 작업 폴더에서 정해진다. git 저장소 루트 폴더 이름이 프로젝트가 됐다(`project_source: "git_root"`). `--project`나 `ENGRAM_PROJECT`로 덮어쓴다(도움말 기준). [source: 2026-12-04-engram | as-of: 2026-12-04]
- MCP 도구는 27개(`engram mcp` 기본 all)이고 프로필은 agent 23개, admin 6개다. 서버 안내문(1,959자)은 핵심 9개만 바로 쓰고 나머지는 ToolSearch로 부르라고 적는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 레포의 `docs/COMPARISON.md`는 claude-mem과 비교해 "자동 캡처 없음, 에이전트가 고른다"를 차이로 든다. Claude Code 플러그인의 프롬프트 저장은 이 말의 예외다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 분석한 버전은 v3.7.2(2026-11-14 릴리스, 태그 커밋 c6ba9e3), 라이선스 MIT, 스타 8,403(2026-12-04)이다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## How to run

- 받기: `gh release download v3.7.2 -R Gentleman-Programming/engram -p 'engram_3.7.2_darwin_arm64.tar.gz' -p checksums.txt` 뒤 `shasum -a 256`으로 `checksums.txt`와 맞추고 `tar -xzf`로 푼다. 설치 스크립트는 없다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 격리: 모든 명령을 `env -i HOME=<가짜 폴더> PATH=/usr/bin:/bin ENGRAM_NO_UPDATE_CHECK=1`로 감싸면 DB가 가짜 HOME의 `.engram/`에 생긴다. `ENGRAM_DATA_DIR`(절대 경로)로도 옮길 수 있다(도움말 기준). [source: 2026-12-04-engram | as-of: 2026-12-04]
- MCP: `engram mcp`(stdio)를 자식 프로세스로 띄우고 JSON-RPC를 한 줄씩 보낸다. `engram mcp --tools=agent`가 setup이 등록하는 형태다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 사람용: `engram tui`, `engram stats`, `engram search <query>`, `engram context <project>`, `engram doctor`, `engram test --quick`. [source: 2026-12-04-engram | as-of: 2026-12-04]
- HTTP: `engram serve 37889`는 `127.0.0.1:37889`에만 열렸고 `/health`, `/stats`, `/search?q=`, `/context?project=&compact=1`, `/sessions/recent`, `/prompts/recent`, `/export`, `/sync/status`가 답했다. 기본 포트는 7437이다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- (실행 안 함) MCP만 프로젝트 범위로 붙이는 형태: `claude mcp add --transport stdio --scope project engram -- /절대/경로/engram mcp --tools=agent`. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Observed results

- `topic_key`가 같은 `mem_save`는 새 기억을 만들지 않고 같은 id를 고친다. `mem_get_observation`에 `include_history: true`를 주면 `Revisions: 2`와 예전 버전이 나왔다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 키 없이 제목이 비슷하고 내용이 어긋나는 기억을 저장하면 응답에 `judgment_required: true`, `candidates`, `CONFLICT REVIEW PENDING`이 온다. `mem_judge`에 `conflicts_with`를 기록한 뒤 검색 결과에 `conflicts: #1 (...)` 줄이 붙었다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 기억마다 `review_after`가 붙는다: bugfix는 1년 뒤, decision과 pattern은 6개월 뒤, config는 3개월 뒤였다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 한국어 제목의 추천 주제 키는 `bug/what-u-619f9716e6c4`처럼 뜻 없이 나왔고 영어 제목은 `config/staging-api-base-url`처럼 제목 그대로였다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- `mem_context`는 `compact: true`면 제목만, 아니면 본문 앞부분까지 준다. 예산 기본값은 16,384바이트다(도구 설명 기준). [source: 2026-12-04-engram | as-of: 2026-12-04]
- 본문의 `<private>…</private>`는 `[REDACTED]`로 저장됐다. 태그로 감싼 것만 지우고 비밀값을 스스로 찾지는 않는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- `engram test --quick`은 세 항목을 121ms에 통과했고 `performance/store_search`는 20회에 1286.3 ops/s였다. `engram doctor`는 점검 10개가 모두 ok였다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- `engram sync`는 프로젝트 폴더에 `.engram/chunks/<id>.jsonl.gz`(2,083바이트)와 `manifest.json`을 만든다. 프롬프트는 기본으로 빠지고(`--include-prompts`로 포함) 민감 내용이 git 이력에 남는다는 경고를 찍는다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Korean search

- FTS5 테이블은 `tokenize='trigram remove_diacritics 1'`이고(`internal/store/store.go`), 세 글자 미만 검색어가 섞이면 `LIKE` 검색으로 돌린다. 그래서 부분 문자열 검색이 된다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 찾은 것: "장바구니" 2건(글은 "장바구니는", "장바구니를"), "토큰" 2건, "로그인" 2건(글은 "로그인이"), "결제 화면" 1건, "토큰 갱신" 2건(글은 "토큰을 갱신할"), `checkout` 3건(글은 `CheckoutPage.tsx`), `authCli` 2건. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 0건: "장바구니가", "접근성은", "갱신했다", 붙여 쓴 "가상스크롤", 오타 `zustnd`, 문장 "결제 화면에서 로그인이 풀리는 이유", "배포할 때 접근성은 어떻게 검사하나요". 기본 모드는 모든 낱말이 들어 있어야 한다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- `match_mode: "any"`에서 "배포할 때 접근성은 어떻게 검사하나요"는 정답(접근성 검사 규칙)이 아닌 두 건을 냈다. 한 글자 "때"가 "갱신할 때", "고정일 때만"에 걸렸다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 임베딩이 없어 언어를 넘는 검색은 안 된다: "checkout token"으로 한국어 기억 "결제 화면 토큰"은 0건이었다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 우회법: 에이전트가 조사 없는 명사 몇 개나 영어 식별자로 검색하게 지침에 적는다. 검색 21건은 12.9~19.9ms였다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Setup and hooks

- `engram setup claude-code`를 빈 가짜 HOME과 인자만 기록하는 가짜 `claude`로 돌렸다. 받은 호출은 `claude plugin marketplace add Gentleman-Programming/engram`, `claude plugin install engram`, `claude mcp add --transport stdio --scope user engram -- <절대 경로>/engram mcp --tools=agent` 셋이었다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- setup은 PATH에 `claude`, `jq`, `curl`이 없으면 멈춘다(코드 기준). [source: 2026-12-04-engram | as-of: 2026-12-04]
- "Add to allowlist? (y/N)"에 y면 `~/.claude/settings.json`의 `permissions.allow`에 46줄이 들어갔다. agent 프로필 23개 × 접두사 `mcp__engram__`, `mcp__plugin_engram_engram__`이고 `mem_update`, `mem_consolidate`가 포함된다. 기본은 N이다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- (코드 기준, 실행 안 함) `engram setup claude-code --mcp-only`는 MCP 등록만 하고, `--allow-memory-writes`는 쓰기 도구 12개를 허용 목록에 넣는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 플러그인 `hooks.json`은 PreToolUse, SessionStart, UserPromptSubmit, PostToolUse, SubagentStop, SessionEnd 여섯 종류를 등록한다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 합성 이벤트로 본 SessionStart 훅: `engram serve`를 백그라운드로 띄우고(`ENGRAM_CLOUD_AUTOSYNC=1`을 붙여서) stdout 3,736바이트(메모리 규약 + 기억 제목 목록)를 낸다. 서버는 SessionEnd 훅 뒤에도 살아 있었다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 합성 이벤트로 본 UserPromptSubmit 훅: 첫 메시지에 "CRITICAL FIRST ACTION - Execute this ToolSearch NOW" 지시를 넣고, 프롬프트 원문을 `POST /prompts`로 저장한다. 지어낸 비밀번호가 든 프롬프트가 그대로 들어가 `mem_search_prompts`로 나왔다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- TUI의 Setup agent plugin 메뉴는 에이전트 14개(OpenCode, Pi, Claude Code, Gemini CLI, Codex, Antigravity CLI, Windsurf, Qwen Code, Kiro, Cursor, VS Code Copilot, Kilo Code, CommandCode, Kimi Code)와 쓰는 위치를 보여 준다. 화면만 열고 설치는 하지 않았다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Limits and gotchas

- 기억의 양과 질은 에이전트가 `mem_save`를 부르느냐에 달려 있다. 실제 에이전트에서의 저장 빈도와 품질은 확인하지 않았다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 도구 정의가 크다: 27개 34,015바이트, agent 프로필 23개 31,097바이트. [source: 2026-12-04-engram | as-of: 2026-12-04]
- README와 문서가 운영 세부(Windows 임시 폴더, 저장소 호환성, 클라우드 업그레이드)로 길어 첫 사용 경로를 찾기 어려웠다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 클론 main과 릴리스 태그가 다르다. 소스는 v3.7.2 태그(c6ba9e3)로 맞춰 읽었다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Security and privacy

- `engram mcp`와 `engram doctor`는 가짜 프록시에 연결을 남기지 않았다. `engram stats`, `search`, `context`는 실행마다 `CONNECT api.github.com:443`을 시도했다(릴리스 최신 버전 확인, 기억 내용은 보내지 않음). [source: 2026-12-04-engram | as-of: 2026-12-04]
- (코드 기준) 업데이트 확인은 환경의 `GH_TOKEN` 또는 `GITHUB_TOKEN`을 Authorization 헤더에 실어 GitHub로 보낸다(`internal/version/check.go`). `ENGRAM_NO_UPDATE_CHECK=1`이면 연결이 없었다. `mcp`, `serve`, `hook`, `doctor` 등은 확인 대상에서 빠져 있고 TUI는 따로 확인을 부른다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- Engram Cloud는 문서 기준 자체 호스팅(`engram cloud serve` + Postgres)이다. 기본 상태에서 `engram cloud status`는 "not configured (no effective server URL)", `/sync/status`는 `"enabled":false`, `blocked_unenrolled`였다. 서버 주소, 토큰, 프로젝트별 `engram cloud enroll`이 다 있어야 동기화가 돈다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 훅이 `ENGRAM_CLOUD_AUTOSYNC=1`로 서버를 띄워도 토큰이 없으면 로그에 "cloud token is not configured … autosync disabled"가 찍혔다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 로컬 HTTP API는 127.0.0.1에만 열리지만 기본은 인증이 없다. 토큰 없이 `/export`가 DB 전체(5,129바이트)를 내줬다. `ENGRAM_HTTP_TOKEN`을 주면 삭제·내보내기·가져오기에만 Bearer를 요구한다(도움말 기준). [source: 2026-12-04-engram | as-of: 2026-12-04]
- 텔레메트리 코드는 소스에서 찾지 못했다. 소스에 박힌 바깥 주소는 GitHub API·릴리스뿐이었다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Use cases

- 플러그인 없이 MCP만 붙여 "에이전트가 직접 적게만 해도 충분한가"를 재는 기준선(저장·검색·요약·컨텍스트는 해 봄, 실제 에이전트와 장기 사용은 안 함). [source: 2026-12-04-engram | as-of: 2026-12-04]
- (아이디어) 레거시 화면 이관 규칙을 `screen/order-list` 같은 `topic_key`로 화면마다 한 건에 쌓고, 어긋나는 새 사실은 충돌 후보로 받는다([[legacy-modernization]]). [source: 2026-12-04-engram | as-of: 2026-12-04]
- `engram sync`로 `.engram/` 청크를 git에 올려 팀과 나누기(청크 생성까지 해 봄, 가져오기는 훅 스크립트에서 읽음). [source: 2026-12-04-engram | as-of: 2026-12-04]
- HTTP `/context`·`/search`나 `engram context`로 스크립트·CI에서 최근 결정을 꺼내 프롬프트에 붙이기(curl 호출은 해 봄). [source: 2026-12-04-engram | as-of: 2026-12-04]

## Related

- [[agent-memory]]: 세션 기억 방식 비교. Engram은 "에이전트가 MCP로 직접 적는" 방식의 사례다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[agentmemory]], [[agentsview]], [[qmd]]: Fieldbook에서 먼저 본 메모리·검색 도구. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[korean-search]]: trigram FTS5의 한국어 결과. [[mcp]]: stdio 서버, 도구 27개. [[claude-code]]: 플러그인과 훅. [source: 2026-12-04-engram | as-of: 2026-12-04]
