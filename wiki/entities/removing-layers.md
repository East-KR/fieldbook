---
name: removing-layers
description: AI 코딩 에이전트가 추상화 계층 비용을 흡수하면서 다음 소프트웨어 혁신이 계층 추가가 아닌 제거에서 온다는 Sergey Tselovalnikov(serce.me, 2026-12-29) 에세이 해부와, 동일 실무 주문 관리 웹 API(10,000행 SQLite WAL)를 FastAPI+SQLAlchemy+Pydantic 대 Python 3.12 stdlib 대 Node.js 24 stdlib으로 구현·실측해 도출한 계층 제거·유지 4분면 의사결정 매트릭스를 정리한 개념 노드. 프레임워크·ORM·런타임 제거의 성능·메모리·콜드 스타트 실익과 보안·프로토콜·계약 부채의 경계를 판단할 때 읽는다.
aliases: ["Removing Layers", "계층 제거", "serce.me", "The next wave of software innovation will come from removing layers", "추상화 계층 제거", "Zero-Dependency API", "무의존성 API 벤치마크", "ORM 하이드레이션"]
metadata:
  type: concept
  repo: none
  homepage: https://serce.me/posts/2026-12-29-the-next-wave-of-software-innovation-will-come-from-removing-layers
  license: none
  tags: [AI, 에이전트, 성능, 보안 감사, 워크플로]
  status: tried
  last_verified: 2026-12-30
  sources: [2026-12-30-removing-layers]
---

## Current picture

- Sergey Tselovalnikov(`serce.me`, 2026-12-29)의 에세이 「The next wave of software innovation will come from removing layers」와 인용된 2026년 프로덕션 5대 사례(Redis PR `#14661` `-3,995/+600줄`, GitHub Copilot Node→Rust 80만+ 줄 128 PR, Discord Project Phoenix Electron→Rust/GPUI, Bazel `#32824` Project Skymetal Java→Rust, Amazon Science `mlkem-native` 형식 검증 어셈블리)를 1차 출처로 검증한 개념 노드다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- 동일 실무 주문 관리 웹 API(7개 엔드포인트·CRUD·필터/페이지네이션·입력 검증·10,000행 SQLite WAL)를 Apple M4 Pro 격리 환경에서 3개 스택으로 구현·실측한 결과, `FastAPI 0.170.5 + SQLAlchemy 2.1.10 + Pydantic 2.14.4`(196 SLOC, 21패키지, `.venv` 39.94 MB, 콜드 스타트 228.9 ms, 유휴 RSS 69.88 MB) 대비 `Python 3.12 stdlib`(309 SLOC, 0패키지, 61.1 ms, 유휴 RSS 22.50 MB)과 `Node.js 24 stdlib`(221 SLOC, 0패키지, 49.4 ms, 유휴 RSS 60.33 MB)은 콜드 스타트를 3.75~4.63배 줄이고 단일 조회 처리량을 7.04×(Py c=1)~17.34×(Node 24 c=16 43,642 req/s) 높였다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- 원문의 Spring Data JPA `.sumOf` 패턴을 재현한 ORM 하이드레이션(고객 42번 163건)은 c=16에서 `145.8 req/s`(p99 `216.575 ms`)로 붕괴했으며, 프레임워크 유지 + SQL `SUM` 우회만으로 `2,284.0 req/s`(15.7×), Python stdlib `8,342.4 req/s`(57.2×), Node 24 prepared statement `12,553.8 req/s`(86.1×)까지 단계별로 분해됐다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- v1→v2 기능·보안 변경(`tax_rate`·멀티테넌트·RBAC·동적 정렬)과 10종 보안·계약 프로브에서 무검증 제거(`Naive Stdlib`)는 SQLi 타 테넌트 유출·IDOR·Mass Assignment·`bool→int` 혼동·Fail-Open으로 0/10 붕괴했고, 강화 `Python stdlib`과 `FastAPI v2`는 각 9/10을 기록했다(강화 stdlib은 자동 OpenAPI 부재 및 초기 413 Keep-Alive EPIPE·TCP 백로그 5로 c=16 13건 드롭 노출; FastAPI는 `NaN` 재직렬화 이음새에서 HTTP 500 `ValueError` 크래시). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- 실측 결과를 토대로 성능·제어 실익 × 보안·프로토콜 폭발 반경 4분면 의사결정 매트릭스(즉시 제거·조건부 교체·협업 유지·절대 유지)를 정리했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]

