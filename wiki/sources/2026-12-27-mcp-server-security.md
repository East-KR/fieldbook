---
name: 2026-12-27-mcp-server-security
description: "원문 글: 실전 MCP 서버 보안 취약점 해부, UI-TARS-desktop과 AWS Serverless 사례로 본 5계층 방어. 로컬 HTTP 바인딩 노출(UI-TARS-desktop)과 클라우드 템플릿 인젝션(AWS Serverless MCP) 두 실전 취약점을 격리 재현으로 해부하고, 다층 방어 아키텍처와 점검 체크리스트를 정리했습니다."
metadata:
  type: "article"
  title: "실전 MCP 서버 보안 취약점 해부, UI-TARS-desktop과 AWS Serverless 사례로 본 5계층 방어"
  date: "2026-12-27"
  repo: "bytedance/UI-TARS-desktop"
  tags: ["AI", "에이전트 보안", "MCP", "보안 감사", "프록시"]
  reading_minutes: 27
  byline: "bytedance/UI-TARS-desktop awslabs/mcp 읽는 데 27분 CVE-2026-81735 (c2ad42e) · CVE-2026-155803 (v0.2.5 / 9ea9963)"
  human_page: "../../site/2026-12-27-mcp-server-security.html"
---

# 실전 MCP 서버 보안 취약점 해부, UI-TARS-desktop과 AWS Serverless 사례로 본 5계층 방어

로컬 HTTP 바인딩 노출(UI-TARS-desktop)과 클라우드 템플릿 인젝션(AWS Serverless MCP) 두 실전 취약점을 격리 재현으로 해부하고, 다층 방어 아키텍처와 점검 체크리스트를 정리했습니다.

## 요약

로컬 HTTP 바인딩 노출(UI-TARS-desktop)과 클라우드 템플릿 인젝션(AWS Serverless MCP) 두 실전 취약점을 격리 재현으로 해부하고, 다층 방어 아키텍처와 점검 체크리스트를 정리했습니다.

**판정: 5계층 방어 병행·기본값 감사 필수** `stdio`나 `127.0.0.1` 고정만으로는 DNS Rebinding과 에이전트 경유 템플릿 인젝션을 막지 못합니다. 실제 바인딩 포트·npm 배포 상태 점검, `Host/Origin`+Bearer 검증, `--allow-write` 기본 해제, 그리고 `Pipelock`·`MCP-Scan`·`AgentShield`·컨테이너 격리를 함께 조합해야 합니다.

### 외부 노출 0 격리 환경 5단계 해부 및 검증 흐름

1. **1차 커밋·권고 수집**: UI-TARS `c2ad42e`, npm `1.2.4`, AWS `GHSA-55vw-9v3p-3p7g`·`9ea99636`와 `awslabs/mcp` 22건 권고를 대조했습니다.
2. **바인딩·RCE 실측**: `listen` 스파이로 `::` 대 `127.0.0.1`을 확인하고 루프백 무인증 `run_command`·`prompts/get` 3경로를 검증했습니다.
3. **DNS Rebinding 검증**: `c2ad42e` 후에도 스푸핑 `Host/Origin`이 HTTP 200임을 확인하고 `hostOriginGuard`+Bearer(403/401/200)를 실측했습니다.
4. **AWS 인젝션 재현**: 자격 증명 없이 `render_template()` 인메모리로 IAM Role·Policies·CloudFront JS·`\u2028` 패치 전·후를 비교했습니다.
5. **5계층 방어·점검**: Pipelock·MCP-Scan·AgentShield·SDK 가드의 빈칸을 대조하고 30초 로컬 점검 명령 4종을 정리했습니다.

### UI-TARS-desktop은 1줄 패치 후에도 npm 1.2.4가 미패치 상태이며 무인증 RCE 3경로가 열려 있습니다

`CVE-2026-81735`(CVSS 10.0)는 CLI 도움말이 `localhost`라고 안내하면서 `startServer.ts:259`가 `'::'` 전 인터페이스에 바인딩해 터졌습니다. 커밋 `c2ad42e`가 `'127.0.0.1'`로 1줄을 고쳤지만 npm 재배포를 하지 않아, 2026-12-27 기준 `npx @agent-infra/mcp-server-commands --port 8089`는 여전히 미패치 `mcp-http-server@1.2.4`를 내려받습니다.

루프백(`127.0.0.1:18089`) 실측에서 `c2ad42e` 적용 후에도 인증 헤더·세션 ID 없이 `tools/call run_command`·`run_script`뿐 아니라 사각지대인 `prompts/get run_command`(`server.ts:86`)까지 모두 HTTP 200으로 셸 명령을 실행했습니다.

*[그림] 로컬 HTTP 바인딩 노출(UI-TARS-desktop)과 클라우드 파라미터 인젝션(AWS Serverless MCP) 두 대표 공격 표면 대조입니다.*

*[그림] startServer.ts:259 1줄 diff, 진입점 middlewares 누락, 2026-12-27 기준 아직 미패치인 npm 1.2.4 공급망 공백입니다.*

### 127.0.0.1 고정만으로는 브라우저 DNS Rebinding을 막지 못하며, Host·Origin·Bearer 3중 가드가 필수입니다

`c2ad42e` 루프백 서버에 스푸핑 `Host: evil-rebind.example:18089`와 `Origin: https://evil-rebind.example`을 보내자 `POST /mcp`와 `GET /sse` 모두 HTTP 200으로 통과했습니다. 기본 `stateless=true` 때문에 세션 ID 탈취조차 필요 없습니다.

`middlewares`에 `hostOriginGuard`와 `timingSafeEqual` Bearer 인증을 붙이자 스푸핑 Host·Origin·SSE는 HTTP 403, 무인증 요청은 HTTP 401로 즉시 차단되고 정상 요청만 HTTP 200으로 통과했습니다.

*[그림] 127.0.0.1 고정 이후에도 브라우저 DNS Rebinding이 로컬 MCP 셸을 장악하는 6단계 시퀀스와 MCP 스펙 3중 방어선입니다.*

*[그림] c2ad42e 기본값(HTTP 200 허용) 대 hostOriginGuard+bearerAuth 적용 후(403/401/200) 실측 매트릭스입니다.*

### AWS Serverless MCP는 로컬 stdio 서버인데도 템플릿 인젝션으로 IAM 역할과 CloudFront JS를 변조합니다

`CVE-2026-155803`(`GHSA-55vw-9v3p-3p7g`, CVSS 8.4)은 포트가 0개인 로컬 `stdio` 서버에서 발생했습니다. README 원클릭 배지가 `--allow-write`를 기본 켜 두고 `deploy_service.py`가 `confirm_changeset=false`·`CAPABILITY_IAM`을 고정하는 구조에서, `backend.j2`·`frontend.j2:110`이 무검증 값을 보간했습니다.

오프라인 인메모리 재현에서 패치 전(`471300e7`)은 IAM Role·`AdministratorAccess`·CloudFront JS·`\u2028` 4종이 모두 주입됐습니다. 패치 후(`0.2.5`/`9ea99636`)는 Pydantic 정규식·`| tojson`·`yaml_safe_finalize`(5종 줄바꿈 5/5 차단)와 `pytest` 519/519(보안 55/55) 통과를 확인했습니다.

*[그림] README --allow-write, 무검증 Jinja2, CAPABILITY\_IAM 자동 배포 3중 증폭 구조와 0.2.5 4중 수정 내역입니다.*

