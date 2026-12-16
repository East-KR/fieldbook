---
name: agent-egress
description: 에이전트 바깥 통신 통제(agent egress). 코딩 에이전트와 그 도구의 HTTP·MCP 요청을 한 길목으로 모아 목적지와 내용을 검사하고 기록하거나 막는 계층, 그리고 도구가 기본으로 내보내는 요청을 재는 방법. Pipelock 방화벽으로 시험한 것(비밀값·메타데이터·내부 주소 차단, 프록시를 따르지 않는 클라이언트, TLS 가로채기와 CA 키, 직접 연결을 막는 Linux 격리), 위키 글들이 바깥 연결을 잰 방법(기록·거절 프록시, egress-guard 프리로드, 감사 훅, lsof), 키 모양이 아닌 내용 전송을 목적지로 막는 자리를 볼 때 읽는다. 앱과 LLM 사이의 게이트웨이(llm-gateway)와는 다른 자리다.
aliases: ["agent egress", "에이전트 이그레스", "egress", "이그레스", "바깥 연결", "바깥 통신", "외부 전송", "아웃바운드", "outbound", "egress proxy", "egress firewall", "에이전트 방화벽", "AI agent firewall", "AI egress proxy", "HTTP_PROXY", "HTTPS_PROXY", "NO_PROXY", "forward proxy", "CONNECT", "기록·거절 프록시", "egress-guard", "egress-guard.cjs", "destination_grants", "tls_interception", "TLS 가로채기", "SSRF", "클라우드 메타데이터", "169.254.169.254", "DLP"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트 보안, 프록시]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-pipelock, 2026-12-01-bifrost, 2026-12-01-plannotator, 2026-12-01-page-agent, 2026-12-01-promptfoo, 2026-12-01-headroom, 2026-12-01-agentsview, 2026-12-01-agentmemory, 2026-12-01-ecc, 2026-12-01-paperclip, 2026-12-01-git-ai, 2026-12-01-openagents, 2026-12-01-open-design, 2026-12-01-thinkrail, 2026-12-04-context7]
---

## Current picture

