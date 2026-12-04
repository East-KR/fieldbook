---
name: gstack
description: Garry Tan(Y Combinator 대표)의 스킬 모음. 스킬 62개(기본 Core-10), `./setup`이 등록하는 Claude Code 훅 3개(위험 명령 가드, 스킬 contract, 타임라인), Bun으로 빌드하는 headless 브라우저 CLI(`browse`)를 함께 깐다. 에이전트에 리뷰·브라우저 QA·위험 명령 가드를 붙이려 하거나, 무엇을 설치·전송하는지 확인할 때 읽는다.
aliases: ["gstack", "Garry's Stack", "garrytan/gstack", "G Stack", "지스택", "/review", "/qa", "/qa-only", "/gstack-ship", "/careful", "/guard", "/freeze", "/unfreeze", "/office-hours", "/autoplan", "/plan-eng-review", "/plan-ceo-review", "/browse", "/design-review", "/retro", "Core-10", "check-careful.sh", "destructive-guard-hook", "destructive_guard", "skill_contracts", "gstack-config", "gstack-skill-load", "gstack-skill-start", "browse daemon", "BROWSE_PORT", "GSTACK_SKIP_ASIDE", "GSTACK_SKIP_COREUTILS"]
metadata:
  type: agent-skill
  repo: garrytan/gstack
  homepage: https://github.com/garrytan/gstack
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 코드 리뷰, E2E 테스트, 에이전트 보안]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-gstack]
  goals: [fe-qa, code-review, agent-safety]
  use_when: "에이전트가 만든 FE 변경을 머지 전에 실제 브라우저로 재현·수정·재확인시키고 싶을 때(`/qa`가 증상 설명 없이 심은 버그 2개를 원인 줄까지 찾아 기준선과 같은 코드로 고침). 위험 명령 가드가 필요하면 `check-careful.sh`만 떼어 쓴다(bash·python3로 동작 확인)."
  avoid_when: "작은 diff 리뷰나 전역 훅·2.2GB 설치를 피하고 싶을 때(12줄에 605.1초·188,612토큰, mattpocock-skills code-review나 claude-plugins-official review-pr이 같은 결론을 더 싸게 냄). (문서 기준) 회사 코드에 기본 설정 그대로 쓸 때(codex_reviews 기본 켜짐이라 Codex가 있으면 코드·diff를 보냄)."
  install_risk: high
  cost: "setup 62.44초·2.2GB, /review 12줄 diff 605.1초·188,612토큰(비교 세션 112.9초·59,088), /qa 첫 답 652.1초·189,778토큰 + 수정 202.3초(각 1회)"
  evidence: one-run
---

## Current picture

