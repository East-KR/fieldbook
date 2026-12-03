---
name: 2026-12-01-agency-agents
description: "원문 글: 에이전트 283명을 모은 agency-agents, Frontend Developer를 붙이면 React 표가 달라질까. agency-agents는 프론트엔드·디자인·마케팅 등 18개 분야의 전문가 역할을 마크다운 파일 283개로 써 둔 모음이에요. Claude Code에는 서브에이전트 파일 그대로, 다른 에이전트에는 형식을 바꿔 넣어요."
metadata:
  type: "article"
  title: "에이전트 283명을 모은 agency-agents, Frontend Developer를 붙이면 React 표가 달라질까"
  date: "2026-12-01"
  repo: "msitarzewski/agency-agents"
  tags: ["AI×FE", "서브에이전트", "에이전트 스킬", "접근성"]
  reading_minutes: 24
  byline: "2026년 12월 1일 읽는 데 24분 github.com/msitarzewski/agency-agents 릴리스 없음 · 커밋 8ae6164 (2026-11-08)"
  human_page: "../../site/2026-12-01-agency-agents.html"
---

# 에이전트 283명을 모은 agency-agents, Frontend Developer를 붙이면 React 표가 달라질까

agency-agents는 프론트엔드·디자인·마케팅 등 18개 분야의 전문가 역할을 마크다운 파일 283개로 써 둔 모음이에요. Claude Code에는 서브에이전트 파일 그대로, 다른 에이전트에는 형식을 바꿔 넣어요.

## 세 줄 요약

- agency-agents는 역할 하나를 마크다운 파일 하나(중간값 14KB)에 적은 페르소나 모음이에요. 18개 분야에 283개가 있어요. Claude Code에는 `.claude/agents/`에 그대로 복사하고, Cursor·Codex·Antigravity 같은 다른 도구에는 `convert.sh`로 형식을 바꿔 넣어요. 설치 스크립트는 네트워크 없이 파일만 복사하지만, 기본 설치 위치는 홈 폴더예요.
- "접근성 있는 정렬 표와 빈 상태" 과제를 같은 모델의 새 세션 두 개에 시켰어요. 한쪽만 Frontend Developer 파일을 읽고 따랐어요. 두 쪽 모두 네이티브 `<table>`, 머리글 안 `<button>`, `aria-sort`, 정렬 안내 live 영역을 골랐고, headless 확인 27줄과 axe 검사(위반 0)를 똑같이 통과했어요. 페르소나 쪽은 행 머리글, 스크롤 영역, 빈 상태의 '검색어 지우기' 버튼을 더했고 추가한 줄이 45% 많았어요(150줄 대 217줄). 파일 속 예시처럼 가상 스크롤을 넣지는 않았어요.
- 이미 접근성을 아는 모델에 일반론 페르소나를 붙였을 때 생긴 차이는 덤 기능 정도였어요. 필요한 역할 한두 개만 프로젝트 범위로 넣고, `tools`는 직접 좁혀 쓰는 게 맞아요. 283개 중 도구를 제한한 파일은 17개뿐이에요.

코딩 에이전트에게 "너는 시니어 프론트엔드 개발자야"라고 역할을 주면 결과가 나아질까요? agency-agents는 이 질문에 "그렇다"고 답하는 쪽이에요. 프론트엔드 개발자, UI 디자이너, 접근성 감사자부터 레딧 커뮤니티 담당자까지 역할마다 성격, 규칙, 작업 순서, 성공 기준을 적은 파일을 모아 뒀어요. 별이 17만 개가 넘고(2026-12-01 기준 172,418개), README의 첫 사용 예가 "Hey Claude, activate Frontend Developer mode and help me build a React component"예요.

FE 개발자 입장에서 궁금한 건 하나였어요. 역할 파일 한 장을 붙이면 에이전트가 짠 화면 코드가 접근성이나 구조 면에서 실제로 달라지나. 그리고 Claude Code에는 이미 Explore·Plan 같은 기본 서브에이전트가 있고, Fieldbook에서 본 스킬들도 비슷한 일을 해요. 이것들과 어디가 겹치는지도 정리해 두고 싶었어요.

