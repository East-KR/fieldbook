---
name: 2026-12-01-knowledge-work-plugins
description: "원문 글: knowledge-work-plugins, 역할별 플러그인 22개. Anthropic이 Claude Cowork와 Claude Code에서 쓰라고 공개한 역할별 플러그인 모음이에요. 플러그인 하나에 스킬과 슬래시 명령, MCP 커넥터 설정이 마크다운과 JSON 파일로 묶여 있어요."
metadata:
  type: "article"
  title: "knowledge-work-plugins, 역할별 플러그인 22개"
  date: "2026-12-01"
  repo: "anthropics/knowledge-work-plugins"
  tags: ["AI×FE", "플러그인", "에이전트 스킬", "MCP", "접근성", "문서 정리"]
  reading_minutes: 25
  byline: "github.com/anthropics/knowledge-work-plugins 읽는 데 25분 릴리스 없음 · 커밋 0f94653 (2026-11-30)"
  human_page: "../../site/2026-12-01-knowledge-work-plugins.html"
---

# knowledge-work-plugins, 역할별 플러그인 22개

Anthropic이 Claude Cowork와 Claude Code에서 쓰라고 공개한 역할별 플러그인 모음이에요. 플러그인 하나에 스킬과 슬래시 명령, MCP 커넥터 설정이 마크다운과 JSON 파일로 묶여 있어요.

## 요약

Anthropic이 Claude Cowork와 Claude Code용으로 공개한 역할별 플러그인 모음이에요. 커넥터 없이 돌려 본 engineering·design 스킬은 합성 입력에서 제 몫을 했고, 형식은 팀 스킬을 묶는 틀로 빌려 오기 좋았어요.

**판정: 골라 쓰면 좋아요** 역할 플러그인은 대부분 비개발 직무용이라 FE 개발자가 바로 쓸 만한 건 engineering과 design 정도예요. 코드 리뷰·접근성 감사 스킬은 팀 버전으로 고쳐 쓰면 되고 형식은 팀 플러그인의 기준 예로 삼을 만해요.

### 이렇게 살펴봤어요

1. **레포 읽기**: 플러그인 22개의 스킬·커넥터·`plugin.json`을 세고 구조도를 그렸어요.
2. **설치 없이 재기**: 가짜 HOME에서 `validate`와 `details`로 22개의 형식과 늘 드는 토큰을 쟀어요.
3. **code-review 따라 하기**: 커넥터 없이 새 하위 세션에 합성 React diff를 리뷰하게 했어요.
4. **접근성 감사와 axe**: accessibility-review 결과를 axe-core와 headless Chromium으로 맞춰 봤어요.
5. **FE 팀 플러그인**: 같은 틀로 스킬 두 개짜리 플러그인을 꾸려 `validate`를 통과시켰어요.

### 팀 스킬을 묶을 틀이 궁금했어요

Fieldbook에서 그동안 본 도구들은 스킬을 저마다 다른 모양으로 나눠 줬어요. 그러다 보니 우리 팀 스킬을 묶어 나눠 줄 때 어떤 틀을 기준으로 삼으면 좋을지 궁금해지더라고요. knowledge-work-plugins는 Anthropic이 자기 업무를 바탕으로 만들었다는 역할별 플러그인 모음이라 공식 형식이 실제로 어떻게 쓰이는지 보기 좋은 표본이에요.

README는 플러그인을 스킬, 커넥터, 슬래시 명령, 서브에이전트를 직무 하나에 맞춰 묶은 것이라고 소개해요. Cowork용으로 만들었고 Claude Code와도 호환된다고 적어 뒀고요. 커넥터는 모두 외부 서비스 계정과 OAuth 로그인이 있어야 해서 설치와 연결은 하지 않고 문서로 정리했어요. 직접 돌린 건 레포 스캔과 검사 명령, 커넥터 없이 도는 스킬 두 개예요.

*[그림] Cowork 입력창에서 Sales 플러그인의 명령과 스킬을 고르는 화면. 직접 띄운 화면이 아니라 Claude 블로그의 공식 이미지예요.*

### 플러그인 하나는 이렇게 생겼어요

README의 한 줄 설명은 "markdown and JSON, no code, no infrastructure, no build steps"예요. 실제로 `package.json`도 빌드 단계도 없더라고요. `plugin.json`은 22개 중 16개가 `name`, `version`, `description`, `author` 네 키만 쓸 만큼 작아요.

중심은 `skills/<이름>/SKILL.md`예요. `argument-hint`가 있으면 사람이 불러서 시키는 작업이고 `user-invocable: false`면 Claude가 알아서 참고하는 배경 지식이에요. 커넥터는 `.mcp.json`에 적는데 스킬 본문은 도구를 이름 대신 `~~source control` 같은 범주로 불러요. 그래서 GitHub 대신 GitLab을 쓰는 팀도 커넥터만 바꾸면 되죠.

*[그림] 레포를 읽고 그린 구조도. 마켓플레이스 목록에서 플러그인 폴더, 세션에서 쓰일 때까지 이어져요.*

### 22개를 설치 없이 재 봤어요

README 표에는 11개가 나오는데 레포 안에는 22개가 있었어요. engineering과 design도 표에 없는 쪽이에요. `marketplace.json`에는 다른 레포를 커밋 SHA로 고정한 101개까지 더해 123개가 올라 있고요.

Claude Code CLI에는 설치하지 않고 검사하는 명령이 두 개 있어요. 가짜 HOME에서 `claude plugin validate`를 돌리니 22개 모두 통과했고 경고는 셋이었어요. `details`는 세션을 시작할 때부터 드는 토큰을 보여 주는데 플러그인마다 차이가 컸어요. small-business를 켜 두면 한 번도 부르지 않아도 매 세션 9천 토큰 가까이 들어가는 셈이에요.

*[그림] 플러그인 22개를 한 표로. 분홍 줄이 FE와 가까운 engineering과 design이에요.*

- 225 · 186 개: 레포 안 22개의 스킬 · MCP 서버
- ~133 – ~8,847 토큰: 세션마다 늘 드는 토큰 (`details` 추정치)
- 0.09~0.18 초: `validate` 한 번에 걸린 시간

### code-review는 심어 둔 문제를 다 찾았어요

engineering 스킬은 붙여 넣은 diff만으로도 돈다고 적혀 있어요. 정말 그런지 보려고 레거시 회원관리 화면을 React로 옮기는 67줄짜리 합성 diff를 준비했어요. XSS, N+1 호출, 경쟁 상태, placeholder만 있는 입력칸 같은 문제 8개를 일부러 심어 뒀고요.

답을 아는 제가 보면 안 되니 새 하위 세션에 `SKILL.md`와 diff 경로만 주고 맡겼어요. 다만 플러그인 런타임이 스킬을 넣어 준 게 아니라 세션이 파일을 읽고 따른 방식이라는 한계는 있어요. 결과는 템플릿 순서 그대로였고 판정은 Request Changes였어요.

- 8 / 8 개: 찾아낸 심어 둔 문제 (1회)
- 12 개: 심지 않았는데 더 나온 Suggestions (1회)
- 162.9 초: 도구 호출 4번, 보고한 토큰 63,025 (1회)

아쉬운 점은 리뷰 축이었어요. Security, Performance, Correctness, Maintainability 넷뿐이어서 접근성 문제 셋이 모두 Maintainability로 분류됐거든요. FE 팀용으로 고친다면 Accessibility 축부터 더해야 해요.

### 접근성 감사를 axe와 맞춰 봤어요

같은 컴포넌트가 그리는 마크업을 정적 HTML로 떠 놓고 design의 `accessibility-review`를 같은 방식으로 따르게 했어요. 브라우저나 스캐너는 주지 않았는데 감사 결과는 13건이었어요. Critical 둘은 모두 `div` 행 문제였죠.

그다음 같은 페이지에 axe-core 4.14.0을 headless로 돌렸어요. axe가 찾은 위반 3건은 감사도 모두 잡았고요. 감사가 코드만 보고 추론한 포커스와 리플로도 headless로 확인해 보니 맞았어요.

