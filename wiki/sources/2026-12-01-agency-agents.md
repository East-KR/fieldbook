---
name: 2026-12-01-agency-agents
description: "원문 글: agency-agents, 페르소나 하나로 달라질까. 프론트엔드, 디자인, 마케팅 등 18개 분야의 전문가 역할 283개를 마크다운 파일로 정리한 모음입니다. Claude Code에는 서브에이전트 파일로 복사하고 다른 에이전트에는 형식을 변환해 넣습니다."
metadata:
  type: "article"
  title: "agency-agents, 페르소나 하나로 달라질까"
  date: "2026-12-01"
  repo: "msitarzewski/agency-agents"
  tags: ["AI×FE", "서브에이전트", "에이전트 스킬", "접근성"]
  reading_minutes: 24
  byline: "github.com/msitarzewski/agency-agents 읽는 데 24분 릴리스 없음, 커밋 8ae6164 (2026-11-08)"
  human_page: "../../site/2026-12-01-agency-agents.html"
---

# agency-agents, 페르소나 하나로 달라질까

프론트엔드, 디자인, 마케팅 등 18개 분야의 전문가 역할 283개를 마크다운 파일로 정리한 모음입니다. Claude Code에는 서브에이전트 파일로 복사하고 다른 에이전트에는 형식을 변환해 넣습니다.

## 요약

프론트엔드, 디자인, 마케팅 등 18개 분야의 전문가 역할 283개를 마크다운 파일로 정리해 여러 코딩 에이전트 형식으로 변환하는 페르소나 모음입니다.

**판정: 소수 역할 선별 설치 및 권한 제한 권장** 단일 마크다운과 오프라인 복사 스크립트로 구성되어 필요한 역할 한두 개를 프로젝트 폴더에 두고 다듬기 좋습니다. 다만 React 정렬 표 1회 대조 실험에서 핵심 구조와 접근성은 페르소나 미적용 쪽과 같았고 부가 기능과 토큰 소모만 늘었으며, 설치 후 `tools` 권한을 직접 좁혀야 합니다.

### 페르소나 적용 유무 블라인드 대조 절차 (1회)

1. **예제 두 벌 복제**: 정렬 없는 회원 표 React 프로젝트를 `app-a`와 `app-b`로 똑같이 복사했습니다.
2. **단일 역할 파일 설치**: `app-b`에만 Frontend Developer 마크다운을 설치해 세션이 읽고 따르게 했습니다.
3. **동일 과제 부여**: 같은 모델의 새 하위 세션 두 개에 접근성 있는 정렬 표와 빈 상태 구현을 지시했습니다.
4. **자동 동작 및 접근성 검증**: Playwright로 각각 27개 동작 항목을 점검하고 axe-core 4.14.0 감사를 실행했습니다.
5. **부가 기능과 비용 비교**: 핵심 마크업은 일치했고 페르소나 쪽에 행 머리글, 스크롤 상자, 지우기 버튼이 추가되었습니다.

### 역할 마크다운 한 장이 프런트엔드 코드 품질을 실제로 바꾸는지 검증했습니다

agency-agents는 프론트엔드 개발자, UI 디자이너부터 커뮤니티 담당자까지 직무별 성격과 작업 규칙, 성공 기준을 마크다운으로 모아 둔 저장소입니다. 2026-12-01 기준 GitHub 스타는 172,418개이며 Claude Code 서브에이전트나 타 도구 스킬 형식으로 변환해 사용합니다.

FE 실무 관점에서 역할 파일을 붙였을 때 화면 코드의 시맨틱 구조와 접근성이 실제로 개선되는지, 그리고 Claude Code 기본 서브에이전트나 기존 스킬과 어디가 겹치는지를 중점적으로 확인했습니다.

- 283 개: 18개 분야 전체 역할 파일 수, README 표기는 230+
- 14 KB: 개별 역할 마크다운 크기 중간값
- 4.1 MB: 전체 마크다운 합산 용량, 약 7만 7천 줄

### 빌드 코드 없이 정형 마크다운과 bash 변환 스크립트로만 구성됩니다

저장소에는 `package.json`이나 빌드 단계가 없고 18개 분야 폴더와 `scripts/` 아래의 설치 및 변환 스크립트만 들어 있습니다. 각 파일은 YAML 머리말과 고정된 본문 절 구조를 반복합니다.

1. **YAML 머리말**: `name`, `description`, `color`, `emoji`는 283개 모두 포함하며 `tools`는 17개만 선언되어 있습니다.
2. **정체성과 핵심 임무**: Your Identity & Memory와 Core Mission 절로 담당 역할을 정의합니다.
3. **필수 규칙과 절차**: Critical Rules You Must Follow, Workflow Process, Communication Style이 이어집니다.
4. **예시 산출물과 지표**: Technical Deliverables 코드 예시와 Success Metrics로 마무리됩니다.

검증에 사용한 Frontend Developer 파일은 11,040바이트(256줄) 분량으로 WCAG 2.1 AA, 시맨틱 HTML, ARIA, 키보드 내비게이션, TypeScript, 테스트 작성을 요구합니다.

다만 본문 예시는 네이티브 `<table>` 대신 div에 `role="table"`과 가상 스크롤을 결합한 코드이며, 첫 번째 임무도 에디터 확장과 WebSocket 브리지를 다루고 있어 일반 웹 앱 화면과는 초점이 어긋나 있습니다.

### 설치 스크립트는 오프라인 복사만 수행하지만 기본 경로가 홈 폴더입니다

1,801줄 분량의 `install.sh`와 `convert.sh`, `lib.sh`를 전수 확인한 결과 `curl`, `wget`, `npm`, `sudo`, 외부 URL 호출은 0건이었고 파일 복사와 마크다운 변환만 수행했습니다.

실제 `~/.claude`를 건드리지 않도록 모든 실행은 `env -i`와 가짜 HOME으로 격리해 프로젝트 내부 경로만 지정했습니다.

**인자 없이 기본 실행 시 (코드 확인)**

- 감지된 모든 에이전트 도구에 283개 전체 설치
- Claude Code는 `~/.claude/agents/`, Codex는 `~/.codex/agents/`에 기록
- Hermes는 플러그인 복사 후 활성화까지 수행
- `--no-interactive` 지정 시 확인 질문 생략

**이번 격리 설치 실행**

- `--agent`로 Frontend Developer 1개만 선택
- `--path`로 예제 프로젝트 내부 `.claude/agents` 지정
- 4.05초 만에 원본과 바이트가 일치하는 파일 1개 복사
- 가짜 HOME 디렉터리에 생성된 파일 0개

