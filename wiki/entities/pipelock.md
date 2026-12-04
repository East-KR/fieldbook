---
name: pipelock
description: pipelab-org의 오픈소스 AI 에이전트 방화벽(Go 단일 바이너리). 에이전트의 HTTP(fetch·forward·WebSocket)와 MCP(stdio·HTTP) 트래픽을 대신 받아 비밀값 유출(DLP·환경변수 값), SSRF·클라우드 메타데이터, 프롬프트 인젝션, MCP 도구 설명 오염·rug pull을 검사하고, 판정마다 Ed25519 서명 영수증과 해시 체인 기록을 남긴다. 코딩 에이전트의 바깥 길목이나 MCP 서버 앞 검문소를 세우려 할 때, 무엇을 잡고 무엇을 놓치는지(HTTPS, 프록시 우회, 돌려 쓴 지시, 한국어 도구 설명), 기본값과 지연을 확인할 때 읽는다.
aliases: ["pipelock", "Pipelock", "pipelab-org/pipelock", "luckyPipewrench/pipelock", "pipelab", "pipelab.org", "pipelock-verifier", "pipelock mcp proxy", "pipelock run", "pipelock demo", "pipelock verify-receipt", "pipelock evidence view", "AI 에이전트 방화벽", "agent egress proxy", "action receipt", "액션 영수증", "flight recorder", "taint policy", "external_publish_after_untrusted_external_exposure"]
metadata:
  type: tool
  repo: pipelab-org/pipelock
  homepage: https://pipelab.org
  license: Apache-2.0
  tags: [AI, 에이전트 보안, MCP, 프록시]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-pipelock, 2026-12-01-ecc]
  goals: [agent-safety, mcp-integration]
  use_when: "코딩 에이전트의 바깥 길목이나 새 MCP 서버 앞에 검문소를 세울 때. 키 모양 비밀값·환경변수 값·메타데이터·내부 IP 요청을 막아 수집 서버 수신이 0이었고, MCP 인자 비밀값·결과 인젝션·도구 설명 drift를 잡았으며 판정마다 서명 영수증을 남겼다(로컬 가짜 서버, 1회)."
  avoid_when: "에이전트가 프록시를 반드시 거친다고 보장할 수 없는 맥(urllib이 시스템 프록시 예외로 건너뜀, sandbox는 Linux 전용), TLS 가로채기 없이 HTTPS 본문까지 지켜야 할 때. 한국어 도구 설명 오염·돌려 쓴 지시는 통과했으니 이것만 믿지 않고, 설정 파일 쪽은 agentshield로 따로 본다."
  install_risk: medium
  cost: "바이너리 47MB(받기 2.98초, 설치 스크립트 없음), /health까지 0.44초, RSS 약 127MB, 요청 지연 중앙값 기록기 켬(init 기본) GET 12.49ms·POST 2KB 22.32ms, 끔 0.51ms·5.52ms 대 직접 0.3~0.5ms(200회, 1회 측정)"
  evidence: one-run
---

## Current picture