*[그림] 패치 전(471300e7) 대 패치 후(9ea99636) 4종 인젝션 페이로드 오프라인 인메모리 실측 및 렌더링 YAML 비교입니다.*

### awslabs/mcp 2026년 22건 권고가 보여 주듯, 모든 도구 파라미터를 비신뢰 입력으로 다뤄야 합니다

2026년 한 해 `awslabs/mcp`에서만 22건(Critical 1 · High 9 · Medium 12)의 보안 권고가 발행됐습니다. 경로 탈출(5건), SQL·정책 우회(5건), 코드·템플릿·인자 인젝션(4건) 등 도구 파라미터가 하위 시스템과 맞닿는 지점에서 취약점이 반복됐습니다.

`stdio` 전환은 UI-TARS 유형을 막지만 AWS 유형에는 무력하고, 입력 화이트리스트는 AWS 유형을 막지만 열린 HTTP 포트를 닫지 못합니다.

*[그림] awslabs/mcp 2026년 공개 보안 권고 22건의 원인 유형별 분포와 대표 고위험 CVE 6건입니다.*

*[그림] 로컬 HTTP 바인딩 노출(UI-TARS) 대 클라우드 파라미터 인젝션(AWS Serverless) 6개 축 구조 대비입니다.*

### Pipelock · MCP-Scan · AgentShield · 프로토콜 가드를 5계층으로 겹쳐야 빈칸이 닫힙니다

`AgentShield`는 `.mcp.json` 시크릿·`npx -y`를 0.13초에 잡지만 `@latest`와 한국어 지시를 놓치고, `Pipelock`은 DLP·SSRF·세션 `taint`와 Ed25519 영수증을 제공하지만 기본 `warn` 설정·한국어 도구 오염·macOS `169.254/16` 우회 한계가 있습니다. `MCP-Scan`(`snyk/agent-scan`)은 도구 설명 오염과 Tool Pinning에 강합니다.

① 정적 감사 → ② `stdio` 우선 또는 `127.0.0.1`+`Host/Origin`+Bearer → ③ 런타임 프록시(`Pipelock` `block`+`taint`) → ④ `--allow-write` 해제·화이트리스트 → ⑤ Linux 컨테이너·최소 권한 IAM·사후 감사의 5계층으로 빈칸을 메워야 합니다.

*[그림] 실행 전 감사부터 OS·클라우드 격리까지 이어지는 MCP 서버 실전 5계층 심층 방어 아키텍처입니다.*

*[그림] Pipelock · MCP-Scan(snyk/agent-scan) · AgentShield · 프로토콜/SDK 가드 4축 비교 및 두 CVE 커버리지입니다.*

### 격리 환경 직접 실측 핵심 수치

- 10.0 / 8.4 CVSS 4.0: UI-TARS `CVE-2026-81735`(Critical) 대 AWS Serverless `CVE-2026-155803`(High)
- 3 / 3 HTTP 200: `c2ad42e` 후에도 루프백 무인증 RCE 3경로 및 DNS Rebinding 통과
- 4/4 → 0/4 인젝션 차단: AWS `471300e7` 대 `0.2.5`(`9ea99636`) 인메모리 4종 및 `pytest` 519/519 PASS
- 22건 2026 GHSA: `awslabs/mcp` 2026년 공개 보안 권고(Critical 1 · High 9 · Medium 12)

### 격리 실측 및 패치 비교 요약

**직접 검증한 방어 효과**

- `middlewares`에 `Host/Origin` 화이트리스트와 `timingSafeEqual` Bearer 인증을 추가해 DNS Rebinding(403)·무인증(401)을 차단했습니다.
- AWS Serverless MCP `0.2.5`는 Pydantic 정규식·`| tojson`·`yaml_safe_finalize`(5종 줄바꿈 5/5 차단)·`json.dumps` 4중 방어와 519건 테스트를 통과했습니다.
- `stdio` 우선, `--allow-write` 해제, `Pipelock` `taint`, `MCP-Scan`·`AgentShield` 조합으로 두 축을 계층별 방어할 수 있습니다.

**확인된 잔존 위험과 사각지대**

- 2026-12-27 기준 npm `mcp-http-server@1.2.4`와 이를 의존하는 `commands@1.2.29`·`filesystem@1.2.29`는 여전히 미패치(`'::'`) 상태입니다.
- `c2ad42e` 소스 빌드에도 인증·`Host/Origin` 검증이 없어 `127.0.0.1`에서 DNS Rebinding과 `prompts/get` RCE가 남습니다.
- AWS README 원클릭 배지가 여전히 `--allow-write`를 포함하며, `0.2.5` 업그레이드만으로 기배포 IAM·CloudFront 리소스는 지워지지 않습니다.

### 로컬 바인딩 노출(UI-TARS) 대 클라우드 파라미터 인젝션(AWS Serverless)

**UI-TARS-desktop (CVE-2026-81735)**

- `::` 바인딩 + 무인증 + `Host/Origin` 미검증으로 LAN·브라우저에서 호스트 셸 RCE에 도달합니다.
- 1줄 패치(`c2ad42e`)가 npm `1.2.4`에 미배포되어 공급망 공백과 DNS Rebinding이 남습니다.
- `stdio` 전환, HTTP 시 `127.0.0.1`+`Host/Origin`+Bearer 강제, `lsof` 감사가 핵심입니다.

**AWS Serverless MCP (CVE-2026-155803)**

- 로컬 `stdio` 전용이지만 `--allow-write`와 `CAPABILITY_IAM` 자동 배포가 맞물려 IAM·CloudFront가 변조됩니다.
- PyPI `0.2.5`에서 4중 방어와 55건 회귀 테스트를 배포했으나 기배포 리소스 수동 감사가 필요합니다.
- `--allow-write` 해제, 최소 권한 IAM, `Pipelock` 세션 `taint`와 입력 화이트리스트가 핵심입니다.

### 실무 적용 가이드

**적합한 경우**

- 워크스테이션에 HTTP/SSE 또는 클라우드 쓰기 MCP 서버를 운영하는 개발 팀
- `@agent-infra` MCP나 `awslabs.aws-serverless-mcp-server`를 이미 설정한 사용자
- AgentShield·MCP-Scan·Pipelock으로 팀 표준 MCP 보안 베이스라인을 구축할 때

**맞지 않는 경우**

- `127.0.0.1` 고정이나 `stdio` 전환 한 가지로 모든 MCP 위협이 막힌다고 볼 때
- 컨테이너 격리·IAM 분리 없이 정규식 프록시(`warn` 기본값)만 두고 전권 쓰기를 열 때

### 활용 시나리오

- **개발자 PC의 무인증 HTTP MCP 포트와 DNS Rebinding 노출을 30초 안에 점검할 때** [직접 확인]: `lsof -nP -iTCP -sTCP:LISTEN`으로 `*:port`·`[::]:port`를 찾고, 스푸핑 `Host`·`Origin` `curl` 1회로 `403`/`401` 거부 여부를 확인합니다.
- **커스텀 HTTP MCP 서버에 DNS Rebinding과 무인증 차단 미들웨어를 붙일 때** [직접 확인]: `127.0.0.1` 고정 위에 `Host`/`Origin` 화이트리스트(403)와 `timingSafeEqual` Bearer 토큰(401)을 Express 라우트 앞단에 둡니다.
- **템플릿·코드 생성 도구가 있는 클라우드 MCP를 안전하게 운영할 때** [직접 확인]: `aws-serverless-mcp-server >= 0.2.5`로 올리고 `--allow-write`를 기본 해제하며, Pydantic 화이트리스트·`| tojson`·`finalize` 패턴을 적용합니다.
- **외부 MCP 서버를 사내 개발 환경에 들이기 전 다층 검문소를 세울 때** [일부 확인]: 정적 설정은 `AgentShield`, 도구 설명·핀닝은 `MCP-Scan`, 런타임 DLP·`taint`는 `Pipelock`(`block`)과 Linux 컨테이너로 분리합니다.

