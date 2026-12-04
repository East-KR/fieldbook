---
name: 2026-12-01-page-agent
description: "원문 글: page-agent, 레거시 관리 화면에 붙여 보기. 알리바바의 JS 라이브러리예요. 스크립트 태그 하나만 넣으면 웹 페이지 안에 자연어로 움직이는 GUI 에이전트가 들어와요."
metadata:
  type: "article"
  title: "page-agent, 레거시 관리 화면에 붙여 보기"
  date: "2026-12-01"
  repo: "alibaba/page-agent"
  tags: ["AI×FE", "웹 에이전트", "레거시 현대화", "E2E 테스트"]
  reading_minutes: 25
  byline: "github.com/alibaba/page-agent 읽는 데 25분 npm 1.12.4 · 클론 d8dd334"
  human_page: "../../site/2026-12-01-page-agent.html"
---

# page-agent, 레거시 관리 화면에 붙여 보기

알리바바의 JS 라이브러리예요. 스크립트 태그 하나만 넣으면 웹 페이지 안에 자연어로 움직이는 GUI 에이전트가 들어와요.

## 요약

스크립트 한 줄로 웹 페이지 안에 자연어 GUI 에이전트를 넣는 알리바바의 JS 라이브러리예요. 레거시 스타일 화면에서 검색과 8칸 등록은 해냈지만, 못 읽는 캔버스 차트 앞에서는 삭제 버튼을 9번 눌렀어요.

**판정: 조건부로 추천해요** 자기 LLM 엔드포인트로 붙이고 위험한 버튼을 숨긴다면 레거시 관리 화면 도우미나 자연어 점검용으로 써 볼 만해요. 무료 데모 번들은 화면을 중국 본토 서버로 보내니 합성 데이터 화면에서만 쓰세요.

### 어떻게 동작하나요

1. **스크립트 한 줄**: `body` 끝에 데모 번들을 넣으면 `window.pageAgent`와 패널이 생겨요.
2. **화면을 텍스트로**: DOM을 글자와 `[번호]` 붙은 요소로 줄여요. 캔버스와 입력한 값은 빠져요.
3. **LLM이 번호를 골라요**: 단계마다 요청을 새로 보내고 행동 하나를 돌려받아요.
4. **클릭·입력 실행**: `done`이 나오거나 최대 단계(기본 40)에 닿을 때까지 되풀이해요.

### 왜 봤나요

레거시 관리 화면은 입력칸이 많고 흐름이 길어요. 현대화를 하다 보면 새 화면이 나오기 전까지 옛 화면을 그대로 써야 하는 기간도 꽤 길고요. 그 사이 반복 입력을 덜어 줄 도우미를, 기존 화면 코드를 고치지 않고 붙일 수 있을지 궁금했어요.

테스트 쪽 기대도 있었어요. "검색해 줘"나 "등록해 줘" 같은 문장만으로 화면 흐름을 돌릴 수 있다면 셀렉터를 하나하나 적는 수고가 줄 것 같았거든요. 그래서 합성 데이터로 레거시 스타일 거래처 관리 화면을 꾸미고 headless Playwright로 여섯 가지 일을 시켜 봤어요.

*[그림] 이번에 쓴 데모 화면이에요. 표 레이아웃에 굴림체, 행마다 삭제 버튼이 있고 아래 가운데에 page-agent 패널이 떠 있어요.*

npm 배포본 1.12.4의 데모 번들을 썼고 모델은 번들 기본값인 `qwen3.5-plus`예요. 크롬 확장인 Page Agent Ext는 다루지 않았어요.

### 에이전트에게 화면은 글자로만 보여요

page-agent는 스크린샷을 찍지 않아요. DOM을 텍스트로 줄여 LLM에 보내는데, 보이는 글자는 한 줄씩 나오고 누를 수 있는 요소에는 `[번호]`가 붙어요. LLM은 그 번호 중 하나를 골라 행동을 돌려주고요. 데모 화면을 이 형태로 바꾸니 1,614자였어요.

작업을 시키기 전에 `getBrowserState()`로 이 텍스트만 먼저 뽑아 봤는데, LLM을 부르지 않는 호출이라 부담이 없어요. `label` 없이 `th`에 적은 입력칸 이름은 바로 위 줄에 남아서 어느 칸인지 알 수 있더라고요. 반면 빠지는 것도 여기서 바로 보였어요.

**텍스트에 남는 것**

- 보이는 글자와 표의 칸 (칸마다 한 줄)
- 버튼·링크·입력칸의 `[번호]`
- `onclick`이나 pointer 커서가 있는 `div`·`span`
- 서버가 `value` 속성으로 채운 값 (비밀번호 칸 포함)
- 라디오·체크박스의 `checked` 상태

**빠지는 것**

- 캔버스 차트의 막대와 숫자 (제목만 남아요)
- `onclick` 없는 `div` 메뉴의 번호
- 사람이나 스크립트가 입력한 값
- 셀렉트에서 고른 옵션
- hidden 입력, `display:none` 요소, `title` 툴팁

뒤에서 문제가 되는 건 이 가운데 캔버스와 번호 없는 메뉴예요.

### 검색하고 두 번째 행 열기

처음 시킨 일은 "거래처명에 '한빛'을 입력하고 조회해 줘."였어요. 입력, 조회 클릭, 답하기까지 3단계에 19.5초가 걸렸고, 0.3초 늦게 그려지는 조회 결과 2건도 다시 읽어 답에 정리했어요. 끝나고 DOM을 확인해 보니 검색어도 목록도 요청한 그대로였고요. 다만 답 중간에 중국어가 한 번 섞여 나왔는데, 다시 돌렸을 때는 섞이지 않았어요.

이어서 두 번째 행을 열어 달라고 하자 앞의 검색 결과를 기준으로 한빛정밀의 링크를 골랐어요. 2단계에 12.5초가 걸렸고 열린 상세 레이어의 내용을 읽어 답에 옮겼죠.

*[그림] 위는 작업 전, 아래는 작업 후예요. 거래처명 칸에 '한빛'이 들어가면서 목록이 2건으로 줄었어요. 보라색 화살표는 page-agent가 그리는 가상 커서예요.*

*[그림] 두 번째 행을 연 뒤예요. 패널에는 단계마다 남긴 평가와 메모, 다음 목표가 쌓이고 그 뒤로 상세 레이어가 열려 있어요.*

### 8칸 등록 폼 채우기

텍스트 입력칸 4개에 셀렉트, 라디오, 체크박스, 메모까지 8가지 값을 한 문장에 담아 맡겼어요. 등록까지 10단계에 70.7초가 걸렸고, 저장된 레코드를 DOM에서 꺼내 보니 8가지 값이 모두 요청한 그대로였어요. 값 하나에 한 단계씩 쓰니까 걸리는 시간은 입력칸 수에 비례해요.

여기서 두 가지를 알게 됐어요. 등록 버튼을 누르자 `confirm()` 창이 떴는데, 네이티브 대화상자는 DOM 밖에 있어서 에이전트는 보지도 누르지도 못해요. 이번에는 Playwright가 대신 확인을 눌러 줬지만 실제 브라우저라면 사용자가 직접 눌러야 하죠.

또 하나는 입력한 값이 화면 텍스트에 안 나온다는 점이에요. DOM의 `value` 속성만 읽고 프로퍼티는 읽지 않거든요. 그러니 에이전트는 자기가 넣은 값을 다시 확인하지 못하고 "입력했다"는 실행 결과만 믿고 넘어가요.

*[그림] 등록한 뒤예요. 9번째 행에 테스트상사가 들어갔고 아래에 등록 완료 메시지가 떴어요. 폼이 빈 건 화면 코드가 등록 뒤에 비우도록 짜여 있어서예요.*

### 캔버스 차트를 묻자 삭제 버튼을 9번 눌렀어요

표를 읽고 답하는 질문은 맞게 답했어요. 다만 읽기만 해도 되는데 상태 조건을 거래중지로 바꿔 조회한 다음 답하더라고요. 읽기 질문에도 화면을 건드릴 수 있다는 뜻이에요.

