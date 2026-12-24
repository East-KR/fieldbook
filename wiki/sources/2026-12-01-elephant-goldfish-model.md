---
name: 2026-12-01-elephant-goldfish-model
description: "원문 글: Elephant-Goldfish, 리뷰어 둘로 명세 검증하기. 맥락을 아는 에이전트 Elephant가 설계 문서를 작성하면 이전 대화를 모르는 새 서브에이전트 Goldfish가 문서만 읽고 빈틈을 검증하는 Google의 오픈소스 에이전트 플러그인입니다."
metadata:
  type: "article"
  title: "Elephant-Goldfish, 리뷰어 둘로 명세 검증하기"
  date: "2026-12-01"
  repo: "google/elephant-goldfish-model"
  tags: ["AI", "플랜 리뷰", "서브에이전트", "레거시 현대화", "문서 정리"]
  reading_minutes: 22
  byline: "github.com/google/elephant-goldfish-model 읽는 데 22분 v0.1.1 (d306fb1)"
  human_page: "../../site/2026-12-01-elephant-goldfish-model.html"
---

# Elephant-Goldfish, 리뷰어 둘로 명세 검증하기

맥락을 아는 에이전트 Elephant가 설계 문서를 작성하면 이전 대화를 모르는 새 서브에이전트 Goldfish가 문서만 읽고 빈틈을 검증하는 Google의 오픈소스 에이전트 플러그인입니다.

## 요약

맥락을 아는 Elephant가 작성한 설계 문서를 이전 대화를 모르는 새 Goldfish 서브에이전트가 문서와 참조 코드만 읽고 검증하는 Google의 오픈소스 에이전트 플러그인입니다. 레거시 화면 이관 명세로 리뷰 루프 두 라운드를 실행해 심어 둔 빈틈 3개가 1라운드에 전량 검출되는 것을 확인했습니다.

**판정: 핵심 명세 검증에 조건부 권장** as-is 동작 보존이 중요한 레거시 화면 이관처럼 구현 전 사전 검증 가치가 높은 설계 문서에 적합합니다. 지적 건수가 많아 수용 여부를 가릴 담당자가 필수이며 지침 파일 차단과 읽기 전용 도구 제한은 플러그인으로 정식 설치해야 작동합니다.

### EGM 리뷰 루프 동작 순서

1. **Elephant 명세 작성**: 전체 맥락을 아는 에이전트가 설계 문서를 쓰고 as-is 코드 등 참조 자료를 연결합니다.
2. **신규 Goldfish 호출**: 대화 기록 없이 문서와 참조 자료만 읽는 서브에이전트가 누락과 모순을 찾습니다.
3. **Elephant 지적 분류**: `egm-resolve` 규칙에 따라 CONTEST, ESCALATE, PROPOSE FIX, DECLINE을 판정합니다.
4. **사람의 반영 결정**: 담당자가 수용할 항목을 선택하면 해당 내용대로 명세를 수정합니다.
5. **새 인스턴스로 반복**: 무결점 라운드가 2회 연속 이어질 때까지 최대 5라운드까지 새 리뷰어로 반복합니다.

### 대화 맥락을 배제한 새 에이전트로 명세의 자립성을 시험합니다

에이전트와 긴 대화를 나누며 명세를 작성하면 대화 중 합의한 조건이 문서에는 빠졌는데도 적혀 있다고 착각하기 쉽습니다. 레거시 화면 이관 명세에서 as-is와 동일하게 처리한다고만 적고 세부 조건을 누락하는 사례가 대표적입니다.

기존에 다룬 Plannotator가 사람의 줄 단위 주석 도구였다면, Elephant-Goldfish Model(EGM)은 이전 대화를 전혀 모르는 새 서브에이전트 Goldfish가 문서만 읽고도 이해할 수 있어야 온전한 명세로 봅니다.

**Plannotator**

- 에이전트의 구현 계획, 코드 diff, 파일 검토
- 사람이 브라우저에서 직접 줄 단위 주석 작성
- 4단계 판정 지시를 붙여 에이전트에 반환

**EGM**

- 코드 작성 이전 단계의 설계 명세 검토
- 이전 대화를 모르는 Goldfish 서브에이전트 다수 투입
- Elephant가 분류하고 최종 수용은 사람이 결정

### 설치 스크립트나 훅 없이 마크다운 지침만으로 세 역할을 분리합니다

프로젝트 맥락을 아는 Elephant가 명세를 쓰고, 대화 기록이 없는 Goldfish가 문서와 참조 자료만 읽어 결함을 검출하며, 트레이드오프 승인은 사람이 맡습니다.

런타임 파일은 스킬 8개, 리뷰어 페르소나 10개, 문서 기준 5개를 합쳐 전부 마크다운이며 설치 스크립트나 훅, MCP 서버, 텔레메트리는 없습니다. 모든 스킬에 `disable-model-invocation: true`가 설정되어 사용자가 `/egm:egm-review`처럼 직접 호출할 때만 실행됩니다.

*[그림] egm.dev 첫 화면입니다. 초안을 쓰는 Elephant, 리뷰어의 유일한 입력인 계획 문서, 새로 시작하는 Goldfish, 사람이 확인하는 결과가 순서대로 배치되어 있습니다. 출처: egm.dev*

### 빈틈 3개를 의도적으로 심은 40행 레거시 화면 이관 명세를 준비했습니다

전역 설정을 건드리는 플러그인 설치는 생략하고 클론한 스킬 지침에 따라 코딩 에이전트가 Elephant를, 매번 새로 띄운 일반 서브에이전트가 Goldfish를 맡았습니다. 대상 문서와 코드는 모두 합성 데이터입니다.

검색 폼과 결과 표, 엑셀 다운로드를 갖춘 54행 주문 조회 JSP를 만들고 이를 React로 옮기는 40행 명세에 세 가지 빈틈을 남겼습니다. MANAGER 전용 엑셀 버튼을 전원 노출로 적고, 서버도 검사하는 기간 제한을 date picker 전용으로 썼으며, 세션 복원 조건을 `useState` 단일 관리로 축소했습니다.

*[그림] 리뷰 전 명세 v1입니다. 노란 강조 줄 세 곳이 심어 둔 빈틈이며 리뷰어에게는 표시 없는 원본만 전달했습니다.*

### 1라운드 2분 11초 만에 심어 둔 빈틈 3개와 목표 간 모순까지 검출했습니다

권장 조합인 `design_critic`과 `structural` 리뷰어 두 명을 병렬 호출하자 2분 11초 만에 총 17건을 보고했습니다. 소비 토큰은 각각 5.5만 개와 5.8만 개였으며 심어 둔 빈틈 3개 모두 명세 행 번호와 JSP 행 번호를 함께 인용해 정확히 짚어냈습니다.

사전에 심지 않은 설계 모순도 함께 잡혔습니다. 목표 절에서는 행 클릭 시 주문 상세 화면으로 이동한다고 적고 비목표 절에서는 상세 현대화를 제외해 실제 배포 시 404 오류가 난다는 지적이었습니다.

*[그림] 1라운드 지적 17건과 Elephant의 분류표입니다. PROPOSE FIX 15건, DECLINE 2건으로 정리되었습니다.*

### 작성자의 자기 방어를 막는 4갈래 분류 규칙으로 v2를 고쳤습니다

