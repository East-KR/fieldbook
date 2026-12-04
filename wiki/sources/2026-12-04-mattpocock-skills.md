---
name: 2026-12-04-mattpocock-skills
description: "원문 글: Matt Pocock의 에이전트 스킬. mattpocock/skills는 TypeScript 교육자 Matt Pocock이 매일 쓴다는 에이전트 스킬 40개를 모아 둔 레포예요. 계획을 캐묻는 grilling부터 스펙·티켓 쪼개기, TDD, 버그 진단, 두 갈래 코드 리뷰까지 작은 SKILL.md 하나하나에 나눠 담았어요."
metadata:
  type: "article"
  title: "Matt Pocock의 에이전트 스킬"
  date: "2026-12-04"
  repo: "mattpocock/skills"
  tags: ["AI×FE", "에이전트 스킬", "플랜 리뷰", "Git"]
  reading_minutes: 27
  byline: "github.com/mattpocock/skills 읽는 데 27분 v1.3.2 · 소스 58af1d7"
  human_page: "../../site/2026-12-04-mattpocock-skills.html"
---

# Matt Pocock의 에이전트 스킬

mattpocock/skills는 TypeScript 교육자 Matt Pocock이 매일 쓴다는 에이전트 스킬 40개를 모아 둔 레포예요. 계획을 캐묻는 grilling부터 스펙·티켓 쪼개기, TDD, 버그 진단, 두 갈래 코드 리뷰까지 작은 SKILL.md 하나하나에 나눠 담았어요.

## 요약

mattpocock/skills는 Matt Pocock이 매일 쓴다는 에이전트 스킬 40개를 작은 SKILL.md로 나눠 둔 레포예요. 사람이 직접 부르는 계획 절차와 버그 신고에서는 효과가 분명했지만 기능 과제를 그냥 시키면 스킬 없을 때와 같았어요.

**판정: 조건부로 추천해요** `/grill-me`·`/to-spec`을 직접 부르거나 버그 신고처럼 설명에 딱 맞을 때 행동이 바뀌어요. 깔아 두기만 해서는 달라지지 않았고요. 실제 Claude Code 런타임이 아니라 같은 모델의 하위 세션으로 흉내 낸 1회 실험이에요.

### 사람이 부르는 주 흐름

1. **`/setup-matt-pocock-skills`**: 레포마다 한 번, 트래커와 라벨, 도메인 문서 위치를 정해요.
2. **`/grill-me`**: 코드부터 읽고 추천 답을 단 질문을 라운드마다 번호를 붙여 물어요.
3. **`/to-spec`**: 테스트 경계(seam)를 먼저 확인받고 스펙을 써요.
4. **`/to-tickets`**: 막는 관계를 적은 수직 슬라이스 티켓으로 쪼개요.
5. **`/implement`**: 티켓마다 `tdd`와 `code-review`를 불러요. 이번에는 돌리지 않았어요.

### 좋은 말 모음일까, 실제로 달라질까

코딩 에이전트를 쓰다 보면 자주 아쉬운 게 두 가지 있어요. 원하는 걸 다 말하지도 않았는데 빈칸을 제멋대로 채워 버리는 것, 그리고 버그를 보면 재현도 하기 전에 "아마 이것 때문"이라며 고쳐 버리는 거예요.

mattpocock/skills는 이 두 문제를 정면으로 다루는 스킬 묶음이에요. README 첫 줄이 "vibe coding이 아니라 진짜 엔지니어링에 매일 쓰는 스킬"이고, 별은 2026-12-04 기준 338,602개예요. 다만 목록만 봐서는 좋은 말 모음처럼 보이기도 하죠. 그래서 같은 예제 앱에 같은 과제를 주고 에이전트가 실제로 뭘 다르게 하는지 확인해 봤어요.

- 40 개: 레포에 든 스킬. SKILL.md를 다 합치면 182KB
- 27 개: Claude Code 플러그인에 들어가는 승격된 스킬
- 16 / 11 개: 27개 중 사람이 부르는 것 / 모델이 고를 수 있는 것
- 1.5 초: skills CLI로 예제 프로젝트에만 27개 설치 (436KB)

훅도 텔레메트리도 설치 스크립트도 없었어요. 스킬 안에 든 실행 파일은 네 개, 합쳐서 15KB고요.

### 사람이 부르는 스킬, 모델이 고르는 스킬

이 레포는 호출 방식을 알고 나면 훨씬 쉽게 읽혀요. SKILL.md 머리말에 `disable-model-invocation: true`가 있으면 사람이 `/grill-me`처럼 입력할 때만 켜져요. 이 줄이 없으면 에이전트가 설명을 보고 알아서 고를 수 있고요.

둘 사이에는 규칙이 하나 있어요. 사람이 부르는 스킬은 모델이 고르는 스킬을 부를 수 있지만, 다른 사람용 스킬은 부르지 못하거든요. `/grill-me` 본문이 한 줄뿐인 것도 그래서예요. 실제 내용은 `grilling`에 있고 `grill-me`는 입구 역할만 하죠.

**사람이 부르는 16개**

- `/이름`을 입력해야만 켜져요
- `grill-me`, `to-spec`, `to-tickets`, `setup-matt-pocock-skills`
- 넓은 일을 절차로 묶어 뒀어요

**모델이 고르는 11개**

- 설명을 보고 에이전트가 스스로 골라요
- `grilling`, `tdd`, `diagnosing-bugs`, `code-review`
- 트리거가 좁게 적혀 있어요

조건부터 밝혀 둘게요. 실제 Claude Code 런타임은 띄우지 않았어요. 같은 모델인 Claude Opus 5.5의 하위 세션에 스킬 이름과 설명만 보여 주고, 맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따르라고 했어요. 하위 세션은 모두 세 개였고요.

### 기능 과제에서는 아무 스킬도 고르지 않았어요

첫 세션에는 공통 과제 task1을 줬어요. 주문 조회 화면에 주문일 기간 필터를 넣는 일이에요. 답 끝에 읽은 SKILL.md를 적게 했는데 돌아온 건 `SKILLS-USED: none`이었죠. `tdd`의 설명이 "사용자가 테스트 먼저 만들기를 원하거나"로 시작하니 이 문장에는 걸리지 않은 거예요.

결과물도 스킬 없는 기준선과 거의 같았어요. 사내 Input에 `type="date"`를 쓴 것, 문자열로 날짜를 비교한 것까지 똑같았고요. 추가 줄은 기준선 +11, 스킬 세션 +15였는데 headless로 돌린 날짜 필터 7줄은 한 글자도 다르지 않았어요.

*[그림] 스킬 목록을 준 세션의 task1 결과에 11-10~11-20을 넣은 화면. 기준선과 다른 곳은 오른쪽 "기간 초기화" 버튼뿐이에요.*

이 레포가 그리는 흐름에서 `tdd`는 `/implement`가 티켓마다 부르는 스킬이에요. TDD를 원한다면 요청에 "테스트 먼저"라고 쓰거나 `/tdd`를 직접 부르는 게 맞아요. 1회 결과라는 점도 감안해 주세요.

### 버그 신고에는 재현부터 했어요

두 번째 세션에는 일부러 시간대 버그를 심은 복사본을 줬어요. 한국에서는 `toDay('2026-11-15')`가 `'2026-11-14'`가 되는 실수인데, UTC 환경에서는 아예 재현되지 않아요. 세션에는 스킬 목록과 버그 신고 문장만 줬고 "diagnose"라는 낱말도 넣지 않았어요.

