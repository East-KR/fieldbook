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
- 제작자 영상의 iPhone Duo·SpaceXSI·앨범 커버를 확인하고 자체 일정표에서 새 수령증을 구현했다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

다른 섹션: Verdict, Limits and gotchas.

## Verdict

- (판정) (1회) 자체 캔버스의 일곱 조각이 공식 check를 통과했고 독립 수령증은 390·1280px에서 여백과 구분선을 유지했다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

## Limits and gotchas

- 첫 화면의 호버 표본은 최대 네 개다. 별도 에이전트가 독립적으로 새 화면을 생성하는 과정은 검증하지 않았다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
