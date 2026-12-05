---
name: 2026-12-06-auto-ontology
description: "원문 글: Auto Ontology 숫자의 근거를 잇기. 합성 판매 데이터로 살펴본 정의·SQL·근거 연결의 경계"
metadata:
  type: "article"
  title: "Auto Ontology 숫자의 근거를 잇기"
  date: "2026-12-06"
  repo: "NVIDIA/auto-ontology"
  tags: ["AI", "지식 그래프", "문서 검색"]
  reading_minutes: 11
  byline: "github.com/NVIDIA/auto-ontology 읽는 데 11분 1.4.0 source · Python 3.13.14"
  human_page: "../../site/2026-12-06-auto-ontology.html"
---

# Auto Ontology 숫자의 근거를 잇기

합성 판매 데이터로 살펴본 정의·SQL·근거 연결의 경계

## 요약

직접 쓴 8행·정의·SQL로 실제 모델 타입과 SQL 분석 코드를 실행했어요. 자동 생성·자연어 답변과 서버는 미검증이에요.

**판정: 정의·근거·숫자를 함께 봐요** 로컬 소스의 부분 실행까지 확인했어요. 연결 근거와 올바른 집계를 구분했으며 전체 제품이나 모델 품질 판정은 보류해요.

### 어떻게 동작하나요

1. **수동 정의**: Net Sales 규칙
2. **실제 분석기**: SQL→테이블·열
3. **별도 SQLite**: 원본 8행 질의
4. **기대값 대조**: 의미·오류·변경

### 매출의 뜻을 먼저 고정했어요

Auto Ontology는 데이터의 이름과 위치뿐 아니라 개념의 뜻·관계·계산식·근거를 재사용하려는 도구예요. 공식 흐름에서는 스키마와 질의 이력으로 초안을 만들고 전문가가 손봐요. 자연어 질문에는 정의를 찾고 모델이 SQL을 만드는 단계가 있어요. 이번에는 그 전체 흐름을 실행하지 않고 모델 없이 쓸 수 있는 소스 모듈을 확인했어요.

과제는 자작 고객 2행·주문 3행·환불 3행이에요. Paid Order와 Net Sales를 직접 정의했어요. Net Sales는 paid 주문 총액에서 주문별로 묶은 환불을 뺀 값으로 골랐어요. 숫자는 합성 정수 최소 화폐 단위이며 실제 통화나 운영 매출 자료는 아니에요. 도구가 업무 정의를 자동 발견한 성과로 읽으면 안 돼요.

실제 실행은 1.4.0 소스의 모델 타입·카탈로그 Schema·SQL 추출·인메모리 간선 생성이에요. SQL은 직접 썼고 결과는 별도 SQLite에서 대조했어요. 제품의 Postgres 저장·가져오기·모델 생성·자연어 답변·검색·인증·MCP는 실행하지 않았어요. 어떤 낮은 층을 확인했는지 먼저 밝혀야 뒤의 관측을 전체 제품 평가로 확대하지 않을 수 있어요.

1. **의미 계층**: 개념과 데이터 위치
2. **관계·계산**: 조인과 정의 SQL
3. **전문가 검토**: 문서상 전체 흐름
4. **이번 범위**: 수동 정의·부분 모듈

### 정의가 달라지면 같은 8행도 달라져요

North에는 paid 주문12000과 cancelled 주문5000이 있고 South에는 paid 주문8000이 있어요. 환불은 North2000+1000, South1000이에요. 정한 정의로 손계산하면 North9000·South7000, 총16000이에요. 이 기대값을 먼저 둔 뒤 SQL을 검사했어요. 취소와 환불의 의미를 정하지 않고 매출이라는 이름만 붙이면 정답 기준도 달라져요.

모든 주문을 더하면25000이고 paid 금액만 더하면20000이었어요. 환불 행을 바로 조인해 주문 총액에서 빼면 North21000·South7000, 총28000이 나왔어요. 한 주문에 환불 두 행이 있어 총액이 두 번 들어간 결과예요. 환불을 주문별로 먼저 묶는 CTE를 쓰니9000과7000으로 기대값에 맞았어요.

