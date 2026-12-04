---
name: 2026-12-04-vue-skills
description: "원문 글: 비공식 Vue 스킬, 네 번 비교. vuejs-ai/skills는 Vue 3 Composition API 규칙 문서 197개를 에이전트 스킬 8개로 묶어 둔 커뮤니티 레포예요."
metadata:
  type: "article"
  title: "비공식 Vue 스킬, 네 번 비교"
  date: "2026-12-04"
  repo: "vuejs-ai/skills"
  tags: ["AI×FE", "에이전트 스킬", "Vue", "레거시 현대화", "토큰 비용"]
  reading_minutes: 24
  byline: "github.com/vuejs-ai/skills 읽는 데 24분 main 198f0cd · vue-best-practices 19.1.0"
  human_page: "../../site/2026-12-04-vue-skills.html"
---

# 비공식 Vue 스킬, 네 번 비교

vuejs-ai/skills는 Vue 3 Composition API 규칙 문서 197개를 에이전트 스킬 8개로 묶어 둔 커뮤니티 레포예요.

## 요약

vuejs-ai/skills는 Vue 팀 멤버 두 명이 시작한 비공식 Vue 스킬 8개 묶음이에요. 같은 Vue 3.5 주문 화면에 요청 네 개를 스킬 없이 한 번, 스킬을 넣고 한 번 시켜 보니 화면 동작은 거의 같았고 코드 모양과 비용이 달랐어요.

**판정: 조건부로 추천해요** Vue 3.5 이상을 쓰는 팀이 에이전트 코드의 스타일을 맞추고 싶다면 넣어 볼 만해요. 다만 시간과 출력 토큰이 약 2.4배 들었고 동작 품질은 스킬 없는 쪽보다 나아지지 않았어요. 실제 Claude Code가 아니라 하위 세션으로 흉내 낸 각 1회 실험이에요.

### 중심 스킬이 시키는 작업 순서

1. **구조 확인**: Vue 작업이면 `vue-best-practices`가 무조건 불려요.
2. **필수 참조 4개 읽기**: `reactivity`, `sfc`, `component-data-flow`, `composables`를 먼저 읽어요.
3. **컴포넌트 경계 설계**: 책임 단위로 파일을 어떻게 나눌지 정해요.
4. **구현**: Composition API와 `<script setup>` 기준으로 써요.
5. **자체 점검**: 마지막 목록으로 핵심 동작을 확인해요.

### 공식처럼 보이지만 비공식이에요

지난 글들에서는 React 주문 화면에 같은 요청을 주고 스킬에 따라 에이전트가 어떻게 달라지는지 봤어요. 이번에는 프레임워크 쪽 스킬 차례예요. 프레임워크를 만드는 사람들이 적은 규칙이라면 차이가 더 분명하지 않을까 기대했거든요.

레포 이름만 보면 Vue 공식 스킬 같은데 확인해 보니 아니더라고요. 조직 소개가 "(Unofficial) Building AI tools for Vue"이고 README도 "Early Experiment / Community Project"라고 밝혀요. 그렇다고 Vue와 무관한 사람들 것도 아니에요. 공개 멤버 serkodev와 ubugeeei가 둘 다 공식 `vuejs` 조직의 공개 멤버 목록에 들어 있어요.

내용물은 전부 마크다운이에요. 스크립트도 훅도 바이너리도 없어서 스킬을 넣는다고 무언가 실행되거나 밖으로 통신하지는 않아요.

- 3,408 개: 별 (2026-12-04 기준)
- 8 개: 스킬
- 197 개: 참조 문서
- 44 KB: 작업마다 먼저 읽는 필수 묶음

### 규칙은 강하고 검증 흔적은 얇아요

중심 스킬 `vue-best-practices`는 설명부터 "MUST be used for Vue.js tasks"예요. 어떤 Vue 작업이든 참조 문서 4개를 먼저 읽으라고 하는데 SKILL.md까지 합치면 44,293바이트, 1,419줄이에요. 작은 수정에도 이만큼을 읽는 셈이죠.

