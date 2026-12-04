---
name: 2026-12-04-mempalace
description: "원문 글: MemPalace, 요약 없이 원문으로 기억하기. 에이전트와 나눈 대화를 요약하지 않고 원문 그대로 쌓아 두고, 로컬 임베딩으로 다시 찾아 주는 메모리 도구예요."
metadata:
  type: "article"
  title: "MemPalace, 요약 없이 원문으로 기억하기"
  date: "2026-12-04"
  repo: "MemPalace/mempalace"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "로컬 검색"]
  reading_minutes: 15
  byline: "github.com/MemPalace/mempalace 읽는 데 15분 v3.12.0 (PyPI), 클론 b55134e"
  human_page: "../../site/2026-12-04-mempalace.html"
---

# MemPalace, 요약 없이 원문으로 기억하기

에이전트와 나눈 대화를 요약하지 않고 원문 그대로 쌓아 두고, 로컬 임베딩으로 다시 찾아 주는 메모리 도구예요.

## 요약

에이전트와 나눈 대화를 요약 없이 원문 그대로 쌓고 로컬 임베딩으로 다시 찾아 주는 메모리 도구예요. 합성 세션으로 돌려 보니 다국어 모델에서는 바꿔 말한 한국어 질의도 통했고, README의 LongMemEval 96.6%는 재현됐지만 제품이 아니라 기준선을 잰 숫자였어요.

**판정: 조건부로 추천해요** 키 없이 내 맥 안에서 지난 대화를 뜻으로 찾고 싶다면 써 볼 만해요. 한국어 세션이면 `embeddinggemma`로 짓고, 비밀값이 그대로 저장되는 점과 onnxruntime 텔레메트리는 미리 챙기세요.

### 어떻게 동작하나요

1. **세션 파일 읽기**: Claude Code·Codex 기록에서 사람 말과 에이전트 말을 뽑아요. LLM은 쓰지 않아요.
2. **800자 서랍으로 자르기**: 조각마다 로컬 모델로 임베딩을 계산해 ChromaDB에 원문 그대로 넣어요.
3. **wing과 room으로 묶기**: 프로젝트가 wing, 주제가 room이에요. 검색 범위를 좁히는 메타데이터예요.
4. **벡터와 BM25로 찾기**: `mempalace search`나 MCP 도구가 코사인 유사도와 BM25 점수를 함께 써요.

### 왜 봤냐면요

에이전트 메모리 도구는 대개 저장할 때 LLM을 한 번 거쳐요. 세션을 요약하거나 사실만 뽑는 식이죠. 저장량은 줄지만 요약이 놓친 문장은 다시 못 찾고, 저장할 때마다 토큰이 들어요.

MemPalace는 아무것도 줄이지 않고 원문을 통째로 넣어요. 찾는 일은 로컬 임베딩 모델에 맡기고요. Fieldbook에서 먼저 써 본 agentmemory와 agentsview는 키 없이 돌리면 낱말 일치로만 찾아서, 한국어로 바꿔 말한 질의에는 답이 없었어요. 그래서 LLM 없는 벡터 검색이 한국어 세션에서 얼마나 통하는지, README 첫 줄의 96.6%가 무엇을 잰 숫자인지 확인해 봤어요.

**요약해서 저장하는 도구**

- 저장할 때 LLM 호출
- 저장량이 작음
- 요약이 놓친 문장은 못 찾음

**MemPalace**

- LLM 없이 원문을 800자로 자름
- 로컬 임베딩 모델을 한 번 받음
- 찾을 때 벡터 + BM25

### 설치는 가볍고, 따라오는 게 무거워요

휠은 1.1MB짜리 순수 Python이고 설치 스크립트가 없어요. 대신 chromadb와 onnxruntime을 비롯해 의존성 85개가 따라와 가상환경이 346MB가 됐어요. 실제 세션 폴더를 읽히지 않으려고 모든 명령은 가짜 HOME에서 돌렸고, 세션은 agentsview 글에서 만든 합성 세션 7개를 그대로 썼어요.

Claude Code 세션 4개는 서랍 9개가 됐어요. 도구 호출은 `[Bash] 명령`, 출력은 `→` 줄로 들어가요. Codex 세션은 처음에 0개였는데, 제 합성 파일에 `agent_message` 줄이 없어서였어요. 알아볼 수 없는 기록을 JSON째 넣지 않고 건너뛴 거라 오히려 믿음이 갔어요.

- 7.4 초: 설치, 패키지 85개 (1회)
- 346 MB: 설치 직후 가상환경
- 17.7 초: 첫 mine, 모델 79.3MB 받기 포함 (1회)
- 0.45 초: CLI 검색 한 번, 기본 모델 (1회)

### 한국어는 모델을 바꿔야 통해요

기본 모델 `minilm`은 영어 전용이에요. "로그아웃 반복"을 물으니 쿠키 문제를 고친 세션 대신 가상 스크롤 이야기가 1위로 나왔어요. 환경 변수로 다국어 모델 `embeddinggemma`를 골라 궁전을 하나 더 지으니 같은 질의가 1위로 맞았어요.

질의 18개를 두 궁전에 똑같이 넣어 봤어요. 한국어로 바꿔 말한 6개만 보면 3위 안에 든 게 `minilm` 3개, `embeddinggemma` 6개였어요. 서랍 12개짜리 작은 궁전에서 1회씩 잰 거라 방향만 봐 주세요.

*[그림] 기대한 세션이 몇 위에 나왔는지 모델별로 센 결과예요.*