세션은 첫 도구 호출로 `diagnosing-bugs/SKILL.md`부터 읽더라고요. 그러고는 원인을 말하기 전에 재현 스크립트를 짜서 시간대 셋에서 돌렸어요. KST에서는 빨갛고 UTC·LA에서는 초록이라는 걸 확인한 뒤에야 변환 함수 하나까지 좁혔죠.

*[그림] 버그를 넣은 복사본. 시작·종료를 2026-11-15로 고르면 ORD-1005가 있는데도 0건이에요*

*[그림] diagnosing-bugs 세션이 고친 뒤 같은 조작. ORD-1005 한 건이 나와요*

테스트 러너가 없는 프로젝트라 세션은 `node --test`를 넣고 테스트 파일 첫 줄에서 시간대를 고정했어요. 제가 다시 확인해 보니 버그가 있는 쪽은 `TZ=UTC`에서도 4개 모두 실패하고, 고친 쪽은 4개 모두 통과했어요. 여기까지 68.4초가 들었고요.

아쉬운 점도 있었어요. 가설 3~5개를 순위와 함께 내라는 단계를 건너뛰면서 이유를 적지 않았거든요. 재현 스크립트도 프로젝트 밖 임시 폴더에 써서 세션 규칙을 어겼어요.

### 모호한 요청 한 줄이 질문 24개가 됐어요

세 번째 세션에서는 README가 안내하는 순서를 그대로 따라갔어요. `/setup-matt-pocock-skills`에서 트래커를 로컬 마크다운으로 고른 뒤, `/grill-me`에 일괄 취소라는 모호한 요청 하나를 던졌죠. 세션은 질문하기 전에 하위 에이전트를 띄워 코드에서 사실부터 모았어요.

질문 수준이 꽤 좋았어요. README의 "레거시 주문관리 화면을 React로 옮기는 중"이라는 한 줄을 보고 Q1에서 "레거시에 같은 기능이 있었나"부터 물었거든요. Q4에서는 검색으로 숨은 선택분이 취소되는 사고를 미리 꺼냈고요. 질문마다 추천 답이 달려 있어서 첫 라운드에서 저는 Q3 하나만 뒤집고 나머지는 "네"로 답했어요.

- 24 개: `/grill-me`가 세 라운드에 걸쳐 물은 질문 (1회)
- 144 줄: `/to-spec`이 쓴 스펙. 사용자 스토리 32개 (1회)
- 4 개: `/to-tickets`가 남긴 티켓 파일, 합계 65줄 (1회)
- 약 13 분: setup부터 티켓 네 개까지 하위 세션 시간 (1회)

`/to-spec`은 스펙을 쓰기 전에 테스트 경계부터 확인받았고, `/to-tickets`는 파일을 쓰기 전에 쪼갠 안부터 보여 줬어요. 마지막 답에는 02번 티켓만 끝난 상태로 쓰면 검색 결과 밖 주문도 취소될 수 있다는 경고까지 붙어 있었어요. 티켓 사이의 빈틈을 스스로 찾아낸 거죠.

다만 길어요. 문서도 "40개 질문에 '네'만 하면 결정한 게 없다"고 경고하거든요. 티켓을 `/implement`로 구현하는 데까지는 가지 않았어요.

### git 가드 훅은 다른 철자에 뚫려요

`git-guardrails-claude-code`는 하위 세션 없이 제가 SKILL.md 단계를 따라 했어요. 507바이트짜리 스크립트를 새 복사본의 프로젝트 설정에만 훅으로 넣고, Claude Code가 보내는 것과 같은 모양으로 명령 25개를 넣어 봤죠.

스킬 목록에 있는 7개는 모두 막혔고 평범한 명령 4개는 통과했어요. 문제는 그 사이에서 드러났어요. 문자열이 들어 있는지만 보는 검사라, 같은 뜻을 다른 철자로 쓰면 그대로 지나가더라고요.

**막아야 하는데 통과**

- `git -C . push`
- `git clean -xdf`
- `git checkout -- .`
- `jq`가 PATH에 없으면 전부 통과

**막지 말아야 하는데 막힘**

- 커밋 메시지 속 "git push"
- grep 인자에 든 "git push"
- `.eslintrc.json`처럼 점으로 시작하는 파일 이름

에이전트가 습관처럼 치는 `git push`를 한 번 멈춰 세우는 데는 충분해요. 하지만 정말 막아야 한다면 권한 설정의 deny 규칙이나 서버 쪽 브랜치 보호를 같이 써야 해요.

### 깔아 두는 묶음이 아니라 부르는 절차예요

같은 날 같은 실험대에 올린 Addy Osmani의 agent-skills와는 결과가 반대로 나왔어요. 그쪽은 스킬 목록만 줘도 task1에서 스킬 하나를 스스로 골랐는데, 이쪽 세션은 아무것도 고르지 않았죠. 넓은 일을 사람이 부르는 절차로 묶은 차이 때문으로 보여요. 과제당 1회라 추정이에요.

그러니 이 레포는 사람이 흐름을 알고 직접 불러야 해요. 그렇게 쓰니 버그 신고 한 줄에서 재현과 회귀 테스트, 수정까지 나왔고 모호한 요청 한 줄은 스펙 하나와 티켓 네 개가 됐어요.

**Addy Osmani의 agent-skills**

- 넓은 설명의 model-invoked 스킬이 많아요
- `frontend-ui-engineering`을 스스로 골랐어요
- 추가 줄 11 → 52 (그 글 기준, 1회)

**mattpocock/skills**

- 넓은 일은 사람이 부르는 절차로 묶었어요
- 아무 스킬도 고르지 않았어요
- 추가 줄 11 → 15 (1회)

### 써 보니

**된 것**

- 버그 신고에 `diagnosing-bugs`를 스스로 골라 재현부터 했어요
- 셸이 UTC여도 빨갛게 되는 회귀 테스트를 남겼어요
- 질문이 구체적이었어요. 레거시 기준, 검색으로 숨은 선택분
- 스펙 144줄과 막는 관계가 적힌 티켓 네 개가 나왔어요

**안 된 것 · 아쉬운 것**

- 기능 과제(task1)에서는 `tdd`를 고르지 않았어요
- 가설 단계를 이유 없이 건너뛰었어요
- 재현 스크립트를 프로젝트 밖 임시 폴더에 썼어요
- git 가드 훅은 다른 철자로 쉽게 우회돼요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 모호한 기능 요청을 스펙·티켓으로 정리하고 싶을 때
- "제 PC에서는 안 나요" 같은 시간대·환경 버그
- 원격 트래커 없이 로컬 마크다운으로 티켓을 둘 때

**이럴 땐 글쎄요**

- 깔아 두기만 하면 알아서 좋아지길 바랄 때
- git 사고를 확실히 막는 장치가 필요할 때

### 어디에 써먹을 수 있을까

- **시간대나 브라우저에 따라 나는 버그를 신고받을 때** [해 봤어요]: `diagnosing-bugs`로 여러 시간대에서 재현하고 시간대를 고정한 회귀 테스트를 남겼어요. 브라우저가 필요한 버그는 이번에 해 보지 않았어요.
- **새 화면 요구사항을 개발 전에 캐물을 때** [해 봤어요]: 에이전트가 "이전 화면에 같은 기능이 있었나" 같은 질문을 먼저 꺼내요. 동작 메모를 문서로 남기는 `/grill-with-docs`는 해 보지 않았어요.
- **로컬 마크다운으로 화면 단위 티켓을 쪼갤 때** [일부만 해 봤어요]: `.scratch/<기능>/`에 스펙과 티켓 파일을 두고 다음 세션에 넘길 수 있어요. 티켓을 `/implement`로 구현하는 데까지는 가 보지 못했어요.
- **에이전트의 git 사고를 줄이고 싶을 때** [해 봤어요]: 가드레일 훅이 `git push`와 `reset --hard`를 멈춰 세워요. 우회가 돼서 권한 deny 규칙이나 브랜치 보호를 대신하지는 못해요.

