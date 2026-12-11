---
name: caveman
description: 코딩 에이전트의 답을 짧게 만드는 말투 스킬(`caveman`)과 작업 패턴·리뷰·커밋·메모리 압축·통계 스킬 22개, Claude Code 플러그인 훅, CLI(`@caveman-ai/cli`), 도구 결과를 줄이는 Go 로컬 프록시(`caveman-proxy`)를 묶은 레포. 답 토큰을 줄였을 때 무엇이 빠지는지, 규칙의 입력 비용, 프록시가 요청을 어떻게 바꾸는지(Claude Code UA 통과, PAYG 압축, 되찾기), 텔레메트리·전역 설치를 볼 때 읽는다.
aliases: ["Caveman", "caveman", "케이브맨", "원시인 말투", "JuliusBrussee/caveman", "@caveman-ai/cli", "caveman-ai", "caveman-proxy", "caveman-engine", "caveman.so", "/caveman", "/ultracave", "/megacave", "ultracave", "megacave", "caveman-review", "caveman-commit", "caveman-compress", "caveman-stats", "cavecrew", "caveman_retrieve", "trim-2", "Caveman Cloud", "Caveman Code", "why use many token when few token do trick", "Say less", "Read less"]
metadata:
  type: agent-skill
  repo: JuliusBrussee/caveman
  homepage: https://docs.caveman.so/caveman
  license: Apache-2.0
  tags: [AI, 에이전트 스킬, 토큰, 토큰 비용, LLM 게이트웨이]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-caveman, 2026-12-04-skills-cli, 2026-12-11-rtk]
  goals: [context-cost]
  use_when: "코드 설명·구조 질문의 답을 짧게 받고 싶을 때(설명 질문 답 961 → 465토큰, 미리 정한 9개 사실 항목 9/9 유지). API 키로 부르는 자체 에이전트 앱이 빌드 로그·큰 JSON을 모델에 넘길 때 프록시(Vite 로그 tool_result −88.8%에 원인 줄 유지, 주문 JSON −72.5%에 필요한 23행 유지, 합성 데이터)(각 1회)."
  avoid_when: "비용 절감이 목적일 때 말투 스킬만으로는 작다(출력 −44%인데 정가 세션 비용 −3%, 규칙·스킬 목록이 호출마다 입력 +3,589토큰). 짧은 질문 위주·요청당 과금 도구, 한국어 답이 꼭 필요한 팀(날짜 필터 과제에서 답이 영어로 바뀜), 표·그림·개선 제안까지 받고 싶은 온보딩 설명. 프록시만 따로 띄워 Claude Code를 줄이려 할 때(claude-cli UA는 MCP 복구 없이는 그대로 통과)."
  install_risk: medium
  cost: "skills CLI 설치 2.8초(22개, 332KB), 훅 컨텍스트 호출당 입력 +3,589토큰(Claude 토크나이저), 설명 질문 세션 출력 2,667 → 1,491·정가 $0.1955 → $0.1897(−3.0%), 프록시 바이너리 52MB, 되찾은 턴은 원본 요청보다 큼(o200k 7,642 → 8,726)(1회)"
  evidence: one-run
---

## Current picture