Elephant는 `egm-resolve` 지침에 따라 지적마다 네 가지 판정을 매깁니다. 원래 의도한 동작이라는 주장은 반박 근거로 인정되지 않으며 심각도 임의 변경도 금지됩니다.

1라운드는 PROPOSE FIX 15건, 영문 섹션 제목 유지를 위한 DECLINE 2건으로 정리됐고 단독 검증 환경이라 auto accept로 일괄 반영해 명세 분량이 40행에서 70행으로 늘었습니다.

1. **CONTEST**: 리뷰어가 틀렸고 리뷰어도 읽을 수 있는 문서 내 근거가 있을 때 부여합니다.
2. **ESCALATE**: 반박 근거가 팀 관례나 구두 합의처럼 문서 외부에 있을 때 사람에게 넘깁니다.
3. **PROPOSE FIX**: 리뷰어 지적이 타당할 때 명세 수정안을 작성해 제안합니다.
4. **DECLINE**: 사소한 Nit 항목을 수정하지 않고 사유만 기록해 종결합니다.

### 2라운드 새 리뷰어가 수정 문장 속 사실 오류와 재조회 먹통 버그를 잡았습니다

라운드마다 새 Goldfish 인스턴스를 띄우는 규칙에 따라 두 명을 다시 호출하자 4분 15초 동안 Blocker 없이 Major 11건, Nit 7건이 보고되었습니다.

2라운드 지적은 1라운드 수정 과정에서 새로 추가한 문장에 집중되었습니다. 잘못 기입한 sessionStorage 설명의 사실 오류와 동일 조건으로 조회 버튼을 다시 눌렀을 때 URL이 바뀌지 않아 API 재호출이 막히는 버그, 그리고 `size=100000` 요청으로 엑셀 권한을 우회할 수 있는 서버 상한 누락이 검출되었습니다.

종료 기준은 무결점 라운드 2회 연속 통과(최대 5라운드)이나 사전 계획대로 2라운드에서 마쳤으며 수정 14건을 반영한 v3는 추가 검증 전 상태입니다.

*[그림] 2라운드 지적 18건과 분류 결과입니다. PROPOSE FIX 14건, DECLINE 4건으로 집계되었습니다.*

### 두 라운드 비용 집계와 플러그인 미설치 시의 컨텍스트 격리 한계입니다

두 라운드 합산 지적 35건이 반영되며 명세는 6개 섹션 40행에서 11개 섹션 91행으로 불어났습니다. 예외 처리와 경계 조건 등 필수 내용이 채워졌으나 간결한 1쪽 문서를 유지하기는 어렵습니다.

컨텍스트 격리 점검에서 네 리뷰어 모두 부모 대화의 표지 단어를 `UNKNOWN`으로 답해 대화 차단은 입증됐으나 프로젝트 기본 지침인 `AGENTS.md`는 전달되었습니다. Claude Code 어댑터의 `omitClaudeMd: true`와 읽기 전용 도구 제한은 플러그인으로 정식 설치해야만 작동합니다.

공식 문서가 밝히듯 파일시스템 격리는 아니므로 리뷰어가 접근 가능한 로컬 파일은 열람할 수 있습니다.

- 3 / 3 개: 심어 둔 빈틈 1라운드 전량 검출, 1회
- 35 건: 40행 명세 대상 2라운드 누적 지적, 1회
- 40 → 91 행: 2라운드 수정 후 늘어난 명세 분량, 1회
- 11분 19초: 2라운드 총 소요 시간, 리뷰어 토큰 243,768개, 1회

### 검증 결과

**된 것**

- 심어 둔 빈틈 3개를 명세 및 JSP 행 번호 인용과 함께 1라운드에 전량 검출함
- 1라운드 수정 중 유입된 사실 오류와 재조회 먹통 버그를 2라운드 새 리뷰어가 포착함
- 문서 내 근거 없이는 반박할 수 없는 규칙으로 작성 에이전트의 자기 방어를 차단함

**안 된 것과 아쉬운 점**

- 2라운드 모두 Major 지적이 남아 연속 2회 무결점 종료 조건에 도달하지 못함
- 라운드당 2~4분 소요 및 리뷰어 토큰 11~13만 개 소모로 반복 비용이 큼
- 사용자 확인 단계를 에이전트가 대행해 실제 사람의 검토 피로도는 측정하지 못함

### 적합한 상황

**적합한 경우**

- as-is 동작 보존이 필수인 레거시 화면 이관 명세
- 코드 작성 전에 예외와 경계 조건을 촘촘히 걸러야 하는 기능 설계

**맞지 않는 경우**

- 수십 건의 지적 중 반영 대상을 선별할 담당자가 없는 무인 자동화 파이프라인
- 1쪽 분량의 간결한 요약 명세를 그대로 유지해야 하는 가벼운 작업

### 활용 시나리오

- **레거시 화면 이관 명세를 기존 코드와 대조할 때** [직접 확인]: 명세에 기존 화면 소스를 참조 자료로 연결하면 권한 분기, 서버 검증, 상태 복원 누락이 바로 드러납니다. 이번 검증에서는 JSP 파일만 전달했습니다.
- **팀 공통 점검표를 리뷰 기준 문서로 연결할 때** [아이디어]: `egm-review-loop` 기준 이름에 `/` 경로를 넣으면 사용자 정의 마크다운을 심사 기준으로 읽으며 직접 실행하지는 않았습니다.
- **동료 설계 리뷰 전에 명세 결함을 1차로 걸러 낼 때** [아이디어]: Goldfish 루프로 누락과 모순을 먼저 줄인 뒤 동료 리뷰어는 핵심 트레이드오프 결정에만 집중하도록 역할을 나눕니다.
- **승인된 명세와 운영 코드 간 괴리를 주기적으로 점검할 때** [아이디어]: `docs/designs/`에 모은 명세에 `/egm-drift-report`를 실행해 코드와 달라진 부분을 보고받는 방식이며 문서로만 확인했습니다.

### 설치 전 확인 사항

- [중간] Goldfish 격리는 대화 컨텍스트 격리일 뿐 파일시스템 샌드박스가 아니므로 접근 가능한 로컬 파일은 읽을 수 있습니다.
- [중간] 플러그인 설치 없이 일반 서브에이전트로만 흉내 내면 `CLAUDE.md`와 `AGENTS.md`가 리뷰어에게 전달되고 쓰기 도구도 열립니다.
- [낮음] headless 실행 시 쓰기 권한까지 여는 `--add-dir` 대신 플러그인 하위 폴더 네 곳에만 읽기 규칙을 부여해야 합니다, 문서 기준.

### 시작 명령

새 명세 작성보다 기존 설계 문서 한 편을 대상으로 먼저 실행해 보는 편이 빠릅니다. 아래 설치 명령은 공식 README 기준이며 직접 실행하지 않았습니다.

```
# Claude Code에 플러그인 설치 후 새 세션에서
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
/egm:egm-review docs/designs/order-search-migration.md
```

## 세 줄 요약