이것은 직접 쓴 정리된 SQL과 잘못된 집계 SQL의 비교예요. 모델이 중복 집계를 찾아 고치거나 제품의 자동 검증이 거부한 장면은 아니에요. 입력이 작고 규칙이 고정돼 있어 직접 SQL과 손계산만으로 대조할 수 있었어요. 한 사례를 모든 매출 정의나 데이터베이스 질의 정확도로 일반화하지 않아요.

*[그림] 직접 쓴 SQL의 실제 SQLite 결과예요. 모델이 만든 답변을 캡처한 화면은 아니에요.*

### 근거 간선은 같아도 숫자는 달랐어요

실제 Schema에 테이블과 열을 올리고 SQL 분석 함수를 불렀어요. 올바른 SQL과 중복 집계 SQL 모두 테이블 간선3개·열 간선8개·조인 간선2개로 총13개였어요. CTE의 별칭도 원본 refunds까지 따라갔어요. 두 질의가 참조하는 조인 끝점은 같았고 어느 원본 열이 연결되는지 확인할 수 있었어요.

조인 간선의 refs에는 질의 ID와 customers.id = orders.customer\_id 같은 연결 식이 남았어요. 근거 SQL로 돌아가는 데 쓰일 자료예요. 그러나 같은 연결을 쓴 두 SQL의 합계는16000과28000으로 달랐어요. 연결이 있다는 사실만으로 환불을 어떤 단위로 묶었는지까지 옳다고 볼 수는 없었어요.

이번 함수는 질의 이력을 카탈로그 근거로 분석하는 낮은 층이에요. 전체 질의 검증 루프가 집계 오류를 놓쳤다는 시험은 아니에요. 정의·SQL·원본 행·기대값을 함께 두는 편이 결과를 설명하기 좋았어요. 근거를 따라갈 수 있다는 것과 계산이 정의에 맞는다는 판단을 나눠 기록해야 어디까지 확인했는지 보이더라고요.

*[그림] 실제 parse\_query\_slim의 인메모리 간선과 refs예요. 그래프 저장·경로 추론은 실행하지 않았어요.*

### 스키마가 바뀌면 예전 SQL은 실패했어요

두 번째 DB에서는 orders를 transactions로, customer\_id를 buyer\_id로, status를 state로 바꿨어요. 주문 금액은 gross\_minor, 환불 금액은 refunded\_minor가 됐어요. 이전 SQL은 no such table: orders로 실패했어요. 새 이름에 맞게 직접 수정한 정의 문서와 SQL은 다시 North9000·South7000을 반환했어요.

분석기의 recognized-table 결과는 예전 SQL에도 true였어요. customers와 refunds처럼 알아보는 테이블이 일부 남아 있었거든요. 없는 gross\_minor 열을 옛 orders에서 읽는 입력도 true였지만 SQLite는 no such column 오류였어요. 이 Boolean은 알려진 테이블을 하나 이상 찾았다는 뜻이며 전체 SQL 실행 가능성이나 집계 정확도의 보증이 아니에요.

수동 매핑의 효과를 확인한 것이므로 제품의 자동 조정·자동 복구 성과는 아니에요. 이름이 달라지면 정의의 열 ID와 SQL도 함께 점검해야 했어요. 원본 구조가 바뀌어도 저장된 정의가 알아서 맞아진다고 가정하면 오래된 참조를 놓칠 수 있겠어요. 여러 시스템의 통합 정확도는 별도 실행이 필요한 구간이에요.

*[그림] 같은 값을 다른 테이블·열 이름에 넣고 실제 오류와 수동 매핑 결과를 비교했어요.*

### 타입 검사와 의미 무결성도 달랐어요

정상 문서는 용어2개를 읽고 용어 id를 빼면 Field required로 거부했어요. 반면 represents에 없는 ID를 줘도 이 타입 생성은 통과했어요. 최상위 semantic\_layer를 semanticLayer로 쓰면 그 키가 무시돼 용어0개가 됐어요. 타입 모양과 기본값만 검사하는 경계라 입력 오류를 모두 잡는다고 생각하면 안 됐어요.

