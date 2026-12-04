---
name: 2026-12-04-hindsight
description: "원문 글: Hindsight, 기억 하나에 드는 LLM 호출. 대화에서 사실을 뽑아 쌓고, 네 가지 검색으로 꺼내고, 쌓인 기억으로 답까지 써 주는 에이전트 메모리 서버예요."
metadata:
  type: "article"
  title: "Hindsight, 기억 하나에 드는 LLM 호출"
  date: "2026-12-04"
  repo: "hindsightai/hindsight"
  tags: ["AI", "에이전트 메모리", "로컬 LLM", "MCP"]
  reading_minutes: 16
  byline: "github.com/hindsightai/hindsight 읽는 데 16분 hindsight-all 1.3.1 (PyPI), 클론 4b8dfb6"
  human_page: "../../site/2026-12-04-hindsight.html"
---

# Hindsight, 기억 하나에 드는 LLM 호출

대화에서 사실을 뽑아 쌓고, 네 가지 검색으로 꺼내고, 쌓인 기억으로 답까지 써 주는 에이전트 메모리 서버예요.

## 요약

대화에서 사실을 뽑아 쌓고, 검색기 넷으로 찾고, 쌓인 기억으로 답까지 써 주는 에이전트 메모리 서버예요. 로컬 qwen3:8b로 돌려 보니 찾는 일은 빠르고 속이 훤히 보였는데, 넣고 답하는 데 LLM을 많이 불렀어요.

**판정: 조건부로 추천해요** 사용자나 프로젝트의 기억을 서버로 따로 굴릴 팀이고 추출에 쓸 만한 모델이 있다면 써 볼 만해요. 혼자 쓰는 코딩 에이전트에 붙이기엔 무겁고, 기본값이 `0.0.0.0`에 인증 없음이라는 점은 먼저 바꾸세요.

### 어떻게 동작하나요

1. **retain**: 글을 넣으면 LLM이 사실, 사람, 시점을 뽑아 PostgreSQL에 넣어요.
2. **consolidation**: 서버가 뒤에서 사실을 묶어 observation을 만들어요. 여기도 LLM이 돌아요.
3. **recall**: 벡터, BM25, 그래프, 시간 검색을 합치고 재정렬해요. LLM은 안 불러요.
4. **reflect**: LLM이 검색 도구를 스스로 불러 가며 질문에 답을 써요.
5. **mental model**: 자주 묻는 질문의 답을 미리 써 두고 DB에서 바로 읽어요.

### 왜 봤냐면요

에이전트 메모리 도구는 README만 보면 다 비슷해요. 벡터도 쓰고 그래프도 쓰고 벤치마크는 1등이라고 하죠. Hindsight도 별이 6만 5천 개쯤 되고 LongMemEval 최고 점수를 맨 위에 걸어 뒀어요.

그런데 실제로 붙일 때 궁금한 건 따로 있더라고요. 대화 하나를 기억시키는 데 LLM을 몇 번 부르는지, 검색기 네 개가 정말 각자 몫을 하는지, 한국어를 넣으면 어떻게 되는지요. 그래서 키 없이 로컬 모델만 붙여 속을 들여다봤어요. Fieldbook에 있는 MemPalace나 mem0와 견주면 Hindsight는 단계가 가장 많은 쪽이에요.

*[그림] 공식 개요 그림이에요. 그림의 Opinions 자리를 지금 README는 mental models라고 불러요. 출처: Hindsight README*

### 설치는 한 줄, 덩치는 2.2GB

`pip install hindsight-all` 하나로 서버와 임베디드 PostgreSQL이 같이 깔려요. 대신 로컬 임베딩과 재정렬 때문에 torch가 따라와서 가상환경이 2.2GB가 됐어요. 첫 실행 때는 Hugging Face에서 모델 둘을 받아 캐시가 387MB 생겼고요.

띄우면서 두 가지를 손봤어요. 기본 바인딩이 `0.0.0.0`이라 `127.0.0.1`로 묶었고, DB 포트를 안 주면 5432를 잡길래 `pg0://이름:포트`로 정해 줬어요. 로컬에 PostgreSQL을 이미 쓰는 분은 꼭 챙기세요.

- 23.9 초: 설치, 패키지 219개 (1회)
- 2.2 GB: 설치 직후 가상환경
- 387 MB: 기본 임베딩·재정렬 모델 캐시
- 44 초: 모델 받기를 포함한 첫 기동 (1회)

### 대화 5개가 사실 25개로

가상의 프런트엔드 팀이 나눈 합성 대화 5개를 넣었어요. 둘은 한국어예요. retain 한 번에 추출 호출은 정확히 1회였는데, 시스템 프롬프트가 7,605자라 서너 줄짜리 대화에도 입력이 2,400토큰 넘게 들어갔어요.

뽑힌 사실은 쓸 만했어요. "어제"가 2026-11-09로 풀렸고 담당자와 날짜도 빠지지 않았어요. 다만 로컬 qwen3:8b는 세 군데서 어긋났어요. 한국어 장애 회고가 두 번 다 영어로 저장됐고, Mina와 민아가 다른 엔티티로 갈렸고, 에이전트가 직접 한 작업이 experience가 아니라 world로 들어갔어요.

*[그림] 대화별로 뽑힌 사실 수와 언어예요. 한국어 대화 하나는 영어로 바뀌어 저장됐어요.*

넣고 나면 서버가 뒤에서 사실을 묶어 observation 24개를 만들었어요. 21개는 사실 하나를 그대로 옮긴 것이었고 3개만 여러 사실을 엮었어요. 결정이 바뀐 이야기를 한 문단으로 이어 붙인 건 좋았는데, 옛 결정이 무효로 표시되지는 않았어요.

### recall은 속이 다 보여요

가장 마음에 든 부분이에요. `trace: true`를 주면 검색기마다 어떤 후보를 몇 등으로 올렸는지, 합친 뒤와 재정렬 뒤에 순위가 어떻게 바뀌었는지가 응답에 같이 와요. LLM을 부르지 않아서 질문 7개가 모두 0.17~0.22초에 끝났고요.

