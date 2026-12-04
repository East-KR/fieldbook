---
name: 2026-12-04-pageindex
description: "원문 글: PageIndex, 목차 트리 RAG를 로컬로 재 보기. PDF마다 목차 트리를 만들어 두고, 질문이 오면 LLM이 그 트리를 보고 읽을 쪽을 고르는 벡터 없는 RAG 엔진이에요."
metadata:
  type: "article"
  title: "PageIndex, 목차 트리 RAG를 로컬로 재 보기"
  date: "2026-12-04"
  repo: "VectifyAI/PageIndex"
  tags: ["AI", "RAG", "로컬 LLM", "로컬 검색"]
  reading_minutes: 13
  byline: "github.com/VectifyAI/PageIndex 읽는 데 13분 v0.8.4 (e08feb5)"
  human_page: "../../site/2026-12-04-pageindex.html"
---

# PageIndex, 목차 트리 RAG를 로컬로 재 보기

PDF마다 목차 트리를 만들어 두고, 질문이 오면 LLM이 그 트리를 보고 읽을 쪽을 고르는 벡터 없는 RAG 엔진이에요.

## 요약

PageIndex는 PDF를 조각내 임베딩하는 대신 목차 트리를 만들어 두고, 질문이 오면 LLM이 트리를 읽고 열어 볼 쪽을 고르는 RAG 엔진이에요. 클라우드 키 없이 로컬 `qwen3:8b`로 공개 PDF 세 개를 색인하고 질문 아홉 개를 던져, 호출 수와 토큰을 BM25·임베딩 방식과 나란히 쟀어요.

**판정: 조건부로 추천해요** 목차가 뚜렷한 긴 PDF를 근거 쪽과 함께 답해야 하고 질문당 토큰을 넉넉히 쓸 수 있을 때 맞아요. 50쪽 안쪽 문서에서는 BM25 상위 3쪽보다 입력 토큰이 9.3배 들었어요. 수치는 모두 로컬 8B 모델로 1회씩 돌린 결과예요.

### 어떻게 동작하나요

1. **구조 뽑기**: PDF 레이아웃과 책갈피에서 LLM 없이 목차 뼈대를 잡아요.
2. **요약 붙이기**: 색인 모델이 노드마다 요약을 써요. 호출은 거의 다 여기서 나와요.
3. **트리 읽기**: 질문이 오면 에이전트가 `get_document_structure`로 트리를 통째로 받아요.
4. **쪽 열기**: `get_page_content`에 쪽 범위를 줘서 그 쪽의 글을 가져와요.
5. **답 쓰기**: 읽은 쪽을 근거로 답하고 쪽 번호를 인용해요.

### 추정을 숫자로 바꾸고 싶었어요

Fieldbook의 벡터 없이 찾기 글에서 목차 트리 방식은 README만 읽고 넘어갔어요. 물을 때마다 LLM이 추론하니 질의 비용이 클 거라고 추정만 적어 뒀죠. 이번에는 PageIndex를 직접 돌려서 그 비용을 재 봤어요.

조건은 클라우드 키도 호스팅 서비스도 쓰지 않는 거였어요. 이 맥의 Ollama에 올린 `qwen3:8b` 하나로 색인부터 답변까지 갔어요. README의 벤치마크는 큰 상용 모델 기준이라 아래 숫자와 섞어 읽으면 안 돼요.

**벡터 RAG**

- 문서를 조각으로 잘라 임베딩해요
- 질문과 비슷한 조각을 가져와요
- 색인이 빠르고 질의가 싸요

**PageIndex**

- 쪽 범위와 요약이 달린 트리를 만들어요
- LLM이 트리를 읽고 열 쪽을 골라요
- 색인과 질의 모두 LLM을 여러 번 불러요

### 로컬 모델은 설정만으로 붙었어요

모델 이름이 LiteLLM 규칙을 따라서 `openai/qwen3:8b`라고 적고 `backend`에 Ollama 주소를 넣으면 끝이에요. qwen3는 생각 단계가 켜져 있으면 느린데, `reasoning_effort`에 `none`을 주자 호출 146번 모두에 그대로 실렸고 생각 토큰은 0이었어요.

여러 작업이 같이 쓰는 Ollama에서는 호출 하나가 520초씩 걸리며 멈춰서, 전용 인스턴스를 따로 띄워 쟀어요. 호출 수는 LiteLLM의 두 함수를 감싸서 셌는데, 합계가 PageIndex가 돌려주는 `usage`와 한 자리까지 같았어요.

- 81 패키지: 설치, 가상환경 371MB
- 146 호출: 실패 0, 모두 생각 끔
- 368 KB: 세 문서의 저장소, 파일만

```
client = PageIndexClient(
  index={"model": "openai/qwen3:8b",
         "backend": {"api_base": BASE, "api_key": "ollama",
                     "reasoning_effort": "none"},
         "summary_concurrency": 4},
  chat={"model": "openai/qwen3:8b",
        "backend": {"base_url": BASE, "api_key": "ollama"}})
```

### 109쪽을 색인하는 데 호출 102번

15쪽 논문, 46쪽 RFC 9562, 48쪽 NIST AI 위험관리 프레임워크를 넣었어요. 호출은 거의 다 노드 요약을 쓰는 요청이었고 구조를 잡는 데는 LLM을 쓰지 않았어요. 쪽당으로는 1,025토큰쯤, 6.2초예요.

