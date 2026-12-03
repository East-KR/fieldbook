---
name: 2026-12-01-plannotator
description: "원문 글: Plannotator 써 보기: 에이전트가 코드를 고치기 전에 계획부터 리뷰해요. 코딩 에이전트의 계획, 마크다운·HTML 파일, 코드 diff를 브라우저에 띄워 코멘트하고, 그 피드백을 에이전트에게 돌려보내는 로컬 리뷰 도구예요."
metadata:
  type: "article"
  title: "Plannotator 써 보기: 에이전트가 코드를 고치기 전에 계획부터 리뷰해요"
  date: "2026-12-01"
  repo: "backnotprop/plannotator"
  tags: ["AI", "코드 리뷰", "플랜 리뷰", "Claude Code"]
  reading_minutes: 19
  byline: "2026년 12월 1일 읽는 데 19분 github.com/backnotprop/plannotator v0.29.10 (d4ba91b)"
  human_page: "../../site/2026-12-01-plannotator.html"
---

# Plannotator 써 보기: 에이전트가 코드를 고치기 전에 계획부터 리뷰해요

코딩 에이전트의 계획, 마크다운·HTML 파일, 코드 diff를 브라우저에 띄워 코멘트하고, 그 피드백을 에이전트에게 돌려보내는 로컬 리뷰 도구예요.

## 세 줄 요약

- Claude Code가 플랜 모드를 끝내려고 `ExitPlanMode`를 부를 때 훅으로 끼어들어, 계획을 브라우저에 띄우고 줄 단위 코멘트와 삭제 표시를 받아 에이전트에게 돌려보내는 도구예요. 코드 diff와 일반 파일에도 같은 방식으로 주석을 달 수 있어요.
- 릴리스 바이너리를 가짜 HOME에서 띄우고 headless 브라우저로 계획 거절, 고친 계획의 버전 비교와 승인, diff 줄 코멘트, 파일 주석까지 해 봤어요. 에이전트에게 가는 건 훅 결정 JSON과 마크다운이었고, 서버는 127.0.0.1에만 열렸어요. 기본값으로는 하루 한 번 사용 집계(ping)와 런치 공지 확인이 밖으로 나가고, 환경변수로 끌 수 있어요.
- 에이전트에게 코드를 맡기기 전에 계획을 팀 기준으로 거르고 싶은 사람에게 맞아요. 첫 화면의 권한 모드 기본값(Auto-accept Edits)과 공유 링크가 어떻게 동작하는지는 알고 쓰는 게 좋아요.

Claude Code 플랜 모드를 쓰면 에이전트가 코드를 건드리기 전에 계획을 먼저 보여 줘요. 그런데 이 계획을 터미널에서 길게 읽고, 고칠 곳이 있으면 문장으로 다시 설명해야 해요. "3번 단계의 이 부분은 빼 주세요"처럼 위치를 짚기가 번거롭고, 동료와 같이 보기도 어려워요.

레거시 화면을 새 스택으로 옮기는 일에서는 계획 단계에서 걸러야 할 게 많아요. as-is에 있던 권한 체크를 "나중에 API에서" 하겠다거나, 서버가 준 HTML을 그대로 출력하겠다는 식의 계획이요. 코드가 나온 뒤 리뷰에서 잡는 것보다 계획에서 막는 편이 훨씬 싸요.

Plannotator는 이 계획 리뷰를 브라우저로 옮긴 도구예요. 2025년 12월에 만들어졌고, 이 글을 쓰는 날 기준으로 GitHub 스타가 15,966개예요. 11월 27일부터 12월 1일까지 닷새 동안 v0.29.6부터 v0.29.10까지 릴리스가 다섯 번 나올 만큼 빠르게 바뀌고 있어요. 계획에 단 코멘트가 에이전트에게 정확히 어떤 모양으로 돌아가는지, 그리고 회사 PC에서 켜도 밖으로 무엇이 나가는지를 직접 확인해 봤어요.

## 계획 리뷰를 브라우저로 옮기는 훅

본체는 Bun으로 컴파일한 바이너리 하나(`plannotator`)예요. 쓰는 방법은 크게 세 갈래예요.

