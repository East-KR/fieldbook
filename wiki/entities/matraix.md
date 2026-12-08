---
name: matraix
description: MatrAIx(MatrAIx-Persona-8B). 83억 개 페르소나 레코드(이름의 8B, 모델 파라미터 아님)를 LLM 에이전트로 띄워 설문·AI 챗봇·웹·앱 네 환경에서 과제를 돌리는 가상 사용자 평가 인프라와, 공개 데이터 Persona 1M(1,290개 범주 속성, 60% 실제 기록 기반, 비상업 연구용). 로컬 모델로 돌리는 법, 모델 이름에 따른 키 요구, 데이터의 쏠림을 알고 싶을 때 읽는다.
aliases: ["MatrAIx", "MatrAIx-Persona-8B", "Matraix", "matraix", "Persona 8B", "Persona 1M", "MatrAIx_Persona_1M", "MatrAIx_Persona_1M_Public_Release", "matraix smoke", "matraix run", "harbor"]
metadata:
  type: tool
  repo: MatrAIx-ai/MatrAIx-Persona-8B
  homepage: https://matraix.ai/
  license: MIT
  tags: [AI, 페르소나, 합성 데이터, LLM 평가, 로컬 LLM]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-08-personas]
  goals: [llm-app, fe-qa]
  use_when: "설문·온보딩·챗봇 흐름을 여러 집단의 가상 사용자로 미리 돌려 답 형식이 깨지거나 이탈하는 곳을 보고 싶을 때. 연구·비상업 용도일 때."
  avoid_when: "상용 제품 테스트에 Persona 1M을 쓰려 할 때(비상업 연구용), 대표 표본이 필요할 때(README도 아니라고 함), 페르소나 수백 명을 유료 모델로 돌릴 예산이 없을 때(한 명당 입력 8천 토큰 이상)."
  install_risk: medium
  cost: "가상환경 1.0GB(의존성 내려받기 5분 6초), 설문 과제 6명 4분 13초(로컬 Qwen3 8B), 페르소나 한 명당 입력 8,013~8,505·출력 262토큰"
  evidence: one-run
---

## Current picture

- 가상 사용자 평가 인프라다. 페르소나 레코드를 LLM 에이전트로 띄워 설문(Survey)·AI 챗봇·웹·앱(macOS·iOS 포함) 네 환경에서 재현 가능한 과제를 돌리고 집단별로 결과를 모은다. 코드 MIT, 2026-12-08 기준 스타 약 2,136, 저장소 생성 2026-07-31, 기본 브랜치 마지막 커밋 3633d8d(2026-09-09). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 이름의 8B는 83억 개 페르소나 레코드(Persona 8B)다. 기술 보고서 "MatrAIx: Simulating the World with 8.3 Billion Persona Agents"(arXiv 2608.04205, 2026-08-04). README는 실제 사람의 증거를 대신하지 않는다고 밝힌다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Persona 1M: 999,847명, 1,290개 범주 속성(평균 656개 채워짐), 10개 Parquet 샤드 4.17GB, 속성이 4비트로 묶여 있어 `datasets`로는 못 열고 pyarrow로 풀어야 한다. 599,847명(60%)은 위키·아마존 리뷰·Stack Overflow 설문·GSS·PRISM·자체 설문에서 속성을 뽑았고 400,000명은 합성. 비상업 연구용(저장소 MIT는 데이터에 적용되지 않음). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 직접 해 본 것: 저장소 안 `uv venv`로 설치, 키 없는 `matraix smoke` 통과, 로컬 Qwen3 8B로 설문 과제 6명(저소득 25~44세 집단) 실행 → 4명 성공·2명 `ValueError`(`answer.questionId is required`), 4분 13초. 답한 4명 모두 `q0_use_free_wont_pay`·관심도 4로 지역이 달라도 같았다(1회). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 가장 중요한 주의점: 페르소나 모델 클라이언트(`packages/playground/src/playground/model_client.py` `build_json_client`)는 `anthropic/`, `openai/`, `gemini/`, `openrouter/` 등 정해 둔 접두사 밖의 이름(예: `ollama_chat/qwen3:8b`)을 모두 Anthropic 클라이언트로 보내 `ANTHROPIC_API_KEY or CLAUDE_API_KEY is required` 오류를 낸다. 키를 환경변수에서 찾으니 `env -i`와 가짜 HOME으로 돌렸다. [source: 2026-12-08-personas | as-of: 2026-12-08]

