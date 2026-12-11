---
name: agentsview
description: agentsview(kenn-io/agentsview). Claude Code·Codex 등 코딩 에이전트의 로컬 세션 파일을 SQLite에 모아 127.0.0.1 웹 화면·CLI·MCP로 세션 목록, 대화, 검색, 토큰·비용, 세션 헬스·품질, 최근 편집, 비밀값 탐지를 보여 주는 Go 단일 바이너리. 에이전트 사용 리뷰·비용 추적에 쓸지, 어떤 폴더를 읽는지, 무엇이 밖으로 나가는지(가격표, 업데이트 확인, 인사이트가 부르는 claude CLI), 한국어 검색 한계를 알고 싶을 때 읽는다.
aliases: ["agentsview", "AgentsView", "kenn-io/agentsview", "에이전츠뷰", "agentsview serve", "agentsview mcp", "agentsview report usage", "agentsview session search", "agentsview doctor sync", "agentsview secrets", "~/.agentsview", "agentsview.io", "Kenn", "세션 뷰어", "에이전트 세션 분석", "토큰 비용 대시보드"]
metadata:
  type: tool
  repo: kenn-io/agentsview
  homepage: https://agentsview.io
  license: MIT
  tags: [AI, 세션 분석, 토큰 비용, Claude Code, Codex]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agentsview, 2026-12-04-deja-vu, 2026-12-11-rtk]
  goals: [context-cost, agent-ops]
  use_when: "Claude Code·Codex가 이미 남긴 세션 파일로 토큰·비용·캐시 절감을 보거나, 실패 → 복구 흐름과 최근 편집으로 세션을 회고할 때. 하루 비용이 손 계산과 맞았고(Opus 0.2566달러 → $0.26) 세션 파일 7개 동기화가 28ms였다(가짜 세션, 1회)."
  avoid_when: "한국어 낱말로 세션을 찾을 때(웹 검색이 조사 붙은 낱말을 놓침, CLI 부분 문자열 검색을 쓴다), 화면을 공유할 때(대화 화면이 비밀값을 가리지 않음), 세션 요약이 모델로 가면 안 될 때(인사이트 버튼이 claude -p 실행). 여러 에이전트가 같이 꺼내 쓸 기억 저장소가 필요하면 agentmemory."
  install_risk: medium
  cost: "다운로드 5초, 바이너리 148MB(압축 55.8MB), serve 시작 114ms, 세션 파일 7개 동기화 28ms(1회)"
  evidence: one-run
---

## Current picture

