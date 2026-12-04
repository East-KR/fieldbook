---
name: bifrost
description: Maxim의 오픈소스 AI 게이트웨이(Go 단일 바이너리, 웹 UI 포함). 여러 LLM 공급자를 OpenAI 호환 API 하나로 묶고 가상 키·예산·요청 한도·가중치 분산·폴백·캐시·요청 로그·Prometheus 메트릭을 얹으며, MCP 도구 서버 앞에 서는 MCP 게이트웨이도 된다. 팀 공용 LLM 게이트웨이나 FE 앱의 LLM 호출을 한곳으로 모으려 할 때, 그리고 무엇이 밖으로 나가고 무엇이 저장되는지 확인할 때 읽는다.
aliases: ["bifrost", "Bifrost", "maximhq/bifrost", "bifrost-http", "@maximhq/bifrost", "@maximhq/bifrost-cli", "Bifrost Gateway", "Bifrost AI gateway", "Maxim Bifrost", "getbifrost.ai"]
metadata:
  type: tool
  repo: maximhq/bifrost
  homepage: https://www.getmaxim.ai/bifrost
  license: Apache-2.0
  tags: [AI×FE, LLM 게이트웨이, MCP, 비용 관리]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-bifrost, 2026-12-01-pipelock]
  goals: [llm-app, mcp-integration]
  use_when: "팀이나 FE 앱의 LLM 호출을 OpenAI 호환 주소 하나로 모으고 가상 키마다 모델·가중치·예산·MCP 도구를 나눠 줄 때. 가짜 업스트림 둘로 가중치 분산(200건 중 134:66), 500 폴백, $0.01 예산 초과 402, 캐시, MCP 도구 자동 실행이 SDK `baseURL`만 바꿔 동작했다(1회)."
  avoid_when: "관리자 대시보드를 평소 브라우저에서 열어 둘 개발 머신(다른 localhost 페이지가 가상 키 전체를 읽음), 요청 원문을 남기면 안 되는 서비스에 기본값 그대로 쓸 때(365일 보관), 바깥 연결 없이 바로 띄워야 할 때(시작마다 가격표를 받음). 에이전트의 웹·API 바깥 길목 통제는 pipelock 쪽이다."
  install_risk: high
  cost: "npx 런처가 바이너리 162.7MB 받기 12.5초, 첫 실행 /health까지 7.77초(재시작 0.59~0.84초), 요청당 자체 처리 평균 169~257µs, RSS 497MB, config.db 36MB(1회)"
  evidence: one-run
---

## Current picture

