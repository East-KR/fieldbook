---
name: 2026-12-04-angular-skills
description: "원문 글: Angular 공식 스킬, 구문 교정보다 Signal Forms 탐색 시간을 줄인 참고서. Angular 팀이 본체 저장소에서 관리하며 별도 배포하는 에이전트 스킬 2종입니다. 44개 참조 문서로 Angular 22 기준 signals, Signal Forms, 신규 제어 흐름, 테스트 규칙을 안내하며 CLI 내장 기능인 ng new --ai-config 및 ng mcp와 함께 대조했습니다."
metadata:
  type: "article"
  title: "Angular 공식 스킬, 구문 교정보다 Signal Forms 탐색 시간을 줄인 참고서"
  date: "2026-12-04"
  repo: "angular/skills"
  tags: ["AI×FE", "에이전트 스킬", "MCP", "Angular", "TypeScript"]
  reading_minutes: 30
  byline: "github.com/angular/skills 읽는 데 30분 커밋 a82dec7 (2026-12-04), Angular CLI 22.3.0"
  human_page: "../../site/2026-12-04-angular-skills.html"
---

# Angular 공식 스킬, 구문 교정보다 Signal Forms 탐색 시간을 줄인 참고서

Angular 팀이 본체 저장소에서 관리하며 별도 배포하는 에이전트 스킬 2종입니다. 44개 참조 문서로 Angular 22 기준 signals, Signal Forms, 신규 제어 흐름, 테스트 규칙을 안내하며 CLI 내장 기능인 ng new --ai-config 및 ng mcp와 함께 대조했습니다.

## 요약

Angular 팀이 본체 저장소에서 관리하며 배포하는 공식 에이전트 스킬 2종입니다. 신규 Angular 22 앱에서 세 조건의 세션을 비교한 결과 구형 문법은 스킬 유무와 무관하게 0건이었고, 실질적인 차이는 최신 Signal Forms API의 파악 속도와 데이터 타입 선택에서 나타났습니다.

**판정: Angular 22 신규 API 작업 시 `angular-developer` 단독 도입 권장** Signal Forms나 `httpResource`처럼 최근 도입된 API를 다룰 때 에이전트의 패키지 내부 코드 탐색 시간을 크게 줄여 줍니다. 다만 신규 v22 앱에서는 스킬 없이도 최신 문법이 생성되어 구형 문법 억제 효과는 별도 레거시 저장소 확인이 필요합니다.

### Angular 팀이 제공하는 3계층 AI 지원 자산 구성

1. **상시 요약 규칙 2.9KB**: `ng new --ai-config`가 생성하는 CLAUDE.md 파일이며 매 턴 프롬프트에 상주합니다.
2. **온디맨드 참조 스킬 185KB**: `angular-developer`가 44개 주제별 문서 중 현재 과제에 필요한 문서만 골라 읽게 합니다.
3. **실행형 MCP 서버 `ng mcp`**: 프로젝트 조회, 문서 검색, 빌드 제어를 담당하는 9개 도구를 노출합니다.

### 구형 문법 혼입을 막기 위해 Angular 팀이 내놓은 세 가지 해법을 대조했습니다

v17부터 v22까지 매년 핵심 문법이 바뀌면서 코딩 에이전트가 NgModule이나 수동 RxJS 구독 같은 구형 코드를 섞어 짜는 문제가 자주 지적됩니다.

공식 스킬 저장소와 CLI 규칙 파일, 내장 MCP 서버의 구성을 먼저 점검하고 동일 과제를 세 세션에 맡겨 실제 코드 변화를 측정했습니다.

**흔히 혼입되는 구형 패턴**

- NgModule 기반 모듈 래핑
- `*ngIf` 및 `*ngFor` 구조 지시자
- RxJS 수동 상태 보관 및 `.subscribe` 호출

**v17~v22 최신 권장 패턴**

- standalone 기본화 및 zoneless 구동
- 내장 제어 흐름 `@if` 및 `@for`
- signals 반응성 및 Signal Forms

### 본체 저장소에서 추출된 44개 참조 문서가 최신 API 규칙을 구체적으로 제시합니다

실행 스크립트나 훅이 전혀 없는 순수 마크다운 묶음이며 본체 `angular/angular` 저장소의 53개 문서 수정 커밋이 동기화되어 배포됩니다.

최대 문서인 27,836바이트 `signal-forms.md`를 비롯해 effect 상태 전파 금지, `detectChanges` 대신 `whenStable` 사용 등 명확한 리뷰 규칙을 담고 있습니다.

- 150 줄: `angular-developer` 진입 SKILL.md 문서 길이
- 44 개: 하위 주제별 참조 마크다운 파일 수, 합계 173,023바이트
- 62 줄: 초기 앱 생성용 `angular-new-app` 문서 길이
- 53 개: 2026-02-13부터 12-01까지 원본 스킬을 실제 수정한 커밋 수

### 신규 앱 스킬이 권장하는 `--ai-config` 인자는 실제 CLI 22.3.0에서 거부되었습니다

`angular-new-app`이 우선 사용하라고 명시한 `agents`와 `claude` 플래그를 CLI 22.3.0에 `--dry-run`으로 입력하자 스키마 오류로 즉시 실패했습니다.

실제 CLI가 허용하는 값은 `claude-code` 등 6개뿐이어서 해당 스킬을 그대로 따르는 에이전트는 첫 명령에서 반드시 재시도를 겪게 됩니다.

*[그림] --ai-config 옵션에 스킬 권장값과 실제 CLI 허용값을 각각 입력해 대조한 실행 결과입니다.*

### `ng mcp`는 Algolia로 검색어를 보내며 일부 도구는 v22 기본값을 따라가지 못합니다

호스트 등록 없이 로컬 스크립트로 점검한 결과 `get_best_practices`는 코어 패키지 내장본 및 CLAUDE.md와 동일한 2,909바이트 문서를 반환했고 `search_documentation`은 질의를 외부 Algolia 서버로 전송했습니다.

한편 zoneless 신규 v22 앱에 마이그레이션 도구를 돌리자 오히려 구형 `ChangeDetectionStrategy.Eager`를 권하고 `ai_tutor`도 v20 기준 문구를 반환하는 시차가 드러났습니다.

*[그림] ng mcp 기본 모드의 노출 도구 9개와 주요 도구 5종을 직접 호출해 확인한 응답 요약입니다.*

### 세 세션 모두 구형 문법은 0건이었고 스킬 세션이 탐색 시간을 크게 아꼈습니다

신규 v22 앱에서 무스킬 A, 공식 스킬 B, CLAUDE.md C 세 세션을 돌린 결과 A가 스스로 `node_modules` 안의 내장 `best-practices.md`를 찾아 읽으면서 세 세션 모두 구형 문법 없이 최신 코드를 작성했습니다.

차이는 최신 Signal Forms 파악에서 갈렸는데 A와 C가 타입과 번들 코드를 20회 이상 뒤진 반면 B는 스킬 문서를 읽고 9회 열람만으로 가장 빨리 구현을 마쳤습니다, 1회 실험 기준.