- gstack은 Garry Tan(Y Combinator 대표)이 만든 Claude Code·Codex용 스킬 모음이다. v1.107.0.0, 커밋 32cfbdf, MIT, 별 143,386개(2026-12-04), 클론 133MB. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 최상위 스킬 62개 + 루트 라우터 스킬(`gstack`). 기본 설치는 Core-10(`office-hours`, `autoplan`, `plan-ceo-review`, `plan-eng-review`, `review`, `qa`, `gstack-ship`, `careful`, `freeze`, `unfreeze`)과 `gstack-upgrade`이고 나머지는 design·ios·browser·release·ops·dev-tools·gbrain 묶음이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 설치는 `./setup`(6,071줄 bash) 또는 Claude Code 플러그인. skills CLI(`npx skills@1.9.1 add garrytan/gstack --list`)는 라우터 스킬 1개만 찾았다(`Found 1 skill`). 스킬 본문이 `~/.claude/skills/gstack/bin/...` 절대 경로 도구를 부르므로 스킬 폴더만 복사해서는 동작하지 않는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 가짜 HOME에서 `./setup --host claude --no-harness-auto`는 62.44초에 끝났고 2.2GB를 만들었다(gstack 1.1GB, ms-playwright 584MB, Bun 캐시 578MB). `~/.claude/settings.json`에 훅 3개를 등록했다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 위험 명령 가드(`careful/bin/check-careful.sh`)에 샘플 32개를 넣자 허용 12, 묻기 15, 막기 5였다(평균 103ms). 헤드리스 세션(`CLAUDE_CODE_ENTRYPOINT=sdk-cli`)에서는 묻기가 `systemMessage` 경고로 바뀌어 통과하고, 훅 환경에 `bun`이 없으면 래퍼가 아무것도 출력하지 않아 `rm -rf /`도 통과한다(FAIL-OPEN). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/qa`(흉내 하위 세션)는 기준선 diff에 일부러 넣은 버그 2개(종료일 `<`, 건수 `orders.length`)를 원인 줄까지 찾고, 이슈마다 `fix(qa): ISSUE-NNN` 커밋으로 고친 뒤 브라우저로 재확인했다. 고친 코드는 기준선과 같았다(blob `1b13407`). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/review`(흉내 하위 세션)는 기준선 diff(12줄)에 첫 답까지 605.1초·188,612토큰·도구 39회를 쓰고 `Pre-Landing Review: 1 issues (0 critical, 1 informational) — INCOMPLETE`를 냈다. 비교 세션(다른 리뷰 스킬 `code-review`를 스스로 사용)은 112.9초·59,088토큰·도구 8회였고 결론은 같았다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 주의(high): macOS에서 Homebrew가 있고 `timeout`·`gtimeout`이 없으면 setup이 묻지 않고 `brew install coreutils`를 실행한다(안내 한 줄만 찍고 brew 출력은 숨김)(`GSTACK_SKIP_COREUTILS=1`로 끔). 다른 모델 리뷰(`codex_reviews`)와 업데이트 확인(`update_check`)은 기본으로 켜져 있다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Destructive-command guard, Review run, QA run and browse, Network and local state, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 브라우저 QA에 가장 맞다: `/qa`가 머지 전 QA 요청만 받고 심은 버그 2개(종료일 `<`, 건수 `orders.length`)를 원인 줄까지 찾아 이슈별 커밋으로 고쳤고, 고친 코드가 기준선 blob과 같았다(첫 답 652.1초·도구 66, 수정 202.3초, 1회). 버그 신고를 받고 고친 [[mattpocock-skills]] `diagnosing-bugs`(68.4초)·[[superpowers]] 디버깅(135.7초)보다 훨씬 오래 걸렸지만, 증상 설명 없이 찾고 브라우저로 재확인한 것은 이쪽이다(서로 다른 버그). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) 리뷰는 같은 결론에 가장 비쌌다: 같은 12줄 diff에 `/review`는 605.1초·188,612토큰으로 [[mattpocock-skills]] `code-review`(112.9초·59,088)·[[claude-plugins-official]] review-pr(221.0초·65,451)과 결론이 같았다(각 1회). contract 4항목은 모두 남았으니 큰 변경에서 이득이 있는지는 따로 봐야 한다(추정). 리뷰만 필요하면 [[ponytail]] 쪽이 훨씬 싸다는 것이 원문의 판단이다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) 위험 명령 가드는 비교한 셋 가운데 범위가 가장 넓다: 같은 32개에 허용 12·묻기 15·막기 5로 [[mattpocock-skills]] git 가드(막기 7·허용 25)·[[claude-plugins-official]] hookify 예제 규칙(deny 8·allow 24)보다 많은 경우를 보지만, 헤드리스에서는 묻기가 경고로 바뀌어 통과하고 훅 PATH에 `bun`이 없으면 `rm -rf /`도 통과한다([[cautions-medium-2]] 128번). 진짜로 막을 명령은 권한 deny 규칙에 둔다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) install_risk high: README의 `./setup`이 묻지 않고 `~/.claude/settings.json`에 훅 3개를 넣고([[cautions-medium-2]] 130번), macOS에서 Homebrew가 있으면 묻지 않고 `brew install coreutils`를 돌릴 수 있으며(안내 한 줄, brew 출력은 숨김)(코드 기준, [[cautions-medium-2]] 131번), 다른 모델 리뷰 `codex_reviews`가 기본 켜짐이라 Codex가 있으면 리뷰 때 코드·diff를 Codex로 보낸다(설정·문서 기준, [[cautions]] 22번). 낮추는 법: 가짜 HOME에서 먼저 setup, `GSTACK_SKIP_COREUTILS=1`, `gstack-config set codex_reviews disabled`, `GSTACK_SKIP_ASIDE=1`, `gstack-config set update_check false`(스킬 시작마다 GitHub 확인, [[cautions-low-2]] 301번). 사이드바 Bun 프로세스가 무작위 포트에 열리는 것은 [[cautions-low-2]] 311번. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) 한계: 작업 중 설정 질문(learnings 범위, 텔레메트리, 테스트 프레임워크)으로 멈추고, 스킬 시작 안내(블로그 링크, (recommended)가 붙은 텔레메트리 질문)가 에이전트 답에 섞인다. 계획 리뷰(`/plan-*`, `/autoplan`)는 README도 측정된 효과가 없다고 적어 개발 절차 용도로는 근거가 없다(문서 기준). [source: 2026-12-04-gstack | as-of: 2026-12-04]

