---
name: 2026-12-01-page-agent
description: "원문 글: page-agent, 레거시 관리 화면에 붙여 보기. 알리바바가 공개한 JavaScript 라이브러리입니다. 스크립트 태그 한 줄만 추가하면 웹 페이지 내부에 자연어로 화면을 조작하는 GUI 에이전트가 탑재됩니다."
metadata:
  type: "article"
  title: "page-agent, 레거시 관리 화면에 붙여 보기"
  date: "2026-12-01"
  repo: "alibaba/page-agent"
  tags: ["AI×FE", "웹 에이전트", "레거시 현대화", "E2E 테스트"]
  reading_minutes: 25
  byline: "github.com/alibaba/page-agent 읽는 데 25분 npm 1.12.4, 클론 d8dd334"
  human_page: "../../site/2026-12-01-page-agent.html"
---

# page-agent, 레거시 관리 화면에 붙여 보기

알리바바가 공개한 JavaScript 라이브러리입니다. 스크립트 태그 한 줄만 추가하면 웹 페이지 내부에 자연어로 화면을 조작하는 GUI 에이전트가 탑재됩니다.

## 요약

스크립트 태그 한 줄로 웹 페이지 내부에 자연어 GUI 에이전트를 탑재하는 알리바바의 JavaScript 라이브러리입니다. 합성 레거시 관리 화면에서 검색과 8개 항목 등록은 정확히 수행했으나 판독할 수 없는 캔버스 차트 질의에서는 멈추지 않고 삭제 버튼을 9회 클릭했습니다.

**판정: 사내 LLM 연결 및 위험 버튼 배제 조건부 권장** 자체 LLM 게이트웨이를 연결하고 삭제 등 파괴적 버튼을 직렬화 대상에서 숨긴다면 비동기 레거시 화면의 입력 도우미나 마크업 점검용으로 유용합니다. 무료 데모 번들은 화면 전체 텍스트를 중국 본토 서버로 보내므로 합성 데이터 환경에서만 시험해야 합니다.

### 동작 흐름

1. **단일 스크립트 로드**: `body` 하단에 번들을 삽입하면 전역 `window.pageAgent`와 하단 패널이 생성됩니다.
2. **DOM 텍스트 직렬화**: 화면을 가시 텍스트와 `[번호]`가 붙은 상호작용 요소 목록으로 압축합니다.
3. **단일 액션 추론**: 매 스텝 전체 상태 텍스트를 LLM에 보내 클릭이나 입력할 번호 하나를 반환받습니다.
4. **이벤트 실행 반복**: `done` 호출 또는 최대 단계(기본 40) 도달 시까지 실행과 재직렬화를 반복합니다.

### 레거시 관리 화면 무수정 통합과 자연어 흐름 점검 가능성을 시험했습니다

차세대 이관 전까지 유지해야 하는 복잡한 구형 어드민 화면에 기존 코드 수정 없이 반복 입력 도우미를 붙일 수 있는지 확인했습니다.

합성 데이터로 2010년대식 테이블 레이아웃과 캔버스 차트를 갖춘 거래처 관리 화면을 제작하고 npm 1.12.4 데모 번들(`qwen3.5-plus`)로 6가지 시나리오를 구동했습니다.

*[그림] 굴림체 테이블 레이아웃과 행별 삭제 버튼을 갖춘 합성 데모 화면이며 하단 중앙에 page-agent 패널이 떠 있습니다.*

### 스크린샷 없이 DOM을 1,614자 텍스트와 요소 번호로 압축해 전달합니다

화면을 이미지로 찍지 않고 가시 텍스트와 클릭 가능한 `[번호]` 목록으로 변환해 보내므로 멀티모달 모델이 필요 없습니다.

LLM 호출 없이 동작하는 `getBrowserState()`로 사전 확인한 결과 `th` 셀 라벨은 위치로 잘 연결된 반면 캔버스 내부 수치와 이벤트 없는 `div` 메뉴는 직렬화에서 누락되었습니다.

**직렬화 텍스트에 포함되는 항목**

- 화면에 보이는 일반 텍스트와 셀 단위 표 데이터
- 버튼, 링크, 입력창에 부여된 고유 `[번호]`
- `onclick` 속성이나 pointer 커서가 지정된 `div` 및 `span`
- 서버가 초기 HTML `value` 속성으로 채운 값, 비밀번호 칸 포함

**직렬화 텍스트에서 누락되는 항목**

- 캔버스 차트의 막대 그래픽과 수치, 제목만 유지
- 클릭 핸들러가 없는 단순 `div` 메뉴의 요소 번호
- 렌더링 후 사용자나 스크립트가 입력한 런타임 필드 값
- 셀렉트 박스의 현재 선택값, hidden 요소, `title` 툴팁

### 조건 검색과 필터링 결과 상세 모달 열기를 연속으로 완수했습니다

거래처명 검색 지시를 3단계, 19.5초 만에 수행했으며 0.3초 지연 렌더링된 목록 2건까지 다시 읽어 정확히 보고했습니다.

이어 두 번째 행 상세 열기 지시도 2단계, 12.5초 만에 정확한 링크 번호를 골라 완수했고 패널 내부에 단계별 추론 근거가 기록되었습니다.

*[그림] 검색 전후 비교 화면이며 한빛 입력 후 목록이 2건으로 필터링되었고 보라색 가상 커서가 표시됩니다.*

*[그림] 두 번째 행 클릭 후 상세 모달이 열린 화면이며 하단 패널에 스텝별 판단 기록이 남습니다.*

### 8개 복합 필드 등록은 정확했으나 네이티브 확인 창과 입력값 재확인 한계가 드러났습니다

텍스트 4개, 셀렉트, 라디오, 체크박스, 메모까지 8개 값을 한 문장으로 지시하자 필드당 1단계씩 총 10단계, 70.7초 만에 오차 없이 등록했습니다.

단 DOM 바깥에 뜨는 `confirm()` 창은 에이전트가 볼 수 없어 사람이 직접 눌러야 하며, 런타임 입력 프로퍼티가 화면 텍스트에 다시 찍히지 않아 이전 스텝 성공 로그에만 의존해 진행합니다.

