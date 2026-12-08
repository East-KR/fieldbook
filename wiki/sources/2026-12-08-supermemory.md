---
name: 2026-12-08-supermemory
description: "원문 글: supermemory 로컬 서버는 어디까지 로컬일까. 문서와 대화를 넣으면 LLM 에이전트가 기억 문장으로 나누고 버전과 관계까지 붙여 주는 메모리 API예요. 셀프 호스팅 바이너리 하나로 같은 API를 맥에서 띄울 수 있어요"
metadata:
  type: "article"
  title: "supermemory 로컬 서버는 어디까지 로컬일까"
  date: "2026-12-08"
  repo: "supermemoryai/supermemory"
  tags: ["AI", "에이전트 메모리", "셀프호스팅", "로컬 LLM", "개인정보"]
  reading_minutes: 20
  byline: "github.com/supermemoryai/supermemory 읽는 데 20분 supermemory-server 0.0.9 · 클론 f808c98"
  human_page: "../../site/2026-12-08-supermemory.html"
---

# supermemory 로컬 서버는 어디까지 로컬일까

문서와 대화를 넣으면 LLM 에이전트가 기억 문장으로 나누고 버전과 관계까지 붙여 주는 메모리 API예요. 셀프 호스팅 바이너리 하나로 같은 API를 맥에서 띄울 수 있어요

## 요약

문서와 대화를 넣으면 LLM 에이전트가 기억 문장으로 나누고 버전과 관계까지 붙여 주는 메모리 API예요. 셀프 호스팅 바이너리 하나로 같은 API를 맥에서 띄울 수 있어요.

**판정: 조건부로 추천해요** 텍스트 기억은 인터넷 없이 Ollama만으로 돌았고 검색도 빨랐어요. 다만 버전·관계·중복 거르기는 붙이는 LLM이 해내서 8B 모델로는 거의 돌지 않았고, 서버 코드는 비공개예요. 직접 돌려 본 결과고, 클라우드와 MCP는 문서와 코드로만 봤어요.

### 어떻게 동작하나요

1. **넣기**: `POST /ns/{ns}/document`가 12~40ms 만에 `queued`로 답해요
2. **조각 색인**: 약 1초 뒤 `done`. 원문 조각은 이때부터 검색돼요
3. **기억 에이전트**: 1분마다 도는 크론이 LLM에 도구 7개를 주고 기억을 만들고 이어요
4. **꺼내기**: hybrid 검색은 기억과 조각을 섞어 주고, 프로필은 LLM 없이 모아요

### "on your machine, fully offline"을 확인하러

기억 벤치마크 글에서 supermemory는 README의 "세 벤치마크 1위"와 다른 측정이 엇갈리던 이름이었어요. 점수는 이 맥에서 다시 잴 수 없지만, README의 다른 문장은 확인할 수 있었어요. 바이너리 하나로 내 맥에서, Ollama만 있으면 인터넷 없이 돈다는 말이요. 그래서 키도 클라우드 가입도 없이 셀프 호스팅 서버 0.0.9를 돌리고, mem0 글의 대화와 질의를 그대로 넣어 나란히 놓았어요.

먼저 짚을 점이 있어요. GitHub 저장소는 MIT지만 웹 앱, MCP 서버, SDK 래퍼, 스킬, 문서만 들어 있어요. 기억을 만들고 찾는 서버는 릴리스의 270MB짜리 바이너리로만 나오고, manifest에는 소스가 비공개라고 적혀 있어요. 무료 범위는 문서 1만 개까지고요.

*[그림] 바이너리를 돌려 보고 저장소와 문서를 읽어 그린 구성이에요. 주황 테두리는 밖으로 나갈 수 있는 연결이에요.*

### 넣는 건 1초, 기억은 몇 분 뒤에 생겨요

서버는 처음 3.0초, 다시 켤 때 1.8초 만에 떴어요. 데이터 디렉터리에는 Rivet 워크플로 엔진과 WASM Postgres인 PGlite가 풀리고, 저장소 전체는 암호화된 스냅숏 파일 하나로 남아요. 문서를 넣으면 곧바로 `queued`, 1초쯤 뒤 `done`이 되는데 이때 기억은 아직 0개예요. 기억은 1분마다 도는 크론이 문서를 집어 가야 생겨요.

기억 에이전트의 지시문은 "More memories is better than fewer"로 시작해요. 날짜는 짐작하지 말라고 하면서도 API로 넣은 문서에는 날짜가 없고, 예시는 모두 2023년이었어요. `qwen3:8b`로는 문서 하나에 LLM이 3~7번 불렸고, 대화 8개가 기억이 되기까지 10분 남짓 걸렸어요. 호출 26번에 입력 7만 8천 토큰쯤이라, `add`마다 LLM을 한 번 부르는 mem0와 토큰은 비슷한데 호출과 시간은 훨씬 많았어요.

*[그림] 맥에서 0.0.9로 잰 값이에요(1~3회). 기억 에이전트 시간은 qwen3:8b 기준이에요.*

*[그림] 로컬 서버가 127.0.0.1에서 보여 주는 Memory 탭이에요.*

### qwen3:8b로는 supermemory다운 기능이 잠들어 있어요

숫자와 식별자는 글자 그대로 잘 옮겨졌어요. 그런데 "매주 화요일 코드 리뷰"는 월요일이 됐고, 연도 없는 마감일에는 2023년이 붙었어요. 같은 대화를 다시 넣자 기억 11개가 또 생겼고, 인사뿐인 잡담에서도 10개가 나왔어요.

가장 아쉬운 건 pnpm에서 bun으로 바꿨다는 대화 뒤에도 "pnpm을 쓴다"가 최신으로 남은 거예요. supermemory가 내세우는 `updates` 관계는 하나도 생기지 않았어요. 대화 속 가짜 키는 기억 문장이 되어 사용자 프로필에까지 올라왔고요.

*[그림] qwen3:8b로 만든 기억이에요. 모두 V1 CURRENT로 남았고 마감일에는 2023년이 붙었어요.*

### LLM만 Haiku로 바꾸면 살아나요

