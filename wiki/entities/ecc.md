---
name: ecc
description: ECC(affaan-m/ECC, 옛 이름 everything-claude-code). Claude Code를 중심으로 Codex·Cursor·OpenCode 등에 에이전트 72개, 스킬 328개, 명령 99개, 훅 28개, 규칙, 메모리를 한꺼번에 설치하는 에이전트 하네스 묶음. 설치하면 `~/.claude`에 무엇이 들어가는지(dry-run 계획), 훅이 무슨 일을 하는지, FE에 쓸 만한 스킬(inherit-legacy-style, browser-qa, click-path-audit), 함께 나오는 [[agentshield]]를 볼 때 읽는다.
aliases: ["ECC", "affaan-m/ECC", "everything-claude-code", "Everything Claude Code", "ecc@ecc", "ecc-universal", "ecc-install", "ecc.tools", "에이전트 하네스", "agent harness", "GateGuard", "gateguard-fact-force", "inherit-legacy-style", "browser-qa", "click-path-audit", "hooks.json", "install-apply.js", "ecc consult", "ecc install --dry-run", "instinct"]
metadata:
  type: tool
  repo: affaan-m/ECC
  homepage: https://ecc.tools
  license: MIT
  tags: [AI, 에이전트 보안, 에이전트 스킬, Claude Code, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-ecc]
  goals: [dev-workflow]
  use_when: "(문서 기준) 계획·테스트·리뷰·검증 흐름의 스킬·에이전트·훅을 여러 하네스에 한 묶음으로 넣고 싶을 때. 넣는다면 `ecc install --dry-run`으로 계획부터 보고(core 0.12초, 파일 0개) `--target claude-project --skills`로 필요한 스킬만 넣는다(스킬 3개 → 파일 3개, 훅 없음)."
  avoid_when: "프로필로 한꺼번에 깔거나(minimal부터 `~/.claude`에 파일 435개, core는 훅 28개 병합) `ecc consult` 추천을 그대로 믿을 때(단어 일치라 엉뚱한 스킬이 상위). 효과를 보고 고르려면 같은 실험대에서 잰 superpowers·addyosmani-agent-skills·mattpocock-skills 쪽."
  install_risk: medium
  cost: "얕은 클론 3.6초(108MB), dry-run 0.12초, 설치 계획 minimal 파일 435개(2.5MB)~full 1,291개(10.1MB), 세션 시간·토큰은 미측정"
  evidence: docs-only
---

## Current picture

