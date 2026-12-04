---
name: leann
description: LEANN(StarTrail-org/LEANN). 조각 임베딩을 색인에서 지우고 가지친 이웃 그래프만 남긴 뒤 검색할 때 다시 임베딩하는 로컬 벡터 색인과 CLI·MCP 서버. "저장 97% 절감" 주장을 같은 모델의 임베딩 저장 기준선과 견준 크기·색인 시간·검색 지연·정답률, 기본 설정에서 검색이 20초 걸리는 원인과 `HF_HUB_OFFLINE=1`, 한국어 질문과 임베딩 모델, `leann ask`(Ollama), `leann_mcp`를 볼 때 읽는다.
aliases: ["leann", "LEANN", "린", "StarTrail-org/LEANN", "leann-core", "leann_mcp", "leann build", "leann search", "leann ask", "leann serve", "leann daemon", "LeannSearcher", "LeannBuilder", "HF_HUB_OFFLINE", "--no-recompute", "--compact", "임베딩 재계산", "가장 작은 벡터 색인"]
metadata:
  type: tool
  repo: StarTrail-org/LEANN
  homepage: https://github.com/StarTrail-org/LEANN
  license: MIT
  tags: [AI, 로컬 검색, RAG, MCP, 로컬 LLM]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-leann]
  goals: [context-cost, mcp-integration]
  use_when: "조각이 수십만 개를 넘고 디스크가 빠듯해 임베딩을 저장하기 어려울 때. 벡터 색인 파일이 임베딩 저장 기준선보다 84.9%(384차원 기본값)~93%대(`--compact` 또는 1024차원) 작았다(1회). `HF_HUB_OFFLINE=1`과 다국어 sentence-transformers 모델을 같이 쓴다."
  avoid_when: "문서 몇천 개 규모(조각 6만 7천 개에서 임베딩 전수 비교가 4.7ms인데 LEANN은 2.0초), 한국어 문서를 기본 모델로 찾을 때(한국어 질문 6개 중 1위 0개), 임베딩을 Ollama로 돌릴 때(질문당 27~72초), 식별자·오류 코드 위주 검색, MCP `leann_build`로 작은 색인을 기대할 때(IVF라 임베딩이 남음)."
  install_risk: medium
  cost: "설치 5.35초(uv 캐시 있음, 패키지 137개, 가상환경 1.4GB), 색인 215초(위키 9.7MB → 조각 67,223개, 87MB 모델 받기 포함), 색인 폴더 121.7MB, 검색 기본 20.4초·`HF_HUB_OFFLINE=1`로 2.0초, 데몬당 메모리 650~700MB(1회)"
  evidence: one-run
---

## Current picture

