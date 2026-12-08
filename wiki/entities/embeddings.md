---
name: embeddings
description: 임베딩. 문장을 벡터로 바꿔 뜻으로 검색하게 하는 모델과 그 결과 벡터. qmd의 기본·한국어 임베딩 모델과 크기, chunk 설정, 모델 교체 때 재임베딩, modern-web-guidance의 미리 계산한 벡터, 메모리 도구의 임베딩 교체 결과(mem0의 `nomic-embed-text` 대 `bge-m3` 등)를 볼 때 읽는다. 임베딩을 저장하지 않는 색인(leann)의 저장 기준값·절감률과 bge-m3 색인 시간·적중(vectorless-search)도 있다.
aliases: ["임베딩", "embedding", "embeddings", "벡터", "임베딩 모델", "embeddinggemma-300M", "Qwen3-Embedding-0.6B", "chunk", "Gemini 임베딩", "qmd embed", "nomic-embed-text", "bge-m3"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [로컬 검색, AI]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-qmd, 2026-12-01-modern-web-guidance-src, 2026-12-04-mempalace, 2026-12-04-ai-memory, 2026-12-04-mem0, 2026-12-04-openviking, 2026-12-04-hindsight, 2026-12-04-leann, 2026-12-04-vectorless-search, 2026-12-08-supermemory]
---

## Current picture

- [[qmd]] 기본 임베딩 모델은 embeddinggemma-300M-Q8_0(318MB)이고 영어 위주다. 한국어·중국어·일본어에는 README가 Qwen3-Embedding-0.6B(610MB)를 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[qmd]]는 문서를 900토큰, 15% 겹침으로 나눠 임베딩한다. 영어 문서 22개가 351 chunk가 됐고 Metal GPU에서 7초였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 임베딩 모델을 바꾸면 기존 벡터와 호환되지 않아 전부 다시 만들어야 한다(`qmd embed -f`). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- Qwen3-Embedding으로 바꾼 별도 인덱스는 질문 3개 중 하나에서만 1위가 바뀌었다(정답이 1위로). 다른 한 질문은 2위만 달랐다. 문서 4개짜리 참고용 시험이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[modern-web-guidance]]는 가이드 조각 2,125개의 Gemini 임베딩을 패키지에 미리 넣어 두어 실행 때 API 키가 필요 없다. 벡터 갱신 파이프라인은 API 키가 필요해 다루지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- CONFLICT: 2026-12-01-qmd, 2026-12-01 says qmd 기본 모델 embeddinggemma-300M-Q8_0은 영어 위주이고 한국어에는 README가 Qwen3-Embedding을 권한다; 2026-12-04-mempalace, 2026-12-04 says [[mempalace]]의 `embeddinggemma`는 다국어 모델이고 한국어로 바꿔 말한 질의 6개가 모두 3위 안이었다(영어 전용 `minilm`은 3개). 양자화·실행 환경·시험 자료가 달라 같은 조건 비교는 아니다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 2026-12-04 메모리 플랫폼 묶음: Ollama `nomic-embed-text`는 한국어 질의에서 뜻보다 글자를 따랐고 `bge-m3`는 통했다([[mem0]] 한국어 질의 7개 1위 0개 대 6개, 1회). 같은 방향의 결과가 [[openviking]](기본 `bge-small-zh-v1.5-f16` 1위 4/12 → `bge-m3` 12/12)과 [[hindsight]](`BAAI/bge-small-en-v1.5` semantic 6등 → 다국어 MiniLM 2등)에도 있다(각 1회). 자세한 것은 [[korean-search]]. [source: 2026-12-04-mem0 | as-of: 2026-12-04] [source: 2026-12-04-openviking | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04]

다른 섹션: qmd, modern-web-guidance, Memory tools, Related.

## qmd

- qmd 기본 임베딩 모델은 embeddinggemma-300M-Q8_0(318MB)이고 영어 위주다. 한국어·중국어·일본어에는 Qwen3-Embedding-0.6B(610MB)를 README가 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd에서 임베딩 모델을 바꾸면 기존 벡터와 호환되지 않아 `qmd embed -f`로 전부 다시 만들어야 한다. 별도 인덱스는 `qmd --index ko ...`와 설정 `models.embed`로 둔다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd는 문서를 900토큰, 15% 겹침의 chunk로 나눈다. 22개 문서가 351 chunk가 됐고 Metal GPU에서 7초 걸렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 설정 예(`xdg-config/qmd/ko.yml`): `models:` 아래 `embed: hf:Qwen/Qwen3-Embedding-0.6B-GGUF/Qwen3-Embedding-0.6B-Q8_0.gguf`. 실행은 `qmd --index ko update && qmd --index ko embed`였고 모델 다운로드를 포함해 244초 걸렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 두 모델 비교는 `vec:` 한 줄과 `--no-rerank`로 확장·재정렬을 빼고 했다. 점수는 늘 1위 1.00, 2위 0.50이라 순위만 의미가 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 인덱스 크기는 영어 코퍼스 `index.sqlite` 8.3MB, Qwen3 인덱스 `ko.sqlite` 4.4MB였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 원격 임베딩(OpenAI 호환 서버)은 서버와 키가 필요해 해 보지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## modern-web-guidance