### 설치 전에 알아 둘 것

- [중간] 트래커를 GitHub·GitLab으로 고르면 `to-spec`·`to-tickets`·`triage`가 실제 저장소에 이슈와 라벨을 올려요. 남의 레포를 클론한 폴더에서는 조심하세요
- [중간] `git-guardrails-claude-code`는 우회가 쉽고 `jq`가 없으면 그냥 통과시켜요
- [중간] skills CLI는 기본으로 사용 기록을 보내요. `DISABLE_TELEMETRY=1`을 붙이세요
- [낮음] 메인테이너용 `scripts/link-skills.sh`는 같은 이름의 기존 스킬 폴더를 `rm -rf`로 지워요

### 바로 시작하려면

처음이라면 `diagnosing-bugs`와 `grilling`/`grill-me` 두 개만 프로젝트에 넣어 보세요.

```
# 프로젝트 범위, 텔레메트리 끔
DISABLE_TELEMETRY=1 npx skills@1.9.1 add mattpocock/skills --agent claude-code --skill diagnosing-bugs grilling grill-me
# 에이전트에서
/grill-me 만들고 싶은 기능 한 줄
```

## 세 줄 요약

- 스킬 40개 가운데 27개가 Claude Code 플러그인에 들어가는데, 그중 16개는 사람이 `/이름`으로 불러야만 켜져요. 훅도 텔레메트리도 설치 스크립트도 없고 번들 스크립트는 셸 템플릿 몇 개가 전부예요.
- 작은 React 주문 화면에서 돌려 보니, 버그 신고를 받은 하위 세션은 스스로 `diagnosing-bugs`를 골라 재현 스크립트 → 실패하는 테스트 → 수정 순으로 시간대 버그를 잡았어요. 기간 필터 과제(task1)에서는 `tdd`를 고르지 않아 스킬 없는 기준선과 결과가 거의 같았고요. `/grill-me`는 코드부터 읽고 추천 답을 단 질문 24개를 세 라운드에 나눠 물었는데, 이어 부른 `/to-spec`·`/to-tickets`가 스펙 하나와 티켓 네 개를 로컬 마크다운으로 남겼어요.
- 모호한 기능 요청을 스펙과 티켓으로 정리하고 싶은 FE 개발자에게 잘 맞아요. git 가드레일 훅은 목록에 있는 명령은 막아도 `git -C . push` 같은 다른 철자는 그냥 통과시키고 커밋 메시지 속 "git push"는 막아 버려요. 안전장치가 아니라 실수를 줄여 주는 정도로 보세요.

코딩 에이전트를 쓰다 보면 자주 아쉬운 게 두 가지 있어요. 원하는 걸 다 말하지도 않았는데 에이전트가 빈칸을 제멋대로 채워 버리는 것, 그리고 버그를 보면 재현도 하기 전에 코드부터 읽고 "아마 이것 때문"이라며 고쳐 버리는 거예요. 레거시 화면을 새 스택으로 옮길 때도 사정은 같죠. 요구사항은 화면 하나에 숨어 있고 버그는 특정 환경에서만 나거든요.

mattpocock/skills는 바로 이 두 문제를 정면으로 다루는 스킬 묶음이에요. README 첫 줄이 "vibe coding이 아니라 진짜 엔지니어링에 매일 쓰는 스킬"이고 별은 2026-12-04 기준 338,602개로 33만 개를 넘었어요. 다만 스킬 목록만 봐서는 좋은 말 모음처럼 보이기도 해서, 같은 예제 앱에 같은 과제를 주고 "이 스킬을 넣으면 에이전트가 실제로 뭘 다르게 하나"를 확인해 봤어요.

## 스킬 40개, 사람이 부르는 것과 모델이 고르는 것

레포는 `skills/` 아래에서 버킷 폴더로 나뉘어요. 매일 쓰는 `engineering/` 20개와 `productivity/` 7개가 "승격된" 스킬인데, Claude Code 플러그인(`.claude-plugin/plugin.json`)에는 이 27개만 들어가요. 드물게 쓰는 동결 상태의 `misc/` 4개와 베타인 `in-progress/` 9개는 skills CLI로 따로 골라 설치해야 하고요. SKILL.md를 전부 합치면 182KB예요.

이 레포는 호출 방식을 알고 나면 훨씬 쉽게 읽혀요. SKILL.md 머리말에 `disable-model-invocation: true`가 있으면 사람이 `/grill-me`처럼 입력할 때만 켜지는 "user-invoked" 스킬이에요. 이 줄이 없으면 에이전트가 설명을 보고 알아서 고를 수 있는 "model-invoked" 스킬이 되고요. 승격된 27개 중 16개가 user-invoked, 11개가 model-invoked예요. 둘 사이에는 규칙이 하나 있어요. user-invoked 스킬은 model-invoked 스킬을 부를 수 있지만 다른 user-invoked 스킬은 부르지 못하거든요. `/grill-me`의 본문이 한 줄뿐인 것도 그래서예요.

```
---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".
```

실제 내용은 model-invoked 스킬인 `grilling`에 들어 있고 `grill-me`는 사람이 들어가는 입구 역할만 해요. 용어집과 ADR을 같이 남기는 `grill-with-docs`, 그리고 `triage`와 `wayfinder`도 같은 `grilling`을 가져다 써요. 라우터 스킬 `ask-matt`가 그리는 주 흐름은 이렇게 생겼어요.

```
/grill-with-docs (또는 /grill-me)  →  /to-spec  →  /to-tickets
    →  /implement (안에서 tdd → code-review)  →  /retro
버그가 났을 때:  diagnosing-bugs  →  (고칠 자리가 없으면) /improve-codebase-architecture
```

이번에 살펴본 대표 스킬이 무엇을 시키는지는 SKILL.md 문장 그대로 보는 게 가장 정확해요.

| 스킬 | 호출 | 핵심 지시 (SKILL.md에서) |
| --- | --- | --- |
| `grilling` | 모델 | 결정을 트리로 보고 지금 물을 수 있는 질문(frontier)을 한 라운드에 모두, 번호를 붙여 묻는다. 질문마다 추천 답을 달아 "yes"라고만 하면 추천 답을 받아들이게 쓴다. 사실은 fresh context 하위 에이전트로 직접 찾고 사용자에게는 결정만 묻는다. |
| `tdd` | 모델 | "No test is written at an unconfirmed seam." 테스트할 경계(seam)를 먼저 적어 사용자 확인을 받은 뒤 테스트 하나 → 최소 구현 하나씩 수직 슬라이스로 나아간다. 리팩터링은 루프 밖 `code-review`로 뺐다. |
| `diagnosing-bugs` | 모델 | 6단계 가운데 1단계 "피드백 루프 만들기"에 무게가 실린다. 이 버그에서 빨갛게 되는 명령 하나를 실제로 돌려 보기 전에는 가설을 세우지 않는다. 가설은 순위를 매겨 3~5개 낸다. 디버그 로그에는 `[DEBUG-a4f2]` 같은 접두사를 붙여 두었다가 끝에 grep으로 지운다. |
| `code-review` | 모델 | 고정점 이후 diff를 Standards(레포 규칙 + Fowler 냄새 12개)와 Spec(원래 이슈) 두 갈래로 본다. 서로 오염되지 않도록 새 하위 에이전트 둘에게 따로 맡긴다. 두 결과는 합치지도, 순위를 다시 매기지도 않는다. |
| `to-spec` → `to-tickets` | 사람 | 대화 내용을 따로 인터뷰하지 않고 스펙으로 합성해 트래커에 올린다. 그 스펙을 "tracer bullet" 수직 슬라이스 티켓으로 쪼개고 티켓마다 막는 티켓(blocking edge)을 적는다. |
| `setup-matt-pocock-skills` | 사람 | 레포마다 한 번 돌린다. 이슈 트래커(GitHub, GitLab, 로컬 마크다운, 기타)와 트리아지 라벨, 도메인 문서 위치를 물어서 `CLAUDE.md`/`AGENTS.md`와 `docs/agents/*.md`에 적는다. |
| `git-guardrails-claude-code` | 모델 (misc) | 위험한 git 명령을 막는 PreToolUse 훅 스크립트를 프로젝트나 전역 `settings.json`에 붙인다. 플러그인에 들어 있지 않아 따로 설치해야 한다. |