- 코딩 에이전트 세션 파일(`~/.claude/projects`, `~/.codex/sessions` 등)을 읽어 데이터 폴더(기본 `~/.agentsview`)의 `sessions.db`(SQLite)에 쌓고, 같은 프로세스가 웹 화면·API를 `127.0.0.1:8080`에 띄우는 Go 단일 바이너리다. CLI와 MCP 서버(`agentsview mcp`)도 같은 데몬을 읽는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 직접 해 본 것: 릴리스 바이너리 v0.49.1(71c4134)을 `env -i`·가짜 HOME 래퍼로 띄우고, 직접 만든 가짜 FE 프로젝트 세션 7개(Claude Code 4, Codex 3)만 읽혔다. 세션 보기, 검색, 사용량·비용, 헬스·품질, 최근 편집, 비밀값, 활동 인사이트(가짜 `claude` shim), MCP 도구 목록·호출까지 해 봤다. 실행 결과는 성공. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 실제 세션 폴더로 새지 않았다: `doctor sync`의 탐색 경로 147줄이 모두 가짜 HOME 아래였고, 기본 폴더는 `os.UserHomeDir()`(맥에서 `$HOME`) 기준이다. 진짜 홈에 `~/.agentsview`, `~/Library/Caches/agentsview`가 생기지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 핵심 수치: 다운로드 5초, 바이너리 148MB(압축 55.8MB), `serve` 시작 114ms, 세션 파일 7개 동기화 28ms, 가짜 세션 합계 US$0.68, 캐시 적중률 95.4%, 캐시 절감 US$1.94. 비용은 손 계산과 맞았다(Opus 하루 0.2566달러 → `$0.26`). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 밖으로 나가려 한 것(모두 거절 프록시로 막음): 시작할 때 가격표 2건(`raw.githubusercontent.com:443`, LiteLLM과 pydantic genai-prices JSON), 기본값에서 화면을 열 때마다 업데이트 확인(`github.com:443`, 11번 중 11번). `--no-update-check` 뒤에는 가격표 2건만. 텔레메트리(PostHog)는 기본 꺼짐이고 연결 시도가 없었다. 세션 내용은 실리지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가장 중요한 주의점: "활동 인사이트 생성"은 `[insights]` endpoint가 없으면 PATH의 `claude -p --output-format json --no-session-persistence --tools ""`를 환경 변수 전체를 넘겨 실행하고, 하루 통계와 세션별 프로젝트 이름·첫 사용자 메시지(912바이트)를 stdin으로 보낸다. 대화 화면은 탐지된 비밀값을 가리지 않는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 한국어: 웹 검색(FTS5 낱말 단위)은 조사가 붙은 낱말을 놓친다(`스크롤`로 `스크롤이`, `스크롤도` 못 찾음). CLI `session search` 기본(부분 문자열)은 찾는다. 글자 단위 한국어 검색은 직접 빌드하는 cppjieba 사이드카(`make install-cjk-fts`)가 필요하다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 관련 개념: 세션 기록을 다음 세션에 잇는 방식은 [[agent-memory]], 비용 계산의 가격표는 [[litellm]], 토큰을 미리 줄이는 쪽은 [[headroom]]이다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Observed results, Search and Korean, Usage and cost, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 세션 비용 사후 추적에 맞다: `report usage daily --breakdown`, 모델 비교, 캐시 절감액이 나왔고 Claude·Codex 하루 비용이 손 계산과 맞았다(Opus 0.2566달러 → `$0.26`, Codex 0.0687달러 → `$0.07`). 가격표 요청을 막아도 내장 LiteLLM 스냅숏으로 계산됐다. 금액은 공개 단가 기준이라 구독 청구액과 다를 수 있다([[litellm]]). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) 세션 회고·관리에도 쓸 만하다: 감점식 세션 헬스와 `Bash(오류) → Edit` 복구 흐름, 최근 편집(Claude Edit/Write와 Codex `apply_patch`)으로 어디서 헤맸는지 짚었고, MCP 읽기 도구 23개로 에이전트가 같은 데이터를 읽는다. 다만 CLI 헬스 목록의 FAILS는 0인데 상세는 실패 2였고, 같은 파일이 절대·상대 경로 두 줄로 나뉘었다. 가짜 세션 7개로만 봤다(1회). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) 한국어 검색은 약하다: 웹 전체 텍스트(FTS5 낱말 단위)가 `스크롤`로 "스크롤이"를 못 찾았고 `session search '로그인' --fts`도 `(no matches)`였다. CLI 기본 부분 문자열 검색은 찾았다. 글자 단위 검색은 직접 빌드하는 사이드카가 필요하다([[korean-search]]). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) 다른 방식과의 자리([[agent-memory]]): 에이전트가 이미 남긴 세션 파일을 읽어 훅·상주 서버가 필요한 [[agentmemory]](975MB)보다 가볍고, 도구 결과를 모델 앞에서 줄이는 [[headroom]]과는 반대쪽(사후 측정)이다. 같은 과제로 나란히 잰 적은 없다(1회). [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "사람이 따로 부르는 기능". "활동 인사이트 생성" 버튼이 PATH의 `claude -p`를 환경 변수 전체와 함께 실행해 세션별 프로젝트 이름·첫 사용자 메시지를 보낸다([[cautions-medium]] 43번). 웹 대화 화면은 탐지된 비밀값을 가리지 않는다(80번). 기본 실행은 127.0.0.1에만 열리고 텔레메트리는 꺼져 있으며, 바깥 연결은 공개 가격표 2건과 화면마다 업데이트 확인뿐이었다([[cautions-low]] 270번). 그 밖에 호스트 이름 라벨(254번), 세션 내용을 내보내는 Gist·PostgreSQL push(253번, 안 씀), 바이너리 148MB와 의미 검색 모델 295MB(324번, 안 받음). 공식 `curl | bash` 설치는 셸 설정을 건드리지 않는다(사용자가 고른 설치라 세지 않음). 낮추는 법: 인사이트는 누르지 않거나 `[insights]`에 로컬 endpoint, `--no-update-check`, `local_machine_name`, 화면 공유 전 `secrets list`. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) 비용은 작다: 다운로드 5초, 148MB, 시작 114ms, 7개 파일 동기화 28ms(1회). 가짜 세션 7개뿐이라 큰 세션 폴더의 동기화 시간은 모른다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## What it is