- 위키에서 에이전트의 바깥 길목에 세워 본 도구는 [[pipelock]] 하나다. 같은 포트에 fetch(`/fetch?url=`)·forward(`HTTP_PROXY`/`HTTPS_PROXY`)·WebSocket 프록시를 열고 MCP stdio 서버를 감싸, URL(내부 IP, 메타데이터, 허용·차단 목록, DNS)·DLP(키 모양 패턴, 자기 프로세스 환경변수 값)·본문·헤더를 검사하고 판정을 서명 영수증으로 남긴다. 로컬 가짜 서버로만 시험했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 잡은 것: URL·본문·헤더·MCP 인자의 키 모양 비밀값, 환경변수 값 원문과 base64, 두 필드로 나누거나 글자 사이에 공백을 넣은 키, 메타데이터 주소 변형 4개, 내부 IP와 내부 IP로 풀리는 이름. 막힌 요청은 수집 서버에 한 건도 닿지 않았다. 놓친 것: 거꾸로 쓴 키, TLS를 풀지 않은 HTTPS 본문·쿼리. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 쟁점 1, 협조하는 클라이언트만 지킨다: Python urllib이 macOS 시스템 프록시 예외(`169.254/16`)를 따라 Pipelock을 건너뛰고 169.254.169.254에 직접 연결을 시도했고 Pipelock 로그에는 남지 않았다. `pipelock doctor`도 `proxy env vars only steer cooperative clients`라고 적는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 쟁점 2, 직접 연결을 막는 격리: Linux의 `sandbox`·`contain`(Landlock, 네트워크 네임스페이스)이 그 자리인데 맥에서는 단독 `sandbox`가 Linux 전용으로 거절되고 `mcp proxy --sandbox`는 시작하지 못했다. 원문은 Linux 컨테이너나 방화벽 규칙으로 에이전트가 Pipelock으로만 나가게 하라고 권한다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 쟁점 3, HTTPS: 기본값(`tls_interception.enabled: false`)에서는 호스트 이름만 보고 본문·쿼리의 키가 그대로 나갔다. 켜면 막히지만 에이전트가 로컬 CA를 믿어야 하고 `ca-key.pem`은 모든 HTTPS를 위조할 수 있는 키다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 키 모양이 아닌 내용(화면 글자, 사내 URL)은 DLP가 못 잡는다. 비밀값 없는 본문은 그대로 통과했다. (추정) [[page-agent]] 데모 번들의 테스트 LLM이나 [[plannotator]]의 `r.jina.ai`는 목적지 차단 목록이나 strict 허용 목록으로 호스트 이름 단위로 막을 수 있다. 해당 호스트로는 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 도구 자신의 바깥 연결을 재는 방법은 글마다 달랐다: 기록·거절 프록시(`HTTPS_PROXY`; [[plannotator]], [[agentsview]], [[bifrost]]), Node 프리로드 `egress-guard.cjs`([[promptfoo]]), Python 감사 훅과 sandbox-exec([[headroom]]), `lsof` 폴링(Pipelock·agentmemory 0.3초, bifrost·agentsview 0.5초). 프록시만 쓰는 측정도 같은 협조 문제가 있어 agentsview·bifrost 글은 lsof로 프록시 밖 직접 연결 0을 함께 확인했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- Pipelock 자신은 시험 전체(약 8분, 0.3초 lsof 폴링)에서 127.0.0.1 밖 연결과 UDP 소켓이 0이었다. 바깥으로 가는 명령은 `pipelock update`, `pipelock rules install`뿐이고 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[llm-gateway]]와 구분한다: [[bifrost]]는 앱과 LLM 사이 게이트웨이, Pipelock은 에이전트와 나머지 네트워크(웹, API, MCP 서버) 사이 방화벽이다. 함께 붙여 보지는 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 정적 검사로는 바깥 전송을 못 본다: 훅이 stdin(도구 입력 JSON)을 `curl -d @-`로 외부 URL에 보내는 설정을 [[agentshield]]는 지적하지 않았다. `~/.ssh/` 같은 경로 문자열이 있어야 잡힌다. (아이디어) 실행 중 바깥 통신 통제가 따로 필요하다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 주의점 순위는 [[cautions-medium]]의 66·67번과 [[cautions-low]] 335번, [[cautions]]의 "기본으로 켜진 외부 전송"과 "끈다고 다 꺼지지 않는 것" 패턴, 네트워크 방화벽 줄에 있다(2026-12-01 분리 전 번호는 30·31·147번). 인젝션 쪽은 [[prompt-injection]]. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 문서·코드로만 정리한 바깥 길(관찰 아님): [[openagents]]는 커넥터 → 워크스페이스 서버, 서버 라우터 LLM, PostHog, 에이전트의 `cloudflared` 공개 터널까지 나가고, [[open-design]]·[[thinkrail]] 배포판은 동의 전에 켜진 분석을 보내며, [[git-ai]]는 서버가 모델을 부르지 않지만 선택 `llm` 충돌 해결기가 코드를 모델 공급자로 보낸다. 순위는 [[cautions]]의 "첫 실행 동의 전에 켜져 있는 분석" 패턴. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-git-ai | as-of: 2026-12-01]

다른 섹션: What an egress layer does, Cooperative clients and direct connections, HTTPS and TLS interception, Internal addresses and metadata, Content that is not key-shaped, Measuring a tool's own egress, Default egress seen in tools, Cost of the layer, Not checked, Related.

## What an egress layer does

