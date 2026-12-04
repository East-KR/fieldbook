---
name: 2026-12-04-claude-mem
description: "원문 글: claude-mem, 설치 전에 볼 기본값. 훅으로 받은 도구 호출을 두 번째 에이전트가 요약해 두었다가 다음 세션에 넣어 주는 코딩 에이전트 메모리 플러그인"
metadata:
  type: "article"
  title: "claude-mem, 설치 전에 볼 기본값"
  date: "2026-12-04"
  repo: "thedotmack/claude-mem"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "개인정보"]
  reading_minutes: 16
  byline: "github.com/thedotmack/claude-mem 읽는 데 16분 v17.2.2 (1b4532d)"
  human_page: "../../site/2026-12-04-claude-mem.html"
---

# claude-mem, 설치 전에 볼 기본값

훅으로 받은 도구 호출을 두 번째 에이전트가 요약해 두었다가 다음 세션에 넣어 주는 코딩 에이전트 메모리 플러그인

## 요약

claude-mem은 훅으로 받은 도구 호출을 두 번째 모델이 요약해 쌓고 다음 세션에 색인을 넣어 주는 메모리 플러그인이에요. 설치기는 돌리지 않고 가짜 HOME에서 워커에 합성 훅 이벤트만 넣어 봤는데, 기능은 말한 대로 움직였고 걸리는 건 기본값이었어요.

**판정: 조건부로 추천해요** 개인 장비의 개인 프로젝트에서 계정 없이 설치하고 분석, 자동 업데이트, 비밀값 가리기 기본값을 바꿔 쓸 때만 권해요. 진짜 관찰자 모델과 실제 에이전트 연결은 해 보지 못한 1회 실험이에요.

### 어떻게 동작하나요

1. **훅이 넘김**: Claude Code 훅 아홉 개가 프롬프트와 도구 호출을 로컬 워커로 보내요.
2. **관찰자가 요약**: 워커가 도구 호출마다 두 번째 모델을 불러 짧은 관찰을 쓰게 해요.
3. **SQLite에 저장**: 관찰과 요약은 FTS5 색인에, 의미 검색용 벡터는 Chroma에 들어가요.
4. **다음 세션에 주입**: SessionStart 훅이 관찰 번호와 제목만 담은 색인을 넣어 줘요.
5. **필요하면 검색**: `search` → `timeline` → `get_observations`로 고른 것만 꺼내요.

### 요약해서 쌓는 메모리는 무엇을 치를까요

코딩 에이전트는 세션이 끝나면 방금 한 일을 잊어요. 이 문제를 푸는 도구 가운데 스타가 가장 많은 것이 claude-mem이에요. Fieldbook에서 이미 써 본 agentmemory, agentsview, qmd는 LLM 없이 원문을 그대로 쌓는데, claude-mem은 두 번째 모델이 요약해서 쌓아요.

README에서 눈에 걸린 것도 있었어요. 익명 분석이 기본으로 켜져 있다는 문장, 설치기가 로그인과 카드 등록 체험으로 이끈다는 설명, 맨 끝의 암호화폐 토큰 소개예요. 그래서 기능과 함께 이 세 가지를 코드와 실행으로 확인했어요.

- 121,691 개: 깃허브 별, Apache-2.0 (2026-12-04)
- 9 개: Claude Code에 거는 훅 이벤트
- 21 개: MCP 도구. README 소개는 세 개

### 설치기 대신 워커만 가짜 HOME에서 띄웠어요

설치기는 실행하지 않았어요. 코드를 읽어 보니 Bun과 uv를 받아 설치하고, 셸 설정 파일에 PATH 줄을 더하고, 찾아낸 에이전트마다 훅을 등록하거든요. 대신 레포에 든 빌드 결과물을 복사해 가짜 HOME에서 워커를 직접 띄우고, 제가 쓴 합성 훅 이벤트 세 세션을 넣었어요.

처음에는 관찰자가 준비되지 않은 채로 넣어 봤어요. 훅은 모두 exit 0으로 끝났고 프롬프트와 원본 도구 호출은 저장됐는데, 관찰과 요약은 0건이었어요. 관찰자 없이는 메모리가 쌓이지 않는 구조예요.

1. **워커 기동**: `env -i`와 가짜 HOME, 127.0.0.1:37877, 분석과 자동 업데이트는 끔.
2. **관찰자 없이**: 가짜 HOME에는 로그인한 `claude`가 없어 관찰 0건.
3. **대역 관찰자**: OpenAI 호환 제공자를 로컬 서버로 돌려 미리 쓴 답을 돌려줌.
4. **세 세션**: 로그인 422 수정, 재시도 추가, 확인만 하는 세션.

진짜 Haiku가 쓰는 관찰의 품질은 그래서 이번 글에서 보지 못했어요. 관찰 제목과 본문은 제가 대역에 써 둔 문장이에요.

### 세 번째 세션에 801자 색인이 들어왔어요

두 세션을 넣자 관찰 3개와 요약 2개가 생겼어요. 세 번째 세션의 SessionStart 훅은 관찰을 번호와 제목 한 줄씩만 주고 가장 최근 요약만 펼쳐서 돌려줬어요. 전부 801자예요. README가 말하는 방식 그대로였어요.

함께 들어오는 것도 있어요. 첫 줄이 가리키는 지침 파일에는 할 일 목록을 내장 도구 대신 claude-mem의 `work_state_write`로 관리하라는 문장이 있어요. 유료 플랜이 없으면 사용자에게 보이는 시작 메시지에 30일 체험 안내가 붙고, 첫 세션에는 모델 컨텍스트에도 같은 문구가 들어갔어요.

