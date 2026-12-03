---
name: a2a
description: A2A(Agent2Agent). 클라이언트와 에이전트, 또는 에이전트끼리 JSON-RPC로 메시지를 주고받는 프로토콜. A2UI e2e 시험에서 실제로 오간 A2A 메시지 모양(`message/stream`, 메타데이터, data part)과 렌더러가 보내는 값을 확인할 때 읽는다.
aliases: ["A2A", "Agent2Agent", "Agent-to-Agent", "A2A 프로토콜", "message/stream", "a2uiRendererCapabilities", "a2uiRendererDataModel"]
metadata:
  type: protocol
  repo: none
  homepage: none
  license: none
  tags: [A2A, 에이전트 UI]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-a2ui, 2026-12-01-openagents]
---

## Current picture

- A2A는 [[a2ui]] e2e 시험에서만 실제로 돌려 봤다. 모델 대신 YAML 시나리오를 재생하는 스크립트 에이전트와 React·Lit 셸이 3턴을 주고받았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 요청은 A2A `message/stream`(JSON-RPC 2.0)이고 응답은 SSE다. 첫 턴은 1.5초였다(스크립트 재생이라 모델 지연 없음). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 렌더러는 메타데이터 `a2uiRendererCapabilities`로 지원 카탈로그를 알리고, 버튼 클릭은 `kind: "data"` part의 `action`으로 간다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 가장 중요한 주의점: 액션 context와 `sendDataModel: true` 화면의 데이터 모델이 그대로 에이전트로 간다. 로그인 예제는 비밀번호도 보낸다. [[cautions]] 참고. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 실제 모델이 붙은 A2A 에이전트(`samples/agent/adk/restaurant_finder`)는 `GEMINI_API_KEY`가 필요해 돌리지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 다른 네트워크 모델과의 비교(문서로만): [[openagents]]의 `docs/openagents_network_model.md`는 A2A를 점대점·작업 중심·Agent Card로, 자기 ONM을 네트워크 안 다대다·이벤트 중심·mod 파이프라인으로 대비한다. Python SDK 전송에 A2A가 있다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

다른 섹션: Message shapes, Three-turn exchange, Limits, Compared with other network models, Related.

## Message shapes

- A2UI e2e 테스트 에이전트는 A2A `message/stream`(JSON-RPC 2.0, SSE 응답)으로 3턴을 왕복했고 첫 턴은 1.5초에 끝났다(스크립트 재생). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 렌더러가 보내는 A2A 메시지 `metadata.a2uiRendererCapabilities`에 `{"1.0": {"supportedCatalogIds": [...]}}`로 지원 카탈로그를 알린다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 액션은 A2A `kind: "data"` part의 `action`(`name`, `surfaceId`, `sourceComponentId`, `timestamp`, `context`)으로 가고, `sendDataModel: true` 화면은 데이터 모델 전체가 `metadata.a2uiRendererDataModel`로 함께 간다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Three-turn exchange

- 첫 턴: text part에 사용자 문장, 메타데이터에 렌더러 능력이 실리고, 에이전트는 SSE로 텍스트 한 줄과 `createSurface`를 보내 셸에 식당 카드 3장이 그려졌다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 둘째 턴: Book Now 클릭이 `name: book_restaurant`, `sourceComponentId: bookButton`, `context.restaurantName: "Osteria Bella"` 액션으로 갔고, 에이전트는 같은 surface의 `root`를 예약 폼으로 바꿨다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 셋째 턴: Confirm Booking이 `submit_booking` 액션의 context(`restaurantName`, `date`, `partySize: "4"`)로 폼 값을 보냈다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- Lit 셸도 같은 3턴을 돌렸고 A2A 로그는 메시지 id와 타임스탬프만 달랐다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 요청·응답 원문 로그는 `~/Desktop/Dev/OSS/work/a2ui/logs/13-*`, `14-*`에 있다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Limits

- 테스트 에이전트는 `http://localhost:<포트>` origin만 CORS로 허용해서 셸을 `127.0.0.1`로 열면 요청이 막힌다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 모델 지연이 없는 스크립트 재생 결과라, 실제 모델 에이전트의 응답 시간과 JSON 품질은 모른다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Compared with other network models

- [[openagents]]의 `docs/openagents_network_model.md`는 A2A와 비교한다: A2A는 점대점·작업 중심·Agent Card, ONM(OpenAgents Network Model)은 네트워크 안 다대다·이벤트 중심·mod 파이프라인. Python SDK 전송에 A2A가 있다(`sdk/src/openagents/sdk/transports/a2a.py`). 실행 안 함. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Related

- [[a2ui]] — A2A 위에 실린 UI 메시지 형식, 3턴 상세는 그 노드의 "A2A exchange" 섹션.
- [[ag-ui]] — A2UI 문서가 드는 다른 전송 바인딩.
- [[mcp]] — A2UI 문서가 드는 또 다른 전송 후보.
- [[cautions]] — 액션 context와 데이터 모델 전송 주의점.
- [[openagents]] — ONM 문서의 비교 대상, SDK 전송 중 하나.
