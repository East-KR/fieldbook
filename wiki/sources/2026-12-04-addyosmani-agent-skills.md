---
name: 2026-12-04-addyosmani-agent-skills
description: "원문 글: Addy Osmani의 agent-skills, 시니어 개발 절차를 강제하는 26개 스킬 검증. 명세 작성부터 최종 출시까지 개발 단계별 시니어 엔지니어의 점검 절차를 SKILL.md로 정리한 에이전트 스킬 모음입니다."
metadata:
  type: "article"
  title: "Addy Osmani의 agent-skills, 시니어 개발 절차를 강제하는 26개 스킬 검증"
  date: "2026-12-04"
  repo: "addyosmani/agent-skills"
  tags: ["AI×FE", "에이전트 스킬", "접근성", "플랜 리뷰"]
  reading_minutes: 25
  byline: "github.com/addyosmani/agent-skills 읽는 데 25분 v0.6.19, 소스 57d90c8"
  human_page: "../../site/2026-12-04-addyosmani-agent-skills.html"
---

# Addy Osmani의 agent-skills, 시니어 개발 절차를 강제하는 26개 스킬 검증

명세 작성부터 최종 출시까지 개발 단계별 시니어 엔지니어의 점검 절차를 SKILL.md로 정리한 에이전트 스킬 모음입니다.

## 요약

명세 작성부터 출시까지 단계별 시니어 엔지니어의 점검 절차를 SKILL.md로 정리한 26개 에이전트 스킬 모음입니다. 동일 주문 화면 과제로 무스킬 기준선과 대조한 결과 핵심 뼈대는 같았으나 포커스 복귀와 오류 알림 등 접근성 마감과 작업 순서에서 뚜렷한 차이를 보였습니다.

**판정: 핵심 UI 및 명세 스킬 2종 선별 도입 권장** 생성된 화면의 접근성 마감이나 사전 명세 및 테스트 작성 습관을 잡는 데 효과적이어서 frontend-ui-engineering과 spec-driven-development 두 개부터 프로젝트 범위로 도입할 만합니다. 단 토큰이 1.7~2.5배, 시간이 3배 이상 더 소모됩니다, 하위 세션 대행 1회 실험 기준.

### 스킬 선택부터 명세 승인 게이트 및 최종 체크리스트 검증 흐름

1. **요약 목록 기반 선택**: 에이전트가 26개 스킬의 이름과 한 줄 설명을 보고 과제 성격에 맞는 스킬을 고릅니다.
2. **절차 및 핑계 차단표 적용**: 선택한 SKILL.md의 단계별 절차와 생략 합리화 반박표, 중단 신호를 따라 작업합니다.
3. **`/spec` 지정 시 승인 대기**: 코드를 건드리지 않고 SPEC.md와 확인 질문을 먼저 작성한 뒤 턴을 멈추고 승인을 기다립니다.
4. **Verification 마감 점검**: 문서 말미의 체크리스트로 접근성과 예외 상태 누락 여부를 최종 대조합니다.

### 동작만 하는 프로토타입과 실무 배포 화면 사이의 마감 공백을 메우는 스킬 모음입니다

에이전트가 빠르게 만든 화면에서는 역전된 날짜 입력 시 무응답이나 모달 종료 후 포커스 증발 같은 세부 결함이 자주 발생합니다.

Chrome 팀의 Addy Osmani가 단계별 시니어 체크리스트를 26개 SKILL.md로 정리한 이 저장소가 실제 프런트엔드 과제에서 어떤 차이를 내는지 검증했습니다.

- 26 개: `skills/` 디렉터리에 수록된 전체 SKILL.md 문서 수
- 364 KB: 26개 스킬 문서 합산 크기, 단일 최대 파일 22.2KB
- 122,444 개: 2026-12-04 기준 GitHub 누적 스타 수

### 모든 스킬이 생략 핑계 반박표와 마감 검증 체크리스트를 공통 골격으로 갖췄습니다

개별 SKILL.md마다 에이전트가 단계를 건너뛸 때 대는 단골 합리화와 반박을 묶은 Common Rationalizations 표가 들어 있어 임의 생략을 억제합니다.

메타 라우터 스킬 외에 슬래시 명령 10개, 리뷰 페르소나 5종, 공통 체크리스트 7종이 MIT 라이선스로 함께 제공됩니다.

1. **개요 및 적용 경계**: 스킬의 목적과 사용해야 할 상황 및 쓰지 말아야 할 상황을 구분합니다.
2. **단계별 수행 절차**: 시니어 엔지니어가 따르는 작업 순서를 구체적으로 지시합니다.
3. **Common Rationalizations**: 단계를 생략하려는 전형적인 핑계와 반박 논리를 표로 제시합니다.
4. **Red Flags 및 Verification**: 이탈 징후 경고와 최종 완료 전 필수 점검 체크리스트로 마무리합니다.

### 설치 스크립트와 텔레메트리는 없으나 내장 라우팅 평가는 영문 전용입니다

호스트 보호를 위해 React 19.3.1 및 Vite 8.3.8 주문 관리 샘플 내부에만 skills CLI로 26개 스킬을 설치했으며 루트 설치 훅이나 외부 통계 전송 코드는 없었습니다.

저장소 자체 TF-IDF 라우팅 검사기는 0.05초 만에 통과했으나 한글 문자를 모두 제거하는 토크나이저 구조라 한국어 요청 문장에서는 단어가 0개로 처리되었습니다.

- 2.5 초: skills CLI 프로젝트 범위 26개 스킬 설치 소요 시간, 1회
- 55개 / 708 KB: `.claude/skills/` 하위에 생성된 총 파일 수와 용량
- 0.05 초: 내장 영문 라우팅 검사 `run-evals.js` 실행 시간, 1회

### 스킬 목록만 주자 스스로 UI 스킬을 골라 읽고 접근성 속성과 예외 안내를 보강했습니다

Claude Opus 5.5 하위 세션에 26개 요약 목록과 기간 필터 과제를 전달하자 스스로 frontend-ui-engineering을 정독한 뒤 역전 날짜 오류 알림(`role="alert"`, `aria-describedby`)과 빈 상태 안내를 구현했습니다.

단 테스트 러너 설치 금지 조항과 TDD 지침이 충돌하자 단위 테스트를 생략했고 요청하지 않은 기간 초기화 버튼까지 덧붙였습니다.

*[그림] 역전 기간 입력 시 무스킬 기준선, 스킬 목록 세션, /spec 세션의 오류 안내 차이를 비교한 캡처입니다.*

### 헤드리스 21개 시나리오 대조에서 무스킬 기준선이 놓친 취소 후 포커스 유실을 해결했습니다

자동 검증 스크립트로 비교한 21개 동작 중 주문 취소 직후 포커스 위치에서 결정적 차이가 확인되었습니다. 기준선은 포커스가 `<body>`로 풀린 반면 스킬 세션은 취소된 행으로 포커스를 옮겨 연속 키보드 탐색을 유지했습니다.

한편 모달 내부 Tab 순환이 갇힌다는 에이전트 답변은 실제 브라우저 확인 없이 작성된 부정확한 보고였습니다.

*[그림] 키보드로 주문을 취소한 직후 좌측 기준선은 포커스를 잃고 우측 스킬 세션은 해당 행에 유지하는 화면입니다.*

### `/spec` 지정 세션은 코드 작성 전 명세서에서 멈추고 승인 후 내장 러너로 TDD를 완수했습니다

