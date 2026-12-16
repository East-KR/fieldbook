---
name: openui
description: Thesys의 생성 UI 프레임워크 OpenUI(thesysdev/openui, MIT). 모델이 JSON 대신 한 줄 문법 OpenUI Lang(`root = Stack([...])`)으로 화면을 쓰고 React 등 렌더러가 스트리밍으로 그린다. A2UI·json-render와 같은 모델(Claude Haiku 5.5)·같은 7과제로 잰 출력 토큰, 생각 토큰, 첫 화면 시간, 1회 통과율, 망가진 출력 처리, Slack 변환, 번들 크기를 찾을 때 읽는다.
aliases: ["thesysdev/openui", "OpenUI Lang", "@openuidev/react-lang", "@openuidev/react-ui", "@openuidev/lang-core", "@openuidev/cli", "@openuidev/channels", "@openuidev/a2ui", "Thesys OpenUI", "오픈UI"]
metadata:
  type: tool
  repo: thesysdev/openui
  homepage: https://openui.com
  license: MIT
  tags: [AI×FE, 에이전트 UI, React, 토큰, LLM 평가, 번들 분석]
  status: tried
  last_verified: 2026-12-16
  sources: [2026-12-16-openui]
  goals: [llm-app, ui-design]
  use_when: "채팅 답을 차트·표·폼 같은 화면으로 빨리 보여 줘야 할 때. 같은 판 실측에서 첫 화면 중앙값 1.3초(json-render 9.6초), 출력 토큰 58% 적음, 요청당 비용 가장 낮음. Slack Block Kit으로도 바꿀 수 있다."
  avoid_when: "다른 조직 에이전트와 표준 메시지를 주고받아야 할 때([[a2ui]]), 첫 화면 JS를 가볍게 유지해야 할 때(기본 라이브러리 gzip 608KB, [[json-render]] 197KB), 틀린 화면을 절대 내보내면 안 될 때(틀린 조각만 버리고 그리는 렌더러라 조용한 실패가 있다)."
  install_risk: medium
  cost: "시스템 프롬프트 약 14,478토큰(82종, Claude 기준) · Haiku 5.5 요청당 $0.00062(캐시 포함, 21회) · 7과제 한 벌 출력 4,202토큰·생각 0 · 비교용 포함 node_modules 536MB · 첫 화면 JS gzip 608KB"
  evidence: repeated
---

## Current picture