그래서 구조를 먼저 훑고, Frontend Developer 하나만 예제 프로젝트에 설치한 뒤, 같은 표 컴포넌트 과제를 페르소나 없이 한 번, 페르소나로 한 번 시켜 headless 브라우저와 axe로 비교했어요.

## 역할 하나를 마크다운 한 장으로

레포에는 package.json도 빌드도 없어요. 분야별 폴더 18개에 에이전트 파일이 들어 있고, `scripts/`에 설치·변환용 bash 스크립트가 있어요. 분야 목록은 `divisions.json`이 정해요. `strategy/`(플레이북과 런북), `integrations/`(변환 결과), `examples/`는 분야가 아니에요.

파일 하나는 YAML 머리말과 본문이에요. 머리말은 283개 모두 `name`, `description`, `color`, `emoji`가 있고 거의 모두 `vibe`(한 줄 성격)가 있어요. Claude Code 서브에이전트가 쓰는 `tools`는 17개만 적었고 `model`은 하나도 없어요. 본문은 대부분 같은 틀이에요. "Your Identity & Memory", "Core Mission", "Critical Rules You Must Follow", "Technical Deliverables", "Workflow Process", "Communication Style", "Success Metrics" 같은 절이 반복돼요.

*[그림] 같은 과제를 페르소나 없이(왼쪽), Frontend Developer 페르소나로(오른쪽) 시킨 결과를 가입일 내림차순으로 정렬한 화면이에요. 정렬 아이콘 모양만 달라요. 포트 5631·5632에 띄워 headless Chromium으로 캡처했어요.*

이번에 쓴 Frontend Developer 파일(`engineering/engineering-frontend-developer.md`)은 11,040바이트, 256줄이에요. 규칙은 우리가 아는 좋은 말들이에요. WCAG 2.1 AA, 시맨틱 HTML과 ARIA, 키보드와 스크린리더, Core Web Vitals, TypeScript, "높은 커버리지의 단위·통합 테스트"를 요구해요. 예시 코드는 `@tanstack/react-virtual`로 가상 스크롤을 하는 `DataTable`이고, `<table>` 대신 `div`에 `role="table"`을 붙였어요. 핵심 임무 첫 항목이 "Editor Integration Engineering"(에디터 확장, WebSocket/RPC 브리지, 150ms 안 왕복)이라는 점은 조금 뜬금없었어요. 일반 웹 화면과는 거리가 있는 내용이에요.

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 했어요. 클론은 `repos/agency-agents`(7.5MB, 커밋 8ae6164)에, 나머지는 모두 `work/agency-agents` 안에 뒀어요. 설치 스크립트는 `~/.claude`를 대상으로 돌리지 않았어요. 스크립트는 모두 가짜 HOME(`work/agency-agents/home`)과 `env -i`로 감싸 돌렸어요.

### 설치 스크립트 먼저 읽기

`scripts/install.sh`(1,801줄)와 `convert.sh`(954줄), `lib.sh`(223줄)에서 주석을 빼고 `curl`, `wget`, `git clone`, `npm`, `pip`, `brew`, `sudo`, URL을 찾았는데 하나도 없었어요. 하는 일은 파일 복사와 형식 변환뿐이에요.

대신 기본 설치 위치가 홈 폴더예요. Claude Code는 `~/.claude/agents/`, Copilot은 `~/.github/agents/`와 `~/.copilot/agents/` 두 곳, Codex는 `~/.codex/agents/`예요. Hermes는 `~/.hermes/plugins/`에 플러그인을 복사하고 켜기까지 해요. 인자 없이 실행하면 감지된 모든 도구에 모든 분야를 설치해요. 터미널에서는 선택 화면이 뜨고, `--no-interactive`면 묻지 않아요. 도구 감지는 `~/.cursor`, `~/.codex` 같은 폴더나 명령이 있는지로 해요. 다행히 `--dry-run`, `--list`, `--agent`, `--division`, `--path`가 있어서 범위를 좁힐 수 있어요. README가 권하는 데스크톱 앱과 `brew install --cask`는 이번에 쓰지 않았어요.