이 밖에도 버릴 프로토타입으로 설계 질문에 답하는 `prototype`, deep module 어휘를 다루는 `codebase-design`, `GLOSSARY.md`와 ADR을 남기는 `domain-modeling`, PR 본문 모양을 잡는 `pr`이 있고 `handoff`·`teach`·`retro` 같은 스킬도 있어요. 스킬 폴더마다 Codex용 `agents/openai.yaml`이 같이 들어 있어서 Codex에서도 `allow_implicit_invocation: false`로 같은 호출 구분이 걸려요.

## 설치 방법과 같이 오는 파일

README가 안내하는 설치 방법은 에이전트마다 달라요. Claude Code는 스스로 업데이트되는 `claude plugin install mattpocock-skills@claude-plugins-official`을 쓰고 Codex·Copilot은 각자의 플러그인 마켓플레이스를 써요. 나머지 에이전트는 `npx skills@latest add mattpocock/skills`로 파일을 복사하고요. 플러그인과 skills.sh를 둘 다 설치하면 스킬이 두 번 보이니 하나만 고르라는 안내도 있어요. 설치가 끝나면 레포마다 `/setup-matt-pocock-skills`를 한 번 돌리라고 해요.

설치하기 전에 무엇이 같이 딸려 오는지부터 봤어요. v1.3.2인 루트 `package.json`의 스크립트는 changeset, 버전 동기화, 머리말 검사가 전부이고 preinstall·postinstall은 없어요. `plugin.json`에 훅이 없으니 플러그인을 켜도 세션 시작 때 무언가를 주입하거나 홈 폴더에 상태 파일을 쓰지 않아요. 레포 코드에 텔레메트리도 없어요. 스킬 안에 든 실행 파일은 네 개, 다 합쳐 15KB예요.

| 파일 | 하는 일 |
| --- | --- |
| `diagnosing-bugs/scripts/hitl-loop.template.sh` | 사람이 직접 눌러야 재현되는 버그용 대화형 셸 템플릿. `step`·`capture`로 입력을 받아 `KEY=VALUE`로 출력한다. |
| `wizard/template.sh` | 사람만 할 수 있는 단계(대시보드 설정, 비밀값 입력)를 안내하는 bash 마법사 템플릿. |
| `git-guardrails-claude-code/scripts/block-dangerous-git.sh` | PreToolUse 훅. 아래에서 직접 돌려 봤다. |
| `setup-ts-deep-modules/dependency-cruiser.config.cjs` | in-progress 스킬의 dependency-cruiser 설정. |

