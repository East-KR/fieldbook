---
name: 2026-12-01-agentmemory
description: "원문 글: 세션이 끝나도 남는 기억: 코딩 에이전트 공용 메모리 agentmemory를 키 없이 돌려 보기. Claude Code·Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 내 맥의 서버에 모으고, API 키 없이 BM25로 찾고, MCP·뷰어·리플레이로 다시 꺼내 보는 메모리 서버예요."
metadata:
  type: "article"
  title: "세션이 끝나도 남는 기억: 코딩 에이전트 공용 메모리 agentmemory를 키 없이 돌려 보기"
  date: "2026-12-01"
  repo: "rohitg00/agentmemory"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "로컬 검색"]
  reading_minutes: 26
  byline: "2026년 12월 1일 읽는 데 26분 github.com/rohitg00/agentmemory v0.9.34 (da093fa)"
  human_page: "../../site/2026-12-01-agentmemory.html"
---

# 세션이 끝나도 남는 기억: 코딩 에이전트 공용 메모리 agentmemory를 키 없이 돌려 보기

Claude Code·Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 내 맥의 서버에 모으고, API 키 없이 BM25로 찾고, MCP·뷰어·리플레이로 다시 꺼내 보는 메모리 서버예요.

## 세 줄 요약

- agentmemory는 코딩 에이전트의 훅이 보내는 프롬프트·도구 호출·답변을 내 맥의 서버에 모으고, MCP 도구 48개와 웹 뷰어로 여러 에이전트가 같이 꺼내 쓰게 하는 메모리 서버예요.
- 키 없는 모드에서 저장, BM25 검색(1~39ms), 세션 리플레이, 비밀값 가리기는 잘 됐어요. 지식 그래프는 파일 노드만 생기고, 노드 사이 관계는 LLM이 개념을 뽑아 줘야 채워져요. 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크에서는 엔진이 워커 레지스트리에 붙지 못해 워커 바이너리를 직접 받아 넣어야 했어요.
- 에이전트에게 같은 결정을 매번 다시 설명하는 사람에게 맞아요. 이미 써 둔 문서는 qmd로, 문서로 남지 않은 작업 기억은 agentmemory로 나눠 쓰면 돼요.

지난번 qmd 글에서는 이미 써 둔 마크다운 문서를 찾는 법을 봤어요. 이번에는 문서로 남기지 않은 쪽이에요. 화면 현대화를 하다 보면 에이전트와 일하면서 정하는 것들이 계속 생겨요. "주문 목록은 as-is처럼 날짜를 yyyy.MM.dd로 보여 준다", "로그인이 자꾸 풀리던 건 SameSite 쿠키 때문이었다" 같은 것들이요. 그런데 다음 날 새 세션을 열면 에이전트는 이걸 몰라요. Claude Code에서 정한 걸 Codex나 Cursor는 더 모르고요.

agentmemory는 이 문제를 겨냥한 도구예요. GitHub 스타가 3만 개를 넘었고, README가 붙일 수 있다고 적은 에이전트가 스무 개가 넘어요. 직접 써 보면서 세 가지를 확인하고 싶었어요. API 키 없이 어디까지 되는지, 훅이 무엇을 기록하고 무엇을 가리는지, 그리고 이 맥에서 무엇이 밖으로 나가는지요. 제 실제 세션은 하나도 넣지 않았어요. 도구에 든 데모 명령과 제가 만든 합성 세션만 썼어요.

## 한마디로, 에이전트 옆에 붙는 기억 서버

흐름은 이래요. 에이전트가 세션을 시작하고, 프롬프트를 받고, 도구를 쓰고, 답을 끝낼 때마다 훅이 그 내용을 로컬 서버의 `/agentmemory/observe`로 보내요. 서버는 받은 기록을 관찰(observation) 하나로 저장하고 BM25 키워드 인덱스에 넣어요. 관찰에 나온 파일과 개념은 지식 그래프의 노드가 돼요. 에이전트는 MCP 도구로 이 기록을 검색하거나 오래 남길 기억(memory)을 저장하고, 사람은 웹 뷰어로 봐요.

서버는 Node 프로그램 하나가 아니에요. iii라는 Rust 엔진이 워커 프로세스 셋을 띄워 묶는 구조예요. 파일에 키-값을 저장하는 state 워커, REST를 받는 http 워커, 그리고 agentmemory 본체인 Node 워커예요. 이번에 띄운 포트를 정리하면 이래요. 셋 다 127.0.0.1에만 열렸어요.

| 포트 | 프로세스 | 하는 일 | 기본 포트 |
| --- | --- | --- | --- |
| 5670 | http 워커 | REST API, MCP(Streamable HTTP), 뷰어 실시간 이벤트(SSE) | 3111 |
| 5671 | iii 엔진 | 워커끼리 쓰는 내부 웹소켓 | 49134 |
| 5672 | Node 워커 | 웹 뷰어 | 3113 |

"키 없는 모드"는 LLM 제공자를 고르지 않은 상태예요. 이때는 관찰을 LLM으로 요약하거나 압축하지 않고, 기억을 통합(consolidation)하지 않고, 그래프에 넣을 개념도 뽑지 않아요. 검색은 BM25만 써요. 의미 검색은 `EMBEDDING_PROVIDER=local`로 내 맥에서 도는 작은 임베딩 모델을 켤 수 있다고 README에 있지만, 이번에는 키 없는 기본값만 봤어요.

*[그림] 뷰어의 개요 탭. 데모 세션 3개와 합성 세션 3개를 넣은 뒤예요. 오른쪽 위 "6 FEATURES OFF"는 꺼져 있는 기능 수 표시예요.*

써 본 버전은 npm 0.9.34(2026-11-28 배포)이고, 클론은 그 뒤 커밋인 da093fa예요. 라이선스는 Apache-2.0, 스타는 30,706개예요. README가 100KB, CHANGELOG가 251KB이고 README 번역이 32개 언어로 있어요.

## 직접 써 봤어요