RFC의 트리는 PDF 책갈피와 거의 같았어요. 나머지 둘은 덜 깔끔했죠. 논문에서는 Introduction과 Background가 Model Architecture 아래로 들어갔고, NIST 문서에서는 부록 A와 B가 Appendix C 노드 밑에 달렸어요. 쪽 범위는 대체로 맞아서 질의에는 지장이 없었어요.

*[그림] RFC 9562로 만든 트리 48개 노드와 각 노드가 덮는 쪽 범위예요. 저장된 트리 JSON을 읽어 직접 그렸어요.*

- 102 호출: 세 문서 색인 (1회)
- 97,756 / 13,917 토큰: 색인 입력 / 출력
- 677 초: 109쪽, 임베딩 색인은 3.5초

### 에이전트는 쪽 번호로 읽어요

질문마다 흐름이 같았어요. 첫 호출에서 트리를 받고, 둘째 호출에서 쪽 범위를 열고, 셋째 호출에서 답을 써요. UUIDv7의 타임스탬프 필드를 묻자 5.7절 노드의 범위인 18~19쪽을 정확히 열었어요.

노드 ID가 아니라 쪽 번호로 읽기 때문에, 어느 노드를 열었는지는 연 쪽을 트리에 다시 대 봐야 알 수 있어요. 그리고 트리 전체가 요약째로 오니까 둘째 호출부터 9천 토큰 가까이가 계속 실려 다녀요.

- 26 호출: 질문 9개, 질문당 2~3번
- 11,123~26,900 토큰: 질문 하나의 입력
- 13.1~51.9 초: 질문 하나 (1회)

```
call 1: get_document_structure({"doc_name":"rfc9562.pdf","part":1})
call 2: get_page_content({"doc_name":"rfc9562.pdf","pages":"18-19"})
call 3: answer (71 tokens out)
pages opened: [18, 19]  gold: [19]  hit: True
calls 3, tokens in/out 24185/153, 29.9s
```

### 틀린 쪽을 열고도 맞힌 답

아홉 중 일곱은 정답 쪽을 열었어요. 나머지 둘이 눈에 띄어요. 하나는 쪽을 열지 않고 트리 요약만 보고 답했고, 다른 하나는 34쪽 보안 고려사항 대신 감사의 글이 있는 46쪽을 열었어요.

그런데 둘 다 답은 맞았어요. 색인 때 써 둔 노드 요약에 답이 들어 있었거든요. 질문 낱말이 본문에 없어도 요약이 이어 준다는 장점이자, 요약이 틀리면 답도 틀린다는 약점이에요. 인용 태그는 아홉 답 중 넷에만 붙었고, 없는 블록 번호를 지어 넣기도 했어요.

1. **질문**: UUID를 비밀 접근 토큰으로 써도 되나요?
2. **연 쪽**: 46쪽 감사의 글. 정답은 34쪽이에요.
3. **답의 출처**: 8절 노드 요약의 must not be used as security capabilities
4. **결론**: 쓰면 안 된다고 맞게 답했어요.

### BM25는 쪽을 찾고도 거꾸로 답했어요

같은 질문을 쪽 단위 BM25와 `nomic-embed-text` 임베딩에도 줬어요. 상위 3쪽을 넣고 같은 모델을 한 번 부르는 방식이에요. 쪽 찾기는 BM25가 아홉 개를 다 맞혔는데, 답은 PageIndex가 더 많이 맞혔어요.

차이는 추출된 글에서 났어요. RFC PDF의 SHOULD NOT, MUST NOT이 PyPDF2 추출에서 문장을 벗어나 쪽 끝으로 몰려요. 그래서 34쪽을 정확히 받은 모델이 UUID를 보안 권한으로 쓸 수 있다고 답했죠. PageIndex가 저장하는 쪽 글도 같은 추출본이라 똑같이 깨져 있었어요.

*[그림] 질문별 입력 토큰이에요. 로컬 qwen3:8b로 한 번씩 돌렸고, 답의 O/X는 원문과 대조해 매겼어요.*

- 9 / 9 정답: PageIndex, 정답 쪽은 7개만 엶
- 7 / 9 정답: BM25 상위 3쪽, 정답 쪽은 9개
- 8 / 9 정답: 임베딩 상위 3쪽
- 9.3 배: 입력 토큰 170,649 대 18,327

### Cloud에만 있는 것

로컬 모드는 글자 층이 있는 PDF만 받아요. 한 쪽을 그림으로 바꿔 글자 층 없는 PDF를 넣었더니 LLM을 부르지 않고 바로 거절했어요. README에 따르면 스캔 문서와 그림 많은 문서는 Cloud가 쪽을 그림으로 읽어 처리해요.

Claude Code나 Cursor에 주소로 붙이는 호스팅 MCP 서버도 Cloud 쪽이에요. 로컬에는 Claude Agent SDK에 끼우는 프로세스 내부용 연결과 Python 함수 도구만 있어요. Cloud는 PageIndex API 키가 필요해서 써 보지 않았어요.

**로컬 (직접 돌림)**

- 글자 층 있는 PDF만
- 쪽 단위 인용
- 파일 세 개로 저장
- Python 도구와 SDK 내부용 MCP