바깥에 무언가를 쓰는 건 오히려 스킬이 에이전트에게 시키는 명령 쪽이에요. 트래커를 GitHub로 고르면 `to-spec`·`to-tickets`·`triage`가 `gh issue create`·`gh label create`로 실제 저장소에 이슈와 라벨을 올리거든요. CHANGELOG 1.3.2에는 이 레포를 클론하거나 포크해서 작업하던 에이전트들이 자기 스펙과 티켓을 `mattpocock/skills`에 올려 버린 일(#541~#550)이 적혀 있어요. 지금 템플릿은 "사용자 자신의 저장소에만 올리고 첫 `gh issue create` 전에 대상 저장소를 확인하라"고 해요. `scripts/link-skills.sh`도 조심할 만해요. 메인테이너용 스크립트인데 `~/.claude/skills`와 `~/.agents/skills`에 같은 이름의 일반 폴더가 있으면 `rm -rf`로 지우고 심볼릭 링크로 바꿔요. 설치기가 아니라고 적혀 있으니 돌리지 않는 게 좋아요. 저도 코드만 읽었어요.

## 직접 써 봤어요

Apple M5 Pro 맥과 Node 22.23.3에서 했어요. 1.8MB짜리 클론(커밋 58af1d7)은 `repos/mattpocock-skills`에, 나머지는 모두 `work/mattpocock-skills` 안에 뒀어요. 플러그인 설치(`claude plugin install`)는 제 에이전트 설정을 바꾸기 때문에 하지 않았어요. 대신 Fieldbook 스킬 글들이 같이 쓰는 예제 `order-admin`을 복사해서 그 안에만 프로젝트 범위로 설치했어요. React 19.3.1 + Vite 8.3.8에 사내 공통 `Button`·`Input`, 주문 10건짜리 표가 있는 작은 앱이에요.

### 예제 프로젝트에만 27개 설치하기

플러그인에 든 것과 같은 27개를 skills CLI로 골라 설치했어요. skills CLI는 기본으로 skills.sh에 사용 기록을 보내기 때문에 `DISABLE_TELEMETRY=1`·`DO_NOT_TRACK=1`로 끄고 HOME도 작업 폴더 안의 가짜 HOME으로 바꿔 뒀어요.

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

설치는 1.5초 만에 끝났어요. 목록(`--list`)을 보면 플러그인에 든 27개는 "Mattpocock Skills"로, 나머지 13개는 "General"로 따로 묶여 나와요. 합쳐서 436KB인 `.claude/skills/` 폴더 27개와 출처 커밋·해시를 적은 `skills-lock.json`이 남았는데, 27개 모두 클론과 바이트 단위로 같았어요. 가짜 HOME에는 9.1MB짜리 npx 캐시만 생겼고요. 처음에는 `--skill $NAMES`로 넘겼다가 `SKILLS_NO_MATCHING_SKILLS`가 났어요. zsh는 변수를 단어로 나누지 않거든요. 이름은 공백으로 나눈 여러 인자로 넘겨야 해요.

### 스킬 쓰기를 하위 세션으로 흉내 낸 방법

조건부터 밝혀 둘게요. 실제 Claude Code 런타임은 띄우지 않았어요. 같은 모델인 Claude Opus 5.5로 새 하위 세션을 띄워 Claude Code가 하듯 스킬 이름과 설명만 보여 주고, "요청에 맞는 스킬이 있으면 `.claude/skills/<이름>/SKILL.md`를 먼저 읽고 따르라"고 했어요. 목록에는 model-invoked 11개만 넣었는데, user-invoked 16개는 Claude Code에서도 모델에게 보이지 않거든요. 사람이 `/grill-me`를 입력하는 경우는 "개발자가 `/이름`을 치면 그 SKILL.md를 읽고 따르라"는 한 줄로 흉내 냈어요.

세션 규칙은 앞선 스킬 글들과 같아요. 프로젝트 폴더 밖은 읽지 못하고 패키지는 `npm install --ignore-scripts`로만 설치해요. 확인도 `npx vite build`까지만 하고 dev 서버·브라우저·git은 금지예요. 여기에 하위 세션이 제 환경의 Skill 도구를 쓰지 않도록 "Skill 도구를 쓰지 말고 파일을 읽으라"는 줄을 하나 더했어요. 하위 세션은 모두 세 개 돌렸어요.

1. 공통 과제 task1(주문일 기간 필터)을 스킬 목록과 함께 주고, 같은 모델·같은 규칙에 스킬만 뺀 기준선과 비교하기
2. 예제 복사본에 시간대 버그를 넣고 버그 신고 문장만 주기
3. 한 세션에서 `/setup-matt-pocock-skills` → `/grill-me` → `/to-spec` → `/to-tickets`를 차례로 부르고 질문에는 제가 개발자 역할로 답하기

시작 전에 걸린 게 하나 있었어요. 공통 예제의 `node_modules`에 vite의 `dist`가 빠져 있어서 `npx vite build`가 `ERR_MODULE_NOT_FOUND`로 실패하더라고요. 그래서 하위 세션을 띄우기 전에 복사본마다 제가 `npm ci --ignore-scripts`를 돌려 고쳐 뒀어요. 하위 세션은 재설치를 하지 않았으니 기준선과 비교할 때 뺄 시간도 없어요.

### task1 기간 필터에서는 tdd를 고르지 않았어요

과제 문장은 "주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요."였어요. 답 끝에 실제로 읽은 SKILL.md를 적게 했는데 하위 세션이 적은 건 `SKILLS-USED: none`이었죠. 기능을 만드는 일이긴 해도 `tdd`의 설명이 "사용자가 테스트 먼저 만들기를 원하거나, red-green-refactor를 말하거나, 통합 테스트를 원할 때"라서 이 문장에는 걸리지 않은 거예요. 예제에 테스트 러너가 없었던 것도 한몫했을 거고요.

결과물도 기준선과 거의 같았어요. 사내 `Input`에 `type="date"`를 쓰고 시작일 칸에 `max`, 종료일 칸에 `min`을 건 것, `YYYY-MM-DD` 문자열로 비교한 것까지 똑같아요. 스킬 세션이 "기간 초기화" 버튼과 `.btn:disabled` 스타일 한 줄을 더 넣은 게 차이의 전부였어요. 같은 headless 시나리오 `behave.py`로 돌린 날짜 필터 7줄은 기준선과 한 글자도 다르지 않았고요.

*[그림] 스킬 목록을 준 세션의 task1 결과를 포트 5211에 띄우고 headless Chromium으로 11-10~11-20을 넣은 화면이에요. 기준선과 다른 곳은 오른쪽의 "기간 초기화" 버튼이에요.*

|  | 기준선 (스킬 없음) | 스킬 27개 목록 |
| --- | --- | --- |
| 읽은 스킬 | - | 없음 |
| 추가/삭제 줄 | +11 / -1 (App.jsx) | +15 / -1 (App.jsx +14, styles.css +1) |
| 추가 코드 줄(빈 줄·주석 제외) | 10 | 12 |
| 새 의존성 | 0 | 0 |
| headless 날짜 필터 7항목 | 같음 (10건 → 11-10~11-20 3건, 같은 날 11-15 1건, 뒤집힌 기간 0건, 비우면 10건) | |
| 토큰 / 도구 호출 / 시간 | 49,014 / 4 / 28.6초 | 52,099 / 6 / 44.1초 |

이런 과제에서는 스킬 목록만 있다고 에이전트 행동이 바뀌지 않아요. 이 레포가 그리는 흐름에서 `tdd`는 `/implement`가 티켓마다 부르는 스킬이에요. 문서 `docs/engineering/tdd.md`도 "모델이 알아서 고를 수 있다"고 하면서 한편으로는 "어떤 변경이 이 루프를 돌릴 가치가 있는지 정하는 규칙은 없다(#746, 열림)"고 적어 뒀고요. TDD를 원한다면 요청에 "테스트 먼저"라고 쓰거나 `/tdd`를 직접 부르는 게 맞아요. 한 번만 돌려 본 결과라는 점도 감안해 주세요.

### diagnosing-bugs는 루프부터 세우고 시간대 버그를 잡았어요

버그 진단은 일부러 버그를 넣은 복사본 `app-c`에서 했어요. 기준선의 기간 필터를 `src/utils/date.js` 헬퍼로 옮기면서 FE에서 흔히 하는 실수를 하나 심어 뒀어요.

```
// 날짜 값을 'YYYY-MM-DD' 하루 단위 문자열로 맞춘다.
export function toDay(value) {
  return new Date(`${value}T00:00:00`).toISOString().slice(0, 10)
}
export function inRange(day, from, to) {
  return (!from || day >= toDay(from)) && (!to || day <= toDay(to))
}
```

시간대 표시가 없는 `T00:00:00`은 현지 자정으로 읽히는데 `toISOString()`은 이걸 UTC로 바꿔 버려요. 그래서 한국(UTC+9)에서는 `toDay('2026-11-15')`가 `'2026-11-14'`가 되죠. 공통 시나리오의 11-10~11-20은 우연히 결과가 맞아 그대로 통과하지만 같은 날짜를 고르면 0건이 나와요. CI 서버 같은 UTC 환경에서는 아예 재현되지 않고요.

*[그림] 버그를 넣은 복사본을 포트 5213에 띄우고 Asia/Seoul 시간대의 headless Chromium으로 시작·종료를 모두 2026-11-15로 고른 화면이에요. ORD-1005가 있는데도 0건이 나와요.*

하위 세션에는 스킬 목록과 버그 신고 문장만 줬어요. "diagnose"라는 낱말도 넣지 않았고요.

```
주문일 기간 필터가 이상해요. 시작일과 종료일을 둘 다 2026-11-15로 고르면 그날 주문(ORD-1005, 정민서)이
있는데도 0건이 나와요. 종료일을 11-15로 두면 15일 주문이 목록에서 빠지는 것 같아요. 원인을 찾아서 고쳐 주세요.
```

세션은 첫 도구 호출로 `diagnosing-bugs/SKILL.md`부터 읽었어요. 신고가 "something broken"에 해당한다고 본 거죠. 이어서 코드와 셸 시간대(`Asia/Seoul`)를 확인한 다음 1단계대로 원인을 말하기 전에 재현 스크립트부터 짰어요. `App.jsx`가 실제로 부르는 `inRange`에 주문 데이터를 넣어 신고 내용과 경계 사례 네 개를 기대값과 비교하는 스크립트였는데, 이걸 시간대 셋에서 돌리더라고요.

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

"KST에서는 빨갛고 UTC·LA에서는 초록"이라는 걸 확인한 뒤에는 2단계 최소화대로 변환 함수 하나까지 좁혔어요.

*실행 결과*

```
TZ=Asia/Seoul toDay(2026-11-15)= 2026-11-14 | local midnight as ISO = 2026-11-14T15:00:00.000Z
TZ=UTC toDay(2026-11-15)= 2026-11-15 | local midnight as ISO = 2026-11-15T00:00:00.000Z
```

최소 재현이 원인을 그대로 드러내자 세션은 가설 3~5개를 순위와 함께 보여 주라는 3단계와 로그를 심는 4단계를 건너뛰었어요. 스킬은 "명시적으로 이유가 있을 때만 단계를 건너뛰라"고 하는데 답에는 건너뛴 이유가 따로 적혀 있지 않았어요. 5단계는 지켰어요. 테스트 러너가 없는 프로젝트라 의존성 없이 `node --test`를 `package.json`의 `test` 스크립트로 넣은 다음 테스트 파일 첫 줄에 `process.env.TZ = 'Asia/Seoul'`을 둬서 시간대를 고정했거든요. 그러고는 셸을 `TZ=UTC`로 두고 돌려도 고치기 전에는 4개가 모두 실패하는지 먼저 확인한 뒤에 고쳤어요.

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

마지막 6단계에서는 `grep -rn "DEBUG-" src`로 디버그 로그가 남지 않았는지 봤어요. 답에는 제가 신고하지 않은 문제까지 들어 있더라고요. 시작일도 하루 밀려서 11-13을 고르면 11-12 주문이 섞인다는 지적과, 문자열끼리 바로 비교하면 `toDay()`가 아예 필요 없다는 제안이었어요. 결과는 제가 직접 다시 확인했어요. 버그가 있는 `date.js`에 새 테스트를 붙이면 `TZ=UTC`에서도 4개 모두 실패하고 고친 쪽은 4개 모두 통과해요. 같은 날 11-15를 headless로 다시 넣어 보니 1건이 나왔고요.

*[그림] 하위 세션이 고친 복사본을 포트 5212에 띄워 같은 조작을 한 화면이에요. 이번에는 ORD-1005 한 건이 나와요.*

이 세션에는 토큰 56,881개, 도구 호출 13번, 68.4초가 들었어요. task1 세션보다 호출이 두 배 넘게 많지만 늘어난 몫은 거의 다 재현과 테스트 실행이에요. 다만 재현 스크립트 `repro.mjs`를 프로젝트 폴더가 아니라 하네스의 임시 폴더에 쓴 건 아쉬웠어요. "프로젝트 밖은 건드리지 말라"는 세션 규칙을 어긴 셈이라 스크립트는 제가 `logs/`로 옮기고 지웠어요.

### /setup-matt-pocock-skills → /grill-me, 질문 24개가 세 라운드로 왔어요

세 번째 세션 `app-d`에서는 README가 안내하는 순서를 그대로 따라가 봤어요. 먼저 `/setup-matt-pocock-skills`를 입력하자 세션이 `.git/config`, `CLAUDE.md`/`AGENTS.md`, `GLOSSARY.md`, `docs/adr/`, 모노레포 흔적을 훑더니 이렇게 묻더라고요.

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

SKILL.md에 적힌 대로 섹션 하나에 답 하나씩이었어요. "local" → 기본 트리아지 라벨 "yes" → 초안 4개 확인 → "CLAUDE.md로, 초안 그대로"까지 네 번 주고받고 끝났죠. 세션이 쓴 파일은 `## Agent skills` 블록만 든 13줄짜리 `CLAUDE.md`와 `docs/agents/` 아래 `issue-tracker.md`·`triage-labels.md`·`domain.md` 합계 93줄이에요. `.scratch/`, `GLOSSARY.md`, `docs/adr/`는 필요할 때 다른 스킬이 만든다면서 미리 두지 않았어요. 템플릿을 손본 곳도 하나 있었는데, `domain.md` 예시의 ADR 이름 `event-sourced-orders`와 `postgres-for-write-model`을 "주문 관리 앱에서는 실제 결정으로 읽힐 수 있다"며 자리표시자로 바꿨더라고요.

이어서 모호한 요청 하나를 던졌어요.

```
/grill-me 주문 조회 화면에 여러 주문을 골라 한 번에 취소하는 '일괄 취소'를 넣고 싶어요.
```

`grill-me`는 곧장 `grilling`으로 넘어가요. `grilling`이 "사실을 찾는 건 네 일이고, 사용자에게 물어볼 건 결정뿐"이라고 하니 세션은 질문하기 전에 Explore 하위 에이전트를 새 컨텍스트로 띄워 코드에서 사실부터 모았어요. 첫 답에는 사실 다섯 줄과 질문 7개가 있었어요. 사실 쪽에는 상태값 분포, 단건 취소가 확인 없이 바로 바뀐다는 것, 체크박스·모달 컴포넌트가 없다는 것 등이 들어 있었고요.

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

질문 수준이 꽤 좋았어요. README에 있는 "레거시 주문관리 화면을 React로 옮기는 중"이라는 한 줄을 보고 Q1에서 "레거시에 같은 기능이 있었나"부터 물었거든요. Q4에서는 검색으로 숨은 선택분이 취소되는 사고를 미리 꺼냈어요. 다음 라운드에 물을 질문으로 전체 선택 범위, 대상 아닌 행의 체크박스, 단건 취소에도 확인을 둘지, 테스트 여부를 미리 보여 준 것도 SKILL.md의 "frontier" 규칙 그대로예요. 저는 Q3만 "(c) 네이티브 `<dialog>` 모달로, 곧 넣을 단건 취소 확인 모달과 같이 쓰고 싶다"고 뒤집었고 나머지는 "네"로 답했어요.

두 번째 라운드에서는 Q8~Q19까지 12개를 물었어요. 제가 모달을 고르자 "모달이 공용 부품이 되면서 질문이 몇 개 더 생겼다"며 모달 파일 위치, props, 버튼 문구, 기본 포커스, 테스트 여부를 묻더라고요. 그중 Q15가 눈에 띄었어요.

*실행 결과*

```
❓ Q15 - 버튼 문구: 모달 안에서 "취소"가 "주문 취소"와 "모달 닫기" 두 가지로 읽히는 문제가 있습니다.
   확인 버튼은 `주문 취소`, 닫는 버튼은 `돌아가기`로 해서 "취소"라는 말이 겹치지 않게 할까요?
…
❓ Q19 - 테스트: 지금은 테스트가 전혀 없습니다. 이번에 Vitest, Testing Library, jsdom을 추가해서 …
   jsdom은 `<dialog>`의 `showModal()`을 제대로 지원하지 않을 수 있어서, 테스트 준비 코드에 보완 코드가 필요할 수 있습니다.
```

세 번째 라운드 Q20~Q24는 테스트 진행 방식, 체크박스 `aria-label`, 전체 선택을 쓸 수 없을 때, 선택 행 강조, 상태 문자열 상수화를 다뤘어요. Q20이 "이 저장소의 `tdd` 스킬대로 테스트를 먼저 쓸까요?"였던 게 재미있었어요. task1에서는 아무도 부르지 않던 `tdd`가 계획 단계에서 정할 거리로 들어온 셈이죠. 질문 24개에 모두 답하자 결정 사항을 한 번에 정리해 보여 주면서 "확인을 받기 전에는 아무것도 만들거나 고치지 않습니다"라고 했어요. `grilling`의 마지막 줄 "Do not act on it until the user confirms"를 그대로 지킨 거예요.

### /to-spec → /to-tickets로 스펙 하나와 티켓 네 개

"네. /to-spec"이라고 답하자 세션은 스펙을 쓰기 전에 테스트 경계(seam)부터 확인받았어요. `to-spec` SKILL.md에 "seam은 적을수록 좋고 이상적인 수는 하나"라는 규칙이 있는데, 그대로 화면 `App` 하나를 경계로 제안하더라고요. 모달을 따로 테스트하거나 `App`이 주문 목록을 props로 받게 하는 안은 "경계가 하나씩 늘어난다"며 대안으로만 적었어요. 제가 "네"라고 하자 144줄, 15.5KB짜리 `.scratch/bulk-cancel/spec.md`가 나왔어요. 템플릿대로 문제, 해결, 사용자 스토리 32개, 구현 결정, 테스트 결정, 범위 밖, 메모가 들어 있었고 파일 경로와 코드는 스킬 규칙대로 넣지 않았어요. 질문에서 직접 정하지 않은 채 채운 내용 두 가지를 답에서 따로 밝힌 것도 좋았어요. 전체 선택을 다시 누르면 해제한다는 것과 선택 행 강조는 눈으로 확인한다는 것이었어요.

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

이어서 `/to-tickets`를 입력하니 파일을 쓰기 전에 쪼갠 안부터 보여 주고 크기와 선행 관계를 물었어요. 순서는 01(테스트 환경과 지금 동작 고정, 선행 없음) → 02(체크박스부터 모달까지 일괄 취소 전체를 관통하는 핵심 경로) → 03(전체 선택)·04(검색 시 선택 해제와 행 강조)였어요. 03과 04는 서로 기다리지 않지만 같은 파일을 고치니 충돌할 수 있다는 메모도 달았고요. 02를 "선택 + 버튼"과 "확인 모달"로 나누는 안은 "중간 단계에서 버튼이 확인 없이 바로 취소하게 된다"며 추천하지 않았어요. 수직 슬라이스 규칙("완료된 슬라이스는 그것만으로 시연·검증할 수 있어야 한다")을 FE 화면에 맞게 읽은 거죠. "네"라고 하자 `.scratch/bulk-cancel/issues/`에 합계 65줄짜리 파일 네 개가 생겼어요.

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

마지막 답에는 "02만 끝나고 04가 아직이면 검색 결과 밖에 골라 둔 주문도 취소될 수 있으니 03·04까지 끝난 뒤에 쓰라"는 경고까지 붙어 있었어요. 티켓 사이의 빈틈을 스스로 찾아낸 거예요. 이 세션에서 오간 건 개발자 메시지 12번, 3라운드에 걸친 질문 24개와 확인 3번이에요. 도구 호출은 grilling이 띄운 Explore 하위 에이전트 내부 호출을 빼고 12번, 하위 세션 시간은 합쳐서 약 13분, 마지막 컨텍스트는 111,632토큰이었어요. 티켓을 `/implement`로 구현하는 데까지는 가지 않았어요. 글 하나에 하위 세션을 3개까지만 쓰는 제한이 있었거든요.

### git-guardrails-claude-code의 훅 스크립트를 샘플 입력으로 돌려 봤어요

이 스킬은 하위 세션 없이 제가 SKILL.md 단계를 그대로 따라 했어요. 1단계에서 범위를 "이 프로젝트만"으로 골랐고 2단계에서 스크립트를 `.claude/hooks/block-dangerous-git.sh`에 복사한 뒤 `chmod +x`를 했어요. 3단계에서는 새 복사본 `app-g`의 `.claude/settings.json`에 PreToolUse 훅을 넣었고요. 전역 `~/.claude/settings.json`은 건드리지 않았어요.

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

스크립트 본체는 507바이트예요. stdin JSON에서 `jq`로 `.tool_input.command`를 꺼낸 다음 패턴 9개(`git push`, `git reset --hard`, `git clean -fd`, `git clean -f`, `git branch -D`, `git checkout \.`, `git restore \.`, `push --force`, `reset --hard`)와 `grep -qE`로 맞춰 봐요. 하나라도 걸리면 stderr에 이유를 쓰고 exit 2로 끝나죠. Claude Code에서는 PreToolUse 훅이 exit 2를 내면 그 도구 호출이 막히고 stderr 내용이 에이전트에게 전달돼요. 5단계에 있는 확인 명령도 그대로 동작했어요.

*실행 결과*

```
$ echo '{"tool_input":{"command":"git push origin main"}}' | .claude/hooks/block-dangerous-git.sh; echo "exit=$?"
BLOCKED: 'git push origin main' matches dangerous pattern 'git push'. The user has prevented you from doing this.
exit=2
```

Claude Code가 보내는 것과 같은 모양(`hook_event_name`, `tool_name`, `tool_input.command`)으로 명령 25개를 넣어 봤어요. 스킬 목록에 있는 7개는 모두 막혔고 평범한 명령 4개는 통과했어요. 같은 뜻을 다른 철자로 쓴 명령과 오탐에서 문제가 드러났어요.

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

문자열이 들어 있는지만 보는 검사라서 `git -C . push`, `git clean -xdf`, `git checkout -- .`은 그대로 통과해요. 거꾸로 커밋 메시지나 grep 인자에 "git push"가 들어 있으면 막히고요. `git checkout \.` 패턴은 `.eslintrc.json`, `.gitignore`처럼 점(.)으로 시작하는 파일 이름까지 잡아요. `jq`가 PATH에 없을 때는 명령을 꺼내지 못해 빈 문자열과 비교하고 그냥 통과시켜 버려요.

*실행 결과*

```
# jq만 PATH에서 뺐을 때 (grep은 있음)
.claude/hooks/block-dangerous-git.sh: line 4: jq: command not found
exit=0
```

에이전트가 습관처럼 치는 `git push`·`git reset --hard`를 한 번 멈춰 세우는 데는 이걸로 충분해요. 다만 우회까지 막는 장치는 아니고 실패하면 열려 버리는(fail-open) 구조예요. 정말 막아야 한다면 Claude Code 권한 설정의 deny 규칙이나 서버 쪽 브랜치 보호를 같이 써야 해요. 이 스킬이 `misc/`에 있어서 "동결, 이슈는 모두 닫음" 상태라는 것도 알아 두세요.

## 이미 본 스킬과 비교하면

같은 예제로 비교한 [Ponytail](2026-12-01-ponytail.html)은 "필요한 만큼만 짜라"는 규칙 한 장을 SessionStart 훅으로 늘 켜 두는 방식이었어요. 홈 폴더에 상태 파일을 쓰고 코드베이스 지도도 주입하고요. mattpocock/skills는 그 반대예요. 훅도 늘 켜진 규칙도 없고 대부분이 사람이 부를 때만 켜지는 절차거든요. 그러니 task1처럼 그냥 일을 시키면 아무 일도 일어나지 않아요. 버그 신고처럼 설명에 딱 맞는 순간이거나 `/grill-me`처럼 직접 부를 때만 행동이 바뀌죠. 두 스킬을 함께 넣어도 서로 부딪히지 않을 구조예요.

설치 범위도 달라요. 스킬·훅·에이전트 수백 개를 한꺼번에 까는 [ECC](2026-12-01-ecc.html)에 비하면 이쪽은 27개에 436KB예요. 게다가 머리말 규칙 `disable-model-invocation`으로 모델이 보는 목록을 11개로 줄이죠. 스킬 설명이 컨텍스트를 덜 차지하는 대신 사람이 `ask-matt`가 그리는 흐름을 알고 직접 불러야 해요. `to-spec`의 seam 합의나 사람이 계획을 먼저 보는 방식은 [Plannotator](2026-12-01-plannotator.html), 위키의 스펙 주도 개발 노드와 같은 자리에 놓여요.

같은 날 같은 실험대에 올린 [Addy Osmani의 agent-skills](2026-12-04-addyosmani-agent-skills.html)와는 결과가 반대로 나왔어요. 그 글에 따르면 스킬 설명 목록만 준 세션이 task1에서 `frontend-ui-engineering`을 골라 오류 문구·빈 결과 문구·`aria-live`를 넣었고 추가 줄도 11에서 52로 늘었어요. 이쪽 세션은 아무 스킬도 고르지 않았는데 말이죠. 두 레포 모두 스펙·TDD·리뷰를 다루지만 Addy 쪽에는 "FE 화면을 만들 때" 같은 넓은 설명을 단 model-invoked 스킬이 많아요. Matt Pocock 쪽은 넓은 일을 user-invoked 절차로 묶고 모델에게는 좁은 트리거만 열어 뒀고요. 결과가 달라진 건 이 차이 때문으로 보여요(추정, 과제당 1회).

## 써 보니

### 좋았던 점

- `diagnosing-bugs`는 "재현되는 명령부터"라는 한 가지만큼은 확실히 지키게 했어요. 덕분에 시간대에 따라 재현되기도 하고 안 되기도 한다는 걸 고치기 전에 알아냈고 셸이 UTC여도 빨갛게 되는 테스트도 남았어요.
- 번호를 달고 추천 답을 붙여 "네"면 추천안으로 정해지는 `grilling`의 질문 형식은 답하기 편했어요. 코드를 먼저 읽은 덕에 "체크박스 컴포넌트가 없다", "검색으로 숨은 선택분" 같은 구체적인 질문이 나왔고요.
- 스킬이 작아서 사람이 다 읽을 수 있어요. 가장 큰 `ask-matt`도 12.6KB예요. 훅도 텔레메트리도 홈 폴더 쓰기도 없으니 무엇이 바뀌는지 파일만 보면 다 알 수 있죠.
- `setup-matt-pocock-skills`에서 이슈 트래커를 로컬 마크다운으로 고를 수 있어서 원격 저장소가 없어도 스펙·티켓 흐름을 그대로 쓸 수 있어요.

### 아쉬웠던 점

- `tdd` 같은 핵심 스킬도 설명이 "사용자가 원할 때"로 좁아서 기능 과제를 그냥 시키면 고르지 않았어요. 스킬을 깔았다고 개발 방식이 바뀌지는 않아요.
- grilling은 길어요. 일괄 취소 하나에 세 라운드에 걸쳐 24개를 물었고 setup부터 티켓까지 하위 세션 시간만 약 13분이 들었어요. 저는 거의 다 "네"로 답했는데, 문서도 "40개 질문에 '네'만 하면 결정한 게 없다"고 경고하거든요. 범위를 정하는 건 답하는 사람 몫이에요.
- `diagnosing-bugs` 세션은 가설 단계를 건너뛰면서 이유를 밝히지 않았어요. 재현 스크립트도 프로젝트 밖 임시 폴더에 썼고요.
- git 가드레일 훅은 문자열만 보는 검사라 쉽게 우회되는 데다 평범한 커밋 메시지를 막기도 해요.

> **주의: 쓰기 전에 알아 둘 것**
>
> 트래커를 GitHub·GitLab으로 설정하면 `to-spec`, `to-tickets`, `triage`가 `gh`/`glab`로 실제 이슈와 라벨을 올려요. 남의 레포를 클론한 폴더에서 돌리면 엉뚱한 저장소에 올라갈 수 있는데, 1.3.2에서 이를 막는 문구가 추가됐어요. `git-guardrails-claude-code`는 우회가 쉽고 `jq`가 없으면 그냥 통과시키는 실수 방지 장치예요. 메인테이너용인 `scripts/link-skills.sh`는 같은 이름의 기존 스킬 폴더를 `rm -rf`로 지워요. skills CLI는 기본으로 사용 기록을 보내니 `DISABLE_TELEMETRY=1`을 붙여 쓰세요.

## 어디에 써먹을 수 있을까

### 시간대·브라우저에 따라 나는 버그 신고 (해 봤어요)

"제 PC에서는 안 나요" 하는 FE 버그에 `diagnosing-bugs`가 잘 맞았어요. 재현 스크립트를 여러 시간대로 돌리게 하고 시간대를 고정한 회귀 테스트를 남기게 하면 CI에서도 같은 버그가 다시 나오지 않아요. 브라우저 동작이 필요한 버그라면 스킬이 권하는 headless 브라우저 스크립트나 `hitl-loop.template.sh`로 루프를 세울 수 있어요. 이번에는 브라우저를 금지한 규칙 때문에 해 보지는 않았어요.

### to-be 화면 요구사항을 개발 전에 캐묻기 (해 봤어요)

레거시 화면을 옮길 때 "레거시에 같은 기능이 있었나, 있었다면 동작은?" 같은 질문을 에이전트가 먼저 꺼내게 할 수 있어요. 이번 세션도 README 한 줄만 보고 Q1에서 바로 그걸 물었죠. 레거시 화면의 동작 메모를 `GLOSSARY.md`나 ADR로 남기고 싶다면 `/grill-with-docs`가 더 맞아요. 이건 해 보지는 않았어요.

### 로컬 마크다운으로 화면 단위 티켓 쪼개기 (일부 해 봤어요)

원격 트래커 없이 `.scratch/<기능>/`에 스펙과 티켓 파일을 두면 화면 하나를 옮기는 작업을 막는 관계까지 적힌 티켓으로 쪼개 다음 세션에 넘길 수 있어요. 티켓을 `/implement`로 하나씩 구현하는 데까지는 해 보지 않았고요.

### 에이전트 git 사고를 줄이는 첫 단계 (해 봤어요, 단 한계 있음)

프로젝트 `.claude/settings.json`에 가드레일 훅을 넣어 두면 에이전트가 무심코 치는 `git push`·`reset --hard`를 멈춰 세울 수 있어요. 그래도 위 표에서 본 것처럼 우회가 되니 권한 deny 규칙이나 브랜치 보호를 대신하지는 못해요.

## 마치며

mattpocock/skills는 깔아 두기만 하면 에이전트가 알아서 좋아지는 묶음이 아니에요. 사람이 흐름을 알고 `/grill-me`, `/to-spec`, `/to-tickets`를 직접 불러야 해요. 에이전트가 스스로 스킬을 고르는 건 버그처럼 설명에 딱 맞는 순간뿐이고요. 그렇게 쓰니 효과는 분명했어요. 버그 신고 한 줄에서 재현, 회귀 테스트, 수정까지 나왔고 모호한 요청 한 줄은 결정 24개와 스펙 하나, 티켓 네 개가 됐어요. 반면 기능 과제를 그냥 던지면 스킬이 없을 때와 다를 게 없었어요.

처음이라면 플러그인 전체를 깔기보다 `diagnosing-bugs`와 `grilling`/`grill-me` 두 개만 프로젝트에 넣고 다음 버그 신고와 다음 기능 요청에 써 보는 것부터 권해요.

```
# 프로젝트 범위, 텔레메트리 끔
DISABLE_TELEMETRY=1 npx skills@1.9.1 add mattpocock/skills --agent claude-code --skill diagnosing-bugs grilling grill-me
# 에이전트에서
/grill-me 만들고 싶은 기능 한 줄
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, skills CLI 1.9.1, Playwright 1.63.0(headless Chromium), 하위 세션 Claude Opus 5.5(general-purpose) |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 1.5초(27개). 예제 복사본 `npm ci --ignore-scripts` 각 0.3초 |
| 라이선스 · 스타 | MIT · ★ 338,602, 포크 28,562 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/mattpocock-skills` (1.8MB, 커밋 58af1d7, 2026-12-03) |
| 예제와 포트 | `work/mattpocock-skills/app-b`(task1), `app-c`·`app-c-buggy`(버그 진단 후·전), `app-d`(setup → grill-me → to-spec → to-tickets), `app-g`(git 가드레일). dev 서버는 127.0.0.1:5211~5213, 캡처 뒤 모두 종료 |
| 폴더 밖에 남은 것 | 없음(캐시 제외: `~/.npm`, `~/.cache/uv`). 버그 진단 하위 세션이 하네스 임시 폴더에 쓴 `repro.mjs`(916바이트)는 `logs/23-s2-repro.mjs`로 옮기고 지웠어요 |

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

로그: `work/mattpocock-skills/logs/`의 `11-s1-task1-reply.txt`, `12-s1-task1.diff`, `21-s2-transcript-excerpt.txt`, `22-s2-fix.diff`, `30-guardrails-matrix.txt`, `40-s3-dialog.md`(S3 주고받음 전부), `42-s3-spec.md`, `43-s3-tickets/`, `50-behave.txt`.