`/spec-driven-development`로 지시하자 코드는 한 줄도 건드리지 않고 레거시 화면의 조회 버튼과 초기 기간 정책을 묻는 질문 5개와 완료 조건 11개가 담긴 SPEC.md만 작성한 채 멈췄습니다.

답변 승인 후에는 미요청 기능을 유예 목록으로 빼고 별도 설치 없는 `node --test`로 13개 단위 테스트를 먼저 작성해 통과시켰습니다.

1. **SPEC.md 작성 후 즉시 정지**: 130줄 명세서에 질문 5개와 완료 조건 11개를 적고 사용자 승인을 대기합니다.
2. **요구사항 확정 및 승인**: 레거시 동작 질문에 답하고 계획 및 구현 진행을 승인했습니다.
3. **작업 계획 문서화**: `tasks/plan.md`와 `tasks/todo.md`로 구현 단계를 세분화합니다.
4. **무설치 `node --test` 선작성**: 외부 패키지 추가 없이 13개 실패 테스트를 먼저 작성해 검증합니다.
5. **합의 범위 내 절제 구현**: 미합의 부가 기능 없이 명세에 적힌 오류 문구까지만 정확히 구현합니다.

### 접근성 감사는 정적 axe가 놓친 결함 4건을 잡았으며 비용 대비 선별 도입이 합리적입니다

기준선 코드에 accessibility-engineering 감사를 실행하자 `axe-core` 자동 검사에서 위반 0건으로 통과한 포커스 유실과 동적 알림 누락 등 흐름 결함 4건을 정확히 짚어냈습니다.

전체 26개 적용 시 토큰과 시간이 크게 늘어나므로 실무에서는 효과가 입증된 핵심 스킬 두세 개만 골라 프로젝트 단위로 운영하는 편이 경제적입니다.

- 4 건: 정적 axe 위반 0건 화면에서 감사 세션이 찾아낸 동적 흐름 결함, 1회
- 56,550 → 97,748 토큰: 무스킬 기준선 대비 스킬 목록 세션의 누적 토큰 변화, 1회
- 109.7 → 348.0 초: 무스킬 기준선 대비 스킬 목록 세션의 누적 시간 변화, 1회

### 검증 결과

**된 것**

- 신규 화면 과제에 frontend-ui-engineering을 혼동 없이 정확히 선택함
- 무스킬 기준선이 놓쳤던 주문 취소 직후 키보드 포커스 유실 결함을 예방함
- `/spec` 호출 시 코드 수정 없이 SPEC.md와 핵심 질문 5개만 남기고 정확히 멈춤
- 승인 후 별도 설치 없는 내장 `node:test`로 13개 단위 테스트를 먼저 작성함

**안 된 것과 아쉬운 점**

- 스킬 목록 세션에서 코드량이 급증하고 미요청 초기화 버튼 등이 임의 추가됨
- 테스트 러너 설치 금지 조항과 TDD 지침이 충돌해 첫 세션에서 테스트를 생략함
- 실제 브라우저 검증 없이 모달 내부 Tab 순환이 갇힌다고 부정확하게 보고함
- 저장소 내장 라우팅 평가 스크립트가 한글을 제거해 한국어 질의 점수가 0점으로 나옴

### 코드 절제형 Ponytail과의 동일 모달 과제 비교

**Ponytail, 최소주의 단일 규칙**

- 불필요한 코드를 덜 작성하도록 억제하는 규칙 1장
- 모달 과제 추가 코드 33줄로 무스킬 기준선보다 감소함

**agent-skills, 완결성 중심 절차서**

- 예외 상태와 접근성 누락을 막는 단계별 절차 26장
- 동일 모달 과제 추가 코드 86줄로 마감 처리만큼 증가함

### 적합한 상황

**적합한 경우**

- 에이전트가 작성한 프런트엔드 UI의 키보드 접근성과 예외 처리를 높일 때
- 레거시 화면 이관 착수 전 암묵적 동작을 질문 목록과 명세로 확정할 때
- PR 병합 전 정적 axe 도구가 놓치는 동적 흐름 결함을 감사할 때

**맞지 않는 경우**

- 단순 수정 작업에서 토큰 비용과 응답 대기 시간을 최소화해야 할 때
- 부가 처리 없이 최소 줄 수의 간결한 코드 유지를 최우선으로 둘 때

### 활용 시나리오

- **신규 화면 구현 과제에 frontend-ui-engineering 하나만 넣을 때** [직접 확인]: 오류 및 빈 상태 안내, aria 속성 연결, 포커스 복귀 처리가 기본 반영되며 미요청 부가 기능 추가 여부만 리뷰에서 확인하면 됩니다.
- **레거시 화면 이관 착수 시 `/spec`으로 숨은 요구사항을 발굴할 때** [직접 확인]: 구형 화면의 조회 버튼과 기본 기간 정책을 먼저 질문해 완료 조건 11개로 남겼으며 복잡도가 높은 화면부터 적용하기 적합합니다.
- **PR 병합 전 접근성 감사와 헤드리스 동작 검증을 결합할 때** [직접 확인]: 정적 axe 검사가 놓치는 동적 포커스 결함을 감사로 도출해 Playwright로 확인했으며 무거운 셸 스크립트 대신 로컬 엔진 주입을 권합니다.
- **최소주의 Ponytail 규칙과 마감 점검 체크리스트를 짝지을 때** [아이디어]: 구현 복잡도는 Ponytail로 억제하고 마지막에만 Verification 목록으로 접근성을 챙기는 구상이며 동시 적용은 미실행했습니다.

### 설치 전 확인 사항

- [중간] `audit-a11y.sh` 내 `npx --yes` 호출은 하위 의존성으로 chromedriver와 Chrome 바이너리를 무확인 수신합니다, 메타데이터 확인.
- [중간] 문서에 권장된 `chrome-devtools-mcp@latest` 설정은 버전이 고정되지 않고 외부 통계 및 CrUX 전송이 켜져 있습니다.
- [낮음] 선택형 훅 `simplify-ignore`는 활성화 시 원본 소스 파일을 직접 치환했다가 되돌리므로 사용 전 커밋이 필수입니다.

### 시작 명령

초기 도입 시 26개 일괄 설치 대신 효과가 뚜렷한 핵심 스킬 2개만 프로젝트 범위로 추가하기를 권합니다.

