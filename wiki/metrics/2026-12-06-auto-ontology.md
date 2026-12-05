---
name: 2026-12-06-auto-ontology
description: 부분 소스와 자작 데이터 질의의 관측
---

fixture | customers2/orders3/refunds3 | 수동 용어2개·정수 최소 화폐 단위,1회 | as-of=2026-12-06 | [source: 2026-12-06-auto-ontology]
sum | all25000/paid20000/fanout28000/correct16000 | 고정 SQL을 별도SQLite에서 실행 | as-of=2026-12-06 | [source: 2026-12-06-auto-ontology]
query_edges | 13=table3+column8+join2 | 정상/fanout 모두 같은 조인 끝점,실제인메모리parser | as-of=2026-12-06 | [source: 2026-12-06-auto-ontology]
scenarios | SQL9/type4 | schema drift·오류·형태,제품전체품질 아님 | as-of=2026-12-06 | [source: 2026-12-06-auto-ontology]
calls | model0/API0/socket attempts0 | 서버·기존계정없음,OS네트워크감사 아님 | as-of=2026-12-06 | [source: 2026-12-06-auto-ontology]
