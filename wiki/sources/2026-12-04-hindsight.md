---
name: 2026-12-04-hindsight
description: "원문 글: Hindsight, 4종 검색 추적은 투명하지만 저장과 답변 LLM 비용이 큰 메모리 서버. 대화에서 사실을 추출해 적재하고 네 가지 검색기로 조회하며 축적된 기억으로 답변까지 작성하는 에이전트 메모리 서버입니다."
metadata:
  type: "article"
  title: "Hindsight, 4종 검색 추적은 투명하지만 저장과 답변 LLM 비용이 큰 메모리 서버"
  date: "2026-12-04"
  repo: "hindsightai/hindsight"
  tags: ["AI", "에이전트 메모리", "로컬 LLM", "MCP"]
  reading_minutes: 16
  byline: "github.com/hindsightai/hindsight 읽는 데 16분 hindsight-all 1.3.1 (PyPI), 클론 4b8dfb6"
  human_page: "../../site/2026-12-04-hindsight.html"
---

# Hindsight, 4종 검색 추적은 투명하지만 저장과 답변 LLM 비용이 큰 메모리 서버

대화에서 사실을 추출해 적재하고 네 가지 검색기로 조회하며 축적된 기억으로 답변까지 작성하는 에이전트 메모리 서버입니다.

## 요약

대화에서 사실을 추출해 적재하고 4종 검색기로 조회하며 축적된 기억으로 답변까지 작성하는 에이전트 메모리 서버입니다. 로컬 qwen3:8b로 검증한 결과 조회 속도와 검색 추적 투명성은 뛰어났으나 적재 후 통합과 답변 생성에 많은 LLM 토큰이 소모되었습니다.

**판정: 별도 메모리 서버를 운영할 팀에 조건부 권장** 사용자나 프로젝트 단위 기억을 전용 서버로 운영하며 추출용 LLM 자원을 갖춘 팀에 적합합니다. 개인 코딩 에이전트 단독 용도로는 무겁고 기본 설정이 `0.0.0.0` 무인증 바인딩이므로 기동 전 루프백 제한과 토큰 설정이 필수입니다.

### 동작 흐름

1. **retain 적재**: 대화를 입력하면 LLM이 사실, 인물, 시점을 추출해 PostgreSQL에 저장합니다.
2. **consolidation 통합**: 백그라운드에서 LLM이 개별 사실을 묶어 상위 observation을 생성합니다.
3. **recall 조회**: 벡터, BM25, 그래프, 시간 검색 결과를 합쳐 로컬 모델로 재정렬하며 LLM은 쓰지 않습니다.
4. **reflect 추론 답변**: LLM이 검색 도구를 반복 호출해 모은 기억으로 질문 답변을 작성합니다.
5. **mental model 캐싱**: 자주 묻는 질문의 답변을 미리 생성해 두고 DB에서 즉시 읽습니다.

### 추출부터 추론 답변까지 전 단계를 내장한 구조

스타 약 6만 5천 개인 Hindsight는 벡터와 그래프 결합 및 LongMemEval 최고 점수를 내세우는 에이전트 메모리 서버입니다.

실제 운영에서 중요한 대화당 LLM 호출 횟수, 4종 검색기의 개별 기여도, 한국어 처리 품질을 확인하려고 외부 API 키 없이 로컬 모델만 연결해 검증했습니다.

*[그림] 공식 아키텍처 도식입니다. 도식의 Opinions 항목은 최신 문서에서 mental models로 불립니다. 출처: Hindsight README*

### 한 줄 설치 뒤에 따라오는 2.2GB 가상환경과 포트 주의점

`pip install hindsight-all` 명령 하나로 서버와 임베디드 PostgreSQL이 함께 설치되지만 로컬 임베딩 및 재정렬용 torch 의존성 때문에 가상환경이 2.2GB를 차지하고 첫 기동 시 모델 캐시 387MB를 추가로 내려받습니다.

기본 바인딩이 `0.0.0.0`이라 `127.0.0.1`로 제한했고 DB 포트 미지정 시 5432를 바로 점유하므로 `pg0://이름:포트` 형식으로 포트를 분리했습니다.

- 23.9 초: 패키지 219개 설치 시간, 1회
- 2.2 GB: 설치 직후 가상환경 용량
- 387 MB: 기본 임베딩 및 재정렬 모델 캐시
- 44 초: 모델 다운로드를 포함한 첫 기동, 1회

### 대화 5건에서 사실 25개 추출과 소형 모델의 한영 혼선

프런트엔드 팀의 합성 대화 5건 중 2건을 한국어로 구성해 적재했습니다. retain 1회당 추출 LLM 호출은 1회였으나 7,605자 시스템 프롬프트 때문에 짧은 대화에도 입력 2,400토큰 이상이 들어갔습니다.

상대 날짜 변환과 담당자 추출은 정확했으나 로컬 qwen3:8b 환경에서 한국어 장애 회고가 두 차례 모두 영문으로 번역 저장되고 Mina와 민아 엔티티가 분리되었으며 작업 기록이 experience 대신 world로 분류되었습니다.

*[그림] 대화별 추출 사실 건수와 저장 언어입니다. 한국어 대화 1건이 영문으로 번역 저장되었습니다.*

