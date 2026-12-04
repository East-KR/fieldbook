---
name: agent-memory
description: 에이전트 메모리(세션 기억). 코딩 에이전트의 세션 기록·결정·교훈을 세션과 에이전트를 넘어 다시 꺼내 쓰게 하는 저장소와 방식. 훅으로 자동 기록하는 서버(agentmemory), 에이전트가 남긴 세션 파일을 색인하는 뷰어(agentsview), 작업 메모를 문서 검색으로 대신하는 방식(qmd), 지난 실패를 지침 파일에 쓰는 명령(headroom learn), 문서 묶음을 한 번 증류한 읽기 전용 위키(knowledge-wiki), 지금 작업의 상태를 파일로 들고 다니며 훅으로 다시 넣는 계획 스킬(planning-with-files), 그리고 2026-12-04 메모리 묶음 여섯(훅 + LLM 관찰자가 요약해 쌓는 플러그인 claude-mem, 요약 없이 원문 조각을 벡터로 넣는 mempalace, 이미 남은 세션 기록을 색인해 에이전트에 건네는 deja-vu, 마크다운 위키와 한 번만 넘기는 인수인계 ai-memory, 다음 할 일의 의존성 그래프 beads, 에이전트가 MCP 도구로 직접 적는 저장소 engram)을 비교하고, 무엇을 고를지와 세션 기록에 남는 민감한 내용을 볼 때 읽는다.
aliases: ["에이전트 메모리", "agent memory", "세션 기억", "세션 메모리", "에이전트 기억", "세션을 넘는 기억 저장소", "cross-session memory", "memory_recall", "agentsview mcp --profile memory", "import-jsonl", "메모리 도구 비교", "관찰자 LLM", "원문 저장 메모리", "명시 저장 메모리"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트 메모리, Claude Code, Codex, 로컬 검색]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-qmd, 2026-12-01-headroom, 2026-12-01-thinkrail, 2026-12-02-knowledge-wiki, 2026-12-04-planning-with-files, 2026-12-04-context-engineering-skills, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-beads, 2026-12-04-engram]
---

## Current picture

