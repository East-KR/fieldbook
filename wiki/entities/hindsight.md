---
name: hindsight
description: Hindsight(hindsightai/hindsight, 옛 Vectorize). retain/recall/reflect 세 동작의 에이전트 메모리 서버. LLM이 사실(world, experience)을 뽑고 뒤에서 observation으로 묶으며, recall은 벡터 + BM25 + 그래프 + 시간 검색을 RRF로 합쳐 재정렬한다. 로컬 qwen3:8b(Ollama)로 돌린 LLM 호출 수·토큰, 검색기별 기여(trace), 한국어 결과, 기본 보안값, 코딩 에이전트 설치기가 쓰는 파일을 볼 때 읽는다.
aliases: ["hindsight", "Hindsight", "하인드사이트", "hindsightai/hindsight", "vectorize-io/hindsight", "hindsight-all", "hindsight-api", "hindsight-embed", "pg0", "retain recall reflect", "mental model", "observation consolidation", "hs-rerank-1", "@vectorize-io/hindsight-coding-agents", "HINDSIGHT_API_LLM_PROVIDER"]
metadata:
  type: tool
  repo: hindsightai/hindsight
  homepage: https://hindsight.ai/oss
  license: MIT
  tags: [AI, 에이전트 메모리, 로컬 LLM, MCP]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-hindsight]
  goals: [context-cost, llm-app, mcp-integration]
  use_when: "사용자·프로젝트별 기억을 서버로 따로 운영하고, 검색이 왜 그렇게 나왔는지 trace로 따져 보고 싶을 때. recall은 LLM 없이 0.17~0.22초였고 정답 사실이 질문 7개 모두 3위 안이었다(world 사실 23개, 로컬 qwen3:8b 추출, 1회)."
  avoid_when: "혼자 쓰는 코딩 에이전트에 가볍게 기억만 붙일 때(가상환경 2.2GB, 저장·답변마다 LLM 호출), LLM 비용을 거의 쓸 수 없을 때(reflect 1회 입력 약 3만 2천 토큰), 한국어 낱말 검색이 중요한데 외부 PostgreSQL을 둘 수 없을 때."
  install_risk: medium
  cost: "설치 23.9초(패키지 219개, 가상환경 2.2GB), 모델 캐시 387MB, 대화 5개 + reflect 2회 + mental model 1개에 LLM 호출 23회·입력 146,146토큰·출력 11,249토큰(로컬 qwen3:8b, 1회)"
  evidence: one-run
---

## Current picture

