---
name: agentmemory
description: 코딩 에이전트(Claude Code, Codex, Cursor 등)의 세션을 훅으로 기록해 로컬 서버에 모으고 BM25·그래프 검색, MCP 도구 48개, 웹 뷰어, 리플레이로 여러 에이전트가 같이 꺼내 쓰게 하는 메모리 서버. 설치·실행(가짜 HOME, 포트, TLS 검사 프록시 뒤 워커 레지스트리 우회), 키 없는 모드에서 되는 것과 안 되는 것, 훅 연결, 밖으로 나가는 연결을 볼 때 읽는다.
aliases: ["agentmemory", "AgentMemory", "@agentmemory/agentmemory", "@agentmemory/mcp", "rohitg00/agentmemory", "에이전트메모리", "에이전트 메모리 서버"]
metadata:
  type: mcp-server
  repo: rohitg00/agentmemory
  homepage: https://www.agent-memory.dev/docs
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, MCP, Claude Code, 로컬 검색]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-agentmemory, 2026-12-02-skills-over-mcp]
  goals: [context-cost, mcp-integration]
  use_when: "문서로 남지 않은 작업 흔적(고친 파일, 명령 출력, 정한 규칙)을 여러 에이전트가 다음 세션에서 정확한 문자열로 다시 찾게 할 때. 키 없는 모드로 `SameSite`·`logout loop`·「날짜 표기」 검색이 1~39ms에 관련 세션과 저장한 규칙을 찾았고 MCP 도구 48개가 stdio·HTTP로 동작했다(합성 세션, 1회)."
  avoid_when: "이미 글로 남긴 명세·회의록 검색(qmd), 에이전트가 남긴 세션 파일을 사후에 보기만 할 때(agentsview가 가볍다), 바꿔 말한 한국어 질의(「로그아웃 반복」 0건), 키 없이 지식 그래프를 기대할 때(엣지 0), 공용 맥·원격 접속 환경(뷰어 포트가 토큰 없이 세션 전체를 내줌)."
  install_risk: medium
  cost: "의존성 설치 12초(190개, 975MB, 작업 폴더 1.4GB), 첫 기동 때 엔진 27MB·워커를 받음, 기동 4초, 훅 22~81ms, 검색 1~39ms(1회)"
  evidence: one-run
---

## Current picture

- agentmemory는 코딩 에이전트의 훅이 보내는 프롬프트·도구 호출·답변을 로컬 서버에 관찰(observation)로 저장하고, BM25 인덱스와 지식 그래프로 찾게 하며, MCP·REST·웹 뷰어로 여러 에이전트와 사람이 같이 꺼내 쓰는 메모리 서버다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 써 본 버전은 npm 0.9.34(2026-11-28 배포), 클론 da093fa, Apple M5 Pro 48GB, Node 22.23.3. Apache-2.0, 스타 30,706. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 서버는 Rust 엔진 iii(v0.25.1)가 워커 셋(state 0.22.22, http 0.22.8, agentmemory Node 워커)을 띄우는 구조다. 포트는 모두 127.0.0.1에만 열렸다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드(LLM 제공자 없음)에서 저장, BM25 검색(1~39ms), 세션 리플레이, 비밀값 가리기, MCP 도구 48개가 동작했다. 세션 내용은 밖으로 나가지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드의 지식 그래프는 파일 노드만 생기고 관계(엣지)는 0개였다. 개념은 LLM이 뽑아야 채워진다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 한국어 BM25는 띄어쓰기 단위 토큰 + 앞부분 일치라 조사가 붙어도 찾지만("로그인" → "로그인이"), 바꿔 말한 질의("로그아웃 반복")는 0건이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크(TLS 검사 프록시)에서는 엔진이 워커 레지스트리 `api.workers.iii.dev`에 붙지 못해 `error[REGISTRY_UNREACHABLE]`로 멈췄다. 워커 바이너리를 curl로 받아 SHA-256을 맞추고 `AGENTMEMORY_WORKER_BIN_DIR`로 넘겨 해결했다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 설치가 무겁다: 의존성 190개 975MB, 그중 Claude Agent SDK 맥용 `claude` 실행 파일 패키지가 384MB. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 가장 중요한 주의점: REST·MCP는 토큰이 필요하지만 뷰어 포트(기본 3113)는 루프백 요청에 서버 비밀값을 붙여 넘겨서, 같은 맥의 프로세스는 토큰 없이 세션 전체를 읽는다. 저장 기록에는 작업 폴더 절대 경로·프롬프트·도구 출력이 들어간다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 세션 기억 방식(qmd 문서 검색, agentsview 세션 파일 색인, headroom `learn` 지침 파일)과의 비교는 [[agent-memory]]에 있다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어, 2026-12-02) 스킬 17개는 Skills over MCP로 서버가 보낼 수 있지만 훅 12개는 MCP로 오지 않아(Claude Code는 서버 스킬의 `hooks` 필드도 무시, 문서) 기록 기능에는 플러그인이 계속 필요하다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, TLS inspection proxy workaround, Hooks and capture, Search, Memories, Knowledge graph, Replay, MCP server, Attaching to Claude Code, Offline spool, Network egress, Observed results, Limits and gotchas, Security and privacy, Compared with qmd, Use cases, Related.

