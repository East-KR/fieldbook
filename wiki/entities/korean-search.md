---
name: korean-search
description: 한국어 검색. 조사가 붙는 한국어 질의나 문서를 키워드·벡터·하이브리드로 찾을 때 생기는 문제와 우회법. qmd, modern-web-guidance, agentmemory, agentsview와 2026-12-04 메모리 묶음(claude-mem, mempalace, deja-vu, ai-memory, engram), 메모리 플랫폼 묶음(mem0, supermemory, hindsight, cognee, graphiti, openviking)에 한국어로 넣고 물었을 때의 결과(조사, 띄어쓰기 토큰, 앞부분 일치, 부분 문자열), 질의 확장 오역, 임베딩 교체 효과를 볼 때 읽는다. 2026-12-04 RAG·문서 검색 묶음의 orama(한글을 버리는 기본 토크나이저와 두 글자 토크나이저), leann·lightrag(임베딩과 엔티티 이름), PDF 파서(줄바꿈 공백, 스캔본 OCR), 같은 코퍼스의 FTS5 trigram·unicode61·bge-m3 비교(vectorless-search)도 있다.
aliases: ["한국어 검색", "Korean search", "한글 검색", "한국어 질의", "CJK 검색", "조사", "한국어 임베딩", "띄어쓰기 토큰", "앞부분 일치", "prefix match", "부분 문자열 검색", "형태소 분석", "cppjieba", "make install-cjk-fts"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [로컬 검색, AI]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-qmd, 2026-12-01-modern-web-guidance-src, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-thinkrail, 2026-12-04-ui-ux-pro-max, 2026-12-04-taste-skill, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-engram, 2026-12-04-mem0, 2026-12-04-hindsight, 2026-12-04-cognee, 2026-12-04-graphiti, 2026-12-04-openviking, 2026-12-04-orama, 2026-12-04-leann, 2026-12-04-lightrag, 2026-12-04-pdf-parsers, 2026-12-04-vectorless-search, 2026-12-08-supermemory]
---

## Current picture

