---
name: 2026-12-05-json-render
description: "원문 글: json-render와 A2UI 답변 화면 비교. 같은 고정 답변을 실제 렌더러 두 개에 넣고 표시·상태·검증의 경계를 확인했어요."
metadata:
  type: "article"
  title: "json-render와 A2UI 답변 화면 비교"
  date: "2026-12-05"
  repo: "vercel-labs/json-render"
  tags: ["AI×FE", "에이전트 UI", "React"]
  reading_minutes: 13
  byline: "github.com/vercel-labs/json-render 읽는 데 13분 core·react 0.23.2"
  human_page: "../../site/2026-12-05-json-render.html"
---

# json-render와 A2UI 답변 화면 비교

같은 고정 답변을 실제 렌더러 두 개에 넣고 표시·상태·검증의 경계를 확인했어요.

## 요약

같은 공개 답변을 json-render와 실제 A2UI 렌더러에 재생했어요. 첫 표시·본문·메모 입력은 작동했고 검사 위치별 실패 경계도 달랐어요.

**판정: 검증 경계를 정하고 써 보세요** 고정 입력의 UI와 양방향 상태는 확인했어요. 속성·바인딩 데이터·권한 검증과 실제 모델 생성 품질은 따로 확인해야 해요.

### 어떻게 동작하나요

1. **카탈로그**: 허용 부품과 계약
2. **메시지**: 같은 답변의 다른 payload
3. **화면·상태**: 다섯 단계와 실제 입력
4. **오류**: 스키마와 순서 경계

### 같은 답변을 진짜 렌더러 두 개에 넣었어요

답변에 카드와 입력란을 넣고 싶다면 앱이 그릴 부품을 먼저 정할 수 있어요. json-render는 컴포넌트의 속성 계약과 React 구현을 연결해요. A2UI는 surface·컴포넌트·데이터를 갱신하는 메시지 규약을 제공해요. 이전 글의 구조 비교를 넘어서 같은 공개 답변을 두 실제 렌더러에서 재생했어요.

왼쪽은 json-render core·react 0.23.2와 우리가 작성한 Card·Text·Input이에요. 오른쪽은 A2UI React·web\_core 0.16.1, 프로토콜 1.0과 공식 기본 카탈로그예요. A2UI React 어댑터가 core의 웹 컴포넌트를 그려요. 자체 구현으로 A2UI를 흉내 낸 비교는 아니에요.

입력은 로컬 고정 메시지여서 모델 호출은 0회예요. 화면을 열고 다섯 번 버튼을 누르면 같은 의미의 진행을 따라가요. 두 라이브러리의 계약에 맞춰 payload를 각각 작성했으므로 바이트 수나 메시지 개수는 같지 않아요. 생성 속도·토큰·응답 시간의 우열을 재는 실험도 아니에요.

1. **계약**: 허용 부품을 정해요
2. **입력**: 같은 의미로 메시지를 써요
3. **재생**: 실제 렌더러에 적용해요
4. **대조**: 화면과 상태를 확인해요

### 첫 카드는 둘 다 논리 단계 2에 보였어요

제목은 json-render로 답변을 그리면?으로 고정했어요. 단계 1은 root 또는 surface만 만들어 양쪽 모두 카드가 비었어요. 단계 2에서 Card와 제목을 연결하자 둘 다 처음 보였어요. json-render Card의 title 속성과 달리 A2UI는 Card 아래 Column과 별도 제목 Text를 뒀어요.

단계 3에서 같은 초기 본문을 넣었고 단계 4에서 공개 글에 관한 고정 답변이 도착했다는 문장으로 교체했어요. 단계 5에서는 메모와 반영값을 보여 주는 Text를 추가했어요. 논리 단계는 같은 UI 상태를 기준으로 묶었고 한 단계 안의 패치나 메시지 개수는 달랐어요.

헤드리스 검사는 각 클릭 뒤 requestAnimationFrame을 두 번 기다린 다음 화면 텍스트와 저장소를 기록했어요. 이는 브라우저가 그릴 여유를 둔 검사예요. 첫 화면이 몇 ms 빠르다고 주장하는 측정값은 없어요. 모델 변동 없이 중간 카드를 재생하는 회귀 검사 자료로 볼 수 있어요.

*[그림] 첫 카드와 제목이 표시된 실제 화면이에요. 오른쪽 외형은 A2UI 기본 카탈로그예요.*

### 구조를 다시 보내지 않고 본문을 바꿨어요

