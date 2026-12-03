---
name: 2026-12-01-agentsview
description: "원문 글: Claude Code와 Codex가 한 일을 한 화면에서: 내 맥에서 도는 세션 기록·비용 뷰어 agentsview. 코딩 에이전트가 남긴 세션 파일을 내 맥의 SQLite에 모아, 대화 기록·검색·토큰 비용·세션 품질을 웹 화면과 CLI로 보여 주는 Go 단일 바이너리예요."
metadata:
  type: "article"
  title: "Claude Code와 Codex가 한 일을 한 화면에서: 내 맥에서 도는 세션 기록·비용 뷰어 agentsview"
  date: "2026-12-01"
  repo: "kenn-io/agentsview"
  tags: ["AI", "세션 분석", "토큰 비용", "Claude Code", "Codex"]
  reading_minutes: 28
  byline: "2026년 12월 1일 읽는 데 28분 github.com/kenn-io/agentsview v0.49.1 (71c4134)"
  human_page: "../../site/2026-12-01-agentsview.html"
---

# Claude Code와 Codex가 한 일을 한 화면에서: 내 맥에서 도는 세션 기록·비용 뷰어 agentsview

코딩 에이전트가 남긴 세션 파일을 내 맥의 SQLite에 모아, 대화 기록·검색·토큰 비용·세션 품질을 웹 화면과 CLI로 보여 주는 Go 단일 바이너리예요.

## 세 줄 요약

- agentsview는 `~/.claude`, `~/.codex` 같은 에이전트 세션 폴더를 읽어 로컬 SQLite에 쌓고, 127.0.0.1에 웹 화면을 띄워 세션 목록·대화·검색·토큰 비용·세션 헬스를 보여 줘요. 같은 데이터를 CLI와 MCP 서버로도 꺼낼 수 있어요.
- 제 실제 세션은 읽히지 않고, 가짜 FE 프로젝트 세션 7개(Claude Code 4, Codex 3)를 가짜 HOME에 만들어 돌렸어요. 동기화는 28ms였고 비용은 손 계산과 맞았어요. 웹 화면의 한국어 검색은 조사가 붙은 낱말을 놓쳤고, CLI의 부분 문자열 검색으로는 찾았어요.
- 기본값에서 밖으로 나가려 한 건 가격표 받기와 업데이트 확인뿐이었고 세션 내용은 실리지 않았어요. 다만 "활동 인사이트" 생성 버튼은 PATH의 `claude` CLI에 세션 요약을 넘겨요. 여러 에이전트를 쓰는 팀이 사용 방식과 비용을 돌아볼 때 맞는 도구예요.

요즘은 한 사람이 Claude Code와 Codex를 같이 쓰는 일이 흔해요. 화면 이관 작업이라면 Claude Code에게 레거시 JSP를 읽혀 React로 옮기고, 성능 손보기는 Codex에 맡기는 식이에요. 그러다 보면 "지난주 쿠키 문제는 어느 세션에서 고쳤더라", "이번 달 에이전트 비용이 얼마나 나왔지" 같은 질문이 생겨요. 답은 모두 `~/.claude/projects`와 `~/.codex/sessions` 아래 JSONL 파일에 있지만, 날짜별로 흩어진 파일을 직접 열어 보기는 어려워요.

agentsview는 이 파일들을 모아 한 화면에서 보여 주는 도구예요. GitHub 설명은 "Claude Code, Codex와 50개가 넘는 에이전트를 위한 로컬 우선 세션 검색·분석·토큰 통계"예요. 2026년 2월에 만들어졌고, 이 글을 쓰는 날 기준으로 스타 6,577개, 포크 688개예요. 오늘 오전에도 v0.49.1이 나왔을 만큼 자주 바뀌어요.

세션 파일에는 코드, 파일 경로, 가끔은 키 같은 민감한 값이 그대로 들어 있어요. 그래서 이번에는 제 실제 세션을 한 번도 읽히지 않았어요. 가짜 FE 프로젝트 세션을 직접 만들어 가짜 HOME 안에만 두고, 도구가 진짜 폴더로 새지 않는지부터 확인했어요. 그다음 세션 보기, 검색, 토큰·비용 대시보드, 인사이트를 써 보고 밖으로 무엇이 나가는지 기록했어요.

## 에이전트 세션 파일을 모아 보는 로컬 아카이브

구조는 단순해요. `agentsview` 바이너리 하나가 에이전트별 세션 폴더를 찾아 읽고, 파싱한 결과를 데이터 폴더(기본 `~/.agentsview`)의 `sessions.db`에 쌓아요. 같은 프로세스가 웹 화면과 API를 `127.0.0.1:8080`에 띄우고, 파일 감시로 새 메시지가 생기면 바로 반영해요. 이 서버가 곧 데몬이라서 `session list`, `report usage` 같은 CLI 명령도 떠 있는 데몬에서 읽어요.

읽는 에이전트는 Claude Code, Codex, Copilot CLI, Gemini CLI, Cursor, OpenCode 등 README의 지원 표만 74줄이에요. 화면에서 볼 수 있는 건 이래요.

- **세션**: 목록, 대화 기록, 메시지별 컨텍스트·출력 토큰, 도구 호출, 세션 비용
- **검색**: `Cmd+K` 전체 텍스트 검색, 켜면 의미 검색
- **사용량**: 일별 비용·토큰, 프로젝트·모델·에이전트별 배분, 캐시 효율, 두 모델 비교
- **품질**: 세션 헬스 점수, 도구 실패와 복구 흐름, 규칙 기반 권장 사항
- **최근 편집**: 에이전트가 고친 파일 목록
- **그 밖에**: 비밀값 탐지, 활동 인사이트(LLM 요약), MCP 서버

라이선스는 MIT, 본체는 Go, 화면은 Svelte 5예요. 화면은 한국어를 포함해 8개 언어를 지원해서, 브라우저 언어가 한국어면 처음부터 한국어로 떠요.

