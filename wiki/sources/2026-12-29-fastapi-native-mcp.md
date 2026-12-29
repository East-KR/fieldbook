---
name: 2026-12-29-fastapi-native-mcp
description: "원문 글: FastAPI 네이티브 MCP 해부, app.mcp() 내부 구조와 인증 우회 함정 실증. FastAPI가 FastMCP를 내장해 단일 서버에서 HTTP API와 Streamable HTTP MCP를 함께 여는 app.mcp()의 내부 구현, 지연·토큰·스트리밍 실측, 그리고 인증 우회 함정과 보호 패턴을 검증했습니다."
metadata:
  type: "article"
  title: "FastAPI 네이티브 MCP 해부, app.mcp() 내부 구조와 인증 우회 함정 실증"
  date: "2026-12-29"
  repo: "fastapi/fastapi"
  tags: ["AI", "MCP", "에이전트 보안", "보안 감사", "성능"]
  reading_minutes: 26
  byline: "github.com/fastapi/fastapi fastapi.tiangolo.com/tutorial/mcp 읽는 데 26분 FastAPI 0.169.0 / 0.170.1 (PR #17036) · fastmcp-slim 4.2.12"
  human_page: "../../site/2026-12-29-fastapi-native-mcp.html"
---

# FastAPI 네이티브 MCP 해부, app.mcp() 내부 구조와 인증 우회 함정 실증

FastAPI가 FastMCP를 내장해 단일 서버에서 HTTP API와 Streamable HTTP MCP를 함께 여는 app.mcp()의 내부 구현, 지연·토큰·스트리밍 실측, 그리고 인증 우회 함정과 보호 패턴을 검증했습니다.

## 요약

FastAPI가 FastMCP를 내장해 단일 서버에서 HTTP API와 Streamable HTTP MCP를 함께 여는 app.mcp()의 내부 구현, 지연·토큰·스트리밍 실측, 그리고 인증 우회 함정과 보호 패턴을 검증했습니다.

**판정: 기존 FastAPI 백엔드 MCP 진입점으로 권장 (auth·스코프 분리 필수)** 96줄 `fastapi/_mcp.py`로 자동 수명주기 병합, p50 1.142 ms 저지연, 선별 노출(465토큰), DNS Rebinding 차단(421/403), 에러 마스킹을 기본 제공해 `fastapi-mcp`를 대체합니다. 다만 FastAPI `Depends()`와 `/api/*` 미들웨어가 MCP에 미적용되므로 `app.mcp(auth=...)`·`require_scopes`·이중 `MCPDepends`를 반드시 함께 써야 합니다.

### 로컬 127.0.0.1 격리 환경 5단계 코드 해부·성능·보안 실증 흐름

1. **96줄 코어 해부**: `fastapi[mcp]`(`fastmcp-slim 4.2.12`)를 설치하고 `fastapi/_mcp.py`와 `dependencies.py`를 해부했습니다.
2. **CLI·스키마 실측**: `fastmcp list/call`로 22라우트 중 3도구 선별 노출(1,733 B)과 OpenAPI 분리를 확인했습니다.
3. **지연·토큰·SSE**: 4개 경로 100회 지연, 50라우트 토큰(22.4×), 무상태 SSE 진행률을 실측했습니다.
4. **보안 함정 재현**: 3중 FastAPI 인증 우회(401→200)와 클래스 `Depends()`·`Header()` 스푸핑을 재현했습니다.
5. **강화 패턴·비교**: `auth=`·`require_scopes`·이중 `MCPDepends`·DNS Rebinding 차단과 4대 아키텍처를 비교했습니다.

### `fastapi/_mcp.py` 96줄이 `_MCPRoute`·자동 수명주기·보안 기본값을 단일 ASGI에 결합합니다

FastAPI 0.169.0(PR `#17036`, `0.170.1` 동일)은 `app.mount()` 대신 `http_app.routes`를 Starlette `Route` 기반 `_MCPRoute`로 직접 등록합니다. `dict(scope)` 얕은 복사로 `request.app` 오염을 막고, OAuth 탐색 경로와 `_merge_lifespan_context` 수명주기 병합을 자동 처리합니다.

`mask_error_details=True`, `stateless_http=True`, `host_origin_protection=True`(strict), `include_in_schema=False`를 기본 강제해 `/docs`를 건드리지 않으면서 초기 안전선을 높였습니다.

*[그림] FastAPI 0.169+ 네이티브 app.mcp()의 3단계 내부 아키텍처와 \_MCPRoute·Lifespan 구조입니다.*

*[그림] 설치된 fastapi/\_mcp.py 96줄의 4대 핵심 구현 블록 해부입니다.*

### `app.mcp()`는 HTTP 대비 +0.42 ms 저지연이며, 선별 노출로 토큰을 최대 22.4배 줄입니다

22개 라우트 중 3개만 `@mcp.tool`로 노출한 실측에서 `app.mcp()` 호출은 p50 `1.142 ms`로 HTTP 직결(`0.723 ms`) 대비 `+0.42 ms`, 독립형 FastMCP(`1.097 ms`) 대비 `+0.045 ms`에 그쳤습니다. Pydantic v2 `$defs`와 `outputSchema`도 자동 생성됩니다.

반면 `fastapi-mcp 0.4.0`은 최신 `mcp 2.4.1`에서 `TypeError`로 크래시했고, `mcp 1.30.0` 다운그레이드 실측에서도 p50 `1.387 ms`에 50라우트 기준 `10,401`토큰(36.0 KB)을 쏟아내 선별 노출(`465`토큰)과 22.4배 격차를 냈습니다.

*[그림] fastmcp list/call CLI 실측 출력과 Pydantic v2 자동 생성 스키마입니다.*

*[그림] 4개 경로 100회 지연(p50/p95)과 라우트 수별 o200k\_base 토큰 폭증 비교 차트입니다.*

### `stateless_http=True` 고정에서도 단일 요청 내 실시간 SSE 진행률 스트리밍은 동작합니다

`batch_audit`(항목당 60 ms) 호출 시 `+1.56 ms → +64.19 ms → +126.89 ms → +188.74 ms → 결과 +251.26 ms`로 SSE 진행률 프레임이 실시간 도착했고, `@app.middleware("http")`(`BaseHTTPMiddleware`)를 거쳐도 버퍼링 없이 통과했습니다.

단, 무상태 고정이라 `mcp-session-id`가 없고 `GET /mcp`는 HTTP 405, `ctx.elicit()`은 `2026-07-28` 미지원 오류, `ctx.sample`은 `fastmcp-slim 4.2.12`에서 제거돼 있습니다.

*[그림] 로컬 127.0.0.1:18765/docs 실제 Swagger UI 캡처(22개 HTTP 노출, /mcp 비노출)입니다.*

*[그림] stateless\_http=True 환경의 실시간 SSE 진행률 타임라인과 무상태 제약 대조입니다.*

### FastAPI 3중 인증은 MCP에서 완전 우회되며, 클래스 `Depends()`·`Header()` 스푸핑도 확인됐습니다

`/api/*` 미들웨어·`FastAPI(dependencies=[...])`·라우트 `Depends()` 3중 보호를 건 엔드포인트는 HTTP에서 401/403으로 막혔지만, 같은 함수에 붙인 `@mcp.tool`은 헤더 0개로 HTTP 200 VIP 고객 잔액(`142000`)을 반환했습니다.