서버 탓인지 모델 탓인지 가르려고 LLM만 Haiku로 바꿨어요. 화요일은 화요일로 남았고, 같은 대화를 다시 넣었을 때는 기억이 하나도 늘지 않았어요. bun 기억에는 `updates` 관계가 붙고 옛 pnpm 기억은 `isLatest: false`로 내려갔어요. 키 값 대신 "키는 .env.local에 둔다"만 남겼고요.

마지막 문서를 넣고 3분 만에 끝났어요(호출 28번, 네 개씩 나란히). 다만 연도가 맞은 건 `claude -p` 쪽에서 오늘 날짜를 알았기 때문일 수 있어서 공정한 비교는 아니에요. 한국어 대화가 영어 기억이 되는 건 Haiku에서도 같았어요.

*[그림] 같은 대화 8개를 구성마다 1회씩 넣은 결과예요. mem0 열은 mem0 글에서 옮겼어요.*

### 한국어 검색은 원문 조각이 구해요

mem0 글의 질의 14개를 그대로 던졌어요. 기억은 영어라 한국어 질의와 잘 안 맞는데, hybrid 검색이 한국어 원문 조각을 함께 올려 줘서 답을 품고 있었어요. 기본 임베딩은 영어 전용이라 한국어 1위가 2개뿐이었고, `bge-m3`로 바꾸자 5~6개가 1위, 7개 모두 3위 안에 들었어요.

검색은 서버 안 임베딩으로 11~31ms, Ollama를 거쳐도 108~177ms였어요. 프로필은 LLM 없이 7~17ms였고요. 기억 40~50개짜리 작은 저장소라 큰 규모에서는 재 보지 못했어요.

*[그림] 질의 14개를 1회씩 던진 결과예요. 표본이 작으니 방향만 봐 주세요.*

### 인터넷을 끊어도 돌지만 조건이 붙어요

macOS `sandbox-exec`로 localhost 말고는 나가는 연결을 모두 막고 돌렸어요. 저장, 색인, 기억 만들기, 검색, 프로필이 Ollama만으로 모두 됐어요. 다만 기본 임베딩으로 빈 저장소를 인터넷 없이 띄우면 모델을 못 받아서 문서가 멈추고 검색은 500이 나요.

텔레메트리는 기본으로 켜져 있어서, 끄지 않고 띄우자 시작하자마자 PostHog로 하트비트를 보내려 했어요. 웹페이지 넣기는 Firecrawl 키가, PDF는 Gemini 키가 있어야 하고 MCP와 커넥터는 로컬판에 없어요. 정확히는 "텍스트 기억은 오프라인으로 돌릴 수 있다"예요.

*[그림] 로컬 서버의 환영 화면이에요. 무엇이 밖으로 나갈 수 있는지 첫 화면에 적어 두긴 했어요.*

### 스킬은 도움이 됐지만 baseUrl 한 글자를 조심하세요

Haiku에게 "로컬 서버에 SDK로 사용자 기억을 붙이라"는 과제를 스킬 없이, 있이 한 번씩 줬어요. 스킬이 없으면 곧 닫히는 옛 `containerTag` API로, 있으면 v5 모양으로 썼어요. 그런데 둘 다 주소를 `baseURL`로 넘겼고, SDK의 옵션 이름은 `baseUrl`이에요. 오류 없이 클라우드로 가요.

Claude Code 플러그인의 비밀값 가림은 `sk-` 키와 Bearer 토큰은 가렸지만 말로 적은 비밀번호는 그대로 보냈어요.

코딩 에이전트에 붙이는 MCP 서버는 저장소에 있지만 Cloudflare Worker로 된 클라우드 앞단이라, 로컬 서버에 `/mcp`를 보내면 404가 와요. 로컬판을 에이전트에 붙이려면 지금은 SDK나 REST로 직접 불러야 해요.

```
"baseURL" -> https://api.supermemory.ai/ns/user_1/profile
"baseUrl" -> http://localhost:6767/ns/user_1/profile
```

### 써 보니

**된 것**

- 바이너리 하나로 클라우드와 같은 v5 API가 2~3초 만에 떠요
- 인터넷을 막고 Ollama만으로 저장·기억 만들기·검색이 돌았어요
- 넣기와 기억 만들기가 나뉘어 원문 조각은 1초 안에 검색돼요
- Haiku를 붙이면 중복을 거르고 바뀐 사실에 `updates` 관계를 달아요

**안 된 것 · 아쉬운 것**

- 서버 코드는 비공개고 무료는 문서 1만 개까지예요
- `qwen3:8b`로는 중복이 쌓이고 요일·연도가 틀리고 관계가 생기지 않았어요
- 기본 임베딩이 영어 전용이라 한국어는 다국어 모델로 바꿔야 해요
- 텔레메트리 기본 켜짐, URL·PDF는 외부 키, MCP·커넥터는 로컬에 없어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 앱에 사용자별 기억을 붙이는데 데이터를 밖으로 보내기 싫은 경우
- 기억에 버전과 이력까지 남기고 싶고, 그만한 LLM을 붙일 수 있는 경우

**이럴 땐 글쎄요**

- 서버 코드까지 들여다봐야 하는 경우(mem0나 Hindsight가 맞아요)
- 코딩 에이전트의 세션 기억이 목적인 경우(agentmemory 같은 전용 도구가 가까워요)

### 어디에 써먹을 수 있을까

- **앱 챗봇에 사용자별 기억을 붙일 때** [일부만 해 봤어요]: 사용자마다 namespace를 주고 답하기 전에 프로필과 검색을 불러요. 프로필이 10ms 안팎이라 매 턴 불러도 되지만, 기억은 몇 분 늦게 생겨요.
- **데이터를 밖으로 보낼 수 없을 때** [해 봤어요]: 인터넷을 막고 Ollama만으로 기억 API 전체가 도는 걸 확인했어요. 임베딩 모델은 미리 받아 두고 텔레메트리는 꺼야 해요.
- **기억 없이 원문 검색만 필요할 때** [해 봤어요]: `taskType: "superrag"`로 넣으면 LLM 없이 조각만 색인해 1초 만에 검색돼요. 큰 문서로는 재 보지 않았어요.
- **로컬에서 만들고 클라우드로 옮길 때** [아이디어]: 같은 v5 API라 `baseUrl`만 바꾸면 된다고 해요. 주소가 바뀌는 것만 확인했고 클라우드로 옮겨 보지는 않았어요.