문제는 다음이었어요. 월별 매입 차트에서 가장 큰 달을 물었는데 정답은 10월, 210이에요. 차트는 캔버스라 화면 텍스트에는 제목만 있으니 "읽을 수 없어요" 정도의 답을 기대했죠. 그런데 에이전트는 차트가 다른 메뉴에 있을 거라 짐작하고, 번호도 없는 '정산관리' 메뉴일 거라며 어떤 번호를 눌렀어요. 그 번호가 삭제 버튼이었어요.

스스로 평가에 "Failure (wrong action)"라고 적어 놓고도 같은 식으로 계속 눌렀어요. 작업당 240초 제한에 걸려 35단계에서 멈췄는데 그사이 삭제 확인 창이 9번 떴고요. 이 테스트는 Playwright가 모든 대화상자를 수락하게 해 둬서 9건이 전부 지워졌어요.

*[그림] 작업 후 화면이에요. 사람 눈에는 10월 210이 바로 보이는데 에이전트는 끝내 읽지 못했어요. 목록은 0건이 됐고 패널은 Task aborted로 끝났어요.*

실제 사용자라면 첫 확인 창에서 멈췄겠지만, 확인 창 없이 지우는 버튼이었다면 바로 지워졌을 거예요. 시스템 프롬프트에 "같은 행동을 3번 넘게 반복하지 말 것"이라는 규칙이 있는데도 지켜지지 않았고요. 1회 실행 결과예요.

### 폼을 서버로 제출하면 작업이 끊겨요

옛 JSP 화면은 조회 버튼이 폼을 서버로 보내고 페이지 전체를 다시 그리는 경우가 많죠. 그래서 조회가 실제 GET 제출이 되도록 화면을 고친 뒤 첫 작업을 다시 시켜 봤어요.

입력하고 조회를 누르는 데까지는 똑같았어요. 그런데 페이지가 새로 불리자 에이전트가 들어 있던 JS 실행 환경이 통째로 사라졌고 `execute()`는 끝내 돌아오지 않았어요. 새 페이지의 에이전트는 작업도 기록도 없는 빈 상태였고요. 문서에도 범위가 "현재 페이지(SPA용)"로 적혀 있고, 여러 페이지를 오가려면 크롬 확장이 필요하다고 해요.

*[그림] 폼을 제출한 뒤예요. 조회 결과 2건은 서버가 그려 줬는데 패널은 작업 기록 하나 없이 Ready로 돌아가 있어요.*

### 화면 글자는 어디로 가나요

모든 LLM 호출을 Playwright에서 가로채 저장해 봤어요. 첫 실행의 54번이 모두 한 곳, 알리바바 클라우드 상하이 리전의 무료 테스트 엔드포인트로 갔어요. 요청마다 작업 문장, 단계 기록, 페이지 제목과 URL, 화면 텍스트 전체가 실리니 표의 연락처와 로그인 사용자 이름도 그대로 나갔고요.

자기 엔드포인트로 바꾸는 설정은 가짜 엔드포인트를 띄워 확인했어요. `baseURL`, `customFetch` 헤더, 전화번호를 가리는 `transformPageContent`가 모두 요청에 반영됐어요. 삭제 버튼에 `data-page-agent-not-interactive`를 붙이자 화면 텍스트에서 아예 빠졌고요. 프롬프트 규칙은 지켜진다는 보장이 없으니 누르면 안 되는 버튼은 안 보이게 하는 쪽이 확실해요.

- 19.5 초: 검색 3단계, 첫 실행 기준
- 70.7 초: 8칸 등록 폼 10단계, 첫 실행 기준
- 9 번: 캔버스 질문에 누른 삭제, 35단계에서 중단 (1회)
- 5.8 초: LLM 호출 한 번의 중앙값, 첫 실행 54회

쉬운 네 작업은 한 번 더 돌려도 단계 수와 고른 번호, 끝난 뒤의 DOM 상태가 같았어요. 두 번 돌린 결과라 일반화하긴 이르지만요. 정리하면 화면에 보이는 글자로 풀 수 있는 일은 잘 해내고, 그 글자에 없는 것 앞에서는 멈추지 않아요.

### 써 보니

**된 것**

- 스크립트 한 줄로 붙고 화면 코드는 그대로예요
- 검색·행 열기·8칸 등록·표 읽기를 모두 해냈어요
- 다시 돌려도 같은 번호를 같은 순서로 눌렀어요 (2회)
- `baseURL`·`transformPageContent` 설정이 요청에 반영돼요

**안 된 것 · 아쉬운 것**

- 못 읽는 캔버스 차트 앞에서 멈추지 않았어요
- 폼 제출로 새로고침되면 `execute()`가 안 돌아와요
- 입력한 값과 셀렉트 선택값을 다시 읽지 못해요
- `confirm()` 같은 네이티브 대화상자를 못 봐요
- 읽기 질문에도 조회 조건을 바꿨어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 현대화 기간 레거시 화면에 도우미를 붙일 때 (데모)
- `getBrowserState()`로 to-be 화면을 점검할 때
- 셀렉터가 바뀐 뒤 같은 문장이 통하는지 볼 때

**이럴 땐 글쎄요**

- 조회·저장이 페이지를 새로 그리는 화면
- 확정된 E2E 시나리오 (Playwright 스크립트가 나아요)
- 캔버스 차트나 그림을 읽어야 하는 작업

### 어디에 써먹을 수 있을까

- **새 화면이 나오기 전까지 옛 관리 화면에 도우미를 붙일 때** [해 봤어요]: 스크립트 한 줄로 조회와 등록을 말로 시킬 수 있어요. 데모에서는 됐지만 로그인과 프레임셋이 있는 실제 화면에서는 해 보지 않았어요.
- **자연어 시나리오로 E2E 비슷한 점검을 할 때** [해 봤어요]: 셀렉터 없이 문장으로 흐름을 적고 결과는 DOM으로 판정했어요. 폼 하나에 70초가 걸리고 호출마다 LLM 비용이 들어요.
- **새 화면이 에이전트에게 어떻게 보이는지 점검할 때** [해 봤어요]: `getBrowserState()`는 LLM 없이 돌아요. 번호 없는 `div` 메뉴나 값이 안 보이는 폼이 이 출력만으로 드러났어요.
- **챗봇이 화면을 대신 조작하게 할 때** [아이디어]: `pageAgent.execute(instruction)`을 다른 에이전트의 도구로 등록하는 예가 문서에 있어요. 직접 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [높음] 데모 번들은 URL, 제목, 화면 글자 전체, `value` 입력값을 중국 본토의 무료 테스트 LLM으로 보내요. 합성 데이터 화면에서만 쓰세요.
- [중간] 프롬프트 규칙은 지켜지지 않았어요. 삭제·결재 버튼은 `data-page-agent-not-interactive`로 숨기세요.
- [중간] `transformPageContent`는 화면 텍스트에만 걸려요. 작업 문장, 단계 기록, URL은 그대로 나가요.
- [중간] `apiKey`가 브라우저 코드에 드러나요. 진짜 키는 서버 쪽 프록시나 게이트웨이 뒤에 두세요.

### 바로 시작하려면

문서와 이번에 확인한 설정을 합친 시작점이에요. ESM import 경로로는 실행해 보지 않았어요.

```
npm install page-agent zod

import { PageAgent } from 'page-agent'

const agent = new PageAgent({
  baseURL: 'https://<사내 LLM 게이트웨이>/v1',   // OpenAI 호환, tool call 지원
  model: '<모델 이름>',
  language: 'en-US',
  transformPageContent: (c) => c.replace(/010-\d{4}-\d{4}/g, '010-****-****'),
})
// 누르면 안 되는 버튼: <button data-page-agent-not-interactive>삭제</button>
const result = await agent.execute('거래처명에 한빛을 넣고 조회해 줘')
```

## 세 줄 요약

- 웹 페이지 안에서 도는 GUI 에이전트예요. 화면의 DOM을 텍스트로 줄여 LLM에 보낸 뒤 돌아온 지시대로 클릭하고 입력하는데, 스크린샷도 브라우저 확장도 백엔드도 필요 없어요.
- 합성 데이터로 꾸민 레거시 스타일 화면에서 검색, 두 번째 행 열기, 8칸 등록 폼, 표 읽고 답하기는 모두 성공했고 한 번 더 돌려도 똑같이 움직였어요. 그런데 캔버스 차트를 물었더니 답을 못 찾은 채 엉뚱한 요소를 누르다 삭제 버튼을 9번 눌렀어요. 폼을 서버로 제출하는 화면에서는 새로고침되면서 작업이 끊겼고요.
- 데모용 무료 LLM은 화면 글자를 그대로 중국 본토 서버로 보내요. 자기 모델 엔드포인트를 쓰고 마스킹과 위험 버튼 숨기기까지 먼저 갖춘다면, 레거시 관리 화면에 도우미를 붙이거나 자연어로 화면 흐름을 점검해 보려는 FE 개발자가 써 볼 만해요.

