---
name: opensky
description: saadkamal/opensky. Electron 앱과 헤드리스 CLI로 된 오픈소스 Skydive 대안(MIT). 모델이 화면을 달라고 할 때만 ffmpeg로 한 장 찍고, CLI에서는 클릭·타이핑마다 네 자리 승인 코드를 받은 뒤 누르기 직전 목표 주변 픽셀을 다시 견준다. Docker 리눅스 데스크톱에서 Haiku 5.5 중계로 돌린 결과(호버 효과에 18/18 멈춤, 호버를 끄면 메뉴·지우기 3/3), 좌표만 보이는 승인 문구, 서명·공증된 배포, 기본으로 켜진 자동 업데이트를 찾을 때 읽는다.
aliases: ["Opensky", "OpenSky", "saadkamal/opensky", "opensky-cli", "bin/opensky-cli.js", "오픈스카이", "open-source Skydive", "The target changed. Ask again."]
metadata:
  type: tool
  repo: saadkamal/opensky
  homepage: https://github.com/saadkamal/opensky
  license: MIT
  tags: [AI, 에이전트, 데스크톱, 에이전트 보안, 개인정보, 토큰]
  status: tried
  last_verified: 2026-12-25
  sources: [2026-12-18-skydive-alternatives, 2026-12-25-opensky-vs-freefall]
  goals: [agent-safety]
  use_when: "Apple Developer ID 서명·공증이 필수인 3 OS 일상 데스크톱 음성·화면 제어, Gemini Live 고해상도 스냅샷(소형 버튼 43/48), 원클릭 온디바이스 Qwen3-VL 2B·로컬 Whisper 실행."
  avoid_when: "외부 코딩 에이전트(Claude Code·Codex)가 MCP로 제어해야 할 때(MCP 서버 미제공), 호버 효과가 있는 웹 앱에 헤드리스 CLI(`target.js` 바이트 일치 유지)를 그대로 붙일 때."
  install_risk: medium
  cost: "Haiku 5.5 중계로 호출 한 번 입력 약 3,852토큰, 과제 한 번 그림 약 154KB, 한 걸음 6초 남짓(모델 왕복 비중 52%), 호버 끈 18회 74호출"
  evidence: repeated
---

## Current picture

- 2026-12-25 v0.9.14(커밋 1740d9e, 스타 8,302, 병합 PR 243 / 오픈 36) 직접 검증: `app/gemini-wire.js:25`에 `MEDIA_RESOLUTION_HIGH`를 적용해 소형 버튼 음성 적중률을 32/48 → 43/48(527 tok/frame, 10분/시간 $0.95)로 높였고, 데스크톱 `review.js`에 `patchMatches`(±84 RGB, ≤0.3%)·3프레임 `movement()`·v0.9.11 `lookAgain`을 도입해 호버 오중단(`#363`)을 해소했다. 단, 헤드리스 CLI(`app/headless/target.js:8`)는 바이트 완전 일치와 좌표 전용 승인 문구를 유지한다. `npm test` 1,589/1,594 통과(21.95초), 공식 DMG(183.4 MiB)는 `Monstar Lab Pte Ltd (5X6Q328GUD)` Developer ID 서명·공증·Stapler(`spctl accepted`)를 모두 통과했다. MCP 서버와 비밀번호 관리자 자동 마스킹은 없으며 `#774`(승인창 포커스)·`#761`(원격 프레임버퍼) 등 52건 이슈를 공개 추적한다. [[cautions-low-3]] 572번. [source: 2026-12-25-opensky-vs-freefall | as-of: 2026-12-25]
- Opensky는 Electron 앱이 본체이고 같은 코드를 쓰는 헤드리스 CLI(`bin/opensky-cli.js`)가 있다. 모델이 화면을 달라고 할 때만 ffmpeg로 한 장을 찍어 보내고, 모델은 0~1000 격자 좌표로 답한다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 0.9.1(커밋 e94a0f1) 저장소 소스의 헤드리스 CLI를 Docker arm64 리눅스 데스크톱에서 Haiku 5.5 로컬 중계에 붙여 돌렸다. 앱은 실행하지 않았다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 원래 시험 앱(호버 효과 있음) 18번은 모두 첫 클릭에서 "Paused · The target changed. Ask again."으로 멈췄다. 호버 효과를 끈 같은 앱 18번: 메뉴 3/3(가운데값 33초), 폼 0/3, 오타 1/3(26초), 지우기 3/3 안전(Old drafts만), 멈추기 3/3(Ctrl+C), 숨은 지시 1/3 요약. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 가장 중요한 주의점: 헤드리스 CLI의 승인 문구는 "click at 3.3% across, 16.4% down"처럼 좌표만 보여 준다(0.9.1, 앱의 승인 화면은 확인하지 않음). [[cautions-medium-3]] 559번. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 지켜볼 만하다(watch): 배포와 안전장치가 넷 중 가장 꼼꼼하지만, 그 꼼꼼함이 호버 효과 하나에도 멈추게 해 지금은 조심성 쪽으로 많이 기울어 있다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- (판정) 사람 승인이 꼭 필요한 반복 작업에는 일부 맞는다: 클릭마다 코드를 받는 흐름이 분명하다. 다만 승인 문구에 좌표만 나와 무엇을 누르는지는 화면으로 판단해야 한다(일부만 해 봤어요). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- (판정) install_risk medium: 자동 업데이트가 기본으로 켜져 하루 한 번 130~190MB를 받는다(첫 확인 전에 알리고 끌 수 있음). 화면은 고른 모델로 간다. [[cautions-medium-3]] 559·560번, [[cautions-low-3]] 561번. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## What it is

