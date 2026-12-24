---
name: 2026-12-04-vue-skills
description: "원문 글: 비공식 Vue 스킬 vuejs-ai/skills, 4가지 과제로 검증한 코드와 비용 차이. vuejs-ai/skills는 Vue 3 Composition API 규칙 문서 197개를 에이전트 스킬 8개로 묶은 커뮤니티 저장소입니다."
metadata:
  type: "article"
  title: "비공식 Vue 스킬 vuejs-ai/skills, 4가지 과제로 검증한 코드와 비용 차이"
  date: "2026-12-04"
  repo: "vuejs-ai/skills"
  tags: ["AI×FE", "에이전트 스킬", "Vue", "레거시 현대화", "토큰 비용"]
  reading_minutes: 24
  byline: "github.com/vuejs-ai/skills 읽는 데 24분 main 198f0cd, vue-best-practices 19.1.0"
  human_page: "../../site/2026-12-04-vue-skills.html"
---

# 비공식 Vue 스킬 vuejs-ai/skills, 4가지 과제로 검증한 코드와 비용 차이

vuejs-ai/skills는 Vue 3 Composition API 규칙 문서 197개를 에이전트 스킬 8개로 묶은 커뮤니티 저장소입니다.

## 요약

vuejs-ai/skills는 Vue 팀 멤버 두 명이 시작한 비공식 Vue 스킬 8개 묶음입니다. 같은 Vue 3.5 주문 화면에 요청 네 개를 스킬 없이 한 번, 스킬을 넣고 한 번 실행해 비교한 결과 화면 동작은 거의 같았고 코드 구조와 비용이 달랐습니다.

**판정: 조건부로 추천합니다** Vue 3.5 이상을 쓰는 팀이 에이전트 코드의 작성 스타일을 맞추고 싶을 때 적합합니다. 다만 소요 시간과 출력 토큰이 약 2.4배 들었고 화면 동작 품질은 스킬 없는 세션과 차이가 없었습니다. 실제 Claude Code 런타임이 아니라 하위 세션으로 재현한 각 1회 실험 기준입니다.

### 중심 스킬이 강제하는 작업 순서

1. **구조 확인**: Vue 작업이면 `vue-best-practices`가 항상 먼저 호출됩니다.
2. **필수 참조 4개 읽기**: `reactivity`, `sfc`, `component-data-flow`, `composables` 문서를 먼저 읽습니다.
3. **컴포넌트 경계 설계**: 책임 단위로 파일을 어떻게 나눌지 먼저 정합니다.
4. **구현**: Composition API와 `<script setup>` 기준으로 작성합니다.
5. **자체 점검**: 마무리 점검 목록으로 핵심 동작을 확인합니다.

### Vue 팀 멤버가 시작했지만 공식 저장소가 아닌 커뮤니티 실험

앞선 글들에서는 React 주문 화면에 같은 요청을 주고 스킬에 따라 에이전트가 어떻게 달라지는지 비교했습니다. 이번에는 프레임워크 전용 스킬을 검증했습니다.

저장소 이름만 보면 Vue 공식 스킬 같지만 실제로는 비공식 프로젝트입니다. 조직 소개가 `(Unofficial) Building AI tools for Vue`이고 README도 `Early Experiment / Community Project`라고 밝힙니다. 다만 공개 멤버인 serkodev와 ubugeeei 두 명 모두 공식 `vuejs` 조직의 공개 멤버 목록에 속해 있습니다.

내용물은 모두 마크다운 파일입니다. 스크립트, 훅, 바이너리가 전혀 없어 스킬을 설치해도 코드가 실행되거나 외부로 통신하지 않습니다.

- 3,408 개: 스타 수, 2026-12-04 기준
- 8 개: 포함된 스킬
- 197 개: 참조 문서
- 44 KB: 작업마다 먼저 읽는 필수 묶음

### 필수 44KB 규칙은 강하지만 자동 평가 결과 파일은 1개뿐

중심 스킬 `vue-best-practices`는 설명에 `MUST be used for Vue.js tasks`를 명시합니다. 모든 Vue 작업 시작 전에 참조 문서 4개를 읽도록 지시하는데 `SKILL.md`까지 합치면 44,293바이트, 1,419줄이라 작은 수정에도 읽기 비용이 발생합니다.

