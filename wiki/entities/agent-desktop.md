---
name: agent-desktop
description: OS 접근성 트리 기반 데스크톱 CLI의 로컬 설치와 합성 앱 snapshot 실패 범위를 확인할 때 읽는다.
aliases: ["vercel-labs/agent-desktop", "agent desktop"]
metadata:
  type: tool
  repo: vercel-labs/agent-desktop
  homepage: https://agent-browser.dev/desktop
  license: Apache-2.0
  tags: [AI×FE, 데스크톱, 접근성]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-agent-desktop]
  goals: [fe-qa, agent-safety]
  use_when: "테스트 앱이 접근성 요소를 노출하는지부터 점검하고 오류의 전달 여부를 기록하고 싶을 때."
  avoid_when: "요소 트리를 얻지 못한 상태에서 성공한 GUI 자동화 근거가 필요할 때."
  install_risk: medium
  cost: "npm 설치 511ms·node_modules 31MB(1회), 별도 네이티브 릴리스 4.5MB"
  evidence: one-run
---

## Current picture

- CLI와 C 라이브러리가 같은 코어와 플랫폼 어댑터를 통해 OS 접근성 API를 사용한다. 내부 모델은 없다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 1.4.0을 로컬에 설치하고 릴리스 아카이브 체크섬을 대조했다. `status`는 접근성·화면 기록 `granted`, automation `unknown`을 반환했다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 합성 AppKit 창은 `ACTION_NOT_SUPPORTED`, `window_without_accessibility_element`로 요소 snapshot에 실패했다. 유효 ref 입력·클릭·저장 확인은 미검증이다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 다른 섹션: Verdict, How to run, Observed results, Security and privacy, Related. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## Verdict

- (판정) 조건부 사전 점검용이다. 설치·상태·잘못된 ref의 거절은 확인했지만 합성 앱 저장 과제는 완료하지 못했다(1회). [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- (판정) 접근성 내용도 민감한 텍스트다. 기존 권한을 확인했으며 권한 변경이나 `--headed` 전환 없이 멈췄다. 관련 주의는 [[cautions-patterns]]의 접근성 출력 항목이다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## How to run

- `npm install --prefix work/agent-desktop --ignore-scripts --no-audit --no-fund agent-desktop@1.4.0`으로 로컬 설치했다. 공식 릴리스의 native 바이너리와 helper를 함께 두고 가짜 HOME으로 실행했다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## Observed results

- `snapshot --app FieldbookFixture`는 창을 찾았지만 접근성 요소로 노출되지 않는다고 거절했다. 같은 오류 세 번 뒤 중단했으며 원인을 특정하지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- `click '@e8'`은 `INVALID_ARGS`, `not_delivered`, `retry: safe`를 반환했다. `@<snapshot_id>:e<N>` 형식이 요구된다. 정상 클릭 성공의 근거는 아니다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## Security and privacy

- 기본 headless 의미 조작과 공개 가능한 로그는 별개다. 창 제목·필드 값·메뉴도 민감한 정보를 담을 수 있다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 전역 설치·에이전트 설정 변경 없이 작업 폴더에 설치·로그·Swift 캐시를 두었고 테스트 앱을 종료했다. 서버는 띄우지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## Related

- [[agent-browser]]는 웹 브라우저 관찰과 조작을 다루며 이 글의 OS 접근성 실험과 대상이 다르다. 같은 과제의 성능 비교는 하지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
