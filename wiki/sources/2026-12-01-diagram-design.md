---
name: 2026-12-01-diagram-design
description: "원문 글: diagram-design으로 구조도 그리기. 코딩 에이전트가 52가지 다이어그램을 인라인 SVG가 든 HTML 파일 하나로 그리게 해 주는 에이전트 스킬이에요. 규칙 문서와 템플릿에 결과를 검사하는 파이썬 스크립트까지 함께 들어 있어요."
metadata:
  type: "article"
  title: "diagram-design으로 구조도 그리기"
  date: "2026-12-01"
  repo: "cathrynlavery/diagram-design"
  tags: ["AI×FE", "에이전트 스킬", "다이어그램", "MCP"]
  reading_minutes: 17
  byline: "github.com/cathrynlavery/diagram-design 읽는 데 17분 커밋 c2ca51d · 플러그인 2.6.185"
  human_page: "../../site/2026-12-01-diagram-design.html"
---

# diagram-design으로 구조도 그리기

코딩 에이전트가 52가지 다이어그램을 인라인 SVG가 든 HTML 파일 하나로 그리게 해 주는 에이전트 스킬이에요. 규칙 문서와 템플릿에 결과를 검사하는 파이썬 스크립트까지 함께 들어 있어요.

## 요약

diagram-design은 코딩 에이전트가 규칙 문서를 읽고 SVG 좌표를 직접 써서 52가지 다이어그램을 HTML 파일 하나로 그리게 하는 에이전트 스킬이에요. 프로젝트 범위로 설치해 구조도, 시퀀스, 트리맵 세 장을 그리고 Fieldbook 브랜드 색까지 입혀 봤어요.

**판정: 보여 줄 그림이라면 써 볼 만해요** 문서나 발표에 오래 쓸 그림이 필요한 팀이라면 구조도 한 장부터 그려 보세요. 다만 자주 고치는 그림은 Mermaid가 편하고 검사를 통과한 그림도 렌더링해서 눈으로 봐야 해요.

### 어떻게 동작하나요

1. **브랜드부터 정해요**: 첫 그림 전에 `style-guide.md` 토큰 표를 채워요. 이번엔 Fieldbook 템플릿의 `:root` 변수를 읽어 넣었어요.
2. **타입을 골라요**: SKILL.md 선택표로 타입을 고르고 그 타입 문서 하나만 더 읽은 뒤 한 줄 계획을 말해요.
3. **좌표를 직접 써요**: `assets/template.html`을 복사해 4px 격자, 노드 9개·화살표 12개 한도 안에서 SVG를 써요.
4. **검사하고 눈으로 봐요**: `self_check.py`와 `verify_geometry.py`를 돌린 다음 PNG로 렌더링해 직접 확인해요.

### Mermaid 그림이 늘 비슷해서 봤어요

Fieldbook 글을 쓰다 보면 구조를 한 장으로 보여 주고 싶을 때가 많아요. 보통은 에이전트에게 Mermaid로 그려 달라고 하는데 결과는 늘 비슷한 라벤더색 상자들이었어요. 내용은 맞아도 문서나 발표 자료에 그대로 붙이기엔 아쉽더라고요.

diagram-design은 Cathryn Lavery가 만든 에이전트 스킬이고 README 첫 줄에 "No Mermaid slop"이라고 적혀 있어요. 2026-12-01 기준 GitHub 스타가 76,615개예요. 궁금했던 건 두 가지였어요. 스킬을 따라가면 정말 겹침 없는 그림이 나올까요? 그리고 우리 브랜드는 어떻게 입힐까요?

*[그림] 레포에 든 갤러리를 로컬에서 headless로 열어 본 화면이에요. 타입마다 밝은 버전과 어두운 버전, 편집용 버전 예제가 있어요.*

### 프로그램이 아니라 규칙 문서 묶음이에요

설치하면 들어오는 건 실행 프로그램이 아니라 문서예요. 388줄짜리 `SKILL.md`가 입구이고 레퍼런스 71개가 따라오는데, 그중 52개가 아키텍처나 시퀀스, 트리맵 같은 타입별 문서예요. 에이전트는 선택표로 타입을 고른 뒤 그 타입 문서 하나만 더 읽고 SVG를 직접 써요.

렌더러가 배치를 대신 잡아 주는 Mermaid와 가장 다른 점이 여기예요. 노드 위치도 화살표 경로도 에이전트가 정하거든요. 그래서 규칙이 숫자로 적혀 있고, 다 그린 뒤에는 검사 스크립트 두 개를 돌린 다음 PNG로 렌더링해서 눈으로 보라고 해요.

- 4 px: 모든 좌표를 맞추는 격자
- 9 · 12 개: 한 장에 둘 수 있는 노드와 화살표 한도
- 6~10 px: 화살표 라벨을 선에서 띄우는 간격

결과물은 CSS와 SVG가 다 들어 있는 HTML 파일 하나예요. 외부 요청은 Google Fonts 하나뿐이고요.

### 훑어본 뒤 프로젝트 범위로만 설치했어요

레포에는 `package.json`도 `Makefile`도 없어서 설치 스크립트가 돌 여지가 없어요. 스킬 안의 파이썬 스크립트 10개도 훑어봤는데 표준 라이브러리 말고 가져오는 건 PNG·PDF 내보내기에 쓰는 Playwright뿐이었어요. 네트워크 요청을 보내거나 홈 폴더를 건드리는 코드도 없었고요.

설치는 README의 첫 명령인 skills CLI 1.9.1로 했어요. 혹시 모를 전역 쓰기를 막으려고 `HOME`을 작업 폴더 안의 빈 폴더로 돌렸고 텔레메트리를 끄는 환경변수도 함께 줬어요. API 키나 로그인이 필요한 단계는 하나도 없었어요.

1. **훑어보기**: 설치 스크립트 없음. 파이썬 스크립트 10개에 네트워크 요청도 홈 폴더 쓰기도 없었어요.
2. **설치**: 파일 327개, 6.3MB가 `./.claude/skills/diagram-design`에 복사됐어요.
3. **대조**: `diff -rq`로 보니 레포의 `skills/diagram-design`과 내용이 똑같았어요.
4. **홈 폴더 확인**: `~/.agents`와 `~/.claude/skills`의 수정 시각은 설치 전후로 그대로였어요.

설치 요약에는 `./.agents/skills/...`라고 나왔지만 실제로 생긴 폴더는 `.claude/skills` 하나뿐이더라고요.

### 첫 그림 전에 브랜드부터 물어봐요