## What it is

- README 소개: "Ship agent-written code you can trust: review, QA, a destructive-command guard and PRs that carry their own evidence". 코딩 에이전트 안의 작은 엔지니어링 팀(파트너 `/office-hours`, 리뷰어 `/review`, QA `/qa`, 릴리스 `/gstack-ship`)을 표방한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- README의 측정 주장(재측정 안 함): `/gstack-ship` 리뷰 패널이 심은 버그 78.9%(plain 42.2%), 가드가 파괴적 명령 98.1%, `/review` +22.6%p. 각각 홈그라운드 편향, 탐색용 재생, 11월 27일 후속 실험에서 Opus 5.5가 전체 절차를 20번 중 0번 완주 같은 단서가 붙어 있다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 효과가 없던 스킬은 지웠다고 README가 밝힌다: `/investigate`, `/cso`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 문서에 따르면 Core-10만 깔면 세션 시작 때 스킬 설명이 약 2,185토큰이고 62개 전부보다 74% 적다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `bin/`에 bash·Bun TypeScript 도구 파일 216개. setup이 `browse`, `find-browse`, `design`, `pdf`, `gstack-global-discover` 다섯 실행 파일을 `bun build --compile`로 만든다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- SKILL.md는 뼈대이고 단계마다 `sections/*.md`를 읽게 한다. `review/SKILL.md` 10KB(섹션 포함 117KB), `ship` 섹션 포함 343KB. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 스킬 첫머리의 `` !`~/.claude/skills/gstack/bin/gstack-skill-load start --skill "review" --model "claude"` `` 줄은 스킬 로드 때 실행되어 `SKILL_START_PROTO: 1`, `SESSION_KIND`, `TELEMETRY`, `UPDATE_CHECK` 같은 상태 줄과 `GSTACK_INSTRUCTION_BEGIN … GSTACK_INSTRUCTION_END` 지시 블록을 본문에 넣는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/review` contract 4항목: `specialists-dispatched`, `adversarial-pass`("Think like an attacker and a chaos engineer"), `outside-voice`, `review-report`(`Pre-Landing Review` + `Gate edits`). 막기(`CRITICAL`)는 테스트 실패·운영 장애·데이터/비밀값 손실일 때만, 정확한 `path:line`·원문 인용·도달 경로·호출부 확인 4조건을 요구한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/qa`는 "Test → Fix → Verify": 재현 → 회귀 테스트 먼저 → 수정 → 재확인 → `fix(qa): ISSUE-NNN` 커밋, 상한 50건. `/qa-only`는 "NEVER fix anything". `/office-hours`는 코드를 쓰지 않는 HARD GATE, 결과물은 설계 문서나 결정 메모. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- README는 계획 리뷰들(`/plan-*`, `/autoplan`)이 "아직 측정된 효과를 보이지 못했다"고 적는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## How to run