다른 섹션: Essay thesis and 5 cases, Three-stack empirical benchmark, Change impact and 10 security probes, Decision matrix, Related.

## Essay thesis and 5 cases

- 데이비드 휠러의 간접 계층 정리("모든 문제는 간접 계층 추가로 풀린다… 간접 계층 과다 문제만 빼고")를 출발점으로, 추상화 계층은 코드량 절감과 이식성을 주지만 성능 세금과 최소공배수 기능 은닉을 강제하며 AI 에이전트가 저수준 구현 비용을 낮추며 트레이드오프 균형이 역전됐다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- `Redis PR #14661`(2026-04-15 병합, 19파일, `-3,995/+600줄`): C++ `fast_float` 서드파티 라이브러리를 순수 C 구현으로 교체해 C++ 빌드 의존성을 제거했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- `GitHub Copilot`: CLI·앱·SDK 공용 80만+ 줄 런타임을 Copilot 보조로 128 PR·14.5주 만에 Node.js/TypeScript에서 Rust로 프로덕션 이관했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- `Discord Project Phoenix`: 데스크톱 Electron·모바일 React Native 래퍼를 Rust + GPUI 네이티브 클라이언트로 전환했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- `Bazel Issue #32824 (Project Skymetal)`(2026-11-19): 대형 모노레포의 JVM 객체당 힙 오버헤드·GC 정지를 넘기 위해 Java 코어를 Rust로 점진 포팅하는 계획을 제안했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- `Amazon Science` (`mlkem-native`): 어셈블리 암호 프리미티브를 직접 작성하고 LLM 보조 기계어 자동 형식 검증으로 수년 걸리던 증명을 수일로 압축했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]

## Three-stack empirical benchmark

- 정적 비용 및 기동(10,000행 SQLite WAL, Apple M4 Pro): Stack A(`FastAPI 0.170.5 + SQLAlchemy 2.1.10 + Pydantic 2.14.4 + Uvicorn 0.58.0`) 4파일 196 SLOC · 21패키지 · `.venv` 28.84→39.94 MB · 콜드 스타트 228.9 ms · RSS 69.88→76.73 MB; Stack B1(`Python 3.12.13 stdlib`) 1파일 309 SLOC · 0패키지 · 0 MB · 61.1 ms(3.75×) · RSS 22.50→46.17 MB; Stack B2(`Node.js 24.16.0 stdlib`) 1파일 221 SLOC · 0패키지 · 0 MB · 49.4 ms(4.63×) · RSS 60.33→66.84 MB(V8 60 MB 바닥 확인). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- W1 단일 PK 조회(`GET /orders/42`): c=1에서 Stack A `1,978.8 req/s`(p50 `0.480 ms`) 대 B1 `13,923.1 req/s`(7.04×, `0.058 ms`) 대 B2 `8,775.3 req/s`(4.43×, `0.080 ms`); c=16에서 Stack A `2,516.3 req/s` 대 B1 `8,576.3 req/s`(GIL로 -38.4%, 1드롭) 대 B2 `43,642.1 req/s`(17.34×, `0.282 ms`, 0드롭). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- W2 필터·정렬 50행(`GET /orders?...`): 10,000행 SQLite 스캔(~0.8 ms)이 지배하면서 c=1 격차가 A `599.8` 대 B1 `1,013.6`(1.69×) 대 B2 `952.6`(1.59×)로 축소됐다(c=16은 A `283.6` 대 B1 `607.0` 7드롭 대 B2 `898.3` 3.17×). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- W3 고객 42번 결제 합계(163건, c=16): Stack A ORM 하이드레이션 `145.8 req/s`(p50 `112.203` / p99 `216.575 ms`) → Stack A SQL `SUM` `2,284.0 req/s`(15.7×) → B1 `8,342.4 req/s`(57.2×, 5드롭) → B2 `12,553.8 req/s`(86.1×, 0드롭). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- W4 검증 쓰기(`POST /orders`, c=1 WAL 커밋): A `706.4 req/s`(`1.330 / 2.931 ms`) 대 B1 `3,910.0 req/s`(5.54×, `0.204 / 1.048 ms`) 대 B2 `1,291.0 req/s`(1.83×, `0.329 / 8.530 ms`). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- Python `ThreadingHTTPServer`는 기본 `socketserver.TCPServer.request_queue_size = 5`로 인해 c=16 부하에서 총 13건(W1 1 · W2 7 · W3 5)의 연결 드롭을 낸 반면 `uvloop`(Uvicorn)과 `libuv`(Node 24)는 전 구간 0건 에러를 기록했다. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]

