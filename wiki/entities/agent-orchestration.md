---
name: agent-orchestration
description: 에이전트 오케스트레이션. 코딩 에이전트 여럿을 한곳에서 배정·호출·승인·기록하는 방식. 위키에서는 Paperclip(조직도·목표·예산, 로컬 서버), OpenAgents(사람과 에이전트가 같은 스레드, 호스팅 또는 셀프호스팅), Claude Code 서브에이전트·에이전트 팀(공식 문서), 결과를 한 브랜치에 착륙시키는 gitai, 결정적 코드 사이에 역할별 에이전트를 끼운 COBOL 이관 파이프라인(Starforge), 리드 에이전트가 JavaScript 워크플로를 써서 미리 정한 에이전트 넷을 돌리는 Managed Agents 동적 워크플로(knowledge-wiki)와 그것을 글마다 에이전트 하나 + 인박스 + 정리 담당으로 옮긴 Fieldbook 자체가 사례다. 그보다 한 층 아래의 작업 공간·터미널 층으로 데스크톱 ADE Orca(작업마다 워크트리·에이전트 터미널·브라우저 탭, 문서로만)와 터미널 런타임 Herdr(pane 상태와 떼었다 붙이는 세션, 가짜 에이전트로 실행), 그리고 Herdr를 Orca 안에서 돌리는 방식도 있다. 무엇으로 묶고, 에이전트가 어디서 돌고(데스크톱 앱인지 터미널인지), 승인이 실제로 막는지, 기록과 비용이 어디에 남는지 비교할 때 읽는다.
aliases: ["agent orchestration", "에이전트 오케스트레이션", "멀티 에이전트", "multi-agent", "에이전트 작업판", "agent board", "에이전트 팀", "agent teams", "서브에이전트 위임", "orchestrator", "오케스트레이터", "ADE", "agent workspace", "에이전트 작업 공간", "에이전트 멀티플렉서"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트, 오케스트레이션]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-paperclip, 2026-12-01-openagents, 2026-12-01-git-ai, 2026-12-01-legacy-modernization-agents, 2026-12-01-thinkrail, 2026-12-01-open-design, 2026-12-02-knowledge-wiki, 2026-12-02-orca-herdr, 2026-12-04-context-engineering-skills, 2026-12-04-planning-with-files]
---

## Current picture