json-render Text는 $state로 /body를 읽어요. 네 번째 단계에서는 spec 패치를 더 넣지 않고 store.set으로 이 경로의 값만 바꿨어요. A2UI Text는 @path로 같은 경로를 참조하고 updateDataModel이 값을 교체해요. 두 화면이 새 본문을 표시했고 두 저장소의 body도 일치했어요.

이때 부품 트리와 값의 수명을 구분해서 볼 수 있었어요. 문장을 바꿀 때마다 전체 구조를 생성할 필요가 없는 사례예요. 다만 이번에는 모든 입력을 미리 작성했어요. 실제 모델이 알맞은 경로만 바꾸거나 긴 대화 동안 올바른 구조를 유지하는지는 확인하지 않았어요.

공개 inputs.json에는 다섯 단계의 양쪽 메시지가 있어요. result.json에는 단계별 실제 spec과 A2UI 메시지, 표시 텍스트, data model이 남았어요. 화면이 비슷하다는 인상에서 멈추지 않고 어느 입력이 상태를 바꿨는지 따라갈 수 있도록 했어요.

*[그림] 네 번째 단계에서 /body의 값만 교체했어요. 카드 구조와 제목은 유지됐어요.*

### 메모를 쓰자 다른 Text에도 반영됐어요

메모의 초기값은 초기 메모였어요. Playwright가 양쪽 input에 입력한 메모라는 문자열을 각각 채웠어요. 화면 아래 Text와 json-render store, A2UI dataModel이 모두 그 문자열로 바뀌었어요. 양방향 바인딩을 확인할 때는 초기값 표시뿐 아니라 사용자 입력이 돌아오는 경로도 봐야 해요.

json-render에서는 $bindState로 /note를 연결하고 우리 Input 구현이 useBoundProp의 setter를 onChange에서 호출해요. A2UI 쪽은 @path가 있는 공식 TextField를 썼어요. 같은 결과라도 어디까지 라이브러리가 맡고 어떤 코드를 앱이 직접 썼는지 구분할 수 있었어요.

이 작은 폼은 입력과 미리보기까지만 확인했어요. 버튼 액션과 서버 저장은 넣지 않았어요. json-render actions는 비어 있고 A2UI action 콜백도 작업을 하지 않아요. 기존 폼을 자동 연결하거나 저장 권한까지 해결해 준다고 넓혀 말할 수는 없어요.

*[그림] 양쪽 입력란에 실제로 입력한 메모예요. 아래 echo와 두 저장소가 같은 값으로 바뀌었어요.*

### 잘못된 타입은 검사 위치에 따라 달랐어요

json-render 0.23.2의 catalog.validate는 Text.text에 숫자 42를 넣어도 통과했어요. 같은 값의 개별 props.safeParse는 실패했어요. 미등록 Script는 전체 검사에서 실패했지만 검증을 생략해 렌더러로 보내면 빈 영역과 경고만 남았어요. 전체 검사와 속성 검사를 같은 보장으로 볼 수 없었던 사례예요.

A2UI 기본 MessageProcessor는 숫자 Text를 Validation failed로 거절했어요. 그런데 미등록 Script는 메시지 처리에 통과했고 화면은 비었어요. validationConfig의 allowUnknownElements를 false로 명시하면 같은 Script가 Unknown component type 오류로 거절됐어요. 기본 설정과 엄격한 설정의 차이를 실제 입력으로 확인했어요.

바인딩된 정상 Text의 /body 값만 42로 바꾸는 실험에서는 두 렌더러 모두 42를 표시했어요. 리터럴 스키마와 런타임 데이터의 검증 경계가 달랐죠. 컴포넌트 이름 제한만 두고 속성·해석된 값·서버 권한까지 보장됐다고 생각하면 놓치는 부분이 생겨요. 빈 화면을 성공한 오류 처리로 세지도 않았어요.

*[그림] 미등록 Script를 검증 없이 렌더한 장면이에요. 양쪽 모두 내용이 비었어요.*

### 깨진 청크와 순서 오류도 남겼어요

json-render에는 root 추가 JSON Patch 한 줄을 17번째 문자에서 잘라 넣었어요. 첫 push의 적용은 0개이고 나머지 줄 뒤에는 1개였어요. 이어 넣은 깨진 JSON 줄은 예외 없이 패치 0개로 지나갔어요. 앱은 프로세스가 살아 있는지 외에도 화면 진행이 멈췄는지 관찰할 필요가 있어 보여요.

