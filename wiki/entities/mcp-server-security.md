---
name: mcp-server-security
description: 실전 MCP 서버 취약점 2대 공격 표면(로컬 HTTP 바인딩 노출 UI-TARS-desktop CVE-2026-81735 대 클라우드 파라미터 템플릿 인젝션 AWS Serverless MCP CVE-2026-155803)의 커밋·격리 실측 해부와 Pipelock·MCP-Scan·AgentShield·프로토콜 가드를 결합한 5계층 심층 방어 아키텍처. MCP 서버를 도입·구축·감사할 때 읽는다.
aliases: ["MCP 서버 보안", "CVE-2026-81735", "CVE-2026-155803", "GHSA-55vw-9v3p-3p7g", "UI-TARS-desktop", "mcp-http-server", "AWS Serverless MCP", "MCP DNS Rebinding", "MCP 5계층 방어"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트 보안, MCP, 보안 감사, 프록시]
  status: tried
  last_verified: 2026-12-27
  sources: [2026-12-27-mcp-server-security]
---

## Current picture

- 2026년 대표 MCP 서버 취약점은 정반대 두 계층에서 발생했다: ① **로컬 HTTP 바인딩·무인증 노출**(`bytedance/UI-TARS-desktop` `CVE-2026-81735`, CVSS 4.0 10.0, CWE-306)과 ② **클라우드·도구 파라미터 템플릿 인젝션**(`awslabs/mcp` `aws-serverless-mcp-server` `CVE-2026-155803` · `GHSA-55vw-9v3p-3p7g`, CVSS 4.0 8.4, CWE-94/CWE-1336). [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **UI-TARS-desktop 격리 실측(1회):** `packages/agent-infra/mcp-http-server/src/startServer.ts:259`가 CLI 도움말("Default is localhost")과 달리 `'::'` 전체 인터페이스에 바인딩했다. 커밋 `c2ad42e`(2026-07-01, PR `#1918`)가 `'127.0.0.1'`로 1줄만 고쳤으나 `package.json`을 `1.2.4`로 동결하고 npm 재배포를 하지 않아 2026-12-27 현재 npm `mcp-http-server@1.2.4`와 이를 의존하는 `@agent-infra/mcp-server-commands@1.2.29`·`filesystem@1.2.29`는 여전히 `'::'` 미패치 상태다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **UI-TARS 패치 후 잔존 위협(1회):** `c2ad42e` 적용 `127.0.0.1:18089` 루프백 실측에서도 인증·세션 ID 없이 `tools/call run_command`·`run_script`와 사각지대 `prompts/get run_command`(`server.ts:86`) 3경로가 모두 `HTTP 200`으로 `child_process.exec`를 실행했다. 스푸핑 `Host: evil-rebind.example`·`Origin: https://evil-rebind.example` 요청도 `POST /mcp`·`GET /sse` 모두 `HTTP 200`으로 통과해 브라우저 DNS Rebinding에 열려 있었으며, `middlewares`에 `hostOriginGuard`+`bearerAuth`(`timingSafeEqual`)를 붙여야 `403`/`401`/`200`으로 차단됐다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **AWS Serverless MCP 격리 실측(1회):** 로컬 `stdio` 전용 서버지만 README 원클릭 배지가 `--allow-write`·`--allow-sensitive-data-access`를 기본 포함하고 `deploy_service.py:278`이 `confirm_changeset=false`와 `capabilities="CAPABILITY_IAM"`을 고정했다. 오프라인 `render_template()` 인메모리 재현에서 패치 전(`471300e7`, `< 0.2.5`)은 4종 벡터(`runtime` → `AWS::IAM::Role`, `environment` → `AdministratorAccess`, `index_document` → CloudFront JS, `\u2028`)가 전부 주입됐고, 패치 후(`9ea99636` · PyPI `0.2.5`)는 8종 Pydantic 정규식·`| tojson`·`yaml_safe_finalize`(5종 YAML 줄바꿈 5/5 `ValueError`)·`json.dumps` 4중 방어와 `pytest` 519/519(신규 보안 55/55) 통과를 확인했다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **반복 패턴과 5계층 방어:** `awslabs/mcp` 2026년 공개 보안 권고 22건(Critical 1 · High 9 · Medium 12)에서 경로 탈출(5)·SQL/정책 우회(5)·코드/템플릿/인자 인젝션(4)이 반복됐다. `stdio` 전환만으로는 클라우드 파라미터 인젝션을 못 막고, 입력 검증만으로는 열린 HTTP 포트를 닫지 못하므로 **① 정적 감사(`AgentShield`·`MCP-Scan`) → ② `stdio` 우선 또는 `127.0.0.1`+`Host/Origin`+Bearer → ③ 런타임 프록시(`Pipelock` `block`+`taint`) → ④ `--allow-write` 해제·화이트리스트 → ⑤ Linux 컨테이너·최소 권한 IAM·사후 감사**의 5계층 방어가 필요하다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

다른 섹션: Attack surfaces, UI-TARS-desktop (CVE-2026-81735), AWS Serverless MCP (CVE-2026-155803), Five-layer defense, Verification checklist, Related.

## Attack surfaces

- **축 A — 로컬 HTTP 바인딩·무인증·DNS Rebinding:** `0.0.0.0`/`::` 노출로 LAN·외부 직접 침입을 허용하고, `127.0.0.1`로 줄여도 `Host`/`Origin`·Bearer 검증이 없고 `stateless=true`이면 피해자 브라우저 DNS Rebinding으로 단일 `POST /mcp` RCE가 가능하다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **축 B — 클라우드·도구 파라미터 인젝션:** 네트워크 포트가 0개인 로컬 `stdio` 서버라도 에이전트가 비신뢰 웹·이슈·PR을 읽는 과정에서 간접 프롬프트 인젝션에 오염되면, 무검증 도구 인자가 YAML/JS/SQL/파일 경로 생성기를 뚫고 개발자 로컬 자격 증명으로 클라우드 계정을 변조한다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **공통 요인 — 문서·기본값 괴리:** 두 사건 모두 CLI 도움말("Default is localhost")이나 README 원클릭 설치 배지(`--allow-write`)가 안전한 기본값이라는 착각을 유발했다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

## UI-TARS-desktop (CVE-2026-81735)

- 저장소: `bytedance/UI-TARS-desktop`(스타 39,598, 포크 4,086, Apache-2.0, 2026-12-27). 취약점: `CVE-2026-81735`(CVSS 4.0 10.0 Critical, CWE-306). [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 패치 전(`e9f3387`) 및 npm `mcp-http-server@1.2.4`(2025-07-21 배포, `dist/startServer.js:177`·`.mjs:138`): `const HOST = host || '::';`. 패치 후(`c2ad42e`, PR `#1918`, 2026-07-01): `const HOST = host || '127.0.0.1';`. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- `@agent-infra/mcp-server-commands/src/server.ts`의 OS 명령 실행 싱크는 `tools/call run_command`(`server.ts:36,134`), `tools/call run_script`(`server.ts:52,169`), 그리고 **`prompts/get run_command`(`server.ts:75,86`, `execAsync`)** 3곳이다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 격리 실측(1회): `net.Server.prototype.listen` 스파이로 npm `1.2.4`(`"::"`) 대 `c2ad42e`(`"127.0.0.1"`) 확인; `127.0.0.1:18089`(`c2ad42e` 기본)에서 무인증 `tools/list`·`tools/call`·`prompts/get` 및 스푸핑 `Host`/`Origin` `POST /mcp`·`GET /sse` 전부 `HTTP 200`; `127.0.0.1:18090`(`hostOriginGuard`+`bearerAuth`)에서 스푸핑 Host·Origin `403`, 무인증 `401`, 정상 Bearer `200`. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

## AWS Serverless MCP (CVE-2026-155803)

- 저장소: `awslabs/mcp`(스타 10,068, 포크 1,989, Apache-2.0, 2026-12-27). 취약점: `CVE-2026-155803` · `GHSA-55vw-9v3p-3p7g` · AWS Bulletin `2026-237-AWS`(CVSS 4.0 8.4 High, CWE-94/CWE-1336, 2026-12-21 공개, 영향 버전 `< 0.2.5`). [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 패치(`9ea99636`, PR `#5320`, 2026-12-16 → PyPI `0.2.5`, 2026-12-21): `models.py` 8종 정규식 화이트리스트·예약 환경변수 차단, `backend.j2`·`fullstack.j2` `| tojson`, `renderer.py` `finalize=yaml_safe_finalize`, `deploy_service.py` `json.dumps`. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 격리 실측(1회): `tests/test_template_rendering.py` 55/55 PASS(2.65초), 전체 `pytest` 519/519 PASS(11.63초); 오프라인 `render_template()` 4종 벡터 패치 전(`471300e7`) 4/4 주입 → 패치 후(`9ea99636`) 전량 차단·이스케이프 및 `yaml_safe_finalize` 5종 줄바꿈(`LF/CR/NEL/LS/PS`) 5/5 `ValueError`. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 사후 감사: `0.2.5` 업그레이드는 이미 생성된 CloudFormation 스택·IAM 역할·CloudFront Function을 자동 삭제하지 않으므로 수동 감사가 필수다. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

## Five-layer defense

- **Layer 1 (정적 감사):** [[agentshield]](`affaan-m/agentshield`, 1,567★, MIT)로 `.mcp.json` 시크릿·`npx -y`·훅 감사(한국어·`@latest` 한계 인지) + `MCP-Scan`(`snyk/agent-scan`, 3,398★, Apache-2.0)으로 Tool Poisoning·Tool Pinning·Shadowing 감사. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **Layer 2 (전송·인증):** 로컬은 `stdio` 우선, HTTP 시 `127.0.0.1` 고정 + `Host`/`Origin` 화이트리스트(403) + 32바이트 이상 Bearer(`timingSafeEqual`, 401), 원격은 TLS + MCP OAuth 2.1(Audience 검증 필수). [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **Layer 3 (런타임 프록시):** [[pipelock]](`pipelab-org/pipelock`, 1,070★, Apache-2.0 코어) `pipelock mcp proxy`로 DLP·SSRF·도구 설명 drift·세션 `taint`(외부 읽기 후 쓰기 승인 대기)·Ed25519 영수증 적용(기본 `warn` → `block` 전환 필수). [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **Layer 4 (도구 내부):** `--allow-write` 기본 해제, `confirm_changeset=true`, Pydantic 화이트리스트 + `| tojson` + `finalize` 제어문자 차단. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- **Layer 5 (OS·클라우드 격리):** Linux 컨테이너/네임스페이스(macOS `169.254/16` 프록시 우회 보완), 최소 권한 AWS IAM 프로필(`iam:CreateRole`·`AdministratorAccess` 제외), 배포 리소스 사후 감사. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

## Verification checklist

- 포트 바인딩 감사: `lsof -nP -iTCP -sTCP:LISTEN | grep -E 'node|python|uv|mcp'`로 `*:port`·`[::]:port` 리스너 0건 확인. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- DNS Rebinding 자가 점검: 스푸핑 `Host: evil.example:8089`·`Origin: https://evil.example`로 `curl` 전송 시 `HTTP 403`/`401` 반환 확인. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]
- 설정·도구 스캔 및 AWS 사후 감사: `npx --yes ecc-agentshield@1.6.0 scan --path . --format json`, `uvx snyk-agent-scan@latest scan`, `aws cloudformation list-stacks --stack-status-filter CREATE_COMPLETE UPDATE_COMPLETE`. [source: 2026-12-27-mcp-server-security | as-of: 2026-12-27]

## Related

- [[mcp]] — Model Context Protocol 스펙 및 전송 계층(stdio, Streamable HTTP, SSE).
- [[pipelock]] — 런타임 HTTP·MCP 방화벽(DLP, SSRF, 도구 설명 drift, 세션 taint, Ed25519 영수증).
- [[agentshield]] — 실행 전 에이전트·`.mcp.json` 정적 설정 스캐너.
- [[agent-egress]] — 프록시 우회와 Linux 컨테이너 네트워크 격리 쟁점.
- [[prompt-injection]] — 간접 프롬프트 인젝션 및 도구 설명 오염 사례.
- [[demolab]] — 1차 소스 검증·무키 인라인 SVG 시각화·픽셀 대비 QA 기법.
