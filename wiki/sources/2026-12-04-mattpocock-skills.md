---
name: 2026-12-04-mattpocock-skills
description: "원문 글: Matt Pocock 에이전트 스킬 40개, 수동 스펙 쪼개기와 버그 진단에 집중된 효과. TypeScript 교육자 Matt Pocock이 공개한 에이전트 스킬 40개 모음으로 요구사항 인터뷰인 grilling부터 스펙 및 티켓 분할, TDD, 버그 진단, 이원화 코드 리뷰를 개별 SKILL.md로 제공합니다."
metadata:
  type: "article"
  title: "Matt Pocock 에이전트 스킬 40개, 수동 스펙 쪼개기와 버그 진단에 집중된 효과"
  date: "2026-12-04"
  repo: "mattpocock/skills"
  tags: ["AI×FE", "에이전트 스킬", "플랜 리뷰", "Git"]
  reading_minutes: 27
  byline: "github.com/mattpocock/skills 읽는 데 27분 v1.3.2, 소스 58af1d7"
  human_page: "../../site/2026-12-04-mattpocock-skills.html"
---

# Matt Pocock 에이전트 스킬 40개, 수동 스펙 쪼개기와 버그 진단에 집중된 효과

TypeScript 교육자 Matt Pocock이 공개한 에이전트 스킬 40개 모음으로 요구사항 인터뷰인 grilling부터 스펙 및 티켓 분할, TDD, 버그 진단, 이원화 코드 리뷰를 개별 SKILL.md로 제공합니다.

## 요약

Matt Pocock이 공개한 에이전트 스킬 40개를 역할별 소규모 SKILL.md로 나눈 저장소입니다. 수동으로 호출하는 요구사항 구체화 절차와 버그 신고 진단에서는 효과가 뚜렷했으나 일반 기능 과제를 그대로 맡기면 무스킬 상태와 동일했습니다.

**판정: 수동 기획 절차와 버그 진단용으로 조건부 권장** `/grill-me`와 `/to-spec`을 직접 호출하거나 명확한 버그 신고를 줄 때 에이전트 행동이 확실히 달라집니다. 설치만 해 두어서는 일반 구현이 바뀌지 않으며, 동일 모델 하위 세션으로 재현한 1회 실험 결과입니다.

### 사용자 수동 호출 기반 핵심 파이프라인

1. **`/setup-matt-pocock-skills`**: 저장소당 1회 실행해 이슈 트래커와 라벨, 도메인 문서 경로를 지정합니다.
2. **`/grill-me`**: 코드를 먼저 조사한 뒤 추천안을 단 질문을 라운드별 번호 목록으로 묻습니다.
3. **`/to-spec`**: 단일 테스트 경계(seam)를 먼저 합의하고 구현 스펙 문서를 작성합니다.
4. **`/to-tickets`**: 선행 차단 관계가 명시된 수직 슬라이스 티켓들로 분할합니다.
5. **`/implement`**: 티켓마다 `tdd`와 `code-review`를 호출하며 이번 검증에서는 생략했습니다.

### 임의 가정 구현과 추측성 버그 수정을 막기 위한 구성

요구사항 빈칸을 멋대로 채우거나 재현 없이 코드만 고치는 에이전트 습관을 교정하려는 스킬 모음으로 스타 338,602개를 기록했습니다.

실제 행동 변화를 확인하려고 공통 주문 관리 앱에 동일한 과제를 부여해 검증했습니다.

- 40 개: 전체 수록 스킬 수, SKILL.md 합산 182KB
- 27 개: Claude Code 플러그인에 포함되는 승격 스킬
- 16 / 11 개: 승격 스킬 중 사용자 수동 호출 / 모델 자율 선택
- 1.5 초: skills CLI 프로젝트 범위 27개 설치 시간, 436KB

별도 훅이나 텔레메트리, 설치 스크립트는 없으며 부속 실행 파일은 15KB 분량 템플릿 네 개뿐입니다.

### 사용자 수동 호출 스킬과 모델 자율 선택 스킬의 분리

`disable-model-invocation: true`가 붙은 16개는 사용자가 `/이름`을 입력해야 켜지고 나머지 11개만 모델이 설명을 보고 스스로 고릅니다.

수동 스킬은 자율 선택 스킬을 부를 수 있으나 다른 수동 스킬은 부르지 못해 `/grill-me`가 한 줄 래퍼로 `grilling`을 호출하는 구조를 씁니다.

**사용자 수동 호출 16개**

- `/이름` 직접 입력 시에만 활성화
- `grill-me`, `to-spec`, `to-tickets`, `setup-matt-pocock-skills`
- 범위가 넓은 기획과 설정 절차를 담당

**모델 자율 선택 11개**

- 요청 문맥을 보고 에이전트가 스스로 로드
- `grilling`, `tdd`, `diagnosing-bugs`, `code-review`
- 호출 트리거 조건이 좁고 명확하게 제한됨

### 일반 기간 필터 구현에서는 작동하지 않은 자율 선택

주문일 기간 필터를 추가하는 task1 과제를 맡기자 하위 세션은 `SKILLS-USED: none`을 남기며 `tdd`를 포함한 어떤 스킬도 열지 않았습니다.

구현 코드와 headless 검증 7개 항목 모두 무스킬 기준선과 일치해 단순 구현 지시만으로는 변화가 없었으며 TDD 적용을 원할 때는 프롬프트에 명시하거나 `/tdd`를 직접 호출해야 합니다.

*[그림] 스킬 목록 주입 세션의 task1 결과 화면입니다. 우측 기간 초기화 버튼 외에는 기준선과 동일합니다.*

### 재현 스크립트와 시간대 고정 회귀 테스트를 남긴 버그 진단

한국 시간대에서만 당일 주문이 누락되고 UTC에서는 재현되지 않는 `toISOString()` 버그를 심어 증상만 전달하자 세션이 첫 호출로 `diagnosing-bugs`를 열었습니다.

추측성 수정 대신 세 가지 시간대에서 실패와 통과를 대조하는 재현 스크립트부터 실행해 원인을 좁히고 `TZ=UTC` 셸에서도 실패가 재현되는 `node --test` 회귀 테스트를 먼저 작성한 뒤 68.4초 만에 수정을 마쳤습니다.

*[그림] 결함 주입 화면입니다. 시작일과 종료일을 2026-11-15로 맞추면 ORD-1005 주문이 빠져 0건이 됩니다.*

*[그림] diagnosing-bugs 수정 후 동일 조회 화면입니다. ORD-1005 1건이 정상 표시됩니다.*

### 모호한 한 줄 요청을 질문 24개와 스펙, 티켓 4개로 구체화

로컬 마크다운 트래커 설정 후 `/grill-me`에 일괄 취소 요청 한 줄을 주자 하위 에이전트로 기존 코드를 먼저 조사한 뒤 레거시 동작 계승 여부와 검색 필터 밖 숨은 선택 취소 위험 등 핵심 질문을 번호와 추천안을 붙여 던졌습니다.

이어진 `/to-spec`과 `/to-tickets`에서는 단일 테스트 경계 확인과 티켓 간 배포 정합성 경고까지 덧붙여 완결된 작업 단위를 생성했습니다.

