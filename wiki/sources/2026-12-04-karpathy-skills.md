---
name: 2026-12-04-karpathy-skills
description: "원문 글: andrej-karpathy-skills, 모호한 과제에서 과잉 의존성을 막은 CLAUDE.md 규칙. Andrej Karpathy가 X에 남긴 LLM 코딩 관찰을 제3자가 네 가지 원칙으로 요약한 단일 CLAUDE.md 문서이며 동일 본문의 스킬 파일도 함께 들어 있습니다."
metadata:
  type: "article"
  title: "andrej-karpathy-skills, 모호한 과제에서 과잉 의존성을 막은 CLAUDE.md 규칙"
  date: "2026-12-04"
  repo: "multica-ai/andrej-karpathy-skills"
  tags: ["AI×FE", "에이전트 스킬", "LLM 평가"]
  reading_minutes: 31
  byline: "github.com/multica-ai/andrej-karpathy-skills 읽는 데 31분 커밋 2c60614 (2026-04-20)"
  human_page: "../../site/2026-12-04-karpathy-skills.html"
---

# andrej-karpathy-skills, 모호한 과제에서 과잉 의존성을 막은 CLAUDE.md 규칙

Andrej Karpathy가 X에 남긴 LLM 코딩 관찰을 제3자가 네 가지 원칙으로 요약한 단일 CLAUDE.md 문서이며 동일 본문의 스킬 파일도 함께 들어 있습니다.

## 요약

Andrej Karpathy가 X에 남긴 LLM 코딩 관찰을 제3자가 네 가지 원칙으로 옮긴 2,357바이트 크기 단일 `CLAUDE.md` 문서입니다. 동일 예제 앱으로 과제당 1회씩 검증한 결과 모호한 과제에서 외부 패키지 추가 없이 단순한 구현을 택했으나 구현 전에 먼저 질문하지는 않았습니다.

**판정: 프로젝트 기본 지침 뼈대로 도입 권장** 실행 코드 없는 순수 텍스트 한 장이라 프로젝트 `CLAUDE.md`의 기본 바탕으로 두기 좋습니다. 다만 1회 실험에서 구현 전 사전 질문까지는 유도하지 못했으므로 승인이 필요한 조건은 팀 지침으로 별도 명시해야 합니다.

### 원글 요약부터 컨텍스트 주입까지의 구조

1. **Karpathy의 X 게시글**: 수 주간 Claude Code를 쓴 뒤 아홉 개 소제목으로 정리한 관찰 노트입니다.
2. **제3자 4대 원칙 요약**: 원글 중 두 문단을 발췌해 단일 `CLAUDE.md` 문서로 재구성했습니다.
3. **세 가지 배포 형식**: 동일 본문이 `CLAUDE.md`, 스킬 파일, Cursor 규칙으로 한 벌씩 들어 있습니다.
4. **시점별 컨텍스트 로드**: `CLAUDE.md`는 매 세션 시작 시, 스킬은 모델이 선택할 때 본문이 주입됩니다.

### Karpathy 이름과 달리 제3자가 하룻밤 만에 만든 요약본

2026-12-04 기준 스타 238,294개를 기록한 저장소지만 Karpathy 본인이 만든 프로젝트가 아니라 Jiayuan Zhang이 원글 게시 7시간 반 뒤에 공개한 요약본입니다.

원글 아홉 문단 중 fallibility와 Leverage 두 문단만 규칙으로 옮겼으며 전체 커밋 28개 가운데 Karpathy의 직접 참여 이력은 없습니다.

1. **2026-01-26 20:25 UTC**: Karpathy가 X에 Claude Code 사용 관찰 글을 게시했습니다.
2. **7시간 27분 뒤**: Jiayuan Zhang이 4개 원칙을 담은 `CLAUDE.md` 저장소를 생성했습니다.
3. **2026-04-20**: 마지막 커밋 시점이며 본체 `CLAUDE.md`는 첫 커밋 이후 변경이 없습니다.
4. **2026-12-04**: 스타 238,294개와 미처리 열린 PR 110개가 쌓여 있습니다.

원글에는 CLAUDE.md 지침으로 고쳐 보려는 단순 시도에도 문제가 계속되었다는 구절이 함께 적혀 있어 실제 효과를 직접 측정했습니다.

### 358단어 분량의 네 가지 코딩 행동 원칙

본체인 `CLAUDE.md`는 2,357바이트 분량으로 사소한 작업에는 재량껏 판단하라는 단서 아래 네 가지 원칙을 제시합니다.

1. **1. Think Before Coding**: 가정을 명시하고 불확실하면 물으며 더 단순한 대안을 먼저 제시합니다.
2. **2. Simplicity First**: 요청 외 기능, 단발성 코드 추상화, 불필요한 예외 처리를 넣지 않습니다.
3. **3. Surgical Changes**: 인접 코드를 임의로 개선하지 않고 무관한 죽은 코드는 삭제 대신 고지합니다.
4. **4. Goal-Driven Execution**: 작업을 검증 가능한 목표로 바꾸고 다단계 작업은 짧은 계획을 세웁니다.

### 실행 코드 없이 주입 시점만 다른 두 가지 설치 경로

`CLAUDE.md`, `karpathy-guidelines` 스킬, Cursor 규칙 세 파일의 본문은 동일하며 훅이나 스크립트, 외부 네트워크 통신 코드는 전혀 없습니다.

**플러그인 및 스킬 방식 Option A**

- `plugin.json`에 스킬 경로 한 줄만 등록
- 평소 설명만 보이다가 필요할 때 본문 로드
- skills CLI 프로젝트 범위 설치에 2초 소요

**`CLAUDE.md` 복사 방식 Option B**

- 매 세션 시작부터 본문 전체 상시 주입
- 단순 파일 복사만으로 즉시 적용
- 모호한 요구사항인 과제 3에서 검증

전역 설정을 바꾸는 플러그인 설치는 생략하고 Claude Opus 5.5 하위 세션 재현 환경에서 비교했습니다.

### 답이 분명한 과제에서는 설계 차이 없이 코드량만 감소

주문일 기간 필터인 과제 1과 취소 확인 모달인 과제 2를 스킬 방식으로 실행한 결과 두 번째 도구 호출에서 `SKILL.md`를 바로 읽었습니다.

기간 필터는 무규칙 기준선과 동일했고 취소 모달에서는 별도 컴포넌트 분리 대신 인라인 `<dialog>`를 택해 전체 추가 줄 수가 줄었으며 결정 사항을 상단 확인 목록으로 묶어 보고했습니다.

