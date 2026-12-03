---
name: llm-evals
description: LLM 출력 평가. 정답 문자열 대신 출력이 지켜야 할 조건(스키마, 금지어, 포함어, 유사도)을 적고 프롬프트·모델을 바꿔 같은 조건으로 채점하는 방식. promptfoo로 키 없이 만든 프롬프트 회귀 테스트·CI 게이트·운영 로그 사후 검사·레드팀 설정, 스킬·페르소나 효과를 같은 과제 두 세션으로 잰 방법(Ponytail, agency-agents), LLM 리뷰 결과를 스크립트로 검증한 방법(open-code-review), 채점 모델 둘로 위키 대 원문 분석가를 비교한 벤치마크 설계(knowledge-wiki, 문서로만)를 볼 때 읽는다.
aliases: ["LLM 평가", "LLM eval", "LLM evals", "evals", "프롬프트 평가", "프롬프트 회귀 테스트", "prompt regression test", "어서션", "assertion", "모델 채점", "LLM-as-judge", "llm-rubric", "레드팀", "red team", "스킬 효과 재기", "same-task comparison"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, LLM 평가, CI, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-01-promptfoo, 2026-12-01-agency-agents, 2026-12-01-ponytail, 2026-12-01-open-code-review, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-legacy-modernization-agents, 2026-12-02-knowledge-wiki]
---

## Current picture