### 설치 전 확인 사항

- [높음] 2026-12-27 기준 npm `mcp-http-server@1.2.4`와 이를 의존하는 `commands@1.2.29`·`filesystem@1.2.29`는 `c2ad42e` 미반영(`::` 노출) 상태이므로 `stdio`를 쓰거나 `--host 127.0.0.1`+인증 미들웨어를 강제합니다.
- [높음] `awslabs.aws-serverless-mcp-server < 0.2.5`를 `--allow-write`로 실행한 이력이 있으면 `0.2.5` 업그레이드 후에도 기존 CloudFormation 스택·IAM 역할·CloudFront Function을 수동 감사해야 합니다.
- [중간] `127.0.0.1` 고정만으로는 DNS Rebinding을 막지 못하며, `commands` 서버는 `tools/call` 외에 `prompts/get run_command`도 `execAsync`를 직접 실행합니다.

### 로컬 워크스테이션 30초 MCP 보안 점검 명령

본인 PC의 리스닝 포트, DNS Rebinding 차단, 설정·도구 스캔, 기존 AWS 스택을 순서대로 확인합니다.

```
lsof -nP -iTCP -sTCP:LISTEN | grep -E 'node|python|uv|mcp'
curl -s -o /dev/null -w "rebind=%{http_code}\n" -H "Host: evil.example:8089" -H "Origin: https://evil.example" -H "Content-Type: application/json" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' http://127.0.0.1:8089/mcp
npx --yes ecc-agentshield@1.6.0 scan --path . --format json && uvx snyk-agent-scan@latest scan
aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE UPDATE_COMPLETE --output table
```

## 세 줄 요약

- **ByteDance UI-TARS-desktop(`CVE-2026-81735`, CVSS 4.0 10.0)**은 `mcp-http-server`가 CLI 도움말("Default is localhost")과 달리 `'::'` 전체 인터페이스에 무인증 바인딩하고 `commands` 서버가 `run_command`·`run_script`·`prompts/get` 3경로로 `child_process.exec`를 노출한 사건입니다. GitHub 커밋 `c2ad42e`가 `127.0.0.1`로 1줄만 고쳤지만, **2026-12-27 기준 npm 레지스트리의 `mcp-http-server@1.2.4`는 아직 미패치 상태**이며 패치 후에도 `Host`·`Origin`·토큰 검증이 없어 루프백 DNS Rebinding이 그대로 `HTTP 200`으로 통과함을 실측했습니다.
- **AWS Serverless MCP Server(`CVE-2026-155803` · `GHSA-55vw-9v3p-3p7g`, CVSS 4.0 8.4)**는 로컬 `stdio` 서버라도 README 권장 `--allow-write`와 `confirm_changeset=false`·`CAPABILITY_IAM` 조합 위에서 무검증 Jinja2 보간이 **SAM YAML `AWS::IAM::Role` 주입과 CloudFront Function JS 변조**로 이어진 사례입니다. 오프라인 인메모리 재현에서 패치 전(`471300e7`)은 4종 페이로드가 모두 주입됐고, 패치 후(`9ea99636` · PyPI `0.2.5`)는 Pydantic 화이트리스트·`| tojson`·`yaml_safe_finalize` 3중 가드와 `pytest` 519/519(신규 보안 55/55) 통과로 차단됨을 확인했습니다.
- 로컬 `stdio` 전환만으로는 클라우드 파라미터 인젝션을 못 막고, 클라우드 입력 검증만으로는 로컬 바인딩·DNS Rebinding을 못 막습니다. 따라서 **① 정적 감사(AgentShield·MCP-Scan) → ② 전송·Origin·Bearer 강제 → ③ 런타임 프록시(Pipelock) → ④ 최소 권한·화이트리스트 → ⑤ 컨테이너·IAM 격리 및 사후 감사**의 5계층 심층 방어로 빈칸을 메워야 합니다.

> **주의: 안전 격리 검증 원칙과 범위**
>
> 모든 코드 해부와 실행 검증은 Fieldbook 저장소 밖 임시 폴더(`/tmp/mcp-sec-lab/`)에서만 수행했습니다. 외부 타깃이나 공용 네트워크에 포트를 한 번도 노출하지 않았습니다. `UI-TARS-desktop`의 패치 전 기본 바인딩(`'::'`) 확인은 실제 OS 소켓을 열지 않고 `net.Server.prototype.listen` 스파이로 전달 인자만 가로채 계측했으며, 실구동 Streamable HTTP·SSE·DNS Rebinding 프로브는 전량 `127.0.0.1` 루프백 전용 임시 포트(`18089`·`18090`)에서만 실행한 뒤 즉시 종료했습니다. `AWS Serverless MCP` 검증 역시 AWS 자격 증명과 클라우드 호출을 일절 사용하지 않고 `render_template()` 인메모리 YAML 파싱과 오프라인 `pytest`로만 수행했습니다.

Model Context Protocol(MCP)은 2025년 이후 코딩 에이전트와 데스크톱 에이전트가 로컬 셸, 파일시스템, 브라우저, 클라우드 인프라에 접근하는 사실상 표준 인터페이스로 자리 잡았습니다. 하지만 연결이 쉬워진 만큼, 개발자 워크스테이션에 올려 둔 MCP 서버 하나가 곧장 원격 코드 실행(RCE)이나 클라우드 계정 탈취의 관문이 되는 실전 취약점이 2026년 들어 잇따라 터지고 있습니다.

흥미로운 지점은 2026년 하반기를 대표하는 두 MCP 보안 사고가 **정반대 계층의 공격 표면**을 드러낸다는 사실입니다. 첫 번째 사례인 ByteDance `UI-TARS-desktop`(`CVE-2026-81735`, 작성 시점 2026-12-27 기준 GitHub 스타 39,598개)은 **전송·네트워크 경계의 바인딩 오설정과 무인증** 문제입니다. 반면 두 번째 사례인 `awslabs/mcp`의 `AWS Serverless MCP Server`(`CVE-2026-155803` · `GHSA-55vw-9v3p-3p7g`, 스타 10,068개)는 네트워크 포트를 단 하나도 열지 않는 순수 로컬 `stdio` 서버에서 발생한 **도구 파라미터 템플릿 인젝션** 문제입니다.

이번 글에서는 두 프로젝트의 1차 보안 권고, 실제 패치 전·후 커밋, 그리고 npm·PyPI 배포 아티팩트까지 직접 내려받아 코드 레벨로 해부하고 격리 환경에서 실측 검증했습니다. 나아가 기존 Fieldbook에서 직접 검증한 [Pipelock](2026-12-01-pipelock.html), [AgentShield](2026-12-01-ecc.html), 그리고 `MCP-Scan`(`snyk/agent-scan`)과 프로토콜·OS 수준 방어층을 엮어, 팀과 개인이 오늘 당장 적용할 수 있는 5계층 방어 아키텍처와 30초 점검 체크리스트를 정리했습니다.

## 두 실전 사건으로 본 MCP 서버 2대 공격 표면