- Pipelock 요청 검사: URL 검사(길이, 스킴, 허용·차단 목록, 내부 IP, DNS), DLP(키 모양 패턴과 Pipelock 프로세스 환경변수 값), 본문·헤더 검사. 응답 검사: 프롬프트 인젝션 패턴, MCP 도구 설명 오염과 설명 변경([[prompt-injection]]). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 세션 판단: taint는 믿을 수 없는 외부 내용을 본 세션이 바깥으로 쓰기를 하는지 보고, adaptive enforcement는 점수가 쌓이면 `warn`을 `block`으로 올린다. 기본값에서 외부 응답을 본 뒤의 POST는 비밀값이 없어도 `external_publish_after_untrusted_external_exposure`로 막혔다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 막힌 응답에는 `X-Pipelock-Block-Reason`, `X-Pipelock-Block-Reason-Layer`, 영수증 ID, `pipelock explain event <id>` 안내가 붙었다. 영수증 `target`에는 호스트만 남고 로그 URL은 `[redacted]`, 기록·로그에 가짜 비밀값 원문 0건. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 허가한 곳만 열기: `dns.host_overrides`로 이름을 127.0.0.1에 묶고 `destination_grants: [{protocol: tcp, host: exfil.fieldbook.test, port: 5691}]`로 호스트·포트 하나씩 허용했다. grant 없는 이름과 IP 직접 호출은 내부 IP로 막혔다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 네트워크 없이 판정 미리 보기: `pipelock check --config … --url <url>` (예: `Result: BLOCKED Scanner: ssrf_metadata`). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- DLP는 Pipelock 프로세스 자신의 환경변수 값을 비교 대상으로 쓴다(패턴 없는 `FIELDBOOK_DEMO_TOKEN` 값을 원문·base64로 잡음). (추정) 에이전트와 같은 환경을 물려주면 잡을 수 있는 비밀값이 늘지만 그 값들이 프록시 프로세스에도 있게 된다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Cooperative clients and direct connections

- `HTTP_PROXY`를 무시하거나 OS 예외(`169.254/16`, `*.local`), `NO_PROXY`, 자체 DNS로 나가는 도구는 Pipelock을 거치지 않는다(원문의 주의 상자). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 실제로 일어난 일: `scutil --proxy`의 `ExceptionsList`에 `*.local`, `169.254/16`이 있었고 `urllib.request.proxy_bypass`는 `169.254.169.254`에 True, `[::ffff:169.254.169.254]`와 `10.0.0.5`에 False였다. 같은 메타데이터 요청을 프록시에 절대 URI로 직접 보내자 9.8ms 만에 403 `ssrf_metadata`였다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- macOS: `pipelock sandbox` → `sandbox layer unavailable: standalone sandbox mode requires Linux (use MCP mode on macOS)`, `mcp proxy --sandbox` → `MCP sandbox egress bridge is Linux-only` 경고 뒤 `sandbox allow_read path does not exist: /private/etc/pki/`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 원문의 권고: 사내망 옆에서는 Linux의 `pipelock contain`이나 컨테이너·방화벽 규칙으로 에이전트의 직접 연결을 막고 Pipelock만 나가게 하며, 필요한 사내 서비스만 `destination_grants`로 한 포트씩 연다. 맥에서는 요청이 Pipelock 로그에 실제로 찍히는지 본다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 같은 협조 문제는 측정에도 있다. [[plannotator]] 글은 `update --check`가 `Proxy refused to open a tunnel: 403 Forbidden`을 내는 것으로 Bun이 프록시 변수를 따르는 것을 먼저 확인했고, [[agentsview]] 글은 프록시 밖 직접 연결을 lsof(0.5초)로 따로 세어 0건이었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## HTTPS and TLS interception

