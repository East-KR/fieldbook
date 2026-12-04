---
name: 2026-12-01-floorplan
description: "원문 글: Floorplan, 레거시 화면을 쉬운 말 지도로. Claude나 Codex가 코드베이스를 읽은 뒤 파트·파일·요청마다 쉬운 말 이름과 설명을 달아 대화형 지도로 그려 주는 에이전트 스킬이에요."
metadata:
  type: "article"
  title: "Floorplan, 레거시 화면을 쉬운 말 지도로"
  date: "2026-12-01"
  repo: "haydenschmitty/floorplan"
  tags: ["AI×FE", "코드 이해", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 30
  byline: "github.com/haydenschmitty/floorplan 읽는 데 30분 v0.11.0 (94f81b4)"
  human_page: "../../site/2026-12-01-floorplan.html"
---

# Floorplan, 레거시 화면을 쉬운 말 지도로

Claude나 Codex가 코드베이스를 읽은 뒤 파트·파일·요청마다 쉬운 말 이름과 설명을 달아 대화형 지도로 그려 주는 에이전트 스킬이에요.

## 요약

Floorplan은 코딩 에이전트가 코드베이스를 읽고 파트·파일마다 쉬운 말 설명을 단 대화형 지도를 그리게 하는 스킬이에요. Understand-Anything 글과 같은 jQuery 화면에 돌려 보니 스캐너가 찾은 연결은 0개였지만, 설명 규칙 덕에 저장 안 하는 폼 같은 빈 껍데기가 지도에 드러났어요.

**판정: 큰 그림과 이관 초안이라면 추천해요** 가벼운 절차로 코드가 지금 실제로 하는 일을 쉬운 말 지도로 남겨서, 이관 전 기능 목록 초안에 잘 맞아요. 다만 레거시 정적 화면에서는 연결을 에이전트가 다 적어야 했고, 함수 단위로 익히려면 Understand-Anything 쪽이 나아요.

### 지도는 이렇게 그려져요

1. **scan**: 스크립트가 파일·import·요청을 찾아 `scan.json`에 적어요.
2. **`architecture.json`**: 에이전트가 파트와 스캔이 못 본 연결, 흐름, 투어를 써요.
3. **build**: 스크립트가 파트를 배치하고 연결·Health·Screens를 계산해요.
4. **describe**: 에이전트가 파일마다 쉬운 말 이름과 한 줄 설명을 붙여요.
5. **open**: 127.0.0.1에만 열리는 지도 서버로 띄워요.

### 왜 같은 샘플에 돌려 봤나요

Understand-Anything 글에서는 import 한 줄 없는 jQuery 주문 관리 화면을 지식 그래프로 바꿔 봤어요. Floorplan은 그 글에서 비슷한 도구로 한 줄 적고 넘어갔는데, 정작 Floorplan README에는 두 도구를 견주는 비교표가 따로 있더라고요. Understand-Anything은 큰 코드베이스를 함수 단위로 익히는 도구로, 자기는 AI와 같이 만든 앱이 실제로 어떻게 엮여 도는지 보는 도구로 선을 그어요.

그래서 같은 7개 파일, 479줄짜리 샘플에 돌렸어요. 같은 레거시 화면에서 지도가 무엇을 더 보여 주고 무엇을 놓치는지, 일이 얼마나 드는지가 궁금했거든요. Understand-Anything은 다시 돌리지 않고 그 글에 남긴 기록을 기준으로 삼았어요. 플러그인은 설치하지 않고 스킬 폴더만 작업 폴더에 복사했고요.

- 0 대 512 패키지: 설치 의존성, Floorplan 대 Understand-Anything
- 2.9MB: 복사한 스킬 폴더. Understand-Anything 클론은 621MB였어요
- 7개 · 479줄: 두 글이 같이 쓴 주문 관리 샘플

### 코드를 쉬운 말 지도로 바꾸는 스킬

안에 든 건 스킬 하나예요. 27KB짜리 `SKILL.md`가 에이전트에게 순서를 알려 주면 기계적인 일은 의존성 없는 Node 스크립트 8개가 맡아요. 앱을 파트로 나눠 이름과 설명을 붙이는 건 에이전트 몫이고요. 레이아웃 엔진과 글꼴까지 같이 들어 있어서 지도는 오프라인에서도 열려요.

Understand-Anything과 가장 다른 건 독자예요. 기본값이 겨냥하는 사람은 코드를 읽지 않는 앱 주인이거든요. 설명 작성 가이드에는 개발 용어를 쉬운 말로 바꾸는 표가 있고, 빌드도 파트 이름에 개발 용어가 섞이면 경고해요. 여기에 규칙이 하나 더 있어요. 이름이 약속하는 기능이 아니라 코드가 지금 하는 일을 쓰라는 거예요.

*[그림] 이번에 그린 지도의 첫 화면이에요. 외부 하나를 포함한 파트 여섯 개가 연결선으로 이어져 있고 오른쪽에 프로젝트 요약이 나와요.*

### 스캔은 0.1초, 찾은 연결은 0개

절차는 제가 코딩 에이전트가 되어 `SKILL.md`에 적힌 그대로 따랐어요. 스캔 결과는 Understand-Anything 때와 같았어요. `index.html`이 `<script src>`로 스크립트를 불러오고 `app.js`는 전역 `Util`을 쓰는 구조라서 스캐너가 따라갈 import가 없거든요. JSP는 언어 목록에 없어 기본값으로는 지도에서 빠지고, export가 아닌 함수는 세지 않아요.

그래서 뼈대는 제가 채웠어요. 소스 7개를 모두 읽고 `architecture.json`에 파트 여섯 개와 연결, 흐름 2개, 투어 6단계를 적었죠. 빌드 경고는 구체적이었어요. 한국어 문장 안에 든 "CDN"까지 쉬운 말 검사에 걸리더라고요. 요약을 고쳐 쓰고 나서야 경고 없이 빌드됐어요.

- 0 개: 스캐너가 찾은 파일 사이 연결, 지도의 12개는 에이전트가 적음 (1회)
- 58,551 대 184,472 바이트: 읽은 지침, Floorplan 대 Understand-Anything (1회)
- 약 2분 34초: 스캔 시작부터 지도 서버까지 (1회)

### 설명을 쓰다 보니 빈 껍데기가 보였어요

파일마다 이름과 한 줄 설명을 붙이는 단계에서 "지금 하는 일을 쓰라"는 규칙이 통했어요. 규칙에 맞춰 코드를 다시 보다 보니 이름만 보고는 지나쳤을 것들이 설명에 들어갔거든요. 도구가 찾아낸 게 아니라, 규칙이 에이전트에게 그걸 쓰게 한 거예요.

*[그림] 파트 안으로 들어가 JSP 사본을 고른 모습이에요. 노란 칸이 파일에 단 메모예요.*

- 배송지 입력 칸과 "기본 배송지로 저장" 체크박스에는 저장하는 코드가 없어요
- 엑셀 업로드 막대는 40%로 고정된 그림이에요
- `util.js` 헬퍼 10개 중 둘은 아무 데서도 쓰지 않아요
- `package.json`의 라이브러리 6개 중 화면이 불러오는 건 3개뿐이에요
- 다시 로그인 창은 열고 닫기만 하고 로그인은 처리하지 않아요

현대화하면서 옮길 기능과 버릴 껍데기를 가르는 목록의 초안으로 쓰기 좋은 결과였어요. 다만 연결은 에이전트가 읽고 적은 것이니 표본은 직접 확인해야 해요.

### 지도를 열어 둘러봤어요

지도는 127.0.0.1에만 열리는 작은 서버로 띄워요. 처음 열면 "Start here" 투어가 저절로 뜨는데, 제가 쓴 6단계에 첫 번째 흐름이 붙어 7단계가 됐어요. 아래쪽 Ask 막대는 CLI를 못 찾게 해 뒀으니 "Unavailable"로 나오고요.

Flows에서 흐름을 고르면 단계마다 해당 카드 사이로 신호가 움직여요. 처음에는 단계 사이 연결 하나를 빠뜨렸는데 빌드는 아무 경고도 하지 않았어요. 캡처하다가 알아채서 연결을 더하고 다시 빌드했죠. 서버가 문서대로 막혀 있는지도 확인했어요. `/api/` 요청에는 토큰이 필요하고, 다른 호스트 이름으로 들어온 요청은 거절해요.

*[그림] 처음 열면 뜨는 투어 1단계예요. 투어가 가리키는 파트만 진하게 보여요.*

*[그림] "주문 목록이 표에 뜨기까지" 흐름의 3단계예요. 해당 파트 둘만 남고 나머지는 흐려져요.*

### Health와 Screens는 이 샘플에서 볼 게 없었어요

Health는 AI로 만든 앱에서 흔한 실수를 찾는 자동 점검이에요. 코드에 박힌 키나 로그인 없이 데이터를 바꾸는 엔드포인트 같은 걸 봐요. 이 샘플에서는 "No problems found"가 떴는데, 엔드포인트를 하나도 못 찾아 로그인 점검은 하지 못했다고 따로 적혀 있었어요. 깨끗해서가 아니라 볼 게 없어서 나온 결과죠.

Screens 버튼은 아예 없었어요. 화면 감지가 Next.js나 React Router 같은 프레임워크의 라우트 규칙을 읽는 방식이라 정적 HTML이나 JSP는 화면으로 잡히지 않거든요. 그래서 이 두 기능이 무언가를 찾는 모습은 공식 데모로 확인했어요. 레포 네 개로 이뤄진 커피 구독 앱 Brewline의 지도예요.

*[그림] 이 샘플의 Health 패널이에요. 엔드포인트 로그인 점검은 "not checked"로 따로 표시돼요.*

*[그림] 데모 앱의 Health예요. 코드에 적힌 비밀 키와 로그인 없이 데이터를 바꾸는 엔드포인트를 집어내요. 출처: Floorplan 공식 데모*

*[그림] 데모의 Screens에서 선물 페이지를 고르면 폼과 요청, 서버 코드를 지나 결제·이메일 서비스까지 14개 카드가 이어져요. 출처: Floorplan 공식 데모*

### 고친 뒤 갱신은 export에만 민감했어요

지도가 이미 있으면 처음부터 다시 그리지 않고 `refresh.mjs`를 돌려요. 파일마다 내용 해시와 서명을 비교하는데, 서명은 export와 엔드포인트, 문서 주석이에요. 시험 커밋으로 확인해 보니 바뀐 파일은 "edited"로 세지만, 설명에 검토 표시가 붙는 건 `export function`을 더했을 때뿐이었어요.

전역 객체에 함수를 붙이는 레거시 코드라면 새 헬퍼가 생겨도 예전 설명이 그대로 남는 셈이에요. JSP와 데이터, 설정 파일은 고쳐도 모르고요. 대신 Recent work는 쓸 만해 보였어요. 무엇이 왜 바뀌었는지 적고 빌드하면 해당 카드에 초록 "Changed" 표시가 붙거든요. AI가 고친 코드를 검토할 때 곧장 쓸 수 있겠더라고요.

*[그림] 시험 커밋 두 개를 Recent work로 표시한 모습이에요. 캡처 뒤 샘플과 지도는 원래대로 되돌렸어요.*

### 써 보니

**된 것**

- 설치할 게 없고 스캔은 0.1초였어요
- 저장 안 하는 폼, 처리 없는 로그인 창이 설명에 올라왔어요
- 빌드 경고가 구체적이고 Health는 못 본 것까지 밝혀요

**안 된 것 · 아쉬운 것**

- `<script src>`와 JSP는 연결로 잡히지 않아요
- 갱신은 export가 바뀔 때만 검토 표시를 붙여요
- 흐름 단계가 이어졌는지 빌드가 확인하지 않아요

### 같은 샘플, Understand-Anything과 나란히

**Understand-Anything (그 글의 기록)**

- 함수 노드와 줄 범위 코드 해설 29구간
- 개발자용 설명, `--language ko` 옵션
- pnpm 512 패키지, 클론 621MB
- `Util.x = function` 추가 뒤 갱신은 SKIP

**Floorplan (이번)**

- 파트 6, 연결 12, 흐름 2, 투어 6
- 앱 주인용 쉬운 말, UI 문구는 영어
- 의존성 0, 스킬 폴더 2.9MB
- edited로 세지만 검토 표시는 없음

### 어디에 써먹을 수 있을까

- **옮기기 전에 지금 실제로 하는 일 목록을 만들 때** [일부만 해 봤어요]: 주문 관리 샘플에서 저장 안 하는 폼과 쓰지 않는 헬퍼가 지도에 남았어요. 실제 화면 폴더는 해 보지 않았고 연결은 직접 확인해야 해요.
- **새로 옮긴 앱의 화면과 API를 지도로 볼 때** [아이디어]: Next.js나 React Router 앱이면 화면과 요청, 서버 라우트를 스스로 이어 줘요. 빠진 요청을 찾는 데 쓸 수 있을 것 같지만 해 보지 않았어요.
- **기획·QA와 지도를 나눌 때** [일부만 해 봤어요]: 경로와 Ask 막대가 빠진 2.1MB짜리 HTML 하나로 내보내져요. 코드를 안 읽는 사람에게 보내기 좋은데 실제로 공유해 보지는 않았어요.
- **에이전트가 코드 대신 지도를 먼저 보게 할 때** [일부만 해 봤어요]: `query.mjs`의 `find`와 `path`는 돌려 봤어요. `CLAUDE.local.md`에 지도부터 조회하라는 메모를 넣는 부분은 해 보지 않았어요.
- **Understand-Anything과 함께 쓸 때** [아이디어]: 큰 그림은 Floorplan에, 함수 단위 해설은 Understand-Anything에 맡기는 식이에요. 한 저장소에 같이 둘 수 있을 거라고 추정만 했어요.

### 설치 전에 알아 둘 것

- [낮음] 지도 서버가 시작할 때 `claude`·`codex`의 `--version`을 실행하고, Ask를 쓰면 그 CLI가 내 계정으로 코드를 읽어요(읽기 전용).
- [낮음] 스킬은 `allowed-tools`로 자기 스크립트 8개를 확인 없이 실행하도록 미리 허용해 둬요.
- [낮음] 문서에 따르면 지도를 2분 넘게 열어 두면 대기자 명단 카드가 떠요. 누르기 전엔 아무것도 보내지 않고 `FLOORPLAN_NO_PROMPTS=1`로 끌 수 있어요.
- [낮음] `/graph.json`은 토큰 없이 받아지고 프로젝트 절대 경로가 들어 있어요. 다만 127.0.0.1에서만 열려요.

### 바로 시작하려면

먼저 to-be 쪽 저장소나 작은 화면 폴더 하나로 시작해 보세요.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
# 새 세션에서
Make me a floorplan of this app.
# 작업을 더 한 뒤
Update the floorplan.
```

## 세 줄 요약

- Floorplan은 Claude Code·Codex 플러그인이에요. 스캔·빌드·레이아웃은 의존성 없는 Node 스크립트가 하고 앱을 파트로 나눠 이름과 설명을 붙이는 일은 에이전트 몫이에요. 결과는 `floorplan/index.html` 한 파일인데, 127.0.0.1에만 열리는 작은 서버로 띄워요.
- Understand-Anything 글에서 쓴 7개 파일, 479줄짜리 주문 관리 화면에 SKILL.md 절차를 그대로 따라 해 봤어요. 스캐너가 찾은 파일 사이 연결이 0개라서 지도의 연결 12개는 모두 제가 적어 넣었죠. 대신 읽은 지침은 Understand-Anything의 3분의 1 정도인 58,551바이트였고, "지금 실제로 하는 일"을 쓰라는 규칙 덕에 저장하지 않는 배송지 칸이나 처리 코드가 없는 다시 로그인 창 같은 빈 껍데기가 지도에 드러났어요.
- 서버와 API, 화면 프레임워크가 있는 앱에서 제 힘을 내는 도구예요. 레거시 정적 화면에서는 Health·Screens·요청 매칭이 볼 게 없거든요. 현대화 작업이라면 to-be 앱의 지도로, 또는 기획·QA와 나눠 볼 한 장짜리 그림으로 쓰는 게 맞아 보여요.

> **주의: 이 글은 일부만 직접 실행했어요**
>
> `work/floorplan` 안에서 직접 돌린 건 스킬 절차(scan → architecture.json → build → describe → recent → open)와 지도 캡처, 커밋 뒤 갱신(refresh) 실험, 내보내기와 조회예요. 플러그인 설치와 지도 위 Ask 질문, PRD로 그리는 blueprint, Codex 경로는 실행하지 않고 공식 문서와 코드로 정리했어요. `claude plugin install`은 `~/.claude`에 쓰고 Ask는 Claude Code CLI와 계정이 있어야 하거든요. Health와 Screens가 실제로 무언가를 찾는 모습은 공식 호스팅 데모 Brewline을 headless로 캡처해서 보여 드려요.

[Understand-Anything 글](2026-12-01-understand-anything.html)에서는 import 한 줄 없는 jQuery 주문 관리 화면을 지식 그래프로 바꿔 봤어요. Floorplan은 그 글 중간에 "비슷한 도구"로 한 줄 적고 넘어갔던 도구예요. 그런데 정작 Floorplan README에는 "Floorplan, Archify or Understand Anything?"이라는 비교표가 따로 있더라고요. 거기서 Understand-Anything은 큰 코드베이스를 함수 단위로 익히는 도구로, Floorplan은 AI와 같이 만든 내 앱이 실제로 어떻게 엮여 돌아가는지와 무엇을 걱정해야 하는지 보는 도구로 스스로 선을 그어요.

그래서 같은 샘플에 돌려 봤어요. 궁금했던 건 같은 레거시 화면에서 그래프 대신 지도가 무엇을 더 보여 주고 무엇을 놓치는지, 그리고 일이 얼마나 드는지였어요. Understand-Anything은 다시 돌리지 않았고 그 글에 남긴 기록을 기준으로 삼았어요.

## 한마디로 코드베이스를 쉬운 말 지도로 바꾸는 스킬

Floorplan은 Claude Code와 Codex용 플러그인이고 안에 든 건 스킬 `skills/floorplan` 하나예요. 27KB짜리 SKILL.md가 에이전트에게 순서를 알려 주면 기계적인 일은 `scripts/`의 Node 스크립트 8개가 맡아요. status, scan, plan, build, describe, refresh, recent, open이에요. 의존성이 0개라 설치할 패키지가 없고 `package.json`도 `node --test`를 돌리는 데만 써요. 레이아웃 엔진 elkjs와 글꼴까지 `assets/vendor/`에 들어 있어서 지도는 오프라인에서도 열려요.

| 단계 | 하는 일 | 누가 |
| --- | --- | --- |
| 1 scan | 레포·파일·import·엔드포인트·웹 요청을 찾아 `.cache/scan.json`을 쓰고 요약을 출력 | 스크립트 |
| 2~4 | 요약, README, 진입점을 읽고 `architecture.json`(파트, 외부 서비스, 스캔이 못 보는 연결, 흐름, 투어) 작성 | 에이전트 |
| 5 build | 파일을 파트에 배정하고 연결, Health, Screens를 계산해 `graph.json`과 `index.html` 작성 | 스크립트 |
| 6 describe | 파트마다 워크시트를 만들면 에이전트가 파일·엔드포인트마다 이름과 한 줄 설명을 씀 | 스크립트 + 에이전트 |
| 7 recent | 최근 커밋과 변경을 카드에 맞춰 보여 주면 에이전트가 "왜 바뀌었나"를 `recent-work.json`에 씀 | 스크립트 + 에이전트 |
| 8 open | 127.0.0.1에 지도 서버를 띄우고 브라우저를 엶 | 스크립트 |

Understand-Anything과 가장 다른 건 독자예요. 기본값 `audience: "everyone"`이 겨냥하는 사람은 코드를 읽지 않는 앱 주인이거든요. 설명 작성 가이드 `writing-descriptions.md`에는 "endpoint는 앱이 받을 수 있는 요청", "middleware는 모든 요청이 거치는 확인"처럼 개발 용어를 쉬운 말로 바꾸는 표까지 있어요. 빌드도 파트 이름과 요약에 개발 용어가 섞이면 경고하고요. 여기에 "이름이 약속하는 기능이 아니라 코드가 지금 하는 일을 쓰라"는 규칙이 하나 더 있는데, 이번 샘플에서는 이 규칙이 꽤 쓸모 있었어요.

써 본 버전은 0.11.0(커밋 94f81b4, 2026-11-16)이고 라이선스는 MIT예요. 저장소는 2026년 10월 27일에 생겼는데 스타가 7,392개나 돼요.

*[그림] 이번에 그린 지도의 첫 화면이에요. 외부 하나를 포함한 파트 여섯 개가 연결선으로 이어져 있고 오른쪽에는 프로젝트 요약과 파트 목록이 나와요. 로컬 지도 서버를 headless Chromium 라이트 테마로 캡처했어요.*

## 직접 써 봤어요

macOS 26.6.2가 도는 Apple M5 Pro 맥과 Node 22.23.3에서 해 봤어요. 플러그인을 `~/.claude`에 설치하는 대신 클론의 `skills/floorplan` 폴더를 `work/floorplan/.claude/skills/floorplan`에 복사했는데, Claude Code를 이 폴더에서 열면 프로젝트 스킬로 잡히는 자리거든요. 절차는 제가 직접 코딩 에이전트가 되어 SKILL.md에 적힌 그대로 따랐어요. 스크립트를 돌릴 때는 `env -i`로 환경을 비우고 작업 폴더 안에 가짜 HOME을 둔 채 `FLOORPLAN_NO_PROMPTS=1`을 걸었어요.

분석 대상은 Understand-Anything 글과 같은 샘플이에요. `index.html`, `js/app.js`, `js/util.js`, `css/style.css`, `data/orders.json`, `package.json`에 JSP 뷰 `WEB-INF/views/order.jsp`를 더한 7개 파일, 479줄이에요. 같은 원본에서 복사한 뒤에는 `diff -r`로 Understand-Anything 쪽 샘플과 내용이 같은지 확인했어요. 그다음 git 저장소로 바꿔 커밋 하나(e0d0903)를 남겼고요.

### 설치할 때 받을 패키지가 없어요

설치 전에 스크립트부터 훑어봤어요. `package.json`의 scripts에는 `test` 하나뿐이고 의존성은 없어요. 훅이나 MCP 서버도 없고요. README는 "설치해도 안전한가"를 따로 다루면서 이걸 매번 검사하는 테스트가 있다고 하더라고요. 그래서 클론에서 그 테스트와 릴리스 체크섬 확인을 돌려 봤어요.

```
node --test tests/supply-chain.test.mjs
node tools/checksums.mjs --check .
```

*실행 결과*

```
ok 8 - vendored files are unchanged: the layout engine matches elkjs 0.9.3 on npm byte for byte
ok 9 - checksums tell an exact copy of a release from a changed one
1..9
# tests 9
# pass 9
# fail 0
✓ . matches Floorplan 0.11.0: all 61 files are identical.
```

Understand-Anything은 pnpm으로 패키지 512개를 받느라 클론이 621MB가 됐는데, Floorplan은 클론 16MB에 복사한 스킬 폴더 2.9MB가 전부예요.

### 스캔은 0.1초, 찾은 연결은 0개

```
node $SKILL/scripts/scan.mjs legacy-order-admin
```

*실행 결과*

```
Floorplan scan of legacy-order-admin  (0.1s) -> floorplan/.cache/scan.json

REPOS (1)
  .                                             7 files  main@e0d0903a

FILES  code 4 · other 1 · data 1 · config 1
NOT MAPPED  1 config · 1 data · 1 other (the map shows code files; to add a kind, list it in "include" in architecture.json, e.g. "include": ["code", "config"])
CODE   javascript 2 files/183 loc · html 1 files/81 loc · css 1 files/54 loc
…
ENTRYPOINT / DEPLOY CANDIDATES (1)
  js/app.js

IMPORT EDGES  0 file->file resolved, 0 unresolved. Heaviest directory->directory:

HTTP  0 route definitions, 0 call->route matches (cross-file links not visible to imports)
```

결과는 Understand-Anything 때와 같았어요. `index.html`이 `<script src>`로 `util.js`와 `app.js`를 차례로 불러오고 `app.js`는 전역 `Util`을 쓰는 구조라서 스캐너가 따라갈 import가 없거든요. 요청 매칭도 0개였어요. `Util.ajax('data/orders.json', …)`에 주소가 문자열로 들어 있긴 한데, 받는 쪽 서버 라우트가 없으니 짝지을 상대가 없죠.

다른 점도 있었어요. `.jsp`는 언어 목록에 없어서 "other"로 분류되는데, 기본값으로는 지도에서 빠져요(NOT MAPPED). 주문 데이터 파일도 data라서 빠지고요. `scan.json`을 열어 보니 모든 파일의 정의가 0개였어요. Floorplan은 export된 정의만 세기 때문에 `app.js`의 이름 붙은 함수 4개도 잡지 않거든요. Understand-Anything은 tree-sitter로 추출해서 그 4개를 잡았어요.

### architecture.json 쓰고 빌드하기

SKILL.md가 시키는 대로 합쳐 16.5KB인 `schema.md`와 `choosing-boundaries.md`를 읽고 소스 7개를 모두 읽은 다음 `architecture.json`을 썼어요. 레이블과 설명은 한국어로 쓰고 대상은 기본값 everyone으로 뒀어요. 파트는 여섯 개로 나눴어요. 주문 관리 화면(`index.html`, JSP, `style.css`), 화면 동작(`app.js`), 공통 도우미(`util.js`), 주문 목록 파일, 프로젝트 정보(`package.json`), 외부 화면 라이브러리예요. JSP와 데이터 파일도 지도에 올리려고 `include`에 `config`, `data`, `other`를 넣었고요. 스캔이 못 본 연결은 `edges`에 11개 적었는데, `<script src>` 6개와 `app.js`가 `Util`을 쓰는 것, `app.js`가 주문 파일을 읽는 것, 외부 라이브러리 3개예요. 여기에 흐름 2개, 투어 6단계, 파일 메모 2개를 더했어요.

```
node $SKILL/scripts/build.mjs legacy-order-admin
```

*실행 결과*

```
! 3 warning(s):
  - node "cdn" packages match nothing imported. Known: …
  - node "cdn" hosts match no host called from code
  - plain language: node "cdn" uses developer words: "CDN" in its summary (a fast delivery network for images and files). This map is for everyone, so reword them ("Jargon → plain" in references/writing-descriptions.md).

ASSIGNMENT  7 files (code+config+data+other), 0 unassigned (0.0%)
```

외부 라이브러리 파트에 `packages`와 `hosts`를 적어서 jQuery·moment를 자동으로 이어 보려 했는데, HTML의 `<script src>` 주소는 스캔 대상이 아니라서 아무것도 맞지 않았어요. 세 번째 경고는 쉬운 말 검사예요. 한국어 문장 안에 든 "CDN"까지 집어내더라고요. 두 필드를 지우고 요약을 "인터넷 주소에서 그때그때 불러와 써요"로 바꾸니 그제야 경고 없이 빌드됐어요.

### 파일마다 이름과 설명 쓰기

`describe.mjs`는 파트마다 워크시트와 채워 넣을 JSON 뼈대를 내줘요. 이번엔 다섯 개, 합쳐서 7,542바이트였어요. 워크시트에는 파일의 첫 주석과 그 파일이 무엇을 쓰는지, 누가 그 파일을 쓰는지가 들어 있어요. 짧은 파일이면 코드 전체를 인용한다는데, 이번 파일들은 그 기준보다 길어서 인용된 코드가 없었어요.

*실행 결과*

```
## index.html  (81 loc, html)
uses: 공통 도우미, 화면 동작, 주문 관리 화면
imported by: nothing (no file imports it, sends it web requests or names it)

## WEB-INF/views/order.jsp  (0 loc, other)
uses: 공통 도우미, 화면 동작, 주문 관리 화면
imported by: nothing (no file imports it, sends it web requests or names it)
```

워크시트의 "uses" 줄은 스캔 결과가 아니라 제가 적은 edges에서 나왔어요. 뼈대에 든 기본 이름도 `"Js app"`, index.html의 `"."`, `"Order"`처럼 파일 이름을 그대로 옮긴 것이라 전부 고쳐 썼어요.

여기서 "지금 하는 일을 쓰라"는 규칙이 통했어요. 규칙에 맞춰 코드를 다시 보며 설명을 쓰다 보니 이름만 보고는 지나쳤을 것들이 설명에 들어가더라고요. 배송지 입력 칸과 "기본 배송지로 저장" 체크박스에는 저장하는 코드가 없어요. 엑셀 업로드 막대는 40%로 고정된 그림이고요. `util.js`의 `Util.x = function` 헬퍼 10개 가운데 시간 제한 읽기와 오류 감싸기는 아무 데서도 쓰지 않아요. `package.json`에는 라이브러리가 6개 적혀 있지만 화면이 실제로 불러오는 건 3개뿐인데, 그마저 CDN 주소에서 직접 불러오죠. 검색이 보내는 `orders:filtered` 신호는 듣는 곳이 없었어요. 도구가 찾아낸 게 아니라 규칙이 에이전트에게 그걸 쓰게 한 거예요. 다시 로그인 창은 직접 확인까지 해 봤어요.

```
uv run --with playwright==1.63.0 python -I scripts/check_login_form.py legacy-order-admin/index.html
# 외부 요청은 막고, 대화 상자를 열어 가짜 값을 넣고 로그인 버튼을 누름
```

*실행 결과*

```
before: index.html
after:  index.html?userid=demo&password=dummy-pass
```

처리 코드가 없으니 브라우저는 기본 동작대로 아이디와 비밀번호를 주소 뒤에 붙여 같은 페이지를 다시 열어요. 그래서 지도에는 "다시 로그인 창은 열고 닫기만 하고 로그인은 처리하지 않아요"라고 적었어요. 다시 빌드하니 `DESCRIPTIONS files 7/7`이 떴어요.

### 최근 작업 표시와 지도 띄우기

`recent.mjs`는 샘플을 들여온 커밋 하나를 보여 줬어요. 이번 세션에서 고친 코드가 없으니 SKILL.md 지시대로 `{ "tasks": [] }`를 써 넣었어요. 그다음엔 배정받은 포트로 지도를 띄웠죠. `open.mjs`는 원래 macOS의 `open`으로 브라우저를 여는데 이건 `--no-open`으로 막았어요. 지도 서버는 시작할 때 PATH와 `~/.local/bin`에서 `claude`를, `/Applications/Codex.app`에서 `codex`를 찾아 `--version`을 실행하기도 해요. 그래서 없는 경로를 넘겨 아무 CLI도 찾지 못하게 했어요.

```
node $SKILL/scripts/open.mjs legacy-order-admin --no-open --port 5700 --engine claude --claude /nonexistent/claude
```

*실행 결과*

```
FLOORPLAN  http://127.0.0.1:5700  (not opened in a browser (--no-open): open the URL yourself)
ASK  needs the Claude Code CLI, which was not found; the map itself works (https://docs.claude.com/en/docs/claude-code)
SERVER  runs in the background, updates open tabs when the map is rebuilt, and stops 2 hours after the last tab closes. Stop it now: node legacy-order-admin/floorplan/serve.mjs --stop
```

스캔을 시작하고 여기까지 약 2분 34초가 걸렸어요. 서버가 문서에 적힌 대로 막혀 있는지도 확인해 봤어요.

*실행 결과*

```
$ curl 127.0.0.1:5700/                         → 200
$ curl 127.0.0.1:5700/api/status               → 403 (토큰 없음)
$ curl -H "Host: evil.example:5700" 127.0.0.1:5700/
unknown host
$ curl "127.0.0.1:5700/%2e%2e/js/app.js"
not found [404]
$ curl 127.0.0.1:5700/ | grep Content-Security-Policy
… content="default-src 'none'; script-src 'sha256-…' 'sha256-…' …
```

질문이나 흐름 저장 같은 `/api/` 요청에는 토큰이 필요해요. 다른 호스트 이름으로 들어온 요청은 거절하고 `floorplan/` 폴더 밖 파일은 내주지 않아요. 페이지에는 스크립트 해시로 묶은 CSP도 붙어 있고요. 다만 `/graph.json`은 토큰 없이도 받아지더라고요. 안에 프로젝트의 절대 경로 `meta.root`가 들어 있긴 한데, 127.0.0.1에서만 열리니 큰 문제는 아니에요.

### 지도 둘러보기

지도를 처음 열면 "Start here" 투어가 저절로 떠요. 제가 쓴 투어 6단계에 첫 번째 흐름이 자동으로 붙어서 7단계가 됐어요. 아래쪽 Ask 막대는 CLI가 없으니 "Unavailable"로 나오고요.

*[그림] 처음 열면 뜨는 투어 1단계예요. 투어가 가리키는 파트만 진하게 보여요.*

파트를 더블클릭하면 안으로 들어가요. 주문 관리 화면 안에서 JSP 사본을 고르면 오른쪽에 제가 `annotations`로 단 메모와 이 파일이 쓰는 파트가 보여요. 다만 JSP는 "other"로 분류돼서 줄 수가 0으로 찍혀요.

*[그림] 파트 안으로 들어가 JSP 사본을 고른 모습이에요. 노란 칸이 파일에 단 메모예요.*

Flows에서 흐름을 고르면 단계마다 해당 카드 사이로 신호가 움직여요. 처음에는 "도우미 → 주문 파일" 단계 사이 연결을 빠뜨렸는데 빌드는 아무 경고도 하지 않았어요. `choosing-boundaries.md`에도 연속한 단계가 실제로 이어져 있는지 확인하라고만 적혀 있고요. 캡처하다가 알아채서 연결을 하나 더하고 다시 빌드했어요. 열려 있던 탭은 저절로 새로고침되더라고요.

*[그림] "주문 목록이 표에 뜨기까지" 흐름의 3단계예요. 해당 파트 둘만 남기고 나머지는 흐리게 바뀌어요.*

헤더에 Screens 버튼은 아예 없었어요. 화면 감지가 Next.js, React Router, Vue 같은 프레임워크의 라우트 규칙을 읽는 방식이라 정적 HTML이나 JSP는 화면으로 잡히지 않거든요.

### Health는 이 화면에서 볼 게 없었어요

Health는 AI로 만든 앱에서 흔히 나오는 실수를 찾아 주는 자동 점검이에요. 코드에 박힌 키, 브라우저로 새는 키, Supabase 테이블 권한, Firebase 규칙, Stripe 웹훅 서명, 로그인 없이 데이터를 바꾸는 엔드포인트, 아무도 안 쓰는 파일, 1,000줄 넘는 파일까지 봐요. 이 샘플에서는 "No problems found"가 떴어요. 그런데 아래 "What was checked"를 보면 엔드포인트를 하나도 못 찾아서 로그인 점검은 하지 못했다고 적혀 있어요. 깨끗해서가 아니라 볼 게 없어서 나온 결과죠. 앞에서 본, 비밀번호가 주소창에 붙는 로그인 폼도 Health가 보는 범위 밖이고요.

*[그림] 이 샘플의 Health 패널이에요. 엔드포인트 로그인 점검은 "not checked"로 따로 표시돼요.*

### 커밋 뒤 갱신은 export가 바뀌어야 검토 표시가 붙어요

지도가 이미 있으면 SKILL.md는 처음부터 다시 하지 말고 `refresh.mjs`를 돌리라고 해요. 이 스크립트는 파일마다 내용 해시와 "서명"을 비교하는데, 서명은 export와 엔드포인트, 문서 주석이에요. 그리고 서명이 바뀐 파일의 설명에만 검토 표시를 붙여요. 시험은 Understand-Anything 글에서 한 것을 그대로 옮기고 두 가지를 더했어요. 커밋마다 처음 지도와 비교했고 매번 샘플과 지도를 원래대로 되돌렸어요.

```
node $SKILL/scripts/refresh.mjs .
```

*실행 결과*

```
## 1) 주석만 바꾼 커밋
  files   +0 new · −0 deleted · 0 moved/renamed (descriptions carried over) · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 2) Util.x = function 으로 헬퍼를 더한 커밋
  files   … · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 3) 대조군: function 선언으로 더한 커밋
  files   … · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 4) 대조군 2: export 문으로 더한 커밋
  files   … · 1 edited, 1 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 1 flagged for review