- GitHub 설명: "Local-first session search, analytics, insights, and token use statistics for coding agents, supporting Claude Code, Codex, and more than 50 other agents." 2026-02-19 생성, 스타 6,577, 포크 688, 언어 Go, 라이선스 MIT. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 분석한 버전은 릴리스 v0.49.1(commit 71c41346, 빌드 2026-12-01T00:38:55Z, 공개 2026-12-01 10:57 KST). README 본문은 v0.48.0을 최신으로 적고 있었다(README·문서는 main 기준). 클론 HEAD는 1bdff82. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- README의 지원 에이전트 표는 74줄이다(Claude Code, Codex, Copilot CLI, Gemini CLI, Cursor, OpenCode 등). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 화면 탭: 세션, 사용량(비용·토큰), 활동, 리콜, 고정됨, 품질, 마찰 로그, 휴지통, 최근 편집, 데이터, 설정. 화면은 Svelte 5, 8개 언어(한국어 포함)이고 브라우저 언어가 `ko-KR`이면 한국어로 뜬다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 최상위 CLI 명령 31개(daemon, serve, source, sync, session, report, secrets, insight, mcp, recall, replica, why, capture, agent, skills 등). 설정 문서 `docs/configuration.md`는 2,926줄. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 데이터 폴더에는 `sessions.db`, `config.toml`(자동 생성 `auth_token`, `cursor_secret`), `telemetry-install-id`, `usage-cache-v24-*.db`, `debug.log`가 생겼고, 사용자 캐시 폴더에 `agentsview/sqlite-trends`(40KB)가 생겼다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## How to run