*[그림] 가짜 세션 7개를 읽은 첫 화면이에요. 왼쪽이 세션 목록, 오른쪽이 요약 카드와 활동 히트맵, 상위 세션이에요. 머신 라벨 demo-mac은 config.toml에 직접 넣은 이름이에요. 127.0.0.1:5650에 띄운 서버를 headless 브라우저로 캡처했어요.*

## 직접 써 봤어요

Apple M5 Pro(메모리 48GB), macOS 26.6.2에서 해 봤어요. 릴리스 바이너리를 작업 폴더에 받고, 빈 환경(`env -i`)과 가짜 HOME으로 감싸는 래퍼를 만들었어요. 그 가짜 HOME에 가짜 세션 파일을 쓰고, 도구가 그 밖을 읽지 않는지 확인한 뒤 서버를 띄웠어요. HTTP(S) 요청은 모두 기록만 하고 거절하는 로컬 프록시로 보냈고, 0.5초마다 `lsof`로 프로세스의 바깥 연결도 살폈어요. 실행 결과는 실제 출력에서 필요한 부분만 옮겼고 줄인 곳은 …로 표시했어요. 경로의 사용자 이름은 `~`로 줄였어요.

### 릴리스 바이너리 받기

README의 설치 방법은 `curl -fsSL https://agentsview.io/install.sh | bash`, 데스크톱 앱(`brew install --cask agentsview`), Docker 세 가지예요. 설치 스크립트(214줄)부터 읽어 봤어요. `/usr/local/bin`에 쓸 수 있으면 거기에, 아니면 `~/.local/bin`에 바이너리를 넣고, `SHA256SUMS`로 검증한 뒤 `codesign -s -`로 임시 서명을 해요. 셸 설정 파일은 건드리지 않고 PATH 안내만 출력해요. 문제 될 단계는 없었지만 전역 설치 대신 같은 릴리스 파일을 작업 폴더에 직접 받았어요.

```
gh release download v0.49.1 --repo kenn-io/agentsview \
  -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p 'SHA256SUMS'
shasum -a 256 -c sum.txt
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz -C bin
bin/av-sandbox.sh version
```

*실행 결과*

```
download seconds: 5
agentsview_0.49.1_darwin_arm64.tar.gz: OK
…
agentsview v0.49.1 (commit 71c41346a11463b840633220b7c9de82db81f335, built 2026-12-01T00:38:55Z)
```

압축 파일은 55.8MB, 풀면 바이너리 하나가 148MB예요. 웹 화면까지 바이너리 안에 들어 있어서 Node나 npm이 필요 없어요. 릴리스에는 Apple 공증 결과 JSON(`"status": "accepted"`)도 같이 올라와 있어요. 참고로 README 본문은 아직 v0.48.0을 최신이라고 적고 있었어요. README와 문서는 main 브랜치를 따라간다고 밝히고 있어요.

### 빈 환경과 가짜 HOME으로 감싸기

agentsview는 데이터 폴더와 에이전트 폴더를 모두 HOME 기준으로 찾아요. 그래서 환경 변수를 비우고 HOME을 작업 폴더 안으로 바꾼 래퍼(`av-sandbox.sh`)로만 실행했어요. Claude Code와 Codex 폴더는 환경 변수로 한 번 더 못 박았어요.

```
# bin/av-sandbox.sh (요약)
W=~/Desktop/Dev/OSS/work/agentsview
exec env -i PATH="$W/shim:$W/bin:/usr/bin:/bin:/usr/sbin:/sbin" \
  HOME="$W/home" TMPDIR="$W/tmp" \
  AGENTSVIEW_DATA_DIR="$W/home/.agentsview" \
  CLAUDE_PROJECTS_DIR="$W/home/.claude/projects" \
  CODEX_SESSIONS_DIR="$W/home/.codex/sessions" \
  NODE_EXTRA_CA_CERTS="…" DO_NOT_TRACK=1 AGENTSVIEW_TELEMETRY_ENABLED=0 \
  HTTPS_PROXY=http://127.0.0.1:5651 HTTP_PROXY=http://127.0.0.1:5651 \
  "$W/bin/agentsview" "$@"
```

기본값을 확인하는 실행에서는 텔레메트리 변수 두 개를 빼고 돌렸어요. PATH 맨 앞의 `shim` 폴더에는 `open`, `osascript`, `claude`, `codex`, `gemini`, `copilot`, `kiro-cli`라는 이름의 가짜 실행 파일을 넣었어요. 불리면 인자를 기록하고 실패로 끝나요. 소스를 보니 agentsview는 브라우저를 열 때 `open`을, 인사이트를 만들 때 PATH의 에이전트 CLI를, 세션을 터미널에서 이어 갈 때 `osascript`를 부를 수 있어서, 무엇이 언제 불리는지 보려고 둔 장치예요.

### 가짜 FE 프로젝트 세션 만들기

문서가 말하는 형식대로 세션 파일을 쓰는 작은 파이썬 스크립트를 만들었어요. 프로젝트 경로는 이 맥에 없는 `/Users/dev/projects/shop-admin-fe`와 `design-tokens`로 정했어요. Claude Code 세션 4개(주문 그리드 이관, 로그인 쿠키 장애, dayjs 교체, as-is/to-be 화면 비교 스크립트)와 Codex 세션 3개(가상 스크롤, eslint 정리, 번역 키 검사)예요. 도구 호출, 테스트 실패와 재시도, 토큰 사용량을 넣었고, 쿠키 장애 세션에는 비밀값 탐지를 보려고 지어낸 AWS 키를 하나 넣었어요.

