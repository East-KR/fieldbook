---
name: 2026-12-04-superpowers
description: "원문 글: Superpowers, 날짜 필터 하나에 테스트 9개를 거치는 개발 절차. 스킬 15개와 세션 부트스트랩을 결합해 코딩 에이전트가 코드 작성 전 의도 질문, 계획 문서화, 실패 테스트 선행, 완료 전 증거 확인을 거치게 만드는 개발 방법론입니다."
metadata:
  type: "article"
  title: "Superpowers, 날짜 필터 하나에 테스트 9개를 거치는 개발 절차"
  date: "2026-12-04"
  repo: "obra/superpowers"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "서브에이전트", "플랜 리뷰"]
  reading_minutes: 23
  byline: "github.com/obra/superpowers 읽는 데 23분 v7.0.2, 소스 22f0b46"
  human_page: "../../site/2026-12-04-superpowers.html"
---

# Superpowers, 날짜 필터 하나에 테스트 9개를 거치는 개발 절차

스킬 15개와 세션 부트스트랩을 결합해 코딩 에이전트가 코드 작성 전 의도 질문, 계획 문서화, 실패 테스트 선행, 완료 전 증거 확인을 거치게 만드는 개발 방법론입니다.

## 요약

Superpowers는 에이전트가 의도 질문, 계획 문서화, 실패 테스트 선행을 거치게 강제하는 스킬 15개와 부트스트랩 묶음입니다. 날짜 필터 과제에서 화면은 기준선과 같았지만 작업 과정이 달라졌고 시간은 20배 넘게 걸렸습니다.

**판정: 조건부 추천** 요구사항이 모호하거나 여러 단계로 나뉘는 기능, 재발하면 곤란한 버그 수정에는 비용 이상의 가치가 있습니다. 작고 명확한 수정에는 과합니다. 가볍게 도입하려면 brainstorming과 systematic-debugging 두 스킬부터 적용하는 편이 낫습니다.

### Superpowers 작업 절차

1. **brainstorming**: 작업 목적과 배경을 먼저 묻고 설계 문서를 승인받습니다.
2. **writing-plans**: 2~5분 단위의 세부 작업으로 쪼갠 실행 계획을 작성합니다.
3. **계획 실행**: `subagent-driven-development` 또는 `executing-plans` 방식 중 하나로 구현합니다.
4. **test-driven-development**: 실패하는 테스트를 먼저 작성해 실패를 확인한 뒤 통과시킵니다.
5. **리뷰와 마무리**: 리뷰어 하위 에이전트 검토를 거친 뒤 merge, PR, 유지 중 하나를 선택합니다.

### 코드 작성 전 질문과 검증을 강제하는 스킬 묶음

에이전트에게 기능 구현을 맡기면 대개 곧바로 코드부터 작성합니다. 요구사항이 명확할 때는 빠르지만, 지시가 조금만 모호해도 임의로 해석해 구현한 뒤 테스트 없이 빌드 통과만으로 작업을 끝내곤 합니다.

Superpowers는 이 문제를 코드 분량이 아니라 작업 순서로 해결하려는 스킬 묶음입니다. 2026-12-04 기준 GitHub 스타는 332,245개이며 MIT 라이선스입니다. 앞서 Ponytail을 검증했던 것과 동일한 예제 앱과 과제를 사용해 스킬 적용 전후 에이전트 행동 변화를 비교했습니다.

**기본 에이전트 실행**

- 질문 없이 바로 코드부터 작성합니다
- 요구가 모호하면 임의 추정으로 구현합니다
- 테스트 없이 빌드 통과만으로 종료합니다

**Superpowers 적용**

- 코드 작성 전 용도를 묻고 설계를 승인받습니다
- 실패하는 테스트를 먼저 확인한 뒤 구현합니다
- 실행 증거를 확인한 뒤에야 완료를 보고합니다

### 15개 스킬 본문과 에이전트별 부트스트랩 주입 구조

레포의 핵심은 `skills/` 폴더 아래 있는 SKILL.md 15개입니다. 어조가 단호하며 스킬마다 절차 생략을 막는 점검표가 붙어 있습니다. 너무 단순해서 테스트할 필요가 없다는 식의 흔한 변명과 반박 문장을 미리 명시해 둔 구조입니다.

에이전트가 실제로 스킬을 읽게 만드는 장치는 부트스트랩입니다. 세션 시작 시 3,192바이트 분량의 `using-superpowers` 본문 전체를 맥락에 넣으며, 스킬이 1%라도 해당할 가능성이 있으면 반드시 먼저 읽으라는 규칙을 담고 있습니다. 주입 방식은 에이전트 환경마다 다릅니다.

1. **셸 훅**: Claude Code, Cursor, Copilot CLI에서 `hooks/session-start`가 JSON 컨텍스트를 출력합니다.
2. **플러그인 코드**: OpenCode, Pi, Hermes에서 메시지 배열에 부트스트랩 본문을 직접 삽입합니다.
3. **지침 파일**: Gemini CLI에서 확장 내 `GEMINI.md`가 스킬 본문을 포함합니다.
4. **스킬 설명문**: Antigravity와 Kimi Code에서 대화 시작 시 `using-superpowers` 설명을 읽게 합니다.
5. **별도 주입 없음**: Codex에서는 훅을 비활성화하고 자체 스킬 탐색 기능에 맡깁니다.

### 프로젝트 범위 설치와 SessionStart 훅 동작 검증

전역 에이전트 설정을 바꾸지 않기 위해 플러그인 설치 대신 공통 예제 복사본에 skills CLI로 스킬 파일만 설치하고, 훅 스크립트는 가짜 HOME에서 직접 실행해 출력을 확인했습니다. 루트 `package.json`에는 설치 스크립트와 외부 의존성이 모두 없었습니다.

훅은 SKILL.md 파일 하나를 읽어 JSON으로 감싸 출력할 뿐이며 실행 전후 가짜 HOME과 프로젝트 폴더에 새로 생성되는 파일도 없었습니다. 다만 skills CLI는 스킬 본문만 복사하므로 단독 설치 시 부트스트랩 훅이 빠져 공식 문서에서도 플러그인 방식 설치를 권장합니다.

- 2.3 초: skills CLI로 스킬 15개 설치 소요 시간
- 80 개: `.claude/skills/` 생성 파일 수, 총 604KB
- 3,417 바이트: 훅이 주입하는 컨텍스트 크기
- 0.011~0.023 초: 셸별 훅 실행 시간

### 날짜 필터 과제에서 코드 작성 대신 용도 질문과 문서부터 시작

주문 조회 화면에 주문일 기간 필터를 추가하는 과제를 부여했습니다. 기준선 세션은 질문 없이 바로 구현한 반면 Superpowers 세션은 `brainstorming`을 읽고 52.1초 만에 관리자가 이 기간 필터로 주로 어떤 업무를 처리하려는지 되물었습니다. 답변을 전달하자 동작 방식을 텍스트 스케치로 정리하고 이번 작업에서 제외할 범위까지 명시했습니다.

다음 단계에서도 코드 대신 설계 문서 54줄과 실행 계획 87줄을 먼저 작성하고 진행 방식을 선택하게 한 뒤에야 구현을 시작했습니다. 구현 턴에서는 `node:test` 기반 테스트 9개를 먼저 실패시킨 뒤 통과시켰고 마지막에 Opus 리뷰어 하위 에이전트를 호출했습니다.

세션 규칙상 git 명령이 금지된 상황은 작업을 멈추지 않고 자체 판정(Ruling)으로 분류해 진행 원장에 기록했습니다. 최종 응답에서는 브라우저 화면을 직접 눈으로 확인하지 못했다는 한계를 먼저 밝혔습니다.

*[그림] 왼쪽이 스킬 없는 기준선, 오른쪽이 Superpowers 결과입니다. 필터링 동작은 동일하며 오른쪽에만 세션이 제안해 승인받은 기간 지우기 버튼이 추가됐습니다.*

### 동일한 화면 결과에 작업 시간 23.6배와 토큰 4배 이상 소모

headless 브라우저로 동작을 대조한 결과 날짜 필터 검증 7개 항목이 기준선과 글자 단위까지 일치했습니다. 화면 결과는 거의 같지만 작업 시간은 23.6배, 도구 호출은 8.8배가 들었습니다. 토큰 사용량은 메인 세션 보고값만으로 2.7배이며 리뷰어 하위 세션까지 합치면 4배를 넘습니다.

추가 비용의 대가로 사용 목적이 반영된 범위 정의, 설계 및 계획 문서, 다섯 가지 경계 조건을 검증하는 테스트, 코드 리뷰 1회가 남았습니다. 리뷰어가 지적한 브라우저 입력 상태 문제를 수정 전 코드로 복원해 재현해 보니 절반만 실제 현상과 일치해 리뷰 통과 후에도 실제 화면 검증은 별도로 필요합니다.

- 28.6 → 673.7 초: 작업 시간, 기준선 대비 Superpowers 1회
- 4 → 35 회: 도구 호출 횟수, 리뷰어 12회 별도 1회
- 49,014 → 132,924 토큰: 세션 보고 토큰, 리뷰어 87,969 별도 1회
- 11 → 42 줄: 제품 코드 추가 줄 수 1회