- 키워드(BM25/FTS5) 검색은 조사가 붙은 한국어에 약했다. [[qmd]]에서 "로그인이 자꾸 풀리는 문제"는 0건, "로그인"은 2건이었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 문서에 한국어로 물으면 키워드는 0건이고, [[qmd]]의 벡터·하이브리드 검색은 뜻으로 맞는 영어 문서를 찾았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[modern-web-guidance]] 검색은 한국어 질의 자체를 받지 않는다. 빈 결과 `[]`와 영어로 물으라는 안내만 돌아온다. 하이브리드라도 질의 단어 표가 영어 기준이기 때문이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[qmd]]의 기본 질의 확장 모델은 한국어 질문을 엉뚱한 말("자동차 수선", "무게 즙증")로 바꿔 정답 순위를 밀어냈다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 우회법 1: `lex:`(조사 없는 명사형)와 `vec:`(뜻을 풀어 쓴 문장)로 질의를 직접 나누면 정답이 0.99로 1위가 됐다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 우회법 2: 임베딩을 Qwen3-Embedding-0.6B로 바꾸면 한 질문에서 정답이 1위로 올랐다. 문서 4개, 질문 3개짜리 작은 시험이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어 시험 문서는 직접 쓴 예시 회의록 4개뿐이다. 큰 한국어 코퍼스에서는 확인하지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[agentsview]] 웹 검색(SQLite FTS5 낱말 단위)도 조사에 걸렸다: `스크롤`로 "스크롤이", "스크롤도"만 있는 세션을 못 찾았고 `session search '로그인' --fts`는 `(no matches)`였다. CLI 기본 부분 문자열 검색은 "로그인해야", "재로그인이"를 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 반대로 [[agentmemory]] BM25는 한글을 띄어쓰기 단위(`[가-힯]+`)로 자르고 질의어로 시작하는 색인 단어에 절반 가중을 줘서 "로그인"이 "로그인이"를 찾았다. 질의어 하나만 맞아도 결과에 들어 "로그인이 자꾸 풀리는 문제"도 1건이었다(qmd는 0건). 바꿔 말한 "로그아웃 반복"은 0건이었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 두 도구 모두 한글 형태소 분석이 없다. 글자 단위 한국어 검색은 agentsview에서 직접 빌드하는 cppjieba 사이드카(`make install-cjk-fts`)가 필요하고 릴리스에 없다(해 보지 않음). agentmemory는 중·일만 선택 의존성(`@node-rs/jieba`, `tiny-segmenter`)으로 나눈다. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 우회법 3: 조사가 문제면 부분 문자열 검색(agentsview CLI 기본)을 쓰거나 영어 식별자(`SameSite`, `OrderGrid`, "logout loop")로 찾는다. 두 도구 모두 영어 식별자는 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 문서로만 본 사례: [[thinkrail]] `spec_search`는 임베딩 없는 BM25F이고 비ASCII 단어를 어간 처리하지 않는다. 한국어 스펙에서 조사가 붙은 어절이 그대로 색인될 것은 추정이다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 2026-12-04 메모리 묶음 요약: 글자 조각으로 색인하는 쪽은 조사에 걸리지 않았고([[deja-vu]] 질의 16개 전부, [[ai-memory]] `pages_cjk_fts` 같은 낱말 질의 6개 모두 1위, [[engram]] trigram은 조사 뺀 명사일 때), 바꿔 말한 질의는 다국어 임베딩이 있어야 통했다([[mempalace]] `embeddinggemma` 6/6이 3위 안, [[ai-memory]] multilingual-e5-small 1위 7/12, [[claude-mem]] Chroma). 영어 중심 모델(all-MiniLM-L6-v2)은 도움이 안 되거나 잡음이었다. 원문마다 자료가 다르고 1회씩이다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[engram]]은 SQLite FTS5를 `tokenize='trigram remove_diacritics 1'`로 쓰고 세 글자 미만 검색어는 `LIKE`로 돌려서, 조사 뺀 명사가 조사 붙은 글을 찾았다: "장바구니" → "장바구니는", "로그인" → "로그인이", 두 글자 "토큰"도 2건. 같은 FTS5라도 낱말 단위인 [[agentsview]] 웹 검색과 결과가 달랐다. [source: 2026-12-04-engram | as-of: 2026-12-04] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 반대로 [[engram]]은 검색어에 조사·어미가 붙으면 그 꼴이 글에 있을 때만 맞는다: "장바구니가", "접근성은", "갱신했다", 붙여 쓴 "가상스크롤", 문장 질문 2개가 0건이었다(기본은 모든 낱말 AND). [source: 2026-12-04-engram | as-of: 2026-12-04]
- CONFLICT: 2026-12-04-mempalace, 2026-12-04 says [[mempalace]] `embeddinggemma`가 LLM 없는 로컬 벡터 검색으로 한국어 바꿔 말하기가 통한 Fieldbook 첫 사례다; 2026-12-01-qmd, 2026-12-01 says [[qmd]]의 벡터·하이브리드 검색이 한국어 질의에서 뜻으로 맞는 문서를 이미 찾았다(영어 문서, 그리고 Qwen3-Embedding 교체 시험). 세션 기억 도구로는 mempalace가 처음이다(agentmemory 키 없는 BM25는 "로그아웃 반복" 0건). [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 2026-12-04 메모리 플랫폼 묶음 요약(로컬 qwen3:8b, 1회씩, 원문마다 자료가 다름): LLM이 사실을 뽑는 쪽은 저장 언어부터 흔들렸다([[mem0]]는 한국어 대화의 기억 10/10이 영어, [[hindsight]]는 한국어 대화 둘 중 하나가 두 번 다 영어, [[graphiti]]의 사실과 [[openviking]]의 요약은 원문 언어를 따름). 영어·중국어용 기본 임베딩은 한국어 질의에서 뜻보다 글자 종류를 따랐고(`nomic-embed-text` 1위 0/7, `bge-small-zh-v1.5-f16` 1위 4/12), 다국어 `bge-m3`로 바꾸면 통했다(6/7, 12/12). 영어 사전 BM25는 한국어 질의에 거의 기여하지 못했다(mem0 점수 0.0, hindsight 후보 1~4개). 자세한 것은 mem0, hindsight, cognee, graphiti, openviking 섹션. [source: 2026-12-04-mem0 | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04] [source: 2026-12-04-openviking | as-of: 2026-12-04]

다른 섹션: qmd, modern-web-guidance, agentmemory, agentsview, ui-ux-pro-max, claude-mem, mempalace, deja-vu, ai-memory, engram, mem0, hindsight, cognee, graphiti, openviking, Workarounds, Not checked, Related.

## qmd

- 키워드(BM25/FTS5) 검색은 조사가 붙은 한국어에 약하다. "로그인이 자꾸 풀리는 문제"는 0건, "로그인"은 2건, 영어 단어 "SameSite"는 1건이었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 원문은 검색어가 앞부분부터 맞춰지는 방식이라 `로그인`이 회고의 "로그인해야"까지 걸린다고 설명한다. 소스 코드로는 확인하지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 문서에 한국어로 물으면 키워드 검색은 0건이고, 벡터 검색은 뜻으로 찾아 "API 키 없이 실행 가능한 도구"에서 ffmpeg-skill README를 1위(0.43, 하이브리드 0.95)로 냈다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd 기본 질의 확장 모델(qmd-query-expansion-1.7B)은 한국어를 잘 다루지 못해 "표가 느려지는 문제"를 "자동차 수선", "무게 즙증"으로 바꿨고 정답(주간회의)이 2위로 밀렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 같은 질문에서 `vsearch`는 점수 하한 0.3을 넘는 결과가 0건이었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "로그인이 자꾸 풀리는 문제"(정답: 장애 회고)는 `vsearch` 0.51, `query` 0.91로 정답을 1위에 올렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## modern-web-guidance

- 한국어 질의 `모달 다이얼로그 만들기`는 `[]`와 `Note: Search queries must be in English (e.g., search "light dismiss dialog").`만 돌려줬다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의 단어 표가 영어 기준이라 영어 질의만 받는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## agentmemory

- [[agentmemory]] BM25의 한글 토큰은 띄어쓰기 단위(`[가-힯]+`)이고, 질의어로 시작하는 색인 단어에 절반 가중 점수를 준다(`search-index.ts` prefix 매칭). "로그인"이 "로그인이"를, "스크롤 끊김"이 "스크롤이"를 찾았다. 질의어 하나만 맞아도 결과에 든다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 결과(합성 세션): "날짜 표기" 2건, "날짜 표기가" 2건, "로그인" 1건, "로그인이 자꾸 풀리는 문제" 1건, "로그아웃 반복" 0건, "logout loop" 1건, "스크롤 끊김" 2건, "가상화" 1건, "virtualization" 1건. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 바꿔 말한 질의는 BM25로 못 찾는다. 키 없는 모드라 벡터 검색 결과는 보지 않았다. 동의어 목록(`perf`↔`performance` 등)은 영어다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## agentsview

- [[agentsview]] 웹 검색 창(`Cmd+K`)의 전체 텍스트 검색은 SQLite FTS5 낱말 단위라, `스크롤`은 띄어 쓴 "가상 스크롤 붙여"가 있는 Codex 세션만 찾고 "스크롤이", "스크롤도"만 있는 Claude 세션은 못 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- CLI 비교: `session search '로그인' --fts` → `(no matches)`, 기본(부분 문자열) → "로그인해야", "재로그인이" 두 건. `--fts`가 웹과 같은 방식이다. MCP `search_content`도 기본이 부분 문자열이다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 글자 단위 CJK 검색은 `make install-cjk-fts`로 `simple`/cppjieba 사이드카를 빌드해 바이너리 옆(또는 `AGENTSVIEW_SIMPLE_DIR`)에 둬야 한다(Git, CMake 3.19+, C++14). 릴리스 압축 파일에 없고, CMake가 없어 해 보지 않았다. 시맨틱 검색(모델 295MB)도 켜지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 영어 식별자(`SameSite`, `OrderGrid`)는 메시지·도구 입력·도구 결과에서 모두 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 같은 SQLite FTS5라도 결과가 갈렸다: [[qmd]] 원문은 앞부분부터 맞춰지는 방식이라 `로그인`이 "로그인해야"까지 걸린다고 설명했고(소스 코드로는 확인 안 함), agentsview `--fts`는 "로그인해야"가 있는 세션에서도 `(no matches)`였다. (추정) 질의를 앞부분 일치로 만드는지의 차이라 두 원문이 어긋나는 것(CONFLICT)은 아니다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## ui-ux-pro-max

- [[ui-ux-pro-max]] `search.py`(BM25, 표준 라이브러리)는 `"관리자 대시보드, 표 중심"`에 `Found: 0 results`였다. 데이터와 `core.py`에 한글이 거의 없고(ux-guidelines.csv 한 곳) 질의 별칭은 아랍어·중국어(`管理后台`)·일본어(`管理画面`)만 있다(2026-12-03 커밋 #630). 영어 질의로 다시 찾아야 하고, retheme 세션은 `"korean dashboard sans" --domain typography`로 Noto Sans KR을 찾았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 같은 묶음의 [[taste-skill]] `copy-lint.mjs`도 영어 단어 목록이라 한국어 페이지를 "209 words, 0 FAIL, 0 WARN"으로 통과시켰다(검색은 아니지만 같은 종류의 빈칸). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## claude-mem

- [[claude-mem]]: 관찰이 영어일 때 한국어로 바꿔 말한 질의("요청이 실패할 때 다시 시도")는 FTS5만으로 0건, Chroma를 켜면 관찰 3건이 전부 나오고 맞는 관찰이 위였다. 관찰이 3건뿐이라 순위 판단은 어렵다. 한국어 관찰 모드 `code--ko`는 써 보지 않았다(1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]

## mempalace

- [[mempalace]]: 임베딩 모델에 따라 갈린다. 기본 `minilm`(all-MiniLM-L6-v2, 영어 전용)은 "로그아웃 반복"·"자꾸 로그인이 풀려요"를 5위 안에서 못 찾았고, `embeddinggemma`(다국어, 캐시 315MB)는 둘 다 1위였다. 질의 18개(한국어 14개) 3위 안: 14/18 대 18/18(drawer 12개, 1회). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[mempalace]] BM25 토크나이저는 `\w{2,}` 낱말 단위이고 글자 bigram은 한자·가나 범위에만 적용돼 한글은 빠진다(`mempalace/lexical.py`). "픽스처"는 "픽스처가"·"픽스처를"과 맞지 않아 bm25=0.0이었고 벡터 점수만으로 순위가 정해졌다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 원문은 이것을 LLM 없는 로컬 벡터 검색으로 한국어 바꿔 말하기가 통한 Fieldbook 첫 사례로 적는다([[agentmemory]] 키 없는 BM25는 "로그아웃 반복" 0건, [[agentsview]] FTS5는 조사 붙은 낱말을 놓침). 같은 과제로 나란히 잰 것은 아니다. qmd와의 CONFLICT는 Current picture. [source: 2026-12-04-mempalace | as-of: 2026-12-04]

## deja-vu

- [[deja-vu]]의 세션 검색은 한국어 조사·붙여 쓰기에 걸리지 않았다: `스크롤` → "스크롤이"·"스크롤도", `로그인` → "재로그인이", 낱말 토막 `그인`도 일치(한글을 글자 조각으로 색인하는 것으로 보임, 추정). 같은 세션에서 [[agentsview]] FTS5는 `로그인`, `환불금액`, `재로그인`, `풀 크기` 0건. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 띄어쓰기 변형: 원문 "부분환불"을 `부분 환불`로 물으면 deja-vu는 두 낱말이 있는 세션 2개를 찾고(AND), 원문 "가상 스크롤"을 `가상스크롤`로 물으면 정확 일치가 없어 관련도 순위로 넘어가 상관없는 세션 2개가 섞였다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 의미 검색이 없으면 못 찾는 것: 오타 `스크럴` 0건, 한국어 기록을 영어 `virtual scroll`로 묻기 0건. deja-vu의 의미 검색은 외부 임베딩 서버(`DEJA_EMBED_URL`)가 필요하고 해 보지 않았다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]

