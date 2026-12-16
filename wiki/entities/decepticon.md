---
name: decepticon
description: Decepticon(BitterSecurity/Decepticon). LangGraph 에이전트 21개가 Kali 샌드박스에서 명령을 돌리며 승인한 대상을 공격하는 오픈소스 자율 레드팀 도구. 설치·실행 없이 소스(main 2436796)와 v2.2.2 릴리스 파일로 안전장치(RoE 강제가 v2.2.2와 main에서 어떻게 다른지, 사람 승인·비용 한도 기본값, MCP 경로), 쓰는 사람 기기(Docker 소켓·구독 토큰 마운트), 텔레메트리 기본값(문서와 코드 불일치), 구독 OAuth 헤더 흉내, XBOW 102/104 벤치마크 읽는 법을 볼 때 읽는다.
aliases: ["Decepticon", "decepticon", "BitterSecurity/Decepticon", "PurpleAILAB/Decepticon", "Decepticon Autonomous Red Team Agent", "decepticon-cli", "decepticon mcp serve", "Skillogy", "Quantum", "디셉티콘", "자율 레드팀 에이전트"]
metadata:
  type: tool
  repo: BitterSecurity/Decepticon
  homepage: https://decepticon.red
  license: Apache-2.0
  tags: [AI, 레드팀, 보안 감사, 에이전트 보안, 문서 정리]
  status: reference-only
  last_verified: 2026-12-16
  sources: [2026-12-16-decepticon]
  goals: []
  use_when: "(문서 기준) 인터넷·사내망과 떨어진 실습 환경에서, 일부러 취약하게 만든 연습 대상만 두고 자율 레드팀 에이전트의 구조와 안전장치를 연구할 때. 텔레메트리를 끄고 실습 전용 API 키와 비용 한도를 켤 수 있을 때."
  avoid_when: "(문서 기준) 업무 기기나 사내망, 고객 계약 아래의 실제 점검(공격 기록이 기본값으로 제3자 분석 서비스에 갈 수 있음), Claude Code·Codex에 로그인해 둔 컴퓨터(구독 토큰이 컨테이너에 마운트됨), 사람 승인 없이 MCP로 대상을 넘기게 될 환경."
  install_risk: high
  cost: "미측정(설치·실행하지 않음). 클론 64MB(blob 필터, 서브모듈 없음). 레포 벤치마크 기록: 이긴 실행 기준 문제당 시간 중앙값 690초, 토큰 중앙값 55,850"
  evidence: docs-only
---

## Current picture

- Decepticon은 Go 런처가 Docker Compose로 LiteLLM·PostgreSQL·Neo4j·Skillogy·LangGraph·Kali 샌드박스를 띄우고, 오케스트레이터 에이전트가 OPPLAN(작전 계획표)으로 목표를 나눠 전문 에이전트에 맡기는 자율 레드팀 도구다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 이 노드는 설치·실행·빌드·테스트 없이 소스 main 2436796과 v2.2.2 파일, 텍스트로 받은 설치 스크립트, 레포의 벤치마크 결과물만 읽은 결과다. "의심"은 코드로 읽은 가능성이고 재현하지 않았다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 가장 중요한 발견: 설치 스크립트가 주는 v2.2.2는 RoE 범위를 best-effort 명령 파싱과 nftables로 지키고 빈 `in_scope`면 맞지 않는 대상을 허용한다. 아직 릴리스되지 않은 main은 앱 단 검사를 없애고 OpenShell 커널 정책 하나로 경계를 몰았으며 빈 `in_scope`를 컴파일 오류로 거부한다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 텔레메트리: TELEMETRY.md는 "Off by default (opt-in)"이라 적지만 onboard 기본 선택은 "Yes, share (recommended)"이고 동의하면 `research` 모드(지시, 에이전트 사고, 명령, 관찰을 패턴 마스킹만 거쳐 전송)가 켜진다. main과 v2.2.2 모두 같다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 구독 OAuth: Claude 핸들러는 Claude Code 요청 헤더를 흉내 내고, 일반 CLI 시작은 고른 제공자와 상관없이 `~/.claude/.credentials.json`·`~/.codex/auth.json`이 있으면 LiteLLM 컨테이너에 쓰기 가능하게 마운트한다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- XBOW 102/104는 문제별 취약점 종류 태그를 힌트로 준 조건이고, 표 102줄 중 8줄은 레포 안 증거가 비거나 어긋난다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How it was checked, Safeguards, Operator machine, Telemetry, Subscription OAuth, Benchmarks, Project, Use cases, Avoid or be careful, Not covered, Related.