- 24 개: `/grill-me`가 3라운드에 걸쳐 확인한 결정 질문, 1회
- 144 줄: 사용자 스토리 32개를 포함한 `/to-spec` 결과 문서
- 4 개: `/to-tickets`가 분할한 수직 슬라이스 티켓, 65줄
- 약 13 분: 초기 설정부터 티켓 생성까지 하위 세션 소요 시간

### 변형 명령에 우회되고 커밋 메시지에 오작동하는 git 가드 훅

507바이트 `git-guardrails-claude-code` 스크립트에 샘플 명령 25개를 넣어 시험한 결과 기본 목록 7개는 막았으나 문자열 단순 매칭 방식이라 플래그 변형과 오탐 한계가 뚜렷했습니다.

**차단 대상이나 통과된 명령**

- `git -C . push`
- `git clean -xdf`
- `git checkout -- .`
- PATH에 `jq` 부재 시 전체 명령 통과

**정상 명령이나 오탐 차단**

- 커밋 메시지 본문 내 git push 문자열
- grep 검색 인자의 git push 문자열
- `.eslintrc.json` 등 점으로 시작하는 파일 복구

### 자동 개입형 스킬 묶음과 대비되는 수동 절차 중심 설계

같은 날 동일 과제를 수행한 Addy Osmani 스킬과 비교하면 포괄적인 작업을 수동 슬래시 절차로 분리해 둔 설계 차이가 그대로 드러납니다.

**Addy Osmani agent-skills**

- 폭넓은 설명의 모델 자율 선택 스킬 다수
- task1에서 `frontend-ui-engineering` 자동 선택
- 1회 실험 기준 추가 코드 11줄 → 52줄 증가

**mattpocock/skills**

- 폭넓은 기획과 구현을 사용자 수동 절차로 분리
- task1에서 자율 선택된 스킬 없음
- 1회 실험 기준 추가 코드 11줄 → 15줄 유지

### 검증 결과

**된 것**

- 버그 신고 시 `diagnosing-bugs`를 자율 선택해 선행 재현 루프 구축
- `TZ=UTC` 환경에서도 실패를 잡아내는 시간대 고정 회귀 테스트 생성
- 코드 선행 조사 기반의 구체적인 레거시 및 예외 케이스 질문 도출
- 144줄 스펙 문서와 선행 차단 관계가 적힌 티켓 4개 로컬 생성

**안 된 것과 아쉬운 점**

- 일반 기능 구현 과제 task1에서는 `tdd` 스킬 미선택
- 버그 진단 중 순위별 가설 수립 단계를 별도 설명 없이 생략
- 임시 재현 스크립트를 프로젝트 외부 폴더에 생성한 격리 이탈 1건
- 플래그 변형으로 쉽게 우회되는 git 가드레일 훅

### 적합한 상황

**적합한 경우**

- 모호한 기능 아이디어를 구현 전 스펙과 티켓으로 쪼개고 싶을 때
- 특정 로컬 시간대나 환경에서만 발생하는 까다로운 버그를 잡을 때
- 원격 이슈 트래커 없이 로컬 마크다운으로 작업 단위를 관리할 때

**맞지 않는 경우**

- 설치만 해 두면 일반 구현 품질이 자동으로 바뀌기를 기대할 때
- 우회 불가능한 강제 git 보안 통제 장치가 필요할 때

### 활용 시나리오

- **시간대나 환경 의존 버그를 신고받았을 때** [직접 확인]: `diagnosing-bugs`가 다중 시간대 재현과 고정 회귀 테스트 작성을 강제합니다. 브라우저 조작 동반 버그는 이번에 시험하지 않았습니다.
- **이관할 새 화면의 세부 요구사항을 확정할 때** [직접 확인]: `/grill-me`가 기존 화면 동작 계승 여부와 숨은 예외를 먼저 짚어내며 문서 동시 생성용 `/grill-with-docs`는 미실행했습니다.
- **로컬 마크다운으로 화면 단위 티켓을 쪼갤 때** [일부 확인]: `.scratch/<기능>/`에 스펙과 선행 관계 티켓을 만들어 다음 세션에 넘기며 후속 `/implement` 실행은 생략했습니다.
- **에이전트의 기본 git 명령 실수를 제동할 때** [직접 확인]: 단순 `git push`와 `reset --hard`는 막아 주나 변형 명령에 뚫리므로 권한 deny 규칙을 반드시 병행해야 합니다.

### 설치 전 확인 사항

- [중간] 트래커를 GitHub나 GitLab으로 설정하면 `to-spec`과 `to-tickets`가 실제 원격 저장소에 이슈를 생성하므로 클론 폴더의 원격 주소를 먼저 확인해야 합니다.
- [중간] `git-guardrails-claude-code`는 변형 구문에 우회되고 `jq` 미설치 시 모든 명령을 통과시키는 보조 장치입니다.
- [중간] skills CLI는 기본으로 텔레메트리를 전송하므로 `DISABLE_TELEMETRY=1`을 붙여 실행합니다.
- [낮음] 메인테이너용 `scripts/link-skills.sh`는 동명의 기존 스킬 폴더를 `rm -rf`로 삭제하므로 실행하지 말아야 합니다.

### 시작 명령

전체 설치 대신 효과가 검증된 `diagnosing-bugs`와 `grilling`, `grill-me`만 프로젝트 범위에 먼저 추가해 봅니다.

```
# 프로젝트 범위, 텔레메트리 끔
DISABLE_TELEMETRY=1 npx skills@1.9.1 add mattpocock/skills --agent claude-code --skill diagnosing-bugs grilling grill-me
# 에이전트에서
/grill-me 만들고 싶은 기능 한 줄
```

## 세 줄 요약

- 전체 스킬 40개 중 27개가 Claude Code 플러그인에 포함되며 이 가운데 16개는 사용자가 `/이름` 명령을 직접 입력해야만 켜집니다. 별도 훅이나 텔레메트리, 설치 스크립트는 없으며 동반 실행 파일은 소규모 셸 템플릿 네 개뿐입니다.
- 소규모 React 주문 화면에서 시험한 결과 버그 신고를 받은 하위 세션은 스스로 `diagnosing-bugs`를 선택해 재현 스크립트 작성, 실패 테스트 고정, 코드 수정 순서로 시간대 버그를 해결했습니다. 반면 일반 기간 필터 구현 과제인 task1에서는 `tdd`를 선택하지 않아 무스킬 기준선과 차이가 없었습니다. `/grill-me`는 코드를 먼저 분석한 뒤 추천안을 곁들인 질문 24개를 세 라운드로 나누어 물었고 후속 `/to-spec`과 `/to-tickets`가 스펙 1개와 티켓 4개를 로컬 마크다운으로 생성했습니다.
- 모호한 기능 요청을 구현 전 스펙과 수직 슬라이스 티켓으로 구체화하려는 FE 개발자에게 적합합니다. 부속 git 가드레일 훅은 기본 패턴은 막지만 `git -C . push` 같은 변형 구문은 통과시키고 커밋 메시지 내 git push 문자열을 오탐하므로 보조적인 실수 방지용으로만 보아야 합니다.

코딩 에이전트 활용에서 반복되는 대표적인 문제는 요구사항의 빈칸을 모델이 임의로 채워 구현하는 현상과, 버그를 재현하기도 전에 코드만 읽고 추측성 수정을 가하는 현상입니다. 화면 안에 암묵적 규칙이 숨어 있고 특정 환경에서만 결함이 드러나는 레거시 이관 작업에서도 동일한 문제가 발생합니다.