- **인자 없이 실행(훅 모드)**: stdin으로 에이전트의 훅 이벤트 JSON을 받아 로컬 서버를 띄우고, 사람이 결정하면 결정 JSON을 stdout으로 내보내고 끝나요. Claude Code에서는 `ExitPlanMode`의 `PermissionRequest` 훅에 걸려요.
- **`plannotator review`**: git diff를 리뷰 화면에 띄우고, 줄 코멘트를 마크다운으로 stdout에 내보내요.
- **`plannotator annotate <파일|폴더|URL>`**: 마크다운·HTML·웹 페이지에 주석을 달고, 역시 stdout으로 내보내요.

에이전트 쪽에서는 이 stdout이 곧 다음 입력이에요. `/plannotator-review` 같은 슬래시 명령은 이 CLI를 Bash로 실행하고 결과를 읽는 에이전트 스킬이에요. 하위 명령은 inbox, sessions, archive, guide 등을 합해 18개예요. README가 새 기능으로 내세우는 Inbox(여러 에이전트의 질문을 한 창에 모아 답하는 기능)와 AI 기능은 이번에 다루지 않았어요.

*[그림] 고칠 곳 네 군데를 표시한 계획 리뷰 화면이에요. 노란 밑줄은 코멘트, 빨간 취소선은 삭제 요청, 오른쪽 패널 맨 아래는 계획 전체에 대한 코멘트예요. 직접 띄운 로컬 서버(127.0.0.1:5600)를 headless 브라우저로 캡처했어요.*

## 직접 써 봤어요

macOS(Apple M5 Pro)에서 v0.29.10 릴리스 바이너리로 했어요. 공식 설치 방법은 `curl -fsSL https://plannotator.ai/install.sh | bash`인데, 이 스크립트는 4,119줄짜리 bash로 설치된 에이전트를 찾아 훅·스킬·슬래시 명령을 각 에이전트 설정에 써 넣어요. 그래서 설치 스크립트는 쓰지 않고 바이너리만 받아 작업 폴더 안에서 돌렸어요. Claude Code에 실제로 붙이지도 않았어요. 대신 Claude Code가 훅에 넘기는 JSON을 직접 만들어 stdin으로 넣었고, 브라우저 조작은 Playwright로 했어요.

### 릴리스 바이너리를 받아 격리해서 띄우기

GitHub 릴리스에서 darwin-arm64 tar.xz(49MB)를 받아 풀고, 함께 올라온 sha256 파일과 맞췄어요. 받는 데 2.6초, 첫 `--version`에 1.7초 걸렸어요. 풀고 나면 바이너리가 241MB예요.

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

실행은 모두 아래 래퍼로 했어요. 환경변수를 비우고 HOME과 데이터 폴더를 작업 폴더 안으로 돌리는 스크립트예요. 기본 데이터 폴더는 `~/.plannotator`이고, 기본으로는 세션마다 브라우저를 열어서 `PLANNOTATOR_BROWSER=none`을 줬어요. PATH에서 `claude`, `codex`, `opencode`가 있는 폴더를 뺀 건 AI 기능이 이 CLI들을 찾아 띄울 수 있어서예요. 소스를 보면 AI 기능은 버튼을 눌러야 돌고, 이번에는 누르지 않았어요. 바깥 요청을 막는 게 목적이라 사설 루트 인증서 변수(`NODE_EXTRA_CA_CERTS`)도 넘기지 않았어요.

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

`PLANNOTATOR_REMOTE=0`은 꼭 넣는 게 좋아요. 이 값이 없으면 `SSH_TTY`나 `SSH_CONNECTION`이 있을 때 원격 모드로 판단하고, 원격 모드는 로그인 없이 모든 인터페이스(0.0.0.0)에 열려요. 로컬 모드에서는 127.0.0.1에만 열리는 걸 확인했어요.

*실행 결과*

```
$ lsof -nP -iTCP:5600 -sTCP:LISTEN
COMMAND     PID   USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
plannotat 53717 <user>    5u  IPv4 0x3518f1b0acb1507c      0t0  TCP 127.0.0.1:5600 (LISTEN)
$ lsof -nP -iTCP:19432 -sTCP:LISTEN   # remote mode default port
(none)
```

### 에이전트의 계획을 훅으로 넣어 보기

계획은 레거시 회원 검색 화면(`userList.jsp`)을 React로 옮기는 6단계짜리로 만들었어요. 일부러 문제를 세 군데 심었어요. 3단계는 서버가 준 HTML을 `dangerouslySetInnerHTML`로 그대로 출력하고, 4단계는 관리자 권한 체크를 화면에서 빼고, 6단계는 레거시 JSP와 Action을 같은 작업에서 지워요. 이 계획을 Claude Code가 보내는 모양의 `PermissionRequest` 이벤트로 감쌌어요.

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