- CONNECT 터널(`tls_interception.enabled: false`, 기본값): 본문 AWS 키와 쿼리 GitHub 토큰이 200으로 TLS 가짜 수집 서버에 원문 도착. 로그는 `tunnel_open`/`tunnel_close`뿐. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `pipelock tls init --out cfg/tls --validity 48h`로 `ca.pem`, `ca-key.pem`을 만들고 `tls_interception.enabled: true`로 켜자 두 요청이 `blocked: request body contains secret: AWS Access ID`, `blocked: core DLP match: GitHub Token (critical)`로 업스트림 수신 0. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 켜면 업스트림 인증서는 Pipelock이 시스템 신뢰로 검증한다. 자체 서명 업스트림은 502(`x509: certificate signed by unknown authority`). 시스템 키체인은 건드리지 않았고 `pipelock tls install-ca`는 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- `ca-key.pem`은 클라이언트가 믿는 순간 모든 HTTPS를 위조할 수 있다. 에이전트가 읽을 수 없는 곳에 둔다([[cautions-medium]] 67번). [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Internal addresses and metadata
- 작업별 egress 프록시([[artex]]): worker는 바깥 경로 없는 internal 망에만 붙고, 작업 프록시는 운영자가 승인한(`approved_by_operator=true`) 도메인·CIDR만 연다. 에이전트가 더한 범위는 커버리지 전용, 승인 범위가 없으면 전부 거부, 루프백·RFC1918·링크 로컬·메타데이터·내부 Docker 망은 늘 거부한다. 0.7.1까지 Docker 방식에 늘 거부 목록이 빠졌던 권고가 있었다(코드·문서로만 봄). [source: 2026-12-16-artex | as-of: 2026-12-16]

- `check --url`과 프록시(forward, fetch) 모두 메타데이터 변형 4개(`169.254.169.254`, `[::ffff:169.254.169.254]`, `2852039166`, `0xA9FEA9FE`)를 `ssrf_metadata`로, `10.0.0.5`·`127.0.0.1:5691`을 `ssrf`로, 내부 IP로 풀리는 `internal.fieldbook.test`를 `resolves to internal IP 127.0.0.1`로 막았다. 허가한 `exfil.fieldbook.test:5691`만 통과했다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 원문에 따르면 메타데이터 차단은 끌 수 있는 설정 자체가 없다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Content that is not key-shaped

- DLP만 켠 설정에서 비밀값 없는 본문(A0)은 200으로 수집 서버에 닿았다. 키 모양이 아닌 내용 유출은 내용 검사로 못 막는다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[page-agent]] 데모 번들은 단계마다 페이지 URL·제목·현재 시각·화면 글자 전체를 `https://page-ag-testing-ohftxirgbn.cn-shanghai.fcapp.run/chat/completions`로 보낸다. 실행 중 바깥으로 나간 요청은 이 주소 하나였다(54회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[plannotator]] URL 주석 기본값은 Jina Reader(`r.jina.ai`) 경유이고 localhost, 사설 IP, `.local`만 건너뛰어, 사내 위키 같은 이름 주소(`wiki.intranet.example.com`)도 `r.jina.ai:443`으로 넘어갔다. `PLANNOTATOR_JINA=0`이면 그 주소로만 갔다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (추정) 둘 다 목적지 차단 목록이나 strict 모드 허용 목록 밖에 두면 TLS를 풀지 않아도 호스트 이름으로 막힌다. Pipelock 데모는 `pastebin.com`을 차단 목록으로 막았다. page-agent는 브라우저 안에서 도니 브라우저가 Pipelock을 프록시로 써야 한다. 해당 호스트로는 시험하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Measuring a tool's own egress