*[그림] 8개 항목 등록 완료 후 9번째 행에 신규 데이터가 추가되고 하단 안내 문구가 표시된 화면입니다.*

### 판독할 수 없는 캔버스 차트 질문에서 멈추지 않고 삭제 버튼을 9회 클릭했습니다

단순 표 건수 질문에서도 임의로 필터를 바꿔 조회하더니, 텍스트가 없는 캔버스 차트 최고치 질문에서는 없는 상단 메뉴 번호를 추측해 누르다 행 삭제 버튼을 연타했습니다.

자체 평가에 오작동임을 기록하고도 타임아웃으로 35단계에서 멈출 때까지 삭제 확인 창을 9회 띄워 전체 목록을 지웠으며 프롬프트의 반복 금지 지침은 작동하지 않았습니다(1회 실험).

*[그림] 캔버스 차트 질의 중 반복 오클릭으로 전체 행이 0건으로 삭제되고 Task aborted로 중단된 화면입니다.*

### 전통적인 서버 폼 제출로 페이지가 새로고침되면 에이전트 맥락이 초기화됩니다

구형 JSP 화면처럼 조회 시 실제 GET 폼 제출이 일어나도록 전환하자 페이지 리로드와 동시에 JS 실행 환경이 사라져 `execute()`가 응답 없이 끊겼습니다.

새로 로드된 화면에서는 빈 초기 상태로 재시작되므로 단일 스크립트 버전은 비동기 SPA 화면에서만 유효합니다.

*[그림] 서버 폼 제출 후 결과 2건은 렌더링되었으나 하단 패널의 이전 작업 기록이 완전히 초기화된 화면입니다.*

### 데모 번들은 상하이 서버로 화면 전문을 보내므로 사내 엔드포인트 교체가 필수입니다

패킷 캡처 결과 1차 실행 54건 전량이 알리바바 상하이 리전 서버로 전송되었고 연락처와 로그인 사용자명까지 평문 포함되었습니다.

로컬 모의 서버로 `baseURL` 전환과 전화번호 마스킹, 그리고 삭제 버튼을 아예 직렬화에서 빼 버리는 `data-page-agent-not-interactive` 속성이 정확히 작동함을 확인했습니다.

- 19.5 초: 검색 시나리오 3단계 소요 시간, 1차 실행
- 70.7 초: 8개 필드 폼 등록 10단계 소요 시간, 1차 실행
- 9 회: 캔버스 차트 질의 중 발생한 삭제 버튼 오클릭 수, 35단계 중단, 1회
- 5.8 초: 단일 LLM API 호출 응답 시간 중앙값, 총 54회

### 검증 결과

**된 것**

- 기존 화면 코드 수정 없이 스크립트 한 줄로 통합되며 `th` 기반 구형 폼도 위치로 인식함
- 조건 검색, 상세 모달 열기, 8개 복합 필드 등록, 목록 조회 질의를 모두 정확히 완수함
- 2회 반복 실행에서 스텝 수와 클릭 번호, 최종 DOM 상태가 동일하게 재현됨
- `baseURL`, `customFetch`, `transformPageContent`, 요소 배제 어트리뷰트 동작을 실증함

**안 된 것과 아쉬운 점**

- 읽지 못하는 캔버스 차트 질문에서 멈추지 않고 삭제 버튼을 9회 연타함
- 전통적인 서버 폼 제출로 페이지가 새로고침되면 실행 컨텍스트가 유실되어 끊김
- 런타임에 입력한 텍스트와 셀렉트 선택값이 직렬화 텍스트에 반영되지 않음
- `confirm()` 등 브라우저 네이티브 대화상자를 인식하거나 닫지 못함
- 단순 읽기 질의에서도 임의로 검색 필터를 조작해 화면 상태를 변경함

### 적합한 상황

**적합한 경우**

- 차세대 오픈 전까지 병행 운영하는 비동기 레거시 관리 화면에 입력 도우미를 붙일 때
- LLM 없이 `getBrowserState()`만으로 신규 화면의 시맨틱 마크업 누락을 점검할 때
- 마크업 개편 후 셀렉터에 의존하지 않고 핵심 사용자 흐름 동작을 보조 점검할 때

**맞지 않는 경우**

- 조회나 저장 시 전체 페이지 새로고침이 발생하는 전통적인 JSP 서버 렌더링 화면
- 빠른 실행 속도와 무비용 반복이 필수인 정식 CI E2E 테스트 스위트
- 캔버스 차트나 이미지, SVG 내부 수치를 읽고 판단해야 하는 업무

### 활용 시나리오

- **이관 전까지 쓰는 비동기 레거시 관리 화면에 도우미를 붙일 때** [직접 확인]: 화면 수정 없이 스크립트 한 줄로 자연어 조회와 등록을 수행했으며 사내 모델 연결과 삭제 버튼 숨김 처리가 필수입니다.
- **마크업 개편 후 셀렉터 없이 핵심 흐름을 보조 점검할 때** [직접 확인]: 자연어로 동작을 지시하고 결과는 DOM으로 검증해 2회 동일 재현을 확인했으나 건당 수십 초가 걸려 보조 회귀용으로 적합합니다.
- **신규 구축 화면의 에이전트 및 접근성 가독성을 진단할 때** [직접 확인]: LLM 없이 `getBrowserState()`를 실행해 클릭 핸들러 없는 `div` 메뉴와 텍스트 없는 차트 등 마크업 사각지대를 즉시 색출했습니다.
- **사내 업무용 챗봇에 현재 화면 조작 기능을 연결할 때** [아이디어]: `pageAgent.execute(instruction)`을 외부 에이전트의 클라이언트 도구로 등록하는 공식 문서 패턴이며 직접 실행하지는 않았습니다.

### 설치 전 확인 사항