이 프로세스는 사람이 결정할 때까지 그대로 기다려요. Claude Code 훅 설정의 timeout이 345600초(4일)인 이유예요.

### 계획에 주석 달기

처음 열면 설정 창이 차례로 세 번 떠요. 승인한 뒤 Claude Code의 권한 모드를 고르는 창, 계획 보기 방식(Grid / Clean)을 고르는 창, 그리고 터미널판(Plannotator TUI, Herdr Annotate)을 소개하는 영상 창이에요. 첫 창은 뒤에서 다시 얘기할게요. 여기서는 Manual Approval을 골랐어요.

본문에서 글자를 드래그하면 작은 도구 막대가 떠요. 복사, 삭제, 코멘트, 빠른 라벨, 👍(Looks good)이 있고, 코멘트를 누르면 입력창이 열려요. 3단계와 4단계에는 코멘트를, 6단계에는 삭제 표시를 달고, "Global comment"로 계획 전체에 대한 요청을 하나 남겼어요. 맨 위 그림이 그 상태예요.

*[그림] 3단계 문장을 드래그해 코멘트를 쓰는 중이에요. 입력창 옆의 Ask AI는 누르지 않았어요.*

쓰는 동안 주석은 데이터 폴더의 `drafts/`에 저장돼요. 브라우저를 새로 열었더니 이전 주석을 복원할지 묻는 창(Restore / Dismiss)이 떴어요. 작성자 이름은 `waving-lackey-tater`처럼 무작위로 붙고, 브라우저를 새로 열 때마다 달라졌어요.

### 에이전트에게 돌아가는 피드백 보기

주석이 하나라도 생기면 오른쪽 위 Approve 버튼이 Send Feedback으로 바뀌어요. 옆 메뉴에는 "Send with a note…"와 "Approve, discard 4 annotations…"가 있어요. 두 번째 항목 설명이 "Claude Code can't take notes on approval"이에요. Claude Code의 훅은 승인에 메시지를 실을 수 없어서, 승인하면 주석은 버려져요.

*[그림] 결정 메뉴예요. 맨 아래 줄은 승인했을 때 Claude Code가 어떤 권한 모드로 돌지 보여 줘요.*

Send Feedback을 눌렀더니 브라우저에 "Feedback Sent"가 뜨고, 기다리던 프로세스가 stdout에 아래 JSON을 내고 끝났어요. 읽기 쉽게 `message`만 따로 풀었어요.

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

`behavior: "deny"`이니 Claude Code는 계획이 거절된 걸로 받고 `message`를 읽어 계획을 고쳐요. 메시지 앞에는 "같은 계획을 그대로 다시 내지 말 것", "제목을 바꾸지 말 것" 같은 지시가 붙고, 그 뒤에 주석이 번호 매긴 마크다운으로 붙어요. 항목마다 계획의 줄 번호와 선택한 문장이 인용돼서, 에이전트가 어디를 고쳐야 하는지 헷갈릴 일이 적어요. 삭제 표시는 "Remove this"와 "I don't want this in the plan."이라는 문장으로 바뀌었어요.

### 고친 계획을 다시 받아 비교하고 승인하기

에이전트가 고친 계획을 다시 낸 상황을 흉내 내려고, 지적 세 가지를 반영한 두 번째 계획을 제가 직접 써서 같은 방식으로 넣었어요. 실제 에이전트가 고친 계획은 아니에요. 화면 위에 `+5/-4` 버튼과 Versions 탭이 생겼고, 누르니 이전 버전과의 차이가 나왔어요. 계획 버전은 `data/history/sample-app/<제목 slug>/001.md`, `002.md`로 쌓여요.

*[그림] 두 번째 계획을 첫 번째와 비교한 화면이에요. 지운 단계는 빨강 취소선, 새로 쓴 단계는 초록으로 보여요.*

이번에는 Approve를 눌렀어요. stdout으로 나온 결정은 아래와 같아요(계획 본문은 줄였어요).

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