전체 모델 가져오기는 별도 DAL에서 카탈로그 ID·경로 충돌과 트랜잭션을 다뤄요. 이번에는 그 저장 경로를 실행하지 않았어요. 그래서 없는 참조가 전체 API에서도 허용된다는 결론을 내리지 않아요. 잘못된 SQL 문법은 실제 SQLSyntaxError와 SQLite syntax error로 확인했어요. 문법·열 이름·관계 참조·계산 의미는 서로 다른 실패예요.

설명을 찾는 작은 비교도 했어요. 자작 용어 두 개를 일반 SQLite LIKE로 검색하면 net sales는 term-net을 찾고 ad spend는0개였어요. 제품의 의미 검색이나 check\_answerable을 돌린 결과는 아니에요. 이름을 아는 작은 목록에서는 일반 검색으로도 충분했지만 검색0개가 데이터 전체의 답변 불가를 증명하지는 않아요.

*[그림] 실제 Pydantic 문서 생성과 자작 일반 검색의 결과예요. 전체 가져오기 API의 관측은 아니에요.*

### 고정 질문은 직접 SQL로도 충분했어요

하나의 원본과 반복하는 질문, 검토된 계산식이 있다면 이번 과제는 직접 SQL로 끝나요. 여러 시스템에서 같은 용어가 다른 뜻이고 정의를 팀·에이전트가 반복해서 써야 한다면 의미 계층을 검토할 이유가 생겨요. 그 이득은 별도의 도메인 질문과 정답 평가로 확인해야 해요. 이번 부분 실행만으로 호출 비용이나 답변 품질 개선을 주장하지 않아요.

Python3.13.14·SQLite3.53.1·macOS arm64에서 실행했어요. source SHA를 고정하고 부분 모듈에 필요한14개 wheel만 venv에 설치했어요. 전체 서버 설치·배포 명령·선택 Kumo·전역 설정은 건너뛰었어요. 가짜 HOME과 Python 소켓 거부는 실험 드라이버의 선택이며 제품의 OS 격리 보장은 아니에요.

조건부로 검토할 만한 의미 계층 도구라고 판단하되 실행 판정은 부분 검증으로 남겨요. 모델 호출·새 키·결제는0이에요. 공개 재현 자료에서 정의·입력·SQL·출력을 함께 읽고 작은 기대값부터 다시 확인할 수 있어요. 그다음 자동 생성과 서비스 연결을 평가할 때도 같은 기준을 유지하는 데 도움이 되겠어요.

**이번에 실제로 한 일**

- 수동 정의와 기대값 고정
- 실제 SQL 분석과 근거 refs
- 직접 SQLite·LIKE 대조

**다음에 검증할 전체 흐름**

- 모델의 자동 정의·SQL 생성
- 전문가 인증·Postgres 가져오기
- 검색 품질·답변 정확도·운영

### 써 보니

**된 것**

- 수동 모델 타입·실제 SQL 분석
- 집계 단위·스키마 변경·오류 비교
- 정의·원본·질의·refs 공개

**안 된 것 · 아쉬운 것**

- 모델 자동 생성과 자연어 답변
- Postgres 가져오기·제품 검색·인증
- 답변 품질·운영·격리 평가

### 어디에 써먹을 수 있을까

- **지표 정의와 SQL을 리뷰할 때** [해 봤어요]: 해 봤어요. 수동 Net Sales 정의·원본 8행·기대값을 고정하고 중복 집계 SQL과 비교했어요. 제품의 자동 SQL 검증 성과는 아니에요.
- **질의의 근거 연결을 확인할 때** [해 봤어요]: 해 봤어요. 실제 분석기의 테이블·열·조인 간선과 refs를 읽었어요. 연결이 있다는 사실만으로 계산 의미를 보장하지는 않아요.
- **스키마 변경 전에 점검할 때** [일부만 해 봤어요]: 일부만 해 봤어요. 바뀐 이름에서 옛 SQL의 실패와 수동 매핑 후 같은 결과를 확인했어요. 자동 조정·서버 반영은 미검증이에요.
- **여러 팀의 용어를 맞출 때** [아이디어]: 아이디어예요. 정의와 근거 SQL을 함께 검토하는 흐름을 설계할 수 있겠어요. 자동 생성·전문가 인증·모델 답변 품질은 다음 실험이 필요해요.

