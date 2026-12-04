---
name: hybrid-search
description: 하이브리드 검색. 키워드(BM25) 결과와 벡터(의미) 결과를 합쳐(RRF 등) 순위를 매기는 검색 방식. qmd, modern-web-guidance, agentmemory(BM25 + 벡터 + 그래프 매칭)와 2026-12-04 메모리 묶음의 claude-mem(FTS5 + Chroma), mempalace(코사인 + BM25), ai-memory(FTS5·엔티티·그래프·벡터 RRF), 메모리 플랫폼 묶음의 hindsight(검색기 넷 RRF + 재정렬, trace), graphiti(BM25 + 코사인 RRF), cognee(`HYBRID_COMPLETION`), mem0(RRF가 아닌 가산식)가 이 방식을 어떻게 쓰는지, 키워드·벡터·하이브리드 중 무엇을 고를지, 질의 확장이 왜 빗나가는지 볼 때 읽는다.
aliases: ["하이브리드 검색", "hybrid search", "BM25", "FTS5", "RRF", "Reciprocal Rank Fusion", "벡터 검색", "vector search", "의미 검색", "semantic search", "재정렬", "rerank", "reranker", "질의 확장", "query expansion", "구조화 질의", "lex:", "vec:", "hyde:", "그래프 매칭", "동의어 확장", "compact 검색", "memory_smart_search"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [로컬 검색, AI]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-qmd, 2026-12-01-modern-web-guidance-src, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-ai-memory, 2026-12-04-mem0, 2026-12-04-hindsight, 2026-12-04-cognee, 2026-12-04-graphiti]
---

## Current picture

- 위키의 세 도구가 키워드(BM25)와 벡터 결과를 RRF로 합치는 하이브리드 검색을 쓴다(was 두 until 2026-12-01, per 2026-12-01-agentmemory): [[qmd]](로컬 GGUF 모델, 재정렬까지), [[modern-web-guidance]](미리 계산한 벡터, 상위 10개), [[agentmemory]](BM25 + 선택 벡터 + 그래프 매칭, README상 RRF k=60). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[qmd]]에서 `search`(BM25)는 0.2초, `vsearch`(벡터)는 2.5초, `query`(하이브리드와 재정렬)는 3초 안팎이었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 정확한 이름·코드 심볼·에러 문구는 키워드, 기억나는 대로 묻는 질문은 하이브리드가 나았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 하이브리드는 1위와 나머지를 크게 벌렸다("render UI from agent JSON"에서 1.00, 0.59, 0.28). 키워드는 0.43, 0.42, 0.41로 붙었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 질의 확장(작은 LLM이 질문을 `lex:`/`vec:`/`hyde:`로 다시 쓰기)이 빗나감의 원인이 될 수 있고, 질의를 직접 나눠 쓰면 건너뛴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[modern-web-guidance]] 검색은 영어만 받고, 웹과 무관한 질의에도 10개를 돌려줘 `description`을 읽고 걸러야 한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