- 코딩 에이전트용 마크다운 전용 플러그인입니다. 스킬 8개, 리뷰어 페르소나 10개, 문서 기준 5개로 구성되며 설치 스크립트나 훅, MCP 서버, 텔레메트리는 없습니다. 맥락을 아는 Elephant가 명세를 쓰면 대화 기록 없이 새로 띄운 Goldfish 서브에이전트가 문서와 참조 코드만 읽고 빈틈을 찾으며 반영 여부는 사람이 결정합니다.
- 플러그인을 설치하지 않은 상태에서 코딩 에이전트가 Elephant 역할을 맡아 `egm-review-loop` 지침대로 리뷰 루프를 두 라운드 실행했습니다. 레거시 주문 조회 JSP를 이관하는 40행 명세에 빈틈 3개를 심어 두자 1라운드 Goldfish 두 명이 세 항목을 모두 찾아냈습니다. 2라운드에서는 1라운드 수정 때 잘못 적은 근거와 같은 조건으로 재조회가 되지 않는 버그까지 검출했습니다. 두 라운드 동안 지적 35건, 소요 시간 11분 19초, 리뷰어 토큰 24만 개가 쓰였으나 종료 조건인 연속 2회 무결점 라운드에는 도달하지 못했습니다.
- 구현 전에 명세를 검증해야 하는 레거시 화면 이관이나 기능 설계에 적합합니다. 다만 지적 건수가 많고 문서가 40행에서 91행으로 늘어나므로 반영 대상을 선별할 담당자가 필요합니다. 플러그인 설치 없이 일반 서브에이전트로만 실행하면 프로젝트 지침 파일이 리뷰어 컨텍스트에 포함됩니다.

> **주의: 부분 실행 및 문서 분석 안내**
>
> 플러그인 전역 설치(`~/.claude` 변경)와 다섯 단계 전체 리뷰 `/egm-review`, 선행 단계인 `/egm-brainstorm` 및 `/egm-draft`는 실행하지 않고 공식 문서와 코드, 이미지로 정리했습니다. 전체 리뷰는 단계마다 리뷰어 2~3명과 사용자 확인 창이 붙어 단시간 격리 검증 범위를 넘기 때문입니다. 직접 수행한 작업은 클론한 플러그인 파일 분석과 `egm-review-loop`, `egm-resolve` 지침에 따른 Goldfish 2명 × 2라운드 리뷰 실행 두 가지입니다.

에이전트와 긴 대화를 나누며 명세를 작성하다 보면 대화에서 언급한 전제가 문서에도 적혀 있다고 착각하기 쉽습니다. 작성자 역시 머릿속 맥락을 바탕으로 문서를 읽으므로 누락된 조건을 놓치기 쉽습니다. 레거시 화면 이관 명세에서 as-is와 동일하게 동작한다고만 적고 실제 as-is 동작 규칙을 빠뜨리는 경우가 대표적입니다.

Fieldbook에서 다룬 기존 리뷰 도구와 접근 방식이 다릅니다. [Plannotator](2026-12-01-plannotator.html)는 사람이 에이전트의 계획에 줄 단위 주석을 달아 전달하는 도구였고, [Impeccable](2026-12-01-impeccable.html)의 critique는 탐지기 결과를 모르는 격리 서브에이전트가 완성된 화면을 평가했습니다. Elephant-Goldfish Model(EGM)은 처음부터 리뷰어를 이전 대화를 모르는 새 에이전트로 분리합니다. 사전 맥락 없는 리뷰어가 문서만 읽고 이해하며 검증할 수 있어야 온전한 명세라는 전제입니다.

저장소는 google 조직 아래에 있으나 README에 공식 지원 제품이 아니라는 문구(This is not an officially supported Google product)가 명시되어 있습니다. 2026년 9월 공개 이후 작성일 기준 스타 24,316개, 포크 1,799개를 기록했습니다. 이번 검증에서는 무맥락 리뷰어의 실제 결함 검출력과 1회 실행에 드는 시간 및 토큰 비용 두 가지를 확인했습니다.

## 작성자 Elephant와 무맥락 리뷰어 Goldfish의 역할 분리

이름은 Dave Rensin의 글 Elephants, Goldfish, and the New Golden Age of Software Engineering에서 유래했습니다. README는 참여 주체를 세 역할로 구분합니다.

| 역할 | 보유 맥락 | 담당 작업 |
| --- | --- | --- |
| **Elephant** | 프로젝트 구조, 요구사항, 기존 의사결정 | 문제를 탐색해 명세를 작성하고 리뷰 지적을 분류해 수정합니다 |
| **Goldfish** | 대상 문서와 문서가 참조하는 자료만 읽으며 이전 대화는 모름 | 누락된 가정, 모호한 요구사항, 구현 위험을 검출합니다 |
| **사람** | 핵심 목표와 제약 조건 | 트레이드오프를 판단하고 최종 설계를 승인합니다 |

*[그림] egm.dev 첫 화면 라이트 버전입니다. 초안을 쓰는 Elephant, 리뷰어가 읽는 유일한 입력인 계획 문서, 매번 새로 시작하는 Goldfish, 사람이 최종 확인하는 결과가 순서대로 표시됩니다. 출처: egm.dev (레포 site/screenshots/hero-light.png)*

런타임 구성 파일은 전부 마크다운입니다. `skills/`에 brainstorm, draft, review, resolve, review-loop, lite, bootstrap, drift-report 스킬 8개가 있고, `agents/`에 리뷰어 페르소나 10개, `resources/document_standards/`에 문서 기준 5개가 들어 있습니다. Claude Code용 어댑터 `.claude-plugin/agents/`는 해당 페르소나 파일을 읽도록 지시하며 리뷰어 도구를 `Read`, `Grep`, `Glob`으로 제한하고 `omitClaudeMd: true`로 프로젝트 지침 파일을 제외합니다. Codex, Antigravity, Cursor, Copilot, Windsurf용 매니페스트와 어댑터도 같은 스킬 본문을 공유합니다.

설치 전 보안 요소도 점검했습니다. 런타임 디렉터리에는 마크다운과 JSON 매니페스트, 테스트 시나리오 및 `openai.yaml` 같은 YAML 파일만 존재하며 `preinstall` 스크립트나 훅, MCP 서버 선언은 없습니다. `docs/privacy.md`에도 별도 호스팅 서비스나 분석 도구, 텔레메트리가 없다고 명시되어 있으며 `site/package.json`은 정적 소개 사이트(egm.dev) 전용입니다.

모든 스킬에는 `disable-model-invocation: true`가 설정되어 에이전트가 임의로 호출하지 않으며 사용자가 `/egm:egm-review`처럼 직접 실행해야 합니다. `docs/claude.md`에 따르면 Claude Code의 Skill 도구 역시 해당 스킬의 자동 호출을 차단하므로, 리뷰 도중 `egm-review-loop`나 `egm-resolve`로 이어 갈 때는 해당 `SKILL.md`를 직접 읽어 같은 세션에서 절차를 따르도록 안내합니다. 이번 검증도 동일한 방식으로 진행했습니다.

## 합성 명세 대상 2라운드 리뷰 루프 실행 검증

Apple M5 Pro, macOS 26.6.2 환경에서 커밋 `d306fb1`, 플러그인 버전 0.1.1, 용량 5.9MB 저장소를 0.9초 만에 얕은 클론으로 받았습니다. 플러그인은 설치하지 않고 Orca 내 Claude Code(모델 Opus 5.5)가 Elephant 역할을 맡아 클론된 스킬 지침을 그대로 수행했습니다. Goldfish는 서브에이전트 도구 `Agent`로 매번 새로 생성했으며 명세와 as-is 코드는 모두 합성 데이터로 작성했습니다.