### 설치 전에 알아 둘 것

- [중간] 전체 서비스는 설정한 모델에 스키마·샘플 문맥을 보내는 단계가 있어요. Compose 포트·자격 증명은 별도 확인해야 해요. 이번에는 실행하지 않았어요.

### 바로 시작하려면

공개 README의 고정 소스·Python3.13·부분 의존성 설치부터 따르세요. 새 빈 출력 폴더만 사용해요.

```
work/auto-ontology/venv/bin/python -I site/examples/auto-ontology-replay/replay.py --repo repos/auto-ontology --out work/auto-ontology/repro-new
python3 -I site/examples/auto-ontology-replay/verify.py --run work/auto-ontology/repro-new
```

**세 줄 요약**

- Auto Ontology는 데이터의 이름·관계·계산 정의를 에이전트가 재사용하도록 정리하는 도구예요. 1.4.0 소스의 모델 타입과 인메모리 SQL 분석 코드를 실제 실행했어요.
- 자작 8행에서 순매출은 16,000이지만 환불을 바로 조인한 SQL은 28,000이었어요. 두 질의의 연결 근거는 같아도 집계 의미는 달랐어요.
- 모델 호출과 서비스 실행은 0회예요. 수동 정의·SQL 분석과 별도 SQLite 대조까지 확인했으며 자동 생성·자연어 답변·검색 품질·서버 가져오기는 미검증이에요.

이 글은 제품 전체 사용기가 아닌 부분 실행 기록이에요. 실제 AutoOntologyModelDocument·Schema·extract\_tables\_and\_columns·parse\_query\_slim을 호출했어요. SQL과 정의는 직접 썼고 데이터 질의는 별도 SQLite에서 실행했어요. 제품의 Postgres 저장층·자동 온톨로지 생성·모델 질의·인증·MCP는 실행하지 않았어요.

## 같은 매출이라고 불러도 숫자는 달라요

매출을 묻는 화면에서 테이블 이름만 알아서는 답이 정해지지 않아요. 취소 주문을 넣을지, 환불을 언제 뺄지, 한 주문에 환불이 여러 번 생기면 어떻게 묶을지부터 정해야 하죠. NVIDIA Auto Ontology를 보면서 이 계산의 뜻과 원본 데이터 사이를 실제 코드가 어떻게 연결하는지 궁금했어요.

거대한 업무 DB 대신 작은 판매 데이터를 직접 썼어요. 고객 2행·주문 3행·환불 3행이고 개인정보는 없어요. 정답도 손으로 셀 수 있게 정수 최소 화폐 단위로만 계산했죠. 실제 통화의 매출 보고나 여러 데이터셋의 정확도 평가로 확대하지 않는 실험이에요.

## 정의를 먼저 정리하고 모델이 참고해요

공식 [README](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md)에서 온톨로지는 비즈니스 개념과 데이터의 위치·관계·계산식·근거를 잇는 의미 계층이에요. 스키마와 질의 이력 등으로 초안을 만들고 전문가가 손보고 인증하는 흐름을 설명해요. 자연어 질의에서는 정의와 조인 경로를 찾은 뒤 모델이 SQL을 만들고 검사하는 구조예요. 여기서 자동 초안과 전문가의 계산 판단은 다른 단계예요.

이번에 실행한 그래프는 SQL과 테이블·열의 근거 연결이에요. 모델이 새로운 관계를 추론하거나 자연어 질문에 답한 결과는 아니에요. 모델 없이 실행할 수 있는 부분을 골라 수동 온톨로지 문서와 실제 SQL 분석 함수를 연결했어요. 그다음 같은 SQL을 별도 SQLite에 실행해 숫자를 대조했어요.

