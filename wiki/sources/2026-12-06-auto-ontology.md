---
name: 2026-12-06-auto-ontology
description: "원문 글: NVIDIA/auto-ontology, DB에서 온톨로지를 뽑고 검증 SQL로 답하다. NVIDIA의 오픈소스 auto-ontology(v1.4.0, commit 5d5a7cb0, Apache-2.0)를 소스 끝까지 해부하고, Apple M4 Pro에서 5-서비스 전체 스택(Postgres 17+pgvector·FastAPI 백엔드·인제스천·Next.js 16 웹 UI·FastMCP 서버)을 직접 띄워 PostgreSQL·SQLite 3개 DB로 시맨틱 컴파일, 결정적 SQL 가드레일, Apache Ossie YAML 내보내기까지 실증했어요."
metadata:
  type: "article"
  title: "NVIDIA/auto-ontology, DB에서 온톨로지를 뽑고 검증 SQL로 답하다"
  date: "2026-12-06"
  repo: "NVIDIA/auto-ontology"
  tags: ["지식 그래프", "MCP", "RAG", "에이전트 스킬", "Text-to-SQL"]
  reading_minutes: 18
  byline: "github.com/NVIDIA/auto-ontology 읽는 데 18분 v1.4.0 (commit 5d5a7cb0 · 2026-12-06)"
  human_page: "../../site/2026-12-06-auto-ontology.html"
---

# NVIDIA/auto-ontology, DB에서 온톨로지를 뽑고 검증 SQL로 답하다

NVIDIA의 오픈소스 auto-ontology(v1.4.0, commit 5d5a7cb0, Apache-2.0)를 소스 끝까지 해부하고, Apple M4 Pro에서 5-서비스 전체 스택(Postgres 17+pgvector·FastAPI 백엔드·인제스천·Next.js 16 웹 UI·FastMCP 서버)을 직접 띄워 PostgreSQL·SQLite 3개 DB로 시맨틱 컴파일, 결정적 SQL 가드레일, Apache Ossie YAML 내보내기까지 실증했어요.

## 요약

NVIDIA의 오픈소스 `NVIDIA/auto-ontology`(v1.4.0, commit 5d5a7cb0, Apache-2.0, ★ 19,423)를 소스 끝까지 해부하고, Apple M4 Pro에서 5-서비스 전체 스택(Postgres 17+pgvector·FastAPI·인제스천·Next.js 16·FastMCP)을 띄워 PostgreSQL·SQLite 3개 DB의 시맨틱 컴파일, 결정적 SQL 가드레일, Apache Ossie YAML 내보내기까지 검증했어요. 문서에서 OWL/RDF를 뽑는 도구가 아니라 정형 DB Text-to-SQL 거버넌스에 특화된 플랫폼이에요.

**판정: 목적에 따라 나눠 써요** 문서화가 끊긴 멀티 DW(11종 DB)에서 온톨로지 초안을 뽑고, 전문가가 웹 UI에서 인증한 뒤 OAuth 기반 읽기 전용 MCP와 검증된 Text-to-SQL로 에이전트를 붙일 때 강력해요. 반대로 PDF·위키 RAG, 대화 메모리, 소규모 단일 DB에는 `LightRAG`·`Graphiti`나 직접 SQL이 훨씬 가벼워요.

### NVIDIA/auto-ontology가 DB를 검증된 에이전트 답변으로 바꾸는 4단계

1. **1. 카탈로그 수집 & 1,000행 SQL 프로파일링**: 11종 커넥터로 스키마·PK/FK·쿼리 이력을 읽고, SQL 샘플링으로 `distinct_ratio`·열거값·날짜 포맷을 먼저 뽑아요.
2. **2. 2-패스 시맨틱 컴파일 & SQL 실증**: LLM이 Term·FK 후보를 제안하면, 접두사 `Term Family` 분리와 `SELECT DISTINCT`+`JOIN LIMIT 1` 실증, 브리지 `RERANK`로 오탐을 걸러요.
3. **3. 사람 인증 & Apache Ossie YAML 교환**: 웹 UI(`/terms`)에서 이름·설명·SQL 지표를 개별 인증하고, 재컴파일 시 편집을 보존하며 Apache Ossie YAML로 입출력해요.
4. **4. 사전 거절 & ReAct 가드레일 질의**: MCP `check_answerable`로 미지원 질문을 미리 걸러내고, ReAct 루프가 `retrieve` → `sqlglot` `run_sql` → Fan-out 검증 `submit`으로 답해요.

### 문서 OWL 추출기가 아닌 5-서비스 정형 DB 시맨틱 플랫폼

`NVIDIA/auto-ontology`(v1.4.0, ★ 19,423)는 PDF에서 OWL/RDF 트리플을 뽑는 학술 도구가 아니에요. PostgreSQL·Snowflake·Databricks·BigQuery·DuckDB·SQLite 등 11종 정형 DB의 스키마와 샘플값에서 비즈니스 용어(Term), 컬럼 매핑, 조인 관계, 검증된 SQL 지표를 뽑아 Text-to-SQL 에이전트에 공급해요.

별도 그래프 DB 없이 PostgreSQL 17 + pgvector 하나에 카탈로그(`catalog_*`), 온톨로지(`term`, `column__semantic_fk`, `sql_attribute`), 2048차원 벡터를 모두 담아요. Next.js 16(`:3000`)이 `rewrites()` 없이 모든 `/api/*`에서 Better Auth 세션과 RBAC를 검사해 `x-auto-ontology-user-id`로 백엔드(`:3001`)에 넘기며, 인제스천(`:3002`)은 자체 인증이 없어 사설망 격리가 필수예요.

*[그림] 로컬 Auto Ontology /chat 실화면이에요. pagila PostgreSQL 6개 테이블 조인 SQL을 실행해 카테고리 매출 8건과 CSV를 돌려줘요 (직접 실행).*

*[그림] 5-서비스 구조와 Next.js 게이트웨이 중심 인증 신뢰 경계 다이어그램이에요. :3001과 무인증 :3002는 외부 노출 금지예요 (직접 제작).*

FastMCP(`:3003`)는 121개 공개 연산 중 읽기 전용 9개 도구만 화이트리스트로 노출하며, 사용자 OAuth 권한을 그대로 상속해요.

### 결정적 SQL 검증과 LLM 추론을 분리한 2단계 파이프라인

시맨틱 컴파일은 LLM에게 모든 판단을 맡기지 않아요. 테이블별 패스(`visit_enter.py`)가 SQL 1,000행 샘플링으로 고유키 비율과 날짜 포맷을 먼저 기록하고, 교차 테이블 패스(`compile.py`)는 `OLD_`/`NEW_` 복제 스키마를 `Term Family`(Jaccard 유사도)로 분리해요. 추론 외래키는 `SELECT DISTINCT` 포함도와 실제 `JOIN ... LIMIT 1` 행 반환을 통과해야만 저장돼요.

질의 단계에서는 ReAct 에이전트가 스키마 없이 시작해 최대 24회 도구 호출 안에서 `retrieve` → `run_sql` → `submit`을 돌아요. `run_sql.py`가 `sqlglot[c]` AST로 DML·CTE 우회·`pg_*` 함수를 차단하고, 컬럼 오타엔 `difflib`로 실제 이름을 제안하며, 미조회 테이블 환각도 `Not in view`로 막아요.