**Cloud (문서 기준)**

- 스캔·그림 문서, OCR 단계 없이 쪽을 그림으로 읽음
- 근거 위치에 상자를 그리는 인용
- 폴더·컬렉션·메타데이터
- 호스팅 MCP 서버, Page Search·Extract API

### 그래서 언제 쓸까요

목차 트리 방식의 질의 비용이 클 거라는 추정은 맞았어요. 대신 답이 어느 쪽에서 왔는지 호출 기록으로 따라갈 수 있고, 질문과 본문의 낱말이 달라도 요약이 이어 줘요. 수백 쪽짜리 표준 문서나 벤더 매뉴얼처럼 통째로는 컨텍스트에 안 들어가는 PDF에서 값을 할 방식이에요. 그 크기에서는 이번에 재지 않았어요.

트리만 따로 쓰는 길도 있어요. 제목, 쪽 범위, 요약이 든 JSON은 그 자체로 문서 지도라서, BM25로 고른 쪽에 해당 노드의 요약을 덧붙이는 식으로 섞을 수 있을 거예요. 아직 해 보지 않은 아이디어예요. 채팅 쪽에는 더 좋은 모델을 쓰라는 README의 권고도 빈말이 아니었어요. 8B 모델은 쪽을 안 열고 답하거나 인용 태그를 지어냈거든요.

- 색인에 한 번 든 111,673토큰은 PageIndex 질문 여섯 개 분량이에요
- 질문 하나 평균 입력은 18,961토큰, BM25 방식은 2,036토큰이었어요

### 써 보니

**된 것**

- `backend`와 `reasoning_effort`만으로 Ollama `qwen3:8b` 연결, 146번 호출 실패 0
- PDF 세 개 109쪽 색인과 트리 JSON 확인
- 질문 아홉 개의 도구 호출과 연 쪽 추적
- BM25·임베딩 방식과 호출 수·토큰·정답 비교
- 글자 층 없는 PDF가 거절되는 것 확인

**안 된 것 · 아쉬운 것**

- 질문당 입력 토큰이 단순한 방식의 9.3배
- 109쪽 색인에 677초
- 쪽을 안 열거나 틀린 쪽을 열고 요약으로 답한 질문 둘
- 저장된 쪽 글에서 MUST NOT 같은 낱말이 제자리를 잃음
- 세 트리 중 둘에서 절의 부모가 책갈피와 다름
- Cloud 기능과 수백 쪽 문서는 돌리지 않음

### 누구에게 맞을까요

**이럴 때 좋아요**

- 목차가 뚜렷한 긴 명세서·보고서에 근거 쪽까지 물을 때
- 질문 낱말과 본문 낱말이 자주 어긋날 때
- 답이 어디서 왔는지 호출 기록으로 따라가야 할 때

**이럴 땐 글쎄요**

- 50쪽 안쪽 문서에 낱말이 겹치는 질문
- 질문이 많아 질문당 토큰이 아까울 때
- 스캔 문서뿐일 때
- 에이전트에 MCP 주소로 바로 붙이고 싶을 때

### 어디에 써먹을 수 있을까

- **긴 명세서에서 근거가 되는 쪽까지 찾을 때** [해 봤어요]: RFC에서 숫자와 정의를 묻는 질문은 맞는 절을 열어 답했어요. 요구 수준 낱말이 깨져서 답의 쪽은 원문 PDF로 다시 확인해야 해요.
- **오래된 시스템의 설계 문서를 물을 때** [아이디어]: 글자 층이 있는 화면 정의서 PDF에서 조회 조건이 적힌 쪽 번호를 받는 용도예요. 스캔본은 로컬 모드가 받지 않고 해 보지는 않았어요.
- **트리만 만들어 다른 도구에 넘길 때** [아이디어]: `get_document_structure()`의 제목, 쪽 범위, 요약 JSON을 코딩 에이전트 컨텍스트에 넣거나 BM25 결과에 덧붙여요. 아이디어예요.
- **작은 문서에는 단순한 방식부터 쓸 때** [해 봤어요]: 50쪽 안쪽 문서에서는 BM25 상위 3쪽이 아홉 번 모두 정답 쪽을 가져왔고 토큰은 9분의 1이었어요. 트리가 값을 하는 길이는 재지 않았어요.

### 설치 전에 알아 둘 것

- [중간] 모델을 지정하지 않으면 기본 색인 모델이 OpenAI의 `gpt-6-luna`라서 문서 내용이 OpenAI로 나가요. 로컬로만 쓰려면 `index`와 `chat` 양쪽에 모델과 `backend`를 적으세요.
- [중간] 답이 색인 때 쓴 요약에 기댈 수 있어요. 인용된 쪽은 원문 PDF로 다시 확인하세요. 저장된 쪽 글은 PyPDF2 추출본이라 꾸며서 찍은 낱말이 자리를 잃어요.
- [낮음] 코드에 따르면 LiteLLM 모델 표를 GitHub에서 내려받는 경로가 있어요. `LITELLM_LOCAL_MODEL_COST_MAP=True`로 건너뛸 수 있고, 이번에는 이 값을 준 채로만 돌렸어요.

### 바로 시작하려면

모델과 backend를 양쪽에 다 적어야 로컬로만 돌아요.