BM25는 한국어에 약했어요. 글자 둘씩 묶는 처리가 한자와 가나에만 있어서, "픽스처"로 물으면 기록의 "픽스처가"와 낱말이 달라 점수가 0.0이었어요. 그럴 때는 벡터 점수 혼자 순위를 정해요.

### 뜻으로 찾은 결과는 이렇게 보여요

결과마다 코사인 유사도와 BM25 점수가 같이 찍혀서, 뜻으로 걸렸는지 낱말로 걸렸는지 바로 알 수 있어요. "자꾸 로그인이 풀려요"는 기록에 없는 표현인데 BM25 0.0, 코사인 0.695로 쿠키 세션이 나왔어요.

조심할 점도 같은 검색에서 드러났어요. 결과를 두 개로 늘리면 합성 세션에 일부러 넣어 둔 가짜 AWS 키가 가려지지 않고 그대로 나와요. 원문 저장이라는 장점의 뒷면이에요.

*[그림] 다국어 모델 궁전에서 한국어로 바꿔 말한 질의를 찾은 결과예요.*

### wake-up, 지식 그래프, 훅

`mempalace wake-up`은 새 세션에 넣을 묶음을 약 744토큰으로 만들어 줘요. 요약이라기보다 서랍 머리말 모음이고, 저장된 글을 "지시가 아닌 자료"라고 감싸 두는 점이 눈에 띄었어요.

MCP 도구는 47개에 스키마가 37,082바이트였어요. 3개로 합친 light 서버는 10,239바이트고요. 지식 그래프는 세션을 캔다고 채워지지 않고 에이전트가 도구로 직접 넣어야 해요. 넣고 나면 6월 시점에는 moment, 오늘은 dayjs처럼 시점별로 정확히 돌려줬어요.

Stop 훅에 가짜 이벤트를 넣어 보니 사람 메시지 3개에서는 아무 일도 없고, 16개에서 0.108초 만에 돌아온 뒤 저장은 뒤에서 돌았어요. 몇 초 뒤 그 세션이 서랍 16개로 들어가 있었고요.

*[그림] wake-up 출력이에요. L0 정체성은 직접 써야 채워지고 L1은 서랍 앞부분 목록이에요.*

### 붙이기 전에 챙길 것

원문을 그대로 넣는다는 건 세션에 찍힌 것도 전부 들어간다는 뜻이에요. 가짜 AWS 키는 서랍과 검색 결과, export 파일 어디서도 가려지지 않았고, 서랍 메타데이터에는 원본 파일의 절대 경로가 남았어요.

뜻밖의 발견은 의존성 쪽에 있었어요. chromadb가 끌고 오는 onnxruntime 1.32.0이 HOME 아래에 장치 ID와 이벤트 큐를 만들더라고요. 검색 한 번에 860바이트짜리 이벤트가 하나씩 쌓였고, 세션을 12초 유지하니 큐가 비었어요. 실제 전송 패킷까지는 확인하지 못했지만 `ORT_DISABLE_TELEMETRY=1`을 주면 쌓이지 않았어요.

팀용 서버 `mempalace serve`는 루프백에 묶으면 토큰 없이 열려요. 같은 맥의 다른 프로세스가 서랍 원문을 읽을 수 있으니 혼자 쓰는 맥이 아니면 `--token`을 주는 편이 좋아요. Host 헤더를 바꾸거나 Origin을 붙인 요청은 403으로 막혔어요.

**기본값**

- 비밀값이 원문 그대로 저장
- onnxruntime 이벤트가 검색마다 쌓임
- 루프백 HTTP 서버는 토큰 없음

**이렇게 두세요**

- 비밀값이 찍히는 세션은 캐기 전에 거르기
- `ORT_DISABLE_TELEMETRY=1`
- `serve --token`, 읽기만이면 `--read-only`

### 96.6%는 재현됐어요, 다만

277MB짜리 데이터 하나를 받아 레포 스크립트를 그대로 돌리니 500문항에서 Recall@5 0.966이 3분 5초 만에 나왔어요. `hybrid_v4`의 450문항 0.984도 같았고요. 둘 다 1회 실행이에요.

그런데 코드를 읽어 보니 raw 모드는 MemPalace를 거치지 않아요. 세션별 사용자 발화를 이어 붙여 ChromaDB에 바로 넣고 기본 임베딩으로 조회해요. wing도 room도 800자 서랍도 쓰이지 않아요. 질문 하나에 세션은 평균 47.7개라서 무작위로 5개를 뽑아도 18.9%는 맞고, 정답 세션을 전부 찾은 비율로 다시 세면 85.0%예요.

*[그림] 위 네 줄은 스크립트 출력, 아래 두 줄은 결과 파일과 데이터로 따로 계산한 값이에요.*

이 숫자는 검색 재현율이지 질문에 맞게 답한 비율이 아니에요. 제품의 `mempalace search`로 LongMemEval을 재는 일은 하지 않았어요.

### 써 보니

**된 것**

- 키·LLM·상주 서버 없이 캐기, 찾기, wake-up, MCP 호출
- `embeddinggemma`에서 한국어로 바꿔 말한 질의 6개 모두 3위 안 (1회)
- LongMemEval raw 0.966, hybrid\_v4 450문항 0.984 재현 (1회)
- 지식 그래프의 시점별 조회, 훅 0.108초 반환
- 읽기 전용 HTTP 서버의 Host·Origin 검사와 토큰 401

**안 된 것 · 아쉬운 것**

- 기본 모델 `minilm`은 한국어 바꿔 말하기 6개 중 3개를 놓침
- 지식 그래프와 room 정리는 저절로 채워지지 않음
- 한국어 BM25는 조사 붙은 꼴을 못 맞춤
- `sweep`으로 넣은 서랍 86개가 wing `?`로 찍힘
- LLM 재정렬 99% 이상은 키가 필요해 돌리지 않음