*[그림] 결정적 SQL/규칙과 LLM/Embed/Rerank 호출을 색으로 구분한 2단계(생성 · ReAct 질의) 파이프라인이에요 (직접 제작).*

*[그림] 웹 UI /data 카탈로그 실화면이에요. PostgreSQL(pagila)과 SQLite(chinook, fieldbook\_shop) 3개 DB가 통합돼 있어요 (직접 실행).*

`RERANK` 모델은 순수 FK 브리지 테이블의 소유 Term을 고를 때만 호출되고, 실제 질의 응답에는 쓰이지 않아요.

### Apple M4 Pro 5-서비스 라이브 실증 — 컴파일, Ossie YAML, 가드레일 7종

Apple M4 Pro(24 GB)에서 의존성은 Backend `.venv` 650 MB(5.29초), MCP `.venv` 57 MB(0.44초), Frontend `node_modules` 1.0 GB(10초)로 총 1.7 GB였어요. `ruff` 0오류, Backend `pytest` 3,408통과(Kumo 미설치 등 23실패·Postgres 미연결 VDB 5에러·961스킵, 220.9초), MCP `pytest` 88/88통과(1.89초), Frontend `vitest` 25/25통과(122ms)를 확인했어요.

격리 `pgvector:pg17`과 로컬 OpenAI 호환 2048차원 Mock 모델(`:18080`)로 5-서비스를 띄워 새 SQLite DB `fieldbook_shop`을 실시간 컴파일(0.8초)했어요. `YYYY-MM-DD` 포맷 탐지, 기존 `Customer`와의 이름 충돌 자동 분리, `RERANK` 기반 브리지 소유 Term `'Order'`(점수 3.9362) 배정, 3개 DB 통합 Apache Ossie YAML 80,209 bytes(2,229줄) 내보내기까지 그대로 동작했어요.

*[그림] fieldbook\_shop.sqlite 실시간 컴파일 로그(0.8초)와 Apache Ossie YAML(0.3.0.dev0, 80.2 KB) 내보내기 실출력이에요 (직접 실행).*

*[그림] sqlglot 가드레일 7종, check\_answerable(1.0 vs 0.0), FastMCP OAuth 401, SQLite chinook 실실행 캡처예요 (직접 실행).*

- 3,408 통과: Backend pytest (MCP 88 · Frontend 25 통과)
- 1.7 GB: 로컬 개발 의존성 (.venv 650M + node 1.0G + mcp 57M)
- 0.8 초: `fieldbook_shop` 4테이블 컴파일 + Rerank (Mock)
- 80.2 KB: Apache Ossie YAML 내보내기 (2,229줄 · 3개 DB)

유료 NVIDIA NIM 키 없이 로컬 Mock 모델로 검증했기 때문에, 실제 Nemotron-3.5 모델의 BIRD/BEAVER 정확도는 측정하지 않았어요.

### 직접 밟은 설정 함정 3가지와 유사 도구 5종 선택 기준

라이브 기동 중 숨은 함정 셋을 확인했어요. ① `llm_invoke.py:228`은 모델 이름이 `openai/`·`azure/`·`aws/`로 시작할 때만 `ChatOpenAI`를 쓰고 나머지는 `ChatNVIDIA`로 보내요. ② `pgvector` 스키마가 2048차원에 고정돼 128차원 임베딩에서 즉시 `DataError`가 났어요. ③ Better Auth Origin 검증 때문에 `APP_URL`의 `localhost`와 `127.0.0.1`이 섞이면 로그인이 막혀요.

PDF·문서 RAG는 `LightRAG`/`GraphRAG`, 시간축 대화 메모리는 `Graphiti`/`Cognee`, 학술 OWL/RDF는 `OntoGPT`, 코드화된 지표는 `dbt Semantic Layer`/`Cube`가 맞아요. Auto Ontology는 문서화 안 된 멀티 DW에 AI 초안 + 사람 인증 + OAuth MCP를 한 번에 얹을 때 제값을 해요.

*[그림] 웹 UI /terms의 Customer 용어 상세(Partially Certified, 동의어, 관련 용어) 실화면이에요 (직접 실행).*

*[그림] M4 Pro 실측 스펙과 LightRAG·Graphiti·OntoGPT·dbt Semantic Layer 5종 비교 매트릭스예요 (직접 제작).*

`Settings → Import / Export`에서 `Apache Ossie`를 고르면 온톨로지·매핑 3개 파일 `.zip` 내보내기까지 지원해요.

### Apple M4 Pro 5-서비스 전체 스택 직접 실행·검증 요약

**좋았던 점**

- 결정적 검증 중심 설계: 추론 FK는 `JOIN LIMIT 1`로 실증하고, 질의 SQL은 `sqlglot` AST(CTE DELETE·`pg_read_file` 차단), `difflib` 오타 제안, 미조회 테이블 차단, Fan-out 검사로 방어해요.
- 사람 인증과 Apache Ossie 교환: 용어·설명별 개별 인증, 재컴파일 시 편집 보존, 80.2 KB Apache Ossie YAML 입출력과 충돌 롤백(HTTP 409)을 확인했어요.
- 보안 경계가 명확한 읽기 전용 MCP: 121개 연산 중 9개만 화이트리스트로 노출하고 사용자 OAuth 권한을 상속하며 무인증 요청을 401로 막아요.
- 다중 방언 통합 실행: 같은 배포에서 PostgreSQL(`pagila`)과 SQLite(`chinook`, `fieldbook_shop`)을 함께 카탈로그화하고 실시간 SQL 질의·CSV 추출을 처리해요.

**아쉬웠던 점**

- 무거운 5-서비스 인프라와 1.7 GB 의존성: Postgres 17+pgvector, Next.js, FastAPI, 인제스천, FastMCP를 모두 굴려야 해서 소규모 DB엔 과해요.
- 비-NVIDIA 모델 교체 시 숨은 제약: `openai/` 접두사 분기, 2048차원 pgvector 고정, NIM `/reranking` 규격 때문에 커스텀 모델 연동 시 코드 확인이 필요해요.
- 비정형 문서 미지원 & WebGL 그래프 의존: 정형 DB Text-to-SQL 전용이며 `/exploration`은 Sigma.js WebGL 캔버스라 헤드리스 환경에 제약이 있어요.
- 실제 클라우드 LLM 정확도 미측정: 유료 `nvapi-` 키 대신 로컬 Mock 모델 서버로 인프라·파이프라인·가드레일을 실증했어요.

### 어디에 써먹을 수 있을까

- **문서화가 끊긴 멀티-DW에 안전한 Text-to-SQL 에이전트를 붙일 때** [해 봤어요]: PostgreSQL(`pagila`)과 SQLite(`chinook`, `fieldbook_shop`) 3개 DB 통합, 0.8초 컴파일, 7종 SQL 가드레일과 `check_answerable` 사전 거절을 직접 검증했어요.
- **Cursor·Claude Desktop에 사내 RBAC 그대로 읽기 전용 데이터 조회를 열 때** [해 봤어요]: FastMCP(`:3003`) 9개 도구, OAuth 메타데이터 광고, 무인증 401 차단, 88개 MCP 단위 테스트 통과를 직접 확인했어요.
- **도메인 전문가가 AI 초안을 인증하고 Apache Ossie YAML로 모델을 관리할 때** [해 봤어요]: 웹 UI `/terms` 인증 화면과 `POST /api/model/export`의 80.2 KB Apache Ossie `0.3.0.dev0` YAML 내보내기를 직접 확인했어요.
- **PDF·위키 RAG, 대화 메모리, 소규모 단일 DB 리포트가 필요할 때** [일부만 해 봤어요]: 정형 DB 전용이고 5-서비스 무게가 커서 `LightRAG`·`Graphiti`나 직접 SQL이 훨씬 합리적이에요.

