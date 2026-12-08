---
name: graphiti
description: Graphiti(getzep/graphiti). 글(에피소드)에서 LLM이 엔티티와 사실을 뽑아 그래프 DB에 쌓고, 사실마다 valid_at·invalid_at 유효 기간과 출처 에피소드를 붙여 바뀐 사실을 지우지 않고 닫아 두는 시간 지식 그래프 Python 라이브러리(Zep의 엔진). FalkorDB + 로컬 Ollama(qwen3:8b, nomic-embed-text)로 한국어·영어 메모를 넣은 결과, 무효 처리와 검색 필터, 생각 모드 실패, 참고 MCP 서버의 인증 없음, 텔레메트리 opt-out을 볼 때 읽는다.
aliases: ["graphiti", "Graphiti", "그래피티", "graphiti-core", "getzep/graphiti", "Zep", "Zep Graphiti", "시간 지식 그래프", "temporal knowledge graph", "context graph", "bi-temporal", "valid_at", "invalid_at", "add_episode", "OpenAIGenericClient", "Graphiti MCP", "search_memory_facts", "add_memory", "GRAPHITI_TELEMETRY_ENABLED"]
metadata:
  type: tool
  repo: getzep/graphiti
  homepage: https://help.getzep.com/graphiti
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, 지식 그래프, MCP, 로컬 LLM]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-graphiti]
  goals: [context-cost, llm-app, mcp-integration]
  use_when: "사실이 시간에 따라 바뀌고 '지금 무엇이 참인지'와 '그때 무엇이 참이었는지'를 둘 다 물어야 하는 기억을 직접 만들 때. 로컬 qwen3:8b + FalkorDB로 한국어·영어 메모 4개에서 옛 사실 3개가 정확한 날짜로 무효 처리됐고 과거 시점 필터 검색이 됐다(1회)."
  avoid_when: "지난 코딩 세션의 에러 메시지·고친 파일을 다시 찾는 용도(원문을 사실 문장으로 줄이고 넣을 때마다 LLM을 2~6번 부른다), 설치만 하면 에이전트에 붙는 완제품을 기대할 때, 생각 모드를 끌 수 없는 로컬 모델(사실 추출 2번 중 2번 빈 응답), 참고 MCP 서버를 내 맥 밖으로 열어야 할 때(인증 없음)."
  install_risk: medium
  cost: "설치 2.9초(패키지 34개, 가상환경 78MB) + FalkorDB 이미지 773MB + qwen3:8b 5.2GB·nomic-embed-text 274MB. 메모 하나에 LLM 호출 2~6번, 생각 모드 끔 기준 메모 3개 51.8초, 검색 21~56ms, MCP tools/list 27,851바이트(13개)(1회)"
  evidence: one-run
---

## Current picture