- LEANN은 색인할 때 모든 조각의 임베딩을 계산해 HNSW 그래프를 만든 뒤 임베딩을 지우고, 검색할 때 그래프에서 만나는 조각의 원문을 다시 읽어 임베딩을 그 자리에서 계산하는 로컬 벡터 색인이다. README는 "97% less storage"를 내세운다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 써 본 것은 PyPI `leann` 0.3.9(leann-core 0.3.9), 클론 74823cd, MIT, 스타 13,856. Apple M5 Pro 48GB, macOS 26.6, Python 3.12, 가짜 HOME. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 직접 해 본 것: Fieldbook 위키 마크다운 526개(9.7MB)와 합성 FE 팀 문서 300개를 색인, 같은 조각·같은 모델로 임베딩 저장 기준선(float32 배열, FAISS HNSW Flat M=32)을 만들어 크기·색인 시간·검색 지연·질문 10개씩의 정답 비교, `leann ask`(로컬 qwen3:8b 3회), `leann_mcp` stdio 호출, `leann serve`, 증분 색인. 메일·iMessage·브라우저 기록·WeChat·ChatGPT/Claude 내보내기·Slack 커넥터, DiskANN, `leann react`, `claude mcp add`는 돌리지 않았다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 저장: 위키 조각 67,223개(384차원)에서 벡터 색인 파일이 기준선 121.5MB → 기본값 18.3MB(−84.9%) → `--compact` 8.1MB(−93.4%). 폴더 전체는 조각 원문 40.4MB와 BM25 색인 61.6MB가 그대로라 225.0MB → 121.7MB(−46%)였다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 검색 지연: 기본 설정에서 질문당 중앙값 20.4초. 임베딩 요청마다 `AutoConfig.from_pretrained()`가 Hugging Face Hub에 다녀오는 것이 원인이었고 `HF_HUB_OFFLINE=1`로 2.0초가 됐다. 같은 조각의 numpy 전수 비교는 4.7ms, FAISS HNSW는 0.13ms(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 정확도: 임베딩을 지워도 결과는 같았다(위키 질문 10개 중 9개에서 상위 5개가 전수 비교와 동일). 다만 기본 모델 `all-MiniLM-L6-v2`는 영어용이라 한국어 질문 6개 중 5위 안 3개·1위 0개였고, `intfloat/multilingual-e5-small`로 바꾸면 5위 안 4개였다(1회). [[korean-search]] [[embeddings]] [source: 2026-12-04-leann | as-of: 2026-12-04]
- 가장 중요한 주의점: 검색 때마다 임베딩 서버가 Hugging Face Hub에 접속한다(질문 내용은 아님, `HF_HUB_OFFLINE=1`로 끔). 색인의 `passages.jsonl`에 조각 원문이 평문으로 남는다. README의 Claude Code 연결은 전역 설치와 사용자 범위 등록이다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- README와 0.3.9 CLI가 다르다: 기본 임베딩 모델(README `facebook/contriever`, 실제 `sentence-transformers/all-MiniLM-L6-v2`), 압축 저장 기본값(README 켜짐, 실제 꺼짐), 옵션 이름(`--backend` → `--backend-name`), `leann watch`(README는 1회 확인, 실제는 30초마다 반복). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 문서 몇백~몇천 개를 에이전트에 물리는 용도는 [[qmd]]가 더 맞는다. 비교는 Verdict. [source: 2026-12-04-leann | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Storage, Build time, Search latency, Recall, Ask with Ollama, MCP server, HTTP server, Incremental update, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: "임베딩을 지워 벡터 색인을 줄인다"는 주장은 이 말뭉치에서도 맞았다(−84.9%, `--compact` −93.4%, 1024차원 bge-m3에서 −93.8%, 1회). 97%에 못 미친 것은 기본 모델이 384차원이라 지울 임베딩이 상대적으로 작기 때문으로 보인다(추정). [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) 줄어드는 것은 벡터 색인 파일뿐이다. 조각 원문(원본의 4배)과 끌 수 없는 BM25 색인이 남아 폴더 전체는 46% 줄었고 원본 9.7MB의 12배가 넘었다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) 조각 6만 7천 개 규모에서는 손해인 거래다: 임베딩 103MB를 아끼는 대신 검색이 0.13ms(FAISS HNSW)·4.7ms(전수 비교)에서 2.0초가 된다(`HF_HUB_OFFLINE=1`, 1회). 임베딩이 디스크에 안 들어갈 만큼 클 때만 의미가 있다. 그 규모는 재지 못했다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) 기본 설정 그대로는 쓰기 어렵다: 검색 20.4초(1회). `HF_HUB_OFFLINE=1`이 사실상 필수인데 문서에 없다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) 한국어 문서에는 다국어 sentence-transformers 모델을 지정한다. Ollama 임베딩(`bge-m3`)은 다시 계산하는 색인에서 질문당 27~72초였다(조각 2,664개, 4회). [[korean-search]] [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) 문서 몇백 개를 MCP로 에이전트에 물리는 용도는 [[qmd]]가 낫다: qmd는 BM25와 벡터를 섞고 검색이 3초 안팎인데, LEANN의 `vector_weight` 하이브리드는 점수 눈금을 맞추지 않아 정답 표가 BM25와 같았다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- (판정) install_risk medium: 프로젝트 폴더 `.leann/`과 `~/.leann`, Hugging Face 캐시에만 쓰고 텔레메트리 코드는 찾지 못했다. 다만 가상환경 1.4GB, 검색마다 Hub 접속, 색인마다 15분 남는 650~700MB 데몬, README 연결 명령이 전역 설치(`uv tool install`)와 `claude mcp add --scope user`다. 주의점은 [[cautions-medium-2]] 230~233번, [[cautions-low-2]] 474~477번. [source: 2026-12-04-leann | as-of: 2026-12-04]

## What it is

