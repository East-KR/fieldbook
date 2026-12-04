---
name: 2026-12-01-plannotator
description: "원문 글: Plannotator, 계획부터 리뷰하기. 코딩 에이전트가 세운 계획이나 마크다운·HTML 파일, 코드 diff를 브라우저에 띄워 코멘트를 단 뒤 그 피드백을 에이전트에게 돌려보내는 로컬 리뷰 도구예요."
metadata:
  type: "article"
  title: "Plannotator, 계획부터 리뷰하기"
  date: "2026-12-01"
  repo: "backnotprop/plannotator"
  tags: ["AI", "코드 리뷰", "플랜 리뷰", "Claude Code"]
  reading_minutes: 19
  byline: "github.com/backnotprop/plannotator 읽는 데 19분 v0.29.10 (d4ba91b)"
  human_page: "../../site/2026-12-01-plannotator.html"
---

# Plannotator, 계획부터 리뷰하기

코딩 에이전트가 세운 계획이나 마크다운·HTML 파일, 코드 diff를 브라우저에 띄워 코멘트를 단 뒤 그 피드백을 에이전트에게 돌려보내는 로컬 리뷰 도구예요.

## 요약

Claude Code가 플랜 모드를 끝낼 때 훅으로 끼어들어 계획을 브라우저에 띄운 뒤, 사람이 단 주석을 에이전트에게 돌려보내는 로컬 리뷰 도구예요. 훅 입력을 직접 넣어 거절, 버전 비교, 승인까지 돌려 보니 무엇이 에이전트에게 가는지 다 보였어요.

**판정: 조건부로 추천해요** 코드를 맡기기 전에 계획을 사람이 확실히 걸러야 할 때 잘 맞아요. 다만 권한 모드 기본 선택과 기본으로 켜진 바깥 요청은 처음부터 정해 두고 쓰세요.

### 계획 리뷰가 흘러가는 순서

1. **훅이 계획을 받아요**: `ExitPlanMode`의 `PermissionRequest` 훅으로 계획이 들어오면 로컬 서버가 떠요.
2. **브라우저에서 주석**: 문장을 드래그해 코멘트나 삭제 표시를 달고 계획 전체 코멘트도 남겨요.
3. **거절해서 돌려보내기**: `behavior: "deny"`와 줄 번호·인용문이 붙은 마크다운이 에이전트에게 가요.
4. **고친 계획 비교**: 다시 들어온 계획은 `+5/-4` 버전 비교로 반영 여부를 봐요.
5. **승인**: Approve를 누르면 결정 JSON이 나가요. 권한 모드는 Manual Approval로 두세요.

### 왜 봤나요

Claude Code 플랜 모드는 코드를 건드리기 전에 계획부터 보여 줘요. 그런데 긴 계획을 터미널에서 읽다가 고칠 곳이 보이면 "3번 단계의 이 부분은 빼 주세요"처럼 위치를 말로 설명해야 하거든요. 동료와 같이 보기도 어렵고요.

레거시 화면을 새 스택으로 옮길 때는 계획에서 걸러야 할 게 특히 많아요. 권한 체크를 나중으로 미루거나 서버가 준 HTML을 그대로 출력하겠다는 계획은 코드가 나온 뒤보다 계획 단계에서 막는 편이 훨씬 싸죠. 그래서 두 가지를 직접 확인했어요. 코멘트가 에이전트에게 어떤 모양으로 돌아가는지, 그리고 회사 PC에서 켜면 밖으로 무엇이 나가는지요.

- 15,966 개: 글을 쓴 날의 GitHub 스타, 2025년 12월에 생긴 프로젝트
- 5 번: 닷새 동안 나온 릴리스, v0.29.6~v0.29.10
- 241 MB: 압축을 푼 바이너리, 받은 tar.xz는 49MB

### 바이너리 하나에 쓰는 길은 세 갈래

본체는 Bun으로 컴파일한 바이너리 `plannotator` 하나예요. 어느 길로 쓰든 사람이 브라우저에서 결정하면 결과가 stdout으로 나오는데, 에이전트 입장에서는 이 stdout이 곧 다음 입력이에요. 하위 명령은 모두 18개이고 Inbox와 AI 기능은 이번에 다루지 않았어요.

1. **인자 없이 실행 (훅 모드)**: 훅 이벤트 JSON을 stdin으로 받아 로컬 서버를 띄우고 결정 JSON을 stdout으로 내보내요.
2. **`plannotator review`**: git diff를 리뷰 화면에 띄우고 줄 코멘트를 마크다운으로 내보내요.
3. **`plannotator annotate`**: 마크다운·HTML·웹 페이지에 단 주석이 stdout으로 나와요.

### 격리해서 띄우고 계획에 주석 달기

공식 설치 스크립트는 4,119줄짜리 bash로, 설치된 에이전트를 찾아 훅과 스킬을 각 설정에 써 넣어요. 그래서 스크립트는 건너뛰고 릴리스 바이너리만 받아 sha256을 맞춰 본 뒤 가짜 HOME에서 돌렸어요. Claude Code에 실제로 붙이지는 않았고, 훅에 넘어가는 JSON을 직접 만들어 stdin으로 넣었어요.

계획은 레거시 회원 검색 화면을 React로 옮기는 6단계짜리로 직접 썼는데, 일부러 문제를 세 군데 심어 뒀어요. 문장을 드래그하면 작은 도구 막대가 뜨고 거기서 코멘트나 삭제 표시를 고르면 돼요. 쓰던 주석은 데이터 폴더에 저장돼서 브라우저를 새로 열자 복원할지 묻더라고요.

처음 열면 설정 창이 차례로 세 번 떠요. 승인 뒤의 권한 모드를 고르는 창, 계획을 보는 방식을 고르는 창, 그리고 터미널판을 소개하는 영상 창이에요. 여기서는 Manual Approval을 골랐어요.

*[그림] 고칠 곳 네 군데를 표시한 계획 리뷰 화면이에요. 노란 밑줄은 코멘트, 빨간 취소선은 삭제 요청이에요.*

*[그림] 3단계 문장을 드래그해서 코멘트를 쓰는 중이에요. Ask AI는 누르지 않았어요.*

### 거절하면 에이전트에게 가는 것

주석이 하나라도 생기면 Approve 버튼이 Send Feedback으로 바뀌어요. 누르자 기다리던 프로세스가 `behavior: "deny"`가 담긴 결정 JSON을 stdout에 내놓고 끝났어요. 메시지 맨 앞에는 같은 계획을 그대로 다시 내지 말라는 지시가 붙고, 주석은 그 뒤에 번호 매긴 마크다운으로 이어져요.

항목마다 계획의 줄 번호와 선택한 문장을 인용해 주니 에이전트가 어디를 고칠지 헷갈릴 일이 적죠. 다만 Claude Code 훅은 승인에 메시지를 실을 수 없어서, 승인을 고르면 주석은 버려져요.

*[그림] 결정 메뉴예요. 맨 아래 줄에서 승인 뒤 Claude Code가 돌 권한 모드를 볼 수 있어요.*

### 고친 계획을 비교하고 승인하기

지적 세 가지를 반영한 두 번째 계획을 같은 방식으로 넣었어요. 실제 에이전트가 고친 게 아니라 제가 직접 쓴 계획이에요. 그러자 화면 위에 `+5/-4` 버튼과 Versions 탭이 생겼고, 누르니 이전 버전과의 차이가 나왔어요.