## 5) JSP 사본에만 버튼을 더한 커밋
  files   … · 0 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
```

| 커밋 | Understand-Anything (그 글의 기록) | Floorplan |
| --- | --- | --- |
| 주석만 바꿈 | SKIP | 1 edited, 검토 표시 0 |
| `Util.formatAmount = function` 추가 | SKIP (놓침) | 1 edited, 검토 표시 0 |
| `function formatAmount` 추가 | PARTIAL\_UPDATE | 1 edited, 검토 표시 0 |
| `export function formatAmount` 추가 | 해 보지 않음 | 1 edited, 검토 표시 1 |
| JSP 사본만 수정 | 해 보지 않음 | 감지 못함 (0 edited) |

Floorplan은 바뀐 파일을 "edited"로 세기는 하니까 Understand-Anything처럼 아예 건너뛰지는 않아요. 하지만 설명에 검토 표시가 붙는 건 export가 바뀔 때뿐이에요. 그래서 전역 객체에 함수를 붙이는 레거시 코드에서는 새 헬퍼가 생겨도 예전 설명이 그대로 남죠. 문서에도 "함수 본문 안의 수정은 세지 않는다"고 적혀 있어요. JSP와 데이터, 설정 파일은 아예 지문이 없어서 고쳐도 모르고요. 그나마 `recent.mjs`는 git 커밋 목록을 보기 때문에 JSP 커밋도 보여 줘요. 에이전트가 이 목록을 보고 챙기면 되긴 해요.

*실행 결과*

```
CHANGED SINCE THE PREVIOUS MAP (…)
  edited   js/util.js  → "공통 도우미 모음" in 공통 도우미

