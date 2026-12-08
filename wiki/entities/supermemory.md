---
name: supermemory
description: supermemory(supermemoryai/supermemory). 문서·대화를 넣으면 LLM 기억 에이전트가 한 문장짜리 기억으로 나누고 버전·updates/extends/derives 관계를 붙이며, hybrid 검색(기억 + 원문 조각)과 사용자 프로필로 꺼내 주는 메모리 API. 셀프 호스팅 서버 supermemory-server 0.0.9(비공개 바이너리)를 키 없이 Ollama·인터넷 차단 샌드박스로 돌린 결과, "fully offline" 주장의 범위, qwen3:8b와 Haiku의 기억 품질 차이, mem0와 같은 대화·질의로 잰 검색, 텔레메트리·설치 스크립트·SDK baseUrl 함정을 볼 때 읽는다.
aliases: ["supermemory", "Supermemory", "슈퍼메모리", "supermemoryai/supermemory", "supermemory-server", "supermemory local", "Supermemory local", "supermemory lite", "npx supermemory local", "claude-supermemory", "SUPERMEMORY_DISABLE_TELEMETRY", "baseUrl", "taskType superrag", "dreaming instant"]
metadata:
  type: tool
  repo: supermemoryai/supermemory
  homepage: https://supermemory.ai
  license: MIT
  tags: [AI, 에이전트 메모리, 셀프호스팅, 로컬 LLM, 개인정보]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-08-supermemory]
  goals: [context-cost, llm-app]
  use_when: "앱 안 챗봇·에이전트에 사용자별 기억을 붙이는데 데이터를 밖으로 보내기 싫고, 기억에 버전·이력(updates 관계)까지 남기고 싶을 때. 인터넷 차단 샌드박스에서 Ollama만으로 저장·기억 만들기·검색·프로필이 돌았다(1회). 기억 품질을 내려면 Haiku급 LLM이 필요했다(1회)."
  avoid_when: "서버 코드까지 읽어야 할 때(셀프 호스팅 서버는 비공개 바이너리, 무료는 문서 1만 개까지), 8B 로컬 모델만 쓸 때(qwen3:8b로는 중복·요일·연도 오류, 관계 0개), 한국어인데 기본 영어 임베딩을 그대로 쓸 때, 코딩 에이전트 세션 기억을 로컬 MCP로 붙이고 싶을 때(MCP는 클라우드 전용)."
  install_risk: medium
  cost: "바이너리 270MB(내려받기 2분 50초), 데이터 디렉터리 구성당 170~370MB(런타임 255MB 포함), 첫 임베딩 모델 106MB·137초, 시작 1.8~3.0초, RSS 약 1.7~2.1GB, qwen3:8b로 대화 8개 기억화 LLM 26회·77,927+22,531토큰·약 10분(1회)"
  evidence: one-run
---

## Current picture

