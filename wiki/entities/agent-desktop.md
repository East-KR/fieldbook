---
name: agent-desktop
description: OS 접근성 CLI의 Swift·ObjC·백그라운드 번들 실패와 직접 Apple AX 대조, 공개 재현 입력을 확인할 때 읽는다.
aliases: ["vercel-labs/agent-desktop", "agent desktop"]
metadata:
  type: tool
  repo: vercel-labs/agent-desktop
  homepage: https://agent-browser.dev/desktop
  license: Apache-2.0
  tags: [AI×FE, 데스크톱, 접근성, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-agent-desktop]
  goals: [fe-qa, agent-safety]
  use_when: "(문서·부분 실행 기준) 합성 입력으로 도구와 직접 AX 읽기의 실패 경계를 대조하고 싶을 때; 현재 호스트의 GUI 자동화 도입 추천은 보류."
  avoid_when: "정상 snapshot·ref 읽기·클릭의 성공 근거가 필요할 때. 이번 호스트에서는 확보하지 못했다."
  install_risk: medium
  cost: "npm 설치 511ms·node_modules 31MB(1회), 별도 네이티브 릴리스 4.5MB"
  evidence: one-run
---

## Current picture

- CLI와 C 라이브러리가 같은 코어와 플랫폼 어댑터를 통해 OS 접근성 API를 사용한다. 내부 모델은 없다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 1.4.0을 로컬에 설치하고 릴리스 아카이브 체크섬을 대조했다. `status`는 접근성·화면 기록 `granted`, automation `unknown`을 반환했다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 합성 AppKit 창은 `ACTION_NOT_SUPPORTED`, `window_without_accessibility_element`로 요소 snapshot에 실패했다. 유효 ref 입력·클릭·저장 확인은 미검증이다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 보강에서 세 합성 AppKit 실행 조건은 모두 실패했고 직접 Apple AX의 AXWindows도 AXApplication과 같은 객체를 반환했다; 도구 단독 원인은 미확정이다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 다른 섹션: Verdict, How to run, Observed results, Security and privacy, Related, Reproduction and comparison. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]

## Verdict

- (판정) 사용 추천을 보류한다. was 조건부 사전 점검 until 2026-12-05, per 2026-12-05-agent-desktop; 보강에서 Swift AppKit·ObjC AppKit·NSWorkspace 백그라운드 번들 모두 요소 snapshot에 실패했고 직접 AX API도 정상 창 객체를 반환하지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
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

## Reproduction and comparison

- macOS 26.6.2 빌드 25G83, Apple Silicon, Apple Swift 6.4, CLI 1.4.0/JSON envelope 2.7, 고정 소스 0cb38a8aa9f52837420cd891da51698d7fea81e4로 재검증했다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- Swift AppKit 직접 실행·Objective-C AppKit 직접 실행·ObjC .app의 NSWorkspace activates=false 실행에서 창은 발견했지만 accessible:false와 ACTION_NOT_SUPPORTED/window_without_accessibility_element가 이어졌다. 전경 활성화나 권한 변경은 하지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 같은 PID를 직접 Apple AX API로 읽었을 때 AXWindows 오류 코드는 0이지만 반환 역할이 AXApplication, CFEqual(app,window)=1이었다. Swift·ObjC probe로 대조했으며 호스트/샘플/실행 문맥의 단독 원인은 미확정이다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 공식 tests/fixture-app은 문서의 macOS13 대상·로컬 SDK로 빌드했지만 SwiftUIMacros.StateMacro 구현 플러그인 누락으로 컴파일에 실패했다; 그 앱의 GUI는 실행하지 못했다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 공개 site/examples/agent-desktop/run_fixture.py는 --cli와 새 빈 --out을 받고 자기 PID/window-id만 대상으로 관찰한다. --click을 줘도 정상 snapshot과 유일한 Save fixture ref가 없으면 클릭하지 않으며 finally에서 샘플을 종료한다. 재현 실행은 NO CLICK·saved.json 없음이었다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- 성공 기준은 ref 클릭 후 새 snapshot과 별도 saved.json의 count=1/draft=synthetic draft 대조다. 그 경로는 미검증이고 잘못된 @e8의 거절이나 래퍼 종료 코드0은 GUI 성공 근거가 아니다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- stdio MCP initialize는 agent-desktop 1.4.0을 반환하고 tools/list는 75개와 desktop_snapshot·desktop_click·desktop_status를 노출했다. GUI 조작 도구 호출 성공은 검증하지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
- [[agent-browser]]·[[playwright-cli]]는 웹 관찰 경계가 달라 네이티브 샘플의 동일 과제 성공 비교로 세지 않았으며 속도/호출 수 우열을 내지 않았다. [source: 2026-12-05-agent-desktop | as-of: 2026-12-05]