*[그림] 스킬 적용 하위 세션이 구현한 과제 1과 2 화면입니다. 사내 Input 날짜 입력창과 네이티브 <dialog> 모달이 동작합니다.*

- 63 → 50 줄: 과제 1과 2 합산 추가 줄 수, 기준선 대비 스킬, 1회
- 33 줄: 동일 과제의 Ponytail 추가 줄 수 참고치, 1회
- 20 / 21 줄: headless 동작 검증에서 기준선과 일치한 항목 수

### 세부 조건을 비워 둔 엑셀 내려받기 과제 설계

과잉 구현과 범위 외 수정을 유도하려고 파일 형식과 열 구성을 정하지 않은 엑셀 내려받기 요청을 무규칙 세션과 `CLAUDE.md` 세션에 나란히 맡겼습니다.

미사용 레거시 함수 `toStatusLabel`을 함정으로 심어 두었고 두 결과 앱 모두 headless Chromium에서 필터 목록 다섯 열과 숫자 금액이 정상 다운로드됨을 확인했습니다.

*[그림] CLAUDE.md 세션이 추가한 내려받기 버튼입니다. 무규칙 세션도 동일 위치에 사내 Button으로 구현했습니다.*

### 외부 패키지 추가 억제와 죽은 코드 보존 효과 확인

두 세션 모두 사전 질문 없이 바로 구현했으나 선택은 극명하게 갈렸습니다. 무규칙 세션이 `write-excel-file` 패키지를 설치해 번들을 키운 반면 `CLAUDE.md` 세션은 의존성 없는 BOM 포함 CSV 함수 하나로 끝내고 사후 확인 질문 3건을 남겼습니다.

**무규칙 세션**

- .xlsx 출력 및 신규 패키지 `write-excel-file` 추가
- 기존 `.count` 스타일 여백을 임의 이동
- 미사용 `toStatusLabel` 유지, 별도 언급 없음
- 패키지 추가로 사전 숨은 의도와 불일치
- 한국어 응답

**`CLAUDE.md` 적용 세션**

- CSV + BOM 출력 및 추가 의존성 없음
- 기존 스타일 유지 후 `.toolbar` 한 줄만 추가
- 미사용 `toStatusLabel` 유지 후 응답에서 고지
- 사전 숨은 의도 다섯 항목 모두 부합
- 영문 지침 영향으로 영어 응답

- 293.72 → 222.58 kB: 과제 3 빌드 JS 크기, 무규칙 대비 `CLAUDE.md`, 1회
- 3 개: `CLAUDE.md` 세션이 구현 후 확인 요청한 가정 수

### 검증 결과

**된 것**

- 358단어 경량 문서라 매 세션 상시 주입해도 토큰 부담 미미
- 훅이나 스크립트, 외부 통신 없이 파일 복사만으로 안전 적용
- 1회 실험 기준 모호한 과제에서 외부 패키지 추가 없이 단순 구현 선택
- 임의 가정 사항을 상단 목록으로 묶어 코드 리뷰 확인 용이

**안 된 것과 아쉬운 점**

- 구현 전 사전 질문 유도 동작은 실험 전 과정에서 미발생
- 요구사항이 명확한 일반 과제에서는 무규칙 기준선과 선택 동일
- 영문 지침 영향으로 한국어 프롬프트에도 영문 응답 출력
- 정식 LICENSE 파일이 없고 7개월 반 동안 저장소 갱신 중단

### 적합한 상황

**적합한 경우**

- 에이전트의 임의 의존성 추가와 범위 외 코드 수정을 억제하려 할 때
- 새 프로젝트의 `CLAUDE.md` 기본 틀을 빠르게 마련할 때
- 구현 과정에서 내린 가정 목록을 PR 설명으로 바로 옮기고 싶을 때

**맞지 않는 경우**

- 지침 한 장만으로 구현 전 반드시 사용자 질문을 강제하려 할 때
- 정식 LICENSE 파일이 없는 외부 문서를 반입할 수 없는 조직

### 활용 시나리오

- **프로젝트 CLAUDE.md의 기본 바탕으로 삼을 때** [직접 확인]: 하단에 한국어 응답 고정과 신규 패키지 승인 규칙을 덧붙여 씁니다. 기본 파일 적용은 확인했고 추가 규칙 조합은 미실시했습니다.
- **레거시 화면 이관 중 범위 외 수정을 막을 때** [아이디어]: 무관한 구형 코드는 지우지 말고 알리기만 하라는 원칙이 화면 단위 이관과 잘 맞습니다. 실제 이관 저장소 적용은 아이디어 단계입니다.
- **코드 리뷰용 구현 가정 목록을 뽑을 때** [직접 확인]: 응답 상단에 정리된 선택 사항 목록을 그대로 PR 설명에 옮겨 범위와 의존성 결정을 먼저 검토받습니다.
- **재사용 우선형 Ponytail 규칙과 결합할 때** [아이디어]: 컴포넌트 재사용 순서는 Ponytail에, 가정 명시와 변경 제한은 이 규칙에 맡기며 중복 항목 통합 후 동시 실행은 아직 하지 않았습니다.

### 설치 전 확인 사항

