---
name: mattpocock-skills
description: Matt Pocock(TypeScript 교육자)의 에이전트 스킬 묶음 "Skills for Real Engineers"(mattpocock/skills). grilling(계획 캐묻기), to-spec·to-tickets, tdd, diagnosing-bugs, code-review, setup-matt-pocock-skills, git-guardrails-claude-code 등 40개. 어떤 스킬이 모델·사람 중 누가 부르는지, FE 예제에서 버그 진단·grill-me·스펙/티켓·git 가드레일 훅을 돌린 결과와 주의점을 볼 때 읽는다.
aliases: ["mattpocock/skills", "Matt Pocock skills", "매트 포콕 스킬", "Skills for Real Engineers", "mattpocock-skills@claude-plugins-official", "grill-me", "/grill-me", "grilling", "grill-with-docs", "to-spec", "/to-spec", "to-tickets", "/to-tickets", "tdd 스킬", "diagnosing-bugs", "setup-matt-pocock-skills", "/setup-matt-pocock-skills", "git-guardrails-claude-code", "block-dangerous-git.sh", "ask-matt", "implement-spec", "wayfinder"]
metadata:
  type: agent-skill
  repo: mattpocock/skills
  homepage: https://skills.sh/mattpocock/skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 플랜 리뷰, Git]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-mattpocock-skills]
  goals: [dev-workflow, code-review]
  use_when: "구현 전에 `/grill-me` → `/to-spec` → `/to-tickets`를 사람이 불러 질문·스펙·티켓을 받고 싶을 때(일괄 취소 한 줄에 질문 24개, 스펙 144줄, 티켓 4개). 환경에 따라 재현이 갈리는 버그 신고를 `diagnosing-bugs`로 회귀 테스트까지 고치고 싶을 때."
  avoid_when: "스킬을 깔아 두기만 해도 기능 과제가 바뀌길 기대하거나(과제 1에서 스킬 0개를 읽음, 늘 켜는 규칙은 karpathy-skills CLAUDE.md나 ponytail) 위험 명령을 확실히 막아야 할 때(git 가드는 다른 철자 10개 중 8개 통과, 권한 deny 규칙을 쓴다). (문서 기준) 남의 레포 클론에서 GitHub 트래커를 고를 때."
  install_risk: medium
  cost: "skills CLI 설치 1.5초(27개, 436KB), 과제 1 44.1초·52,099토큰 대 기준선 28.6초·49,014, grill-me→to-spec→to-tickets 약 794초, diagnosing-bugs 68.4초(각 1회)"
  evidence: one-run
---

## Current picture

