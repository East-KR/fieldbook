---
name: 2026-12-06-auto-ontology
description: "원문 글: NVIDIA/auto-ontology, 정형 DB에서 온톨로지를 추출해 검증된 SQL로 응답. 정형 DB에서 비즈니스 용어, 조인 관계, 지표를 자동 추출해 Text-to-SQL의 근거로 사용하는 NVIDIA의 오픈소스 시맨틱 레이어 플랫폼입니다."
metadata:
  type: "article"
  title: "NVIDIA/auto-ontology, 정형 DB에서 온톨로지를 추출해 검증된 SQL로 응답"
  date: "2026-12-06"
  repo: "NVIDIA/auto-ontology"
  tags: ["지식 그래프", "MCP", "RAG", "에이전트 스킬", "Text-to-SQL"]
  reading_minutes: 18
  byline: "github.com/NVIDIA/auto-ontology 읽는 데 18분 v1.4.0 (commit 5d5a7cb0, 2026-12-06)"
  human_page: "../../site/2026-12-06-auto-ontology.html"
---

# NVIDIA/auto-ontology, 정형 DB에서 온톨로지를 추출해 검증된 SQL로 응답

정형 DB에서 비즈니스 용어, 조인 관계, 지표를 자동 추출해 Text-to-SQL의 근거로 사용하는 NVIDIA의 오픈소스 시맨틱 레이어 플랫폼입니다.

## 요약

auto-ontology는 정형 DB의 스키마, 샘플값, 쿼리 이력으로 온톨로지 초안을 만들고 사람이 인증하면 Text-to-SQL, MCP, Apache Ossie YAML로 서빙합니다. 비정형 문서에서 OWL/RDF를 뽑는 도구는 아닙니다.

**판정: 목적에 따라 나눠 써야 합니다** 문서화가 끊긴 멀티 데이터 웨어하우스(11종 DB)에서 온톨로지 초안을 뽑고, 도메인 전문가가 웹 UI에서 인증한 뒤 OAuth 기반 읽기 전용 MCP와 검증된 Text-to-SQL로 에이전트를 붙일 때 적합합니다. 반대로 PDF나 위키 RAG, 대화 메모리, 소규모 단일 DB에는 `LightRAG`나 `Graphiti` 또는 직접 SQL이 훨씬 가볍습니다.

### 정형 DB를 검증된 에이전트 답변으로 바꾸는 4단계

1. **1. 카탈로그 수집과 1,000행 SQL 프로파일링**: 11종 커넥터로 스키마, PK/FK, 쿼리 이력을 읽고 SQL 샘플링으로 `distinct_ratio`, 열거값, 날짜 포맷을 먼저 추출합니다.
2. **2. 2-패스 시맨틱 컴파일과 SQL 실증**: LLM이 Term과 FK 후보를 제안하면 접두사 `Term Family` 분리, `SELECT DISTINCT`와 `JOIN LIMIT 1` 실증, 브리지 `RERANK`로 오탐을 거릅니다.
3. **3. 전문가 인증과 Apache Ossie YAML 교환**: 웹 UI `/terms`에서 이름, 설명, SQL 지표를 개별 인증하고 재컴파일 시 편집을 보존하며 Apache Ossie YAML로 입출력합니다.
4. **4. 사전 거절과 ReAct 가드레일 질의**: MCP `check_answerable`로 미지원 질문을 먼저 걸러 내고 ReAct 루프가 `retrieve` → `sqlglot` `run_sql` → Fan-out 검증 `submit` 순으로 답합니다.

### 문서 OWL 추출기가 아닌 5개 서비스 정형 DB 시맨틱 플랫폼

`NVIDIA/auto-ontology`(v1.4.0, 스타 19,423개)는 PDF에서 OWL/RDF 트리플을 뽑는 학술 도구가 아닙니다. PostgreSQL, Snowflake, Databricks, BigQuery, DuckDB, SQLite 등 11종 정형 DB의 스키마와 샘플값에서 비즈니스 용어(Term), 컬럼 매핑, 조인 관계, 검증된 SQL 지표를 추출해 Text-to-SQL 에이전트에 공급합니다.

별도 그래프 DB 없이 PostgreSQL 17과 pgvector 하나에 카탈로그(`catalog_*`), 온톨로지(`term`, `column__semantic_fk`, `sql_attribute`), 2048차원 벡터를 모두 저장합니다. Next.js 16(`:3000`)이 `rewrites()` 없이 모든 `/api/*`에서 Better Auth 세션과 RBAC를 검사해 `x-auto-ontology-user-id`로 백엔드(`:3001`)에 넘기며, 인제스천(`:3002`)은 자체 인증이 없어 사설망 격리가 필수입니다.

*[그림] 로컬 Auto Ontology /chat 실행 화면입니다. pagila PostgreSQL 6개 테이블 조인 SQL을 실행해 카테고리 매출 8건과 CSV를 반환합니다.*

*[그림] 5개 서비스 구조와 Next.js 게이트웨이 중심 인증 신뢰 경계 다이어그램입니다. :3001과 무인증 :3002는 외부에 노출하면 안 됩니다.*

FastMCP(`:3003`)는 121개 공개 연산 중 읽기 전용 9개 도구만 화이트리스트로 노출하며 사용자 OAuth 권한을 그대로 상속합니다.

### 결정적 SQL 검증과 LLM 추론을 분리한 2단계 파이프라인

시맨틱 컴파일은 LLM에 모든 판단을 맡기지 않습니다. 테이블별 패스(`visit_enter.py`)가 SQL 1,000행 샘플링으로 고유키 비율과 날짜 포맷을 먼저 기록하고, 교차 테이블 패스(`compile.py`)는 `OLD_`와 `NEW_` 복제 스키마를 `Term Family`(Jaccard 유사도)로 분리합니다. 추론 외래키는 `SELECT DISTINCT` 포함도와 실제 `JOIN ... LIMIT 1` 행 반환을 통과해야만 저장됩니다.

질의 단계에서는 ReAct 에이전트가 초기 스키마 없이 시작해 최대 24회 도구 호출 안에서 `retrieve` → `run_sql` → `submit`을 실행합니다. `run_sql.py`가 `sqlglot[c]` AST로 DML, CTE 우회, `pg_*` 위험 함수를 차단하고 컬럼 오타에는 `difflib`로 실제 이름을 제안하며 미조회 테이블 환각도 `Not in view`로 막습니다.