날짜가 든 질문에서는 시간 검색기가 켜져 그날 사실을 따로 올렸어요. "week of"는 읽지 못해 하루로만 잡혔고, `react-day-picker`라는 낱말에는 엉뚱한 날짜 조건이 붙기도 했어요.

*[그림] 한국어 질문 하나의 trace예요. 재정렬 모델이 정답 둘에 1.00을, 나머지에 0.22 이하를 줬어요.*

결과에는 같은 문장이 world 사실과 observation으로 두 번 실리기도 했어요. 사실 하나를 그대로 옮긴 observation이 많아서 그런데, 요청에 `prefer_observations` 옵션이 있어 겹치는 쪽을 빼 달라고 할 수 있어요. 이 옵션은 써 보지 않았어요.

### 검색기 넷의 몫, 그리고 한국어

정답 사실은 일곱 질문 모두 최종 3위 안이었어요. 속을 보면 사정이 달라요. 기본 임베딩은 영어 전용이라 한국어 질문에서 정답이 6등이었고, BM25는 영어 사전을 써서 한국어 후보를 1~4개밖에 못 올렸어요. 순위를 지킨 건 여덟 언어를 읽는 재정렬 모델이었어요.

임베딩을 다국어 모델로, BM25 사전을 `simple`로 바꿔 새 DB에 다시 넣으니 그 6등이 2등으로 올랐어요. 그래프 검색기는 기본 설정에서 따로 찾아낸 후보가 0개였는데, 사실이 23개뿐이라 뜻 검색이 전부를 올려 버렸기 때문이에요. 한국어 낱말 검색을 제대로 하려면 문서 기준으로 pgroonga 같은 확장이 든 외부 PostgreSQL이 필요해요.

*[그림] 정답 사실이 검색기마다 몇 등이었는지예요. 위는 기본 설정, 아래는 다국어 설정이에요.*

두 설정 모두 최종 순위는 비슷했어요. 이 크기에서는 재정렬이 차이를 다 덮은 셈이라, 설정을 바꾼 효과는 기억이 많아져야 드러날 거예요. 다국어 모델을 받느라 캐시는 387MB에서 865MB로 늘었고, 임베딩을 바꾸면 기존 DB를 그대로 쓸 수 없어서 대화를 처음부터 다시 넣어야 했어요.

### reflect는 맞히지만 비싸요

reflect에는 함정 질문을 넣었어요. 처음엔 받아 온 데이터도 Zustand에 넣으라고 했다가 2주 뒤 TanStack Query로 바꾼 팀이거든요. 답은 바뀐 결정을 따라갔고 이유도 붙었어요. 한국어 질문에는 한국어로 답했는데, 누가 고쳤는지를 지호 대신 서준으로 쓴 실수가 하나 있었어요.

문제는 값이에요. 질문 하나에 LLM 호출 4회, 입력이 3만 2천 토큰쯤 들었어요. 그래서 자주 묻는 질문은 mental model로 미리 써 두라는 게 이 도구의 설계예요. 하나 만드는 데 호출 5회가 들었고 읽는 건 0.009초였어요.

*[그림] reflect 두 번의 출력이에요. 답과 함께 부른 도구와 근거로 쓴 기억 수가 와요.*

mental model의 내용은 대체로 맞았지만 Web Worker 규칙이 배포 항목 아래에도 들어가는 식으로 자리가 어긋난 줄이 있었어요. 작은 모델이 쓴 장은 사람이 한 번 읽어 봐야 해요.

### 다 세어 보면, 그리고 붙이기 전에

대화 5개를 넣고 두 번 묻고 mental model 하나를 만드는 데 LLM 호출이 23회, 입력이 146,146토큰이었어요. 로컬이라 돈은 안 들었지만 유료 모델이면 계산이 필요한 숫자예요.

텔레메트리는 코드에서 찾지 못했어요. 대신 프롬프트와 응답 전문이 DB에 하루 동안 남아요. MCP는 기본으로 켜져 있고 도구 36개에 정의가 68,069자인데, bank를 지우는 도구도 들어 있어요. 코딩 에이전트 설치기는 돌리지 않고 소스만 읽었어요. 기본으로 Hindsight Cloud에 붙고, `~/.claude/settings.json`에 훅 셋을 넣고, 세션 기록을 자동으로 올리는 구조예요.

*[그림] 작업별 LLM 호출 수와 토큰이에요. recall은 0회라 표에 없어요.*

시간은 참고만 해 주세요. 여러 작업이 같이 쓰는 Ollama라 첫 retain은 313초가 걸렸는데 대부분 기다린 시간이었고, 한가할 때는 대화 5개가 2분 57초에 다 들어갔어요.

### 써 보니

**된 것**

- retain, recall, reflect, mental model 모두 로컬 qwen3:8b로 동작
- 정답 사실이 질문 7개 모두 3위 안 (1회)
- recall 0.17~0.22초, LLM 호출 0회
- trace로 검색기별 순위와 점수 확인

**안 된 것 · 아쉬운 것**

- 한국어 대화 하나가 두 번 다 영어로 저장
- 같은 사람이 한글·영문 엔티티로 갈림
- 기본 설정에서 그래프 검색기가 더한 후보 0개
- 웹 UI와 LongMemEval 재현은 돌리지 못함

### 누구에게 맞을까요

**이럴 때 좋아요**

- 사용자별·프로젝트별 기억을 서버로 운영할 팀
- 검색이 왜 그렇게 나왔는지 따져 보고 싶은 경우
- 추출에 쓸 만한 LLM과 PostgreSQL을 굴릴 여유가 있는 경우

**이럴 땐 글쎄요**

- 혼자 쓰는 코딩 에이전트에 가볍게 기억만 붙이려는 경우
- LLM 호출 비용을 거의 쓸 수 없는 경우
- 한국어 낱말 검색이 중요한데 외부 PostgreSQL은 못 두는 경우

