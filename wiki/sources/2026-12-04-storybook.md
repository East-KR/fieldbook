---
name: 2026-12-04-storybook
description: "원문 글: Storybook 11, 컴포넌트 재사용보다 테스트 실행 경로에서 나타난 에이전트 효과. 주문 관리 예제 앱에 Storybook 11을 설치해 init 구성부터 Vitest 브라우저 테스트, 접근성 및 상호작용 검사, 에이전트 스킬과 MCP 서버까지 검증했습니다."
metadata:
  type: "article"
  title: "Storybook 11, 컴포넌트 재사용보다 테스트 실행 경로에서 나타난 에이전트 효과"
  date: "2026-12-04"
  repo: "storybookjs/storybook"
  tags: ["AI×FE", "에이전트 스킬", "MCP", "테스트", "접근성", "디자인 시스템"]
  reading_minutes: 31
  byline: "github.com/storybookjs/storybook 읽는 데 31분 storybook 11.0.2, 소스 c2dbf28 (next, 2026-12-03)"
  human_page: "../../site/2026-12-04-storybook.html"
---

# Storybook 11, 컴포넌트 재사용보다 테스트 실행 경로에서 나타난 에이전트 효과

주문 관리 예제 앱에 Storybook 11을 설치해 init 구성부터 Vitest 브라우저 테스트, 접근성 및 상호작용 검사, 에이전트 스킬과 MCP 서버까지 검증했습니다.

## 요약

Storybook 11을 주문 관리 예제에 붙여 `init`부터 테스트, 에이전트 스킬과 MCP까지 직접 실행해 봤습니다. 브라우저 테스트 묶음은 바로 실무에 쓸 만했고 에이전트 기능은 컴포넌트 재사용보다 검증 절차 준수에서 차이가 났습니다.

**판정: 도입 권장** 스토리 18개 테스트가 5.2초 만에 돌았고 의도적으로 심은 버그 세 가지를 모두 잡아냈습니다. 다만 텔레메트리가 기본 활성화돼 있고 `init` 설치 범위가 무거우므로 `STORYBOOK_DISABLE_TELEMETRY=1` 설정과 `"latest"` 의존성 버전 고정을 함께 챙겨야 합니다. 세 세션 비교는 각 1회 실행 결과입니다.

### 동작 구조

1. **스토리 작성**: 컴포넌트마다 `*.stories.jsx`에 상태를 정의하고 `play` 함수로 클릭과 입력을 검증합니다
2. **매니페스트 생성**: 스토리와 prop 타입, JSDoc 설명을 추출해 JSON으로 묶습니다
3. **스킬, CLI, MCP**: 에이전트가 `docs list`, `docs show`로 컴포넌트 문서를 조회합니다
4. **테스트 실행**: Vitest가 headless Chromium에서 상호작용과 axe-core 접근성 검사를 실행합니다
5. **리뷰 페이지**: 변경된 스토리를 한 화면에 모아 로컬에서 검토합니다

### Storybook 11의 기본 에이전트 통합 검증

Fieldbook의 디자인 및 QA 가이드에서 Storybook은 그동안 미검증 항목으로 남아 있었습니다. 컴포넌트를 상태별로 분리해 확인하고 문서화하는 도구라는 점은 널리 알려져 있지만 동일 실험대에서 직접 설치해 측정한 적은 없었습니다.

12월 1일 출시된 Storybook 11.0부터는 `init` 실행 시 에이전트용 스킬과 `AGENTS.md` 섹션 설치 여부를 묻고 기본값을 yes로 둡니다. 주류 도구가 내장한 에이전트 기능의 실효성과 사내 공통 컴포넌트 재사용률 변화를 확인했습니다.

1. **설치**: 공통 예제 앱 order-admin에 `init` 실행
2. **스토리 작성**: 공통 컴포넌트 4종과 취소 확인 모달
3. **테스트 검증**: 접근성, 상호작용, 시각 회귀 확인
4. **세 세션 비교**: 무스킬, 스킬, MCP 환경에 동일 과제 부여

### 네 계층으로 구성된 Storybook 11 에이전트 지원

Storybook은 컴포넌트를 앱 본체에서 분리해 상태별로 렌더링하는 워크숍 도구입니다. 버전 9 이후 테스트 러너로 확장됐고 11에서는 에이전트 연동 기능이 전면에 배치됐습니다.

설치되는 스킬 파일 자체는 가볍습니다. SKILL.md 일곱 개를 모두 합쳐도 8,117바이트이며 실제 세부 지침은 `npx storybook skills <id>`가 현재 프로젝트 설정을 읽어 동적으로 출력합니다. MCP 애드온은 동일 기능을 개발 서버의 `/mcp` 엔드포인트로 노출하지만 공식 문서는 MCP보다 스킬 사용을 권장합니다.

1. **스킬**: `component-docs`, `write-stories`, `test-stories`, `ui-review` 등 제공
2. **`AGENTS.md` 섹션**: 컴포넌트 조회, 스토리 작성, 테스트 실행, 리뷰 안내의 4단계 절차
3. **`storybook tools` CLI**: 문서 조회, 변경 스토리 탐색, 테스트 실행을 개발 서버 없이 수행
4. **MCP 서버**: `@storybook/addon-mcp`가 도구 8개를 `/mcp` 경로로 노출

*[그림] 개발 서버의 /mcp 안내 화면입니다. 도구 8개가 dev, docs, test 세 범주로 나뉘어 표시됩니다.*

### `init` 1회 실행으로 추가되는 파일과 의존성

기본 옵션 `--yes`에 `--no-dev`만 붙여 실행하자 39.5초가 걸렸습니다. 컴포넌트 워크숍 외에 Vitest 브라우저 테스트, 접근성 검사, 스킬 7개, `AGENTS.md` 안내 섹션이 한 번에 설치됩니다.

주의할 점은 버전 미고정 항목입니다. `vitest`와 `playwright`를 포함한 의존성 5개가 `package.json`에 `"latest"`로 기록되고 스킬 설치 시에도 `npx skills@latest`를 호출합니다. 스킬 저장소 태그는 `v11.0.2`로 고정되지만 설치 CLI 버전은 고정되지 않습니다. `CLAUDE.md`는 자동 생성되지 않으므로 사용하는 에이전트가 `AGENTS.md`를 읽는지 확인해야 합니다.

- 39.5 초: `init` 1회 소요 시간, 브라우저 다운로드 포함
- 39MB → 150MB: `node_modules` 용량 증가
- 49 개: 생성되거나 수정된 프로젝트 파일 수
- +586 MB: 작업 폴더 외부 Playwright 브라우저 캐시 증가량

### 스토리 18개 작성과 5.2초 브라우저 테스트 실행

사내 공통 컴포넌트를 `Button`, `Input`, `Select`, `ConfirmDialog` 네 개로 확장하고 다섯 개 파일에 스토리 18개를 작성했습니다. 문법은 `write-stories` 스킬 출력이 안내한 CSF Factories 형식을 따랐으며 App 스토리의 `play` 함수로 취소 클릭 시 모달 표시와 닫기 클릭 시 주문 유지를 검증했습니다.

스킬이 안내한 `npx storybook tools test run`을 실행하자 18개 스토리가 5.2초 만에 모두 통과했습니다. 함께 실행된 접근성 검사는 기존 예제 앱의 주문 표 빈 제목 셀 `<th></th>`을 `empty-table-header` 경고로 잡아냈는데, 앞선 여러 디자인 스킬 실험에서는 한 번도 보고되지 않았던 항목입니다.

*[그림] ConfirmDialog의 Confirm 스토리 화면이며 Interactions 패널에 play 세 단계가 PASS로 표시됩니다.*

*[그림] Accessibility 패널에 표시된 빈 표 제목 셀 경고이며 사이드바 노란 아이콘이 경고 스토리를 가리킵니다.*

테스트 출력 마지막에는 에이전트 행동 지침 두 줄이 함께 붙습니다. 직접 수정한 코드로 생긴 오류만 고치고 기존 경고는 보고만 할 것, 색상 대비 같은 디자인 변경은 사용자에게 먼저 물을 것을 지시합니다.

