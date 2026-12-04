---
name: agent-memory
description: 에이전트 메모리(세션 기억). 코딩 에이전트의 세션 기록·결정·교훈을 세션과 에이전트를 넘어 다시 꺼내 쓰게 하는 저장소와 방식. 훅으로 자동 기록하는 서버(agentmemory), 에이전트가 남긴 세션 파일을 색인하는 뷰어(agentsview), 작업 메모를 문서 검색으로 대신하는 방식(qmd), 지난 실패를 지침 파일에 쓰는 명령(headroom learn), 문서 묶음을 한 번 증류한 읽기 전용 위키(knowledge-wiki), 지금 작업의 상태를 파일로 들고 다니며 훅으로 다시 넣는 계획 스킬(planning-with-files)을 비교하고, 무엇을 고를지와 세션 기록에 남는 민감한 내용을 볼 때 읽는다.
aliases: ["에이전트 메모리", "agent memory", "세션 기억", "세션 메모리", "에이전트 기억", "세션을 넘는 기억 저장소", "cross-session memory", "memory_recall", "agentsview mcp --profile memory", "import-jsonl"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트 메모리, Claude Code, Codex, 로컬 검색]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-qmd, 2026-12-01-headroom, 2026-12-01-thinkrail, 2026-12-02-knowledge-wiki, 2026-12-04-planning-with-files, 2026-12-04-context-engineering-skills]
---

## Current picture