- 공식 설치: `curl -fsSL https://agentsview.io/install.sh | bash`(214줄: `/usr/local/bin`이 쓰기 가능하면 거기, 아니면 `~/.local/bin`, `SHA256SUMS` 검증, `codesign -s -`, 셸 설정은 안 건드리고 PATH 안내만), 데스크톱 앱 `brew install --cask agentsview`, Docker `ghcr.io/kenn-io/agentsview`. 이번에는 실행하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 실제로 쓴 방법: `gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p 'SHA256SUMS'` → `shasum -a 256 -c` → `tar -xzf` (바이너리 하나). 릴리스에 `.macos-notarization.json`(`"status": "accepted"`)이 같이 있다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 격리 래퍼: `env -i PATH="$W/shim:$W/bin:/usr/bin:/bin:/usr/sbin:/sbin" HOME="$W/home" TMPDIR="$W/tmp" AGENTSVIEW_DATA_DIR="$W/home/.agentsview" CLAUDE_PROJECTS_DIR=… CODEX_SESSIONS_DIR=… DO_NOT_TRACK=1 AGENTSVIEW_TELEMETRY_ENABLED=0 HTTPS_PROXY=http://127.0.0.1:5651 …`. shim 폴더에 `open`, `osascript`, `claude`, `codex`, `gemini`, `copilot`, `kiro-cli` 기록용 가짜 실행 파일. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 탐색 경로 미리 보기(데몬 안 띄움): `AGENTSVIEW_NO_DAEMON=1 agentsview doctor sync` → `Agent roots:` 아래 에이전트별 경로와 `(ok, configured)` / `(missing, default)`. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 서버: `agentsview serve --port 5650 --no-browser [--no-update-check]` → `agentsview v0.49.1 listening at http://127.0.0.1:5650 (started in 114ms)`. 서버가 곧 데몬이고 CLI 명령은 떠 있는 데몬에서 읽는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 머신 라벨 바꾸기: `config.toml`에 `local_machine_name = "demo-mac"` 후 재시작(기본 라벨은 호스트 이름). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 자주 쓴 CLI: `session list [--include-one-shot]`, `session search '<q>' [--fts] [--include-one-shot]`, `report usage daily --since 2026-11-20 --breakdown`, `session health [<id>]`, `session diagnose <id>`, `report stats --include-one-shot`, `secrets list [--confidence all]`, `secrets scan`, `session export <id>`. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 세션 형식(직접 만들어 읽힘): Claude Code `~/.claude/projects/<cwd의 /를 -로>/<세션ID>.jsonl`(`type: user|assistant`, `message.usage`의 `cache_creation_input_tokens`·`cache_read_input_tokens`, 제목은 `{"type":"ai-title","aiTitle":…}`), Codex `~/.codex/sessions/YYYY/MM/DD/rollout-<시각>-<ID>.jsonl`(`session_meta`, `turn_context.model`, `function_call` `exec_command`의 `{"cmd":…}`, `custom_tool_call` `apply_patch`, `event_msg` `token_count`의 `last_token_usage`). [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Observed results

- 동기화: `discovered 7 files (4 claude, 3 codex, …)`, `file sync: 7 files (7 synced, 0 skipped, 0 failed) in 28ms`. 프로젝트 이름은 `shop_admin_fe`, `design_tokens`처럼 하이픈이 밑줄로 바뀌어 나왔다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 대화 화면: 도구 호출은 접힌 한 줄(Read 경로, Bash 명령, Edit `+2 -2`), 어시스턴트 메시지마다 컨텍스트·출력 토큰, 머리에 모델·단계 수·세션 비용·헬스 등급. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 세션 헬스: 100점 감점식. Bash 2번 실패한 세션 94점(`-6 도구 실패`), "관찰된 도구 시퀀스"에 `Bash(오류) → Edit`, `Bash(오류) → Bash` 복구 흐름. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 품질 탭: 규칙 기반 권장 "반복적인 실패나 재시도가 있는 세션을 확인하고 취약한 도구 사용 경로를 수정하세요. 7개 세션 중 2개에서 이 결정론적 패턴이 발생했습니다." 평균 99점, 7개 모두 A. 모델 호출 없이 계산. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 최근 편집: Claude Edit/Write와 Codex `apply_patch` 파일 9줄. 같은 `OrderGrid.tsx`가 두 줄로 나뉨(Claude 절대 경로, Codex 상대 경로로 보임, 추정). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 활동 탭은 기본으로 오늘 하루만 보여 준다(동시성 그래프, 세션 표, 세부 내역, 활동 인사이트). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- MCP: `agentsview mcp`(stdio) → `server: agentsview v0.49.1 | protocol 2025-06-18`, 도구 23개(`search_content`, `get_usage_summary`, `get_recent_edits`, `get_quality_signals`, `query_recall` 등). `search_content`는 `pattern` 인자, `effective_mode: "substring"`, 기본 제외 `one_shot`, `automated`, `recent_active`. 돈은 `{"microdollars": …}` 정수. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- `report stats --include-one-shot`: 세션 7, 메시지 49, 도구 호출 29(Bash 13, Edit 8, Read 4, Grep 2, Write 2), Claude 캐시 hit 0.92, `$ saved vs uncached: $1.71`. `Code attribution`은 `Source: cursor`, `Status: unavailable`, `Scope: machine_local`. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Search and Korean

- 웹 검색 창(`Cmd+K`): 전체 텍스트 / 시맨틱 / 하이브리드. 시맨틱은 기본 꺼짐, 안내 "모든 Kenn 앱이 공유할 295MB를 한 번 다운로드합니다". 켜지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 영어 식별자(`SameSite`, `OrderGrid`)는 메시지·도구 입력·도구 결과에서 모두 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 웹 전체 텍스트 검색은 FTS5 낱말 단위라 한국어 조사에 걸린다: `스크롤`은 띄어 쓴 "가상 스크롤 붙여"가 있는 Codex 세션만 찾고 "스크롤이", "스크롤도"만 있는 Claude 세션은 못 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- CLI 비교: `session search '로그인' --fts` → `(no matches)`, 기본(부분 문자열) → "로그인해야", "재로그인이" 두 건. `--fts`가 웹과 같은 방식. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 글자 단위 CJK 검색은 `make install-cjk-fts`로 `simple`/cppjieba 사이드카를 빌드해 바이너리 옆(또는 `AGENTSVIEW_SIMPLE_DIR`)에 둬야 한다(Git, CMake 3.19+, C++14). 릴리스 압축 파일에 없다. 해 보지 않았다(CMake 없음). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- CLI·MCP는 사용자 메시지 하나 이하인 "one-shot" 세션을 목록·검색에서 기본 제외한다(`Excluded 4 sessions by default: 4 one-shot.`). 웹 목록·검색에는 나왔다. `--include-one-shot`으로 포함. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[deja-vu]]와 나란히 비교(같은 계열, 세션 파일 색인): 합성 세션 10개·질의 16개에서 agentsview v0.49.1 `session search --fts`는 7개 질의만 전부 찾고 9개에서 놓쳤으며(`로그인`, `환불금액`, `재로그인`, `풀 크기`, `virtual` 0건), 기본 부분 문자열 검색은 16개 모두 찾았다. 띄어 쓴 `부분 환불`(원문 "부분환불")은 두 방식 모두 0건이었다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]