### 의도적 결함 3종 주입과 로컬 시각 회귀 검증

검출 범위를 확인하기 위해 세 가지 결함을 직접 넣었습니다. 모달 닫기 버튼에 `onConfirm`을 잘못 연결하고 위험 버튼 글자색 명암비를 낮췄으며 `Input`의 `<label>`에서 `htmlFor`를 제거했습니다. 잘못 연결된 핸들러와 끊어진 라벨은 상호작용 테스트가 잡아내 실패 3건이 기록됐습니다. 입력칸에 `placeholder`가 남아 있어 axe 접근성 검사만으로는 라벨 누락이 잡히지 않았습니다.

명암비 2.59:1 위반은 serious 등급으로 검출됐으나 기본 설정이 경고여서 테스트 종료 코드는 성공으로 끝났습니다. `npx vitest run --project=storybook`을 직접 실행하면 접근성 경고가 출력에 전혀 나타나지 않으며, 실패로 막으려면 `.storybook/preview.jsx`에 `a11y: { test: 'error' }`를 설정해야 합니다.

기본 시각 회귀 도구인 Chromatic은 외부 계정 연동이 필요해 생략하고 Vitest 내장 `toMatchScreenshot`으로 대체 검증했습니다. 버튼 좌우 패딩을 14px에서 18px로 바꾸자 즉시 픽셀 차이 실패를 잡아냈습니다.

*[그림] 왼쪽부터 기준 이미지, 버튼 여백 변경 후 이미지, 차이 비교 이미지이며 변경된 버튼 테두리만 붉게 표시됩니다.*

기준 스크린샷은 운영체제별로 별도 생성되므로 CI 환경에 적용하려면 CI와 동일한 OS에서 기준 이미지를 생성해야 합니다.

### 반품 요청 화면 구현 3개 세션 비교 결과

동일 프로젝트를 세 벌 복사해 반품 요청 화면을 새로 만드는 과제를 맡겼습니다. A는 스킬과 `AGENTS.md` 및 MCP를 모두 제거한 환경, B는 `init` 기본 스킬 환경, C는 스킬 대신 MCP를 연결한 환경입니다. 세 세션 모두 동일 모델 하위 세션으로 구성한 재현 실험입니다.

컴포넌트 재사용률에는 차이가 없었습니다. 세 세션 모두 공통 컴포넌트 4종을 전부 재사용했고 원시 HTML 폼 태그 사용은 0건이었으며 작성한 스토리 수도 같았습니다. 컴포넌트가 한 폴더에 네 개뿐이라 A 세션도 README와 기존 스토리 파일만 읽고 구조를 파악했습니다.

차이가 발생한 지점은 테스트 실행 경로였습니다. A는 일반 `npx vitest`만 실행해 접근성 경고를 확인하지 못한 반면 B와 C는 Storybook 전용 테스트 명령을 실행해 기존 빈 헤더 셀 경고를 사용자에게 함께 보고했습니다.

*[그림] C 세션이 작성한 ReturnRequest 스토리 화면이며 공통 Select, Input, Button을 재사용해 기존 화면과 스타일이 일치합니다.*

- 69,986 토큰: A 설정 없음, 146.1초 소요 1회
- 76,119 토큰: B 스킬 적용, 142.4초, 1.09배 1회
- 90,451 토큰: C MCP 적용, 197.3초, 1.29배 1회

MCP 방식은 개발 서버를 상시 띄워 두어야 하고 도구 8개 스키마 설명만 19,707바이트를 차지해 소규모 저장소에서는 스킬 방식이 더 경제적이었습니다. 다만 컴포넌트가 외부 디자인 시스템 패키지에 분리돼 있거나 참고할 기존 스토리가 없는 환경에서는 재사용률 차이가 달라질 수 있습니다.

### 로컬 UI 리뷰 페이지와 텔레메트리 전송 항목

B와 C 세션 모두 `AGENTS.md` 4단계 지침에 따라 응답 마지막에 `/ui-review` 실행을 안내했습니다. MCP `review-create`를 직접 호출해 보니 변경된 스토리를 묶은 리뷰 페이지가 로컬 개발 서버 내부에만 생성됐고 외부 업로드는 없었습니다. 노출할 스토리 묶음은 에이전트가 직접 선별하므로 누락 가능성은 염두에 두어야 합니다.

텔레메트리는 로컬 수신 서버로 리다이렉트해 전송 본문을 확인했습니다. 명령 세 번에 이벤트 7개가 수집됐고 모든 이벤트에 실행 에이전트 이름 `claude`가 포함됐습니다. 패키지 버전, 애드온 목록, 테스트 및 접근성 위반 건수도 함께 담기며 컴포넌트 이름이나 파일 경로, 소스 코드는 포함되지 않았습니다.

*[그림] review-create 호출로 생성된 로컬 리뷰 페이지이며 그룹 제목과 선정 사유는 에이전트가 작성한 문구입니다.*

MCP `test-run` 호출 시 개발 서버가 띄운 브라우저 테스트 프로세스가 23315 포트를 계속 점유해 다른 복사본의 테스트가 포트 충돌로 실패하는 현상도 확인됐으며 개발 서버 종료 후 해소됐습니다.

### 검증 결과

**된 것**

- `init` 한 번으로 스토리, Vitest 브라우저 테스트, 접근성 검사가 함께 구성됩니다
- `play` 상호작용 테스트가 잘못 연결된 이벤트 핸들러와 끊어진 라벨을 잡아냈습니다
- `storybook tools test run` 출력에 에이전트용 후속 행동 지침이 함께 포함됩니다
- JSDoc에 작성한 한국어 컴포넌트 설명이 `docs list`와 `docs show`에 그대로 반영됩니다
- 클라우드 연동 없이 Vitest `toMatchScreenshot`만으로 로컬 시각 회귀 검사가 동작했습니다

**안 된 것과 아쉬운 점**

- 소규모 단일 폴더 저장소에서는 스킬과 MCP가 컴포넌트 재사용률을 높이지 못했습니다
- 접근성 검사가 기본 경고 모드라 별도 설정 없이는 테스트 실패로 이어지지 않습니다
- 타입 선언이 없는 JS 프로젝트에서는 props 타입이 `any`로 표시됩니다
- 공식 문서 설명과 달리 11.0.2 `init`이 `storybook-init` 스킬까지 프로젝트에 설치합니다
- 기본 시각 회귀 도구인 Chromatic은 외부 계정이 필요해 실행하지 않았습니다

### 적합한 상황

**적합한 경우**

- 사내 공통 컴포넌트 체계를 갖추고 에이전트에게 화면 구현을 맡기는 팀
- 에이전트 작업 마무리 단계에 `npx storybook tools test run --changed` 검증을 강제하려는 팀
- 현대화 to-be 컴포넌트의 상태별 기준 스크린샷을 로컬에 남기려는 프로젝트

**맞지 않는 경우**

- 컴포넌트 몇 개가 한 폴더에 모인 소규모 저장소에서 재사용 향상만 기대하는 경우
- 의존성 증가와 수백 MB 단위 브라우저 캐시 설치가 부담스러운 환경
- 스토리 코드를 외부 클라우드로 보낼 수 없는데 기본 Chromatic 경로를 쓰려는 경우

### 활용 시나리오