### 구조 보기: 18개 분야, 283개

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

합치면 283개예요. README의 Stats에는 "230+ Specialized Agents"라고 적혀 있어서 문서가 조금 뒤처져 있어요. 파일 전체를 훑는 짧은 스크립트도 돌렸어요.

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

전부 합치면 4.1MB, 7만 7천 줄이에요. `name`은 283개 모두 "Frontend Developer"처럼 공백과 대문자를 써요. 설치하면 파일 이름은 `engineering-frontend-developer.md`가 되는데, Claude Code가 이 에이전트를 어떤 이름으로 부르는지는 실제 세션에서 확인하지 못했어요. FE 개발자가 볼 만한 건 engineering의 Frontend Developer·Code Reviewer·Minimal Change Engineer·Section 508 Accessibility Specialist, design의 UI Designer·UX Architect, testing의 Accessibility Auditor 정도예요.

### 예제 프로젝트에만 하나 설치하기

`--path`로 설치 위치를 예제 프로젝트의 `.claude/agents`로 바꾸고, `--agent`로 하나만 골랐어요.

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

4.05초 걸렸고, 결과는 원본과 바이트까지 같은 파일 하나예요. 가짜 HOME에는 아무것도 생기지 않았어요. Claude Code용은 변환 없이 복사만 하니, 사실 `cp` 한 줄과 같아요.

### 다른 도구용으로 바꿔 보기: 스킬과 겹치는 곳

Antigravity, Osaurus, DeepSeek Harness용으로는 같은 파일을 `SKILL.md`로 바꿔요. `--out`으로 결과를 작업 폴더에 받았어요.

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

6.6초에 283개가 나왔어요. 머리말이 `name`과 `description`만 남고 이름이 `agency-frontend-developer`로 바뀔 뿐, 본문은 그대로예요. 같은 글이 Claude Code에서는 별도 컨텍스트로 도는 서브에이전트의 시스템 프롬프트가 되고, Antigravity에서는 필요할 때 메인 컨텍스트로 읽어 들이는 스킬이 되는 거예요. Fieldbook에서 본 다른 스킬([Ponytail](2026-12-01-ponytail.html), [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html))은 절차, 검사 스크립트, 참고 문서를 함께 가져왔어요. agency-agents의 파일은 역할 설명, 규칙 목록, 예시 코드뿐이고 실행할 스크립트는 없어요.

### 같은 과제를 두 번 시키는 방법

예제는 레거시 회원관리 화면을 React로 옮기는 중이라는 설정의 작은 프로젝트(`member-admin`)예요. React 19.3.1, Vite 8.3.8에 사내 공통 컴포넌트 `Button`·`Input`이 있고, 회원 8명을 이름으로 거르는 정렬 없는 표가 있어요. 이걸 git으로 커밋하고 두 벌(`app-a`, `app-b`)로 복사했어요. 폴더 이름이 어느 쪽인지 드러내지 않게 일부러 a, b로 지었어요. `app-b`에만 앞에서 Frontend Developer를 설치하고 커밋했어요.

코딩은 같은 모델(Claude Opus 5.5)의 새 하위 세션 두 개에 맡겼어요. 저는 이미 페르소나 파일을 읽었기 때문에, 제가 직접 plain 쪽을 짜면 공정하지 않아요. 두 세션에는 같은 세션 규칙(프로젝트 폴더 밖은 읽지 않기, 패키지는 `npm install --ignore-scripts`로만, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지)과 같은 과제 문장을 줬어요. 차이는 하나예요. 페르소나 쪽 요청 맨 앞에 "`.claude/agents/engineering-frontend-developer.md`를 먼저 끝까지 읽고, 그 내용을 이 세션의 시스템 프롬프트로 삼아 따르라"는 문장을 넣었어요.

