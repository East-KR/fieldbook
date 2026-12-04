---
name: pageindex
description: PDF마다 쪽 범위·요약이 달린 목차 트리를 만들고 LLM 에이전트가 트리를 읽어 열 쪽을 고르는 벡터 없는 RAG 엔진(Python SDK). 로컬 모드를 Ollama에 붙이는 법, 색인·질의의 LLM 호출 수와 토큰, BM25·임베딩과의 비교, Cloud 전용 기능을 볼 때 읽는다.
aliases: ["PageIndex", "pageindex", "VectifyAI/PageIndex", "페이지인덱스", "vectorless RAG", "reasoning-based RAG", "목차 트리 RAG", "tree index"]
metadata:
  type: tool
  repo: VectifyAI/PageIndex
  homepage: https://pageindex.ai
  license: MIT
  tags: [AI, RAG, 로컬 LLM, 로컬 검색]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-pageindex]
  goals: [llm-app, context-cost]
  use_when: "목차가 뚜렷한 긴 글자 층 PDF(명세·보고서)에 근거 쪽과 함께 답해야 하고 질문당 토큰을 넉넉히 쓸 수 있을 때. 질문 낱말이 본문과 어긋나도 노드 요약이 이어 줘서 9문항을 모두 맞혔다(로컬 qwen3:8b, 1회)."
  avoid_when: "50쪽 안쪽 문서에 낱말이 겹치는 질문(BM25 상위 3쪽이 정답 쪽 9/9, 입력 토큰 9.3분의 1), 스캔 PDF(로컬 모드는 거절), 에이전트에 MCP 주소로 붙이려 할 때(호스팅 MCP는 Cloud 전용), 질문 수가 많아 토큰이 아까울 때."
  install_risk: medium
  cost: "설치 81 패키지·venv 371MB, 색인 109쪽에 LLM 102회·입력 97,756·출력 13,917토큰·677초, 질의 9문항에 26회·입력 170,649토큰·문항당 13.1~51.9초(로컬 qwen3:8b, 1회)"
  evidence: one-run
---

## Current picture