### 설치 전에 알아 둘 것

- [높음] 인제스천(`:3002`)은 자체 인증이 없고 백엔드(`:3001`)는 `x-auto-ontology-user-id`를 그대로 신뢰해요. `docker-compose.yml`은 내부 포트를 호스트에 모두 게시하므로 운영에서는 반드시 `:3000`·`:3003`만 노출하고 내부 포트를 사설망에 격리해야 해요.
- [중간] 기본 OFF인 `KUMO_PREDICTION_ENABLED=true`를 켜면 예측 시 검색된 테이블의 실제 행(최대 20개 테이블)을 외부 KumoRFM으로 업로드해요. 데이터 반출 심의 없이 켜면 안 돼요.
- [낮음] OpenAI 호환 모델은 이름에 `openai/`·`azure/`·`aws/` 접두사가 없으면 `ChatNVIDIA`로 가고, pgvector는 2048차원에 고정돼 있어요. Better Auth `APP_URL`의 `localhost`/`127.0.0.1` 표기도 반드시 일치시켜야 해요.

### 바로 시작하려면

Docker Compose v2, `uv`, NVIDIA API 키(`nvapi-...`) 또는 OpenAI 호환 엔드포인트(`openai/` 접두사 + 2048차원 임베딩 호환)가 필요해요.

```
git clone https://github.com/NVIDIA/auto-ontology.git && cd auto-ontology
cp .env.example .env   # DEFAULT_MODELS_API_KEY(nvapi-...), AUTH_SECRET, POSTGRES_PASSWORD 설정
docker compose up -d --build
# 읽기 전용 FastMCP 서버 실행:
AUTO_ONTOLOGY_API_URL=http://localhost:3000 \
  uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp
```

## 세 줄 요약

- **무엇인가:** PDF에서 OWL/RDF를 뽑는 학술 도구가 아니라, 11종 정형 DB의 스키마·샘플값·쿼리 이력에서 비즈니스 용어·조인·SQL 지표를 자동 초안 생성(Auto)하고 사람이 인증해 Text-to-SQL·MCP·Apache Ossie YAML로 서빙하는 **엔터프라이즈 시맨틱 레이어 플랫폼**이에요.
- **직접 돌려 보니:** Apple M4 Pro에서 Backend 3,408통과 · MCP 88통과 · Frontend 25통과를 확인했고, 5-서비스 전체 스택을 띄워 `pagila`(PostgreSQL)·`chinook`(SQLite)·`fieldbook_shop`(SQLite) 3개 DB의 라이브 시맨틱 컴파일(0.8초), `sqlglot` DML/오타/미조회 테이블 차단, 80.2 KB Apache Ossie YAML 내보내기, 채팅 SQL 실실행까지 검증했어요. 단 유료 NVIDIA NIM 키 대신 로컬 OpenAI 호환 Mock 모델 서버를 붙여 클라우드 LLM 정확도는 재지 않았어요.
- **누구에게 맞나:** 테이블 수십~수백 개와 모호한 비즈니스 지표가 얽힌 데이터 웨어하우스에 코딩·분석 에이전트를 안전하게 붙이고 싶은 팀에 맞아요. 문서 중심 RAG나 소규모 단일 DB에는 인프라 무게(Postgres+5서비스+1.7 GB 의존성)가 과해요.

데이터 분석 에이전트를 실무 DB에 붙여 본 개발자라면 금방 같은 벽에 부딪혀요. LLM이 문법적으로 멀쩡한 SQL을 순식간에 짜 주는데, 정작 숫자가 틀려요. 어떤 팀은 환불을 뺀 금액을 *매출*이라 부르고, 어떤 테이블은 옛 스키마(`OLD_ORDERS`)와 새 스키마(`NEW_ORDERS`)가 나란히 살아 있고, 외래키 제약 조건이 빠진 채 조인해야 할 컬럼이 수두룩하거든요.

이 문제를 정면으로 푸는 개념이 **온톨로지(Ontology)**예요. 사람이 쓰는 비즈니스 개념(매출, 활성 고객, 주문)을 물리 테이블·컬럼·조인 경로·검증된 SQL 계산식과 묶어 둔 공유 지도죠. 문제는 이 지도를 엔지니어가 백지에서 손으로 짜려면 몇 달이 걸린다는 점이에요. `NVIDIA/auto-ontology`(v1.4.0, ★ 19,423, Apache-2.0)는 바로 그 **첫 초안 작성(Auto)**을 자동화하고, 도메인 전문가가 웹 UI에서 검토·인증(Certify)한 뒤, 어떤 에이전트든 MCP·REST API·Apache Ossie YAML로 꺼내 쓰게 만드는 풀스택 오픈소스예요.

*[그림] Apple M4 Pro 로컬에 띄운 Auto Ontology Next.js 웹 UI(/chat) 실화면이에요. ReAct 에이전트가 pagila PostgreSQL 6개 테이블을 조인하는 SQL을 검증·실행해 Action($209.53, 47건) 등 8개 카테고리 매출 표와 CSV 다운로드를 돌려줘요 (직접 실행).*

## 이름만 보고 오해하기 쉬운 정체 — 문서 추출기가 아닌 정형 DB 시맨틱 플랫폼

이름에 "Auto Ontology"가 들어가다 보니, 처음엔 PDF나 논문에서 OWL/RDF 트리플을 뽑아 주는 도구를 떠올리기 쉬워요. 실제 코드베이스(`auto_ontology/` 528개 Python 파일, `frontend/` 472개 TS/TSX 파일, `mcp/` 15개 Python 파일)를 열어 보면 성격이 완전히 달라요. 현재 1차 타깃은 **정형 데이터베이스 위의 Text-to-SQL 추론 레이어**예요. 공식 README도 BIRD-Interact와 BEAVER 벤치마크 1위를 전면에 내세우며, 비정형 데이터 확장은 향후 과제로 적고 있어요.

Auto Ontology가 관리하는 온톨로지는 거창한 철학 그래프가 아니라 데이터 분석가가 매일 묻는 **여섯 가지 질문**을 테이블과 관계로 못 박은 구조예요.