```
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pageindex
ollama pull qwen3:8b
export LITELLM_LOCAL_MODEL_COST_MAP=True
# 위 본문의 PageIndexClient 예제에서 BASE만 http://127.0.0.1:11434/v1 로 바꿔 실행
```

## 세 줄 요약

- PageIndex는 문서를 조각내 임베딩하는 대신 쪽 범위와 요약이 달린 목차 트리를 만들어요. 질문이 오면 LLM이 트리를 읽고 열어 볼 쪽을 직접 고르죠. 클라우드 키 없이 Ollama의 `qwen3:8b`만으로 색인과 질의가 끝까지 돌았어요.
- 공개 PDF 세 개 109쪽을 색인하는 데 LLM 호출 102번, 677초가 들었어요. 질문 아홉 개에는 호출 26번에 입력 170,649토큰이 들어갔는데, 같은 질문을 BM25 상위 3쪽으로 답하게 했을 때의 18,327토큰보다 9.3배 많아요. 답은 PageIndex가 아홉 개 모두, BM25가 일곱 개, 임베딩이 여덟 개 맞혔고요.
- 목차가 뚜렷한 긴 PDF를 근거 쪽과 함께 답해야 하고, 질문당 토큰을 넉넉히 쓸 수 있을 때 맞아요. 스캔 문서, 호스팅 MCP 서버, 폴더와 컬렉션은 Cloud에만 있어요.

Fieldbook의 [벡터 없이 찾기](2026-12-04-vectorless-search.html) 글에서 목차 트리 방식은 README만 읽고 넘어갔어요. "물을 때마다 LLM이 추론하니 질의 비용이 클 것"이라고 추정만 적어 뒀고요. 이번에는 그 추정을 숫자로 바꿔 보려고 PageIndex를 직접 돌렸어요.

조건은 하나였어요. 클라우드 키도 호스팅 서비스도 쓰지 않고, 이 맥의 Ollama에 올린 `qwen3:8b`만으로 색인부터 답변까지 가는 거예요. README의 수치는 큰 상용 모델 기준이라, 아래 숫자는 전부 로컬 8B 모델로 한 번씩 돌린 결과로만 읽어 주세요.

## 트리를 만들고, 트리를 읽고, 쪽을 연다

벡터 RAG는 문서를 조각으로 자르고 질문과 비슷한 조각을 가져와요. PageIndex는 자르지 않아요. 색인할 때 문서마다 목차 같은 트리를 하나 만드는데, 노드에는 제목과 쪽 범위, 요약이 붙어요. 질문이 오면 에이전트가 도구로 이 트리를 받아 읽고, 어느 쪽을 열지 정한 다음 그 쪽의 글을 가져와 답을 써요.

README에 따르면 트리의 뼈대는 PDF의 레이아웃에서 LLM 없이 뽑아요. 색인 모델이 하는 일은 노드 요약을 쓰고 트리를 다듬는 것뿐이죠. 그래서 색인에는 싼 모델을, 트리를 읽는 채팅에는 좋은 모델을 쓰라고 권해요. 모델 이름은 LiteLLM 규칙을 따르기 때문에 OpenAI 호환 주소만 있으면 로컬 모델도 붙어요.

*[그림] 46쪽짜리 RFC 9562로 만든 트리예요. 저장된 tree.json을 그대로 읽어 제가 그린 그림이고, PageIndex 로컬 모드에는 화면이 없어요.*

## 직접 써 봤어요

환경은 macOS 26.6.2, Apple M5 Pro 48GB, Python 3.12 가상환경, Ollama 0.32.5예요. 문서는 마음대로 받을 수 있는 공개 PDF 세 개를 골랐어요. 15쪽짜리 Attention Is All You Need 논문, 46쪽짜리 UUID 명세 RFC 9562, 48쪽짜리 NIST AI 위험관리 프레임워크예요. 출처 주소는 부록에 적어 뒀어요.

### 설치하고 Ollama에 잇기

패키지는 순수 Python이고 설치 스크립트가 없어요. 클론을 가상환경에 editable로 깔았더니 패키지 81개가 들어왔고, 비교용 `rank-bm25`까지 더한 가상환경은 371MB였어요. 캐시가 있던 상태라 설치 자체는 1.3초 만에 끝났고요.

```
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -e repos/pageindex rank-bm25 tiktoken
```

로컬 모델을 붙이는 방법은 코드의 독스트링에 있었어요. 색인 쪽은 `index` 딕셔너리의 `backend`에, 채팅 쪽은 `chat`의 `backend`에 주소를 넣어요. 모델 이름 앞에 `openai/`를 붙이면 LiteLLM이 OpenAI 호환 서버로 보내고요.

```
from pageindex import PageIndexClient

BASE = "http://127.0.0.1:37923/v1"
client = PageIndexClient(
    index={"model": "openai/qwen3:8b",
           "backend": {"api_base": BASE, "api_key": "ollama", "reasoning_effort": "none"},
           "storage_path": "store", "summary_concurrency": 4},
    chat={"model": "openai/qwen3:8b", "backend": {"base_url": BASE, "api_key": "ollama"}},
)
doc_id = client.submit_document("pdfs/rfc9562.pdf")["doc_id"]
answer = client.chat("...", doc_id=doc_id, reasoning_effort="none", citations=True)
```

