---
name: mem0
description: mem0(mem0ai/mem0). 대화에서 LLM이 사실 문장만 뽑아 임베디드 Qdrant와 SQLite 이력에 쌓고 벡터·BM25·엔티티 점수로 다시 찾는 Python 메모리 라이브러리. 오픈소스 판을 Ollama(qwen3:8b)로 돌린 결과, add당 LLM 호출 수와 토큰, 한국어 대화가 영어로 저장되는 문제, 임베딩 모델별 한국어 검색, PostHog 텔레메트리 내용, `mem0 init --agent`의 클라우드 키 생성, README 벤치마크가 플랫폼 점수라는 점을 볼 때 읽는다.
aliases: ["mem0", "Mem0", "mem-zero", "멤제로", "mem0ai", "mem0ai/mem0", "Memory.add", "Memory.from_config", "MEM0_TELEMETRY", "mem0 init --agent", "ADDITIVE_EXTRACTION_PROMPT", "use_input_language", "infer=False", "추출형 메모리"]
metadata:
  type: tool
  repo: mem0ai/mem0
  homepage: https://mem0.ai
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, 로컬 LLM, 로컬 검색]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-mem0, 2026-12-08-supermemory]
  goals: [context-cost, llm-app]
  use_when: "앱 안 챗봇·에이전트에 사용자별 기억을 붙일 때, 영어 대화 중심이거나 추출은 직접 하고 `infer=False`로 저장소만 쓸 때. 로컬 qwen3:8b로 영어 질의 7개가 모두 1위였다(기억 24개, 1회)."
  avoid_when: "한국어 대화를 그대로 맡길 때(기억이 영어로 저장되고 nomic-embed-text로 한국어 질의 7개 중 1위 0개), 비밀값이 섞이는 대화, 틀리면 안 되는 사실을 원문 없이 맡길 때, 키 없이 코딩 에이전트 세션을 기억시키려 할 때(플러그인은 플랫폼 키 필요)."
  install_risk: medium
  cost: "기본 설치 19초·125MB(패키지 34개), NLP 포함 320MB(77개), add 1회에 LLM 입력 평균 9,059토큰·14~46초(로컬 qwen3:8b), search 0.02~0.06초, 데이터 1MB(기억 24개)(1회)"
  evidence: one-run
---

## Current picture