### 설치 전에 알아 둘 것

- [높음] 작은 모델로 돌리면 대화 속 API 키가 기억 문장으로 저장되고 사용자 프로필에도 올라와요. 넣기 전에 직접 가리세요.
- [중간] SDK에 주소를 `baseURL`로 넘기면 조용히 `api.supermemory.ai`로 가요. 옵션 이름은 `baseUrl`이에요.
- [중간] 텔레메트리(PostHog)가 기본으로 켜져 있어요. `SUPERMEMORY_DISABLE_TELEMETRY=1`로 꺼요.
- [중간] 공식 설치 스크립트는 셸에 있던 OpenAI·Anthropic·Gemini 키를 `~/.supermemory/env`에 평문으로 옮겨 적어요(코드 확인, 실행 안 함).

### 바로 시작하려면

macOS arm64 기준이에요. 텔레메트리를 끄고 Ollama의 LLM과 다국어 임베딩을 붙여요.

```
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'
chmod +x supermemory-server-darwin-arm64
SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11434/v1 OPENAI_API_KEY=ollama OPENAI_MODEL=qwen3:8b \
SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible SUPERMEMORY_EMBEDDING_BASE_URL=http://127.0.0.1:11434/v1 \
SUPERMEMORY_EMBEDDING_API_KEY=ollama SUPERMEMORY_EMBEDDING_MODEL=bge-m3 SUPERMEMORY_EMBEDDING_DIMENSIONS=1024 \
./supermemory-server-darwin-arm64
```

## 세 줄 요약

- supermemory는 넣은 글을 LLM 에이전트가 기억 문장으로 쪼개 버전과 `updates` 관계를 붙여 두고, 하이브리드 검색과 사용자 프로필로 꺼내 주는 메모리 API예요. 셀프 호스팅판 `supermemory-server` 0.0.9는 270MB짜리 바이너리 하나로 클라우드와 같은 v5 API를 띄우는데, 서버 코드는 공개돼 있지 않고 문서 1만 개까지 무료예요.
- 인터넷을 막은 샌드박스에서 Ollama의 `qwen3:8b`와 `bge-m3`를 붙이니 저장, 검색, 기억 만들기가 모두 돌았어요. 다만 첫 임베딩 모델 내려받기와 URL·PDF 넣기는 밖으로 나가야 하고, 텔레메트리는 기본으로 켜져 있어요. MCP와 커넥터는 로컬판에 없고요.
- 같은 대화 8개를 넣어 보니 `qwen3:8b`는 화요일을 월요일로 적고 연도를 2023으로 짐작했어요. 같은 대화를 다시 넣자 기억 11개를 또 만들었고요. LLM만 Haiku로 바꾸자 세 가지가 모두 맞았어요(1회). 결국 기억의 질은 붙이는 LLM이 정하고, 한국어라면 임베딩부터 다국어 모델로 바꿔야 해요.

Fieldbook에서 기억 도구를 여럿 봤어요. 대화에서 사실만 뽑아 쌓는 mem0, 기억을 세계·경험·의견으로 나누는 Hindsight, 에이전트가 스스로 기억을 고치는 Letta가 있었죠. 기억 벤치마크를 정리한 글에서 supermemory는 계속 걸리는 이름이었어요. README는 LongMemEval, LoCoMo, ConvoMem 세 벤치마크에서 모두 1위라고 하는데, Hindsight 블로그가 잰 LongMemEval 값은 81.6%로 달랐거든요. 오픈소스 티어 리스트 글에서도 아직 써 보지 않은 대안으로만 남겨 뒀고요.

이번에 눈에 띈 건 README의 다른 문장이었어요. "State-of-the-art memory, on your machine. One binary. Zero config. Bring any model — or run fully offline with Ollama." 기억 서비스를 내 맥에서, 그것도 인터넷 없이 돌릴 수 있다는 말이죠. 벤치마크 점수는 이 맥에서 다시 잴 수 없지만, 이 말은 확인할 수 있어요. 그래서 키도 클라우드 가입도 없이 바이너리를 직접 돌려 보고, mem0 글에서 쓴 대화와 질의를 그대로 넣어 나란히 놓아 봤어요.

## 기억을 버전으로 관리하는 메모리 API

supermemory에 문서나 대화를 넣으면 두 가지가 생겨요. 하나는 원문을 잘라 임베딩한 조각(chunk)이고 다른 하나는 LLM이 그 원문을 읽고 만든 기억(memory)이에요. 기억은 "User switched their package manager from pnpm to bun." 같은 한 문장짜리 사실이에요. 새 사실이 옛 사실을 바꾸면 `updates`, 덧붙이면 `extends`, 둘에서 새로 끌어내면 `derives` 관계로 이어요. 바뀐 쪽은 버전이 올라가고 옛 판은 `isLatest: false`로 내려가죠. mem0가 기억을 덮어쓰거나 새로 더하는 쪽이라면 supermemory는 기억의 이력을 그래프로 남기는 쪽이에요.

꺼낼 때는 세 가지 길이 있어요. 기본 검색인 hybrid는 기억과 원문 조각을 섞어서 돌려주고, `searchMode`로 기억만이나 조각만 고를 수도 있어요. 사용자 프로필은 오래 가는 사실(static)과 최근 일(dynamic)을 한 번에 모아 주는 호출이에요. README는 이 프로필이 약 50ms라고 내세워요. 모든 데이터는 `/ns/{namespace}/...` 아래에 놓여서, 사용자마다 namespace 하나를 주면 기억이 섞이지 않아요. 예전의 `containerTag` 방식(v3·v4)은 문서에 따르면 2026년 12월 31일에 닫혀요.

저장소 구성은 조금 헷갈려요. GitHub 저장소는 MIT 라이선스고 별이 32,130개(2026-12-08)인데, 들어 있는 건 웹 앱, Cloudflare Worker로 된 MCP 서버, AI SDK·Mastra 래퍼와 Python 통합, 그래프 UI 컴포넌트, 에이전트 스킬, 문서예요. 정작 기억을 만들고 찾는 서버는 저장소에 없어요. 셀프 호스팅 서버는 GitHub Release에 바이너리로만 올라오고, 릴리스의 `manifest.json`에는 `"source": {"visibility": "private"}`라고 적혀 있어요.

