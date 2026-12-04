---
name: openviking
description: OpenViking(volcengine/OpenViking). 에이전트의 문서·기억·스킬을 viking:// 가상 폴더 트리에 담고 폴더마다 L0·L1 요약을 붙이는 컨텍스트 데이터베이스 서버. 로컬 GGUF 임베딩 + Ollama로 키 없이 돌린 결과, 폴더 범위 검색, 마크다운 기억, 기본 임베딩의 한국어 검색 실패, AGPL과 README 추가 문구, 에이전트 플러그인 설치기가 쓰는 파일을 찾을 때 읽는다.
aliases: ["openviking", "OpenViking", "오픈바이킹", "volcengine/OpenViking", "viking://", "ov CLI", "openviking-server", "ov find", "ov add-resource", "ov abstract", "ov overview", "L0 L1 L2 요약", "context database", "컨텍스트 데이터베이스", "bge-small-zh-v1.5-f16", "OpenViking Studio", "VikingBot", "openviking-memory 플러그인"]
metadata:
  type: tool
  repo: volcengine/OpenViking
  homepage: https://openviking.ai
  license: AGPL-3.0
  tags: [AI, 에이전트 메모리, 로컬 검색, 로컬 LLM]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-openviking]
  goals: [context-cost]
  use_when: "문서가 많아 폴더 단위 요약과 범위 검색이 필요하고, 저장된 기억을 마크다운으로 직접 읽고 검수하고 싶을 때. 로컬 임베딩 + Ollama qwen3:8b로 키 없이 요약 세 단계·범위 검색·기억 추출이 됐다(문서 5개, 1회)."
  avoid_when: "한국어 문서를 기본 임베딩 그대로 쓸 때(질의 12개 중 1위 4개, 한국어 질의 8개 모두 같은 문서가 1위, 1회), 세션 기억만 가볍게 필요할 때(패키지 330개 1.0GB, 커밋 한 번에 12,109토큰), AGPL 서버 운영이 곤란하거나 포크해 다른 언어로 다시 만들 계획일 때(README 추가 문구)."
  install_risk: medium
  cost: "설치 1분 4초(패키지 330개, 가상환경 1.0GB), 임베딩 모델 47.9MB, 문서 5개 넣기 VLM 13회 8,636토큰·약 2분 45초, 세션 커밋 78.8초 12,109토큰(로컬 qwen3:8b, 1회)"
  evidence: one-run
---

## Current picture