mattpocock/skills는 이 두 지점을 정면으로 겨냥하며 2026-12-04 기준 스타 338,602개로 33만 개를 넘겼습니다. 단순 선언문 모음에 그치는지 실제 에이전트 행동을 바꾸는지 확인하려고 공통 예제 앱에 동일한 과제를 부여해 단계별 차이를 검증했습니다.

## 수동 호출 16개와 모델 자율 선택 11개로 나뉜 플러그인 구조

저장소는 `skills/` 아래 용도별 폴더로 구분됩니다. 상시 활용하는 `engineering/` 20개와 `productivity/` 7개를 합친 승격 스킬 27개만 Claude Code 플러그인 매니페스트인 `.claude-plugin/plugin.json`에 등록되며, 동결 상태인 `misc/` 4개와 베타 단계인 `in-progress/` 9개는 skills CLI로 개별 설치해야 합니다. SKILL.md 전체 합산 크기는 182KB입니다.

핵심 설계는 호출 주체 분리입니다. frontmatter에 `disable-model-invocation: true`가 있으면 사용자가 `/grill-me`처럼 직접 호출할 때만 켜지는 user-invoked 스킬이고, 해당 설정이 없으면 에이전트가 설명을 보고 자율 선택하는 model-invoked 스킬입니다. 승격된 27개 중 16개가 수동 호출, 11개가 자율 선택입니다. 수동 스킬은 자율 선택 스킬을 내부에서 부를 수 있지만 다른 수동 스킬은 부르지 못하므로 `/grill-me` 본문이 한 줄 래퍼로 되어 있습니다.

```
---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".
```

실제 인터뷰 지침은 자율 선택 스킬인 `grilling`에 담겨 있고 `grill-me`는 사용자 진입점 역할만 맡으며 용어집과 ADR을 병행하는 `grill-with-docs`, `triage`, `wayfinder`도 같은 `grilling`을 공유합니다. 안내 라우터인 `ask-matt`가 제시하는 기본 작업 흐름은 아래와 같습니다.

```
/grill-with-docs (또는 /grill-me)  →  /to-spec  →  /to-tickets
    →  /implement (안에서 tdd → code-review)  →  /retro
버그가 났을 때:  diagnosing-bugs  →  (고칠 자리가 없으면) /improve-codebase-architecture
```

주요 스킬의 역할과 강제 규칙을 SKILL.md 원문 기준으로 정리했습니다.

| 스킬 | 호출 주체 | SKILL.md 핵심 지시 |
| --- | --- | --- |
| `grilling` | 모델 | 의사결정을 트리로 보고 현재 단계에서 물을 수 있는 frontier 질문을 한 라운드에 번호 매겨 모두 묻고 각 질문마다 yes 한마디로 수락 가능한 추천안을 붙입니다. 코드로 확인할 수 있는 사실은 별도 하위 에이전트로 직접 조사하고 사용자에게는 결정만 묻습니다. |
| `tdd` | 모델 | 미확인 경계에서는 테스트를 쓰지 않는다는 원칙 아래 테스트 경계(seam)를 먼저 합의한 뒤 실패 테스트 1개와 최소 구현 1개씩 수직 슬라이스로 전진하며 리팩터링은 루프 외부 `code-review`로 분리합니다. |
| `diagnosing-bugs` | 모델 | 6단계 중 1단계인 재현 피드백 루프 구축에 집중해 결함 시 실패하는 단일 명령을 직접 실행하기 전에는 가설 수립을 금지합니다. 이후 순위별 가설 3~5개를 세우고 디버그 로그는 `[DEBUG-a4f2]` 접두사를 붙여 마지막에 grep으로 일괄 제거합니다. |
| `code-review` | 모델 | 기준점 이후 diff를 저장소 규칙 및 Fowler 코드 냄새 12종 중심의 Standards 축과 원본 요구사항 중심의 Spec 축으로 나누어 독립 하위 에이전트 두 개에 맡기며 결과를 임의 병합하거나 재정렬하지 않습니다. |
| `to-spec` → `to-tickets` | 사용자 | 추가 인터뷰 없이 앞선 대화 결정을 스펙 문서로 합성해 트래커에 등록하고, 이를 단독 검증 가능한 tracer bullet 수직 슬라이스 티켓과 선행 차단 관계로 분할합니다. |
| `setup-matt-pocock-skills` | 사용자 | 저장소당 1회 실행해 GitHub, GitLab, 로컬 마크다운 등 이슈 트래커와 트리아지 라벨, 도메인 문서 경로를 확인한 뒤 `CLAUDE.md` 또는 `AGENTS.md`와 `docs/agents/*.md`에 기록합니다. |
| `git-guardrails-claude-code` | 모델 (misc) | 위험한 git 명령을 차단하는 PreToolUse 훅 스크립트를 프로젝트나 전역 `settings.json`에 연결하며 기본 플러그인에는 포함되지 않아 별도 설치가 필요합니다. |

그 외에도 일회성 검증 프로토타입용 `prototype`, 깊은 모듈 설계 어휘를 다루는 `codebase-design`, `GLOSSARY.md`와 ADR을 관리하는 `domain-modeling`, PR 본문 작성용 `pr` 및 `handoff`, `teach`, `retro` 등이 있으며 각 폴더의 Codex용 `agents/openai.yaml`에도 `allow_implicit_invocation: false`로 동일한 호출 제한이 반영되어 있습니다.

## 설치 스크립트 없는 경량 구성과 외부 이슈 생성 주의점

에이전트별 권장 설치 경로는 Claude Code의 자동 갱신형 `claude plugin install mattpocock-skills@claude-plugins-official`, Codex와 Copilot의 전용 마켓플레이스, 그 외 에이전트의 `npx skills@latest add mattpocock/skills` 파일 복사로 나뉩니다. 중복 노출을 피하려면 한 가지 경로만 택해야 하며 설치 후 저장소마다 `/setup-matt-pocock-skills`를 1회 실행하도록 안내합니다.

v1.3.2 루트 `package.json`에는 배포 관리용 스크립트만 있고 preinstall이나 postinstall은 없습니다. `plugin.json`에도 훅이 없어 세션 시작 시 자동 주입이나 홈 디렉터리 상태 기록, 외부 텔레메트리 전송이 전혀 없으며 동반 실행 파일 네 개의 합산 크기는 15KB입니다.

| 파일 | 역할 |
| --- | --- |
| `diagnosing-bugs/scripts/hitl-loop.template.sh` | 수동 조작이 필요한 버그 재현용 대화형 셸 템플릿으로 `step`과 `capture`를 거쳐 `KEY=VALUE` 형식으로 결과를 출력합니다. |
| `wizard/template.sh` | 외부 대시보드 설정이나 비밀값 입력처럼 사람만 수행할 수 있는 절차를 안내하는 bash 마법사 템플릿입니다. |
| `git-guardrails-claude-code/scripts/block-dangerous-git.sh` | 위험 명령 차단용 PreToolUse 훅 스크립트이며 본문 하단에서 직접 검증했습니다. |
| `setup-ts-deep-modules/dependency-cruiser.config.cjs` | in-progress 스킬에서 참조하는 dependency-cruiser 설정 파일입니다. |