MCP 서버 보안 논의를 흔히 "외부 네트워크에 HTTP 포트를 열지만 않으면 안전하다" 혹은 반대로 "프롬프트 인젝션만 조심하면 된다"로 단순화하곤 합니다. 그러나 `UI-TARS-desktop`과 `AWS Serverless MCP`를 나란히 해부해 보면, 두 취약점은 공격이 들어오는 문과 폭발하는 방식이 완전히 다릅니다.

*[그림] 실전 MCP 서버 2대 공격 표면 구조입니다. 축 A(로컬 HTTP 바인딩 노출)는 에이전트나 LLM을 거치지 않고도 호스트 셸을 장악하며, 축 B(클라우드 파라미터 인젝션)는 로컬 stdio 격리를 통과해 개발자 AWS 계정에 영구 리소스를 심습니다.*

축 A(`UI-TARS-desktop`)는 공격자가 에이전트를 속일 필요조차 없는 **직접 네트워크·브라우저 침입**입니다. 서버가 `'::'`로 열려 있으면 같은 Wi-Fi나 사내 LAN의 누구나, 그리고 `127.0.0.1`로 묶인 뒤에도 `Host`·`Origin` 검증이 빠져 있으면 피해자가 방문한 악성 웹페이지의 DNS Rebinding 스크립트가 단일 `POST /mcp` 요청 한 번으로 `child_process.exec`를 호출합니다.

반면 축 B(`AWS Serverless MCP`)는 **로컬 `stdio` 파이프 안에서 정상 JSON-RPC 규격대로 실행되는 의미·파라미터 공격**입니다. 외부 포트가 0개여도 에이전트가 웹 문서, GitHub 이슈, 외부 저장소 README를 읽는 과정에서 간접 프롬프트 인젝션에 오염되면, `deploy_webapp` 도구에 개행 문자나 따옴표가 섞인 파라미터를 넘겨 CloudFormation YAML이나 CloudFront Function JavaScript를 변조합니다.

## 사례 1 해부: ByteDance UI-TARS-desktop (CVE-2026-81735)

`CVE-2026-81735`는 CVSS 4.0 기준 만점인 **10.0 Critical**(`AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:H/VA:H/SC:H/SI:H/SA:H`, CWE-306 Missing Authentication)을 받은 초고위험 취약점입니다. 원인은 ByteDance `UI-TARS-desktop` 모노레포 안의 공용 HTTP 래퍼 패키지 `packages/agent-infra/mcp-http-server`와 이를 호출하는 공식 MCP 서버들(`commands`, `filesystem`, `browser`)의 설계가 맞물린 데 있습니다.

### 패치 전(e9f3387) 대 패치 후(c2ad42e) 코드 해부와 npm 배포 공백

GitHub REST API로 수정 커밋 `c2ad42e3eb9b27830db41a3e6f51ca7179d9b168`(PR `#1918`, `2026-07-01T03:03:17Z` 병합)과 부모 커밋 `e9f3387`의 전체 diff를 추출해 확인했습니다. 런타임 코드에서 바뀐 줄은 `packages/agent-infra/mcp-http-server/src/startServer.ts` 259행 **단 한 줄**이었습니다.

```
// packages/agent-infra/mcp-http-server/src/startServer.ts (L259)
-  const HOST = host || '::';        // e9f3387 (패치 전) — IPv6/IPv4 전 인터페이스 노출
+  const HOST = host || '127.0.0.1'; // c2ad42e (PR #1918) — 루프백 고정
   const PORT = Number(port || process.env.PORT || 8080);
```

코드를 더 파고들어 보니 단순한 바인딩 실수보다 훨씬 심각한 세 가지 사실이 추가로 드러났습니다.

1. **CLI 도움말과 실제 코드의 정면 모순:** 패치 전 커밋(`e9f3387`)에서도 `mcp-servers/commands/src/index.ts`, `filesystem/src/index.ts`, `browser/src/index.ts`의 `--host` 옵션 설명은 모두 `"Default is localhost. Use 0.0.0.0 to bind to all interfaces."`라고 적혀 있었습니다. 개발자는 `--port 8089`만 주면 로컬 전용으로 뜬다고 믿고 실행했지만, 실제로는 `'::'`로 전 네트워크에 포트가 열렸습니다.
2. **npm 레지스트리 17개월 배포 공백(2026-12-27 현재 진행형):** PR `#1918`은 `package.json` 버전을 `1.2.4`에서 올리지 않았고 npm 재배포도 수행하지 않았습니다. 2026년 12월 27일 직접 `npm view mcp-http-server`와 공식 타볼(`mcp-http-server-1.2.4.tgz`, `2025-07-21` 배포)을 내려받아 해부한 결과, `dist/startServer.js:177`과 `dist/startServer.mjs:138`에 **여전히 `const HOST = host || '::';`가 그대로 남아 있었습니다.** 최신 `@agent-infra/mcp-server-commands@1.2.29`와 `@agent-infra/mcp-server-filesystem@1.2.29`(`2026-05-14` 배포) 역시 `"mcp-http-server": "1.2.4"`에 의존하므로, 오늘 `npx @agent-infra/mcp-server-commands --port 8089`를 치면 **아직도 미패치 코드가 내려받아집니다.**
3. **진입점 3종 모두 인증 미들웨어 미전달:** `startServer.ts`는 `middlewares?: MiddlewareFunction[]`를 선택 인자로 열어 두었지만, `commands/src/index.ts:33`과 `filesystem/src/index.ts:48` 모두 `host`, `port`, `createMcpServer`만 넘기고 `middlewares`를 아예 넘기지 않습니다.

*[그림] UI-TARS-desktop 패치 diff와 공급망 배포 공백 타임라인입니다. GitHub 소스는 2026년 7월에 고쳐졌지만 패키지 버전 동결(1.2.4)과 npm 미배포 때문에 레지스트리 설치 경로는 여전히 취약합니다.*

### 격리 루프백 실측 ①: 바인딩 스파이와 숨은 3번째 실행 싱크(prompts/get)

호스트 네트워크에 취약 포트를 노출하지 않으면서 패치 전·후 차이를 실측하기 위해, `/tmp/mcp-sec-lab/uitars-lab/`에 npm `mcp-http-server@1.2.4`와 `@agent-infra/mcp-server-commands@1.2.29`를 `--ignore-scripts`로 격리 설치하고 두 단계 실험을 실행했습니다.

첫 번째 실험에서는 실제 OS 소켓을 열기 전에 `net.Server.prototype.listen`을 가로채 `host` 인자를 생략했을 때 전달되는 바인딩 주소를 대조했습니다. npm `1.2.4` 원본은 `{ port: 8089, host: "::" }`(`http://[::]:8089/mcp`)를 호출한 반면, `c2ad42e` 1줄 패치를 적용한 사본은 `{ port: 8089, host: "127.0.0.1" }`(`http://127.0.0.1:8089/mcp`)를 호출했습니다.

두 번째 실험에서는 패치 후 코드(`c2ad42e`)를 **`127.0.0.1:18089` 루프백 전용**으로 띄우고 실제 Streamable HTTP JSON-RPC 요청을 보냈습니다. 여기서 중요한 코드 레벨 사실이 하나 더 확인됐습니다. 보안 권고 대부분은 `tools/call`의 `run_command`만 지목하지만, `packages/agent-infra/mcp-servers/commands/src/server.ts`를 통째로 읽으면 OS 명령 실행 싱크가 **총 3개** 존재합니다.