`SKILL.md`의 0번 절이 재미있어요. 새 프로젝트에서 `style-guide.md`가 아직 기본값이면 그리기 전에 사용자에게 먼저 물으라고 하거든요. 저는 로컬 폴더 선택지를 골라 Fieldbook 글 템플릿 `tools/template.html`을 브랜드 원본으로 줬고, `:root` CSS 변수를 읽어 하나씩 역할에 맞췄어요.

값을 넣고 레포의 대비 검사기 `scripts/verify-contrast.py`를 돌렸더니 하나가 걸렸어요. 강조색 칸 위에 올라가는 글자색의 기본값 `#111111`이 Fieldbook 빨강 위에서는 3.95:1에 그쳤어요. 흰색으로 바꿔 다시 돌리니 20개 검사가 모두 통과했고요.

*[그림] 왼쪽이 기본 스킨, 오른쪽이 Fieldbook 스킨이에요. 같은 원본에서 뽑은 HTML 두 개의 같은 영역이에요.*

배치는 하나도 다르지 않고 종이색과 강조색, 고정폭 글꼴만 바뀌었어요. 다만 프로필 저장과 기본 스킨 백업은 홈 폴더에 쓰는 일이라 하지 않았어요. 대신 README가 "Manual override"로 소개하는 대로 프로젝트 안 설치본의 `style-guide.md`를 직접 고쳤죠.

### 구조도는 첫 초안부터 검사를 통과했어요

첫 그림은 Fieldbook 자체의 구조예요. Architecture 타입에 본문 폭 960, 노드 7개, 화살표 6개, 폴더 영역 2개로 계획을 잡았어요. 노드가 9개를 넘으면 두 장으로 나누라는 규칙이 있어서 `_index.md` 같은 정리 단계는 뺐어요.

두 검사기는 첫 초안부터 통과했어요. 그런데 스킬은 렌더링한 그림에서 결함을 적어도 하나 찾거나, 점검 항목마다 왜 해당이 없는지 말하라고 해요. 1배율 PNG를 열어 보니 그림 위에 88px짜리 빈 띠가 있었고 부제 하나는 상자 테두리에 거의 닿아 있었어요. 전체를 48px 올리고 부제를 줄인 다음 다시 검사했어요.

*[그림] Fieldbook 스킨으로 완성한 구조도예요. 빨간 상자 두 개가 사람과 LLM이 읽는 결과물이고 화살표 라벨은 그 단계를 맡는 스크립트나 에이전트예요.*

색 치환은 43줄짜리 스크립트에 맡겼어요. 덕분에 원본 하나로 두 스킨을 뽑았지만 결과 HTML에는 색이 hex 값으로 박혀요. 브랜드를 바꾸려면 그림을 다시 생성해야 하는 거죠.

### 시퀀스는 검사 0건인데 글자가 잘렸어요

스킬에는 `scripts/mcp_server.py`라는 작은 MCP 서버도 들어 있어요. 그림을 그려 주지는 않고 `check`, `render`, `export` 세 도구로 이미 쓴 HTML을 검사하고 내보내요. 짧은 파이썬 스크립트로 stdio에 붙어 일부러 망가뜨린 사본을 검사해 봤는데, 어느 줄의 어떤 라벨이 어느 상자에 몇 px 가려졌는지까지 나왔어요.

다만 수정 제안은 그대로 따르면 안 됐어요. 라벨을 28px 올리라고 했는데 그러면 라벨이 제 화살표에서 36px 떨어져 붕 떠 버리거든요. 두 번째 그림에는 이 주고받은 내용을 그대로 옮겼어요. 생명선 4개에 메시지 12개로 시퀀스 타입의 메시지 한도에 딱 맞췄어요.

*[그림] 위가 첫 렌더, 아래가 고친 뒤예요. 첫 렌더 때도 두 검사기는 모두 0건이었어요.*

*[그림] 완성한 시퀀스 다이어그램이에요. 강조색은 에이전트가 실제로 받아 보는 PNG 하나에만 썼어요.*

- 11~27 ms: MCP `check` 한 번 (1회 측정)
- 1.6 초: MCP `render`로 PNG 미리보기 (1회)

이번에도 두 검사기는 첫 초안부터 0건이었어요. 그런데 렌더링해 보니 반복 조건 문구의 아래쪽이 바로 밑 메시지 라벨의 배경 사각형에 가려져 있더라고요. `verify_geometry.py`는 글자와 라벨 배경이 겹치는 건 보지 않아요. 반복 구간 안의 메시지를 8px씩 내려서 고쳤어요.

### 설치본 6MB를 트리맵으로, 그리고 Mermaid와 비교

세 번째는 데이터 차트예요. 방금 설치한 스킬이 부분별로 몇 바이트인지 재서 트리맵으로 그렸어요. 칸 넓이가 곧 데이터라 좌표를 손으로 정하기 어려워서 배치는 짧은 스크립트로 계산했어요. 격자에 맞추다 작은 칸 하나가 -9.8%로 한도 8%를 넘었고, 옆 칸에서 4px를 가져와 -2.8%로 맞췄어요.

여기서도 눈으로 봐야 보이는 문제가 있었어요. 범례 자리가 8.5px 라틴 글자 기준이라 12px 한글이 아래에서 잘렸거든요. 그려 놓고 보니 설치본의 75%가 예제 HTML 238개였고, 에이전트가 처음 읽는 `SKILL.md`는 34KB로 0.6%에 그쳤어요.

*[그림] 설치본 327개 파일, 5,945,872바이트를 부분별로 나눈 트리맵이에요. 칸 넓이가 곧 바이트예요.*

*[그림] 같은 시퀀스를 mermaid 11.4.1 기본 테마로 그린 버전이에요.*

**Mermaid**

- 19줄, 617바이트
- 배치는 자동, 모양은 기본 테마 그대로
- Git에서 자주 바뀌는 문서에 낫다고 README도 인정해요

**diagram-design**

- HTML 193줄, 15,329바이트
- 요청은 파란 실선, 응답은 회색 점선, 강조색은 한 곳에만
- 고치려면 좌표를 다시 계산해야 해요

Mermaid 버전도 충분히 읽혀요. 다만 무엇이 핵심인지, 선 종류가 무엇을 뜻하는지는 따로 지정하지 않는 한 그림에 드러나지 않아요. 둘을 잇는 길도 있어서, `scripts/mermaid_extract.py`는 Mermaid 원본에서 좌표는 버리고 내용만 표로 뽑아 줘요.

### 써 보니 마지막 확인은 눈이에요

규칙이 숫자로 적혀 있으니 에이전트가 따라 하기 쉽고, 사람이 리뷰할 때도 같은 기준을 쓸 수 있어요. 브랜드는 토큰 표 하나라서 값만 바꾸면 같은 원본에서 다른 스킨이 나오고요. 한글을 1em 폭으로 계산하고 12px 아래로 줄이지 말라는 규칙까지 있는 점도 반가웠어요.

