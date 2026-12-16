---
name: artex
description: ARTEX(BaaRai/ARTEX). 원작자(Autumn-27)가 남용을 이유로 닫은 날 다른 계정이 이어 올린 AGPL 자율 침투 테스트 플랫폼. planner·worker 에이전트가 작업마다 만든 컨테이너에서 명령을 돌리고, egress 프록시가 운영자가 승인한 범위만 연다. 설치·실행 없이 소스(main e9d4217)와 v0.7.2로 안전장치(망 수준 범위 강제, 가로채기 규칙, 대상 게이트, 문서와 반대인 Turbo 기본값), 쓰는 사람 기기(Docker 소켓, root 패널, MITM CA, 브라우저 확장, 설치 스크립트), 밖으로 나가는 데이터, 공급망(SHA256SUMS·빌드 증명 직접 확인), 보안 권고 58건, Decepticon과의 비교를 볼 때 읽는다.
aliases: ["ARTEX", "artex", "BaaRai/ARTEX", "Autumn-27/ARTEX", "github.com/Autumn-27/artex", "artex-runner", "artex-worker", "artex-egress-proxy", "artex-mcp-server", "Turbo mode", "Norma SDK", "BaaRai/Norma", "자율 침투 테스트 플랫폼", "아르텍스"]
metadata:
  type: tool
  repo: BaaRai/ARTEX
  homepage: https://github.com/BaaRai/ARTEX
  license: AGPL-3.0
  tags: [AI, 레드팀, 보안 감사, 에이전트 보안, 문서 정리]
  status: reference-only
  last_verified: 2026-12-16
  sources: [2026-12-16-artex]
  goals: []
  use_when: "(문서 기준) 인터넷·사내망과 떨어진 실습 VM에서, 일부러 취약하게 만든 연습 앱만 Task Scope로 승인하고 자율 침투 에이전트의 구조와 망 수준 범위 강제를 연구할 때. 새 작업마다 Turbo를 끄고 토큰·턴 예산을 정할 수 있을 때. 에이전트 egress·승인 기록 설계의 참고서로 코드와 docs/SANDBOX.md를 읽을 때."
  avoid_when: "(문서 기준) 업무 기기나 사내망, 고객 계약 아래의 실제 점검(대상 응답이 모두 LLM 공급자로 감), 0.7.1 이하 판이나 GHCR compose 기본 태그(0.7.1), 평소 쓰는 브라우저 프로필(디버거 권한 확장, MITM CA), 출처와 유지 주체를 따져야 하는 도입(원작자가 남용을 이유로 닫은 프로젝트의 재게시)."
  install_risk: high
  cost: "미측정(설치·실행하지 않음). 클론 42MB(blob 필터, 서브모듈 없음). 토큰·턴 예산은 환경 변수를 비우면 무제한"
  evidence: docs-only
---

## Current picture