A2UI는 파싱된 메시지 객체 배열을 받았어요. createSurface 전에 updateComponents를 보내자 Surface not found for message: fieldbook-answer가 났어요. 이것은 프로토콜 순서 오류예요. A2UI 전송 계층의 반쪽 청크 조립을 재현한 결과와는 구분해요. SSE 재연결과 중단 복구도 이번에는 확인하지 않았어요.

HTTP와 HTTPS 요청은 브라우저에서 차단하고 시도한 주소를 기록했어요. 실제 요청 시도 0건, 모델 호출 0회, uncaught page error 0건이었어요. A2UI의 Markdown renderer 미설정 경고와 json-render의 미등록 타입 경고는 따로 남겼어요. 평문이 표시됐다는 사실을 Markdown이나 보안 전체 검증으로 올리지 않아요.

1. **반쪽 줄**: 0개 뒤 나머지로 1개 적용
2. **깨진 JSON 줄**: 예외 없이 0개 적용
3. **surface 생성 전 갱신**: A2UI는 명시적 오류

### 마치며

조건부 추천이에요. 같은 답변의 첫 표시와 본문 교체, 작은 폼 입력은 두 실제 렌더러에서 작동했어요. React 디자인 시스템에 직접 맞출 때는 json-render의 registry가 구체적인 조정 지점이었어요. 여러 앱이 받을 UI 메시지 규약이 필요하면 A2UI의 surface·component·data 분리를 살펴볼 수 있겠어요.

바로 열 수 있는 비교 화면과 app.jsx, build.mjs, replay.py를 공개했어요. 빌드는 기존 json-render 의존성 프로젝트와 빌드된 A2UI workspace를 재사용했어요. React는 한 복사본으로 맞추고 Zod 3과 4는 유지했어요. 새 인증이나 레지스트리 설정, 유료 API와 키는 쓰지 않았어요.

실서비스 적용 전에는 개별 props와 바인딩 데이터, 실패 안내와 서버 권한을 검증해야 해요. 실제 모델의 계약 준수율, 네트워크 지연, 접근성, 모바일 렌더러는 미검증이에요. 성공한 로컬 UI 재생의 범위를 이렇게 좁혀 두면 자신의 제품에서 다음에 확인할 것을 정하기 쉬워요.

1. **React 부품 중심**: json-render를 살펴봐요
2. **메시지 계약 중심**: A2UI를 살펴봐요
3. **공통 조건**: props·state·권한을 나눠 검사해요

### 써 보니

**된 것**

- 같은 의미의 다섯 단계 실제 재생
- 본문 변경·메모 양방향 반영
- 스키마·순서·청크 실패 대조

**안 된 것 · 아쉬운 것**

- 실제 모델 생성·속도·토큰 비교
- SSE 재연결·모바일·접근성
- 서버 액션 권한 검증

### 어디에 써먹을 수 있을까

- **답변 패널의 중간 상태를 볼 때** [해 봤어요]: 해 봤어요. 카드와 본문 교체를 같은 고정 입력으로 재생하고 기록했어요. 실제 모델이 올바른 메시지를 생성하는지는 별도예요.
- **설정 입력과 미리보기를 연결할 때** [일부만 해 봤어요]: 메모 입력이 저장소와 다른 Text로 반영됐어요. 서버 저장과 취소, 검증 메시지를 포함하는 전체 폼은 확인하지 않았어요.
- **React 부품을 카탈로그로 감쌀 때** [아이디어]: 아이디어예요. registry를 기존 디자인 시스템에 맞출 수 있겠어요. 개별 props와 해석된 상태 값을 함께 검증해야 해요.
- **여러 앱이 UI 메시지를 받을 때** [아이디어]: 아이디어예요. A2UI의 갱신 규약을 후보로 볼 수 있어요. 전송 재연결과 모바일 렌더러·버전 협상은 미검증이에요.

### 바로 시작하려면

기존 의존성 프로젝트와 빌드된 A2UI workspace가 필요해요. 설치 없이 공개 비교 화면을 직접 여는 경로도 있어요.

```
node site/examples/json-render-a2ui/build.mjs work/json-render/demo repos/a2ui work/json-render/repro
```

## 세 줄 요약

- json-render는 허용할 컴포넌트 계약과 React 구현을 연결해 JSON 답변을 그려요. A2UI는 surface·컴포넌트·데이터를 갱신하는 메시지 규약을 제공해요.
- 같은 공개 답변을 두 실제 렌더러에서 재생했어요. 둘 다 논리 단계 2에서 첫 카드를 표시했고 본문 변경과 메모의 양방향 바인딩도 작동했어요.
- 검증 함수 이름만 믿으면 놓치는 경우가 있었어요. json-render의 전체 검사와 개별 props 검사, A2UI의 기본 설정과 엄격한 설정, 바인딩된 값의 검사를 나눠 봐야 해요.