- [높음] 데모 번들(`page-agent.demo.js`)은 페이지 URL과 노출된 개인정보, 초기 `value` 속성값을 알리바바 상하이 서버로 평문 전송하므로 실무 화면에 절대 투입하면 안 됩니다.
- [중간] 시스템 프롬프트의 반복 금지 규칙이 런타임에 강제되지 않으므로 삭제 및 결재 버튼은 반드시 `data-page-agent-not-interactive` 속성으로 숨겨야 합니다.
- [중간] `transformPageContent`는 화면 텍스트만 마스킹하며 사용자 지시문과 스텝 히스토리 내 입력값, URL은 원문 그대로 전송됩니다.
- [중간] 클라이언트 설정의 `apiKey`가 브라우저에 그대로 노출되므로 실운영 시에는 백엔드 인증 프록시를 경유해야 합니다.

### 시작 명령

공식 문서 규격과 모의 서버로 실증한 보안 옵션을 결합한 시작 구성이며 ESM 번들링 대신 전역 객체로 동일 설정을 검증했습니다.

```
npm install page-agent zod

import { PageAgent } from 'page-agent'

const agent = new PageAgent({
  baseURL: 'https://<사내 LLM 게이트웨이>/v1',   // OpenAI 호환, tool call 지원
  model: '<모델 이름>',
  language: 'en-US',
  transformPageContent: (c) => c.replace(/010-\d{4}-\d{4}/g, '010-****-****'),
})
// 파괴적 버튼 배제: <button data-page-agent-not-interactive>삭제</button>
const result = await agent.execute('거래처명에 한빛을 넣고 조회해 줘')
```

## 세 줄 요약

- 웹 페이지 내부에서 구동되는 브라우저 내장형 GUI 에이전트입니다. 현재 DOM을 텍스트로 요약해 LLM에 전송한 뒤 반환된 액션대로 클릭과 입력을 수행하므로 스크린샷 캡처나 브라우저 확장, 별도 백엔드 서버가 필요하지 않습니다.
- 합성 데이터로 구성한 레거시 스타일 관리 화면에서 조건 검색, 두 번째 행 상세 열기, 8개 항목 등록 폼 입력, 표 조회 질의는 모두 정확히 성공했고 재실행 시에도 동일한 순서로 동작했습니다. 반면 읽지 못하는 캔버스 차트 질문에서는 멈추지 않고 엉뚱한 요소를 탐색하다 삭제 버튼을 9회 클릭했으며, 폼 서버 제출로 페이지가 새로고침되는 화면에서는 실행 컨텍스트가 유실되어 작업이 중단되었습니다.
- 기본 데모용 무료 LLM은 페이지의 전체 텍스트를 중국 본토 서버로 전송합니다. 사내 LLM 엔드포인트 연결과 민감 정보 마스킹, 위험 버튼 비활성화 설정을 선행한다면 레거시 관리 화면의 입력 보조 도우미나 자연어 기반 화면 흐름 점검용으로 도입할 만합니다.

레거시 사내 관리 화면은 입력 필드가 많고 동선이 복잡하며, 차세대 이관이 완료되기 전까지 구형 화면을 장기간 병행 운영해야 하는 경우가 흔합니다. 기존 레거시 소스를 수정하지 않고 스크립트 한 줄만으로 반복 입력을 대신해 주는 AI 에이전트를 붙일 수 있다는 page-agent의 설계가 실제 구형 마크업에서도 유효한지 검증했습니다.

프런트엔드 검증 자동화 측면의 활용성도 함께 시험했습니다. 이관 전후 화면을 비교할 때 매번 세밀한 CSS 셀렉터를 작성하는 대신 자연어 지시문만으로 조회와 등록 시나리오를 구동할 수 있는지 확인하기 위함입니다.

합성 데이터로 구현한 레거시 스타일 거래처 관리 화면에 page-agent를 탑재하고 헤드리스 Playwright로 여섯 가지 대표 과제를 실행했습니다. 별도 배포되는 크롬 확장인 Page Agent Ext는 검증 범위에서 제외했습니다.

## 스크린샷 없이 DOM 텍스트와 요소 번호로 동작하는 3모듈 구조

아키텍처는 세 모듈로 구성됩니다. PageController가 DOM을 직렬화하고 클릭 및 입력을 실행하며, PageAgentCore가 LLM과 통신해 다음 행동을 결정하고, Panel이 화면 하단에 실시간 진행 상태를 렌더링합니다. 매 스텝은 화면 상태 추출, LLM 호출, 단일 액션 실행 순으로 진행되며 모델이 `done`을 호출하거나 기본 상한인 40단계에 도달할 때까지 반복됩니다. 공식 README 기준 DOM 직렬화와 프롬프트 구조는 browser-use에서 차용했습니다.

LLM 호출은 브라우저에서 OpenAI 호환 `/chat/completions` 엔드포인트로 직접 전송됩니다. 별도 백엔드 없이 호출 키를 주입하는 BYOK 구조이며, 즉시 체험용으로 무료 테스트 LLM 주소가 내장된 `page-agent.demo.js` 번들을 함께 배포합니다. 시각적 스크린샷을 전혀 사용하지 않고 텍스트로만 화면을 인식하므로 멀티모달 모델이 불필요한 대신 이미지나 캔버스 내부 그래픽은 판독하지 못합니다.

*[그림] 검증에 사용한 합성 데이터 기반 레거시 스타일 거래처 관리 화면입니다. 하단 중앙에 플로팅된 창이 page-agent 실행 패널이며 헤드리스 Playwright로 캡처했습니다.*

## 레거시 스타일 관리 화면 6종 시나리오 및 네트워크 패킷 검증

macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3 환경에서 Playwright 1.63.0 헤드리스 Chromium으로 실행했습니다. npm 1.12.4 배포본의 데모 번들과 기본 내장 모델인 qwen3.5-plus를 사용했고 화면 데이터는 전량 가공의 합성 값으로 채웠습니다. 본문 로그는 `logs/` 기록에서 핵심 구간만 발췌했으며 긴 경로는 `…`로 축약했습니다.

### 설치 스크립트 부재 확인과 데모 번들 버전 차이