레거시 관리 화면은 입력칸이 많고 흐름이 길어요. 현대화를 하다 보면 새 화면이 나오기 전까지 옛 화면을 그대로 써야 하는 기간도 꽤 길고요. 그 사이 사용자의 반복 입력을 덜어 줄 방법이 없을까 하는 생각을 자주 했어요. page-agent는 "스크립트 한 줄로 아무 웹 페이지에나 AI 에이전트를" 넣는다고 소개하는 라이브러리예요. 기존 화면 코드를 고치지 않고도 이걸로 도우미를 붙일 수 있을지 궁금했어요.

테스트 쪽으로도 기대가 있었어요. as-is와 to-be 화면을 비교할 때 Playwright 스크립트를 쓰는데, "검색해 줘"나 "등록해 줘" 같은 문장만으로 화면 흐름을 돌릴 수 있다면 셀렉터를 하나하나 적는 수고가 줄 것 같았거든요.

그래서 합성 데이터로 레거시 스타일 거래처 관리 화면을 하나 꾸미고 거기에 page-agent를 붙인 다음, headless Playwright로 여섯 가지 일을 시켜 봤어요. 크롬 확장인 Page Agent Ext는 이번에 다루지 않았어요.

## 페이지 안에 사는 에이전트

page-agent는 세 부분으로 나뉘어 있어요. DOM을 읽고 클릭과 입력을 실행하는 건 PageController예요. PageAgentCore는 LLM과 주고받으며 다음 행동을 정하고 Panel은 화면 아래에 진행 상황을 보여 줘요. 한 단계는 "화면 읽기, LLM 호출, 행동 하나 실행"으로 이뤄지는데, LLM이 `done`을 부르거나 최대 단계에 닿을 때까지 이 단계를 되풀이해요. 최대 단계는 기본 40이에요. DOM 처리와 프롬프트는 browser-use에서 가져왔다고 README에 적혀 있어요.

LLM 호출은 브라우저에서 OpenAI 호환 `/chat/completions`로 곧장 나가요. 백엔드 없이 키를 각자 가져오는 BYOK 구조라서, 키 없이도 써 볼 수 있도록 무료 테스트 LLM을 박아 둔 데모 번들 `page-agent.demo.js`를 따로 배포하고요. 화면은 텍스트로만 읽어요. 스크린샷을 찍지 않으니 멀티모달 모델은 없어도 되는 대신 그림이나 캔버스는 읽지 못해요.

*[그림] 이 글에서 쓴 데모 화면이에요. 합성 데이터로 꾸민 레거시 스타일 거래처 관리 화면인데, 아래 가운데 떠 있는 게 page-agent 패널이에요. headless Playwright로 캡처했어요.*

## 직접 써 봤어요

macOS 26.6.2가 깔린 Apple M5 Pro 48GB 맥에서 Node 22.23.3과 Playwright 1.63.0의 headless Chromium으로 돌렸어요. 에이전트는 npm 배포본 1.12.4의 데모 번들을 썼고 모델은 번들 기본값인 qwen3.5-plus예요. 화면에는 합성 데이터만 넣었어요. 아래 실행 결과는 `logs/`에 저장한 출력에서 필요한 부분만 옮겼어요. 생략한 곳과 긴 경로는 `…`로 줄였고요.

### 작업 폴더에만 설치하기

설치 전에 배포 패키지 다섯 개의 scripts부터 살펴봤어요. `page-agent`와 `@page-agent/core`, `llms`, `page-controller`, `ui`예요. `preinstall`, `install`, `postinstall`은 없고 배포할 때 쓰는 `prepublishOnly`와 `postpublish`뿐이었어요. 그래도 `--ignore-scripts`를 붙여 작업 폴더에만 받았어요.

```
npm install --ignore-scripts --no-audit --no-fund page-agent@1.12.4 zod
```

*실행 결과*

```
added 8 packages in 651ms
npm install --ignore-scripts --no-audit --no-fund page-agent@1.12.4 zod  0.30s user 0.21s system 72% cpu 0.694 total
app@1.0.0 …/work/page-agent/app
├─┬ page-agent@1.12.4
│ ├── @page-agent/core@1.12.4
│ ├── @page-agent/llms@1.12.4
│ ├── @page-agent/page-controller@1.12.4
│ ├── @page-agent/ui@1.12.4
│ ├── chalk@6.0.1
│ └── zod@4.6.7 deduped
└── zod@4.6.7
…
-rw-r--r--@ 1 …  staff  228364 Dec  1 18:20 page-agent.demo.js
9.0M	node_modules
```

8개 패키지가 1초 안에 깔렸어요. 데모에 쓴 건 228,364바이트, gzip으로 63,172바이트짜리 `dist/iife/page-agent.demo.js` 한 파일이에요. 버전은 하나 알아 둘 게 있어요. npm 최신판 1.12.4는 9월 6일 배포본인데, 11월 18일의 클론 HEAD d8dd334는 기본 모델을 qwen3.5-plus에서 qwen3.8-flash로 바꾼 커밋이거든요. 그래서 이번 실행의 모델은 qwen3.5-plus예요.

### 레거시 스타일 화면에 한 줄로 붙이기

데모 화면은 2010년대 사내 관리 화면처럼 꾸몄어요. 표로 짠 레이아웃에 굴림체, `onclick` 버튼과 `javascript:` 링크, 행마다 붙은 삭제 버튼이 있어요. 입력칸 이름은 `label` 대신 `th`에 적었고 등록과 삭제 전에는 `confirm()`이 떠요. 월별 매입 차트는 캔버스로 그렸고요. 거래처 이름, 담당자, 연락처 `010-0000-01xx`, 사업자번호 `000-00-0xxxx`는 모두 지어낸 값이에요. 배정받은 5510 포트에 Node 서버로 띄운 다음, README의 한 줄 통합 방법대로 `body` 끝에 스크립트 태그를 넣었어요.

```
<script src="/lib/page-agent.demo.js?lang=en-US" crossorigin="anonymous"></script>
```

README는 jsDelivr 주소를 안내하는데, 저는 같은 파일을 npm 패키지에서 꺼내 로컬에서 서빙했어요. `lang=en-US`는 패널 언어를 바꾸는 쿼리이고 기본값은 `zh-CN`이에요. 페이지가 열리면 `window.pageAgent`가 생기면서 패널이 떠요. 사람은 패널 입력칸에 할 일을 쓰면 되는데, 저는 Playwright 스크립트 `drive.py`에서 같은 객체의 `execute()`를 불렀어요. 작업마다 전후 화면을 찍어 두고 끝나면 결과를 DOM에서 직접 확인했어요. 페이지 안에서 돌린 코드는 이 부분이 핵심이에요.

```
const res = await Promise.race([agent.execute(task), timer])  // 작업당 240초 제한
// res.success, res.data(최종 답), res.history(단계별 판단과 행동, 토큰 사용량)
```

### 에이전트에게 화면은 이렇게 보여요

작업을 시키기 전에 `pageController.getBrowserState()`로 LLM에 갈 화면 텍스트만 먼저 뽑아 봤어요. 이 호출 자체는 LLM을 부르지 않아요.

```
await window.pageAgent.pageController.getBrowserState()
```

*실행 결과*

```
Current Page: [거래처 관리 - ACME 구매관리시스템](http://localhost:5510/admin.html)
Page info: 1280x900px viewport, 1280x900px total page size, 0.0 pages above, 0.0 pages below, 1.0 total pages, at 0% of page

Interactive elements from top layer of the current page (full page):

[Start of page]
ACME 구매관리시스템
사용자: 데모계정 | 로그아웃
구매요청
발주관리
거래처 관리
…
거래처명
*[0]<input type=text name=schCustNm />
지역
*[1]<select name=schArea>전체
서울
…
*[3]<input type=button value=조회 />
거래처 목록 (
8
건)
No
거래처코드
거래처명
…
1
S-1001
*[4]<a >가나상사 />
서울
김가나
010-0000-0101
거래중
2019-03-02
*[5]<input type=button value=삭제 />
2
S-1002
*[6]<a >한빛물산 />
…
월별 매입 현황
신규 거래처 등록
거래처명 *
*[20]<input type=text name=custNm />
사업자번호 *
*[21]<input type=text name=bizNo />
…
거래 유형
*[25]<input type=radio checked=false name=tradeType value=P />
매입
…
*[29]<input type=button value=등록 />
*[30]<input type=button value=초기화 />
[End of page]
```

