---
name: screen-checker
description: 가짜 화면 검증 도구(시험용). 브라우저로 화면을 열어 콘솔 오류와 스크린샷을 남긴다.
aliases: ["Screen Checker", "화면 검사기"]
metadata:
  type: tool
  repo: example/screen-checker
  homepage: none
  license: MIT
  tags: [AI×FE, E2E 테스트]
  status: tried
  last_verified: 2026-01-02
  sources: [2026-01-02-screen-checker]
  goals:
    - fe-qa
  use_when: 배포 전 화면을 브라우저로 한 번 열어 보고 싶을 때
  avoid_when: "회사 PC에서 로그인된 브라우저를 써야 할 때"
  install_risk: low
  cost: 화면 하나에 4.2초, 1,200토큰
---

## Current picture

- 시험용 노드다. 화면 하나를 여는 데 4.2초가 걸렸다. [source: 2026-01-02-screen-checker | as-of: 2026-01-02]

다른 섹션: Verdict, How to run.

## Verdict

- (판정) 배포 전 화면 확인에 맞다. 화면 하나 4.2초. [source: 2026-01-02-screen-checker | as-of: 2026-01-02]

## How to run

- `screen-checker open http://localhost:3000` [source: 2026-01-02-screen-checker | as-of: 2026-01-02]