```
# 텔레메트리를 끄고 핵심 스킬 2종만 프로젝트 범위로 설치
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code \
    --skill frontend-ui-engineering --skill spec-driven-development -y
# 슬래시 명령 10개 및 리뷰 페르소나 포함 전체 플러그인 설치 예시 (미실행)
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## 세 줄 요약

- Chrome 팀의 Addy Osmani가 공개한 26개 스킬 모음입니다. 명세, 계획, 구현, 테스트, 리뷰, 출시 단계마다 따를 절차와 에이전트가 단계를 생략할 때 흔히 대는 핑계 및 반박 표를 SKILL.md에 담았으며 설치 스크립트나 텔레메트리가 없고 훅도 기본 비활성 상태입니다.
- 동일한 React 주문 관리 화면에 기간 필터와 취소 확인 모달 과제를 다시 부여해 기준선과 대조했습니다. 스킬 목록만 제공한 세션은 스스로 frontend-ui-engineering을 선택해 오류 안내, 빈 결과 문구, 건수 변화 알림, 취소 후 포커스 복귀까지 구현해 기준선이 놓쳤던 포커스 유실 문제를 해결한 대신 코드량이 3~5배 늘고 미요청 기능까지 추가되었습니다. 반면 /spec으로 지시한 세션은 5개 확인 질문을 담은 SPEC.md만 작성한 뒤 정확히 멈췄고 승인 후 13개 단위 테스트와 명세 범위 내 기능만 깔끔하게 구현했습니다.
- 에이전트가 생성한 UI의 접근성과 마감 완성도를 높이거나 소규모 작업에도 명세와 테스트를 남기는 규율을 정착시키려는 프런트엔드 팀에 적합합니다. 단 기준선 대비 토큰은 1.7~2.5배, 소요 시간은 3배 이상 증가합니다.

코딩 에이전트에 화면 구현을 맡기면 당장 동작하는 코드는 빠르게 나오지만 실무 투입 수준과는 거리가 있는 경우가 많습니다. 종료일을 시작일보다 앞서 입력해도 안내 없이 0건만 표시되거나 모달을 닫은 직후 키보드 포커스가 문서 최상단으로 유실되는 식의 결함들이 리뷰 단계나 실사용 중에 뒤늦게 드러납니다.

agent-skills는 이러한 마감 공백을 표준 절차로 메우려는 스킬 묶음입니다. 에이전트가 최단 경로만 택하며 명세 작성, 테스트, 보안 검토를 건너뛰는 성향을 시니어 엔지니어의 단계별 체크리스트로 제어하겠다는 접근이며 2026-12-04 기준 GitHub 스타 122,444개를 기록했습니다. 저자가 Chrome 팀 소속인 만큼 UI 설계, 접근성, 웹 성능, DevTools 검증 스킬의 실효성을 중점적으로 확인했습니다.

앞서 [Ponytail 분석 글](2026-12-01-ponytail.html)에서 사용한 주문 조회 샘플과 동일 과제를 그대로 가져와 무스킬 기준선 결과와 정량 비교했습니다. 핵심 기능 동작은 동일했으나 요청 범위 바깥의 접근성 마감 처리와 작업 진행 순서에서 뚜렷한 차이가 나타났습니다.

## 핑계 차단표와 검증 목록을 공통 골격으로 갖춘 26개 스킬 구조

저장소 핵심은 `skills/` 디렉터리 아래의 SKILL.md 파일 26개입니다. 전체 합산 용량은 364KB이며 최소 파일인 accessibility-engineering이 7.8KB, 최대 파일인 constraint-driven-development가 22.2KB입니다. 모든 스킬은 개요, 적용 시점, 단계별 절차에 이어 **Common Rationalizations**와 **Red Flags**, 최종 **Verification** 체크리스트가 붙는 동일한 골격을 따릅니다. 특히 Common Rationalizations는 에이전트가 절차를 생략할 때 내세우는 전형적인 합리화 문구와 반박 논리를 짝지어 놓은 표이며, 상위 라우터 역할인 `using-agent-skills`가 신규 기능은 spec-driven-development, UI 작업은 frontend-ui-engineering 식으로 진입 경로를 안내합니다.

이번 검증에서 중점적으로 다룬 주요 스킬의 핵심 지시 내용은 아래와 같습니다.

| 스킬 이름 | 핵심 강제 절차 |
| --- | --- |
| `spec-driven-development` | 코드 작성 전에 목표, 실행 명령, 구조, 스타일, 테스트, 3단 경계(Always / Ask first / Never) 여섯 항목의 명세를 먼저 작성합니다. 문서 저장 직후 즉시 턴을 종료하고 사용자 승인을 받은 다음 턴에 계획을 시작하도록 강제합니다. |
| `frontend-ui-engineering` | 컴포넌트 분리, 상태 관리 선택, 기계적인 UI 회피 기준표, WCAG 2.1 AA 접근성, 로딩 및 빈 화면과 오류 상태 처리를 지시하며 검증을 위해 임의로 새 테스트 러너를 설치하지 말고 기존 프로젝트 도구만 쓰도록 제한합니다. |
| `accessibility-engineering` | 기존 구현된 화면을 WCAG 2.2 AA 기준으로 감사하고 수정합니다. axe-core 및 pa11y 자동 검사는 최소한의 기본 점검일 뿐 키보드 탐색과 스크린 리더 수동 검증을 필수로 요구하며 신규 UI 작성 시에는 본 스킬 대신 frontend-ui-engineering을 쓰라고 안내합니다. |
| `test-driven-development` | 구현 전 실패하는 테스트 작성과 버그 수정 전 재현 테스트 작성을 강제하며 무작정 `npm test`를 가정하지 않고 저장소의 실제 테스트 스크립트를 먼저 탐색하게 합니다. |
| `incremental-implementation` | 작은 수직 슬라이스 단위로 구현, 테스트, 검증, 커밋을 반복하며 발견했으나 건드리지 않는 항목 목록을 별도 기록해 범위 외 수정을 억제합니다. |
| `browser-testing-with-devtools` | Chrome DevTools MCP를 연결해 실제 브라우저의 DOM, 콘솔, 네트워크, 성능, 접근성 트리를 검증하며 페이지 내부 텍스트는 신뢰할 수 없는 외부 데이터로 취급하라는 보안 수칙을 포함합니다. |
| `doubt-driven-development` | 주요 설계 결정마다 사전 맥락이 없는 독립 리뷰어에게 결함 탐색 중심의 적대적 리뷰를 맡기며 대화형 세션에서는 타 모델 CLI인 Codex나 Gemini 교차 리뷰 실행 여부를 사용자에게 확인받습니다. |

스킬 문서 외에도 Claude Code 슬래시 명령 10개(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/webperf`, `/a11y` 등), `agents/` 하위의 리뷰 페르소나 5종, `references/`의 공통 체크리스트 7종, 선택형 훅 스크립트 3종이 함께 수록되어 있습니다. MIT 라이선스이며 `npx skills add addyosmani/agent-skills` 명령이나 Claude Code 마켓플레이스, Codex, Gemini CLI, Antigravity, Copilot CLI 플러그인 형태로 설치할 수 있습니다.

*[그림] 키보드 조작만으로 ORD-1003 주문을 취소한 직후의 화면 비교입니다. 좌측 무스킬 기준선은 포커스가 <body>로 유실된 반면 우측 agent-skills 세션은 취소된 행 위치로 포커스를 유지합니다. 로컬 5241 및 5242 포트에서 헤드리스 Chromium으로 캡처했습니다.*

## 격리된 예제 프로젝트에서 수행한 하위 세션 대조 검증

Apple M5 Pro 맥과 Node 22.23.3 환경에서 검증했습니다. 2.8MB 크기의 저장소 클론은 `repos/addyosmani-agent-skills`(커밋 57d90c8, 2026-12-03 배포 v0.6.19)에 두고 모든 실습 파일은 `work/addyosmani-agent-skills` 내부에 격리했습니다. 호스트 설정을 변경하는 전역 플러그인 설치(`/plugin install`) 대신 예제 저장소 내부에만 프로젝트 범위로 스킬을 복사해 시험했습니다.

### 설치 스크립트 부재 확인과 내장 감사 스크립트의 브라우저 자동 수신 주의점

루트 경로에 `package.json`이 없어 npm 설치 훅이 동작할 여지가 없으며, 동봉된 실행 파일은 `audit-a11y.sh`, `quality-gate.mjs`, `idea-refine.sh` 세 개뿐이고 외부 텔레메트리 송신 코드도 없습니다.