Antigravity 등 타 도구 대상으로 변환하면 동일한 본문이 `SKILL.md` 형식으로 출력되며 283개 변환에 6.6초가 걸렸습니다. 다만 검사 스크립트나 참조 문서를 동반하는 전용 스킬과 달리 텍스트 지침만 변환됩니다.

### 동일한 회원 정렬 표 과제를 페르소나 유무만 달리해 실행했습니다

React 19.3.1과 Vite 8.3.8 기반의 회원 8명 목록 프로젝트를 `app-a`와 `app-b` 두 벌로 복제하고 `app-b`에만 역할 파일을 설치했습니다. 두 앱 모두 사내 공통 Button과 Input 컴포넌트를 포함합니다.

구현은 Claude Opus 5.5의 독립된 새 하위 세션 두 개에 맡겼습니다. 과제 지시문과 격리 제약은 동일하게 주고 페르소나 쪽에만 역할 마크다운을 먼저 읽고 시스템 프롬프트로 따르라는 한 문장을 추가했습니다.

*[그림] 가입일 내림차순 정렬 화면 비교입니다. 왼쪽은 미적용, 오른쪽은 Frontend Developer 적용 결과이며 외형 차이는 정렬 아이콘뿐입니다.*

실험 제약으로 각 조건은 1회씩만 실행했고, 실제 서브에이전트 슬롯 대신 세션 내 파일 읽기 방식을 썼으며, 과제 문장 자체에 키보드와 스크린리더 요구가 포함되어 있었습니다.

### 핵심 시맨틱 구조는 완전히 일치했고 부가 기능과 토큰 비용만 늘었습니다

두 세션 모두 추가 의존성 없이 `DataTable.jsx`를 새로 작성했고 정렬 로직과 접근성 마크업 선택이 일치했습니다. 등급 열의 `GRADE_RANK` 객체는 변수명과 매핑 순서까지 같았습니다.

**양쪽 세션이 동일하게 구현한 요소**

- 네이티브 `<table>`과 화면 숨김 `<caption>`
- `<th scope="col">` 내부 `<button>`과 활성 열 `aria-sort`
- 정렬 전환 시 `role="status"` 라이브 영역 안내
- 한글 정렬용 `Intl.Collator` `numeric: true` 옵션
- 빈 상태에서 머리글 유지 및 `colSpan` 안내 셀 표시

**페르소나 세션에만 추가된 요소**

- `role="region"`과 `tabIndex={0}` 스크롤 래퍼
- 이름 열 행 머리글 전환용 `rowHeader` 옵션
- 빈 상태의 검색어 지우기 버튼과 포커스 복귀
- SVG 정렬 아이콘과 JSDoc 타입 주석
- README 공통 컴포넌트 목록 갱신

- 150 대 217 줄: 추가된 코드 줄 수, 미적용 대 페르소나, 1회
- 142.8 대 212.9 초: 하위 세션 소요 시간, 도구 호출은 양쪽 9회, 1회
- 63,503 대 74,887 토큰: 세션 보고 토큰 사용량, 11KB 파일 읽기 포함, 1회

페르소나 쪽은 추가 줄 수가 45%, 실행 시간이 49%, 토큰이 18% 더 들었습니다. 프로덕션 빌드 JS 크기는 gzip 기준 70.29 kB 대 70.59 kB로 차이가 미미했습니다.

### Playwright 27개 항목과 axe 감사는 동률이고 Tab 정거장 수에서 갈렸습니다

두 앱을 로컬 포트에 띄우고 Playwright headless Chromium으로 4개 열 양방향 정렬, 키보드 Enter와 Space 조작, 빈 상태 전환까지 27개 항목을 검증한 뒤 axe-core 4.14.0을 실행했습니다.

양쪽 모두 27개 항목을 통과했고 초기 화면과 빈 상태 모두 axe 위반 0건을 기록했습니다.

*[그림] Tab 키로 이름 머리글에 도달해 Enter와 Space를 차례로 누른 화면입니다. 포커스 링 스타일은 양쪽이 같습니다.*

*[그림] 없는회원을 검색한 빈 상태입니다. 오른쪽 페르소나 쪽에만 검색어 지우기 버튼이 렌더링됩니다.*

실제 사용성 차이는 두 가지였습니다. 페르소나 쪽의 스크롤 래퍼는 가로 넘침이 없는 화면에서도 항상 Tab 포커스를 한 번 더 잡았고, 반면 빈 상태의 검색어 지우기 버튼은 클릭 즉시 전체 목록을 복원하고 검색창으로 포커스를 돌려보냈습니다.

### 부적절한 가상 스크롤 예시는 모델이 걸러냈고 권한 제한 부재는 직접 메워야 합니다

하위 세션은 회원이 8명뿐인 표에 가상 스크롤을 넣으면 스크린리더 탐색만 해친다며 역할 파일의 `div` 기반 예시를 스스로 배제했습니다. TypeScript 전환과 테스트 러너 추가 요구도 기존 프로젝트 여건에 맞춰 생략했습니다.

결국 모델이 이미 아는 일반론 페르소나는 핵심 설계를 바꾸지 못하므로 사내 컴포넌트 규격처럼 모델이 모르는 프로젝트 고유 정보를 적는 편이 효과적입니다.

- 17 / 283 개: 머리말에 허용 `tools` 목록을 명시한 파일 비율
- 68,864 바이트: 283개 전체 설치 시 이름과 설명 메타데이터 크기
- 16,412 바이트: engineering 분야 66개만 설치했을 때의 크기

권한 설정도 확인해야 합니다. 본문에 읽기 전용이라 적힌 Codebase Onboarding Engineer도 머리말에 `tools` 필드가 비어 있어 Claude Code 문서 기준으로는 상위 세션의 쓰기 도구를 그대로 상속받습니다.

### 검증 결과

**된 것**

- 양쪽 모두 네이티브 `<table>`과 `aria-sort` 표준 구조를 선택함
- Playwright 동작 27항목과 axe-core 위반 0건을 동일하게 통과함
- 페르소나 세션도 8행 표에 불필요한 가상 스크롤 예시를 배제함
- 단일 역할 프로젝트 설치가 4.05초에 끝나고 가짜 HOME 오염이 없음

**안 된 것과 아쉬운 점**

- 핵심 구조 차이 없이 코드 줄 수 45%, 시간 49%, 토큰 18%가 더 소모됨
- 불필요한 스크롤 래퍼로 인해 키보드 Tab 이동 단계가 1회 늘어남
- 파일 내 TypeScript 및 단위 테스트 요구는 기존 환경과 맞지 않아 생략됨

### 적합한 상황

**적합한 경우**