## Verdict

- (판정) 키 없는 모드로도 정확한 문자열로 지난 작업 찾기에 맞다: 합성 Claude Code 훅 세션 3개에서 `SameSite`·"logout loop"로 고친 파일과 명령 출력이, "날짜 표기"로 `memory_save`한 이관 규칙과 그 세션 프롬프트가 나왔고 검색은 1~39ms였다. 실제 에이전트에 붙이지는 않았다(1회). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (판정) 한계: 키 없는 모드의 지식 그래프는 파일 노드만 생기고 엣지가 0개였고, 한국어 BM25는 조사 붙은 꼴("로그인이")은 찾지만 바꿔 말한 질의("로그아웃 반복")는 0건이었다. 벡터 검색과 LLM 요약은 켜지 않아 판단 밖이다([[korean-search]])(1회). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (판정) 고르는 법은 [[agent-memory]] 비교대로다: 이미 글로 남긴 지식은 [[qmd]], 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 agentmemory다. 에이전트가 이미 남긴 세션 파일을 사후에 찾고 비용을 보는 것만이면 [[agentsview]](바이너리 하나 148MB)가 훅·상주 서버 없이 가볍다. 셋을 같은 과제로 나란히 잰 적은 없다(1회). [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "실행 때 `@latest`에서 받아 쓰는 것"과 "수백 MB". README 설치가 `npx -y @agentmemory/agentmemory@latest`이고 의존성이 975MB(그중 Claude Agent SDK `claude` 384MB, [[cautions-medium]] 129번), 첫 기동에 엔진·워커를 GitHub와 iii 레지스트리에서 받는다([[cautions-low]] 280번). `connect claude-code --with-hooks`는 따로 부르면 `~/.claude.json`·`~/.claude/settings.json`을 고친다(112번, 실행 안 함). 경계에 있는 것: 뷰어 포트가 루프백 요청에 서버 비밀값을 붙여 같은 맥의 프로세스가 토큰 없이 세션 전체(절대 경로·프롬프트·도구 출력)를 읽었다(78번). 다른 출처의 브라우저 페이지는 Host·Origin 검사와 허용 출처 불일치로 막혀 기준 1의 "다른 페이지가 키를 읽음"까지는 확인되지 않아 medium에 뒀다. 세션 내용은 LLM 제공자를 고르지 않으면 나가지 않았다(서버 동작 중 바깥 연결 0). 데이터 폴더를 옮기면 훅 spool 위치가 어긋난다(240번). 낮추는 법: 버전 고정, `AGENTMEMORY_ALLOW_AGENT_SDK`를 켜지 않기, 공용 환경에서는 뷰어 포트를 열지 않기, 연결 명령은 가짜 HOME에서 먼저. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (판정) 비용: 설치 12초·975MB(작업 폴더 1.4GB)에 상주 서버(엔진 + 워커 3개, 기동 4초)가 필요하다. 훅은 22~81ms였고 서버가 꺼져 있어도 94ms에 끝나 에이전트를 붙잡지 않았다(1회). MCP 도구 48개 정의가 세션 컨텍스트를 차지하니(추정, 재지 않음) 문서의 `AGENTMEMORY_TOOLS=core`(9개)를 먼저 본다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## What it is

- 훅이 세션 시작, 프롬프트 제출, 도구 호출 전후, 답변 끝(Stop), 세션 끝에 내용을 `/agentmemory/observe`로 보내고, 서버가 관찰로 저장해 BM25 인덱스에 넣는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 관찰(세션 기록)과 기억(memory, 에이전트가 `memory_save`로 남기는 규칙·결정)을 구분한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 구성: iii 엔진(내부 웹소켓), state 워커(파일 KV `state_store.db`), http 워커(REST·MCP HTTP·SSE), Node 워커(agentmemory 본체와 뷰어). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 기본 포트: REST 3111, 뷰어 3113, 엔진 49134. `--port N`이면 뷰어 N+2, 엔진 N+46023, 메트릭 N+6353으로 계산된다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드에서는 LLM 요약·압축, 기억 통합(consolidation), LLM 그래프 추출이 꺼지고 검색은 BM25만 쓴다. 로컬 임베딩은 `EMBEDDING_PROVIDER=local`로 켠다(해 보지 않음). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- README 기준 훅 12개, 스킬 17개, MCP 도구 54개(이 중 6개 `memory_slot_*`는 `AGENTMEMORY_SLOTS=true`일 때만), 지원 에이전트 20개 이상. README 100KB, CHANGELOG 251KB, README 번역 32개 언어. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 데이터 기본 위치(macOS): `~/Library/Application Support/agentmemory`. 설정 `~/.agentmemory/.env`, 비밀값 `~/.agentmemory/secret`, 엔진 `~/.agentmemory/bin/iii`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## How to run

- README 설치: `npx -y @agentmemory/agentmemory@latest`(서버), `npx -y @agentmemory/agentmemory@latest demo`(데모). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 의존성 확인: `npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34` 12초, 190 packages, `node_modules` 975MB. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- agentmemory 자체에는 설치 스크립트가 없다. 설치 때 도는 것은 onnxruntime-node `postinstall`(맥 arm64는 받을 파일 없음, 리눅스 x64만 CUDA)과 protobufjs `postinstall`(버전 경고)뿐이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 실행 래퍼(`scripts/am.sh`): `env -i HOME=<work>/home PATH=<node bin>:/usr/bin:/bin:/usr/sbin:/sbin NODE_EXTRA_CA_CERTS=<사설 루트 인증서 경로> III_TELEMETRY_ENABLED=false DO_NOT_TRACK=1 III_REST_PORT=5670 III_ENGINE_PORT=5671 III_VIEWER_PORT=5672 AGENTMEMORY_METRICS_PORT=5673 AGENTMEMORY_URL=http://localhost:5670 AGENTMEMORY_DATA_DIR=<work>/data AGENTMEMORY_WORKER_BIN_DIR=<work>/workers npx -y @agentmemory/agentmemory@0.9.34 "$@"`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 엔진·메트릭 포트는 `--port`에서 계산되므로 배정 범위를 지키려면 `III_ENGINE_PORT`, `AGENTMEMORY_METRICS_PORT`를 직접 준다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- TTY가 없으면 첫 실행 마법사(에이전트·제공자 선택)와 전역 설치 제안을 건너뛰고 `preferences.json`에 `"lastAgents": []`, `"lastProvider": null`을 쓴다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 첫 기동에 CLI가 GitHub 릴리스에서 iii 엔진 tar.gz를 curl로 받아 코드에 고정된 SHA-256과 맞춘 뒤 `~/.agentmemory/bin/iii`(27MB)에 푼다. `install.iii.dev` 설치 스크립트는 안내 문구에만 있고 실행되지 않는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 워커를 로컬 바이너리로 준 뒤 기동 4초(`/agentmemory/livez` 응답), 재시작 3초, `agentmemory stop` 1.4초. CLI는 바로 끝나고 엔진·워커는 뒤에서 돈다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 점검: `agentmemory status`(건강, 세션·관찰·기억 수, 그래프, 제공자, 플래그), `agentmemory capture`(spool·서버 inbox), `agentmemory graph-index status`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `agentmemory demo`: 세션 3개 관찰 6개를 넣고 검색 3개. "jwt auth middleware" 3건, "database performance optimization" 0건(벡터 필요), "rate limiting" 1건. 1초 안에 끝났다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- REST 호출은 `Authorization: Bearer <secret>`이 필요하다. 비밀값은 데이터 폴더의 `secret`과 `~/.agentmemory/secret`(0600)에 있다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## TLS inspection proxy workaround

- 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크(TLS 검사 프록시)에서는 iii 엔진(Rust)이 그 인증서를 믿지 않아 `error[REGISTRY_UNREACHABLE]: container 'state': cannot reach the registry at https://api.workers.iii.dev`로 기동이 멈췄다. curl은 같은 주소에 붙었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- CLI가 엔진 데몬을 띄울 때 환경변수를 HOME, PATH 등 몇 개만 남기고 지운다. 엔진에 `SSL_CERT_FILE`을 넣는 래퍼도 효과가 없었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 우회: `curl -X POST https://api.workers.iii.dev/resolve -d '{"worker":"state","version":"0.22.22"}'`로 aarch64-apple-darwin URL과 SHA-256을 받고, `curl -L`로 받아(`cdn.iii.cloud`로 리다이렉트) `shasum -a 256 -c`로 맞춘 뒤 풀어서 `AGENTMEMORY_WORKER_BIN_DIR`로 넘긴다. http는 0.22.8. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 워커 tar.gz 4,430,660B(state)와 4,319,296B(http), 풀면 12.2MB와 11.9MB. 버전은 CLI 소스 `COMPOSE_WORKER_VERSIONS`에 고정돼 있다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- CLI 오류 문구가 `AGENTMEMORY_WORKER_BIN_DIR`를 직접 안내한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Hooks and capture

- 합성 세션 3개(주문 목록 이관, 로그인 풀림, 그리드 성능)를 Claude Code 훅 이벤트 JSON으로 만들어 `plugin/scripts/*.mjs` stdin에 넣었다. 실제 세션은 쓰지 않았고 `transcript_path`는 넣지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 훅 하나가 22~81ms, 모두 exit 0. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `<private>` 블록은 `[REDACTED]`, Bearer 토큰과 `sk-ant-` 키는 `[REDACTED_SECRET]`으로 저장 전에 바뀐다. `ANTHROPIC_API_KEY=…`는 `ANTHROPIC_[REDACTED_SECRET]`가 됐다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 패턴 방식이라 `set-cookie: sid=abc`처럼 짧은 값은 그대로 남는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드의 관찰은 `concepts: []`, `facts: []`, `confidence: 0.3`(synthetic 압축). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 프로젝트 이름은 git 저장소면 저장소 이름, 아니면 폴더 이름(`sample-fe-app`). 작업 폴더 절대 경로(cwd)가 세션마다 저장된다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 세션 종료 훅은 `transcript_path`의 `.jsonl` 대화 기록을 읽어 프롬프트를 모은다(코드 확인, 실행하지 않음). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Search

- `/agentmemory/search`(MCP `memory_recall`)는 본문까지, `/agentmemory/smart-search`(MCP `memory_smart_search`)는 제목·`obsId`만 돌려주고 `expandIds`로 본문을 다시 받는 compact 방식이다. 이번 질의에서 둘의 건수·순위는 같았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 결과: "날짜 표기" 2건, "날짜 표기가" 2건, "로그인" 1건, "로그인이 자꾸 풀리는 문제" 1건, "로그아웃 반복" 0건, "logout loop" 1건, "스크롤 끊김" 2건, "가상화" 1건, "virtualization" 1건, "database performance optimization" 1건. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 한글은 띄어쓰기 단위 토큰(`[가-힯]+`)이고, 질의어로 시작하는 색인 단어에 절반 가중 점수를 준다(`search-index.ts` prefix 매칭). 질의어 하나만 맞아도 결과에 든다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 동의어 목록에 `perf`, `performance`, `latency`, `throughput`, `slow`, `bottleneck`이 묶여 있어 "database performance optimization"이 `npm run perf:grid` 관찰을 찾았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 점수는 1.00, 0.98, 0.97처럼 순위를 바꾼 값(RRF)이라 크기로 관련도를 비교하기 어렵다. 그래프가 생긴 뒤 "AG Grid" 점수가 1.02로 1을 넘었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 검색 응답 시간 1~39ms. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 중국어·일본어는 선택 의존성 `@node-rs/jieba`, `tiny-segmenter`로 나누고, 한글은 형태소 분석 없이 띄어쓰기로 나눈다(코드 확인). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Memories

- 저장: `POST /agentmemory/remember` `{"content", "type":"pattern", "concepts", "files", "project"}`. 응답에 `id`, `version:1`, `strength:7`, `origin.channel:"agent"`, `isLatest:true`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 저장 뒤 "날짜 표기" 검색에서 기억 두 개가 1위와 3위로 올라왔다(세션 프롬프트가 2위). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 비슷한 내용을 두 번째로 저장했을 때 README가 말하는 `similarTo` 힌트는 응답에 없었다(키 없는 모드). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 기억 탭은 개념·파일·버전·출처와 MCP 호출·curl 복사 버튼을 보여 준다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Knowledge graph

- 세션이 끝날 때 로그에 `Summarize skipped — no LLM provider configured`와 `Graph extraction complete {"nodes":2,"edges":0,…,"llm":false}`가 찍힌다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 새 저장소인데도 `graph/stats`가 `available:false`, `graph-index status`가 `needs-migration`이었다. `agentmemory graph-index migrate --allow-legacy-scan`으로 `ready`(processed 8 of 8). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드 결과: 파일 노드 8개, 엣지 0개. LLM 없는 추출은 관찰 하나 안의 파일·개념끼리만 잇는데 개념이 비고 훅 관찰 하나에 파일이 하나라 이을 게 없다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 개념을 손으로 채운 관찰 3개를 `POST /agentmemory/graph/extract`에 넣으면 `nodesAdded:10`, `edgesAdded:17`, 통계 노드 15(concept 6, file 9), 엣지 17(`related_to`, weight 0.4). 이 개념은 LLM이 뽑은 값이 아니다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `POST /agentmemory/graph/query {"startNodeId":"<AG Grid>","maxDepth":1}` → 노드 5개(AG Grid, date-format, row virtualization, `src/legacy/orderList.jsp`, `src/pages/OrderList.tsx`), 엣지 8개. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[graphify]]의 `graph.json`을 들여오는 `POST /agentmemory/graph/import-graphify`도 있다(해 보지 않음). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Replay