*[그림] 결정적 SQL 및 규칙과 LLM, Embed, Rerank 호출을 구분해 정리한 생성 및 ReAct 질의 2단계 파이프라인입니다.*

*[그림] 웹 UI /data 카탈로그 실행 화면입니다. PostgreSQL(pagila)과 SQLite(chinook, fieldbook\_shop) 3개 DB가 통합돼 있습니다.*

`RERANK` 모델은 순수 FK 브리지 테이블의 소유 Term을 정할 때만 호출되며 실제 질의 응답에는 쓰이지 않습니다.

### Apple M4 Pro 5개 서비스 구동으로 확인한 0.8초 컴파일과 가드레일 7종

Apple M4 Pro(24 GB)에서 의존성 크기는 Backend `.venv` 650 MB가 5.29초, MCP `.venv` 57 MB가 0.44초, Frontend `node_modules` 1.0 GB가 10초로 총 1.7 GB였습니다. `ruff` 0오류, Backend `pytest` 3,408통과 및 Kumo 미설치 등 23실패와 Postgres 미연결 VDB 5에러, 961스킵이 220.9초에 끝났고, MCP `pytest` 88/88통과 1.89초, Frontend `vitest` 25/25통과 122ms를 확인했습니다.

격리된 `pgvector:pg17`과 로컬 OpenAI 호환 2048차원 Mock 모델(`:18080`)로 5개 서비스를 띄워 새 SQLite DB `fieldbook_shop`을 0.8초 만에 컴파일했습니다. `YYYY-MM-DD` 포맷 탐지, 기존 `Customer`와의 이름 충돌 자동 분리, `RERANK` 기반 점수 3.9362인 브리지 소유 Term `Order` 배정, 3개 DB 통합 Apache Ossie YAML 80,209바이트(2,229줄) 내보내기까지 확인했습니다.

*[그림] fieldbook\_shop.sqlite 실시간 0.8초 컴파일 로그와 Apache Ossie YAML(0.3.0.dev0, 80.2 KB) 내보내기 출력입니다.*

*[그림] sqlglot 가드레일 7종, check\_answerable 1.0 대 0.0 판정, FastMCP OAuth 401 차단, SQLite chinook 실행 캡처입니다.*

- 3,408 통과: Backend pytest, MCP 88 및 Frontend 25 통과
- 1.7 GB: 로컬 개발 의존성, venv 650M, node 1.0G, mcp 57M
- 0.8 초: fieldbook\_shop 4테이블 컴파일 및 Rerank, Mock 기준
- 80.2 KB: Apache Ossie YAML 내보내기, 2,229줄, 3개 DB

유료 NVIDIA NIM 키 없이 로컬 Mock 모델로 검증해 실제 Nemotron-3.5 모델의 BIRD 및 BEAVER 정확도는 측정하지 않았습니다.

### 구동 중 확인한 설정 제약 3가지와 유사 도구 5종 선택 기준

라이브 구동 중 세 가지 설정 제약을 확인했습니다. 1) `llm_invoke.py:228`은 모델 이름이 `openai/`, `azure/`, `aws/`로 시작할 때만 `ChatOpenAI`를 쓰고 나머지는 `ChatNVIDIA`로 보냅니다. 2) `pgvector` 스키마가 2048차원에 고정돼 128차원 임베딩 입력 시 즉시 `DataError`가 발생합니다. 3) Better Auth Origin 검증 때문에 `APP_URL`의 `localhost`와 `127.0.0.1` 표기가 다르면 로그인이 차단됩니다.

PDF와 문서 RAG는 `LightRAG`나 `GraphRAG`, 시간축 대화 메모리는 `Graphiti`나 `Cognee`, 학술 OWL/RDF 추출은 `OntoGPT`, 이미 코드화된 지표 관리는 `dbt Semantic Layer`나 `Cube`가 맞습니다. Auto Ontology는 문서화가 안 된 멀티 DW에 AI 초안 생성, 전문가 인증, OAuth MCP를 한 번에 구성할 때 적합합니다.

*[그림] 웹 UI /terms의 Customer 용어 상세(Partially Certified, 동의어, 관련 용어) 실행 화면입니다.*

*[그림] M4 Pro 실측 스펙과 LightRAG, Graphiti, OntoGPT, dbt Semantic Layer 등 5종 비교 매트릭스입니다.*

`Settings → Import / Export`에서 `Apache Ossie`를 선택하면 용어, 온톨로지, 매핑 3개 파일을 묶은 `.zip` 내보내기도 지원합니다.

### Apple M4 Pro 5개 서비스 전체 스택 실행 및 검증 요약

**좋았던 점**

- 추론 FK는 `JOIN LIMIT 1`로 실증하고 질의 SQL은 `sqlglot` AST(CTE DELETE 및 `pg_read_file` 차단), `difflib` 오타 제안, 미조회 테이블 차단, Fan-out 검사로 방어합니다.
- 용어와 설명별 개별 인증, 재컴파일 시 수동 편집 보존, 80.2 KB Apache Ossie YAML 입출력과 충돌 시 롤백(HTTP 409)을 지원합니다.
- 121개 연산 중 읽기 전용 9개만 화이트리스트로 노출하는 MCP 서버가 사용자 OAuth 권한을 상속하며 무인증 요청을 401로 차단합니다.
- 같은 배포에서 PostgreSQL(`pagila`)과 SQLite(`chinook`, `fieldbook_shop`)를 함께 카탈로그화하고 실시간 SQL 질의와 CSV 추출을 처리합니다.

**아쉬웠던 점**

- Postgres 17+pgvector, Next.js, FastAPI, 인제스천, FastMCP 5개 서비스와 1.7 GB 의존성이 필요해 소규모 단일 DB에는 부담이 큽니다.
- `openai/` 접두사 분기, 2048차원 pgvector 고정, NIM `/reranking` 규격 때문에 비-NVIDIA 모델로 교체할 때 코드 조건을 확인해야 합니다.
- 정형 DB Text-to-SQL 전용이라 비정형 문서를 다루지 않으며 `/exploration` 그래프 뷰어는 Sigma.js WebGL 캔버스에 의존합니다.
- 유료 `nvapi-` 키 대신 로컬 Mock 모델 서버로 인프라와 가드레일을 검증해 실제 클라우드 LLM 자연어 정확도는 측정하지 않았습니다.

### 활용 시나리오