- ECC는 에이전트·스킬·명령·훅·규칙·메모리를 묶어 여러 코딩 에이전트 하네스에 설치하는 시스템이다. 공개 식별자는 GitHub `affaan-m/ECC`, Claude Code 플러그인 `ecc@ecc`, npm `ecc-universal` 셋이다. MIT, 별 314,047개, 포크 46,092, 최신 릴리스 v2.2.3(2026-10-01), 분석 커밋 4adeee6(2026-11-19). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 일부만 직접 실행했다(status partly-tried). 실행한 것: 클론 구조 세기, `ecc catalog`·`consult`·`install --dry-run`(`env -i` + 가짜 HOME), [[agentshield]] 정적 스캔. 실행하지 않은 것: 플러그인·프로필 실제 설치, 훅 실행, 스킬 실행, Plan Canvas·대시보드. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 클론에서 센 수가 README와 같았다: 에이전트 72, 스킬 328, 명령 99, 훅 28(이벤트 8개), 규칙 폴더 22개(파일 122), MCP 설정 예시 37, 설치 프로필 7, 모듈 49. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- dry-run 계획(사용자 범위 `--target claude`): minimal 파일 435개(2.5MB), core 734개(5.5MB, `settings.json`에 훅 28개 병합), developer 875개(6.8MB), full 1,291개(10.1MB). 실행 뒤 가짜 HOME에는 파일이 0개였다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `--skills`로 고르면 그것만 복사한다: `--target claude-project --skills inherit-legacy-style,browser-qa,click-path-audit --dry-run` → 파일 작업 3개, 훅 없음. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 주의(medium): 프로필 설치는 minimal부터 22개 언어 규칙을 모두 `~/.claude/rules/ecc/`에 복사하고, core부터는 `~/.claude/settings.json`에 훅 28개를 병합한다(`--enable-hooks`/`--no-hooks` 결정 필요). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 에이전트 72개 모두 `tools`와 `model`(sonnet 62, haiku 6, opus 4)을 적었고, 모두 "Prompt Defense Baseline" 절로 시작한다. 58개는 Write·Edit·Bash 중 하나를 허용한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `ecc consult`는 단어 일치로 추천한다. "react frontend accessibility and e2e testing"에 2위 `windows-desktop-e2e`, 3위 `yoruba-localization-testing`이 나왔고 `frontend-a11y`·`react-testing`은 5위 안에 없었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agentshield]]로 ECC 레포 자체를 스캔하면 F(28/100), 2,606건이고 critical 316건은 모두 잠금 파일 integrity 해시를 "Hardcoded Azure storage account key"로 본 오탐이다. ECC 자기 훅도 긴 인라인 `node -e` 페이로드로 medium을 받는다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Structure, How to run, Install plans, Hooks, FE skills, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 묶음의 효과는 확인하지 않았다: 스킬·훅·에이전트를 한 번도 돌리지 않았고(dry-run, `consult`, 정적 스캔만) 공통 예제 order-admin 비교에도 없다. 개발 절차 효과를 보고 고르려면 같은 실험대에서 잰 [[superpowers]]·[[addyosmani-agent-skills]]·[[mattpocock-skills]]를 먼저 본다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- (판정) 설치 범위를 미리 보는 도구는 쓸 만하다: `ecc install --dry-run [--json]`이 0.12초에 파일 734개와 `settings.json` 훅 28개 병합 계획을 보여 주고 아무것도 쓰지 않았고, `--target claude-project --skills`는 스킬 3개에 파일 3개·훅 없음이었다. 묻지 않고 전역 훅을 넣는 [[gstack]] `./setup`과 달리 core부터는 `--enable-hooks`/`--no-hooks` 결정을 요구한다(1회). [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) 규모가 다르다: 스킬 328개(이름+설명만 105,173바이트, 세션에서 실제로 차지하는 크기는 미측정)로 모델에게 11개만 보이는 [[mattpocock-skills]], 스킬 15개인 [[superpowers]]와 다르고, `consult`는 단어 일치라 "react frontend accessibility and e2e testing"에 `windows-desktop-e2e`·`yoruba-localization-testing`이 상위에 왔다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) 역할 에이전트 72개는 모두 `tools`·`model`을 적어 [[agency-agents]](283개 중 `tools` 17개)보다 권한이 좁게 정의돼 있다(파일로만 확인, 58개는 Write·Edit·Bash 중 하나를 허용). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (판정) install_risk medium: 프로필 설치는 minimal부터 `~/.claude`에 파일 435개(언어 규칙 22개 폴더 전부)를 쓰고 core부터 `~/.claude/settings.json`에 훅 28개(문서상 Stop 때 편집한 JS/TS 일괄 포맷·`tsc`, 세션·비용 기록)를 병합하지만, 훅 병합은 명시적 결정을 요구한다([[cautions-medium]] 102번, 실제 설치·훅 실행은 안 함). 훅 명령에 `curl`·`wget`은 없다. 플러그인 경로는 훅을 함께 넣는다(문서 기준). 낮추는 법: dry-run 먼저, `--skills`로 프로젝트 범위, 클론에서 `npm ci` 뒤 `yarn.lock` 되돌리기([[cautions-low]] 254번). [source: 2026-12-01-ecc | as-of: 2026-12-01]

## What it is

- README 첫머리의 흐름은 `plan -> test -> implement -> review -> verify -> remember -> improve`이다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- README는 Claude Code에서 가장 잘 되고 Codex·Qoder는 네이티브 플러그인이 있으며 나머지는 "capability-limited adapters"라고 적는다. 레포 루트에 점으로 시작하는 어댑터 폴더가 22개다(`.claude`, `.codex`, `.cursor`, `.gemini`, `.kiro`, `.opencode`, `.zed` 등). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 예전 이름은 everything-claude-code이고, 훅 코드에 그 이름의 플러그인 폴더를 찾는 부분이 남아 있다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) 설치 경로 세 갈래: `npx ecc-universal@2.2.3 setup`(범위 user·project·local, 훅 프로필 minimal·standard·strict, Node 18+, Git, Claude Code 2.1+), Claude Code 안 `/plugin marketplace add https://github.com/affaan-m/ECC` + `/plugin install ecc@ecc`, 수동 `install.sh`/`ecc install`. 같은 하네스에 두 방법을 겹치면 훅이 두 번 돌 수 있다고 한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) 플러그인은 스킬·에이전트·명령·훅을 넣지만 규칙은 배포하지 못해, `rules/common`과 쓰는 언어 하나를 `~/.claude/rules/ecc/`에 직접 복사하라고 한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- ECC Tools GitHub App은 README 기준 비공개 레포가 좌석당 월 19달러부터다(계정 필요, 확인 안 함). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- README 대표 이미지(`assets/hero.png`)는 v2.0.0(2026년 6월) 기준 스킬 261·에이전트 64·명령 84를 보여 현재 수와 다르다. 다크 버전만 있다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Structure

