---
name: superpowers
description: Superpowers(obra/superpowers). 코딩 에이전트가 코드를 짜기 전에 묻고(brainstorming) 계획을 쓰고(writing-plans) 테스트를 먼저 실패시키고(test-driven-development) 증거를 본 뒤에야 완료를 말하게(verification-before-completion) 하는 스킬 15개와, 세션마다 `using-superpowers`를 주입하는 부트스트랩을 묶은 개발 방법론 플러그인. 에이전트별 부트스트랩 방식(SessionStart 훅, 플러그인 코드, GEMINI.md, Codex는 훅 없음), 같은 FE 과제·버그를 스킬 있이/없이 시킨 비교 수치, 비주얼 컴패니언 텔레메트리를 볼 때 읽는다.
aliases: ["Superpowers", "슈퍼파워", "obra/superpowers", "superpowers@claude-plugins-official", "superpowers@superpowers-marketplace", "using-superpowers", "brainstorming", "writing-plans", "executing-plans", "subagent-driven-development", "SDD", "test-driven-development", "systematic-debugging", "verification-before-completion", "using-git-worktrees", "requesting-code-review", "receiving-code-review", "finishing-a-development-branch", "dispatching-parallel-agents", "writing-skills", "diagnosing-superpowers", "visual companion", "비주얼 컴패니언", "Prime Radiant", "SUBAGENT-STOP", "EXTREMELY_IMPORTANT", "SUPERPOWERS_DISABLE_TELEMETRY", ".superpowers/sdd", "run-hook.cmd", "session-start"]
metadata:
  type: agent-skill
  repo: obra/superpowers
  homepage: https://github.com/obra/superpowers
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 플러그인, 서브에이전트, 플랜 리뷰]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-superpowers, 2026-12-01-thinkrail, 2026-12-04-skillspector, 2026-12-04-vitest, 2026-12-09-anneal]
  goals: [dev-workflow]
  use_when: "요구가 흐린 기능을 코드 전에 질문·설계 문서·계획·실패하는 테스트 순서로 진행시키고 싶을 때(과제 1에서 코드 전에 세 번 멈추고 `node:test` 9개를 먼저 씀). 버그를 고칠 때 실패를 먼저 확인한 회귀 테스트를 남기고 싶을 때."
  avoid_when: "요청이 분명한 작은 수정(같은 날짜 필터에 시간 23.6배인데 동작은 기준선과 같았음, 이때는 karpathy-skills나 ponytail). git·워크트리를 못 쓰거나 테스트 러너 없는 FE에서 의존성을 늘리기 싫을 때(화면 테스트에 vitest·jsdom이 붙음)."
  install_risk: medium
  cost: "스킬 설치 2.3초(604KB), 과제 1 673.7초·도구 35·132,924토큰(+리뷰어 87,969) 대 기준선 28.6초·4·49,014, 디버깅 135.7초 대 53.0초(각 1회)"
  evidence: one-run
---

## Current picture

