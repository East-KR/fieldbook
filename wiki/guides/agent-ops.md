---
name: agent-ops
description: 코딩 에이전트 여러 개를 나눠 돌리고(작업 공간, 터미널, 서브에이전트, CI) 오케스트레이션·세션 관리 도구를 고를 때 읽는다. git worktree·터미널 멀티플렉서·호스트 서브에이전트·CI 실행을 먼저 두고, Fieldbook에서 띄워 보거나 문서로 읽은 운영 도구(herdr, paperclip, orca, openagents, git-ai, agentsview)의 결과와 승인·비용 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-bifrost, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-fast-anything, 2026-12-01-git-ai, 2026-12-01-headroom, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-paperclip, 2026-12-01-pipelock, 2026-12-01-qmd, 2026-12-02-orca-herdr, 2026-12-04-gstack, 2026-12-04-superpowers, 2026-12-04-planning-with-files, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-beads, 2026-12-04-engram, 2026-12-04-mem0, 2026-12-04-hindsight, 2026-12-04-cognee, 2026-12-04-graphiti, 2026-12-04-openviking, 2026-12-04-letta]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 첫 선택은 git worktree로 작업마다 폴더·브랜치를 나누고, 터미널 멀티플렉서와 호스트 서브에이전트를 쓰고, 반복 작업은 CI의 헤드리스 실행에 두는 것이다. Fieldbook은 이 방식들을 재지 않았고 Claude Code 서브에이전트·에이전트 팀도 공식 문서로만 읽었다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 이 guide의 운영 도구는 여러 에이전트를 돌리는 일 자체가 목표일 때만 후보다. [[orca]]·[[openagents]]는 문서로만 본 도구이고, 2026-12-04 Fieldbook 평가에서 React 관리 화면·Expo 앱 같은 무관한 답에 끌려왔다. 다른 목표의 답에는 넣지 않는다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 직접 띄워 본 것은 [[paperclip]](로컬 모드, 가짜 조직, 에이전트 실행 안 함)과 [[herdr]](가짜 에이전트)뿐이다. Orca, OpenAgents, [[git-ai]]는 문서·코드 기준이다. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 가장 큰 주의점: 운영 도구가 에이전트를 승인 없이, 또는 예상보다 일찍 띄운다. Orca는 기본으로 전권 플래그를 붙이고(문서), OpenAgents 커넥터는 스레드 메시지를 권한 확인 없는 실행 지시로 만들며(코드), Paperclip은 스케줄러를 꺼도 `todo` 배정 즉시 담당자를 깨웠다(관찰). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 비용 상한은 오케스트레이터에 맡기지 않는다: Paperclip 예산은 청구 비용만 세서 구독 에이전트는 $0으로 기록되고, OpenAgents에서는 상한 기능을 찾지 못했으며, Claude Code 서브에이전트는 메인 대화와 같은 사용량 한도를 나눠 쓴다(문서). [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 세션 회고는 [[agentsview]]가 Claude·Codex 세션 파일을 그대로 읽어 비용·헬스·복구 흐름을 보여 줬다(가짜 세션 7개, 1회). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가장 큰 빈칸: 실제 Claude Code·Codex를 여러 개 동시에 돌려 처리량·충돌·비용을 잰 기록이 없다. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- git worktree로 나눠 돌리기 — 에이전트마다 worktree·브랜치를 주고 같은 파일을 동시에 고치지 않게 작업을 나눈 뒤 사람이 리뷰하고 머지한다. 호스트에 worktree 옵션이 있으면 그것을 쓴다(공식 문서 확인). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 터미널 멀티플렉서 — tmux·zellij로 세션을 떼었다 붙이고 SSH 서버에서 오래 도는 세션을 유지한다. (Fieldbook 미검증) Fieldbook에서 써 본 비슷한 런타임은 아래 [[herdr]]. [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 호스트 서브에이전트 — 혼자 터미널에서 몇 개를 돌리면 [[claude-code]] 서브에이전트처럼 호스트 기능으로 나누고 결과만 받는다. Codex 등 다른 호스트의 비슷한 기능은 공식 문서로 확인한다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- CI에서 에이전트 돌리기 — GitHub Actions 같은 CI에서 호스트의 공식 액션이나 헤드리스 실행(`claude -p`, `codex exec`)으로 이슈·PR 작업을 맡기고, 토큰·권한은 최소로, 결과는 PR로 받는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 원격·클라우드 에이전트 — 호스트 업체의 원격 실행(웹·클라우드 세션)으로 내 PC 권한을 쓰지 않고 병렬로 돌린다. 코드가 어디서 돌고 무엇이 보관되는지 공식 문서로 확인한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 세션 이어가기와 기록 — 호스트의 세션 재개 기능과 세션 파일로 이어서 일하고 회고한다. 사후 분석은 [[agentsview]], Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 비용 상한은 계정·키 단위 — API 키 워크스페이스의 지출 한도나 조직 사용량 한도로 건다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 스크립트나 다른 에이전트가 pane의 에이전트를 기다리거나, SSH 서버 세션을 어느 터미널에서든 다시 붙이고 싶을 때 → [[herdr]]: `agent wait --until blocked`가 1.08초에 돌아왔고 Ctrl+B q로 뗀 8초 동안 바쁜 pane이 계속 돌았다. idle을 승인 신호로 쓰지 않는다. 비용 바이너리 22.5MB·서버 RSS 25,440KB, install_risk medium, 근거 one-run(가짜 에이전트, 1회). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 에이전트 2~5개를 작업마다 worktree·터미널·브라우저 탭으로 나누고 diff 리뷰·커밋·PR까지 한 데스크톱 앱에서 끝내고 싶을 때 → [[orca]](문서 기준): 원문은 FE 개발자에게 Orca 하나로 시작하라고 본다. 하지만 기본 실행 플래그가 Claude `--dangerously-skip-permissions`, Codex `--dangerously-bypass-approvals-and-sandbox`라서 사내 레포 전에 Settings → Agents의 launch arguments에서 뺀다. 비용 미측정, install_risk high, 근거 docs-only. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 여러 에이전트를 조직도·목표·작업 트리로 묶어 배정과 기록을 한 화면에서 보고 싶을 때 → [[paperclip]]: 로컬 모드가 11초에 떴고 REST API로 가짜 조직·작업 트리를 만들었다. 에이전트는 한 번도 돌리지 않아 작업 품질·비용은 모른다. 만든 즉시 `POST /api/agents/:id/pause`, 작업은 `backlog`로. 비용 `node_modules` 2.5GB·npm 캐시 1.8GB, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 여러 사람이 한 스레드에서 같은 로컬 에이전트를 부르고 웹·모바일로 결과를 볼 때만 → [[openagents]](문서·코드 기준): 승인은 협조적이라(에이전트가 승인 도구를 불러야 카드가 뜨고 정책이 없으면 자동 허용) 도구 호출을 막지 않는다. 셀프호스팅으로 시험하고 plan 모드로 붙이고 승인 정책을 저장한 뒤에 쓴다. 비용 미측정, install_risk high, 근거 docs-only. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 많은 에이전트가 같은 브랜치에 짧은 변경을 동시에 넣어야 할 때만 → [[git-ai]](문서 기준): 프로젝트가 잰 값으로 에이전트 50 × 변경 5, 충돌 20%에서 classic 착륙 100~106 대 gitai 200이었다. 에이전트 몇 개면 git worktree가 맞다는 것이 원문 판단이고, 릴리스에 바이너리가 없어 직접 빌드해야 한다. install_risk medium, 근거 docs-only. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 지난 세션에서 어디서 헤맸는지, 비용이 얼마였는지 돌아볼 때 → [[agentsview]]: 감점식 세션 헬스와 `Bash(오류) → Edit` 복구 흐름, 최근 편집을 보여 줬고 세션 파일 7개 동기화가 28ms였다. 한국어 낱말 검색은 CLI 부분 문자열 검색을 쓴다. 비용 148MB, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 서브에이전트·에이전트 팀을 쓸 때 → [[claude-code]]: general-purpose 서브에이전트는 부모 대화 없이 프로젝트 지침 파일을 받았고 쓰기 도구도 막히지 않았다. 에이전트 팀은 실험 기능(`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`)이고 팀원은 리드의 권한 모드(`bypassPermissions` 포함)를 물려받는다(문서). 근거 one-run + 문서. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 어떤 도구가 Codex를 어떤 플래그로 띄우는지 확인할 때 → [[codex]](문서 기준): OpenAgents·Orca·impeccable live는 `--dangerously-bypass-approvals-and-sandbox`, fast-anything은 `codex exec --full-auto`로 띄운다. 근거 docs-only. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 세션·에이전트를 바꿔 같은 작업을 이어 받을 때 → [[planning-with-files]]: 계획·발견·진행 파일 셋을 프로젝트에 두고 훅이 매 턴 다시 넣는다. 같은 모델 세션의 "이어서 해 줘" A/B에서 앞 세션의 결정을 넘겼다(194.8초 대 계획 없음 113.5초, 1회). Codex·Cursor·OpenCode 등으로 넘기기는 문서로만 봤다. 받은 레포의 계획 파일도 매 턴 들어간다([[cautions-medium-2]] 168번). install_risk medium, 근거 one-run. [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 여러 세션·에이전트가 큰 작업을 나눠 하고 "지금 손댈 수 있는 일"을 넘겨야 하면 → [[beads]] → 의존성대로 ready 3·blocked 2가 갈리고 두 번째 클레임이 exit 1로 거절됐다(1회, actor 이름만 바꾼 순차 실행). 서버·키 없이 바이너리 138MB, init 3.7초. 실제 동시 쓰기는 보지 않았고 문서는 `bd init --server`를 권한다. install_risk medium, 근거 one-run. [source: 2026-12-04-beads | as-of: 2026-12-04]
- 에이전트를 둘 이상 오가며 인수인계가 필요할 때 → [[ai-memory]] → handoff가 한 번만 넘어갔다(합성 훅, 1회). LLM 없는 자동 handoff는 얇아 `memory_handoff_begin`으로 직접 남겨야 하고, MCP 도구 27개 정의가 89,240바이트라 core 프로필(8개)을 본다. install_risk medium, 근거 one-run. [source: 2026-12-04-ai-memory | as-of: 2026-12-04]
- 이미 쌓인 Claude Code·Codex 세션에서 지난 수정·결정을 한국어로 찾아 에이전트에 건네려면 → [[deja-vu]]: 모델·서버 없이 세션 10개 색인 1.0초, 질의 16개 전부 적중, MCP 도구 하나. `install --auto` 대신 바이너리만 또는 대상 지정(1회, 합성 세션). 비용·세션 헬스 화면은 [[agentsview]]로 나눠 쓴다. install_risk medium, 근거 one-run. [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- 오래 가는 개인 에이전트가 자기 프롬프트(메모리 블록)를 고쳐 가는 구조를 보려면 → [[letta]] → 커밋된 수정만 다음 대화에 반영됨을 로컬 qwen3:8b로 확인(1회), 한 턴 입력 15,771~15,788토큰, 기본값이 클라우드·unrestricted·텔레메트리 on. 쓰던 Claude Code·Codex에 기억만 더하는 용도로는 맞지 않는다(하니스 자체를 바꾼다). install_risk high, 근거 one-run. [source: 2026-12-04-letta | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[gstack]], [[superpowers]], [[ecc]] — 에이전트 하나의 개발 절차·QA 묶음이다(dev-workflow, fe-qa). gstack은 Codex를 두 번째 리뷰어로 부르지만 오케스트레이터가 아니다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agency-agents]] — 역할 페르소나 파일 묶음이다. Frontend Developer 페르소나는 핵심 설계를 바꾸지 않고 줄·시간·토큰만 늘렸다(1회). 역할 파일 하나를 서브에이전트 정의로 빌리는 정도만 쓴다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[open-design]], [[page-agent]] — 디자인 작업 공간과 페이지 안 LLM 도우미다(ui-design, llm-app). open-design도 에이전트를 승인 없는 모드로 띄운다. [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[bifrost]] — 앱의 LLM 호출 게이트웨이다(llm-app). 코딩 에이전트 여러 개에 붙여 본 적이 없다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[qmd]], [[agentmemory]], [[headroom]] — 컨텍스트·기억 도구다. 여러 에이전트가 같은 기억 서버를 쓰는 것은 아이디어 단계이고 guides/context-cost.md에서 고른다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[pipelock]], [[agentshield]] — 에이전트 보안 도구다(agent-safety). guides/agent-safety.md. [source: 2026-12-01-pipelock | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[claude-mem]], [[mempalace]], [[engram]] — 세션 기억 도구다(context-cost). 여러 에이전트 운영 도구가 아니고 guides/context-cost.md에서 고른다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]
- [[mem0]], [[hindsight]], [[cognee]], [[graphiti]], [[openviking]] — 앱·에이전트에 붙이는 메모리 플랫폼이다(context-cost, llm-app). 여러 에이전트 운영 도구가 아니고 guides/context-cost.md에서 고른다. [source: 2026-12-04-mem0 | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-cognee | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04] [source: 2026-12-04-openviking | as-of: 2026-12-04]