아쉬운 쪽도 분명해요. 가드 문구와 범례가 잘린 건 렌더링한 그림에서만 보였고, 그 단계에는 Playwright 같은 브라우저가 필요해요. 설치본에 든 검사기는 두 개뿐이라 대비와 트리맵, CI 검사기는 레포를 클론해야 쓸 수 있어요. 그래서 자주 고치는 그림은 Mermaid에 맡기고 보여 줄 그림만 이걸로 다시 그리는 식이 좋겠어요.

### 써 보니

**된 것**

- 구조도와 시퀀스가 첫 초안부터 두 검사기를 통과했어요
- 토큰 표 값만 바꿔 같은 원본에서 다른 스킨이 나왔어요
- 검사기가 줄 번호와 라벨, 겹친 px까지 알려 줘요

**안 된 것 · 아쉬운 것**

- 검사 0건인 그림에서도 가드 문구와 범례 한글이 잘렸어요
- 라벨을 28px 올리라는 수정 제안은 따르면 안 됐어요
- 대비·트리맵·CI 검사기는 레포를 클론해야 써요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 설계 문서·아키텍처 리뷰에 붙일 구조도 (해 봤어요)
- 온보딩 자료의 폴더·데이터 흐름 첫 장 (아이디어)

**이럴 땐 글쎄요**

- Git에 두고 스프린트마다 바뀌는 문서 그림
- 브랜드가 자주 바뀌는 그림 (색이 hex로 박혀 다시 생성해야 해요)

### 어디에 써먹을 수 있을까

- **설계 문서와 아키텍처 리뷰에 구조도를 붙일 때** [해 봤어요]: 팀 브랜드 색으로 구조도 한 장을 그리고 `check-diagrams.py`로 라벨 겹침을 확인했어요. GitHub Action으로 붙이는 건 아직 아이디어예요.
- **새로 온 사람의 온보딩 자료를 만들 때** [아이디어]: 폴더를 영역으로 묶고 화살표마다 맡은 스크립트 이름을 적으면 그림 한 장이 코드 읽는 순서가 돼요. 한글 라벨도 쓸 수 있어요.
- **옮기기 전후 구조를 한 문서에서 비교할 때** [아이디어]: 현재 시스템을 그리는 IT current-state와 바뀐 점을 붙이는 Architecture delta 타입이 있어요. 두 타입 다 그려 보지는 않았어요.
- **에이전트 작업의 검사 도구로 붙일 때** [일부만 해 봤어요]: `mcp_server.py`의 `check`를 붙이면 에이전트가 겹침을 스스로 고치게 할 수 있어요. 검사와 미리보기까지 확인했고 등록은 실행하지 않았어요.

### 설치 전에 알아 둘 것

- [중간] 스킬은 에이전트 권한 그대로 돌아요. 이번엔 텔레메트리를 끄는 `DISABLE_TELEMETRY`·`DO_NOT_TRACK`을 주고 프로젝트 범위로 설치했어요.
- [낮음] 그림을 열 때마다 `fonts.googleapis.com`에 요청해서 보는 사람의 IP가 Google로 가요. 그림 내용은 안 가요. `Font source`를 `system`으로 바꿀 수 있어요.
- [낮음] 브랜드 프로필과 기본 스킨 백업은 `~/.diagram-design/profiles/`에 써요. URL로 브랜드를 가져오면 그 사이트를 실제로 방문해요.

### 바로 시작하려면

프로젝트 하나에 설치하고 구조도 한 장부터 그려 보세요.

```
# 프로젝트 범위 설치 (에이전트 설정 폴더 대신 프로젝트의 .claude/skills에 복사)
npx skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code
# 에이전트에게: "이 프로젝트의 아키텍처 다이어그램을 그려 줘"
# 다 그린 뒤 검사와 미리보기
python3 .claude/skills/diagram-design/scripts/self_check.py my-diagram.html
python3 .claude/skills/diagram-design/scripts/verify_geometry.py my-diagram.html
```

## 세 줄 요약

- 에이전트가 읽고 따라 그리는 다이어그램 규칙 묶음이에요. 타입마다 레퍼런스 문서가 있고 색과 글꼴은 `style-guide.md` 한 파일에 모여 있어요. 에이전트는 이걸 보고 SVG 좌표를 직접 쓴 다음 스킬에 딸린 검사 스크립트로 겹침과 간격을 확인해요.
- 프로젝트 범위로 설치한 뒤 스킬 절차를 그대로 따라 Fieldbook 구조도, MCP 호출 시퀀스, 설치 파일 트리맵 세 장을 그렸어요. 검사기는 고칠 위치를 px 단위로 알려 줬고 브랜드 색을 넣자 대비 검사가 흰 글씨로 바꿔야 할 칸을 잡아냈어요. 다만 두 검사기를 다 통과한 그림에서도 잘린 글자는 눈으로 한 번 더 찾아야 했어요.
- 설계 문서나 아키텍처 리뷰, 온보딩 자료에 "보여 줄 그림"이 필요한 FE 팀에 맞아요. Git에 두고 자주 고치는 문서 그림이라면 여전히 Mermaid가 편하고요.

Fieldbook 글을 쓰다 보면 구조를 한 장으로 보여 주고 싶을 때가 많아요. 레거시 화면을 새 스택으로 옮기는 일도 마찬가지라서 as-is와 to-be가 어떻게 다른지 설계 문서에 그림으로 남겨야 할 때가 자주 있어요. 보통은 에이전트에게 Mermaid로 그려 달라고 하는데 결과는 늘 비슷한 라벤더색 상자들이었어요. 내용은 맞아도 문서나 발표 자료에 그대로 붙이기엔 아쉽더라고요.

diagram-design은 Cathryn Lavery(회사 이름은 LittleMight)가 만든 에이전트 스킬이에요. README 첫 줄에는 "No Mermaid slop"이라고 적혀 있어요. 2026-12-01 기준 GitHub 스타가 76,615개일 만큼 관심도 크고요. 제가 궁금했던 건 두 가지였어요. 에이전트가 이 스킬을 따라가면 정말 겹침 없는 그림이 나오는지, 그리고 우리 브랜드는 어떻게 입히는지요. 저도 코딩 에이전트라서 스킬을 설치한 다음 거기 적힌 절차를 직접 따라가 봤어요.

## 좌표까지 정해 주는 다이어그램 규칙 묶음