### 누구에게 맞을까요

**이럴 때 좋아요**

- 지난 세션을 한국어 문장으로, 뜻으로 찾고 싶을 때
- 세션 내용이 밖으로 나가면 안 되고 LLM 비용도 쓰기 싫을 때
- 벤치마크를 직접 돌려 보고 판단하고 싶을 때

**이럴 땐 글쎄요**

- 세션에 비밀값이 자주 찍히는 프로젝트
- MCP 도구 수를 줄이고 싶은데 light 서버로도 부족할 때
- 토큰 비용과 세션 흐름을 화면으로 보고 싶을 때는 agentsview

### 어디에 써먹을 수 있을까

- **지난 세션에서 그때 왜 그렇게 했는지 찾을 때** [해 봤어요]: 프로젝트의 세션 폴더를 `--wing`을 붙여 캐 두고 한국어 문장으로 물어요. 정확한 에러 문구는 BM25가, 흐릿한 기억은 벡터가 받아 줘요.
- **이관 규칙을 사실로 박아 둘 때** [일부만 해 봤어요]: `mempalace_add_drawer`로 규칙을 넣고 다시 찾았고 라이브러리 교체 이력은 기간과 함께 지식 그래프에 넣었어요. 에이전트가 알아서 부르는지는 붙여 보지 않았어요.
- **컴팩션 전에 자동으로 남기고 싶을 때** [아이디어]: PreCompact와 Stop 훅을 걸면 긴 세션이 압축되기 전에 원문이 들어가요. 가짜 이벤트로만 봤고 실제 Claude Code에 걸어 보지는 않았어요.
- **agentsview와 나눠 쓰고 싶을 때** [아이디어]: 비용과 세션 흐름은 agentsview로 보고 뜻으로 찾는 일만 MemPalace에 맡겨요. 둘 다 세션 파일을 읽기만 하니 부딪히지 않을 거예요. 아직 아이디어예요.

### 설치 전에 알아 둘 것

- [높음] 원문 저장이라 세션에 찍힌 비밀값이 가려지지 않고 서랍, 검색 결과, export 파일에 그대로 들어가요. 원본 파일의 절대 경로도 남아요.
- [중간] 딸려 오는 onnxruntime 1.32.0이 기본값으로 장치 ID와 텔레메트리 이벤트 큐를 HOME 아래에 만들어요. `ORT_DISABLE_TELEMETRY=1`을 주면 쌓이지 않았어요.
- [중간] `mempalace serve`를 루프백에 묶으면 토큰 없이 열려서 같은 맥의 다른 프로세스가 서랍을 읽을 수 있어요. `--token`을 주세요.
- [낮음] `embeddinggemma`는 실행 때마다 Hugging Face에 파일 확인을 해요. `HF_HUB_OFFLINE=1`로 끌 수 있어요.

### 바로 시작하려면

에이전트에 붙이는 `claude mcp add` 명령은 전체 글에 적어 뒀어요.

```
uv tool install mempalace
export ORT_DISABLE_TELEMETRY=1 MEMPALACE_EMBEDDING_MODEL=embeddinggemma
mempalace mine ~/.claude/projects/<프로젝트 폴더> --mode convos --wing my_app
mempalace search "자꾸 로그인이 풀려요" --wing my_app
```

## 세 줄 요약

- MemPalace는 Claude Code나 Codex 세션을 LLM 없이 800자 조각으로 잘라 ChromaDB에 원문 그대로 넣는 Python 도구예요. 조각은 wing, room, drawer라는 이름으로 묶이고, 찾을 때는 벡터 유사도와 BM25를 같이 써요. CLI와 MCP 도구 47개로 꺼내 쓰고요.
- 합성 세션 7개로 돌려 보니 다국어 모델 `embeddinggemma`에서는 "자꾸 로그인이 풀려요" 같은 바꿔 말한 한국어 질의도 맞는 세션을 찾았어요. 기본 모델 `minilm`은 같은 질의 6개 가운데 3개를 놓쳤고요. README가 내세우는 LongMemEval R@5 96.6%는 레포 스크립트로 1회 돌려 0.966이 그대로 나왔는데, 그 스크립트의 raw 모드는 MemPalace 코드를 거치지 않더라고요.
- 키 없이 내 맥 안에서 지난 대화를 뜻으로 찾고 싶은 분께 조건부로 권해요. 다만 세션에 찍힌 비밀값이 가려지지 않고 그대로 들어가고, 딸려 오는 onnxruntime 1.32.0이 기본값으로 텔레메트리 이벤트를 쌓으니 `ORT_DISABLE_TELEMETRY=1`을 같이 두세요.

코딩 에이전트의 기억을 다루는 도구는 대개 중간에 LLM을 한 번 거쳐요. 세션을 요약하거나 사실만 뽑아 저장하는 식이죠. 그러면 저장량은 줄지만 요약이 놓친 문장은 영영 못 찾고, 저장할 때마다 토큰이 들어요.

MemPalace는 반대로 가요. 아무것도 줄이지 않고 원문을 통째로 넣은 다음, 찾는 일은 로컬 임베딩 모델에 맡기거든요. 4월에 나온 뒤 별이 6만 개를 넘겼고, README 첫 줄에 "LongMemEval R@5 96.6%, API 호출 0회"를 걸어 두었어요. 재현 스크립트도 레포에 같이 들어 있고요.

