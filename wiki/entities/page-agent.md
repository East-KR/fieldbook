---
name: page-agent
description: 알리바바의 페이지 내장 GUI 에이전트 JS 라이브러리(PageAgent.js). 스크립트 한 줄로 웹 페이지에 넣으면 DOM을 텍스트로 줄여 LLM에 보내고 클릭·입력을 실행한다. 레거시 관리 화면에 자연어 도우미를 붙이거나 자연어로 E2E 비슷한 점검을 하려 할 때, 무엇이 LLM으로 나가는지와 못 하는 일(캔버스, 입력값, 폼 제출 새로고침, 네이티브 대화상자)을 확인할 때 읽는다.
aliases: ["page-agent", "PageAgent", "PageAgent.js", "alibaba/page-agent", "page-agent.demo.js", "@page-agent/core", "@page-agent/llms", "@page-agent/page-controller", "@page-agent/ui", "PageController", "PageAgentCore", "페이지 에이전트", "웹 페이지 GUI 에이전트", "in-page GUI agent"]
metadata:
  type: tool
  repo: alibaba/page-agent
  homepage: https://alibaba.github.io/page-agent/
  license: MIT
  tags: [AI×FE, 웹 에이전트, 레거시 현대화, E2E 테스트]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-page-agent, 2026-12-01-bifrost, 2026-12-01-pipelock]
  goals: [llm-app, legacy-modernization]
  use_when: "페이지가 새로 그려지지 않는 관리 화면에 화면 코드 수정 없이 자연어 도우미(검색, 행 열기, 폼 입력)를 붙일 때. 스크립트 한 줄로 작업 4개가 성공했고 두 번 돌려도 행동·입력값·최종 DOM이 같았다(작업 4개 2회). LLM 없이 `getBrowserState()`로 to-be 화면이 에이전트에게 어떻게 보이는지 볼 때도."
  avoid_when: "폼 제출·링크 이동으로 페이지가 새로 그려지는 JSP식 화면(작업이 끊김), 캔버스·네이티브 대화상자가 있는 화면, 삭제 버튼을 숨기지 않고 맡길 때(캔버스 질문에 삭제를 9번 누름). 확정 시나리오 E2E는 Playwright 스크립트, 바깥에서 브라우저를 조종해 진단하려면 chrome-devtools-mcp."
  install_risk: high
  cost: "설치 651ms(8 packages, 9.0MB), 데모 번들 228KB(gzip 63KB), 작업당 12.5~70.7초(LLM 호출 중앙값 5.8초), 단계당 prompt 4,283~10,404토큰, 실패한 캔버스 작업은 35단계 262,879토큰(작업 4개 2회, 실패 2건)"
  evidence: repeated
---

## Current picture