## 설치는 작은 소스 실행 경로로 줄였어요

공식 빠른 시작은 모델 키와 Docker Compose의 Postgres·웹·백엔드 서비스를 요구해요. 이번에는 키를 만들거나 계정을 연결하지 않았어요. root pyproject의 Hatchling 빌드 설정과 Makefile·Dockerfile을 읽고 배포·로그인·전역 설치는 실행하지 않았어요. 전체 패키지에는 여러 DB 커넥터와 선택적인 Kumo 의존성도 있지만 이 경로에서는 설치하지 않았어요.

Python 요구는 3.12 이상·3.14 미만이에요. 기본 Python 3.14 대신 이미 설치돼 있던 CPython 3.13.14로 작업 폴더의 venv를 썼어요. 고정 소스의 uv.lock에서 부분 모듈에 필요한 버전을 골라 14개 wheel만 설치했어요. 소스를 sys.path에 명시해 불러왔으며 전체 서버 패키지를 설치했다고 적지는 않아요.

```
uv venv --python 3.13 work/auto-ontology/venv
uv pip install --python work/auto-ontology/venv/bin/python --only-binary :all: \
  -r site/examples/auto-ontology-replay/requirements.txt
work/auto-ontology/venv/bin/python -I site/examples/auto-ontology-replay/replay.py \
  --repo repos/auto-ontology --out work/auto-ontology/repro-new
```

실행기는 빈 출력 폴더를 만들고 가짜 HOME·TMPDIR에서 자격 증명 변수를 빼고 다시 시작해요. 기존 설정을 읽지 않도록 했고 Python 소켓 연결도 거부하며 기록했어요. 관측된 연결 시도는 0회였어요. 이것은 실험 드라이버의 제한이며 OS 격리나 전체 제품의 네트워크 감사는 아니에요.

## 두 개념과 하나의 계산 정의를 썼어요

모델 문서에 Paid Order와 Net Sales 두 용어를 넣었어요. Paid Order는 status가 paid인 주문이고 취소 주문은 제외해요. Net Sales는 그 주문의 총액에서 주문별 환불 합계를 뺀 값으로 정했어요. 용어는 테이블 ID를 represents로 참조하고 manual SQL attribute는 term-net 아래 계산 SQL과 열 ID를 담아요. 자동 생성이나 제품 인증 상태를 얻은 것은 아니에요.

```
semantic_layer:
  terms:
    - id: term-net
      name: Net Sales
      description: Paid order gross minus refunds aggregated per order; integer minor units.
      represents: [t-orders, t-refunds]
  sql_attributes:
    manual:
      - id: metric-net
        term_id: term-net
        name: Net Sales by Region
        sql_column_is: [c-orders-amount_cents]
        # 전체 SQL은 공개 ontology-v1.yaml에 있어요.
```

| 원본 | 행 | 금액 최소 단위 |
| --- | --- | --- |
| customers | 1 North / 2 South | 해당 없음 |
| orders | 10 North paid / 11 North cancelled / 12 South paid | 12000 / 5000 / 8000 |
| refunds | order10의 환불 2개 / order12의 환불 1개 | 2000+1000 / 1000 |

정한 규칙으로 직접 계산하면 North는 12,000−3,000인 9,000이고 South는 8,000−1,000인 7,000이에요. 총 16,000이 기대값이에요. 이 기대값을 먼저 고정해 두고 SQL 결과를 검사했어요. 예쁜 그래프나 그럴듯한 설명보다 계산 정의에 맞는지 확인할 기준이 필요했거든요.

## 같은 8행을 네 가지 SQL로 봤어요

모든 주문 금액을 더하면 25,000이고 paid 주문만 더하면 20,000이에요. 둘 다 이번 Net Sales 정의의 답은 아니에요. 환불 테이블을 바로 조인하고 주문 총액에서 각 환불을 빼면 North 21,000·South 7,000으로 총 28,000이 됐어요. North의 주문 총액 12,000이 환불 두 행 때문에 두 번 들어간 거예요.

