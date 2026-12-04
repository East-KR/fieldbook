---
name: 2026-12-04-tanstack-intent
description: "원문 글: TanStack Intent, npm으로 오는 스킬. TanStack Intent는 라이브러리 메인테이너가 에이전트 스킬을 만들고 검증해서 npm 패키지에 함께 실어 보내도록 돕는 CLI예요. 그 패키지를 받아 쓰는 프로젝트에서는 node_modules에 들어온 스킬을 찾아 에이전트에게 이어 주고요."
metadata:
  type: "article"
  title: "TanStack Intent, npm으로 오는 스킬"
  date: "2026-12-04"
  repo: "TanStack/intent"
  tags: ["AI×FE", "에이전트 스킬", "React", "TypeScript"]
  reading_minutes: 19
  byline: "github.com/TanStack/intent 읽는 데 19분 커밋 af1a9e9 (2026-12-03), @tanstack/intent 0.5.7"
  human_page: "../../site/2026-12-04-tanstack-intent.html"
---

# TanStack Intent, npm으로 오는 스킬

TanStack Intent는 라이브러리 메인테이너가 에이전트 스킬을 만들고 검증해서 npm 패키지에 함께 실어 보내도록 돕는 CLI예요. 그 패키지를 받아 쓰는 프로젝트에서는 node_modules에 들어온 스킬을 찾아 에이전트에게 이어 주고요.

## 요약

TanStack Intent는 라이브러리 메인테이너가 에이전트 스킬을 npm 패키지 안에 넣어 코드와 같은 버전으로 배포하게 돕는 CLI예요. 0.5.7을 직접 돌려 보니 메인테이너 쪽 검증은 믿을 만했고 소비 쪽 설정은 이번 과제에서 결과를 바꾸지 않았어요.

**판정: 조건부로 추천해요** 라이브러리를 만들어 배포하는 팀이라면 `maintainer validate`를 CI에 넣어 볼 만해요. 쓰는 쪽의 허용 목록, AGENTS.md 블록, 훅은 선택 사항으로 보면 되고 편집을 막는 장치로 기대하면 안 돼요.

### 스킬이 에이전트에게 닿기까지

1. **스킬 쓰기**: 메인테이너가 `skills/<이름>/SKILL.md`를 채워요
2. **검증**: `maintainer validate`가 예제를 라이브러리 타입으로 컴파일해요
3. **npm 배포**: 스킬이 코드와 같은 버전의 tarball에 실려요
4. **찾기**: 소비 프로젝트에서 `intent list`가 node\_modules를 읽어요
5. **불러오기**: 에이전트가 셸에서 `intent load` 출력을 읽어요

### 왜 스킬을 패키지 안에 넣을까요

에이전트에게 라이브러리 코드를 맡기면 모델이 학습한 버전과 설치된 버전이 달라 옛 API가 나오는 일이 잦아요. TanStack Table이 좋은 예예요. 2026년 8월 4일 나온 v9는 기본 진입점에서 `useReactTable`을 빼고 `useTable`과 `tableFeatures()`로 바꿨거든요.

앞서 본 스킬들은 GitHub 레포에서 `npx skills add`로 복사해 썼어요. 그런데 라이브러리 스킬은 어느 버전을 설명하는지가 중요한데 복사한 스킬은 설치된 패키지 버전과 따로 놀아요. Intent는 이 문제를 스킬을 npm 패키지에 같이 싣는 방식으로 풀어요.

**레포에서 복사한 스킬**

- GitHub 레포에서 프로젝트로 복사
- 레포 커밋에 고정
- 설치된 라이브러리 버전과 따로 움직여요

**Intent 스킬**

- npm 패키지의 `skills/` 폴더
- lockfile의 패키지 버전에 고정
- 의존성을 올리면 스킬도 같이 바뀌어요

### CLI는 하나, 쓰는 사람은 둘

`@tanstack/intent`는 CLI 하나지만 두 사람이 써요. 메인테이너는 `maintainer setup`·`add`·`validate`·`sync`로 스킬을 만들고 검증해 패키지에 넣어요. 라이브러리를 쓰는 개발자는 `intent list`와 `intent load`로 설치된 패키지에서 스킬을 찾아 에이전트에게 이어 주고요.

스킬 형식은 Agent Skills 표준을 따르지만 Claude Code의 `.claude/skills/`에 들어가는 네이티브 스킬은 아니에요. 에이전트가 셸에서 `intent load`를 실행해 출력을 읽는 방식이거든요.

실제 TanStack 패키지 18개의 tarball을 열어 보니 Table v9, Router·Start, DB, AI는 스킬을 싣고 있었고 Query·Form·Virtual은 아직이었어요. Table은 8.21.3에 스킬이 없고 9.3.1에는 3개가 들어 있어요.

*[그림] TanStack이 운영하는 Agent Skills Registry. 583개 패키지, 스킬 1,821개를 색인했다고 적혀 있어요.*

### 예제를 타입으로 검사하는 validate

작은 가짜 라이브러리 `@fieldbook-demo/order-period` 2.0.0을 꾸려 메인테이너 흐름을 따라가 봤어요. v1의 `inRange`를 없애고 `createPeriod`와 `filterByPeriod`로 바꿨다는 설정이에요. 그리고 일부러 SKILL.md에 v1 API를 쓰는 예제를 넣었어요.

`maintainer validate`는 0.43초 만에 `TS2305`로 실패했어요. SKILL.md 속 코드 블록을 라이브러리의 소스나 공개 타입과 한 컴파일러 문맥에서 검사하기 때문이에요. 실행하지는 않고요.

옛 API를 틀린 예로 보여 주고 싶으면 `expect-error=TS2305`를 붙이면 돼요. 그 예제는 반드시 그 오류를 내야 통과하니 틀린 예까지 낡지 않게 지켜져요. Intent에서 가장 쓸모 있다고 느낀 기능이 이거였어요.

*[그림] 없어진 inRange를 import한 예제 때문에 maintainer validate가 실패한 화면이에요.*

### 라이브러리가 바뀌면 신호 세 개

버전 불일치를 어떻게 잡는지 보려고 2.1.0에서 `filterByPeriod`의 세 번째 인자를 문자열에서 옵션 객체로 바꾸고 스킬은 그대로 뒀어요. 그러자 `stale`, `validate`, `check`가 각각 다른 신호를 냈어요.

`stale`은 버전 숫자만 비교하고 exit 0으로 끝나요. `check`는 스킬이 근거로 삼는 파일이 바뀌었으니 검토하라고 알리고요. 진짜 틀린 곳은 `validate`의 타입 검사가 줄 번호까지 찍어서 알려 줬어요.

결국 버전이 맞는 스킬을 보장하는 건 Intent가 아니라 메인테이너가 CI에서 이 검사를 돌리느냐예요. 이 상태로 `npm pack`하면 틀린 예제가 든 스킬이 그대로 나가거든요.

*[그림] 소스만 바꾸고 스킬을 그대로 두자 나온 stale·validate·check 신호예요.*