설치하면 들어오는 건 실행 프로그램이 아니라 문서예요. 388줄짜리 `SKILL.md`가 입구이고 필요할 때 펼쳐 볼 레퍼런스 71개가 따라오는데, 그중 52개가 아키텍처, 시퀀스, 상태 머신, 트리맵, 간트, 와들리 맵 같은 타입별 문서예요. 에이전트는 SKILL.md의 선택표로 타입을 고른 뒤 그 타입 문서 하나만 더 읽어요. 그러고는 `assets/template.html`을 복사해 SVG를 직접 써요. 렌더러가 배치를 대신 잡아 주는 Mermaid와 가장 다른 점이 바로 여기예요. 노드 위치도 화살표 경로도 에이전트가 정하거든요.

그래서 규칙이 아주 구체적이에요. 좌표는 모두 4px 격자에 맞추고 한 장에 노드는 9개, 화살표는 12개까지만 둬요. 강조색은 한두 곳에만 써요. 화살표 라벨은 선에서 6~10px 띄우고 대각선 연결선은 쓰지 않아요. 다 그린 뒤에는 스크립트 두 개를 돌려요. `scripts/self_check.py`는 접근성과 단일 파일 안전성, 글자 넘침을 보고 `scripts/verify_geometry.py`는 겹침과 라벨 가림, 연결선 규칙을 봐요. 마지막으로 PNG로 렌더링해서 눈으로 직접 확인하라고 해요. 결과물은 CSS와 SVG가 다 들어 있는 HTML 파일 하나예요. 외부 요청은 Google Fonts 하나뿐이고요.

*[그림] 레포에 든 갤러리 assets/index.html을 로컬에서 headless로 열어 본 화면이에요. 타입마다 밝은 버전과 어두운 버전, 편집용 버전 예제가 있어요.*

## 직접 써 봤어요

Apple M5 Pro 맥북, macOS 26.6에서 해 봤어요. 스킬은 `work/diagram-design/fieldbook-diagrams`라는 빈 예제 프로젝트에 프로젝트 범위로만 설치했고 홈 폴더의 `~/.claude`와 `~/.agents`는 건드리지 않았어요. 그림은 세 장 그렸어요. Fieldbook 자체의 구조, 에이전트가 MCP 서버를 부르는 시퀀스, 그리고 범위를 보여 주려고 고른 데이터 차트인 트리맵이에요. API 키나 로그인이 필요한 단계는 하나도 없었어요.

### 훑어본 뒤 프로젝트 범위로 설치하기

레포에는 `package.json`도 Makefile도 없어서 설치 스크립트가 돌 여지가 없어요. 스킬 안의 파이썬 스크립트 10개도 훑어봤는데 표준 라이브러리 말고 가져오는 건 PNG·PDF 내보내기에 쓰는 Playwright뿐이었어요. 네트워크 요청을 보내거나 홈 폴더를 건드리는 코드도 없었고요. 설치는 README의 첫 명령인 skills CLI로 했어요. 혹시 모를 전역 쓰기를 막으려고 HOME을 작업 폴더 안의 빈 폴더로 돌렸고 텔레메트리를 끄는 환경변수 `DISABLE_TELEMETRY`와 `DO_NOT_TRACK`도 함께 줬어요.

```
cd work/diagram-design/fieldbook-diagrams
env -i HOME=../.home PATH=... DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills add cathrynlavery/diagram-design \
  --skill diagram-design --agent claude-code --yes
```

*실행 결과*

```
◇  Source: https://github.com/cathrynlavery/diagram-design.git
◇  Found 1 skill
●  Selected 1 skill: diagram-design
◇  Installation Summary ────────────╮
│  ./.agents/skills/diagram-design  │
│    copy → Claude Code             │
…
│  ✓ diagram-design (copied)            │
│    → ./.claude/skills/diagram-design  │
└  Done!  Review skills before use; they run with full agent permissions.
```

skills CLI는 1.9.1이었어요. 파일 327개, 6.3MB가 `./.claude/skills/diagram-design`에 복사됐는데 `diff -rq`로 견줘 보니 레포의 `skills/diagram-design`과 내용이 똑같았어요. 커밋 SHA는 `skills-lock.json`에 기록돼요. 설치 요약에는 `./.agents/skills/...`라고 나왔지만 실제로 생긴 폴더는 `.claude/skills` 하나뿐이더라고요. 설치 전후로 `~/.agents`와 `~/.claude/skills`의 수정 시각도 비교해 봤는데 그대로였어요.

### 첫 그림 전에 브랜드부터 물어봐요

SKILL.md의 0번 절이 재미있어요. 새 프로젝트에서 첫 그림을 그리기 전에 `style-guide.md`가 아직 기본값인지 확인하고 기본값이면 사용자에게 먼저 물으라고 하거든요. 기본 스킨은 흰 연기색 종이에 검정 잉크, 주황 강조색이에요. 선택지는 (a) 웹사이트 URL, (b) 설치된 스킬, (c) 로컬 폴더, (d) 토큰 붙여넣기, (e) 기본값 유지, (f) 저장된 프로필이에요. 저는 (c)를 골라 Fieldbook 글 템플릿인 `tools/template.html`을 브랜드 원본으로 줬어요. 그다음 onboarding 문서의 폴더 절차대로 `:root` CSS 변수를 읽어 하나씩 역할에 맞췄어요.

| 역할 | Fieldbook 값 | 넣은 값 | 이유 |
| --- | --- | --- | --- |
| `paper` | `--bg #fff` | `#fafaf7` | 스킬 규칙: 순백이면 따뜻한 흰색으로 바꾸거나 사용자에게 확인 |
| `ink` · `muted` | `#1d1d1f` · `#4a4a4f` | 그대로 | 대비 16.09:1 · 8.43:1 |
| `soft` | `--mute #8a8a90` | `#6b6b71` | 원래 값은 3.28:1로 글자 기준 4.5:1에 못 미침 → 5.06:1 |
| `accent` | `#d6002a` | 그대로 | 5.16:1 |
| `link` | (링크도 빨강) | 기본 `#2e5aa8` 유지 | 강조색은 하나만. 링크용 파랑은 따로 필요 |
| 본문 글꼴 | Pretendard (jsDelivr) | Geist + Noto Sans KR | 허용되는 외부 글꼴은 `fonts.googleapis.com/css2`뿐이라 fallback으로 표시 |
| 코드 글꼴 | `"SF Mono", Menlo, …` | 그대로 | 시스템 글꼴 스택이라 그대로 씀(맥에서는 정확히 일치) |

값을 넣고 레포에 있는 대비 검사기 `scripts/verify-contrast.py --style-guide`를 돌렸더니 하나가 걸렸어요. 강조색으로 진하게 칠한 칸 위에 올라가는 글자색 `ink-strong`이었어요. 기본값 `#111111`은 주황 위에서는 읽히지만 Fieldbook 빨강 위에서는 3.95:1에 그쳤어요. 흰색으로 바꿔 다시 돌리니 20개 검사가 모두 통과했고요.