다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 설문 과제는 로컬 모델로 끝까지 돌고 페르소나별 답·실패가 한 표로 모여, 흐름을 집단별로 미리 돌려 보는 틀로 쓸 만하다. 다만 작은 모델은 답 JSON 필드를 빼먹고(6명 중 2명), 지역이 달라도 같은 답을 냈다(1회). [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) install_risk medium: 저장소 안 가상환경 1.0GB(claude-agent-sdk 168.7MiB, litellm 49.3MiB 포함), 모델 이름에 따라 Anthropic 키를 찾고, LiteLLM이 시작할 때 raw.githubusercontent.com에서 가격표를 받으려 한다(실패하면 내장 사본). 웹·앱 과제는 Docker가 필요하다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) 데이터는 대표 표본이 아니다: 미리보기 999명 중 한국어 모국어 5명, 지역 보정에서 북미가 목표 4.8% → 실제 18.8%. 한국 사용자 분포가 필요하면 [[nemotron-personas]]가 맞다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## How to run

- 설치: `git clone --depth 1 https://github.com/MatrAIx-ai/MatrAIx-Persona-8B.git` → `uv venv --python 3.12 .venv && VIRTUAL_ENV=.venv uv pip install -e .`(setuptools `pyproject.toml`, `setup.py`·설치 훅 없음). 105개 패키지, 내려받기 5분 6초. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 스모크(키·Docker 없이): `matraix smoke application/tasks/example-survey_product-feedback` → `Smoke: ok`, `Mode: fake · personas 1 · calls 1 · cost $0`. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 로컬 모델(Ollama)로 설문 과제: `application/scripts/generate_application_job.py --task application/tasks/example-survey_product-feedback --execution-mode auto --sample-size 6 --seed 7 --model-name openai/qwen3:8b --job-name fb-local-qwen2` → `OPENAI_BASE_URL=http://127.0.0.1:11434/v1 OPENAI_API_KEY=local-dummy MATRIX_SURVEY_TASK_PATH=application/tasks/example-survey_product-feedback matraix run -c configs/jobs/application-task-job-recipe/example-survey-product-feedback-economic-motivation-n6.yaml`. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 실행 래퍼는 `env -i`에 PATH(가상환경), 가짜 HOME, `NODE_EXTRA_CA_CERTS`, `LITELLM_TELEMETRY=False`, `DO_NOT_TRACK=1`만 넘겼다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Observed results

- 결과 표: Trials 4, Exceptions 2, Mean 0.667, Reward 1.0 ×4, ValueError ×2, Total runtime 4m 13s, 결과는 `jobs/fb-local-qwen2/result.json`. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 미리보기 표본 999명 중 156명이 12세 이하(합성 150, 위키 6)이고 일부는 직무 칸에 Design·Research·Sales / GTM이 붙어 있었다. 나이는 UN WPP 2024에 맞춰 보정해서 어린이가 많은 것은 의도다. README는 실제 설문 기록 중 18세 미만(508개 중 153개)을 지웠다고 한다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 개발용 페르소나 `persona_0001`은 동유럽·러시아어 모국어인데 문화 배경이 "Collectivist (East Asian)"였다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Limits and gotchas

- 1,290개 속성을 프롬프트에 풀어 넣어서 페르소나 한 명당 입력이 8천 토큰을 넘는다. 유료 모델로 수백 명을 돌리면 비용이 커진다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 클론 안에 과제 설정(`configs/jobs/application-task-job-recipe/…-economic-motivation-n6.yaml`)과 실행 결과(`jobs/`)가 생긴다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 웹·앱 과제, Playground 화면, Persona 1M 전체 다운로드는 해 보지 않았다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Security and privacy

- 모델 이름이 정해 둔 접두사 밖이면 Anthropic 키를 환경변수(`ANTHROPIC_API_KEY`, `CLAUDE_API_KEY`)에서 찾는다. 키 없는 환경에서 돌릴 때는 `env -i`로 감싼다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- LiteLLM이 시작할 때 모델 가격표를 바깥에서 받으려 한다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Use cases

- 온보딩 설문·요금제 선택 화면을 과제로 만들어 집단별로 돌리고 답 형식이 깨지거나 이탈하는 집단을 미리 본다(설문 과제만 해 봄). [source: 2026-12-08-personas | as-of: 2026-12-08]

## Related

- 개념과 다른 데이터셋 비교: [[persona-simulation]], [[nemotron-personas]]. [source: 2026-12-08-personas | as-of: 2026-12-08]