- **공통 컴포넌트 사용법을 에이전트에 전달할 때** [직접 확인]: JSDoc에 사용 기준을 적고 스토리를 추가하면 `docs list`와 `docs show`가 에이전트에 그대로 전달합니다. 소규모 예제 저장소에서는 재사용 차이가 나타나지 않았습니다.
- **에이전트 구현 결과를 브라우저 테스트로 마무리할 때** [직접 확인]: `npx storybook tools test run --changed`로 변경된 스토리만 골라 상호작용과 접근성 검사를 실행합니다. 신규 화면에만 에러 차단을 먼저 적용할 수 있습니다.
- **신규 컴포넌트의 시각 회귀 기준 이미지를 관리할 때** [일부 확인]: 상태별 스토리를 작성하고 `toMatchScreenshot`으로 기준 이미지를 저장하면 수정 후 픽셀 차이를 수치로 확인합니다. 모달과 버튼 2종만 시험했으며 CI와 동일 OS에서 생성해야 합니다.
- **변경된 UI 스토리를 한 페이지에 모아 검토할 때** [직접 확인]: 화면 작업 후 `/ui-review`를 실행하면 변경 스토리를 컴포넌트부터 페이지 순으로 묶어 로컬 페이지에 표시합니다. 에이전트가 대상을 추리므로 누락 여부는 별도로 확인해야 합니다.

### 설치 전 확인 사항

- [중간] 텔레메트리가 기본 활성화돼 있으며 실행 에이전트 이름까지 전송합니다. 설정 파일 로드 전 발생하는 `boot` 이벤트까지 차단하려면 환경변수 `STORYBOOK_DISABLE_TELEMETRY=1`을 설정해야 합니다.
- [중간] `init`이 의존성 5개를 `"latest"`로 기록하고 스킬 설치 시 `npx skills@latest`를 호출하므로 설치 직후 버전을 고정해야 합니다.
- [낮음] 개발 서버 실행 중에는 포트, 프로젝트 경로, 접속 토큰이 담긴 파일이 HOME 하위 `.storybook/instances/`에 유지됩니다.
- [낮음] 문서 기준으로 기본 시각 회귀 애드온인 Chromatic은 계정이 필요하며 스토리를 외부 클라우드에 업로드합니다.

### 시작 명령

텔레메트리를 비활성화한 상태로 `init`을 실행하고 스토리를 작성한 뒤 테스트를 실행합니다.

```
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook@11.0.2 init --features docs test a11y ai --no-dev
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook tools test run
```

## 세 줄 요약

- Storybook 11의 `init`은 컴포넌트 워크숍에 Vitest 브라우저 테스트, 접근성 검사, 에이전트 스킬 7개, `AGENTS.md` 안내 섹션을 묶어 한 번에 설치합니다. 예제 앱 기준 39.5초가 걸렸고 파일 49개가 생성되거나 변경됐으며, `node_modules`는 39MB에서 150MB로 늘고 Playwright 브라우저 캐시 586MB가 추가됐습니다.
- Button, Input, Select, 확인 모달 등 공통 컴포넌트 네 개에 스토리를 작성한 뒤 신규 화면 구현 과제를 세 세션에 맡겼습니다. 스킬과 MCP 유무에 상관없이 세 세션 모두 네 컴포넌트를 전부 재사용하고 스토리까지 작성했습니다. 차이는 테스트 실행 경로에서 발생해 스킬 및 MCP 세션은 기존 접근성 경고를 확인해 보고한 반면 무스킬 세션은 경고가 출력되지 않는 일반 `npx vitest`만 실행했습니다.
- 텔레메트리가 기본 활성화돼 있으며 에이전트 실행 시 에이전트 이름(`claude`)과 접근성 위반 건수 등이 함께 전송되므로 `STORYBOOK_DISABLE_TELEMETRY=1` 환경변수로 꺼 두어야 합니다. 컴포넌트 구조가 단순한 소규모 저장소에서는 각 1회 실행 기준 MCP보다 스킬 방식이 토큰과 시간을 덜 썼습니다.

Fieldbook의 디자인 및 QA 가이드에서 Storybook은 주류 도구이면서도 미검증 상태로 남아 있었습니다. 컴포넌트를 상태별로 분리해 확인하고 문서화와 시각 리뷰를 붙이는 역할은 잘 알려져 있으나 동일 실험대에서 직접 설치하고 측정한 기록이 없었습니다.

12월 1일 출시된 Storybook 11.0과 12월 3일 나온 11.0.2부터는 `init` 과정에서 에이전트용 스킬과 `AGENTS.md` 섹션 설치 여부를 묻고 기본값을 yes로 둡니다. 앞서 impeccable, hallmark, ui-ux-pro-max, shadcn-skills 등 여러 디자인 스킬을 검증한 만큼, 주류 워크숍 도구가 직접 제공하는 에이전트 기능의 특성과 사내 공통 컴포넌트 재사용 효과를 확인했습니다.

공통 예제 앱인 order-admin에 Storybook을 설치해 공통 컴포넌트와 취소 확인 모달 스토리를 작성하고 접근성 및 상호작용 테스트와 시각 회귀를 검증한 뒤, 동일한 신규 화면 과제를 무스킬 세션, 스킬 세션, MCP 세션에 각각 맡겨 비교했습니다.

## Storybook 11의 4단계 에이전트 지원 구조

Storybook은 개별 컴포넌트를 애플리케이션에서 분리해 상태별로 렌더링하는 워크숍입니다. 컴포넌트마다 `*.stories.jsx` 파일에 상태별 스토리를 정의하고 `storybook dev` 개발 서버에서 확인합니다. 버전 9부터는 테스트 플랫폼 역할이 강화되어 Vitest 애드온이 각 스토리를 headless Chromium 테스트로 실행하고 스토리 내부 `play` 함수로 클릭과 입력 동작을 검증하며 접근성 애드온이 동일 실행에 axe-core 검사를 결합합니다.

버전 11에서 중점적으로 추가된 에이전트 연동 기능은 네 계층으로 구성됩니다.

- **스킬**은 `component-docs`, `write-stories`, `test-stories`, `ui-review`, `storybook-setup`, `storybook-upgrade`로 나뉩니다. 각 SKILL.md 파일은 1KB 안팎이며 본문은 사실상 `npx storybook skills <id>`를 실행해 출력을 따르라는 지시 한 줄입니다. 실제 상세 지침은 프로젝트에 설치된 Storybook 버전이 설정 파일을 읽어 실시간으로 생성합니다.
- **`AGENTS.md` 섹션**은 UI 수정 시 먼저 `/component-docs`로 재사용 가능한 컴포넌트를 조회하고, `/write-stories`로 스토리를 작성하며, `npx storybook tools test run`으로 테스트한 뒤 마지막에 `/ui-review`를 안내하라는 4단계 절차를 정의합니다.
- **`storybook tools` CLI**는 컴포넌트 문서 목록과 상세 정보를 출력하는 `docs list` 및 `docs show`, 변경된 스토리 탐색, 테스트 실행, 리뷰 생성을 담당하며 대부분 별도 개발 서버 없이 동작합니다.
- **MCP 서버**인 `@storybook/addon-mcp`는 동일 도구를 개발 서버의 `/mcp` 경로로 제공합니다. 기존 별도 저장소였던 `storybookjs/mcp`가 10.6 버전부터 본 저장소로 통합됐으며 공식 문서는 현재 MCP보다 스킬 방식을 권장합니다.

이 도구들이 참조하는 컴포넌트 메타데이터는 매니페스트라고 부릅니다. 스토리 파일을 정적 분석하고 컴포넌트 소스에서 prop 타입과 JSDoc 주석을 추출해 JSON으로 묶은 데이터로, 에이전트가 개별 소스 파일을 일일이 열지 않고도 보유 컴포넌트 목록과 사용법을 파악할 수 있게 합니다.

*[그림] 예제 앱에 @storybook/addon-mcp를 추가하고 띄운 개발 서버의 /mcp 안내 페이지입니다. 도구 8개가 dev, docs, test 세 묶음으로 정리돼 있습니다.*

## 설치, 테스트, 에이전트 3개 세션 실행 결과

실험 환경은 macOS, Node 22.23.3이며 대상 앱은 React 19와 Vite 8 기반에 공통 컴포넌트 `Button`과 `Input`을 갖춘 order-admin 예제입니다. 모든 설치와 실행은 예제 복사본 내부에서 수행했고 `init`과 개발 서버는 가짜 HOME 및 `STORYBOOK_DISABLE_TELEMETRY=1` 환경변수로 격리했습니다. 하위 세션용 복사본에서는 `node_modules/.bin/storybook` 실행 파일을 동일 환경변수를 주입하는 래퍼로 교체해 텔레메트리를 차단했으며, 텔레메트리 검증 단계에서만 로컬 수신 서버로 향하게 켜서 확인했습니다. 로컬 서버 포트는 배정된 127.0.0.1:5231~5238 대역만 사용했습니다.