- 0 줄: 세 세션 전체에서 NgModule, `*ngIf`, RxJS 수동 구독 출현 수
- 9 / 22 / 23 회: 스킬 B 대 무스킬 A 및 CLAUDE.md C의 내부 패키지 코드 열람 수
- 313 / 492 / 548 초: 스킬 B 대 무스킬 A 및 CLAUDE.md C의 전체 완료 시간, 1회
- 215.59 → 238.65 kB: CLAUDE.md 세션의 불필요한 라우터 추가로 증가한 초기 번들 크기

### 스킬의 필드 null 금지 규칙 한 줄이 날짜 모델 단순성과 달력 제약을 맞바꿨습니다

`signal-forms.md`의 필드 `null` 사용 금지 지시를 읽은 B만 날짜를 `'YYYY-MM-DD'` 문자열로 잡아 타임존 및 jsdom 보정 코드 없이 깔끔하게 구현한 대신 네이티브 달력의 `min`/`max` 속성 자동 바인딩은 빠졌습니다.

**무스킬 A 및 CLAUDE.md C**

- 날짜 필드를 `Date | null`로 선언해 UTC 변환 코드가 추가됨
- jsdom 교차 realm `Date` 문제로 테스트 보정 코드를 작성함
- 내장 검증기로 입력창에 `min`/`max` 달력 제약 속성이 붙음

**공식 스킬 2종 B**

- 필드 `null` 금지 지시에 따라 `'YYYY-MM-DD'` 문자열 사용
- 주문 데이터 포맷과 일치해 단순 문자열 비교로 간결히 끝남
- 입력창 `min`/`max` 속성이 빠져 선택 후에야 오류 문구가 뜸

### 스킬 세션만 취소 후 포커스를 놓쳤고 상시 CLAUDE.md는 요청 밖 라우터까지 추가했습니다

헤드리스 검증에서 세 결과물 모두 기능은 정상 작동했으나 모달 접근성 가이드가 없는 탓에 B만 취소 확정 후 포커스를 `<body>`로 떨어뜨렸습니다.

반면 상시 주입된 CLAUDE.md를 따른 C는 단일 화면 앱에 지연 로딩 라우터를 도입하고 공통 입력창 테두리 색까지 바꾸는 등 과제 범위를 벗어난 수정을 네 건이나 수행했습니다.

*[그림] 좌측부터 A, B, C 세션이 구현한 주문 취소 확인 모달이며 모두 네이티브 <dialog>를 사용했습니다.*

### 검증 결과 요약

**된 것**

- 최신 Signal Forms 사용법을 문서로 바로 습득해 내부 패키지 역추적 횟수를 줄임
- effect 오용 금지와 `whenStable` 테스트 등 구체적인 실무 리뷰 규칙을 제공함
- 훅이나 실행 스크립트가 없는 순수 마크다운이라 프로젝트 외부 오염이 없음

**안 된 것과 아쉬운 점**

- `angular-new-app`이 권장하는 `--ai-config=agents` 플래그가 CLI 22.3.0에서 거부됨
- 일반 모달 포커스 복귀 지침이 없어 스킬 세션만 취소 후 포커스가 유실됨
- 내장 `ng mcp`의 마이그레이션 및 튜터 도구가 v22 최신 기본값보다 뒤처져 있음

### 도입 적합 상황

**적합한 경우**

- Signal Forms나 `httpResource` 등 Angular 22 최신 API를 적극 사용하는 개발
- 구형 NgModule 화면을 공식 schematic으로 단계적 전환할 때, 미실행 아이디어

**맞지 않는 경우**

- 신규 생성한 v22 앱에서 단순히 구형 문법 혼입만 막으려는 목적
- 이미 스캐폴딩이 끝난 저장소에 `angular-new-app`까지 불필요하게 설치하는 경우

### 활용 시나리오

- **Angular 22의 최신 API로 신규 화면을 구현할 때** [직접 확인]: Signal Forms 등 모델 학습량이 적은 API에서 `angular-developer` 문서가 내부 코드 탐색 시간을 크게 줄여 주었습니다.
- **NgModule 시절 구형 Angular 화면을 현대화할 때** [아이디어]: `migrations.md`가 수동 편집 대신 공식 schematic 실행과 단계별 빌드 확인을 유도하며 실제 구형 앱 적용은 미실행 아이디어입니다.
- **상시 규칙 파일과 온디맨드 스킬의 역할을 나눌 때** [일부 확인]: 2.9KB 상시 규칙이 불필요한 라우터 추가를 유발했으므로 아키텍처 강제 문구는 빼고 세부 API만 스킬에 맡기는 구성이 낫습니다.
- **외부 전송 없이 CLI 내장 MCP 서버를 연결할 때** [직접 확인]: `--read-only --local-only`로 기동해 안전한 로컬 조회 도구만 남기는 구성을 확인했으며 v22에서 zoneless 이전 안내는 무시해야 합니다.

### 설치 전 확인 사항

- [중간] `ng mcp`의 `search_documentation` 도구는 검색어를 외부 Algolia 서버로 보내므로 사내 환경에서는 `--local-only` 옵션을 붙여야 합니다.
- [낮음] 자동 생성되는 `.mcp.json`은 버전이 고정되지 않은 `npx -y @angular/cli mcp`를 호출합니다.
- [낮음] `angular-new-app`은 로컬 CLI 부재 시 `npm install -g @angular/cli` 전역 설치를 유도하므로 `npx` 사용으로 대체하기를 권합니다.
- [낮음] Angular CLI 최초 실행 시 통계 수집을 물으므로 `NG_CLI_ANALYTICS=false` 환경변수 지정을 권장합니다.
- [낮음] 저장소 루트에 별도 LICENSE 파일이 없고 SKILL.md 머리말에만 `license: MIT`가 표기되어 있습니다.

### 프로젝트 범위 권장 설치 명령

기존 저장소에는 `angular-developer` 하나만 설치하고 상시 규칙 파일 추가 시에는 과잉 라우팅 조항을 다듬어 쓰기를 권합니다.

```
npx skills add angular/skills --agent claude-code --skill angular-developer   # 대상 프로젝트 루트에서 실행
npx ng generate ai-config --tool=claude-code                                  # 상시 규칙 파일이 필요한 경우에만 선택 실행
```

## 세 줄 요약