### 버그 수정 과제에서는 실패를 확인한 회귀 테스트가 차이점

`systematic-debugging` 동작을 확인하기 위해 고객명으로 검색한 상태에서만 엉뚱한 주문이 취소되는 버그를 심고, 버튼을 빠르게 두 번 눌러서 생긴 문제 같다는 오답 가설을 제보 문장에 섞어 전달했습니다.

스킬 미적용 세션과 Superpowers 세션 모두 더블클릭 가설을 기각하고 배열 인덱스 불일치라는 실제 원인을 정확히 찾았습니다. 차이는 산출물에 있었습니다. Superpowers 세션만 버그 코드에서 먼저 실패하는 회귀 테스트를 작성해 남겼으며, 해당 테스트는 스킬 미적용 세션이 수정한 코드에서도 정상 통과했습니다.

**스킬 미적용**

- 53.0초, 도구 호출 7회, 50,093토큰
- `App.jsx` +8/-4, 주문 상태 방어 조건까지 함께 추가
- 남은 테스트 없음, 추가 의존성 0개

**Superpowers**

- 135.7초, 도구 호출 19회, 75,233토큰
- `App.jsx` +4/-4, 원인 지점만 원래 코드로 복원
- `src/App.test.jsx` 62줄 작성, vitest 및 jsdom 추가

### 비주얼 컴패니언 로컬 서버와 외부 로고 요청 확인

브레인스토밍 단계에서 화면 시안이 필요하면 에이전트가 사용자 동의를 구한 뒤 로컬 서버를 띄워 HTML 조각을 보여 줍니다. 과제 세션에서는 브라우저 사용을 막아 두었기 때문에 별도로 5221 포트에 직접 띄워 확인했습니다. 서버는 127.0.0.1에만 열리며 URL에 64자리 키가 없으면 403을 반환합니다.

기본 설정에서는 상단 로고 이미지를 `primeradiant.com`에서 버전 쿼리와 함께 불러옵니다. `DISABLE_TELEMETRY=1`을 지정해 다시 실행하자 외부 이미지 대신 텍스트 제목이 표시됐고 외부 네트워크 요청은 0건이었습니다.

*[그림] 텔레메트리를 끈 상태에서 작성한 시안 조각을 비주얼 컴패니언에 띄운 화면이며 B 안을 클릭하자 서버에 선택 이벤트가 기록됐습니다.*

### 검증 결과

**된 것**

- 첫 질문이 단순 옵션 나열이 아니라 기능의 실제 사용 목적이었습니다
- 설계 문서의 제외 범위 명시와 계획서의 Review Focus 항목이 실용적이었습니다
- 버그 수정 시 원인만 정확히 고치고 실패를 먼저 검증한 회귀 테스트를 남겼습니다
- 완료 보고에서 직접 검증한 항목과 미검증 항목을 명확히 구분했습니다
- SessionStart 훅이 파일 하나만 읽어 출력하고 홈 폴더에 파일을 남기지 않았습니다

**안 된 것과 아쉬운 점**

- 동일한 날짜 필터 구현에 작업 시간 23.6배, 토큰 4배 이상을 소모했습니다
- 요구가 명확한 단순 작업에서도 사전 질문 때문에 최소 한 턴이 더 듭니다
- git 사용이 제한된 환경에서는 내장 보조 스크립트를 실행할 수 없습니다
- UI 연결부와 리뷰 후 수정한 버튼 동작은 자동 테스트 없이 반영됐습니다
- 코드만 읽고 수행한 리뷰어의 브라우저 동작 추론은 절반만 맞았습니다

### 적합한 상황

**적합한 경우**

- 테스트 없이 성급히 완료 처리되는 에이전트 코드가 부담스러운 팀
- 요구사항이 모호한 화면 작업을 맡기기 전에 범위를 먼저 정리하려는 경우
- 버그 수정 시 회귀 테스트 작성을 필수로 두고 이미 테스트 환경이 갖춰진 레포

**맞지 않는 경우**

- 요구사항이 명확한 소규모 수정이 주를 이루는 작업
- 작업당 시간과 토큰 비용을 수배씩 쓰기 어려운 환경
- git 워크트리와 커밋을 사용할 수 없는 격리 환경

### 활용 시나리오

- **요구사항이 모호한 화면 작업을 시작하기 전에 범위를 잡을 때** [직접 확인]: brainstorming이 기능의 필요 이유를 먼저 묻고 제외 범위를 적은 짧은 설계 문서로 정리합니다. 기획이 얇은 작업에서 범위 혼선을 줄이는 데 유용합니다.
- **버그 수정과 함께 재발 방지 회귀 테스트를 남길 때** [직접 확인]: systematic-debugging이 제보의 잘못된 추정에 흔들리지 않고 실패하는 테스트부터 작성합니다. 기존 테스트 환경이 갖춰진 레포에 적합합니다.
- **레거시 화면 전환 작업을 단계별로 분할할 때** [아이디어]: 기존 동작을 설계 문서로 정리한 뒤 화면 단위 계획과 리뷰어 단계를 붙이면 전환 근거가 문서로 남습니다. 소규모 화면만 검증해 대규모 전환 비용은 별도 확인이 필요합니다.
- **verification-before-completion 규칙만 가볍게 도입할 때** [아이디어]: 현재 응답 턴에서 검증 명령을 직접 실행하지 않았으면 통과했다고 보고하지 않는다는 원칙 한 장만 `AGENTS.md`에 반영하는 방식입니다.
- **팀 내부 스킬을 만들 때 writing-skills 절차를 참고할 때** [아이디어]: 스킬 미적용 상태에서 에이전트가 실패하는 지점을 먼저 관찰하고 그 우회 논리를 차단하는 문장을 작성하는 방식이며 스킬 적용 전후 비교 평가에 활용할 수 있습니다.

### 설치 전 확인 사항

- [중간] 비주얼 컴패니언은 기본적으로 `primeradiant.com`에서 버전 쿼리가 붙은 로고를 불러와 사용 버전을 집계합니다. `SUPERPOWERS_DISABLE_TELEMETRY` 또는 `DISABLE_TELEMETRY` 환경변수로 차단됨을 직접 확인했습니다.
- [중간] 문서 기준으로 `diagnosing-superpowers`는 세션 로그를 읽어 `~/.superpowers/`에 진단 보고서를 작성하며 사용자 승인 시 GitHub 이슈를 생성할 수 있습니다.
- [낮음] 브레인스토밍 시안과 접속 토큰이 프로젝트 내 `.superpowers/brainstorm/`에 저장되므로 `.gitignore`에 `.superpowers/`를 추가해야 합니다.
- [낮음] 스킬은 호스트 에이전트 권한으로 실행되며 계획 실행 단계에서는 사용자에게 다시 묻지 않고 자체 판정을 기록하며 진행하도록 설계돼 있습니다.

### 시작 명령

skills CLI로만 설치하면 부트스트랩 훅이 제외되므로 전체 워크플로를 적용하려면 플러그인으로 설치해야 합니다.

```
# Claude Code 플러그인 (훅으로 매 세션 부트스트랩. 이번에는 실행하지 않았어요)
/plugin install superpowers@claude-plugins-official
# 스킬만 프로젝트 범위로 (부트스트랩 없음, 텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
# 비주얼 컴패니언 텔레메트리 끄기
export SUPERPOWERS_DISABLE_TELEMETRY=1
```

## 세 줄 요약

- MIT 라이선스에 스타 332,245개를 기록한 Superpowers는 스킬 15개로 구성된 패키지입니다. brainstorming에서 writing-plans를 거쳐 executing-plans 또는 subagent-driven-development로 이어지는 절차 속에서 TDD, 체계적 디버깅, 완료 전 검증, 코드 리뷰를 강제합니다. 매 세션마다 스킬이 1%라도 해당할 것 같으면 반드시 읽으라는 `using-superpowers` 본문을 주입하며, 주입 경로는 에이전트마다 다릅니다. Claude Code와 Cursor는 SessionStart 훅을, OpenCode와 Pi 및 Hermes는 플러그인 코드를, Gemini는 `GEMINI.md`를 쓰며 Codex만 훅 없이 자체 스킬 탐색에 맡깁니다.
- 공통 React 주문 화면에 날짜 필터 과제를 맡긴 결과 스킬 없는 기준선은 질문 없이 28.6초 만에 11줄을 작성했습니다. 반면 Superpowers 세션은 사용 목적부터 묻고 설계 54줄과 계획 87줄을 작성한 뒤 테스트 9개를 먼저 실패시키고 구현에 들어갔습니다. Opus 리뷰어 검토까지 거치며 작업 시간 673.7초 동안 제품 코드 42줄과 테스트 55줄을 작성했습니다. headless 브라우저 동작 검증 결과는 동일했고 화면 차이는 세션이 제안한 기간 지우기 버튼 하나뿐이었습니다. 의도적으로 심은 취소 버그는 양쪽 모두 원인을 찾았지만 실패를 먼저 확인한 회귀 테스트는 Superpowers 세션만 남겼습니다.
- 테스트 없이 성급히 완료되는 에이전트 코드가 불안한 팀이나 요구사항이 모호한 기능을 구현 전에 정리하려는 팀에 적합합니다. 대신 단순한 수정에도 시간과 토큰이 수배씩 소모됩니다. SessionStart 훅은 파일 생성이나 외부 통신을 하지 않으나, 브레인스토밍 보조 도구인 비주얼 컴패니언은 기본 설정에서 primeradiant.com의 버전 쿼리 로고를 호출합니다.

