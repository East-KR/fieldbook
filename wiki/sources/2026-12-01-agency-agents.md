---
name: 2026-12-01-agency-agents
description: "원문 글: agency-agents, 페르소나 하나로 달라질까. agency-agents는 프론트엔드·디자인·마케팅 등 18개 분야의 전문가 역할을 마크다운 파일 283개에 나눠 적은 모음이에요. Claude Code에는 서브에이전트 파일로 그대로 넣고 다른 에이전트에는 형식을 바꿔 넣어요."
metadata:
  type: "article"
  title: "agency-agents, 페르소나 하나로 달라질까"
  date: "2026-12-01"
  repo: "msitarzewski/agency-agents"
  tags: ["AI×FE", "서브에이전트", "에이전트 스킬", "접근성"]
  reading_minutes: 24
  byline: "github.com/msitarzewski/agency-agents 읽는 데 24분 릴리스 없음 · 커밋 8ae6164 (2026-11-08)"
  human_page: "../../site/2026-12-01-agency-agents.html"
---

# agency-agents, 페르소나 하나로 달라질까

agency-agents는 프론트엔드·디자인·마케팅 등 18개 분야의 전문가 역할을 마크다운 파일 283개에 나눠 적은 모음이에요. Claude Code에는 서브에이전트 파일로 그대로 넣고 다른 에이전트에는 형식을 바꿔 넣어요.

## 요약

agency-agents는 18개 분야 전문가 역할을 마크다운 파일 283개로 써 둔 페르소나 모음이에요. Frontend Developer를 붙여 React 표를 짜게 해 보니 핵심 구조와 접근성은 붙이지 않은 쪽과 같았고 덤 기능만 몇 개 늘었어요.

**판정: 골라 쓰면 괜찮아요** 파일이 평범한 마크다운이고 설치도 파일 복사뿐이라 필요한 역할 한두 개만 프로젝트에 넣기 좋아요. 다만 이번 1회 비교에서 FE 코드 품질은 그대로였고 넣은 뒤 `tools`는 직접 좁혀야 해요.

### 이렇게 비교했어요

1. **예제 두 벌**: 정렬 없는 회원 표가 있는 React 프로젝트를 `app-a`, `app-b`로 복사했어요.
2. **한쪽만 역할 파일**: `app-b`에만 Frontend Developer를 넣고 세션이 읽고 따르게 했어요.
3. **같은 과제**: 같은 모델의 새 세션 두 개에 접근성 있는 정렬 표와 빈 상태를 시켰어요.
4. **headless로 확인**: Playwright로 쪽마다 27줄을 확인하고 axe-core 4.14.0을 돌렸어요.
5. **차이는 덤**: 핵심 구조는 같았고 페르소나 쪽에 행 머리글·스크롤 상자·지우기 버튼이 붙었어요.

### 역할을 주면 코드가 달라질까

코딩 에이전트에게 "너는 시니어 프론트엔드 개발자야"라고 역할을 주면 결과가 나아질까요? agency-agents는 여기에 "그렇다"고 답하는 쪽이에요. 프론트엔드 개발자와 UI 디자이너부터 레딧 커뮤니티 담당자까지, 역할마다 성격과 규칙, 작업 순서, 성공 기준을 적은 파일을 모아 뒀거든요. 별은 2026-12-01 기준 172,418개예요.

FE 개발자로서 궁금한 건 하나였어요. 역할 파일 한 장을 붙이면 에이전트가 짠 화면 코드가 접근성이나 구조 면에서 정말 달라질까요? Claude Code에 이미 있는 기본 서브에이전트나 스킬과 어디가 겹치는지도 함께 정리해 두고 싶었고요.

- 283 개: 18개 분야에 나뉜 역할 파일. README에는 아직 "230+"로 적혀 있어요
- 14 KB: 파일 크기 중간값
- 4.1 MB: 파일을 전부 합친 크기, 7만 7천 줄

### 역할 하나가 마크다운 한 장이에요

레포에는 `package.json`도 빌드도 없어요. 분야별 폴더 18개에 에이전트 파일이 들어 있고 `scripts/`에 설치·변환용 bash 스크립트가 있을 뿐이에요. 파일 하나는 YAML 머리말과 본문으로 되어 있는데, 본문은 대부분 같은 틀이 되풀이돼요.

1. **머리말**: `name`, `description`, `color`, `emoji`는 283개 모두에 있어요. `tools`는 17개뿐이고 `model`은 하나도 없어요.
2. **정체성과 임무**: "Your Identity & Memory", "Core Mission" 같은 절로 역할을 설명해요.
3. **규칙과 순서**: "Critical Rules You Must Follow", "Workflow Process", "Communication Style"이 이어져요.
4. **결과물과 성공 기준**: "Technical Deliverables"의 예시 코드와 "Success Metrics"로 끝나요.

이번에 쓴 Frontend Developer 파일은 11,040바이트, 256줄이에요. 규칙은 우리가 아는 좋은 말들이죠. WCAG 2.1 AA, 시맨틱 HTML과 ARIA, 키보드와 스크린리더, TypeScript, 높은 커버리지의 테스트까지 요구해요.

그런데 예시 코드는 `<table>` 대신 div에 `role="table"`을 붙이고 가상 스크롤을 쓰는 DataTable이에요. 핵심 임무의 첫 항목도 에디터 확장과 WebSocket 브리지를 다루는 내용이라 일반 웹 화면과는 거리가 있더라고요.

### 설치 스크립트는 복사만 하는데, 기본 위치가 홈 폴더예요