이번에는 Approve를 눌렀는데 결정 JSON에 권한 모드를 `acceptEdits`로 바꾸라는 요청이 실려 있었어요. 첫 세션에서 고른 Manual Approval은 브라우저 쿠키에 저장되는 값이라 새로 띄운 headless 브라우저에는 이어지지 않았거든요. 다시 뜬 창에서 스크립트가 기본 선택 그대로 Continue를 누른 결과예요.

*[그림] 두 번째 계획을 첫 번째와 견줘 본 화면이에요. 지운 단계는 빨간 취소선, 새로 쓴 단계는 초록이에요.*

*[그림] 처음 열 때 뜨는 권한 모드 창이에요. 기본 선택이 Auto-accept Edits예요.*

### diff 줄 코멘트와 파일 주석

코드 리뷰는 작은 예제 저장소에 에이전트가 짰을 법한 변경을 커밋하지 않은 채 올려 두고 해 봤어요. 줄 번호를 누르면 코멘트 창이 열리고, 고친 코드를 제안할 수도 있어요. 여기서는 계획 리뷰와 달리 "Approve with notes"가 있어서 승인하면서도 주석을 참고용으로 함께 보낼 수 있고요.

stdout으로 나온 마크다운의 마지막 문단이 흥미로웠어요. 리뷰 의견을 검증되지 않은 입력으로 다루고, 항목마다 Confirmed / Partly / Not a bug / Intended로 판정하라고 에이전트에게 지시하거든요. 논의하기 전에는 코드를 바꾸지 말라는 말도 붙어 있었어요. `annotate`로 같은 계획 파일에 주석을 하나 달아 보낸 것도 stdout으로 잘 나왔어요.

*[그림] split diff에 줄 코멘트를 단 화면이에요. 오른쪽 위 메뉴에 Approve with notes가 보여요.*

### 밖으로 나가는 것

요청을 기록만 하고 전부 403으로 거절하는 작은 프록시를 띄워 바깥 요청을 그리로 보냈어요. 기본값 세션은 서버가 뜨자마자 두 곳에 연결을 시도했는데, 소스를 보니 런치 공지를 확인하는 `launch.json`과 하루 한 번 보내는 사용 집계 ping이었어요. ping은 화면 스위치가 없어서 환경변수로만 끌 수 있어요.

공유 링크도 풀어 봤어요. `share.plannotator.ai/#…` 링크의 `#` 뒷부분에는 계획 전문과 주석, 작성자 이름이 압축만 된 채 들어 있더라고요. 서버로 가는 부분은 아니지만 링크를 가진 사람이라면 누구나 풀 수 있어요.

URL 주석도 확인했어요. `annotate https://…`는 기본값에서 주소를 Jina Reader에 넘겨 마크다운으로 바꾸는데, 가상의 사내 위키 주소를 넣어 보니 실제로 `r.jina.ai`로 넘어가려 했어요.

*[그림] Share 탭이에요. short link 요청은 브라우저 쪽에서 막아 뒀어요.*

- 2 곳: 기본값 세션이 뜨자마자 연결을 시도한 곳 (1회)
- 0 줄: 바깥 요청 변수를 다 건 세션에서 프록시에 찍힌 줄 (1회)

### 써 보니

**된 것**

- 거절 → 고친 계획 비교 → 승인까지 돌았어요
- 주석이 줄 번호·인용문 붙은 마크다운으로 가요
- diff 줄 코멘트와 파일 주석도 stdout으로 나왔어요
- 로컬 모드는 127.0.0.1에만 열렸어요

**안 된 것 · 아쉬운 것**

- Claude Code 계획 리뷰는 승인하며 메모를 못 보내요
- 사용 집계 ping이 안내 없이 기본으로 켜져 있어요
- 바이너리 241MB에 닷새 동안 릴리스 5번이에요
- Claude Code에 실제로 붙여 보지는 않았어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 코드 전에 에이전트 계획을 사람이 걸러야 할 때
- 레거시 이관 계획에서 권한 체크·이스케이프를 막고 싶을 때
- 에이전트가 짠 diff를 셀프 리뷰해 돌려줄 때

**이럴 땐 글쎄요**

- 가벼운 도구를 원할 때
- 동작이 자주 바뀌면 곤란할 때

### 어디에 써먹을 수 있을까

- **코드 변경 전에 에이전트 계획을 팀에서 리뷰할 때** [일부만 해 봤어요]: 문제 되는 문장에 주석을 달아 거절하고 고친 계획을 버전 차이로 확인해 승인해요. 혼자 해 봤고 공유 링크로 동료 주석을 받는 건 해 보지 않았어요.
- **코드를 옮기는 계획에서 기존 동작을 지키게 할 때** [해 봤어요]: 권한 체크, 출력 이스케이프, 옛 파일을 지우는 시점을 계획 단계에서 표시하기에 잘 맞았어요. 자주 하는 지적을 빠른 라벨로 쓰는 건 아이디어예요.
- **에이전트가 만든 diff를 셀프 리뷰할 때** [해 봤어요]: 커밋하기 전에 `/plannotator-review`로 변경을 띄워 코멘트를 달면 에이전트가 먼저 판정부터 내놓아요. 원격 PR 리뷰는 해 보지 않았어요.
- **로컬 dev 서버 화면에 바로 주석을 달 때** [아이디어]: `plannotator annotate http://localhost:5173`처럼 로컬 주소를 주면 프록시로 실제 화면을 띄운다고 README에 적혀 있어요. 이번에는 해 보지 않았어요.

### 설치 전에 알아 둘 것

- [높음] 권한 모드 창의 기본 선택이 Auto-accept Edits예요. 그대로 Continue를 누르면 승인 순간 세션이 `acceptEdits`로 바뀌니 Manual Approval을 고르세요.
- [높음] `annotate https://…`는 기본값에서 사내 이름 주소도 Jina Reader(r.jina.ai)로 넘겨요. `PLANNOTATOR_JINA=0`을 거세요.
- [중간] 사용 집계 ping과 launch.json·업데이트 확인이 기본으로 켜져 있어요. `NO_ANON_PING=1`, `PLANNOTATOR_UPDATE_CHECK=0`으로 꺼요.
- [중간] 공유 링크에는 계획 전문·주석·작성자 이름이 압축만 된 채 들어가요. 사내 계획이면 `PLANNOTATOR_SHARE=disabled`로 꺼 두세요.
- [중간] `SSH_TTY`나 `SSH_CONNECTION`이 있으면 원격 모드로 0.0.0.0에 열려요. `PLANNOTATOR_REMOTE=0`을 넣으세요.

### 바로 시작하려면

설치 스크립트 대신 바이너리만 받아 바깥 요청을 끈 채 파일 주석부터 해 보세요. 마음에 들면 플러그인을 붙이면 돼요.