- `tools/call` · `run_command`(`server.ts:36, 134`): `promisify(child_process.exec)`에 입력 문자열을 그대로 전달합니다.
- `tools/call` · `run_script`(`server.ts:52, 169`): 호출자가 고른 인터프리터(`bash`, `python` 등)의 `stdin`으로 스크립트를 파이프 실행합니다.
- **`prompts/get` · `run_command`(`server.ts:75, 86`):** 도구 호출이 아니라 MCP 프롬프트 조회 엔드포인트인데도 핸들러 내부에서 `await execAsync(command)`를 직접 호출합니다. 즉, 프록시나 가드에서 `tools/call`만 차단해도 `prompts/get` 경로가 뚫려 있으면 동일한 임의 명령 실행이 가능합니다.

*실행 결과*

```
# 1) 소켓 비개방 net.Server.listen 스파이 비교 (host 생략 시)
pre_patch_npm_1_2_4 : { port: 8089, host: "::" }        → http://[::]:8089/mcp
post_patch_c2ad42e  : { port: 8089, host: "127.0.0.1" } → http://127.0.0.1:8089/mcp

# 2) 패치 후(c2ad42e) 127.0.0.1:18089 무인증·무세션 호출 실측
Probe A (tools/list, no Auth)             → HTTP 200  tools: ["run_command", "run_script"]
Probe B (tools/call run_command, no Auth) → HTTP 200  STDOUT: "FIELDBOOK_LOOPBACK_RCE_OK\nDarwin arm64\n"
Probe C (prompts/get run_command, no Auth)→ HTTP 200  STDOUT: "FIELDBOOK_PROMPT_EXEC_OK\n"
```

*[그림] 격리 루프백 환경 실측 ①입니다. 커밋 c2ad42e 적용 후에도 인증 헤더와 세션 ID 없이 단일 POST /mcp 요청만으로 tools/call과 prompts/get 양쪽에서 셸 명령이 즉시 실행됐습니다.*

### 격리 루프백 실측 ②: 127.0.0.1 패치 후에도 뚫리는 DNS Rebinding과 미들웨어 하드닝

여기서 실무자가 가장 자주 빠지는 오해가 나옵니다. "어차피 `c2ad42e`처럼 `127.0.0.1`에만 바인딩하면 외부 공격자는 접속할 수 없으니 안전한 것 아닌가?"라는 생각입니다. 정답은 **아니요**입니다. 로컬 HTTP MCP 서버에 `Host`·`Origin` 검증과 인증 토큰이 없으면, 개발자의 웹 브라우저 자체가 로컬 `127.0.0.1`로 요청을 대리 배달하는 **DNS Rebinding**의 숙주(Confused Deputy)가 됩니다.

*[그림] 127.0.0.1 고정 이후에도 유효한 DNS Rebinding 공격 시퀀스입니다. startServer.ts가 기본 stateless = true라 공격자는 세션 ID를 얻을 필요 없이 단일 POST /mcp 한 번으로 명령을 실행합니다.*

실제로 `c2ad42e`가 적용된 `127.0.0.1:18089` 서버에 스푸핑된 `Host: evil-rebind.example:18089`와 `Origin: https://evil-rebind.example` 헤더를 실어 `POST /mcp`와 `GET /sse`를 보낸 결과, **둘 다 아무런 제지 없이 `HTTP 200 OK`를 반환하며 명령 실행과 SSE 세션 발급에 성공**했습니다. Model Context Protocol 공식 Streamable HTTP 보안 스펙이 `Origin` 검증과 `403 Forbidden` 거부를 **MUST(필수)** 요건으로 명시하는 이유를 눈으로 확인한 셈입니다.

이어서 동일한 서버 코드에 `startSseAndStreamableHttpMcpServer`가 이미 지원하는 `middlewares` 옵션으로 20줄짜리 `hostOriginGuard` + `bearerAuth`(`crypto.timingSafeEqual`) 미들웨어를 붙여 `127.0.0.1:18090`에서 같은 프로브를 반복했습니다. 결과는 선명했습니다. 스푸핑된 `Host`와 `Origin`은 즉시 **`HTTP 403 Forbidden`**으로, 토큰이 빠진 로컬 요청은 **`HTTP 401 Unauthorized`**로 차단됐고, 정상 `Host`와 유효한 Bearer 토큰을 갖춘 요청만 **`HTTP 200 OK`**로 통과했습니다.

*[그림] c2ad42e 기본 상태(18089)와 Host/Origin+Bearer 미들웨어 하드닝 상태(18090)의 실측 비교표입니다. 기존 middlewares 훅만 제대로 채워도 DNS Rebinding과 로컬 무인증 RCE를 즉시 차단할 수 있습니다.*

## 사례 2 해부: AWS Serverless MCP 템플릿 인젝션 (CVE-2026-155803)

두 번째 사례는 "그렇다면 HTTP 포트를 아예 열지 않고 로컬 `stdio` MCP 서버만 쓰면 안전할까?"라는 질문에 정면으로 반례를 던집니다. `awslabs/mcp` 모노레포의 `awslabs.aws-serverless-mcp-server`(`< 0.2.5`)에서 공개된 **`CVE-2026-155803`**(`GHSA-55vw-9v3p-3p7g`, AWS Security Bulletin `2026-237-AWS`, `2026-12-21` 공개)은 CVSS 4.0 **8.4 High**(`CVSS:4.0/AV:L/AC:L/AT:N/PR:N/UI:A/VC:H/VI:H/VA:H/SC:N/SI:N/SA:N`, CWE-94 / CWE-1336) 등급의 템플릿 인젝션 취약점입니다.

### README 기본값 · 무검증 Jinja2 · CAPABILITY\_IAM 3중 증폭 구조

`awslabs/mcp` 저장소에서 패치 전 커밋(`471300e7`)과 수정 커밋(`9ea99636`, PR `#5320`, `2026-12-16` 병합 → PyPI `0.2.5` `2026-12-21` 배포)을 직접 대조해 보면, 이 취약점이 단순한 템플릿 버그가 아니라 **세 가지 설정·설계 요인이 겹쳐 폭발력을 키운 구조**임을 알 수 있습니다.

1. **README 원클릭 설치 배지의 `--allow-write` 기본 탑재:** `src/aws-serverless-mcp-server/README.md` 45행(Kiro·Cursor·VS Code 원클릭 배지)과 55~58행 권장 JSON 설정은 모두 `"awslabs.aws-serverless-mcp-server@latest"`에 `"--allow-write"`와 `"--allow-sensitive-data-access"`를 기본 인자로 포함하고 있습니다. 게다가 서버는 개발자 PC의 로컬 `AWS_PROFILE` 자격 증명을 그대로 사용합니다.
2. **YAML·JS 문맥을 무시한 Jinja2 보간:** 패치 전 `template/renderer.py`는 `autoescape=select_autoescape(['html', 'xml'])`를 썼는데, 정작 렌더링 대상은 `backend.j2`·`fullstack.j2`(SAM YAML)와 `frontend.j2`(CloudFormation YAML + 내부 CloudFront JavaScript)여서 자동 이스케이프가 전혀 작동하지 않았습니다. `models.py`의 `runtime`, `stage`, `environment`, `index_document` 필드에도 정규식 화이트리스트가 없었습니다.
3. **무확인 `CAPABILITY_IAM` 자동 배포:** `tools/webapps/utils/deploy_service.py:274~281`은 배포용 `samconfig.toml`을 생성하면서 `confirm_changeset = false`와 `capabilities = "CAPABILITY_IAM"`을 고정 기록합니다. 즉, 템플릿에 악성 `AWS::IAM::Role`이 한 줄만 끼어들어도 사용자 승인 절차 없이 곧장 AWS 계정에 IAM 역할이 생성됩니다.