### 어디에 써먹을 수 있을까

- **사용자별 기억이 필요한 챗봇을 만들 때** [아이디어]: 사용자마다 bank를 하나씩 주고 답하기 전에 recall로 관련 기억만 가져와요. recall은 LLM을 부르지 않아 값싸지만 해 보지는 않았어요.
- **프로젝트 규칙을 한 장으로 유지할 때** [해 봤어요]: 자주 묻는 질문을 mental model로 등록하면 세션 시작 때 0.009초에 읽는 한 장이 생겨요. 작은 모델이 쓴 장은 사람이 한 번 읽어 봐야 했어요.
- **검색 품질을 따져 보는 실험대가 필요할 때** [해 봤어요]: trace 덕분에 임베딩 모델을 바꾸면 무엇이 달라지는지 숫자로 봤어요. 벡터, BM25, 재정렬을 내 데이터로 재 보는 용도로도 쓸 만해요.
- **코딩 에이전트의 프로젝트 기억으로 쓸 때** [아이디어]: 설치기가 기본으로 클라우드에 붙고 세션 기록을 올려요. 업무 코드라면 `--server daemon`과 로컬 LLM부터 따져야 하고 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [높음] 서버 기본 바인딩이 `0.0.0.0`이고 REST와 MCP에 인증이 없어요. `HINDSIGHT_API_HOST=127.0.0.1`과 `HINDSIGHT_API_MCP_AUTH_TOKEN`을 주세요.
- [높음] 코딩 에이전트 설치기는 기본으로 Hindsight Cloud에 붙고 세션 기록을 자동으로 보내요. 로컬은 `--server daemon`이에요 (소스 기준).
- [중간] LLM 프롬프트와 응답 전문이 `llm_requests` 테이블에 하루 동안 남아요.
- [중간] 임베디드 PostgreSQL은 포트를 안 주면 5432를 잡았고 계정이 `hindsight:hindsight`예요.
- [낮음] 가상환경 2.2GB에 모델 캐시 387MB가 더해져요.

### 바로 시작하려면

Ollama에 qwen3:8b가 있어야 해요. 첫 실행 때 모델 둘을 받아요.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python hindsight-all
HINDSIGHT_API_HOST=127.0.0.1 \
HINDSIGHT_API_LLM_PROVIDER=ollama \
HINDSIGHT_API_LLM_BASE_URL=http://127.0.0.1:11434/v1 \
HINDSIGHT_API_LLM_MODEL=qwen3:8b \
venv/bin/hindsight-api
```

## 세 줄 요약

- Hindsight는 `retain`, `recall`, `reflect` 세 동작으로 쓰는 메모리 서버예요. 넣을 때 LLM이 사실을 뽑고, 찾을 때는 벡터·BM25·그래프·시간 검색을 합친 뒤 재정렬해요. `pip install hindsight-all` 하나로 PostgreSQL까지 같이 떠요.
- 로컬 qwen3:8b로 합성 대화 5개를 넣고 질문 7개를 찾아봤어요. 정답 사실은 일곱 번 모두 3위 안에 들었고, recall은 LLM 없이 0.2초 안팎이었어요. 대신 저장과 답변이 무거워요. 대화 5개, reflect 2번, mental model 1개에 LLM 호출 23회, 입력 146,146토큰이 들었거든요. 한국어 회고 하나는 두 번 다 영어로 번역돼 저장됐고요.
- 사용자나 프로젝트의 기억을 서버로 따로 굴릴 팀에 조건부로 권해요. 텔레메트리는 코드에서 찾지 못했어요. 다만 서버 기본값이 `0.0.0.0`에 인증 없음이고, 코딩 에이전트 설치기는 기본으로 Hindsight Cloud에 붙으니 그 두 가지는 미리 알고 시작하세요.

에이전트 메모리 도구를 고를 때 README만 보면 다 비슷해 보여요. 벡터도 쓰고 그래프도 쓰고 벤치마크는 1등이라고 하죠. Hindsight도 그래요. 별이 6만 5천 개쯤 되고, LongMemEval에서 가장 높은 점수를 받았다는 그림이 README 맨 위에 있어요.

그런데 메모리를 실제로 붙여 보면 궁금한 건 다른 데 있더라고요. 대화 하나를 기억시키는 데 LLM을 몇 번 부르는지, 검색기 네 개가 정말 각자 몫을 하는지, 한국어를 넣으면 어떻게 되는지 같은 것들이요. 그래서 이번에는 키 없이 로컬 모델만 붙여서 그 속을 들여다봤어요.

Fieldbook에는 이미 메모리 도구가 여럿 있어요. 원문을 그대로 쌓는 [MemPalace](2026-12-04-mempalace.html), 훅과 관찰자 LLM으로 요약을 쌓는 [claude-mem](2026-12-04-claude-mem.html), 사실만 뽑는 [mem0](2026-12-04-mem0.html), 사실에 유효 기간을 다는 [Graphiti](2026-12-04-graphiti.html)까지요. Hindsight는 이 가운데 가장 많은 단계를 가진 쪽이에요. 뽑고, 정리하고, 찾고, 답까지 쓰거든요.

## 세 동작과 네 가지 기억

쓰는 쪽에서 보면 동작은 셋뿐이에요. `retain`은 글을 넣는 일이고, `recall`은 관련 기억을 찾아 돌려주는 일이에요. `reflect`는 한 걸음 더 가서, 기억을 스스로 검색해 가며 질문에 답을 써 줘요.

기억은 종류가 나뉘어요. 세상에 대한 사실은 world, 에이전트가 직접 한 일은 experience로 들어가요. 그 위에 서버가 뒤에서 사실들을 묶어 observation을 만들고, 사용자가 질문을 하나 정해 두면 그 답을 계속 갱신하는 mental model도 둘 수 있어요. 기억을 담는 통은 bank라고 부르는데, 사용자 한 명이나 프로젝트 하나에 bank 하나를 주는 식이에요.

*[그림] 공식 개요 그림이에요. 그림에는 Opinions가 남아 있지만 지금 README는 네 번째 종류를 mental models라고 불러요. 출처: Hindsight README*

저장소는 PostgreSQL이에요. 벡터는 pgvector, 낱말 검색은 PostgreSQL 전문 검색을 쓰고요. 따로 DB를 안 띄워도 되도록 pg0라는 임베디드 PostgreSQL이 패키지에 들어 있어요. LLM 공급자는 OpenAI부터 Ollama까지 고를 수 있고, 임베딩과 재정렬 모델은 기본이 로컬이에요.

## 직접 써 봤어요

macOS에서 폴더 안 가상환경에 설치하고, 가짜 HOME으로 감싸서 돌렸어요. LLM은 같은 맥의 Ollama에 있는 qwen3:8b예요. 5.2GB짜리 모델이고, README의 벤치마크가 쓰는 큰 상용 모델과는 급이 달라요. 그러니 아래 품질 이야기는 전부 "로컬 qwen3:8b로 1회"라는 조건으로 읽어 주세요. 넣은 자료는 가상의 프런트엔드 팀이 주문 화면을 옮기며 나눈 합성 대화 5개고, 그중 둘은 한국어예요.

### 설치하면 2.2GB가 따라와요

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "hindsight-all==1.3.1"
```