`updatedInput.plan`에는 사람이 실제로 본 계획 전문이 다시 실려요. 눈여겨볼 건 `updatedPermissions`예요. 승인과 함께 Claude Code 세션의 권한 모드를 `acceptEdits`로 바꾸라는 뜻이에요. 첫 세션에서는 Manual Approval을 골랐는데, 이 선택은 브라우저 쿠키에 저장돼서 새로 띄운 headless 브라우저에는 이어지지 않았어요. 권한 모드 창이 다시 떴고, 스크립트가 기본 선택 그대로 Continue를 눌러서 이렇게 됐어요.

*[그림] 처음 열 때 뜨는 권한 모드 창이에요. 기본 선택이 Auto-accept Edits라서 그냥 Continue를 누르면, 계획을 승인하는 순간 파일 편집이 자동 승인으로 바뀌어요.*

### 코드 diff에 줄 코멘트 달기

코드 리뷰는 작은 예제 저장소로 했어요. main에는 as-is 화면을 커밋하고, 그 위에 에이전트가 만든 것 같은 변경을 커밋하지 않은 채로 뒀어요. `encodeURIComponent`를 빼고, useEffect 의존성 배열을 비우고, bio를 `dangerouslySetInnerHTML`로 넣고, 권한 체크를 지운 변경이에요.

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

왼쪽에 파일 트리, 가운데에 split diff가 떠요. 줄 번호를 누르면 코멘트 창이 열리고, "Add suggested code"로 고친 코드를 제안할 수도 있어요. 코멘트를 세 개 달았어요. 스크롤하면 지나간 파일이 자동으로 Viewed 처리되는 게 기본값이에요.

*[그림] split diff에 줄 코멘트를 단 화면이에요. 오른쪽 위 메뉴에는 Send with a note, Approve with notes, Approve(주석 버림)가 있어요.*

결정 메뉴는 계획 리뷰와 조금 달라요. "Approve with notes"가 있어서 승인하면서 주석을 강제 아닌 참고로 함께 보낼 수 있어요. Send Feedback을 누르자 프로세스가 아래 마크다운을 stdout에 내고 끝났어요.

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

마지막 문단이 흥미로워요. 리뷰 의견을 "검증되지 않은 입력"으로 다루고, 항목마다 Confirmed / Partly / Not a bug / Intended로 판정하고, 논의하기 전에는 코드를 바꾸지 말라고 에이전트에게 지시해요. 사람이 단 코멘트라도 에이전트가 무조건 따르지 않고 코드를 다시 확인하게 한 거예요.

### 마크다운 파일에 주석 달기

`/plannotator-annotate`가 쓰는 `annotate`도 같은 계획 파일로 해 봤어요. 5단계("조회 버튼 제거")에 코멘트 하나를 달고 보냈더니 stdout이 이렇게 나왔어요.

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

결정은 모두 데이터 폴더에도 남아요. `feedback/<프로젝트>/index.jsonl`에 한 줄씩(시각, 화면 종류, 결정, 피드백 전문) 쌓이고, 원문은 `feedback/<프로젝트>/records/`, 거절·승인한 계획은 `plans/`에 마크다운으로 저장돼요. 밖으로 보내는 게 아니라 로컬 기록이에요.

### 밖으로 나가는 요청 확인하기

회사 PC에서 쓰려면 이게 제일 궁금했어요. 127.0.0.1:5609에 요청을 기록만 하고 모두 403으로 거절하는 작은 프록시를 띄우고, `HTTPS_PROXY`로 바이너리의 바깥 요청을 그쪽으로 보냈어요. 아무것도 실제로 나가지 않아요. Bun이 프록시 변수를 따르는지는 명시적인 업데이트 확인으로 먼저 봤어요.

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

그다음 텔레메트리 관련 변수를 넣지 않은 기본값 래퍼로 계획 리뷰 세션을 띄웠어요. 서버가 뜨자마자 두 곳으로 연결을 시도했어요.

*실행 결과*

```
18:52:32  CONNECT plannotator.ai:443 HTTP/1.1 | Host: plannotator.ai:443
18:52:32  CONNECT ping.plannotator.ai:443 HTTP/1.1 | Host: ping.plannotator.ai:443
```

