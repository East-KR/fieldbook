---
name: lightrag
description: LightRAG(HKUDS/LightRAG). 문서를 조각 벡터와 엔티티·관계 그래프로 함께 색인하고 naive/local/global/hybrid/mix 다섯 모드로 답하는 RAG 서버(REST API + WebUI 내장). 로컬 Ollama qwen3:8b + bge-m3로 한국어 문서를 색인했을 때의 LLM 호출 수·시간·그래프 품질, 모드별 답 비교, 서버 기본값(0.0.0.0·인증 없음), microsoft/graphrag(유지보수 모드)와의 차이를 볼 때 읽는다.
aliases: ["lightrag", "LightRAG", "라이트RAG", "HKUDS/LightRAG", "lightrag-hku", "lightrag-server", "그래프 RAG", "graph RAG", "GraphRAG 대안", "naive local global hybrid mix", "MAX_ASYNC_LLM", "OLLAMA_LLM_THINK", "RAG-Anything", "RagAnything", "microsoft/graphrag", "GraphRAG"]
metadata:
  type: tool
  repo: HKUDS/LightRAG
  homepage: https://github.com/HKUDS/LightRAG
  license: MIT
  tags: [AI, RAG, 지식 그래프, 로컬 LLM]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-lightrag]
  goals: [llm-app]
  use_when: "(문서 기준) 30B급 로컬 모델이나 호스팅 LLM을 쓸 수 있고 여러 문서를 엮어야 답이 나오는 질문이 많을 때. 직접 본 쓸모는 추출 결과를 그래프 화면에서 검수하는 것과, 같은 색인에서 mode만 바꿔 벡터 검색과 그래프 검색을 견주는 것(1회)."
  avoid_when: "8B급 로컬 모델 하나로 한국어 문서를 돌릴 때(질문 3개에서 그래프 모드가 naive보다 자주 틀림, 1회), 코딩 에이전트 세션 기억이 필요할 때(engram·mempalace), 구절 검색만 필요할 때(qmd)."
  install_risk: medium
  cost: "설치 패키지 132개·가상환경 344MB, 색인은 조각 하나에 LLM 2번: 한국어 3편 16,585자·조각 6개에 LLM 12번·19분 28초(GPU를 나눠 쓴 로컬 qwen3:8b, 1회), 질의는 naive 평균 37.1초·mix 63.0초(1회씩)"
  evidence: one-run
---

## Current picture