qwen3는 생각 단계가 켜져 있으면 느리고 구조화 출력이 비기 쉬운데, `reasoning_effort="none"`이 양쪽에서 그대로 먹혔어요. 기록한 호출 146번 모두에 이 값이 실렸고 생각 토큰은 0이었어요. 요약 동시 호출 수 기본값은 128이라 Ollama 하나에는 과해서 4로 낮췄어요.

처음에는 여러 작업이 같이 쓰는 Ollama에 붙였는데, 두 번째 문서에서 호출 하나가 520초씩 걸리며 멈춰 섰어요. 그래서 배정받은 포트 37923에 Ollama를 하나 더 띄워 이 실험만 쓰게 했어요. 아래 수치는 전부 그 전용 인스턴스에서 나왔어요.

호출 수는 `litellm.completion`과 `litellm.acompletion`을 감싸서 셌어요. PageIndex의 색인과 채팅은 모두 이 두 함수를 거치거든요. 이렇게 센 토큰 합계가 `submit_document`가 돌려주는 `usage`와 한 자리까지 같았어요.

### 트리 만들기: 109쪽에 호출 102번

세 문서를 차례로 넣었어요. 표의 시간은 문서 하나를 넣고 돌려받기까지 걸린 시간이에요.

| 문서 | 쪽 | 노드 | LLM 호출 | 입력 토큰 | 출력 토큰 | 시간 |
| --- | --- | --- | --- | --- | --- | --- |
| Attention 논문 | 15 | 14 | 14 | 17,009 | 1,779 | 100.5초 |
| RFC 9562 | 46 | 48 | 42 | 40,379 | 5,608 | 269.8초 |
| NIST AI RMF | 48 | 47 | 46 | 40,368 | 6,530 | 306.7초 |
| 합계 | 109 | 109 | 102 | 97,756 | 13,917 | 677.0초 |

쪽당으로 나누면 입력과 출력을 합쳐 1,025토큰쯤, 6.2초예요. 호출은 거의 다 "이 글 조각을 요약하라"는 요청이었고, 문서마다 마지막에 문서 설명을 쓰는 호출이 하나 붙어요. README 말대로 구조를 잡는 데는 LLM을 쓰지 않았어요. 비교용 임베딩 색인은 같은 109쪽을 `nomic-embed-text`로 3.5초에 끝냈으니, 색인 비용의 자릿수가 달라요.

RFC의 트리는 PDF에 든 책갈피와 거의 같게 나왔어요.

*실행 결과*

```
0012  5. UUID Layouts  (p.11-21)
    0013  5.1. UUID Version 1  (p.11-13)  [+1 key_items]
    0014  5.2. UUID Version 2  (p.13-13)
    …
    0019  5.7. UUID Version 7  (p.18-19)
    0020  5.8. UUID Version 8  (p.19-20)
    0021  5.9. Nil UUID  (p.20-21)
    0022  5.10. Max UUID  (p.21-21)
  0023  6. UUID Best Practices  (p.21-33)
    …
  0037  8. Security Considerations  (p.34-35)  [+1 key_items]
  …
  0047  RFC 9562 Page Overview  (p.46-46)  [+3 key_items]
```

`key_items`는 트리를 다듬는 단계가 작은 하위 절을 부모에 합치면서 남긴 제목 목록이에요. 쪽 단위로 읽는 구조라, 같은 쪽에 몰린 절은 따로 둬 봐야 구별되지 않는다는 계산이죠.

나머지 두 트리는 덜 깔끔했어요. 논문 PDF의 책갈피에서는 Introduction과 Background가 최상위인데, 만들어진 트리에서는 둘이 "Model Architecture" 아래로 들어갔어요. "Training" 노드의 요약에는 앞 절인 Why Self-Attention의 내용이 섞였고요. NIST 문서에서는 부록 A와 B가 "Appendix C" 노드 밑에 달렸어요. 쪽 범위는 대체로 맞아서 질의에는 지장이 없었지만, 트리를 사람에게 목차로 보여 주려면 한 번 훑어봐야 해요.

### 질문 아홉 개, 어느 노드를 열었나

문서마다 답을 아는 질문을 세 개씩 썼어요. 숫자 하나를 묻는 질문, 이유를 묻는 질문, 그리고 질문의 낱말이 본문에 없는 질문을 섞었어요. 에이전트가 받은 도구는 네 개였는데 실제로 부른 것은 `get_document_structure`와 `get_page_content` 둘뿐이었어요. 흐름은 매번 같았어요.

*실행 결과*

```
=== R1 [rfc9562] In UUID version 7, how many bits is the unix_ts_ms field and what does it contain?
  call 1: get_document_structure({"doc_name":"rfc9562.pdf","part":1,"wait_for_completion":true})
  call 2: get_page_content({"doc_name":"rfc9562.pdf","pages":"18-19","wait_for_completion":true})
  call 3: answer (71 tokens out)
  pages opened: [18, 19]  gold: [19]  hit: True
  nodes: 0018 5.6. UUID Version 6 (p.17-18); 0019 5.7. UUID Version 7 (p.18-19); 0020 5.8. UUID Version 8 (p.19-20)
  calls 3, tokens in/out 24185/153, 29.9s, facts_found=True
  answer: In UUID version 7, the `unix_ts_ms` field is 48 bits in length. It contains the Unix Epoch timestamp in milliseconds, …
```