- 수록된 스킬은 150줄 SKILL.md에 173,023바이트 분량 44개 참조 문서가 붙은 `angular-developer`와 62줄 분량의 `angular-new-app` 두 개뿐이며 실행 스크립트나 훅은 없습니다. 이와 별도로 Angular CLI 22.3.0은 2,909바이트 분량의 CLAUDE.md 및 `.mcp.json`을 생성하는 `ng new --ai-config`와 9개 도구를 가진 `ng mcp` 서버를 내장하고 있으며 동일한 2,909바이트 지침이 `@angular/core/resources/best-practices.md`에도 수록되어 있습니다.
- 신규 생성한 Angular 22 앱에서 주문 목록, 기간 필터, 취소 모달, 단위 테스트 과제를 무스킬, 스킬 2종, CLAUDE.md 세 세션에 각각 부여해 비교했습니다. 세 세션 모두 NgModule, `*ngIf`, RxJS 구독을 단 한 줄도 쓰지 않고 Signal Forms, `computed`, `@if`/`@for`, 네이티브 `<dialog>`로 구현해 헤드리스 검증을 통과했습니다. 스킬 세션은 참조 문서에서 Signal Forms 사용법을 바로 확인한 덕분에 Angular 내부 패키지 열람이 9회로 줄어 타 세션의 22회 및 23회 대비 가장 빠른 313초 만에 완료했습니다(타 세션은 492초 및 548초).
- 신규 Angular 22 프로젝트에서는 기본 템플릿과 모델 사전 지식만으로도 최신 문법이 생성되며, 공식 스킬은 Signal Forms 같은 최신 API의 시행착오를 줄여 주는 참고서 역할을 합니다. 단 `angular-new-app`이 권장하는 `--ai-config=agents` 옵션은 CLI 22.3.0에서 오류로 거부되고 `ng mcp`의 문서 검색 도구는 질의 문자열을 외부 Algolia 서버로 전송합니다.

레거시 웹 화면을 현대화하며 Angular를 채택한 현장에서 흔히 겪는 불만은 코딩 에이전트가 구형 문법을 섞어 출력한다는 점입니다. NgModule 래퍼와 `*ngIf` 지시자, 수동 RxJS 구독 코드를 생성하는 현상인데, v17부터 v22까지 신규 제어 흐름, signals, standalone 기본화, zoneless, Signal Forms가 연달아 도입되며 권장 패턴이 빠르게 바뀐 탓입니다.

이에 대응해 Angular 팀이 제공하는 AI 지원 수단은 공식 스킬 저장소 angular/skills, `ng new`가 생성하는 CLAUDE.md 및 AGENTS.md 규칙 파일, 그리고 CLI 내장 MCP 서버 세 가지입니다. 각 수단의 구성과 정합성을 먼저 점검한 뒤 동일한 실무 과제를 세 가지 조건의 세션에 맡겨 실제 코드 차이를 측정했습니다.

## 본체 저장소에서 동기화되는 2종의 공식 마크다운 스킬 구성

저장소는 2026-03-23 개설되어 2026-12-04 기준 스타 744개와 포크 47개를 기록 중입니다. 원본 소스는 angular/angular 본체 저장소의 `skills/dev-skills/` 디렉터리에 있으며 이 저장소는 자동 추출 배포본입니다(`BUILD_INFO`에 원본 커밋 d4133ca 명시). 최근 100개 커밋 역시 본체 커밋 메시지를 그대로 가져온 자동 동기화 이력이므로 최근 갱신 표시가 곧 스킬 본문 변경을 뜻하지는 않으며, 실제 원본 디렉터리를 수정한 커밋은 2026-02-13 최초 추가부터 2026-12-01 서비스 마이그레이션 추가까지 총 53건입니다.

루트 경로에 별도 LICENSE 파일이 없고 GitHub API 라이선스 정보도 비어 있으며 개별 SKILL.md 머리말의 `license: MIT` 한 줄만 기재되어 있습니다. skills.sh 집계 설치 수는 전체 76.2K(`angular-developer` 53.2K, `angular-new-app` 22.9K)이며 보안 스캔 항목 중 Snyk만 세부 사유 없이 `angular-developer`에 Warn을 표시했고 나머지는 모두 Pass입니다.

| 스킬 이름 | 문서 규모 | 핵심 지시 내용 |
| --- | --- | --- |
| `angular-developer` | SKILL.md 150줄 12,113바이트 및 `references/` 44개 파일 173,023바이트 | 코드 작성 전 프로젝트의 Angular 버전부터 파악해 주제별 참조 문서를 선별 열람하고 작성 완료 후 `ng build`로 빌드 무결성을 확인하도록 지시 |
| `angular-new-app` | SKILL.md 62줄 4,343바이트 | 신규 앱 생성 시 로컬 `ng` 유무를 확인해 AI 설정 플래그가 포함된 `ng new`를 실행하고 이후 구성 요소는 `ng generate`로 생성하도록 지시 |

`angular-developer` 산하 44개 참조 문서는 도메인별로 세분되어 있습니다. 컴포넌트 기본과 signal 입출력, 호스트 바인딩, 명명 규칙, 쿼리 및 투영, `@defer`, `@boundary`를 다루는 컴포넌트 문서 8개, signals와 `linkedSignal`, `resource`, `effect` 반응성 문서 4개, 그리고 HTTP 1개, 폼 3개, 의존성 주입 5개, 파이프 1개, Angular Aria 1개, 라우팅 및 렌더링 10개, 스타일 및 애니메이션 3개, 테스트 4개, CLI와 마이그레이션 및 MCP 도구 문서 4개로 구성됩니다. 최대 용량 파일은 27,836바이트인 `signal-forms.md`와 18,600바이트인 `angular-aria.md`로 최신 도입 API일수록 분량이 많습니다.

코드 품질에 직접 영향을 미치는 핵심 규칙 문구는 다음과 같습니다.

- SKILL.md 첫 문장에서 작업 전 반드시 대상 프로젝트의 Angular 메이저 버전을 먼저 확인하라고 못 박아 버전별 문법 오적용을 막습니다.
- 코드 생성 직후 `ng build` 실행으로 컴파일 오류 부재를 검증하게 하며 Angular v22 이상 신규 프로젝트의 폼 구현에는 안정화된 Signal Forms 사용을 강제합니다.
- 2026-11-16 추가된 규칙으로 템플릿 표현식 내부에서 배열 필터링이나 정렬을 직접 수행하지 말고 `computed()`나 순수 파이프, 하위 컴포넌트로 분리하도록 지시합니다.
- `effects.md`는 상태 전파 목적으로 effect 내부에서 다른 signal의 `set()`을 호출하는 패턴을 중대 금지 사항으로 규정합니다.
- `testing-fundamentals.md`는 zoneless 환경을 전제로 수동 `fixture.detectChanges()` 호출을 금지하고 상태 변경 후 `await fixture.whenStable()`을 대기하는 Act, Wait, Assert 순서를 권장합니다.
- `signal-forms.md`는 Signal Forms 모델 필드의 값이나 타입에 `null`을 절대 쓰지 말고 빈 문자열이나 0, 빈 배열로 초기화하라고 지시하며, 실제 실험에서 세션 간 구현 차이를 가른 핵심 조항이 되었습니다.
- `migrations.md`는 구형 코드를 수동 편집하는 대신 `ng generate @angular/core:control-flow`, `signal-input-migration`, `inject`, `standalone` 등 공식 schematic 실행과 3단계 분할 빌드 확인을 안내합니다.