*[그림] 감사에 쓴 합성 화면. 입력칸이 목록보다 넓게 삐져나온 것도 감사에서 나온 문제예요.*

**accessibility-review (코드만 읽음, 1회)**

- `div` 행에 키보드로 못 감: Critical
- 색 점으로만 구분한 등급: Major
- 입력칸 `outline: none` 지적
- 리플로에 426px 필요하다고 계산

**axe-core 4.14.0 · headless (1회)**

- 키보드 문제는 규칙으로 못 잡음
- 색으로만 구분한 등급도 못 잡음
- 포커스 표시 없음은 못 잡음
- 320px 창에서 `scrollWidth=402`로 가로 스크롤 확인

스킬 쪽 오류도 하나 나왔어요. 기준표가 WCAG 2.1에서 AAA인 2.5.5를 AA 목록에 넣어 뒀더라고요. 이런 기준표는 팀에서 한 번 검토해 두는 게 좋아요.

### 같은 틀로 FE 팀 플러그인을 꾸려 봤어요

이제 형식을 빌려 올 차례예요. 레거시 화면 이관을 맡은 FE 팀이라고 치고 스킬 두 개짜리 플러그인과 사내 마켓플레이스를 작업 폴더 안에 만들었어요. 설치도 실행도 하지 않고 검사만 했는데 둘 다 통과했고 늘 드는 토큰은 ~93이었어요.

1. **`screen-compare`**: as-is와 to-be URL을 받아 같은 순서로 비교하는 명령형 스킬이에요.
2. **`component-rules`**: `user-invocable: false`로 둔 사내 컴포넌트 규칙이에요.
3. **`.mcp.json`**: stdio 서버 하나를 적었고 실제로 띄우지는 않았어요.
4. **`marketplace.json`**: 플러그인을 담는 사내 마켓플레이스 목록이에요.

`component-rules`에는 앞에서 리뷰가 잡은 문제를 그대로 규칙으로 옮겼어요. placeholder만 있는 입력칸, `div` 행, 색으로만 구분하는 표시 같은 것들이요.

### 설치와 Cowork는 문서로만 봤어요

README에 따르면 Cowork에서는 claude.com/plugins에서 설치하고 Claude Code에서는 마켓플레이스를 더한 뒤 플러그인을 골라 설치해요. 두 방법 모두 홈 폴더의 Claude 설정에 쓰는 명령이라 실행하지는 않았어요.

문서가 코드보다 뒤처진 곳도 있었어요. README는 포크해서 PR을 내라고 하지만 워크플로가 쓰기 권한 없는 사람의 PR을 모두 닫거든요. 대신 바깥 플러그인을 SHA로 고정하고 올릴 때마다 `validate`와 Claude 정책 검사를 거치게 하는 운영은 사내 마켓플레이스를 꾸릴 때 참고하기 좋아요.

*[그림] Cowork의 플러그인 화면. Commands, Skills, Agents, Connectors로 나뉘어요. 이것도 공식 이미지예요.*

정리하면 FE 도구라기보다 플러그인 형식을 어떻게 쓰는지 보여 주는 큰 예제예요. 역할 플러그인을 바로 켤 일은 많지 않아도 형식이 작고 검사 도구까지 있어서 팀 스킬을 묶는 틀로 빌려 오기 좋았어요.

### 써 보니

**좋았던 점**

- `validate`로 22개 모두 통과, 한 번에 0.09~0.18초예요
- 커넥터 없이 diff와 HTML만으로 두 스킬이 돌았어요
- 접근성 감사는 axe가 못 잡는 키보드·색·포커스 문제까지 찾았어요 (1회)
- `~~category`와 `CONNECTORS.md`로 도구 이름을 스킬에서 뗐어요

**아쉬웠던 점**

- README가 코드를 못 따라가요(11개라 적었지만 실제 22개)
- code-review에 접근성 축이 없어 Maintainability로 묶여요
- 접근성 기준표가 2.5.5(AAA)를 AA로 넣었어요
- 핵심인 커넥터 연동은 외부 계정이 없어 확인 못 했어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 팀 스킬을 플러그인으로 묶어 사내 마켓플레이스에 둘 때
- PR 리뷰·접근성 감사 스킬을 팀 버전으로 고쳐 쓸 때
- CI에서 플러그인 형식과 토큰 예산을 지킬 때 (아이디어)

**이럴 땐 글쎄요**

- 역할 플러그인을 여러 개 통째로 켜 둘 때 (쓰지 않는 스킬 설명도 매 세션 들어가요)

### 어디에 써먹을 수 있을까

- **팀 스킬을 플러그인 하나로 묶어 배포할 때** [일부만 해 봤어요]: `plugin.json`과 `marketplace.json` 한 장씩으로 묶어 `validate`와 `details`까지 했어요. 실제 설치와 실행은 하지 않았어요.
- **새 화면 PR에 코드·접근성 리뷰를 걸 때** [해 봤어요]: code-review와 accessibility-review가 커넥터 없이 diff와 HTML만으로 돌았어요. 그대로보다 팀 기준에 맞게 고쳐 쓰는 편이 좋아요.
- **스킬 결과를 axe와 headless로 맞춰 볼 때** [해 봤어요]: 스킬은 코드를 읽고 추론하고 axe는 렌더링된 화면을 봐서 서로 빈틈을 채워 줬어요. 추론만 한 포커스·리플로는 headless로 확인했어요.
- **CI에서 플러그인 형식과 토큰 예산을 지킬 때** [아이디어]: `validate --strict`와 `details`의 Always-on 값을 CI에 넣으면 스킬 설명이 불어나는 걸 잡을 수 있어요. 명령이 빠르다는 것까지만 확인했어요.
- **여러 팀이 도구만 바꿔 같은 스킬을 쓸 때** [아이디어]: 스킬 본문에는 `~~project tracker`처럼 범주만 적고 대응표는 `CONNECTORS.md`에 둬요. 직접 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] 플러그인 하나에 원격 MCP 서버가 수십 개예요(sales 23, small-business 35). 켜기 전에 `validate`의 `Hosts:` 줄로 어디에 붙는지 보세요.
- [중간] 문서에 따르면 영업 스킬은 메일 발송·CRM 수정을 스스로 막지 않고 커넥터의 allow·ask·block 설정에 맡겨요. 쓰기 도구는 ask로 두세요.
- [낮음] Claude Code에 설치하면 홈 폴더의 Claude 설정에 써요. 먼저 클론해서 `--plugin-dir`로 재 보세요.

### 바로 시작하려면

설치하지 말고 클론해서 구조와 토큰부터 보세요. 우리 팀 플러그인도 같은 두 명령으로 확인하면 돼요.

```
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins
cd knowledge-work-plugins
claude plugin validate .                                          # 마켓플레이스와 항목 검사
claude --plugin-dir ./engineering plugin details engineering      # 설치 없이 구성과 늘 드는 토큰 보기
```

## 세 줄 요약

- 영업, 고객 지원, PM, 법무 같은 역할마다 스킬과 MCP 커넥터 설정을 한 폴더에 묶은 플러그인 모음이에요. README 표에는 11개가 나오는데 레포 안에는 지금 22개가 있고 스킬은 225개, MCP 서버는 186개예요. `marketplace.json`에는 다른 레포를 커밋 SHA로 고정한 101개까지 더해 123개가 올라 있어요. 코드도 빌드도 없이 마크다운과 JSON뿐이고요.
- 커넥터는 모두 외부 서비스 계정이 있어야 해서 연결하지 않았어요. 대신 가짜 HOME에서 `claude plugin validate`와 `details`를 돌려 보니 22개 모두 검증을 통과했고 세션마다 늘 드는 토큰은 플러그인에 따라 ~133부터 ~8,847까지 벌어졌어요. 커넥터 없이 새 하위 세션에 따르게 한 engineering의 code-review는 합성 React diff에 심어 둔 문제 8개를 모두 찾았어요. design의 accessibility-review도 axe-core가 찾은 위반을 다 잡은 데다 axe가 못 보는 키보드·색 문제까지 찾아냈고요.
- 역할 플러그인은 대부분 영업, 재무, 법무 같은 비개발 직무용이라 FE 개발자가 바로 쓸 만한 건 engineering과 design 정도예요. 오히려 형식 쪽이 더 쓸모 있었어요. `plugin.json` 한 장과 `skills/` 폴더만 있으면 팀 스킬을 묶을 수 있거든요. 같은 틀로 꾸린 예제 FE 팀 플러그인도 검증을 통과했는데 늘 드는 토큰은 ~93이었어요.