| 비즈니스 질문 | 온톨로지 요소 | Auto Ontology 내부 구현 (`auto_ontology/dal/schema.py`) |
| --- | --- | --- |
| 무슨 뜻인가? | Concept (Term) | `term` 테이블 — 고객·주문 같은 비즈니스 용어, 설명, 동의어, 생성 상태(`generated`/`fallback`) |
| 어디에 있나? | Mapping | `column_attribute` · `column__has_attribute` — 용어를 물리 테이블·컬럼·샘플값과 연결 |
| 어떻게 연결되나? | Relationship | `column__semantic_fk` — 선언된 FK뿐 아니라 값 포함도+실제 JOIN으로 검증한 추론 FK와 기본 조인 경로 |
| 어떻게 계산하나? | Metric | `sql_attribute` — 마진·고객 생애가치(CLV)·브리지 조인 등 검토된 SQL 표현식 재사용 |
| 출처가 어디인가? | Lineage | 모든 Term·Attribute가 원본 `catalog_table`·`catalog_column`과 연결되고 모든 답변이 실행 SQL을 반환 |
| 믿고 써도 되나? | Certification | `name_certified` · `description_certified` — 전문가가 UI/REST로 검토 완료 배지 부여 |

재미있는 점은 저장소로 별도 그래프 DB(Neo4j 등)를 두지 않고 **PostgreSQL 17 + pgvector 하나**로 카탈로그·온톨로지·벡터 인덱스·사용자 인증을 전부 해결한다는 거예요. `auto_ontology/dal/schema.py`는 ORM 없이 SQLAlchemy Core로 작성돼 있고, 물리 카탈로그는 `catalog_` 접두사(`catalog_database`, `catalog_table`, `catalog_column`), 관계 테이블은 이중 언더스코어 `__`(`table__term`, `column__semantic_fk`)로 구분해 계층 삭제를 `ON DELETE CASCADE` 한 방으로 끝내요.

## 아키텍처와 인증 신뢰 경계 — 5개 서비스가 맞물리는 방식

`docker-compose.yml`과 `docs/architecture.md`, 그리고 실제 라우터 코드를 대조해 보니 Auto Ontology는 다섯 개의 서비스가 명확한 경계를 두고 돌아가요.

*[그림] 소스 코드와 docs/architecture.md를 기준으로 정리한 5-서비스 아키텍처와 인증 신뢰 경계예요. 백엔드(:3001)와 인제스천(:3002)은 반드시 사설망에 격리해야 해요 (직접 제작).*

- **Next.js 16 게이트웨이(`:3000`):** 웹 UI(React 19, Sigma.js 3.0 WebGL 그래프, `@nvidia/foundations-react-core`)이면서 동시에 Better Auth 1.7.4 기반 인증·SSO·OAuth 2.0 인가 서버·RBAC 게이트웨이예요. `frontend/next.config.ts`를 보면 `rewrites()`를 일부러 없애고 모든 `/api/*` 경로에 `withPermission` 라우트 핸들러를 세워 권한을 검사한 뒤 `x-auto-ontology-user-id` 헤더로 백엔드에 넘겨요. Prisma 7이 `frontend` 스키마를 따로 소유해요.
- **Backend FastAPI(`:3001`):** Text-to-SQL ReAct 에이전트, `check_answerable`, 카탈로그·용어집·Apache Ossie 입출력 API(59개 백엔드 경로)를 담당해요. Alembic이 `public` 스키마를 소유하며, 앞단 Next.js가 넘긴 `x-auto-ontology-user-id` 헤더를 그대로 신뢰해요.
- **Ingestion Service(`:3002`):** 24시간 주기로 카탈로그를 수집하고 시맨틱 컴파일을 돌리는 별도 FastAPI 프로세스예요. **자체 인증이 전혀 없어서** 외부에 포트가 열리면 누구나 수집·초기화(`reset`)·컴파일을 호출할 수 있어요.
- **FastMCP 서버(`:3003`):** 별도 패키지(`mcp/`)로 분리된 읽기 전용 MCP 서버예요. OpenAPI 명세(`docs/openapi/auto-ontology-api.json`)에는 82개 경로·121개 연산이 정의돼 있지만, `mcp/auto_ontology_mcp/tools.py`가 에이전트 도구 선택 성능 저하를 막으려고 딱 **9개 읽기 전용 도구**만 화이트리스트로 노출해요. 자체 자격 증명이나 DB 비밀번호를 일절 쥐지 않고, 호출마다 OAuth UserInfo 엔드포인트로 사용자 토큰을 검증해 `:3000` 공개 API를 그 사용자의 권한 그대로 대리 호출해요.
- **11종 소스 커넥터 & 4-역할 모델:** PostgreSQL, MySQL, Snowflake, Databricks, BigQuery, ClickHouse, Trino, DuckDB, SQLite, HeavyDB, Apache Kyuubi를 지원해요. 모델은 `REASONING`, `NON_REASONING`, `EMBED`, `RERANK` 네 역할로 나뉘며 기본값은 NVIDIA NIM(`nemotron-3.5-lightning-30b-a3b`, `nemotron-3.5-embed-1b`, `nemotron-3.5-rerank-8b`)이에요.

## 핵심 파이프라인 해부 — LLM의 추론과 결정적 SQL의 분업

Auto Ontology가 단순 프롬프트 기반 Text-to-SQL 도구와 가장 크게 갈라지는 지점은 **"LLM이 제안하되, DB와 파서가 사실 여부를 확정한다"**는 설계 철학이에요. 생성(Generate)과 응답(Answer) 두 단계 모두 이 원칙이 촘촘히 박혀 있어요.

*[그림] 결정적 SQL/규칙(회색)과 LLM/Embed/Rerank 호출(녹색), 하이브리드 검증(파란색), ReAct 루프(보라색)를 구분해 정리한 2단계 파이프라인이에요 (직접 제작).*

### 1단계: 카탈로그 수집과 2-패스 시맨틱 컴파일

카탈로그 수집(`run_ingest`)은 테이블·컬럼·PK/FK·뷰·쿼리 이력을 SQL로 긁어오고, 선택적으로 규칙+LLM 기반 PII 탐지를 돌린 뒤 `pgvector`에 임베딩해요. 그다음 관리자가 **Settings → Configuration**에서 *Semantic Compilation*을 켜면 두 패스로 온톨로지가 만들어져요.

- **테이블별 패스(`visit_enter.py`, 3개 테이블 병렬):** 먼저 LLM을 부르기 전에 SQL로 최대 1,000행을 샘플링해 `distinct_ratio`(≥0.95면 고유키 후보), 저카디널리티 열거값, 날짜 문자열 포맷(`date_format.py`)을 뽑아요. 그 프로파일링 결과를 근거로 `REASONING` LLM(동시 호출 상한 `SEMANTIC_LLM_MAX_INFLIGHT=6`)이 외래키 후보·정션(브리지) 테이블 여부·컬럼 설명·비즈니스 용어(Term)와 동의어를 제안해요.
- **교차 테이블 패스(`compile.py`):** 여기서 엔터프라이즈 DB의 지저분한 현실을 다루는 장치들이 줄줄이 나와요.
  - **Term Families(`term_families.py`):** 마이그레이션 도중 남은 `OLD_ROOMS`·`NEW_ROOMS` 같은 접두사 복제 스키마를 컬럼 Jaccard 유사도(기본 0.8, 미러 간선 시 0.5)로 묶어 서로 다른 세대의 테이블을 잘못 조인하지 않게 막아요.
  - **Semantic FK 실증(`semantic_fk.py`):** 선언된 FK가 없더라도 벡터 검색+LLM이 후보 키를 고른 뒤, 두 컬럼의 `SELECT DISTINCT` 값 포함도를 대조하고 **실제로 `JOIN ... LIMIT 1`이 행을 반환할 때만** 추론 FK를 저장해요. 1~16 같은 짧은 정수 ID가 우연히 겹쳐 잘못 연결되는 함정까지 이름·설명 기반 의미 판별로 한 번 더 걸러요.
  - **브리지 테이블 + Rerank(`bridge_tables.py`):** 순수 외래키로만 구성된 다대다(M:N) 연결 테이블은 별도 Term을 만들지 않고 조인 SQL Attribute를 생성한 뒤, `RERANK` 모델로 어느 쪽 Term이 그 지표를 소유할지 정해요. (참고로 `RERANK`는 오직 이 단계에서만 쓰이고 질의 응답 시에는 호출되지 않아요.)