- mem0는 대화를 넣으면 LLM이 한두 줄짜리 사실 문장을 뽑고, 그 문장을 임베딩과 함께 벡터 저장소에 넣는 메모리 라이브러리다. 원문 대화는 저장하지 않는다(최근 메시지 10개만 SQLite에 맥락용으로 둔다). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 써 본 것은 오픈소스 라이브러리 `mem0ai` 2.2.1(PyPI 2026-09-25), 클론 cae3d8c, Apache-2.0, 스타 70,045. Apple M5 Pro 48GB, Python 3.12.13, Ollama 0.32.5, LLM `qwen3:8b`, 임베딩 `nomic-embed-text`. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 직접 해 본 것: 가짜 HOME과 `MEM0_TELEMETRY=False`로 합성 대화 6개(영어 2, 한국어 4)를 add, 중복 재입력, `infer=False`, get_all, 질의 14개 search(explain), update, history, delete, 텔레메트리 dry-run(가짜 PostHog 객체, 전송 0건). CLI·플러그인·서버·벤치마크는 돌리지 않았다(키 필요). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `add` 1회에 LLM 호출은 정확히 1회, 임베딩 호출 3회였다. 지시문이 33,653자라 대화 길이와 무관하게 입력이 8,394~9,630토큰(평균 9,059)이었고 68자 인사에도 9,041토큰이 들어갔다(로컬 qwen3:8b, 1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 한국어 대화 3개에서 나온 기억 10개가 모두 영어 문장으로 저장됐다. `use_input_language` 인자가 프롬프트 빌더에 있지만 오픈소스 `Memory.add()`는 넘기지 않고, `custom_instructions`로 지시해도 qwen3:8b는 영어로 썼다(1회). [[korean-search]] [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 검색: 영어 질의 7개는 1위 7개. 한국어 질의 7개는 `nomic-embed-text`로 1위 0개·3위 안 1개, 임베더만 `bge-m3`로 바꾸면 1위 6개·3위 안 7개였다(기억 24개, 1회). [[embeddings]] [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 가장 중요한 주의점: PostHog 텔레메트리가 기본 켜짐이고(`MEM0_TELEMETRY=False`로 끔), 대화 속 비밀값이 기억 문장과 SQLite `messages` 테이블에 가려지지 않고 남으며, `mem0 init`은 에이전트 환경 변수를 보면 클라우드 키를 만든다(코드 확인). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- README의 LoCoMo 92.5·LongMemEval 94.4는 관리형 플랫폼 점수라고 README와 평가 문서가 밝힌다. 이 노드의 로컬 결과와 섞지 않는다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 다른 메모리 방식과의 비교는 [[agent-memory]]에 있다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Add and extraction, Korean, Search, Update history delete, Telemetry, CLI and cloud key, Benchmarks, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 영어 대화에서는 추출과 검색이 모두 맞았다(영어 질의 7개 1위, 숫자·식별자 보존). 한국어에서는 저장 언어가 영어로 바뀌어 다국어 임베딩 없이는 찾지 못했다(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (판정) 한국어 서비스라면 `infer=False`로 문장을 직접 넣고 임베더를 다국어(`bge-m3`)로 고르는 쪽이 현실적이다. BM25와 엔티티는 영어 spaCy 모델 전용이라 한국어 질의에서 BM25 점수가 모두 0.0이었다(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (판정) 원문 없이 사실만 남기는 구조라 추출 오류를 되짚을 수 없다: "매주 화요일 오전 10시"가 3회 중 2회 `every Monday at 10:00 AM`로 저장됐다(로컬 qwen3:8b). 원문 조각을 그대로 넣는 [[mempalace]]에는 없는 위험이다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (판정) 코딩 에이전트 세션 기억 용도로는 맞지 않는다: 라이브러리는 세션을 읽지 않고, Claude Code 플러그인은 플랫폼 API 키를 요구한다(README). 키 없이 세션을 찾으려면 [[mempalace]], [[deja-vu]]. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리 기본 켜짐(끌 수 있음), 실행 중 spaCy 영어 모델과 Hugging Face BM25 모델 자동 다운로드, Qdrant 기본 경로 `/tmp/qdrant`, CLI의 클라우드 키 자동 생성(코드 확인). 순위는 [[cautions-medium-2]] 199·200·208번, [[cautions-low-2]] 459·460·472번. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (판정) 비용: add마다 약 9천 입력 토큰이 고정으로 든다. 턴마다 부르면 대화보다 메모리가 비싸진다. search·update·delete는 LLM 0회(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## What it is

- 레포 구성: Python 라이브러리 `mem0/`, TS SDK `mem0-ts/`, 셀프 호스팅 서버 `server/`(Docker, Postgres pgvector, 대시보드), 플랫폼용 CLI `cli/`, 에이전트 플러그인 `integrations/`, 스킬 `skills/`. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 2026-04 알고리즘 변경(마이그레이션 문서): 추출이 LLM 2회(추출 + ADD/UPDATE/DELETE 판단)에서 1회 ADD 전용으로 바뀌었고, 바뀐 사실은 옛 기억 옆에 새로 쌓인다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 그래프 메모리는 오픈소스에서 제거되어 플랫폼 기능이 됐다(`docs/migration/oss-v2-to-v3.mdx`). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 기본 LLM은 OpenAI `gpt-5-mini`, 기본 임베딩은 `text-embedding-3-small`(README). Ollama·LM Studio 등 공급자를 설정으로 바꾼다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 필수 의존성: `qdrant-client`, `pydantic`, `openai`, `httpx`, `posthog`, `pytz`, `sqlalchemy`, `protobuf`. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 하이브리드 검색에 필요한 것: `mem0ai[nlp]`(spaCy + `en_core_web_sm`)와 `fastembed`(`Qdrant/bm25`). 없으면 벡터 검색만 한다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv` 뒤 `uv pip install --python venv/bin/python mem0ai==2.2.1 ollama`. 패키지 34개, 19초, 125MB. 설치 스크립트 없음. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 하이브리드: `uv pip install "mem0ai[nlp]==2.2.1" ollama fastembed`와 `en_core_web_sm` 3.8.0 휠. 패키지 77개, 320MB. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 설정: `Memory.from_config({"llm": {"provider": "ollama", "config": {"model": "qwen3:8b", "temperature": 0.1, "max_tokens": 2000}}, "embedder": {"provider": "ollama", "config": {"model": "nomic-embed-text", "embedding_dims": 768}}, "vector_store": {"provider": "qdrant", "config": {"collection_name": "...", "path": "data/qdrant", "embedding_model_dims": 768, "on_disk": True}}, "history_db_path": "data/history.db"})`. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 꼭 바꿀 기본값: Qdrant `path` 기본 `/tmp/qdrant`, 이력 DB 기본 `~/.mem0/history.db`, Ollama 임베더 `embedding_dims` 기본 512(nomic-embed-text는 768). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 환경 변수: `MEM0_TELEMETRY=False`, `MEM0_DIR`(기본 `~/.mem0`), `ORT_DISABLE_TELEMETRY=1`(fastembed의 onnxruntime). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 호출: `m.add(messages, user_id="minji")`, `m.search(q, filters={"user_id": "minji"}, top_k=3, explain=True)`, `m.update(id, text=...)`, `m.history(id)`, `m.delete(id)`, `m.get_all(filters=...)`. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Add and extraction

- add 파이프라인(`mem0/memory/main.py`): 새 대화를 임베딩해 기존 기억 10개 조회 → LLM 1회(`ADDITIVE_EXTRACTION_PROMPT`, JSON) → 뽑힌 문장 일괄 임베딩 → MD5 해시 중복 제거 → Qdrant insert와 SQLite history ADD → spaCy 엔티티 연결 → 최근 메시지 저장. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 영어 5턴(506자) 대화에서 기억 5개가 나왔고 어시스턴트의 권고도 기억이 됐다. "December 12"에 연도 2026이 붙었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 인사만 있는 한국어 3턴(68자)은 기억 0개였지만 LLM 호출 1회, 입력 9,041토큰이 들었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `infer=False`는 LLM 0회, 임베딩 1회로 문장을 그대로 넣는다(엔티티 연결은 하지 않는다). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 같은 대화를 다시 넣으면 표현만 다른 중복 기억 3개가 새로 들어갔다. 해시 중복 제거는 글자가 같은 문장만 막는다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- pnpm에서 bun으로 바꿨다는 대화는 새 기억으로 추가됐고 "pnpm을 쓴다"는 옛 기억은 그대로 남았다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 빠진 것: "어제", "CI에서" 같은 맥락(실행마다 다름). 이름 "준호"는 `Joonho`로 바뀌었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- Ollama 공급자는 `format: json`, `temperature 0.1`, `num_predict 2000`, `top_p 0.1`로 호출하고 `num_ctx`나 thinking 옵션은 넘기지 않는다. qwen3:8b는 호출마다 thinking 글 925~3,749자를 따로 냈다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Korean

- 한국어 대화 3개(팀 규칙, 토큰 이전 결정, 패키지 매니저 변경) → 기억 10개 전부 영어. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `generate_additive_extraction_prompt(..., use_input_language=False)`: 켜면 "SAME LANGUAGE" 지시가 붙지만 `Memory.add()`에서 넘기는 곳이 없다(레포 전체 grep). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `custom_instructions`에 "Write every memory in the SAME LANGUAGE as the input messages"를 넣은 실행도 기억 9개가 모두 영어였다(qwen3:8b, 1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 요일 오류: "화요일"이 3회 실행 중 2회 `Monday`로 저장됐다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- BM25용 원형화(`lemmatize_for_bm25`)는 영어 spaCy 모델이라 한국어는 조사 붙은 어절 그대로 통과한다. 엔티티 추출은 한국어 질의 한 문장을 통째로 `TOPIC` 엔티티로 잡았다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Search

- search는 LLM 0회, 임베딩 1~2회, 0.02~0.06초(기억 24개). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 점수: (벡터 + BM25 시그모이드 + 엔티티 가산 최대 0.5) ÷ 켜진 신호의 최댓값. 벡터 점수가 threshold(기본 0.1) 미만이면 제외. `explain=True`가 `semantic_score`, `bm25_score`, `entity_boost`를 돌려준다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 영어 질의 7개: 기본 설치(벡터만) 1위 6개, BM25·엔티티 포함 1위 7개, bge-m3 1위 7개(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 한국어 질의 7개: nomic-embed-text 벡터만 1위 0·3위 안 1, BM25·엔티티 포함 1위 0·3위 안 1, bge-m3 1위 6·3위 안 7(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- nomic-embed-text에서는 하나뿐인 한국어 문장(`infer=False`로 넣은 것)이 한국어 질의 7개 중 3개에서 1위, 나머지 4개에서 3위 안이었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- "자꾸 로그인이 풀려요" → bge-m3에서 `User decided to migrate login tokens from localStorage to HTTP-only cookies...`가 1위. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `ERR_PNPM_OUTDATED_LOCKFILE` 질의는 BM25 0.0이었다(원형화 단계가 밑줄 든 토큰을 버림). 벡터 0.912로 1위. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 패키지 매니저 질의에서 새 기억(bun) 0.797, 옛 기억(pnpm) 0.766으로 둘 다 3위 안에 나왔다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `timestamp`, `reference_date`, `decay` 인자는 "not supported by the OSS Memory SDK" 오류 문구가 코드에 있다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Update history delete

- `update`는 LLM 0회·임베딩 3회, `delete`는 LLM 0회·임베딩 2회. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- `history(id)`는 ADD → UPDATE → DELETE 행을 old_memory/new_memory와 함께 돌려준다. 삭제 뒤에도 문장이 history 테이블에 남는다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 삭제 뒤 `get(id)`는 `null`, 검색에도 나오지 않았다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Telemetry

- `mem0/memory/telemetry.py`: `MEM0_TELEMETRY` 기본 "True", 호스트 `https://us.i.posthog.com`. `mem0.init` 등 수명 주기 이벤트는 100%, add·search 등은 10% 표본(`MEM0_TELEMETRY_SAMPLE_RATE`). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- dry-run으로 본 이벤트 속성: 설치별 UUID(`distinct_id`), client_version, python_version, os, os_version(커널 문자열), machine, collection 이름, vector_size, vector_store·llm·embedding_model 클래스 이름, memory_id, `encoded_ids.user_id`(솔트 없는 MD5). 기억 내용·질의 문장은 없었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 텔레메트리가 켜져 있으면 `~/.mem0/migrations_qdrant`에 별도 Qdrant 저장소가 생기고, 첫 add 때 `https://raw.githubusercontent.com/mem0ai/mem0/main/mem0/memory/oss_notices_config.json`을 받으려 한다(사용자 절반에게 로그 안내를 띄우는 장치, 현재 문구는 비어 있고 disabled). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 끄면 PostHog 객체를 만들지 않는다. 그래도 `~/.mem0/config.json`(user_id UUID)은 생긴다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- fastembed의 onnxruntime이 HOME에 `Library/Application Support/Microsoft/DeveloperTools/.onnxruntime/deviceid`와 이벤트 DB를 만들었다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## CLI and cloud key

- (코드 확인, 실행 안 함) `mem0` CLI의 백엔드는 플랫폼뿐이다(`cli/python/src/mem0_cli/backend/platform.py`). 로컬 라이브러리와 무관하다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (코드 확인) `mem0 init --agent`는 `POST https://api.mem0.ai/api/v1/auth/agent_mode/`로 이메일 없이 키를 만든다. 네트워크당 하루 5회 제한 문구가 있다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (코드 확인) 플래그 없이 `mem0 init`만 쳐도 `CLAUDECODE`, `CLAUDE_CODE`, `CURSOR_AGENT`, `CODEX_CLI` 등 환경 변수가 있으면 에이전트 맥락으로 보고, 유효한 키가 없을 때 새 키를 만든다(`agent_detect.py`, `init_cmd.py`). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (코드 확인) 설정 저장 때 `plugin_sync.sync_api_key`가 `~/.claude/settings.json`의 `env.MEM0_API_KEY`와 `~/.zshrc`·`~/.bashrc`·`~/.bash_profile`의 기존 `export MEM0_API_KEY=` 줄을 새 키로 바꾼다(없는 항목은 만들지 않음). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- Claude Code 플러그인(`integrations/claude-code-plugin`, 훅 + MCP 서버)은 README가 Mem0 Platform API 키를 전제로 한다. 키 필요로 돌리지 않았다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Benchmarks

- README 표: LoCoMo 92.5, LongMemEval 94.4, BEAM(1M) 64.1, BEAM(10M) 48.6. 표 아래와 `docs/core-concepts/memory-evaluation.mdx`에 "Scores reflect Mem0's managed platform, which includes proprietary optimizations not available in the open-source SDK"라고 적혀 있다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 평가 도구는 별도 레포 `mem0ai/memory-benchmarks`이고 OSS 경로도 OpenAI 키를 요구한다(문서). 재현하지 않았다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Limits and gotchas

- 기본 설치에서는 "spaCy is not installed", "fastembed not installed - BM25 keyword search disabled" 경고가 뜨고 벡터 검색만 한다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- spaCy 영어 모델이 없으면 mem0가 실행 중 `spacy.cli.download("en_core_web_sm")`을 부른다. Ollama 임베더는 모델이 없으면 묻지 않고 pull한다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- fastembed BM25 모델은 `/tmp/fastembed_cache`에 받는다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 추가만 하는 구조라 중복과 낡은 사실이 쌓이고 정리 명령이 없다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 여러 작업이 같이 쓰는 Ollama에서는 대기열 때문에 add 1회가 53~523초까지 늘었다. 전용 인스턴스에서 14~46초. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Security and privacy

- 가짜 키 `sk-test-...`가 기억 문장으로 뽑혀 저장됐고 `sk-test` 검색에서 1위로 나왔다. 원문 메시지도 SQLite `messages` 테이블(범위별 최근 10개)에 남는다. 지시문에 비밀값을 거르라는 내용이 없다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 셀프 호스팅 서버의 compose는 uvicorn을 `0.0.0.0`에 묶고 `MEM0_TELEMETRY` 기본 true, 인증은 기본 켜짐(`AUTH_DISABLED` 기본 false)이다(파일 확인, 실행 안 함). [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Use cases

- 앱 안 챗봇에 사용자별 기억: 세션 끝에 add 1회, 다음 대화 앞에 search 결과를 프롬프트에(흐름은 해 봄). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (아이디어) 턴마다가 아니라 세션 단위로 add를 불러 9천 토큰 고정비를 줄인다. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 추출은 직접 하고 `infer=False`로 저장소·이력만 쓰기(해 봄: 한국어 문장이 그대로 저장됨). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] 작업에서 화면별 결정을 `run_id`로 쌓기. 근거가 되는 결정은 `infer=False`로 원문 그대로. [source: 2026-12-04-mem0 | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[mempalace]], [[claude-mem]], [[engram]], [[deja-vu]], [[hybrid-search]], [[korean-search]], [[embeddings]]. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- [[supermemory]] 같은 합성 대화 8개와 질의 14개로 1회씩 견준 메모리 API. 한국어 1위는 bge-m3끼리 비슷했고(mem0 6/7, supermemory Haiku 6/7), supermemory는 Haiku를 붙였을 때만 바뀐 사실에 `updates` 관계를 달았다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