- Superpowers는 스킬 15개(SKILL.md 합 143,103바이트)와 에이전트별 부트스트랩으로 된 개발 방법론이다. v7.0.2, 커밋 22f0b46(2026-11-03), MIT, 별 332,245개(2026-12-04). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 기본 흐름: `brainstorming` → `using-git-worktrees` → `writing-plans` → `subagent-driven-development` 또는 `executing-plans` → `test-driven-development` → `requesting-code-review` → `finishing-a-development-branch`. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 부트스트랩은 `using-superpowers` SKILL.md(3,192바이트)를 `<EXTREMELY_IMPORTANT>`로 감싸 세션마다 넣는 것이고, "스킬이 1%라도 맞으면 반드시 불러라"를 담는다. Claude Code 훅 출력은 3,417바이트 컨텍스트였고 파일을 하나도 쓰지 않았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 공통 실험대 과제 1(주문일 기간 필터)을 같은 모델(Claude Opus 5.5) 하위 세션에 훅 출력과 스킬 목록을 붙여 시켰다(흉내, 1회). 세션은 질문 1번 → 동작 확인 → 설계 54줄·계획 87줄 → 진행 방식 질문 뒤 구현했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 기준선(스킬 없음) 대비: 작업 시간 28.6초 → 673.7초, 도구 호출 4 → 35(+리뷰어 12), 보고 토큰 49,014 → 132,924(+리뷰어 87,969), 제품 코드 추가 11줄 → 42줄, 테스트 0 → `node:test` 9개(55줄), 새 의존성 0 → 0. headless 날짜 시나리오 7줄은 같았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 화면 차이는 브레인스토밍 중 세션이 "제 제안"이라고 표시해 넣자고 한 '기간 지우기' 버튼 하나였다(개발자 역할이 승인). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 일부러 넣은 취소 버그(필터된 목록의 순번으로 전체 목록을 취소)는 스킬 없는 세션과 Superpowers 세션 모두 원인을 찾았다. Superpowers 쪽만 [[vitest]]+jsdom 회귀 테스트를 남겼고 실패를 먼저 확인했다. 시간 53.0초 대 135.7초. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 주의(low~medium): 비주얼 컴패니언 화면은 기본으로 `https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2`를 불러와 사용 버전을 알린다. `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`로 끈다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Bootstrap per harness, How to run, Task 1 comparison, Debugging comparison, Visual companion, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 과정을 늘리는 쪽이다: 같은 과제 1에서 질문 → 설계 54줄 → 계획 87줄 → 테스트 9개 먼저 순서로 갔고, headless 7줄은 기준선과 같았으며 화면 차이는 승인받은 '기간 지우기' 버튼 하나였다(1회). 같은 자리의 [[addyosmani-agent-skills]] `/spec`(380.9초, SPEC.md와 테스트 13개)·[[claude-plugins-official]] `/feature-dev`(342.6초, 문서 없이 대화 안)보다 시간·토큰이 가장 컸다(재는 방식은 조금씩 다름). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) 작은 일에는 비싸다: 작업 시간 28.6 → 673.7초(23.6배), 도구 4 → 35(+리뷰어 12), 보고 토큰 2.7배(리뷰어 포함 4배 이상). 요청이 분명하면 덜 짜게 하는 [[karpathy-skills]](과제 1+2 추가 50줄)·[[ponytail]](33줄)이 기준선(63줄)과 같은 선택을 더 적은 코드로 했다(1회). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (판정) 버그 수정에서는 결과물이 달랐다: 같은 심은 버그를 스킬 없는 세션도 찾았지만(53.0초) Superpowers만 실패를 먼저 확인한 회귀 테스트(62줄)를 남겼고, 그 테스트는 버그 코드에서 실패하고 양쪽 수정에서 통과했다(135.7초, 1회). 대가로 vitest·jsdom이 새로 들어갔다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) 한계: 최종 리뷰어(opus, 255.7초·87,969토큰)의 브라우저 동작 지적은 절반만 재현됐고, 리뷰 뒤 수정은 실패 테스트 없이 들어갔다. 비교는 부트스트랩 훅 출력을 붙인 흉내였으니 skills CLI로 스킬만 깔면(부트스트랩 빠짐) 같은 절차가 걸린다고 보기 어렵다(추정). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) install_risk medium: 기본 경로는 프로젝트 안에서 끝난다(SessionStart 훅은 파일 쓰기·네트워크 없음, 직접 확인; 계획 원장은 프로젝트 `.superpowers/`). medium은 묻고 나서 하는 두 동작 때문이다: 비주얼 컴패니언은 켜면 버전 붙은 로고를 받아 사용을 알리고(`SUPERPOWERS_DISABLE_TELEMETRY`·`DISABLE_TELEMETRY`로 끄면 바깥 요청 0건, [[cautions-low-2]] 344번), `diagnosing-superpowers`는 세션 기록 보고서를 `~/.superpowers/`에 쓰고 승인하면 공개 이슈를 연다(문서 기준, [[cautions-low-2]] 345번). 계획 실행 중 묻지 않고 Ruling으로 진행하는 것은 끝난 뒤 원장을 읽는다([[cautions-low-2]] 348번). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## What it is

