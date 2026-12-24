---
name: 2026-12-04-tanstack-intent
description: "원문 글: TanStack Intent, npm 패키지로 배포하는 에이전트 스킬. 라이브러리 메인테이너가 에이전트 스킬을 작성하고 검증해 npm 패키지에 함께 담아 배포하도록 돕는 CLI이며, 소비 프로젝트에서는 node_modules 안의 스킬을 찾아 에이전트에 연결합니다."
metadata:
  type: "article"
  title: "TanStack Intent, npm 패키지로 배포하는 에이전트 스킬"
  date: "2026-12-04"
  repo: "TanStack/intent"
  tags: ["AI×FE", "에이전트 스킬", "React", "TypeScript"]
  reading_minutes: 19
  byline: "github.com/TanStack/intent 읽는 데 19분 커밋 af1a9e9 (2026-12-03), @tanstack/intent 0.5.7"
  human_page: "../../site/2026-12-04-tanstack-intent.html"
---

# TanStack Intent, npm 패키지로 배포하는 에이전트 스킬

라이브러리 메인테이너가 에이전트 스킬을 작성하고 검증해 npm 패키지에 함께 담아 배포하도록 돕는 CLI이며, 소비 프로젝트에서는 node_modules 안의 스킬을 찾아 에이전트에 연결합니다.

## 요약

TanStack Intent는 라이브러리 메인테이너가 에이전트 스킬을 npm 패키지 안에 넣어 코드와 같은 버전으로 배포하게 돕는 CLI입니다. 0.5.7 버전을 직접 실행해 본 결과 메인테이너용 타입 검증은 유용했고 소비 프로젝트 설정은 이번 과제에서 결과 차이를 만들지 않았습니다.

**판정: 조건부 추천** 라이브러리를 만들어 배포하는 팀이라면 `maintainer validate`를 CI에 넣어 둘 만합니다. 사용하는 쪽의 허용 목록, AGENTS.md 블록, 훅은 선택 사항이며 파일 편집을 강제로 차단하는 보안 장치로 기대해서는 안 됩니다.

### 스킬 배포 및 로드 흐름

1. **스킬 작성**: 메인테이너가 `skills/<이름>/SKILL.md`를 작성합니다
2. **타입 검증**: `maintainer validate`가 문서 내 예제를 라이브러리 타입으로 컴파일합니다
3. **npm 배포**: 스킬이 코드와 같은 버전의 tarball에 함께 실립니다
4. **스킬 탐색**: 소비 프로젝트에서 `intent list`가 node\_modules를 스캔합니다
5. **본문 로드**: 에이전트가 셸에서 `intent load` 출력을 읽습니다

### 라이브러리 버전과 스킬 버전을 일치시키는 배포 구조

에이전트에게 라이브러리 코드를 맡기면 모델이 학습한 버전과 프로젝트에 설치된 버전이 달라 구버전 API가 나오는 일이 잦습니다. 2026년 8월 4일 출시된 TanStack Table v9가 대표적인 사례로, 기본 진입점에서 `useReactTable`을 빼고 `useTable`과 `tableFeatures()`로 바꿨습니다.

기존에 살펴본 스킬들은 GitHub 레포에서 `npx skills add`로 복사해 썼습니다. 반면 라이브러리 스킬은 대상 버전이 핵심인데 레포에서 복사한 스킬은 설치된 패키지 버전과 따로 움직입니다. Intent는 스킬을 npm 패키지에 함께 싣는 방식으로 이 불일치를 해결합니다.

**레포에서 복사한 스킬**

- GitHub 레포에서 프로젝트로 복사합니다
- 레포 커밋 단위로 고정됩니다
- 설치된 라이브러리 버전과 따로 움직입니다

**Intent 스킬**

- npm 패키지 내부 `skills/` 폴더에 들어갑니다
- lockfile의 패키지 버전에 고정됩니다
- 의존성을 올리면 스킬도 함께 바뀝니다

### 메인테이너와 소비자가 함께 쓰는 단일 CLI

`@tanstack/intent`는 단일 CLI지만 메인테이너와 소비자 두 역할을 모두 지원합니다. 메인테이너는 `maintainer setup`, `add`, `validate`, `sync`로 스킬을 만들고 검증해 패키지에 포함합니다. 라이브러리를 쓰는 개발자는 `intent list`와 `intent load`로 설치된 패키지에서 스킬을 찾아 에이전트에 연결합니다.

스킬 문서는 Agent Skills 표준을 따르지만 Claude Code의 `.claude/skills/`에 들어가는 네이티브 스킬은 아닙니다. 에이전트가 셸에서 `intent load`를 실행해 표준 출력을 읽는 구조입니다.

실제 TanStack 패키지 18개의 tarball을 확인한 결과 Table v9, Router, Start, DB, AI는 스킬을 포함했고 Query, Form, Virtual은 아직 비어 있었습니다. Table은 8.21.3에 스킬이 없고 9.3.1에는 3개가 들어 있습니다.

*[그림] TanStack이 운영하는 Agent Skills Registry 화면입니다. 패키지 583개, 스킬 1,821개를 색인했다고 표시됩니다.*

### 문서 속 코드 예제를 라이브러리 타입으로 검사하는 validate

검증용 라이브러리 `@fieldbook-demo/order-period` 2.0.0을 만들어 메인테이너 절차를 실행했습니다. v1의 `inRange`를 제거하고 `createPeriod`와 `filterByPeriod`로 바꿨다는 설정 위에서 일부러 SKILL.md에 v1 API 예제를 넣었습니다.

`maintainer validate`는 0.43초 만에 `TS2305` 오류를 내며 실패했습니다. SKILL.md 안의 코드 블록을 실제 코드로 실행하지는 않지만 라이브러리 소스나 공개 타입과 같은 컴파일러 문맥에서 타입 검사를 수행합니다.

구버전 API를 잘못된 예시로 보여 줄 때는 코드 블록에 `expect-error=TS2305`를 붙입니다. 해당 예제가 지정한 오류를 내야만 검증을 통과하므로 금지 예시까지 최신 상태로 유지됩니다.

*[그림] 삭제된 inRange를 import한 예제 때문에 maintainer validate가 실패한 출력입니다.*

### 라이브러리 변경 시 출력되는 세 가지 검증 신호

버전 불일치 감지 방식을 확인하기 위해 2.1.0에서 `filterByPeriod`의 세 번째 인자를 문자열에서 옵션 객체로 바꾸고 스킬 문서는 그대로 뒀습니다. 이 상태에서 `stale`, `validate`, `check` 세 명령이 서로 다른 신호를 냈습니다.