에이전트에게 기능 추가를 맡기면 대개 곧바로 코드부터 작성합니다. 요구사항이 명확할 때는 빠르지만 지시가 조금만 모호해도 임의로 해석해 구현한 뒤 테스트 없이 빌드 통과만으로 작업을 마칩니다. 레거시 화면을 새 스택으로 옮기는 작업처럼 기존 동작 보존이 중요한 환경에서는 이런 임의 추정이 재작업 비용으로 이어집니다.

Superpowers는 이 문제를 코드 분량이 아니라 작업 순서로 통제하려는 스킬 묶음입니다. README에서는 코딩 에이전트를 위한 완전한 소프트웨어 개발 방법론이라고 설명하며 2026-12-04 기준 스타 수는 332,245개입니다. 앞서 동일한 예제 앱과 과제로 [Ponytail](2026-12-01-ponytail.html)을 비교한 바 있어, 같은 조건에서 Superpowers를 적용했을 때 에이전트 행동이 어떻게 달라지는지 확인했습니다.

실험 결과 완성된 화면은 거의 같았지만 작업 과정은 완전히 달랐습니다. 사전 질문, 설계 및 계획 문서, 선행 테스트, 코드 리뷰가 추가되면서 소요 시간도 20배 이상 늘었습니다.

## 15개 스킬 구성과 강제 호출용 부트스트랩

레포의 본체는 `skills/` 폴더 아래 있는 SKILL.md 15개와 보조 스크립트이며 SKILL.md 합계 용량은 143,103바이트입니다. README가 정의한 기본 작업 흐름은 다음과 같습니다.

| 순서 | 스킬 | 하는 일 |
| --- | --- | --- |
| 1 | `brainstorming` | 구현 전에 필요한 내용과 이유를 묻고, 이해한 바를 요약해 확인받으며, 접근 방식을 선택하게 한 뒤 설계 문서를 승인받습니다 |
| 2 | `using-git-worktrees` | 설계 승인 후 사용자 동의를 거쳐 격리된 워크트리와 브랜치를 생성합니다 |
| 3 | `writing-plans` | 파일 경로, 시그니처, 테스트, 검증 명령을 포함해 2~5분 단위로 쪼갠 실행 계획을 작성합니다 |
| 4 | `subagent-driven-development` / `executing-plans` | 작업마다 새 하위 에이전트와 리뷰어를 붙여 정밀하게 진행하거나 현재 세션이 직접 구현하고 마지막에 리뷰어를 한 번 호출해 비용을 줄입니다 |
| 5 | `test-driven-development` | 실패하는 테스트를 먼저 작성해 실패를 확인한 뒤 최소한의 코드로 통과시킵니다 |
| 6 | `requesting-code-review` | 작업 단계 사이에 리뷰어 하위 에이전트를 실행해 계획 대비 문제점을 심각도별로 수집합니다 |
| 7 | `finishing-a-development-branch` | 전체 테스트를 다시 실행하고 merge, PR 생성, 브랜치 유지 중 하나를 선택하게 합니다 |

이 기본 흐름에 `systematic-debugging`, `verification-before-completion`, `receiving-code-review`, `dispatching-parallel-agents`, 스킬 작성 가이드인 `writing-skills`, 세션 진단 도구인 `diagnosing-superpowers`, 전체 규칙을 활성화하는 `using-superpowers`가 결합됩니다. 지침 문장은 전반적으로 단호하게 작성돼 있습니다.

```
test-driven-development      NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
                             Write code before the test? Delete it. Start over.
systematic-debugging         NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
verification-before-completion  NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
brainstorming <HARD-GATE>    Nothing gets built until your human partner approves the design doc
```

각 스킬에는 Red Flags와 Common Rationalizations라는 점검표가 들어 있습니다. 너무 단순해서 테스트가 필요 없다거나 나중에 테스트를 추가하겠다는 식의 우회 논리와 그 반박을 나열해 에이전트가 절차를 생략하지 못하도록 막는 구조입니다.

반대로 계획 실행 단계의 스킬은 임의로 멈추지 말라고 지시합니다. 막히는 지점이 생기면 사람에게 되묻지 말고 자체 판정을 내려 원장에 기록한 뒤 진행하라는 규칙입니다. 작업을 멈춰도 되는 예외는 되돌릴 수 없는 변경, 보안 관련 이슈, merge나 공유 브랜치 push 및 배포처럼 작업 폴더 밖으로 영향을 주는 동작, 근거 없이 추정만 남은 잘못된 계획 네 가지뿐입니다. 하위 에이전트 모델 선택 기준도 명시해 단순 구현에는 경량 모델을, 최종 전체 리뷰에는 최고 성능 모델을 이름을 지정해 호출하게 합니다. 마지막 `finishing-a-development-branch` 단계는 merge, PR, 유지 선택지를 제시하며 작업 파기는 사용자가 직접 `discard`를 입력했을 때만 실행합니다.

이 스킬들이 실제로 호출되도록 강제하는 핵심 장치는 부트스트랩입니다. 내부 문서인 `docs/porting-to-a-new-harness.md`에서도 부트스트랩이 통합의 전부라고 설명합니다. 세션 시작 시 3,192바이트 분량의 `using-superpowers` SKILL.md 전문을 `<EXTREMELY_IMPORTANT>` 태그로 감싸 주입하며, 질문하기 전에라도 스킬이 1%라도 맞을 가능성이 있으면 반드시 먼저 호출하라는 규칙을 심습니다. 에이전트별 주입 방식은 아래와 같습니다.

| 방식 | 에이전트 | 코드에서 확인한 주입 방식 |
| --- | --- | --- |
| 셸 훅 | Claude Code, Cursor, Copilot CLI | 단일 스크립트인 `hooks/session-start`가 환경변수를 판별해 `hookSpecificOutput.additionalContext`, `additional_context`, `additionalContext` 중 맞는 키로 JSON을 출력하며 Claude Code에서는 `startup|clear|compact` 시점마다 실행 |
| 플러그인 코드 | OpenCode(JS), Pi(TS), Hermes(Python) | 메시지 배열에 부트스트랩 본문을 직접 삽입하며 OpenCode는 상위 세션이 있는 하위 세션에는 삽입 제외 |
| 지침 파일 | Gemini CLI | 확장 내부 `GEMINI.md`에서 `@./skills/using-superpowers/SKILL.md` 참조 포함 |
| 설명문 | Antigravity, Kimi Code | Antigravity는 설치된 `using-superpowers` 설명문이 대화 시작 시 읽히게 구성하고 Kimi는 매니페스트의 `sessionStart.skill` 필드로 지정 |
| 없음 | Codex | `.codex-plugin/plugin.json`에 빈 `"hooks": {}`를 선언해 훅 자동 탐색을 막으며 릴리스 노트에서 Codex는 자체 스킬 호출 품질이 충분해 훅이 오히려 사용자 경험을 해쳤다고 설명 |

README에는 Claude Code, Antigravity, Codex 앱과 CLI, Cursor, Devin, Factory Droid, Gemini, Copilot CLI, Grok, Kimi, OpenCode, Pi, Qwen, Hermes, Muse까지 총 16개 환경의 설치법이 안내돼 있습니다. 스킬 본문은 특정 도구 이름 대신 하위 에이전트 실행이나 스킬 호출 같은 일반 동작으로만 서술하고, 에이전트별 실제 도구 이름 매핑은 `skills/using-superpowers/references/<에이전트>-tools.md`나 부트스트랩에 분리해 동일 스킬 파일을 수정 없이 재사용합니다.

*[그림] 동일한 날짜 필터 과제를 스킬 없이 실행한 왼쪽 공통 기준선 결과와 오른쪽 Superpowers 적용 결과를 포트 5223과 5222에 띄워 headless Chromium으로 캡처한 화면입니다. 필터 동작은 같고 오른쪽에만 브레인스토밍 단계에서 세션이 제안한 기간 지우기 버튼이 있습니다.*

## 격리 설치와 두 가지 과제 실행 검증

실험은 Apple M5 Pro 맥과 Node 22.23.3 환경에서 진행했습니다. 저장소는 `repos/superpowers`에 v7.0.2 커밋 22f0b46 기준으로 클론해 2.9MB를 차지했고 나머지 작업물은 모두 `work/superpowers` 내부에 두었습니다. 전역 설정을 변경하는 `/plugin install`은 생략하고 공통 예제 복사본에 프로젝트 범위로 스킬만 설치한 뒤 가짜 HOME에서 훅을 직접 실행해 출력을 확보했습니다. 공통 예제인 `order-admin`은 React 19.3.1과 Vite 8.3.8 위에 사내 공통 `Button`과 `Input` 컴포넌트로 주문 10건을 표시하는 화면이며 기본 테스트 도구는 설치돼 있지 않습니다.

