---
name: litellm
description: LiteLLM(BerriAI/litellm). 위키에서 직접 쓰지 않았지만 다른 도구의 의존성이나 데이터로 나온다. Headroom의 핵심 Python 의존성(`import litellm`만으로 GitHub raw의 모델 가격표를 받으려 함), agentsview 비용 계산의 가격표(LiteLLM JSON, 바이너리 내장 스냅숏), open-code-review의 로컬 LiteLLM 제공자. 시작할 때 가격표를 받는 바깥 연결을 막는 법, 못 받을 때 비용 계산이 어떻게 되는지, 게이트웨이의 자체 가격표와 비교할 때 읽는다.
aliases: ["LiteLLM", "litellm", "BerriAI/litellm", "model_prices_and_context_window.json", "모델 가격표", "model cost map", "Failed to fetch remote model cost map", "가격표"]
metadata:
  type: tool
  repo: BerriAI/litellm
  homepage: none
  license: none
  tags: [AI, 토큰 비용, LLM 게이트웨이]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-headroom, 2026-12-01-agentsview, 2026-12-01-open-code-review, 2026-12-01-bifrost]
  goals: [llm-app]
  use_when: "(문서 기준) LiteLLM 자체를 실행해 본 원문은 없다. headroom·agentsview처럼 LiteLLM 가격표로 토큰 비용을 세는 도구를 사내망·오프라인에서 쓸 때, 가격표 요청과 못 받았을 때의 대체 동작을 확인하는 참고로 쓴다."
  avoid_when: "(문서 기준) 게이트웨이나 SDK를 고르는 근거로 쓰지 않는다(위키에 실행 근거 없음, 실측한 게이트웨이는 bifrost). 바깥 연결이 막힌 환경에서는 `import litellm`이 GitHub raw `main`의 가격표를 받으려다 경고 후 로컬 백업으로 넘어간다."
  install_risk: medium
  cost: "미측정(실행 안 함). 의존성으로 headroom 가상환경에서 140MB"
  evidence: docs-only
---

## Current picture

- 위키에서 LiteLLM 자체를 실행해 평가한 원문은 없다. 이 노드는 다른 도구가 LiteLLM을 의존성이나 가격표로 쓰는 방식을 모은 참고 노드다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[headroom]]의 핵심 의존성이다(litellm 1.111.1, 가상환경에서 140MB, `[proxy]` extra 610MB 중 가장 큼). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `import litellm`만으로 `https://raw.githubusercontent.com/BerriAI/litellm/main/model_prices_and_context_window.json`(모델 가격표)을 받으려 했다. 막히면 `LiteLLM: Failed to fetch remote model cost map … Falling back to local backup.` 경고를 내고 계속 동작했다. `HEADROOM_OFFLINE=1`일 때 headroom 경로에서는 이 요청이 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agentsview]]는 서버를 시작할 때 같은 LiteLLM JSON과 pydantic genai-prices `data.json`을 받으려 했다. 거절 프록시로 막아도 바이너리에 내장된 LiteLLM 스냅숏으로 비용이 계산됐고 손 계산과 맞았다(Opus 하루 0.2566달러 → `$0.26`). 서버 쪽에서 끄는 설정은 찾지 못했고 사용량 명령에만 `--offline`이 있다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- agentsview 금액은 LiteLLM 공개 단가 기준이라 구독 요금제 청구액과 같지 않을 수 있다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[open-code-review]] 내장 LLM 제공자 30개 가운데 로컬 LiteLLM이 있다. 써 보지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[decepticon]]은 모든 모델 호출을 LiteLLM 프록시 컨테이너로 보내고, 여기에 Claude Code·Codex·Copilot·Gemini·Grok·Perplexity 구독 로그인 핸들러를 붙였다. Claude 핸들러는 Claude Code 요청 헤더를 흉내 내고, 일반 CLI 시작은 호스트 `~/.claude/.credentials.json`·`~/.codex/auth.json`을 `:ro` 없이 마운트한다(코드로만 봄, [[cautions]] 39번). [source: 2026-12-16-decepticon | as-of: 2026-12-16]
- 같은 계열: [[bifrost]]는 LiteLLM 대신 자기 가격표(`https://getbifrost.ai/datasheet`)를 시작할 때마다 받고, 못 받으면 시작하지 못한다(문서). `file://`로 바꿔 바깥 연결 0을 확인했다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 주의점: 가격표 요청은 공개 JSON GET이라 세션 내용은 실리지 않지만, 사내망에서는 시작할 때마다 바깥 연결이 생기고 막히면 경고·대체 동작이 생긴다. 패턴은 [[cautions]]의 "시작할 때 가격표를 받는 것". [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]