## Usage and cost

- `report usage daily --since 2026-11-20 --breakdown`: 열 `INPUT OUTPUT CACHE_CR CACHE_RD COST MODELS`, 합계 `TOTAL 32258 11390 45670 669706 $0.68`. `report usage daily`는 one-shot 세션도 포함했다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 손 계산 일치: `claude-opus-4-8` 하루(입력 39, 출력 2385, 캐시 쓰기 16680, 캐시 읽기 185150)를 $5/$25/$6.25/$0.50 per MTok로 0.2566달러 → `$0.26`. `gpt-5.3-codex`(캐시 안 된 입력 14312, 캐시 70528, 출력 2240)를 $1.75/$0.175/$14로 0.0687달러 → `$0.07`. Codex는 `input_tokens`에서 `cached_input_tokens`를 빼고 센다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가격표를 못 받아도(프록시 거절) 바이너리 내장 LiteLLM 스냅숏으로 계산됐다. 서버는 시작할 때 가격표를 받는다(debug.log `poller: pricing-refresh: fetching …`). 사용량 명령에 `--offline`이 있다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 사용량 탭: 비용/토큰 전환, 기간·프로젝트·에이전트·모델 필터, 시간대별 그래프(부드럽게/선/막대), 트리맵 배분, 비용 상위 세션, 캐시 효율("캐시하지 않았을 때보다 US$1.94 절감"), 두 모델·프로젝트 비교 표(Sonnet 3세션 US$0.27 대 Opus 1세션 US$0.26, 세션당 +180.2%). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 세션 단위: `session diagnose <id>` → 출력 토큰, Peak ctx, `Cost: ~$0.10 (claude-sonnet-4-6)`, 컨텍스트 관측값, 큰 도구 결과 목록. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Security and privacy