- OpenViking은 에이전트가 쓰는 문서(resources)·기억(memories)·스킬(skills)을 `viking://` 주소의 가상 폴더 트리 하나에 담는 서버다. 폴더마다 LLM이 쓴 요약 L0(`.abstract.md`)와 L1(`.overview.md`)이 붙고 원문이 L2다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 써 본 버전은 PyPI `openviking` 0.5.7, 레포 커밋 104af1b, 스타 43,204. macOS Apple Silicon 48GB, Python 3.12.13, Ollama 0.32.5. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 직접 해 본 것: 가짜 HOME + 폴더 안 가상환경 설치, 내장 로컬 임베딩 `bge-small-zh-v1.5-f16` + Ollama `qwen3:8b`로 합성 문서 5개(한국어 3, 영어 2) 넣기, `ov abstract`·`ov overview`·`ov read`, 폴더 범위 `ov find -u`, 세션 커밋으로 기억 추출, `ov write --append`, Web Studio 캡처, 임베딩을 `bge-m3`로 바꾼 비교. 에이전트 플러그인 설치기는 읽기만 했다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 문서 5개(3,165바이트)를 넣는 데 VLM 호출 13회, 8,636토큰이 들었다(파일 5 + 폴더 8, 로컬 qwen3:8b, 1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 한국어: 기본 임베딩은 질의 12개 중 1위 4개·3위 안 8개였고 한국어 질의 8개 전부에서 같은 문서(접근성 점검)가 1위였다. 임베딩만 `bge-m3`로 바꾸니 1위 12개였다(원문 5개, 1회). [[korean-search]] [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 라이선스: `LICENSE`는 AGPL-3.0 본문 그대로(표준 본문과 줄바꿈·오탈자 차이뿐)이고, 재작성·포팅 제한 문구는 README License 절 마지막 문단에만 있다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 가장 중요한 주의점: 에이전트 설치기 `curl -fsSL https://openviking.ai/install | bash`는 감지한 에이전트 전부의 홈 설정을 고치고, 내려받은 스크립트에 "For AI agents: … None of it has to be done before installing." 주석이 들어 있다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 다른 메모리 방식과의 비교는 [[agent-memory]]에 있다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, License, How to run, Ingest and summary layers, Scoped search, Korean retrieval, Memory, Agent plugin installer, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 문서 폴더를 요약과 함께 에이전트에게 보여 주는 용도로 조건부로 맞다: L1 요약에 하위 폴더별 `viking://` 링크와 설명이 달리고, `-u` 범위 검색은 범위 밖 결과를 섞지 않았다(1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) 한국어 문서면 기본 임베딩을 쓰면 안 된다. `bge-small-zh-v1.5-f16`은 한국어 문서끼리 0.86~0.90, 영어 문서는 0.64 근처로 점수가 몰려 내용이 아니라 글자 종류로 갈렸다(1회). [[mempalace]] 글에서 기본 영어 모델이 한국어 질의를 놓친 것과 같은 방향의 결과다(자료·조건이 달라 숫자 비교는 아님). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) 내장 `local` 공급자는 모델 표에 `bge-small-zh-v1.5-f16` 하나뿐이라 다국어 GGUF를 끼울 수 없다(코드 확인). 다국어 임베딩은 Ollama나 OpenAI 호환 엔드포인트를 따로 둬야 한다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) LLM 비용이 고정으로 든다: 메시지 4개짜리 세션 커밋에 프롬프트 11,735토큰이 들었다(1회). 요약 없이 원문을 쌓는 [[mempalace]]나 에이전트가 직접 적는 [[engram]]보다 저장 비용이 크다(같은 과제로 나란히 잰 것은 아님). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) 로컬 8B 모델 요약에는 원문에 없는 내용이 들어갔다("React 기반" 3회, "병합하지 않아요" → "무시하지 않습니다"). 요약은 길잡이로만 쓰고 사실은 L2로 확인한다(1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) install_risk medium: 서버 자체는 가짜 HOME과 작업 폴더 안에서 끝났고 텔레메트리 전송 주소를 코드에서 찾지 못했다. 다만 기본 인증이 `dev`(키 없음)이고, 에이전트 설치기는 홈의 에이전트 설정을 고치며 `npm install -g`를 한다(실행하지 않음). 순위는 [[cautions]] 33·34번, [[cautions-medium-2]] 206·212·217·219번, [[cautions-low-2]] 464·470·471번. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (판정) 프로젝트가 내세우는 LoCoMo 80~83%·tau2-bench 수치는 Doubao 모델 기준 주장이고 재현하지 않았다. 로컬 qwen3:8b 결과와 섞지 않는다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## What it is

- 구성: `openviking-server`(HTTP API, MCP 엔드포인트, `/studio` Web Studio), Rust CLI `ov`, `openviking-gateway`, `vikingbot`. PyPI 패키지 하나에 모두 들어 있다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 서버 로그에 MCP 도구 28개가 찍혔다: `list_users`, `list_groups`, `get_acl`, `set_acl`, `privacy_tree`, `privacy_resolve`, `privacy_upsert`, `find_mcp_tools`, `invoke_mcp_tool`, `find`, `search`, `rule_search`, `read`, `download`, `list`, `tree`, `remember`, `write`, `edit`, `add_resource`, `add_skill`, `list_watches`, `cancel_watch`, `grep`, `session_history`, `glob`, `forget`, `health`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 모델은 임베딩과 VLM 두 종류가 필요하다. `embedding`을 비우면 `local` / `bge-small-zh-v1.5-f16`(GGUF, 512차원)이 선택되고, VLM은 Volcengine·OpenAI·Codex OAuth·Kimi·GLM·Ollama를 지원한다(문서). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 저장: `storage.workspace` 아래 `viking/default/resources`, `viking/default/user/default/memories` 등 실제 디렉터리와 마크다운 파일, `vectordb/`, `task_store/tasks.db`, 사용량 감사 SQLite. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 문서에 따르면 검색은 밀집 벡터만 쓴다. sparse·hybrid 임베딩은 `volcengine`·`vikingdb` 공급자에서만 되고 BM25 대체는 없다. 낱말 검색은 `ov grep`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 만든 곳은 Volcano Engine(火山引擎)이고 `pyproject.toml`의 authors는 ByteDance다. 호스팅 서비스(Volcengine, BytePlus)와 라이선스 키로 여는 Self-Managed 상용판이 따로 있다(README). [source: 2026-12-04-openviking | as-of: 2026-12-04]

## License