- Hindsight는 `retain`(넣기), `recall`(찾기), `reflect`(기억으로 답 쓰기) 세 동작의 메모리 서버다. 기억은 bank에 담기고 world, experience, observation, mental model로 나뉜다. 저장소는 PostgreSQL(pgvector + 전문 검색)이고 임베디드 pg0가 패키지에 들어 있다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 써 본 버전은 PyPI `hindsight-all` 1.3.1, 클론 4b8dfb6, MIT, 스타 64,909. macOS(Apple Silicon), Python 3.12 가상환경, 가짜 HOME, LLM은 Ollama 0.32.5의 qwen3:8b(5.2GB). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 직접 해 본 것: 합성 대화 5개(영어 3, 한국어 2) retain, 질문 7개 recall(trace), reflect 2회, mental model 1개, MCP tools/list, 임베딩·BM25 사전을 바꾼 두 번째 DB로 같은 실험. 품질 결과는 모두 로컬 qwen3:8b로 1회씩이고 README의 벤치마크(큰 상용 모델)와 섞으면 안 된다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- LLM 호출: retain 1회당 추출 1회, 뒤에서 consolidation 1회. reflect는 질문당 4회(입력 31,892 / 32,236토큰), mental model 생성은 5회(입력 40,967토큰). recall은 0회. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- recall은 `trace: true`로 검색기별 후보·순위, RRF 순위, 재정렬 점수를 모두 돌려준다. 정답 사실은 두 설정 모두 질문 7개에서 최종 3위 안이었다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 한국어: 기본 임베딩 `BAAI/bge-small-en-v1.5`는 영어 전용, pg0의 BM25는 영어 사전이라 한국어 질문에 약했고, 다국어 재정렬 모델 `hindsight-ai/hs-rerank-1`이 순위를 지켰다. 한국어 대화 하나는 두 번 다 영어 문장으로 저장됐다. [[korean-search]] [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 가장 중요한 주의점: 서버 기본 바인딩이 `0.0.0.0`이고 REST·MCP에 기본 인증이 없다. 코딩 에이전트 설치기는 기본으로 Hindsight Cloud(`https://api.hindsight.ai`)에 붙는다(소스만 읽음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 텔레메트리(사용 통계·크래시 보고·버전 확인)는 서버·embed·CLI 코드에서 찾지 못했다. OpenTelemetry 추적은 기본 꺼짐. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 다른 메모리 방식과의 비교는 [[agent-memory]]에 있다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Retain results, Recall and retrievers, Korean, Reflect and mental models, LLM usage, MCP server, Coding-agent installer (read only), Limits and gotchas, Security and privacy, Use cases, Related

## Verdict

- (판정) 조건부 추천. 기억을 서버로 따로 굴릴 팀이고 추출에 쓸 만한 LLM이 있을 때 맞다. 혼자 쓰는 코딩 에이전트에는 과하다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (판정) recall은 싸고 투명하다: LLM 0회, 0.17~0.22초(1회), trace로 검색기별 순위가 보인다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (판정) 저장과 답변은 비싸다: 대화 5개 + reflect 2회 + mental model 1개에 LLM 호출 23회, 입력 146,146토큰(1회). 같은 날 써 본 [[mem0]]는 저장 1회에 호출 1회였고 Hindsight는 consolidation 1회가 더 붙는다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (판정) install_risk medium: 기본 바인딩 `0.0.0.0` + 인증 없음(끌 수 있음), 가상환경 2.2GB와 모델 내려받기, pg0가 포트를 안 주면 5432를 잡음. 순위는 [[cautions]] 30·31번, [[cautions-medium-2]] 204·207·218·220번, [[cautions-low-2]] 455번. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (판정) 훅으로 세션을 쌓는 일만 필요하면 [[claude-mem]]이나 [[mempalace]]가 더 가볍다. 사실의 유효 기간을 따져야 하면 [[graphiti]]를 본다(Hindsight는 바뀐 옛 사실을 무효로 표시하지 않았다, 1회). [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## What it is

- world는 세상에 대한 사실, experience는 에이전트가 직접 한 일, observation은 서버가 뒤에서 사실을 묶어 만든 믿음, mental model은 등록해 둔 질문의 답을 저장해 두는 문서다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- LLM 공급자는 `HINDSIGHT_API_LLM_PROVIDER`로 고른다(`openai`, `anthropic`, `ollama`, `lmstudio`, `llamacpp`, `claude-code`, `openai-codex` 등). 기본값은 `openai`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 임베딩과 재정렬의 기본은 로컬(sentence-transformers)이다: `BAAI/bge-small-en-v1.5`, `hindsight-ai/hs-rerank-1`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 패키지: `hindsight-all`(서버 + 클라이언트 + embed 데몬), `hindsight-api`, `hindsight-client`, CLI, `@vectorize-io/hindsight-coding-agents`(코딩 에이전트 설치기). 회사 이름이 Vectorize에서 Hindsight AI로 바뀌었다(README). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- README에 따르면 LongMemEval 최고 점수이고 Virginia Tech·Washington Post가 독립 재현했다. 이 글에서는 재현하지 않았다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv` 뒤 `uv pip install --python venv/bin/python "hindsight-all==1.3.1"`. 23.9초, 패키지 219개, 가상환경 2.2GB(torch 580MB). 설치 스크립트 없음, pg0 바이너리는 36MB 휠에 포함. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 서버: `HINDSIGHT_API_HOST=127.0.0.1 HINDSIGHT_API_PORT=37903 HINDSIGHT_API_DATABASE_URL=pg0://hindsight:37904 HINDSIGHT_API_LLM_PROVIDER=ollama HINDSIGHT_API_LLM_BASE_URL=http://127.0.0.1:11434/v1 HINDSIGHT_API_LLM_MODEL=qwen3:8b venv/bin/hindsight-api`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 첫 실행은 huggingface.co에서 모델 둘을 받고(캐시 387MB) PostgreSQL 18.7.0을 `~/.pg0` 아래에 푼 뒤 44초 만에 요청을 받았다(1회). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- retain: `POST /v1/default/banks/<bank>/memories` 본문 `{{"items": [{{content, context, timestamp, document_id}}], "async": false}}`. bank는 첫 retain 때 만들어진다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- recall: `POST /v1/default/banks/<bank>/memories/recall` 본문 `{{query, trace, budget, max_tokens, types}}`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- reflect: `POST /v1/default/banks/<bank>/reflect` 본문 `{{query, budget, max_tokens, include: {{facts, tool_calls}}}}`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- mental model: `POST /v1/default/banks/<bank>/mental-models` 본문 `{{id, name, source_query}}`, 읽기는 `GET …/mental-models/<id>`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- Ollama 공급자는 구조화 출력에 네이티브 `/api/chat`(`format`에 JSON 스키마, `think: false`, `num_predict: 64000`)을 쓰고 기동 때 연결 확인만 `/v1/chat/completions`로 보낸다(요청 기록으로 확인). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 종료: SIGTERM 한 번에 API와 pg0가 같이 내려갔다(4회). 기동 도중 `kill -9` 한 번은 PostgreSQL이 남아 `pg0 stop --name hindsight`로 내렸다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Retain results

- 대화 5개에서 사실 25개(world 23, experience 2), 엔티티 64개가 나왔다. retain 1회의 입력은 2,441~2,511토큰(시스템 프롬프트 7,605자), 출력 367~714토큰. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 상대 시간 풀이: 2026-11-10 회고의 "어제"가 2026-11-09로 들어갔다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 언어: 한국어 날짜 선택기 회의는 두 번 다 한국어로, 한국어 장애 회고는 두 번 다 영어로 저장됐다(프롬프트에는 번역 금지 문구가 있음). 문서에 따르면 `HINDSIGHT_API_LLM_OUTPUT_LANGUAGE`로 고정할 수 있다(해 보지 않음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 엔티티가 문자별로 갈렸다: Mina/민아, Seojun/서준, Jiho/지호, Assistant/어시스턴트. 번역된 회고에서는 민아가 "Minah"가 됐다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 에이전트 작업 기록(화면 비교 실행) 여섯 문장이 experience가 아니라 world로 분류됐다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- consolidation은 retain 뒤에 자동으로 5번 돌았고 observation 24개를 만들었다. 21개는 사실 하나를 그대로 옮긴 것(proof_count 1), 3개는 여러 사실을 엮은 것(proof_count 2, 4, 6). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 결정이 바뀐 뒤에도(Zustand → TanStack Query) 옛 사실은 무효 처리되지 않았다: 노드 49개 모두 state `valid`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 최종 bank: 노드 49개, 링크 526개(temporal 257, semantic 145, entity 124). [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Recall and retrievers

- 검색기는 semantic, bm25, graph, temporal 넷이고 RRF로 합친 뒤 cross-encoder로 재정렬한다. trace 응답의 `retrieval_results`, `rrf_merged`(source_ranks), `reranked`, `final_results`에 단계별 값이 있다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 기본 설정에서 정답 사실의 검색기별 등수(semantic/bm25): Q1 1/2, Q2 2/2, Q3 10/1(+temporal 1), Q4 6/3, Q5 1/1, Q6 2/4, Q7 1/1. 재정렬 뒤 최종 등수는 3, 3, 1, 3, 1, 3, 3. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 기본 설정에서 semantic은 무엇을 물어도 world 사실 23개 전부를 후보로 올렸고, graph가 단독으로 찾은 후보는 0개였다(bank가 작아서). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- temporal 검색기는 질문에서 날짜를 읽었을 때만 돈다. "week of October 19, 2026"은 10월 19일 하루로만 잡혔다. 낱말 `react-day-picker`에는 2026-01-06이라는 날짜 조건이 잘못 붙었다(결과에는 영향 없음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 같은 문장이 world 사실과 observation으로 두 번 결과에 실린다. 요청 옵션 `prefer_observations`가 있다(해 보지 않음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Korean

- 기본 설정에서 한국어 질문 "엑셀 내보내기를 누르면 브라우저가 왜 멈췄나요?"의 semantic 1등은 무관한 배포 요일 사실이었고 정답은 6등, bm25 후보는 4개였다. 재정렬 점수 0.97로 최종 3위 안에 들었다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- `hindsight-ai/hs-rerank-1`은 한국어 질문과 영어로 저장된 사실을 맞붙였다(문서에 따르면 영어·한국어 등 여덟 언어). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 바꾼 설정: `HINDSIGHT_API_EMBEDDINGS_LOCAL_MODEL=sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, `HINDSIGHT_API_TEXT_SEARCH_EXTENSION_NATIVE_LANGUAGE=simple`, 새 DB(`pg0://hindsight-ko:37904`). 같은 질문의 semantic 등수가 6 → 2, semantic 후보 수는 23 → 3~15로 줄고 graph 후보가 순위에 들어왔다(Q3 graph 2등). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- `simple` 사전에서도 한국어 bm25 후보는 1~4개였다(조사가 붙은 낱말이 다른 낱말로 취급됨). 문서에 따르면 pgroonga·pg_search 확장은 pg0에 없어 외부 PostgreSQL이 필요하다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 임베딩 모델을 바꾸면 새 DB에 다시 retain해야 했다. 모델 캐시는 387MB → 865MB. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Reflect and mental models

- reflect는 LLM이 `search_observations`, `recall` 도구를 불러 가며 답한다. 질문당 Ollama 호출 4회, 27.0초·29.0초. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- R1("받아 온 주문 목록을 Zustand에 넣을까?"): 바뀐 결정(TanStack Query)을 따라 답했다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- R2(한국어 질문): 한국어로 답했고 규칙은 맞았으나 Web Worker로 옮긴 사람을 지호 대신 서준으로 썼다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- mental model 생성: LLM 5회, 입력 40,967토큰. 읽기 0.009초(DB 읽기). 내용에 자리 어긋난 줄이 있었다. 만든 모델의 `trigger.refresh_after_consolidation`은 false였다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## LLM usage

- retain 추출 5회: 입력 12,378 / 출력 3,059토큰. consolidation 5회: 28,673 / 6,314. reflect 8회: 64,128 / 841. mental model 5회: 40,967 / 1,035. 합계 23회, 146,146 / 11,249. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 서버는 LLM·임베딩·재정렬 호출을 `llm_requests` 테이블에 프롬프트·응답 전문과 함께 남긴다(기본 켜짐, 보존 1일). `GET /v1/default/banks/<bank>/llm-requests`, `/llm-requests/stats`로 읽는다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 시간은 공유 Ollama의 대기열에 좌우됐다: 첫 retain 313초, 한가할 때 대화 5개 2분 57초. 같은 추출 요청을 Ollama에 직접 보내면 2.9초. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- README는 잔 판단용 decision model(`hs-decide-1-flash`)을 소개한다(해 보지 않음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## MCP server

- MCP는 기본 켜짐이고 bank마다 `http://<host>:<port>/mcp/<bank>/`(streamable HTTP)다. tools/list는 도구 36개, 정의 68,069자. `delete_bank`, `clear_memories`가 포함된다. [[mcp]] [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 문서에 따르면 `HINDSIGHT_API_MCP_ENABLED_TOOLS=recall,reflect`로 줄이고 `HINDSIGHT_API_MCP_AUTH_TOKEN`으로 토큰을 건다. 기본은 토큰 없이 열려 있었다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Coding-agent installer (read only)

- `npx @vectorize-io/hindsight-coding-agents install claude-code`(0.9.1)는 실행하지 않고 소스만 읽었다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 쓰는 파일: `~/.hindsight/coding-agents/`(런타임), `~/.claude/settings.json`(SessionStart·UserPromptSubmit·Stop 훅), `claude mcp add --scope user hindsight`, `~/.claude/skills/` 폴더 둘, `~/.hindsight/coding-agent.json`. Codex는 `~/.codex/hooks.json`, `~/.codex/config.toml`. 고치는 파일마다 `.hindsight-backup`. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 서버 기본값은 Hindsight Cloud `https://api.hindsight.ai`(토큰 필요). `--server daemon`이면 `uvx hindsight-embed@latest`가 127.0.0.1:9077에 뜬다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 데몬 모드 LLM: API 키 환경 변수를 먼저 찾고, 없으면 PATH의 `claude`로 `claude-code` 공급자를 쓴다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 기본으로 세션이 끝날 때 대화 기록을 bank(`coding-agent::<저장소>`)에 넣고(`retainSessions` true) git은 커밋 메시지만 보낸다(`gitIngest: "message"`). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 24시간마다 `npm view`로 새 버전을 확인하고 스스로 `npx … update`를 띄운다. `HINDSIGHT_AUTO_UPDATE=false`로 끈다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 프로젝트 범위 설치·dry-run 옵션은 없고 `uninstall`은 있다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Limits and gotchas

- DB 주소를 안 주면 로그에 `port=auto`라고 찍히지만 pg0가 127.0.0.1:5432를 잡았다. `HINDSIGHT_API_DATABASE_URL=pg0://<이름>:<포트>`로 정한다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 기동 때 LLM 연결 확인이 10초 안에 답을 못 받으면 경고만 찍고 뜬다(`LLM connection verification failed … no answer within 10s`). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 웹 UI(control plane)는 띄우지 않았다(포트 제약). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 문서(storage.md)는 pg0 데이터 위치를 `~/.hindsight/pg0/`라고 하지만 실제로는 `~/.pg0/instances/<이름>`에 생겼다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Security and privacy

- 기본 바인딩 `0.0.0.0:8888`, 기본 tenant 확장은 인증 없음. 문서에 따르면 `HINDSIGHT_API_TENANT_EXTENSION=hindsight_api.extensions.builtin.tenant:ApiKeyTenantExtension` + `HINDSIGHT_API_TENANT_API_KEY`로 키를 건다(해 보지 않음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- pg0 계정은 `hindsight:hindsight`이고 127.0.0.1과 ::1에서 듣는다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 실행 중 서버가 밖으로 나간 곳은 로그 기준 huggingface.co(모델 받기)뿐이었다. 패킷 수준으로 확인하지는 않았다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 코드에서 posthog, sentry, segment, scarf, 버전 확인을 찾았으나 없었다. OpenTelemetry 추적은 `HINDSIGHT_API_OTEL_TRACES_ENABLED`와 엔드포인트를 줘야 켜진다. `/metrics`는 로컬 Prometheus 엔드포인트다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- README에 따르면 Memory Defense(비밀값·PII 가리기)는 bank별 opt-in이다(해 보지 않음). [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Use cases

- (아이디어) 사용자마다 bank를 주고 답하기 전에 recall만 부른다(LLM 0회). reflect는 드문 요청에만. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (해 봄) 자주 묻는 질문을 mental model로 등록해 세션 시작 때 읽는 한 장으로 쓴다. 작은 모델이 쓴 내용은 사람이 검토한다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (해 봄) trace로 임베딩·BM25·재정렬의 몫을 재는 검색 실험대로 쓴다. [[hybrid-search]] [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- (아이디어) 코딩 에이전트 프로젝트 기억: 설치기 기본값이 클라우드라 `--server daemon` + 로컬 LLM부터 검토한다. [source: 2026-12-04-hindsight | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[mem0]], [[graphiti]], [[mempalace]], [[claude-mem]], [[cognee]], [[letta]], [[korean-search]], [[hybrid-search]], [[mcp]] [source: 2026-12-04-hindsight | as-of: 2026-12-04]