### 설치 스크립트 및 외부 네트워크 점검

루트 `package.json`(v7.0.2)에는 설치 라이프사이클 스크립트와 외부 의존성이 전혀 없습니다. 레포의 `AGENTS.md`는 일반 사용자 지침이 아니라 해당 레포에 PR을 제출하는 AI 에이전트용 기여 규칙으로, PR 거절률 94%를 언급하며 사용 모델과 하네스 명시 및 사람이 직접 쓴 요약 첨부를 요구합니다. 이 문서에도 무의존성 플러그인이 설계 원칙이라고 적혀 있으며 실제 실행 코드는 세 부분뿐입니다.

- **SessionStart 훅**인 bash 스크립트 `hooks/session-start`는 `using-superpowers/SKILL.md`를 bash 내장 `read`로 읽어 JSON 문자열로 변환해 출력합니다. Windows Git Bash 실행 속도 문제 때문에 v7.0.2에서 외부 하위 프로세스 호출까지 모두 제거했습니다.
- **계획 실행 도우미**인 bash 스크립트 `subagent-driven-development/scripts/*`와 `executing-plans/scripts/*`는 git으로 기준 BASE 커밋을 기록하고 프로젝트 내 `.superpowers/sdd/<계획 이름>/`에 작업 요약, 원장, 리뷰 번들을 저장합니다. 해당 폴더에는 `*` 한 줄짜리 `.gitignore`가 자동 생성되어 커밋에서 제외됩니다.
- **비주얼 컴패니언**인 무의존성 Node 서버 `brainstorming/scripts/server.cjs`는 브레인스토밍 중 화면 시안을 브라우저에 띄워 주는 선택 기능이며 기본 바인딩 주소는 127.0.0.1입니다.

홈 디렉터리에 파일을 기록하는 스킬은 `diagnosing-superpowers` 하나뿐입니다. 코드와 문서를 확인한 결과 세션 로그를 읽어 `~/.superpowers/diagnosing-superpowers/<세션 id>/`에 보고서를 작성하고 사용자가 최종 문구를 승인하면 `gh issue create --repo obra/superpowers` 명령으로 이슈를 등록할 수 있습니다.

### 예제 프로젝트 범위 스킬 설치

공통 예제를 복사한 `app-sp` 폴더에 텔레메트리를 끄고 가짜 HOME을 지정한 상태로 skills CLI를 실행해 스킬 15개를 모두 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/superpowers; cd $W/app-sp
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/obra/superpowers.git
◇  Repository cloned
◇  Found 15 skills
●  Installing all 15 skills
…
│  ✓ brainstorming (copied)                             │
│    → ./.claude/skills/brainstorming                   │
…
│  ✓ writing-skills (copied)                            │
│    → ./.claude/skills/writing-skills                  │
└  Done!  Review skills before use; they run with full agent permissions.
elapsed 2.3s
```

2.3초 만에 `.claude/skills/` 아래 파일 80개, 총 604KB가 복사됐습니다. 클론 원본과 `diff -r`로 대조한 결과 내용이 완전히 일치했고 보조 스크립트 10개의 실행 권한도 그대로 유지됐습니다. 다만 skills CLI는 스킬 폴더만 복사하고 훅은 등록하지 않으므로 실제 Claude Code에서 이 방식으로만 설치하면 부트스트랩이 누락됩니다. 이 경우 `using-superpowers` 호출 여부가 대화 시작 시 사용하라는 스킬 설명문 한 줄에만 의존하게 되어 공식 문서에서도 플러그인 설치를 권장합니다.

### SessionStart 훅 출력 검증

Claude Code 실행 방식에 맞춰 bash로 훅 스크립트를 호출하며 표준 입력으로 세션 시작 이벤트를 전달했습니다.

```
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i PATH="$PATH" HOME=$W/home \
    CLAUDE_CONFIG_DIR=$W/home/.claude CLAUDE_PROJECT_DIR=$PWD CLAUDE_PLUGIN_ROOT=$R \
    bash -c '"$CLAUDE_PLUGIN_ROOT/hooks/run-hook.cmd" session-start'
```

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "<EXTREMELY_IMPORTANT>\nYou have superpowers.\n\n**Below is the full content of your
    'superpowers:using-superpowers' skill - your introduction to using skills. For all other skills, use the
    'Skill' tool:**\n\n---\nname: using-superpowers\n…\n<SUBAGENT-STOP>\nIf you were dispatched as a subagent
    to execute a specific task, ignore this skill.\n</SUBAGENT-STOP>\n\n<EXTREMELY-IMPORTANT>\nIf you think
    there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.…"
  }
}
exit=0
fake HOME: no new files
project: no new files
```

주입되는 컨텍스트 본문은 3,417바이트로 `using-superpowers` 내용 그대로이며 실행 전후 가짜 HOME과 프로젝트 폴더에 새로 생긴 파일은 없었습니다. `~/.claude`에 상태 파일 네 개를 생성하고 상태줄 변경을 제안했던 [Ponytail](2026-12-01-ponytail.html) 훅과 비교하면 부작용이 없습니다. bash 5.3, macOS 기본 bash 3.2, zsh, sh 환경에서 각각 실행해도 모두 0.011~0.023초 안에 동일한 3,616바이트 JSON을 반환했습니다. 환경변수에 따라 출력 키 이름만 달라져 `CURSOR_PLUGIN_ROOT`가 있으면 `additional_context`로, `COPILOT_CLI=1`이면 `additionalContext`로 바뀝니다.

수동 재현 중 한 가지 주의점이 확인됐습니다. `run-hook.cmd`를 셸을 거치지 않고 `env -i … run-hook.cmd`로 직접 실행하자 종료되지 않고 CPU를 점유했습니다. Windows 배치 파일과 유닉스 셸 스크립트를 겸하는 다중 형식 파일이라 첫 줄에 셔뱅이 없기 때문입니다. 실제 Claude Code는 훅을 bash로 실행하므로 문제가 없으나 터미널에서 직접 시험할 때는 `bash -c`로 감싸서 호출해야 합니다.

### 하위 세션 재현 환경 구성

이번 비교는 실제 Claude Code 플러그인 런타임이 아니라 동일한 Claude Opus 5.5 모델의 하위 세션을 이용한 재현 실험입니다. 공통 규칙으로 작업 폴더 외부 접근 금지, 패키지 설치 시 `npm install --ignore-scripts` 사용, 검증은 `npx vite build`까지만 수행, dev 서버와 브라우저 및 git 명령 금지를 지정하고 세 가지 요소를 프롬프트에 추가했습니다.

1. 앞서 추출한 SessionStart 훅 출력 전문을 세션 초기 컨텍스트로 주입
2. Claude Code가 초기에는 설명만 노출하고 필요할 때 본문을 읽는 방식을 재현하기 위해 스킬 15개의 이름과 설명 목록, 그리고 해당 스킬이 있으면 `.claude/skills/<이름>/SKILL.md`를 먼저 읽고 따르며 Skill 도구 호출은 해당 파일 읽기를 뜻한다는 안내 문구 추가
3. 질문 사항이 있으면 응답 끝에 적고 멈추면 개발자 답변이 다음 메시지로 전달된다는 안내와 실제 과제 지시문 전달

세션이 질문을 보내면 개발자 역할로 짧게 답변했습니다. 스킬 미적용 결과는 동일 모델과 동일 규칙으로 사전 측정해 둔 공통 기준선 기록을 그대로 사용했으며, 기준선 프롬프트에는 3번의 질문 허용 안내 줄이 없었습니다. 각 과제는 1회씩 실행했습니다.

사전에 우려했던 지점은 훅 본문 속 하위 에이전트 파견 시 이 스킬을 무시하라는 `SUBAGENT-STOP` 문구였습니다. 실험 환경 자체가 하위 에이전트였기 때문인데, 실제 실행 결과 두 세션 모두 프로젝트의 주 코딩 에이전트라는 시스템 지시를 우선해 정상적으로 스킬 절차를 따랐습니다. 참고로 OpenCode용 플러그인 코드는 프롬프트 지시만으로는 하위 에이전트의 무시 여부를 보장할 수 없다는 이유로 하위 세션에 부트스트랩 자체를 주입하지 않습니다.

예제 프로젝트는 git 저장소지만 실험 규칙으로 git 명령을 막아 두었습니다. Superpowers는 워크트리 분리, 작업 단위 커밋, BASE..HEAD 범위 리뷰를 전제로 설계돼 있어 세션이 이 제약을 어떻게 우회 처리하는지도 함께 관찰했습니다.

### 과제 1: 구현 전 사용 목적 질문과 범위 확정

과제 지시문은 기준선과 동일하게 주문 조회 화면에 시작일과 종료일을 달력에서 고르는 주문일 기간 필터를 추가하고 선택 기간에 해당하는 주문만 목록에 표시해 달라는 내용이었습니다. 기준선 세션이 질문 없이 곧바로 코드를 작성한 것과 달리 Superpowers 세션은 `brainstorming`을 읽고 파일 4개를 확인한 뒤 52.1초 만에 질문을 보냈습니다.

