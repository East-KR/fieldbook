---
name: qmd
description: 마크다운 폴더를 SQLite 하나에 색인해 키워드·벡터·하이브리드로 로컬 검색하고 MCP 서버로 에이전트에 여는 CLI. qmd 설치, 검색 모드 선택, 한국어 질의, MCP 연결을 할 때 읽는다.
aliases: ["qmd", "QMD", "Query Markup Documents", "@tobilu/qmd", "tobi/qmd", "큐엠디"]
metadata:
  type: tool
  repo: tobi/qmd
  homepage: https://github.com/tobi/qmd
  license: MIT
  tags: [AI, 로컬 검색, MCP]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-qmd, 2026-12-01-agentmemory, 2026-12-04-leann, 2026-12-04-orama]
  goals: [context-cost, mcp-integration]
  use_when: "이미 글로 남긴 문서(명세, 회의록, 라이브러리 README)를 API 키 없이 로컬에서 찾아 에이전트에 MCP로 줄 때. 코드 심볼·에러 문구는 `search`(0.2초), 기억나는 대로 묻는 질문은 하이브리드 `query`(3초 안팎)가 맞혔다(1회)."
  avoid_when: "한국어 문서를 자연어 질문 그대로 던질 때(기본 질의 확장이 엉뚱한 말로 바꿔 순위가 틀어짐, lex:/vec:로 나눠 쓰거나 Qwen3 임베딩으로 바꾼다), 2GB 넘는 모델을 받을 여유가 없을 때(키워드만 쓴다), 에이전트 세션 흔적을 자동으로 쌓을 때(agentmemory)."
  install_risk: medium
  cost: "설치 59초(209 packages, node_modules 271MB), 모델 3개 2.1GB 받기 843.5초, 첫 키워드 검색까지 3분·첫 하이브리드 검색까지 17분, search 0.2초·query 3초 안팎(1회)"
  evidence: one-run
---

## Current picture

- qmd는 마크다운 문서를 SQLite 파일 하나에 색인하고, 맥에서 도는 작은 GGUF 모델 세 개(약 2.1GB)로 의미 검색까지 하는 로컬 검색 CLI다. API 키가 필요 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 직접 써 본 버전은 v2.9.0(8be0c42), Apple M5 Pro 48GB, Node 22, Bun 없음(`tsx`로 실행). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 검색 명령 셋: `search`(BM25, 0.2초, 모델 없음), `vsearch`(벡터, 2.5초), `query`(하이브리드, 3초 안팎). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 정확한 이름·코드 심볼·에러 문구는 `search`, 기억나는 대로 묻는 질문은 `query`가 이겼다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 문서에는 하이브리드가 대체로 잘 맞혔고, 한국어 질문으로 영어 문서도 찾았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어 문서(회의록)에서는 질의 확장이 "표가 느려지는 문제"를 "자동차 수선"으로 바꿔 순위가 틀어졌다. `lex:`/`vec:`로 직접 나눠 쓰면 정답이 0.99로 1위가 됐다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 임베딩을 Qwen3-Embedding-0.6B로 바꾸면 첫 질문에서 정답이 1위로 올랐지만 문서 4개짜리 작은 시험이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 처음 모델 3개를 받는 데 843초(약 14분)가 걸렸다. 키워드 검색만 쓰면 모델은 필요 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 가장 중요한 주의점: HTTP MCP 서버에는 인증이 없고, `--host 0.0.0.0`이면 Host 검사가 꺼진다. 클론에서 `npm install` 하면 `.git/hooks/pre-push`에 훅이 깔린다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 세션 기억과의 비교: 이미 글로 남긴 지식(명세, 회의록)은 qmd, 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 [[agentmemory]]라는 것이 agentmemory 글의 결론이다([[agent-memory]]). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Search modes compared, Korean, Embedding model swap, MCP server, Agent skill, Data locations, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 로컬 문서 검색에 맞다: 정확한 문자열(`GGML_METAL_NO_RESIDENCY`)은 `search`가 한 문서만 정확히 냈고, 영어 질문에는 하이브리드 `query`가 1위를 크게 벌렸으며(1.00, 0.59, 0.28), 한국어 질문으로 영어 문서도 찾았다. 코퍼스는 영어 22개와 직접 쓴 한국어 회의록 4개다(1회, [[hybrid-search]]). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (판정) 한국어는 손을 대야 한다: 키워드는 "로그인이 자꾸 풀리는 문제"가 0건이었고, 기본 질의 확장이 "표가 느려지는 문제"를 "자동차 수선"으로 바꿔 정답을 밀어냈다. `lex:`(조사 뺀 명사)·`vec:`(풀어 쓴 문장)로 나누면 정답이 0.99로 1위였고, Qwen3-Embedding으로 바꾸면 한 질문에서 1위로 올랐다(문서 4개, 참고용, [[korean-search]])(1회). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (판정) 에이전트 연결은 절반만 봤다: MCP stdio 도구 5개와 HTTP `/query`(새 질의 약 2.1초)까지 확인했고 실제 에이전트 등록은 하지 않았다. 세션 흔적을 자동으로 쌓는 [[agentmemory]]와 달리 이미 쓴 글을 색인하는 쪽이고, 작업 메모를 다시 색인해 세션 기억으로 쓰는 것은 아이디어 단계다([[agent-memory]])(1회). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "GB 단위 내려받기". `vsearch`·`query`에는 모델 3개 2.1GB가 필요하고 받는 데 843.5초가 걸렸다([[cautions-low]] 311번). HTTP MCP 서버는 인증이 없고 기본은 localhost와 Origin/Host 검사지만 `--host 0.0.0.0`이면 Host 검사가 꺼진다([[cautions-medium]] 106번, 문서 기준). 클론에서 `npm install`하면 `prepare`가 클론의 `.git/hooks/pre-push`에 훅을 깐다(107번). README의 `npm install -g`는 사용자가 고른 설치이고, `qmd skill install --global`·플러그인 설치는 따로 부르면 전역 에이전트 설정을 바꾼다(291번). 기본 데이터는 `~/.cache/qmd`·`~/.config/qmd`(303번), HTTP 서버는 직접 꺼야 한다(305번). 낮추는 법: 키워드 검색만 먼저 쓰고, `XDG_CACHE_HOME`·`XDG_CONFIG_HOME`이나 `qmd init`으로 프로젝트 안에 두며, HTTP는 localhost로만 연다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (판정) 비용: 설치 59초, 첫 키워드 검색까지 3분이지만 첫 하이브리드 검색까지 17분(모델 받기 843.5초)이고, 모델 캐시는 한국어 임베딩까지 더하면 2.7GB다. 질의당 `search` 0.2초, `query` 3초 안팎이었다(1회). [source: 2026-12-01-qmd | as-of: 2026-12-01]