Apple M5 Pro(메모리 48GB) 맥과 Node 22.23.3에서 해 봤어요. 모든 명령은 깨끗한 환경(`env -i`)과 작업 폴더 안의 가짜 HOME으로 감싼 래퍼로 돌렸어요. 의존성을 먼저 열어 보고, 서버를 띄우고, 데모와 합성 세션으로 저장·검색·그래프·리플레이를 본 다음, MCP 도구 목록과 Claude Code 연결 설정을 확인했어요. 마지막으로 서버가 꺼졌을 때 훅이 어떻게 되는지와 밖으로 나간 연결을 봤어요. 실행 결과는 실제 출력에서 필요한 부분만 옮겼고, 줄인 곳은 …로 표시했어요.

### 설치 전에 의존성부터 열어 보기

README의 설치는 `npx -y @agentmemory/agentmemory@latest` 한 줄이에요. npx는 설치 스크립트를 그대로 돌리니까, 먼저 작업 폴더 안에 스크립트를 끈 채로 같은 버전을 받아 어떤 패키지가 설치 때 무엇을 실행하는지 봤어요. 190개 패키지를 12초에 받았고 `node_modules`가 975MB였어요.

```
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34
npm query ':attr(scripts, [postinstall])'
du -sh node_modules/*
```

*실행 결과*

```
added 190 packages in 12s
…
onnxruntime-node@1.30.0 {"postinstall":"node ./script/install", …}
protobufjs@7.6.6 {"postinstall":"node scripts/postinstall"}
…
975M	node_modules
384M	node_modules/@anthropic-ai/claude-agent-sdk-darwin-arm64
287M	node_modules/onnxruntime-node
140M	node_modules/onnxruntime-web
```

agentmemory 자체에는 설치 스크립트가 없어요. 설치 때 도는 건 두 개였어요. onnxruntime-node는 플랫폼별로 추가 바이너리를 받는데, 목록을 보니 받을 게 있는 건 리눅스 x64(CUDA)뿐이고 맥 arm64는 비어 있었어요. protobufjs는 버전 경고만 찍어요. 그래서 npx로 진행했어요.

크기의 40%는 Claude Agent SDK의 맥용 패키지(384MB)예요. 안에 든 건 `claude`라는 실행 파일 하나예요. README에 따르면 `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켰을 때 Claude 구독으로 요약을 돌리는 대체 경로에 쓰이고, 기본은 꺼져 있어요. 이번에는 켜지 않았어요. onnxruntime 두 개는 로컬 임베딩용 선택 의존성이에요.

### 가짜 HOME과 포트를 고정한 실행 래퍼

agentmemory는 설정(`~/.agentmemory/.env`), 서버 비밀값(`~/.agentmemory/secret`), 엔진 바이너리(`~/.agentmemory/bin`)를 홈에 쓰고, 맥에서는 데이터를 `~/Library/Application Support/agentmemory`에 둬요. 이걸 모두 작업 폴더로 돌리려고 아래 래퍼로 실행했어요. 사설 루트 인증서 변수(`NODE_EXTRA_CA_CERTS`)는 npm이 쓰도록 넘겼어요.

```
# scripts/am.sh (경로는 줄여 적었어요)
W=~/Desktop/Dev/OSS/work/agentmemory
exec env -i HOME="$W/home" PATH="<node bin>:/usr/bin:/bin:/usr/sbin:/sbin" \
  NODE_EXTRA_CA_CERTS="<사설 루트 인증서 경로>" \
  III_TELEMETRY_ENABLED=false DO_NOT_TRACK=1 \
  III_REST_PORT=5670 III_ENGINE_PORT=5671 III_VIEWER_PORT=5672 AGENTMEMORY_METRICS_PORT=5673 \
  AGENTMEMORY_URL=http://localhost:5670 AGENTMEMORY_DATA_DIR="$W/data" \
  AGENTMEMORY_WORKER_BIN_DIR="$W/workers" \
  npx -y @agentmemory/agentmemory@0.9.34 "$@"