*[그림] CVE-2026-155803의 공격 증폭 구조와 커밋 9ea9963(PyPI 0.2.5)의 4중 수정 내역입니다. UI-TARS-desktop의 1줄 패치와 달리 입력 경계·템플릿 필터·전역 백스톱·TOML 직렬화까지 4겹으로 잠갔습니다.*

### 격리 인메모리 실측: 4종 인젝션 벡터와 패치 전·후 YAML 비교

AWS 계정을 전혀 건드리지 않고 패치 전(`471300e7`)과 패치 후(`9ea99636`)의 동작 차이를 정밀하게 확인하기 위해, `awslabs/mcp`를 임시 폴더에 스파스 체크아웃해 `render_template()`를 오프라인 인메모리로 호출했습니다. 네 가지 공격 벡터 모두 실측 결과가 명확히 갈렸습니다.

- **V1. `backend.runtime`을 통한 `AWS::IAM::Role` YAML 주입:** `runtime` 값에 개행(`\n`)과 들여쓰기를 넣어 신규 리소스 `InjectedAuditRole`(`Type: AWS::IAM::Role`)을 붙이자, 패치 전(`471300e7`)은 유효한 SAM YAML을 그대로 렌더링해 PyYAML 파싱 결과 `Resources`가 `["ApiGateway", "ApiFunction", "InjectedAuditRole"]` 3개로 늘어났습니다. 패치 후(`9ea99636`)는 `BackendConfiguration`의 `RUNTIME_PATTERN = r'^[a-z][a-z0-9.]*$'`가 즉시 `ValidationError`로 차단했습니다.
- **V2. `backend.environment` 값을 통한 `AdministratorAccess` 정책 주입:** 환경변수 값에 `"prod\n Policies:\n - AdministratorAccess"`를 넣자, 패치 전은 `ApiFunction.Properties.Policies` 키가 실제로 생성돼 `["AdministratorAccess"]`가 붙었습니다. 패치 후는 `backend.j2:35`의 `{{ value | tojson }}` 필터가 JSON 이중따옴표 문자열 스칼라로 봉인해 구조 탈출을 막았습니다.
- **V3. `frontend.index_document`를 통한 CloudFront Function JS 변조:** `frontend.j2:110`의 `request.uri = '/{{ frontend_configuration.index_document }}';`에 `"index.html'; request.uri = '/injected-edge-route'; //"`를 주입하자, 패치 전은 `RouterFunction.Properties.FunctionCode`(`AutoPublish: true`)에 임의 JavaScript를 그대로 삽입했습니다. 패치 후는 `DOCUMENT_PATTERN = r'^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*$'`가 따옴표와 세미콜론을 입구에서 차단했습니다.
- **V4. YAML 1.2 유니코드 줄바꿈(`\u2028`)과 `yaml_safe_finalize` 전역 백스톱:** 일반 `\n`만 막으면 YAML 1.2가 줄바꿈으로 해석하는 `\r`, `\x85`(NEL), `\u2028`(LS), `\u2029`(PS)으로 우회될 수 있습니다. 패치 전은 raw `\u2028`을 YAML에 그대로 찍었지만, 패치 후는 `| tojson` 이스케이프에 더해 Jinja2 전역 `finalize=yaml_safe_finalize`(`str.isprintable()`)를 직접 호출해 시험한 5종 줄바꿈 문자(`\n`, `\r`, `\x85`, `\u2028`, `\u2029`)가 **5/5 전부 `ValueError`로 차단**됐습니다.

*실행 결과*

```
# awslabs/mcp 공식 테스트 스위트 격리 실행 (커밋 9ea99636, CPython 3.10.20)
$ uv run pytest tests/test_template_rendering.py -v
55 passed, 11 warnings in 2.65s

$ uv run pytest -q --no-cov
519 passed, 17 warnings in 11.63s

# V4 yaml_safe_finalize 직접 검증 (5종 YAML 1.2 줄바꿈 문자)
LF / CR / NEL(\x85) / LS(\u2028) / PS(\u2029) → 5/5 BLOCKED (ValueError)
```

*[그림] 오프라인 인메모리 실측 결과입니다. 패치 전에는 4종 벡터가 모두 SAM YAML·CloudFront JS 구조를 변조했고, 0.2.5(9ea99636)에서는 모델 화이트리스트·tojson·yaml\_safe\_finalize 3중 방어와 55건 신규 보안 회귀 테스트가 정상 작동했습니다.*

여기서 `GHSA-55vw-9v3p-3p7g` 권고가 특히 강조하는 운영상 주의점이 하나 있습니다. **패키지를 `0.2.5`로 올려도 과거 `< 0.2.5` 버전으로 이미 AWS 계정에 배포된 CloudFormation 스택, IAM 역할, CloudFront Function은 자동으로 정리되지 않습니다.** 취약 버전을 `--allow-write`로 쓴 이력이 있다면 업그레이드 직후 반드시 기존 스택과 IAM 역할을 수동 감사해야 합니다.

### awslabs/mcp 2026년 보안 권고 22건으로 본 반복 패턴

`CVE-2026-155803`은 우연히 튀어나온 단일 사고가 아닙니다. 2026년 12월 27일 GitHub Security Advisories API로 `awslabs/mcp` 저장소의 공개 권고를 전수 집계한 결과, 2026년 한 해에만 **총 22건(Critical 1 · High 9 · Medium 12)**의 보안 권고가 발행됐습니다.

*[그림] awslabs/mcp 2026년 공개 보안 권고 22건의 유형 분포입니다. AWS 공식 팀처럼 패치와 테스트가 빠른 조직에서도 MCP 도구 파라미터가 파일 경로·SQL·코드 생성기·클라우드 API와 맞닿는 지점에서 취약점이 반복 발생했습니다.*

`postgres-mcp-server`의 읽기 전용 SQL 검증 우회 OS 명령 실행(`CVE-2026-87911`, Critical), `aws-healthomics` 워크플로 린팅 RCE(`CVE-2026-142134`, High), `aws-api-mcp` OAuth 토큰 Audience 검증 우회(`CVE-2026-115413`, High), `aws-healthlake` 페이지네이션 URL SSRF(`CVE-2026-15643`, High), 그리고 같은 `aws-serverless-mcp-server`의 선행 경로 탈출(`CVE-2026-116635`, Medium)까지 훑어보면 공통된 교훈이 선명해집니다. **AI 에이전트가 호출하는 모든 MCP 도구 파라미터는 웹 폼에서 넘어온 비신뢰 사용자 입력과 완전히 동일하게 취급해야 합니다.**

## 두 공격 표면의 구조적 대비: 왜 한쪽 방어만으로 충분하지 않은가

지금까지 해부한 `UI-TARS-desktop`(`CVE-2026-81735`)과 `AWS Serverless MCP`(`CVE-2026-155803`)를 6개 축으로 나란히 세워 보면, 한쪽 문제를 해결하는 처방이 다른 쪽에는 거의 효력이 없다는 점이 분명해집니다.

*[그림] 두 대표 취약점의 6축 구조 대비입니다. 로컬 stdio 강제와 127.0.0.1 바인딩은 축 A를 막지만 축 B에는 무력하고, 입력 화이트리스트는 축 B를 막지만 축 A의 무인증 포트를 닫아 주지 못합니다.*