*[그림] 합성 세션 세 개를 넣은 뒤의 뷰어. 프롬프트, 관찰, 요약이 한 줄씩 쌓여요. 두 번째 카드는 뷰어에 기본으로 뜨는 Cloud Sync 안내예요.*

```
1 7:23p ○ Login POST rejected with 422 because body is parsed as text/plain
2 " ● Added Content-Type application/json header to login fetch
S1 Fix the 422 returned when the login form is submitted
3 7:24p ◆ Added retryWithBackoff helper for flaky todo list fetch
```

### 관찰자에게는 도구 입출력이 통째로 가요

대역 서버가 요청 본문을 전부 기록해서 무엇이 나가는지 그대로 볼 수 있었어요. 도구 호출 한 건마다 요청이 한 번 나가고, 같은 세션 안에서는 앞의 대화가 계속 붙어요. 읽은 파일 내용과 작업 폴더 절대 경로도 그대로 실려요.

일부러 넣은 가짜 결제 키는 기본 설정에서 관찰자 요청에 그대로 실렸고 로컬 DB에도 원문으로 남았어요. 비밀값 가리기는 기본이 꺼짐이에요. 켜니 결제 키는 가려졌는데 가짜 GitHub 토큰은 남았어요. 제가 지어낸 값이 실제 형식과 달라서일 수 있어요. `<private>` 태그는 기본으로 들어서, 감싼 문장은 DB에도 요청에도 0건이었어요.

- 6 번: 도구 호출 5건과 요약 1건인 세션의 관찰자 요청 (1회)
- 9,403 → 19,640 자: 같은 세션에서 요청 본문이 커진 폭
- 84,636 자: 그 세션 요청 본문 합계. 시스템 프롬프트가 7,612자

### 한국어 질의는 Chroma를 켜야 걸려요

MCP 서버를 직접 띄워 검색해 봤어요. 색인에는 번호와 제목, 토큰 어림값만 나오고 본문은 고른 번호만 가져와요. 응답은 2~75ms였어요.

관찰이 영어라 FTS5만으로는 한국어로 바꿔 말한 질의가 0건이었어요. Chroma를 켜면 맞는 관찰이 위로 오는데, 관찰이 3개뿐이라 전부 돌아온 결과여서 순위를 믿을 만한지는 판단하기 어려워요.

**Chroma 끔 (FTS5만)**

- `422 login`: 관찰 2건
- `요청이 실패할 때 다시 시도`: 0건
- 추가 디스크 없음

**Chroma 켬**

- `422 login`: 관찰 3건 전부
- `요청이 실패할 때 다시 시도`: 3건 전부, 재시도 관찰이 위
- uv 캐시 825MB, Chroma 캐시 167MB, Python 70MB

### README의 세 가지는 이랬어요

익명 분석은 코드에서도 기본값이 on이에요. 보내는 곳은 PostHog이고, 호스트를 제 로컬 서버로 돌려 받아 보니 워커가 뜰 때 `worker_started` 이벤트가 왔어요. 설치 UUID에 버전, OS, 제공자, 관찰 개수가 붙어 있었고 프롬프트나 경로는 없었어요. 다른 이벤트는 확인하지 못했어요.

설치기는 코드로만 봤어요. 옵션 없이 돌리면 업무용 이메일을 먼저 묻고, 관찰자 선택 화면에는 유료 CMEM Pro가 미리 골라져 있어요. 그대로 진행하면 브라우저 로그인과 결제 수단을 받는 체험 페이지로 이어져요. `--provider claude`를 주면 계정 없이 끝나요.

암호화폐 토큰 소개는 README 맨 끝에 실제로 있고, 한국어 번역본에도 같아요. 플러그인에는 밈코인 감시용 모드 파일도 들어 있어요. 기본 모드가 아니라서 켜지 않으면 동작에는 영향이 없어요.

1. **분석**: 기본 on. `DO_NOT_TRACK=1`, `CLAUDE_MEM_TELEMETRY=0`, `npx claude-mem telemetry disable`로 꺼요.
2. **설치기**: 이메일 질문은 Enter로 넘기고, 유료 관찰자가 미리 선택돼 있어요. `--provider claude`면 로그인 없음.
3. **토큰**: README 끝의 소개 절과 `plugin/modes/meme-tokens.json`. 메모리 동작과는 무관해요.

### 써 보니

**된 것**

- 합성 훅 이벤트로 관찰 저장, 세션 시작 주입, MCP 검색 3단계
- `<private>` 태그로 감싼 문장 제외
- 워커가 127.0.0.1에만 열리고 다른 출처 요청은 403
- 훅 한 건 114~428ms, 관찰자가 없어도 exit 0

**안 된 것 · 아쉬운 것**

- 진짜 관찰자 모델: 가짜 HOME에서는 로그인이 없어 대역으로 대신함
- 설치기와 실제 에이전트 연결: 실행하지 않음
- CMEM Pro, Cloud Sync, TeamBrain: 계정 필요
- 관찰 3건이라 검색 순위와 큰 기록의 주입 크기는 판단 못 함

### 누구에게 맞을까요

**이럴 때 좋아요**

- 비밀값 없는 개인 프로젝트에서 세션을 이어 가고 싶은 경우
- 관찰자로 나가는 내용을 먼저 확인하고 기본값을 바꿔 쓸 수 있는 경우

**이럴 땐 글쎄요**

- 업무 코드가 외부 모델로 나가면 안 되는 장비
- 지난 세션을 찾아보기만 하면 되는 경우. agentsview나 agentmemory가 더 단순해요
- 스스로 업데이트되는 도구를 두기 어려운 환경