## Change impact and 10 security probes

- v1→v2 변경(`tax_rate`/`tax_cents`, `tenant_id`, RBAC `X-Role`, 동적 `sort_by`/`sort_dir`, 64 KB 본문 제한) diff 실측: Stack A는 4파일(`models.py`, `schemas.py`, `security.py`, `main.py`) `+92/-50`(총 142줄) 수정에 OpenAPI 3.1 자동 동기화, Stack B1은 1파일(`server.py`) `+91/-36`(총 127줄, -10.6%) 수정에 4개 핸들러 수동 인증·테넌트 필터 삽입. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- 10종 보안·계약 프로브(`127.0.0.1:18811~18813`): Stack A v2 `9/10 PASS`(실패: `P06_json_nan`에서 Starlette `json.loads`와 FastAPI `RequestValidationError` 응답기의 `allow_nan=False` 이음새 충돌로 HTTP 500 `ValueError: Out of range float values are not JSON compliant: nan`), 강화 Stack B1 v2 `9/10 PASS`(실패: `P10` 자동 OpenAPI 없음; 초기 413 응답에서 `self.close_connection = True` 누락 시 후속 Keep-Alive `write EPIPE` 오염 확인 후 수정), 무검증 Stack B1 Naive `0/10 PASS`(SQLi `' OR 1=1 --` 타 테넌트 유출, IDOR 유출, PATCH `tenant_id=2` 탈취, Python `isinstance(True, int)`로 `total_cents: true`→`1` 저장, Fail-Open 인증, 소켓 드롭). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]

## Decision matrix

- Zone 1 즉시 제거·인라인(고실익·저위험): 단일 기능 서드파티 유틸(Redis `fast_float`형), 읽기·집계 핫패스 ORM 하이드레이션(SQL 직결), 서버리스·CLI·단순 내부 데몬. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- Zone 2 조건부 교체(고실익·고위험, 결정적·형식 검증 필수): 대형 CLI·데스크톱·빌드 엔진의 런타임 교체(Copilot·Discord·Bazel), 10종 보안 프로브·계약 CI를 갖춘 무의존성 멀티테넌트 API, 기계어 형식 검증이 결합된 암호화 어셈블리(`mlkem-native`). [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- Zone 3 협업·계약 표준 유지(저실익·저~중위험): 다인 팀 공개 CRUD의 OpenAPI/JSON Schema 계약 생성, DB 마이그레이션 관리, SQLite/DB 스캔이 지배하는 DB 바운드 경로. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]
- Zone 4 절대 유지(저실익·치명적 위험): TLS/암호화/인증 프로토콜, 프로덕션 HTTP/2·3 파서와 C/Rust 이벤트 루프(`libuv`·`uvloop`·`hyper`), ACID DB 엔진(SQLite·PostgreSQL), OS 커널 추상화. [source: 2026-12-30-removing-layers | as-of: 2026-12-30]

## Related

- [[endings-and-beginnings]] — AI 에이전트 시대 검증 루프 병목 이동과 L1~L4 결정적 게이트·L5 인간 책임 경계(5L-VQF).
- [[fastapi-native-mcp]] — FastAPI `app.mcp()` 96줄 통합과 추상화 경계(FastAPI `Depends`↔`_MCPRoute`)에서 발생하는 인증 우회 실증.
- [[pleasant]] — GPU 병렬 JSON 파싱에서 추상화 오버헤드(`QuoteTransition` 12B→1B `u8`) 제거로 4.05× 가속을 실증한 사례.
- [[gpui-kit]] — Discord Project Phoenix가 Electron 대신 채택한 Zed GPUI 네이티브 렌더링 계층 관련 노드.