`stale`은 버전 숫자만 비교하고 exit 0으로 종료합니다. `check`는 스킬이 참조하는 소스 파일 해시가 바뀌었으니 재검토하라고 알립니다. 실제 깨진 코드는 `validate`의 타입 검사가 줄 번호와 함께 정확히 짚어 냈습니다.

결국 스킬과 코드 버전의 일치는 메인테이너가 CI에서 이 검사를 강제하는지에 달려 있습니다. 검사를 건너뛰고 `npm pack`을 실행하면 깨진 예제가 든 스킬이 그대로 배포됩니다.

*[그림] 소스만 수정하고 스킬을 그대로 두었을 때 출력된 stale, validate, check 결과입니다.*

### 소비 프로젝트의 허용 목록, 안내 블록, 훅 동작

소비 프로젝트에 2.0.0 tarball과 `@tanstack/react-table@9.3.1`을 설치한 뒤 `intent list`를 실행하자 패키지 3개에서 스킬 9개가 검색됐습니다. 전이 의존성인 `@tanstack/table-core`도 함께 잡혔으며, 탐색 과정은 파일 읽기만 수행하고 패키지 코드는 실행하지 않습니다.

현재 버전은 허용 목록이 없으면 발견된 스킬을 모두 노출하고 안내 문구만 출력합니다. 허용 목록을 설정하는 첫 `intent install`은 대화형 터미널을 요구해 `package.json`에 직접 설정을 적었습니다. 허용 범위는 하위 의존성으로 자동 전파되지 않아 react-table만 허용하면 스킬 본문이 참조하는 `table-core` 스킬을 불러오지 못합니다.

Claude 훅의 편집 게이트는 일반 세션에서 편집을 차단하지 않았습니다. 세션 시작 시 주입되는 카탈로그 자체가 조회 완료로 기록되고 Bash를 통한 파일 수정은 차단 대상이 아니기 때문입니다. 실질적인 역할은 세션 맥락에 스킬 목록을 넣어 주는 카탈로그가 담당합니다.

1. **허용 목록**: `package.json`의 `intent.skills`에 패키지나 스코프를 지정합니다
2. **AGENTS.md 블록**: 파일 편집 전에 `npm exec --no -- intent list`를 실행하라는 안내문입니다
3. **SessionStart 훅**: 2,354자 분량의 카탈로그를 세션 초기 맥락에 주입합니다
4. **PreToolUse 게이트**: 공식 문서에서도 강제 차단이 아닌 권고(advisory)로 정의한 장치입니다

### TanStack Table v9 정렬 과제 3개 세션 비교

TanStack Table 9.3.1로 주문 목록에 정렬 기능을 붙이는 과제를 세 하위 세션에 맡겼습니다. A는 Intent 설정이 없는 프로젝트, B는 소비자 설정을 마친 프로젝트, C는 패키지 내부 `skills/` 폴더를 삭제한 프로젝트입니다. 실제 Claude Code 런타임 대신 지침과 훅 출력을 프롬프트에 넣어 재현했습니다.

주목할 결과는 A에서 나왔습니다. node\_modules를 탐색하다 패키지 안의 `skills` 폴더를 스스로 발견해 SKILL.md를 읽었고 B와 import 목록까지 거의 동일한 코드를 작성했습니다. C 역시 타입 정의와 소스를 직접 읽어 v9 API로 구현을 마쳤습니다.

*[그림] B 세션 결과물에서 금액 머리글을 세 번 클릭한 화면이며 A 세션도 동일한 정렬 순서를 냈습니다.*

- 126 초: A 설정 없음, 첫 편집까지 소요 시간 1회
- 125 초: B Intent 설정, 첫 편집까지 소요 시간 1회
- 171 초: C 스킬 폴더 삭제, 첫 편집까지 소요 시간 1회

이번 과제에서 스킬 유무가 가른 차이는 정답 여부가 아니라 탐색 시간이었습니다. 스킬을 읽은 두 세션이 첫 편집까지 약 45초 빨랐으며, 각 조건을 1회씩 실행한 수치이므로 경향 참고용입니다. 효과는 소비자용 CLI 설정보다 스킬 파일이 패키지 안에 들어 있다는 점 자체에서 나왔습니다.

### skills CLI의 node\_modules 동기화 명령과 비교

Vercel의 skills CLI인 `skills@1.9.1`에도 node\_modules 안의 스킬을 찾는 실험 명령 `experimental_sync`가 있습니다. 동일한 소비 프로젝트에서 `--dry-run`으로 실행하자 Intent가 9개를 찾은 환경에서 4개만 찾았습니다. 직접 의존성만 스캔해 `table-core`가 빠지기 때문입니다.

반면 skills CLI는 찾은 스킬을 에이전트의 네이티브 스킬 폴더에 심볼릭 링크로 연결하므로 에이전트가 별도 셸 명령 없이 기본 스킬처럼 불러올 수 있습니다.

**Intent**

- 전이 의존성까지 포함해 스킬 9개를 찾습니다
- `@tanstack/react-table#table-state`처럼 패키지 이름을 붙여 구분합니다
- 셸에서 `intent load` 실행 출력을 읽습니다

**skills CLI `experimental_sync`**

- 직접 의존성만 읽어 스킬 4개를 찾습니다
- 단일 이름 공간을 써서 이름이 겹치면 직접 의존성이 우선합니다
- `.claude/skills/`에 링크해 네이티브 스킬로 호출합니다

### 검증 결과

**된 것**

- `validate`가 삭제된 export와 변경된 인자 타입을 줄 번호 및 TS 오류 코드로 잡아냈습니다
- 스킬이 패키지 버전에 고정되어 설치된 버전의 사용법만 에이전트에 전달됩니다
- 소비자용 CLI는 패키지 코드를 실행하지 않고 파일 읽기만 수행합니다
- 세 세션 모두 v9 API로 정렬 표를 구현하고 headless 브라우저 검증을 통과했습니다

**안 된 것과 아쉬운 점**

- 이번 과제에서 Intent 소비자 설정 유무는 결과 차이를 만들지 않았습니다
- 훅의 편집 게이트는 실질적인 편집 차단 기능이 없습니다
- 최초 `intent install` 실행에는 대화형 터미널이 필요합니다
- 레포 문서 일부가 배포판 0.5.7보다 앞선 커밋 기준입니다

### 적합한 상황

**적합한 경우**

- 공통 컴포넌트나 유틸리티 패키지를 npm으로 배포하는 팀
- 모델 학습 시점보다 새로운 메이저 버전 라이브러리를 쓰는 FE 팀
- 설치된 의존성 중 에이전트용 지침을 포함한 패키지를 파악하려는 팀

**맞지 않는 경우**