환불을 주문별로 먼저 묶는 CTE로 바꾸니 기대한 9,000과 7,000이 나왔어요. 이 SQL도 직접 쓴 고정 입력이에요. Auto Ontology의 모델이 오류를 발견하거나 고쳐 준 결과로 읽으면 안 돼요. 같은 숫자 자료에서 집계 단위가 달라지는 문제를 손으로 고친 비교예요.

```
WITH r AS (SELECT order_id, SUM(amount_cents) AS refund_cents FROM refunds GROUP BY order_id)
SELECT c.region, SUM(o.amount_cents - COALESCE(r.refund_cents,0)) AS net_cents
FROM orders o JOIN customers c ON o.customer_id=c.id
LEFT JOIN r ON r.order_id=o.id WHERE o.status='paid'
GROUP BY c.region ORDER BY c.region
```

*실행 결과*

```
correct      → North 9000 / South 7000 / total 16000
naive_all    → total 25000
paid_only    → total 20000
fanout       → North 21000 / South 7000 / total 28000
```

*[그림] 직접 쓴 8행과 SQL을 SQLite에서 질의한 실제 결과예요. 제품이 생성한 답변 화면은 아니에요.*

## 근거 연결은 같아도 집계 뜻은 달랐어요

실제 카탈로그 Schema를 만들고 extract\_tables\_and\_columns와 parse\_query\_slim에 두 SQL을 넣었어요. 올바른 SQL과 중복 집계 SQL 모두 테이블 연결 3개·열 연결 8개·조인 연결 2개, 총 13개의 인메모리 간선이 생겼어요. CTE의 r도 원본 refunds로 따라갔고 조인 끝점 두 쌍은 같더라고요.

*실행 결과*

```
c-customers-id → c-orders-customer_id
refs: query-correct|customers.id = orders.customer_id
c-orders-id → c-refunds-order_id
refs: query-correct|orders.id = refunds.order_id
```

*[그림] 실제 SQL 분석 코드가 만든 인메모리 연결과 refs예요. Postgres에 저장하거나 그래프 경로 추론을 실행하지는 않았어요.*

refs에는 어느 질의에서 어떤 연결을 봤는지 남아요. 그래서 근거 SQL로 돌아가는 데는 도움이 돼요. 다만 같은 연결이 있는 두 질의의 숫자가 16,000과 28,000으로 달랐어요. 연결만 보고 환불의 집계 단위까지 옳다고 판단할 수는 없더라고요. 정의·SQL·원본 행·기대값을 함께 봐야 했어요.

이 결과를 제품 전체 SQL 검증이 집계 오류를 놓친다고 해석하지는 않아요. 여기서 호출한 함수는 질의 이력을 카탈로그 근거로 분석하는 낮은 층이에요. 자연어 질의의 검색·실행 검증·수정 루프는 돌리지 않았어요. 어떤 함수의 어떤 보장을 시험했는지까지 기록해야 결과가 커지지 않아요.

## 스키마를 바꾸면 수동 매핑도 바뀌어요

두 번째 DB는 같은 값을 다른 이름으로 저장했어요. orders는 transactions, customer\_id는 buyer\_id, status는 state가 됐어요. 주문 금액은 gross\_minor이고 환불 금액은 refunded\_minor예요. 예전 SQL은 no such table: orders로 실패했어요. 새 이름에 맞춰 직접 수정한 모델 문서와 SQL은 다시 9,000·7,000을 반환했어요.

실제 parse\_query\_slim은 예전 SQL에도 true를 돌려줬어요. 여전히 customers와 refunds를 알아봤기 때문이에요. 없는 열을 orders에서 읽는 다른 입력도 테이블을 알아봐 true였지만 SQLite는 no such column: o.gross\_minor로 거부했어요. 함수의 반환값은 하나 이상의 알려진 테이블을 찾았다는 뜻이며 SQL 전체의 실행 가능성 판정은 아니에요.

| 입력 | 알려진 테이블 하나 이상 | 별도 SQLite 결과 |
| --- | --- | --- |
| 기존 SQL·v1 | true | North9000 / South7000 |
| 없는 열·v1 | true | no such column: o.gross\_minor |
| 없는 테이블 | false | no such table: ad\_spend |
| 기존 SQL·v2 | true | no such table: orders |
| 수동 매핑 SQL·v2 | true | North9000 / South7000 |