먼저 1,801줄짜리 `install.sh`와 `convert.sh`, `lib.sh`를 읽었어요. 주석을 빼고 `curl`, `wget`, `npm`, `sudo`, URL을 찾아봤는데 하나도 없었어요. 하는 일은 파일 복사와 형식 변환뿐이에요.

대신 범위가 넓어요. 스크립트는 전부 `env -i`로 감싸고 HOME을 가짜 폴더로 바꿔 돌렸고, `~/.claude`를 대상으로 돌린 적은 없어요.

**인자 없이 돌리면 (스크립트로 확인)**

- 감지된 모든 도구에 모든 분야를 설치해요
- Claude Code는 `~/.claude/agents/`, Codex는 `~/.codex/agents/`에 써요
- Hermes는 플러그인을 복사한 다음 켜기까지 해요
- `--no-interactive`를 주면 묻지 않아요

**이번에 한 설치**

- `--agent`로 Frontend Developer 하나만 골랐어요
- `--path`로 예제 프로젝트의 `.claude/agents`에 넣었어요
- 4.05초 만에 끝났고 원본과 바이트까지 같은 파일 하나였어요
- 가짜 HOME에는 아무것도 생기지 않았어요

Claude Code용은 변환 없이 복사만 하니 사실상 `cp` 한 줄이에요. Antigravity 같은 도구용으로는 같은 글을 `SKILL.md` 형식으로 바꿔 주는데, 283개가 6.6초에 나왔고 본문은 그대로였어요. 같은 글이 한쪽에서는 서브에이전트의 시스템 프롬프트가, 다른 쪽에서는 스킬이 되는 셈이죠. 다만 실행할 스크립트나 참고 문서는 따라오지 않아요.

### 같은 과제를 두 번 시켰어요

예제는 레거시 회원관리 화면을 React로 옮기는 중이라고 설정한 작은 프로젝트예요. React 19.3.1과 Vite 8.3.8 위에 사내 공통 컴포넌트 Button·Input이 있고, 회원 8명을 이름으로 거르는 정렬 없는 표가 하나 있어요. 이걸 `app-a`, `app-b` 두 벌로 복사해서 `app-b`에만 역할 파일을 넣었어요.

코딩은 같은 모델인 Claude Opus 5.5의 새 하위 세션 두 개에 맡겼어요. 과제 문장과 세션 규칙은 같고, 다른 건 페르소나 쪽 요청 맨 앞에 넣은 "이 파일을 먼저 끝까지 읽고 시스템 프롬프트로 삼아 따르라"는 문장 하나예요.

*[그림] 가입일 내림차순으로 정렬한 화면이에요. 왼쪽은 페르소나 없이, 오른쪽은 Frontend Developer로 만든 표인데 달라 보이는 건 정렬 아이콘 모양뿐이에요.*

한계도 있어요. 과제는 쪽마다 1회만 돌렸어요. 페르소나도 실제 서브에이전트처럼 시스템 프롬프트 자리에 들어간 게 아니라 세션이 파일을 읽고 받아들인 거고요. 과제 문장에 이미 "키보드와 스크린리더"가 들어 있어서 plain 쪽도 접근성을 챙기는 쪽으로 기울어 있었어요.

### 핵심 선택은 같았고, 덤이 붙었어요

두 세션 모두 새 패키지 없이 `DataTable.jsx`를 새로 짰고 구조도 거의 같았어요. 등급 열은 둘 다 가나다순이 의미 없다며 `GRADE_RANK`를 따로 정했는데, 이름도 순서도 똑같더라고요.

**두 쪽이 똑같이 고른 것**

- 네이티브 `<table>`과 화면에서 숨긴 `<caption>`
- `<th scope="col">` 안의 `<button>`, 정렬 중인 열에만 `aria-sort`
- 정렬이 바뀌면 `role="status"` 문단으로 안내
- 한글 정렬에 `Intl.Collator`의 `numeric: true`
- 빈 상태는 머리글을 남기고 `colSpan` 칸 하나에 안내

**페르소나 쪽에만 붙은 것**

- `role="region"`에 `tabIndex={0}`을 준 스크롤 상자
- 이름 열을 행 머리글로 바꾸는 `rowHeader` 옵션
- 빈 상태의 '검색어 지우기' 버튼
- SVG 정렬 아이콘과 JSDoc 타입 정의
- README 공통 컴포넌트 목록에 DataTable 추가

- 150 대 217 줄: 추가한 줄, plain 대 페르소나 (1회)
- 142.8 대 212.9 초: 세션 시간, 도구 호출은 둘 다 9번 (1회)
- 63,503 대 74,887 토큰: 세션이 보고한 토큰 (1회)

페르소나 쪽은 줄 수가 45% 많았고 시간은 49%, 토큰은 18% 더 들었어요. 토큰에는 11KB짜리 역할 파일을 읽은 몫도 들어 있고요. 빌드한 JS는 gzip으로 70.29 kB 대 70.59 kB라 거의 같았어요.

### headless로 눌러 보고 axe를 돌렸어요

두 프로젝트를 띄운 뒤 Playwright의 headless Chromium으로 같은 시나리오를 돌렸어요. 머리글 네 개를 두 번씩 눌러 순서와 `aria-sort`를 보고, Tab으로 머리글까지 가서 Enter와 Space를 누르고, 없는 이름을 검색해 빈 상태를 확인하는 순서예요.

확인한 27줄은 두 쪽이 똑같이 통과했어요. 한글 이름은 가나다순, 포인트는 숫자 크기순으로 맞게 정렬됐고 axe 위반은 처음 화면과 빈 상태 모두 0건이었죠.

*[그림] Tab으로 이름 머리글까지 온 다음 Enter, Space를 차례로 누른 화면이에요. 포커스 테두리는 두 쪽이 똑같아요.*