> **주의: 이 글은 일부만 직접 실행했고 나머지는 공식 문서·코드·이미지로 정리했어요**
>
> 플러그인의 커넥터는 MCP 서버 186개인데, Slack, HubSpot, Figma, GitHub 같은 외부 서비스 계정과 OAuth 로그인이 있어야 동작해요. Cowork는 데스크톱 앱 화면이고 Claude Code는 플러그인을 설치하면 홈 폴더의 Claude 설정에 써요. 그래서 설치와 연결은 하지 않고 문서로 정리했어요. 직접 돌린 건 레포 구조 스캔, 가짜 HOME에서 설치 없이 돌린 `claude plugin validate`·`details`, 커넥터 없이 도는 스킬 두 개를 합성 입력으로 따라 하기, 그 결과를 axe-core와 headless Chromium으로 확인하기, 예제 팀 플러그인 검증까지예요. Cowork 화면은 공식 블로그 이미지를 썼어요.

Fieldbook에서 그동안 본 도구들은 스킬을 저마다 다른 모양으로 나눠 줬어요. [agency-agents](2026-12-01-agency-agents.html)는 서브에이전트 파일 모음에 설치 스크립트를 붙였고 [Ponytail](2026-12-01-ponytail.html)과 [Understand-Anything](2026-12-01-understand-anything.html)은 Claude Code 플러그인이었죠. [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)는 skills CLI를 썼고요. 그러다 보니 우리 팀 스킬을 묶어 나눠 줄 때 어떤 틀을 기준으로 삼으면 좋을지 궁금해지더라고요. knowledge-work-plugins는 Anthropic이 자기 업무를 바탕으로 만들었다는 역할별 플러그인 모음이라 공식 형식이 실제로 어떻게 쓰이는지 보기 좋은 표본이에요. 2026-12-01 기준으로 별은 37,452개이고 라이선스는 Apache-2.0이에요.

FE 개발자 눈으로 보면 걸리는 게 두 가지예요. 우선 레포 안에 README 표에는 없는 engineering과 design 플러그인이 있는데, 여기에 코드 리뷰와 접근성 감사, 디자인 핸드오프 스킬이 들어 있어요. 다른 하나는 형식이에요. 레거시 화면을 옮길 때 쓰는 as-is/to-be 비교 절차나 사내 공통 컴포넌트 규칙도 이 형식으로 묶을 수 있을지 궁금했거든요.

그래서 레포를 읽어 플러그인 구조부터 그렸어요. 이어서 Claude Code CLI의 검사 명령으로 22개를 재 보고 커넥터 없이 도는 스킬 두 개를 합성 입력에 돌려 봤어요. 끝으로 같은 틀에 맞춰 작은 FE 팀 플러그인을 꾸려 검증까지 해 봤고요.

## 역할마다 스킬과 커넥터를 한 폴더에

README는 플러그인을 "skills, connectors, slash commands, and sub-agents"를 직무 하나에 맞춰 묶은 것이라고 소개해요. Cowork용으로 만들었고 Claude Code와도 호환된다고 적어 뒀고요. 2026-01-30에 나온 공식 블로그 글에 따르면 처음에는 11개를 오픈소스로 내면서 유료 사용자에게 리서치 프리뷰로 열었어요. 그때 플러그인은 "saved locally to your machine", 곧 로컬에 저장하는 방식이었고 조직 단위 공유와 사내 마켓플레이스는 나중에 온다고 했어요.

*[그림] Cowork 입력창에서 Sales 플러그인의 명령과 스킬을 고르는 화면이에요. 직접 띄운 화면이 아니라 공식 이미지예요. 출처: Claude 블로그 "Customize Cowork with plugins"*

README의 한 줄 설명은 "markdown and JSON, no code, no infrastructure, no build steps"예요. 실제로 package.json도 빌드 단계도 없더라고요. 예외라면 bio-research와 data의 몇몇 스킬이 `scripts/`에 파이썬 스크립트를 딸려 보내는 정도예요. 레포 안 22개를 통틀어 26개였는데 bio-research가 25개, data가 1개였어요.

## 문서와 코드로 살피고 가벼운 것만 돌려 봤어요

실험은 Apple M5 Pro 맥, macOS 26.6.2에서 했어요. 14MB짜리 레포는 1.06초 만에 `repos/knowledge-work-plugins`로 클론했고 나머지는 모두 `work/knowledge-work-plugins` 안에 뒀어요. 2.1.333 버전 Claude Code CLI는 `env -i`와 가짜 HOME인 `work/knowledge-work-plugins/home`으로 감쌌어요. 여기에 텔레메트리와 자동 업데이트, 불필요한 트래픽을 끄는 환경변수까지 붙여 돌렸어요. 실제 `~/.claude`에는 아무것도 설치하지 않았고요.

### 마켓플레이스 파일 하나가 목록이에요

플러그인 목록은 레포 루트에 있는 68KB짜리 `.claude-plugin/marketplace.json` 하나예요. 안에는 `name`과 `owner`, `plugins` 배열만 있어요. 항목은 세 가지 모양으로 적는데, 레포 안 폴더를 가리키는 문자열과 다른 레포 전체를 가리키는 `url`, 다른 레포의 하위 폴더를 가리키는 `git-subdir`예요. 바깥 것은 모두 `sha`로 커밋을 고정해 뒀어요. Fieldbook에서 다룬 Modern Web Guidance도 여기 외부 플러그인으로 올라 있더라고요.

```
cd ~/Desktop/Dev/OSS/repos/knowledge-work-plugins
jq '.plugins[]|select(.name=="engineering" or .name=="modern-web-guidance" or .name=="noibu")|del(.description, .homepage)' .claude-plugin/marketplace.json
```

*실행 결과*

```
{
  "name": "noibu",
  "displayName": "Noibu",
  "category": "monitoring",
  "source": {
    "source": "git-subdir",
    "url": "https://github.com/Noibu/ai-plugin.git",
    "path": "src",
    "ref": "main",
    "sha": "9fa2eddc3a86937b7956dedfaab32fac6cabf868"
  }
}
{
  "name": "engineering",
  "displayName": "Engineering",
  "source": "./engineering"
}
{
  "name": "modern-web-guidance",
  "displayName": "Modern Web Guidance",
  "category": "development",
  "source": {
    "source": "url",
    "url": "https://github.com/GoogleChrome/modern-web-guidance.git",
    "sha": "b31dc0a43ff5d19bcf386a3476a216f3b39a6f55"
  }
}
$ source 종류별 개수
git-subdir 42
local 22
url 59
```

바깥 101개를 관리하는 방법은 `.github/workflows`에 들어 있어요. 먼저 `bump-plugin-shas.yml`이 밤마다 바깥 레포의 HEAD를 살펴요. 고정한 SHA보다 앞서 있으면 새 SHA에서 `claude plugin validate`를 돌린 뒤 플러그인마다 `bump/<slug>` PR을 열죠. 그 PR이 합쳐지려면 `scan-plugins.yml`의 `scan` 검사를 통과해야 해요. 이 검사는 Claude가 `.github/policy/prompt.md`의 기준에 따라 플러그인 전체를 읽는 정책 검토예요. 프롬프트는 "You are a security and privacy reviewer"로 시작하는데, 로드되지 않는 `.claude/`나 `scripts/`까지 읽으면서 자격 증명을 빼 가는 코드가 있는지 보라고 적혀 있어요. 레포 안 플러그인은 `check-mcp-urls.yml`이 MCP URL이 살아 있는지 매일 확인하고요.