```

포트는 하나씩 다 줬어요. `--port 5670`만 주면 뷰어는 5672로 따라오지만, 엔진은 5670+46023=51693, 메트릭은 5670+6353=12023으로 계산돼서 배정받은 범위를 벗어나거든요. 마지막 줄 `AGENTMEMORY_WORKER_BIN_DIR`는 바로 다음 단계에서 막힌 뒤에 넣은 거예요.

터미널이 아닌 곳에서 실행하면 첫 실행 마법사(붙일 에이전트 고르기, LLM 제공자 고르기)와 전역 설치 제안을 건너뛰고, 에이전트 없음·제공자 없음으로 시작해요. 소스에서 확인했고, 만들어진 `preferences.json`에도 `"lastAgents": []`, `"lastProvider": null`로 남았어요.

### 첫 기동: 엔진은 받았는데 워커 레지스트리에서 막혔어요

```
./scripts/am.sh --verbose
```

*실행 결과*

```
●  Non-interactive environment detected — auto-installing iii-engine.
◇  Installing iii-engine v0.25.1 (pinned) ✓
◇  Compose daemon started (pid 88799)
…
│  ✓ Engine Ready · iii 0.25.1 (2.1s)
│  → Downloads Checking (0ms)
│  ✗ Downloads Failed (2.0s)
│  error[REGISTRY_UNREACHABLE]: container 'state': cannot reach the registry
│  at https://api.workers.iii.dev: error sending request for url
│  (https://api.workers.iii.dev/resolve)
…
■  Worker registry unavailable while resolving state/http; retry later or set AGENTMEMORY_WORKER_BIN_DIR.
```

엔진 설치는 잘 됐어요. CLI가 GitHub 릴리스에서 iii 엔진 tar.gz를 curl로 받고, 코드에 고정해 둔 SHA-256과 맞춘 뒤 가짜 HOME의 `.agentmemory/bin/iii`(27MB)에 풀었어요. 소스에 원격 설치 스크립트(`install.iii.dev`) 주소도 있는데, 수동 설치 안내 문구에만 나오고 실행되지는 않아요.

막힌 건 그다음이에요. 엔진은 state·http 워커를 iii의 워커 레지스트리(`api.workers.iii.dev`)에서 받아 와요. 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크(TLS 검사 프록시)에서 돌렸더니, Rust로 만든 엔진이 그 인증서를 믿지 않았어요. curl로는 같은 주소에 잘 붙었고, openssl로 본 인증서 발급자는 그 사설 루트 인증서였어요. Node는 `NODE_EXTRA_CA_CERTS`로 풀리지만 엔진은 해당이 없고, CLI가 엔진 데몬을 띄울 때 환경변수를 HOME, PATH 등 몇 개만 남기고 지워요. 엔진 바이너리 안에 `SSL_CERT_FILE` 문자열이 있어서 이 변수를 넣고 엔진을 실행하는 래퍼도 만들어 봤는데 같은 오류가 났어요.

오류 메시지가 알려 준 대로 `AGENTMEMORY_WORKER_BIN_DIR`를 썼어요. 레지스트리의 `/resolve` API를 curl로 불러 맥 arm64용 바이너리 주소와 SHA-256을 받고, 내려받아 해시를 맞춘 다음 작업 폴더에 풀었어요. 엔진이 받았을 것과 같은 파일을 전송 경로만 바꿔 받은 셈이에요.

```
curl -sS -X POST https://api.workers.iii.dev/resolve -H 'content-type: application/json' \
  -d '{"worker":"state","version":"0.22.22"}'     # http는 0.22.8, 버전은 CLI 소스에 고정돼 있어요
curl -sSL -o dl/state.bin https://api.workers.iii.dev/download/state/0.22.22/aarch64-apple-darwin
echo "284a31ea…  dl/state.bin" | shasum -a 256 -c -
tar -xzf dl/state.bin -C workers
```

*실행 결과*

```
state 200 4430660B https://cdn.iii.cloud/workers/state/0.22.22/state-aarch64-apple-darwin.tar.gz
state.bin: OK
http 200 4319296B https://cdn.iii.cloud/workers/http/0.22.8/http-aarch64-apple-darwin.tar.gz
http.bin: OK
```

이 변수를 넣고 다시 띄우니 4초 만에 `/agentmemory/livez`가 응답했어요. 실행한 CLI는 바로 끝나고 엔진과 워커는 뒤에서 계속 돌아요. 열린 포트를 보니 모두 127.0.0.1이었어요. 메트릭 포트 5673은 열리지 않았어요.

*실행 결과*

```
◇  agentmemory v0.9.34 ───────────────╮
│  REST API     http://localhost:5670  │
│  Viewer       http://localhost:5672  │
│  Engine       ws://localhost:5671    │
…
$ lsof -nP -iTCP -sTCP:LISTEN (해당 프로세스만)
iii     97667  TCP 127.0.0.1:5671 (LISTEN)
http    97831  TCP 127.0.0.1:5670 (LISTEN)
node    97885  TCP 127.0.0.1:5672 (LISTEN)
```

### demo 명령으로 저장과 검색 확인하기

README가 권하는 첫 확인이에요. 샘플 세션 3개(JWT 인증, N+1 쿼리 수정, 요청 제한)를 넣고 검색 세 번을 돌려요. 1초 안에 끝났어요.

```
./scripts/am.sh demo
```

*실행 결과*

```
◇  Seeded 6 observations across 3 sessions
◇  Demo observations are searchable (0.0 s)
…
│  Search results:
│    "jwt auth middleware"
│      → 3 hit(s), top: Write
│    "database performance optimization"
│      → 0 hit(s), top: (no results)
│    "rate limiting"
│      → 1 hit(s), top: Write
│  Note: "database performance optimization" found nothing —
│  set EMBEDDING_PROVIDER=local for on-device semantic recall, …
```

키워드가 겹치는 두 질의는 찾았고, 뜻으로만 이어지는 "database performance optimization"은 0건이에요. README가 미리 "키 없는 설치에서는 0건일 수 있다"고 적어 둔 그대로예요. 데모 결과가 실패를 성공처럼 꾸미지 않고 벡터를 켜라고 안내하는 점은 좋았어요.

### Claude Code 훅 이벤트를 합성 세션으로 흉내 내기

실제 에이전트를 붙이지 않고 훅이 무엇을 보내는지 보려고, Claude Code가 훅을 부를 때처럼 이벤트 JSON을 플러그인의 훅 스크립트(`plugin/scripts/*.mjs`) stdin에 넣었어요. 세션은 셋을 만들었어요. 주문 목록 화면 이관, 배포 뒤 로그인 풀림, 목록 그리드 스크롤 성능이에요. 두 번째 세션 프롬프트에는 `<private>` 태그를, 도구 출력에는 가짜 Bearer 토큰과 가짜 API 키를 넣었어요. 세션 종료 훅은 `transcript_path`로 대화 기록 파일을 읽는데, 이 값은 아예 넣지 않았어요.

```
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>
```

*실행 결과*

```
# session 2: 로그인 세션 끊김
SessionStart            exit=0 60ms
UserPromptSubmit        exit=0 66ms
PreToolUse       Grep   exit=0 22ms
PostToolUse      Grep   exit=0 63ms
PreToolUse       Edit   exit=0 22ms
PostToolUse      Edit   exit=0 61ms
PostToolUse      Bash   exit=0 61ms
Stop                    exit=0 81ms
SessionEnd              exit=0 32ms
```

훅 하나가 22~81ms 걸렸고 모두 exit 0이었어요. 저장된 관찰을 REST로 꺼내 보면 가리기가 저장 전에 일어난 걸 알 수 있어요.

```
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
```

*실행 결과*

```
prompt_submit  "narrative": "배포 후에 로그인이 자꾸 풀린대. 원인 찾아줘. [REDACTED]"
…
Bash           "narrative": "{\"command\":\"curl -I https://api.example.test/login\"} | HTTP/2 200\n
               set-cookie: sid=abc; SameSite=None; Secure\nAuthorization: [REDACTED_SECRET]\n
               ANTHROPIC_[REDACTED_SECRET]"
…
"concepts": [], "facts": [], "confidence": 0.3
```

*[그림] 세션 탭에서 본 같은 관찰이에요. DIRECTORY 칸의 절대 경로는 사용자 이름이 있어서 캡처할 때 회색 상자로 가렸어요.*

`<private>` 안은 `[REDACTED]`로, Bearer 토큰과 `sk-ant-`로 시작하는 키는 `[REDACTED_SECRET]`로 바뀌었어요. 패턴으로 찾는 방식이라 `sid=abc`처럼 짧은 값은 그대로 남아요. 키 없는 모드라 `concepts`와 `facts`는 비어 있어요. 프로젝트 이름은 git 저장소가 아니어서 폴더 이름(`sample-fe-app`)이 됐고, 작업 폴더의 절대 경로도 세션마다 저장돼요.

### BM25로 찾기: 한국어는 단어 앞부분만 맞아도 걸려요

검색 API는 둘이에요. `/agentmemory/search`(MCP의 `memory_recall`)는 본문까지 돌려주고, `/agentmemory/smart-search`(MCP의 `memory_smart_search`)는 제목과 ID만 돌려준 뒤 필요한 것만 `expandIds`로 다시 받는 방식이에요. 같은 질의를 둘에 돌렸고, 건수와 순위는 모든 질의에서 같았어요. 한 번에 1~39ms였어요.

```
python3 -I scripts/search_compare.py <secret 파일> "날짜 표기" "날짜 표기가" "로그인" …
```

| 질의 | 결과 | 1위로 나온 관찰 |
| --- | --- | --- |
| 날짜 표기 | 2건 | 세션 1 프롬프트("as-is와 날짜 표기가 같아야 해") |
| 날짜 표기가 | 2건 | 같음 |
| 로그인 | 1건 | 세션 2 프롬프트("로그인이 자꾸 풀린대") |
| 로그인이 자꾸 풀리는 문제 | 1건 | 같음 |
| 로그아웃 반복 | 0건 |  |
| logout loop | 1건 | 세션 2 Edit 출력("Fixes the logout loop after deploy") |
| 스크롤 끊김 | 2건 | 세션 3 답변("스크롤이 부드러워졌어요"), 프롬프트 |
| 가상화 / virtualization | 1건 / 1건 | 세션 3 답변 / 세션 3 Edit 출력 |
| database performance optimization | 1건 | 세션 3 Bash(`npm run perf:grid`) |

"로그인"이 "로그인이"를, "스크롤"이 "스크롤이"를 찾은 이유는 소스에 있어요. 한글은 띄어쓰기 단위로 토큰을 만들고, 질의어로 시작하는 색인 단어에도 점수를 절반쯤 줘요. 질의어 중 하나만 맞아도 결과에 들어가요. 그래서 조사가 붙은 한국어도 꽤 찾지만, 같은 뜻을 다른 단어로 물은 "로그아웃 반복"은 0건이었어요. 영어 "logout loop"는 도구 출력에 그 단어가 있어서 찾았고요. "database performance optimization"이 이번에는 1건 나온 건 동의어 목록에 `perf`와 `performance`가 묶여 있어서예요. 데모 프로젝트 안에는 이 단어가 없어서 데모에서는 0건이었어요.

점수는 1.00, 0.98, 0.97처럼 나오는데 순위를 바꾼 값(RRF)이라 크기로 관련도를 비교하기는 어려워요. smart-search 응답은 이렇게 짧아요.

*실행 결과*

```
{"lessons":[],"mode":"compact","results":[{"layer":"observation","obsId":"obs_mx4k2bn1_57bce9581a04",
"score":1,"sessionId":"synthetic-s2-login-cookie","timestamp":"…","title":"stop","type":"other"}, …]}
```

### 오래 남길 기억 저장하기

관찰은 세션의 기록이고, 기억은 에이전트가 "이건 남겨 두자"고 저장하는 규칙이나 결정이에요. MCP의 `memory_save`와 같은 REST 경로로 이관 규칙 두 개를 저장했어요. 두 번째는 일부러 첫 번째와 비슷하게 썼어요.

```
scripts/api.sh POST /agentmemory/remember '{"content":"주문 목록처럼 이관하는 목록 화면은 as-is와 같은
  yyyy.MM.dd 날짜 표기를 쓴다. …","type":"pattern","concepts":["date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx"],"project":"sample-fe-app"}'
```

*실행 결과*

```
{"memory":{"concepts":["date-format","legacy-migration"], … ,"id":"mem_mx4k3ibv_920604203ad0",
"isLatest":true,"origin":{"capturedAt":"…","channel":"agent"},"project":"sample-fe-app", …
"strength":7,"supersedes":[], … ,"version":1},"success":true}
```

다시 "날짜 표기"로 찾으니 저장한 기억 두 개가 세션 프롬프트와 함께 1위와 3위로 올라왔어요. README는 비슷한 내용을 저장하면 `similarTo` 힌트를 준다고 했는데, 키 없는 모드의 이번 두 번째 저장 응답에는 없었어요.

*[그림] 기억 탭의 상세 패널이에요. 개념·파일·버전·출처와 함께 MCP 호출과 curl 명령을 복사하는 버튼이 있어요.*

### 지식 그래프: 키 없이는 파일 노드만 생겨요

세션이 끝날 때마다 서버 로그에 "Summarize skipped — no LLM provider configured"와 "Graph extraction complete {"nodes":2,"edges":0, …,"llm":false}"가 찍혔어요. 그런데 그래프 통계를 부르니 비어 있었어요. 새로 만든 저장소인데도 그래프 인덱스가 "마이그레이션 필요" 상태였거든요. CLI가 알려 준 명령을 돌리니 풀렸어요.

```
./scripts/am.sh graph-index status
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh GET /agentmemory/graph/stats
```

*실행 결과*

```
Graph index: needs-migration
…
Graph index: ready
Job: eb65e1b2-…, processed 8 of 8
{"available":true,"coverage":"complete","edgesByType":{},"fromIndex":true,"nodesByType":{"file":8},
"totalEdges":0,"totalNodes":8, …}
```

노드 8개는 모두 파일이고 관계는 0개예요. LLM 없이 도는 추출은 관찰 하나 안에 같이 나온 파일과 개념끼리만 이어요. 키 없는 모드에서는 개념이 비어 있고 훅 관찰 하나에는 파일이 하나뿐이라 이을 게 없어요.

LLM이 개념을 채웠을 때 어떤 모양이 되는지 보려고, 같은 관찰 ID 셋에 개념을 손으로 채워 그래프 추출 API에 넣었어요. 이 개념들은 제가 쓴 값이고 LLM이 뽑은 게 아니에요.

```
scripts/api.sh POST /agentmemory/graph/extract '{"observations":[{"id":"obs_mx4k2b6k_…",
  "concepts":["AG Grid","date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx","src/legacy/orderList.jsp"], …}, …]}'
```

*실행 결과*

```
{"edgesAdded":17,"nodesAdded":10,"success":true}
{"available":true,"coverage":"complete","edgesByType":{"related_to":17},"fromIndex":true,
"nodesByType":{"concept":6,"file":9},"totalEdges":17,"totalNodes":15, …}
```

*[그림] 그래프 탭. 개념(육각형)은 손으로 넣은 값이고, 아래 "NO RELATIONS YET"의 파일 다섯 개는 데모 세션에서 키 없이 생긴 노드예요.*

"AG Grid"에서 한 단계를 펼치면 `OrderList.tsx`, `orderList.jsp`, `date-format`, `row virtualization`이 따라 나와요. 이관 화면과 성능 수정이 같은 그리드로 엮이는 모습이에요. 그래프가 생긴 뒤에는 "AG Grid" 검색 점수가 1.02처럼 1을 넘었어요. 그래프 매칭 점수가 더해진 것으로 보여요.

### 세션 리플레이

저장된 세션은 시간 순서대로 다시 볼 수 있어요. API로 받으면 이벤트 목록이고, 뷰어의 Replay 탭에서는 재생·일시정지·배속과 화살표 키로 한 단계씩 넘겨요.

```
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"
```

*실행 결과*

```
5 events
  0   prompt       주문 목록 화면(orderList.jsp)을 React로 옮겨줘. as-is와 날짜 표기가 같아야 해.
  91  tool_result  Read
  179 tool_result  Write
  244 tool_result  Bash
  310 response     주문 목록 화면을 옮겼어요. 날짜는 as-is처럼 yyyy.MM.dd로 맞췄고, 그리드는 AG Grid로 바꿨어요.
```

*[그림] Replay 탭에서 세션 1의 세 번째 이벤트(Write 결과)로 넘긴 화면이에요.*

README에는 `import-jsonl`로 `~/.claude/projects`의 지난 Claude Code 대화 기록을 가져와 리플레이하는 기능도 있어요. 제 실제 기록을 읽게 되므로 실행하지 않았어요.

### MCP 서버의 도구 목록

stdio로 붙는 MCP 서버(`agentmemory mcp`)를 띄워 initialize, tools/list, `memory_recall` 호출까지 해 봤어요. 실행 중인 서버에 붙으면 전체 도구를, 서버가 없으면 7개짜리 로컬 대체 도구를 보여 준다고 README에 있어요.

```
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret 파일>
```

*실행 결과*

```
(stdio, 0.4s)
server: agentmemory 0.9.34 | protocol 2025-06-18
tools (48):
  memory_recall, memory_compress_file, memory_save, memory_file_history
  memory_patterns, memory_sessions, memory_smart_search, memory_vision_search
  memory_timeline, memory_profile, memory_export, memory_relations
  memory_commit_lookup, memory_commits, memory_claude_bridge_sync, memory_graph_query
  …
  memory_facet_query, memory_verify, memory_lesson_save, memory_lesson_recall
  memory_lesson_delete, memory_obsidian_export, memory_reflect, memory_insight_list
memory_recall(SameSite) -> {   "excluded_by_budget": 0, … "matched_count": 2, …
```

README가 말하는 54개 중 슬롯 도구 6개는 `AGENTMEMORY_SLOTS=true`일 때만 보여서 48개가 나왔어요. HTTP 경로도 같은 48개였고, 토큰 없이 부르면 `401 Unauthorized`였어요. 도구가 많으니 에이전트 컨텍스트가 걱정되면 `AGENTMEMORY_TOOLS=core`로 핵심 9개만 내놓을 수 있다고 README에 있어요.

### Claude Code에는 이렇게 붙어요 (설치하지 않고 읽기만)

권장 경로는 Claude Code 플러그인이에요. 서버를 따로 띄우고 플러그인을 설치하면 훅 12개, 스킬 17개, MCP 서버가 한꺼번에 등록돼요. 플러그인을 쓰지 않으면 `connect` 명령이 `~/.claude.json`에 MCP를, `~/.claude/settings.json`에 훅을 절대 경로로 합쳐 넣어요. 둘 다 전역 설정을 바꾸므로 실행하지 않았어요.

```
# 이번에는 실행하지 않았어요
npx -y @agentmemory/agentmemory                    # 서버(별도 터미널)
/plugin marketplace add rohitg00/agentmemory       # Claude Code 안에서
/plugin install agentmemory
agentmemory connect claude-code --with-hooks       # 플러그인 없이 붙일 때
```

플러그인이 등록하는 훅을 `plugin/hooks/hooks.json`에서 읽어 정리하면 이래요.

*실행 결과*

```
SessionStart        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-start.mjs
UserPromptSubmit    matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/prompt-submit.mjs
PreToolUse          matcher=Edit|Write|Read|Glob|Grep  node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-tool-use.mjs
PostToolUse         matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-use.mjs
PostToolUseFailure  matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-failure.mjs
PreCompact          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-compact.mjs
SubagentStart       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-start.mjs
SubagentStop        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-stop.mjs
Notification        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/notification.mjs
TaskCompleted       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/task-completed.mjs
Stop                matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/stop.mjs
SessionEnd          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-end.mjs  timeout=10

# plugin/.mcp.json
"agentmemory": { "command": "node", "args": ["${CLAUDE_PLUGIN_ROOT}/scripts/plugin-bridge.mjs"],
  "env": { "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_URL": "${user_config.agentmemory_url}",
           "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_SECRET": "${user_config.agentmemory_secret}" } }
```

도구 호출은 PostToolUse가 기록하고(agentmemory 자신의 `memory_*` 도구 등 몇 가지는 기본으로 뺌), PreToolUse는 파일을 다루는 도구에만 걸려요. 플러그인 설정에는 서버 주소와 비밀값 두 칸이 있어요. 비워 두면 환경변수 `AGENTMEMORY_URL`, 그것도 없으면 `http://localhost:3111`로 보내고, 비밀값은 로컬 서버의 것을 루프백 주소로만 보낸다고 README에 적혀 있어요. 훅이 대화에 지난 기억을 넣어 주는 기능(SessionStart의 `additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜져요. 기본은 기록만 해요.

### 서버가 꺼져 있을 때 훅은 어떻게 되나

서버를 끈 상태에서 PostToolUse 훅에 합성 이벤트 하나를 넣어 봤어요. 94ms 만에 exit 0으로 끝났어요. 에이전트를 붙잡지 않는다는 뜻이에요. 대신 이벤트를 로컬 spool 파일에 쌓아 둬요.

*실행 결과*

```
$ (서버를 끈 상태) PostToolUse 훅에 합성 이벤트 하나
exit=0 94ms

$ ./scripts/am.sh capture
Local spool: 0 waiting, 0 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/data/capture-spool/local-5670.jsonl
…
$ (데이터 폴더 지정 없이, 훅과 같은 기본 위치를 보게) agentmemory capture
Local spool: 1 waiting, 556 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/home/Library/Application Support/agentmemory/capture-spool/local-5670.jsonl
…
$ (서버 재시작 뒤) agentmemory capture --drain
Drain skipped: nothing to send
Local spool: 0 waiting, 0 bytes
  totals: 1 spooled, 1 delivered, 0 duplicates, 0 dropped, 0 expired
s4 observations: 1 ['{"file_path":"src/pages/OrderList.tsx"} | Moved the search button back to the ri']
```

처음엔 spool이 0건으로 보였어요. 훅은 데이터 폴더 설정을 모르고 기본 위치(`~/Library/Application Support/agentmemory`)에 썼는데, 제 래퍼는 서버 데이터를 작업 폴더로 옮겨 놓았거든요. 데이터 폴더를 옮겨 쓴다면 에이전트 쪽 환경에도 같은 값을 줘야 해요. 서버를 다시 켜고 drain을 돌리니 첫 줄은 "nothing to send"였지만 통계는 1건 전달로 바뀌었고, 그 관찰이 세션에 들어가 있었어요. 재시작은 3초 걸렸고, 세션 7개·관찰 21개·기억 2개·그래프 15개 노드가 그대로 남아 있었어요.

### 무엇이 밖으로 나갔나

작업 폴더 경로를 가진 프로세스와 엔진의 자식 프로세스(Node 워커 포함)의 바깥 TCP 연결을 0.3초마다 기록했어요. 표본이라 아주 짧은 연결은 놓칠 수 있어요.

| 언제 | 프로세스 | 목적지 | 무엇 |
| --- | --- | --- | --- |
| npx를 실행할 때마다 | node(npx) | registry.npmjs.org | 패키지 정보와 tarball |
| 첫 기동 | curl | github.com, release-assets.githubusercontent.com | iii 엔진 v0.25.1 tar.gz(SHA-256 고정) |
| 기동할 때(기본 설정) | iii | api.workers.iii.dev | state·http 워커 받기. 이번엔 TLS에서 실패했고, 실제 파일은 cdn.iii.cloud에서 와요 |
| 서버가 도는 동안 | iii, state, http, Node 워커 | 없음 | 저장·검색·그래프·MCP·리플레이 내내 0건 |

세션 내용은 밖으로 나가지 않았어요. 워커 로그에도 "no session content leaves this machine for an LLM"이 찍혀요. 밖으로 나갈 수 있는 길은 모두 설정으로 켜는 것들이에요. LLM 제공자(`AGENTMEMORY_LLM_PROVIDER`와 키), 원격 임베딩(`EMBEDDING_PROVIDER`), 로컬 임베딩의 첫 모델 다운로드, Agent SDK 대체 경로예요. 뷰어 HTML(531KB)은 외부 파일을 불러오지 않아요. iii 엔진에는 "백그라운드 업데이트·보안 권고 확인을 끈다"는 `--no-update-check` 옵션이 있는데 agentmemory는 이 옵션을 주지 않아요. 다만 서버가 돈 9분 남짓 동안 엔진의 바깥 연결은 없었어요.

### qmd와는 어디가 다른가

둘 다 내 맥에서 도는 검색이고 MCP로 에이전트에 붙어요. 하지만 넣는 것과 쓰는 때가 달라요. qmd 쪽은 지난 글의 결과만 옮겼어요.

|  | qmd | agentmemory |
| --- | --- | --- |
| 무엇을 넣나 | 내가 가진 마크다운 폴더(회의록, 문서, README) | 에이전트 훅이 보내는 세션 기록, 에이전트가 저장한 기억 |
| 언제 쌓이나 | 컬렉션을 등록하고 색인할 때 | 에이전트가 일하는 동안 자동으로 |
| 검색 | BM25·벡터·하이브리드, 로컬 모델 3개(약 2.1GB) | 키 없이 BM25(+그래프), 벡터는 선택 |
| 실행 형태 | CLI, MCP stdio·HTTP | 상주 서버(엔진 + 워커 3개), REST, MCP, 뷰어 |
| MCP 도구 | 5개 | 48개 |
| 밖으로 나간 것 | 처음 한 번 모델 다운로드(HuggingFace) | npm, GitHub(엔진), iii 워커 레지스트리 |

이미 글로 남긴 지식, 예를 들어 화면 명세나 회의록은 qmd가 맞아요. 문서로 남지 않은 작업의 흔적, 그리고 여러 에이전트가 같이 봐야 하는 결정은 agentmemory가 맞아요. qmd 글에서 "에이전트 작업 메모를 다시 색인해 기억 저장소로 쓴다"는 아이디어를 적었는데, agentmemory는 그 일을 훅으로 자동으로 해요. 그 대신 설치가 무겁고 서버를 계속 띄워 둬야 해요.

## 써 보니

### 좋았던 점

- 키 없이도 저장, 검색, 리플레이가 바로 됐어요. 검색은 한 번에 1~39ms였어요.
- 훅이 가벼워요. 한 번에 100ms 안쪽이고, 서버가 꺼져 있어도 에이전트를 붙잡지 않고 spool에 쌓았다가 나중에 보내요.
- 저장하기 전에 `<private>` 블록, Bearer 토큰, API 키 모양의 값을 가려요.
- 모든 포트가 127.0.0.1에만 열리고, REST와 MCP는 토큰이 없으면 401이에요.
- 뷰어가 자세해요. 세션별 관찰, 기억의 출처와 버전, MCP 호출·curl 복사, 리플레이까지 한 화면에서 봐요.

### 아쉬웠던 점

- 설치가 무거워요. 의존성 975MB에 Claude Agent SDK 실행 파일(384MB)이 들어 있고, 엔진과 워커를 GitHub와 iii 레지스트리에서 따로 받아요. TLS 검사 프록시가 있는 네트워크에서는 워커 레지스트리에 붙지 못해 직접 받아 넣어야 했어요.
- 키 없는 모드의 지식 그래프는 파일 노드만 생기고 관계가 없어요. 새 저장소인데도 그래프 인덱스 마이그레이션을 직접 돌려야 통계가 보였어요.
- 한국어는 같은 단어가 있어야 찾아요. "로그아웃 반복"처럼 바꿔 말하면 0건이에요. 벡터를 켜면 나아질지는 확인하지 못했어요.
- 점수가 순위로 매긴 값이라 몇 점부터 믿을지 정하기 어려워요.
- 데이터 폴더를 옮기면 훅이 쓰는 spool 위치와 어긋나요.

> **주의: 주의: 같은 맥 안에서는 뷰어 포트로 기억 전체를 읽을 수 있어요**
>
> REST는 토큰이 필요하지만, 뷰어 서버(5672)는 루프백에 열려 있을 때 토큰 없이 받은 요청에 서버 비밀값을 붙여 REST로 넘겨요. 같은 맥의 프로세스라면 `curl http://localhost:5672/agentmemory/sessions`로 세션 전체가 나왔어요. 다른 Host 헤더는 403(forbidden host), 다른 출처에서 온 POST는 403(origin not allowed)으로 막혔어요. 저장된 기록에는 작업 폴더 절대 경로와 프롬프트, 도구 출력이 들어가고, 비밀값 가리기는 패턴 방식이라 짧은 값은 남아요. 응답의 `Access-Control-Allow-Origin`은 포트를 바꿨는데도 `http://localhost:3111`로 나왔어요. 그리고 `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜면 Claude 구독으로 요약 세션을 띄우는 경로가 열리니, 켜기 전에 README를 확인하세요.

## 어디에 써먹을 수 있을까

### 현대화 규칙을 세션과 에이전트 사이에 이어 가기

합성 세션으로 해 봤어요. "날짜 표기"로 찾으면 이관 규칙을 저장한 기억과 그 규칙이 나온 세션 프롬프트가 같이 나왔어요. 여기서부터는 아이디어예요. Claude Code와 Codex를 같은 서버에 붙여 두면, 한쪽 세션에서 정한 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 다른 쪽 에이전트가 `memory_recall`로 꺼내 쓸 수 있어요. 규칙은 `memory_save`로 명시적으로 저장해 두는 편이 찾기 쉬웠어요.

### 장애·버그 수정 이력 찾기

합성 세션으로 해 봤어요. `SameSite`나 "logout loop"처럼 수정할 때 나온 단어로 찾으면 그때 고친 파일과 명령 출력이 바로 나왔어요. 아이디어로는 에러 메시지, 설정 키, 화면 ID처럼 정확한 문자열로 지난 수정을 찾는 용도가 잘 맞아요. 키 없는 BM25가 가장 잘하는 일이에요.

### 에이전트 작업을 리플레이로 검토하기

리플레이 화면은 해 봤어요. 아이디어로는 to-be 화면 작업을 리뷰할 때, 에이전트가 어떤 파일을 읽고 무엇을 바꾸고 어떤 테스트를 돌렸는지 순서대로 다시 보는 데 쓸 수 있어요. diff만 볼 때보다 왜 그렇게 바꿨는지 따라가기 쉬워요.

### qmd와 나눠 쓰기

아이디어예요. 화면 명세와 회의록은 qmd 컬렉션으로, 에이전트 세션 기록은 agentmemory로 두고 둘 다 MCP로 붙이면 에이전트가 "문서에는 뭐라고 되어 있고 지난번에 실제로 어떻게 했는지"를 같이 볼 수 있어요.

## 마치며

agentmemory는 "지난번에 에이전트랑 이거 정했는데" 싶은 것을 다시 꺼내는 데 잘 맞는 도구였어요. 키 없이도 훅 기록, 키워드 검색, 리플레이, MCP가 다 됐고, 세션 내용은 맥 밖으로 나가지 않았어요. 다만 그래프나 요약처럼 "기억을 정리하는" 기능은 LLM을 붙여야 제대로 돌아가요. 설치가 무겁고 엔진·워커를 따로 받아야 하니 TLS 검사 프록시가 있는 네트워크에서는 그 부분을 먼저 확인하세요.

에이전트와 일하는 시간이 길고 같은 설명을 반복하고 있다면 한번 써 볼 만해요. 데모로 저장과 검색부터 확인하고, 플러그인은 그다음에 붙이면 돼요.

```
npx -y @agentmemory/agentmemory            # 서버 시작. 첫 실행 때 iii 엔진과 워커를 받아요
npx -y @agentmemory/agentmemory demo       # 샘플 세션 3개로 저장·검색 확인
# 뷰어: http://localhost:3113
# TLS 검사 프록시 때문에 워커 레지스트리에 못 붙으면: AGENTMEMORY_WORKER_BIN_DIR=<state·http 바이너리 폴더>
# Claude Code에 붙일 때: /plugin marketplace add rohitg00/agentmemory → /plugin install agentmemory
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, 캡처용 uv + Playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | 의존성 확인용 설치 12초(190 packages, 975MB). npx는 같은 캐시를 써서 `--help`가 4.4초. 첫 기동은 엔진 설치까지 됐지만 워커 레지스트리에서 실패. 워커를 직접 받은 뒤 기동 4초, 재시작 3초, 종료 1.4초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 30,706 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agentmemory` (78MB, da093fa) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/agentmemory` 전체 1.4GB. 가짜 HOME의 npm 캐시 1.4GB(npx 설치본 975MB 포함), 엔진 `home/.agentmemory/bin/iii` 27MB, 워커 `workers/` 31MB(tar.gz 포함), 서버 데이터 `data/` 2.8MB(`state_store.db` 580KB), 훅 spool `home/Library/Application Support/agentmemory/capture-spool` |
| 폴더 밖에 남은 것 | `~/.cache/uv`와 `~/Library/Caches/ms-playwright`(캡처용). npm 캐시와 agentmemory 설정·비밀값·엔진·데이터는 모두 가짜 HOME과 작업 폴더 안이에요. `~/.agentmemory`, `~/Library/Application Support/agentmemory`는 생기지 않았고 `~/.claude`는 건드리지 않았어요 |
| 떠 있는 프로세스 | 없음. `agentmemory stop`으로 엔진·워커를 끄고 `lsof -iTCP:5670-5679`가 비었음을 확인. 연결 기록 스크립트도 PID로 종료 |

```
# 0. 클론과 메타데이터
git clone --depth 1 https://github.com/rohitg00/agentmemory.git ~/Desktop/Dev/OSS/repos/agentmemory   # da093fa
gh api repos/rohitg00/agentmemory                     # ★ 30706, Apache-2.0
npm view @agentmemory/agentmemory dist-tags scripts   # latest 0.9.34, install 스크립트 없음

# 1. 의존성 확인 (작업 폴더 inspect/, 확인 뒤 지움)
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34   # 12초, 190 packages
npm query ':attr(scripts, [postinstall])'             # onnxruntime-node, protobufjs

# 2. 실행 (모두 scripts/am.sh: env -i, 가짜 HOME, 데이터·포트 고정)
./scripts/am.sh --help
./scripts/am.sh --verbose                             # 엔진 설치 OK, REGISTRY_UNREACHABLE
curl -X POST https://api.workers.iii.dev/resolve …    # state 0.22.22, http 0.22.8 URL과 SHA-256
curl -L -o dl/state.bin …; shasum -a 256 -c; tar -xzf …   # http도 같게
./scripts/am.sh --verbose                             # AGENTMEMORY_WORKER_BIN_DIR, 4초 만에 livez
./scripts/am.sh status
./scripts/am.sh demo

# 3. 합성 세션과 검색
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>   # 세션 3개, 훅 27번
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
python3 -I scripts/search_compare.py <secret> "날짜 표기" "날짜 표기가" "로그인" "로그인이 자꾸 풀리는 문제" \
  "로그아웃 반복" "logout loop" "스크롤 끊김" "스크롤이" "가상화" "virtualization" "database performance optimization"
scripts/api.sh POST /agentmemory/remember '{…}'       # 기억 2개
python3 -I scripts/search_compare.py <secret> "날짜 표기" "yyyy.MM.dd"

# 4. 그래프·리플레이
scripts/api.sh GET /agentmemory/graph/stats           # available:false (needs-migration)
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh POST /agentmemory/graph/extract '{…}'  # 개념을 손으로 채운 관찰 3개
scripts/api.sh POST /agentmemory/graph/query '{"startNodeId":"<AG Grid>","maxDepth":1}'
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"

# 5. MCP와 접근 확인
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret>
curl -i -X POST http://localhost:5670/agentmemory/mcp …      # 401
curl http://localhost:5672/agentmemory/sessions              # 200 (토큰 없이)
curl -H 'Host: evil.example:5672' http://127.0.0.1:5672/…    # 403 forbidden host
curl -X POST -H 'Origin: https://evil.example' …/remember    # 403 origin not allowed

# 6. 캡처 (headless, 라이트 테마, 사용자 경로는 가림)
uv run --quiet --with playwright==1.63.0 python -I scripts/shots.py shots

# 7. 서버를 끈 상태의 훅과 spool
./scripts/am.sh stop
echo '{…PostToolUse…}' | node plugin/scripts/post-tool-use.mjs   # exit 0, 94ms
./scripts/am.sh capture; ./scripts/am-nodatadir.sh capture
./scripts/am.sh; ./scripts/am-nodatadir.sh capture --drain       # 1 delivered
./scripts/am.sh status; ./scripts/am.sh stop
# 연결 기록: scripts/netwatch.sh (lsof 0.3초 표본) → logs/35-net-summary.txt
# 로그 원본: ~/Desktop/Dev/OSS/work/agentmemory/logs/*.txt
```