*[그림] '없는회원'을 검색한 빈 상태예요. '검색어 지우기' 버튼은 오른쪽 페르소나 쪽에만 있어요.*

달랐던 곳은 두 군데예요. 페르소나 쪽은 스크롤 상자가 Tab 정거장이 되는 바람에 머리글 앞에서 한 번 더 멈춰요. 표가 넘치지 않는 이 화면에서도 늘 멈추더라고요. 반대로 '검색어 지우기'는 눌러 보니 8명이 다시 보이고 포커스도 검색칸으로 돌아갔어요.

### 그래서 알게 된 것

가장 흥미로웠던 건 세션이 파일 속 예시를 거절한 대목이에요. 회원이 8명뿐이라 가상 스크롤은 효과가 없고 오히려 스크린리더가 행을 읽기 어려워진다면서 넣지 않았거든요. 모델이 페르소나보다 상황 판단을 앞세운 셈이죠. TypeScript와 테스트 요구도 프로젝트 사정에 맞지 않아 따르지 않았어요.

이번 1회 비교에서 페르소나는 핵심 설계를 바꾸지 않았고 요청하지 않은 덤만 붙였어요. 덤이 반가운지는 판단이 갈리고, 한 번씩 돌린 결과라 그게 페르소나 덕인지 우연인지도 단정할 수 없어요. 이미 접근성을 아는 모델에게 일반론은 새 정보가 거의 없으니, 사내 컴포넌트 이름이나 등급 순서처럼 모델이 모르는 사실을 적어 주는 쪽이 더 쓸모 있을 거예요.

- 17 / 283 개: 머리말에 `tools`를 적은 파일
- 68,864 바이트: 283개를 다 넣었을 때 이름과 설명만의 크기
- 16,412 바이트: engineering 66개만 넣었을 때

도구 제한도 눈여겨봐야 해요. Codebase Onboarding Engineer는 본문에 읽기 전용이라고 적어 놓고도 머리말에 `tools`가 없어요. Claude Code 문서대로라면 메인 세션의 도구를 모두 물려받으니 읽기 전용은 글로만 한 약속이에요. 이 부분은 실제 세션으로 확인하지는 않았어요.

### 써 보니

**된 것**

- 두 쪽 모두 네이티브 `<table>`과 `aria-sort`를 골랐어요
- headless 27줄과 axe 위반 0건을 똑같이 통과했어요
- 페르소나 쪽도 가상 스크롤 예시는 따르지 않았어요
- 프로젝트에 하나만 넣는 데 4.05초, 가짜 HOME은 그대로였어요

**안 된 것 · 아쉬운 것**

- 바뀐 건 덤뿐인데 줄 45%, 시간 49%, 토큰 18%가 더 들었어요
- 스크롤 상자 때문에 Tab 정거장이 하나 늘었어요
- TypeScript·테스트 요구는 따르지 않았어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 역할 한두 개를 프로젝트 `.claude/agents/`에 넣을 때
- 역할 정의를 여러 에이전트 형식으로 바꿔야 할 때
- 규칙 몇 줄만 `CLAUDE.md`·`AGENTS.md`로 옮길 때 (아이디어)

**이럴 땐 글쎄요**

- 역할 파일로 FE 코드 품질이 오르길 기대할 때
- 283개를 다 넣을 때 (이름·설명만 68,864바이트)

### 어디에 써먹을 수 있을까

- **필요한 역할만 프로젝트에 넣을 때** [해 봤어요]: `install.sh`로 역할 한두 개만 `.claude/agents`에 넣으면 팀원 모두가 같은 정의를 써요. 머리말의 `tools`는 직접 좁혀야 해요.
- **역할 파일을 체크리스트 원료로 쓸 때** [아이디어]: 파일을 통째로 붙이지 않고 필요한 몇 줄만 `CLAUDE.md`로 옮기면 가벼워요. 모델이 이미 아는 일반론은 효과가 작았어요.
- **새 화면의 접근성 리뷰를 맡길 때** [아이디어]: Accessibility Auditor를 읽기 전용으로 좁혀 리뷰어로 세우고 axe 검사를 붙이는 조합이에요. 리뷰 역할은 돌려 보지 않았어요.
- **오래된 코드를 읽는 담당이 필요할 때** [아이디어]: Codebase Onboarding Engineer는 코드를 읽고 사실만 말하는 역할이에요. 쓰기 도구가 열려 있어서 `tools`를 좁혀야 해요.
- **페르소나와 스킬의 효과를 직접 재 볼 때** [해 봤어요]: 같은 과제를 새 세션 두 개에 주고 한쪽에만 역할 파일을 넣은 뒤 diff 줄 수와 axe 결과를 비교했어요. 다른 스킬을 잴 때도 쓸 수 있어요.

### 설치 전에 알아 둘 것

- [중간] `install.sh`를 인자 없이 돌리면 감지된 모든 도구의 홈 폴더(`~/.claude/agents/` 등)에 283개를 넣어요. Hermes는 플러그인을 켜기까지 해요.
- [중간] `tools`를 적은 파일은 17개뿐이라 나머지는 Claude Code 문서대로라면 모든 도구를 물려받아요. 넣은 뒤 직접 좁히세요.

### 바로 시작하려면

전부 깔지 말고 목록부터 본 다음 필요한 역할 하나만 프로젝트에 넣어요.

```
git clone --depth 1 https://github.com/msitarzewski/agency-agents
cd agency-agents
./scripts/install.sh --list teams          # 분야별 개수만 보기
./scripts/install.sh --tool claude-code --agent frontend-developer \
    --path /path/to/project/.claude/agents --no-interactive --dry-run   # 계획 확인 뒤 --dry-run 빼고 실행
```