- **문서화가 끊긴 멀티 DW에 안전한 Text-to-SQL 에이전트를 붙일 때** [직접 확인]: PostgreSQL(`pagila`)과 SQLite(`chinook`, `fieldbook_shop`) 3개 DB 통합, 0.8초 컴파일, 7종 SQL 가드레일, `check_answerable` 사전 거절을 직접 검증했습니다.
- **Cursor나 Claude Desktop에 사내 RBAC 권한 그대로 읽기 전용 데이터 조회를 열 때** [직접 확인]: FastMCP(`:3003`) 9개 도구, OAuth 메타데이터 광고, 무인증 401 차단, 88개 MCP 단위 테스트 통과를 확인했습니다.
- **도메인 전문가가 AI 초안을 인증하고 Apache Ossie YAML로 모델을 관리할 때** [직접 확인]: 웹 UI `/terms` 인증 화면과 `POST /api/model/export`의 80.2 KB Apache Ossie `0.3.0.dev0` YAML 내보내기를 확인했습니다.
- **PDF나 위키 RAG, 대화 메모리, 소규모 단일 DB 고정 리포트가 필요할 때** [일부 확인]: 정형 DB 전용이고 5개 서비스 운영 부담이 크므로 `LightRAG`, `Graphiti` 또는 직접 SQL이 적합합니다.

### 설치 전 확인 사항

- [높음] 인제스천(`:3002`)은 자체 인증이 없고 백엔드(`:3001`)는 `x-auto-ontology-user-id` 헤더를 그대로 신뢰합니다. `docker-compose.yml` 기본 설정은 내부 포트를 호스트에 모두 게시하므로 운영에서는 `:3000`과 `:3003`만 노출하고 내부 포트를 사설망에 격리해야 합니다.
- [중간] 기본 비활성인 `KUMO_PREDICTION_ENABLED=true`를 켜면 예측 질의 시 검색된 테이블의 실제 데이터 행(최대 20개 테이블)을 외부 KumoRFM 서비스로 전송합니다. 사내 데이터 반출 심의 없이는 활성화하면 안 됩니다.
- [낮음] OpenAI 호환 모델은 이름에 `openai/`, `azure/`, `aws/` 접두사가 없으면 `ChatNVIDIA`로 연결되고 pgvector는 2048차원에 고정돼 있습니다. Better Auth `APP_URL`의 `localhost`와 `127.0.0.1` 표기도 일치시켜야 합니다.

### 시작 명령

Docker Compose v2, `uv`, NVIDIA API 키(`nvapi-...`) 또는 `openai/` 접두사와 2048차원 임베딩을 맞춘 OpenAI 호환 엔드포인트가 필요합니다.

```
git clone https://github.com/NVIDIA/auto-ontology.git && cd auto-ontology
cp .env.example .env   # DEFAULT_MODELS_API_KEY(nvapi-...), AUTH_SECRET, POSTGRES_PASSWORD 설정
docker compose up -d --build
# 읽기 전용 FastMCP 서버 실행:
AUTO_ONTOLOGY_API_URL=http://localhost:3000 \
  uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp
```

## 세 줄 요약

- **개요:** PDF에서 OWL/RDF를 뽑는 학술 도구가 아니라 11종 정형 DB의 스키마, 샘플값, 쿼리 이력에서 비즈니스 용어, 조인 관계, SQL 지표 초안을 자동 생성하고 사람이 인증해 Text-to-SQL, MCP, Apache Ossie YAML로 서빙하는 **엔터프라이즈 시맨틱 레이어 플랫폼**입니다.
- **실행 결과:** Apple M4 Pro에서 Backend 3,408통과, MCP 88통과, Frontend 25통과를 확인했고, 5개 서비스 전체 스택을 띄워 PostgreSQL `pagila`와 SQLite `chinook`, `fieldbook_shop` 3개 DB의 라이브 시맨틱 컴파일(0.8초), `sqlglot` DML 및 오타와 미조회 테이블 차단, 80.2 KB Apache Ossie YAML 내보내기, 채팅 SQL 실행까지 검증했습니다. 유료 NVIDIA NIM 키 대신 로컬 OpenAI 호환 Mock 모델 서버를 연결해 클라우드 LLM 자연어 정확도는 측정하지 않았습니다.
- **적합한 환경:** 테이블 수십 개에서 수백 개와 모호한 비즈니스 지표가 얽힌 데이터 웨어하우스에 코딩 및 분석 에이전트를 안전하게 연결하려는 팀에 맞습니다. 비정형 문서 중심 RAG나 소규모 단일 DB에는 Postgres와 5개 서비스 및 1.7 GB 의존성 구성이 무겁습니다.

데이터 분석 에이전트를 실무 DB에 바로 연결하면 문법은 맞지만 숫자가 틀린 SQL이 자주 나옵니다. 부서마다 환불 차감 여부를 두고 *매출* 정의가 다르고, 마이그레이션 과정에 남은 옛 스키마 `OLD_ORDERS`와 새 스키마 `NEW_ORDERS`가 공존하며, 외래키 제약 조건 없이 조인해야 하는 컬럼도 많기 때문입니다.

매출, 활성 고객, 주문 같은 비즈니스 개념을 물리 테이블, 컬럼, 조인 경로, 검증된 SQL 계산식과 연결한 공유 지도가 **온톨로지(Ontology)**입니다. 이 지도를 처음부터 수작업으로 작성하려면 시간이 오래 걸리는데, `NVIDIA/auto-ontology`(v1.4.0, 스타 19,423개, Apache-2.0)는 **초안 작성(Auto)**을 자동화하고 도메인 전문가가 웹 UI에서 검토 및 인증(Certify)한 뒤 MCP, REST API, Apache Ossie YAML로 내보내는 풀스택 구조를 제공합니다.

*[그림] Apple M4 Pro 로컬에 띄운 Auto Ontology Next.js 웹 UI(/chat) 실행 화면입니다. ReAct 에이전트가 pagila PostgreSQL 6개 테이블 조인 SQL을 검증 및 실행해 Action $209.53(47건) 등 8개 카테고리 매출 표와 CSV 다운로드를 반환합니다.*

## 문서 추출기가 아닌 정형 DB 전용 Text-to-SQL 시맨틱 플랫폼

이름만 보면 PDF나 논문에서 OWL/RDF 트리플을 뽑는 도구로 오해하기 쉽지만 실제 코드베이스(`auto_ontology/` Python 파일 528개, `frontend/` TS/TSX 파일 472개, `mcp/` Python 파일 15개)의 1차 대상은 **정형 데이터베이스 위의 Text-to-SQL 추론 레이어**입니다. 공식 README도 BIRD-Interact와 BEAVER 벤치마크 1위를 내세우며 비정형 데이터 확장은 향후 과제로 구분합니다.