- **편집 보존과 재컴파일:** 재컴파일 시 이미 Term이 있는 테이블은 건너뛰기 때문에 사람이 UI에서 고친 설명과 인증 상태가 날아가지 않아요. 다만 모델이 Term 생성에 실패하면 `generation_status='fallback'` 자리표시자를 넣기 때문에, 실패한 테이블을 다시 생성하려면 수동 수정하거나 시맨틱 레이어를 리셋해야 해요.

### 2단계: ReAct Text-to-SQL 루프와 3중 결정적 가드레일

질문이 들어오면 `ReactSQLAgent`(`retrieval/text_to_sql/react/loop.py`)는 **초기 스키마를 프롬프트에 통째로 욱여넣지 않고** 빈손으로 시작해요. 대신 `REASONING` 모델이 최대 24회 도구 호출(그중 `run_sql` 최대 10회) 예산 안에서 스스로 `retrieve` → `run_sql` → `submit`을 선택해요.

- **`retrieve`:** pgvector 의미 검색과 부분 문자열 검색을 합쳐 Term·컬럼·샘플값·검증된 SQL 지표·`find_join_path` 조인 경로를 돌려줘요.
- **`run_sql` 3중 차단(`run_sql.py`):** 쿼리를 DB에 날리기 전에 `sqlglot[c]`(mypyc 컴파일)로 AST를 파싱해 ① `INSERT`/`UPDATE`/`DELETE`/`DROP` 등 쓰기 구문(CTE 내부 숨김 포함)과 `pg_*`·`dblink`·`lo_*` 위험 함수를 막고(`pg_typeof`·`pg_column_size`·`pg_size_pretty` 3개만 예외 허용), ② 존재하지 않는 테이블·컬럼을 카탈로그와 대조해 `difflib`로 가장 비슷한 실제 이름을 제안하며, ③ **`retrieve`가 보여 준 적 없는 테이블을 모델이 기억으로 지어내는 환각까지** `Not in view`로 차단해요.
- **`submit` 최종 품질 검사:** 기본 켜짐인 두 검사가 돋보여요. `fanout` 검사는 프로파일링에서 값이 반복된 컬럼에 집계 쿼리가 1:N/M:N 조인을 걸어 합계가 부풀려지는 오류를 잡고, `empty_result` 검사는 결과가 0행일 때 `WHERE` 조건을 최대 4개까지 단독 실행해 실제 저장된 값을 모델에게 되돌려줘 재시도하게 해요.

## 직접 돌려 봤어요 — Apple M4 Pro에서 5-서비스 전체 스택 실증

문서만 읽으면 놓치는 제약이 늘 있어요. Apple M4 Pro(24GB RAM, macOS, Python 3.12 via `uv 0.11.26`, Node `v24.16.0`, Docker `29.5.3`) 환경에서 저장소 바깥 임시 폴더(`/tmp/auto-ontology-run`)에 클론해 의존성 설치, 3개 테스트 스위트 실행, 5-서비스 전체 스택 기동, 3개 데이터베이스(PostgreSQL 1개 + SQLite 2개) 라이브 검증까지 차례로 돌려 봤어요.

> **주의: 실행 조건을 솔직히 밝힙니다**
>
> 유료 NVIDIA NIM API 키(`nvapi-...`)를 쓰지 않았기 때문에, 로컬에 OpenAI 호환 + NVIDIA Rerank 규격을 따르는 Mock 모델 서버(`127.0.0.1:18080`, 2048차원 결정적 의미 해시 임베딩 + ReAct 도구 호출 + 구조화 출력)를 직접 띄워 연결했어요. 따라서 아래 기록은 **실제 Postgres 17+pgvector·Alembic·Prisma·Better Auth·Next.js 16·FastAPI·FastMCP·SQLite/Postgres SQL 실행·sqlglot 가드레일·Apache Ossie 변환기**의 실측이지만, 실제 Nemotron-3.5-lightning 모델의 BIRD/BEAVER 자연어 정확도나 응답 지연은 측정하지 않았어요.

### 1. 의존성 설치와 3개 테스트 스위트 실측

저장소 자체는 `54 MB`로 가볍지만, 백엔드·MCP·프론트엔드 세 프로젝트의 런타임 의존성을 모두 내려받으면 약 **1.7 GB**가 필요해요. 특히 백엔드 `pyproject.toml`에 11개 DB 커넥터(Snowflake, Databricks PyArrow, BigQuery, Trino, DuckDB, PyHeavyDB 등)와 `vendor/wheels/`의 Kumo 엔진 휠이 함께 묶여 있어 `.venv`만 650 MB예요.

```
cd /tmp/auto-ontology-run
uv sync --frozen                                  # 5.29초, .venv 650 MB
(cd mcp && uv sync --frozen)                      # 0.44초, mcp/.venv 57 MB
(cd frontend && npx -y pnpm@10.34.3 install --frozen-lockfile)  # 10초, node_modules 1.0 GB

uv run ruff check auto_ontology/                  # All checks passed!
uv run pytest auto_ontology dev_tools -q          # 3,408 passed (220.87초)
(cd mcp && uv run pytest -q)                      # 88 passed (1.89초)
(cd frontend && npx -y pnpm@10.34.3 exec vitest run)  # 25 passed (122ms)
```

*실행 결과*

```
# Backend ruff & pytest (기본 venv, Postgres 미연결·[kumo] 미설치 상태)
All checks passed!
23 failed, 3408 passed, 961 skipped, 9 warnings, 5 errors in 220.87s (0:03:40)
  └ 실패 내역: kumo/test_wiring.py 18건(선택 extra [kumo] 미설치), model_interchange 4건, react_catalog 1건
  └ 에러 5건: vdb/test_records.py 5건(로컬 Postgres 미연결 상태)

# MCP server pytest (mcp/)
88 passed in 1.89s

# Frontend Vitest (frontend/)
Test Files 5 passed (5) | Tests 25 passed (25) | Duration 122ms
```

### 2. 코드에서 바로 걸린 실무 함정 3가지

격리된 `pgvector/pgvector:pg17` 컨테이너(`:54399`)에 Alembic 마이그레이션 19개(`public` 스키마, 리비전 `93ba8e1ed7a0`)와 Prisma 스키마(`frontend` 스키마, 71ms)를 밀어 넣고 5개 서비스를 연결하면서, README만 봐서는 알기 어려운 실무 함정 세 가지를 직접 밟았어요.