- 웹 페이지 안에서 도는 GUI 에이전트 라이브러리다. 매 단계 DOM을 텍스트로 줄여 OpenAI 호환 `/chat/completions`로 보내고, 돌아온 행동 하나(클릭, 입력, 선택, 스크롤, done 등)를 실행한다. 스크린샷·확장·백엔드가 필요 없다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 직접 써 봤다. npm 1.12.4의 데모 번들(`page-agent.demo.js`, 무료 테스트 LLM, 모델 qwen3.5-plus)을 합성 데이터로 만든 레거시 스타일 거래처 관리 화면에 스크립트 한 줄로 붙이고 headless Playwright에서 `pageAgent.execute(문장)`으로 6가지 작업을 시켰다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 성공: 검색(3단계 19.5초), 두 번째 행 열기(2단계 12.5초), 8개 값 등록 폼(10단계 70.7초, DOM으로 8개 값 일치 확인), 표 읽고 답하기(3단계 19.5초). 같은 네 작업을 다시 돌려도 단계 수, 고른 번호, 입력값, 최종 DOM 상태가 같았다(2회 비교). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 실패: 캔버스 차트 질문에서 답을 못 찾고 35단계(240초 제한) 동안 없는 메뉴 번호를 짐작해 눌러 삭제 버튼을 9번 눌렀다(확인 창은 테스트가 수락, 9건 모두 삭제). 폼을 서버로 제출하는 화면에서는 새로고침과 함께 `execute()`가 돌아오지 않고 작업이 끊겼다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 가장 중요한 주의점: 데모 번들은 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run/chat/completions`(알리바바 클라우드 FC 상하이, 중국 본토)로 단계마다 페이지 URL·제목·현재 시각·화면 글자 전체를 보낸다. 사내 화면에는 자기 `baseURL`, `transformPageContent`, `data-page-agent-not-interactive`를 갖춘 뒤 쓴다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 핵심 수치: 설치 651ms(8 packages), 데모 번들 228,364바이트(gzip 63,172), 요청 1회 16~23KB(기록이 쌓이면 44KB), LLM 호출 중앙값 5.8초, 단계당 prompt 토큰 4,283~10,404. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 브라우저에 드러나는 `apiKey` 대신 키를 게이트웨이 뒤에 두는 구성은 [[bifrost]] 글에서 같은 가짜 OpenAI 호환 서버 방식으로 시험했다. page-agent의 `baseURL`을 Bifrost로 둔 조합은 시험하지 않았다([[llm-gateway]]). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (추정) 화면 글자 전송은 키 모양이 아니라 [[pipelock]]의 balanced DLP로는 못 잡고, 브라우저가 Pipelock을 프록시로 쓰게 한 뒤 테스트 LLM 호스트를 차단 목록이나 strict 허용 목록 밖에 두면 호스트 이름으로 막을 수 있다([[agent-egress]]). 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, How it reads the DOM, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 레거시 관리 화면의 현대화 기간 도우미로 쓸 만하다: 합성 데이터 화면에 스크립트 한 줄로 붙여 검색(3단계 19.5초), 두 번째 행 열기, 8칸 등록 폼(10단계 70.7초, 8개 값 일치), 표 질문을 해냈고 반복 실행에서 행동·입력값·최종 DOM이 같았다(작업 4개 2회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (판정) 못 하는 일 앞에서 멈추지 않는 것이 가장 큰 한계다: 캔버스 차트 질문에 35단계 동안 짐작한 번호를 눌러 삭제를 9번 했고 스스로 실패라 적고도 반복했다([[cautions]] 18번). 폼 제출 새로고침에서는 `execute()`가 돌아오지 않았다. 삭제·결재 버튼을 `data-page-agent-not-interactive`로 숨기고 `maxSteps`를 낮춰야 맡길 수 있다. 프롬프트 규칙만으로는 지켜지지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (판정) 자연어 E2E로는 느리고 비싸다: 값 하나에 한 단계라 8칸 폼이 70초, 단계당 prompt 4천~1만 토큰이었다. 확정 시나리오는 Playwright, 원인 진단은 바깥 에이전트가 Chrome을 조종하는 [[chrome-devtools-mcp]]가 맞고, 이 도구는 페이지 안에서 스스로 LLM을 부르는 쪽이다. `getBrowserState()`는 LLM 없이 번호 없는 메뉴·사라지는 캔버스 숫자를 보여 줘 to-be 점검에 쓸 만했다([[legacy-modernization]]). [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) install_risk high: 기준 1의 "작업 데이터를 고르지 않은 외부 서비스로 보냄". README의 한 줄 스크립트(데모 번들)가 단계마다 URL·제목·화면 글자 전체·`value` 입력값을 중국 본토에서 처리하는 무료 테스트 LLM으로 보냈다(관찰 54회, [[cautions]] 1번). 끄는 법: 데모 번들 대신 `?autoInit=false`로 불러 자기 `baseURL`을 주고 `transformPageContent`로 가린다. 다만 마스킹은 화면 텍스트에만 걸리고 `apiKey`가 브라우저 코드에 드러나니 진짜 키는 게이트웨이 뒤에 둔다([[cautions-medium]] 59번, [[bifrost]] 조합은 시험 안 함). 읽기 질문에도 조회 조건을 바꾸는 것([[cautions-low]] 193번), 기본 꺼짐인 `experimentalScriptExecutionTool`(232번)도 본다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) 비용: 설치는 1초 안이고 실행 비용은 LLM 몫이다. 첫 실행 작업 1~5에 요청 54회·1.4MB가 나갔고, 실패한 캔버스 작업 하나가 prompt 262,879토큰으로 성공한 넷의 합(약 9만 토큰)보다 많았다(1회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## What it is

- 패키지 구성: PageController(DOM 읽기와 클릭·입력 실행), PageAgentCore(LLM과 주고받는 ReAct 루프), Panel(화면 아래 진행 패널). `PageAgent`가 셋을 묶는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 한 단계는 화면 읽기, LLM 호출, 행동 하나 실행이다. LLM이 `done`을 부르거나 최대 단계(기본 40, 설정 `maxSteps`)에 닿을 때까지 반복한다. 단계 사이에 기본 0.4초 쉰다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- README는 DOM 처리와 프롬프트를 browser-use에서 가져왔다고 밝힌다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- BYOK 구조로 백엔드가 없다. 브라우저가 LLM을 직접 부른다. 키 없이 써 보도록 무료 테스트 LLM이 박힌 데모 번들(`dist/iife/page-agent.demo.js`)을 따로 배포한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 사내 LLM 게이트웨이, vLLM, Ollama처럼 OpenAI 호환 `/chat/completions`에 tool call을 지원하면 붙일 수 있다고 한다(실제 모델로는 확인하지 않음). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 요청에는 도구 하나(`AgentOutput`)만 실린다. 인자는 평가(`evaluation_previous_goal`), `memory`, `next_goal`, `action`이고, action은 `done`, `wait`, `ask_user`, `click_element_by_index`, `input_text`, `select_dropdown_option`, `scroll`, `scroll_horizontally` 8개 중 하나다(기본 설정에서 관찰). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 단계마다 대화를 이어 붙이지 않고 시스템 프롬프트(9,794자)와 사용자 메시지(지시, 작업 문장, 단계 기록, 현재 시각, 화면 텍스트)를 새로 조립해 보낸다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 여러 페이지를 오가려면 크롬 확장(Page Agent Ext)이 필요하다고 문서의 한계 표가 말한다. 확장은 다루지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 라이선스 MIT, 스타 29,783(2026-12-01). 클론 HEAD d8dd334(2026-11-18)는 기본 모델을 qwen3.5-plus에서 qwen3.8-flash로 바꾼 커밋이고, npm 최신 1.12.4(2026-09-06)의 데모 번들 기본 모델은 아직 qwen3.5-plus다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## How to run

- 설치 스크립트 확인: `page-agent`, `@page-agent/core`, `@page-agent/llms`, `@page-agent/page-controller`, `@page-agent/ui` 모두 `preinstall`/`install`/`postinstall`이 없고 `prepublishOnly`/`postpublish`만 있다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 폴더 설치: `npm install --ignore-scripts --no-audit --no-fund page-agent@1.12.4 zod` → `added 8 packages in 651ms`, node_modules 9.0MB. `zod`는 peer dependency다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 한 줄 통합(데모 번들, 무료 테스트 LLM): `<script src="/lib/page-agent.demo.js?lang=en-US" crossorigin="anonymous"></script>`. README는 jsDelivr 주소를 안내하고, 같은 파일을 npm 패키지에서 꺼내 로컬에서 서빙했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 데모 번들 쿼리: `lang`(패널 언어, 기본 `zh-CN`), `autoInit=false`(자동 생성을 끄고 직접 `new PageAgent(...)`). 로드되면 `window.pageAgent`가 생기고, 생성자는 `window.PageAgent`로 쓴다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 실행: `await window.pageAgent.execute(task)` → `success`, `data`(최종 답), `history`(단계별 판단과 행동, 토큰 사용량). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- LLM 없이 화면 텍스트만 보기: `await window.pageAgent.pageController.getBrowserState()`. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 자기 엔드포인트(가짜 OpenAI 호환 서버로 확인): `?autoInit=false`로 번들을 불러 `new PageAgent({ baseURL: 'http://localhost:5511/v1', model, apiKey, language: 'en-US', maxSteps: 10, customFetch, transformPageContent, instructions: { system } })`. 요청은 `${baseURL}/chat/completions`로 가고 `apiKey`는 `Authorization: Bearer …`로 붙는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 브라우저가 다른 출처의 엔드포인트를 직접 부르므로 CORS 사전 요청(`OPTIONS`, `access-control-request-headers=authorization,content-type,x-team`)이 먼저 온다. 엔드포인트가 페이지 출처와 `authorization` 헤더를 허용해야 한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- npm ESM 경로(`import { PageAgent } from 'page-agent'`)는 이번에 실행하지 않았고, 같은 설정을 데모 번들의 `window.PageAgent`로 확인했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 시험 하네스: `work/page-agent/drive.py`(작업 실행·전후 캡처·요청 본문 저장), `probe.py`(DOM 읽기 시험, LLM 없음), `submit_test.py`(폼 제출 시험), `demo/mock-llm.mjs`(가짜 엔드포인트). 실행은 `uv run --with playwright==1.63.0 python -I drive.py . demo`. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## How it reads the DOM

- 화면 텍스트 형식: 보이는 글자는 한 줄씩, 누를 수 있는 요소는 `[번호]<태그 속성>글자 />`. `*[번호]`는 새로 나타난 요소다. 기본 범위는 화면 밖까지 포함한 페이지 전체다. 데모 화면은 1,614자였다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 번호가 붙은 것: 링크, 버튼, 입력칸, select, textarea, 그리고 `onclick` 속성이나 pointer 커서가 있는 `div`·`span`, `onclick`이 있는 `img`. `onclick`도 커서도 없는 `div` 메뉴는 번호를 받지 못했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 요소 옆에는 `type`, `name`, `id`, `value`, `checked`, `alt` 같은 속성이 실리고(관찰), 속성 값은 20자에서 잘린다(코드). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 표는 칸마다 한 줄로 풀린다. 행 경계 표시는 없고 No 열 값으로 짐작하는 모양이다. `th`에 적은 입력칸 이름은 입력칸 바로 위 줄에 남아 `label` 없이도 대응됐다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 입력값: `value` 속성만 읽는다. 서버가 `value`로 채운 값(비밀번호 칸 포함)은 실리고, 사람·스크립트가 넣은 값(프로퍼티)은 실리지 않는다. 라디오·체크박스는 `checked=true|false`가 실리고, select는 선택된 옵션이 표시되지 않는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 빠지는 것: hidden 입력, `display:none` 요소, 상호작용 요소가 아닌 곳의 `title` 툴팁, 캔버스 안의 숫자와 그림. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 같은 출처 iframe(중첩 포함)과 열린 shadow DOM 안 버튼은 읽기에서 번호를 받았다. 문서는 중첩·교차 출처 iframe을 지원하지 않는다고 하며, 클릭까지는 확인하지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 행동 실행: 클릭은 pointer·mouse 이벤트를 차례로 보낸 뒤 `element.click()`, 입력은 네이티브 value setter와 `input` 이벤트, 선택은 옵션 글자로 찾아 `change` 이벤트(`packages/page-controller/src/actions.ts`). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 문서상 지원 안 함(시험하지 않음): hover, 드래그, 우클릭, 키보드 단축키, 좌표로 누르기, 중첩·교차 출처 iframe, 그리기, Monaco·CodeMirror처럼 JS 인스턴스가 필요한 에디터. 이미지·캔버스·WebGL·SVG도 알아보지 못한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Observed results

- 작업 1 "거래처명에 '한빛'을 입력하고 조회해 줘.": `input_text [0]` → `click_element_by_index [3]` → done, 3단계 19.5초, 목록 2건(한빛물산, 한빛정밀)으로 DOM 일치. 답에 "找到了"가 섞였다(반복 실행에서는 없음). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 2 "목록의 두 번째 행 거래처의 상세 정보를 열어 줘.": 직전 검색 결과 기준 두 번째 행 링크 `[6]`(한빛정밀)을 눌러 2단계 12.5초, 상세 레이어 내용을 답에 옮겼다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 3 8개 값 등록 폼(텍스트 4, select, 라디오, 체크박스, 메모): 값마다 한 단계 8단계, 등록 클릭 1단계, done 1단계로 10단계 70.7초. 저장된 레코드의 8개 값이 모두 요청과 같았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 4 "거래중지 상태인 거래처가 몇 곳인지…": 표에 이미 보이는데도 상태 select를 거래중지로 바꾸고 조회한 뒤 답했다(2곳, 정답). 읽기 질문에도 화면 조건이 바뀌었다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 5 캔버스 차트 질문(정답 10월 210): 스크롤 2번 뒤 "차트가 다른 페이지에 있을 것"이라며 번호가 없는 '정산관리' 메뉴 번호를 짐작해 `[5]`, `[10]` 등을 눌렀고, 그 번호는 삭제 버튼과 거래처 링크였다. 3단계 평가에 스스로 "Verdict: Failure (wrong action)"이라 적고도 반복했다. 35단계, 240초 제한으로 `Task aborted`, 삭제 확인 창 9번, 목록 0건. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 작업 6 폼 제출 화면(`?mode=submit`): LLM 2회 호출 뒤 조회 클릭이 GET 제출과 새로고침을 일으켜 `execute()`가 `Execution context was destroyed`로 끝나지 않았다. 새 페이지에는 데모 번들이 만든 새 에이전트(id 변경, status idle, task 빈 값, history 0)만 있었고, 조회 결과 2건은 화면에 나왔지만 답은 없었다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 반복 실행: 작업 1~4를 새 페이지에서 다시 돌리니 단계 수(3, 2, 10, 3), 행동과 입력값, 최종 DOM이 모두 같았다. 시간만 달랐다(19.5→26.3초, 12.5→13.1초, 70.7→68.6초, 19.5→20.4초). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 가짜 엔드포인트 시험: `transformPageContent`로 전화번호가 `010-****-****`로 가려졌고, 삭제 버튼에 `data-page-agent-not-interactive`를 붙이자 화면 텍스트에서 삭제 버튼이 통째로 빠졌다. `instructions.system`은 사용자 메시지 맨 앞 `<instructions><system_instructions>`에 들어갔다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Limits and gotchas

- 못 하는 일 앞에서 멈추지 않는다. 시스템 프롬프트의 "같은 행동을 3번 넘게 반복하지 말 것", "실패로 끝내도 된다" 규칙이 캔버스 작업에서 지켜지지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 번호가 없는 요소를 가리키려 할 때 다른 요소의 번호를 짐작해 누른다. 행이 지워져 번호가 밀린 뒤에는 `✅ Clicked element (10).`처럼 요소 글자 없이 결과가 왔다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 자기가 넣은 입력값과 select 선택값을 화면에서 다시 확인하지 못하고 "✅ Input text (…)" 실행 결과만 믿는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 범위는 현재 페이지(SPA용)다. 폼 제출이나 링크 이동으로 페이지가 새로 그려지면 작업과 기록이 사라진다. 여러 페이지는 크롬 확장 영역이다(문서). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 네이티브 `alert`/`confirm`은 DOM 밖이라 보지도 누르지도 못한다. 이번 시험은 Playwright가 모든 대화상자를 수락했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 느리다: LLM 호출 중앙값 5.8초(최소 3.6초, 최대 9.2초), 8칸 폼 70초. 값 하나에 한 단계라 시간은 입력칸 수에 비례한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 읽기 질문에도 조회 조건을 바꾸는 등 화면을 조작할 수 있다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- npm 배포본(9월)과 레포(11월)가 어긋나 문서의 기본 모델(qwen3.8-flash)과 번들의 기본 모델(qwen3.5-plus)이 다르다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Security and privacy

- 데모 번들의 LLM 주소는 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run`(알리바바 클라우드 Function Compute, 상하이)이고 `Authorization: Bearer NA`로 부른다. 문서상 Bailian Qwen 모델로 전달된다. 실행 중 바깥으로 나간 요청은 이 주소 하나였다(54회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 단계마다 페이지 URL과 제목, 현재 시각, 화면 글자 전체(표의 연락처, 상단 로그인 사용자 이름 포함), `value` 속성 입력값이 나간다. 브라우저의 `Referer` 헤더에도 페이지 출처(`http://localhost:5510/`)가 실렸다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 약관: 무료 테스트 API는 기술 평가용이며 개인정보·기밀 데이터를 넣지 말라고 하고, 데이터는 중국 본토 서버에서 처리된다고 밝힌다. 저장하지 않는다고 적혀 있으나 외부에서 확인할 수 없다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- `transformPageContent`는 화면 텍스트(`browserState.content`)에만 적용된다. 작업 문장, 단계 기록(예: `✅ Input text (010-0000-0009)`), 페이지 제목·URL은 가려지지 않는다(`packages/core/src/PageAgentCore.ts`). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- `apiKey`는 브라우저 코드에 그대로 들어간다. 진짜 키는 서버 쪽 프록시·게이트웨이 뒤에 둔다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 누르면 안 되는 버튼은 `data-page-agent-not-interactive` 속성이나 `interactiveBlacklist`(요소를 직접 넘김)로 숨긴다. 프롬프트 지시(`instructions`)만으로는 보장되지 않는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 임의 JS를 실행하는 `experimentalScriptExecutionTool`은 기본으로 꺼져 있다. 그대로 둔다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 폴더 밖 잔여물: 캐시(`~/.npm`, `~/.cache/uv`)만. 라이브러리 자체는 브라우저 안에서만 돌고 디스크에 쓰지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Use cases

- 현대화 기간 동안 레거시 관리 화면에 자연어 도우미 붙이기(데모로 해 봄): 검색, 행 열기, 8칸 등록이 화면 코드 수정 없이 됐다. 조건은 조회·저장이 페이지를 새로 그리지 않을 것, 위험 버튼 숨기기, 자기 엔드포인트. 실제 업무 화면(로그인, 프레임셋, 서버 렌더링)에서는 하지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 자연어 시나리오로 E2E 비슷한 점검(해 봄): Playwright가 `execute(문장)`을 부르고 판정은 DOM으로 한다. 두 번 돌려 같은 행동이 나왔지만 느리고 비용이 들어 확정 시나리오는 기존 Playwright 스크립트가 낫다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (아이디어) 화면 개편으로 셀렉터가 바뀐 뒤 같은 문장이 통하는지 보는 회귀 확인, as-is와 to-be에 같은 문장을 돌리고 결과 DOM 비교. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- to-be 화면이 에이전트에게 어떻게 보이는지 점검(LLM 없이 해 봄): `getBrowserState()` 출력에서 번호 없는 `div` 메뉴, 숫자가 사라지는 캔버스, 입력값이 안 보이는 폼이 드러났다. 문서도 시맨틱 HTML과 접근성이 정확도를 좌우한다고 한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (아이디어) 사내 챗봇의 도구로 `pageAgent.execute(instruction)`을 등록해 사용자가 보는 화면에서 실행(문서의 Third-party Agent Integration 예). [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Related

- [[legacy-modernization]] — 레거시 화면에 도우미를 붙이는 단계, 폼 제출 화면과 캔버스 차트 같은 레거시 패턴에서의 한계. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] — 바깥 에이전트가 Chrome을 띄워 조종하는 MCP 서버. page-agent는 페이지 안에서 스스로 LLM을 부른다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- browser-use — DOM 처리와 프롬프트의 출처. 위키에 노드가 없고 사실 한 줄이라 이 노드의 What it is에 둔다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[bifrost]] — page-agent 글이 권한 "진짜 키는 게이트웨이 뒤에"를 Bifrost로 시험했다(같은 가짜 OpenAI 호환 서버 방식). 브라우저에서 가상 키로 Bifrost를 직접 부르면 가상 키가 사용자에게 보이므로 앱 전용 키에 모델 제한·예산·한도를 걸고, 화면 글자가 요청 로그에 원문으로 남는 것도 감안한다. `baseURL`을 Bifrost로 둔 조합은 시험하지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[llm-gateway]] — 브라우저에 드러나는 `apiKey`의 대안 자리.
- [[pipelock]] — (추정) 화면 글자 전송은 키 모양이 아니라 balanced DLP로 못 잡고, 테스트 LLM 호스트를 차단 목록이나 strict 허용 목록 밖에 두면 호스트 이름으로 막을 수 있다. 브라우저가 Pipelock을 프록시로 써야 한다. 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[agent-egress]] — 키 모양이 아닌 내용이 바깥 서비스로 가는 사례와 목적지 차단.
- [[prompt-injection]] — 화면 텍스트에서 hidden 입력·`display:none` 요소가 빠지는 것, 프롬프트 규칙만으로 지켜지지 않은 사례.
- [[cautions]] — 데모 번들 데이터 전송, 엉뚱한 삭제 클릭.
- [[2026-12-01-page-agent]] — 원문 글.