### 쓰는 쪽은 허용 목록, 안내 블록, 훅

소비 프로젝트에 2.0.0 tarball과 `@tanstack/react-table@9.3.1`을 설치하고 `intent list`를 돌리니 패키지 3개에서 스킬 9개가 나왔어요. 직접 설치하지 않은 `@tanstack/table-core`도 잡혔고요. 찾는 방법은 파일 읽기뿐이라 패키지 코드를 실행하지 않아요.

지금은 허용 목록이 없으면 찾은 스킬을 모두 보여 주고 알림만 내요. 허용 목록을 정하는 첫 `intent install`은 대화형 터미널이 필요해서 저는 `package.json`에 직접 적었어요. 신뢰는 의존성으로 번지지 않으니 react-table만 허용하면 스킬이 가리키는 `table-core` 스킬을 못 불러와요.

Claude 훅의 편집 게이트는 보통 세션에서 아무것도 막지 않았어요. 세션 시작 카탈로그 자체가 검사로 기록되고 Bash 편집은 대상이 아니거든요. 실제 일은 세션 맥락에 스킬 목록을 넣어 주는 카탈로그가 해요.

1. **허용 목록**: `package.json`의 `intent.skills`에 패키지나 스코프를 적어요
2. **AGENTS.md 블록**: 편집 전에 `npm exec --no -- intent list`를 돌리라는 안내예요
3. **SessionStart 훅**: 2,354자 카탈로그를 세션 맥락에 넣어요
4. **PreToolUse 게이트**: 문서도 advisory라고 부르는 장치예요

### 세 세션에 같은 과제를 줘 봤어요

TanStack Table 9.3.1로 주문 목록에 정렬을 붙이는 과제를 하위 세션 셋에 줬어요. A는 Intent 설정이 없는 프로젝트, B는 소비자 설정을 끝낸 프로젝트, C는 패키지의 `skills/` 폴더를 지운 프로젝트예요. 실제 Claude Code 런타임은 아니고 지침과 훅 출력을 프롬프트로 넣은 흉내였어요.

가장 흥미로운 건 A였어요. node\_modules를 뒤지다 패키지의 `skills` 폴더를 스스로 찾아 SKILL.md를 읽었고 B와 import 목록까지 거의 같은 코드를 냈거든요. C도 타입 정의와 소스를 직접 읽어 v9를 맞혔어요.

*[그림] B의 결과에서 금액 머리글을 세 번 누른 뒤의 화면이에요. A도 같은 순서를 냈어요.*

- 126 초: A 설정 없음, 첫 편집까지 (1회)
- 125 초: B Intent 설정, 첫 편집까지 (1회)
- 171 초: C 스킬 폴더 없음, 첫 편집까지 (1회)

그러니 이 과제에서 스킬이 바꾼 건 정답 여부가 아니라 비용이에요. 스킬을 읽은 두 세션이 45초쯤 빨랐는데 세션마다 한 번씩 돌린 결과라 참고로만 봐 주세요. 이득은 소비 쪽 설정보다 스킬이 패키지 안에 있다는 데서 나왔어요.

### skills CLI의 동기화와 견줘 보면

Vercel의 skills CLI(`skills@1.9.1`)에도 node\_modules의 스킬을 찾는 실험 명령 `experimental_sync`가 있어요. 같은 소비 프로젝트에서 `--dry-run`으로 돌리니 Intent가 9개를 찾은 자리에서 4개를 찾았어요. 직접 의존성만 읽어서 `table-core`가 빠지거든요.

대신 skills CLI는 스킬을 에이전트의 네이티브 스킬 폴더에 링크해요. 에이전트가 별도 CLI 없이 평소처럼 스킬을 부를 수 있는 거죠.

**Intent**

- 스킬 9개, 전이 의존성까지 찾아요
- `@tanstack/react-table#table-state`처럼 패키지 이름을 붙여요
- 셸에서 `intent load` 출력을 읽어요

**skills CLI `experimental_sync`**

- 스킬 4개, 직접 의존성만 읽어요
- 이름이 평평해서 겹치면 직접 의존성 쪽이 이겨요
- `.claude/skills/`에 링크해 네이티브 스킬로 불러요

### 써 보니

**된 것**

- `validate`가 없어진 export와 바뀐 인자 모양을 줄 번호와 TS 오류 코드로 알려 줬어요
- 스킬이 패키지 버전에 묶여 설치된 버전의 사용법만 에이전트 앞에 놓여요
- 소비 쪽 CLI는 패키지 코드를 실행하지 않고 파일만 읽어요
- 세 세션 모두 v9 API로 정렬 표를 냈고 headless 확인을 통과했어요

**안 된 것 · 아쉬운 것**

- 이번 과제에서 Intent 소비자 설정은 결과를 바꾸지 않았어요
- 훅의 편집 게이트는 사실상 막지 않아요
- 첫 `intent install`은 대화형 터미널이 있어야 해요
- 레포 문서가 배포판 0.5.7보다 앞서 있어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 사내 컴포넌트·유틸 패키지를 npm으로 배포하는 팀
- 학습 데이터보다 새 메이저 버전을 쓰는 FE 팀
- 어떤 의존성이 에이전트용 지시문을 싣고 왔는지 보고 싶은 팀

**이럴 땐 글쎄요**

- 에이전트의 편집을 막는 장치를 찾는 경우
- 쓰는 라이브러리가 아직 스킬을 싣지 않은 경우(Query·Form·Virtual)

### 어디에 써먹을 수 있을까

- **팀 공통 라이브러리에 스킬을 실을 때** [해 봤어요]: 공통 그리드의 올바른 사용법을 SKILL.md로 쓰고 `maintainer validate`를 CI에 넣으면 API를 바꿀 때 스킬 예제가 깨져 알려 줘요. 가짜 라이브러리로 해 봤어요.
- **새 메이저 버전으로 옮길 때** [해 봤어요]: `intent list`로 스킬을 보고 불러오게 했더니 세 세션 모두 v9 API를 썼고 스킬을 읽은 두 세션은 첫 편집이 45초쯤 빨랐어요.
- **의존성이 싣고 온 스킬을 점검할 때** [아이디어]: `npx intent list --json`을 CI에 걸면 어떤 의존성이 에이전트용 지시문을 싣고 왔는지 보여요. 허용 목록과 `intent exclude`로 거를 수 있고 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] 허용 목록 `intent.skills`가 아직 선택이라 정하지 않으면 전이 의존성이 실은 스킬까지 에이전트 안내에 올라와요.
- [중간] `npm update` 한 번에 에이전트가 읽는 지시문도 바뀌는데 0.5.7은 그 변화를 알려 주지 않아요. lockfile diff와 함께 `node_modules/<패키지>/skills` 변화를 보는 게 안전해요.
- [낮음] 편집 게이트는 Bash 편집과 heredoc 글자를 거르지 못하니 막는 장치로 쓰지 마세요.

