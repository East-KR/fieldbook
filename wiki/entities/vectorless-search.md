---
name: vectorless-search
description: 벡터 없이 찾기. 코딩 에이전트와 RAG가 벡터 색인 없이 찾는 네 가지 방식(에이전트 검색 grep·glob·read, BM25/FTS, 목차 트리 추론, 그래프)과 벡터·하이브리드 검색을 같은 문서 526개에서 비교한 개념 노드. 색인을 만들지 말지, 한국어 문서에 FTS와 임베딩 중 무엇을 쓸지, 에이전트 검색의 토큰 비용을 볼 때 읽는다.
aliases: ["벡터 없이 찾기", "vectorless search", "vectorless RAG", "벡터리스 RAG", "에이전트 검색", "agentic search", "grep 검색", "ripgrep", "rg", "glob", "just in time context", "목차 트리", "tree index", "reasoning-based RAG", "FTS5 trigram", "FTS5 unicode61", "bge-m3", "RRF"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 로컬 검색, RAG, 에이전트 메모리, 코드 이해, Claude Code]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-vectorless-search, 2026-12-04-pageindex]
---

## Current picture

- 벡터 색인 없이 찾는 길은 네 갈래다: 에이전트가 `grep`·`glob`·`read`를 되풀이하는 검색(색인 없음), BM25/FTS 낱말 색인, 목차 트리를 LLM이 따라 내려가는 방식(PageIndex), 그래프를 따라가는 방식(Graphify, [[understand-anything]]). 차이는 뜻을 푸는 일을 색인 때 하느냐 물을 때 하느냐다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 측정(1회): Fieldbook `wiki/` 사본 마크다운 526개(6,402,534자, 9,692,238바이트, 조각 6,019개)에 질문 12개. 상위 3개 파일 적중은 `rg` 7, FTS5 trigram 6, FTS5 unicode61 7, `bge-m3` 벡터 9, RRF(trigram + bge-m3) 10. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 유형별(각 3문항, 상위 3개 적중): 조사 붙은 한국어 rg 2·trigram 3·unicode61 3·bge-m3 3·RRF 3, 바꿔 말한 한국어 1·0·1·2·2, 식별자 3·3·3·2·3, 영어로 한국어 문서 묻기 1·0·0·2·2. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 정확한 식별자는 키워드 방식이 모두 1위였고, `bge-m3`는 식별자에 한국어 한마디를 붙인 질문(`result_content_blocked_categories 기본값이 뭐였죠?`)에서 9위였다. 바꿔 말한 질문과 영어 질문 6개에서는 벡터 4개, 키워드 0~2개였다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 색인 비용(1회): FTS5 unicode61 0.2초·23.5MB, FTS5 trigram 1.1초·48.5MB(원문의 5배), `bge-m3` 411.6초·24.7MB(다른 작업과 같이 쓰는 Ollama). 질의 평균은 FTS5 7.1~8.2ms, bge-m3 136.7ms, rg 140.6ms(낱말마다 프로세스). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 에이전트 검색(1회): `rg`가 3위 안에 못 넣은 5문항을 `claude -p`(도구 Grep·Glob·Read만)에 맡기자 5문항 모두 정답 파일이 1위였다. 문항당 4~7턴·11.5~24.3초, 합계 도구 호출 23번·78.1초·입력 294,500토큰(캐시 포함)·출력 7,625토큰·CLI 표기 0.920달러. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 다섯 색인 방식이 모두 3위 안에 못 넣은 질문이 둘(Q5, Q10) 있었고 에이전트는 둘 다 찾았다. 에이전트는 질문을 `(레거시|legacy|jQuery|…)`, `(다운로드|내려받|download).{0,40}(분|min)` 같은 패턴으로 풀어서 넣었다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 가장 중요한 단서: 측정은 1회이고 질문 12개다. 질문을 쓴 쪽이 문서를 아는 상태였고, FTS는 질문 문장을 그대로 OR로 넣어 실제 사용보다 불리하다. 에이전트는 놓친 5문항만 돌렸고 위키의 `_index.md`가 유리하게 작용했다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- PageIndex, Graphify, Aider, Cursor는 실행하지 않고 README와 공식 글만 읽었다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- was 실행 안 함 until 2026-12-04, per 2026-12-04-pageindex: PageIndex는 같은 날 다른 글에서 로컬 qwen3:8b로 실행했다. 실측은 [[pageindex]]. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

