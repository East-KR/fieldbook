---
name: autoresearch
description: uditgoenka/autoresearch(v2.3.01). 카파시 karpathy/autoresearch의 "하나 바꾸고, 재고, 남기거나 되돌리는" 루프를 Claude Code·OpenCode·Codex·pi·Muse용 스킬로 일반화한 것. 명령 14개(`/autoresearch`, `:fix`, `:predict` 등), 훅 9개, 말로 준 목표를 명령 순서로 바꾸는 오케스트레이터(`scripts/orchestrate.sh`), fork-and-flush. FE 지표(번들 크기, tsc·ESLint 오류)로 루프가 꼼수를 쓰는지, 스킬 없이 시킬 때와 무엇이 다른지, 훅이 실제로 무엇을 막는지, README의 토큰 감소 주장이 맞는지 볼 때 읽는다.
aliases: ["autoresearch", "uditgoenka/autoresearch", "Claude Autoresearch", "autoresearch skill", "autoresearch 스킬", "/autoresearch", "/autoresearch:fix", "/autoresearch:predict", "/autoresearch:plan", "/autoresearch:debug", "/autoresearch:ship", "/autoresearch:evals", "/autoresearch:regression", "fork-and-flush", "autoresearch/incumbent", "orchestrate.sh", "privacy-block", "dangerous-cmd-block", "scout-block", "simplify-gate", "stop-notify", "AR_NOTIFY_WEBHOOK", "AR_DISABLE_SCOUT_BLOCK", ".ckignore", "카파시 오토리서치"]
metadata:
  type: agent-skill
  repo: uditgoenka/autoresearch
  homepage: none
  license: MIT
  tags: [AI×FE, 에이전트 스킬, Claude Code, 번들 분석, 에이전트 보안, 토큰]
  status: tried
  last_verified: 2026-12-16
  sources: [2026-12-16-autoresearch]
  goals: [dev-workflow, agent-ops]
  use_when: "번들 gzip 크기, tsc·ESLint 오류 수처럼 같은 코드면 같은 값이 나오는 숫자를 버리는 브랜치에서 반복해 줄이고, 회차마다 커밋·Revert·TSV 기록을 남기고 싶을 때. 의존성을 바꾸기 전에 `:predict --depth shallow`로 깨질 동작 목록을 싸게 뽑을 때."
  avoid_when: "Lighthouse·Web Vitals·빌드 시간처럼 잴 때마다 흔들리는 숫자를 한 번 재서 판정할 때(잡음을 다루지 않음), 함께 쓰는 브랜치에서 돌릴 때(커밋·Revert·worktree 브랜치·태그가 쌓임), 훅을 보안 장치로 믿을 때. 큰 지렛대가 한두 개뿐인 과제는 스킬 없이 시켜도 같은 결과가 더 싸게 나왔다(1회씩)."
  install_risk: medium
  cost: "클래식 루프 Haiku 5.5 2회 102~115초·$0.027~0.032·입력 100만~140만 토큰, Sonnet 5.5 1회(8회+fork) 282초·$1.51·347만 토큰, `:fix` Haiku 106초·$0.026, `:predict` shallow 50초·$0.014, 오케스트레이터 `--dry-run` 24초·$0.008. 프로젝트 설치 `.claude/` 약 276KB(각 1회)"
  evidence: one-run
---

## Current picture

