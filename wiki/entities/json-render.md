---
name: json-render
description: 허용 컴포넌트 카탈로그와 registry로 JSON spec을 화면으로 그리는 프레임워크. 고정 답변의 점진 렌더와 공개 패키지 검증의 한계를 볼 때 읽는다.
aliases: ["json-render", "vercel-labs/json-render", "@json-render/core", "@json-render/react", "SpecStream"]
metadata:
  type: tool
  repo: vercel-labs/json-render
  homepage: https://json-render.dev
  license: Apache-2.0
  tags: [AI×FE, 에이전트 UI, React]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-json-render]
  goals: [llm-app, ui-design]
  use_when: "React 답변 영역을 허용한 카드와 본문으로 제한하고 부분 상태를 렌더링할 때. 개별 props 검증을 함께 확인한다."
  avoid_when: "카탈로그 검증 하나로 속성 타입과 액션 권한을 모두 보장하려 할 때. 실제 모델 생성 품질은 미검증이다."
  install_risk: low
  cost: "기존 실험 프로젝트 27MB·클론 19MB 재사용, A2UI 기존 workspace 재사용, 모델 호출0회; 속도 비교 없음"
  evidence: one-run
---

## Current picture

- 공개 패키지 `@json-render/core`·`@json-render/react` 0.23.2로 `Card`·`Text` 카탈로그와 실제 React 렌더를 실행했다. 읽은 저장소 HEAD는 `ef8bbb3f4595ab171885419ce412e81e895f2c92`이며 설치 배포본과 구분한다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 공개 글에 관한 고정 답변을 JSON Patch 5개로 적용했고, 중간 카드 1개·본문 0개에서 최종 카드 1개·본문 1개로 바뀌었다. 실제 질문 데이터와 모델 API는 쓰지 않았다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 정상 spec은 카탈로그 검사 성공, 미등록 `Script` 타입은 실패했다. 숫자 `Text.text`는 전체 검사에서 통과했지만 개별 `Text.props.safeParse`에서 실패했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- [[a2ui]] 공식 React·web_core 0.16.1과 같은 의미의 고정 답변을 다섯 단계로 실제 재생했다. 양쪽 첫 카드 표시 단계2, 본문 변경·메모 양방향 반영 성공; 모델·속도·토큰 비교는 아니다. was 기존 기록의 구조 비교 only until 이번 보강, per 2026-12-05-json-render. [source: 2026-12-05-json-render | as-of: 2026-12-05]

다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Related.

## Verdict

- (판정) 조건부 추천: 고정 JSON의 점진 렌더와 타입 목록 제한은 확인했지만 공개 0.23.2에서 속성 타입을 놓친 사례가 있다(1회). 개별 Zod 검사를 함께 두는 조건이다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- (판정) 설치는 별도 프로젝트 안에서 `--ignore-scripts`로 끝났고 모델 호출은 0회였다. 등록한 액션의 권한까지 검증하는 도구로 취급하지 않는다. 주의점은 [[cautions-medium-2]]의 490번이다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## How to run

- 실행한 설치 명령: `npm install --ignore-scripts @json-render/core@0.23.2 @json-render/react@0.23.2 react@19.2.4 react-dom@19.2.4 zod@4.3.6`. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- `defineCatalog(schema, ...)`로 계약, `defineRegistry`로 구현을 정의하고 `JSONUIProvider` 안에 `Renderer`를 둔다. Provider 없이 첫 서버 렌더는 `useVisibility must be used within a VisibilityProvider` 오류가 났다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- `createSpecStreamCompiler({elements:{}}).push(chunk)`로 줄 단위 JSON Patch를 적용한다. 초기 Card·Text 실험은 총5개 패치였고 보강 비교는 7개 패치·A2UI 메시지6개를 다섯 논리 단계로 묶었다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 새 비교의 실행은 `node site/examples/json-render-a2ui/build.mjs work/json-render/demo repos/a2ui work/json-render/repro`, `uv run --quiet --with playwright==1.63.0 python -I site/examples/json-render-a2ui/replay.py work/json-render/repro/index.html work/json-render/repro-proof`다. 첫 인수는 의존성이 설치된 프로젝트, A2UI는 기존 빌드 workspace다. 공개 prebuilt index는 설치 없이 열린다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## Observed results