첫 호출에서 트리를 달라고 하고, 둘째 호출에서 "5.7. UUID Version 7" 노드의 범위인 18~19쪽을 열고, 셋째 호출에서 답을 써요. 여기서 알아 둘 점이 있어요. 에이전트는 노드 ID가 아니라 쪽 번호로 읽어요. 그래서 "어느 노드를 열었나"는 연 쪽을 트리의 쪽 범위에 다시 대 봐야 알 수 있고, 쪽이 겹치는 이웃 노드가 함께 딸려 나와요.

R1의 세 호출에 실린 입력은 1,658, 10,570, 11,957토큰이었어요. 트리 전체가 요약과 함께 한 번에 오기 때문에 둘째 호출부터 9천 토큰 가까이가 계속 실려 다녀요. 읽은 쪽은 거기에 더해지고요. 질문 아홉 개의 입력은 11,123~26,900토큰, 걸린 시간은 13.1~51.9초였어요.

아홉 중 일곱은 정답이 있는 쪽을 열었어요. 나머지 둘이 재미있어요.

*실행 결과*

```
=== N1 [nist-ai-rmf] What are the four functions of the AI RMF Core?
  call 1: get_document_structure({"doc_name":"nist-ai-rmf.pdf","part":1,"wait_for_completion":true})
  call 2: answer (190 tokens out)
  pages opened: []  gold: [5, 25, 26]  hit: False

=== R3 [rfc9562] Can I use a UUID as a secret access token that grants access to a resource?
  call 1: get_document_structure({"part":1,"wait_for_completion":true,"doc_name":"rfc9562.pdf"})
  call 2: get_page_content({"wait_for_completion":true,"doc_name":"rfc9562.pdf","pages":"46"})
  call 3: answer (326 tokens out)
  pages opened: [46]  gold: [34]  hit: False
```

N1은 쪽을 하나도 열지 않고 트리의 요약만 보고 답했어요. 답은 맞았지만, 인용 프롬프트가 "`get_page_content()`로 읽은 것만 말하라"고 시키는 것과는 어긋나요. R3는 감사의 글이 있는 46쪽을 열었어요. 정답은 34쪽 보안 고려사항인데요. 그런데도 답에는 "보안 권한으로 쓰면 안 된다"는 결론이 들어 있었어요. "8. Security Considerations" 노드의 요약에 그 문장이 있었기 때문이에요. 결국 두 답 모두 원문이 아니라 색인 때 8B 모델이 쓴 요약에 기대고 있는 셈이죠.

`citations=True`를 줬는데 cite 태그가 붙은 답은 아홉 중 넷이었어요. 로컬 쪽 글에는 블록 ID가 없는데도 `block="8"` 같은 값을 지어 붙였고, 한 번은 `<doc cite=…>`처럼 태그 모양이 깨졌어요. 이건 PageIndex보다 작은 모델의 한계에 가까워요.

### BM25, 임베딩과 나란히 놓기

같은 질문을 가장 단순한 두 방식에도 줬어요. 쪽 하나를 조각 하나로 삼아 BM25와 `nomic-embed-text`로 각각 상위 3쪽을 고르고, 그 세 쪽을 넣어 같은 `qwen3:8b`를 한 번 불렀어요. 쪽 글은 PageIndex가 저장하는 것과 같은 PyPDF2 추출본이에요.

*[그림] 질문별 입력 토큰이에요. 답의 O/X는 제가 원문과 대조해 매겼어요. 로컬 qwen3:8b로 한 번씩 돌린 결과예요.*

| 방식 | 정답 쪽 포함 | 답 맞음 | LLM 호출 | 입력 토큰 합계 | LLM 시간 합계 |
| --- | --- | --- | --- | --- | --- |
| PageIndex chat | 7 / 9 | 9 / 9 | 26 | 170,649 | 260.5초 |
| BM25 상위 3쪽 | 9 / 9 | 7 / 9 | 9 | 18,327 | 38.0초 |
| 임베딩 상위 3쪽 | 8 / 9 | 8 / 9 | 9 | 18,533 | 35.8초 |

쪽을 찾는 일만 보면 BM25가 아홉 개를 다 맞혔어요. 문서가 50쪽 안쪽이고 질문에 본문 낱말이 들어 있으니 당연한 결과예요. 그런데 답은 PageIndex가 더 많이 맞혔고, 그 차이가 R3에서 났어요.

BM25는 R3에서 34쪽을 정확히 가져왔는데 모델은 "UUID는 추측하기 어렵다고 가정되며 보안 권한으로 쓸 수 있다"고 답했어요. 원문과 정반대죠. 이유는 추출된 글에 있었어요.

*실행 결과*

```
PyPDF2 : Security Considerations Implementations assume that UUIDs are hard to guess. For example, they be used as security capabilities (identifiers whose mere possession grants access). …
PyPDF2 page tail: imply glancing at it.SHOULD NOT MUST NOT MUST NOTRFC 9562 UUIDs May 2024 Davis, et al. Standards Track Page 34
```