```
# Claude Code: ~/.claude/projects/<cwd의 /를 -로 바꾼 이름>/<세션 ID>.jsonl
{"type":"user","sessionId":"…","cwd":"/Users/dev/projects/shop-admin-fe","gitBranch":"fix/login-session",
 "message":{"role":"user","content":"배포 직후부터 사용자가 몇 분마다 다시 로그인해야 한대. …"},…}
{"type":"assistant","message":{"model":"claude-opus-4-8","content":[{"type":"tool_use","name":"Grep",…}],
 "usage":{"input_tokens":8,"cache_creation_input_tokens":6120,"cache_read_input_tokens":14200,"output_tokens":240}},…}
{"type":"ai-title","aiTitle":"배포 후 로그인이 자꾸 풀리는 문제 조사",…}

# Codex: ~/.codex/sessions/YYYY/MM/DD/rollout-<시각>-<ID>.jsonl
{"type":"session_meta","payload":{"id":"…","cwd":"/Users/dev/projects/shop-admin-fe","originator":"codex_cli_rs",…}}
{"type":"turn_context","payload":{"model":"gpt-5.3-codex",…}}
{"type":"response_item","payload":{"type":"function_call","name":"exec_command","arguments":"{\"cmd\": \"rg -n …\"}",…}}
{"type":"response_item","payload":{"type":"custom_tool_call","name":"apply_patch","input":"*** Begin Patch\n*** Update File: src/pages/orders/OrderGrid.tsx …"}}
{"type":"event_msg","payload":{"type":"token_count","info":{"last_token_usage":{"input_tokens":21030,"cached_input_tokens":18304,"output_tokens":1288,…}}}}
```

필드는 레포의 테스트용 JSONL 빌더(`internal/testjsonl`)와 파서 코드를 보고 맞췄어요. 모델 이름은 agentsview에 단가가 들어 있는 `claude-sonnet-4-6`, `claude-opus-4-8`, `gpt-5.3-codex`로 골랐어요.

### 진짜 폴더로 새지 않는지 먼저 확인하기

세션을 읽히기 전에 두 가지를 봤어요. 하나는 소스예요. 기본 폴더는 모두 Go의 `os.UserHomeDir()`에 상대 경로를 붙여 만들고, 이 함수는 맥에서 HOME 환경 변수를 그대로 써요. 계정 정보(`user.Current()`)로 홈을 찾는 곳은 PostgreSQL 서비스 설치 코드 한 곳뿐이었어요. 다른 하나는 실제 동작이에요. `agentsview doctor sync`는 데몬을 띄우지 않고 에이전트별 탐색 경로를 보여 줘요.

```
AGENTSVIEW_NO_DAEMON=1 bin/av-sandbox.sh doctor sync
```

*실행 결과*

```
Sync Diagnostics
Version: v0.49.1 (commit 71c41346a11463b840633220b7c9de82db81f335, built 2026-12-01T00:38:55Z)
Data directory: ~/Desktop/Dev/OSS/work/agentsview/home/.agentsview
…
Database exists: no
…
Agent roots:
  claude: ~/Desktop/Dev/OSS/work/agentsview/home/.claude/projects (ok, configured)
  openclaude: ~/Desktop/Dev/OSS/work/agentsview/home/.openclaude/projects (missing, default)
  cowork: ~/Desktop/Dev/OSS/work/agentsview/home/Library/Application Support/Claude/local-agent-mode-sessions (missing, default)
  …
  codex: ~/Desktop/Dev/OSS/work/agentsview/home/.codex/sessions (ok, configured)
  …
```

탐색 경로 147줄이 전부 가짜 HOME 아래였고, 실제로 있는 폴더는 직접 만든 두 곳(`ok`)뿐이었어요. 진짜 `~/.claude`나 `~/.codex`로 돌아가는 경로는 없었어요. 실행을 모두 마친 뒤 진짜 홈에 `~/.agentsview`, `~/Library/Caches/agentsview`가 생기지 않았는지도 확인했어요.

### 서버 띄우고 동기화하기

```
bin/av-sandbox.sh serve --port 5650 --no-browser
```

*실행 결과*

```
  Opening database...
  Opening database completed in 2ms
  …
Watching 3 directories for changes (1 shallow) (2ms)
agentsview v0.49.1 listening at http://127.0.0.1:5650 (started in 114ms)
Database: ~/Desktop/Dev/OSS/work/agentsview/home/.agentsview/sessions.db
```

서버는 127.0.0.1에만 열렸어요(`lsof`: `TCP 127.0.0.1:5650 (LISTEN)`). `debug.log`에는 `discovered 7 files (4 claude, 3 codex, …)`와 `file sync: 7 files (7 synced, 0 skipped, 0 failed) in 28ms`가 남았어요. 데이터 폴더에는 `sessions.db`와 함께 자동 생성된 `auth_token`, `cursor_secret`이 든 `config.toml`, 설치 ID(`telemetry-install-id`), 사용량 캐시가 생겼고 다 합쳐 2.9MB였어요.

처음 띄운 화면에서는 세션마다 붙는 머신 라벨이 맥의 호스트 이름으로 나왔어요. 회사 맥처럼 호스트 이름에 사용자 이름이 들어 있다면 스크린샷이나 팀 공유에서 그대로 드러나요. `config.toml`에 `local_machine_name = "demo-mac"`을 넣고 데이터 폴더를 새로 만든 뒤 다시 띄웠어요. 이 글의 화면은 모두 그 뒤에 찍었어요.

### 세션 목록과 대화 보기

세션을 열면 대화가 메시지 단위로 나오고, 도구 호출은 접힌 채 한 줄씩 보여요(Read 경로, Bash 명령, Edit의 `+2 -2`). 어시스턴트 메시지마다 그 시점의 컨텍스트 크기와 출력 토큰이 붙고, 머리에는 모델, 단계 수, 세션 비용(US$0.26), 헬스 등급(A)이 나와요.

*[그림] Opus로 돌린 로그인 쿠키 장애 세션이에요. 가운데 Bash 도구 호출을 펼쳤더니 git grep 결과의 키가 가려지지 않고 그대로 보였어요. 이 키는 이번 시험을 위해 지어낸 값이에요.*

여기서 눈여겨볼 점이 두 가지 있었어요. 먼저 Read 도구의 결과, 즉 에이전트가 읽은 파일 내용은 아카이브에 저장되지 않아요. 저장소를 열어 보니 `.env.local`과 `session.ts`를 Read한 결과는 길이(166, 90)만 남고 내용은 0글자였어요. 문서에 따르면 `result_content_blocked_categories`의 기본값이 `["Read", "Glob"]`이에요. 반면 Bash, Grep, Edit 결과는 저장돼요. 같은 키라도 Read로 읽으면 남지 않고, `git grep`으로 찾으면 남아요.