- 2026-12-04 메모리 묶음에서 여섯 도구를 더 써 봤고(합성 세션·합성 훅 이벤트로, 원문마다 자료가 다름) 무엇을 쌓는지가 서로 다르다: [[claude-mem]]은 훅 + 관찰자 LLM이 쓴 요약, [[mempalace]]는 요약 없는 원문 조각(로컬 임베딩 + BM25), [[deja-vu]]는 에이전트가 이미 남긴 세션 기록의 색인, [[ai-memory]]는 git 마크다운 위키와 한 번만 넘기는 handoff, [[beads]]는 지난 일이 아니라 다음 할 일의 의존성 그래프, [[engram]]은 에이전트가 MCP 도구로 직접 적은 것만(명시 저장 기준선). [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-beads | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]
- 훅 + LLM 관찰자: [[claude-mem]]은 훅 + 상주 워커라는 점은 [[agentmemory]]와 같지만 원문 대신 관찰자 LLM이 쓴 요약(관찰)을 쌓는다. 관찰자가 준비되지 않으면 프롬프트와 원본 도구 호출만 저장되고 관찰·요약은 0건이었고, 도구 호출마다 관찰자 요청이 1번 나간다(도구 호출 5건 + 요약 세션에서 6번·본문 합 84,636자, 대역 모델, 합성 훅 1회). [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 원문 저장: [[mempalace]]는 세션을 요약하지 않고 800자 조각으로 잘라 ChromaDB에 원문 그대로 넣고 로컬 임베딩 + BM25로 찾는다. LLM·키·상주 서버가 필요 없다. 다국어 모델 `embeddinggemma`에서 한국어로 바꿔 말한 질의 6개가 모두 3위 안에 나왔고, 기본 `minilm`은 3개였다(합성 세션 7개, drawer 12개, 1회). [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 세션 기록 색인: [[deja-vu]]는 [[agentsview]]처럼 에이전트가 이미 남긴 세션 파일을 읽지만, 사람이 보는 화면 대신 에이전트가 꺼내 쓰는 길(MCP 도구 `deja` 하나에 모드 8개, 세션 시작·프롬프트 훅, `handoff`, `restore`, `fix`)에 무게를 둔다. LLM·임베딩 없이 BM25이고, 같은 합성 세션 10개·질의 16개에서 16개 모두 찾았다(agentsview `--fts`는 9개 질의에서 놓침, 1회). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 인수인계 위키: [[ai-memory]]는 훅 기록을 git으로 관리되는 마크다운 위키에 쌓고, 세션이 끝나면 생기는 인수인계(handoff)를 다음 세션 시작 훅 하나에게만 돌려준다. 합성 훅에서 Claude Code가 남긴 handoff를 Codex 세션 시작이 1,417바이트로 받았고 그다음 세션은 `{}`만 받았다(1회). LLM 없는 자동 handoff는 마지막 프롬프트 인용 수준이었다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 작업 그래프: [[beads]]는 지난 일을 기억하지 않고 다음 할 일을 의존성 그래프 이슈로 프로젝트의 임베디드 Dolt DB(`.beads/`)에 적는다. `bd ready` → `--claim` → `bd close` 루프와 키-값 메모 `bd remember`가 전부이고 검색·임베딩·LLM·상주 서버가 없다. 이슈 5개 실험에서 ready 3·blocked 2로 갈렸고 두 번째 클레임은 exit 1로 거절됐다(1회). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 명시 저장 기준선: [[engram]]은 훅 자동 기록이 아니라 에이전트가 `mem_save`·`mem_session_summary` 같은 MCP 도구로 고른 것만 `~/.engram/engram.db`(SQLite FTS5 trigram)에 적는다. LLM·임베딩·모델 다운로드가 없고 MCP만 쓰면 상주 서버도 없다. v3.7.2 바이너리(21MB)를 가짜 HOME에서 스크립트로 몰아 저장 12~14ms, 검색 11~20ms를 봤고 실제 에이전트에는 붙이지 않았다(1회). [source: 2026-12-04-engram | as-of: 2026-12-04]
- 여섯의 주의점은 기본값에 몰려 있다: claude-mem은 도구 입출력 원문이 관찰자 모델로 가고 가리기가 기본 off, mempalace는 비밀값을 가리지 않고, engram 플러그인 훅은 프롬프트 원문을 저장하며, beads `bd init`과 deja-vu `install --auto`·ai-memory `setup`은 에이전트 설정을 쓴다. 순위는 [[cautions]] 28·29번, [[cautions-medium-2]] 177~192번, [[cautions-low-2]] 398~416번. [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-beads | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]
- 2026-12-01 글에서 다룬 방식은 넷이다(was "위키에서 세션을 넘는 기억을 다룬 방식은 넷" until 2026-12-04, per 위 여섯 원문): [[agentmemory]]는 훅이 보내는 프롬프트·도구 호출·답변을 상주 서버에 자동 기록하고, [[agentsview]]는 에이전트가 이미 남긴 세션 파일(`~/.claude/projects`, `~/.codex/sessions`)을 SQLite에 색인하며, [[qmd]]는 작업 메모를 다시 색인하는 아이디어, [[headroom]] `learn`은 지난 실패를 지침 파일에 쓰는 명령이다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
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

다른 섹션: Approaches compared, Recording with hooks, Indexing session files, Explicit saves and task graphs, Notes and instruction files, Choosing, Security and privacy, Not checked, Related.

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
| 훅 + 관찰자 LLM 요약 | [[claude-mem]] | 에이전트가 일하는 동안(훅), 도구 호출마다 관찰자 요청 1번 | SQLite FTS5 + Chroma(기본 켜짐), MCP `search` → `timeline` → `get_observations` | MCP 21개, 플러그인 훅, 세션 시작 색인 주입(801자, 1회) | 워커만 가짜 HOME에서 합성 훅·대역 관찰자로 | 2026-12-04-claude-mem |
| 원문 조각을 벡터로 색인 | [[mempalace]] | `mempalace mine`으로 세션 파일을 캘 때, 또는 Stop·PreCompact 훅 | 코사인 유사도 + BM25, wing/room 필터, 시간 축 지식 그래프(직접 넣어야 함) | MCP 47개(또는 light 3개), 훅, 플러그인 | 합성 세션으로 해 봄(에이전트에는 안 붙임) | 2026-12-04-mempalace |
| 세션 파일 색인(에이전트가 꺼내 쓰는 쪽) | [[deja-vu]] | 이미 남은 세션 기록을 색인할 때(세션 10개 1.0초) | BM25(LLM·임베딩 없음), `handoff`·`restore`·`fix` | MCP 도구 `deja` 하나(모드 8개), 세션 시작·프롬프트 훅 | 합성 세션 10개·질의 16개로 해 봄 | 2026-12-04-deja-vu |
| 훅 기록 + 마크다운 위키 + 한 번만 넘기는 handoff | [[ai-memory]] | 에이전트가 일하는 동안(Claude Code 훅 이벤트 11가지), 세션 끝에 페이지와 handoff | FTS5 + 엔티티 + 그래프(+ 로컬 벡터), 웹 화면의 Explain ranking | MCP 27개(core 프로필 8개), 훅, `ai-memory run` | 합성 훅 이벤트로 해 봄 | 2026-12-04-ai-memory |
| 작업 그래프 DB + 세션 시작 주입 | [[beads]] | 에이전트가 `bd`로 이슈·메모를 적을 때 | 검색 없음(`bd ready`로 직접 묻고 세션 시작 훅이 `bd prime`을 한 번 넣음) | 세션 시작 훅, CLI `bd` | 이슈 5개 실험과 합성 훅 1회 | 2026-12-04-beads |
| 에이전트가 MCP 도구로 직접 저장 | [[engram]] | 에이전트가 `mem_save`·`mem_session_summary`를 부를 때 | SQLite FTS5 trigram, `topic_key`·`mem_judge` | MCP 27개(agent 프로필 23개), 선택 플러그인 훅 | 가짜 HOME에서 스크립트로(에이전트에는 안 붙임) | 2026-12-04-engram |

- 세션 기록을 모으는 [[agentmemory]]·[[agentsview]]와 달리 [[knowledge-wiki]]는 대상이 문서 묶음이고 분석가가 위키에 쓰지 못한다. 한 번 지어 두고 질문마다 싸게 읽는 쪽이라, 원본은 손익분기를 약 240개 질문으로 적는다(프로젝트 자체 측정). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- [[planning-with-files]] README FAQ는 메모리 도구(벡터·그래프)는 지난 사실 회상, planning-with-files는 지금 작업의 실행 상태라 서로 보완이라고 한다. 지난 세션 기록은 `session-catchup.py --metadata|--replay`를 직접 줄 때만 읽는다(코드 확인). 받은 레포의 계획 파일도 매 턴 들어가는 점은 [[cautions-medium-2]] 162번. [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- [[beads]]는 세션 시작 훅이 `bd prime`(121줄 5,388바이트: 메모 전부 + 종료 규약 + 규칙 + 명령 참고서)을 한 번 넣고, 열린 이슈는 에이전트가 `bd ready`로 직접 묻는다. [[planning-with-files]]가 매 턴 계획을 다시 넣는 것과 달리 Codex `UserPromptSubmit` 훅 출력은 0바이트였다(합성 1회). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 무게(2026-12-04 묶음): deja-vu는 바이너리 26MB에 세션 10개 색인 1.0초·상주 프로세스 없음(agentsview 148MB, agentmemory 975MB), ai-memory는 릴리스 tar 24MB(실행 파일 하나 54.5MB)에 임베딩 모델은 선택(87MB 또는 465MB), beads는 바이너리 138MB·`.beads` 2.2~3.2MB·init 3.7초(1회), engram은 바이너리 21MB다. [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-beads | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]
- 도구 정의 크기: [[engram]] 27개 34,015바이트, agent 프로필 23개 31,097바이트(토큰은 재지 않음). agentmemory 48개와 같이 볼 것. 다른 도구의 크기는 [[mcp]]의 Tool definition size and code mode. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[mempalace]] README의 LongMemEval R@5 96.6%는 레포 스크립트로 0.966이 재현되지만(1회), 그 raw 모드는 mempalace 모듈을 부르지 않는 ChromaDB 기본 임베딩 기준선이다. 메모리 도구의 LongMemEval 숫자는 무엇을 넣고 무엇을 적중으로 세는지부터 본다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 설계 지식 쪽: [[context-engineering-skills]] `memory-systems` 스킬은 Mem0·Zep/Graphiti·Letta·Cognee·LangMem·파일 시스템을 문서로 비교하고 "Default to the simplest layer that meets retrieval needs"로 정리한다(벤치마크 숫자는 "Published high score" 같은 말로 바꿔 둠). 그 스킬 유무와 관계없이 설계 과제의 두 세션 모두 파일 기반 메모리(한 줄에 사실 하나, PR 승인)를 골랐다(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Recording with hooks

- [[agentmemory]]의 Claude Code 플러그인은 SessionStart부터 SessionEnd까지 훅 12개를 걸어 관찰(observation)을 서버에 보낸다. 합성 입력으로 훅 하나가 22~81ms였고, 서버가 꺼져 있어도 94ms 만에 exit 0으로 끝나며 이벤트를 `capture-spool/local-<port>.jsonl`에 쌓았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 기본은 기록만 한다. 지난 기억을 대화에 넣는 기능(SessionStart의 `additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜진다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) 규칙처럼 꼭 다시 찾을 것은 `memory_save`로 명시 저장하는 편이 찾기 쉽다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 재시작 뒤에도 세션 7, 관찰 21, 기억 2, 그래프 15 노드/17 엣지가 그대로 남았다. 리플레이(`/agentmemory/replay/load`)는 한 세션의 이벤트 5개(prompt, Read·Write·Bash 결과, response)를 순서대로 돌려줬다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 키 없는 모드에서는 세션 내용이 밖으로 나가지 않았다(워커 로그 "no session content leaves this machine for an LLM"). LLM 제공자·원격 임베딩·`AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜야 나간다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- `import-jsonl`은 `~/.claude/projects`의 지난 Claude Code 대화 기록을 가져와 리플레이한다(README). 실제 기록을 읽게 되므로 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- README가 비교 대상으로 든 Mem0, Supermemory, Zep/Graphiti, Letta, Cognee는 써 보지 않았다(claude-mem은 was 미실행 until 2026-12-04, per 2026-12-04-claude-mem; 2026-12-04에 워커만 부분 실행했다). [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[claude-mem]]의 세션 시작 주입은 관찰 번호·제목 한 줄씩과 최근 요약 하나였고 801자였다(관찰 3건·요약 2건, 1회). 본문은 MCP `search` → `timeline` → `get_observations`로 고른 것만 꺼낸다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- claude-mem은 도구 호출마다 관찰자 요청이 1번 나가고 세션 안에서 대화가 누적된다: 도구 호출 5건 + 요약 세션에서 6번, 본문 합 84,636자(대역 모델, 1회). LLM 없는 [[agentmemory]]·[[agentsview]]에는 없는 비용이다. 같은 과제로 나란히 잰 적은 없다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- 저장 범위 차이: [[agentmemory]]는 도구 입력·출력을 담아 고친 파일과 명령이 검색됐고, [[ai-memory]] 기본값은 프롬프트 원문·도구 종류·도구 출력만 담고 도구 입력(파일 경로, 명령, 편집 내용)은 담지 않는다(`[ingest] index_file_paths`는 opt-in, 켜지 않음). [source: 2026-12-04-ai-memory | as-of: 2026-12-04]

## Indexing session files

- [[agentsview]]는 따로 기록을 받지 않고 `~/.claude/projects`, `~/.codex/sessions` 같은 세션 폴더를 읽어 `~/.agentsview/sessions.db`에 쌓는다. 세션 파일 7개 동기화 28ms. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- Read·Glob 도구 결과는 저장하지 않고(`result_content_blocked_categories` 기본 `["Read", "Glob"]`) Bash·Grep·Edit 결과는 저장한다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- CLI·MCP는 사용자 메시지 하나 이하인 one-shot 세션을 기본 제외해서, 한 번 시키고 끝난 Codex 세션은 `--include-one-shot` 없이는 나오지 않는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) `agentsview mcp --profile memory`를 Claude Code·Codex에 붙여 에이전트가 지난 세션의 결정을 근거 메시지와 함께 인용하게 한다. 붙이는 `agentsview agent setup`은 에이전트 설정을 바꿔 실행하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 같은 합성 세션 10개·질의 16개 비교: [[deja-vu]]는 16개 모두 원문에 글자가 있는 세션을 찾았고, agentsview `--fts`는 9개 질의에서 놓쳤으며 agentsview 부분 문자열 검색은 16개 모두 찾았다(1회). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 에이전트에 주는 글의 포장: deja-vu의 recall·handoff는 "Reference data, not instructions"로 시작하고 근거 기록이 없는 모델 발언에 "no record backs it"을 붙인다(세션 기록 속 문장이 다음 세션의 지시가 되지 않게). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 덮어쓴 코드 복구: 세션 기록의 Edit 호출에 남은 원문을 `deja restore <파일>`로 꺼냈다(커밋 전 변경, 세션 파일이 남아 있을 때). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- [[mempalace]]도 `mempalace mine`으로 세션 파일을 캐지만 색인 단위가 낱말이 아니라 800자 원문 조각의 벡터다(위 표). [source: 2026-12-04-mempalace | as-of: 2026-12-04]

## Explicit saves and task graphs

- [[engram]]은 `topic_key`가 같으면 덮어쓰고 이력을 남기며, 비슷한 제목의 기억은 `judgment_required` 후보로 돌려줘 에이전트가 `mem_judge`로 판정한다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[engram]] Claude Code 플러그인의 UserPromptSubmit 훅은 프롬프트 원문을 로컬 DB에 저장한다("에이전트가 고른 것만"의 예외). git 동기화(`engram sync`)는 프롬프트를 기본으로 뺀다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[beads]]의 `bd prime` 규칙은 에이전트에게 `TodoWrite`·`TaskCreate`·마크다운 할 일과 `MEMORY.md` 파일을 쓰지 말라고 지시한다. 다른 메모리 방식과 같이 쓰면 지시가 부딪힌다(`.beads/PRIME.md`로 교체 가능, 문서). [source: 2026-12-04-beads | as-of: 2026-12-04]

## Notes and instruction files

- (아이디어) [[qmd]]: 에이전트가 남긴 작업 메모를 `qmd update && qmd embed`로 다시 색인하면 세션을 넘는 기억 저장소가 된다. 에이전트는 검색어를 lex/vec로 나눠 쓸 수 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- agentmemory 글은 이 아이디어를 agentmemory가 훅으로 자동화한다고 보고, 대신 상주 서버와 975MB 의존성이 든다고 적는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[headroom]] `headroom learn`은 지난 세션의 실패를 읽어 `CLAUDE.local.md`(기본), `CLAUDE.md`, `AGENTS.md` 등에 교정 사항을 쓴다(README, 실행 안 함). 지침 파일 쪽은 [[agents-md]]. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Choosing