한국어 질의에서의 차이는 [[korean-search]], 임베딩 모델은 [[embeddings]]에 있다.
- [[agentmemory]] 키 없는 모드에서는 BM25만 돌았고, 그래프가 생기자 그래프 매칭 점수가 더해져 1을 넘는 점수(1.02)가 나왔다. 점수는 1.00, 0.98, 0.97처럼 순위를 바꾼 값이라 크기로 관련도를 판단하기 어렵다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentsview]] 웹 검색은 전체 텍스트·시맨틱·하이브리드를 고르게 하지만 시맨틱은 기본 꺼짐("모든 Kenn 앱이 공유할" 모델 295MB)이라 전체 텍스트만 썼다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 2026-12-04 메모리 묶음의 세 도구도 키워드와 벡터를 합친다: [[claude-mem]](SQLite FTS5 + Chroma), [[mempalace]](코사인 유사도 + BM25, 결과마다 두 점수를 보여 줌), [[ai-memory]](FTS5·엔티티·링크 그래프·선택 벡터를 RRF로, Explain ranking 화면). 벡터를 켜면 작은 말뭉치에서는 0건이 사라져 건수가 아니라 순위를 봐야 한다. 자세한 것은 Memory tools. [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 2026-12-04 메모리 플랫폼 묶음의 넷도 신호를 합친다: [[hindsight]](semantic + BM25 + graph + temporal을 RRF로 합치고 cross-encoder 재정렬, `trace: true`로 검색기별 순위), [[graphiti]](`EDGE_HYBRID_SEARCH_RRF`, 사실에 BM25 + 코사인 유사도), [[cognee]](기본 `HYBRID_COMPLETION`, 구절·엔티티·사실 맥락), [[mem0]](RRF가 아니라 벡터 + BM25 + 엔티티 가산식, BM25는 따로 설치). 자세한 것은 Memory tools. [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04] [source: 2026-12-04-cognee | as-of: 2026-12-04] [source: 2026-12-04-mem0 | as-of: 2026-12-04]

다른 섹션: qmd, modern-web-guidance, agentmemory, Memory tools, Choosing a mode, Related.

## qmd

- qmd `query`는 BM25 키워드 결과와 벡터 결과를 RRF로 합치고 Qwen3-Reranker-0.6B로 다시 순위를 매긴다. 3초 안팎이고 `search` 0.2초, `vsearch` 2.5초였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 질문 "render UI from agent JSON"에서 `query`는 a2ui 1.00, ag-ui 0.59, ffmpeg-skill 0.28로 1위와 나머지가 확실히 벌어졌다. `search`는 0.43, 0.42, 0.41로 거의 붙었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 정확한 문자열(`GGML_METAL_NO_RESIDENCY`)은 BM25 `search`가 1건만 정확히 반환했고 `vsearch`는 관계없는 문서 2개가 따라 붙었다. 정확한 이름은 키워드, 기억나는 대로 묻는 질문은 하이브리드가 낫다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 질의 확장(LLM이 `lex:`, `vec:`, `hyde:`로 다시 쓰기)은 질문이 빗나가는 원인이 될 수 있다. qmd는 `intent:`/`lex:`/`vec:`를 직접 쓰는 구조화 질의로 확장을 건너뛰게 한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 점수는 방식마다 계산법이 달라 같은 결과 목록 안에서만 비교한다. 점수 하한(min-score 0.3) 미만이면 0건이 된다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 자유 문장 "how do I keep the search index out of my home folder"는 확장이 `lex: guide to managing`처럼 핵심 단어가 빠진 검색어를 만들어 빗나갔고, 같은 의도를 구조화 질의로 쓰니 `qmd init` 줄이 있는 문서가 1위였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## modern-web-guidance

- 검색은 가이드를 2,125개 조각으로 나눠 Gemini 임베딩 벡터를 패키지에 미리 넣어 두고, 질의는 2만 9천 단어 벡터 표로 그 자리에서 벡터화(약 30µs)한다. 이 점수와 BM25를 RRF로 합쳐 상위 10개를 낸다(`src/rag/`). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의 단어 표가 영어 기준이라 영어 질의만 받는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 웹과 무관한 `best pizza in new york`에도 결과 10개를 그대로 돌려줬다. 그래서 결과가 맞는지는 `description`을 읽고 판단해야 한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 검색 한 번은 0.4초 안팎이었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## agentmemory

- [[agentmemory]]는 BM25(동의어 확장) + 벡터(선택) + 그래프 매칭을 RRF(k=60)로 합친다(README). 키 없는 모드(LLM 제공자·임베딩 없음)에서는 BM25만 돈다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 동의어 목록에 `perf`, `performance`, `latency`, `throughput`, `slow`, `bottleneck`이 묶여 있어 "database performance optimization"이 `npm run perf:grid` 관찰을 찾았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 그래프가 생긴 뒤 "AG Grid" 점수가 1.02로 1을 넘었다. 점수는 순위 기반이라 같은 목록 안에서만 비교한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `memory_recall`(본문까지)과 `memory_smart_search`(제목·`obsId`만, `expandIds`로 본문)는 이번 질의에서 건수·순위가 같았고 응답은 1~39ms였다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Memory tools

- [[claude-mem]]은 SQLite FTS5 위에 Chroma(`uvx chroma-mcp==0.2.6`, chromadb 1.5.9, 기본 켜짐)를 얹는다. Chroma를 켜는 데 캐시 약 1GB(uv 825MB + Chroma 167MB + Python 70MB), 준비 16초가 들었다(1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[mempalace]] `search`는 결과마다 `cosine_sim`과 `bm25`를 같이 보여 준다. 한국어에서는 BM25가 0.0인 채 벡터만으로 순위가 정해지는 질의가 많았다(바꿔 말한 질의 6개 중 4개가 1위 bm25=0.0). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[mempalace]] 벤치마크 스크립트의 `hybrid_v4`(키워드·시간 근접·선호 패턴 가산)는 LongMemEval held-out 450문항 Recall@5 0.984였다(1회). 이 함수는 벤치마크 스크립트 안에 있고 제품 검색기와 같은지는 확인하지 않았다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[ai-memory]]는 FTS5·엔티티·링크 그래프·벡터(선택)·관찰 갈래를 합쳐 순위를 매기고, 웹 검색 화면의 Explain ranking이 갈래별 시간과 결과별 갈래 순위(RRF 점수)를 보여 준다. 프로젝트를 고르지 않은 전체 검색은 FTS만 쓴다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[ai-memory]]에서 벡터를 켜면 작은 말뭉치에서는 상위 10개가 항상 채워져 0건이 사라진다. 관련 없는 질의도 결과를 내므로 건수가 아니라 순위를 봐야 한다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[ai-memory]] 임베딩은 서버 프로세스 안에서 돈다(문서: candle, 384차원). 모델을 바꾸면 저장된 벡터의 (provider, model, dim)이 달라 무시되고 시작 때 backfill이 다시 임베딩했다(15페이지 830ms). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[mem0]]의 결합 방식은 RRF가 아니라 가산식이다: (벡터 유사도 + 시그모이드로 0~1에 맞춘 BM25 + 엔티티 가산 최대 0.5) ÷ 켜진 신호의 최댓값. 벡터 점수가 threshold 미만인 후보는 BM25가 높아도 빠진다(코드 `mem0/utils/scoring.py`). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[mem0]] 기본 설치에는 BM25가 없다: `mem0ai[nlp]`와 `fastembed`(`Qdrant/bm25`)를 더 깔아야 하고, 없으면 경고만 내고 벡터 검색만 한다. 영어 질의 7개에서 벡터만 1위 6개, BM25·엔티티 포함 7개(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[mem0]]의 BM25 원형화 단계는 밑줄이 든 토큰을 버린다: `ERR_PNPM_OUTDATED_LOCKFILE` 질의의 BM25 점수가 0.0이었다(벡터 0.912로 1위). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[hindsight]]는 semantic + BM25 + graph + temporal 네 검색기를 RRF로 합치고 cross-encoder로 재정렬하며, `trace: true`로 검색기별 순위(`source_ranks`)와 재정렬 점수를 돌려준다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[hindsight]] 작은 bank(world 사실 23개)에서는 semantic이 전부를 후보로 올려 graph 단독 후보가 0개였다. temporal은 질문에서 날짜를 읽었을 때만 돌고 `react-day-picker`를 날짜(2026-01-06)로 잘못 읽은 적이 있다(1회). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[cognee]]의 `recall`은 검색 방식을 LLM 없이 규칙으로 고르고 기본이 `HYBRID_COMPLETION`이다: 관련 구절, 관련 엔티티, 관련 사실을 구역으로 묶은 맥락을 만들고 LLM이 있으면 답을, 없으면 그 프롬프트를 돌려준다. `cognee-cli demo`는 그래프·벡터를 쓰지 않는 `CHUNKS_LEXICAL`(BM25)이다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- [[graphiti]]의 기본 검색 `EDGE_HYBRID_SEARCH_RRF`는 사실(간선)에 대해 BM25와 코사인 유사도를 RRF로 섞고 LLM을 거치지 않는다. 사실 7개 그래프에서 21~56ms였다(1회). 유효 기간으로 거르는 것은 순위가 아니라 `SearchFilters`의 몫이다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Choosing a mode