### 어디에 써먹을 수 있을까

- **혼자 쓰는 개인 프로젝트에서 세션을 이어 갈 때** [아이디어]: 합성 이벤트로는 지난 세션의 고친 내용과 다음 할 일이 새 세션 첫머리에 짧게 들어왔어요. 실제 에이전트에는 붙여 보지 않았어요.
- **화면을 옮기며 쌓이는 결정을 기록할 때** [아이디어]: discovery와 decision 관찰 유형이 있어서 세션마다 생기는 발견을 받아 적기에 구조는 맞아요. 코드가 관찰자 모델로 나가는 점은 먼저 정해야 해요.
- **관찰자 프롬프트를 엿보고 싶을 때** [해 봤어요]: OpenAI 호환 제공자를 로컬 서버로 돌리면 도구가 모델에게 보내는 내용을 전부 볼 수 있어요. 도입 전에 세션 하나를 흘려 보기에 좋아요.
- **기억만 필요해서 더 가벼운 쪽을 찾을 때** [아이디어]: agentsview는 훅도 상주 서버도 없이 세션 파일을 색인하고, agentmemory는 키 없이 원문을 쌓아요. 같은 과제로 재 보지는 않았어요.

### 설치 전에 알아 둘 것

- [높음] 도구 입력과 출력이 통째로 관찰자 모델에 가고 로컬 DB에 원문으로 남아요. 비밀값 가리기 `CLAUDE_MEM_REDACT_ENABLED`는 기본이 `false`예요.
- [높음] 설치기는 Bun과 uv를 `curl | bash`로 설치하고, 셸 설정 파일에 PATH 줄을 더하고, 에이전트마다 훅을 등록해요. 유료 관찰자가 미리 선택돼 있어요. 코드로 확인했고 실행하지는 않았어요.
- [중간] 익명 분석과 자동 업데이트가 기본으로 켜져 있어요. 자동 업데이트는 `settings.json`의 `CLAUDE_MEM_AUTO_UPDATE`로만 꺼져요.
- [중간] 세션 시작 메시지와 뷰어에 유료 체험 안내가 실리고, 지침 파일이 에이전트의 할 일 관리 도구를 바꾸라고 해요.
- [낮음] README 끝에 제3자 암호화폐 토큰 소개와 계약 주소가 있어요. Chroma를 켜면 1GB 가까운 캐시가 생겨요.

### 바로 시작하려면

문서와 코드에서 확인한 명령이고 직접 실행하지는 않았어요. 설치 뒤 settings.json에서 자동 업데이트와 비밀값 가리기를 바꾸세요.

```
DO_NOT_TRACK=1 CLAUDE_MEM_ONLINE_OPTIN=false npx claude-mem install --provider claude
npx claude-mem telemetry disable
```

## 세 줄 요약

- claude-mem은 Claude Code 훅이 넘긴 도구 호출을 로컬 워커가 받아 관찰자 모델에게 요약시키고, 그 결과를 SQLite에 쌓는 메모리 플러그인이에요. 새 세션이 열리면 지난 관찰의 짧은 색인을 넣어 주고, 자세한 내용은 MCP 도구 `search` → `timeline` → `get_observations`로 꺼내요.
- 설치기는 돌리지 않았어요. 대신 가짜 HOME에서 워커만 띄우고 합성 훅 이벤트 세 세션을 넣어 봤는데, 저장과 주입, 검색은 모두 동작했어요. 세 번째 세션에는 801자짜리 색인이 들어왔고, `<private>`로 감싼 문장은 DB에도 관찰자 요청에도 남지 않았어요. 관찰자는 로그인 없이 쓸 수 없어서 미리 써 둔 답을 돌려주는 로컬 대역으로 바꿨고요.
- 걸리는 건 기본값이에요. 익명 분석, 자동 업데이트, 세션 시작 메시지의 유료 체험 광고가 켜져 있고 비밀값 가리기는 꺼져 있거든요. 설치기는 유료 관찰자를 미리 골라 두고, README 끝에는 암호화폐 토큰 소개가 있어요. 이것들을 끄고 쓸 사람에게만 맞아요.

코딩 에이전트는 세션이 끝나면 방금 한 일을 잊어요. 어제 고친 422 오류를 오늘 다시 설명해야 하고, 같은 파일을 또 읽게 하죠. 이 문제를 푸는 도구 가운데 스타가 가장 많은 것이 claude-mem이에요. 2026-12-04 기준 121,691개예요.

Fieldbook에는 이미 같은 자리의 도구가 몇 개 있어요. 훅으로 기록하는 서버 [agentmemory](2026-12-01-agentmemory.html), 에이전트가 남긴 세션 파일을 나중에 색인하는 [agentsview](2026-12-01-agentsview.html), 문서 검색으로 메모리를 대신하는 [qmd](2026-12-01-qmd.html)예요. 이 셋은 LLM 없이 원문을 그대로 쌓아요. claude-mem은 반대로 두 번째 모델이 요약해서 쌓는 쪽이라, 그 차이가 무엇을 사고 무엇을 치르는지 보고 싶었어요.

보기 전에 README에서 눈에 걸린 것도 세 가지 있었어요. 익명 분석이 기본으로 켜져 있다는 문장, 설치기가 로그인과 카드 등록 체험으로 이끈다는 설명, 맨 끝의 암호화폐 토큰 소개예요. README만 읽고 판단하면 틀릴 수 있으니 코드와 실행으로 하나씩 확인했어요.

## 두 번째 에이전트가 받아 적는 구조