### 바로 시작하려면

```
# 쓰는 쪽: 설치된 의존성에 어떤 스킬이 있는지
npm install -D @tanstack/intent
npx intent list
npx intent load @tanstack/react-table#getting-started

# 만드는 쪽: 라이브러리 레포에서
npx intent maintainer setup
npx intent maintainer add <skill> --domain <domain> --description "…" --source src/…
npx intent maintainer validate
```

## 세 줄 요약

- Intent는 스킬을 라이브러리 패키지의 `skills/<이름>/SKILL.md`에 넣어 코드와 같은 버전으로 배포하게 해요. 메인테이너 쪽의 `maintainer validate`는 SKILL.md 속 TypeScript 예제를 라이브러리 타입으로 컴파일해 보는데 실제로 없어진 API를 쓰는 예제를 잡아내더라고요. 소비하는 쪽에서는 `intent list`·`intent load`, 허용 목록 `package.json#intent.skills`, AGENTS.md 안내 블록, Claude Code·Codex 훅이 node\_modules의 스킬을 에이전트에게 이어 줘요.
- TanStack에서는 Table v9, Router·Start, DB, AI가 스킬을 싣고 있고 Query·Form·Virtual은 아직이에요. TanStack Table 9.3.1로 정렬 표를 만드는 과제를 세 세션에 줘 봤어요. Intent 안내를 받은 세션도, 안내 없이 node\_modules를 뒤지다 스킬 폴더를 스스로 찾은 세션도 같은 v9 코드를 비슷한 시간에 냈어요. 스킬 폴더를 지운 세션 역시 타입 정의를 읽어 v9 코드를 냈지만 첫 편집까지 171초가 걸렸거든요. 스킬을 읽은 두 세션의 125~126초보다 45초쯤 더 걸린 셈이에요.
- 라이브러리를 만들어 배포하는 팀, 그리고 학습 데이터보다 새 메이저 버전을 쓰는 FE 팀에 맞아요. 다만 지금 버전인 0.5.x에서는 허용 목록이 아직 선택이고 스킬 내용이 바뀌어도 알려 주지 않아요.

에이전트에게 라이브러리 코드를 맡기다 보면 자주 부딪히는 문제가 있어요. 모델이 학습한 버전과 프로젝트에 설치된 버전이 다르면 에이전트는 기억하는 옛 API로 코드를 쓰거든요. TanStack Table이 좋은 예예요. 2026년 8월 4일 나온 v9는 기본 진입점에서 `useReactTable`과 `getCoreRowModel()`을 빼고 `useTable`과 `tableFeatures()`로 바꿨어요. 옛 방식은 `@tanstack/react-table/legacy`의 `useLegacyTable`로만 남아 있고요. 학습 데이터와 인터넷 예제에는 v8 코드가 훨씬 많을 거예요.

Fieldbook 스킬 묶음 세 번째 회차는 프레임워크·라이브러리가 공식으로 내는 스킬이에요. 앞선 회차의 스킬들은 GitHub 레포에 있어서 `npx skills add`로 프로젝트에 복사해 썼죠. 그런데 라이브러리 스킬은 어느 버전의 라이브러리를 설명하는지가 중요해요. 레포에서 복사한 스킬은 설치된 패키지 버전과 따로 놀거든요. TanStack Intent는 이 문제를 "스킬을 npm 패키지 안에 넣어 같이 배포하자"로 풀어요. 이번 글도 스킬 모음이 아니라 이 배포 방식과 CLI를 다뤄요.

해 본 것은 네 가지예요. 먼저 작은 가짜 라이브러리에 스킬을 만들고 검증해 `npm pack`까지 해 봤어요. 그 tarball을 소비 프로젝트에 설치해 에이전트가 스킬을 찾는 흐름도 따라갔고요. 실제 TanStack 패키지 18개의 tarball을 열어 스킬이 들어 있는지 봤고, 마지막으로 TanStack Table 9.3.1로 같은 과제를 세 하위 세션에 줬어요.

## Intent가 하는 일

Intent는 `@tanstack/intent`라는 CLI 하나이고 명령 이름은 `intent`인데 쓰는 사람은 둘이에요. 라이브러리 메인테이너는 스킬을 만들고 검증해 패키지에 넣어요. 라이브러리를 쓰는 개발자는 설치된 패키지에서 스킬을 찾아 에이전트에게 이어 주고요. README의 한 줄 설명은 "A CLI for library maintainers to generate, validate, and ship Agent Skills alongside their npm packages"예요. 2026년 1월 23일 만들어진 MIT 라이선스 프로젝트이고 별은 2026-12-04에 366개였어요. npm에는 0.5.7이 2026-12-04에 올라왔고요.

| 쪽 | 명령 | 하는 일 |
| --- | --- | --- |
| 메인테이너 | `maintainer setup`, `add` | 계획 기록 세 개(`domain_map.yaml`, `skill_spec.md`, `skill_tree.yaml`)와 스킬 뼈대를 만들어요. AGENTS.md에는 작성 절차 블록을, 레포에는 `.github/workflows/check-skills.yml`을 넣고요. |
| 메인테이너 | `maintainer validate`, `sync`, `review`, `check`, `stale` | SKILL.md 형식·링크·코드 예제를 검사하고, `package.json`의 `files`와 keyword를 맞추고, 소스가 바뀐 스킬을 다시 검토하게 해요. |
| 소비자 | `list`, `load` | node\_modules(와 워크스페이스, Yarn PnP)에서 `skills/`가 있는 패키지를 찾아 보여 주고, `<패키지>#<스킬>`로 SKILL.md 본문을 출력해요. |
| 소비자 | `install`, `hooks install`, `exclude` | 어떤 패키지의 스킬을 쓸지 허용 목록을 정하고, AGENTS.md에 "편집 전에 intent list를 돌려라" 블록을 넣고, Claude Code·Codex에 세션 시작 카탈로그와 편집 게이트 훅을 달아요. |

스킬 형식은 Agent Skills 표준(agentskills.io)을 따라요. 머리말의 `name`, `description`에 Intent가 쓰는 `metadata.library`·`metadata.library_version`·`metadata.type`을 더하고, 스킬이 근거로 삼는 소스 파일 목록 `sources`와 먼저 읽어야 할 스킬 `requires`도 적어요. 하나 알아 둘 게 있어요. 이 스킬은 Claude Code의 `.claude/skills/`에 들어가는 "네이티브 스킬"이 아니에요. 에이전트는 셸에서 `intent load`를 실행해 그 출력을 읽어요. 훅이 넣는 안내문에도 "These are Intent skills, not native agent skills."라고 적혀 있고요.

### TanStack 패키지는 실제로 싣고 있을까

npm 레지스트리에서 각 패키지 최신판을 `npm pack --dry-run`으로 열어 `skills/` 아래 SKILL.md가 몇 개인지 세어 봤어요.