- 헤드리스 브라우저에서 2번째·5번째 상태를 캡처했고 최종 본문 일치 검사 통과, 브라우저 실행 오류 0건이었다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 검증 없이 미등록 타입을 렌더러에 넣으면 `No renderer for component type: Script` 경고를 남기고 해당 요소는 비었다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- `catalog.prompt()` 결과에 Card와 Text 이름이 포함됐다. 라이브러리는 모델을 직접 호출하지 않는다고 공식 README가 설명하며 이번 실험에서도 모델 호출은 0회였다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 비교는 root/surface만 생성 → 첫 카드·제목 → 초기 본문 → /body 교체 → 메모·echo 추가의 순서다. 단계별 payload 수와 UI 부품은 다르고 두 animation frame 대기 뒤 텍스트·상태를 검사했다. 속도 벤치마크가 아니다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- `$bindState:/note`와 `useBoundProp` setter를 직접 input onChange에 연결했다. 실제 입력 `입력한 메모`가 store와 echo에 반영됐으며 A2UI `TextField`의 `@path`도 같은 결과였다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 바인딩된 `/body`를 42로 바꾸자 양쪽 모두 42를 표시했다. 리터럴 props 스키마 검사와 해석된 상태 값의 검증을 분리해야 한다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 단일 patch 줄을 첫17문자로 나누면 적용0개 뒤 나머지에서1개였다. `{invalid json}\n`은 예외 없이 적용0개로 지나갔다. A2UI는 파싱된 객체로 시험했고 전송 청크 조립 비교는 아니다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## Limits and gotchas

- 모델 생성 품질, 실제 네트워크 스트리밍 지연, 액션 권한, 접근성, 연결 중단은 시험하지 않았다. 브라우저는 버튼으로 패치 순서를 재생했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 전체 저장소는 Node 24 이상을 요구한다. 이번 공개 패키지는 Node 22.23.3에서 실행됐으며 저장소 전체의 호환성으로 일반화하지 않는다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 읽은 HEAD의 `packages/core/src/schema.ts`에는 선택 타입별 속성을 재검사하는 코드가 있었다. 공개 0.23.2의 실행 결과와 혼동하지 않는다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## Security and privacy

- 고정 답변을 파일 URL로 열었고 서버를 띄우지 않았다. 보강 재생에서는 HTTP(S)를 차단하고 브라우저 요청 시도0건을 기록했다. 전체 OS 네트워크 계측은 아니다. 모델 호출0회이며 uncaught page error0건, Markdown renderer 미설정·미등록 타입 경고는 별도로 남겼다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- 루트 `prepare`의 husky와 dev의 portless는 실행하지 않았다. esbuild postinstall도 끄고 설치된 플랫폼 실행 파일로 번들했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- actions는 비어 있고 A2UI action callback도 no-op이다. 서버 권한이나 실제 저장을 시험하지 않았다. 번들에 두 렌더러가 함께 들어 있어 그 크기를 개별 제품 크기로 인용하지 않는다. [source: 2026-12-05-json-render | as-of: 2026-12-05]

## Related

- [[a2ui]] — 허용 부품으로 데이터를 그리는 공통점, 메시지 프로토콜과 spec 프레임워크라는 책임 차이를 비교했다. [source: 2026-12-05-json-render | as-of: 2026-12-05]
- [[2026-12-05-json-render]] — 실제 실행 로그, 캡처, 한계가 있는 원문. [source: 2026-12-05-json-render | as-of: 2026-12-05]