- 레포: 파일 4,951개, 65,682,506바이트(.git·node_modules 제외). 큰 폴더는 assets 22.5MB, docs 12.6MB, tests 9.1MB, skills 5.2MB, scripts 4.1MB. 얕은 클론 108MB(.git 35MB 포함). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 에이전트 `agents/*.md` 72개: 합계 490,813바이트, 중간값 5,801, 최대 18,137. 이름+설명 16,155바이트. FE 쪽은 `react-reviewer`(tools: Read, Grep, Glob, Bash), `a11y-architect`, `typescript-reviewer`, `vue-reviewer`, `e2e-runner`, `seo-specialist` 등. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 스킬 `skills/<이름>/SKILL.md` 328개: `SKILL.md` 합계 3,235,258바이트, 중간값 8,004, 최대 43,702. 폴더 전체 5,482,298바이트. `metadata.origin`은 ECC 238, community 52, 표시 없음 27. `scripts/`가 있는 스킬 18개, `allowed-tools`를 적은 스킬 2개. 이름+설명 합계 105,173바이트. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 명령 `commands/*.md` 99개(README는 "legacy command shims"), `legacy-command-shims/commands/` 12개. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 훅 `hooks/hooks.json`(55,998바이트) 28개: PreToolUse 10, UserPromptSubmit 2, PreCompact 1, SessionStart 2, PostToolUse 2, PostToolUseFailure 2, Stop 8, SessionEnd 1. 28개 모두 `node -e` 인라인 부트스트랩으로 ECC 설치 위치를 찾아 `scripts/hooks/`(파일 64개)를 부른다. `curl`·`wget`은 0개. 설명은 `hooks/hooks.metadata.json`. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 훅 ID: `pre:bash:dispatcher`, `pre:powershell:gateguard-fact-force`, `pre:write:doc-file-warning`, `pre:edit-write:suggest-compact`, `pre:observe:continuous-learning`, `pre:governance-capture`, `pre:config-protection`, `pre:mcp-health-check`, `pre:edit-write:gateguard-fact-force`, `pre:hookify-runtime`, `prompt:hookify-runtime`, `user-prompt:context-gate`, `pre:compact`, `session:start`, `session-start:plan-canvas-sessions`, `post:dispatcher:sync`, `post:dispatcher:async`, `post:mcp-health-check`, `post:skill:track`, `stop:hookify-runtime`, `stop:plan-canvas-pending`, `stop:format-typecheck`, `stop:check-console-log`, `stop:session-end`, `stop:evaluate-session`, `stop:cost-tracker`, `stop:desktop-notify`, `session:end:marker`. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 규칙 `rules/`: 폴더 22개(common 10개 파일 19,904B, react 5개 31,702B, web 7개 16,056B, typescript 5개 6,791B, vue, angular, nuxt 등). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- MCP: `mcp-configs/mcp-servers.json` 37개(npx 18, 원격 URL 12, env 키 있는 것 12). npx 18개 중 16개는 정확한 버전 고정이 없다. 레포 루트 `.mcp.json`은 `chrome-devtools-mcp@1.10.1` 하나([[chrome-devtools-mcp]]). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 설치 매니페스트 `manifests/`: 프로필 7개(minimal 5모듈, opencode 3, core 6, developer 9, security 7, research 9, full 36), 모듈 49개(skills 28, docs 13 등), 구성 요소 97개. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 명령→에이전트 연결(`docs/COMMAND-AGENT-MAP.md`): `/code-review`→code-reviewer, `/e2e`→e2e-runner, `/plan`→planner, `/security-scan`→security-scan 스킬([[agentshield]]). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- ECC CLI 실행 의존성은 `@iarna/toml`, `ajv`, `js-yaml`, `sql.js`, `zod` 다섯 개다. `package.json`에 `preinstall`·`postinstall`·`prepare`가 없고 잠금 파일에 설치 스크립트가 있는 패키지가 0개다. `install.sh`는 `npm install --ignore-scripts` 뒤 `scripts/install-apply.js`로 넘긴다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## How to run