*실행 결과*

```
$ sqlite3 'file:sessions.db?immutable=1' "select tool_name, file_path, result_content_length, … from tool_calls …"
Grep|/Users/dev/projects/shop-admin-fe/src|130|0
Read|/Users/dev/projects/shop-admin-fe/.env.local|166|0
…
tool_result_events (message ordinal | content_length | stored chars):
1|130|130
3|166|0
5|110|108
7|90|0
…
```

그리고 대화 화면은 비밀값을 가리지 않아요. 탐지된 키도 펼치면 전체가 보여요. 가려 주는 건 시크릿 목록과 내보내기예요. 뒤에서 다시 볼게요.

### 검색: 영어 식별자는 잘 찾고, 한국어는 조사에 걸려요

`Cmd+K`로 검색 창을 열면 전체 텍스트, 시맨틱, 하이브리드 세 가지 방식이 있어요. 시맨틱은 꺼져 있고 "의미 검색이 꺼져 있습니다 · 모든 Kenn 앱이 공유할 295MB를 한 번 다운로드합니다"라는 안내와 켜기 버튼이 나와요. 이번에는 켜지 않았어요.

`SameSite`, `OrderGrid` 같은 영어 식별자는 메시지, 도구 입력, 도구 결과에서 모두 잘 찾았어요. 한국어는 달랐어요. 화면의 전체 텍스트 검색은 낱말 단위(SQLite FTS5)라서 조사가 붙은 말을 놓쳐요. "스크롤"로 찾으면 "가상 스크롤 붙여 줘"라고 띄어 쓴 Codex 세션만 나오고, "스크롤이 끊긴다", "가상 스크롤도"라고 쓴 Claude 세션은 빠졌어요.

*[그림] 검색 창에서 "스크롤"을 찾은 결과예요. Claude 세션에도 "스크롤이", "스크롤도"가 있지만 나오지 않았어요. 결과 아래 줄이 꺼져 있는 의미 검색 안내예요.*

CLI의 `session search`는 기본이 부분 문자열 검색이라 결과가 달라요. `--fts`를 붙이면 화면과 같은 방식이 돼요.

```
bin/av-sandbox.sh session search '로그인' --fts --include-one-shot
bin/av-sandbox.sh session search '로그인' --include-one-shot
```

*실행 결과*

```
$ agentsview session search '로그인' --fts --include-one-shot
(no matches)

$ agentsview session search '로그인' --include-one-shot
ID                                    MATCH  AGE  PROJECT        LOCATION  SNIPPET
3edc21af-8665-5c08-9a0a-e7856bfd6262  #0     5d   shop_admin_fe  message   배포 직후부터 사용자가 몇 분마다 다시 로그인해야 한대. …
3edc21af-8665-5c08-9a0a-e7856bfd6262  #15    5d   shop_admin_fe  message   O 리디렉션 뒤 세션 쿠키가 빠져 몇 분마다 재로그인이 필요했다. …
```

한글을 글자 단위로 찾게 하려면 cppjieba 기반 사이드카를 `make install-cjk-fts`로 빌드해 바이너리 옆에 둬야 해요. Git, CMake 3.19 이상, C++14 컴파일러가 필요하고 릴리스 압축 파일에는 들어 있지 않아요. 이 맥에는 CMake가 없어서 해 보지 않았어요.

`--include-one-shot`을 붙인 데도 이유가 있어요. CLI는 사용자 메시지가 하나뿐인 세션을 "one-shot"으로 보고 목록과 검색에서 기본으로 빼요. 이번 데이터에서는 Codex 세션 3개와 dayjs 교체 세션이 여기에 걸려서, `session list`가 처음에 3개만 보여 주며 `Excluded 4 sessions by default: 4 one-shot.`이라고 알려 줬어요. 한 번 시키고 끝나는 Codex 작업이 많다면 기억해 둘 플래그예요. 웹 화면의 목록과 검색에는 다 나왔어요.

### 토큰과 비용 대시보드

사용량 탭이 이 도구의 중심이에요. 기간, 프로젝트, 에이전트, 모델로 거르고, 비용 보기와 토큰 보기를 바꿀 수 있어요.

*[그림] 최근 30일 비용 화면이에요. 가짜 세션 7개의 합이 US$0.68, 캐시 적중률은 95.4%예요. 그래프와 트리맵은 프로젝트별로 나뉘었어요.*

CLI로 보면 숫자가 표로 나와요.

```
bin/av-sandbox.sh report usage daily --since 2026-11-20 --breakdown
```

*실행 결과*

```
DATE                 INPUT  OUTPUT  CACHE_CR  CACHE_RD  COST   MODELS
----                 -----  ------  --------  --------  ----   ------
2026-11-24           33     1855    12860     152610    $0.12  claude-sonnet-4-6
  claude-sonnet-4-6  33     1855    12860     152610    $0.12
2026-11-25           14312  2240    0         70528     $0.07  gpt-5.3-codex
  gpt-5.3-codex      14312  2240    0         70528     $0.07
2026-11-26           39     2385    16680     185150    $0.26  claude-opus-4-8
  claude-opus-4-8    39     2385    16680     185150    $0.26
…
2026-12-01           9868   1320    0         36352     $0.04  gpt-5.3-codex
  gpt-5.3-codex      9868   1320    0         36352     $0.04
----                 -----  ------  --------  --------  ----   ------
TOTAL                32258  11390   45670     669706    $0.68
```

손으로도 맞춰 봤어요. 11월 26일 Opus 세션을 100만 토큰당 입력 $5, 출력 $25, 캐시 쓰기 $6.25, 캐시 읽기 $0.50으로 계산하면 0.2566달러로 표의 $0.26과 맞아요. 11월 25일 Codex 세션도 캐시 안 된 입력 $1.75, 캐시 읽기 $0.175, 출력 $14로 0.0687달러가 나와 $0.07과 맞았어요. Codex의 `input_tokens`에서 캐시된 만큼을 빼고 셈하는 것도 확인됐어요. 이 값은 가격표를 받아 오지 못한 상태(프록시가 거절)에서 바이너리에 내장된 LiteLLM 스냅숏으로 계산한 거예요.