소스를 보면 하나는 `GET https://plannotator.ai/launch.json`이에요. Product Hunt 런치 때 안내 창을 한 번 띄우려는 원격 스위치이고, 꺼져 있으면 3시간마다 다시 확인해요. 다른 하나는 `POST https://ping.plannotator.ai/ping`, 하루에 도구별로 한 번 보내는 사용 집계예요. 본문은 `{"version","age_week","tool","first","favicon"}` 다섯 키뿐이고 ID는 없다고 소스 주석에 적혀 있어요. 같은 주석에 "On by default with no in-app notice"라고도 적혀 있어요. 설정 파일 키나 화면 스위치는 없고, `NO_ANON_PING=1`, `DO_NOT_TRACK=1`, CI 변수 중 하나로만 꺼요. 업데이트 확인(`github.com/.../releases/latest`, 실패하면 `api.github.com`)은 10분 간격이고 `PLANNOTATOR_UPDATE_CHECK=0`으로 꺼요. 이 값을 끄면 launch.json 확인도 같이 꺼져요. 자동 업데이트 자체는 기본으로 꺼져 있어요.

요청이 막혔으니 기록 파일에도 보낸 흔적이 없어요. `ping.json`에는 첫 사용 주만 적혀 있고 보낸 도구 목록(`sent`)이 없어요.

*실행 결과*

```
== data/ping.json
{"firstWeek":"2026-11-30"}

== data/launch-switch.json
{"checkedAt":"2026-12-01T09:52:32.200Z","doc":null}

== data/update.log
[2026-12-01T09:51:42.662Z] update-check: could not read the latest release (page: Proxy refused to open a tunnel: 403 Forbidden; api: Proxy refused to open a tunnel: 403 Forbidden); next try in 10m
```

환경변수를 다 넣은 래퍼로 띄운 나머지 세션(코드 리뷰, 두 번째 계획, 파일 주석)에서는 프록시에 한 줄도 찍히지 않았어요. 브라우저 쪽은 Playwright에서 localhost 밖 요청을 막고 기록했는데, 처음 뜨는 영상 소개 창이 plannotator.ai에서 영상과 포스터를 받으려 했어요. 코드 리뷰 화면에서는 바깥 요청이 없었어요. 마지막 줄은 아래 공유 링크 단계에서 생긴 거예요.

*실행 결과*

```
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-poster.jpg body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.mp4 body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.webm body=0B
plan-ui POST https://plannotator-paste.plannotator.workers.dev/api/paste body=1766B
```

### 공유 링크에는 무엇이 들어가나

주석 패널 아래 Share를 누르면 Export 창이 열려요. 기본으로 보이는 링크는 `https://share.plannotator.ai/#…` 형식이고, 창에 "Shared content is compressed, not encrypted, in the URL fragment"라고 적혀 있어요. 창을 여는 것만으로는 아무 요청도 나가지 않았어요. 링크의 # 뒷부분을 풀어 봤어요(deflate-raw + base64url).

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

계획 전문(`p`)과 주석, 작성자 이름이 그대로 들어 있어요. # 뒷부분은 서버로 가지 않지만, 링크를 가진 사람은 누구나 풀 수 있어요. 메신저에 붙이면 링크 미리보기 서비스도 받게 되고요. "Create short link"를 누르면 내용을 암호화해서 `POST https://plannotator-paste.plannotator.workers.dev/api/paste`로 올리고(이번에는 1,766바이트, 막혀서 "Short URL service unavailable"), 키는 링크의 # 뒤에 붙어요. 올린 암호문은 7일 뒤 만료된다고 창에 적혀 있어요. 같은 창의 Annotations 탭은 에이전트에게 가는 마크다운 그대로예요.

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

*[그림] Share 탭이에요. short link 요청은 브라우저에서 막아 두었어요.*

소스를 보면 SSH 원격 모드에서는 공유가 켜져 있으면 서버가 이 링크를 터미널에 자동으로 찍어요. 마크다운은 위의 # 링크, HTML은 paste 서비스 업로드예요. 이 경로는 실행하지 않았어요. 공유는 `PLANNOTATOR_SHARE=disabled`로 꺼요.

### URL 주석과 Jina Reader

`annotate https://…`는 웹 페이지를 마크다운으로 바꿔 주석을 달게 해 줘요. 기본값에서는 Jina Reader(r.jina.ai)에 URL을 맡겨 변환해요. localhost, 사설 IP, `.local` 주소는 Jina를 건너뛰는데, 회사 위키 같은 이름 주소는 이 검사에 걸리지 않아요. 가상의 사내 주소로 확인했어요.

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

사내 위키 주소가 r.jina.ai로 넘어가려 했어요. Jina는 그 페이지에 접근하지 못하겠지만 주소 자체는 밖으로 나가요. `PLANNOTATOR_JINA=0`이나 `--no-jina`를 주면 그 주소로만 직접 가져와요.