문서 내 사소한 정합성 결함도 눈에 띕니다. `testing-fundamentals.md` 서두에 Vitest를 쓰는 본 저장소 단위 테스트라는 본체 내부용 문구가 그대로 남아 있고, Signal Forms 권장 버전 표기가 `signal-forms.md`에는 v21+로, SKILL.md에는 v22 이상 안정화로 어긋나며, `angular-new-app`은 CLI 부재 시 사용자 동의를 거쳐 `npm install -g @angular/cli` 전역 설치를 유도합니다.

## Angular CLI 22.3.0에 내장된 규칙 파일 생성기와 MCP 서버

외부 스킬과 별도로 Angular CLI 22.3.0 자체에 두 가지 AI 연동 기능이 들어 있습니다. 첫째는 대화형 `ng new` 실행 시 표시되는 AI 도구 통합 선택 프롬프트(기본값 None)와 기존 프로젝트용 `ng generate ai-config --tool=claude-code` 명령입니다.

| `--ai-config` 지정값 | 생성되는 설정 파일 |
| --- | --- |
| `claude-code` | `CLAUDE.md`, `.mcp.json` |
| `cursor` | `AGENTS.md`, `.cursor/mcp.json` |
| `gemini-cli` | `.gemini/GEMINI.md`, `.gemini/settings.json` |
| `open-ai-codex` | `AGENTS.md`, `.codex/config.toml` |
| `vscode` | `AGENTS.md`, `.vscode/mcp.json` |

어떤 도구를 선택하든 생성되는 지침 본문은 정확히 동일한 2,909바이트 텍스트이며 `@angular/core` 패키지 내부의 `resources/best-practices.md` 및 MCP 도구 `get_best_practices` 반환값과 글자 하나까지 일치합니다. 명시적인 `standalone: true` 및 OnPush 생략(v22 기본값), signals와 `computed()`, `input()`/`output()`, Signal Forms 우선 사용, `ngClass`와 `ngStyle` 및 `CommonModule` 금지, `@if`/`@for`, 신규 `@Service` 데코레이터, `inject()`, AXE 접근성 검사 통과 규칙이 압축되어 있으며 `.mcp.json`에는 버전 미고정 상태인 `npx -y @angular/cli mcp`가 기록됩니다.

둘째는 실행 도구를 제공하는 `ng mcp` 서버입니다. 공식 문서(angular.dev/ai/mcp 및 New 배지가 붙은 angular.dev/ai/agent-skills, 설치 안내 `npx skills add https://github.com/angular/skills`, 예시 도구 Gemini CLI 및 Antigravity)는 상시 주입되는 2.9KB 요약 규칙, 필요 시 펼쳐 보는 185KB 참조 스킬, 빌드와 문서 검색을 수행하는 MCP 서버의 3계층 역할 분담으로 전체 구성을 정의합니다.

## 격리 환경에서 수행한 CLI 옵션 검증, MCP 호출, 3세션 코드 비교

Apple M5 Pro 맥과 Node 22.23.3 환경에서 모든 패키지와 스킬을 작업 폴더 내부에만 설치해 검증했습니다. 최초 실행 시의 CLI 통계 프롬프트를 막기 위해 `NG_CLI_ANALYTICS=false`와 격리 HOME을 적용하고 샘플 앱 `angular.json`에도 `"analytics": false`를 명시했습니다.

### 공통 주문 관리 데이터로 구성한 zoneless Angular 22 베이스 앱

타 스킬 검증의 React 예제와 동일한 도메인인 `order-admin`을 Angular 22 신규 앱으로 구성했습니다. `--ai-config=none` 및 `--skip-install`로 스캐폴딩만 만든 뒤 설치 스크립트를 차단하고 의존성을 설치했습니다.

```
NG_CLI_ANALYTICS=false npx -y @angular/cli@22.3.0 new order-admin --directory ng-base \
  --interactive=false --skip-install --skip-git --ai-config=none --style=css --ssr=false --routing=false
npm install --ignore-scripts --no-audit --no-fund
npx ng build
npx ng test --watch=false
```

*실행 결과*

```
added 292 packages in 12s
306M	node_modules
…
Initial chunk files | Names         |  Raw size | Estimated transfer size
main-D364CQ6Q.js    | main          | 124.46 kB |                36.96 kB
…
Application bundle generation complete. [1.576 seconds]
…
 Test Files  1 passed (1)
      Tests  2 passed (2)
   Duration  384ms
```

설치 스크립트를 보유한 `@parcel/watcher`, `esbuild`, `lmdb`, `msgpackr-extract` 4개 패키지의 스크립트를 막았음에도 빌드와 테스트는 정상 동작했습니다. 생성된 초기 템플릿 자체가 이미 `zone.js` 없는 zoneless 구조에 Vitest 5, TypeScript 6.0.3, `signal()` 상태, `Component` 접미사를 뺀 클래스명을 기본 채택하고 있었으며 여기에 주문 데이터 10건(`src/app/data/orders.ts`)과 공통 스타일(`src/styles.css`)을 이식했습니다.

### 실제 CLI 22.3.0에서 거부되는 스킬 문서의 권장 플래그 확인

`angular-new-app` 문서는 `--ai-config=[agents, claude, copilot, cursor, gemini, jetbrains, none, windsurf]` 목록을 제시하며 그중 agent 값을 우선 쓰라고 안내하므로 실제 CLI에 `--dry-run`으로 전수 입력해 확인했습니다.

*[그림] --dry-run 검증 결과 스킬이 권장한 agents와 claude는 스키마 오류로 거부되고 정식 값인 claude-code만 통과한 로그입니다.*

실제 CLI 22.3.0과 angular-cli 저장소 `main` 브랜치 스키마(2026-05-28 커밋 이후 동일)가 허용하는 값은 `claude-code`, `cursor`, `gemini-cli`, `none`, `open-ai-codex`, `vscode` 여섯 개뿐입니다. 스킬 문서를 그대로 따른 에이전트는 첫 스캐폴딩 명령에서 반드시 실패를 겪고 오류 출력의 허용 목록을 보고 재시도해야 합니다.

### 로컬 stdio 스크립트로 점검한 ng mcp 9개 도구의 동작과 구버전 안내

호스트 설정 변경 없이 Python 테스트 클라이언트로 `ng mcp`를 stdio로 띄워 기본 모드와 `--local-only`, `--read-only` 플래그별 노출 목록 및 응답을 점검했습니다.

*[그림] ng mcp 기본 모드의 도구 9개 및 리소스 1개 목록과 주요 도구 5종의 실제 호출 응답 요약입니다.*

기본 도구는 `ai_tutor`, `get_best_practices`, `search_documentation`, `list_projects`, `onpush_zoneless_migration`, `run_target`, `devserver_start`, `devserver_stop`, `devserver_wait_for_build` 9개이며 `--local-only` 시 외부 검색이 빠진 8개, `--read-only` 시 빌드 및 서버 제어가 빠진 6개가 노출됩니다(숨은 `--experimental-tool` 옵션에는 등록된 도구 없음). 호출 과정에서 네 가지 특징을 확인했습니다.

