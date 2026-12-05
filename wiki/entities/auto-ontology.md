---
name: auto-ontology
description: Auto Ontology의 모델 없는 부분 실행. 수동 정의·SQL 근거·집계 단위·스키마 변경과 타입/실행 검사의 경계를 볼 때 읽는다.
aliases: [NVIDIA Auto Ontology, NVIDIA/auto-ontology, Auto Ontology]
metadata:
  type: tool
  repo: NVIDIA/auto-ontology
  homepage: https://github.com/NVIDIA/auto-ontology
  license: Apache-2.0
  tags: [AI, 지식 그래프, 문서 검색]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-auto-ontology]
  goals: [llm-app]
  use_when: "수동 지표 정의와 원본·SQL·카탈로그 근거를 작은 입력에서 대조할 때."
  avoid_when: "이 부분 모듈 관측만으로 자동 온톨로지/SQL 생성·자연어 답변·서버 가져오기·운영을 보장해야 할 때."
  install_risk: medium
  cost: "부분 wheel14개·venv108820KiB·소스31800KiB; 모델/API0회·서비스0"
  evidence: one-run
---

## Current picture

- 읽은 SHA `d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755`, pyproject1.4.0/Apache-2.0다. CPython3.13.14·SQLite3.53.1·macOS arm64에서 부분 소스를 실행했다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 실제 `AutoOntologyModelDocument`, `Schema`, `extract_tables_and_columns`, `parse_query_slim`을 호출했다. 수동 정의·SQL이며 실제 숫자 질의는 별도 자작 SQLite 대조다. 제품 전체 설치/생성/추론/서버가 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 자작 고객2+주문3+환불3행에서 규칙의 기대값은 North9000/South7000=16000이다. 직접 환불 조인은21000/7000=28000, 두 SQL의 실제 간선은 모두13개·같은 조인 끝점이었다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 스키마 v2의 옛 SQL은 SQLite 실패, 수동 매핑은9000/7000이다. 일부 테이블을 알아본 parser true는 SQL 실행 가능성 보증이 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Verdict

- (판정) 조건부: 정의·SQL 근거를 로컬에서 점검하는 재료로 살펴볼 만하다. 전체 생성·검색·답변·인증·Postgres 가져오기·경로 추론·운영은 미검증이다. [[cautions-medium-2]] 499번을 본다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## How to run

- `site/examples/auto-ontology-replay/README.md`의 SHA를 새 분석 clone에 고정하고 Python3.13 venv에 공개 requirements14개를 `uv pip install --only-binary :all:`로 설치한다. full server dependency 설치가 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- `python -I replay.py --repo repos/auto-ontology --out work/auto-ontology/repro-new`는 빈 output·가짜 HOME/TMPDIR·credential 없는 child에서 소스를 명시적으로 import한다. Python socket attempts0은 OS 네트워크 감사가 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- `verify.py`는 보존 출력, `--run PATH`는 새 결과의 기대 숫자·간선·refs·타입·오류를 검사한다. 데이터 생성 코드와 YAML/SQL/JSON/원본 stdout을 공개했다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Observed metric and evidence

- 수동 Net Sales 정의는 paid 주문 gross에서 주문별 환불 합계를 뺀다. all-order25000/paid-only20000/fanout28000/correct16000이었다. 실제 통화 보고나 일반 질의 정확도가 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 정상 SQL과 fanout SQL은 테이블3+열8+조인2=13개의 인메모리 간선이다. CTE의 r도 refunds로 따라가며 `refs`에 질의 ID와 조인 조건이 남았다. 간선·연결은 집계 grain의 정답 보장이 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- orders→transactions, customer_id→buyer_id, status→state, 주문 amount_cents→gross_minor, 환불 amount_cents→refunded_minor를 직접 매핑해 같은9000/7000을 얻었다. 자동 조정은 실행하지 않았다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- unknown column과 stale schema SQL의 recognized-table은 true였으나 SQLite는 실제 오류였다. unknown table은false, malformed SQL은SQLSyntaxError였다. 낮은 catalog parser의 목적과 전체 실행 validator를 구분한다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Typed model and search boundaries

- 모델 타입은 정상2terms/missing term id는Field required였다. dangling represents는허용되고 misspelled semanticLayer root는무시되어0terms였다. Pydantic 모양 검사이며 전체 DAL import의 ID/경로/transaction 검사 결론이 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 자작 SQLite LIKE에서 net sales는term-net, ad spend는0개다. 제품 semantic retrieval/check_answerable을 시험하지 않았고 no-hit는 답변 불가의 증거가 아니다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- 고정된 단일 원본·계산·질문은 직접 SQL과 작은 문자열 검색으로 충분했다. 여러 정의 재사용의 이득은 모델/도메인 정답을 포함한 별도 평가가 필요하다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]

## Dependencies and privacy

- 부분 실행은 source 수정·full package build·Docker·Make deploy·선택 Kumo·전역 설정 없이14개 wheel로 수행했다. OS 격리 같은 별도 보장은 시험하지 않았다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- (문서) 전체 quickstart는 모델 키와 Postgres 서비스가 필요하다. 설정 모델에 스키마·샘플/질의 문맥을 보내는 단계와 Compose host ports가 있으므로 실제 도입 때 데이터·자격 증명·노출을 점검한다. 이번에는 모델·서비스0회다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
- (문서) 공식 초안 생성 뒤 전문가 편집·인증과 [[mcp]] 제공이 있다. 수동 정의를 제품 인증 또는 자동 발견 성과로 표시하지 않는다. 제3자 의존성 라이선스는 루트 Apache-2.0과 별도다. [source: 2026-12-06-auto-ontology | as-of: 2026-12-06]