## ai-memory

- [[ai-memory]] FTS(`pages_cjk_fts`)는 한글 부분 문자열을 찾았다: "보내기"로 "내보내기"가 든 페이지, "가상화"로 "가상화를"이 든 페이지가 1위였고 같은 낱말이 든 한국어 질의 6개가 모두 1위였다(페이지 15개, 1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[ai-memory]]에서 바꿔 말한 한국어 질의 12개의 1위 적중은 FTS만 5, 영어 중심 기본 모델 all-MiniLM-L6-v2 5, multilingual-e5-small 7(3위 안 6·6·9)이었다. 일부 질의는 페이지와 낱말이 겹쳐 FTS도 맞혔다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 다국어 모델에서도 "로그아웃 반복"은 5위, "인증이 계속 끊기는 문제"는 7위였고 "화면이 버벅거린다"는 1위였다. FTS만으로는 셋 다 0건이다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 영어로 한국어 페이지를 찾는 질의 6개는 세 설정 모두 1위 적중이 1개였다(3위 안 1·2·3). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- all-MiniLM-L6-v2를 켜면 "보내기" 질의의 1위가 다른 페이지로 밀렸다(FTS만일 때는 1위). 한국어 위키에서 영어 모델 벡터는 잡음이 될 수 있다(1회). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## engram