흐름은 세 단계예요. Claude Code에 걸린 훅이 도구 호출 하나하나를 로컬 워커에게 넘겨요. 워커는 Bun으로 도는 HTTP 서비스인데, 받은 내용을 관찰자(observer)라고 부르는 두 번째 모델에게 보내 짧은 관찰로 바꾸게 해요. 세션이 끝날 때는 요약도 하나 쓰게 하고요. 다음 세션이 시작되면 이 프로젝트의 관찰 색인을 컨텍스트에 넣어 줘요.

Claude Code용 훅 설정 `plugin/hooks/hooks.json`에는 이벤트가 아홉 개 걸려 있어요. Setup, SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SubagentStop, SessionEnd예요. 훅 하나는 `claude-mem hook claude-code observation` 같은 명령 한 줄이고, 실제 일은 워커가 해요.

저장소는 `~/.claude-mem/claude-mem.db`라는 SQLite 파일이에요. 관찰과 요약에는 FTS5 전문 검색 색인이 붙고, 의미 검색은 Chroma가 맡아요. Chroma는 `uvx`로 띄우는 `chroma-mcp` 프로세스예요. 관찰자 모델은 기본이 Claude Code 로그인을 그대로 쓰는 `claude` 제공자와 `haiku` 모델이고, Gemini, OpenRouter, OpenAI 호환 엔드포인트, 그리고 이 프로젝트가 파는 호스팅 관찰자 CMEM Pro로 바꿀 수 있어요.

*[그림] 합성 세션 세 개를 넣은 뒤의 뷰어 /viewer. 프롬프트와 관찰, 요약이 한 줄씩 쌓여요. 관찰 제목은 제가 대역 관찰자에 써 둔 문장이에요. 두 번째 카드는 뷰어에 기본으로 뜨는 Cloud Sync 안내예요.*

## 직접 써 봤어요

설치기 `npx claude-mem install`은 실행하지 않았어요. 코드를 읽어 보니 Bun과 uv를 받아 설치하고, 셸 설정 파일에 PATH 줄을 더하고, 찾아낸 에이전트마다 훅을 등록하거든요. 대신 레포에 들어 있는 빌드 결과물 `plugin/scripts/worker-service.cjs`를 작업 폴더로 복사해 가짜 HOME에서 직접 띄웠어요. Bun 1.4.5는 릴리스 바이너리를 작업 폴더에 받아 썼고요. 환경은 `env -i`로 비우고 포트는 37877, 호스트는 127.0.0.1로 고정했어요.

에이전트는 붙이지 않았어요. 할 일 앱 `todo-web`에서 로그인 422를 고치는 세션, 목록 요청에 재시도를 넣는 세션, 확인만 하는 세션을 제가 JSON으로 쓰고, 훅 명령에 한 건씩 넣었어요. 그러니 아래 결과는 실제 Claude Code 세션이 아니라 합성 이벤트로 본 것이에요.

### 워커를 띄우고 첫 세션을 넣기

처음에는 분석과 자동 업데이트, Chroma를 끄고 띄웠어요. 자동 업데이트는 환경변수로는 끌 수 없고 `settings.json`으로만 꺼져서 미리 써 뒀어요.

```
cat home/.claude-mem/settings.json
{ "CLAUDE_MEM_WORKER_PORT": "37877", "CLAUDE_MEM_WORKER_HOST": "127.0.0.1",
  "CLAUDE_MEM_AUTO_UPDATE": "false", "CLAUDE_MEM_CHROMA_ENABLED": "false" }

env -i HOME=$W/home DO_NOT_TRACK=1 CLAUDE_MEM_TELEMETRY=0 … \
  bun plugin/scripts/worker-service.cjs start
```

*실행 결과*

```
{"continue":true,"status":"ready","suppressOutput":true}

$ curl -s http://127.0.0.1:37877/api/health
{"status":"ok","version":"17.2.2",…,"ai":{"provider":"claude"},"dependencies":{"degraded":true,
 "statuses":[{"dependency":"claude_cli","kind":"setup_required","message":"Claude CLI setup required",…}]}}
```

워커는 떴는데 관찰자가 준비되지 않았다고 나와요. 가짜 HOME에는 로그인한 `claude`가 없으니까요. 이 상태로 첫 세션을 넣었더니 훅은 모두 exit 0으로 끝났고 프롬프트 1건과 원본 도구 호출 5건은 저장됐어요. 하지만 관찰과 요약은 0건이었어요. 관찰자 없이는 메모리가 쌓이지 않는 구조예요.

SessionStart 훅이 돌려준 내용도 눈에 띄었어요. 훅은 모델 컨텍스트로 들어가는 `additionalContext`와 사용자에게 보이는 `systemMessage`를 돌려주는데, 첫 세션에는 둘 다에 유료 체험 안내가 들어 있었어요.

*실행 결과*

```
[hookSpecificOutput.additionalContext]
# claude-mem status

This project has no memory yet. This session will seed it.
…
Live activity: http://localhost:37877
✨ 30 Day Free Trial — memory runs off-plan. Get up to 100% more usage from your plan https://cmem.ai/pro?from=welcome-hint
How it works: `/how-it-works`

This message disappears once the first observation lands.
```

문구의 출처는 `src/shared/pro-promo.ts`예요. 주석에는 무료 플러그인 사용자가 체험을 모르니 이미 읽는 메시지에 홍보를 실어 보낸다고 적혀 있고, 실리는 곳으로 세션 시작 배너, 메시지별 컨텍스트 배너, 첫 세션 안내, 설치기, 뷰어 머리말을 들어요. 유료 플랜이 없는 설치에는 계속 나오게 되어 있어요.

### 관찰자를 로컬 대역으로 바꾸기

