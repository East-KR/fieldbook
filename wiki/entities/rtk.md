---
name: rtk
description: RTK(Rust Token Killer, rtk-ai/rtk, 실행 파일 rtk). 코딩 에이전트의 `PreToolUse` 훅에서 셸 명령을 `rtk <명령>`으로 바꿔 테스트·빌드·git 출력을 줄여 돌려주는 Rust CLI와 BUSL 파이프라인 엔진·프록시. FE 명령(Vitest, tsc, ESLint, Vite, Playwright, git)에서 무엇이 줄고 무엇이 사라지는지, `rtk gain` 숫자를 믿어도 되는지, 훅이 에이전트 비용을 실제로 줄이는지, 라이선스·Pro 안내·텔레메트리, Headroom·caveman과의 차이를 볼 때 읽는다.
aliases: ["rtk", "RTK", "Rust Token Killer", "rtk-ai/rtk", "rtk-oss", "rtk-proxy", "rtk-engine", "RTK Pro", "rtk hook claude", "rtk init -g", "rtk gain", "rtk recall", "rtk bypass", "rtk:posthook", "rtk:terse", "RTK.md", "토큰 킬러"]
metadata:
  type: tool
  repo: rtk-ai/rtk
  homepage: https://www.rtk-ai.app/
  license: Apache-2.0
  tags: [AI×FE, 토큰, 토큰 비용, Claude Code, 테스트, Rust]
  status: tried
  last_verified: 2026-12-11
  sources: [2026-12-11-rtk]
  goals: [context-cost]
  use_when: "큰 저장소에서 에이전트가 `git status`·`git log`·`ls`·Playwright 출력을 자주 읽을 때. 이 출력들은 원인을 지킨 채 37~80% 줄었다(1회). 로그를 넘기기 전에 `rtk pipeline bench`로 체인 효과를 재 볼 때(Vite 로그 69.9%)."
  avoid_when: "Vitest 5를 `npx vitest run`으로 돌리는 FE 프로젝트에서 그대로 켤 때(실패 정보가 통째로 사라짐), `npx eslint <경로>`를 쓰는 흐름(틀린 \"2 errors\"), 줄 번호가 필요한 린트 수정(`rtk lint`는 개수만). 작은 프로젝트에서 에이전트 비용 절감을 기대할 때(Haiku 2회씩 과제에서 입력 토큰이 줄지 않음). 엔진을 넣은 제품을 팔 때(BUSL-1.1)."
  install_risk: medium
  cost: "릴리스 바이너리 rtk 12.9MB·rtk-oss 10.9MB·rtk-proxy 18.4MB(arm64), 빌드 없음, `cargo tree`로 `~/.cargo/registry` 약 103MB 증가, `rtk gain` 평균 실행 370ms(명령 실행 포함), 에이전트 A/B 16회 432.6초·공개 단가 어림 $0.122(1회씩 2반복)"
  evidence: one-run
---

## Current picture