- 시험: 합성 기억 6건(한국어 3, 영어 2, 한국어 세션 요약 1)에 검색어 21개, 14개에 결과, 12.9~19.9ms. 형태소 분석과 임베딩은 없다. 언어를 넘는 "checkout token" → "결제 화면 토큰"은 0건. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[engram]] `match_mode: "any"`는 "배포할 때 접근성은 어떻게 검사하나요"에 정답 대신 한 글자 "때"가 걸린 두 건을 냈다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 한국어 제목의 추천 `topic_key`는 `bug/what-u-619f9716e6c4`처럼 한글이 빠진 키가 됐다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## mem0

- [[mem0]]는 한국어 대화를 영어 기억으로 저장한다(qwen3:8b, 10/10). 입력 언어를 따르게 하는 `use_input_language`가 프롬프트 빌더에 있지만 오픈소스 `Memory.add()`에서 닿지 않고, `custom_instructions`로 지시해도 바뀌지 않았다(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[mem0]]에서 한국어 질의 7개의 1위 적중: `nomic-embed-text` 0개, `bge-m3` 6개(영어로 저장된 기억 24개, 1회). 한국어 질의로 영어 기억을 찾는 일은 다국어 임베딩이면 됐다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[mem0]]의 BM25와 엔티티는 영어 spaCy 모델(`en_core_web_sm`) 전용이다: 한국어 질의의 BM25 점수가 모두 0.0이었고, 엔티티 추출이 한국어 한 문장을 통째로 엔티티로 잡아 무관한 기억에 가산점 0.309를 줬다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## hindsight