`fastmcp-slim 4.2.12`는 함수형 `Depends(fn)`을 등록 시 `TypeError`로 막지만, `dependencies.py:814` 사각지대로 클래스형 `Annotated[Model, Depends()]`와 `Header()`는 스키마에 노출돼 `role:"admin"`·타 테넌트 스푸핑이 성공했습니다.

*[그림] @mcp.tool+@app.get 중복 시 3중 인증 우회·파라미터 스푸핑 경로 대조 도식입니다.*

*[그림] 로컬 127.0.0.1:18771에서 재현한 4개 보안 함정 실측 매트릭스입니다.*

### DNS Rebinding 기본 차단 위에 `auth=`·`require_scopes`·`Skills over MCP` 조합이 정석입니다

`UI-TARS-desktop`과 달리 `app.mcp()`는 `Host` 421·`Origin` 403·`GET` 405를 기본 차단하며 `FASTAPI_PUBLIC_URL` 도메인만 허용했습니다. 여기에 `app.mcp(auth=...)`·`require_scopes`(권한 없는 도구 목록 은닉)·이중 `MCPDepends`를 적용해 6종 보안 프로브를 전수 통과했습니다.

Fieldbook 5계층 방어(`mcp-server-security`) 기준으로 L2 토큰 인증·L3 `Pipelock`·L4 스코프는 직접 보강해야 하며, 복잡한 업무 절차는 `Skills over MCP` 지연 로딩과 결합하면 토큰과 정확도를 모두 잡습니다.

*[그림] app.mcp(auth=...) + require\_scopes + 이중 MCPDepends 6종 강화 인증 실측 매트릭스입니다.*

*[그림] FastAPI 네이티브 app.mcp() · 독립형 FastMCP · fastapi-mcp · Skills over MCP 8개 축 비교표입니다.*

### 로컬 127.0.0.1 격리 환경 실측 수치

- 1.142 ms p50 (+0.42): `app.mcp()` 호출 지연 (HTTP 직결 0.723 ms · 독립형 1.097 ms)
- 22.4× 토큰 절감: 50라우트 기준 선별 3도구 465토큰 대 `fastapi-mcp` 10,401토큰
- 421 / 403 기본 차단: 위조 `Host`(421)·`Origin`(403)·`GET /mcp`(405) strict 가드
- 401 → 200 인증 우회: FastAPI 3중 인증(401/403)이 기본 `app.mcp()`에서 헤더 0개 200

### FastAPI 네이티브 `app.mcp()` 검증 요약

**직접 확인한 강점**

- 96줄 `fastapi/_mcp.py`로 `_MCPRoute`·자동 Lifespan·OAuth 탐색 경로·OpenAPI 제외를 완결했습니다.
- p50 1.142 ms 저지연, Pydantic v2 `outputSchema`, `stateless_http=True` SSE 진행률이 정상 동작합니다.
- `Host`(421)·`Origin`(403)·`GET`(405) 가드, `mask_error_details=True`, 함수형 `Depends(fn)` 차단이 기본입니다.
- `@mcp.tool(auth=require_scopes(...))`로 비인가 호출자의 `tools/list`에서 관리자 도구를 완전히 숨깁니다.

**보안 함정과 제약**

- 기본 `auth=None`이며 FastAPI 전역·라우트 `Depends()`와 `/api/*` 미들웨어가 MCP에 미적용됩니다.
- `fastmcp-slim 4.2.12` 가드가 클래스형 `Depends()`와 `Header()`를 놓쳐 인자 스푸핑이 가능합니다.
- `stateless_http=True` 고정으로 `GET /mcp`(405)·`ctx.elicit()`·`ctx.sample()`이 불가합니다.
- 공개 배포 시 `FASTAPI_PUBLIC_URL`을 빠뜨리면 정상 도메인 요청도 421로 차단됩니다.

### 네이티브 `app.mcp()` 대 기존 MCP 통합 방식

**FastAPI 네이티브 `app.mcp()` (v0.169+)**

- 단일 앱에 `@mcp.tool` 3~15개 선별 노출(465토큰, p50 1.142 ms).
- 자동 Lifespan, strict Host/Origin 가드, 에러 마스킹 기본 내장.
- 무상태 수평 확장에 강하나 `auth=`·`MCPDepends` 별도 설계 필수.

**독립형 FastMCP · `fastapi-mcp` · `Skills over MCP`**

- 독립형 FastMCP는 로컬 `stdio`·영구 세션·분리 보안 경계에 적합.
- `fastapi-mcp 0.4.0`은 `mcp 2.4.1` 크래시 및 50라우트 10,401토큰 폭증.
- `Skills over MCP`는 `app.mcp()` 위에 절차 문서를 지연 로딩하는 보완층.

### 도입 적합성 판단

**적합한 경우**

- 기존 FastAPI 백엔드의 핵심 함수 3~15개를 단일 배포로 MCP 노출할 때
- 다중 워커·Kubernetes·FastAPI Cloud에서 무상태 Streamable HTTP를 수평 확장할 때
- `fastapi-mcp`의 토큰 폭증과 `mcp 2.x` 호환성 문제를 공식 통합으로 교체할 때

**맞지 않는 경우**

- 로컬 `stdio` 도구, 영구 세션, 서버 주도 Elicitation/Sampling이 필요할 때
- 기존 FastAPI `Depends`·`Header()` 인증을 수정 없이 MCP에 상속받으려 할 때
- 웹 API 백엔드와 물리적 네트워크·IAM 경계를 분리해야 하는 고위험 쓰기 도구

### 활용 시나리오

- **기존 FastAPI 조회 API 일부만 MCP 도구로 이중 노출할 때** [직접 확인]: `Annotated[T, Depends(fn), MCPDepends(fn)]`와 `@mcp.tool`을 결합해 OpenAPI와 MCP 스키마(465토큰)를 분리 유지합니다.
- **권한 없는 에이전트에게 관리자 도구를 아예 숨길 때** [직접 확인]: `app.mcp(auth=...)`와 `@mcp.tool(auth=require_scopes("mcp:admin"))`으로 비인가 `tools/list`에서 도구를 제거합니다.
- **무상태 HTTP MCP에서 배치 작업 진행률을 실시간 보고할 때** [직접 확인]: `ctx: Context`의 `await ctx.report_progress()`로 단일 `POST /mcp` SSE 스트림에 진행률을 전송합니다.
- **도구는 최소화하고 복잡한 업무 호출 규약을 함께 배포할 때** [아이디어]: `app.mcp()`로 핵심 액션만 노출하고 상세 절차는 로컬 `SKILL.md` 또는 `Skills over MCP`로 분리합니다.

### 설치 전 확인 사항

- [높음] `app.mcp()`는 기본 `auth=None`이며 FastAPI 전역·라우트 `Depends()`와 `/api/*` 미들웨어가 MCP에 미적용돼 무인증 200 우회가 발생합니다.
- [높음] `fastmcp-slim 4.2.12` 가드가 클래스형 `Depends()`와 `Header()`/`Cookie()`를 통과시켜 민감 인자가 스키마에 노출·스푸핑될 수 있습니다.
- [중간] 공개 도메인 배포 시 `FASTAPI_PUBLIC_URL`을 설정하지 않으면 421로 차단되며, `stateless_http=True` 고정으로 `GET /mcp`(405)·Elicitation은 불가합니다.

### 격리 설치, 로컬 실행 및 DNS Rebinding 점검