*실행 결과*

```
Fetching: https://wiki.intranet.example.com/display/TEAM/user-search-spec (via fetch+Turndown)
Failed to fetch URL: Proxy refused to open a tunnel: 403 Forbidden
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
```

### Claude Code에 붙이는 방법 (텍스트로만)

실제 연결은 하지 않았고 `~/.claude`도 건드리지 않았어요. README와 플러그인 파일에 적힌 방법이에요. 먼저 `plannotator` 바이너리가 PATH에 있어야 하고, Claude Code 안에서 플러그인을 설치한 뒤 재시작해요.

```
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

플러그인의 `apps/hook/hooks/hooks.json`에는 훅이 세 개 있어요. 플랜 모드에 들어갈 때 `plannotator improve-context`를, 계획을 끝낼 때 `plannotator`(위에서 해 본 훅 모드)를, 대화 압축 뒤 Inbox 안내 문구 출력을 걸어요.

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

플러그인 없이 쓰려면 `~/.claude/settings.json`의 `hooks.PermissionRequest`에 `ExitPlanMode` 매처로 `plannotator` 명령 하나만 넣으면 돼요. 슬래시 명령 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 설치 스크립트가 `~/.claude/skills`에 넣는 스킬이에요. 리뷰 스킬은 "세션이 피드백 없이 닫히면 승인으로 보지 말고 멈추라"고 에이전트에게 적어 둬요.

하나 알아 둘 게 있어요. Claude Code 2.1.287 이상의 대화형 터미널에서는 플러그인의 hooks 모듈("Plannotator mod")이 기본으로 켜져요. 이때는 Claude가 결정을 기다리지 않고 턴을 끝내고, 결정은 나중에 메시지로 도착해요. README에 "계획 리뷰가 열려 있는 동안 직접 플랜 모드를 나가면 Claude가 승인 전에 편집을 시작할 수 있다"고 적혀 있어요. 위에서 본 "기다리는" 동작을 원하면 `PLANNOTATOR_CLAUDE_MOD=0`으로 꺼요. 이 부분은 이번에 확인하지 못했어요.

## 써 보니

### 좋았던 점

- 계획의 특정 문장을 짚어 코멘트하면, 줄 번호와 인용문이 붙은 마크다운으로 에이전트에게 가요. 터미널에서 문장으로 설명하는 것보다 분명해요.
- 무엇이 에이전트에게 가는지 투명해요. 훅은 Claude Code의 결정 JSON, review와 annotate는 stdout 마크다운이라 그대로 읽어 볼 수 있어요. 화면의 Export → Annotations 탭도 같은 내용을 보여 줘요.
- 고친 계획이 오면 이전 버전과의 차이를 보여 줘서, 내 지적이 반영됐는지 바로 확인돼요.
- 코드 리뷰 피드백에 "검증 전에는 코드를 바꾸지 말라"는 지시가 붙어요. 리뷰 의견을 무조건 받아들이지 않게 한 설계가 마음에 들었어요.
- 로컬 모드는 127.0.0.1에만 열리고, 바깥 요청은 환경변수로 모두 끌 수 있었어요. 끈 상태에서 프록시에 한 줄도 찍히지 않았어요.

### 아쉬웠던 점

- 무거워요. 바이너리가 241MB이고, 얕은 클론도 257MB예요. `apps/` 아래에만 29개 앱(에이전트별 플러그인, 마케팅 사이트, 텔레메트리 서버 등)이 있어요.
- 기본값으로 바깥 요청이 있어요. 사용 집계 ping은 앱 안 안내 없이 켜져 있고 환경변수로만 꺼요. 런치 스위치와 업데이트 확인, 온보딩 영상 요청도 있어요.
- 처음 열 때 창이 세 번 떠요. 그중 권한 모드 창은 기본 선택이 Auto-accept Edits예요. 이 선택이 브라우저 쿠키에 저장돼서, 브라우저를 바꾸면 다시 떠요.
- Claude Code의 계획 리뷰에서는 승인하면서 메모를 같이 보낼 수 없어요. 메모를 남기려면 거절하고 다시 받아야 해요.
- 변화가 빠르고 범위가 넓어요. 닷새에 릴리스 다섯 번, Inbox, Workspaces, TUI, VS Code 확장까지 있어요. 글에 적은 동작도 금방 바뀔 수 있어요.

> **주의: 주의할 점: 권한 모드 창과 공유 링크**
>
> 처음 뜨는 권한 모드 창에서 그냥 Continue를 누르면 Auto-accept Edits가 저장되고, 계획을 승인하는 순간 Claude Code 세션이 `acceptEdits`로 바뀌어 파일 편집을 묻지 않고 해요. 이번 승인 결과에도 `"mode": "acceptEdits"`가 실렸어요. 사람이 검토하는 흐름을 원하면 Manual Approval을 고르세요. 결정 메뉴 맨 아래 Change로 바꿀 수 있어요. 공유 링크(`share.plannotator.ai/#…`)에는 계획 전문과 주석, 작성자 이름이 압축만 된 채 들어가요. 사내 계획이라면 `PLANNOTATOR_SHARE=disabled`로 꺼 두는 편이 안전해요. URL 주석은 사내 주소도 Jina로 넘기니 `PLANNOTATOR_JINA=0`도 함께 두세요.