- 스킬 15개: brainstorming, diagnosing-superpowers, dispatching-parallel-agents, executing-plans, finishing-a-development-branch, receiving-code-review, requesting-code-review, subagent-driven-development, systematic-debugging, test-driven-development, using-git-worktrees, using-superpowers, verification-before-completion, writing-plans, writing-skills. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 큰 SKILL.md: subagent-driven-development 19,740바이트, executing-plans 18,364, writing-skills 16,738, brainstorming 15,190. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 철칙 문장: TDD `NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST`, systematic-debugging `NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST`, verification-before-completion `NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE`, brainstorming `<HARD-GATE>` 설계 문서 승인 전에는 아무것도 만들지 않는다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 스킬마다 Red Flags·Common Rationalizations 표로 절차를 건너뛰려는 핑계와 반박을 적어 둔다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- brainstorming 산출물 위치: `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`. writing-plans: `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`. 계획 머리에는 Global Constraints와 Review Focus(스펙이 말하지 않지만 사람을 물 만한 입력 5가지와 그 테스트)가 들어간다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- executing-plans/SDD는 막히면 멈추지 말고 `Ruling: <결정> — <이유> — <틀리면 비용>`을 원장(`.superpowers/sdd/<plan>/progress.md`)에 적으라고 한다. 멈추는 경우는 되돌릴 수 없는 작업, 보안, 작업 폴더 밖 부작용, 완전히 망가진 계획 넷뿐이다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- SDD 모델 선택: 기계적 구현은 싼 모델, 마지막 전체 리뷰는 가장 강한 모델, 하위 에이전트를 띄울 때 모델을 항상 명시. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- finishing-a-development-branch는 merge / PR / 그대로 두기 메뉴를 내고, 버리기는 사용자가 `discard`를 직접 칠 때만 한다(문서 확인). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- README는 새 스킬 기여를 대체로 받지 않는다고 한다. 레포 `AGENTS.md`는 사용자 지침이 아니라 PR을 보내려는 AI 에이전트용 기여 규칙으로, "PR 거절률 94%"를 들며 모델·하네스 공개와 사람이 쓴 요약을 요구한다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Bootstrap per harness

- 셸 훅: Claude Code(`hooks/hooks.json`, SessionStart matcher `startup|clear|compact`), Cursor(`hooks/hooks-cursor.json`), Copilot CLI. 같은 `hooks/session-start`가 `CURSOR_PLUGIN_ROOT`면 `additional_context`, Claude Code면 `hookSpecificOutput.additionalContext`, `COPILOT_CLI=1`이면 `additionalContext`로 출력한다(직접 확인). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 플러그인 코드: OpenCode(`.opencode/plugins/superpowers.js`), Pi(`.pi/extensions/superpowers.ts`), Hermes(`.hermes-plugin/__init__.py`). OpenCode는 parentID가 있는 하위 세션에 부트스트랩을 넣지 않는다(`<SUBAGENT-STOP>`은 모델 준수에 기대 믿을 수 없다는 주석). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 지침 파일: Gemini CLI는 `gemini-extension.json`의 `contextFileName`이 `GEMINI.md`를 가리키고, 그 파일이 `@./skills/using-superpowers/SKILL.md`를 포함한다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Antigravity는 설치된 `using-superpowers` 설명이 대화 시작 때 읽히는 데 기대고, Kimi Code는 매니페스트 `sessionStart.skill: using-superpowers`를 쓴다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Codex: `.codex-plugin/plugin.json`에 `"hooks": {}`를 명시해 `hooks/hooks.json` 자동 탐색을 막는다. 릴리스 노트에 따르면 Codex는 스킬을 스스로 잘 불러 훅이 UX를 나쁘게 했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- README 설치 안내 16곳: Claude Code, Antigravity, Codex 앱, Codex CLI, Cursor, Devin CLI, Factory Droid, Gemini CLI, GitHub Copilot CLI, Grok Build CLI, Kimi Code, OpenCode, Pi, Qwen Code, Hermes Agent, Muse. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 스킬 본문은 도구 이름 대신 동작으로 쓰고, 도구 이름 대응표는 `skills/using-superpowers/references/<harness>-tools.md`나 부트스트랩에 둔다(`docs/porting-to-a-new-harness.md`). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## How to run

- 예제 프로젝트에 스킬만 프로젝트 범위로 설치: 2.3초, `.claude/skills/`에 파일 80개(604KB), 클론과 동일, 실행 권한 10개 유지. skills CLI는 훅을 넣지 않아 부트스트랩이 빠진다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

```
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y < /dev/null
```