설치는 23.9초 만에 끝났는데 패키지가 219개 깔렸고 가상환경이 2.2GB가 됐어요. 로컬 임베딩과 재정렬을 위해 torch, transformers, sentence-transformers가 따라오거든요. torch 하나가 580MB예요. 설치 스크립트는 없었고, pg0 바이너리는 36MB짜리 휠 안에 들어 있어서 따로 내려받지 않았어요.

서버는 환경 변수로 설정해요. Ollama를 쓰려면 공급자와 주소, 모델 이름을 주면 돼요.

```
HOME=$PWD/home \
HINDSIGHT_API_HOST=127.0.0.1 HINDSIGHT_API_PORT=37903 \
HINDSIGHT_API_DATABASE_URL=pg0://hindsight:37904 \
HINDSIGHT_API_LLM_PROVIDER=ollama \
HINDSIGHT_API_LLM_BASE_URL=http://127.0.0.1:11434/v1 \
HINDSIGHT_API_LLM_MODEL=qwen3:8b \
venv/bin/hindsight-api
```

첫 실행 때 서버는 Hugging Face에서 모델 둘을 받아요. 임베딩용 `BAAI/bge-small-en-v1.5`와 재정렬용 `hindsight-ai/hs-rerank-1`이고, 합쳐서 캐시가 387MB였어요. PostgreSQL 18.7.0도 `~/.pg0` 아래에 풀려요. 이것까지 다 해서 첫 실행은 44초 만에 요청을 받기 시작했어요.

여기서 두 가지를 손봤어요. 하나는 주소예요. 기본 바인딩이 `0.0.0.0`이라 `HINDSIGHT_API_HOST=127.0.0.1`을 줬어요. 다른 하나는 DB 포트예요. 처음에 DB 주소를 안 주고 띄웠더니 로그에는 `port=auto`라고 찍히는데 실제로는 PostgreSQL 기본 포트인 5432를 잡더라고요. 로컬에 PostgreSQL을 이미 쓰는 분이라면 `pg0://이름:포트`로 포트를 직접 정해 주세요.

*실행 결과*

```
hindsight_api.pg0 - Starting embedded PostgreSQL (name=hindsight, port=auto)...
hindsight_api.pg0 - PostgreSQL started: postgresql://hindsight:hindsight@127.0.0.1:5432/hindsight
```

### 대화 하나에 LLM 한 번, 그리고 뒤에서 한 번 더

대화는 REST로 넣었어요. 대화마다 `document_id`와 그 대화가 있었던 시각을 같이 줬고요.

```
POST /v1/default/banks/fe-team/memories
{"items": [{"content": "Mina: We hit stale data bugs twice last week …",
            "context": "team chat: state management decision change",
            "timestamp": "2026-10-19T14:30:00+09:00",
            "document_id": "conv-02-state-change"}], "async": false}
```

서버가 Ollama로 보내는 요청을 옆에서 세어 봤어요. retain 한 번에 사실을 뽑는 호출은 정확히 1회였어요. 시스템 프롬프트가 7,605자라서 서너 줄짜리 대화에도 입력이 2,441~2,511토큰씩 들어갔고, 출력은 367~714토큰이었어요.

*[그림] 대화 5개에서 사실 25개가 나왔어요. 한국어 대화 둘 가운데 하나는 영어로 바뀌어 저장됐어요.*

뽑힌 사실은 꽤 쓸 만했어요. "어제 신고가 들어왔다"는 11월 10일 회고에서 2026-11-09로 풀렸고, 릴리스 날짜나 담당자도 빠지지 않았어요. 그런데 눈에 띄는 어긋남이 셋 있었어요.

첫째는 언어예요. 프롬프트에 "번역하지 말 것"이 들어 있는데도 한국어 장애 회고는 영어 문장으로 저장됐어요. DB를 새로 만들어 다시 넣었을 때도 똑같았고요. 같은 한국어인 날짜 선택기 회의는 두 번 다 한국어 그대로 들어갔으니, 모델이 대화마다 다르게 군 셈이에요. 문서는 `HINDSIGHT_API_LLM_OUTPUT_LANGUAGE`로 언어를 고정할 수 있다고 하는데 이건 해 보지 않았어요.

둘째는 사람 이름이에요. 엔티티 64개 가운데 Mina와 민아, Seojun과 서준, Jiho와 지호가 따로 잡혔어요. 영어로 번역된 회고에서는 민아가 "Minah"가 되기도 했고요. 사람을 축으로 기억을 잇는 그래프 검색에는 불리한 조건이에요.