- 에이전트의 파일 편집을 강제로 막는 보안 게이트가 필요한 경우
- Query, Form, Virtual처럼 사용 중인 라이브러리가 아직 스킬을 포함하지 않은 경우

### 활용 시나리오

- **팀 공통 라이브러리에 에이전트 스킬을 함께 배포할 때** [직접 확인]: 공통 그리드의 사용법을 SKILL.md로 작성하고 `maintainer validate`를 CI에 걸어 두면 API 변경 시 문서 예제가 깨진 것을 바로 잡을 수 있습니다. 데모 라이브러리로 검증했습니다.
- **라이브러리 새 메이저 버전으로 전환할 때** [직접 확인]: `intent list`로 패키지 내 스킬을 확인하고 읽게 한 결과 세 세션 모두 v9 API를 적용했고 스킬을 읽은 두 세션은 첫 편집이 약 45초 빨랐습니다.
- **외부 의존성이 포함한 스킬 목록을 감사할 때** [아이디어]: `npx intent list --json`을 CI에 추가하면 에이전트 지침을 포함한 의존성을 파악하고 허용 목록이나 `intent exclude`로 제어할 수 있습니다. 직접 구성해 보지는 않았습니다.

### 설치 전 확인 사항

- [중간] 허용 목록 `intent.skills`가 아직 선택 사항이라 지정하지 않으면 전이 의존성이 포함한 스킬까지 에이전트 안내 목록에 노출됩니다.
- [중간] `npm update`를 실행하면 에이전트가 읽는 스킬 본문도 함께 바뀌지만 0.5.7은 변경 사실을 따로 알리지 않습니다. lockfile diff와 함께 `node_modules/<패키지>/skills` 변경 내역을 확인해야 합니다.
- [낮음] 편집 게이트는 Bash 편집과 heredoc 문자열을 걸러 내지 못하므로 강제 통제 수단으로 쓰면 안 됩니다.

### 시작 명령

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

- Intent는 스킬을 라이브러리 패키지의 `skills/<이름>/SKILL.md` 경로에 넣어 코드와 동일한 버전으로 배포하게 합니다. 메인테이너용 `maintainer validate`는 SKILL.md 안의 TypeScript 예제를 라이브러리 타입으로 컴파일해 삭제된 API를 참조하는 예제를 잡아냅니다. 소비 프로젝트에서는 `intent list`와 `intent load`, 허용 목록 `package.json#intent.skills`, AGENTS.md 안내 블록, Claude Code 및 Codex 훅이 node\_modules의 스킬을 에이전트에 전달합니다.
- TanStack 패키지 중에는 Table v9, Router, Start, DB, AI가 스킬을 포함하고 있으며 Query, Form, Virtual은 아직 비어 있습니다. TanStack Table 9.3.1로 정렬 표를 만드는 과제를 세 세션에 맡긴 결과, Intent 안내를 받은 세션과 안내 없이 node\_modules에서 스킬 폴더를 직접 찾은 세션 모두 동일한 v9 코드를 125~126초 만에 첫 편집으로 이어 갔습니다. 스킬 폴더를 삭제한 세션 역시 타입 정의를 읽어 v9 코드를 작성했지만 첫 편집까지 171초가 걸려 약 45초 차이가 났습니다.
- 라이브러리를 배포하는 팀과 모델 학습 시점보다 새로운 메이저 버전을 쓰는 FE 팀에 적합합니다. 다만 현재 0.5.x 버전에서는 허용 목록 설정이 선택 사항이며 패키지 업데이트 시 스킬 본문 변경을 별도로 알리지 않습니다.

에이전트에게 라이브러리 코드를 맡길 때 모델이 학습한 버전과 프로젝트에 설치된 버전이 다르면 구버전 API로 코드를 작성하는 문제가 자주 생깁니다. 2026년 8월 4일 출시된 TanStack Table v9은 기본 진입점에서 `useReactTable`과 `getCoreRowModel()`을 제거하고 `useTable`과 `tableFeatures()`로 전환했으며, 기존 방식은 `@tanstack/react-table/legacy`의 `useLegacyTable`로만 남겼습니다. 모델 학습 데이터와 웹 예제 대부분이 v8 기준이라 버전 혼선이 생기기 쉬운 사례입니다.

기존에 살펴본 스킬들은 GitHub 레포에서 `npx skills add`로 프로젝트에 복사해 사용했습니다. 하지만 라이브러리 스킬은 대상 패키지 버전이 핵심인데 레포에서 복사한 스킬은 설치된 의존성 버전과 따로 움직입니다. TanStack Intent는 스킬을 npm 패키지 안에 넣어 코드와 함께 배포하는 구조로 이 문제를 해결합니다. 이 글에서는 개별 스킬 목록이 아니라 이 배포 구조와 CLI 동작을 검증합니다.

네 가지 항목을 직접 확인했습니다. 먼저 검증용 소규모 라이브러리에 스킬을 작성하고 타입 검증을 거쳐 `npm pack`으로 묶었습니다. 이어서 해당 tarball을 소비 프로젝트에 설치해 에이전트가 스킬을 탐색하는 절차를 실행했습니다. 실제 TanStack 패키지 18개의 tarball을 열어 스킬 포함 현황을 조사했고, 마지막으로 TanStack Table 9.3.1 정렬 과제를 세 하위 세션에 맡겨 비교했습니다.

## 단일 CLI로 구성한 메인테이너와 소비자 기능

Intent는 `@tanstack/intent` 패키지 하나이며 실행 명령은 `intent`이지만 메인테이너와 소비자 두 대상을 함께 지원합니다. 메인테이너는 스킬을 생성하고 검증해 패키지에 포함하고, 라이브러리를 쓰는 개발자는 설치된 의존성에서 스킬을 찾아 에이전트에 전달합니다. README는 라이브러리 메인테이너가 npm 패키지와 함께 에이전트 스킬을 생성, 검증, 배포하도록 돕는 CLI(A CLI for library maintainers to generate, validate, and ship Agent Skills alongside their npm packages)라고 설명합니다. 2026년 1월 23일 시작된 MIT 라이선스 프로젝트로 2026-12-04 기준 스타는 366개이며, npm에는 같은 날 0.5.7 버전이 배포됐습니다.