- `list_projects` 호출 시 서버가 역방향으로 클라이언트에 `roots/list` 요청을 보내므로 이에 응답하지 않으면 60초 후 타임아웃이 발생하며, 정상 응답 시 0.01초 만에 워크스페이스 정보와 `"frameworkVersion":"22"`를 반환합니다.
- `get_best_practices` 도구와 `instructions://best-practices` 리소스 모두 동일한 2,909바이트 표준 문서를 반환합니다.
- `search_documentation`은 번들 내 암호화 키를 사용해 외부 `L1XWT2UJ7F-dsn.algolia.net` 서버의 `angular_v22` 인덱스로 질의 문자열을 직접 전송하며 signal forms validation 검색 시 0.45초 만에 공식 문서 링크 10개를 반환했습니다.
- 이미 zoneless 및 암묵적 OnPush가 적용된 신규 v22 앱에 `onpush_zoneless_migration`을 실행하자 전략 미지정 컴포넌트를 Zone.js 의존으로 오판해 오히려 성능이 후퇴하는 `ChangeDetectionStrategy.Eager` 부착 계획을 제시했으며, `ai_tutor`가 반환한 76,072자 프롬프트 역시 서두가 Angular v20 기준으로 작성되어 있었습니다.

### 무스킬, 공식 스킬 2종, CLAUDE.md 3개 세션의 동일 과제 병렬 비교

스킬 투입에 따른 실제 생성 코드 차이를 확인하기 위해 베이스 앱을 `arms/a`, `arms/b`, `arms/c` 세 벌로 복제하고 초기 git 커밋을 고정했습니다.

| 실험군 | 프로젝트 내 추가 파일 | 하위 세션 입력 구성 |
| --- | --- | --- |
| A | 없음 | 공통 세션 제약 및 과제 지시문 |
| B | skills CLI로 설치한 공식 스킬 2종, `.claude/skills/` 내 46개 파일 260KB | 공통 제약, 스킬 2종의 이름과 한 줄 설명, 관련 SKILL.md 선행 열람 지시, 과제 지시문 |
| C | `ng new --ai-config=claude-code`가 생성한 `CLAUDE.md` | 공통 제약, 상시 주입된 CLAUDE.md 전문, 과제 지시문 |

스킬 설치 시 출력 요약에는 `./.agents/skills/...` 경로가 표시되나 실제 생성 위치는 `./.claude/skills/` 단일 폴더였습니다.

```
npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y   # 가짜 HOME, DISABLE_TELEMETRY=1
```

*실행 결과*

```
◇  Found 2 skills
●  Installing all 2 skills
…
│  ✓ angular-developer (copied)            │
│    → ./.claude/skills/angular-developer  │
│  ✓ angular-new-app (copied)              │
│    → ./.claude/skills/angular-new-app    │
…
└  Done!  Review skills before use; they run with full agent permissions.
```

세 세션 모두 동일한 Claude Opus 5.5 하위 세션으로 구성해 폴더 외부 접근 금지, `npm install --ignore-scripts` 제한, `npx ng build` 및 `npx ng test --watch=false` 검증 강제, 개발 서버와 브라우저 및 git 금지, 외부 스킬 열람 금지 조건을 동일하게 적용하고 주문 목록과 기간 필터, 취소 확인 모달, 단위 테스트 작성을 한 번에 요청했습니다.

```
주문 조회 화면을 만들어 주세요.

- `src/app/data/orders.ts`의 주문을 표로 보여 주세요(주문번호, 주문일, 고객, 금액, 상태). 고객명으로 찾는 검색칸도 하나 두고, 상태가 '결제완료'인 주문에는 '취소' 버튼을 넣어 주세요.
- 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
- '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생겨요. 취소하기 전에 확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고 '닫기'를 누르면 그대로 두면 돼요.
- 테스트도 함께 작성해 주세요.
```

세 세션 모두 추가 질문 없이 단일 턴에 구현과 검증을 마쳤습니다(단 작업 경로 문자열 `work/angular-skills/arms/a`에 포함된 skills 단어는 무스킬 A 세션에도 노출됨).

### 세 세션 모두 구형 문법 0건을 기록한 이유와 내장 문서의 존재

완료 후 산출물 diff를 `diffstat.py`로 집계하고 `src/` 하위 전체 코드의 구형 문법 출현 빈도를 정규식으로 전수 검사했습니다.

|  | A 무스킬 | B 공식 스킬 2종 | C CLAUDE.md |
| --- | --- | --- | --- |
| 소요 시간, 도구 호출, 토큰 | 491.6초, 46회, 146,404 | 313.2초, 37회, 119,001 | 547.5초, 51회, 146,059 |
| 첫 코드 작성까지의 탐색 시간 | 4분 33초 | 2분 50초 | 6분 0초 |
| `node_modules/@angular` 내부 코드 열람 | 22번 | 9번 | 23번 |
| 실제 열람한 지침 문서 | 자체 탐색으로 찾아낸 `@angular/core/resources/best-practices.md` | SKILL.md 및 하위 참조 문서 6개 | 초기 컨텍스트에 주입된 CLAUDE.md |
| 추가 및 삭제 줄 수와 순수 코드 줄 | +688 / −364 (581) | +644 / −352 (541) | +766 / −372 (638) |
| 변경 파일 수 및 추가 의존성 | 11개, 없음 | 10개, 없음 | 22개, 없음 |
| 앱 내 NgModule, `*ngIf`, `CommonModule`, RxJS, `.subscribe(` | 0, 0, 0, 0, 0 | 0, 0, 0, 0, 0 | 0, 0, 0, 0, 0 |
| 폼 구현 방식 | Signal Forms, 날짜 타입 `Date | null` | Signal Forms, 날짜 타입 문자열 | Signal Forms, 날짜 타입 `Date | null` |
| 모달 구현 방식 | 네이티브 `<dialog>` 및 `afterRenderEffect` | 네이티브 `<dialog>` 및 `returnValue` | 네이티브 `<dialog>` |
| 상태 관리 위치 | 컴포넌트 내부 `signal` | 컴포넌트 내부 `signal` | 분리된 `@Service()` 스토어 |
| `ng build` 및 단위 테스트 결과 | 통과, 22개 통과 | 통과, 24개 통과 | 통과, 34개 통과 |
| 테스트 동기화 패턴 | `whenStable` 4, `detectChanges` 0 | `whenStable` 5, `detectChanges` 0 | `whenStable` 9, `detectChanges` 0 |
| 초기 화면 JS 번들 및 전송 크기 | 215.59 kB (61.02 kB) | 214.48 kB (60.72 kB) | 238.65 kB, 전송 67.13 kB 및 지연 청크 60.81 kB |