- [[hindsight]] 기본 임베딩 `BAAI/bge-small-en-v1.5`는 영어 전용이라 한국어 질문에서 정답이 semantic 6등이었고, `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`로 바꾸니 2등이 됐다(world 사실 23개, 1회). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[hindsight]]의 임베디드 PostgreSQL(pg0) BM25는 영어 사전이라 한국어 질문에 후보 1~4개만 올렸고, `HINDSIGHT_API_TEXT_SEARCH_EXTENSION_NATIVE_LANGUAGE=simple`에서도 조사 때문에 같았다. 문서에 따르면 pgroonga·pg_search는 외부 PostgreSQL이 필요하다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[hindsight]]의 기본 재정렬 모델 `hindsight-ai/hs-rerank-1`은 한국어 질문과 영어로 저장된 사실을 0.97로 맞붙여, 두 설정 모두 정답이 최종 3위 안이었다(질문 7개, 1회). 다국어 재정렬이 약한 임베딩·BM25를 덮은 사례. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- [[hindsight]] + 로컬 qwen3:8b: 추출 프롬프트에 번역 금지가 있어도 한국어 대화 둘 중 하나가 두 번 다 영어로 저장됐다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## cognee

- [[cognee]] 키 없는 GLiNER 추출(`fastino/gliner2.5-base-v1`)은 한국어 문서에서 엔티티를 셋만 뽑았고 `김다니엘이`, `박민아는`, `서울 사무실에서`처럼 조사가 붙었다. 한국어 문서에서 나온 관계는 없었다(문서 3개, 1회). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- [[cognee]]에서 생각을 끈 로컬 qwen3:8b는 한국어 엔티티 6개를 조사 없이 뽑고 `김다니엘 --writes--> 결제 어댑터` 같은 관계를 만들었지만, 영문 표기(`daniel kim`, `payment adapter`)와 한 노드로 합치지 않았다(1회). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- [[cognee]]의 키 없는 기본 임베딩 `perplexity-ai/pplx-embed-v1-0.6b`(685MB, 다국어)로 `-t CHUNKS -k 1` 검색을 하면 "결제 어댑터는 누가 작성했나요?"에 한국어 문서가 1위였다(문서 3개, 1회). [source: 2026-12-04-cognee | as-of: 2026-12-04]