- 가이드를 2,125개 조각으로 나누고 각 조각 앞에 가이드 제목·분야·feature ID를 붙여 Gemini 임베딩으로 미리 벡터를 만들어 패키지에 넣어 뒀다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의는 2만 9천 단어짜리 단어 벡터 표로 그 자리에서 벡터로 바꾼다(약 30µs). 단어 표가 영어 기준이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드 작성·평가 파이프라인(`gd dev`, Gemini 임베딩 갱신)은 API 키가 필요해 다루지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Memory tools

- [[mempalace]]: 기본 `minilm`(all-MiniLM-L6-v2, 영어 전용)은 ChromaDB 저장소에서 79.3MB를 받고, `embeddinggemma`(다국어)는 실행 때 Hugging Face에서 받아 캐시가 315MB다. 질의 18개(한국어 14개) 3위 안은 14/18 대 18/18이었다(drawer 12개, 1회). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[ai-memory]]: 임베딩은 서버 프로세스 안에서 돈다(문서: candle, 384차원). 기본 all-MiniLM-L6-v2는 87MB, multilingual-e5-small은 465MB이고, 모델을 바꾸면 저장된 벡터가 무시되고 시작 때 backfill이 다시 임베딩했다(15페이지 830ms). 바꿔 말한 한국어 질의 12개의 1위 적중은 FTS만 5, MiniLM 5, e5 7이었다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- Ollama `nomic-embed-text`(274MB, 768차원)는 한국어 질의에서 뜻보다 글자를 따랐다: [[mem0]]의 영어 기억 23개와 한국어 문장 1개 가운데 한국어 문장이 한국어 질의 7개 모두에서 3위 안이었다(벡터만, 1회). `bge-m3`(1.2GB, 1024차원)는 같은 질의 7개 중 6개를 1위로 맞혔다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

- [[supermemory]] 셀프 호스팅 서버의 기본 임베딩은 서버 안 ONNX `Xenova/bge-base-en-v1.5`(768차원, 영어 전용)이고 첫 사용 때 Hugging Face에서 106MB를 137초에 받았다. 인터넷 없는 빈 저장소에서는 모델을 못 받아 문서가 `queued`에 멈추고 검색이 500이었다. `SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible`로 Ollama `bge-m3`(1024차원)를 붙이니 한국어 1위가 2개에서 5~6개(7개 중)로 올랐다(1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
## RAG and vector index tools

- [[leann]]은 임베딩을 저장하지 않고 검색 때 다시 계산한다. 절감률은 차원에 비례한다: 384차원에서 벡터 색인 −84.9%, 1024차원(bge-m3)에서 −93.8%(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- 임베딩 저장 비용의 기준값: 조각 67,223개 × 384차원 float32 = 103,254,656바이트, FAISS HNSW Flat(M=32)으로는 121,549,814바이트. 이 크기에서 numpy 전수 비교가 4.7ms였다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- `bge-m3`(Ollama 0.32.5, 566.70M F16, 1,024차원)로 6,019조각(6,402,534자)을 임베딩하는 데 411.6초가 걸렸다(초당 15조각쯤, 배치 16, 다른 작업과 같이 쓰는 Ollama, Apple M5 Pro, 1회). 벡터 파일은 float32 `.npy` 24.7MB. [[vectorless-search]] [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 같은 코퍼스에서 `bge-m3`는 12문항 중 상위 3개 9개·상위 1개 8개였고, 식별자에 한국어를 붙인 질문 하나에서 9위로 밀렸다(1회). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Related

- [[qmd]] — 로컬 GGUF 임베딩 모델을 받아 쓰는 검색 CLI.
- [[modern-web-guidance]] — 미리 계산한 벡터를 패키지에 싣는 가이드 검색.
- [[hybrid-search]] — 벡터 점수를 키워드 점수와 합치는 방식.
- [[korean-search]] — 한국어용 임베딩 교체 결과.
- [[mempalace]], [[ai-memory]] — 로컬 임베딩 모델을 고르는 메모리 도구(영어 전용 대 다국어).
- [[leann]] — 임베딩을 저장하지 않고 검색 때 다시 계산하는 벡터 색인(저장 기준값과 절감률).
- [[vectorless-search]] — 같은 코퍼스에서 `bge-m3` 벡터와 키워드 방식을 잰 비교.