> **주의: 비교 범위**
>
> 모델과 네트워크 응답 대신 로컬 고정 입력을 재생했어요. A2UI를 흉내 낸 화면이 아니라 공식 React 어댑터와 기본 카탈로그를 사용했어요. 첫 표시의 논리 순서를 비교하며 생성 속도·토큰·응답 시간의 우열은 재지 않았어요.

챗봇 답변에 카드와 입력란을 넣고 싶을 때 HTML을 통째로 생성하게 할 필요는 없어요. 앱이 그릴 수 있는 부품을 먼저 정하고 모델은 그 목록 안에서 구조와 값을 말하게 할 수 있죠. json-render와 A2UI가 이 지점에서 비슷해 보여서 기존 글에서는 구조만 비교했어요. 이번에는 같은 답변을 실제 렌더러 두 개에 넣고 어느 상태에서 보이는지, 잘못된 값은 어디에서 막히는지 확인했어요.

의미를 맞춘 입력과 원본 결과를 함께 공개했어요. [비교 화면](examples/json-render-a2ui/index.html)은 서버나 키 없이 열려요. 다음 단계 버튼을 다섯 번 누른 뒤 양쪽 메모를 바꿔 보세요. [입력](examples/json-render-a2ui/inputs.json), [실측 결과](examples/json-render-a2ui/result.json), [재현 설명](examples/json-render-a2ui/README.md)으로 화면 아래의 상태와 대조할 수 있어요.

## 카탈로그는 계약이고 registry는 구현이에요