Auto Ontology는 데이터 분석에서 반복되는 **여섯 가지 질문**을 아래 테이블과 관계 스키마로 관리합니다.

| 비즈니스 질문 | 온톨로지 요소 | Auto Ontology 내부 구현 `auto_ontology/dal/schema.py` |
| --- | --- | --- |
| 무슨 뜻인가? | Concept (Term) | `term` 테이블: 고객, 주문 같은 비즈니스 용어, 설명, 동의어, 생성 상태 `generated`/`fallback` |
| 어디에 있나? | Mapping | `column_attribute`, `column__has_attribute`: 용어를 물리 테이블, 컬럼, 샘플값과 연결 |
| 어떻게 연결되나? | Relationship | `column__semantic_fk`: 선언된 FK와 값 포함도 및 실제 JOIN으로 검증한 추론 FK, 기본 조인 경로 |
| 어떻게 계산하나? | Metric | `sql_attribute`: 마진, 고객 생애가치 CLV, 브리지 조인 등 검토된 SQL 표현식 재사용 |
| 출처가 어디인가? | Lineage | 모든 Term과 Attribute를 원본 `catalog_table`, `catalog_column`과 연결하고 실행 SQL 반환 |
| 믿고 써도 되나? | Certification | `name_certified`, `description_certified`: 전문가가 UI/REST로 검토 완료 배지 부여 |

저장소로 Neo4j 같은 별도 그래프 DB를 두지 않고 **PostgreSQL 17과 pgvector 하나**로 카탈로그, 온톨로지, 벡터 인덱스, 사용자 인증을 모두 처리합니다. `auto_ontology/dal/schema.py`는 ORM 없이 SQLAlchemy Core로 작성돼 있으며 물리 카탈로그는 `catalog_` 접두사(`catalog_database`, `catalog_table`, `catalog_column`), 관계 테이블은 이중 언더스코어 `__`(`table__term`, `column__semantic_fk`)로 구분해 계층 삭제를 `ON DELETE CASCADE`로 처리합니다.

## Next.js 게이트웨이가 인증을 맡고 5개 서비스가 역할을 나누는 구조

`docker-compose.yml`, `docs/architecture.md`, 라우터 코드를 대조하면 다섯 개 서비스의 역할과 신뢰 경계가 구분됩니다.

*[그림] 소스 코드와 docs/architecture.md를 기준으로 정리한 5개 서비스 아키텍처와 인증 신뢰 경계입니다. 백엔드 :3001과 인제스천 :3002는 사설망에 격리해야 합니다.*

- **Next.js 16 게이트웨이(`:3000`):** React 19, Sigma.js 3.0 WebGL 그래프, @nvidia/foundations-react-core 기반 웹 UI이면서 Better Auth 1.7.4 인증, SSO, OAuth 2.0 인가 서버, RBAC 게이트웨이를 겸합니다. `frontend/next.config.ts`는 `rewrites()`를 쓰지 않고 모든 `/api/*` 경로에 `withPermission` 라우트 핸들러를 두어 권한 검사 후 `x-auto-ontology-user-id` 헤더로 백엔드에 전달합니다. Prisma 7이 `frontend` 스키마를 소유합니다.
- **Backend FastAPI(`:3001`):** Text-to-SQL ReAct 에이전트, `check_answerable`, 카탈로그, 용어집, Apache Ossie 입출력 API 등 59개 백엔드 경로를 담당합니다. Alembic이 `public` 스키마를 소유하며 앞단 Next.js가 전달한 `x-auto-ontology-user-id` 헤더를 그대로 신뢰합니다.
- **Ingestion Service(`:3002`):** 24시간 주기로 카탈로그를 수집하고 시맨틱 컴파일을 실행하는 별도 FastAPI 프로세스입니다. **자체 인증이 전혀 없으므로** 외부에 포트가 열리면 누구나 수집, 초기화(`reset`), 컴파일을 호출할 수 있습니다.
- **FastMCP 서버(`:3003`):** `mcp/` 패키지로 분리된 읽기 전용 MCP 서버입니다. OpenAPI 명세(`docs/openapi/auto-ontology-api.json`)에는 82개 경로와 121개 연산이 정의돼 있지만, `mcp/auto_ontology_mcp/tools.py`는 에이전트의 도구 선택 정확도를 유지하려고 **9개 읽기 전용 도구**만 화이트리스트로 노출합니다. 자체 DB 비밀번호나 마스터 키를 두지 않고 호출마다 OAuth UserInfo 엔드포인트로 사용자 토큰을 검증해 `:3000` 공개 API를 해당 사용자 권한으로 대리 호출합니다.
- **11종 소스 커넥터와 4역할 모델:** PostgreSQL, MySQL, Snowflake, Databricks, BigQuery, ClickHouse, Trino, DuckDB, SQLite, HeavyDB, Apache Kyuubi를 지원합니다. 모델은 `REASONING`, `NON_REASONING`, `EMBED`, `RERANK` 네 역할로 나뉘며 기본값은 NVIDIA NIM 모델인 `nemotron-3.5-lightning-30b-a3b`, `nemotron-3.5-embed-1b`, `nemotron-3.5-rerank-8b`입니다.

## LLM은 초안을 제안하고 SQL과 AST 파서가 사실을 확정하는 2단계 파이프라인

Auto Ontology는 생성(Generate)과 응답(Answer) 두 단계 모두 **LLM이 후보를 제안하되 실제 DB 쿼리와 SQL 파서가 유효성을 확정하는 구조**로 설계돼 있습니다.

*[그림] 결정적 SQL 및 규칙, LLM과 Embed 및 Rerank 호출, 하이브리드 검증, ReAct 루프를 구분해 정리한 2단계 파이프라인입니다.*

### 1단계: 1,000행 SQL 프로파일링과 JOIN LIMIT 1 실증을 거치는 시맨틱 컴파일

카탈로그 수집(`run_ingest`)은 테이블, 컬럼, PK/FK, 뷰, 쿼리 이력을 SQL로 읽어 오고 선택적으로 규칙 및 LLM 기반 PII 탐지를 실행한 뒤 `pgvector`에 임베딩합니다. 관리자가 **Settings → Configuration**에서 *Semantic Compilation*을 켜면 두 패스로 온톨로지를 생성합니다.