## Avoid or be careful

- 승인 우회 플래그로 에이전트를 띄우는 운영 도구: [[cautions]] 6번(orca, 문서), 4번(openagents, 코드), 5번(open-design). 워크트리는 OS 샌드박스가 아니다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 예상보다 일찍 도는 에이전트: Paperclip의 `todo` 배정 깨우기([[cautions]] 11번), 만들자마자 도는 어댑터 검증(12번), "Choose adapter"를 누르는 순간 생기는 에이전트([[cautions-low]] 236번). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 예산이 구독 사용량을 세지 않는다([[cautions-medium]] 64번). 상한은 호출 길목이나 계정 한도에 건다([[llm-gateway]]). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 같은 맥·같은 계정에 열리는 제어면: Paperclip `local_trusted`는 루프백 요청을 보드 권한으로 받고([[cautions-medium]] 79번), OpenAgents 페어링 기기는 에이전트를 만들고 지우며(44번), Orca 모바일 앱은 터미널 입력까지 한다(130번, 문서), OpenAgents `tunnel_expose`는 공개 URL을 연다(60번). [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 도구를 겹쳐 쓸 때: Orca 안의 Herdr는 모든 pane이 `ORCA_*`를 물려받고([[cautions-low]] 337번) 입력이 충돌한다(336번). 서버는 `ORCA_*` 없는 환경에서 띄우고 워크트리마다 `herdr --session <이름>`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 자동화에서 idle을 승인 신호로 쓰지 않는다: 낯선 승인 화면은 처음에 idle로 보일 수 있다([[cautions-low]] 338번, 문서). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 기본으로 켜진 전송: Orca 익명 텔레메트리([[cautions-medium]] 132번, `ORCA_TELEMETRY_DISABLED=1`), Paperclip 텔레메트리·업데이트 확인·공지 피드(105번), Herdr 버전·감지 규칙 확인([[cautions-low]] 339번, `version_check = false`, `manifest_check = false`), OpenAgents 호스팅의 라우터 LLM·세션 리플레이([[cautions-medium]] 75번). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 작업 폴더 밖에 남는 것: Orca SSH relay 원격 세션([[cautions-low]] 340번), Herdr macOS launchd 작업(342번), `~/.paperclip` 인스턴스 폴더(298번). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[beads]]는 `bd init --stealth`와 `BD_DISABLE_METRICS=1`로 시작한다. 플래그 없는 init은 에이전트 설정·git 훅을 쓰고 자동 커밋하며([[cautions-medium-2]] 194·195번), 익명 사용 지표가 기본 켜짐이다(193번). [source: 2026-12-04-beads | as-of: 2026-12-04]
- 인수인계·세션 기록 도구의 자동 연결: [[ai-memory]] `setup`·`run`([[cautions-medium-2]] 191번, 문서)과 [[deja-vu]] `install --auto`(189번)는 찾은 에이전트마다 설정을 쓴다. 대상을 지정하거나 바이너리만 쓴다. [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-deja-vu | as-of: 2026-12-04]
- [[letta]] Letta Code는 기본 권한 모드가 `unrestricted`라 바꾸지 않으면 모든 도구가 묻지 않고 실행된다([[cautions]] 32번, `--permission-mode standard`). 기본 백엔드는 Letta Cloud이고([[cautions-medium-2]] 202번) 텔레메트리가 기본 켜짐이다(211번). [source: 2026-12-04-letta | as-of: 2026-12-04]

## Compared on the same bench

이 목표의 도구를 같은 조건으로 나란히 잰 기록은 없다.

## Not covered

- 실제 Claude Code·Codex를 여러 개 동시에 돌려 처리량, 머지 충돌, 비용을 잰 적이 없다. 일반 지식·웹 검색으로 보완한다.
- git worktree, tmux·zellij, CI 공식 액션, 클라우드 에이전트 같은 주류 방식은 실측이 없다. 일반 지식·웹 검색으로 보완한다.
- Orca·OpenAgents·git-ai는 실행하지 않았고 Orca와 Herdr의 자원 사용을 같은 조건에서 비교하지 않았다. 일반 지식·웹 검색으로 보완한다.
- 팀 단위 감사 로그, 사용량 집계, 권한 위임 같은 조직 운영은 다루지 않는다. 일반 지식·웹 검색으로 보완한다.
