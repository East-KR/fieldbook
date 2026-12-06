---
name: auto-ontology
description: NVIDIA Auto Ontology(NVIDIA/auto-ontology, v1.4.0, commit 5d5a7cb0, Apache-2.0). 11종 정형 DB의 스키마·샘플값·쿼리 이력에서 비즈니스 용어·조인·SQL 지표를 자동 초안 생성하고 사람이 인증해 ReAct Text-to-SQL·OAuth FastMCP(9도구)·Apache Ossie YAML로 서빙하는 5-서비스 시맨틱 레이어 플랫폼. 정형 DW 온톨로지 파이프라인, sqlglot SQL 가드레일, Apple M4 Pro 전체 스택 실측, LightRAG·Graphiti·OntoGPT·dbt Semantic Layer 비교가 필요할 때 읽는다.
aliases: ["NVIDIA/auto-ontology", "Auto Ontology", "auto-ontology", "auto-ontology-mcp", "Apache Ossie"]
metadata:
  type: tool
  repo: NVIDIA/auto-ontology
  homepage: https://github.com/NVIDIA/auto-ontology
  license: Apache-2.0
  tags: [지식 그래프, MCP, RAG, 에이전트 스킬, Text-to-SQL]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-auto-ontology]
  goals: [llm-app, mcp-integration, code-understanding]
  use_when: "문서화가 끊긴 멀티 데이터 웨어하우스(PostgreSQL·Snowflake·Databricks·BigQuery 등 11종)에서 온톨로지 초안을 자동 추출하고, 도메인 전문가가 웹 UI에서 인증한 뒤 OAuth 기반 읽기 전용 MCP(9도구)와 검증된 Text-to-SQL로 에이전트를 붙일 때."
  avoid_when: "PDF·위키 등 비정형 문서 지식 그래프 RAG(`[[lightrag]]`), 대화 시간축 메모리(`[[graphiti]]`), 학술 OWL/RDF 추출(`OntoGPT`), 또는 테이블 몇 개짜리 단순 단일 DB 리포트가 필요할 때(5-서비스 인프라와 1.7 GB 의존성이 과함)."
  install_risk: medium
  cost: "저장소 54 MB · 로컬 의존성 1.7 GB(Backend `.venv` 650 MB 5.29초, MCP `.venv` 57 MB 0.44초, Frontend `node_modules` 1.0 GB 10초) · 4테이블 시맨틱 컴파일 0.8초(로컬 Mock) · Apache Ossie YAML 80.2 KB(2,229줄)(1회)"
  evidence: one-run
---

## Current picture