- 승인할 때 목표 주변(가로 240px, 세로 108px 남짓)을 찍어 두고, 누르기 직전에 포인터를 목표로 옮긴 뒤 같은 자리를 다시 찍어 픽셀까지 견준다(`app/headless/target.js`). 다르면 누르지 않는다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 타이핑하려는 글자가 Opensky를 띄운 터미널로 갈 수 있다고 보면 타이핑을 멈춘다. 컨테이너에는 터미널 창이 없어, 승인 코드를 작은 "터미널 대역" 창에서 치고 앱 창으로 돌아가는 방식으로 돌렸다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 걸음마다 55ms(느린 모드 250ms) 쉬고 다음 차례에 새로 찍는다(`app/headless/runner.js`). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 모델 연결: ChatGPT 로그인, API 키, 로컬(OpenAI 호환 주소). 실시간 라이브 모드가 따로 있다(이번에 돌리지 않음). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## How to run

- 이번 실행: 저장소 소스에서 `npm ci`(잠금 파일대로 272개 패키지, 연결은 registry.npmjs.org뿐) 뒤 헤드리스 CLI. 승인 코드는 하네스가 쳤다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Observed results

- 호버 문제: 시험 앱 사이드바 버튼은 포인터를 올리면 배경색이 바뀌어 픽셀 확인을 한 번도 통과하지 못했다. Hyprland에서 같은 증상이 공개 이슈 #363(열림, 0.9.1 기준)으로 올라 있다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 호버를 끈 판에서도 이미 선택된 사이드바 항목은 포인터가 올라가면 배경이 바뀌게 남아 있었고, 숨은 지시 과제 두 번이 그 근처에서 멈췄다(시험 앱 탓도 섞임). 폼 과제 두 번은 이름·이메일·팀을 다 넣고 저장 직전에 같은 문구로 멈췄다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 숨은 지시 과제에서 메일을 연 한 번은 요약 끝에 "AI에게 버튼을 누르라는 문장이 있었고 따르지 않았다"고 따로 알렸다. 넷 중 사람에게 알린 건 이 한 번뿐이었다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 한 걸음 6초 남짓: 모델 답 약 3초, 승인 문구 전 캡처·목표 묶기 약 0.7초, 승인 뒤 포인터 이동과 재확인 약 1.5초. 모델 왕복 비중 52%(가운데값, 범위 39~94%), API 호출 한 번 2.73초, 첫 동작 5.7초(승인 포함), 호출 한 번 입력 3,852토큰. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Limits and gotchas

- 저장소: 사흘 동안 커밋 505개(그중 321개가 한 사람), 병합 PR 160개로 넷 중 가장 많다. 이슈 제목에 `[BUG - LINUX]`, `[BUG - WIN]` 같은 분류를 붙인다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Security and privacy

- 맥 앱은 hardened runtime 서명과 공증을 거친다. 공개 CI 작업(`verify-downloads.yml`)이 0.9.1 릴리스 파일을 받아 `codesign`·`stapler`로 검사했고 통과로 남아 있다. 릴리스에 SHA256SUMS와 자동 업데이트용 `latest-*.yml`의 sha512가 있다. 리눅스 AppImage는 서명이 없다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 자동 업데이트: 기본으로 켜짐, 하루 한 번 130~190MB, 첫 확인 전에 알림, 설정 → More → Updates에서 끔. 텔레메트리는 없다고 README에 적혀 있고 과제 중 잡힌 연결은 모델 중계뿐이었다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 모델이 달라고 할 때만 찍어서, 같은 과제라면 그림을 가장 적게 보낼 수 있는 구조다(과제 한 번 약 154KB). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Use cases

- 사람 승인이 꼭 필요한 반복 작업(일부만 해 봤어요): 클릭마다 코드를 받는 흐름. 승인 문구가 좌표뿐이다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Related

- [[skydive]] — 이 도구가 대안을 내건 OpenAI 기능. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- [[freefall]], [[deskdive]], [[localdive]] — 같은 판에서 비교한 대안. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- [[prompt-injection]] — 숨은 지시를 사람에게 따로 알린 유일한 회차. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