적재 직후 백그라운드 통합이 돌며 observation 24개를 만들었으나 21개는 단일 사실 복제였고 변경된 과거 결정 노드가 무효로 표시되지는 않았습니다.

### 0.2초 무호출 응답과 검색기별 점수를 다 보여 주는 recall

`trace: true` 옵션을 켜면 4종 검색기가 각각 몇 위로 올렸는지와 재정렬 후 최종 점수가 모두 반환되어 디버깅이 명쾌합니다. LLM 호출 없이 질의 7건 모두 0.17~0.22초 만에 끝났습니다.

날짜 질의에서는 시간 검색기가 정확히 작동했으나 week of 표현은 단일 일자로 좁혀 잡았고 `react-day-picker` 단어에서 day를 날짜로 오인하는 작은 오탐도 있었습니다.

*[그림] 한국어 질의 trace 화면입니다. 다국어 재정렬 모델이 정답 후보 두 건에 1.00점을 부여했습니다.*

단일 사실을 그대로 복사한 observation 탓에 동일 문장이 중복 반환되기도 하며 문서상 `prefer_observations` 옵션으로 제어할 수 있습니다.

### 다국어 임베딩 교체 효과와 내장 pg0의 한국어 검색 한계

기본 영어 임베딩과 영어 BM25 사전에서는 한국어 질의의 의미 검색 정답이 6위로 밀렸으나 8개 언어를 지원하는 재정렬 모델이 최종 순위를 3위 안으로 방어했습니다.

다국어 임베딩과 `simple` 사전으로 교체해 새 DB에 적재하자 의미 검색 정답이 2위로 올랐고 그래프 검색기도 후보를 보탰습니다. 다만 본격적인 한국어 형태소 BM25 검색에는 pgroonga 확장을 갖춘 외부 PostgreSQL이 필요합니다.

*[그림] 질의 7건의 검색기별 정답 순위입니다. 상단이 기본 설정, 하단이 다국어 모델 설정입니다.*

다국어 모델 추가로 캐시가 865MB로 늘었고 임베딩 차원이 바뀌면 기존 DB를 재사용할 수 없어 처음부터 다시 적재해야 합니다.

### 최신 결정을 짚어내지만 질의당 3만 토큰이 드는 reflect

상태 관리 도구를 도중에 바꾼 함정 질의에서 reflect는 최신 결정과 변경 이유를 정확히 답변했으나 담당자 이름을 한 번 잘못 적었습니다.

질문 1건당 LLM 호출 4회, 입력 약 3만 2천 토큰이 소모되어 비용 부담이 크므로 반복 조회하는 질문은 생성에 5회 호출이 들고 조회는 0.009초에 끝나는 mental model로 등록해 두는 편이 합리적입니다.

*[그림] reflect 2회 실행 출력입니다. 답변 본문과 내부 검색 도구 호출 내역 및 근거 기억 수가 함께 표시됩니다.*

소형 모델이 작성한 mental model에는 일부 항목 중복 배치가 있어 초기 생성 후 사람의 검토가 필요했습니다.

### 총 14.6만 입력 토큰 비용과 설치기 클라우드 기본값 주의

대화 5건 적재, reflect 2회, mental model 1건 생성에 총 LLM 호출 23회, 입력 146,146토큰이 소모되었습니다. 외부 텔레메트리는 없으나 프롬프트 전문이 내부 테이블에 24시간 보관되고 36개 도구가 열린 MCP 엔드포인트가 무인증으로 노출됩니다.

소스 코드로 점검한 코딩 에이전트 설치기는 기본으로 외부 Hindsight Cloud에 연결되어 세션 기록을 자동 전송하고 전역 훅 3개를 등록합니다.

*[그림] 단계별 LLM 호출 횟수와 토큰 집계표입니다. recall은 LLM 호출이 없어 제외되었습니다.*

병렬 작업과 공유한 Ollama 대기열 때문에 첫 적재 시간은 길었으나 유휴 시에는 대화 5건이 2분 57초 만에 모두 처리되었습니다.

### 검증 결과

**된 것**

- 로컬 qwen3:8b 연결로 retain, recall, reflect, mental model 전 기능 동작
- 1회 실험 기준 질의 7건 모두 최종 상위 3위 내 정답 포함
- LLM 호출 없이 0.17~0.22초 만에 끝나는 빠른 recall 응답
- trace 옵션으로 4종 검색기별 순위와 재정렬 점수 즉시 확인

**안 된 것과 아쉬운 점**

- 한국어 장애 회고 대화가 두 차례 모두 영문으로 번역 저장됨
- 동일 인물의 한글과 영문 이름이 별개 엔티티로 분리됨
- 소규모 데이터에서 기본 설정 그래프 검색기의 추가 후보 0건
- 포트 제한과 모델 체급 한계로 웹 UI 및 LongMemEval 재현 미실시

### 적합한 상황

**적합한 경우**

- 사용자별 또는 프로젝트별 기억을 전용 서버로 분리 운영할 팀
- 검색 결과 순위의 산출 근거를 세밀하게 추적하고 조정해야 할 때
- 사실 추출용 LLM 비용과 PostgreSQL 운영 자원을 감당할 수 있는 환경