가짜 HOME에서 `claude auth status`를 돌리면 `"loggedIn": false`가 나와요. 진짜 HOME으로 띄우면 워커가 실제 세션 폴더와 설정에 닿으니 그 길은 택하지 않았어요. 그래서 진짜 모델의 요약 품질은 이번 글에서 보지 못했어요.

대신 파이프라인이 도는지 보려고 OpenAI 호환 제공자를 골랐어요. 127.0.0.1:37878에 작은 서버를 띄워 요청 본문을 전부 기록하고, 제가 미리 써 둔 관찰 XML을 돌려주게 했어요. 설정은 세 줄이에요.

```
"CLAUDE_MEM_PROVIDER": "openai-compatible",
"CLAUDE_MEM_OPENAI_COMPAT_BASE_URL": "http://127.0.0.1:37878/v1",
"CLAUDE_MEM_OPENAI_COMPAT_MODEL": "mock-observer"
```

이 대역 덕분에 관찰자에게 무엇이 가는지를 그대로 볼 수 있었어요. 도구 호출 한 건마다 요청이 한 번 나가고, 같은 세션 안에서는 앞의 대화가 계속 붙어요. 첫 세션은 도구 호출 5건과 요약 1건이라 요청이 6번이었는데, 본문이 9,403자에서 19,640자까지 커졌고 합치면 84,636자였어요. 그중 시스템 프롬프트가 7,612자예요. 세 세션 전체로는 요청 11번에 147,101자였고요. 실제 제공자라면 이만큼이 내 요금제나 키에서 나가요.

본문에는 도구 입력과 출력이 통째로 들어가요. 관찰자 프롬프트의 한 대목은 이래요.

*실행 결과*

```
<observed_from_primary_session>
  <what_happened>Read</what_happened>
  <occurred_at>2026-12-04T10:21:03.876Z</occurred_at>
  <working_directory>~/Desktop/Dev/OSS/work/claude-mem/proj/todo-web</working_directory>
  <parameters>"{\"file_path\":\"src/api/client.ts\"}"</parameters>
  <outcome>"{\"type\":\"text\",\"file\":{\"filePath\":\"src/api/client.ts\",\"content\":\"export async function login(…
```

읽은 파일의 내용과 작업 폴더 절대 경로가 그대로 나가요. 관찰자를 어디에 두느냐가 곧 내 코드가 어디로 가느냐인 셈이에요.

### 세 번째 세션에 들어온 색인

두 세션을 넣자 관찰 3개와 요약 2개가 생겼어요. 그다음 세 번째 세션의 SessionStart 훅을 부르니 이런 컨텍스트가 돌아왔어요.

*실행 결과*

```
Access Claude-Mem Rules + Tools: ~/.claude-mem/RULES-AND-TOOLS.md

### Dec 4, 2026
1 7:23p ○ Login POST rejected with 422 because body is parsed as text/plain
2 " ● Added Content-Type application/json header to login fetch
S1 Fix the 422 returned when the login form is submitted (Dec 4 at 7:23 PM)
3 7:24p ◆ Added retryWithBackoff helper for flaky todo list fetch
S2 Make the todo list fetch survive intermittent 503 responses (Dec 4 at 7:24 PM)
**Investigated**: src/api/todos.ts and the failing network test

**Learned**: Only the idempotent GET is safe to retry; POST must not be repeated

**Completed**: Added src/api/retry.ts with retryWithBackoff and wrapped fetchTodos

**Next Steps**: Add a jitter option if the gateway keeps throttling

**Notes**: Scripted reply from the local mock observer
```

전부 801자예요. 관찰은 번호와 제목 한 줄씩만 오고, 가장 최근 요약만 펼쳐져요. 자세한 내용은 번호로 꺼내라는 뜻이죠. 이 방식은 README가 말하는 그대로였어요. 다만 3건짜리 기록이라 수백 건이 쌓였을 때의 크기는 보지 못했어요. 기본 설정은 관찰 50개까지예요.

첫 줄이 가리키는 `RULES-AND-TOOLS.md`는 워커가 데이터 폴더에 써 두는 지침 파일이에요. 열어 보면 메모리 사용법만 있는 게 아니라, 할 일 목록은 내장 도구 대신 claude-mem의 `work_state_write`로 관리하라는 문장도 있어요. 메모리 도구가 에이전트의 작업 방식까지 바꾸려 든다는 점은 알고 설치하세요.

이 세션의 `systemMessage` 첫 줄에는 여전히 30일 체험 안내가 있었어요. 모델 컨텍스트 쪽 광고는 첫 관찰이 생긴 뒤 사라졌고요.

### MCP 도구로 찾아보기

검색은 `plugin/scripts/mcp-server.cjs`를 stdio로 띄워 JSON-RPC로 직접 불렀어요. README는 도구를 세 개라고 소개하는데 `tools/list`로 세어 보면 21개이고, 정의 JSON은 16,808자였어요. 코드 탐색용 `smart_search`, 할 일 관리 `work_state_write`, 지식 묶음 `build_corpus` 같은 것이 함께 실려 와요.

*실행 결과*

```
$ search({"query": "retry", "type": "feature", "limit": 5})
Found 1 result(s) matching "retry" (1 obs, 0 sessions, 0 prompts)

**src/api/retry.ts**
| ID | Time | T | Title | Read |
| #3 | 7:24 PM | ◆ | Added retryWithBackoff helper for flaky todo list fetch | ~121 |

$ get_observations({"ids": [2]})
#2 — Added Content-Type application/json header to login fetch (todo-web)
bugfix · 2026-12-04 10:21 UTC
…
- login() in src/api/client.ts now sends headers: { "Content-Type": "application/json" }
- After the change npm test -- login reports 4 passed
Files changed: src/api/client.ts
```