README에 적힌 "Fork the repo, make your changes, and submit a PR"은 지금 운영과 맞지 않아요. `close-external-prs.yml`이 쓰기 권한 없는 사람의 PR을 모두 닫거든요. 플러그인 제출은 clau.de/plugin-directory-submission에 있는 별도 제출 양식으로 안내하고요.

### 플러그인 하나의 생김새

*[그림] 레포를 읽고 그린 구조도예요. 숫자는 레포 안 플러그인 22개를 센 값이고 토큰은 claude plugin details가 낸 추정치예요. HTML로 그린 뒤 headless Chromium으로 캡처했어요.*

`plugin.json`은 작아요. engineering 것은 `name`, `version`, `description`, `author` 네 키가 전부인데, 22개 중 16개가 딱 이 네 키만 써요. 플러그인 만들기 스킬인 `create-cowork-plugin`의 참고 문서에는 필수 필드가 `name` 하나라고 적혀 있어요.

플러그인의 중심은 `skills/<이름>/SKILL.md`예요. 225개 모두 머리말에 `name`과 `description`이 있고 74개에는 `argument-hint`가, 27개에는 `user-invocable: false`가 더 붙어요. 이 둘이 스킬을 두 종류로 갈라요. `argument-hint`가 있으면 사람이 불러서 시키는 작업이에요. 예를 들어 engineering의 code-review는 `"<PR URL, diff, or file path>"`를 받고 Claude Code에서 `/engineering:code-review`로 부르죠. `user-invocable: false`인 스킬은 Claude가 알아서 참고하는 배경 지식이에요. data의 `sql-queries`나 productivity의 `memory-management`가 그래요.

README는 아직 직접 부르는 명령인 `commands/`와 자동으로 쓰는 지식인 `skills/`를 나눠 설명해요. 하지만 실제로 `commands/`가 남은 곳은 product-management와 pdf-viewer, 파트너 플러그인 셋뿐이고 합쳐 15개예요. `create-cowork-plugin` 스킬은 `commands/`를 "Legacy"라 부르면서 새 플러그인은 `skills/*/SKILL.md`로 쓰라고 해요. Cowork 화면도 둘을 하나의 "Skills"로 보여 준다고 적혀 있고요.

커넥터는 플러그인 루트의 `.mcp.json`에 적어요. 22개를 합치면 186개인데 그중 185개가 원격 `"type": "http"`예요. 로컬 프로세스로 뜨는 건 pdf-viewer의 `npx -y @modelcontextprotocol/server-pdf --stdio` 하나뿐이었어요. engineering 것을 열어 보면 이래요.

*실행 결과*

```
$ jq -c ".mcpServers|to_entries[]|{(.key): .value}" engineering/.mcp.json
{"slack":{"type":"http","url":"https://mcp.slack.com/mcp","oauth":{"clientId":"1601185624273.8899143856786","callbackPort":3118}}}
{"linear":{"type":"http","url":"https://mcp.linear.app/mcp"}}
{"asana":{"type":"http","url":"https://mcp.asana.com/v2/mcp"}}
{"atlassian":{"type":"http","url":"https://mcp.atlassian.com/v1/mcp"}}
{"notion":{"type":"http","url":"https://mcp.notion.com/mcp"}}
{"github":{"type":"http","url":"https://api.githubcopilot.com/mcp/"}}
{"pagerduty":{"type":"http","url":"https://mcp.pagerduty.com/mcp"}}
{"datadog":{"type":"http","url":"https://mcp.datadoghq.com/api/unstable/mcp-server/mcp"}}
{"google calendar":{"type":"http","url":""}}
{"gmail":{"type":"http","url":""}}
```

그런데 `google calendar`와 `gmail`은 URL이 비어 있어요. sales의 `CONNECTORS.md`는 이런 서버를 Claude의 커넥터 설정에서 연결하라고 해요. 참고 문서에는 서버 이름이 커넥터 디렉터리 항목 이름과 같으면 URL과 같은 것으로 본다고 적혀 있고요. Slack만 `oauth`에 공개 client ID와 로컬 콜백 포트 `3118`을 넣어 뒀어요.

마지막 조각은 `CONNECTORS.md`와 `~~` 자리표시자예요. 스킬 본문은 도구를 이름 대신 범주로 불러요. "GitHub" 대신 `~~source control`, "Jira" 대신 `~~project tracker`라고 쓰는 식이죠. 범주마다 어떤 서버가 들어 있고 다른 선택지는 뭔지는 `CONNECTORS.md`가 표로 정리해 둬요. 덕분에 GitHub 대신 GitLab을 쓰는 팀도 스킬 본문은 그대로 두고 커넥터만 바꾸면 돼요. 스킬도 이걸 전제로 쓰여 있어요. code-review는 "STANDALONE (always works)"과 "SUPERCHARGED (when you connect your tools)"를 나눈 상자를 두고 커넥터가 있을 때만 하는 일은 "If Connectors Available" 절에 따로 모아 뒀거든요.

### 22개를 한 표로

폴더를 세는 짧은 스크립트 `scripts/structure.py`를 돌렸어요. 파일을 읽기만 해요.

```
python3 -I work/knowledge-work-plugins/scripts/structure.py repos/knowledge-work-plugins work/knowledge-work-plugins/logs/structure.json
```

*실행 결과*

```
marketplace entries: 123  local: 22  external: 101
plugin                       R11 ver     skill hint cmd agt hook mcp empty   ~~  descB xtra files     KB
productivity                 y   1.3.1       4    1   0   0    0   9     2    2   1025    0    10    134
…
sales                        y   2.1.0      36    3   0   0    0  23     3    0  12893    0    41    382
…
engineering                  -   1.2.0      10    6   0   0    0  10     2   17   2657    0    14     35
…
design                       -   1.2.0       7    6   0   0    0   9     2   13   1925    0    11     32
…
small-business               -   1.35.3     44    0   0   0    0  35     0    0   9522  152   214   1288
…
zoom-plugin                  -   1.1.0      30    4   0   0    0   3     0    0   6698  637   702   4089
…
README 11: skills=101 commands=1 mcp=108 agents=0 hooks=0
all local: skills=225 commands=15 mcp=186 agents=5 hooks=0
SKILL.md frontmatter keys: {'name': 225, 'description': 225, 'argument-hint': 74, 'allowed-tools': 44, 'user-invocable': 30, 'triggers': 19, 'compatibility': 4, 'version': 2}
commands frontmatter keys: {'description': 15, 'argument-hint': 10}
mcp types: {'http': 185, 'stdio': 1}
```

*[그림] scripts/render\_table.py로 로그에서 바로 뽑은 표예요. 늘 드는 토큰은 small-business가 ~8,847, sales가 ~3,286으로 크게 튀어요. 분홍 줄은 FE와 가까운 engineering과 design이에요.*

레포 안에는 README 표의 11개 말고도 Anthropic 플러그인 6개와 파트너가 만든 5개가 더 있어요. 6개는 engineering, human-resources, design, operations, small-business, pdf-viewer로, 첫 공개 글의 11개 목록에도 없던 것들이에요. 서브에이전트는 brand-voice에만 5개 있고 훅은 22개 중 어디에도 없어요. 역할 플러그인의 무게가 거의 스킬과 커넥터에 실려 있다는 얘기죠. 가장 큰 small-business는 버전 1.35.3에 스킬 44개, MCP 서버 35개예요.

문서가 코드보다 뒤처진 곳도 눈에 띄었어요. design의 README는 명령을 `/critique`, `/handoff`, `/accessibility`로 소개하는데 실제 스킬 폴더 이름은 `design-critique`, `design-handoff`, `accessibility-review`예요.

### claude plugin validate와 details로 재 보기