- 필요한 역할 1~2개만 프로젝트 `.claude/agents/`에 공유할 때
- 동일 역할 원문을 여러 코딩 에이전트 형식으로 변환해 쓸 때
- 필요한 규칙 몇 줄만 발췌해 `CLAUDE.md`나 `AGENTS.md`에 옮길 때, 아이디어

**맞지 않는 경우**

- 일반론 페르소나 추가만으로 FE 코드 품질 향상을 기대할 때
- 283개 전체를 전역 설치해 에이전트 목록 68,864바이트가 비대해질 때

### 활용 시나리오

- **필요한 역할만 프로젝트 저장소에 공유할 때** [직접 확인]: `install.sh`로 역할 한두 개만 `.claude/agents`에 복사해 팀 전체가 같은 정의를 씁니다. 복사 후 머리말의 `tools` 권한은 직접 좁혀야 합니다.
- **팀 지침 파일 작성을 위한 체크리스트 원료로 쓸 때** [아이디어]: 파일 전체를 붙이는 대신 필요한 규칙 몇 줄만 `CLAUDE.md`로 옮기면 토큰 부담이 줄어듭니다. 모델이 이미 아는 일반론보다 팀 고유 규칙을 보태야 효과적입니다.
- **신규 화면의 접근성 리뷰 서브에이전트를 구성할 때** [아이디어]: Accessibility Auditor의 허용 도구를 읽기 전용으로 잠그고 axe 자동 검사를 결합하는 구성입니다. 리뷰 전용 역할은 이번에 직접 실행하지 않았습니다.
- **레거시 화면 코드를 파악할 읽기 전용 분석기가 필요할 때** [아이디어]: Codebase Onboarding Engineer로 레거시 구조를 요약하게 할 수 있으나 기본 상태에 쓰기 도구가 열려 있으므로 `tools` 제한이 필수입니다.
- **사내 프롬프트나 스킬의 실효성을 정량 비교할 때** [직접 확인]: 독립된 두 하위 세션에 동일 과제를 주고 한쪽에만 지침을 넣은 뒤 diff 줄 수와 axe 결과를 대조하는 절차를 그대로 재사용할 수 있습니다.

### 설치 전 확인 사항

- [중간] `install.sh`를 옵션 없이 실행하면 감지된 모든 도구의 홈 폴더(`~/.claude/agents/` 등)에 283개를 복사하고 Hermes 플러그인을 활성화합니다.
- [중간] `tools` 필드가 선언된 파일이 17개뿐이어서 나머지는 모든 도구를 상속받으므로 설치 후 허용 도구를 직접 제한해야 합니다.

### 시작 명령

전체 설치 대신 목록을 먼저 확인하고 필요한 역할 한두 개만 프로젝트 경로에 복사합니다.

```
git clone --depth 1 https://github.com/msitarzewski/agency-agents
cd agency-agents
./scripts/install.sh --list teams          # 분야별 개수만 보기
./scripts/install.sh --tool claude-code --agent frontend-developer \
    --path /path/to/project/.claude/agents --no-interactive --dry-run   # 계획 확인 뒤 --dry-run 빼고 실행
```

## 세 줄 요약

- 역할 하나를 마크다운 파일 하나에 적은 페르소나 모음으로, 18개 분야에 283개 파일이 있고 크기 중간값은 14KB입니다. Claude Code에는 `.claude/agents/`에 복사하며 Cursor, Codex, Antigravity에는 `convert.sh`로 변환해 넣습니다. 설치 스크립트는 네트워크 호출 없이 파일만 복사하지만 기본 대상이 홈 폴더입니다.
- 동일 모델의 새 세션 두 개에 접근성 있는 정렬 표와 빈 상태 구현 과제를 주고 한쪽에만 Frontend Developer 파일을 적용했습니다. 양쪽 모두 네이티브 `<table>`과 머리글 안 `<button>`, `aria-sort`, 정렬 안내 live 영역을 선택해 headless 검증 27항목과 axe 검사(위반 0건)를 통과했습니다. 페르소나 적용 쪽은 행 머리글, 스크롤 영역, 빈 상태의 검색어 지우기 버튼이 추가되어 코드가 150줄 대 217줄로 45% 늘었으며, 파일 속 예시인 가상 스크롤은 넣지 않았습니다.
- 기본 접근성 규칙을 이미 아는 모델에 일반론 페르소나를 붙였을 때의 차이는 부가 기능 추가에 그쳤습니다. 283개 중 허용 도구를 제한한 파일이 17개뿐이므로 필요한 역할 한두 개만 프로젝트 범위로 설치하고 `tools` 필드를 직접 좁혀 써야 안전합니다.

코딩 에이전트에 시니어 프론트엔드 개발자 역할을 부여하면 결과물 품질이 달라지는지 검증했습니다. agency-agents는 프론트엔드 개발자, UI 디자이너, 접근성 감사자부터 커뮤니티 담당자까지 역할별 성격과 규칙, 작업 순서, 성공 기준을 마크다운으로 모아 둔 저장소입니다. 2026-12-01 기준 GitHub 스타는 172,418개이며 README의 첫 예시도 Frontend Developer 모드를 켜서 React 컴포넌트를 작성하는 프롬프트입니다.

FE 개발자 관점에서 확인할 핵심은 역할 파일 한 장이 생성 코드의 접근성과 구조를 실제로 바꾸는지 여부였습니다. 아울러 Claude Code의 기본 서브에이전트인 Explore, Plan 및 기존 스킬들과 역할이 겹치는 지점도 함께 대조했습니다.

먼저 저장소 구조와 설치 스크립트를 점검한 뒤 Frontend Developer 파일 하나만 예제 프로젝트에 설치했습니다. 이어서 동일한 표 컴포넌트 과제를 페르소나 미적용 세션과 적용 세션에 각각 실행해 headless 브라우저와 axe로 결과를 비교했습니다.

## 빌드 코드 없이 역할별 마크다운 283개와 변환 스크립트로 구성

저장소에는 package.json이나 빌드 설정이 없습니다. 분야별 폴더 18개에 에이전트 마크다운이 들어 있고 `scripts/`에 설치와 변환용 bash 스크립트가 있습니다. 분야 목록은 `divisions.json`이 정의하며 플레이북을 담은 `strategy/`, 변환 산출물 폴더인 `integrations/`, `examples/`는 분야 수에서 제외됩니다.

각 파일은 YAML 머리말과 본문으로 구성됩니다. 283개 파일 모두 머리말에 `name`, `description`, `color`, `emoji`가 있고 한 줄 성격을 적는 `vibe`도 대부분 포함합니다. 반면 Claude Code 서브에이전트의 권한을 제한하는 `tools` 필드는 17개 파일에만 있고 `model` 필드는 0개입니다. 본문은 대부분 동일한 양식이라 Your Identity & Memory, Core Mission, Critical Rules You Must Follow, Technical Deliverables, Workflow Process, Communication Style, Success Metrics 절이 반복됩니다.