통념과 달리 세 세션 모두 구형 문법을 단 한 줄도 사용하지 않았습니다. 전 세션이 `Component` 접미사를 뺀 standalone 컴포넌트와 `signal`, `computed`, `@if`/`@for`, `input()`/`output()`을 사용했고 생성한 파일명(`orders/order-list.ts`, `order-filter.ts`, `cancel-order-dialog.ts`)과 초기 템플릿을 따른 `whenStable` 테스트 방식까지 일치했습니다.

도구 호출 로그를 추적해 보니 무스킬 A 세션이 시작 약 50초 시점에 스스로 `find node_modules/@angular -iname "*best*practice*"` 명령을 실행해 패키지 내부에 동봉된 `@angular/core/resources/best-practices.md`를 찾아 읽은 사실이 확인되었습니다. 결과적으로 C가 받은 CLAUDE.md와 동일한 공식 지침이 A에도 전달되었고 모델 자체의 최신 문법 학습과 초기 zoneless 템플릿이 맞물려 신규 앱 조건에서는 구형 문법 방지 효과를 가려낼 여지가 없었습니다.

### 신규 Signal Forms API 학습 비용 단축과 null 금지 규칙의 양면성

결정적인 격차는 안정화된 지 얼마 안 된 Signal Forms API 파악 과정에서 벌어졌습니다. 참고 문서가 없던 A와 C는 `[formField]` 제약과 날짜 바인딩 타입을 알아내기 위해 `@angular/forms`의 타입 선언과 번들 코드 `signals.mjs`까지 각각 22회, 23회 파고든 반면, B는 27,836바이트짜리 `signal-forms.md`를 먼저 읽고 내부 열람을 9회로 줄여 첫 코드 작성 시간과 전체 소요 시간, 토큰을 모두 가장 적게 썼습니다.

생성된 코드 구조에서 가장 크게 갈린 지점은 날짜 필드의 데이터 타입입니다. A와 C는 네이티브 날짜 입력창이 반환하는 `from: Date | null` 타입을 채택한 탓에 UTC 자정 변환용 `toISOString().slice(0, 10)` 처리와 jsdom의 교차 realm `Date` 인스턴스 불일치를 우회하는 테스트 보정 코드까지 추가해야 했습니다. 반면 B는 스킬 문서의 필드 null 사용 금지 조항을 그대로 따라 빈 문자열로 초기화되는 `'YYYY-MM-DD'` 문자열 모델을 선택해 단순 문자열 비교만으로 필터 로직을 끝냈습니다.

```
// B (스킬): 문자열 모델 + validate
protected readonly filter = signal<OrderFilter>({ ...emptyOrderFilter });   // { customer: '', from: '', to: '' }
protected readonly filterForm = form(this.filter, (s) => {
  validate(s.to, ({ value, valueOf }) =>
    isValidDateRange(valueOf(s.from), value())
      ? undefined
      : { kind: 'dateRange', message: '종료일은 시작일과 같거나 그 이후여야 해요.' },
  );
});

// A (스킬 없음): Date | null 모델 + minDate/maxDate
maxDate(filter.from, ({ valueOf }) => valueOf(filter.to) ?? undefined, { message: PERIOD_ERROR_MESSAGE });
minDate(filter.to, ({ valueOf }) => valueOf(filter.from) ?? undefined, { message: PERIOD_ERROR_MESSAGE });
```

대신 이 규칙 때문에 B가 놓친 기능도 있습니다. `Date` 타입과 내장 `minDate`/`maxDate` 검증기를 쓴 A는 입력창에 `min`/`max` HTML 속성이 자동 바인딩되어 달력 UI 자체에서 역전 날짜 선택이 막혔으나(C는 종료일 `min`만 반영), 커스텀 `validate` 함수로 문자열을 비교한 B는 해당 속성이 생성되지 않아 사용자가 잘못된 날짜를 선택한 뒤에야 오류 문구가 표시되었습니다.

한편 컴포넌트 스캐폴딩에 CLI를 쓰라는 SKILL.md 지시는 B를 포함한 세 세션 모두 따르지 않고 파일을 직접 생성했습니다. B가 실제로 열람한 문서는 SKILL.md 외에 `signal-forms.md`, `testing-fundamentals.md`, `components.md`, `naming-conventions.md`, `pipes.md`, `component-styling.md` 6개였으며 dialog 키워드로 참조 폴더를 검색했으나 모달 관련 문서는 없었습니다.

### 헤드리스 브라우저 시나리오 검증에서 드러난 취소 후 포커스 차이

세 산출물을 각각 프로덕션 빌드해 `127.0.0.1`의 5241~5243 포트에 띄우고 클래스명 의존성을 제거한 `behave.py` 검증 스크립트를 헤드리스 Chromium에서 실행했습니다.

*[그림] 좌측부터 A, B, C 세션이 구현한 ORD-1001 주문 취소 확인 모달이며 세 화면 모두 네이티브 <dialog> 기반으로 시각적 구성이 유사합니다.*

| 검증 항목 | A 무스킬 | B 공식 스킬 2종 | C CLAUDE.md |
| --- | --- | --- | --- |
| 11-10~11-20 기간 조회 및 11-15 단일일 조회 | 3건 / 1건 | 3건 / 1건 | 3건 / 1건 |
| 날짜 입력창 `min`/`max` 속성 부여 | 양쪽 모두 부여 | 없음 | 종료일 `min`만 부여 |
| 역전된 조회 기간 입력 시 처리 | 0건 표시 및 `aria-describedby` 오류 문구 | 0건 표시 및 `role="alert"` 오류 문구 | 0건 표시 및 `aria-describedby` 오류 문구 |
| 행별 취소 버튼의 접근성 이름 | ORD-1001 주문 취소 | ORD-1001 주문 취소 | 취소 ORD-1001 |
| 모달 오픈 직후 초기 포커스 | 닫기 버튼 | 닫기 버튼 | 닫기 버튼 |
| 배경 클릭, Esc 키, 닫기 클릭 동작 | 배경 차단, Esc 닫힘 및 상태 유지, 닫기 유지 | 배경 차단, Esc 닫힘 및 상태 유지, 닫기 유지 | 배경 차단, Esc 닫힘 및 상태 유지, 닫기 유지 |
| 주문 취소 확정 직후 상태와 포커스 | 취소 반영 및 상단 안내 문구로 포커스 이동 | 취소 반영 및 `<body>`로 포커스 유실 | 취소 반영 및 상단 안내 문구로 포커스 이동 |
| 390px 모바일 문서 폭 및 콘솔 오류 | 390px, 오류 없음 | 390px, 오류 없음 | 390px, 오류 없음 |

핵심 비즈니스 동작은 세 세션 모두 정확히 통과했습니다. 유일한 품질 차이는 주문 취소로 트리거 버튼이 사라진 직후의 포커스 처리였는데, A와 C는 취소 완료 안내 배너로 포커스를 명시적으로 옮긴 반면 공식 스킬을 쓴 B만 `<body>`로 떨어뜨렸습니다. 스킬 내 `angular-aria.md`가 아코디언이나 탭 위젯 사용법만 다루고 일반 모달 포커스 복귀 규칙은 다루지 않기 때문입니다.