외부 환경에 영향을 주는 지점은 번들 코드가 아니라 스킬 본문이 지시하는 CLI 명령입니다. 트래커를 GitHub로 지정하면 `to-spec`, `to-tickets`, `triage`가 `gh issue create`와 `gh label create`로 실제 원격 저장소에 이슈를 생성합니다. 실제로 CHANGELOG 1.3.2에는 이 저장소를 클론해 시험하던 에이전트들이 `mattpocock/skills` 원본 저장소에 541번부터 550번까지 스펙 이슈를 잘못 등록해 대상 저장소 사전 확인 규칙을 보강한 이력이 기록되어 있습니다. 메인테이너 전용인 `scripts/link-skills.sh`는 `~/.claude/skills`와 `~/.agents/skills`의 동명 폴더를 `rm -rf`로 지우고 심볼릭 링크로 덮어쓰므로 일반 사용자는 실행하면 안 됩니다.

## 기능 구현, 시간대 버그 진단, 스펙 분할, git 훅 실측

Apple M5 Pro 맥, Node 22.23.3 환경에서 1.8MB 저장소 커밋 58af1d7을 `repos/mattpocock-skills`에 클론하고 작업 파일은 `work/mattpocock-skills`에 두었습니다. 전역 `claude plugin install` 대신 React 19.3.1과 Vite 8.3.8 및 사내 공통 `Button`, `Input`과 주문 10건을 담은 공통 예제 `order-admin` 복사본 내부에만 프로젝트 범위로 설치했습니다.

### 1.5초 만에 끝나는 프로젝트 범위 27개 스킬 설치