셋째는 분류예요. 에이전트가 화면 비교를 직접 돌린 작업 기록은 experience로 들어갈 줄 알았는데 여섯 문장이 모두 world가 됐어요. experience는 "기억하겠습니다" 같은 맞장구 두 개뿐이었고요.

retain이 끝나면 서버가 뒤에서 consolidation을 돌려요. 사실을 묶어 observation을 만드는 일이고, 이것도 LLM을 불러요. 대화 5개에 5번 돌았는데 입력이 28,673토큰으로 추출보다 두 배 넘게 들었어요. 그렇게 생긴 observation 24개 가운데 21개는 사실 하나를 그대로 옮긴 것이었고, 여러 사실을 엮은 건 3개였어요. 그 3개 중 하나가 흥미로웠어요. "처음엔 Zustand로 하라고 했고, 서준이 TanStack Query를 제안했고, 팀이 합의했다"를 한 문단으로 이어 붙였거든요. 다만 예전 사실인 "모든 상태에 Zustand"가 무효로 표시되지는 않았어요. 49개 노드 전부 상태가 `valid`였어요.

### recall, 검색기 넷이 한 일을 다 보여 줘요

recall에 `trace: true`를 주면 검색기마다 어떤 후보를 몇 등으로 올렸는지, 합친 뒤와 재정렬 뒤에 순위가 어떻게 바뀌었는지가 응답에 같이 와요. 이 도구에서 가장 마음에 든 부분이에요. 검색이 왜 그렇게 나왔는지 추측할 필요가 없거든요.

*[그림] "민아가 반대하는 배포 요일"을 물었을 때예요. 재정렬 모델이 정답 둘에 1.00을, 나머지에 0.22 이하를 줬어요.*

recall은 LLM을 부르지 않아요. 임베딩과 재정렬이 로컬에서 돌고, 질문 7개 모두 0.17~0.22초에 끝났어요. 터미널에 찍은 요약은 이런 모양이에요.

*실행 결과*

```
=== Q3 시간(영어): What was decided in the week of October 19, 2026?  (0.20s, 결과 26개)
  temporal_constraint: {"start": "2026-10-19T00:00:00", "end": "2026-10-19T23:59:59.999999"}
  검색기별 후보 수: semantic=49, bm25=31, graph=7, temporal=15
  1. [world] Team agreed to transition server state to TanStack Query starting today | When: 2026-10-19 | Involving: Mina (
     rrf#2 (semantic#12 bm25#1 temporal#13) → rerank 0.98, final 0.95
  2. [observation] Team agreed to transition server state to TanStack Query starting today | When: 2026-10-19 | Involving: Mina (
     rrf#17 (semantic#15 bm25#30 temporal#14) → rerank 0.90, final 0.88
  3. [observation] User instructed to use Zustand for state management, AG Grid for data table, and pnpm for package management. 
     rrf#34 (semantic#33 temporal#15) → rerank 0.61, final 0.61
  4. [world] Seojun proposed moving server state to TanStack Query and using Zustand only for UI state | When: 2026-10-19 |
     rrf#6 (semantic#14 bm25#12 temporal#7) → rerank 0.37, final 0.39
```

결과를 보면 같은 문장이 world 사실로 한 번, observation으로 한 번 실릴 때가 있어요. 사실 하나를 그대로 옮긴 observation이 많아서 그런데, 요청에 `prefer_observations` 옵션이 있어 겹치는 쪽을 빼 달라고 할 수 있어요. 이 옵션은 써 보지 않았어요.

날짜가 든 질문에서는 시간 검색기가 켜져요. 10월 19일을 알아보고 그날 사실 9개를 후보로 올렸고, 정답이 거기서 1등이었어요. 다만 "week of"는 읽지 못해서 범위가 그 하루로만 잡혔어요. 반대로 `react-day-picker`라는 낱말만 넣은 질문에는 엉뚱하게 2026-01-06이라는 날짜 조건이 붙었어요. 라이브러리 이름의 day를 날짜로 본 것 같은데, 그날 기억이 없어서 결과에는 영향이 없었어요.

*[그림] 정답 사실이 검색기마다 몇 등이었는지예요. 위는 기본 설정, 아래는 임베딩과 BM25 사전을 바꾼 설정이에요.*

검색기별로 보면 이래요. 기본 임베딩은 영어 전용이라 한국어 질문에서 약했어요. "엑셀 내보내기가 왜 멈췄나요"를 물으면 뜻 검색 1등이 배포 요일 이야기였고 정답은 6등이었죠. BM25도 한국어에는 힘이 없어요. pg0의 전문 검색은 영어 사전을 쓰기 때문에 한국어 질문에 후보를 1~4개밖에 못 올렸어요. 그래도 최종 순위가 무너지지 않은 건 재정렬 모델 덕이에요. `hs-rerank-1`은 한국어를 포함해 여덟 언어를 읽는데, 한국어 질문과 영어로 저장된 사실을 0.97로 맞붙였어요.

그래프 검색기는 기본 설정에서 한 일이 없었어요. 사실이 23개뿐인 bank라 뜻 검색이 23개를 전부 후보로 올렸고, 그래프가 따로 찾아낸 후보는 0개였거든요. 그래프의 몫은 기억이 훨씬 많을 때 드러날 텐데 이번 크기로는 확인하지 못했어요.

### 한국어용으로 설정을 바꾸면

문서가 권하는 대로 임베딩을 다국어 모델로 바꾸고, BM25 사전을 `simple`로 바꿔서 새 DB에 같은 대화를 다시 넣었어요. 임베딩 차원이 걸려 있어서 기존 DB에 덮어쓸 수는 없어요.

```
HINDSIGHT_API_EMBEDDINGS_LOCAL_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
HINDSIGHT_API_TEXT_SEARCH_EXTENSION_NATIVE_LANGUAGE=simple
```