두 사건의 바닥에 흐르는 공통점도 뚜렷합니다. 보안 업계에서 말하는 **"치명적 삼중 결합(Lethal Trifecta)"**—① 비신뢰 외부 입력 접근, ② 민감한 실행·클라우드 권한 보유, ③ 외부 통신·상태 변경 능력—위에 **"로컬 개발 도구니까 괜찮겠지"라는 기본값 과신**이 얹혔습니다. `UI-TARS-desktop`은 문서에 `localhost`라고 써 두고 실제로는 `'::'`로 열었고, `AWS Serverless MCP`는 안전 모드가 기본이라고 설명하면서도 원클릭 설치 배지에 `--allow-write`를 기본 박아 두었습니다. Fieldbook이 [Opensky 대 Freefall 비교](2026-12-25-opensky-vs-freefall.html)나 `transitions-refine` 분석에서도 반복 확인했던 "문서와 코드·설치 스크립트의 안전 설명 괴리" 패턴이 그대로 재현된 셈입니다.

## 실전 방어 가이드: 5계층 심층 방어와 도구 비교

단일 보안 도구나 단일 플래그로 MCP 서버의 모든 위협을 덮을 수는 없습니다. 실행 전 설정 감사부터 전송 계층, 런타임 프록시, 도구 내부 입력 검증, OS·클라우드 격리까지 **5개 계층을 겹쳐 빈칸을 메우는 심층 방어(Defense-in-Depth)**가 필요합니다.

*[그림] MCP 서버 실전 5계층 심층 방어 아키텍처입니다. 각 계층이 정확히 막는 위협과 단독 배치 시 남는 빈칸을 인접 계층으로 보완하도록 설계했습니다.*

### 실전 방어 도구 4축 비교: Pipelock · MCP-Scan · AgentShield · 프로토콜/SDK 가드

Fieldbook에서 이미 직접 로컬 모의 공격으로 검증한 [Pipelock](2026-12-01-pipelock.html)(`pipelab-org/pipelock`, 2026-12-27 기준 1,070★, Apache-2.0 코어)과 [AgentShield](2026-12-01-ecc.html)(`affaan-m/agentshield`, 1,567★, MIT), 그리고 Invariant Labs에서 출발해 Snyk로 통합된 `MCP-Scan`(`snyk/agent-scan`, 3,398★, Apache-2.0), 마지막으로 프로토콜·SDK 자체 가드를 한 표에 놓고 보면 역할 분담이 명확해집니다.

*[그림] 4종 방어 계층의 실제 탐지 범위와 확인된 사각지대 비교입니다. 특히 Fieldbook 실측에서 드러난 Pipelock의 기본 warn·한국어 도구 오염 미탐지·macOS 프록시 우회와 AgentShield의 한국어 지시·@latest 미탐지를 함께 반영했습니다.*

| 방어 도구 / 계층 | 주 방어 시점 | UI-TARS (CVE-2026-81735) 대응 | AWS Serverless (CVE-2026-155803) 대응 | 직접 확인된 실무 주의점 |
| --- | --- | --- | --- | --- |
| **프로토콜·SDK·OS 경계** (`stdio`, `127.0.0.1`, `Host/Origin`, Bearer, 화이트리스트) | 설계·기동 시점 (0순위 기준선) | **핵심 방어:** `stdio` 우선, HTTP 시 `127.0.0.1` + `Host/Origin` 403 + Bearer 401 강제 | **핵심 방어:** `--allow-write` 기본 해제, `0.2.5+` Pydantic 정규식 + `tojson` + `finalize` | 서버 개발자가 누락하거나 npm 배포가 멈추면(`1.2.4`) 무력화되므로 사용자가 포트·버전을 직접 확인해야 합니다. |
| **AgentShield** (`ecc-agentshield`, MIT) | 실행 전 정적 감사 (`.mcp.json`, 훅, 설정) | 설정 내 `npx -y`·시크릿 하드코딩·광범위 `Bash(*)` 0.13초 내 탐지 | `.mcp.json`의 위험 플래그·하드코딩 자격 증명 사전 점검 보조 | Fieldbook 실측 기준 `@latest`·한국어 지시·stdin 외부 전송 훅을 놓치며, `--path` 생략 시 `~/.claude`를 읽습니다. |
| **MCP-Scan** (`snyk/agent-scan`, Apache-2.0) | 등록 전 감사 + 도구 설명 핀닝·프록시 | 로컬 MCP 설정 인벤토리화 및 도구 설명 오염·Tool Shadowing 감시 | 도구 설명 변조(Tool Poisoning)·Rug Pull 해시 감시 (단, 서버 내부 템플릿 파싱 결함은 별도) | 도구 메타데이터·설명 공격에 특화돼 있어 호스트 바인딩(`'::'`)이나 서버 내부 YAML 생성 버그를 대체하지 못합니다. |
| **Pipelock** (`pipelab-org/pipelock`, Apache-2.0) | 런타임 HTTP·MCP 트래픽 방화벽 | `pipelock mcp proxy`로 `stdio` MCP 인자 시크릿·결과 인젝션·설명 drift 감시 및 Ed25519 영수증 기록 | **강력한 완충:** 세션 `taint`로 비신뢰 외부 문서를 읽은 세션의 후속 쓰기·배포 호출을 HITL 승인 전까지 동결 | Fieldbook 실측 기준 기본값이 `warn`이라 `block` 전환이 필요하고, 한국어 도구 오염 통과·macOS `169.254/16` 프록시 우회 때문에 Linux 컨테이너 격리가 병행돼야 합니다. |

### 팀·개인용 MCP 보안 하드닝 5단계 체크리스트

이론적인 권고에 그치지 않고, 개발자 PC와 팀 CI에서 30초 안에 바로 점검하고 조치할 수 있는 5단계 체크리스트로 정리했습니다.

*[그림] 실무에 바로 쓰는 5단계 하드닝 체크리스트와 4종 즉시 점검 명령입니다. lsof로 \*:port·[::]:port 리스너를 먼저 걷어 내고, curl 한 줄로 로컬 HTTP MCP의 Host·Origin 거부 여부를 확인합니다.*

1. **전송 방식과 리스닝 인터페이스 감사:** 같은 PC의 에이전트만 쓰는 MCP 서버는 HTTP/SSE 대신 **`stdio`**를 기본으로 둡니다. 불가피하게 HTTP/SSE를 열었다면 `lsof -nP -iTCP -sTCP:LISTEN` 출력에서 `*:port`나 `[::]:port`가 없는지 확인하고 반드시 `127.0.0.1`로 고정합니다.
2. **DNS Rebinding 및 무인증 자가 점검:** `127.0.0.1`에 열린 HTTP MCP 서버에 스푸핑된 `Host: evil.example:<port>`와 `Origin: https://evil.example`로 `POST /mcp`를 보내 **`HTTP 403`**이 나오는지, `Authorization` 헤더 없이 보내 **`HTTP 401`**이 나오는지 직접 확인합니다. 원격 HTTP MCP는 TLS(HTTPS)와 MCP OAuth 2.1(Audience 검증 포함)을 필수로 둡니다.
3. **버전·커밋 고정 및 레지스트리 공백 확인:** `.mcp.json`의 `@latest`와 `npx -y`를 제거하고 정확한 버전·체크섬으로 고정합니다. `mcp-http-server@1.2.4`처럼 GitHub 패치가 npm에 배포되지 않은 사례가 있으므로, 고위험 CVE가 걸린 패키지는 `node_modules` 안의 실제 빌드 파일(`dist/`)을 `grep`으로 확인합니다.
4. **도구 권한 최소화 및 쓰기 모드 분리:** `--allow-write`, `--allow-sensitive-data-access`, `run_command` 같은 파괴적 도구는 일상 읽기 세션에서 기본 비활성화합니다. 클라우드 MCP는 `iam:CreateRole`·`iam:AttachRolePolicy`·`AdministratorAccess`를 제외한 최소 권한 AWS 프로필을 별도로 발급해 연결하고, 배포 시 변경 세트 확인(`confirm_changeset = true`)을 켭니다.
5. **런타임 프록시·컨테이너 격리 및 사후 감사:** 외부 MCP 서버는 `pipelock mcp proxy`(`block` 모드 + 세션 `taint`)로 감싸고, 프록시 우회를 막기 위해 민감 작업은 Linux 컨테이너·네트워크 격리 안에서 돌립니다. `awslabs.aws-serverless-mcp-server < 0.2.5`를 `--allow-write`로 실행한 이력이 있다면 `aws cloudformation list-stacks`, IAM 역할, CloudFront Function 코드를 직접 대조해 의도치 않은 리소스가 남지 않았는지 사후 감사합니다.