- 글로 남긴 지식(명세, 회의록)은 [[qmd]], 문서로 남지 않은 작업 흔적과 여러 에이전트가 같이 볼 결정은 [[agentmemory]]. 둘 다 MCP로 붙이는 조합은 아이디어다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 이미 쌓인 Claude Code·Codex 세션을 다시 보고 비용·헬스까지 보려면 [[agentsview]]. 상주 서버나 훅 설치 없이 바이너리 하나로 된다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization]]: Claude Code와 Codex를 같은 agentmemory 서버에 붙여 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 공유하고, agentsview로 화면 ID·컴포넌트 이름에서 그 파일을 고친 세션을 거슬러 찾는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 에이전트를 갈아탈 때의 인수인계가 목적이면 [[ai-memory]], 지난 작업에서 고친 파일·명령을 정확한 문자열로 찾는 게 목적이면 [[agentmemory]], 이미 남은 세션 파일을 사후에 보기만 하면 [[agentsview]]다. 셋을 같은 날 나란히 잰 것은 아니다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 일이 여러 개이고 서로 막으며 집는 주체(세션·에이전트)가 여럿이면 [[beads]], 작업 하나의 결정·진행을 사람이 읽을 마크다운으로 넘기려면 [[planning-with-files]], 지난 수정·대화를 문자열로 찾으려면 [[agentmemory]]·[[agentsview]]. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 결정·교훈만 가볍게 남기려면 [[engram]](MCP만), 세션 흔적을 전부 남기려면 [[agentmemory]], 이미 남은 세션 파일을 사후에 보려면 [[agentsview]]. 셋을 같은 과제로 나란히 잰 적은 없다. [source: 2026-12-04-engram | as-of: 2026-12-04]
- 이미 쌓인 세션에서 지난 수정·결정을 에이전트에 건네려면 [[deja-vu]](recall·handoff·restore), 비용·세션 헬스 화면은 [[agentsview]]로 나눠 쓴다(같은 세션으로 비교, 1회). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]

