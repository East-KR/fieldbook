---
name: mermaid
description: Mermaid. 텍스트로 다이어그램을 쓰면 자동으로 배치해 그려 주는 도구. 위키에서는 diagram-design 글에서 같은 시퀀스를 그려 크기와 모양을 비교했고, diagram-design·archify 글이 "Git에 두고 자주 고치는 문서 그림은 Mermaid"로 나눠 쓰자고 결론 냈다. 에이전트에게 그림을 맡길 때 Mermaid로 둘지, diagram-design이나 archify를 쓸지 고를 때 읽는다.
aliases: ["Mermaid", "mermaid", "머메이드", "mermaid 11.4.1", ".mmd", "mermaid_extract.py", "텍스트 다이어그램"]
metadata:
  type: tool
  repo: none
  homepage: none
  license: none
  tags: [다이어그램, AI×FE]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-diagram-design, 2026-12-01-archify, 2026-12-01-legacy-modernization-agents]
  goals: [code-understanding]
  use_when: "Git에 두고 자주 고치는 설계·문서 그림을 텍스트 diff로 리뷰하고 싶을 때. 같은 시퀀스(생명선 4, 메시지 12, loop 1)가 19줄 617바이트로 diagram-design HTML(15,329바이트)의 약 4%였고 기본 테마로도 메시지와 loop가 다 들어갔다(1회 렌더링)."
  avoid_when: "핵심 강조·범례·브랜드가 필요한 발표·문서용 그림(기본 테마 그대로면 무엇이 핵심인지 안 드러남, diagram-design), 코드 근거를 달고 눌러 보며 읽을 구조도(archify). 위키에 Mermaid 자체를 평가한 글은 없다."
  install_risk: low
  cost: "같은 시퀀스 원본 19줄 617바이트(diagram-design HTML 193줄 15,329바이트), 렌더링 시간 미측정(1회)"
  evidence: one-run
---

## Current picture

- 위키에서 Mermaid 자체를 평가한 글은 없다. [[diagram-design]] 글에서 비교용으로 같은 MCP 호출 시퀀스를 한 번 그렸고, [[archify]] 글은 결론에서 정적 그림의 대안으로 들었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- 같은 시퀀스(생명선 4, 메시지 12, loop 1)가 Mermaid로는 19줄 617바이트, diagram-design으로는 HTML 193줄 15,329바이트였다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- mermaid 11.4.1을 CDN에서 불러 headless로 렌더링했다. 메시지 12개와 loop가 다 들어가고 배치는 자동이지만, 기본 테마 그대로이고 강조·범례는 따로 지정하지 않으면 없다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 나눠 쓰기: diagram-design README는 "Git에 두고 스프린트마다 바뀌는 문서라면 Mermaid가 낫다"고 적었고, archify 글은 문서에 넣을 정적 그림은 diagram-design이나 Mermaid로 두고 눌러 보며 읽을 코드 기반 구조도만 archify로 그리자고 결론 냈다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- diagram-design에는 Mermaid 원본을 읽어 다시 그리는 import 절차(`scripts/mermaid_extract.py`)가 있다. 다이제스트까지만 확인했다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[legacy-modernization-agents]]는 의존성 Mermaid 그림을 모델 없이 코드로 렌더링한다(코드로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

다른 섹션: Verdict, Comparison, Import into diagram-design, Related.

## Verdict

- (판정) 자주 고치는 문서 그림의 기본값으로 맞다: 같은 시퀀스가 19줄 617바이트로 diagram-design HTML의 약 4%였고, mermaid 11.4.1 기본 테마 렌더링도 메시지 12개와 loop를 다 담았다(1회). diagram-design README와 archify 글이 둘 다 Git에 두고 바뀌는 문서 그림은 Mermaid로 두자고 결론 냈다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) 한계: 강조·범례를 따로 지정하지 않으면 무엇이 핵심인지, 선 종류가 무엇을 뜻하는지 그림에 드러나지 않는다. 보여 줄 그림은 [[diagram-design]]으로 다시 그리고(Mermaid 원본 import 절차가 있으나 다이제스트까지만 확인), 코드 근거를 단 눌러 보는 구조도는 [[archify]]다. Mermaid와 archify를 같은 그림으로 재지는 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) 근거가 얕다: 위키에 Mermaid 자체를 평가한 글은 없고 비교용으로 한 장을 그린 것이 전부다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (판정) install_risk low(근거 약함): cautions 항목 없음. 노드에 Security 사실이 없고, 이번에는 mermaid 11.4.1을 CDN에서 불러 headless로 렌더링했을 뿐이라 프로젝트 안에서 끝난다고 봤다(추정). 비용은 원본 크기 말고 재지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Comparison

- 같은 MCP 시퀀스: Mermaid 19줄 617바이트, diagram-design HTML 193줄 15,329바이트(자리표시자 원본 13,918바이트). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- mermaid 11.4.1 기본 테마 렌더링은 메시지 12개와 loop를 다 담아 읽혔다. 연보라 상자, 참여자 상자가 아래에 반복되고, 무엇이 핵심인지·선 종류가 무엇을 뜻하는지는 따로 지정하지 않으면 그림에 드러나지 않는다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- diagram-design README는 같은 요청도 할 때마다 배치가 다를 수 있고 PR에서 텍스트 diff로 읽기 어렵다고 밝히며, "Git에 두고 스프린트마다 바뀌는 문서라면 Mermaid가 낫다"고 적었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- archify는 에이전트가 JSON을 쓰고 렌더러가 배치하는 인터랙티브 HTML(시퀀스 한 장 939,724바이트)이라, archify 글은 정적 문서 그림은 diagram-design이나 Mermaid에 두는 쪽을 권했다. Mermaid와 archify를 같은 그림으로 재 보지는 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Import into diagram-design

- diagram-design은 Mermaid, draw.io, Excalidraw, PlantUML 원본을 읽어 다시 그리는 import 절차가 있다. 렌더러의 좌표·색·글꼴은 버리고 내용만 가져간다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- Mermaid 다이제스트: `python3 scripts/mermaid_extract.py <file.mmd>`. 생명선 4, 메시지 12, `loop` 구간, 예산 통과 여부, 타입 후보를 표로 냈다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- import를 끝까지(다이제스트 → 다시 그리기 → fidelity ledger) 돌리지는 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Related

- [[diagram-design]] — 에이전트가 SVG 좌표를 직접 쓰는 브랜드 정적 다이어그램 스킬. Mermaid 비교와 import 절차가 있다.
- [[archify]] — JSON을 쓰면 렌더러가 배치하는 인터랙티브 코드 기반 구조도 스킬.
- [[legacy-modernization]] — as-is/to-be 설명 그림을 무엇으로 그릴지.
- [[legacy-modernization-agents]] — 의존성 Mermaid 그림을 모델 없이 코드로 렌더링한다(`DependencyMapperAgent`, 코드로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