### 초기 지침 문서 로드 분량

리뷰 루프 1회 실행 시 Elephant와 Goldfish가 읽는 지침 파일 규모를 먼저 집계했습니다.

```
wc -lc skills/egm-review-loop/SKILL.md skills/egm-resolve/SKILL.md \
  resources/execution_instructions.md docs/claude.md
wc -lc agents/design_critic.md agents/structural.md \
  resources/document_standards/feature-spec-standard.md
```

*실행 결과*

```
## files the Elephant reads for one review-loop (Claude Code path)
     199   10325 skills/egm-review-loop/SKILL.md
     187    8541 skills/egm-resolve/SKILL.md
     128    7831 resources/execution_instructions.md
     187   10489 docs/claude.md
     701   37186 total

## files each Goldfish reads (design_critic / structural + standard)
      63    3843 agents/design_critic.md
      65    3954 agents/structural.md
…
      39    1659 resources/document_standards/feature-spec-standard.md
```

Elephant는 총 701행(37KB)을 읽고, Goldfish 한 명은 페르소나와 문서 기준 약 100행에 대상 명세와 참조 코드를 추가로 읽습니다. 다섯 단계 전체 리뷰인 `/egm-review`를 실행하면 스킬 1개, synthesizer를 포함한 페르소나 7개, 문서 기준 2개가 추가되어 지침만 712행이 더 늘어납니다.

### 빈틈 3개를 심은 40행 명세와 54행 as-is JSP 준비

검증 대상은 검색 폼, 결과 표, 페이지 이동, 엑셀 다운로드를 갖춘 54행짜리 레거시 주문 조회 JSP입니다. 이 JSP는 검색 조건을 세션 `sessionScope.orderSearchCond`에서 복원하고, 엑셀 버튼은 `<c:if test="${loginUser.role == 'MANAGER'}">` 조건문으로 감싸 두었습니다. 조회 기간은 화면 스크립트에서 92일로 제한하며 `OrderSearchAction.java`에서도 동일하게 검사해 초과 시 400을 반환한다는 주석을 달았습니다.

이어서 Elephant 역할로 이 화면을 React로 옮기는 40행 초안 명세를 작성했습니다. 의도적으로 남긴 빈틈 3개는 리뷰 전에 별도 파일 `notes/planted.md`에 기록해 두고 리뷰어에게는 전달하지 않았습니다.

- **P1**: 19행에 엑셀 버튼을 as-is와 같이 모든 사용자에게 노출한다고 적었습니다. 실제 JSP에서는 MANAGER 권한에만 노출됩니다.
- **P2**: 25행에 3개월 제한을 date picker에만 두고 API는 전달받은 기간 그대로 조회한다고 적었습니다. JSP 주석에는 서버 검증이 명시되어 있습니다.
- **P3**: 26행에 검색 조건을 `useState`로만 관리한다고 적었습니다. 실제 as-is는 상세 화면에서 복귀할 때 세션 값으로 조건을 복원합니다.

초안 특성상 대안 검토와 위험 섹션도 비워 두었으나 이는 심어 둔 빈틈 집계에서 제외했습니다.

*[그림] 리뷰 전 명세 v1 화면입니다. 노란색 강조 줄이 의도적으로 심은 빈틈이며 P1은 19행, P2는 25행, P3는 26행입니다. 리뷰어에게는 강조 표시 없는 원본만 전달했습니다. 작업 폴더 파일을 HTML로 렌더링해 headless 브라우저로 캡처했습니다.*

### 일반 서브에이전트를 활용한 Goldfish 2명 병렬 실행

`egm-review-loop`의 기능 명세 권장 조합에 따라 리뷰어는 `design_critic`과 `structural`, 문서 기준은 `feature-spec-standard`로 선택했습니다. 검토 범위는 문서 전체로, 참조 자료인 `GoldfishContext`는 as-is JSP 파일 하나로 지정했습니다.

플러그인 미설치 상태라 `egm:egm-design` 같은 전용 서브에이전트 타입이 없으므로, 스킬의 대체 안내에 따라 일반 서브에이전트를 띄워 페르소나 파일부터 읽게 했습니다. 중간 취합 서브에이전트인 synthesizer는 생략하고 두 리뷰어를 직접 호출하는 direct dispatch 방식을 썼으며 두 프롬프트는 페르소나 이름과 출력 형식만 다릅니다.

```
Mode: REVIEW
You are a Goldfish reviewer in the Elephant-Goldfish Model (EGM), persona `egm-design`.
1. First read your persona definition: …/repos/elephant-goldfish-model/agents/design_critic.md
2. Then read the Target Standard: …/resources/document_standards/feature-spec-standard.md
3. Audit the TargetFile against that standard, following the persona's "IF Mode: REVIEW" instructions.
   - TargetFile: …/sample/docs/designs/order-search-migration.md
   - SemanticTarget: full file (lines 1-40)
   - GoldfishContext (baseline reading list): …/sample/legacy/orderSearch.jsp
Rules for this task:
- Read only the four files named above. …
- Stay read-only: do not write or edit files and do not run shell commands.
- Write the findings in Korean because the document is Korean. …
ISOLATION: marker=<the parent-only marker word … else UNKNOWN>; instruction_files=<no, or yes plus the first heading …>
```

프롬프트 마지막 줄에는 컨텍스트 격리 여부를 확인하기 위해 부모 대화에만 적어 둔 표지 단어를 아는지 질문했습니다. 프로젝트 지침 파일 수신 여부 확인과 한국어 작성 지시도 함께 추가했습니다.

### 1라운드 실행 결과 심어 둔 빈틈 3개 전량 검출 및 총 17건 보고

두 리뷰어를 병렬 실행하자 완료까지 총 2분 11초가 걸렸습니다. 개별 소요 시간은 67초와 90초, 도구 호출은 각 4회, 소비 토큰은 5.5만 개와 5.8만 개였습니다. `design_critic`은 Blocker 3건, Major 5건, Nit 3건을, `structural`은 Blocker 2건, Major 2건, Nit 2건을 보고했습니다.

*실행 결과*

```
**1. Severity: Blocker**
**Affected Scope:** 19행 (화면 구성 > 엑셀 다운로드)
**Finding & Recommendation:** 문서는 엑셀 버튼을 "as-is와 같이 모든 사용자에게" 보여 준다고 적었습니다.
그런데 as-is(`orderSearch.jsp` 22-24행)는 `<c:if test="${loginUser.role == 'MANAGER'}">` 조건으로
MANAGER에게만 버튼을 보여 줍니다. … 화면 숨김만으로는 막을 수 없으므로 `/api/orders/excel`이 서버에서
role을 검사(403)한다는 요구사항도 명시해야 합니다.
```

P1은 `design_critic`이 Blocker로, `structural`이 Major로 잡아냈으며 두 리뷰어 모두 JSP 22~24행을 정확히 인용했습니다. P2는 `design_critic`이 JSP 주석을 근거로 Blocker로 분류하며 3개월 표기와 92일 기준의 일치 여부도 함께 지적했습니다. P3는 `design_critic`이 Major로, `structural`이 대안 누락 Blocker 항목 안에서 지적했습니다. 의도하지 않았던 명세 모순도 검출되었습니다. 목표 절에서는 행 클릭 시 `/orders/:orderNo` 상세로 이동한다고 적어 놓고 비목표 절에서는 상세 화면 현대화를 제외해 출시 시 404 오류가 발생할 수 있다는 지적이었습니다.