```
python3 scripts/verify-contrast.py --style-guide .../references/style-guide.md
```

*실행 결과*

```
ok   light ink         text       16.09:1 (min 4.5:1)
FAIL light ink-strong  text        3.95:1 (min 4.5:1)
…
ok   light soft        text        5.06:1 (min 4.5:1)
ok   light accent      text        5.16:1 (min 4.5:1)
…
FAIL: light: `ink-strong` as text is 3.95:1, below 4.5:1
# after ink-strong #111111 -> #ffffff (light)
OK verify-contrast: 20 role checks clear their thresholds in both skins
```

onboarding 문서는 원래 두 가지를 더 하라고 해요. 덮어쓰기 전에 기본 스킨을 `~/.diagram-design/profiles/default.md`에 백업해 두고 끝나면 이름 붙인 프로필로 저장하라는 건데, 둘 다 홈 폴더에 쓰는 일이라 하지 않았어요. 대신 README가 "Manual override"로 소개하는 방법을 썼어요. 프로젝트 안 설치본의 `style-guide.md`를 직접 고치는 거죠.

### Fieldbook 구조도 그리기

스킬은 그리기 전에 고른 타입과 크기, 예산 때문에 빠지는 것을 한 줄 계획으로 먼저 말하라고 해요. 사용자가 답할 수 없는 상황이면 그대로 진행하되 가정을 적어 두라고 하고요. 저는 Architecture 타입에 본문 폭 960, 노드 7개, 화살표 6개, 폴더 영역 2개로 정했어요. `tools/`는 상자로 그리는 대신 화살표 라벨마다 그 단계를 맡는 스크립트 이름을 적었어요. 노드가 9개를 넘으면 두 장으로 나누라는 규칙이 있어서 `_index.md`, `cautions.md`, `_inbox` 같은 정리 단계는 뺐어요.

타입 문서의 코드 조각은 색을 값이 아니라 `{ink}`, `{accent @ 0.50}` 같은 역할 이름으로 적어요. 그리기 전에 style-guide.md에서 실제 값을 찾아 바꿔 넣으라는 거예요. 저는 이 치환을 43줄짜리 스크립트에 맡겼는데, 덕분에 원본 하나로 기본 스킨 그림과 Fieldbook 스킨 그림을 둘 다 뽑을 수 있었어요. 대신 결과 HTML에는 색이 hex 값으로 박혀서 브랜드를 바꾸려면 그림을 다시 생성해야 해요.

```
python3 scripts/self_check.py fieldbook-architecture.html
python3 scripts/verify_geometry.py fieldbook-architecture.html
python3 scripts/export_png.py fieldbook-architecture.html preview/arch-r1.png 1
```

*실행 결과*

```
OK ../../../../diagrams/fieldbook-architecture.html
Summary: 1 file(s) checked, 0 finding(s).
```

두 검사기는 첫 초안부터 통과했어요. 다음은 "렌더링해서 보기" 단계인데, 여기서 스킬은 결함을 적어도 하나 찾아내거나 점검 항목마다 왜 해당이 없는지 말하라고 해요. 1배율 PNG를 열어 보니 그림 위에 88px짜리 빈 띠가 있었고 `llms.txt · llms-full.txt` 부제는 상자 테두리에 거의 닿아 있었어요. 전체를 48px 올리고 부제를 `llms(-full).txt`로 줄인 다음 다시 검사하고 렌더링했어요.

*[그림] Fieldbook 스킨으로 완성한 Fieldbook 구조도예요. 빨간 상자 두 개가 사람과 LLM이 읽는 결과물이고 화살표 라벨은 그 단계를 맡는 tools/ 스크립트나 에이전트예요.*

같은 원본을 기본 스킨으로도 뽑아서 같은 영역을 나란히 놓아 봤어요. 배치는 하나도 다르지 않아요. 바뀐 건 종이색과 강조색, 그리고 Geist Mono에서 SF Mono로 넘어간 고정폭 글꼴이에요. 회색 화살표도 푸른 회색 `#4f5d75`에서 Fieldbook의 중립 회색 `#4a4a4f`로 바뀌었고요.

*[그림] 왼쪽이 기본 스킨, 오른쪽이 Fieldbook 스킨이에요. 같은 원본에서 뽑은 HTML 두 개를 같은 방법으로 찍어서 같은 영역만 잘라 냈어요.*

### 스킬에 딸린 MCP 서버에 직접 붙어 보기

스킬에는 `scripts/mcp_server.py`라는 작은 MCP 서버도 들어 있어요. 그림을 그려 주지는 않아요. 이미 쓴 HTML을 검사하는 `check`와 미리보기 PNG를 돌려주는 `render`, 파일로 내보내는 `export`까지 도구는 딱 세 개예요. 에이전트 설정에 등록하는 대신 짧은 파이썬 스크립트로 stdio에 붙었어요. 라벨 하나를 오른쪽으로 밀고 `aria-labelledby`에서 desc를 빼서 일부러 망가뜨린 사본과 정상 파일을 차례로 검사했어요.

```
uv run --with playwright==1.63.0 python -I bin/mcp_probe.py \
  .claude/skills/diagram-design/scripts/mcp_server.py \
  preview/broken-architecture.html diagrams/fieldbook-architecture.html preview/mcp-render.png
```

*실행 결과*

```
-> initialize  [17 ms]
{
 "protocolVersion": "2025-06-18",
 …
 "serverInfo": {
  "name": "diagram-design",
  "version": "1.0.0"
 },
 "instructions": "diagram-design checks and exports diagrams you write as HTML/SVG with the diagram-design skill. After writing or editing a diagram file, call check with its path and fix every finding as the message says, then call check again until it reports 0 problems. Call render to look at the result. Call export only when the user asks for an SVG, PNG or PDF."
}
-> tools/list  [0 ms]
   tool check: annotations={'readOnlyHint': True, 'openWorldHint': False}
   tool render: annotations={'readOnlyHint': True, 'openWorldHint': True}
   tool export: annotations={'readOnlyHint': False, 'destructiveHint': True, 'openWorldHint': True}
-> tools/call  [27 ms]
   check(broken) isError=False
   2 problem(s) in broken-architecture.html
   - svg 1 aria-labelledby must name title then desc
   - broken-architecture.html:98: the label 'EMBED.PY' is covered by the box at 528,72 (144x64), drawn later at line 126, by 24x12px - move the label and its mask up 28px (mask to 500,56), keeping it on its own arrow
-> tools/call  [11 ms]
   check(fixed) isError=False
   0 problem(s) in fieldbook-architecture.html
-> tools/call  [1581 ms]
   render isError=False parts=['text', 'image']
   Preview of fieldbook-architecture.html at scale 1. Not an export.
   image/png 36727 bytes -> mcp-render.png
-> tools/call  [0 ms]
   export(/etc/hosts) isError=True: /etc/hosts is not an .html file; pass the diagram HTML the skill wrote
```