다른 섹션: Verdict, Price table requests, Related.

## Verdict

- (판정) 위키에서 LiteLLM을 직접 실행해 평가한 원문은 없다. 근거는 다른 도구 안에서 본 가격표 요청과 내장 스냅숏뿐이라 게이트웨이·SDK로서의 판정은 하지 않는다. 실측한 게이트웨이는 [[bifrost]]다([[llm-gateway]]). [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) 가격표는 막혀도 계산이 이어졌다: [[headroom]] 안에서 `import litellm`이 GitHub raw `main`의 `model_prices_and_context_window.json`을 받으려다 막히자 `Falling back to local backup.`으로 계속 동작했고, [[agentsview]]는 같은 JSON을 막아도 바이너리 내장 스냅숏으로 손 계산과 맞는 비용을 냈다. 자기 가격표를 쓰는 bifrost는 못 받으면 시작하지 못한다(문서 기준). [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (판정) install_risk medium(다른 도구 안에서 관찰한 동작 기준): 기준 2의 "실행 때 `main`에서 받아 쓰는 것". `import litellm`만으로 GitHub raw `main`의 가격표를 받으려 한다(공개 JSON GET, 세션 내용 없음). litellm 자신의 cautions 항목은 없고, [[cautions]]의 "시작할 때 가격표를 받는 것" 패턴과 headroom 경로를 다룬 [[cautions-medium]] 101번에 나온다. headroom에서는 `HEADROOM_OFFLINE=1`일 때 이 요청이 없었다. 직접 설치·실행했을 때의 다른 동작은 모른다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다. 의존성으로 들어온 크기만 있다: headroom `[proxy]` 가상환경 610MB 중 litellm 1.111.1이 140MB로 가장 컸다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Price table requests

| 도구 | 받는 것 | 못 받으면 | 끄는 법 | 원문 |
| --- | --- | --- | --- | --- |
| [[headroom]] | LiteLLM `model_prices_and_context_window.json`(`import litellm` 때) | 경고 후 로컬 백업으로 계속 | `HEADROOM_OFFLINE=1`(headroom 경로) | 2026-12-01-headroom |
| [[agentsview]] | LiteLLM JSON + pydantic genai-prices `data.json`(서버 시작 때) | 내장 LiteLLM 스냅숏으로 계산 | 서버 설정 못 찾음, 사용량 명령 `--offline` | 2026-12-01-agentsview |
| [[bifrost]] | `getbifrost.ai/datasheet`(약 635KB), `/datasheet/model-parameters`(약 333KB) | 시작하지 못함(문서) | `framework.pricing.pricing_url`·`model_parameters_url`에 `file://` | 2026-12-01-bifrost |

- agentsview 문서는 가격표 출처를 LiteLLM과 OpenRouter라고 하는데, 이번에 시도된 것은 LiteLLM과 pydantic genai-prices였다. OpenRouter 카탈로그를 받는지는 확인하지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- Headroom 기본값(오프라인 변수 없음)의 시작 요청은 PyPI 업데이트 확인, GitHub raw의 LiteLLM 가격표, Hugging Face 모델 파일 미리 받기였다(sandbox-exec로 차단해 관찰). [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[headroom]] — 핵심 의존성, `import litellm` 때 가격표 요청.
- [[agentsview]] — 비용 계산의 가격표와 내장 스냅숏.
- [[bifrost]] — 자기 가격표를 받는 게이트웨이.
- [[llm-gateway]] — 게이트웨이 개념.
- [[open-code-review]] — 로컬 LiteLLM 제공자 목록.
- [[decepticon]] — 구독 OAuth 핸들러를 붙인 LiteLLM 프록시(토큰 파일 마운트, 헤더 흉내).
- [[cautions]] — 시작할 때 가격표를 받는 도구 패턴.
