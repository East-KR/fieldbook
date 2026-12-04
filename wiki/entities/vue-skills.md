---
name: vue-skills
description: vuejs-ai/skills. Vue 공식 조직의 공개 멤버 두 명이 만든 비공식 Vue 3 에이전트 스킬 8개(vue-best-practices, vue-debug-guides, vue-testing·router·pinia·options-api·jsx-best-practices, create-adaptable-composable), 참조 문서 197개. 누가 만드는지, 규칙 출처와 평가 근거, Vue 3.5 대응, shallowRef 기본 규칙, 그리고 Vue 3로 옮긴 주문 화면에 같은 요청 네 개(기간 필터·취소 모달·심은 반응성 버그·한글 IME 검색)를 스킬 없이/스킬로 시킨 비교를 볼 때 읽는다.
aliases: ["vuejs-ai/skills", "vuejs-ai skills", "Vue skills", "Vue 스킬", "Vue AI", "vue-skills-bundle", "vue-best-practices", "vue-debug-guides", "vue-testing-best-practices", "vue-router-best-practices", "vue-pinia-best-practices", "vue-options-api-best-practices", "vue-jsx-best-practices", "create-adaptable-composable", "serkodev/vue-skills", "v-model-ime-composition"]
metadata:
  type: agent-skill
  repo: vuejs-ai/skills
  homepage: none
  license: MIT
  tags: [AI×FE, 에이전트 스킬, Vue, 레거시 현대화, 토큰 비용]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-vue-skills]
  goals: [framework-skills, legacy-modernization]
  use_when: "Vue 3.5+·Composition API·<script setup>을 표준으로 정한 팀이 에이전트 코드의 Vue 스타일(useTemplateRef, useId, 선언된 emits, 책임 단위 컴포넌트 분리)을 맞추고 싶을 때. React·레거시 화면을 Vue로 옮기며 한글 IME와 v-model 같은 Vue 특유의 동작 차이를 짚게 할 때(IME 요청에서 스킬 문서를 읽고 공통 컴포넌트를 건드리지 않는 좁은 수정을 골랐다)."
  avoid_when: "작은 수정이 잦아 시간·토큰이 중요할 때(같은 4개 요청에서 시간 2.37배, 출력 토큰 2.35배). 화면 동작 품질 향상을 기대할 때(기간 필터·모달·심은 반응성 버그에서 스킬 없는 세션과 결과가 같았다). 팀이 ref를 표준으로 쓰는데 원시값 shallowRef 기본 규칙을 원하지 않을 때. (문서 기준) Vue 2, Vue Router 5, Vapor 모드 규칙이 필요할 때."
  install_risk: low
  cost: "skills CLI 8개 설치 2.2초·1.3MB(npx 캐시 9.1MB). vue-best-practices 필수 읽기 44,293바이트. 같은 4개 요청 합계 스킬 658.3초·도구 67회·출력 71,510토큰 대 스킬 없음 277.6초·15회·30,384토큰(각 1회)."
  evidence: one-run
---

## Current picture