```
회원 목록 화면의 표를 재사용할 수 있는 DataTable 컴포넌트로 바꿔 주세요. 열 머리글을 눌러
오름차순·내림차순으로 정렬할 수 있어야 하고, 키보드와 스크린리더로도 쓸 수 있어야 해요.
이름 검색 결과처럼 보여 줄 행이 없을 때는 빈 상태 안내를 보여 주세요.
```

한계도 적어 둘게요. 과제는 한 번씩만 돌렸어요. 페르소나는 실제 Claude Code 서브에이전트처럼 시스템 프롬프트 자리에 들어간 게 아니라, 세션이 파일을 읽어서 받아들인 거예요. 과제 문장에 이미 "키보드와 스크린리더"가 들어 있어서 plain 쪽도 접근성을 챙기게 기울어 있었어요. 하위 세션의 기본 지침은 두 쪽이 같았어요.

### 결과: 핵심 선택은 같았어요

두 세션 모두 새 패키지 없이 `src/components/DataTable.jsx`를 만들었어요. 구조도 거의 같아요. 네이티브 `<table>`에 화면에서 숨긴 `<caption>`, 머리글은 `<th scope="col">` 안에 `<button type="button">`, 정렬 중인 열에만 `aria-sort`, 정렬이 바뀌면 `role="status"` 문단에 "가입일 기준 내림차순으로 정렬했…"를 넣어 스크린리더가 읽게 했어요. 한글 정렬은 둘 다 `Intl.Collator`의 `numeric: true`를 썼어요. 등급 열은 둘 다 가나다순이 무의미하다며 `GRADE_RANK = { 일반: 0, 실버: 1, 골드: 2, VIP: 3 }`을 따로 정했어요. 같은 이름, 같은 순서였어요. 빈 상태는 둘 다 머리글을 남기고 `colSpan` 칸 하나에 안내를 넣었어요.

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

페르소나 쪽은 같은 머리글에 몇 가지를 더 얹었어요. 표 전체를 `role="region"`에 `tabIndex={0}`인 스크롤 상자로 감쌌고, 이름 열을 `<th scope="row">` 행 머리글로 만들 수 있게 `rowHeader` 옵션을 뒀어요. 정렬 아이콘은 SVG예요. 빈 상태에는 사내 `Button`으로 '검색어 지우기'를 넣고, 누르면 검색칸으로 포커스를 돌려요. 값이 없는 행은 늘 맨 뒤로 보내고, `defaultSort`·`hideCaption` 옵션과 JSDoc 타입 정의를 달았고, README의 공통 컴포넌트 목록에 `DataTable`도 추가했어요.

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

숫자로 보면 이래요. 줄 수는 `git diff`로 셌고, 코드 줄은 빈 줄과 주석을 뺀 수예요. 세션 시간과 토큰은 하위 세션이 끝날 때 보고한 값이에요.

|  | plain | Frontend Developer 페르소나 |
| --- | --- | --- |
| 추가 / 삭제한 줄 | +150 / -28 | +217 / -31 |
| 코드 줄 (빈 줄·주석 제외) | 120 | 178 |
| 바뀐 파일 | DataTable.jsx(+114), App.jsx, styles.css | DataTable.jsx(+147), App.jsx, styles.css, README.md |
| 새 의존성 · 테스트 · TS 파일 | 0 · 0 · 0 | 0 · 0 · 0 |
| 빌드 JS (gzip) | 223.21 kB (70.29 kB) | 224.17 kB (70.59 kB) |
| 세션 시간 · 도구 호출 | 142.8초 · 9번 | 212.9초 · 9번 |
| 세션이 보고한 토큰 | 63,503 | 74,887 |