- `GET /agentmemory/replay/load?sessionId=…` → 이벤트 5개(prompt, tool_result Read·Write·Bash, response), `totalDurationMs` 1910. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 Replay 탭: 재생·일시정지, 0.5×~4× 배속, 화살표 키로 한 단계씩. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `import-jsonl`은 `~/.claude/projects`의 Claude Code 대화 기록을 가져온다. 실제 기록을 읽게 되므로 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## MCP server

- stdio: `agentmemory mcp`(또는 `npx -y @agentmemory/mcp`). 실행 중인 서버에 붙으면 전체 도구, 서버가 없으면 7개 로컬 대체 도구(README). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 이번 결과: server `agentmemory 0.9.34`, protocol `2025-06-18`, 도구 48개, initialize→tools/list→`memory_recall` 0.4초. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- Streamable HTTP: `POST http://localhost:<rest>/agentmemory/mcp`에 Bearer 토큰. 같은 48개. 토큰 없으면 `401 Unauthorized`(`www-authenticate: Bearer realm="agentmemory"`). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 도구 수 줄이기: `AGENTMEMORY_TOOLS=core`(핵심 9개, README). 서버 쪽 플래그라 shim의 env에 넣으면 효과가 없다(README). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 대표 도구: `memory_recall`, `memory_save`, `memory_smart_search`, `memory_sessions`, `memory_timeline`, `memory_graph_query`, `memory_lesson_save`, `memory_governance_delete`, `memory_export`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 표준 MCP 블록(README): `"agentmemory": {"command":"npx","args":["-y","@agentmemory/mcp"],"env":{"AGENTMEMORY_URL":"${AGENTMEMORY_URL}","AGENTMEMORY_SECRET":"${AGENTMEMORY_SECRET}"}}`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Attaching to Claude Code