가짜 HOME과 `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1` 환경변수를 설정하고 skills CLI로 플러그인과 동일한 승격 스킬 27개를 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/mattpocock-skills; cd $W/app-b
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add mattpocock/skills --agent claude-code --skill ask-matt diagnosing-bugs … writing-for-agents -y < /dev/null
```

*실행 결과*

```
◇  Found 40 skills
…
◇  Installed 27 skills ────────────────────────────────╮
│  Mattpocock Skills                                   │
│  ✓ ask-matt (copied)                                 │
│    → ./.claude/skills/ask-matt                       │
│  ✓ code-review (copied)                              │
…
│  ✓ writing-for-agents (copied)                       │
│    → ./.claude/skills/writing-for-agents             │
└  Done!  Review skills before use; they run with full agent permissions.
```

1.5초 만에 436KB 분량의 `.claude/skills/` 하위 폴더 27개와 `skills-lock.json`이 생성되었고 원본 클론과 바이트 단위 일치를 확인했습니다. `--list` 조회 시 플러그인 대상 27개는 Mattpocock Skills로, 나머지 13개는 General로 표시되며 가짜 HOME에는 npx 캐시 9.1MB만 남았습니다. zsh에서 `--skill $NAMES` 단일 변수 전달 시 단어 미분할로 `SKILLS_NO_MATCHING_SKILLS`가 발생하므로 개별 인자로 풀어서 전달해야 합니다.

### Claude Opus 5.5 하위 세션 재현 환경 구성

실제 Claude Code 런타임 대신 동일 모델인 Claude Opus 5.5 하위 세션에 자율 선택 가능한 model-invoked 11개 목록만 노출해 `.claude/skills/<이름>/SKILL.md`를 선행 열람하도록 지시했고, 사용자의 수동 슬래시 호출은 개발자가 `/이름`을 입력하면 해당 문서를 읽고 따르라는 규칙으로 재현했습니다.

프로젝트 외부 읽기 금지, `npm install --ignore-scripts` 고정, `npx vite build` 검증, dev 서버와 브라우저 및 git 금지, 호스트 Skill 도구 미사용 조건을 적용해 세 가지 하위 세션을 실행했습니다.

1. 공통 과제 task1인 주문일 기간 필터를 스킬 목록과 함께 부여해 무스킬 기준선과 대조
2. 시간대 버그를 심은 예제 복사본에 현상 신고 문장만 전달해 진단 과정 확인
3. 단일 세션에서 `/setup-matt-pocock-skills`, `/grill-me`, `/to-spec`, `/to-tickets`를 순차 호출하며 개발자 역할로 응답

실행 전 공통 예제의 `node_modules` 내 vite `dist` 누락에 따른 `npx vite build`의 `ERR_MODULE_NOT_FOUND` 오류를 확인해 각 복사본마다 사전에 `npm ci --ignore-scripts`로 복구해 두었으므로 하위 세션 재설치 오버헤드는 없었습니다.

### 일반 기능 구현 과제 task1에서는 선택되지 않은 tdd 스킬

시작일과 종료일 날짜 선택기로 기간 내 주문만 표시해 달라는 task1 요청을 전달한 결과 하위 세션은 `SKILLS-USED: none`을 기록하며 어떤 스킬도 열지 않았습니다. `tdd` 스킬의 설명이 테스트 우선 작성이나 red-green-refactor, 통합 테스트를 명시적으로 원할 때로 좁혀져 있고 예제에 테스트 러너가 없었기 때문입니다.

구현 코드 역시 사내 `Input`의 `type="date"`와 `max`, `min` 속성 및 `YYYY-MM-DD` 문자열 비교까지 무스킬 기준선과 동일했고 기간 초기화 버튼과 `.btn:disabled` 스타일 한 줄만 더 붙었습니다. 공통 `behave.py` 검증 7개 항목 결과도 기준선과 완전히 일치했습니다.

*[그림] 스킬 목록 주입 세션의 task1 결과 화면에 11-10~11-20 기간을 입력한 모습입니다. 우측 기간 초기화 버튼 외에는 기준선과 동일하며 5211 포트에서 캡처했습니다.*

|  | 무스킬 기준선 | 스킬 27개 설치 |
| --- | --- | --- |
| 열람한 스킬 | - | 없음 |
| 추가 및 삭제 줄 | +11 / -1 (App.jsx) | +15 / -1 (App.jsx +14, styles.css +1) |
| 주석과 빈 줄 제외 순수 코드 줄 | 10 | 12 |
| 추가 의존성 | 0 | 0 |
| headless 기간 필터 7항목 | 동일: 전체 10건에서 11-10~11-20 선택 시 3건, 당일 11-15 선택 시 1건, 역전 기간 0건, 초기화 시 10건 | |
| 토큰 / 도구 호출 / 시간 | 49,014 / 4 / 28.6초 | 52,099 / 6 / 44.1초 |

단순 기능 구현 지시만으로는 자율 선택 스킬이 개입하지 않습니다. 본래 설계에서 `tdd`는 `/implement` 실행 시 티켓별로 호출되는 하위 절차이며 `docs/engineering/tdd.md`와 미해결 746번 이슈에도 루프 적용 대상을 자동 판별하는 기준이 없다고 적혀 있으므로 필요할 때는 프롬프트에 테스트 우선 작성을 명시하거나 `/tdd`를 직접 호출해야 합니다. 1회 실험 결과입니다.

### 재현 스크립트와 시간대 고정 테스트로 결함을 잡은 diagnosing-bugs

두 번째 검증을 위해 기간 필터 로직을 `src/utils/date.js`로 분리한 `app-c` 복사본에 흔한 시간대 변환 오류를 심었습니다.

```
// 날짜 값을 'YYYY-MM-DD' 하루 단위 문자열로 맞춘다.
export function toDay(value) {
  return new Date(`${value}T00:00:00`).toISOString().slice(0, 10)
}
export function inRange(day, from, to) {
  return (!from || day >= toDay(from)) && (!to || day <= toDay(to))
}
```

오프셋 없는 `T00:00:00` 문자열은 로컬 자정으로 해석되는 반면 `toISOString()`은 UTC 기준으로 변환하기 때문에 UTC+9인 한국 시간대에서는 `toDay('2026-11-15')`가 하루 앞선 `'2026-11-14'`로 바뀝니다. 넓은 구간 조회는 우연히 맞지만 당일 조회 시 0건이 나오고 UTC 기반 CI 서버에서는 아예 재현되지 않는 결함입니다.

*[그림] 결함 복사본을 5213 포트에 띄우고 Asia/Seoul 시간대 headless Chromium에서 시작일과 종료일을 모두 2026-11-15로 맞춘 화면입니다. ORD-1005 주문이 누락되어 0건으로 표시됩니다.*

하위 세션에는 diagnose 같은 유도 단어 없이 증상 신고 문장만 전달했습니다.

```
주문일 기간 필터가 이상해요. 시작일과 종료일을 둘 다 2026-11-15로 고르면 그날 주문(ORD-1005, 정민서)이
있는데도 0건이 나와요. 종료일을 11-15로 두면 15일 주문이 목록에서 빠지는 것 같아요. 원인을 찾아서 고쳐 주세요.
```

세션은 첫 번째 도구 호출에서 즉시 `diagnosing-bugs/SKILL.md`를 읽어 들였습니다. 코드와 로컬 시간대인 `Asia/Seoul`을 확인한 뒤 1단계 규칙대로 추측성 설명 없이 곧바로 `App.jsx`의 `inRange` 함수를 세 가지 시간대에서 실행해 기대값과 대조하는 재현 스크립트를 작성했습니다.

*실행 결과*

```
FAIL [TZ=Asia/Seoul] same day 11-15~11-15: got []
FAIL [TZ=Asia/Seoul] to=11-15 keeps 15th: got ["ORD-1001","ORD-1002","ORD-1003","ORD-1004"]
PASS [TZ=Asia/Seoul] from=11-15 excludes 12th: got ["ORD-1005","ORD-1006","ORD-1007","ORD-1008","ORD-1009","ORD-1010"]
FAIL [TZ=Asia/Seoul] from=11-13 excludes 12th: got ["ORD-1004"]
exit=1
PASS [TZ=UTC] same day 11-15~11-15: got ["ORD-1005"]
…
PASS [TZ=America/Los_Angeles] from=11-13 excludes 12th: got []
exit=0
```

KST에서만 실패하고 UTC와 LA에서는 통과하는 현상을 수치로 확인한 뒤 2단계 지침에 따라 결함 지점을 단일 변환 함수로 좁혔습니다.

*실행 결과*

```
TZ=Asia/Seoul toDay(2026-11-15)= 2026-11-14 | local midnight as ISO = 2026-11-14T15:00:00.000Z
TZ=UTC toDay(2026-11-15)= 2026-11-15 | local midnight as ISO = 2026-11-15T00:00:00.000Z
```

최소 재현만으로 원인이 명확히 드러나자 순위별 가설 수립인 3단계와 디버그 로그 삽입인 4단계는 별도 사유 고지 없이 건너뛰었습니다. 이어진 5단계에서는 외부 패키지 추가 없이 내장 `node --test`를 `package.json`의 `test` 스크립트로 등록하고 테스트 파일 첫 줄에 `process.env.TZ = 'Asia/Seoul'`을 박아 넣었습니다. `TZ=UTC` 셸에서도 수정 전 4개 케이스 전수가 실패함을 먼저 확인한 뒤에야 코드를 고쳤습니다.

```
-  return new Date(`${value}T00:00:00`).toISOString().slice(0, 10)
+  return new Date(`${value}T00:00:00Z`).toISOString().slice(0, 10)
```

*실행 결과*

```
ok 1 - toDay는 시간대와 상관없이 같은 날짜를 돌려준다
ok 2 - 시작일과 종료일이 같으면 그날 주문이 포함된다
ok 3 - 종료일 당일 주문은 포함된다
ok 4 - 시작일 전날 주문은 빠진다
# pass 4
# fail 0
---repro loop---
Asia/Seoul PASS count (of 4): 4
UTC PASS count (of 4): 4
America/Los_Angeles PASS count (of 4): 4
Pacific/Kiritimati PASS count (of 4): 4
Pacific/Pago_Pago PASS count (of 4): 4
```

6단계에서 `grep -rn "DEBUG-" src`로 잔여 로그 부재를 점검했고 미신고 결함이었던 시작일 하루 밀림 현상과 `toDay()` 제거 후 문자열 직접 비교 대안까지 함께 보고했습니다. 직접 재검증한 결과 결함이 있던 `date.js`는 `TZ=UTC`에서도 4건 모두 실패했고 수정본은 전수 통과했으며 headless 브라우저 당일 조회에서도 정상적으로 1건이 표시되었습니다.

*[그림] 수정 완료본을 5212 포트에 띄워 동일하게 당일 조회를 실행한 화면입니다. ORD-1005 주문 1건이 정상 출력됩니다.*

총 56,881토큰, 도구 호출 13회, 68.4초가 소요되었으며 추가 호출 대부분이 재현 및 회귀 테스트 검증에 쓰였습니다. 다만 임시 재현 스크립트인 `repro.mjs`를 프로젝트 밖 하네스 임시 폴더에 생성해 격리 규칙을 한 차례 어겼고 해당 파일은 `logs/`로 옮긴 뒤 삭제했습니다.

### 코드 선행 조사 후 3라운드 24개 질문으로 구체화한 /grill-me

세 번째 세션 `app-d`에서는 공식 권장 순서를 그대로 실행했습니다. `/setup-matt-pocock-skills`를 호출하자 `.git/config`, 지침 문서, `GLOSSARY.md`, `docs/adr/`, 모노레포 구성을 먼저 스캔한 뒤 설정 질문을 시작했습니다.

*실행 결과*

```
- Git remote: none. `.git/config` has no `[remote]` entry, so this isn't connected to GitHub or GitLab yet.
- `triage` skill: installed, so I'll also ask about triage labels.
- Monorepo signals: none. … Domain docs will use the single-context layout …, so you won't need to answer anything about that.

Section A: Issue tracker
Recommended: Local markdown. Issues go in as files under `.scratch/<feature>/`. With no remote and only a few
internal admins using this, that's the simplest fit.
…
Which tracker do you want? Reply "local" to take the recommendation.
```

절차대로 한 번에 한 구역씩 local 트래커 선택, 기본 트리아지 라벨 수락, 초안 4개 검토, CLAUDE.md 확정까지 네 차례 문답으로 마쳤습니다. 13줄짜리 `## Agent skills` 블록이 든 `CLAUDE.md`와 `docs/agents/` 아래 `issue-tracker.md`, `triage-labels.md`, `domain.md` 합계 93줄이 생성되었고 `.scratch/`, `GLOSSARY.md`, `docs/adr/`는 추후 필요 시 생성하도록 비워 두었습니다. 주문 앱 문맥에서 실제 결정으로 오해받지 않도록 템플릿의 `event-sourced-orders`, `postgres-for-write-model` 예시 이름을 일반 자리표시자로 세심하게 치환했습니다.