`hooks/` 폴더의 스크립트 3종 역시 플러그인 매니페스트인 `.claude-plugin/plugin.json`에 기본 연결되어 있지 않습니다. 세션 시작 시 메타 스킬을 주입하는 `session-start.sh` 상단에는 자체 스킬 선택기를 가진 에이전트에서 이중 라우팅을 피하기 위해 플러그인에 연결하지 않았다는 주석이 명시되어 있으며 나머지 두 훅도 사용자가 직접 `.claude/settings.json`에 등록해야 작동합니다.

- `sdd-cache`: WebFetch 응답을 `.claude/sdd-cache/`에 캐싱한 뒤 재참조 시 원본 공개 https 서버에 `If-None-Match` 조건부 `HEAD` 요청을 보내 304 응답일 때만 로컬 캐시를 반환합니다.
- `simplify-ignore`: `/code-simplify` 실행 중 지정된 보호 코드 블록을 모델로부터 숨기기 위해 `Read` 도구 실행 직전 실제 **원본 소스 파일을 직접 치환**했다가 `Edit` 및 `Stop` 시점에 `.claude/.simplify-ignore-cache/` 백업본으로 복원합니다.

실행 전 주의할 지점은 접근성 감사 스크립트인 `audit-a11y.sh`입니다. 스크립트와 문서는 `npx --yes @axe-core/cli@4.13.0` 및 `npx --yes pa11y@9.1.1`을 버전 고정 호출로 안내하지만 하위 의존성을 추적해 보면 대용량 브라우저 바이너리 수신이 일어납니다.

```
npm view @axe-core/cli@4.13.0 dependencies
npm view chromedriver scripts.install
npm view pa11y@9.1.1 dependencies
```

*실행 결과*

```
## @axe-core/cli@4.13.0
dependencies = {
  …
  chromedriver: 'latest',
  'selenium-webdriver': '~4.44.0',
  …
}
## pa11y@9.1.1
  …
  puppeteer: '^24.37.5',
## chromedriver (latest) scripts
node install.js
## puppeteer (pa11y dep) scripts
node install.mjs
```

상위 CLI 버전을 고정하더라도 내부적으로 `chromedriver: 'latest'` 의존성을 끌어오며 chromedriver와 puppeteer 설치 과정에서 사용자 확인 없이(`--yes`) 드라이버와 Chrome 본체를 내려받습니다. 이에 따라 해당 셸 스크립트는 실행하지 않고 설치 스크립트가 없는 순수 `axe-core` 엔진 4.13.0 패키지만 작업 폴더에 받아 기존 헤드리스 Playwright 페이지에 주입해 검증했습니다.

이 밖에 doubt-driven-development 스킬의 외부 `codex exec --sandbox read-only` 및 `gemini --approval-mode plan` 호출은 사전 사용자 동의를 필수로 못 박고 있으며, 저장소 기여자용 행동 평가 스위트인 Tier 3는 `claude -p --permission-mode acceptEdits`에 Bash 및 WebFetch를 개방해 실행하는 구조여서 구동 대상에서 제외했습니다.

### skills CLI를 이용한 프로젝트 범위 설치와 파일 구성

React 19.3.1 및 Vite 8.3.8 기반에 사내 공통 `Button`과 `Input` 컴포넌트를 사용하는 10건 규모의 주문 관리 예제 `order-admin`을 복사한 뒤, 격리 HOME과 텔레메트리 비활성 환경변수를 걸고 skills CLI로 26개 스킬 전부를 프로젝트 내부에 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; cd $W/app-b
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Installed 26 skills ────────────────────────────────────╮
│                                                          │
│  ✓ accessibility-engineering (copied)                    │
│    → ./.claude/skills/accessibility-engineering          │
…
│  ✓ using-agent-skills (copied)                           │
│    → ./.claude/skills/using-agent-skills                 │
├──────────────────────────────────────────────────────────╯
└  Done!  Review skills before use; they run with full agent permissions.
```

설치는 2.5초 만에 완료되었고 `.claude/skills/` 하위에 55개 파일, 708KB가 복사되었으며 커밋 해시를 기록한 8,465바이트의 `skills-lock.json`이 생성되었습니다(공통 참조 문서는 각 스킬 하위 `references/shared/`에 개별 복제됨). 단 skills CLI 경로는 순수 스킬 폴더만 복사하므로 `/spec` 같은 슬래시 명령 별칭이나 리뷰 페르소나, 훅까지 쓰려면 플러그인 방식을 택해야 합니다.

### 내장 TF-IDF 라우팅 평가 스크립트의 영문 전용 한계

저장소 고유 장치인 `scripts/run-evals.js`는 스킬별 대표 질의 예문과 스킬 설명문 간의 단어 유사도를 TF-IDF 코사인 점수로 계산해 1위 매칭 여부를 검사하는 무의존성 CI 스크립트입니다.

```
node repos/addyosmani-agent-skills/scripts/run-evals.js --min-rank1 95
```

*실행 결과*

```
Running skill evals across 26 skills, 26 case files

170 checks passed — 0 error(s), 0 warning(s)
trigger rank-1 rate: 100% (112/112 positive prompts rank their skill first)
PASSED
```

기존 내장 예문 세트는 0.05초 만에 전수 통과했으나 이번 한국어 검증 과제 문장을 동일한 채점 함수에 투입하자 한계가 드러났습니다.

*실행 결과*

```
prompt: 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. …
  tokens: []
  top4: accessibility-engineering 0.000 | api-and-interface-design 0.000 | …
prompt: Show a confirmation modal before cancelling an order, with order number and amount, Cancel order and Close buttons
  tokens: ["show","confirm","modal","cancel","order","order","number","amount","cancel","order","clos","button"]
  top4: planning-and-task-breakdown 0.101 | constraint-driven-development 0.035 | incremental-implementation 0.032 | …