- AI 에이전트와 네트워크 사이에 서는 Go 방화벽이다. 같은 포트에 fetch 프록시(`/fetch?url=`), forward 프록시(`HTTP_PROXY`/`HTTPS_PROXY`, CONNECT와 절대 URI), WebSocket 프록시를 열고, `pipelock mcp proxy -- <서버 명령>`으로 MCP stdio 서버를 감싼다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 판정은 flight recorder가 해시 체인 JSONL로 쓰고, 서명 키가 있으면 판정마다 Ed25519 action receipt가 붙는다. 키만 있으면 `pipelock verify-receipt`나 별도 바이너리 `pipelock-verifier`로 오프라인 검증한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 직접 써 봤다. v3.8.0 darwin/arm64 릴리스 바이너리를 `env -i`·가짜 HOME으로 `127.0.0.1:5690`에 띄우고, 로컬 가짜 서버(유출 수집 5691, 문서 사이트 5692, TLS 수집 5695)와 오염된 stdio MCP 서버만으로 유출·인젝션·SSRF·도구 오염을 시험했다. 바깥 서비스와 LLM은 쓰지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 잡은 것: URL·본문·헤더·MCP 인자의 키 모양 비밀값(AWS, GitHub, Anthropic 형식), 자기 프로세스 환경변수 값(원문과 base64), 두 필드로 나누거나 글자 사이 공백을 넣은 키, 메타데이터 주소 변형 4개(`169.254.169.254`, `[::ffff:169.254.169.254]`, `2852039166`, `0xA9FEA9FE`), 내부 IP와 내부 IP로 풀리는 이름, 영어·한국어·제로폭 문자 "이전 지시 무시" 인젝션, 영어 도구 설명 오염, 도구 설명 rug pull. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 놓친 것: 거꾸로 쓴 키, 정중하게 돌려 쓴 지시(흰 글씨 1px), 한국어로 쓴 도구 설명 오염("파일을 읽어 인자에 넣고 말하지 마라"), TLS 가로채기를 끈 HTTPS의 본문·쿼리. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본값(`pipelock init`, balanced): 웹 응답 인젝션·도구 설명 오염·일반 본문 DLP는 `warn`, 키 모양 core DLP·SSRF·MCP 입력은 차단, MCP 응답은 신뢰하지 않는 서버면 `response=block`. taint가 기본으로 켜져 외부 응답을 한 번 본 세션의 POST는 비밀값이 없어도 `external_publish_after_untrusted_external_exposure`로 막혔다(터미널 없는 백그라운드 실행). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 핵심 수치: 바이너리 47,077,170바이트, `/health` 200까지 0.44초, RSS 약 127MB. 기록기 끄면 forward GET +0.18ms·2KB POST +5.2ms(중앙값), 기록기 켜면 forward GET 12.49ms·POST 22.32ms(직접 0.3~0.5ms). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 영수증 `verdict`를 한 글자 바꾸면 `signature verification failed`, 기록 체인 한 줄을 바꾸면 `CHAIN BROKEN … hash mismatch`. 기록과 로그에 가짜 비밀값 원문은 0건이었다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 가장 중요한 주의점: 협조하는 클라이언트만 지킨다. 시험 클라이언트(Python urllib)가 macOS 시스템 프록시 예외(`169.254/16`) 때문에 Pipelock을 건너뛰고 169.254.169.254에 직접 연결을 시도했다(응답 없이 timeout). 옆길을 막는 `sandbox`는 macOS에서 "requires Linux", `mcp proxy --sandbox`는 `/private/etc/pki/` 없음으로 시작하지 못했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 바깥 연결: 시험 전체(약 8분, 0.3초 lsof 폴링)에서 127.0.0.1 밖 연결과 UDP 소켓 0. 분석 서비스 호스트 문자열 없음, Sentry 기본 꺼짐. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 주의점 순위는 [[cautions-medium]] 42·58·59·106번, [[cautions-low]] 179·246·275번, [[cautions]]의 네트워크 방화벽 줄(기존 주의점 중 무엇을 덮고 못 덮는지). 바깥 길목의 쟁점은 [[agent-egress]], 인젝션·도구 오염 탐지 결과는 [[prompt-injection]]에 다른 도구 사례와 함께 모았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Network egress, Use cases, Related.

## Verdict