## 종합 판단: MCP 보안의 출발점은 "기본값을 믿지 않는 실측"입니다

ByteDance `UI-TARS-desktop`(`CVE-2026-81735`)과 `AWS Serverless MCP`(`CVE-2026-155803`) 두 사례를 소스 코드와 격리 실행으로 끝까지 파고들며 확인한 가장 뼈아픈 교훈은 **"공식 저장소의 README·CLI 도움말·GitHub 패치 커밋만 보고 안전하다고 단정해서는 안 된다"**는 점입니다. CLI 도움말은 `localhost`라고 적혀 있었지만 실제 코드는 `'::'`를 열었고, GitHub에 `c2ad42e`가 병합된 지 반년이 지났지만 npm 레지스트리는 여전히 미패치 `1.2.4`를 내려주며, `127.0.0.1`로 고쳐도 DNS Rebinding은 그대로 열려 있었습니다. AWS Serverless MCP 역시 공식 문서가 읽기 전용 기본값을 강조했지만 원클릭 설치 배지에는 `--allow-write`가 기본으로 들어 있었습니다.

따라서 MCP 서버를 실무에 도입하는 팀이라면 새로운 서버를 `.mcp.json`에 한 줄 추가할 때마다 다음 세 가지를 습관으로 굳혀야 합니다. 첫째, **네트워크 포트를 여는 순간 `127.0.0.1` + `Host/Origin` 403 + Bearer 401 세 가지가 모두 살아 있는지 `curl`로 직접 찍어 확인합니다.** 둘째, **클라우드·파일·셸 쓰기 권한은 기본 꺼 두고, 읽기 세션과 쓰기 세션을 분리합니다.** 셋째, **정적 감사(AgentShield·MCP-Scan)와 런타임 프록시(Pipelock)를 Linux 컨테이너 격리 위에 겹쳐 배치해** 단일 방어선의 빈칸이 곧장 계정·호스트 장악으로 이어지지 않도록 끊어 두어야 합니다.

## 부록: 격리 검증 환경, 커밋·패키지 기록 및 재현 명령

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64, Node.js v24.16.0, CPython 3.10.20 (`uv` 격리 venv), CPython 3.12.13 (Playwright QA), 캐시된 Chromium 1255 (외부 타깃·호스트 네트워크 노출 0, AWS 자격 증명 미사용) |
| UI-TARS-desktop 1차 근거 | `bytedance/UI-TARS-desktop` (2026-12-27 GitHub API 기준 스타 39,598 · 포크 4,086 · Apache-2.0) · CVE-2026-81735 (CVSS 4.0 10.0, CWE-306) · 패치 전 `e9f3387288da4af2ad99972da2ac916cdabce093` · 패치 후 `c2ad42e3eb9b27830db41a3e6f51ca7179d9b168` (PR #1918, 2026-07-01T03:03:17Z) |
| npm 레지스트리 대조 (2026-12-27) | `mcp-http-server@1.2.4` (2025-07-21T08:55:33Z 배포, `dist/startServer.js:177` 및 `.mjs:138`에 `const HOST = host || '::';` 잔존) · `@agent-infra/mcp-server-commands@1.2.29` & `@agent-infra/mcp-server-filesystem@1.2.29` (2026-05-14 배포, 둘 다 `"mcp-http-server": "1.2.4"` 의존) |
| UI-TARS 격리 루프백 실측 | `net.Server.prototype.listen` 스파이: npm `1.2.4` `host: "::"` vs `c2ad42e` `host: "127.0.0.1"` · `127.0.0.1:18089`(`c2ad42e` 기본): 무인증 `tools/list` 200, `tools/call run_command` 200, `prompts/get run_command` 200, 스푸핑 `Host`+`Origin` `POST /mcp` 200 & `GET /sse` 200 · `127.0.0.1:18090`(`hostOriginGuard`+`bearerAuth`): 스푸핑 Host 403, 스푸핑 Origin 403, 무인증 401, 정상 Bearer 200 |
| AWS Serverless MCP 1차 근거 | `awslabs/mcp` (2026-12-27 기준 스타 10,068 · 포크 1,989 · Apache-2.0 · 2026년 공개 GHSA 총 22건: Critical 1, High 9, Medium 12) · CVE-2026-155803 / GHSA-55vw-9v3p-3p7g / AWS Bulletin 2026-237-AWS (CVSS 4.0 8.4, CWE-94/CWE-1336, 2026-12-21T19:52:36Z 공개) · 패치 전 `471300e7` · 패치 후 `9ea99636` (PR #5320, 2026-12-16) · PyPI `awslabs.aws-serverless-mcp-server` `0.2.5` (2026-12-21T09:35:59Z 배포) |
| AWS Serverless 격리 실측 | `pytest tests/test_template_rendering.py` 55/55 PASS (2.65s) · 전체 `pytest` 519/519 PASS (11.63s) · 인메모리 `render_template()` 4종 벡터(IAM Role YAML 주입, Lambda Policies YAML 주입, CloudFront Function JS 주입, `\u2028`) 패치 전 4/4 주입 확인 → 패치 후 `ValidationError`·`| tojson`·`yaml_safe_finalize`(LF/CR/NEL/LS/PS 5/5 `ValueError`) 차단 확인 |
| 방어 생태계 조회 (2026-12-27) | `pipelab-org/pipelock` 1,070★ (Apache-2.0 코어), `snyk/agent-scan` (구 `invariantlabs-ai/mcp-scan`) 3,398★ (Apache-2.0), `affaan-m/agentshield` 1,567★ (MIT) |

```
# 1) npm mcp-http-server 배포 상태 및 실제 번들 바인딩 확인
npm view mcp-http-server version time.modified dist.tarball
curl -sL "$(npm view mcp-http-server dist.tarball)" | tar -xzO package/dist/startServer.js | grep -n "const HOST"

# 2) AWS Serverless MCP 패치 커밋(9ea9963) 보안 회귀 테스트 격리 실행
git clone --filter=blob:none --no-checkout --depth 50 https://github.com/awslabs/mcp.git /tmp/mcp-sec-lab/aws-mcp
cd /tmp/mcp-sec-lab/aws-mcp && git sparse-checkout set src/aws-serverless-mcp-server && git checkout 9ea99636a6f28f776495fdeaa641c922d6d31155
cd src/aws-serverless-mcp-server && uv run pytest tests/test_template_rendering.py -v
```