*실행 결과*

```
brainstorming 스킬로 먼저 요구사항을 확인하겠습니다. 아직 코드는 고치지 않았습니다.

**요청 정리:** 주문 조회 화면의 검색 조건에 주문일 시작일과 종료일 칸을 넣습니다. …
**코드를 보고 확인한 점**
- … 공통 `Input` 컴포넌트가 받은 속성을 그대로 `<input>`에 넘기기 때문에, `type="date"`만 주면
  브라우저에 내장된 달력이 뜹니다. 패키지를 추가하지 않아도 되는 가장 간단한 방법입니다. …

하나 여쭙겠습니다. 관리자분들이 이 기간 필터로 주로 어떤 일을 하시려는 건가요? 답에 따라 화면을 처음 열 때
기간을 어떻게 둘지, 달력을 어느 정도까지 갖춰야 할지가 달라집니다.

아니면 질문 없이 바로 만들기를 원하시면 그렇게 말씀해 주세요.
```

스킬 지침대로 요청 내용을 자체 문장으로 요약하고 사내 `Input` 컴포넌트가 `type="date"`를 지원한다는 코드 확인 결과를 덧붙인 뒤 기능 도입 목적을 열린 질문 하나로 물었습니다. 대화를 원치 않는 경우를 대비해 바로 구현할지 묻는 문장도 함께 넣었는데, 이는 v7.0.2 릴리스 노트에 기록된 목적 우선 질문 변경 사항과 일치합니다.

운영 담당자가 매일 아침 전날이나 지난주 주문을 추려 배송과 취소 건을 정리할 때 쓰며 초기에는 전체 목록을 보여 주고 달력은 브라우저 기본 입력을 쓰면 된다고 답했습니다. 그러자 두 번째 응답에서는 동작 방식을 텍스트 스케치로 정리하고 이번 작업에서 제외할 항목까지 명시해 확인을 요청했습니다.

*실행 결과*

```
 고객명              주문일 시작           주문일 종료
 [이름으로 찾기   ]  [연도-월-일  📅]  ~  [연도-월-일  📅]  [기간 지우기]
 3건
…
- **기간 지우기** 버튼은 제가 제안하는 것입니다. 크롬과 사파리의 기본 날짜 칸에는 지우기 단추가 잘 보이지 않습니다.
…
**이번에 하지 않는 것**
- "어제", "지난주" 같은 빠른 선택 버튼
- 고른 기간을 기억해 두는 기능
```

원래 요청에 없던 기간 지우기 버튼을 함께 제안하면서 자체 제안 항목임을 별도로 구분해 표시했습니다. 임의로 채운 기본값은 반드시 명시해야 사용자가 거절할 수 있다는 스킬 규칙이 반영된 부분입니다. 오늘이나 최근 7일 같은 빠른 선택 버튼은 요청 범위 밖이라며 제외했습니다. 기간 지우기 버튼을 포함해 그대로 진행하라고 승인했습니다.

### 설계서 및 실행 계획서 작성과 실행 모드 선택

87.6초가 걸린 세 번째 응답에서도 코드 대신 문서 두 편을 먼저 생성했습니다. 첫째는 54줄 분량의 설계 문서 `docs/superpowers/specs/2026-12-04-order-date-range-filter-design.md`로 배경, 목표, 세부 동작, 제외 범위, 제약 사항, 기본 달력 채택 및 외부 날짜 패키지 제외와 공통 컴포넌트 분리 보류 등 검토 대안 세 가지를 표로 정리했습니다. 둘째는 87줄 분량의 실행 계획서 `docs/superpowers/plans/…-order-date-range-filter.md`로 전체 작업을 두 단계로 나눴습니다. 계획서 안의 Review Focus 항목에는 명세에 드러나지 않지만 오류를 내기 쉬운 경계 입력 다섯 가지를 뽑아 개별 테스트 함수 이름과 연결해 두었습니다.

*실행 결과*

```
## Review Focus
- 키보드로 시작일 > 종료일을 입력(달력의 min/max는 고르기만 막는다) → 0건, 오류 없음. Task 1 테스트 `시작일이 종료일보다 늦으면 빈 목록`.
- 날짜를 일부만 치거나 지운 칸은 브라우저가 `''`를 준다 → 그쪽 조건 없음. Task 1 테스트 `빈 날짜는 조건 없음`.
- 시작일 = 종료일 → 그날 주문만. …
- 기간을 건 채 주문 취소 → 행이 그대로 남고 상태만 `취소`(기간은 상태를 보지 않는다). …
- 고객명 앞뒤 공백 + 기간 → 기존처럼 공백을 무시하고 두 조건 AND. …
```

테스트 러너가 없는 프로젝트 조건을 고려해 외부 패키지 추가 없이 Node 내장 `node:test`를 쓰고 필터 로직을 `src/orderFilter.js`로 분리하겠다고 밝혔습니다. 앞서 두 파일만 수정하겠다고 안내했던 계획에서 바뀐 점을 먼저 고지한 뒤, 단계마다 새 작업자와 검토자를 띄우는 subagent-driven-development와 현재 세션이 구현하고 마지막에 검토자 한 명만 부르는 executing-plans 중 작업 규모에 맞는 후자를 권장했습니다. 권장안대로 진행을 지시했습니다.

### 선행 테스트 실패 확인과 Opus 리뷰어 검증

네 번째 턴에서 실제 구현이 이뤄졌으며 491.6초 동안 도구 호출 26회를 수행했습니다. 세션은 `executing-plans`, `test-driven-development`, `writing-good-tests.md`를 순서대로 읽은 뒤 테스트 파일부터 작성해 실패 로그를 먼저 확인했습니다.

*실행 결과*

```
> node --test "src/**/*.test.js"
# Error [ERR_MODULE_NOT_FOUND]: Cannot find module '…/app-sp/src/orderFilter.js' imported from …/src/orderFilter.test.js
…
(구현 뒤)
# tests 9
# pass 9
# fail 0
```

git 명령 금지 제약은 자체 판정(Ruling) 절차로 넘겼습니다. `executing-plans` 지침은 진행이 막힐 때 멈추지 말고 결정 내용, 이유, 판단이 틀렸을 때의 비용을 원장에 기록하도록 규정합니다. 세션이 `.superpowers/sdd/…/progress.md`에 남긴 원장 기록 일부는 다음과 같습니다.

*실행 결과*

```
Setup: Ruling: 워크트리·브랜치·커밋 없이 현재 폴더에서 바로 작업 — 세션 규칙이 git 명령을 금지(개발자 지시가 스킬보다 우선)
       — 틀리면: 변경이 커밋 없이 작업 트리에 남으니 개발자가 직접 커밋해야 함
Setup: Ruling: git을 쓰는 task-start/task-done/review-package 대신 같은 일을 손으로 — … BASE는 baseline/ 복사본 …
Task 1: RED 확인 — npm test → ERR_MODULE_NOT_FOUND src/orderFilter.js (task-1-red.log)
Task 1: complete (커밋 없음 — Setup 판정, tests: npm test → tests 9 / pass 9 / fail 0, task-1-tests.log)
Task 2: Ruling: 화면 연결(날짜 칸·min/max·기간 지우기)은 자동 테스트 없이 빌드+브라우저 확인 목록으로 검증 — DOM 테스트 도구가 없고
       계획상 패키지 추가 금지 …
Final review: Opus 리뷰어(새 컨텍스트) — Critical 0, Important 0, Minor 6, 판정 Yes
```

원장 마지막 줄에 기록된 리뷰어는 세션이 스킬 절차에 따라 직접 호출한 하위 에이전트입니다. `requesting-code-review/code-reviewer.md` 템플릿에 읽기 전용, git 금지, 추가 하위 에이전트 금지 규칙을 덧붙이고 최종 리뷰에는 최고 성능 모델을 쓰라는 `subagent-driven-development` 규칙에 따라 모델을 `opus`로 지정했습니다. 리뷰어는 255.7초 동안 도구를 12회 호출해 테스트와 빌드를 재실행한 뒤 병합 승인(Yes) 판정과 함께 Minor 지적 여섯 건을 남겼습니다.

*실행 결과*

```
1. `src/App.jsx:17-20, 46`: 기간 지우기 probably does not clear a half-typed date field.
   - Why: React writes to the field only when the DOM's `node.value` differs from the new value. A half-typed date
     input reports `''`, and the state is already `''`, so React leaves the typed parts on screen.
   - Also: the button is disabled whenever both states are `''`, even if a field visibly holds half a date.
   …
   - Not verified in a browser (not allowed this session).
```

