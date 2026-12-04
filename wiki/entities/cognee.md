---
name: cognee
description: Cognee(topoteretes/cognee). 글을 조각내 벡터로 넣는 동시에 엔티티·관계를 뽑아 그래프로 쌓고 remember/recall/improve/forget으로 쓰는 Python 메모리 플랫폼. 키 없는 GLiNER 추출과 로컬 Ollama qwen3:8b 추출로 같은 문서를 넣었을 때 그래프에 무엇이 들어가는지, 한국어 엔티티, 빈 그래프인데 Success가 나오는 경우, 텔레메트리 기본값, Claude Code·Codex 플러그인이 기록하는 것을 볼 때 읽는다.
aliases: ["cognee", "Cognee", "코그니", "topoteretes/cognee", "cognee-cli", "cognee[gliner]", "cognee-memory", "cognee-mcp", "remember recall improve forget", "GLiNER 추출", "gliner2.5-base-v1", "pplx-embed-v1-0.6b", "Ladybug", "LLM_ARGS think false", "TELEMETRY_DISABLED", "Got it."]
metadata:
  type: tool
  repo: topoteretes/cognee
  homepage: https://www.cognee.ai
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, 지식 그래프, 로컬 LLM, Claude Code]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-cognee]
  goals: [context-cost, llm-app]
  use_when: "문서 속 사람·모듈·결정의 관계를 그래프로 뽑아 앱에서 물어야 하고, 구조화 출력이 되는 LLM을 쓸 수 있을 때. 생각을 끈 로컬 qwen3:8b는 세 문단 자료에서 핵심 관계를 영어·한국어 모두 뽑았다(1회)."
  avoid_when: "키 없이 믿을 만한 그래프를 기대할 때(GLiNER 길은 원문에 없는 관계를 넣고 한국어 엔티티에 조사가 붙음, 1회), 구절 검색만 필요할 때(qmd가 가볍다), 코딩 에이전트에 가벼운 세션 기억만 붙일 때(engram·deja-vu)."
  install_risk: medium
  cost: "기본 설치 35.6초(패키지 167개, 가상환경 1.1GB), gliner extra 뒤 1.9GB, 모델 두 개 1.4GB, GLiNER 첫 remember 701.1초(내려받기 포함) 뒤 문서당 11.5~12.0초, qwen3:8b 문서당 15.7~24.9초, recall 9.6~20.9초(1회)"
  evidence: one-run
---

## Current picture