## graphiti

- [[graphiti]] + `nomic-embed-text`: 한국어 질의 `프런트엔드 팀 테스트 러너`는 영어 문장으로 저장된 Vitest 사실을 상위 5개에서 찾지 못했고, 영어 질의는 1위로 찾았다. 추출 단계에서는 로컬 qwen3:8b가 영어 `the frontend team`·`Minji`를 한국어 엔티티 `프런트엔드 팀`·`민지`에 합쳤다(사실 7개, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[graphiti]]는 에피소드가 쓰인 언어로 추출하라는 지시를 프롬프트에 붙인다(`get_extraction_language_instruction`). 한국어 메모의 사실은 한국어 문장으로 저장됐다(1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## openviking

- [[openviking]] 기본 로컬 임베딩 `bge-small-zh-v1.5-f16`(512차원, 중국어용)은 한국어 질의 8개 모두에서 같은 문서를 1위로 냈다. 한국어 문서끼리는 점수가 0.86~0.90, 영어 문서는 0.64 근처로 몰려 내용이 아니라 글자 종류로 갈렸다(원문 5개, 질의 12개 중 1위 4개, 1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 같은 폴더·질의에서 임베딩만 다국어 `bge-m3`(1024차원)로 바꾸니 12개 모두 1위였고 한국어 질의 → 영어 문서, 영어 질의 → 한국어 문서도 찾았다(1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[openviking]]은 문서에 따르면 밀집 벡터만 쓰고 BM25 대체가 없다. 낱말 일치는 `ov grep`으로 따로 찾는다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[openviking]]의 폴더 요약은 원문 언어를 따라 한국어 문서는 한국어로 쓰였다(로컬 qwen3:8b, 1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]

## orama

- 브라우저 검색 라이브러리 [[orama]]의 기본 토크나이저(`english`)는 한글을 구분자로 버려 한국어 질의 16개가 모두 0건이었다. 오류나 경고가 없다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- [[orama]] 레포의 실험용 `korean` 토크나이저는 `Intl.Segmenter('ko')`로 낱말만 자른다(형태소 분석 아님, npm 3.1.18에는 없음). 앞부분 일치 덕에 '스킬'이 '스킬을'을 찾았고(51건, 부분 문자열과 같음), 낱말 뒷부분 '라우저'는 0건이었다. 소문자화가 없어 `mcp` 4건·`MCP` 36건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- [[orama]]에 한글을 겹치는 두 글자로 자르는 토크나이저를 직접 넣고 `threshold: 0`을 주면 한국어 질의 16개 중 14개가 부분 문자열 검색과 건수까지 같았다('라우저' 23건). 글자 조각 색인이 조사·부분 낱말에 덜 걸린다는 메모리 묶음 결과와 같은 방향이다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 조사를 붙인 질의 '스킬을'은 [[orama]] 세 방식 모두 '스킬을'이라고 적힌 10편만 찾았다. 낱말 단위 토크나이저에 `tolerance: 1`을 주면 '텔레메트리가'가 2건에서 25건이 돼 한 글자 조사를 오타처럼 흡수했다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- [[orama]] 임베딩 플러그인의 Universal Sentence Encoder는 한글만 든 질의 둘('브라우저 자동화', '토큰 아끼기')을 코사인 1의 같은 벡터로 만들었다. 영어 전용 임베딩은 한국어에서 못 쓴다는 사례가 하나 더 늘었다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## leann

- [[leann]]의 기본 임베딩 `all-MiniLM-L6-v2`는 Fieldbook 위키에서 한국어 질문 6개 중 5위 안 3개·1위 0개, 합성 문서에서는 한국어가 낀 질문 7개를 모두 놓쳤다. `intfloat/multilingual-e5-small`로 바꾸면 위키 한국어 6개 중 4개가 5위 안에 들었다(1회). [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[leann]]에서 Ollama `bge-m3`는 전수 비교로 합성 질문 10개 중 8개를 맞혔지만, 다시 계산하는 색인에서는 질문당 27~72초가 걸려 쓰기 어려웠다(조각 2,664개). [source: 2026-12-04-leann | as-of: 2026-12-04]

## lightrag

- [[lightrag]](qwen3:8b 추출, `SUMMARY_LANGUAGE=Korean`, 1회): 엔티티 설명은 한국어로 써졌지만 이름이 글자 그대로 같아야 합쳐져서 `민지`/`Minji`, `결제 어댑터`/`payment adapter`, `토스페이먼츠 sdk`/`toss payments sdk`가 따로 섰다. 조사가 붙은 검색어 예시 `장바구니가`, `접근성은`, 용언 `갱신했다`가 엔티티가 됐다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- [[lightrag]]의 임베딩은 `bge-m3`(1024차원, README가 로컬용으로 권함)를 썼다. 한국어 검색 순위는 따로 재지 않았다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]