- Go로 만든 AI 게이트웨이다. 앱은 OpenAI 형식 `/v1/chat/completions` 하나만 부르고, Bifrost가 가상 키(`sk-bf-…`)를 확인한 뒤 공급자를 골라 대신 호출한다. 웹 UI, 관리 API(`/api/*`), Prometheus `/metrics`, MCP 게이트웨이(`/mcp`)가 바이너리 하나(162.7MB)에 들어 있다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 직접 써 봤다. 실제 모델 키 없이 가짜 OpenAI 호환 서버 두 개(A 5641, B 5642)를 사용자 정의 공급자로 붙이고 v2.7.0을 `127.0.0.1:5640`에 띄워 가중치 분산, 재시도·폴백, 예산, 캐시, MCP 도구 자동 실행, MCP 게이트웨이, OpenAI SDK와 브라우저 호출, 바깥 연결을 확인했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 결과: 0.7/0.3 가중치로 200건 중 134:66(67:33). A가 500이면 B로 폴백(`X-Bifrost-Routing-Info-Is-Fallback: true`). $0.01 예산은 23건($0.01012) 뒤 402. 완전 일치 캐시 hit, 물음표만 뺀 질문은 의미 유사 hit(유사도 0.983, 임계 0.9). MCP 도구 호출 1회를 끼운 에이전트 루프(LLM 2회) 성공. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 첫 실행은 잠겨 있다: 설정 토큰(`BIFROST_SETUP_TOKEN`) 없이는 관리 API가 403, 추론은 가상 키 없이 401 `virtual_key_required`. 빠른 시작 문서(비밀번호 없이 바로 사용)와 다르다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 핵심 수치: npx 내려받기 12.5초, 첫 실행 `/health` 200까지 7.77초, 재시작 0.59~0.84초, Bifrost 자체 처리 평균 169~257µs(부하 분산 요청), RSS 497MB, `config.db` 36MB. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 가장 중요한 주의점: localhost·127.0.0.1 출처는 `allowed_origins`와 상관없이 CORS 허용(자격 증명 포함)이라, 관리자가 로그인한 브라우저에서는 다른 포트의 로컬 페이지가 관리 API와 가상 키 값 전체를 읽었다. 기본값은 요청 원문을 `logs.db`에 365일 보관하고 공급자 키를 `config.db`에 평문으로 둔다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 바깥 연결: 시작할 때마다 `getbifrost.ai`에서 가격표·모델 파라미터·MCP 카탈로그를 받고(약 635KB, 333KB, 18KB), 대시보드를 열면 `www.getbifrost.ai/announcements/rss.xml`(약 7KB)을 받는다. `file://` 가격표, `mcp_library_sync_interval: 0`, 뉴스 끄기로 서버 쪽 바깥 연결 0을 확인했다. 브라우저 UI는 `https://getbifrost.ai/latest-release`를 계속 부른다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 게이트웨이 개념과 다른 도구(page-agent, headroom, promptfoo)와의 자리는 [[llm-gateway]]에 있다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 다른 자리의 길목: Bifrost는 앱과 LLM 사이 게이트웨이이고, [[pipelock]]은 에이전트와 나머지 네트워크(웹, API, MCP 서버) 사이 방화벽이다([[agent-egress]]). 둘 다 로컬 가짜 업스트림으로 키 없이 시험했고 함께 붙여 보지는 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Routing and governance, Caching, MCP, FE and CORS, Observed results, Limits and gotchas, Security and privacy, Network egress, Use cases, Related.

## Verdict