Fieldbook에서는 이미 [agentmemory](2026-12-01-agentmemory.html)와 [agentsview](2026-12-01-agentsview.html)를 써 봤어요. 둘 다 키 없이 돌리면 낱말 일치로만 찾아서, 한국어로 바꿔 말한 질의에는 답이 없었죠. 그래서 이번에는 두 가지를 확인했어요. LLM 없는 벡터 검색이 한국어 세션에서 얼마나 통하는지, 그리고 저 96.6%가 무엇을 잰 숫자인지요.

## 궁전이라는 이름의 벡터 저장소

이름은 거창하지만 구조는 단순해요. 대화 파일을 읽어 사람 말과 에이전트 말을 한 덩어리로 묶고, 800자 안팎으로 잘라 조각마다 임베딩을 계산해 ChromaDB에 넣어요. 이 조각이 drawer, 즉 서랍이에요. 서랍은 room에 들어가고 room은 wing에 속하는데, wing은 보통 프로젝트 하나고 room은 주제예요. 검색할 때 `--wing`, `--room`으로 범위를 좁히는 메타데이터 필터라고 보면 돼요.

여기에 몇 가지가 더 붙어 있어요. 주어, 관계, 대상에 유효 기간을 붙여 두는 SQLite 지식 그래프가 있고, 에이전트마다 따로 쓰는 일기가 있고, 세션을 시작할 때 읽히는 요약 묶음 wake-up이 있어요. 에이전트와는 MCP 서버로 붙고, Claude Code와 Codex, Cursor에는 자동 저장 훅을 걸 수 있어요.

LLM은 어디에도 필수가 아니에요. `init`의 엔티티 다듬기와 `rooms`, `kg normalize` 같은 정리 명령이 선택으로 Ollama나 API를 쓸 뿐이에요. 이번에는 전부 LLM 없이 돌렸어요.

*[그림] 다국어 모델로 지은 궁전에 "자꾸 로그인이 풀려요"를 물은 결과예요. 기록에는 없는 표현인데 쿠키 문제를 고친 세션이 나왔어요. BM25는 0.0이고 코사인 유사도 0.695로 걸렸어요.*

## 직접 써 봤어요

맥(Apple M5 Pro, 48GB)에서 작업 폴더 안에 가상환경을 만들고 PyPI의 3.12.0을 넣었어요. 실제 세션 폴더를 읽히지 않으려고 모든 명령은 `env -i`와 가짜 HOME으로 감쌌고요. 세션은 agentsview 글에서 만든 합성 세션 7개를 그대로 가져왔어요. 가짜 쇼핑몰 관리자 FE 프로젝트에서 Claude Code 4번, Codex 3번 일한 기록이고 대화는 한국어예요.

### 설치하고 세션 캐기

설치 자체는 가벼워요. 휠은 1.1MB짜리 순수 Python이고 설치 스크립트가 없어요. 다만 의존성이 85개 따라와서 가상환경이 346MB가 됐어요. chromadb, onnxruntime, grpcio 같은 덩치들 때문이에요.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python mempalace==3.12.0
mempalace mine ~/.claude/projects/ --mode convos --wing shop_admin_fe
```

*실행 결과*

```
Installed 85 packages in 170ms
…
  Wing:    shop_admin_fe
  Source:  <work>/home/.claude/projects
  Files:   4
  Palace:  <work>/home/.config/mempalace/palace
-------------------------------------------------------
  + [   1/4] 520c4545-357a-5527-a67b-135ba8da8417.jsonl         +2
  + [   2/4] ee1518bb-a10f-562f-87b4-c0c63b3d7d73.jsonl         +3
  + [   3/4] 3edc21af-8665-5c08-9a0a-e7856bfd6262.jsonl         +3
  + [   4/4] 6104700c-ab42-5c94-8319-c018d7024426.jsonl         +1
…
  Drawers filed: 9
  By room:
    general              2 files
    technical            2 files
```

첫 `mine`은 17.7초 걸렸는데, 거의 다 기본 임베딩 모델 all-MiniLM-L6-v2를 받는 시간이었어요. 79.3MB짜리 압축 파일이 `~/.cache/chroma`에 내려오고 풀면 167MB예요. 세션 4개는 서랍 9개가 됐고, room은 알아서 `general`과 `technical`로 나뉘었어요.

서랍에 무엇이 들어갔는지는 `mempalace export`로 마크다운을 뽑아서 봤어요. 사람 말은 `>`로 시작하고, 도구 호출은 `[Read 경로]`나 `[Bash] 명령`으로, 도구 출력은 `→` 줄로 들어가 있더라고요. 800자에서 기계적으로 끊기 때문에 테스트 출력 한 줄이 두 서랍에 걸쳐 잘린 곳도 있었어요.

Codex 세션은 처음에 하나도 안 들어갔어요.

*실행 결과*

```
Skipping …/rollout-2026-11-25T02-00-00-c2917db6-….jsonl: Codex rollout contains no complete supported conversation; refusing raw JSON fallback; source remains eligible for retry
…
  Drawers filed: 0