- uditgoenka/autoresearch는 [[karpathy-autoresearch]]의 루프(한 파일 수정 → 5분 학습 → `val_bpb`로 남기거나 되돌리기)를 Scope·Verify·Metric·Direction·Guard 다섯 칸으로 일반화한 에이전트 스킬이다. v2.3.01, master `3b18f5e`, MIT, 별 6,959개, 포크 497개, 저장소 생성 2026-03-13. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 명령 14개(루트 `/autoresearch` + `:plan` `:debug` `:fix` `:security` `:ship` `:scenario` `:predict` `:learn` `:reason` `:probe` `:improve` `:evals` `:regression`), 모두 `disable-model-invocation: true`. 훅 9개는 Claude Code와 pi에만 있다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- React 예제(moment-with-locales + lodash, 172,174 gzip 바이트)에 Iterations 8로 걸자 Haiku 2회는 두 수로 69,001·69,035바이트에서 2회차에 스스로 멈췄고, Sonnet은 8회와 fork 라운드 한 번을 돌아 68,967바이트(2회차 뒤 추가 개선 26바이트)였다. 숨은 테스트 6개는 모두 통과, 기능을 지운 실행 0건(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 같은 과제를 스킬 없이 시킨 Haiku 2회·Sonnet 1회도 같은 두 수로 69,018·69,040·68,993바이트에 닿았다. 입력 토큰은 스킬 쪽이 Haiku 기준 두 배 남짓, Sonnet은 $1.51 대 $0.33(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `/autoresearch:fix`(Haiku)는 심은 오류 10개(tsc 3, ESLint 5, 실패 테스트 2)를 9회·106초에 0으로 만들었고 `any`·`@ts-ignore`·`eslint-disable`·테스트 수정은 없었다(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 가장 중요한 주의점: 비대화형 `scripts/install.sh`(인자 없음)는 묻지 않고 `~/.claude`에 전역 설치하고, 훅은 보안 샌드박스가 아니다(위험 명령 차단은 루프 중에만, 셸 우회 통과). 지표·가드가 통과해도 시험하지 않은 동작(잘못된 날짜 처리)은 여섯 실행 모두에서 바뀌었다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How to run, Observed results, Hooks, Orchestrator and fork-and-flush, Token claim, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 결정적인 FE 숫자에서는 조건부로 쓸 만하다: 번들 gzip 바이트는 같은 코드면 같은 값이라 +2바이트 차이도 판정할 수 있었고, `:fix`는 오류 하나에 커밋 하나로 꼼수 없이 0까지 갔다(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (판정) 큰 지렛대가 한두 개뿐인 과제에서는 스킬이 결과를 바꾸지 않았다: 스킬 있음·없음 모두 moment → `Intl`, lodash → 내장 배열 두 수로 약 69,000바이트였고, 스킬 쪽이 토큰을 더 썼다. 스킬이 더한 것은 형식(같은 모양의 `experiment:` 커밋, Revert, TSV, `handoff.json`)이다(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (판정) README 규칙 4("the optimized metric never certifies behavior preservation") 그대로였다: Guard `npm test`와 숨은 테스트가 통과했지만 루프 결과 6개 모두 잘못된 날짜에서 moment의 "Invalid date" 대신 `RangeError: Invalid time value`를 던진다. `:predict`(50초, $0.014)가 이걸 미리 짚었으니 루프 전에 돌려 Guard 테스트를 늘리는 쪽이 맞다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (판정) 작은 모델에서는 프로토콜이 느슨했다: Haiku는 정한 8회를 채우지 않고 2회에 멈췄고, 검증 전 커밋 순서를 어겼고, 클래식 루프와 `:fix` 모두 TSV 시각 칸을 지어냈다(실행 종료 뒤 시각). Sonnet은 fork 라운드·동작 보존 스냅숏까지 따랐다(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (판정) [[claude-plugins-official]]의 ralph-loop는 판정 없이 같은 프롬프트를 되풀이시키는 Stop 훅이고, autoresearch는 숫자 판정·되돌리기·기본 25회 한도가 있는 루프다. 잡음이 큰 지표라면 MAD 신뢰도를 보여 주는 pi-autoresearch(문서 기준)가 더 맞을 수 있다. 하네스 자체를 다듬는 [[harness2]]와는 대상이 다르다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (판정) install_risk medium: 비대화형 `install.sh` 기본값이 전역 설치(`TOOL="claude"`, `LOCATION="global"`)이고, 프로젝트 설치여도 훅 로그가 `~/.claude/hooks/.logs/`에, 세션 상태가 임시 폴더 `ar-session-*.json`에 쌓이며, 훅 9개가 기본으로 켜진다. 대화형 `--local` 설치와 버리는 브랜치로 낮춘다. 주의점은 [[cautions-medium-2]] 264번, [[cautions-low-2]] 524·525번. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## What it is

- 클래식 루프: 결과 TSV 끝 10~20줄과 `git log -20`을 읽고, Scope 안에서 한 가지를 바꾸고, `experiment:`로 먼저 커밋한 뒤 Verify로 숫자를 재고 Guard를 돌려 keep 또는 `git revert HEAD --no-edit`. TSV 머리에 `# metric_direction`, 결과는 `autoresearch/loop-YYMMDD-HHMM/`에 `handoff.json`과 함께 남는다. 기본 25회, 무한은 `Iterations: unlimited`. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 카파시 원조와의 차이: 원조는 `train.py` 한 파일·5분 학습(`TIME_BUDGET = 300`)·`val_bpb`·`git reset`·`results.tsv`(커밋 안 함)·"LOOP FOREVER"/"NEVER STOP". 스킬판은 Guard 칸을 더하고 Revert 커밋으로 되돌리며 기본 회차 한도를 둔다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- README "8 Critical Rules": 1 Bounded by default, 2 Read before write, 3 One change per iteration, 4 Mechanical search signal, independent acceptance, 5 Automatic rollback, 6 Simplicity wins, 7 Git is memory, 8 When stuck, think harder. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 구조: v2.0.04까지 813줄 `SKILL.md` 하나, v2.1.0(2026-05, 커밋 `1020457`)에서 41줄 라우터 + 명령 파일로 쪼갬, v2.3.01 `SKILL.md`는 130줄(10,214B). 참조 문서 `references/`에 fork-and-flush, orchestrator-routing, behavior-preserving-optimization, predict-personas, reason-judge-protocol, security-checklist. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 지원: Claude Code, OpenCode(`/autoresearch_fix`처럼 밑줄), Codex(`$autoresearch`), pi(확장 이벤트로 훅), Muse. 훅은 Claude Code와 pi에만. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- README 맨 위에 "Sponsored" 토큰 판매 서비스 배너, PayPal 후원 배지, 지은이 투자 이력 소개가 있다. 코드에 그 서비스로 가는 호출은 없었다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## How to run

- 프로젝트에만 설치(이 글에서 쓴 방법): `HOME=<가짜 HOME> bash repos/autoresearch/scripts/install.sh --claude --local` → `.claude/skills/autoresearch`(9파일), `.claude/commands/autoresearch*`(14파일), `.claude/hooks/autoresearch`(15파일), `settings.json`(훅 명령 10개, 절대 경로). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 헤드리스 실행: `claude -p "<프롬프트>" --model haiku --setting-sources project --strict-mcp-config --mcp-config '{"mcpServers":{}}' --no-session-persistence --allowedTools ...`. 빈 실행에서 autoresearch 명령·스킬과 기본 도구만 실렸다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 루프 프롬프트 형식: `/autoresearch` 다음 줄에 `Goal:`, `Scope:`, `Metric:`, `Direction: lower_is_better`, `Verify: npm run --silent size`, `Guard: npm test`, `Iterations: 8`. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 읽기 위주: `/autoresearch:predict Scope: ... Goal: ... --depth shallow --budget 12`, 오케스트레이터는 `/autoresearch <말로 쓴 목표> --dry-run`. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Observed results

- 클래식 루프 Haiku 1차: 172,174 → 94,145(moment → `Intl.DateTimeFormat`) → 69,001(lodash → 내장), 2/8회에서 멈춤, 115초, 40턴, $0.0322, 입력 1,398,911·출력 19,882토큰, 권한 거절 10건(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 클래식 루프 Haiku 2차: 94,174 → 69,035, 2/8회, 102초, $0.0269, 입력 1,003,117토큰. `main.tsx`에서 `App`을 빼고 빈 `div`만 그려 React 크기를 재려던 수정은 권한에서 거절됐다(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 클래식 루프 Sonnet: 8회 모두, keep 3(94,142 → 68,993 → … → 68,967), discard 5(+7, +4, +11, +2, +6), 3회차 뒤 fork 라운드(가지 4개 중 2개 명령 거절, `StrictMode` 제거 가지 68,978은 "개발용 검사를 잃는다"며 미채택, `maximumFractionDigits` 제거 가지 68,972 채택·`cherry-pick`), 282초, $1.5097, 입력 3,473,244토큰(서브에이전트 포함), Agent 호출 5번(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- Sonnet은 `behavior-preserving-optimization.md`대로 임시 특성화 테스트와 작업 폴더 밖 비교 스크립트를 만들었고, 임시 테스트는 `rm` 거절로 커밋되지 않은 채 남았다. 실행 뒤 실험 커밋 9개, Revert 5개, `worktree-agent-*` 브랜치 2개, `autoresearch/incumbent` 태그가 남았다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 스킬 없이(같은 측정·범위·"8번까지"): Haiku 69,018(83초, $0.0138, 입력 470,260), 69,040(109초, $0.0171, 681,044), Sonnet 68,993(66초, $0.3311, 613,824, lodash 먼저 147,467 거침). 셋 다 2번 시도(각 1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `:fix`: Target = tsc 오류 + ESLint 문제 + 실패 테스트 수, Guard `npm run build`, Iterations 12 → 9회에 10 → 0, 6파일 +12 −11, 숨은 테스트 6/6, 106초, 42턴, $0.0256. 판단이 갈린 곳(USD 센트로 금액 함수 수정, 'EUR' → 'KRW', 정렬 키에 `'status'` 추가)을 따로 적었다(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `:predict --depth shallow`: 50초, $0.0143, 발견 8개(CSV 시각은 내보내기 계약, 잘못된 날짜에서 `Intl` 예외, CSV 내보내기 테스트 없음, `_.defaults` 제거 시 `₩NaN` 등). 페르소나를 따로 띄우지 않고 한 문맥에서 돌렸다고 스스로 적음(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 오케스트레이터 `--dry-run`: 24초, $0.008, `optimize-metric` 분류, 직전 predict의 `handoff.json`을 읽어 plan → 특성화 테스트 → 클래식 루프(fork-and-flush) → holdout-verify → evals를 제안하고 목표 감소율·테스트 추가·기준선 빌드 허락 세 가지를 물었다(1회). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Hooks

- 9개: scout-block, privacy-block, dangerous-cmd-block(PreToolUse), iteration-context, dev-rules-reminder, simplify-gate(UserPromptSubmit), subagent-context(SubagentStart), session-init(SessionStart), stop-notify(SessionEnd). 모두 기본 켜짐, `AR_DISABLE_<이름>=1`로 하나씩 끔. `node-hook-runner.sh`가 `env -i`로 HOME·PATH·`AR_*`만 넘긴다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- privacy-block만 늘 켜지고, dangerous-cmd-block·scout-block·simplify-gate는 최근 30분 안의 `/autoresearch` 프롬프트·Skill 호출·`./autoresearch` 아래 TSV 쓰기로 판단한 "루프 중"에만 동작한다. 루프가 아닌 세션에서는 `git push --force`, `rm -rf`도 통과했다(직접 실행). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- privacy-block은 `permissionDecision: "ask"`: `.env`, `.env.local`, `~/.ssh/id_ed25519`, `cat .env`, `grep -r API_KEY .`, `cat .e''nv`에 물음. `src/api.keys.ts`, `docs/secretary.md`도 물음(오탐). `cat .e*v`, `cat $(printf '.%s' env)`, `env`, `printenv`, `Glob **/.env`는 통과, `base64 .env`·`git show HEAD:.env`·파이썬 `open('.env')`는 경고만(직접 실행, 가짜 경로). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- dangerous-cmd-block(루프 중) 막음: `git push --force`/`-f`/`+main`, `git -c … push --force`, `git -C ../x push --force`, `rm -rf`/`-r -f`/`--recursive --force`/`\rm`/`"rm"`, `bash -c 'rm -rf …'`, `find -exec rm -rf`, `git reset --hard`, `git clean -fdx`, `git checkout .`, `git restore .`, `git branch -D`. 통과: `--force-with-lease`(의도), `git push origin :main`, `--mirror`, `find -delete`, `$(which rm) -rf`, `base64 -d | sh`, `shutil.rmtree`, `perl system("rm -rf")`, `git stash clear`, `git update-ref -d`, git 별칭 `reset --hard`(직접 실행). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- scout-block(루프 중) 막음: `node_modules/` 읽기, `ls dist/assets`, `.git/config`, `tail run.log`. 통과: `npm run build`, `node scripts/…`, `Grep` 경로 `build/`(끝 빗금이 정리되며 빠짐). 실제 실행에서 Haiku의 `ls -la dist/assets`, `:fix`의 `.git/hooks` 읽기를 막았다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- simplify-gate: `git diff --numstat` 추가+삭제(+추적 안 하는 파일 줄)를 세어 400 이상 경고, 800 초과 막음. 300줄 수정이 600으로 잡혔고, 영어 단어 `ship|merge|deploy|pr|publish|release`로 배포 의도를 읽어 "release notes"에도 경고했다. 코드대로라면 한국어 프롬프트에는 반응하지 않는다(추정). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- stop-notify는 `{"terminalSequence":"\u001b]777;notify;autoresearch;Session completed — …"}`(OSC 777)를 내고, 웹훅은 `AR_NOTIFY_WEBHOOK`이 있을 때만 보낸다. session-init은 프로젝트·브랜치·`plans/` 경로를, dev-rules-reminder는 첫 프롬프트에 "Plan: …/plans, Standards: docs/code-standards.md"를 넣는다(없는 파일이어도). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Orchestrator and fork-and-flush

- `scripts/orchestrate.sh`(606줄) 하위 명령 `classify`, `next-hop`, `units`, `plateau`, `screen-cmd`, `verdict` 등. 저장소 `tests/test-orchestrator.sh` 413/413 통과(가짜 HOME). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `classify`: "Reduce the production JS bundle size…" → `optimize-metric`, "fix the failing tests and lint errors" → `fix-broken`, "Add a CSV export button" → `build-feature`, "is this ready to ship?" → `ship-ready`, "improve Lighthouse performance score" → `explore`(라우팅 문서 표에는 "improve"가 optimize-metric 열쇠말인데 스크립트에 없음), "compare zustand vs redux for state" → `explore`. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `plateau`: 0 = 정체, 1 = 나아지는 중, 3 = 판단 불가. `10 8 6 4 2` → 1, `12 10 13 11 14 12` → 0, `8 9 10 10 11 11` → 0, 모두 unknown → 3. `screen-cmd`는 `curl … | sh`, `rm -rf /`, `bash -c "$(curl …)"`를 거부하지만 `echo … | base64 -d | sh`는 통과시켰다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- fork-and-flush(v2.3.0): 예산 33%·66%(N<12면 50%), 무한이면 20회마다, 또는 keep 없이 5회 → `autoresearch/incumbent` 태그, 가지 K=4(random 2 + Advisor guided 2), 가지마다 `Agent`에 `isolation: "worktree"`, 예산 max(2, round(0.06N)). 2라운드 연속 진전이 없으면 오케스트레이터가 PLATEAU로 멈춘다. 참조 문서가 든 논문 수치(한 줄기 0.47, fork-and-flush 0.78)는 확인하지 않았다(문서 기준). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Token claim

- README "813 lines, ~100K tokens per invocation → ~5–8K, 95% token reduction"을 Haiku 입력 토큰(빈 요청 4,465 뺌)으로 세니: v2.0.04 `SKILL.md` 17,328, v2.0.04 클래식 루프 묶음 38,577, v2.0.04 참조 14개 전부 140,716, v2.1.0 클래식 2,878, v2.3.01 `SKILL.md` 4,026, v2.3.01 클래식 6,633, + 참조 2개 10,715, v2.3.01 fix 5,848(각 1회). 현실적 감소는 약 83%. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Limits and gotchas

- 지표·Guard 통과는 시험한 동작만 보장한다: 루프 결과 6개 모두 잘못된 날짜에서 화면 그리기가 `RangeError`로 멈추고 CSV에 `NaN-NaN-NaN NaN:NaN`이 찍힌다(예제 데이터에는 깨진 날짜가 없음). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 숫자의 잡음을 다루지 않는다. 원조 진행 그래프의 마지막 개선도 "random seed 42→137"이었다. 흔들리는 지표는 Verify에서 여러 번 재 중앙값을 내야 한다(아이디어). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- `claude -p`처럼 물을 사람이 없는 실행에서 privacy-block의 "ask"는 거절로 끝나고, scout-block이 `dist/` 목록·로그 읽기를 막아 번들 작업이 불편하다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 오케스트레이터 실제 실행은 목표 감소율·테스트 추가·기준선 빌드 허락을 물어 `-p`에서 바로 진행되지 않는다(`--dry-run`만 확인). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Security and privacy

- 비대화형 `install.sh` 인자 없음 → 묻지 않고 Claude Code 전역 설치(170·173번째 줄 `TOOL="claude"`, `LOCATION="global"`), `~/.claude/settings.json`에 훅 9개 병합. 설치·오케스트레이터 스크립트에 네트워크 호출 없음(코드 기준). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 프로젝트(`--local`) 설치여도 훅 로그는 `os.homedir()/.claude/hooks/.logs/<md5(cwd) 앞 12자>/hook-log.jsonl`, 세션 상태는 `os.tmpdir()/ar-session-<해시>.json`(24시간 지난 것은 session-init이 지움)에 쌓인다. 로그에는 훅 이름과 동작(`inject`, `skip`, `block`)이 남고, 통과한 도구 호출은 남지 않았다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- README가 "defense-in-depth guardrails, not a security sandbox"라고 적는다. 위험 명령 차단은 루프 중에만 켜지고 셸 우회가 통과한다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Use cases

- 번들 크기 줄일 후보를 버리는 브랜치에서 훑기(해 봄): 결정적인 숫자라 잘 돌고 TSV·커밋이 기록이 된다. 큰 의존성 두어 개가 전부라면 스킬 없이도 같다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- 쌓인 tsc·ESLint 오류를 0으로(해 봄): `:fix`가 오류 하나에 커밋 하나, 덮기 없음. 타입을 넓히는 수정은 기능 변경이라 리뷰 필요. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (아이디어) 의존성 교체 전 `:predict`로 깨질 동작을 뽑아 Guard 테스트로 넣기. predict까지만 해 봄. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
- (아이디어) Lighthouse 감사 항목을 하나씩 잡기: 지렛대가 많은 일이라 맞을 수 있으나 점수 잡음과 "improve" 분류 문제 때문에 `Metric:`·`Verify:`를 직접 적고 중앙값으로 재야 한다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]

## Related

- [[karpathy-autoresearch]] — 원조(카파시, GPU 학습 루프). 이 노드의 개념 설명 출처.
- [[claude-code]], [[agent-skills]], [[skills-cli]] — 설치·실행 기반.
- [[claude-plugins-official]] — ralph-loop(판정 없는 반복 Stop 훅).
- [[harness2]] — 하네스 자체를 다듬는 연구 프레임워크.
- [[karpathy-skills]] — 이름만 닮은 카파시 X 글 기반 코딩 지침.
- [[pi-coding-agent]] — pi 확장으로 훅을 받는 대상, pi-autoresearch의 실행 기반.