*[그림] 같은 화면을 내려 보면 비용 상위 세션과 캐시 효율이 나와요. 캐시가 없었다면 US$1.94가 더 들었다고 계산해 줘요. 아래는 두 모델을 나란히 놓는 비교 표예요.*

비교 표에서 Sonnet 세션 3개는 합쳐 US$0.27, Opus 세션 1개는 US$0.26이었고, 세션당 비용은 Opus가 180.2% 높았어요. 모델이나 프로젝트를 골라 바로 견줄 수 있어요.

### 세션 헬스와 품질 화면

세션 머리의 등급 배지를 누르면 진단 패널이 열려요. 점수는 100점에서 깎는 방식이에요. 화면 비교 스크립트 세션은 레거시 서버가 꺼져 있다는 설정이라 Bash가 두 번 실패했고, 94점(도구 실패 -6)이 나왔어요. "관찰된 도구 시퀀스"에는 실패한 Bash 뒤에 Edit로, 다시 Bash로 복구한 흐름이 메시지 번호와 함께 나와요.

*[그림] 세션 헬스 패널이에요. 빨간 점이 실패한 호출, 초록 점이 내용이 있는 결과예요. 두 시퀀스 모두 "복구됨"으로 끝났어요.*

품질 탭은 이런 신호를 모아 규칙 기반 권장 사항을 보여 줘요. 이번 데이터에서는 "반복적인 실패나 재시도가 있는 세션을 확인하고 취약한 도구 사용 경로를 수정하세요. 7개 세션 중 2개에서 이 결정론적 패턴이 발생했습니다."가 나왔고, 평균 점수 99에 7개 모두 A였어요. 모델을 부르지 않고 계산한 값이라 비용이 들지 않아요.

*[그림] 품질 탭이에요. 권장 사항 아래에 프롬프트 완성도와 컨텍스트 헬스(컴팩션, 컨텍스트 압박) 신호 표가 이어져요. 마찰 로그는 기본으로 꺼져 있어요.*

아쉬운 점도 있었어요. CLI의 `session health` 목록은 FAILS 열이 모두 0이었는데, 같은 세션을 ID로 열면 도구 실패가 2번, 1번으로 나왔어요. 그리고 비밀값이 탐지된 쿠키 장애 세션은 `Secret findings: 1`인데도 100점이었어요. 헬스 점수는 유출을 감점하지 않아요.

*실행 결과*

```
$ agentsview session health
DATE        AGENT   GRADE  OUTCOME    MSGS  FAILS  PROJECT        ID
2026-11-30  claude  A      completed  9     0      shop_admin_fe  520c4545
2026-11-26  claude  A      completed  10    0      shop_admin_fe  3edc21af
2026-11-24  claude  A      completed  10    0      shop_admin_fe  ee1518bb
…
$ agentsview session health 520c4545-357a-5527-a67b-135ba8da8417
  Grade:   A (score 94)
  Tool failures:        2
$ agentsview session health 3edc21af-8665-5c08-9a0a-e7856bfd6262
  Grade:   A (score 100)
  …
  Secret findings:      1
```

### 에이전트가 고친 파일 모아 보기

최근 편집 탭에는 에이전트가 고친 파일이 프로젝트·경로별로 모이고, 누르면 그 변경을 만든 메시지로 가요. Claude Code의 Edit·Write와 Codex의 `apply_patch`가 함께 잡혔어요. 다만 `OrderGrid.tsx`가 두 줄로 나뉘었어요. Claude는 절대 경로를, Codex 패치는 프로젝트 기준 상대 경로를 남겨서 같은 파일로 묶이지 않은 것으로 보여요(추정).

*[그림] 최근 편집 목록이에요. 맨 아래 두 줄과 일곱 번째 줄의 orders/OrderGrid.tsx는 같은 파일이에요.*

### 세션에 남은 비밀값 찾기

동기화할 때 빠른 "확정" 규칙으로 비밀값을 찾고, `secrets scan`으로 후보 규칙까지 돌릴 수 있어요. 지어낸 키는 `git grep` 결과에서 잡혔고, 목록에는 앞뒤 네 글자만 보여요.

```
bin/av-sandbox.sh secrets list
```

*실행 결과*

```
SESSION                                   PROJECT           RULE                    LOCATION            VALUE
3edc21af-8665-5c08-9a0a-e7856bfd6262      shop_admin_fe     aws-access-key          tool_result_event   AKIA…4MVT
```

같은 출력에 있던 AWS 문서의 예시 키(`AKIAIOSFODNN7EXAMPLE`)는 잡히지 않았어요. 소스에 이런 자리표시 키를 일부러 거르는 함수(`notAWSPlaceholder`)가 있어요. 첫 실행 데이터로 돌려 본 `secrets scan`은 후보 10건을 냈는데, 값 끝이 `…Grid`, `…date`, `…sion`처럼 파일 경로 조각으로 보이는 `high-entropy-assignment` 오탐이었어요. 후보는 `secrets list`에 기본으로 나오지 않아요.

내보내기(`session export`)는 기본으로 비밀값을 가려요. `--reveal`을 줘야 원문이 나와요.

*실행 결과*

```
$ agentsview session export 3edc21af-… | grep -o 'AWS_ACCESS_KEY_ID=[^\"]*'
   4 AWS_ACCESS_KEY_ID=AKIA…4MVT
   2 AWS_ACCESS_KEY_ID=…MPLE
```

정리하면 시크릿 목록과 내보내기는 가리고, 대화 화면은 가리지 않아요. 화면을 띄워 놓고 다른 사람과 같이 볼 때 알아 두면 좋아요.

### 활동 인사이트는 PATH의 claude CLI를 불러요