- 서버는 `127.0.0.1`에만 열렸다(`lsof`: `TCP 127.0.0.1:5650 (LISTEN)`). 127.0.0.1 밖으로 열 때는 `--require-auth`가 필요하다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 바깥 연결 시도(로그 후 403 프록시): 기본값 실행 `raw.githubusercontent.com:443` 2번 + `github.com:443` 11번(화면 11번 열 때마다), `--no-update-check`·`DO_NOT_TRACK=1` 실행 `raw.githubusercontent.com:443` 2번. 프록시 밖 직접 연결(lsof 0.5초) 0건, 브라우저 페이지 요청 1,456건 중 외부 0건. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가격표 대상: `https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json`, `https://raw.githubusercontent.com/pydantic/genai-prices/main/prices/new_data/v2/data.json`. 서버 쪽 끄는 설정은 찾지 못했다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 업데이트 확인은 실패한 답을 캐시하지 않아 화면을 열 때마다 다시 시도했다(문서는 답을 1시간 캐시한다고 함). `--no-update-check`로 사라졌다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 텔레메트리: PostHog 기반, 이벤트 `app_opened`, `search_run`, `session_viewed` 등. 기본 꺼짐. 텔레메트리 변수를 뺀 기본값 실행에서도 연결 시도가 없었고 옵트인 창도 보지 못했다. 래퍼에는 `DO_NOT_TRACK=1`, `AGENTSVIEW_TELEMETRY_ENABLED=0`을 넣었다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 활동 인사이트·도구 효과 분석: endpoint 미설정 시 PATH의 `claude`(또는 `codex`, `copilot`, `gemini`, `kiro-cli`)를 `exec.LookPath`로 찾아 실행. Claude 인자 `-p --output-format json --no-session-persistence --tools ""`, 프롬프트는 stdin, 환경은 `os.Environ()` 전체(소스 주석 "The full environment is passed through intentionally."). 가짜 shim으로 잡은 stdin 912바이트: 날짜·세션 수·비용 통계, 프로젝트·모델·에이전트, 세션별 ID·프로젝트·첫 사용자 메시지. 화면 오류 `claude CLI failed: exit status 1`. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- Read·Glob 도구 결과는 저장하지 않는다(`result_content_blocked_categories` 기본 `["Read", "Glob"]`): `.env.local` Read 결과는 길이 166만, 내용 0글자. Bash·Grep·Edit 결과는 저장된다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 비밀값: 동기화 때 확정 규칙으로 탐지(`aws-access-key`, LOCATION `tool_result_event`, 값 `AKIA…4MVT`). AWS 문서 예시 키 `AKIAIOSFODNN7EXAMPLE`은 `notAWSPlaceholder`가 거른다. `secrets scan` 후보 10건은 경로 조각으로 보이는 `high-entropy-assignment` 오탐이었다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 마스킹 범위: `secrets list`와 `session export`(기본, `--reveal`로 해제)는 가리고, 웹 대화 화면은 펼치면 키 전체를 보여 준다. 헬스 점수는 `Secret findings: 1`이어도 100점이었다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 머신 라벨 기본값이 호스트 이름이라 화면·공유에 그대로 나온다. `local_machine_name`으로 바꾼다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 바깥으로 보내거나 받는 기능(이번에 안 씀): Gist 게시, PostgreSQL·ClickHouse push(세션 내용 전송), 의미 검색 모델 다운로드 295MB("모든 Kenn 앱이 공유"). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 소스상 브라우저 열기에 `open`, 세션을 터미널에서 이어 가기에 `osascript`를 부를 수 있다. 이번 실행에서 shim에 기록된 호출은 인사이트의 `claude` 1건뿐이었다(`--no-browser` 사용, 재개는 누르지 않음). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 비밀값 추가 확인(지어낸 열 가지 모양): `secrets list --confidence all`은 `github-pat`·`aws-access-key` 두 건을 냈고, `session export` 기본 마스킹은 GitHub 토큰, JWT, postgres URL 비밀번호, Slack 토큰, `SESSION_SECRET` hex를 앞뒤만 남기고 가렸으며 `mysql --password=…` 플래그와 문장 속 비밀번호는 그대로였다. 원문을 저장하므로 값 자체로 검색하면 9가지가 걸렸다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]

## Limits and gotchas

- CLI `session health` 목록의 FAILS 열이 모두 0인데, 상세(`session health <id>`)는 `Tool failures: 2`(94점), `Tool failures: 1`(97점)이었다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 세션 파일 중간을 고쳐 다시 쓰면 증분 파서가 이전 바이트 오프셋부터 읽어(`incremental claude …: 2 new message(s) from offset 11825`) 꼬인다. 실제 에이전트는 덧붙이기만 하므로 테스트 데이터 문제였고, 데이터 폴더를 지우고 다시 동기화했다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 마찰 로그는 기본으로 꺼져 있다(품질 탭 안내). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 기능·설정이 많다: 최상위 명령 31개, 설정 문서 2,926줄. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Use cases