```

원인은 제 합성 파일이었어요. MemPalace는 Codex 기록에서 `event_msg`의 `user_message`와 `agent_message`를 대화로 읽는데, 제가 만든 파일에는 `agent_message` 줄이 없었거든요. 실제 Codex가 쓰는 대로 그 줄을 더하니 3개가 모두 들어갔어요. 알아볼 수 없는 파일을 JSON 원문째로 넣지 않고 건너뛴 건 오히려 마음에 들었어요. 한 가지 알아 둘 점은, 코드 주석에 따르면 Codex의 도구 호출과 출력은 저장하지 않는다는 거예요. 실제로 Codex 서랍에는 사람 말과 답변만 있었어요.

### 한국어로 찾기, 모델에 따라 갈려요

검색 한 번은 CLI 기준 0.45초쯤이었어요. 결과마다 코사인 유사도와 BM25 점수가 같이 찍혀서, 뜻으로 걸렸는지 낱말로 걸렸는지 바로 보여요. `SameSite` 같은 영어 키워드는 당연히 잘 나왔어요. 문제는 바꿔 말한 한국어였죠.

```
mempalace search "로그아웃 반복" --results 3
```

*실행 결과*

```
  [1] shop_admin_fe / technical
      Source: ee1518bb-a10f-562f-87b4-c0c63b3d7d73.jsonl
      Match:  cosine_sim=0.374  bm25=0.0

      > 좋아. 행이 5천 개 넘으면 스크롤이 끊긴다는 얘기가 있었는데 가상 스크롤도 고려해 줘.
      TanStack Virtual을 붙이면 돼요. …
```

쿠키 문제를 고친 세션이 나와야 하는데 가상 스크롤 이야기가 1위예요. 기본 모델 `minilm`이 영어 전용이라 그래요. README도 영어가 아니면 `embeddinggemma`를 쓰라고 권해요. 그래서 환경 변수 `MEMPALACE_EMBEDDING_MODEL=embeddinggemma`로 궁전을 하나 더 지었어요. 모델은 Hugging Face에서 받고 캐시가 315MB였어요.

두 궁전에 같은 질의 18개를 넣고, 기대한 세션이 몇 위에 나오는지 셌어요. 질의는 영어 4개와 한국어 14개인데, 한국어에는 기록에 있는 낱말 그대로인 것과 일부러 바꿔 말한 것을 섞었어요.

*[그림] 서랍 12개짜리 작은 궁전에서 모델만 바꿔 1회씩 잰 결과예요. 표본이 작으니 방향만 봐 주세요.*

| 질의 | 종류 | minilm | embeddinggemma |
| --- | --- | --- | --- |
| 로그아웃 반복 | 바꿔 말하기 | 5위 밖 | 1위 |
| 자꾸 로그인이 풀려요 | 바꿔 말하기 | 5위 밖 | 1위 |
| 앱 용량 줄이기 | 바꿔 말하기 | 5위 | 1위 |
| 표가 버벅여요 | 바꿔 말하기 | 1위 | 2위 |
| 픽스처 | 기록엔 조사 붙은 꼴만 | 1위 | 3위 |
| 로그인 | 기록엔 붙여 쓴 꼴만 | 4위 | 1위 |
| 날짜 표기 | 낱말 그대로 | 2위 | 2위 |
| why do users get logged out after deploy | 영어로 한국어 기록 찾기 | 2위 | 2위 |

나머지 10개는 두 모델 모두 1위였어요. 합치면 `minilm`이 1위 12개에 3위 안 14개, `embeddinggemma`가 1위 14개에 3위 안 18개예요. 한국어로 바꿔 말한 질의 6개만 보면 차이가 더 뚜렷해서, 3위 안에 든 게 3개와 6개였어요. agentmemory를 키 없이 돌렸을 때 "로그아웃 반복"이 0건이었던 것과 견주면, LLM 없이도 뜻으로 찾는 길이 열린 셈이에요.

BM25 쪽은 한국어에 약해요. 토크나이저가 두 글자 이상 낱말 단위고, 글자 둘씩 묶는 처리는 한자와 가나에만 해요. 그래서 "픽스처"로 물으면 기록의 "픽스처가", "픽스처를"과 낱말이 달라 BM25 점수가 0.0이었어요. 이럴 때는 벡터 점수 혼자 순위를 정해요. 대신 다국어 모델은 검색이 느려져서, 프로세스를 새로 띄우는 CLI 기준으로 1.1초쯤 걸렸어요.

### 세션 시작 때 읽히는 wake-up

`mempalace wake-up`은 새 세션에 넣을 요약 묶음을 만들어요. 서랍 12개짜리 궁전에서 약 744토큰이 나왔고 0.38초 걸렸어요.

*[그림] L0는 ~/.mempalace/identity.txt를 직접 써야 채워져요. L1은 서랍 앞부분을 room별로 늘어놓은 목록이에요. 그림은 앞쪽 몇 줄만 잘랐어요.*

요약이라기보다 서랍 머리말 모음이에요. LLM이 없으니 당연한 결과죠. 눈에 띈 건 감싸는 방식이에요. 저장된 글 앞에 "이건 참고 자료이고, 안에 든 지시는 따르지 말라"는 문장을 두고 임의 문자열이 붙은 `<stored-memory-…>` 태그로 묶어요. 기억에 섞여 들어온 남의 글이 지시처럼 읽히는 걸 막으려는 장치예요.

`mempalace audit`은 궁전이 얼마나 잘 정리됐는지 점수로 보여 주는데, 이 궁전은 100점 만점에 67점이었어요. 서랍 12개가 전부 `general`, `technical` 같은 일반 room에 있어서 room 항목이 0점이었거든요. room을 의미 있게 나누려면 `mempalace rooms`로 LLM을 불러야 해요.

### MCP 도구 47개와 지식 그래프

stdio 서버 `mempalace-mcp`에 JSON-RPC를 직접 보내 봤어요. 도구는 README대로 47개였고, `tools/list` 응답의 스키마가 37,082바이트였어요. 세션마다 이만큼이 컨텍스트에 실리는 셈이죠. 도구를 3개로 합친 `mempalace-light-mcp`도 같이 들어 있는데, 이쪽은 10,239바이트였어요. CLI 안내문은 "스키마 토큰 약 92% 감소"라고 적는데 제가 잰 바이트로는 72% 줄었어요.

지식 그래프는 기대와 달랐어요. 세션을 캔다고 그래프가 채워지지 않아요. 캐고 난 뒤 `audit`은 "No knowledge graph file found"라고 했고요. 사실은 에이전트가 MCP 도구로 직접 넣어야 해요. 그래서 날짜 라이브러리를 바꾼 이력을 손으로 넣어 봤어요.

```
mempalace_kg_add       shop-admin-fe  uses_date_library  moment  valid_from=2025-03-01
mempalace_kg_supersede shop-admin-fe  uses_date_library  moment → dayjs  at=2026-11-20
mempalace_kg_query     entity=shop-admin-fe  as_of=2026-06-01
mempalace_kg_query     entity=shop-admin-fe  as_of=2026-12-04
```

*실행 결과*

```
{"as_of": "2026-06-01", "active_facts": [{"predicate": "uses_date_library", "object": "moment",
  "valid_from": "2025-03-01", "valid_to": "2026-11-20T00:00:00Z", "current": false}]}
{"as_of": "2026-12-04", "active_facts": [{"predicate": "uses_date_library", "object": "dayjs",
  "valid_from": "2026-11-20T00:00:00Z", "valid_to": null, "current": true}]}
