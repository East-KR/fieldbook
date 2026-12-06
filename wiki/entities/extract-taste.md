---
name: extract-taste
description: 레퍼런스에서 읽은 CSS 값과 규칙을 HTML 조각으로 남겨 새 UI에 적용하는 에이전트 스킬.
aliases: ["Extract Taste", "ibelick/skills extract-taste"]
metadata:
  type: agent-skill
  repo: ibelick/skills
  homepage: https://github.com/ibelick/skills/tree/main/skills/extract-taste
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 디자인 시스템, 화면 비교]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-extract-taste]
  goals: [ui-design]
  use_when: "(문서 기준) 화면 레퍼런스의 CSS 값과 상태를 코드 조각으로 남기고, 같은 규칙으로 레퍼런스에 없던 UI를 설명할 때."
  avoid_when: "(문서 기준) 정지 이미지 한 장으로 상호작용과 전환 시간을 확정해야 할 때."
  install_risk: low
  cost: "미측정"
  evidence: one-run
---

## Current picture

- `extract-taste`는 레퍼런스에서 읽은 CSS 값, 규칙, 렌더링하는 HTML 조각을 `taste/<source-slug>/index.html`과 `canvas.js`에 모은다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
- Signature는 레퍼런스의 대표 장면을, Application은 같은 규칙을 적용한 새 기능을 보여 준다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
- 자체 버튼 두 개에 공식 측정기를 실행해 동일한 전환 선언과 서로 다른 호버 캡처를 대조했다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

다른 섹션: Verdict, Limits and gotchas.

## Verdict

- (판정) (1회) 같은 전환 선언이 서로 다른 호버 결과를 내는 버튼을 구별할 때 상태별 캡처가 도움이 됐다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

## Limits and gotchas

- 첫 화면의 호버 표본은 최대 네 개다. 완성 캔버스와 에이전트의 새 요소 생성은 검증하지 않았다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