- 모두 `env -i` + 가짜 HOME(`work/ecc/home`) 래퍼(`work/ecc/scripts/cleanenv.sh`)로 실행했다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 의존성: 클론 안에서 `npm ci --omit=dev --ignore-scripts` → 1.4초, 패키지 10개, `node_modules` 43MB(sql.js 30MB). 이 명령이 레포의 `yarn.lock`을 다시 써서 `git checkout -- yarn.lock`으로 되돌렸다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 목록: `node scripts/ecc.js catalog profiles`, `catalog components --family framework`, `catalog show framework:react`(→ `framework-language` 모듈로 풀림). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 계획만 보기(실제로 동작, core 0.12초, 파일 0개 생성): [source: 2026-12-01-ecc | as-of: 2026-12-01]

```
cd <빈 폴더>
node ~/Desktop/Dev/OSS/repos/ecc/scripts/ecc.js install --profile core --target claude --dry-run [--json]
node ~/Desktop/Dev/OSS/repos/ecc/scripts/ecc.js install --target claude-project --skills inherit-legacy-style,browser-qa,click-path-audit --dry-run
```

- 추천: `node scripts/ecc.js consult "<질문>" --target claude`(코드에 네트워크 호출 없음). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `ecc --help`의 다른 명령(실행 안 함): `setup`, `welcome`, `profile`, `control-pane`, `memory`, `list-installed`, `doctor`, `repair`, `auto-update`, `status`, `security-ioc-scan`, `sessions`, `uninstall` 등. 전역 `--dry-run`은 `ECC_DRY_RUN=1`을 설정한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Install plans

- 계획 JSON의 작업 종류는 `copy-file`과 `update-claude-settings`(전략 `merge-hook-ids`) 둘이다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- minimal/claude: 435개(rules 122, skills 파일 113 = 스킬 54개, commands 99, agents 72, scripts 23 등), 2,522,635바이트, settings.json 안 건드림. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- core/claude: 734개(scripts 313, rules 122, skills 113, commands 99, agents 72, hooks 8, settings.json 1), 5,534,176바이트. 경고 "Applying this plan requires an explicit hook decision: --enable-hooks or --no-hooks." [source: 2026-12-01-ecc | as-of: 2026-12-01]
- developer/claude: 875개, 6,822,140바이트, 스킬 139개. full/claude: 1,291개, 10,067,867바이트, 스킬 328개, settings.json 병합 두 번(훅 + config-health 훅). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- core/claude-project: 857개, 6,008,335바이트, 설치 루트 `<프로젝트>/.claude`, `.agents/` 121개 포함, 프로젝트 `.claude/settings.json`에 훅 병합. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 사용자 범위 설치 루트는 `$HOME/.claude`, 상태 파일은 `$HOME/.claude/ecc/install-state.json`이다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `mcp-configs/mcp-servers.json`은 `~/.claude/mcp-configs/`에 파일로 복사만 되고, 활성 MCP 설정에 합치는 작업은 계획에 없었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 병합되는 훅 명령은 설치 경로를 base64로 넣은 `node -e` 한 줄이다(계획 JSON에서 확인). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- README 수동 설치 안내는 "common + 실제로 쓰는 언어 하나"지만 프로필 설치는 22개 언어 폴더의 파일 122개(288,082바이트)를 모두 복사한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Hooks

- (문서에 따르면) PreToolUse: Bash 사전 검사(품질, tmux, push, GateGuard), 비표준 문서 파일 경고, 수동 compact 제안, continuous learning 관찰 기록, governance 이벤트 기록(`ECC_GOVERNANCE_CAPTURE=1`일 때), 린터·포매터 설정 수정 차단, MCP 상태 점검, GateGuard 첫 편집 차단, Hookify 규칙. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) UserPromptSubmit: Hookify 프롬프트 규칙, 컨텍스트 90% 게이트(`ECC_CONTEXT_GATE_MODE=enforce`일 때). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) Stop 8개: Hookify 완료 규칙, Plan Canvas 피드백, 편집한 JS/TS 일괄 포맷(Biome/Prettier)과 `tsc`(제한 시간 300초), `console.log` 검사, 세션 저장, 패턴 추출, 토큰·비용 기록, 데스크톱 알림. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) GateGuard는 파일마다 첫 Edit·Write를 거부하고, 그 파일을 import하는 곳이나 데이터 형식 같은 사실을 조사해 오게 한 뒤 재시도를 허용한다. 비밀값·인증·결제 코드, 마이그레이션, CI 워크플로는 늘 막는다. 스킬 문서는 A/B 테스트 두 번 평균 +2.25점(10점 만점)이라고 적는다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 끄기·조절(README): `ECC_DISABLED_HOOKS`(쉼표로 훅 ID), `ECC_HOOK_PROFILE`. SessionStart 추가 컨텍스트는 기본 8,000자(`ECC_SESSION_START_MAX_CHARS`), 학습한 instinct는 신뢰도 0.7 이상 6개까지 넣는다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 훅 런타임은 이번에 한 번도 실행하지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## FE skills