- 권장: 서버를 따로 띄우고 Claude Code에서 `/plugin marketplace add rohitg00/agentmemory`, `/plugin install agentmemory`. 훅 12개, 스킬 17개, MCP가 한꺼번에 등록된다. 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 플러그인 없이: `agentmemory connect claude-code --with-hooks`가 `~/.claude.json`에 MCP, `~/.claude/settings.json`에 훅을 절대 경로로 합친다. 업그레이드 뒤 다시 실행해야 한다(README). 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `plugin/hooks/hooks.json`: SessionStart, UserPromptSubmit, PreToolUse(matcher `Edit|Write|Read|Glob|Grep`), PostToolUse, PostToolUseFailure, PreCompact, SubagentStart, SubagentStop, Notification, TaskCompleted, Stop, SessionEnd(timeout 10), 모두 `node ${CLAUDE_PLUGIN_ROOT}/scripts/<이름>.mjs`. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- PostToolUse는 `memory_*`, `toolsearch`, `listmcpresources`, `fetchmcpresource`를 기본으로 빼고 기록한다(`AGENTMEMORY_CAPTURE_DENY`/`_ALLOW`로 조정). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 플러그인 MCP는 `node ${CLAUDE_PLUGIN_ROOT}/scripts/plugin-bridge.mjs`, userConfig는 `agentmemory_url`과 `agentmemory_secret`(sensitive). 비우면 `AGENTMEMORY_URL`, 없으면 `http://localhost:3111`, 비밀값은 로컬 서버 것을 루프백으로만 보낸다(README). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 지난 기억을 대화에 넣는 기능(SessionStart의 `additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜진다. 기본은 기록만 한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) 스킬 17개는 Skills over MCP로 서버가 같이 보낼 수 있지만 훅 12개는 MCP로 오지 않는다. Claude Code 문서는 서버 스킬의 `hooks` 머리말 필드도 무시한다고 적어, 훅으로 기록하는 이 도구는 플러그인이 계속 필요하다. [[skills-over-mcp]] [[plugin-format]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Offline spool

- 서버가 꺼진 상태에서 PostToolUse 훅이 94ms 만에 exit 0으로 끝나고 이벤트를 `capture-spool/local-<port>.jsonl`에 쌓았다. 에이전트를 붙잡지 않는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 훅은 데이터 폴더 설정(`--data-dir`, `AGENTMEMORY_DATA_DIR`)을 모르면 기본 위치(`~/Library/Application Support/agentmemory/capture-spool`)에 쓴다. 서버 데이터를 옮기면 `agentmemory capture`가 다른 폴더를 봐서 0건으로 보인다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 재시작 뒤 `capture --drain` 출력 첫 줄은 "Drain skipped: nothing to send"였지만 통계는 `1 spooled, 1 delivered`였고 관찰이 세션에 들어가 있었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 재시작 뒤 세션 7, 관찰 21, 기억 2, 그래프 15 노드/17 엣지가 그대로 남았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Network egress

- npx 실행마다 `registry.npmjs.org` 연결. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 첫 기동: curl이 `github.com`과 `release-assets.githubusercontent.com`에서 iii 엔진 v0.25.1 tar.gz를 받는다(SHA-256 고정). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 기본 설정의 기동: iii 엔진이 `api.workers.iii.dev`에서 state·http 워커를 받는다(실제 파일은 `cdn.iii.cloud`). 이번엔 TLS 실패. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 서버가 도는 동안(저장·검색·그래프·MCP·리플레이) iii, state, http, Node 워커의 바깥 연결 0건(lsof 0.3초 표본). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 세션 내용은 LLM 제공자를 고르지 않으면 나가지 않는다. 워커 로그: "no session content leaves this machine for an LLM". [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 켜야 나가는 것: `AGENTMEMORY_LLM_PROVIDER`(+키), 원격 `EMBEDDING_PROVIDER`(gemini, openai, voyage, cohere, openrouter), 로컬 임베딩의 첫 모델 다운로드(`Xenova/all-MiniLM-L6-v2`), `AGENTMEMORY_ALLOW_AGENT_SDK=true`. 키가 있기만 해서는 켜지지 않는다(README). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 HTML(531KB)은 외부 파일을 불러오지 않는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- iii 엔진에는 `--no-update-check`("Disable background update and security advisory checks")가 있고 agentmemory는 이 옵션을 주지 않는다. 서버가 돈 9분 남짓 동안 엔진의 바깥 연결은 없었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 텔레메트리: `.env.example`에 "Engine usage telemetry (iii). Off unless you set it", CLI가 워커와 데몬에 `III_TELEMETRY_ENABLED=false`를 넣는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Observed results

- 크기와 시간은 `metrics/2026-12-01-agentmemory.md`에 모았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 작업 폴더 1.4GB(가짜 HOME npm 캐시 1.4GB, npx 설치본 975MB 포함), 엔진 27MB, 워커 31MB(tar.gz 포함), 서버 데이터 2.8MB(`state_store.db` 580KB), 클론 78MB. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 탭: Overview, Memories, Lessons, Crystals, Graph, Sessions, Actions, Replay, Activity, Profile, Health, Audit. 개요에 "6 FEATURES OFF" 배지. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Limits and gotchas

- 키 없는 모드의 그래프는 파일 노드만, 관계 0. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 새 저장소에서도 그래프 인덱스 마이그레이션을 직접 돌려야 통계·쿼리가 보였다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 바꿔 말한 한국어 질의는 BM25로 0건. 벡터를 켠 결과는 확인하지 못했다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 데이터 폴더를 옮기면 훅 spool 위치와 서버 `capture`가 보는 위치가 어긋난다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 엔진 데몬이 환경변수를 지워서 사설 루트 인증서·프록시 설정을 엔진에 넘기기 어렵다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 페이지는 SSE 연결을 계속 열어 두므로 Playwright `networkidle`이 오지 않는다. 캡처는 `load` + 대기로 했다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 응답의 `Access-Control-Allow-Origin`이 포트를 바꿔도 `http://localhost:3111`로 나왔다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Security and privacy

- 모든 포트가 127.0.0.1에만 열렸다(5670 http, 5671 iii, 5672 node). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- REST(`/agentmemory/sessions`)와 MCP HTTP는 토큰 없이 401. `livez`는 공개. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어 포트는 루프백 요청에 서버 비밀값을 붙여 REST로 넘긴다. `curl http://localhost:5672/agentmemory/sessions`가 토큰 없이 200으로 세션 전체를 돌려줬다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 뷰어는 낯선 Host 헤더를 403 `forbidden host`, 다른 출처의 POST를 403 `origin not allowed`로 막았다. 다른 출처 GET은 200이었지만 응답의 허용 출처가 그 출처가 아니었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 저장 기록에 작업 폴더 절대 경로(사용자 이름 포함), 프롬프트, 도구 입력·출력이 들어간다. 비밀값 가리기는 패턴 방식이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 의존성에 Claude Agent SDK의 `claude` 실행 파일(384MB)이 들어 있고, `AGENTMEMORY_ALLOW_AGENT_SDK=true`면 Claude 구독으로 요약 세션을 띄운다(README, 예전 기본값에서 Stop 훅 재귀 문제로 opt-in이 됐다). 켜지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 비대화형 실행은 에이전트 연결 마법사를 건너뛰고 에이전트 설정을 건드리지 않았다. `~/.agentmemory`, `~/Library/Application Support/agentmemory`, `~/.claude`에는 아무것도 생기지 않았다(가짜 HOME). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Compared with qmd

- 넣는 것: [[qmd]]는 내가 가진 마크다운 폴더, agentmemory는 에이전트 훅이 보내는 세션 기록과 에이전트가 저장한 기억. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 쌓이는 때: qmd는 컬렉션 등록·색인 때, agentmemory는 에이전트가 일하는 동안 자동. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 검색: qmd는 BM25·벡터·하이브리드(로컬 모델 3개 약 2.1GB), agentmemory 키 없는 모드는 BM25(+그래프). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 형태: qmd는 CLI와 MCP stdio·HTTP(도구 5개), agentmemory는 상주 서버(엔진+워커 3개), REST, MCP(도구 48개), 뷰어. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 밖으로 나간 것: qmd는 처음 모델 다운로드(HuggingFace), agentmemory는 npm, GitHub(엔진), iii 워커 레지스트리. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 고르는 법: 이미 글로 남긴 지식(명세, 회의록)은 qmd, 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 agentmemory. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Use cases

- 현대화 규칙 이어 가기(해 봄, 합성 세션): "날짜 표기"로 이관 규칙 기억과 그 세션 프롬프트가 같이 나왔다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) Claude Code와 Codex를 같은 서버에 붙여 한쪽에서 정한 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 다른 쪽이 `memory_recall`로 꺼낸다. 규칙은 `memory_save`로 명시 저장하는 편이 찾기 쉽다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 장애·버그 수정 이력 찾기(해 봄, 합성 세션): `SameSite`, "logout loop"로 고친 파일과 명령 출력이 나왔다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) 에러 메시지·설정 키·화면 ID 같은 정확한 문자열로 지난 수정 찾기. 키 없는 BM25가 가장 잘하는 일이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 리플레이(해 봄). (아이디어) to-be 화면 작업 리뷰 때 에이전트가 읽은 파일·바꾼 것·돌린 테스트를 순서대로 본다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) 명세·회의록은 qmd, 세션 기록은 agentmemory로 두고 둘 다 MCP로 붙인다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Related

- [[mcp]] — stdio·Streamable HTTP MCP 서버, 도구 48개, 토큰 인증. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[claude-code]] — 플러그인 훅 12개, `connect claude-code --with-hooks`가 쓰는 설정 파일. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[qmd]] — 문서 검색 쪽 로컬 도구, 위 비교. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[korean-search]], [[hybrid-search]] — 한국어 BM25 앞부분 일치, RRF 점수. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agent-skills]] — 스킬 17개(`npx skills add rohitg00/agentmemory`, 실행하지 않음). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[legacy-modernization]] — 이관 규칙·결정 기록을 세션 사이에 잇는 용도. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agent-memory]] — 에이전트 세션 기억 개념 노드. qmd, agentsview, headroom `learn`과 나란히 비교한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[iii]] — (아직 없는 노드) agentmemory가 쓰는 Rust 워커 엔진. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[cautions]] — 뷰어 포트 무토큰 읽기, 설치 크기, 워커 레지스트리 주의점.
- [[2026-12-01-agentmemory]] — 원문 글.
- [[skills-over-mcp]] — 스킬만 서버로 보내고 훅은 플러그인에 남기는 경계(아이디어).