| 쪽 | 명령 | 하는 일 |
| --- | --- | --- |
| 메인테이너 | `maintainer setup`, `add` | 계획 기록 파일 세 개인 `domain_map.yaml`, `skill_spec.md`, `skill_tree.yaml`과 스킬 초기 뼈대를 생성합니다. AGENTS.md에는 작성 절차 블록을 추가하고 레포에는 `.github/workflows/check-skills.yml`을 생성합니다. |
| 메인테이너 | `maintainer validate`, `sync`, `review`, `check`, `stale` | SKILL.md의 형식, 링크, 코드 예제를 검사하고 `package.json`의 `files` 필드와 keyword를 동기화하며 참조 소스가 변경된 스킬의 재검토를 요구합니다. |
| 소비자 | `list`, `load` | node\_modules, 워크스페이스, Yarn PnP에서 `skills/` 폴더를 가진 패키지를 찾아 목록을 출력하고 `<패키지>#<스킬>` 형식으로 SKILL.md 본문을 읽어 옵니다. |
| 소비자 | `install`, `hooks install`, `exclude` | 사용할 스킬 패키지의 허용 목록을 설정하고 AGENTS.md에 편집 전 intent list 실행 안내 블록을 추가하며 Claude Code와 Codex에 세션 시작 카탈로그 및 편집 게이트 훅을 등록합니다. |

스킬 문서는 agentskills.io의 Agent Skills 표준 형식을 따릅니다. 머리말의 `name`과 `description`에 더해 Intent 전용 `metadata.library`, `metadata.library_version`, `metadata.type`을 기록하며, 근거 소스 파일 목록인 `sources`와 선행 스킬인 `requires`도 지정합니다. 다만 Claude Code의 `.claude/skills/` 폴더에 설치되는 네이티브 스킬 방식은 아닙니다. 에이전트가 셸에서 `intent load`를 실행해 표준 출력을 읽는 방식이며, 훅이 주입하는 안내문에도 네이티브 에이전트 스킬이 아닌 Intent 스킬이라고 명시돼 있습니다.

### TanStack 공식 패키지 18종의 스킬 포함 현황

npm 레지스트리에서 각 패키지 최신판을 `npm pack --dry-run`으로 조회해 `skills/` 하위 SKILL.md 개수를 확인했습니다.

| 최신판 패키지 | SKILL.md | 최신판 패키지 | SKILL.md |
| --- | --- | --- | --- |
| `@tanstack/react-query@5.108.4` | 0 | `@tanstack/react-table@9.3.1` | 3개, 참고 문서 5개 |
| `@tanstack/query-core@5.108.4` | 0 | `@tanstack/table-core@9.3.1` | 5개, 참고 문서 26개 |
| `@tanstack/react-router@1.170.46` | 3 | `@tanstack/react-db@1.0.0-rc.1.7` | 1 |
| `@tanstack/router-core@1.171.39` | 10 | `@tanstack/db@1.0.0-rc.1.7` | 7 |
| `@tanstack/react-start@1.170.0` | 3개, 문서 및 예제 12개 | `@tanstack/ai@1.11.0` | 12 |
| `@tanstack/start-client-core@1.170.39` | 7 | `@tanstack/react-form`, `form-core@1.33.6` | 0 |
| `@tanstack/react-virtual@3.14.32`, `virtual-core` | 0 | `@tanstack/react-store`, `pacer`, `react-pacer` | 0 |

사용 빈도가 높은 Query에는 아직 스킬이 없습니다. TanStack/query 레포에 스킬 29개를 추가하는 Add TanStack Query Intent skills PR #10879가 2026년 6월에 열렸으나 8월 17일 병합 없이 닫혔습니다. Table은 버전에 따라 구성이 다릅니다. `@tanstack/react-table@8.21.3`에는 스킬이 없고 9.0.0과 9.1.0에는 6개가 들어 있으며, 9.3.1에는 3개만 남고 나머지는 참고 문서로 분리됐습니다. 패키지 버전에 맞춰 스킬 구성이 함께 바뀌는 구조가 실제 배포판에 반영돼 있습니다.

npm에서 `tanstack-intent` keyword가 등록된 패키지는 총 621개였고 그중 `@tanstack/` 스코프가 54개였습니다. Redux Toolkit, tRPC, Apollo Client, Solid, Prisma 등 외부 라이브러리도 포함돼 있습니다. TanStack이 운영하는 레지스트리 웹페이지에는 패키지 583개, 스킬 1,821개, 버전 15,777개가 색인돼 있다고 표시됩니다.

*[그림] 2026-12-04 headless 브라우저로 캡처한 Agent Skills Registry 화면(tanstack.com/intent/registry)입니다. 실제 tarball과 어긋나는 지점이 두 곳 확인됐는데, table-core 카드는 0 skills로 표시되지만 9.3.1 tarball에는 SKILL.md가 5개 들어 있었고 router-core는 keyword가 없는데도 목록에 올라와 있었습니다.*

## 메인테이너 검증부터 에이전트 실험까지 실행 결과

실행 환경은 macOS, Node 22.23.3, npm 10.9.9입니다. 모든 명령은 `env -i`로 작업 폴더 내부의 가짜 HOME과 TMPDIR에 격리해 실행했고 패키지 설치에는 `--ignore-scripts`를 붙였습니다. `@tanstack/intent@0.5.7`은 외부 의존성이 없는 단일 패키지라 TypeScript 5.9.3과 함께 설치해도 패키지 2개, 0.5초 만에 끝났으며 `node_modules/@tanstack/intent` 크기는 1.1MB였습니다.

### 1. 데모 라이브러리 스킬 작성과 타입 검증

검증용 소규모 라이브러리 `@fieldbook-demo/order-period` 2.0.0을 만들었습니다. v1의 `inRange(date, from, to)`를 제거하고 `createPeriod({ start, end })`와 `filterByPeriod(items, period, field)`로 대체했으며, 종료일 포함으로 바뀐 동작도 주의 사항으로 넣었습니다. git 저장소를 초기화한 뒤 메인테이너 명령을 순서대로 실행했습니다.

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

`setup` 명령은 별도 프롬프트 없이 `skills/_artifacts/` 하위 계획 기록 세 개, AGENTS.md의 `intent-maintainer` 블록, CI 워크플로 파일을 생성했습니다. 생성된 워크플로는 TanStack/intent의 재사용 워크플로를 커밋 SHA로 고정해 호출하며 검증 잡 권한을 `contents: read`로 분리합니다. AGENTS.md 블록에는 라이브러리 수정 전에 `npm exec --no -- intent maintainer meta generate-skill`을 실행해 절차를 따르라는 지시가 들어갑니다. 85줄 분량의 절차 안내 스킬 `generate-skill`과 참고 문서는 Intent 패키지 내부 `meta/` 폴더에 내장돼 있어 메인테이너의 코딩 에이전트가 이를 읽고 스킬을 작성합니다.

`add` 명령이 만드는 SKILL.md는 `<!-- intent:needs-authoring -->` 주석이 붙은 빈 템플릿이므로 본문은 사람이나 에이전트가 채워야 합니다. 삭제된 v1 API를 호출하는 예제를 일부러 넣고 검증을 실행했습니다.