**맞지 않는 경우**

- 개인 코딩 에이전트에 가볍게 세션 기억만 붙이려는 경우
- 적재와 추론 단계의 반복 LLM 호출 비용을 최소화해야 할 때
- 외부 PostgreSQL 없이 정교한 한국어 어절 검색이 필수인 환경

### 활용 시나리오

- **사용자별 기억을 분리하는 챗봇 서버를 구축할 때** [아이디어]: 사용자마다 개별 bank를 두고 응답 전 LLM 호출이 없는 recall만 조회해 비용을 아낍니다. 실제 서비스 연동은 아이디어 단계입니다.
- **세션 시작 시 읽을 팀 규칙 요약본을 유지할 때** [직접 확인]: 자주 쓰는 질문을 mental model로 등록해 0.009초 만에 조회합니다. 소형 모델 생성본은 사람의 사전 검수가 필요했습니다.
- **다국어 임베딩과 재정렬 조합을 정량 비교할 때** [직접 확인]: trace 출력으로 모델 교체 전후 검색기별 순위 변화를 바로 대조했습니다. 자체 데이터의 검색 품질 평가용으로 적합합니다.
- **코딩 에이전트에 프로젝트 기억을 연결할 때** [아이디어]: 설치기가 기본으로 클라우드에 세션을 전송하므로 비공개 코드에서는 `--server daemon` 검증이 먼저이며 직접 실행하지는 않았습니다.

### 설치 전 확인 사항

- [높음] 기본 바인딩이 `0.0.0.0`이고 REST와 MCP에 인증이 없으므로 `HINDSIGHT_API_HOST=127.0.0.1`과 `HINDSIGHT_API_MCP_AUTH_TOKEN` 설정이 필수입니다.
- [높음] 소스 코드 기준 코딩 에이전트 설치기는 기본으로 Hindsight Cloud에 연결되어 세션 기록을 전송하므로 로컬 구동 시 `--server daemon`을 지정해야 합니다.
- [중간] LLM 프롬프트와 응답 원문이 내부 `llm_requests` 테이블에 24시간 동안 보관됩니다.
- [중간] 내장 PostgreSQL은 고정 계정 `hindsight:hindsight`를 쓰며 포트 미지정 시 5432 포트를 점유합니다.
- [낮음] 가상환경 2.2GB와 모델 캐시 최소 387MB의 디스크 용량이 필요합니다.

### 시작 명령

사전에 Ollama에 qwen3:8b 모델이 준비되어 있어야 하며 첫 기동 시 임베딩과 재정렬 모델을 내려받습니다.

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

- Hindsight는 `retain`, `recall`, `reflect` 세 가지 동작으로 운영하는 메모리 서버입니다. 적재 시 LLM이 사실을 추출하고 조회 시 벡터, BM25, 그래프, 시간 검색 결과를 합쳐 재정렬하며 `pip install hindsight-all` 한 줄로 임베디드 PostgreSQL까지 함께 구동됩니다.
- 로컬 qwen3:8b 모델로 합성 대화 5건을 적재하고 질의 7건을 조회한 결과 일곱 건 모두 정답 사실이 상위 3위 안에 들었고 recall 응답은 LLM 호출 없이 0.2초 안팎에 끝났습니다. 반면 대화 5건 적재, reflect 2회, mental model 1건 생성에 LLM 호출 23회와 입력 146,146토큰이 들었으며 한국어 회고 한 건은 두 차례 모두 영어로 번역되어 저장되었습니다.
- 사용자나 프로젝트 단위 기억을 별도 서버로 운영할 팀에 조건부로 권장합니다. 소스 코드에서 외부 텔레메트리는 확인되지 않았으나 서버 기본값이 `0.0.0.0` 무인증 바인딩이고 코딩 에이전트 설치기는 기본으로 Hindsight Cloud에 연결되므로 사전 설정 변경이 필수입니다.

에이전트 메모리 도구들은 대개 README에서 벡터와 그래프 결합 및 벤치마크 1위를 내세웁니다. 스타 약 6만 5천 개인 Hindsight 역시 상단에 LongMemEval 최고 점수 도표를 배치하고 있습니다.

실제 도입 단계에서 확인해야 할 핵심은 대화 한 건 적재에 드는 LLM 호출 횟수, 네 가지 검색기의 실질 기여도, 한국어 대화 처리 품질입니다. 외부 API 키 없이 로컬 모델만 연결해 내부 동작을 직접 검증했습니다.

기존에 살펴본 원문 색인형 [MemPalace](2026-12-04-mempalace.html), 훅 요약형 [claude-mem](2026-12-04-claude-mem.html), 사실 추출형 [mem0](2026-12-04-mem0.html), 시간축 그래프형 [Graphiti](2026-12-04-graphiti.html)와 비교하면 Hindsight는 추출, 통합, 다중 검색, 추론 답변까지 가장 많은 처리 단계를 거칩니다.

## 세 가지 API 동작과 네 종류의 기억 계층

클라이언트가 호출하는 핵심 동작은 세 가지입니다. `retain`은 텍스트를 적재하고 `recall`은 관련 기억을 검색해 반환하며 `reflect`는 서버가 스스로 기억을 반복 조회해 질문에 맞는 답변문을 작성합니다.