REPO legacy-order-admin
  commits since 2026-12-01:
    dd3eaa4 2026-12-01 add Util.formatAmount
        js/util.js  → "공통 도우미 모음" in 공통 도우미
    b434995 2026-12-01 jsp only: excel button
        WEB-INF/views/order.jsp  → "같은 페이지의 JSP 사본" in 주문 관리 화면
```

작은 흠도 하나 보였어요. 아무것도 바꾸지 않고 refresh를 돌려도 "(the previous map predates content fingerprints, so edits since then could not be detected; future refreshes will)"라는 안내가 뜨더라고요. `refresh.mjs`는 `graph.json`의 첫 파일에 지문이 있는지만 보는데, 이번 지도는 첫 파일이 지문 없는 JSP였거든요.

이 두 커밋으로 "Recent work"도 써 봤어요. `recent-work.json`에 무엇이 왜 바뀌었는지 적고 빌드하면 해당 카드에 초록 "Changed" 표시가 붙어요. 헤더의 Recent work 버튼은 바뀐 카드만 한 보드에 모아 보여 주고요.

*[그림] 시험 커밋 두 개를 Recent work로 표시한 모습이에요. 캡처 뒤 샘플과 지도는 원래대로 되돌렸어요.*

### 내보내기와 지도 조회

지도를 다른 사람에게 보낼 때는 내보내기를 써요. 그러면 Ask 막대와 에디터 링크, 이 맥의 폴더 경로를 뺀 HTML 한 파일이 나와요. 에이전트가 지도를 조회할 때 쓰는 `query.mjs`도 같이 돌려 봤어요.

```
node floorplan/serve.mjs --export
node floorplan/query.mjs path index.html data/orders.json
```

*실행 결과*

```
Exported the map to ~/Desktop/Dev/OSS/work/floorplan/legacy-order-admin/floorplan/acme-map.html
Includes: the map, flows and the tour, notes. One file that opens in any browser, with no Ask bar.