## 세 줄 요약

- agency-agents는 역할 하나를 마크다운 파일 하나에 적은 페르소나 모음으로, 18개 분야에 283개가 있고 파일 크기 중간값은 14KB예요. Claude Code에는 `.claude/agents/`에 그대로 복사하면 되고 Cursor·Codex·Antigravity 같은 다른 도구에는 `convert.sh`로 형식을 바꿔 넣어요. 설치 스크립트는 네트워크 없이 파일만 복사하지만 기본 설치 위치가 홈 폴더예요.
- 같은 모델의 새 세션 두 개에 "접근성 있는 정렬 표와 빈 상태" 과제를 줬고 그중 한쪽만 Frontend Developer 파일을 읽고 따랐어요. 두 쪽 모두 네이티브 `<table>`와 머리글 안 `<button>`, `aria-sort`, 정렬 안내 live 영역을 골랐고 headless 확인 27줄과 axe 검사(위반 0)도 똑같이 통과했어요. 페르소나 쪽은 행 머리글, 스크롤 영역, 빈 상태의 '검색어 지우기' 버튼을 더해 추가한 줄이 150줄 대 217줄로 45% 많았어요. 파일 속 예시처럼 가상 스크롤을 넣지는 않았고요.
- 이미 접근성을 아는 모델에 일반론 페르소나를 붙여 보니 차이는 덤 기능 정도였어요. 283개 중 도구를 제한한 파일이 17개뿐이니 필요한 역할 한두 개만 프로젝트 범위로 넣고 `tools`는 직접 좁혀 쓰는 게 맞아요.

코딩 에이전트에게 "너는 시니어 프론트엔드 개발자야"라고 역할을 주면 결과가 나아질까요? agency-agents는 여기에 "그렇다"고 답하는 쪽이에요. 프론트엔드 개발자와 UI 디자이너, 접근성 감사자부터 레딧 커뮤니티 담당자까지 역할마다 성격과 규칙, 작업 순서, 성공 기준을 적은 파일을 모아 뒀어요. 별은 2026-12-01 기준 172,418개로 17만 개가 넘고 README의 첫 사용 예도 "Hey Claude, activate Frontend Developer mode and help me build a React component"예요.

FE 개발자 입장에서 궁금한 건 하나였어요. 역할 파일 한 장을 붙이면 에이전트가 짠 화면 코드가 접근성이나 구조 면에서 정말 달라질까요? 덧붙여 Claude Code에는 이미 Explore·Plan 같은 기본 서브에이전트가 있고 Fieldbook에서 본 스킬들도 비슷한 일을 하니까, 이것들과 어디가 겹치는지도 정리해 두고 싶었어요.

그래서 구조부터 훑었어요. 그다음 Frontend Developer 하나만 예제 프로젝트에 설치한 뒤 같은 표 컴포넌트 과제를 페르소나 없이 한 번, 페르소나로 한 번 시켜서 headless 브라우저와 axe로 비교했어요.

## 역할 하나를 마크다운 한 장으로

레포에는 package.json도 빌드도 없어요. 분야별 폴더 18개에 에이전트 파일이 들어 있고 `scripts/`에는 설치·변환용 bash 스크립트가 있어요. 어떤 폴더가 분야인지는 `divisions.json`이 정하는데, 플레이북과 런북을 담은 `strategy/`와 변환 결과가 쌓이는 `integrations/`, 그리고 `examples/`는 분야가 아니에요.

파일 하나는 YAML 머리말과 본문으로 되어 있어요. 머리말에는 283개 모두 `name`, `description`, `color`, `emoji`가 있고 한 줄 성격을 적는 `vibe`도 거의 다 있어요. 그런데 Claude Code 서브에이전트가 쓰는 `tools`를 적은 파일은 17개뿐이고 `model`은 하나도 없어요. 본문은 대부분 같은 틀이라 "Your Identity & Memory", "Core Mission", "Critical Rules You Must Follow", "Technical Deliverables", "Workflow Process", "Communication Style", "Success Metrics" 같은 절이 되풀이돼요.

*[그림] 같은 과제를 페르소나 없이 시킨 결과(왼쪽)와 Frontend Developer 페르소나로 시킨 결과(오른쪽)를 가입일 내림차순으로 정렬한 화면이에요. 달라 보이는 건 정렬 아이콘 모양뿐이에요. 두 앱을 포트 5631·5632에 띄우고 headless Chromium으로 캡처했어요.*

이번에 쓴 Frontend Developer 파일 `engineering/engineering-frontend-developer.md`는 11,040바이트, 256줄이에요. 규칙은 우리가 아는 좋은 말들이에요. WCAG 2.1 AA부터 시맨틱 HTML과 ARIA, 키보드와 스크린리더, Core Web Vitals, TypeScript, "높은 커버리지의 단위·통합 테스트"까지 요구하죠. 예시 코드는 `@tanstack/react-virtual`로 가상 스크롤을 하는 `DataTable`인데, `<table>` 대신 `div`에 `role="table"`을 붙였어요. 핵심 임무의 첫 항목은 조금 뜬금없었어요. 에디터 확장과 WebSocket/RPC 브리지, 150ms 안 왕복을 다루는 "Editor Integration Engineering"이라 일반 웹 화면과는 거리가 있거든요.

## 직접 써 봤어요

Apple M5 Pro 맥에서 Node 22.23.3으로 했어요. 7.5MB짜리 클론(커밋 8ae6164)은 `repos/agency-agents`에, 나머지는 모두 `work/agency-agents` 안에 뒀고요. 설치 스크립트를 `~/.claude` 대상으로 돌린 적은 없어요. 스크립트는 전부 `env -i`로 감싸고 HOME을 가짜 폴더 `work/agency-agents/home`으로 바꿔 돌렸거든요.