색인에는 번호와 제목, 읽는 데 드는 토큰 어림값만 나오고, 본문은 `get_observations`로 고른 것만 가져와요. `timeline`은 고른 관찰 앞뒤의 프롬프트와 관찰을 시간순으로 보여 줬어요. `save_memory`로 한국어 메모를 직접 저장하는 것도 됐고, 제목 그대로 검색하니 1건이 나왔어요. 응답은 2~75ms였어요.

한국어로 바꿔 말한 질의는 Chroma를 켜느냐에 따라 갈렸어요.

| 질의 | Chroma 끔 (FTS5만) | Chroma 켬 |
| --- | --- | --- |
| 422 login | 관찰 2건 | 관찰 3건 전부, 로그인 관찰이 위 |
| 요청이 실패할 때 다시 시도 | 0건 | 관찰 3건 전부, 재시도 관찰이 위 |
| 서버가 본문 형식을 잘못 읽는 문제 | 재지 않음 | 관찰 3건 전부, 로그인 관찰이 위 |

관찰이 영어로 쓰여 있으니 FTS5만으로는 한국어 질의가 걸릴 리 없어요. Chroma를 켜면 맞는 관찰이 위로 오긴 하는데, 관찰이 3개뿐이라 전부 돌아온 결과여서 순위를 믿을 만한지는 판단하기 어려워요. 관찰을 한국어로 쓰게 하는 `code--ko` 모드가 있다고 README에 있지만 써 보지는 않았어요.

Chroma를 켠 대가는 디스크예요. 첫 기동에 uv 캐시 825MB, 임베딩 모델이 든 Chroma 캐시 167MB, Python 3.13 70MB가 가짜 HOME에 생겼어요. 준비 명령이 시작되고 연결되기까지는 16초였어요.

### 비밀값은 어떻게 다뤄지나

첫 세션에 일부러 `cat .env.local` 호출을 넣었어요. 출력에는 가짜 결제 키 `sk-live-FAKE…`가 들어 있어요. 기본 설정으로는 이 값이 관찰자 요청 본문에 그대로 실렸고, 로컬 DB의 `tool_uses` 표에도 원문으로 남았어요. MCP 도구로 다시 꺼낼 수도 있고요.

*실행 결과*

```
$ get_tool_uses({"ids": [3]})
Tool #3 — Bash
Input:
command: cat .env.local
Response:
stdout: VITE_API_BASE=/api
PAYMENT_API_KEY=sk-live-FAKE1234567890abcdefSYNTHETIC
```

비밀값 가리기 설정 `CLAUDE_MEM_REDACT_ENABLED`는 기본이 `false`예요. `true`로 바꾸고 같은 호출을 다시 넣으니 결제 키는 관찰자 요청과 DB 양쪽에서 `<redacted type='openai_key'/>`로 바뀌었어요. 함께 넣은 가짜 GitHub 토큰 `ghp_FAKE…`는 그대로 남았는데, 제가 지어낸 값이 실제 토큰 형식과 달라서일 수 있어요. 패턴 방식이니 다 걸러 준다고 믿지는 마세요.

반면 `<private>` 태그는 기본으로 동작했어요. 세 번째 세션 프롬프트 앞부분을 이 태그로 감쌌더니 저장된 프롬프트에는 뒷문장만 남았고, 감싼 내용은 DB 파일에서도 관찰자 요청 기록에서도 0건이었어요.

### README의 세 가지를 코드로 확인하기

**익명 분석은 기본으로 켜져 있어요.** `src/services/telemetry/consent.ts`의 판단 순서는 `DO_NOT_TRACK`, 환경변수 `CLAUDE_MEM_TELEMETRY`, `telemetry.json`, 그리고 기본값 on이에요. 보내는 곳은 PostHog `us.i.posthog.com`이고, 코드 주석에 따르면 대략적인 위치를 수집 단계에서 얻으려고 `disableGeoip: false`로 둬요. 가려 낸 오류 메시지와 스택도 함께 보내는데 `CLAUDE_MEM_TELEMETRY_ERRORS=0`으로 따로 끌 수 있어요.

실제로 무엇이 나가는지는 분석 호스트를 제 로컬 서버로 돌려 받아 봤어요. 워커가 뜰 때 `worker_started` 이벤트 하나가 왔어요.

*실행 결과*

```
"event": "worker_started",
"properties": { "version": "17.2.2", "os": "darwin", "os_version": "25.6.0", "arch": "arm64",
  "runtime": "bun", "locale": "en-US", "provider": "openai-compatible", "mode": "code", "ide": "claude",
  "db_observation_count": 4, "db_summary_count": 2, "db_session_count": 4, "db_project_count": 1,
  "obs_count_7d": 4, "db_size_mb": 0.8, "process_rss_mb": 70, … },
"distinct_id": "<설치마다 만드는 UUID>"
```

프롬프트나 경로, 프로젝트 이름은 없었어요. 설치 UUID에 버전, OS, 제공자, 관찰 개수 같은 숫자가 붙는 정도예요. 다만 이벤트 종류가 많고 제가 받아 본 것은 이 하나뿐이라, 다른 이벤트의 내용은 확인하지 못했어요. 끄는 방법은 `DO_NOT_TRACK=1`, `CLAUDE_MEM_TELEMETRY=0`, `npx claude-mem telemetry disable` 세 가지예요.