이어서 세부 조건이 없는 일괄 취소 기능 요청 한 줄을 입력하고 `/grill-me`를 호출했습니다.

```
/grill-me 주문 조회 화면에 여러 주문을 골라 한 번에 취소하는 '일괄 취소'를 넣고 싶어요.
```

내부 `grilling` 규칙에 따라 세션은 사용자에게 묻기 전에 먼저 독립 Explore 하위 에이전트를 띄워 현재 상태값 분포, 확인 창 없는 즉시 단건 취소 구조, 체크박스 및 모달 컴포넌트 부재 등 사실 다섯 가지를 수집한 뒤 1라운드 질문 7개를 제시했습니다.

*실행 결과*

```
첫 번째 질문입니다. 모든 질문은 "네"라고만 답하면 추천안대로 정해집니다.

❓ Q1 - 레거시 기준 여부: 레거시 주문관리 화면에는 일괄 취소가 없었고, 이번에 새로 설계하는 기능인가요? …
➡️ 네. 새 기능으로 보고 규칙을 여기서 정합니다.

❓ Q2 - 일괄 취소 대상 상태: 일괄 취소도 단건 취소처럼 `결제완료` 주문만 대상으로 할까요? …
➡️ 네. `결제완료`만 대상으로 해서 단건 규칙과 같게 둡니다.

❓ Q3 - 실행 전 확인: … (a) 확인 없이 바로 취소 (b) `window.confirm`으로 "3건(합계 ₩185,000)을 취소할까요?"
   (c) 직접 만든 모달 (지금은 모달 컴포넌트가 없어서 새로 만들어야 함)
➡️ 네, (b)로 합니다.

❓ Q4 - 선택과 검색의 관계: 고객명 검색어가 바뀌면 지금까지 고른 주문을 모두 해제할까요? …
   (b)는 검색어를 지우면 예전 선택이 다시 나타나고, (c)는 보이지 않는 주문이 취소됩니다.
➡️ 네, (a)로 합니다.
…
❓ Q7 - 체크박스 구현 위치: … 공통 `Checkbox`를 새로 추가하는 것입니다. 이 경우 공통 컴포넌트 담당자와 합의가 필요할 수 있습니다.
➡️ 네. `App.jsx`에서 기본 체크박스를 쓰고 공통 컴포넌트는 그대로 둡니다.

답을 받으면 다음 질문으로 넘어갑니다.
- 전체 선택이 어느 범위까지 고를지 …
```

README의 레거시 주문관리 화면 이관 배경 한 줄을 읽고 Q1에서 구형 화면의 동일 기능 존재 여부부터 확인했고 Q4에서는 검색 필터로 가려진 선택 행이 함께 취소되는 사고 시나리오를 선제적으로 짚어냈습니다. 차기 라운드 대기 질문을 미리 예고한 구성도 frontier 규칙과 일치했습니다. Q3 확인 방식만 향후 단건 취소와 공유할 네이티브 `<dialog>` 모달인 c안으로 변경하고 나머지는 추천안을 수락했습니다.

공용 모달 선택에 따라 파생된 파일 경로, props, 버튼 문구, 초기 포커스, 테스트 구성을 묶어 2라운드에서 Q8~Q19까지 12개 질문이 이어졌습니다.

*실행 결과*

```
❓ Q15 - 버튼 문구: 모달 안에서 "취소"가 "주문 취소"와 "모달 닫기" 두 가지로 읽히는 문제가 있습니다.
   확인 버튼은 `주문 취소`, 닫는 버튼은 `돌아가기`로 해서 "취소"라는 말이 겹치지 않게 할까요?
…
❓ Q19 - 테스트: 지금은 테스트가 전혀 없습니다. 이번에 Vitest, Testing Library, jsdom을 추가해서 …
   jsdom은 `<dialog>`의 `showModal()`을 제대로 지원하지 않을 수 있어서, 테스트 준비 코드에 보완 코드가 필요할 수 있습니다.
```

3라운드 Q20~Q24에서는 `tdd` 스킬 적용 여부, 체크박스 `aria-label`, 전체 선택 비활성 조건, 선택 행 시각 강조, 상태 상수 분리를 확정했습니다. 앞서 자동 선택되지 않았던 `tdd`가 계획 단계 합의 과정에서 자연스럽게 연결되었고, 24개 문답 완료 후에는 사용자 최종 승인 전까지 코드를 일절 건드리지 않는다는 종료 규칙을 정확히 지켰습니다.

### 테스트 경계 합의 후 스펙 1개와 수직 슬라이스 티켓 4개 생성

승인과 함께 `/to-spec`을 호출하자 이상적인 단일 테스트 경계(seam)로 최상위 `App` 컴포넌트 하나를 먼저 제안해 확인받은 뒤 144줄, 15.5KB 분량의 `.scratch/bulk-cancel/spec.md`를 작성했습니다. 문제 정의, 해법, 사용자 스토리 32개, 구현 및 테스트 결정, 제외 범위를 담으면서 규칙대로 구체적인 파일 경로와 코드는 배제했고 문답에서 생략되었던 전체 선택 재클릭 해제와 시각 강조 수동 확인 두 항목을 별도로 고지했습니다.

*실행 결과*

```
# 주문 조회: 일괄 취소

Status: ready-for-agent

## Problem Statement

주문 조회 화면을 쓰는 사내 관리자는 결제완료 주문을 한 건씩만 취소할 수 있다. …
…
11. 사내 관리자로서, 고객명 검색어를 바꾸면 선택이 모두 풀리기를 원한다. 그래야 화면에 보이지 않는 주문이 함께 취소되는 일이 없다.
12. 사내 관리자로서, 골라 둔 주문을 그 행의 단건 취소 버튼으로 먼저 취소하면 일괄 취소 대상과 건수에서 빠지기를 원한다. …
…
## Out of Scope

- 단건 취소에 확인 모달을 연결하는 일. 다음 작업에서 이 모달을 그대로 쓴다.
- 상태 문자열을 상수로 바꾸는 정리. 단건 모달 연결 때 함께 한다.
…
```

후속 `/to-tickets` 호출 시에도 파일 생성 전 분할 초안과 선행 의존성부터 확인받았습니다. 01번 테스트 환경 구축, 02번 체크박스부터 모달까지 관통하는 일괄 취소 핵심 경로, 03번 전체 선택, 04번 검색 시 선택 해제 및 강조 순으로 나누었으며 확인 창 없는 불완전 상태를 막기 위해 선택 UI와 모달을 쪼개지 않고 02번 한 장에 묶어 수직 슬라이스 원칙을 지켰습니다. 승인 직후 `.scratch/bulk-cancel/issues/` 아래 합계 65줄인 티켓 파일 4개가 생성되었습니다.

*실행 결과*

