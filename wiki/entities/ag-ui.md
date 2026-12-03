---
name: ag-ui
description: AG-UI. 에이전트와 프런트엔드 앱 사이에 이벤트를 주고받는 프로토콜. 위키에서는 직접 돌려 보지 않았고 A2UI 글과 qmd 검색 실험에만 나온다. A2UI 화면을 AG-UI로 실어 보내는 관계를 확인할 때 읽는다.
aliases: ["AG-UI", "AG-UI 프로토콜", "ag-ui protocol", "AGUI"]
metadata:
  type: protocol
  repo: none
  homepage: none
  license: none
  tags: [에이전트 UI, AI×FE]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-a2ui, 2026-12-01-qmd]
---

## Current picture

- AG-UI는 직접 실행하지 않았다. 위키의 AG-UI 사실은 A2UI 레포 문서가 설명한 관계와 qmd 검색 실험 결과뿐이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[a2ui]] 프로토콜 문서는 A2UI를 "무엇을 그릴지" 메시지 형식으로 두고, AG-UI를 에이전트와 프런트엔드 사이 표준 전송 바인딩 가운데 하나로 소개한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 연동 가이드에 따르면 CopilotKit 런타임에서 A2UI를 켜면 A2UI 화면이 AG-UI 이벤트에 실려 간다. 이 경로도 실행하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 실제 모델과 연결해 채팅 패널에 A2UI 카드를 띄우려면 Agent SDK나 CopilotKit(AG-UI) 경로와 모델 키가 필요하다는 것이 원문의 판단이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- [[qmd]] 시험 코퍼스에 AG-UI README가 있었고, "render UI from agent JSON" 질문에서 벡터·하이브리드 검색이 A2UI 다음 2위로 올렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

다른 섹션: Relation to A2UI, Seen in qmd experiments, Not checked, Related.

## Relation to A2UI

- A2UI 프로토콜 문서(`specification/v1_0/docs/a2ui_protocol.md`)는 AG-UI를 에이전트와 프런트엔드 사이의 표준 전송 바인딩 가운데 하나로 소개한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 연동 가이드에 따르면 CopilotKit 런타임에서 A2UI를 켜면 A2UI 화면이 AG-UI 이벤트에 실려 간다. 직접 실행하지는 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 같은 문서에 따르면 A2UI는 AG-UI 말고도 [[a2a]], [[mcp]], SSE, WebSocket으로 실어 보낼 수 있다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- React 렌더러 README(`typescript/renderers/react/README.md`)의 통합 예시는 SSE·WebSocket·AG-UI 등으로 받은 JSON을 `processor.processMessages(...)`에 넣는 구조다. 이 코드 자체는 실행하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Seen in qmd experiments

- 영어 질문 "render UI from agent JSON"에서 `vsearch`는 a2ui 0.61, ag-ui 0.56, `query`는 a2ui 1.00, ag-ui 0.59로 AG-UI README를 2위에 올렸다. 키워드 `search` 상위 3개에는 없었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어 질문 "에이전트가 보낸 JSON으로 화면 그리기"에서 `search`는 0건, `vsearch`는 AG-UI 0.48, A2UI 0.46으로 1, 2위였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Not checked

- 확인 못 함: CopilotKit 런타임에서 A2UI를 켜 AG-UI 이벤트로 전달하는 경로. 모델 키와 CopilotKit 앱이 필요하다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Related

- [[a2ui]] — AG-UI를 전송 바인딩으로 쓰는 UI 메시지 형식.
- [[a2a]] — A2UI가 e2e에서 실제로 쓴 다른 전송.
- [[mcp]] — A2UI 문서가 드는 또 다른 전송 후보.
- [[qmd]] — AG-UI README가 들어 있던 검색 시험 코퍼스.