- 구성: `leann` CLI(build, search, ask, react, watch, rebuild, daemon, warmup, list, remove, serve와 index-email·index-imessage·index-browser·index-calendar·index-wechat·index-chatgpt·index-claude·index-slack), 파이썬 API(`LeannBuilder`, `LeannSearcher`, `LeannChat`), MCP 서버 `leann_mcp`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 백엔드는 `--backend-name {hnsw,diskann,ivf}`이고 기본은 hnsw다. 임베딩은 `--embedding-mode {sentence-transformers,openai,mlx,ollama}`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- README에 따르면 핵심 기법은 그래프 기반 선택적 재계산과 이웃 많은 노드를 남기는 가지치기, CSR 압축 저장이다(논문 arXiv 2506.08276). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 색인은 실행한 폴더의 `.leann/indexes/<이름>/`에 생긴다: `documents.index`(그래프), `documents.leann.passages.jsonl`(조각 원문), `documents.leann.bm25.sqlite`(SQLite FTS5), `documents.leann.meta.json`. 프로젝트 목록은 `~/.leann/projects.json`, 데몬 상태는 `~/.leann/servers/`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- README의 저장 비교표(60M 조각 201GB → 6GB 등)와 ContextBench 결과(BM25 대비 초기 관련 코드 회수 2.1배)는 프로젝트 주장이고 재현하지 않았다. [source: 2026-12-04-leann | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python leann`. 패키지 137개(torch 2.15.0, transformers, llama-index, mlx 포함), 가상환경 1.4GB, 설치 스크립트 없음. macOS 휠은 15 이상(README). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 색인: `leann build wiki --docs ./corpus/wiki`. 옵션 `--compact`(작지만 읽기 전용), `--no-recompute`(임베딩 저장), `--embedding-model`, `--embedding-prompt-template`, `--query-prompt-template`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 다국어 모델: `leann build wiki-e5 --docs ./corpus/wiki --embedding-model intfloat/multilingual-e5-small --embedding-prompt-template "passage: " --query-prompt-template "query: "`(470MB 다운로드). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 검색: `HF_HUB_OFFLINE=1 leann search wiki "질문" --top-k 5 --show-metadata --non-interactive`. `--json`, `--complexity N`, `--no-daemon`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 답 생성: `leann ask <색인> "질문"`. 기본 `--llm ollama --model qwen3:8b --top-k 20`. [source: 2026-12-04-leann | as-of: 2026-12-04]
- MCP: `leann_mcp --base-dir <색인이 있는 프로젝트 폴더>`(stdio). README의 등록 명령은 `uv tool install leann-core --with leann` 뒤 `claude mcp add --scope user leann-server -- leann_mcp`(실행하지 않음). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 데몬 관리: `leann daemon status`, `leann daemon stop --all`. [source: 2026-12-04-leann | as-of: 2026-12-04]

## Storage

- 위키(조각 67,223개, all-MiniLM-L6-v2 384차원) 벡터 색인 파일: 임베딩 float32 배열 103,254,656바이트, FAISS HNSW Flat(M=32) 121,549,814, LEANN `--no-recompute` 121,549,815, LEANN 기본값 18,295,245, LEANN `--compact` 8,058,810(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 같은 색인의 공통 파일: `passages.jsonl` 40,390,115바이트(원본 9.7MB의 약 4배, 조각 179토큰에 겹침 128토큰), `bm25.sqlite` 61,571,072바이트. BM25 색인은 묻지 않고 만들어지며 0.3.9 `build`에 끄는 옵션이 없다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 폴더 합계: 임베딩 저장 225.0MB, 기본값 121.7MB, `--compact` 111.5MB(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 다른 설정: multilingual-e5-small(조각 41,224개) 74,540,866 → 11,220,761바이트(−84.9%), 합성 MiniLM(3,708개) 6,702,130 → 1,006,601(−85.0%), 합성 bge-m3 1024차원(2,664개) 11,635,138 → 723,353(−93.8%)(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]

## Build time

- 위키 색인 215.3초(첫 실행, 87MB 모델 다운로드 포함, 최대 상주 메모리 1.57GB), `--compact` 169.4초, `--no-recompute` 134.5초(1회씩). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 기준선: 같은 조각 임베딩 134.2초 + FAISS HNSW 구축 1.1초. 색인 시간은 임베딩 계산이 대부분이라 LEANN과 차이가 없다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 합성 300개(조각 3,708개) 12.2초. Ollama `bge-m3`로는 조각 2,664개에 118.7초. multilingual-e5-small 위키 232.4초(470MB 다운로드 포함)(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]

## Search latency

- 기본 설정(위키): 파이썬 API로 프로세스를 띄워 둔 채 질문 10개×3회 중앙값 20.4초(첫 질문 24.7초, 최대 27.5초). CLI 벽시계 26.4초, `--complexity 32` 14.3초, `--complexity 16` 9.5초. 조각 3,708개인 합성 색인도 17.6초(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 원인: 질문 하나에 임베딩 요청 66회(다시 계산한 조각 522개, 합성 색인), 요청마다 `compute_embeddings_sentence_transformers`의 `_assert_remote_code_available()`가 `AutoConfig.from_pretrained(model_name)`을 불러 약 0.25초(66회 합 16.7초)를 썼다. 임베딩 서버 프로세스에 외부 443 연결이 열려 있었다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- `HF_HUB_OFFLINE=1`: 위키 중앙값 2.0초(최대 6.0초), CLI 벽시계 3.4~4.9초, 합성 색인 0.7~1.3초(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- `--no-recompute` 색인: CLI 벽시계 3.2초(프로세스 시작이 대부분). 기준선 numpy 전수 비교 4.7ms, FAISS HNSW Flat 0.13ms, LEANN BM25(`vector_weight=0.0`) 4.8ms(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- Ollama 임베딩(`--embedding-mode ollama --embedding-model bge-m3`)으로 다시 계산하면 조각 2,664개 색인에서 질문당 26.7~71.9초(4회 측정 뒤 중단). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 검색하면 색인마다 임베딩 서버 데몬이 남는다: 127.0.0.1의 5557번부터 포트를 하나씩, 상주 메모리 650~700MB, 유휴 TTL 900초. CLI에는 포트 옵션이 없고 파이썬 API의 `expected_zmq_port=37927`을 줘도 5557로 떴다. [source: 2026-12-04-leann | as-of: 2026-12-04]

## Recall

- 위키 질문 10개(한국어 6, 영어 3, 식별자 1), 5위 안에 정답 문서: MiniLM 벡터 4·전수 비교 5·BM25 5, multilingual-e5-small 벡터 6·전수 비교 7(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- LEANN 상위 5개와 전수 비교 상위 5개의 겹침: MiniLM 위키 평균 4.5/5(9개 질문 5/5, `LadybugAdapter` 0/5), e5-small 평균 3.6/5(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 합성 질문 10개: MiniLM 벡터 2(한국어가 낀 7개 모두 실패)·전수 비교 3·BM25 7, bge-m3 벡터 4·전수 비교 8(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- bge-m3에서 벡터 4 대 전수 비교 8의 차이는 임베딩 삭제 탓이 아니다: 임베딩을 저장한 FAISS HNSW도 efSearch 64에서 4, 512에서 7이었고 LEANN도 `complexity` 256에서 6, 512에서 7이었다. 비슷한 조각이 많은 말뭉치에서 그래프 탐색 폭이 모자란 것이다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 탐색 폭을 올리면 다시 계산이 늘어난다: 합성 MiniLM 색인 중앙값 `complexity` 64에서 0.7초, 256에서 1.6초, 512에서 2.6초(`HF_HUB_OFFLINE=1`, 1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 식별자 `ERR_GRID_4012`, `LadybugAdapter`는 벡터 검색이 놓치고 BM25가 1위로 찾았다. `vector_weight=0.5`는 벡터 점수(0~1)와 BM25 점수(10 이상)를 그대로 더해 정답 표가 BM25와 같았다. CLI `search`에는 가중치 옵션이 없다(1회). [[hybrid-search]] [source: 2026-12-04-leann | as-of: 2026-12-04]

## Ask with Ollama

- `leann ask`는 기본이 Ollama `qwen3:8b`이고 Qwen 모델에는 프롬프트 끝에 `/no_think`를 붙인다(코드 확인). 로컬 qwen3:8b로 3회: 19.9초, 15.3초, 25.4초. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 영어 질문 "Which library replaced moment.js and why?"는 date-fns와 67 kB·maintenance mode를 맞혔지만 문서에 없는 세 번째 이유("Modern Features")를 보탰다. 답에 출처 파일이 붙지 않는다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 검색이 정답 조각을 못 가져온 한국어 질문(MiniLM 색인)에는 "제공된 컨텍스트에 명시되지 않았습니다"라고 답했다. e5-small 위키 색인의 MSW 질문은 MSW를 짚었다(1회씩). [source: 2026-12-04-leann | as-of: 2026-12-04]

## MCP server

- `leann_mcp`는 429줄짜리 stdio JSON-RPC 서버로 요청마다 `python -m leann` CLI를 새 프로세스로 띄운다. initialize 응답의 protocolVersion은 `2024-11-05`, serverInfo `leann-mcp` 2.0.0. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 도구 4개: `leann_search`, `leann_list`, `leann_build`, `leann_status`. tools/list 스키마 2,644바이트. [source: 2026-12-04-leann | as-of: 2026-12-04]
- `leann_search` 응답 1.5~4.5초, 1.5~2KB(top_k 3). 결과에 파일 절대 경로가 실린다. 없는 색인은 "Search failed: …" 글이 정상 응답으로 오고 `isError`가 없다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- `leann_build`의 기본 백엔드는 CLI와 달리 `ivf`다. ADR 60개(조각 211개)를 MCP로 색인하니 `documents.index`가 483,707바이트로 임베딩 원본 크기 324,096바이트보다 컸다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 에이전트에 등록하지 않고 스크립트(`work/leann/scripts/mcp_drive.py`)로만 호출했다. [[mcp]] [source: 2026-12-04-leann | as-of: 2026-12-04]

## HTTP server

- `leann serve --host 127.0.0.1 --port 37927`은 `fastapi`와 `uvicorn`을 따로 설치해야 뜬다. 경로는 `/health`, `/indexes`, `POST /indexes/{이름}/search`. 기본 바인딩 127.0.0.1, 인증 없음. 첫 검색 3.7초, 두 번째 0.56초(합성 색인, 1회). [source: 2026-12-04-leann | as-of: 2026-12-04]

## Incremental update

- 파일 하나를 더하고 같은 `leann build`를 다시 돌리면 `Changes: +1 added`, 조각 2개만 추가되고 11.8초가 걸렸다. `--compact` 색인은 읽기 전용이라 증분 갱신이 안 된다(`--help`). [source: 2026-12-04-leann | as-of: 2026-12-04]
- `leann watch <색인>`은 30초마다 확인하며 계속 떠 있다. 한 번만 보려면 `--once`, 다시 만들지 않으려면 `--dry-run`. [source: 2026-12-04-leann | as-of: 2026-12-04]

## Limits and gotchas

- 기본 조각 설정(256토큰 + 겹침 128)에서 MiniLM은 최대 256토큰이라 조각이 179토큰으로 줄고 겹침은 그대로여서, 9.7MB가 조각 67,223개·원문 40.4MB가 됐다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 기준선 스크립트에서 pip `faiss-cpu`와 LEANN을 한 프로세스에 같이 올리면 세그폴트(exit 139)가 났다. FAISS 기준선은 따로 띄운 프로세스에서 쟀다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 측정은 모두 맥 한 대, 색인마다 1회, 질문 10개씩이다. 정답률 숫자는 방향만 본다. [source: 2026-12-04-leann | as-of: 2026-12-04]

## Security and privacy

- 패키지에서 텔레메트리 코드(posthog, sentry, analytics 등)는 찾지 못했다. README도 "zero telemetry"라고 적는다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 검색·색인 중 임베딩 서버가 huggingface.co에 모델 설정을 확인하러 접속한다. `HF_HUB_OFFLINE=1`로 끈다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- `passages.jsonl`에 조각 원문과 파일 절대 경로가 평문으로 남는다. 임베딩은 지워져도 원문은 남으므로 `.leann/`을 저장소에 올리지 않는다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- (문서 기준) `leann index-email`, `index-imessage`, `index-browser`는 터미널에 전체 디스크 접근 권한을 요구한다. 돌리지 않았다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- `ask`의 기본 LLM은 로컬 Ollama지만 `--llm openai|anthropic|litellm|…`을 주면 검색된 조각이 그 서비스로 나간다(`--help`). [source: 2026-12-04-leann | as-of: 2026-12-04]

## Use cases

- (아이디어) 수십만 조각 이상의 개인 자료를 작은 디스크에 색인: `--compact` + 다국어 sentence-transformers 모델 + `HF_HUB_OFFLINE=1`. 그 규모의 검색 시간은 재지 못했다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 프로젝트 문서를 MCP로 에이전트에 연결: 스크립트 호출까지 해 봤다. 몇백 개 규모면 [[qmd]]가 맞다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]]에서 옛 화면 명세·회의록 검색: 한국어라 다국어 모델이 필수고 화면 ID·오류 코드는 BM25로 묻는다. [source: 2026-12-04-leann | as-of: 2026-12-04]
- 임베딩 모델 비교 실험대: `passages.jsonl`의 조각으로 다른 모델 기준선을 만들어 견줬다(`work/leann/scripts/eval.py`). [source: 2026-12-04-leann | as-of: 2026-12-04]

## Related

- [[qmd]]: 마크다운을 SQLite 하나에 색인하는 로컬 하이브리드 검색. 작은 문서 더미에는 이쪽. [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[embeddings]], [[hybrid-search]], [[korean-search]]: 임베딩 모델 선택과 한국어 검색. [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[mempalace]], [[mem0]]: 대화 기억 쪽 도구. LEANN은 기억 추출 없이 문서 조각을 찾는 색인이다. [source: 2026-12-04-leann | as-of: 2026-12-04]