- PageIndex는 문서를 조각내 임베딩하지 않고 문서마다 제목·쪽 범위·요약이 달린 트리를 만들며, 질의 때 에이전트가 `get_document_structure`로 트리를 받고 `get_page_content`로 쪽 범위를 열어 답한다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 써 본 버전은 v0.8.4(e08feb5), MIT, 스타 40,882(2026-12-04). macOS 26.6.2, Apple M5 Pro 48GB, Python 3.12, Ollama 0.32.5의 `qwen3:8b`(생각 끔)로 클라우드 키 없이 색인과 질의가 끝까지 돌았다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 색인(1회): 공개 PDF 3개 109쪽에 LLM 호출 102회, 입력 97,756·출력 13,917토큰, 677.0초. 쪽당 약 1,025토큰·6.2초. 호출은 거의 전부 노드 요약이고 구조 추출에는 LLM을 쓰지 않았다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 질의(1회): 질문 9개에 LLM 호출 26회(문항당 2~3회), 입력 170,649·출력 2,151토큰, 문항당 입력 11,123~26,900토큰·13.1~51.9초. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 같은 질문을 쪽 단위 BM25 상위 3쪽 + LLM 1회로 답하게 하면 입력 18,327토큰이었다. PageIndex가 9.3배다. `nomic-embed-text` 상위 3쪽은 18,533토큰. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 정답 쪽 포함은 PageIndex 7/9, BM25 9/9, 임베딩 8/9. 답이 맞은 것은 PageIndex 9/9, BM25 7/9, 임베딩 8/9(채점은 원문 대조, 질문 9개). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- PageIndex가 정답 쪽을 안 연 두 문항은 트리의 노드 요약만으로 맞혔다. 답이 색인 때 모델이 쓴 요약에 기댄다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 가장 중요한 주의점: 모델을 지정하지 않으면 기본 색인 모델이 OpenAI `gpt-6-luna`라 `OPENAI_API_KEY`를 쓰고 문서 내용이 OpenAI로 나간다. 저장되는 쪽 글은 PyPDF2 추출본이라 RFC의 `MUST NOT` 같은 낱말이 문장에서 빠져 쪽 끝으로 몰린다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 스캔 PDF, 호스팅 MCP 서버, 폴더·컬렉션·메타데이터, 상자 인용은 Cloud 전용이다(README·코드 기준, 키 필요라 실행하지 않음). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- [[vectorless-search]]가 "목차 트리는 질의 비용이 클 것"이라고 추정만 했던 것을 이 글이 실측했다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Baseline comparison, Local vs Cloud, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 목차가 뚜렷한 긴 PDF에 근거 쪽과 함께 답해야 할 때. 질문 낱말이 본문에 없는 문항(R3 "secret access token")에서 세 방식 중 PageIndex만 맞는 결론을 냈다(1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (판정) 작은 문서에는 과하다: 15~48쪽 문서에서 BM25 상위 3쪽이 정답 쪽을 9/9 가져왔고 입력 토큰은 9.3분의 1이었다(1회). 문서가 컨텍스트에 통째로 안 들어가는 크기에서의 이득은 재지 않았다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (판정) 채팅 모델 품질에 민감하다: `qwen3:8b`는 쪽을 열지 않고 답하거나(N1), 틀린 쪽을 열었고(R3), `citations=True`에도 cite 태그는 9개 답 중 4개에만 붙었으며 없는 `block` 값을 지어냈다(1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (판정) install_risk medium: 설치는 venv 안에서 끝나고 설치 스크립트·텔레메트리 코드는 찾지 못했지만, 기본 모델이 OpenAI라 설정 없이 쓰면 문서 내용이 외부로 나간다. 낮추는 법: `index`와 `chat` 양쪽에 모델과 `backend`를 적는다. 주의점은 [[cautions-medium-2]] 224번, [[cautions-low-2]] 482·483번. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (판정) 비용: 색인에 든 111,673토큰(입력+출력)은 PageIndex 질문 약 6개 분량이고, 질문 하나 평균 입력은 18,961토큰(BM25 방식 2,036토큰)이었다(1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (판정) [[qmd]]·[[orama]] 같은 키워드·하이브리드 색인과 달리 색인과 질의 모두 LLM 호출이 필요하다. 문서 묶음 전체에서 문서를 고르는 일(`browse_documents`)은 이번에 쓰지 않았다(doc_id 지정). [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## What it is

- Python SDK `pageindex` 0.8.4. `PageIndexClient` 하나로 로컬(자기 LLM)과 Cloud(PageIndex API 키) 모드를 쓴다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) README는 트리 구조를 PDF 레이아웃에서 LLM 없이 뽑고 색인 모델은 노드 요약과 다듬기만 한다고 설명한다. 실행에서도 색인 호출은 요약 프롬프트("You are given a text chunk from a document...")와 문서 설명 1회였다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 트리 노드 필드: `title`, `node_id`, `start_index`, `end_index`, `summary`, `nodes`, 그리고 합쳐진 하위 절 제목 목록 `key_items`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 에이전트 도구 4개: `browse_documents`, `get_document`, `get_document_structure`, `get_page_content`. 실험에서 불린 것은 뒤의 둘뿐이다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 에이전트는 노드 ID가 아니라 쪽 범위(`pages: "18-19"`)로 읽는다. 연 노드를 알려면 연 쪽을 트리의 쪽 범위에 대 봐야 한다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 로컬 저장소는 문서마다 `doc.json`, `tree.json`, `pages.json`이고 기본 위치는 `./.pageindex`다. 3개 문서에 368KB였다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 모델 이름은 LiteLLM 규칙이고 채팅 에이전트는 openai-agents의 `LitellmModel`로 돈다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) README 수치: 색인 약 $0.001/쪽(gpt-5.6-luna), FinanceBench 98.7%, PDF 통째 입력 대비 질의 비용 2.1배(52쪽)~16.6배(420쪽) 절감. 모두 상용 모델 기준이며 이 글의 로컬 수치와 섞지 않는다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 .venv` 뒤 `uv pip install --python .venv/bin/python -e repos/pageindex`. 패키지 81개, 캐시가 있어 1.3초. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- Ollama 연결(동작 확인): `PageIndexClient(index={"model": "openai/qwen3:8b", "backend": {"api_base": "http://127.0.0.1:37923/v1", "api_key": "ollama", "reasoning_effort": "none"}, "storage_path": "store", "summary_concurrency": 4}, chat={"model": "openai/qwen3:8b", "backend": {"base_url": "http://127.0.0.1:37923/v1", "api_key": "ollama"}})`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 색인: `client.submit_document("x.pdf")`가 `doc_id`와 `usage`(토큰)를 돌려준다. 트리는 `client.get_document_structure(doc_id)`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 질의: `client.chat(question, doc_id=doc_id, reasoning_effort="none", citations=True)`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- `reasoning_effort="none"`은 색인·채팅 146회 호출 모두에 실렸고 생각 토큰은 0이었다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- `summary_concurrency` 기본값은 128이다. Ollama 하나에는 4로 낮춰 돌렸다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 호출 수는 `litellm.completion`·`litellm.acompletion`을 감싸 셌고, 합계가 `submit_document`의 `usage`와 일치했다. LiteLLM 콜백(`litellm.callbacks`)으로 세면 호출 하나가 빠졌다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 실행 환경변수: 가짜 HOME, `LITELLM_LOCAL_MODEL_COST_MAP=True`, `LITELLM_TELEMETRY=False`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Observed results

- 색인: Attention 논문 15쪽 → 노드 14개·호출 14회·입력 17,009·출력 1,779토큰·100.5초. RFC 9562 46쪽 → 48개·42회·40,379·5,608·269.8초. NIST AI RMF 48쪽 → 47개·46회·40,368·6,530·306.7초. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- RFC 9562 트리는 PDF 책갈피와 거의 같았다. 논문 트리는 Introduction·Background가 "Model Architecture" 아래로 들어갔고 "Training" 요약에 앞 절 내용이 섞였다. NIST 트리는 부록 A·B가 "Appendix C" 노드 밑에 달렸다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 질의 흐름은 매번 호출 1 `get_document_structure` → 호출 2 `get_page_content` → 호출 3 답. R1의 세 호출 입력은 1,658 / 10,570 / 11,957토큰으로, 트리 전체(요약 포함)가 둘째 호출부터 계속 실린다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- N1("four functions of the AI RMF Core")은 쪽을 열지 않고 트리 요약만으로 2회 호출에 답했다(정답). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- R3("UUID를 secret access token으로 써도 되나")은 정답 34쪽 대신 46쪽(감사의 글)을 열었지만 "8. Security Considerations" 노드 요약의 "must not be used as security capabilities"로 맞는 결론을 냈다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- cite 태그는 9개 답 중 4개(A1, A2, A3, N3)에 붙었고 `block="8"` 같은 없는 값을 붙였으며 N3는 `<doc cite=...>`로 태그가 깨졌다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 여러 작업이 같이 쓰는 Ollama(11434)에서는 호출 하나가 520초까지 걸려 멈췄고, 전용 인스턴스(127.0.0.1:37923)로 옮겨 쟀다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Baseline comparison

- 기준선: 쪽 하나를 조각 하나로, `rank-bm25`와 `nomic-embed-text`로 상위 3쪽을 골라 같은 `qwen3:8b`를 1회 호출. 쪽 글은 PageIndex가 저장하는 것과 같은 PyPDF2 추출본. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 합계: PageIndex 호출 26·입력 170,649토큰·LLM 260.5초 / BM25 호출 9·18,327토큰·38.0초 / 임베딩 호출 9·18,533토큰·35.8초. 임베딩 색인은 109쪽에 3.5초. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- BM25는 R3에서 정답 34쪽을 가져왔지만 모델이 "UUID는 보안 권한으로 쓸 수 있다"고 원문과 반대로 답했다. 추출된 글에서 `SHOULD NOT`·`MUST NOT`이 문장을 벗어났기 때문이다. BM25의 R2 오답은 F를 6개만 쓴 값. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 임베딩은 R3에서 35·31·4쪽을 가져와 정답 쪽을 놓쳤고 답도 틀렸다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Local vs Cloud

- 로컬 모드는 글자 층 있는 PDF만 받는다. 글자 층 없는 PDF는 LLM 호출 없이 `Failed to submit document: PDF has no content. All pages are blank.`로 거절됐다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) Cloud는 스캔·그림 많은 문서를 OCR 단계 없이 쪽을 그림으로 읽어 처리한다고 README가 설명한다. 로컬에는 OCR도 그림 읽기도 없다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) 호스팅 MCP 서버는 Cloud 전용이다. 로컬에는 Claude Agent SDK용 프로세스 내부 `as_claude_mcp()`와 `agent_tools()`·`as_openai_tools()`·`as_anthropic_tools()`가 있다(실행하지 않음, [[mcp]]). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (코드 기준) 로컬에서 부르면 cloud-only 오류가 나는 것: 폴더, 컬렉션, 메타데이터 필터·스키마, `get_block`, `get_page_image`, `get_document_image`, outline 계열, `update_document`, `submit_query`/`get_retrieval`. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) Cloud 전용: `citations="cite_with_boxes"`(근거 상자), Page Search API, Page Extract API. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (문서 기준) `pageindex[claude]`와 `claude-code/haiku` 같은 모델 이름으로 Claude 구독을 쓸 수 있다. 이번에는 쓰지 않았다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Limits and gotchas

- 저장되는 쪽 글(`pages.json`)은 PyPDF2 추출본이다. RFC 9562 34쪽에서 "Implementations SHOULD NOT assume..."의 요구 수준 낱말이 빠져 쪽 끝에 `SHOULD NOT MUST NOT MUST NOT`으로 몰렸다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (코드 기준) 트리는 pdfium 기반 자체 파서(flash)로 만들고 쪽 글만 PyPDF2로 뽑는다. 요약이 왜 "must not"을 제대로 적었는지는 확인하지 못했다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 트리 전체가 요약과 함께 한 번에 와서 RFC 46쪽 문서에 약 8.9천 토큰이 매 호출에 실린다. Ollama 컨텍스트는 32,768이었고 최대 호출 입력은 14,856토큰이었다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 측정은 질문 9개·문서 3개·각 1회이고 질문을 쓴 쪽이 문서를 아는 상태였다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Security and privacy

- 모델을 지정하지 않으면 기본 색인 모델은 `gpt-6-luna`이고 `OPENAI_API_KEY`가 필요하다. 로컬로만 쓰려면 `index`와 `chat` 양쪽에 모델과 `backend`를 적는다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (코드 기준) `pageindex/utils.py`에 LiteLLM 모델 표를 `raw.githubusercontent.com/BerriAI/litellm`에서 받는 경로가 있고 `LITELLM_LOCAL_MODEL_COST_MAP`을 주면 건너뛴다. 이 값을 준 채로만 돌렸다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (코드 기준) 채팅 에이전트는 `RunConfig(tracing_disabled=True)`로 돌고, 텔레메트리 코드는 찾지 못했다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 가짜 HOME에는 파일이 생기지 않았다. 폴더 밖에 남은 것은 uv 캐시뿐이다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Use cases

- 긴 명세서에서 정의·숫자가 적힌 절과 쪽을 찾기: RFC 9562로 해 봤고 숫자·정의 질문은 맞는 절을 열어 답했다. 답의 쪽은 원문 PDF로 다시 확인해야 한다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (아이디어) 레거시 시스템의 화면 정의서·인터페이스 명세 PDF에 쪽 번호까지 묻기([[legacy-modernization]]). 스캔본이면 로컬 모드는 받지 않는다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- (아이디어) 채팅 없이 트리 JSON만 문서 지도로 쓰거나, BM25로 고른 쪽에 해당 노드 요약을 덧붙이기. [source: 2026-12-04-pageindex | as-of: 2026-12-04]

## Related

- [[vectorless-search]]: 벡터 없이 찾는 네 갈래 중 목차 트리 방식. 그 글은 PageIndex를 실행하지 않았다. [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- [[qmd]], [[orama]]: LLM 없이 도는 키워드·하이브리드 색인 쪽 대안([[hybrid-search]]). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- [[cognee]], [[graphiti]]: 색인 때 LLM으로 구조를 뽑는 다른 방식(그래프). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