- Graphiti는 넣어 준 글(에피소드)에서 LLM이 엔티티와 그 사이의 사실(간선)을 뽑아 그래프 DB에 쌓는 Python 라이브러리다. 사실마다 `valid_at`·`invalid_at`·`created_at`·`expired_at`과 출처 에피소드가 붙고, 새 사실이 옛 사실을 뒤집으면 옛 사실을 지우지 않고 `invalid_at`을 닫는다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- README는 Graphiti를 메모리 제품이 아니라 그래프를 짓는 프레임워크라고 적는다. 사용자·권한·수집은 직접 만들어야 하고 그것이 들어 있는 것이 유료 서비스 Zep이다. 그래프 DB(Neo4j, FalkorDB, Amazon Neptune, 임베디드)와 LLM·임베더를 직접 붙인다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 써 본 조건: graphiti-core 0.32.1(클론 736cc2a), FalkorDB 컨테이너(127.0.0.1), Ollama OpenAI 호환 주소의 `qwen3:8b` + `nomic-embed-text`, 키 없음, 지어낸 한국어·영어 메모 4개. Apache-2.0, 스타 33,298. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 결과: 엔티티 6개·사실 7개가 생겼고 3개가 무효가 됐다. `민지가 서울에 살아요`는 이사 메모 날짜 2026-11-20에, `프런트엔드 팀의 테스트 러너는 Jest예요`는 2026-10-15에 `invalid_at`이 찍혔다(로컬 qwen3:8b, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 영어 메모의 `the frontend team`·`Minji`가 한국어 엔티티 `프런트엔드 팀`·`민지`에 합쳐졌고, 영어로 쓴 Vitest 메모가 한국어 Jest 사실을 닫았다(1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드(thinking)를 켠 `qwen3:8b`로는 둘째 메모의 사실 추출(`ExtractedEdges`)이 2번 중 2번 `EmptyResponseError: LLM returned an empty response`로 실패했다(490.6초, 464.9초). Ollama 로그에 그 요청이 18,040토큰에서 끝났고 `OpenAIGenericClient` 기본 `max_tokens`는 16,384다(추정: 추론이 한도를 다 씀). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드를 끄니(SDK 호출에 `reasoning_effort="none"`을 끼움) 메모 3개가 51.8초, LLM 호출 15번, 실패 0, Pydantic 스키마 불일치 0건이었다(`json_schema` 모드, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 기본 검색 `graphiti.search()`는 무효가 된 사실을 걸러 주지 않는다. `프런트엔드 팀 테스트 러너` 질의의 1위가 이미 끝난 Jest 사실이었고 영어 문장으로 저장된 Vitest 사실은 상위 5개에 없었다. `SearchFilters`에 `invalid_at IS NULL` 조건을 주면 빠진다(사실 7개짜리 그래프, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 가장 중요한 주의점: 참고 MCP 서버(`mcp_server/`)에는 인증·권한이 없다. 인증 헤더 없이 도구 13개(`clear_graph`, `delete_episode` 포함)가 호출되고 `group_id`만 바꾸면 다른 그룹의 원문이 읽혔다. 텔레메트리(PostHog)는 기본 켜짐이고 `GRAPHITI_TELEMETRY_ENABLED=false`로 끈다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 다른 메모리 방식과의 비교는 [[agent-memory]]. 유효 기간이 붙는 지식 그래프는 [[mempalace]]에도 있지만 거기서는 에이전트가 사실을 직접 넣어야 하고, Graphiti는 LLM이 뽑고 부딪힘도 LLM이 판단한다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Structured output with a small model, Invalidation observed, Search, MCP server, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 바뀌는 사실의 이력이 필요한 기억에는 맞다. 로컬 8B 모델과 한국어 메모로도 옛 사실 3개가 정확한 날짜로 닫혔고, 2026-10-01·11-01·12-01 기준 검색이 각각 서울+Jest, 서울+Vitest, 부산+Vitest를 돌려줬다(메모 4개, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (판정) 넣으면 알아서 되는 도구는 아니다: 생각 모드를 켠 채로는 사실 추출이 2번 중 2번 실패해 호출을 감싸야 했고, 기본 검색은 무효 사실을 섞어 돌려줘 필터를 직접 줘야 했다(1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (판정) 코딩 세션 기억(에러 메시지·고친 파일 찾기)에는 원문을 색인하는 [[agentmemory]]·[[mempalace]]가 싸고 정확하다. Graphiti는 원문을 사실 문장으로 줄이고 메모 하나에 LLM을 2~6번 부른다(1회). 같은 과제로 나란히 잰 적은 없다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리가 기본 켜짐(끌 수 있음), 참고 MCP 서버에 인증이 없음(기본 host는 `127.0.0.1`), 그래프 DB 이미지 773MB와 모델 5.2GB가 필요하다. 라이브러리 설치 자체는 설치 스크립트 없이 가상환경 안에서 끝났다. 순위는 [[cautions]] 35번, [[cautions-medium-2]] 205·210·216번, [[cautions-low-2]] 465·466번. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (판정) 비용: 생각 모드 끔 기준 메모 하나 9.6~26.4초(LLM 4~6번), 검색 21~56ms. 생각 모드 켬 기준 메모 하나 45.8~206.4초(공유 Ollama 대기 시간 포함), MCP `add_memory` 한 번 290.8초(1회). 토큰 집계는 `OpenAIGenericClient`에서 0으로만 나와 재지 못했다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## What it is

- 에피소드가 들어오면 LLM이 엔티티를 뽑고(`ExtractedEntities`), 기존 엔티티와 같은지 가리고(`NodeResolutions`), 사실을 뽑고(`ExtractedEdges`), 기존 사실과 같은지·뒤집는지 판단한다(`EdgeDuplicate`). 뒤집는다고 판단된 옛 사실의 `invalid_at`에 새 사실의 `valid_at`을 적는다(코드 `utils/maintenance/edge_operations.py`). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `valid_at`·`invalid_at`은 사실이 세상에서 참이던 기간, `created_at`·`expired_at`은 Graphiti가 기록하고 무효로 표시한 시각이다. README는 이를 bi-temporal이라 부른다. 에피소드의 `reference_time`이 기준 날짜가 된다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 검색은 LLM을 거치지 않고 임베딩 코사인 유사도 + BM25(+ 그래프 거리)를 RRF로 섞는다(`EDGE_HYBRID_SEARCH_RRF`). [[hybrid-search]] [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 뒤집힘 판단 프롬프트(`prompts/dedupe_edges.py`)는 날짜가 최근이라는 이유만으로 모순으로 보지 말고 명시적 종료·교체·상호 배타 표현이 있을 때만 모순으로 보라고 적는다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- README에 따르면 LLM 기본은 OpenAI이고 Anthropic·Gemini·Groq, OpenAI 호환 주소(Ollama, vLLM, llama.cpp, LM Studio)를 지원한다. 구조화 출력을 잘 지키는 모델을 권하고 작은 모델은 스키마에 안 맞는 출력으로 실패하기 쉽다고 경고한다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 레포에는 참고 구현 MCP 서버 `mcp_server/`(1.1.5)와 REST 서버 `server/`가 같이 있다. README는 둘 다 프로덕션용이 아니라고 적는다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## How to run

- 그래프 DB: `docker run -d -p 127.0.0.1:37907:6379 falkordb/falkordb:latest`(이미지 773MB). 데이터를 남기려면 `/var/lib/falkordb/data`에 볼륨을 붙인다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 설치: `uv venv --python 3.12 .venv` 뒤 `uv pip install --python .venv/bin/python -e "repos/graphiti[falkordb]"` 2.9초, 패키지 34개, 78MB. 설치 스크립트 없음. PyPI로는 `pip install "graphiti-core[falkordb]"`(README). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 텔레메트리 끄기: `export GRAPHITI_TELEMETRY_ENABLED=false`. 가짜 HOME에 `~/.cache/graphiti/telemetry_anon_id`가 생기지 않았다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- Ollama 연결: `OpenAIGenericClient(config=LLMConfig(api_key="ollama", model="qwen3:8b", small_model="qwen3:8b", base_url="http://127.0.0.1:11434/v1"))`, `OpenAIEmbedder(config=OpenAIEmbedderConfig(embedding_model="nomic-embed-text", embedding_dim=768, base_url=...))`, `FalkorDriver(host="127.0.0.1", port=37907, database="fieldbook_demo")`. `OpenAIClient`가 아니라 `OpenAIGenericClient`를 쓴다(README). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 넣기: `await graphiti.add_episode(name=..., episode_body=..., source_description=..., reference_time=datetime, source=EpisodeType.text, group_id=...)`. 처음에 `await graphiti.build_indices_and_constraints()`. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드 끄기(Graphiti에 설정 없음): `llm.client.chat.completions.create`를 감싸 `kw.setdefault("reasoning_effort", "none")`을 넣었다(Ollama 0.32.5가 받는 값). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 지금 유효한 것만 검색: `SearchFilters(invalid_at=[[DateFilter(comparison_operator=ComparisonOperator.is_null)]])`을 `graphiti.search(q, group_ids=[...], search_filter=...)`에 준다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 과거 시점 검색: `SearchFilters(valid_at=[[DateFilter(date=t, comparison_operator=less_than_equal)]], invalid_at=[[DateFilter(date=t, comparison_operator=greater_than)], [DateFilter(comparison_operator=is_null)]])`. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- MCP 서버: `python repos/graphiti/mcp_server/main.py --config mcp-config.yaml --transport http --host 127.0.0.1 --port 37909`에 환경 변수 `OPENAI_API_KEY=ollama OPENAI_API_URL=http://127.0.0.1:11434/v1 MODEL_NAME=qwen3:8b EMBEDDER_MODEL=nomic-embed-text FALKORDB_URI=redis://127.0.0.1:37907`. 설정 사본에서 `embedder.dimensions`를 768로 바꿨다. 의존성은 `mcp>=2,<3`, `pydantic-settings`, `pyyaml`(가상환경 101MB). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (실행 안 함) 에이전트 연결 명령: `claude mcp add --transport http graphiti http://127.0.0.1:8000/mcp`. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Structured output with a small model

- 생각 모드 켬(기본) `qwen3:8b`: 메모 1은 LLM 2번으로 성공(첫 실행 206.4초 = 151.7 + 54.3초, 모델 적재와 공유 Ollama 대기 포함. 다시 넣었을 때 45.8초). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드 켬: 메모 2의 `ExtractedEdges`가 490.6초 뒤 `EmptyResponseError`, 새 그룹에서 다시 해도 464.9초 뒤 같은 오류(2번 중 2번). Graphiti는 빈 응답을 일시 오류로 보고 4번까지 재시도한다(`llm_client/client.py`, 손으로 멈춤). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드 끔: 메모 2 26.4초·LLM 6번, 메모 3 15.2초·4번, 메모 4 9.6초·5번. 합계 51.8초, 실패 0. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `structured_output_mode` 기본 `json_schema`에서 성공한 응답을 Pydantic 모델로 다시 검사해 불일치 0건이었다. `json_object` 모드는 돌리지 않았다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 형식 밖의 품질 문제: 사실 문장 `민지가 프런트엔드 팀에서 일하고`(말하다 만 꼴), 관계 이름 `is tech lead of`(다른 것은 `LIVES_IN` 같은 대문자), `The frontend team stopped using Jest today.`가 시작과 끝이 같은 날인 사실로 저장됨, 엔티티 요약이 사실 문장을 줄바꿈으로 이은 것. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- MCP 서버 기본 설정(엔티티 타입 10개 사용)으로 넣은 메모에서 `대전` 엔티티의 `description` 속성에 원문에 없는 영어 설명 1,549자가 저장됐다. 로그는 `attribute_length_cap_skipped_required ... length=1549 cap=250` 경고만 남겼다(1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `graphiti.token_tracker.get_total_usage()`는 `TokenUsage(input_tokens=0, output_tokens=0)`였다(`OpenAIGenericClient`). [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Invalidation observed

- `민지 -LIVES_IN-> 서울` valid 2026-09-01 → invalid 2026-11-20, `expired_at` 2026-12-04 11:35(UTC, 실제로 넣은 시각), 출처 ep1. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `프런트엔드 팀 -USES-> Jest` valid 2026-09-01 → invalid 2026-10-15, 출처 ep1. 닫은 것은 영어 메모 ep2다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `프런트엔드 팀 -USES_TEST_RUNNER-> Vitest` valid 2026-10-15 → 열림, `민지 -LIVES_IN-> 부산` valid 2026-11-20 → 열림. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 승진 메모(ep4)는 `민지 -WORKS_IN-> 프런트엔드 팀`을 닫지 않고 `민지 -is tech lead of-> 프런트엔드 팀`을 더했다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `SECURITY.md`에 따르면 같은 `group_id`의 에피소드는 모두 같은 신뢰를 받아 나중 에피소드가 앞 사실을 바꾸거나 무효로 만들 수 있고, 어떤 글을 어느 그룹에 넣을지는 애플리케이션 책임이다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Search

- `graphiti.search()` 한 번 21~56ms(사실 7개, 상위 5개). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 필터 없음: `민지는 어디에 살아요?` → 1위 부산(유효), 2위 서울(무효). `Where does Minji live now?` → 3위 서울(무효), 4위 부산. `프런트엔드 팀 테스트 러너` → 1위 Jest(무효), Vitest 없음. `Which test runner does the frontend team use?` → 1위 Vitest. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `invalid_at IS NULL` 필터: 네 질의 모두 무효 사실이 빠지고 유효 사실 4개만 나왔다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 한국어 질의로 영어 문장 사실을 찾는 것이 약했다(`nomic-embed-text`, 낱말도 겹치지 않음). 다국어 임베딩 모델은 바꿔 보지 못했다. [[korean-search]] [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 과거 시점 필터: 2026-10-01 기준 서울·Jest, 2026-11-01 기준 서울·Vitest, 2026-12-01 기준 부산·Vitest. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## MCP server

- `mcp_server/src/graphiti_mcp_server.py`는 `MCPServer('Graphiti Agent Memory', instructions=...)`로만 서버를 만든다. SDK(mcp 2.3.0)가 받는 `auth`, `token_verifier`, `auth_server_provider`를 넘기지 않고, 토큰 환경 변수나 인증 미들웨어가 없다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- README와 `SECURITY.md`는 참고 서버에 인증·권한·프롬프트 주입 방어가 없는 것이 의도이고, 이에 대한 보안 제보와 인증을 더하는 PR은 범위 밖이라고 적는다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 기본 바인딩: `config/config.yaml`과 `ServerConfig` 기본 host `127.0.0.1`, port 8000, transport http. Docker Compose는 `127.0.0.1:8000:8000`으로 내보내고 컨테이너용 설정은 안에서 `0.0.0.0`으로 듣는다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 인증 헤더 없이 `initialize`·`tools/list`가 200이었다. 도구 13개: `add_memory`, `search_nodes`, `search_memory_facts`, `delete_entity_edge`, `delete_episode`, `get_entity_edge`, `get_episodes`, `summarize_saga`, `build_communities`, `add_triplet`, `get_episode_entities`, `clear_graph`, `get_status`. `tools/list` 27,851바이트. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 서버 기본 그룹 `fieldbook_mcp`로 띄우고 `get_episodes`에 `group_ids: fieldbook_demo`를 넘기니 다른 그룹의 에피소드 원문이 나왔다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `Host: evil.example:37909` 요청은 `421 Invalid Host header`, `Origin: http://evil.example` 요청은 `403 Invalid Origin header`였다(루프백 바인딩에서 SDK의 검사). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 로그가 안내하는 `/mcp/`는 307로 `/mcp`에 넘겨진다. `/health`는 인증 없이 `healthy`를 돌려준다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `search_memory_facts`도 무효 사실(`민지가 서울에 살아요`, `invalid_at` 포함)을 2위로 같이 돌려줬다. 날짜 인자 `valid_at_after`·`valid_at_before`·`invalid_at_after`·`invalid_at_before`가 있다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- `add_memory`는 바로 `queued for processing`을 돌려주고 뒤에서 처리한다. 기본 설정(생각 모드 켬, `max_tokens: 4096`)으로 두 문장 메모가 290.8초에 들어갔다(1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- OpenAI 호환 주소가 `api.openai.com`·`openai.azure.com`이 아니면 서버가 `OpenAIGenericClient`를 쓴다(`services/factories.py`). 설정 `llm.structured_output_mode`로 `json_object`를 고를 수 있다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리: `graphiti_core/telemetry/telemetry.py`의 기본값이 켜짐이다. `Graphiti` 객체를 만들 때 PostHog(`us.i.posthog.com`)로 `graphiti_initialized` 이벤트가 나가고 무작위 ID(`~/.cache/graphiti/telemetry_anon_id`), 버전, CPU 아키텍처, LLM·임베더·리랭커·DB 제공자 종류가 담긴다. 에피소드 내용은 코드상 없다. `GRAPHITI_TELEMETRY_ENABLED=false`로 끄고, pytest에서는 자동으로 꺼진다. 패킷은 잡지 않았다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- MCP 서버: 인증 없음, 삭제 도구 포함, 그룹 간 격리 없음(MCP server 섹션). 같은 맥의 프로세스는 모두 읽고 지울 수 있다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- Neo4j용 Compose의 기본 비밀번호는 `demodemo`, FalkorDB는 비밀번호 없음이 기본이다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 에피소드 원문은 그래프 DB에 그대로 저장되고(`Episodic` 노드) LLM 제공자에게 전송된다. 이번에는 로컬 Ollama라 밖으로 나가지 않았다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- README의 Jev·OpenAI Decisions 중복 판정 옵션은 dedupe 프롬프트 내용을 외부 호스팅 API로 보낸다(문서, 실행 안 함). [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Limits and gotchas

- 그래프가 사실 7개뿐이라 상위 5개가 거의 전부다. 순위 품질은 이 실험으로 판단할 수 없다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 생각 모드 켬 시간 숫자에는 여러 작업이 같이 쓰는 Ollama의 대기 시간이 섞였다. 도중에 그 Ollama가 임베딩 모델을 다시 올리지 못해 임베딩 전용 Ollama를 127.0.0.1:37908에 따로 띄웠다(Graphiti 문제 아님). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 임베딩 주소가 응답하지 않으면 `add_episode`가 오류 없이 오래 멈춰 있었다(약 10분 뒤 손으로 멈춤). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 하지 않은 것: Neo4j·임베디드 백엔드, `json_object` 모드, 커뮤니티 요약, 사용자 정의 엔티티·간선 타입(코어), 다국어 임베딩, 실제 에이전트 연결, 큰 상용 모델(키 필요), REST 서버. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Use cases

- 바뀌는 결정을 기억하는 프로젝트 메모: 날짜와 함께 메모를 넣고 지금 유효한 결정만 꺼낸다. Jest → Vitest 전환을 그래프가 구분했다(해 봄, 1회). [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]]에서 규칙이 언제 바뀌었는지를 변경 이력 에피소드와 과거 시점 필터로 묻기. 과거 시점 검색은 해 봤지만 실제 이력 문서로는 하지 않았다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- (아이디어) 에이전트의 사용자 기억을 MCP `add_memory`·`search_memory_facts`로 붙이기. 도구 호출 응답까지만 확인했다. [source: 2026-12-04-graphiti | as-of: 2026-12-04]

## Related

- [[agent-memory]]: 방식 비교. [[mempalace]]: 원문 저장 + 직접 넣는 시간 축 지식 그래프. [[agentmemory]]: 훅 기록, 키 없으면 그래프 간선 0개. [[mcp]]: 참고 서버. [[hybrid-search]], [[korean-search]], [[embeddings]]. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[mirofish]]: Zep Cloud(이 엔진)를 그래프·기억·보고서 검색 백엔드로 필수로 쓰는 군집 시뮬레이션 앱. 키 없이는 그래프 단계에서 멈춘다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