```
# 바깥 요청을 끄고 파일 주석부터 (브라우저가 열려요)
export NO_ANON_PING=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 PLANNOTATOR_SHARE=disabled
./plannotator annotate plan.md

# Claude Code 안에서 플러그인 등록 후 재시작
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

## 세 줄 요약

- Claude Code가 플랜 모드를 끝내려고 `ExitPlanMode`를 부르는 순간 훅으로 끼어드는 도구예요. 계획을 브라우저에 띄워 줄 단위 코멘트와 삭제 표시를 받은 다음 에이전트에게 돌려보내요. 코드 diff나 일반 파일에도 같은 식으로 주석을 달 수 있고요.
- 릴리스 바이너리를 가짜 HOME에서 띄운 뒤 headless 브라우저로 계획 거절부터 고친 계획의 버전 비교와 승인, diff 줄 코멘트, 파일 주석까지 해 봤어요. 에이전트에게 가는 건 훅 결정 JSON과 마크다운이었고 서버는 127.0.0.1에만 열렸어요. 기본값에서는 하루 한 번 사용 집계(ping)와 런치 공지 확인이 밖으로 나가는데, 둘 다 환경변수로 끌 수 있어요.
- 에이전트에게 코드를 맡기기 전에 계획을 팀 기준으로 한 번 거르고 싶다면 잘 맞아요. 다만 첫 화면의 권한 모드 기본값이 Auto-accept Edits라는 점과 공유 링크가 어떻게 동작하는지는 미리 알아 두고 쓰는 게 좋아요.

Claude Code 플랜 모드를 쓰면 에이전트가 코드를 건드리기 전에 계획부터 보여 줘요. 그런데 그 긴 계획을 터미널에서 읽다가 고칠 곳이 보이면 다시 문장으로 설명해야 하거든요. "3번 단계의 이 부분은 빼 주세요"처럼 위치를 말로 가리키기도 번거롭고 동료와 같이 보기도 어려워요.

레거시 화면을 새 스택으로 옮길 때는 계획 단계에서 걸러야 할 게 많아요. as-is에 있던 권한 체크를 "나중에 API에서" 하겠다거나 서버가 준 HTML을 그대로 출력하겠다는 계획 같은 것들이요. 이런 건 코드가 나온 뒤 리뷰에서 잡기보다 계획에서 막는 편이 훨씬 싸죠.

Plannotator는 이 계획 리뷰를 브라우저로 옮겨 온 도구예요. 2025년 12월에 생긴 프로젝트인데 이 글을 쓰는 날 기준으로 GitHub 스타가 15,966개였어요. 11월 27일부터 12월 1일까지 닷새 사이에 v0.29.6에서 v0.29.10까지 릴리스가 다섯 번 나왔을 만큼 빠르게 바뀌고 있고요. 이번에 직접 확인한 건 두 가지예요. 계획에 단 코멘트가 에이전트에게 정확히 어떤 모양으로 돌아가는지, 그리고 회사 PC에서 켰을 때 밖으로 무엇이 나가는지요.

## 계획 리뷰를 브라우저로 옮기는 훅

본체는 Bun으로 컴파일한 바이너리 `plannotator` 하나예요. 쓰는 길은 세 갈래로 나뉘어요.

- **인자 없이 실행(훅 모드)**: 에이전트의 훅 이벤트 JSON을 stdin으로 받아 로컬 서버를 띄워요. 사람이 결정하면 결정 JSON을 stdout으로 내보내고 끝나요. Claude Code에서는 `ExitPlanMode`의 `PermissionRequest` 훅에 걸리고요.
- **`plannotator review`**: git diff를 리뷰 화면에 띄우고 거기 단 줄 코멘트를 마크다운으로 stdout에 내보내요.
- **`plannotator annotate <파일|폴더|URL>`**: 마크다운·HTML·웹 페이지에 주석을 달면 그 결과도 stdout으로 나와요.

에이전트 입장에서는 이 stdout이 곧 다음 입력이에요. `/plannotator-review` 같은 슬래시 명령도 이 CLI를 Bash로 실행해 결과를 읽는 에이전트 스킬이고요. 하위 명령은 inbox, sessions, archive, guide 등을 합쳐 18개예요. README가 새 기능으로 내세우는 Inbox, 그러니까 여러 에이전트의 질문을 한 창에 모아 답하는 기능과 AI 기능은 이번에 다루지 않았어요.

*[그림] 고칠 곳 네 군데를 표시해 둔 계획 리뷰 화면이에요. 노란 밑줄은 코멘트고 빨간 취소선은 삭제 요청이에요. 오른쪽 패널 맨 아래 있는 건 계획 전체에 단 코멘트고요. 직접 띄운 로컬 서버 127.0.0.1:5600을 headless 브라우저로 캡처했어요.*

## 직접 써 봤어요

macOS가 도는 Apple M5 Pro에서 v0.29.10 릴리스 바이너리로 해 봤어요. 공식 설치 방법은 `curl -fsSL https://plannotator.ai/install.sh | bash`예요. 그런데 이 스크립트는 4,119줄짜리 bash로, 설치된 에이전트를 찾아 훅·스킬·슬래시 명령을 각 에이전트 설정에 써 넣거든요. 그래서 설치 스크립트는 건너뛰고 바이너리만 받아 작업 폴더 안에서 돌렸어요. Claude Code에 실제로 붙이지도 않았어요. 그 대신 Claude Code가 훅에 넘기는 JSON을 직접 만들어 stdin으로 넣었고 브라우저 조작은 Playwright에 맡겼어요.

### 릴리스 바이너리를 격리해서 띄우기

GitHub 릴리스에서 49MB짜리 darwin-arm64 tar.xz를 받아 풀고 나서 함께 올라온 sha256 파일과 맞춰 봤어요. 받는 데 2.6초가, 첫 `--version`에는 1.7초가 걸렸어요. 압축을 푼 바이너리는 241MB예요.

```
B=https://github.com/backnotprop/plannotator/releases/download/v0.29.10
curl -fsSL -o plannotator-darwin-arm64.tar.xz $B/plannotator-darwin-arm64.tar.xz
curl -fsSL -o plannotator-darwin-arm64.sha256 $B/plannotator-darwin-arm64.sha256
tar -xJf plannotator-darwin-arm64.tar.xz
shasum -a 256 -c plannotator-darwin-arm64.sha256
pn-sandbox.sh --version
```

*실행 결과*

```
plannotator-darwin-arm64: OK
241235426 plannotator-darwin-arm64
48688232 plannotator-darwin-arm64.tar.xz
plannotator 0.29.10
```

실행은 모두 아래 래퍼로 했어요. 환경변수를 비우고 HOME과 데이터 폴더를 작업 폴더 안으로 돌려놓는 스크립트예요. 기본 데이터 폴더는 `~/.plannotator`예요. 또 기본값에서는 세션마다 브라우저를 열기 때문에 `PLANNOTATOR_BROWSER=none`을 줬어요. PATH에서 `claude`, `codex`, `opencode`가 든 폴더를 뺀 건 AI 기능이 이 CLI들을 찾아 띄울 수 있어서예요. 소스를 보니 AI 기능은 버튼을 눌러야 도는데 이번에는 누르지 않았어요. 바깥 요청을 막는 게 목적이었으니 사설 루트 인증서 변수 `NODE_EXTRA_CA_CERTS`도 넘기지 않았고요.

```
#!/bin/sh
# Run plannotator with an empty environment: fake HOME and data dir inside work/plannotator,
# no agent CLIs on PATH, no browser launch, loopback only, port 5600, telemetry/update check/Jina off.
W="$HOME/Desktop/Dev/OSS/work/plannotator"
exec env -i PATH="$W/bin:/usr/bin:/bin:/usr/sbin:/sbin" \
  HOME="$W/home" PLANNOTATOR_DATA_DIR="$W/data" \
  PLANNOTATOR_BROWSER=none PLANNOTATOR_REMOTE=0 PLANNOTATOR_PORT="${PN_PORT:-5600}" \
  NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 \
  ${PN_EXTRA_ENV} \
  TERM=xterm-256color LANG=en_US.UTF-8 TMPDIR="$W/tmp" "$W/bin/plannotator-darwin-arm64" "$@"
```