- 팀 회고: 품질 권장 사항, 헬스 점수와 실패 → 복구 흐름, 최근 편집으로 어디서 헤맸는지 짚기. 가짜 세션으로 해 봤다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) 각자 `report stats --format json`을 뽑아 회고 때 모으면 원문 공유 없이 사용 패턴 비교. 팀 대시보드는 `replica pg push`(세션 내용 전송, `projects`/`exclude_projects`로 범위) — 해 보지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 비용 추적: `report usage daily --breakdown`, 모델 비교, 캐시 절감액을 해 봤다. (아이디어) `report usage daily --json` 주간 공유, `report usage statusline`, 대화 없이 사용량만 저장하는 `archive_content = "usage"` 아카이브. 금액은 LiteLLM 공개 단가 기준이라 구독 요금제 청구액과 같지 않을 수 있다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 비밀값 점검: 확정 규칙 탐지와 마스킹을 해 봤다. (아이디어) `secrets list --json` 주기 실행 후 키 교체. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 화면 이관 기록 찾기: `OrderGrid` 검색과 최근 편집으로 관련 세션을 찾았다. (아이디어) 화면 ID·컴포넌트 이름으로 as-is/to-be 변경 이유 추적, `why` 명령(해 보지 않음). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) `agentsview mcp --profile memory`를 Claude Code·Codex에 붙여 지난 결정 인용. 도구 목록·호출만 해 봤고 `agentsview agent setup`은 실행하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Related

- [[claude-code]]와 [[codex]]의 세션 파일을 읽는다. 둘 다 세션 기록 위치·형식 근거. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[mcp]] 서버(`agentsview mcp`, 읽기 전용 도구 23개)를 내놓는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 한국어 검색 한계(FTS5 낱말 단위 대 부분 문자열, CJK 사이드카)는 [[korean-search]] 주제다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 화면 이관 작업 기록 찾기로 [[legacy-modernization]]과 닿는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 세션 리뷰 관점에서 [[plannotator]](사람이 계획을 리뷰), [[code-review]]와 보완 관계. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[headroom]] — 토큰 비용의 다른 쪽. agentsview는 세션이 쓴 토큰·비용을 사후에 세고(캐시 적중률 95.4%, `session diagnose`의 큰 도구 결과 목록), headroom은 도구 결과를 모델 앞에서 줄인다. 둘 다 LiteLLM 가격표(`model_prices_and_context_window.json`)를 받으려 했다. (아이디어) headroom을 붙이기 전후 세션을 agentsview로 비교한다. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[litellm]] — 시작할 때 받는 가격표와 바이너리 내장 스냅숏. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agent-memory]] — `agentsview mcp --profile memory`로 지난 결정을 인용하는 아이디어, agentmemory와의 비교. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[cautions]] — 인사이트의 `claude -p`, 대화 화면 비밀값 노출, 호스트 이름 라벨, 가격표·업데이트 확인.
- [[2026-12-01-agentsview]] — 원문 글.
- [[deja-vu]] — 같은 계열(세션 파일 색인)이지만 에이전트용 recall·handoff·restore 쪽. 비용·헬스 화면은 agentsview, 에이전트에 건네는 길은 deja-vu로 나눠 쓴다(같은 세션으로 비교, 1회). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- [[rtk]] — rtk는 셸 출력을 앞에서 줄이고 `rtk gain`으로 절감을 세는데, JSON 리포터를 끼우는 명령은 절감률이 부풀었다(Playwright 84.2% 대 37.1%). 세션 비용을 사후에 세는 agentsview와 함께 보면 출력 절감과 비용 절감을 나눠 볼 수 있다(아이디어). [source: 2026-12-11-rtk | as-of: 2026-12-11]