저장되는 기억은 네 종류로 나뉩니다. 외부 세계의 사실은 world, 에이전트가 직접 수행한 작업은 experience로 분류됩니다. 백그라운드에서는 개별 사실들을 묶어 상위 요약인 observation을 생성하며, 자주 쓰는 질문을 등록해 두면 답변을 미리 갱신해 두는 mental model도 지원합니다. 격리 단위인 bank는 사용자 한 명이나 프로젝트 하나마다 개별 할당합니다.

*[그림] 공식 아키텍처 개요도입니다. 도식의 Opinions 항목은 최신 README에서 mental models라는 이름으로 바뀌었습니다. 출처: Hindsight README*

기반 저장소는 PostgreSQL이며 벡터 검색에는 pgvector, 어절 검색에는 PostgreSQL 전문 검색을 씁니다. 별도 DB 설치 없이 바로 실행할 수 있도록 pg0 임베디드 PostgreSQL이 패키지에 내장되어 있으며, LLM 공급자는 OpenAI부터 Ollama까지 선택할 수 있고 임베딩과 재정렬 모델은 기본 로컬 구동입니다.

## 로컬 qwen3:8b 기반 적재, 4종 검색, 추론 비용 검증

macOS 작업 폴더 내 가상환경에 패키지를 설치하고 가짜 HOME으로 격리해 실행했습니다. LLM은 동일 장비 Ollama의 5.2GB 모델인 qwen3:8b를 연결했습니다. 공식 벤치마크의 대형 상용 모델과는 체급이 다르므로 아래 추출 품질은 로컬 qwen3:8b 1회 실험 결과로 참고해야 합니다. 입력 데이터는 프런트엔드 팀의 주문 화면 이관을 가정한 합성 대화 5건이며 이 중 2건은 한국어입니다.

### 패키지 219개와 모델 캐시로 2.2GB를 차지하는 설치 구조

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "hindsight-all==1.3.1"
```

설치는 23.9초 만에 끝났으나 로컬 임베딩과 재정렬용 torch 580MB, transformers, sentence-transformers 등이 함께 깔리며 패키지 219개, 가상환경 2.2GB가 생성되었습니다. 별도 설치 스크립트는 없었고 pg0 바이너리는 36MB 휠 패키지에 포함되어 있었습니다.

서버 설정은 환경변수로 전달하며 Ollama 연결 시 공급자 이름, 기본 URL, 모델명을 지정합니다.

```
HOME=$PWD/home \
HINDSIGHT_API_HOST=127.0.0.1 HINDSIGHT_API_PORT=37903 \
HINDSIGHT_API_DATABASE_URL=pg0://hindsight:37904 \
HINDSIGHT_API_LLM_PROVIDER=ollama \
HINDSIGHT_API_LLM_BASE_URL=http://127.0.0.1:11434/v1 \
HINDSIGHT_API_LLM_MODEL=qwen3:8b \
venv/bin/hindsight-api
```

최초 기동 시 서버가 Hugging Face에서 임베딩 모델 `BAAI/bge-small-en-v1.5`와 재정렬 모델 `hindsight-ai/hs-rerank-1`을 내려받아 387MB 캐시를 만들고 `~/.pg0` 아래 PostgreSQL 18.7.0을 초기화합니다. 모델 다운로드를 포함한 첫 기동에는 44초가 걸렸습니다.

실행 전 두 가지 기본값을 조정했습니다. 먼저 기본 바인딩 주소가 `0.0.0.0`이라 `HINDSIGHT_API_HOST=127.0.0.1`로 제한했습니다. 다음으로 DB 주소를 생략하면 로그에는 `port=auto`로 찍히지만 실제로는 기본 포트인 5432를 점유하므로 기존 로컬 PostgreSQL과 충돌하지 않도록 `pg0://이름:포트` 형식으로 포트를 직접 지정했습니다.

*실행 결과*

```
hindsight_api.pg0 - Starting embedded PostgreSQL (name=hindsight, port=auto)...
hindsight_api.pg0 - PostgreSQL started: postgresql://hindsight:hindsight@127.0.0.1:5432/hindsight
```

### 대화 적재 시 추출 1회와 백그라운드 통합 1회 연속 호출

대화 5건은 각각 고유 `document_id`와 대화 발생 시각을 붙여 REST API로 입력했습니다.

```
POST /v1/default/banks/fe-team/memories
{"items": [{"content": "Mina: We hit stale data bugs twice last week …",
            "context": "team chat: state management decision change",
            "timestamp": "2026-10-19T14:30:00+09:00",
            "document_id": "conv-02-state-change"}], "async": false}
```

Ollama 요청 로그를 집계한 결과 retain 1회당 사실 추출 호출이 정확히 1회 발생했습니다. 시스템 프롬프트 길이가 7,605자라 서너 줄짜리 짧은 대화에도 입력 2,441~2,511토큰이 소모되었고 출력은 367~714토큰이었습니다.

*[그림] 대화 5건에서 총 25개 사실이 추출되었으며 한국어 대화 2건 중 1건은 영문으로 번역되어 저장되었습니다.*