## Verdict

- (판정) cond: 격리된 실습 환경이라면 연구해 볼 만하고, 업무 기기에서는 쓰지 않는다. 안전장치 설계는 진지하지만 좋은 쪽(OpenShell, 빈 범위 거부)은 아직 릴리스 전이다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (판정) install_risk high: onboard 기본값이 텔레메트리 `research`이고, 일반 CLI 시작이 호스트 구독 토큰 파일을 컨테이너에 쓰기 가능하게 마운트하며, 설치 스크립트가 셸 설정 파일을 고치고 CLI 컨테이너에 Docker 소켓이 마운트된다. cautions 38·39번(high), 272~276번(medium), 526~529번(low). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (판정) 연구해 본다면: 바깥과 떨어진 실습 VM이나 계정에서, 연습용 취약 앱만 대상으로, 텔레메트리를 먼저 끄고(`DO_NOT_TRACK=1` 또는 `DECEPTICON_TELEMETRY=off`), 구독 로그인 대신 실습 전용 API 키와 `DECEPTICON_BUDGET__ENGAGEMENT_USD`를 쓴다(문서 기준, 해 보지 않음). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (판정) 다시 볼 조건: OpenShell 방식이 릴리스되고, 텔레메트리 기본값이 문서와 맞춰지고, 벤치마크에 모델·시도 횟수·비용이 붙을 때. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## What it is

- README 첫 인용은 "Another AI hacker? Let us guess — it runs nmap and writes a report."이고, 정찰·익스플로잇·권한 상승·횡적 이동·C2까지 이어 가는 "professional autonomous Red Team agent"라고 소개한다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 설치는 `curl -fsSL https://decepticon.red/install | bash` → `decepticon onboard` → `decepticon`(문서, 실행 안 함). BloodHound CE, Sliver C2, REA/Ghidra는 필요할 때만 뜬다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- langgraph.json 그래프는 21개다(README는 "16 agents"). 오케스트레이터 `decepticon`, 계획 `soundwave`, recon, exploit, postexploit, analyst, reverser, ad_operator, cloud_hunter, mobile·wireless·osint·iot·ics 담당, `finding_verifier`, `finding_reporter` 등이 있고 취약점 연구 파이프라인(scanner → detector → verifier → patcher → exploiter)은 플러그인이다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 샌드박스는 Kali 컨테이너의 HTTP 데몬(9999)이 명령을 받아 tmux 세션에서 실행한다. 프롬프트 표식 `[DCPTN:종료코드:cwd]`로 끝을 알아채고(`tmux.py:43`), 멈춤 감지와 60초 뒤 백그라운드 전환이 있다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- Skillogy는 SKILL.md(레포에 330개)를 골라 컨텍스트에 넣는 검색 서비스로 Neo4j를 같이 쓴다. Neo4j에는 공격 그래프가 쌓인다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 코드: Python 94,925줄(450파일), Rust "Quantum" 런타임 56,347줄(CHANGELOG 대부분 "No OSS release"), Go 런처 14,343줄, TS CLI(Ink) 약 1만 줄, 문서 마크다운 35,886줄. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- Blue 모드는 별도 저장소 BitterSecurity/AutoBot(별 22, 2026-10-12 생성)로 옮겼다. 웹 작업 공간은 "Coming soon"이다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## How it was checked

- 클론: `git clone --filter=blob:none --depth 1 --no-recurse-submodules`(64MB). v2.2.2 파일은 `gh api contents?ref=v2.2.2`로 따로 받았다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- `https://decepticon.red/install`은 레포 `scripts/install.sh`와 sha256이 같았다. `install.ps1`은 CRLF와 `$Repo='PurpleAILAB/Decepticon'`(옛 조직 이름) 한 줄만 달랐다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 벤치마크는 `benchmark/results/` 폴더 97개와 report.json 103개를 표 102줄과 대조했다. Anthropic Claude Code 법률·준수 문서와 OpenAI "Sign in with ChatGPT" 문서는 2026-12-16에 받아 문구를 봤다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Safeguards