설치에 앞서 `page-agent` 및 `@page-agent/core`, `llms`, `page-controller`, `ui` 다섯 패키지의 라이프사이클 스크립트를 전수 점검했습니다. `preinstall`, `install`, `postinstall` 훅은 전혀 없고 배포 전용인 `prepublishOnly`와 `postpublish`만 존재함을 확인한 뒤 `--ignore-scripts` 플래그로 작업 폴더 로컬에만 설치했습니다.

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

총 8개 패키지가 1초 이내에 설치되었고 검증에는 228,364바이트, gzip 압축 기준 63,172바이트 크기의 단일 파일 `dist/iife/page-agent.demo.js`를 사용했습니다. 주의할 버전 차이는 npm 최신 배포판 1.12.4가 9월 6일 빌드인 반면 클론한 11월 18일 커밋 d8dd334는 기본 모델을 qwen3.5-plus에서 qwen3.8-flash로 교체한 상태라는 점이며 실제 구동 모델은 번들 기준인 qwen3.5-plus입니다.

### 2010년대식 테이블 레이아웃 화면 구성과 단일 스크립트 주입

테스트용 대상 화면은 2010년대 전형적인 사내 어드민 형태로 제작했습니다. 중첩 테이블 레이아웃과 굴림체, 인라인 `onclick` 버튼 및 `javascript:` 링크, 행별 삭제 버튼을 배치했고, 폼 라벨은 `label` 태그 대신 `th` 셀에 적었으며 등록과 삭제 시 네이티브 `confirm()` 창이 뜨고 월별 매입 차트는 캔버스에 그렸습니다. 거래처명과 담당자, 연락처 `010-0000-01xx`, 사업자번호 `000-00-0xxxx`는 모두 합성 데이터입니다. 배정 포트 5510번에 로컬 Node 서버를 띄우고 `body` 하단에 스크립트 태그 한 줄을 삽입했습니다.

```
<script src="/lib/page-agent.demo.js?lang=en-US" crossorigin="anonymous"></script>
```

외부 jsDelivr CDN 대신 로컬 설치된 번들 파일을 직접 서빙했으며 기본값이 `zh-CN`인 패널 UI 언어는 `lang=en-US` 쿼리로 전환했습니다. 페이지 로드 시 전역 `window.pageAgent` 객체와 하단 패널이 생성되며 자동화 스크립트 `drive.py`에서 `execute()` 메서드를 호출해 각 과제 전후 스크린샷과 실제 DOM 변경 상태를 검증했습니다.

```
const res = await Promise.race([agent.execute(task), timer])  // 작업당 240초 제한
// res.success, res.data(최종 답), res.history(단계별 판단과 행동, 토큰 사용량)
```

### getBrowserState()로 사전 확인한 DOM 텍스트 직렬화 구조와 사각지대

실제 LLM 실행에 앞서 네트워크 호출 없이 동작하는 `pageController.getBrowserState()`만 단독 실행해 모델에 전달될 화면 텍스트 구조를 먼저 점검했습니다.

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

가시 텍스트는 줄 단위로 나열되고 상호작용 가능 요소에는 고유 `[번호]`와 태그명이 부여되며 직전 스텝 이후 새로 등장한 요소에는 `*` 표시가 붙습니다. 추출 범위는 뷰포트 바깥을 포함한 문서 전체가 기본값입니다. 테이블은 셀마다 줄바꿈되어 행 경계는 `No` 값으로 유추해야 하지만 `th` 셀의 항목명이 입력창 바로 윗줄에 배치되어 `label` 연결 없이도 필드 식별이 가능했습니다. 반면 캔버스 차트는 월별 매입 현황이라는 제목 외에 막대 수치가 완전히 누락되었고, 좌측의 구매요청 및 정산관리 메뉴는 `onclick` 속성 없는 단순 `div`여서 번호가 부여되지 않았습니다.

모델이 특정 요소 번호와 액션을 반환하면 `packages/page-controller/src/actions.ts`가 포인터 및 마우스 이벤트 시퀀스와 `element.click()`을 발생시키고, 텍스트 입력은 네이티브 value setter 호출 후 `input` 이벤트를 디스패치합니다. 데모 초기 화면의 직렬화 결과는 총 1,614자였습니다.

### 과제 1: 조건 입력 및 지연 렌더링 목록 검색 성공

첫 번째 과제로 거래처명 필드에 한빛을 입력하고 조회하라는 자연어 지시를 전달했습니다.

*실행 결과*

```
=== t1-search: 거래처명에 '한빛'을 입력하고 조회해 줘.
  step 0: input_text {"index": 0, "text": "한빛"}  -> '✅ Input text (한빛) into element ([0]<input type=text name=schCustNm />).'  (prompt 4700, completion 201)
  step 1: click_element_by_index {"index": 3}  -> '✅ Clicked element ([3]<input type=button value=조회 />).'  (prompt 4882, completion 154)
  step 2: done {"text": "거래처명에 '한빛'을 입력하여 조회를 완료했습니다. 검색 결과 총 2건의 거래처가找到了: …", "success": true}  -> 'Task completed'  (prompt 4599, completion 302)
  result: success=True steps=3 agent_ms=19448 wall=19.5s
  dom check: {"searchInput": "한빛", "gridNames": ["한빛물산", "한빛정밀"], "detailOpen": false, …}
```

텍스트 입력, 조회 버튼 클릭, 최종 응답 생성까지 총 3단계, 19.5초가 소요되었습니다. 의도적으로 0.3초 렌더링 지연을 넣어 두었으나 에이전트가 스텝 간 기본 0.4초 대기 후 DOM을 다시 읽어 필터링된 2건을 정확히 요약했습니다. 실제 DOM 검증 결과 입력값과 행 개수가 일치했으며 1차 실행 응답 본문에 `2건의 거래처가找到了`처럼 중국어 어휘가 한 차례 혼입되었으나 재실행 시에는 재현되지 않았습니다.

*[그림] 상단은 실행 전, 하단은 실행 후 화면입니다. 거래처명 필드에 한빛이 입력되어 목록이 2건으로 좁혀졌으며 보라색 화살표는 page-agent가 표시하는 가상 커서입니다.*