뜻 검색은 확실히 나아졌어요. 한국어 엑셀 질문에서 정답이 6등에서 2등으로 올랐고, 뜻 검색 1등도 엑셀 신고 사실로 바뀌었어요. 후보 수도 달라졌는데, 영어 모델은 무엇을 물어도 23개를 다 올렸지만 다국어 모델은 3~15개만 올렸어요. 그 빈자리에 그래프 후보가 들어오기 시작해서, 날짜 질문에서는 뜻 검색이 놓친 정답을 그래프가 2등으로 올렸고요.

BM25는 여전했어요. `simple` 사전은 띄어쓰기로만 자르니까 "민아가"와 "민아는"이 다른 낱말이에요. 문서에 따르면 한국어 낱말 검색을 제대로 하려면 pgroonga나 pg\_search 확장이 필요한데, 둘 다 pg0에는 들어 있지 않아서 외부 PostgreSQL을 붙여야 해요. 최종 순위는 두 설정 모두 일곱 질문에서 정답이 3위 안이었어요. 이 크기에서는 재정렬이 차이를 다 덮은 셈이라, 설정을 바꾼 효과는 기억이 많아져야 드러날 거예요. 다국어 모델을 받느라 캐시는 387MB에서 865MB로 늘었어요

### reflect, 답은 맞는데 값이 나가요

reflect는 질문을 받으면 LLM이 검색 도구를 스스로 골라 부르고, 모은 기억으로 답을 써요. 두 번 물어봤어요.

*실행 결과*

```
=== R1: I just fetched the order list from the API. Should I put it in a Zustand store? Answer briefly and say why.
 status=200 27.0s, Ollama 호출 4회, usage={'input_tokens': 31892, 'output_tokens': 317, 'total_tokens': 32209, 'cached_tokens': 0, 'thoughts_tokens': 0}
No, you should not put the order list in a Zustand store. The team has decided to stop putting fetched data into Zustand stores, as mentioned in the observation that 'Assistant will stop putting fetched data into Zustand stores.' Additionally, there were issues with stale data bugs caused by manual cache invalidation in Zustand stores, which led to the decision to transition server state to TanStack Query and use Zustand only for UI state. Since the order list is likely server data, it should be managed through TanStack Query instead of a Zustand store.
  tool: search_observations {"tool": "search_observations", "query": "Should I put the order list in a Zustand store?", "max_tokens": 5000, "reason": "To determine if using a Zustand store is appropriate for storing the order li 140ms
  tool: recall {"tool": "recall", "query": "Should I put the order list in a Zustand store?", "max_tokens": 5000, "max_chunk_tokens": 1000, "reason": "To find raw facts that may answer whether the order list should  129ms
  based_on: {'memories': 9, 'mental_models': 0, 'directives': 0}
```

첫 질문은 함정이었어요. 첫 대화에서는 "받아 온 데이터도 Zustand에"라고 했다가 2주 뒤에 바꿨거든요. reflect는 바뀐 결정을 따라갔고 이유까지 붙였어요. 한국어 질문에는 한국어로 답했는데, 규칙과 이유는 맞았지만 직렬화를 Web Worker로 옮긴 사람을 지호가 아니라 서준이라고 썼어요. 작은 모델이라 그런지 누가 했는지에서 한 번 미끄러졌네요.

비용은 여기서 커져요. 질문 하나에 LLM 호출이 4회였고 입력이 31,892토큰, 32,236토큰이었어요. 도구 정의와 검색 결과가 매 호출마다 다시 들어가기 때문이에요. 시간은 로컬에서 27초와 29초였어요.

*[그림] reflect 두 번의 출력이에요. 답과 함께 어떤 도구를 불렀는지, 기억 몇 개를 근거로 썼는지가 와요.*

### mental model, 미리 써 두는 답

매번 3만 토큰을 쓰지 않으려면 mental model을 쓰라는 게 이 도구의 설계예요. 질문을 하나 등록하면 서버가 reflect를 돌려 답을 저장해 두고, 읽을 때는 DB에서 꺼내기만 해요.

```
POST /v1/default/banks/fe-team/mental-models
{"id": "team-conventions", "name": "Team conventions",
 "source_query": "What conventions and rules does this frontend team follow (state management, packages, deploys, exports)?"}
```

*실행 결과*

```
## Team Conventions and Rules

### State Management

- The team uses **Zustand** for state management, specifically for UI state, while **TanStack Query** is used for server state. This transition was agreed upon starting on 2026-10-19.
- The **Assistant** will no longer store fetched data in Zustand stores.
- The team identified **stale data bugs** caused by manual cache invalidation in Zustand stores and is now moving server state to TanStack Query.
- Seojun proposed and is responsible for moving server state to TanStack Query and using Zustand only for UI state.
- The legacy orders screen uses **YYYY.MM.DD** date format, and the new screen must maintain this format.
…
```

만드는 데 LLM 호출 5회, 입력 40,967토큰이 들었고 읽는 데는 0.009초였어요. 내용은 대체로 맞았어요. 다만 Web Worker 규칙이 배포 항목 아래에도 들어가 있는 식으로 자리가 어긋난 줄이 몇 개 있었어요. README는 기억이 늘면 뒤에서 다시 쓴다고 설명하는데, 그때마다 이만큼의 호출이 또 든다는 뜻이기도 해요. 제가 만든 것은 `trigger`의 `refresh_after_consolidation`이 false로 들어가 있어서 자동으로 다시 쓰이지는 않았어요.

### LLM 호출을 다 세어 보면

*[그림] 이번 실험 전체의 LLM 사용량이에요. 서버가 남기는 호출 기록에서 셌고, 옆에서 따로 센 요청 수와 맞았어요.*

대화 5개를 넣고, 두 번 묻고, mental model 하나를 만드는 데 호출 23회, 입력 146,146토큰, 출력 11,249토큰이었어요. 로컬 모델이라 돈은 안 들었지만 유료 모델이라면 계산이 필요한 숫자예요. 같은 날 써 본 [mem0](2026-12-04-mem0.html)는 저장 한 번에 호출 1회로 끝났는데, Hindsight는 저장 뒤 정리에 한 번이 더 붙고 답변에 네 번이 붙어요. README는 이런 잔 판단을 맡길 작은 전용 모델(decision model)을 소개하는데, 이번에는 써 보지 않았어요.