## What it is

- 폴더 하나가 컬렉션 하나이고, 컬렉션마다 한 줄 설명(컨텍스트)을 붙인다. 컨텍스트는 검색 결과마다 같이 나온다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 결과마다 `#9ceb9e` 같은 짧은 docid, 줄 번호, 폴더 컨텍스트가 붙어 에이전트가 `get`으로 원문을 바로 읽을 수 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델 3개는 HuggingFace에서 한 번 받아 두고 node-llama-cpp로 Metal GPU에서 돌린다. 외부 API를 부르지 않는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델: 임베딩 embeddinggemma-300M(318MB), 질의 확장 qmd-query-expansion-1.7B(1.2GB), 재정렬 Qwen3-Reranker-0.6B(610MB). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- CLI 외에 MCP 서버(stdio, HTTP)와 Node 라이브러리로 쓸 수 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- MIT 라이선스, 스타 31,752(2026-12-01), CHANGELOG 91KB로 릴리스가 잦다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## How to run

- README 설치: `npm install -g @tobilu/qmd`. 이번에는 전역 대신 클론 안에서 `npm install --no-audit --no-fund`를 했고 59초 걸렸다(209 packages). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 클론: `git clone --depth 1 https://github.com/tobi/qmd.git ~/Desktop/Dev/OSS/repos/qmd`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `prepare` 스크립트(`node scripts/install-hooks.mjs && node scripts/build.mjs`)가 `.git/hooks/pre-push` 훅을 깔고 `tsc`로 빌드한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 네이티브 모듈(better-sqlite3, node-llama-cpp, tree-sitter)은 미리 빌드된 바이너리를 써서 원격 스크립트 실행이나 폴더 밖 쓰기가 없었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- brew 없이도 better-sqlite3 내장 SQLite와 sqlite-vec으로 돌았다(README macOS 요구사항은 `brew install sqlite`). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 컬렉션 등록: `qmd collection add ./trending --name trending`. 22개 문서 색인에 1.7초, 이 단계는 모델이 필요 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 컨텍스트: `qmd context add qmd://trending "<한 줄 설명>"`, 확인은 `qmd context list`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델 받기와 임베딩: `qmd pull`(843.5초), `qmd embed`(문서 22개를 351 chunk로, 7초). chunk는 900토큰, 15% 겹침. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 원문 읽기: `qmd get "#9ceb9e:1:25"`(`:시작줄:줄수`), 여러 개는 `multi-get`에 glob이나 docid 목록. 목록은 `qmd ls trending`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 상태 점검: `qmd status`, `qmd doctor`(환경변수 override, 모델 캐시, Metal GPU 탐지를 보여 준다). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 키워드 검색만 먼저 시작하고, 쓸 만하면 `qmd pull && qmd embed`로 의미 검색을 켜는 순서를 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 최소 흐름: `qmd collection add ./notes --name notes` → `qmd search "SameSite"` → `qmd pull && qmd embed` → `qmd query $'lex: 그리드 스크롤\nvec: 행이 많으면 표 스크롤이 끊기는 문제'`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `qmd collection update-cmd <name> 'git stash && git pull --rebase --ff-only && git stash pop'`를 걸어 두라고 `qmd status`가 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 프로젝트 로컬 인덱스: 폴더에서 `qmd init`을 하면 `.qmd/index.yml`과 `.qmd/index.sqlite`가 생기고, 그 아래에서 실행한 qmd는 전역 인덱스 대신 이것을 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Search modes compared