{
 "found": true,
 "hops": [
  { "from": { "id": "f:index.html", "name": "주문 관리 페이지", … },
    "to": { "id": "f:js/util.js", "name": "공통 도우미 모음", … }, "via": "import" },
  …
```

내보낸 파일은 2.1MB였고 그 안에 `/Users/` 경로는 한 번도 나오지 않았어요. CSP가 `connect-src 'none'`이라 이 파일은 어디로도 요청을 보내지 못해요.

### 이 분석에 든 일의 양

Understand-Anything 글과 같은 기준으로 셌어요. 토큰은 직접 잴 수가 없어서 읽고 쓴 바이트로 대신했어요.

| 항목 | 양 |
| --- | --- |
| 읽은 지침: SKILL.md, schema.md, choosing-boundaries.md, writing-descriptions.md | 58,551바이트 |
| 읽은 소스: 7개 파일, 479줄 | 17,418바이트 |
| 읽은 스크립트 출력: 스캔·빌드·describe·recent 출력, 워크시트 5개 | 14,682바이트 |
| 에이전트 몫으로 쓴 결과: architecture.json, descriptions 5개, recent-work.json | 10,229바이트 |
| 걸린 시간(스캔 시작~지도 서버 시작) | 약 2분 34초 |
| 셸·파일 읽기 호출 | 약 19회 (Floorplan 코드 확인 2회 포함) |

읽은 지침은 184,472바이트였던 Understand-Anything의 3분의 1이에요. 에이전트가 쓴 양도 3분의 1이고요. 다만 Understand-Anything은 파일마다 줄 범위 해설 29구간까지 썼으니 결과물의 깊이가 달라요. 시간도 다른 세션에서 잰 값이라 참고만 해 주세요. README에 따르면 첫 지도는 작은 앱이면 몇 분, 큰 앱이면 그보다 더 걸려요. SKILL.md는 파일이 150개를 넘으면 워크시트를 병렬 서브에이전트에 나눠 맡기라고 하고요.

## 같은 샘플로 Understand-Anything과 나란히

|  | Understand-Anything (그 글의 기록) | Floorplan (이번) |
| --- | --- | --- |
| 결과물 | 지식 그래프: 노드 10(파일 5, 함수 3, 설정 2), 엣지 15, 레이어 3, 투어 6, 코드 해설 29구간 | 지도: 파트 6(외부 1), 파일 7, 연결 12, 흐름 2, 투어 6 |
| 스크립트가 찾은 파일 사이 연결 | 0 | 0 |
| 스크립트가 찾은 함수 | app.js 4, util.js 0 | 0 (export만 셈) |
| JSP | 파서 없음, LLM이 노드로 추가 | 기본 제외, `include`로 넣으면 0줄 카드 |
| 설치 | pnpm 512 패키지, 클론 621MB | 의존성 0, 스킬 폴더 2.9MB |
| 읽은 지침 / 에이전트가 쓴 양 | 184,472 / 35,192바이트 | 58,551 / 10,229바이트 |
| 설명 문체 | 개발자용, 한국어 출력 옵션(`--language ko`) | 앱 주인용 쉬운 말. 레이블은 에이전트가 쓴 언어 그대로, UI 문구는 영어 |
| 검색 | 퍼지·"시맨틱" 모드가 같은 결과 | 검색창은 있지만 이번에 시험하지 않음 |
| `Util.x = function` 추가 뒤 갱신 | SKIP | edited로 세지만 검토 표시 없음 |
| 뷰어 보안 | 127.0.0.1, 일회용 토큰, 그래프 안 파일만 | 127.0.0.1, Host 검사, `/api/` 토큰, `floorplan/` 안 파일만, CSP 해시 |

솔직히 말하면 이 샘플에서는 두 도구 모두 뼈대를 에이전트가 채웠어요. 스크립트가 찾은 연결이 둘 다 0개였으니까요. 결과물이 좋고 나쁨은 에이전트가 소스를 얼마나 잘 읽었느냐에 달려 있어요. 차이는 에이전트에게 무엇을 쓰게 하느냐에서 나요.

Understand-Anything은 개발자가 코드를 읽어 들어가는 일에 맞춰져 있어요. 함수 노드와 줄 범위별 코드 해설, 그리고 투어와 해설을 잇는 연결은 Floorplan에는 없는 깊이죠. 이 화면을 처음 맡은 개발자가 `app.js`를 한 줄씩 읽어 나갈 때는 그쪽이 더 도움이 돼요.

Floorplan은 "이 앱이 지금 실제로 무엇을 하나"에 맞춰져 있어요. 같은 화면이 두 벌이라는 건 두 도구 모두 잡아냈어요. 하지만 저장하지 않는 배송지 칸, 처리 코드가 없는 로그인 창, 쓰지 않는 헬퍼와 라이브러리 같은 빈 껍데기는 Floorplan의 설명 규칙을 따를 때 지도에 올라왔어요. 현대화하면서 "옮길 기능 목록"을 뽑을 때는 이쪽이 더 바로 쓸모 있어요. 절차가 가벼워 같은 일에 지침을 3분의 1만 읽는다는 것도 장점이고요.

정작 Floorplan의 진짜 강점은 이 샘플에서 볼 게 없었어요. 화면의 fetch와 서버 라우트를 레포를 넘어 잇는 요청 매칭, 그리고 Health와 Screens 말이에요. 서버도 라우트도 프레임워크도 없는 정적 화면이니까요. 그 부분은 아래 공식 데모로 확인했어요.

## 문서와 데모로 살펴본 것

### 설치

README를 보면 Claude Code에서는 마켓플레이스를 더하고 플러그인을 설치하면 끝이에요. Codex는 앱의 Plugins 메뉴나 `codex plugin` 명령으로 설치하고요. 이번에는 `~/.claude`와 `~/.codex`를 건드리지 않으려고 둘 다 실행하지 않았어요.

```
# 이 글에서는 실행하지 않았어요
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
codex plugin marketplace add haydenschmitty/floorplan
codex plugin add floorplan@floorplan
```

### Ask로 지도에 질문하기

문서에 따르면 지도 서버는 질문이 올 때마다 `claude -p`를 띄워요. 이때 쓸 수 있는 도구는 파일 읽기·검색과 `floorplan/query.mjs`뿐이에요. MCP 서버는 `--strict-mcp-config`로 빈 목록을 줘서 막고요. Codex 쪽은 `codex exec`를 읽기 전용 샌드박스에서 돌리고 Codex 기록에도 남기지 않는대요. 답은 글과 함께 관련 카드만 모은 보드로 나와요. README에는 두 레포에 걸친 선물 구독 흐름을 Claude Code CLI가 31초에 추적했다는 소개도 있어요. 다만 사용자 계정으로 돌아가는 기능이라 이번에는 돌리지 않았어요.

### 공식 데모로 본 Health와 Screens

공식 데모는 레포 네 개로 이뤄진 커피 구독 앱 Brewline의 실제 지도를 브라우저에서 열어 볼 수 있게 올려 둔 페이지예요. headless Chromium의 라이트 테마로 열어 Health와 Screens를 캡처했는데, 데모 페이지는 github.io 밖으로 요청을 보내지 않았어요.

*[그림] 데모 앱의 Health예요. 코드에 적힌 비밀 키와 로그인 없이 데이터를 바꾸는 엔드포인트를 집어내고 항목마다 Show on map과 Fix with Claude 버튼을 달아 줘요. 출처: Floorplan 공식 데모 (headless 라이트 캡처)*

문서에 따르면 항목마다 "Fix with Claude"를 누르면 파일과 줄을 콕 집은 수정 요청 문구가 나온대요. 비밀 값 자체는 저장하지 않고 위치와 가린 힌트만 남긴다고 하고요.

*[그림] Screens에서 선물 페이지 /gift를 고르면 그 화면 뒤의 폼과 요청, 서버 코드, 데이터베이스를 지나 Stripe·SendGrid까지 14개 카드가 순서대로 이어져요. 출처: Floorplan 공식 데모 (headless 라이트 캡처)*

이번 샘플에서 나오지 않은 게 바로 이런 화면이에요. 화면 파일의 `fetch`가 서버 라우트와 이어지고 화면 라우트가 프레임워크 규칙으로 잡혀야 이렇게 그려지거든요.

### 그 밖에

코드가 아직 없으면 PRD나 기획서로 "blueprint"를 그릴 수 있어요. 문서에 따르면 에이전트가 `plan.json`에 필요한 파일·엔드포인트·화면을 적어요. 그러면 지도는 점선 카드로 그려지고 Health 자리에는 열린 질문을 모은 설계 검토가 나온대요. 코드가 생기면 `refresh.mjs --from-code`로 실제 코드 지도로 바꾸고요. 에이전트 세션 없이 CI에서 돌리는 방법은 `workflow.json`과 `docs/unattended.md`에 정리돼 있어요. 이 둘은 해 보지 않았어요.

## 써 보니

### 좋았던 점

- 가벼워요. 설치할 게 없고 스캔은 0.1초, 지침은 58KB였어요. 받은 코드를 공급망 테스트와 체크섬으로 확인할 수 있다는 점도 좋았고요.
- "코드가 지금 하는 일을 쓰라"는 규칙이 레거시 화면에서 특히 쓸모 있었어요. 저장하지 않는 폼이나 아무도 듣지 않는 신호, 쓰지 않는 헬퍼가 지도 설명에 그대로 올라왔거든요.
- 빌드 메시지가 구체적이에요. 맞지 않은 `packages`나 개발 용어가 섞인 요약을 가려내 주고 Health는 무엇을 못 봤는지까지 밝혀요.
- 지도 서버와 내보내기가 꼼꼼하게 막혀 있어요. Host 검사와 토큰, 폴더 밖 파일 거절, 스크립트 해시 CSP, 내보낸 파일의 `connect-src 'none'`과 경로 제거까지 직접 확인했어요.
- Recent work처럼 "방금 무엇이 왜 바뀌었나"를 카드 위에서 바로 보여 주는 방식은 AI가 고친 코드를 검토할 때 곧장 쓸 만해 보였어요.

### 아쉬웠던 점

- 레거시 정적 화면에서는 스캐너가 거의 아무것도 못 봐요. `<script src>`는 연결로 치지 않고 JSP는 기본 제외에 0줄로 잡혀요. 이름 붙은 함수도 export가 아니면 세지 않고요.
- 갱신은 export가 바뀔 때만 설명에 검토 표시를 붙여요. JSP·데이터·설정 파일의 변경은 감지하지 못해요. 지문 없는 파일이 맨 앞에 오면 잘못된 안내까지 뜨고요.
- 흐름에서 연속한 단계가 실제로 이어져 있는지는 빌드가 확인해 주지 않아요.
- 지도의 버튼과 패널 문구는 영어예요. 카드 이름과 설명은 에이전트가 쓴 언어로 나오고요.

> **주의: 주의: 설치 전에 알아 둘 것**
>
> 지도 서버는 시작할 때 PATH와 `~/.local/bin`에서 `claude`를, `/Applications/Codex.app`에서 `codex`를 찾아 `--version`을 실행해요. Ask를 쓰면 그 CLI가 내 계정으로 코드를 읽고요. 읽기 전용이긴 해요. 문서에 따르면 지도를 2분 넘게 열어 두면 Floorplan Cloud 대기자 명단 카드가 한 번 뜨는데, "Use my Claude email" 버튼은 Claude Code에 로그인된 이메일을 채워 넣어요. 누르기 전에는 아무것도 보내지 않고 답은 `~/.floorplan/settings.json`에 남아요. `FLOORPLAN_NO_PROMPTS=1`로 끌 수 있어요(이번에는 꺼 두었고 `~/.floorplan`은 생기지 않았어요). 또 스킬은 `allowed-tools`로 자기 스크립트 8개를 확인 없이 실행하도록 미리 허용해 둬요. 첫 지도 뒤에는 `CLAUDE.local.md`에 메모를 넣을지 묻는데, 동의해야만 넣어요.

## 어디에 써먹을 수 있을까

### 이관 전에 "지금 실제로 하는 일" 목록 만들기

주문 관리 샘플로는 해 봤어요. 설명 규칙을 따르니 저장 안 하는 폼, 고정된 업로드 막대, 처리 안 하는 로그인 창, 쓰지 않는 헬퍼가 지도에 남았죠. 여기서부터는 아이디어예요. 실제 레거시 화면 폴더 하나를 지도로 그린 다음 카드 설명을 "to-be에서 옮길 기능 / 버릴 껍데기" 목록의 초안으로 쓰는 거예요. 다만 연결은 에이전트가 `<script src>`를 읽고 적은 것이라 표본은 직접 확인해야 해요.

### to-be 앱의 화면→API 지도

이것도 아이디어예요. Next.js나 React Router로 옮긴 to-be 앱이라면 Floorplan이 화면과 요청, 서버 라우트를 스스로 이어 줘요. 공식 데모의 Screens처럼 "이 화면 뒤에 무엇이 있나"를 보여 주니까 as-is 화면 목록과 나란히 놓고 빠진 요청이나 로그인 없는 엔드포인트를 찾는 데 쓸 수 있을 것 같아요.

### 기획·QA와 나누는 한 장

내보내기는 해 봤어요. 경로와 Ask 막대가 빠진 2.1MB짜리 HTML 하나라서 코드를 안 읽는 사람에게 보내기 좋아요. 설명도 기본이 쉬운 말이라 따로 고쳐 쓸 게 적고요. 실제로 공유해 보지는 않았어요.

### 에이전트가 코드 대신 지도를 먼저 보게 하기

`query.mjs`의 `find`와 `path`는 돌려 봤어요. 동의하면 Floorplan이 `CLAUDE.local.md`에 "코드를 뒤지기 전에 지도부터 조회하라"는 메모를 넣어 주는데, 이 부분은 해 보지 않았어요. 큰 저장소라면 에이전트의 탐색 비용을 줄이는 데 쓸 만해 보여요.

### Understand-Anything과 함께 쓰기

역시 아이디어예요. 팀 전체가 볼 큰 그림은 Floorplan에, 개발자가 파고들 함수 단위 해설은 Understand-Anything에 맡기는 식이에요. 결과가 `.ua/`와 `floorplan/` 폴더에 따로 쌓이니 한 저장소에 같이 둘 수 있을 거예요(추정). Floorplan 쪽 폴더는 스스로를 git에서 빼고요.

## 마치며

Floorplan은 Understand-Anything보다 훨씬 가벼운 절차로 "이 앱이 지금 무엇을 하는가"를 쉬운 말 지도로 남겨요. 이번처럼 import 없는 레거시 화면에서는 스캐너가 볼 게 없어서 뼈대를 에이전트가 채웠어요. 갱신도 export가 아닌 변경에는 둔했고요. 그래도 설명 규칙 덕에 빈 껍데기가 드러난 건 현대화 작업에 바로 쓸 만한 결과였어요. 서버와 프레임워크가 있는 앱이라면 요청 매칭과 Health, Screens까지 제 몫을 할 거예요.

먼저 to-be 쪽 저장소나 작은 화면 폴더 하나로 시작해 보세요. 결과가 괜찮다면 그다음엔 Recent work와 함께 AI가 고친 코드를 검토하는 데 써 봐도 좋아요.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
# 새 세션에서
Make me a floorplan of this app.
# 작업을 더 한 뒤
Update the floorplan.
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, 캡처용 uv 0.11.32 + Playwright 1.63.0(headless Chromium, color\_scheme=light) |
| 설치·첫 실행까지 | 설치 없음(스킬 폴더 복사). 스캔 0.1초, 스캔 시작~지도 서버 시작 약 2분 34초(한 에이전트가 순서대로) |
| 라이선스 · 스타 | MIT · ★ 7,392, 포크 685 (2026-12-01). 최신 릴리스 floorplan--v0.11.0(2026-11-18), 커밋 94f81b4(2026-11-16) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/floorplan` (16MB) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/floorplan` (15MB): 프로젝트 범위 스킬 `.claude/skills/floorplan`(2.9MB), 샘플 `legacy-order-admin/`과 그 `floorplan/`(4.3MB, 내보낸 `acme-map.html` 포함), `logs/`, `shots/`, `scripts/`, 빈 가짜 HOME `home/` |
| 폴더 밖에 남은 것 | 없음. `~/.cache/uv`와 `~/Library/Caches/ms-playwright`(캡처용, 원래 있던 것)만 썼어요. `~/.claude`, `~/.codex`, `~/.floorplan`에는 아무것도 쓰지 않았어요. |
| 떠 있는 프로세스 | 없음. 지도 서버(포트 5700)는 `serve.mjs --stop`으로 끄고 `lsof -i :5700-5709`가 비었음을 확인 |
| 외부로 나간 요청 | GitHub(클론, 저장소 정보), 공식 데모 페이지(haydenschmitty.github.io). 로그인 폼 확인 때는 외부 요청을 모두 막았어요. |
| 이미지 출처 | 01, 02, 04, 05, 07, 08: 이번 실행의 로컬 지도를 직접 캡처. demo-health, demo-screen-gift: <https://haydenschmitty.github.io/floorplan-demo/> (Floorplan 공식 호스팅 데모, MIT 저장소의 공식 자료)를 직접 캡처. README의 공식 이미지(`docs/images/*.png`)는 다크 테마라 쓰지 않았어요. |

```
# 1. 클론, 확인
git clone --depth 1 https://github.com/haydenschmitty/floorplan.git repos/floorplan
node --test tests/supply-chain.test.mjs; node tools/checksums.mjs --check .

# 2. 프로젝트 범위 스킬과 샘플
cp -R repos/floorplan/skills/floorplan work/floorplan/.claude/skills/floorplan
cp -R work/modern-web-guidance-src/legacy-order-admin work/floorplan/
cp work/modern-web-guidance-src/jsp-sample/WEB-INF/views/order.jsp work/floorplan/legacy-order-admin/WEB-INF/views/
git init && git commit -m "legacy order admin sample"            # e0d0903

# 3. 스킬 절차 (fp.sh = env -i, 가짜 HOME, FLOORPLAN_NO_PROMPTS=1로 node $SKILL/scripts/<이름>.mjs 실행)
fp.sh status legacy-order-admin
fp.sh scan legacy-order-admin
#    에이전트 몫: floorplan/architecture.json
fp.sh build legacy-order-admin                # 경고 3개 → 고쳐서 다시
fp.sh describe legacy-order-admin
#    에이전트 몫: floorplan/descriptions/*.json
fp.sh build legacy-order-admin
fp.sh recent legacy-order-admin               # → recent-work.json { "tasks": [] }
fp.sh open legacy-order-admin --no-open --port 5700 --engine claude --claude /nonexistent/claude

# 4. 캡처 (headless, 라이트)
uv run --with playwright==1.63.0 python -I scripts/capture_map.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_map2.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_flow.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_demo.py https://haydenschmitty.github.io/floorplan-demo/map.html shots

# 5. 갱신 시험 (커밋 → refresh → git reset --hard e0d0903, 지도 백업 복원)
fp.sh refresh .
fp.sh recent .                                # → recent-work.json, build, capture_recent.py

# 6. 내보내기, 조회, 정리
node floorplan/serve.mjs --export
node floorplan/query.mjs find "주문 목록"; node floorplan/query.mjs path index.html data/orders.json
node floorplan/serve.mjs --stop
```
