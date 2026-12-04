---
name: plannotator
description: Plannotator. 코딩 에이전트의 계획(plan), 마크다운·HTML 파일, 코드 diff를 브라우저에 띄워 줄 단위로 코멘트하고 그 피드백을 에이전트에게 돌려보내는 로컬 리뷰 도구(Bun 단일 바이너리). Claude Code `ExitPlanMode` 훅이 돌려주는 결정 JSON, review/annotate의 stdout 마크다운 형식, 기본으로 켜진 바깥 요청(ping, launch.json, 업데이트 확인, Jina, 공유 링크)과 끄는 환경변수, 권한 모드 기본값을 알고 싶을 때 읽는다.
aliases: ["Plannotator", "plannotator", "backnotprop/plannotator", "플래노테이터", "plannotator review", "plannotator annotate", "/plannotator-review", "/plannotator-annotate", "/plannotator-last", "plannotator@plannotator", "Plannotator mod", "플랜 리뷰"]
metadata:
  type: tool
  repo: backnotprop/plannotator
  homepage: https://plannotator.ai
  license: MIT OR Apache-2.0
  tags: [AI, 코드 리뷰, 플랜 리뷰, Claude Code]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-plannotator, 2026-12-01-pipelock, 2026-12-01-elephant-goldfish-model, 2026-12-01-legacy-modernization-agents, 2026-12-01-thinkrail]
  goals: [dev-workflow, code-review]
  use_when: "에이전트가 코드를 바꾸기 전에 계획을 사람이 줄 단위로 거르고 거절·재제출·승인을 Claude Code `ExitPlanMode` 훅으로 강제하고 싶을 때. 거절하면 줄 번호와 인용이 붙은 피드백이 훅 결정 JSON(`deny`)으로 갔고, diff 줄 코멘트도 검증 전 입력으로 넘겼다(1회, 훅 입력은 stdin으로)."
  avoid_when: "사내 URL을 `annotate`하거나 사내 계획을 공유 링크로 보낼 때(기본값이 Jina 경유, 링크는 압축만 됨), 끄는 환경변수를 걸 수 없는 환경. LLM이 지적을 만들게 하려면 open-code-review, 맥락 없는 리뷰어로 명세를 거르려면 elephant-goldfish-model."
  install_risk: high
  cost: "바이너리 241MB(tar.xz 49MB), 받기 2.6초, 첫 `--version` 1.7초, 데이터 폴더 96KB(1회). 리뷰 시간은 사람 몫이라 재지 않았다."
  evidence: one-run
---

## Current picture