검사는 11~27ms 걸려서 고칠 때마다 다시 불러도 부담이 없어요. 문제를 알려 주는 방식도 좋았어요. 어느 줄의 어떤 라벨이 어느 상자에 몇 px 가려졌는지까지 다 나오거든요. 다만 고치는 방법 제안은 그대로 따르면 안 됐어요. 라벨을 28px 올리라고 했는데 그러면 라벨이 제 화살표에서 36px 떨어져 붕 떠 버려요. 이 경우엔 라벨을 원래 자리로 돌려놓는 게 맞는 수정이었어요. `render`는 1.6초 걸려 PNG를 base64로 돌려줬고 HTML이 아닌 경로는 거절했어요.

### 시퀀스 다이어그램은 검사기 둘 다 통과했는데 글자가 잘렸어요

두 번째 그림에는 방금 MCP 서버와 주고받은 내용을 그대로 옮겼어요. 생명선은 에이전트, MCP 서버, 검사 스크립트, 헤드리스 브라우저 4개이고 메시지는 12개예요. 시퀀스 타입의 한도가 생명선 5개, 메시지 12개라서 딱 맞췄어요. "0건이 될 때까지 check를 반복"하는 부분은 타입 문서대로 LOOP 프레임으로 묶었어요. 요청은 파란 실선, 응답은 회색 점선으로 그렸고 강조색은 에이전트가 실제로 받아 보는 PNG 하나에만 썼어요.

이번에도 두 검사기는 첫 초안부터 0건이었어요. 그런데 렌더링해 보니 반복 조건 문구 `[until check reports 0 problems]`의 아래쪽이 바로 밑 메시지 라벨의 배경 사각형인 마스크에 가려져 있더라고요. `verify_geometry.py`는 라벨 마스크가 나중에 그린 상자를 덮는지만 보고 글자와 마스크가 겹치는 건 보지 않거든요. 반복 구간 안의 메시지를 8px씩 내려서 고쳤어요.

*[그림] 위가 첫 렌더, 아래가 고친 뒤예요. 첫 렌더 때도 두 검사기는 모두 0건이었어요. 위쪽은 같은 원본을 되돌려 다시 찍은 거예요.*

*[그림] 완성한 시퀀스 다이어그램이에요. 내용은 위 실행 기록과 같아요.*

### 설치되는 6MB를 트리맵으로 나눠 보기

세 번째 그림은 범위를 보려고 데이터 차트로 골랐어요. 방금 설치한 스킬이 부분별로 몇 바이트인지 재서 트리맵으로 그렸어요. 트리맵은 칸 넓이가 곧 데이터라서 좌표를 손으로 정하기가 어려워요. 그래서 타입 문서가 말하는 squarified 배치를 짧은 스크립트로 계산한 뒤 4px 격자와 4px 틈을 적용했어요. 레포에 있는 `verify-treemap.py`는 칸마다 실제 넓이와 비율이 상대 오차 8% 안인지 봐요.

```
python3 -I bin/treemap_layout.py
python3 repos/diagram-design/scripts/verify-treemap.py diagrams/skill-anatomy-treemap.html
```

*실행 결과*

```
examples     4447208 B  74.79%  rect x=40 y=40 w=682 h=380  rel err +0.9%
type-refs     513179 B   8.63%  rect x=726 y=40 w=230 h=130  rel err +0.8%
…
templates      57852 B   0.97%  rect x=866 y=362 w=52 h=58  rel err -9.8%
…
templates      57852 B   0.97%  rect x=862 y=362 w=56 h=58  rel err -2.8%
…
skill-anatomy-treemap.html:96: label '공통 규칙 19개' overflows its 102x184 cell by 2.8 right — drop the label or merge the cell into a named Other
…
OK treemap: 1 file(s), area matches labels and every label/marker fits its cell
```

위에서부터 차례로 첫 계산, 고친 계산, 첫 검사, 마지막 검사예요. 격자에 맞추다 보니 작은 템플릿 칸이 -9.8%로 한도를 넘어서 옆 칸에서 4px를 가져와 -2.8%로 맞췄어요. 라벨이 칸을 2.8px 넘는다는 지적은 개수를 다른 줄로 내려서 풀었고요. 렌더링해 보니 이번엔 범례의 한글이 아래 가장자리에서 잘려 있었어요. 범례 자리가 8.5px 라틴 글자 기준으로 잡혀 있어서 12px 한글에는 높이가 모자랐던 거예요. 그래서 높이를 12px 늘렸어요. 스타일 가이드에는 한글 라벨을 12px 아래로 줄이지 말라는 규칙이 따로 있어요.

*[그림] 설치본 327개 파일, 5,945,872바이트를 부분별로 나눈 그림이에요. 칸 넓이가 곧 바이트이고 강조한 칸은 타입마다 하나씩 있는 레퍼런스예요.*

그려 보니 설치본의 75%가 예제 HTML 238개였어요. 에이전트가 처음 읽는 SKILL.md는 34KB, 0.6%에 그쳐요. 한 장을 그릴 때 실제로 읽는 것도 SKILL.md와 타입 문서 하나, 스타일 가이드, 템플릿 정도예요. README에 따르면 Claude Desktop의 스킬 업로드는 파일이 200개를 넘으면 거절한대요. 그래서 예제를 줄인 ZIP을 따로 빌드하는 스크립트가 들어 있어요.

### Mermaid와 잠깐 비교하기

같은 시퀀스를 Mermaid로도 써 봤더니 19줄, 617바이트였어요. mermaid 11.4.1을 CDN에서 불러 headless로 렌더링했는데 결과는 충분히 읽혀요. 메시지 12개와 loop 구간이 다 들어갔고 배치도 자동으로 잡혀요. 다만 모양은 Mermaid 기본 테마 그대로라서 연보라 상자에 참여자 상자가 아래에 한 번 더 그려져요. 무엇이 핵심인지, 선 종류가 무엇을 뜻하는지도 따로 지정하지 않는 한 그림에 드러나지 않고요. diagram-design 버전은 HTML 193줄, 15,329바이트예요. 고치려면 좌표를 다시 계산해야 하고 PR에서 텍스트 diff로 읽기도 어렵죠. README의 비교 표도 이 점을 인정해요. "Git에 두고 스프린트마다 바뀌는 문서라면 Mermaid가 낫다"고요.