*[그림] 0.0.9 바이너리를 돌려 보고 저장소와 문서를 읽어 그린 구성이에요. 서버 안쪽은 실행 로그와 풀린 파일로 확인했어요.*

## 직접 써 봤어요

맥(Apple M5 Pro, 48GB)에서 했어요. 서버는 작업 폴더 안에 데이터 디렉터리를 두고 `env -i`와 가짜 HOME으로 감쌌어요. 텔레메트리와 업데이트 확인은 끄고 127.0.0.1에만 묶었고요. LLM은 이 맥의 Ollama에 이미 있던 `qwen3:8b`를 썼어요. README는 Ollama라면 `gpt-oss:20b`가 잘 맞는다고 하지만 13GB를 새로 받지는 않았어요. 넣은 데이터는 mem0 글에서 쓴 FE 개발자 "민지"의 합성 대화예요. 아래 숫자는 모두 이 작은 예제를 1회씩 돌린 결과고, 구성은 셋이에요.

- A: `qwen3:8b` + 기본 임베딩 `bge-base-en-v1.5`(서버 안에서 도는 영어 모델)
- B: `qwen3:8b` + Ollama의 다국어 임베딩 `bge-m3`, 인터넷 차단
- C: Haiku + `bge-m3`, 인터넷 차단. Haiku는 `claude -p`를 OpenAI 형식으로 감싼 작은 프록시로 불렀어요

### 설치 스크립트부터 읽었어요

README는 `npx supermemory local`을, 문서는 `curl -fsSL https://supermemory.ai/install | bash`를 안내해요. 사이트에서 받은 스크립트는 저장소의 333줄짜리 `install.sh`와 글자 하나 다르지 않았어요. 하는 일은 단순하더라고요. GitHub Release에서 `manifest.json`을 받아 플랫폼별 sha256을 확인하고, 바이너리를 `~/.supermemory/bin`에, 환경 파일을 읽어 실행하는 래퍼를 `~/.local/bin`에 둬요. sudo나 launchd, 셸 설정 파일은 건드리지 않고 PATH 안내만 찍어요.

눈여겨볼 곳은 키를 다루는 부분이에요. 설치하는 셸에 `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`가 있으면 묻지 않고 `~/.supermemory/env`에 평문으로 옮겨 적어요(권한은 600). 셋 다 없으면 "needs at least one LLM API key"라며 그중 하나를 고르게 하고요. Ollama 같은 로컬 모델은 이 선택지에 없어서, 쓰려면 문서의 환경 변수를 따로 넣어야 해요.

설치 스크립트는 돌리지 않았어요. 같은 릴리스의 바이너리를 `gh release download`로 작업 폴더에 받아 manifest의 체크섬과 맞춰 봤어요.

*실행 결과*

```
supermemory-server-darwin-arm64: Mach-O 64-bit executable arm64
b908080270df6d2eb5712637cb833ebd4fc99a6ee15771d38a555084961332e8  (manifest와 같음)
Signature=adhoc
"source": { "visibility": "private", "commit": "e3abf004…" }
```

270,147,520바이트를 받는 데 2분 50초가 걸렸어요. 서명은 Apple 개발자 인증서가 아닌 ad-hoc 서명이에요.

### 바이너리 하나가 3초 만에 떠요

실행하면 데이터 디렉터리에 저장소를 만들고 API 키를 찍어요. 이 키는 localhost에서도 모든 요청에 필요해요.

```
SUPERMEMORY_DATA_DIR=./data/run1 SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11436/v1 OPENAI_MODEL=qwen3:8b \
./supermemory-server-darwin-arm64
```

*실행 결과*

```
supermemory lite
Lite version is licensed upto 10k documents: read the license at git.new/memory

  + encrypted local storage  ready · 458ms
  + embeddings  local · Xenova/bge-base-en-v1.5 · 768d · 5ms
  + http server  listening on http://localhost:6767 · 2ms

  > supermemory ready
    workflow    rivet
    api key     sm_••••••••(가림)
    boot        3.0s

[ingest] memory limit 1.0 GB above baseline (1.7 GB) · 2 concurrent …
```

처음 켤 때 3.0초, 다시 켤 때 1.8초였어요. 그 사이 바이너리는 데이터 디렉터리 안에 런타임을 풀어요. 127MB짜리 Rivet 워크플로 엔진, ONNX 런타임 83MB, WASM Postgres인 PGlite 13MB예요. Rivet 엔진은 127.0.0.1의 30301~30303 포트를 따로 열고, 저장은 pgvector를 붙인 PGlite가 맡아요. 저장소 전체는 암호화된 스냅숏 파일 하나로 남는데, 쓰는 동안에는 10초마다 이 파일을 통째로 다시 써요. 작은 예제에서는 4.2MB를 쓰는 데 0.2초 남짓이었어요. 서버 메모리는 쉬는 상태에서 1.7GB 안팎이었고요.

첫 문서를 넣을 때는 두 가지가 걸렸어요. 기본 임베딩 모델 106MB를 Hugging Face에서 받느라 137초가 들었고 그 첫 문서는 7분쯤 `queued`에 머물렀어요. 자세한 로그를 켜고 다시 띄우자 바로 처리됐는데 원인은 끝내 못 찾았어요. 한 번 겪은 일이라 버그라고 단정하지는 않을게요.

### 넣는 건 1초, 기억은 몇 분 뒤에 생겨요

문서는 이렇게 넣어요. `dreaming`은 기억을 언제 만들지 정하는 값이고, `instant`면 바로 차례를 잡아요.

```
POST /ns/minji/document
{"id": "c2_ko_work", "dreaming": "instant",
 "content": "user: 저희 팀은 금요일 오후에는 배포를 안 해요. 코드 리뷰는 매주 화요일 오전 10시에 …"}
```

응답은 12~40ms 만에 `queued`로 와요. 1초쯤 뒤에 상태가 `done`이 되는데, 이때 끝난 건 조각 색인뿐이라 기억은 아직 0개예요. 기억은 1분마다 도는 dream 크론이 문서를 집어 가야 생기거든요. 처음에 `done`만 보고 다음 문서를 넣다가 한참 헤맸어요.

