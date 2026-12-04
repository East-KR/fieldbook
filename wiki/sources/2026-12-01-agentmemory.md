---
name: 2026-12-01-agentmemory
description: "원문 글: agentmemory, 세션이 끝나도 남는 기억. Claude Code·Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 내 맥의 서버에 모아 두는 메모리 서버예요. API 키 없이도 BM25로 찾을 수 있고 MCP·뷰어·리플레이로 다시 꺼내 볼 수 있어요."
metadata:
  type: "article"
  title: "agentmemory, 세션이 끝나도 남는 기억"
  date: "2026-12-01"
  repo: "rohitg00/agentmemory"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "로컬 검색"]
  reading_minutes: 26
  byline: "github.com/rohitg00/agentmemory 읽는 데 26분 v0.9.34 (da093fa)"
  human_page: "../../site/2026-12-01-agentmemory.html"
---

# agentmemory, 세션이 끝나도 남는 기억

Claude Code·Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 내 맥의 서버에 모아 두는 메모리 서버예요. API 키 없이도 BM25로 찾을 수 있고 MCP·뷰어·리플레이로 다시 꺼내 볼 수 있어요.

## 요약

agentmemory는 코딩 에이전트의 세션을 훅으로 기록해 내 맥의 서버에 모아 두는 메모리 서버예요. API 키 없이 합성 세션으로 써 보니 정확한 단어로 지난 작업을 다시 찾는 데 잘 맞았어요.

**판정: 조건부로 추천해요** 같은 결정을 에이전트에게 자꾸 다시 설명하고 있다면 써 볼 만해요. 다만 키 없이는 그래프 관계와 요약이 비고, 설치가 무거운 데다 서버를 계속 띄워 둬야 해요.

### 어떻게 동작하나요

1. **훅이 기록**: 세션 시작·프롬프트·도구 호출·답 끝마다 훅이 `/agentmemory/observe`로 보내요.
2. **가리고 저장**: `<private>`와 토큰·키 모양 값을 가린 뒤 관찰로 저장하고 BM25에 넣어요.
3. **기억으로 남기기**: 오래 둘 규칙이나 결정은 `memory_save`로 따로 저장해요.
4. **다시 꺼내기**: 에이전트는 MCP 도구 48개로, 사람은 뷰어와 리플레이로 봐요.

### 문서로 남기지 않은 결정은 어디로 갈까

화면 현대화를 하다 보면 에이전트와 일하면서 정하는 게 계속 생겨요. "주문 목록은 as-is처럼 날짜를 yyyy.MM.dd로 보여 준다", "로그인이 자꾸 풀리던 건 SameSite 쿠키 때문이었다" 같은 것들이요. 그런데 다음 날 새 세션을 열면 에이전트는 이걸 몰라요. Claude Code에서 정한 걸 Codex나 Cursor는 더 모르고요.

agentmemory는 바로 이 문제를 겨냥한 도구예요. 직접 써 보면서 확인하고 싶은 건 세 가지였어요. 제 실제 세션은 하나도 넣지 않았고, 도구에 든 데모 명령과 제가 지어낸 합성 세션만 썼어요.

- API 키 없이 어디까지 될까
- 훅은 무엇을 기록하고 무엇을 가릴까
- 이 맥에서 무엇이 밖으로 나갈까

### 에이전트 옆에 붙는 기억 서버예요

서버는 받은 기록을 관찰 하나로 저장해 BM25 키워드 인덱스에 넣어요. 관찰에 나온 파일과 개념은 지식 그래프의 노드가 되고요. Node 프로그램 하나로 끝나지는 않고, iii라는 Rust 엔진이 워커 프로세스 셋을 띄워 묶는 구조예요.

"키 없는 모드"는 LLM 제공자를 고르지 않은 상태를 말해요. 이때는 관찰을 요약하거나 압축하지 않고, 그래프에 넣을 개념도 뽑지 않아요. 검색은 BM25만 쓰는데, 이번에는 이 기본값만 봤어요.

1. **http 워커 · 5670**: REST API와 MCP, 뷰어 실시간 이벤트를 받아요. 기본 포트는 3111이에요.
2. **iii 엔진 · 5671**: 워커끼리 쓰는 내부 웹소켓이에요. 기본 포트는 49134예요.
3. **Node 워커 · 5672**: agentmemory 본체이고 웹 뷰어를 내줘요. 기본 포트는 3113이에요.

*[그림] 뷰어의 개요 탭이에요. 데모 세션 3개와 합성 세션 3개를 넣은 뒤의 모습이고, 오른쪽 위 "6 FEATURES OFF"가 꺼져 있는 기능 수를 보여 줘요.*

포트 셋은 모두 `127.0.0.1`에만 열렸어요.

### 설치는 무거웠고 첫 기동에서 한 번 막혔어요

`npx`는 설치 스크립트를 그대로 돌리니까, 먼저 같은 버전을 스크립트를 끈 채로 받아서 무엇이 실행되는지 봤어요. agentmemory 자체에는 설치 스크립트가 없었어요. 크기의 40%는 Claude Agent SDK 맥용 패키지인데, 이걸 쓰는 요약 경로는 기본이 꺼져 있고 이번에도 켜지 않았어요.

막힌 건 첫 기동이에요. 엔진은 state·http 워커를 iii 워커 레지스트리에서 받아 오는데, 제가 돌린 곳은 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크였거든요. Rust로 짠 엔진은 그 인증서를 믿지 않았어요.

- 975 MB: 의존성 크기, 패키지 190개를 12초에 받았어요 (1회)
- 384 MB: 그중 Claude Agent SDK 맥용 패키지
- 4 초: 워커를 직접 넣은 뒤 `/agentmemory/livez`가 응답하기까지 (1회)

그래서 오류 메시지가 알려 준 대로 `AGENTMEMORY_WORKER_BIN_DIR`를 썼어요. 레지스트리에서 맥 arm64용 바이너리 주소와 SHA-256을 받아 파일을 내려받고, 해시를 맞춘 다음 작업 폴더에 풀었죠. 엔진이 받았을 파일과 같은 걸 전송 경로만 바꿔 받은 셈이에요.

### 훅은 가리고 나서 저장해요

실제 에이전트는 붙이지 않았어요. 대신 Claude Code가 훅을 부를 때처럼 이벤트 JSON을 플러그인 훅 스크립트의 stdin에 넣었어요. 세션은 주문 목록 화면 이관, 배포 뒤 로그인 풀림, 목록 그리드 스크롤 성능까지 세 개예요. 두 번째 세션 프롬프트에는 `<private>` 태그를 넣었고 도구 출력에는 가짜 Bearer 토큰과 가짜 API 키를 심어 뒀어요.

훅은 하나에 22~81ms가 걸렸고 모두 exit 0으로 끝났어요. 저장된 관찰을 꺼내 보니 `<private>` 안쪽은 `[REDACTED]`로, 토큰과 `sk-ant-`로 시작하는 키는 `[REDACTED_SECRET]`으로 바뀌어 있더라고요.

*[그림] 세션 탭에서 본 합성 세션이에요. 가려진 채로 저장된 게 보여요. DIRECTORY 칸의 절대 경로는 캡처할 때 회색 상자로 가렸어요.*

다만 패턴으로 찾는 방식이라 `sid=abc`처럼 짧은 값은 그대로 남아요. 작업 폴더의 절대 경로도 세션마다 같이 저장되고요. 키 없는 모드여서 `concepts`와 `facts`는 비어 있었어요.

### 같은 단어가 있으면 찾고, 바꿔 말하면 못 찾아요

같은 질의를 검색 API 두 가지에 돌려 보니 건수와 순위는 모두 같았고 한 번에 1~39ms가 걸렸어요. 소스를 보면 한글은 띄어쓰기 단위로 토큰을 나누는데, 질의어로 시작하는 색인 단어에도 점수를 절반쯤 줘요. 그래서 조사가 붙은 한국어도 꽤 찾아내죠.