[json-render 고정 소스](https://github.com/vercel-labs/json-render/tree/ef8bbb3f4595ab171885419ce412e81e895f2c92)는 생성형 UI 프레임워크를 설명해요. 이번 React 예제에서 catalog는 Card·Text·Input 이름과 Zod 속성 규칙을 선언해요. registry에는 그 이름에 맞는 React 함수를 넣었어요. 실제로 HTML을 그리는 코드는 우리가 작성한 함수예요. 모델이 임의의 JavaScript 컴포넌트를 보내 실행하는 구조가 아니죠.

```
const catalog = defineCatalog(schema, {
  components: {
    Text: { props: z.object({text: z.string()}) },
    Input: { props: z.object({label: z.string(), value: z.string()}) }
  }, actions: {}
});
// 실제 공개 app.jsx에는 Card도 등록했어요.
<JSONUIProvider registry={registry} store={store}>
  <Renderer spec={compiler.getResult()} registry={registry}/>
</JSONUIProvider>
```

Provider는 생략하지 않았어요. 이전 실험에서 Renderer만 서버 렌더하자 `useVisibility must be used within a VisibilityProvider`가 났거든요. 이번에는 JSONUIProvider 안에 상태 저장소와 registry를 연결해 실제 브라우저에서 실행했어요. catalog.prompt()에 부품 이름이 포함되는 것까지 이전에 확인했지만 이번 비교에서는 프롬프트를 모델에 보내지 않았어요.

[A2UI 고정 소스](https://github.com/a2ui-project/a2ui/tree/780bb6f0803d90a237d47e9bf733d3389680968f)의 React 쪽은 `MessageProcessor`가 메시지를 상태로 바꾸고 `A2uiSurface`가 그 상태를 그려요. 카드는 공식 basicCatalog의 웹 컴포넌트예요. 그래서 왼쪽의 자체 React 카드와 오른쪽의 기본 카드 모양이 달라요. 이번 목적은 픽셀 동일성보다 같은 내용과 상태가 전달되는지를 보는 것이에요.

## 실행한 버전을 먼저 고정해요

| 항목 | 이번 실행 |
| --- | --- |
| json-render npm 배포본 | core·react 0.23.2 |
| React / react-dom | 19.2.4 |
| json-render용 Zod / esbuild | 4.3.6 / 0.27.0 |
| A2UI React / web\_core | 0.16.1 / 0.16.1 |
| A2UI 프로토콜 / Zod | 1.0 / 3.25.76 |
| 런타임 / 헤드리스 검사 | Node 22.23.3 / Playwright 1.63.0 |

json-render에서 읽은 소스 SHA는 `ef8bbb3f4595ab171885419ce412e81e895f2c92`예요. 실제 실행한 것은 npm 0.23.2예요. 읽은 HEAD와 설치 배포본의 동작을 합치지 않았어요. HEAD의 core schema에는 선택한 타입의 속성을 다시 검사하는 코드가 있지만 아래에서 관측한 배포본의 검사 결과와 구분해야 해요. 저장소 전체는 Node 24 이상을 요구하고 공개 패키지는 이번 Node 22.23.3에서 실행됐어요.

A2UI는 `780bb6f0803d90a237d47e9bf733d3389680968f`의 기존 빌드와 workspace 의존성을 재사용했어요. 이번에 새 인증이나 레지스트리 설정을 추가하지 않았어요. 비교 번들에서는 React를 한 복사본으로 맞추되 Zod 3과 4는 각 라이브러리가 쓰는 버전을 유지했어요. 서로 다른 Zod를 전역 alias 하나로 바꾸는 식의 임의 수정은 하지 않았어요.

## 같은 답변을 다섯 단계로 나눴어요

질문 제목은 `json-render로 답변을 그리면?`으로 고정했어요. 본문은 “공개 글을 설명하는 고정 답변이에요. 카탈로그에 등록한 카드와 본문만 그려요.”에서 “공개 글에 관한 고정 답변이 도착했어요. 모델 호출 없이 두 렌더러의 상태를 바꿨어요.”로 교체해요. 개인 질문이나 계정 데이터는 없어요.

| 논리 단계 | json-render 입력 | A2UI 입력 | 실제 표시 |
| --- | --- | --- | --- |
| 1 | root만 추가 | createSurface | 둘 다 카드 없음 |
| 2 | Card, 빈 children | Card + Column + 제목 Text | 둘 다 첫 카드와 제목 |
| 3 | Text 바인딩 + body 초기값 | Text @path + updateDataModel | 둘 다 초기 본문 |
| 4 | store.set /body | updateDataModel /body | 둘 다 교체 본문 |
| 5 | Input·echo 추가 | TextField·echo 추가 | 둘 다 메모와 반영값 |

*[그림] 두 번째 논리 단계의 실제 화면이에요. 양쪽 모두 제목이 처음 보였어요. A2UI에는 공식 기본 카탈로그를 사용했어요.*

한 논리 단계의 메시지 개수는 같지 않아요. json-render의 Card는 title 속성이 있지만 A2UI Card는 child를 받아 별도 Column과 Text를 연결했어요. 동일한 의미의 UI를 각 계약에 맞춰 작성한 비교예요. 같은 바이트 수·같은 네트워크 청크·같은 모델 출력으로 속도를 겨룬 결과가 아니에요.

```
json-render stage 2
{"op":"add","path":"/elements/answer","value":{"type":"Card","props":{"title":"json-render로 답변을 그리면?"},"children":[]}}

A2UI stage 2
{"version":"1.0","updateComponents":{"surfaceId":"fieldbook-answer","components":[{"id":"root","component":"Card","child":"layout"},{"id":"layout","component":"Column","children":["title"]},{"id":"title","component":"Text","text":"json-render로 답변을 그리면?"}]}}
```

브라우저 검사는 각 단계의 클릭 뒤 requestAnimationFrame 두 번을 기다리고 텍스트와 상태를 저장해요. 단계 1에서는 둘 다 빈 영역이고 단계 2에서 제목이 있는지 확인했어요. 프레임 대기에는 화면 반영을 위한 여유를 둔 것이며 ms 단위 첫 응답 지연을 계측한 값은 아니에요. 입력을 기록해 두면 모델 변동 없이 중간 상태를 회귀 검사할 수 있겠더라고요.

## 본문 변경과 입력 반영을 따로 확인했어요

*[그림] /body만 바꾼 네 번째 단계예요. 양쪽 카드 구조는 두고 본문이 교체됐어요.*

json-render의 Text는 `{"$state":"/body"}`를 읽어요. 네 번째 단계는 spec 패치를 추가하지 않고 `store.set("/body", final)`만 호출했어요. A2UI의 Text는 `{"@path":"/body"}`를 참조하고 updateDataModel로 같은 경로를 바꿔요. 둘 다 새 본문이 표시됐고 두 상태 객체의 값도 일치했어요.

```
json-render
{"type":"Input","props":{"label":"메모","value":{"$bindState":"/note"}},"children":[]}
const [value, setValue] = useBoundProp(props.value, bindings?.value);
// 우리 registry의 input onChange에서 setValue(e.target.value)를 호출해요.

A2UI
{"id":"input","component":"TextField","label":"메모","value":{"@path":"/note"}}
```

*[그림] 다섯 번째 단계에서 양쪽 입력란에 같은 값을 실제로 입력했어요. 각 카드 아래 echo와 data model에 입력한 메모가 반영됐어요.*

입력란의 초기값은 “초기 메모”예요. Playwright가 양쪽 input을 각각 “입력한 메모”로 채웠어요. 화면의 echo와 json-render store, A2UI dataModel 모두 새 값이었어요. 양방향은 이처럼 사용자 입력이 저장소로 돌아가고 다시 다른 표시 요소를 바꾸는지까지 봐야 해요. 정적인 value 표시만 보고 입력 연결이 끝났다고 판단하지 않았어요.

이 성공에는 구현 조건이 있어요. json-render 쪽은 우리가 useBoundProp의 setter를 HTML input의 onChange에 연결했어요. A2UI 쪽은 공식 TextField의 바인딩을 썼고요. 두 도구가 임의의 기존 폼을 자동으로 연결해 준다는 의미는 아니에요. 버튼 액션과 서버 저장은 이 샘플에 넣지 않았어요.

## 스키마 오류를 네 가지로 나눠 넣었어요

| 입력 | json-render 0.23.2 | A2UI 기본 설정 |
| --- | --- | --- |
| 정상 문자열 Text | 전체·개별 props 검사 통과 | 메시지 처리 통과 |
| 리터럴 Text.text=42 | 전체 통과 / 개별 props 실패 | Validation failed로 거절 |
| 미등록 Script | 전체 검사 실패 | 메시지 처리는 통과 |
| 경로에 바인딩된 값 42 | 숫자 42 표시 | 숫자 42 표시 |

json-render에서 가장 헷갈린 것은 `catalog.validate(spec).success`가 true인데 `catalog.data.components.Text.props.safeParse({text:42}).success`는 false였다는 점이에요. 허용 타입 목록을 검사하는 것과 각 컴포넌트 속성을 검사하는 것이 이번 배포본에서는 같은 보장이 아니었어요. 전체 검사 하나만 서버 입력의 최종 관문으로 두기에는 이 사례가 걸려요.

A2UI는 숫자를 Text에 직접 넣으면 `Validation failed for component 'Text' (root): text: Expected string, received number`로 시작하는 오류를 냈어요. 그런데 미등록 Script는 기본 MessageProcessor에서 통과했어요. 같은 기본값으로 화면에 올리면 내용은 비었어요. json-render도 검증을 건너뛰어 Script를 직접 렌더하자 빈 화면과 `No renderer for component type: Script` 경고가 남았어요. 빈 화면을 사용자에게 보여 주는 것은 명확한 거절 UI와는 다른 동작이죠.

*[그림] 미등록 Script를 검증 없이 넘긴 뒤의 실제 화면이에요. 양쪽 내용이 비었어요. 임의 Script가 실행됐다는 뜻이 아니에요.*

A2UI의 [PayloadValidator 소스](https://github.com/a2ui-project/a2ui/tree/780bb6f0803d90a237d47e9bf733d3389680968f/typescript/core/web_core/src/validation/payload-validator.ts)에는 config가 없으면 unknown elements를 허용하는 이유가 적혀 있어요. 같은 실험을 `validationConfig:{allowUnknownElements:false}`로 바꾸자 `Unknown component type 'Script' not found in catalog`로 거절됐어요. strict 설정을 쓰는 예시와 기본값의 실행 결과를 혼동하지 않아야 해요.

```
new MessageProcessor([basicCatalog], () => {}, {
  version: "1.0",
  validationConfig: {allowUnknownElements: false}
});
// 관측: 미등록 Script는 accepted:false
```

바인딩은 또 다른 경계예요. 정상 Text를 /body에 연결한 뒤 상태 값만 42로 바꿔 봤어요. 두 화면 모두 42를 표시했고 uncaught page error는 없었어요. 리터럴의 스키마 검사 결과를 경로에 들어오는 모든 값의 런타임 검사로 일반화하면 안 돼요. 서버 응답과 입력 상태의 도메인 검증을 별도로 두고 바인딩을 해석한 값도 계약에 맞는지 확인할 필요가 있어요.

## 깨진 청크와 잘못된 순서는 다르게 처리했어요

json-render의 createSpecStreamCompiler에 root 추가 JSON Patch 한 줄을 17번째 문자에서 잘라 넣었어요. 첫 push는 newPatches 0개, 나머지 줄을 넣은 뒤에는 1개였어요. 불완전한 줄을 보관했다가 완성되면 적용하는 동작을 확인한 거예요. 이어서 `{invalid json}`을 넣었더니 예외 없이 패치 0개로 지나갔어요. 처리 루프가 죽지 않는 대신 애플리케이션은 진척이 멈췄는지 관찰할 장치가 필요해 보였어요.

A2UI에는 파싱된 메시지 객체 배열을 넣었어요. createSurface 전에 updateComponents를 넣자 `Surface not found for message: fieldbook-answer`가 났어요. 이 검사는 메시지 순서 오류예요. A2UI 전송 계층에서 반쪽 JSON 청크를 조립하는 코드까지 실험한 것은 아니에요. 비교 표에 같은 “스트리밍 오류”로 묶으면 서로 다른 층의 결과가 섞여요.

기본 A2UI 카탈로그는 Markdown renderer가 없다는 경고도 냈어요. 이번 평문은 보였지만 Markdown 표현을 확인했다고 말할 수는 없어요. `@a2ui/markdown-it` 같은 구현을 추가하면 별도의 렌더링·보안 범위를 검토해야 해요. 오류 화면, 재시도, 네트워크 재연결은 두 도구 바깥의 앱 설계에도 걸쳐 있어요.

## 처음부터 따라 하려면

가장 짧은 경로는 공개 비교 화면의 HTML과 bundle.js를 같은 폴더에 내려받아 index.html을 여는 방법이에요. bundle에는 두 실제 렌더러가 함께 들어 있어 런타임 설치나 네트워크가 필요 없어요. 입력·출력과 소스도 같은 폴더에 있으니 실험을 바꿔 볼 수 있고요. 번들 크기를 어느 한 라이브러리의 제품 크기로 인용하지는 마세요.

```
node site/examples/json-render-a2ui/build.mjs \
  work/json-render/demo repos/a2ui work/json-render/repro
uv run --quiet --with playwright==1.63.0 python -I \
  site/examples/json-render-a2ui/replay.py \
  work/json-render/repro/index.html work/json-render/repro-proof
```

직접 빌드할 때 첫 인수는 json-render 의존성이 있는 프로젝트, 둘째는 빌드된 A2UI 저장소, 셋째는 새 출력 폴더예요. 원본 [app.jsx](examples/json-render-a2ui/app.jsx)와 [build.mjs](examples/json-render-a2ui/build.mjs), [헤드리스 재생 검사](examples/json-render-a2ui/replay.py)를 공개했어요. 실행 로그와 캡처는 출력 폴더 아래 logs·shots에 생겨요. Python 검사는 HTTP(S) 요청을 차단하면서 시도한 주소를 기록해요. 이번 결과는 요청 시도 0건, 모델 호출 0회, uncaught page error 0건이에요.

json-render 의존성은 기존 프로젝트의 lock을 재사용했고 처음 설치할 때 --ignore-scripts를 썼어요. A2UI도 이전에 설치·빌드한 workspace를 재사용했어요. 새 환경용 고정 버전 설치 명령과 원래 package-lock은 README에 있어요. A2UI의 기존 명령은 `corepack yarn install --mode=skip-build`와 `corepack yarn workspace @a2ui/react-explorer build`였어요. 새로 설치할 때는 해당 커밋의 스크립트를 다시 읽어야 해요.

A2UI 저장소의 @a2ui 스코프는 인증이 필요한 레지스트리 설정을 포함해요. 기존 레포 안에서는 workspace 링크를 사용했고 이번 실행도 그 빌드로 끝냈어요. 레포 밖 npm 설치가 인증 없이 된다고 검증한 것은 아니에요. 인증 설정을 고치거나 토큰을 찾지 않았어요. 의존성 준비가 부담스러우면 미리 빌드된 고정 입력 예제로 렌더링 범위부터 확인할 수 있어요.

## 써 보니 선택 기준이 구체적이었어요

이미 React 디자인 시스템과 상태 저장소가 있다면 json-render 쪽이 각 컴포넌트의 계약과 구현을 직접 조정하는 감각이었어요. 이번에도 Card의 title과 Input의 이벤트를 우리 코드에 맞춰 정의했어요. 그 유연성만큼 개별 props 검사, 바인딩 값의 검증, 에러 표시를 앱이 어떻게 연결할지 드러나더라고요.

A2UI에서는 surface 생성·컴포넌트 갱신·데이터 갱신의 책임이 메시지로 나뉘었어요. 같은 메시지를 다른 앱 셸로 보내는 계약이 필요할 때 살펴볼 구조예요. 이번에는 웹 React 어댑터만 다시 실행했고 모바일 렌더러 간 동일성은 확인하지 않았어요. 기본 카탈로그의 외형이나 strict 설정이 제품 요구와 맞는지도 직접 확인해야 해요.

두 도구 모두 허용한 UI 부품으로 답변을 제한하는 출발점이 될 수 있어요. 다만 컴포넌트 이름을 제한하는 것과 버튼 뒤의 업무 권한을 보장하는 것은 별개의 검사예요. 이번 registry에는 actions가 없고 A2UI action 콜백은 아무 작업도 하지 않아요. 실제 저장이나 결제를 붙인다면 서버가 요청 권한과 입력을 다시 검증해야 해요. 이 실험은 그 권한을 검증한 결과가 아니에요.

## 어디에 써먹을 수 있을까

### 답변 패널의 중간 상태를 고정해서 볼 때

해 봤어요. 첫 카드만 있는 상태에서 본문을 넣고 다시 교체하는 과정을 두 렌더러로 재생했어요. 고정 메시지와 상태 스냅샷을 회귀 검사 자료로 남길 수 있어요. 모델이 실제로 그 순서의 올바른 메시지를 생성하는지는 별도 시험이에요.

### 설정 입력과 미리보기를 연결할 때

일부 해 봤어요. 메모를 입력하고 다른 Text에 즉시 반영하는 작은 폼은 작동했어요. json-render는 직접 setter를 연결했고 A2UI는 TextField를 썼어요. 검증 메시지와 서버 저장·취소까지 있는 설정 화면은 만들지 않았어요.

### React 부품을 카탈로그로 노출할 때

아이디어예요. 기존 디자인 시스템을 registry에 감싸면 앱의 외형과 이벤트를 유지할 수 있겠어요. 이번 0.23.2의 숫자 속성 사례처럼 전체 spec 검사 외에 컴포넌트별 계약과 해석된 상태를 점검해야 해요.

### 여러 앱이 같은 UI 메시지를 받을 때

아이디어예요. A2UI의 명시적인 surface·component·data 갱신 규약을 후보로 볼 수 있어요. 웹 고정 재생만 확인했으니 전송 재연결, 버전 협상, 모바일 렌더러와 민감한 데이터 전송은 적용 전에 따로 검증할 범위예요.

## 마치며

조건부 추천으로 남겨요. 같은 답변의 첫 표시와 상태 변경, 실제 메모 입력은 두 렌더러에서 확인했어요. 대신 스키마 실패는 도구 이름 하나로 묶을 수 없었어요. json-render의 개별 props 검사와 A2UI의 strict 설정, 바인딩 데이터 검증을 명시한 뒤 자신의 UI 계약을 시험해 보는 편이 좋겠어요. 모델 생성 품질과 실서비스 권한은 이 글의 성공 범위에 들어 있지 않아요.

## 부록 실행 기록

초기 Card·Text 실험은 JSON Patch 5개로 카드 1개·본문 0개에서 카드 1개·본문 1개가 됐어요. 이번 양방향 비교 입력은 Input·echo를 추가해 JSON Patch 7개와 A2UI 메시지 6개를 다섯 논리 단계로 묶었어요. 단계 수와 전송 항목 수를 구분해 주세요.

기존 json-render 클론은 19MB, 기존 공개 패키지 실험 프로젝트는 27MB였어요. 이번에는 work/json-render/deeper에 재생 코드·로그·캡처를 추가하고 site/examples/json-render-a2ui에 공개 자료를 저장했어요. A2UI의 기존 대용량 의존성은 새로 받지 않았어요. 새로 폴더 밖에 설치한 도구나 설정은 없고 서버도 띄우지 않았어요. 헤드리스 브라우저는 검사 뒤 종료했어요.

프로젝트 둘 다 Apache-2.0이에요. 비교 화면에는 다른 의존성도 포함하므로 [번들 의존성 라이선스](examples/json-render-a2ui/THIRD_PARTY_LICENSES.txt)와 bundle의 법적 고지를 함께 남겼어요. 재현 코드·입력은 [공개 폴더 설명](examples/json-render-a2ui/README.md)에서 찾아갈 수 있어요. 1회 실행이며 부하·성능·접근성·생성 품질 시험으로 일반화하지 않아요.