- 직접 띄워 본 오케스트레이터는 [[paperclip]] 하나다(로컬 모드, 가짜 조직, 에이전트 실행 안 함). [[openagents]]는 문서·코드로만 봤고, Claude Code 서브에이전트·에이전트 팀은 openagents 글이 2026-12-01에 읽은 공식 문서 기준이다. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 묶는 방식이 다르다: Paperclip은 회사·조직도·목표·작업과 하트비트, OpenAgents는 스레드·@멘션·루틴·이슈, Claude Code는 결과를 부르는 쪽에 돌려주는 서브에이전트와 리드 하나·팀원·공유 작업 목록·메일박스의 에이전트 팀(실험 기능)이다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 승인의 실체가 다르다: Claude Code 권한 프롬프트는 도구 호출을 실제로 막고 팀원 프롬프트는 리드 세션에 뜬다. OpenAgents 승인 카드는 에이전트가 승인 도구를 불러야 뜨고 정책이 없으면 자동 허용이며 커넥터는 CLI 권한 확인을 끈 채 띄운다(코드). Paperclip은 보드가 채용·전략을 결재하고 에이전트를 멈춘다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 가장 중요한 주의점: 오케스트레이터는 타이머가 아니어도 에이전트를 깨운다. Paperclip은 `todo` 배정 즉시 담당자를 깨웠고(스케줄러를 꺼도, 관찰), OpenAgents는 스레드 메시지가 권한 확인 없는 실행 지시가 된다(코드). 순위는 [[cautions]] 4·11·12번과 승인 우회 플래그 패턴. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 비용: Paperclip 예산은 청구 달러만 세고 구독 사용량은 $0으로 기록한다(문서). OpenAgents에서는 비용 상한 기능을 찾지 못했고, Claude Code 서브에이전트는 메인 대화와 같은 사용량 한도를 나눠 쓴다(공식 문서). [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 문서로만 본 넷째 방식([[knowledge-wiki]]): Managed Agents 동적 워크플로에서는 사용자가 `user.message`에 목표와 미리 정한 에이전트 이름·역할 한 문장씩만 적고, 리드 에이전트(`wiki-builder`)가 JavaScript 워크플로(`step.workflow`, `step.parallel`, `step.agent`, `step.skip`)를 직접 써서 돌린다. `multiagent_20261001`로 미리 정한 에이전트 넷만 허용(inline agents·subagents 끔), 실행당 스레드 64개 동시. 노트북은 리드에게 워크플로를 다시 출력시켜 플랫폼 기록과 맞대고 "둘이 다르면 기록이 이긴다"로 점검한다. 실행 안 함. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- Fieldbook 자체의 오케스트레이션(글마다 에이전트 하나 → `_inbox` → 정리 담당 하나)은 원본과 달리 잠금·다시 읽기 확인·실행 기록이 없다. (추정) 정리 담당 동시 실행, 인박스를 읽는 중의 추가, 빌드 스크립트 동시 실행이 위험 경계다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

- 작업 공간·터미널 층(2026-12-02): [[orca]]는 작업마다 git worktree·에이전트 터미널·브라우저 탭을 주고 diff 리뷰·모바일·봇·오케스트레이션까지 넣은 데스크톱 ADE(문서로만), [[herdr]]는 어느 터미널에서나 pane을 살려 두고 working·blocked·idle을 알려 주는 Rust 런타임이다(가짜 에이전트로 실행: `agent wait --until blocked` 1.08초, 뗀 8초 동안 계속 실행). Herdr를 Orca 터미널 안에서 돌리는 사람도 있다(Orca 이슈 여러 건, 공식 통합 없음). 비교는 아래 Workspace and terminal layer. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

다른 섹션: Compared, Around the orchestrator, Workspace and terminal layer, Choosing, Related.

## Compared

| | [[paperclip]] | [[openagents]] | Claude Code 서브에이전트·에이전트 팀 |
| --- | --- | --- | --- |
| 묶는 방식 | 회사·조직도·목표·작업, 하트비트 | 스레드, @멘션, 루틴, 이슈 | 서브에이전트(결과를 돌려줌), 에이전트 팀(리드+팀원, 작업 목록·메일박스, 실험 기능) |
| 붙는 에이전트 | 어댑터(Claude Code, Codex, Cursor, Gemini CLI, OpenCode, HTTP 웹훅 등) | 커넥터 레지스트리 27종 | Claude Code만 |
| 에이전트가 도는 곳 | 서버가 어댑터로 띄우거나 HTTP로 부름 | 페어링한 내 컴퓨터(커넥터가 CLI를 띄움) | 같은 세션 안, 또는 tmux·iTerm2 창 |
| 사람 | 보드 한 명(로컬 신뢰 모드는 로그인 없음) | 여러 명, 웹·데스크톱·모바일, 게스트 링크 | 터미널 앞의 나 |
| 기록 | 내 컴퓨터의 내장 PostgreSQL | 워크스페이스 서버 PostgreSQL(호스팅이면 openagents.org) | `~/.claude/teams`, `~/.claude/tasks` |
| 해 본 정도 | 로컬 설치·가짜 조직(에이전트 실행 안 함) | 문서·코드로만 | 공식 문서로만 |

- 표는 openagents 글의 비교 절(Paperclip 칸은 paperclip 글 기준)을 옮긴 것이다. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- Claude Code 공식 문서(openagents 글이 2026-12-01에 읽음): 에이전트 팀은 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` 실험 기능, 세션당 팀 하나·중첩 팀 없음, 세션을 재개하면 팀원이 돌아오지 않음, `-p` 비대화형에서는 팀원을 띄우지 않음, 팀원은 리드의 권한 모드(`bypassPermissions` 포함)로 시작. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 겹쳐 쓰기: OpenAgents 커넥터가 띄우는 `claude`는 평범한 Claude Code라 그 안의 서브에이전트는 막혀 있지 않다(원문 추정). 커넥터는 `claude -p`로 띄우므로 에이전트 팀은 뜨지 않는다(문서). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## Around the orchestrator

- 결과를 한 브랜치에 모으는 쪽: [[git-ai]](gitai)는 여러 에이전트의 짧은 변경을 서버가 rebase·compare-and-swap으로 한 브랜치에 착륙시킨다(`UserLand`, 배치). paperclip이 일을 나누고 깨우는 쪽이라면 gitai는 결과를 넣는 쪽이고, 함께 써 보지 않았다(문서). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 작업 공간을 나누는 쪽: [[thinkrail]]은 작업마다 `~/.thinkrail/worktrees/<project-slug>/<branch>` git worktree를 만든다. 격리 단위는 폴더·브랜치이고 OS 샌드박스는 찾지 못했다(문서·코드). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 파이프라인으로 묶는 쪽: [[legacy-modernization-agents]]는 README 기준 모델을 부르는 에이전트 일곱 사이를 결정적 코드(의존성 그래프, 준비 판정, 출력 검사, 빌드, parity 점수)로 잇는다. 원문은 자율 에이전트보다 역할별 프롬프트 파일을 가진 모델 호출을 결정적 코드가 순서대로 부르는 구조에 가깝다고 본다(코드). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 다른 앱이 일을 맡기는 쪽: [[open-design]] MCP `start_run`으로 외부 에이전트가 일을 맡기면 데몬이 자기 에이전트를 묻지 않는 모드로 띄운다(코드). [source: 2026-12-01-open-design | as-of: 2026-12-01]

- 리드가 워크플로를 쓰는 쪽: [[knowledge-wiki]] 원본의 리드 프롬프트(`lead_system.md`)는 실패한 추출기·분석기를 한 번 더 돌리고, 그래도 추출 못 한 배치가 있으면 이후 단계 없이 끝낸다("일부 문서로 지은 위키는 빠진 문서가 아무 말도 안 한 것처럼 답한다"). 해소·정리 실패는 기록만 한다. 리드의 도구는 read·glob뿐이다(문서). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 설계 지식 스킬의 관점: [[context-engineering-skills]] `multi-agent-patterns`는 하위 에이전트를 "isolate context rather than to simulate organizational roles"로 본다([[paperclip]]의 조직도 방식과 반대 관점). Gotcha의 "Multi-agent runs cost approximately 15x baseline"은 Anthropic 원문의 "15× more tokens than chats"(채팅 대비, 에이전트는 채팅 대비 4×)이고, "supervisor … 50% worse"는 LangChain 원문의 "nearly 50% increase"를 뒤집은 것이다(원문 대조, [[cautions-low-2]] 403번). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 에이전트 교대 뒤 이어 받기: [[planning-with-files]]는 계획·발견·진행 파일을 프로젝트에 두고 훅으로 다시 넣어 다른 세션·에이전트가 이어 받게 한다(Codex·Cursor 등 넘기기는 문서로만, 같은 모델 세션 이어 하기는 1회 해 봄). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

## Workspace and terminal layer

- 오케스트레이터(조직도·스레드·작업판)보다 아래, 에이전트가 실제로 도는 곳을 다루는 두 도구를 2026-12-02에 비교했다. [[orca]]는 데스크톱 앱이 작업 공간(워크트리·터미널·브라우저·diff)을 쥐고, [[herdr]]는 터미널 서버가 pane과 프로세스를 쥔다. 둘은 서로를 대신하기보다 쌓인다: Orca 터미널 탭 하나에서 `herdr`를 띄울 수 있다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 상태를 아는 방법이 다르다: Orca는 OSC 제목과 Orca가 관리하는 에이전트 훅(문서), Herdr는 프로세스 감지·화면 매니페스트·통합·에이전트 자체 보고(`pane report-agent`)다(문서·관찰). Herdr는 blocked가 워크스페이스로 올라가고, blocked 에이전트에는 `agent prompt`가 입력을 보내지 않았다(`agent_blocked`, 관찰). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 에이전트끼리 기다리기: Herdr `agent wait --until blocked|idle|done`(서버가 이벤트로 기다림, 관찰 1.08초·3.06초), Orca `orca terminal wait --for exit|tui-idle`과 `orca orchestration`(코디네이터·워커·디스패치·게이트, 도움말). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 승인: Orca는 지원 에이전트를 기본으로 전권 플래그로 띄우고(문서, [[cautions]] 6번), Herdr는 에이전트를 감싸지 않아 pane에서 친 명령 그대로 돈다(README). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 유지: 둘 다 화면(앱·클라이언트)과 프로세스 소유자(데몬·서버)를 나눠 앱을 꺼도·클라이언트를 떼도 에이전트가 돈다. 재부팅이나 서버 재시작이면 프로세스는 끝난다(문서, Herdr 떼기는 관찰). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- 겹쳐 쓰기(Herdr inside Orca): 이점은 Orca의 리뷰·브라우저·모바일을 유지하면서 세션을 Orca 밖(Ghostty, 폰 SSH)에서도 열고 에이전트 간 조율을 얻는 것, 대가는 상태 두 겹, 기능 중복(워크트리·알림·훅·원격), 입력 충돌(Orca 이슈 #32268·#22959·#23215), Herdr pane이 서버를 처음 띄운 탭의 `ORCA_*`를 물려받는 것(가짜 값으로 관찰, [[cautions-low]] 323번)이다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Choosing

- openagents 글의 판단: 혼자 터미널에서 에이전트 몇 개면 Claude Code 서브에이전트가 가볍고, 예산과 조직도로 묶으려면 Paperclip, 여러 사람이 같은 에이전트를 부르고 휴대폰으로 결과를 보려면 OpenAgents(셀프호스팅으로 먼저 시험, plan 모드로 붙이고 승인 정책을 저장한 뒤 execute로). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (아이디어) 레거시 화면 이관: Paperclip으로 이관 목표 → 화면 묶음 → 화면별 작업 트리를 만들어 봤고(에이전트 실행 안 함), OpenAgents는 화면 묶음별 스레드에 비교·이관 에이전트를 붙이는 그림을 원문이 제안한다(셀프호스팅 전제, 해 보지 않음). [[legacy-modernization]] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- orca-herdr 글의 판단: 에이전트 두세 개에서 다섯 개를 돌리는 FE 개발자는 [[orca]] 하나로 시작하고(기본 전권 플래그부터 확인), SSH 서버에서 오래 도는 세션을 어디서든 다시 붙이고 싶을 때 [[herdr]]를 서버 쪽에 둔다. 겹쳐 쓴다면 워크트리마다 `herdr --session <이름>`. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Related

- [[context-engineering-skills]] — 멀티 에이전트 패턴을 가르치는 지식 스킬(인용 수치 주의).
- [[paperclip]] — 조직도·목표·예산으로 묶는 로컬 서버(partly-tried).
- [[openagents]] — 사람과 에이전트가 같은 스레드에 있는 협업 워크스페이스(문서·코드로만).
- [[claude-code]], [[codex]] — 오케스트레이터가 띄우는 호스트 에이전트와 그 플래그.
- [[git-ai]] — 여러 에이전트의 결과를 서버가 한 브랜치에 착륙.
- [[thinkrail]] — 작업마다 git worktree.
- [[legacy-modernization-agents]] — 역할별 에이전트를 결정적 게이트로 묶은 이관 파이프라인.
- [[knowledge-wiki]] — 리드가 쓴 워크플로로 미리 정한 에이전트 넷을 단계별로 돌리는 Managed Agents 동적 워크플로, Fieldbook 인박스 방식과의 차이.
- [[llm-gateway]] — 구독 사용량이 예산에 안 잡힐 때 호출 길목에서 거는 상한.
- [[orca]] — 작업마다 워크트리·터미널·브라우저 탭을 주는 데스크톱 ADE(문서로만).
- [[herdr]] — pane 상태와 떼었다 붙이는 세션의 터미널 런타임(가짜 에이전트로 실행).
- [[cautions]] — 배정·스레드 메시지가 에이전트를 깨우는 것, 승인 우회 플래그로 띄우는 것(Orca 6번), 도구를 겹쳐 쓸 때.