- RTK는 Claude Code 등 에이전트의 `PreToolUse` 훅(`rtk hook claude`)에서 셸 명령을 `src/discover/rules.rs` 규칙표와 맞춰 `rtk git status`, `rtk vitest`처럼 바꾸고, rtk가 진짜 명령을 돌린 뒤 줄인 출력을 돌려주는 단일 Rust 실행 파일이다(v1.3.0, master `b3693b4`). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 2026-12-11 기준 별 89,432개, 포크 5,788개, 저장소 생성 2026-01-22, 기본 브랜치 `develop`. README는 "흔한 개발 명령에서 60~90%", 100개 넘는 명령, 명령당 25ms 미만, 에이전트 18개 지원을 내세운다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- FE 예제(React + Vite 8.4.2, 심어 둔 실패)에서 git·ls·Playwright는 원인을 남긴 채 37~80% 줄었지만, Vitest 5.1.2의 `npx vitest run`은 실패 4개가 통째로 사라졌고(`[RTK:PASSTHROUGH]` 두 줄), `npx eslint src`는 `src`를 린터 이름으로 실행해 틀린 "Lint: 2 errors"를 냈으며, tsc는 12.5% 길어졌다(각 1회). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `claude -p`(Haiku 5.5)로 네 과제를 훅 있음·없음 2번씩 돌리니 입력 토큰 합이 1,924,176 대 1,769,118로 줄지 않았다. 도구 출력이 입력에서 차지하는 몫이 0.9~9.3%였다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 가장 중요한 주의점: Vitest 5·ESLint 경로 인자에서 조용히 정보를 잃는다(`[hooks] exclude_commands = ["vitest", "eslint"]`로 뺀다). `rtk init -g`는 `~/.claude/settings.json`·`CLAUDE.md`·새 `RTK.md`를 고치고, 잘린 원문은 평문 `recall.db`에 90일 남는다([[cautions-medium-2]] 256~258번, [[cautions-low-2]] 519~522번). [source: 2026-12-11-rtk | as-of: 2026-12-11]