- **테이블별 패스(`visit_enter.py`, 3개 테이블 병렬):** LLM 호출 전에 SQL로 최대 1,000행을 샘플링해 0.95 이상이면 고유키 후보로 보는 `distinct_ratio`, 저카디널리티 열거값, 날짜 문자열 포맷(`date_format.py`)을 먼저 추출합니다. 이 프로파일링 결과를 근거로 동시 호출 상한 `SEMANTIC_LLM_MAX_INFLIGHT=6`이 걸린 `REASONING` LLM이 외래키 후보, 브리지 테이블 여부, 컬럼 설명, 비즈니스 용어(Term)와 동의어를 제안합니다.
- **교차 테이블 패스(`compile.py`):** 여기서 엔터프라이즈 DB의 지저분한 현실을 다루는 장치들이 줄줄이 나와요.
  - **Term Families(`term_families.py`):** 마이그레이션 중 남은 `OLD_ROOMS`와 `NEW_ROOMS` 같은 접두사 복제 스키마를 컬럼 Jaccard 유사도(기본 0.8, 미러 간선 시 0.5)로 묶어 서로 다른 세대의 테이블이 잘못 조인되지 않게 막습니다.
  - **Semantic FK 실증(`semantic_fk.py`):** 선언된 FK가 없어도 벡터 검색과 LLM이 후보 키를 고른 뒤 두 컬럼의 `SELECT DISTINCT` 값 포함도를 대조하고 **실제로 `JOIN ... LIMIT 1`이 행을 반환할 때만** 추론 FK를 저장합니다. 1~16 같은 짧은 정수 ID가 우연히 겹치는 오탐은 이름과 설명 기반 의미 판별로 한 번 더 걸러 냅니다.
  - **브리지 테이블과 Rerank(`bridge_tables.py`):** 순수 외래키로만 구성된 다대다(M:N) 연결 테이블은 별도 Term을 만들지 않고 조인 SQL Attribute를 생성한 뒤 `RERANK` 모델로 소유 Term을 정합니다. `RERANK`는 이 단계에서만 쓰이며 질의 응답 시에는 호출되지 않습니다.
- **수동 편집 보존과 재컴파일:** 재컴파일 시 이미 Term이 있는 테이블은 건너뛰어 UI에서 사람이 수정한 설명과 인증 상태를 유지합니다. 모델이 Term 생성에 실패하면 `generation_status='fallback'` 자리표시자가 들어가므로 실패한 테이블을 다시 생성하려면 직접 수정하거나 시맨틱 레이어를 초기화해야 합니다.

### 2단계: 스키마 없이 시작하는 ReAct 루프와 sqlglot 3중 차단

질문이 들어오면 `ReactSQLAgent`(`retrieval/text_to_sql/react/loop.py`)는 **초기 스키마를 프롬프트에 넣지 않고** 시작합니다. `REASONING` 모델이 전체 도구 호출 최대 24회, 그중 `run_sql` 최대 10회 예산 안에서 `retrieve` → `run_sql` → `submit`을 선택합니다.

- **`retrieve`:** pgvector 의미 검색과 부분 문자열 검색을 결합해 Term, 컬럼, 샘플값, 검증된 SQL 지표, `find_join_path` 조인 경로를 반환합니다.
- **`run_sql` 3중 차단(`run_sql.py`):** 쿼리를 DB에 보내기 전에 mypyc로 컴파일된 `sqlglot[c]`로 AST를 파싱해 세 단계로 검증합니다. 1) CTE 내부를 포함한 `INSERT`/`UPDATE`/`DELETE`/`DROP` 쓰기 구문과 `pg_*`, `dblink`, `lo_*` 위험 함수를 차단합니다(`pg_typeof`, `pg_column_size`, `pg_size_pretty` 3개만 허용). 2) 없는 테이블이나 컬럼은 카탈로그와 대조해 `difflib`로 유사한 실제 이름을 제안합니다. 3) **`retrieve`로 조회한 적 없는 테이블을 모델이 임의로 참조하는 환각**도 `Not in view`로 차단합니다.
- **`submit` 최종 품질 검사:** 기본 활성화된 두 검사가 결과 오류를 줄입니다. `fanout` 검사는 값이 반복된 컬럼에 집계 쿼리가 1:N이나 M:N 조인을 걸어 합계가 부풀려지는 문제를 잡고, `empty_result` 검사는 결과가 0행일 때 `WHERE` 조건을 최대 4개까지 단독 실행해 실제 저장된 값을 모델에 알려 재시도하게 합니다.

## Apple M4 Pro에서 5개 서비스 전체 스택 구동 및 검증

Apple M4 Pro(24GB RAM, macOS, Python 3.12와 `uv 0.11.26`, Node `v24.16.0`, Docker `29.5.3`) 환경에서 저장소 밖 임시 폴더 `/tmp/auto-ontology-run`에 클론해 의존성 설치, 3개 테스트 스위트 실행, 5개 서비스 기동, PostgreSQL 1개와 SQLite 2개를 합친 3개 DB 라이브 검증을 순서대로 진행했습니다.

> **주의: 실행 조건 안내:**
>
> 유료 NVIDIA NIM API 키(`nvapi-...`)를 쓰지 않고 로컬에 OpenAI 호환 및 NVIDIA Rerank 규격을 따르는 Mock 모델 서버(`127.0.0.1:18080`, 2048차원 결정적 의미 해시 임베딩, ReAct 도구 호출, 구조화 출력)를 띄워 연결했습니다. 아래 기록은 **실제 Postgres 17+pgvector, Alembic, Prisma, Better Auth, Next.js 16, FastAPI, FastMCP, SQLite/Postgres SQL 실행, sqlglot 가드레일, Apache Ossie 변환기** 실측치이며 Nemotron-3.5-lightning 모델의 BIRD/BEAVER 자연어 정확도와 응답 지연은 측정하지 않았습니다.

### 1. 3개 프로젝트 의존성 합계 1.7 GB와 단위 테스트 실행

저장소 원본은 `54 MB`이지만 백엔드, MCP, 프론트엔드 세 프로젝트의 런타임 의존성을 모두 설치하면 약 **1.7 GB**가 필요합니다. 백엔드 `pyproject.toml`에 Snowflake, Databricks PyArrow, BigQuery, Trino, DuckDB, PyHeavyDB 등 11개 DB 커넥터와 `vendor/wheels/`의 Kumo 엔진 휠이 함께 포함돼 백엔드 `.venv`만 650 MB를 차지합니다.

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