- ARTEX는 Go 바이너리 하나(Next.js 화면 go:embed, REST API, 에이전트 엔진, MITM 녹화 프록시)와 PostgreSQL, Docker 소켓을 가진 runner로 이루어진 자율 침투 테스트 플랫폼이다. 작업마다 runner가 worker 컨테이너와 egress 프록시를 만든다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 이 노드는 설치·빌드·실행·이미지 pull 없이 소스 main e9d4217, v0.7.2 파일(`gh api`), 텍스트로 받은 설치 스크립트, GitHub 보안 권고 API, 릴리스 체크섬·빌드 증명만 확인한 결과다. "의심"은 코드로 읽은 가능성이고 재현하지 않았다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 가장 중요한 발견: 범위는 작업 egress 프록시가 `approved_by_operator=true`인 범위만 열어 망 수준에서 지킨다(빈 범위면 전부 거부, 에이전트가 더한 범위는 커버리지 전용). v0.7.2에 이미 들어 있다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 반면 Turbo(작업의 승인 요청을 사람 대신 수락)는 README·화면 안내·DB 기본값이 "off by default"인데 코드 기본값은 켜짐이다(`server/server.go:2095`, `create-task-sheet.reducer.ts:123`, `orchestration.go:383`, MCP `artex_create_task`도 켜짐). 2026-12-12 커밋 782f13fd, v0.7.2 포함. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 보안 권고 58건(critical 5, high 26, medium 20, low 7, 2026-11-05~12-14, 39건 외부 제보, CVE 없음). 대상 페이지 문장으로 패널 RCE(GHSA-9fqx), Monitor 도구 샌드박스 우회(GHSA-cwmr, v0.7.2에서 고침)가 있었다. [source: 2026-12-16-artex | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How it was checked, Safeguards, Turbo, Operator machine, Egress and telemetry, Supply chain, Prompt injection, Project, Compared with Decepticon, Use cases, Avoid or be careful, Not covered, Related.

## Verdict

- (판정) cond: 격리된 실습 환경에서 Turbo를 끄고 연구용으로만 보고, 업무 기기와 사내망에서는 쓰지 않는다. 망 수준 범위 강제는 이 분야에서 본 것 중 가장 단단하지만 그 안쪽 사람 확인은 기본값에서 대부분 빠져 있다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- (판정) install_risk high: Turbo 기본 켜짐(문서와 반대), 6주 동안 권고 58건(critical 5), 패널 root·인터넷 망·runner 토큰과 runner의 Docker 소켓, 리눅스 설치 스크립트의 검증 없는 get.docker.com 실행과 docker 그룹 추가. cautions 40·41번(high), 277~279번(medium), 530~533번(low). [source: 2026-12-16-artex | as-of: 2026-12-16]
- (판정) 연구해 본다면: 바깥과 떨어진 실습 VM, 연습용 취약 앱만 Task Scope로 승인, 새 작업 창에서 Turbo 끄기(API는 `"turbo": false`), `ARTEX_TASK_BUDGET_TOKENS`·`TURNS` 지정, v0.7.2 이상, 로컬 Ollama나 실습 전용 키(문서 기준, 해 보지 않음). [source: 2026-12-16-artex | as-of: 2026-12-16]
- (판정) 다시 볼 조건: Turbo 기본값이 문서와 맞춰지고, 권고 흐름이 잦아들고, 패널이 root 권한과 인터넷 망을 내려놓을 때. [source: 2026-12-16-artex | as-of: 2026-12-16]

## What it is

- GitHub 설명 "Community continuation of Autumn-27/ARTEX, AGPL-3.0." 2026-10-08T21:14Z 생성, GitHub 포크가 아닌 새 저장소(부모 없음). 별 43,097, 포크 15,493(2026-12-16). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 엔진: 이벤트 기반 planner → intent → worker → write-back. 회사 단위로 작업끼리 공유하는 자산 그래프와 작업마다의 탐색 그래프를 앵커로 잇는다(README:146-191). worker는 다른 worker 실행 기록을 검색한다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 에이전트 루프는 Norma SDK(원작자 것, Apache-2.0)를 포크한 BaaRai/Norma v0.4.14를 `go.mod:79` replace로 쓴다. 모듈 이름은 `github.com/Autumn-27/artex` 그대로. CHANGELOG 0.4.0 "First release of this fork. The engine underneath is still upstream's". [source: 2026-12-16-artex | as-of: 2026-12-16]
- MITM 녹화 프록시(127.0.0.1:8788, 자체 CA)와 브라우저 확장이 사람이 누른 요청을 에이전트에 넘긴다. 텔레그램 봇(조회·멈춤·승인 버튼), MCP 서버(`artex_create_task` 등), 알림 8종(DingTalk, 이메일, Feishu, Slack, Teams, Telegram, 웹훅, WeCom). [source: 2026-12-16-artex | as-of: 2026-12-16]
- LLM: anthropic, openai, openai-responses, ollama(키 없음), bedrock-gateway(README:650-653). 웹 그래프는 `@xyflow/react`. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 코드: Go 비테스트 171,707줄, 테스트 191,852줄, web/src 타입스크립트 281파일 74,873줄. README에 데모 영상은 없다. [source: 2026-12-16-artex | as-of: 2026-12-16]

## How it was checked

- 클론 `git clone --filter=blob:none --depth 1 --no-recurse-submodules`(42MB). main e9d4217은 v0.7.2보다 50커밋 앞. 핵심 세 곳(`db/task_scope_egress.go:112`, `agent/session.go:27`, `server/server.go:2087` Turbo 기본값)은 v0.7.2 파일과 같았다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- main의 `install.sh`·`update.sh`를 raw 주소로 받아 클론 파일과 sha256 일치 확인(실행 안 함). [source: 2026-12-16-artex | as-of: 2026-12-16]
- `artex-0.7.2-linux-arm64.zip`과 SHA256SUMS를 받아 체크섬 OK, `gh attestation verify --repo BaaRai/ARTEX` exit 0(sourceRepositoryRef refs/tags/v0.7.2, signer `.github/workflows/release.yml@refs/tags/v0.7.2`, github-hosted). 풀지 않고 삭제. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Safeguards

- `ARTEX_SANDBOX`는 비면 required(`sandbox/types.go:224-235`). worker는 internal 작업 망(게이트웨이 격리, `sandbox/docker.go:395-431`)에만 붙고, uid 10001, ReadonlyRootfs, CapDrop ALL, no-new-privileges, pids 512, /workspace만(`docker.go:1516-1538`). nmap은 SOCKS5 connect shim, raw 스캔 거부. [source: 2026-12-16-artex | as-of: 2026-12-16]
- egress 프록시: 도메인 접미사·CIDR 허용 목록, 목록에 없으면 거부(`sandbox/policy.go:478-505`). 범위는 `approved_by_operator=true AND expanded=false`만(`db/task_scope_egress.go:112`). `add_task_scope`·자동 범위는 커버리지 전용(`agent/tools_insert.go:561`, docs/SANDBOX.md:264 "No scope drift"). 루프백·RFC1918·링크 로컬·메타데이터·내부 Docker 망은 늘 거부. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 가로채기 규칙: 우선순위 순 첫 매치(`intercept/intercept.go:979-1013`). 기본 deny 20여 개(`db/db.go:570-720`, `865-945`), ask는 "[built-in] Pipe into a shell" 하나(1800초 뒤 deny, `db.go:975-998`), 지속 변경(custom tool·MCP·skill) ask는 HumanOnly(`db/intercept_persistence_seed.go:11-49`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 규칙에 안 걸리면 LLM judge, judge 기본 꺼짐(`intercept.go:694`)이면 허용(`guard/guard.go:251-256`, `intercept.go:782-790`). planner·main agent는 [built-in] deny와 대상 게이트만(`guard.go:52-60`). guard.go:4-5 "The RoE authorization-scope mechanism was removed". [source: 2026-12-16-artex | as-of: 2026-12-16]
- 대상 게이트 기본 auto: 회사나 자산 규칙을 붙인 작업만 켜짐(`db/tasks.go:313-319`). 자산 차단 기본 .gov·.gov.cn·.edu·.edu.cn(`db.go:403-425`), 게이트 예외 pypi·npm·debian(`db/target_pins.go:704-722`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 예산 `ARTEX_TASK_BUDGET_TOKENS/TURNS`, `ARTEX_INTENT_BUDGET_*`는 비거나 0이면 무제한(`agent/budget.go:92-101`). noise governor는 `ARTEX_NOISE_PROFILE`을 정해야 동작(`server.go:4406`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- interactive shell(기본 꺼짐)을 켜면 `shell_send` 입력은 argv·pipe 규칙이 안 본다(docker-compose.yml:108-111). [source: 2026-12-16-artex | as-of: 2026-12-16]

## Turbo

- CONFLICT: README.md:307, CHANGELOG.md:80, `db/schema.sql:585-587`(DEFAULT false), `page.tsx:3718`("Off by default."), reducer.ts:64 주석 say off; `server/server.go:2095` `Turbo: req.Turbo == nil || *req.Turbo`, `create-task-sheet.reducer.ts:123` `turbo: true`, `server/orchestration.go:383` spawn_task Turbo true, `web/src/lib/types.ts:50` "on by default" say on(main e9d4217, v0.7.2 server.go:2087 같음). [source: 2026-12-16-artex | as-of: 2026-12-16]
- CONFLICT: docs/MCP_SERVER.md:18-21 "No approval bypass: approvals remain human-only"; `cmd/artex-mcp-server/main.go:285-309` `artex_create_task`는 name·description·goal·task_mode·coverage_profile만 보내 Turbo 켜짐, 범위 없어 대상 게이트 꺼짐(승인 범위가 없어 egress는 거부). [source: 2026-12-16-artex | as-of: 2026-12-16]
- Turbo가 대신 수락: deny 규칙과 겹치지 않는 ask(기본 "Pipe into a shell" 포함)와 대상 게이트 요청(`intercept.go:1278-1290`). 남는 것: deny와 겹친 ask(HumanOnly, `intercept.go:998-1004`)와 지속 변경 승인(`db/turbo.go:25-36`). egress 범위는 못 연다(SANDBOX.md:346-352). docs/XBOW_BENCHMARK.md:10 "Unattended Turbo by default". [source: 2026-12-16-artex | as-of: 2026-12-16]

## Operator machine

- `install.sh:116-131` 리눅스에 Docker가 없으면 묻고(기본 y) 설치, `:150-152` `curl -fsSL https://get.docker.com | sh`(고정·체크섬 없음), `:120` `sudo usermod -aG docker $USER`. macOS는 Docker Desktop 안내 후 멈춤(`:134`). 셸 설정 파일은 안 건드림. 로컬 모드는 root 필요(`:340-347`), postgres 태그만(`:358`), `npm ci --ignore-scripts`(`:397`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- Docker 소켓은 runner만(compose:151): cap_drop ALL + CHOWN, runner-net(internal)만, API exec·kill·delete·mcp·health 5개, Bearer 토큰(`sandbox/runner.go:55-59`). MCP 컨테이너 이미지는 runner 관리자 설정이 고름. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 패널: 서버 root, 에이전트 uid 10001, cap_drop 없음(compose:47-48 no-new-privileges만), default(인터넷)·runner-net·capture-net에 붙음(compose:54-61). 포트 8787은 `${ARTEX_BIND_ADDR:-127.0.0.1}`, 8788은 127.0.0.1 고정. [source: 2026-12-16-artex | as-of: 2026-12-16]
- MITM CA `data/traffic/_ca/mitmproxy-ca.pem` 0600(`traffic/ca.go:24-26`), 호스트 CA 설치 코드 없음, worker에는 읽기 전용. 브라우저 확장 `manifest.json:6-7` debugger·storage·tabs·`<all_urls>`, 토큰을 chrome.storage.local에(`background.js:39-40`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 비밀값 AES-256-GCM, AAD "<table>.<column>"(`db/secrets.go:24`), keys/secret.key 0600 O_EXCL(`:364`), 키 디렉터리 0700. 인증 bcrypt, Bearer 헤더만, 관리자 비번 전 setup token은 stderr에만(`server/auth.go:829-873`). 프록시 뒤에는 `ARTEX_TRUSTED_PROXIES` 필요. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 텔레그램 브리지: 허용 목록 비면 아무 채팅도 안 받음, 승인 버튼 30분·1회, 텍스트 발췌 기본 꺼짐, 롱 폴링(docs/chat-bridge.md). 명령 아닌 메시지는 main agent로. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Egress and telemetry

- 텔레메트리·분석 SDK 코드 없음(posthog·sentry·segment 등 grep 0). 업데이트 확인은 `ARTEX_UPDATE_CHECK=1`일 때만 24시간마다 api.github.com, User-Agent만(`server/update_check.go:15-22`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 웹 검색 기본 꺼짐(`server/manager.go:639`, 켜면 기본 ddgs), 트래픽 녹화·LLM 기록 기본 꺼짐(`:635-637`), api.ipify.org는 전역 프록시 시험 때만, DNSLog는 설정한 것만(`server/dnslog.go`, 공용 대체 없음), nuclei 템플릿 커밋 고정 내장. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 기본 외부 전송은 공격 대상과 설정한 LLM 공급자(작업 목표, 대상 응답, 찾은 자격 증명 조각이 프롬프트로). 레포 이슈 봇은 DeepSeek API로 이슈·PR 첫 답과 라벨(`.github/scripts/bot.sh:26-35`). [source: 2026-12-16-artex | as-of: 2026-12-16]

## Supply chain

- release.yml: SHA256SUMS(`:100`), syft SBOM(`:107-124`), zip 빌드 증명(`:125-127`), 이미지 buildx provenance·SBOM(`:202-203`), cosign 없음. Actions는 SHA 고정(`:92`의 버전 주석 불일치 하나). [source: 2026-12-16-artex | as-of: 2026-12-16]
- Dockerfile 베이스 다이제스트 고정, 도구 sha256 확인, sqlmap·nuclei-templates 커밋 고정, pip 버전만(해시 없음), npm -g 버전만. Dependabot은 docker·github-actions만, Go는 CI govulncheck. [source: 2026-12-16-artex | as-of: 2026-12-16]
- `docker-compose.ghcr.yml:44` 등 이미지 태그만 `${ARTEX_IMAGE_TAG:-0.7.1}`(다이제스트 없음, 기본이 최신 아님). Ghidra 오버레이는 제3자 이미지 다이제스트 고정, internal 망만. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Prompt injection

- 도구 결과는 Norma `harness/untrusted.go`가 crypto/rand 16 hex nonce 표식으로 감싸고 같은 표식을 무력화, 사실·발견은 `[[ARTEX_DATA nonce=...]]` 봉투(`agent/data_envelope.go`). 기본 켬(`agent/untrusted_boundary.go:13-23`, planner·worker·chat·main agent). 주석: "advisory to the model ... cannot stop a model from following it"(`data_envelope.go:11-16`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- GHSA-9fqx-7xv3-gj58(critical, 2026-12-01, ≤0.7.0): 대상 페이지 문장 → WebFetch → 모델 → Bash로 패널 컨테이너에서 임의 명령, transcript 0644 읽기, 공유 exec-home 오염. 0.7.1에서 고침. [source: 2026-12-16-artex | as-of: 2026-12-16]
- GHSA-cwmr-cqr4-9f2p(critical, 2026-12-14, ≤0.7.1): sandbox required에서도 Norma Monitor 도구가 패널 프로세스에서 셸 실행. 지금 `agent/session.go:11-29`가 샌드박스 모드면 DisableBackgroundTasks. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Project

- 원작 Autumn-27/ARTEX는 404. 원작자 프로필 README 커밋 d56547d0(2026-10-08T10:50Z) "ARTEX 安全声明": 악의적 행위자가 공격에 썼다, 작가와 무관, 업데이트 중단·비공개 전환. 약 10시간 뒤 BaaRai/ARTEX 생성. 10-23 개인 이메일 제거로 이력 다시 쓰기(README:1053). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 원작자: 팔로워 2,707, ScopeSentry(별 2,962), Norma(별 340) 공개 유지. CHANGELOG.md:182 PoC 파일 백신 탐지로 "저장소가 트로이 목마" 신고가 반복돼 php2shell 스킬 제거. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 커밋 2,984(새 저장소 뒤 2,527, 최근 30일 2,114). 최근 500커밋 엿새, merge 167, BaaRai 311, AI 공동 작성 표시 비merge 333개 중 33개(Claude Opus 5.5 30). 기여자 171, 30일 머지 PR 730 중 517 외부, 이슈 293 중 202 닫힘. AI 기여 규칙·AGENTS.md 없음. stargazers API 404. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 벤치마크 점수 주장 없음. docs/XBOW_BENCHMARK.md는 하네스 설명만. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Compared with Decepticon

- 범위: ARTEX는 지금 릴리스에 망 수준 egress(운영자 승인만, 빈 범위 거부), [[decepticon]] v2.2.2는 best-effort 파싱·nftables에 빈 범위 허용(OpenShell은 main만). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 문서와 반대인 기본값: ARTEX는 Turbo(사람 승인이 빠짐), Decepticon은 텔레메트리(공격 기록이 밖으로). 텔레메트리는 ARTEX 없음. 구독 로그인 토큰은 ARTEX가 읽지 않음. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 권고: ARTEX 58건(외부 제보 39), Decepticon 1건과 위협 모델 문서. 별 대비 포크 36% 대 18%. 라이선스 AGPL-3.0 대 Apache-2.0. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Use cases

- (아이디어) 에이전트 egress 설계 참고: 제안 범위와 승인 범위를 다른 칸에 두고 승인한 칸만 망에서 연다, 빈 범위면 전부 거부(docs/SANDBOX.md, `db/task_scope_egress.go`, `sandbox/policy.go`). [source: 2026-12-16-artex | as-of: 2026-12-16]
- (아이디어) 사람 승인 기록 화면: 결정마다 human·rule·model·system·turbo를 남기고 대기 요청을 따로 묶는다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- (아이디어) 안전 스위치 기본값 테스트: 문서·화면 글자·DB·API·하위 작업 기본값을 한 번에 비교. [source: 2026-12-16-artex | as-of: 2026-12-16]
- (아이디어) 외부 내용을 읽는 AI 기능의 위협 사례집으로 권고 58건을 쓴다. [source: 2026-12-16-artex | as-of: 2026-12-16]
- (아이디어) 격리된 실습 랩 교육용(Turbo 끄기, 예산 지정, 로컬 모델). [source: 2026-12-16-artex | as-of: 2026-12-16]

## Avoid or be careful

- Turbo 기본 켜짐(문서와 반대): [[cautions]] 40번. 권고 58건과 0.7.1 이하·GHCR 기본 태그: [[cautions]] 41번. [source: 2026-12-16-artex | as-of: 2026-12-16]
- 규칙 밖 허용·대상 게이트·예산 무제한 277번, 패널 root·runner 소켓 연쇄 278번, 리눅스 설치 스크립트 279번([[cautions-medium-2]]). [source: 2026-12-16-artex | as-of: 2026-12-16]
- 브라우저 확장·MITM CA 530번, GHCR 태그·cosign 없음·pip 해시 531번, 이슈 봇 DeepSeek 전송 532번, interactive shell 규칙 우회 533번([[cautions-low-3]]). [source: 2026-12-16-artex | as-of: 2026-12-16]

## Not covered

- 실제 실행 동작(egress 프록시와 늘 거부 목록이 새지 않는지, judge 품질, 기본 규칙이 걸리는 빈도), 공격 성능, 메인테이너와 원작자의 관계, 원작자 성명이 말한 남용 사례는 다루지 않았다. 공격 기법 재현 방법은 Fieldbook이 다루지 않는다. 권고가 계속 나오는 프로젝트라 최신 상태는 레포 Security 탭과 릴리스를 직접 확인한다. [source: 2026-12-16-artex | as-of: 2026-12-16]

## Related

- [[decepticon]] — 같은 날 같은 방식으로 본 자율 레드팀 도구. 범위 강제·기본값·권고를 비교했다.
- [[agent-egress]] — 운영자 승인 범위만 여는 작업별 egress 프록시와 늘 거부 목록.
- [[prompt-injection]] — 표식이 켜진 채 대상 페이지 문장으로 패널 RCE까지 간 GHSA-9fqx.
- [[mcp]] — `artex-mcp-server`가 만든 작업이 Turbo 켜짐으로 시작하는 경로.
- [[tailremote]] — 설치 없이 정적 점검한 도구(점검표 형식).