1. **비-NVIDIA 모델 이름 접두사 분기(`llm_invoke.py:228`):** `_build_client()`는 모델 이름이 `openai/`, `azure/`, `aws/`로 시작할 때만 `ChatOpenAI`를 만들고, 나머지는 전부 `ChatNVIDIA`로 보냅니다. 로컬 vLLM이나 사내 OpenAI 호환 프록시에 커스텀 모델 이름을 물릴 때 이 접두사를 모르면 예상치 못한 클라이언트 경로를 타게 돼요.
2. **pgvector 2048차원 고정 스키마:** 처음 Mock 임베딩을 128차원으로 띄웠더니 인제스천 서비스가 즉시 `asyncpg.exceptions.DataError: expected 2048 dimensions, not 128`을 뿜으며 실패했어요. 기본 임베딩 모델(`nemotron-3.5-embed-1b`)의 2048차원에 스키마가 맞춰져 있어서, OpenAI 1536차원이나 로컬 768·1024차원 임베딩 모델로 교체할 때는 벡터 차원 일치 여부를 반드시 먼저 확인해야 해요.
3. **Better Auth Origin 엄격 검증:** `.env`에 `APP_URL=http://localhost:3300`을 적어 두고 브라우저에서 `http://127.0.0.1:3300/login`으로 로그인을 시도했더니 리다이렉트가 막혔어요. `localhost`와 `127.0.0.1`을 다른 출처로 취급하기 때문에, 웹 UI와 MCP 서버의 `AUTO_ONTOLOGY_MCP_PUBLIC_URL` 호스트 표기를 반드시 똑같이 맞춰야 해요.

### 3. 다중 DB 수집·실시간 시맨틱 컴파일·Apache Ossie YAML 내보내기

저장소 안에 들어 있는 공식 멀티-방언 픽스처 두 개—PostgreSQL용 DVD 대여 DB `pagila`(2개 스키마, 뷰·파티션 포함)와 SQLite용 음원 스토어 DB `chinook`(자기참조 FK `Employee.ReportsTo` 포함)—을 `seed_graph_fixture.py`로 올린 뒤(2 DB · 37 테이블 · 209 컬럼), pgvector 2048차원 인덱싱까지 마쳤어요(`pagila` 171+13행 1.24초, `chinook` 75+13행 0.60초).

여기에 그치지 않고 **새 SQLite DB(`fieldbook_shop.sqlite`)**를 직접 만들어(`customers`, `orders`, `tags`, 순수 FK 브리지 테이블 `order_tags`) `run_semantic_compilation("fieldbook_shop")`을 처음부터 끝까지 실제로 돌렸어요.

*[그림] 실제 Next.js 웹 UI의 /data 화면이에요. PostgreSQL(pagila)과 SQLite(chinook, fieldbook\_shop) 세 데이터베이스가 한 카탈로그에 통합돼 있고, fieldbook\_shop.main.orders의 5개 컬럼과 인증 대기 상태가 보여요 (직접 실행).*

*[그림] fieldbook\_shop.sqlite 4개 테이블의 실시간 시맨틱 컴파일 로그(0.8초)와 POST /api/model/export로 뽑은 Apache Ossie YAML(version: 0.3.0.dev0, 80,209 bytes) 실출력이에요 (직접 실행).*

로그에서 관찰한 흥미로운 디테일이 네 가지예요.

- **결정적 SQL 프로파일링:** LLM 호출 전 단계에서 `customers.signup_date`와 `orders.order_date`의 포맷을 정확히 `YYYY-MM-DD`로 추론했고, `orders.status`의 `distinct_ratio=0.5`와 열거 샘플(`["completed", "shipped", "cancelled"]`)을 자동 저장했어요.
- **이름 충돌 자동 해소:** `pagila`에 이미 `Customer`라는 Term이 있었기 때문에, 새 DB의 `customers` 테이블은 기존 용어를 덮어쓰지 않고 `Customer (fieldbook_shop.main.customers)`로 자동 분리됐어요.
- **브리지 테이블 + Rerank 소유권 결정:** 순수 FK 테이블 `order_tags`를 브리지 후보로 인식해 별도 Term을 만들지 않고, `POST /v1/reranking`을 호출해 `Order`(점수 `3.9362`)를 소유 Term으로 선정한 뒤 `Order Tags Link` SQL Attribute를 자동 부착했어요.
- **Apache Ossie YAML 교환성:** `POST /api/model/export`(`format=ossie`)는 3개 DB 모델을 2,229줄(80.2 KB)짜리 표준 Ossie `0.3.0.dev0` YAML로 내보냈어요. 표준 `datasets`·`fields`·`ANSI_SQL` 표현식 옆에 Auto Ontology 고유 메타데이터(`sql_attribute` 등)는 `nonportable_extensions`(`vendor_name: NVIDIA_AUTO_ONTOLOGY`) 블록에 깔끔히 격리돼 있어요.

*[그림] 웹 UI /terms의 Customer 용어 상세 화면이에요. 이름·설명별 개별 인증 배지(Partially Certified), 동의어(renter, patron), 매핑 엔티티(customer), 관련 용어(Payment, Rental), SQL 지표 생성 버튼이 한 화면에 정리돼요 (직접 실행).*

*[그림] /settings/management(Configuration) 화면이에요. 카탈로그 프로파일링·샘플값·날짜 포맷 탐지는 기본 ON이지만, Semantic Compilation과 PII Detection은 기본 OFF라 관리자가 명시적으로 켜야 동작해요 (직접 실행).*

### 4. SQL 가드레일 7종, `check_answerable`, 다중 방언 질의 & FastMCP OAuth 실증

온톨로지보다 실무에서 더 절실한 건 "에이전트가 DB를 망가뜨리거나 없는 컬럼을 지어내지 않는가"예요. `run_sql.py`의 `check_query()`와 `run_sql()`을 라이브 `pagila` 카탈로그에 7개 시나리오로 직접 찔러 보고, `check_answerable`과 SQLite `chinook` 실시간 ReAct SSE, FastMCP(`:3303`) OAuth 차단까지 한꺼번에 확인했어요.

*[그림] run\_sql.py 7종 보안·환각 차단 테스트, check\_answerable 응답 가능성 판정(1.0 vs 0.0), FastMCP :3303 무인증 401 차단, SQLite chinook 라이브 ReAct 실행 기록이에요 (직접 실행).*

- **쓰기 우회 & 위험 함수 차단:** 일반 `DELETE`는 물론 `WITH d AS (DELETE FROM public.film RETURNING *) SELECT * FROM d`처럼 CTE 안에 숨긴 DML과 `pg_read_file('/etc/passwd')`까지 DB에 닿기 전 AST 단계에서 모두 막았어요. 반면 허용 목록의 `pg_typeof(title)`은 정상 실행(`text`)됐어요.
- **오타 교정 & 미조회 테이블 차단:** `SELECT film_title FROM public.film`은 `Unknown column: film_title (did you mean: film_id, title?)`로 친절히 되돌려 주고, `retrieve`로 불러온 적 없는 `public.actor`를 참조하면 `Not in view: public.actor. Retrieve it before using it.`으로 환각을 차단해요.
- **사전 거절(`check_answerable`):** 실제 `pagila`에 있는 매출 질문은 `coverage: 1.0`(`Payment.payment amount` 매칭)을 돌려줬지만, DB에 광고비 테이블이 없는 "return on ad spend" 질문은 pgvector 거리 임계값(0.75) 밖으로 밀려나 `coverage: 0.0`을 반환했어요. 비싼 24턴 ReAct 루프를 돌기 전에 에이전트가 사용자에게 되물을 근거를 주는 셈이에요.
- **다중 방언 동시 질의 & FastMCP OAuth:** 같은 배포에서 PostgreSQL `pagila`(카테고리 매출 1위 Action $209.53)와 SQLite `chinook`(장르 매출 1위 Rock $826.65 / 835건)을 모두 정상 실행했고, `:3303/mcp`는 OAuth 메타데이터를 광고하며 토큰 없는 요청을 `401 Unauthorized`로 즉시 막았어요.

