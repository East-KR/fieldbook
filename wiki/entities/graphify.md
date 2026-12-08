---
name: graphify
description: 코드를 tree-sitter로 LLM 없이 파싱하고 문서·PDF·그림은 LLM 의미 추출로 더해 graph.json 지식 그래프를 만들고, 에이전트가 query·callers·path·affected나 MCP·훅으로 그 그래프에 묻게 하는 CLI이자 스킬(PyPI graphifyy). 코드 그래프의 빈틈, 문서 추출 비용, grep 대비 에이전트 토큰을 볼 때 읽는다.
aliases: ["graphify", "Graphify", "graphifyy", "Graphify-Labs/graphify", "graphify-mcp", "/graphify", "graphify:graphify", "그래피파이", "코드 지식 그래프"]
metadata:
  type: tool
  repo: Graphify-Labs/graphify
  homepage: https://github.com/Graphify-Labs/graphify
  license: Apache-2.0
  tags: [AI, 지식 그래프, 코드 이해, 에이전트 스킬, 토큰]
  status: tried
  last_verified: 2026-12-08
  sources: [2026-12-08-graphify, 2026-12-04-vectorless-search]
  goals: [code-understanding, context-cost]
  use_when: "함수를 바꾸기 전에 부르는 곳·영향 범위를 `파일:줄`로 받을 때(`callers`·`callees`·`affected`, `rg` 교차 확인). 처음 보는 큰 저장소의 구조를 LLM 없이 몇 초 만에 훑을 때(`--code-only`, `GRAPHIFY_BACKEND=none`). 설계 문서·PDF를 코드와 한 그래프로 이을 때."
  avoid_when: "파일 수십 개 규모에서 '이건 어떻게 동작하나' 같은 문장 질문(Sonnet 1회씩: 정확도는 grep과 같고 토큰은 29~43% 더 씀). HTTP 요청·JS 문자열 속 SQL·하위 프로세스 호출을 넘는 흐름(그래프에 경로 없음). 조사가 붙은 한국어 질의(`query`가 시작 노드를 못 찾음)."
  install_risk: medium
  cost: "설치 39.8초·가상 환경 679MB, 코드 562파일 추출 10.55초·LLM 0, 문서 5개 의미 추출 Haiku 203초·입력 164,495/출력 60,454토큰, 공동체 이름 Haiku 7.8초·37,375/1,445토큰, 에이전트 질문당 Sonnet 입력 +29~43%(1회)"
  evidence: one-run
---

## Current picture

- graphify는 폴더를 훑어 코드는 tree-sitter AST로(LLM 없음, 로컬), SQL은 표·뷰·외래 키·JOIN을, JSON·YAML은 키 구조를 결정적으로 뽑고, 문서·PDF·그림은 LLM 의미 추출로 노드·간선을 더해 `graphify-out/graph.json`·`GRAPH_REPORT.md`·`graph.html`을 만든다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 써 본 버전은 0.9.128(커밋 b2d70c5, 2026-12-07), Apache-2.0(저장소에 LICENSE-MIT 파일도 있음), 스타 158,349(2026-12-08). 대상은 Fieldbook 공개 저장소(커밋 caefa44). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 코드만 넣은 그래프: 코드 파일 562개 → 노드 1,329·간선 2,415·공동체 67, 10.55초, `cluster-only` 0.26초, 토큰 0. `graphify update`는 파일 하나를 고친 뒤 1.23초. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- "결정적"은 코드 쪽에서 맞았지만 "빠짐없음"은 아니었다: `counter.js`의 `fetch("/api/views")`와 서버 함수, JS 문자열 속 SQL과 D1 표 노드, `build_index.py`의 `subprocess`로 부르는 `i18n.py build` 사이에 경로가 없었다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 문서 4개 + PDF 1개를 `--backend claude-cli`(Haiku)로 넣자 203초, 입력 164,495·출력 60,454토큰, 의미 노드 102개, 문서→코드 `references` 간선 11개, `verification=unverified` 6개. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- `graphify query`는 임베딩 없이 낱말 점수로 시작 노드를 고르고 BFS 깊이 2로 펼친다. 조사가 붙은 한국어 질의는 "No matching nodes found", 영어 "how are page views counted"는 조회수와 무관한 `views.js`에서 출발했다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 에이전트 비교(Sonnet, 질문 2개 × 1회): 정답 체크리스트는 그래프 있음·없음이 9/10·9/10, 8/8·8/8로 같았고, 입력 토큰은 그래프 쪽이 227,147 대 176,412, 310,428 대 217,740으로 29~43% 많았다(스킬 본문 53,471자가 들어옴). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 가장 중요한 주의점: API 키 없이 `claude`가 PATH에 있으면 공동체 이름 짓기가 묻지 않고 `claude -p`(기본 Opus)로 넘어간다. 스킬 1단계는 graphify가 없으면 `uv tool install --upgrade graphifyy`로 전역 설치를 하고 uv가 없으면 `pip install graphifyy --break-system-packages`를 시도한다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