- OpenUI(`thesysdev/openui`, main `f33ca9c`, MIT, ★ 24,001, 포크 1,656, 기여자 66명)는 C1 생성 UI API를 파는 Thesys가 공개한 생성 UI 프레임워크다. 모델이 한 줄 문법 OpenUI Lang을 쓰고 `@openuidev/react-lang`의 `<Renderer>`가 줄이 도착하는 대로 그린다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- Claude Haiku 5.5로 OpenUI 벤치마크 7과제를 OpenUI, [[json-render]], [[a2ui]] JSON, A2UI Express 네 형식으로 3회씩(84회) 돌렸다. 7과제 한 벌 화면 출력은 OpenUI 4,202 · json-render 10,045 · A2UI JSON 15,200 · Express 5,787토큰이었다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- OpenUI 21회는 모두 생각(thinking) 토큰이 0이었고, 나머지는 한 벌에 10,877 · 17,273 · 11,799토큰을 생각에 썼다. 이유는 확인하지 못했다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 첫 화면(녹화 스트림을 렌더러에 같은 시각으로 재생) 중앙값은 OpenUI 1.3초, json-render 9.6초, Express 11.2초, A2UI JSON 18.7초였다. 차이의 대부분은 첫 글자 전 생각 시간이었다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 1회 통과(공식 검증기)는 OpenUI 19/21, json-render 20/21, A2UI JSON 19/21, Express 20/21로 비슷했다. Sonnet 5.5 8회는 모두 통과했다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 대가: 기본 라이브러리 프롬프트 36,182자(약 14,478토큰)로 json-render(약 9,063)보다 크고, 첫 화면 JS gzip 608KB, 설치 때 텔레메트리 기본 켜짐. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 가장 중요한 주의점: `@openuidev/lang-core` postinstall이 PostHog로 설치 이벤트를 보낸다(끄기 `OPENUI_TELEMETRY_DISABLED=1`). 모델이 낸 URL 열기 동작은 `onAction` 핸들러에서 주소 종류를 직접 확인해야 하고, 기본 채팅 UI는 이 확인을 하지 않는다. [[cautions-low-3]] 참고. [source: 2026-12-16-openui | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 채팅 UI처럼 첫 화면 속도가 중요하면 써 볼 만하다(cond): Haiku 21회 모두 첫 화면 3초 안, 중앙값 1.3초로 [[json-render]] 9.6초·[[a2ui]] JSON 18.7초보다 빨랐고 요청당 비용도 가장 낮았다($0.00062 대 $0.00176·$0.00266). [source: 2026-12-16-openui | as-of: 2026-12-16]
- (판정) "한 줄 문법이라 덜 틀린다"는 근거로 고르지 않는다: 1회 통과율은 네 형식이 19~20/21로 비슷했다(과제당 3회). [source: 2026-12-16-openui | as-of: 2026-12-16]
- (판정) 표준 메시지 교환이 필요하면 [[a2ui]], 가벼운 번들·shadcn·멀티 타깃(이메일·PDF)이면 [[json-render]]가 맞다. `@openuidev/a2ui`는 A2UI 봉투에 OpenUI Lang을 싣는 프로필이라 표준 A2UI 렌더러와 메시지가 통하지 않는다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- (판정) install_risk medium: 설치 텔레메트리와 CLI 텔레메트리가 기본 켜짐(끌 수 있음), CLI의 `deploy`·`generate-api-key`·`observability-cloud`는 Thesys 서비스로 이어진다. 화면 렌더링 자체는 계정 없이 프로젝트 안에서 끝난다. [[cautions-low-3]]. [source: 2026-12-16-openui | as-of: 2026-12-16]

## What it is

- OpenUI Lang 한 줄은 `이름 = 컴포넌트(인자...)` 꼴이다. 인자는 순서대로 쓰고 파서가 컴포넌트 Zod 스키마로 속성 이름에 맞춘다. 정의 전 이름을 먼저 쓰는 호이스팅을 허용해 프롬프트가 `root = Stack(...)`을 첫 줄로 쓰게 한다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- `$변수` 상태, `@Set`·`@Reset`·`@ToAssistant` 같은 액션, `Query()`·`Mutation()` 도구 호출(`toolProvider` 또는 MCP 클라이언트)을 갖춘 작은 반응형 언어다. 이번 측정은 화면 생성만 봤다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 컴포넌트는 `defineComponent`(Zod 스키마 + 설명 + React 컴포넌트)로 정의하고 `createLibrary`로 묶는다. 라이브러리가 `library.prompt()`로 시스템 프롬프트를 만들고 렌더링도 한다. `library.extend()`로 넓힌다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 기본 라이브러리 `openuiLibrary`(`@openuidev/react-ui/genui-lib`)는 82종이다: 표(`Table`·`Col`, 10행 페이지 나누기), 막대·선·영역·파이·레이더·산점도 차트, 폼·입력, 탭·아코디언·모달, 카드 블록 등. [source: 2026-12-16-openui | as-of: 2026-12-16]
- README에 따르면 Vue·Svelte·Angular·SwiftUI·Jetpack Compose 렌더러, Slack·Teams·Discord·Telegram·WhatsApp 변환(`@openuidev/channels`), LangChain 어댑터가 있다. 이번에 돌린 것은 React와 channels(Slack·Teams·Discord)뿐이다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- `@openuidev/a2ui` 0.5.0은 "실험적인 A2UI v1.0 프로필"로, `createSurface`·`updateComponents`·액션·데이터 모델 봉투는 A2UI v1.0 그대로 두고 `components`에 OpenUI Lang 문자열을 넣는다. [source: 2026-12-16-openui | as-of: 2026-12-16]

## How to run

- `HOME=work/openui/home OPENUI_TELEMETRY_DEBUG=1 npm install @openuidev/react-lang @openuidev/react-ui @openuidev/lang-core @openuidev/cli ...` — 233패키지 21초, 디버그 모드라 텔레메트리는 찍기만 했다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- `openui --no-telemetry generate scripts/oui-entry.ts -o prompts/openui.txt --no-interactive` — 기본 라이브러리 프롬프트 36,182자, 326줄. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 측정: `claude -p --model claude-haiku-5-5 --system-prompt-file <형식 프롬프트> --tools "" --strict-mcp-config --setting-sources project --no-session-persistence --output-format stream-json --include-partial-messages --verbose`에 벤치마크 7개 프롬프트를 글자 그대로 넣었다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 렌더: `<ThemeProvider mode="light"><Renderer response={src} library={openuiLibrary} isStreaming onAction={...} onError={...} /></ThemeProvider>`. [source: 2026-12-16-openui | as-of: 2026-12-16]

## Observed results

- 시스템 프롬프트 입력 토큰(Claude, 빈 프롬프트 대비): OpenUI 14,478 · json-render 9,063 · A2UI JSON 16,990 · A2UI Express 7,435. 벤치마크 폴더의 옛 프롬프트는 13,080자로 지금 기본 라이브러리의 약 1/2.8이다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- README 벤치마크 파일을 tiktoken으로 다시 세면 README 숫자(4,800 대 10,180, −52.8%)가 그대로 나오고, Claude 토크나이저로는 7,783 대 16,437(−52.6%)이다. 벤치마크는 모델이 OpenUI Lang만 쓰고 다른 형식은 AST를 변환해 만든 것이다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 모델이 각 형식을 직접 쓰게 한 Haiku 실측은 4,202 대 10,045(−58.2%)였다. 과제별로는 표 251 대 289, 대시보드 687 대 2,035, 문의 폼 469 대 1,271(README "최대 67%"의 과제, 실측 −63%). [source: 2026-12-16-openui | as-of: 2026-12-16]
- 첫 글자→첫 화면 간격 중앙값: OpenUI 0.15초, json-render 0.43초, Express 0.81초, A2UI JSON 5.21초(SDK가 `createSurface` 하나가 닫혀야 내보냄). 응답 끝 중앙값 3.6 · 14.3 · 12.4 · 16.8초. [source: 2026-12-16-openui | as-of: 2026-12-16]
- Sonnet 5.5(대시보드·가격 페이지 1회씩): 화면 출력 OpenUI 2,697 · json-render 6,544 · A2UI JSON 5,892 · Express 3,007, 생각 0 · 697 · 1,099 · 1,104, 첫 화면 OpenUI 1.36·1.42초, json-render 2.1·8.0초, Express 6.1·11.4초, A2UI JSON 16.8·23.8초, 8/8 통과. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 실패 사례: OpenUI 대시보드 1회 `null-required:Col/data`(정의 안 된 열 참조, 화면은 그 열만 빠진 채 멀쩡해 보임), 상품 상세 1회 `type-mismatch:Stack/align`. A2UI JSON 표 2회는 UI 없이 마크다운 표로 답함(기본 카탈로그에 표 없음). [source: 2026-12-16-openui | as-of: 2026-12-16]
- 망가진 입력: 없는 컴포넌트·틀린 속성은 OpenUI가 `unknown-component`·`type-mismatch` 오류를 내고 그 조각만 버렸다. 끊긴 출력은 끊긴 곳까지 그렸고, 3,000행 표는 10행씩 "1 / 300" 페이지로 나눴고, 300단 중첩도 그렸다. 스크립트·HTML 문자열은 글자로만 보였다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- channels: Slack 프롬프트 13,690자(Teams 9,743, Discord 9,879). Haiku 차트 출력이 Slack `header`·`section` fields(`@Sum`이 `$304800` 계산)·`divider`·`data_visualization` 블록으로 바뀌었다. 폼은 모달 버튼이 되고 `buildModal`이 입력 5개 모달 JSON을 냈다. Teams에서는 폼이 빠지고 차트는 `https://openui-chart.invalid/chart_0` 자리표시자 이미지가 됐다. 웹 라이브러리 출력은 세 채널 모두 "Could not render UI". 실제 전송은 하지 않았다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- `@openuidev/a2ui`에 표준 A2UI JSON 컴포넌트를 넣으면 `VALIDATION_FAILED` "Invalid input: expected string, received object", basic 카탈로그 ID는 `UNSUPPORTED_CATALOG`로 거부했다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 번들(Vite 8 프로덕션, "hello" 최소 앱): 첫 화면 JS gzip OpenUI 608KB(압축 전 2,043KB), A2UI 265KB, json-render(shadcn 36종) 197KB, React만 66KB. OpenUI 전체는 1,653개 파일 2,861KB, CSS gzip 37KB. [source: 2026-12-16-openui | as-of: 2026-12-16]
- npm 배포 기록: `@openuidev/react-ui` 2026-03 첫 배포 후 57개 버전(최근 30일 12개, 최신 0.20.6), `react-lang` 31개(최근 30일 3개, 최신 1.3.0). [source: 2026-12-16-openui | as-of: 2026-12-16]

## Limits and gotchas

- Haiku 5.5의 생각(thinking)은 CLI로 끌 수 없어 기본값으로 쟀다. 생각 토큰 차이가 첫 화면 시간 차이의 큰 몫이라 다른 모델·설정에서는 결과가 달라질 수 있다(Sonnet에서는 json-render 생각이 크게 줄었다). [source: 2026-12-16-openui | as-of: 2026-12-16]
- 렌더러가 틀린 조각을 조용히 버려서 화면만으로는 실패를 알기 어렵다. `onError`의 구조화된 오류를 기록해야 한다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 기본 라이브러리를 다 실으면 프롬프트·번들이 크다. 필요한 컴포넌트만 고른 라이브러리의 크기는 재지 않았다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 채널마다 라이브러리·프롬프트가 따로라, 웹용 출력을 채널 엔진에 그대로 넣으면 그려지지 않는다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- `react-ui`는 0.x이고 배포가 잦다(30일 12번). 버전을 고정하고 올릴 때 화면을 다시 확인한다. [source: 2026-12-16-openui | as-of: 2026-12-16]

## Security and privacy

- `@openuidev/lang-core` postinstall이 기본으로 PostHog(프록시 경유)에 `openui_lang_core_installed` 이벤트를 보낸다: 소금 친 git origin SHA-256 프로젝트 ID(`project_id_source: git_origin`), 무작위 distinctId, Node·OS·패키지 관리자 버전, CI·Docker 여부. 상태는 `~/.config/openui/telemetry.json`. 끄기 `OPENUI_TELEMETRY_DISABLED=1` 또는 `DO_NOT_TRACK=1`, 확인만 `OPENUI_TELEMETRY_DEBUG=1`. 실행 중 텔레메트리는 opt-in. [source: 2026-12-16-openui | as-of: 2026-12-16]
- CLI는 별도로 PostHog에 사용 기록을 기본 전송하고 `--no-telemetry`로 끈다. `--agent-name` 옵션이 AI 에이전트에게 텔레메트리용 이름을 밝히라고 한다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 모델이 낸 URL 열기 동작은 앱의 `onAction` 핸들러에서 주소 종류(http, https 등)를 직접 확인해야 한다. 기본 채팅 UI는 이 확인을 하지 않으니 자기 핸들러를 쓰거나 감싸서 쓴다. 비교: [[a2ui]] 기본 함수는 허용 목록이 있고, [[json-render]] 링크는 React가 막는다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 스크립트 태그·이벤트 속성을 넣은 문자열은 `TextContent`·`MarkDownRenderer` 모두 글자로만 보였고 실행되지 않았다. [source: 2026-12-16-openui | as-of: 2026-12-16]

## Use cases

- 사내 지표 질문에 차트·표로 답하는 채팅: 대시보드·가격 페이지 정적 화면까지 확인했고, `Query()`로 실제 데이터를 부르는 부분은 해 보지 않았다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- Slack 봇 답을 Block Kit으로: 변환 JSON까지 확인, 전송은 안 했다. [source: 2026-12-16-openui | as-of: 2026-12-16]
- 생성 UI 형식을 고르기 전 같은 판 측정: 시스템 프롬프트만 바꾼 `claude -p` 스트림 녹화 → 공식 검증기 → 렌더러 재생. Haiku 84회에 약 $0.14. [source: 2026-12-16-openui | as-of: 2026-12-16]
- (아이디어) Fieldbook 질문하기 채팅(구조화 출력 → 서버가 A2UI v1.0 13종 카탈로그로 변환)을 OpenUI로 옮기기: 화면 자유도와 첫 화면 속도는 늘고, 프롬프트 토큰·오류 기록·URL 확인 핸들러는 직접 챙겨야 한다. [source: 2026-12-16-openui | as-of: 2026-12-16]

## Related

- [[json-render]] — 같은 판 비교: 출력 2.4배, 생각 토큰 있음, 첫 화면 9.6초, 번들 197KB.
- [[a2ui]] — 같은 판 비교(JSON·Express): SDK가 틀린 메시지를 통째로 거부, 기본 카탈로그에 표·차트 없음. `@openuidev/a2ui`는 A2UI 봉투를 빌린 OpenUI 프로필.
- [[ag-ui]] — 생성 UI 전송 층(README에 따르면 LangChain 어댑터가 AG-UI로 흘린다).
- [[mcp]] — `toolProvider`로 MCP 클라이언트를 붙여 `Query()`·`Mutation()`을 실행할 수 있다(문서 기준).
- [[cautions-low-3]] — 설치 텔레메트리 주의점.
- [[2026-12-16-openui]] — 원문 글.