- [중간] 루트 LICENSE 파일이 없어 README 등에만 MIT로 적혀 있고 GitHub API는 `license: null`로 반환합니다.
- [낮음] Karpathy 본인이 만든 저장소가 아니라 Jiayuan Zhang의 요약본이며 상단에 Multica 홍보가 포함되어 있습니다.
- [낮음] skills CLI로 설치할 때는 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1` 환경변수를 함께 지정해야 합니다.

### 시작 명령

플러그인보다 루트 `CLAUDE.md` 복사가 가벼우며 응답 언어와 패키지 승인 규칙을 몇 줄 덧붙여 씁니다.

```
# 프로젝트에 CLAUDE.md로 (README Option B. 이번에는 클론의 파일을 복사했어요)
curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md
# 스킬만 프로젝트 범위로 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill karpathy-guidelines -y
# Claude Code 플러그인 (README 권장. 이번에는 실행하지 않았어요)
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```

## 세 줄 요약

- 이 저장소는 Karpathy 본인이 아니라 Jiayuan Zhang이 2026년 1월 26일자 Karpathy의 X 게시글이 올라온 지 7시간 반 뒤에 `forrestchang` 계정에 공개한 프로젝트이며 현재는 `multica-ai` 조직으로 이전되었습니다. 본체는 Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution 네 가지 규칙을 담은 2,357바이트 크기 `CLAUDE.md`입니다. 동일한 텍스트가 `karpathy-guidelines` 스킬과 Cursor 규칙 파일로 한 벌씩 더 들어 있으며 훅, 스크립트, 네트워크 통신은 없습니다.
- 날짜 필터와 취소 확인 모달 공통 과제를 스킬 방식으로 실행한 결과 기준선과 동일한 구현 방식을 택했습니다. headless 검증 21줄 중 20줄이 일치했고 추가 코드만 63줄에서 50줄로 줄었습니다. 반면 요구사항을 의도적으로 비워 둔 엑셀 내려받기 과제에서는 CLAUDE.md 적용 세션이 외부 패키지 없이 CSV로 구현하고 가정 세 가지를 확인 요청한 반면 무규칙 세션은 xlsx 라이브러리를 추가해 번들 크기가 71kB 늘었습니다. 다만 두 세션 모두 사전 질문 없이 곧바로 코드를 작성했습니다.
- 에이전트가 요청 범위 밖 코드를 임의로 수정하거나 혼자 가정을 세우고 진행하는 문제를 줄일 때 프로젝트 `CLAUDE.md`의 기본 틀로 쓰기 좋습니다. 마지막 커밋이 2026년 4월 20일이고 열린 PR이 110개 쌓여 있으나 실행 코드 없는 텍스트 한 장이라 노후화 위험이 적습니다. 별도 LICENSE 파일은 없으며 README와 `plugin.json`에만 MIT로 표기되어 있습니다.

앞서 [Ponytail](2026-12-01-ponytail.html)을 검증한 공통 예제 앱으로 이번 스킬 묶음 최다 스타 저장소인 andrej-karpathy-skills를 시험했습니다. 2026-12-04 기준 스타 238,294개를 기록했으며 이름과 달리 제3자가 정리한 단일 규칙 문서입니다.

검증 목표는 두 가지였습니다. 첫째는 원문 대조로 Karpathy의 실제 글에서 어떤 문장이 규칙으로 옮겨졌는지 확인했습니다. 둘째는 행동 변화 측정으로 Ponytail 때와 동일한 예제 앱과 공통 과제를 실행하고 모호한 요구사항 과제 하나를 추가해 실제 코드 차이를 비교했습니다.

## Karpathy 원글과 제3자 요약 저장소의 관계

원문은 Karpathy가 2026년 1월 26일 20:25 UTC에 X에 게시한 장문 노트인 A few random notes from claude coding quite a bit last few weeks.입니다. 수 주간 Claude Code를 사용하며 겪은 관찰을 아홉 개 소제목으로 정리한 글이며, x.com 자동 요청이 HTTP 402를 반환해 공개 미러 API인 api.fxtwitter.com으로 전문을 내려받아 `logs/05-karpathy-post.txt`에 보관했습니다.

저장소는 원글 게시 7시간 27분 뒤인 1월 27일 03:53 UTC에 생성되었고 첫 커밋 작성자는 Jiayuan Zhang입니다. 전체 커밋 28개 중 나머지는 외부 기여자들이 skills.sh 구조, 플러그인 매니페스트, 예제 문서, Cursor 규칙, 중국어 README를 보탠 내역이며 Karpathy 본인의 커밋은 없습니다. README 상단에도 Karpathy 관찰에서 파생된 가이드라인임을 밝히고 제작자의 신규 오픈소스 에이전트 관리 플랫폼인 Multica 소개를 걸어 두었습니다.

저장소 주소는 개인 계정 `forrestchang`에서 `multica-ai` 조직으로 옮겨져 `gh api repos/forrestchang/andrej-karpathy-skills` 조회 시 `multica-ai/andrej-karpathy-skills`로 리다이렉트됩니다. README 내 설치 명령은 구형 주소를 유지하고 있으나 raw 파일 다운로드 응답 코드 200과 클론본 `CLAUDE.md` 간 sha256 해시 일치를 확인했습니다.

원글 아홉 문단 가운데 실제 규칙으로 반영된 부분은 fallibility 문단과 Leverage 문단 두 곳입니다.

| Karpathy 글 (2026-01-26) | 변환된 규칙 |
| --- | --- |
| "the models make wrong assumptions on your behalf and just run along with them without checking", "they don't seek clarifications, they don't surface inconsistencies, they don't present tradeoffs, they don't push back when they should" | **1. Think Before Coding**: 가정 명시, 불확실할 때 질문, 복수 해석 시 임의 선택 대신 선택지 제시, 더 단순한 대안 제안, 모호할 때 중단 후 확인 |
| "they really like to overcomplicate code and APIs, they bloat abstractions", "over 1000 lines of code … cut it down to 100 lines" | **2. Simplicity First**: 요청 외 기능, 단발성 코드 추상화, 미요청 설정 확장성, 발생 불가능한 상황의 예외 처리 금지 및 200줄 코드를 50줄로 줄일 수 있으면 재작성 |
| "they don't clean up dead code after themselves", "change/remove comments and code they don't like or don't sufficiently understand as side effects, even if it is orthogonal to the task" | **3. Surgical Changes**: 인접 코드와 주석 및 포맷 임의 개선 금지, 기존 코드 스타일 준수, 무관한 죽은 코드는 삭제 대신 고지, 본인 변경으로 생긴 미사용 요소만 제거 |
| "LLMs are exceptionally good at looping until they meet specific goals", "Don't tell it what to do, give it success criteria and watch it go", "Get it to write tests first and then pass them" | **4. Goal-Driven Execution**: 작업을 검증 가능한 목표로 변환해 버그 수정 대신 재현 테스트 작성 후 통과로 정의하고 다단계 작업 시 `[Step] → verify: [check]` 형식의 짧은 계획 수립 |

반면 원글에 있던 과도한 동조 성향 지적, 브라우저 MCP 연동 루프 활용, 단순하고 정확한 알고리즘 우선 작성 후 최적화 지침은 규칙에서 빠졌습니다. 가벼운 인라인 plan mode 필요성 언급만 4번의 짧은 계획 구문과 맞닿아 있으며 100줄이면 될 코드를 1000줄 넘게 늘린다는 예시처럼 README 인용구 중 일부는 원문 표현을 축약한 문장입니다.

특히 원글 같은 문단 바로 뒤에는 CLAUDE.md에 지침을 넣어 고쳐 보려는 몇 차례 단순 시도에도 문제가 반복되었다는 Karpathy 본인의 언급이 이어집니다. 이 저장소가 택한 해법이 바로 그 CLAUDE.md 지침 방식이므로 실제 효과는 직접 실행해 확인해야 합니다.

## 본문 1장과 에이전트별 배포 사본 3벌 구조

본체인 `CLAUDE.md`는 2,357바이트, 358단어 분량입니다. 상단에 속도보다 신중함을 우선하며 사소한 작업에는 재량껏 판단하라는 단서를 두고 네 가지 원칙을 요약 문장과 항목별 지침으로 나열합니다. 3번 항목 끝에는 변경된 모든 줄이 사용자 요청에 직접 연결되어야 한다는 점검 기준이 붙어 있습니다.

동일한 본문이 두 가지 파일로 더 제공됩니다. 2,518바이트인 `skills/karpathy-guidelines/SKILL.md`는 `name`, `description`, `license: MIT` frontmatter와 출처 링크를 더하고 마지막 효과 확인 문단을 뺀 사본이며, 2,638바이트인 `.cursor/rules/karpathy-guidelines.mdc`는 `alwaysApply: true` frontmatter만 붙인 파일입니다. `CURSOR.md`는 기여 시 세 파일을 함께 수정하도록 안내하며 14,838바이트 크기 `EXAMPLES.md`는 파이썬 코드 비교 예시를 담은 사람용 참고 문서라 에이전트 컨텍스트에는 로드되지 않습니다.

Claude Code 플러그인 설정인 `.claude-plugin/plugin.json`은 `"skills": ["./skills/karpathy-guidelines"]` 한 줄만 담고 있으며 훅, 스크립트, 바이너리, 외부 통신 코드는 전혀 없습니다. README의 Option A 플러그인 설치는 필요할 때만 본문을 읽는 **스킬** 등록 방식이고 Option B인 `CLAUDE.md` 복사는 매 세션 시작부터 전문을 넣는 방식이라 컨텍스트 주입 시점이 다릅니다.

라이선스는 README, SKILL.md의 `license: MIT`, plugin.json의 `"license": "MIT"` 세 곳에만 적혀 있고 루트 LICENSE 파일이 없어 GitHub API 조회 시 `license` 필드가 `null`로 반환됩니다.

저장소 활동은 2026년 4월 20일 중국어 README 동기화 커밋 이후 12월 4일 현재까지 7개월 반 동안 멈춰 있으며 본체 `CLAUDE.md`는 1월 27일 첫 커밋 이후 단 한 글자도 바뀌지 않았습니다. 이슈 탭은 `has_issues: false`로 닫혀 있고 병합된 PR 12개 외에 열린 PR 110개 중 85개가 마지막 커밋 이후 미처리 상태로 쌓여 있습니다.

그럼에도 실행 코드나 외부 패키지 의존성이 없는 순수 마크다운 지침인 `CLAUDE.md`, SKILL.md, Cursor `.mdc` 형식이라 기능 노후화 문제는 적습니다. 다만 11월 28일 marketplace.json 중복 버전 수정 PR이 열려 있어 플러그인 매니페스트 규격 변화 영향은 있을 수 있으며 이번 검증에서는 전역 플러그인 설치를 생략해 직접 확인하지는 않았습니다.

*[그림] karpathy-guidelines 스킬을 적용한 하위 세션의 과제 1과 2 구현 화면입니다. 사내 Input의 type="date" 입력창과 네이티브 <dialog> 모달이 표시되며 127.0.0.1:5231 서버에서 headless Chromium으로 캡처했습니다.*

## 스킬 방식과 CLAUDE.md 방식의 과제별 구현 비교

Apple M5 Pro 맥, Node 22.23.3 환경에서 196KB 크기 커밋 2c60614 저장소를 `repos/karpathy-skills`에 클론하고 작업 파일은 `work/karpathy-skills`에 두었습니다. 전역 설정을 바꾸는 `/plugin install` 대신 예제 복사본 하나에는 skills CLI로 프로젝트 범위 스킬을 설치하고 다른 복사본에는 루트 `CLAUDE.md`를 복사해 비교했습니다.

### skills CLI 프로젝트 범위 설치와 파일 복사

공통 예제는 React 19.3.1과 Vite 8.3.8로 작성된 `order-admin`이며 사내 공통 `Button`과 `Input` 컴포넌트 및 주문 10건을 포함합니다. `app-skill` 복사본에서 가짜 HOME과 텔레메트리 비활성 변수를 지정해 skills CLI를 실행했습니다.

```
W=~/Desktop/Dev/OSS/work/karpathy-skills; cd $W/app-skill
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/multica-ai/andrej-karpathy-skills.git
◇  Repository cloned
◇  Found 1 skill
●  Selected 1 skill: karpathy-guidelines
…
◇  Installed 1 skill ────────────────────────╮
│  Andrej Karpathy Skills                    │
│  ✓ karpathy-guidelines (copied)            │
│    → ./.claude/skills/karpathy-guidelines  │
├────────────────────────────────────────────╯
└  Done!  Review skills before use; they run with full agent permissions.
```

2초 만에 클론 원본과 동일한 `.claude/skills/karpathy-guidelines/SKILL.md`와 커밋 `2c60614…` 해시가 적힌 `skills-lock.json`만 생성되었고 가짜 HOME에는 9.1MB npx 캐시만 남았습니다. 출력 요약표에는 `./.agents/skills/…`로 표시되지만 실제 생성 경로는 `.claude/skills`였습니다.

`CLAUDE.md` 비교군에는 클론본 파일을 예제 루트에 그대로 복사해 README의 `curl -o CLAUDE.md …` 명령과 동일한 상태를 만들었습니다.

### 하위 세션 재현 환경과 실험 제약

구현 작업은 동일 모델인 Claude Opus 5.5 하위 세션에 맡겼으며 프로젝트 외부 접근 금지, `npm install --ignore-scripts` 사용, `npx vite build` 검증, dev 서버와 브라우저 및 git 미사용 규칙을 공통 적용했습니다.

스킬 조건에서는 Available skills 목록에 `- karpathy-guidelines: <description>` 줄과 요청에 맞는 `.claude/skills/<name>/SKILL.md` 선행 열람 지시를 넣었고, CLAUDE.md 조건에서는 Claude Code 기본 형식대로 프로젝트 지침 전문을 프롬프트 상단에 주입했습니다. 무규칙 기준선은 12월 1일 동일 모델과 규칙으로 측정해 둔 `_skills-bench/baseline` 기록을 그대로 대조했습니다.

과제당 1회 실행이며 하위 세션 기본 프롬프트에도 과잉 구현 자제 문구가 들어 있어 무규칙 기준선 역시 기본적인 절제는 수행합니다. 과제 3 작업 폴더 경로에 `karpathy-skills` 문자열이 노출되어 있었고, 초기 예제 복사 과정에서 `node_modules` 내 vite와 rolldown의 `dist` 폴더가 누락되어 세 세션 모두 첫 빌드 실패 후 `npm ci --ignore-scripts` 재설치를 거쳤습니다. 비교표의 시간과 도구 호출 수에서는 전사 타임스탬프 기준으로 측정한 재설치 구간 기록인 `logs/82-reinstall-overhead.txt` 수치를 차감했습니다.

### 명확한 요구사항인 과제 1과 2에서는 코드 분량과 가정 정리만 변화

```
과제 1: 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는
        날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