## PDF parsers

- PDF 파서 단계에서 한국어 낱말이 갈라진다: 한국어는 낱말 중간에서 줄이 바뀌는데 [[docling]]과 [[opendataloader-pdf]]는 줄을 이을 때 공백을 넣어 "쓸 수 있습니다"가 "쓸 수 있습 니다"가 됐다(줄바꿈이 낱말을 가른 11곳 중 11곳). [[markitdown]]은 공백 대신 문단을 갈랐다. 키워드 검색에서 "있습니다"로 안 걸리는 문장이 생긴다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 한국어 스캔본 OCR: [[docling]] 기본 엔진 RapidOCR은 언어 기본값이 `ch`라 4.9%만 맞았고, EasyOCR `ko,en`으로 71.4%("벼룩시장"→"벼륙시장", 첫 문단 누락)였다(기준 185자, 1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## vectorless-search

- 한국어 위키 526개 문서에서 조사 붙은 한국어 질문 3개는 FTS5 trigram·unicode61·`bge-m3` 모두 상위 3개 안에 3개를 넣었고 `rg`는 2개였다(질문 문장을 띄어쓰기로 잘라 OR, 1회). [[vectorless-search]] [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 바꿔 말한 한국어 질문 3개는 `bge-m3` 2개, unicode61 1개, `rg` 1개, trigram 0개였다(1회). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 이 측정에서는 FTS5 trigram(6/12)이 unicode61(7/12)보다 하나 적었다. (추정) 질문을 문장째 넣어 흔한 말끝 토막이 순위를 흐린 것으로 보이며, 조사 뗀 명사 질의로는 재지 않았다. trigram 색인은 48.5MB로 unicode61 23.5MB의 두 배였다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 영어로 한국어 문서를 묻는 3문항은 `bge-m3` 2개, `rg` 1개, FTS5 둘 다 0개였다(1회). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- 에이전트 검색(`claude -p`, Grep·Glob·Read)은 한국어 바꿔 말하기를 `(다운로드|내려받|download).{0,40}(분|min)` 같은 패턴으로 풀어 5문항 모두 1위로 찾았다(1회). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## supermemory

- [[supermemory]]도 한국어 대화를 영어 기억으로 저장했다(qwen3:8b, Haiku 모두. Haiku는 사람 이름 "준호"만 한글 유지, 각 1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- 기본 임베딩 `Xenova/bge-base-en-v1.5`는 영어 전용이라 한국어 질의 7개 중 1위 2개(원문 조각이 우연히 걸림), Ollama `bge-m3`로 바꾸면 5개(qwen3:8b)·6개(Haiku), 3위 안 7개. 문서는 로컬 `Xenova/bge-m3`도 권한다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- hybrid 검색이 한국어 원문 조각을 함께 돌려줘서, 기억이 영어여도 조각이 답을 품었다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]

## Workarounds

- `intent:`/`lex: 그리드 스크롤`/`vec: 행이 많으면 표 스크롤이 끊기는 문제`처럼 질의를 직접 나눠 쓰면 정답이 0.99로 1위가 됐다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 키워드 `lex:`에는 조사 없는 명사형(`그리드 스크롤`)을 쓰고, `vec:`에는 의미를 풀어 쓴 한 문장을 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 임베딩을 Qwen3-Embedding-0.6B로 바꾸면 "표가 느려지는 문제"에서 정답이 1위로 올랐다. 나머지 두 질문은 기본 모델과 같았다(문서 4개, 참고용). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) 에이전트가 검색어를 lex/vec로 나눠 쓰게 하면 한국어 질의 확장 문제를 피하기 쉽다는 것이 원문의 판단이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 조사 붙은 한국어는 부분 문자열 검색이 낫다: [[agentsview]] CLI 기본 `session search`가 "로그인해야", "재로그인이"를 찾았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 바꿔 말한 질의([[agentmemory]] "로그아웃 반복" 0건)는 키워드로 못 찾는다. 같은 세션을 영어 "logout loop"로는 찾았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- trigram 검색([[engram]])에는 조사 없는 명사 몇 개나 영어 식별자 일부(`authCli` → 2건)로 묻게 에이전트 지침에 적는다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 추출형 메모리에 한국어 대화를 넣을 때: [[mem0]]는 `infer=False` + 다국어 임베딩(`bge-m3`)으로 쓴다. 추출을 맡기면 기억이 영어로 저장되고 `nomic-embed-text`로는 한국어 질의 7개 중 1위 0개였다(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 기본 임베딩이 영어·중국어용이면 다국어 모델로 바꾼다: [[openviking]] `bge-small-zh-v1.5-f16` 1위 4/12 → `bge-m3` 12/12, [[hindsight]] `BAAI/bge-small-en-v1.5` semantic 6등 → `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` 2등(각 1회). [source: 2026-12-04-openviking | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Not checked

- 확인 못 함: Qwen3-Embedding 효과를 더 큰 한국어 코퍼스와 정답 라벨로 재는 일. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 확인 못 함: 질의 확장 오역이 어떤 입력에서 일어나는지의 규칙, 키워드 검색이 조사 때문에 실패하는 원인(토크나이저·FTS5 설정). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 확인 못 함: 에이전트가 한국어 질의를 영어로 바꿔 modern-web-guidance에 묻는 층이 잘 동작하는지. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 확인 못 함: agentsview cppjieba 사이드카로 조사 붙은 낱말을 웹 화면에서 찾는지(CMake 3.19+와 C++14 컴파일러 필요), 의미 검색의 한국어 질의 품질. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 확인 못 함: agentmemory에서 벡터(임베딩)를 켰을 때 바꿔 말한 한국어 질의가 찾아지는지. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (추정) [[thinkrail]] `spec_search`는 임베딩 없는 BM25F이고 비ASCII 단어는 어간 처리하지 않아(문서), 한국어 스펙은 조사가 붙은 어절 그대로 색인될 것이다. 문서는 바꿔 말하기·다른 언어는 에이전트가 표현을 바꿔 다시 찾을 일이라고 적는다. 확인 안 함. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Related

- [[qmd]] — 한국어 회의록으로 세 검색 모드를 비교한 도구.
- [[modern-web-guidance]] — 영어 질의만 받는 가이드 검색.
- [[hybrid-search]] — 키워드와 벡터를 합치는 방식 일반.
- [[embeddings]] — 한국어용 임베딩 모델 교체.
- [[agentmemory]] — 띄어쓰기 토큰 + 앞부분 일치 BM25로 조사 붙은 꼴을 찾는 세션 기억 검색.
- [[claude-mem]], [[mempalace]], [[deja-vu]], [[ai-memory]], [[engram]] — 2026-12-04 메모리 묶음의 한국어 검색 결과(글자 조각 색인, trigram, 다국어 임베딩).
- [[agentsview]] — FTS5 낱말 단위 대 부분 문자열, CJK 사이드카.
- [[agent-memory]] — 세션 기록을 찾는 도구 비교.
- [[thinkrail]] — 단어 기반 `spec_search`(BM25F, 비ASCII 어간 처리 없음, 문서).
- [[mem0]], [[hindsight]], [[cognee]], [[graphiti]], [[openviking]] — 메모리 플랫폼의 한국어 저장 언어·임베딩·BM25 결과(로컬 qwen3:8b, 1회씩).
- [[orama]], [[leann]], [[lightrag]], [[docling]], [[opendataloader-pdf]], [[markitdown]], [[vectorless-search]] — 2026-12-04 RAG·문서 검색 묶음의 한국어 결과(한글을 버리는 기본 토크나이저, 영어 전용 기본 임베딩, 한영 표기가 따로 서는 엔티티, 줄바꿈에서 갈라지는 낱말과 스캔본 OCR, 같은 코퍼스의 FTS5·벡터 비교).