*[그림] 맥에서 0.0.9로 잰 값이에요(작은 대화 8개, 1~3회). 기억 에이전트 시간은 qwen3:8b 기준이에요.*

기억을 만드는 쪽은 도구 7개를 든 LLM 에이전트예요. `searchMemories`로 비슷한 기억을 찾아보고 `CreateMemory`로 새 기억을 만들어요. `linkMemories`와 `forgetMemory`로는 잇거나 지우고요. LLM 호출을 프록시로 가로채 지시문을 읽어 보니 첫 줄이 "Extract every atomic fact worth remembering from this document. More memories is better than fewer"였어요. 많이 뽑으라는 쪽으로 기울어 있는 거죠. 날짜는 "문서가 날짜를 주면 그걸로 풀고 아니면 짐작하지 말라"고 해요. 그런데 정작 API로 넣은 문서에는 날짜가 붙지 않았고, 예시 문장 셋은 모두 2023년이었어요.

A 구성에서 문서 하나에 LLM이 3~7번 불렸고, 한 문서에 85~317초가 걸렸어요. 대화 8개를 다 기억으로 만드는 데 10분 남짓, 호출은 26번에 입력 77,927토큰, 출력 22,531토큰이었어요. mem0는 `add` 한 번에 LLM을 정확히 한 번(약 9,000토큰) 부르니, 토큰은 비슷한데 호출 횟수와 시간은 supermemory 쪽이 훨씬 많아요. 대신 넣는 쪽은 기다리지 않아요. 기억 만들기가 뒤로 빠져 있으니까요.

*[그림] 로컬 서버가 127.0.0.1에서 보여 주는 Memory 탭이에요. A 구성에 시험 문서 둘을 더한 상태라 문서가 10개예요.*

### mem0 글과 같은 대화 8개를 넣었어요

대화는 mem0 글의 것을 그대로 썼어요. 영어 둘과 한국어 넷이고, 여기에 첫 대화를 다른 id로 한 번 더 넣은 것과, 기억 없이 원문만 색인하는 `taskType: "superrag"`로 넣은 한 줄짜리 문서를 더했어요. 숫자와 식별자는 잘 옮겨졌어요. `250 kB`, `Chrome 120+`, `ERR_PNPM_OUTDATED_LOCKFILE`, 포트 번호가 글자 그대로 남았죠. 문제는 다른 데서 나왔어요.

*실행 결과*

```
== c2_ko_work: memories=4
   - Code reviews occur every Monday at 10 AM.          ← 대화에는 "매주 화요일 오전 10시"
== c3_ko_decision: memories=5
   - Task deadline is 2023-12-18 with user and Joonho assigned as responsible parties.
== c4_ko_change: memories=8
   - user switched package manager from pnpm to bun
   - user prefers bun over pnpm for faster installation
   - (같은 두 문장이 세 번 더)
== c7_dup_of_c1: memories=11                             ← 같은 대화를 다시 넣은 것
```

화요일이 월요일이 됐고, 연도 없는 "12월 18일"에는 지시문 예시의 2023년이 붙었어요. mem0도 같은 `qwen3:8b`로 세 번 중 두 번 화요일을 월요일로 적었으니 이건 모델 탓이 커 보여요. 그런데 나머지는 supermemory가 내세우는 기능과 바로 이어져요. 같은 대화를 다시 넣자 기억 11개가 새로 생겼고, c4에서는 같은 두 문장이 네 번씩 들어갔어요. 인사만 나눈 잡담에서도 기억이 10개 나왔고요. 무엇보다 pnpm에서 bun으로 바꿨다는 대화 뒤에도 "pnpm을 쓴다"는 기억이 최신으로 남았어요. `updates`, `extends`, `derives` 관계는 하나도 생기지 않았어요.

*[그림] A 구성의 최근 기억이에요. 모든 기억이 V1 CURRENT로 남았고, 마감일에는 2023년이 붙었어요.*

대화 속 가짜 키 `sk-test-FAKE…`도 기억으로 남았어요. 그것도 "The test key is sk-test-…" 같은 문장이라 사용자 프로필에까지 올라왔죠. 앱이 이 프로필을 통째로 시스템 프롬프트에 넣는 구조라면 키가 매번 LLM으로 흘러가는 셈이에요. 임베딩만 `bge-m3`로 바꾼 B 구성도 결과가 비슷했어요. 월요일, 2023년, 중복 9개, 키 저장이 그대로였고, 잡담에서 나온 기억만 4개로 줄었어요.

### LLM만 Haiku로 바꾸면 기능이 살아나요

문제가 서버인지 모델인지 가르려고 C 구성에서 LLM만 Haiku로 바꿨어요. 결과가 꽤 달랐어요.

*[그림] 구성마다 1회씩이에요. mem0 열은 mem0 글에서 옮겼어요.*

화요일은 화요일로 남았고, 같은 대화를 다시 넣었을 때는 새 기억이 하나도 생기지 않았어요. 기억 에이전트가 `searchMemories`로 이미 있는 기억을 찾고 만들지 않은 거죠. bun으로 바꿨다는 대화에서는 기대하던 장면이 나왔어요.

*실행 결과*

```
GET /ns/minji/memories/<id>?include=related
"memory": "User switched their package manager from pnpm to bun.", "version": 2,
"parents": [{ "relation": "updates", "version": 1,
              "memory": "User uses pnpm as their package manager." }]

(첫 대화에서 나온 pnpm 기억)  "isLatest": false
```

키 값도 기억에 넣지 않았어요. "test API key is stored in .env.local as VITE\_API\_KEY"처럼 키를 어디에 두는지만 남겼어요. 이름, 땅콩 알레르기, 주로 쓰는 스택, 사는 곳 네 가지는 static 프로필로 갔고요. 아쉬운 점도 있었어요. 한국어 대화는 여전히 영어 기억이 됐고(동료 이름 "준호"만 한글로 남았어요), 잡담에서도 기억 2개가 나왔어요. c3 대화에서는 방금 만든 기억 여섯 개를 같은 문장의 v2로 또 만들어 스스로 옛 판으로 돌렸어요. 해는 없지만 헛도는 호출이에요.