상대 시점 해석과 핵심 정보 추출은 준수했습니다. 11월 10일 회고록의 어제 신고 접수 표현이 2026-11-09로 정확히 변환되었고 릴리스 일정과 담당자도 누락되지 않았습니다. 다만 소형 로컬 모델 환경에서 세 가지 한계가 확인되었습니다.

첫째로 프롬프트에 번역 금지 지시가 들어 있음에도 한국어 장애 회고 대화가 영문으로 바뀌어 저장되었습니다. 새 DB에 재실행해도 결과는 같았던 반면 다른 한국어 대화인 날짜 선택기 회의는 두 번 모두 한국어로 유지되어 입력 문맥에 따라 출력 언어가 흔들렸습니다. 문서에 안내된 `HINDSIGHT_API_LLM_OUTPUT_LANGUAGE` 고정 옵션은 별도로 시험하지 않았습니다.

둘째로 한영 인명 엔티티가 분리되었습니다. 추출된 엔티티 64개 중 Mina와 민아, Seojun과 서준, Jiho와 지호가 각각 별개 노드로 생성되었고 영문 번역 회고에서는 민아가 Minah로 표기되기도 해 인물 중심 그래프 탐색에 불리했습니다.

셋째로 기억 유형 분류가 빗나갔습니다. 에이전트가 화면 비교 도구를 직접 실행한 작업 내역 여섯 문장이 모두 experience 대신 world로 분류되었고 정작 experience에는 단순 응답 문구 두 건만 들어갔습니다.

retain 직후에는 백그라운드에서 사실들을 묶어 observation을 만드는 consolidation 작업이 돌며 추가로 LLM을 호출합니다. 대화 5건 처리에 5회 호출되어 입력 28,673토큰으로 추출 단계의 두 배 이상을 썼습니다. 생성된 observation 24개 중 21개는 단일 사실의 단순 복사본이었고 3개만 복수 사실을 종합했습니다. 초기 Zustand 결정에서 서준의 제안을 거쳐 TanStack Query로 합의한 흐름을 한 문단으로 엮어낸 점은 유용했으나, 이전 결정인 Zustand 사용 노드가 무효 처리되지 않고 49개 노드 전부가 `valid` 상태로 남았습니다.

### 4종 검색기별 순위와 재정렬 점수를 투명하게 반환하는 recall

recall 요청에 `trace: true` 옵션을 주면 각 검색기가 올린 후보 순위와 병합 후 점수, 최종 재정렬 점수가 응답에 모두 포함됩니다. 검색 결과의 원인을 추측할 필요 없이 단계별 기여도를 바로 확인할 수 있습니다.

*[그림] 민아가 반대하는 배포 요일을 질의했을 때의 trace 결과입니다. 재정렬 모델이 정답 후보 두 건에 1.00점을 부여하고 나머지 후보를 0.22점 이하로 낮췄습니다.*

recall 단계는 LLM을 호출하지 않고 로컬 임베딩과 재정렬 모델만 실행하므로 질의 7건 모두 0.17~0.22초 만에 응답했습니다.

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

단일 사실을 그대로 옮긴 observation 때문에 동일 문장이 world와 observation 두 번 중복 반환되는 경우가 있었으며, 문서상 이를 걸러내는 `prefer_observations` 옵션은 이번에 시험하지 않았습니다.

날짜 표현이 포함된 질의에서는 시간 검색기가 활성화되어 10월 19일 사실 9건을 후보로 올렸고 정답을 1위로 맞췄습니다. 다만 week of 구문은 주간 범위 대신 단일 일자로만 해석했고, `react-day-picker` 문자열 질의에서는 패키지명의 day를 날짜로 오인해 2026-01-06 조건을 붙이는 오작동도 확인되었습니다.

*[그림] 질의 7건의 검색기별 정답 순위 비교입니다. 상단은 기본 영어 설정, 하단은 다국어 임베딩 및 simple 사전 설정 결과입니다.*

개별 검색기 성능을 뜯어보면 기본 영어 임베딩은 한국어 질의에 취약해 엑셀 내보내기 중단 원인 질문에서 의미 검색 1위가 배포 요일 항목이었고 정답은 6위로 밀렸습니다. pg0 내장 전문 검색 역시 영어 사전을 써 한국어 질의에서 후보를 1~4건만 올렸습니다. 그럼에도 최종 상위권이 유지된 비결은 한국어를 포함한 8개 언어를 지원하는 재정렬 모델 `hs-rerank-1`이 한국어 질의와 영문 저장 사실을 0.97점으로 매칭했기 때문입니다.

기본 설정에서 그래프 검색기가 단독으로 추가한 후보는 0건이었습니다. 전체 사실이 23건뿐인 소규모 bank라 의미 검색이 이미 전체 항목을 후보로 올렸기 때문이며 대규모 기억의 그래프 기여도는 확인하지 못했습니다.

### 다국어 임베딩 교체 효과와 내장 BM25의 한국어 한계

공식 문서 안내에 따라 임베딩을 다국어 모델로, BM25 사전을 `simple`로 변경한 뒤 차원 불일치를 피하기 위해 새 DB에 동일 대화를 다시 적재했습니다.