Claude Code CLI에는 플러그인을 설치하지 않고 검사하는 명령이 두 개 있어요. `claude plugin validate <path>`는 마켓플레이스나 플러그인 폴더의 형식을 검사해요. `claude plugin details <name>`은 구성 목록과 예상 토큰 비용을 보여 주고요. `details`는 원래 설치된 플러그인 이름을 받는데, 전역 옵션 `--plugin-dir`로 폴더를 넘기면 설치 없이 읽어요. 처음에는 `--plugin-dir`를 `details` 뒤에 붙였다가 `error: unknown option '--plugin-dir'`를 만났어요. `claude` 바로 뒤로 옮기니 되더라고요.

```
W=~/Desktop/Dev/OSS/work/knowledge-work-plugins; R=~/Desktop/Dev/OSS/repos/knowledge-work-plugins
$W/scripts/cc.sh --plugin-dir $R/engineering plugin details engineering   # cc.sh = env -i + 가짜 HOME으로 claude 실행
```

*실행 결과*

```
engineering 1.2.0
…
Component inventory
  Skills (10)  architecture, code-review, debug, deploy-checklist, documentation, incident-response, standup, …
  Agents (0)
  Hooks (0)
  MCP servers (10)  slack, linear, asana, atlassian, notion, github, pagerduty, datadog, google calendar, gmai …
…
Projected token cost
  Always-on:   ~695 tok   added to every session

Per-component (rounded)
  component          always-on  on-invoke
  documentation            ~70       ~300
  incident-response        ~70      ~1.2k
  code-review              ~70       ~840
…
  debug                    ~70       ~800

  On-invoke cost is paid each time a skill or agent fires.
  Token counts are estimates and may differ from actual usage.
```

"Always-on"은 세션을 시작할 때부터 스킬마다 `name`과 `description`이 들어가는 몫이에요. "on-invoke"는 스킬을 부를 때 읽는 본문이고요. engineering은 스킬 10개 설명으로 매 세션 ~695 토큰을 쓰고 code-review를 부르면 ~840이 더 들어요. MCP 도구 스키마는 연결할 때 정해지기 때문에 이 숫자에 빠져 있어요. 22개를 같은 방식으로 재 보니 apollo의 ~133부터 small-business의 ~8,847까지 벌어졌어요. small-business를 켜 두면 한 번도 부르지 않아도 매 세션 9천 토큰 가까이 들어가는 셈이죠.

`validate`는 마켓플레이스와 플러그인 22개 모두 통과했어요. 경고는 셋이었어요. 마켓플레이스 자체에 `description`이 없었고 Slack 파트너 플러그인은 루트의 `CLAUDE.md`가 "not loaded as project context"라는 경고를 받았어요. brand-voice는 마켓플레이스 항목 버전 1.0.0과 `plugin.json` 버전 1.1.0이 서로 달라서 경고가 붙었고요. 결과에 영향은 없는 "plugin directory checks"도 따라붙는데, 22개 모두 아이콘이 없고 20개는 `privacyPolicyUrl`이 없다고 나왔어요. 한 번 도는 데 0.09~0.18초라 CI에 넣기에도 부담이 없어요.

### 커넥터 없이 스킬 따라 하기 ① engineering의 code-review

engineering 스킬은 붙여 넣은 diff나 설명만으로도 돈다고 적혀 있어요. 정말 그런지 보려고 합성 diff를 하나 준비했어요. 레거시 회원관리 화면을 React로 옮기는 중이라고 치고 짠 67줄짜리 변경인데, 14줄짜리 `src/api/members.js`와 43줄짜리 `src/components/MemberSearch.jsx`를 새로 더해요. 여기에 FE 코드 리뷰에서 흔히 보는 문제 8개를 일부러 심어 뒀어요.

```
+export async function searchMembers(keyword) {
+  const res = await fetch('/api/members?name=' + keyword);
+  return res.json();
+}
…
+export function highlight(text, keyword) {
+  return text.replace(keyword, `<mark>${keyword}</mark>`);
+}
…
+  useEffect(() => {
+    if (keyword.length < 1) return;
+    searchMembers(keyword).then(async (list) => {
+      for (const m of list) {
+        m.grade = (await getGrade(m.id)).grade;
+      }
+      setMembers(list);
+    });
+  }, [keyword]);
…
+          <div
+            key={i}
+            className="row"
+            onClick={() => onSelect(m)}
+          >
+            <span dangerouslySetInnerHTML={{ __html: highlight(m.name, keyword) }} />
+            <span style={{ color: m.grade === 'VIP' ? '#f5a623' : '#bbbbbb' }}>
+              ●
+            </span>
```

입력을 만든 제가 직접 리뷰하면 답을 알고 보는 셈이라 같은 모델인 Claude Opus 5.5의 새 하위 세션에 맡겼어요. 세션에는 `SKILL.md`와 `CONNECTORS.md`, diff 경로만 주고 "사용자가 `/engineering:code-review <diff 경로>`를 입력했다, 커넥터는 하나도 없다, 다른 파일은 읽지 말라"고 일렀어요. 다만 플러그인 런타임이 스킬을 넣어 준 게 아니라 세션이 파일을 읽고 따른 방식이라는 점은 한계예요.

*실행 결과*

```
## Code Review: member-search.diff (`src/api/members.js`, `src/component …