- SessionStart 훅을 가짜 HOME에서 실행: bash 5.3, bash 3.2, zsh, sh 모두 0.011~0.023초, 3,616바이트 JSON, 가짜 HOME·프로젝트에 새 파일 없음. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

```
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i PATH="$PATH" HOME=$W/home \
    CLAUDE_CONFIG_DIR=$W/home/.claude CLAUDE_PROJECT_DIR=$PWD CLAUDE_PLUGIN_ROOT=$R \
    bash -c '"$CLAUDE_PLUGIN_ROOT/hooks/run-hook.cmd" session-start'
```

- `run-hook.cmd`는 셔뱅 없는 Windows 배치·셸 겸용 파일이라, 셸 없이 `env -i … run-hook.cmd`로 바로 실행하면 끝나지 않고 CPU를 붙잡았다. Claude Code는 bash로 실행하므로 실사용과는 무관하다. 손으로 재현할 때는 `bash -c`로 감싼다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Claude Code 플러그인 설치 명령(실행하지 않음): `/plugin install superpowers@claude-plugins-official`. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Task 1 comparison

- 방법: 공통 세션 규칙 + 훅 출력("세션 컨텍스트") + 스킬 이름·설명 목록 + "맞는 스킬은 SKILL.md를 읽고 따른다, Skill 도구 = 그 파일 읽기" + "물어봐도 된다" 줄 + task1 문장. 기준선은 공통 baseline(같은 모델, 스킬 없음, "물어봐도 된다" 줄 없음). 실제 Claude Code 런타임이 아니라 흉내다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 턴 1(52.1초): brainstorming을 읽고 요청을 되돌려 말하고, 사내 `Input`이 `type="date"`를 받는다는 점을 덧붙이고, "관리자가 이 필터로 주로 무엇을 하려는지" 하나를 물으며 "바로 만들기 원하면 말해 달라"를 붙였다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 턴 2(42.4초): 글자 스케치, 동작 목록, "하지 않는 것"(빠른 선택 버튼, 기간 기억)을 정리하고 '기간 지우기' 버튼을 제안으로 표시했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 턴 3(87.6초): 설계 문서와 계획을 쓰고, 테스트 때문에 파일이 늘어난다는 점을 먼저 밝히고, subagent-driven vs inline 중 inline(executing-plans)을 권했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 턴 4(491.6초, 도구 26회): `node:test` 9개를 먼저 써서 `ERR_MODULE_NOT_FOUND`로 실패를 확인하고 `src/orderFilter.js`를 구현해 9/9 통과, 화면 연결, 최종 리뷰어(model `opus`, 255.7초, 도구 12회, Critical 0·Important 0·Minor 6, "Ready to merge? Yes") 뒤 Minor 1건을 Important로 올려 고쳤다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- git 금지 세션 규칙은 원장에 Ruling으로 처리했다: 워크트리·커밋 없이 작업, git을 쓰는 `task-start`/`task-done`/`review-package` 대신 baseline 복사본과 `diff -ru`. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 리뷰 뒤 수정(날짜 칸에 `key`를 주고 지울 때 바꿔 새로 그림, 비활성 조건 제거)은 DOM 테스트 도구가 없어 실패 테스트 없이 들어갔고, 원장과 답장에 그렇게 적었다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 완료 보고는 바뀐 파일, 설계 변경점, 브라우저 확인 항목 5개, 자기 판정과 틀렸을 때 비용, 미룬 개선 4개를 적고 "아직 아무도 눈으로 보지 않았다"고 밝혔다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Debugging comparison