```
HINDSIGHT_API_EMBEDDINGS_LOCAL_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
HINDSIGHT_API_TEXT_SEARCH_EXTENSION_NATIVE_LANGUAGE=simple
```

다국어 임베딩 적용 후 한국어 엑셀 질의의 의미 검색 정답 순위가 6위에서 2위로 올랐고 1위 후보도 관련 신고 사실로 개선되었습니다. 후보 추출 폭이 3~15건으로 좁혀지면서 그래프 검색기도 작동하기 시작해 날짜 질의에서 의미 검색이 놓친 정답을 그래프 검색기가 2위로 끌어올렸습니다.

반면 BM25는 `simple` 사전이 공백 기준으로만 어절을 나누기 때문에 민아가와 민아는을 서로 다른 단어로 취급하는 한계가 그대로 남았습니다. 문서 기준 한국어 형태소 검색을 갖추려면 pg0에 없는 pgroonga나 pg\_search 확장을 설치한 외부 PostgreSQL을 연결해야 합니다. 소규모 실험에서는 재정렬 모델이 격차를 메워 두 설정 모두 7개 질의 정답이 최종 3위 안에 들었으며 다국어 모델 추가로 캐시 용량은 387MB에서 865MB로 늘었습니다.

### 변경된 결정을 반영하지만 질의당 3만 토큰을 쓰는 reflect

reflect는 질문을 받으면 LLM이 검색 도구를 자율 호출해 관련 기억을 모은 뒤 최종 답변을 작성합니다. 두 가지 질문으로 검증했습니다.

*실행 결과*

```
=== R1: I just fetched the order list from the API. Should I put it in a Zustand store? Answer briefly and say why.
 status=200 27.0s, Ollama 호출 4회, usage={'input_tokens': 31892, 'output_tokens': 317, 'total_tokens': 32209, 'cached_tokens': 0, 'thoughts_tokens': 0}
No, you should not put the order list in a Zustand store. The team has decided to stop putting fetched data into Zustand stores, as mentioned in the observation that 'Assistant will stop putting fetched data into Zustand stores.' Additionally, there were issues with stale data bugs caused by manual cache invalidation in Zustand stores, which led to the decision to transition server state to TanStack Query and use Zustand only for UI state. Since the order list is likely server data, it should be managed through TanStack Query instead of a Zustand store.
  tool: search_observations {"tool": "search_observations", "query": "Should I put the order list in a Zustand store?", "max_tokens": 5000, "reason": "To determine if using a Zustand store is appropriate for storing the order li 140ms
  tool: recall {"tool": "recall", "query": "Should I put the order list in a Zustand store?", "max_tokens": 5000, "max_chunk_tokens": 1000, "reason": "To find raw facts that may answer whether the order list should  129ms
  based_on: {'memories': 9, 'mental_models': 0, 'directives': 0}
```

첫 번째 질문은 초기 Zustand 결정이 2주 뒤 TanStack Query로 바뀐 이력을 묻는 함정 질의였습니다. reflect는 최신 변경 결정과 도입 배경을 정확히 답변했고 한국어 질문에 한국어로 응답했으나, Web Worker 직렬화 담당자를 지호 대신 서준으로 잘못 적는 소형 모델 오류가 1건 섞였습니다.

가장 큰 부담은 토큰 비용입니다. 도구 정의와 검색 결과가 반복 주입되면서 질문 1건당 LLM 호출 4회, 입력 31,892토큰과 32,236토큰이 소모되었고 로컬 응답 시간은 각각 27초, 29초가 걸렸습니다.

*[그림] reflect 2회 실행 결과입니다. 최종 답변문과 함께 내부에서 호출한 검색 도구 및 참조 기억 건수가 함께 반환됩니다.*

### 반복 추론 비용을 줄이는 사전 생성 요약 mental model

매번 3만 토큰 이상 드는 reflect 비용을 줄이려면 자주 쓰는 질문을 mental model로 등록해 서버가 미리 작성해 둔 답변을 DB에서 즉시 조회하도록 설계되어 있습니다.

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

초기 생성에는 LLM 호출 5회와 입력 40,967토큰이 들었고 이후 조회 응답은 0.009초에 끝났습니다. 핵심 규칙은 대체로 반영되었으나 Web Worker 항목이 배포 절 아래 중복 배치되는 등 세부 구성 어긋남이 일부 있었습니다. 기억이 추가될 때 자동 갱신하도록 켜면 그때마다 동일한 재생성 토큰이 들며 이번 실험에서는 `trigger`의 `refresh_after_consolidation`을 false로 두어 자동 갱신은 일어나지 않았습니다.

### 전체 실험의 단계별 LLM 호출 및 토큰 집계

*[그림] 실험 전체 기간의 단계별 LLM 호출 수와 토큰 사용량입니다. 서버 내장 로그 집계치와 외부 프록시 측정치가 정확히 일치했습니다.*

대화 5건 적재, reflect 2회, mental model 1건 생성에 총 LLM 호출 23회, 입력 146,146토큰, 출력 11,249토큰이 소모되었습니다. 상용 유료 API를 연결할 때는 사전 비용 산정이 필수입니다. 같은 날 검증한 [mem0](2026-12-04-mem0.html)가 저장 당 호출 1회로 끝난 것과 달리 Hindsight는 백그라운드 통합에 1회, reflect 답변에 4회가 추가됩니다. 문서에서 안내하는 경량 보조 모델인 decision model 분리 구성은 이번에 시험하지 않았습니다.