### Summary
레거시 회원관리 화면을 React로 옮기면서 회원 검색 API 모듈과 검색 컴포넌트를 새로 추가하는 변경입니다. 코드는 짧고 읽기 …
…
### Critical Issues
| # | File | Line | Issue | Severity |
|---|------|------|-------|----------|
| 1 | `src/components/MemberSearch.jsx` | 32 | **XSS.** `highlight()`(`m …
| 2 | `src/api/members.js` | 3 | `'/api/members?name=' + keyword`로 검색어를 …
| 3 | `src/components/MemberSearch.jsx` | 8-16 | **경쟁 상태.** 키를 입력할 때마다 요 …
| 4 | `src/components/MemberSearch.jsx` | 11-13 | **N+1.** 검색 결과마다 `getG …
| 5 | `src/api/members.js` | 4, 9 | **에러 처리 없음.** `fetch`는 4xx/5xx 응답에서 …
…
### Verdict
**Request Changes**

Critical 1번(XSS)은 병합 전에 반드시 고쳐야 합니다. 2~5번도 이번 변경에서 함께 고치길 권합니다. 연결된 도구가 …
```

결과는 템플릿 그대로 Summary, Critical Issues 표, Suggestions 표, What Looks Good, Verdict 순서였고 판정은 Request Changes였어요. 세션은 162.9초 동안 도구를 4번 불렀는데 읽기가 3번, 쓰기가 1번이었어요. 보고한 토큰은 63,025였고요. 심어 둔 문제와 맞춰 보면 이래요.

| 심어 둔 문제 | 리뷰 결과 |
| --- | --- |
| `dangerouslySetInnerHTML`로 이름을 강조(XSS) | Critical #1, 🔴 Critical. 서버 데이터인 이름이 저장형 XSS가 된다고 지적하고 React 노드로 바꾸라고 함 |
| 회원마다 `getGrade`를 `await`로 차례로 호출(N+1) | Critical #4, 🟠 High. 일괄 조회 API나 `Promise.all` 제안 |
| `useEffect`에 취소·무시 처리 없음(경쟁 상태) | Critical #3, 🟠 High. `ignore` 플래그 cleanup이나 `AbortController` |
| `res.ok` 확인과 `.catch` 없음 | Critical #5, 🟠 High |
| `key={i}` | Suggestion #5, Correctness |
| 클릭할 수 있는 `div` 행 | Suggestion #8, Maintainability |
| placeholder만 있는 입력칸 | Suggestion #8, Maintainability |
| 등급을 색 점으로만 구분 | Suggestion #9, Maintainability |

심어 둔 8개를 모두 찾았고 심지 않은 문제까지 더 찾아냈어요. Suggestions는 12개였어요. 검색어를 `encodeURIComponent` 없이 붙인 것(High), 검색어를 지워도 목록이 남는 것, 한글 IME 조합 중에도 요청이 나가는 것, 결과 상한이 없는 것, 테스트가 없는 것까지 들어 있었죠. 마지막 줄에는 연결된 도구가 없어서 팀 코딩 표준과 요구사항, CI 결과는 확인하지 못했다고 적혀 있었고요.

세션이 알아서 메워야 했던 곳도 있었어요. 본문의 `Review the provided code changes: @$1`은 채워 줄 런타임이 없어서 사용자가 준 경로를 직접 읽었어요. 템플릿의 심각도 예시가 `🔴 Critical` 하나뿐이라 `🟠 High`는 세션이 스스로 더했고요. FE 눈으로 보면 아쉬운 점이 하나 더 있어요. 스킬의 리뷰 축이 Security, Performance, Correctness, Maintainability 넷뿐이어서 접근성 문제 셋이 모두 "Maintainability"로 분류됐거든요. 이 스킬을 FE 팀용으로 고친다면 Accessibility 축부터 더해야 해요.

### 커넥터 없이 스킬 따라 하기 ② design의 accessibility-review와 axe-core

이번에는 같은 컴포넌트가 '김'을 검색한 뒤 그리는 마크업을 손으로 옮겨 정적 HTML로 떠 놨어요. 그리고 design 플러그인의 accessibility-review를 앞과 같은 방식으로 새 하위 세션에 따르게 했어요. 사용자 말로는 "행을 누르면 회원 상세로 가요. 점 색은 등급(주황=VIP, 회색=일반)이에요"를 덧붙였고요. 브라우저나 스크린리더, 스캐너는 주지 않았고 대비 계산용 python3 한 줄만 허용했어요.

*[그림] 감사에 쓴 합성 화면을 headless Chromium으로 캡처했어요. 입력칸이 목록보다 넓게 삐져나온 것도 감사에서 나온 문제인데, padding이 폭에 더해져서 그래요.*

*실행 결과*

```
## Accessibility Audit: 회원 검색 (member-search.html)
**Standard:** WCAG 2.1 AA | **Date:** 2026-12-01
…
### Summary
**Issues found:** 13 | **Critical:** 2 | **Major:** 5 | **Minor:** 6
…
#### Operable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | 결과 행이 `div`라서 Tab으로 도달할 수 없고 Enter나 Space로 열 수도 없습니다. 행 클릭이 회원 상세로 …
| 2 | 입력창에 `outline: none`이 있고 `:focus` 대체 스타일이 없어서 키보드 포커스 위치가 보이지 않습니다 …
```

감사 결과는 13건으로 Critical 2건, Major 5건, Minor 6건이었어요. Critical 둘은 모두 행 문제예요. 행이 `div`라서 Tab으로 갈 수 없고(2.1.1) 누를 수 있는 항목이라는 역할과 이름도 없어요(4.1.2). 212.6초 동안 도구를 5번 불렀고 토큰은 69,672였어요. 그다음 같은 페이지에 axe-core 4.14.0을 headless로 돌려 맞춰 봤어요. 규칙은 WCAG 2.0·2.1 A/AA와 best-practice를 썼어요.

```
uv run --quiet --with playwright==1.63.0 python -I work/knowledge-work-plugins/scripts/axe_check.py \
    work/knowledge-work-plugins/sample/member-search.html work/knowledge-work-plugins/pkg/package/axe.min.js
```

*실행 결과*

```
axe-core 4.14.0 | passes=10 violations=4 incomplete=1
- color-contrast [serious] wcag2aa,wcag143 nodes=3
    .row:nth-child(1) > span:nth-child(3): Fix any of the following: |   Element has insufficient color contrast of 2.84 (foreground color: …
…
- landmark-one-main [moderate]  nodes=1
    html: Fix all of the following: |   Document does not have a main landmark
- page-has-heading-one [moderate]  nodes=1
    html: Fix all of the following: |   Page must have a level-one heading
- region [moderate]  nodes=1
    .member-search: Fix any of the following: |   Some page content is not contained by landmarks
? incomplete color-contrast nodes=3
Tab stops: ['INPUT', 'BODY', 'INPUT', 'BODY', 'INPUT', 'BODY']
rows: [{'tabindex': None, 'role': None}, {'tabindex': None, 'role': None}, {'tabindex': None, 'role': None}]
input: {'labels': 0, 'ariaLabel': None, 'placeholder': '이름'}
```

| 문제 | accessibility-review (코드만 읽음) | axe-core 4.14.0 · headless 확인 |
| --- | --- | --- |
| 숫자 `#999` 글자 대비 | 2.85:1, Major (1.4.3) | 2.84, serious |
| `main`·`h1`·랜드마크 없음 | Minor (1.3.1) | 위반 3건, moderate |
| `div` 행에 키보드로 못 감 | Critical (2.1.1, 4.1.2) | 규칙으로는 못 잡음. Tab을 눌러 보니 `INPUT` → `BODY`로 행에 가지 않음 |
| placeholder만 있는 입력칸 | Major (3.3.2) | 통과 처리(`non-empty-placeholder`) |
| 등급을 색으로만 구분 | Major (1.4.1), 두 색 사이 대비 1.06:1 | 못 잡음 |
| 등급 점 대비 | 2.03:1, 1.92:1, Minor (1.4.11) | 판단 보류(기호만 있는 요소) |
| 입력칸 `outline: none` | Major (2.4.7) | 못 잡음. 포커스 뒤 `outlineStyle: none`, `boxShadow: none` |
| 입력칸 테두리 `#ddd` | 1.36:1, Major (1.4.11) | 못 잡음 |
| 320px 폭 리플로 | Minor (1.4.10), 계산상 426px 필요 | 320px 창에서 `scrollWidth=402`로 가로 스크롤 생김 |

axe가 찾은 위반은 감사도 모두 잡아냈어요. 거기에 axe가 규칙으로는 못 보는 키보드, 색, 포커스, 테두리 문제를 더 찾았고요. 감사가 코드만 보고 추론한 포커스와 리플로도 headless로 확인해 보니 맞았어요. 리플로에 필요한 폭은 계산으로는 426px, 실제로는 402px로 조금 달랐지만 가로 스크롤이 생긴다는 결론은 같았어요. 감사 스스로도 Keyboard Navigation과 Screen Reader 표는 "마크업 기반 예상치"라고 밝혀 뒀어요. VoiceOver로 직접 들어 보지는 않았어요.

스킬 쪽 오류도 하나 나왔어요. 스킬의 "WCAG 2.1 AA Quick Reference"가 `2.5.5 Touch target >= 44x44`를 AA 목록에 넣어 뒀는데, WCAG 2.1에서 2.5.5는 AAA거든요. 하위 세션이 이 점을 알아채고 Minor로 낮춰 보고했어요. 이런 기준표는 스킬을 그대로 믿기보다 팀에서 한 번 검토해 둬야 해요.

### FE 팀 플러그인을 같은 틀로 만들어 보기

이제 형식을 빌려 와 볼 차례예요. 레거시 화면 이관을 맡은 FE 팀이라고 치고 스킬 두 개를 묶은 작은 플러그인과 그걸 담는 사내 마켓플레이스를 `work/` 안에 꾸렸어요. `screen-compare`는 as-is와 to-be URL을 받아 같은 순서로 비교하는 명령형 스킬이에요. 비교 순서는 `references/checklist.md`로 따로 뺐어요. `component-rules`는 `user-invocable: false`로 둔 사내 컴포넌트 규칙인데, 위에서 리뷰가 잡은 문제들을 그대로 규칙으로 옮겼어요. placeholder만 있는 입력칸, `div` 행, 색으로만 구분하는 표시, `dangerouslySetInnerHTML` 같은 것들이요. `.mcp.json`에는 [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html) 글에서 확인한 안전한 인자로 stdio 서버 하나를 넣었고요.

```
fe-team-marketplace/
├── .claude-plugin/marketplace.json        # plugins: [{ "name": "fe-team", "source": "./plugins/fe-team" }]
└── plugins/fe-team/
    ├── .claude-plugin/plugin.json         # name, version, description, author
    ├── .mcp.json                          # chrome-devtools: npx -y chrome-devtools-mcp@1.14.0 --headless --isolated …
    └── skills/
        ├── screen-compare/SKILL.md        # argument-hint: "<as-is URL> <to-be URL> [screen name]"
        │   └── references/checklist.md
        └── component-rules/SKILL.md       # user-invocable: false
```

```
---
name: screen-compare
description: Compare a legacy (as-is) screen with its rewritten (to-be) screen step by step. Use when the user says "as-is랑 to-be 비교해 줘", "이 화면 이관 검증", "레거시 화면이랑 똑같이 동작해?", or gives two URLs of the same screen.
argument-hint: "<as-is URL> <to-be URL> [screen name]"
---

# /screen-compare

Compare the two screens in $ARGUMENTS with the same steps on both sides.

1. Open both URLs headless with the `chrome-devtools` server. Never open a visible window.
2. For each step in `references/checklist.md`, do the same action on both screens and record: visible fields and buttons, grid columns and row count, messages, and the network request (path, parameters, row count in the response).
3. Report a table: step | as-is | to-be | same? Put differences first. Mark a difference as "기능", "UI", or "성능".
4. Read only. If a step would save, delete, or send data, stop and ask.
```

설치도 실행도 하지 않고 검사만 했어요.

*실행 결과*

```
$ claude plugin validate fe-team-marketplace
…
✔ Validation passed
…
$ claude plugin validate fe-team-marketplace/plugins/fe-team
…
Provides:

  ❯ mcpServers: chrome-devtools stdio npx ["-y","chrome-devtools-mcp@1.14.0","--headless","--isolated","--no-usage-stati …
  ❯ skills: fe-team:component-rules
  ❯ skills: fe-team:screen-compare

Hosts not read for: mcpServers (1), skills (2)
Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
…
✘ Found 2 problems the plugin directory refuses a submission for:
…
  ❯ README.md: README missing (README_MISSING). This plugin has no README.md. People who install it and the directory's …
…
  ❯ LICENSE: License missing (LICENSE_MISSING). This plugin has no LICENSE file and plugin.json has no `license`. The di …
…
✔ Validation passed
…
$ claude --plugin-dir fe-team-marketplace/plugins/fe-team plugin details fe-team
…
Component inventory
  Skills (2)  component-rules, screen-compare
  Agents (0)
  Hooks (0)
  MCP servers (1)  chrome-devtools  (tool schemas resolved at runtime; not counted)
…
Projected token cost
  Always-on:   ~93 tok   added to every session
…
  component        always-on  on-invoke
  screen-compare         ~60       ~150
  component-rules        ~40        ~80
```

마켓플레이스와 플러그인 모두 통과했고 늘 드는 토큰은 ~93이었어요. README와 LICENSE가 없다는 지적은 공개 디렉터리에 제출할 때만 필요한 거라 사내용이면 신경 쓰지 않아도 돼요. `Hosts not declared`는 이 플러그인이 어디로 나가는지 `plugin.json`의 `network.hosts`에 적어 두라는 권고예요. 실제 MCP 서버는 띄우지 않았어요. `details`에도 "tool schemas resolved at runtime; not counted"라고만 나왔어요.

### 문서로만 본 설치와 Cowork

README에 따르면 Cowork에서는 claude.com/plugins에서 설치해요. Claude Code에서는 마켓플레이스를 더한 뒤 플러그인을 골라 설치하고요. 그러면 `/sales:call-prep`처럼 `플러그인:스킬` 이름으로 부를 수 있어요. `validate`가 내놓은 조언에는 Claude Code 2.1.275부터 한 번에 되는 `/plugin install bio-research --marketplace anthropics/knowledge-work-plugins` 형식도 있었어요. 두 방법 모두 홈 폴더의 Claude 설정에 쓰는 명령이라 실행하지는 않았어요.

```
claude plugin marketplace add anthropics/knowledge-work-plugins     # README (실행 안 함)
claude plugin install engineering@knowledge-work-plugins            # README의 sales 예를 engineering으로 바꿈 (실행 안 함)
```

*[그림] Cowork의 플러그인 화면이에요. 플러그인마다 Commands, Skills, Agents, Connectors로 나뉘고 스킬에 든 파일까지 볼 수 있어요. 이것도 공식 이미지예요. 출처: Claude 블로그 "Customize Cowork with plugins"*

Cowork 쪽 손질은 cowork-plugin-management 플러그인이 맡아요. `cowork-plugin-customizer` 스킬은 Cowork의 `mnt/.local-plugins`에서 플러그인을 찾아 `~~` 자리표시자를 실제 도구 이름으로 바꿔요. `~~Jira`를 `Asana`로 바꾸는 식이죠. 플러그인을 찾지 못하면 "Customizing plugins is currently only available in the desktop app's Cowork mode"라고 하고 멈추라고 적혀 있어요. `create-cowork-plugin`은 대화로 플러그인을 설계한 뒤 zip으로 묶은 `.plugin` 파일을 넘겨 줘요. `claude plugin validate`를 쓸 수 없으면 같은 항목을 손으로 확인하라고 하고요.

영업 플러그인처럼 바깥 서비스에 쓰는 스킬도 있어요. sales README에 따르면 스킬이 "update CRM records, create email drafts or send email, post to chat and book meetings"를 할 수 있어요. 스킬 규칙에는 사용자가 요청한 동작을 플러그인이 스스로 거절하지 말고 권한은 각 커넥터의 allow, ask, block 설정에 맡기라고 적혀 있고요. 예약 실행에서는 보내기·쓰기 도구를 ask로 두라고 README가 권해요.

## 써 보니

### 좋았던 점

- 형식이 작아요. `plugin.json` 네 키와 폴더 몇 개면 충분하고 `validate`와 `details`가 0.1~0.2초 만에 구조와 토큰 비용을 보여 줘요. 설치 없이 `--plugin-dir`로 잴 수 있으니 CI에 넣기도 쉽고요.
- 스킬이 커넥터 없이도 돌아요. 붙여 넣은 diff와 HTML만 줬는데도 두 스킬 모두 쓸 만한 결과를 냈어요. 리뷰는 심어 둔 문제 8개를 다 찾았고 접근성 감사는 axe가 찾은 것을 모두 포함했죠.
- `~~category`와 `CONNECTORS.md` 덕분에 도구 이름이 스킬 본문에서 떨어져 있어요. 팀마다 쓰는 도구가 달라도 스킬은 함께 쓸 수 있어요.
- 바깥 플러그인을 SHA로 고정해 두고 올릴 때마다 `validate`와 Claude 정책 검사를 거치게 하는 운영 방식이 레포에 그대로 드러나 있어요. 사내 마켓플레이스를 꾸릴 때 참고하기 좋아요.

### 아쉬웠던 점

- 문서가 코드를 못 따라가요. README는 11개 플러그인과 `commands/` 구조, 포크 PR 기여를 이야기하지만 실제로는 22개가 있어요. `commands/`는 다섯 플러그인에만 남았고 외부 PR은 자동으로 닫히고요. design README의 명령 이름도 실제 스킬 이름과 달라요.
- 늘 드는 토큰이 플러그인마다 크게 달라요. small-business가 ~8,847, sales가 ~3,286이에요. 역할 플러그인을 여러 개 켜 두면 쓰지 않는 스킬 설명까지 매 세션에 들어가요.
- 스킬 내용도 한 번 검토해야 해요. accessibility-review는 AAA 기준인 2.5.5를 AA 목록에 넣어 뒀고 code-review에는 접근성 축이 없거든요.
- 정작 플러그인의 핵심인 커넥터 연동은 모두 외부 계정이 있어야 해서 이번에는 확인하지 못했어요.

> **주의: 플러그인 하나에 원격 MCP 서버가 수십 개, 쓰기 권한은 커넥터 설정에 달려 있어요**
>
> sales 하나의 `.mcp.json`에 원격 서버가 23개, small-business에는 35개가 있어요. 문서에 따르면 쓸 때 각 서비스에 OAuth로 로그인하는데, 영업 스킬은 메일 발송과 CRM 수정, 채팅 게시, 회의 예약까지 해요. 스킬은 사용자가 요청한 동작을 스스로 막지 않고 권한을 커넥터의 allow·ask·block 설정에 맡겨요. 그러니 쓰기 도구는 ask로 두세요. 역할 플러그인을 통째로 켜기 전에는 `claude plugin validate`의 `Hosts:` 줄로 어디에 붙는지, `details`로 매 세션 토큰이 얼마나 드는지 먼저 보세요.

## 어디에 써먹을 수 있을까

### 팀 스킬을 플러그인 하나로 묶어 사내 마켓플레이스에 두기 (해 봤어요)

화면 비교 절차와 사내 컴포넌트 규칙, 리뷰 체크리스트를 스킬로 쓰고 `plugin.json`과 `marketplace.json` 한 장씩으로 묶으면 팀원 누구나 `/fe-team:screen-compare` 같은 이름으로 같은 절차를 불러 쓸 수 있어요. 이번에는 `validate`와 `details`까지만 했고 실제 설치와 실행은 하지 않았어요. 명령형 스킬은 `argument-hint`로, 늘 참고할 규칙은 `user-invocable: false`로 나누는 요령은 이 레포에서 배웠어요.

### to-be 화면 PR에 code-review와 accessibility-review 걸기 (합성 입력으로 해 봤어요)

둘 다 커넥터 없이 diff와 HTML만으로 돌았어요. 다만 그대로 쓰기보다는 팀 버전으로 고쳐 쓰는 게 좋아요. code-review에는 Accessibility 축과 사내 컴포넌트 규칙을 더하고 accessibility-review의 기준표는 WCAG 수준을 바로잡는 식으로요. 스킬 본문도 짧아서 고치기 쉬워요. code-review가 ~840 토큰 정도거든요.

### 스킬 결과를 axe와 headless로 맞춰 보기 (해 봤어요)

감사 스킬은 코드를 읽고 추론하는 반면 axe는 렌더링된 화면을 규칙으로 봐요. 이번처럼 둘을 나란히 두면 axe가 놓친 키보드·색 문제는 스킬이 채워 줘요. 스킬이 추론만 한 포커스·리플로는 headless가 확인해 주고요. 이때 쓴 스크립트는 `work/knowledge-work-plugins/scripts/axe_check.py`와 `verify_predictions.py`예요.

### CI에서 플러그인 형식과 토큰 예산 지키기 (아이디어)

이 레포는 바깥 플러그인을 올릴 때 `claude plugin validate`를 돌려요. 팀 플러그인 레포에서도 `validate --strict`와 `details`의 Always-on 값을 CI에 넣어 두면 스킬 설명이 불어나는 걸 잡을 수 있어요. 이번에는 명령이 빠르다는 데까지만 확인했어요.

### 여러 팀이 도구만 바꿔 같은 스킬 쓰기 (아이디어)

팀마다 이슈 트래커나 위키가 다르다면 스킬 본문에는 `~~project tracker`처럼 범주만 적고 대응표는 `CONNECTORS.md`에 두면 돼요. 직접 해 보지는 않았어요.

## 마치며

knowledge-work-plugins는 FE 도구라기보다 Anthropic이 플러그인 형식을 어떻게 쓰는지 보여 주는 큰 예제예요. 역할 플러그인은 대부분 영업, 재무, 법무 같은 비개발 직무용인 데다 커넥터는 외부 계정이 있어야 해서 FE 개발자가 바로 켤 일은 많지 않아요. 그래도 engineering과 design의 스킬은 커넥터 없이도 합성 입력에서 제 몫을 했어요. 형식 자체도 작고 검사 도구까지 있어서 팀 스킬을 묶는 틀로 빌려 오기 좋았고요.

시작은 설치 말고 클론으로 하세요. `validate`와 `details`로 구조와 토큰부터 보면 돼요. 우리 팀 플러그인도 같은 두 명령으로 확인하면 되고요.

```
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins
cd knowledge-work-plugins
claude plugin validate .                                          # 마켓플레이스와 항목 검사
claude --plugin-dir ./engineering plugin details engineering      # 설치 없이 구성과 늘 드는 토큰 보기
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Claude Code 2.1.333, Node 22.23.3, uv 0.11.32, Playwright 1.63.0(headless Chromium), axe-core 4.14.0. 스킬 따라 하기는 Claude Opus 5.5 하위 세션 2개 |
| 설치·첫 실행까지 | 클론 1.06초. 설치는 하지 않음. `validate` 0.13~0.18초, `details` 0.09초. 하위 세션 code-review 162.9초, accessibility-review 212.6초 |
| 필요한 것 | 읽고 검사하는 데는 Claude Code CLI만. 커넥터를 쓰려면 각 서비스 계정과 OAuth 로그인(키 필요, 이번엔 안 함). Cowork는 데스크톱 앱 |
| 라이선스 · 스타 | Apache-2.0 · ★ 37,452, 포크 4,171 (2026-12-01). 레포 생성 2026-01-23, 릴리스·태그 없음 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/knowledge-work-plugins` (14MB, depth 1, 0f94653) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/knowledge-work-plugins` (5.9MB: axe-core 4.0MB, 캡처·공식 이미지 1.5MB, 로그 228KB, 예제 팀 플러그인 24KB, 가짜 HOME 8KB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 axe-core 패키지 캐시, uv·Playwright 캐시. claude CLI는 가짜 HOME으로만 돌렸고 그 안에 `.claude.json`(304B)과 백업 하나가 생겼어요. 실제 `~/.claude`는 바꾸지 않았어요. 서버는 띄우지 않았어요(포트 5740~5749 사용 안 함). |
| 이미지 출처 | `shots/official/cowork-plugin-menu.png`, `cowork-plugin-browser.png`: [Claude 블로그 "Customize Cowork with plugins"](https://claude.com/blog/cowork-plugins)(2026-01-30)의 이미지(assets.claude.com, 별도 라이선스 표기 없는 공식 이미지). 앞의 것은 원본 크기, 뒤의 것은 3840px에서 1920px로 줄였어요. 나머지 그림은 직접 만든 HTML을 headless로 캡처했어요. 목록은 `work/knowledge-work-plugins/image-sources.txt` |

```
W=~/Desktop/Dev/OSS/work/knowledge-work-plugins; R=~/Desktop/Dev/OSS/repos/knowledge-work-plugins
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins $R
gh api repos/anthropics/knowledge-work-plugins                     # 스타·라이선스
python3 -I $W/scripts/structure.py $R $W/logs/structure.json       # 22개 구조 스캔
$W/scripts/cc.sh --plugin-dir $R/<dir> plugin details <name>       # 22개 각각. cc.sh = env -i + HOME=$W/home + 텔레메트리 끔
$W/scripts/cc.sh plugin validate $R; $W/scripts/cc.sh plugin validate $R/<dir>
# 하위 세션 2개: SKILL.md + CONNECTORS.md + 입력 경로만 주고 커넥터 없음 → logs/10-*.md, logs/11-*.md
npm pack axe-core@4.14.0 --ignore-scripts && tar -xzf …             # $W/pkg
uv run --quiet --with playwright==1.63.0 python -I $W/scripts/axe_check.py $W/sample/member-search.html $W/pkg/package/axe.min.js
uv run --quiet --with playwright==1.63.0 python -I $W/scripts/verify_predictions.py $W/sample/member-search.html
$W/scripts/cc.sh plugin validate $W/fe-team-marketplace; $W/scripts/cc.sh --plugin-dir $W/fe-team-marketplace/plugins/fe-team plugin details fe-team
curl -sSfL -o … https://assets.claude.com/…png                      # 공식 이미지 2장, sips로 크기 줄임
python3 -I $W/scripts/render_table.py $W
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/render/anatomy.html $W/shots/anatomy.png --width 1184 --selector .wrap
```