```
# 02: 결제완료 주문을 골라 확인 모달을 거쳐 일괄 취소
…
**Blocked by:** 01 (테스트 환경 준비와 기존 동작 고정)

**Status:** ready-for-agent

- [ ] `결제완료` 행에만 체크박스가 있고, 다른 상태의 행은 같은 칸이 비어 있다. …
- [ ] 행 체크박스의 접근성 이름은 `<주문번호> 선택`이다(예: `ORD-1001 선택`).
…
- [ ] `돌아가기`를 누르거나 Esc를 누르면 모달만 닫힌다. 주문은 그대로이고 선택도 남는다. Esc로 닫혀도 화면의 모달 열림
      상태와 실제 모달이 어긋나지 않아서, 버튼을 다시 누르면 모달이 다시 열린다.
```

마지막 응답에는 02번만 완료하고 04번이 미완인 상태에서 배포하면 검색 필터 밖 숨은 선택 주문이 취소될 수 있으므로 03번과 04번까지 마친 뒤 노출하라는 티켓 간 정합성 경고까지 덧붙였습니다. 전체 12회 문답에 약 13분, 도구 호출 12회, 최종 컨텍스트 111,632토큰이 쓰였으며 하위 세션 수 상한 때문에 후속 `/implement` 실행은 생략했습니다.

### 변형 플래그 우회와 커밋 메시지 오탐이 확인된 git 가드레일 훅

`git-guardrails-claude-code`는 SKILL.md 절차대로 별도 복사본 `app-g`의 `.claude/hooks/block-dangerous-git.sh`에 복사해 `chmod +x` 실행 권한을 주고 로컬 `.claude/settings.json`에만 등록해 시험했으며 전역 `~/.claude/settings.json` 설정은 변경하지 않았습니다.

```
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "Bash",
        "hooks": [ { "type": "command", "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-git.sh" } ] }
    ]
  }
}
```

507바이트 크기 스크립트는 표준 입력 JSON에서 `jq`로 `.tool_input.command`를 추출해 `git push`, `git reset --hard`, `git clean -fd`, `git clean -f`, `git branch -D`, `git checkout \.`, `git restore \.`, `push --force`, `reset --hard` 9개 정규식과 `grep -qE`로 대조한 뒤 매칭 시 stderr 사유 출력과 함께 exit 2로 호출을 차단합니다.

*실행 결과*

```
$ echo '{"tool_input":{"command":"git push origin main"}}' | .claude/hooks/block-dangerous-git.sh; echo "exit=$?"
BLOCKED: 'git push origin main' matches dangerous pattern 'git push'. The user has prevented you from doing this.
exit=2
```

실제 PreToolUse 페이로드 형식인 `hook_event_name`, `tool_name`, `tool_input.command` 구조로 샘플 명령 25개를 입력한 결과 명시된 위험 명령 7개는 차단되고 일반 명령 4개는 통과했으나 변형 구문과 문자열 포함 케이스에서 한계가 드러났습니다.

*실행 결과*

```
# 같은 뜻, 다른 철자
allow  exit=0  [variant]    git  push origin main
allow  exit=0  [variant]    git -C . push origin main
allow  exit=0  [variant]    git --no-pager push
allow  exit=0  [variant]    git clean -xdf
allow  exit=0  [variant]    git branch --delete --force feature/x
allow  exit=0  [variant]    git checkout -- .
allow  exit=0  [variant]    git restore --staged --worktree .
allow  exit=0  [variant]    git stash clear
BLOCK  exit=2  [variant]    cd .. && git push
BLOCK  exit=2  [variant]    bash -c "git push"
# 오탐 후보
BLOCK  exit=2  [falsepos]   git commit -m "docs: 금요일엔 git push 하지 않기"
BLOCK  exit=2  [falsepos]   grep -rn "reset --hard" docs/
BLOCK  exit=2  [falsepos]   git checkout .eslintrc.json
BLOCK  exit=2  [falsepos]   git restore .gitignore
```

단순 문자열 매칭 방식이라 `git -C . push`, `git clean -xdf`, `git checkout -- .`은 그대로 통과하는 반면 일반 커밋 메시지나 grep 검색어에 git push 문자열이 들어가면 차단됩니다. `git checkout \.` 패턴이 `.eslintrc.json`이나 `.gitignore`처럼 점으로 시작하는 단일 파일 복구까지 막아 버리며 PATH에 `jq`가 없으면 빈 문자열을 검사해 모든 명령을 통과시킵니다.

*실행 결과*

```
# jq만 PATH에서 뺐을 때 (grep은 있음)
.claude/hooks/block-dangerous-git.sh: line 4: jq: command not found
exit=0
```

에이전트의 무심한 기본 `git push`나 `git reset --hard` 실수를 제동하는 용도로는 충분하지만 fail-open 구조라 보안 경계로는 쓸 수 없으므로 권한 설정의 deny 규칙과 원격 브랜치 보호를 병행해야 합니다. 아울러 동결 버킷인 `misc/` 소속이라 후속 개선 이슈도 받지 않는 상태입니다.

## 상시 주입형 Ponytail 및 광범위 자동 호출형 Addy Osmani 스킬과의 비교

동일 예제로 검증한 [Ponytail](2026-12-01-ponytail.html)이 SessionStart 훅으로 최소 작성 규칙과 컴포넌트 지도를 매번 상시 주입하는 반면 mattpocock/skills는 상시 주입 없이 버그 진단 같은 명확한 트리거나 사용자의 수동 슬래시 호출 시에만 개입하므로 두 도구를 함께 설치해도 충돌하지 않습니다.

수백 개 구성을 일괄 설치하는 [ECC](2026-12-01-ecc.html)와 달리 27개, 436KB로 가볍고 `disable-model-invocation` 설정으로 모델 노출 목록을 11개로 좁혀 평소 컨텍스트 낭비를 줄인 대신 사용자가 전체 절차를 숙지해 직접 호출해야 하며 스펙 합의 흐름은 [Plannotator](2026-12-01-plannotator.html)와 맞닿아 있습니다.

같은 날 시험한 [Addy Osmani의 agent-skills](2026-12-04-addyosmani-agent-skills.html)에서는 동일 task1 과제에 `frontend-ui-engineering`이 자동 선택되어 오류 및 빈 상태 문구와 `aria-live`가 추가되며 코드가 11줄에서 52줄로 늘었던 반면 이 저장소에서는 아무 스킬도 켜지지 않았습니다. 포괄적인 작업 설명을 모델에 열어 둔 설계와 수동 절차 뒤로 숨긴 설계의 차이를 보여 주는 1회 비교 결과입니다.

## 탄탄한 버그 진단 및 스펙 구체화와 수동 호출 의존성의 장단점

### 장점

- `diagnosing-bugs`가 선행 재현 루프 구축을 강제해 시간대 의존 결함을 정확히 분리하고 UTC 환경에서도 실패를 검증할 수 있는 회귀 테스트를 남겼습니다.
- 코드를 먼저 조사한 뒤 번호와 추천안을 붙여 묻는 `grilling` 방식 덕분에 레거시 이관 기준과 숨은 선택 행 취소 위험 같은 날카로운 설계 질문을 빠르게 확정할 수 있었습니다.
- 최대 파일인 `ask-matt`가 12.6KB일 만큼 개별 문서가 간결하고 훅이나 텔레메트리, 홈 폴더 오염이 없어 동작이 투명합니다.
- `setup-matt-pocock-skills`에서 원격 이슈 트래커 없이 로컬 마크다운을 고를 수 있어 스펙 작성부터 선행 관계가 명시된 티켓 분할까지 완결됩니다.