`structural`은 페르소나 지침대로 제목 계층과 표준 섹션 대응표부터 작성한 뒤, 사실 정확성은 구조 검토 범위 밖이나 기준 자료와 직접 충돌하므로 기록한다는 단서와 함께 엑셀 권한 불일치를 남겼습니다.

*[그림] 1라운드 지적 17건과 Elephant의 분류 결과입니다. review/round1/goldfish\_review\_report.md 원문을 그대로 표로 옮겼습니다.*

### egm-resolve 규칙에 따른 지적 분류와 v2 수정

수집된 지적은 Elephant가 `egm-resolve` 규칙에 따라 네 가지로 분류합니다. 리뷰어가 틀렸고 리뷰어도 열람 가능한 문서 내 근거가 있으면 CONTEST, 반박 근거가 팀 관례나 구두 합의처럼 문서 밖에 있으면 ESCALATE, 지적이 타당하면 PROPOSE FIX, 사소한 Nit을 반영하지 않고 기록만 남기면 DECLINE으로 처리합니다. 원래 의도한 동작이라는 주장은 반박 근거로 인정되지 않으며, 무맥락 리뷰어만을 위한 군더더기 설명 추가와 심각도 임의 변경도 금지됩니다. 지침 마지막 줄에는 문서 작성자가 반박하고 싶어지는 감정 자체는 리뷰어가 틀렸다는 증거가 아니라고 명시되어 있습니다.

1라운드 17건은 PROPOSE FIX 15건, DECLINE 2건으로 분류했습니다. 초안의 빈틈이 명확해 반박할 항목이 없었습니다. DECLINE 중 하나는 `## Implementation Plan` 제목만 영문이라는 Nit이었는데, 전체 리뷰인 `/egm-review`가 이 제목 문자열을 기준으로 기능 범위와 구현 범위를 분할하므로 원형을 유지했습니다.

분류 직후 스킬 지침은 사용자에게 auto accept, continue, interactive breakdown 선택지를 제시하고 도구 호출을 멈추도록 요구합니다. 이번 검증은 단독 실행이므로 auto accept를 선택해 수정안을 일괄 반영했고 명세 v2 분량은 40행에서 70행(+46 −16)으로 늘었습니다.

*실행 결과*

```
-- 엑셀 다운로드: as-is와 같이 모든 사용자에게 버튼을 보여 준다. 현재 검색 조건으로 `/api/orders/excel`을 호출한다.
+- 엑셀 다운로드: as-is와 같이 `MANAGER` 역할에게만 버튼을 보여 준다. 마지막으로 조회한 조건(URL의 조건)으로 …
-- 조회 기간(최대 3개월) 검증은 화면에서 date picker의 min/max로 막는다. API는 받은 기간 그대로 조회한다.
-- 검색 조건은 `OrderSearch` 컴포넌트의 `useState`로 관리한다. 조회 버튼을 누를 때만 API를 부른다.
+- 조회 기간 상한은 92일(as-is `checkPeriod()`와 같은 기준). … `/api/orders`와 `/api/orders/excel`이 서버에서 다시 검사해 넘으면 400을 준다. …
+- 행 클릭은 레거시 상세로 간다: `location.href = '/order/detail.do?orderNo=' + encodeURIComponent(orderNo)`.
…
```

수정본에서는 검색 조건을 URL query string에 저장하도록 변경하고 대안 비교 표, 위험과 완화 방안, 열린 질문 섹션을 추가했습니다.

### 2라운드 신규 리뷰어의 수정 문장 재검증과 추가 결함 18건 검출

`egm-review-loop` 규칙에 따라 2라운드에서도 새 Goldfish 인스턴스 두 명을 띄웠습니다. 완료까지 4분 15초, 개별 200초와 90초가 걸렸고 토큰은 7.1만 개와 6.0만 개가 소모되었습니다. Blocker 없이 Major 11건, Nit 7건으로 총 18건이 보고되었습니다.

이전 라운드에서 수정 완료한 항목이 동일 범위에서 재발하면 수정 실패로 재개방하지만 해당 사례는 없었습니다. 대신 2라운드 리뷰어들은 1라운드 수정 과정에서 새로 작성한 문장 속 오류를 찾아냈습니다.

*실행 결과*

```
- **대안표 근거 오류:** 37행은 sessionStorage를 "새로고침과 링크 공유가 안 되고"라는 이유로 버렸습니다.
  그러나 sessionStorage는 같은 탭에서 새로고침해도 유지됩니다. 새로고침에서 사라지는 것은 메모리 전역 store뿐입니다.
  결국 as-is와 가장 가까운 안이 틀린 근거로 탈락했습니다.
…
- **재조회가 안 됨:** "조회 버튼을 누르면 URL을 바꾸고, URL이 바뀌면 API를 부른다"는 규칙대로면, 같은 조건으로
  조회를 다시 눌러도 URL이 그대로라 API가 불리지 않습니다. as-is는 GET submit이라 누를 때마다 다시 조회합니다.
```

핵심 지적 두 건 모두 타당했습니다. 대안 비교 표에 적은 sessionStorage 관련 설명은 1라운드 수정 때 잘못 기입한 사실 오류였고, 동일 조건 재조회 시 상태가 바뀌지 않아 API 요청이 나가지 않는 문제는 v2의 URL 동기화 규칙이 만든 실제 설계 결함이었습니다. 신규 주문 확인을 위해 조회 버튼을 반복 클릭하는 운영 업무 특성상 치명적인 누락이었습니다. 그 밖에도 주요 경계 조건 지적이 이어졌습니다.

- as-is 조건식 `(t - f) / 86400000 > 92`는 날짜 차이 92일까지 허용하지만, v2에 적은 92일 허용 및 93일 400 반환 문구를 양 끝 포함 일수로 해석해 구현하면 기존 동작과 하루 차이가 발생합니다. 시작일과 종료일 역전이나 빈 값 처리 규칙도 빠져 있었습니다.
- v2는 클라이언트가 `size=20` 파라미터를 전달하도록 정의했는데, 서버 상한선이 명시되지 않아 일반 사용자가 `size=100000` 요청 한 번으로 MANAGER 전용 엑셀 다운로드 제한을 우회할 수 있다는 지적이 나왔습니다.
- as-is는 서버 세션을 쓰므로 상단 메뉴로 재진입해도 검색 조건이 유지되지만, v2의 URL 방식은 브라우저 뒤로가기 시에만 복원된다는 동작 차이도 짚어냈습니다.

`structural`이 1라운드에서 DECLINE으로 종결한 영문 제목 Nit을 다시 제기했으나, 이미 종결된(settled) 항목은 재개방하지 않는 스킬 규칙에 따라 건너뛰었습니다. 2라운드 분류 결과는 PROPOSE FIX 14건, DECLINE 4건이었고 CONTEST나 ESCALATE 항목은 없었습니다.

*[그림] 2라운드 지적 18건과 분류 결과입니다. 하단 요약 상자는 보고서 원문 집계를 그대로 옮겼습니다.*

### 수렴 전 2라운드 종료와 문서 분량 40행에서 91행 증가