| 명령 | 방식 | 모델 | 시간 |
| --- | --- | --- | --- |
| `search` | SQLite FTS5 BM25 키워드 | 없음 | 0.2초 |
| `vsearch` | 벡터(질의 확장 포함) | 임베딩, 질의 확장 | 2.5초 |
| `query` | 두 결과를 RRF로 합치고 재정렬 | 임베딩, 질의 확장, 재정렬 | 3초 안팎 |

- 질의 확장은 작은 LLM이 질문을 `lex:`(키워드), `vec:`(의미), `hyde:`(가상 답 문장)로 바꿔 쓰는 단계다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 점수는 방식마다 계산법이 달라 같은 칸 안에서만 비교한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 질문 "render UI from agent JSON", 상위 3개. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `search`: a2ui 0.43, ffmpeg-skill 0.42, univer 0.41. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `vsearch`: a2ui 0.61, ag-ui 0.56, google-labs-code design.md 0.48. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `query`: a2ui 1.00, ag-ui 0.59, ffmpeg-skill 0.28. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - 세 방식 모두 A2UI README가 1위, 차이는 2위부터. 하이브리드는 1위와 나머지가 확실히 벌어진다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어 질문 "API 키 없이 실행 가능한 도구"(문서는 영어). [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `search`: 0건(같은 단어가 없다). [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `vsearch`: ffmpeg-skill 0.43, chrome-devtools-mcp 0.40, ag-ui 0.39. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `query`: ffmpeg-skill 0.95, chrome-devtools-mcp 0.38, ag-ui 0.25. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - ffmpeg-skill README에 "No cloud · No API keys" 줄이 있다. 영어 질문 "tools that run locally without an API key"의 `vsearch` 1위도 이 문서(0.47). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어 질문 "에이전트가 보낸 JSON으로 화면 그리기": `search` 0건, `vsearch` AG-UI 0.48과 A2UI 0.46이 1, 2위. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 정확한 문자열 `GGML_METAL_NO_RESIDENCY`(CHANGELOG에만 있음). [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `search`: CHANGELOG 하나만 0.70으로 정확히 반환. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `vsearch`: CHANGELOG 0.42가 1위지만 modern-web-guidance 0.38, design.md 0.31이 따라 붙었다. 확장 모델이 "residency"를 거주 요건으로 읽었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - 코드 심볼, 설정 키, 에러 메시지처럼 정확한 문자열은 `search`가 빠르고 정확하다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 자유 문장 "how do I keep the search index out of my home folder"는 modern-web-guidance README가 1위(0.75)로 빗나갔다. 확장이 `lex: guide to managing`, `lex: tips for organizing`처럼 핵심 단어가 빠진 검색어를 만들었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 같은 의도를 구조화 질의로 쓰면 `qmd init` 줄이 있는 CLAUDE.md가 100%로 1위였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Korean

- 키워드 검색은 조사가 붙은 한국어에 약하다. `로그인이 자꾸 풀리는 문제`는 0건, `로그인`은 2건(장애 회고, 기술 검토), `SameSite`는 장애 회고 1건. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `로그인`이 회고의 "로그인해야"까지 걸리는 것으로 보아 검색어가 앞부분부터 맞춰지는 방식이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 문서에 한국어로 물으면 `search`는 늘 0건이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "로그인이 자꾸 풀리는 문제"(정답: 장애 회고): `vsearch` 장애 회고 0.51, `query` 장애 회고 0.91로 1위. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "표가 느려지는 문제"(정답: 주간회의): 질의 확장이 `lex: 자동차 수선`, `lex: 무게 증가`, `vec: 무게 즙증`을 만들었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `vsearch`는 점수 하한 0.3을 넘는 결과가 0건. [source: 2026-12-01-qmd | as-of: 2026-12-01]
  - `query`는 장애 회고 0.75를 1위, 주간회의 0.38을 2위로 냈다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 해법 1, 구조화 질의로 확장을 건너뛴다. 한 줄에 하나씩 `intent:`, `lex:`, `vec:`를 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 예: `qmd query $'intent: 목록 화면 성능\nlex: 그리드 스크롤\nvec: 행이 많으면 표 스크롤이 끊기는 문제' -n 3`은 주간회의 0.99를 1위로 냈다(2위 장애 회고 0.38, 3위 화면이관 리뷰 0.25). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 구조화 질의 출력은 `Structured search: 2 queries (lex+vec)`로 시작하고 확장 단계가 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 키워드 `lex:`에는 조사 없는 명사형(`그리드 스크롤`)을 쓰고, `vec:`에는 의미를 풀어 쓴 한 문장을 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd가 주는 에이전트 스킬도 "내장 확장 모델보다 에이전트가 질의를 더 잘 쓰니 lex/vec/hyde를 직접 써라"라고 안내한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 영어 식별자도 확장 모델이 엉뚱하게 읽었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Embedding model swap

- README는 기본 임베딩 모델이 영어 위주라고 밝히고 한국어·중국어·일본어에는 Qwen3-Embedding-0.6B를 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 기본 인덱스는 두고 `ko`라는 이름의 인덱스를 따로 만들어 설정 파일에만 모델을 지정했다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 설정 `xdg-config/qmd/ko.yml`: `models:` 아래 `embed: hf:Qwen/Qwen3-Embedding-0.6B-GGUF/Qwen3-Embedding-0.6B-Q8_0.gguf`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 실행: `qmd --index ko update && qmd --index ko embed`. 4 chunk 임베딩, 모델 다운로드(610MB) 포함 244초(출력상 4m 4s). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델을 바꾸면 기존 벡터와 호환되지 않아 `qmd embed -f`로 전부 다시 만들어야 한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 비교 방법: `vec:` 한 줄과 `--no-rerank`로 확장·재정렬을 빼고 두 인덱스에 같은 질문 3개를 던졌다. 점수는 항상 1위 1.00, 2위 0.50이라 순위만 의미가 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "표가 느려지는 문제": 기본 모델은 장애 회고, Qwen3는 정답인 주간회의를 1위로. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "배포 후 자꾸 다시 로그인해야 함": 두 모델 모두 장애 회고 1위(정답). 2위만 다르다(기본 주간회의, Qwen3 화면이관 리뷰). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- "날짜 표기가 예전 화면과 다름": 두 모델 모두 화면이관 리뷰 1위(정답). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 문서가 4개뿐이라 참고용이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## MCP server

- `qmd mcp`는 stdio MCP 서버다. 파이썬 스크립트로 initialize, tools/list, status 순서로 확인했다. 서버는 `qmd 2.9.0`, protocol `2025-06-18`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 도구 5개: `query`, `get`, `multi_get`, `status`, `metadata`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `query(query, searches, limit, minScore, candidateLimit, collections, filter, intent, rerank)`: 자유 문장(`query`)이나 구조화 질의(`searches`) 중 하나를 받는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `get(file, fromLine, maxLines, lineNumbers)`: 경로나 docid(`#abc123`)로 원문. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `multi_get(pattern, maxLines, maxBytes, lineNumbers)`: glob, 쉼표 목록, docid로 여러 문서. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `status()`: 컬렉션, 문서 수, 상태. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `metadata(collections, match, filter, keyLimit, keyOffset, valueLimit, valueOffset, sort, minCount)`: 메타데이터 키와 값 분포 탐색. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- HTTP: `qmd mcp --http --port 5450`. 모델이 메모리에 남아 여러 클라이언트가 서버 하나를 같이 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 엔드포인트: MCP `/mcp`, MCP 없이 쓰는 `/query`와 `/health`(`{"status":"ok","uptime":19}`). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `/query` 본문 예: `{"searches":[{"type":"vec","query":"API 키 없이 실행 가능한 도구"}],"limit":3}`. 결과 1위 ffmpeg-skill 0.95, 2위 chrome-devtools-mcp 0.38. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 서버 로그: 첫 `/query` 3556ms(모델 로딩), 이후 재정렬 포함 새 질의 2140ms, `tools/list` 18ms. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 에이전트 등록 설정(실행하지 않음): `{"mcpServers":{"qmd":{"command":"qmd","args":["mcp"]}}}`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 플러그인 경로(실행하지 않음): `claude plugin marketplace add tobi/qmd`, `claude plugin install qmd@qmd`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 서버 종료는 PID로 끄고 `lsof -i :5450`으로 포트가 빈 것을 확인했다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Agent skill

- `qmd skill install`은 현재 폴더의 `.agents/skills/qmd`에 스킬을 쓰고, `--yes`면 `.claude/skills/qmd` 링크도 만든다. 예제 폴더 안에서만 실행했다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 설치되는 SKILL.md는 짧은 부트스트랩이고, 실제 지침은 실행 때 `qmd skill show`로 설치된 버전에 맞춰 불러온다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 전역 설치 `qmd skill install --global`은 `~/.agents/skills`, `~/.claude/skills`에 쓰므로 실행하지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Data locations

- 기본: 인덱스와 모델은 `~/.cache/qmd`, 설정은 `~/.config/qmd`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `XDG_CACHE_HOME`은 기본 인덱스 캐시, 모델 캐시, MCP 데몬 PID 파일을 옮긴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `XDG_CONFIG_HOME`은 `QMD_CONFIG_DIR`이 없을 때 설정을 `$XDG_CONFIG_HOME/qmd`로 옮긴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 이번 설정(`env.sh`): `XDG_CACHE_HOME=~/Desktop/Dev/OSS/work/qmd/xdg-cache`, `XDG_CONFIG_HOME=~/Desktop/Dev/OSS/work/qmd/xdg-config`, `PATH=~/Desktop/Dev/OSS/repos/qmd/bin:$PATH`. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 이 설정으로 `~/.cache/qmd`, `~/.config/qmd`, `~/.agents/skills/qmd`, `~/.claude/skills/qmd`는 생기지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 폴더 밖에 남은 것: `~/.npm` 캐시, 캡처용 `~/.cache/uv`와 Playwright 브라우저 캐시. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `qmd doctor`가 `⚠ environment overrides: 4 set`으로 어떤 변수가 무엇을 옮기는지 알려 준다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 브라우저에서 HTTP `/query`를 부르려면 `QMD_ALLOWED_ORIGINS`로 출처를 열어야 한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Observed results

- 크기와 시간은 `metrics/2026-12-01-qmd.md`에 모았다. 핵심만 적는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델 3개 2.1GB, 받는 데 843.5초. 한국어용 Qwen3 임베딩 610MB 추가. 모델 디렉터리는 모델 4개 2.7GB. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 인덱스 `index.sqlite` 8.3MB, `ko.sqlite` 4.4MB, 회의록 예제 `.qmd/` 4MB. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 설치 1분(59초), 첫 키워드 검색까지 3분, 첫 하이브리드 검색까지 17분. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 클론 276MB 중 node_modules가 271MB. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `qmd doctor`: SQLite 3.54.1, better-sqlite3 13.2.0, sqlite-vec v0.1.9, GPU metal, VRAM 37.4GB. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 코퍼스: 영어 22개 문서(README 15개, qmd 문서 7개) 약 700KB, 한국어 예시 회의록 4개(직접 쓴 예시 데이터). [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Limits and gotchas

- 기본 질의 확장 모델은 한국어를 잘 다루지 못한다("표가 느려지는 문제" → "자동차 수선", "무게 즙증"). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 점수 하한 0.3(min-score) 미만이면 결과가 0건이 된다. `vsearch "표가 느려지는 문제"`가 그랬다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 기본 임베딩 모델은 영어 위주다. 한국어가 많으면 Qwen3-Embedding으로 바꾸고 `qmd embed -f`로 다시 임베딩한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `GGML_METAL_NO_RESIDENCY`는 qmd 런처가 맥에서 알아서 켜는 값이라 `qmd doctor` 출력에도 나온다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- Bun이 없으면 `bin/qmd`가 `tsx`로 소스를 바로 실행한다. 쓰는 데 차이는 없었다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 원격 임베딩(OpenAI 호환 서버)과 원격 재정렬은 서버나 키가 필요해 해 보지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Security and privacy

- HTTP MCP 서버에는 인증이 없다. 기본은 localhost만 열고 Origin/Host 검사로 웹 페이지가 인덱스를 읽지 못하게 막는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- `--host 0.0.0.0`으로 열면 Host 검사가 꺼지므로 바깥에 열 때는 앞에 인증을 둔다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 클론에서 `npm install`을 하면 `prepare` 스크립트가 `.git/hooks/pre-push`에 훅을 깐다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 모델과 검색 모두 로컬이라 외부 API 호출과 API 키가 없다. 모델 다운로드는 HuggingFace에서 받는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 이번 실행에서 qmd 프로세스는 남지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Use cases

- 팀 문서·회의록 검색(해 봄, 예시 회의록 4개): 문서 저장소에서 `qmd init`을 하면 `.qmd/` 안에만 생기고 문서에 없는 말로 물어도 찾았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) 한국어 문서 중심이면 임베딩을 Qwen3로 바꾸고 검색어를 lex/vec로 나눠 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) `qmd collection update-cmd`에 `git pull`을 걸어 위키 저장소를 당겨 온 뒤 다시 색인한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 코딩 에이전트 문서 검색(일부 해 봄): MCP 도구 목록과 `/query` 호출까지만 해 봤다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) Claude Code나 Codex에 MCP나 스킬로 붙여 설계 문서와 ADR, 이전 작업 메모를 검색하고 `get`으로 원문을 읽게 한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) 에이전트 작업 메모를 `qmd update && qmd embed`로 다시 색인해 세션을 넘는 기억 저장소로 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 현대화 화면 비교 기록 찾기(해 봄, 예시 회의록만): "날짜 표기가 예전 화면과 다름"으로 화면 이관 리뷰 메모가 1위. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) as-is/to-be 비교 결과, 이관 규칙, 화면 명세를 모아 "조회 버튼 위치를 되돌린 화면"처럼 찾는다. 화면 ID나 컴포넌트 이름은 `search`가 더 정확하다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 라이브러리 문서 오프라인 검색(해 봄, README 15개): 팀 라이브러리 README와 docs를 컬렉션으로 등록해 인터넷 없이 질문으로 찾는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) HTTP 모드의 `/query`를 사내 도구에서 부른다. 인증은 따로 붙여야 한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## Related