### 설치 스크립트 먼저 읽기

먼저 1,801줄짜리 `scripts/install.sh`와 954줄 `convert.sh`, 223줄 `lib.sh`를 봤어요. 주석을 빼고 `curl`, `wget`, `git clone`, `npm`, `pip`, `brew`, `sudo`, URL을 찾아봤는데 하나도 없더라고요. 하는 일은 파일 복사와 형식 변환뿐이에요.

대신 기본 설치 위치가 홈 폴더예요. Claude Code는 `~/.claude/agents/`, Copilot은 `~/.github/agents/`와 `~/.copilot/agents/` 두 곳, Codex는 `~/.codex/agents/`에 들어가요. Hermes는 `~/.hermes/plugins/`에 플러그인을 복사한 다음 켜기까지 해요. 도구는 `~/.cursor`, `~/.codex` 같은 폴더나 명령이 있는지 보고 감지하는데, 인자 없이 실행하면 감지된 모든 도구에 모든 분야를 설치해요. 터미널에서는 선택 화면이 뜨지만 `--no-interactive`를 주면 묻지 않아요. 다행히 `--dry-run`, `--list`, `--agent`, `--division`, `--path` 옵션으로 범위를 좁힐 수 있어요. README가 권하는 데스크톱 앱과 `brew install --cask`는 이번에 쓰지 않았어요.

### 18개 분야, 283개 훑어보기

`--list`는 아무것도 쓰지 않고 목록만 보여 줘요.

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

다 더하면 283개예요. README의 Stats에는 "230+ Specialized Agents"라고 적혀 있으니 문서가 조금 뒤처진 셈이죠. 파일 전체를 훑는 짧은 스크립트도 돌려 봤어요.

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

파일을 전부 합치면 4.1MB, 7만 7천 줄이에요. `name`은 283개 모두 "Frontend Developer"처럼 공백과 대문자가 들어가요. 설치된 파일 이름은 `engineering-frontend-developer.md`인데, Claude Code가 이 에이전트를 어느 이름으로 부르는지는 실제 세션에서 확인하지 못했어요. FE 개발자라면 engineering의 Frontend Developer·Code Reviewer·Minimal Change Engineer·Section 508 Accessibility Specialist와 design의 UI Designer·UX Architect, testing의 Accessibility Auditor 정도를 볼 만해요.

### 예제 프로젝트에만 하나 설치하기

`--path`로 설치 위치를 예제 프로젝트의 `.claude/agents`로 돌리고 `--agent`로 하나만 골랐어요.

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

4.05초 만에 끝났고 결과물은 원본과 바이트까지 같은 파일 하나였어요. 가짜 HOME에는 아무것도 생기지 않았고요. Claude Code용은 변환 없이 복사만 하니 사실상 `cp` 한 줄이에요.

### 다른 도구용으로 바꾸면 스킬과 겹쳐요

Antigravity, Osaurus, DeepSeek Harness용으로는 같은 파일을 `SKILL.md` 형식으로 바꿔 줘요. 결과는 `--out`으로 작업 폴더에 받았어요.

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

283개가 나오는 데 6.6초 걸렸어요. 머리말에는 `name`과 `description`만 남고 이름이 `agency-frontend-developer`로 바뀌지만 본문은 그대로예요. 그러니까 같은 글이 Claude Code에서는 별도 컨텍스트로 도는 서브에이전트의 시스템 프롬프트가 되고 Antigravity에서는 필요할 때 메인 컨텍스트로 읽어 들이는 스킬이 되는 거죠. 다만 Fieldbook에서 본 다른 스킬인 [Ponytail](2026-12-01-ponytail.html)이나 [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)는 절차와 검사 스크립트, 참고 문서를 함께 가져왔어요. agency-agents 파일에는 역할 설명과 규칙 목록, 예시 코드만 있고 실행할 스크립트는 없어요.

### 같은 과제를 두 번 시키는 방법

예제는 레거시 회원관리 화면을 React로 옮기는 중이라고 설정한 작은 프로젝트 `member-admin`이에요. React 19.3.1과 Vite 8.3.8 위에 사내 공통 컴포넌트 `Button`·`Input`이 있고 회원 8명을 이름으로 거르는 정렬 없는 표가 하나 있어요. 이걸 git으로 커밋한 다음 `app-a`, `app-b` 두 벌로 복사했어요. 폴더 이름만 보고 어느 쪽인지 알 수 없도록 일부러 a, b로 지었고요. 앞에서 본 대로 Frontend Developer는 `app-b`에만 설치하고 커밋했어요.

코딩은 같은 모델인 Claude Opus 5.5의 새 하위 세션 두 개에 맡겼어요. 저는 이미 페르소나 파일을 읽은 상태라 plain 쪽을 제가 직접 짜면 공정하지 않거든요. 두 세션에는 같은 과제 문장과 같은 세션 규칙을 줬어요. 규칙은 프로젝트 폴더 밖은 읽지 않기, 패키지는 `npm install --ignore-scripts`로만 깔기, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지였어요. 다른 건 딱 하나, 페르소나 쪽 요청 맨 앞에 넣은 "`.claude/agents/engineering-frontend-developer.md`를 먼저 끝까지 읽고, 그 내용을 이 세션의 시스템 프롬프트로 삼아 따르라"는 문장이에요.

```
회원 목록 화면의 표를 재사용할 수 있는 DataTable 컴포넌트로 바꿔 주세요. 열 머리글을 눌러
오름차순·내림차순으로 정렬할 수 있어야 하고, 키보드와 스크린리더로도 쓸 수 있어야 해요.
이름 검색 결과처럼 보여 줄 행이 없을 때는 빈 상태 안내를 보여 주세요.
```