*[그림] /settings/import-export 화면이에요. Apache Ossie를 고르면 Include Ontology and Mapping 토글이 나타나 용어·온톨로지·매핑 3개 파일을 묶은 .zip으로 내보낼 수 있어요 (직접 실행).*

## 유사 도구와 비교 — 언제 Auto Ontology를 고를까?

"온톨로지"나 "지식 그래프"라는 키워드로 묶이는 오픈소스들이 많지만, 실제로 풀어내는 문제는 완전히 달라요. Fieldbook에서 이미 직접 돌려 본 [LightRAG](2026-12-04-lightrag.html)·[Graphiti](2026-12-04-graphiti.html)·[Cognee](2026-12-04-cognee.html)와 학술 추출기 OntoGPT, 그리고 전통 시맨틱 레이어(dbt Semantic Layer·Cube)와 나란히 놓고 보면 선택 기준이 선명해져요.

*[그림] Apple M4 Pro에서 직접 잰 테스트·실행 스펙과 유사 도구 5종의 입력 데이터·산출물·결정적 검증·표준·에이전트 연동 비교표예요 (직접 제작).*

- **PDF·위키·사내 문서에서 지식 그래프 RAG를 만들 때 → `LightRAG` / `GraphRAG`:** Auto Ontology는 아직 비정형 문서를 다루지 않아요. 텍스트 청크와 엔티티·커뮤니티 요약을 뽑으려면 LightRAG나 GraphRAG가 맞아요.
- **에이전트 대화·메모의 시간축 사실 변화를 추적할 때 → `Graphiti` / `Cognee`:** "언제부터 언제까지 유효한 사실인가(`valid_at`/`invalid_at`)"를 다루는 장기 메모리는 Graphiti 영역이에요.
- **바이오·학술 논문에서 OWL/RDF/LinkML 온톨로지를 추출할 때 → `OntoGPT`:** 표준 웹 시맨틱(OWL/RDF/OBO) 스키마 인스턴스화가 목표라면 OntoGPT가 훨씬 직접적이에요.
- **이미 dbt 모델과 지표 YAML이 완벽히 관리되는 팀 → `dbt Semantic Layer` / `Cube`:** 테이블이 깔끔하고 지표 정의가 Git PR로 이미 코드화돼 있다면 LLM 초안 생성이 굳이 필요 없어요.
- **문서화 안 된 레거시·멀티 DW에서 빠르게 시맨틱 초안을 뽑아 검증된 SQL 에이전트를 붙일 때 → `NVIDIA/auto-ontology`:** 11종 DB 커넥터, SQL 실증 기반 추론 FK, `sqlglot`+Fan-out 가드레일, 인증 워크플로, OAuth FastMCP, Apache Ossie YAML 호환을 한 세트로 제공해요.

## 써 보니

### 좋았던 점

- **"LLM은 초안, 검증은 결정적 SQL"이라는 단단한 경계:** 외래키 추론을 실제 `JOIN ... LIMIT 1`으로 확인하고, 질의 시 `sqlglot` AST·카탈로그·미조회 테이블·Fan-out·Empty-result 검사로 환각과 파괴적 쿼리를 막는 설계가 매우 성숙해요.
- **사람의 인증과 표준 교환(Apache Ossie)을 1급으로 둠:** 자동 생성만 던져 두고 끝나지 않고, 용어·설명별 개별 인증(`Partially Certified`), 재컴파일 시 수동 편집 보존, Apache Ossie YAML 입출력과 충돌 시 트랜잭션 전체 롤백(HTTP 409)까지 실무 운영을 염두에 두고 짰어요.
- **보안 감각이 뚜렷한 MCP 설계:** 121개 공개 연산 중 읽기 전용 9개만 엄선해 도구 오염을 막았고, MCP 서버 자체에 마스터 토큰을 넣지 못하게 막아 사용자별 RBAC를 그대로 상속하게 했어요.
- **코드·테스트 완성도:** 백엔드 3,408개 통과, MCP 88개 통과, 프론트엔드 25개 통과, `ruff` 경고 0건, OpenAPI 드리프트 CI 검증, 그리고 에이전트용 공식 스킬 3종(`nvidia-ontology-setup`·`management`·`query`)까지 잘 갖춰져 있어요.

### 아쉬웠던 점

- **인프라와 의존성 무게가 상당함:** Postgres 17+pgvector, Next.js, FastAPI 백엔드, 별도 인제스천 서비스, FastMCP까지 5개 프로세스를 굴려야 하고, 로컬 개발 환경만 1.7 GB(`.venv` 650 MB + `node_modules` 1.0 GB + `mcp/.venv` 57 MB)를 써요. 가벼운 단일 CLI/라이브러리로 쓱 붙이기엔 부담이 커요.
- **비-NVIDIA 모델 교체 시 숨은 걸림돌:** `llm_invoke.py`의 `openai/`·`azure/`·`aws/` 접두사 분기, 2048차원 pgvector 스키마 고정, NIM 전용 `/reranking` 포맷 등 기본 NVIDIA NIM 밖으로 나올 때 코드를 들여다봐야 풀리는 지점이 있어요.
- **비정형 문서 미지원 & 그래프 뷰어 WebGL 의존:** 아직 정형 DB 전용이고, `/exploration` 온톨로지 그래프는 Sigma.js WebGL 캔버스를 써서 헤드리스·저사양 WebGL 환경에서는 렌더링 제약이 생겨요.

> **주의: 배포 전에 꼭 확인할 보안·운영 주의점 3가지**
>
> ① **사설망 격리 필수:** `docker-compose.yml` 기본 설정은 백엔드(`:3001`)·인제스천(`:3002`)·pgAdmin(`:5050`)·Postgres(`:5432`)를 호스트에 모두 게시해요. 그런데 인제스천 서비스(`:3002`)는 **인증이 아예 없고** 백엔드(`:3001`)는 `x-auto-ontology-user-id` 헤더를 무조건 믿으므로, 운영에서는 반드시 `:3000`과 `:3003`만 노출하고 내부 포트를 사설망에 가둬야 해요.  
> ② **KumoRFM 예측 기능 데이터 외부 전송:** 기본은 꺼져 있지만 `KUMO_PREDICTION_ENABLED=true`를 켜면 검색된 테이블의 실제 데이터 행(최대 `KUMO_MAX_TABLES=20`개 테이블)을 외부 KumoRFM 서비스로 업로드해요. 사내 데이터 반출 심의 없이 켜면 안 돼요.  
> ③ **초기 컴파일 시 DB 부하 & 4종 모델 비용:** 시맨틱 컴파일은 소스 DB에 테이블당 1,000행 샘플링과 추론 FK 검증용 `SELECT DISTINCT`·`JOIN LIMIT 1` 쿼리를 날려요. 과금형 DW(BigQuery·Snowflake)에서는 `SEMANTIC_FK_VALIDATION_ENABLED=false`나 스키마 스코핑을 먼저 검토하세요.

