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
  status: reference-only
  last_verified: 2026-12-06
  sources: [2026-12-06-extract-taste]
  goals: [ui-design]
  use_when: "(문서 기준) 화면 레퍼런스의 CSS 값과 상태를 코드 조각으로 남기고, 같은 규칙으로 레퍼런스에 없던 UI를 설명할 때."
  avoid_when: "(문서 기준) 정지 이미지 한 장으로 상호작용과 전환 시간을 확정해야 할 때."
  install_risk: low
  cost: "미측정"
  evidence: docs-only
---

## Current picture

- `extract-taste`는 레퍼런스에서 읽은 CSS 값, 규칙, 렌더링하는 HTML 조각을 `taste/<source-slug>/index.html`과 `canvas.js`에 모은다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
- Signature는 레퍼런스의 대표 장면을, Application은 같은 규칙을 적용한 새 기능을 보여 준다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
- Fieldbook은 공식 스킬 실행 대신 고정 커밋 `354dab8`의 문서를 검토하고 자체 예시에서 CSS 공유와 네이티브 체크박스 동작을 확인했다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

다른 섹션: Verdict, Limits and gotchas.

## Verdict

- (판정) 문서 기준, 관측값·설정값을 큰 숫자로 보여 주는 두 카드처럼 레퍼런스에서 얻은 정보 위계와 토큰을 새 기능에 적용할 때 적합하다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]

## Limits and gotchas

- 공식 `measure.mjs site`와 `check`의 실행 결과나 에이전트의 규칙 준수율은 확인하지 않았다. [source: 2026-12-06-extract-taste | as-of: 2026-12-06]