**설치기의 로그인과 카드는 README 문장보다 조금 복잡해요.** 아래는 `src/npx-cli/commands/install.ts`를 읽은 내용이고 실행해 본 것은 아니에요. 터미널에서 옵션 없이 돌리면 먼저 업무용 이메일을 묻는데 Enter로 넘길 수 있고, 입력하면 `cmem.ai/api/waitlist`로 보내요. 이어서 관찰자를 고르는 화면이 나오는데 선택지는 CMEM Pro와 내 Anthropic 요금제 둘이고, `initialValues: ['cmem']`이라 CMEM Pro가 미리 골라져 있어요. 그대로 Enter를 치면 브라우저 로그인이 열리고, README에 따르면 결제 수단을 받는 30일 체험 결제 페이지로 이어져요.

Anthropic 요금제를 고르면 계정이 필요 없어요. `--provider claude`나 `--provider host`를 주거나 비대화형 셸에서 돌려도 로그인을 건너뛰어요. 반대로 `--provider gemini`, `openrouter`, `codex`는 내 키를 쓰는 선택인데도 `providerNeedsAccount`가 로그인을 요구해요. 로그인을 시작하는 요청에는 기기 이름과 최근 28일의 날짜별 관찰 수, 토큰 합계가 함께 실려요.

설치기가 하는 다른 일도 코드에 있어요. Bun과 uv가 없으면 `curl -fsSL https://bun.sh/install | bash`, `curl -LsSf https://astral.sh/uv/install.sh | sh`로 받아 설치해요. 실행 파일은 `~/.local/bin`에 두고, 그 폴더가 PATH에 없으면 `.zshrc`나 `.bashrc`에 export 줄을 더해요. README 맨 앞 Quick Start에는 사람 말고 AI 에이전트에게 설치 방법을 일러 주는 문단도 있어요. 에이전트에게 레포를 읽히다가 설치까지 가지 않게 조심할 대목이에요.

**암호화폐 토큰 소개는 README 맨 끝에 실제로 있어요.** "What About CMEM?"이라는 절이고, 제3자가 만든 토큰을 제작자가 공식으로 받아들였다는 설명과 Base 체인 계약 주소가 적혀 있어요. 한국어 번역본 `docs/i18n/README.ko.md`에도 같은 절이 있고요. 플러그인에는 `plugin/modes/meme-tokens.json`이라는 모드도 들어 있는데, 설명이 솔라나 밈코인 감시와 매매 신호 분석이에요. 기본 모드는 `code`라 켜지 않으면 동작에는 영향이 없어요. CHANGELOG에는 예전에 컨텍스트 머리말에 `$CMEM` 표기가 들어갔다가 되돌렸다는 기록이 있고, 지금 버전의 주입 결과에는 토큰 문구가 없었어요.

## 써 보니

### 좋았던 점

- 색인만 먼저 넣고 본문은 번호로 꺼내는 방식이 실제로 그렇게 동작했어요. 세 번째 세션에 들어온 컨텍스트가 801자였어요.
- 훅이 가벼웠어요. 합성 이벤트 기준으로 한 건이 114~428ms에 끝났고, 관찰자가 준비되지 않았을 때도 exit 0으로 끝나 세션을 막지 않았어요.
- `<private>` 태그가 기본으로 듣고, 워커는 127.0.0.1에만 열려요. 다른 출처에서 온 요청은 403으로 막혔고 `/api/settings`의 키 값은 `****`로 가려져 나왔어요.
- 관찰자를 OpenAI 호환 주소로 돌릴 수 있어서 로컬 모델로 바꿀 길이 있어요. 로컬 모델로 돌려 보지는 않았어요.

### 아쉬웠던 점

- 관찰자 없이는 메모리가 생기지 않아요. 원문을 그대로 쌓는 agentmemory나 agentsview와 달리 LLM 호출이 필수이고, 도구 호출마다 한 번씩 나가요.
- 기본값이 사용자보다 제품 쪽을 봐요. 분석 on, 자동 업데이트 on, 광고 문구 on, 비밀값 가리기 off예요.
- MCP 도구가 21개라 README가 말하는 세 개보다 컨텍스트를 더 써요. 실제 세션에서 얼마나 차지하는지는 재지 않았어요.
- Chroma를 켜면 1GB 가까운 캐시가 생겨요.
- 범위가 넓어요. 메모리 외에 My Work, Review Stack, TeamBrain, Cloud Sync, 스킬 30개가 함께 오고, README 기준으로 에이전트 15종에 붙어요. 읽어야 할 설정 키가 271개였어요.

> **주의: 설치 전에 정할 것**
>
> 코드로 확인한 기본값이에요. 분석은 켜져 있어요. `CLAUDE_MEM_AUTO_UPDATE`는 `true`라 워커가 하루 한 번 GitHub의 `releases/promoted-release.json`을 보고 스스로 올리고, 코드 주석에 따르면 이 과정에서 Claude Code가 이 마켓플레이스를 백그라운드로 업데이트하는 것을 꺼요. `CLAUDE_MEM_REDACT_ENABLED`는 `false`라 도구 출력의 비밀값이 관찰자와 로컬 DB로 가요. 스크린샷 보관 `CLAUDE_MEM_MEDIA_CAPTURE_ENABLED`와 산출물 복사 `CLAUDE_MEM_DELIVERABLES_ENABLED`도 `true`예요. 32KB가 넘는 파일을 처음부터 통으로 읽으려 하면 PreToolUse 훅이 막을 수 있는 `CLAUDE_MEM_FILE_READ_GATE_ENABLED`도 켜져 있고요. Cloud Sync는 허브 주소가 비어 있어 꺼져 있는데, 기기 ID는 첫 기동에 만들어 `settings.json`에 적어 두더라고요.

## 어디에 써먹을 수 있을까

### 혼자 쓰는 개인 프로젝트에서 세션 이어 가기