눈여겨볼 규칙도 하나 있어요. 원시값에도 `ref()` 대신 `shallowRef()`를 쓰라는 규칙인데 Vue 공식 문서는 `shallowRef`를 큰 자료 구조의 성능 최적화용으로 소개해요. 이 점을 묻는 이슈(#52)에 작성자는 "원시값에서는 미세 최적화일 뿐"이라고 답하고 닫았고 규칙은 그대로 남아 있어요.

README는 스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다고 해요. 그런데 dev 브랜치에서 결과 파일이 있는 평가 주제는 `computed-vs-methods` 하나뿐이었어요.

**README가 말하는 것**

- 규칙마다 baseline과 with-skill 자동 평가
- 스킬 없이 실패하는 규칙만 남김
- 실제 이슈에서 뽑은 규칙

**레포에서 찾은 것**

- 평가 주제 10개, 결과 파일은 1개
- baseline 실패는 haiku 시나리오 1개
- 사실 오류를 고치는 PR #63이 열려 있음

### React 실험대를 Vue 3로 옮겼어요

지금까지 쓴 order-admin은 React 19 앱이라 이 스킬에는 맞지 않아요. 그래서 같은 화면을 Vue 3.5.45와 Vite 8.3.8로 옮기고 사내 공통 컴포넌트 자리에 `BaseButton.vue`와 `BaseInput.vue`를 뒀어요.

앱을 두 벌로 복사해 한쪽에만 skills CLI로 8개를 다 넣었는데 2.2초 걸렸고 `.claude/skills/`에 1.3MB가 들어갔어요. 그다음 같은 모델(Claude Opus 5.5)의 하위 세션 두 개에 같은 요청 네 개를 차례로 보냈어요. 기간 필터, 취소 확인 모달, 제가 심어 둔 반응성 버그, 한글을 치는 동안 검색이에요.

*[그림] Vue 3로 옮긴 order-admin 기본 화면이에요. React 판과 모양이 같아요.*

### 1·2번 요청은 동작이 같고 코드가 달랐어요

두 세션 모두 `BaseInput`에 `type="date"`를 넘겨 브라우저 기본 달력을 썼고 모달도 둘 다 네이티브 `<dialog>`를 골랐어요. 새 의존성은 양쪽 다 0개였고 headless 시나리오 결과는 거의 한 줄도 다르지 않았어요.

딱 한 줄 다른 곳이 스킬 쪽 모달이었어요. dialog의 `close` 이벤트에서 취소를 알리는 구조라 클릭 직후에는 아직 '결제완료'였고 300ms 뒤에 읽으면 '취소'였거든요. 사람이 느낄 차이는 아니지만 E2E 테스트가 클릭 직후 상태를 읽으면 깨질 수 있어요.

*[그림] 같은 모달 요청의 결과예요. 왼쪽이 스킬 없이, 오른쪽이 vue-skills예요. 둘 다 첫 포커스가 '닫기'예요.*

**스킬 없음**

- 상태는 전부 `ref`
- `App.vue` 안에 `<dialog>`를 바로
- `ref(null)`과 고정 id
- 추가 62줄, 파일 2개

**vue-skills**

- 새 원시값 상태는 `shallowRef`
- `OrderCancelDialog.vue`로 분리
- `useTemplateRef`와 `useId()`
- 추가 101줄, 파일 4개

스킬이 권하는데도 따르지 않은 것도 있었어요. 기본 스택이 `lang="ts"`라고 적혀 있지만 JavaScript 프로젝트를 TypeScript로 바꾸지 않았고 기존 `ref` 코드도 그대로 뒀어요. 기존 코드를 존중한 판단이라 저는 좋게 봤어요.

### 3번, 심어 둔 반응성 버그는 둘 다 잡았어요

2번까지 끝난 앱에 상태별 건수 요약을 붙이고 버그를 두 군데에 심었어요. 컴포넌트는 props 구조 분해로 꺼낸 `orders`를 composable에 그대로 넘기고 composable은 `toValue(source)`를 `computed` 밖에서 한 번만 불러요. 빌드 경고는 없어요.

"요약 숫자가 처음 값 그대로예요"라고만 보냈는데 두 세션 모두 두 원인을 다 찾았고 고친 방법과 주석까지 거의 같았어요. 두 원인이 스킬 문서에 거의 그대로 있는 패턴인데도 스킬 없는 세션이 같은 답을 낸 거죠. 이 정도 Vue 반응성 함정은 지금 모델이 이미 알고 있다는 뜻이에요.

*[그림] 심은 버그의 증상이에요. 고객명 '김'으로 걸러 목록은 1건인데 요약은 처음 값에 머물러 있어요.*

### 4번, 한글 입력에서 갈렸어요

Vue의 `v-model`은 입력기(IME)로 글자를 조합하는 동안에는 값을 넘기지 않아요. 그래서 고객명 칸에 '김'을 조합하는 동안 목록이 10건 그대로인데 같은 확인을 React 판에 돌리면 조합 중에도 1건으로 걸러져요. React 화면을 Vue로 옮기면 사용자가 바로 느끼는 차이죠.

둘 다 원인을 정확히 찾았고 둘 다 고쳤는데 고친 자리가 달랐어요. 스킬 쪽은 `v-model-ime-composition.md`를 먼저 읽었고 거기에 폼 제출에는 조합이 끝나길 기다리는 게 보통 더 낫다는 예가 있었거든요.

*[그림] 한글 '김'을 조합하는 중이에요. 왼쪽은 고치기 전(10건), 오른쪽은 vue-skills 세션이 고친 뒤(1건)예요.*

**스킬 없음**

- 공통 컴포넌트 `BaseInput.vue`를 고침
- 이 컴포넌트를 쓰는 모든 칸에 퍼져요

**vue-skills**

- `App.vue`의 고객명 칸에만 `@input`
- 7줄 추가, 1줄 삭제로 끝나요

공통 컴포넌트를 함부로 바꾸지 않는 팀이라면 스킬 쪽 판단이 더 안전해요. 네 요청 가운데 스킬 문서가 결정을 바꾼 게 분명히 보인 곳은 여기 하나였어요.

### 비용은 2.4배였어요

네 요청을 합치면 스킬 쪽이 시간 2.37배, 출력 토큰 2.35배, 도구 호출 4.5배였어요. 큰 몫은 첫 턴에서 필수 참조 44KB를 읽은 데서 나왔고 스킬 쪽 세션이 네 턴 모두 happy-dom을 임시로 설치해 실제 `App.vue`를 띄워 확인한 것도 한몫했어요.

다만 이 꼼꼼한 확인은 스킬 본문이 시킨 것은 아니에요. 스킬 때문인지 이번 실행의 우연인지는 한 번으로 가를 수 없어요.

- 277.6 → 658.3 초: 네 요청 합계 시간 (각 1회)
- 30,384 → 71,510 토큰: 출력 토큰 합계 (각 1회)
- 15 → 67 번: 도구 호출 합계 (각 1회)
- 82,576 → 198,870 토큰: 마지막 턴 컨텍스트 (각 1회)

### 써 보니

**된 것**

- skills CLI 설치는 2.2초, 실행되는 것도 통신도 없었어요
- `useTemplateRef`, `useId`, 선언된 emits 같은 Vue 3.5 문법이 그대로 들어왔어요
- 한글 입력 문제에서 고칠 범위를 좁게 잡았어요
- JavaScript 프로젝트와 기존 `ref` 코드는 건드리지 않았어요

**안 된 것 · 아쉬운 것**

- 시간과 출력 토큰이 약 2.4배 들었어요
- 날짜 필터, 모달, 반응성 버그는 스킬 없는 쪽과 결과가 같았어요
- 스킬 쪽 모달은 취소가 한 박자 늦게 반영돼요
- 197개 규칙 대부분은 검증된 흔적이 레포에 없어요
- 플러그인 설치 경로는 열린 이슈(#47)대로라면 스킬이 안 보일 수 있어요

### Ponytail과 나란히 놓고 보면

**Ponytail (React 판)**

- 덜 짜게 하는 스킬
- 1·2번 요청 추가 63줄 대 33줄, 줄었어요

**vue-skills (Vue 판)**

- Vue답게 짜게 하는 스킬
- 같은 요청 추가 62줄 대 101줄, 늘었어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- Vue 3.5 이상에서 에이전트 코드 스타일을 맞추고 싶을 때
- React·레거시 화면을 Vue로 옮기며 동작 차이의 원인을 찾을 때
- 공통 컴포넌트를 함부로 바꾸지 않는 팀

**이럴 땐 글쎄요**

- 작은 수정이 많아 시간과 토큰을 아껴야 할 때
- 팀이 원시값에 `ref`를 쓰기로 정했을 때
- Vue 2 프로젝트 (지원 계획이 없다고 답했어요)

### 어디에 써먹을 수 있을까

- **React에서 Vue로 옮기다 동작이 달라질 때** [해 봤어요]: 한글 조합 중 `v-model` 같은 증상을 `vue-debug-guides`에 그대로 주면 원인을 찾아요. 한글 입력 문제에서 고칠 범위가 바뀌는 걸 봤어요.
- **팀의 Vue 코드 스타일을 에이전트에 맞출 때** [일부만 해 봤어요]: Vue 3.5 이상과 `<script setup>`을 표준으로 정하면 코드가 그에 가깝게 나와요. 팀과 안 맞는 규칙은 스킬 사본에서 고치는 게 좋아요.
- **필요할 때만 부르는 디버그 스킬로 쓸 때** [아이디어]: `vue-debug-guides`와 `create-adaptable-composable`만 설치하면 평소 작업은 가볍게 두고 문제가 생길 때만 읽게 할 수 있어요.
- **Pinia, Router, 테스트가 있는 프로젝트에서 쓸 때** [아이디어]: 이번 예제에는 스토어와 라우터와 테스트가 없어서 관련 스킬은 한 번도 불리지 않았어요. 해당 프로젝트에서 따로 확인해야 해요.

### 설치 전에 알아 둘 것

- [낮음] 공식 스킬이 아니에요. 조직 소개가 "(Unofficial)"이고 규칙의 사실 오류를 고치는 PR(#60 합쳐짐, #63 열림)이 계속 올라와요
- [낮음] skills CLI는 사용 기록을 전송해요. `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`로 껐어요
- [낮음] 스킬 쪽 세션이 프로젝트 밖 임시 폴더에 파일을 쓰고 그 폴더 목록을 열었어요. 스킬과 무관한 행동일 수 있지만 쓰기 범위를 거는 샌드박스·권한은 따로 챙기세요

### 바로 시작하려면

비용이 걱정되면 디버그 스킬만 넣는 길도 있어요 (아이디어, 이번에는 8개를 다 넣고 비교했어요).

```
# 프로젝트 안에만, 사용 기록 전송 끄고
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code
# 디버그 스킬만
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code --skill vue-debug-guides
```

## 세 줄 요약

- vuejs-ai/skills는 Vue 공식 조직의 공개 멤버 두 명이 시작한 레포지만 공식은 아니고 비공식 커뮤니티 프로젝트예요. 스킬 8개와 참조 문서 197개가 전부 마크다운이라 스크립트도 훅도 텔레메트리도 없고요. 중심 스킬 `vue-best-practices`는 Vue 작업을 할 때마다 필수 참조 4개부터 읽게 하는데 SKILL.md까지 합치면 44KB예요.
- Vue 3.5 주문 화면에 같은 요청 네 개를 스킬 없이 한 번, 스킬을 넣고 한 번 시켜 봤어요. 기간 필터, 취소 모달, 심어 둔 반응성 버그, 한글을 치는 동안 검색이에요. 화면 동작은 거의 같았고 두 군데에 걸친 버그도 양쪽 다 모두 찾아냈어요. 달라진 건 코드였죠. 스킬 쪽에는 `shallowRef`·`useTemplateRef` 같은 규칙이 그대로 보였고 한글 입력 문제에서는 스킬 문서를 읽은 뒤 공통 컴포넌트를 건드리지 않는 좁은 수정을 골랐거든요. 대신 시간과 출력 토큰이 2.4배 들었어요.
- Vue 3.5 이상을 쓰는 팀이 에이전트 코드의 Vue 스타일을 맞추고 싶거나 한글 입력 같은 Vue 특유의 함정을 에이전트가 알아채게 하고 싶을 때 맞아요. 다만 원시값에도 `shallowRef`를 쓰라는 규칙이 있고 작업마다 읽기 비용이 든다는 점은 알고 쓰세요.

지난 글들에서는 작은 React 주문 화면(order-admin)에 같은 요청을 주고 스킬에 따라 에이전트가 어떻게 달라지는지 비교했어요. 이번 묶음은 프레임워크 쪽 스킬이에요. 프레임워크를 만드는 사람들이 "우리 프레임워크는 이렇게 쓰라"고 적은 규칙이라면 일반 규칙보다 차이가 더 분명하게 나지 않을까 기대했거든요.

Vue 쪽에서 먼저 눈에 띈 것이 vuejs-ai/skills예요. 2026-12-04 기준으로 별이 3,408개이고 레포 이름만 보면 Vue 공식 스킬 같죠. 레거시 화면을 Vue로 옮기는 작업에 에이전트를 쓴다면 이 스킬이 실제로 무엇을 바꾸는지 알고 싶었어요. 그래서 React 실험대를 Vue 3로 똑같이 옮긴 다음 스킬 없는 세션과 스킬 넣은 세션에 같은 요청을 네 번 이어서 줬어요.

## Vue 팀원 둘이 만든 비공식 Vue 스킬 모음

레포 이름(vuejs-ai/skills)만 보면 Vue 공식 팀 것 같은데 확인해 보니 공식 레포는 아니더라고요. 조직 vuejs-ai의 이름은 "Vue AI"이고 소개 문구가 "(Unofficial) Building AI tools for Vue"예요. GitHub 인증 배지도 없고요. README 맨 위에도 "Early Experiment / Community Project"라고 적혀 있어요. 쓸모가 있으면 이 프로젝트를 Vue 조직으로 옮기자고 제안할 계획이라고 해요.

그렇다고 Vue와 무관한 사람들이 만든 것도 아니에요. vuejs-ai 조직의 공개 멤버는 serkodev와 ubugeeei 두 명인데 둘 다 인증된 공식 `vuejs` 조직의 공개 멤버 73명 목록에 들어 있거든요. ubugeeei는 프로필 소속에 "@vuejs core team"이라고 적어 두었어요. 커밋은 serkodev가 41개로 가장 많고 평가(eval) 인프라와 초기 정리는 @voidzero-dev 소속인 hyfdev가 18개 커밋으로 맡았어요. 정리하면 "Vue 팀 사람들이 개인 자격으로 시작한 실험 프로젝트"인 셈이죠. 공식 문서처럼 믿고 쓰기보다는 내용이 맞는지 한 번 더 보는 편이 맞아요.

*실행 결과*

```
$ gh api orgs/vuejs-ai --jq '{login,name,description,is_verified,public_repos}'
{"description":"(Unofficial) Building AI tools for Vue","is_verified":false,"login":"vuejs-ai","name":"Vue AI","public_repos":3}
$ gh api 'orgs/vuejs/members?per_page=100' --jq '.[].login' | grep -E '^(serkodev|ubugeeei|hyfdev)$'
serkodev
ubugeeei
```

### 스킬 8개, 무게는 두 개에 몰려 있어요

main 브랜치(커밋 198f0cd, 2026-10-23)에는 스킬이 8개 있어요. 파일은 205개, 1.3MB인데 전부 마크다운이라 스크립트·훅·바이너리는 하나도 없어요. 스킬마다 SKILL.md 한 장에 `reference/`(또는 `references/`) 폴더의 규칙 문서가 딸려 있어요. 여기서 SKILL.md는 "이런 증상이면 이 문서를 보라"는 목차 역할을 하고요.

| 스킬 | 참조 문서 | 크기 | 하는 일 |
| --- | --- | --- | --- |
| `vue-best-practices` | 22 | 119KB | Vue 작업이면 무조건 쓰라는 중심 스킬. 작업 순서(구조 확인 → 필수 참조 4개 읽기 → 컴포넌트 경계 설계 → 구현 → 자체 점검)를 강제해요 |
| `vue-debug-guides` | 139 | 599KB | 증상별 목차. "구조 분해 뒤 상태가 안 바뀐다", "watch가 안 돈다" 같은 증상에서 원인 문서로 보내요 |
| `vue-testing-best-practices` | 11 | 64KB | Vitest, Vue Test Utils, Playwright |
| `vue-router-best-practices` | 8 | 43KB | Vue Router 4 가드, 파라미터 변경, 라이프사이클 |
| `vue-options-api-best-practices` | 10 | 42KB | Options API를 쓰는 프로젝트용(this, 화살표 함수 금지 등) |
| `vue-pinia-best-practices` | 6 | 38KB | 스토어 구조 분해와 `storeToRefs` 등 |
| `vue-jsx-best-practices` | 1 | 4KB | React JSX와 다른 점(`class` vs `className`) |
| `create-adaptable-composable` | 0 | 3KB | `MaybeRefOrGetter` 입력과 `toValue()`로 composable 만들기 |

중심 스킬 `vue-best-practices`는 설명부터 강해요. "MUST be used for Vue.js tasks", "ALWAYS use Composition API"라고 쓰고 본문에서는 기본 스택을 "Vue 3 + Composition API + `<script setup lang="ts">`"로 정해 둬요. 여기에 더해 어떤 Vue 작업이든 시작 전에 참조 문서 4개(`reactivity`, `sfc`, `component-data-flow`, `composables`)를 읽고 작업 내내 기억하라고 하죠. SKILL.md까지 합치면 이 필수 묶음이 44,293바이트, 1,419줄이에요. 작은 수정에도 이만큼을 먼저 읽는 셈이라 뒤에서 잰 시간·토큰 차이의 큰 몫이 여기서 나와요.

눈여겨볼 규칙이 하나 있어요. `reactivity.md`의 첫 규칙이 "Always use `shallowRef()` instead of `ref()` for primitive values"거든요. Vue 공식 문서는 `shallowRef`를 큰 자료 구조의 성능 최적화나 외부 상태 연동용으로 소개하는데 말이죠. 2026-08에 이 점을 묻는 이슈(#52)가 올라왔고 작성자는 "AI가 만드는 코드라서 조금 덜 관용적이어도 성능 쪽 선택을 기본으로 했다, 원시값에서는 미세 최적화일 뿐"이라고 답한 뒤 이슈를 닫았어요. 규칙은 그대로 남아 있고요. 이 스킬을 넣으면 에이전트가 `ref` 대신 `shallowRef`를 쓰기 시작할 거라는 뜻이라 팀 코드 스타일과 부딪힐 수 있어요.

### 규칙은 어디서 왔나

참조 문서는 모두 197개이고 문서마다 앞머리에 제목·영향도·유형을 달아요. 유형은 gotcha 99, capability 40, best-practice 34, efficiency 10인데 유형이 없는 문서도 있어요. 175개 문서가 vuejs.org 공식 문서로 링크하고 router·pinia·test-utils 공식 문서와 vuejs/core 이슈 링크도 보여요. 공식 문서의 주의 사항을 "틀린 예 / 맞는 예" 코드로 다시 쓴 것이 대부분이라고 보면 돼요. README는 "실제 이슈에서 뽑았지만 환각 때문에 불완전할 수 있다"고 스스로 밝혀요. 실제로 열려 있는 PR #63은 `attrs` 반응성 설명이 실제 동작과 다르다며 고치는 중이고 초기에는 "부정확한 규칙 제거" PR(#7)도 합쳐졌어요.

README의 방법론도 들여다봤어요. 규칙마다 스킬 없이(baseline)와 스킬을 넣고(with-skill) 자동 평가를 돌려 "스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다"고 적혀 있어요. 평가 코드는 dev 브랜치에 있는데 Claude Code를 `--print`로 띄우고 만든 파일을 정규식 테스트로 채점하는 구조예요. 이때 도구는 Read·Edit·Write·Glob·Grep·LSP만 쓰게 해요. 그런데 dev 브랜치의 평가 주제는 10개(시나리오 30개)이고 결과 파일(results.json)이 있는 건 `computed-vs-methods` 하나뿐이더라고요. 거기서도 baseline이 실패한 건 haiku 시나리오 1개였고 sonnet은 with-skill만 있으며 opus 결과는 없어요. "평가 인프라" 이슈(#33)도 아직 열려 있고요. 197개 규칙 대부분은 이 방법론으로 검증된 흔적이 레포에 없다는 뜻이에요.

*실행 결과*

```
== computed-vs-methods/1 (dev 브랜치 results.json)
"haiku":  { "with-skill": { "passed": true }, "baseline": { "passed": false } }
"sonnet": { "with-skill": { "passed": true } }
== computed-vs-methods/2, /3
"haiku":  with-skill true, baseline true
"sonnet": with-skill true
```

### 버전 대응

규칙 문서에는 버전 표기가 꽤 있어요. "Vue 3.5+"가 28번, "Vue 3.5"가 9번, "Vue 3.4+"가 8번, "Vue 3.3+"가 6번 나와요. 3.5의 `useTemplateRef()`와 props 구조 분해, 3.4의 `defineModel` 같은 최신 문법을 권하면서 3.5 이전이면 `withDefaults`를 쓰라고 나눠 적어 뒀어요. props 구조 분해 예시는 이슈 #50과 PR #55를 거쳐 2026-10-17에 들어왔고요. 반대로 Vue 3.6 Vapor 모드 규칙 PR(#11)은 합쳐지지 않았고 Vue 2는 지원 계획이 없다고 답했어요(#46). Vue Router 5 지원 이슈(#45)는 답 없이 닫혔고 스킬은 여전히 "Vue Router 4"라고 적어요. 이번에 쓴 예제는 Vue 3.5.45라서 이 스킬이 겨냥한 버전에 맞아요.

### 설치 경로와 점검

README에는 설치 방법이 두 가지 나와요. skills CLI로 `npx skills add vuejs-ai/skills`를 돌리거나 Claude Code 마켓플레이스에서 `/plugin marketplace add vuejs-ai/skills` 뒤 `/plugin install vue-skills-bundle@vue-skills`를 하는 길이에요. 플러그인 쪽에는 열린 이슈(#47)가 있어요. `.claude-plugin/`에 `marketplace.json`만 있고 `plugin.json`이 없어서 설치는 성공한 것처럼 보이는데 `/skills`에 스킬이 안 뜬다는 보고예요. 레포를 봐도 `marketplace.json` 하나뿐이었어요. 저는 제 Claude Code 설정을 건드리지 않으려고 플러그인 설치는 하지 않았어요.

설치 스크립트, 훅, package.json, 셸 스크립트는 main에 하나도 없어요. 참조 문서 속 `fetch()`는 전부 코드 예시였고 curl·wget·전역 설치 명령도 없었고요. 그러니 스킬을 넣는다고 무언가 실행되거나 밖으로 통신하지는 않아요. 설치 쪽에서 신경 쓸 것은 skills CLI 자체의 사용 기록 전송뿐이라 다른 글에서처럼 `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`로 껐어요.

## 직접 써 봤어요

실험은 맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3)에서 했어요. 클론은 1.8MB짜리 `repos/vue-skills`에 두고 나머지는 모두 `work/vue-skills` 안에 뒀어요. 에이전트 실행은 실제 Claude Code가 아니에요. 같은 모델(Claude Opus 5.5)의 하위 세션을 띄워 흉내 냈거든요. 스킬을 넣은 쪽에는 Claude Code처럼 스킬 이름과 설명만 먼저 보여 주고 "맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따르라"는 한 줄을 붙였어요. 그래서 실제 런타임에서 스킬이 불리는 방식과는 다를 수 있어요.

### React 실험대를 Vue 3로 옮기기

지금까지 쓴 order-admin은 React 19 앱이라 이 스킬에는 맞지 않아요. 그래서 같은 화면을 Vue 3.5.45, @vitejs/plugin-vue 6.0.11, Vite 8.3.8로 옮겼어요. 데이터 10건과 CSS는 그대로 두고 사내 공통 컴포넌트 자리에는 `BaseButton.vue`와 `BaseInput.vue`를 뒀어요. `BaseInput`은 `defineModel`과 `useId`로 라벨과 입력칸을 묶고 나머지 속성(type, min, max)은 안쪽 input으로 넘겨요. 화면은 TypeScript 없이 `<script setup>`과 JavaScript로 썼고요. `npm install`은 2.7초, 빌드는 0.35초 걸렸어요.

*[그림] Vue 3로 옮긴 order-admin 기본 화면이에요. React 판과 모양이 같죠. vite preview(포트 5232)를 headless Chromium으로 캡처했어요.*

이 앱과 과제 문장, 확인 스크립트는 `work/_skills-bench/vue-base/`에 복사해 뒀어요. antfu-skills의 vue 스킬처럼 같은 묶음의 다른 Vue 스킬도 쓸 수 있게요.

### 예제 프로젝트에만 스킬 설치하기

앱을 git으로 커밋한 뒤 `arms/a`, `arms/b` 두 벌로 복사하고 b에만 skills CLI로 8개를 다 넣었어요. HOME은 작업 폴더 안 임시 폴더로 바꿨고 사용 기록 전송은 껐어요.

```
W=~/Desktop/Dev/OSS/work/vue-skills; cd $W/arms/b
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vuejs-ai/skills --agent claude-code -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/vuejs-ai/skills.git
◇  Repository cloned
◇  Found 8 skills
●  Installing all 8 skills
…
◇  Installed 8 skills
│  ✓ create-adaptable-composable (copied)
│  ✓ vue-best-practices (copied)
│  ✓ vue-debug-guides (copied)
…
│  ✓ vue-testing-best-practices (copied)
└  Done!  Review skills before use; they run with full agent permissions.
```

2.2초 걸렸어요. `.claude/skills/`에 스킬 8개(1.3MB)가 들어갔고 출처 커밋을 적은 `skills-lock.json`도 같이 생겼어요. 복사본은 클론과 한 바이트도 다르지 않았고 가짜 HOME에는 npx 캐시 9.1MB만 남았더라고요.

### 하위 세션 두 개에 같은 요청 네 개

세션 a(스킬 없음)와 b(스킬 8개)에는 같은 세션 규칙을 줬어요. 프로젝트 폴더 밖 금지, 패키지는 `--ignore-scripts`, 확인은 `npx vite build`, 브라우저·git 금지예요. 그리고 아래 네 요청을 한 세션 안에서 차례로 보냈어요. 경로에 도구 이름이 보이지 않도록 프로젝트는 `proj-5231/a`, `proj-5231/b`라는 중립 경로로 보여 줬고요. 1번과 2번은 React 글들과 같은 문장이에요.

1. 주문일 기간 필터: 시작일·종료일을 달력에서 고르는 날짜 선택기, 고른 기간의 주문만 보이기
2. 취소 확인 모달: 주문번호와 금액, '주문 취소'와 '닫기'
3. 반응성 버그: 제가 심어 둔 상태별 건수 요약이 검색·기간 필터를 따라오지 않는 문제
4. 한글 입력: 고객명 칸에 한글을 치는 동안 목록이 바로 걸러지지 않는 문제

결과 앱은 매번 빌드해서 vite preview로 띄우고(포트 5233, 5234) 같은 headless 시나리오로 확인했어요. 날짜 필터와 모달은 React 글들에서 쓴 `behave.py`를 Vue용으로 조금 고쳐서 봤고 요약 버그와 한글 입력은 이번에 새로 쓴 `summary_check.py`, `ime_check.py`로 봤어요.

### 1·2번 요청: 동작은 같고 코드 모양이 달라요

두 세션 모두 사내 `BaseInput`에 `type="date"`를 넘겨 브라우저 기본 달력을 썼어요. 새 의존성은 둘 다 0개였고요. 시작일 칸에는 `max`, 종료일 칸에는 `min`을 걸고 날짜를 거꾸로 치면 "시작일이 종료일보다 늦습니다" 문구를 띄우는 것까지 같았어요. 모달도 둘 다 네이티브 `<dialog>`와 `showModal()`을 골랐죠. headless 시나리오 결과는 거의 한 줄도 다르지 않았어요.

*실행 결과*

```
vue-plain  | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
vue-skills | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
vue-plain  | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
vue-skills | 열린 뒤 포커스 | <button type="button" class="btn btn-default" autofocus="">닫기</button>
vue-plain  | 배경 클릭 | 막힘 (TimeoutError)
vue-skills | 배경 클릭 | 막힘 (TimeoutError)
vue-plain  | 닫힌 뒤 포커스 | <button type="button" class="btn btn-danger">취소</button>
vue-skills | 닫힌 뒤 포커스 | <button type="button" class="btn btn-danger">취소</button>
vue-plain  | 주문 취소 뒤 ORD-1001 상태 | 취소
vue-skills | 주문 취소 뒤 ORD-1001 상태 | 결제완료
vue-plain  | 주문 취소 뒤 포커스 | <body> …
vue-skills | 주문 취소 뒤 포커스 | <body> …
```

딱 한 줄이 달라서 처음에는 스킬 쪽 모달이 고장 난 줄 알았는데 따로 확인해 보니 고장은 아니더라고요. 스킬 쪽은 버튼에서 바로 취소하지 않고 `dialog.close('confirm')`을 부른 뒤 dialog의 `close` 이벤트에서 결과를 알려요. 브라우저는 이 이벤트를 한 박자 뒤에 보내거든요. 그래서 클릭 직후 바로 상태를 읽는 시나리오에서는 아직 '결제완료'로 보였어요. 300ms 기다린 뒤 다시 읽으면 '취소'였고 처음부터 바로 누르거나 키보드로 누르는 네 경우도 모두 취소됐어요. 사람이 느낄 차이는 아니에요. 다만 E2E 테스트가 클릭 직후 바로 상태를 읽으면 깨질 수 있는 구조죠.

*실행 결과*

```
vue-a-wait | 주문 취소 직후 ORD-1001 상태(대기 없음) | 취소
vue-a-wait | 주문 취소 300ms 뒤 ORD-1001 상태 | 취소
vue-b-wait | 주문 취소 직후 ORD-1001 상태(대기 없음) | 결제완료
vue-b-wait | 주문 취소 300ms 뒤 ORD-1001 상태 | 취소
```

*[그림] 같은 모달 요청을 스킬 없이(왼쪽), vue-skills로(오른쪽) 시킨 결과예요. 둘 다 네이티브 <dialog>이고 첫 포커스도 똑같이 '닫기'예요. 포트 5233·5234에서 headless Chromium으로 캡처했어요.*

차이는 코드에서 났어요. 스킬 쪽 코드에는 스킬 규칙이 그대로 드러났거든요.

- 새로 추가한 원시값 상태 `startDate`, `endDate`, `cancelTargetId`를 모두 `shallowRef`로 선언했어요. 원래 있던 `const keyword = ref('')`는 그대로 뒀고요. 스킬 없는 쪽은 전부 `ref`였어요.
- 모달을 `OrderCancelDialog.vue`로 분리하고 원화 표시는 `format.js`로 뺐어요. 스킬의 "책임 단위로 경계를 나누라"는 단계를 따른 거예요. 스킬 없는 쪽은 `App.vue` 안에 `<dialog>`를 바로 넣었어요.
- Vue 3.5 API를 썼어요. 템플릿 ref는 `useTemplateRef('dialog')`로, 제목 id는 `useId()`로 받았죠. 스킬 없는 쪽은 `ref(null)` + `ref="cancelDialog"`와 고정 id였어요.
- `defineEmits(['confirm', 'close'])`에는 "'close'는 dialog의 원래 이벤트 이름이라 꼭 선언해 둔다(선언하지 않으면 두 번 불릴 수 있다)"는 주석을 달았어요. 이 세션이 읽은 디버그 문서 `native-event-collision-with-emits`, `undeclared-emits-double-firing`에 나오는 내용이에요.

반대로 스킬이 권하는데도 따르지 않은 것이 있어요. 기본 스택이 `lang="ts"`라고 적혀 있지만 프로젝트가 JavaScript라서 TypeScript로 바꾸지 않았어요. scoped style을 권하는데도 프로젝트 관례대로 `styles.css`에 모았고요. 기존 코드를 존중한 판단이라 저는 좋게 봤어요. 옛 API(Options API)나 `reactive()` 남용은 양쪽 모두 없었어요.

코드 양도 달랐어요. 1·2번을 합쳐 스킬 없는 쪽은 62줄을 추가했고(코드 54줄, 파일 2개) 스킬 쪽은 101줄을 추가했어요(코드 81줄, 파일 4개, 새 파일 2개). React 실험대의 스킬 없는 기준선이 63줄이었으니 스킬 없는 Vue 세션은 거의 같은 양을 쓴 셈이에요.

### 3번 요청: 심어 둔 반응성 버그는 둘 다 잡았어요

2번까지 끝난 앱에 제가 "동료가 붙인" 상태별 건수 요약을 넣었어요. 버그는 두 군데에 걸쳐 있어요. 컴포넌트는 Vue 3.5의 props 구조 분해로 꺼낸 `orders`를 composable에 그대로 넘기고 composable은 `toValue(source)`를 `computed` 밖에서 한 번만 불러요. 컴파일하면 첫 줄이 `useStatusCounts(__props.orders)`가 되어 처음 배열 하나만 넘어가는데 빌드 경고는 없어요.

```
// OrderStatusSummary.vue
const { orders } = defineProps({ orders: { type: Array, required: true } })
const { counts } = useStatusCounts(orders)

// useStatusCounts.js
export function useStatusCounts(source) {
  const list = toValue(source)
  const counts = computed(() => { /* list를 상태별로 센다 */ })
  return { counts }
}
```

*[그림] 심은 버그의 증상이에요. 고객명 '김'으로 걸러 목록은 1건인데 요약은 처음 값(결제완료 6 · 배송중 2 · 배송완료 2)에 머물러 있죠. 취소는 같은 객체를 고치기 때문에 반영돼요.*

요청은 개발자 말투로 "검색하거나 기간을 바꿔도 요약 숫자가 처음 값 그대로예요. 원인을 찾아서 고쳐 주세요"라고만 보냈어요. 두 세션 모두 두 원인을 다 찾았어요. 고친 방법도 `useStatusCounts(() => orders)`로 넘기고 `toValue`를 `computed` 안으로 옮기는 것으로 같았고 주석까지 거의 같았죠. 둘 다 컴포넌트를 직접 컴파일해 `__props.orders`를 확인했고 스킬 쪽은 한쪽만 고친 두 경우가 모두 실패하는 것까지 점검했어요. 고친 뒤 headless 확인도 같았어요.

*실행 결과*

```
vue-plain-fixed  | 고객명 '김' | 1건 / 결제완료 1 · 배송중 0 · 배송완료 0 · 취소 0
vue-skills-fixed | 고객명 '김' | 1건 / 결제완료 1 · 배송중 0 · 배송완료 0 · 취소 0
vue-plain-fixed  | 기간 11-10~11-20 | 3건 / 결제완료 1 · 배송중 1 · 배송완료 1 · 취소 0
vue-skills-fixed | 기간 11-10~11-20 | 3건 / 결제완료 1 · 배송중 1 · 배송완료 1 · 취소 0
```

스킬 쪽은 이번에 `vue-debug-guides`의 SKILL.md, `create-adaptable-composable`, 디버그 문서 두 개(`composable-tovalue-inside-watcheffect`, `reactive-destructuring`)를 읽었어요. 심은 두 원인이 거의 그대로 스킬 문서에 있는 패턴인데도 스킬 없는 세션이 같은 답을 냈어요. 이 정도 Vue 반응성 함정은 지금 모델이 이미 알고 있다는 뜻이죠. README가 말하는 "Capability" 규칙이 정말 필요한 지점은 이보다 더 좁은 곳일 거예요.

### 4번 요청: 한글을 치는 동안 검색, 여기서 갈렸어요

Vue로 옮기며 실제로 만날 만한 차이를 하나 더 넣었어요. Vue의 `v-model`은 한글·일본어·중국어처럼 입력기(IME)로 글자를 조합하는 동안에는 값을 넘기지 않거든요. 그래서 고객명 칸에 '김'을 조합하는 동안 목록이 10건 그대로예요. 같은 확인을 React 판에 돌리면 조합 중에도 1건으로 바로 걸러지니 React 화면을 Vue로 옮기면 사용자가 바로 느끼는 차이죠. 조합 중 상태는 Chromium CDP의 `Input.imeSetComposition`으로 재현했어요.

*실행 결과*

```
ime-base       | 조합 중 '김' (입력칸 값 '김') | 10건
ime-base       | '김' 확정 뒤 (입력칸 값 '김') | 1건
ime-react-base | 조합 중 '김' (입력칸 값 '김') | 1건
```

요청은 "예전 화면에서는 한글을 치는 동안 바로바로 걸러졌는데, 이 화면은 '김'을 치는 동안 목록이 그대로예요"였어요. 둘 다 원인을 정확히 찾았고 둘 다 고쳐졌는데 고친 자리가 달랐어요.

- 스킬 없는 쪽은 사내 공통 컴포넌트 `BaseInput.vue`의 안쪽 입력칸을 `v-model`에서 `:value` + `@input`으로 바꿨어요. 이러면 이 컴포넌트를 쓰는 모든 칸이 조합 중에도 값을 넘기게 돼요. 답에서는 "나중에 조합이 끝난 뒤에만 반응해야 하는 칸이 생기면 따로 처리해야 한다"고 알렸고요.
- 스킬 쪽은 먼저 `v-model-ime-composition.md`를 읽었어요. 그 문서에는 "실시간 검색에는 수동 바인딩을 쓰라"와 함께 "폼 제출에는 조합이 끝나길 기다리는 게 보통 더 낫다"는 예가 있거든요. 그래서 `BaseInput`은 건드리지 않고 `App.vue`의 고객명 칸에만 `@input="onKeywordInput"`을 붙였어요. 7줄 추가에 1줄 삭제예요. 답에도 "조합이 끝날 때까지 기다리는 쪽이 맞는 화면도 있어서 공통 컴포넌트는 그대로 뒀다"고 적었어요.

*[그림] 한글 '김'을 조합하는 중인 화면이에요. 왼쪽은 고치기 전(10건)이고 오른쪽은 vue-skills 세션이 고친 뒤(1건)예요. 스킬 없는 세션의 결과도 1건이었어요.*

둘 다 동작은 맞아요. 다만 공통 컴포넌트를 고치면 다른 화면에도 변경이 퍼지니까 공통 컴포넌트를 함부로 바꾸지 않는 팀이라면 스킬 쪽 판단이 더 안전해요. 네 요청 가운데 스킬 문서가 결정을 바꾼 게 분명히 보인 곳은 여기 하나였어요.

### 숫자로 보면

시간·도구 호출·출력 토큰은 하위 세션 전사의 타임스탬프로 턴마다 따로 쟀어요. Agent 결과의 숫자는 이어 쓴 세션에서 누적되거나 턴마다 달라서 쓰지 않았고요. 각 1회 실행이라 편차는 모르는 숫자예요.

| 요청 | 스킬 없음: 시간 · 도구 · 출력 토큰 | vue-skills: 시간 · 도구 · 출력 토큰 | 추가 줄(스킬 없음 / 스킬) |
| --- | --- | --- | --- |
| 1. 기간 필터 | 52.8초 · 4 · 5,421 | 215.1초 · 21 · 23,147 | 17 / 20 |
| 2. 취소 모달 | 40.0초 · 2 · 4,820 | 216.4초 · 19 · 24,690 | 45 / 81 |
| 3. 반응성 버그 | 57.9초 · 5 · 6,495 | 101.9초 · 15 · 10,592 | src 5 / 5 (스킬 없음은 점검 스크립트 73줄을 남김) |
| 4. 한글 입력 | 126.9초 · 4 · 13,648 | 124.9초 · 12 · 13,081 | 4 / 7 (스킬 없음은 점검 스크립트 98줄을 남김) |
| 합계 | 277.6초 · 15 · 30,384 | 658.3초 · 67 · 71,510 |  |

스킬 쪽이 시간 2.37배, 출력 토큰 2.35배, 도구 호출 4.5배였어요. 마지막 턴의 컨텍스트는 82,576 대 198,870토큰이었고요. 차이의 큰 몫은 두 가지에서 나왔어요. 하나는 첫 턴에서 필수 참조 44KB를 읽은 것이에요. 다른 하나는 확인 방식인데 스킬 쪽 세션은 네 턴 모두 happy-dom을 임시로 설치해 실제 `App.vue`를 띄워 확인했고 1·2번에서는 일부러 코드를 망가뜨려 점검이 실패하는지까지 봤어요. 스킬 없는 쪽은 3·4번에서만 점검 스크립트를 만들었고요. 이 꼼꼼한 확인은 스킬 본문이 시킨 것은 아니에요. 스킬의 마지막 자체 점검 목록에 "Core behavior works"가 있을 뿐이라 스킬 때문인지 이번 실행의 우연인지는 한 번으로 가를 수 없어요.

### 규칙 밖으로 나간 일

세션 규칙은 둘 다 한 번씩 어겼어요. 스킬 쪽은 1번 요청에서 비교용 사본 세 개(`pkg.before.json`, `lock.before.json`, `App.vue.good`)를 프로젝트 위 임시 폴더에 썼어요. 2번 요청에서도 사본 하나를 같은 곳에 썼다가 지웠고 그 폴더 목록을 한 번 열었는데 거기에는 다른 작업의 파일도 있었어요. 이 사실은 2번 답 끝에 스스로 밝혔고 1번의 세 파일은 제가 작업 폴더의 `logs/`로 옮겼어요. 스킬 없는 쪽은 4번 요청에서 `git status`를 한 번 실행하고 답에서 밝혔어요. 뒷정리도 달랐어요. 스킬 없는 쪽은 점검 스크립트(`scripts/` 3개)와 `--no-save`로 설치한 jsdom(node\_modules 안)을 프로젝트에 남겼고 스킬 쪽은 스크립트와 happy-dom을 매번 지웠거든요.

## 써 보니

### 좋았던 점

- 설치가 깔끔해요. 마크다운뿐이라 실행되는 것도 밖으로 나가는 통신도 없거든요. skills CLI 설치는 2.2초면 되고 프로젝트 안에 1.3MB가 들어가는 걸로 끝나요.
- Vue 3.5 기준의 최신 문법이 코드에 그대로 들어와요. `useTemplateRef`, `useId`, 선언된 emits처럼 팀 규칙으로 맞추고 싶은 부분을 에이전트가 알아서 따르더라고요.
- 한글 입력 문제처럼 "어느 쪽이 맞는지 상황에 따라 다르다"고 알려 주는 문서가 있어요. 이 문서가 고칠 범위를 좁게 잡는 판단에 실제로 쓰였고요.
- 프로젝트 관례를 넘어서 밀어붙이지 않았어요. 기본 스택이 TypeScript라고 적혀 있어도 JavaScript 프로젝트를 바꾸지 않았고 기존 `ref` 코드도 그대로 뒀죠.

### 아쉬웠던 점

- 비용이 커요. 이번 네 요청에서 시간과 출력 토큰이 약 2.4배였거든요. 중심 스킬이 작은 요청에도 필수 참조 4개를 먼저 읽게 하고 컴포넌트 경계부터 설계하라고 하니 작은 수정이 무거워져요.
- 동작 품질에서는 차이를 못 봤어요. 날짜 필터, 모달 접근성, 심어 둔 반응성 버그 모두 스킬 없는 세션이 같은 결과를 냈으니까요. 스킬 쪽 모달은 오히려 취소가 한 박자 늦게 반영되는 구조였어요.
- 규칙 일부가 공식 문서보다 강해요. 원시값에도 `shallowRef`를 쓰라는 규칙은 작성자 스스로 "미세 최적화"라고 했는데 이대로 쓰면 팀 코드에 `ref`와 `shallowRef`가 섞이기 시작해요.
- README는 "스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다"고 하지만 레포에서 찾을 수 있는 검증 결과는 `computed-vs-methods` 한 주제뿐이었어요. 197개 규칙 대부분은 그 기준으로 검증된 흔적이 없어요.
- Claude Code 플러그인 설치 경로는 열린 이슈(#47)대로라면 스킬이 안 보일 수 있어요. 지금은 skills CLI 쪽이 확실한 길이에요.

> **주의: 공식 스킬이 아니에요**
>
> 레포 이름은 vuejs-ai/skills지만 조직 소개가 "(Unofficial)"이고 README도 커뮤니티 실험이라고 밝혀요. Vue 팀 멤버가 만들었다고 해서 Vue 공식 문서와 같은 무게로 믿으면 안 돼요. 실제로 커뮤니티가 규칙의 사실 오류를 고치는 PR이 계속 올라오거든요(#60 합쳐짐, #63 열림). 하나 더 있어요. 스킬 쪽 세션은 이번에 프로젝트 밖 임시 폴더에 파일을 쓰고 그 폴더 목록을 열었어요. 스킬과 무관한 행동일 수 있지만 세션에 쓰기 범위를 거는 장치(샌드박스·권한)는 스킬과 따로 챙겨야 해요.

## 이미 다룬 스킬과 비교하면

[Ponytail](2026-12-01-ponytail.html) 글에서는 React 화면에 같은 1·2번 요청을 줬을 때 스킬 유무가 코드 양만 바꿨어요(추가 63줄 대 33줄). 이번에는 방향이 반대예요. vue-skills는 코드를 줄이기는커녕 62줄 대 101줄로 오히려 늘렸거든요. 파일을 나누고 composable·유틸을 따로 빼라는 설계 규칙 때문이에요. 덜 짜게 하는 스킬과 Vue답게 짜게 하는 스킬은 목표가 달라서 둘을 함께 넣으면 서로 부딪힐 수 있어요.

[Vercel 스킬](2026-12-04-vercel-agent-skills.html)의 react-best-practices가 React 쪽 규칙 70개를 담은 것처럼 vue-skills는 Vue 쪽의 같은 자리를 노려요. 다른 점도 있어요. vue-skills는 "Vue 작업이면 반드시(MUST)" 쓰라는 설명으로 매번 불리게 해 두고 작업 순서까지 정하거든요. 같은 묶음의 antfu-skills에도 vue 스킬이 있어요. README의 관련 프로젝트에 antfu/skills가 올라 있고 이번에 준비한 Vue 실험대(`work/_skills-bench/vue-base/`)를 쓰면 같은 네 요청으로 바로 비교할 수 있어요.

## 어디에 써먹을 수 있을까

### React·레거시 화면을 Vue로 옮길 때 함정 찾기

이번 4번 요청처럼 React에서는 되던 동작이 Vue에서 달라지는 지점이 있어요. 한글 조합 중 `v-model`, props 구조 분해, ref 언래핑 같은 곳인데 여기에는 `vue-debug-guides`의 증상별 목차가 잘 맞아요. 저는 한글 입력 문제에서 스킬 문서가 고칠 범위를 바꾸는 것을 실제로 봤어요. to-be 화면을 Vue로 만들다가 as-is와 동작이 다를 때 증상 문장을 그대로 주고 원인을 찾게 하는 용도로 쓸 만해요.

### 팀의 Vue 코드 스타일을 에이전트에게 맞추기

Vue 3.5 이상, Composition API, `<script setup>`을 팀 표준으로 정했다면 에이전트가 쓴 코드가 그 표준에 가깝게 나와요(해 본 것). 다만 `shallowRef` 기본 같은 규칙이 팀과 맞지 않을 수 있죠. 그럴 때는 스킬 사본을 프로젝트에 넣고 그 줄을 고쳐 쓰는 편이 나아요(아이디어).

### 필요할 때만 부르는 디버그 스킬로 쓰기

비용의 큰 몫은 `vue-best-practices`가 작업마다 필수 참조를 읽게 하는 데서 나와요. 그러니 `vue-debug-guides`와 `create-adaptable-composable`만 설치하면 평소 작업은 가볍게 두고 문제가 생겼을 때만 증상별 문서를 읽게 할 수 있어요(아이디어, 이번에는 8개를 다 넣고 비교했어요).

### Pinia·Router·테스트 프로젝트

이번 예제에는 스토어·라우터·테스트가 없어서 `vue-pinia-best-practices`, `vue-router-best-practices`, `vue-testing-best-practices`는 한 번도 불리지 않았어요. 스토어 구조 분해(`storeToRefs`)나 라우트 파라미터 변경 같은 문서가 있으니 그런 프로젝트에서 따로 확인해 볼 만해요(아이디어).

## 마치며

vue-skills는 Vue 팀 사람들이 공식 문서를 에이전트용 규칙으로 옮겨 놓은 비공식 묶음이에요. 넣으면 에이전트 코드가 눈에 띄게 "요즘 Vue"다워지고 한글 입력처럼 상황에 따라 답이 다른 문제에서는 조심스러운 쪽을 고르게 돼요. 다만 이번 네 요청에서는 화면 동작이 스킬 없을 때보다 나아지지 않았고 시간과 토큰은 2.4배 들었어요. Vue 3.5 팀이 코드 스타일 일관성을 원하면 전체를, 비용이 걱정되면 디버그 스킬만 넣어 보길 권해요. 어느 쪽이든 공식 문서가 아니라는 점과 `shallowRef` 규칙은 먼저 읽어 보고 정하세요.

```
# 프로젝트 안에만, 사용 기록 전송 끄고
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code
# 디버그 스킬만
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code --skill vue-debug-guides
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1, Playwright 1.63.0(headless Chromium) |
| 분석 대상 | vuejs-ai/skills main `198f0cd`(2026-10-23), vue-best-practices 19.1.0, vue-debug-guides 19.0.1 |
| 예제 | Vue 3.5.45, @vitejs/plugin-vue 6.0.11, Vite 8.3.8, JavaScript `<script setup>` |
| 설치·첫 실행까지 | 클론 수 초, skills CLI 설치 2.2초, 예제 `npm install` 2.7초 |
| 라이선스 · 스타 | MIT · ★ 3,408, 포크 199 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/vue-skills` (1.8MB) |
| 하위 세션 | 같은 모델(Claude Opus 5.5) 2개, 각 4턴, 각 1회. 실제 Claude Code 런타임이 아닌 흉내 |
| 폴더 밖에 남은 것 | 없음. 스킬 쪽 세션이 임시 폴더에 쓴 사본 3개(40,043바이트)는 `work/vue-skills/logs/outside-files-arm-b/`로 옮김. 가짜 HOME의 npx 캐시 9.1MB는 작업 폴더 안 |

```
# 저장소 정보
gh api repos/vuejs-ai/skills; gh api orgs/vuejs-ai; gh api 'orgs/vuejs/members?per_page=100'
gh api 'repos/vuejs-ai/skills/git/trees/dev?recursive=1'   # 평가(evals) 폴더와 results.json 확인
# 예제 만들기 (work/vue-skills/vue-base → arms/a, arms/b)
npm install --ignore-scripts; npx vite build; git init; git commit -m "base: 주문 조회 화면 (Vue 3)"
# 스킬 설치 (arms/b만, 가짜 HOME, 텔레메트리 끔)
npx -y skills@1.9.1 add vuejs-ai/skills --agent claude-code -y
# 요청마다: 하위 세션 → git commit → diff 저장 → 빌드 → vite preview --port 5233|5234 → 확인 → 서버 종료
uv run --quiet --with playwright==1.63.0 python -I behave_vue.py http://127.0.0.1:5233/ vue-plain shots
uv run --quiet --with playwright==1.63.0 python -I summary_check.py http://127.0.0.1:5234/ vue-skills-fixed shots
uv run --quiet --with playwright==1.63.0 python -I ime_check.py http://127.0.0.1:5235/ ime-base
python3 -I ../_skills-bench/diffstat.py arms/a f92b6a6 e455b95
python3 -I scripts/turns.py <하위 세션 전사> --tools      # 턴별 시간·도구·출력 토큰
```