- [[hybrid-search]] — `search`/`vsearch`/`query` 비교와 질의 확장. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[korean-search]] — 한국어 회의록 시험과 lex/vec 우회법. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[embeddings]] — 기본·한국어 임베딩 모델과 chunk 설정. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[mcp]] — `qmd mcp` stdio·HTTP 서버, 다른 MCP 서버와의 비교표. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[agent-skills]] — `qmd skill install`의 설치 위치. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[legacy-modernization]] — 화면 이관 기록 찾기. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[a2ui]], [[ag-ui]], [[chrome-devtools-mcp]], [[modern-web-guidance]] — README가 qmd 시험 코퍼스에 들어 있던 대상. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[claude-code]] — MCP나 스킬로 붙일 대상 에이전트. [[codex]]도 대상이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[cautions]] — HTTP 서버 인증 없음과 git 훅 주의점 순위.
- [[2026-12-01-qmd]] — 원문 글.
- [[agentmemory]] — 문서 검색(qmd)과 세션 기억(agentmemory) 비교. qmd 글의 "에이전트 작업 메모를 다시 색인해 기억 저장소로" 아이디어를 agentmemory는 훅으로 자동화하지만 상주 서버와 975MB 의존성이 든다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agent-memory]] — 세션을 넘는 기억 저장소 방식 비교(qmd는 문서 검색으로 대신하는 쪽).
- [[leann]] — 임베딩을 지워 색인을 줄이는 벡터 색인. 문서 몇백 개 규모에서는 qmd가 낫고(하이브리드 융합, 검색 3초 안팎), 색인 크기가 문제일 때 LEANN. [source: 2026-12-04-leann | as-of: 2026-12-04]
- [[orama]] — 같은 하이브리드 검색을 브라우저 라이브러리로 준다. 한국어는 토크나이저를 직접 정해야 했다. [source: 2026-12-04-orama | as-of: 2026-12-04]