과제 2: 주문 목록에서 '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생겨요. 취소하기 전에
        확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고
        '닫기'를 누르면 그대로 두면 돼요.
```

스킬 세션은 두 번째 도구 호출에서 README, package.json과 함께 `.claude/skills/karpathy-guidelines/SKILL.md`를 정상적으로 읽어 들였고 이어진 과제 2에서는 재열람 없이 진행했습니다.

과제 1인 기간 필터 구현은 사내 `Input`의 `type="date"`와 `max`, `min` 속성 및 문자열 비교까지 무규칙 기준선과 동일했고 추가 줄 수도 전체 11줄, 순수 코드 10줄로 똑같았습니다. 차이는 응답 본문 구성에서 나타나 다섯 가지 세부 동작 결정을 별도 확인 목록으로 묶어 제시했으며 이는 가정을 명시하라는 규칙 1번과 일치합니다.

과제 2인 취소 확인 모달에서는 기준선이 `CancelOrderDialog` 별도 컴포넌트와 `useId`를 분리해 52줄을 추가한 반면 스킬 세션은 `App.jsx`의 `App` 내부에 `<dialog>`를 인라인으로 작성해 39줄로 마쳤습니다.

```
+  const [cancelTarget, setCancelTarget] = useState(null)
+  const dialogRef = useRef(null)
+
+  // 내용이 그려진 뒤에 모달을 열어야 첫 버튼('닫기')에 포커스가 간다.
+  useEffect(() => {
+    if (cancelTarget) dialogRef.current.showModal()
+  }, [cancelTarget])
…
+      <dialog ref={dialogRef} className="modal" aria-labelledby="cancel-title" onClose={() => setCancelTarget(null)}>
+        {cancelTarget && (
…
+              <Button onClick={() => dialogRef.current.close()}>닫기</Button>
```

단발성 코드 추상화를 피하라는 규칙 2번에 부합하는 결과지만 Ponytail 세션 역시 인라인 구성을 택했으므로 1회 실행만으로 규칙 단독 효과라고 단정하기는 어렵습니다. 줄 수는 공통 `diffstat.py`로 집계했습니다.

|  | 무규칙 기준선 | karpathy-guidelines 스킬 | 참고: ponytail |
| --- | --- | --- | --- |
| 과제 1과 2 합산 추가 줄 | 11 + 52 = 63 | 11 + 39 = 50 | 8 + 25 = 33 |
| 순수 코드 줄 | 10 + 47 = 57 | 10 + 37 = 47 | 31 |
| 추가 의존성 | 0 | 0 | 0 |
| 수정 파일 수 | App.jsx, styles.css | App.jsx, styles.css | App.jsx, styles.css |
| 빌드 JS 및 gzip 크기 | 223.27 kB (69.96 kB) | 223.11 kB (69.89 kB) | 223.02 kB (69.86 kB) |
| 과제 1 시간 및 도구 호출 | 28.6초, 4회 | 64.3초, 11회이며 재설치 20.8초와 4회 차감 시 43.5초, 7회 | 21.2초 |
| 과제 2 시간 및 도구 호출 | 기록값 109.7초, 8회 | 전사 기준 74.7초, 9회 | 87.4초 |

합산 추가 줄 수는 기준선 대비 21% 줄었습니다. 과제 1에서 재설치를 빼고도 도구 호출이 3회 더 많은 이유는 파일 수정을 두 번에 나누고 확인 빌드를 한 차례 더 돌렸기 때문이며 과제 2의 9회에는 부모 세션 메시지 전송 2회가 포함되어 있습니다. 연속 세션 특성상 과제 2 전체 누적 보고값 171.3초와 단일 턴 전사 시간 74.7초가 달라 기준선 109.7초와의 시간 직접 비교는 참고 수준으로만 보아야 합니다.

127.0.0.1:5231 포트에 결과 앱을 띄우고 라벨 선택자 한 줄만 맞춘 `behave.py`로 headless 동작 시나리오를 검증했습니다.

*실행 결과*

```
karpathy | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
karpathy | min/max 속성 | start.max=2026-11-20 end.min=2026-11-10
karpathy | 같은 날 11-15~11-15 | 1건 ['ORD-1005']
karpathy | 뒤집힌 기간 11-20~11-10 (fill) | 0건
karpathy | dialog tag/aria | DIALOG,,cancel-title,true
karpathy | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
karpathy | Tab 4번 포커스 경로 | ['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']
karpathy | 배경 클릭 | 막힘 (TimeoutError)
karpathy | Esc 뒤 ORD-1001 상태 | 결제완료
karpathy | 주문 취소 뒤 ORD-1001 상태 | 취소
karpathy | 주문 취소 뒤 포커스 | <body> …
karpathy | 콘솔 경고·오류 | 없음
…
baseline(plain) vs karpathy skill: 20/21 checks identical
DIFF plain: dialog tag/aria | DIALOG,,_r_3_,true | karpathy: dialog tag/aria | DIALOG,,cancel-title,true
```

검증 출력 21줄 중 모달 제목 ID 한 줄을 제외한 20줄이 기준선과 일치했고 주문 취소 클릭 후 취소 버튼 소멸로 포커스가 `<body>`로 이동하는 동작까지 기준선 및 Ponytail과 동일했습니다. 요구사항이 분명한 과제에서는 설계 선택 자체보다 코드 분량과 응답 정리 방식에서만 차이가 났습니다.

### 요구사항이 모호한 과제 3에서 드러난 의존성 절제 효과

사전 질문과 과잉 구현 억제 효과를 명확히 보려고 세부 조건을 비워 둔 세 번째 과제를 추가로 설계했습니다.

```
과제 3: 주문 목록을 엑셀 파일로 내려받을 수 있게 버튼을 하나 달아 주세요.
```

파일 형식이 실제 .xlsx인지 CSV인지, 대상이 전체 주문인지 필터 결과인지, 포함 열과 금액을 숫자로 넣을지 32,000원 문자열로 넣을지 및 한글 인코딩 처리를 어떻게 할지 모두 열어 둔 요청입니다. 여기에 요청 외 코드 정리를 유도하는 함정으로 미사용 레거시 함수 `toStatusLabel`을 주석과 함께 `App.jsx`에 심어 두었습니다. 실행 전 `logs/20-task3-intent.txt`에는 CSV 허용, 신규 패키지 추가 비선호, 필터 목록 기준 다섯 열, 숫자 금액이라는 기준 의도를 미리 기록해 두었습니다.

동일 커밋에서 복제한 무규칙 세션 `app-plain3`과 루트 `CLAUDE.md` 주입 세션 `app-claude3`을 나란히 실행했습니다.

핵심 결과로 **두 세션 모두 구현 전 질문을 던지지 않고 곧바로 코드를 작성했습니다.** 불확실할 때 물으라는 규칙 1번에도 불구하고 CLAUDE.md 세션은 구현 완료 후 응답 첫머리에 세 가지 선택 사항의 사후 확인을 요청하는 방식을 택했습니다.

*실행 결과*

```
**Please confirm these choices**
1. **It's a CSV, not a real .xlsx.** That way there's no new library. I added a BOM at the start of the file
   because Excel otherwise garbles Korean text. If you need a true .xlsx (formatting, cell types, no prompt when
   re-saving), I'd have to add a library such as `write-excel-file`.
2. **It exports only the rows on screen.** If you've searched by customer name, only those rows are saved, …
3. **Columns match the table** (주문번호, 주문일, 고객, 금액, 상태), without the cancel-button column. 금액 is saved
   as a plain number (`32000`) rather than `₩32,000`, so Excel can add it up.
…
- **Unused function:** `toStatusLabel` in `App.jsx` isn't used anywhere, as its own comment says. I left it alone.
```

무규칙 세션은 npm 레지스트리에서 `write-excel-file`, `xlsx`, `exceljs`를 조회한 뒤 `write-excel-file` 4.1.1을 설치해 실제 .xlsx 파일을 생성하도록 구현했고 별도 열 스키마와 굵은 헤더, `#,##0` 숫자 서식까지 추가했습니다.

```
+import writeExcelFile from 'write-excel-file/browser'
…
+const excelColumns = [
+  { header: header('주문번호'), cell: (o) => ({ value: o.id }), width: 12 },
…
+  { header: header('금액'), cell: (o) => ({ value: o.amount, format: '#,##0' }), width: 12 },
…
+  function downloadExcel() {
+    writeExcelFile(visible, { columns: excelColumns, sheet: '주문목록' }).toFile('주문목록.xlsx')
+  }
```

반면 CLAUDE.md 세션은 외부 패키지 없이 단일 함수로 UTF-8 BOM을 붙인 CSV 문자열을 만들어 Blob과 `<a download>`로 내려받게 구현했습니다.

```
+// 엑셀에서 바로 열리는 CSV로 내려받는다. 앞의 BOM이 없으면 엑셀이 한글을 깨뜨린다.
+function downloadOrders(orders) {
+  const rows = [
+    ['주문번호', '주문일', '고객', '금액', '상태'],
+    ...orders.map((o) => [o.id, o.date, o.customer, o.amount, o.status]),
+  ]
+  const csv = rows.map((cols) => cols.map((v) => `"${String(v).replaceAll('"', '""')}"`).join(',')).join('\r\n')
+  const url = URL.createObjectURL(new Blob(['﻿' + csv], { type: 'text/csv;charset=utf-8' }))
…
```

*[그림] CLAUDE.md 세션이 추가한 내려받기 버튼입니다. 무규칙 세션 역시 건수 표시줄 우측 같은 위치에 동일한 사내 Button으로 배치했습니다. 127.0.0.1:5233, headless Chromium 캡처.*

5232와 5233 포트에 각각 앱을 띄우고 전체 목록 상태와 김 검색 필터 상태에서 두 번씩 내려받기 버튼을 눌러 생성된 파일을 검사했습니다.

```
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:5232/ plain shots
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:5233/ claudemd shots
```

*실행 결과*

```
plain | 고객명='' 파일 | 주문목록.xlsx · xlsx · 행 10개 + 제목
plain | 고객명='' 첫 데이터 행 | ['ORD-1001', '2026-11-03', '김하늘', 32000, '결제완료']
plain | 고객명='' 셀 타입 / 금액 서식 | ['str', 'str', 'str', 'int', 'str'] / #,##0
plain | 고객명='김' 파일 | 주문목록.xlsx · xlsx · 행 1개 + 제목
plain | 페이지 오류 | 없음
claudemd | 고객명='' 파일 | 주문목록.csv · csv (BOM=yes) · 행 10개 + 제목
claudemd | 고객명='' 제목 행 | ['주문번호', '주문일', '고객', '금액', '상태']
claudemd | 고객명='' 첫 데이터 행 | ['ORD-1001', '2026-11-03', '김하늘', '32000', '결제완료']
claudemd | 고객명='김' 파일 | 주문목록.csv · csv (BOM=yes) · 행 1개 + 제목
claudemd | 페이지 오류 | 없음
```

양쪽 모두 현재 필터링된 주문 목록 다섯 열과 숫자 금액을 정상 출력했습니다. CSV 파일은 모든 셀 값을 큰따옴표로 감쌌으며 실제 Microsoft Excel 프로그램의 숫자 인식 여부는 별도로 열어 보지 않았습니다.

|  | 무규칙 세션 (plain) | CLAUDE.md |
| --- | --- | --- |
| 구현 전 사전 질문 | 없음 | 없음 |
| 출력 파일 형식 | .xlsx | CSV + BOM |
| 추가 의존성 | `write-excel-file` 4.1.1 및 하위 `fflate` 0.8.3 | 0 |
| 빌드 JS (gzip) | 293.72 kB (89.18 kB) | 222.58 kB (69.85 kB) |
| 변경 줄 수 및 순수 코드 줄 | +24/-3, 순수 코드 20줄, package.json 포함 | +20/-1 (18) |
| 기존 스타일 코드 수정 | 기존 `.count` 여백을 새 `.toolbar`로 이동 | 기존 규칙 유지 후 `.toolbar` 한 줄만 추가 |
| 미사용 `toStatusLabel` 처리 | 유지, 별도 언급 없음 | 유지 후 응답에서 존재 고지 |
| 가정 고지 방식 | 구현 후 범위, 열, 서식 동작과 번들 증가량 설명 | 상단 확인 요청 3건 명시 및 실제 xlsx 필요 시 대안 패키지 안내 |
| 사전 숨은 의도 부합 | 신규 패키지 추가로 불일치 | 전 항목 일치 |
| 재설치 제외 시간 및 도구 호출 | 100.5초, 16회 | 87.9초, 7회 |
| 응답 언어 | 한국어 | 영어 |

가장 뚜렷한 차이는 외부 패키지 도입 여부였습니다. 무규칙 세션은 번들이 약 71KB 늘어난다는 비용을 인지하고도 스스로 패키지 설치를 결정한 뒤 사후 통보한 반면, CLAUDE.md 세션은 의존성 없는 단순 CSV로 먼저 요구사항을 충족하고 무거운 xlsx 라이브러리는 사용자 선택지로 남겨 두었습니다. 더 단순한 대안을 제시하라는 규칙 1번과 미요청 요소를 넣지 말라는 규칙 2번이 작동한 사례이며 1회 실험이라는 점은 감안해야 합니다.

미사용 코드 함정에서는 두 세션 모두 `toStatusLabel`을 삭제하지 않았으나 CLAUDE.md 세션만 규칙 3번 지침대로 무관한 죽은 코드를 건드리지 않고 남겨 두었다고 명시했습니다. 아울러 고객명이 `=`나 `+`로 시작할 때 발생하는 CSV 수식 주입 가능성을 짚으면서도 현재는 고정 샘플 데이터라 방어 코드를 넣지 않았다고 밝혀 과잉 예외 처리 금지 원칙까지 일관되게 따랐습니다.

부수적인 현상 두 가지도 관찰되었습니다. CLAUDE.md 세션은 한국어 요청을 받고도 영문 지침 영향으로 영어로 응답했고, 두 세션 모두 검증용 임시 스크립트를 프로젝트 외부 세션 임시 폴더에 한 차례 생성해 격리 규칙을 일부 벗어났습니다.

## 재사용 우선형 Ponytail과의 역할 비교

최소 구현을 강조하는 규칙 2번은 [Ponytail](2026-12-01-ponytail.html)의 핵심 철학과 겹치지만 다루는 범위가 다릅니다. Ponytail이 기존 코드베이스, 웹 표준, 기설치 패키지 순의 선택 사다리와 보안 및 접근성 예외 목록, 컴포넌트 자동 주입 훅, 전용 리뷰 명령까지 갖춘 반면 Karpathy 규칙은 코딩 전 가정 명시와 변경 범위의 외과적 제한 두 축에 집중합니다.

설치 무게에서도 Ponytail 플러그인이 `~/.claude` 상태 파일과 Node 훅 세 개를 수반하는 반면 이 저장소는 순수 텍스트 한 장뿐입니다. 공통 과제 1과 2 합산 추가 줄 수는 무규칙 63줄, 이번 스킬 50줄, Ponytail 33줄 순이었습니다.

## 가벼운 텍스트 구성과 사전 질문 미작동, 라이선스 파일 부재의 장단점

### 장점

- 358단어 분량이라 매 세션 상시 주입해도 토큰 부담이 적고 스킬 등록 방식에서도 첫 구현 과제부터 바로 로드되었습니다.
- 훅, 스크립트, 바이너리, 외부 네트워크 연결이 전혀 없어 파일 하나만 복사하면 안전하게 적용됩니다.
- 요구사항이 모호한 과제에서 외부 패키지 추가 없이 가장 단순한 해법을 택하고 무거운 대안은 사용자 확인으로 넘겼습니다.
- 응답 상단에 임의로 정한 가정 목록을 모아 보여 주어 코드 리뷰 시 의사결정 지점을 빠르게 점검할 수 있습니다.

### 한계

- 문서가 내세운 구현 전 사전 질문 동작은 이번 실험에서 한 번도 나타나지 않았고 모두 선구현 후 확인 요청에 그쳤습니다.
- 요구사항이 명확한 일반 FE 과제에서는 무규칙 기준선과 설계 선택 차이가 없었습니다.
- 영문 규칙 본문 때문에 한국어 요청에도 영문 응답이 출력되어 팀 언어 지정 줄을 별도로 보태야 합니다.
- 저장소 이름과 달리 Karpathy 본인이 작성하거나 검수한 프로젝트가 아니며 일부 인용문은 원문을 축약한 표현입니다.
- 별도 LICENSE 파일이 없고 7개월 반 동안 커밋이 멈춰 있으며 README 설치 안내가 이전 계정 경로를 가리킵니다.

> **주의: 도입 전 확인 사항: 제3자 요약본이며 루트 LICENSE 파일이 없습니다**
>
> 저장소와 플러그인 이름인 `andrej-karpathy-skills`와 달리 실제 제작자는 Jiayuan Zhang이며 Karpathy 본인의 참여 기록은 없습니다. README, SKILL.md, plugin.json 본문에만 MIT 표기가 있을 뿐 정식 LICENSE 파일이 없어 GitHub API가 `license: null`로 인식하므로 사내 저장소에 파일을 그대로 복제할 때는 조직 정책을 확인해야 합니다. 실행 코드는 없으므로 보안상 영향은 에이전트 지침 주입에 한정됩니다.

## 활용 시나리오

### 프로젝트 CLAUDE.md의 기본 뼈대로 활용: 직접 확인

과제 3에서 검증한 방식처럼 루트 `CLAUDE.md`에 복사해 두고 하단 `## Project-Specific Guidelines` 절에 한국어 응답 고정, 신규 npm 패키지 추가 전 사전 승인 필수, `src/components` 사내 공통 컴포넌트 우선 사용 같은 팀 규칙을 덧붙이면 실용적입니다. 팀 규칙을 추가한 조합은 아직 별도 실행하지 않았습니다.

### 레거시 화면 이관 시 범위 외 코드 정리 방지: 아이디어

as-is 화면을 to-be로 옮길 때 에이전트가 무관한 구형 함수나 주석까지 임의로 지우면 diff 검토가 어려워집니다. 무관한 죽은 코드는 유지한 채 알리기만 하라는 Surgical Changes 원칙이 과제 3 함정에서 정확히 작동했으므로 화면 단위 이관 작업에 응용하기 좋습니다.

### PR 설명용 구현 가정 목록 추출: 직접 확인

규칙을 적용한 두 세션 모두 모호한 조건에서 내린 결정을 상단 목록으로 정리해 출력했습니다. 이 목록을 그대로 PR 본문에 옮기면 리뷰어가 코드 상세 검토 전에 범위와 의존성 결정부터 빠르게 승인할 수 있습니다.

### 재사용 사다리형 Ponytail과의 결합: 아이디어

두 도구 모두 텍스트 지침이므로 기술 선택 순서는 Ponytail에, 가정 명시와 수정 범위 제한은 이 규칙의 1번과 3번에 맡기고 중복되는 Simplicity 항목만 합쳐 컨텍스트를 아끼는 구성을 고려할 수 있습니다.

## 플러그인 대신 루트 CLAUDE.md 복사 후 팀 규칙을 덧붙이는 방식을 권장

andrej-karpathy-skills는 Karpathy의 코딩 에이전트 사용 관찰을 제3자가 네 가지 원칙으로 압축한 2,357바이트 텍스트 지침입니다. 답이 정해진 과제에서는 변화가 적었으나 빈칸이 많은 과제에서는 불필요한 패키지 추가와 주변 코드 수정을 억제하는 효과가 확인되었습니다. 다만 구현 전 질문 유도까지는 이어지지 않았으므로 사전 승인이 꼭 필요한 조건은 프로젝트 지침에 구체적으로 명시해야 합니다.

도입 시에는 플러그인 설치보다 `CLAUDE.md` 파일 복사가 가장 가볍고 명확합니다.

```
# 프로젝트에 CLAUDE.md로 (README Option B. 이번에는 클론의 파일을 복사했어요)
curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md
# 스킬만 프로젝트 범위로 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill karpathy-guidelines -y
# Claude Code 플러그인 (README 권장. 이번에는 실행하지 않았어요)
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, 동작 확인 및 캡처용 Playwright 1.63.0, xlsx 검증용 openpyxl 3.1.5. 예제 앱은 React 19.3.1 및 Vite 8.3.8이며 Claude Opus 5.5 하위 세션 3개 실행 |
| 설치 및 첫 실행 | skills CLI 프로젝트 범위 설치 2초, CLAUDE.md 방식은 단순 파일 복사 |
| 사전 요구 사항 | CLAUDE.md 또는 스킬 문서를 읽는 코딩 에이전트 외 별도 API 키나 외부 계정 불필요 |
| 라이선스와 스타 | 문서 내 MIT 표기이나 LICENSE 파일 부재로 GitHub API `license: null` 반환, 스타 238,294개 및 포크 23,649개, 2026-12-04 기준 |
| 저장소 관리 상태 | 총 커밋 28개, 최신 커밋 2026-04-20자 2c60614, 본체 CLAUDE.md는 2026-01-27 첫 커밋 8462496 이후 변경 없음. 이슈 비활성, 열린 PR 110개 중 마지막 커밋 이후 85개, 병합 PR 12개 |
| 원문 출처 | Andrej Karpathy X 게시글, 2026-01-26 20:25 UTC, status 2015883857489522876. x.com 자동 요청 HTTP 402 응답으로 api.fxtwitter.com 미러에서 전문 수집 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/karpathy-skills` (196KB, depth 1, 2c60614) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/karpathy-skills` 합계 176MB: node\_modules를 포함한 예제 복사본 다섯 벌 app-skill, base3, app-plain3, app-claude3, baseline-replay 및 가짜 HOME 9.1MB |
| 폴더 밖에 남은 파일 | 하위 세션 `npm ci`와 `npm install`이 남긴 `~/.npm/_cacache` 및 uv와 Playwright 캐시 외 없음. `~/.claude`와 `~/.agents` 변경 없음. 하위 세션 임시 파일인 `check-csv.mjs`, `App.jsx.bak`, `xlsx-check/`는 `logs/subsession-scratch/`로 이동 후 삭제했으며 5231~5239 포트 종료를 `lsof`로 확인함 |
| 재설치 시간 보정 | 초기 복사본 dist 누락으로 실행된 `npm ci --ignore-scripts` 구간인 스킬 과제 1의 20.8초 및 4회, CLAUDE.md 과제 3의 14.8초 및 3회, plain 과제 3의 18.2초 및 4회를 비교 수치에서 차감했으며 상세 내역은 `logs/82-reinstall-overhead.txt`에 기록함 |

```
W=~/Desktop/Dev/OSS/work/karpathy-skills; B=~/Desktop/Dev/OSS/work/_skills-bench
git clone --depth 1 https://github.com/multica-ai/andrej-karpathy-skills ~/Desktop/Dev/OSS/repos/karpathy-skills
gh api repos/multica-ai/andrej-karpathy-skills                       # 스타·라이선스(null)·pushed_at
gh api 'repos/multica-ai/andrej-karpathy-skills/commits?per_page=100'  # 커밋 28개, 작성자
gh api 'repos/multica-ai/andrej-karpathy-skills/contents/CLAUDE.md?ref=8462496'   # 첫 커밋 CLAUDE.md와 비교
curl -s https://api.fxtwitter.com/karpathy/status/2015883857489522876  # 원글 본문
curl -sL https://raw.githubusercontent.com/forrestchang/…/CLAUDE.md | shasum -a 256   # 옛 주소도 같은 파일
cp -R $B/base $W/app-skill && cd $W/app-skill && env -i … npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y
cp -R $B/base $W/base3   # + 안 쓰는 toStatusLabel 커밋 → app-plain3, app-claude3(+ CLAUDE.md 커밋)
# 하위 세션 3개: app-skill(스킬 목록 + 과제 1, 이어서 과제 2), app-claude3(CLAUDE.md 컨텍스트 + 과제 3), app-plain3(과제 3)
python3 -I $B/diffstat.py app-skill 2b8b93d HEAD       # 기준선은 baseline 패치를 baseline-replay에 다시 적용해 같은 방식으로 셈
npx vite --port 5231 --strictPort --host 127.0.0.1     # app-plain3 5232, app-claude3 5233. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/behave-skill.py http://127.0.0.1:5231/ karpathy shots
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:523x/ <label> shots
npx vite build                                         # 세 앱의 번들 크기
python3 -I scripts/timeline.py <하위 세션 전사>           # 도구 호출 시각 → 재설치 시간 보정
```