*[그림] 기억 탭의 상세 패널이에요. 개념·파일·버전·출처가 보이고 MCP 호출과 curl 명령을 복사하는 버튼도 있어요.*

**찾은 질의**

- "로그인" → "로그인이 자꾸 풀린대" 프롬프트 1건
- "날짜 표기" → 세션 1 프롬프트 등 2건
- "logout loop" → 그 단어가 든 Edit 출력 1건
- "스크롤 끊김" → 세션 3 답변과 프롬프트 2건

**못 찾은 질의**

- "로그아웃 반복" → 0건, 같은 뜻을 다른 단어로 물었어요
- 데모의 "database performance optimization" → 0건
- 벡터를 켜면 나아질지는 확인하지 못했어요

관찰이 세션의 기록이라면 기억은 "이건 남겨 두자" 하고 따로 저장하는 규칙이나 결정이에요. 이관 규칙 두 개를 저장하고 다시 "날짜 표기"로 찾으니 기억 두 개가 세션 프롬프트와 함께 1위와 3위에 올라왔어요. 점수는 순위를 바탕으로 바꾼 값이라 크기만 보고 관련도를 비교하기는 어려워요.

### 그래프는 비었고 리플레이는 바로 됐어요

키 없이 생긴 그래프는 노드 8개가 전부 파일이고 관계는 0개였어요. LLM 없이 도는 추출은 관찰 하나 안에 같이 나온 파일과 개념끼리만 잇는데, 개념이 비어 있고 관찰 하나에 파일도 하나뿐이라 이을 게 없거든요. 새로 만든 저장소인데도 그래프 인덱스 마이그레이션을 직접 돌리고 나서야 통계가 보였고요.

LLM이 개념을 채웠을 때의 모양이 궁금해서 관찰 셋에 개념을 손으로 채워 넣어 봤어요. 그러니 그림 속 개념은 LLM이 뽑은 게 아니라 제가 쓴 값이에요.

*[그림] 그래프 탭이에요. 육각형 개념은 손으로 넣은 값이고, 아래 "NO RELATIONS YET"의 파일 다섯 개가 키 없이 생긴 노드예요.*

*[그림] Replay 탭에서 세션 1의 세 번째 이벤트인 Write 결과로 넘긴 화면이에요.*

리플레이는 따로 준비할 게 없었어요. 저장된 세션을 시간 순서대로 재생하고, 화살표 키로 한 단계씩 넘길 수 있어요. 지난 Claude Code 대화 기록을 가져오는 `import-jsonl`은 제 실제 기록을 읽게 되니 실행하지 않았어요.

### 꺼져 있을 때, 밖으로 나간 것, 그리고 qmd

서버를 끈 채로 훅에 이벤트를 넣어 봤더니 94ms 만에 exit 0으로 끝났어요. 에이전트를 붙잡지 않고 이벤트는 로컬 spool 파일에 쌓아 두는 거죠. 서버를 다시 켜고 `drain`을 돌리자 그 1건이 세션에 들어갔어요. 다만 데이터 폴더를 옮겨 쓰면 훅이 쓰는 spool 위치와 어긋나니 에이전트 쪽 환경에도 같은 값을 줘야 해요.

바깥 연결은 0.3초마다 기록했어요. npm과 GitHub의 엔진 다운로드, 워커 레지스트리 말고는 없었고, 서버가 돈 9분 남짓 동안 저장·검색·그래프·MCP·리플레이 내내 0건이었어요. 표본을 뜨는 방식이라 아주 짧은 연결은 놓칠 수 있다는 점은 적어 둘게요.

**qmd (지난 글의 결과)**

- 내가 가진 마크다운 폴더를 넣어요
- 컬렉션을 등록하고 색인할 때 쌓여요
- BM25·벡터·하이브리드, 로컬 모델 3개(약 2.1GB)
- CLI와 MCP, 도구 5개

**agentmemory**

- 훅이 보내는 세션 기록과 저장한 기억을 넣어요
- 에이전트가 일하는 동안 자동으로 쌓여요
- 키 없이 BM25(+그래프), 벡터는 선택
- 상주 서버와 뷰어, MCP 도구 48개

화면 명세나 회의록처럼 이미 글로 남긴 지식에는 qmd가 맞아요. 문서로 남지 않은 작업의 흔적과 여러 에이전트가 같이 봐야 하는 결정은 agentmemory 쪽이고요. 대신 설치가 무겁고 서버를 계속 띄워 둬야 하죠.

### 써 보니

**된 것**

- 키 없이도 저장·검색·리플레이가 바로 됐어요
- `SameSite`·"logout loop"로 고친 파일과 출력이 나왔어요
- 서버가 꺼져도 훅은 에이전트를 붙잡지 않고 spool에 쌓아요
- 세션 내용은 맥 밖으로 나가지 않았어요

**안 된 것 · 아쉬운 것**

- 키 없이는 그래프에 파일 노드만 생기고 관계가 0개예요
- "로그아웃 반복"처럼 바꿔 말하면 0건이었어요
- TLS 검사 프록시 뒤에서는 워커를 직접 받아 넣어야 했어요
- 점수가 순위에서 나온 값이라 기준을 잡기 어려워요

### 어디에 써먹을 수 있을까

- **옮기기 규칙을 세션과 에이전트 사이에 이어 갈 때** [일부만 해 봤어요]: "날짜 표기"로 찾으니 규칙을 저장한 기억과 그 세션 프롬프트가 같이 나왔어요. 에이전트 둘이 공유하는 부분은 아이디어예요.
- **장애·버그 수정 이력을 찾을 때** [일부만 해 봤어요]: `SameSite`나 "logout loop" 같은 단어로 찾으니 고친 파일과 명령 출력이 바로 나왔어요. 합성 세션으로만 해 봤어요.
- **에이전트 작업을 리플레이로 검토할 때** [일부만 해 봤어요]: 어떤 파일을 읽고 무엇을 바꾸고 어떤 테스트를 돌렸는지 순서대로 다시 볼 수 있어요. 리플레이 화면까지만 해 봤어요.
- **qmd와 나눠 쓸 때** [아이디어]: 화면 명세와 회의록은 qmd에, 에이전트 세션 기록은 agentmemory에 두고 둘 다 MCP로 붙이는 구상이에요. 아직 해 보지 않았어요.

### 설치 전에 알아 둘 것