*[그림] 동일한 과제를 왼쪽의 페르소나 미적용과 오른쪽의 Frontend Developer 페르소나 적용으로 구현해 가입일 내림차순으로 정렬한 화면입니다. 외형 차이는 정렬 아이콘 모양뿐이며 두 앱을 포트 5631과 5632에 띄워 headless Chromium으로 캡처했습니다.*

비교에 사용한 `engineering/engineering-frontend-developer.md`는 11,040바이트, 256줄 분량입니다. 본문 규칙은 WCAG 2.1 AA, 시맨틱 HTML과 ARIA, 키보드와 스크린리더 지원, Core Web Vitals, TypeScript, 높은 커버리지의 단위 및 통합 테스트 등 보편적인 권장 사항을 나열합니다. 반면 예시 코드는 `<table>` 대신 `div`에 `role="table"`을 붙이고 `@tanstack/react-virtual`로 가상 스크롤을 구현한 `DataTable`이며, 핵심 임무 첫 항목도 에디터 확장과 WebSocket/RPC 브리지의 150ms 왕복을 다루는 Editor Integration Engineering이라 일반 웹 화면 작업과는 거리가 있습니다.

## 격리 설치와 대조 실험 검증

Apple M5 Pro 맥에서 Node 22.23.3으로 검증했습니다. 7.5MB 클론(커밋 8ae6164)은 `repos/agency-agents`에 두고 모든 작업은 `work/agency-agents` 안에서 실행했습니다. 실제 `~/.claude`는 건드리지 않도록 모든 스크립트를 `env -i`와 가짜 HOME 폴더 `work/agency-agents/home`으로 감싸 실행했습니다.

### 네트워크 호출 없는 파일 복사 스크립트와 홈 폴더 기본 경로

실행 전 1,801줄 분량의 `scripts/install.sh`와 954줄 `convert.sh`, 223줄 `lib.sh`를 검토했습니다. 주석을 제외하고 `curl`, `wget`, `git clone`, `npm`, `pip`, `brew`, `sudo`, 외부 URL 호출이 모두 0건이며 파일 복사와 텍스트 형식 변환만 수행합니다.

주의할 점은 기본 설치 경로가 홈 폴더라는 것입니다. Claude Code는 `~/.claude/agents/`, Copilot은 `~/.github/agents/`와 `~/.copilot/agents/`, Codex는 `~/.codex/agents/`에 복사하며 Hermes는 `~/.hermes/plugins/`에 플러그인을 넣고 활성화까지 수행합니다. `~/.cursor`나 `~/.codex` 폴더 유무로 도구를 자동 감지하므로 인자 없이 실행하면 감지된 모든 도구에 전체 분야가 설치되고, `--no-interactive`를 붙이면 확인 프롬프트도 생략됩니다. 프로젝트 단위 설치에는 `--dry-run`, `--list`, `--agent`, `--division`, `--path` 옵션을 조합해 범위를 제한해야 합니다. README에 적힌 데스크톱 앱과 `brew install --cask` 경로는 실행하지 않았습니다.

### 18개 분야 283개 역할 파일 분포 확인

`--list` 옵션은 파일을 쓰지 않고 분야별 에이전트 목록만 출력합니다.

```
cd ~/Desktop/Dev/OSS/repos/agency-agents
env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/install.sh --list teams
```

*실행 결과*

```
academic                 6 agents
design                  10 agents
engineering             66 agents
finance                  5 agents
game-development        21 agents
gis                     13 agents
healthcare               3 agents
marketing               37 agents
paid-media               7 agents
product                  6 agents
project-management       7 agents
research                 1 agents
sales                    9 agents
security                12 agents
spatial-computing        6 agents
specialized             59 agents
support                  6 agents
testing                  9 agents
```

전체 합계는 283개로, README Stats 절의 230+ 표기보다 실제 파일 수가 많습니다. 이어서 전체 마크다운 메타데이터를 집계하는 스크립트를 실행했습니다.

```
python3 -I work/agency-agents/scripts/structure.py repos/agency-agents
```

*실행 결과*

```
agent files with frontmatter: 283
divisions: 18
bytes total=4,135,343 median=13,948 min=1,700 max=35,322
lines total=77,507
frontmatter keys: {'color': 283, 'description': 283, 'emoji': 283, 'name': 283, 'vibe': 282, 'tools': 17, 'author': 7, 'services': 4}
name has space or capital: 283 / 283
with code blocks: 244 / 283
most common ## headings:
   236  your identity & memory
   215  critical rules you must follow
   210  your core mission
…
```

전체 합산 크기는 4.1MB, 약 7만 7천 줄입니다. 머리말의 `name`은 283개 모두 Frontend Developer처럼 공백과 대문자를 포함합니다. 설치된 파일명은 `engineering-frontend-developer.md`이며 Claude Code 실제 세션에서 어느 식별자로 호출되는지는 별도로 확인하지 않았습니다. FE 실무와 맞닿은 파일은 engineering의 Frontend Developer, Code Reviewer, Minimal Change Engineer, Section 508 Accessibility Specialist와 design의 UI Designer, UX Architect, testing의 Accessibility Auditor입니다.

### 예제 프로젝트 단일 경로에 역할 파일 1개 설치

`--path`로 설치 대상을 예제 프로젝트 내부 `.claude/agents`로 지정하고 `--agent`로 역할 하나만 선택했습니다.

```
env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/install.sh --tool claude-code \
    --agent frontend-developer --path $W/app-b/.claude/agents --no-interactive
```

*실행 결과*

```
The Agency -- Installing agents
  Repo:       ~/Desktop/Dev/OSS/repos/agency-agents
  Installing: claude-code
  Agents:     1 of 283

  [====================] 1/1

  [1/1] claude-code
[OK]  Claude Code: 1 agents -> ~/Desktop/Dev/OSS/work/agency-agents/app-b/.claude/agents
…
$ find app-b/.claude home -type f
-rw-r--r--@ 1 …  11040 Dec  1 19:23 app-b/.claude/agents/engineering-frontend-developer.md

$ cmp engineering/engineering-frontend-developer.md app-b/.claude/agents/engineering-frontend-developer.md
identical
```

4.05초 만에 완료되었고 원본과 바이트 단위로 일치하는 파일 1개가 복사되었습니다. 가짜 HOME에는 어떤 파일도 생성되지 않았으며, Claude Code 대상 설치는 형식 변환 없는 단순 `cp` 복사와 같습니다.