*[그림] SKILL.md의 ```ts 코드 블록이 삭제된 inRange를 import하자 maintainer validate가 0.43초 만에 TS2305 오류로 실패했습니다. files 필드에 스킬 폴더가 빠져 배포에서 누락된다는 경고도 함께 출력됐습니다.*

이 타입 검증이 Intent에서 가장 실질적인 가치를 내는 기능입니다. SKILL.md 안의 `ts`, `tsx`, `js` 코드 블록을 실행하지 않고 라이브러리의 소스 또는 공개 타입과 동일한 컴파일러 문맥에서 검사합니다. 구버전 API를 금지 예시로 남기려면 코드 블록 머리말에 ```` ```ts expect-error=TS2305 ````를 표기합니다. 지정한 오류가 실제로 발생해야만 검증을 통과하므로 추후 해당 API가 다시 추가되면 검증이 실패해 금지 예시의 정합성까지 유지됩니다. 예제를 v2 기준으로 고치고 구버전 예시에 `expect-error`를 붙이자 검증을 통과했습니다.

*실행 결과*

```
✅ Validated 1 skill file — all passed

Warnings:
  ⚠ package.json: Missing "tanstack-intent" in keywords array
  ⚠ package.json: "skills/period-filter" is not covered by the "files" array — this skill won't be published
```

남은 배포 설정 경고는 `maintainer sync`가 자동으로 수정했습니다. `package.json`의 `files`에 `"skills/period-filter"`를 추가하고 레지스트리 색인 기준인 `keywords`에 `"tanstack-intent"`를 넣었습니다. 이어서 `maintainer review --json`이 출력한 스킬 및 계획 기록 검토 항목 두 건에 결과, 사유, 근거를 적어 `--record`로 저장한 뒤 `maintainer check` 통과를 확인하고 `npm pack`을 실행했습니다.

*실행 결과*

```
npm notice 575B index.d.ts
npm notice 1.1kB index.js
npm notice 645B package.json
npm notice 1.4kB skills/period-filter/SKILL.md
…
npm notice total files: 4
```

생성된 tarball에는 SKILL.md만 포함됐습니다. `sync`가 `files` 필드에 개별 스킬 폴더 경로만 등록하기 때문에 계획 기록인 `skills/_artifacts/`와 검토 상태 파일인 `.intent/review-state.json`은 배포본에서 제외됩니다.

### 2. 라이브러리 API 변경 시 세 가지 신호 비교

버전 불일치 감지 동작을 확인하기 위해 2.1.0 버전을 구성했습니다. `filterByPeriod`의 세 번째 인자를 문자열에서 옵션 객체 `{ field }`로 수정해 커밋하고 스킬 문서는 수정하지 않은 채 검증 명령을 돌렸습니다.

*[그림] 소스만 변경하고 스킬을 그대로 두자 세 명령이 각기 다른 결과를 냈습니다. stale은 버전 불일치를, validate는 예제의 타입 오류를 출력했으며 check는 참조 소스인 index.js와 index.d.ts 변경에 따른 재검토 필요 상태를 알렸습니다.*

세 신호의 역할은 명확히 구분됩니다. `stale`은 스킬 머리말의 `library_version` 2.0.0과 패키지 버전 2.1.0만 대조하고 기본 종료 코드는 0이며 실패 처리를 원할 때만 `--check`를 붙입니다. 패치 버전만 올라가도 감지되므로 공식 문서에서도 버전 변경만으로 지침 오류를 단정할 수 없다고 설명합니다. `check`는 스킬의 `sources`에 적힌 파일 해시가 이전 검토 기록과 달라진 점을 git으로 확인해 재검토 항목을 만듭니다. 실제로 깨진 API 호출은 `validate`의 타입 검사가 줄 번호와 함께 잡아냈습니다. 다만 2.1.0 상태에서 그대로 `npm pack`을 실행하면 깨진 예제가 담긴 스킬이 그대로 묶이므로, 버전 정합성은 메인테이너가 CI에서 검증을 강제하는지에 달려 있습니다.

### 3. 소비 프로젝트의 스킬 탐색과 허용 목록

React 19와 Vite 8 기반 공통 예제 앱 order-admin 복사본에 앞서 만든 2.0.0 tarball과 `@tanstack/react-table@9.3.1`, `@tanstack/intent@0.5.7`을 설치했습니다. 허용 목록 설정 없이 `intent list`를 실행한 결과는 아래와 같습니다.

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

직접 설치하지 않은 하위 의존성 `@tanstack/table-core`의 스킬까지 함께 탐색됩니다. 탐색 과정은 순수 파일 읽기만 수행하며, 공식 문서에도 Yarn PnP의 `.pnp.cjs` 예외를 제외하면 발견한 패키지의 코드를 import하거나 실행하지 않는다고 명시돼 있습니다.

현재 버전은 허용 목록이 없으면 발견한 모든 스킬을 출력하고 경고 문구만 덧붙입니다. 허용 목록을 대화형으로 구성하는 `intent install`은 최초 실행 시 TTY가 필요해 비대화형 환경에서 실행하면 파일을 수정하지 않고 종료됩니다.

*실행 결과*

```
Permissions: failed: intent.skills is not configured. Run `intent install` in an interactive terminal to review and confirm permissions.
```

가상 터미널에서 실행해 보니 Enable all, Choose packages or scopes, Choose individual skills 세 가지 선택지가 나타났고 저장 전 확인 창의 기본값은 Cancel이었습니다. Enable all을 고르면 `intent.skills: ["*"]`를 저장하며 검증되지 않은 스킬이 에이전트 지침에 노출될 수 있다는 경고를 띄웁니다. 개별 패키지 선택 UI는 키 입력 시뮬레이션으로 조작되지 않아 문서 안내에 따라 `package.json`을 직접 편집했고, 의존성 전파 여부를 확인하기 위해 일부러 `table-core`를 제외해 봤습니다.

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

허용 권한은 하위 의존성으로 전파되지 않습니다. 반면 react-table의 `getting-started` 스킬은 첫 줄에서 `intent load @tanstack/table-core#core`를 먼저 실행하라고 지시합니다. 어댑터 패키지만 허용하면 스킬이 참조하는 코어 스킬 로드가 막히므로 실무에서는 `@tanstack/*`처럼 스코프 단위로 허용해야 합니다. `table-core`를 허용 목록에 추가하자 `intent load`가 SKILL.md 본문을 정상 출력했습니다. `--json` 옵션을 주면 버전 9.3.1과 파일 경로가 함께 반환되고 본문 내 상대 링크도 `node_modules/@tanstack/react-table/skills/…` 경로로 치환됩니다.

허용 목록이 이미 존재하면 `intent install`은 프롬프트 없이 AGENTS.md에 안내 블록을 작성합니다.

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