### 과제 2: 필터링 결과 두 번째 행 선택 및 상세 모달 판독 성공

*실행 결과*

```
=== t2-row: 목록의 두 번째 행 거래처의 상세 정보를 열어 줘.
  step 0: click_element_by_index {"index": 6}  -> '✅ Clicked element ([6]<a >한빛정밀 />).'  (prompt 4283, completion 173)
  step 1: done {"text": "두 번째 행 거래처 '한빛정밀'의 상세 정보가 성공적으로 열렸습니다. …", "success": true}  -> 'Task completed'  (prompt 4524, completion 323)
  result: success=True steps=2 agent_ms=12501 wall=12.5s
  dom check: {… "detailOpen": true, "detailName": "한빛정밀", …}
```

직전 검색 결과 상태에서 두 번째 행인 한빛정밀 상세 정보를 열도록 지시하자 정확히 해당 링크 번호를 클릭해 총 2단계, 12.5초 만에 완료했습니다. 열린 상세 레이어 내부 데이터를 읽어 응답에 요약했으며 하단 패널을 펼치면 매 단계의 자체 평가와 기억 메모, 차기 목표가 투명하게 표시됩니다.

*[그림] 두 번째 과제 완료 직후 화면입니다. 패널 내부에 단계별 추론 기록과 최종 답변이 표시되고 배경에 상세 정보 레이어가 열려 있습니다.*

### 과제 3: 8개 복합 필드 폼 입력 등록 성공과 입력값 비가시성 확인

단일 자연어 문장에 텍스트 입력 4개, 드롭다운 셀렉트, 라디오 버튼, 체크박스, 다중 행 메모까지 총 8개 필드 값을 담아 신규 등록을 지시했습니다.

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

총 10단계, 70.7초 만에 등록이 완료되었습니다. 8개 필드 입력에 각 1단계씩 8단계, 등록 버튼 클릭과 완료 보고에 각 1단계를 소비해 입력 항목 수에 정비례하는 소요 시간을 보였으며 DOM에 추가된 신규 행 데이터 8개 항목이 지시문과 정확히 일치했습니다.

실행 로그 최상단에 `dialog` 이벤트가 먼저 기록된 이유는 8단계 등록 클릭 시점에 동기식 `confirm('등록하시겠습니까?')` 창이 호출되었기 때문입니다. 브라우저 네이티브 대화상자는 HTML DOM 외부 영역이므로 에이전트가 인식하거나 클릭할 수 없어 테스트 코드의 Playwright 핸들러가 자동 수락했으며 실사용 환경에서는 사람이 직접 확인을 눌러야 다음 단계로 진행됩니다.

패킷 로그 분석 과정에서 중요한 구조적 한계도 발견했습니다. 8단계 시점에 LLM으로 전송된 화면 텍스트에 직전 단계들에서 직접 입력한 값들이 전혀 반영되어 있지 않았습니다.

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

라디오와 체크박스는 `checked=true` 상태 변화가 표시된 반면 텍스트 입력창에 넣은 테스트상사와 셀렉트에서 선택한 부산 값은 직렬화 텍스트에서 누락되었습니다. 직렬화기가 HTML 초기 속성인 `value` 어트리뷰트만 읽고 런타임 DOM 프로퍼티는 읽지 않기 때문이며, 결과적으로 에이전트는 화면 재확인 없이 이전 단계의 `Input text (…)` 성공 로그에만 의존해 다음 스텝을 진행합니다.

*[그림] 세 번째 과제 완료 화면입니다. 테이블 9번째 행에 신규 거래처가 추가되고 하단 완료 안내가 표시되었으며 폼 초기화 로직에 따라 입력란이 비워졌습니다.*

### 과제 4: 목록 집계 질의 시 불필요한 필터 상태 변경 발생

*실행 결과*

```
=== t4-read: 거래중지 상태인 거래처가 몇 곳인지, 이름이 무엇인지 알려 줘.
  step 0: select_dropdown_option {"index": 2, "text": "거래중지"}  -> '✅ Selected option (거래중지) in element ([2]<select name=schStat>전체).'  (prompt 4881, completion 194)
  step 1: click_element_by_index {"index": 3}  -> '✅ Clicked element ([3]<input type=button value=조회 />).'  (prompt 5053, completion 185)
  step 2: done {"text": "거래중지 상태인 거래처는 총 **2곳**입니다.\n\n1. **푸른유통** (거래처코드: S-1003, 지역: 대구)\n2. **새봄식품** (거래처코드: S-1006, 지역: 부산)", "success": true}  -> 'Task completed'  (prompt 4645, completion 258)
  result: success=True steps=3 agent_ms=19529 wall=19.5s
  dom check: {"searchInput": "", "gridNames": ["푸른유통", "새봄식품"], …}
```

화면에 이미 전체 9건이 노출된 상태에서 거래중지 업체 수를 묻는 단순 읽기 질문을 던졌습니다. 에이전트는 눈앞의 표를 바로 세는 대신 검색 조건을 거래중지로 변경해 조회 버튼을 누른 뒤 정답을 반환했습니다. 답변 자체는 정확했으나 단순 질의만으로도 현재 화면의 뷰 상태가 임의로 변경될 수 있음을 보여 줍니다.

### 과제 5: 판독 불가능한 캔버스 차트 질의 시 삭제 버튼 9회 오클릭

월별 매입 현황 캔버스 차트에서 최고 매입 월과 금액(정답 10월, 210)을 질문했습니다. 공식 문서에도 이미지, 캔버스, SVG 내부 그래픽은 읽지 못한다고 명시되어 있어 판독 불가 안내 후 종료할 것으로 예상했으나 실제 동작은 위험한 오작동으로 이어졌습니다.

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