- 에이전트가 낸 계획·파일·diff를 브라우저에서 사람이 주석 달고, 결과를 에이전트가 읽는 형태(훅 결정 JSON 또는 stdout 마크다운)로 돌려주는 로컬 리뷰 도구다. 본체는 Bun으로 컴파일한 바이너리 `plannotator` 하나다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 직접 해 본 것: 릴리스 바이너리 v0.29.10을 `env -i`와 가짜 HOME으로 감싸 띄우고, headless 브라우저로 계획 거절, 고친 계획의 버전 비교와 승인, 코드 diff 줄 코멘트, 마크다운 파일 주석, 공유 링크 생성까지 했다. 실행 결과는 성공. Claude Code에 실제로 붙이지는 않고 훅 입력 JSON을 stdin으로 직접 넣었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 계획을 거절하면 stdout에 `{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"deny","message":"YOUR PLAN WAS NOT APPROVED. …"}}}`가 나오고, message에 주석이 줄 번호와 인용문이 붙은 마크다운으로 들어간다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 승인하면 `behavior: "allow"`, `updatedInput.plan`(사람이 본 계획 전문)과 권한 모드 변경 `updatedPermissions`가 나온다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 로컬 모드 서버는 `127.0.0.1`에만 열렸다(`lsof`: `TCP 127.0.0.1:5600 (LISTEN)`). `SSH_TTY`/`SSH_CONNECTION`이 있으면 원격 모드로 판단하고 원격 모드는 로그인 없이 `0.0.0.0`에 열린다. `PLANNOTATOR_REMOTE=0`으로 막는다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 기본값으로 세션 시작 때 `plannotator.ai:443`(`GET /launch.json`, Product Hunt 런치 스위치)과 `ping.plannotator.ai:443`(`POST /ping`, 하루 한 번 도구별 사용 집계)로 연결을 시도했다. 업데이트 확인은 `github.com`과 `api.github.com`으로 간다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- `NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0`을 준 세션(코드 리뷰, 두 번째 계획, 파일 주석)에서는 기록·거절 프록시에 바깥 요청이 한 줄도 없었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 가장 중요한 주의점: 처음 뜨는 권한 모드 창의 기본 선택이 Auto-accept Edits라서 그대로 Continue를 누르면 승인 결과에 `"updatedPermissions":[{"type":"setMode","mode":"acceptEdits","destination":"session"}]`가 실린다. 공유 링크 `https://share.plannotator.ai/#…`에는 계획 전문·주석·작성자 이름이 압축만 된 채(암호화 아님) 들어간다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 핵심 수치: GitHub 스타 15,966, 바이너리 241MB(tar.xz 49MB), 얕은 클론 257MB, 받기 2.6초, 첫 `--version` 1.7초, 닷새에 릴리스 5번(v0.29.6~v0.29.10). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (추정) URL 주석의 Jina 전송은 키 모양이 아니라 내용 검사로 못 잡고, `r.jina.ai`를 [[pipelock]] 목적지 차단 목록에 넣으면 TLS를 풀지 않아도 호스트 이름으로 막힌다([[agent-egress]]). 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 게이트 위치 비교: Plannotator는 훅으로 계획을 막고, [[thinkrail]]은 스킬 문장으로만 설계 승인을 요구한다(문서). 비교는 [[spec-driven-development]]. 변환 전 프롬프트 확인 창·`--dry-run`을 둔 [[legacy-modernization-agents]]도 같은 자리다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Feedback payloads, Observed results, Security and privacy, Claude Code integration, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 코드 전 계획 리뷰를 실제로 막는 장치가 필요할 때 맞다: 훅 결정 JSON의 `behavior: "deny"`로 계획을 돌려보냈고, 고친 계획은 `+5/-4` 버전 비교 뒤 승인됐다(1회). 다만 Claude Code에 실제로 붙이지 않고 훅 입력을 stdin으로 넣어 본 것이다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (판정) 같은 자리의 스킬 문장 게이트([[superpowers]] `<HARD-GATE>`, [[addyosmani-agent-skills]] `/spec-driven-development`, [[thinkrail]] brainstorming)는 모델이 따르느냐에 달리고 Plannotator는 훅으로 막는다. 스킬 쪽은 설계·스펙 문서까지 쓰는 대신 시간이 들었다(Superpowers 673.7초, `/spec` 380.9초, 기준선 과제 1 28.6초). Plannotator는 문서를 써 주지 않고 사람의 주석만 나르므로 둘을 겹쳐 쓸 수 있다(추정). 같은 실험대 비교는 없다([[spec-driven-development]]). [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) diff 리뷰는 사람 → 에이전트 방향이라 LLM 리뷰([[open-code-review]])를 대신하지 않는다. stdout 끝에 "unverified review input" 지시가 붙어 에이전트가 지적을 판정(Confirmed / Partly / Not a bug / Intended)한 뒤 고치게 한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (판정) 한계: Claude Code 계획 리뷰에서는 승인하면서 메모를 같이 보낼 수 없고, 첫 창의 권한 모드 기본 선택이 Auto-accept Edits라 그대로 누르면 승인 결과에 `acceptEdits`가 실려 세션이 편집을 묻지 않게 된다([[cautions-medium]] 33번). Manual Approval을 고른다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (판정) install_risk high: `annotate https://…`가 기본값에서 사내 이름 주소까지 Jina Reader(`r.jina.ai`)로 넘기고([[cautions]] 21번), 공식 설치 스크립트는 각 에이전트 설정(`~/.claude/skills` 등)에 훅·스킬·슬래시 명령을 쓴다([[cautions-medium]] 108번). 기본 사용 집계 ping(91번), 압축만 된 공유 링크(63번), SSH 원격 모드의 `0.0.0.0`(29번)도 있다. 낮추는 법: 릴리스 바이너리를 `.sha256`으로 확인해 쓰고 `PLANNOTATOR_JINA=0`, `NO_ANON_PING=1`, `PLANNOTATOR_UPDATE_CHECK=0`, `PLANNOTATOR_SHARE=disabled`, `PLANNOTATOR_REMOTE=0`, `PLANNOTATOR_DATA_DIR`·`PLANNOTATOR_BROWSER=none`을 건다. 이 상태에서 바깥 연결 시도 0건이었다(1회). 그 밖에 [[cautions-low]] 185·186·212·237번. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (판정) 비용: 바이너리 241MB로 무겁고 닷새에 릴리스 5번(v0.29.6~v0.29.10)이라 버전을 고정해 쓰는 편이 낫다(추정). [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## What it is

- 2025년 12월에 만들어졌고, 2026-12-01 기준 GitHub 스타 15,966개, 분석한 버전은 v0.29.10(커밋 d4ba91b)이다. 라이선스는 MIT 또는 Apache-2.0 중 선택(dual-licensed). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 쓰는 방법은 세 갈래다. 인자 없이 실행하면 훅 모드로 stdin의 훅 이벤트 JSON을 받아 로컬 서버를 띄우고 결정을 stdout JSON으로 낸다. `plannotator review`는 git diff를 리뷰하고 stdout에 마크다운을 낸다. `plannotator annotate <파일|폴더|URL>`은 마크다운·HTML·웹 페이지에 주석을 달고 stdout으로 낸다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 하위 명령은 18개다(annotate, annotate-last, archive, copilot-last, data-dir, diagram, feedback, guide, improve-context, inbox, last, review, sessions, setup-goal, t3, theme, uninstall, update). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 슬래시 명령 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 이 CLI를 Bash로 실행하고 결과를 읽는 에이전트 스킬이다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- README가 새 기능으로 내세우는 Inbox(여러 에이전트의 질문을 한 창에 모아 답하는 기능), AI 기능(Ask AI, 리뷰 에이전트), Workspaces, TUI, VS Code 확장도 있다. 이번에 다루지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 레포 `apps/` 아래에 29개 앱(에이전트별 플러그인, 마케팅 사이트, 텔레메트리 서버 등)이 있다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## How to run

- 설치 스크립트(`curl -fsSL https://plannotator.ai/install.sh | bash`)는 4,119줄 bash로 설치된 에이전트를 찾아 훅·스킬·슬래시 명령을 각 에이전트 설정에 써 넣는다. 실행하지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 바이너리만 받기: `https://github.com/backnotprop/plannotator/releases/download/v0.29.10/plannotator-darwin-arm64.tar.xz`와 `.sha256`을 받아 `tar -xJf` 후 `shasum -a 256 -c plannotator-darwin-arm64.sha256` → `plannotator-darwin-arm64: OK`, `--version` → `plannotator 0.29.10`. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 격리 래퍼(`pn-sandbox.sh`): `env -i`, `HOME=$W/home`, `PLANNOTATOR_DATA_DIR=$W/data`, `PLANNOTATOR_BROWSER=none`, `PLANNOTATOR_REMOTE=0`, `PLANNOTATOR_PORT=5600`, `NO_ANON_PING=1`, `DO_NOT_TRACK=1`, `PLANNOTATOR_UPDATE_CHECK=0`, `PLANNOTATOR_JINA=0`, PATH에서 `claude`·`codex`·`opencode` 폴더 제외. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 기본 데이터 폴더는 `~/.plannotator`이고 기본으로 세션마다 브라우저를 연다(`PLANNOTATOR_BROWSER=none`으로 끈다). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 계획 리뷰(훅 모드): `pn-sandbox.sh < hook-event.json > stdout.json`. 이벤트는 `hook_event_name: "PermissionRequest"`, `tool_name: "ExitPlanMode"`, `permission_mode: "plan"`, `tool_input.plan`(계획 마크다운). stderr에 `Plannotator session ready: http://localhost:5600`이 찍히고 결정까지 기다린다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 코드 리뷰: 저장소 폴더에서 `plannotator review`. 커밋하지 않은 변경을 포함해 "All changes since `main` (committed + uncommitted + untracked)"를 보여 줬다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 파일 주석: `plannotator annotate ../samples/plan.md`. URL 주석: `plannotator annotate https://…`(기본으로 Jina Reader 경유, `--no-jina` 또는 `PLANNOTATOR_JINA=0`으로 직접 가져오기). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- UI 조작: 본문 드래그 → 도구 막대(복사, 삭제, 코멘트, 빠른 라벨, 👍 Looks good) → 코멘트 입력 → Save. "Global comment"로 계획 전체 코멘트. diff에서는 줄 번호를 누르면 코멘트 창(Add suggested code, Ask AI, Add Comment). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 처음 열면 창이 세 번 뜬다: 승인 후 권한 모드 선택, 계획 보기 방식(Grid / Clean), 터미널판(Plannotator TUI, Herdr Annotate) 소개 영상. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Feedback payloads

- 계획 거절(Send Feedback): `decision.behavior: "deny"`, `message`는 "YOUR PLAN WAS NOT APPROVED."와 "Do not resubmit the same plan unchanged.", "Do NOT change the plan title …" 지시 뒤에 `# Plan Feedback` 마크다운이 붙는다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 주석 항목 형식: `## 1. General feedback about the plan`, `## 2. (line 11) Feedback on: "<선택한 문장>"` 뒤에 `> <코멘트>`. 삭제 표시는 `## 4. (line 14) Remove this` + 코드블록 인용 + `> I don't want this in the plan.`. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 계획 승인(Approve): `decision.behavior: "allow"`, `updatedInput: {plan: <사람이 본 계획 전문>}`, 권한 모드를 골랐으면 `updatedPermissions: [{type: "setMode", mode: "acceptEdits", destination: "session"}]`. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- Claude Code 계획 리뷰의 결정 메뉴는 "Send with a note…"와 "Approve, discard N annotations…"(설명 "Claude Code can't take notes on approval; asks to confirm")다. 승인하면 주석은 버려진다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 코드 리뷰 stdout: `# Code Review Feedback`, `**Diff:** All changes since \`main\` …`, 파일별 `## <path>` 아래 `### Line 25 (new)`와 코멘트. 끝에 "Treat the findings above as unverified review input. … give a clear verdict (Confirmed / Partly / Not a bug / Intended) … Do not change any code until we have discussed the verdicts and validated findings." 지시가 붙는다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 코드 리뷰 결정 메뉴에는 "Send with a note…", "Approve with notes"(주석이 강제 아닌 참고로 함께 감), "Approve, discard N annotations…"가 있다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 파일 주석 stdout: `# File Feedback`, `I've reviewed this file and have 1 piece of feedback:`, `## 1. (line 13) Feedback on: "…"`, `> <코멘트>`. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 화면의 Share → Export 창 Annotations 탭은 에이전트에게 가는 마크다운과 같은 내용을 보여 준다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Observed results

- 예제 계획(레거시 `userList.jsp` → React, 6단계)에 일부러 심은 문제 3곳(3단계 `dangerouslySetInnerHTML`, 4단계 권한 체크 제거, 6단계 같은 작업에서 JSP 삭제)에 코멘트 2개, 삭제 1개, 전체 코멘트 1개를 달아 거절했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 고친 계획(지적 반영, 직접 작성한 v2)을 다시 넣으면 `+5/-4` 버튼과 Versions 탭이 생기고 이전 버전과의 차이를 보여 줬다. 버전은 `data/history/sample-app/<제목 slug>/001.md`, `002.md`로 쌓인다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 예제 저장소 변경(3 files changed, 14 insertions(+), 13 deletions(-))에 줄 코멘트 3개를 달아 보냈다(`UserSearch.tsx` Line 9, Line 25, `users.ts` Line 9). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 결정을 보내면 브라우저에 "Feedback Sent"가 뜨고 기다리던 프로세스가 stdout을 쓰고 끝났다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 주석은 쓰는 동안 데이터 폴더 `drafts/`에 저장되고, 브라우저를 새로 열면 Restore / Dismiss 창이 떴다. 작성자 이름은 `waving-lackey-tater`처럼 무작위로 붙고 브라우저마다 달랐다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 결정 기록이 로컬 데이터 폴더에 남는다: `feedback/<프로젝트>/index.jsonl`(시각, 화면 종류, 결정, 피드백 전문), `feedback/<프로젝트>/records/`, 거절·승인 계획 `plans/`. 데이터 폴더는 이번에 96KB였다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 코드 리뷰 화면은 스크롤로 지나간 파일을 자동으로 Viewed 처리하는 것이 기본값이었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Security and privacy

- 측정 방법: 127.0.0.1:5609에 요청을 기록하고 403으로 거절하는 프록시를 띄우고 `HTTPS_PROXY`로 보냈다. `update --check`가 `Proxy refused to open a tunnel: 403 Forbidden`을 내서 Bun이 프록시 변수를 따르는 것을 확인했다. 아무것도 실제로 나가지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 사용 집계 `POST https://ping.plannotator.ai/ping`: 하루에 도구별로 한 번, 본문은 `version`, `age_week`, `tool`, `first`, `favicon` 다섯 키, 소스 주석상 ID 없음, "On by default with no in-app notice". 설정 키·화면 스위치 없이 `NO_ANON_PING=1`, `DO_NOT_TRACK=1`, CI 변수로만 끈다. 막혔을 때 `ping.json`에는 `{"firstWeek":"2026-11-30"}`만 남았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 런치 스위치 `GET https://plannotator.ai/launch.json`: Product Hunt 안내 창을 한 번 띄우려는 원격 스위치, 꺼져 있으면 3시간마다 확인. `PLANNOTATOR_UPDATE_CHECK=0`이면 같이 꺼진다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 업데이트 확인: `github.com/.../releases/latest`, 실패하면 `api.github.com`, 10분 간격. `PLANNOTATOR_UPDATE_CHECK=0`으로 끈다. 자동 업데이트 자체는 기본으로 꺼져 있다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 브라우저 쪽: 첫 실행 영상 소개 창이 `https://plannotator.ai/assets/tui-herdr-full-poster.jpg`, `…-demo.mp4`, `…-demo.webm`을 받으려 했다(Playwright로 차단). 코드 리뷰 화면은 바깥 요청이 없었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 공유 링크 `https://share.plannotator.ai/#<deflate-raw + base64url>`(이번 1,312자, 1.3 KB)에는 계획 전문(`p`), 주석(`a`, 종류 `C`/`D`/`G`), 작성자 이름이 압축만 된 채 들어간다. 창에 "Shared content is compressed, not encrypted, in the URL fragment"라고 적혀 있다. 창을 여는 것만으로는 요청이 없었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- "Create short link"는 암호화한 내용을 `POST https://plannotator-paste.plannotator.workers.dev/api/paste`로 올린다(이번 1,766바이트, 차단되어 "Short URL service unavailable"). 키는 링크의 # 뒤에 붙고 암호문은 7일 뒤 만료된다고 창에 적혀 있다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (소스 확인, 실행 안 함) SSH 원격 모드에서 공유가 켜져 있으면 서버가 공유 링크를 터미널에 자동으로 찍는다. 마크다운은 # 링크, HTML은 paste 서비스 업로드. 공유는 `PLANNOTATOR_SHARE=disabled`로 끈다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- URL 주석 기본값은 Jina Reader(r.jina.ai) 경유다. localhost, 사설 IP, `.local`만 건너뛴다. `annotate "https://wiki.intranet.example.com/display/TEAM/user-search-spec"`에서 프록시에 `wiki.intranet.example.com:443`, `r.jina.ai:443` 순으로 찍혔다. `PLANNOTATOR_JINA=0`에서는 그 주소로만 갔다(`(via fetch+Turndown)`). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- AI 기능(Ask AI, 리뷰 에이전트)은 소스상 버튼을 눌러야 돌고 `claude`·`codex`·`opencode` CLI를 찾아 띄울 수 있다. 누르지 않았고 PATH에서 뺐다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- `~/.plannotator`는 생기지 않았고 가짜 HOME도 비어 있었다. 데이터는 `PLANNOTATOR_DATA_DIR`에만 쌓였다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Claude Code integration

- 실제로 붙이지 않았다(텍스트로만). 플러그인 등록: Claude Code 안에서 `/plugin marketplace add backnotprop/plannotator`, `/plugin install plannotator@plannotator`, 재시작. `plannotator` 바이너리가 PATH에 있어야 한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 플러그인 `apps/hook/hooks/hooks.json`의 훅 3개: `PreToolUse` 매처 `EnterPlanMode` → `plannotator improve-context`(timeout 5), `PermissionRequest` 매처 `ExitPlanMode` → `plannotator`(timeout 345600), `SessionStart` 매처 `compact` → `$PLANNOTATOR_INBOX_REMINDER` 출력(timeout 5). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 플러그인 없이 쓰려면 `~/.claude/settings.json`의 `hooks.PermissionRequest`에 `ExitPlanMode` 매처로 `plannotator` 명령 하나를 넣는다. timeout 345600초(4일)는 사람이 결정할 때까지 훅이 기다리기 때문이다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 슬래시 명령 스킬은 설치 스크립트가 `~/.claude/skills`에 넣는다. 리뷰 스킬은 세션이 피드백 없이 닫히면 승인으로 보지 말고 멈추라고 지시한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- Claude Code 2.1.287 이상 대화형 터미널에서는 hooks 모듈 "Plannotator mod"가 기본으로 켜져 Claude가 결정을 기다리지 않고 턴을 끝낸다(README). README는 리뷰가 열려 있는 동안 사용자가 직접 플랜 모드를 나가면 승인 전에 편집이 시작될 수 있다고 적는다. `PLANNOTATOR_CLAUDE_MOD=0`으로 끈다. 확인하지 못했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Limits and gotchas

- 권한 모드 창 기본 선택이 Auto-accept Edits다. 선택은 브라우저 쿠키에 저장돼 새 브라우저(새 headless 컨텍스트)에서는 다시 떴고, 기본 선택 그대로 Continue를 누르자 승인 결과에 `mode: "acceptEdits"`가 실렸다. 첫 세션에서 고른 Manual Approval은 이어지지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- Claude Code 계획 리뷰에서는 승인하면서 메모를 같이 보낼 수 없다. 메모를 남기려면 거절해야 한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 무겁다: darwin-arm64 바이너리 241MB, tar.xz 49MB, 얕은 클론 257MB, 작업 폴더 292MB. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 변화가 빠르다: 2026-11-27~12-01 닷새 동안 v0.29.6~v0.29.10 다섯 번 릴리스. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 처음 열 때 설정·소개 창이 세 번 뜬다. 자동화 시 창을 닫는 단계가 필요했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Use cases

- 팀에서 코드 변경 전에 에이전트 계획 리뷰: 혼자서 거절 → 재제출(직접 쓴 v2) → 버전 비교 → 승인까지 해 봤다. 동료에게 공유 링크로 보내고 주석을 가져오는(import) 기능은 해 보지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (아이디어) 사내에서는 공유 포털 자체 호스팅(`PLANNOTATOR_SHARE_URL`) 또는 데이터 폴더의 승인 계획(`plans/*-approved.md`)과 피드백 기록을 PR에 붙이는 방식. 승인 후 권한 모드는 Manual Approval. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[legacy-modernization]] 계획에서 as-is 동작(권한 체크, 출력 이스케이프, 레거시 파일 삭제 시점)을 지키게 하는 데 써 봤다. 피드백이 "(line 12) Feedback on: …" 형식으로 위치를 짚어 간다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 에이전트가 만든 diff의 커밋 전 셀프 리뷰: `/plannotator-review` 흐름을 CLI로 해 봤다. GitHub PR / GitLab MR URL 리뷰는 해 보지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (아이디어) `plannotator annotate http://localhost:5173`으로 로컬 dev 서버 화면에 바로 주석(README: 로컬 프록시, hot reload 유지). as-is/to-be 화면 비교 중 차이를 짚어 에이전트에게 넘기는 용도. 해 보지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Related