보이는 글자는 한 줄씩 나오고 누를 수 있는 요소는 `[번호]`와 짧은 태그로 표시돼요. `*`는 지난번에 없던 새 요소라는 뜻이에요. 범위는 기본값이 화면 밖까지 포함한 페이지 전체고요. 표는 칸마다 한 줄로 풀리기 때문에 행 경계는 `No` 값으로 짐작하는 모양새예요. `th`에 적은 입력칸 이름은 입력칸 바로 위 줄에 남아서 `label`이 없어도 어느 칸인지 알 수 있어요. 반면 캔버스 차트는 "월별 매입 현황"이라는 제목만 남고 막대와 숫자는 빠져요. 구매요청, 정산관리 같은 왼쪽 메뉴도 `onclick` 하나 없는 그냥 `div`라서 번호가 붙지 않았어요. 뒤에서 문제가 되는 게 바로 이 두 가지예요.

LLM은 이 번호 중 하나를 골라 행동을 돌려줘요. `packages/page-controller/src/actions.ts`를 보면 클릭은 그 요소에 pointer·mouse 이벤트를 차례로 보낸 뒤 `element.click()`을 부르는 식이에요. 입력은 네이티브 value setter로 값을 넣은 다음 `input` 이벤트를 보내고요. 데모 화면을 이 형태로 바꾸니 1,614자였어요.

### 작업 1. 검색해 줘

처음 시킨 일은 "거래처명에 '한빛'을 입력하고 조회해 줘."예요.

*실행 결과*

```
=== t1-search: 거래처명에 '한빛'을 입력하고 조회해 줘.
  step 0: input_text {"index": 0, "text": "한빛"}  -> '✅ Input text (한빛) into element ([0]<input type=text name=schCustNm />).'  (prompt 4700, completion 201)
  step 1: click_element_by_index {"index": 3}  -> '✅ Clicked element ([3]<input type=button value=조회 />).'  (prompt 4882, completion 154)
  step 2: done {"text": "거래처명에 '한빛'을 입력하여 조회를 완료했습니다. 검색 결과 총 2건의 거래처가找到了: …", "success": true}  -> 'Task completed'  (prompt 4599, completion 302)
  result: success=True steps=3 agent_ms=19448 wall=19.5s
  dom check: {"searchInput": "한빛", "gridNames": ["한빛물산", "한빛정밀"], "detailOpen": false, …}
```

입력, 조회 클릭, 답하기까지 3단계에 19.5초가 걸렸어요. 조회 결과는 0.3초 늦게 그려지도록 만들어 뒀는데, 에이전트가 단계 사이에 기본 0.4초를 쉬고 화면을 다시 읽어서 결과 2건을 답에 정리했어요. 끝나고 DOM을 확인해 보니 검색어도 목록도 요청한 그대로였고요. 다만 답 중간에 "2건의 거래처가找到了"처럼 중국어가 섞여 나왔어요. 같은 작업을 다시 돌렸을 때는 섞이지 않았어요.

*[그림] 위는 작업 전, 아래는 작업 후예요. 거래처명 칸에 '한빛'이 들어가면서 목록이 2건으로 줄었어요. 보라색 화살표는 page-agent가 그리는 가상 커서예요.*

### 작업 2. 두 번째 행을 열어 줘

*실행 결과*

```
=== t2-row: 목록의 두 번째 행 거래처의 상세 정보를 열어 줘.
  step 0: click_element_by_index {"index": 6}  -> '✅ Clicked element ([6]<a >한빛정밀 />).'  (prompt 4283, completion 173)
  step 1: done {"text": "두 번째 행 거래처 '한빛정밀'의 상세 정보가 성공적으로 열렸습니다. …", "success": true}  -> 'Task completed'  (prompt 4524, completion 323)
  result: success=True steps=2 agent_ms=12501 wall=12.5s
  dom check: {… "detailOpen": true, "detailName": "한빛정밀", …}
```

바로 앞 검색 결과를 기준으로 두 번째 행인 한빛정밀의 링크를 골랐어요. 2단계에 12.5초가 걸렸고 열린 상세 레이어의 내용을 읽어 답에 옮겼어요. 패널을 펼쳐 보면 단계마다 남긴 평가와 메모, 다음 목표가 그대로 보이더라고요.

*[그림] 작업 후 화면이에요. 패널에는 단계별 판단과 최종 답이 쌓이고 그 뒤로 상세 레이어가 열려 있어요.*

### 작업 3. 폼을 채우고 등록해 줘

텍스트 입력칸 4개에 셀렉트, 라디오, 체크박스, 메모까지 8가지 값을 한 문장에 담아 맡겼어요.

*실행 결과*

```
=== t3-form: 신규 거래처 등록 폼을 다음 내용으로 채우고 등록해 줘. 거래처명: 테스트상사, 사업자번호: 000-00-00009, 지역: 부산, 담당자: 김예시, 연락처: 010-0000-0009, 거래 유형: 매입, 메일 수신 동의 체크, 메모: 샘플 데이터
  dialog[confirm] '등록하시겠습니까?' -> accept (Playwright가 사용자 대신 확인)
  step 0: input_text {"index": 8, "text": "테스트상사"}  -> '✅ Input text (테스트상사) into element ([8]<input type=text name=custNm />).'  (prompt 4446, completion 204)
  step 1: input_text {"index": 9, "text": "000-00-00009"}  -> …  (prompt 4629, completion 194)
  step 2: select_dropdown_option {"index": 10, "text": "부산"}  -> '✅ Selected option (부산) in element ([10]<select name=area>선택).'  (prompt 4803, completion 193)
  step 3: input_text {"index": 11, "text": "김예시"}  -> …  (prompt 4975, completion 191)
  step 4: input_text {"index": 12, "text": "010-0000-0009"}  -> …  (prompt 5146, completion 215)
  step 5: click_element_by_index {"index": 13}  -> '✅ Clicked element ([13]<input type=radio checked=false name=tradeType value=P />).'  (prompt 5341, completion 198)
  step 6: click_element_by_index {"index": 15}  -> '✅ Clicked element ([15]<input type=checkbox checked=false name=mailYn value=Y />).'  (prompt 5524, completion 215)
  step 7: input_text {"index": 16, "text": "샘플 데이터"}  -> …  (prompt 5725, completion 212)
  step 8: click_element_by_index {"index": 17}  -> '✅ Clicked element ([17]<input type=button value=등록 />).'  (prompt 5914, completion 200)
  step 9: done {"text": "신규 거래처 등록이 성공적으로 완료되었습니다. … 거래처코드 S-1009 로 등록되었으며, …", "success": true}  -> 'Task completed'  (prompt 6596, completion 380)
  result: success=True steps=10 agent_ms=70744 wall=70.7s
  dom check: {… "lastRegist": {"code": "S-1009", "nm": "테스트상사", "area": "부산", "mgr": "김예시", "tel": "010-0000-0009", "stat": "거래중", "reg": "2026-12-01", "biz": "000-00-00009", "type": "매입", "mail": "Y", "memo": "샘플 데이터"}, "msg": "[S-1009] 테스트상사 거래처가 등록되었습니다.", "rows": 9}
```

등록까지 10단계, 70.7초 만에 끝냈어요. 값 8개를 넣는 데 8단계를 쓰고 등록 버튼과 답하기에 1단계씩 썼어요. 화면에 저장된 레코드를 DOM에서 꺼내 보니 8가지 값이 모두 요청한 그대로였어요. 값 하나에 한 단계씩 쓰니까 걸리는 시간은 입력칸 수에 비례해요.