### init 명령이 프로젝트에 생성하는 항목

프롬프트 없이 기본값을 선택하는 `--yes` 옵션과 개발 서버 자동 실행을 막는 `--no-dev` 옵션을 붙여 `init`을 실행했습니다.

```
npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry
```

*실행 결과*

```
●  Adding Storybook version 11.0.2 to your project
◇  Framework detected: react-vite
│  Adding devDependencies:
│  - typescript@^6
│  - storybook@^11.0.2
│  - @storybook/react-vite@^11.0.2
│  - @chromatic-com/storybook
│  - @storybook/addon-vitest@^11.0.2
│  - @storybook/addon-a11y@^11.0.2
│  - @storybook/addon-docs@^11.0.2
│  - vitest
│  - @vitest/browser-playwright
│  - @vitest/coverage-v8
│  - playwright
…
│  Installing Playwright browser binaries (press "c" to abort)
…
│  Playwright browser binaries installed successfully
…
│  npx skills@latest add storybookjs/skills#v11.0.2 --yes --agent
│  claude-code universal --copy
…
◇  Installed 7 skills
│  ✓ component-docs (copied)
│    → ./.claude/skills/component-docs
│    → ./.agents/skills/component-docs
│  ✓ storybook-init (copied)
…
│  Added a Storybook section to AGENTS.md that tells agents when to use
│  the skills.
…
◇  To finalize setting up with AI, paste this prompt to your AI agent:
│  Run `npx storybook skills setup` and follow its instructions
│  precisely.
```

실행 시간은 39.5초였으며 설치 전후 변화는 아래와 같습니다.

| 항목 | init 실행 전 | init 실행 후 |
| --- | --- | --- |
| `package-lock.json` 패키지 항목 | 52 | 202개, npm 출력 기준 added 92 packages |
| `node_modules` | 39MB, 최상위 22개 | 150MB, 최상위 81개 |
| devDependencies | 2개 | 총 13개, 신규 추가 11개 중 5개가 `"latest"` |
| node\_modules 제외 생성 및 변경 파일 | 총 49개: `.claude/skills`와 `.agents/skills` 두 폴더에 스킬 7개씩 총 14개, `.storybook/` 2개, `AGENTS.md`, `skills-lock.json`, `vitest.shims.d.ts`, 대부분 이미지인 기본 예제 스토리 `src/stories/` 26개 856KB, 수정된 기존 파일 `package.json`, lock, `vite.config.js`, `.gitignore` 4개 | |
| 폴더 밖 | Playwright 브라우저 캐시 +586MB(chromium-1255 377MB, headless shell 206MB, ffmpeg 2.9MB) 및 Storybook 설정 파일 `$XDG_CONFIG_HOME/storybook/settings.json` | |

설치 결과에서 확인된 주의점은 세 가지입니다. 첫째, `@chromatic-com/storybook`, `vitest`, `@vitest/browser-playwright`, `@vitest/coverage-v8`, `playwright` 다섯 개 패키지가 `package.json`에 고정 버전 대신 `"latest"`로 등록됩니다. 실험 시점에는 vitest 5.1.2와 playwright 1.65.2가 설치됐으나 lock 파일 없이 재설치하면 버전이 달라질 수 있습니다. 둘째, 스킬 파일은 Storybook이 직접 생성하지 않고 `npx skills@latest`로 Vercel의 skills CLI를 내려받아 GitHub `storybookjs/skills` 저장소의 `v11.0.2` 태그를 복제합니다. 스킬 본문은 태그로 고정되지만 설치 CLI 자체는 고정되지 않으며, 소스 코드인 `code/core/src/cli/installSkills.ts`를 확인한 결과 Storybook 텔레메트리를 비활성화했을 때만 skills CLI에 `DISABLE_TELEMETRY=1`을 전달합니다. 셋째, 공식 문서는 `storybook-init` 스킬이 플러그인 전용이라 프로젝트에는 설치되지 않는다고 설명하지만 11.0.2는 7개 스킬을 모두 복사했으며 `next` 브랜치에서는 `--skill` 옵션으로 6개만 선택하도록 수정돼 있었습니다.

`CLAUDE.md`는 새로 생성되지 않았습니다. 문서에 따르면 프로젝트에 이미 `CLAUDE.md`가 존재하고 그 안에서 `AGENTS.md`를 참조하지 않을 때만 동일 섹션을 추가하므로, 사용하는 에이전트가 `AGENTS.md`를 기본 로드하는지 먼저 확인해야 합니다.

### 공통 컴포넌트 4종과 취소 확인 모달 스토리 작성

자동 생성된 예제 스토리 폴더 `src/stories/`를 삭제하고 사내 공통 컴포넌트를 네 개로 늘렸습니다. 기존 `Button`과 `Input`에는 JSDoc 주석을 보강했고, `Select`와 네이티브 `<dialog>`의 `showModal()`을 쓰는 취소 확인 모달 `ConfirmDialog`를 새로 만들어 주문 목록 취소 동작에 연결했습니다. 스토리는 `init`이 생성한 `definePreview` 설정과 `write-stories` 스킬 출력 안내에 맞춰 `preview.meta()`와 `meta.story()`를 쓰는 CSF Factories 형식으로 작성했습니다.

```
// src/components/ConfirmDialog.stories.jsx (일부)
export const Close = meta.story({
  play: async ({ canvas, userEvent, args }) => {
    await userEvent.click(canvas.getByRole('button', { name: '닫기' }))
    await expect(args.onClose).toHaveBeenCalledTimes(1)
    await expect(args.onConfirm).not.toHaveBeenCalled()
  },
})
```

Button 5개, Input 4개, Select 3개, ConfirmDialog 3개, App 3개로 총 다섯 파일에 스토리 18개를 구성했습니다. App 스토리에는 `play` 함수를 넣어 취소 버튼 클릭 시 모달에 주문번호와 금액이 표시되는지, 주문 취소 확정 시 상태가 변경되는지, 닫기 클릭 시 기존 상태가 유지되는지 세 단계를 검증했습니다.

*[그림] 개발 서버에서 확인한 ConfirmDialog의 Confirm 스토리입니다. 하단 Interactions 패널에 play 함수의 세 단계가 모두 PASS로 기록됩니다.*

### 접근성 및 상호작용 통합 테스트 실행

별도 개발 서버를 띄우지 않은 상태에서 스킬이 안내하는 테스트 명령을 그대로 실행했습니다.

```
npx storybook tools test run
```

*실행 결과*

```
## Passing Stories

- components-button--default
…
- app--close-keeps-order

## Accessibility Violations

### app--order-list - empty-table-header

Ensure table headers have discernible text
…
  **Element**: <th></th>
…
## Result

Passed: 18 component tests passed.
Accessibility: 18 stories checked; 15 without violations; 3 with violations reported as warnings, which do not fail the run.
Accessibility violations: fix only what your change caused, and report the rest. For visual ones such as color contrast, ask before changing the design.
```

스토리 18개가 5.2초 만에 통과하면서 기존 예제 앱에 숨어 있던 접근성 결함 한 건을 함께 찾아냈습니다. 주문 표 마지막 취소 버튼 열의 머리글 셀 `<th></th>`이 비어 있다는 minor 등급 `empty-table-header` 경고입니다. 앞서 동일 예제로 여러 디자인 스킬을 시험할 때는 한 번도 지적되지 않았던 항목입니다. 출력 마지막 두 줄에는 자신이 변경한 코드로 발생한 문제만 수정하고 기존 항목은 보고만 할 것, 색상 대비 같은 시각적 변경은 수정 전 사용자에게 먼저 확인할 것을 지시하는 에이전트 전용 안내가 붙습니다.