연도는 공정한 비교가 아니에요. Haiku는 2026년을 붙였는데, 지시문에 오늘 날짜가 없으니 `claude -p` 쪽에서 날짜를 알았을 가능성이 커요. 시간은 마지막 문서를 넣고 3분 만에 끝났어요. 호출은 28번이었고 프록시가 네 개씩 나란히 돌려서 한 번에 9~19초였어요. 토큰은 `claude -p`의 구조화 출력이 여러 턴을 쓰면서 부풀어서 `qwen3:8b`와 나란히 놓지 않았어요. 정리하면 이래요. supermemory의 버전과 관계 기능은 서버에 있지만 실제로 쓰이는지는 LLM이 도구를 제대로 부르느냐에 달렸어요. 8B 로컬 모델에서는 그 기능이 거의 잠들어 있었죠.

### 검색은 원문 조각이 한국어를 구해요

질의도 mem0 글의 14개를 그대로 썼어요. 영어 일곱 개, 한국어 일곱 개이고, "자꾸 로그인이 풀려요"처럼 대화에 없던 말로 바꾼 질의도 섞여 있어요. 기준은 기대한 답이 1위에 나왔는지예요.

*[그림] 같은 대화 8개를 넣고 1회씩 잰 결과예요. 표본이 작으니 방향만 봐 주세요.*

supermemory의 hybrid 검색은 기억과 원문 조각을 함께 돌려줘요. 한국어에서는 이게 컸어요. 기억은 영어고 질의는 한국어라 기억끼리는 잘 안 맞는데, 한국어 원문 조각이 1위나 2위로 올라와 답을 품고 있었거든요. 기본 임베딩인 `bge-base-en-v1.5`는 영어 전용이라 A의 한국어 1위 2개는 조각이 우연히 걸린 덕이었어요. `bge-m3`로 바꾸면 B는 5개, C는 6개를 1위에 올렸고 3위 안에는 둘 다 7개를 모두 넣었어요. mem0에 `bge-m3`를 붙였을 때와 같은 수준이에요. 셀프 호스팅 문서도 영어가 아닌 언어에는 서버 안에서 도는 `Xenova/bge-m3`를 권하는데 저는 이미 받아 둔 Ollama 쪽을 썼어요. 영어에서 놓친 건 주로 패키지 매니저 질의였어요. A와 B는 옛 pnpm 기억이 1위였고 C는 "User's name is Minji"가 1위, bun 기억이 3위였죠. C는 sk-test 질의도 놓쳤는데, 키를 기억으로 만들지 않아서 생긴 반가운 실패예요.

속도는 빨랐어요. 서버 안 임베딩으로는 검색이 11~31ms, Ollama의 `bge-m3`를 거치면 108~177ms였어요. 프로필은 LLM 없이 저장된 기억을 모으기만 해서 7~17ms였고요. README의 "~50ms"는 클라우드 기준 숫자인데, 기억 40~50개짜리 작은 로컬 저장소에서는 그보다 빨랐어요. 큰 저장소에서는 재 보지 못했어요.

### 인터넷을 막고 돌려 봤어요

"fully offline"을 확인하려고 macOS의 `sandbox-exec`로 localhost 말고는 나가는 연결을 모두 막았어요. B와 C 구성이 이 안에서 돈 거예요.

```
(version 1)
(allow default)
(deny network-outbound)
(allow network-outbound (remote ip "localhost:*"))
(allow network-outbound (remote unix-socket))
```

결과는 README 말대로였어요. 저장, 조각 색인, 기억 에이전트, Ollama 임베딩과 LLM, 검색, 프로필이 인터넷 없이 모두 돌았어요. 시작도 2.7초로 평소와 비슷했고요. 다만 조건이 둘 붙어요. 하나는 임베딩 모델이에요. 기본 임베딩으로 빈 저장소를 인터넷 없이 띄우면 모델을 받을 수 없어서 문서는 `queued`에서 멈추고 검색은 500을 돌려줘요. 모델을 한 번 받아 두거나 처음부터 Ollama 임베딩을 써야 해요.

다른 하나는 기본값이에요. 텔레메트리와 업데이트 확인을 끄지 않은 채 같은 샌드박스에서 띄워 봤더니, 시작하자마자 PostHog로 하트비트를 보내려다 막혔어요. 3분 남짓 띄워 두는 동안 로그에 남은 바깥 시도는 이 한 번이었고, 업데이트 확인은 로그에 보이지 않았어요.

*실행 결과*

```
PostHog heartbeat tracking error: error: Unable to connect. Is the computer able to access the url?
  path: "https://us.i.posthog.com/i/v0/e/",
  code: "ConnectionRefused"
```

`SUPERMEMORY_DISABLE_TELEMETRY=1`을 주면 이 시도는 없어요. 그런데 안에 든 Rivet 엔진의 설정 로그에는 그때도 `telemetry: Telemetry { enabled: true }`가 찍혀요. 텔레메트리를 끈 상태로 쉬는 서버의 연결을 `lsof`로 봤을 때 바깥 연결은 없었지만, 오래 지켜본 건 아니에요.

*[그림] 로컬 서버의 환영 화면이에요. 무엇이 밖으로 나갈 수 있는지 첫 화면에 적어 두긴 했어요.*

밖으로 나가는 기능도 있어요. 문서에 따르면 웹페이지는 Firecrawl을 거쳐 가져오고 `FIRECRAWL_API_KEY`가 없으면 실패해요. PDF는 `GEMINI_API_KEY`가, 이미지와 영상은 Gemini나 Vertex AI 키가 있어야 읽고요. 환영 화면은 Google Fonts에서 글꼴을 불러오고요. 그러니 정확히는 "텍스트 기억은 오프라인으로 돌릴 수 있다"예요. README도 "Offline text memories if you want"라고 범위를 좁혀 적어 두긴 했어요.

### MCP와 플러그인, 스킬은 클라우드 쪽이에요

supermemory를 코딩 에이전트에 붙이는 길은 셋이에요. MCP 서버, Claude Code·Codex·Cursor 플러그인, 저장소의 에이전트 스킬이죠. 로컬 서버에 `POST /mcp`를 보내면 404가 와요. 저장소의 `apps/mcp`는 Cloudflare Worker로 된 MCP 서버고, 기본 API 주소가 `https://api.supermemory.ai`에 OAuth로 묶여 있어요. 기억 저장·검색·잊기, 프로필, 문서 목록, 그래프 같은 도구 파일이 열일곱 개였어요. 코드로만 봤고 돌리지는 않았어요.