- [[claude-code]] — `ExitPlanMode` `PermissionRequest` 훅과 플러그인으로 붙는 호스트 에이전트. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[code-review]] — 사람이 diff에 단 코멘트를 에이전트에게 "검증되지 않은 입력"으로 넘기는 방식. [[open-code-review]]는 반대로 LLM이 지적을 만든다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[agent-skills]] — `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`가 스킬로 설치된다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[legacy-modernization]] — 현대화 계획 리뷰에 써 본 사례. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[open-code-review]] — 반대 방향의 리뷰 도구. LLM이 diff 지적을 만든다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[codex]] — AI 기능이 버튼을 누르면 찾아 띄울 수 있는 CLI 가운데 하나. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[pipelock]] — (추정) `r.jina.ai`를 Pipelock 목적지 차단 목록에 넣으면 TLS를 풀지 않아도 호스트 이름으로 막힌다. 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[elephant-goldfish-model]] — 보완(아이디어): 명세를 맥락 없는 서브에이전트가 먼저 거르고 계획·diff는 사람이 주석을 단다. 리뷰를 "검증되지 않은 입력"으로 다루는 장치가 닮았다(Plannotator의 Confirmed/Partly/Not a bug/Intended 판정 ↔ EGM의 CONTEST 근거 규칙). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[agent-egress]] — 바깥 통신 통제 개념. 이 글의 기록·거절 프록시(5609)가 측정 사례로 들어 있다.
- [[cautions]] — 권한 모드 기본값, 공유 링크, 사용 집계 ping, Jina, 원격 모드 0.0.0.0. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[legacy-modernization-agents]] — 변환 전 사람 검토 자리 비교: 시작 전 실제 프롬프트 템플릿을 보여 주는 확인 창(편집하면 시작 취소)과 `--dry-run`(모델 없이 선택 확인)을 둔다(문서). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- [[thinkrail]] — 둘 다 코드 전 계획·설계를 사람이 승인하지만 Plannotator는 Claude Code `PermissionRequest` 훅으로 강제하고, ThinkRail은 brainstorming 스킬 문장("Do not implement until the design is accepted")과 매 턴 규칙으로만 요구한다(문서). diff 줄 코멘트를 에이전트에 보내는 기능은 비슷하다(ThinkRail Review 탭). ThinkRail은 Claude Code 플랜 모드를 쓰지 않아 Plannotator를 그대로 붙일 자리는 없다(원문 추정). [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