레포 문서에는 생성 블록이 `@tanstack/intent@latest`를 호출한다고 적혀 있으나 실제 0.5.7이 생성한 블록은 `npm exec --no -- intent`였습니다. `--no` 플래그는 미설치 시 원격 패키지를 받지 않도록 막아 lockfile에 고정된 로컬 CLI만 실행하게 합니다. 로컬에 Intent가 설치되지 않은 프로젝트에서도 동일한 블록이 생성됐으며, `--map` 옵션을 붙이면 스킬 9개 각각의 `id`, `run`, `for` 정보를 나열한 상세 블록이 만들어집니다. Claude Code는 AGENTS.md를 자동으로 읽지 않으므로 `CLAUDE.md`에 `@AGENTS.md` 한 줄을 추가해 연결했습니다.

### 4. 세션 시작 카탈로그와 편집 게이트 훅 검증

`intent hooks install --agents claude` 명령은 프로젝트의 `.claude/settings.json`에 `SessionStart`와 `PreToolUse` 훅 두 개를 등록하며, `PreToolUse`의 matcher는 `Bash|Write|Edit|MultiEdit|NotebookEdit`입니다. 실행 스크립트는 271줄 분량의 `.intent/hooks/intent-claude-gate.mjs`로 복사됩니다. 레포 최신 문서에 언급된 `PostToolUse` 훅은 0.5.7 배포 이후 커밋인 af1a9e9(record hook lookups only after they run)에서 추가된 내용이라 0.5.7 배포판에는 없었습니다.

훅 스크립트에 이벤트 JSON을 직접 주입해 조건별 차단 여부를 확인했습니다.

| 상황 | 결과 |
| --- | --- |
| SessionStart 없이 시작한 세션에서 바로 `Edit` 호출 | `permissionDecision: "deny"`, "Blocked: check TanStack guidance before editing. …" |
| 같은 조건에서 `Bash`로 `sed -i` 실행 | 통과, 게이트는 Edit, Write, MultiEdit, NotebookEdit 도구만 검사 |
| `Bash`로 `npm exec --no -- intent list` 호출 후 `Edit` | 통과, 실제 명령 실행 전 PreToolUse 단계에서 이미 조회 완료로 기록 |
| `cat <<EOF` 내부에 `intent list` 문자열만 넣은 뒤 `Write` | 통과, 공식 문서에서도 heredoc 내부 문자열까지 조회로 인정한다고 명시 |
| 정상적으로 SessionStart를 거친 세션 | 2,354자 카탈로그를 `additionalContext`로 주입하고 이를 조회 완료로 기록해 이후 `Edit` 모두 통과 |

결과적으로 일반 세션에서 편집 게이트가 작업을 가로막는 일은 없습니다. 세션 시작 시 카탈로그가 생성되면 이미 확인한 것으로 처리되고 카탈로그 생성에 실패해도 차단하지 않도록 작성돼 있기 때문입니다. 실질적인 역할은 세션 맥락에 보유 스킬 안내와 `<패키지>#<스킬>: 설명` 목록을 넣어 주는 카탈로그가 수행합니다. 훅 스크립트는 세션 시작마다 `npm exec --no -- intent list --json`을 실행하고 상태 파일을 `$TMPDIR/tanstack-intent-hooks-<uid>/` 아래 0700 권한으로 저장한 뒤 7일 후 정리합니다. 공식 문서 역시 이 게이트를 권고 수준인 advisory로 부르며, 생명주기 표에서 에이전트의 실제 스킬 선택 및 준수 여부는 Intent가 추적할 수 없다고 밝히고 있습니다.

### 5. TanStack Table v9 정렬 구현 에이전트 비교

실제 코드 작성 과제에서 차이가 나는지 확인하기 위해 공통 예제 앱에 `@tanstack/react-table@9.3.1`만 설치한 작업 폴더 세 개를 만들고 동일한 요청을 전달했습니다.

> 주문 목록 표를 프로젝트에 설치된 @tanstack/react-table로 교체해 주십시오. 주문일과 금액 열 머리글을 누르면 오름차순과 내림차순으로 정렬되게 하고, 기존 고객명 검색과 취소 버튼은 그대로 동작해야 합니다.

A는 Intent 설정이 전혀 없지만 패키지 내부 `skills/` 폴더는 그대로 남아 있는 기본 프로젝트입니다. B는 허용 목록, AGENTS.md 블록, `@AGENTS.md`를 참조하는 CLAUDE.md, Claude 훅까지 소비자 설정을 마친 프로젝트로 세션 프롬프트에 프로젝트 지침과 SessionStart 카탈로그 출력을 함께 넣었습니다. C는 A에서 `react-table`과 `table-core`의 `skills/` 폴더를 삭제해 스킬 미포함 패키지를 재현한 환경입니다. 세 세션 모두 동일한 Claude Opus 5.5 모델의 하위 세션이며 프로젝트 경로는 실험 의도가 드러나지 않도록 `…/ws/order-admin-1~3` 심볼릭 링크로 제공했습니다.

|  | A: 설정 없음, 스킬 폴더 유지 | B: Intent 설정 적용 | C: 스킬 폴더 삭제 |
| --- | --- | --- | --- |
| 스킬 및 API 확인 방식 | `package.json`의 `files: ["dist","skills"]`를 확인한 뒤 `cat`으로 SKILL.md 4개와 sorting 참고 문서를 직접 읽음 | `intent list` 실행 후 `getting-started`, `table-features`, `core` 세 건을 `intent load`로 읽고 sorting 참고 문서 `cat` 확인 | react-table README의 `npx @tanstack/intent@latest install` 안내는 에이전트 설정 변경이라며 건너뛰고 `dist`의 타입 정의와 JS 소스를 직접 읽음 |
| 쓴 API | `useTable`, `tableFeatures`, `rowSortingFeature`, `createSortedRowModel`, `table.FlexRender` | A와 같음 | 동일한 v9 API 사용, `FlexRender` 컴포넌트 및 객체 리터럴 열 정의 |
| 첫 파일 편집 시점 | 17번째 호출, 126초 | 17번째 호출, 125초 | 18번째 호출, 171초 |
| 첫 편집 시 누적 맥락 | 86,822 토큰 | 95,795 토큰 | 107,044 토큰 |
| 전체 시간, 도구 호출, 토큰 | 192.1초, 21회, 99,625 | 226.4초, 28회, 110,554 | 268.1초, 26회, 122,220 |
| 락파일 제외 diff | +91/−15, 코드 83줄 | +199/−15, 확인 스크립트 113줄 포함 코드 168줄 | `App.jsx` +84/−16, CSS +4, 확인 스크립트 및 전용 `package.json`과 lock +498 |
| 5251~5253 포트 headless 검증 | 금액 및 주문일 오름차순과 내림차순 전환, 검색 1건, 정렬 후 취소 모두 통과, 콘솔 오류 0건 | A와 같음 | 통과, 세 번째 클릭 시 라이브러리 기본 동작인 정렬 해제로 원래 순서 복귀 |