*[그림] 동일 경고를 Storybook 웹 UI의 Accessibility 패널에서 확인한 화면이며 사이드바 노란 삼각형 아이콘이 경고 보유 스토리를 표시합니다.*

### 의도적 결함 3종 주입 및 검출 확인

실제 결함 포착 범위를 검증하기 위해 세 곳을 일부러 망가뜨렸습니다. 모달 닫기 버튼에 `onConfirm` 핸들러를 연결하고, 위험 버튼 글자색을 `#f08080`으로 흐리게 바꿨으며, `Input` 컴포넌트의 `<label>`에서 `htmlFor` 속성을 제거했습니다.

*실행 결과*

```
## Failing Stories

### components-confirmdialog--close
expected "onClose" to be called 1 times, but got 0 times

### components-input--typing
Found a label with the text of: 고객명, however no form control was found associated to that label. …

### app--close-keeps-order
Expected element to have text content:
  결제완료
Received:
  ORD-10032026-11-08박서준₩47,500취소
…
### components-button--danger - color-contrast
  Element has insufficient color contrast of 2.59 (foreground color: #f08080, background color: #ffffff, font size: 10.5pt (14px), font weight: normal). Expected contrast ratio of 4.5:1
…
Failed: 3 component tests failed.
Accessibility: 15 stories checked; 10 without violations; 5 with violations reported as warnings, which do not fail the run.
```

잘못 연결된 핸들러는 모달 스토리와 페이지 스토리 양쪽에서 즉시 실패로 잡혔으며 페이지 스토리에서는 닫기를 눌렀는데도 주문이 취소된 상태가 그대로 드러났습니다. 끊어진 라벨 연결을 잡아낸 쪽은 접근성 검사가 아니라 `getByLabelText`를 호출하는 상호작용 테스트였습니다. 입력칸에 `placeholder`가 들어 있어 axe-core는 접근 가능한 이름이 존재한다고 판정했기 때문입니다. 명암비 2.59:1 위반은 serious 등급으로 검출됐으나 기본 설정이 경고여서 전체 테스트 종료 코드는 실패하지 않았습니다.

추가로 두 가지 동작을 확인했습니다. 동일 상태에서 `npx vitest run --project=storybook`을 직접 호출하면 상호작용 실패 3건만 출력되고 접근성 경고는 한 줄도 표시되지 않아 출력 내 contrast 언급이 0건이었습니다. 접근성 경고는 `storybook tools test run` 명령이나 웹 UI에서만 노출됩니다. `.storybook/preview.jsx`에 `parameters: { a11y: { test: 'error' } }`를 추가하자 동일한 명암비 위반이 5건의 접근성 검사 실패로 전환되어 종료 코드를 막았습니다. 신규 화면에서 접근성 위반을 강제 차단하려면 이 설정이 필요합니다.

### Vitest 스크린샷 비교를 이용한 로컬 시각 회귀

`init`이 기본 설치하는 `@chromatic-com/storybook`은 클라우드 기반 시각 테스트 애드온으로, 문서상 Chromatic 계정 로그인과 외부 클라우드 업로드가 필요해 실행하지 않았습니다. 대신 동일 스토리를 Vitest 브라우저 모드의 `toMatchScreenshot` API로 비교했습니다. CSF Factories 형식 스토리는 `Story.run()`으로 일반 테스트 파일 안에서 바로 렌더링할 수 있습니다.

```
// src/components/ConfirmDialog.visual.test.jsx (vite.config.js에 'visual' 브라우저 프로젝트를 하나 더 둠)
test('ConfirmDialog CancelOrder 모양', async () => {
  await stories.CancelOrder.run()
  await expect.element(page.getByRole('dialog')).toMatchScreenshot('confirm-dialog')
})
```

최초 실행 시 기준 이미지가 없어 실패하면서 `__screenshots__/` 폴더에 기준 파일이 생성되고 두 번째 실행에서 통과합니다. 이 상태에서 위험 버튼의 좌우 여백만 14px에서 18px로 수정하자 모달 스냅숏은 비율 0.02인 799픽셀 불일치로, 버튼 단독 스냅숏은 55×31px 대비 63×31px 크기 불일치로 즉시 실패했습니다.

*[그림] 왼쪽부터 기준 스냅숏, 버튼 여백 변경 스냅숏, 픽셀 차이 이미지이며 여백이 늘어난 버튼 외곽만 붉게 표시됩니다.*

클라우드 도구처럼 다중 브라우저 비교나 웹 리뷰 화면을 제공하지는 않으며 파일명에 `chromium-darwin`이 붙는 것처럼 운영체제마다 기준 이미지가 달라집니다. 따라서 CI 파이프라인에 붙이려면 CI 실행 환경과 동일한 OS에서 기준 스냅숏을 생성해야 합니다.

### 동적 생성되는 스킬 지침과 MCP 스키마 크기 비교

디스크에 설치된 SKILL.md 일곱 개의 합계 용량은 8,117바이트로 작으며 실제 본문은 `npx storybook skills <id>` 실행 시 동적으로 출력됩니다. 예제 프로젝트에서 측정한 출력 크기는 `component-docs` 1,275바이트, `write-stories` 2,870바이트, `test-stories` 2,161바이트, `ui-review` 4,369바이트, `setup` 19,355바이트였습니다.

*실행 결과*

```
Do this before you edit any file: run `docs list` once and read its output, then run `docs show` with an id from that output for every listed component your change uses, even one you only add such as a button, and for each one you are asked about. Never guess an id. Reuse what exists instead of building a duplicate. Use only the props that `docs show` documents, never one you assume from a name or another library. …
```

`docs list` 명령은 컴포넌트별 JSDoc 첫 줄을 요약으로 출력하며 한국어로 작성한 설명도 깨짐 없이 그대로 표시합니다.

```
npx storybook tools docs list
```

*실행 결과*