`PLANNOTATOR_REMOTE=0`은 꼭 넣는 게 좋아요. 이 값이 없으면 `SSH_TTY`나 `SSH_CONNECTION`이 있을 때 원격 모드로 판단하거든요. 원격 모드에서는 로그인 없이 모든 인터페이스(0.0.0.0)에 열려요. 로컬 모드일 때 127.0.0.1에만 열리는 건 확인했어요.

*실행 결과*

```
$ lsof -nP -iTCP:5600 -sTCP:LISTEN
COMMAND     PID   USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
plannotat 53717 <user>    5u  IPv4 0x3518f1b0acb1507c      0t0  TCP 127.0.0.1:5600 (LISTEN)
$ lsof -nP -iTCP:19432 -sTCP:LISTEN   # remote mode default port
(none)
```

### 계획을 훅으로 넣어 보기

계획은 레거시 회원 검색 화면 `userList.jsp`를 React로 옮기는 6단계짜리로 직접 썼어요. 여기에 일부러 문제를 세 군데 심어 뒀어요. 3단계는 서버가 준 HTML을 `dangerouslySetInnerHTML`로 그대로 출력하고 4단계는 관리자 권한 체크를 화면에서 빼요. 6단계는 레거시 JSP와 Action을 같은 작업에서 지우고요. 이 계획을 Claude Code가 보내는 것과 같은 모양의 `PermissionRequest` 이벤트로 감쌌어요.

```
{
  "session_id": "demo-session-0001",
  "cwd": ".../work/plannotator/sample-app",
  "permission_mode": "plan",
  "hook_event_name": "PermissionRequest",
  "tool_name": "ExitPlanMode",
  "tool_input": {
    "plan": "# 회원 검색 화면 현대화 계획 (userList.jsp → React)\n\n## 목표\n…"
  }
}
```

```
cd sample-app
pn-sandbox.sh < ../samples/hook-event.json > ../logs/10-plan-hook-stdout.json
```

*실행 결과*

```
  Plannotator session ready: http://localhost:5600
  Not opening a browser (PLANNOTATOR_BROWSER=none).
```

이 프로세스는 사람이 결정할 때까지 그대로 기다려요. 그래서 Claude Code 훅 설정의 timeout도 345600초, 곧 4일로 잡혀 있어요.

### 계획에 주석 달기

처음 열면 설정 창이 차례로 세 번 떠요. 승인한 뒤 Claude Code가 쓸 권한 모드를 고르는 창, 계획을 Grid로 볼지 Clean으로 볼지 고르는 창, 그리고 터미널판인 Plannotator TUI와 Herdr Annotate를 소개하는 영상 창이에요. 첫 창 얘기는 뒤에서 다시 할게요. 여기서는 Manual Approval을 골랐어요.

본문에서 글자를 드래그하면 작은 도구 막대가 떠요. 복사, 삭제, 코멘트, 빠른 라벨, 👍(Looks good) 버튼이 있는데 코멘트를 누르면 입력창이 열려요. 3단계와 4단계에는 코멘트를 달고 6단계에는 삭제 표시를 했어요. 계획 전체에 대한 요청은 "Global comment"로 하나 남겼고요. 맨 위 그림이 바로 그 상태예요.

*[그림] 3단계 문장을 드래그해서 코멘트를 쓰고 있어요. 입력창 옆 Ask AI는 누르지 않았어요.*

주석은 쓰는 동안 데이터 폴더의 `drafts/`에 저장돼요. 브라우저를 새로 열자 이전 주석을 복원할지 묻는 창(Restore / Dismiss)이 뜨더라고요. 작성자 이름은 `waving-lackey-tater`처럼 무작위로 붙는데, 브라우저를 새로 열 때마다 바뀌었어요.

### 에이전트에게 돌아가는 피드백 보기

주석이 하나라도 생기면 오른쪽 위 Approve 버튼이 Send Feedback으로 바뀌어요. 옆 메뉴를 열면 "Send with a note…"와 "Approve, discard 4 annotations…"가 있는데, 두 번째 항목에는 "Claude Code can't take notes on approval"이라는 설명이 붙어 있어요. Claude Code 훅은 승인에 메시지를 실을 수 없거든요. 그래서 승인하면 주석은 버려져요.

*[그림] 결정 메뉴예요. 맨 아래 줄을 보면 승인했을 때 Claude Code가 어떤 권한 모드로 돌지 알 수 있어요.*

Send Feedback을 누르자 브라우저에 "Feedback Sent"가 떴고 기다리던 프로세스는 stdout에 아래 JSON을 내놓고 끝났어요. 읽기 편하도록 `message`만 따로 풀어 뒀어요.

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "deny",
      "message": "<아래 본문>"
    }
  }
}
--- message ---
YOUR PLAN WAS NOT APPROVED.

You MUST revise the plan to address ALL of the feedback below before calling ExitPlanMode again.