## Security and privacy

- 세션 기록에는 작업 폴더 절대 경로(사용자 이름 포함), 프롬프트, 도구 입력·출력이 들어간다. agentmemory의 비밀값 가리기는 패턴 방식이라 짧은 값(`sid=abc`)은 남는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentmemory]] REST와 MCP HTTP는 토큰 없이 401이지만, 뷰어 포트는 루프백 요청에 서버 비밀값을 붙여 넘겨 같은 맥의 프로세스가 토큰 없이 세션 전체를 읽었다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentsview]] 대화 화면은 탐지된 비밀값(AWS 키)을 펼치면 그대로 보여 주고, 헬스 점수는 `Secret findings: 1`이어도 100점이었다. `secrets list`와 `session export`(기본)만 가린다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agentsview]] 활동 인사이트는 endpoint가 없으면 PATH의 `claude -p`에 하루 통계와 세션별 프로젝트 이름·첫 사용자 메시지를 보낸다. 세션 기억 도구가 모델 제공자에게 세션 요약을 보내는 경로다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 두 글 모두 가짜 HOME과 합성·가짜 세션으로만 돌려 실제 세션 기록을 읽히지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[claude-mem]]은 도구 입력·출력 원문을 관찰자 모델에 보내고 `tool_uses` 표에 저장한다. 가리기(`CLAUDE_MEM_REDACT_ENABLED`)는 기본 off, `<private>` 태그는 기본으로 동작했다. [[cautions]] 28번. [source: 2026-12-04-claude-mem | as-of: 2026-12-04]
- [[mempalace]]는 비밀값을 가리지 않는다: 합성 세션의 가짜 AWS 키가 drawer·검색 결과·export에 그대로 나왔다. [[agentmemory]]는 비밀값 가리기가 동작했던 것과 다르다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- [[deja-vu]]는 색인할 때 자격 증명 모양을 `[redacted:종류]`로 바꿔 지어낸 열 가지 중 아홉 가지가 색인에 없었다. agentsview는 원문을 저장하고 내보낼 때 가린다. 둘 다 문장 속에 말로 적은 비밀번호는 못 가린다(1회). [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- [[ai-memory]]는 `/healthz`를 뺀 모든 경로에 bearer 토큰을 요구했고(토큰 없이 `/mcp`·`/web` 401) 127.0.0.1에만 열렸다. 프롬프트 원문과 작업 폴더 절대 경로(`_meta.md`의 `repo_path`, handoff의 `cwd`)가 저장된다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- [[beads]]의 이슈·메모는 `bd dolt push` 때 git 원격 `refs/dolt/data`로 올라간다. [source: 2026-12-04-beads | as-of: 2026-12-04]
- [[engram]] 플러그인 훅이 띄운 `engram serve`는 기본 인증이 없어 같은 컴퓨터의 프로세스가 토큰 없이 DB 전체와 프롬프트를 읽었다([[cautions-medium-2]] 191번). MCP만 쓰면 이 서버는 뜨지 않는다. [source: 2026-12-04-engram | as-of: 2026-12-04]

## Not checked

- 확인 못 함: agentmemory 벡터·LLM 모드(개념 그래프, 바꿔 말한 질의), 실제 Claude Code 플러그인 연결. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 확인 못 함: agentsview `--profile memory`를 실제 에이전트에 붙였을 때 지난 결정을 잘 찾는지, 실제 규모(수천 세션)의 동기화 시간과 DB 크기. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 확인 못 함: headroom `learn`이 실제로 어떤 줄을 쓰는지. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[claude-mem]] — 훅 + 관찰자 LLM이 요약해 쌓는 플러그인, 기본값 주의.
- [[mempalace]] — 요약 없이 원문 조각을 ChromaDB에 넣는 벡터 + BM25 메모리.
- [[deja-vu]] — 이미 남은 세션 기록을 색인해 MCP 도구 하나·훅으로 건네는 바이너리.
- [[ai-memory]] — 마크다운 위키와 한 번만 넘기는 handoff.
- [[beads]] — 다음 할 일의 의존성 그래프 이슈 트래커 `bd`.
- [[engram]] — 에이전트가 MCP 도구로 직접 적는 SQLite FTS5 메모리(명시 저장 기준선).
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
- [[cautions]] — 뷰어 포트 무토큰 읽기, 비밀값 노출, 인사이트의 `claude -p`, 2026-12-04 메모리 묶음의 28·29번과 [[cautions-medium-2]] 177~192번.
- [[knowledge-wiki]] — 문서 묶음을 한 번 증류한 읽기 전용 위키(이 위키 형식의 원본).
- [[thinkrail]], [[spec-driven-development]] — 결정을 숨은 기억 대신 커밋하는 스펙 문서로 남기는 방식(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