- [[qmd]]는 키워드 검색만 먼저 시작하고, 쓸 만하면 `qmd pull && qmd embed`로 모델을 받아 의미 검색을 켜는 순서를 권한다. 키워드 검색에는 모델이 필요 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 화면 ID나 컴포넌트 이름처럼 정확한 이름은 `search`가 더 정확하다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 식별자도 확장 모델이 엉뚱하게 읽었다(`GGML_METAL_NO_RESIDENCY`의 "residency"를 거주 요건으로). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 정확한 문자열(에러 메시지, 설정 키, 화면 ID)로 지난 수정을 찾는 일은 [[agentmemory]] 키 없는 BM25가 가장 잘하는 일이라는 것이 원문의 판단이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Related

- [[qmd]] — `search`/`vsearch`/`query` 세 모드를 비교해 본 로컬 검색 CLI.
- [[modern-web-guidance]] — 가이드 검색이 BM25와 벡터를 RRF로 합친다.
- [[korean-search]] — 한국어 질의에서 키워드·벡터·확장이 어떻게 갈리는지.
- [[embeddings]] — 벡터 쪽 모델과 chunk 설정.
- [[mcp]] — qmd `query` 도구로 에이전트가 같은 검색을 부른다.
- [[agentmemory]] — BM25·벡터·그래프를 RRF로 합치는 세션 기억 검색, 키 없는 모드는 BM25만.
- [[agentsview]] — 시맨틱·하이브리드 모드가 있지만 기본 꺼짐.
- [[claude-mem]], [[mempalace]], [[ai-memory]] — 키워드와 벡터를 합치는 2026-12-04 메모리 도구.
- [[mem0]], [[hindsight]], [[cognee]], [[graphiti]] — 메모리 플랫폼의 결합 방식(가산식, 검색기 넷 RRF, `HYBRID_COMPLETION`, `EDGE_HYBRID_SEARCH_RRF`).