Rules:
- Do not resubmit the same plan unchanged.
- Do NOT change the plan title (first # heading) unless the user explicitly asks you to.

# Plan Feedback

I've reviewed this plan and have 4 pieces of feedback:

## 1. General feedback about the plan
> as-is와 to-be 화면을 같은 검색 조건으로 비교한 캡처를 PR에 붙여 주세요.

## 2. (line 11) Feedback on: "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다"
> XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.

## 3. (line 12) Feedback on: "as-is의 관리자 권한 체크(<c:if test="${isAdmin}">)는 화면에서 빼고, 나중에 API에서 처리한다"
> 권한 체크는 빼지 말아 주세요. 화면에서 버튼을 숨기고 API에서도 막는 것까지 이번 범위예요.

## 4. (line 14) Remove this
```
기존 userList.jsp와 UserListAction.java는 이번 작업에서 삭제
```
> I don't want this in the plan.

---
```

`behavior: "deny"`이니 Claude Code는 계획이 거절된 걸로 받아들이고 `message`를 읽어 계획을 고쳐요. 메시지 맨 앞에는 "같은 계획을 그대로 다시 내지 말 것", "제목을 바꾸지 말 것" 같은 지시가 붙어요. 주석은 그 뒤에 번호 매긴 마크다운으로 이어지고요. 항목마다 계획의 줄 번호와 선택한 문장을 인용해 주니 에이전트가 어디를 고칠지 헷갈릴 일이 적죠. 삭제 표시는 "Remove this"와 "I don't want this in the plan."이라는 문장으로 바뀌어 있었어요.

### 고친 계획을 비교하고 승인하기

에이전트가 계획을 고쳐 다시 낸 상황을 흉내 내려고 지적 세 가지를 반영한 두 번째 계획을 제가 직접 써서 같은 방식으로 넣었어요. 실제 에이전트가 고친 계획은 아니에요. 그러자 화면 위에 `+5/-4` 버튼과 Versions 탭이 생겼고 버튼을 누르니 이전 버전과의 차이가 나왔어요. 계획 버전은 `data/history/sample-app/<제목 slug>/001.md`, `002.md` 순서로 쌓여요.

*[그림] 두 번째 계획을 첫 번째와 견줘 본 화면이에요. 지운 단계는 빨간 취소선으로, 새로 쓴 단계는 초록으로 보여요.*

이번에는 Approve를 눌렀어요. stdout으로 나온 결정은 아래와 같은데, 계획 본문은 줄여서 실었어요.

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "allow",
      "updatedInput": {
        "plan": "# 회원 검색 화면 현대화 계획 (userList.jsp → …"
      },
      "updatedPermissions": [
        {
          "type": "setMode",
          "mode": "acceptEdits",
          "destination": "session"
        }
      ]
    }
  }
}
```

`updatedInput.plan`에는 사람이 실제로 본 계획 전문이 다시 실려요. 눈여겨볼 건 `updatedPermissions`인데, 승인과 함께 Claude Code 세션의 권한 모드를 `acceptEdits`로 바꾸라는 요청이에요. 첫 세션에서는 Manual Approval을 골랐지만 이 선택은 브라우저 쿠키에 저장되는 거라 새로 띄운 headless 브라우저에는 이어지지 않았어요. 권한 모드 창이 다시 떴고 스크립트가 기본 선택 그대로 Continue를 누르는 바람에 이렇게 됐어요.

*[그림] 처음 열 때 뜨는 권한 모드 창이에요. 기본 선택이 Auto-accept Edits라 그냥 Continue를 누르면 계획을 승인하는 순간 파일 편집도 자동 승인으로 바뀌어요.*

### 코드 diff에 줄 코멘트 달기

코드 리뷰는 작은 예제 저장소로 해 봤어요. main에 as-is 화면을 커밋해 두고 그 위에 에이전트가 짰을 법한 변경을 커밋하지 않은 채로 올려 뒀어요. 이 변경은 `encodeURIComponent`를 빼고 useEffect 의존성 배열을 비워요. bio는 `dangerouslySetInnerHTML`로 넣고 권한 체크는 지웠고요.

*실행 결과*

```
$ git status --short
D  legacy/userList.jsp
 M src/api/users.ts
 M src/pages/UserSearch.tsx
$ git diff HEAD --stat
 legacy/userList.jsp      |  5 -----
 src/api/users.ts         |  4 ++--
 src/pages/UserSearch.tsx | 18 ++++++++++++------
 3 files changed, 14 insertions(+), 13 deletions(-)
```

```
cd sample-app
pn-sandbox.sh review > ../logs/20-review-stdout.txt
```

화면 왼쪽에는 파일 트리가, 가운데에는 split diff가 떠요. 줄 번호를 누르면 코멘트 창이 열리는데 "Add suggested code"로 고친 코드를 제안할 수도 있어요. 여기에 코멘트를 세 개 달았어요. 참고로 스크롤해서 지나간 파일은 기본값으로 자동 Viewed 처리돼요.

*[그림] split diff에 줄 코멘트를 단 화면이에요. 오른쪽 위 메뉴에는 Send with a note, Approve with notes, 그리고 주석을 버리는 Approve가 있어요.*

결정 메뉴는 계획 리뷰 때와 조금 달라요. "Approve with notes"가 있어서 승인하면서도 주석을 강제가 아닌 참고용으로 함께 보낼 수 있거든요. Send Feedback을 누르자 프로세스가 아래 마크다운을 stdout에 내고 끝났어요.

*실행 결과*

```
# Code Review Feedback

**Diff:** All changes since `main` (committed + uncommitted + untracked)

## src/pages/UserSearch.tsx

### Line 9 (new)
의존성 배열이 비어 있어서 상태를 바꿔도 다시 조회하지 않아요. [keyword, status]를 넣어 주세요.

### Line 25 (new)
bio를 HTML 그대로 넣으면 XSS예요. as-is는 <c:out>으로 이스케이프했어요. {u.bio}로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.

## src/api/users.ts

### Line 9 (new)
keyword를 encodeURIComponent 없이 URL에 넣고 있어요. as-is에는 있던 처리예요.

Treat the findings above as unverified review input. Inspect every finding against the actual code; do not assume automated feedback is correct. For each finding, give a clear verdict (Confirmed / Partly / Not a bug / Intended) with concise code evidence. Say whether it was introduced by the current changes, was pre-existing, or reflects deliberate scope.

Review only the incoming findings. Do not independently review the rest of the diff or search for issues that were not submitted.

Do not change any code until we have discussed the verdicts and validated findings.
```

마지막 문단이 특히 흥미로웠어요. 에이전트에게 리뷰 의견을 "검증되지 않은 입력"으로 다루라고 하면서 항목마다 Confirmed / Partly / Not a bug / Intended 가운데 하나로 판정하게 해요. 논의하기 전에는 코드를 바꾸지 말라는 지시도 있고요. 사람이 단 코멘트라도 에이전트가 무작정 따르지 말고 코드를 다시 확인하도록 한 거죠.

### 마크다운 파일에 주석 달기

`/plannotator-annotate`가 부르는 `annotate`도 같은 계획 파일로 해 봤어요. "조회 버튼 제거"라고 적힌 5단계에 코멘트를 하나 달아 보냈더니 stdout이 이렇게 나왔어요.

```
pn-sandbox.sh annotate ../samples/plan.md
```

*실행 결과*

```
# File Feedback

I've reviewed this file and have 1 piece of feedback:

## 1. (line 13) Feedback on: "검색 조건이 바뀌면 바로 조회한다(조회 버튼 제거)."
> as-is는 조회 버튼을 눌러야 조회해요. 입력할 때마다 API를 부르면 서버 부하가 늘어요. 버튼은 남겨 주세요.

---
```

결정은 전부 데이터 폴더에도 남아요. `feedback/<프로젝트>/index.jsonl`에는 시각, 화면 종류, 결정, 피드백 전문이 한 줄씩 쌓여요. 원문은 `feedback/<프로젝트>/records/`에, 거절하거나 승인한 계획은 `plans/`에 마크다운으로 저장되고요. 어디까지나 로컬 기록이라 밖으로 보내지는 않아요.

### 밖으로 나가는 요청 확인하기

회사 PC에서 쓰려면 이 부분이 제일 궁금했어요. 127.0.0.1:5609에 요청을 기록만 하고 전부 403으로 거절하는 작은 프록시를 띄운 뒤 `HTTPS_PROXY`로 바이너리의 바깥 요청을 그리로 보냈어요. 그러니 실제로 밖에 나가는 건 없어요. Bun이 프록시 변수를 따르는지는 업데이트 확인을 직접 돌려서 먼저 확인했고요.

```
pn-sandbox.sh update --check   # HTTPS_PROXY=http://127.0.0.1:5609
```

*실행 결과*

```
Update checks are off (PLANNOTATOR_UPDATE_CHECK=0). Checking because you asked.
Could not ask GitHub for the latest release: Proxy refused to open a tunnel: 403 Forbidden
To install the newest release anyway, run:
  curl -fsSL https://plannotator.ai/install.sh | bash
```

그다음엔 텔레메트리 관련 변수를 넣지 않은 기본값 래퍼로 계획 리뷰 세션을 띄웠는데, 서버가 뜨자마자 두 곳으로 연결을 시도했어요.

*실행 결과*

```
18:52:32  CONNECT plannotator.ai:443 HTTP/1.1 | Host: plannotator.ai:443
18:52:32  CONNECT ping.plannotator.ai:443 HTTP/1.1 | Host: ping.plannotator.ai:443
```

소스를 열어 보니 하나는 `GET https://plannotator.ai/launch.json`이었어요. Product Hunt 런치 때 안내 창을 한 번 띄우려고 둔 원격 스위치인데, 꺼져 있으면 3시간마다 다시 확인해요. 다른 하나는 `POST https://ping.plannotator.ai/ping`으로, 도구별로 하루에 한 번 보내는 사용 집계예요. 소스 주석에 따르면 본문은 `{"version","age_week","tool","first","favicon"}` 다섯 키뿐이고 ID는 없어요. 같은 주석에 "On by default with no in-app notice"라는 말도 있고요. 설정 파일 키나 화면 스위치는 따로 없어서 `NO_ANON_PING=1`, `DO_NOT_TRACK=1`, CI 변수 중 하나로만 끌 수 있어요. 업데이트 확인은 10분 간격으로 `github.com/.../releases/latest`를 보고 실패하면 `api.github.com`으로 가요. 이건 `PLANNOTATOR_UPDATE_CHECK=0`으로 끄는데, 그러면 launch.json 확인도 같이 꺼져요. 자동 업데이트 자체는 기본으로 꺼져 있어요.

요청이 막혔으니 기록 파일에도 보낸 흔적은 없어요. `ping.json`에는 첫 사용 주만 적혀 있을 뿐 보낸 도구 목록 `sent`가 없어요.

*실행 결과*

```
== data/ping.json
{"firstWeek":"2026-11-30"}

== data/launch-switch.json
{"checkedAt":"2026-12-01T09:52:32.200Z","doc":null}

== data/update.log
[2026-12-01T09:51:42.662Z] update-check: could not read the latest release (page: Proxy refused to open a tunnel: 403 Forbidden; api: Proxy refused to open a tunnel: 403 Forbidden); next try in 10m
```

나머지 세션인 코드 리뷰, 두 번째 계획, 파일 주석은 환경변수를 다 넣은 래퍼로 띄웠는데 이때는 프록시에 한 줄도 찍히지 않았어요. 브라우저 쪽은 Playwright에서 localhost 밖으로 가는 요청을 막고 기록했어요. 그랬더니 처음 뜨는 영상 소개 창이 plannotator.ai에서 영상과 포스터를 받으려 하더라고요. 코드 리뷰 화면에서는 바깥 요청이 없었어요. 기록의 마지막 줄은 아래 공유 링크 단계에서 생긴 거예요.

*실행 결과*

```
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-poster.jpg body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.mp4 body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.webm body=0B
plan-ui POST https://plannotator-paste.plannotator.workers.dev/api/paste body=1766B
```

### 공유 링크에 담기는 것

주석 패널 아래 Share를 누르면 Export 창이 열려요. 기본으로 보이는 링크는 `https://share.plannotator.ai/#…` 형식인데, 창에도 "Shared content is compressed, not encrypted, in the URL fragment"라고 적혀 있어요. 창을 여는 것만으로는 아무 요청도 나가지 않았어요. 링크의 # 뒷부분을 deflate-raw + base64url로 풀어 봤어요.

*실행 결과*

```
https://share.plannotator.ai/#pVVtT9tWFP4rR2aqEikY7fUDKp3QOnWVWg2VTprUVLJJXOYuc1Ds0GVVJYeYKQQzwh…  (1,312자)
```

```
python3 -I tools/decode_share.py logs/12-share-url.txt
```

*실행 결과*

```
{
 "p": "# 회원 검색 화면 현대화 계획 (userList.jsp → React)\n\n## 목표\n\n레거시 `legacy/userList.jsp` 회원 검색 화면을 `src/pages/UserSearch.tsx`로 옮긴다. 검색 조건, 결과 표, 페이지 이동은 as-is와 같게 유지한다.\n\n## 단계\n\n1. `src/api/users.ts`에 `GET /api/users?keyword=&status=&page=` 클라이언트를 만든다.\n2. `UserSearch.tsx`에 검색 폼(이름, 상태)과 결과 표를 만든다.\n3. 결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 `dangerouslySetInnerHTML`로 그대로 출력한다.\n4. as-is의 관리자 권한 체크(`<c:if test=\"${isAdmin}\">`)는 화면에서 빼고, 나중에 API에서 처리한다.\n5. 검색 조건이 바뀌면 바로 조회한다(조회 버튼 제거).\n6. 기존 `userList.jsp`와 `UserListAction.java`는 이번 작업에서 삭제한다.\n\n## 테스트\n\n- `UserSearch.test.tsx`에 렌더링 스냅샷 테스트를 추가한다.\n\n## 영향 범위\n\n- 메뉴 링크 `/user/list.do` → `/users`\n",
 …
 "a": [
  [
   "C",
   "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다",
   "XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.",
   "waving-lackey-tater",
   null
  ],
  …
 ]
}
```

풀어 보니 계획 전문인 `p`와 주석, 작성자 이름이 그대로 들어 있었어요. # 뒷부분은 서버로 가지 않지만 링크를 가진 사람이라면 누구나 풀 수 있어요. 메신저에 붙이면 링크 미리보기 서비스도 이 링크를 받게 되고요. "Create short link"를 누르면 내용을 암호화해 `POST https://plannotator-paste.plannotator.workers.dev/api/paste`로 올린 뒤 키를 링크의 # 뒤에 붙여요. 이번에 올리려던 건 1,766바이트였는데 막혀서 "Short URL service unavailable"이 떴어요. 창에는 올린 암호문이 7일 뒤 만료된다고 적혀 있어요. 같은 창의 Annotations 탭은 에이전트에게 가는 마크다운과 똑같고요.