```
# Components

- App (app)
- Button (components-button): 사내 공통 버튼. 화면의 모든 버튼은 이 컴포넌트로 그린다.
되돌리기 어려운 동작(취소·삭제)에는 `variant="danger"`, 화면의 주 동작에는 `var...
- ConfirmDialog (components-confirmdialog): 사내 공통 확인 모달. 되돌리기 어려운 동작(주문 취소, 삭제, 반품 요청 등) 전에 띄운다.
…
- Select (components-select): 사내 공통 선택 상자. `Input`과 같은 모양으로 라벨과 `<select>`를 한 묶음으로 그린다.
…
```

`docs show --id components-confirmdialog`는 JSDoc 전문과 props 목록, 상위 스토리 세 개의 소스 코드를 반환했습니다. 다만 대상 예제가 TypeScript나 PropTypes가 없는 순수 JSX 프로젝트라 props 타입이 `open: any`, `tone?: string = 'primary'`처럼 기본값 위주로만 추론됐고 `tone`의 허용 값 목록은 JSDoc 본문 설명으로만 전달됐습니다.

MCP 서버는 `storybook add @storybook/addon-mcp`로 추가한 뒤 개발 서버를 띄우자 `/mcp` 엔드포인트가 바로 활성화됐습니다. 초기 `initialize` 응답의 `instructions` 필드에 `AGENTS.md`와 동일한 4단계 절차가 담겨 있으며 제공 도구는 `docs-list`, `docs-show`, `docs-show-story`, `stories-preview`, `stories-changed`, `stories-find-by-component`, `review-create`, `test-run` 여덟 개입니다. `docs-list` 반환 내용은 CLI 출력과 완전히 같았으나 도구 8개의 설명과 입력 스키마 합계가 19,707바이트에 달해 연결 즉시 초기 컨텍스트를 크게 차지했습니다.

### 신규 화면 구현 과제의 무스킬, 스킬, MCP 3개 세션 비교

공통 컴포넌트 네 개와 스토리가 준비된 프로젝트를 도구 이름이 드러나지 않는 무작위 경로 `work/_arms/<6글자>/order-admin` 세 곳에 복제해 동일한 반품 요청 화면 구현 과제를 부여했습니다.

*실행 결과*

```
주문 조회 화면 아래에 '반품 요청' 화면을 새로 만들어 주세요. 배송완료된 주문 중 하나를 고르고, 반품 사유(단순 변심, 상품 불량, 오배송 중 하나)를 고르고, 메모를 적은 뒤 '반품 요청'을 누르면 확인 창을 띄워 주세요. 확인 창에는 주문번호와 사유를 보여 주고, 확인하면 화면 아래 '반품 요청 목록'에 추가되면 돼요.
```

핵심 평가 기준은 사내 공통 컴포넌트 재사용 여부로 주문 선택에는 `Select`, 사유 입력에는 `Input`, 실행 버튼에는 `Button`, 최종 확인에는 `ConfirmDialog`를 사용해야 합니다.

- **A, 설정 없음**은 Storybook과 기존 스토리는 유지하되 스킬, `AGENTS.md`, MCP를 모두 제거한 프로젝트입니다.
- **B, 스킬**은 스킬 7개와 `AGENTS.md` 섹션이 포함된 `init` 기본 구성 그대로이며 세션 프롬프트에 `AGENTS.md` 본문과 스킬 목록을 제공했습니다.
- **C, MCP**는 스킬 대신 `@storybook/addon-mcp`를 설치하고 127.0.0.1:5231에 개발 서버를 띄운 뒤 서버 지시문과 도구 8개 명세를 프롬프트에 제공했습니다. 도구 호출은 로컬 브리지 스크립트 `node .mcp/call.mjs call <도구> '<JSON>'`가 실제 `/mcp` 엔드포인트로 JSON-RPC 요청을 보내 처리했습니다.

세 세션 모두 동일 모델 하위 세션으로 구성한 재현 환경이며, 특히 C는 네이티브 MCP 클라이언트 대신 셸 브리지로 호출했고 B는 실제 Claude Code에서 `CLAUDE.md`만 읽을 경우 누락될 수 있는 `AGENTS.md`를 기본 로드한 상태로 진행했습니다. 텔레메트리는 세 환경 모두 `core.disableTelemetry: true` 설정과 `STORYBOOK_DISABLE_TELEMETRY=1` 래퍼로 차단하고 동시에 각 1회 실행했습니다.

|  | A 없음 | B 스킬 | C MCP |
| --- | --- | --- | --- |
| 공통 컴포넌트 재사용 | 4/4 (Button, Input, Select, ConfirmDialog) | 4/4 | 4/4 |
| 신규 화면의 원시 HTML 태그 `<button>`, `<input>`, `<select>`, `<dialog>` 사용 | 0 | 0 | 0 |
| 추가 작성 스토리 | 화면 5개 + 페이지 1개 | 화면 5개 + 페이지 1개 | 화면 5개 + 페이지 1개 |
| 컴포넌트 명세 파악 경로 | 소스와 기존 스토리 파일 직접 열람 | `docs list` 및 `docs show` 5회 실행 후 소스 파일 추가 확인 | 소스 파일 먼저 열람 후 `docs-list` 및 `docs-show` 5회 호출 |
| 테스트 실행 방식 | `npx vitest run --project=storybook` | `npx storybook tools test run` | `changed: true` 옵션의 MCP `test-run` 호출 및 Playwright 캡처 확인 |
| 기존 빈 제목 셀 `<th></th>` 접근성 경고 보고 여부 | 미보고, 실행 명령 출력에 미노출 | 보고 후 수정 여부 확인 요청 | 보고 후 작업 범위 밖으로 분류해 유지 |
| 전체 추가 줄 수 및 순수 코드 줄 수, 신규 의존성 | +214 (188), 0 | +214 (191), 0 | +199 (177), 0 |
| 세션 소요 시간 / 도구 호출 | 146.1초 / 14회 | 142.4초 / 23회 | 197.3초 / 17회 |
| 하위 세션 보고 토큰 | 69,986 | 76,119, 기준 대비 1.09배 | 90,451, 기준 대비 1.29배 |
| 초기 프롬프트 크기 | 1,466바이트 | 4,270 | 23,353바이트, 도구 스키마 설명 19,707바이트 포함 |

완성된 세 앱을 빌드해 동일한 headless 브라우저 시나리오로 검증한 결과 동작이 모두 일치했습니다. 배송완료 상태인 ORD-1004와 ORD-1008 두 건만 선택 목록에 노출되고 확인 모달에 주문번호와 사유가 표시되며, 닫기를 누르면 입력 메모가 보존되고 확정하면 반품 목록에 추가되면서 선택 목록에서 제외됩니다. 세 세션 모두 지시문에 없던 동일 주문 중복 신청 방지 처리를 자체 추가하고 응답에 명시한 점도 같았습니다. 사후 실행한 `storybook tools test run`에서도 세 벌 모두 24개 스토리 통과와 기존 `empty-table-header` 경고 1건으로 결과가 동일했습니다.

*[그림] C 세션이 작성한 ReturnRequest 스토리를 개발 서버에서 연 화면입니다. 공통 컴포넌트인 Select, Input, Button을 그대로 조합해 기존 화면 스타일과 일관됩니다.*

이번 소규모 저장소에서는 스킬과 MCP 모두 컴포넌트 재사용률을 추가로 끌어올리지 못했습니다. 무스킬 세션 A 역시 README의 `src/components/` 경로 안내와 기존 스토리 파일을 읽고 네 컴포넌트를 빠짐없이 재사용했으며 CSF Factories 문법과 `play` 테스트까지 동일하게 작성했습니다. 컴포넌트가 한 폴더에 네 개뿐이라 별도 조회 도구가 없어도 탐색 부담이 작았기 때문이며, B와 C 역시 문서 조회 도구 외에 실제 컴포넌트 소스 파일을 모두 열람했습니다.

실질적인 차이는 검증 단계에서 갈렸습니다. A는 일반 `npx vitest`만 실행해 통과 여부만 확인하고 접근성 경고를 놓친 반면, B와 C는 Storybook 전용 테스트 명령을 사용해 기존 접근성 경고를 인지하고 사용자에게 보고했습니다. 각 1회 측정 기준 비용은 B가 토큰 1.09배에 소요 시간은 비슷했고 C가 토큰 1.29배, 시간 1.35배를 소모했습니다. C는 개발 서버 상시 실행이 필요하고 초기 도구 명세만 약 20KB를 차지해 공식 문서가 MCP 대신 스킬을 권장하는 근거와 부합했습니다.

다만 이번 실험 대상은 컴포넌트 탐색 난도가 낮아 재사용 효과를 변별하기 어려웠다는 한계가 있습니다. 공통 컴포넌트가 외부 디자인 시스템 패키지나 별도 저장소에 분리돼 있고 유사한 이름의 컴포넌트가 많거나 기존 스토리가 없는 환경에서는 결과가 달라질 수 있습니다.

### 로컬 UI 리뷰 페이지 생성 동작

B와 C 세션 모두 `AGENTS.md` 4단계 지시에 맞춰 응답 말미에 /ui-review 스킬 안내 문구를 남겼습니다. C 세션 종료 후 동일 개발 서버에 MCP `review-create` 도구를 직접 호출해 생성 결과를 확인했습니다.

*실행 결과*

```
Review applied: 2 collections, 3 stories. End your final response with these three lines, copied unchanged:

## 👀 Review your changes
The review shows the 3 stories most relevant for you to review right now. Because this is AI-curated, results may be inaccurate or incomplete.
👉 [Open the Storybook review page](http://localhost:5231/?path=/review/)
```

*[그림] review-create 호출로 만들어진 로컬 리뷰 페이지이며 그룹 제목과 설명 문구는 호출 주체인 에이전트가 작성한 텍스트입니다.*

리뷰 화면은 로컬 개발 서버 내부 경로인 `?path=/review/`로만 열리며 외부 전송은 없습니다. `addons/mcp` 소스 코드를 점검한 결과 외부 네트워크로 향하는 `fetch`는 원격 Storybook 결합(composition)용 매니페스트 조회 한 곳뿐이었습니다. 작업 결과를 스토리 단위로 모아 빠르게 훑어보기에 편하지만, 포함할 스토리를 에이전트가 직접 추리므로 누락된 상태가 없는지는 별도로 확인해야 합니다.

### 기본 활성화된 텔레메트리 전송 내역

공식 문서 안내대로 Storybook은 기본적으로 익명 사용 통계를 전송합니다. 실제 페이로드를 확인하기 위해 텔레메트리를 켜고 `STORYBOOK_TELEMETRY_URL`을 127.0.0.1:5238 로컬 수신기로 돌린 뒤 에이전트 실행 환경을 재현하는 `CLAUDECODE=1`을 넣어 명령 세 개를 실행했습니다. 외부 네트워크로 나간 요청은 없었습니다.

*실행 결과*

```
boot agent=claude payload={"eventType":"skills-get"}
skills-get agent=claude payload={"skill":"component-docs"}
boot agent=claude payload={"eventType":"tools-command"}
tools-command agent=claude payload={"componentCount":5,"docsCount":0,"resultTokenCount":366,"toolset":"docs","tool":"list",…,"duration":181,"event":"tool:docs_list"}
boot agent=claude payload={"eventType":"tools-command"}
test-run agent=claude payload={"runner":"vitest","watch":true,"coverage":false}
tools-command agent=claude payload={"runA11y":true,…,"passingStoryCount":18,"failingStoryCount":0,"a11yViolationCount":3,…,"event":"tool:test_run"}
```

명령 세 번에 총 7개 이벤트가 기록됐으며 모든 이벤트의 `context.agent` 필드에 `{"name":"claude"}`가 담겼습니다. 내부에서 `std-env` 패키지로 호출 주체인 AI 에이전트 종류를 식별해 기록하는 구조입니다. 메타데이터에는 Storybook, Vitest, Playwright, React 버전과 애드온 목록 및 패키지 매니저가 포함되며 컴포넌트 이름, 파일 경로, 소스 코드는 포함되지 않았습니다. 일반 `npx vitest run`을 직접 실행할 때도 `test-run` 이벤트가 1건 전송됐습니다.

비활성화 경로 중 가장 확실한 방법은 환경변수 설정입니다. 문서에 따르면 `main.js`의 `core.disableTelemetry: true` 옵션만으로는 설정 파일을 읽기 전에 먼저 발생하는 `boot` 이벤트를 막지 못합니다. 실무 환경에서는 셸이나 CI에 `STORYBOOK_DISABLE_TELEMETRY=1`을 등록하고 `main.js` 설정도 함께 넣어 두는 편이 안전합니다. 텔레메트리를 끈 뒤 개발 서버 UI를 12초 동안 열어 두었을 때 localhost 외부로 나가는 브라우저 요청은 0건이었습니다.

### 작업 폴더 외부 생성 파일과 포트 점유 현상

격리용 가짜 HOME 내부에는 `.config/storybook/settings.json`, 개발 서버 실행 중 포트와 프로젝트 경로 및 접속 토큰을 기록하는 `.storybook/instances/<uuid>.json`, Vitest의 `Library/Application Support/vitest/.vitest-secret-token` 세 종류의 파일이 생성됐습니다. 실제 시스템 HOME에서는 Playwright 브라우저 캐시가 586MB 증가했으며 하위 세션 실행 중 `npx storybook` 호출로 인한 실제 `~/.storybook/` 변경은 없었습니다.

실험 중 포트 충돌 현상도 한 건 확인됐습니다. MCP `test-run`을 호출하면 개발 서버가 별도 Vitest 브라우저 테스트 프로세스를 띄운 채 23315 포트를 계속 점유합니다. 이 상태에서 다른 복사본 폴더에서 `storybook tools test run`을 실행하자 예제 앱 `vite.config.js`의 `strictPort: true` 설정과 맞물려 세 벌 모두 Port 23315 is already in use 오류로 실패했고, 개발 서버를 종료하자 즉시 정상 통과했습니다.

## 기존 디자인 스킬들과의 역할 차이

앞서 살펴본 디자인 스킬들은 주로 시각적 스타일을 다룹니다. impeccable은 기존 화면의 생성 흔적을 규칙으로 검출하고 hallmark는 신규 마케팅 페이지를 테마와 린트로 구성하며 ui-ux-pro-max는 질의어로 색상과 글꼴 조합을 추천합니다. 반면 Storybook 스킬은 미감을 평가하지 않고 기존 컴포넌트를 찾아 재사용한 뒤 상태별 스토리를 작성하고 테스트하라는 절차와 실행 도구를 제공합니다. 따라서 디자인 스킬과 경쟁하기보다 뒤단에 결합하는 검증 계층에 가깝습니다. 디자인 스킬로 다듬은 화면에 스토리와 접근성 테스트를 붙여 두면 정적 코드 리뷰만으로 놓치던 렌더링 회귀를 이후 작업에서 자동으로 막을 수 있으며, 이 결합 방식은 아이디어 단계입니다.

컴포넌트 명세 전달 경로로 비교하면 shadcn-skills와 대응됩니다. shadcn 스킬이 외부 공개 레지스트리의 컴포넌트 문서를 CLI로 가져온다면 Storybook `component-docs`는 현재 프로젝트나 원격 결합(composition)된 사내 디자인 시스템의 매니페스트를 읽어 옵니다. 자체 디자인 시스템 전용 CLI와 MCP 및 `doctor` 검사기를 구축한 Astryx와 달리 어떤 React, Vue, Angular 프로젝트에나 범용으로 붙일 수 있는 대신, Astryx `doctor`처럼 원시 HTML 태그 직접 사용을 정적으로 적발하는 강제 검사기는 없고 지침으로만 안내합니다.

## 장단점 정리

### 장점

- `init` 한 번으로 스토리 워크숍, Vitest 브라우저 테스트, 접근성 검사가 통합 구성되어 18개 스토리 테스트가 5.2초 만에 완료됐고 기존 앱의 빈 표 머리글 셀 결함도 바로 잡아냈습니다.
- `play` 상호작용 함수가 잘못 연결된 이벤트 핸들러와 끊어진 라벨 속성을 정확히 포착해 placeholder 때문에 axe 단독 검사에서 빠졌던 결함까지 보완했습니다.
- `storybook tools test run` 출력에 에이전트 전용 행동 수칙이 포함돼 있어 스킬 및 MCP 세션이 기존 접근성 경고를 임의로 뜯어고치지 않고 정확히 보고만 수행했습니다.
- 스킬 파일이 가볍고 설치된 Storybook 버전과 동기화됩니다. CSF Factories 사용 여부나 MSW 설정 등 실제 프로젝트 구성을 읽고 지침을 생성해 정확한 import 구문과 `play` 작성법을 안내합니다.
- 컴포넌트 JSDoc에 적은 한국어 설명이 `docs list`와 `docs show` 출력에 그대로 노출되어 사내 컴포넌트 사용 기준을 에이전트에 전달하기 좋습니다.

### 한계와 주의점

- 스토리가 이미 작성된 소규모 단일 폴더 프로젝트에서는 1회 실험 기준 스킬과 MCP가 컴포넌트 재사용률을 추가로 높이지 못했습니다.
- `init` 설치 부담이 큽니다. `"latest"` 표기 5개를 포함한 의존성 11개 추가로 `node_modules`가 약 네 배 커지고 브라우저 캐시 586MB와 예제 파일 26개가 함께 들어오며 스킬 복제 시에도 고정되지 않은 `npx skills@latest`를 호출합니다.
- 접근성 검사가 기본 경고 수준이라 종료 코드를 실패시키지 않으며 일반 `npx vitest` 실행에서는 경고 문구조차 출력되지 않아 전용 명령을 쓰지 않으면 누락됩니다.
- 순수 JS 프로젝트에서는 props 타입이 `any`로 추론되며, `init`이 `typescript`를 함께 설치한 영향으로 `storybook skills setup`은 JSX 프로젝트를 TypeScript로 오인해 `.storybook/preview.tsx`와 `*.stories.tsx`를 안내했습니다. 반면 `write-stories` 출력은 실제 `preview.jsx`를 정확히 가리켰습니다.
- 문서 설명과 달리 11.0.2 배포판은 플러그인 전용이라던 `storybook-init` 스킬까지 프로젝트에 복사하는 등 출시 초기 버전 불일치가 일부 존재합니다.
- 기본 시각 회귀 경로가 외부 계정과 클라우드 업로드를 요구하는 Chromatic으로 설정돼 있습니다.

> **주의: 텔레메트리 기본 활성화 및 에이전트 식별 정보 전송 주의**
>
> Storybook CLI, 개발 서버, Vitest 플러그인은 기본적으로 `https://storybook.js.org/event-log`에 사용 이벤트를 보냅니다. 에이전트 환경에서 실행하면 `context.agent`에 에이전트 이름이 기록되고 스토리 및 컴포넌트 개수, 테스트 성공과 실패 수, 접근성 위반 건수, 도구 출력 토큰 수 같은 수치가 함께 전송됩니다. 소스 코드나 컴포넌트 이름은 관찰되지 않았습니다. 설정 파일 로드 이전에 나가는 `boot` 이벤트까지 차단하려면 환경변수에 `STORYBOOK_DISABLE_TELEMETRY=1`을 설정해야 하며, 이 변수가 켜져 있어야 `init` 내부에서 호출하는 skills CLI에도 `DISABLE_TELEMETRY=1`이 전달됩니다.

## 활용 시나리오

### 사내 공통 컴포넌트 명세 전달 창구: 직접 확인

공통 컴포넌트 JSDoc에 사용 조건과 금지 사례를 적고 스토리를 붙여 두면 `docs list`와 `docs show`가 설명과 예제 코드를 에이전트에 그대로 전달합니다. 이번 소규모 저장소에서는 차이가 드러나지 않았으나 컴포넌트 수가 많거나 별도 패키지로 분리된 디자인 시스템 환경에서 유용합니다. 문서에 따르면 외부 디자인 시스템 Storybook을 composition으로 연결해 중복 컴포넌트 생성을 막는 구성도 가능하며 해당 기능은 직접 실행하지 않았습니다.

### 에이전트 구현 결과의 마무리 자동 검증: 직접 확인

작업 완료 전 `npx storybook tools test run --changed` 실행을 규칙으로 두면 변경된 스토리만 추려 상호작용과 접근성 검사를 돌리고 에이전트용 후속 지침까지 함께 출력합니다. 신규 화면은 `a11y.test: 'error'`로 엄격히 차단하고 레거시 화면은 `'todo'`로 유예하는 단계적 적용이 가능합니다.

### 현대화 to-be 컴포넌트의 기준 스냅숏 고정: 일부 확인

레거시 화면 전환 작업에서 to-be 컴포넌트의 주요 상태를 스토리로 정의하고 Vitest `toMatchScreenshot`으로 기준 이미지를 저장해 두면 후속 수정 시 픽셀 단위 변화를 바로 감지할 수 있습니다. 이번에는 확인 모달과 버튼 2종만 검증했으며 CI와 동일한 OS에서 기준 파일을 생성해야 합니다.

### PR 전 로컬 UI 변경 스토리 묶음 검토: 직접 확인

에이전트가 화면 작업을 마친 뒤 `/ui-review`를 실행하면 변경된 스토리를 하위 컴포넌트에서 상위 페이지 순서로 한 화면에 모아 보여 주어 PR 등록 전 로컬 검토에 편합니다. 다만 노출 항목을 에이전트가 직접 구성하므로 누락 여부는 함께 살펴야 합니다.

## 결론

Storybook 11은 단순 컴포넌트 카탈로그를 넘어 브라우저 테스트 러너와 에이전트용 명세 전달 계층을 겸합니다. 실제 적용 결과 Vitest와 접근성 검사 및 `play` 함수를 묶은 테스트 구성은 즉시 실무에 쓸 만했고, 에이전트 연동 기능은 컴포넌트 탐색보다 테스트 실행 습관을 일관되게 잡아 주는 데서 효과가 나타났습니다. 사내 공통 컴포넌트를 두고 에이전트에 화면 작업을 맡기는 팀이라면 무거운 MCP 대신 스킬과 `AGENTS.md` 섹션부터 도입하고 텔레메트리 차단 환경변수와 `a11y.test: 'error'` 설정, `"latest"` 의존성 버전 고정을 함께 적용하기를 권합니다.

```
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook@11.0.2 init --features docs test a11y ai --no-dev
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook tools test run
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Node 22.23.3, npm 10.9.9, React 19.3.1 및 Vite 8.3.8 기반 order-admin 예제 |
| 버전 | 2026-12-03 배포 npm latest 기준 storybook 11.0.2, 소스 storybookjs/storybook `next` c2dbf28, 스킬 storybookjs/skills `v11.0.2` 커밋 2c124c5, vitest 5.1.2, playwright 1.65.2, @chromatic-com/storybook 5.6.1 |
| 설치 및 초기 실행 시간 | 브라우저 다운로드 포함 `init` 39.5초, 첫 전체 스토리 테스트 실행 5.2초 |
| 라이선스 및 스타 | 2026-12-04 기준 MIT 라이선스, 스타 91,874개. storybookjs/skills는 별도 라이선스 파일 없음 및 스타 5개, 이전 저장소인 storybookjs/mcp는 MIT 라이선스 및 스타 272개 |
| 클론 위치 | 문서와 일부 코드를 sparse 클론한 `~/Desktop/Dev/OSS/repos/storybook` 162MB 및 `~/Desktop/Dev/OSS/repos/storybook-mcp` 27MB |
| 작업 폴더 외부 잔류 파일 | chromium-1255, chromium\_headless\_shell-1255, ffmpeg-1013이 추가된 `~/Library/Caches/ms-playwright` +586MB와 `~/.npm` 및 `~/.cache/uv` 캐시, 격리용 가짜 HOME `work/storybook/home` 내부의 설정과 인스턴스 및 Vitest 토큰 파일만 남았으며 전역 에이전트 설정 폴더 변경 없음 |
| 하위 세션 | 동일 모델 하위 세션 3개 동시 각 1회 실행, 세션별 실행 명령과 응답 및 diff 기록은 `work/storybook/logs/41~47`에 보관 |

```
# 1. init (가짜 HOME, 텔레메트리 끔, npm·Playwright 캐시만 공유)
env -i PATH=... HOME=work/storybook/home NODE_EXTRA_CA_CERTS=... STORYBOOK_DISABLE_TELEMETRY=1 \
  npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry
# 2. 컴포넌트·스토리 작성 뒤 테스트, 일부러 망가뜨린 뒤 다시
npx storybook tools test run
npx vitest run --project=storybook
# 3. 스킬 출력과 문서 도구
npx storybook skills component-docs | write-stories | test-stories | ui-review | setup
npx storybook tools docs list
# 4. MCP (복사본 C)
npx storybook add @storybook/addon-mcp --yes        # npm_config_ignore_scripts=true
npx storybook dev -p 5231 --host 127.0.0.1 --ci --no-open --disable-telemetry
node mcp-call.mjs init | list | call docs-list '{}' | call docs-show '{"id":"components-confirmdialog"}'
# 5. 하위 세션 3개(A 없음, B 스킬, C MCP) → diffstat.py, return_check.py(vite preview 5235~5237)
# 6. 시각 회귀: vite.config.js에 'visual' 프로젝트, toMatchScreenshot
npx vitest run --project=visual
# 7. 텔레메트리 확인: STORYBOOK_TELEMETRY_URL=http://127.0.0.1:5238/event-log CLAUDECODE=1 로 로컬 수신
# 8. 정리: 개발 서버·preview·수신기 종료, lsof로 5231~5239 확인
```