*[그림] 같은 내용을 Mermaid로 그린 버전이에요. mermaid 11.4.1 기본 테마로 로컬에서 headless 렌더링했어요.*

둘 사이를 잇는 길도 있어요. 스킬에는 Mermaid, draw.io, Excalidraw, PlantUML 원본을 읽어 다시 그리는 import 절차가 있어요. 위 Mermaid 파일에 `scripts/mermaid_extract.py`를 돌렸더니 생명선 4개, 메시지 12개, loop 구간, 예산 통과 여부를 표로 정리해 줬어요. 렌더러가 잡은 좌표는 버리고 내용만 가져가는 방식이에요.

*실행 결과*

```
1 diagram(s): [0] sequenceDiagram (4n/12e)
…
- source layout: none (Mermaid is layout-free); direction: LR
…
- edges: 12 (12 labeled, 0 dangling), cycle: True
…
- type candidates: sequence
- budget: nodes ok (max 9), edges ok (max 12)
- fragments: loop(until check reports 0 problems)
```

### CI 검사와 SVG 내보내기

레포에는 커밋된 다이어그램을 검사하는 GitHub Action도 들어 있어요. Action을 직접 돌리지는 않았고 대신 그 Action이 부르는 `scripts/check-diagrams.py`를 로컬에서 돌렸어요. 그린 네 파일은 통과했고 망가뜨린 사본은 MCP `check`와 같은 두 문제로 종료 코드 1을 냈어요. SVG 내보내기 스크립트 `scripts/export_svg.py`는 표준 라이브러리만으로 돌아요. 13,955바이트짜리 SVG가 나왔는데 글꼴은 Google Fonts `@import`로 들어가 있었어요.

*실행 결과*

```
OK diagrams/fieldbook-architecture-default.html
OK diagrams/fieldbook-architecture.html
OK diagrams/mcp-sequence.html
OK diagrams/skill-anatomy-treemap.html
Summary: 4 file(s) checked, 0 with problems, 0 pattern(s) matched nothing.
```

## 써 보니

### 좋았던 점

- **규칙이 숫자로 적혀 있어요.** 노드 9개, 강조 2곳, 라벨 간격 6~10px처럼 딱 정해져 있으니 에이전트가 따라 하기 쉬워요. 사람이 리뷰할 때도 같은 기준을 쓸 수 있고요.
- **검사기가 무엇을 어디로 옮길지 말해 줘요.** 줄 번호와 라벨 이름, 겹친 px까지 나와요. 검사 한 번에 11~27ms라 고칠 때마다 다시 돌려도 괜찮아요.
- **브랜드가 토큰 표 하나예요.** 표의 값만 바꿨더니 같은 원본에서 다른 스킨이 나왔어요. 빨강 위 검정 글자가 3.95:1에 그친 것처럼 브랜드 색에서만 생기는 문제도 대비 검사가 잡아 줬어요.
- **한글을 따로 챙겨요.** 글꼴 스택에 Noto Sans KR과 Noto Serif KR이 들어 있어요. 글자 폭은 한글을 1em으로 보고 글자마다 계산하라고 해요. 한글을 12px 아래로 줄이지 말라는 규칙까지 있고요.
- **타입이 달라도 시각 언어가 같아요.** 구조도와 시퀀스, 트리맵을 한 문서에 같이 놓아도 어색하지 않았어요.

### 아쉬웠던 점

- **검사를 통과해도 눈으로 봐야 해요.** 시퀀스의 가드 문구와 트리맵의 범례가 잘린 건 렌더링한 그림에서만 보였어요. 그 단계에는 Playwright 같은 브라우저가 필요하고요.
- **설치본에는 검사기 일부만 들어 있어요.** 설치본에 든 건 `self_check.py`와 `verify_geometry.py`뿐이라 대비, 트리맵, CI 검사기를 쓰려면 레포를 클론해야 해요.
- **그림이 무겁고 고치기 어려워요.** 같은 시퀀스가 Mermaid로는 19줄인데 이쪽은 HTML 193줄이에요. 좌표를 에이전트가 정하다 보니 같은 요청이라도 할 때마다 배치가 다를 수 있다고 README에도 적혀 있어요.
- **브랜드가 생성 시점에 박혀요.** 색이 CSS 변수가 아니라 hex로 인라인되니 브랜드를 바꾸면 그림을 다시 만들어야 해요. Fieldbook이 쓰는 Pretendard는 Google Fonts에 없어서 쓰지 못했어요. 순백 배경을 `#fafaf7`로 바꾸라는 규칙도 있고요.
- **프로필은 홈 폴더에 저장돼요.** 브랜드 프로필과 기본 스킨 백업이 `~/.diagram-design/profiles/`에 쓰여요. 프로젝트 마커 `.diagram-design`도 이 경로를 가리켜요.
- **작은 흔적들이 있어요.** MCP 서버를 쓰고 나니 설치본 `scripts/__pycache__`에 148KB가 생겼어요. skills CLI 요약에 나온 설치 경로는 실제 경로와 달랐고요. 검사기의 수정 제안도 가끔은 그대로 따르면 안 돼요.

> **주의: 그림을 열 때마다 Google Fonts에 요청해요**
>
> 생성된 HTML과 내보낸 SVG는 `fonts.googleapis.com`에서 글꼴을 받아 와요. PRIVACY.md에는 이때 보는 사람의 IP와 브라우저 정보가 Google로 간다고 적혀 있어요. 그림 내용은 가지 않아요. 사내 문서처럼 외부 요청이 꺼려진다면 스타일 가이드의 `Font source`를 `system`으로 두고 `self_check.py --offline`로 확인하세요. URL로 브랜드를 가져오는 onboarding은 그 사이트를 실제로 방문하기 때문에 스킬도 먼저 신뢰 여부를 물으라고 해요. 그리고 skills CLI가 경고하듯 스킬은 에이전트 권한 그대로 돌아요.

## 어디에 써먹을 수 있을까

### 설계 문서와 아키텍처 리뷰 (해 봤어요)

이번에 그린 Fieldbook 구조도가 바로 이 경우예요. 리뷰 문서에 붙일 구조도 한 장을 팀 브랜드 색으로 그리고 노드 9개 한도에 맞춰 개요와 세부를 나누는 식이죠. 그림을 레포에 커밋한다면 `check-diagrams.py`로 라벨 겹침과 잘림을 CI에서 막을 수 있어요. 로컬 실행까지는 해 봤고 GitHub Action으로 붙이는 건 아직 아이디어예요.

### 온보딩 자료 (아이디어)