*실행 결과*

```
# Plan Feedback

I've reviewed this plan and have 4 pieces of feedback:

## 1. General feedback about the plan
> as-is와 to-be 화면을 같은 검색 조건으로 비교한 캡처를 PR에 붙여 주세요.

## 2. (line 11) Feedback on: "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다"
> XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.
…
```

*[그림] Share 탭이에요. short link 요청은 브라우저 쪽에서 막아 뒀어요.*

소스를 보면 SSH 원격 모드에서 공유가 켜져 있을 때는 서버가 이 링크를 터미널에 자동으로 찍어 줘요. 마크다운이면 위의 # 링크를, HTML이면 paste 서비스 업로드를 써요. 이 경로는 실행해 보지 않았어요. 공유는 `PLANNOTATOR_SHARE=disabled`로 끌 수 있어요.

### URL 주석과 Jina Reader

`annotate https://…`는 웹 페이지를 마크다운으로 바꿔서 주석을 달게 해 줘요. 기본값에서는 URL을 Jina Reader(r.jina.ai)에 넘겨 변환하고요. localhost, 사설 IP, `.local` 주소라면 Jina를 건너뛰지만 회사 위키 같은 이름 주소는 이 검사에 걸리지 않아요. 가상의 사내 주소를 넣어 확인해 봤어요.

```
pn-observe.sh annotate "https://wiki.intranet.example.com/display/TEAM/user-search-spec"
```

*실행 결과*

```
Fetching: https://wiki.intranet.example.com/display/TEAM/user-search-spec (via Jina Reader)
[plannotator] Warning: Jina Reader failed (Proxy refused to open a tunnel: 403 Forbidden), falling back to direct fetch...
Failed to fetch URL: Proxy refused to open a tunnel: 403 Forbidden
```

*실행 결과*

```
19:09:27  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
19:09:27  CONNECT r.jina.ai:443 HTTP/1.1 | Host: r.jina.ai:443
19:09:27  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
```