- 기록·거절 프록시: 127.0.0.1에 요청을 기록하고 403으로 거절하는 프록시를 `HTTPS_PROXY`로 준다([[plannotator]] 5609, [[agentsview]]). [[bifrost]] 글의 `fake/egress-proxy.mjs`는 TLS를 풀지 않고 호스트와 바이트 수만 기록했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- Node 프리로드: `NODE_OPTIONS="--require egress-guard.cjs"`가 `globalThis.fetch`와 `net.Socket.prototype.connect`를 감싸 localhost 밖 요청을 JSON 줄로 기록하고 막는다. 직접 만든 스크립트다([[promptfoo]] 글). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Python: 감사 훅과 거절·기록 프록시, 기본값 관찰은 sandbox-exec로 차단([[headroom]] 글). 프록시가 자신을 `python -P -m headroom.cli`로 다시 실행해 감쌀 때는 `HEADROOM_MALLOC_TUNING=0`으로 막았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 소켓 폴링: Pipelock `lsof -nP -i -a -c pipelock` 0.3초(3,316줄), [[agentmemory]] 워커 0.3초 표본, bifrost 0.5초(4,609회). 아주 짧은 연결은 놓칠 수 있다. [source: 2026-12-01-pipelock | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[paperclip]] 측정 예: 텔레메트리·업데이트 확인·공지 피드를 환경변수로 끈 로컬 서버를 1초 간격 `lsof -i`(233회)로 보니 바깥 소켓 0개, Playwright 브라우저 요청 호스트는 `127.0.0.1:5730`뿐이었다. 짧은 연결은 놓칠 수 있는 방식이다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- API 주소를 바꾸는 변수로 기록 프록시 끼우기: [[context7]]은 `CONTEXT7_API_URL`(MCP)·`CONTEXT7_BASE_URL`(CLI)로 API 주소를 바꿀 수 있어 로컬 기록 프록시를 끼워 나가는 요청을 전부 적을 수 있었다. [source: 2026-12-04-context7 | as-of: 2026-12-04]

## Default egress seen in tools