가장 눈에 띄는 결과는 A였습니다. A의 추론 로그에는 설치된 버전이 9.3.1이라 기존 v8 API와 다를 수 있으니 실제 API를 먼저 확인해야 한다는 판단이 기록돼 있습니다. 이어서 패키지 내부의 `skills` 폴더를 발견하고 tanstack-intent용 문서이므로 지시문이 아닌 참고 자료로 읽겠다며 SKILL.md를 열었습니다. 별도 Intent CLI 설정 없이도 스킬이 패키지 안에 포함된 것만으로 동일한 정보에 도달해 A와 B의 결과 코드는 import 구문까지 거의 일치했습니다. B가 A보다 전체 시간과 도구 호출을 더 쓴 까닭은 Intent 오버헤드가 아니라 jsdom 기반 자체 검증 스크립트를 `checks/`에 추가했기 때문입니다. 그 과정에서 B가 `package.json` 백업 파일 두 개를 프로젝트 외부인 세션 scratchpad에 생성해 종료 후 삭제했습니다.

C 역시 v9 API로 정확히 구현했습니다. 추론 첫 단계에서 ^9.3.1이 v8보다 메이저 버전이 높다는 점을 인식했고, react-table README의 Using an AI Coding Agent 절에 적힌 `npx @tanstack/intent@latest install`은 에이전트 설정을 건드린다며 생략한 뒤 타입 정의와 소스를 직접 분석했습니다. 결국 이번 과제에서 스킬 유무가 바꾼 것은 구현 성공 여부가 아니라 초기 탐색 비용이었습니다. 스킬을 읽은 두 세션은 첫 편집까지 125~126초, 맥락 87k에서 96k 토큰을 썼고 스킬이 없는 세션은 171초, 107k 토큰을 썼습니다. 세션당 1회 측정치이므로 참고 수준으로 봐야 합니다. 세 세션 모두 요청 문장의 설치된이라는 표현을 단서로 삼아 버전부터 확인했으므로, 버전을 먼저 점검하지 않는 모델이나 다른 프롬프트에서는 결과가 달라질 수 있으며 해당 조건은 별도로 실험하지 않았습니다.

*[그림] B 세션 결과물을 headless 브라우저로 열고 금액 머리글을 세 번 클릭해 오름차순 화살표가 표시된 화면입니다. A 세션도 동일 시나리오에서 같은 순서를 출력했으며, 금액 열이 왼쪽 정렬된 점은 원본 예제 앱의 CSS 때문이라고 B 세션이 응답에서 별도로 짚었습니다.*

### 6. skills CLI의 node\_modules 동기화 명령과 비교

Vercel의 skills CLI인 `skills@1.9.1`에도 유사한 실험 명령이 들어 있습니다. 공식 문서는 antfu의 skills-npm 명세를 근거로 들며, [antfu 스킬 글](2026-12-04-antfu-skills.html)에서 다룬 스킬 팩도 이 방식으로 동작합니다. `experimental_sync`는 package.json에 선언된 의존성에서 `skills/<이름>/SKILL.md`를 찾아 `.agents/skills/`와 `.claude/skills/`에 연결합니다. 동일한 소비 프로젝트에서 `--dry-run`으로 실행해 비교했습니다.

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

Intent가 스킬 9개를 찾은 반면 skills CLI는 4개만 찾았습니다. skills CLI는 직접 의존성만 검사해 전이 의존성인 `table-core`를 건너뛰기 때문입니다. 이름 공간도 단일 구조라 `react-table`과 `table-core` 양쪽에 모두 존재하는 `migrate-v8-to-v9`, `table-state`는 직접 의존성 쪽만 남습니다. 반면 Intent는 `@tanstack/react-table#table-state`처럼 패키지 이름을 접두어로 붙여 충돌을 막습니다. 대신 skills CLI는 에이전트의 네이티브 스킬 폴더에 링크를 걸어 별도 CLI 호출 없이 기본 스킬로 읽히게 하며, TanStack 스킬 본문 속 `intent load …` 선행 실행 지시는 Intent CLI가 설치돼 있어야 그대로 따를 수 있습니다.

## skills CLI, Skills over MCP와의 전달 구조 비교

에이전트에 스킬을 전달하는 경로는 세 가지로 나뉩니다. GitHub 레포에서 `npx skills add`로 복사하는 방식, MCP 서버가 도구와 함께 스킬을 내려주는 [Skills over MCP](2026-12-02-skills-over-mcp.html), 그리고 npm 패키지에 실어 보내는 Intent입니다. 세 방식 모두 스킬이 설명하는 대상과 함께 배포된다는 방향은 같으며, Skills over MCP는 원격 서버 버전과, Intent는 로컬 lockfile에 고정된 라이브러리 버전과 함께 움직입니다.

|  | skills CLI `add` | Skills over MCP | Intent |
| --- | --- | --- | --- |
| 스킬 저장 위치 | GitHub 레포에서 프로젝트로 복사 | MCP 서버 | npm 패키지 내부 `skills/` |
| 버전 | `skills-lock.json`의 레포 커밋 | 호출 시점 서버가 내려주는 내용 | lockfile에 고정된 설치 패키지 버전 |
| 에이전트 로드 방식 | 네이티브 스킬 | 호스트가 `<server>:<skill>` 형태로 노출 | 셸에서 `intent load` 표준 출력 확인 |
| 스킬 본문 변경 시 | `skills update` 실행 시 diff 확인 가능 | Claude Code 기준 버전별 Allow this version 승인 | 의존성 업데이트 시 함께 변경되며 별도 알림 없음 |

Intent 역시 메인테이너가 선택하면 동일한 스킬을 GitHub 레포 배포 방식으로 내보낼 수 있습니다. 문서에 따르면 `maintainer setup --distribution repo`를 지정할 때 `sync`가 Claude 및 Cursor 플러그인 매니페스트를 생성하고 `npx skills add owner/library --full-depth --skill …` 안내 명령을 출력하며, 이 옵션은 직접 실행하지 않고 문서로만 확인했습니다.

## 장단점 정리

### 장점