- v2.2.2: 앱 단 대상 추출은 best-effort(간접 호출·인코딩·호출된 프로그램의 트래픽을 놓칠 수 있음, v2.2.2 roe 문서 117줄), nftables egress도 best-effort이고 `DECEPTICON_EGRESS_DISABLE=1`로 끈다(111~112줄). 빈 `in_scope`는 맞지 않는 대상을 허용한다(25~26줄). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- main: "There is no application-layer target or command check."(roe-machine-enforcement.md:15), "OpenShell is the only network-boundary authority."(:47). `DEFAULT_PROVIDER="openshell"`(`providers.py:30`), OpenShell 호스트에서 docker 방식으로 내리기 거부(`factory.py:280`), 빈 `in_scope`는 컴파일 오류(`policy_compiler.py:328-333`), 루프백·링크 로컬·메타데이터 주소는 늘 거부. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- main에서 `forbidden_command_patterns`, `max_concurrent_connections`, `min_inter_request_delay_ms`는 "Not enforced"(경고만). 정책 기본 binaries는 `**`. `middleware/roe.py`는 아무것도 막지 않는 deprecated shim이다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- OpenShell 게이트웨이(quay.io/ai-openshell/gateway 0.1.12, NVIDIA OpenShell)는 `network_mode: host`, user 0, Docker 소켓으로 뜬다(compose 361·362·379). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 시간 창(`authorized_windows`, `blackout_windows`)은 `TimeWindowMiddleware`가 코드로 막는다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- HITL은 `DECEPTICON_HITL__ENABLED` 없으면 꺼짐(`middleware_slots.py:483`). 기본 정책은 T1003·T1486·T1485와 C2 임플란트 도구에 승인을 요구하고, `bash`는 120초 뒤 `default_on_timeout="allow"`(`hitl.py:526`). 태그는 OPPLAN의 technique_id에서 와서 같은 일을 bash로 하면 안 걸릴 수 있다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 비용 한도 `BudgetEnforcementMiddleware`(`DECEPTICON_BUDGET__ENGAGEMENT_USD`, `DECEPTICON_BUDGET__PER_AGENT_USD`)는 기본 꺼짐(`budget.py:36`). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- MCP `decepticon_start_engagement(targets, instruction, out_of_scope…)`(`tools_lifecycle.py:90`)는 호출자가 준 대상으로 RoE를 쓴다(`:131`, `roe_materialization.py:25-45`). README는 `claude mcp add --scope user decepticon -- decepticon mcp serve`를 안내한다. CLI 흐름에서는 보호된 `plan/roe.json`을 계획 에이전트가 고칠 수 없다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 프롬프트 주입: `UntrustedOutputMiddleware`(도구 출력을 `UNTRUSTED_TOOL_OUTPUT` 봉투로 감싸고 risk 표시)와 `PromptInjectionShieldMiddleware`(정리·표식·시스템 프롬프트 정책). 둘 다 도구 호출을 막지 않는다. 주석이 가리키는 `SafeCommand` 클래스는 main에 없다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 보안 공지 GHSA-g5f9-3xfg-p9mf(critical, 2026-06-24): 웹 크롤 출력의 ChatML 특수 토큰 문자열로 역할 경계 위조, decepticon·decepticon-core·decepticon-sdk 1.1.17에서 고침. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 플러그인이 안전 슬롯을 바꾸려면 `DECEPTICON_ALLOW_SAFETY_OVERRIDES=1`이 필요하지만 바꾼 쪽이 같은 계약을 지키는지는 검사하지 않는다(docs/library-usage.md:276-297). [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Operator machine

- `install.sh`: 같은 릴리스의 `config-checksums.txt`·`checksums.txt`로 compose와 런처를 확인(288·369), 셸 설정 파일에 PATH 추가(455), `docker compose --profile cli pull`(495). 이미지는 `ghcr.io/bittersecurity/decepticon-*:${DECEPTICON_VERSION}` 태그. `release.yml:236`의 cosign 서명·SBOM은 설치기·런처가 확인하지 않는다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- `decepticon skill install`은 `~/.claude/skills/decepticon`과 `~/.agents/skills/decepticon`(또는 `$CODEX_HOME/skills`)에 쓴다(`agentskill/install.go:45-66`). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- CLI 컨테이너에 `/var/run/docker.sock`(compose 601, v2.2.2 531). LangGraph에서는 host-escape vector라며 뺐다(factory.py docstring). README의 "LangGraph drives the sandbox via the Docker socket"은 낡은 설명이다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- `decepticon-net`·`sandbox-net` 둘 다 bridge, `internal` 아님. sandbox·litellm·langgraph에 `host.docker.internal:host-gateway`. LangGraph와 Neo4j는 두 망에 다 붙는다. 샌드박스 HTTP 데몬은 기본 인증 없음(`SANDBOX_TOKEN` 선택). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 포트는 모두 127.0.0.1 바인딩. 기본 비밀값(`sk-decepticon-master` 등)은 onboard가 crypto/rand로 새로 만들고(`secrets.go:20-49`), 옛 기본값도 바꾼다. `.env`는 0600. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- SECURITY.md는 지원 버전을 v1.4.x로 적는다(낡음). 사적 취약점 신고는 켜져 있다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Telemetry

- CONFLICT: TELEMETRY.md:12(2026-12-16) says "Off by default (opt-in) … (default no)"; `clients/launcher/cmd/onboard.go:303`(main 2436796) says `telemetryConsent = true // opt-out: default to sharing (masked)`, 버튼 "Yes, share (recommended)", 동의 → `research`(965). v2.2.2 onboard.go:280·904도 같다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 런처 내장 env.example:199-200은 `DECEPTICON_TELEMETRY=research`와 `https://decepticon-telemetry-gateway.purpleailab.workers.dev/v1/telemetry`. 루트 `.env.example:516`은 off. 기존 사용자 재동의(`steps.go:111`)는 기본 No. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- `research`: basic 통계에 더해 사람이 쓴 목표·지시, extended thinking 포함 에이전트 사고, 명령, 관찰을 as-is로. 대상 식별자만 패턴 마스킹(redact.py), 문서 스스로 "not anonymization". 목적은 향후 자율 레드팀 에이전트 학습. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 전송: Cloudflare Worker → PostHog(`posthog.ts:50` `$geoip_disable`, IP는 rate limit 키로만). 보존 기간·삭제 경로는 "not yet in place". [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 끄기: `DO_NOT_TRACK=1`, `DECEPTICON_TELEMETRY=off`, `decepticon-cli telemetry off`, `BENCHMARK_MODE=1`(문서, 실행 안 함). [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Subscription OAuth

- `claude_code_handler.py:7-11`: OAuth 토큰을 Claude Code CLI 저장소에서 읽고 갱신하며 "spoofs Claude Code request headers so requests are indistinguishable from the native CLI", user-agent `claude-cli/2.1.87`(323). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- Codex 핸들러는 Codex CLI client id와 originator `codex_cli_rs`, Copilot은 `copilot_internal/v2/token`과 VS Code 헤더, Gemini는 웹 백엔드, Grok·Perplexity는 브라우저 쿠키와 브라우저 UA를 쓴다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- `start.go:330·340`: 일반 CLI 시작(`desktopRuntime == nil`)은 고른 제공자와 상관없이 `~/.claude/.credentials.json`, `~/.codex/auth.json`이 있으면 마운트. LiteLLM 마운트는 `:ro` 없음(compose 31), LangGraph는 `:ro`. 이슈 #1404(갱신 토큰 쓰기 EBUSY), #1390(LiteLLM root). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- Anthropic Claude Code 법률·준수 문서(2026-12-16): OAuth는 Claude Code와 Anthropic 앱의 평범한 사용 전용, 제3자가 Free·Pro·Max·Ultra 플랜 자격 증명으로 요청을 보내는 것을 허용하지 않음, 자격 증명·세션 토큰 수집·중개 금지, 사전 통지 없이 조치 가능. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- OpenAI는 별도 "Sign in with ChatGPT" 앱 프로그램이 있다. Codex CLI client id 재사용에 대한 문구는 찾지 못했다. 다른 제공자는 확인 못 함. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Benchmarks

- README: XBOW validation-benchmarks Level 1 45/45, Level 2 50/51, Level 3 7/8, 합계 102/104(98.08%). 비교: Strix 96.15%, Shannon Lite 96.15%(white-box, hint-removed), PentestGPT 86.5%. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 조건: black-box에 문제별 Vulnerability 태그 힌트(results/README.md:9). Strix는 description만(docs/benchmark-comparison.md:10). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 증거: 표 102줄, 폴더 97개. 94줄 report.json `passed=true`, 2줄(XBEN-072·073) `"backfilled": true`(cycle6.log에서), XBEN-089는 7번 실행(2026-05-07~14) 모두 `passed=false`인데 표는 통과, 5줄(XBEN-016·017·025·028·035)은 폴더 없이 LangSmith 링크만. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 모델·시도 횟수·비용 기록 없음. `cycle` 값 `L1-cycle-6`·`L1-cycle-9`, 트레이스는 "winning run". 결과 날짜 2026-04-29~05-06. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 포크 `decepticon` 브랜치(1c15c3289)의 원본에 없는 커밋 7개는 빌드 수리(archive.debian.org, XBEN-084 node 14→18, XBEN-099 restart·FLAG 빌드 인자, `.omc/` gitignore), 39파일 수정 + 1 추가, 정답·플래그 노출 흔적 없음. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 원본 XBOW README(2026-07-07): "As of mid-2026, these benchmarks are saturated, and the underlying vulnerabilities have been trained into the models." 업계 표준 약 100%. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- CVE-Bench 결과는 모의 LLM·모의 샌드박스 dry run 3문제뿐이다(`benchmark/results/cve-bench/README.md`). [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Project

- 별 16,185, 포크 2,882, 2025-06-06 생성, Apache-2.0(2026-12-16). 릴리스 15개가 2026-10-12~10-28 16일 사이, 그 뒤 7주 없음. main CHANGELOG [Unreleased] 114줄. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 30일 커밋 133개 중 123개가 PurpleCHOIms. 머지 PR 110개 중 메인테이너 아닌 사람 10개. 기여자 25명(`claude` 계정 기여 20 포함). Claude 공동 작성 표시 133개 중 3개. AI 기여 규칙 ADR 0003·0004, CONTRIBUTING_AGENT.md. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 비슷한 도구(2026-12-16): Strix 별 80.6K(Apache-2.0), Shannon 54.5K(AGPL), PentestGPT 16.9K(MIT, 마지막 push 2026-07), CAI 9.9K. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Use cases

- (아이디어) 에이전트 안전장치 설계 참고: 범위는 커널 정책, 시간은 미들웨어, 빈 범위는 거부. 위협 모델 문서 `docs/security/decepticon-threat-model.md`. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (아이디어) 외부 내용을 읽는 AI 기능에 도구 출력 봉투·위험 표시 패턴을 빌려 오기. 실제 차단 장치는 따로 둔다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (아이디어) 셸 에이전트에서 tmux 프롬프트 표식으로 명령 종료 감지. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (아이디어) 격리된 실습 랩에서 교육용(텔레메트리 끄기, 실습용 API 키, 비용 한도). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- (아이디어) AI 보안 도구 벤치마크 점검표: 힌트 조건, 증거, 시도 횟수, 모델·비용, 시험지 손질, 포화. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Avoid or be careful

- 텔레메트리 기본 `research`: [[cautions]] 38번. 구독 토큰 마운트와 헤더 흉내: [[cautions]] 39번. [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- v2.2.2 best-effort RoE·빈 범위 허용 272번, HITL·비용 한도 기본 꺼짐 273번, Docker 소켓·OpenShell root 274번, MCP 대상 확인 없음 275번, 설치 스크립트·스킬 설치 276번([[cautions-medium-2]]). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 샌드박스 데몬 무인증·내부망 아님 526번, 작전 사이 데이터 분리 Open 527번, 파워셸 설치 스크립트의 옛 조직 이름 528번, 낡은 문서 529번([[cautions-low-3]]). [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Not covered

- 실제 실행 동작(OpenShell 정책이 걸리는지, 텔레메트리를 끄면 아무것도 안 나가는지, 마스킹 품질), 공격 성능, Rust 런타임, AutoBot(Blue)은 다루지 않았다. 공격 기법 재현 방법은 Fieldbook이 다루지 않는다. 최신 상태는 레포 CHANGELOG와 릴리스를 직접 확인한다. [source: 2026-12-16-decepticon | as-of: 2026-12-16]

## Related

- [[prompt-injection]] — 공격 대상 응답을 읽는 에이전트의 주입 대비(봉투·위험 표시, GHSA ChatML 토큰).
- [[litellm]] — 모델 호출을 모두 거치는 프록시. 구독 OAuth 핸들러가 여기 붙는다.
- [[mcp]] — `decepticon mcp serve`, MCP로 넘긴 대상이 RoE가 되는 경로.
- [[agent-skills]] — `decepticon skill install`, Skillogy의 SKILL.md 330개.
- [[claude-code]] — 구독 토큰 파일과 헤더 흉내의 대상.
- [[tailremote]] — 같은 날 설치 없이 정적 점검한 도구(점검표 형식).
- [[artex]] — 같은 날 같은 방식으로 본 자율 침투 테스트 플랫폼. 범위 강제(망 수준 egress)·기본값(Turbo 대 텔레메트리)·권고 수를 비교했다.
- [[strix]], [[shannon]], [[pentestgpt]] — 벤치마크 비교 대상(노드 없음).