### 2. 구동 중 확인한 비-NVIDIA 모델 연동 및 인증 제약 3가지

격리된 `pgvector/pgvector:pg17` 컨테이너(`:54399`)에 리비전 `93ba8e1ed7a0` 기준 `public` 스키마 Alembic 마이그레이션 19개와 71ms가 걸린 `frontend` 스키마 Prisma 스키마를 반영하고 5개 서비스를 연결하면서 세 가지 설정 제약을 확인했습니다.

1. **비-NVIDIA 모델 이름 접두사 분기(`llm_invoke.py:228`):** `_build_client()`는 모델 이름이 `openai/`, `azure/`, `aws/`로 시작할 때만 `ChatOpenAI`를 생성하고 나머지는 모두 `ChatNVIDIA`로 보냅니다. 로컬 vLLM이나 사내 OpenAI 호환 프록시를 연결할 때는 모델 이름에 해당 접두사를 붙여야 합니다.
2. **pgvector 2048차원 고정 스키마:** Mock 임베딩을 128차원으로 띄우자 인제스천 서비스에서 즉시 `asyncpg.exceptions.DataError: expected 2048 dimensions, not 128` 오류가 났습니다. 기본 임베딩 모델 `nemotron-3.5-embed-1b`의 2048차원에 DB 스키마가 고정돼 있어 OpenAI 1536차원이나 로컬 768 및 1024차원 모델로 바꿀 때는 차원 일치를 먼저 맞춰야 합니다.
3. **Better Auth Origin 일치 검증:** `.env`에 `APP_URL=http://localhost:3300`을 설정한 채 브라우저에서 `http://127.0.0.1:3300/login`으로 접속하면 리다이렉트가 차단됩니다. `localhost`와 `127.0.0.1`을 서로 다른 출처로 검사하므로 웹 UI 접속 주소와 MCP 서버의 `AUTO_ONTOLOGY_MCP_PUBLIC_URL` 호스트 표기를 동일하게 맞춰야 합니다.

### 3. 3개 DB 카탈로그 통합, 0.8초 시맨틱 컴파일, 80.2 KB Ossie YAML 내보내기

저장소에 포함된 공식 멀티 방언 픽스처인 2개 스키마와 뷰 및 파티션을 갖춘 PostgreSQL DVD 대여 DB `pagila`와 자기참조 FK `Employee.ReportsTo`를 포함한 SQLite 음원 스토어 DB `chinook`을 `seed_graph_fixture.py`로 적재해 2개 DB, 37개 테이블, 209개 컬럼을 구성하고 pgvector 2048차원 인덱싱을 마쳤습니다(`pagila` 171+13행 1.24초, `chinook` 75+13행 0.60초).

추가로 `customers`, `orders`, `tags`, 순수 FK 브리지 테이블 `order_tags`로 구성된 **새 SQLite DB `fieldbook_shop.sqlite`**를 직접 만들어 `run_semantic_compilation("fieldbook_shop")` 전체 과정을 실행했습니다.

*[그림] Next.js 웹 UI의 /data 실행 화면입니다. PostgreSQL pagila와 SQLite chinook, fieldbook\_shop 세 데이터베이스가 한 카탈로그에 통합돼 있고 fieldbook\_shop.main.orders의 5개 컬럼과 인증 대기 상태가 표시됩니다.*

*[그림] fieldbook\_shop.sqlite 4개 테이블의 실시간 시맨틱 컴파일 로그(0.8초)와 POST /api/model/export로 추출한 Apache Ossie YAML(version: 0.3.0.dev0, 80,209 bytes) 실행 출력입니다.*

컴파일 로그와 내보내기 파일에서 확인한 동작은 네 가지입니다.

- **결정적 SQL 프로파일링:** LLM 호출 전에 `customers.signup_date`와 `orders.order_date` 포맷을 `YYYY-MM-DD`로 추론했고, `orders.status`의 `distinct_ratio=0.5`와 열거 샘플 `["completed", "shipped", "cancelled"]`을 자동 저장했습니다.
- **용어 이름 충돌 자동 분리:** `pagila`에 이미 `Customer` Term이 존재했기 때문에 새 DB의 `customers` 테이블은 기존 용어를 덮어쓰지 않고 `Customer (fieldbook_shop.main.customers)`로 자동 분리됐습니다.
- **브리지 테이블 감지 및 Rerank 소유권 배정:** 순수 FK 테이블 `order_tags`를 브리지 후보로 인식해 별도 Term을 만들지 않고 `POST /v1/reranking`을 호출해 점수 `3.9362`인 `Order`를 소유 Term으로 선정한 뒤 `Order Tags Link` SQL Attribute를 붙였습니다.
- **Apache Ossie YAML 교환성:** `POST /api/model/export`(`format=ossie`) 호출로 3개 DB 모델을 2,229줄, 80.2 KB 크기의 표준 Ossie `0.3.0.dev0` YAML로 내보냈습니다. 표준 `datasets`, `fields`, `ANSI_SQL` 표현식과 별개로 `sql_attribute` 같은 Auto Ontology 고유 메타데이터는 `nonportable_extensions`(`vendor_name: NVIDIA_AUTO_ONTOLOGY`) 블록에 분리돼 있습니다.

*[그림] 웹 UI /terms의 Customer 용어 상세 화면입니다. 이름과 설명별 개별 인증 배지(Partially Certified), 동의어 renter와 patron, 매핑 엔티티 customer, 관련 용어 Payment와 Rental, SQL 지표 생성 버튼이 한 화면에 배치됩니다.*

*[그림] /settings/management Configuration 화면입니다. 카탈로그 프로파일링, 샘플값, 날짜 포맷 탐지는 기본 활성화돼 있지만 Semantic Compilation과 PII Detection은 기본 비활성 상태라 관리자가 직접 켜야 실행됩니다.*

### 4. SQL 가드레일 7종, `check_answerable` 사전 거절, FastMCP 401 차단 확인

`run_sql.py`의 `check_query()`와 `run_sql()`을 라이브 `pagila` 카탈로그에 7개 시나리오로 실행하고, `check_answerable`, SQLite `chinook` 실시간 ReAct SSE, FastMCP(`:3303`) OAuth 차단까지 함께 검증했습니다.

*[그림] run\_sql.py 7종 보안 및 환각 차단 테스트, check\_answerable 응답 가능성 판정(1.0 대 0.0), FastMCP :3303 무인증 401 차단, SQLite chinook 라이브 ReAct 실행 기록입니다.*