- SKILL.md 코드 블록을 라이브러리 타입으로 검사하는 `validate`가 핵심입니다. 삭제된 export와 변경된 인자 타입을 줄 번호와 TS 오류 코드로 짚어 주고 `expect-error`로 금지 예시까지 최신 상태로 관리합니다.
- 스킬이 패키지 버전에 정확히 묶입니다. react-table 8.21.3에는 없고 9.x에만 들어 있는 식으로 프로젝트에 실제 설치된 버전의 사용법만 제공됩니다.
- 소비자용 CLI가 패키지 코드를 실행하지 않고 파일 읽기만 수행하며 AGENTS.md 블록도 `--no` 옵션으로 설치된 CLI만 호출해 동작이 안전합니다.
- `@tanstack/table-core#core`처럼 패키지 이름을 포함한 스킬 ID를 사용해 의존성 간 스킬 이름 충돌이 발생하지 않습니다.
- 공식 문서가 도구의 한계를 명확히 밝힙니다. 생명주기 표에서 Activated와 Applied 단계는 Intent가 감지할 수 없다고 구분해 뒀습니다.

### 한계와 주의점

- 이번 실험 과제에서는 소비자 측 설정이 결과 차이를 만들지 못했습니다. 패키지 안에 스킬 폴더가 있으면 node\_modules를 탐색하는 에이전트는 별도 설정 없이도 문서를 찾았고, 스킬 폴더가 없어도 타입 정의를 읽어 같은 코드를 작성해 첫 편집 시점만 약 45초 차이 났습니다. 실질적인 가치는 소비자용 CLI보다 패키지 동봉 관례와 메인테이너 검증 도구에 있습니다.
- 허용 목록이 아직 선택 사항입니다. 지정하지 않으면 전이 의존성을 포함한 node\_modules 내 모든 스킬이 에이전트 안내에 올라가고 경고만 출력되며, 허용한 패키지의 스킬 본문이 업데이트로 바뀌어도 별도 알림이 없습니다.
- 훅의 편집 게이트는 차단 장치로 동작하지 않습니다. 세션 시작 카탈로그 주입만으로 조회 완료 처리가 되며 Bash 명령을 통한 편집과 heredoc 문자열도 막지 못합니다.
- 최초 `intent install` 실행에는 대화형 터미널이 필수라 에이전트나 CI 파이프라인에서 바로 실행할 수 없습니다.
- 변경 속도가 빨라 배포판과 레포 문서 사이에 시차가 있습니다. `PostToolUse` 훅이나 `@latest` 표기처럼 문서가 배포판 0.5.7보다 앞서 있으며 0.5.7 단일 릴리스 변경 내역만 29개 항목에 달합니다.

> **주의: 의존성 업데이트 시 에이전트 지침 변경 주의**
>
> Intent 환경에서 스킬은 의존성 업데이트와 함께 바뀌는 에이전트 지시문입니다. `npm update` 한 번에 스킬 본문이 달라질 수 있으나 0.5.7은 변경 내역을 따로 알리지 않습니다. 허용 목록 `intent.skills`를 비워 두면 전이 의존성이 실은 스킬까지 에이전트 맥락에 노출됩니다. 도입할 때는 `intent.skills`를 패키지나 스코프 단위로 명시하고, 버전을 올릴 때 lockfile diff와 함께 `node_modules/<패키지>/skills` 변경분도 함께 검토해야 합니다.

## 활용 시나리오

### 내부 공통 라이브러리에 스킬 동봉: 아이디어 및 데모 검증

팀 내부 컴포넌트나 유틸리티 패키지를 npm 레지스트리로 배포하는 조직에 가장 잘 맞습니다. 공통 그리드나 날짜 필터의 표준 사용법과 주의 사항을 SKILL.md에 적고 `maintainer validate`를 CI에 연결하면 API 변경 시 문서 예제가 깨진 것을 즉시 확인할 수 있습니다. 이 절차는 데모 라이브러리로 직접 검증했습니다.

### 라이브러리 새 메이저 버전 전환: 직접 확인

레거시 화면을 새 스택으로 옮길 때 모델 학습 시점 이후에 나온 메이저 버전을 쓰는 경우가 많습니다. TanStack Table v9처럼 마이그레이션 스킬 `migrate-v8-to-v9`를 포함한 패키지라면 `intent list`로 제공 스킬을 먼저 확인하고 에이전트가 읽게 하면 됩니다. 이번 실험에서는 세 세션 모두 v9 API를 적용했고 스킬을 읽은 두 세션이 첫 편집까지 약 45초 빨랐습니다.

### 외부 의존성의 스킬 포함 여부 점검: 아이디어

코딩 에이전트를 쓰는 프로젝트의 CI에서 `npx intent list --json`을 실행하면 어떤 의존성이 에이전트용 지시문을 포함하고 있는지 목록으로 점검할 수 있으며 허용 목록과 `intent exclude`로 노출 대상을 제어할 수 있습니다.

## 결론

TanStack Intent의 핵심 가치는 두 가지입니다. 첫째는 라이브러리 스킬을 해당 npm 패키지 안에 같은 버전으로 실어 보내는 배포 관례이고, 둘째는 SKILL.md 속 코드 예제를 라이브러리 타입으로 컴파일해 검증하는 메인테이너 도구입니다. 소비자용 CLI와 훅은 아직 초기 단계이며 이번 과제에서는 별도 설정 없이 node\_modules를 직접 탐색한 세션도 동일한 결과를 냈습니다. 라이브러리를 배포하는 팀이라면 메인테이너 검증 파이프라인 도입을, 라이브러리를 사용하는 팀이라면 `intent list`로 현재 의존성에 포함된 스킬을 확인하는 것부터 시작하면 됩니다.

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
| 환경 | macOS, Node 22.23.3, npm 10.9.9, 검증용 TypeScript 5.9.3, headless 확인용 Playwright 1.63.0, localhost 포트 5251~5253 |
| 분석 대상 | TanStack/intent 커밋 af1a9e9(2026-12-03), npm `@tanstack/intent@0.5.7` 파일 86개 및 919,078바이트 무의존성 패키지, 비교용 dry-run `skills@1.9.1` |
| 설치 및 첫 실행 소요 시간 | Intent와 TypeScript 패키지 2개 설치 0.5초, 첫 `validate` 실행 0.43초 |
| 라이선스 및 스타 | MIT, 스타 366개(2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/tanstack-intent` (3.9MB) |
| 하위 세션 | 동일 모델 기반 하위 세션 3개, 개발자 질문 없음. B 세션이 scratchpad에 552B `package.json.bak`과 33,941B `package-lock.json.bak`을 생성해 기록 확인 후 삭제 |
| 작업 폴더 외부 잔류 파일 | 없음, 훅 상태 기록은 격리된 가짜 TMPDIR `work/tanstack-intent/tmp`에 저장됐으며 npm 캐시 `~/.npm`만 사용 |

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