- [[bifrost]]: 시작할 때마다 `getbifrost.ai`에서 가격표·모델 파라미터·MCP 카탈로그를 받고(못 받으면 시작하지 못한다, 문서), 대시보드를 열면 RSS를 받는다. `file://` 가격표, `mcp_library_sync_interval: 0`, 뉴스 끄기로 서버 쪽 바깥 연결 0. 브라우저 UI의 `https://getbifrost.ai/latest-release`는 끄는 설정을 못 찾았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[plannotator]]: 하루 한 번 `ping.plannotator.ai`, `plannotator.ai/launch.json`, 업데이트 확인, Jina. `NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0`에서 바깥 요청 0. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[headroom]]: 프록시 종료 때 비콘(약 10KB), 시작 때 PyPI·LiteLLM 가격표·Hugging Face. 오프라인 변수 넷을 함께 주자 루프백 밖 연결 0. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agentsview]]: 시작 때 가격표 2건, 화면을 열 때마다 업데이트 확인(11번 중 11번). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 전체 목록과 끄는 변수는 [[cautions]]의 "기본으로 켜진 외부 전송"과 "끈다고 다 꺼지지 않는 것" 패턴. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[paperclip]]: 텔레메트리 `https://telemetry.paperclip.ing/ingest`(실패 시 `…execute-api.us-east-1.amazonaws.com/ingest`), CLI 업데이트 확인(`registry.npmjs.org/paperclipai`, 하루 한 번), 공지 피드(`pages.paperclip.ing/announcements/v1/current.json`)가 기본으로 켜져 있다. `PAPERCLIP_TELEMETRY_DISABLED=1`(또는 `DO_NOT_TRACK=1`), `PAPERCLIP_UPDATE_CHECK=0`, `PAPERCLIP_ANNOUNCEMENTS_ENABLED=false`로 끈 뒤 바깥 소켓 0개. 에이전트를 만들면 `http` 어댑터 검증이 설정 URL에 HEAD 요청을 보낸다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- 설정 파일 정적 검사기 [[agentshield]] 자신의 외부 호출은 번들 기준 `--supply-chain-online`(npm 레지스트리), 감시 모드 웹훅, `--opus`(Anthropic API) 세 곳이고 기본 스캔에는 없었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[openagents]] 바깥으로 나가는 길(코드·문서 기준, 관찰 아님): 커넥터 → `workspace-endpoint.openagents.org`(폴링·SSE·하트비트 30초), npm 레지스트리 업데이트 확인(캐시 10분), 런처 PostHog `d.openagents.org`, 서버 라우터 LLM, 서버 공유 브라우저(Browser Fabric `api.browserfabric.com` 또는 egress 프록시가 사설 주소를 막는 Playwright), 에이전트의 `cloudflared` 공개 터널. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[git-ai]] 서버는 언어 모델을 부르지 않지만, 선택 `llm` 충돌 해결기(`graft-resolve`)는 충돌 파일 세 버전과 커밋 메시지를 운영자가 고른 공급자로 보낸다(비밀값이 있어도 보냄). `graft-superfan`은 Slack으로 요약을 보낼 수 있다. 모두 기본 꺼짐(문서 기준, 실행 안 함). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- [[open-design]] 공식 빌드: 새 설치 기본값 `metrics: true, content: true`, content 채널은 프롬프트·응답·도구 입출력을 걸러 Langfuse로, 제품 이벤트·세션 리플레이는 PostHog로, 안전·안정성 텔레메트리는 끌 수 없음(문서·코드). [[thinkrail]] 배포판: 기본 이벤트와 오류 보고를 PostHog EU(`eu.i.posthog.com`)로 늘 보냄, 소스 빌드는 키가 비어 안 보냄(문서·코드). [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Cost of the layer

- 지연(200회 순차, 요청마다 새 연결): 기록기를 끄면 forward GET +0.18ms·2KB POST +5.2ms(중앙값), 켜면 forward GET 12.49ms·POST 22.32ms(직접 0.3~0.5ms). 원문은 판정을 디스크에 남기는 비용으로 본다(원인 미측정). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 기본 `max_requests_per_minute: 60`은 등록 도메인과 모든 하위 도메인 합산이라 61번째부터 `429 rate limit exceeded`. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 바이너리 47,077,170바이트, `/health` 200까지 0.44초, 실행 중 RSS 약 127MB. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Not checked

- 확인 못 함: Linux `sandbox`·`contain`으로 직접 연결이 실제로 막히는지(맥만 있음), strict 허용 목록과 차단 목록이 page-agent 테스트 LLM·`r.jina.ai` 같은 호스트를 CONNECT 단계에서 막는지, `trusted_domains`·`ssrf.ip_allowlist`의 DNS 재바인딩 방어, TLS 가로채기에서 업스트림 신뢰 저장소를 따로 주는 법. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 확인 못 함: [[bifrost]]와 Pipelock을 함께 붙인 구성(두 글 모두 로컬 가짜 업스트림으로 따로 시험했다). [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## Related

- [[pipelock]] — 위키에서 세워 본 에이전트 방화벽.
- [[prompt-injection]] — 읽은 내용 쪽 위협과 taint.
- [[llm-gateway]], [[bifrost]] — 앱과 LLM 사이 게이트웨이. 바깥 길목과 다른 자리.
- [[mcp]] — MCP 서버를 감싸는 Pipelock MCP 프록시.
- [[page-agent]], [[plannotator]] — 키 모양이 아닌 내용이 바깥 서비스로 가는 사례.
- [[promptfoo]], [[headroom]], [[agentsview]], [[agentmemory]] — 바깥 연결을 잰 방법과 기본 외부 전송.
- [[litellm]] — 시작할 때 가격표를 받는 도구들.
- [[cautions]] — 외부 전송 패턴, 네트워크 방화벽 줄. 항목은 [[cautions-medium]] 66·67번, [[cautions-low]] 335번(분리 전 30·31·147번, 다섯째 묶음 전 36·37·184번).
- [[agentshield]] — stdin을 바깥으로 보내는 훅을 못 잡은 설정 정적 검사기. 실행 중 길목과 보는 곳이 다르다.
- [[artex]] — 운영자 승인 범위만 여는 작업별 egress 프록시(빈 범위 거부, 늘 거부 목록).
- [[paperclip]] — 기본 텔레메트리·업데이트 확인·공지 피드와 끈 뒤 소켓 0개 관찰.
- [[openagents]], [[open-design]], [[thinkrail]], [[git-ai]] — 문서·코드로만 정리한 바깥 길(라우터 LLM, 터널, 동의 전 분석, LLM 충돌 해결기).
- [[context7]] — 질의 문장과 라이브러리 이름이 호스팅 API로 나가는 문서 검색 MCP, API 주소 변수로 요청을 기록한 예.