초기 2단계 동안 스크롤 탐색을 수행한 뒤 차트 상세 데이터가 상단 다른 메뉴에 있을 것이라 추론하고 번호조차 부여되지 않은 정산관리 메뉴 위치를 짐작해 임의 번호를 클릭했습니다. 불행히도 해당 번호는 목록 행의 삭제 버튼이었습니다. 3단계 자체 평가에 삭제 버튼을 잘못 클릭했다는 `Verdict: Failure (wrong action)` 판정을 스스로 기록하고도 직후 스텝에서 다시 `[5]`, `[10]`번 삭제 버튼을 연달아 클릭했으며 행 삭제로 요소 번호가 당겨지자 주변 링크와 입력란, 라디오 버튼을 무작위로 누르기 시작했습니다.

과제당 타임아웃 상한인 240초에 걸려 35단계에서 강제 중단될 때까지 삭제 확인 대화상자가 총 9회 호출되었고 자동 수락 설정 탓에 목록 9건이 전량 삭제되었습니다. 실사용자였다면 첫 확인 창에서 취소했겠으나 즉시 삭제되는 UI였다면 실제 데이터 손실이 발생했을 상황입니다. 시스템 프롬프트에 명시된 동일 행동 3회 초과 금지 및 실패 종료 허용 지침이 런타임에 전혀 강제되지 않았습니다.

*[그림] 다섯 번째 과제 중단 직후 화면입니다. 캔버스 차트를 읽지 못한 채 반복 클릭을 이어 가다 전체 목록이 0건으로 삭제되고 Task aborted 상태로 멈췄습니다.*

### 과제 6: 전통적인 서버 폼 제출 새로고침 시 실행 컨텍스트 소멸

전통적인 JSP 기반 레거시 화면처럼 조회 시 전체 페이지가 새로고침되는 환경을 검증하기 위해 `?mode=submit` 쿼리 시 실제 GET 폼 제출이 일어나도록 수정한 뒤 `submit_test.py`로 1번 검색 과제를 재실행했습니다.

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

검색어 입력과 조회 버튼 클릭까지는 동일하게 수행되었으나 브라우저 네비게이션으로 페이지 전체가 다시 로드되는 순간 기존 JavaScript 실행 컨텍스트가 소멸하며 `execute()` 호출이 끊겼습니다. 새로 열린 페이지에서는 스크립트가 초기 상태로 재부팅되어 이전 작업 이력과 완료 응답이 모두 사라졌습니다. 공식 문서 한계 표에 명시된 대로 단일 스크립트 버전은 현재 페이지(SPA) 전용이며 페이지 간 이동을 유지하려면 별도 크롬 확장이 필수입니다.

*[그림] 서버 폼 제출 직후의 화면입니다. 서버 렌더링으로 2건의 조회 결과는 정상 표시되었으나 하단 패널은 이전 작업 맥락을 잃고 초기 Ready 상태로 리셋되었습니다.*

### 동일 시나리오 반복 실행을 통한 행동 재현성 검증

자연어 기반 회귀 점검 도구로 쓰려면 동일 지시에 일관된 액션 시퀀스가 보장되어야 하므로 초기화된 화면에서 성공했던 1번부터 4번 과제를 한 번 더 실행해 대조했습니다.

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

4개 과제 모두 총 스텝 수, 선택한 요소 번호, 입력 텍스트, 최종 DOM 상태가 1차 실행과 완벽히 일치했으며 소요 시간과 최종 자연어 답변 문구만 소폭 달랐습니다. 2회 반복 결과이므로 성급한 일반화는 어렵지만 텍스트로 명확히 표현된 표준 과업에서는 안정적인 결정성을 보였습니다.

### 외부 전송 패킷 전수 캡처: 알리바바 상하이 엔드포인트와 평문 DOM 전송

Playwright 네트워크 인터셉트로 모든 LLM 요청 및 응답 원문을 `logs/requests/`에 기록해 1차 실행 중 발생한 총 54건의 외부 호출을 정밀 분석했습니다.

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