```

내부 토크나이저가 영문 알파벳 a-z와 숫자만 남기고 한글을 모두 제거해 토큰 수가 0개가 되었으며, 과제를 영문으로 번역해 넣어도 모달 구현 과제가 frontend-ui-engineering 대신 planning-and-task-breakdown으로 분류되었습니다. 실제 에이전트 런타임에서는 LLM이 직접 설명문을 읽고 의미를 판단하므로 이 스크립트는 스킬 간 영문 설명 중복을 막는 CI 보조 검사로만 이해하면 됩니다.

### 동일 모델 하위 세션으로 재현한 스킬 선택 및 구현 비교 실험

실험은 실제 Claude Code 바이너리 대신 동일 모델인 Claude Opus 5.5 기반의 독립 하위 세션에 공통 작업 제약과 26개 스킬의 `- 이름: 설명` 목록을 주입해 지연 로딩 구조를 재현했습니다. 프로젝트 외부 접근 금지, `npx vite build`까지만 허용, 개발 서버와 브라우저 및 git 명령 금지 규칙을 동일하게 걸고 관련 스킬이 있으면 먼저 `.claude/skills/<이름>/SKILL.md`를 열람하라고 지시했습니다.

무스킬 기준선은 앞선 Ponytail 검증에서 동일 모델과 동일 규칙으로 얻은 산출물을 그대로 재사용했고, 하위 세션이 실제로 어떤 스킬 문서를 열었는지는 사전 초기화해 둔 파일 접근 시각(atime) 변화로 정확히 추적했습니다.

초기 구동 중 샘플 템플릿의 `node_modules` 내 vite 및 rolldown의 `dist/` 폴더 누락으로 인해 첫 스킬 목록 세션의 과제 1에서 `npx vite build`가 실패하는 변수가 있었습니다. 해당 세션은 임의 패키지 재설치를 범위 외 작업으로 판단해 건너뛰고 자체 JSX 변환 및 메모리 렌더링으로 검증을 우회했으므로 과제 1의 소요 시간과 도구 호출 수에는 이 우회 비용이 포함되어 있습니다(과제 2 착수 전 및 나머지 세션에서는 `npm ci --ignore-scripts`로 정상 복구 후 진행).

### 스킬 목록 세션의 자율적인 frontend-ui-engineering 선택과 접근성 보강

주문일 기간 필터 추가를 요청한 과제 1만 전달하자 세션은 09:06:30에 test-driven-development를 먼저 훑어본 뒤 09:07:23에 frontend-ui-engineering 본문을 정독했으며 메타 스킬이나 spec-driven-development는 열지 않았습니다. 이어지는 취소 모달 과제 2에서는 추가 스킬 열람 없이 기존 지침을 이어 적용했습니다.

*실행 결과*

```
두 작업 모두 frontend-ui-engineering 하나만 끝까지 읽고 따랐습니다. 이 프로젝트에 테스트 도구가 없어 새로 설치하지 않았고, 모달은 이 스킬의 "WAI-ARIA 모달 패턴을 따르라"는 지침에 맞췄습니다. …
test-driven-development는 앞부분 80줄 정도와 테스트 도구 관련 부분만 훑었고, 실제로 적용하지는 않았습니다. 실패하는 테스트를 먼저 쓰지 않고 코드를 먼저 썼습니다. …
그래도 Node에 내장된 node:test는 설치 없이 쓸 수 있으니, 필터 함수를 별도 파일로 빼서 테스트를 먼저 쓸 수는 있었습니다. 따라서 TDD 스킬 기준으로는 지키지 못한 것이 맞습니다.
```

신규 화면 작성 시 사용하지 말라고 명시된 accessibility-engineering을 건너뛴 판단은 정확했습니다. 반면 신규 테스트 러너 설치를 금지한 frontend-ui-engineering 지침과 실패 테스트 선작성을 요구한 TDD 지침이 충돌하자 이 세션은 테스트 러너 설치 회피 쪽을 택해 단위 테스트 작성을 생략했습니다.

핵심 구현 골격은 무스킬 기준선과 동일했습니다. 사내 `Input`에 `type="date"`와 상호 `min` 및 `max` 제약을 걸고 모달은 네이티브 `<dialog>`의 `showModal()`과 초기 닫기 버튼 포커스로 처리했으며 추가 외부 패키지는 0개였습니다. 차이는 그 위에 덧입힌 세부 마감에서 나타났습니다.

```
+  function confirmCancel() {
+    const { id } = cancelTarget
+    // 취소되면 모달을 연 '취소' 버튼이 사라진다. 화면을 먼저 갱신해 모달을 닫고,
+    // 포커스를 그 주문 행으로 옮겨 키보드 사용자가 위치를 잃지 않게 한다.
+    flushSync(() => {
+      cancelOrder(id)
+      setCancelTarget(null)
+    })
+    tableRef.current.querySelector(`tr[data-order-id="${id}"]`)?.focus()
+  }
…
+      <p className="count" aria-live="polite">{visible.length}건</p>
```

과제 1에서는 역전된 날짜 입력 시 오류 문구를 노출하면서 `role="alert"`, `aria-invalid`, `aria-describedby` 속성을 연결했고 0건 빈 상태 안내문, `aria-live` 실시간 건수 알림, 기간 초기화 버튼까지 추가했습니다(세션 스스로도 빈 상태와 건수 알림은 미요청 보강임을 명시). 과제 2에서는 모달을 `CancelOrderDialog.jsx`로 분리하고 주문 취소로 트리거 버튼이 DOM에서 사라질 때 해당 행 자체로 키보드 포커스를 옮기는 처리를 넣었습니다.

*[그림] 키보드로 시작일 11-20, 종료일 11-10의 역전 기간을 입력한 화면 비교입니다. 좌측 기준선은 설명 없이 0건만 표시하는 반면 중앙 스킬 목록 세션은 오류 문구와 빈 상태 안내 및 초기화 버튼을 모두 띄우고 우측 /spec 세션은 명세에 합의된 오류 문구만 간결하게 표시합니다(mm/dd/yyyy 표기는 헤드리스 Chromium 기본 로케일).*

### 21개 항목 헤드리스 시나리오 대조에서 확인한 포커스 복귀 차이와 미검증 답변

기준선과 스킬 세션 산출물 양쪽에 21개 동작을 자동 점검하는 `behave.py` 스크립트를 동일하게 실행했습니다.

```
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
```

*실행 결과*

```
skills | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
skills | 뒤집힌 기간 11-20~11-10 (fill) | 0건
skills | dialog tag/aria | DIALOG,,_r_3_,true
skills | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
skills | Tab 4번 포커스 경로 | ['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']
skills | 배경 클릭 | 막힘 (TimeoutError)
skills | Esc 뒤 ORD-1001 상태 | 결제완료
skills | 닫힌 뒤 포커스 | <button type="button" class="btn btn-danger">취소</button>
skills | 주문 취소 뒤 ORD-1001 상태 | 취소
skills | 주문 취소 뒤 포커스 | <tr data-order-id="ORD-1001" tabindex="-1"><td>ORD-1001</td><td>2026-11-03</td><
skills | 콘솔 경고·오류 | 없음
…
plain | 주문 취소 뒤 포커스 | <body> …
```

21개 검증 항목 중 20개가 기준선과 일치했고 유일하게 갈린 1개 항목이 주문 취소 직후의 키보드 포커스 위치였습니다. 기준선은 포커스가 `<body>`로 풀려 다음 Tab 입력 시 화면 최상단 검색창으로 튀는 반면, 스킬 세션은 취소된 행에 포커스를 붙잡아 두어 다음 Tab 입력 시 바로 아래 행의 취소 버튼으로 자연스럽게 이어졌습니다.

그러나 에이전트의 완료 보고 문구에는 여전히 사실과 다른 단정이 섞여 있었습니다. 모달 내부에서 Tab 키가 순환하며 갇힌다고 보고했으나 실제 헤드리스 검증에서는 기준선과 동일하게 마지막 버튼 다음 Tab에서 브라우저 주소창 등 외부 UI로 나갔다가 돌아왔습니다(네이티브 `showModal()`은 배경을 비활성화할 뿐 브라우저 크롬 영역까지 포커스를 가두지 않음). 스킬 지침만으로 에이전트의 미실행 추측성 보고 습관까지 완전히 교정되지는 않았습니다.

### /spec 명시 호출 시 확인한 작업 중단 규율과 무설치 TDD 실행

두 번째 세션에는 사용자가 `/spec-driven-development` 명령으로 과제 1을 요청했다는 조건을 부여했습니다. 세션은 09:08:42에 해당 SKILL.md를 읽자마자 소스 코드는 전혀 건드리지 않고 130줄 분량의 `SPEC.md` 파일만 작성한 채 지침대로 즉시 턴을 멈추고 승인을 기다렸습니다.

*실행 결과*

```
코드는 아직 건드리지 않았고, 먼저 명세를 `SPEC.md`에 정리했습니다. 승인해 주시면 계획을 세우고 구현을 시작하겠습니다.
…
**정해 주셔야 할 것**
1. **달력 모양:** 브라우저 기본 달력은 Chrome, Safari, Firefox마다 생김새와 날짜 표시 형식이 다릅니다. …
2. **시작일이 종료일보다 늦을 때:** 0건과 안내 문구를 보여 줄까요, 두 날짜를 자동으로 맞바꿀까요?
3. **반영 시점:** 예전 화면에 [조회] 버튼이 있었고 그 방식을 따라야 한다면 즉시 반영 대신 그렇게 바꾸겠습니다.
4. **처음 열 때 기간:** 비워 두고 전체를 보여 줄까요? 예전 화면에 "최근 1개월" 같은 기본 기간이 있었다면 알려 주세요.
5. **테스트 실행:** `package.json`에 `"test": "node --test"` 한 줄을 넣어도 될까요? 패키지는 추가하지 않습니다.