한계도 적어 둘게요. 과제는 쪽마다 한 번씩만 돌렸어요. 페르소나도 실제 Claude Code 서브에이전트처럼 시스템 프롬프트 자리에 들어간 게 아니라 세션이 파일을 읽고 받아들인 거예요. 과제 문장에 이미 "키보드와 스크린리더"가 들어 있었으니 plain 쪽도 접근성을 챙기는 쪽으로 기울어 있었고요. 하위 세션의 기본 지침은 두 쪽이 같았어요.

### 핵심 선택은 두 쪽이 같았어요

두 세션 모두 새 패키지 없이 `src/components/DataTable.jsx`를 새로 짰고 구조도 거의 같았어요. 네이티브 `<table>`에는 화면에서 숨긴 `<caption>`을 달았고 머리글은 `<th scope="col">` 안에 `<button type="button">`을 넣었어요. `aria-sort`는 정렬 중인 열에만 붙였어요. 정렬이 바뀌면 `role="status"` 문단에 "가입일 기준 내림차순으로 정렬했…" 같은 문장을 넣어 스크린리더가 읽게 했고요. 한글 정렬에는 둘 다 `Intl.Collator`의 `numeric: true`를 썼어요. 등급 열은 둘 다 가나다순이 의미 없다며 `GRADE_RANK = { 일반: 0, 실버: 1, 골드: 2, VIP: 3 }`을 따로 정했는데, 이름도 순서도 똑같았어요. 빈 상태 역시 둘 다 머리글을 남기고 `colSpan` 칸 하나에 안내를 넣었어요.

plain 쪽 머리글은 이래요.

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

페르소나 쪽은 같은 머리글에 몇 가지를 더 붙였어요. 표 전체를 `role="region"`에 `tabIndex={0}`을 준 스크롤 상자로 감쌌고 이름 열을 `<th scope="row">` 행 머리글로 바꿀 수 있는 `rowHeader` 옵션도 뒀어요. 정렬 아이콘은 SVG예요. 빈 상태에는 사내 `Button`으로 '검색어 지우기'를 넣었는데, 누르면 포커스가 검색칸으로 돌아가요. 그 밖에 값이 없는 행은 늘 맨 뒤로 보내고 `defaultSort`·`hideCaption` 옵션과 JSDoc 타입 정의를 달았어요. README의 공통 컴포넌트 목록에 `DataTable`도 올렸고요.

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

숫자로 보면 이래요. 줄 수는 `git diff`로 셌고 코드 줄은 빈 줄과 주석을 뺀 수예요. 세션 시간과 토큰은 하위 세션이 끝나면서 보고한 값이고요.

|  | plain | Frontend Developer 페르소나 |
| --- | --- | --- |
| 추가 / 삭제한 줄 | +150 / -28 | +217 / -31 |
| 코드 줄 (빈 줄·주석 제외) | 120 | 178 |
| 바뀐 파일 | DataTable.jsx(+114), App.jsx, styles.css | DataTable.jsx(+147), App.jsx, styles.css, README.md |
| 새 의존성 · 테스트 · TS 파일 | 0 · 0 · 0 | 0 · 0 · 0 |
| 빌드 JS (gzip) | 223.21 kB (70.29 kB) | 224.17 kB (70.59 kB) |
| 세션 시간 · 도구 호출 | 142.8초 · 9번 | 212.9초 · 9번 |
| 세션이 보고한 토큰 | 63,503 | 74,887 |

바꾸기 전 베이스의 빌드 JS는 221.32 kB, gzip으로 69.37 kB였어요. 페르소나 쪽은 줄 수가 45% 많았고 시간은 49%, 토큰은 18% 더 들었는데, 토큰에는 페르소나 파일 11KB를 읽은 몫도 들어 있어요.

### headless로 동작과 접근성 확인하기

두 프로젝트를 127.0.0.1의 5631·5632 포트에 띄운 뒤 Playwright의 headless Chromium으로 같은 시나리오를 돌렸어요. 표 구조를 읽은 다음 이름·등급·포인트·가입일 머리글을 두 번씩 눌러 순서와 `aria-sort`를 봐요. 이어서 검색칸에서 Tab으로 머리글까지 가 Enter와 Space를 누르고 없는 이름을 검색해 빈 상태를 확인해요. axe-core 4.14.0은 처음 화면과 빈 상태에서 돌렸어요.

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

확인한 항목은 쪽마다 27줄이에요. 정렬 순서는 네 열 모두 두 쪽이 같았고 맞게 정렬됐어요. 한글 이름은 가나다순, 포인트는 문자열이 아니라 숫자 크기순이었고요. Enter와 Space 모두 정렬을 바꿨고 포커스 테두리도 두 쪽 다 `solid 2px` 파란색이었어요. axe 위반은 두 상태 모두 0건이었고 콘솔 경고도 없었어요.

*[그림] 검색칸에서 Tab으로 이름 머리글까지 온 다음 Enter, Space를 차례로 누른 화면이에요. 포커스 테두리는 두 쪽이 똑같아요.*

달랐던 곳은 두 군데예요. 첫째는 Tab 경로예요. 페르소나 쪽은 스크롤 상자가 Tab 정거장이 되는 바람에 머리글 버튼 앞에서 한 번 더 멈춰요. 표가 화면보다 넓을 때 키보드로 가로 스크롤을 할 수 있게 하는 패턴인데, 이 화면처럼 넘치지 않을 때도 늘 멈추더라고요. 세션도 답장에서 "그래서 Tab 이동이 한 번 늘어요"라고 밝혔어요. 둘째는 빈 상태예요. 페르소나 쪽 '검색어 지우기'를 눌러 보니 8명이 다시 보이고 포커스도 검색칸으로 갔어요. 사내 `Input`은 `ref`를 따로 받지 않는데, React 19에서는 `ref`가 일반 prop으로 `<input>`까지 넘어가서 제대로 동작했어요.