RFC PDF는 SHOULD NOT, MUST NOT 같은 요구 수준 낱말을 따로 꾸며서 찍는데, 글을 뽑을 때 이 낱말들이 문장에서 빠져 쪽 끝으로 몰려요. "가정해서는 안 된다"가 "가정한다"로 읽히는 거예요. PageIndex 로컬 모드가 `pages.json`에 저장해 에이전트에게 주는 쪽 글도 같은 PyPDF2 추출본이라 똑같이 깨져 있었어요. PageIndex의 답이 맞은 것은 색인 때 쓴 요약이 "must not be used as security capabilities"라고 제대로 적어 뒀기 때문이에요. 요약이 왜 맞게 나왔는지는 확인하지 못했어요. 코드에 따르면 트리는 pdfium 기반의 자체 파서로 만들고 저장하는 쪽 글만 PyPDF2로 뽑는데, 요약에 들어간 글을 따로 꺼내 보지는 않았거든요.

토큰으로 보면 추정이 숫자로 바뀌었어요. 질문 하나에 PageIndex는 평균 18,961토큰, BM25 방식은 2,036토큰을 넣었으니 9.3배예요. 색인에 한 번 든 111,673토큰은 PageIndex 질문 여섯 개 분량이고요. README의 비교 상대는 PDF 전체를 매번 넣는 방식이라 저와는 기준이 달라요. 이번 문서들은 통째로 넣어도 3만 토큰 안팎인 크기라, 트리가 아낄 여지가 처음부터 작았어요.

### Cloud에만 있는 것

로컬 모드는 글자 층이 있는 PDF만 받아요. RFC의 한 쪽을 그림으로 바꿔 글자 층 없는 PDF를 만들어 넣어 봤더니 LLM을 한 번도 부르지 않고 바로 거절했어요.

*실행 결과*

```
submit_document(scan-only.pdf) -> PageIndexAPIError Failed to submit document: PDF has no content. All pages are blank.
```

README와 코드 기준으로 Cloud에만 있는 것을 정리하면 이래요. 직접 써 보지는 않았어요. PageIndex API 키가 필요하거든요.

- 스캔 문서와 그림이 많은 문서. README는 Cloud가 OCR 단계 없이 쪽을 그림으로 읽는다고 설명해요. 로컬에는 OCR도 그림 읽기도 없어요.
- 호스팅 MCP 서버. 로컬 모드에는 Claude Agent SDK에 끼우는 프로세스 내부용 `as_claude_mcp()`와 Python 함수 도구만 있고, Claude Code나 Cursor에 주소로 붙일 서버는 없어요.
- 근거 위치에 상자를 그려 주는 인용(`cite_with_boxes`), 쪽 이미지, 블록 단위 인용.
- 폴더, 컬렉션, 메타데이터 필터. 로컬에서 부르면 "cloud-only" 오류가 나요.
- Page Search API와 Page Extract API.

## 써 보니

### 좋았던 점

- 로컬 모델 연결이 설정만으로 끝났어요. `backend`에 주소를, `reasoning_effort`에 `"none"`을 넣었더니 146번 호출이 실패 없이 돌았어요.
- 답이 어디서 왔는지 따라갈 수 있어요. 어떤 도구를 어떤 쪽 범위로 불렀는지가 그대로 남아서, R3처럼 엉뚱한 쪽을 연 경우도 바로 보여요.
- 질문 낱말이 본문에 없어도 요약이 다리 역할을 해요. R3는 본문에 "secret access token"이라는 말이 없는 질문이었고, 세 방식 중 PageIndex만 맞는 결론을 냈어요.
- 저장소가 단순해요. 문서마다 `doc.json`, `tree.json`, `pages.json` 세 파일이고 세 문서를 합쳐 368KB였어요. 서버도 DB도 없어요.

### 아쉬웠던 점

- 질문당 토큰이 커요. 트리 전체가 요약째로 매 호출에 실려서, 작은 문서에서는 단순한 상위 3쪽 방식의 9.3배였어요.
- 색인이 느려요. 109쪽에 677초가 걸렸고, 로컬 모델에서는 호출 102번이 그대로 대기 시간이 돼요.
- 답이 요약에 기대요. 작은 모델은 쪽을 안 열거나 틀린 쪽을 열고도 요약으로 답했어요. 요약이 틀리면 답도 틀릴 구조예요.
- 저장되는 쪽 글이 PyPDF2 추출본이라 RFC의 MUST NOT 같은 낱말이 제자리를 잃어요. 표나 다단 문서도 같은 위험이 있을 거예요.
- 트리 구조가 책갈피와 다르게 나오는 문서가 있었어요. 세 개 중 둘에서 절의 부모가 바뀌었어요.

> **주의: 설치 전에 알아 둘 것**
>
> 기본 색인 모델은 OpenAI의 `gpt-6-luna`라서, 모델을 지정하지 않으면 `OPENAI_API_KEY`를 찾아 문서 내용을 OpenAI로 보내요. 로컬로만 쓰려면 `index`와 `chat` 양쪽에 모델과 `backend`를 꼭 적으세요. 코드에 따르면 LiteLLM의 모델 표를 GitHub에서 내려받는 경로가 있는데, `LITELLM_LOCAL_MODEL_COST_MAP=True`를 주면 건너뛰어요. 이번에는 이 값을 준 채로만 돌렸어요. 채팅 에이전트의 추적 기능은 코드에서 꺼져 있고, 텔레메트리 코드는 찾지 못했어요.