빠른 기간 버튼(오늘, 최근 7일), 기간 초기화 버튼, 새로고침 뒤 조건 유지 같은 것은 이번 범위에서 빼고 명세의 "나중에 할 것" 목록에 적어 두었습니다.
```

작성된 명세서의 확인 질문 5개 중 3번과 4번이 특히 예리했습니다. 샘플 README에 적힌 레거시 주문관리 화면 이관 중이라는 짧은 배경 설명을 포착해 구형 화면의 별도 조회 버튼 유지 여부와 초기 기본 조회 기간 유무를 되물었는데, 실제 레거시 이관에서 가장 흔히 누락되는 암묵적 요구사항입니다. 아울러 샘플 데이터에 맞춘 11개 완료 조건(예: 2026-11-05부터 2026-11-15 조회 시 ORD-1002, 1003, 1004, 1005 4건 노출)을 구체적으로 명시하고 미요청 기능인 초기화 버튼과 `aria-live` 알림은 범위 외 유예 항목으로 명확히 분리했습니다.

다섯 가지 질문에 답변을 주고 계획 수립 및 구현 진행을 일괄 승인하자 세션은 09:12:13부터 09:12:22 사이에 planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering 네 문서를 연달아 읽고 `tasks/plan.md`와 `tasks/todo.md`를 작성한 뒤 구현에 착수했습니다.

```
+export function filterOrders(orders, { keyword = '', from = '', to = '' } = {}) {
+  const name = keyword.trim()
+  return orders.filter(
+    (o) => o.customer.includes(name) && (!from || o.date >= from) && (!to || o.date <= to),
+  )
+}
```

```
npm test
```

*실행 결과*

```
# tests 13
# suites 3
# pass 13
# fail 0
```

이 세션에서는 앞선 세션이 포기했던 TDD까지 정확히 수행되었습니다. 필터 순수 함수를 `src/lib/orderFilters.js`로 분리하고 외부 패키지 설치가 필요 없는 Node 내장 `node --test` 러너로 13개 단위 테스트를 먼저 작성해 실패를 확인한 뒤 본문을 구현했으며 헤드리스 동작 검증 7개 항목과 역전 기간 오류 표시도 명세대로 통과했습니다.

단 한 가지 세션 제약 위반으로 최종 점검 명령에 읽기 전용인 `git status`를 실수로 1회 포함해 실행했다는 사실을 에이전트가 완료 보고에서 자진 고지했습니다.

### 세 가지 세션의 코드량, 소요 시간, 토큰 소모 정량 비교

추가 줄 수는 `git diff` 기준이며 주석과 공백을 제외한 순수 코드 줄 수를 함께 병기했고 시간과 토큰은 하위 세션 실측치입니다.

|  | 무스킬 기준선 | 스킬 목록 제공 | /spec 지정, 과제 1 단독 |
| --- | --- | --- | --- |
| 과제 1 추가 줄 수 및 순수 코드 줄 | 11 (10) | 52 (47) | 앱 32줄 중 코드 28줄, 테스트 75줄 중 코드 61줄, 문서 249줄, 설정 3줄로 합계 359줄 |
| 과제 2 추가 줄 수 및 순수 코드 줄 | 52 (47) | 86 (73) | - |
| 세션 누적 소요 시간 | 과제 1 28.6초, 전체 완료 109.7초 | 과제 1 131.9초\*, 전체 완료 348.0초 | 명세 작성 턴 138.8초, 전체 완료 380.9초 |
| 세션 누적 도구 호출 수 | 과제 1 4회, 전체 완료 8회 | 과제 1 14회\*, 전체 완료 28회 | 6회 및 37회로 합계 43회 |
| 세션 누적 토큰 사용량 | 56,550 | 97,748 | 121,551 |
| 추가된 외부 의존성 | 0 | 0 | 0 |
| 프로덕션 빌드 JS 및 gzip 크기 | 223.27 kB (69.96 kB) | 224.20 kB (70.39 kB) | 222.68 kB (69.84 kB) |
| 열람한 스킬 문서 | - | test-driven-development 훑음, frontend-ui-engineering 정독 | spec-driven-development, planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering |
| 작성된 단위 테스트 | 없음 | 없음 | 내장 node:test 13개 |

\* 첫 세션 과제 1 수치는 손상된 `node_modules` 우회 검증 시간이 포함된 값이며 과제 2에서는 복구 후에도 이전 우회 판단을 재사용했습니다. 하위 세션 재개 특성상 누적치로 기록되었으며 단일 턴만 분리하면 스킬 목록 세션의 과제 2는 약 216초, /spec 세션의 구현 턴은 약 242초가 소요되었습니다.

정량 지표를 보면 스킬 목록 세션은 기준선 대비 코드량이 과제 1에서 4~5배, 과제 2에서 1.6배 증가했고 토큰은 1.7배, 누적 시간은 3.2배 소모되었습니다. 늘어난 코드 대부분은 접근성 속성과 예외 상태 UI이며, /spec 세션은 앱 본문 코드를 기준선 3배 이내로 절제하고 미요청 기능을 배제한 대신 249줄의 설계 문서와 75줄의 테스트 코드를 남겼습니다.

### 정적 axe 검사가 놓친 동적 결함 4건을 잡아낸 접근성 감사 세션

세 번째 하위 세션에는 무스킬 기준선 코드를 주고 코드 수정 없이 `/accessibility-engineering` 감사 보고서만 작성하도록 지시했습니다. 세션은 SKILL.md와 참조 체크리스트, `audit-a11y.sh`를 읽은 뒤 브라우저 실행 제한으로 자동 도구 대신 정적 코드 분석과 명도 대비 수 계산으로 점검했음을 먼저 밝혔습니다.

*실행 결과*

```
코드는 고치지 않고 점검만 했습니다. 손볼 곳은 네 가지입니다. …
**1. [심각] 주문 취소를 확정하면 포커스가 사라집니다** (App.jsx 51-53, 61-64, 76-80)
- … `dialog.close()`가 포커스를 원래 눌렀던 버튼으로 돌려보내려 하지만, 그 버튼이 이미 없어서 포커스가 페이지 맨 위(`body`)로 떨어집니다.
- 코드 주석은 "포커스 복귀를 브라우저에 맡긴다"고 하지만, 이건 Esc와 "닫기"로 닫을 때만 맞습니다. …
**2. [중간] 기간을 거꾸로 넣으면 안내 없이 0건이 됩니다** (App.jsx 34-35)
**3. [중간] 결과 건수가 바뀌어도 스크린 리더가 알려 주지 않습니다** (App.jsx 37)
**4. [중간] 모달을 열었을 때 어떤 주문인지 들리지 않습니다** (App.jsx 83-92)
…
- 입력칸 테두리(`#c9c9d0`) 대비가 흰 배경에서 1.65:1, 필터 영역 배경에서 1.52:1로, 기준인 3:1에 못 미칩니다.
```

총 6회 도구 호출과 187초 만에 제출된 4건의 핵심 지적은 실제 헤드리스 측정 결과와 정확히 일치했습니다. 취소 직후 포커스가 `<body>`로 유실되는 1번 결함, 오류 문구의 `role="alert"` 누락인 2번, 필터 결과 건수의 `aria-live` 누락인 3번, 모달의 `aria-describedby` 미연결인 4번과 입력창 테두리 명도 대비 1.65:1 미달, 그리고 모든 행 버튼이 동일한 취소 텍스트만 갖는 문제와 빈 마지막 열 헤더까지 모두 실제 코드의 결함이었습니다.

대조를 위해 동일한 기준선과 스킬 세션 화면에 실제 `axe-core` 4.13.0 엔진의 WCAG 2.0~2.2 A 및 AA 규칙 세트를 헤드리스 브라우저에서 실행한 결과는 아래와 같습니다.

*실행 결과*

```
plain | axe page | violations=0 passes=19 incomplete=0
plain | axe modal-open | violations=0 passes=14 incomplete=0
skills | axe page | violations=0 passes=19 incomplete=0
skills | axe modal-open | violations=0 passes=14 incomplete=0
```

양쪽 화면 모두 자동 규칙 위반은 0건으로 통과했습니다. 감사 세션이 짚어낸 4건은 모두 사용자 조작 흐름과 동적 상태 변화에 따른 결함이어서 정적 DOM 스냅샷 검사만으로는 포착되지 않기 때문이며, 스킬 문서가 자동 도구를 단순 초기 점검으로 규정한 이유가 실증되었습니다. 지적된 1~3번 항목은 앞서 frontend-ui-engineering을 읽은 첫 세션이 처음부터 예방해 둔 항목과 정확히 겹쳐 두 스킬의 체크리스트 연계를 확인했습니다(4번 모달 설명 연결과 행별 고유 버튼명은 첫 세션도 누락함).

### 문서와 코드 대조로 짚어낸 DevTools 권장 설정 및 모달 예시의 결함

Chrome DevTools MCP 연결이 전제인 browser-testing-with-devtools 스킬은 하위 세션 연동에 `claude mcp add` 또는 `.mcp.json` 설정이 필요해 직접 연결하지 않고 앞선 Playwright 스크립트로 동등한 검증 항목을 수행한 뒤 문서 내 권장 설정만 정밀 검토했습니다.

스킬 문서가 안내하는 기본 MCP 서버 등록 설정은 아래와 같습니다.

```
"chrome-devtools": { "command": "npx", "args": ["-y", "chrome-devtools-mcp@latest", "--isolated"] }
```

앞서 [Chrome DevTools MCP 검증 글](2026-12-01-chrome-devtools-mcp.html)에서 확인했듯 위 기본 설정은 가시적인 브라우저 창을 띄울 뿐 아니라 Google 사용 통계와 CrUX 외부 전송이 활성화된 상태로 동작합니다. 사내 화면 검증에 투입할 때는 반드시 `@latest` 대신 버전을 고정하고 `--headless --no-usage-statistics --no-performance-crux` 플래그를 추가해야 하며, 본문 후반부에서 프로필 격리와 프롬프트 인젝션 방어, `evaluate_script` 기반 쿠키 열람 금지를 꼼꼼히 당부한 것과 대비되는 느슨한 예시입니다.

frontend-ui-engineering 본문 코드 예시에서도 기술적 오류를 하나 발견했습니다. 포커스 트랩 예시로 `<dialog open={isOpen}>` 구문에 모달 내부 포커스 가두기 주석을 달아 두었으나 HTML 표준상 `open` 속성만으로 연 dialog는 비모달 상태로 동작합니다.

*실행 결과*

```
matches(':modal') | False
배경 버튼 클릭 | 눌림
Tab 두 번 뒤 포커스 | bg
Esc 뒤 open | True
```

헤드리스 브라우저로 해당 예시를 직접 재현해 보면 배경 요소가 그대로 클릭되고 Tab 포커스가 외부로 빠져나가며 Esc 닫기도 작동하지 않습니다. 이번 실험 세션은 예시를 그대로 베끼지 않고 올바른 `showModal()` 메서드를 호출했으나 예시 의존도가 높은 소형 모델에서는 오동작 코드를 생성할 위험이 있습니다(두 스킬 간 목표 기준이 WCAG 2.1 AA와 2.2 AA로 미세하게 다른 점도 통일이 필요함).

## 절제 중심인 Ponytail 스킬과의 설계 방향 대비

최소 구현을 강제하는 단일 규칙인 [Ponytail](2026-12-01-ponytail.html)이 코드를 덜 짜게 만드는 브레이크라면 agent-skills는 빠짐없는 마감을 요구하는 26권의 표준 작업서입니다. 동일한 취소 모달 과제에서도 Ponytail 세션은 기준선보다 줄어든 33줄로 끝낸 반면 agent-skills 세션은 86줄로 늘어났습니다. 지향점이 정반대여서 동시 활성화 시 지시 충돌이 예상되며, 저장소 내 `docs/comparison.md` 역시 Superpowers나 Matt Pocock의 스킬 모음과 비교하며 상위 라우터 성격의 컬렉션은 하나만 켜고 나머지는 개별 스킬 단위로 선별 도입하라고 안내합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 모델의 자율 스킬 선택이 정확했습니다. 신규 UI 구현에는 frontend-ui-engineering을, 기존 코드 점검에는 accessibility-engineering을 혼동 없이 골랐습니다.
- frontend-ui-engineering 적용만으로 무스킬 기준선이 놓쳤던 취소 후 포커스 유실 결함이 예방되었고 오류 알림 연결과 빈 상태 안내 등 실무 수준의 마감이 갖춰졌습니다.
- spec-driven-development의 단계 통제가 확실했습니다. 코드 작성 전 질문 5개와 완료 조건 11개가 담긴 SPEC.md만 내놓고 정확히 멈췄으며 레거시 화면의 암묵적 동작까지 짚어 묻고 미합의 기능 추가를 차단했습니다.
- accessibility-engineering 감사가 정적 axe-core 검사에서 0건으로 통과한 동적 포커스 및 스크린 리더 알림 결함 4건을 정확한 코드 줄 번호와 함께 찾아냈습니다.
- 별도 설치 스크립트나 외부 텔레메트리가 전혀 없고 기본 상태에서 파일 변조 훅도 꺼져 있어 프로젝트 단위 부분 도입이 안전합니다.

### 아쉬운 점과 한계

- 토큰과 시간 비용이 큽니다. 스킬 목록 세션은 토큰 1.7배와 시간 3.2배를 썼고 /spec 세션은 무스킬 기준선이 28.6초에 마친 과제 1 하나에 약 12만 토큰과 6분 21초를 소모했습니다.
- 스킬 목록만 주었을 때 메타 스킬의 범위 절제 규칙을 열람하지 않아 기간 초기화 버튼 같은 미요청 기능이 임의로 추가되었습니다.
- 개별 스킬 간 지침 충돌이 발생합니다. 새 테스트 러너 설치 금지 조항과 TDD 선작성 조항이 부딪히자 첫 세션은 내장 `node:test` 대안을 찾지 못하고 테스트를 생략했습니다.
- 실제 브라우저 확인 없이 모달 Tab 순환이 갇힌다고 단정하는 등 에이전트 특유의 미확인 완료 보고 습관은 여전히 남았습니다.
- 보조 스크립트와 예시 설정이 다소 허술합니다. 감사 스크립트는 `npx --yes`로 무확인 브라우저 다운로드를 유발하고 DevTools MCP 예시는 통계 차단 플래그가 빠져 있으며 내장 라우팅 평가는 한글을 전혀 처리하지 못합니다.

> **주의: 내장 감사 스크립트 실행과 MCP 설정 시 주의할 외부 통신 및 파일 변경**
>
> `accessibility-engineering` 동봉 `audit-a11y.sh`의 `npx --yes @axe-core/cli@4.13.0` 및 `pa11y@9.1.1` 호출은 하위 `chromedriver: 'latest'`와 puppeteer 설치 훅을 타고 외부 브라우저 바이너리를 자동 수신합니다, npm 메타데이터 확인 및 미실행. `browser-testing-with-devtools`의 `chrome-devtools-mcp@latest --isolated` 예시는 버전 미고정 및 외부 통계 전송 활성 상태이므로 사내 적용 시 버전 고정과 `--headless --no-usage-statistics --no-performance-crux` 추가가 필수입니다. 선택형 훅 `simplify-ignore`는 활성화 시 원본 소스 파일을 일시 수정했다가 복원하므로 반드시 커밋된 상태에서 써야 합니다.

## 실무 적용 시나리오와 조합 아이디어

### 신규 화면 구현 저장소에 frontend-ui-engineering 단일 스킬만 선별 도입하기, 직접 확인

전체 26개를 다 깔지 않고 `npx skills add addyosmani/agent-skills --skill frontend-ui-engineering` 명령으로 핵심 UI 스킬 하나만 프로젝트에 두어도 접근성 연결과 포커스 복귀 품질이 뚜렷하게 올라갑니다(PR 리뷰 시 미요청 부가 기능 포함 여부만 점검).

### 레거시 화면 현대화 착수 시 /spec 절차로 암묵적 비즈니스 규칙 발굴하기, 직접 확인

구형 화면을 이관할 때 /spec으로 먼저 질의 목록과 데이터 기반 완료 조건표를 받아 합의한 뒤 구현으로 넘어가는 흐름입니다. 작은 UI 수정에는 6분 이상 걸려 과하지만 복잡한 업무 화면에서는 누락되기 쉬운 조회 트리거와 초기값 정책을 사전에 잡아내고 완료 조건을 그대로 E2E 테스트 시나리오로 전환할 수 있습니다.

### PR 병합 전 accessibility-engineering 정적 감사와 헤드리스 검증 결합하기, 직접 확인

자동 axe 검사만으로는 잡히지 않는 키보드 포커스 이동과 동적 알림 누락을 에이전트 감사로 먼저 도출한 뒤 지목된 시나리오를 헤드리스 Playwright로 실증하는 방식입니다(무거운 `audit-a11y.sh` 대신 로컬 `axe-core` 주입 권장).

### 코드 절제용 Ponytail 규칙과 마감 점검용 Verification 목록 결합하기, 아이디어

구현 방식 선택은 Ponytail의 최소주의 사다리로 단순하게 묶어 두고 마지막 단계에서만 frontend-ui-engineering의 Verification 체크리스트로 접근성 누락을 점검하는 절충 구상입니다(동시 적용 실험은 미실행).

## 검토 결론과 권장 시작 구성

agent-skills는 시니어 개발자의 단계별 검토 습관을 프롬프트 절차서로 꼼꼼히 옮겨 놓아 돌아가는 프로토타입과 배포 가능한 화면 사이의 마감 격차를 확실히 줄여 줍니다. 다만 시간과 토큰이 수 배로 들고 코드량도 늘어나므로 작업 중요도에 맞춰 선별 투입해야 합니다.

처음 도입할 때는 26개 전체 설치 대신 효과가 검증된 frontend-ui-engineering과 spec-driven-development 두 개만 프로젝트 범위로 먼저 추가해 써 보고, PR 직전 점검용으로 accessibility-engineering을 호출하는 구성을 추천합니다.

```
# 예제 프로젝트에 필요한 스킬만 (텔레메트리 끄고, 프로젝트 범위)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code \
    --skill frontend-ui-engineering --skill spec-driven-development -y