*[그림] 동일 값을 다른 스키마로 옮긴 실제 출력이에요. 자동 매핑·자동 복구가 성공한 사례는 아니에요.*

원본 이름이 바뀌면 정의의 열 ID와 SQL도 함께 점검해야 해요. 모델 문서가 저장돼 있다는 것만으로 오래된 참조가 자동으로 고쳐지지는 않았어요. 이번에는 수동 매핑을 대조했으므로 제품의 자동 조정 품질이나 서로 다른 시스템 통합 정확도는 판정하지 않아요.

## 문서 모양과 의미 검사를 나눴어요

AutoOntologyModelDocument에 정상 문서를 넣으면 용어 2개를 읽었어요. 용어 id를 빼면 semantic\_layer.terms[0].id에서 Field required였어요. 반면 represents에 존재하지 않는 t-not-present를 넣어도 이 타입 생성은 통과했어요. 최상위 semantic\_layer를 semanticLayer로 잘못 쓰면 해당 키가 무시돼 오류 없이 용어 0개가 됐고요.

*[그림] 실제 문서 타입 생성과 자작 일반 검색 결과예요. 전체 가져오기 API의 무결성 검증 결과는 아니에요.*

이는 Pydantic 모델의 모양 검사와 기본값 동작이에요. 실제 모델 가져오기는 [별도 DAL 코드](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/auto_ontology/dal/model_interchange.py)에서 카탈로그 ID와 경로의 충돌을 검사해요. 이번에는 그 저장 트랜잭션을 실행하지 않았으므로 잘못된 참조가 전체 API에서도 허용된다고 말하지 않아요. 로컬 문서 검사만으로 의미 무결성까지 확인했다고 착각하기 쉬운 경계였어요.