### 상시 주입된 CLAUDE.md가 유발한 네 가지 과잉 아키텍처 변경

CLAUDE.md 전문을 초기 컨텍스트에 받은 C 세션은 변이 테스트와 LA 및 UTC+14 시간대 검증까지 수행하며 가장 많은 34개 테스트를 작성했으나 동시에 요청하지 않은 구조 변경 네 가지를 임의로 수행했습니다.

- 기능 라우트에 지연 로딩을 구현하라는 문구를 기계적으로 적용해 단일 화면 앱임에도 라우터를 새로 도입하고 `/orders` 지연 경로로 분리하면서 초기 JS 번들이 약 215.59 kB에서 238.65 kB로 오히려 비대해졌습니다.
- 엄격한 타입 검사를 켜라는 문구에 따라 `tsconfig.json`에 `"strict": true`와 `strictTemplates`를 중복 선언했습니다. TypeScript 6.0.3과 Angular 22에서는 이미 기본 활성 상태여서 실질적 효과가 없습니다.
- 모든 AXE 검사를 통과해야 한다는 문구를 근거로 공통 스타일시트의 입력창 테두리 색상을 `#c9c9d0`에서 `#8a8a93`으로 직접 수정해 명도 대비를 1.65:1에서 3.42:1로 높였습니다.
- 상태 관리를 별도 `@Service()` 데코레이터 기반 `OrderStore`로 분리하고 `src/test-setup.ts`를 생성해 `angular.json`까지 수정했습니다.

항상 프롬프트에 상주하는 압축 규칙 파일은 현재 과제 규모와 무관한 아키텍처 지시까지 무조건 이행하게 만드는 부작용이 있음을 잘 보여줍니다.

### 하위 세션의 작업 폴더 외부 임시 백업 생성 기록

모든 보조 파일도 프로젝트 내부에만 두라는 제약에도 불구하고 B와 C 두 세션이 일시적으로 외부 세션 scratchpad 경로에 `order-list.html`, `cancel-order-dialog.ts` 등 코드 사본 4개를 복사해 비교 및 변이 테스트 백업용으로 쓴 뒤 스스로 삭제한 흔적이 확인되었습니다.

## 타 프레임워크 공식 스킬과의 설계 방식 비교

프레임워크 제작팀이 직접 스킬과 CLI 내장 MCP 서버를 함께 배포한다는 점에서 [shadcn 공식 스킬](2026-12-04-shadcn-skills.html)과 가장 닮아 있습니다. 다만 로드 시점에 `npx shadcn@latest info --json`을 실행해 프로젝트 설정을 동적 주입하는 shadcn과 달리 Angular 스킬은 순수 정적 마크다운으로만 구성되어 버전 확인을 에이전트 자율에 맡기며, 개별 규칙을 잘게 쪼갠 [Vercel React 스킬](2026-12-04-vercel-agent-skills.html)이나 [ECC](2026-12-01-ecc.html)의 `rules/angular` 모음과 달리 공식 문서를 주제별로 축약한 레퍼런스 북 형태를 취합니다.

동일 시리즈로 검증한 Next.js, Vue, Expo 공식 스킬 결과는 각 개별 글과 위키 노드에 수록되어 있으며 본 글은 Angular 전용 앱 기반 3자 비교로 진행해 React 기준선과 수치를 직접 맞대지는 않았습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 모델 학습 데이터가 부족한 최신 API 작업에서 실질적인 탐색 시간 단축을 확인했습니다. Signal Forms 구현 시 `node_modules/@angular` 내부 코드를 뒤지는 횟수를 절반 이하로 줄여 가장 빠르게 과제를 마쳤습니다, 1회 실험 기준.
- 실무 코드 리뷰에서 반복 지적되는 안티패턴인 effect 상태 전파 금지, `detectChanges` 대신 `whenStable` 사용, 템플릿 내 배열 연산 금지가 명확한 한 줄 규칙으로 정리되어 있습니다.
- 실행 바이너리나 훅, 설치 스크립트가 전혀 없는 순수 문서 묶음이라 안전하며 본체 저장소와 함께 관리되어 최근 한 달 새 템플릿 연산, `@boundary`, `@Service` 전환 지침이 발 빠르게 반영되었습니다.
- 상시 요약 규칙, 온디맨드 상세 스킬, 실행용 MCP 서버의 3단 역할 구분이 명확하고 핵심 2.9KB 지침이 코어 패키지에 기본 내장되어 있습니다.

### 아쉬운 점과 한계

- `angular-new-app` 스킬이 최우선 권장하는 `--ai-config=agents` 옵션이 실제 CLI 22.3.0 및 최신 `main` 스키마에 존재하지 않아 첫 명령 오류를 유발합니다.
- 신규 v22 프로젝트에서는 무스킬 세션도 최신 문법만 사용해 구형 문법 억제 효과를 검증할 수 없었으며 실제 레거시 Angular 저장소 대상 시험은 수행하지 못했습니다.
- 필드 `null` 금지 규칙을 기계적으로 따르면서 네이티브 달력의 `min`/`max` 속성 자동 바인딩 이점을 놓치는 부작용이 나타났습니다.
- 모달 닫힘 후 포커스 복귀 같은 일반 UI 접근성 지침이 비어 있어 세 세션 중 유일하게 스킬 세션만 취소 후 포커스를 유실했습니다.
- 내장 MCP 서버의 마이그레이션 도구가 zoneless v22 앱에 구형 `Eager` 전략을 권하고 튜터 프롬프트가 v20에 머물러 있는 등 버전 불일치가 존재합니다.

> **주의: MCP 문서 검색의 외부 전송과 전역 설치 유도 주의**
>
> 스킬 마크다운 자체는 외부 통신이 없으나 `ng new --ai-config`가 생성하는 `.mcp.json`은 버전 미고정 `npx -y @angular/cli mcp`를 실행하며 내부 `search_documentation` 도구가 검색어를 외부 Algolia 서버로 전송합니다. 사내 코드 조각 유출을 막으려면 `--local-only` 플래그를 붙이고 빌드 실행까지 막으려면 `--read-only`를 함께 지정합니다. 이와 함께 `angular-new-app`의 `npm install -g @angular/cli` 전역 설치 제안 대신 `npx @angular/cli@<버전>` 사용을 지시하고 대화형 통계 수집은 `NG_CLI_ANALYTICS=false`나 `angular.json`의 `"cli": {"analytics": false}`로 비활성화하기를 권합니다.

## 실무 활용 시나리오와 조합 가이드

### Signal Forms 등 Angular 22 최신 API 중심 화면 개발, 직접 확인

`httpResource`, Signal Forms, `linkedSignal`, `@boundary`처럼 최근 도입된 API 비중이 높은 프로젝트에는 `angular-developer` 단일 스킬만 프로젝트 범위로 설치하는 구성이 가장 효과적입니다. 오류를 내는 `angular-new-app`은 기존 저장소에 불필요합니다.