베이스 빌드 JS는 221.32 kB(gzip 69.37 kB)였어요. 페르소나 쪽은 줄 수가 45% 많고, 시간은 49%, 토큰은 18% 더 들었어요. 페르소나 파일 11KB를 읽은 몫도 토큰에 들어 있어요.

### headless로 동작과 접근성 확인하기

두 프로젝트를 127.0.0.1의 5631·5632 포트에 띄우고, Playwright(headless Chromium)로 같은 시나리오를 돌렸어요. 표 구조를 읽고, 이름·등급·포인트·가입일 머리글을 두 번씩 눌러 순서와 `aria-sort`를 보고, 검색칸에서 Tab으로 머리글까지 가서 Enter와 Space를 누르고, 없는 이름을 검색해 빈 상태를 봐요. 처음 화면과 빈 상태에서 axe-core 4.14.0도 돌렸어요.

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

쪽마다 27줄을 확인했어요. 정렬 순서는 네 열 모두 두 쪽이 같았고 맞았어요. 한글 이름은 가나다순, 포인트는 문자열이 아니라 숫자 크기순이었어요. Enter와 Space 모두 정렬을 바꿨고, 포커스 테두리도 두 쪽 모두 `solid 2px` 파란색이었어요. axe 위반은 두 상태 모두 0건, 콘솔 경고도 없었어요.

*[그림] 검색칸에서 Tab으로 이름 머리글까지 와서 Enter, Space를 누른 뒤의 화면이에요. 두 쪽 모두 같은 포커스 테두리를 보여요.*

다른 건 두 군데였어요. 하나는 Tab 경로예요. 페르소나 쪽은 스크롤 상자가 Tab 정거장이 돼서 머리글 버튼 앞에 한 번 더 멈춰요. 표가 화면보다 넓을 때 키보드로 가로 스크롤을 하게 하려는 패턴인데, 이 화면처럼 넘치지 않을 때도 늘 멈춰요. 세션도 답장에 "그래서 Tab 이동이 한 번 늘어요"라고 밝혔어요. 다른 하나는 빈 상태예요. 페르소나 쪽 '검색어 지우기'는 눌러 보니 8명이 다시 보이고 포커스가 검색칸으로 갔어요. 사내 `Input`이 `ref`를 따로 받지 않는데도 React 19에서는 `ref`가 일반 prop으로 `<input>`까지 넘어가서 동작했어요.

*[그림] '없는회원'을 검색한 빈 상태예요. 페르소나 쪽(오른쪽)만 '검색어 지우기' 버튼을 넣었어요. 두 쪽 모두 행이 없으면 열 너비가 바뀌어요.*

### 페르소나 파일은 얼마나 따랐나

파일의 요구와 결과를 맞춰 보면 이래요. 시맨틱 HTML, ARIA, 키보드, 스크린리더 항목은 지켰지만 plain도 똑같이 지켰어요. 과제 문장에 이미 들어 있던 요구라서요. "TypeScript를 따르라"는 지키지 않았어요. JS 프로젝트라 JSDoc 타입으로 대신했어요. "포괄적인 단위·통합 테스트"도 없었어요. 세션은 "테스트 러너가 없어서 추가하지 않았다"며 Vitest와 Testing Library를 제안만 했어요. "실제 보조 기술로 테스트하라"는 할 수 없으니 "스크린리더로 들어 보지는 못했어요"라고 밝혔어요. 결과물 보고 틀(Core Web Vitals 목표 등)과 "렌더 시간을 80% 줄였다" 같은 말투는 답장에 나오지 않았어요.

가장 흥미로운 건 파일 속 예시를 거절한 부분이에요. 세션은 "역할 지침의 예시는 가상 스크롤(`@tanstack/react-virtual`)을 쓰지만 넣지 않았어요. 회원이 8명뿐이라 효과가 없고, 오히려 스크린리더가 모든 행을 읽기 어려워져요"라고 썼어요. 예시를 그대로 따랐다면 의존성이 하나 늘고, 네이티브 표 대신 `div` 표가 됐을 거예요. 모델이 페르소나보다 상황 판단을 앞세운 셈이에요.