- 이름만 봐도 FE와 닿는 스킬이 스무 개가 넘는다(`frontend-a11y`, `react-testing`, `react-performance`, `frontend-patterns`, `e2e-testing`, `vite-patterns`, `vue-patterns`, `nextjs-turbopack` 등). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `inherit-legacy-style`(157줄, 8,416바이트, 출처 community, 스크립트 없음, 파일로만 읽음): 레거시 코드의 암묵 규칙을 `.ai-style-rules.md`(Golden Files, 이름·상태 규칙, DONTs)로 만든다. `git ls-files`로 소스 수를 세서 50개 이하 전부, 500개까지 공통 계층 전부+업무 코드 표본, 그 이상 엄격한 표본. 네 축(파일 안 선언 순서, 비동기 상태·페이지네이션 이름, 공통 유틸 위치, 에러 처리). 소수파 5% 미만이면서 10건 미만이면 다수파를 규칙으로, 비슷하게 갈리면 한 번에 하나씩 4지선다로 묻는다. 적용 강도 soft(`CLAUDE.md`에 `@.ai-style-rules.md`)/hard(+`PreToolUse` 훅)/없음. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `browser-qa`(105줄, 4,101바이트, 출처 ECC, 스크립트 없음, 파일로만 읽음): 브라우저 MCP로 스모크(콘솔 오류, 4xx/5xx, 데스크톱·모바일 캡처, LCP < 2.5s, CLS < 0.1, INP < 200ms) → 상호작용(링크, 폼, 로그인 흐름) → 시각 회귀(375·768·1440px, 기준 이미지 없으면 INCONCLUSIVE) → 접근성(axe-core, 키보드, 랜드마크) 뒤 SHIP / SHIP WITH FIXES / DO NOT SHIP. "axe는 WCAG의 30~40%만 자동"이라고 적고, 운영 URL에서 결제·삭제 같은 변경 흐름을 금지한다. 먼저 권하는 도구는 "your actual Chrome"을 쓰는 claude-in-chrome. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `click-path-audit`(245줄, 7,975바이트, 출처 community, 스크립트 없음, 파일로만 읽음): 핸들러 호출 순서를 따라 Zustand·Redux·Context 액션별 `sets`/`resets` 지도를 만들고 여섯 패턴(순차 되돌림, 비동기 경쟁, stale closure, 빠진 상태 전환, 죽은 조건 분기, useEffect 간섭)을 찾는다. 예시 "New Email" 버튼(`setComposeMode(true)` 뒤 `selectThread(null)`이 `composeMode`를 false로 되돌림). 에이전트 분담 예시에 원래 프로젝트 화면 이름(`DanteChatColumn` 등)이 남아 있다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Observed results

- 얕은 클론 3.6초. `npm ci --omit=dev --ignore-scripts` 1.4초. core dry-run 0.12초. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 모든 dry-run 뒤 가짜 HOME과 빈 프로젝트 폴더에 파일 0개. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `consult` 상위 5개: `agent:e2e-runner`, `skill:windows-desktop-e2e`, `skill:yoruba-localization-testing`, `framework:react`, `skill:frontend-patterns`. 이유 칸은 `matched "e2e"; matched "testing"` 같은 단어 일치. 추천 설치 명령은 버전 없는 `npx ecc-universal install --profile minimal --target claude --with …`. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agentshield]]로 ECC 클론 스캔: 0.82초, 파일 740개, F(28/100), 2,606건(critical 316, high 335, medium 597, low 1,345, info 13). critical 316건은 잠금 파일 두 개(루트 304 + `.opencode` 12)의 `"integrity": "sha512-…"` 줄. 2,137건은 `docs-example`. 잠금 파일과 문서·템플릿 예시를 빼면 91건(high 1, medium 74, low 3, info 13). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 같은 스캔에서 ECC 훅은 "Plugin hook manifest: PreToolUse hook runs a 1765-character inline payload" 같은 medium, 루트 `.mcp.json`의 chrome-devtools는 "uses npx -y (auto-install)"(active runtime)로 잡혔다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Limits and gotchas