- caveman은 "Respond terse like smart caveman. All technical substance stay. Only fluff die."로 시작하는 말투 스킬(`skills/caveman/SKILL.md`, 4,678바이트, 규칙 9개)을 중심으로 SKILL.md가 있는 스킬 22개, Claude Code 플러그인 훅 4개, CLI `@caveman-ai/cli` 5.1.0, Go 바이너리(proxy, engine, mcp, shrink, browse, cavemem, blocks)를 묶은 레포다. 커밋 41d4d9a, Apache-2.0, 별 124,757(2026-12-04). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- README는 여섯 덩어리(Say less, Read less, Auto, Blocks, Waste fixes, Browse)로 나눈다. 원문은 Say less(스킬·훅)와 Read less(프록시), compress, stats를 직접 돌렸고 Auto·Caveman Cloud·Blocks·browse는 문서로만 봤다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- A/B 방법: 같은 모델(Claude Opus 5.5)의 새 하위 세션에 SessionStart 훅 출력 전체 + 스킬 20개 목록 + UserPromptSubmit 알림을 붙인 쪽과 붙이지 않은 쪽. 실제 Claude Code 런타임이 아닌 흉내이고 과제당 1회. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 설명 질문("이 앱의 상태 관리 구조를 설명해 줘"): 답 o200k 961 → 465(−52%), 마지막 호출 출력 2,253 → 995, 세션 출력 2,667 → 1,491(−44%), 미리 정한 9개 항목 8/9 → 9/9. 빠진 것은 표·데이터 흐름 그림·StrictMode·상수화 제안·TanStack Query/Context 전환 시점 같은 비요청 내용. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 입력 비용: 첫 호출 컨텍스트 37,108 → 40,697(+3,589), 세션 입력 합 124,618 → 134,805(+8.2%). Opus 5.5 정가 환산 $0.1955 → $0.1897(−3.0%). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 날짜 필터 과제(task1): diff가 기준선과 같았고(+11/−1, `Input type="date"`, min/max, 상태 이름까지), headless 7줄 같음. 답이 한국어 요청에 영어로 나왔다(o200k 418 → 281은 언어 변화가 섞인 값). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시: `claude-cli/…` 사용자 에이전트 요청 3개는 바이트 단위로 그대로 통과(구독 분류, MCP 복구 없음). SDK 사용자 에이전트(PAYG)에서는 Vite 로그 tool_result 6,892 → 775 o200k(원인 줄 유지, 코드 프레임·스택 접음), 주문 JSON 11,134 → 3,061(필요한 23행 유지), `caveman_retrieve` 도구 주입. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 가장 중요한 주의점: CLI 사용 통계가 기본 켜짐(opt-out, 설치 ID·IP), setup이 `npm install -g`와 Claude Code `settings.json`의 `ANTHROPIC_BASE_URL` 변경을 함(코드 기준), 프록시는 되찾기 원본을 `~/.caveman/ccr.db`에 평문 저장. [source: 2026-12-04-caveman | as-of: 2026-12-04]
다른 섹션: Verdict, What it is, How to run, Session hooks, Same-task comparison, Proxy, Compress and stats, Network and telemetry, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 말투 스킬은 설명 답을 사실 손실 없이 절반으로 줄였다: 답 961 → 465 o200k, 미리 정한 9개 항목은 스킬 없는 쪽보다 하나 많은 9/9였고 틀린 말은 없었다. 빠진 것은 의견·다음 단계·표·그림이다(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (판정) 비용 도구로는 작다: 출력 −44%였지만 규칙·스킬 목록이 호출마다 입력 +3,589토큰을 더해 정가 세션 비용 차이는 −3.0%였다. 레포 `docs/HONEST-NUMBERS.md`의 외부 A/B(출력 −44.1%, 총비용 +0.06%)와 같은 방향이다(1회). 입력을 줄이는 쪽은 프록시이고 [[headroom]]과 같은 자리다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (판정) 개발 흐름 과제에서는 코드가 달라지지 않았다: 날짜 필터 diff가 기준선과 같은 +11/−1이었고(`lean-build`를 읽고도), 같은 과제에서 [[ponytail]]은 8줄이었다. 코드를 줄이려면 ponytail 쪽이다(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (판정) 언어 유지가 흔들렸다: "User's language" 규칙이 있는데 한국어 과제의 답이 영어로 나왔다(설명 질문은 한국어 유지). 한국어 팀은 먼저 확인한다(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (판정) 프록시 압축은 [[headroom]]보다 빌드 로그에서 나았다: 합성 Vite 실패 로그에서 원인 줄 `"formatKRW" is not exported by …`와 위치를 남겼다(headroom은 같은 종류 로그에서 원인 줄을 버림, 샘플은 다름). 되찾기는 원본에 가까운 25,188자를 다시 실어 그 턴이 원래 요청보다 컸다(o200k 7,642 → 8,726)(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "끄거나 피할 수 있는 기본 동작". CLI 사용 통계가 opt-out으로 Supabase 함수에 설치 ID·IP와 함께 가고(`DO_NOT_TRACK=1`, `caveman telemetry off`), `npx @caveman-ai/cli` setup은 `npm install -g`와 Claude Code `settings.json`의 `ANTHROPIC_BASE_URL` 변경을 한다(README상 변경을 보여 주고 Enter를 받음, 코드 기준). 플러그인 훅은 `~/.claude/.caveman-*`와 `hooks/caveman-statusline.sh`를 쓰고 상태줄 설정을 먼저 제안하라고 지시한다([[ponytail]]과 같은 형식, [[cautions-medium]] 52번과 같은 종류). skills CLI 설치는 그 자체 텔레메트리를 끄고 한다([[cautions-medium]] 102번). 낮추는 법: 말투만 원하면 skills CLI로 `caveman` 스킬 하나를 프로젝트 범위로 넣는다. 주의점 번호: [[cautions-medium-2]] 169번(setup), 170번(플러그인 훅), 171번(`ccr.db`), 172번(CLI 통계), [[cautions-low-2]] 407~409번(캐시 데우기, compress, Claude Code를 줄이지 않는 프록시). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## What it is

- 말투 스킬 규칙 9개: Answer first, Kill ceremony, Short word, Articles optional meaning never(not/never/no/only 유지), One idea per sentence(ASD-STE100, 20단어), Payload verbatim, Tool runs bounded status, User's language, Never perform caveman. 보안 경고·되돌릴 수 없는 작업·채팅 밖에 남는 것(코드, 커밋, 문서)은 평문으로 쓴다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `ultracave`·`megacave`(문언문)는 `disable-model-invocation: true`라 사용자가 직접 불러야 한다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 작업 패턴 스킬 `lean-build`, `surgical-patch`, `safe-refactor`, `verify-and-stop`, `investigate-first`, `migration`은 5~10줄 절차다(예: "Stop immediately when acceptance proof is complete"). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `caveman-review`는 지적 하나를 한 줄로 쓴다(`L42: 🔴 bug: user can be null after .find(). Add guard before .email.`). `caveman-commit`은 Conventional Commits, AI 표기는 사용자 규칙이 있을 때만. 둘 다 이번에 돌리지 않았다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `caveman-setup`, `caveman-discover`, `caveman-learn`, `caveman-manage`, `caveman-optimize`, `caveman-evidence-review`는 Caveman Cloud·프록시 조작용이다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 설치 경로 넷: `npx @caveman-ai/cli@latest`(전부), `npx skills add JuliusBrussee/caveman -g`(스킬), `claude plugin install caveman@caveman`(플러그인), `install.sh`(결국 `npx -y @caveman-ai/cli@… setup` 호출). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 스킬 설치: `env -i … HOME=<가짜> DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add JuliusBrussee/caveman --agent claude-code --skill '*' -y` — 2.8초, 22개, `.claude/skills/` 51파일 332KB, `skills-lock.json`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 훅 직접 실행: `echo '{"hook_event_name":"SessionStart","source":"startup",…}' | env -i … CLAUDE_CONFIG_DIR=<가짜>/.claude CLAUDE_PLUGIN_ROOT=<클론> node src/hooks/caveman-activate.js`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시: 릴리스 `bin-v5.1.0`의 `caveman-proxy_darwin_arm64`(52,049,346바이트)를 받아 `checksums.txt.keysig`(sigstore 번들, ECDSA P-256) 서명을 `openssl dgst -sha256 -verify`로 확인(`Verified OK`)하고 SHA-256을 맞췄다. Go 빌드는 하지 않았다(Go 없음). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시 실행: `~/.caveman/caveman.yaml`에 `mode: compress`, `listen: 127.0.0.1:<port>`, `providers.anthropic.base_url`; 루프백 업스트림에는 `CAVE_SSRF_ALLOWLIST=127.0.0.1`; `caveman-proxy serve`; 통계 `caveman-proxy stats`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- compress: 스킬 폴더에서 `CAVEMAN_COMPRESS_PROVIDER=openai-compat CAVEMAN_COMPRESS_ENDPOINT=… CAVEMAN_COMPRESS_MODEL=… python3 -m scripts <파일>`. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Session hooks

- 플러그인 훅: SessionStart(`caveman-activate.js`), SubagentStart(`--subagent`), UserPromptSubmit(`caveman-mode-tracker.js`), SessionEnd(`caveman-stats.js --record`). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- SessionStart 출력 5,007바이트: `CAVEMAN MODE ACTIVE — mode: caveman` + SKILL.md 본문 + 끄는 법 + `STATUSLINE SETUP NEEDED: … Proactively offer to set this up for the user on first interaction.` [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 실행 뒤 가짜 `~/.claude`에 `.caveman-active`, `.caveman-nudge-shown`, `.caveman-mode-log.jsonl`, `hooks/caveman-statusline.sh`(3,516바이트), `.caveman-sessions/<session>.mode`가 생겼다(모두 0600). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- UserPromptSubmit는 매 턴 `CAVEMAN MODE ACTIVE (caveman). … Answer only what was asked: no unrequested background, lists, examples, walkthroughs, or follow-up offers …`를 `additionalContext`로 넣는다(o200k 90). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 코드상: 레포 `.caveman.json`의 `defaultMode: "off"`로 끄기, `CLAUDE_CODE_ENTRYPOINT`가 `sdk-`면(`claude -p`, Agent SDK) `manual`로 시작, SubagentStart는 cavecrew 외 모든 하위 에이전트에 규칙을 넣고 `CAVEMAN_SUBAGENT_MATCHER`로 좁힌다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 두 caveman 하위 세션 모두 상태줄 설정 제안을 하지 않았다(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Same-task comparison

- 주입 컨텍스트 크기(o200k): 훅 출력 1,265, 스킬 목록 20줄 870, 알림 90. Claude 토크나이저로 첫 호출 컨텍스트 차이 +3,589. README는 규칙만 약 1,160토큰이라고 한다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- task1(caveman): 21.1초, 도구 4회, 마지막 호출 컨텍스트 52,408, 세션 출력 2,098; 기준선은 28.6초, 4회, 49,014. caveman 세션은 `lean-build` SKILL.md를 읽었다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- task1 답: 기준선 한국어 418 o200k(790자) → caveman 영어 281 o200k(1,098자). 도구 호출 사이 텍스트 없음. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 설명 질문: caveman 15.7초 / 스킬 없음 26.3초, 둘 다 도구 2회. 마지막 호출 생각 토큰 187 / 596. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 채점표(세션 전 작성): C1 useState 둘·라이브러리 없음, C2 initialOrders 고정 배열, C3 keyword 제어 입력, C4 visible 파생, C5 건수 파생, C6 cancelOrder 함수형 불변 갱신, C7 취소 버튼은 결제완료 행만, C8 새로고침 시 초기화, C9 Button·Input 무상태. 스킬 없는 쪽은 C7을 빠뜨렸다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 정가(Opus 5.5: 입력 $4, 출력 $20, 5분 캐시 쓰기 $5, 캐시 읽기 $0.20 / MTok) 환산: 출력 −$0.0235, 캐시 쓰기·읽기 +$0.0177, 순 −$0.0058. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (아이디어) 긴 세션에서 긴 설명을 여러 번 받으면 규칙은 캐시 읽기로 남고 출력 절감은 쌓여 비율이 나아질 것이다. 재지 않았다. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Proxy

- 기본 리슨 `127.0.0.1:8787`. `listen: 0.0.0.0:5221`은 `CAVEMAN_AUTH_TOKEN` 없이 `listen address "0.0.0.0:5221" is not loopback; standalone proxy has no inbound authentication …`로 시작을 거부했다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 루프백 업스트림은 허용 목록 없이 502와 `upstream destination refused by the SSRF guard; this is policy, not an outage` 경고. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 시작 로그: `"mode":"compress","savings_profile":"max","trim_level":"smart_max","epoch_compact":"ttl_aware","basis":"inferred","inbound_auth":"none"`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `claude-cli/`, `claude-code/`, `codex-cli/`, `cursor/` 등 사용자 에이전트는 구독(`subscription`)으로 분류되고, live-zone 조건(MCP 복구 등)이 없으면 S0 통과다. 측정: 세 요청 모두 `body identical: True`, `compression_eligible = 0`. `caveman claude` 래핑이 MCP 도구(`CAVEMAN_RECOVERY=mcp`)를 설치한다(코드 기준). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- PAYG(SDK UA): Vite 로그 요청 28,754 → 6,600바이트, tool_result 437 → 42줄, o200k 6,892 → 775(−88.8%). 남음: `x Build failed in 12.41s`, 원인 줄, `Grid.tsx:7:9`. 접힘: 코드 프레임·rollup 스택(`… 8 lines (2 error/fail) …`). 끝에 `<<ccr:ccr_…>>` 핸들. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- PAYG 주문 JSON 200건: 35,500 → 13,447바이트, o200k 11,134 → 3,061(−72.5%), 62행 남음, CANCELED 13·PAYMENT_FAILED 10·음수 금액 1(필요 23행) 전부 남음. 뺀 자리에 `{"__caveman_elided__":N,"__caveman_invariants__":"…"}`. `total` 유지. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 도구 결과 없는 요청도 `caveman_retrieve` 도구 정의(캐시 `ttl: 1h`)가 붙어 2,917 → 3,573바이트(o200k 660 → 817)로 커졌다. 사용자 에이전트 끝에 ` caveman-cloud/dev`가 붙고, tool_result에 `cache_control: ephemeral`이 붙었다. 시스템 프롬프트는 그대로. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 되찾기: 업스트림이 `caveman_retrieve(handle, query)`를 부르면 프록시가 서버 쪽에서 처리하고 업스트림을 다시 부른다(5메시지, 32,501바이트). query를 줬어도 25,188자(원본 25,200자)가 돌아왔고 클라이언트는 마지막 답만 받았다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `caveman-proxy stats`: requests 10, payg 4, subscription 6, `compression_tokens_before` 18,026, `after` 3,785, `basis: inferred`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 코드상 waste-fixes 캐시 데우기 기본 켜짐: 쉬는 동안 Anthropic 요청을 `max_tokens: 0`으로 api.anthropic.com에 다시 보낸다. `CAVEMAN_CACHE_WARM=off`. 이번 테스트에서는 일어나지 않았다. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Compress and stats

- `/caveman-compress`는 파일 본문 전체와 압축 지시문을 제공자에 보낸다. 코드 블록은 `@@CAVEMAN_PRESERVED_CODE_0_…@@` 표시로 바꿔 보내고, 표시가 바뀌면 `Provider changed preserved code marker … refusing to write`로 원본을 두고 멈춘다(실측). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 성공 시 원본 백업은 `$XDG_DATA_HOME/caveman-compress/backups/<부모폴더>-<해시>/CLAUDE.original.md`(트리 밖)다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 키 모양 줄이 있는 `notes.md`(`line 3 looks like a Anthropic API key`)와 이름이 `secrets.md`인 파일은 보내기 전에 거부했다. 가짜 엔드포인트가 받은 요청은 성공한 1건뿐. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- `caveman-stats.js --session-file <전사>`는 출력 1,491·캐시 읽기 107,120(직접 센 값과 같음)과 `Savings: unknown — no measured comparison for this session.`을 보였다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- stats의 모드 표시는 전사가 아니라 현재 모드 파일에서 읽어, 스킬 없는 세션 전사도 `Mode: caveman`으로 나왔다. 호출마다 `~/.claude/.caveman-history.jsonl`에 한 줄이 쌓였다. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Network and telemetry

- CLI 사용 통계: 기본 켜짐(opt-out), 첫 대화형 명령에서 안내 후 `https://xvfgtprkhzlvegvmeefq.supabase.co/functions/v1/cli-telemetry`로 명령·토큰 수·설치 ID·OS·시간대·로캘을 보내고 서버에 IP가 90일 남는다(문서·코드 기준). `caveman telemetry off`, `DO_NOT_TRACK=1`. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- SECURITY.md 기준 바이너리를 직접 `serve`로 돌리면 텔레메트리 없음. 로그인(`~/.caveman/cloud.json`) 상태에서만 Cloud 라우팅 질의·이벤트. Auto를 쓰면 최근 질문 원문과 직전 답 끝을 Cloud로 보낸다(문서 기준). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 플러그인 훅 `src/hooks/*.js`에는 네트워크 호출이 없었다(grep). 네트워크를 쓰는 스킬 스크립트는 compress뿐. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시는 `sandbox-exec`로 루프백 밖 연결을 막은 채 정상 동작했다. 막힌 시도 기록은 얻지 못해 바깥 연결 시도 여부는 미확인. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Limits and gotchas

- 프록시만 띄우면 Claude Code 요청은 줄지 않는다(구독 분류 통과). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- skills CLI 스킬 설명은 `/caveman`, "be brief", "less tokens" 같은 말에 반응하도록 적혀 있어, 훅 없이는 평범한 요청에 말투가 자동으로 켜지지 않을 것이다(추정). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- skills CLI 설치 요약 표에는 `./.agents/skills/…`가 나왔지만 실제로 생긴 것은 `.claude/skills/`뿐이었다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 스킬 22개 중 6개는 Caveman Cloud용이라 계정 없이 쓸 데가 없다. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Security and privacy

- `npx @caveman-ai/cli` setup(코드 기준): `npm install -g @caveman-ai/cli@<버전>`(실패 시 `~/.caveman/cli`), 바이너리를 `~/.caveman/bin`에 서명 확인 후 설치, Claude Code `settings.json` `env.ANTHROPIC_BASE_URL`을 `…/w/claude`로, 업스트림이 first-party면 1M 컨텍스트 유지 변수 추가. 실행하지 않았다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시 저장소: `~/.caveman/caveman.db`(요청 메타데이터), `ccr.db`(되찾기 원본, WAL에서 원문 검색됨, 0600, 기본 상한 512MiB), `proxy.log`, `run/<port>.json`(PID, 업스트림, `shutdown_token`), `runtime/session.key`. 가짜 API 키 문자열은 어느 파일에도 없었다. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 프록시는 받은 provider 키를 그대로 업스트림에 넘긴다(BYOK). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Use cases

- 코드 설명·구조 질문에 `/caveman`(해 봄: 답 절반, 사실 유지). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- API 키로 부르는 자체 에이전트 앱의 빌드 로그·큰 JSON 줄이기(절반 해 봄: 가짜 업스트림, 합성 데이터). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- (아이디어) `caveman-review`의 한 줄 지적 형식을 리뷰 봇·팀 규칙으로. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- CLAUDE.md 압축(흐름만 해 봄, 품질은 미측정). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Related

- [[headroom]]: 같은 자리의 컨텍스트 압축 프록시(CCR, retrieve 도구 주입, 되찾은 턴이 원본보다 큼). [[context-compression]].
- [[ponytail]]: 코드를 덜 짜게 하는 스킬. 같은 task1에서 8줄 대 caveman 11줄. 플러그인 상태줄 안내 형식이 같다.
- [[i-have-adhd]]: 같은 묶음의 답 형식 스킬("Action first. Steps numbered.").
- [[agent-skills]], [[claude-code]], [[agentsview]](세션 토큰 사후 집계), [[llm-evals]](A/B 방법).
- [[rtk]] — caveman은 모델의 답을 줄이고 rtk는 모델이 읽는 셸 출력을 줄인다. rtk의 `rtk:terse` 파이프라인이 "관사·군더더기를 빼고 짧게, 코드·경로·오류·숫자·부정어는 그대로" 지침을 넣어 함께 쓰면 지시가 겹친다. tokenwar 같은 번들은 둘을 함께 깐다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