다른 섹션: Verdict, What it is, How to run, Observed results, Agent A/B, Pipelines and proxy, Business model and licensing, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 명령을 골라서 쓰는 조건부 도구다: `git status` 80.2%, `git log` 73.5%(10개에서 자르고 알림), `npx playwright test` 37.1%(실패 3개의 로케이터·Expected/Received 남음), `ls -la` 67.9%는 원인을 지켰다. 반면 npm 스크립트는 1.7~2.9%, `npm test`는 바뀌지 않는다(1회). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- (판정) FE 테스트·린트에는 그대로 켜지 않는다: Vitest 5는 JSON 리포터를 파일(`.vitest/json/output.json`)로 써서 rtk 파서가 실패하고 실패 정보가 recall에도 남지 않는다(업스트림 #4224). `rtk lint <경로>`는 경로를 린터 이름으로 실행한다(#3812는 `rtk npx eslint` 형태만 고침). `exclude_commands`에 `vitest`·`eslint`를 넣으면 이 둘은 바뀌지 않지만 `npm run lint`는 여전히 `rtk lint`가 된다(직접 확인). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- (판정) 작은 프로젝트에서 에이전트 비용은 줄지 않았다: 과제 4개 × 2회에서 비용 어림 $0.0636(훅) 대 $0.0584(없음), 차이는 대부분 턴 수에서 나왔다. 정확도는 Vitest 5 과제 1회(원인 하나를 추측)를 빼면 같았다(2회씩). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- (판정) [[headroom]]과 같은 Vite 실패 로그(1,004줄)에서: 훅 기본 경로 1.0%(12/12 남음), 사람이 부르는 `rtk log` 97.5%(1/12, 원인 줄 빠짐), `rtk:posthook` 체인 69.7%(12/12, recall 해시). Headroom은 94.8%(1/12)였다. 많이 줄이는 일반 로그 필터는 두 도구 모두 원인 줄을 잃었다(1회). [source: 2026-12-11-rtk | as-of: 2026-12-11] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) [[caveman]]과 자리가 다르다: caveman은 모델의 답을 줄이고 입력은 늘리며, RTK는 모델이 읽는 셸 출력을 줄인다. RTK의 `rtk:terse` 파이프라인이 caveman과 비슷한 "짧게 쓰라" 지침을 넣으므로 함께 쓰면 지시가 겹친다. [source: 2026-12-11-rtk | as-of: 2026-12-11] [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (판정) [[oss-tier-list]]의 "미소개 S급 1순위, Headroom 에러 소실·caveman 오버헤드 정면 돌파" 판단은 이번 실측으로 확인되지 않았다: 훅 기본 경로가 원인을 지킨 건 거의 줄이지 않았기 때문이고, 많이 줄인 경로는 원인을 잃었다. 쓰는 명령에 따라 갈리는 조건부(cond)로 본다. [source: 2026-12-11-rtk | as-of: 2026-12-11] [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- (판정) install_risk medium: 기준 2의 "홈·전역 에이전트 설정 변경"과 "민감한 값이 디스크에 남음". `rtk init -g`가 `~/.claude` 아래 세 파일을 고치고(256번), crates.io의 같은 이름 패키지가 있으며(257번), 잘린 원문이 평문 SQLite에 남는다(258번). 텔레메트리는 기본 꺼짐이고 실험 중 바깥 요청 0건이었다. 낮추는 법: 프로젝트 `.claude/settings.json`에만 훅을 넣거나 `rtk init -g --dry-run`으로 먼저 보고, `exclude_commands`를 정한다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## What it is

- 실행 파일 하나에 하위 명령 90개 넘게(`rtk git`, `rtk vitest`, `rtk tsc`, `rtk lint`, `rtk playwright`, `rtk npm`, `rtk read`, `rtk ls`, `rtk gain`, `rtk recall`, `rtk bypass`, `rtk pipeline` 등)가 있고, 전용 필터 밖의 명령은 `src/filters/`의 TOML 규칙 63개가 맡는다. `build.rs`가 이 TOML을 합쳐 바이너리에 넣는다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 훅은 바뀐 명령을 `updatedInput`에 담아 돌려주고, 허용 규칙이 없으면 허용 여부를 비워 Claude Code의 권한 확인에 맡긴다(`permissionDecisionReason: "RTK auto-rewrite"`). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 일부 도구에는 출력 형식을 끼워 넣는다: Vitest `--reporter=json`(`src/cmds/js/vitest_cmd.rs`), ESLint `-f json`, Playwright JSON 리포터. 파싱이 실패하면 `[RTK:PASSTHROUGH]`와 함께 받은 출력을 넘긴다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 가드 `never_worse`(`src/core/guard.rs`)는 요약이 원문보다 길면(바이트 ÷ 4) 원문을 내보낸다. 줄 단위로 흘려 보내는 필터(`run_streamed`, 예: tsc)는 이 가드를 거치지 않는다. 잘린 원문은 `recall.db`에 저장되고 출력 끝에 `[full output: rtk recall <해시>]`가 붙는다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- README의 세 약속: Never blocks(필터 실패 시 원문, 종료 코드 그대로), Never worse(더 길게 내지 않음), Nothing hidden(잘린 곳은 되찾는 길을 알림, `rtk bypass`). 이번 실측에서 종료 코드는 모든 경우에 지켜졌고, Never worse는 tsc·Vitest 4에서, Nothing hidden은 Vitest 5·`rtk lint src`에서 지켜지지 않았다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `RTK.md` 안내문(awareness)은 "Treat it as the complete result … Re-run a command as `rtk bypass <cmd>` only when its result is unusable"라고 모델에게 지시한다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## How to run

- 직접 쓴 경로: 릴리스 v1.3.0의 `rtk-aarch64-apple-darwin.tar.gz`·`rtk-oss-…`·`rtk-proxy-…`와 `checksums.txt`를 받아 SHA-256 일치를 확인하고 압축만 풀었다. 모든 실행은 가짜 HOME·XDG, `RTK_TELEMETRY_DISABLED=1`로 했다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 공식 설치: `brew install rtk`, `winget install rtk-ai.rtk`, `curl -fsSL https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh | sh`(실행 안 함). `install.sh`는 GitHub 릴리스와 `checksums.txt`로 SHA-256을 확인하고 `~/.local/bin`에 넣으며 셸 설정은 건드리지 않는다(코드 기준). Apache-2.0판은 `RTK_EDITION=oss`. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk init -g`(가짜 HOME에서 실행): `~/.claude/settings.json`에 `PreToolUse` 훅(matcher `Bash`, `rtk hook claude`), `~/.claude/RTK.md`, `~/.claude/CLAUDE.md`에 `@RTK.md`, 설정 폴더에 `filters.toml` 템플릿. `--dry-run`은 아무것도 쓰지 않고 보여 준다. 프로젝트 안 `rtk init`은 훅 없이 `CLAUDE.md` 안내문과 `.rtk/filters.toml`만 만든다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 훅이 무엇으로 바꾸는지는 `rtk rewrite "<명령>"`으로 본다(바꾸면 출력, 안 바꾸면 빈 출력). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- FE 예외 설정(직접 확인): `config.toml`에 `[hooks]` `exclude_commands = ["vitest", "eslint"]`. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Observed results

- 원래 명령 대 훅이 바꾼 명령(바이트 ÷ 4 토큰, 각 1회): `git status` 109→21(80.2%), `git log` 705→187(73.5%), `git diff` 212→207(2.4%), `npm test` 바뀌지 않음, `npm run test` 814→800(1.7%), `npx vitest run`→`rtk vitest` 802→38(실패 정보 사라짐), Vitest 4.1.12 787→1,224(−55.5%), `npx tsc --noEmit` 303→340(−12.5%), `npx eslint src`→`rtk lint src` 423→44(틀린 결과), `npm run lint`→`rtk lint` 435→125(71.1%), `npm run build` 394→384(2.5%), `npx playwright test` 1,295→814(37.1%), `ls -la src src/pages` 233→74(67.9%). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 종료 코드는 모든 명령에서 원래 명령과 같았다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk lint`(npm run lint)는 규칙별·파일별 개수만 남기고 줄 번호·메시지를 빼며, 검사 범위를 `eslint .`으로 바꾼다. 끝에 recall 해시가 붙는다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Playwright 출력에는 ANSI 이스케이프 90개(3,258바이트 중 413바이트)가 그대로 남았다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Vitest 4.1.12에서는 파싱이 되어 실패 4개의 이름·단언문·`파일:줄`이 남지만, 실패마다 Vitest 내부 스택 프레임 9줄이 붙고 코드 프레임·Expected/Received가 빠졌다. 가드가 비교하는 원문이 JSON(10.7K자)이라 길어진 출력이 통과했다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk gain`(명령 30개): 입력 39.1K, 출력 28.8K, 절감 10.3K(26.4%), 30K자 넘는 출력 3개 제외. JSON 리포터를 끼우는 명령은 그 JSON을 입력으로 세어 Playwright 84.2%(실측 37.1%), ESLint 94.7%(71.1%), Vitest 4 54.3%(실제 −55.5%)로 적혔다. tsc는 −8.9%로 그대로 적혔고, Vitest 5 실패는 `gain --failures`에 "Recovery rate 100%"로 나왔다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Headroom 샘플을 훅 경로로: `npm run build`(Vite) 1.0%, `npx vite build` 0.9%, typecheck 0.7%, `rtk tsc` 15.4%(오류 24개 모두 남음), webpack 0.0~0.1%, E2E 0.2%, 꼭 남을 문자열 모두 남음. `rtk log`는 Vite 로그 35,608→887바이트(97.5%), 1/12. `rtk:posthook` 체인: Vite 69.7%(12/12), webpack 22.3%(6/6), Playwright 24.7%(14/14), tsc 0%. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk discover`·`rtk session`은 가짜 HOME에서 "세션 없음"이었다. `rtk recall --list`는 해시·명령·줄 수·원문 크기·종료 코드를 보여 준다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Agent A/B

- 조건: Claude Code 2.1.340 `claude -p --model haiku`, 예제를 실행마다 새로 복사, 훅 쪽에만 프로젝트 `.claude/settings.json` 훅과 `CLAUDE.md` `@RTK.md`, `--setting-sources project --strict-mcp-config`, 허용 도구 동일. 과제 4개 × 훅 있음·없음 × 2회. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 평균(훅 대 없음): 테스트 원인 설명 11.0 대 6.0턴·179,408 대 151,887 입력 토큰, `npx vitest run` 과제 4.5 대 5.5턴·119,294 대 106,732, 타입 고치기 31.5 대 31.0턴·385,328 대 386,842, 린트 고치기 16.5 대 12.5턴·278,057 대 239,098. 합계 입력 1,924,176 대 1,769,118, 비용 어림 $0.0636 대 $0.0584. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 도구 출력이 이후 턴마다 다시 읽힌 것까지 친 몫: 0.9~9.3%(과제별 평균 2.0~6.7%). 첫 호출 맥락 약 2만 4천 토큰, 훅 쪽이 `@RTK.md`로 약 380토큰 더 컸다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 훅 호출 54번 중 40번은 명령의 전체나 일부를 바꿨고 14번은 그대로 넘겼다(`npm test`, 파이프로 넘긴 `npx vitest run | tail`, 괄호로 묶은 `(npx tsc … | head)`, `find`, `rtk recall`). `cat`→`rtk read`는 작은 파일에서 0%였다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Vitest 5 과제 훅 1회차: `[RTK:PASSTHROUGH]`를 받고 `RTK.md`대로 `rtk bypass npx vitest run`으로 다시 돌린 뒤 소스를 열지 않고 답해 `sumPaid` 원인은 추측으로 적었다. 린트 과제 훅 2회차는 `rtk recall`로 줄 번호를 되찾았다. 테스트 과제 훅 1회차의 늘어난 턴은 `echo "EXIT=$?"` 권한 거부 때문이었다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Pipelines and proxy

- `pipeline.toml`(프로젝트 `.rtk/pipeline.toml`은 `rtk trust` 뒤에만 읽음)로 위치별 규칙을 정한다. 기본 파이프라인 `rtk:default`(셸 명령 바꾸기 + 안내문, 가드 `never_worse=true min_size=512`), `rtk:posthook`, `rtk:terse`, `rtk:delegate-reads`, `rtk:proxy`, `rtk:verbatim-diffs`. 방법 18가지(`ansi`, `progress`, `dedup`, `base64-elide`, `cap`, `minify-json`, `lockfile` 등). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk:posthook`은 `PostToolUse` 훅이 필요하다: `rtk pipeline validate`가 "PostToolUse hook missing"을 알린다. `rtk pipeline bench samples/vite-build.log`는 8,902→2,683토큰(69.9%). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk-oss`에는 `pipeline` 하위 명령이 없다("unrecognized subcommand 'pipeline'"). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 실행하지 않음: `rtk-proxy`(BUSL-1.1, 127.0.0.1:8080, `settings.json`의 `env.ANTHROPIC_BASE_URL`을 바꿈), `rtk claude`, `rtk:delegate-reads`(API 키 필요), `rtk pipeline add`·`search`(남의 파이프라인 설치). [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Business model and licensing

- 다운로드 세 가지: `rtk`(Apache-2.0 + BUSL-1.1 엔진 `engine/`, 12.9MB), `rtk-oss`(Apache-2.0, 엔진 없음, 10.9MB), `rtk-proxy`(BUSL-1.1, 18.4MB). 이름이 같은 두 rtk는 함께 깔 수 없다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- BUSL-1.1 추가 사용 허가는 운영 환경 사용을 무료로 허용하고, RTK나 파생물을 제3자에게 상용 제품·서비스로 제공하는 것은 허용하지 않는다. 변경일 2030-09-09 이후 Apache-2.0. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- 상용 RTK Pro(pro.rtk-ai.app): 게이트웨이, 팀·사람·모델별 비용과 예산, Shield(비밀값·개인정보 가리기), 정책, 팀 카탈로그, 감사 기록. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk gain`은 기록 7일 뒤부터 터미널에서 하루 한 번 "Across a team? Spend by team and person, budgets, audit: pro.rtk-ai.app"를 붙인다(`print_pro_hint_if_due`). `[display] pro_hint = false` 또는 `RTK_PRO_HINT=0`. 하루짜리 실험이라 직접 보지는 못했다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Limits and gotchas

- `npm test`는 규칙표에 없어 바뀌지 않는다(업스트림 #5322, #5137, #1950). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `git log`는 10개에서 자르고 메시지를 80자쯤에서 자른다(`-n`으로 늘림). `ls`에 폴더 여럿을 주면 목록이 섞인다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Vitest 5 실행 뒤 프로젝트에 `.vitest/` 폴더가 생겨 git 추적 안 함 파일로 잡힌다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- crates.io의 `rtk`는 다른 프로그램이다. `rtk gain`이 절감 화면을 보여 주는지로 확인한다(README). [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Security and privacy

- 텔레메트리는 `rtk telemetry enable` 동의가 있어야 보내고 `RTK_TELEMETRY_DISABLED=1`이면 막힌다. 로그 프록시와 `HTTPS_PROXY`로 명령 16개와 훅을 돌린 결과 변수 유무와 관계없이 바깥 요청 0건. 네트워크를 쓸 수 있는 코드는 텔레메트리, 파이프라인 공유(`add`·`search`·`share`), 작업 위임, LLM 프록시. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `recall.db`는 잘린 원문을 명령·작업 폴더와 함께 평문으로 기본 200개, 하나에 10MB, 90일까지 남긴다(파일 권한 0600). `history.db`도 같은 설정 폴더(macOS `~/Library/Application Support/rtk/`)에 있다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk session`·`rtk discover`는 Claude Code 대화 기록(`~/.claude/projects`, `CLAUDE_CONFIG_DIR`가 있으면 그쪽)을 읽는다. 환경변수가 남아 있으면 가짜 HOME에서도 진짜 기록 폴더를 읽었다(읽기만 함). [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Use cases

- git·파일 탐색이 많은 에이전트 작업에서 출력 70~80% 줄이기(해 봄). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- Playwright 실패를 에이전트에게 넘길 때 37% 줄이며 원인 유지(해 봄, 색 코드는 따로 거름). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- `rtk pipeline bench <로그>`로 CI 로그 압축 효과를 미리 재기(해 봄, 남은 줄은 따로 대조). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- (아이디어) `rtk gain --all --format json`과 [[agentsview]]의 세션 비용을 함께 보아 출력 절감과 비용 절감을 나눠 보기. 리포터를 바꾸는 명령은 떼어 본다. [source: 2026-12-11-rtk | as-of: 2026-12-11]

## Related

- [[headroom]] — 같은 Vite 로그 샘플로 비교: Headroom 94.8%(1/12), rtk 훅 1.0%(12/12), `rtk log` 97.5%(1/12), `rtk:posthook` 69.7%(12/12). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[caveman]] — 답을 줄이는 말투 스킬. RTK `rtk:terse` 지침과 겹친다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[agentsview]] — 줄이지 않고 세션 토큰·비용을 사후에 세는 쪽. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[claude-code]] — `PreToolUse`·`PostToolUse` 훅, `updatedInput`, 프로젝트 `.claude/settings.json`. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[vitest]] — Vitest 5 JSON 리포터가 파일로 써서 `rtk vitest`가 실패 정보를 잃는다(#4224). [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[context-compression]] — 도구 결과를 모델 앞에서 줄이는 개념과 원인 소실 위험. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- [[oss-tier-list]] — RTK를 미소개 S급 1순위로 꼽은 글. 이번 실측으로 조건부로 고쳤다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
- tokenwar(oratelecom/tokenwar, 별 76개, MIT) — caveman·RTK·context-mode·claude-mem·ponytail·pxpipe를 함께 까는 번들(README로만 봄). [source: 2026-12-11-rtk | as-of: 2026-12-11]