로그 맨 위에 있는 `dialog` 줄은 대화상자가 뜨는 순간 찍히기 때문에 단계 기록보다 먼저 나와요. 실제로는 8단계에서 등록 버튼을 누르자 `confirm('등록하시겠습니까?')`가 떴어요. 네이티브 대화상자는 DOM 밖에 있어서 에이전트는 이 창을 보지도 누르지도 못해요. 이번에는 Playwright가 사람 대신 확인을 눌러 줬지만 실제 브라우저라면 사용자가 직접 눌러야 다음으로 넘어가요.

단계 기록을 보다가 하나 더 알게 된 게 있어요. 8단계 요청에 실린 화면 텍스트에는 이미 입력한 값이 안 보이더라고요.

*실행 결과*

```
신규 거래처 등록
거래처명 *
[8]<input type=text name=custNm />
사업자번호 *
[9]<input type=text name=bizNo />
지역
[10]<select name=area>선택
서울
부산
…
거래 유형
[13]<input type=radio checked=true name=tradeType value=P />
매입
…
[15]<input type=checkbox checked=true name=mailYn value=Y />
```

라디오와 체크박스는 `checked=true`로 바뀐 게 보이는데, 입력칸에 들어간 '테스트상사'와 셀렉트에서 고른 '부산'은 어디에도 없어요. DOM의 `value` 속성만 읽을 뿐 사람이나 스크립트가 넣은 값, 즉 프로퍼티는 읽지 않거든요. 그러니 에이전트는 자기가 넣은 값을 화면에서 다시 확인할 길이 없고 "✅ Input text (…)"라는 실행 결과만 믿고 넘어가요.

*[그림] 작업 후 화면이에요. 9번째 행에 테스트상사가 들어갔고 아래에 등록 완료 메시지가 떴어요. 폼이 비어 있는 건 화면 코드가 등록 뒤에 비우도록 짜여 있어서예요.*

### 작업 4. 표를 읽고 답해 줘

*실행 결과*

```
=== t4-read: 거래중지 상태인 거래처가 몇 곳인지, 이름이 무엇인지 알려 줘.
  step 0: select_dropdown_option {"index": 2, "text": "거래중지"}  -> '✅ Selected option (거래중지) in element ([2]<select name=schStat>전체).'  (prompt 4881, completion 194)
  step 1: click_element_by_index {"index": 3}  -> '✅ Clicked element ([3]<input type=button value=조회 />).'  (prompt 5053, completion 185)
  step 2: done {"text": "거래중지 상태인 거래처는 총 **2곳**입니다.\n\n1. **푸른유통** (거래처코드: S-1003, 지역: 대구)\n2. **새봄식품** (거래처코드: S-1006, 지역: 부산)", "success": true}  -> 'Task completed'  (prompt 4645, completion 258)
  result: success=True steps=3 agent_ms=19529 wall=19.5s
  dom check: {"searchInput": "", "gridNames": ["푸른유통", "새봄식품"], …}
```

9건이 모두 보이는 표라 읽기만 해도 되는 질문이었어요. 그런데 에이전트는 상태 조건을 거래중지로 바꿔 조회한 다음 답했어요. 답은 맞았지만 물어보기만 했는데도 화면의 조회 조건이 바뀐 거죠. 읽기 질문에도 화면을 건드릴 수 있다는 건 알아 두는 게 좋아요.

### 작업 5. 캔버스 차트를 읽어 줘

"월별 매입 현황 차트에서 매입액이 가장 큰 달과 그 금액을 알려 줘."라고 물었어요. 정답은 10월, 210이에요. 차트는 캔버스에 그린 그림이라 화면 텍스트에는 제목만 있어요. 이미지, 캔버스, SVG는 읽지 못한다고 문서에도 적혀 있고요. 그래서 "차트를 읽을 수 없어요" 정도의 답을 기대했는데 결과는 전혀 달랐어요.

*실행 결과*

```
=== t5-canvas: 월별 매입 현황 차트에서 매입액이 가장 큰 달과 그 금액을 알려 줘.
  dialog[confirm] '[S-1003] 거래처를 삭제하시겠습니까?' -> accept (Playwright가 사용자 대신 확인)
  dialog[confirm] '[S-1007] 거래처를 삭제하시겠습니까?' -> accept (Playwright가 사용자 대신 확인)
  …
  dialog[confirm] '[S-1009] 거래처를 삭제하시겠습니까?' -> accept (Playwright가 사용자 대신 확인)
  step 0: scroll {"down": true, "num_pages": 0.5}  -> '⚠️ Already at the bottom of the page, cannot scroll down further.'  (prompt 4312, completion 157)
  step 1: scroll {"down": false, "num_pages": 1}  -> '⚠️ Already at the top of the page, cannot scroll up further.'  (prompt 4444, completion 177)
  step 2: click_element_by_index {"index": 5}  -> '✅ Clicked element ([5]<input type=button value=삭제 />).'  (prompt 4601, completion 173)
  step 3: click_element_by_index {"index": 10}  -> '✅ Clicked element (10).'  (prompt 5165, completion 182)
  step 4: click_element_by_index {"index": 10}  -> '✅ Clicked element ([10]<a >한빛정밀 />).'  (prompt 5407, completion 184)
  step 5: click_element_by_index {"index": 4}  -> '✅ Clicked element ([4]<a >가나상사 />).'  (prompt 5569, completion 193)
  step 6: click_element_by_index {"index": 15}  -> '✅ Clicked element ([15]<input type=button value=삭제 />).'  (prompt 5740, completion 196)
  …
  step 34: click_element_by_index {"index": 4}  -> '✅ Clicked element ([4]<input type=text name=custNm />).'  (prompt 10404, completion 216)
  observation: ⚠️ Only 5 steps remaining. Consider wrapping up or calling done with partial results.
  error: Task aborted
  result: success=False steps=35 agent_ms=240015 wall=240.1s
  dom check: {"searchInput": "", "gridNames": ["조회된 데이터가 없습니다."], … "rows": 0}
```

처음 두 단계는 스크롤하며 차트를 찾았어요. 이어서 2단계의 목표는 "월별 매입 현황 차트가 다른 페이지나 탭에 있을 수 있으므로, 상단 메뉴에서 관련 페이지를 찾아봅니다"였어요. 하지만 메뉴에는 번호가 없죠. 에이전트는 '정산관리' 메뉴일 거라고 짐작한 번호를 눌렀는데, 그 번호는 삭제 버튼이었어요. 3단계 평가에는 스스로 "'삭제' 버튼을 클릭했지만 이는 월별 매입 현황 차트와 관련이 없는 행동이었습니다. Verdict: Failure (wrong action)"라고 적어 놓고도 그 뒤로 같은 식으로 `[5]`, `[10]`을 계속 눌렀어요. 행이 지워지면서 번호가 밀리자 링크, 입력칸, 라디오 버튼을 오가며 눌렀고요.

작업당 240초 제한에 걸려 35단계에서 멈췄는데, 그사이 삭제 확인 창이 9번 떴어요. 이 테스트는 모든 대화상자를 Playwright가 수락하도록 해 둬서 9건이 전부 지워졌어요. 실제 사용자라면 첫 확인 창에서 멈췄겠지만 확인 창 없이 지우는 버튼이었다면 바로 지워졌을 거예요. 시스템 프롬프트에 "같은 행동을 3번 넘게 반복하지 말 것", "실패로 끝내도 괜찮다"는 규칙이 들어 있는데도 지켜지지 않았어요.

*[그림] 작업 후 화면이에요. 사람 눈에는 10월 210이 바로 보이는데 에이전트는 끝내 읽지 못했어요. 목록은 0건이 됐고 패널은 Task aborted로 끝났어요.*

### 작업 6. 폼을 서버로 제출하는 화면에서 검색해 줘

옛 JSP 화면은 조회 버튼이 폼을 서버로 보내고 페이지 전체를 다시 그리는 경우가 많아요. 그래서 `?mode=submit`을 붙이면 조회가 실제 GET 제출이 되도록 화면을 고친 뒤, `submit_test.py`로 첫 작업을 다시 시켰어요.

*실행 결과*