소요 시간 해석 시에는 로컬 자원 경합을 감안해야 합니다. 병렬 작업과 함께 쓰던 Ollama 대기열 때문에 첫 retain에 313초가 걸렸으나 유휴 상태에서는 대화 5건 전체 적재가 2분 57초 만에 끝났고 단일 요청의 순수 모델 처리 시간은 약 3초였습니다.

### 기본 활성화된 36개 도구 구성의 무인증 MCP 엔드포인트

서버를 띄우면 bank별 MCP 엔드포인트가 자동으로 열립니다. 에이전트에 직접 연결하는 대신 도구 목록 응답만 조회해 확인했습니다.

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

노출되는 도구는 36개, 정의 텍스트만 68,069자에 달해 컨텍스트 부담이 크며 `delete_bank`와 `clear_memories` 같은 삭제 도구도 포함되어 있습니다. 공식 문서에 따라 `HINDSIGHT_API_MCP_ENABLED_TOOLS=recall,reflect`로 노출 도구를 줄이고 기본 무인증 상태를 막기 위해 `HINDSIGHT_API_MCP_AUTH_TOKEN`을 반드시 함께 설정해야 합니다.

### 외부 텔레메트리 부재와 클라우드 기본 연결 설치기 코드 점검

API 서버, embed 데몬, CLI, 에이전트 통합 코드 전반에서 posthog, sentry, segment, scarf 및 자동 버전 조회 로직을 검색한 결과 기본 활성화된 텔레메트리는 없었고 선택적 OpenTelemetry 연동만 존재했습니다. 실행 로그 기준 외부 통신도 모델 다운로드용 huggingface.co 연결뿐이었습니다.

다만 내부 DB의 `llm_requests` 테이블에 프롬프트와 응답 전문을 24시간 보관하고 `/llm-requests` API로 노출하는 디버깅 기능이 기본 켜져 있어 대화 원문이 한 벌 더 남는다는 점은 인지해야 합니다.

코딩 에이전트 설치기인 `npx @vectorize-io/hindsight-coding-agents install claude-code`는 직접 실행하지 않고 0.9.1 버전 소스 코드만 분석했습니다.

- 런타임 파일을 `~/.hindsight/coding-agents/`에 복사하고 `~/.claude/settings.json`에 SessionStart, UserPromptSubmit, Stop 훅 세 개를 추가하며 `claude mcp add --scope user` 등록과 스킬 폴더 두 개 생성을 수행합니다. Codex 대상 실행 시에는 `~/.codex/hooks.json`과 `config.toml`을 수정합니다.
- 연결 대상 서버의 기본값이 외부 호스팅인 `https://api.hindsight.ai` Hindsight Cloud이며 인증 토큰을 요구합니다. 로컬 단독 구동을 원하면 반드시 `--server daemon` 플래그를 지정해 127.0.0.1:9077 포트에 `uvx hindsight-embed@latest`를 띄워야 합니다.
- 데몬 모드에서는 LLM API 키 환경변수를 먼저 찾고 없을 경우 PATH의 `claude` CLI를 호출해 기존 Claude Code 로그인 계정으로 사실 추출을 수행합니다.
- 세션 종료마다 대화 전문을 `coding-agent::저장소이름` bank로 자동 전송하며 git 이력에서는 커밋 메시지만 보냅니다.
- 24시간 주기로 `npm view`를 호출해 새 버전이 있으면 자체적으로 `npx … update`를 실행하며 `HINDSIGHT_AUTO_UPDATE=false`로 끌 수 있습니다.
- 프로젝트 단위 격리 설치나 dry-run 옵션은 없으나 `.hindsight-backup` 백업 파일 생성과 `uninstall` 명령은 지원합니다.

## 투명한 검색 추적과 높은 LLM 호출 및 설치 용량의 장단점

### 장점

- recall의 trace 응답이 네 가지 검색기별 후보 순위와 재정렬 점수를 모두 공개해 검색 품질 디버깅이 명확합니다.
- recall 조회 자체는 LLM 호출 없이 0.2초 안팎에 끝나며 기본 다국어 재정렬 모델 덕분에 한국어 질의에서도 상위권 정확도가 유지되었습니다.
- `pip` 설치 한 번으로 임베디드 PostgreSQL까지 통합 관리되며 SIGTERM 종료 시 서버와 DB가 함께 깔끔하게 내려갑니다. 강제 종료 시 남은 프로세스만 `pg0 stop`으로 정리하면 됩니다.
- 내장 LLM 요청 로그와 토큰 집계, 프롬프트 미리 보기 API를 제공해 운영 비용을 투명하게 계산할 수 있습니다.
- 소스 코드 내 외부 텔레메트리 수집 코드가 없습니다.

### 한계