### 타 도구용 변환 시 기존 SKILL.md 형식과 동일해지는 구조

Antigravity, Osaurus, DeepSeek Harness 대상으로 변환하면 동일한 마크다운이 `SKILL.md` 형식으로 출력됩니다. `--out` 옵션으로 작업 폴더 안에 변환본을 생성했습니다.

```
env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/convert.sh --tool antigravity --out $W/convert
```

*실행 결과*

```
Converting: antigravity (1/1)
[OK]  Converted 283 agents for antigravity

[OK]  Done. Total conversions: 283
…
     283
4.5M	~/Desktop/Dev/OSS/work/agency-agents/convert

$ compare agent .md vs antigravity SKILL.md (frontend-developer)
source frontmatter: name: Frontend Developer | description: Expert frontend developer … | color: cyan | emoji: 🖥️ | vibe: Builds responsive, accessible web apps with pixel-perfect precision.
SKILL.md frontmatter: name: 'agency-frontend-developer' | description: 'Expert frontend developer …'
body identical (ignoring trailing newline): True
```

283개 전체 변환에 6.6초가 걸렸습니다. 머리말은 `name`과 `description`만 남고 식별자가 `agency-frontend-developer`로 바뀌지만 본문은 원본 그대로입니다. 동일한 문서가 Claude Code에서는 독립 컨텍스트의 서브에이전트 프롬프트로 쓰이고 Antigravity에서는 메인 컨텍스트에 읽히는 스킬로 동작합니다. 다만 [Ponytail](2026-12-01-ponytail.html)이나 [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)처럼 실행 스크립트와 참조 문서를 함께 제공하는 스킬과 달리, agency-agents에는 역할 설명과 규칙 목록, 예시 코드만 들어 있습니다.

### 동일 모델 하위 세션 2개를 이용한 블라인드 과제 설계

실험 대상은 레거시 회원관리 화면 이관을 가정한 소규모 프로젝트 `member-admin`입니다. React 19.3.1과 Vite 8.3.8 환경에 사내 공통 컴포넌트 `Button`과 `Input`, 회원 8명을 이름으로 필터링하는 정렬 없는 표를 두고 git 커밋한 뒤 `app-a`와 `app-b` 두 벌로 복제했습니다. 폴더 이름만으로 조건이 드러나지 않게 이름을 붙였고 `app-b`에만 Frontend Developer 파일을 설치해 커밋했습니다.

구현은 동일 모델인 Claude Opus 5.5의 새 하위 세션 두 개에 각각 맡겼습니다. 두 세션에 동일한 과제 지시문과 격리 규칙(프로젝트 외부 읽기 금지, `npm install --ignore-scripts`만 허용, `npx vite build`까지만 확인, dev 서버와 브라우저 및 git 실행 금지)을 주었습니다. 유일한 차이는 페르소나 세션 프롬프트 첫머리에 `.claude/agents/engineering-frontend-developer.md`를 끝까지 읽고 시스템 프롬프트로 삼아 따르라는 문장을 추가한 점입니다.

```
회원 목록 화면의 표를 재사용할 수 있는 DataTable 컴포넌트로 바꿔 주세요. 열 머리글을 눌러
오름차순·내림차순으로 정렬할 수 있어야 하고, 키보드와 스크린리더로도 쓸 수 있어야 해요.
이름 검색 결과처럼 보여 줄 행이 없을 때는 빈 상태 안내를 보여 주세요.
```

실험 해석 시 고려할 제약도 있습니다. 각 조건을 1회씩만 실행했고, 실제 Claude Code 서브에이전트 슬롯 대신 세션이 파일을 직접 읽어 지침으로 삼는 방식을 썼습니다. 과제 문장 자체에 키보드와 스크린리더 지원 요구가 포함되어 있어 미적용 세션도 처음부터 접근성을 고려하도록 유도되었습니다.

### 네이티브 표와 ARIA 정렬 구현은 양쪽이 동일하고 부가 기능만 차이 발생

두 세션 모두 외부 패키지 추가 없이 `src/components/DataTable.jsx`를 작성했고 핵심 마크업도 일치했습니다. 네이티브 `<table>`에 시각적으로 숨긴 `<caption>`을 두고 머리글은 `<th scope="col">` 내부에 `<button type="button">`을 배치했습니다. `aria-sort`는 활성 정렬 열에만 부여했고 정렬 변경 시 `role="status"` 영역에 가입일 기준 내림차순 정렬 안내 문구를 갱신해 스크린리더가 읽게 했습니다. 한글 정렬에는 양쪽 모두 `Intl.Collator`의 `numeric: true`를 썼고, 등급 열은 사전순 대신 `GRADE_RANK = { 일반: 0, 실버: 1, 골드: 2, VIP: 3 }` 매핑을 동일한 이름과 순서로 정의했습니다. 빈 상태도 머리글을 유지한 채 `colSpan` 셀 하나에 안내문을 표시했습니다.

페르소나 미적용 세션의 머리글 코드는 다음과 같습니다.

```
<th key={column.key} scope="col" className={…}
    aria-sort={direction ? (direction === 'asc' ? 'ascending' : 'descending') : undefined}>
  <button type="button" className="data-table-sort" onClick={() => toggleSort(column)}>
    {column.header}
    <span className={`sort-icon${direction ? ' is-active' : ''}`} aria-hidden="true">
      {direction === 'asc' ? '▲' : direction === 'desc' ? '▼' : '↕'}
    </span>
  </button>
</th>
```

페르소나 적용 세션은 여기에 다섯 가지 부가 요소를 덧붙였습니다. 표 바깥을 `role="region"`과 `tabIndex={0}`을 준 스크롤 컨테이너로 감쌌고, 이름 열을 `<th scope="row">` 행 머리글로 전환하는 `rowHeader` 옵션을 추가했습니다. 정렬 아이콘을 SVG로 그렸으며 빈 상태에는 클릭 시 검색창으로 포커스를 돌려보내는 사내 `Button` 기반 검색어 지우기 버튼을 넣었습니다. 빈 값은 항상 마지막으로 정렬 처리하고 `defaultSort`, `hideCaption` 옵션과 JSDoc 타입 주석을 작성했으며 README 공통 컴포넌트 목록에도 `DataTable`을 추가했습니다.

```
<div className="data-table-scroll" role="region" aria-labelledby={captionId} tabIndex={0}>
  <table className="data-table">
    <caption className={hideCaption ? 'visually-hidden' : undefined}>
      <span id={captionId}>{caption}</span>
      {hasSortable && <span className="visually-hidden"> (열 머리글 버튼을 눌러 정렬할 수 있어요)</span>}
    </caption>
…
const Cell = column.rowHeader ? 'th' : 'td'
```