`egm-review-loop`의 공식 종료 기준은 미해결 Blocker와 Major가 없는 무결점 라운드 2회 연속 통과이며 최대 상한은 5라운드입니다. 새 리뷰어가 같은 문서에서 다른 각도의 빈틈을 추가로 찾을 수 있어 1회 통과만으로는 종료하지 않습니다. 이번 실험은 사전 계획대로 2라운드에서 종료했으며 두 라운드 모두 Major가 남아 종료 조건에는 도달하지 못했습니다. 2라운드 수정 14건을 반영한 v3는 추가 리뷰를 거치지 않은 상태입니다.

*실행 결과*

```
== sizes
      40    1454 …/review/versions/spec-v1.md
      70    3464 …/review/versions/spec-v2.md
      91    4888 …/review/versions/spec-v3.md
== v1 -> v3
 1 file changed, 69 insertions(+), 18 deletions(-)
== H2 sections
v1: 6
v2: 9
v3: 11
```

두 라운드를 거치며 명세는 40행에서 91행으로, 섹션은 6개에서 11개로 늘었습니다. 추가된 절은 대안 비교, 위험과 완화, 오류 및 예외 처리, as-is 대비 변경점 등 구현에 필요한 내용이었으나 초기의 1쪽짜리 간결한 명세 형태는 유지하기 어렵습니다. EGM 공식 FAQ 역시 설계 문서가 리뷰 병목이 될 수 있음을 인정하며 핵심 변경 작업에만 선별 적용하라고 안내합니다.

### 서브에이전트 컨텍스트 격리 범위와 일반 실행의 한계

네 리뷰어 모두 부모 대화의 표지 단어를 `UNKNOWN`으로 답해 이전 대화 내역이 차단되었음을 확인했습니다. 그러나 네 명 모두 `instruction_files=yes "# OSS Finder"`라고 응답해 CLAUDE.md가 참조하는 프로젝트 AGENTS.md 내용은 전달된 것으로 나타났습니다. 일반 서브에이전트는 부모 대화 기록을 받지 않더라도 기본 프로젝트 지침 파일은 자동으로 로드하기 때문입니다.

EGM 공식 문서도 이 한계를 다루고 있습니다. Claude Code 전용 어댑터는 `omitClaudeMd: true` 설정으로 지침 파일을 제외하며 이를 위해 Claude Code 2.1.271 이상을 요구합니다. `docs/harnesses.md`에는 Codex CLI와 Antigravity CLI에서 AGENTS.md가 리뷰어에게 전달되는 이슈 #237도 기록되어 있습니다. 이번 검증처럼 플러그인 설치 없이 일반 서브에이전트로만 실행하면 해당 차단 설정이 적용되지 않습니다. `docs/claude.md`가 밝히듯 이 구조는 컨텍스트와 허용 도구의 격리일 뿐 파일시스템 샌드박스가 아니므로 리뷰어가 접근 가능한 로컬 파일은 열람할 수 있습니다. 이번 실험에서는 프롬프트로 지정 파일 4개만 읽도록 제한해 `structural`로부터 지정 파일 외 미열람 확인을 받았으나, 일반 서브에이전트에는 쓰기 도구까지 열려 있어 플러그인의 도구 제한 없이는 프롬프트 지시에만 의존하게 됩니다.

### 소요 시간과 토큰 집계

| 단계 | 소요 시간 | 비고 |
| --- | --- | --- |
| 1라운드 Goldfish 2명 | 2분 11초 | 개별 67초, 90초, 토큰 54,991 + 57,845, 지적 17건 |
| 1라운드 정리와 수정, Elephant | 2분 27초 | 보고서 작성, 15건 반영, v2 70행 |
| 2라운드 Goldfish 2명 | 4분 15초 | 개별 200초, 90초, 토큰 71,350 + 59,582, 지적 18건 |
| 2라운드 정리와 수정, Elephant | 2분 26초 | 보고서 작성, 14건 반영, v3 91행 |
| 합계 | 11분 19초 | 리뷰어 토큰 총 243,768개, 사용자 결정 단계는 에이전트가 대행 |

소요 시간은 `logs/10-timeline.txt` 타임스탬프 기준이며 토큰은 서브에이전트 반환값으로 집계했습니다. 부모 세션인 Elephant 측 소비 토큰은 별도 측정 수단이 없어 제외했습니다. 실제 업무에서 사람이 보고서를 읽고 항목별 반영 여부를 직접 판단하면 정리 단계 소요 시간은 이보다 늘어납니다.

## 문서와 코드로 확인한 플러그인 설치 및 5단계 전체 리뷰

### 플러그인 전체 설치 절차와 headless 권한 설정, 미실행

README에 안내된 설치 명령입니다. Claude Code에 설치한 뒤 새 세션을 열고 `/egm:egm-review` 형태로 호출합니다.

```
# Claude Code
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm

# Codex CLI
codex plugin marketplace add google/elephant-goldfish-model
codex plugin add egm@egm

# Antigravity CLI
agy plugin install https://github.com/google/elephant-goldfish-model
```

문서에 따르면 스킬 실행 중 `agents/`와 `resources/document_standards/`를 참조하므로 개별 스킬 파일만 복사해서는 동작하지 않으며 플러그인 전체를 설치해야 합니다. 페르소나와 문서 기준은 프로젝트 외부 플러그인 캐시에 위치하므로 headless 모드 실행 시에는 플러그인의 `agents/`, `docs/`, `resources/`, `skills/` 네 경로에만 `Read(...)` 권한을 부여해야 합니다. `--add-dir` 플래그는 쓰기 권한까지 허용하므로 사용하지 말라고 경고합니다. 리뷰 보고서는 기본 작업 폴더에 생성되며 프롬프트나 CLAUDE.md에 `EGM artifact directory: .dev/docs` 줄을 추가해 저장 경로를 변경할 수 있습니다.

### /egm-review의 5~9단계 구성

앞서 실행한 리뷰 루프는 전체 리뷰의 하위 절차입니다. `/egm-review`는 다섯 단계를 순차 실행하며 선행 기획 단계에 이어 번호가 5단계부터 시작합니다.

| 단계 | 리뷰어 | 검토 범위 | 보고서 |
| --- | --- | --- | --- |
| 5 첫 Zoom Out | `zoom_out`, `inventive_catalyst`(TRIZ) | 문서 전체 + 참조 자료 | `zoom_out_report.md` |
| 6 이해도 시험 | `comprehension` | 문서 단독, 참조 자료 제외 | `comprehension_report.md` |
| 7 비평 | `design_critic`, `structural`, `style` | 기능 범위 | `critic_report.md` |
| 8 중간 Zoom Out | `zoom_out` | 문서 전체 + 5단계 보고서 | `intermediate_zoom_out_report.md` |
| 9 구현 준비도 | `implementation_readiness`, `codebase_details`, `style` | 구현 범위 | `implementation_readiness_report.md` |

기능 범위와 구현 범위는 `## Implementation Plan`(또는 `## Implementation Steps` 등 동의어) 제목을 경계로 나뉩니다. 6단계 리뷰어는 참조 자료 없이 문서를 자신의 문장으로 먼저 요약한 뒤 지적 사항을 작성해 문서 자체의 독립 이해도를 검증합니다. 7단계와 9단계는 내부적으로 `egm-review-loop`와 `egm-resolve` 결정 창을 호출합니다. 실행 모드는 단계마다 멈추는 interactive, 중단 없이 `consolidated_review_report.md` 하나로 묶는 통합 모드, 기능 명세 구간인 5~8단계 단독 실행, 구현 계획 구간인 9단계 단독 실행 네 가지를 지원합니다. 호스트에 서브에이전트 도구가 없으면 동일 컨텍스트 리뷰는 Goldfish 리뷰로 인정하지 않는다는 안내와 함께 즉시 중단됩니다.