- (판정) 팀 공용 LLM 게이트웨이에 맞다: 가짜 OpenAI 호환 서버 둘을 공급자로 붙여 0.7/0.3 가중치가 200건 중 134:66, A가 500이면 B로 폴백(`X-Bifrost-Routing-Info-Is-Fallback: true`), $0.01 예산이 23건 뒤 402, 완전 일치·의미 유사 캐시(유사도 0.983)가 동작했고 앱은 OpenAI SDK `baseURL`만 바꿨다. 실제 공급자별 형식 변환은 해 보지 않았다(1회, [[llm-gateway]]). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) MCP 게이트웨이로도 쓸 수 있다: stdio 서버 하나를 `/mcp`에 모아 가상 키가 허용한 도구만 `tools/list`에 냈고 허용 안 한 도구는 거절했으며, 요청 1회에 모델 → 도구 자동 실행 → 모델 재호출이 됐다. 다만 MCP를 허용한 가상 키의 요청에는 질문과 상관없이 도구 정의와 서버 `instructions`가 붙어(240/240건) 모델 공급자로 가므로, MCP가 필요 없는 앱에는 MCP 설정 없는 가상 키를 준다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) 한계: OSS에는 죽은 공급자를 빼는 서킷 브레이커가 없어 폴백 때마다 실패한 공급자에 재시도 시간(0.17~0.22초)을 쓰고, 예산은 요청 전에 확인해 마지막 한 건만큼 넘는다. 빠른 시작 문서와 달리 첫 실행은 `BIFROST_SETUP_TOKEN` 없이 잠겨 있어 설정 토큰부터 정해야 한다(1회). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) install_risk high: 기준 1의 "같은 머신의 다른 페이지가 키를 읽을 수 있음". 관리자가 로그인한 브라우저에서 localhost 다른 포트 페이지가 `credentials:'include'` fetch로 관리 API를 읽어 가상 키 값 42자 전체를 받았고, `allowed_origins`를 좁혀도 localhost·127.0.0.1은 늘 허용됐다([[cautions]] 9번). 그 밖에 기본 요청 원문 365일 보관([[cautions-medium]] 87번), `encryption_key`가 없으면 공급자 키 평문 저장(88번), MCP `instructions`·도구 결과 자동 주입(73번), 브라우저에 넣은 가상 키 노출(70번), 시작마다 가격표·카탈로그와 대시보드 뉴스·`latest-release` 호출([[cautions-low]] 271번), 실행 때 최신 바이너리를 받는 npx 런처(281번)가 있다. 낮추는 법: 대시보드는 별도 브라우저 프로필에서 쓰고 로그아웃, 첫 실행 전에 `encryption_key`·`disable_content_logging: true`·짧은 보관 기간, `file://` 가격표와 `mcp_library_sync_interval: 0`·뉴스 끄기(서버 쪽 바깥 연결 0 확인), `-app-dir`로 데이터 위치 지정. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) 비용: 바이너리 162.7MB, RSS 497MB, `config.db` 36MB로 가볍지 않지만 요청당 자체 처리는 평균 169~257µs였다(1회). [[pipelock]]은 에이전트와 나머지 네트워크 사이라 자리가 달라 같은 조건으로 비교한 적은 없다([[agent-egress]]). [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## What it is

- 저장소 설명: "Open-source, high-performance AI gateway that works as your LLM gateway, MCP gateway and agent gateway. One OpenAI-compatible API for 10,000+ models…". 기본 브랜치 `dev`, 라이선스 Apache-2.0, 스타 10,135(2026-12-01). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 분석한 버전: bifrost-http v2.7.0(`transports/v2.7.0`, 2026-11-27 릴리스), npx 런처 `@maximhq/bifrost@1.6.3`, 클론 HEAD dbea386(2026-12-01). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 요청 흐름: 가상 키 확인(거버넌스) → 라우팅(가중치·폴백) → 캐시 → 공급자 호출 → 로그·메트릭. 시작 시 켜진 플러그인은 `prompts`, `logging`, `governance`, `routing`, `semantic_cache`, `compat`, `model-catalog-resolver`, `telemetry`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 설정은 웹 UI, 관리 API, `config.json` 세 곳에서 한다. 기본 저장소는 `-app-dir`의 SQLite(`config.db`, `logs.db`)다. `config.json`은 내용 해시로 DB와 맞추고, 파일에서 고친 항목은 DB를 덮어쓴다(로그: `pricing_url from config.json overrides DB (file hash changed) — updating DB`). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- `telemetry` 플러그인은 자기 `/metrics`에 숫자를 쌓는 Prometheus 기능이다. 바이너리 문자열에서 posthog, segment, mixpanel, amplitude, sentry, google-analytics 주소는 찾지 못했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- UI 사이드바의 Guardrails, Cluster, Adaptive Routing, Circuit Breaker 등은 문서상 엔터프라이즈 기능이다(시험 안 함). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 별도 패키지 `@maximhq/bifrost-cli`(1.0.1)는 Claude Code, Codex CLI, Gemini CLI, OpenCode를 Bifrost 경유로 띄우는 런처이자 관리 CLI다(문서). 실행하지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## How to run

- npm 패키지 `@maximhq/bifrost@1.6.3`은 `bin.js` 하나(13,140바이트), 설치 스크립트 없음. 실행 때 `https://getbifrost.ai/latest-release`로 버전을 묻고 `https://downloads.getmaxim.ai/bifrost/v2.7.0/darwin/arm64/bifrost-http`를 받아 `.sha256`과 비교한 뒤 `$HOME/Library/Caches/bifrost/v2.7.0/bin/bifrost-http-0`에 둔다. GitHub 릴리스에는 바이너리 파일이 없다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 내려받기: `env -i HOME=work/bifrost/home PATH=… NODE_EXTRA_CA_CERTS=… npx -y @maximhq/bifrost -help` → `Downloading Binary: 100.0% (162.7 MB/162.7 MB)`, 12.5초. 체크섬 `68e74bd0…` 일치, 서명은 ad-hoc. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 플래그: `-app-dir`, `-host`(기본 `localhost`, `BIFROST_HOST`), `-port`(기본 `8080`), `-log-level`, `-log-style`, `-base-path`. 실행: `bifrost-http -app-dir work/bifrost/data -host 127.0.0.1 -port 5640`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 첫 관리자 만들기: `BIFROST_SETUP_TOKEN`을 정해 띄운 뒤, 대시보드에 토큰을 넣거나 `X-Bifrost-Setup-Token` 헤더로 `PUT /api/config`에 `auth_config`(`is_enabled`, `admin_username`, `admin_password`)를 보낸다. 비밀번호는 12자 이상, 대소문자·숫자·특수문자. 이후 설정 토큰은 401, 관리자 Basic 인증만 200. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 사용자 정의 공급자(OpenAI 기반): `"fake-a": {"keys":[{"name":"fake-a-key","value":"sk-fake-A-0000","models":["*"],"weight":1.0}], "network_config":{"base_url":"http://127.0.0.1:5641","max_retries":1,"retry_backoff_initial":200,"retry_backoff_max":1000}, "custom_provider_config":{"base_provider_type":"openai"}}`. `base_url`에는 `/v1`을 붙이지 않는다(요청은 `/v1/models`, `/v1/chat/completions`로 감). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 가상 키 만들기: `POST /api/governance/virtual-keys` 본문 `{"name":"team-dev","provider_configs":[{"provider":"fake-a","weight":0.7,"allowed_models":["fake-chat"],"key_ids":["*"]},{"provider":"fake-b","weight":0.3,…}],"mcp_configs":[{"mcp_client_name":"orders","tools_to_execute":["get_order_status"]}],"is_active":true}`. 응답에 `sk-bf-` 값(42자)이 온다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 앱 쪽: OpenAI SDK `new OpenAI({ baseURL: 'http://127.0.0.1:5640/v1', apiKey: <가상 키> })`로 일반 호출과 스트리밍 모두 코드 변경 없이 동작(`openai@7.66.0`). 가상 키는 `Authorization: Bearer`, `x-bf-vk`, `x-api-key`, `x-goog-api-key`로 보낼 수 있다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 시험 하네스(`~/Desktop/Dev/OSS/work/bifrost`): `fake/upstream.mjs`(가짜 OpenAI 호환 서버, `POST /__mode`로 `fail500`/`fail429`/`slow`), `fake/orders-mcp.mjs`(stdio MCP 서버), `fake/egress-proxy.mjs`(바깥 연결 기록 프록시), `run-bifrost.sh`, `bf.sh`(관리 API), `lb_test.py`, `fe/sdk.mjs`, `fe/public/index.html`, `fe_browser.py`, `ui_shots.py`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Routing and governance

- 가상 키에 공급자 설정이 없으면 모든 공급자를 막는 게 기본이다(문서). 허용하지 않은 공급자는 403 `provider_blocked`("Provider 'openai' is not allowed for virtual key 'team-dev'"), 허용 목록 밖 모델은 403 `model_blocked`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 가중치 분산: 모델 이름만(`fake-chat`) 보내면 가상 키의 가중치로 공급자를 고른다. 0.7/0.3에서 200건 134:66, 예산 시험 30건 중 성공 22건 14:8. `공급자/모델`로 보내면 분산을 건너뛴다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 명시 폴백: `{"model":"fake-a/fake-chat","fallbacks":["fake-b/fake-chat"]}`에서 A가 500이면 A 2회(`max_retries: 1`, 약 226ms 간격) 뒤 B가 받아 200, 전체 262ms. 응답 헤더 `X-Bifrost-Routing-Info-Is-Fallback: true`, `X-Bifrost-Routing-Info-Primary-Provider: fake-a`, `X-Bifrost-Fallback-Index: 1`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 자동 폴백: 가상 키에 공급자가 둘 이상이면 `fallbacks` 없이도 가중치 순으로 붙는다. A가 500인 동안 10건 모두 성공, A가 뽑힌 8건은 매번 A 2회 실패 뒤 B로 가서 0.17~0.22초씩 더 걸렸다. 죽은 공급자를 빼 주는 서킷 브레이커·적응형 라우팅은 문서상 엔터프라이즈다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산: 달러 단위, 요청 전에 확인한다. 가격 덮어쓰기 `POST /api/governance/pricing-overrides` `{"scope_kind":"global","match_type":"exact","pattern":"fake-chat","request_types":["chat_completion"],"patch":{"input_cost_per_token":0.00001,"output_cost_per_token":0.00002}}`로 요청당 $0.00044. `budgets:[{"max_limit":0.01,"reset_duration":"1d"}]`에서 23건 뒤 402 `Budget exceeded: vk_model_config * budget exceeded: 0.0101 >= 0.0100 dollars`. 마지막 한 건만큼 넘칠 수 있다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산 덮어쓰기: `PUT /api/governance/virtual-keys/{vk_id}/budgets/{budget_id}/override` `{"amount":1.0,"mode":"forever"}` → `effective_max_limit` 1.01, 다음 요청 200. 기본 한도와 사용량은 그대로다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산 초과 뒤 가상 키 조회의 `current_usage`는 0.01012였다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Caching

- 캐시는 `semantic_cache` 플러그인이고 벡터 저장소가 필요하다. 스키마의 `vector_store.type` 중 `chromem`은 프로세스 안에서 돌아 Docker 없이 썼다: `{"enabled":true,"type":"chromem","config":{"path":"…/data/chromem"}}`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 스키마상 캐시 플러그인의 `provider`는 내장 공급자 enum만 받는다(`'fake-a' is not one of ['openai', …]`). 내장 `openai` 공급자의 `base_url`을 가짜 업스트림으로 돌려 임베딩(`fake-embed`, 64차원)을 공급했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 캐시는 `x-bf-cache-key` 헤더가 있을 때만 동작한다. 같은 질문은 `X-Bifrost-Cache-Hit-Type: direct`(업스트림 호출 없음), 물음표만 뺀 질문은 `semantic`(`X-Bifrost-Cache-Similarity: 0.9831920862197876`, 임계 0.9). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 완전 일치에서 놓친 요청마다 임베딩 호출(`POST /v1/embeddings`, 입력 `user: <질문>`)이 먼저 나간다. 기본 `cache_by_provider: true`라 가중치로 공급자가 바뀌면 같은 질문도 놓친다(FE 페이지 2회 모두 miss). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 도구가 붙은 요청은 완전 일치로만 찾는다(문서). 그래서 캐시 시험은 MCP 도구가 없는 `fe-app` 키로 했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## MCP

- stdio MCP 서버 등록은 `config.json`의 `mcp.client_configs`로 했다: `{"name":"orders","connection_type":"stdio","stdio_config":{"command":"…/node","args":["…/orders-mcp.mjs"],"envs":[]},"auth_type":"none","tools_to_execute":["*"],"tools_to_auto_execute":["get_order_status"]}`. 문서상 대시보드 인증이 없으면 API로 stdio·루프백 HTTP 서버를 등록할 수 없다. 서버 로그: `[Bifrost MCP] Connected to MCP server 'orders'`, 상태 `healthy`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 도구 이름은 `<클라이언트>-<도구>`(`orders-get_order_status`)로 바뀌어 모델에 간다. 가상 키의 `mcp_configs`에 허용한 도구만 들어간다(`list_recent_orders`는 빠짐). MCP 설정이 없는 가상 키(`fe-app`)의 요청에는 도구가 붙지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 에이전트 모드: 요청 1회에 Bifrost가 모델 호출(도구와 서버 안내문 포함) → 도구 호출 자동 실행(MCP `tools/call`) → 결과를 붙여 모델 재호출. 최종 `finish_reason: stop`. 기본 최대 깊이 10(`mcp_agent_depth`). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 자동 주입: MCP 도구를 허용한 가상 키로 보낸 요청에는 질문과 상관없이 도구 정의와 `<mcp_server name="orders">…</mcp_server>` 시스템 메시지가 붙는다. 부하 분산 요청 240건 모두에 붙어 있었다. `mcp_disable_auto_tool_inject`로 끈다(문서, 시험 안 함). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- MCP 게이트웨이 `/mcp`: `initialize`(serverInfo `bifrost` v2.7.0, `instructions`에 서버 안내문 합본, `mcp-session-id` 헤더), `tools/list`(가상 키가 허용한 도구만), `tools/call` 성공. 허용 안 한 도구는 `isError: true`, `Tool execution failed: MCP tool 'orders-list_recent_orders' is not allowed for virtual key 'team-dev'`. 가상 키 없으면 401 `virtual key required to access mcp server`. 시험 요청은 `content-type: application/json`, `accept: application/json, text/event-stream` 헤더로 보냈다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- Bifrost 자신을 MCP 서버로 내보내는 `/v1/mcp`는 `bifrost_url` 설정이 없으면 꺼져 있다(로그 `the Bifrost MCP needs bifrost_url set`). [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## FE and CORS

- 업스트림은 공급자 키(`authorization: Bearer sk-fake-A-0000`)와 `user-agent: fasthttp`만 받고, 앱의 가상 키는 전달되지 않는다. 본문은 `model`, `messages`(MCP 키면 `tools`와 시스템 메시지 추가). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 응답 헤더로 경로를 알 수 있다: `X-Bifrost-Provider`, `X-Bifrost-Routing-Info-Key`, `X-Bifrost-Upstream-Latency-Ms`, `X-Bifrost-Cache-Hit`, `X-Bifrost-Fallback-Index`. CORS `Access-Control-Expose-Headers`에 포함돼 브라우저에서도 읽혔다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 스트리밍 청크마다 `extra_fields.routing_info`가 붙어 청크가 수백 바이트 커진다. 마지막 청크에 `usage`가 온다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 브라우저에서 `x-bf-cache-key` 헤더를 보내면 사전 요청에서 막힌다(`Request header field x-bf-cache-key is not allowed by Access-Control-Allow-Headers`). `client.allowed_headers`에 넣으면 허용된다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- `allowed_origins` 기본 `["*"]`에서 localhost 출처는 그대로 반사되고 `Access-Control-Allow-Credentials: true`가 붙는다. 바깥 출처(`https://evil.example`)는 반사되지만 자격 증명 헤더가 없었다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- `allowed_origins: ["http://localhost:5644"]`로 좁히고 재시작해도 `http://localhost:5645`, `http://127.0.0.1:3000`은 200(ACAC true), `https://app.example.com`은 403. 설정 변경 뒤 `restart_required: Allowed origins, Allowed headers settings have been updated`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 대시보드 로그인 쿠키: `token`, `HttpOnly`, `SameSite=Lax`, 30일. 같은 브라우저의 `localhost:5644`·`5645` 페이지가 `fetch(…/api/governance/virtual-keys, {credentials:'include'})`로 200을 받아 가상 키 목록을 읽었다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Observed results

- 첫 실행: `/health` 200까지 7.77초(서버 로그 `Time spent in Bifrost server bootstrap 7168 ms`), 모델 파라미터 16,638건과 MCP 라이브러리 132건 동기화. 재시작 0.84초, 0.59초. `file://` 가격표로 바꾼 첫 실행 3.22초. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 첫 실행 응답: `GET /api/providers` 403 `dashboard auth is not configured and no setup token is set…`, `POST /v1/chat/completions` 401 `virtual_key_required`. 설정 토큰을 주고 재시작하면 관리 API는 401 `send the setup token in the X-Bifrost-Setup-Token header`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 새 인스턴스의 실제 기본값: `enforce_auth_on_inference: true`, `allowed_origins: ["*"]`, `enable_logging: true`, `disable_content_logging: false`, `log_retention_days: 365`, `allow_direct_keys: false`, `mcp_disable_auto_tool_inject: false`, `pricing_url: https://getbifrost.ai/datasheet`, `mcp_library_sync_interval: 86400`, `live_models_sync_interval: 3600`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- CONFLICT: 빠른 시작 문서(`quickstart/gateway/setting-up.mdx`, 2026-12-01 클론)는 "Running Bifrost without a password is allowed"와 키 없는 curl 예제를 보여 주고, 설정 문서 표(`client.mdx`)는 `enforce_auth_on_inference` 기본 `false`라 한다; v2.7.0 바이너리(2026-12-01 실행)는 설정 토큰 전 관리 API를 잠그고 추론 인증 기본값이 `true`였다. 가상 키 문서의 "New deployments have it on by default"와는 맞는다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 요청 로그: `GET /api/logs`에 276건(전체 대시보드 기준 302건), 한 건에 `provider`, `model`, `selected_key_name`, `virtual_key_name`, `fallback_index`, `latency`, `cost`, `token_usage`, `input_history` 등. 대시보드: 302건, 비용 $0.12(가짜 모델에 매긴 단가 기준). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- `/metrics`(대시보드 인증 뒤 인증 없이 401): `bifrost_upstream_requests_total`, `bifrost_success_requests_total`, `bifrost_error_requests_total{status_code="500",error_type="provider_server_error"}`, `bifrost_cache_hits_total{cache_type="direct"}`, `bifrost_cost_total`, `bifrost_mcp_client_operation_duration_seconds`, `bifrost_overhead_latency_microseconds`. 라벨에 `virtual_key_name`, `selected_key_name`, `fallback_index`, `routing_engine_used`(governance/core). 재시작하면 0부터. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 자원: 실행 중 RSS 497MB, stdio MCP 자식(node) 25.8MB. 데이터 `config.db` 36MB(가격표·모델 파라미터 포함), `logs.db` 3.1MB. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Limits and gotchas

- 빠른 시작대로 `npx -y @maximhq/bifrost`만 하면 대시보드가 "Finish setting up Bifrost / No setup token is configured" 화면에서 멈춘다. `BIFROST_SETUP_TOKEN`이나 `setup_token`을 정하고 재시작해야 한다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 처음 대시보드를 열면 Setup checklist 팝업(Restrict CORS origins, Set up dashboard auth, Enforce auth on inference, Add a provider key)이 화면을 가린다. headless 캡처에서는 "Remind me later" → "Tomorrow"로 접었다. 대시보드는 폴링을 계속해 Playwright `networkidle`이 오지 않으므로 `load` 뒤 대기로 찍었다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- OSS에서는 죽은 공급자를 자동으로 빼지 않아 폴백 때마다 실패한 공급자에 재시도 시간을 쓴다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산은 요청 전에 확인하므로 마지막 한 건만큼 한도를 넘는다(0.0101 ≥ 0.0100). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- `team-dev` 키로 `gpt-4o`(접두사 없음)를 보내면 400 `could not auto resolve a provider for the request, please specify a provider explicitly`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 바이너리 162.7MB, 실행 중 RSS 497MB, 첫 실행 뒤 `config.db` 36MB로 가볍지 않다. (추정) `config.db`의 대부분은 가격표·모델 파라미터 데이터다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 저장소가 1.3GB라 `--filter=blob:none --no-checkout` 뒤 sparse 체크아웃으로 `docs/`(media, openapi 제외), `npx/`, `examples/`, `transports/config.schema.json`만 받았다(26MB). [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Security and privacy

- 관리자가 로그인한 브라우저에서 localhost의 다른 포트 페이지가 관리 API를 쿠키로 읽을 수 있다. `allowed_origins`를 좁혀도 localhost·127.0.0.1은 허용되고(문서 `mcp/gateway-auth.mdx`에도 "Localhost origins are always allowed"), 가상 키 목록 API는 키 값 42자 전체를 돌려준다. 대시보드는 별도 브라우저 프로필에서 쓰고 다 쓰면 로그아웃한다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (추정) 같은 등록 도메인 아래 하위 도메인(예: app.회사.com과 bifrost.회사.com)도 같은 사이트라 Lax 쿠키가 실린다. `allowed_origins: ["*"]`로 운영하면 그런 페이지가 관리자 쿠키로 관리 API를 부를 여지가 있다. 시험하지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 요청 원문 보관: 기본 `disable_content_logging: false`, `log_retention_days: 365`라 질문과 도구 결과가 `logs.db`에 남고 UI 목록의 Message 칸에 보인다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 공급자 키 평문 저장: `encryption_key`(또는 `BIFROST_ENCRYPTION_KEY`)가 없으면 `config.db`의 `config_keys.encryption_status`가 `plain_text`. API 응답에서는 `sk-f****…0000`으로 가린다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- MCP 자동 주입: MCP 서버의 `instructions` 문자열과 도구 결과가 그대로 모델 공급자에게 간다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 브라우저에 가상 키를 넣으면 사용자에게 보인다. 앱 전용 가상 키에 모델 제한·예산·요청 한도를 걸고, 일반 사용자용 서비스는 자기 백엔드가 키를 들고 부르게 한다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 설정 토큰은 첫 관리자를 만들 때만 쓰이고 이후 401이다. 문서상 저장되거나 로그에 찍히지 않는다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Network egress

- 측정 방법: `HTTPS_PROXY=http://127.0.0.1:5643`의 기록 프록시(호스트와 바이트 수만, TLS 안 풂) + bifrost-http와 MCP 자식의 TCP 연결을 0.5초마다 `lsof`. lsof에는 127.0.0.1 말고 나오지 않았다(4,609회 관측). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 시작할 때마다 `getbifrost.ai:443`에 연결 3개(UA `Go-http-client/1.1`): 받은 양 약 635,340B(가격표 `/datasheet`), 333,081B(`/datasheet/model-parameters`), 17,722B(`/mcp-library`), 보낸 양 1.7KB 남짓. 가격표를 못 받으면 시작하지 못한다(문서). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 대시보드를 열면 서버가 `www.getbifrost.ai`(`/announcements/rss.xml`, 내장 피드 "Bifrost Announcements")에서 약 6.9KB를 받았다. 알림 트레이 News sources 스위치로 끈다: `PUT /api/rss/settings` → `{"enabled":false}`. 망 분리 문서의 목록에는 없다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 서버 쪽 0 만들기: 가격표를 미리 받아(`pricing.json` 5,112,500B, `model-parameters.json` 27,813,974B) `"framework":{"pricing":{"pricing_url":"file://…","model_parameters_url":"file://…","mcp_library_sync_interval":0}}`, 뉴스 끔 → 시작, 추론 20건, MCP 호출, 대시보드 2페이지 동안 바깥 연결 0. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 브라우저 쪽: 대시보드가 페이지마다 `https://getbifrost.ai/latest-release`를 부른다(로그인+2페이지에 5번, 사전 요청 포함). 끄는 설정은 찾지 못했다. MCP Library 화면은 카탈로그 아이콘을 `www.bargo.ai`, `avatars.githubusercontent.com` 등에서 불러온다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- npx 런처: 실행할 때마다 `getbifrost.ai/latest-release`와 `downloads.getmaxim.ai`의 `.sha256`을 확인한다(코드 읽기). [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Use cases

- 팀 공용 게이트웨이 하나에 여러 모델: 공급자 키는 Bifrost에만 두고 팀·서비스마다 가상 키(모델, 가중치, 예산, 한도)를 준다. 가짜 업스트림 두 개로 해 봤고, 실제 공급자별 형식 변환은 해 보지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- FE 앱의 LLM 호출을 한곳으로: SDK `baseURL`만 바꾼다(해 봤다). 사내 도구는 브라우저에서 앱 전용 가상 키로 직접 부를 수 있고(해 봤다), 일반 사용자 서비스는 자기 백엔드를 거친다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (아이디어) [[page-agent]] 같은 브라우저 AI 도구의 `baseURL`을 Bifrost로 두어 같은 예산과 로그 아래에 둔다. 붙여 보지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 사내 MCP 도구를 `/mcp` 한 주소로 모으고 가상 키마다 도구를 고른다. stdio 서버 하나로 해 봤고 OAuth·사용자별 인증은 시험하지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (아이디어) FE 개발·E2E 테스트에서 가짜 업스트림을 공급자로 붙여 정해진 답과 실패(500, 429, 느린 응답)를 재현하고, 배포에서는 가상 키의 공급자만 실제 모델로 바꾼다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Related

- [[mcp]] — Bifrost는 MCP 클라이언트(stdio·HTTP·SSE 서버에 붙음)이자 `/mcp` MCP 게이트웨이다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[page-agent]] — 브라우저 코드에 `apiKey`가 드러나는 BYOK 구조. 그 글이 권한 "게이트웨이 뒤에 키 두기"를 이 글에서 시험했고, 같은 가짜 OpenAI 호환 서버 방식을 썼다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[claude-code]] — `@maximhq/bifrost-cli`가 Claude Code 등 코딩 에이전트를 Bifrost 경유로 띄운다(문서, 실행 안 함). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[llm-gateway]] — LLM 게이트웨이 개념 노드. Bifrost가 위키의 첫 사례다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[codex]] — `@maximhq/bifrost-cli`가 Codex CLI도 Bifrost 경유로 띄운다(문서, 실행 안 함). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[pipelock]] — Bifrost는 앱과 LLM 사이 게이트웨이, Pipelock은 에이전트와 나머지 네트워크 사이 방화벽이다. 둘 다 로컬 가짜 업스트림으로 키 없이 시험했다. 함께 붙여 보지는 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[agent-egress]] — 에이전트 바깥 통신 통제 개념. Bifrost 글의 기록 프록시와 시작 시 바깥 연결이 측정 사례로 들어 있다.
- [[cautions]] — localhost CORS와 관리자 쿠키, 요청 원문 보관, 평문 키, 시작 시 바깥 연결.
- [[2026-12-01-bifrost]] — 원문 글.
