---
name: fastapi-native-mcp
description: FastAPI 0.169.0(PR #17036, 0.170.1 동일)이 fastmcp-slim[server]>=4.2.11을 fastapi/_mcp.py 96줄로 내장해 단일 서버에서 HTTP API와 무상태 Streamable HTTP MCP를 함께 여는 app.mcp() 네이티브 통합. 내부 _MCPRoute·Lifespan 구조, 응답 지연·토큰·SSE 실측, 3중 FastAPI 인증 우회와 클래스 Depends()·Header() 스푸핑 함정, 강화 인증·스코프 패턴 및 독립형 FastMCP·fastapi-mcp·Skills over MCP 비교가 필요할 때 읽는다.
aliases: ["FastAPI MCP", "app.mcp()", "fastapi[mcp]", "fastapi-native-mcp", "fastmcp-slim"]
metadata:
  type: mcp-server
  repo: fastapi/fastapi
  homepage: https://fastapi.tiangolo.com/tutorial/mcp/
  license: MIT
  tags: [AI, MCP, 에이전트 보안, 보안 감사, 성능]
  status: tried
  last_verified: 2026-12-29
  sources: [2026-12-29-fastapi-native-mcp]
  goals: [mcp-integration, agent-safety]
  use_when: "기존 FastAPI 백엔드의 핵심 비즈니스 함수 3~15개를 단일 배포·단일 도메인·무상태 수평 확장 Streamable HTTP MCP로 노출하거나, 정체된 fastapi-mcp를 공식 지원으로 교체할 때(app.mcp(auth=...) + require_scopes + MCPDepends 적용 전제)."
  avoid_when: "로컬 stdio 에이전트 도구, 영구 세션 기반 서버 주도 Elicitation/Sampling이 필요하거나, 웹 API 백엔드와 물리적 네트워크·IAM 권한 경계를 분리해야 할 때(독립형 FastMCP 권장). 기존 FastAPI Depends·Header() 인증이 MCP에 자동 상속되리라 기대하는 구성."
  install_risk: medium
  cost: "uv 격리 설치 ~1초(91패키지) · 로컬 127.0.0.1 tools/call p50 1.142 ms(HTTP 직결 0.723 ms 대비 +0.42 ms, 독립형 FastMCP 1.097 ms 대비 +0.045 ms) · 선별 3도구 tools/list 1,733 B / 465 o200k 토큰(fastapi-mcp 50라우트 10,401토큰 대비 22.4× 절감)"
  evidence: one-run
---

## Current picture

- `fastapi/fastapi` `0.169.0`(PR `#17036`, 커밋 `c17677c7`, 2026-12-27 릴리스; 최신 `0.170.1`과 `_mcp.py` 동일, MIT, 스타 105,878, 포크 10,386)은 `fastapi/_mcp.py` 96줄과 `fastapi[mcp]`(`fastmcp-slim[server]>=4.2.11`, 실설치 `4.2.12` + `mcp==2.4.1`)로 네이티브 `app.mcp()`를 제공한다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `app.mount()` 대신 `http_app.routes`를 Starlette `Route` 하위 클래스인 `_MCPRoute`(`dict(scope)` 얕은 복사, `include_in_schema=False`)로 등록해 OAuth 탐색 경로(`/.well-known/oauth-protected-resource/...`)와 `_merge_lifespan_context` 자동 수명주기 병합을 처리하며, `mask_error_details=True`·`stateless_http=True`·`host_origin_protection=True`(strict)를 기본 강제한다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 로컬 `127.0.0.1` 실측(Warmup 10 + N=100): `app.mcp()` `tools/call`은 p50 `1.142 ms`(HTTP 직결 `0.723 ms` 대비 +0.42 ms, 독립형 FastMCP `1.097 ms` 대비 +0.045 ms)였고, 22라우트 앱에서 3도구 선별 노출은 `1,733 B / 465 o200k 토큰`으로 `fastapi-mcp 0.4.0`(21라우트 4,369토큰 · 50라우트 10,401토큰, 최신 `mcp 2.4.1`에서 `TypeError` 크래시) 대비 최대 22.4배 적었다. `stateless_http=True`에서도 단일 요청 내 SSE 진행률 스트리밍(`+1.56 → +64.19 → +126.89 → +188.74 → +251.26 ms`)은 `BaseHTTPMiddleware` 경유 포함 정상 동작했으나 `GET /mcp`(405)·`ctx.elicit()`·`ctx.sample()`은 불가했다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 보안 실증: ① `/api/*` 미들웨어·`FastAPI(dependencies=[...])`·라우트 `Depends()` 3중 인증이 HTTP 401/403을 내도 기본 `app.mcp()`는 헤더 0개로 HTTP 200을 반환했고([[cautions]] 592번), ② `fastmcp-slim 4.2.12`가 함수형 `Depends(fn)`은 등록 시 `TypeError`로 막지만 클래스형 `Annotated[Model, Depends()]`와 `Header()`는 `dependencies.py:814` 사각지대를 통과해 `role:"admin"`·타 테넌트 스푸핑이 성공했다([[cautions]] 593번). ③ DNS Rebinding은 위조 `Host` 421·`Origin` 403·`GET` 405로 기본 차단됐고, `app.mcp(auth=...)` + `@mcp.tool(auth=require_scopes(...))` 도구 은닉 + 이중 `Annotated[..., Depends, MCPDepends]` + `FASTAPI_PUBLIC_URL`로 6종 프로브 전수 방어를 확인했다([[cautions-medium-3]] 594번). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 기존 FastAPI 백엔드에 핵심 비즈니스 도구 3~15개를 단일 배포·무상태 수평 확장 Streamable HTTP MCP로 노출하려는 팀에 1순위 진입점으로 추천한다(1회 실측, `app.mcp(auth=...)`·`require_scopes`·`MCPDepends` 필수 전제). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- (판정) 서드파티 `fastapi-mcp`는 2025-11 이후 정체돼 `mcp 2.4.1`에서 크래시하고 OpenAPI 전체 노출로 토큰이 폭증하므로 신규 도입을 피하고 공식 `app.mcp()`로 대체한다. 로컬 `stdio`, 영구 세션·Elicitation, 백엔드와 분리된 물리 보안 경계가 필요하면 독립형 FastMCP를 선택한다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- (판정) install_risk medium: 로컬 프로젝트 venv 안에서 깔끔히 설치되며 텔레메트리가 없으나, `app.mcp()` 기본값이 `auth=None`이고 FastAPI `Depends`를 상속하지 않아 오설정 시 인증 우회 위험이 높다([[cautions]] 592·593번, [[cautions-medium-3]] 594번). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## What it is

- `fastapi/_mcp.py`(96줄)의 `create_mcp()`가 `FastMCP` 인스턴스 생성, `FASTAPI_PUBLIC_URL`·`FASTMCP_HTTP_ALLOWED_HOSTS` 호스트 화이트리스트 구성, `_MCPRoute` 등록, `_merge_lifespan_context` 수명주기 결합, 사후 `server.auth` 변경 차단(`RuntimeError`)을 수행한다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `@mcp.tool`, `@mcp.resource`, `@mcp.prompt`를 모두 지원하며, 단순 함수나 이중 `Annotated[T, Depends(fn), MCPDepends(fn)]` 함수는 `@app.get`/`@app.post`와 이중 데코레이팅해 HTTP API와 MCP 도구를 공유할 수 있다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## How to run

- 격리 설치: `mkdir -p /tmp/fastapi-mcp-lab && cd /tmp/fastapi-mcp-lab && uv init --no-readme --python 3.12 && uv add "fastapi[standard,mcp]>=0.169.0"` [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 실행 및 CLI 검증: `uv run uvicorn bench_app:app --host 127.0.0.1 --port 18765`, `uv run fastmcp list http://127.0.0.1:18765/mcp`, `uv run fastmcp call http://127.0.0.1:18765/mcp get_stock item=plumbus` [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 공개 도메인 배포: `FASTAPI_PUBLIC_URL=https://api.example.com` 또는 `FASTMCP_HTTP_ALLOWED_HOSTS` 설정, 그리고 `app.mcp("/mcp", auth=...)` 생성 시점 전달 필수. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## Observed results

- 지연 시간 실측(1회, Warmup 10 + N=100, macOS Apple Silicon, uvicorn 0.58.0 + uvloop): HTTP `POST /items/search` p50 `0.664 ms`, HTTP `GET /items/plumbus/stock` p50 `0.723 ms`, 독립형 FastMCP p50 `1.097 ms`, 네이티브 `app.mcp()` `search_stock` p50 `1.130 ms` / `get_stock` p50 `1.142 ms`, `fastapi-mcp 0.4.0`(`mcp 1.30.0`) p50 `1.387 ms`. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 토큰 실측(`tiktoken o200k_base`): 네이티브 `app.mcp()` 3도구(22라우트 앱) `1,733 B / 465 토큰` 대 `fastapi-mcp` 1라우트 `209`, 3라우트 `625`, 10라우트 `2,081`, 21라우트 `4,369`, 50라우트 `10,401 토큰(36,030 B, 22.4×)`. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- SSE 스트리밍 실측: `batch_audit`(60 ms×4) `+1.56 / +64.19 / +126.89 / +188.74 / 결과 +251.26 ms`, `BaseHTTPMiddleware` 경유(80 ms×3) `+2.2 / +84.8 / +165.5 / +248.1 ms` 실시간 도착 확인. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## Limits and gotchas

- `stateless_http=True`가 `fastapi/_mcp.py:49`에 하드코딩돼 있어 `GET /mcp`(405), 서버 주도 `ctx.elicit()`(2026-07-28 미지원 오류), `ctx.sample()`(미존재)은 사용할 수 없다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `app.mcp()` 반환 이후 `@mcp.custom_route()`로 추가한 경로는 FastAPI 라우터에 등록되지 않으며, 사후 `mcp.auth = ...` 대입은 기동 시 `RuntimeError`를 발생시킨다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 공개 도메인 배포 시 `FASTAPI_PUBLIC_URL` 또는 `FASTMCP_HTTP_ALLOWED_HOSTS`를 빠뜨리면 `HostOriginGuardMiddleware(strict)`가 정상 도메인 요청도 `421 Misdirected Request`로 차단한다([[cautions-medium-3]] 594번). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## Security and privacy

- `_MCPRoute`는 `APIRoute`가 아닌 Starlette `Route`이므로 FastAPI 전역·라우터·라우트 `Depends()`와 `/api/*` 경로 제한 미들웨어가 적용되지 않는다. 기본 `auth=None` 상태로 민감 엔드포인트에 `@mcp.tool`을 겹치면 무인증 HTTP 200 우회가 발생한다([[cautions]] 592번). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `fastmcp-slim 4.2.12`의 `_reject_fastapi_depends()`는 함수형 `Depends(fn)`만 등록 시 `TypeError`로 차단하고, 클래스형 `Annotated[Model, Depends()]`(`dependencies.py:814-819`)와 `Header()`/`Cookie()`는 통과시켜 도구 인자 스푸핑을 허용한다([[cautions]] 593번). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- 반면 DNS Rebinding(`Host` 421·`Origin` 403·`GET` 405)과 `mask_error_details=True` 내부 시크릿 마스킹은 기본 활성이다. 운영에서는 `app.mcp(auth=...)` + `@mcp.tool(auth=require_scopes(...))` + 이중 `MCPDepends` + CI `tools/list` 스키마 감사를 결합해야 한다. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## Use cases

- 기존 FastAPI 조회·검색 API 중 핵심 액션 3~15개만 선별해 OpenAPI(`/docs`)와 MCP(`/mcp`)를 단일 컨테이너로 동시 서빙(직접 실행). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `app.mcp(auth=...)` + `@mcp.tool(auth=require_scopes("mcp:admin"))`으로 스코프별 도구 은닉 및 최소 권한 분리(직접 실행). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- `ctx.report_progress()`로 무상태 Streamable HTTP 단일 요청 내 실시간 SSE 진행률 전송(직접 실행). [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]
- (아이디어) `app.mcp()`로 도구 수를 최소화하고 복잡한 사내 업무 호출 규약은 [[skills-over-mcp]] 지연 로딩으로 분리 배포. [source: 2026-12-29-fastapi-native-mcp | as-of: 2026-12-29]

## Related

- [[mcp-server-security]] — 5계층 MCP 방어 기준에서 `app.mcp()`의 자동 DNS Rebinding 차단(421/403 vs UI-TARS 200)과 잔여 수동 보안 책임(L1·L2 auth·L3 Pipelock·L4 스코프·L5 격리) 대조.
- [[skills-over-mcp]] — 도구 수 최소화(`app.mcp()`)와 복잡한 절차 문서 지연 로딩(`SKILL.md` SEP-2640) 상호 보완 결합.
- [[pipelock]] — L3 런타임 프록시(DLP·taint) 보강 계층.
- [[ecc]] — AgentShield 정적 설정 감사(L1) 보강 계층.
- [[demolab]] — 본 분석에 적용한 1차 소스 해부·직접 실측·보안 재현·무키 2배율 시각 QA 방법론.