- mattpocock/skills는 Matt Pocock이 매일 쓴다는 에이전트 스킬 40개(engineering 20, productivity 7, misc 4, in-progress 9) 레포다. v1.3.2, 커밋 58af1d7, MIT, 별 338,602개(2026-12-04). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- Claude Code 플러그인(`.claude-plugin/plugin.json`)에는 승격된 27개만 들어간다. 그중 16개는 `disable-model-invocation: true`인 user-invoked(사람이 `/이름`으로만 부름), 11개는 model-invoked다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 플러그인에 훅이 없고, 레포에 설치 스크립트·텔레메트리가 없다. 스킬 안 실행 파일은 셸 템플릿 등 4개(15,033바이트)다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 예제(React 주문 화면)에 skills CLI로 27개를 프로젝트 범위 설치(1.5초)하고, 같은 모델 하위 세션에 model-invoked 11개의 이름·설명만 주는 방식으로 흉내 냈다. 실제 Claude Code 런타임은 아니다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 공통 과제 task1(주문일 기간 필터)에서는 어떤 스킬도 읽지 않았고(`SKILLS-USED: none`), 결과는 스킬 없는 기준선과 거의 같았다(추가 줄 15 대 11, headless 날짜 필터 7항목 동일). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 시간대 버그 신고 문장만 준 세션은 스스로 `diagnosing-bugs`를 골라, 재현 스크립트(KST 빨강·UTC 초록) → 변환 함수로 최소화 → TZ 고정 `node --test` 회귀 테스트(수정 전 0/4) → `T00:00:00Z` 수정(4/4)으로 고쳤다. 가설 단계는 건너뛰었다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 한 세션에서 `/setup-matt-pocock-skills`(로컬 마크다운 트래커) → `/grill-me`(3라운드 질문 24개) → `/to-spec`(seam 1개 확인 뒤 스펙 144줄, 사용자 스토리 32개) → `/to-tickets`(쪼갠 안 확인 뒤 티켓 4개)를 돌렸다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 주의(medium): `git-guardrails-claude-code` 훅은 문자열 포함 검사라 `git -C . push`, `git clean -xdf`, `git checkout -- .`을 통과시키고, 커밋 메시지 속 "git push"는 막으며, `jq`가 없으면 통과(fail-open)한다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 주의(medium): GitHub·GitLab 트래커를 고르면 `to-spec`·`to-tickets`·`triage`가 `gh issue create`·`gh label create`로 실제 저장소에 쓴다. 남의 레포 클론에서 돌린 에이전트가 `mattpocock/skills`에 이슈를 올린 일(#541~#550)이 CHANGELOG 1.3.2에 있다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Invocation model, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 사람이 부르는 계획 절차로 쓸 때 효과가 컸다: 일괄 취소 한 줄 요청에 `/grill-me`가 질문 24개(3라운드, 레거시 기준 여부·검색으로 숨은 선택분 등)를 묻고 `/to-spec` 144줄, 막는 관계가 적힌 `/to-tickets` 4개까지 냈다(약 794초, 1회). 구현 전에 묻게 하는 쪽에서 [[superpowers]]는 질문 뒤 설계·계획 문서로 갔고 [[karpathy-skills]]는 질문 0회였다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) 깔아 두기만 해서는 바뀌지 않는다: 과제 1에서 model-invoked 11개 중 아무것도 읽지 않아 추가 줄 15 대 기준선 11, headless 7항목이 같았다(1회). 설명이 넓은 [[addyosmani-agent-skills]]는 같은 조건에서 스스로 스킬을 골라 52줄이 됐다. TDD를 원하면 요청에 쓰거나 `/tdd`를 직접 부른다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) 버그 신고 문장에는 `diagnosing-bugs`가 첫 호출로 읽혀, KST 재현 → TZ 고정 `node --test` 회귀 테스트(수정 전 0/4, 후 4/4)로 68.4초에 고치고 신고하지 않은 경계 버그도 찾았다(1회, 가설·계측 단계는 건너뜀). 다른 심은 버그를 고친 [[superpowers]] systematic-debugging(135.7초)은 vitest·jsdom을 새로 넣었고, 이쪽은 새 의존성 없이 끝냈다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) 같은 diff 리뷰 셋 가운데 가장 쌌다: `code-review` 스킬은 [[gstack]] 글의 비교 세션이 스스로 불러 12줄 diff에 112.9초·59,088토큰으로 막을 문제 없음을 냈고, [[gstack]] `/review`(605.1초·188,612)·[[claude-plugins-official]] review-pr(221.0초·65,451)과 결론이 같았다(1회, 의도한 실행이 아님). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) git 가드레일 훅은 실수 방지용이다: 같은 명령 32개에 막기 7·허용 25로 [[gstack]] 가드(허용 12·묻기 15·막기 5)보다 좁고, [[claude-plugins-official]] hookify 예제 규칙(deny 8)처럼 문자열 일치라 자체 샘플에서 다른 철자 10개 중 8개가 통과했으며 `jq`가 없으면 아무것도 막지 않는다. `misc/`(동결) 버킷이라 플러그인에도 없다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) install_risk medium: 플러그인에 훅·설치 스크립트·텔레메트리가 없어 기본 경로는 프로젝트 안에서 끝나지만, setup에서 GitHub·GitLab 트래커를 고르면 `to-spec`·`to-tickets`가 `gh issue create`로 실제 저장소에 쓴다(남의 레포에 올라간 사례, 코드·CHANGELOG 기준, [[cautions-medium-2]] 133번). 로컬 마크다운 트래커(`.scratch/`)를 고르면 이 경로가 없다. git 가드 fail-open은 [[cautions-medium-2]] 135번, 메인테이너용 `link-skills.sh`는 [[cautions-low-2]] 350번(설치기 아님), 하위 세션의 프로젝트 밖 쓰기는 [[cautions-low-2]] 354번이다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## What it is

- 버킷: `engineering/`·`productivity/`(승격, 플러그인에 포함), `misc/`(동결, 이슈 모두 닫음), `in-progress/`(베타, 플러그인 제외), `deprecated/`(비어 있음). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- SKILL.md 40개 합계 182,327바이트. 가장 큰 것은 `ask-matt` 12,594바이트, 가장 작은 것은 `grill-me` 157바이트(본문 `Call the Skill tool with "grilling".` 한 줄)다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 라우터 `ask-matt`의 주 흐름: `/grill-with-docs`(또는 `/grill-me`) → `/to-spec` → `/to-tickets` → `/implement`(안에서 `tdd` → `code-review`) → `/retro`. 버그는 `diagnosing-bugs`, 고칠 자리가 없으면 `/improve-codebase-architecture`. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `grilling`: 결정 트리의 frontier 질문을 한 라운드에 번호·추천 답과 함께 모두 묻고, "yes"가 추천 답을 받아들이게 쓴다. 사실은 fresh context 하위 에이전트로 찾고 결정만 묻는다. 사용자가 확인하기 전에는 행동하지 않는다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `tdd`: "No test is written at an unconfirmed seam." seam을 먼저 사용자에게 확인받고 테스트 하나 → 최소 구현 하나(수직 슬라이스). 리팩터링은 루프에서 빼 `code-review`로 넘겼다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `diagnosing-bugs`: 6단계(피드백 루프 → 재현·최소화 → 가설 3~5개 → 계측 → 수정+회귀 테스트 → 정리). 빨갛게 되는 명령을 실제로 돌려 보기 전에는 가설을 세우지 않게 한다. 디버그 로그는 `[DEBUG-a4f2]` 같은 접두사로 달고 grep으로 지운다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `code-review`: 고정점 이후 diff를 Standards(레포 규칙 + Fowler 냄새 12개)와 Spec(원래 이슈) 두 하위 에이전트로 나눠 보고, 결과를 합치거나 재순위하지 않는다. 이번에 돌리지 않았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `setup-matt-pocock-skills`: 레포마다 한 번, 이슈 트래커(GitHub, GitLab, 로컬 마크다운 `.scratch/<feature>/`, 기타)·트리아지 라벨·도메인 문서 위치를 물어 `CLAUDE.md`/`AGENTS.md`의 `## Agent skills` 블록과 `docs/agents/*.md`에 적는다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 설치: Claude Code `claude plugin install mattpocock-skills@claude-plugins-official`, Codex·Copilot은 자체 마켓플레이스, 그 밖은 `npx skills@latest add mattpocock/skills`. 플러그인과 skills.sh를 둘 다 깔면 스킬이 두 번 보인다(문서에 따르면). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Invocation model

- user-invoked 스킬은 `disable-model-invocation: true`(Claude Code)와 `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`(Codex)를 함께 쓴다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- user-invoked 스킬은 model-invoked 스킬을 Skill 도구로 부를 수 있지만 다른 user-invoked 스킬은 부를 수 없다. 그래서 `grill-me`, `grill-with-docs`는 `grilling`(·`domain-modeling`)을 부르는 입구다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 승격된 model-invoked 11개: `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grilling`, `pr`, `prototype`, `research`, `tdd`, `wizard`, `writing-for-agents`. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- skills CLI `--list`는 플러그인 27개를 "Mattpocock Skills", 나머지 13개를 "General"로 묶어 보여 준다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 설치: `env -i PATH="$PATH" HOME=$W/home ... DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add mattpocock/skills --agent claude-code --skill <이름들> -y < /dev/null`. 결과는 `.claude/skills/` 27개(436KB)와 `skills-lock.json`, 클론과 바이트 단위로 같았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- zsh에서 `--skill $NAMES`로 넘기면 단어 분리가 안 돼 `SKILLS_NO_MATCHING_SKILLS`가 난다. 이름을 여러 인자로 넘긴다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- git 가드레일(프로젝트 범위): 스크립트를 `.claude/hooks/block-dangerous-git.sh`로 복사·`chmod +x`, `.claude/settings.json`에 `PreToolUse` matcher `Bash`, command `"$CLAUDE_PROJECT_DIR"/.claude/hooks/block-dangerous-git.sh`. 확인: `echo '{"tool_input":{"command":"git push origin main"}}' | <script>` → exit 2. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Observed results

- task1 비교(1회): 기준선 +11/-1, 코드 10줄, 49,014 토큰·도구 4번·28.6초 / 스킬 목록 +15/-1(기간 초기화 버튼과 `.btn:disabled` 추가), 코드 12줄, 52,099 토큰·도구 6번·44.1초. 새 의존성 둘 다 0. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- task1에서 `tdd`를 고르지 않은 이유(추정): 설명이 "사용자가 test-first를 원하거나 red-green-refactor·통합 테스트를 말할 때"이고 예제에 테스트 러너가 없었다. 레포 문서도 "어떤 변경이 루프를 돌 가치가 있는지 정하는 규칙이 없다(#746)"고 적는다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- diagnosing-bugs 세션: 56,881 토큰, 도구 13번, 68.4초. 첫 호출로 SKILL.md를 읽었고, 신고하지 않은 시작일 경계 버그(11-13 선택 시 11-12 섞임)까지 찾았다. 3·4단계(가설·계측)는 이유를 적지 않고 건너뛰었다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- diagnosing-bugs 세션은 재현 스크립트를 프로젝트 밖 하네스 임시 폴더에 써서 세션 규칙을 어겼다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- setup: 개발자 답 4번("local", "yes", "CLAUDE.md로, 초안 그대로")으로 파일 4개 93줄. 트래커 원격이 없어 로컬 마크다운을 추천했고, `domain.md` 예시 ADR 이름을 "주문 앱에서 실제 결정으로 읽힐 수 있다"며 자리표시자로 바꿨다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- grill-me: 질문 전에 Explore 하위 에이전트로 코드 사실을 모았고, 라운드별 7·12·5개 질문(레거시 기준 여부, 검색으로 숨은 선택분, "취소" 문구 중복, jsdom `<dialog>` 지원 등)을 물은 뒤 결정 요약을 확인받았다. 3라운드 Q20에서 `tdd` 스킬로 테스트 먼저 진행할지 물었다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- to-spec은 seam을 화면(`App`) 하나로 제안해 확인받은 뒤 `.scratch/bulk-cancel/spec.md`(144줄, 15.5KB, `Status: ready-for-agent`)를 썼다. 파일 경로·코드는 넣지 않았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- to-tickets는 쪼갠 안을 먼저 보여 주고 확인받은 뒤 `01-test-harness`(선행 없음) → `02-bulk-cancel-with-confirm`(01) → `03-select-all`·`04-clear-selection-on-search`(02) 4개(65줄)를 만들었다. "02만 끝나면 검색 밖 선택분이 취소될 수 있다"고 경고했다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- S3 세션 전체: 개발자 메시지 12번, 도구 호출 12번(Explore 내부 제외), 하위 세션 시간 약 13분, 마지막 컨텍스트 111,632 토큰. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- git 가드레일 샘플 25개: 목록 7/7 차단, 평범한 명령 4/4 통과, 다른 철자 10개 중 8개 통과(`cd .. && git push`, `bash -c "git push"`만 차단), 오탐 후보 4/4 차단(`git checkout .eslintrc.json`, `git restore .gitignore` 포함). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Limits and gotchas

- 스킬 목록을 깔아 두는 것만으로는 기능 과제에서 행동이 바뀌지 않았다. TDD를 원하면 요청에 쓰거나 `/tdd`·`/implement`를 직접 부른다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- grilling은 길다(이번 24문항). 문서는 "40개 질문에 '네'만 하면 결정한 게 없다"고 경고하고, 질문 수 상한 요청은 범위 밖(`.out-of-scope/question-limits.md`)이다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `misc/` 스킬(`git-guardrails-claude-code` 포함)은 동결 상태이고 플러그인에 없다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 하위 세션은 1회씩만 돌렸고 실제 Claude Code Skill 도구가 아니라 목록을 준 흉내다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Security and privacy

- 훅 스크립트 `block-dangerous-git.sh`(507바이트)는 `jq`로 `.tool_input.command`를 꺼내 패턴 9개를 `grep -qE`로 검사하고 걸리면 exit 2. `jq`가 PATH에 없으면 `jq: command not found` 뒤 exit 0(fail-open). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- `scripts/link-skills.sh`(메인테이너용, 설치기 아님)는 `~/.claude/skills`·`~/.agents/skills`에 같은 이름의 일반 폴더가 있으면 `rm -rf` 뒤 심볼릭 링크로 바꾼다. 코드로만 확인했다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- GitHub 트래커 템플릿은 1.3.2부터 "사용자 자신의 저장소에만 올리고 첫 `gh issue create` 전에 대상 저장소를 확인하라"고 지시한다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- skills CLI는 기본으로 skills.sh에 사용 기록을 보낸다. `DISABLE_TELEMETRY=1`·`DO_NOT_TRACK=1`과 가짜 HOME으로 돌렸고 가짜 HOME에는 npx 캐시(9.1MB)만 남았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Use cases

- 시간대·환경에 따라 재현이 갈리는 FE 버그 신고를 `diagnosing-bugs`로 재현 루프 → 회귀 테스트 → 수정까지 가져가기(해 봤다). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- to-be 화면 요구사항을 구현 전에 `/grill-me`로 캐묻기. 세션이 README만 보고 "레거시에 같은 기능이 있었나"를 먼저 물었다([[legacy-modernization]], 해 봤다). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 원격 트래커 없이 `.scratch/<기능>/`에 스펙·티켓을 두고 화면 작업을 막는 관계가 적힌 티켓으로 나누기(티켓 작성까지 해 봤고 구현은 안 함). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- (아이디어) 레거시 화면 동작 메모를 `/grill-with-docs`로 `GLOSSARY.md`·ADR에 남기기. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 프로젝트 `.claude/settings.json`에 git 가드레일 훅을 실수 방지용으로 넣기. 권한 deny 규칙·브랜치 보호를 대신하지 못한다(해 봤다). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]]: 머리말 `disable-model-invocation`, skills CLI 설치 방식([[skills-cli]]). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[ponytail]]: 같은 예제·같은 task1로 비교한 스킬. Ponytail은 SessionStart 훅으로 규칙을 늘 켜 두고, 이 레포는 훅 없이 대부분 사람이 부르는 절차다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[addyosmani-agent-skills]]: 같은 날 같은 실험대. 그쪽은 목록만 준 세션이 task1에서 `frontend-ui-engineering`을 골라 추가 줄 11 → 52가 됐고(그 글 기준), 이쪽은 아무 스킬도 고르지 않았다. 넓은 설명의 model-invoked 스킬 대 좁은 트리거 + user-invoked 절차의 차이로 보인다(추정). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[ecc]]: 수백 개를 한꺼번에 까는 묶음. 이쪽은 27개, 모델에게 보이는 것은 11개. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[spec-driven-development]], [[plannotator]]: 구현 전에 계획·스펙을 사람이 확인하는 같은 자리. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[code-review]], [[llm-evals]], [[claude-code]], [[codex]], [[agents-md]]. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