| 패키지(최신판) | SKILL.md | 패키지(최신판) | SKILL.md |
| --- | --- | --- | --- |
| `@tanstack/react-query@5.108.4` | 0 | `@tanstack/react-table@9.3.1` | 3 (+ 참고 문서 5) |
| `@tanstack/query-core@5.108.4` | 0 | `@tanstack/table-core@9.3.1` | 5 (+ 참고 문서 26) |
| `@tanstack/react-router@1.170.46` | 3 | `@tanstack/react-db@1.0.0-rc.1.7` | 1 |
| `@tanstack/router-core@1.171.39` | 10 | `@tanstack/db@1.0.0-rc.1.7` | 7 |
| `@tanstack/react-start@1.170.0` | 3 (+ 문서·예제 12) | `@tanstack/ai@1.11.0` | 12 |
| `@tanstack/start-client-core@1.170.39` | 7 | `@tanstack/react-form`, `form-core@1.33.6` | 0 |
| `@tanstack/react-virtual@3.14.32`, `virtual-core` | 0 | `@tanstack/react-store`, `pacer`, `react-pacer` | 0 |

가장 많이 쓰는 Query가 비어 있는 게 눈에 띄더라고요. TanStack/query 레포에 스킬 29개를 담은 "Add TanStack Query Intent skills" PR(#10879)이 2026년 6월에 열렸는데 8월 17일 병합되지 않은 채 닫혔어요. Table은 버전마다 스킬이 달라요. `@tanstack/react-table@8.21.3`에는 스킬이 없고 9.0.0과 9.1.0에는 6개가 들어 있어요. 9.3.1에는 3개만 있는데 나머지는 참고 문서로 옮겨 갔고요. 스킬이 패키지 버전에 묶여 있다는 게 이런 뜻이에요.

npm에서 `tanstack-intent` keyword를 단 패키지는 621개였고 그중 `@tanstack/`이 54개였어요. Redux Toolkit, tRPC, Apollo Client, Solid, Prisma 같은 이름도 보여요. TanStack이 운영하는 레지스트리 페이지는 583개 패키지, 스킬 1,821개, 버전 15,777개를 색인했다고 적어요.

*[그림] TanStack이 운영하는 Agent Skills Registry(tanstack.com/intent/registry, 2026-12-04 headless 캡처). 이상한 점이 두 가지 있었어요. table-core 카드는 "0 skills"인데 9.3.1 tarball에는 SKILL.md가 5개 있었어요. router-core는 keyword가 없는데도 목록에 있었고요.*

## 직접 써 봤어요

환경은 macOS, Node 22.23.3, npm 10.9.9예요. 모든 명령은 `env -i`로 작업 폴더 안의 가짜 HOME·TMPDIR에 가둬 돌렸고 설치는 `--ignore-scripts`로 했어요. `@tanstack/intent@0.5.7`은 의존성이 없는 패키지 하나예요. 그래서 TypeScript 5.9.3과 함께 설치해도 2개, 0.5초였고 `node_modules/@tanstack/intent`는 1.1MB였어요.

### 1. 가짜 라이브러리에 스킬 만들기

작은 라이브러리 `@fieldbook-demo/order-period` 2.0.0을 하나 꾸렸어요. v1의 `inRange(date, from, to)`를 없애고 `createPeriod({ start, end })`와 `filterByPeriod(items, period, field)`로 바꿨다는 설정이에요. 끝날을 포함하도록 바뀐 점도 스킬이 알려 줘야 할 함정으로 넣어 뒀고요. 이걸 git 저장소로 만든 뒤 메인테이너 흐름을 차례로 돌렸어요.

```
npm install -D --ignore-scripts @tanstack/intent@0.5.7 typescript@5.9.3
npx intent maintainer setup --distribution none
npx intent maintainer add period-filter --domain dates \
  --description "Use when filtering items by a start/end date with @fieldbook-demo/order-period v2 …" \
  --source index.js --source index.d.ts --task "Filter a list of orders by an order-date period …"
```

*실행 결과*

```
✓ Copied workflow: ~/…/lib/.github/workflows/check-skills.yml
…
  Workflow: TanStack/intent@ecfcc5a541873c5b0dd95413967cf4ead8f4167c # v0.5.7
Maintainer records: skills/_artifacts (3 created).
…
Registered skills/period-filter/SKILL.md.
Updated: skills/period-filter/SKILL.md, skills/_artifacts/skill_tree.yaml, skills/_artifacts/domain_map.yaml, skills/_artifacts/skill_spec.md
```

`setup`은 묻지 않고 네 곳에 썼어요. `skills/_artifacts/`의 계획 기록 세 개, AGENTS.md의 `intent-maintainer` 블록, 그리고 CI 워크플로예요. 워크플로는 TanStack/intent의 재사용 워크플로를 커밋 SHA로 고정해 부르고 잡마다 권한을 따로 줘요. 검증 잡은 `contents: read`예요. AGENTS.md 블록은 "라이브러리 작업 전에 `npm exec --no -- intent maintainer meta generate-skill`을 실행해 절차를 따르라"는 지시예요. 85줄짜리 절차 스킬 `generate-skill`과 참고 문서는 Intent 패키지 안 `meta/`에 들어 있어요. 메인테이너의 코딩 에이전트가 이걸 읽고 스킬을 쓰는 거죠.

`add`가 내놓는 SKILL.md는 `<!-- intent:needs-authoring -->` 표시가 붙은 빈 뼈대라서 본문은 사람이나 에이전트가 써야 해요. 저는 일부러 v1 API를 쓰는 예제를 넣고 검증을 돌려 봤어요.

*[그림] SKILL.md의 ```ts 예제가 없어진 inRange를 import하자 maintainer validate가 0.43초 만에 TS2305로 실패했어요. files에 스킬 폴더가 없어 배포되지 않는다는 경고도 같이 나왔고요.*

Intent에서 가장 쓸모 있다고 느낀 기능이 이거예요. SKILL.md 속 `ts`·`tsx`·`js` 코드 블록을 라이브러리의 소스나 공개 타입과 한 컴파일러 문맥에서 검사하거든요. 실행하지는 않아요. 옛 API를 "이렇게 쓰지 마세요"로 보여 주고 싶으면 ```` ```ts expect-error=TS2305 ````처럼 표시해요. 이렇게 해 두면 그 예제는 반드시 그 오류를 내야 통과해요. 나중에 라이브러리가 그 API를 되살리면 이번엔 검증이 실패하니 스킬의 "틀린 예"도 낡지 않게 지켜지죠. 예제를 v2로 고치고 옛 API는 `expect-error`로 바꾸자 통과했어요.

*실행 결과*

```
✅ Validated 1 skill file — all passed

Warnings:
  ⚠ package.json: Missing "tanstack-intent" in keywords array
  ⚠ package.json: "skills/period-filter" is not covered by the "files" array — this skill won't be published
```

남은 경고는 `maintainer sync`가 고쳐 줬어요. `package.json`의 `files`에 `"skills/period-filter"`를, `keywords`에 `"tanstack-intent"`를 넣더라고요. 레지스트리는 이 keyword로 패키지를 찾아요. 마지막으로 `maintainer review --json`이 낸 검토 항목 두 개, 곧 스킬과 계획 기록에 결과·이유·근거를 적어 `--record`로 기록했어요. 그런 다음 `maintainer check`를 통과시키고 `npm pack`했어요.

*실행 결과*

```
npm notice 575B index.d.ts
npm notice 1.1kB index.js
npm notice 645B package.json
npm notice 1.4kB skills/period-filter/SKILL.md
…
npm notice total files: 4
```

tarball에는 SKILL.md만 들어갔어요. 계획 기록 `skills/_artifacts/`와 검토 상태 `.intent/review-state.json`은 빠졌는데 `sync`가 `files`에 스킬 폴더 단위로 넣었기 때문이에요.

### 2. 라이브러리가 바뀌면

버전 불일치를 어떻게 잡는지 보려고 2.1.0을 준비했어요. `filterByPeriod`의 세 번째 인자를 문자열에서 옵션 객체 `{ field }`로 바꾸고 커밋했죠. 스킬은 그대로 뒀어요.

*[그림] 소스만 바꾸고 스킬을 그대로 두자 신호 세 개가 나왔어요. stale은 버전 차이를, validate는 예제의 타입 오류를 알렸어요. check는 스킬이 근거로 삼는 index.js·index.d.ts가 바뀌어 검토가 남았다고 했고요.*

세 신호는 성격이 달라요. `stale`은 스킬 머리말의 `library_version` 2.0.0과 패키지 버전 2.1.0만 비교하고 exit 0으로 끝나요. 실패시키려면 `--check`를 줘야 하고요. 패치 버전만 올라가도 뜨다 보니 문서도 "버전 변화가 지침이 틀렸다는 증거는 아니다"라고 적어요. `check`는 스킬의 `sources`에 적힌 파일의 지문이 기록과 달라진 걸 git으로 보고 "검토할 것"을 만들어요. 진짜 틀린 곳은 `validate`의 타입 검사가 줄 번호까지 찍어서 알려 줬어요. 결국 버전이 맞는 스킬을 보장하는 건 Intent가 아니라 메인테이너가 CI에서 이 검사를 돌리느냐예요. 2.1.0을 이 상태로 `npm pack`하면 틀린 예제가 든 스킬이 그대로 나가거든요.

### 3. 소비 프로젝트에서 스킬 찾기

공통 예제 앱 order-admin(React 19 + Vite 8)을 복사해 2.0.0 tarball과 `@tanstack/react-table@9.3.1`, `@tanstack/intent@0.5.7`을 설치했어요. 허용 목록 없이 `intent list`를 돌리면 이렇게 나와요.

*실행 결과*

```
3 intent-enabled packages, 9 skills

PACKAGE                       SOURCE  VERSION  SKILLS
@fieldbook-demo/order-period  local   2.0.0    1
@tanstack/react-table         local   9.3.1    3
@tanstack/table-core          local   9.3.1    5
…
  @tanstack/react-table
    getting-started   [framework]   Create and render Table v9 with the react adapter. …
      Load: npm exec --no -- intent load @tanstack/react-table#getting-started
…
Notices:
  ℹ intent.skills is not set — all discovered skill sources are surfaced. A future version will require an explicit intent.skills allowlist; add one to opt in to specific sources.
```

직접 설치하지 않은 `@tanstack/table-core`도 잡혀요. react-table의 의존성이라 따라 들어온 패키지죠. 찾는 방법은 파일 읽기뿐이에요. 문서는 "발견한 패키지의 코드를 import하거나 실행하지 않는다"고 적고 예외는 Yarn PnP의 `.pnp.cjs` 하나예요.

지금은 허용 목록이 없으면 찾은 스킬을 모두 보여 주고 알림만 내요. 허용 목록을 정하는 `intent install`은 첫 실행에 터미널 대화가 필요해서 TTY 없이 돌리면 아무것도 쓰지 않고 멈춰요.

*실행 결과*

```
Permissions: failed: intent.skills is not configured. Run `intent install` in an interactive terminal to review and confirm permissions.
```

가상 터미널로 띄워 보니 "Enable all / Choose packages or scopes / Choose individual skills" 중에 고르게 돼 있었어요. 저장 전 확인 창은 기본 선택이 Cancel이었고요. Enable all을 고르면 `intent.skills: ["*"]`를 저장하겠다며 "unvetted skills may be surfaced into agent guidance" 알림을 보여 줘요. 패키지 고르기 화면은 제 키 입력 흉내로는 선택이 되지 않더라고요. 그래서 문서대로 `package.json`에 직접 적었고 일부러 `table-core`를 빼 봤어요.

```
"intent": { "skills": ["@fieldbook-demo/order-period", "@tanstack/react-table"] }
```

*실행 결과*

```
2 intent-enabled packages, 4 skills
…
Notices:
  ℹ 1 discovered package ships skills but is not listed in intent.skills: @tanstack/table-core. Add to opt in.

$ npx intent load @tanstack/table-core#core
Cannot load skill use "@tanstack/table-core#core": package "@tanstack/table-core" is not listed in intent.skills.
```

신뢰는 의존성으로 번지지 않아요. 그런데 react-table의 `getting-started` 스킬은 첫 줄에서 "Before starting, run `intent load @tanstack/table-core#core`"라고 시켜요. 어댑터 패키지만 허용하면 스킬이 가리키는 다음 스킬을 못 불러오니 실제로는 `@tanstack/*`처럼 스코프로 허용하게 될 거예요. `table-core`를 더한 뒤에는 `intent load`가 SKILL.md를 그대로 출력했어요. `--json`으로 보면 버전 9.3.1과 경로가 함께 나오고 본문의 상대 링크는 `node_modules/@tanstack/react-table/skills/…` 경로로 바뀌어 있었고요.

허용 목록이 정해지면 `intent install`은 묻지 않고 AGENTS.md에 블록을 만들어요.

*실행 결과*

```
<!-- intent-skills:start -->
## Skill Loading

Use the repository’s installed Intent. If it is unavailable, report the missing dependency instead of downloading a replacement.
Before editing files for a substantial task:
- Run `npm exec --no -- intent list` from the workspace root to see available local skills.
- If a listed skill matches the task, run `npm exec --no -- intent load <package>#<skill>` before changing files.
- Use the loaded `SKILL.md` guidance while making the change.
…
<!-- intent-skills:end -->
```

문서에는 생성된 명령이 `@tanstack/intent@latest`를 쓴다고 적혀 있지만 0.5.7이 넣은 블록은 `npm exec --no -- intent`였어요. `--no`는 설치돼 있지 않으면 내려받지 말라는 뜻이라 lockfile에 고정된 CLI만 돌아요. 로컬에 Intent가 없는 프로젝트에서 돌려도 같은 블록이 나왔어요. `--map`을 주면 스킬 9개마다 `id`·`run`·`for` 줄을 쓰는 긴 블록이 되고요. Claude Code는 AGENTS.md를 직접 읽지 않으니 저는 `CLAUDE.md`에 `@AGENTS.md` 한 줄을 넣어 이었어요.

### 4. 훅: 세션 시작 카탈로그와 편집 게이트

`intent hooks install --agents claude`는 프로젝트의 `.claude/settings.json`에 훅 두 가지를 넣어요. `SessionStart`와 `PreToolUse`인데 뒤쪽의 matcher는 `Bash|Write|Edit|MultiEdit|NotebookEdit`예요. 스크립트는 271줄짜리 `.intent/hooks/intent-claude-gate.mjs`로 복사하고요. 레포의 최신 문서는 `PostToolUse`도 넣는다고 적는데 0.5.7에는 없었어요. 0.5.7 배포 뒤에 들어간 커밋(af1a9e9, "record hook lookups only after they run")의 내용이거든요.

스크립트에 훅 이벤트 JSON을 직접 넣어 어떻게 동작하는지 확인했어요.

| 상황 | 결과 |
| --- | --- |
| SessionStart 없이 시작한 세션에서 `Edit` | `permissionDecision: "deny"`, "Blocked: check TanStack guidance before editing. …" |
| 같은 세션에서 `Bash`로 `sed -i` | 통과(게이트는 Edit·Write·MultiEdit·NotebookEdit만 막아요) |
| `Bash` `npm exec --no -- intent list` 뒤 `Edit` | 통과. 명령이 실행되기도 전에 PreToolUse에서 이미 기록되거든요 |
| `cat <<EOF` 안에 `intent list` 한 줄만 쓴 뒤 `Write` | 통과(문서도 heredoc 글자를 검사로 친다고 적어요) |
| SessionStart로 시작한 세션 | 카탈로그(2,354자)를 `additionalContext`로 넣고, 이것 자체를 검사로 기록해 이후 `Edit`는 통과 |

결국 보통 세션에서는 게이트가 아무것도 막지 않아요. 세션이 시작될 때 카탈로그가 만들어지면 그걸로 "확인했다"고 치고 카탈로그를 못 만들어도 막지 않게 돼 있거든요. 실제 일은 카탈로그가 해요. 세션 맥락에 "이 저장소에 이런 Intent 스킬이 있다, 맞는 게 있으면 불러라"와 `<패키지>#<스킬>: 설명` 목록을 넣는 거죠. 훅 스크립트는 세션 시작마다 프로젝트의 `npm exec --no -- intent list --json`을 실행해요. 기록은 `$TMPDIR/tanstack-intent-hooks-<uid>/`에 0700 권한으로 남기고 7일 지나면 지우고요. 문서도 이 게이트를 "advisory"라고 불러요. 에이전트가 스킬을 골랐는지·따랐는지는 Intent가 볼 수 없다는 것도 생명주기 표로 정리해 뒀어요.

### 5. 에이전트에게 시켜 보기: TanStack Table v9

Intent가 실제로 차이를 내는지 보려고 공통 예제 앱에 `@tanstack/react-table@9.3.1`만 설치한 복사본을 세 개 준비해 같은 요청을 줬어요.

> 주문 목록 표를 프로젝트에 설치된 @tanstack/react-table로 바꿔 주세요. 주문일과 금액 열 머리글을 누르면 오름차순·내림차순으로 정렬되게 해 주시고, 지금 있는 고객명 검색과 취소 버튼은 그대로 동작해야 해요.

A는 Intent 설정이 없는 보통 프로젝트예요. 패키지 안 `skills/` 폴더는 그대로 있어요. B는 Intent 소비자 설정을 끝낸 프로젝트예요. 허용 목록, AGENTS.md 블록과 `@AGENTS.md` CLAUDE.md, Claude 훅을 넣었고 세션 프롬프트에는 프로젝트 지침과 SessionStart 훅이 내놓은 카탈로그를 넣었어요. C는 A에서 `react-table`·`table-core`의 `skills/` 폴더를 지운 프로젝트로, 스킬을 싣지 않은 라이브러리를 흉내 낸 거예요. 세 세션 모두 같은 모델(Claude Opus 5.5)의 하위 세션이에요. 실제 Claude Code 런타임은 아니고 지침·훅 출력을 프롬프트로 넣은 흉내고요. 프로젝트 경로는 도구 이름이 드러나지 않는 링크 `…/ws/order-admin-1~3`으로 줬어요.

|  | A: 설정 없음(스킬 폴더 있음) | B: Intent 설정 | C: 스킬 폴더 없음 |
| --- | --- | --- | --- |
| 스킬을 읽은 방법 | `package.json`의 `files: ["dist","skills"]`를 보고 `cat`으로 SKILL.md 4개와 sorting 참고 문서를 읽음 | `intent list` 뒤 `intent load` 3번(`getting-started`, `table-features`, `core`)과 sorting 참고 문서 `cat` | react-table README가 권하는 `npx @tanstack/intent@latest install`은 "에이전트 설정을 바꾼다"며 건너뛰고, `dist`의 타입 정의와 JS 소스를 직접 읽음 |
| 쓴 API | `useTable`, `tableFeatures`, `rowSortingFeature`, `createSortedRowModel`, `table.FlexRender` | A와 같음 | 같은 v9 API(`FlexRender` 컴포넌트, 열 정의는 객체 리터럴) |
| 첫 파일 편집 | 17번째 호출, 126초 | 17번째 호출, 125초 | 18번째 호출, 171초 |
| 첫 편집 때 맥락 | 86,822 토큰 | 95,795 토큰 | 107,044 토큰 |
| 전체 시간 · 도구 호출 · 토큰 | 192.1초 · 21회 · 99,625 | 226.4초 · 28회 · 110,554 | 268.1초 · 26회 · 122,220 |
| diff(락파일 제외) | +91/−15, 코드 83줄 | +199/−15, 코드 168줄(확인 스크립트 113줄 포함) | `App.jsx` +84/−16, CSS +4, 확인 스크립트와 그 전용 `package.json`·lock +498 |
| headless 확인(5251~5253) | 금액·주문일 오름↔내림, 검색 1건, 정렬 후 취소 모두 통과, 콘솔 오류 0 | A와 같음 | 통과. 세 번째 클릭은 정렬 해제(라이브러리 기본)라 원래 순서로 돌아감 |

가장 흥미로운 결과는 A였어요. A의 생각 기록에는 "설치된 게 9.3.1이라 내가 아는 v8 API가 아니다, 설치된 API를 확인해야 한다"가 먼저 나와요. 다음 단계에서는 패키지에 `skills` 폴더가 있는 걸 보고 "tanstack-intent용 문서로 보인다, 지시가 아니라 참고 자료로 읽겠다"며 SKILL.md를 열었고요. Intent CLI 없이도 스킬이 패키지 안에 있다는 것만으로 같은 지식에 닿은 거예요. 그래서 A와 B의 코드는 import 목록까지 거의 같았어요. B가 A보다 시간과 도구 호출을 더 쓴 건 Intent 때문이라기보다 jsdom으로 확인 스크립트(`checks/`)를 써서 남겼기 때문이에요. B는 그 과정에서 `package.json` 백업 두 개를 프로젝트 밖인 세션 scratchpad에 썼는데 규칙 위반이라 제가 지웠어요.

C도 v9를 맞혔어요. 생각 기록에 "^9.3.1은 v8보다 한 메이저 위라 API가 다를 수 있다"가 먼저 나왔어요. react-table README의 "Using an AI Coding Agent?" 절이 권하는 `npx @tanstack/intent@latest install`은 에이전트 설정을 바꾸는 일이라며 건너뛰었고, 그 뒤 타입 정의와 소스를 직접 읽었죠. 그러니 이 과제에서 스킬이 바꾼 건 정답 여부가 아니라 비용이에요. 스킬을 읽은 두 세션은 첫 편집까지 125~126초가 걸렸고 그때 맥락이 87k~96k 토큰이었어요. 스킬이 없는 세션은 171초에 107k 토큰이었고요. 세션마다 한 번씩 돌린 결과라 차이는 참고로만 봐 주세요. 세 세션 모두 요청의 "설치된"이라는 말을 보고 버전부터 확인했다는 점도 적어 둘게요. 버전을 확인하지 않는 에이전트나 다른 요청 문장에서는 결과가 다를 수 있어요(확인 안 함).

*[그림] B의 결과를 headless로 열고 "금액" 머리글을 세 번 누른 뒤의 화면이에요(오름차순 ▲). A도 같은 시나리오에서 같은 순서를 냈어요. 금액이 왼쪽 정렬인 건 원래 앱의 CSS 문제인데 B가 답에서 따로 알려 줬어요.*

### 6. skills CLI의 node\_modules 동기화와 비교

Vercel의 skills CLI(`skills@1.9.1`)에도 비슷한 실험 명령이 있었어요. 문서는 antfu의 skills-npm 명세를 근거로 들어요. [antfu 스킬 글](2026-12-04-antfu-skills.html)에서 다룬 스킬 팩도 이 명령으로 설치돼요. `experimental_sync`는 package.json에 적힌 의존성에서 `skills/<이름>/SKILL.md`를 찾아 `.agents/skills/`와 에이전트 폴더 `.claude/skills/`에 링크해요. 같은 소비 프로젝트에서 `--dry-run`으로 돌려 봤어요.

*실행 결과*

```
◇  Found 4 skills in node_modules
●  period-filter from @fieldbook-demo/order-period
●  getting-started from @tanstack/react-table
●  migrate-v8-to-v9 from @tanstack/react-table
●  table-state from @tanstack/react-table
…
│    ./.agents/skills/getting-started →
│  ./node_modules/@tanstack/react-table/skills/getting-started
…
└  Dry run — nothing changed.
```

Intent는 9개를 찾았는데 skills CLI는 4개였어요. skills CLI는 직접 의존성만 읽어서 `table-core`가 빠지거든요. 이름도 평평해요. `react-table`과 `table-core` 양쪽에 다 있는 `migrate-v8-to-v9`, `table-state`는 문서 규칙상 직접 의존성 쪽이 이겨요. Intent는 `@tanstack/react-table#table-state`처럼 패키지 이름을 붙여 둘을 구분하고요. 대신 skills CLI는 스킬을 에이전트의 네이티브 스킬 폴더에 링크하니 에이전트는 별도 CLI 없이 평소처럼 스킬을 불러요. TanStack 스킬 안의 "`intent load …`를 먼저 실행하라"는 문장은 Intent CLI가 있어야 따를 수 있어요.

## skills CLI, Skills over MCP와 무엇이 다른가

스킬을 에이전트에게 보내는 길이 이제 셋이에요. GitHub 레포에서 `npx skills add`로 복사하는 길, MCP 서버가 도구 옆에 스킬을 실어 보내는 [Skills over MCP](2026-12-02-skills-over-mcp.html), 그리고 npm 패키지에 넣어 보내는 Intent죠. 셋 다 "스킬이 설명하는 대상과 함께 움직이게 한다"는 생각은 같아요. Skills over MCP는 서버와 함께, Intent는 설치된 라이브러리 버전과 함께 움직여요.

|  | skills CLI `add` | Skills over MCP | Intent |
| --- | --- | --- | --- |
| 스킬이 사는 곳 | GitHub 레포, 프로젝트에 복사 | MCP 서버 | npm 패키지의 `skills/` |
| 버전 | 레포 커밋(`skills-lock.json`) | 서버가 보내는 그때의 내용 | 설치된 패키지 버전(lockfile) |
| 에이전트가 읽는 방식 | 네이티브 스킬 | 호스트가 `<server>:<skill>`로 보여 줌 | 셸에서 `intent load` 출력 |
| 내용이 바뀔 때 | `skills update`로 받을 때 diff가 보임 | Claude Code는 버전마다 승인("Allow this version") | 의존성 업데이트와 함께 바뀌고 알림은 아직 없음 |

Intent도 메인테이너가 원하면 같은 스킬을 레포 배포로 내보낼 수 있어요. `maintainer setup --distribution repo`를 고르면 `sync`가 Claude·Cursor 플러그인 매니페스트를 쓰고 `npx skills add owner/library --full-depth --skill …` 명령을 출력해요. 이 부분은 돌려 보지 않고 문서로만 확인했어요.

## 써 보니

### 좋았던 점

- SKILL.md 예제를 라이브러리 타입으로 검사하는 `validate`가 핵심이에요. 없어진 export와 바뀐 인자 모양을 줄 번호와 TS 오류 코드로 알려 줬고 `expect-error`로 "틀린 예"까지 지켜요.
- 스킬이 패키지 버전에 묶여요. react-table 8.21.3에는 없고 9.x에만 있는 식이라 설치된 버전의 사용법만 에이전트 앞에 놓이죠.
- 소비 쪽 CLI가 읽기 전용에 가까워요. 패키지 코드를 실행하지 않고 파일만 읽거든요. AGENTS.md 블록도 `--no`로 설치된 CLI만 부르게 하고요.
- 패키지 이름이 붙은 스킬 ID(`@tanstack/table-core#core`) 덕에 이름 충돌이 없어요.
- 문서가 할 수 있는 것과 없는 것을 정직하게 나눠요. 생명주기 표에 "Activated", "Applied"는 Intent가 볼 수 없다고 적혀 있거든요.

### 아쉬웠던 점

- 이번 과제에서 Intent 소비자 설정은 결과를 바꾸지 않았어요. 스킬이 패키지 안에 있으면 node\_modules를 뒤지는 에이전트는 설정 없이도 찾았고요. 스킬이 없어도 타입 정의를 읽어 같은 코드를 냈으니 스킬이 준 차이는 첫 편집까지 45초쯤이었어요. 가치는 소비 쪽 CLI보다 "패키지에 넣는다"는 관례와 메인테이너 쪽 검증에 있어요.
- 허용 목록은 아직 선택이에요. 없으면 전이 의존성까지 포함해 node\_modules의 모든 스킬을 에이전트 안내에 띄우고 알림만 내요. 허용한 뒤에도 내용이 바뀌는 건 알려 주지 않고요.
- 훅의 편집 게이트는 사실상 막지 않아요. 세션 시작 카탈로그가 곧 검사로 기록되는 데다 Bash 편집은 대상이 아니고 heredoc 글자도 검사로 쳐요.
- 첫 `intent install`은 대화형 터미널이 있어야 해서 에이전트나 CI가 대신 할 수 없어요.
- 빨리 바뀌어요. `PostToolUse` 훅이나 `@latest` 문구처럼 레포 문서가 배포판보다 앞서 있고 0.5.7 변경 기록 한 회차에 항목이 스물아홉 개예요.

> **주의: 스킬은 의존성과 함께 바뀌는 지시문이에요**
>
> Intent는 스킬을 패키지 코드처럼 다뤄요. `npm update` 한 번에 에이전트가 읽는 지시문도 바뀌는데 0.5.7은 그 변화를 알려 주지 않아요. 허용 목록 `intent.skills`를 정하지 않으면 전이 의존성이 실은 스킬까지 에이전트 안내에 올라오고요. 쓰려면 `intent.skills`를 패키지나 스코프 단위로 정하고, 스킬이 든 패키지를 올릴 때는 lockfile diff와 함께 `node_modules/<패키지>/skills` 변화를 보는 게 안전해요.

## 어디에 써먹을 수 있을까

### 사내 공통 라이브러리에 스킬 싣기 (아이디어)

사내 컴포넌트·유틸 패키지를 npm으로 배포하는 팀이라면 가장 잘 맞는 자리예요. 공통 그리드나 날짜 필터의 올바른 사용법과 흔한 실수를 SKILL.md로 쓰고 `maintainer validate`를 CI에 넣어 두면 API를 바꿀 때 스킬 예제가 같이 깨져서 알려 줘요. 이 흐름은 가짜 라이브러리로 해 봤어요.

### 새 메이저 버전으로 옮길 때 (해 봄)

레거시 화면을 새 스택으로 옮기다 보면 라이브러리 메이저 버전이 학습 데이터보다 새로운 경우가 많아요. TanStack Table v9처럼 이전 스킬 `migrate-v8-to-v9`를 싣는 패키지라면 프로젝트에서 `intent list`로 어떤 스킬이 있는지 먼저 보고 에이전트에게 불러오게 하면 돼요. 이번 과제에서는 세 세션 모두 v9 API를 썼고 스킬을 읽은 두 세션이 첫 편집까지 45초쯤 빨랐어요.

### 의존성 스킬 점검 (아이디어)

에이전트를 쓰는 팀에서 `npx intent list --json`을 CI에 걸어 두면 어떤 의존성이 에이전트용 지시문을 싣고 들어왔는지 목록으로 볼 수 있어요. 허용 목록과 `intent exclude`로 걸러 낼 수도 있고요.

## 마치며

Intent에서 남는 건 두 가지예요. 하나는 "라이브러리 스킬은 그 라이브러리 패키지 안에, 같은 버전으로"라는 관례예요. 다른 하나는 SKILL.md 예제를 라이브러리 타입으로 검사하는 메인테이너 도구고요. 소비 쪽 CLI와 훅은 아직 다듬는 중이고 이번 과제에서는 설정 없이 node\_modules를 읽은 세션도 같은 결과를 냈어요. 라이브러리를 배포하는 팀이라면 메인테이너 흐름부터, 쓰는 팀이라면 `intent list`로 지금 어떤 스킬이 들어와 있는지부터 보는 걸 권해요.

```
# 쓰는 쪽: 설치된 의존성에 어떤 스킬이 있는지
npm install -D @tanstack/intent
npx intent list
npx intent load @tanstack/react-table#getting-started

# 만드는 쪽: 라이브러리 레포에서
npx intent maintainer setup
npx intent maintainer add <skill> --domain <domain> --description "…" --source src/…
npx intent maintainer validate
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Node 22.23.3, npm 10.9.9, TypeScript 5.9.3(검증용), Playwright 1.63.0(headless 확인), 포트 5251~5253(localhost) |
| 분석 대상 | TanStack/intent 커밋 af1a9e9(2026-12-03), npm `@tanstack/intent@0.5.7`(86파일, 919,078바이트, 의존성 없음), `skills@1.9.1`(비교용 dry-run) |
| 설치·첫 실행까지 | Intent + TypeScript 설치 0.5초(패키지 2개), 첫 `validate` 0.43초 |
| 라이선스 · 스타 | MIT · ★ 366 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/tanstack-intent` (3.9MB) |
| 하위 세션 | 3개(같은 모델, Agent 도구 흉내). 개발자 질문 없음. B가 scratchpad에 `package.json.bak`(552B)·`package-lock.json.bak`(33,941B)를 썼고 기록 뒤 지움 |
| 폴더 밖에 남은 것 | 없음. 훅 기록은 가짜 TMPDIR(`work/tanstack-intent/tmp`)에 남았고, npm 캐시(`~/.npm`)만 씀 |

```
# 메인테이너 흐름 (work/tanstack-intent/lib, git 저장소)
npm install -D --ignore-scripts @tanstack/intent@0.5.7 typescript@5.9.3
npx intent maintainer setup --distribution none
npx intent maintainer add period-filter --domain dates --description … --source index.js --source index.d.ts --task …
npx intent maintainer validate          # v1 예제 → TS2305
npx intent maintainer validate          # v2 예제 + expect-error → 통과
npx intent maintainer sync
npx intent maintainer review --json > .intent/review.json   # 결과 기록 후
npx intent maintainer review --record .intent/review.json
npx intent maintainer check
npm pack
# 2.1.0으로 바꾼 뒤
npx intent maintainer stale; npx intent maintainer validate; npx intent maintainer check

# 소비 흐름 (work/tanstack-intent/consumer)
npm install --ignore-scripts ../fieldbook-demo-order-period-2.0.0.tgz @tanstack/react-table@9.3.1
npm install -D --ignore-scripts @tanstack/intent@0.5.7
npx intent list
npx intent install                      # TTY 없음 → 실패, 쓰지 않음
npx intent load @tanstack/table-core#core   # 허용 목록에서 뺐을 때 → 거부
npx intent install; npx intent install --map --dry-run
npx intent hooks install --agents claude
printf %s '<훅 이벤트 JSON>' | node .intent/hooks/intent-claude-gate.mjs
npx skills@1.9.1 experimental_sync -a claude-code --dry-run -y

# TanStack 패키지 확인
npm pack --dry-run --json @tanstack/react-query@latest   # 등 18개
npm search keywords:tanstack-intent (registry API, 621개)
```