실제로 사내 위키 주소가 r.jina.ai로 넘어가려 했어요. Jina가 그 페이지에 접근하지는 못하겠지만 주소 자체는 밖으로 나가는 거죠. `PLANNOTATOR_JINA=0`이나 `--no-jina`를 주면 Jina를 거치지 않고 그 주소에서 직접 가져와요.

*실행 결과*

```
Fetching: https://wiki.intranet.example.com/display/TEAM/user-search-spec (via fetch+Turndown)
Failed to fetch URL: Proxy refused to open a tunnel: 403 Forbidden
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
```

### Claude Code에 붙이는 방법 (텍스트로만)

여기서부터는 README와 플러그인 파일에 적힌 방법이에요. 실제로 연결하지는 않았고 `~/.claude`도 건드리지 않았어요. 먼저 `plannotator` 바이너리가 PATH에 있어야 해요. 그다음 Claude Code 안에서 플러그인을 설치하고 재시작하면 돼요.

```
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

플러그인의 `apps/hook/hooks/hooks.json`에는 훅이 세 개 들어 있어요. 플랜 모드에 들어갈 때는 `plannotator improve-context`가, 계획을 끝낼 때는 위에서 해 본 훅 모드인 `plannotator`가 돌아요. 나머지 하나는 대화를 압축한 뒤 Inbox 안내 문구를 찍는 훅이에요.

```
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "EnterPlanMode",
        "hooks": [{ "type": "command", "command": "plannotator improve-context", "timeout": 5 }] }
    ],
    "PermissionRequest": [
      { "matcher": "ExitPlanMode",
        "hooks": [{ "type": "command", "command": "plannotator", "timeout": 345600 }] }
    ],
    "SessionStart": [
      { "matcher": "compact",
        "hooks": [{ "type": "command", "command": "… printf \"%s\\n\" \"$PLANNOTATOR_INBOX_REMINDER\" …", "timeout": 5 }] }
    ]
  }
}
```

플러그인 없이 쓰고 싶다면 `~/.claude/settings.json`의 `hooks.PermissionRequest`에 `ExitPlanMode` 매처로 `plannotator` 명령 하나만 넣으면 돼요. 슬래시 명령 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 설치 스크립트가 `~/.claude/skills`에 넣어 주는 스킬이고요. 리뷰 스킬 안에는 에이전트에게 "세션이 피드백 없이 닫히면 승인으로 보지 말고 멈추라"는 지시가 적혀 있어요.

알아 둘 게 하나 더 있어요. Claude Code 2.1.287 이상의 대화형 터미널에서는 플러그인의 hooks 모듈인 "Plannotator mod"가 기본으로 켜지거든요. 이 모드에서는 Claude가 결정을 기다리지 않고 턴을 끝내요. 결정은 나중에 메시지로 도착하고요. README에도 "계획 리뷰가 열려 있는 동안 직접 플랜 모드를 나가면 Claude가 승인 전에 편집을 시작할 수 있다"고 적혀 있어요. 위에서 본 것처럼 "기다리는" 동작을 원한다면 `PLANNOTATOR_CLAUDE_MOD=0`으로 끄면 돼요. 이 부분은 이번에 확인하지 못했어요.

## 써 보니

### 좋았던 점

- 계획의 특정 문장을 골라 코멘트하면 줄 번호와 인용문이 붙은 마크다운으로 에이전트에게 가요. 터미널에서 문장으로 설명할 때보다 분명하죠.
- 에이전트에게 무엇이 가는지 다 보여요. 훅은 Claude Code의 결정 JSON을, review와 annotate는 stdout 마크다운을 내놓으니 그대로 읽어 볼 수 있거든요. 화면의 Export → Annotations 탭에서도 같은 내용을 볼 수 있고요.
- 고친 계획이 오면 이전 버전과의 차이를 보여 주니 내 지적이 반영됐는지 바로 알 수 있어요.
- 코드 리뷰 피드백에는 "검증 전에는 코드를 바꾸지 말라"는 지시가 붙어요. 에이전트가 리뷰 의견을 무조건 받아들이지 않도록 한 설계라 마음에 들었어요.
- 로컬 모드는 127.0.0.1에만 열려요. 바깥 요청은 환경변수로 모두 끌 수 있었는데, 끈 상태에서는 프록시에 한 줄도 찍히지 않았어요.

### 아쉬웠던 점

- 무거워요. 바이너리가 241MB, 얕게 클론한 저장소도 257MB예요. `apps/` 아래에만 에이전트별 플러그인, 마케팅 사이트, 텔레메트리 서버 등 앱이 29개 있어요.
- 기본값에서 바깥으로 나가는 요청이 있어요. 사용 집계 ping은 앱 안에서 아무 안내 없이 켜져 있고 환경변수로만 끌 수 있어요. 런치 스위치와 업데이트 확인, 온보딩 영상 요청도 있고요.
- 처음 열 때 창이 세 번 떠요. 그중 권한 모드 창은 기본 선택이 Auto-accept Edits인데, 고른 값이 브라우저 쿠키에 저장되는 탓에 브라우저를 바꾸면 창이 다시 떠요.
- Claude Code 계획 리뷰에서는 승인하면서 메모를 함께 보낼 수 없어요. 메모를 남기고 싶으면 일단 거절한 뒤 다시 받아야 해요.
- 바뀌는 속도가 빠르고 다루는 범위도 넓어요. 닷새 동안 릴리스가 다섯 번 나왔는데 Inbox, Workspaces, TUI, VS Code 확장까지 갖췄어요. 그러니 이 글에 적은 동작도 금방 바뀔 수 있어요.

> **주의: 주의할 점: 권한 모드 창과 공유 링크**
>
> 처음 뜨는 권한 모드 창에서 그냥 Continue를 누르면 Auto-accept Edits가 저장돼요. 그러면 계획을 승인하는 순간 Claude Code 세션이 `acceptEdits`로 바뀌어 파일 편집을 묻지 않고 진행해요. 이번 승인 결과에도 `"mode": "acceptEdits"`가 실려 있었어요. 사람이 검토하는 흐름을 원한다면 Manual Approval을 고르세요. 결정 메뉴 맨 아래 Change에서도 바꿀 수 있어요. 공유 링크 `share.plannotator.ai/#…`에는 계획 전문과 주석, 작성자 이름이 압축만 된 채 들어가요. 사내 계획이라면 `PLANNOTATOR_SHARE=disabled`로 꺼 두는 게 안전해요. URL 주석은 사내 주소도 Jina로 넘기니 `PLANNOTATOR_JINA=0`도 함께 걸어 두세요.

## 어디에 써먹을 수 있을까

### 팀에서 코드 변경 전에 에이전트 계획 리뷰하기 (일부 해 봤어요)

에이전트가 플랜 모드로 계획을 내면 담당자가 Plannotator 창에서 문제 되는 문장에 주석을 달아 거절해요. 에이전트가 고친 계획을 다시 내면 버전 차이로 반영 여부를 확인하고 승인하고요. 이번에는 혼자서 거절, 재제출, 승인까지 해 봤는데 재제출한 v2는 제가 직접 쓴 계획이었어요. 팀으로 넓히려면 공유 링크로 동료에게 계획을 보내고 동료의 주석을 받아 오는 기능이 있지만 이건 해 보지 않았어요. 사내에서라면 공유 포털을 `PLANNOTATOR_SHARE_URL`로 자체 호스팅하거나, 데이터 폴더에 남는 승인 계획 `plans/*-approved.md`와 피드백 기록을 PR에 붙이는 방식이 무난해 보여요. 다만 이건 아이디어 단계예요. 어느 쪽이든 승인 후 권한 모드는 Manual Approval로 두는 게 좋아요.