- Cognee는 넣은 글을 조각내 임베딩하고(여기까지만 끝나도 구절 검색이 됨), 이어서 추출기가 조각마다 엔티티와 관계를 뽑아 그래프에 넣는 Python 메모리 플랫폼이다. 동작은 `remember`, `recall`, `improve`, `forget` 넷이고 예전 add/cognify/search도 남아 있다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 써 본 버전은 PyPI 1.6.11, 클론 f63e43e, Apache-2.0, 스타 33,832. macOS Apple M5 Pro 48GB, Python 3.12.13, 가짜 HOME과 `TELEMETRY_DISABLED=1`로 실행. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 기본 저장소는 모두 파일이다: SQLite(메타데이터), LanceDB(벡터), 그래프 DB는 Kuzu가 아니라 `ladybug==0.22.3`(로그에 `LadybugAdapter`). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 자료는 가상의 프런트엔드 팀 이야기 세 문단(영어, 한국어, 섞어 쓴 글), 질문 넷, 실행마다 1회. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 키 없는 GLiNER 길: 노드 43·간선 62, 엔티티 19개. 한국어 엔티티는 `김다니엘이`, `박민아는`, `서울 사무실에서`처럼 조사가 붙었고 한국어 문서에서 나온 관계는 없었다. 원문에 없는 `daniel kim --born_in--> seoul`, `sora lee --acquired--> playwright`와 원문과 반대인 `team --uses--> cypress`가 들어갔다. [[korean-search]] [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 로컬 Ollama `qwen3:8b` 기본 설정: 세 문서 모두 `Success`였지만 그래프에는 세 번째 문서의 엔티티 4개뿐(노드 16·간선 18). 문서마다 `litellm_native validation retry 1/3` 경고만 있었다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- `LLM_ARGS={"think":false}`를 주자 노드 45·간선 73, 엔티티 21개, 한국어 조사가 떨어지고 `daniel kim --wrote--> payment adapter`, `결제 어댑터 --depends_on--> 토스페이먼츠 sdk` 같은 관계가 영어·한국어 모두 나왔다. 한글 이름과 영문 이름은 한 노드로 합쳐지지 않았다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 가장 중요한 주의점: 텔레메트리가 기본 켜짐(`https://test.prometh.ai`, 코드 확인), 추출이 비어도 성공으로 끝남, 플러그인은 도구 출력까지 기본 저장하고 키가 없으면 `claude -p`로 그래프를 만든다(코드 확인, 미실행). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 다른 메모리 방식과의 비교는 [[agent-memory]]에 있다. [source: 2026-12-04-cognee | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, UI, Agent plugins (docs-only), Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 그래프의 품질이 추출기에 통째로 달려 있다. 같은 세 문서에서 GLiNER는 "누가 결제 어댑터를 썼나" 관계를 놓치고 없는 관계를 넣었고, 생각을 끈 `qwen3:8b`는 그 관계를 뽑았다(1회). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (판정) "키 없이 된다"는 구절 검색까지만 믿는다: 키 없는 `recall`은 답이 아니라 질문·구절·엔티티를 묶은 프롬프트를 돌려주고, `-t CHUNKS -k 1`에서 한국어 질문에 한국어 문서가 1위였다(1회). 그 용도면 [[qmd]]가 훨씬 가볍다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (판정) 새 LLM을 붙이면 `Success`를 믿지 말고 그래프를 꺼내 확인한다: `qwen3:8b` 기본 설정에서 세 문서 중 둘이 엔티티 없이 통과했다(1회). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (판정) 코딩 에이전트 세션 기억으로는 과하다: 가상환경 1.9GB에 모델 1.4GB이고, 플러그인은 서버와 관찰자 프로세스를 띄운다(코드 확인). 가벼운 대안은 [[engram]], [[deja-vu]]. 관계 그래프 계열의 다른 선택은 [[graphiti]]. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리 기본 켜짐(끌 수 있음), HOME에 모델 캐시 1.4GB와 onnxruntime `deviceid`, UI 런처가 소스 zip을 받고 `npm install` 뒤 브라우저를 연다. 순위는 [[cautions-medium-2]] 201·209·213·214·215번, [[cautions-low-2]] 447·448·449번. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## What it is

- 추출기는 LLM이 기본이고, `LLM_API_KEY`가 없으면 로컬 GLiNER 모델 `fastino/gliner2.5-base-v1`(746MB)이 대신한다. README는 이 추출기를 데모라고 부르고 정확한 버전은 따로 문의하라고 적는다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 키 없을 때 임베딩은 fastembed의 `perplexity-ai/pplx-embed-v1-0.6b`(685MB, 다국어)다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- `cognee[gliner]` extra 없이 GLiNER 길을 타면 실행 중인 환경에 torch와 gliner2를 스스로 pip 설치한다(`cognee/tasks/graph/gliner_demo/install.py`, 코드 확인, 미실행). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- `recall`은 검색 방식을 규칙으로 고르고 기본은 `HYBRID_COMPLETION`이다. `-t`로 `CHUNKS`, `CHUNKS_LEXICAL`, `GRAPH_COMPLETION` 등을 고정할 수 있다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- Postgres, Neo4j 등 서버형 저장소 설정과 MCP 서버(`cognee-mcp`), Docker 배포가 있지만 써 보지 않았다. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## How to run

- `uv venv --python 3.12 .venv` → `uv pip install --python .venv/bin/python "cognee[gliner]"` → `export TELEMETRY_DISABLED=1`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 모델 없는 확인: `cognee-cli demo` (미리 만든 그래프 47 노드·86 간선을 불러와 `CHUNKS_LEXICAL` 키워드 검색 두 번, 32.2초). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 넣기와 꺼내기: `cognee-cli remember corpus/01-migration-en.txt -d lumen`, `cognee-cli recall "Who wrote the payment adapter?" -d lumen -k 3`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 저장 위치는 `DATA_ROOT_DIRECTORY`, `SYSTEM_ROOT_DIRECTORY`로 옮긴다(실험마다 따로 둠). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- Ollama: `LLM_PROVIDER=ollama`, `LLM_MODEL=qwen3:8b`, `LLM_ENDPOINT=http://127.0.0.1:11434`, `LLM_API_KEY=ollama`, `EMBEDDING_PROVIDER=ollama`, `EMBEDDING_MODEL=nomic-embed-text`, `EMBEDDING_ENDPOINT=http://<host>/api/embed`, `EMBEDDING_DIMENSIONS=768`, `HUGGINGFACE_TOKENIZER=nomic-ai/nomic-embed-text-v1.5`, 그리고 `LLM_ARGS={"think":false}`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 세션 기억은 CLI `remember`에 옵션이 없어 Python으로: `await cognee.remember(text, dataset_name="lumen", session_id="sess-2026-12-04")`, `await cognee.improve(dataset="lumen", session_ids=["sess-2026-12-04"])`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 그래프 내보내기: `await cognee.visualize_graph(out, dataset="lumen", full=True)`. 지우기: `cognee-cli forget --dataset lumen`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 연결 검사가 30초에 실패하면 `COGNEE_SKIP_CONNECTION_TEST=true`. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Observed results

- LLM을 붙인 `recall` 네 질문 중 셋이 맞았다(15.3~20.9초). "결제 어댑터는 누가 작성했나요?"에는 `Got it.`이 돌아왔다. 이 문구는 `cognee/infrastructure/session/session_turn.py`의 `DEFAULT_NO_ANSWER_ACK`이고 원인은 확인하지 못했다. LLM이 답한 일곱 번 중 두 번이 `Got it.`이었다(1회씩). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 세션 저장은 4.4초. 그 뒤 세션의 질문·답과 요약이 그래프로 옮겨져 노드 45→80, 간선 73→169. `improve` 아홉 단계 중 일곱이 completed/already_completed, 둘(`update_user_preferences`, `build_truth_subspace`)은 skipped. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 옮겨진 문서에 교훈을 넣기 전의 질문 "flaky checkout test"와 모델이 추측한 답(실제 원인과 다름)이 그대로 들어갔다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- `forget` 뒤 그래프는 노드 0·간선 0. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- cognee는 `qwen3:8b`가 구조화 그래프 추출용으로 검증되지 않았다고 경고한다. `docs/ollama_models.md`가 권하는 것은 Llama 3.1·3.2·3.3, Qwen 2.5 계열. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## UI

- `cognee-cli -ui`는 GitHub에서 해당 버전 소스 zip을 받아 프런트엔드를 꺼내고 `npm install` 뒤 브라우저를 여는 것이 기본이다(`cognee/api/v1/ui/ui.py`, 코드 확인). 그대로는 실행하지 않았다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 대신 `cognee-frontend`를 `npm ci --ignore-scripts`(9.4초, 599MB)로 깔고 `python -m uvicorn cognee.api.client:app --host 127.0.0.1 --port 37905`와 `COGNEE_BACKEND_URL=http://127.0.0.1:37905 next dev --turbopack -H 127.0.0.1 -p 37906`으로 띄웠다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 로컬 로그인은 `default_user@example.com` / `default_password`(`DEFAULT_USER_PASSWORD`). Overview의 사용량·비용 카드는 "Cognee Cloud feature" 안내이고, 로컬에서 쓴 것은 Datasets, Graph, Search. Graph 화면은 출처별로 노드를 묶어 보여 준다. UI는 어두운 테마뿐이다. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Agent plugins (docs-only)

- 설치하지 않고 `topoteretes/cognee-integrations` a344fdd 코드를 읽었다. 아래는 모두 코드 기준이다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- Claude Code 플러그인 `cognee-memory` 1.8.15는 훅 이벤트 8개(SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop, StopFailure, PreCompact, SessionEnd)에 명령 11개를 건다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 프롬프트 4,000자, 도구 입력 4,000바이트, 도구 출력과 답변 8,000바이트까지 저장한다. 5자 넘는 프롬프트마다 recall을 돌려 최대 9,000자를 넣는다. 끄는 스위치는 `COGNEE_CAPTURE=false`. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 기본은 로컬 모드: `~/.cognee-plugin/venv`에 `cognee==1.6.6`을 스스로 설치하고 `localhost:8011`에 서버를 띄워 기본 계정으로 로그인한다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- LLM 키가 없고 `claude` 명령이 있으면 관찰자가 cognee의 LLM 호출을 `claude -p --safe-mode`(기본 모델 haiku)로 바꾼다. `COGNEE_LLM_OBSERVER=false`로 끈다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- Codex 플러그인은 `~/.codex/config.toml`의 `[features] hooks = true`가 필요하고 훅 이벤트 6개를 건다. 관찰자가 없어 로컬 모드에 LLM 키가 필요하다. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Limits and gotchas

- 여러 작업이 함께 쓰는 Ollama에서 임베딩 모델이 올라오지 않아 `Embedding connection test timed out after 30s`가 났고, 임베딩 전용 Ollama를 따로 띄워 풀었다(환경 사정). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 같은 대상의 한글·영문 표기(`daniel kim`/`김다니엘`, `payment adapter`/`결제 어댑터`)가 다른 노드로 남는다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 무겁다: 가상환경 1.9GB, 가짜 HOME 1.4GB(모델), UI 복사본 879MB. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 문서 세 개, 질문 네 개, 실행마다 1회라 큰 자료에서의 품질·속도는 모른다. README의 BEAM 점수(0.79/0.67)는 재현하지 않았고 조건이 다르다. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리 기본 켜짐: `cognee/shared/utils.py`는 `TELEMETRY_DISABLED`가 없고 `ENV`가 test/dev가 아니면 이벤트를 `https://test.prometh.ai`로 보낸다. 익명 ID, `~/.cognee/.persistent_id`의 기기 ID, API 키 해시 추적값이 함께 가고 데이터셋 이름·세션 ID는 지문으로 바꾼다고 적혀 있다(코드 확인, 꺼 둔 채로만 실행해 전송은 보지 않음). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 의존성 onnxruntime이 HOME 아래 `Library/Application Support/Microsoft/DeveloperTools/.onnxruntime/deviceid`를 만들었다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 내보낸 그래프 HTML은 d3를 `d3js.org`에서, 글꼴을 Google Fonts에서 불러온다. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 진짜 HOME의 `~/.cognee`는 만들어지지 않았다(가짜 HOME 사용). [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Use cases

- 결정 기록·이전 계획·담당자 메모를 넣고 관계로 묻기(세 문단 규모로 해 봄). [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (아이디어) 레거시 화면이 기대는 API·공통 모듈을 문서에서 뽑아 이전 순서를 정하는 데 쓰기. 추출 결과 검토와 한글·영문 이름 통일 규칙이 먼저 필요하다. [[legacy-modernization]] [source: 2026-12-04-cognee | as-of: 2026-12-04]
- (해 보지 않음) 플러그인으로 코딩 에이전트 세션 기억. [source: 2026-12-04-cognee | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[graphiti]], [[mempalace]], [[engram]], [[deja-vu]], [[qmd]], [[korean-search]], [[hybrid-search]], [[embeddings]], [[claude-code]], [[codex]], [[mcp]]. [source: 2026-12-04-cognee | as-of: 2026-12-04]