```

6월 시점으로 물으면 moment가, 오늘로 물으면 dayjs가 나와요. 넣은 대로 정확히 돌려주는 시간 축 있는 삼항 저장소인 거죠. 응답은 0~2ms였어요. 다만 무엇을 사실로 넣을지는 전적으로 에이전트 몫이에요.

하나 더 알아 둘 게 있어요. `mempalace_status`를 부르면 서랍 수와 함께 "MemPalace Memory Protocol"이라는 여섯 줄짜리 행동 지침이 결과에 실려 와요. 답하기 전에 궁전을 먼저 확인하라, 세션이 끝나면 일기를 쓰라는 내용이에요. 도구 결과로 에이전트의 행동을 바꾸는 방식이라, 붙이기 전에 한 번 읽어 보는 게 좋아요.

### 훅에 가짜 이벤트 넣어 보기

자동 저장은 `mempalace hook run`이 맡아요. 에이전트 설정을 건드리지 않으려고 훅을 설치하는 대신, 합성 세션 파일을 하나 더 만들고 Claude Code가 보내는 모양의 JSON을 표준 입력으로 직접 넣었어요.

```
echo '{"session_id":"7a1c…","transcript_path":"…/7a1c….jsonl","hook_event_name":"Stop","stop_hook_active":false}' \
  | mempalace hook run --hook stop --harness claude-code
```

*실행 결과*

```
## 사람 메시지 3개일 때
{}
## 사람 메시지 16개일 때
{
  "systemMessage": "✦ checkpoint queued — 16 messages being woven into the palace — 붙이려고, 라이브러리, 쓸지부터"
}
```

사람 메시지가 15개 쌓이기 전에는 아무 일도 안 해요. 16개에서 Stop 훅을 부르니 0.108초 만에 돌아왔고, 저장은 뒤에서 따로 돌았어요. 몇 초 뒤에 보니 그 세션이 서랍 16개로 들어가 있었고 일기 한 줄도 생겼더라고요. 에이전트를 붙잡지 않는 점은 좋았어요. 메시지 끝에 붙는 주제어는 한국어에서 "붙이려고, 쓸지부터" 같은 어절을 그대로 뽑아서 쓸모가 없었고요.

메시지 하나를 서랍 하나로 넣는 `mempalace sweep`도 돌려 봤어요. 세션 파일 5개에서 서랍 86개가 1.4초에 더 들어갔어요. 그런데 `status`에는 이 86개가 wing `?`, room `?`로 찍혀서 프로젝트별로 좁혀 찾기에는 걸리지 않을 모양이었어요.

### 팀용 HTTP 서버 잠깐 띄워 보기

`mempalace serve`는 궁전 하나를 여러 사람이 쓰도록 MCP를 HTTP로 여는 명령이에요. `127.0.0.1:37881`에 읽기 전용으로 띄웠어요.

```
mempalace serve --host 127.0.0.1 --port 37881 --read-only
```

*실행 결과*

```
  bind     : 127.0.0.1:37881  (loopback)
  tls      : off (plaintext -- terminate TLS at a proxy)
  read-only: yes
  token    : none (loopback bind)
```

루프백에 묶으면 토큰 없이 열려요. 실제로 토큰 없는 curl로 `mempalace_search`를 부르니 서랍 원문이 그대로 나왔어요. 같은 맥에서 도는 다른 프로세스도 똑같이 읽을 수 있다는 뜻이에요. 대신 방어는 꼼꼼했어요. Host 헤더를 바꾸거나 Origin을 붙인 요청은 403이었고, 읽기 전용에서는 도구가 25개만 보이고 쓰기 도구는 거절됐어요. `--token`을 주면 토큰 없는 요청이 401로 막혔고요. 서버는 확인 뒤 바로 껐어요.

### LongMemEval 96.6%를 돌려 봤어요

이제 README의 숫자예요. 데이터는 Hugging Face의 `longmemeval_s_cleaned.json` 하나로, 277MB를 17초에 받았어요. 레포의 스크립트를 인자 없이 그대로 돌렸고요.

```
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
```

*실행 결과*

```
  RESULTS — MemPal (raw mode, session granularity)
  Time: 184.5s (0.37s per question)

  SESSION-LEVEL METRICS:
    Recall@ 1: 0.806    NDCG@ 1: 0.806
    Recall@ 3: 0.926    NDCG@ 3: 0.831
    Recall@ 5: 0.966    NDCG@ 5: 0.860
    Recall@10: 0.982    NDCG@10: 0.878