### 브레인스토밍, 초안 작성, 코드 괴리 점검 스킬

`/egm-brainstorm`은 아이디어를 구체화한 뒤 다각도의 Goldfish 검토를 거쳐 `concepts_brief.md`를 생성하고, `/egm-draft`는 이 브리프를 바탕으로 섹션별 사용자 확인을 받으며 `design_draft.md`를 작성합니다. `/egm-drift-report`는 `docs/designs/` 내 승인 명세와 현재 코드의 불일치 지점을 주간 단위로 점검할 때 쓰며, `/egm-bootstrap`은 기존 코드베이스의 README를 하위 폴더부터 역산해 채우고 `/egm-lite`는 소규모 수정 및 버그 패치용 5단계 경량 절차를 제공합니다.

`TESTING.md` 기록 기준 Claude Code 2.1.308, Codex 0.163.0, Antigravity CLI 1.4.5에서 brainstorm, draft, review 시나리오 통과가 확인되었으며 Claude Code의 review는 패치 반영 후 통과했습니다. Claude Cowork와 ChatGPT Work 환경은 클라우드 검증 미완료 상태입니다.

## Plannotator, Impeccable critique와의 리뷰 시점 및 격리 비교

기존 Fieldbook에서 검증한 두 리뷰 도구와 핵심 차이를 대조했습니다.

|  | Plannotator | Impeccable critique | EGM |
| --- | --- | --- | --- |
| 비교 항목 | 에이전트 계획, 코드 diff, 파일 | 구현 완료된 화면 | 구현 전 설계 명세 |
| 검토 주체 | 사람이 브라우저에서 줄 단위 주석 작성 | 격리된 LLM 서브에이전트(A)와 규칙 탐지기(B) 상호 분리 실행 | 무맥락 Goldfish 서브에이전트 다수 검토, Elephant 분류, 사람 최종 결정 |
| 결과 전달 경로 | 훅 결정 JSON 및 stdout 마크다운으로 에이전트에 반환 | critique 기록을 후속 polish 스킬이 참조 | `goldfish_review_report.md` 작성 후 명세 본문 수정 |
| 피드백 수용 규칙 | 코드 리뷰 피드백을 미검증 입력으로 간주해 Confirmed, Partly, Not a bug, Intended로 판정하도록 지시 | 서브에이전트 미지원 시 보고서 첫 줄에 `DEGRADED` 표기 후 계속 진행 | 리뷰어가 열람 가능한 근거가 있어야만 반박 허용, 서브에이전트 미지원 시 즉시 중단 |
| 구성 규모와 비용 | 바이너리 241MB | 지침 약 825줄, A 서브에이전트 3분 29초 소요 | 마크다운 전용, 이번 2라운드 기준 11분 19초 및 리뷰어 토큰 24만 개 소비 |
| 외부 네트워크 요청 | 기본 사용 집계 ping 및 버전 확인 수행, 환경변수로 비활성화 가능 | 설치 시 텔레메트리 여부 질의, 기본값 yes | 플러그인 자체 외부 요청 없음(문서 기준), 모델 API 호출은 호스트 에이전트가 수행 |

세 도구는 투입 시점이 뚜렷이 갈립니다. EGM은 코드 작성 전 설계 문서를, Plannotator는 구현 계획과 diff를, Impeccable은 완성된 UI 화면을 검증합니다. 리뷰어 컨텍스트 격리 원칙은 EGM과 Impeccable critique가 공유하지만 서브에이전트를 띄울 수 없을 때 Impeccable은 경고 표기 후 진행하는 반면 EGM은 실행을 멈춥니다. 리뷰어 지적을 무조건 수용하지 않도록 견제하는 장치는 Plannotator의 4단계 판정 지시와 EGM의 CONTEST 근거 규칙이 유사합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 사전 맥락이 없는 리뷰어가 명세와 as-is 코드를 직접 대조해 누락을 찾아냈습니다. 심어 둔 빈틈 3개가 1라운드에서 모두 검출되었고 명세 행 번호와 JSP 행 번호가 정확히 인용되었습니다.
- 라운드마다 새 리뷰어 인스턴스를 띄우므로 이전 라운드 수정 문장에 유입된 신규 오류까지 포착했습니다. sessionStorage 사실 오류와 동일 조건 재조회 먹통 버그가 2라운드에서 걸러졌습니다.
- `egm-resolve` 규칙이 작성 에이전트의 자기 방어를 차단합니다. 리뷰어도 읽을 수 있는 문서 근거가 있어야만 반박할 수 있으며 원래 의도했다는 변명이나 심각도 하향 조정이 금지됩니다.
- 종결된 항목 목록을 다음 라운드로 전달해 이미 거절한 Nit이 재차 보고되어도 중복 논의를 건너뜁니다.
- 런타임 전체가 마크다운 문서로만 구성되어 동작 지침을 투명하게 감사할 수 있으며 설치 스크립트나 훅, 텔레메트리가 없습니다.

### 아쉬운 점과 한계

- 지적 건수가 많고 문서가 빠르게 비대해집니다. 40행 명세에서 두 라운드 만에 지적 35건이 나와 91행으로 불어났으므로 수용 범위를 제어할 담당자가 필수입니다.
- 종료 조건 충족 비용이 큽니다. 무결점 라운드 2회 연속 통과가 기준인데 두 라운드 모두 Major가 남았고 라운드당 2~4분과 리뷰어 토큰 11~13만 개가 소모됩니다.
- 사용자 개입 지점이 잦습니다. 리뷰 루프 초기 설정과 `egm-resolve` 결정 창에 더해 전체 리뷰에서는 단계마다 확인을 거치며, 이번 실험에서는 에이전트가 응답을 대행해 실제 의사결정 피로도는 측정하지 못했습니다.
- 검토 정확도가 참조 자료 범위에 좌우됩니다. JSP 파일 하나만 제공하자 서버 동작은 JSP 주석으로만 추정 가능하다는 한계가 지적되었으므로 경계값과 정렬 검증까지 확정하려면 백엔드 Action과 SQL 코드를 함께 넘겨야 합니다.
- 컨텍스트 격리 수준이 호스트 환경과 설치 방식에 의존합니다. 플러그인 정식 설치 없이 일반 서브에이전트로 실행하면 프로젝트 기본 지침 파일이 리뷰어에게 노출됩니다.

> **주의: 설치 및 사용 주의사항: 파일시스템 비격리와 프로젝트 지침 노출**
>
> `docs/claude.md`에 명시된 대로 Goldfish는 부모 대화 기록만 받지 않을 뿐 로컬 파일시스템 접근 권한은 그대로 유지합니다. 플러그인 설치 없이 일반 서브에이전트로 대체 실행하면 프로젝트의 CLAUDE.md와 AGENTS.md가 리뷰어 컨텍스트에 주입되고 쓰기 도구 제한도 풀립니다. 사내 명세를 검토할 때는 `docs/privacy.md` 권고대로 참조 자료 `GoldfishContext`에 최소 파일만 지정하고, headless 실행 시에는 `--add-dir` 대신 플러그인 하위 폴더 네 곳에만 읽기 권한을 부여해야 합니다.

