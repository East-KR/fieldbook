---
name: llm-gateway
description: LLM 게이트웨이. 앱·도구와 여러 모델 공급자 사이에서 OpenAI 호환 API 하나, 공급자 키 보관, 가상 키별 권한·예산·한도, 가중치 분산·폴백, 캐시, 요청 로그·메트릭을 맡는 계층. Bifrost로 키 없이 시험한 것(가짜 업스트림), 브라우저에 키가 드러나는 page-agent의 대안 자리, 프록시·평가 도구를 게이트웨이 앞뒤에 둘 때, 게이트웨이가 저장하고 내보내는 것을 볼 때 읽는다.
aliases: ["LLM 게이트웨이", "LLM gateway", "AI 게이트웨이", "AI gateway", "모델 게이트웨이", "사내 LLM 게이트웨이", "가상 키", "virtual key", "OpenAI 호환 API", "OpenAI-compatible", "baseURL", "apiBaseUrl", "폴백", "fallback"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, LLM 게이트웨이, 비용 관리]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-bifrost, 2026-12-01-page-agent, 2026-12-01-headroom, 2026-12-01-promptfoo, 2026-12-01-paperclip]
---

## Current picture

- 위키에서 세워 본 게이트웨이는 [[bifrost]] 하나다. 앱은 OpenAI 형식 `/v1/chat/completions`만 부르고, Bifrost가 가상 키(`sk-bf-…`)를 확인한 뒤 공급자를 골라 대신 호출한다. 실제 모델 키 없이 가짜 OpenAI 호환 서버 두 개를 공급자로 붙여 시험했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 확인한 기능: 0.7/0.3 가중치로 200건 중 134:66, A가 500이면 B로 폴백(`X-Bifrost-Routing-Info-Is-Fallback: true`), $0.01 예산은 23건 뒤 402, 완전 일치 캐시와 의미 유사 캐시(유사도 0.983, 임계 0.9), MCP 도구 자동 실행, 요청 로그와 Prometheus `/metrics`. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 게이트웨이가 필요해진 자리: [[page-agent]]는 `apiKey`가 브라우저 코드에 그대로 들어가 "진짜 키는 서버 쪽 프록시나 게이트웨이 뒤에" 두라고 했고, Bifrost 글이 그 게이트웨이를 실제로 세웠다. 업스트림은 공급자 키만 받고 앱의 가상 키는 전달되지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 하지만 브라우저에서 가상 키로 게이트웨이를 직접 부르면 가상 키가 사용자에게 보인다. 앱 전용 가상 키에 모델 제한·예산·요청 한도를 걸고, 일반 사용자용 서비스는 자기 백엔드가 키를 들고 부르게 한다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 키 없이 시험하는 법: 요청을 기록하고 정해진 답을 돌려주는 가짜 OpenAI 호환 서버를 공급자로 붙인다(page-agent 글의 `mock-llm.mjs`를 넓혀 Bifrost에 둘을 붙였다). 답에 받은 쪽이 찍히게 하면 라우팅·폴백이 보인다. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 다른 도구를 게이트웨이에 붙이는 길은 모두 OpenAI 호환 주소다: page-agent `baseURL`, [[promptfoo]] `apiBaseUrl`(아이디어), [[headroom]] 프록시를 사내 게이트웨이 앞에 두는 구성(아이디어). 셋 다 실제 게이트웨이와 붙여 보지 않았다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 가장 중요한 주의점(Bifrost 기본값): localhost 출처는 `allowed_origins`와 상관없이 자격 증명 포함 CORS가 허용돼, 관리자가 로그인한 브라우저에서는 다른 포트의 로컬 페이지가 가상 키 값 전체를 읽었다. 요청 원문은 365일 보관되고, 공급자 키는 `encryption_key`가 없으면 평문이다. MCP 도구를 허용한 가상 키의 요청에는 서버 `instructions`와 도구 결과가 모델 공급자로 간다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 바깥 연결: Bifrost는 시작할 때마다 `getbifrost.ai`에서 가격표를 받고 못 받으면 시작하지 못한다(문서). `file://` 가격표로 바꿔 서버 쪽 바깥 연결 0을 확인했다. 가격표를 받는 다른 도구는 [[litellm]]. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산을 거는 다른 자리: [[paperclip]] 예산은 Paperclip이 기록한 청구 비용(`billed_cents`)만 센다(문서). 호출 길목에서 거는 게이트웨이 예산과 달리, 구독 계정(Claude Code를 `ANTHROPIC_API_KEY` 없이, Codex를 `OPENAI_API_KEY` 없이)으로 돈 사용량은 `subscription_included` $0으로 빠져 경고·상한에 닿지 않는다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

다른 섹션: What a gateway does, Keys in the browser, Testing without keys, Tools in front of or behind a gateway, Security and privacy, Not checked, Related.

## What a gateway does

- 공급자 키는 Bifrost에만 두고, 팀·서비스마다 가상 키(허용 모델, 가중치, 예산, 요청 한도)를 준다. 가상 키 없이 추론을 부르면 401 `virtual_key_required`였다(v2.7.0 새 인스턴스의 `enforce_auth_on_inference: true`). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 응답 헤더로 경로를 알 수 있다: `X-Bifrost-Provider`, `X-Bifrost-Routing-Info-Key`, `X-Bifrost-Upstream-Latency-Ms`, `X-Bifrost-Cache-Hit`, `X-Bifrost-Fallback-Index`. 브라우저에서도 읽혔다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- Bifrost 자체 처리 시간은 평균 169~257µs(부하 분산 요청)였고, 실행 중 RSS 497MB, 바이너리 162.7MB, `config.db` 36MB였다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 예산은 요청 전에 확인하므로 마지막 한 건만큼 한도를 넘는다(0.0101 ≥ 0.0100). OSS에서는 죽은 공급자를 자동으로 빼지 않아 폴백 때마다 실패한 공급자에 재시도 시간을 쓴다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- MCP 게이트웨이도 겸한다: 붙인 MCP 서버의 도구를 가상 키별로 걸러 `/mcp` 한 주소로 내보내고, LLM 요청에 도구를 자동 주입한다. 자세한 것은 [[mcp]]. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Keys in the browser