- 적재 후 통합과 reflect 답변 생성의 LLM 토큰 소모가 큽니다. 질의 1회에 입력 약 3만 2천 토큰이 들어 빈번한 호출에는 부담스럽습니다.
- 기본 임베딩이 영어 전용이고 내장 pg0에는 한국어 형태소 검색 확장이 없어 외부 PostgreSQL 없이는 정교한 한국어 BM25 검색이 어렵습니다.
- 로컬 qwen3:8b 환경에서 한국어 대화의 영문 번역 저장, 한영 인명 엔티티 분리, experience 분류 오류가 발생했으며 대형 상용 모델의 개선 여부는 미확인 상태입니다.
- 가상환경 2.2GB와 모델 캐시 최대 865MB가 필요해 개인 개발 환경에 가볍게 추가하기에는 무겁습니다.
- 서버 기본 바인딩이 `0.0.0.0`이고 REST 및 MCP 모두 기본 인증이 꺼져 있습니다.

> **주의: 기동 전 필수 보안 설정**
>
> 기본 상태에서 모든 네트워크 인터페이스에 무인증으로 열리며 MCP에는 bank 전체 삭제 도구까지 포함되어 있습니다. 반드시 `HINDSIGHT_API_HOST=127.0.0.1`로 제한하고 원격 연결 시 `HINDSIGHT_API_TENANT_API_KEY`와 `HINDSIGHT_API_MCP_AUTH_TOKEN`을 설정해야 합니다. 내장 PostgreSQL은 고정 계정 `hindsight:hindsight`를 쓰며 포트 미지정 시 5432를 점유합니다.

## 활용 시나리오

### 사용자별 기억을 분리 운영하는 챗봇 백엔드

아이디어 단계의 구성입니다. 사용자마다 개별 bank를 할당하고 일반 응답 전에는 LLM 비용이 들지 않는 recall로 관련 사실만 조회해 주입하며, 특정 사용자 정보를 종합 정리하는 드문 요청에만 reflect를 호출하면 비용을 아낄 수 있습니다.

### 세션 시작 시 즉시 읽는 팀 규칙 요약본 유지

직접 검증한 mental model 기능으로 팀 아키텍처 규칙 같은 상시 질문을 등록해 두면 에이전트가 세션 시작 때 0.009초 만에 읽을 수 있는 요약 문서를 얻습니다. 소형 모델 사용 시에는 초기 생성본을 사람이 한 차례 검수해야 합니다.

### 임베딩과 재정렬 조합을 비교하는 검색 실험대

직접 활용한 방식으로 trace 출력으로 임베딩 모델 변경 전후의 검색기별 순위 변화를 정량 비교할 수 있습니다. 자체 데이터셋에서 벡터, BM25, 재정렬의 실제 기여도를 측정하는 평가 도구로 유용합니다.

### 코딩 에이전트용 프로젝트 기억 연동

코드 분석 기준 아이디어이며 도입 전 주의가 필요합니다. 공식 설치기가 기본으로 외부 클라우드에 연결되어 세션 대화를 자동 업로드하므로 비공개 업무 코드에서는 `--server daemon`과 로컬 LLM 구성을 먼저 검증해야 합니다. 단순 세션 기록이 목적이라면 [claude-mem](2026-12-04-claude-mem.html)이나 [MemPalace](2026-12-04-mempalace.html)가 훨씬 가볍습니다.

## 독립 메모리 서버를 운영할 팀에 보안 설정 후 도입 권장

Hindsight는 경량 플러그인이 아니라 추출, 통합, 다중 검색, 추론 답변과 관측 도구를 모두 갖춘 종합 메모리 서버입니다. 개인 코딩 에이전트에 가볍게 붙이기에는 무겁지만 서비스 차원에서 사용자나 프로젝트 기억 서버를 운영할 팀에는 조건부로 권장합니다.

대형 상용 모델과 장시간 실행이 필요한 LongMemEval 벤치마크는 이번에 재현하지 않았으므로 본문의 추출 오류 사례는 로컬 8B 모델 연결 시 나타나는 특성으로 참고하기 바랍니다.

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
| 환경 | macOS Apple Silicon, Python 3.12 가상환경, uv, Ollama 0.32.5 및 qwen3:8b 5.2GB |
| 설치 및 첫 기동 | 패키지 219개 설치 23.9초, 모델 387MB 다운로드와 DB 마이그레이션을 포함한 첫 기동 44초 |
| 라이선스와 스타 | MIT, 스타 64,909개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/hindsight` (504MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/hindsight`: 가상환경 2.3GB, `.pg0` 225MB와 Hugging Face 캐시 865MB를 포함한 가짜 HOME 1.1GB |
| 사용 포트 | API 127.0.0.1:37903, 임베디드 PostgreSQL 127.0.0.1:37904. 포트 미지정 첫 기동 시 5432 점유 확인 후 즉시 종료 |
| 폴더 밖에 남은 파일 | `~/.ollama` 내 qwen3:8b 모델 5.2GB 외 없음 |
| 실행하지 않은 항목 | 소스만 검토한 코딩 에이전트 설치기, 배정 포트 제한으로 생략한 웹 UI control plane, decision model 분리, LongMemEval 재현, Hindsight Cloud |
| 계측 보조 설정 | 서버 프로세스에 `sitecustomize.py`를 적용해 127.0.0.1:11434 대상 요청 횟수와 소요 시간만 기록했으며 서버 동작은 변경하지 않음 |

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