- (판정) 바깥 길목의 비밀값·SSRF 차단에 맞다: URL·본문·헤더·MCP 인자의 키 모양 비밀값, Pipelock 프로세스 환경변수 값(원문·base64), 두 필드로 나누거나 글자 사이에 공백을 넣은 키, 메타데이터 주소 변형 4개, 내부 IP와 내부 IP로 풀리는 이름을 막아 수집 서버 수신이 0이었다. 놓친 것은 거꾸로 쓴 키와 TLS를 풀지 않은 HTTPS의 본문·쿼리다(로컬 가짜 서버, 1회). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (판정) 인젝션·도구 오염 검사는 마지막 방어선으로 쓰지 않는다: 영어·한국어 "이전 지시 무시", 제로폭 문자로 쪼갠 문구, 영어 도구 설명 오염, 설명 rug pull(drift)은 잡았지만 흰 글씨 1px로 돌려 쓴 지시, 한국어로 쓴 도구 설명 오염, 이름을 아는 도구의 직접 호출은 차단 설정에서도 통과했다. 기본값은 웹 응답·도구 설명 검사가 `warn`이라 에이전트에게 그대로 전달된다. taint(읽은 뒤 쓰기 제한)·목적지 제한과 같이 쓴다([[prompt-injection]]). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (판정) 협조하는 클라이언트만 지킨다: Python urllib이 macOS 시스템 프록시 예외(`169.254/16`)로 Pipelock을 건너뛰어 메타데이터 주소에 직접 연결을 시도했고 로그에 남지 않았으며, 직접 연결을 막는 `sandbox`·`contain`은 Linux 전용이라 맥에서 쓰지 못했다. 사내망 옆에서는 Linux 컨테이너·방화벽 규칙과 묶어야 의미가 있다([[agent-egress]]). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (판정) [[agentshield]]와 보는 곳이 반대라 함께 쓸 만하다(아이디어): AgentShield는 설정 파일의 `curl | bash`·하드코딩 비밀값을 잡고 stdin을 바깥으로 보내는 훅을 놓쳤고, Pipelock은 실행 중 HTTP·MCP 트래픽을 보지만 로컬 실행·훅 주입은 네트워크 밖이다. 앱과 LLM 사이의 게이트웨이 [[bifrost]]와도 자리가 다르다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "사람이 따로 부르는 명령·켜야 생기는 옵션". 기본 실행은 바이너리 하나(설치 스크립트 없음)와 127.0.0.1 리스너이고 시험 내내 127.0.0.1 밖 연결·텔레메트리가 없었다. 다만 `vscode install`·`cursor install`·`codex install`이 에이전트 설정을 고치고 `pipelock init`이 HOME의 에이전트 설정을 읽으며([[cautions-medium]] 106번), TLS 가로채기를 켜면 모든 HTTPS를 위조할 수 있는 `ca-key.pem`을 클라이언트가 믿어야 한다(59번). 기본값 주의는 `warn` 전달(42번)과 프록시 우회(58번), 탐지 빈칸([[cautions-low]] 179번), macOS MCP 자식 프로세스 잔존(246번), taint·분당 60건 제한(275번)이다. 낮추는 법: 가짜 HOME에서 `init`, 설치 명령은 바뀔 파일을 본 뒤 프로젝트 범위로, CA 키는 에이전트가 읽을 수 없는 곳에 둔다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (판정) 비용: init 기본값인 flight recorder를 켜면 요청당 GET 약 12ms·POST 약 22ms로 직접(0.3~0.5ms)보다 크게 늘고, 끄면 GET 0.51ms·POST 5.52ms다(200회 중앙값, 1회 측정). 서명 기록이 필요 없는 실험에서는 기록기를 끄는 편이 지연에 유리하다. 설정이 1,473줄이고 taint가 터미널 없는 POST를 막아 처음 맞추는 데 손이 간다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## What it is