- [[page-agent]]의 `apiKey`는 브라우저 코드에 그대로 들어가고, `transformPageContent` 마스킹은 화면 텍스트에만 적용된다. 원문은 진짜 키를 서버 쪽 프록시나 게이트웨이 뒤에 두라고 했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[bifrost]] 글은 `localhost:5644` FE 데모 페이지가 `fetch`로 Bifrost를 직접 불러 스트리밍 답을 그리게 했다. 브라우저의 `x-bf-cache-key` 헤더는 `client.allowed_headers`에 넣어야 사전 요청을 통과했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (아이디어) page-agent의 `baseURL`을 Bifrost로 두면 화면 도우미 호출도 같은 예산과 로그 아래에 들어온다. 이때도 가상 키는 브라우저에 드러나고 화면 글자가 요청 로그에 원문으로 남는다. 둘을 붙여 보지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Testing without keys

- page-agent 글은 5511 포트에 요청을 기록하고 `done`만 돌려주는 가짜 엔드포인트(`mock-llm.mjs`)로 BYOK 설정을 확인했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- Bifrost 글은 같은 방식의 가짜 서버 A(5641)·B(5642)를 사용자 정의 공급자로 붙이고, 답에 받은 쪽을 찍게 해 분산·폴백·예산·캐시를 셌다. 키 없이 돌아가는 작은 stdio MCP 서버도 붙였다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (아이디어) FE 개발·E2E 테스트에서 가짜 업스트림으로 정해진 답과 실패(500, 429, 느린 응답)를 재현하고, 배포에서는 가상 키의 공급자만 실제 모델로 바꾼다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Tools in front of or behind a gateway

- [[headroom]] 프록시는 OpenAI·Anthropic 호환 프록시로 업스트림 앞에 서서 도구 결과를 줄이고 Authorization 헤더를 그대로 넘긴다. 사내 LLM 게이트웨이 앞에 두는 구성은 아이디어 단계다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[promptfoo]]는 OpenAI 호환 프로바이더의 `apiBaseUrl`만 바꾸면 되므로 사내 LLM 게이트웨이에도 같은 방식으로 붙일 수 있을 것이라는 것이 원문의 판단이다(시험 안 함). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[page-agent]]는 사내 LLM 게이트웨이, vLLM, Ollama처럼 OpenAI 호환 `/chat/completions`에 tool call을 지원하면 붙일 수 있다고 한다(README 설명). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- `@maximhq/bifrost-cli`는 Claude Code, Codex CLI, Gemini CLI, OpenCode를 Bifrost 경유로 띄운다(문서, 실행 안 함). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[paperclip]]은 게이트웨이가 아니라 에이전트 작업판이다. 예산은 기록된 청구 비용만 세고(문서), 실행마다 잡는 예약분이 한도에 안 들어가면 실행을 거절한다고 문서에 적혀 있다. 실제 집계와 상한은 실행하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Security and privacy

- localhost·127.0.0.1 출처는 `allowed_origins`를 좁혀도 허용되고(문서 "Localhost origins are always allowed"), 관리자 쿠키(`token`, `HttpOnly`, `SameSite=Lax`, 30일)가 실린 다른 포트 페이지가 `/api/governance/virtual-keys`로 가상 키 값 42자 전체를 읽었다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 요청 원문(`input_history`)과 MCP 도구 결과가 기본 `disable_content_logging: false`, `log_retention_days: 365`로 `logs.db`에 남고, 공급자 키는 `encryption_key`가 없으면 `config.db`에 평문이다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 원문의 정리: 운영 전에 `encryption_key`, `disable_content_logging`·`log_retention_days`, `allowed_origins`, `file://` 가격표를 정한다. 개발 머신에서는 대시보드를 따로 쓰는 브라우저 프로필에서 열고 다 쓰면 로그아웃한다. 순위는 [[cautions]]. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- CONFLICT 기록은 [[bifrost]] 노드에 있다: 빠른 시작 문서는 비밀번호 없이 바로 쓴다고 하지만 v2.7.0 바이너리는 설정 토큰 전 관리 API를 잠그고 추론 인증 기본값이 `true`였다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]

## Not checked

- 확인 못 함: 실제 공급자(OpenAI, Anthropic, Bedrock 등)로의 형식 변환과 비용 계산, 하위 도메인끼리 관리자 쿠키가 실리는지, 여러 노드의 예산 일관성. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 확인 못 함: page-agent·promptfoo·headroom을 실제 게이트웨이에 붙인 동작. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[bifrost]] — 위키에서 세워 본 게이트웨이(Go, 가상 키, 폴백, 캐시, MCP 게이트웨이).
- [[page-agent]] — 브라우저에 `apiKey`가 드러나는 BYOK 구조, 게이트웨이가 필요해진 자리.
- [[headroom]] — 업스트림 앞에 서는 압축 프록시.
- [[promptfoo]] — OpenAI 호환 주소로 붙는 평가 도구.
- [[mcp]] — MCP 게이트웨이 `/mcp`와 자동 주입.
- [[litellm]] — 모델 가격표를 받는 다른 도구들.
- [[cautions]] — localhost CORS, 요청 원문 보관, 평문 키, 자동 주입.
- [[paperclip]] — 에이전트 작업판의 예산(기록된 청구 비용만, 구독 사용량은 $0).