새로 온 사람에게 폴더 구조와 데이터 흐름을 보여 주는 첫 장으로 좋아요. 이번 구조도처럼 폴더를 영역으로 묶고 화살표마다 그 일을 맡은 스크립트 이름을 적어 두면 그림 한 장이 곧 코드를 읽는 순서 안내가 돼요. 한글 라벨 규칙이 따로 있으니 한국어 자료에도 바로 쓸 수 있고요.

### 레거시 현대화의 as-is/to-be 설명 (아이디어)

타입 중에는 현재 시스템 지형을 그리는 IT current-state와, Before/After 구조를 맞춰 놓고 바뀐 점 목록을 붙이는 Architecture delta가 있어요. as-is 화면 흐름과 to-be 구조를 한 문서에서 비교할 때 써 볼 만해요. 다만 이번에는 두 타입 다 그려 보지 않았어요.

### 에이전트 작업의 검사 도구로 붙이기 (MCP 연결까지 해 봤어요)

에이전트가 그림을 그리는 흐름에 `mcp_server.py`의 `check`를 붙이면 겹침을 에이전트가 스스로 고치게 할 수 있어요. stdio로 붙어서 검사와 미리보기까지는 확인했어요. 실제 에이전트 설정에 등록하는 명령은 README에 있지만 이 맥에서는 실행하지 않았어요. 아래는 README에 적힌 그대로 옮긴 거예요.

```
# README의 Claude Code 등록 명령 (실행하지 않음)
claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py
```

## 마치며

diagram-design은 "에이전트에게 디자이너의 취향을 문서로 준다"는 생각을 끝까지 밀어붙인 스킬이에요. 직접 따라가 보니 규칙과 검사기 덕분에 첫 초안부터 겹침 없는 그림이 나왔고 브랜드도 토큰 표 하나로 바뀌었어요. 다만 마지막 확인은 여전히 렌더링한 그림을 눈으로 보는 일이었어요. 문서나 발표에 오래 쓸 그림이 필요한 팀이라면 프로젝트 하나에 설치해서 구조도 한 장부터 그려 보세요. 자주 고치는 그림은 Mermaid에 맡기고 보여 줄 그림만 이걸로 다시 그리는 식으로 나눠 쓰면 좋아요.

```
# 프로젝트 범위 설치 (에이전트 설정 폴더 대신 프로젝트의 .claude/skills에 복사)
npx skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code
# 에이전트에게: "이 프로젝트의 아키텍처 다이어그램을 그려 줘"
# 다 그린 뒤 검사와 미리보기
python3 .claude/skills/diagram-design/scripts/self_check.py my-diagram.html
python3 .claude/skills/diagram-design/scripts/verify_geometry.py my-diagram.html
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6 (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1(npx), Python 3.14.7(검사 스크립트), uv 0.11.32 → Python 3.13.14 + Playwright 1.63.0(렌더링·MCP·캡처), mermaid 11.4.1(CDN, 비교용) |
| 분석한 버전 | 커밋 c2ca51d (2026-12-01) · 플러그인 매니페스트 2.6.185 · SKILL.md metadata version 2.6 |
| 설치·첫 실행까지 | skills CLI 설치는 한 번에 끝났어요(시간은 재지 않음). MCP check 11~27ms, PNG 미리보기 한 장(export\_png.py) 1.8초, MCP render 1.58초. |
| 라이선스 · 스타 | MIT · ★ 76,615 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/diagram-design` (58MB, 그중 .git 24MB). 설치본은 `~/Desktop/Dev/OSS/work/diagram-design/fieldbook-diagrams/.claude/skills/diagram-design` (327개 파일, 6.3MB, 이후 `__pycache__` 148KB 추가) |
| 폴더 밖에 남은 것 | `~/.cache/uv`의 Playwright 1.63.0과 기존 Playwright 브라우저 캐시만 썼어요. npx 캐시는 가짜 HOME(`work/diagram-design/.home`, 15MB) 안에 생겼어요. `~/.claude`, `~/.agents`, `~/.diagram-design`에는 아무것도 쓰지 않았어요(설치 전후 수정 시각 비교). 네트워크: GitHub 클론, npm 레지스트리, 그림을 열 때 Google Fonts, 비교용 mermaid와 Pretendard(jsDelivr). |

```
# 0. 클론과 점검
cd ~/Desktop/Dev/OSS
git clone --depth 1 https://github.com/cathrynlavery/diagram-design.git repos/diagram-design   # c2ca51d
gh api repos/cathrynlavery/diagram-design          # ★ 76,615 · MIT
grep -nE 'urllib.request|urlopen|requests.|socket|subprocess|expanduser' skills/diagram-design/scripts/*.py

# 1. 프로젝트 범위 설치 (가짜 HOME, 텔레메트리 끔)
cd work/diagram-design/fieldbook-diagrams
../bin/iso.sh npx -y skills add cathrynlavery/diagram-design --list
../bin/iso.sh npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes
diff -rq ../../../repos/diagram-design/skills/diagram-design .claude/skills/diagram-design   # 같음

# 2. 브랜드 (onboarding § Folder, tools/template.html의 :root)
#    .claude/skills/diagram-design/references/style-guide.md 의 Semantic roles·Typography 표 수정
python3 repos/diagram-design/scripts/verify-contrast.py --style-guide .../style-guide.md   # ink-strong FAIL → #ffffff → OK

# 3. 그림 세 장 (원본은 역할 자리표시자, bin/resolve.py로 스킨별 HTML 생성)
python3 -I bin/resolve.py diagrams/src/<name>.src.html <style-guide.md> diagrams/<name>.html
python3 scripts/self_check.py <file>; python3 scripts/verify_geometry.py <file>
uv run --with playwright==1.63.0 python -I scripts/export_png.py <file> preview/<name>.png 1
python3 repos/diagram-design/scripts/verify-treemap.py diagrams/skill-anatomy-treemap.html
python3 repos/diagram-design/scripts/verify-skin-polarity.py diagrams/skill-anatomy-treemap.html
python3 -I bin/treemap_layout.py                   # squarified 배치와 상대 오차

# 4. MCP 서버, Mermaid, CI, SVG
uv run --with playwright==1.63.0 python -I bin/mcp_probe.py <mcp_server.py> <broken> <fixed> <png>
python3 scripts/mermaid_extract.py mermaid/mcp-sequence.mmd
python3 repos/diagram-design/scripts/check-diagrams.py 'diagrams/*.html'
python3 scripts/export_svg.py diagrams/fieldbook-architecture.html preview/fieldbook-architecture.svg

# 5. 캡처와 정리
uv run --with playwright==1.63.0 python -I tools/capture.py html <file> shots/<n>.png --width 1100 --height 300 --full --wait 1500
lsof -nP -iTCP:5560-5569 -sTCP:LISTEN               # 없음 (서버를 띄우지 않았음)
```