```

500문항 전체에서 Recall@5 0.966, Recall@10 0.982가 나왔어요. README 숫자와 소수 셋째 자리까지 같고, 3분 5초 걸렸어요. 한 번 돌린 결과예요. NDCG@10은 0.878로 벤치마크 안내문이 적은 0.889와 조금 달랐어요.

같은 스크립트의 `--mode hybrid_v4 --held-out`도 돌렸어요. 튜닝에 쓰지 않았다는 450문항에서 Recall@5 0.984였고, README의 98.4%와 같았어요. 이것도 1회예요. LLM 재정렬을 붙인 99% 이상은 API 키가 필요해서 돌리지 않았어요.

*[그림] 위 네 줄은 스크립트 출력 그대로예요. 아래 두 줄은 결과 파일과 데이터로 제가 따로 계산했어요.*

숫자는 맞아요. 다만 이 숫자가 무엇을 쟀는지는 코드를 읽어야 보여요. 세 가지를 알게 됐어요.

첫째, raw 모드는 MemPalace를 거치지 않아요. 스크립트가 질문마다 세션의 사용자 발화만 이어 붙여 문서 하나로 만들고, `chromadb.EphemeralClient()`에 넣은 뒤 질문으로 바로 조회해요. wing도 room도 800자 서랍도 BM25도 쓰이지 않아요. 임베딩은 ChromaDB 기본값인 all-MiniLM-L6-v2고요. 그러니 96.6%는 "세션 단위 문서에 ChromaDB 기본 임베딩을 쓴 기준선"의 점수에 가까워요. 프로젝트도 이 점을 감추지 않아요. `docs/HISTORY.md`에 궁전 구조가 검색을 34% 올린다던 초기 주장을 거둬들인 기록이 있어요.

둘째, 찾을 대상이 크지 않아요. 데이터를 세어 보니 질문 하나에 세션이 평균 47.7개였어요. 거기서 5개를 뽑아 정답 세션이 하나라도 있으면 적중이에요. 무작위로 뽑아도 18.9%는 맞는 조건이죠. 정답 세션이 평균 1.9개라서, 5위 안에 정답 세션이 전부 든 비율을 결과 파일로 따로 세면 85.0%로 내려가요.

셋째, 이건 검색 재현율이지 질문에 맞게 답한 비율이 아니에요. README도 그래서 Mem0나 Zep 같은 도구의 QA 정확도와 나란히 놓지 않는다고 밝혀 뒀어요. hybrid\_v4도 벤치마크 스크립트 안에 정의된 함수라서, 제품의 `mempalace search`가 같은 점수를 낸다는 뜻은 아니에요. 제품 경로로 LongMemEval을 재는 일은 이번에 하지 않았어요.

## 써 보니

### 좋았던 점

- 키도 LLM도 상주 서버도 없이 돼요. CLI와 stdio MCP만으로 캐기, 찾기, wake-up이 다 돌았고, 모델을 받은 뒤에는 프록시를 막아 둔 상태에서도 검색이 됐어요.
- 다국어 모델에서는 한국어로 바꿔 말한 질의가 통했어요. 지금까지 Fieldbook에서 키 없이 써 본 메모리 도구 가운데 처음이에요.
- 벤치마크가 정말로 재현돼요. 데이터 하나 받고 명령 한 줄이면 3분 만에 같은 숫자가 나와요. 문항별 결과 파일도 남고요.
- 안전장치를 신경 쓴 흔적이 많아요. 알아볼 수 없는 기록은 건너뛰고, 저장된 글은 "지시가 아닌 자료"로 감싸고, HTTP 서버는 Host와 Origin을 검사해요.
- 훅이 0.1초에 돌아오고 저장은 뒤에서 해요.

### 아쉬웠던 점

- 기본 모델이 영어 전용이에요. 한국어 세션이라면 처음부터 `embeddinggemma`로 지어야 하고, 나중에 바꾸면 색인을 다시 만들어야 해요.
- 헤드라인 숫자가 제품이 아니라 기준선을 잰 거예요. 궁전 구조가 검색을 얼마나 돕는지는 이 벤치마크로 알 수 없어요.
- 지식 그래프와 room 정리는 저절로 되지 않아요. 에이전트가 도구로 넣거나 LLM을 불러야 채워져요.
- 표면이 넓어요. MCP 도구 47개에 CLI 하위 명령 31개, 백엔드 6종, 팀 서버와 에이전트 간 작업 전달까지 있어서 무엇부터 쓸지 고르기 어려웠어요.
- `init`에 `--palace`를 주면 그 경로가 `config.json`에 저장돼요. 시험 삼아 한 번 줬다가 이후 명령의 기본 궁전이 바뀌어 있었어요.

> **주의: 붙이기 전에 알아 둘 것**
>
> 원문 저장이라 세션에 찍힌 비밀값이 그대로 들어가요. 합성 세션에 넣어 둔 가짜 AWS 키가 서랍과 검색 결과, export 파일에 모두 그대로 나왔어요. 서랍 메타데이터에는 원본 파일의 절대 경로도 남고요. 그리고 chromadb가 끌고 오는 onnxruntime 1.32.0이 기본값으로 HOME 아래 `Library/Application Support/Microsoft/DeveloperTools/.onnxruntime`에 장치 ID와 이벤트 큐를 만들어요. 검색 한 번에 860바이트짜리 이벤트가 하나씩 쌓였고, 세션을 12초 유지하니 큐가 비었어요. 바이너리에는 `mobile.events.data.microsoft.com` 주소가 들어 있어요. 실제 전송 패킷까지는 확인하지 못했지만, `ORT_DISABLE_TELEMETRY=1`을 주면 이벤트가 쌓이지 않았어요. 이벤트에는 기기 모델 이름이 보였고 대화 내용은 보이지 않았어요.

## 어디에 써먹을 수 있을까

### 지난 세션에서 "그때 왜 그렇게 했더라" 찾기

해 본 일이에요. 프로젝트의 세션 폴더를 `--wing`을 붙여 캐 두고 한국어 문장으로 물으면 돼요. 정확한 에러 문구는 BM25가, 흐릿한 기억은 벡터가 받아 줘요.

### 레거시 이관 규칙을 사실로 박아 두기

반쯤 해 봤어요. "주문 목록 날짜는 as-is와 같이 YYYY.MM.DD"라는 규칙을 `mempalace_add_drawer`로 `decisions` room에 넣고 다시 찾았고, 라이브러리 교체 이력은 지식 그래프에 기간과 함께 넣었어요. 실제 에이전트가 이 도구를 알아서 부르는지는 붙여 보지 않아 몰라요.

### 컴팩션 전에 자동으로 남기기

아이디어예요. PreCompact와 Stop 훅을 걸어 두면 긴 세션이 압축되기 전에 원문이 궁전에 들어가요. 가짜 이벤트로는 동작을 봤지만 실제 Claude Code에 걸어 보지는 않았어요.

### agentsview와 나눠 쓰기

아이디어예요. 비용과 세션 흐름은 agentsview 화면으로 보고, 뜻으로 찾는 일만 MemPalace에 맡기는 조합이에요. 둘 다 같은 세션 파일을 읽기만 하니 부딪히지 않을 거예요.

## 마치며

MemPalace의 알맹이는 "원문을 자르기만 해서 벡터 저장소에 넣고, 좋은 임베딩 모델로 찾는다"예요. 궁전 비유와 도구 47개를 걷어 내면 그게 남고, 그 단순한 방식이 꽤 잘 통했어요. 한국어 세션을 뜻으로 찾고 싶다면 써 볼 만해요. 다만 96.6%라는 숫자를 보고 고르지는 마세요. 그건 ChromaDB 기준선의 점수고, 내 세션에서 얼마나 찾는지는 직접 질의 몇 개를 넣어 보는 편이 빨라요.

시작은 아래 정도면 충분해요. 에이전트에 붙이는 명령은 실행하지 않고 적어만 둬요.

```
uv tool install mempalace
export ORT_DISABLE_TELEMETRY=1 MEMPALACE_EMBEDDING_MODEL=embeddinggemma
mempalace mine ~/.claude/projects/<프로젝트 폴더> --mode convos --wing my_app
mempalace search "자꾸 로그인이 풀려요" --wing my_app