- `NVIDIA/auto-ontology`(v1.4.0, commit `5d5a7cb0`, Apache-2.0, ★ 19,423, 포크 1,770, 오픈 이슈 306)는 비정형 문서 OWL/RDF 추출기가 아니라 11종 정형 DB의 스키마·샘플값·쿼리 이력에서 비즈니스 용어(Term)·컬럼 매핑·추론 FK·SQL 지표를 자동 초안 생성(Auto)하고 사람이 인증해 Text-to-SQL·OAuth FastMCP·Apache Ossie YAML로 서빙하는 5-서비스 플랫폼이다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 별도 그래프 DB 없이 PostgreSQL 17 + pgvector(2048차원) 하나에 카탈로그(`catalog_*`), 온톨로지(`term`, `column_attribute`, `sql_attribute`, `column__semantic_fk`), 벡터 인덱스를 저장하고, Next.js 16(`:3000`)이 `rewrites()` 없이 Better Auth·RBAC 게이트웨이를 맡는다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- Apple M4 Pro(24 GB)에서 `ruff check` 0오류, Backend `pytest` 3,408통과(Kumo 미설치 등 23실패·Postgres 미연결 VDB 5에러·961스킵, 220.87초), MCP `pytest` 88/88통과(1.89초), Frontend `vitest` 25/25통과(122ms)를 확인했다(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 격리 `pgvector:pg17` 컨테이너와 로컬 OpenAI 호환 2048차원 Mock 모델 서버(`:18080`)로 5-서비스 전체 스택을 띄워 `pagila`(PostgreSQL)·`chinook`(SQLite)·`fieldbook_shop`(SQLite) 3개 DB를 통합했고, `fieldbook_shop` 실시간 시맨틱 컴파일(0.8초, `YYYY-MM-DD` 탐지, `RERANK` 브리지 소유 Term `'Order'` 점수 3.9362), Apache Ossie `0.3.0.dev0` YAML 내보내기(80,209 bytes, 2,229줄), `run_sql.py` 7종 가드레일, `check_answerable`(1.0 vs 0.0), FastMCP 무인증 401 차단, `/chat` 라이브 SQL 실실행을 검증했다(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 유료 NVIDIA NIM 키 없이 로컬 Mock 모델 서버를 써서 실제 `nemotron-3.5-lightning-30b-a3b`의 BIRD-Interact/BEAVER 정확도나 응답 지연은 측정하지 않았다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 가장 중요한 주의점: 인제스천 서비스(`:3002`)는 자체 인증이 전혀 없고 백엔드(`:3001`)는 `x-auto-ontology-user-id` 헤더를 그대로 신뢰하지만 `docker-compose.yml`은 내부 포트를 호스트에 모두 게시한다. 또한 `KUMO_PREDICTION_ENABLED=true`를 켜면 최대 20개 테이블의 실제 행을 외부 KumoRFM에 업로드한다. [[cautions-medium-2]] 235번, [[cautions-low-2]] 498번. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 11종 정형 DB가 섞이고 문서화가 끊긴 데이터 웨어하우스에 AI 초안 + 사람 인증 + 결정적 SQL 가드레일 + OAuth 읽기 전용 MCP(9도구)를 한 번에 구축할 때 추천한다(1회 실측: 3개 DB 통합, 0.8초 컴파일, 7종 가드레일·401 차단 검증). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- (판정) PDF·위키 등 비정형 문서 RAG는 [[lightrag]], 대화 시간축 메모리는 [[graphiti]]·[[cognee]], 학술 OWL/RDF 추출은 `OntoGPT`, 이미 코드화된 지표 관리는 `dbt Semantic Layer`·`Cube`를 쓰는 편이 적합하다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- (판정) install_risk medium: 프로젝트 자체는 Apache-2.0이고 FastMCP는 읽기 전용·무자격증명 설계지만, `docker-compose.yml`이 무인증 인제스천(`:3002`)과 신뢰 헤더 기반 백엔드(`:3001`)를 호스트에 게시하고, 로컬 개발 의존성이 1.7 GB이며, 선택 기능 `KUMO_PREDICTION_ENABLED=true`가 테이블 행을 외부로 전송한다. [[cautions-medium-2]] 235번, [[cautions-low-2]] 498번. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## What it is

- 풀스택 5-서비스 구성: Next.js 16 + Better Auth 1.7.4 + Prisma 7 게이트웨이(`:3000`, `frontend` 스키마), FastAPI + SQLAlchemy Core + Alembic 백엔드(`:3001`, `public` 스키마), 별도 FastAPI 인제스천(`:3002`), 독립 FastMCP 서버(`:3003`, `mcp/`), PostgreSQL 17 + pgvector(`:5432`). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 11종 소스 커넥터(PostgreSQL, MySQL, Snowflake, Databricks, BigQuery, ClickHouse, Trino, DuckDB, SQLite, HeavyDB, Apache Kyuubi)와 4-역할 모델(`REASONING`, `NON_REASONING`, `EMBED`, `RERANK`; 기본값 NVIDIA NIM `nemotron-3.5-*`)을 지원한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 시맨틱 컴파일은 2-패스로 동작한다: 테이블별 패스(`visit_enter.py`, 3테이블 병렬, 1,000행 SQL 샘플링·`distinct_ratio`≥0.95·날짜 포맷·LLM Term/FK 후보) → 교차 테이블 패스(`compile.py`, `Term Family` Jaccard 분리·추론 FK `SELECT DISTINCT`+`JOIN LIMIT 1` 실증·브리지 테이블 `RERANK`·컬럼 설명). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 질의 응답은 ReAct 루프(`loop.py`, 기본 도구 24회·SQL 10회 한도)가 `retrieve` → `run_sql`(`sqlglot[c]` AST·카탈로그 `difflib`·`Not in view` 차단) → `submit`(Fan-out·Empty-result 검사)을 호출한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- Apache Ossie YAML(`apache-ossie-nvidia-auto-ontology`) 입출력과 에이전트 스킬 3종(`nvidia-ontology-setup`, `nvidia-ontology-management`, `nvidia-ontology-query`)을 포함한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## How to run

- Docker Compose 전체 스택: `git clone https://github.com/NVIDIA/auto-ontology.git && cd auto-ontology && cp .env.example .env` 뒤 `DEFAULT_MODELS_API_KEY`(`nvapi-...`), `AUTH_SECRET`, `POSTGRES_PASSWORD`, `AUTO_ONTOLOGY_ADMIN_PASSWORD`를 채우고 `docker compose up -d --build`. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 읽기 전용 FastMCP 서버: `AUTO_ONTOLOGY_API_URL=http://localhost:3000 uvx --from "git+https://github.com/NVIDIA/auto-ontology.git#subdirectory=mcp" auto-ontology-mcp`. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 로컬 개발 검증: `uv sync --frozen`, `(cd mcp && uv sync --frozen)`, `(cd frontend && npx -y pnpm@10.34.3 install --frozen-lockfile)`, `uv run alembic upgrade head`, `(cd frontend && sh prisma/migrate.sh)`. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Observed results

- 설치·디스크(Apple M4 Pro, 24 GB): 저장소 54 MB, Backend `uv sync --frozen` 5.29초(`.venv` 650 MB), MCP `uv sync --frozen` 0.44초(`mcp/.venv` 57 MB), Frontend `pnpm install --frozen-lockfile` 10초(`node_modules` 1.0 GB, Prisma Client 생성 72ms)(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 린트·단위 테스트: `ruff check auto_ontology/` 0오류, Backend `pytest auto_ontology dev_tools -q` 3,408통과 / 961스킵 / 23실패(`kumo/test_wiring.py` 18 등) / 5에러(`vdb/test_records.py` 5, Postgres 미연결) 220.87초, MCP `pytest` 88/88통과(1.89초), Frontend `vitest` 5파일 25/25통과(122ms)(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 다중 DB 수집·임베딩·컴파일: Alembic 19마이그레이션(리비전 `93ba8e1ed7a0`) + Prisma push(71ms) 후 `pagila`(PG)·`chinook`(SQLite) 픽스처 37테이블·209컬럼 적재 및 pgvector 2048차원 인덱싱(`pagila` 171+13행 1.24초, `chinook` 75+13행 0.60초). 새 SQLite DB `fieldbook_shop`(4테이블, 브리지 `order_tags`) 실시간 컴파일 0.8초(`YYYY-MM-DD` 자동 탐지, 기존 `Customer` 충돌 분리 `Customer (fieldbook_shop.main.customers)`, `RERANK` 브리지 소유 Term `'Order'` 점수 3.9362)(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- Apache Ossie 내보내기: `POST /api/model/export`(`format=ossie`) HTTP 200, `version: 0.3.0.dev0`, 80,209 bytes(2,229줄), `vendor_name: NVIDIA_AUTO_ONTOLOGY` 확장 블록 분리 확인(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- SQL 가드레일·질의·MCP: `run_sql.py` 7종 테스트에서 `DELETE`, CTE 내 `DELETE`, `pg_read_file()`, 컬럼 오타(`film_title` → `did you mean: film_id, title?`), 미조회 `public.actor`(`Not in view`) 전부 차단하고 `pg_typeof()`와 정상 `GROUP BY rating` 실실행. `check_answerable`은 매출 질문 `coverage: 1.0`, 미지원 광고비 질문 `coverage: 0.0` 반환. `pagila`(Action $209.53 / 47건)와 `chinook`(Rock $826.65 / 835건) ReAct SSE 및 웹 UI `/chat` 표 출력, FastMCP `:3303/mcp` 무인증 `401 Unauthorized` 확인(1회). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Limits and gotchas

- `auto_ontology/utils/llm_invoke.py:228`의 `_build_client()`는 모델 이름이 `openai/`·`azure/`·`aws/`로 시작할 때만 `ChatOpenAI`를 생성하고 나머지는 `ChatNVIDIA`를 사용한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- pgvector 임베딩 스키마는 기본 2048차원에 고정돼 있어 128차원 임베딩 입력 시 `asyncpg.exceptions.DataError: expected 2048 dimensions, not 128` 오류가 발생한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- Better Auth가 `APP_URL`과 Origin을 엄격히 대조해 `localhost`와 `127.0.0.1` 표기가 어긋나면 로그인·MCP OAuth가 실패한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 현재 정형 DB Text-to-SQL 전용이며 비정형 문서는 미지원이고, `/exploration` 그래프는 Sigma.js WebGL 캔버스를 써서 헤드리스 환경에서 렌더링 제약이 있다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Security and privacy

- 인제스천 서비스(`:3002`)는 자체 인증이 전혀 없고 백엔드(`:3001`)는 Next.js가 전달한 `x-auto-ontology-user-id`를 신뢰하므로 운영 시 `:3001`·`:3002`·`:5432`·`:5050`을 사설망에 격리해야 한다(`docker-compose.yml`은 호스트 게시). [[cautions-medium-2]] 235번. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- `KUMO_PREDICTION_ENABLED=true`(기본 OFF)를 켜면 예측 질의 시 검색된 테이블의 실제 행(최대 `KUMO_MAX_TABLES=20`개 테이블)을 외부 KumoRFM 서비스로 업로드한다. [[cautions-medium-2]] 235번. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- FastMCP(`:3003`)는 121개 공개 연산 중 읽기 전용 9개만 허용하고 자체 토큰을 보관하지 않으며 호출마다 OAuth UserInfo로 세션·권한을 재확인한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Use cases

- 문서화가 끊긴 멀티-DW(PostgreSQL·Snowflake·BigQuery·SQLite 등)에서 온톨로지 초안을 생성하고 `sqlglot` 가드레일과 `check_answerable`로 안전한 사내 Text-to-SQL 에이전트 구축(PG+SQLite 3DB 로컬 Mock 실증). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- Cursor·Claude Desktop에 FastMCP(`:3003`)를 붙여 사내 RBAC 그대로 읽기 전용 용어집·SQL 분석 제공(OAuth 401 차단·88테스트 실증). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 웹 UI `/terms` 인증 워크플로와 Apache Ossie YAML(`0.3.0.dev0`) 입출력으로 벤더 중립적 시맨틱 거버넌스 유지(80.2 KB 내보내기 실증). [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Related

- [[lightrag]], [[graphiti]], [[cognee]], [[mcp]], [[agent-skills]], [[qmd]]. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