- LightRAG는 문서를 조각으로 나눠 LLM이 조각마다 엔티티·관계를 뽑아 그래프로 쌓고, 조각·엔티티·관계를 각각 벡터로도 넣는 RAG 서버다. `lightrag-server` 하나에 REST API와 WebUI(Documents, Knowledge Graph, Retrieval 탭)가 들어 있다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 써 본 버전은 PyPI `lightrag-hku` 1.5.8(API 0355), 클론 7ddd6e8(1.5.9), MIT, 스타 41,025. macOS Apple M5 Pro 48GB, Python 3.12.13, Ollama 0.32.5의 `qwen3:8b`(think 끔, num_ctx 32768)와 `bge-m3`, 가짜 HOME, `127.0.0.1:37925`. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 색인 실측: 한국어 마크다운 3편(16,585자, 조각 6개)에 LLM 호출 12번(합계 1,156.8초), 임베딩 호출 17번, 19분 28초, 그래프 노드 196·간선 173(1회, 그날 GPU를 다른 작업과 나눠 씀). 조각 하나에 LLM 2번(추출 + gleaning 1회). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 그래프 품질(qwen3:8b, 1회): 명령·설정 키·제품 이름은 잡혔지만 `Cognee`/`cognee`, `FalkorDB`/`Falkordb`, `민지`/`Minji`가 따로 섰고, `설치`·`크기`·`형식` 같은 일반 명사와 원문에 없는 `CLAUDIA`·`translation`이 노드가 됐다. 연결 덩어리 37개(14개는 고립 노드), 타입 UNKNOWN 26개. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 모드 비교(질문 3개 × 5모드, 1회씩): 사실 하나를 묻는 질문은 다섯 모드 모두 맞았고, 문서를 가로지르는 두 질문은 그래프를 쓰지 않는 `naive`가 가장 정확하고 빨랐다. 그래프 모드는 한 문서의 설정을 다른 문서의 도구에 붙이거나 일반 명사 엔티티를 답으로 나열했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 가장 중요한 주의점: 서버 기본값이 `HOST=0.0.0.0`에 인증 없음(`env.example`, 코드 기본값, README 경고로 확인). `HOST=127.0.0.1` 또는 `LIGHTRAG_API_KEY`/`AUTH_ACCOUNTS`+`TOKEN_SECRET`을 먼저 설정한다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- microsoft/graphrag는 실행하지 않고 문서만 읽었다: README가 "largely in maintenance mode"라고 밝히고, 구조 차이는 커뮤니티 보고서 단계의 유무다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Query modes compared, GraphRAG (docs-only), Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 그래프 RAG를 가장 적은 준비물로 만져 볼 수 있지만, 그래프는 추출 모델만큼만 좋다. 로컬 `qwen3:8b`가 뽑은 그래프를 거친 답은 `naive` 벡터 검색보다 자주 틀렸다(질문 3개, 1회). 같은 결론을 [[cognee]]에서도 봤다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (판정) 큰 모델을 붙이기 전에 자기 문서 몇 편으로 `naive`와 `mix`를 먼저 견준다: `/query`의 `mode`만 바꾸면 되고, 이번 실험은 색인 포함 약 35분이었다(1회). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (판정) (문서 기준) README는 로컬 추출 모델로 Qwen3-30B-A3B를 "합리적인 하한선"으로 든다. 8B 결과를 도구의 한계로 읽지 않는다. 다만 이름이 글자 그대로 같아야 노드가 합쳐지는 것은 모델과 무관하다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (판정) 코딩 에이전트 세션 기억으로는 맞지 않는다: 훅·MCP 서버가 없고 넣을 때마다 LLM을 길게 부른다. 세션 기억은 [[engram]]·[[mempalace]], 구절 검색은 [[qmd]], 바뀌는 사실은 [[graphiti]]. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (판정) install_risk medium: 기본 바인딩 `0.0.0.0`·인증 없음(끌 수 있음, README가 경고), 빠진 LLM 클라이언트 패키지를 실행 중에 `pipmaster`로 pip 설치 시도, `NATIVE_MD_IMAGE_DOWNLOAD_ENABLED=true`가 템플릿 기본. 주의점은 [[cautions-medium-2]] 221·228·229번, [[cautions-low-2]] 478번. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## What it is