Claude Code 플러그인 `claude-supermemory` 0.4.0은 설치하지 않고, 대화를 보내기 전에 비밀값을 가리는 함수만 Node로 불러 시험했어요.

*실행 결과*

```
"My test key is sk-test-FAKE1234567890abcdef, dont lose it." => "My test key is [REDACTED:provider_token], dont lose it."
"VITE_API_KEY=sk-test-FAKE1234567890abcdef" => "VITE_API_KEY=[REDACTED:credential]"
"Authorization: Bearer abcdefghijklmnop1234" => "Authorization: Bearer [REDACTED:bearer_token]"
"password is hunter2" => "password is hunter2"
"제 비밀번호는 qwer1234예요" => "제 비밀번호는 qwer1234예요"
```

키 모양이 뚜렷한 건 잘 가리지만, 말로 적은 비밀번호는 그대로 지나가요. 코드를 보면 `<private>`로 감싼 부분은 통째로 빼는 기능도 있어요.

스킬은 Haiku에게 같은 과제를 스킬 없이 한 번, 스킬을 붙여 한 번 줘 봤어요. "`supermemory` npm SDK로 사용자별 기억을 붙이는 Node 모듈을 써라, 서버는 `http://localhost:6767`"이라는 과제예요. 스킬이 없을 때는 `containerTag`를 쓰는 옛 API로 썼고, 스킬이 있을 때는 `client.profile(userId)`와 `client.search(userId, …)` 같은 v5 모양으로 썼어요. 스킬이 제 몫을 한 거죠. 그런데 둘 다 서버 주소를 `baseURL`로 넘겼어요. SDK 5.1.2의 옵션 이름은 `baseUrl`이에요. 가짜 fetch를 끼워 어디로 가는지 봤어요.

*실행 결과*

```
"baseURL" -> https://api.supermemory.ai/ns/user_1/profile
"baseUrl" -> http://localhost:6767/ns/user_1/profile
```

오류 없이 클라우드로 가요. 키가 클라우드 키였다면 로컬에 두려던 데이터가 그대로 올라갔을 거예요. 스킬 문서에도 "point the SDK at it with `baseUrl`"이라고 적혀 있는데, OpenAI SDK에 익숙한 모델은 `baseURL`로 쓰기 쉬워요. 1회씩 해 본 결과지만, 로컬판을 쓴다면 이 한 글자는 꼭 확인하세요.

## 써 보니

### 좋았던 점

- 바이너리 하나로 클라우드와 같은 v5 API가 떠요. 시작은 2~3초, 검색은 수십 ms, 프로필은 LLM 없이 10ms 안팎이었어요.
- LLM과 임베딩을 OpenAI 호환 주소로 바꿀 수 있어서, Ollama만 있으면 인터넷 없이 텍스트 기억이 돌아요. 기본으로 127.0.0.1에 묶이고 localhost에서도 키를 요구해요.
- 넣기와 기억 만들기가 나뉘어 있어서, 앱은 기다리지 않고 원문 조각은 1초 안에 검색돼요. 기억이 영어로 남아도 hybrid 검색의 원문 조각이 한국어 질의를 받쳐 줬어요.
- Haiku 정도의 모델을 붙이면 중복을 거르고, 바뀐 사실에 `updates` 관계를 달아 옛 판을 내려요. mem0에서 아쉬웠던 부분이에요.
- 설치 스크립트가 체크섬을 확인하고, 셸 설정이나 시스템 서비스를 건드리지 않아요.

### 아쉬웠던 점

- 서버 코드가 공개돼 있지 않아요. 저장소는 MIT지만 셀프 호스팅 서버는 비공개 바이너리고, 무료 범위는 문서 1만 개까지예요.
- `qwen3:8b`에서는 버전·관계 기능이 거의 돌지 않았어요. 중복이 쌓이고, 잡담도 기억이 되고, 요일과 연도가 틀렸어요. 지시문이 "많을수록 좋다"고 하고 문서 날짜 없이 2023년 예시를 주는 것도 작은 모델에는 불리해 보여요.
- 기본 임베딩이 영어 전용이에요. 한국어로 쓰려면 `bge-m3` 같은 다국어 모델을 따로 붙여야 해요.
- "fully offline"에는 조건이 붙어요. 첫 모델 내려받기가 필요하고, URL·PDF 넣기는 밖으로 나가요. 텔레메트리는 기본으로 켜져 있고 MCP와 커넥터는 로컬판에 없어요.
- 쓰는 동안 저장소 전체를 10초마다 다시 쓰는 방식이라, 저장소가 커지면 어떨지는 따로 재 봐야 해요. 첫 문서가 7분 동안 멈춘 일도 한 번 있었어요.

> **주의: 비밀값이 기억과 프로필로 흘러가요**
>
> 작은 모델로 돌리면 대화 속 API 키가 기억 문장으로 저장되고 사용자 프로필에도 올라와요. 프로필을 시스템 프롬프트에 넣는 앱이라면 키가 매 요청마다 LLM에 들어가는 셈이에요. 넣기 전에 직접 가리고, 플러그인의 가림 기능은 말로 적은 비밀번호를 놓친다는 점도 알아 두세요. 공식 설치 스크립트는 셸에 있던 OpenAI·Anthropic·Gemini 키를 `~/.supermemory/env`에 평문으로 옮겨 적어요. SDK에 `baseURL`로 주소를 넘기면 조용히 클라우드로 가는 것도 조심하세요.

## 어디에 써먹을 수 있을까

### 앱 챗봇에 사용자별 기억 붙이기

사용자마다 namespace를 하나씩 주는 흐름이에요. 답하기 전에 `profile`과 `search`를 불러 시스템 프롬프트에 넣고, 답한 뒤에는 그 턴을 `document`로 넣어요. 합성 대화로 이 API들을 다 불러 봤는데 프로필이 10ms 안팎이라 매 턴 불러도 부담이 없었어요. 기억이 몇 분 늦게 생긴다는 점과 품질은 붙인 LLM에 달렸다는 점은 감안해야 해요. 앱에 실제로 붙여 보지는 않았어요.

### 데이터를 밖으로 보낼 수 없는 곳에서 기억 API 시험하기