## 어디에 써먹을 수 있을까

### 문서화가 끊긴 멀티-DW에 사내 분석 에이전트 붙이기 (일부 실증)

PostgreSQL과 SQLite 두 방언의 3개 DB를 한 카탈로그로 엮어 시맨틱 컴파일·조인 SQL 실행·`check_answerable` 사전 거절까지 직접 확인했어요. Snowflake·BigQuery·Postgres가 섞여 있고 외래키조차 안 걸린 레거시 웨어하우스에 초기 용어집을 뽑고, Cursor나 사내 챗봇에서 FastMCP(`:3003`)로 읽기 전용 분석을 붙이는 용도에 가장 잘 맞아요.

### 도메인 전문가의 지표 거버넌스와 Apache Ossie 모델 이식 (직접 실증)

`/terms`에서 용어·동의어·SQL 지표 인증 흐름과 `POST /api/model/export`의 Apache Ossie YAML(80.2 KB) 내보내기를 직접 확인했어요. 특정 벤더에 묶이지 않고 표준 Ossie YAML을 Git에 버전 관리하면서, 재컴파일 시에도 전문가가 다듬은 정의를 유지하는 거버넌스 허브로 쓸 수 있어요.

### 단발성 SQL 프로토타이핑이나 문서 검색 (비추천)

테이블 3~5개짜리 단일 DB에 고정 리포트만 뽑는다면 5-서비스 스택을 올릴 이유가 없어요. 또 사내 Notion·PDF·코드베이스 문서 검색이라면 [LightRAG](2026-12-04-lightrag.html)나 [QMD](2026-12-01-qmd.html) 쪽이 훨씬 가볍고 정확해요.

## 마치며

`NVIDIA/auto-ontology`는 "LLM에게 스키마를 던져 주면 알아서 SQL을 짜 줄 것"이라는 낙관을 버리고, **프로파일링 → LLM 초안 → SQL 조인 실증 → 사람 인증 → AST·카탈로그·Fan-out 가드레일 → OAuth MCP**로 이어지는 현실적인 엔터프라이즈 엔지니어링을 코드로 보여 주는 프로젝트예요. 인프라 무게는 분명하지만, 분석 에이전트의 신뢰성을 "운"이 아니라 "구조"로 끌어올려야 하는 팀이라면 `auto_ontology/semantic/semantic_fk.py`와 `retrieval/text_to_sql/react/run_sql.py`만 읽어 봐도 큰 수확을 얻을 거예요.

NVIDIA API 키(`nvapi-...`)로 바로 시험해 보려면 공식 Docker Compose 빠른 시작이 가장 빠르고, 에이전트에 MCP만 붙이려면 `uvx` 한 줄로 띄울 수 있어요.

```
# 1) Docker Compose 전체 스택 (NVIDIA API 키 필요)
git clone https://github.com/NVIDIA/auto-ontology.git && cd auto-ontology
cp .env.example .env   # DEFAULT_MODELS_API_KEY, AUTH_SECRET, POSTGRES_PASSWORD 등 설정
docker compose up -d --build

# 2) 이미 떠 있는 인스턴스에 읽기 전용 FastMCP 서버 붙이기
AUTO_ONTOLOGY_API_URL=http://localhost:3000 \
  uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 27.2.0 arm64), Apple M4 Pro, 24 GB RAM, `uv 0.11.26` (Python 3.12), Node `v24.16.0`, pnpm `10.34.3`, Docker `29.5.3` (`pgvector/pgvector:pg17`) |
| 버전 · 라이선스 · 스타 | `v1.4.0` (commit `5d5a7cb0`) · `Apache-2.0` · ★ 19,423 · 포크 1,770 · 오픈 이슈 306 (2026-12-06 기준) |
| 의존성 설치 · 디스크 | 저장소 `54 MB` · Backend `uv sync --frozen` 5.29초(`.venv` 650 MB) · MCP `uv sync --frozen` 0.44초(`mcp/.venv` 57 MB) · Frontend `pnpm install --frozen-lockfile` 10초(`node_modules` 1.0 GB) |
| 테스트 실측 | `ruff check auto_ontology/` 0오류 · Backend `pytest` 3,408통과 / 961스킵 / 23실패(Kumo 미설치 18 등) / 5에러(Postgres 미연결 VDB 5) in 220.87초 · MCP `pytest` 88/88통과(1.89초) · Frontend `vitest` 25/25통과(122ms) |
| 라이브 검증 범위 | 격리 `pgvector:pg17`(`:54399`) + Alembic 19마이그레이션 + Prisma push(71ms) + 5서비스 기동(`:3300/:3301/:3302/:3303` + 로컬 Mock 모델 서버 `:18080` 2048차원) · `pagila`(PG)·`chinook`(SQLite)·`fieldbook_shop`(SQLite) 3개 DB 컴파일(0.8초)·Ossie Export(80,209 bytes, 2,229줄)·`run_sql` 7종 가드레일·`check_answerable`(1.0 vs 0.0)·ReAct SSE 실실행·Playwright UI 실캡처 5장 |
| 검증하지 않은 범위 | 유료 NVIDIA NIM(`nemotron-3.5-lightning-30b-a3b`) 클라우드 모델의 BIRD-Interact/BEAVER 실제 정확도 및 레이턴시, KumoRFM 예측 질의, HashiCorp Vault 연동, Helm Kubernetes 배포 |
| 클론 위치 · 잔여물 | `/tmp/auto-ontology-run` (임시 컨테이너 `ao-fieldbook-pg`와 로컬 프로세스는 검증 후 모두 종료·삭제) |

```
# 주요 검증 명령 요약
git clone https://github.com/NVIDIA/auto-ontology.git /tmp/auto-ontology-run
uv sync --frozen && (cd mcp && uv sync --frozen)
(cd frontend && npx -y pnpm@10.34.3 install --frozen-lockfile)
uv run ruff check auto_ontology/ && uv run pytest auto_ontology dev_tools -q
(cd mcp && uv run pytest -q) && (cd frontend && npx -y pnpm@10.34.3 exec vitest run)
docker run -d --name ao-fieldbook-pg -p 127.0.0.1:54399:5432 pgvector/pgvector:pg17
uv run --no-sync alembic upgrade head && (cd frontend && sh prisma/migrate.sh)
uv run --no-sync python -m dev_tools.fixtures.build_sqlite_fixtures
uv run --no-sync python -m dev_tools.fixtures.seed_local_postgres
uv run --no-sync python -m dev_tools.fixtures.seed_graph_fixture --reset
# 로컬 Mock 모델(:18080) + Backend(:3301) + Ingestion(:3302) + Next.js(:3300) + FastMCP(:3303) 기동 후
# fieldbook_shop.sqlite 시맨틱 컴파일, POST /api/model/export, run_sql 가드레일 7종, ReAct SSE 및 Playwright 캡처 수행
```