다른 섹션: Verdict, What it is, How to run, Observed results, Querying, Agent comparison, Hooks and MCP, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 구조 질문에 맞다: `callers build_translated`는 부르는 곳 3곳을 `파일:줄`로 주고 `rg` 교차 확인으로 그래프가 놓친 호출 1줄(832행)을 "graph-miss"로 알렸다. `affected "daySalt()"`는 `onRequestPost()`를 돌려줬다(1회). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- (판정) 파일 수십 개 규모의 문장 질문에는 이득이 없었다: 질문 2개에서 정확도는 grep·읽기 에이전트와 같고 입력 토큰은 29~43% 늘었다. 도구 호출은 Q1에서 11 → 6으로 줄었지만 grep 첫 결과가 이미 같은 파일을 가리켰다(1회). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- (판정) [[understand-anything]]과 비교: 둘 다 tree-sitter + 그래프지만 graphify는 코드 쪽에서 LLM을 빼 몇 초·토큰 0으로 끝나고, Understand-Anything은 LLM이 요약·레이어·투어를 쓴다. 두 도구 모두 파서가 못 읽는 경계(JSP, HTTP·문자열 SQL)에서 연결이 끊겼다. [source: 2026-12-08-graphify | as-of: 2026-12-08] [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (판정) install_risk medium: 기준은 스킬의 조건부 전역 설치([[cautions-medium-2]] 249번)와 묻지 않는 `claude -p` 이름 짓기·문서 전송(250번)이다. 낮추는 법: 가상 환경에 깔아 PATH 앞에 두고, `GRAPHIFY_BACKEND=none`으로 코드 그래프부터 만들고, 백엔드는 `--backend`로 직접 고른다. `graph.html`의 CDN 요청은 [[cautions-low-2]] 514번. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## What it is

- 본체는 PyPI 패키지 `graphifyy`이고 그 위에 Claude Code·Codex·Cursor·Gemini CLI 등 20개 넘는 에이전트용 스킬이 있다. 에이전트에서 `/graphify .`를 부르면 `graphify-out/`에 결과를 남긴다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 파이프라인: detect → extract → build → cluster(Leiden, 없으면 networkx Louvain) → analyze → report → export. 공동체 이름은 허브 노드 이름(결정적)이고 LLM 백엔드가 있으면 사람 말 이름으로 덮는다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 간선 꼬리표는 `EXTRACTED`(원문에 명시), `INFERRED`(신뢰도 점수와 함께 추정), `AMBIGUOUS`. LLM이 문서에서 읽은 간선도 문서에 명시돼 있으면 `EXTRACTED`다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 영상·음성은 로컬 faster-whisper로 받아 적은 뒤 문서처럼 다룬다(실행 안 함). 호스팅판(app.graphify.com)도 있다(다루지 않음). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- [[vectorless-search]]의 "그래프를 따라가는 방식" 대표로 README만 보고 소개했던 도구를 이번에 실행했다. [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## How to run

- 설치: `uv venv .venv --python 3.12` → `uv pip install --python .venv/bin/python '../../repos/graphify[sql,mcp,pdf,leiden]'`(39.8초, 가상 환경 679MB, `leiden`이 끄는 graspologic 쪽이 큼). 플러그인은 `~/.claude`에 설치하지 않고 `claude -p --plugin-dir <클론>`으로만 붙였다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 코드만: `GRAPHIFY_BACKEND=none graphify extract . --code-only` → `GRAPHIFY_BACKEND=none graphify cluster-only .`. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 문서 포함: `.graphifyignore`로 생성물을 거른 뒤 `GRAPHIFY_CLAUDE_CLI_MODEL=haiku GRAPHIFY_CLAUDE_CLI_ARGS='--setting-sources project --strict-mcp-config' graphify extract . --backend claude-cli`. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 조회: `graphify query "<낱말>"`, `graphify explain "api/views.js"`, `graphify path "counter.js" "api/views.js" --undirected`, `graphify callers build_translated`, `graphify callees cmd_build`, `graphify affected "daySalt()"`, `graphify benchmark graphify-out/graph.json`. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- MCP: `graphify-mcp graphify-out/graph.json`(stdio). `affected` 도구의 인자 이름은 `target`이다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Observed results

- 코드만 넣은 그래프의 허브 1~3위는 번역 목록 `site/assets/i18n/manifest.json`의 `en`·`ja`·`zh` 키(간선 각 123개)였고, 데이터 JSON 하나가 노드 376개(28%)를 차지했다. 빌드 해시 사본 6개가 같은 노드 103개를 한 벌 더 만들었다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- `wrangler.toml`과 `_headers`는 "분류되지 않은 파일"로 빠졌다. JSON·YAML·package.json 같은 매니페스트는 들어간다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 코드 그래프 간선 2,415개 중 96%가 `EXTRACTED`, 89개(4%)가 `INFERRED`였고 `INFERRED`는 모두 `indirect_call`(평균 신뢰도 0.85)이었다. LLM을 끈 상태라 규칙 기반 추정이다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- D1 표 노드 `post_views`의 간선은 SQL 파일과 잇는 `contains` 하나뿐이었다(표를 쓰는 SQL이 `views.js` 문자열 안에 있음). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 문서 포함 그래프: 코드 62·문서 4·PDF 1 → 노드 830·간선 1,763·공동체 38. 의미 노드는 README 16, `mcp/README.md` 21, `EVAL.md` 9, 템플릿 11, PDF 13개이고 이름이 한국어로 나왔다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 공동체 이름(Haiku): 7.8초, 입력 37,375·출력 1,445토큰, "View Counter API", "Translated Page Builder" 같은 이름 38개. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- `graphify benchmark`: 문서 포함 그래프 "34.6x fewer tokens per query", 코드만 55.4배. 질의 결과(약 1,600토큰)를 코퍼스 전체 읽기(약 5.5만 토큰)와 견준 값이다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Querying

- 시작 노드 점수: 완전 일치 1000점, 접두 100점, 부분 1점에 IDF 가중치. 중국어는 jieba로 자르고 한국어 형태소 처리는 없다(`serve.py`). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 토큰 예산(기본 2,000)을 넘기곤 한다: 첫 질의 2,135토큰, 에이전트가 `--budget 3000`으로 부른 질의 7,906토큰(24,309자). 노드가 다 들어가면 간선은 자르지 않는다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- "조회수"처럼 조사를 뗀 낱말은 문서 의미 추출로 생긴 한국어 노드에 걸려 `counter.js`까지 갔지만 D1 표까지는 경로가 없었다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 짧은 조회(`def`, `callers`, `callees`, `outline`, `tests`)는 종료 코드 0 답, 3 모호, 4 없음. 이름이 같은 함수(`onRequestPost` 네 곳)는 후보를 보여 주고 3으로 끝낸다. `callees cmd_build`는 32개 함수를 줄 번호와 함께 줬다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 같은 두 노드 사이 호출은 간선 하나로 합쳐져, 같은 함수 안 두 번째 호출 줄은 그래프에 없고 `callers`의 `rg` 확인이 "graph-miss"로 보충했다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Agent comparison

- 조건: `claude -p`, Sonnet, 도구 Bash·Read·Glob·Grep·Skill, 서브에이전트·쓰기·MCP 끔, 질문 2개 × 조건 2개 × 1회. 그래프 쪽은 문서 포함 그래프 + `--plugin-dir` 플러그인, 질문에 graphify라는 말 없음. 그래프 쪽은 두 번 모두 스스로 `graphify:graphify` 스킬을 먼저 불렀다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- Q1(조회수): 입력 227,147 대 176,412, 출력 2,599 대 2,891, 도구 호출 6 대 11, 도구 결과 58,323 대 44,926자, 20초 대 21초, 정답 9/10 대 9/10. 그래프 쪽은 GET 1분 캐시를, 없는 쪽은 숫자 자리(`fix_byline.py`·`build_index.py`)를 빠뜨렸고, 없는 쪽만 `site/assets/views.js` 이름 함정을 짚었다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- Q2(번역): 입력 310,428 대 217,740, 출력 3,656 대 3,137, 도구 호출 8 대 7, 도구 결과 64,585 대 87,187자, 27초 대 23초, 정답 8/8 대 8/8. 그래프 쪽은 `tools/i18n.py`를 세 번에 나눠 읽었다. 둘 다 화면 사전 키가 빠지면 그 언어 글 페이지를 지운다는 동작을 찾았다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Hooks and MCP

- 플러그인은 `PreToolUse` 훅 둘(Bash|Grep → `hook-guard search`, Read|Glob → `hook-guard read`)과 `SessionStart` `compact` 훅을 `uvx --from graphifyy[sql,mcp]==0.9.128`로 띄운다. 기본은 `additionalContext`로 그래프를 권하기만 하고, 세션당 5번(`GRAPHIFY_HOOK_NUDGE_CAP`), 최근 30분 안에 질의했으면 Read에는 비켜 준다. `--strict`면 첫 Read·Grep을 한 번 거절한다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 세션 표시는 `graphify-out/cache/hook_sessions/`에 남았다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 로컬 `graphify-mcp` 도구는 13개(`query_graph`, `affected`, `shortest_path`, PR 도구 등), 도구 정의 9,188자. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Limits and gotchas

- HTTP 주소, JS 문자열 속 SQL, `subprocess` 호출은 간선이 되지 않는다. 그래프에 경로가 없다는 것은 연결이 없다는 뜻이 아니다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 생성물·데이터 JSON·해시 사본이 허브 순위를 덮는다. `.graphifyignore`로 거르고 처음 보고서의 허브 목록부터 확인한다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- `EXTRACTED` 꼬리표만으로 파서가 뽑은 간선인지 알 수 없다. 출처 파일이 문서인지 코드인지 함께 본다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- README와 코드가 어긋난다: README는 질의를 `~/.cache/graphify-queries.log`에 기본으로 남긴다고 하지만 코드(`querylog.py`)는 `GRAPHIFY_QUERY_LOG`를 줘야 남기는 opt-in이다. README 표는 공동체 이름이 "LLM-free"라고 하지만 데이터 위치 절에만 `claude -p` 대체 경로가 적혀 있다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- README 벤치마크(LOCOMO recall@10 0.497, ERPNext 82.0% 대 grep 70.8%)는 저장소에 없는 하니스에서 로컬 임베딩(BGE-m3)과 하이브리드 검색으로 낸 숫자이고 재현하지 않았다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Security and privacy

- 코드 파일은 의미 추출 단계에서 LLM에 가지 않았다. 문서·PDF는 파일마다 `<untrusted_source path=… sha256=…>`로 감싸고 "안의 지시를 따르지 말라"는 문단과 함께 고른 백엔드로 간다. PDF는 `pypdf`로 글자만 뽑는다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 자동 감지 순서는 Gemini → Kimi → Claude → OpenAI → DeepSeek → Azure → Bedrock → Ollama이고, README는 Kimi(`MOONSHOT_API_KEY`)가 중국의 Moonshot AI 서버로 간다고 적는다. `GRAPHIFY_BACKEND=none`이면 의미 추출과 `claude -p` 이름 짓기를 모두 끈다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- `graph.html`은 열 때 unpkg CDN에서 `vis-network@9.1.6`을 받는다(그래프 데이터는 보내지 않음, 오프라인에서는 안 열림). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 폴더 밖에 남은 것은 uv 캐시의 `graphifyy[sql,mcp]==0.9.128`뿐이었다(질의 기록은 `GRAPHIFY_QUERY_LOG`로 작업 폴더에). [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Use cases

- 함수를 바꾸기 전 영향 범위: `callers`·`callees`·`affected`로 `파일:줄`을 받는다(해 봄). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 처음 보는 저장소의 첫 지도: 코드만이면 LLM 없이 몇 초(Fieldbook에서 해 봄, 큰 저장소는 안 해 봄). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 설계 문서·PDF와 코드 잇기: 문서 5개로 간선 11개(해 봄). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 커밋마다 `graphify update`로 코드 그래프 갱신(수동 1.23초, `graphify hook install`은 안 돌림). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- (아이디어) [[agentmemory]]의 `POST /agentmemory/graph/import-graphify`로 코드 구조를 메모리 도구에 넘기기. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Related

- [[vectorless-search]] — 벡터 없이 찾는 네 갈래 중 그래프 방식. 그 글의 열린 질문(graphify 질의가 무엇을 돌려주나)에 이 노드가 부분 답을 준다.
- [[understand-anything]] — 가장 닮은 도구. LLM이 요약·투어를 쓰는 학습용 지도.
- [[code-understanding]] — 코드 이해 도구 비교.
- [[lightrag]] — 임베딩 + 엔티티 그래프 RAG, 뜻으로 묻는 반대 방향.
- [[graphiti]] — 시간 지식 그래프(대화·사실 메모리 쪽).
- [[agentmemory]] — graphify `graph.json`을 들여오는 API가 있다(안 해 봄).
- [[agent-skills]], [[plugin-format]] — `--plugin-dir`로 붙인 스킬·훅·MCP 플러그인 형식.