- 공식: `git clone --single-branch --depth 1 https://github.com/garrytan/gstack.git ~/.claude/skills/gstack && cd ~/.claude/skills/gstack && ./setup`. 플러그인: `/plugin marketplace add garrytan/gstack` → `/plugin install gstack@gstack` → `/gstack:gstack-setup`(실행 안 함). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 요구: Bun 1.4.2+(1.3.3 미만이면 거부). `--yes`면 Bun을 github.com 릴리스에서 SHA-256 검증 후 `~/.local/share/gstack-bun/`에 받고 `~/.local/bin`에 링크한다. 셸 설정 파일은 고치지 않는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 이번 실행: Bun은 `npm install --prefix work/gstack/bun-local --ignore-scripts bun@1.4.4`(3.7초, 85MB)로 폴더 안에 받고, `env -i` 래퍼(`sbx`)로 HOME=`work/gstack/home`, PATH에서 `claude`·`codex`·`aside`·`opencode` 제외, `GSTACK_SKIP_ASIDE=1`, `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- setup 출력 요지: `146 packages installed [16.18s]`, Chrome for Testing 158.0.8127.18(190.4MiB)과 headless shell(100.1MiB)을 cdn.playwright.dev에서 다운로드, `linked skills: autoplan careful freeze gstack-upgrade office-hours plan-ceo-review plan-eng-review qa review gstack-ship unfreeze`, `Installed Core pack (10 skills).` [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 등록된 훅: Stop `gstack-timeline-stop`(timeout 5), Stop `gstack-skill-contract`(timeout 10), PreToolUse `gstack-destructive-guard`(matcher `Bash|PowerShell`, timeout 10). 세 훅 모두 bash 껍데기가 `bun`으로 TS를 실행한다. `/plan-tune` 훅 2개는 TTY에서만 묻고 비대화형 실행에서는 등록하지 않았다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 끄기: `./setup --no-destructive-guard`, `--no-skill-contracts`, `--no-timeline-stop-hook`, `--no-browser`, 또는 `gstack-config set destructive_guard off`. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Destructive-command guard

- 본체 `careful/bin/check-careful.sh`(57KB bash). PreToolUse JSON의 `tool_input.command`를 python3(없으면 node)로 파싱하고, 파싱 실패는 ask로 닫힌다. 결정은 `hookSpecificOutput.permissionDecision`(`ask`/`deny`). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 막기(deny): `rm -rf ~/`, `rm -rf /`, `bash -c "rm -rf ~/Documents"`, `git push --force origin main`, `dd if=/dev/zero of=/dev/disk2`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 묻기(ask): `rm -rf src`, `git push -f origin feature/...`, `--force-with-lease`, 원격 브랜치 삭제, `git clean -fdx`, `psql -c "DROP TABLE orders"`, WHERE 없는 `DELETE`, `prisma migrate reset`, `FLUSHALL`, base64→sh, `${IFS}`, `terraform destroy`, `kubectl delete`, `docker system prune`, 변경이 있을 때의 `git reset --hard`·`git checkout --`·`git stash drop`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 허용: `rm -rf node_modules dist`, `/tmp` 아래 삭제, 커밋 메시지 안의 "rm -rf", `echo "DROP TABLE …" > notes.txt`, WHERE 있는 `DELETE`, 세션 폴더 안 `find -delete`, 잃을 작업이 없을 때의 `git reset --hard HEAD~1`, 그리고 검사 범위 밖인 `curl … | bash`, `chmod -R 777 .`, `mv src /tmp/`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 헤드리스: `CLAUDE_CODE_ENTRYPOINT=sdk-cli`면 ask가 `{"systemMessage":"… Allowed without asking: this headless session has nobody to answer."}`로 바뀌고 deny만 유지된다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `bun`이 PATH에 없으면 `destructive-guard-hook: line 10: bun: command not found`, exit 0, 출력 없음 → 허용. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/freeze`: `freeze-state.sh set <dir>` 뒤 `check-freeze.sh`가 경계 밖 Edit을 `[freeze] Blocked: Edit file_path … is outside the freeze boundary`로 막는다. `..`를 풀어 실제 경로로 판단했다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 같은 32개를 [[mattpocock-skills]]의 `git-guardrails-claude-code`(`block-dangerous-git.sh`, grep, exit 2)에 넣으면 git 명령 7개 차단, 25개 허용이었다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Review run