- **쓰기 우회 및 위험 함수 차단:** 일반 `DELETE`뿐 아니라 `WITH d AS (DELETE FROM public.film RETURNING *) SELECT * FROM d`처럼 CTE 안에 숨긴 DML과 `pg_read_file('/etc/passwd')`도 DB 전달 전 AST 단계에서 모두 차단됐습니다. 반면 허용 목록에 있는 `pg_typeof(title)`은 정상 실행돼 `text`를 반환했습니다.
- **오타 교정 제안과 미조회 테이블 차단:** `SELECT film_title FROM public.film`은 `Unknown column: film_title (did you mean: film_id, title?)`을 반환했고, `retrieve`로 조회하지 않은 `public.actor` 참조는 `Not in view: public.actor. Retrieve it before using it.`으로 차단했습니다.
- **`check_answerable` 사전 거절:** `pagila`에 존재하는 매출 질문은 `Payment.payment amount`가 매칭돼 `coverage: 1.0`을 반환했지만, 광고비 테이블이 없는 return on ad spend 질문은 pgvector 거리 임계값(0.75)을 넘어 `coverage: 0.0`을 반환했습니다. 24턴 ReAct 루프를 돌기 전에 미지원 질문을 걸러 낼 수 있습니다.
- **다중 방언 동시 질의와 FastMCP OAuth:** 같은 배포에서 카테고리 매출 1위 Action $209.53을 반환한 PostgreSQL `pagila`와 장르 매출 1위 Rock $826.65 / 835건을 반환한 SQLite `chinook` 질의가 모두 정상 실행됐고, `:3303/mcp`는 OAuth 메타데이터를 광고하며 토큰 없는 요청을 `401 Unauthorized`로 차단했습니다.

*[그림] /settings/import-export 실행 화면입니다. Apache Ossie를 선택하면 Include Ontology and Mapping 토글이 나타나 용어, 온톨로지, 매핑 3개 파일을 묶은 .zip으로 내보낼 수 있습니다.*

## 유사 오픈소스 5종과의 역할 차이 및 선택 기준

온톨로지나 지식 그래프를 다루는 오픈소스라도 대상 데이터와 산출물이 다릅니다. Fieldbook에서 검증한 [LightRAG](2026-12-04-lightrag.html), [Graphiti](2026-12-04-graphiti.html), [Cognee](2026-12-04-cognee.html), 학술 추출기 OntoGPT, 기존 시맨틱 레이어인 dbt Semantic Layer 및 Cube와 비교하면 용도가 구분됩니다.

*[그림] Apple M4 Pro 실측 스펙과 유사 도구 5종의 입력 데이터, 산출물, 결정적 검증, 표준, 에이전트 연동 비교표입니다.*

- **PDF, 위키, 사내 문서에서 지식 그래프 RAG를 만들 때 → `LightRAG` / `GraphRAG`:** Auto Ontology는 비정형 문서를 다루지 않으므로 텍스트 청크와 엔티티 및 커뮤니티 요약 추출에는 LightRAG나 GraphRAG가 맞습니다.
- **에이전트 대화와 메모의 시간축 사실 변화를 추적할 때 → `Graphiti` / `Cognee`:** `valid_at`/`invalid_at` 기준으로 사실의 유효 시점을 관리하는 장기 메모리는 Graphiti 영역입니다.
- **바이오 및 학술 논문에서 OWL/RDF/LinkML 온톨로지를 추출할 때 → `OntoGPT`:** 표준 웹 시맨틱(OWL/RDF/OBO) 스키마 인스턴스화가 목표라면 OntoGPT가 맞습니다.
- **dbt 모델과 지표 YAML이 이미 코드로 관리되는 팀 → `dbt Semantic Layer` / `Cube`:** 테이블 구조가 정돈돼 있고 지표 정의가 Git PR로 관리되고 있다면 LLM 초안 생성이 필요하지 않습니다.
- **문서화되지 않은 레거시 및 멀티 DW에 검증된 SQL 에이전트를 붙일 때 → `NVIDIA/auto-ontology`:** 11종 DB 커넥터, SQL 실증 기반 추론 FK, `sqlglot`과 Fan-out 가드레일, 전문가 인증 워크플로, OAuth FastMCP, Apache Ossie YAML 호환을 한 세트로 제공합니다.

## 장단점과 배포 전 보안 주의사항

### 좋았던 점

- **LLM 초안과 결정적 SQL 검증의 분리:** 외래키 추론을 실제 `JOIN ... LIMIT 1`으로 확인하고 질의 시 `sqlglot` AST, 카탈로그 대조, 미조회 테이블 차단, Fan-out 검사, Empty-result 검사로 환각과 쓰기 쿼리를 막습니다.
- **전문가 인증과 Apache Ossie 표준 교환 내장:** 용어와 설명별 개별 인증(`Partially Certified`), 재컴파일 시 수동 편집 보존, Apache Ossie YAML 입출력과 충돌 시 트랜잭션 전체 롤백(HTTP 409)을 지원합니다.
- **권한 경계를 지키는 MCP 설계:** 121개 공개 연산 중 읽기 전용 9개만 노출해 도구 오염을 막고, MCP 서버에 마스터 토큰을 두지 않아 사용자별 RBAC 권한을 그대로 상속합니다.
- **테스트와 에이전트 스킬 구성:** 백엔드 3,408개 통과, MCP 88개 통과, 프론트엔드 25개 통과, `ruff` 경고 0건, OpenAPI 드리프트 CI 검증과 에이전트용 공식 스킬 3종인 `nvidia-ontology-setup`, `management`, `query`를 갖췄습니다.

### 아쉬웠던 점

- **무거운 인프라와 의존성 규모:** Postgres 17+pgvector, Next.js, FastAPI 백엔드, 인제스천 서비스, FastMCP까지 5개 프로세스를 운영해야 하며 로컬 개발 의존성만 1.7 GB(`.venv` 650 MB, `node_modules` 1.0 GB, `mcp/.venv` 57 MB)를 차지합니다.
- **비-NVIDIA 모델 교체 시 코드 제약:** `llm_invoke.py`의 `openai/`, `azure/`, `aws/` 접두사 분기, 2048차원 pgvector 스키마 고정, NIM 전용 `/reranking` 포맷 때문에 기본 NVIDIA NIM 외의 모델을 쓸 때는 설정 조건을 맞춰야 합니다.
- **비정형 문서 미지원과 WebGL 의존:** 정형 DB 전용이며 `/exploration` 온톨로지 그래프가 Sigma.js WebGL 캔버스를 써서 헤드리스나 저사양 WebGL 환경에서는 렌더링 제약이 있습니다.