SQL 문법도 따로 봤어요. SELECT ( FROM orders는 실제 분석기에서 SQLSyntaxError이고 SQLite에서도 FROM 부근 syntax error였어요. 문법 오류·모르는 테이블·모르는 열·정의와 다른 집계는 서로 다른 실패였어요. 한 개의 성공 플래그로 합치면 무엇을 다시 고쳐야 하는지 알기 어려워요.

## 직접 SQL이나 일반 검색이면 충분한 때

이번 고정 질문의 숫자를 얻는 일은 직접 SQL로 끝났어요. 정답 규칙과 한 데이터 원본이 정해져 있고 질문도 반복된다면 모델 기반 의미 계층을 추가할 이유가 약해요. 이 실험이 보여 준 것도 SQL 결과와 손계산의 일치예요. 온톨로지가 답변 정확도나 호출 비용을 개선했다는 실측은 아니에요.

설명 찾기도 작은 기준을 뒀어요. 자작 용어 두 개를 SQLite 문자열 LIKE로 검색하면 net sales는 term-net 하나를 찾고 ad spend는 0개였어요. 제품의 의미 검색이나 check\_answerable을 실행한 것은 아니에요. 용어 이름을 아는 사람이 작은 목록에서 정의를 찾는 일에는 이 정도 일반 검색으로도 충분했어요. 검색 0개를 데이터 전체의 답변 불가로 단정할 수는 없고요.

여러 시스템에서 같은 말이 다른 계산을 뜻하고 정의를 팀과 에이전트가 반복해서 써야 한다면 의미 계층을 검토할 이유가 생겨요. 다만 그 이득은 모델·카탈로그·도메인 질문을 연결한 별도 평가로 확인해야 해요. 이번 8행의 성공을 일반적인 질의 정확도·검색 재현율·운영 성능으로 바꾸지는 않아요.

## 어디에 써먹을 수 있을까요

### 지표 정의와 SQL을 리뷰할 때

해 봤어요. 수동 Net Sales 정의·원본 8행·기대값을 고정하고 중복 집계 SQL과 비교했어요. 제품의 자동 SQL 검증 성과는 아니에요.

### 질의의 근거 연결을 확인할 때

해 봤어요. 실제 분석기의 테이블·열·조인 간선과 refs를 읽었어요. 연결이 있다는 사실만으로 계산 의미를 보장하지는 않아요.

### 스키마 변경 전에 점검할 때

일부만 해 봤어요. 바뀐 이름에서 옛 SQL의 실패와 수동 매핑 후 같은 결과를 확인했어요. 자동 조정·서버 반영은 미검증이에요.

### 여러 팀의 용어를 맞출 때

아이디어예요. 정의와 근거 SQL을 함께 검토하는 흐름을 설계할 수 있겠어요. 자동 생성·전문가 인증·모델 답변 품질은 다음 실험이 필요해요.

## 마치며

Auto Ontology의 일부 코드는 모델 없이도 정의와 SQL 근거를 살펴보는 재료가 됐어요. 조건부로 검토할 만하지만 이번 판정은 부분 실행까지예요. 숫자의 신뢰는 연결 그림 하나에서 끝나지 않았어요. 사람이 고른 정의와 원본 행·기대값을 같은 자리에 남겨야 그 SQL을 왜 믿을지 이야기할 수 있었어요.

## 부록 실행 기록과 공개 입력

고정 SHA는 d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755, pyproject 버전은 1.4.0이에요. 소스는 Apache-2.0이고 관측 별은 19,357개였어요. 제3자 의존성은 각 라이선스가 따로 있어요. Python 3.13.14·SQLite 3.53.1·macOS arm64에서 실행했어요. 직접 의존성은 pandas2.3.3·numpy2.5.2·pydantic2.13.5·PyYAML6.0.3·SQLAlchemy2.0.52·sqlglot30.17.0·tqdm4.70.0이에요.

공개 [재현 안내](examples/auto-ontology-replay/README.md)와 [전체 생성·실행 코드](examples/auto-ontology-replay/replay.py)에서 빈 폴더로 다시 실행할 수 있어요. [ontology-v1.yaml](examples/auto-ontology-replay/ontology-v1.yaml) · [ontology-v2.yaml](examples/auto-ontology-replay/ontology-v2.yaml) · [fixture.json](examples/auto-ontology-replay/fixture.json) · [correct.sql](examples/auto-ontology-replay/correct.sql) · [fanout.sql](examples/auto-ontology-replay/fanout.sql) · [mapped\_v2.sql](examples/auto-ontology-replay/mapped_v2.sql)에 정의와 입력을, [result.json](examples/auto-ontology-replay/result.json) · [stdout.txt](examples/auto-ontology-replay/stdout.txt)에 원본 결과와 오류를 남겼어요. [requirements.txt](examples/auto-ontology-replay/requirements.txt)는 부분 실행의 실제 의존성 14개를 고정해요.

```
python3 -I site/examples/auto-ontology-replay/verify.py
python3 -I site/examples/auto-ontology-replay/verify.py --run work/auto-ontology/repro-new
```

첫 명령은 저장된 관측을, 둘째는 새 실행의 논리 결과를 검사해요. set 순회 때문에 간선 출력 순서는 바뀔 수 있어 끝점과 기대값으로 확인해요. 모델·외부 API 호출은 0회이고 새 키·결제·기존 사용자 자료는 사용하지 않았어요. 전체 패키지 설치와 운영 테스트도 아니에요.

공식 경로에서는 스키마·샘플 값·질의 문맥이 설정한 모델 서비스에 들어가는 단계가 있어요. Compose의 서비스 포트 공개와 자격 증명은 [빠른 시작 안내](https://github.com/NVIDIA/auto-ontology/blob/d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755/README.md)대로 별도 점검해야 해요. 이번에는 서비스와 모델을 띄우지 않았어요. 로컬에 남긴 파일은 repos/auto-ontology 31,800KiB, work/auto-ontology/deeper/venv 108,820KiB와 run-1의 합성 DB·로그 104KiB예요. 작업 자료와 그림도 work 아래에 보관했고 서버나 실행 프로세스는 남기지 않았어요.