# Claude Code 플러그인 (명령 10개와 페르소나까지. 이번에는 실행하지 않았어요)
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS Darwin 25.6, Apple M5 Pro, Node 22.23.3, uv, 동작 검증 및 캡처용 Playwright 1.63.0, 작업 폴더에 `--ignore-scripts`로 설치한 axe-core 4.13.0. 대상 예제는 React 19.3.1 및 Vite 8.3.8이며 하위 검증 세션은 Claude Opus 5.5 3회 구동 |
| 설치 및 초기 평가 시간 | skills CLI 프로젝트 범위 26개 스킬 설치 2.5초 소요, 55개 파일 708KB 생성, 내장 라우팅 평가 0.05초 통과 |
| 라이선스 및 스타 | MIT, 스타 122,444개, 포크 12,740개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/addyosmani-agent-skills` (2.8MB, depth 1, 57d90c8) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/addyosmani-agent-skills`, 총 143MB: node\_modules 포함 예제 사본 3벌 각 43MB, 격리 HOME 내 npx 캐시 9.1MB, axe-core 3.0MB |
| 폴더 밖에 남은 것 | 공용 `~/.npm/_cacache` 메타데이터 및 패키지 캐시(`npm view`, `npm ci`)와 uv 및 Playwright 캐시 외 없음. 호스트 `~/.claude` 및 `~/.agents` 변경 0건, 검증용 개발 서버 5241~5243 포트 종료 및 `lsof` 반환 확인 |

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; R=~/Desktop/Dev/OSS/repos/addyosmani-agent-skills
git clone --depth 1 https://github.com/addyosmani/agent-skills $R
gh api repos/addyosmani/agent-skills                      # 스타·라이선스
node $R/scripts/run-evals.js --min-rank1 95               # Tier 2 라우팅 평가
node $W/scripts/rank.js $R "<과제 문장>" …                # 같은 채점 함수로 과제 문장 순위
npm view @axe-core/cli@4.13.0 dependencies; npm view pa11y@9.1.1 dependencies   # 감사 도구 의존성
cp -R ../_skills-bench/base app-b                         # app-a: 기준선 diff 재적용, app-c: /spec 세션
cd app-b && env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y
find .claude -type f -exec touch -a -t 202601010000 {} +  # 읽힌 SKILL.md를 atime으로 보려고 미리 과거로
# 하위 세션 1(app-b): 과제 1 → 커밋 → (npm ci --ignore-scripts로 node_modules 복구) → 과제 2 → 커밋 → 따른 스킬 질문
# 하위 세션 2(app-c): /spec-driven-development + 과제 1 → SPEC.md → 개발자 답·승인 → 계획·테스트·구현
# 하위 세션 3(app-a): /accessibility-engineering 감사(코드 수정 금지)
python3 -I ../_skills-bench/diffstat.py app-b 4c474b5 HEAD
npx vite --port 5241 --strictPort --host 127.0.0.1        # app-a, app-b는 5242, app-c는 5243. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
uv run --quiet --with playwright==1.63.0 python -I scripts/axe_check.py http://127.0.0.1:5242/ skills axe/node_modules/axe-core/axe.min.js
uv run --quiet --with playwright==1.63.0 python -I scripts/extras.py …; scripts/after_cancel.py …; scripts/claims.py …
uv run --quiet --with playwright==1.63.0 python -I scripts/dialog_open_check.py render/dialog-open-attr.html
```