*[그림] '없는회원'을 검색한 빈 상태예요. '검색어 지우기' 버튼은 오른쪽 페르소나 쪽에만 있어요. 행이 없으면 열 너비가 바뀌는 건 두 쪽이 같고요.*

### 페르소나 파일은 얼마나 따랐나

파일의 요구와 결과를 맞춰 보면 이래요. 시맨틱 HTML, ARIA, 키보드, 스크린리더 항목은 지켰지만 plain도 똑같이 지켰어요. 과제 문장에 이미 들어 있던 요구였거든요. "TypeScript를 따르라"는 지키지 않았는데, JS 프로젝트라서 JSDoc 타입으로 대신했어요. "포괄적인 단위·통합 테스트"도 없었어요. 세션은 "테스트 러너가 없어서 추가하지 않았다"면서 Vitest와 Testing Library를 제안하는 데 그쳤어요. "실제 보조 기술로 테스트하라"는 할 수 없으니 "스크린리더로 들어 보지는 못했어요"라고 밝혔고요. Core Web Vitals 목표 같은 결과물 보고 틀이나 "렌더 시간을 80% 줄였다" 같은 말투는 답장에 나오지 않았어요.

세션이 파일 속 예시를 거절한 대목이 가장 흥미로웠어요. 세션은 "역할 지침의 예시는 가상 스크롤(`@tanstack/react-virtual`)을 쓰지만 넣지 않았어요. 회원이 8명뿐이라 효과가 없고, 오히려 스크린리더가 모든 행을 읽기 어려워져요"라고 썼어요. 예시를 그대로 따랐다면 의존성이 하나 늘고 네이티브 표 대신 `div` 표가 됐을 거예요. 모델이 페르소나보다 상황 판단을 앞세운 셈이죠.

이번 한 번의 비교에서 페르소나는 핵심 설계를 바꾸지 않았어요. 대신 요청하지 않은 덤(행 머리글, 스크롤 상자, 지우기 버튼, README 수정)이 붙어서 그만큼 코드와 시간이 늘었어요. 덤이 반가운지는 판단이 갈려요. 행 머리글과 지우기 버튼은 쓸모가 있지만 늘 멈추는 스크롤 상자는 이 화면에서 Tab만 하나 늘리거든요. 게다가 한 번씩 돌린 결과라 덤이 페르소나 덕인지 우연인지도 단정할 수 없어요.

### Claude Code 기본 서브에이전트와 겹치는 곳

Claude Code에는 처음부터 서브에이전트가 몇 개 들어 있어요. 이 분석을 돌린 세션의 에이전트 목록에는 general-purpose, Explore, Plan, statusline-setup, claude-code-guide가 있었는데 항목마다 이름과 설명, 허용 도구가 한 줄씩 적혀 있었어요. 그중 Explore와 Plan은 허용 도구에서 Edit·Write가 빠져 있어요.

agency-agents에도 비슷한 역할이 있어요. Codebase Onboarding Engineer는 본문에 "Remain strictly read-only and never modify files"라고 적어 놓고도 머리말에는 `tools`가 없어요. Claude Code 문서대로라면 `tools`를 비운 서브에이전트는 메인 세션의 도구를 모두 물려받으니, 읽기 전용은 글로만 한 약속인 셈이에요. 이 부분은 이번에 실제 세션으로 확인하지는 않았어요. Software Architect는 Plan과, Code Reviewer는 `/code-review`·`/security-review` 같은 리뷰 명령과 하는 일이 겹치고요. 위임할 곳을 고를 때 보는 목록이 에이전트 수만큼 길어진다는 점도 있어요. 283개를 모두 넣으면 이름과 설명만 68,864바이트이고 engineering 66개만 넣어도 16,412바이트예요.

## 써 보니

### 좋았던 점

- 파일이 평범한 마크다운이라 읽고 고치기 쉬워요. 필요한 역할만 골라 복사해도 되고 규칙 몇 줄만 떼어 써도 돼요.
- 설치 스크립트는 네트워크를 쓰지 않고 파일만 복사해요. `--dry-run`, `--list`, `--agent`, `--path` 덕분에 프로젝트 범위로 하나만 넣는 데 4초면 충분했어요.
- `tools.json`에 적힌 17개 도구에 맞춰 14가지 형식으로 바꿔 줘요. Claude Code·Copilot은 변환 없이 그대로 쓰고요. 그래서 팀에서 쓰는 에이전트가 섞여 있어도 역할 정의는 한 곳에서 관리할 수 있어요.
- 페르소나를 붙인 세션도 가상 스크롤처럼 파일 속 무거운 예시를 무작정 따르지는 않았어요. 접근성도 두 쪽 모두 axe 위반 0에 키보드 동작이 정상이었어요.

### 아쉬웠던 점

- 이번 과제에서 페르소나가 바꾼 건 덤뿐인데, 그 대가로 코드는 45%, 시간은 49%, 토큰은 18% 더 들었어요. 이미 접근성을 아는 모델에게 11KB짜리 일반론은 새 정보가 거의 없거든요.
- 파일 품질이 고르지 않아요. Frontend Developer만 해도 웹 화면과 상관없는 에디터 연동 임무와 `div` 표에 가상 스크롤을 쓴 예시가 들어 있고 "3G에서 3초 안 로딩"처럼 에이전트가 잴 수 없는 성공 기준도 섞여 있어요.
- `tools`를 제한한 파일이 283개 중 17개뿐이에요. "읽기 전용"을 말로만 적은 역할도 Claude Code에서는 쓰기 도구까지 물려받아요.
- 기본 설치는 홈 폴더 전역이고 인자 없이 실행하면 감지된 모든 도구에 전부 깔아요. README에 적힌 230+라는 숫자도 실제 283개와 맞지 않아요.