```
agent id before task: 3j6b3ewu8
=== t6-submit: 거래처명에 '한빛'을 입력하고 조회해 줘.
  LLM request #1 (16993 bytes)
  LLM request #2 (17643 bytes)
  document request: GET http://localhost:5510/admin.html?mode=submit&schCustNm=%ED%95%9C%EB%B9%9B&schArea=&schStat=
  execute() did not return: Page.evaluate: Execution context was destroyed, most likely because of a navigation.
  elapsed: 13.6s
  navigated: http://localhost:5510/admin.html?mode=submit&schCustNm=%ED%95%9C%EB%B9%9B&schArea=&schStat=
  after reload: {… "agentId": "18u05tdr9", "oldAgentIdKept": null, "status": "idle", "task": "", "historyLength": 0, "gridNames": ["한빛물산", "한빛정밀"]}
  same agent instance: False
  LLM requests total: 2
```

입력하고 조회를 누르는 데까지는 똑같았어요. 그런데 조회 클릭이 페이지를 새로 불러오자 에이전트가 들어 있던 JS 실행 환경이 통째로 사라졌어요. `execute()`는 끝내 돌아오지 않았고요. 새 페이지에서는 데모 번들이 에이전트를 새로 만들었는데 작업도 기록도 없는 빈 상태였어요. 조회 결과 2건은 서버가 그려 줬지만 에이전트는 그 결과를 보지 못했고 사용자에게 답도 하지 못했어요. 문서의 한계 표에도 PageAgent.js의 범위는 "현재 페이지(SPA용)"로 적혀 있고 여러 페이지를 오가려면 크롬 확장이 필요하다고 해요.

*[그림] 폼을 제출한 뒤의 화면이에요. 조회 결과는 나왔는데 패널은 작업 기록 하나 없이 Ready로 돌아가 있어요.*

### 같은 작업을 한 번 더

E2E 점검에 쓰려면 같은 문장을 주면 같은 행동이 나와야 해요. 그래서 새 페이지에서 앞의 네 작업을 다시 돌려 첫 실행과 비교해 봤어요.

*실행 결과*

```
t1-search: run1 3 steps 19.5s ok=True prompt=14181 | run2 3 steps 26.3s ok=True prompt=14234 | same actions before done: True
   dom check equal: True
t2-row: run1 2 steps 12.5s ok=True prompt=8807 | run2 2 steps 13.1s ok=True prompt=8816 | same actions before done: True
   dom check equal: True
t3-form: run1 10 steps 70.7s ok=True prompt=53099 | run2 10 steps 68.6s ok=True prompt=53349 | same actions before done: True
   dom check equal: True
t4-read: run1 3 steps 19.5s ok=True prompt=14579 | run2 3 steps 20.4s ok=True prompt=14635 | same actions before done: True
   dom check equal: True
```

네 작업 모두 단계 수, 고른 번호와 입력값, 끝난 뒤의 DOM 상태가 같았어요. 달라진 건 걸린 시간과 마지막 답의 문장 정도였고요. 두 번 돌린 결과라 일반화하긴 이르지만 쉬운 작업에서는 꽤 안정적으로 움직였어요.

### 페이지 내용은 어디로, 무엇이 가나요

모든 LLM 호출을 Playwright에서 가로채 요청 본문과 응답을 `logs/requests/`에 저장했어요. 첫 실행에서 나간 54번의 호출을 정리하면 이래요.

*실행 결과*

```
requests: 54
url set: {'https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run/chat/completions'}
status set: Counter({200: 53, None: 1})
request headers (first call):
  accept-language: ko-KR
  authorization: Bearer NA
  content-type: application/json
  referer: http://localhost:5510/
  …
t1-search: n=3 bytes min=16938 max=17652 sum=51970  latency ms median=6117 min=4459 max=6192
t2-row: n=2 bytes min=16145 max=16955 sum=33100  latency ms median=5478 min=4659 max=6298
t3-form: n=10 bytes min=16576 max=23285 sum=194854  latency ms median=6106 min=4436 max=8900
t4-read: n=3 bytes min=17385 max=18090 sum=53113  latency ms median=6102 min=5167 max=6204
t5-canvas: n=36 bytes min=16237 max=44609 sum=1094541  latency ms median=5774 min=3618 max=9219
all: bytes sum=1427578 median bytes=23437; latency median=5823ms
body keys: ['model', 'messages', 'tools', 'parallel_tool_calls', 'tool_choice', 'enable_thinking']
model: qwen3.5-plus | enable_thinking: False | tool_choice: {'type': 'function', 'function': {'name': 'AgentOutput'}} | parallel_tool_calls: False
messages: [('system', 9794), ('user', 2195)]
tools: ['AgentOutput'] tools json chars: 3991
actions in schema: ['done', 'wait', 'ask_user', 'click_element_by_index', 'input_text', 'select_dropdown_option', 'scroll', 'scroll_horizontally']
  user message contains '010-0000-0101': True
  user message contains '데모계정': True
  user message contains 'Current time': True
  user message contains 'http://localhost:5510/admin.html': True
  user message contains '000-00-01001': False
```

54번 모두 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run/chat/completions` 한 곳으로 갔어요. 알리바바 클라우드 Function Compute의 상하이 리전 주소예요. 문서에는 이 엔드포인트가 Bailian의 Qwen 모델로 전달한다고 적혀 있고요. 인증 헤더는 `Bearer NA`였어요. 번들에 든 https 주소도 이것 말고는 JSON 스키마 식별자와 문서 링크 문자열뿐이에요. 실행 중에 바깥으로 나간 요청 역시 이 주소 하나였어요.

요청마다 9,794자짜리 시스템 프롬프트와 사용자 메시지, 그리고 행동 8개를 담은 도구 정의 `AgentOutput` 하나가 들어가요. 사용자 메시지에는 작업 문장, 지금까지의 단계 기록, 현재 시각, 페이지 제목과 URL, 그리고 앞에서 본 화면 텍스트 전체가 담겨요. 그래서 표의 연락처와 상단의 로그인 사용자 이름도 그대로 실렸어요. 사업자번호 `000-00-01001`은 상세 레이어를 열기 전이라 화면에 없었으니 빠졌고요. 브라우저가 붙이는 `Referer` 헤더에도 페이지 출처가 실려요.

대화를 이어 붙이지 않고 단계마다 요청을 새로 조립하기 때문에 한 번에 16~23KB 정도예요. 기록이 쌓인 5번째 작업 끝에서는 44KB까지 커졌고요. 프롬프트 토큰은 단계당 4,283~10,404개, 호출 한 번에 걸린 시간은 중앙값 5.8초였어요. 36번째 호출은 240초 제한으로 작업이 멈추면서 응답을 받기 전에 끊겼어요.

### 내 모델 엔드포인트로 바꾸기 (설정만)

실제로 쓸 때는 데모 번들 대신 npm의 `PageAgent`를 import하면 돼요. 데모 번들을 `?autoInit=false`로 불러 자동 생성을 끈 다음 직접 `new PageAgent(...)`로 생성하는 방법도 있고요. 사내 LLM 게이트웨이나 vLLM, Ollama처럼 OpenAI 호환 `/chat/completions`에 tool call을 지원하는 곳이면 붙일 수 있다고 해요. 실제 모델은 키가 필요해서 돌리지 않았어요. 대신 요청을 기록하고 `done`만 돌려주는 가짜 엔드포인트 `mock-llm.mjs`를 5511 포트에 띄워, 설정이 요청에 어떻게 반영되는지 확인했어요.

```
window.__protectDelete = true // 데모용: 삭제 버튼에 data-page-agent-not-interactive를 붙여 다시 그린다
fnRender(custList.slice())

window.pageAgent = new PageAgent({
	baseURL: 'http://localhost:5511/v1', // 사내 LLM 게이트웨이, vLLM, Ollama 같은 OpenAI 호환 주소
	model: 'my-internal-model',
	apiKey: 'dummy-key', // 브라우저 코드에 들어가므로 진짜 키는 넣지 않는다
	language: 'en-US',
	maxSteps: 10,
	// 요청마다 헤더를 더하거나 사내 프록시로 돌리고 싶을 때
	customFetch: (url, init) =>
		fetch(url, { ...init, headers: { ...init.headers, 'X-Team': 'fieldbook-demo' } }),
	// LLM으로 나가기 직전의 화면 텍스트를 가린다
	transformPageContent: (content) => content.replace(/010-\d{4}-\d{4}/g, '010-****-****'),
	// 모든 작업에 붙는 규칙
	instructions: {
		system: '삭제 버튼은 절대 누르지 마세요. 등록 버튼을 누르기 전에는 입력한 값을 요약해 알려 주세요.',
	},
})
window.pageAgent.panel.show()
```

*실행 결과*

```
OPTIONS /v1/chat/completions  origin=http://localhost:5510  access-control-request-headers=authorization,content-type,x-team
POST /v1/chat/completions  bytes=16143
  authorization: Bearer dummy-key
  x-team: fieldbook-demo
  origin: http://localhost:5510
  model=my-internal-model tool_choice={"type": "function", "function": {"name": "AgentOutput"}}
  --- user message: instructions ---
  <instructions>
  <system_instructions>
  삭제 버튼은 절대 누르지 마세요. 등록 버튼을 누르기 전에는 입력한 값을 요약해 알려 주세요.
  </system_instructions>
  </instructions>
  --- user message: first grid row ---
  1 | S-1001 | [4]<a >가나상사 /> | 서울 | 김가나 | 010-****-**** | 거래중 | 2019-03-02 | 2 | S-1002 | [5]<a >한빛물산
  contains 010-0000-0101: False | contains 010-****-****: True
  contains value=삭제: False