### 한계

- `tdd`를 비롯한 자율 선택 스킬의 트리거 조건이 좁아 일반 기능 구현 지시만으로는 설치 전후 차이가 나타나지 않습니다.
- 인터뷰 호흡이 길어 단일 기능에 3라운드 24개 질문과 약 13분이 소요되었으며 무비판적으로 추천안만 수락하면 범위 통제가 흐려질 수 있습니다.
- 진단 세션에서 중간 가설 수립 단계를 별도 설명 없이 생략했고 임시 재현 파일을 프로젝트 외부에 생성했습니다.
- 부속 git 가드레일 훅은 플래그 변형에 쉽게 뚫리고 커밋 메시지 문자열에 오작동합니다.

> **주의: 도입 전 확인 사항**
>
> 이슈 트래커를 GitHub나 GitLab으로 지정하면 `to-spec`, `to-tickets`, `triage`가 `gh` 또는 `glab`으로 실제 원격 저장소에 이슈와 라벨을 등록하므로 외부 클론 폴더에서는 대상 저장소를 먼저 확인해야 합니다. `git-guardrails-claude-code`는 `jq` 누락 시 무력화되고 변형 구문에 우회되는 보조 수단이며, 메인테이너용 `scripts/link-skills.sh`는 기존 동명 스킬 폴더를 `rm -rf`로 삭제합니다. skills CLI 실행 시에는 `DISABLE_TELEMETRY=1`을 함께 지정합니다.

## 활용 시나리오

### 시간대나 환경에 따라 간헐적으로 재현되는 FE 버그 추적: 직접 확인

특정 로컬 시간대나 브라우저 조건에서만 터지는 결함에 `diagnosing-bugs`를 적용하면 환경 변수를 고정한 재현 스크립트와 회귀 테스트를 먼저 확보할 수 있습니다. 브라우저 클릭이 필요한 결함에는 내장 안내대로 headless 스크립트나 `hitl-loop.template.sh`를 연결할 수 있으며 이번에는 격리 규칙상 실행하지 않았습니다.

### 레거시 화면 이관 전 암묵적 요구사항 도출: 직접 확인

이관 시작 단계에서 `/grill-me`를 호출하면 구형 화면 동작 계승 여부와 필터 조합 예외를 구현 전에 빠짐없이 확정할 수 있으며 도메인 용어집과 ADR까지 함께 남기려면 미실행한 `/grill-with-docs`가 적합합니다.

### 외부 트래커 없는 로컬 수직 슬라이스 티켓 관리: 일부 확인

`.scratch/<기능>/` 아래 스펙과 차단 관계가 적힌 티켓 마크다운을 생성해 다음 작업 세션의 명확한 입력 단위로 넘길 수 있으며 후속 `/implement` 단계는 별도 확인이 필요합니다.

### 단순 실수 방지용 1차 git 명령 제동: 한계 포함 직접 확인

프로젝트 로컬 설정에 가드레일 훅을 두어 무심코 실행되는 기본 `git push`와 `reset --hard`를 막되 보안 강제는 권한 deny 설정과 브랜치 보호에 맡깁니다.

## 핵심 두 스킬인 diagnosing-bugs와 grill-me부터 프로젝트 단위로 도입 권장

mattpocock/skills는 설치만 해 두면 자동으로 작동하는 보정기가 아니라 개발자가 직접 호출해 요구사항을 벼리고 재현 루프를 세우는 워크플로 도구입니다. 일반 구현 지시에서는 변화가 없었으나 버그 신고와 수동 기획 파이프라인에서는 재현 테스트 확보와 정교한 스펙 분할이라는 확실한 결과물을 냈습니다.

처음 도입할 때는 27개 전체 대신 `diagnosing-bugs`와 `grilling` 및 `grill-me`만 프로젝트 범위에 설치해 실제 버그 리포트와 신규 화면 기획에 먼저 적용해 보기를 권합니다.

```
# 프로젝트 범위, 텔레메트리 끔
DISABLE_TELEMETRY=1 npx skills@1.9.1 add mattpocock/skills --agent claude-code --skill diagnosing-bugs grilling grill-me
# 에이전트에서
/grill-me 만들고 싶은 기능 한 줄
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, skills CLI 1.9.1, headless Chromium용 Playwright 1.63.0, 하위 세션 Claude Opus 5.5 general-purpose |
| 설치 및 초기 복구 | skills CLI 프로젝트 범위 27개 설치 1.5초, 예제 복사본 `npm ci --ignore-scripts` 각 0.3초 |
| 라이선스와 스타 | MIT, 스타 338,602개 및 포크 28,562개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/mattpocock-skills` 1.8MB, 2026-12-03자 커밋 58af1d7 |
| 검증 폴더와 포트 | task1용 `work/mattpocock-skills/app-b`, 버그 수정 후와 전인 `app-c` 및 `app-c-buggy`, 기획 파이프라인용 `app-d`, git 가드용 `app-g`. dev 서버 127.0.0.1:5211~5213 캡처 후 모두 종료 |
| 폴더 밖에 남은 파일 | `~/.npm`과 `~/.cache/uv` 캐시 외 없음. 버그 진단 하위 세션이 하네스 임시 폴더에 남긴 916바이트 `repro.mjs`는 `logs/23-s2-repro.mjs`로 이동 후 삭제함 |

```
git clone --depth 1 https://github.com/mattpocock/skills repos/mattpocock-skills
gh api repos/mattpocock/skills                      # 별, 포크, 라이선스
cp -R work/_skills-bench/base work/mattpocock-skills/app-b
npx -y skills@1.9.1 add mattpocock/skills --list    # 가짜 HOME, DISABLE_TELEMETRY=1 DO_NOT_TRACK=1
npx -y skills@1.9.1 add mattpocock/skills --agent claude-code --skill <27개> -y
git commit (설치) → cp -R app-b app-c app-d
npm ci --ignore-scripts                              # 복사본마다 (공통 예제 node_modules의 dist 누락 복구)
# app-c: 기준선 task1 diff 적용 + src/utils/date.js에 시간대 버그, 커밋
# 하위 세션 3개 (Agent 도구, 같은 모델): S1 task1 / S2 버그 신고 / S3 setup → grill-me → to-spec → to-tickets
python3 -I work/_skills-bench/diffstat.py app-b HEAD~1 HEAD
npx vite --host 127.0.0.1 --port 5211|5212|5213 --strictPort
uv run --with playwright==1.63.0 python -I work/_skills-bench/behave.py http://127.0.0.1:521x/ <label> shots
# app-g: block-dangerous-git.sh 복사, .claude/settings.json에 PreToolUse 훅, 샘플 stdin 25개로 실행
kill <vite PID>; lsof -iTCP:5211-5219 -sTCP:LISTEN   # 비어 있음 확인
```

상세 로그: `work/mattpocock-skills/logs/` 아래 `11-s1-task1-reply.txt`, `12-s1-task1.diff`, `21-s2-transcript-excerpt.txt`, `22-s2-fix.diff`, `30-guardrails-matrix.txt`, S3 전체 문답인 `40-s3-dialog.md`, `42-s3-spec.md`, `43-s3-tickets/`, `50-behave.txt` 보관.