시간 이야기도 해야 공정할 것 같아요. 제가 쓴 Ollama는 다른 작업과 같이 쓰는 것이라 줄이 길 때가 있었어요. 첫 retain은 313초가 걸렸는데 대부분 기다린 시간이었고, 한가할 때는 대화 5개가 2분 57초에 다 들어갔어요. 처음에는 서버 쪽 문제인 줄 알고 한참 헤맸는데, 같은 요청을 Ollama에 직접 보내 보니 3초면 끝나더라고요.

### MCP는 기본으로 켜져 있어요

서버를 띄우면 bank마다 MCP 주소가 생겨요. 에이전트에 붙이지는 않고, 도구 목록만 직접 받아 봤어요.

```
POST http://127.0.0.1:37903/mcp/fe-team/   (initialize → tools/list)
```

*실행 결과*

```
36 tools, 정의 크기 68069 chars
- retain : Store important information to long-term memory.
- sync_retain : Store information to long-term memory and wait for completion.
- recall : Search memories to provide personalized, context-aware responses.
- reflect : Generate thoughtful analysis by synthesizing stored memories with the bank's personality.
…
- delete_bank : Delete this memory bank and all its data.
- clear_memories : Clear all memories from this bank without deleting the bank itself.
```

도구가 36개고 정의만 68,069자예요. 에이전트 컨텍스트에 그대로 올리기엔 큰 편이죠. 그 안에 `delete_bank`와 `clear_memories`도 들어 있고요. `HINDSIGHT_API_MCP_ENABLED_TOOLS=recall,reflect`처럼 줄일 수 있다고 문서에 나와 있어요. 토큰 없이 그냥 열려 있었으니 `HINDSIGHT_API_MCP_AUTH_TOKEN`도 같이 주세요.

### 텔레메트리와 설치기는 코드로 확인했어요

텔레메트리는 코드에서 찾지 못했어요. API 서버, embed 데몬, CLI, 코딩 에이전트 통합에서 posthog, sentry, segment, scarf 같은 이름과 버전 확인 코드를 찾아봤는데 나온 건 OpenTelemetry뿐이었어요. 이건 기본이 꺼져 있고, 켜려면 주소를 직접 줘야 해요. 실행 중에 서버가 밖으로 나간 곳은 로그 기준으로 huggingface.co뿐이었어요.

대신 안에 남는 게 있어요. LLM 호출 기록이 기본으로 켜져 있어서 프롬프트와 응답 전문이 `llm_requests` 테이블에 하루 동안 남고, `/llm-requests` API로 읽혀요. 디버깅에는 고마운 기능인데, 대화 원문이 한 벌 더 저장된다는 뜻이기도 해요.

코딩 에이전트 설치기 `npx @vectorize-io/hindsight-coding-agents install claude-code`는 실행하지 않고 0.9.1 소스만 읽었어요. 읽은 대로 적으면 이래요.

- 런타임을 `~/.hindsight/coding-agents/`에 복사하고, `~/.claude/settings.json`에 SessionStart, UserPromptSubmit, Stop 훅 셋을 넣어요. `claude mcp add --scope user`로 MCP 서버도 등록하고 스킬 폴더 둘을 만들어요. Codex는 `~/.codex/hooks.json`과 `config.toml`이 바뀌어요.
- 붙는 서버의 기본값은 Hindsight Cloud예요. 주소가 `https://api.hindsight.ai`고 토큰이 있어야 해요. 내 맥에서만 돌리려면 `--server daemon`을 줘야 하고, 그러면 `uvx hindsight-embed@latest`가 127.0.0.1:9077에 떠요.
- 데몬 모드에서 LLM은 API 키 환경 변수를 먼저 찾고, 없으면 PATH의 `claude`를 써요. 즉 Claude Code 로그인으로 추출이 돌아요.
- 세션이 끝날 때마다 대화 기록을 bank에 넣는 게 기본이에요. git 기록은 커밋 메시지만 보내고요. bank 이름은 `coding-agent::저장소이름`이에요.
- 24시간에 한 번 `npm view`로 새 버전을 확인하고, 있으면 스스로 `npx … update`를 띄워요. `HINDSIGHT_AUTO_UPDATE=false`로 꺼요.
- 프로젝트 범위 설치나 미리 보기 옵션은 없고, `uninstall` 명령은 있어요. 바꾸는 파일마다 `.hindsight-backup`을 한 번 남겨요.

## 써 보니

### 좋았던 점

- recall의 trace가 검색기별 순위와 점수를 전부 보여 줘서, 검색이 이상할 때 어디가 문제인지 바로 알 수 있어요.
- recall 자체는 LLM 없이 0.2초 안팎이고, 다국어 재정렬 모델이 기본이라 한국어 질문도 순위가 무너지지 않았어요.
- `pip` 한 줄로 PostgreSQL까지 떠요. 끌 때도 SIGTERM 한 번에 서버와 DB가 같이 내려갔어요. 기동 도중에 강제로 죽인 한 번만 PostgreSQL이 남아서 `pg0 stop`으로 내렸고요.
- LLM 호출 기록, 토큰 사용량, 프롬프트 미리 보기 API가 있어서 비용을 직접 셀 수 있어요.
- 텔레메트리를 코드에서 찾지 못했어요.

### 아쉬웠던 점

- 저장과 답변이 LLM을 많이 써요. reflect 한 번에 입력 3만 2천 토큰은 가볍게 부를 수 있는 양이 아니에요.
- 기본 임베딩이 영어 전용이고, pg0로는 한국어 낱말 검색을 제대로 할 방법이 없어요.
- 로컬 qwen3:8b로는 한국어 대화가 영어로 저장되거나, 같은 사람이 두 엔티티로 갈리거나, experience 분류가 빗나갔어요. 큰 모델에서는 다를 수 있지만 확인하지 못했어요.
- 가상환경 2.2GB에 모델 캐시가 더해져요. 메모리 하나 붙이자고 깔기엔 덩치가 커요.
- 기본 바인딩이 `0.0.0.0`이고 REST와 MCP 모두 인증이 없어요.