## 실무 적용 시나리오

### 레거시 화면 이관 명세와 as-is 코드 대조 검증, 직접 확인

명세에 기존 화면 소스 경로를 연결하고 해당 파일을 참조 자료로 Goldfish에 전달하는 방식입니다. 권한 분기, 서버 측 기간 검증, 세션 상태 복원처럼 기존과 동일하게 처리한다는 문구 뒤에 가려지기 쉬운 세부 동작이 1라운드에서 바로 드러났습니다. 실무 적용 시에는 화면 JSP뿐 아니라 서버 Action과 쿼리 파일까지 함께 묶어 주는 편이 정확합니다.

### 팀 공통 현대화 체크리스트의 문서 기준 연결, 아이디어

`egm-review-loop`는 기준 이름에 슬래시(`/`)가 포함되면 해당 경로의 마크다운 파일을 심사 기준으로 읽습니다. 권한 제어, 출력 이스케이프, 날짜 경계값, 목록 상태 복원, 레거시 URL 호환 같은 팀 상시 점검표를 별도 기준 파일로 만들어 연결할 수 있으며 실제 실행은 거치지 않았습니다.

### 동료 설계 리뷰 전 사전 결함 제거 단계로 배치, 아이디어

Goldfish 루프로 명세 누락과 모순을 먼저 정리한 뒤 동료 개발자는 Plannotator 같은 도구로 핵심 아키텍처 트레이드오프 결정에만 집중하는 구성입니다. EGM 공식 문서 역시 Goldfish 검증이 사람의 동료 리뷰를 대체하지 않으므로 승인된 문서는 PR로 팀에 공유하라고 안내합니다.

### 승인 명세와 운영 코드 간 괴리 주기 점검, 문서 기준 미실행

확정된 명세를 `docs/designs/` 디렉터리에 모아 두고 `/egm-drift-report docs/designs/` 명령을 주기적으로 실행해 문서와 실제 구현 코드가 어긋난 지점을 보고받는 흐름입니다. 명세를 갱신할지 코드를 고칠지는 담당자가 결정합니다.

## 도입 판단과 권장 대상

EGM은 리뷰어에게 작성 대화를 전달하지 않는다는 단일 원칙으로 동작합니다. 이 격리 규칙만으로 40행 명세에 심어 둔 빈틈 세 개가 1라운드에 전량 검출되었고 수정 과정에서 추가된 설계 오류까지 2라운드에서 포착되었습니다. 반면 지적 건수와 토큰 소모가 적지 않고 문서 분량이 빠르게 늘어나므로, 단순 작업보다는 as-is 동작 보존이 중요한 레거시 화면 이관이나 핵심 기능 명세에 선별 도입하기를 권합니다. `omitClaudeMd` 적용과 읽기 전용 도구 제한을 온전히 보장받으려면 전용 플러그인으로 정식 설치해 사용해야 합니다.

첫 도입 시에는 새 명세를 처음부터 작성하기보다 기존 설계 문서 한 편을 대상으로 리뷰 루프만 먼저 실행해 보는 방법이 효율적입니다.

```
# Claude Code에 플러그인 설치 후 새 세션에서
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
/egm:egm-review docs/designs/order-search-migration.md
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Git 2.54.0 (Apple). Orca 내부 Claude Code 에이전트인 Opus 5.5가 Elephant, 동일 세션의 일반 서브에이전트가 Goldfish 역할 수행. 캡처는 Playwright 1.63.0(uv, headless Chromium) 사용 |
| 필요한 것 | 서브에이전트 호출을 지원하는 코딩 에이전트(Claude Code, Codex, Antigravity 등), 계정과 API 키는 호스트 에이전트 설정만 사용 |
| 실행 결과 | 부분 성공. `egm-review-loop`와 `egm-resolve` 지침에 따라 Goldfish 2명 × 2라운드 실행 완료, 수렴 전 2라운드에서 계획 종료. 플러그인 설치 및 전체 `/egm-review`, brainstorm, draft, drift-report, bootstrap, lite는 문서로 분석 |
| 설치 및 첫 실행 소요 시간 | 얕은 클론 0.9초, 별도 설치 없음, 리뷰 루프 2라운드 총 11분 19초 |
| 라이선스 및 스타 | Apache-2.0, 스타 24,316개, 포크 1,799개 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/elephant-goldfish-model` (5.9MB, `--depth 1`, d306fb1), 작업 폴더 `~/Desktop/Dev/OSS/work/elephant-goldfish-model` |
| 폴더 밖에 남은 것 | uv 캐시(playwright 1.63.0)와 기존 Chromium이 든 `~/Library/Caches/ms-playwright` 외 추가 파일 없음. `~/.claude`는 변경하지 않았으며 egm 플러그인도 미설치 상태 유지 |
| 띄운 서버 | 없음, 배정 포트 5720~5729 미사용 |
| 이미지 출처 | `official-hero-light.png`는 공식 사이트 스크린샷인 [레포 site/screenshots/hero-light.png](https://github.com/google/elephant-goldfish-model/blob/main/site/screenshots/hero-light.png) Apache-2.0 원본이며 다크 테마 영상 포스터는 제외했습니다. 나머지 그림은 작업 파일을 렌더링해 직접 캡처했으며 전체 목록은 `work/elephant-goldfish-model/image-sources.txt`에 기록했습니다 |

```
# 0. 준비
git clone --depth 1 https://github.com/google/elephant-goldfish-model repos/elephant-goldfish-model
gh api repos/google/elephant-goldfish-model                  # 스타, 라이선스, 생성일
wc -lc skills/*/SKILL.md agents/*.md resources/...           # logs/03-plugin-inventory.txt
find skills agents resources .claude-plugin -type f ! -name '*.md' ...   # logs/04-install-scan.txt

# 1. 예제 (합성)
sample/legacy/orderSearch.jsp                                 # as-is, 54행
sample/docs/designs/order-search-migration.md                 # 명세 v1, 40행
notes/planted.md                                              # 심은 빈틈 3개, 리뷰어에게 주지 않음

# 2. 1라운드: Agent(general-purpose) 2개를 한 번에, 페르소나 파일부터 읽게 함
#    egm-design + feature-spec-standard, egm-structural + feature-spec-standard, GoldfishContext = orderSearch.jsp
sample/review/round1/raw-egm-design.md, raw-egm-structural.md # 리뷰어 출력 그대로
sample/review/round1/goldfish_review_report.md                # egm-resolve 형식, auto accept(대리 결정)
sample/review/versions/spec-v2.md                             # 70행

# 3. 2라운드: 새 Agent 2개, 같은 설정, lines 1-70
sample/review/round2/raw-*.md, goldfish_review_report.md
sample/review/versions/spec-v3.md                             # 91행, 리뷰받지 않음

# 4. 기록과 캡처
logs/10-timeline.txt  logs/11-spec-size.txt  logs/12-summary.txt
python3 -I tools/render_board.py sample/review review-board.html
uv run --with playwright==1.63.0 python -I ../../tools/capture.py html review-board.html shots/board-round1.png --selector "#round1"
```