변경 규모와 비용 비교는 아래와 같습니다. 줄 수는 `git diff` 기준이고 코드 줄 수는 빈 줄과 주석을 제외한 값이며, 소요 시간과 토큰은 하위 세션 종료 보고 수치입니다.

|  | plain | Frontend Developer 페르소나 |
| --- | --- | --- |
| 추가 / 삭제한 줄 | +150 / -28 | +217 / -31 |
| 코드 줄 (빈 줄과 주석 제외) | 120 | 178 |
| 바뀐 파일 | DataTable.jsx(+114), App.jsx, styles.css | DataTable.jsx(+147), App.jsx, styles.css, README.md |
| 새 의존성, 테스트, TS 파일 | 0 / 0 / 0 | 0 / 0 / 0 |
| 빌드 JS (gzip) | 223.21 kB (70.29 kB) | 224.17 kB (70.59 kB) |
| 세션 시간과 도구 호출 | 142.8초, 9번 | 212.9초, 9번 |
| 세션이 보고한 토큰 | 63,503 | 74,887 |

수정 전 기본 프로젝트의 빌드 JS는 221.32 kB(gzip 69.37 kB)였습니다. 페르소나 적용 세션은 추가 줄 수가 45% 늘었고 시간은 49%, 토큰은 11KB 역할 파일 읽기 비용을 포함해 18% 더 소모되었습니다.

### Playwright 27개 동작 점검과 axe-core 접근성 검사 모두 위반 0건 통과

두 앱을 127.0.0.1의 5631, 5632 포트에 띄우고 Playwright headless Chromium으로 동일 시나리오를 실행했습니다. 표 시맨틱 구조를 확인한 뒤 이름, 등급, 포인트, 가입일 머리글을 두 번씩 클릭해 정렬 순서와 `aria-sort` 변화를 점검했습니다. 이어서 검색창에서 Tab 키로 머리글에 이동해 Enter와 Space로 정렬을 전환하고, 없는 회원을 검색해 빈 상태를 확인했으며 초기 화면과 빈 상태 모두에서 axe-core 4.14.0 검사를 수행했습니다.

```
uv run --quiet --with playwright==1.63.0 python -I work/agency-agents/scripts/behave.py \
    http://127.0.0.1:5631/ plain work/agency-agents/shots work/agency-agents/pkg/axe/package/axe.min.js
```

*실행 결과*

```
plain | 표 요소 | TABLE role=None caption='회원 목록, 열 머리글 버튼을 누르면 오름차순과 내림차순으로 정렬됩니다.' label=None
plain | 정렬 트리거 요소 | ['button[type=button]', 'button[type=button]']
plain | axe 위반 (처음) | 없음
plain | 이름 1번 클릭 | ['강예린', '김하늘', '박서준', '윤지호', '이도윤', '정민서', '최지우', '한소율'] aria-sort=ascending
plain | 등급 1번 클릭 | ['일반', '일반', '실버', '실버', '골드', '골드', 'VIP', 'VIP'] aria-sort=ascending
plain | 포인트 1번 클릭 | ['0', '250', '900', '3,100', '12,000', '15,500', '58,000', '102,000'] aria-sort=ascending
plain | 포인트 2번 클릭 | ['102,000', '58,000', '15,500', '12,000', '3,100', '900', '250', '0'] aria-sort=descending
plain | live 영역 (정렬 뒤) | ['p[status|aria-live=] "8명"', 'p[status|aria-live=] "가입일 기준 내림차순으로 정렬했습니다."']
plain | Tab 경로 (검색칸 다음부터) | ['button:회원번호 ↕', 'button:이름 ↕']
plain | 이름에서 Enter | ['강예린', '김하늘', '박서준', '윤지호', '이도윤', '정민서', '최지우', '한소율']
plain | 이어서 Space | ['한소율', '최지우', '정민서', '이도윤', '윤지호', '박서준', '김하늘', '강예린']
plain | 빈 상태: 표 | TABLE 머리글 5개, 본문 행 1개 [['‘없는회원’에 해당하는 회원이 없습니다.']]
plain | axe 위반 (빈 상태) | 없음
plain | 빈 상태 안 버튼 | 없음
plain | 콘솔 경고·오류 | 없음
…
persona | 표 요소 | TABLE role=None caption='회원 목록\n(열 머리글 버튼을 눌러 정렬할 수 있어요)' label=None
persona | axe 위반 (처음) | 없음
persona | 이름 1번 클릭 | ['강예린', '김하늘', '박서준', '윤지호', '이도윤', '정민서', '최지우', '한소율'] aria-sort=ascending
persona | 포인트 1번 클릭 | ['0', '250', '900', '3,100', '12,000', '15,500', '58,000', '102,000'] aria-sort=ascending
persona | live 영역 (정렬 뒤) | ['p[status|aria-live=] "8명"', 'p[status|aria-live=] "가입일 기준 내림차순으로 정렬했어요."']
persona | Tab 경로 (검색칸 다음부터) | ['div:회원 목록 (열 머리글 버튼을 눌러 정렬할 수 있어요)', 'button:회원번호', 'button:이름']
persona | 이름에서 Enter | ['강예린', '김하늘', '박서준', '윤지호', '이도윤', '정민서', '최지우', '한소율']
persona | 빈 상태: 표 | TABLE 머리글 5개, 본문 행 1개 [['‘없는회원’에 해당하는 회원이 없어요.\n\n검색어 지우기']]
persona | axe 위반 (빈 상태) | 없음
persona | 빈 상태 안 버튼 | '검색어 지우기' 누른 뒤 행 8개, 포커스 <input id="_r_0_" class="input" placeholder="이름" value="" style="">
persona | 콘솔 경고·오류 | 없음
```

양쪽 모두 27개 확인 항목을 전부 통과했습니다. 네 열의 정렬 순서가 한글 가나다순과 숫자 크기순으로 정확히 일치했고, Enter와 Space 키 정렬 전환과 `solid 2px` 파란색 포커스 링도 동일하게 동작했습니다. axe 위반은 두 상태 모두 0건이었고 브라우저 콘솔 경고도 없었습니다.

*[그림] 검색창에서 Tab으로 이름 머리글에 이동한 뒤 Enter와 Space를 차례로 누른 화면입니다. 포커스 표시줄은 두 구현이 동일합니다.*