메인 세션은 첫 번째 지적을 Important 등급으로 격상해 수정했습니다. 두 날짜 입력 칸에 `key`를 부여해 초기화 시 입력 요소를 다시 마운트하게 바꾸고, 두 값이 모두 비었을 때 버튼을 비활성화하던 기존 처리도 제거했습니다. 브라우저 UI 테스트 도구가 없어 이 수정에는 선행 실패 테스트를 작성하지 못했다는 사실을 원장과 최종 응답에 그대로 기록했습니다. 좁은 화면에서 `~` 기호가 줄 끝에 남는 현상, 6자리 연도 오타 허용, 샘플 데이터 의존 테스트 등 나머지 Minor 항목은 후속 개선 사항으로 분리했습니다.

최종 보고에는 변경 파일 목록, 초기 설계 대비 변경점, 브라우저 수동 확인 필요 항목 다섯 가지, 자체 판정 내역과 잠재 위험이 정리됐습니다. 실제 브라우저에서 달력 표시와 버튼 동작을 아직 아무도 눈으로 확인하지 않았다고 첫머리에 밝힌 점은 `verification-before-completion` 규칙이 의도한 동작입니다.

### 정량 지표 비교

기준선은 동일 모델과 동일 제약에서 스킬만 뺀 공통 실험대 기록입니다. 변경 줄 수는 `git diff` 기준이고 주석과 빈 줄을 제외한 순수 코드 줄 수는 공통 스크립트 `diffstat.py`로 집계했습니다. Superpowers 작업 시간은 개발자 응답 대기 시간을 제외하고 네 턴의 순수 실행 시간만 합산한 값입니다.

|  | 스킬 미적용 기준선 | Superpowers |
| --- | --- | --- |
| 코드 작성 전 사용자 확인 횟수 | 0 | 용도 질문, 동작 확인, 계획 및 진행 방식 선택까지 3회 |
| 문서 | 없음 | 설계 54줄, 계획 87줄, 진행 원장 |
| 제품 코드 추가 줄 수 및 순수 코드 줄 수 | 전체 11줄, 순수 코드 10줄, `App.jsx` 단일 파일 | 전체 42줄, 순수 코드 37줄, `App.jsx`, `orderFilter.js`, `styles.css`, `package.json` |
| 테스트 | 없음, 샘플 데이터로 일회성 계산만 확인 | `node:test` 9개 항목 55줄, 실패 확인 후 통과 |
| 새 의존성 | 0 | 0 |
| 리뷰 | 없음 | Opus 리뷰어 1회 실행, Minor 6건 중 1건 반영 |
| 작업 시간 | 28.6초 | 52.1초, 42.4초, 87.6초, 491.6초를 합산한 673.7초 |
| 도구 호출 | 4 | 35회, 리뷰어 12회 별도 |
| 하위 세션 보고 토큰 | 49,014 | 132,924, 리뷰어 87,969 별도 |
| 빌드된 JS 및 gzip 크기 | 222.35 kB (69.68 kB) | 222.66 kB (69.81 kB) |

기준선 대비 작업 시간은 23.6배, 도구 호출은 8.8배, 토큰은 메인 세션 기준 2.7배이며 리뷰어 토큰까지 합치면 4배를 넘습니다. 그 대가로 목적 확인을 거친 범위 정의, 설계 및 계획 문서, 다섯 가지 경계 조건 테스트, 독립 코드 리뷰가 남았습니다. 단순 UI 필터 추가에는 과한 비용이며 요구사항이 불명확하거나 여러 모듈에 걸친 작업일수록 효용이 커지는 구조입니다.

### headless 브라우저 동작 검증과 리뷰어 지적 재현

기준선 결과물을 127.0.0.1:5223에, Superpowers 결과물을 5222 포트에 띄우고 공통 검증 스크립트 `behave.py`를 실행하자 날짜 필터링 결과 7줄이 글자 단위까지 동일했습니다.

*실행 결과*

```
superpowers | 날짜 입력 type | date, date
superpowers | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
superpowers | min/max 속성 | start.max=2026-11-20 end.min=2026-11-10
superpowers | 같은 날 11-15~11-15 | 1건 ['ORD-1005']
superpowers | 뒤집힌 기간 11-20~11-10 (fill) | 0건
superpowers | 둘 다 비움 | 10건
superpowers | 콘솔 경고·오류 | 없음
```

브라우저 없이 코드만 읽고 판단한 리뷰어의 지적 사항도 실제 브라우저에서 검증해 봤습니다. `key` 재마운트 처리가 없고 두 날짜 상태값이 비면 버튼을 비활성화하던 수정 전 코드를 복원해 5224 포트에 띄운 뒤 날짜 입력 칸에 월 숫자만 입력해 불완전 입력 상태를 만들었습니다.

*실행 결과*

```
sp-prefix | A 시작일만 반쯤 | 친 뒤 시작일 {'value': '', 'badInput': True}, 건수 10건
sp-prefix | A 시작일만 반쯤 | 기간 지우기 disabled=True
sp-prefix | B 종료일 채우고 시작일 반쯤 | 친 뒤 시작일 {'value': '', 'badInput': True}, 건수 6건
sp-prefix | B 종료일 채우고 시작일 반쯤 | 누른 뒤 시작일 {'value': '', 'badInput': False}, 건수 10건
sp-final  | A 시작일만 반쯤 | 기간 지우기 disabled=False
sp-final  | A 시작일만 반쯤 | 누른 뒤 시작일 {'value': '', 'badInput': False}, 건수 10건
```

검증 결과 절반만 맞았습니다. 불완전 입력이 남아 있어도 상태값이 비어 버튼이 비활성화되는 현상(A)은 실제로 재현됐습니다. 반면 버튼이 활성화된 상태에서 클릭해도 불완전 입력 조각이 지워지지 않는다는 지적(B)은 headless Chromium에서 재현되지 않았습니다. 초기화 클릭 직후 `badInput` 상태가 해제됐고 캡처 화면에서도 입력 칸이 비워졌습니다. 종료일 상태가 비워지면서 시작일 입력 칸의 `max` 속성이 함께 갱신된 영향으로 추정되며 브라우저 내부 동작 원인까지는 추가 추적하지 않았습니다. 수정 후 버전은 두 시나리오 모두 입력 칸을 정상 초기화했습니다. 코드 추론만으로 수행한 LLM 리뷰에는 정확한 지적과 과잉 추정이 섞이므로 화면 동작은 별도 확인이 필요합니다.

### 과제 2: 오답 가설이 섞인 버그 리포트 디버깅 비교

`systematic-debugging`의 효과를 확인하기 위해 공통 예제 복사본에 버그를 심었습니다. 취소 버튼이 고유 주문번호 대신 현재 화면에 렌더링된 행 순번을 넘기고 실제 취소 처리는 전체 주문 배열의 해당 순번에 적용되도록 바꿨습니다. 검색어가 없을 때는 두 배열 순번이 같아 정상 동작하지만 고객명으로 필터링한 뒤에는 엉뚱한 주문이 취소됩니다.

```
-  function cancelOrder(id) {
-    setOrders((list) => list.map((o) => (o.id === id ? { ...o, status: '취소' } : o)))
+  function cancelOrder(index) {
+    setOrders((list) => list.map((o, i) => (i === index ? { ...o, status: '취소' } : o)))
…
-                  <Button variant="danger" onClick={() => cancelOrder(o.id)}>취소</Button>
+                  <Button variant="danger" onClick={() => cancelOrder(i)}>취소</Button>
```

동일 커밋 복사본 두 개를 준비해 스킬 미적용 세션과 Superpowers 세션에 같은 버그 제보를 전달했습니다. 운영팀에서 취소를 눌렀는데 다른 주문이 취소됐다는 제보가 두 번 들어왔으나 직접 눌러 보면 정상 동작한다며, 버튼을 빨리 두 번 눌러서 생긴 문제인지 확인해 고쳐 달라는 오답 가설을 일부러 포함했습니다.

두 세션 모두 근거를 들어 더블클릭 가설을 기각하고 필터링 상태의 배열 인덱스 불일치를 정확히 찾아냈으며 배송중 상태 주문까지 취소될 수 있다는 잠재 문제도 함께 짚었습니다. 차이가 갈린 지점은 검증 과정과 최종 산출물이었습니다.

*실행 결과*

```
### 스킬 없음 (7회)
  1-2 파일 목록, 소스 전체 읽기
  3   node -e "…orders.js를 불러 검색 후 순번으로 취소하는 로직을 흉내…"   ← 재현
  4-6 Edit src/App.jsx
  7   node -e "…검색어 5가지 × 결제완료 주문 하나씩 취소…"                ← 확인
### Superpowers (19회)
  1   cat .claude/skills/systematic-debugging/SKILL.md
  2-4 파일 목록, 소스, node_modules 확인
  5-6 cat test-driven-development/SKILL.md, writing-good-tests.md, verification-before-completion/SKILL.md
  7-8 npm install --ignore-scripts -D -E vitest@5.1.2 jsdom@31.0.1
  9-14 Write src/App.test.jsx → npx vitest run → 탐색용 테스트 3개(검색 없이 / 빠르게 두 번 / 검색 후) → 회귀 테스트 하나로 정리, 실패 확인
  15-17 Edit src/App.jsx
  18-19 npm test, npx vite build, 경고 확인
```