- 버그: `cancelOrder(index)`가 필터된 `visible`의 순번으로 전체 `orders`를 바꾼다. 제보에 틀린 짐작("빨리 두 번 누르면 그런가")을 넣었다. 스킬 없음 세션과 Superpowers 세션에 같은 제보를 줬다(각 1회). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 두 세션 모두 더블클릭 가설을 버리고 검색 상태의 순번 어긋남을 원인으로 찾았으며, 배송중 주문이 취소될 수 있다고 짚었다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 스킬 없음: node 일회성 스크립트로 재현·확인, `App.jsx` +8/-4(결제완료 상태 검사 추가), 테스트 없음, 53.0초, 도구 7회, 50,093토큰. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Superpowers: systematic-debugging·TDD·writing-good-tests·verification-before-completion을 읽고, `vitest@5.1.2`·`jsdom@31.0.1`을 넣어 탐색용 테스트 3개(검색 없이 / 빠르게 두 번 / 검색 후)를 돌린 뒤 회귀 테스트 하나(`src/App.test.jsx` 62줄)로 정리, 실패 확인 뒤 `App.jsx` +4/-4로 원래 코드와 같게 고쳤다. 135.7초, 도구 19회, 75,233토큰. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 교차 확인: 그 회귀 테스트는 버그 코드에서 실패(ORD-1002가 취소, ORD-1009는 결제완료로 남음)하고, Superpowers 수정과 스킬 없음 세션의 수정 모두에서 통과했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Superpowers 쪽 수정은 상태 검사를 넣지 않고 답장에서 설명만 했다(systematic-debugging의 "하는 김에 고치지 않는다"). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Visual companion

- brainstorming이 화면 시안이 필요할 때 따로 묻고 승낙받으면 띄우는 로컬 서버(`skills/brainstorming/scripts/server.cjs`, 의존성 없음). 기본 127.0.0.1, 무작위 포트(`BRAINSTORM_PORT`로 지정), 64자리 키 없는 요청은 403. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- `--project-dir`을 주면 시안·포트·키를 프로젝트 `.superpowers/brainstorm/`에 남긴다(`.last-token` 권한 600, 재시작해도 같은 키). 브라우저 자동 열기는 `--open`일 때만, 유휴 4시간 뒤 종료. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 직접 띄워 시안 조각을 넣고 headless로 B를 누르자 `state/events`에 `{"type":"click",…,"choice":"b"}`가 남았다. 이번 과제 세션은 브라우저 금지라 제안하지 않았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Observed results

- headless `behave.py` 날짜 시나리오 7줄이 기준선과 같았다(11-10~11-20 3건, 같은 날 1건, 뒤집힌 기간 0건, min/max 속성, 콘솔 오류 없음). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 리뷰어 Minor 1("반쯤 친 날짜는 기간 지우기로 안 비워진다, 반쯤 쳐도 버튼이 꺼진다")을 headless Chromium에서 확인하니 버튼 비활성은 맞았고, 눌러도 조각이 남는다는 부분은 재현되지 않았다(종료일을 채우고 시작일을 반쯤 친 경우 누른 뒤 비워짐). 원인은 확인하지 않았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 빌드 JS: 기준선 222.35 kB(gzip 69.68), Superpowers 222.66 kB(gzip 69.81). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- Superpowers 컨텍스트를 준 하위 세션 두 개 모두 `<SUBAGENT-STOP>` 문장에 걸리지 않고 스킬을 따랐다(세션 규칙이 "이 프로젝트의 코딩 에이전트"로 시작). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Limits and gotchas

- 비싸다: 같은 날짜 필터에 작업 시간 23.6배, 도구 호출 8.8배, 보고 토큰 2.7배(리뷰어 포함 4배 이상). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 요청이 분명한 작은 일에도 질문으로 시작한다(“바로 만들어 달라”로 건너뛸 수 있음). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 워크트리·커밋·BASE..HEAD 리뷰를 전제로 해서 git을 못 쓰면 도우미 스크립트 대신 손으로 흉내 낸다. 릴리스 노트상 도우미는 git 저장소 밖에서 exit 2로 멈춘다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 테스트 도구가 없는 FE 프로젝트에서는 순수 함수만 TDD로 덮였고 화면 연결은 빌드와 브라우저 확인 목록에 맡겼다. 화면 테스트를 원하면 vitest·jsdom 같은 의존성이 붙는다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- skills CLI로만 설치하면 부트스트랩이 빠진다. 포팅 문서는 "부트스트랩이 통합의 전부"라고 한다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- LLM 리뷰의 브라우저 동작 추론은 절반만 맞았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Security and privacy