- vuejs-ai/skills는 Vue 3 개발용 에이전트 스킬 8개 레포다. main `198f0cd`(2026-10-23), MIT, 별 3,408, 포크 199. 파일 205개 1.3MB가 전부 마크다운이고 스크립트·훅·package.json·텔레메트리가 없다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 공식 레포가 아니다. 조직 `vuejs-ai`(이름 "Vue AI")의 소개는 "(Unofficial) Building AI tools for Vue"이고 인증되지 않았다. README는 "Early Experiment / Community Project"이며 쓸모가 있으면 Vue 조직으로 옮기자고 제안할 계획이라고 적는다. 공개 멤버 serkodev, ubugeeei는 둘 다 인증된 `vuejs` 조직의 공개 멤버 목록(73명)에 있다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 중심 스킬 `vue-best-practices`(19.1.0)는 설명이 "MUST be used for Vue.js tasks"이고, 어떤 Vue 작업이든 필수 참조 4개(`reactivity`, `sfc`, `component-data-flow`, `composables`)를 먼저 읽게 한다. SKILL.md 포함 44,293바이트, 1,419줄. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- Vue 3.5.45 주문 화면(order-admin을 옮긴 것)에 같은 요청 네 개를 스킬 없음(a)/스킬 8개(b) 하위 세션에 1회씩 줬다(같은 모델 하위 세션 흉내). 기간 필터·모달의 headless 결과는 같았고, 심은 두 겹 반응성 버그도 둘 다 모두 찾아 같은 방법으로 고쳤다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 갈린 곳은 한글 IME 검색 요청이다: 스킬 없는 쪽은 공통 `BaseInput.vue`의 `v-model`을 `:value` + `@input`으로 바꿨고, 스킬 쪽은 `v-model-ime-composition.md`를 읽고 `App.vue`의 고객명 칸에만 `@input`을 붙였다. 둘 다 조합 중 '김'에 1건으로 걸렀다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 비용: 4개 요청 합계 스킬 658.3초·도구 67회·출력 71,510토큰, 스킬 없음 277.6초·15회·30,384토큰(시간 2.37배, 출력 토큰 2.35배). 코드는 1·2번 합계 추가 101줄 대 62줄. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: 비공식이고, 원시값에도 `shallowRef()`를 쓰라는 규칙처럼 공식 문서보다 강한 규칙이 있다(이슈 #52에서 작성자가 "미세 최적화"라고 답함). README의 "스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다" 검증은 레포에서 결과가 한 주제뿐이다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, Rule origins and evals, Versions, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) framework-skills: Vue 3.5 코드 스타일을 에이전트에 입히는 데는 효과가 분명했다. 새 원시값 상태 3개를 모두 `shallowRef`로, 템플릿 ref는 `useTemplateRef`, id는 `useId`, 모달은 `OrderCancelDialog.vue`로 분리했고, 스킬 없는 쪽은 `ref`·`ref(null)`·고정 id·App.vue 안 `<dialog>`였다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) 동작 품질은 기준선보다 나은 점을 보지 못했다. 기간 필터(11-10~11-20 → 3건), 모달(첫 포커스 '닫기', 배경 클릭 막힘, 닫힌 뒤 포커스 복귀, 주문 취소 뒤 포커스 `<body>`), 심은 반응성 버그 두 겹이 모두 같은 결과였다. 스킬 쪽 모달은 `close` 이벤트에서 취소를 알려 클릭 직후에는 아직 '결제완료'였고 300ms 뒤 '취소'였다(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) legacy-modernization: React 화면을 Vue로 옮길 때 생기는 한글 IME 차이(React 판은 조합 중 1건, Vue `v-model`은 10건)에서 스킬 문서가 수정 범위를 좁게 잡게 했다. 공통 컴포넌트를 바꾸지 않는 팀이면 이 점이 쓸모 있다. 다만 스킬 없는 세션도 원인을 정확히 짚고 고쳤다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) 비용이 크다: 시간·출력 토큰 약 2.4배, 마지막 턴 컨텍스트 198,870 대 82,576토큰(1회). 작은 수정이 많으면 `vue-debug-guides`만 넣는 구성이 낫다고 본다(아이디어, 이 구성은 실행하지 않음). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) install_risk low: 마크다운뿐이고 실행·통신이 없다. 설치 쪽 주의는 skills CLI 공통 사항([[cautions-medium]] 94번 "full agent permissions", 102번 skills.sh 사용 기록 전송, `DISABLE_TELEMETRY=1`로 끔)뿐이다. 비공식 레포이고 규칙 일부가 공식 문서보다 강한 점은 [[cautions-low-2]] 379번, 스킬 세션이 프로젝트 밖에 쓴 사본(스킬이 시킨 일은 아님)은 354번. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) 같은 묶음 [[antfu-skills]]의 vitest 스킬 A/B도 스킬 없는 세션과 결과가 같고 토큰만 21% 더 들었다(각 1회). 프레임워크 스킬이 모델이 이미 아는 흔한 작업에서는 결과를 바꾸지 못한다는 점이 두 글에서 같았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (판정) [[ponytail]]은 같은 React 1·2번 요청에서 코드를 63줄에서 33줄로 줄였지만, vue-skills는 Vue 판에서 62줄을 101줄로 늘렸다(파일 분리·유틸 추출, 각 1회). 둘을 함께 넣으면 목표가 부딪힐 수 있다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## What it is

- README: "Agent skills for Vue 3 development". 설치는 `npx skills add vuejs-ai/skills` 또는 Claude Code 마켓플레이스(`/plugin marketplace add vuejs-ai/skills`, `/plugin install vue-skills-bundle@vue-skills`). README는 "Use vue skill, <your prompt>"처럼 접두어를 붙이면 더 확실히 불린다고 적는다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 커밋 serkodev 41, hyfdev 18(소속 @voidzero-dev, 평가 인프라와 sync 워크플로), github-actions 10. 일부 스킬은 `serkodev/vue-skills`에서 옮겨 왔다(PR #14). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 개발은 `dev` 브랜치, 배포는 `main`. GitHub Action "Sync to Main"이 `skills/`, `.github/`, `.claude-plugin/`, README, AGENTS.md, CLAUDE.md, LICENSE만 main으로 옮긴다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Skills

- `vue-best-practices`: 참조 22개, 119KB. 작업 순서 1) 구조 확인과 필수 참조 4개 읽기 2) 컴포넌트 경계 설계 3) 선택 기능은 요구가 있을 때만 4) 성능은 동작이 끝난 뒤 5) 자체 점검. 기본 스택은 "Vue 3 + Composition API + `<script setup lang="ts">`". [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- `vue-debug-guides`: 참조 139개, 599KB. 증상 → 문서 목차(Reactivity, Computed, Watchers, Components, Props & Emits, Templates, Forms & v-model, Composables, TypeScript 등). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- `vue-testing-best-practices` 11개 64KB, `vue-router-best-practices` 8개 43KB(Vue Router 4), `vue-options-api-best-practices` 10개 42KB, `vue-pinia-best-practices` 6개 38KB, `vue-jsx-best-practices` 1개 4KB, `create-adaptable-composable` SKILL.md 한 장 3KB(`MaybeRefOrGetter`, `toValue()`). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- `reactivity.md` 첫 규칙: "Always use `shallowRef()` instead of `ref()` for primitive values". [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Rule origins and evals

- 참조 문서 197개, 유형 gotcha 99·capability 40·best-practice 34·efficiency 10. 175개가 vuejs.org로 링크하고 vuejs/core 이슈 링크도 있다. README: 실제 이슈에서 뽑았지만 "may be incomplete due to hallucinations". [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 커뮤니티 수정: PR #7("remove unnecessary and inaccurate rules", 합쳐짐), PR #60(v-memo 설명, 합쳐짐), PR #63(`attrs` 반응성 설명, 열림). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 이슈 #52(2026-08): `shallowRef` 원시값 규칙이 공식 문서("typically used for performance optimizations of large data structures")와 다르다는 질문에 작성자가 "AI가 만드는 코드라 조금 덜 관용적이어도 성능 쪽을 기본으로 했다, 원시값에서는 미세 최적화"라고 답하고 닫았다. 규칙은 남아 있다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 평가: dev 브랜치에 Claude Code `--print`(도구 Read·Edit·Write·Glob·Grep·LSP)로 돌리고 정규식 테스트로 채점하는 러너가 있다. 평가 주제 10개(시나리오 30개), results.json은 `computed-vs-methods` 하나(haiku baseline 1/3 실패, sonnet은 with-skill만, opus 없음). 이슈 #33(평가 인프라) 열림. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Versions

- 표기 횟수: "Vue 3.5+" 28, "Vue 3.5" 9, "Vue 3.4+" 8, "Vue 3.3+" 6. `useTemplateRef()`, props 구조 분해(3.5), `defineModel`(3.4)을 권한다. props 구조 분해 예시는 2026-10-17 추가(이슈 #50 → PR #55). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (문서 기준) Vue 3.6 Vapor 모드 규칙 PR #11은 합쳐지지 않았고, Vue 2는 계획이 없다고 답했으며(#46), Vue Router 5 이슈(#45)는 답 없이 닫혔다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## How to run

- `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vuejs-ai/skills --agent claude-code -y < /dev/null` → 2.2초, `.claude/skills/` 8개(1.3MB)와 `skills-lock.json`(커밋 `198f0cd8f7f9c0a3d9b566ccc16de6677519ee78`). 복사본은 클론과 같았다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 실험대: `~/Desktop/Dev/OSS/work/_skills-bench/vue-base/`(Vue 3.5.45, @vitejs/plugin-vue 6.0.11, Vite 8.3.8, JS `<script setup>`, `BaseInput`은 `defineModel`+`useId`). 과제 `task1.txt`, `task2.txt`, `task3-bug.txt`(+`plant_bug.py`), `task4-ime.txt`, 확인 `behave_vue.py`, `summary_check.py`, `ime_check.py`(CDP `Input.imeSetComposition`). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Observed results

- 1번(기간 필터): 둘 다 `BaseInput`에 `type="date"`, `max`/`min`, 뒤집힌 기간 안내 문구, 새 의존성 0. 스킬 없음 52.8초·도구 4·출력 5,421토큰, 스킬 215.1초·21·23,147. 추가 17줄 대 20줄. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 2번(취소 모달): 둘 다 네이티브 `<dialog>` + `showModal()`. 스킬 없음 40.0초·2·4,820, 추가 45줄(파일 2), 스킬 216.4초·19·24,690, 추가 81줄(파일 4, 새 파일 `OrderCancelDialog.vue`, `format.js`). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 쪽 모달의 `defineEmits(['confirm', 'close'])` 주석은 읽은 디버그 문서(`native-event-collision-with-emits`, `undeclared-emits-double-firing`) 내용이다. TypeScript로 바꾸지 않았고 scoped style 대신 프로젝트 관례(`styles.css`)를 따랐다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 3번(심은 버그: 구조 분해한 prop을 composable에 그대로 넘김 + `toValue`를 computed 밖에서 호출, 컴파일 결과 `useStatusCounts(__props.orders)`): 둘 다 두 원인을 찾고 `useStatusCounts(() => orders)`와 `toValue`를 computed 안으로 옮겨 고쳤다. 스킬 없음 57.9초·5·6,495, 스킬 101.9초·15·10,592, src 변경은 둘 다 5줄 추가. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 4번(한글 IME): 고치기 전 조합 중 '김'에 10건(React 판 같은 확인은 1건). 스킬 없음 126.9초·4·13,648(`BaseInput.vue` +4/−1), 스킬 124.9초·12·13,081(`App.vue` +7/−1). 둘 다 조합 중 1건. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 쪽이 읽은 문서: 1번 SKILL.md+필수 4개, 2번 `component-teleport`와 디버그 문서 5개, 3번 `vue-debug-guides` SKILL.md·`create-adaptable-composable`·디버그 문서 2개, 4번 `v-model-ime-composition`. pinia·router·testing 스킬은 한 번도 읽지 않았다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Limits and gotchas

- 각 요청 1회 실행이고 실제 Claude Code 런타임이 아닌 하위 세션 흉내다. 스킬 쪽의 꼼꼼한 점검(네 턴 모두 happy-dom 설치, 1·2번 일부러 망가뜨리기)이 스킬 때문인지 우연인지 가르지 못했다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 쪽 모달은 dialog `close` 이벤트(한 박자 뒤)에서 취소를 알려, 클릭 직후 상태를 바로 읽는 E2E는 깨질 수 있다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- Claude Code 플러그인 설치는 이슈 #47(열림)대로 `plugin.json`이 없어 `/skills`에 안 보일 수 있다. 레포 `.claude-plugin/`에는 `marketplace.json`뿐이다(플러그인 설치는 실행하지 않음). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Security and privacy

- 스킬 파일에 스크립트·훅·외부 URL 실행·전역 설치 명령이 없다. 참조 문서 속 `fetch()`는 코드 예시다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 쪽 하위 세션이 1번에서 비교용 사본 3개(`pkg.before.json`, `lock.before.json`, `App.vue.good`, 40,043바이트)를 프로젝트 밖 임시 폴더에 썼고, 2번에서 사본 하나를 썼다 지우며 그 폴더 목록(다른 작업 파일 포함)을 열었다. 스킬 없는 쪽은 4번에서 `git status`를 한 번 실행했다. 둘 다 답에서 밝혔다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Use cases

- React·레거시 화면을 Vue로 옮기며 as-is와 다른 동작(한글 IME, props 구조 분해)의 원인을 찾게 하기(해 봄). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- Vue 3.5 팀 코드 스타일을 에이전트에 맞추기(해 봄), 팀과 맞지 않는 규칙은 사본을 고쳐 쓰기(아이디어). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- (아이디어) `vue-debug-guides`·`create-adaptable-composable`만 넣어 비용을 줄이기, Pinia·Router·테스트 프로젝트에서 나머지 스킬 확인하기. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]], [[antfu-skills]](같은 묶음, Vue·Vite 생태계 스킬; 팩이 vuejs-ai Vue 스킬을 넣는다), [[vercel-agent-skills]](React 쪽 규칙 스킬), [[ponytail]](같은 1·2번 요청, 코드를 줄이는 쪽), [[claude-code]].