- 프로필 하나만 골라도 파일 수백 개와 훅 28개가 홈 폴더 설정에 들어간다. 처음에는 `--skills`로 몇 개만 넣는 편이 작다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `consult`는 단어 일치라 엉뚱한 추천(Windows 데스크톱 E2E, 요루바어 현지화)이 위에 오고, 추천 명령이 minimal 프로필(파일 435개)을 같이 깐다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 문서 숫자 어긋남: ECC README의 AgentShield 소개는 "102 static analysis rules", AgentShield README는 "268 rules". README 대표 이미지는 v2.0.0 숫자(261/64/84). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- `npm ci`가 클론의 `yarn.lock`을 바꿨다(되돌림). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (추정) 플러그인 경로는 `skills/` 전체를 넣으니 스킬 목록만 이름+설명 105,173바이트다. 세션에서 실제 차지 크기는 재지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (추정) Stop 훅의 일괄 포맷(Biome/Prettier)이 팀 포맷 설정과 부딪힐 수 있다. 실행해 보지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Security and privacy

- ECC CLI와 [[agentshield]]는 모두 `env -i` + 가짜 HOME으로만 실행했고, 실제 `~/.claude`는 대상이 아니었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 훅 28개 명령에 `curl`·`wget`은 없다. 모두 `node -e`로 로컬 스크립트를 부른다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (문서에 따르면) continuous learning 훅은 도구 사용 관찰을 기록하고 Stop 훅은 세션 상태·토큰·비용을 저장한다. 무엇이 어디에 남는지는 실행해 확인하지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- README는 AgentShield를 "검토한 버전을 설치해 쓰고 버전 없는 일회성 다운로드로 대신하지 말라"고 한다. 이번에는 `ecc-agentshield@1.6.0`을 고정해 integrity를 확인했다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Use cases

- 필요한 스킬만 프로젝트에(dry-run까지 해 봄): 프로젝트 폴더에서 `ecc install --target claude-project --skills <이름,…> --dry-run`으로 계획을 보고 `--dry-run`을 빼서 `.claude/skills/`에만 넣는다. 실제 설치는 하지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization]]: as-is 코드에 `inherit-legacy-style`로 `.ai-style-rules.md`를 만들고 to-be 에이전트가 따르게 한 뒤, `click-path-audit`으로 핵심 버튼 상태 흐름을 추적하고 `browser-qa` 네 단계를 as-is/to-be 비교 체크리스트로 쓴다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 설정 점검(해 봄): 남의 레포·템플릿을 열기 전에 [[agentshield]] `scan --path`. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Related

- [[agentshield]] — ECC에 딸린 에이전트 설정 정적 검사기(`/security-scan`). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[claude-code]] — 주 하네스. 플러그인 `ecc@ecc`, 사용자 범위 `~/.claude`, 훅 병합 대상 `settings.json`. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agent-skills]] — 스킬 328개, `--skills` 선택 설치. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agency-agents]] — 비슷한 역할 파일 모음. ECC 에이전트는 72/72가 `tools`를 적었고 agency-agents는 17/283. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[codex]] — README 기준 네이티브 Codex 플러그인 경로가 있다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[mcp]] — `mcp-configs/mcp-servers.json` 37개 예시, 루트 `.mcp.json`. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] — 레포 `.mcp.json`의 유일한 서버(`chrome-devtools-mcp@1.10.1`). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agent-memory]] — instinct 주입, `ecc memory` 하네스 간 공유(문서만). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[legacy-modernization]] — FE 스킬 세 개를 엮는 아이디어. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[code-review]] — `/code-review`→code-reviewer, `react-reviewer` 에이전트. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[prompt-injection]] — 에이전트 72개 모두 "Prompt Defense Baseline" 절로 시작하고, [[agentshield]]의 "Missing prompt defense" 검사가 같은 방어 문구를 본다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[plugin-format]] — `ecc@ecc` 플러그인. 문서에 따르면 규칙은 플러그인으로 배포하지 못해 `~/.claude/rules/ecc/`에 직접 복사한다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[cautions-medium]] 102번(프로필 설치 범위, 훅 병합), [[cautions-low]] 254번(`npm ci`가 `yarn.lock`을 다시 씀), [[cautions]]의 큰 하네스 판단 패턴.
- [[2026-12-01-ecc]] — 원문 글.