## 어디에 써먹을 수 있을까

### 팀에서 코드 변경 전에 에이전트 계획 리뷰하기 (일부 해 봤어요)

에이전트가 플랜 모드로 계획을 내면 담당자가 Plannotator 창에서 문제 문장에 주석을 달고 거절해요. 에이전트가 고친 계획을 내면 버전 차이로 반영 여부를 보고 승인해요. 이번에는 혼자서 거절, 재제출(직접 쓴 v2), 승인까지 해 봤어요. 팀으로 넓히려면 공유 링크로 동료에게 계획을 보내고 동료의 주석을 가져오는 기능이 있는데, 이건 해 보지 않았어요. 사내라면 공유 포털을 자체 호스팅(`PLANNOTATOR_SHARE_URL`)하거나, 데이터 폴더에 남는 승인 계획(`plans/*-approved.md`)과 피드백 기록을 PR에 붙이는 방식이 무난해 보여요. 이건 아이디어예요. 어느 쪽이든 승인 후 권한 모드는 Manual Approval로 두는 게 좋아요.

### 현대화 계획에서 as-is 동작을 지키게 하기 (해 봤어요)

레거시 화면을 옮길 때 빠지기 쉬운 것, 그러니까 권한 체크, 출력 이스케이프, 레거시 파일을 지우는 시점을 계획 단계에서 표시하는 데 잘 맞았어요. 에이전트에게는 "(line 12) Feedback on: …" 형식으로 위치가 분명하게 가요. 자주 쓰는 지적은 빠른 라벨로 만들어 두면 팀 체크리스트처럼 쓸 수 있을 것 같아요(아이디어).

### 에이전트가 만든 diff 셀프 리뷰 (해 봤어요)

커밋 전에 `/plannotator-review`로 변경을 띄우고 줄 코멘트를 달아 돌려보내요. 피드백 끝의 지시 덕분에 에이전트가 바로 고치지 않고 먼저 판정을 내놓게 돼요. GitHub PR이나 GitLab MR URL을 넘겨 원격 PR을 리뷰할 수도 있다고 하는데, 이건 해 보지 않았어요.

### 로컬 dev 서버 화면에 바로 주석 달기 (아이디어)

README에는 `plannotator annotate http://localhost:5173`처럼 로컬 주소를 주면 로컬 프록시로 실제 화면을 띄우고, hot reload도 유지된다고 적혀 있어요. as-is와 to-be 화면을 비교하다가 차이 나는 곳에 바로 주석을 달아 에이전트에게 넘기는 데 쓸 수 있을 것 같아요. 이번에는 해 보지 않았어요.

## 마치며

Plannotator는 에이전트의 계획과 diff를 사람이 짚어 가며 리뷰하고, 그 결과를 에이전트가 읽을 수 있는 형태로 정확히 돌려주는 도구예요. 직접 넣어 본 훅 입력과 출력은 단순했고, 무엇이 에이전트에게 가는지 다 보였어요. 에이전트에게 큰 작업을 맡기기 전에 계획을 한 번 걸러 내고 싶다면 써 볼 만해요. 다만 기본값으로 켜진 사용 집계, 권한 모드 기본 선택, 공유 링크 내용은 처음부터 정해 두고 쓰세요.

바로 시작하려면 설치 스크립트 대신 바이너리만 받아, 바깥 요청을 끈 채로 마크다운 파일 주석부터 해 보세요. 마음에 들면 Claude Code 플러그인을 붙이면 돼요.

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