- 위키에서 세션을 넘는 기억을 다룬 방식은 넷이다: [[agentmemory]]는 훅이 보내는 프롬프트·도구 호출·답변을 상주 서버에 자동 기록하고, [[agentsview]]는 에이전트가 이미 남긴 세션 파일(`~/.claude/projects`, `~/.codex/sessions`)을 SQLite에 색인하며, [[qmd]]는 작업 메모를 다시 색인하는 아이디어, [[headroom]] `learn`은 지난 실패를 지침 파일에 쓰는 명령이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 직접 해 본 것: agentmemory를 키 없는 모드로 띄워 합성 Claude Code 훅 세션 3개로 저장·BM25 검색(1~39ms)·리플레이·MCP 48개를 확인했고, agentsview로 가짜 세션 7개(Claude Code 4, Codex 3)를 읽어 검색·최근 편집·MCP 도구 호출까지 했다. 둘 다 실제 에이전트에 붙이지는 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 결과: agentmemory에 "날짜 표기"를 물으니 `memory_save`로 저장한 이관 규칙(yyyy.MM.dd)과 그 세션 프롬프트가 같이 나왔고, `SameSite`·"logout loop"로 고친 파일과 명령 출력이 나왔다. agentsview는 `OrderGrid`를 메시지·도구 입력·도구 결과에서 찾았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 키 없는 모드의 한계: agentmemory 지식 그래프는 파일 노드만 생기고 관계는 0개였다(개념은 LLM이 뽑아야 채워진다). agentsview의 의미 검색은 모델 295MB를 받아야 해서 켜지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 고르는 법(agentmemory 글의 결론): 이미 글로 남긴 지식(명세, 회의록)은 qmd, 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 agentmemory. 정확한 문자열(에러 메시지, 설정 키, 화면 ID)로 지난 수정을 찾는 일은 키 없는 BM25로도 잘 됐다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 무게: agentmemory는 의존성 190개 975MB(그중 Claude Agent SDK 맥용 `claude` 384MB)와 상주 서버(엔진 iii + 워커 3개), agentsview는 바이너리 하나 148MB, qmd는 벡터를 쓸 때 모델 약 2.1GB. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 한국어: agentmemory BM25는 앞부분 일치로 조사 붙은 꼴("로그인이")을 찾지만 바꿔 말한 질의("로그아웃 반복")는 0건, agentsview 웹 검색(FTS5 낱말 단위)은 조사 붙은 낱말을 놓쳤다. 자세한 것은 [[korean-search]]. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가장 중요한 주의점: 세션 기록에는 작업 폴더 절대 경로(사용자 이름 포함)·프롬프트·도구 입력·출력이 들어간다. agentmemory 뷰어 포트는 같은 맥의 프로세스에 토큰 없이 세션 전체를 내줬고, agentsview 대화 화면은 탐지된 비밀값을 가리지 않았으며, agentsview 인사이트는 세션 요약을 `claude -p`로 보낸다. 순위는 [[cautions]]. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 문서로만 본 다섯째 방식: [[thinkrail]]은 숨은 기억 저장소나 훅 기록 대신 결정을 레포의 `SPEC.md`(커밋)와 task-spec(`.thinkrail/context/`, git 밖)에 남기고 BM25F `spec_search`로 꺼낸다. "gets better every time"의 실체는 스펙·스킬·확장 파일과 로컬 Insights다. [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 문서로만 본 여섯째 방식: [[knowledge-wiki]]는 세션 기록이 아니라 천천히 바뀌는 문서 묶음을 빌드 실행 한 번(새 문서가 오면 다시)으로 출처 붙은 마크다운 위키에 증류하고, 분석가는 Managed Agents 메모리 스토어를 `read_only`로 붙여 `_index.md` 지도 → 노드 Current picture → 섹션 순으로 읽는다. 분석가가 위키에 쓰지 못하게 한 이유는 질문 때의 추측이 다음 분석가의 사실이 되지 않게 하려는 것이다. 위키 갱신을 세션 기록으로 하는 길은 별도 "Dreaming with a dynamic workflow" 쿡북(읽지 않음). Fieldbook 위키가 같은 형식이다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 일곱째 방식(2026-12-04, 해 봄): [[planning-with-files]]는 지난 일을 찾는 기억이 아니라 지금 작업 하나의 실행 상태를 프로젝트 마크다운 세 개로 들고 다니고 훅이 매 턴 다시 넣는다. 끊긴 디스크에서 "이어서 해 줘" A/B에서 남은 일은 계획 파일 없는 세션도 코드로 찾았고, 계획 파일이 넘긴 것은 앞 세션의 결정과 남은 확인이었다(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

다른 섹션: Approaches compared, Recording with hooks, Indexing session files, Notes and instruction files, Choosing, Security and privacy, Not checked, Related.

## Approaches compared

| 방식 | 도구 | 쌓이는 때 | 찾는 법 | 에이전트에 붙이는 길 | 해 본 정도 | 원문 |
| --- | --- | --- | --- | --- | --- | --- |
| 훅으로 자동 기록 | [[agentmemory]] | 에이전트가 일하는 동안(훅 12개) | BM25(+그래프, 선택 벡터), 리플레이, 뷰어 | MCP 48개, 플러그인, 스킬 17개 | 합성 세션으로 해 봄 | 2026-12-01-agentmemory |
| 세션 파일 색인 | [[agentsview]] | 에이전트가 남긴 세션 파일을 동기화할 때 | FTS5 웹 검색, CLI 부분 문자열, 최근 편집 | MCP 23개(`--profile memory`) | 가짜 세션으로 해 봄 | 2026-12-01-agentsview |
| 작업 메모를 문서로 색인 | [[qmd]] | 컬렉션 등록·`qmd update && qmd embed` 때 | BM25·벡터·하이브리드 | MCP 5개, 스킬 | 아이디어(회의록 검색만 해 봄) | 2026-12-01-qmd |
| 지침 파일에 교정 쓰기 | [[headroom]] `learn` | 명령을 돌릴 때 | 지침 파일로 매 세션 읽힘 | `CLAUDE.local.md`, `CLAUDE.md`, `AGENTS.md` | README만, 실행 안 함 | 2026-12-01-headroom |
| 결정을 레포의 스펙 문서로 | [[thinkrail]] | brainstorming·amending-specs 스킬을 따를 때 | BM25F `spec_search`, `spec_graph` | pi 확장 `pi-spec-graph`(도구 8개), 매 턴 규칙 | 문서·코드로만 | 2026-12-01-thinkrail |
| 문서 묶음을 한 번 증류한 읽기 전용 위키 | [[knowledge-wiki]] | 빌드 실행 한 번(새 문서가 오면 다시) | `_index.md` 지도 → 노드 Current picture → 섹션, read·glob·grep | Managed Agents 메모리 스토어를 `read_only`로 | 문서로만(원본), Fieldbook 위키가 같은 형식 | 2026-12-02-knowledge-wiki |
| 작업 상태 파일 + 훅 재주입 | [[planning-with-files]] | 에이전트가 단계마다 `task_plan.md`·`findings.md`·`progress.md`를 고칠 때 | 검색 없음(SessionStart·UserPromptSubmit 훅이 계획 머리말과 progress 끝부분을 매 턴 넣음) | 플러그인 훅 6개 또는 스킬 | 끊긴 디스크에서 이어 하기 A/B 1회 | 2026-12-04-planning-with-files |

- 세션 기록을 모으는 [[agentmemory]]·[[agentsview]]와 달리 [[knowledge-wiki]]는 대상이 문서 묶음이고 분석가가 위키에 쓰지 못한다. 한 번 지어 두고 질문마다 싸게 읽는 쪽이라, 원본은 손익분기를 약 240개 질문으로 적는다(프로젝트 자체 측정). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- [[planning-with-files]] README FAQ는 메모리 도구(벡터·그래프)는 지난 사실 회상, planning-with-files는 지금 작업의 실행 상태라 서로 보완이라고 한다. 지난 세션 기록은 `session-catchup.py --metadata|--replay`를 직접 줄 때만 읽는다(코드 확인). 받은 레포의 계획 파일도 매 턴 들어가는 점은 [[cautions-medium-2]] 160번. [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 설계 지식 쪽: [[context-engineering-skills]] `memory-systems` 스킬은 Mem0·Zep/Graphiti·Letta·Cognee·LangMem·파일 시스템을 문서로 비교하고 "Default to the simplest layer that meets retrieval needs"로 정리한다(벤치마크 숫자는 "Published high score" 같은 말로 바꿔 둠). 그 스킬 유무와 관계없이 설계 과제의 두 세션 모두 파일 기반 메모리(한 줄에 사실 하나, PR 승인)를 골랐다(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Recording with hooks

- [[agentmemory]]의 Claude Code 플러그인은 SessionStart부터 SessionEnd까지 훅 12개를 걸어 관찰(observation)을 서버에 보낸다. 합성 입력으로 훅 하나가 22~81ms였고, 서버가 꺼져 있어도 94ms 만에 exit 0으로 끝나며 이벤트를 `capture-spool/local-<port>.jsonl`에 쌓았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 기본은 기록만 한다. 지난 기억을 대화에 넣는 기능(SessionStart의 `additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜진다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) 규칙처럼 꼭 다시 찾을 것은 `memory_save`로 명시 저장하는 편이 찾기 쉽다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 재시작 뒤에도 세션 7, 관찰 21, 기억 2, 그래프 15 노드/17 엣지가 그대로 남았다. 리플레이(`/agentmemory/replay/load`)는 한 세션의 이벤트 5개(prompt, Read·Write·Bash 결과, response)를 순서대로 돌려줬다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드에서는 세션 내용이 밖으로 나가지 않았다(워커 로그 "no session content leaves this machine for an LLM"). LLM 제공자·원격 임베딩·`AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜야 나간다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `import-jsonl`은 `~/.claude/projects`의 지난 Claude Code 대화 기록을 가져와 리플레이한다(README). 실제 기록을 읽게 되므로 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- README가 비교 대상으로 든 Mem0, Supermemory, Zep/Graphiti, Letta, Cognee, claude-mem은 써 보지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## Indexing session files

- [[agentsview]]는 따로 기록을 받지 않고 `~/.claude/projects`, `~/.codex/sessions` 같은 세션 폴더를 읽어 `~/.agentsview/sessions.db`에 쌓는다. 세션 파일 7개 동기화 28ms. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- Read·Glob 도구 결과는 저장하지 않고(`result_content_blocked_categories` 기본 `["Read", "Glob"]`) Bash·Grep·Edit 결과는 저장한다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- CLI·MCP는 사용자 메시지 하나 이하인 one-shot 세션을 기본 제외해서, 한 번 시키고 끝난 Codex 세션은 `--include-one-shot` 없이는 나오지 않는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) `agentsview mcp --profile memory`를 Claude Code·Codex에 붙여 에이전트가 지난 세션의 결정을 근거 메시지와 함께 인용하게 한다. 붙이는 `agentsview agent setup`은 에이전트 설정을 바꿔 실행하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Notes and instruction files

- (아이디어) [[qmd]]: 에이전트가 남긴 작업 메모를 `qmd update && qmd embed`로 다시 색인하면 세션을 넘는 기억 저장소가 된다. 에이전트는 검색어를 lex/vec로 나눠 쓸 수 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- agentmemory 글은 이 아이디어를 agentmemory가 훅으로 자동화한다고 보고, 대신 상주 서버와 975MB 의존성이 든다고 적는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[headroom]] `headroom learn`은 지난 세션의 실패를 읽어 `CLAUDE.local.md`(기본), `CLAUDE.md`, `AGENTS.md` 등에 교정 사항을 쓴다(README, 실행 안 함). 지침 파일 쪽은 [[agents-md]]. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Choosing

- 글로 남긴 지식(명세, 회의록)은 [[qmd]], 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 [[agentmemory]]. 둘 다 MCP로 붙이는 조합은 아이디어다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 이미 쌓인 Claude Code·Codex 세션을 다시 보고 비용·헬스까지 보려면 [[agentsview]]. 상주 서버나 훅 설치 없이 바이너리 하나로 된다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization]]: Claude Code와 Codex를 같은 agentmemory 서버에 붙여 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 공유하고, agentsview로 화면 ID·컴포넌트 이름에서 그 파일을 고친 세션을 거슬러 찾는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Security and privacy

- 세션 기록에는 작업 폴더 절대 경로(사용자 이름 포함), 프롬프트, 도구 입력·출력이 들어간다. agentmemory의 비밀값 가리기는 패턴 방식이라 짧은 값(`sid=abc`)은 남는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentmemory]] REST와 MCP HTTP는 토큰 없이 401이지만, 뷰어 포트는 루프백 요청에 서버 비밀값을 붙여 넘겨 같은 맥의 프로세스가 토큰 없이 세션 전체를 읽었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentsview]] 대화 화면은 탐지된 비밀값(AWS 키)을 펼치면 그대로 보여 주고, 헬스 점수는 `Secret findings: 1`이어도 100점이었다. `secrets list`와 `session export`(기본)만 가린다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agentsview]] 활동 인사이트는 endpoint가 없으면 PATH의 `claude -p`에 하루 통계와 세션별 프로젝트 이름·첫 사용자 메시지를 보낸다. 세션 기억 도구가 모델 제공자에게 세션 요약을 보내는 경로다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 두 글 모두 가짜 HOME과 합성·가짜 세션으로만 돌려 실제 세션 기록을 읽히지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Not checked