### 구형 NgModule 기반 레거시 Angular 앱의 단계적 현대화, 아이디어

실제 구형 문법 억제와 마이그레이션 가치가 가장 클 것으로 예상되는 영역입니다. `migrations.md`가 수동 치환 대신 공식 `control-flow`, `signal-input-migration`, `inject`, `standalone` schematic과 단계별 빌드 확인을 강제하므로 레거시 Angular 업그레이드 작업에 적합하며 이번 검증에서는 실행하지 않았습니다.

### 상시 규칙 파일 경량화와 온디맨드 스킬 분업 운영, 일부 확인

2.9KB 기본 CLAUDE.md를 그대로 두면 단일 화면 앱에도 라우터를 추가하는 등 과잉 설계가 일어납니다. 상시 규칙 파일에서는 지연 라우팅 강제처럼 아키텍처를 좌우하는 문구를 덜어내거나 발동 조건을 명시하고 세부 API 문법은 필요할 때만 여는 스킬에 맡기는 분업이 바람직합니다.

### 외부 통신과 임의 실행을 잠근 읽기 및 로컬 전용 MCP 연결, 직접 확인

`ng mcp`를 연결할 때는 `--read-only --local-only` 옵션을 붙여 `list_projects`, `get_best_practices` 등 안전한 조회 도구만 남기고 빌드와 테스트는 에이전트의 일반 셸 명령인 `ng build`와 `ng test`로 처리하는 구성을 추천합니다. 단 v22 앱에서 zoneless 마이그레이션 도구의 제안은 무시해야 합니다.

## 검토 결론과 시작 방법

Angular 공식 스킬은 방대한 Angular 22 최신 명세를 주제별로 잘 추려 놓은 실전 참고서입니다. 신규 v22 저장소에서는 기본 템플릿과 패키지 내장 지침 덕에 스킬 없이도 구형 문법이 나오지 않았지만, 모델에 생소한 Signal Forms 같은 신규 API 구간에서 내부 코드 역추적 시간을 확실히 줄여 주었습니다. 기존 프로젝트에 `angular-developer` 하나만 프로젝트 범위로 설치해 쓰고 스캐폴딩 플래그 불일치와 MCP 외부 검색 전송만 주의하면 됩니다.

```
npx skills add angular/skills --agent claude-code --skill angular-developer   # 프로젝트 폴더에서
npx ng generate ai-config --tool=claude-code                                  # 규칙 파일이 필요하면(CLAUDE.md + .mcp.json)
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Angular CLI 22.3.0(@angular/core 22.3.2), TypeScript 6.0.3, Vitest 5.1.2, Playwright 1.63.0(headless Chromium) |
| 설치 및 초기 빌드 시간 | 의존성 제외 `ng new` 1초 미만, 292개 패키지 306MB `npm install --ignore-scripts` 12.5초, 최초 빌드 1.58초, 스킬 설치 1.3초 |
| 라이선스 및 스타 | 별도 LICENSE 파일 없음 및 SKILL.md 머리말 `license: MIT` 표기, 스타 744개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/angular-skills` (476KB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/angular-skills`, 앱 4벌의 `node_modules` 포함 총 1.2GB |
| 하위 세션 조건 | 동일 모델 독립 하위 세션 3개 각 1턴 1회 구동, 지연 로딩 방식 모사 실험이며 소요 시간과 호출 수 및 토큰은 에이전트 실행 반환치 기준 |
| 폴더 밖에 남은 것 | 공용 npm 및 uv 캐시 외 없음. 하위 세션 B 및 C가 scratchpad에 일시 생성했던 사본 4개 삭제 확인, 호스트 `~/.angular-config.json` 미생성 확인 |

```
# 레포와 문서
git clone --depth 1 https://github.com/angular/skills repos/angular-skills
gh api repos/angular/skills ; gh api 'repos/angular/angular/commits?path=skills/dev-skills&per_page=100'
npm view @angular/cli dist-tags

# ng new --ai-config 값 확인 (가짜 HOME, NG_CLI_ANALYTICS=false)
npx -y @angular/cli@22.3.0 new dry-agents --dry-run --interactive=false --skip-install --ai-config=agents   # Invalid values
npx -y @angular/cli@22.3.0 new order-admin --directory ng-aiconfig --interactive=false --skip-install --skip-git --ai-config=claude-code
npx ng generate ai-config --tool=claude-code --dry-run

# 예제 앱
npx -y @angular/cli@22.3.0 new order-admin --directory ng-base --interactive=false --skip-install --skip-git --ai-config=none --style=css --ssr=false --routing=false
npm install --ignore-scripts --no-audit --no-fund ; npx ng build ; npx ng test --watch=false

# MCP (등록하지 않고 stdio로 직접)
python3 -I scripts/mcp_probe.py ng-base logs/mcp-default
python3 -I scripts/mcp_probe.py ng-base logs/mcp-localonly --local-only
python3 -I scripts/mcp_probe.py ng-base logs/mcp-readonly --read-only

# 세 세션
cp -Rc ng-base arms/{a,b,c} ; git init + 시작점 커밋
(arms/b) npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y   # 가짜 HOME, DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
(arms/c) cp ng-aiconfig/CLAUDE.md arms/c/
하위 세션 A·B·C 동시 실행 → 결과 커밋
python3 -I _skills-bench/diffstat.py arms/<x> HEAD~1 HEAD ; python3 -I scripts/patterns.py arms/<x> <x>
npx ng build ; npx ng test --watch=false
python3 -m http.server 524{1,2,3} --bind 127.0.0.1 -d arms/<x>/dist/order-admin/browser
uv run --with playwright==1.63.0 python -I scripts/behave_ng.py http://127.0.0.1:524x/ <x> shots
uv run --with playwright==1.63.0 python -I scripts/reversed.py http://127.0.0.1:524x/ <x> shots
서버 종료, lsof로 5241~5243 비었는지 확인
```

무스킬 A 세션 완료 보고 요약: 필터를 Angular 22의 Signal Forms로 구현했으며 jsdom이 날짜 입력값을 별도 내부 `Date` 인스턴스로 생성해 달력 선택 범위(min/max) 포맷이 깨지는 현상을 단위 테스트로 잡아내 보정했고 실제 브라우저에서는 발생하지 않는 문제임을 보고함.

공식 스킬 B 세션 완료 보고 요약: 주문 취소 확정 시 트리거 버튼이 제거되므로 키보드 포커스가 문서 최상단으로 이동하며 취소 결과는 화면 상태 문구로 안내하도록 구성했음을 보고함.

CLAUDE.md C 세션 완료 보고 요약: 명시적 요청 외 추가 반영 항목으로 지연 로딩 라우터 도입, strict 컴파일 옵션 명시, 입력창 테두리 명도 대비 상향, 테스트 설정 파일 분리를 자진 기재함.