- 방법: 같은 모델(Claude Opus 5.5)의 새 하위 세션에 세션 규칙, 설치된 스킬 13개 설명, `!` 줄을 미리 실행해 끼운 `SKILL.rendered.md`를 주는 흉내(실제 Claude Code 런타임 아님, 훅 미동작). 요청 `/review 머지 전에 이 브랜치(feature/date-filter)의 변경을 리뷰해 주세요.` [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 첫 실행 지시 블록 `lake-intro`가 "Boil the Ocean" 블로그 링크(garryslist.org)를 소개·열기 제안하라고 했고, 하위 세션이 답 첫머리에 옮겨 적었다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 실행: `Dispatching 0 specialists`(12줄이라 생략), 적대적 리뷰 서브에이전트 1개, `Codex not installed; outside coverage unavailable.`, MDN 웹 검색 1회. contract 4항목이 모두 남았다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 결과: `[INFORMATIONAL] (confidence: 7/10, blocking: no) src/App.jsx:18` — 키보드 입력이 min/max를 넘어 뒤집힌 기간이면 무안내 0건, 5자리 연도는 문자열 비교가 뒤집힘. 같은 한계를 기준선 작성 세션이 처음 답에 이미 밝혀 두었다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 중간에 설정 질문 D1(다른 프로젝트 learnings 검색, A 추천)과 D2(수정 여부)로 멈췄다. SendMessage로 보낸 개발자 답은 에이전트 메시지로 표시되어 하위 세션이 설정 답으로 받지 않았다(흉내 방식의 한계). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 예제가 바깥 git 저장소 안에 있어 gstack slug가 바깥 저장소 원격 이름으로 잡혔고, 리뷰 기록이 `~/.gstack/projects/<그 이름>/`에 쌓였다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## QA run and browse

- `browse`(88MB 실행 파일): 첫 호출이 Bun 서버를 띄우고 Playwright로 headless Chromium을 잡는다. `BROWSE_PORT=5253`으로 127.0.0.1에 고정됐고, 첫 호출 1.59초, 이후 `snapshot -i`·`fill`·`text`·`console` 68–97ms. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 페이지 내용은 `--- BEGIN UNTRUSTED EXTERNAL CONTENT (source: …) ---`로 감싼다. 스크린샷은 `Path must be within: /private/tmp, <프로젝트>`. 명령 기록은 `<프로젝트>/.gstack/browse-audit.jsonl`(입력값 `[REDACTED]`). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/qa` 중 브라우저 서버가 사이드바 터미널용 Bun 프로세스를 하나 더 띄워 `BROWSE_PORT`와 무관한 무작위 포트(14374)에 열고 `.gstack/claude-available.json`(`"available": false`)을 남겼다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 브라우저 스킬은 `aside` CLI가 있으면 Aside(로그인된 실제 브라우저)를 먼저 쓴다. `GSTACK_SKIP_ASIDE=1`이면 `NEEDS_ASIDE`로 gstack 브라우저를 쓴다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `/qa` 첫 답(652.1초, 도구 66, 189,778토큰): 계약 9개(C1–C9) 작성, 프로브 13회, 탐색 약 5분 25초. ISSUE-001 High(`src/App.jsx:19` `o.date < toDate`), ISSUE-002 Medium(`src/App.jsx:34` `{orders.length}건`, main 대비 회귀), Low 4건. Health score 92/100. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 질문 3개(D1 텔레메트리, D2 learnings, D3 테스트 프레임워크)로 멈췄다. D3 추천안(A)은 Vitest·@testing-library/react·jsdom에 `TESTING.md`, `CLAUDE.md`의 `## Testing`, `.github/workflows/test.yml`까지 추가. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 답(D3: C, 이번 실행에만 적용) 뒤 202.3초·도구 22회: 커밋 `78749f7 fix(qa): ISSUE-001 — 주문일 종료일을 기간에 포함`, `0609a67 fix(qa): ISSUE-002 — 건수를 필터 결과 행 수로 되돌림`, Health 92→98, Low 4건 보류. `behave.py` 날짜 줄이 기준선(plain)과 같아졌다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- gstack은 QA 결과 요약을 `~/.gstack/projects/`에 쓰게 되어 있다(세션 규칙 때문에 이번에는 보고서 폴더에 둠). [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Network and local state

- 외부 전송마다 해시 체인 영수증을 `~/.gstack/security/egress.jsonl`에 먼저 쓴다. 이번에는 업데이트 확인 3건뿐: github.com(`version-ls-remote`), raw.githubusercontent.com(`version-fetch`), api.github.com(`version-fetch`). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 업데이트 확인은 스킬 시작 때 캐시가 오래되면(최신이면 60분) 다시 한다. `gstack-config set update_check false`로 끈다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 텔레메트리 기본값은 off지만 두 번째 스킬 실행의 `telemetry-prompt` 블록이 "A) Help gstack get better! (recommended)"(고정 기기 ID 포함 community)로 묻게 한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 텔레메트리 off(`gstack-config get telemetry` → `off`)에서도 가드·freeze 훅이 발동할 때마다 `~/.gstack/analytics/skill-usage.jsonl`에 `{"event":"hook_fire","skill":"careful","pattern":"…","repo":"…"}`를 남겼다(18줄). privacy 문서의 "off logs nothing"과 어긋난다. 전송은 없다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 다른 모델 리뷰(`codex_reviews: enabled` 기본): Claude Code 안에서는 Codex, Codex 안에서는 Claude Code로 리뷰 프롬프트와 코드·diff를 사용자 로그인으로 보낸다. `gstack-config set codex_reviews disabled`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 코드상 브라우저 서버의 사이드바 터미널 기능은 페이지 내용 검사용 ML 모델(약 112MB)을 처음 쓸 때 Hugging Face에서 받는다(이번 headless QA에서는 그 경로를 타지 않음). [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Limits and gotchas

- 설치 2.2GB, Bun 필요, 실행 파일 5개 빌드, Chromium 다운로드. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 작은 diff에도 `/review` 절차 비용이 크다: 12줄에 첫 답 605.1초, 188,612토큰(비교 세션 대비 시간 5.4배, 토큰 3.2배). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 스킬 시작 출력의 안내(블로그 링크, "plan → review → ship" 팁, 텔레메트리 질문)가 에이전트 답에 섞인다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 작업 중 설정 질문(learnings 범위, 텔레메트리, 테스트 프레임워크)으로 멈춘다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 공통 예제의 `node_modules` 일부(dist) 누락으로 두 리뷰 세션의 첫 빌드가 실패했다. 어느 세션도 재설치하지 않았고, `/review` 쪽은 기록자가 고친 뒤 다시 빌드해 통과했다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Security and privacy

- (high) setup이 macOS에서 `brew install coreutils`를 묻지 않고 실행할 수 있다(안내 한 줄만 찍고 brew 출력은 숨김)(Homebrew 있고 `timeout`/`gtimeout` 없을 때). `GSTACK_SKIP_COREUTILS=1`. 리눅스에서는 `sudo -n apt-get install fonts-noto-color-emoji` 등을 시도한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (high) setup이 `~/.claude/settings.json`에 훅 3개를 묻지 않고 등록한다(변경 전 `.bak` 백업). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (medium) 가드는 헤드리스에서 ask를 통과시키고, 훅 환경에 Bun이 없으면 전부 통과시킨다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (medium) Codex·Aside가 설치돼 있으면 각각 코드 전송, 로그인된 실제 브라우저 사용이 기본 경로가 된다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (low) 텔레메트리 off에서도 로컬 `skill-usage.jsonl`에 훅 발동 기록(패턴 이름, 저장소 이름)이 남는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Use cases

- 에이전트가 만든 FE 화면을 머지 전에 `/qa`로 브라우저 재현·수정·재확인시키기(해 봄). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (아이디어) 레거시 현대화에서 `/qa-only`로 to-be 화면 조작 증거(체크포인트 JSON, 스크린샷)를 남기기. [[legacy-modernization]] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `check-careful.sh`·freeze 훅만 떼어 쓰기: bash와 python3만으로 동작 확인(해 봄). 프로젝트 `.claude/settings.json`에 거는 설정은 (아이디어). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `browse`를 셸 스크립트용 headless 화면 점검 CLI로 쓰기(해 봄). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (아이디어) 50줄 이상, 상태·권한·데이터 이전이 섞인 변경의 PR 전 `/review`. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Related

- [[ponytail]]: 같은 예제·같은 흉내 방식. 규칙 한 장(3.5KB) 대 절차·훅·브라우저를 함께 주는 gstack. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[mattpocock-skills]]: `git-guardrails-claude-code` 훅과 같은 명령 32개로 비교. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[impeccable]]: gstack 설정 `design_detector: auto`가 설치된 impeccable 엔진을 디자인 리뷰 앞단에 쓴다(설정 주석 기준, 확인 안 함). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[codex]], [[code-review]], [[llm-evals]], [[chrome-devtools-mcp]](다른 에이전트용 브라우저 도구). [source: 2026-12-04-gstack | as-of: 2026-12-04]