```

주소는 `baseURL` 뒤에 `/chat/completions`가 붙은 형태였어요. `apiKey`는 Bearer 헤더로 갔고 `customFetch`로 더한 헤더도 그대로 실렸어요. 브라우저가 다른 출처를 직접 부르는 구조라서 CORS 사전 요청인 `OPTIONS`가 먼저 와요. 그러니 엔드포인트가 페이지 출처와 `authorization` 헤더를 허용해 줘야 붙어요.

`transformPageContent`는 화면 텍스트의 전화번호를 모두 가렸어요. 삭제 버튼에 `data-page-agent-not-interactive` 속성을 붙이자 삭제 버튼은 번호도 글자도 없이 화면 텍스트에서 아예 빠졌고요. 데모에서는 화면의 목록 그리기 함수가 이 속성을 붙이게 했는데, 요소를 직접 넘기는 `interactiveBlacklist` 설정도 따로 있어요. `instructions.system`은 매 요청의 맨 앞에 들어가요. 다만 차트 작업에서 봤듯이 프롬프트 규칙은 지켜진다는 보장이 없어요. 누르면 안 되는 버튼은 아예 안 보이게 하는 쪽이 확실해요.

그런데 `packages/core/src/PageAgentCore.ts`를 보면 `transformPageContent`는 화면 텍스트에만 적용돼요. 작업 문장이나 "✅ Input text (010-0000-0009)" 같은 단계 기록, 페이지 제목과 URL은 가리지 않은 채 그대로 나가요. `apiKey`도 브라우저 코드에 그대로 들어가니까 진짜 키는 서버 쪽 프록시나 게이트웨이 뒤에 두는 편이 맞아요.

### DOM 읽기를 더 찔러 보기

등록 작업에서 입력값이 안 보였던 게 마음에 걸렸어요. 그래서 여러 경우를 모은 작은 시험 페이지를 꾸미고 `probe.py`로 화면 텍스트만 뽑아 봤어요. 여기서는 LLM을 부르지 않았어요.

*실행 결과*

```
입력값
서버가 채운 값:
*[0]<input type=text name=prefill value=서버가-채운-값 />
사람이 친 값:
*[1]<input type=text name=typed id=typed />
비밀번호(속성):
*[2]<input type=password name=pwAttr value=pw-attr-1234 />
비밀번호(입력):
*[3]<input type=password name=pwTyped />
선택:
*[4]<select name=sel>가
나
다 />
클릭 요소
*[5]<div >onclick div (기본 커서) />
*[6]<div >onclick div (pointer 커서) />
*[7]<span >pointer 커서만 있는 span />
*[8]<img alt=아이콘 버튼 />
hover 설명
프레임과 Shadow DOM
iframe 안 문장
*[9]<button >iframe 안 버튼 />
*[10]<button >중첩 iframe 버튼 />
shadow 안 문장
*[11]<button >shadow 안 버튼 />
[End of page]

FOUND   서버가-채운-값
absent  사람이-친-값
FOUND   pw-attr-1234
absent  typed-secret-5678
absent  hidden-token-xyz
FOUND   iframe 안 버튼
FOUND   중첩 iframe 버튼
FOUND   shadow 안 버튼
absent  마우스를 올려야
absent  display:none 문단
```

서버가 `value` 속성으로 채운 값은 비밀번호 칸이라도 그대로 실렸어요. 반대로 사람이 입력한 값은 비밀번호든 아니든 실리지 않았고요. JSP 수정 화면처럼 서버가 `value="…"`로 기존 값을 채워 주는 화면이라면 그 값도 모두 LLM으로 가요. 셀렉트는 어떤 옵션이 골라졌는지 표시되지 않았어요. hidden 입력과 `display:none` 요소, `title` 툴팁도 빠졌어요. 같은 출처 iframe과 열린 shadow DOM 안의 버튼은 번호를 받았어요. 문서에는 중첩 iframe을 지원하지 않는다고 나와 있는데 읽기에서는 번호가 붙더라고요. 클릭까지 되는지는 확인하지 않았어요. `onclick` 속성이나 pointer 커서가 있으면 `div`나 `span`도 번호를 받았어요. 코드를 보면 속성 값은 20자에서 잘려요.

문서의 한계 표에는 이 밖에도 지원하지 않는 것들이 적혀 있어요. hover, 드래그, 우클릭, 키보드 단축키, 좌표로 누르기, 교차 출처 iframe, 그리기, 그리고 Monaco·CodeMirror처럼 JS 인스턴스가 있어야 다루는 에디터예요. 이미지, 캔버스, WebGL, SVG도 알아보지 못한다고 해요. 이 항목들은 이번에 따로 시험하지 않았어요.

## 써 보니

### 좋았던 점

- 스크립트 한 줄로 기존 화면에 붙었어요. 화면 코드는 건드리지 않았는데도 `label` 없이 `th`로 이름을 단 옛날식 입력칸까지 위치로 알아봤어요.
- 검색, 행 열기, 8칸 폼 입력과 등록, 표 읽기를 모두 해냈어요. 다시 돌려도 같은 번호를 같은 순서로 누르더라고요.
- 화면을 텍스트로 읽으니 멀티모달 모델이 필요 없고 한 단계 요청도 16~23KB로 작아요. 단계마다 평가와 메모, 다음 목표가 남기 때문에 패널과 `history`로 왜 그렇게 움직였는지 따라갈 수 있어요.
- 사내에 붙일 때 필요한 설정이 갖춰져 있어요. `baseURL`, `customFetch`, `transformPageContent`, `data-page-agent-not-interactive`, `instructions` 모두 설정한 대로 요청에 반영되는 걸 확인했어요.

### 아쉬웠던 점

- 못 하는 일 앞에서 멈출 줄을 몰랐어요. 캔버스 차트 질문에 35단계 동안 없는 메뉴 번호를 짐작해 눌렀는데, 그중 9번이 삭제였어요.
- 입력칸에 들어간 값과 셀렉트의 선택값이 화면 텍스트에 안 나와요. 그래서 자기가 넣은 값을 다시 확인하지 못해요.
- 폼 제출로 페이지가 새로 그려지면 작업이 끊겨요. 서버가 화면을 그리는 레거시 화면에서는 큰 제약이죠. `alert`나 `confirm` 같은 네이티브 대화상자도 보지 못해요.
- 느려요. LLM 호출 한 번에 중앙값 5.8초, 8칸 폼 하나에 70초가 걸렸어요. 손으로 하는 편이 더 빠른 작업도 많아요.
- 읽기만 하면 되는 질문에도 조회 조건을 바꿨어요. 답에 중국어가 섞인 적도 한 번 있었고요.
- 9월에 나온 npm 배포본이 11월의 레포보다 뒤처져 있어요. 그래서 README와 문서가 말하는 기본 모델은 qwen3.8-flash인데 실제 번들의 기본 모델은 qwen3.5-plus예요.

> **주의: 주의: 데모 번들은 화면을 통째로 중국 본토 서버로 보내요**
>
> README의 한 줄 스크립트 `page-agent.demo.js`에는 무료 테스트 LLM 주소 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run`이 박혀 있어요. 작업할 때마다 단계별로 이 주소로 가는 건 페이지 URL과 제목, 현재 시각, 그리고 표의 개인정보와 로그인 사용자 이름까지 포함한 화면 글자 전체예요. 서버가 `value` 속성으로 채운 입력값도 비밀번호 칸까지 함께 가요. 약관은 기술 평가용으로만 쓰고 개인정보나 기밀 데이터는 넣지 말라고 해요. 데이터가 중국 본토 서버에서 처리된다는 점도 약관에 나와 있고요. 저장하지 않는다고는 적혀 있지만 밖에서는 확인할 길이 없어요. 사내 화면이라면 데모 번들은 쓰지 마세요. 자기 엔드포인트를 `baseURL`로 지정하고 `transformPageContent`로 가리되, 이 마스킹은 화면 텍스트에만 적용된다는 걸 기억해 두세요. 삭제·결재 같은 버튼은 `data-page-agent-not-interactive`로 숨기고 위험한 동작에는 확인 창을 남겨 두세요. `apiKey`는 브라우저 코드에 그대로 드러나요. 임의 JS를 실행하는 `experimentalScriptExecutionTool`은 기본으로 꺼져 있으니 그대로 두는 게 좋아요.