- [중간] 같은 맥의 프로세스라면 뷰어 포트(5672)로 토큰 없이 세션 전체를 읽을 수 있었어요. 기록에는 절대 경로·프롬프트·도구 출력이 들어가요.
- [중간] README 설치는 `@latest` 한 줄이고 의존성이 975MB예요. 첫 기동 때 엔진과 워커를 GitHub와 iii 레지스트리에서 받아요.
- [낮음] `connect` 명령은 `~/.claude.json`과 `~/.claude/settings.json`을 고쳐요. 이번에는 실행하지 않았어요.
- [낮음] `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜면 Claude 구독으로 요약 세션을 띄우는 경로가 열려요. 기본은 꺼져 있어요.

### 바로 시작하려면

데모로 저장과 검색부터 확인하고 플러그인은 그다음에 붙이면 돼요.

```
npx -y @agentmemory/agentmemory            # 서버 시작. 첫 실행 때 iii 엔진과 워커를 받아요
npx -y @agentmemory/agentmemory demo       # 샘플 세션 3개로 저장·검색 확인
# 뷰어: http://localhost:3113
# TLS 검사 프록시 때문에 워커 레지스트리에 못 붙으면: AGENTMEMORY_WORKER_BIN_DIR=<state·http 바이너리 폴더>
# Claude Code에 붙일 때: /plugin marketplace add rohitg00/agentmemory → /plugin install agentmemory
```

## 세 줄 요약

- agentmemory는 코딩 에이전트의 훅이 보내는 프롬프트·도구 호출·답변을 내 맥의 서버에 모아 두는 메모리 서버예요. 모은 기록은 MCP 도구 48개와 웹 뷰어로 여러 에이전트가 같이 꺼내 써요.
- 키 없는 모드로도 저장과 세션 리플레이, 비밀값 가리기가 잘 됐고 BM25 검색은 1~39ms에 끝났어요. 지식 그래프에는 파일 노드만 생기는데, 노드 사이 관계는 LLM이 개념을 뽑아 줘야 채워지거든요. 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크에서는 엔진이 워커 레지스트리에 붙지 못해서 워커 바이너리를 직접 받아 넣어야 했어요.
- 에이전트에게 같은 결정을 매번 다시 설명하고 있다면 맞는 도구예요. 이미 써 둔 문서는 qmd에 맡기고 문서로 남지 않은 작업 기억은 agentmemory에 두는 식으로 나눠 쓰면 돼요.

지난번 qmd 글에서는 이미 써 둔 마크다운 문서를 찾는 법을 봤는데, 이번에는 문서로 남기지 않은 쪽을 보려고 해요. 화면 현대화를 하다 보면 에이전트와 일하면서 정하는 게 계속 생기거든요. "주문 목록은 as-is처럼 날짜를 yyyy.MM.dd로 보여 준다", "로그인이 자꾸 풀리던 건 SameSite 쿠키 때문이었다" 같은 것들이요. 그런데 다음 날 새 세션을 열면 에이전트는 이걸 몰라요. Claude Code에서 정한 걸 Codex나 Cursor는 더 모르고요.

agentmemory는 바로 이 문제를 겨냥한 도구예요. GitHub 스타가 3만 개를 넘었고 README에 붙일 수 있다고 적힌 에이전트도 스무 개가 넘어요. 직접 써 보면서 확인하고 싶은 건 세 가지였어요. API 키 없이 어디까지 되는지, 훅이 무엇을 기록하고 무엇을 가리는지, 그리고 이 맥에서 무엇이 밖으로 나가는지요. 제 실제 세션은 하나도 넣지 않았어요. 도구에 들어 있는 데모 명령과 제가 만든 합성 세션만 썼어요.

## 에이전트 옆에 붙는 기억 서버

흐름은 이래요. 에이전트가 세션을 시작할 때, 프롬프트를 받을 때, 도구를 쓸 때, 답을 끝낼 때마다 훅이 그 내용을 로컬 서버의 `/agentmemory/observe`로 보내요. 서버는 받은 기록을 관찰(observation) 하나로 저장해 BM25 키워드 인덱스에 넣어요. 관찰에 나온 파일과 개념은 지식 그래프의 노드가 되고요. 에이전트는 MCP 도구로 이 기록을 검색하거나 오래 남길 기억(memory)을 저장하고 사람은 웹 뷰어로 봐요.

서버가 Node 프로그램 하나로 끝나지는 않아요. iii라는 Rust 엔진이 워커 프로세스 셋을 띄워 묶는 구조거든요. 파일에 키-값을 저장하는 state 워커, REST를 받는 http 워커, 그리고 agentmemory 본체인 Node 워커예요. 이번에 띄운 포트를 정리하면 아래와 같아요. 셋 다 127.0.0.1에만 열렸어요.

| 포트 | 프로세스 | 하는 일 | 기본 포트 |
| --- | --- | --- | --- |
| 5670 | http 워커 | REST API, MCP(Streamable HTTP), 뷰어 실시간 이벤트(SSE) | 3111 |
| 5671 | iii 엔진 | 워커끼리 쓰는 내부 웹소켓 | 49134 |
| 5672 | Node 워커 | 웹 뷰어 | 3113 |

"키 없는 모드"는 LLM 제공자를 고르지 않은 상태를 말해요. 이때는 관찰을 LLM으로 요약하거나 압축하지 않아요. 기억을 통합(consolidation)하지도, 그래프에 넣을 개념을 뽑지도 않고 검색은 BM25만 써요. README에 따르면 `EMBEDDING_PROVIDER=local`로 내 맥에서 도는 작은 임베딩 모델을 켜서 의미 검색을 할 수도 있는데, 이번에는 키 없는 기본값만 봤어요.

*[그림] 뷰어의 개요 탭이에요. 데모 세션 3개와 합성 세션 3개를 넣은 뒤의 모습이고, 오른쪽 위 "6 FEATURES OFF"는 꺼져 있는 기능이 몇 개인지 보여 줘요.*

써 본 버전은 2026-11-28에 배포된 npm 0.9.34이고 클론은 그 뒤 커밋인 da093fa예요. 라이선스는 Apache-2.0이고 스타는 30,706개예요. README는 100KB, CHANGELOG는 251KB이고 README 번역본도 32개 언어로 나와 있어요.

## 직접 써 봤어요

메모리 48GB인 Apple M5 Pro 맥과 Node 22.23.3에서 해 봤어요. 명령은 모두 래퍼로 돌렸는데, 이 래퍼가 깨끗한 환경(`env -i`)과 작업 폴더 안의 가짜 HOME으로 감싸 줘요. 의존성부터 열어 본 뒤 서버를 띄우고 데모와 합성 세션으로 저장·검색·그래프·리플레이를 살폈어요. 그다음 MCP 도구 목록과 Claude Code 연결 설정을 확인했고 마지막으로 서버가 꺼졌을 때 훅이 어떻게 되는지, 밖으로 나간 연결은 무엇인지 봤어요. 실행 결과는 실제 출력에서 필요한 부분만 옮겼어요. 줄인 곳은 …로 표시했고요.

### 설치 전에 의존성부터 열어 보기

README에 적힌 설치는 `npx -y @agentmemory/agentmemory@latest` 한 줄이에요. 다만 npx는 설치 스크립트를 그대로 돌리거든요. 먼저 작업 폴더 안에 같은 버전을 스크립트를 끈 채로 받아서, 설치 때 어떤 패키지가 무엇을 실행하는지 봤어요. 패키지 190개를 받는 데 12초가 걸렸고 `node_modules`는 975MB였어요.

```
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34
npm query ':attr(scripts, [postinstall])'
du -sh node_modules/*
```

*실행 결과*

```
added 190 packages in 12s
…
onnxruntime-node@1.30.0 {"postinstall":"node ./script/install", …}
protobufjs@7.6.6 {"postinstall":"node scripts/postinstall"}
…
975M	node_modules
384M	node_modules/@anthropic-ai/claude-agent-sdk-darwin-arm64
287M	node_modules/onnxruntime-node
140M	node_modules/onnxruntime-web
```

agentmemory 자체에는 설치 스크립트가 없어요. 설치 때 도는 건 두 개였는데, 그중 onnxruntime-node는 플랫폼별로 추가 바이너리를 받아요. 목록을 보니 받을 게 있는 건 리눅스 x64(CUDA)뿐이었고 맥 arm64는 비어 있더라고요. 나머지 protobufjs는 버전 경고만 찍어서 그대로 npx로 진행했어요.

크기의 40%는 384MB짜리 Claude Agent SDK 맥용 패키지가 차지해요. 안에는 `claude`라는 실행 파일 하나가 들어 있어요. README에 따르면 `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켰을 때 Claude 구독으로 요약을 돌리는 대체 경로에 쓰이는데, 기본은 꺼져 있고 이번에도 켜지 않았어요. onnxruntime 두 개는 로컬 임베딩에 쓰는 선택 의존성이고요.

### 가짜 HOME과 포트를 고정한 실행 래퍼

agentmemory는 홈 폴더에 세 가지를 써요. 설정은 `~/.agentmemory/.env`, 서버 비밀값은 `~/.agentmemory/secret`, 엔진 바이너리는 `~/.agentmemory/bin`이에요. 맥에서는 데이터도 `~/Library/Application Support/agentmemory`에 둬요. 이걸 모두 작업 폴더로 돌리려고 아래 래퍼로 실행했어요. 사설 루트 인증서 변수 `NODE_EXTRA_CA_CERTS`는 npm이 쓸 수 있게 넘겨 줬고요.

```
# scripts/am.sh (경로는 줄여 적었어요)
W=~/Desktop/Dev/OSS/work/agentmemory
exec env -i HOME="$W/home" PATH="<node bin>:/usr/bin:/bin:/usr/sbin:/sbin" \
  NODE_EXTRA_CA_CERTS="<사설 루트 인증서 경로>" \
  III_TELEMETRY_ENABLED=false DO_NOT_TRACK=1 \
  III_REST_PORT=5670 III_ENGINE_PORT=5671 III_VIEWER_PORT=5672 AGENTMEMORY_METRICS_PORT=5673 \
  AGENTMEMORY_URL=http://localhost:5670 AGENTMEMORY_DATA_DIR="$W/data" \
  AGENTMEMORY_WORKER_BIN_DIR="$W/workers" \
  npx -y @agentmemory/agentmemory@0.9.34 "$@"
```

포트는 하나하나 다 지정했어요. `--port 5670`만 주면 뷰어는 5672로 따라오는데, 엔진은 5670+46023=51693, 메트릭은 5670+6353=12023으로 계산돼서 배정받은 범위를 벗어나거든요. 래퍼 마지막 줄의 `AGENTMEMORY_WORKER_BIN_DIR`는 바로 다음 단계에서 막히고 나서 넣었어요.

터미널이 아닌 곳에서 실행하면 붙일 에이전트와 LLM 제공자를 고르는 첫 실행 마법사도, 전역 설치 제안도 건너뛰어요. 그러면 에이전트 없음·제공자 없음 상태로 시작해요. 소스에서 확인한 동작인데, 생성된 `preferences.json`에도 `"lastAgents": []`, `"lastProvider": null`로 남아 있었어요.

### 엔진은 받았는데 워커 레지스트리에서 막힌 첫 기동

```
./scripts/am.sh --verbose
```

*실행 결과*

```
●  Non-interactive environment detected — auto-installing iii-engine.
◇  Installing iii-engine v0.25.1 (pinned) ✓
◇  Compose daemon started (pid 88799)
…
│  ✓ Engine Ready · iii 0.25.1 (2.1s)
│  → Downloads Checking (0ms)
│  ✗ Downloads Failed (2.0s)
│  error[REGISTRY_UNREACHABLE]: container 'state': cannot reach the registry
│  at https://api.workers.iii.dev: error sending request for url
│  (https://api.workers.iii.dev/resolve)
…
■  Worker registry unavailable while resolving state/http; retry later or set AGENTMEMORY_WORKER_BIN_DIR.
```

엔진 설치까지는 순조로웠어요. CLI가 GitHub 릴리스에서 iii 엔진 tar.gz를 curl로 받아 코드에 고정해 둔 SHA-256과 맞춰 본 뒤, 가짜 HOME 안에 27MB짜리 `.agentmemory/bin/iii`로 풀었어요. 소스에는 원격 설치 스크립트 `install.iii.dev` 주소도 있는데, 수동 설치 안내 문구에만 나올 뿐 실행되지는 않아요.

막힌 건 그다음이었어요. 엔진은 state·http 워커를 iii의 워커 레지스트리 `api.workers.iii.dev`에서 받아 오는데, 제가 돌린 곳은 사설 루트 인증서로 HTTPS를 다시 서명하는 네트워크(TLS 검사 프록시)였거든요. Rust로 짠 엔진은 그 인증서를 믿지 않았어요. 같은 주소에 curl로는 잘 붙었고 openssl로 본 인증서 발급자도 그 사설 루트 인증서였어요. Node라면 `NODE_EXTRA_CA_CERTS`로 풀리지만 엔진에는 해당이 없어요. 게다가 CLI는 엔진 데몬을 띄울 때 HOME, PATH 등 몇 개만 남기고 환경변수를 지워요. 엔진 바이너리 안에 `SSL_CERT_FILE` 문자열이 있길래 이 변수를 넣고 엔진을 실행하는 래퍼도 짜 봤는데, 같은 오류가 났어요.

그래서 오류 메시지가 알려 준 대로 `AGENTMEMORY_WORKER_BIN_DIR`를 썼어요. 레지스트리의 `/resolve` API를 curl로 불러 맥 arm64용 바이너리 주소와 SHA-256을 받은 다음, 파일을 내려받아 해시를 맞추고 작업 폴더에 풀었어요. 엔진이 받았을 파일과 같은 걸 전송 경로만 바꿔 받은 셈이죠.

```
curl -sS -X POST https://api.workers.iii.dev/resolve -H 'content-type: application/json' \
  -d '{"worker":"state","version":"0.22.22"}'     # http는 0.22.8, 버전은 CLI 소스에 고정돼 있어요
curl -sSL -o dl/state.bin https://api.workers.iii.dev/download/state/0.22.22/aarch64-apple-darwin
echo "284a31ea…  dl/state.bin" | shasum -a 256 -c -
tar -xzf dl/state.bin -C workers
```

*실행 결과*

```
state 200 4430660B https://cdn.iii.cloud/workers/state/0.22.22/state-aarch64-apple-darwin.tar.gz
state.bin: OK
http 200 4319296B https://cdn.iii.cloud/workers/http/0.22.8/http-aarch64-apple-darwin.tar.gz
http.bin: OK
```

이 변수를 넣고 다시 띄우자 4초 만에 `/agentmemory/livez`가 응답했어요. CLI는 실행하자마자 끝나지만 엔진과 워커는 뒤에서 계속 돌아요. 열린 포트는 모두 127.0.0.1이었고 메트릭 포트 5673은 아예 열리지 않았어요.

*실행 결과*

```
◇  agentmemory v0.9.34 ───────────────╮
│  REST API     http://localhost:5670  │
│  Viewer       http://localhost:5672  │
│  Engine       ws://localhost:5671    │
…
$ lsof -nP -iTCP -sTCP:LISTEN (해당 프로세스만)
iii     97667  TCP 127.0.0.1:5671 (LISTEN)
http    97831  TCP 127.0.0.1:5670 (LISTEN)
node    97885  TCP 127.0.0.1:5672 (LISTEN)
```

### demo 명령으로 저장과 검색 확인하기

README가 첫 확인으로 권하는 명령이에요. JWT 인증, N+1 쿼리 수정, 요청 제한을 다룬 샘플 세션 3개를 넣고 검색을 세 번 돌리는데, 1초 안에 끝났어요.

```
./scripts/am.sh demo
```

*실행 결과*

```
◇  Seeded 6 observations across 3 sessions
◇  Demo observations are searchable (0.0 s)
…
│  Search results:
│    "jwt auth middleware"
│      → 3 hit(s), top: Write
│    "database performance optimization"
│      → 0 hit(s), top: (no results)
│    "rate limiting"
│      → 1 hit(s), top: Write
│  Note: "database performance optimization" found nothing —
│  set EMBEDDING_PROVIDER=local for on-device semantic recall, …
```

키워드가 겹치는 두 질의는 결과가 나왔지만 뜻으로만 이어지는 "database performance optimization"은 0건이었어요. "키 없는 설치에서는 0건일 수 있다"고 README가 미리 적어 둔 그대로죠. 데모가 실패를 성공처럼 꾸미지 않고 벡터를 켜라고 안내해 주는 점은 좋았어요.

### Claude Code 훅 이벤트를 합성 세션으로 흉내 내기

실제 에이전트는 붙이지 않았어요. 대신 Claude Code가 훅을 부를 때처럼 이벤트 JSON을 플러그인 훅 스크립트(`plugin/scripts/*.mjs`)의 stdin에 넣어서 훅이 무엇을 보내는지 봤어요. 세션은 주문 목록 화면 이관, 배포 뒤 로그인 풀림, 목록 그리드 스크롤 성능까지 세 개예요. 두 번째 세션 프롬프트에는 `<private>` 태그를 넣었고 도구 출력에는 가짜 Bearer 토큰과 가짜 API 키를 심었어요. 세션 종료 훅은 `transcript_path`로 대화 기록 파일을 읽는데, 이 값은 아예 주지 않았어요.

```
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>
```

*실행 결과*

```
# session 2: 로그인 세션 끊김
SessionStart            exit=0 60ms
UserPromptSubmit        exit=0 66ms
PreToolUse       Grep   exit=0 22ms
PostToolUse      Grep   exit=0 63ms
PreToolUse       Edit   exit=0 22ms
PostToolUse      Edit   exit=0 61ms
PostToolUse      Bash   exit=0 61ms
Stop                    exit=0 81ms
SessionEnd              exit=0 32ms
```

훅은 하나에 22~81ms가 걸렸고 모두 exit 0으로 끝났어요. 저장된 관찰을 REST로 꺼내 보면 가리기가 저장하기 전에 일어났다는 걸 알 수 있어요.

```
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
```

*실행 결과*

```
prompt_submit  "narrative": "배포 후에 로그인이 자꾸 풀린대. 원인 찾아줘. [REDACTED]"
…
Bash           "narrative": "{\"command\":\"curl -I https://api.example.test/login\"} | HTTP/2 200\n
               set-cookie: sid=abc; SameSite=None; Secure\nAuthorization: [REDACTED_SECRET]\n
               ANTHROPIC_[REDACTED_SECRET]"
…
"concepts": [], "facts": [], "confidence": 0.3
```

*[그림] 같은 관찰을 세션 탭에서 본 화면이에요. DIRECTORY 칸의 절대 경로에는 사용자 이름이 들어 있어서 캡처할 때 회색 상자로 가렸어요.*

`<private>` 안쪽은 `[REDACTED]`로 바뀌었어요. Bearer 토큰과 `sk-ant-`로 시작하는 키는 `[REDACTED_SECRET]`가 됐고요. 다만 패턴으로 찾는 방식이라 `sid=abc`처럼 짧은 값은 그대로 남아요. 키 없는 모드여서 `concepts`와 `facts`는 비어 있어요. git 저장소가 아니다 보니 프로젝트 이름은 폴더 이름인 `sample-fe-app`이 됐어요. 작업 폴더의 절대 경로도 세션마다 같이 저장돼요.

### BM25로 찾으면 한국어는 단어 앞부분만 맞아도 걸려요

검색 API는 두 가지예요. MCP의 `memory_recall`에 해당하는 `/agentmemory/search`는 본문까지 돌려줘요. MCP의 `memory_smart_search`에 해당하는 `/agentmemory/smart-search`는 제목과 ID만 먼저 준 뒤 필요한 것만 `expandIds`로 다시 받는 방식이고요. 같은 질의를 양쪽에 돌려 보니 건수와 순위는 모든 질의에서 같았고 한 번에 1~39ms가 걸렸어요.

```
python3 -I scripts/search_compare.py <secret 파일> "날짜 표기" "날짜 표기가" "로그인" …
```

| 질의 | 결과 | 1위로 나온 관찰 |
| --- | --- | --- |
| 날짜 표기 | 2건 | 세션 1 프롬프트("as-is와 날짜 표기가 같아야 해") |
| 날짜 표기가 | 2건 | 같음 |
| 로그인 | 1건 | 세션 2 프롬프트("로그인이 자꾸 풀린대") |
| 로그인이 자꾸 풀리는 문제 | 1건 | 같음 |
| 로그아웃 반복 | 0건 |  |
| logout loop | 1건 | 세션 2 Edit 출력("Fixes the logout loop after deploy") |
| 스크롤 끊김 | 2건 | 세션 3 답변("스크롤이 부드러워졌어요"), 프롬프트 |
| 가상화 / virtualization | 1건 / 1건 | 세션 3 답변 / 세션 3 Edit 출력 |
| database performance optimization | 1건 | 세션 3 Bash(`npm run perf:grid`) |

"로그인"으로 "로그인이"를, "스크롤"로 "스크롤이"를 찾을 수 있었던 이유는 소스를 보면 나와요. 한글은 띄어쓰기 단위로 토큰을 나누는데, 질의어로 시작하는 색인 단어에도 점수를 절반쯤 줘요. 게다가 질의어 중 하나만 맞아도 결과에 들어가요. 그래서 조사가 붙은 한국어도 꽤 찾아내지만 같은 뜻을 다른 단어로 물은 "로그아웃 반복"은 0건이었어요. 영어 "logout loop"는 도구 출력에 그 단어가 그대로 있어서 찾았고요. 이번에 "database performance optimization"이 1건 나온 건 동의어 목록에서 `perf`와 `performance`가 묶여 있기 때문이에요. 데모 프로젝트에는 이 단어가 없으니 데모에서는 0건이었죠.

점수는 1.00, 0.98, 0.97처럼 나와요. 다만 순위를 바탕으로 바꾼 값(RRF)이라 크기만 보고 관련도를 비교하기는 어려워요. smart-search 응답은 아래처럼 짧아요.

*실행 결과*

```
{"lessons":[],"mode":"compact","results":[{"layer":"observation","obsId":"obs_mx4k2bn1_57bce9581a04",
"score":1,"sessionId":"synthetic-s2-login-cookie","timestamp":"…","title":"stop","type":"other"}, …]}
```

### 오래 남길 기억 저장하기

관찰이 세션의 기록이라면 기억은 에이전트가 "이건 남겨 두자" 하고 저장하는 규칙이나 결정이에요. MCP의 `memory_save`와 같은 REST 경로로 이관 규칙 두 개를 저장했는데, 두 번째는 일부러 첫 번째와 비슷하게 썼어요.

```
scripts/api.sh POST /agentmemory/remember '{"content":"주문 목록처럼 이관하는 목록 화면은 as-is와 같은
  yyyy.MM.dd 날짜 표기를 쓴다. …","type":"pattern","concepts":["date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx"],"project":"sample-fe-app"}'
```

*실행 결과*

```
{"memory":{"concepts":["date-format","legacy-migration"], … ,"id":"mem_mx4k3ibv_920604203ad0",
"isLatest":true,"origin":{"capturedAt":"…","channel":"agent"},"project":"sample-fe-app", …
"strength":7,"supersedes":[], … ,"version":1},"success":true}
```

다시 "날짜 표기"로 찾으니 저장한 기억 두 개가 세션 프롬프트와 함께 1위와 3위에 올라왔어요. README에는 비슷한 내용을 저장하면 `similarTo` 힌트를 준다고 나와 있어요. 그런데 키 없는 모드에서 받은 이번 두 번째 저장 응답에는 이 힌트가 없더라고요.

*[그림] 기억 탭의 상세 패널이에요. 개념·파일·버전·출처가 보이고 MCP 호출과 curl 명령을 복사하는 버튼도 있어요.*

### 키 없이는 지식 그래프에 파일 노드만 생겨요

세션이 끝날 때마다 서버 로그에는 "Summarize skipped — no LLM provider configured"와 "Graph extraction complete {"nodes":2,"edges":0, …,"llm":false}"가 찍혔어요. 그런데 정작 그래프 통계를 불러 보니 비어 있었어요. 새로 만든 저장소인데도 그래프 인덱스가 "마이그레이션 필요" 상태였거든요. CLI가 알려 준 명령을 돌리고 나서야 풀렸어요.

```
./scripts/am.sh graph-index status
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh GET /agentmemory/graph/stats
```

*실행 결과*

```
Graph index: needs-migration
…
Graph index: ready
Job: eb65e1b2-…, processed 8 of 8
{"available":true,"coverage":"complete","edgesByType":{},"fromIndex":true,"nodesByType":{"file":8},
"totalEdges":0,"totalNodes":8, …}
```

노드 8개는 전부 파일이고 관계는 0개였어요. LLM 없이 도는 추출은 관찰 하나 안에 같이 나온 파일과 개념끼리만 잇거든요. 키 없는 모드에서는 개념이 비어 있는 데다 훅 관찰 하나에 파일이 하나뿐이라 이을 게 없죠.

LLM이 개념을 채웠을 때 어떤 모양이 되는지 보려고 같은 관찰 ID 셋에 개념을 손으로 채워 그래프 추출 API에 넣어 봤어요. 그러니 이 개념들은 LLM이 뽑은 게 아니라 제가 직접 쓴 값이에요.

```
scripts/api.sh POST /agentmemory/graph/extract '{"observations":[{"id":"obs_mx4k2b6k_…",
  "concepts":["AG Grid","date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx","src/legacy/orderList.jsp"], …}, …]}'
```

*실행 결과*

```
{"edgesAdded":17,"nodesAdded":10,"success":true}
{"available":true,"coverage":"complete","edgesByType":{"related_to":17},"fromIndex":true,
"nodesByType":{"concept":6,"file":9},"totalEdges":17,"totalNodes":15, …}
```

*[그림] 그래프 탭이에요. 육각형으로 그려진 개념은 손으로 넣은 값이고 아래 "NO RELATIONS YET"에 있는 파일 다섯 개는 데모 세션에서 키 없이 생긴 노드예요.*

"AG Grid"에서 한 단계를 펼치면 `OrderList.tsx`, `orderList.jsp`, `date-format`, `row virtualization`이 따라 나와요. 이관 화면과 성능 수정이 같은 그리드를 사이에 두고 엮이는 거죠. 그래프가 생긴 뒤로는 "AG Grid" 검색 점수가 1.02처럼 1을 넘었는데, 그래프 매칭 점수가 더해진 것으로 보여요.

### 세션 리플레이

저장된 세션은 시간 순서대로 다시 볼 수 있어요. API로 받으면 이벤트 목록이 오고 뷰어의 Replay 탭에서는 재생·일시정지·배속에 화살표 키로 한 단계씩 넘기는 것까지 돼요.

```
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"
```

*실행 결과*

```
5 events
  0   prompt       주문 목록 화면(orderList.jsp)을 React로 옮겨줘. as-is와 날짜 표기가 같아야 해.
  91  tool_result  Read
  179 tool_result  Write
  244 tool_result  Bash
  310 response     주문 목록 화면을 옮겼어요. 날짜는 as-is처럼 yyyy.MM.dd로 맞췄고, 그리드는 AG Grid로 바꿨어요.
```

*[그림] Replay 탭에서 세션 1의 세 번째 이벤트인 Write 결과로 넘긴 화면이에요.*

README를 보면 `import-jsonl`로 `~/.claude/projects`에 있는 지난 Claude Code 대화 기록을 가져와 리플레이하는 기능도 있어요. 이건 제 실제 기록을 읽게 되니까 실행하지 않았어요.

### MCP 서버의 도구 목록

stdio로 붙는 MCP 서버(`agentmemory mcp`)를 띄워서 initialize와 tools/list를 거쳐 `memory_recall` 호출까지 해 봤어요. 실행 중인 서버에 붙으면 전체 도구가, 서버가 없으면 7개짜리 로컬 대체 도구가 보인다고 README에 적혀 있어요.

```
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret 파일>
```

*실행 결과*

```
(stdio, 0.4s)
server: agentmemory 0.9.34 | protocol 2025-06-18
tools (48):
  memory_recall, memory_compress_file, memory_save, memory_file_history
  memory_patterns, memory_sessions, memory_smart_search, memory_vision_search
  memory_timeline, memory_profile, memory_export, memory_relations
  memory_commit_lookup, memory_commits, memory_claude_bridge_sync, memory_graph_query
  …
  memory_facet_query, memory_verify, memory_lesson_save, memory_lesson_recall
  memory_lesson_delete, memory_obsidian_export, memory_reflect, memory_insight_list
memory_recall(SameSite) -> {   "excluded_by_budget": 0, … "matched_count": 2, …
```

나온 도구는 48개였어요. README가 말하는 54개 중 슬롯 도구 6개는 `AGENTMEMORY_SLOTS=true`일 때만 보이거든요. HTTP 경로로 봐도 같은 48개였고 토큰 없이 부르면 `401 Unauthorized`가 돌아왔어요. 도구가 이렇게 많으면 에이전트 컨텍스트가 걱정될 수 있는데, README에 따르면 `AGENTMEMORY_TOOLS=core`로 핵심 9개만 내놓을 수도 있어요.

### Claude Code에는 이렇게 붙어요 (설치하지 않고 읽기만)

권장하는 길은 Claude Code 플러그인이에요. 서버를 따로 띄워 두고 플러그인을 설치하면 훅 12개와 스킬 17개, MCP 서버가 한꺼번에 등록돼요. 플러그인 없이 가면 `connect` 명령이 `~/.claude.json`에 MCP를, `~/.claude/settings.json`에 훅을 절대 경로로 합쳐 넣고요. 어느 쪽이든 전역 설정을 바꾸기 때문에 실행하지 않았어요.

```
# 이번에는 실행하지 않았어요
npx -y @agentmemory/agentmemory                    # 서버(별도 터미널)
/plugin marketplace add rohitg00/agentmemory       # Claude Code 안에서
/plugin install agentmemory
agentmemory connect claude-code --with-hooks       # 플러그인 없이 붙일 때
```

플러그인이 등록하는 훅은 `plugin/hooks/hooks.json`에 있어요. 읽어서 정리하면 이래요.

*실행 결과*

```
SessionStart        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-start.mjs
UserPromptSubmit    matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/prompt-submit.mjs
PreToolUse          matcher=Edit|Write|Read|Glob|Grep  node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-tool-use.mjs
PostToolUse         matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-use.mjs
PostToolUseFailure  matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-failure.mjs
PreCompact          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-compact.mjs
SubagentStart       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-start.mjs
SubagentStop        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-stop.mjs
Notification        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/notification.mjs
TaskCompleted       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/task-completed.mjs
Stop                matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/stop.mjs
SessionEnd          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-end.mjs  timeout=10

# plugin/.mcp.json
"agentmemory": { "command": "node", "args": ["${CLAUDE_PLUGIN_ROOT}/scripts/plugin-bridge.mjs"],
  "env": { "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_URL": "${user_config.agentmemory_url}",
           "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_SECRET": "${user_config.agentmemory_secret}" } }
```

도구 호출은 PostToolUse가 기록해요. agentmemory 자신의 `memory_*` 도구 등 몇 가지는 기본으로 빼고요. PreToolUse는 파일을 다루는 도구에만 걸려요. 플러그인 설정에는 서버 주소와 비밀값 두 칸이 있어요. README에 따르면 비워 두면 환경변수 `AGENTMEMORY_URL`로, 그것도 없으면 `http://localhost:3111`로 보내요. 비밀값은 로컬 서버의 것을 루프백 주소로만 보낸다고 해요. 훅이 지난 기억을 대화에 넣어 주는 기능(SessionStart의 `additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜져요. 기본은 기록만 하죠.

### 서버가 꺼져 있을 때 훅은 어떻게 되나

서버를 끈 채로 PostToolUse 훅에 합성 이벤트 하나를 넣어 봤더니 94ms 만에 exit 0으로 끝났어요. 서버가 없어도 에이전트를 붙잡지 않는 거죠. 그 대신 이벤트는 로컬 spool 파일에 쌓아 둬요.

*실행 결과*

```
$ (서버를 끈 상태) PostToolUse 훅에 합성 이벤트 하나
exit=0 94ms

$ ./scripts/am.sh capture
Local spool: 0 waiting, 0 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/data/capture-spool/local-5670.jsonl
…
$ (데이터 폴더 지정 없이, 훅과 같은 기본 위치를 보게) agentmemory capture
Local spool: 1 waiting, 556 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/home/Library/Application Support/agentmemory/capture-spool/local-5670.jsonl
…
$ (서버 재시작 뒤) agentmemory capture --drain
Drain skipped: nothing to send
Local spool: 0 waiting, 0 bytes
  totals: 1 spooled, 1 delivered, 0 duplicates, 0 dropped, 0 expired
s4 observations: 1 ['{"file_path":"src/pages/OrderList.tsx"} | Moved the search button back to the ri']
```

처음엔 spool이 0건으로 보였어요. 훅은 데이터 폴더 설정을 모르니 기본 위치인 `~/Library/Application Support/agentmemory`에 썼는데, 제 래퍼는 서버 데이터를 작업 폴더로 옮겨 놓았거든요. 데이터 폴더를 옮겨 쓴다면 에이전트 쪽 환경에도 같은 값을 줘야 해요. 서버를 다시 켜고 drain을 돌리자 첫 줄은 "nothing to send"였지만 통계는 1건 전달로 바뀌었어요. 그 관찰도 세션에 들어가 있었고요. 재시작은 3초 걸렸는데 세션 7개·관찰 21개·기억 2개·그래프 15개 노드가 그대로 남아 있었어요.

### 무엇이 밖으로 나갔나

작업 폴더 경로가 들어간 프로세스와, Node 워커를 포함한 엔진의 자식 프로세스가 바깥으로 맺는 TCP 연결을 0.3초마다 기록했어요. 표본을 뜨는 방식이라 아주 짧은 연결은 놓칠 수 있어요.

| 언제 | 프로세스 | 목적지 | 무엇 |
| --- | --- | --- | --- |
| npx를 실행할 때마다 | node(npx) | registry.npmjs.org | 패키지 정보와 tarball |
| 첫 기동 | curl | github.com, release-assets.githubusercontent.com | iii 엔진 v0.25.1 tar.gz(SHA-256 고정) |
| 기동할 때(기본 설정) | iii | api.workers.iii.dev | state·http 워커 받기. 이번엔 TLS에서 실패했고, 실제 파일은 cdn.iii.cloud에서 와요 |
| 서버가 도는 동안 | iii, state, http, Node 워커 | 없음 | 저장·검색·그래프·MCP·리플레이 내내 0건 |

세션 내용은 밖으로 나가지 않았어요. 워커 로그에도 "no session content leaves this machine for an LLM"이 찍히고요. 밖으로 나갈 수 있는 길은 전부 설정으로 켜야 열려요. `AGENTMEMORY_LLM_PROVIDER`와 키로 고르는 LLM 제공자, `EMBEDDING_PROVIDER`로 켜는 원격 임베딩, 로컬 임베딩이 처음 받는 모델, 그리고 Agent SDK 대체 경로예요. 531KB짜리 뷰어 HTML은 외부 파일을 불러오지 않아요. iii 엔진에는 "백그라운드 업데이트·보안 권고 확인을 끈다"는 `--no-update-check` 옵션이 있는데, agentmemory는 이 옵션을 주지 않아요. 다만 서버가 돈 9분 남짓 동안 엔진의 바깥 연결은 없었어요.

### qmd와는 어디가 다른가

둘 다 내 맥에서 도는 검색이고 MCP로 에이전트에 붙어요. 그런데 넣는 것과 쓰는 때가 달라요. qmd 쪽은 지난 글의 결과를 그대로 옮겼어요.

|  | qmd | agentmemory |
| --- | --- | --- |
| 무엇을 넣나 | 내가 가진 마크다운 폴더(회의록, 문서, README) | 에이전트 훅이 보내는 세션 기록, 에이전트가 저장한 기억 |
| 언제 쌓이나 | 컬렉션을 등록하고 색인할 때 | 에이전트가 일하는 동안 자동으로 |
| 검색 | BM25·벡터·하이브리드, 로컬 모델 3개(약 2.1GB) | 키 없이 BM25(+그래프), 벡터는 선택 |
| 실행 형태 | CLI, MCP stdio·HTTP | 상주 서버(엔진 + 워커 3개), REST, MCP, 뷰어 |
| MCP 도구 | 5개 | 48개 |
| 밖으로 나간 것 | 처음 한 번 모델 다운로드(HuggingFace) | npm, GitHub(엔진), iii 워커 레지스트리 |

화면 명세나 회의록처럼 이미 글로 남긴 지식에는 qmd가 맞아요. 문서로 남지 않은 작업의 흔적과 여러 에이전트가 같이 봐야 하는 결정은 agentmemory 쪽이고요. qmd 글에서 "에이전트 작업 메모를 다시 색인해 기억 저장소로 쓴다"는 아이디어를 적었는데, agentmemory는 그 일을 훅으로 알아서 해 줘요. 대신 설치가 무겁고 서버를 계속 띄워 둬야 하죠.

## 써 보니

### 좋았던 점

- 키 없이도 저장과 검색, 리플레이가 바로 됐어요. 검색은 한 번에 1~39ms면 끝났고요.
- 훅이 가벼워요. 한 번에 100ms 안쪽으로 끝나고 서버가 꺼져 있어도 에이전트를 붙잡지 않아요. 그동안 이벤트는 spool에 쌓았다가 나중에 보내요.
- `<private>` 블록과 Bearer 토큰, API 키처럼 생긴 값은 저장하기 전에 가려요.
- 포트는 모두 127.0.0.1에만 열리고 REST와 MCP는 토큰 없이 부르면 401로 막혀요.
- 뷰어가 꼼꼼해요. 세션별 관찰부터 기억의 출처와 버전, MCP 호출·curl 복사, 리플레이까지 한 화면에서 다 볼 수 있어요.

### 아쉬웠던 점

- 설치가 무거워요. 의존성만 975MB인데 그 안에 384MB짜리 Claude Agent SDK 실행 파일이 들어 있어요. 엔진과 워커는 GitHub와 iii 레지스트리에서 따로 받고요. TLS 검사 프록시가 있는 네트워크에서는 워커 레지스트리에 붙지 못해서 직접 받아 넣어야 했어요.
- 키 없는 모드에서는 지식 그래프에 파일 노드만 생기고 관계가 없어요. 새 저장소인데도 그래프 인덱스 마이그레이션을 직접 돌리고 나서야 통계가 보였어요.
- 한국어는 같은 단어가 있어야 찾아요. "로그아웃 반복"처럼 바꿔 말하면 0건이었어요. 벡터를 켜면 나아질지는 확인하지 못했고요.
- 점수가 순위에서 나온 값이라 몇 점부터 믿어야 할지 정하기가 어려워요.
- 데이터 폴더를 옮기면 훅이 쓰는 spool 위치와 어긋나요.

> **주의: 주의: 같은 맥 안에서는 뷰어 포트로 기억 전체를 읽을 수 있어요**
>
> REST는 토큰이 있어야 하지만 뷰어 서버(5672)는 사정이 달라요. 루프백에 열려 있을 때는 토큰 없이 받은 요청에도 서버 비밀값을 붙여 REST로 넘기거든요. 그래서 같은 맥의 프로세스라면 `curl http://localhost:5672/agentmemory/sessions` 한 줄로 세션 전체가 나왔어요. 다른 Host 헤더는 403(forbidden host)으로, 다른 출처에서 온 POST는 403(origin not allowed)으로 막히긴 했어요. 저장된 기록에는 작업 폴더 절대 경로와 프롬프트, 도구 출력이 들어가요. 비밀값 가리기도 패턴 방식이라 짧은 값은 남고요. 응답의 `Access-Control-Allow-Origin`은 포트를 바꿨는데도 `http://localhost:3111`로 나왔어요. 하나 더 있어요. `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜면 Claude 구독으로 요약 세션을 띄우는 경로가 열리니 켜기 전에 README를 확인하세요.

## 어디에 써먹을 수 있을까

### 현대화 규칙을 세션과 에이전트 사이에 이어 가기

이건 합성 세션으로 해 봤어요. "날짜 표기"로 찾으면 이관 규칙을 저장한 기억과 그 규칙이 나온 세션 프롬프트가 함께 나왔어요. 여기서부터는 아이디어예요. Claude Code와 Codex를 같은 서버에 붙여 두면 한쪽 세션에서 정한 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 다른 쪽 에이전트가 `memory_recall`로 꺼내 쓸 수 있어요. 규칙은 `memory_save`로 명시적으로 저장해 두는 편이 찾기 쉬웠어요.

### 장애·버그 수정 이력 찾기

이것도 합성 세션으로 해 봤어요. `SameSite`나 "logout loop"처럼 수정하면서 나온 단어로 찾으니 그때 고친 파일과 명령 출력이 바로 나오더라고요. 아이디어를 덧붙이면 에러 메시지나 설정 키, 화면 ID처럼 정확한 문자열로 지난 수정을 찾는 용도에 잘 맞아요. 키 없는 BM25가 가장 잘하는 일이니까요.

### 에이전트 작업을 리플레이로 검토하기

리플레이 화면까지는 해 봤어요. 여기부터는 아이디어인데, to-be 화면 작업을 리뷰할 때 에이전트가 어떤 파일을 읽고 무엇을 바꾸고 어떤 테스트를 돌렸는지 순서대로 다시 보는 데 쓸 수 있어요. diff만 볼 때보다 왜 그렇게 바꿨는지 따라가기가 쉬워요.

### qmd와 나눠 쓰기

이건 아이디어예요. 화면 명세와 회의록은 qmd 컬렉션에, 에이전트 세션 기록은 agentmemory에 두고 둘 다 MCP로 붙여 보면 어떨까요? 그러면 에이전트가 "문서에는 뭐라고 되어 있고 지난번에 실제로 어떻게 했는지"를 같이 볼 수 있어요.

## 마치며

agentmemory는 "지난번에 에이전트랑 이거 정했는데" 싶은 걸 다시 꺼내는 데 잘 맞는 도구였어요. 키 없이도 훅 기록, 키워드 검색, 리플레이, MCP가 다 됐어요. 그러는 동안 세션 내용은 맥 밖으로 나가지 않았고요. 다만 그래프나 요약처럼 "기억을 정리하는" 기능은 LLM을 붙여야 제대로 돌아가요. 설치가 무겁고 엔진·워커를 따로 받아야 하니까 TLS 검사 프록시가 있는 네트워크라면 그 부분부터 확인해 보세요.

에이전트와 일하는 시간이 길고 같은 설명을 자꾸 되풀이하고 있다면 한번 써 볼 만해요. 데모로 저장과 검색부터 확인한 다음에 플러그인을 붙이면 돼요.

```
npx -y @agentmemory/agentmemory            # 서버 시작. 첫 실행 때 iii 엔진과 워커를 받아요
npx -y @agentmemory/agentmemory demo       # 샘플 세션 3개로 저장·검색 확인
# 뷰어: http://localhost:3113
# TLS 검사 프록시 때문에 워커 레지스트리에 못 붙으면: AGENTMEMORY_WORKER_BIN_DIR=<state·http 바이너리 폴더>
# Claude Code에 붙일 때: /plugin marketplace add rohitg00/agentmemory → /plugin install agentmemory
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, 캡처용 uv + Playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | 의존성 확인용 설치 12초(190 packages, 975MB). npx는 같은 캐시를 써서 `--help`가 4.4초. 첫 기동은 엔진 설치까지 됐지만 워커 레지스트리에서 실패. 워커를 직접 받은 뒤 기동 4초, 재시작 3초, 종료 1.4초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 30,706 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agentmemory` (78MB, da093fa) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/agentmemory` 전체 1.4GB. 가짜 HOME의 npm 캐시 1.4GB(npx 설치본 975MB 포함), 엔진 `home/.agentmemory/bin/iii` 27MB, 워커 `workers/` 31MB(tar.gz 포함), 서버 데이터 `data/` 2.8MB(`state_store.db` 580KB), 훅 spool `home/Library/Application Support/agentmemory/capture-spool` |
| 폴더 밖에 남은 것 | `~/.cache/uv`와 `~/Library/Caches/ms-playwright`(캡처용). npm 캐시와 agentmemory 설정·비밀값·엔진·데이터는 모두 가짜 HOME과 작업 폴더 안이에요. `~/.agentmemory`, `~/Library/Application Support/agentmemory`는 생기지 않았고 `~/.claude`는 건드리지 않았어요 |
| 떠 있는 프로세스 | 없음. `agentmemory stop`으로 엔진·워커를 끄고 `lsof -iTCP:5670-5679`가 비었음을 확인. 연결 기록 스크립트도 PID로 종료 |

```
# 0. 클론과 메타데이터
git clone --depth 1 https://github.com/rohitg00/agentmemory.git ~/Desktop/Dev/OSS/repos/agentmemory   # da093fa
gh api repos/rohitg00/agentmemory                     # ★ 30706, Apache-2.0
npm view @agentmemory/agentmemory dist-tags scripts   # latest 0.9.34, install 스크립트 없음

# 1. 의존성 확인 (작업 폴더 inspect/, 확인 뒤 지움)
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34   # 12초, 190 packages
npm query ':attr(scripts, [postinstall])'             # onnxruntime-node, protobufjs

# 2. 실행 (모두 scripts/am.sh: env -i, 가짜 HOME, 데이터·포트 고정)
./scripts/am.sh --help
./scripts/am.sh --verbose                             # 엔진 설치 OK, REGISTRY_UNREACHABLE
curl -X POST https://api.workers.iii.dev/resolve …    # state 0.22.22, http 0.22.8 URL과 SHA-256
curl -L -o dl/state.bin …; shasum -a 256 -c; tar -xzf …   # http도 같게
./scripts/am.sh --verbose                             # AGENTMEMORY_WORKER_BIN_DIR, 4초 만에 livez
./scripts/am.sh status
./scripts/am.sh demo

# 3. 합성 세션과 검색
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>   # 세션 3개, 훅 27번
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
python3 -I scripts/search_compare.py <secret> "날짜 표기" "날짜 표기가" "로그인" "로그인이 자꾸 풀리는 문제" \
  "로그아웃 반복" "logout loop" "스크롤 끊김" "스크롤이" "가상화" "virtualization" "database performance optimization"
scripts/api.sh POST /agentmemory/remember '{…}'       # 기억 2개
python3 -I scripts/search_compare.py <secret> "날짜 표기" "yyyy.MM.dd"

# 4. 그래프·리플레이
scripts/api.sh GET /agentmemory/graph/stats           # available:false (needs-migration)
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh POST /agentmemory/graph/extract '{…}'  # 개념을 손으로 채운 관찰 3개
scripts/api.sh POST /agentmemory/graph/query '{"startNodeId":"<AG Grid>","maxDepth":1}'
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"

# 5. MCP와 접근 확인
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret>
curl -i -X POST http://localhost:5670/agentmemory/mcp …      # 401
curl http://localhost:5672/agentmemory/sessions              # 200 (토큰 없이)
curl -H 'Host: evil.example:5672' http://127.0.0.1:5672/…    # 403 forbidden host
curl -X POST -H 'Origin: https://evil.example' …/remember    # 403 origin not allowed

# 6. 캡처 (headless, 라이트 테마, 사용자 경로는 가림)
uv run --quiet --with playwright==1.63.0 python -I scripts/shots.py shots

# 7. 서버를 끈 상태의 훅과 spool
./scripts/am.sh stop
echo '{…PostToolUse…}' | node plugin/scripts/post-tool-use.mjs   # exit 0, 94ms
./scripts/am.sh capture; ./scripts/am-nodatadir.sh capture
./scripts/am.sh; ./scripts/am-nodatadir.sh capture --drain       # 1 delivered
./scripts/am.sh status; ./scripts/am.sh stop
# 연결 기록: scripts/netwatch.sh (lsof 0.3초 표본) → logs/35-net-summary.txt
# 로그 원본: ~/Desktop/Dev/OSS/work/agentmemory/logs/*.txt
```