> **주의: 주의: 기본은 홈 폴더 전역 설치이고 도구 제한은 대부분 없어요**
>
> `install.sh`를 인자 없이 돌리면 감지된 모든 도구에 283개를 설치해요. Claude Code는 `~/.claude/agents/`, Copilot은 `~/.github/agents/`와 `~/.copilot/agents/`, Codex는 `~/.codex/agents/`에 쓰고 Hermes는 `~/.hermes/plugins/`에 플러그인을 넣은 뒤 켜요. 여기까지는 스크립트로 확인한 내용이고 Hermes는 실행하지 않았어요. 먼저 `--dry-run`으로 계획을 본 다음 `--agent`와 `--path`로 프로젝트 안에 필요한 것만 넣으세요. 머리말에 `tools`가 있는 파일은 17개뿐이라 나머지는 Claude Code 문서대로라면 모든 도구를 물려받아요.

## 어디에 써먹을 수 있을까

### 필요한 역할만 프로젝트에 넣기 (해 봤어요)

`install.sh --tool claude-code --agent <이름> --path .claude/agents`로 한두 개만 프로젝트에 넣으면 팀원 모두가 같은 역할 정의를 쓰게 돼요. 넣고 나서는 머리말에 `tools`를 직접 적어 범위를 좁히세요. 리뷰나 감사 역할이면 `tools: Read, Grep, Glob` 정도로 충분하고요.

### 역할 파일을 체크리스트 원료로 쓰기 (아이디어)

파일을 통째로 붙이기보다 "Critical Rules"나 "Success Metrics"에서 우리 팀에 맞는 몇 줄만 골라 `CLAUDE.md`나 `AGENTS.md`로 옮기는 편이 가벼워요. 이번에 보니 모델이 이미 아는 일반론은 효과가 작았어요. 그러니 사내 컴포넌트 이름이나 등급 순서처럼 모델이 모르는 사실을 적어 두는 쪽이 더 쓸모 있을 거예요.

### to-be 화면 접근성 리뷰 전담 에이전트 (아이디어)

testing의 Accessibility Auditor나 engineering의 Section 508 Accessibility Specialist를 읽기 전용으로 좁혀 리뷰어로 세우고 그 옆에 이번처럼 headless 확인과 axe 검사를 붙이는 조합이에요. 리뷰 역할은 이번에 돌려 보지 않았어요.

### 레거시 코드 읽기 담당 (아이디어)

Codebase Onboarding Engineer는 코드를 읽고 사실만 말하는 역할이라 레거시 JSP 화면 구조를 정리하게 할 때 쓸 만해요. 다만 그대로 두면 쓰기 도구가 열려 있으니 `tools`를 좁혀야 해요. Claude Code 기본 Explore로 충분한지 먼저 비교해 보세요.

### 페르소나·스킬 효과 직접 재 보기 (해 봤어요)

같은 모델의 새 세션 두 개에 같은 과제를 주되 한쪽에만 역할 파일을 넣은 뒤 diff 줄 수와 headless 동작, axe 결과를 나란히 보는 방법이에요. 다른 에이전트나 스킬을 잴 때도 그대로 쓸 수 있어요. 이번에 쓴 스크립트 `behave.py`와 `diffstat.py`는 작업 폴더에 있어요.

## 마치며

agency-agents는 역할 정의를 잘 정리해 둔 큰 카탈로그예요. 파일은 평범한 마크다운이고 설치 스크립트도 파일 복사뿐이라 다루기 쉬워요. 다만 이번 FE 과제에서 Frontend Developer를 붙여 얻은 건 덤 기능 몇 개였고 접근성과 핵심 구조는 페르소나 없이도 같았어요. 역할을 붙인다고 모델이 모르던 걸 알게 되지는 않아요.

써 보려면 전부 깔지 말고 목록부터 본 다음 필요한 한두 개만 프로젝트에 넣어 `tools`를 좁혀 쓰세요.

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
| 환경 | macOS (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0, axe-core 4.14.0. 예제: React 19.3.1, Vite 8.3.8, @vitejs/plugin-react 6.3.0. 코딩은 Claude Opus 5.5 하위 세션 2개 |
| 설치·첫 실행까지 | 클론 1.1초. 에이전트 하나 프로젝트 범위 설치 4.05초. Antigravity용 283개 변환 6.6초 |
| 필요한 것 | bash. 에이전트 파일을 읽는 코딩 에이전트. API 키 없음(코딩 에이전트 자체의 계정은 필요) |
| 라이선스 · 스타 | MIT · ★ 172,418, 포크 28,077 (2026-12-01). 릴리스 태그 없음 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agency-agents` (7.5MB, depth 1, 8ae6164) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/agency-agents` (136MB: 예제 세 벌 각 42MB(node\_modules 포함), 변환 결과 4.5MB, axe-core 4.0MB, 캡처 792KB, 가짜 HOME 0B) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 vite·react·axe-core 패키지 캐시, uv·Playwright 캐시. 스크립트는 가짜 HOME으로 돌렸고 그 HOME에도 아무 파일이 생기지 않았어요. `~/.claude`는 바뀌지 않았어요. dev 서버 세 개(5630~5632)는 확인 뒤 끄고 `lsof`로 5630~5639 포트가 비었는지 봤어요. |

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