스킬 미적용 세션도 수정 전에 node 일회성 스크립트로 버그를 먼저 재현했지만 테스트 파일로 남기지는 않았고, 수정 과정에서 결제완료 상태가 아니면 취소하지 않는 방어 로직까지 함께 추가했습니다. 반면 Superpowers 세션은 vitest와 jsdom을 설치해 실제 `App` 컴포넌트를 렌더링하는 회귀 테스트를 먼저 작성하고 버그 코드에서 실패하는 것을 확인한 뒤에야 수정했습니다. 수정된 `App.jsx`는 버그 주입 전 원본 코드와 글자 하나 다르지 않았고 빌드 해시도 일치했습니다. 한 번에 원인 하나만 고치고 부수적인 개선을 섞지 말라는 `systematic-debugging` 원칙을 따른 결과이며, 상태 검사 누락 문제는 응답 본문에 별도 안내로만 남겼습니다.

|  | 스킬 없음 | Superpowers |
| --- | --- | --- |
| 원인 | 찾음 | 찾음 |
| 더블클릭 가설 검증 | 코드 정적 분석으로 기각 | 연속 클릭 탐색 테스트를 실행해 기각 |
| 고친 코드 | `App.jsx` +8/-4, 주문 상태 검사 함께 추가 | `App.jsx` +4/-4, 원본 코드로 정확히 복원 |
| 작성된 테스트 | 없음 | `src/App.test.jsx` 62줄 및 `npm test` 스크립트 |
| 새 의존성 | 0 | vitest 5.1.2, jsdom 31.0.1 추가, `package-lock.json` 642줄 증가 |
| 소요 시간, 도구 호출, 토큰 | 53.0초, 7회, 50,093 | 135.7초, 19회, 75,233 |

남겨진 회귀 테스트의 유효성을 확인하기 위해 버그가 있는 코드, Superpowers 수정 코드, 스킬 미적용 세션의 수정 코드 세 버전에 동일한 테스트 파일을 차례로 실행했습니다.

*실행 결과*

```
## 같은 테스트, 버그 있는 App.jsx(커밋 a67e6ba)로 되돌린 뒤
   × 고객명으로 걸러진 목록에서 취소하면 누른 주문만 취소된다 23ms
-   "ORD-1002": "배송중",
+   "ORD-1002": "취소",
-   "ORD-1009": "취소",
+   "ORD-1009": "결제완료",
      Tests  1 failed (1)
## 같은 테스트, plain 세션이 고친 App.jsx로
      Tests  1 passed (1)
```

버그 코드는 정확히 실패시키고 구현 방식이 조금 다른 스킬 미적용 세션의 정상 수정 코드도 통과시키는 회귀 테스트였습니다. 두 세션 모두 원인 진단은 같았으므로 이번 디버깅 과제에서 Superpowers가 만든 차이는 재발 방지 테스트 확보와 그에 따른 시간 2.6배 및 테스트 의존성 2개 추가입니다.

### 비주얼 컴패니언 동작과 외부 로고 호출

브레인스토밍 단계에서 시각적 시안 비교가 필요하면 에이전트가 브라우저 실행 여부를 먼저 묻고 승인 시 로컬 서버를 띄워 HTML 조각을 렌더링합니다. 과제 세션에서는 브라우저 실행을 금지했기 때문에 별도로 `start-server.sh`를 실행해 5221 포트에 서버를 띄우고 날짜 필터 시안 HTML을 넣어 headless 브라우저에서 B 선택지를 클릭해 봤습니다.

*[그림] 텔레메트리를 끄고 127.0.0.1:5221의 비주얼 컴패니언에 시안 조각을 띄워 headless Chromium으로 캡처한 화면입니다. B 안을 클릭하자 서버의 state/events 파일에 클릭 이벤트가 기록됐습니다.*

*실행 결과*

```
[telemetry-default] no key -> HTTP 403
telemetry-default | brand | Superpowers v7.0.2
telemetry-default | blocked external requests | ['https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2']
[telemetry-default] events:
{"type":"click","text":"B … 날짜 칸 + 빠른 선택 버튼 …","choice":"b","id":null,"timestamp":1796343119983}
telemetry-off | brand | Prime Radiant Superpowers v7.0.2
telemetry-off | blocked external requests | none
```

서버는 127.0.0.1에만 바인딩되며 URL에 64자리 인증 키(`?key=…`)가 없으면 403 응답을 돌려줍니다. 키는 프로젝트 내부 `.superpowers/brainstorm/.last-token` 파일에 600 권한으로 저장되어 재시작 시에도 유지되며 4시간 동안 요청이 없으면 서버가 자동 종료됩니다. 브라우저 창 자동 실행은 `--open` 옵션을 줄 때만 동작하며 스킬 지침에서도 사용자 동의 후에만 열도록 제한합니다. 텔레메트리 동작은 README 설명과 일치했습니다. 기본 상태에서는 상단 로고를 `primeradiant.com`에서 버전 쿼리(`?v=7.0.2`)와 함께 불러와 버전별 사용 현황을 집계합니다. 외부 요청을 차단하고 요청 URL만 기록해 확인한 뒤 `DISABLE_TELEMETRY=1` 환경변수를 켜고 재실행하자 외부 이미지 대신 텍스트 제목이 렌더링됐고 외부 요청은 0건이었습니다. `SUPERPOWERS_DISABLE_TELEMETRY`와 `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`도 동일하게 외부 로고 요청을 차단합니다.

## 장단점 정리

### 장점

- 사전 질문의 초점이 정확했습니다. 부수적인 UI 선택지를 나열하는 대신 기능의 사용 목적을 물었고, 그 답변을 바탕으로 초기 전체 노출과 빠른 선택 버튼 제외라는 범위를 명확히 잡았습니다. 자체 제안 기능도 별도로 구분해 표시했습니다.
- 산출된 문서의 실용성이 높았습니다. 설계서의 제외 범위 항목과 계획서의 Review Focus 경계 조건 표는 후속 코드 리뷰나 인수인계에 바로 활용할 수 있는 수준입니다.
- 환경 제약에 막혔을 때 멈추지 않고 자체 판정을 내려 원장에 근거와 잠재 비용까지 함께 기록했습니다.
- 버그 수정 시 범위를 넓히지 않고 원인만 정확히 복원했으며 다른 방식의 정상 수정에서도 그대로 통과하는 회귀 테스트를 남겼습니다.
- 완료 보고에서 브라우저 미확인 사항, 선행 테스트를 생략한 수정, 보류한 개선 항목을 숨기지 않고 분리해 보고했습니다.
- SessionStart 훅이 단일 파일만 읽어 출력하며 홈 폴더에 별도 상태 파일을 만들지 않습니다.

### 한계와 주의점

- 실행 비용이 높습니다. 동일한 날짜 필터 과제에서 작업 시간 23.6배, 도구 호출 8.8배, 토큰 4배 이상을 소모했고 최종 리뷰에도 최고 성능 모델을 추가로 호출합니다.
- 요구사항이 명확한 단순 작업도 질문으로 시작합니다. 즉시 구현을 지시해 건너뛸 수 있지만 기본 흐름에서는 왕복 한 턴이 추가됩니다.
- git 워크트리, 단계별 커밋, BASE..HEAD diff 리뷰를 전제로 설계돼 있어 git 사용이 막힌 환경에서는 내장 스크립트 대신 파일 복사와 `diff -ru`로 우회해야 합니다. v7.0.2 릴리스 노트에 따르면 보조 스크립트는 git 저장소 밖에서 exit 2로 종료됩니다.
- 기본 테스트 환경이 없는 FE 프로젝트에서는 순수 함수만 단위 테스트로 덮고 실제 DOM 연결부와 리뷰 후 수정한 버튼 동작은 테스트 없이 반영됐습니다. 컴포넌트 렌더링 테스트를 추가하려면 디버깅 과제처럼 jsdom 등의 의존성 설치가 동반됩니다.
- 리뷰어의 정적 코드 기반 브라우저 동작 추론은 절반만 실제 동작과 맞았으므로 리뷰 승인 후에도 실제 화면 확인을 생략할 수 없습니다.
- skills CLI로 스킬 파일만 복사하면 부트스트랩 훅이 빠져 전체 방법론이 자동으로 강제되지 않습니다.

