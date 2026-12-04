---
name: 2026-12-01-understand-anything
description: "원문 글: Understand-Anything, 레거시 화면을 지식 그래프로. 에이전트가 코드베이스를 읽어 파일과 함수, 그 사이 관계를 지식 그래프로 엮어 주는 Claude Code 플러그인이에요. 결과는 그래프·검색·가이드 투어를 갖춘 React 대시보드로 보여 줘요."
metadata:
  type: "article"
  title: "Understand-Anything, 레거시 화면을 지식 그래프로"
  date: "2026-12-01"
  repo: "Egonex-AI/Understand-Anything"
  tags: ["AI×FE", "코드 이해", "지식 그래프", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 26
  byline: "github.com/Egonex-AI/Understand-Anything 읽는 데 26분 v2.9.8 (b232f35)"
  human_page: "../../site/2026-12-01-understand-anything.html"
---

# Understand-Anything, 레거시 화면을 지식 그래프로

에이전트가 코드베이스를 읽어 파일과 함수, 그 사이 관계를 지식 그래프로 엮어 주는 Claude Code 플러그인이에요. 결과는 그래프·검색·가이드 투어를 갖춘 React 대시보드로 보여 줘요.

## 요약

Understand-Anything은 코드베이스를 지식 그래프로 정리해 레이어·검색·가이드 투어가 있는 대시보드로 보여 주는 Claude Code 플러그인이에요. 플러그인을 설치하지 않고 7개 파일짜리 jQuery 시절 화면에 `/understand` 절차를 손으로 따라 1회 돌려 봤어요.

**판정: 범위를 좁혀 써 볼 만해요** 온보딩용 대시보드와 투어는 잘 짜여 있어요. 다만 import 없는 레거시 화면에서는 관계를 전부 LLM이 채우니 사람이 검토해야 하고, 큰 저장소는 하위 폴더부터 시작하는 게 좋아요.

### `/understand`가 그래프를 만들기까지

1. **스캔**: 스크립트가 파일 목록과 언어, import 맵을 뽑아요.
2. **구조 추출**: tree-sitter가 함수·클래스를 뽑고 LLM이 그걸 보고 노드와 엣지를 써요.
3. **레이어와 투어**: LLM이 레이어를 나누고 가이드 투어와 줄 범위별 코드 해설을 써요.
4. **검증과 저장**: 스크립트가 그래프를 검증한 뒤 `.ua/knowledge-graph.json`과 증분용 지문을 남겨요.
5. **대시보드**: 로컬 뷰어가 127.0.0.1에서 일회용 토큰을 걸고 그래프를 띄워요.

### 왜 봤나요

현대화 작업을 맡으면 첫 주는 거의 코드만 읽다가 지나가요. 화면 하나를 옮기려 해도 그 화면이 어느 JSP에서 시작해 어떤 공통 스크립트를 부르는지부터 알아야 하거든요. 그런데 레거시 화면은 대개 import 없이 `<script src>` 순서와 전역 객체로 엮여 있어요. IDE의 "정의로 이동"도 잘 안 먹히고요.

Understand-Anything은 스타 9만 5천 개를 넘긴 코드베이스 이해 도구예요. 궁금했던 건 두 가지였어요. import가 하나도 없는 옛날식 화면에서도 쓸 만한 그래프가 나올까요? 그리고 그 그래프를 얻는 데 품은 얼마나 들까요?

*[그림] 이번에 만든 그래프를 대시보드에 띄운 첫 화면이에요. 레이어 세 개와 그 사이 엣지 수, 오른쪽에 투어 6단계가 보여요.*

### 스크립트와 LLM이 일을 나눠요

그래프를 만드는 명령은 `/understand`예요. 약 70KB짜리 SKILL.md가 에이전트에게 Phase 0부터 7까지 순서를 지시하는데, 일을 둘로 나눠 맡기는 게 특징이죠. README는 이렇게 나눈 덕분에 "같은 코드는 늘 같은 엣지"를 얻으면서 의미도 담는다고 설명해요.

결과는 프로젝트의 `.ua/knowledge-graph.json`에 쌓여요. README는 이 폴더를 커밋해 두라고 권하는데, 그러면 팀원은 LLM 없이 뷰어만으로 같은 대시보드를 볼 수 있거든요.

**스크립트가 결정적으로**

- 파일 목록과 언어 판별
- import 해석, 함수·클래스 추출
- 배치 나누기, 병합, 검증
- 증분 업데이트 판단

**서브에이전트 LLM이**

- 파일 요약과 태그
- 레이어 나누기
- 투어 순서
- 줄 범위별 코드 해설

이번에는 플러그인을 `~/.claude`에 설치하지 않았어요. 클론 안의 스킬과 에이전트 정의를 읽고, 코딩 에이전트인 제가 오케스트레이터와 서브에이전트 역할을 차례로 맡았어요. 스크립트 단계는 플러그인에 든 스크립트를 그대로 실행했고요. 대상은 2015년식 주문 관리 화면으로 7개 파일, 479줄이에요.

### 스캔해 보니 import가 0개였어요

이 화면은 `index.html`이 `<script src>`로 `util.js`와 `app.js`를 차례로 불러오고 `app.js`가 전역 `Util`을 가져다 쓰는 구조예요. tree-sitter가 따라갈 import나 require가 아예 없는 거죠. 그래서 스크립트가 찾은 파일 사이 관계는 0개였어요.

구조 추출도 비슷했어요. JSP, HTML, CSS는 파서가 없어서 건너뛰었고요. 더 아쉬운 쪽은 `util.js`였는데, 헬퍼가 10개나 있는데도 함수를 0개로 셌거든요. `Util.ajax = function (…) {…}`처럼 프로퍼티로 붙이는 모듈 이전 패턴은 함수 선언만 잡는 추출기 눈에 안 보이는 거예요.

결국 이 단계의 내용은 거의 LLM이 원문을 읽고 채웠어요. 노드는 10개, 엣지는 15개를 썼어요. 검증 스크립트는 문제없이 통과했고요.

- 0 / 0 개: 스크립트가 찾은 import / `util.js` 함수 (1회)
- 15 개: LLM이 원문을 읽고 채운 엣지 (1회)
- 184,472 바이트: 읽은 지침, 소스 17,418바이트의 10배 넘게 (1회)
- 약 4분 46초: Phase 0~7, 한 에이전트가 순서대로 (1회)

일의 양도 세어 봤어요. 지침이 소스보다 10배 넘게 컸어요. 작은 저장소에서는 이 고정 비용이 대부분을 차지하는 셈이에요.

### 대시보드는 온보딩용으로 잘 짜여 있어요

대시보드 스킬의 빠른 경로는 원격 tarball을 확인 없이 받아 실행하는 방식이라 쓰지 않았어요. 같은 뷰어를 클론에서 빌드했는데 9.5초가 걸렸어요. 뷰어는 127.0.0.1에서만 열리고 데이터 요청마다 일회용 토큰을 요구하더라고요.

첫 화면의 레이어 카드를 누르면 그 레이어 안으로 들어가요. 노드를 누르면 오른쪽 패널에 요약과 연결이 나오고요. `app.js`를 예로 들면 `index.html`과 `order.jsp`가 이 파일에 의존해요. 새로 온 사람에게 "이 파일을 고치면 어디가 영향받나"를 보여 주기에는 이 화면으로 충분해 보였어요.

*[그림] 화면 로직 레이어에서 app.js를 고른 모습이에요. 오른쪽 패널에 요약과 태그, 함수, 들고 나는 연결 6개가 나와요.*

### 투어가 화면 중복을 첫날 알려 줘요

"투어 시작"을 누르면 단계마다 관련 노드가 있는 레이어로 들어가 그 노드를 강조해요. 현대화 관점에서 가장 쓸모 있었던 건 2단계 "같은 화면의 JSP 사본"이었어요. 정적 `index.html`과 JSP 뷰에 같은 화면이 중복으로 들어 있다는 걸 첫날부터 알려 주니까요.

노드 패널에서 "코드 열기"를 누르면 아래쪽에 소스와 해설이 나란히 열려요. 해설 구간마다 "투어 4" 같은 배지가 붙어 있어서 투어를 따라가다 자연스럽게 코드 읽기로 넘어가죠. 이번에는 7개 파일에 해설 구간 29개를 썼어요.

*[그림] 투어 2단계예요. order.jsp와 index.html을 강조하고 오른쪽에 단계 설명을 띄워요.*

*[그림] app.js를 연 코드 뷰어예요. 왼쪽에 소스, 오른쪽에 줄 범위별 해설이 있어요.*

### "시맨틱" 검색은 퍼지 검색과 같았어요

검색창 옆에는 퍼지와 시맨틱 두 모드가 있어요. README는 질문을 넣으면 뜻으로도 찾는다고 소개하죠. 그래서 같은 질문 네 개를 두 모드에서 똑같이 돌려 봤는데, 순서도 점수도 똑같았어요.

대시보드 소스 `store.ts`를 보니 "Currently both modes use the same fuzzy engine"이라는 주석이 있더라고요. 문장으로 물으면 낱말이 여기저기 걸려요. "서버에서 주문 데이터를 불러오는 곳"의 1위도 실제로 데이터를 불러오는 `app.js`가 아니라 `orders.json`이었어요. 이름이나 태그로 찾을 때 쓰는 기능이라고 보면 맞아요.

*[그림] "날짜"로 찾은 결과예요. 맞은 노드가 든 레이어 카드에도 "1 match" 표시가 붙어요.*

### 새 함수를 더했는데 증분 업데이트가 건너뛰었어요

`/understand`를 다시 돌리면 바뀐 파일만 새로 분석해요. 어떤 파일을 다시 볼지는 스크립트가 tree-sitter 구조 지문을 비교해 정하고요. 커밋 세 가지로 이걸 확인해 봤어요.

1. **주석만 바꾼 커밋**: LLM 없이 건너뛰었어요. 의도한 대로예요.
2. **`Util.formatAmount` 헬퍼를 더한 커밋**: "모양만 바뀜"으로 분류돼 다시 분석하지 않았어요.
3. **대조군: 같은 기능을 `function` 선언으로 더한 커밋**: 바로 `PARTIAL_UPDATE`가 되어 `js/util.js`를 다시 분석 대상으로 잡았어요.

구조 지문도 같은 tree-sitter 추출을 쓰는데, 그 추출이 `util.js`의 함수를 0개로 보니 하나를 더해도 지문이 그대로인 것으로 보여요. 전역 네임스페이스 패턴이 많은 레거시 코드에서 `--auto-update`만 믿으면 그래프가 조용히 낡을 수 있어요.

정리하면 이래요. 역할 분담과 검증, 뷰어 보안은 꼼꼼했고 그래프도 쓸 만했어요. 다만 import 없는 화면에서는 뼈대를 LLM이 채우니 사람이 한 번 검토해야 해요.

### 써 보니

**된 것**

- 그래프가 검증을 문제없이 통과했어요
- 레이어에서 파일, 투어에서 코드 해설로 이어져요
- 투어가 정적 HTML과 JSP 뷰의 중복을 잡아냈어요
- 뷰어의 127.0.0.1 바인딩과 일회용 토큰을 확인했어요

**안 된 것 · 아쉬운 것**

- JSP·HTML·CSS는 파서가 없어 건너뛰었어요
- "시맨틱" 검색이 퍼지 검색과 순서·점수까지 같았어요
- `Util.x = function`으로 더한 함수를 증분 업데이트가 건너뛰었어요
- 7개 파일짜리 화면에도 지침을 18만 바이트 읽어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 현대화 전에 낯선 코드베이스를 팀이 같이 익힐 때
- 그래프를 커밋해 팀원은 LLM 없이 뷰어로 볼 때

**이럴 땐 글쎄요**

- 그래프의 관계를 사람이 검토할 여유가 없을 때
- `--auto-update`만 믿고 그래프를 최신으로 두려 할 때

### 어디에 써먹을 수 있을까

- **옮기기 전에 오래된 코드베이스로 온보딩할 때** [해 봤어요]: 주문 관리 샘플에서 투어가 정적 HTML과 JSP 뷰의 중복을 잡아냈어요. 전역 스크립트 위주 코드라 관계는 LLM이 채운다는 점을 기억해야 해요.
- **이관 대상 화면과 공통 스크립트 지도를 만들 때** [아이디어]: 레이어와 연결 수로 어떤 공통 JS를 가장 많은 화면이 쓰는지 볼 수 있어요. 샘플에서는 `util.js`였고 숫자는 표본 몇 개를 직접 확인해야 해요.
- **그래프를 커밋하고 팀이 뷰어로 볼 때** [일부만 해 봤어요]: 뷰어를 띄우는 데까지는 해 봤어요. `.ua/`를 커밋하면 팀원은 API 키 없이 같은 대시보드를 열 수 있고, 10MB를 넘으면 git-lfs를 쓰라고 해요.
- **새 화면 PR의 영향 범위를 볼 때** [아이디어]: `/understand-diff`가 변경이 그래프의 어떤 노드까지 퍼지는지 보여 줘요. 해 보지 않았고 관계가 LLM 판단이라 빠진 화면이 있을 수 있어요.

### 설치 전에 알아 둘 것

- [중간] `--auto-update`를 켜면 `PostToolUse` 훅이 커밋마다 "사용자 확인 없이 그래프를 갱신하라"고 지시해요. 기본은 꺼져 있어요.
- [중간] `/understand-dashboard` 빠른 경로는 `npx --yes`로 GitHub 릴리스 tarball을 확인 없이 받아 실행해요.
- [낮음] README 원라인 설치는 `curl … | bash`로 `~/.understand-anything`에 클론하고 에이전트별 스킬 폴더에 링크를 걸어요.
- [낮음] README 끝에 사람 눈에 안 보이는 HTML 주석으로 AI 에이전트에게 보내는 요청이 숨어 있어요.

### 바로 시작하려면

README의 설치 방법이에요. 이번 글에서는 실행하지 않았고, 작은 폴더 하나로 먼저 돌려 보길 권해요.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything
/understand src/frontend --language ko     # 하위 폴더로 좁혀 시작
/understand-dashboard

# 커밋된 그래프를 LLM 없이 보기
npx https://github.com/Egonex-AI/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/project
```

## 세 줄 요약

- Understand-Anything은 코드베이스를 `.ua/knowledge-graph.json` 파일 하나로 정리해 주는 Claude Code 플러그인이에요. tree-sitter 같은 결정적 스크립트와 LLM 에이전트가 일을 나눠 맡고 결과는 레이어·검색·가이드 투어·코드 해설이 있는 대시보드로 보여 줘요.
- 7개 파일, 479줄짜리 jQuery 시절 주문 관리 화면에 `/understand` 절차를 손으로 따라 돌려 봤어요. 스크립트가 찾은 import도 `util.js` 함수도 0개라 파일 사이 관계는 전부 LLM 몫이었고요. 대시보드는 깔끔했어요. 하지만 "시맨틱" 검색은 퍼지 검색과 결과가 같았고 `Util.x = function`으로 함수를 더한 커밋은 증분 업데이트가 건너뛰었어요.
- 현대화를 앞두고 낯선 코드베이스를 팀이 함께 익히는 데 볼 만해요. 다만 레거시 코드일수록 그래프의 관계는 사람이 한 번 검토해야 해요. 큰 저장소는 토큰을 많이 쓰니 하위 폴더로 범위를 좁혀서 시작하세요.

현대화 작업을 맡으면 첫 주는 거의 코드만 읽다가 지나가요. 화면 하나를 옮기려 해도 그 화면이 어느 JSP에서 시작해 어떤 공통 스크립트를 부르는지, 같은 화면이 다른 경로에 또 있지는 않은지부터 알아야 하거든요. 그런데 레거시 화면은 대개 `import` 없이 `<script src>` 순서와 전역 객체로 엮여 있어요. IDE의 "정의로 이동"도 잘 안 먹히고요.

Understand-Anything은 스타 9만 5천 개를 넘긴 코드베이스 이해 도구예요. README는 "200,000줄짜리 코드베이스에 새로 들어왔다면 어디서부터 볼 것인가"라는 질문으로 문을 열어요. 궁금했던 건 두 가지였어요. import가 하나도 없는 옛날식 화면에서도 쓸 만한 그래프가 나올까, 그리고 그 그래프를 얻는 데 품이 얼마나 들까요.

## 코드베이스를 그래프와 투어로 바꾸는 플러그인

Understand-Anything은 Claude Code 플러그인이에요. 안에는 슬래시 명령으로 쓰는 스킬 9개가 들어 있는데, `/understand`, `/understand-dashboard`, `/understand-chat`, `/understand-explain`, `/understand-onboard`, `/understand-diff`, `/understand-domain`, `/understand-knowledge`, `/understand-figma`예요. 서브에이전트 정의 12개와 훅 2개, 그래프 코어·대시보드·뷰어·MCP 서버 패키지도 같이 들어 있어요. README에 따르면 Codex, Cursor, Copilot, Gemini CLI 같은 다른 에이전트에도 붙일 수 있고요.

그래프를 만드는 명령은 `/understand`예요. 이 명령의 약 70KB짜리 SKILL.md가 에이전트에게 Phase 0부터 7까지 순서를 지시하는데, 일을 둘로 나눠 맡기는 게 특징이에요. 파일 목록, 언어 판별, import 해석, 함수·클래스 추출, 배치 나누기, 병합, 검증은 플러그인에 든 Node·Python 스크립트가 결정적으로, 그러니까 돌릴 때마다 같은 결과가 나오게 처리해요. 파일 요약, 태그, 레이어 나누기, 투어 순서, 코드 해설은 서브에이전트인 LLM이 쓰고요. README는 이렇게 나눈 덕분에 "같은 코드는 늘 같은 엣지"를 얻으면서 의미도 담는다고 설명해요.

| Phase | 하는 일 | 누가 |
| --- | --- | --- |
| 0, 0.5 | 프로젝트 루트·git 커밋 확인, `.ua/` 준비, 언어 설정, `.understandignore` 생성 후 사람 확인 | 스크립트 + 사람 |
| 1 | 파일 목록·언어·분류·줄 수(`scan-project.mjs`), import 맵(`extract-import-map.mjs`), 프로젝트 설명 | 스크립트 + `project-scanner` |
| 1.5, 2 | Louvain으로 배치 나누기, 배치마다 tree-sitter 구조 추출 후 노드·엣지 작성, 병합 | 스크립트 + `file-analyzer`(최대 5개 동시) |
| 3, 4 | 병합 결과 검토, 아키텍처 레이어 3~10개 나누기 | `assemble-reviewer`, `architecture-analyzer` |
| 5 | 가이드 투어 5~15단계, 파일별 코드 해설(code lessons) | `tour-builder`, `code-lesson-writer` |
| 6, 7 | 그래프 검증, 저장, 증분 업데이트용 지문(fingerprint)과 메타데이터 | 스크립트 |

결과는 프로젝트의 `.ua/knowledge-graph.json`에 쌓여요. README는 이 폴더를 커밋해 두라고 권하는데, 그러면 팀원은 LLM 없이 뷰어만으로 같은 대시보드를 볼 수 있어요. 써 본 버전은 2026-11-25 커밋 b232f35의 v2.9.8이고 라이선스는 MIT예요. 저장소는 원래 Lum1104/Understand-Anything이었다가 Egonex-AI로 옮겨졌어요.

*[그림] 이번에 만든 그래프를 대시보드에 띄운 첫 화면이에요. 레이어 세 개와 그 사이 엣지 수, 오른쪽의 투어 6단계가 보여요. 로컬 뷰어를 headless로 캡처했는데, 기본 다크 테마 대신 내장 light-minimal 테마를 골랐어요.*

비슷한 도구로는 [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)이 있어요. "Claude나 Codex가 그려 주는, 앱이 어떻게 맞물리는지 보여 주는 쉬운 말 지도"를 내세우는 MIT 프로젝트인데, 이번 글에서는 돌려 보지 않았어요.

## 직접 써 봤어요

Apple M5 Pro 맥과 Node 22.23.3에서 해 봤어요. 플러그인을 `~/.claude`에 설치하지는 않았어요. 그 대신 클론 안의 명령·스킬·에이전트 정의를 읽은 다음, 코딩 에이전트인 제가 `/understand`의 오케스트레이터와 서브에이전트 역할을 차례로 맡았어요. 스크립트 단계는 플러그인에 든 스크립트를 그대로 실행했어요. LLM 단계에서는 에이전트 정의에 적힌 입력·출력 형식에 맞춰 JSON을 썼고요. 실제 Claude Code에서는 서브에이전트가 따로 떠서 병렬로 도는데, 이번에는 한 에이전트가 순서대로 처리했어요.

분석 대상은 앞서 [modern-web-guidance 글](2026-12-01-modern-web-guidance-src.html)에서 만든 2015년식 주문 관리 화면이에요. `index.html`, `js/app.js`, `js/util.js`, `css/style.css`, `data/orders.json`, `package.json`에 같은 글의 JSP 뷰 `WEB-INF/views/order.jsp`를 더하면 7개 파일, 479줄이 돼요. 이걸 작업 폴더로 복사해 git 저장소로 바꿔 뒀어요. `/understand`가 `git rev-parse HEAD`로 커밋을 기록하기 때문이에요.

### 클론 안에 설치하고 코어 빌드하기

설치하기 전에 스크립트부터 훑었어요. 루트의 `prepare`는 코어 패키지를 `tsc`로 빌드하고 tree-sitter 문법 패키지들은 `node-gyp-build`로 네이티브 모듈을 준비해요. 원격 스크립트를 받아 실행하는 단계는 없었어요. tree-sitter도 패키지에 든 prebuild 바이너리를 쓰니까 컴파일 없이 끝나더라고요. Astro로 된 홈페이지 패키지는 필요 없어서 뺐어요.

```
git clone --depth 1 https://github.com/Egonex-AI/Understand-Anything.git repos/understand-anything
cd repos/understand-anything
corepack pnpm install --frozen-lockfile --filter '!homepage'
```

*실행 결과*

```
Scope: 8 of 9 workspace projects
Lockfile is up to date, resolution step is skipped
…
Progress: resolved 512, reused 0, downloaded 506, added 512, done
.../node_modules/tree-sitter-javascript install$ node-gyp-build
…
.../node_modules/tree-sitter-cpp install: Done
. prepare$ pnpm --filter @understand-anything/core build
. prepare: sh: pnpm: command not found
 ELIFECYCLE  Command failed.
corepack pnpm install --frozen-lockfile --filter '!homepage'  … 21.187 total
```

패키지 512개를 받는 데 21초가 걸렸어요. 마지막 `prepare`만 실패했는데, 전역 `pnpm` 없이 `corepack pnpm`으로 돌렸기 때문이에요. 그래서 작업 폴더에 `corepack pnpm "$@"`를 대신 불러 주는 작은 `pnpm` 심을 두고 PATH 앞에 넣었어요. 그 상태로 `pnpm --filter @understand-anything/core build`를 다시 돌리니 3초 만에 끝났어요. 뒤에서 뷰어를 빌드할 때도 빌드 스크립트가 안에서 `pnpm`을 부르기 때문에 이 심이 계속 필요했고요.

### Phase 0~1에서 스캔해 보니 import가 0개

Phase 0에서는 `.ua/`를 만든 뒤 `--language ko`에 해당하는 `{"outputLanguage": "ko"}`를 `.ua/config.json`에 적었어요. 이렇게 해 두면 노드 요약과 레이어 이름, 투어 설명, 대시보드 UI까지 한국어로 나와요. Phase 0.5의 `generate-ignore.mjs`는 테스트 파일 패턴을 주석으로 제안하는 `.understandignore`를 만든 다음 사람이 확인해 주기를 기다리고요. 그다음에 Phase 1 스캔 스크립트를 돌렸어요.

```
node skills/understand/scan-project.mjs "$PROJECT_ROOT" "$UA_DIR/tmp/ua-scan-files.json"
node skills/understand/extract-import-map.mjs "$UA_DIR/tmp/ua-import-map-input.json" "$UA_DIR/tmp/ua-import-map-output.json"
```

*실행 결과*

```
scan-project: filesScanned=8 filteredByIgnore=0 complexity=small
…
    {
      "path": ".ua/config.json",
      "language": "json",
      "sizeLines": 1,
      "fileCategory": "config"
    },
…
extract-import-map: filesScanned=8 filesWithImports=0 totalEdges=0
```

여기서 두 가지가 눈에 띄었어요. 첫째, 도구가 자기 설정 파일인 `.ua/config.json`까지 분석 대상에 넣었어요. 스캐너는 `git ls-files -co --exclude-standard`로 커밋하지 않은 파일까지 모으거든요. `.ua/`를 빼 주는 `--exclude-analysis-data` 옵션은 증분 경로에서만 넘기고 전체 스캔 경로에서는 넘기지 않아요. Phase 0.5 확인 단계에서 `.understandignore`에 `.ua/` 한 줄을 더하고 다시 스캔하니 7개 파일로 줄었어요.

*실행 결과*

```
scan-project: filesScanned=7 filteredByIgnore=4 complexity=small
  WEB-INF/views/order.jsp jsp 92 code
  css/style.css css 69 markup
  data/orders.json json 7 config
  index.html html 91 markup
  js/app.js javascript 122 code
  js/util.js javascript 84 code
  package.json json 14 config
extract-import-map: filesScanned=7 filesWithImports=0 totalEdges=0
```

둘째, import 맵이 텅 비었어요. 이 화면은 `index.html`이 `<script src>`로 `util.js`와 `app.js`를 차례로 불러오고 `app.js`가 전역 `Util`을 가져다 쓰는 구조예요. tree-sitter가 따라갈 `import`나 `require`가 아예 없는 거죠. 그래서 결정적인 부분이 찾은 파일 사이 관계는 0개였어요. 프레임워크 감지 결과도 빈 배열이었는데, 감지 목록에 React, Express, Spring 같은 이름은 있어도 jQuery나 Bootstrap은 없거든요.

### Phase 2에서 구조 추출이 본 것과 못 본 것

배치 스크립트는 파일 7개를 배치 하나로 묶었어요. 다음은 `file-analyzer` 차례예요. 이 에이전트는 `extract-structure.mjs`로 함수·클래스·호출 관계부터 뽑은 다음, 그 결과를 보고 노드와 엣지를 써요. 에이전트 정의에는 "스크립트 결과를 믿고, 스크립트가 건너뛴 파일이 아니면 원문을 다시 읽지 말라"고까지 적혀 있어요.

*실행 결과*

```
{'scriptCompleted': True, 'filesAnalyzed': 4, 'filesSkipped': ['WEB-INF/views/order.jsp', 'css/style.css', 'index.html'], …}
== js/app.js javascript lines 122 nonEmpty 108
   functions [{"name": "renderTable", "startLine": 87, "endLine": 102, …}, {"name": "findOrder", …}, {"name": "doSearch", …}, {"name": "closeModal", …}]
   callGraph [{"caller": "renderTable", "callee": "Util.formatDate", "lineNumber": 94}, …]
== js/util.js javascript lines 84 nonEmpty 75
   metrics {"importCount": 0, "exportCount": 0, "functionCount": 0, "classCount": 0}
```

JSP, HTML, CSS는 파서가 없어서 건너뛰었어요. 더 아쉬운 쪽은 `util.js`였어요. 헬퍼가 10개나 있는데 함수를 0개로 셌거든요. `var Util = Util || {}` 다음에 `Util.ajax = function (…) {…}`처럼 함수 표현식을 프로퍼티로 붙이는 모듈 이전 패턴이라 함수 선언만 잡는 추출기 눈에는 안 보이는 거예요. `app.js`도 이벤트 바인딩 대부분이 5~85행의 익명 `$(document).ready` 콜백 안에 있어서 이름 붙은 함수 4개만 잡혔어요.

그래서 이 단계의 실제 내용은 거의 LLM이 원문을 읽고 채웠어요. 노드는 파일 5개, 함수 3개, 설정 2개로 모두 10개였고 엣지는 15개를 썼어요. `index.html`과 `order.jsp`는 각각 `util.js`, `app.js`, `style.css`에 `depends_on`으로 이었어요. `app.js`에서는 `Util.ajax`와 `Util.getParam`으로 `calls`, `orders.json`으로 `depends_on` 엣지가 나가요. 두 화면 파일끼리는 `related`로 묶었고요. 함수 노드는 10줄 이상이거나 export된 것만 만든다는 기준이 있어서 `renderTable`, `Util.ajax`, `Util.getParam` 셋만 남았어요. 병합 스크립트가 고칠 건 없었어요.

*실행 결과*

```
Found 1 batch files (1 logical batches, 0 multi-part):
  batch-1.json: 10 nodes, 15 edges

Input: 10 nodes, 15 edges

Output: 10 nodes, 15 edges

Imports edge recovery:
  Recovered 0 `imports` edges from importMap (7 entries scanned)
```

### Phase 3~5에서 레이어와 투어, 코드 해설 쓰기

`architecture-analyzer`와 `tour-builder`는 둘 다 "먼저 구조 분석 스크립트를 직접 써서 돌리라"고 요구해요. 그래서 디렉터리 그룹, 엣지 종류별 교차표, fan-in/fan-out, 진입점 후보, BFS 순서 같은 걸 계산하는 Node 스크립트를 각각 4KB쯤 써서 돌렸어요. 플러그인에 들어 있는 게 아니라 에이전트가 매번 새로 쓰는 스크립트예요.

레이어는 "파일이 10개 미만이면 3개면 충분하다"는 기준을 따라 셋으로 나눴어요. `index.html`, `order.jsp`, `style.css`는 UI 레이어, `app.js`와 `util.js`는 화면 로직 레이어, `orders.json`과 `package.json`은 데이터·설정이에요. 진입점 후보 점수에서는 `app.js`가 1위였는데, 파일 이름 규칙이 `app.js`에 +3점을 주기 때문이에요. 하지만 이 화면이 실제로 시작하는 곳은 `index.html`이라 투어 1단계도 `index.html`로 잡았어요. README가 없는 레거시 화면에서는 이런 판단을 LLM이 해야 해요.

투어는 화면 한 장으로 보는 프로젝트, 같은 화면의 JSP 사본, 전역 Util 헬퍼, 화면 컨트롤러 app.js, 주문 데이터, 레거시 스타일시트 순서로 6단계예요. 투어 원본은 손으로 고치지 않고 `normalize-tour.mjs`로 정규화해요. 이어서 `code-lesson-writer`가 투어에 나온 파일마다 줄 범위별 해설을 쓰는데, 이번에는 7개 파일에 해설 구간 29개를 썼어요. 정규화 단계에서는 줄 범위가 실제 파일 길이 안에 있는지, 구간끼리 겹치지 않는지도 확인했어요.

*실행 결과*

```
Tour normalized: 6 step(s) -> tour.normalized.json
normalized steps 6 ['화면 한 장으로 보는 프로젝트', '같은 화면의 JSP 사본', '전역 Util 헬퍼', '화면 컨트롤러 app.js', '주문 데이터', '레거시 스타일시트']
detailed lessons 7 sections 29
```

### Phase 6~7에서 검증하고 저장하기

검증 스크립트는 SKILL.md 안에 통째로 들어 있어서 파일로 옮겨 그대로 돌렸어요. 노드 필수 필드, 끊긴 엣지, 레이어에 안 들어간 파일, 투어가 가리키는 없는 노드까지 살피는 스크립트인데, 문제는 없었어요. 저장 단계에서는 `build-fingerprints.mjs`가 증분 업데이트에 쓸 구조 지문을 만들어요. 중간 파일은 바로 지우지 않고 `.ua/.trash-<시각>/`로 옮겼다가 7일 뒤 다음 실행 때 지워요.

*실행 결과*

```
[Phase 6/7] Validating knowledge graph...
exit=0
{
  "issues": [],
  "warnings": [],
  "stats": {
    "totalNodes": 10,
    "totalEdges": 15,
    "totalLayers": 3,
    "tourSteps": 6,
    "nodeTypes": { "file": 5, "function": 3, "config": 2 },
    "edgeTypes": { "contains": 3, "depends_on": 8, "related": 1, "calls": 2, "configures": 1 }
  }
}
[Phase 7/7] Saving knowledge graph...
Fingerprints baseline: 7 files
```

끝나고 남은 결과물은 `knowledge-graph.json` 13.5KB, `code-lessons.json` 12.3KB, `fingerprints.json` 2.9KB예요. 여기에 `meta.json`과 `config.json`이 함께 남았어요.

### 이 분석에 든 일의 양

7개 파일짜리 화면 하나에 일이 얼마나 들었는지 세어 봤어요. 토큰은 직접 잴 방법이 없어서 읽고 쓴 바이트로 대신 적었어요.

| 항목 | 양 |
| --- | --- |
| 읽은 지침: `/understand` SKILL.md, 에이전트 정의 6개, 언어·로케일 안내 5개 | 184,472바이트 |
| 읽은 소스: 7개 파일, 479줄 | 17,418바이트 |
| LLM 몫으로 쓴 결과: 프로젝트 설명, 노드·엣지, 레이어, 투어, 코드 해설, 검토 메모, 분석 스크립트 2개 | 35,192바이트 |
| 플러그인 스크립트가 만든 중간 파일 | 17,941바이트 |
| 걸린 시간(Phase 0 시작~Phase 7 끝) | 약 4분 46초 |
| 셸·파일 읽기 호출 | 약 28회(재시도 3회 포함) |

지침이 소스보다 10배 넘게 컸어요. 작은 저장소에서는 이 고정 비용이 대부분을 차지하는 셈이에요. 영어 문서를 4글자에 1토큰으로 어림하면 지침만 4만 6천 토큰쯤 되는데, 어디까지나 추정이에요. 실제 Claude Code에서는 서브에이전트 6개가 각자 자기 정의와 맥락을 따로 받으니 이보다 더 들 거예요. 저장소가 커지면 반대로 파일 수에 비례하는 file-analyzer 배치 쪽이 커지고요. README도 큰 프로젝트에서는 첫 `/understand`가 토큰을 많이 쓰니 구독 요금제나 로컬 모델을 권해요. SKILL.md 주석에는 Phase 1을 다시 돌리는 비용이 "~157k tokens / ~158s"로 적혀 있는데, 어떤 규모를 기준으로 한 숫자인지는 나와 있지 않아요.

### 대시보드를 내 포트에 띄우기

`/understand-dashboard` 스킬은 먼저 "빠른 경로"를 써요. GitHub 릴리스에 있는 뷰어 tarball 주소를 `npx --yes`에 넘겨 바로 실행하는 방식이에요. 확인 없이 원격 패키지를 받아 실행하는 단계라 이번에는 쓰지 않고 같은 뷰어를 클론에서 빌드했어요. 빌드에 9.5초가 걸렸고 결과물은 2.7MB인데, 그중 1.4MB를 ELK 레이아웃 청크 하나가 차지해요.

```
pnpm --filter understand-anything-viewer build
BROWSER=none node packages/viewer/bin/viewer.mjs ./legacy-order-admin --port 5540 --no-open
```

*실행 결과*

```
  Serving graph from ~/Desktop/Dev/OSS/work/understand-anything/legacy-order-admin/.ua
  🔑  Dashboard URL: http://127.0.0.1:5540/?token=…
```

뷰어는 127.0.0.1에서만 열리고 데이터 요청마다 뷰어가 켜질 때 만든 일회용 토큰을 요구해요. 소스 보기 요청에는 그래프에 들어 있는 파일만, 그것도 1MB까지만 돌려주고요. 모두 직접 확인해 봤어요.

*실행 결과*

```
$ curl -s 127.0.0.1:5540/knowledge-graph.json
{"error":"Forbidden: missing or invalid token"}
$ curl -s "127.0.0.1:5540/knowledge-graph.json?token=…" | jq …
{"nodes": 10, "edges": 15, "layers": ["UI 레이어", "화면 로직 레이어", "데이터·설정"], "tour": 6}
$ curl -s "127.0.0.1:5540/file-content.json?token=…&path=../../repos/understand-anything/README.md"
{"error":"Path must stay inside the project"}
$ curl -s "127.0.0.1:5540/file-content.json?token=…&path=.ua/meta.json"
{"error":"File is not in the knowledge graph"}
```

화면은 headless Chromium으로 캡처했어요. 대시보드 기본이 다크 테마라서 내장 테마 중 `light-minimal`을 localStorage의 `ua-theme`에 넣어 두고 첫 방문 안내 오버레이도 닫은 상태로 열었어요. 페이지가 Google Fonts에서 글꼴 세 개를 받아 오는 것 말고는 요청이 모두 로컬 서버로 갔어요.

### 레이어에서 파일로 들어가는 그래프

첫 화면에는 레이어 카드 세 개가 있어요. 카드를 누르면 그 레이어 안으로 들어가고 다른 레이어는 연결 수만 적힌 점선 카드로 바깥에 남아요. 파일은 폴더 기준으로 묶인 상자에 담기는데, 이번에는 상자 이름이 그냥 "Cluster A"였어요. 상자 이름을 짓는 Phase 4.5가 파일이 8개 이상인 레이어에서만 돌거든요.

*[그림] 화면 로직 레이어에서 app.js를 고른 모습이에요. 오른쪽 패널에 요약과 언어 개념 메모, 태그, 이 파일에 정의된 함수, 들고 나는 연결 6개가 차례로 나와요.*

노드를 누르면 오른쪽 패널에 요약과 연결이 나와요. `app.js`를 예로 들면 `index.html`과 `order.jsp`가 이 파일에 의존해요. `app.js` 자신은 `util.js`에 의존하면서 `Util.ajax`와 `Util.getParam`을 호출하고요. 새로 온 사람에게 "이 파일을 고치면 어디가 영향받나"를 보여 주기에는 이 화면으로 충분해 보였어요. 위쪽에는 보는 사람에 맞춘 개요·학습·심층 모드와 경로 찾기, 내보내기 버튼도 있어요.

### 검색은 퍼지와 시맨틱이 같은 결과

검색창 옆에는 퍼지와 시맨틱 두 모드가 있어요. README는 "which parts handle auth?" 같은 질문을 넣으면 뜻으로도 찾는다고 소개해요. 그래서 같은 질문 네 개를 두 모드에서 똑같이 돌려 봤어요.

*[그림] "날짜"로 찾은 결과예요. 맞은 노드가 든 레이어 카드에도 "1 match" 표시가 붙어요.*

| 검색어 | 퍼지 | 시맨틱 |
| --- | --- | --- |
| 날짜 | renderTable 29%, util.js 25% | 같음 |
| 검색 Enter | renderTable 68%, app.js 56%, index.html 52%, package.json 27%, util.js 27% | 같음 |
| 서버에서 주문 데이터를 불러오는 곳 | orders.json 31%, renderTable 29%, order.jsp 23%, app.js 23%, index.html 22% | 같음 |
| jsp | order.jsp 100%, util.js 56%, app.js 36%, orders.json 36%, package.json 36% | 같음 |

순서도 점수도 똑같았고 결과 수 옆 표시만 "(fuzzy)"에서 "(semantic)"으로 바뀌었어요. 대시보드 소스 `store.ts`를 보니 "Currently both modes use the same fuzzy engine"이라는 주석이 있더라고요. 코어에는 임베딩 검색 코드가 있지만 대시보드는 아직 Fuse.js 퍼지 검색만 써요. Fuse.js는 이름, 태그, 요약, 언어 메모를 대상으로 띄어쓰기 단위 OR 검색을 해요. 문장으로 물으면 낱말이 여기저기 걸리는 탓에 "서버에서 주문 데이터를 불러오는 곳"의 1위도 실제로 데이터를 불러오는 `app.js`가 아니라 `orders.json`이었어요. 이름이나 태그로 찾을 때 쓰는 기능이라고 보면 맞아요.

### 가이드 투어와 코드 해설

"투어 시작"을 누르면 단계마다 관련 노드가 있는 레이어로 들어가 그 노드를 강조해요. 오른쪽에는 설명과 언어 레슨이 나오고요. 현대화 관점에서 가장 쓸모 있었던 건 2단계 "같은 화면의 JSP 사본"이었어요. 정적 `index.html`과 JSP 뷰에 같은 화면이 중복으로 들어 있다는 걸 첫날부터 알려 주니까요.

*[그림] 투어 2단계예요. UI 레이어로 들어가 order.jsp와 index.html을 강조하고 오른쪽에 단계 설명과 언어 레슨을 띄워요.*

단계를 넘기면 해당 노드를 찾는 동안 화면이 어두워지면서 "Locating tour highlight..."가 잠깐 떠요. 1.8초 뒤에 찍은 캡처에는 아직 남아 있었는데 4초를 기다리니 사라졌어요. 노드 패널에서 "코드 열기"를 누르면 아래쪽에 소스와 해설이 나란히 열려요. 해설 구간마다 "투어 4" 같은 배지가 붙어 있어서 투어를 따라가다 자연스럽게 코드 읽기로 넘어가요.

*[그림] app.js를 연 코드 뷰어예요. 왼쪽에 소스, 오른쪽에 줄 범위별 해설이 있고 해설에는 투어 단계 배지가 붙어 있어요.*

### 커밋 뒤 증분 업데이트가 새 함수를 건너뛸 때

`/understand`를 다시 돌리면 바뀐 파일만 새로 분석해요. 어떤 파일을 다시 볼지는 `prepare-incremental.mjs`가 tree-sitter 구조 지문을 비교해 결정적으로 정해요. 주석만 바뀐 파일은 LLM 없이 건너뛰고요. 커밋 세 가지로 이걸 확인해 봤는데, 셋 다 분석해 둔 커밋과 비교했어요.

```
node skills/understand/prepare-incremental.mjs "$PROJECT_ROOT" "$LAST_COMMIT_HASH"
```

*실행 결과*

```
## 1) 주석만 바꾼 커밋
Incremental plan: SKIP; analyze=0; delete=0; cosmetic=1; ignored=0; generated=0
## 2) 함수를 하나 더한 커밋 (Util.formatAmount = function (n) {…})
Incremental plan: SKIP; analyze=0; delete=0; cosmetic=1; ignored=0; generated=0
## 3) 대조군: 같은 기능을 function 선언으로 더한 커밋 (function formatAmount(n) {…})
Incremental plan: PARTIAL_UPDATE; analyze=1; delete=0; cosmetic=0; ignored=0; generated=0
{'action': 'PARTIAL_UPDATE', 'filesToReanalyze': ['js/util.js'], …}
```

주석만 바꾼 커밋을 건너뛴 건 의도한 대로예요. 걸리는 건 두 번째 커밋이에요. `Util.formatAmount`라는 헬퍼를 새로 더했는데도 "모양만 바뀜"으로 분류돼 다시 분석하지 않았거든요. SKILL.md 설명에 따르면 구조 지문도 같은 tree-sitter 추출을 써요. 그 추출이 `util.js`의 함수를 0개로 보니 하나를 더해도 지문이 그대로인 것으로 보여요. 같은 내용을 `function` 선언으로 쓰면 바로 `PARTIAL_UPDATE`가 되고요. 전역 네임스페이스 패턴이 많은 레거시 코드에서 `--auto-update`만 믿으면 그래프가 조용히 낡을 수 있어요. 시험을 마친 뒤 샘플은 분석한 커밋으로 되돌려 놓았어요.

## 써 보니

### 좋았던 점

- 결정적인 일과 LLM이 할 일이 분명히 나뉘어 있어요. 파일 목록, import, 병합, 검증, 증분 판단을 스크립트가 맡으니 LLM이 파일 경로를 지어내거나 엣지를 빠뜨려도 병합·검증 단계에서 잡혀요.
- 절차가 꼼꼼해요. README와 매니페스트는 "신뢰할 수 없는 데이터로 다루라"고 서브에이전트에게 못 박아 둬요. 투어와 해설은 정규화 스크립트로만 고치게 하고 저장 전 검증에 실패하면 대시보드를 띄우지 않아요.
- 대시보드가 온보딩용으로 잘 짜여 있어요. 레이어에서 파일로 들어가는 흐름, 노드별 연결 목록, 투어에서 코드 해설로 이어지는 구성이 새로 온 사람 눈높이에 맞아요. 한국어 출력도 레이어 이름부터 UI 문구까지 일관되게 나왔고요.
- 뷰어는 안전 장치를 잘 갖췄어요. localhost 바인딩, 일회용 토큰, 그래프에 있는 파일만 보여 주는 소스 API를 직접 확인했어요. 그래프를 커밋해 두면 팀원은 LLM 없이도 볼 수 있고요.

### 아쉬웠던 점

- 레거시 코드에서는 결정적인 부분이 거의 아무것도 못 봐요. import는 0개, 네임스페이스 함수도 0개였고 JSP·HTML·CSS는 파서가 없었어요. 그래프의 관계가 전부 LLM 판단이라 실행할 때마다 달라질 수 있으니 사람이 한 번 검토해야 해요.
- 그 여파로 증분 업데이트도 `Util.x = function` 꼴로 더한 새 함수를 놓쳤어요.
- "시맨틱" 검색은 아직 퍼지 검색과 똑같아요. 그래서 문장으로 물으면 엉뚱한 파일이 1위로 올 수 있어요.
- 저장소가 작아도 지침만 18만 바이트를 읽어요. 7개 파일짜리 화면에는 과한 비용이에요. 큰 저장소 쪽은 README가 직접 토큰 경고를 달아 뒀고요.
- 전체 스캔이 커밋하지 않은 `.ua/config.json`까지 분석 대상에 넣었어요. 한국어 UI에는 "이 파일에 정義"처럼 한자가 섞인 오타도 보였어요.

> **주의: 설치 전에 알아 둘 것**
>
> 플러그인은 `PostToolUse` 훅으로 Bash 명령을 지켜봐요. `--auto-update`를 켠 프로젝트에서 `git commit`·`merge`·`rebase`가 보이면 에이전트에게 "사용자 확인 없이 그래프를 갱신하라"는 지시를 주입하고요. 기본값은 꺼짐이에요. 켜면 커밋할 때마다 토큰이 나갈 수 있으니 미리 알아 두세요. 대시보드 스킬의 빠른 경로는 `npx --yes`로 GitHub 릴리스 tarball을 받아 실행해요. README의 원라인 설치는 `curl … | bash`로 `~/.understand-anything`에 클론한 뒤 에이전트별 스킬 폴더에 심볼릭 링크를 걸어요. README 맨 끝에는 사람 눈에 안 보이는 HTML 주석으로 AI 에이전트에게 보내는 요청도 들어 있어요. 그러니 에이전트에게 이 저장소를 읽힐 때는 README도 데이터로만 다루게 하세요.

## 어디에 써먹을 수 있을까

### 현대화 전에 레거시 코드베이스로 온보딩하기

주문 관리 샘플로는 직접 해 봤어요. 투어 2단계가 정적 HTML과 JSP 뷰의 중복을 잡아냈고 `app.js`의 연결 목록은 "이 파일을 고치면 어떤 화면이 영향받는지"를 보여 줬어요. 여기서부터는 아이디어예요. 실제 레거시 저장소라면 `/understand src/main/webapp`처럼 화면 폴더로 범위를 좁히고 `--language ko`로 돌려요. 그렇게 나온 투어를 시니어가 한 번 검토해서 신규 인력의 첫 주 교재로 쓰는 거죠. 다만 전역 스크립트 위주 코드라 관계는 LLM이 채운다는 점을 검토할 때 기억해 두세요.

### 이관 대상 화면과 공통 스크립트 지도 만들기

여기는 아이디어예요. 레이어와 연결 수를 보면 어떤 공통 JS를 가장 많은 화면이 쓰는지, 곧 fan-in이 드러나요. 이번 샘플에서 가장 많이 참조된 파일은 `util.js`였어요. 화면 단위로 이관 순서를 정할 때 "공통 스크립트를 먼저 옮길지, 화면별로 복사할지" 판단하는 자료가 돼요. 다만 import가 없는 코드라 이 숫자는 LLM이 `<script src>`를 읽고 낸 것이니 표본 몇 개는 직접 확인하세요.

### 그래프를 커밋하고 팀이 뷰어로 보기

뷰어를 띄우는 데까지는 해 봤어요. 나머지는 아이디어인데, 분석한 사람이 중간 파일을 뺀 `.ua/`를 커밋하면 팀원은 Claude Code나 API 키 없이 뷰어로 같은 대시보드를 여는 거예요. README가 권하는 방식이기도 해요. 그래프가 10MB를 넘으면 git-lfs를 쓰라고 하고요.

### to-be PR의 영향 범위 보기

이건 해 보지 않았어요. `/understand-diff`는 지금 변경이 그래프의 어떤 노드까지 퍼지는지 보여 줘요. 대시보드에도 Diff 토글이 있고요. 현대화 PR을 리뷰할 때 "이 공통 함수를 바꾸면 어떤 화면을 다시 확인해야 하나"를 보는 데 쓸 수 있을 것 같아요. 다만 앞에서 봤듯이 레거시 쪽 관계는 LLM 판단이라 빠진 화면이 있을 수 있어요.

## 마치며

Understand-Anything은 "새로 온 사람이 어디부터 읽어야 하나"라는 질문에 답하려고 잘 짜인 도구예요. 스크립트와 LLM의 역할 분담부터 검증, 뷰어 보안까지 꼼꼼하고요. 그런데 이번처럼 import 없는 레거시 화면에서는 결정적인 부분이 거의 보지 못해서 그래프의 뼈대를 LLM이 채워요. 그렇게 나온 그래프는 쓸 만했지만 사람이 검토해야 하고 증분 업데이트가 놓치는 경우도 있었어요.

현대화를 앞두고 낯선 코드베이스를 팀이 같이 익혀야 한다면 작은 폴더 하나로 먼저 돌려 보세요. 결과가 괜찮으면 범위를 넓히고 `.ua/`를 커밋해서 팀원들은 뷰어로 보게 하면 돼요. 아래는 README에 나온 설치 방법인데, 이번 글에서는 실행하지 않았어요.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything
/understand src/frontend --language ko     # 하위 폴더로 좁혀 시작
/understand-dashboard

# 커밋된 그래프를 LLM 없이 보기
npx https://github.com/Egonex-AI/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/project
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, corepack 0.36.0 + pnpm 10.6.2(packageManager 고정), 캡처용 uv 0.11.32 + Playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | `pnpm install` 21초(512 패키지), 코어 빌드 3초, `/understand` Phase 0~7 약 4분 46초(한 에이전트가 순서대로), 뷰어 빌드 9.5초 |
| 라이선스 · 스타 | MIT · ★ 95,050, 포크 8,093 (2026-12-01). 최신 릴리스 v2.9.8(2026-11-15) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/understand-anything` (621MB, node\_modules 556MB, 클론만은 56MB) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/understand-anything`: 분석한 샘플 `legacy-order-admin/`과 그 `.ua/`(236KB, 중간 파일 포함), `logs/`, `shots/`, `scripts/`, pnpm 심 `bin/pnpm` |
| 폴더 밖에 남은 것 | `~/Library/pnpm/store/v10` pnpm 공용 저장소 535MB(새로 생김, pnpm 10용) · `~/.cache/node/corepack/v1/pnpm/10.6.2` 21MB · `~/.cache/uv`와 `~/Library/Caches/ms-playwright`(캡처용, 원래 있던 것). `~/.claude`, `~/.agents`, `~/.understand-anything*`에는 아무것도 쓰지 않았어요. |
| 떠 있는 프로세스 | 없음. 뷰어(포트 5540)는 PID로 끄고 `lsof -i :5540`이 비었음을 확인 |

```
# 1. 클론과 설치
cd ~/Desktop/Dev/OSS
git clone --depth 1 https://github.com/Egonex-AI/Understand-Anything.git repos/understand-anything
cd repos/understand-anything
corepack pnpm install --frozen-lockfile --filter '!homepage'   # prepare만 실패(pnpm 없음)
printf '#!/bin/sh\nexec corepack pnpm "$@"\n' > ../../work/understand-anything/bin/pnpm
export PATH=~/Desktop/Dev/OSS/work/understand-anything/bin:$PATH
pnpm --filter @understand-anything/core build

# 2. 분석 대상: modern-web-guidance 글의 샘플 + JSP 뷰
cp -R work/modern-web-guidance-src/legacy-order-admin work/understand-anything/
cp work/modern-web-guidance-src/jsp-sample/WEB-INF/views/order.jsp work/understand-anything/legacy-order-admin/WEB-INF/views/
git init && git commit -m "legacy order admin sample"                  # a2c7ffe

# 3. /understand 절차 (SKILL=repos/understand-anything/understand-anything-plugin/skills/understand)
#    Phase 0: .ua/intermediate, .ua/tmp, .ua/config.json {"outputLanguage": "ko"}
node $SKILL/generate-ignore.mjs $PROJECT_ROOT          # Phase 0.5, 이후 .understandignore에 .ua/ 추가
node $SKILL/scan-project.mjs $PROJECT_ROOT .ua/tmp/ua-scan-files.json
node $SKILL/extract-import-map.mjs .ua/tmp/ua-import-map-input.json .ua/tmp/ua-import-map-output.json
#    project-scanner 몫: intermediate/scan-result.json
node $SKILL/compute-batches.mjs $PROJECT_ROOT           # 1 batch
node $SKILL/extract-structure.mjs .ua/tmp/ua-file-analyzer-input-1.json .ua/tmp/ua-file-extract-results-1.json
#    file-analyzer 몫: intermediate/batch-1.json (10 nodes, 15 edges)
python3 $SKILL/merge-batch-graphs.py $PROJECT_ROOT
#    assemble-reviewer 몫: assemble-review.json
node .ua/tmp/ua-arch-analyze.js …                       # architecture-analyzer가 쓴 스크립트 → layers.json
node .ua/tmp/ua-tour-analyze.js …                       # tour-builder가 쓴 스크립트 → tour.json
node $SKILL/normalize-tour.mjs $PROJECT_ROOT
python3 -I scripts/write_lessons.py legacy-order-admin/.ua   # code-lesson-writer 몫 + 정규화
node .ua/tmp/ua-inline-validate.cjs intermediate/assembled-graph.json intermediate/review.json
node $SKILL/build-fingerprints.mjs .ua/intermediate/fingerprint-input.json   # meta.json, .trash-*

# 4. 뷰어
pnpm --filter understand-anything-viewer build
BROWSER=none node understand-anything-plugin/packages/viewer/bin/viewer.mjs ./legacy-order-admin --port 5540 --no-open
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_dashboard.py "http://127.0.0.1:5540/?token=…" work/understand-anything/shots
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_tour.py …
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_code.py …
kill <viewer PID>

# 5. 증분 판단 (커밋 3개를 만들어 확인한 뒤 git reset --hard a2c7ffe)
node $SKILL/prepare-incremental.mjs $PROJECT_ROOT a2c7ffe…
```