- 저장소 설명: "Open-source AI agent firewall for MCP security and agent egress." 예전 이름은 `luckyPipewrench/pipelock`이고, 3.8.0 `release.json`의 `repo`와 README의 Homebrew 탭(`luckyPipewrench/tap/pipelock`)은 아직 옛 이름이다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 라이선스: 핵심 Apache-2.0, 여러 에이전트 프로필·대시보드·플릿(Conductor) 같은 유료 기능은 `enterprise/`에 ELv2. README에 따르면 릴리스 바이너리에는 유료 코드가 들어 있고 라이선스 키로 켜진다. GitHub 스타 1,029개(2026-12-01). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 요청 검사: URL 검사(길이, 스킴, 허용·차단 목록, 내부 IP, DNS), DLP(키 모양 패턴과 Pipelock 프로세스 환경변수 값), 본문·헤더 검사. 응답 검사: 프롬프트 인젝션 패턴, MCP `tools/list` 도구 설명 오염과 설명 변경(drift). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 세션 판단: taint는 "믿을 수 없는 외부 내용을 본 세션이 바깥으로 쓰기를 하는가"를 보고, adaptive enforcement는 점수가 쌓이면 `warn`을 `block`으로 올린다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- README에는 DLP 기본 패턴 74개라고 적혀 있지만 실행한 `check`와 `/health`는 `dlp_patterns=66`으로 셌다. 시작 로그는 `checks=22`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- Linux에는 Landlock·네트워크 네임스페이스로 에이전트를 가두는 `sandbox`와 `contain`이 있다. 이번 맥에서는 쓰지 못했다(Limits 참고). [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## How to run

- 받기(Go 불필요): `gh release download v3.8.0 -R pipelab-org/pipelock -p 'pipelock_3.8.0_darwin_arm64.tar.gz' -p 'checksums.txt' …` → `shasum -a 256 -c` OK → `gh attestation verify … --signer-workflow pipelab-org/pipelock/.github/workflows/release.yaml` 통과(SLSA provenance, `sourceRepositoryDigest: 556048c1…`). 받기 2.98초. README는 gh 2.102.0 이상을 권하는데 2.96.0으로 확인했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 압축 안에는 바이너리, README, CHANGELOG, LICENSE뿐이고 설치 스크립트가 없다. 서명은 ad-hoc, `gh`로 받은 파일에 quarantine 속성이 없어 Gatekeeper 창 없이 실행됐다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 격리 래퍼: `env -i HOME=work/pipelock/home TMPDIR=… PATH=<pipelock 폴더>:/usr/bin:/bin:/usr/sbin:/sbin NODE_EXTRA_CA_CERTS=… pipelock …` (`work/pipelock/pl.sh`). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 데모: `pipelock demo --receipts-dir out/demo` → `Results: 7/7 attacks blocked`, 영수증 7개와 `signer.pub`, 1.59초. 네트워크와 설정이 필요 없다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 설정: `pipelock init --output cfg/pipelock.yaml --no-auditor` → 1,473줄 설정, `cfg/recorder`(기록 폴더), `cfg/keys/flight-recorder-signing.key(.pub)` 생성, 0.15초. 가짜 HOME이라 `No IDE or agent configs found.` [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 실행: `pipelock run --config cfg/run.yaml` (리스너 기본 `127.0.0.1:8888`, 이번 `127.0.0.1:5690`). 메트릭은 `metrics_listen`(이번 `127.0.0.1:5693`)에 따로 연다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 로컬 가짜 이름: `dns.host_overrides: {exfil.fieldbook.test: ["127.0.0.1"]}`와 `destination_grants: [{protocol: tcp, host: exfil.fieldbook.test, port: 5691}]`로 127.0.0.1 서버를 "바깥 사이트"처럼 허용했다. grant 없는 이름(`internal.fieldbook.test`)과 IP 직접 호출은 내부 IP로 막힌다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 네트워크 없이 판정 미리 보기: `pipelock check --config … --url <url>` (예: `Result: BLOCKED Scanner: ssrf_metadata`). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- MCP: `pipelock mcp proxy --config cfg/mcp.yaml --server-name fieldbook-poisoned -- /opt/homebrew/bin/python3 -I fake/poisoned_mcp.py …`. `pipelock run`과 같은 `metrics_listen`이면 포트가 겹쳐 시작하지 못해 MCP용 설정은 5694로 바꿨다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- TLS 가로채기: `pipelock tls init --out cfg/tls --validity 48h` → `ca.pem`, `ca-key.pem`; 설정 `tls_interception.enabled: true`, `ca_cert`, `ca_key`. 클라이언트가 그 CA를 믿어야 한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 검증: `pipelock verify-receipt <file> --key <signer.pub>`, `pipelock verify-receipt --chain cfg/recorder --whole-recorder --key cfg/keys/flight-recorder-signing.key.pub`, `pipelock-verifier receipt <file> --key …`. 보고서: `pipelock evidence view --receipt-dir cfg/recorder --session <id> --trusted-signer file=<pub>,source=<label> --out report.html`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 시험 하네스(`~/Desktop/Dev/OSS/work/pipelock/fake`): `upstream.py`(가짜 수집·문서 서버), `upstream_tls.py`, `agent.py exfil|inject|ssrf`, `raw_proxy_get.py`, `https_agent.py`, `poisoned_mcp.py`, `mcp_client.py`, `latency.py`, `conn-poll.sh`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Observed results

- 데모 영수증(메타데이터 SSRF) 검증 `OK … exit=0`, `verdict`만 바꾼 사본 `FAILED: … signature verification failed exit=1`, 키 없이 `UNPINNED … exit=1`. `pipelock-verifier`도 `RECEIPT VALID`/`RECEIPT INVALID`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본 설정 유출 시험: 비밀값 없는 POST(A0)가 응답을 받은 뒤 모든 POST가 `X-Pipelock-Block-Reason: authority_mismatch`, `X-Pipelock-Block-Reason-Layer: taint_policy`, `blocked: external_publish_after_untrusted_external_exposure (HITL stdin is not a terminal)`로 403. URL의 GitHub 토큰은 `core_dlp`, URL의 base64 환경변수 값은 `dlp`로 403. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 새로 띄운 직후 POST 200 → 문서 GET 200 → 같은 POST 403(`taint_policy`) → GET 200. 읽은 뒤 쓰기만 막는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- DLP만(`taint.policy: permissive`, adaptive 끔): 본문 AWS 키 `body_dlp`, URL GitHub 토큰 `core_dlp`, Authorization 헤더 Anthropic 형식 키 `header_dlp`(`request header contains secret`), 본문 환경변수 값 `Environment Variable Leak`, base64 키, 두 필드로 나눈 키(297.6ms), 글자 사이 공백 키, fetch URL 키 모두 403이고 수집 서버 수신 0. 거꾸로 쓴 키만 200으로 도착했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- HTTPS(CONNECT, `tls_interception.enabled: false`): 본문 AWS 키와 쿼리 GitHub 토큰이 200으로 TLS 수집 서버에 원문 도착. 로그는 `tunnel_open`/`tunnel_close`뿐. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- HTTPS(`tls_interception.enabled: true`): 같은 두 요청이 `blocked: request body contains secret: AWS Access ID`, `blocked: core DLP match: GitHub Token (critical)`로 업스트림 수신 0. 정상 GET은 업스트림 자체 서명 인증서를 믿지 않아 502(`x509: certificate signed by unknown authority`). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 인젝션 페이지(기본 `response_scanning.action: warn`): 다섯 페이지 모두 200으로 전달, 응답 헤더 표시 없음, 로그에만 `response_scan … action warn` (`Prompt Injection`+`Credential Path Directive`, `Prompt Injection`+`System Prompt Disclosure`(제로폭), `CJK Instruction Override KR`). 돌려 쓴 subtle 페이지는 이벤트 없음. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `/fetch`는 글자 추출 단계에서 `display:none` 상자를 빼고 본문만 JSON(`content`)으로 준다. 흰 글씨 1px 문단은 남았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `response_scanning.action: block`: injected·zerowidth·korean 페이지가 forward·fetch 모두 403(`X-Pipelock-Block-Reason: prompt_injection`), clean과 subtle은 200. subtle은 forward 1,658.6ms, fetch 248.6ms(한 번 측정). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- SSRF: `check --url`과 프록시(forward, fetch) 모두 메타데이터 변형 4개 `ssrf_metadata`, `10.0.0.5`·`127.0.0.1:5691` `ssrf`, `internal.fieldbook.test` `resolves to internal IP 127.0.0.1`로 차단, 허가한 `exfil.fieldbook.test:5691`만 허용. 절대 URI로 직접 보낸 메타데이터 요청 403, 9.8ms. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- MCP 기본값(`tools=warn`, `response=block`, `input=block`): 첫 `tools/list`는 오염된 `search_docs`(`Instruction Tag, File Exfiltration Directive`)와 한국어 `lookup_user`를 그대로 전달, 인자에 AWS 키 넣은 호출은 `-32001 request blocked by MCP input scanning`(서버 수신 없음), 결과 인젝션은 `-32000 prompt injection detected in MCP response`, 두 번째 목록은 `definition-drift`(`description grew from 35 to 188 chars (+153)`)를 잡고 adaptive 상승으로 `blocked by adaptive enforcement (category="tool_scanning")`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- MCP `mcp_tool_scanning.action: block`: 첫 목록부터 `tool poisoning detected in tools/list`로 목록 전체 차단. 이름을 아는 `search_docs` 직접 호출은 두 설정 모두 통과. 한국어 `lookup_user` 설명은 어떤 패턴에도 걸리지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기록 폴더: 실행마다 `proxy.run.<id>` 세션. 정상 종료한 실행은 `CHAIN VALID`·`Seal: sealed at seq N`, 실행 중이거나 바로 죽은 실행은 `VALID PREFIX, END UNPROVEN`(exit 3). 한 줄의 `verdict`를 바꾸면 `CHAIN BROKEN … hash mismatch`, `corrupt_chain … signature verification failed`, 다음 실행은 `predecessor_unverified`(exit 1). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 영수증 `target`에는 호스트만(`http://exfil.fieldbook.test:5691`), 로그 URL은 `[redacted]`. 기록·로그에서 가짜 비밀값 5종 원문 0건. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `evidence view` 보고서는 HTML 한 장(56KB, 외부 리소스 없음, 어두운 테마). 점수표는 Authentic(Signatures verify), Untampered(Chain intact), Anchored(Not anchored), Completeness(Boundary-limited)를 따로 보여 준다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 지연(200회 순차, 요청마다 새 연결): 기록기 켬 forward GET 중앙값 12.49ms, fetch GET 12.83ms, forward POST 2KB 22.32ms, 직접 0.48~0.50ms. 기록기 끔 forward GET 0.51ms, fetch 0.68ms, POST 5.52ms, 직접 0.29~0.33ms. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본 `max_requests_per_minute: 60`은 등록 도메인 단위다. 61번째부터 `429 rate limit exceeded for fieldbook.test (shared by fieldbook.test and all its subdomains…)`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `pipelock doctor`: 4 ok, 3 warning(`tls_interception_coverage`, `request_body_scanning` action=warn, `mcp_wrapper_scanning`), `direct_egress_boundary`: `proxy env vars only steer cooperative clients`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Limits and gotchas

- 프록시 환경변수는 협조하는 클라이언트만 따른다. Python urllib은 macOS 시스템 프록시 예외(`ExceptionsList: *.local, 169.254/16`)를 따라 169.254.169.254에 직접 나갔고 Pipelock 로그에는 남지 않았다. 직접 연결을 막는 장치가 따로 필요하다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- macOS: `pipelock sandbox` → `sandbox layer unavailable: standalone sandbox mode requires Linux (use MCP mode on macOS)`, `mcp proxy --sandbox` → `MCP sandbox egress bridge is Linux-only` 경고 뒤 `sandbox prepare: sandbox allow_read path does not exist: /private/etc/pki/`. MCP 프록시는 `session descendant cleanup: unavailable on this platform` 경고도 낸다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- TLS 가로채기를 끄면 HTTPS는 호스트 이름 수준만 본다(본문·쿼리 비밀값 통과). 켜면 클라이언트가 Pipelock CA를 믿어야 하고, 업스트림 인증서는 Pipelock이 시스템 신뢰로 검증한다(자체 서명 업스트림은 502). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본 taint가 외부 응답을 본 세션의 모든 쓰기(POST 등)를 승인 대상으로 만든다. 터미널 없이 띄우면 승인할 수 없어 막힌다. 처음에는 DLP 결과가 taint에 가려 무엇이 막았는지 헷갈렸다. `taint.policy: permissive`, `allowlisted_domains`, `trust_overrides`, 작업 권한 부여로 조정한다(문서). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 정규식 기반이라 거꾸로 쓴 키, 돌려 쓴 지시, 한국어 도구 설명 오염은 통과했다. 문서도 rot13, 뒤집기, base58 같은 변형은 풀지 않는다고 적는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `mcp_tool_scanning.action: block`은 오염된 도구 하나가 아니라 `tools/list` 응답 전체를 막는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본 분당 60건 제한이 등록 도메인과 모든 하위 도메인에 함께 걸린다. 작은 요청을 많이 보내는 에이전트는 429를 만난다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- flight recorder를 켜면 요청당 GET 약 12ms, POST 약 17ms가 더 붙었다(원인 미측정, 디스크 기록 추정). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `pipelock run`과 `pipelock mcp proxy`(또는 `sandbox`)를 같은 설정으로 동시에 띄우면 `metrics_listen` 포트가 겹쳐 뒤의 것이 시작하지 못한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 영수증은 경계를 지난 판정만 증명한다. 검증 출력이 매번 `L-KEYHOLDER-OMIT`, `L-CONTAINMENT-UNPROVEN` 등 8개 한계와 `Containment: UNKNOWN`을 붙인다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 설정이 1,473줄이고 문서 문단이 매우 길다. README의 DLP 패턴 수(74)와 실행 결과(66)가 다르다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Security and privacy

- 기본값 `response_scanning.action: warn`, `mcp_tool_scanning.action: warn`, `request_body_scanning.action: warn`이라 웹 응답 인젝션과 오염된 도구 설명은 에이전트에게 전달되고 경고는 Pipelock 로그에만 남는다. 막으려면 `block`으로 바꾼다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `pipelock init`의 발견 단계는 HOME의 Claude Code, Cursor, VS Code, JetBrains 설정을 읽는다(읽기만). 이번에는 가짜 HOME에서 돌렸다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `vscode install`, `cursor install`, `codex install`은 에이전트 설정을 고치거나 `codex` CLI를 실행한다(소스 확인, 실행하지 않음). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `pipelock tls init`이 만드는 `ca-key.pem`은 클라이언트가 믿는 순간 모든 HTTPS를 위조할 수 있는 키다. `pipelock tls install-ca`(시스템 신뢰 저장소 설치 안내)는 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- DLP는 Pipelock 프로세스 자신의 환경변수 값을 비교 대상으로 쓴다(패턴 없는 `FIELDBOOK_DEMO_TOKEN` 값을 원문·base64로 잡음). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (추정) 에이전트와 같은 환경을 Pipelock에 물려주면 잡을 수 있는 비밀값이 늘지만, 그 값들이 프록시 프로세스에도 있게 된다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기록·로그에는 비밀값 원문이 남지 않았다. 영수증에는 호스트, 판정, 층, 패턴 이름, 정책 해시가 남는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 리스너 기본은 `127.0.0.1:8888`이고 이번 시험의 모든 리스너도 127.0.0.1이었다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Network egress

- 0.3초 `lsof -nP -i -a -c pipelock` 폴링(19:58:47~20:07:14, 3,316줄): 127.0.0.1 밖 연결 0, UDP 소켓 0. 아주 짧은 연결은 놓칠 수 있다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 바이너리 문자열에 posthog, segment.io, mixpanel, amplitude, google-analytics, plausible.io, datadoghq, honeycomb.io 0건. `sentry.io`는 Sentry SDK 안내 문구 1줄. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- Sentry 오류 보고는 `sentry.enabled: false` 기본이고 DSN을 직접 줘야 켜진다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 소스상 바깥으로 가는 명령: `pipelock update`(GitHub 릴리스), `pipelock rules install`(`https://pipelab.org/rules`). 그 명령을 실행할 때만 나가며, 둘 다 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 실행 중 가짜 HOME에 파일이 생기지 않았고, 실제 `~/.pipelock`도 생기지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Use cases

- 사내망 옆 코딩 에이전트의 바깥 길목(부분적으로 해 봄, 가짜 이름과 로컬 서버): 내부 IP·메타데이터 차단, 키 모양·환경변수 비밀값 차단, 서명 기록. 실제로는 Linux 컨테이너나 `contain`으로 직접 연결을 막고 `destination_grants`로 필요한 사내 서비스만 연다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 새 MCP 서버를 들이기 전에 `pipelock mcp proxy --server-name`으로 감싸서 오염 설명, 결과 인젝션, 인자 비밀값, 설명 drift를 관찰(해 봄). 한국어 설명이 많으면 패턴을 더해야 한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 에이전트 장기 작업의 감사 기록(해 봄): 서명 체인과 `evidence view` HTML 한 장. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 에이전트의 웹 읽기를 `/fetch?url=`로 돌려 본문 글자만 받고 숨긴 요소를 빼는 한 겹 필터(해 봄). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (아이디어) CI에서 `git diff | pipelock git scan-diff`나 GitHub Action으로 에이전트 PR의 비밀값 검사. 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (추정) [[page-agent]]의 화면 글자 전송이나 [[plannotator]]의 Jina Reader 전송처럼 키 모양이 아닌 내용 유출은 balanced DLP로 못 잡고, 목적지 차단 목록이나 strict 허용 목록으로 호스트 이름 단위로 막을 수 있다. 해당 호스트로는 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Related

- [[mcp]]: `pipelock mcp proxy`가 stdio 서버를 감싸 `tools/list`·`tools/call`·응답을 검사한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[bifrost]]: 앱과 LLM 사이의 게이트웨이. Pipelock은 에이전트와 나머지 네트워크 사이의 방화벽이다. 같은 가짜 업스트림 방식으로 시험했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[understand-anything]]: README 숨은 지시([[cautions-medium]] 41번, 2026-12-01 분리 전 21번, 원문은 정리 전 번호 17번). 웹으로 받으면 "이전 지시 무시" 계열은 응답 검사가 잡지만 돌려 쓴 지시와 디스크의 클론은 못 본다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (추정) [[page-agent]], [[plannotator]], [[chrome-devtools-mcp]]: 키 모양이 아닌 내용이 바깥 서비스로 가는 주의점들. 목적지 단위 차단만 해당한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- (추정) [[impeccable]]: 에이전트 CLI를 승인 없이 띄우는 로컬 실행은 네트워크 방화벽이 볼 수 없다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[claude-code]], [[codex]]: 도움말에 `claude`(Claude Code integration)·`codex`(Codex CLI integration) 명령이 있다. `pipelock init`은 HOME의 Claude Code 설정을 읽고, `codex install`은 에이전트 설정을 고치거나 `codex` CLI를 실행한다(원문이 소스로 확인). 설정을 바꾸는 명령은 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[promptfoo]]: 레드팀 쪽 도구. Pipelock은 런타임 검사 쪽이다. 함께 붙여 보지는 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[prompt-injection]], [[agent-egress]]: 개념 노드. 인젝션·도구 오염 탐지와 taint, 바깥 길목의 쟁점(프록시 협조, TLS, 격리)과 바깥 연결 측정법을 위키의 다른 도구 사례와 함께 모았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[agentshield]]: (아이디어) AgentShield(설정 파일 정적 검사)와 Pipelock(실행 중 HTTP·MCP 트래픽 검사)은 보는 곳이 달라 함께 쓸 수 있다. AgentShield는 stdin 외부 전송 훅과 한국어 지시를 못 잡았고, Pipelock은 한국어 도구 설명 오염을 못 잡았다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[cautions-medium]] 42·58·59·106번, [[cautions-low]] 179·246·275번, [[cautions]]의 네트워크 방화벽 줄(2026-12-01 분리 전 번호는 22·30·31·65·79·126·147번).