> **주의: 배포 전 확인할 보안 및 운영 주의점 3가지**
>
> 1) **내부 포트 사설망 격리 필수:** `docker-compose.yml` 기본 설정은 백엔드(`:3001`), 인제스천(`:3002`), pgAdmin(`:5050`), Postgres(`:5432`)를 호스트에 모두 게시합니다. 인제스천 서비스(`:3002`)에는 **인증이 전혀 없고** 백엔드(`:3001`)는 `x-auto-ontology-user-id` 헤더를 그대로 신뢰하므로 운영 환경에서는 `:3000`과 `:3003`만 노출하고 내부 포트를 사설망에 격리해야 합니다.  
> 2) **KumoRFM 예측 기능의 외부 데이터 전송:** 기본값은 비활성이지만 `KUMO_PREDICTION_ENABLED=true`를 켜면 검색된 테이블의 실제 데이터 행(최대 `KUMO_MAX_TABLES=20`개 테이블)을 외부 KumoRFM 서비스로 업로드하므로 데이터 반출 심의 없이 켜면 안 됩니다.  
> 3) **초기 컴파일 시 DB 쿼리 부하와 4종 모델 비용:** 시맨틱 컴파일은 소스 DB에 테이블당 1,000행 샘플링과 추론 FK 검증용 `SELECT DISTINCT` 및 `JOIN LIMIT 1` 쿼리를 실행합니다. BigQuery나 Snowflake 같은 과금형 DW에서는 `SEMANTIC_FK_VALIDATION_ENABLED=false`나 스키마 범위 지정을 먼저 검토해야 합니다.

## 활용 시나리오

### 문서화가 끊긴 멀티 DW에 사내 분석 에이전트 연결 (일부 검증)

PostgreSQL과 SQLite 두 방언의 3개 DB를 한 카탈로그로 묶어 시맨틱 컴파일, 조인 SQL 실행, `check_answerable` 사전 거절을 확인했습니다. Snowflake, BigQuery, Postgres가 섞여 있고 외래키 제약이 빠진 레거시 웨어하우스에서 초기 용어집을 뽑고 Cursor나 사내 챗봇에 FastMCP(`:3003`)로 읽기 전용 조회를 연결할 때 맞습니다.

### 도메인 전문가의 지표 거버넌스와 Apache Ossie 모델 이식 (직접 검증)

`/terms`의 용어, 동의어, SQL 지표 인증 흐름과 `POST /api/model/export`의 Apache Ossie YAML(80.2 KB) 내보내기를 확인했습니다. 표준 Ossie YAML을 Git으로 버전 관리하면서 재컴파일 시에도 전문가가 다듬은 정의를 보존하는 거버넌스 허브로 활용할 수 있습니다.

### 단발성 SQL 작성이나 사내 문서 검색에는 과함

테이블 3~5개 규모의 단일 DB에서 고정 리포트만 뽑는다면 5개 서비스 스택을 운영할 필요가 없습니다. 사내 Notion, PDF, 코드베이스 문서 검색이 목적이라면 [LightRAG](2026-12-04-lightrag.html)나 [QMD](2026-12-01-qmd.html)가 가볍고 목적에 맞습니다.

## 결론: 대규모 정형 DB의 Text-to-SQL 정확도와 권한 통제를 구조로 보강할 때 적합

`NVIDIA/auto-ontology`는 LLM에 원시 스키마만 넘기는 대신 **프로파일링 → LLM 초안 → SQL 조인 실증 → 전문가 인증 → AST 및 카탈로그와 Fan-out 가드레일 → OAuth MCP**로 이어지는 검증 구조를 코드로 구현했습니다. 인프라 규모는 크지만 분석 에이전트의 SQL 정확도와 보안 통제를 구조적으로 확보해야 하는 팀이라면 `auto_ontology/semantic/semantic_fk.py`와 `retrieval/text_to_sql/react/run_sql.py`의 검증 설계부터 참고할 만합니다.

NVIDIA API 키(`nvapi-...`)가 있다면 공식 Docker Compose로 전체 스택을 띄울 수 있고, 에이전트에 MCP 클라이언트만 붙일 때는 `uvx` 명령 한 줄로 실행됩니다.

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
| 버전, 라이선스, 스타 | `v1.4.0`, commit `5d5a7cb0`, `Apache-2.0`, 스타 19,423개, 포크 1,770개, 오픈 이슈 306개, 2026-12-06 기준 |
| 의존성 설치 및 디스크 | 저장소 `54 MB`, Backend `uv sync --frozen` 5.29초 및 `.venv` 650 MB, MCP `uv sync --frozen` 0.44초 및 `mcp/.venv` 57 MB, Frontend `pnpm install --frozen-lockfile` 10초 및 `node_modules` 1.0 GB |
| 테스트 실측 | `ruff check auto_ontology/` 0오류, Backend `pytest` 3,408통과 / 961스킵 / Kumo 미설치 18 등 23실패 / Postgres 미연결 VDB 5에러 in 220.87초, MCP `pytest` 88/88통과 1.89초, Frontend `vitest` 25/25통과 122ms |
| 라이브 검증 범위 | 격리 `pgvector:pg17` `:54399` + Alembic 19마이그레이션 + Prisma push 71ms + 5서비스 기동 `:3300/:3301/:3302/:3303` 및 로컬 Mock 모델 서버 `:18080` 2048차원, PG `pagila`와 SQLite `chinook`, `fieldbook_shop` 3개 DB 컴파일 0.8초, Ossie Export 80,209 bytes 2,229줄, `run_sql` 7종 가드레일, `check_answerable` 1.0 대 0.0, ReAct SSE 실행, Playwright UI 캡처 5장 |
| 검증하지 않은 범위 | 유료 NVIDIA NIM `nemotron-3.5-lightning-30b-a3b` 클라우드 모델의 BIRD-Interact/BEAVER 실제 정확도 및 레이턴시, KumoRFM 예측 질의, HashiCorp Vault 연동, Helm Kubernetes 배포 |
| 클론 위치 및 잔여물 | `/tmp/auto-ontology-run` 임시 컨테이너 `ao-fieldbook-pg`와 로컬 프로세스는 검증 후 모두 종료 및 삭제 |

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