원시값에도 `ref()` 대신 `shallowRef()`를 쓰라는 규칙도 들어 있습니다. Vue 공식 문서는 `shallowRef`를 대형 자료 구조 최적화용으로 안내하며, 이를 지적한 이슈(#52)에 작성자는 원시값에서는 미세 최적화일 뿐이라고 답한 뒤 규칙을 그대로 유지했습니다.

README는 스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다고 설명하지만, dev 브랜치에서 결과 파일이 확인된 평가 주제는 `computed-vs-methods` 하나뿐이었습니다.

**README 설명**

- 규칙마다 baseline과 with-skill 자동 평가
- 스킬 없이 실패하는 규칙만 유지
- 실제 이슈에서 추출한 규칙

**저장소 확인 결과**

- 평가 주제 10개 중 결과 파일은 1개
- baseline 실패는 haiku 시나리오 1개
- 사실 오류를 수정하는 PR #63 진행 중

### React 주문 화면 실험대를 Vue 3.5로 이식해 4단계 비교

기존 실험 앱인 order-admin은 React 19 기반이라 동일 화면을 Vue 3.5.45와 Vite 8.3.8로 옮기고 공통 컴포넌트 자리에 `BaseButton.vue`와 `BaseInput.vue`를 배치했습니다.

앱을 두 벌로 복사해 한쪽에만 skills CLI로 8개 스킬을 설치했으며 소요 시간은 2.2초, `.claude/skills/` 용량은 1.3MB였습니다. 이어서 Claude Opus 5.5 하위 세션 두 개에 기간 필터, 취소 확인 모달, 의도적으로 심은 반응성 버그, 한글 조합 중 검색 네 가지 요청을 순서대로 보냈습니다.

*[그림] Vue 3.5로 옮긴 order-admin 기본 화면입니다. 기존 React 실험 앱과 레이아웃이 동일합니다.*

### 1번과 2번 요청은 화면 동작이 같고 파일 분리와 상태 API가 다름

두 세션 모두 `BaseInput`에 `type="date"`를 넘겨 기본 달력을 썼고 모달도 네이티브 `<dialog>`를 선택했습니다. 추가 의존성은 양쪽 모두 0개였으며 headless 시나리오 결과도 거의 일치했습니다.

유일한 차이는 스킬 세션의 모달 취소 시점이었습니다. dialog의 `close` 이벤트에서 취소를 반영하는 구조라 클릭 직후에는 결제완료 상태가 남고 300ms 뒤에 취소로 바뀌었습니다. 사용자 체감 차이는 없지만 클릭 직후 상태를 단언하는 E2E 테스트는 실패할 수 있습니다.

*[그림] 모달 요청 실행 결과입니다. 왼쪽은 스킬 없음, 오른쪽은 vue-skills 적용 결과이며 초기 포커스는 둘 다 닫기 버튼입니다.*

**스킬 없음**

- 상태를 모두 `ref`로 선언
- `App.vue` 내부에 `<dialog>` 직접 작성
- `ref(null)`과 고정 id 사용
- 추가 62줄, 수정 파일 2개

**vue-skills**

- 신규 원시값 상태를 `shallowRef`로 선언
- `OrderCancelDialog.vue`로 파일 분리
- `useTemplateRef`와 `useId()` 사용
- 추가 101줄, 관련 파일 4개

스킬 기본 스택에 `lang="ts"`가 적혀 있었지만 기존 JavaScript 프로젝트를 TypeScript로 바꾸지 않았고 기존 `ref` 코드도 유지해 프로젝트 관례를 지켰습니다.

### 3번 요청의 이중 반응성 버그는 스킬 유무와 무관하게 둘 다 해결

상태별 건수 요약에 두 가지 반응성 버그를 심었습니다. 컴포넌트는 props 구조 분해로 꺼낸 `orders`를 composable에 값으로 넘기고, composable은 `toValue(source)`를 `computed` 바깥에서 한 번만 호출합니다.

요약 숫자가 초기값에서 바뀌지 않는다는 증상만 전달했는데 두 세션 모두 두 원인을 정확히 찾아 동일한 방식으로 수정했습니다. 스킬 문서에 수록된 대표 패턴이지만 스킬 없는 세션도 같은 해법을 내놓아 현재 모델이 이미 숙지한 영역임을 확인했습니다.

*[그림] 의도적으로 심은 반응성 버그 증상입니다. 고객명 김으로 필터링해 목록은 1건이지만 상단 요약은 초기값에 머물러 있습니다.*

### 4번 요청의 한글 IME 입력 처리에서 수정 범위가 갈림

Vue의 `v-model`은 IME로 한글을 조합하는 동안 값을 갱신하지 않아 고객명 칸에 김을 입력하는 중에는 목록이 10건 그대로 유지됩니다. React 앱을 Vue로 옮길 때 바로 체감되는 동작 차이입니다.

양쪽 모두 원인을 해결했지만 수정 위치가 달랐습니다. 스킬 세션은 `v-model-ime-composition.md`에서 폼 제출에는 조합 완료 대기가 낫다는 안내를 읽고 공통 컴포넌트 대신 해당 검색 칸만 수정했습니다.

*[그림] 한글 김을 조합하는 중의 화면입니다. 왼쪽은 수정 전 10건, 오른쪽은 vue-skills 세션이 수정한 뒤 1건입니다.*

**스킬 없음**

- 공통 컴포넌트 `BaseInput.vue` 직접 수정
- 해당 컴포넌트를 쓰는 모든 입력칸에 영향

**vue-skills**

- `App.vue` 고객명 칸에만 `@input` 추가
- 7줄 추가, 1줄 삭제로 범위 제한

공통 컴포넌트 변경을 제한하는 팀이라면 스킬 세션의 판단이 안전합니다. 네 가지 요청 중 스킬 문서가 설계 결정을 바꾼 지점은 이 항목 하나였습니다.

### 소요 시간 2.37배, 출력 토큰 2.35배 증가

네 요청 합산 결과 스킬 세션은 소요 시간 2.37배, 출력 토큰 2.35배, 도구 호출 4.5배를 기록했습니다. 첫 턴에 필수 참조 44KB를 읽은 비용과 매 턴 happy-dom을 임시 설치해 `App.vue`를 직접 검증한 비용이 합쳐진 결과입니다.

매 턴 happy-dom으로 실행 검증을 수행한 동작은 스킬 본문의 명시 지시가 아니므로 1회 실험만으로 스킬 효과인지 우연인지 단정할 수는 없습니다.

- 277.6 → 658.3 초: 네 요청 합계 시간, 각 1회
- 30,384 → 71,510 토큰: 출력 토큰 합계, 각 1회
- 15 → 67 회: 도구 호출 합계, 각 1회
- 82,576 → 198,870 토큰: 마지막 턴 컨텍스트, 각 1회

### 검증 결과

**된 것**

- skills CLI 설치가 2.2초에 끝나며 실행 스크립트나 외부 통신이 없습니다.
- `useTemplateRef`, `useId`, 선언된 emits 같은 Vue 3.5 문법이 일관되게 반영됐습니다.
- 한글 IME 입력 문제에서 공통 컴포넌트를 건드리지 않고 수정 범위를 좁혔습니다.
- 기존 JavaScript 설정과 기존 `ref` 코드를 임의로 갈아엎지 않았습니다.

**안 된 것과 아쉬운 점**

- 소요 시간과 출력 토큰이 약 2.4배 증가했습니다.
- 날짜 필터, 모달, 반응성 버그의 화면 동작은 스킬 없는 세션과 차이가 없었습니다.
- 스킬 세션의 모달은 `close` 이벤트 기반이라 취소 상태 반영이 한 박자 늦습니다.
- 197개 참조 규칙 중 대다수는 저장소에 자동 검증 결과 파일이 없습니다.
- 플러그인 마켓플레이스 설치 경로는 열린 이슈 #47 기준 스킬이 노출되지 않을 수 있습니다.

### Ponytail 실험 결과와의 코드 증감 대조

**Ponytail, React 실험**

- 불필요한 코드를 줄이는 방향의 스킬
- 1번과 2번 요청 추가 줄 수 63줄 대 33줄로 감소

**vue-skills, Vue 실험**

- 컴포넌트 분리와 최신 Vue 문법을 유도하는 스킬
- 동일 요청 추가 줄 수 62줄 대 101줄로 증가

### 적합한 상황

**적합한 경우**

- Vue 3.5 이상 환경에서 에이전트 코드 스타일을 통일할 때
- React나 레거시 화면을 Vue로 옮기며 입력기 등 동작 차이를 디버깅할 때
- 사내 공통 컴포넌트 수정을 보수적으로 통제하는 팀

**맞지 않는 경우**

- 작은 수정이 잦아 응답 시간과 토큰 비용을 아껴야 할 때
- 원시값 상태에 `shallowRef` 대신 `ref` 사용을 표준으로 정한 팀
- 지원 계획이 없는 Vue 2 프로젝트

### 활용 시나리오

- **React 화면을 Vue로 옮기다 입력이나 반응성 동작이 달라질 때** [직접 확인]: 한글 조합 중 `v-model` 미갱신 같은 증상을 `vue-debug-guides`로 조회해 공통 컴포넌트를 건드리지 않는 국소 수정을 확인했습니다.
- **팀의 Vue 3.5 코드 작성 규칙을 에이전트에 맞출 때** [일부 확인]: `<script setup>`, `useTemplateRef`, `useId` 같은 최신 문법을 따르게 만들며 `shallowRef`처럼 팀 규칙과 다른 항목은 사본에서 수정해 씁니다.
- **평소 읽기 비용을 줄이고 문제 발생 시에만 참조할 때** [아이디어]: `vue-best-practices`를 빼고 `vue-debug-guides`와 `create-adaptable-composable`만 설치해 필요한 순간에만 문서를 읽게 구성할 수 있습니다.
- **Pinia, Vue Router 4, 테스트 코드가 포함된 프로젝트에 적용할 때** [아이디어]: 이번 주문 화면 예제에는 스토어와 라우터가 없어 관련 스킬 3종은 호출되지 않았으므로 해당 스택에서 별도 검증이 필요합니다.

### 설치 전 확인 사항

- [낮음] Vue 공식 스킬이 아닙니다. 조직 소개에 `(Unofficial)`이 명시돼 있고 규칙의 사실 오류를 고치는 PR(#60 병합, #63 진행 중)이 이어지고 있습니다.
- [낮음] skills CLI 자체는 텔레메트리를 전송하므로 설치 시 `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1` 환경변수로 비활성화해야 합니다.
- [낮음] 실험 중 스킬 세션이 프로젝트 상위 임시 폴더에 비교용 파일을 작성하고 목록을 조회했습니다. 파일 쓰기 범위를 제한하는 샌드박스 설정은 에이전트 런타임에서 별도로 걸어야 합니다.

### 시작 명령

토큰 비용을 줄이려면 전체 8개 대신 디버그 스킬만 선택 설치할 수 있습니다(이번 실험에서는 8개 전체를 설치해 비교했습니다).

```
# 프로젝트 안에만, 사용 기록 전송 끄고
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code
# 디버그 스킬만
DISABLE_TELEMETRY=1 npx skills add vuejs-ai/skills --agent claude-code --skill vue-debug-guides
```

## 세 줄 요약

- vuejs-ai/skills는 Vue 공식 조직의 공개 멤버 두 명이 시작했지만 공식 저장소가 아닌 비공식 커뮤니티 프로젝트입니다. 스킬 8개와 참조 문서 197개가 모두 마크다운 파일이라 스크립트, 훅, 텔레메트리가 없습니다. 중심 스킬 `vue-best-practices`는 Vue 작업마다 필수 참조 문서 4개를 먼저 읽게 하며 SKILL.md까지 합치면 44KB입니다.
- Vue 3.5 주문 화면에 기간 필터, 취소 모달, 의도적으로 심은 반응성 버그, 한글 조합 중 검색 네 가지 요청을 스킬 없이 한 번, 스킬을 넣고 한 번 실행해 비교했습니다. 화면 동작은 거의 같았고 두 곳에 걸친 반응성 버그도 양쪽 모두 해결했습니다. 차이는 코드 구조와 비용에서 나타났습니다. 스킬 세션은 `shallowRef`와 `useTemplateRef` 규칙을 적용했고 한글 입력 문제에서는 스킬 문서를 읽은 뒤 공통 컴포넌트를 건드리지 않는 국소 수정을 택한 대신 시간과 출력 토큰을 2.4배 썼습니다.
- Vue 3.5 이상을 쓰는 팀이 에이전트 코드 스타일을 통일하거나 한글 입력기 같은 Vue 고유 동작 차이를 잡아낼 때 적합합니다. 다만 원시값에도 `shallowRef`를 강제하는 규칙과 매 작업 44KB 읽기 비용을 먼저 고려해야 합니다.

앞선 글들에서는 소규모 React 주문 화면(order-admin)에 동일한 요청을 주고 스킬에 따른 에이전트 동작 차이를 비교했습니다. 이번에는 프레임워크 개발자들이 작성한 프레임워크 전용 스킬이 일반 규칙보다 더 뚜렷한 차이를 만드는지 확인했습니다.

대상으로 고른 vuejs-ai/skills는 2026-12-04 기준 스타 3,408개를 기록한 저장소입니다. 레거시 화면을 Vue로 전환할 때 이 스킬이 실제 결과물을 어떻게 바꾸는지 확인하려고 기존 React 실험대를 Vue 3.5로 그대로 옮긴 뒤 스킬 없는 세션과 스킬 적용 세션에 네 가지 요청을 순서대로 전달했습니다.

## Vue 코어 멤버가 개인 자격으로 시작한 비공식 스킬 묶음

저장소 이름인 vuejs-ai/skills만 보면 공식 프로젝트처럼 보이지만 비공식 저장소입니다. vuejs-ai 조직 소개 문구는 (Unofficial) Building AI tools for Vue이며 GitHub 인증 배지도 없습니다. README 상단에도 Early Experiment / Community Project라고 적혀 있고 실효성이 입증되면 향후 Vue 공식 조직 이관을 제안할 계획이라고 밝힙니다.

다만 작성자들은 Vue 코어 생태계 구성원입니다. vuejs-ai 조직의 공개 멤버인 serkodev와 ubugeeei 두 명 모두 공식 `vuejs` 조직의 공개 멤버 73명 명단에 포함돼 있으며 ubugeeei의 프로필 소속은 @vuejs core team입니다. 커밋 수는 serkodev가 41개로 가장 많고 평가 인프라와 초기 정리는 @voidzero-dev 소속 hyfdev가 18개 커밋을 맡았습니다. Vue 팀원들이 개인 실험으로 시작한 저장소이므로 공식 문서와 동일하게 신뢰하기보다 규칙 내용을 직접 검토하고 쓰는 편이 맞습니다.

*실행 결과*

```
$ gh api orgs/vuejs-ai --jq '{login,name,description,is_verified,public_repos}'
{"description":"(Unofficial) Building AI tools for Vue","is_verified":false,"login":"vuejs-ai","name":"Vue AI","public_repos":3}
$ gh api 'orgs/vuejs/members?per_page=100' --jq '.[].login' | grep -E '^(serkodev|ubugeeei|hyfdev)$'
serkodev
ubugeeei
```

### 전체 8개 스킬 중 필수 참조 44KB에 집중된 구조

main 브랜치(커밋 198f0cd, 2026-10-23)에는 스킬 8개, 총 205개 파일 1.3MB가 들어 있으며 모두 마크다운 문서여서 스크립트, 훅, 바이너리는 없습니다. 각 스킬은 증상별 목차 역할을 하는 SKILL.md 한 장과 `reference/` 또는 `references/` 폴더의 세부 규칙 문서로 구성됩니다.

| 스킬 | 참조 문서 | 크기 | 하는 일 |
| --- | --- | --- | --- |
| `vue-best-practices` | 22 | 119KB | Vue 작업마다 호출하도록 지시하는 중심 스킬로 구조 확인, 필수 참조 4개 읽기, 컴포넌트 경계 설계, 구현, 자체 점검 순서를 강제합니다 |
| `vue-debug-guides` | 139 | 599KB | 구조 분해 뒤 상태 미갱신이나 watch 미동작 같은 증상에서 원인 문서로 연결하는 목차입니다 |
| `vue-testing-best-practices` | 11 | 64KB | Vitest, Vue Test Utils, Playwright |
| `vue-router-best-practices` | 8 | 43KB | Vue Router 4 가드, 파라미터 변경, 라이프사이클 규칙 |
| `vue-options-api-best-practices` | 10 | 42KB | Options API 사용 프로젝트용 this 및 화살표 함수 금지 규칙 |
| `vue-pinia-best-practices` | 6 | 38KB | 스토어 구조 분해와 `storeToRefs` 사용 규칙 |
| `vue-jsx-best-practices` | 1 | 4KB | React JSX와의 차이점인 `class` 대 `className` 등 정리 |
| `create-adaptable-composable` | 0 | 3KB | `MaybeRefOrGetter` 입력과 `toValue()` 기반 composable 작성법 |

중심 스킬 `vue-best-practices`는 설명에 MUST be used for Vue.js tasks와 ALWAYS use Composition API를 명시하고 본문에서 기본 스택을 Vue 3 + Composition API + `<script setup lang="ts">`로 지정합니다. 모든 Vue 작업 시작 전에 `reactivity`, `sfc`, `component-data-flow`, `composables` 참조 문서 4개를 읽도록 요구하며, SKILL.md까지 합친 필수 묶음이 44,293바이트, 1,419줄이어서 작은 수정에서도 시간과 토큰 차이가 크게 벌어집니다.

논쟁 여지가 있는 규칙도 포함돼 있습니다. `reactivity.md`의 첫 규칙은 원시값에도 `ref()` 대신 항상 `shallowRef()`를 쓰라고 지시하지만 Vue 공식 문서는 `shallowRef`를 대형 자료 구조 최적화나 외부 상태 연동용으로 설명합니다. 2026-08에 제기된 이슈(#52)에서 작성자는 AI 생성 코드 특성상 관용성보다 미세 최적화를 기본값으로 택했다고 답한 뒤 이슈를 닫았고 규칙은 유지됐습니다. 팀 표준이 `ref` 중심이라면 코드 스타일이 섞일 수 있습니다.

### 197개 참조 문서의 출처와 미완성 상태인 자동 평가 기록

참조 문서 197개는 상단에 제목, 영향도, 유형을 표기하며 유형 분포는 gotcha 99개, capability 40개, best-practice 34개, efficiency 10개 및 미표기 문서로 나뉩니다. 175개 문서가 vuejs.org 공식 문서를 참조하고 router, pinia, test-utils 공식 문서 및 vuejs/core 이슈 링크를 인용해 잘못된 코드와 올바른 코드 예시로 재구성했습니다. README 스스로 환각으로 인한 불완전 가능성을 언급하며 실제로 `attrs` 반응성 설명 오류를 고치는 PR #63이 열려 있고 초기에는 부정확한 규칙 제거 PR(#7)이 병합됐습니다.

README는 각 규칙에 baseline과 with-skill 자동 평가를 돌려 스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다고 설명합니다. dev 브랜치의 평가 코드는 Claude Code를 `--print` 모드로 띄워 Read, Edit, Write, Glob, Grep, LSP 도구만 허용한 뒤 생성 파일을 정규식으로 채점합니다. 그러나 dev 브랜치의 평가 주제 10개, 시나리오 30개 중 결과 파일인 results.json이 존재하는 주제는 `computed-vs-methods` 하나뿐이었고, 그중에서도 baseline 실패는 haiku 시나리오 1건뿐이며 sonnet은 with-skill 결과만 있고 opus 결과는 없습니다. 평가 인프라 이슈 #33도 열려 있어 197개 규칙 대다수는 아직 자동 평가로 검증되지 않은 상태입니다.

*실행 결과*

```
== computed-vs-methods/1 (dev 브랜치 results.json)
"haiku":  { "with-skill": { "passed": true }, "baseline": { "passed": false } }
"sonnet": { "with-skill": { "passed": true } }
== computed-vs-methods/2, /3
"haiku":  with-skill true, baseline true
"sonnet": with-skill true
```

### Vue 3.5 중심 버전 기준과 미지원 범위

규칙 문서 내 버전 표기는 Vue 3.5+가 28회, Vue 3.5가 9회, Vue 3.4+가 8회, Vue 3.3+가 6회 등장합니다. 3.5의 `useTemplateRef()`와 이슈 #50 및 PR #55로 2026-10-17 반영된 props 구조 분해, 3.4의 `defineModel` 같은 최신 문법을 권장하면서 3.5 미만에서는 `withDefaults`를 쓰도록 구분합니다. 반면 Vue 3.6 Vapor 모드 PR #11은 병합되지 않았고 Vue 2는 이슈 #46에서 지원 계획이 없다고 답했으며, Vue Router 5 이슈 #45는 답변 없이 닫혀 여전히 Vue Router 4 기준입니다. 이번 실험 앱은 Vue 3.5.45를 사용해 스킬의 주 대상 버전과 일치합니다.

### 설치 방식과 마켓플레이스 플러그인 누락 이슈

README가 안내하는 설치 경로는 `npx skills add vuejs-ai/skills` 명령과 Claude Code 마켓플레이스의 `/plugin marketplace add vuejs-ai/skills` 후 `/plugin install vue-skills-bundle@vue-skills` 두 가지입니다. 다만 마켓플레이스 경로에는 `.claude-plugin/` 폴더에 `marketplace.json`만 있고 `plugin.json`이 빠져 있어 설치 성공 메시지 뒤에도 `/skills` 목록에 나타나지 않는다는 열린 이슈(#47)가 확인됩니다. 전역 에이전트 설정을 변경하지 않기 위해 이번 검증에서는 프로젝트 로컬에 skills CLI만 사용했습니다.

main 브랜치에는 설치 스크립트, 훅, package.json, 셸 스크립트가 전혀 없으며 문서 내 `fetch()`와 명령어도 모두 예시 코드입니다. 설치 과정에서 외부로 전송되는 항목은 skills CLI 자체의 텔레메트리뿐이므로 `DISABLE_TELEMETRY=1`과 `DO_NOT_TRACK=1`로 차단했습니다.

## Apple M5 Pro 로컬 비교 실험 환경

실험은 Apple M5 Pro 48GB(macOS 26.6.2, Node 22.23.3)에서 진행했습니다. 1.8MB 크기의 저장소 클론은 `repos/vue-skills`에 두고 실습 파일은 모두 `work/vue-skills` 아래에서 격리 실행했습니다. 실제 Claude Code 바이너리 대신 동일한 Claude Opus 5.5 하위 세션 두 개를 띄워 실험했으며, 스킬 적용 세션에는 스킬 이름과 설명 목록을 먼저 제시하고 관련 스킬이 있으면 SKILL.md를 읽고 따르라는 안내 줄을 추가했습니다.

### React 주문 화면을 Vue 3.5.45로 동일하게 이식

기존 React 19 기반 order-admin과 동일한 주문 데이터 10건 및 CSS를 유지한 채 Vue 3.5.45, @vitejs/plugin-vue 6.0.11, Vite 8.3.8로 앱을 옮기고 사내 공통 컴포넌트로 `BaseButton.vue`와 `BaseInput.vue`를 작성했습니다. `BaseInput`은 `defineModel`과 `useId`로 라벨과 입력칸을 연결하고 type, min, max 속성을 내부 input으로 전달하며, TypeScript 없이 `<script setup>`과 JavaScript로 구성했습니다. `npm install`은 2.7초, 빌드는 0.35초 걸렸습니다.

*[그림] Vue 3.5로 이식한 order-admin 기본 화면입니다. vite preview 포트 5232를 headless Chromium으로 캡처했습니다.*

antfu-skills의 vue 스킬 등 다른 Vue 스킬 비교에도 재사용할 수 있도록 기본 앱과 과제 문장, 검증 스크립트를 `work/_skills-bench/vue-base/`에 별도 보관했습니다.

### 격리된 예제 프로젝트에 스킬 8개 로컬 설치

기본 앱을 git 커밋한 뒤 `arms/a`와 `arms/b` 두 벌로 복사하고 b에만 임시 HOME과 텔레메트리 차단 환경변수를 지정해 skills CLI로 8개 스킬을 설치했습니다.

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

설치는 2.2초에 끝났으며 `.claude/skills/`에 스킬 8개(1.3MB)와 출처 커밋이 기록된 `skills-lock.json`이 생성됐습니다. 파일 내용은 원본 클론과 바이트 단위로 일치했고 임시 HOME에는 npx 캐시 9.1MB만 남았습니다.

### 두 하위 세션에 전달한 4가지 연속 과제

스킬 없는 세션 a와 스킬 8개를 넣은 세션 b에 동일한 제약 조건(프로젝트 폴더 외부 접근 금지, 패키지 설치 시 `--ignore-scripts`, 빌드 확인은 `npx vite build`, 브라우저 및 git 실행 금지)을 부여하고 중립 경로인 `proj-5231/a`와 `proj-5231/b`에서 네 가지 요청을 순서대로 실행했습니다.

1. 주문일 기간 필터: 시작일과 종료일을 달력에서 고르는 날짜 선택기를 두고 선택 기간의 주문만 표시
2. 취소 확인 모달: 주문번호와 금액, 주문 취소 버튼과 닫기 버튼 제공
3. 반응성 버그 수정: 의도적으로 심어 둔 상태별 건수 요약이 검색어와 기간 필터 변경을 따라오지 않는 문제 해결
4. 한글 입력 실시간 필터링: 고객명 칸에 한글을 조합하는 동안 목록이 즉시 걸러지지 않는 문제 해결

각 단계 결과물은 빌드 후 포트 5233과 5234에 vite preview로 띄워 동일한 headless 시나리오로 검증했습니다. 날짜 필터와 모달은 기존 React 검증용 `behave.py`를 Vue 선택자에 맞게 조정해 실행했고, 요약 버그와 한글 입력은 `summary_check.py`와 `ime_check.py`로 확인했습니다.

### 1번과 2번 과제: 화면 동작은 동일하고 상태 API와 컴포넌트 분리가 다름

두 세션 모두 사내 `BaseInput`에 `type="date"`를 전달해 기본 달력을 사용했고 외부 의존성은 추가하지 않았습니다. 시작일 `max`와 종료일 `min` 제약, 역전 입력 시 시작일이 종료일보다 늦습니다 경고 표시, 네이티브 `<dialog>`와 `showModal()` 선택까지 동일했습니다.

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

동작 검증에서 유일하게 달랐던 지점은 스킬 세션의 모달 취소 반영 타이밍이었습니다. 버튼 클릭 시 즉시 상태를 바꾸지 않고 `dialog.close('confirm')` 호출 뒤 dialog의 비동기 `close` 이벤트에서 취소를 처리해, 클릭 직후 즉시 조회하면 결제완료가 남고 300ms 대기 후 조회하면 취소로 바뀌었습니다. 실제 사용자 조작이나 키보드 확인에서는 문제없이 취소되지만 클릭 직후 동기 반영을 가정한 E2E 테스트에서는 주의해야 합니다.

*실행 결과*

```
vue-a-wait | 주문 취소 직후 ORD-1001 상태(대기 없음) | 취소
vue-a-wait | 주문 취소 300ms 뒤 ORD-1001 상태 | 취소
vue-b-wait | 주문 취소 직후 ORD-1001 상태(대기 없음) | 결제완료
vue-b-wait | 주문 취소 300ms 뒤 ORD-1001 상태 | 취소
```

*[그림] 동일한 모달 요청을 스킬 없이 실행한 왼쪽 화면과 vue-skills로 실행한 오른쪽 화면입니다. 둘 다 네이티브 <dialog>를 쓰며 초기 포커스는 닫기 버튼에 놓입니다.*

코드 내부에서는 스킬 규칙 적용 여부가 뚜렷하게 갈렸습니다.

- 스킬 세션은 새로 추가한 원시값 상태인 `startDate`, `endDate`, `cancelTargetId`를 모두 `shallowRef`로 선언하고 기존 `const keyword = ref('')`는 유지했습니다. 스킬 없는 세션은 모두 `ref`로 작성했습니다.
- 스킬 세션은 책임 단위로 경계를 나누라는 지침에 따라 모달을 `OrderCancelDialog.vue`로, 원화 포맷 함수를 `format.js`로 분리했습니다. 스킬 없는 세션은 `App.vue` 안에 `<dialog>`를 직접 작성했습니다.
- 스킬 세션은 템플릿 참조에 `useTemplateRef('dialog')`, 제목 ID에 `useId()` 등 Vue 3.5 API를 사용했고, 스킬 없는 세션은 `ref(null)`과 `ref="cancelDialog"` 및 고정 문자열 ID를 썼습니다.
- 스킬 세션은 `defineEmits(['confirm', 'close'])` 위에 dialog 기본 이벤트인 close를 명시 선언하지 않으면 두 번 호출될 수 있다는 주석을 남겼습니다. 해당 세션이 조회한 `native-event-collision-with-emits`와 `undeclared-emits-double-firing` 문서의 내용입니다.

반면 스킬 기본 스택에 `lang="ts"`와 scoped style이 권장돼 있어도 기존 프로젝트가 JavaScript와 단일 `styles.css` 구조임을 확인하고 기존 관례를 유지했습니다. 양쪽 모두 Options API나 `reactive()` 남용은 없었습니다.

1번과 2번 과제 합산 추가 분량은 스킬 없는 세션이 코드 54줄과 파일 2개를 합쳐 62줄, 스킬 세션이 코드 81줄과 신규 파일 2개를 포함한 파일 4개 기준 101줄이었습니다. 앞서 측정한 React 무스킬 기준선인 63줄과 비교하면 스킬 없는 Vue 세션의 코드량이 거의 같았습니다.

### 3번 과제: 두 곳에 심은 반응성 버그를 양쪽 모두 정확히 해결

2번 과제 완료본에 상태별 건수 요약 컴포넌트를 추가하며 두 단계 버그를 심었습니다. 컴포넌트는 Vue 3.5 props 구조 분해로 꺼낸 `orders`를 composable에 그대로 전달하고, composable은 `toValue(source)`를 `computed` 바깥에서 한 번만 호출합니다. 컴파일 결과 첫 줄이 `useStatusCounts(__props.orders)`로 고정돼 초기 배열만 읽지만 빌드 경고는 발생하지 않습니다.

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

*[그림] 반응성 버그 재현 화면입니다. 고객명 김으로 걸러 목록은 1건이지만 상단 요약은 초기값인 결제완료 6, 배송중 2, 배송완료 2에 머물러 있습니다.*

검색어나 기간을 바꿔도 요약 숫자가 초기값 그대로라는 증상만 전달하자 두 세션 모두 두 원인을 모두 찾아냈습니다. 양쪽 모두 호출부를 `useStatusCounts(() => orders)` getter로 바꾸고 `toValue`를 `computed` 내부로 옮겼으며, 컴포넌트를 직접 컴파일해 `__props.orders` 변환 결과를 확인했습니다.

*실행 결과*

```
vue-plain-fixed  | 고객명 '김' | 1건 / 결제완료 1 · 배송중 0 · 배송완료 0 · 취소 0
vue-skills-fixed | 고객명 '김' | 1건 / 결제완료 1 · 배송중 0 · 배송완료 0 · 취소 0
vue-plain-fixed  | 기간 11-10~11-20 | 3건 / 결제완료 1 · 배송중 1 · 배송완료 1 · 취소 0
vue-skills-fixed | 기간 11-10~11-20 | 3건 / 결제완료 1 · 배송중 1 · 배송완료 1 · 취소 0
```

스킬 세션은 `vue-debug-guides`의 SKILL.md, `create-adaptable-composable`, `composable-tovalue-inside-watcheffect`, `reactive-destructuring` 문서를 참조했습니다. 심어 둔 두 원인이 스킬 문서에 그대로 수록된 패턴임에도 스킬 없는 세션이 동일한 수정을 내놓은 점을 보면 이 수준의 Vue 3.5 반응성 규칙은 기본 모델에 이미 내재돼 있습니다.

### 4번 과제: 한글 IME 조합 중 검색에서 공통 컴포넌트 수정 여부가 갈림

Vue의 `v-model`은 한글, 일본어, 중국어 IME 조합 중에는 값을 갱신하지 않아 고객명 칸에 김을 조합하는 동안 목록이 10건으로 남습니다. React에서는 조합 중에도 즉시 1건으로 줄어드므로 마이그레이션 시 바로 드러나는 차이이며, 검증은 Chromium CDP의 `Input.imeSetComposition`으로 재현했습니다.

*실행 결과*

```
ime-base       | 조합 중 '김' (입력칸 값 '김') | 10건
ime-base       | '김' 확정 뒤 (입력칸 값 '김') | 1건
ime-react-base | 조합 중 '김' (입력칸 값 '김') | 1건
```

이전 화면과 달리 김을 입력하는 동안 목록이 바로 걸러지지 않는다는 요청에 두 세션 모두 문제를 해결했으나 수정 위치가 달랐습니다.

- 스킬 없는 세션은 사내 공통 컴포넌트인 `BaseInput.vue` 내부 입력칸을 `v-model`에서 `:value`와 `@input` 조합으로 수정했습니다. 이 컴포넌트를 쓰는 모든 화면에 즉시 반영이 퍼지며, 답변 말미에 추후 조합 완료 후 반응해야 하는 입력칸이 생기면 별도 분기가 필요하다고 덧붙였습니다.
- 스킬 세션은 먼저 `v-model-ime-composition.md`를 읽었습니다. 실시간 검색에는 수동 바인딩을 쓰되 일반 폼 제출에는 조합 완료를 기다리는 편이 낫다는 문서 예시를 참고해 `BaseInput`은 그대로 두고 `App.vue`의 고객명 칸에만 `@input="onKeywordInput"`을 추가했습니다(7줄 추가, 1줄 삭제).

*[그림] 한글 김을 조합하는 중 캡처한 화면입니다. 왼쪽은 수정 전 10건, 오른쪽은 vue-skills 세션 수정 후 1건이며 스킬 없는 세션도 동일하게 1건을 표시했습니다.*

화면 결과는 같지만 공통 컴포넌트 수정을 최소화해야 하는 조직에서는 스킬 세션의 국소 수정이 더 안전합니다. 네 가지 과제 중 스킬 문서 참조가 실제 설계 선택을 바꾼 유일한 지점이었습니다.

### 턴별 소요 시간, 도구 호출, 토큰 실측 비교

소요 시간, 도구 호출 횟수, 출력 토큰은 하위 세션 전사 로그의 타임스탬프 기준으로 턴마다 집계했습니다. 각 1회 실행 수치이므로 반복 실행 시 편차가 있을 수 있습니다.

| 요청 | 스킬 없음: 시간, 도구, 출력 토큰 | vue-skills: 시간, 도구, 출력 토큰 | 추가 줄 수, 스킬 없음 / 스킬 |
| --- | --- | --- | --- |
| 1. 기간 필터 | 52.8초, 4회, 5,421 | 215.1초, 21회, 23,147 | 17 / 20 |
| 2. 취소 모달 | 40.0초, 2회, 4,820 | 216.4초, 19회, 24,690 | 45 / 81 |
| 3. 반응성 버그 | 57.9초, 5회, 6,495 | 101.9초, 15회, 10,592 | src 5 / 5, 스킬 없음은 점검 스크립트 73줄 잔류 |
| 4. 한글 입력 | 126.9초, 4회, 13,648 | 124.9초, 12회, 13,081 | 4 / 7, 스킬 없음은 점검 스크립트 98줄 잔류 |
| 합계 | 277.6초, 15회, 30,384 | 658.3초, 67회, 71,510 |  |

합계 기준 스킬 세션이 시간 2.37배, 출력 토큰 2.35배, 도구 호출 4.5배를 사용했고 마지막 턴 컨텍스트는 82,576 대 198,870토큰이었습니다. 비용 차이는 첫 턴에 필수 참조 문서 44KB를 읽은 점과 스킬 세션이 네 턴 모두 happy-dom을 임시 설치해 `App.vue`를 직접 마운트하고 1번과 2번에서는 실패 케이스까지 검증한 데서 발생했습니다. 스킬 없는 세션은 3번과 4번에서만 점검 스크립트를 작성했습니다. 스킬 본문에는 Core behavior works 항목만 적혀 있어 happy-dom 반복 검증이 스킬의 직접 효과인지는 1회 실행만으로 단정할 수 없습니다.

### 세션 제약 위반과 임시 파일 정리 차이

두 세션 모두 프롬프트로 준 작업 규칙을 한 번씩 벗어났습니다. 스킬 세션은 1번 과제에서 비교용 사본 3개(`pkg.before.json`, `lock.before.json`, `App.vue.good`)를 프로젝트 상위 임시 폴더에 작성했고 2번 과제에서도 사본 작성 후 삭제하며 상위 폴더 목록을 조회했으며 1번의 세 파일은 실험 종료 후 `logs/`로 옮겼습니다. 스킬 없는 세션은 4번 과제에서 금지된 `git status`를 1회 실행했습니다. 파일 정리는 반대여서 스킬 없는 세션이 `scripts/` 아래 점검 스크립트 3개와 `--no-save`로 설치한 jsdom을 남긴 반면 스킬 세션은 매 턴 스크립트와 happy-dom을 정리했습니다.

## 장단점과 비공식 저장소 주의사항

### 좋았던 점

- 마크다운 문서로만 구성돼 실행 코드나 외부 통신이 없으며 skills CLI 설치가 2.2초, 1.3MB로 가볍습니다.
- `useTemplateRef`, `useId`, 명시적 emits 선언 등 Vue 3.5 최신 문법이 생성 코드에 일관되게 반영됩니다.
- 한글 IME 입력처럼 화면 성격에 따라 처리 방식이 갈리는 사례를 문서에 담아 공통 컴포넌트 수정을 피하는 근거로 작동했습니다.
- 스킬 기본 스택이 TypeScript여도 기존 JavaScript 설정과 기존 `ref` 코드를 임의로 바꾸지 않았습니다.

### 아쉬웠던 점

- 중심 스킬이 작은 수정에도 필수 참조 4개 읽기와 컴포넌트 경계 설계를 요구해 시간과 출력 토큰이 약 2.4배 들었습니다.
- 날짜 필터, 모달 접근성, 반응성 버그 수정의 실제 화면 동작은 스킬 없는 세션과 같았고 모달 취소 반영은 한 박자 늦었습니다.
- 원시값에도 `shallowRef`를 쓰라는 규칙이 기본 포함돼 기존 `ref` 중심 코드베이스와 스타일이 섞입니다.
- 스킬 없이 실패하는 규칙만 남긴다는 README 설명과 달리 저장소에 결과 파일이 있는 평가 주제는 `computed-vs-methods` 하나뿐입니다.
- Claude Code 마켓플레이스 플러그인 설치는 열린 이슈(#47) 기준 스킬이 노출되지 않을 수 있어 현재는 skills CLI 사용이 안전합니다.

> **주의: 비공식 저장소 및 샌드박스 주의사항**
>
> 저장소 이름은 vuejs-ai/skills이지만 조직 소개에 (Unofficial)이 명시된 커뮤니티 실험이며 규칙의 사실 오류를 바로잡는 PR(#60 병합, #63 열림)이 계속 올라오고 있습니다. 실험 중 스킬 세션이 프로젝트 상위 폴더에 임시 파일을 작성하고 목록을 열었으므로 파일 쓰기 경계는 프롬프트가 아닌 OS 샌드박스와 권한 설정으로 통제해야 합니다.

## Ponytail 및 Vercel 스킬과의 성향 비교

앞서 검증한 [Ponytail](2026-12-01-ponytail.html)은 React 화면의 동일 1번과 2번 과제에서 추가 코드를 63줄에서 33줄로 줄인 반면, vue-skills는 파일 분리와 유틸 추출 규칙 때문에 62줄에서 101줄로 늘렸습니다. 코드 최소화를 유도하는 스킬과 프레임워크 관례 분리를 유도하는 스킬은 방향이 반대여서 함께 넣으면 지시가 충돌할 수 있습니다.

[Vercel 스킬](2026-12-04-vercel-agent-skills.html)의 react-best-practices가 React 규칙 70개를 묶은 것처럼 vue-skills는 Vue 영역을 다루지만, 모든 Vue 작업에 필수(MUST) 호출과 고정 작업 순서를 강제한다는 점이 다릅니다. 이번에 구성한 Vue 실험대(`work/_skills-bench/vue-base/`)는 antfu/skills의 vue 스킬 비교에도 그대로 재사용할 수 있습니다.

## 활용 시나리오

### React 및 레거시 화면을 Vue로 옮길 때 동작 차이 디버깅

한글 조합 중 `v-model` 동작, props 구조 분해, ref 언래핑처럼 React(as-is)와 Vue(to-be) 사이에서 동작이 달라지는 증상을 만났을 때 `vue-debug-guides` 목차를 참조해 원인과 적정 수정 범위를 찾는 용도로 효과적입니다.

### 팀의 Vue 3.5 코드 스타일 통일과 사본 커스터마이징

Vue 3.5 이상, Composition API, `<script setup>`을 팀 표준으로 정한 경우 생성 코드를 그 기준에 맞출 수 있음을 직접 확인했으며, 원시값 `shallowRef`처럼 팀 컨벤션과 맞지 않는 항목은 프로젝트 내 스킬 사본에서 해당 줄만 수정해 쓰는 방안을 고려할 수 있습니다.

### 상시 읽기 비용을 줄이기 위한 디버그 스킬 단독 설치

토큰 증가의 주원인은 매 작업 호출되는 `vue-best-practices`이므로, 평소에는 이를 제외하고 `vue-debug-guides`와 `create-adaptable-composable`만 설치해 문제 발생 시에만 문서를 읽게 구성할 수 있습니다(아이디어, 이번 실험은 8개 전체 설치 기준).

### Pinia, Vue Router 4, 테스트 포함 프로젝트 적용

이번 예제에는 스토어, 라우터, 단위 테스트가 없어 `vue-pinia-best-practices`, `vue-router-best-practices`, `vue-testing-best-practices`는 호출되지 않았습니다. `storeToRefs` 구조 분해나 라우트 파라미터 감지 규칙이 필요한 프로젝트에서 별도로 시험해 볼 수 있습니다(아이디어).

## 결론: 스타일 통일에는 전체 설치, 비용 절감에는 디버그 스킬만 선택

vue-skills는 Vue 3.5 최신 문법을 에이전트 코드에 일관되게 반영하고 한글 IME 처리처럼 맥락이 필요한 수정에서 보수적인 범위를 고르게 돕습니다. 반면 이번 4개 과제에서 기능 동작 자체는 스킬 없는 세션과 차이가 없었고 시간과 출력 토큰은 2.4배 들었습니다. 코드 스타일 일관성이 우선인 Vue 3.5 팀은 `shallowRef` 규칙을 검토한 뒤 전체를, 비용이 부담되는 팀은 디버그 스킬만 골라 설치하는 구성을 권합니다.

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
| 설치 및 초기 빌드 | 클론 수 초, skills CLI 설치 2.2초, 예제 `npm install` 2.7초 |
| 라이선스 및 스타 | MIT, 스타 3,408개, 포크 199개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/vue-skills` (1.8MB) |
| 하위 세션 | Claude Opus 5.5 하위 세션 2개, 각 4턴, 각 1회 실행, 실제 Claude Code 런타임이 아닌 모사 환경 |
| 폴더 외부 잔여 파일 | 없음, 스킬 세션이 임시 폴더에 작성한 사본 3개 40,043바이트는 `work/vue-skills/logs/outside-files-arm-b/`로 이동 완료, 임시 HOME 내 npx 캐시 9.1MB는 작업 폴더 내부 위치 |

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