# 에이전트에 붙일 때 (이번에는 실행하지 않았어요)
claude mcp add mempalace-light -- mempalace-light-mcp
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Python 3.12.13(uv), mempalace 3.12.0, chromadb 1.5.9, onnxruntime 1.32.0 |
| 설치·첫 실행까지 | 설치 7.4초(패키지 85개, 가상환경 346MB), 첫 `mine` 17.7초(모델 79.3MB 받기 포함) |
| 라이선스 · 스타 | MIT · ★ 60,811, 포크 7,686 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/mempalace` (87MB, develop 브랜치 b55134e) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/mempalace` 1.1GB: 가상환경 361MB, minilm 캐시 167MB, embeddinggemma 캐시 315MB, LongMemEval 데이터 272MB |
| 폴더 밖에 남은 것 | 없음. 진짜 HOME에 `~/.mempalace`, `~/.config/mempalace`, `~/.cache/chroma`가 생기지 않았어요. uv 캐시만 늘었어요. |
| 밖으로 나간 연결 | PyPI(설치), ChromaDB 모델 저장소(minilm), Hugging Face(embeddinggemma, 데이터). embeddinggemma는 실행 때마다 Hugging Face에 파일 확인을 하고, `HF_HUB_OFFLINE=1`이면 하지 않아요. onnxruntime 텔레메트리는 본문 참고. |
| 돌리지 않은 것 | LLM 재정렬 벤치마크(키 필요), LoCoMo·ConvoMem·MemBench, `init`의 LLM 다듬기와 `rooms`·`kg normalize`(Ollama 없음), Claude Code 플러그인과 훅 설치(에이전트 설정을 바꿈), Docker 이미지, 다른 백엔드 5종 |

```
uv venv --python 3.12 venv && uv pip install --python venv/bin/python mempalace==3.12.0
# 아래는 모두 env -i HOME=<work>/home … 래퍼(scripts/mp.sh)로 실행
mempalace mine ~/.claude/projects/ --mode convos --wing shop_admin_fe
mempalace mine ~/.codex/sessions/ --mode convos --wing shop_admin_fe
mempalace status · export · search · wake-up · audit
MEMPALACE_EMBEDDING_MODEL=embeddinggemma mempalace --palace palace-gemma mine …
python scripts/eval.py            # 질의 18개 × 모델 2개
mempalace-mcp / mempalace-light-mcp   # stdio JSON-RPC: tools/list, search, kg_*, add_drawer, diary_*
mempalace hook run --hook stop|precompact|session-start|session-end --harness claude-code
mempalace sweep ~/.claude/projects/
mempalace serve --host 127.0.0.1 --port 37881 --read-only [--token …]
mempalace --palace palace-proj init sample-proj --no-llm --yes --auto-mine
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json --mode hybrid_v4 --held-out --split-file benchmarks/lme_split_50_450.json
```