아이디어예요. 실제 에이전트에 붙여 보지 않았으니까요. 합성 이벤트로 본 범위에서는 지난 세션의 고친 내용과 다음 할 일이 새 세션 첫머리에 짧게 들어왔어요. 비밀값이 없는 개인 프로젝트에서 분석과 자동 업데이트를 끄고 쓴다면 무리가 없어 보여요.

### 레거시 화면을 옮기며 쌓이는 결정 기록

아이디어예요. as-is/to-be 화면을 비교하다 보면 "이 필드는 레거시가 공백을 0으로 보낸다" 같은 발견이 세션마다 생기죠. 관찰 유형에 discovery와 decision이 있어서 이런 것을 받아 적게 하기에 구조는 맞아요. 다만 업무 코드와 화면 데이터가 관찰자 모델로 나가니, 관찰자를 어디에 둘지와 비밀값 가리기를 먼저 정해야 해요.

### 관찰자 프롬프트를 엿보는 대역 서버

직접 해 본 것이에요. OpenAI 호환 제공자를 로컬 서버로 돌리면 이 도구가 모델에게 무엇을 보내는지 전부 볼 수 있어요. 도입을 검토할 때 실제 세션 하나를 이렇게 흘려 보고 나가는 내용을 눈으로 확인하는 절차로 쓸 만해요.

### 기억만 필요하면 더 가벼운 쪽

지난 세션을 찾아보는 것이 목적이면 Fieldbook에서 이미 써 본 도구가 더 단순해요. agentsview는 훅도 상주 서버도 없이 세션 파일을 색인하고, agentmemory는 키 없이 원문을 쌓아요. claude-mem이 더 주는 것은 요약된 관찰과 세션 시작 주입이에요. 같은 과제로 나란히 재 본 적은 없어요.

## 마치며

동작만 보면 잘 만든 도구예요. 색인을 먼저 주고 필요한 것만 꺼내게 하는 설계가 말한 대로 움직였고, 훅도 가벼웠어요. 그런데 설치하는 순간부터 분석 전송, 자동 업데이트, 유료 체험 권유가 기본으로 따라오고, 설치기는 유료 선택지를 미리 골라 둬요. README 끝의 토큰 소개까지 보면 제품을 키우려는 장치가 메모리 기능만큼 많아요.

그래서 조건부로만 권해요. 개인 장비의 개인 프로젝트에서, 아래처럼 계정 없이 설치하고 기본값 세 가지를 바꿔 쓰는 경우예요. 업무 장비라면 관찰자로 나가는 내용과 자동 업데이트를 팀과 먼저 정하는 것이 순서고요. 아래 명령은 문서와 코드에서 확인한 것이고 제가 실행하지는 않았어요.

```
# 계정 없이, 내 Anthropic 요금제로 (설치기는 Bun·uv 설치, 셸 설정 수정, 훅 등록을 해요)
DO_NOT_TRACK=1 CLAUDE_MEM_ONLINE_OPTIN=false npx claude-mem install --provider claude
npx claude-mem telemetry disable

# ~/.claude-mem/settings.json 에서 바꿀 것
"CLAUDE_MEM_AUTO_UPDATE": "false",
"CLAUDE_MEM_REDACT_ENABLED": "true"
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS(Darwin 25.6.0, arm64), Node 22.23.3, Bun 1.4.5(작업 폴더에 받은 릴리스 바이너리), uv 0.11.32 |
| 설치·첫 실행까지 | 설치기는 실행하지 않음. 레포의 `plugin/`을 복사해 워커를 직접 기동. Chroma 준비는 16초(1회) |
| 라이선스 · 스타 | Apache-2.0 · ★ 121,691 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-mem` (123MB) |
| 폴더 밖에 남은 것 | 없음. 가짜 HOME `work/claude-mem/home`에 1.1GB(uv 캐시 825MB, Chroma 캐시 167MB, Python 70MB, 데이터 2.2MB), Bun 바이너리 123MB |
| 쓴 포트 | 37877(워커), 37878(대역 관찰자 겸 분석 수신 서버). 둘 다 127.0.0.1, 끝난 뒤 종료 확인 |
| 하지 않은 것 | `npx claude-mem install`, 실제 에이전트 연결, 진짜 관찰자 모델(로그인 필요), CMEM Pro·Cloud Sync·TeamBrain(계정 필요), `/learn-codebase`, 한국어 모드 |

```
git clone --depth 1 https://github.com/thedotmack/claude-mem repos/claude-mem   # 1b4532d, 2026-12-03
cp -R repos/claude-mem/plugin work/claude-mem/plugin
env -i HOME=$W/home PATH=… CLAUDE_MEM_DATA_DIR=$W/home/.claude-mem CLAUDE_MEM_WORKER_PORT=37877 \
  CLAUDE_MEM_WORKER_HOST=127.0.0.1 DO_NOT_TRACK=1 CLAUDE_MEM_TELEMETRY=0 \
  bun plugin/scripts/worker-service.cjs start
python3 scripts/mock_llm.py 37878 logs/mock-llm-requests.jsonl      # 대역 관찰자
python3 scripts/feed.py scripts/session-a.json <session-id>         # 합성 훅 이벤트 (a, b, c, d)
python3 scripts/mcp_call.py scripts/calls1.json                     # MCP stdio 호출
bun plugin/scripts/worker-service.cjs stop
```

분석 내용 확인은 `CLAUDE_MEM_TELEMETRY=1 CLAUDE_MEM_TELEMETRY_HOST=http://127.0.0.1:37878`로 호스트를 로컬 서버로 돌려서 했어요. PostHog로는 보내지 않았어요.