- 위키에서 LLM 출력을 평가한 방식은 셋이다: [[promptfoo]]로 프롬프트 출력에 조건(어서션)을 걸어 채점, 같은 모델 새 세션 두 개에 같은 과제를 주고 한쪽만 규칙 파일을 읽혀 결과를 비교([[ponytail]], [[agency-agents]]), LLM이 쓴 리뷰 결과를 스크립트로 검증([[open-code-review]]). [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- promptfoo(해 봄, 키 없이): aria-label 프롬프트 2개 × 프로바이더 3개 × 테스트 5개 = 30케이스를 약 1.2초에 돌려 9 통과 / 21 실패, exit=100. 응답은 손으로 쓴 고정 답이라 모델 비교가 아니라 어서션 동작 확인이었다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 어서션마다 다른 실수를 잡았다: `is-json`(JSON Schema)은 코드 블록과 남는 필드, `javascript`는 역할 단어 "버튼", `icontains`는 대상 누락, `not-regex`는 마침표·이모지, `rouge-n`은 맥락과 맞지 않는 동사. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 어서션도 틀린다: 이모지 정규식이 ✏️(U+270F, BMP)를 놓쳤다. 일부러 틀린 답(fixtures, echo 로그)을 섞어 두면 어서션의 빈틈이 드러난다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 결정적 검사와 모델 판단의 분담: promptfoo는 결정적 어서션(`contains`, `regex`, `is-json`, `javascript`, `rouge-n`)을 로컬에서, 모델 채점(`llm-rubric`, `similar`, `factuality`)을 채점 모델로 한다. open-code-review가 파일 선별은 CLI로, 지적은 LLM으로 나누는 것과 같은 구조다. 모델 채점은 키가 없어 돌리지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 같은 과제 두 세션 비교(각 1회): Ponytail 규칙은 같은 네이티브 기능을 고르고 코드만 줄였고(추가 63 대 33줄), agency-agents Frontend Developer 페르소나는 핵심 설계와 axe 위반 0건이 같고 코드·시간·토큰만 늘었다(줄 +45%, 시간 +49%, 토큰 +18%). 1회 비교라 우연일 수 있다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- LLM 리뷰 결과 검증: open-code-review 위임 결과 JSON은 CLI가 검증하지 않아 preview JSON과 대조하는 스크립트로 빠진 파일·줄 범위·enum 값을 확인했고(커버리지 8/8), 지적 가운데 XSS 2건은 브라우저에서 재현했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 스킬 결과를 정답 목록(심은 문제)과 결정적 도구(axe-core 4.14.0, headless Tab·포커스·scrollWidth)로 맞춰 보는 방법: [[knowledge-work-plugins]] code-review는 심은 문제 8/8, accessibility-review는 axe 위반 4종을 포함하고 axe가 못 잡은 키보드·색 문제를 더 찾았으며, 감사가 추론한 포커스·리플로를 headless로 확인했다. 1회씩이라 반복 측정은 열린 질문. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 가장 중요한 주의점(promptfoo): `promptfoo view`는 모든 인터페이스에 인증 없는 API로 열리고, `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 "telemetry disabled" 이벤트 1건을 보내며, 레드팀 원격 생성은 프롬프트 템플릿 전체를 promptfoo 서버로 보낸다. 모델 채점의 기본 채점기는 환경의 자격 증명으로 고른다. 순위는 [[cautions]]. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 독립된 증거: [[legacy-modernization-agents]] 문서는 "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며 검증으로 내세우면 안 된다"고 하고, 이름 보존 parity 같은 결정적 점수가 "1.00이어도 틀린 변환일 수 있다"고 스스로 적는다(문서로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 위키 대 원문 벤치마크(문서로만, [[knowledge-wiki]]): 답 키가 있는 질문 21개, 실행 27번, 채점 모델 둘의 평균과 95% 구간, 비용은 답 하나 목록가. 위키의 Haiku 5.5 91.9 ± 0.7($0.0056) 대 원문의 Sonnet 5.5 92.8 ± 0.5($0.086)(프로젝트 자체 측정). 질문·답 키가 레포에 없어 재현할 수 없고, 벤치마크는 예전 프롬프트 문구로 돌았다. 노트북은 추출·답·채점·답 키까지 "공개되지 않음" 같은 거짓 부재 주장을 했다며 부재 주장은 가설로 다루라고 한다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

다른 섹션: Prompt regression tests, CI gates, Red team, Comparing rule and persona effects, Checking LLM review output, Security, Not checked, Deterministic scores and independent evidence, Wiki versus source benchmark, Related.

## Prompt regression tests

- 설정은 `promptfooconfig.yaml`의 `prompts`, `providers`, `tests`(`vars`, `assert`, `description`), `defaultTest`. 모든 조합을 돌려 `~/.promptfoo/promptfoo.db`에 쌓고 `promptfoo view`가 행=테스트, 열=프로바이더 × 프롬프트 매트릭스로 보여 준다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 키 없이 채점하는 길: JS 프로바이더(`callApi(prompt, context)`로 앱 함수를 감쌈), 직접 만든 OpenAI 호환 가짜 서버(`apiBaseUrl`, `apiKeyRequired: false`), `echo` 프로바이더. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `metric`으로 이름(format, a11y, content, similarity)을 붙이면 지표별 점수로 집계되고, `javascript` 어서션이 돌려준 `reason`이 뷰어에 그대로 나온다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `rouge-n`(threshold 0.75)은 공백으로 토큰을 나눠 짧은 한국어 레이블의 오프라인 유사도로 썼다. 규칙 함수 출력 3개가 기준 레이블과 0.67로 떨어졌다. (추정) 조사가 붙으면 다른 토큰이 되므로 긴 한국어 문장에서는 점수가 낮게 나올 수 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 운영 로그 사후 검사: 프롬프트 `'{{logged_output}}'`, 프로바이더 `echo`로 가상의 운영 로그 4건을 모델 호출 없이 검사해 1 통과, 3 실패(대상 누락, 역할 단어 "버튼", 앞에 "Sure!"가 붙어 JSON 아님)를 찾았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) 레거시 jQuery 코드를 바닐라 JS·React로 옮기는 프롬프트를 `not-contains` `$(`, `contains`/`regex`로 `addEventListener`·`classList`, `javascript` 어서션의 파서로 검사한다([[legacy-modernization]]). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## CI gates

- 실패가 하나라도 있으면 종료 코드 100(`PROMPTFOO_FAILED_TEST_EXIT_CODE`로 바꿈), 통과율 기준은 `PROMPTFOO_PASS_RATE_THRESHOLD`. `CI=true ... --filter-providers fake-careful --filter-prompts v2 -o results/ci.junit.xml`은 5/5 통과, exit=0. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Node API: `node:test` 안에서 `promptfoo.evaluate(...)` 후 `toEvaluateSummary()`의 `stats.failures`를 검사했다(`successes` 2, `failures` 0). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) 공식 GitHub Action `promptfoo/promptfoo-action@v1`로 PR에서 바뀐 프롬프트의 전후 비교를 댓글로 남긴다. 모델 키가 필요해 해 보지 않았다. PR 게이트 일반은 [[code-review]]. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Red team

- 플러그인이 공격 입력을 만들고 전략이 변형한 뒤 대상에 보내 모델로 채점한다. 키 없이 된 것은 직접 쓴 공격 문장(`intent`)과 단순 변형 전략(`base64`, `leetspeak`)의 로컬 생성 6개까지다. `hijacking`·`prompt-extraction`은 원격 생성이나 키가 필요했고, `redteam eval`(실행·채점)은 돌리지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) 사용자 입력(상품명, 리뷰)이 프롬프트에 들어가는 화면은 그 변수를 `injectVar`로, 알려진 공격 문장을 `intent`로 넣는다. 사내 시스템 프롬프트를 쓸 때는 `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true`부터 정한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Comparing rule and persona effects

- 방법: 같은 모델(Claude Opus 5.5)의 새 하위 세션 두 개에 같은 과제를 같은 문장으로 주고 한쪽만 규칙 파일을 읽고 따르게 한 뒤, 추가 줄 수·headless 확인·axe-core 결과·세션 시간·토큰을 비교한다. 스크립트는 `work/agency-agents/scripts/behave.py`, `diffstat.py`. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[ponytail]]: 사내 Button·Input이 있는 작은 React 화면에서 두 쪽 모두 `<Input type="date">`와 네이티브 `<dialog>`를 골랐고 코드 양만 달랐다(추가 63 대 33줄). README의 "335줄 대 10줄"은 이 조건에서 재현되지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[agency-agents]]: 접근성 정렬 DataTable 과제에서 두 쪽 모두 네이티브 `<table>`, `<th scope="col">` 안 `<button>`, `aria-sort`, `role="status"`를 골랐고 axe 위반 0건이었다. 페르소나 쪽만 덤(행 머리글, 스크롤 상자, 검색어 지우기)이 붙어 추가 줄 150 대 217, 세션 142.8초 대 212.9초, 토큰 63,503 대 74,887. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 한계: 두 비교 모두 과제당 1회다. agency-agents 쪽은 과제 문장이 이미 "키보드와 스크린리더"를 요구했고, 페르소나를 실제 서브에이전트로 띄우지 않고 세션이 파일을 읽어 따랐다. 효과인지 우연인지 가르려면 같은 조건으로 5회 이상 돌려야 한다는 것이 두 원문의 정리다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Checking LLM review output

- [[open-code-review]] 위임 결과(`result.json`의 `path`, `content`, `start_line`, `end_line`, `category`, `severity`)는 OCR이 받지도 검증하지도 않는다. `delegate preview --format json`과 대조하는 `tools/check_delegate_result.py`로 빠진 파일, 줄 범위, enum 값을 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 심은 문제 6종은 모두 critical이나 high로 잡혔고, XSS 2건은 브라우저에서 재현해 지적이 맞는지 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- LLM 리뷰의 빈틈: `/ponytail-review`는 한쪽의 모달 닫은 뒤 포커스 유실을 줄 번호와 함께 찾았지만 같은 문제가 있는 다른 쪽에는 "Looks good. Ship."을 냈다. headless 브라우저 테스트로 보완해야 한다는 것이 원문의 판단이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 스킬을 새 하위 세션에 SKILL.md·입력만 주고 돌린 뒤 심은 문제 목록과 맞췄다: [[knowledge-work-plugins]] engineering code-review 8/8(162.9초, 토큰 63,025). design accessibility-review는 axe-core 위반 4종을 모두 포함했고, 스킬 본문의 WCAG 표 오류(`2.5.5`는 AAA)를 하위 세션이 짚었다. 스크립트 `work/knowledge-work-plugins/scripts/axe_check.py`, `verify_predictions.py`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 명세 리뷰도 심은 빈틈으로 잴 수 있다: [[elephant-goldfish-model]] 1라운드 Goldfish 2명이 합성 명세에 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 모두 짚었다(1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Security

- [[promptfoo]] `promptfoo view`는 바인드 주소 옵션 없이 모든 인터페이스에 열리고(`/api/results`, `POST /api/eval/job` 인증 없음), `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 `feature_used: telemetry disabled` 1건을 보내며, debug 로그에 변수가 들어간 프롬프트 전체가 남는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 문서상 현재 폴더의 `.env`를 자동으로 읽고, 모델 채점의 기본 채점기를 환경의 자격 증명(OpenAI, Anthropic, Gemini, Codex 로그인 등)으로 고른다. `--grader`나 `defaultTest.options.provider`로 명시한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 바깥 요청은 `NODE_OPTIONS="--require egress-guard.cjs"`로 기록하고 막았다(직접 만든 스크립트). 실제로 나간 요청은 없다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Not checked

- 확인 못 함: 모델 채점 어서션과 실제 모델 출력 변동(`--repeat`)의 영향, `redteam eval` 채점, 원격 생성 공격 문장의 품질과 한국어. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 확인 못 함: 같은 과제 비교를 5회 이상, 접근성을 말하지 않은 과제, 더 약한 모델이나 다른 에이전트로. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Deterministic scores and independent evidence

- [[legacy-modernization-agents]] 문서의 입장: "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며 검증으로 내세우면 안 된다." 동등성은 돌릴 수 있는 원본이나 기록된 입력·출력·초기 상태로만 확인한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 결정적 점수 설계 예: [[legacy-modernization-agents]] parity(이름 보존 4축 가중, 주석만 남으면 반점, 축 전체 손실은 실패, 손으로 옮긴 코드로 기준 0.75 보정: 충실 1.00·0.95, 문단·필드·CALL 누락 0.27). 수리 후보는 다시 쟀을 때 다른 축을 잃지 않고 나아진 경우만 채택. "1.00이어도 틀린 변환일 수 있다"고 스스로 적는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Wiki versus source benchmark

- 설계(문서에 따르면): 답 키가 있는 질문 21개, 실행 27번, 채점 모델 둘의 평균과 ± 95% 구간, 비용은 답 하나 목록가. 비교 기준선은 같은 도구·같은 읽기 규칙으로 원문 텍스트 스토어를 읽는 별도 분석가(`baseline_system.md`)이고, 위키 분석가의 프롬프트를 물려받지 않게 따로 뒀다. [[knowledge-wiki]] [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 결과(프로젝트 자체 측정, 재현 안 함): 위키의 Haiku 5.5 91.9 ± 0.7($0.0056), 원문의 Sonnet 5.5 92.8 ± 0.5($0.086), 위키의 Sonnet 5.5 92.6 ± 0.6($0.064), 원문의 Haiku 5.5 88.9 ± 0.6($0.0066). 채점 모델별로 위키의 Haiku 93.7·90.2, 원문의 Sonnet 94.5·91.1. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 노트북은 미리 써 둔 보류 질문 6개(한 문서 3, 여러 문서 3)를 위키와 원문에 번갈아 묻고 "6개는 표본이지 벤치마크가 아니다"라고 밝힌다. 질문·답 키는 레포에 없고 벤치마크는 두 프롬프트의 예전 문구로 돌았다(분석가가 "Not in the data room"으로 답함). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 부재 주장: 노트북에 따르면 추출·답·채점, 그리고 답 키까지 "공개되지 않음" 같은 거짓 부재 주장을 했다. 설계 규칙 "부재 주장은 가설로 다뤄라"가 여기서 나왔다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Related

- [[promptfoo]] — 프롬프트 × 프로바이더 × 테스트를 어서션으로 채점하는 CLI·Node 라이브러리.
- [[ponytail]], [[agency-agents]] — 같은 과제 두 세션 비교로 효과를 잰 스킬과 페르소나.
- [[open-code-review]] — 위임 리뷰 결과를 스크립트로 검증한 사례.
- [[code-review]] — PR 게이트와 LLM 리뷰의 빈틈.
- [[agent-skills]] — 스킬 효과 재기.
- [[llm-gateway]] — 평가 도구를 OpenAI 호환 주소로 붙이는 자리.
- [[cautions]] — promptfoo 뷰어 노출, 텔레메트리, 레드팀 원격 생성, 자격 증명.
- [[knowledge-work-plugins]] — 스킬 결과를 심은 문제·axe-core·headless와 맞춘 사례.
- [[elephant-goldfish-model]] — 명세에 심은 빈틈 3/3을 찾은 Goldfish 리뷰.
- [[legacy-modernization-agents]] — 모델이 만든 기대값은 증거가 아니라는 입장과 parity 점수.
- [[knowledge-wiki]] — 채점 모델 둘로 위키 대 원문 분석가를 비교한 벤치마크(문서로만).