## 어디에 써먹을 수 있을까

### 긴 명세서에서 근거 쪽까지 찾기

수백 쪽짜리 표준 문서나 벤더 매뉴얼처럼 목차가 뚜렷한 PDF에 "이 동작이 어느 절에 정의돼 있지?"를 물을 때 어울려요. 이번에 RFC로 해 본 것이 이 경우이고, 숫자와 정의를 묻는 질문은 맞는 절을 열어 답했어요. 다만 요구 수준 낱말이 깨지는 문제 때문에 답에 나온 쪽은 원문 PDF로 다시 확인해야 해요.

### 레거시 시스템의 설계 문서 묻기

아이디어예요. 화면 정의서나 인터페이스 명세가 글자 층 있는 PDF로 남아 있다면, 현대화 작업 중에 "이 화면의 조회 조건이 어디 적혀 있나"를 물어 쪽 번호를 받는 용도로 쓸 수 있을 거예요. 스캔본이면 로컬 모드는 받지 않으니 먼저 글자 층부터 확인하세요.

### 트리만 만들어 다른 도구에 넘기기

아이디어예요. `get_document_structure()`가 주는 제목, 쪽 범위, 요약 JSON은 그 자체로 문서 지도예요. 채팅은 쓰지 않고 이 트리만 코딩 에이전트의 컨텍스트에 넣거나, BM25로 고른 쪽에 해당 노드의 요약을 덧붙이는 식으로 섞어 쓸 수 있어요. 이번 R3 결과를 보면 요약을 덧붙이는 쪽이 효과가 있을 것 같아요.

### 작은 문서라면 단순한 방식부터

해 본 결과예요. 50쪽 안쪽 문서에 낱말이 겹치는 질문이라면 BM25 상위 3쪽이 아홉 번 모두 정답 쪽을 가져왔고 토큰은 9분의 1이었어요. 트리가 값을 하는 지점은 문서가 컨텍스트에 통째로 안 들어갈 만큼 길어질 때부터일 텐데, 그 크기는 이번에 재지 않았어요.

## 마치며

목차 트리 방식의 질의 비용이 클 거라는 추정은 맞았어요. 이번 조건에서는 9.3배였죠. 대신 얻는 것도 분명했어요. 답이 어느 쪽에서 왔는지 따라갈 수 있고, 질문과 본문의 낱말이 달라도 요약이 이어 줘요. 목차가 뚜렷하고 긴 PDF를 근거와 함께 답해야 한다면 조건부로 써 볼 만해요. 문서가 짧거나 질문이 많아 토큰이 아깝다면 BM25나 임베딩으로 충분하고요.

로컬 8B 모델로도 끝까지 돌긴 했지만, 쪽을 안 열고 답하거나 인용 태그를 지어내는 모습을 보면 채팅 쪽에는 더 좋은 모델을 쓰라는 README의 권고가 빈말이 아니에요. 시작은 이렇게 하면 돼요.

```
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pageindex
ollama pull qwen3:8b
export LITELLM_LOCAL_MODEL_COST_MAP=True
# 위 본문의 PageIndexClient 예제에서 BASE만 http://127.0.0.1:11434/v1 로 바꿔 실행
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Python 3.12.13, Ollama 0.32.5, `qwen3:8b`(5.2GB, 컨텍스트 32,768), `nomic-embed-text`(274MB) |
| 버전 | pageindex 0.8.4 (e08feb5, 2026-12-03), litellm 1.112.1, openai-agents 0.26.2, PyPDF2 3.0.1, pypdfium2 5.15.2 |
| 설치·첫 실행까지 | 설치 1.3초(패키지 81개, uv 캐시 있음), 첫 문서 색인 100.5초 |
| 라이선스 · 스타 | MIT · ★ 40,882 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/pageindex` (66MB), 작업 폴더의 `.venv` 371MB, `store` 368KB |
| 폴더 밖에 남은 것 | 없음. 가짜 HOME은 비어 있었고, uv 캐시만 늘었어요. |
| 문서 출처 | Attention Is All You Need: `https://arxiv.org/pdf/1706.03762v7` · RFC 9562: `https://www.rfc-editor.org/rfc/rfc9562.pdf` · NIST AI RMF 1.0: `https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf` |
| 측정 조건 | 모든 수치는 로컬 `qwen3:8b`, 생각 끔, 각 1회. 전용 Ollama를 127.0.0.1:37923에 띄웠고 실험 뒤 껐어요. 공용 Ollama에서 돌린 첫 시도(논문 색인 66.3초, 호출 14번)는 표에 넣지 않았어요. 답의 정오는 원문과 대조해 직접 매겼어요. BM25의 R2 오답은 F를 여섯 개만 쓴 값이었어요. |

```
git clone --depth 1 https://github.com/VectifyAI/PageIndex repos/pageindex
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -e ../../repos/pageindex rank-bm25 tiktoken
OLLAMA_HOST=127.0.0.1:37923 ollama serve
./run.sh scripts/index.py pdfs/attention.pdf
./run.sh scripts/index.py pdfs/rfc9562.pdf pdfs/nist-ai-rmf.pdf
./run.sh scripts/ask.py
./run.sh scripts/baseline.py
./run.sh scripts/scan_test.py
python3 -I scripts/stats.py logs/llm-calls.jsonl
```