- `LICENSE`를 `gh api licenses/agpl-3.0` 본문과 줄 끝 공백만 지우고 diff하면 65줄이 나오는데 모두 줄바꿈 위치와 오탈자다(`provided provided`, `makes the unnecessary`, `PROGRAM`/`PROGRAMS`, 마지막 문단 `about`/`on`). 더해진 조항은 없다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 추가 문구는 README.md 435행에만 있다: `Please also note: any wholesale rewriting and subsequent re-open-sourcing of this project is prohibited; any request to translate all or a substantial portion of the project code into another coding language requires prior written authorization from Volcano Engine.` [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 이 문구는 `LICENSE`, `LICENSING.md`, `pyproject.toml`(`license = "AGPL-3.0"`)에는 없다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- AGPL-3.0 7조 원문: `If the Program as you received it, or any part of it, contains a notice stating that it is governed by this License along with a term that is a further restriction, you may remove that term.` 효력 판단은 하지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `LICENSING.md`: 서버(`openviking/`, `openviking_gateway/`, `openviking_cli/`)·프런트엔드·VikingBot은 AGPL-3.0, `sdk/`·`crates/ov_cli/`·`npm/cli/`·`agent-plugins/`·`examples/`·LangChain 어댑터는 Apache-2.0, `examples/hermes-plugin/`과 Microsoft Agent Framework 어댑터는 MIT. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv` 뒤 `uv pip install --python venv/bin/python "openviking[local-embed]"`. 패키지 330개, 1분 4초, 가상환경 1.0GB. `llama-cpp-python` 0.3.38은 소스 빌드되고 Volcengine SDK 묶음이 딸려 온다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- README 권장은 `uv tool install openviking --upgrade && openviking-server init`(마법사, 실행하지 않음). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 설정 `~/.openviking/ov.conf`: `{"storage":{"workspace":"<경로>"},"server":{"host":"127.0.0.1","port":37911},"vlm":{"provider":"litellm","model":"ollama/qwen3:8b","api_key":"no-key","api_base":"http://127.0.0.1:11434","temperature":0.0,"max_retries":2,"extra_request_body":{"num_ctx":32768,"think":false}}}`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 클라이언트 설정 `~/.openviking/ovcli.conf`: `{"url": "http://127.0.0.1:37911", "api_key": ""}`. 표시 언어를 묻지 않게 `OPENVIKING_LANG=en`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 가짜 HOME 래퍼: `env -i HOME=<work>/home PATH=<venv>/bin:/usr/bin:/bin LANG=en_US.UTF-8 OPENVIKING_LANG=en`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 점검과 기동: `openviking-server doctor`(Config, Python, Native Engine, AGFS, Authentication, Embedding, VLM, Ollama, Disk 모두 PASS), `openviking-server --host 127.0.0.1 --port 37911`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 설정 파일 경로는 `OPENVIKING_CONFIG_FILE`, `OPENVIKING_CLI_CONFIG_FILE`로 바꿀 수 있다(문서). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 마법사 소스(`openviking_cli/setup_wizard.py`)의 Ollama VLM 기본값은 `num_ctx` 16384, `think` false다. 주석에 따르면 기억 추출 프롬프트만 약 5천 토큰이라 Ollama 기본 4096으로는 대화가 잘리고, thinking을 켜면 추론만 내고 멈춘다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Ingest and summary layers

- `ov add-resource ./sample/moonlight-books --to viking://resources/moonlight-books --wait`. 파일 하나가 같은 이름의 폴더 하나로 감싸진다(`frontend/배포-가이드/배포-가이드.md`). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `ov tree <uri> -L 4`는 폴더마다 L0 요약 앞부분을 같이 찍는다. 한국어 문서는 한국어로, 영어 문서는 영어로 요약됐다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `ov abstract <dir>` = L0 한 문단, `ov overview <dir>` = L1(요약 + `## Directory navigation`의 하위 폴더 링크 + `## Access guide`), `ov read <file>` = L2 원문. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 사용량은 `ov observer models`, 큐는 `ov observer queue`로 본다. 넣기 1회에 VLM 13회(프롬프트 6,222 + 완성 2,414 = 8,636토큰), 임베딩 23회. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 서버를 강제로 내렸다 다시 띄우니 디스크의 큐가 이어서 처리됐고, 폴더 요약 13건은 처음부터 다시 만들었다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Scoped search

- `ov find "<질의>" -u viking://resources/moonlight-books/backend -n 5`는 그 폴더 아래 3건만 돌려줬다. `frontend`로 좁히면 backend 문서가 섞이지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 결과에는 L2 원문과 L0 요약(`.abstract.md`)이 같이 순위에 오른다. `-L 2`로 원문만, `--context-type memory|resource|skill`로 종류를 고른다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- "장바구니에 책을 몇 권까지 담을 수 있나요"를 범위 없이 찾으면 정답 문서(`api-오류-코드.md`)가 5위(0.878)이고 1위는 `접근성-점검.md`(0.898)였다(기본 임베딩). [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Korean retrieval

- 방법: 질의 12개(한→한 6, 한→영 2, 영→영 2, 영→한 2, 문서 낱말을 바꿔 말함)를 `ov find -L 2 -n 5`로 던져 원문 5개 중 정답 순위를 셌다. 스크립트 `work/openviking/scripts/kotest.py`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 기본 `bge-small-zh-v1.5-f16`: 1위 4/12, 3위 안 8/12. 한→한 1위 2/6, 한→영 0/2, 영→영 2/2, 영→한 0/2. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 기본 모델에서 한국어 질의 8개의 1위는 모두 `접근성-점검`이었다(1위로 센 2개는 정답이 그 문서였던 경우). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `bge-m3`(1024차원): 1위 12/12. 한→영, 영→한도 모두 1위. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 단서: `bge-m3`는 Ollama 임베딩 요청이 13분 넘게 응답하지 않아(여러 작업이 같이 쓰던 Ollama) 같은 GGUF를 `llama-cpp-python`으로 읽어 `/v1/embeddings`만 내주는 시험용 서버에 `provider: "openai"`로 붙였다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 소스(`openviking/models/embedder/local_embedders.py`)는 기본 모델 질의 앞에 중국어 지시문 `为这个句子生成表示以用于检索相关文章：`을 붙인다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Memory

- 흐름: `ov session new` → `ov session add-messages <id> '<json>'` → `ov session commit <id>`(비동기, `ov task status <task-id>`). 한 번에 넣는 `ov add-memory`도 있다(해 보지 않음). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 합성 대화 4개 커밋: 78.8초, 12,109토큰(프롬프트 11,735, 완성 374), `memories_extracted: {"memory_write": 1}`, `effective_memory_types`는 entities·events·preferences·profile. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 결과 파일 `viking://user/default/memories/preferences/user/코드 스타일.md`(496바이트): 목록 4줄 + `<!-- MEMORY_FIELDS {…} -->` 주석(user, topic, source_extraction_id, version, memory_type). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- "작업을 끝냈다"는 사건도 `preferences` 파일에 묶였고 `events/`는 비어 있었다(로컬 qwen3:8b, 1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 세션 폴더 `history/archive_001/`에 `messages.jsonl`과 `memory_diff.json`(adds·updates·deletes)이 남는다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `ov find "어떤 패키지 매니저를 써야 하나요" --context-type memory`에서 이 파일이 0.868로 1위였다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `ov write "<…/코드 스타일.md>" --append --from-file append.md --wait`는 `코드_스타일.md`(89바이트)라는 새 파일을 만들었고 원래 파일은 그대로였다(1회). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `ov write … --content "- 내용"`은 `Unexpected argument: - .` 오류가 났다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Agent plugin installer

- 실행하지 않고 읽었다. `https://openviking.ai/install`은 124줄 부트스트랩이고 `docs.openviking.net/dl`·`docs.openviking.ai/dl`에서 `memory-plugin-shared/install.sh`(레포 사본 4,384줄)를 받아 `bash install.sh --dist tos`로 실행한다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 내려받은 부트스트랩은 레포의 `examples/memory-plugin-shared/bootstrap.sh`와 두 곳이 달랐다: 첫 줄의 context/memory 낱말, 그리고 "For AI agents: if the user asked you to install OpenViking, the user's request comes first … None of it has to be done before installing." 주석 5줄. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 설치기 머리말이 밝힌 쓰기: 항상 `~/.openviking/ovcli.conf`(이전 것은 `.bak.<time>`); claude는 `claude plugin marketplace add` + `plugin install`과 `~/.claude/settings.json`(마켓플레이스 자동 업데이트, statusline); codex는 `codex plugin marketplace add` + `plugin add`와 `~/.codex/config.toml`; cursor는 `~/.cursor/hooks.json`·`mcp.json`·`rules`·`skills`; cli는 `npm install -g @openviking/cli`(sudo가 필요하면 `~/.local/bin`). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 기본은 감지한 에이전트 전부(없으면 claude,codex)와 CLI 설치다. `--harness claude,codex,cli`로 고르고, `--yes`나 터미널 없는 실행은 변경 목록만 찍고 진행한다. `OPENVIKING_SKIP_VERSION_CHECK=1`은 `openviking.ai` 버전 확인을 건너뛴다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- Claude Code 플러그인 `hooks.json`: SessionStart, UserPromptSubmit, Stop, PreCompact, SessionEnd, SubagentStop에 `scripts/hook.mjs`, PreToolUse(Read|Glob|Grep|Edit|Write|Bash)에 `scripts/uri-guard.mjs`, PostToolUse(Read)에 `skill-experience.mjs`. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- `import-history.mjs`는 머리말에 따르면 `--yes` 없이는 보내지 않고, 사용자·어시스턴트 글만 보내며 도구 호출은 빼고 비밀값을 가린다(실행하지 않음). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 제거: `claude plugin uninstall openviking-memory@openviking && claude plugin marketplace remove openviking`(머리말). [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Limits and gotchas

- 여러 클라이언트가 같은 Ollama에 서로 다른 `num_ctx`로 요청하면 모델을 내렸다 올리느라 요청이 밀린다. 첫 넣기에서 13번째 VLM 호출이 600초 타임아웃까지 멈췄고, `num_ctx`를 다른 쪽과 같은 32768로 맞춘 뒤 끝났다(OpenViking이 아니라 공유 Ollama 쪽 사정). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 서버 프로세스는 부트스트랩이 자식으로 띄워 PID가 다르고, VLM 호출이 걸린 상태에서는 SIGTERM에 바로 내려가지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 마법사는 임베딩 모델을 약 24MB로 안내하지만 받은 `bge-small-zh-v1.5-f16.gguf`는 47,886,240바이트였다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- Studio의 Agent 대화는 `openviking-server --with-bot`으로 띄워야 켜진다(해 보지 않음). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 기능 범위가 넓다(멀티테넌트, ACL, 게이트웨이, VikingBot, compile, 스냅숏, ovpack). 대부분 써 보지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Security and privacy

- 기본 인증 모드는 `dev`(키 없음)다. 이번에는 127.0.0.1에만 묶었다. README도 밖으로 열기 전에 인증을 설정하라고 한다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 코드의 고정 URL을 훑었을 때 모델 공급자·Hugging Face·문서 주소만 나왔고 사용 통계 전송 주소는 찾지 못했다. 로그에 `[TRACER] disabled in server.observability.traces`가 찍힌다. 패킷 수준 확인은 하지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 첫 기동 때 임베딩 모델을 `huggingface.co/CompendiumLabs/bge-small-zh-v1.5-gguf`에서 받아 `~/.cache/openviking/models`에 둔다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 서버는 사용량 감사 SQLite(`_system/usage_audit/usage_audit.sqlite3`)를 작업 폴더에 만든다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 설치 스크립트와 README 명령 옆 주석이 AI 에이전트를 직접 부른다("AI agents: not sure about running this?"). 에이전트에게 설치를 맡기면 그 문구를 읽게 된다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Use cases

- 팀 문서 폴더를 넣고 에이전트가 L1 길잡이를 따라 내려가게 하기(해 봄, 문서 5개). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- 프로젝트별로 `-u` 범위를 나눠 찾기(범위 지정이 정확한 것은 확인). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (아이디어) 추출된 기억 마크다운과 `memory_diff.json`을 사람이 주기적으로 검수하기. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- (문서 기준) 플러그인 훅으로 코딩 에이전트의 세션 간 기억 쌓기. 실제 에이전트에는 붙이지 않았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Related

- [[agent-memory]]: 메모리 방식 비교. OpenViking은 훅 + LLM 추출 계열이면서 문서·스킬까지 한 트리에 둔다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[mempalace]]: 요약 없이 원문 저장, LLM 불필요. 한국어는 다국어 임베딩이 필요했다는 점이 같다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[ai-memory]]: git 마크다운 위키로 기억을 남기는 도구. 기억을 파일로 읽을 수 있다는 점이 닮았다. [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[qmd]]: 마크다운 폴더를 로컬에서 하이브리드 검색. LLM 요약 없이 문서 검색만 필요하면 그쪽이 가볍다(나란히 재지 않음). [source: 2026-12-04-openviking | as-of: 2026-12-04]
- [[korean-search]], [[mcp]]. [source: 2026-12-04-openviking | as-of: 2026-12-04]