활동 탭 맨 아래 "활동 인사이트"에는 에이전트 선택(기본 Claude)과 생성 버튼이 있어요. 문서에 따르면 `[insights]`에 OpenAI 호환 `endpoint`와 `model`을 설정하지 않으면 선택한 에이전트 CLI를 이 맥에서 실행해요. 소스를 보면 PATH에서 `claude`를 찾아 아래 인자로 띄우고, 프롬프트는 stdin으로 넘기고, 환경 변수는 전부 그대로 물려줘요. 소스 주석에도 "The full environment is passed through intentionally."라고 적혀 있어요. 진짜 `claude`가 PATH에 있다면 내 로그인으로 세션 요약이 모델에 전달되는 거예요.

이번에는 PATH에 가짜 `claude`만 있어서 눌러 봤어요. 가짜 CLI가 받은 인자와 stdin은 이랬어요.

*실행 결과*

```
19:34:44 claude -p --output-format json --no-session-persistence --tools
---- stdin (912바이트) ----
You are summarizing a day of AI agent activity. Provide a concise markdown summary of what was accomplished, key decisions made, and notable patterns. Group by project if multiple projects are present.

## Date: 2026-12-01
…
- Output tokens: 1320
- Cost: $0.04
…
### Session 1
- ID: codex:e32ec895-7013-5478-84ff-30bb08b5302e
- Project: shop_admin_fe
- Agent: codex
…
- First message: ko.json이랑 en.json 사이에 빠진 번역 키를 찾는 스크립트를 scripts/에 만들어 줘.
```

하루 통계와 함께 세션마다 프로젝트 이름과 첫 사용자 메시지가 들어가요. `--tools ""`로 도구는 끄고, `--no-session-persistence`로 이 실행이 Claude Code 세션 기록에 남지 않게 해요. 가짜 CLI가 실패하자 화면에는 `claude CLI failed: exit status 1`과 재시도 버튼이 나왔어요.

*[그림] 활동 탭이에요. 하루 동안의 동시 실행, 세션, 비용 아래에 인사이트 칸이 있어요. 가짜 claude가 실패해서 오류가 표시됐어요.*

### MCP 서버로 꺼내 보기

`agentsview mcp`는 같은 아카이브를 읽기 전용 MCP 도구로 내놓아요. 코딩 에이전트가 지난 세션의 결정을 찾아 근거 메시지와 함께 인용하게 하려는 기능이에요. 파이썬 스크립트로 stdio에 붙어 도구 목록을 받고 두 도구를 불러 봤어요.

```
python3 -I tools/mcp_probe.py bin/av-sandbox.sh   # 안에서 agentsview mcp를 띄워 JSON-RPC를 주고받고 종료
```

*실행 결과*

```
server: agentsview v0.49.1 | protocol 2025-06-18
tools (23): agentsview.skills, compare_usage, get_activity_report, get_child_sessions, … search_content, search_docs, search_sessions

--- tools/call search_content {"pattern": "SameSite", "limit": 3}
{"activity_cutoff":"…","coverage":{"lexical":{"status":"ready"},"semantic":{"reason":"not_configured","status":"unavailable"},…},
 "effective_mode":"substring","effective_scope":"all","exclusions":{"automated":true,"children":false,"one_shot":true,"recent_active":true},…}

--- tools/call get_usage_summary {}
{"agentTotals":[{"agent":"claude",…,"cost":{"microdollars":531394},…},{"agent":"codex",…,"cost":{"microdollars":148164},…}],
 "cacheStats":{…,"hitRate":0.9540460764369683,…,"savingsVsUncached":{"microdollars":1937321},…},…}
```

MCP 검색도 기본이 부분 문자열이고, one-shot 세션과 지금 진행 중인 세션은 빼요. 돈은 마이크로달러 정수로 나와요. 에이전트에 실제로 붙이는 `agentsview agent setup`과 `skills install`은 에이전트 설정을 바꾸기 때문에 실행하지 않았어요.

### 밖으로 무엇이 나가나

실행을 나눠 프록시 기록을 비교했어요. 프록시는 연결 요청을 기록만 하고 모두 403으로 거절해서 실제로 나간 건 없어요. `lsof`로 본 프록시를 거치지 않는 직접 연결은 0건이었고, headless 브라우저가 페이지에서 보낸 요청 1,456건 중 바깥 주소로 간 것도 0건이었어요(외부 글꼴이나 CDN을 쓰지 않아요).

| 실행 | 조건 | 바깥 연결 시도 |
| --- | --- | --- |
| 기본값 | 텔레메트리 변수 없음, 업데이트 확인 켬. 시작 후 화면 11번 열기 | `raw.githubusercontent.com:443` 2번(시작할 때), `github.com:443` 11번(화면을 열 때마다) |
| 조용히 | `--no-update-check`, `DO_NOT_TRACK=1`. 시작 후 화면 15번 열기, CLI, MCP | `raw.githubusercontent.com:443` 2번(시작할 때) |

`raw.githubusercontent.com`은 가격표예요. `debug.log`에 `BerriAI/litellm`의 `model_prices_and_context_window.json`과 `pydantic/genai-prices`의 `data.json`을 받으려다 `Forbidden`으로 실패한 기록이 남았어요. 공개 JSON을 받는 GET이라 세션 내용은 실리지 않아요. 서버 쪽에서 이걸 끄는 설정은 찾지 못했고(사용량 명령에만 `--offline`이 있어요), 받지 못해도 비용 계산은 내장 스냅숏으로 잘 됐어요. `github.com`은 업데이트 확인이에요. 문서는 답을 한 시간 캐시한다고 하는데, 실패한 답은 캐시되지 않아서 화면을 열 때마다 다시 시도했어요. `--no-update-check`를 주자 사라졌어요.

텔레메트리(PostHog 기반, `app_opened`, `search_run`, `session_viewed` 같은 이벤트)는 기본으로 꺼져 있어요. 텔레메트리 변수를 뺀 기본값 실행에서도 관련 연결은 없었고, 화면에서 옵트인을 묻는 창도 보지 못했어요.

## 써 보니

### 좋았던 점