- supermemory는 넣은 문서·대화에서 원문 조각(chunk)과, LLM 에이전트가 만든 한 문장짜리 기억(memory)을 함께 만든다. 기억은 `updates`·`extends`·`derives` 관계와 버전을 가지며 바뀐 옛 판은 `isLatest: false`가 된다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 써 본 것: 셀프 호스팅 서버 `supermemory-server` 0.0.9(GitHub Release `server-v0.0.9`, macOS arm64), 저장소 클론 f808c98, npm SDK `supermemory` 5.1.2, Claude Code 플러그인 `claude-supermemory` 0.4.0(0f6585e)의 가림 함수. Apple M5 Pro 48GB, Ollama `qwen3:8b`·`bge-m3`. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 저장소(MIT, ★32,130)에는 웹 앱, Cloudflare Worker MCP 서버, SDK 래퍼, 에이전트 스킬, 문서가 있고 기억 서버는 없다. 서버는 릴리스 바이너리로만 나오고 `manifest.json`에 `"source": {"visibility": "private"}`라고 적혀 있다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- "fully offline with Ollama"는 텍스트 기억에 한해 맞았다: `sandbox-exec`로 localhost 외 연결을 막고 저장·색인·기억 에이전트·검색·프로필이 모두 돌았다(1회). 첫 임베딩 모델 내려받기, 웹페이지(Firecrawl)·PDF(Gemini) 넣기, 텔레메트리 기본값, MCP·커넥터는 예외다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기억 품질은 붙인 LLM이 정했다: `qwen3:8b`는 화요일→월요일, 연도 2023 짐작, 재입력 중복 11개, 관계 0개, 가짜 키 저장. Haiku는 같은 대화에서 화요일 유지, 재입력 0개, `updates` 관계로 pnpm 기억을 옛 판 처리, 키 값 미저장(각 1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 가장 중요한 주의점: 작은 모델로는 대화 속 API 키가 기억과 사용자 프로필에 올라오고, SDK에 `baseURL`(대문자)을 넘기면 조용히 `api.supermemory.ai`로 간다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 다른 메모리 방식과의 비교는 [[agent-memory]], 같은 대화·질의로 견준 상대는 [[mem0]]에 있다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

다른 섹션: Verdict, What it is, How to run, Pipeline, Extraction quality, Search, Offline and network, MCP plugin skill, Limits and gotchas, Security and privacy, Use cases, Related

## Verdict

- (판정) 조건부 추천(cond): 텍스트 기억을 인터넷 없이 돌리고 싶고 Haiku급 LLM을 붙일 수 있을 때 맞다. 8B 로컬 모델로는 버전·관계·중복 거르기가 거의 돌지 않았다(1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- (판정) install_risk medium: 텔레메트리(PostHog) 기본 켜짐, 공식 설치 스크립트가 셸의 OpenAI·Anthropic·Gemini 키를 `~/.supermemory/env`에 평문으로 옮겨 적음(코드). 둘 다 피할 수 있다. 기본 바인딩은 127.0.0.1이고 localhost에서도 API 키가 필요하다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- (판정) [[mem0]]와 같은 대화·질의로 견주면, 한국어 검색은 `bge-m3`를 붙인 쪽끼리 비슷했고(supermemory C 6/7, mem0 6/7 1위, 1회), 바뀐 사실 처리는 Haiku를 붙인 supermemory만 옛 기억을 내렸다. 서버 코드를 읽어야 하면 [[mem0]]나 [[hindsight]], 코딩 에이전트 세션 기억이면 [[agentmemory]]가 가깝다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## What it is

- v5 API는 namespace 단위다: `POST /ns/{ns}/document`, `POST /ns/{ns}/search`, `POST /ns/{ns}/profile`, `POST /ns/{ns}/list/memories`, `GET /ns/{ns}/memories/{id}?include=related`. 옛 `containerTag`(v3·v4) 방식은 문서에 따르면 2026-12-31에 닫힌다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 검색 `hybrid`(기본)는 기억과 원문 조각을 섞어 돌려주고 `searchMode`로 기억만·조각만을 고른다. 프로필은 static(오래 가는 사실)과 dynamic(최근 일)을 LLM 없이 모은다. README는 프로필 "~50ms"를 내세운다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 셀프 호스팅 서버는 Bun으로 묶은 270,147,520바이트 단일 실행 파일이고 ad-hoc 서명이다. 첫 실행 때 데이터 디렉터리에 Rivet 워크플로 엔진(`rivet-engine` 127MB, 127.0.0.1:30301~30303), ONNX 런타임 83MB, PGlite 13MB를 푼다. 저장은 pgvector를 붙인 PGlite이고 암호화 스냅숏 파일 하나로 남는다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 시작 배너: "Lite version is licensed upto 10k documents". 셀프 호스팅 문서에 따르면 문서 1만 개까지 무료다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기본 임베딩은 서버 안에서 도는 `Xenova/bge-base-en-v1.5`(768차원, 영어 전용)다. 문서는 영어가 아닌 언어에 `Xenova/bge-m3`(로컬) 또는 OpenAI 호환 임베딩(`SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible`)을 권한다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## How to run

- `gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'`로 받아 `manifest.json`의 sha256(`b908080270df…`)과 맞췄다. 공식 설치 스크립트(`curl -fsSL https://supermemory.ai/install | bash`, 333줄)와 `npx supermemory local`은 돌리지 않았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 실행: `SUPERMEMORY_DATA_DIR`, `SUPERMEMORY_DISABLE_TELEMETRY=1`, `SUPERMEMORY_NO_UPDATE_CHECK=1`, `OPENAI_BASE_URL=http://127.0.0.1:11434/v1`, `OPENAI_API_KEY=ollama`, `OPENAI_MODEL=qwen3:8b`, 임베딩은 `SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible`·`SUPERMEMORY_EMBEDDING_MODEL=bge-m3`·`SUPERMEMORY_EMBEDDING_DIMENSIONS=1024`. 시작 시 찍히는 API 키를 `Authorization: Bearer`로 보낸다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 시작 3.0초(첫 실행), 1.8초(다시 켤 때), 2.7초(샌드박스 안). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 첫 문서를 넣을 때 기본 임베딩 모델 106MB를 Hugging Face에서 받느라 137초가 걸렸고, 그 문서는 약 7분 `queued`에 머물다 `SUPERMEMORY_VERBOSE=1`로 다시 띄운 뒤 처리됐다(1회, 원인 미확인). [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Pipeline

- `POST /document`는 12~40ms 만에 `queued`로 답하고 약 1초 뒤 `done`이 된다. `done`은 조각 색인만 끝난 상태라 기억은 0개다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기억은 1분마다 도는 dream 크론이 문서를 집어 기억 에이전트를 돌려야 생긴다. 크론: ingestion/dream coordinators 1m, cache-cleanup 6h, merge-reconcile 2h. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기억 에이전트는 LLM에 도구 7개(`searchMemories`, `readChunks`, `searchDocumentChunks`, `getMemoryDetails`, `linkMemories`, `forgetMemory`, `CreateMemory`)를 준다. 지시문 첫 줄은 "Extract every atomic fact worth remembering from this document. More memories is better than fewer"다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 지시문은 "문서가 날짜를 주면 그걸로 풀고 아니면 짐작하지 말라"고 하지만 API로 넣은 문서에는 날짜가 붙지 않았고, 예시 날짜는 모두 2023년이었다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 쓰는 동안 저장소 스냅숏 전체를 10초마다 다시 쓴다(4.2MB에 약 0.2초). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- `taskType: "superrag"`로 넣으면 기억 없이 조각만 색인한다. 한 줄짜리 문서가 1초 만에 검색에 올라왔다(1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Extraction quality

- 데이터: [[mem0]] 글의 합성 대화 6개(영어 2, 한국어 4) + 첫 대화 재입력 + superrag 한 줄 = 8개, `dreaming: "instant"`. 구성 A `qwen3:8b`+기본 임베딩, B `qwen3:8b`+`bge-m3`(인터넷 차단), C Haiku(`claude -p` 프록시)+`bge-m3`(인터넷 차단), 각 1회. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- A: 기억 51개, LLM 26회, 입력 77,927·출력 22,531토큰, 문서당 3~7회·85~317초, 대화 8개 약 10분. B: 기억 40개, 20회, 50,425+19,355토큰, 약 9분. C: 기억 41개(옛 판 10개 별도), 28회, 약 3분(네 개씩 병렬, 호출당 9~19초). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- A·B(`qwen3:8b`): "매주 화요일 오전 10시 코드 리뷰" → "every Monday", 연도 없는 "12월 18일" → `2023-12-18`, 첫 대화 재입력에 새 기억 11개(A)·9개(B), c4에서 같은 두 문장이 네 번씩(A), 잡담에서 기억 10개(A)·4개(B), 가짜 키 `sk-test-FAKE…`가 기억과 프로필에, 관계 0개, pnpm 기억이 bun 전환 뒤에도 `isLatest: true`. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- C(Haiku): 화요일 유지, 재입력 새 기억 0개, bun 기억(v2)에 `updates` 부모로 pnpm 기억(v1, `isLatest: false`), 키 값 대신 "test API key is stored in .env.local as VITE_API_KEY", static 프로필 4개(이름, 땅콩 알레르기, React 19·TypeScript, 부산 FE 개발자). 잡담 기억 2개. c3에서 방금 만든 기억 6개를 같은 문장의 v2로 다시 만들었다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- (추정) C가 연도 2026을 맞힌 것은 지시문에 날짜가 없으니 `claude -p` 쪽에서 오늘 날짜를 알았기 때문일 수 있다. Haiku 토큰은 `claude -p` 구조화 출력의 여러 턴으로 부풀어 비교하지 않았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 세 구성 모두 한국어 대화를 영어 기억으로 남겼다(C에서 동료 이름 "준호"만 한글 유지). [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Search

- [[mem0]] 글의 질의 14개(영어 7, 한국어 7), 1위 정답 기준, 1회: A 영어 6/7·한국어 2/7(3위 안 3/7), B 5/7·5/7(7/7), C 5/7·6/7(7/7). mem0 nomic+BM25 7/7·0/7(1/7), mem0 bge-m3 7/7·6/7(7/7). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- hybrid 검색이 한국어 원문 조각을 함께 올려 한국어 질의를 받쳤다. A의 한국어 1위 2개는 조각이 우연히 걸린 것이다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 영어 놓침: 패키지 매니저 질의(A·B는 옛 pnpm 기억 1위, C는 "User's name is Minji" 1위·bun 3위), B는 test runner 질의, C는 `sk-test` 질의(키를 기억으로 만들지 않아 원문 조각이 2위). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 검색 11~31ms(서버 안 임베딩), 108~177ms(Ollama `bge-m3`), 프로필 7~17ms(LLM 없음). 기억 40~50개짜리 저장소 기준이다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Offline and network

- `sandbox-exec` 프로필 `(deny network-outbound)` + `(allow network-outbound (remote ip "localhost:*"))`에서 B·C가 끝까지 돌았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기본 임베딩으로 빈 저장소를 인터넷 없이 띄우면 모델을 못 받아 문서가 `queued`에서 멈추고 검색이 500을 돌려준다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 텔레메트리·업데이트 확인 기본값으로 샌드박스에서 띄우자 시작 직후 `PostHog heartbeat tracking error` (`https://us.i.posthog.com/i/v0/e/`, `ConnectionRefused`)가 찍혔다. 3분 남짓 동안 다른 바깥 시도는 로그에 없었다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- `SUPERMEMORY_DISABLE_TELEMETRY=1`을 줘도 Rivet 엔진 설정 로그에는 `telemetry: Telemetry { enabled: true }`가 찍힌다. 텔레메트리를 끈 채 쉬는 서버의 `lsof`에 바깥 연결은 없었다(짧게 봄). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 문서에 따르면 웹페이지 넣기는 Firecrawl을 거치고 `FIRECRAWL_API_KEY`가 없으면 실패, PDF는 `GEMINI_API_KEY`, 이미지·영상은 Gemini나 Vertex AI 키가 필요하다. 환영 화면은 Google Fonts를 불러온다(바이너리 문자열). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 환영 화면 문구: "storage and search run on this machine. URL extraction and model downloads may contact hosted services." [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## MCP plugin skill

- 로컬 서버의 `POST /mcp`는 404다. 저장소 `apps/mcp`는 Cloudflare Worker MCP 서버로 기본 API가 `https://api.supermemory.ai`이고 OAuth를 쓴다. 도구 파일 17개(코드로만 봄). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- `claude-supermemory` 0.4.0의 가림 함수: `sk-` 키 → `[REDACTED:provider_token]`, `VITE_API_KEY=…` → `[REDACTED:credential]`, Bearer 토큰 → `[REDACTED:bearer_token]`. "password is hunter2", "제 비밀번호는 qwer1234예요"는 그대로. `<private>` 블록 제외 기능은 코드로만 봤다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 스킬 A/B(Haiku, 각 1회): 스킬 없이 `containerTag` 옛 API, 스킬 있이 `client.profile(userId)`·`client.search(userId, …)` v5 코드. 둘 다 `new Supermemory({ baseURL })`로 썼다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- SDK 5.1.2의 옵션 이름은 `baseUrl`이다. 가짜 fetch로 `"baseURL" -> https://api.supermemory.ai/ns/user_1/profile`, `"baseUrl" -> http://localhost:6767/ns/user_1/profile`을 확인했다. README와 스킬 문서는 `baseUrl`로 적는다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Limits and gotchas

- 서버 소스 비공개, 무료 문서 1만 개. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 문서 상태 `done`을 기억 완료로 보면 안 된다. 기억은 크론과 LLM을 거쳐 몇 분 뒤에 생긴다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 공식 설치 스크립트의 대화형 선택지는 OpenAI·Anthropic·Gemini 키뿐이고 로컬 모델 선택지가 없다("needs at least one LLM API key"). Ollama는 환경 변수로 따로 준다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- README는 Ollama에 `gpt-oss:20b`를 권한다. 이 글은 받지 않았고 `qwen3:8b`만 썼다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 데이터 디렉터리가 구성마다 170~370MB였다(런타임 255MB, 기본 임베딩 모델 113MB 포함). [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Security and privacy

- 작은 모델은 대화 속 비밀값을 기억 문장으로 저장하고 static/dynamic 프로필에도 올린다. 프로필을 시스템 프롬프트에 넣는 앱이면 매 요청마다 LLM으로 간다. [[cautions]] 참고. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 공식 설치 스크립트는 셸에 있는 `OPENAI_API_KEY`·`ANTHROPIC_API_KEY`·`GEMINI_API_KEY`를 묻지 않고 `~/.supermemory/env`(권한 600, 평문)에 적는다(코드로 읽음, 실행 안 함). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기본 바인딩 127.0.0.1, 모든 요청에 API 키 필요. compose 파일도 `127.0.0.1:6767:6767`이다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Use cases

- 앱 챗봇의 사용자별 기억: namespace를 사용자마다 주고 답하기 전 `profile`·`search`, 답한 뒤 `document`. 합성 대화로 API는 다 불러 봤고 실제 앱에 붙이지는 않았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 데이터를 밖으로 보낼 수 없는 곳에서 기억 API 시험: 인터넷 차단으로 확인. 임베딩 모델을 미리 받아 두고 텔레메트리를 끈다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 원문 조각만 쓰는 가벼운 RAG: `taskType: "superrag"`. 큰 문서로는 재지 않았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- (아이디어) 로컬에서 만들고 `baseUrl`만 바꿔 클라우드로 옮기기. 주소가 바뀌는 것만 확인했다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Related

- [[mem0]] 같은 대화·질의로 견준 추출형 메모리. [[hindsight]], [[letta]], [[agentmemory]], [[ai-memory]]는 다른 기억 도구. [[agent-memory]] 방식 비교, [[memory-benchmarks]] README의 "#1" 주장과 엇갈리는 측정, [[oss-tier-list]] 미소개 강자로 올렸던 글, [[hybrid-search]], [[korean-search]], [[embeddings]], [[cautions]].