- 루트 `package.json`에 설치 스크립트·의존성이 없다. SessionStart 훅은 SKILL.md를 bash 내장 `read`로 읽어 JSON으로 출력할 뿐이며 하위 프로세스·네트워크·파일 쓰기가 없다(직접 확인). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 비주얼 컴패니언 텔레메트리: 기본으로 `https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2`를 불러온다(headless에서 바깥 요청을 막고 기록). `DISABLE_TELEMETRY=1`이면 로고 대신 "Prime Radiant Superpowers v7.0.2" 글자가 나오고 바깥 요청 0건. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 계획 실행 도우미는 프로젝트 `.superpowers/sdd/<plan>/`에 작업 요약·원장·리뷰 묶음을 쓰고 `*` 한 줄 `.gitignore`로 커밋에서 뺀다. `git clean -fdx`는 이 폴더를 지운다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- `diagnosing-superpowers`는 세션 기록을 읽어 `~/.superpowers/diagnosing-superpowers/<session-id>/`에 쓰고, 사용자가 정확한 문구를 승인하면 `gh issue create --repo obra/superpowers`로 이슈를 연다(문서 확인, 실행 안 함). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 계획 실행 중에는 사람에게 묻지 않고 Ruling으로 진행하도록 쓰여 있다(멈추는 경우는 되돌릴 수 없는 작업, 보안, 폴더 밖 부작용, 망가진 계획 넷). 스킬은 에이전트 권한 그대로 돈다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Use cases

- 요구가 흐린 화면 요청을 맡기기 전에 brainstorming만 돌려 용도·범위·하지 않을 것을 짧은 설계로 남긴다(해 봄). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 버그 제보에 systematic-debugging으로 원인만 고치고 실패를 확인한 회귀 테스트를 받는다(해 봄). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (아이디어) 레거시 화면 이관을 brainstorming(as-is 동작을 설계로) → writing-plans(화면 단위 작업, Review Focus) → subagent-driven-development로 쪼갠다. 큰 이관에서 비용은 확인하지 않았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (아이디어) verification-before-completion 한 장만 `AGENTS.md`에 넣어 완료 보고를 확인한 것/못 한 것으로 나누게 한다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (아이디어) writing-skills의 RED-GREEN(스킬 없이 어기는 모습을 먼저 보고 문장을 쓴다) 방식을 팀 스킬 평가에 빌린다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Related

- [[ponytail]]: 같은 실험대에서 반대 방향(코드 감소). 같은 SessionStart 주입이지만 Ponytail 훅은 홈 폴더에 상태를 쓰고 코드베이스 지도를 만든다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[plannotator]]: 계획을 훅으로 막고 사람이 브라우저에서 주석. [[elephant-goldfish-model]]: 맥락 없는 리뷰어가 명세 검토. Superpowers는 대화·문서 승인·맥락 없는 리뷰어로 같은 자리를 채운다([[spec-driven-development]]). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[ecc]]: 수백 개 스킬을 까는 묶음과 달리 스킬 15개. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[thinkrail]]은 색인할 때 `.superpowers` 폴더를 건너뛴다(Superpowers 계획 파일도 비슷한 frontmatter를 달아서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[agent-skills]], [[claude-code]], [[codex]], [[code-review]], [[llm-evals]]. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[anneal]] — verification-before-completion이 "끝났다고 말하기 전에 증거를 보라"를 스킬 문장으로 요구한다면, Anneal은 증명을 찾는 쪽(사람·tactic·AI)을 믿지 않고 Lean 커널 재검사와 영수증으로 확인을 강제한다. Anneal의 `spec-authoring`·`proof-scaling` 스킬은 명세를 약하게 바꿔 통과시키지 말라고 한다. (아이디어) 둘을 묶어 AI 코드 리뷰를 명세·가정부터 보게 하기([[formal-verification]]). [source: 2026-12-09-anneal | as-of: 2026-12-09]
- [[skillspector]] — 스캐너만 잡은 항목: 시안 서버가 `nohup`·`disown`으로 셸보다 오래 남는다(소유 PID 감시, 기본 4시간 유휴 종료, 문서에 적힌 동작). `writing-skills`는 "Write skill" 문구로 100점 DO_NOT_INSTALL이 나온 오탐이다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- [[vitest]] — 디버깅 비교에서 회귀 테스트에 붙은 테스트 러너. 스킬 없는 세션도 "Vitest로" 요청만으로 정확한 버전을 넣고 빨간 테스트를 버그로 보고했다(1회). [source: 2026-12-04-vitest | as-of: 2026-12-04]