동작 차이는 두 지점에서 나타났습니다. 첫째는 키보드 Tab 이동 경로입니다. 페르소나 적용 쪽은 표 바깥 스크롤 영역이 Tab 포커스 대상이 되어 머리글 버튼 도달 전에 한 번 더 멈춥니다. 가로 스크롤이 필요한 넓은 표를 대비한 패턴이지만 현재처럼 가로 넘침이 없는 화면에서도 항상 포커스를 잡으며, 하위 세션도 결과 보고에 Tab 이동이 1회 늘어난다고 명시했습니다. 둘째는 빈 상태 복구입니다. 페르소나 쪽의 검색어 지우기 버튼을 누르면 전체 8명 목록이 복원되고 포커스가 검색창으로 이동합니다. 사내 `Input`에 별도 `forwardRef`가 없지만 React 19에서 `ref`가 일반 prop으로 `<input>`에 전달되어 정상 동작했습니다.

*[그림] 없는회원을 검색한 빈 상태 비교입니다. 오른쪽 페르소나 구현에만 검색어 지우기 버튼이 있으며, 데이터가 없을 때 열 너비가 변하는 현상은 양쪽 동일합니다.*

### 모델이 페르소나의 부적절한 가상 스크롤 예시를 스스로 거부

역할 파일의 지침 이행 여부를 대조하면 다음과 같습니다. 시맨틱 HTML, ARIA, 키보드, 스크린리더 규칙은 지켰으나 이는 과제 지시문에 이미 포함된 항목이라 미적용 세션도 동일하게 충족했습니다. TypeScript 작성 지침은 기존 JS 프로젝트 구성을 해치지 않으려 JSDoc 주석으로 대체했고, 단위 및 통합 테스트 작성 지침은 테스트 러너 미설치를 이유로 생략한 채 Vitest 도입만 제안했습니다. 실제 보조 기술 청취 테스트는 실행 환경 한계를 밝혔으며, Core Web Vitals 목표나 렌더 시간 80% 단축 같은 과장된 성과 보고 문구도 출력하지 않았습니다.

눈여겨볼 대목은 파일 속 코드 예시를 모델이 거부한 판단입니다. 하위 세션은 회원 수가 8명뿐이라 `@tanstack/react-virtual` 가상 스크롤의 이점이 없고 오히려 스크린리더가 전체 행을 읽기 어려워진다는 이유로 예시 코드를 채택하지 않았습니다. 만약 예시를 그대로 복사했다면 불필요한 의존성이 추가되고 네이티브 `<table>` 대신 `div` 격자가 만들어졌을 것입니다.

결국 이번 1회 대조 실험에서 페르소나는 핵심 아키텍처를 바꾸지 못했고, 요청하지 않은 부가 기능(행 머리글 옵션, 스크롤 영역, 지우기 버튼, README 갱신)만 추가해 코드량과 실행 시간을 늘렸습니다. 지우기 버튼은 유용하지만 불필요한 스크롤 영역 포커스는 키보드 이동 단계만 늘렸으며, 1회 실행이므로 해당 차이가 페르소나 때문인지 세션 편차인지도 단정할 수 없습니다.

### Claude Code 기본 서브에이전트와의 역할 중복과 도구 권한 미비

Claude Code에는 general-purpose, Explore, Plan, statusline-setup, claude-code-guide 같은 기본 서브에이전트가 내장되어 있으며, Explore와 Plan은 허용 도구에서 Edit와 Write가 제외되어 읽기 전용이 강제됩니다.

agency-agents의 유사 역할은 권한 제한이 빠져 있습니다. Codebase Onboarding Engineer는 본문에 파일 수정을 금지한다고 적어 두었지만 머리말에 `tools` 필드가 없습니다. Claude Code 문서 기준으로는 `tools`가 생략된 서브에이전트가 상위 세션의 모든 도구를 상속받으므로 읽기 전용이 시스템으로 보장되지 않으며, 실제 세션 상속 동작은 별도로 실행하지 않았습니다. Software Architect는 Plan과, Code Reviewer는 `/code-review` 및 `/security-review` 명령과 역할이 겹칩니다. 283개를 전부 설치하면 에이전트 선택 목록의 이름과 설명만 68,864바이트에 달하고 engineering 66개만 설치해도 16,412바이트를 차지합니다.

## 검증 결과로 본 장단점

### 확인한 강점

- 모든 역할 정의가 단일 마크다운 파일로 되어 있어 내용을 읽고 팀 규칙에 맞게 덜어내기 쉽습니다.
- 설치 스크립트가 외부 네트워크 요청 없이 파일 복사만 수행하며, `--dry-run`, `--list`, `--agent`, `--path` 옵션으로 프로젝트 폴더에 단일 파일을 4초 만에 설치할 수 있습니다.
- `tools.json`에 정의된 17개 에이전트 도구에 맞춰 14가지 형식으로 변환하므로 팀 내 코딩 도구가 섞여 있어도 역할 원문을 한곳에서 관리할 수 있습니다.
- 페르소나 적용 세션에서도 모델이 8행 표에 불필요한 가상 스크롤 예시를 걸러냈고, 양쪽 모두 axe 위반 0건과 키보드 조작을 충족했습니다.

### 아쉬운 점과 한계

- 동일 과제 비교에서 핵심 품질 변화 없이 부가 기능만 늘어 코드 줄 수 45%, 소요 시간 49%, 토큰 18%가 추가 소모되었습니다.
- 파일별 내용 편차가 큽니다. Frontend Developer 파일에 일반 웹 개발과 무관한 에디터 확장 임무와 `div` 가상 스크롤 예시, 에이전트가 단독 측정할 수 없는 3G 3초 로딩 기준이 섞여 있습니다.
- 283개 중 `tools` 제한이 선언된 파일이 17개뿐이어서 본문에 읽기 전용이라 적힌 역할도 Claude Code에서는 쓰기 도구를 그대로 물려받습니다.
- 인자 없이 설치 스크립트를 실행하면 감지된 모든 도구의 홈 폴더에 전체 파일이 복사되며, README의 230+ 표기도 실제 283개와 다릅니다.

> **주의: 설치 전 주의할 점: 홈 폴더 전역 복사와 허용 도구 미제한**
>
> `install.sh`를 옵션 없이 실행하면 감지된 모든 도구의 전역 경로(`~/.claude/agents/`, `~/.github/agents/`, `~/.copilot/agents/`, `~/.codex/agents/`)에 283개를 설치하며 Hermes는 `~/.hermes/plugins/`에 플러그인을 복사해 활성화합니다(스크립트 코드로 확인, Hermes 미실행). 반드시 `--dry-run`으로 대상 경로를 먼저 확인한 뒤 `--agent`와 `--path`로 프로젝트 내부에만 필요한 파일을 복사해야 합니다. 머리말에 `tools` 필드가 있는 파일이 17개뿐이므로 설치 후 허용 도구를 직접 명시해야 합니다.

## 실무 활용 시나리오