정리하면 이번 한 번의 비교에서 페르소나는 핵심 설계를 바꾸지 않았어요. 요청하지 않은 덤(행 머리글, 스크롤 상자, 지우기 버튼, README 수정)이 붙었고, 그만큼 코드와 시간이 늘었어요. 덤이 좋은지는 판단이 갈려요. 행 머리글과 지우기 버튼은 쓸모가 있지만, 늘 멈추는 스크롤 상자는 이 화면에서는 Tab만 하나 늘려요. 한 번씩 돌린 결과라 덤이 페르소나 덕인지 우연인지도 단정할 수 없어요.

### Claude Code 기본 서브에이전트와 겹치는 곳

Claude Code는 이미 서브에이전트를 몇 개 갖고 나와요. 이 분석을 돌린 세션의 에이전트 목록에는 general-purpose, Explore, Plan, statusline-setup, claude-code-guide가 있었고, 항목마다 이름, 설명, 허용 도구가 한 줄씩 적혀 있었어요. Explore와 Plan은 허용 도구에서 Edit·Write가 빠져 있어요.

agency-agents에도 비슷한 역할이 있어요. Codebase Onboarding Engineer는 "Remain strictly read-only and never modify files"라고 본문에 적었지만 머리말에 `tools`가 없어요. Claude Code 문서대로라면 서브에이전트는 `tools`를 비우면 메인 세션의 도구를 모두 물려받으니(이번에 실제 세션으로 확인하지는 않았어요), 읽기 전용은 글로만 약속한 거예요. Software Architect는 Plan과, Code Reviewer는 `/code-review`·`/security-review` 같은 리뷰 명령과 하는 일이 겹쳐요. 게다가 위임할 곳을 고를 때 쓰는 목록이 에이전트 수만큼 길어져요. 283개를 모두 넣으면 이름과 설명만 68,864바이트이고, engineering 66개만 넣어도 16,412바이트예요.

## 써 보니

### 좋았던 점

- 파일이 평범한 마크다운이라 읽고 고치기 쉬워요. 필요한 역할만 골라 복사하거나, 규칙 몇 줄만 떼어 써도 돼요.
- 설치 스크립트가 네트워크를 쓰지 않고 파일만 복사해요. `--dry-run`, `--list`, `--agent`, `--path`가 있어서 프로젝트 범위로 하나만 넣는 데 4초면 됐어요.
- `tools.json`에 적힌 17개 도구용으로 14가지 형식을 만들어 줘요(Claude Code·Copilot은 변환 없이 그대로). 팀에서 쓰는 에이전트가 섞여 있어도 역할 정의를 한 곳에서 관리할 수 있어요.
- 페르소나를 붙인 세션도 파일 속 무거운 예시(가상 스크롤)를 무작정 따르지 않았어요. 접근성 결과는 두 쪽 모두 axe 위반 0, 키보드 동작 정상이었어요.

### 아쉬웠던 점

- 이번 과제에서 페르소나가 바꾼 건 덤뿐이었어요. 그 대신 코드 45%, 시간 49%, 토큰 18%가 더 들었어요. 이미 접근성을 아는 모델에게 일반론 11KB는 새 정보가 거의 없어요.
- 파일 품질이 고르지 않아요. Frontend Developer에는 웹 화면과 상관없는 에디터 연동 임무, `div` 표에 가상 스크롤을 쓴 예시, "3G에서 3초 안 로딩" 같은 에이전트가 잴 수 없는 성공 기준이 섞여 있어요.
- `tools`를 제한한 파일이 283개 중 17개뿐이에요. "읽기 전용"을 말로만 적은 역할도 Claude Code에서는 쓰기 도구를 갖게 돼요.
- 기본 설치는 홈 폴더 전역이고, 인자 없이 실행하면 감지된 모든 도구에 전부 깔아요. README의 숫자(230+)도 실제(283)와 달라요.