- 색인: 조각마다 LLM이 엔티티·관계를 JSON으로 뽑고(`ENTITY_EXTRACTION_USE_JSON=true`가 템플릿 값) gleaning을 1회 더 한다(`DEFAULT_MAX_GLEANING = 1`). 같은 이름의 엔티티는 한 노드로 합쳐지고 설명이 8개 넘게 쌓이면 LLM이 요약한다(`FORCE_LLM_SUMMARY_ON_MERGE` 기본 8). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 저장소 네 종류: KV(조각·LLM 캐시), 벡터(조각·엔티티·관계), 그래프, 문서 상태. 기본값은 `JsonKVStorage`, `NanoVectorDBStorage`, `NetworkXStorage`, `JsonDocStatusStorage`로 모두 파일이다. (문서 기준) README는 기본 저장소가 메모리에 통째로 올라가 "not for production"이라 하고 PostgreSQL을 권한다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 검색 모드 다섯: `naive`(조각 벡터만), `local`(엔티티에서 출발), `global`(관계에서 출발), `hybrid`(local + global), `mix`(hybrid + 조각, 기본값). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- LLM 역할 넷(EXTRACT, QUERY, KEYWORD, VLM)에 서로 다른 모델을 줄 수 있다(문서 기준, `docs/RoleSpecificLLMConfiguration.md`). 이번에는 넷 모두 `qwen3:8b`. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- RAG-Anything: LightRAG README 2026.05 소식에 "Merge RagAnything into LightRAG"가 있고 v1.5부터 멀티모달(MinerU/Docling) 파싱이 파이프라인에 들어왔다. HKUDS/RAG-Anything 저장소는 보관되지 않았고 2026-12-03에도 push가 있었다(스타 25,404). was "RAG-Anything은 2026-05부터 LightRAG에 합쳐짐" until 2026-12-04, per 2026-12-04-lightrag: 기능이 들어온 것이고 저장소는 남아 있다. 멀티모달 파싱은 실행하지 않았다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 .venv` → `uv pip install --python .venv/bin/python "lightrag-hku[api]"`(패키지 132개, 가상환경 344MB, PyPI 휠에 빌드된 WebUI 포함). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- Ollama를 쓰려면 `uv pip install "ollama>=0.5.4,<1.0.0"`을 더한다. `api` extra에는 없고 `offline-llm` extra에 있다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 설정: `env.example`을 `.env`로 복사해 `HOST=127.0.0.1`, `PORT`, `LLM_BINDING=ollama`, `LLM_BINDING_HOST`, `LLM_MODEL=qwen3:8b`, `OLLAMA_LLM_THINK=false`, `EMBEDDING_BINDING=ollama`, `EMBEDDING_MODEL=bge-m3`, `EMBEDDING_DIM=1024`, `SUMMARY_LANGUAGE=Korean`, `MAX_ASYNC_LLM=1`, `LLM_TIMEOUT=600`, `WORKING_DIR`, `INPUT_DIR`을 고쳤다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 실행: `.env`가 있는 폴더에서 `lightrag-server`. WebUI는 `/webui`, API 문서는 `/docs`. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 색인: `curl -X POST 127.0.0.1:37925/documents/upload -F "file=@corpus/graphiti.md;type=text/markdown"`, 진행은 `GET /documents/pipeline_status`, `GET /documents/status_counts`. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 질의: `POST /query`에 `{"query": "...", "mode": "naive|local|global|hybrid|mix", "include_references": true}`. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Observed results

- 첫 시작 실패: `LLM_BINDING=ollama`에서 `pipmaster`가 `python -m pip install --upgrade ollama`를 시도했고 uv 가상환경에 pip이 없어 `ModuleNotFoundError: No module named 'ollama'`로 죽었다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 첫 색인 실패: 템플릿 값 `MAX_ASYNC_LLM=4`로 문서 4편을 올리자 8분 뒤 3편이 `extract LLM func: Worker execution timeout after 480s`로 실패했다. 그 사이 끝난 LLM 호출은 1번(입력 3,395·출력 2,702토큰, 181초). 공용 Ollama를 다른 작업과 나눠 쓰던 때다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 두 번째 색인(`MAX_ASYNC_LLM=1`, `LLM_TIMEOUT=600`, 전용 Ollama, 문서 3편): 실패 0, LLM 12번 중 긴 호출 7번은 90~296초, 짧은 5번은 4~12초. 조각별 추출 수는 46 Ent + 41 Rel, 28 + 22, 15 + 14, 37 + 23, 20 + 23, 43 + 51. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 그래프 타입 분포: concept 60, artifact 43, UNKNOWN 26, method 20, data 11, organization 10, location 7, content 6, event 6, person 5, language 2. Graphiti·Engram은 `content`, Cognee와 `haiku`는 `organization`으로 분류됐다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 두 문서 이상에 걸친 노드는 7개: `qwen3:8b`, `Fieldbook`, `토큰`, `127.0.0.1`, `nomic-embed-text`, `SQLite`, `Claude Code 플러그인`. 차수 상위는 Graphiti 41, Engram 19, Cognee 14. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 틀린 관계 예: "Engram은 TanStack Query를 사용해 상태를 저장"(예시 기억의 내용을 도구 구조로 읽음), "cognee는 qwen3:8b가 그래프 추출 기능을 가지지 않음을 경고". 검색어 예시 `갱신했다`, `장바구니가`, `접근성은`도 노드가 됐다. [[korean-search]] [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 설명과 관계 문장은 `SUMMARY_LANGUAGE=Korean` 설정대로 한국어로 써졌다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- WebUI Knowledge Graph 탭: 노드 검색, 설명·출처 파일·이웃 패널, 이름·설명·타입 편집, 노드 합치기, 범례. 추출 결과 검수에 쓸 만했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Query modes compared

- 자료와 조건: Fieldbook의 Graphiti·Cognee·Engram 글 요약 부분, 질문 3개 × 5모드 = 15회, 로컬 `qwen3:8b`, 리랭커 없음, 1회씩. 답은 원문과 대조했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- Q1 "Engram은 기억을 어디에 저장하고 어떻게 검색하나": 다섯 모드 모두 `~/.engram/engram.db`와 FTS5 trigram을 맞혔다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- Q2 "qwen3:8b의 생각 모드로 문제가 난 도구와 해결법"(정답: Graphiti는 `reasoning_effort="none"`, Cognee는 `LLM_ARGS={"think":false}`): `naive`만 Graphiti의 해결법을 맞혔다. `local`·`hybrid`·`mix`는 Cognee의 `LLM_ARGS`를 Graphiti의 해결법으로 적고 MCP 서버 문제를 지어냈으며, `global`은 LLM을 쓰지 않는 Engram을 지목했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- Q3 "LLM 없이 쓰는 도구와 꼭 필요한 도구": `naive`는 Engram / Cognee·Graphiti로 나눴다(Cognee의 키 없는 GLiNER 길은 빠뜨림). `local`·`hybrid`·`mix`는 `검색`, `필터`, `127.0.0.1`, Jest 같은 엔티티를 도구처럼 나열했고 `mix`는 `qwen3:8b`를 임베딩 모델로 적었다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (추정) 원인: 그래프에서 `qwen3:8b` 노드가 Graphiti, Cognee, `LLM_ARGS`와 한꺼번에 이어져 있어 그래프 모드가 이웃을 한 묶음으로 가져오고 작은 모델이 섞어 쓴다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 평균 시간(질문 3개): naive 37.1초, global 50.7초, mix 63.0초, local 72.0초, hybrid 75.3초. LLM 호출은 naive 1번, 나머지 2번(키워드 추출 약 1초 + 답). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- WebUI Retrieval 탭에서 Mix로 Q1을 다시 물었을 때는 Graphiti 글의 "21~56ms", "무효가 된 사실", `SearchFilters`가 Engram의 설명에 섞였다(응답 62.1초, 1회). API로 물었을 때는 맞았던 질문이다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## GraphRAG (docs-only)

- microsoft/graphrag(MIT, 스타 36,834, 마지막 push 2026-12-01, 최신 릴리스 v3.3.0 2026-10-08)는 실행하지 않고 README와 docs만 읽었다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- README 원문: "This project is largely in maintenance mode, and won't be accepting new PRs or implementing new features. We'll perform bug fixes and dependency updates as appropriate, particularly to address CVEs as they arise." [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (문서 기준) 표준 색인은 엔티티·관계 추출과 요약, 선택적 claim 추출, 계층적 커뮤니티 탐지, 커뮤니티 보고서 작성, 임베딩 순서이고 결과는 Parquet 테이블이다. 문서는 그래프 추출이 색인 비용의 약 75%라고 추정한다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (문서 기준) 검색은 Local, Global(커뮤니티 보고서를 맵리듀스, "resource-intensive"), DRIFT, Basic. README는 "GraphRAG indexing can be an expensive operation"이라고 경고한다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (문서 기준) LightRAG README는 "does not rely on inefficient community reports or multi-hop reasoning"이라고 적는다. LightRAG에는 커뮤니티 단계가 없고 엔티티·관계 설명을 벡터로 찾는다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- LightRAG README의 평가 표(LightRAG가 NaiveRAG·RQ-RAG·HyDE·GraphRAG보다 우세)는 논문의 LLM 판정이고 재현하지 않았다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Limits and gotchas

- 로컬 Ollama는 요청을 하나씩 처리하는데 LightRAG는 `MAX_ASYNC_LLM`개를 한꺼번에 보내고, 대기 시간도 타임아웃(설정값의 2배)에 들어간다. 로컬 모델 하나면 `MAX_ASYNC_LLM=1`부터 시작한다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 실패한 문서는 Documents 탭에 Failed로 뜨지만 이유는 `lightrag.log`에서 확인했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 엔티티는 이름이 글자 그대로 같아야 합쳐진다. 대소문자, 한글·영문 표기가 다르면 따로 서고, 합치기는 WebUI나 `/graph/entities/merge`로 직접 해야 한다(API는 호출하지 않음). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (문서 기준) `docs/LLMProviderOptions.md`: 생각 모드가 켜진 모델은 추출이 빈 결과로 끝날 수 있어 `EXTRACT_OLLAMA_LLM_THINK=false`를 권하지만, 생각을 끄면 일부 모델에서 추출 품질이 눈에 띄게 떨어진다고 적는다. 이번에는 전역 `OLLAMA_LLM_THINK=false`만 썼다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 서버를 끄자마자 `WORKING_DIR`을 비우면 종료 중인 서버가 메모리의 벡터를 다시 써 넣는다. 첫 실패 실험의 조각 2개가 `vdb_chunks.json`에 남아 `naive`·`mix` 참조에 섞였고, 지운 뒤 질의 15개를 다시 돌렸다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 임베딩 모델을 바꾸면 조각·엔티티·관계를 모두 다시 임베딩해야 한다(문서 기준, `lightrag-rebuild-vdb`). [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Security and privacy

- `env.example`은 `HOST=0.0.0.0`, 코드 기본값은 `get_env_value("HOST", "0.0.0.0")`(`lightrag/api/config.py`), `LIGHTRAG_API_KEY`와 `AUTH_ACCOUNTS`는 주석 처리돼 있다. README 경고: "binds to all interfaces (`HOST=0.0.0.0`) and ships with authentication off, so on a cloud host every endpoint is public — and spends your LLM quota." [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- `HOST=127.0.0.1`로 띄우면 시작 로그가 "No authentication is configured … only reachable from this machine"이라고 알리고, `lsof`에서도 `127.0.0.1:37925`만 열렸다. `/health`는 `"auth_mode":"disabled"`를 돌려줬다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 인증 없는 서버에는 문서 삭제(`DELETE /documents`), 그래프 편집, Ollama 호환 `/api/chat`·`/api/generate`가 열려 있다(OpenAPI 목록 확인, 삭제는 호출하지 않음). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 빠진 LLM 클라이언트 패키지를 `pipmaster`가 실행 중에 pip으로 설치하려 한다(`lightrag/llm/ollama.py`의 `pm.install("ollama")`, 다른 바인딩 파일에도 같은 코드). pip이 있는 환경이면 묻지 않고 설치된다(추정: pip 있는 환경에서는 실행하지 않음). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- `NATIVE_MD_IMAGE_DOWNLOAD_ENABLED=true`가 템플릿 기본이라 마크다운 속 원격 이미지를 서버가 내려받는다. 끄고 실행했다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 텔레메트리 코드는 찾지 못했다(`telemetry|posthog|sentry_sdk|scarf` 검색). Langfuse 연동은 키를 넣어야 켜진다(`env.example`에서 주석). 첫 시작 때 tiktoken 인코딩 파일 3.4MB를 내려받는다(`TIKTOKEN_CACHE_DIR`). [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Use cases

- (해 봄) 추출 결과 검수: 문서 몇 편을 넣고 Knowledge Graph 탭에서 어떤 모델·설정이 무엇을 엔티티로 보는지 확인. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (해 봄) 같은 색인에서 `mode`만 바꿔 벡터 검색과 그래프 검색의 답을 나란히 비교. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (아이디어) 레거시 화면 명세·API 문서에서 화면과 공통 모듈의 의존 관계 뽑기. 이름 표기 통일 전처리와 큰 추출 모델이 먼저다. [[legacy-modernization]] [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- (아이디어) 인증을 켜고 PostgreSQL 저장소와 호스팅 LLM을 붙인 팀 문서 질의 서버(README 권장 구성, 키 필요로 미실행). [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## Related

- [[cognee]], [[graphiti]], [[qmd]], [[engram]], [[mempalace]], [[agent-memory]], [[hybrid-search]], [[korean-search]], [[embeddings]]. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