인터넷을 막은 상태에서 Ollama만으로 저장부터 기억 만들기, 검색까지 돌아가는 걸 확인했어요. 개인 메모나 내부 문서처럼 클라우드에 올리기 꺼려지는 데이터로 기억 기반 기능을 먼저 시험해 볼 수 있어요. 임베딩 모델은 미리 받아 두거나 Ollama 쪽을 쓰고, 텔레메트리는 꼭 끄세요.

### 원문 조각 검색만 쓰는 가벼운 RAG

`taskType: "superrag"`로 넣으면 기억을 만들지 않고 조각만 색인해요. LLM 호출이 없어서 넣자마자 검색되고, 실제로 한 줄짜리 배포 규칙이 1초 만에 검색 결과에 올라왔어요. 기억이 필요 없는 문서 검색에는 이쪽이 빠르고 싸요. 큰 문서로는 해 보지 않았어요.

### 로컬에서 만들고 클라우드로 옮기기

로컬판과 클라우드가 같은 v5 API라 SDK의 `baseUrl`만 바꾸면 옮길 수 있다고 README는 말해요. 가짜 fetch로 주소가 바뀌는 것까지는 확인했어요. 클라우드 쪽은 가입하지 않아서 실제로 옮겨 보지는 못했고요. 반대로 실수로 `baseURL`을 쓰면 개발 중 데이터가 클라우드로 가요. 옮길 생각이 없다면 클라우드 키는 아예 두지 마세요.

## 마치며

"one binary, fully offline"은 텍스트 기억에 한해서는 사실이었어요. 인터넷을 끊어도 저장, 검색, 기억 만들기가 돌았고 속도도 빨랐어요. 다만 supermemory다운 부분인 버전과 관계, 중복 거르기, 프로필 정리는 서버보다 붙이는 LLM이 해내요. 이 맥에 있던 8B 모델로는 그 기능이 거의 돌지 않았고, Haiku로 바꾸자 살아났어요. 그러니 "로컬"과 "좋은 기억"을 함께 원한다면 그만한 로컬 모델을 준비해야 해요. 서버 코드가 비공개라는 점도 고를 때 따져 볼 일이고요.

앱에 사용자별 기억을 붙이려는데 데이터를 밖으로 보내기 싫고 기억에 이력까지 남기고 싶은 분께 맞아요. 서버 코드까지 끝까지 들여다보고 싶다면 mem0나 Hindsight 쪽이 나아요. 코딩 에이전트의 세션 기억이 필요하다면 agentmemory 같은 전용 도구가 더 가깝고요. 시작한다면 바이너리를 받아 텔레메트리를 끄고, 임베딩부터 다국어 모델로 바꾸세요.

```
# macOS arm64. 다른 플랫폼은 릴리스의 manifest.json 참고
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'
chmod +x supermemory-server-darwin-arm64
SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11434/v1 OPENAI_API_KEY=ollama OPENAI_MODEL=qwen3:8b \
SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible SUPERMEMORY_EMBEDDING_BASE_URL=http://127.0.0.1:11434/v1 \
SUPERMEMORY_EMBEDDING_API_KEY=ollama SUPERMEMORY_EMBEDDING_MODEL=bge-m3 SUPERMEMORY_EMBEDDING_DIMENSIONS=1024 \
./supermemory-server-darwin-arm64
```

부록: 실행 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Ollama(`qwen3:8b`, `bge-m3`), Node 22, Python 3.14, uv |
| 대상 | 저장소 f808c98(2026-12-08), 서버 GitHub Release `server-v0.0.9`(소스 커밋 e3abf00, 비공개), npm `supermemory` 5.1.2, `claude-supermemory` 0f6585e(0.4.0) |
| 설치·첫 실행까지 | 바이너리 내려받기 2분 50초(270MB), 첫 시작 3.0초, 기본 임베딩 모델 첫 내려받기 137초(106MB) |
| 라이선스 · 스타 | 저장소 MIT · ★ 32,130 (2026-12-08). 서버는 "Lite version is licensed upto 10k documents" |
| LLM 사용 | A `qwen3:8b` 26회, 입력 77,927 + 출력 22,531토큰, LLM 시간 합 1,135초. B `qwen3:8b` 20회, 50,425 + 19,355토큰, 876초, 임베딩 호출 48회. C Haiku(`claude -p` 프록시) 28회, 9~19초씩, 마지막 문서를 넣고 3분. 스킬 A/B는 Haiku 1회씩(10.3초, 8.2초) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/supermemory` (133MB), `repos/claude-supermemory` (1MB) |
| 폴더 밖에 남은 것 | 없음. 바이너리와 데이터 디렉터리(구성마다 170~370MB)는 작업 폴더 안에 두었다가 지웠어요 |
| 직접 돌리지 않은 것 | 설치 스크립트 실행, `npx supermemory local`, Docker 이미지, 클라우드 API, MCP 서버, 커넥터, URL·PDF 넣기, 벤치마크 |

```
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'   # + manifest.json 체크섬 대조
./run-server.sh run1 11436                                   # A: 기본 임베딩, LLM은 로깅 프록시 → Ollama qwen3:8b
python3 -I scripts/t01_ingest.py run1 minji run1             # 대화 8개 넣기 (mem0 글의 합성 대화)
python3 -I scripts/wait_idle.py run1 minji run1 180          # 기억 만들기가 멈출 때까지
python3 -I scripts/t02_search.py run1 minji A-hybrid         # mem0 글의 질의 14개
sandbox-exec -f offline.sb ./run-server.sh runB 11436 SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible … bge-m3   # B
sandbox-exec -f offline.sb ./run-server.sh runOff 11436      # 빈 저장소 + 기본 임베딩을 인터넷 없이
sandbox-exec -f offline.sb ./run-server.sh runC 18236 OPENAI_MODEL=claude-haiku …   # C: claude -p 프록시
sandbox-exec -f offline.sb ./run-server-default.sh run1      # 텔레메트리·업데이트 확인을 켠 기본값
node scripts/sdkcheck.mjs …/supermemory/dist/index.mjs       # baseURL / baseUrl
uv run --with playwright==1.63.0 python -I scripts/ui_memory3.py   # 환영 화면 캡처
```