uv 임시 환경에 `fastapi[standard,mcp]`를 설치해 로컬 호출과 위조 Host 421 차단을 확인합니다.

```
mkdir -p /tmp/fastapi-mcp-lab && cd /tmp/fastapi-mcp-lab
uv init --no-readme --python 3.12 && uv add "fastapi[standard,mcp]>=0.169.0"
uv run uvicorn main:app --host 127.0.0.1 --port 8000
uv run fastmcp list http://127.0.0.1:8000/mcp
curl -i -H "Host: evil.example" -H "Content-Type: application/json" -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' http://127.0.0.1:8000/mcp
```

## 세 줄 요약

- **FastAPI 0.169.0(PR #17036, 0.170.1 동일)**은 `fastapi/_mcp.py` 단 **96줄**과 `fastapi[mcp]`(`fastmcp-slim[server]>=4.2.11`) 의존성으로 `app.mcp()` 네이티브 MCP 지원을 도입했습니다. `_MCPRoute(Route)`의 `dict(scope)` 얕은 복사, `_merge_lifespan_context` 자동 수명주기 병합, `stateless_http=True`, `host_origin_protection=True`(strict), `mask_error_details=True`를 기본 결합해 단일 ASGI 서버에서 HTTP API와 무상태 Streamable HTTP MCP를 **p50 1.142 ms**(HTTP 직결 0.723 ms 대비 +0.42 ms)로 공존시킵니다.
- 로컬 `127.0.0.1` 격리 실증에서 **3가지 핵심 보안 함정**을 재현했습니다. ① `/api/*` HTTP 미들웨어·`FastAPI(dependencies=[...])` 전역 의존성·라우트 `dependencies=[Depends(...)]` 3중 인증을 걸어 HTTP는 401/403으로 막아도, `app.mcp()`는 `_MCPRoute` 특성상 **헤더 0개로 HTTP 200 VIP 고객 데이터를 반환**했습니다. ② `fastmcp-slim 4.2.12`가 함수형 `Depends(fn)`은 등록 시 `TypeError`로 막지만, **클래스형 `Annotated[Model, Depends()]`와 `Header()` 파라미터는 `_reject_fastapi_depends()` 사각지대를 통과해 도구 스키마에 노출·스푸핑(`role:"admin"`)**됐습니다. ③ 반면 DNS Rebinding은 `Host` 421·`Origin` 403·`GET` 405로 기본 차단됐습니다.
- 올바른 보호 패턴(`app.mcp(auth=...)` + `@mcp.tool(auth=require_scopes(...))` 도구 은닉 + 이중 `Annotated[..., Depends(...), MCPDepends(...)]` + `FASTAPI_PUBLIC_URL`)을 적용해 무인증 401, 스푸핑 차단, 스코프 부족 도구 비노출, 내부 시크릿 마스킹을 전수 확인했습니다. `mcp 2.4.1`에서 `TypeError` 크래시가 나고 50라우트 시 **10,401토큰**을 쏟아내는 서드파티 `fastapi-mcp`를 완전히 대체하며, 복잡한 절차 지침이 필요할 때는 `Skills over MCP`와 결합하는 구성이 가장 깔끔합니다.

> **주의: 안전 격리 검증 원칙과 범위**
>
> 모든 패키지 설치(`fastapi==0.170.1`, `fastmcp-slim==4.2.12`, `mcp==2.4.1` 및 비교군 `fastapi-mcp==0.4.0`), 샘플 FastAPI + MCP 앱 기동, `fastmcp list/call` CLI 호출, 100회 반복 지연·토큰·SSE 스트리밍 실측, 그리고 4종 보안 함정 재현과 강화 인증 검증은 Fieldbook 저장소 밖 격리 임시 환경(`/tmp/fastapi-mcp-lab`, `/tmp/fastapi-mcp-compare`)에서 `127.0.0.1` 루프백 전용 임시 포트(`18765~18773`)로만 수행한 뒤 프로세스를 즉시 종료했습니다. GitHub 비교 확인 결과 `fastapi/_mcp.py`와 `applications.py`의 MCP 코드는 `0.169.0`(PR `#17036`, `2026-12-27`)과 `0.170.1`(`2026-12-28`) 사이에 변경이 없었습니다.

기존 파이썬 웹 백엔드에 Model Context Protocol(MCP) 서버를 얹는 일은 지금까지 세 가지 불편함 가운데 하나를 감수해야 하는 선택이었습니다. **독립형 FastMCP**를 별도 프로세스로 띄우면 배포·도메인·의존성 관리가 이중화되고, FastAPI에 수동으로 마운트하면 `lifespan` 연결을 빠뜨려 `Task group is not initialized` 오류에 부딪히기 일쑤였습니다. 반대로 OpenAPI 스펙을 통째로 MCP 도구로 감싸 주는 서드파티 **`fastapi-mcp`**는 10줄도 안 돼 간편해 보였지만, 내부 관리 라우트까지 전부 LLM 컨텍스트에 쏟아부어 토큰을 낭비하고 최근 1년 넘게 업데이트가 멈춘 상태였습니다.

2026년 12월 27일 릴리스된 **FastAPI 0.169.0(PR `#17036`, 커밋 `c17677c7`)**이 바로 이 지점에 공식 해답을 내놓았습니다. FastAPI 코어에 **`app.mcp()`** 메서드를 직접 추가하고, `PrefectHQ/fastmcp`(29,168스타, Apache-2.0)의 경량 서버 패키지인 **`fastmcp-slim`**을 선택 의존성(`fastapi[mcp]`)으로 통합한 것입니다. 작성 시점(2026-12-29) 기준 최신 패치 버전인 `0.170.1`(FastAPI 105,878스타, MIT)까지 MCP 구현부는 `0.169.0`과 완전히 동일합니다.

공식 튜토리얼([fastapi.tiangolo.com/tutorial/mcp](https://fastapi.tiangolo.com/tutorial/mcp/))만 훑어보면 "`mcp = app.mcp()` 한 줄로 끝난다"는 인상을 받기 쉽습니다. 하지만 **기존 FastAPI 앱의 인증과 의존성 주입(`Depends`)을 믿고 그대로 `@mcp.tool`을 얹으면, HTTP에서는 401/403으로 막히던 민감 API가 MCP 경로로 무인증 개방되는 치명적 보안 구멍**이 열립니다. 이번 글에서는 `fastapi/_mcp.py` 96줄과 `fastmcp-slim 4.2.12` 내부 소스를 줄 단위로 해부하고, 로컬 `127.0.0.1`에 직접 띄워 스키마·지연·토큰·스트리밍·보안 함정·강화 보호 패턴까지 실측 검증한 뒤, 독립형 FastMCP·서드파티 `fastapi-mcp`·선행 Fieldbook 글([실전 MCP 서버 보안 취약점 해부](2026-12-27-mcp-server-security.html), [Skills over MCP](2026-12-02-skills-over-mcp.html))과 입체적으로 대조했습니다.

## 아키텍처 해부: `fastapi/_mcp.py` 96줄이 실제로 하는 일

격리 환경에서 `uv add "fastapi[standard,mcp]>=0.169.0"`을 설치하고 패키지 메타데이터(`METADATA`)와 소스를 열어 보니 첫 번째 흥미로운 사실이 드러났습니다. `fastapi[mcp]`가 끌어오는 의존성은 풀 패키지 `fastmcp`가 아니라 **`fastmcp-slim[server]>=4.2.11`**(실설치 `4.2.12`, `mcp==2.4.1`, `pydantic==2.14.4`, `starlette==1.11.2`, `uvicorn==0.58.0`)입니다. 그럼에도 `.venv/bin/fastmcp` CLI가 함께 설치돼 `uv run fastmcp list/call`을 바로 실행할 수 있었습니다.

*[그림] FastAPI 0.169+ 네이티브 app.mcp()의 3단계 내부 아키텍처입니다. app.mount() 대신 \_MCPRoute를 개별 등록해 OAuth 탐색 경로·미들웨어 호환·자동 수명주기 병합을 96줄에 구현했습니다.*

`fastapi/applications.py`(1323~1347행)의 `app.mcp()`는 단순히 `fastapi/_mcp.py`의 `create_mcp()`로 위임하며, 정적 타입 검사기(`TYPE_CHECKING`)에는 `ParamSpec` 기반 `_MCP(FastMCP)` 래퍼를 제공해 `path: str = "/mcp"` 뒤에 `FastMCP()`의 모든 생성자 인자 자동완성이 그대로 살아납니다. 진짜 핵심 설계 결정은 **`fastapi/_mcp.py` 96줄** 안에 네 가지 장치로 응축돼 있습니다.

*[그림] 설치된 fastapi/\_mcp.py(96줄)의 4대 핵심 구현 블록 해부입니다. 공식 문서에 한 줄로만 지나가는 제약과 보안 기본값의 근거가 모두 이 파일에 들어 있습니다.*

1. **`app.mount()` 대신 `_MCPRoute(Route)` 직접 등록 (26~30행, 55~82행):** FastAPI는 FastMCP의 `http_app`을 서브앱으로 마운트하지 않고, `http_app.routes`를 순회하며 각 경로를 `starlette.routing.Route` 하위 클래스인 `_MCPRoute`로 감싸 `app.router.routes`에 추가합니다. 이유는 코드 주석(55행)에 명시돼 있습니다. OAuth 보호 리소스 탐색 경로(`/.well-known/oauth-protected-resource/...`)처럼 `/mcp` 바깥에 놓이는 경로까지 한꺼번에 등록하고, FastMCP가 내부적으로 `scope["app"]`을 덮어쓰더라도 `dict(scope)` 얕은 복사를 넘겨 FastAPI 미들웨어의 `request.app`이 깨지지 않게 지키기 위해서입니다. 또한 `include_in_schema=False`를 고정해 OpenAPI(`/docs`)를 오염시키지 않습니다.
2. **보안·배포 기본값 3종 강제 (38~53행):** `create_mcp()`는 사용자가 따로 끄지 않는 한 **`mask_error_details=True`**를 기본 주입해 도구 내부의 미처리 예외 스택이나 DB 접속 문자열이 MCP 클라이언트에 유출되지 않게 막습니다. 또한 `server.http_app()` 호출 시 **`stateless_http=True`**와 **`host_origin_protection=True`(strict 모드)**를 하드코딩하고, 환경변수 `FASTAPI_PUBLIC_URL`의 호스트명과 `FASTMCP_HTTP_ALLOWED_HOSTS`를 합쳐 `allowed_hosts`에 넣습니다.
3. **호출 시점 라우트 스냅샷과 중복 경로 차단 (57~70행):** `app.mcp()`가 반환되는 순간 `http_app.routes` 등록이 끝나므로, 이후에 `@mcp.custom_route()`로 추가한 HTTP 경로는 FastAPI가 인식하지 못합니다. 반면 같은 경로(예: `/mcp`)에 `app.mcp()`를 두 번 부르면 `iter_route_contexts(app.routes)`가 경로·메서드 충돌을 잡아 `ValueError`를 던집니다. 단일 앱에 여러 MCP 서버를 띄우려면 `app.mcp("/mcp")`, `app.mcp("/assistant")`처럼 경로를 나눠야 합니다.
4. **수명주기 자동 병합과 사후 `auth` 변조 차단 (84~96행):** 독립형 FastMCP를 FastAPI에 수동 마운트할 때 가장 잦은 실수가 FastMCP의 `lifespan`을 연결하지 않는 것입니다. `create_mcp()`는 `_merge_lifespan_context(app.router.lifespan_context, mcp_lifespan)`로 앱 수명주기와 MCP 수명주기를 자동 중첩(`app → mcp` 순 기동, 역순 종료)합니다. 게다가 `http_app`이 이미 초기 `auth` 객체를 캡처한 뒤이므로, 나중에 `mcp.auth = ...`로 바꾸려 하면 기동 시점에 `RuntimeError("Set auth with app.mcp(auth=...) instead of changing it later.")`로 즉시 중단시킵니다.

## 로컬 직접 실행: 스키마 자동 생성 · 지연 · 토큰 · SSE 스트리밍 실측

내부 코드를 읽는 데서 멈추지 않고, 격리 환경(`/tmp/fastapi-mcp-lab/bench_app.py`)에 실제 상점 백엔드 시나리오를 구현해 `127.0.0.1:18765`에 띄웠습니다. 앱에는 일반 HTTP 엔드포인트 22개(공용 재고 조회 `GET /items/{item}/stock`, Pydantic 모델 필터 검색 `POST /items/search`, 그리고 내부 관리자 리포트 `/internal/admin/report/1~20`)를 두고, 그중 AI 에이전트에 허용할 **3개 함수(`get_stock`, `search_stock`, `batch_audit`)에만 `@mcp.tool`**을 붙였으며 리소스(`inventory://summary`)와 프롬프트(`restock_prompt`)도 하나씩 등록했습니다.

*[그림] 로컬 127.0.0.1:18765/docs 실제 브라우저 캡처입니다. 이중 데코레이터를 붙인 /items/{item}/stock·/items/search와 20개 내부 경로(총 22개)가 OpenAPI에 정상 노출되는 반면, \_MCPRoute는 include\_in\_schema=False 덕분에 스웨거 문서를 건드리지 않습니다.*

### `fastmcp list/call` CLI와 Pydantic v2 자동 스키마 생성

서버가 뜬 상태에서 `uv run fastmcp list`와 `fastmcp call`, 그리고 순수 `httpx` JSON-RPC 2.0 요청을 번갈아 보냈습니다. 핵심은 두 가지였습니다. 첫째, `Inventory = Annotated[dict[str, int], Depends(get_inventory), MCPDepends(get_inventory)]`처럼 양쪽 의존성 마커를 함께 넣자, HTTP와 MCP 모두 내부 인벤토리를 자동 주입하면서도 `tools/list`의 `inputSchema`에서는 `stock` 인자가 완전히 숨겨졌습니다. 둘째, Pydantic 모델(`StockQuery`, `StockReport`)을 그대로 인자와 반환 타입으로 쓰자 `$defs`, `enum`, `minimum/maximum`, **`additionalProperties: false`**, 그리고 **`outputSchema` + `structuredContent`**까지 한 번에 자동 생성됐습니다.

*[그림] fastmcp list/call CLI 실측 출력과 search\_stock의 자동 생성 JSON Schema입니다. 22개 HTTP 경로 중 선별한 3개 도구만 노출돼 전체 tools/list 크기가 1,733바이트(465 o200k 토큰)에 그쳤습니다.*

### 응답 지연 시간(N=100) 및 서드파티 `fastapi-mcp` 토큰 폭증 비교

성능과 컨텍스트 비용을 정량 비교하기 위해 동일 머신에서 **① FastAPI HTTP 직결**, **② FastAPI 네이티브 `app.mcp()`**, **③ 독립형 `FastMCP`(`127.0.0.1:18766`)**, 그리고 별도 격리 환경에 설치한 **④ 서드파티 `fastapi-mcp==0.4.0`(`127.0.0.1:18767`)** 네 구성을 맞붙였습니다.

여기서 **직접 실행해 보지 않으면 절대 알 수 없었던 호환성 이슈**가 먼저 터졌습니다. 최신 `fastapi==0.170.1` + `mcp==2.4.1` 환경에 `fastapi-mcp==0.4.0`을 설치해 `FastApiMCP(app)`을 호출하자 즉시 **`TypeError: Server.__init__() takes 2 positional arguments but 3 were given`**(`fastapi_mcp/server.py:144`) 예외로 크래시했습니다. `tadata-org/fastapi_mcp` 저장소가 2025년 11월 24일 이후 1년 넘게 업데이트되지 않아 `mcp 2.x` 시그니처 변경을 따라오지 못한 것입니다. 공정한 벤치마크를 위해 비교군 환경만 `mcp==1.30.0`으로 다운그레이드한 뒤 10회 워밍업 + 100회 반복 지연을 쟀습니다.

*실행 결과*

```
# 1) 127.0.0.1 uvicorn+uvloop 응답 지연 실측 (Warmup 10 + N=100, 단위: ms)
http_post_search (FastAPI 직결)   : p50=0.664  p95=0.796  mean=0.679  min=0.622
http_get_stock   (FastAPI 직결)   : p50=0.723  p95=1.178  mean=0.791  min=0.606
standalone_fastmcp (독립형)       : p50=1.097  p95=1.282  mean=1.114  min=1.018
app.mcp() search (네이티브 MCP)   : p50=1.130  p95=1.268  mean=1.155  min=1.057
app.mcp() stock  (네이티브 MCP)   : p50=1.142  p95=1.414  mean=1.189  min=1.050
fastapi-mcp 0.4  (mcp 1.30 다운)  : p50=1.387  p95=1.747  mean=1.439  min=1.257

# 2) tools/list 스키마 크기 & tiktoken o200k_base 토큰 실측
FastAPI app.mcp() (22라우트 중 3도구 선별) :  1,733 B |    465 tokens (고정)
fastapi-mcp 0.4   ( 1라우트 자동 노출)     :    719 B |    209 tokens
fastapi-mcp 0.4   ( 3라우트 자동 노출)     :  2,157 B |    625 tokens
fastapi-mcp 0.4   (10라우트 자동 노출)     :  7,190 B |  2,081 tokens
fastapi-mcp 0.4   (21라우트 자동 노출)     : 15,121 B |  4,369 tokens (9.4×)
fastapi-mcp 0.4   (50라우트 자동 노출)     : 36,030 B | 10,401 tokens (22.4×)
```

*[그림] 로컬 100회 반복 지연 시간(좌)과 라우트 수 증가에 따른 tools/list o200k\_base 토큰 폭증(우) 실측 결과입니다. app.mcp()는 지연과 컨텍스트 비용 모두에서 뚜렷한 우위를 보였습니다.*

수치가 말해 주는 격차는 분명합니다. FastAPI 네이티브 `app.mcp()`의 JSON-RPC 도구 호출 지연(p50 **1.142 ms**)은 일반 FastAPI HTTP 직결(0.723 ms)보다 불과 **+0.42 ms** 높을 뿐이며, 독립형 FastMCP(1.097 ms)와 비교하면 `_MCPRoute` 경유 오버헤드가 **0.045 ms**에 지나지 않습니다. 반면 `fastapi-mcp`는 도구 호출을 내부 ASGI HTTP 루프백으로 한 번 더 감싸 p50 **1.387 ms**로 느렸고, 무엇보다 22개 라우트 앱에 그대로 붙였더니 내부 관리자 경로 20개까지 `get_stock_items__item__stock_get` 같은 장황한 이름으로 자동 노출해 토큰이 **9.4배(4,369토큰)**, 50개 라우트 앱에서는 **22.4배(10,401토큰, 36.0 KB)**까지 폭증했습니다.

### `stateless_http=True`에서의 실시간 SSE 스트리밍과 세션 제약 실측

`fastapi/_mcp.py:49`가 `stateless_http=True`를 하드코딩했기 때문에 흔히 "스트리밍도 안 되는 것 아닌가?"라는 오해가 생깁니다. 직접 검증해 보니 정확히 반만 맞고 반은 틀렸습니다. `batch_audit` 도구 안에서 항목당 60 ms 간격으로 `ctx.report_progress()`와 `ctx.info()`를 호출하며 `Accept: application/json, text/event-stream` 헤더로 `POST /mcp`를 스트리밍 수신하자, **단일 HTTP POST 응답 안에서 `Content-Type: text/event-stream` SSE 프레임이 버퍼링 없이 실시간으로 도착**했습니다(`+1.56 ms → +64.19 ms → +126.89 ms → +188.74 ms → 최종 결과 +251.26 ms`).

더 나아가 FastAPI 실무에서 흔히 쓰는 `@app.middleware("http")`(Starlette `BaseHTTPMiddleware`)를 씌운 상태에서도 SSE 청크가 버퍼링되지 않고 `+2.2 ms → +84.8 ms → +165.5 ms → +248.1 ms`로 실시간 통과함을 확인했습니다. 대신 무상태 모드이기 때문에 `mcp-session-id` 헤더가 발급되지 않고(`None`), **`GET /mcp` 백채널 SSE는 HTTP 405 Method Not Allowed**를 반환하며, 서버 주도 상호작용인 **`ctx.elicit()`은 `unavailable on 2026-07-28 connections` 오류**를, **`ctx.sample()`은 `fastmcp-slim 4.2.12`의 `Context`에서 아예 제거**돼 있었습니다.

*[그림] stateless\_http=True 환경의 실시간 SSE 진행률 스트리밍 실측 타임라인입니다. 단일 요청 내 진행률 스트리밍과 다중 워커 수평 확장은 완벽히 동작하지만, 서버 주도 GET /mcp·Elicitation·Sampling은 지원되지 않습니다.*

## 핵심 보안 함정 실증: FastAPI 인증 우회와 파라미터 스푸핑

이제 이번 해부에서 가장 중요한 보안 파트로 들어갑니다. FastAPI 개발자가 기존 사내 API에 `mcp = app.mcp()`를 추가하고, 기존 엔드포인트 위에 `@mcp.tool` 한 줄을 얹는 순간 어떤 일이 벌어질까요? 공식 문서도 "FastAPI 의존성은 MCP 도구에 적용되지 않는다"고 경고하지만, 실제로 코드 레벨에서 어디까지 뚫리고 어디까지 막히는지 로컬 `127.0.0.1:18771`(`security_traps_app.py`)에서 4개 시나리오를 직접 재현했습니다.

*[그림] 동일 파이썬 함수에 @mcp.tool과 @app.get을 겹칠 때 벌어지는 3중 인증 우회 및 파라미터 스푸핑 경로(경로 B)와, 올바른 보호 패턴(경로 C)의 구조 대조입니다.*

### 함정 1: 3중 FastAPI 인증을 걸었는데 MCP는 헤더 0개로 HTTP 200

테스트 앱 `security_traps_app.py`의 `get_customer_secret(name: str)` 함수는 HTTP 경로(`/api/admin/customers/{name}`)에 **세 겹의 FastAPI 보호막**을 씌워 두었습니다. ① `/api/*` 경로에 게이트웨이 비밀 헤더를 요구하는 `@app.middleware("http")`, ② 모든 라우트에 API 키를 강제하는 `FastAPI(dependencies=[Depends(require_global_api_key)])` 전역 의존성, ③ 엔드포인트 전용 `dependencies=[Depends(require_route_admin)]` 라우트 의존성입니다.

HTTP 클라이언트로 `GET /api/admin/customers/alice`를 때리면 헤더가 하나라도 빠질 때마다 **401 → 401 → 403**으로 철벽같이 막히고, 세 헤더를 모두 보내야 비로소 200을 돌려줍니다. 그런데 **똑같은 앱의 `POST /mcp`로 `tools/call get_customer_secret`을 인증 헤더 0개로 호출하자, 단번에 HTTP 200으로 VIP 고객 Alice의 내부 잔액(`142000`)과 이메일이 그대로 쏟아졌습니다.** 이유는 앞절의 코드 해부와 정확히 일치합니다. 요청 경로가 `/mcp`이므로 `/api/*` 미들웨어 조건에 걸리지 않고, `_MCPRoute`는 FastAPI `APIRoute`가 아닌 순수 Starlette `Route`여서 FastAPI의 전역·라우터·라우트 `Depends()` 파이프라인을 아예 타지 않기 때문입니다.

### 함정 2·3: `fastmcp-slim 4.2.12` 가드가 막는 것과 놓치는 사각지대

흥미로운 반전은 파라미터 수준 `Depends()` 실험에서 나왔습니다. 공식 튜토리얼은 "FastAPI `Depends()`만 선언하면 MCP 클라이언트가 그 인자를 직접 넘길 수 있다"고 경고하는데, 실제 최신 `fastmcp-slim==4.2.12`에서 `user: Annotated[dict, Depends(get_user)]`로 도구를 등록하자 **서버 기동 시점에 즉시 `TypeError`가 발생해 등록 자체를 차단**했습니다. `fastmcp/server/dependencies.py:821`에 새로 추가된 `_reject_fastapi_depends()` 방어 장치 덕분입니다.

하지만 `fastmcp/server/dependencies.py:814~819`의 실제 구현 코드를 끝까지 읽어 보니 **두 가지 명백한 우회 사각지대**가 그대로 열려 있었습니다.

- **사각지대 A — 클래스형 `Depends()` (`Annotated[CallerContext, Depends()]`):** FastAPI에서 흔히 쓰는 클래스 기반 의존성(`marker.dependency is None`)을 만나면 `_reject_fastapi_depends()` 814행이 `provider is annotated_type` 분기로 빠져 `CallerContext.__init__` 내부만 재귀 검사하고 끝냅니다. `CallerContext` 안에 또 다른 `Depends()`가 없으면 **예외 없이 등록을 통과해 `ctx_user: {user_id, role}`가 `tools/list` 스키마에 그대로 노출**됩니다. 실제 호출에서 무인증 클라이언트가 `ctx_user={"user_id": "alice", "role": "admin"}`을 밀어 넣자 `admin_override: true`와 함께 Alice의 잔액 `142000`을 돌려주었습니다.
- **사각지대 B — `Header()`·`Cookie()` 파라미터 (`Annotated[str, Header()]`):** 리버스 프록시나 인증 게이트웨이가 주입하는 `X-Tenant-Id` 헤더를 FastAPI `Header()`로 받는 패턴은 `fastapi.params.Depends` 하위 클래스가 아닙니다. 그 결과 FastMCP가 `x_tenant_id`를 일반 문자열 도구 인자로 노출해 버렸고, 호출자가 `{"x_tenant_id": "tenant-corp-admin"}`을 넘기자 타 테넌트의 감사 로그(`audit:tenant-corp-admin:secret_tx_01`)가 HTTP 200으로 열람됐습니다.

*[그림] 로컬 127.0.0.1:18771에서 실증한 4개 보안 시나리오 매트릭스입니다. fastmcp-slim 4.2.12가 함수형 Depends(fn)을 막아 주더라도, 전역/라우트 의존성·클래스형 Depends()·Header()는 여전히 치명적인 구멍으로 남습니다.*

### DNS Rebinding 방어 대조: `UI-TARS-desktop` 대 FastAPI `app.mcp()`

반면 전송 계층의 DNS Rebinding 방어만큼은 FastAPI `app.mcp()`가 확실히 한 단계 앞선 기본값을 채택했습니다. 앞서 Fieldbook의 [실전 MCP 서버 보안 취약점 해부](2026-12-27-mcp-server-security.html)에서 검증한 `UI-TARS-desktop`(커밋 `c2ad42e`)은 `127.0.0.1`로 바인딩을 고친 뒤에도 스푸핑 `Host`·`Origin` 헤더와 `GET /sse` 요청을 모두 HTTP 200으로 통과시켰습니다. 똑같은 프로브를 FastAPI `app.mcp()`(`127.0.0.1:18771`)에 쏘아 보니 결과가 극명하게 갈렸습니다.

*[그림] 로컬 127.0.0.1 DNS Rebinding 프로브 대조입니다. HostOriginGuardMiddleware(mode="strict") 덕분에 브라우저 경유 DNS Rebinding은 기본 차단되지만, 허용된 호스트로의 비브라우저 무인증 호출은 별도 auth=...가 필수입니다.*

`FASTAPI_PUBLIC_URL=https://api.fieldbook.example`을 주입해 띄운 `18772` 포트에서도 `Host: api.fieldbook.example`은 200으로 허용하고 미등록 `Host: untrusted.example`은 즉시 **421 Misdirected Request**로 쳐냈습니다. 따라서 역프록시나 컨테이너·클라우드에 공개 배포할 때 `FASTAPI_PUBLIC_URL`(또는 `FASTMCP_HTTP_ALLOWED_HOSTS`)을 빼먹으면 정상 트래픽까지 421로 막히므로 배포 환경변수 체크리스트에 반드시 올려야 합니다.

## 올바른 인증·스코프·이중 DI 보호 패턴 실증 검증

그렇다면 FastAPI 앱과 `app.mcp()`를 실무에서 안전하게 공존시키려면 어떻게 설계해야 할까요? `security_hardened_app.py`(`127.0.0.1:18772`)에 네 가지 방어 장치를 조합하고 6종 프로브를 전부 돌려 검증했습니다.

```
from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException
from fastmcp.dependencies import Depends as MCPDepends
from fastmcp.exceptions import ToolError
from fastmcp.server.auth import StaticTokenVerifier, require_scopes
from fastmcp.server.dependencies import get_access_token

# 1) app.mcp() 생성 시점에 FastMCP 인증 프로바이더 직접 전달 (실무: JWTVerifier / RemoteAuthProvider)
token_verifier = StaticTokenVerifier(
    tokens={
        "mcp-reader-token": {"client_id": "bob", "scopes": ["mcp:read"]},
        "mcp-admin-token":  {"client_id": "alice", "scopes": ["mcp:read", "mcp:admin"]},
    },
    required_scopes=["mcp:read"],
)
mcp = app.mcp("/mcp", auth=token_verifier)

# 2) 서버 측 검증 토큰에서 신원 추출 + HTTP/MCP 이중 Annotated DI
def get_mcp_user() -> CurrentUser:
    tok = get_access_token()
    if tok is None:
        raise ToolError("Unauthenticated MCP request")
    role = "admin" if "mcp:admin" in tok.scopes else "member"
    return CurrentUser(user_id=tok.client_id, role=role, scopes=list(tok.scopes))

DualUser = Annotated[CurrentUser, Depends(get_http_user), MCPDepends(get_mcp_user)]

# 3) 도구 수준 스코프 가드: 권한 없는 호출자의 tools/list에서 도구 자체를 은닉
@mcp.tool(auth=require_scopes("mcp:admin"))
def admin_delete_item(item: str) -> str:
    return f"deleted {item}"

@mcp.tool
@app.get("/me/profile")
def get_my_profile(include_balance: bool = False, current_user: DualUser = None) -> dict:
    ...
```

*[그림] 강화 보호 패턴 6종 실증 매트릭스입니다. @mcp.tool(auth=require\_scopes("mcp:admin"))은 권한 없는 토큰의 tools/list 응답에서 관리자 도구 자체를 감춰 스키마 노출과 토큰 소비를 동시에 줄입니다.*

특히 주목할 부분은 **4번 프로브(`@mcp.tool(auth=require_scopes("mcp:admin"))`)**와 **6번 프로브(`mask_error_details=True`)**입니다. `mcp:read` 스코프만 가진 `bob`이 `tools/list`를 호출하면 `admin_delete_item`이 목록에서 아예 사라지고, 도구 이름을 짐작해 직접 호출해도 `Unknown tool: 'admin_delete_item'`으로 차단됩니다. 또한 도구 내부에서 `RuntimeError("INTERNAL_DB_SECRET=postgres://...")` 같은 미처리 예외가 터져도, FastAPI가 기본 켜 둔 `mask_error_details=True` 덕분에 클라이언트에는 `"Error calling tool 'crash_internal'"` 한 줄만 전달되고 비밀 문자열은 서버 로그에만 남았습니다.

## 4대 MCP 통합 아키텍처 비교 및 선행 Fieldbook 관점 연결

이제 FastAPI 네이티브 `app.mcp()`의 객관적 위상을 가늠하기 위해 **독립형 FastMCP**, 서드파티 **`fastapi-mcp`**, 그리고 기존 Fieldbook에서 심층 검증한 [Skills over MCP(SEP-2640)](2026-12-02-skills-over-mcp.html) 및 [실전 MCP 서버 5계층 방어](2026-12-27-mcp-server-security.html) 관점과 8개 축으로 대조했습니다.

*[그림] 4대 MCP 통합 아키텍처의 8개 축 비교표입니다. 각 방식이 대체 관계가 아니라 app.mcp()(도구 실행)와 Skills over MCP(절차 문서 지연 로딩)처럼 상호 보완할 수 있음을 보여 줍니다.*

- **`app.mcp()` 대 서드파티 `fastapi-mcp`:** `fastapi-mcp`는 기존 HTTP `Depends`를 ASGI 루프백으로 우회 재사용할 수 있다는 장점이 있었지만, 2025년 11월 이후 유지보수가 멈춰 `mcp 2.4.1`과 호환되지 않고 OpenAPI 경로 전체를 도구로 변환해 50라우트 기준 **10,401토큰**을 초기 컨텍스트에 쏟는 구조적 약점이 뚜렷합니다. 신규 FastAPI 프로젝트에서는 공식 `app.mcp()`가 사실상 완전한 대체재입니다.
- **`app.mcp()` 대 독립형 FastMCP:** 기존 FastAPI 백엔드와 같은 저장소·단일 컨테이너·단일 도메인으로 핵심 도구 3~15개를 빠르게 얹으려면 `app.mcp()`가 운영 편의성에서 압도적입니다. 반대로 로컬 `stdio` 개발자 도구, 영구 세션 기반 서버 주도 Elicitation, 혹은 **웹 API 백엔드와 물리적으로 분리된 독립 보안 경계·별도 IAM 역할**이 필요하다면 여전히 독립형 FastMCP 서버를 분리 운영하는 편이 안전합니다.
- **`mcp-server-security` 5계층 방어 관점:** [실전 MCP 서버 보안 취약점 해부](2026-12-27-mcp-server-security.html)에서 정리한 5계층 방어에 대입해 보면, FastAPI `app.mcp()`는 **L2 전송 가드(Host 421·Origin 403·GET 405)**와 **L4 에러 마스킹·함수형 `Depends` 차단**을 기본 제공해 초기 보안 바닥선을 크게 끌어올렸습니다. 그러나 L1 정적 감사([AgentShield](2026-12-01-ecc.html)·`MCP-Scan`), L2 토큰 인증(`auth=...`), L3 런타임 감시([Pipelock](2026-12-01-pipelock.html) `block+taint`), L4 스코프 분리(`require_scopes`)·파라미터 화이트리스트, L5 최소 권한 DB/IAM 격리는 여전히 개발팀이 직접 메워야 합니다.
- **`skills-over-mcp` 관점과의 결합:** [Skills over MCP](2026-12-02-skills-over-mcp.html) 글에서 확인했듯, 에이전트 정확도를 높이기 위해 백엔드 엔드포인트 50개를 전부 MCP 도구로 풀거나 docstring에 수백 줄짜리 업무 규약을 구겨 넣는 것은 최악의 토큰 낭비입니다. `app.mcp()`로는 **도메인 핵심 액션 3~15개만 엄선해 500~2,000토큰 수준으로 가볍게 노출**하고, 복잡한 호출 순서나 사내 검증 체크리스트는 `SKILL.md`(로컬 스킬 또는 `Skills over MCP` 지연 로딩)로 분리해 두면 컨텍스트 효율과 호출 정확도를 동시에 잡을 수 있습니다.

*[그림] Fieldbook 5계층 방어 매핑(좌)과 시나리오별 최적 MCP 통합 선택 가이드(우)입니다.*

## 실무 도입 체크리스트와 주의사항 정리

이번 코드 해부와 로컬 실증을 바탕으로, 기존 FastAPI 서비스에 `app.mcp()`를 도입하기 전에 반드시 거쳐야 할 6가지 점검 항목을 정리했습니다.

1. **이중 데코레이터(`@mcp.tool` + `@app.get`)는 인증 없는 순수 함수나 이중 DI 함수에만 씁니다:** FastAPI의 전역 `dependencies=[...]`, 라우트 `dependencies=[...]`, `/api/*` 경로 제한 미들웨어는 MCP 요청에 적용되지 않습니다. 인증·권한 로직이 복잡한 엔드포인트라면 억지로 함수 하나에 데코레이터를 겹치지 말고, 공통 서비스 함수를 뽑아 HTTP 라우트와 `@mcp.tool`이 각자의 인증 계층 아래에서 호출하도록 분리하는 편이 훨씬 안전합니다.
2. **`app.mcp(auth=...)`를 생성 시점에 반드시 전달합니다:** 사후에 `mcp.auth = ...`를 대입하면 기동 시 `RuntimeError`가 발생합니다. 운영 환경에서는 `JWTVerifier` 또는 `RemoteAuthProvider`(OAuth 2.1 보호 리소스 탐색 `/.well-known/oauth-protected-resource` 자동 등록 지원)를 붙이고, 민감·쓰기 도구에는 `@mcp.tool(auth=require_scopes("..."))`로 스코프별 도구 은닉을 적용합니다.
3. **클래스형 `Depends()`와 `Header()`·`Cookie()`를 `@mcp.tool` 시그니처에 두지 않습니다:** `fastmcp-slim 4.2.12`는 함수형 `Depends(fn)`만 등록 시 `TypeError`로 막습니다. CI 단계에서 `tools/list` 응답의 모든 `inputSchema.properties`를 스냅샷 검사해 사용자 신원·테넌트 ID·권한 필드가 클라이언트 인자로 새지 않았는지 자동 검증하는 습관이 안전합니다.
4. **공개 도메인 배포 시 `FASTAPI_PUBLIC_URL`을 설정합니다:** 설정하지 않으면 리버스 프록시 뒤에서 들어오는 정상 도메인 `Host` 헤더가 `421 Misdirected Request`로 차단됩니다. 다중 도메인이라면 `FASTMCP_HTTP_ALLOWED_HOSTS`를 함께 지정합니다.
5. **호출 이후 `@mcp.custom_route()`를 쓰지 않습니다:** `app.mcp()`가 반환될 때 라우트 목록이 확정되므로, 추가 HTTP 엔드포인트는 반드시 FastAPI의 `@app.get`·`@app.post`로 등록해야 합니다.
6. **영구 세션·Elicitation·`stdio`가 필요하면 독립형 FastMCP를 선택합니다:** `app.mcp()`는 무상태 수평 확장(`stateless_http=True`)에 최적화돼 있으므로, 서버 주도 상호작용이나 로컬 에이전트 전용 `stdio` 브리지는 독립형 FastMCP로 구성합니다.

## 종합 판단: FastAPI 팀의 기본 MCP 진입점이자 보안 경계 재설계 신호탄

FastAPI 0.169.0의 네이티브 `app.mcp()`는 과장 없는 모범적 통합 사례입니다. 불과 96줄의 글루 코드로 `fastmcp-slim`을 깔끔히 엮어 냈고, 수동 마운트의 고질병이었던 수명주기 충돌, `request.app` 오염, OpenAPI 오염, DNS Rebinding(421/403), 미처리 예외 시크릿 유출(`mask_error_details=True`)을 기본값 차원에서 한 번에 정리했습니다. 성능도 HTTP 직결 대비 +0.42 ms 수준이며, `@mcp.tool` 옵트인 설계 덕분에 서드파티 `fastapi-mcp`의 컨텍스트 토큰 폭증 문제까지 깔끔하게 벗어납니다.

다만 **"FastAPI 앱 안에서 호출하니까 FastAPI 인증이 그대로 지켜 줄 것"이라는 착각만큼은 철저히 경계**해야 합니다. `app.mcp(auth=...)`, `require_scopes`, 이중 `MCPDepends`, 그리고 `FASTAPI_PUBLIC_URL` 네 가지를 기본 템플릿으로 묶어 도입한다면, 기존 파이썬 백엔드 팀이 가장 적은 운영 비용으로 안전하고 빠른 Streamable HTTP MCP 서버를 생산 환경에 올릴 수 있는 현재 최선의 선택지입니다.

## 부록: 격리 검증 환경, 실측 수치 원표 및 재현 명령

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (Apple Silicon), Python 3.12.13 (`uv` 격리 환경 `/tmp/fastapi-mcp-lab`, `/tmp/fastapi-mcp-compare`), `uvicorn 0.58.0` + `uvloop 0.24.0`, `httpx 0.29.0`, Chromium 1255 |
| 설치 패키지 버전 | `fastapi==0.170.1`(`0.169.0` PR `#17036` 커밋 `c17677c7`과 `_mcp.py` 변경 0줄 확인), `fastmcp-slim==4.2.12`, `mcp==2.4.1`, `pydantic==2.14.4`, `starlette==1.11.2`, `sse-starlette==5.0.0` · 비교군 `fastapi-mcp==0.4.0`(`mcp==2.4.1` `TypeError` 후 `mcp==1.30.0` 다운그레이드) |
| 1차 저장소 현황 (2026-12-29) | `fastapi/fastapi` MIT · 스타 105,878 · 포크 10,386 · `0.169.0`(2026-12-27) / `0.170.1`(2026-12-28) | `PrefectHQ/fastmcp` Apache-2.0 · 스타 29,168 | `tadata-org/fastapi_mcp` MIT · 스타 12,038 · 마지막 푸시 2025-11-24 |
| 지연 시간 실측 (N=100, Warmup 10) | HTTP `POST /items/search` p50 0.664 ms(p95 0.796) · HTTP `GET /items/plumbus/stock` p50 0.723 ms(p95 1.178) · 독립형 FastMCP p50 1.097 ms(p95 1.282) · 네이티브 `app.mcp()` `search_stock` p50 1.130 ms(p95 1.268) · `get_stock` p50 1.142 ms(p95 1.414) · `fastapi-mcp 0.4.0` p50 1.387 ms(p95 1.747) |
| 토큰·스키마 실측 (`tiktoken o200k_base`) | 네이티브 `app.mcp()` 3도구(22라우트 중 선별): 1,733 B / 465토큰 · `fastapi-mcp` 1라우트 719 B(209토큰), 3라우트 2,157 B(625토큰), 10라우트 7,190 B(2,081토큰), 21라우트 15,121 B(4,369토큰), 50라우트 36,030 B(10,401토큰, 22.4×) |
| SSE 스트리밍·무상태 실측 | `batch_audit`(60 ms × 4) SSE 청크: +1.56 / +64.19 / +126.89 / +188.74 / 결과 +251.26 ms · `BaseHTTPMiddleware` 경유(80 ms × 3): +2.2 / +84.8 / +165.5 / 결과 +248.1 ms · `mcp-session-id: None` · `GET /mcp` 405 · `ctx.elicit()` 2026-07-28 미지원 오류 · `ctx.sample` 미존재 |
| 보안 함정·보호 검증 실측 | 함정 1: HTTP 401/401/403 vs MCP 헤더 0개 HTTP 200(`balance: 142000`) · 가드: 함수 `Depends(fn)` 등록 `TypeError` · 함정 2: 클래스 `Depends()` `ctx_user` 스키마 노출·`role:"admin"` 스푸핑 200 · 함정 3: `Header()` `x_tenant_id` 타 테넌트 200 · DNS Rebinding: 위조 Host 421 / Origin 403 / GET 405 / `FASTAPI_PUBLIC_URL` 허용 200·미등록 421 · 강화 패턴: 무인증 401 / 스푸핑 `unexpected_keyword_argument` / `require_scopes` 도구 비노출·`Unknown tool` / `mask_error_details=True` 시크릿 마스킹 확인 |

```
# 1) 레포 밖 격리 환경에 FastAPI 0.169+ 네이티브 MCP 설치
mkdir -p /tmp/fastapi-mcp-lab && cd /tmp/fastapi-mcp-lab
uv init --no-readme --python 3.12
uv add "fastapi[standard,mcp]>=0.169.0"

# 2) 로컬 서버 실행 및 FastMCP CLI 검증
uv run uvicorn bench_app:app --host 127.0.0.1 --port 18765
uv run fastmcp list http://127.0.0.1:18765/mcp
uv run fastmcp call http://127.0.0.1:18765/mcp get_stock item=plumbus

# 3) 공개 배포 호스트 허용 및 DNS Rebinding 점검
FASTAPI_PUBLIC_URL=https://api.example.com uv run uvicorn security_hardened_app:app --host 127.0.0.1 --port 18772
curl -i -H "Host: evil.example" -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/list"}' http://127.0.0.1:18772/mcp
```