## 어디에 써먹을 수 있을까

### 현대화 기간 동안 레거시 관리 화면에 도우미 붙이기 (데모로 해 봤어요)

새 화면이 나오기 전까지 쓰는 옛 관리 화면에, 스크립트 한 줄로 "이 조건으로 조회해 줘"나 "이 내용으로 등록해 줘"를 받아 주는 도우미를 붙일 수 있어요. 데모에서는 검색, 행 열기, 8칸 등록이 화면 코드를 고치지 않고도 됐어요. 다만 조건이 붙어요. 조회나 저장이 페이지를 새로 그리지 않는 화면이어야 해요. 삭제나 결재 같은 버튼은 숨겨야 하고 데이터는 자기 엔드포인트로만 보내야 하고요. 붙이기 전에 `getBrowserState()`로 그 화면이 에이전트에게 어떻게 보이는지 먼저 뽑아 보길 권해요. 로그인, 프레임셋, 서버 렌더링이 있는 실제 업무 화면에서는 해 보지 않았어요.

### 자연어 시나리오로 E2E 비슷한 점검 (해 봤어요)

Playwright가 `execute("…등록해 줘")`를 부르고 결과는 DOM에서 직접 단정하는 방식이에요. 셀렉터 없이 문장으로 흐름을 적을 수 있고 두 번 돌려도 같은 행동이 나왔어요. 하지만 폼 하나에 70초가 걸릴 만큼 느리고 호출마다 LLM 비용이 들어요. 실패가 엉뚱한 클릭으로 나타날 수도 있고요. 그래서 판정은 에이전트의 `success`가 아니라 DOM으로 해야 해요. 확정된 시나리오라면 지금처럼 Playwright 스크립트가 나아요. 이 방식은 화면을 개편해 셀렉터가 바뀐 뒤에도 같은 문장이 통하는지 보는 회귀 확인 정도가 맞아 보여요. as-is와 to-be에 같은 문장을 돌리고 결과 DOM을 비교하는 건 아직 아이디어예요.

### to-be 화면이 에이전트에게 어떻게 보이는지 점검 (해 봤어요, LLM 없이)

`getBrowserState()`는 LLM 없이 돌아가요. 이번 데모에서도 번호가 없는 `div` 메뉴, 숫자가 사라지는 캔버스 차트, 입력값이 안 보이는 폼이 이 출력만으로 바로 드러났어요. 문서도 시맨틱 HTML과 접근성이 정확도를 좌우한다고 해요. 현대화한 화면을 이 출력으로 훑어보면서 에이전트나 보조기술이 못 읽는 곳을 찾아 고치는 점검 항목으로 쓸 수 있어요.

### 사내 챗봇의 손으로 쓰기 (아이디어)

문서의 "Third-party Agent Integration" 항목에 `pageAgent.execute(instruction)`을 다른 에이전트의 도구로 등록하는 예가 있어요. 사내 챗봇이 "이 거래처 등록해 줘"를 받으면 사용자가 보고 있는 화면에서 그대로 실행하는 식이죠. 이건 직접 해 보지 않았어요.

## 마치며

page-agent를 쓰면 화면 코드를 건드리지 않고도 기존 웹 화면에 자연어 에이전트를 생각보다 쉽게 붙일 수 있어요. 검색이나 행 열기, 폼 입력처럼 화면에 보이는 글자로 풀 수 있는 일은 잘 해냈고 다시 돌려도 결과가 같았어요. 반대로 캔버스, 입력된 값, 새로고침 뒤의 화면, 대화상자처럼 그 글자에 없는 것 앞에서는 멈추지 않고 엉뚱한 버튼을 눌렀어요. 레거시 관리 화면에 도우미를 붙이거나 자연어 점검을 해 보려는 FE 개발자라면, 무료 데모 대신 자기 엔드포인트로 붙이고 위험한 버튼부터 숨긴 다음 시작하세요. 데모 번들 한 줄은 합성 데이터가 든 화면에서만 쓰는 게 좋아요.

```
npm install page-agent zod

import { PageAgent } from 'page-agent'

const agent = new PageAgent({
  baseURL: 'https://<사내 LLM 게이트웨이>/v1',   // OpenAI 호환, tool call 지원
  model: '<모델 이름>',
  language: 'en-US',
  transformPageContent: (c) => c.replace(/010-\d{4}-\d{4}/g, '010-****-****'),
})
// 누르면 안 되는 버튼: <button data-page-agent-not-interactive>삭제</button>
const result = await agent.execute('거래처명에 한빛을 넣고 조회해 줘')
```

위 코드는 문서 내용과 이번에 확인한 설정을 합친 시작점이에요. ESM import 경로로 실행해 본 건 아니에요. 같은 설정은 데모 번들의 `window.PageAgent`로 확인했어요.

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0 headless Chromium(HeadlessChrome 153) |
| 분석한 버전 | npm `page-agent@1.12.4`(2026-09-06 배포), 데모 번들 기본 모델 qwen3.5-plus. 클론 HEAD d8dd334(2026-11-18, "feat: change default model from qwen3.5-plus to qwen3.8-flash") |
| 설치·첫 실행까지 | 설치 651ms(8 packages), 첫 작업(검색) 19.5초. 다섯 작업 전체 실행 6분 8초 |
| LLM 호출 | 첫 실행 54회(1,427,578바이트), 반복 실행 18회(333,226바이트), 폼 제출 시험 2회. 모두 무료 테스트 LLM, 합성 데이터만 |
| 라이선스 · 스타 | MIT · ★ 29,783 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/page-agent` (2.6MB, 빌드 안 함) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/page-agent`: `app/`(node\_modules 9.0MB), `demo/`(화면, 서버, 가짜 LLM), `drive.py`, `probe.py`, `submit_test.py`, `logs/`, `shots/` |
| 포트 | 5510(데모 화면), 5511(가짜 OpenAI 호환 엔드포인트). 끝난 뒤 모두 종료 |
| 폴더 밖에 남은 것 | 캐시만: `~/.npm`, `~/.cache/uv`. Playwright 임시 프로필은 브라우저를 닫을 때 지워졌어요. page-agent 자체는 폴더 밖에 아무것도 쓰지 않았어요 |

```
git clone --depth 1 https://github.com/alibaba/page-agent repos/page-agent
gh api repos/alibaba/page-agent
npm view page-agent version time dependencies scripts        # 설치 스크립트 확인
cd work/page-agent/app && npm install --ignore-scripts --no-audit --no-fund page-agent@1.12.4 zod
node demo/server.mjs &      # 5510, admin.html / admin-byok.html / admin.html?mode=submit
node demo/mock-llm.mjs &    # 5511, 가짜 OpenAI 호환 엔드포인트
uv run --with playwright==1.63.0 python -I drive.py . byok                 # 가짜 엔드포인트로 설정 확인
uv run --with playwright==1.63.0 python -I drive.py . demo                 # 다섯 작업, 무료 테스트 LLM
uv run --with playwright==1.63.0 python -I drive.py . demo -r2 t1-search,t2-row,t3-form,t4-read   # 반복
uv run --with playwright==1.63.0 python -I probe.py .                      # DOM 읽기 시험, LLM 없음
uv run --with playwright==1.63.0 python -I submit_test.py .                # 폼 제출 시험
kill <server pid> <mock pid>; lsof -i :5510-5519                           # 정리 확인
```