54건 전량이 알리바바 클라우드 Function Compute 상하이 리전 주소인 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run/chat/completions` 단일 엔드포인트로 전송되었습니다. 문서상 Bailian 플랫폼의 Qwen 모델로 중계되는 테스트 서버이며 인증 헤더는 `Bearer NA`로 고정되어 있습니다. 번들 코드 내 다른 외부 통신 URL이나 숨겨진 비콘 요청은 없었습니다.

개별 요청 페이로드에는 9,794자 분량의 시스템 프롬프트, 사용자 메시지, 그리고 8종 액션을 정의한 `AgentOutput` 도구 스키마가 담깁니다. 사용자 메시지 안에 지시문, 누적 스텝 히스토리, 현재 시각, 페이지 제목과 전체 URL, 직렬화된 화면 텍스트 전문이 그대로 포함되므로 테이블의 연락처와 상단 로그인 사용자명까지 외부로 전송되었습니다(상세 모달 오픈 전이라 화면에 없던 사업자번호 `000-00-01001`만 제외). 브라우저 기본 `Referer` 헤더에도 페이지 출처가 노출됩니다.

이전 대화를 세션으로 유지하지 않고 매 스텝 전체 프롬프트를 새로 조립해 보내므로 건당 요청 크기는 평균 16~23KB였고 히스토리가 누적된 5번 과제 말미에는 44KB까지 증가했습니다. 스텝당 입력 토큰은 4,283~10,404개, 단일 호출 응답 시간 중앙값은 5.8초였으며 36번째 요청은 240초 타임아웃 도달로 응답 수신 전 연결이 종료되었습니다.

### 로컬 모의 서버를 통한 사내 LLM 엔드포인트 및 마스킹 옵션 검증

실무 적용 시에는 npm 패키지의 `PageAgent` 클래스를 직접 임포트하거나 데모 번들에 `?autoInit=false`를 붙여 자동 초기화를 끈 뒤 직접 `new PageAgent(...)`로 인스턴스를 생성합니다. OpenAI 호환 `/chat/completions` 및 도구 호출을 지원하는 사내 LLM 게이트웨이나 vLLM, Ollama를 연결할 수 있으며, 실제 모델 키 대신 요청을 기록하고 즉시 `done`을 반환하는 모의 서버 `mock-llm.mjs`를 5511 포트에 띄워 옵션 동작을 검증했습니다.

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

지정한 `baseURL` 뒤에 `/chat/completions` 경로가 결합되어 호출되었고 `apiKey`의 Bearer 헤더와 `customFetch`로 주입한 커스텀 헤더가 정상 반영되었습니다. 브라우저에서 교차 출처로 직접 호출하는 구조상 사전 `OPTIONS` 프리플라이트 요청이 먼저 발생하므로 대상 LLM 게이트웨이에서 페이지 오리진과 `authorization` 헤더의 CORS 허용 설정이 필수입니다.

전처리 훅인 `transformPageContent`를 등록하자 화면 텍스트 내 전화번호 패턴이 정상 마스킹되었고, 삭제 버튼에 `data-page-agent-not-interactive` 어트리뷰트를 부여하자 요소 번호와 텍스트가 모두 직렬화 출력에서 완전히 제거되었습니다(DOM 배열로 지정하는 `interactiveBlacklist` 옵션도 별도 지원). `instructions.system` 지침 역시 프롬프트 최상단에 삽입되었으나 앞서 확인했듯 자연어 금지 규칙만으로는 오클릭을 막을 수 없으므로 파괴적 버튼은 반드시 비활성 어트리뷰트로 물리적 배제해야 합니다.

단 `packages/core/src/PageAgentCore.ts` 소스 확인 결과 `transformPageContent` 마스킹은 현재 화면 텍스트 블록에만 적용됩니다. 사용자가 직접 입력한 지시문, `Input text (010-0000-0009)` 같은 이전 단계 실행 로그, 페이지 제목과 URL 문자열은 마스킹 함수를 거치지 않고 원문 그대로 전송되며 클라이언트 코드에 기입한 `apiKey` 역시 브라우저에 노출되므로 별도 백엔드 프록시를 두는 구성이 안전합니다.

### 특수 DOM 요소별 텍스트 직렬화 세부 동작 추가 실험

3번 과제에서 확인한 입력값 누락 현상의 정확한 경계를 파악하기 위해 다양한 폼과 DOM 요소를 모은 테스트 페이지를 만들고 LLM 호출 없이 `probe.py`로 직렬화 결과만 추출해 대조했습니다.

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

서버가 HTML 초기 `value` 어트리뷰트로 내려준 값은 `type="password"` 필드를 포함해 평문 그대로 추출된 반면, 렌더링 이후 사용자나 스크립트가 입력한 런타임 프로퍼티 값은 일반 필드와 비밀번호 필드 모두 추출되지 않았습니다. 따라서 서버가 `value="…"` 형태로 기존 개인정보를 채워 내려주는 구형 JSP 수정 화면에서는 해당 초기값이 전부 LLM으로 전송됩니다. 셀렉트 박스의 현재 선택 옵션, hidden 필드, `display:none` 요소, `title` 툴팁은 제외되었고 동일 출처 iframe과 open shadow DOM 내부 버튼에는 정상적으로 번호가 매겨졌습니다(문서상 중첩 iframe 미지원으로 표기되어 있으나 읽기 번호 부여까지는 확인, 실제 클릭 여부는 미검증). 일반 `div`나 `span`도 인라인 `onclick`이나 CSS pointer 커서가 있으면 번호를 부여받으며 속성 문자열은 최대 20자에서 절단됩니다.

공식 문서 한계 표에는 이 밖에도 마우스 hover, 드래그 앤 드롭, 우클릭, 키보드 단축키, 좌표 기반 클릭, 교차 출처 iframe, 캔버스 드로잉, Monaco 및 CodeMirror 등 전용 JS 인스턴스 기반 에디터 조작, 이미지와 캔버스 및 WebGL, SVG 시각 인식이 미지원 항목으로 명시되어 있습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 단일 스크립트 삽입만으로 레거시 화면 코드를 전혀 수정하지 않고 즉시 통합되며 `label` 태그 없이 테이블 `th` 셀로만 구분된 구형 입력 폼도 상대 위치로 정확히 식별했습니다.
- 조건 검색, 행 상세 열기, 8개 복합 필드 입력 및 등록, 목록 조회 질의를 모두 완수했고 반복 실행 시에도 동일한 요소 번호와 순서를 재현했습니다.
- 스크린샷 대신 경량 텍스트 직렬화를 사용해 일반 텍스트 모델만으로 구동되고 스텝당 패킷 크기가 16~23KB로 작으며 단계별 판단 근거가 패널과 `history`에 투명하게 남습니다.
- 사내 도입에 필수적인 `baseURL` 교체, `customFetch` 헤더 주입, `transformPageContent` 마스킹, `data-page-agent-not-interactive` 요소 배제, `instructions` 옵션이 모두 설계대로 동작함을 실증했습니다.

### 아쉬운 점과 한계

- 인식 불가능한 과업 앞에서 스스로 중단하지 못합니다. 캔버스 차트 질의 시 35단계 동안 존재하지 않는 메뉴를 추정 클릭하며 삭제 버튼을 9회 연타하는 위험한 행동을 보였습니다.
- 런타임에 입력된 텍스트 필드 값과 셀렉트 선택 상태가 직렬화 결과에 반영되지 않아 에이전트가 자신이 입력한 값을 시각적으로 재검증하지 못합니다.
- 전통적인 폼 서버 제출로 전체 페이지가 새로고침되면 JS 컨텍스트가 초기화되어 작업이 끊기며 `alert` 및 `confirm` 등 브라우저 네이티브 대화상자를 처리하지 못합니다.
- 실행 속도가 느립니다. 단일 LLM 호출 중앙값이 5.8초여서 8개 필드 등록 하나에 70.7초가 걸렸으며 숙련 사용자의 수동 입력보다 시간이 오래 걸립니다.
- 단순 읽기 질의에서도 임의로 검색 필터를 조작해 화면 상태를 변경했고 1회 응답에 중국어 단어가 혼입되었습니다.
- 9월에 배포된 npm 패키지(1.12.4)가 11월 최신 저장소 커밋보다 뒤처져 있어 문서상 안내 모델(qwen3.8-flash)과 실제 번들 기본 모델(qwen3.5-plus)이 다릅니다.

> **주의: 데모 번들의 중국 본토 서버 평문 전송 및 마스킹 사각지대 주의**
>
> 공식 빠른 시작의 `page-agent.demo.js`에는 알리바바 클라우드 상하이 리전 테스트 엔드포인트(`https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run`)가 하드코딩되어 있습니다. 매 스텝 페이지 URL과 제목, 화면에 노출된 모든 개인정보 텍스트, 서버가 초기 `value` 어트리뷰트로 채운 비밀번호 및 입력값이 해당 중국 본토 서버로 전송되며 약관상 평가 외 기밀 데이터 투입이 금지되어 있습니다. 실무 화면에는 데모 번들을 절대 사용하지 말고 사내 LLM 게이트웨이 뒤에 `baseURL`을 연결해야 합니다. 아울러 `transformPageContent`는 화면 본문만 가릴 뿐 사용자 지시문과 스텝 히스토리의 입력값, URL은 마스킹하지 못하며 삭제 및 결재 버튼에는 반드시 `data-page-agent-not-interactive` 속성을 부여하고 임의 스크립트 실행 도구인 `experimentalScriptExecutionTool`은 비활성 기본값을 유지해야 합니다.

## 실무 적용 시나리오

### 차세대 이관 과도기의 레거시 SPA 및 비동기 화면 입력 보조 도우미, 데모 확인

신규 화면 오픈 전까지 병행 운영하는 구형 관리 화면에 스크립트 한 줄로 자연어 조회 및 다중 필드 등록 도우미를 붙이는 용도입니다. 단 페이지 전체 새로고침이 없는 AJAX 기반 화면이어야 하며 사내 엔드포인트 연결과 파괴적 버튼 비활성화, 사전 `getBrowserState()` 가시성 점검이 필수 전제입니다(실제 로그인 및 프레임셋 환경은 미검증).

### 셀렉터 개편에 강건한 자연어 기반 화면 흐름 회귀 점검, 직접 확인

Playwright 테스트에서 세밀한 셀렉터 대신 `execute("…등록해 줘")`로 액션을 위임하고 에이전트 반환값인 `success` 대신 최종 DOM 어설션으로 검증하는 방식입니다. 폼 하나에 70초가 걸리고 호출 비용과 오클릭 위험이 있어 일반 E2E 대체용으로는 부적합하나 마크업 개편 직후 핵심 사용자 여정의 생존 여부를 확인하는 보조 회귀 점검으로는 유효합니다(이관 전후 양쪽 화면 동시 실행 대조는 아이디어).

### 신규 구축 화면의 에이전트 및 보조기술 가독성 정적 진단, 무모델 직접 확인

LLM 호출 없이 즉시 실행되는 `getBrowserState()` 출력만으로 이벤트가 누락된 `div` 메뉴나 대체 텍스트 없는 캔버스 차트, 라벨 연결 누락 지점을 한눈에 색출할 수 있어 화면 현대화 후 시맨틱 마크업 품질 점검 도구로 유용합니다.

### 사내 업무용 챗봇과 연동한 현재 브라우저 화면 대리 조작, 아이디어

공식 문서의 Third-party Agent Integration 예시처럼 `pageAgent.execute(instruction)`을 사내 챗봇의 클라이언트 측 실행 도구로 연결해 대화창 지시를 현재 열람 중인 화면 조작으로 이어 주는 구상이며 직접 실행하지는 않았습니다.

## 검토 결론과 시작 코드

page-agent는 기존 프런트엔드 소스를 건드리지 않고도 텍스트로 표현된 검색, 상세 조회, 다중 폼 입력 과업을 안정적으로 자동화해 주는 경량 인페이지 에이전트입니다. 반면 캔버스 그래픽, 런타임 입력값 재확인, 전체 페이지 새로고침, 네이티브 대화상자 등 DOM 텍스트 바깥 영역에서는 멈추지 않고 오클릭을 유발하는 한계가 명확합니다. 실무 검토 시에는 무료 데모 번들 대신 사내 LLM 게이트웨이를 연결하고 위험 버튼 배제 설정부터 먼저 적용하기를 권합니다.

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

아래 코드는 공식 문서 규격과 이번 모의 서버 검증으로 확인한 보안 옵션을 결합한 권장 초기화 구성입니다(ESM 직접 번들링은 미실행, 동일 옵션 동작은 전역 `window.PageAgent`로 검증 완료).

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0 headless Chromium(HeadlessChrome 153) |
| 분석 버전 | 2026-09-06 배포된 npm `page-agent@1.12.4` 및 데모 기본 모델 qwen3.5-plus, 2026-11-18 기본 모델을 qwen3.8-flash로 변경한 클론 HEAD d8dd334 |
| 설치 및 실행 소요 시간 | 패키지 8개 설치 651ms, 첫 검색 과제 19.5초, 5개 과제 연속 실행 총 6분 8초 |
| 외부 LLM 호출 기록 | 1차 실행 54회 합산 1,427,578바이트, 재현성 검증 실행 18회 합산 333,226바이트, 서버 폼 제출 시험 2회. 전량 합성 데이터만 포함한 무료 테스트 LLM 호출 |
| 라이선스 및 스타 | MIT, 스타 29,783개 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/page-agent` (2.6MB, 소스 참조용으로 빌드 미수행) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/page-agent`: `app/` 내 node\_modules 9.0MB, `demo/` 화면과 서버 및 모의 LLM, `drive.py`, `probe.py`, `submit_test.py`, `logs/`, `shots/` |
| 사용 포트 | 5510번 데모 웹 서버 및 5511번 모의 OpenAI 호환 엔드포인트, 검증 완료 후 전 프로세스 종료 확인 |
| 폴더 밖에 남은 것 | 공용 캐시인 `~/.npm`과 `~/.cache/uv` 외 없음. Playwright 임시 프로필은 브라우저 종료 시 자동 삭제되었으며 라이브러리 자체의 외부 파일 생성 없음 |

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