### 현대화 계획에서 as-is 동작을 지키게 하기 (해 봤어요)

레거시 화면을 옮길 때 빠뜨리기 쉬운 권한 체크나 출력 이스케이프, 레거시 파일을 지우는 시점 같은 걸 계획 단계에서 표시하기에 잘 맞았어요. 에이전트에게는 "(line 12) Feedback on: …" 형식으로 위치가 분명하게 전달되고요. 자주 하는 지적을 빠른 라벨로 등록해 두면 팀 체크리스트처럼 쓸 수 있을 것 같은데, 이건 아이디어예요.

### 에이전트가 만든 diff 셀프 리뷰 (해 봤어요)

커밋하기 전에 `/plannotator-review`로 변경을 띄워 줄 코멘트를 달고 돌려보내요. 피드백 끝에 붙는 지시 덕분에 에이전트가 바로 고치지 않고 먼저 판정부터 내놓게 돼요. GitHub PR이나 GitLab MR URL을 넘겨 원격 PR을 리뷰할 수도 있다는데, 이건 해 보지 않았어요.

### 로컬 dev 서버 화면에 바로 주석 달기 (아이디어)

README를 보면 `plannotator annotate http://localhost:5173`처럼 로컬 주소를 줄 경우 로컬 프록시로 실제 화면을 띄우고 hot reload도 그대로 유지된다고 적혀 있어요. as-is와 to-be 화면을 비교하다가 차이 나는 곳에 바로 주석을 달아 에이전트에게 넘길 때 쓸 수 있지 않을까 싶어요. 이번에는 해 보지 않았어요.

## 마치며

Plannotator는 에이전트의 계획과 diff를 사람이 문장 단위로 짚어 가며 리뷰한 결과를 에이전트가 읽을 수 있는 모양으로 정확히 돌려주는 도구예요. 직접 넣어 본 훅 입력과 출력은 단순했고 무엇이 에이전트에게 가는지도 다 보였어요. 에이전트에게 큰 작업을 맡기기 전에 계획을 한 번 걸러 내고 싶다면 써 볼 만해요. 다만 기본으로 켜진 사용 집계와 권한 모드 기본 선택, 공유 링크에 담기는 내용은 처음부터 정해 두고 쓰세요.

바로 시작하고 싶다면 설치 스크립트 말고 바이너리만 받아서 바깥 요청을 끈 채 마크다운 파일 주석부터 해 보세요. 마음에 들면 그때 Claude Code 플러그인을 붙이면 돼요.

```
# 바깥 요청을 끄고 파일 주석부터 (브라우저가 열려요)
export NO_ANON_PING=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 PLANNOTATOR_SHARE=disabled
./plannotator annotate plan.md

# Claude Code 안에서 플러그인 등록 후 재시작
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Git 2.54.0 (Apple), plannotator 0.29.10 darwin-arm64 (릴리스 바이너리), Playwright 1.63.0 (uv, headless Chromium) |
| 필요한 것 | `plannotator` 바이너리, git(코드 리뷰), 브라우저. 계정·키는 필요 없음(AI 기능과 Inbox 일부는 별도) |
| 실행 결과 | 성공. 계획 리뷰(거절·버전 비교·승인), 코드 리뷰, 파일 주석, 공유 링크 생성, 바깥 요청 확인까지 실행. Claude Code 실제 연결, AI 기능, Inbox, 원격 모드는 범위 밖으로 실행하지 않음 |
| 설치·첫 실행까지 | tar.xz 49MB 받기 2.6초, 첫 `--version` 1.7초 |
| 라이선스 · 스타 | MIT OR Apache-2.0 · ★ 15,966 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/plannotator` (257MB, `--depth 1`, d4ba91b). 작업 폴더 `~/Desktop/Dev/OSS/work/plannotator` (292MB, 대부분 바이너리와 tar.xz) |
| 폴더 밖에 남은 것 | 캐시뿐이에요. uv 캐시(playwright 1.63.0), `~/Library/Caches/ms-playwright`(이미 있던 Chromium). `~/.plannotator`는 생기지 않았고 가짜 HOME(`work/plannotator/home`)도 비어 있어요. 데이터는 `work/plannotator/data`(96KB)에 쌓였어요. |
| 띄운 서버 | plannotator 127.0.0.1:5600(세션마다), 기록·거절 프록시 127.0.0.1:5609. 모두 종료하고 `lsof`로 5600~5609가 비어 있는 것 확인 |

```
# 0. 준비
git clone --depth 1 https://github.com/backnotprop/plannotator ~/Desktop/Dev/OSS/repos/plannotator
W=~/Desktop/Dev/OSS/work/plannotator
curl -fsSL -o $W/bin/plannotator-darwin-arm64.tar.xz .../releases/download/v0.29.10/plannotator-darwin-arm64.tar.xz
curl -fsSL -o $W/bin/plannotator-darwin-arm64.sha256 .../releases/download/v0.29.10/plannotator-darwin-arm64.sha256
tar -xJf ...; shasum -a 256 -c plannotator-darwin-arm64.sha256      # OK
# pn-sandbox.sh  = env -i, HOME=$W/home, PLANNOTATOR_DATA_DIR=$W/data, BROWSER=none, REMOTE=0, PORT=5600,
#                  NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0
# pn-observe.sh  = 같은 격리, 네트워크 기본값 유지, HTTPS_PROXY=http://127.0.0.1:5609
python3 -I tools/deny_proxy.py 5609 logs/proxy.txt &               # 기록 후 403, 아무것도 내보내지 않음

# 1. CLI
pn-sandbox.sh --version; pn-sandbox.sh --help
pn-sandbox.sh update --check                                       # 프록시로 거절됨

# 2. 계획 리뷰 (기본값 + 프록시)
cd $W/sample-app && pn-observe.sh < ../samples/hook-event.json > ../logs/10-plan-hook-stdout.json &
python -I tools/plan_flow.py http://localhost:5600 shots logs/11-browser-external.txt --decide "Send Feedback"
python3 -I tools/decode_share.py logs/12-share-url.txt

# 3. 고친 계획 (opt-out + 프록시)
pn-sandbox.sh < ../samples/hook-event-v2.json > ../logs/30-plan-v2-stdout.json &
python -I tools/plan_v2.py http://localhost:5600 shots              # 버전 diff 캡처 후 Approve

# 4. 코드 리뷰 (opt-out + 프록시)
pn-sandbox.sh review > ../logs/20-review-stdout.txt &
python -I tools/review_flow.py http://localhost:5600 shots logs/11-browser-external.txt --send

# 5. 파일 주석, URL 주석
pn-sandbox.sh annotate ../samples/plan.md > ../logs/50-annotate-file-stdout.txt &
python -I tools/annotate_flow.py http://localhost:5600 shots
pn-observe.sh annotate https://wiki.intranet.example.com/...       # Jina 시도 확인 (프록시)
pn-sandbox.sh annotate https://wiki.intranet.example.com/...       # PLANNOTATOR_JINA=0

# 6. 정리
kill <proxy pid>; lsof -nP -iTCP:5600..5609 -sTCP:LISTEN          # 모두 비어 있음
```