- 바이너리 하나라 받아서 띄우기까지 금방이에요. 다운로드 5초, 서버 시작 0.1초, 세션 7개 동기화 28ms였어요.
- Claude Code와 Codex 세션이 한 목록, 한 비용 화면에 같이 나와요. 캐시 읽기·쓰기를 나눠 셈한 비용이 손 계산과 맞았어요.
- `doctor sync`로 탐색 경로를 미리 볼 수 있고, 모든 경로가 HOME을 따라서 가짜 HOME 격리가 깔끔했어요.
- 기본값이 조심스러워요. 127.0.0.1에만 열리고, 텔레메트리는 꺼져 있고, 에이전트가 읽은 파일 내용(Read 결과)은 저장하지 않아요.
- 헬스·품질 신호를 모델 없이 계산해서 공짜로 볼 수 있고, 근거 메시지로 바로 넘어가요.
- 한국어 화면이 있어요.

### 아쉬웠던 점

- 웹 화면의 한국어 검색이 조사 붙은 낱말을 놓쳐요. CLI 부분 문자열 검색을 쓰거나 사이드카를 직접 빌드해야 해요.
- CLI는 메시지 하나짜리 세션을 목록·검색에서 기본으로 빼서, 한 번 시키고 끝낸 Codex 작업이 안 보일 수 있어요.
- 대화 화면은 탐지된 비밀값도 그대로 보여 줘요. 머신 라벨 기본값도 호스트 이름이에요.
- 업데이트 확인은 실패하면 화면을 열 때마다 다시 시도하고, 가격표 받기는 끄는 설정을 찾지 못했어요.
- CLI 헬스 목록의 FAILS 열이 상세 화면과 달랐어요.
- 기능과 설정이 아주 많아요. 최상위 명령이 31개, 설정 문서(`configuration.md`)만 2,926줄이에요. 무엇이 켜져 있는지 파악하는 데 시간이 걸려요.

> **주의: 주의: 인사이트 버튼과 바깥으로 보내는 기능**
>
> "활동 인사이트 생성"과 "도구 효과 분석"은 `[insights]`에 endpoint를 정하지 않으면 PATH의 `claude`(또는 선택한 `codex` 등) CLI를 환경 변수를 모두 넘긴 채 실행하고, 세션 요약을 stdin으로 보내요. 회사 세션이라면 로컬 모델 endpoint를 지정하거나 버튼을 누르지 마세요. Gist 게시, PostgreSQL·ClickHouse push도 세션 내용을 밖으로 보내는 기능이에요(이번에는 쓰지 않았어요). 127.0.0.1 밖으로 열 때는 `--require-auth`가 필요해요.

## 어디에 써먹을 수 있을까

### 팀 회고에서 에이전트를 어떻게 썼는지 돌아보기

가짜 세션으로 해 본 범위는 이래요. 품질 탭의 권장 사항, 세션별 헬스 점수와 실패 뒤 복구 흐름, 최근 편집 목록으로 "어디서 헤맸고 무엇을 고쳤는지"를 짚을 수 있었어요. 레거시 서버가 안 떠서 실패를 반복한 화면 비교 세션은 바로 눈에 띄었어요. 여기부터는 아이디어예요. 각자 자기 맥에서 `report stats --format json`(세션 길이, 도구 구성, 캐시 효율, 결과 분포)을 뽑아 회고 때 모으면, 세션 원문을 공유하지 않고도 사용 패턴을 비교할 수 있어요. 팀 대시보드가 필요하면 PostgreSQL로 push하는 기능이 있지만 세션 내용이 같이 가니 `projects`, `exclude_projects`로 범위를 정해야 해요. PG push는 해 보지 않았어요.

### 에이전트 비용 추적

해 본 것은 `report usage daily --breakdown`으로 날짜·모델별 비용을 뽑고, 화면에서 모델 비교(세션당 Opus가 Sonnet보다 180% 높음)와 캐시 절감액(US$1.94)을 본 거예요. 아이디어로는 `report usage daily --json`을 주 1회 돌려 팀 채널에 올리거나, `report usage statusline`을 상태 표시줄에 붙여 오늘 쓴 금액을 보게 할 수 있어요. 비용만 모으고 싶다면 문서에 나온 `archive_content = "usage"`로 대화 내용 없이 사용량만 저장하는 별도 아카이브를 둘 수도 있어요. 이 두 가지는 해 보지 않았어요. 금액은 LiteLLM 공개 단가로 계산한 값이라, 구독 요금제로 쓰는 경우 실제 청구액과 같지 않을 수 있어요.

### 세션에 남은 비밀값 점검

해 본 것은 동기화 때 확정 규칙으로 지어낸 AWS 키를 잡고, 목록과 내보내기에서 가려진 걸 확인한 데까지예요. 아이디어로는 `secrets list --json`을 주기적으로 돌려 새 항목이 생기면 그 키를 교체하는 습관을 들일 수 있어요. 에이전트가 `cat`이나 `grep`으로 `.env`를 읽은 기록은 Bash 결과로 남으니까요.

### 화면 이관 작업의 기록 찾기

해 본 것은 `OrderGrid`로 검색해 그리드 이관 세션과 가상 스크롤 세션을 함께 찾고, 최근 편집에서 `OrderGrid.tsx`를 고친 세션으로 바로 간 거예요. 아이디어로는 as-is/to-be 비교 작업을 여러 에이전트에 나눠 맡길 때, 화면 ID나 컴포넌트 이름으로 "이 화면은 어느 세션에서 왜 이렇게 바뀌었나"를 거슬러 찾는 데 쓸 수 있어요. 파일 줄이나 커밋에서 거꾸로 세션을 찾는 `why` 명령도 있지만 해 보지 않았어요.

### 코딩 에이전트의 지난 대화 기억

해 본 것은 MCP 서버의 도구 23개 목록과 `search_content`, `get_usage_summary` 호출까지예요. 아이디어로는 `agentsview mcp --profile memory`를 Claude Code나 Codex에 붙여, 에이전트가 지난 세션의 결정을 찾아 근거와 함께 인용하게 할 수 있어요. 붙이는 명령(`agentsview agent setup`)은 에이전트 설정을 바꾸기 때문에 실행하지 않았어요.

## 마치며