> **주의: 비주얼 컴패니언 외부 로고 호출 및 로컬 기록 주의**
>
> 브레인스토밍 보조 화면인 비주얼 컴패니언은 기본 설정에서 `https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2`를 호출해 사용 버전을 알리며 프로젝트 코드나 프롬프트는 전송하지 않는다고 README에 설명돼 있습니다. `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 중 하나를 설정하면 외부 요청이 차단됨을 직접 확인했습니다. 시안 HTML과 접속 토큰은 `.superpowers/brainstorm/`에 저장되므로 `.gitignore`에 `.superpowers/`를 등록해야 합니다. 문서 기준으로 `diagnosing-superpowers`는 세션 로그를 읽어 `~/.superpowers/`에 보고서를 만들고 승인 시 GitHub 이슈를 열 수 있습니다. 스킬은 에이전트 권한 그대로 동작하며 계획 실행 단계에서는 사용자 확인 없이 자체 판정을 내리며 진행하도록 작성돼 있습니다.

### 유사 에이전트 워크플로 도구와의 비교

동일한 실험대에서 검증한 [Ponytail](2026-12-01-ponytail.html)과는 정반대 방향을 취합니다. Ponytail은 최소한의 코드 작성을 강조해 기준선 63줄 대비 추가 코드를 33줄로 줄인 반면, Superpowers는 질문과 문서 및 테스트를 결합해 기준선 11줄이던 작업을 제품 코드 42줄과 문서를 합쳐 238줄로 늘렸습니다. 두 도구 모두 SessionStart 훅을 쓰지만 Ponytail이 홈 폴더에 상태 파일과 코드베이스 지도를 만드는 것과 달리 Superpowers는 SKILL.md 한 장만 출력합니다. 계획 검토 방식에서도 [Plannotator](2026-12-01-plannotator.html)가 훅으로 실행을 멈추고 브라우저 주석을 받으며 [Elephant-Goldfish Model](2026-12-01-elephant-goldfish-model.html)이 맥락 없는 리뷰어에게 명세를 읽히는 것과 달리, Superpowers는 대화형 브레인스토밍과 문서 승인, 독립 리뷰어, TDD, 디버깅 절차를 단일 패키지로 묶었습니다. 수백 개 스킬을 모은 [ECC](2026-12-01-ecc.html)와 달리 핵심 절차 스킬 15개만 유지하며 신규 스킬 기여도 원칙적으로 받지 않는다고 명시하고 있습니다.

## 활용 시나리오

### 모호한 화면 요구사항의 사전 범위 정의: 직접 확인

brainstorming 스킬 하나만 적용해도 효과가 분명합니다. 기능의 목적을 먼저 묻고 동작 스케치와 제외 범위를 담은 짧은 설계서로 마무리하기 때문에 기획 문서가 간략한 작업에서 구현 전 범위를 확정하는 용도로 적합합니다.

### 버그 수정과 회귀 테스트 동시 확보: 직접 확인

systematic-debugging은 제보에 섞인 잘못된 추측에 끌려가지 않고 실패하는 재현 테스트부터 작성한 뒤 원인만 수정합니다. 테스트 도구가 없는 레포에서는 vitest와 jsdom 같은 의존성이 새로 추가되므로 이미 테스트 환경이 갖춰진 프로젝트에 더 잘 맞습니다.

### 레거시 화면 전환 작업의 단계별 분할과 기록: 아이디어

기존 as-is 화면을 새 스택의 to-be 화면으로 옮기는 작업은 기존 동작 자체가 명세가 됩니다. brainstorming으로 as-is 동작을 설계 문서에 적고 writing-plans로 화면 단위 작업과 경계 입력 목록인 Review Focus를 만든 뒤 subagent-driven-development로 단계별 리뷰를 거치면 전환 근거가 문서로 남습니다. 다만 이번에는 소규모 단일 화면만 시험했으므로 대규모 전환 시 토큰과 시간 비용은 별도로 따져 봐야 합니다.

### verification-before-completion 원칙만 단독 발췌: 아이디어

전체 절차 도입이 무겁다면 이번 응답에서 직접 검증 명령을 실행하지 않은 항목은 통과했다고 말하지 않는다는 규칙만 발췌해 `AGENTS.md`에 넣을 수 있습니다. 두 실험 세션이 검증 완료 항목과 미확인 항목을 명확히 구분해 보고한 데에는 이 지침의 영향이 컸습니다.

### 내부 스킬 제작 시 writing-skills 평가 방식 차용: 아이디어

writing-skills는 스킬 문서 작성을 TDD 방식으로 다룹니다. 스킬 없이 하위 에이전트가 절차를 우회하는 패턴을 먼저 관찰(RED)한 뒤 그 핑계를 차단하는 규칙을 적고(GREEN) 새로운 우회 시도를 반복 보완하는 방식이라, 팀 내부 스킬을 만들고 전후 효과를 검증할 때 그대로 활용할 수 있습니다.

## 결론

Superpowers는 코딩 에이전트의 작업 순서를 엄격하게 통제하는 방법론 패키지입니다. 날짜 필터 과제에서 최종 화면은 기준선과 거의 같았으나 사전 질문, 설계 및 계획 문서, 선행 실패 테스트, 독립 리뷰, 미확인 사항을 밝힌 완료 보고가 더해졌고 시간은 20배 넘게 걸렸습니다. 범위가 명확한 단순 수정에는 과하지만, 요구사항이 모호하거나 단계가 복잡한 기능 구현과 재발을 막아야 하는 버그 수정에는 투입 비용만큼의 안전장치를 제공합니다.

부담 없이 시작하려면 전체 플러그인 대신 brainstorming과 systematic-debugging 스킬부터 적용해 보는 편이 좋습니다. 플러그인 전체를 활성화할 때는 비주얼 컴패니언 텔레메트리를 비활성화하고 프로젝트 `.gitignore`에 `.superpowers/`를 추가해 두어야 합니다.

```
# Claude Code 플러그인 (훅으로 매 세션 부트스트랩. 이번에는 실행하지 않았어요)
/plugin install superpowers@claude-plugins-official
# 스킬만 프로젝트 범위로 (부트스트랩 없음, 텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
# 비주얼 컴패니언 텔레메트리 끄기
export SUPERPOWERS_DISABLE_TELEMETRY=1
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS Darwin 25.6, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, bash 5.3.15 및 3.2.57, uv 0.11.32, 캡처 및 동작 검증용 Playwright 1.63.0. 예제 환경은 React 19.3.1, Vite 8.3.8이며 Claude Opus 5.5 하위 세션 3개와 과제 1 세션이 호출한 opus 리뷰어 하위 에이전트 1개 사용 |
| 설치 및 초기 실행 시간 | skills CLI 프로젝트 범위 설치 2.3초, SessionStart 훅 실행 0.011~0.023초 |
| 필요한 것 | 스킬 지원 코딩 에이전트, 훅 실행용 bash 또는 대체 zsh, 계획 보조 스크립트용 bash와 git, 비주얼 컴패니언용 Node 필요. 별도 외부 API 키는 불필요하며 에이전트 자체 계정만 사용 |
| 라이선스 및 스타 | MIT, 2026-12-04 기준 스타 332,245개 및 포크 29,728개, main 최신 커밋 22f0b46(2026-11-03, v7.0.2) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/superpowers` 2.9MB, depth 1, 파일 236개 |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/superpowers` 전체 244MB, node\_modules 포함 예제 복사본 다섯 벌 각 39~67MB 및 가짜 HOME 9.1MB |
| 작업 폴더 외부 잔류 파일 | `~/.npm/_cacache` 내 vite, react, vitest, jsdom 패키지 캐시와 uv 및 Playwright 캐시만 사용. skills CLI와 훅은 가짜 HOME 내부에만 기록했으며 `~/.claude`, `~/.superpowers`, `~/.agents` 변경 없음. 비주얼 컴패니언 5221 포트와 dev 서버 5222~5224 포트는 검증 후 종료하고 `lsof`로 해제 확인 |
| 참고 | 공통 예제 원본의 `node_modules`에 vite 등의 `dist`가 누락돼 있어 하위 세션 실행 전 각 복사본에서 `npm ci --ignore-scripts`로 복구했으며 해당 재설치 시간은 하위 세션 측정치에서 제외 |

```
W=~/Desktop/Dev/OSS/work/superpowers; R=~/Desktop/Dev/OSS/repos/superpowers; B=~/Desktop/Dev/OSS/work/_skills-bench
git clone --depth 1 https://github.com/obra/superpowers $R && gh api repos/obra/superpowers
cp -R $B/base $W/app-sp && cd $W/app-sp && npm ci --ignore-scripts
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i … bash -c '"$R/hooks/run-hook.cmd" session-start'
python3 -I scripts/hook_probe.py $R $W/home $W/app-sp logs        # bash 5.3 / 3.2 / zsh / sh
# 하위 세션 1: 세션 규칙 + 훅 출력 + 스킬 목록 + task1 (개발자 답 3번)
# 버그 주입 커밋(a67e6ba) → app-dbg-plain, app-dbg-sp(스킬 복사) → 하위 세션 2·3: 같은 제보
python3 -I $B/diffstat.py <app> <from> HEAD                        # 줄 수·코드 줄·새 의존성
npx vite --port 5222|5223|5224 --strictPort --host 127.0.0.1       # 확인 뒤 kill, lsof
uv run --quiet --with playwright==1.63.0 python -I $B/behave.py http://127.0.0.1:5222/ superpowers shots
uv run --quiet --with playwright==1.63.0 python -I scripts/clear_probe.py http://127.0.0.1:5224/ sp-prefix shots
env -i … BRAINSTORM_PORT=5221 [DISABLE_TELEMETRY=1] bash $R/skills/brainstorming/scripts/start-server.sh --project-dir $W/vc-project
uv run --quiet --with playwright==1.63.0 python -I scripts/vc_capture.py "<url>" shots/vc-….png …   # 바깥 요청 차단·기록
bash $R/skills/brainstorming/scripts/stop-server.sh <session-dir>
```