다른 섹션: Four approaches, Public claims, Measurement setup, Results, Agent arm, Decision table, Limits, Use cases, Related.

## Four approaches

- 에이전트 검색: 색인이 없고 파일이 곧 색인이다. LLM이 검색어를 고르고 `rg`로 찾고 파일을 읽고 모자라면 다시 찾는다. 방금 고친 파일도 그대로 보인다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- BM25/FTS: 글을 낱말이나 세 글자 조각으로 잘라 역색인을 만들고 BM25로 순위를 매긴다. 모델이 없다. Fieldbook에서는 [[engram]](FTS5 trigram), [[deja-vu]](자체 역색인 + BM25), [[qmd]]의 `search`·`lex:` 모드가 이쪽이다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 목차 트리: (문서 기준) PageIndex는 문서를 조각내지 않고 트리 색인을 만들어 LLM이 트리를 추론하며 내려간다. README에 따르면 트리 구조는 PDF 레이아웃에서 LLM 없이 뽑고 색인 모델은 노드 요약만 쓴다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- (추정) 목차 트리는 물을 때마다 LLM이 추론하므로 질의 하나의 비용이 다른 방식보다 클 것이다. 재 보지 않았다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- was 추정 until 2026-12-04, per 2026-12-04-pageindex: [[pageindex]]를 로컬 qwen3:8b로 돌리니 질문 9개에 LLM 26회·입력 170,649토큰으로, 쪽 단위 BM25 상위 3쪽 + LLM 1회(18,327토큰)의 9.3배였다(문서 15~48쪽, 1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- [[pageindex]] 색인은 109쪽에 LLM 102회·입력 97,756토큰·677초였고 구조 추출에는 LLM을 쓰지 않았다(README 설명과 일치). 같은 쪽의 nomic-embed-text 색인은 3.5초. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 답은 [[pageindex]] 9/9, BM25 7/9, 임베딩 8/9가 맞았다. 정답 쪽을 놓친 두 문항은 트리의 노드 요약으로 답했다(질문 9개, 1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 그래프: (문서 기준) Graphify README는 "Not a vector index. No embeddings, no vector store"라고 적고, 코드는 tree-sitter로 LLM 없이 파싱하며 문서·PDF는 LLM 의미 패스를 쓰고 간선에 `EXTRACTED`/`INFERRED` 표시를 붙인다고 한다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 그래프: 실행해 보니(2026-12-08) [[graphify]] `query`는 임베딩 없이 질문 낱말을 노드 이름과 맞춰(완전 1000·접두 100·부분 1점 × IDF) 시작 노드를 고르고 BFS 깊이 2로 펼쳤다. 조사가 붙은 한국어 질의는 시작 노드를 못 찾았고, Fieldbook 질문 2개에서 그래프 + 스킬을 붙인 Sonnet은 grep 쪽과 정확도가 같고 입력 토큰은 29~43% 많았다(1회). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 그래프의 품질은 파서가 얼마나 보느냐에 달렸다: [[understand-anything]]과 [[floorplan]]은 jQuery·JSP 7파일 샘플에서 스크립트가 찾은 파일 사이 연결이 0개였고 간선은 에이전트가 적었다([[code-understanding]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- (문서 기준) Aider repo map은 파일을 노드로 한 의존 그래프에 순위 알고리즘을 돌려 추린 지도를 요청마다 보낸다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 벡터·하이브리드: 조각으로 자르고 임베딩 모델로 벡터를 만들어 저장하고, 질의도 벡터로 바꿔 가까운 조각을 고른다. [[qmd]], [[mempalace]], [[mem0]]가 이쪽이다([[hybrid-search]], [[embeddings]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Public claims

- Anthropic "Effective context engineering for AI agents"(2025-09-29)는 Claude Code가 CLAUDE.md를 처음에 넣고 glob과 grep으로 파일을 just-in-time으로 가져와 낡은 색인과 복잡한 구문 트리 문제를 피한다고 적고, "runtime exploration is slower than retrieving pre-computed data"라는 대가도 밝힌다. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- Boris Cherny는 Latent Space 팟캐스트(2025-05-07)에서 아주 초기 버전은 코드베이스를 색인하는 RAG였고 에이전트 검색으로 정착했다고 말했다. 이유는 코드가 어긋나는 색인과 색인을 둘 곳의 보안 문제이고, 더 잘 찾았다는 판단은 정식 벤치마크가 아닌 내부 사용 느낌이라고 했다. https://www.latent.space/p/claude-code [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- openai/codex 기본 지시문(`codex-rs/protocol/src/prompts/base_instructions/default.md`, 커밋 c09b450)에 "When searching for text or files, prefer using `rg` or `rg --files`" 줄이 있다([[codex]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- Cursor "Improving agent with semantic search"(2025-11-06)는 시맨틱 검색으로 질문 정확도가 평균 12.5% 올랐고 파일 1,000개 이상 코드베이스에서 효과가 더 컸으며 grep과 같이 쓸 때 가장 좋았다고 밝힌다. 자체 평가 세트 기준이다. https://cursor.com/blog/semsearch [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- PageIndex README(커밋 e08feb5, MIT, 스타 40,883)는 FinanceBench 98.7%를 내세운다. 프로젝트가 낸 숫자이고 돌려 보지 않았다. https://github.com/VectifyAI/PageIndex [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- Graphify README(커밋 32836e2, Apache-2.0, 스타 156,904). https://github.com/Graphify-Labs/graphify [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- (추정) Boris Cherny가 2026년 2월에 에이전트 검색이 대체로 낫다는 글을 올렸다는 이야기는 2차 자료로만 봤고 원문을 확인하지 못했다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Measurement setup

- 환경: macOS 26.6.2, Apple M5 Pro 48GB, Python 3.13.14(uv), SQLite 3.53.1, ripgrep 16.0.0, Ollama 0.32.5, `bge-m3`(566.70M F16, 1.2GB, 1,024차원), Claude Code 2.1.335. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 코퍼스는 `rsync -a --exclude '_inbox' wiki/ work/vectorless-search/corpus/`로 만든 사본이다. 조각은 줄 단위로 1,000자 안팎(2,000자 넘는 줄은 자름). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 질문 12개는 측정 전에 고정했다(`bench/gold.json`): 조사 붙은 한국어 3, 바꿔 말한 한국어 3, 식별자 3, 영어로 묻기 3. 정답은 정규식 문자열이 든 파일 전부이고 상위 3개 파일 안에 하나라도 있으면 적중이다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- `rg`: 질문을 띄어쓰기로 자른 낱말마다 `rg -F -i -c`, 맞은 낱말 가짓수 → 일치 횟수 순. FTS5: 낱말을 따옴표로 감싸 OR로 잇고 `ORDER BY bm25(c)`. 벡터: Ollama `/api/embed`, 코사인 유사도. RRF: trigram과 벡터 상위 60개를 k=60으로. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 실행: `uv run --with numpy python -I bench/bench.py`(출력 `logs/01-bench.txt`). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Results

- 질문별 첫 정답 순위(rg / trigram / unicode61 / bge-m3 / RRF, -는 10위 밖): Q1 1/1/1/1/1, Q2 4/2/2/1/2, Q3 1/2/3/1/1, Q4 -/5/3/1/1, Q5 -/-/-/6/-, Q6 1/5/4/2/2, Q7 1/1/1/1/1, Q8 1/1/1/1/1, Q9 1/1/1/9/1, Q10 -/9/-/5/6, Q11 -/-/6/1/2, Q12 2/7/-/1/1. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 상위 1개 적중: rg 6, trigram 4, unicode61 4, bge-m3 8, RRF 7. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- Q4는 글의 "843초(약 14분)"를 "십 분 넘게"로 물은 것으로, bge-m3 1위, trigram 5위, rg 10위 밖이었다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- trigram(6)이 unicode61(7)보다 하나 적었다. (추정) 질문을 문장째 넣어 "있나요" 같은 흔한 토막이 순위를 흐린 것으로 보인다. 조사를 뗀 명사 질의로는 재 보지 않았다([[korean-search]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- bge-m3 임베딩 속도는 초당 15조각쯤이었다(6,019조각 411.6초, 공유 Ollama). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Agent arm

- 명령: `claude -p "…" --tools "Grep,Glob,Read" --allowedTools "Grep,Glob,Read" --strict-mcp-config --no-session-persistence --output-format stream-json --verbose < /dev/null`, 코퍼스 폴더에서 문항당 1회([[claude-code]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 문항별(턴/도구 호출/시간/입력 토큰/비용): Q2 6/5/13.8초/45,540/0.121, Q4 6/5/14.1초/52,100/0.147, Q5 4/3/14.4초/43,923/0.217, Q10 5/4/11.5초/47,349/0.157, Q11 7/6/24.3초/105,588/0.277. 모델 표기는 `claude-opus-5-5`, `claude-haiku-5-5`. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 첫 시도는 실행 스크립트가 표준 입력으로 프롬프트 끝에 딸려 들어가 버렸고(`logs/agent-discarded/`), 수치는 입력을 닫고 돌린 두 번째 실행이다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Decision table

- 에이전트 검색: 레포 하나·문서 수백 개(526개에서 확인, 더 큰 곳은 미측정). 이름·에러 문구에 맞고 바꿔 말한 질문도 검색어를 고쳐 푼다. 색인이 없어 항상 최신. 비용은 질문당 11.5~24.3초·입력 4만~10만 토큰(1회). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- BM25/FTS: 수천~수만 문서도 파일 하나. 글에 있는 낱말·식별자·에러 문구. 한국어는 토크나이저 확인(띄어쓰기 단위는 조사에, trigram은 두 글자 낱말에 약함). 다시 색인해도 초 단위. 모델 없음, 질의 7~8ms, 색인은 원문의 2.4~5배. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 목차 트리: (문서 기준) 길고 구조가 있는 문서 몇 권, "어느 장에 있나"를 추론해야 하는 질문. 색인과 질의 모두 LLM 호출. 미측정. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 그래프: 코드베이스 하나, 파서가 읽는 언어일 때. 호출·의존·경로 같은 관계 질문. 레거시 코드에서는 간선을 사람이 봐야 했다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 벡터·하이브리드: 문서도 질문도 많을 때. 바꿔 말한 질문·다른 언어 질문, 키워드와 합치면 식별자도. 한국어는 다국어 모델 필수(`bge-m3`, `embeddinggemma`). 바뀐 조각을 다시 임베딩해야 하고 색인이 낡을 수 있다. 모델 1.2GB, 색인 411.6초(1회), 질의 137ms. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Limits

- 1회 측정, 질문 12개, 코퍼스 하나(한국어 + 영어 식별자 위키). 통계적 의미는 없고 유형별 경향만 본다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 에이전트 검색은 12문항 전체가 아니라 rg가 놓친 5문항만 돌렸다. 큰 코퍼스에서의 턴 수·토큰은 재지 않았다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 임베딩 모델은 bge-m3 하나만 썼고, 재정렬·질의 확장은 넣지 않았다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Use cases

- 레포 안 코드 찾기는 에이전트 검색 그대로. 색인 도구보다 찾기 쉬운 이름과 목록 파일(`_index.md`)이 먼저다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 팀 문서·위키 수백 개는 FTS5부터 시작하고, 낱말이 달라 안 나오는 일이 쌓이면 다국어 임베딩을 더해 RRF로 합친다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 한국어 회의록·세션 기억은 바꿔 말한 질문이 많아 벡터가 값을 한다(bge-m3가 바꿔 말한 한국어 3문항 중 2개). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- (아이디어) 목차가 뚜렷한 긴 PDF 한 권은 목차 트리([[pageindex]]). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- (아이디어) `<script src>`와 전역 객체로 엮인 레거시 화면은 그래프 도구보다 에이전트 검색으로 직접 따라간다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Related

- [[hybrid-search]] — 키워드와 벡터를 합치는 방식과 도구별 결합식.
- [[korean-search]] — 조사·토크나이저·임베딩 모델에 따른 한국어 검색 결과.
- [[embeddings]] — 임베딩 모델 선택.
- [[qmd]], [[engram]], [[deja-vu]], [[mempalace]], [[mem0]] — 비교에 쓴 Fieldbook 도구.
- [[code-understanding]], [[understand-anything]], [[floorplan]] — 그래프 갈래.
- [[pageindex]], [[graphify]] — 목차 트리 RAG의 실측 노드(2026-12-04-pageindex)와 그래프 갈래의 실측 노드(2026-12-08-graphify, was "문서로만 본 그래프, 노드는 앞으로 채울 곳" until 2026-12-08).
- [[claude-code]], [[codex]] — 에이전트 검색을 쓰는 코딩 에이전트.
- [[agent-memory]] — 메모리 도구가 고른 검색 방식.