agentsview는 여러 에이전트에게 맡긴 일을 한곳에서 다시 보고, 얼마 들었는지 세는 데 잘 맞는 도구였어요. 바이너리 하나로 금방 뜨고, Claude Code와 Codex 세션이 한 화면에 섞여 나오고, 비용 계산도 정확했어요. 기본값도 대체로 조심스러웠어요. 다만 한국어 검색은 조사에서 걸리고, 인사이트 버튼은 내 `claude` CLI를 부르고, 대화 화면은 비밀값을 가리지 않아요.

처음 써 본다면 데이터 폴더를 따로 정하고 업데이트 확인을 끈 채로 화면부터 열어 보세요. 인사이트 버튼은 무엇이 어디로 가는지 이해한 다음에 눌러도 늦지 않아요.

```
# README 방식은 curl -fsSL https://agentsview.io/install.sh | bash (이 글에서는 릴리스 파일을 직접 받았어요)
gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p SHA256SUMS
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz
AGENTSVIEW_DATA_DIR=~/agentsview-data DO_NOT_TRACK=1 ./agentsview serve --no-update-check   # http://127.0.0.1:8080
./agentsview report usage daily --breakdown                    # 날짜·모델별 비용
./agentsview session search '로그인' --include-one-shot         # 한국어는 CLI 부분 문자열 검색이 잘 찾아요
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, agentsview v0.49.1 darwin\_arm64 릴리스 바이너리, 캡처용 uv 0.11.32 + Playwright 1.63.0(Chromium headless, 1440×900, ko-KR) |
| 설치·첫 실행까지 | 다운로드 5초(gh release download), 첫 `version` 1.3초, `serve` 시작 114ms, 세션 파일 7개 동기화 28ms |
| 라이선스 · 스타 | MIT · ★ 6,577, 포크 688 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agentsview` (97MB, 1bdff82, 문서·소스 읽기용, 빌드 안 함) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/agentsview` (205MB: 바이너리 148MB, 압축 파일 56MB, 가짜 HOME 3.1MB) |
| 폴더 밖에 남은 것 | `~/.cache/uv`와 Playwright 브라우저 캐시(캡처용, 기존 캐시). agentsview는 가짜 HOME 안에 `.agentsview`(2.9MB)와 `Library/Caches/agentsview`(40KB, `sqlite-trends`)를 만들었고, 진짜 홈의 `~/.agentsview`, `~/Library/Caches/agentsview`, `~/.local/bin/agentsview`, `/usr/local/bin/agentsview`는 생기지 않았어요. |
| 떠 있는 프로세스 | 없음. `serve`, 로그 프록시(5651), `lsof` 감시 루프를 끄고 5650·5651 포트가 빈 것을 확인 |

```
# 1. 클론(읽기용)과 릴리스 받기
git clone --depth 1 https://github.com/kenn-io/agentsview.git ~/Desktop/Dev/OSS/repos/agentsview
gh api repos/kenn-io/agentsview                       # ★ 6,577, MIT, 2026-02-19 생성
cd ~/Desktop/Dev/OSS/work/agentsview/dl
gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p SHA256SUMS \
  -p 'agentsview_0.49.1_darwin_arm64.tar.gz.macos-notarization.json'
shasum -a 256 -c sum.txt                              # OK
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz -C ../bin

# 2. 격리 래퍼 bin/av-sandbox.sh (env -i, 가짜 HOME, shim PATH, 프록시) + shim/ 7개 + tools/deny_proxy.py
bin/av-sandbox.sh version; bin/av-sandbox.sh --help; bin/av-sandbox.sh serve --help

# 3. 가짜 세션 7개
python3 -I tools/gen_sessions.py home                 # Claude 4개, Codex 3개
AGENTSVIEW_NO_DAEMON=1 bin/av-sandbox.sh doctor sync  # 147줄 모두 가짜 HOME 아래

# 4. 관찰 장치
python3 -I tools/deny_proxy.py 5651 logs/proxy.txt &  # 기록 후 403
tools/net_watch.sh logs/lsof-net.txt &                # 0.5초마다 lsof -a -nP -i -c agentsview

# 5. 실행 1·2 (기본값): AV_DEFAULTS=1 AV_PROXY=1 bin/av-sandbox.sh serve --port 5650 --no-browser
bin/av-sandbox.sh session list [--include-one-shot]; report usage daily --since 2026-11-20 --breakdown
bin/av-sandbox.sh session diagnose 520c4545-…; session health; secrets list; secrets scan; secrets list --confidence all
uv run --quiet --with playwright==1.63.0 python -I tools/explore.py http://127.0.0.1:5650 tmp/explore / /usage … /data
#   세션 파일 한 개를 중간부터 고쳐 다시 쓰자 증분 파서가 이전 오프셋부터 읽어서(실제 에이전트는 덧붙이기만 함),
#   데이터 폴더를 지우고 처음부터 다시 동기화했어요.

# 6. 실행 3 (조용히): config.toml에 local_machine_name = "demo-mac", 데이터 폴더 새로 만들기
AV_PROXY=1 bin/av-sandbox.sh serve --port 5650 --no-browser --no-update-check
uv run --quiet --with playwright==1.63.0 python -I tools/capture_ui.py http://127.0.0.1:5650 shots logs \
  sessions detail health search search2 usage cache quality edits activity insight
bin/av-sandbox.sh session search '로그인' [--fts] --include-one-shot     # 한국어 FTS 대 부분 문자열
bin/av-sandbox.sh report usage daily --since 2026-11-20 --breakdown; session health; report stats --include-one-shot
bin/av-sandbox.sh secrets list; session export 3edc21af-… | grep -o 'AWS_ACCESS_KEY_ID=…'
python3 -I tools/mcp_probe.py bin/av-sandbox.sh       # initialize → tools/list → search_content, get_usage_summary

# 7. 정리
kill <serve, proxy, lsof 감시 PID>; lsof -nP -iTCP:5650; lsof -nP -iTCP:5651   # 비어 있음
# 로그 원본: work/agentsview/logs/*.txt (60-network-summary.txt에 바깥 연결 시도 정리)
```