> **주의: 띄우기 전에 정할 것**
>
> 서버는 기본값으로 모든 네트워크 인터페이스에 인증 없이 열려요. MCP에는 bank를 지우는 도구까지 들어 있고요. `HINDSIGHT_API_HOST=127.0.0.1`을 주고, 밖에서 붙어야 하면 `HINDSIGHT_API_TENANT_API_KEY`와 `HINDSIGHT_API_MCP_AUTH_TOKEN`을 같이 쓰세요. 임베디드 PostgreSQL은 계정이 `hindsight:hindsight`로 고정이고 포트를 안 주면 5432를 잡았어요.

## 어디에 써먹을 수 있을까

### 사용자별 기억이 필요한 챗봇이나 사내 도우미

아이디어예요. 사용자마다 bank를 하나씩 주고, 답하기 전에 recall로 관련 기억만 가져오는 식이 가장 값싸요. 이번에 본 대로 recall은 LLM을 안 부르니까요. reflect는 "이 사용자에 대해 정리해 줘" 같은 드문 요청에만 쓰는 편이 맞아 보여요.

### 프로젝트 규칙을 한 장으로 유지하기

mental model은 직접 만들어 봤어요. "이 팀의 규칙"처럼 자주 묻는 질문을 등록해 두면 에이전트가 세션을 시작할 때 0.009초에 읽을 수 있는 한 장이 생겨요. 다만 작은 모델이 쓴 장은 사람이 한 번 읽어 봐야 했어요.

### 검색 품질을 따져 보는 실험대

이것도 해 본 쪽이에요. trace 덕분에 임베딩 모델을 바꾸면 무엇이 달라지는지 숫자로 볼 수 있었어요. 메모리 도구를 고르기 전에 내 데이터로 벡터, BM25, 재정렬이 각각 얼마나 하는지 재 보는 용도로도 쓸 만해요.

### 코딩 에이전트의 프로젝트 기억

아이디어고, 권하기 전에 조건이 붙어요. 설치기가 기본으로 클라우드에 붙고 세션 기록을 자동으로 올리니, 회사 코드라면 `--server daemon`과 로컬 LLM 조합부터 따져 봐야 해요. 훅으로 세션을 쌓는 일만 필요하다면 [claude-mem](2026-12-04-claude-mem.html)이나 [MemPalace](2026-12-04-mempalace.html)가 더 가벼워요.

## 마치며

Hindsight는 메모리 도구라기보다 메모리 서버예요. 뽑고, 묶고, 찾고, 답하는 단계가 다 들어 있고 단계마다 속을 들여다볼 창이 나 있어요. 그만큼 무겁고 LLM을 많이 불러요. 사용자나 프로젝트의 기억을 서비스로 따로 굴릴 팀, 그리고 추출에 쓸 만한 모델이 있는 팀에 조건부로 권해요. 혼자 쓰는 코딩 에이전트에 기억 하나 붙이려는 거라면 과해요.

README의 LongMemEval 점수는 이번 글에서 다루지 못했어요. 재현하려면 큰 모델과 긴 실행이 필요해서요. 로컬 8B 모델로 본 품질을 그 점수와 나란히 놓을 수는 없으니, 이 글의 품질 이야기는 "작은 모델을 붙이면 이런 일이 생긴다"로만 읽어 주세요.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python hindsight-all
HINDSIGHT_API_HOST=127.0.0.1 \
HINDSIGHT_API_LLM_PROVIDER=ollama \
HINDSIGHT_API_LLM_BASE_URL=http://127.0.0.1:11434/v1 \
HINDSIGHT_API_LLM_MODEL=qwen3:8b \
venv/bin/hindsight-api
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Apple Silicon), Python 3.12 가상환경, uv, Ollama 0.32.5 + qwen3:8b (5.2GB) |
| 설치·첫 실행까지 | 설치 23.9초(패키지 219개), 첫 서버 기동 44초(모델 387MB 받기와 DB 마이그레이션 포함) |
| 라이선스 · 스타 | MIT · ★ 64,909 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/hindsight` (504MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/hindsight`: 가상환경 2.3GB, 가짜 HOME 1.1GB (`.pg0` 225MB, Hugging Face 캐시 865MB) |
| 포트 | API 127.0.0.1:37903, 임베디드 PostgreSQL 127.0.0.1:37904. 첫 기동 한 번은 DB가 5432에 떴다가 바로 내렸어요. |
| 폴더 밖에 남은 것 | Ollama 모델 qwen3:8b 5.2GB (`~/.ollama`). 그 밖에는 없음 |
| 돌리지 않은 것 | 코딩 에이전트 설치기(소스만 읽음), 웹 UI인 control plane(배정받은 포트 둘을 API와 DB가 써서), decision model, LongMemEval 재현, Hindsight Cloud |
| 관찰용 덧붙임 | 서버 프로세스에 `sitecustomize.py`를 얹어 127.0.0.1:11434로 가는 요청 수와 시간만 기록했어요. 서버 동작은 바꾸지 않았어요. |

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "hindsight-all==1.3.1"
./run-server.sh                      # 가짜 HOME, 127.0.0.1:37903, pg0://hindsight:37904, ollama/qwen3:8b
python demo/retain.py demo/convs.json   # 대화 5개 retain
python demo/recall.py                   # 질문 7개 recall (trace=true)
python demo/arms.py                     # 검색기별 등수 요약
python demo/reflect.py                  # reflect 2회
curl -X POST …/banks/fe-team/mental-models   # mental model 1개
curl …/mcp/fe-team/                     # MCP tools/list
./run-server-ko.sh                   # 다국어 임베딩 + simple 사전, pg0://hindsight-ko:37904
python demo/retain.py demo/convs.json && python demo/recall.py
```