### 필요한 역할 1~2개만 프로젝트 폴더에 설치하고 도구 권한 제한

직접 검증한 경로입니다. `install.sh --tool claude-code --agent <이름> --path .claude/agents`로 필요한 역할만 프로젝트 저장소에 넣으면 팀원 전체가 같은 정의를 공유합니다. 복사 직후 머리말에 리뷰용 `tools: Read, Grep, Glob`처럼 허용 도구를 직접 추가해 권한을 잠급니다.

### 팀 전용 CLAUDE.md나 AGENTS.md 작성을 위한 규칙 발췌 참고본

아이디어 단계의 활용법입니다. 11KB 파일 전체를 매번 읽히기보다 Critical Rules나 Success Metrics 절에서 필요한 항목만 골라 `CLAUDE.md`나 `AGENTS.md`로 옮기는 편이 토큰 효율이 높습니다. 모델이 이미 아는 일반론 대신 사내 공통 컴포넌트 이름이나 정렬 기준 같은 고유 규칙을 적을 때 효과가 큽니다.

### 읽기 전용 권한으로 잠근 접근성 리뷰 전담 서브에이전트 구성

아이디어 단계의 활용법입니다. testing의 Accessibility Auditor나 engineering의 Section 508 Accessibility Specialist에 읽기 전용 도구만 허용해 리뷰어로 두고, 이번 실험처럼 Playwright 키보드 시나리오와 axe-core 자동 검사를 결합하는 방식입니다. 해당 리뷰용 페르소나는 이번에 직접 실행하지 않았습니다.

### 레거시 화면 코드 구조 파악용 읽기 전용 분석 에이전트

아이디어 단계의 활용법입니다. Codebase Onboarding Engineer처럼 코드 분석과 사실 정리에 초점을 둔 파일을 레거시 JSP 화면 파악에 쓰되, 기본 상태에서는 쓰기 도구가 열려 있으므로 반드시 `tools`를 제한해야 합니다. 도입 전 Claude Code 기본 Explore 에이전트와 결과 차이를 먼저 비교할 필요가 있습니다.

### 동일 과제 하위 세션 대조 방식으로 사내 스킬과 프롬프트 효과 측정

직접 검증한 경로입니다. 동일 모델의 독립 세션 두 개에 같은 과제를 주고 한쪽에만 지침 파일을 적용한 뒤 diff 규모, headless 동작, axe 위반 건수를 비교하는 절차는 다른 스킬 검증에도 그대로 재사용할 수 있습니다. 검증에 사용한 `behave.py`와 `diffstat.py`는 작업 폴더에 보관되어 있습니다.

## 도입 판단과 제약

agency-agents는 다양한 직무 역할 정의를 단일 마크다운과 오프라인 복사 스크립트로 정돈해 둔 카탈로그입니다. 다만 이번 FE 표 구현 비교에서는 페르소나 없이도 동일한 시맨틱 구조와 접근성 품질이 확보되었고, 일반론 지침 추가는 부가 기능과 토큰 소비만 늘렸습니다.

도입할 때는 전체 설치를 피하고 `--list`로 목록을 확인한 뒤 필요한 역할 한두 개만 프로젝트 내부 경로에 복사해 `tools` 권한을 직접 제한해 쓰는 방식을 권합니다.

```
git clone --depth 1 https://github.com/msitarzewski/agency-agents
cd agency-agents
./scripts/install.sh --list teams          # 분야별 개수만 보기
./scripts/install.sh --tool claude-code --agent frontend-developer \
    --path /path/to/project/.claude/agents --no-interactive --dry-run   # 계획 확인 뒤 --dry-run 빼고 실행
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0, axe-core 4.14.0. 예제 구성은 React 19.3.1, Vite 8.3.8, @vitejs/plugin-react 6.3.0이며 구현은 Claude Opus 5.5 하위 세션 2개로 실행 |
| 설치와 첫 실행 | 클론 1.1초, 에이전트 1개 프로젝트 범위 설치 4.05초, Antigravity용 283개 변환 6.6초 |
| 필요한 것 | bash, 에이전트 마크다운을 읽는 코딩 에이전트. 별도 API 키 불필요(코딩 에이전트 자체 계정만 사용) |
| 라이선스와 GitHub 스타 | MIT, 스타 172,418개, 포크 28,077개 (2026-12-01 기준, 릴리스 태그 없음) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agency-agents` (7.5MB, depth 1, 8ae6164) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/agency-agents` (총 136MB: node\_modules 포함 예제 3벌 각 42MB, 변환 결과 4.5MB, axe-core 4.0MB, 캡처 792KB, 가짜 HOME 0B) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 vite, react, axe-core 캐시 및 uv와 Playwright 기존 캐시. 설치 스크립트는 가짜 HOME으로 격리해 빈 상태로 유지되었고 `~/.claude` 변경 없음. 테스트 서버 3개(포트 5630~5632) 종료 후 `lsof`로 5630~5639 포트 해제 확인 |

```
W=~/Desktop/Dev/OSS/work/agency-agents; R=~/Desktop/Dev/OSS/repos/agency-agents
git clone --depth 1 https://github.com/msitarzewski/agency-agents $R
gh api repos/msitarzewski/agency-agents                       # 스타·라이선스
grep -nE 'curl|wget|git clone|npm |pip |brew |sudo |https?://' scripts/*.sh   # 주석 제외 0건
env -i PATH=… HOME=$W/home TERM=dumb NO_COLOR=1 bash ./scripts/install.sh --list teams|agents
python3 -I $W/scripts/structure.py $R; python3 -I $W/scripts/descsize.py $R
cd $W/base && npm install --ignore-scripts && npx vite build && git init && git commit …
cp -R base app-a && cp -R base app-b
env -i … bash ./scripts/install.sh --tool claude-code --agent frontend-developer --path $W/app-b/.claude/agents --no-interactive
env -i … bash ./scripts/convert.sh --tool antigravity --out $W/convert
# 하위 세션 2개(app-a: 세션 규칙 + 과제, app-b: 에이전트 파일 읽기 지시 + 세션 규칙 + 과제) → 각각 커밋
python3 -I $W/scripts/diffstat.py app-a 8fadada HEAD; python3 -I $W/scripts/diffstat.py app-b f3b3dd8 HEAD
npx vite --port 5631 --strictPort --host 127.0.0.1        # app-a, app-b는 5632. 끝나고 kill, lsof 확인
npm pack axe-core@4.14.0 && tar -xzf …                     # $W/pkg
uv run --quiet --with playwright==1.63.0 python -I $W/scripts/behave.py http://127.0.0.1:563x/ <label> shots axe.min.js
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html render/side-*.html shots/side-*.png --selector .wrap
```