- 확인 못 함: agentmemory 벡터·LLM 모드(개념 그래프, 바꿔 말한 질의), 실제 Claude Code 플러그인 연결. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 확인 못 함: agentsview `--profile memory`를 실제 에이전트에 붙였을 때 지난 결정을 잘 찾는지, 실제 규모(수천 세션)의 동기화 시간과 DB 크기. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 확인 못 함: headroom `learn`이 실제로 어떤 줄을 쓰는지. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[planning-with-files]] — 작업 상태 파일 + 훅 재주입(일곱째 방식).
- [[context-engineering-skills]] — 메모리 계층을 비교하는 지식 스킬.
- [[agentmemory]] — 훅 자동 기록 메모리 서버, BM25·그래프·리플레이·MCP 48개.
- [[agentsview]] — 세션 파일 뷰어, 검색·비용·헬스, `--profile memory` MCP.
- [[qmd]] — 문서 검색으로 작업 메모를 다시 찾는 방식.
- [[headroom]] — `learn`이 지난 세션 실패를 지침 파일에 쓴다.
- [[agents-md]] — 손으로 쓰는 지침 파일(AGENTS.md, CLAUDE.md).
- [[claude-code]], [[codex]] — 세션 파일 위치와 형식.
- [[korean-search]], [[hybrid-search]] — 세션 기록 검색의 한국어·하이브리드 문제.
- [[mcp]] — 세 도구가 MCP로 기억을 내놓는다.
- [[legacy-modernization]] — 이관 규칙·결정을 세션 사이에 잇는 용도.
- [[cautions]] — 뷰어 포트 무토큰 읽기, 비밀값 노출, 인사이트의 `claude -p`.
- [[knowledge-wiki]] — 문서 묶음을 한 번 증류한 읽기 전용 위키(이 위키 형식의 원본).
- [[thinkrail]], [[spec-driven-development]] — 결정을 숨은 기억 대신 커밋하는 스펙 문서로 남기는 방식(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