> **주의: 주의: 기본은 홈 폴더 전역 설치, 도구 제한은 대부분 없어요**
>
> `install.sh`를 인자 없이 돌리면 감지된 모든 도구에 283개를 설치해요. Claude Code는 `~/.claude/agents/`, Copilot은 `~/.github/agents/`와 `~/.copilot/agents/`, Codex는 `~/.codex/agents/`에 쓰고, Hermes는 `~/.hermes/plugins/`에 플러그인을 넣고 켜요(스크립트로 확인, Hermes는 실행 안 함). 먼저 `--dry-run`으로 계획을 보고, `--agent`와 `--path`로 프로젝트 안에 필요한 것만 넣으세요. 머리말에 `tools`가 있는 건 17개뿐이라, 나머지는 Claude Code 문서대로라면 모든 도구를 물려받아요.

## 어디에 써먹을 수 있을까

### 필요한 역할만 프로젝트에 넣기 (해 봤어요)

`install.sh --tool claude-code --agent <이름> --path .claude/agents`로 한두 개만 프로젝트에 넣으면 팀원 모두 같은 역할 정의를 쓰게 돼요. 넣은 뒤에는 머리말에 `tools`를 직접 적어 범위를 좁히세요. 리뷰·감사 역할이라면 `tools: Read, Grep, Glob` 정도면 충분해요.

### 역할 파일을 체크리스트 원료로 쓰기 (아이디어)

파일 전체를 붙이는 것보다, "Critical Rules"나 "Success Metrics"에서 우리 팀에 맞는 몇 줄만 골라 `CLAUDE.md`나 `AGENTS.md`에 옮기는 편이 가벼워요. 이번 결과를 보면 모델이 이미 아는 일반론은 효과가 작았으니, 사내 컴포넌트 이름이나 등급 순서처럼 모델이 모르는 사실을 적는 게 더 쓸모 있을 거예요.

### to-be 화면 접근성 리뷰 전담 에이전트 (아이디어)

testing의 Accessibility Auditor나 engineering의 Section 508 Accessibility Specialist를 읽기 전용으로 좁혀 리뷰어로 두고, 이번처럼 headless 확인과 axe 검사를 옆에 두는 조합이에요. 이번에는 리뷰 역할을 돌려 보지 않았어요.

### 레거시 코드 읽기 담당 (아이디어)

Codebase Onboarding Engineer는 코드를 읽고 사실만 말하는 역할이에요. 레거시 JSP 화면 구조를 정리하게 할 때 쓸 만한데, 그대로는 쓰기 도구가 열려 있으니 `tools`를 좁혀야 해요. Claude Code 기본 Explore로 충분한지 먼저 비교해 보세요.

### 페르소나·스킬 효과 직접 재 보기 (해 봤어요)

같은 모델의 새 세션 두 개에 같은 과제를 주고, 한쪽에만 역할 파일을 넣고, diff 줄 수, headless 동작, axe 결과를 나란히 보는 방법은 다른 에이전트나 스킬에도 그대로 쓸 수 있어요. 이번에 쓴 스크립트(`behave.py`, `diffstat.py`)는 작업 폴더에 있어요.

## 마치며

agency-agents는 역할 정의를 잘 정리해 둔 큰 카탈로그예요. 파일이 평범한 마크다운이고 설치 스크립트도 파일 복사뿐이라 다루기 쉬워요. 다만 이번 FE 과제에서 Frontend Developer를 붙인 효과는 덤 기능 몇 개였고, 접근성과 핵심 구조는 페르소나 없이도 같았어요. 역할을 붙인다고 모델이 모르던 걸 알게 되지는 않아요.

써 보려면 전부 깔지 말고 목록부터 보고, 필요한 한두 개만 프로젝트에 넣어 `tools`를 좁혀 쓰세요.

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
