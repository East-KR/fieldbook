---
name: llm-evals
description: LLM 출력 평가. 정답 문자열 대신 출력이 지켜야 할 조건(스키마, 금지어, 포함어, 유사도)을 적고 프롬프트·모델을 바꿔 같은 조건으로 채점하는 방식. promptfoo로 키 없이 만든 프롬프트 회귀 테스트·CI 게이트·운영 로그 사후 검사·레드팀 설정, 스킬·페르소나 효과를 같은 과제 두 세션으로 잰 방법(Ponytail, agency-agents), LLM 리뷰 결과를 스크립트로 검증한 방법(open-code-review), 채점 모델 둘로 위키 대 원문 분석가를 비교한 벤치마크 설계(knowledge-wiki, 문서로만), 2026-12-04 스킬 묶음 여섯을 같은 예제·과제·기준선으로 잰 결과와 하위 세션 흉내의 한계(이어 쓴 세션의 시간이 누적인지 턴별인지의 CONFLICT, 환경의 다른 스킬 호출, 돌지 않는 훅, 적용되지 않는 에이전트 `model:`·`tools:`, 비교군 경로 이름 오염, 브라우저 허용 같은 조건 차이), 코드만 읽는 LLM UI 리뷰를 렌더링으로 대조하는 법, skill-creator 평가 형식과 트리거 평가를 볼 때 읽는다.
aliases: ["LLM 평가", "LLM eval", "LLM evals", "evals", "프롬프트 평가", "프롬프트 회귀 테스트", "prompt regression test", "어서션", "assertion", "모델 채점", "LLM-as-judge", "llm-rubric", "레드팀", "red team", "스킬 효과 재기", "same-task comparison", "하위 세션 흉내", "sub-session emulation", "트리거 평가", "skill-creator eval", "grading.json", "숨은 의도 채점"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, LLM 평가, CI, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-promptfoo, 2026-12-01-agency-agents, 2026-12-01-ponytail, 2026-12-01-open-code-review, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-legacy-modernization-agents, 2026-12-02-knowledge-wiki, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills, 2026-12-04-claude-plugins-official, 2026-12-04-vercel-agent-skills, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-emilkowalski-skills, 2026-12-04-shadcn-skills]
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
- 같은 과제 비교가 2026-12-04에 공통 실험대 하나(`order-admin` 예제, 과제 1·2, 세션 규칙, 기준선, `behave.py`·`diffstat.py`)로 모였다: 스킬 목록만 준 세션([[mattpocock-skills]], [[karpathy-skills]], [[addyosmani-agent-skills]]), 부트스트랩을 붙인 세션([[superpowers]]), `/명령`으로 부른 세션(addyosmani `/spec`), 리뷰·QA 스킬([[gstack]]), 디자인 지침 A/B([[anthropic-skills]]). 모두 과제당 1회이고, 결과 표는 [[agent-skills]]의 Same bench comparison. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 하위 세션 흉내는 실제 런타임과 다르다: 같은 하위 세션을 SendMessage로 이어 쓰면 Agent 결과의 시간·도구 호출·토큰이 첫 시작부터 누적되고(karpathy-skills 과제 2 보고 171.3초 대 한 턴 74.7초), 하위 세션이 환경의 다른 스킬(`code-review`)을 스스로 불러 '스킬 없는' 비교군이 오염됐으며(gstack), 훅은 돌지 않았다. 기준선 과제 2 시간 109.7초가 누적값인지는 원문끼리 CONFLICT다. 세부는 Sub-session emulation limits. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 가장 중요한 주의점(promptfoo): `promptfoo view`는 모든 인터페이스에 인증 없는 API로 열리고, `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 "telemetry disabled" 이벤트 1건을 보내며, 레드팀 원격 생성은 프롬프트 템플릿 전체를 promptfoo 서버로 보낸다. 모델 채점의 기본 채점기는 환경의 자격 증명으로 고른다. 순위는 [[cautions]]. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 독립된 증거: [[legacy-modernization-agents]] 문서는 "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며 검증으로 내세우면 안 된다"고 하고, 이름 보존 parity 같은 결정적 점수가 "1.00이어도 틀린 변환일 수 있다"고 스스로 적는다(문서로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 위키 대 원문 벤치마크(문서로만, [[knowledge-wiki]]): 답 키가 있는 질문 21개, 실행 27번, 채점 모델 둘의 평균과 95% 구간, 비용은 답 하나 목록가. 위키의 Haiku 5.5 91.9 ± 0.7($0.0056) 대 원문의 Sonnet 5.5 92.8 ± 0.5($0.086)(프로젝트 자체 측정). 질문·답 키가 레포에 없어 재현할 수 없고, 벤치마크는 예전 프롬프트 문구로 돌았다. 노트북은 추출·답·채점·답 키까지 "공개되지 않음" 같은 거짓 부재 주장을 했다며 부재 주장은 가설로 다루라고 한다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 2026-12-04 둘째 묶음에서 흉내의 한계가 더 드러났다: 이어 쓴 세션의 Agent 결과가 누적인지 턴별인지 원문끼리 어긋나고(CONFLICT, Sub-session emulation limits), 플러그인 에이전트의 `model:`·`tools:` 제한은 적용되지 않으며, 스킬 없는 비교군의 경로 이름에 도구 이름이 있으면 기준선이 오염될 수 있고(emilkowalski-skills), 브라우저 허용 여부 같은 조건 차이가 결과를 가른다(taste-skill). 코드만 읽는 LLM UI 리뷰는 맞힌 수와 함께 렌더링해야 보이는 것을 놓친 수를 따로 센다(web-design-guidelines: 세부는 맞히고 390px 넘침 세 건은 모두 놓침). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

다른 섹션: Prompt regression tests, CI gates, Red team, Comparing rule and persona effects, Sub-session emulation limits, Skill evaluation tooling, Checking LLM review output, Security, Not checked, Deterministic scores and independent evidence, Wiki versus source benchmark, Related.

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

- 같은 실험대(`work/_skills-bench`, 과제 1, `behave.py`, `diffstat.py`)로 [[mattpocock-skills]] 스킬 목록 27개를 준 세션과 기준선을 비교: 추가 줄 15 대 11, 코드 12 대 10, headless 날짜 필터 7항목 동일, 52,099 대 49,014토큰. 스킬을 하나도 읽지 않았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 세 번째 비교 축(같은 예제·과제·기준선): 과제 1+2 추가 줄 기준선 63, [[ponytail]] 33, [[addyosmani-agent-skills]] 스킬 목록 138(52+86). 세 쪽 모두 `type="date"`와 네이티브 `<dialog>`를 골랐고 새 의존성 0. addyosmani 쪽만 주문 취소 뒤 포커스를 행으로 옮겼다(headless 21줄 중 1줄 차이). [[karpathy-skills]]는 같은 과제에서 50줄이었다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과정을 바꾼 비교: [[superpowers]] 과제 1은 기준선 28.6초·11줄·테스트 0에서 673.7초(개발자 답 대기 제외)·제품 코드 42줄·`node:test` 9개·설계 54줄·계획 87줄이 됐고 headless 날짜 시나리오 7줄은 같았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 버그 진단 A/B(1회): 같은 주입 버그(필터된 목록의 순번으로 전체 목록을 취소)·같은 틀린 짐작 제보에 스킬 없음과 Superpowers 모두 원인을 찾았다. 차이는 회귀 테스트(0 대 62줄, 실패 확인), 수정 범위(상태 검사 추가 대 원래 코드 복귀), 비용(53.0초 대 135.7초)이었다. 결과물 테스트를 양쪽 수정과 버그 코드에 교차로 돌려 테스트 자체를 검증했다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 모호한 과제의 A/B는 돌리기 전에 "개발자의 숨은 의도"를 파일로 적어 두고(질문이 오면 줄 답 포함) 결과를 그 기준으로 채점했다(`work/karpathy-skills/logs/20-task3-intent.txt`). `CLAUDE.md` 규칙 세션은 숨은 의도 5/5, 규칙 없는 세션은 새 패키지에서 어긋났다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 디자인 지침 A/B: [[anthropic-skills]] frontend-design 세션은 기능을 덜 붙여 코드 167 대 282줄이었고, 분석자가 정한 7항목을 skill-creator 형식(`grading.json` → `aggregate_benchmark.py`)으로 채점하니 86%(6/7) 대 71%(5/7)였다. 규칙 탐지기([[impeccable]])는 세 화면 모두 0건이라 차이를 가려내지 못했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 브라우저 QA 스킬 평가 예: 기준선 diff에 버그 2개(종료일 `<`, 건수 `orders.length`)를 심고 [[gstack]] `/qa`를 시키자 2/2를 원인 줄까지 찾고 커밋 2개(+2/-2)로 고쳤다. 고친 코드는 기준선 blob(`1b13407`)과 같았고 공통 `behave.py` 날짜 시나리오가 기준선과 같아졌다. 첫 답 652.1초·도구 66, 수정 202.3초·도구 22. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 자기 측정의 단서를 적는 예: gstack README는 측정 결과마다 단서(홈그라운드 편향, 탐색용 재생, 후속 실험에서 절차 완주 0/20)를 붙이고 효과가 없던 스킬(`/investigate`, `/cso`)을 지웠다고 밝힌다(재측정 안 함). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 디자인 과제 A/B가 다섯 세션으로 늘었다(같은 문장 "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요", 스킬 없음·frontend-design·[[vercel-agent-skills]]·[[ui-ux-pro-max]]·[[taste-skill]], 각 1회). 표와 원인은 [[agent-skills]]의 Same bench comparison. 같은 스킬도 요청 모양에 따라 갈렸다: ui-ux-pro-max는 넓은 "보기 좋게"에서 +517줄·390px 넘침, 스타일·범위를 정한 README retheme 프롬프트에서 +277줄·넘침 없음(각 1회). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Sub-session emulation limits
- SendMessage로 이어 쓴 하위 세션은 Agent 결과의 `duration_ms`·tool_uses·토큰이 첫 시작부터 누적된다. [[karpathy-skills]] 과제 2 보고값 171.3초, 전사 타임스탬프로 잰 한 턴은 74.7초였다. 턴별 값은 전사 타임스탬프로 잰다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- [[addyosmani-agent-skills]] 원문도 시작 기록과 답 저장 시각으로 같은 누적을 확인했다(보고 347,957ms 중 과제 2 한 턴 약 216초). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- CONFLICT: 2026-12-01-ponytail(2026-12-01) says 기준선(스킬 없음) 세션 시간은 과제 1 28.6초, 과제 2 109.7초다; 2026-12-04-addyosmani-agent-skills(2026-12-04) says 109.7초는 첫 시작부터 끝까지의 누적값일 가능성이 크고 과제 2 한 턴은 약 81.1초다(작업 기록의 추정, 그래서 그 글은 누적값끼리 비교했다); 2026-12-04-karpathy-skills(2026-12-04) says 기준선의 109.7초가 한 턴 값인지 누적값인지 알 수 없다. ponytail 쪽 87.4초도 같은 방식으로 적힌 값이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- SendMessage로 보낸 '개발자 답'은 에이전트 메시지로 표시되어, [[gstack]]이 묻는 설정 질문(learnings 범위, 텔레메트리)의 동의로 받아들여지지 않았다. `/qa`는 답을 이번 실행에만 적용하고 진행했고, `/review`는 질문을 열어 둔 채 끝냈다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 하위 세션이 실행 환경의 다른 스킬(Skill 도구의 `code-review`)을 스스로 불러 '스킬 없는' 비교군이 오염됐다(gstack `/review` 비교 세션). 비교 세션에는 Skill 도구가 없게 해야 한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 흉내에서는 훅(위험 명령 가드, 스킬 contract Stop 훅)이 돌지 않았다. 훅 효과는 실제 Claude Code 세션(프로젝트 범위 설정)에서 봐야 한다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- `<SUBAGENT-STOP>`(하위 에이전트면 이 스킬 무시) 문장이 있어도, 세션 규칙이 "이 프로젝트의 코딩 에이전트"로 시작한 하위 세션은 [[superpowers]] 스킬을 따랐다. 스킬이 스스로 띄우는 하위 에이전트(최종 리뷰어 opus, 255.7초, 87,969토큰)는 예산을 따로 센다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 2026-12-04 묶음의 공통 예제 복사본은 `node_modules`의 `dist`가 빠져 있었다(나중에 원본 복구). 원문마다 다르게 처리했다: mattpocock-skills·superpowers는 하위 세션 전에 복사본을 `npm ci --ignore-scripts`로 고쳤고, karpathy-skills(20.8초·4회 / 14.8초·3회 / 18.2초·4회)와 anthropic-skills(22.4초·5회 / 17.3초·4회 / 33.7초·8회)는 하위 세션의 재설치 몫을 전사 타임스탬프로 재서 뺐으며, addyosmani 스킬 목록 세션은 재설치하지 않고("요청 범위 밖") JSX 변환·메모리 렌더로 우회해 그 과제 1 시간(131.9초, 14회)을 기준선과 비교하지 않았고, gstack 두 세션은 재설치하지 않았다. 같은 날 시간·호출 수 비교는 이 영향을 받았을 수 있다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 하위 세션이 "프로젝트 폴더 밖 금지" 규칙을 어기고 확인용 스크립트를 세션 임시 폴더에 썼다(mattpocock-skills `diagnosing-bugs`, karpathy-skills 과제 3 두 세션, [[cautions-low]] 259번). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 어떤 SKILL.md를 읽었는지는 파일 atime으로 본다: 미리 `touch -a -t 202601010000`으로 과거로 돌려 두면 첫 읽기 시각이 남는다(macOS APFS). 같은 초에 커밋한 추적 파일은 다음 `git status`가 atime을 한꺼번에 바꾼다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 하위 세션 기본 지침에 이미 "don't gold-plate"가 있어 규칙 없는 쪽도 어느 정도 절제했고, 구현 전 질문은 세 세션 모두 0번이었다(karpathy-skills, 질문으로 멈출 수 있는 대화형 세션에서 다시 봐야 함). 영어 규칙·스킬을 읽은 세션은 한국어 요청에 영어로 답했다(karpathy-skills 추정, anthropic-skills 1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- CONFLICT: 2026-12-04-vercel-agent-skills(2026-12-04) says SendMessage로 이은 세션의 Agent 결과는 누적값이었다(리뷰 세션 누적 351.3초·14회·107,011토큰, 전사 타임스탬프로 잰 이어진 턴 83.4초·5회); 2026-12-04-claude-plugins-official(2026-12-04) says 이어 쓴 세션은 개발자 답을 기다린 시간까지 누적된다(feature-dev 누적 438.8초 대 네 턴 합 342.6초, review-pr 누적 965.1초 대 턴 합 922.2초); 2026-12-04-emilkowalski-skills(2026-12-04) says 이번 이어 쓰기에서는 `duration_ms`·`tool_uses`가 턴별 값이었고(S1 둘째 턴 160,015ms·4번, 전사 타임스탬프 160.0초와 일치) `subagent_tokens`만 누적처럼 늘었다(89,420 → 117,582). 위의 karpathy-skills·addyosmani-agent-skills 줄(누적)과도 어긋난다. 어느 쪽인지 정하지 말고 턴 값은 전사 타임스탬프로 맞춰 본다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 플러그인 에이전트를 "에이전트 파일 본문을 지시문으로 앞에 붙여 일반 서브에이전트를 띄우라"로 흉내 내면 앞머리의 `model:`(sonnet·haiku)·`tools:` 제한이 적용되지 않는다. 하위 세션이 띄운 서브에이전트의 토큰은 Agent 결과 숫자에 들어가지 않아 전사(`subagents/*.jsonl`)로 따로 쟀다. 명령이 시키는 서브에이전트 절차를 세션이 건너뛸 수 있다(feature-dev 탐색·설계 에이전트, "작은 프로젝트"). 하위 세션이 답을 SendMessage로 기록자 세션에도 보낸 일이 한 번 있었다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 비교군 경로 이름 오염: [[emilkowalski-skills]]의 스킬 없는 세션 경로에 도구 이름(`work/emilkowalski-skills/app-plain`)이 있었고, 그 세션 생각 요약에 "I'm recalling Emil Kowalski's principles"가 나왔으며 결과도 스킬 쪽과 같은 곡선·구조였다. [[taste-skill]] 카페 스킬 없는 세션도 경로가 `work/taste-skill/landing-plain`이었지만 보이는 텍스트·생각 요약에 "taste" 언급은 0건이었다. A/B의 스킬 없는 쪽은 도구 이름이 없는 경로(예: `work/<slug>/arm-a`를 중립 이름의 심볼릭 링크로)에서 돌리는 게 좋다(원문 제안, 다시 돌리지 않음). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 조건 차이가 결과를 가른 예: 관리자 과제의 390px `.sr-only` 밀림을 브라우저 금지인 기준선 두 세션은 놓쳤고, 스킬 스크립트의 headless Chrome을 허용한 [[taste-skill]] 세션은 캡처로 찾아 고쳤다. 디자인 스킬 A/B에서 브라우저 허용은 따로 표시한다. 카페 과제에서는 스킬 쪽 세션 규칙에 관리자 앱용 "확인은 `npx vite build`" 문장이 남아, 빈 폴더 세션이 `npx --yes vite`를 받아 빌드했고 동적 import가 깨지자 `vite.config.js`를 새로 썼다(스킬 없는 쪽은 "빌드 단계 없음"). 과제마다 세션 규칙의 확인 문장도 바꾼다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 같은 세션 규칙을 다르게 읽은 예: "패키지는 `npm install --ignore-scripts`로"를 [[shadcn-skills]] 스킬 없는 세션은 CLI 금지로, 스킬 세션은 스킬 지시가 우선한다고 읽었다. A/B 차이의 일부가 규칙 해석에서 온다. SendMessage로 보낸 개발자 답은 전사에 "Another Claude session sent a message"로 보였지만 세션은 따랐다(gstack 설정 질문에서는 동의로 받아들여지지 않은 것과 다름). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 하위 세션의 규칙 이탈이 둘째 묶음에서도 나왔다: [[taste-skill]] 관리자 세션은 스킬 `shoot.mjs`를 본떠 자기 CDP 스크립트로 Chrome을 띄웠고(포트·headless는 지킴), 카페 세션은 "전체 크기로 보라"는 지침대로 후보 사진 32장을 `curl`로 세션 scratchpad(6.1MB, 프로젝트 밖)에 받았다. [[shadcn-skills]] 스킬 세션은 문서 사본·백업 8개(약 276KB)를 세션 임시 폴더에 썼다. 프로젝트 밖 쓰기는 이제 네 글에서 나왔다([[cautions-low]] 259번). 세션 규칙에 "내려받기·임시 파일도 프로젝트 안 `.tmp/`에만"을 더하는 게 좋다(taste-skill 원문 제안). [[vercel-agent-skills]]·[[ui-ux-pro-max]] 세션은 밖에 쓰지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 사람이 부르는 스킬(`disable-model-invocation`)은 "개발자가 `/이름 인자`를 입력했다"로 흉내 내면 첫 응답 문구("I'm ready…")에 걸리지 않고 바로 돈다. 인자 없이 부르면 한 줄만 답하고 멈추는 스킬이 많다([[emilkowalski-skills]] 21개 중 18개). 같은 세션의 자기 리뷰가 스킬 유무에 따라 Block/승인으로 갈렸는데 판정이 다른 세션에서도 같은지는 확인하지 않았다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 측정 기법 둘: 포트 가드 Node 프리로드(`NODE_OPTIONS=--import=portguard.mjs`)로 배정 밖 포트의 `listen`을 EADDRINUSE로 실패시키면 "다음 빈 포트"를 찾는 도구가 배정 범위로 내려온다(taste-skill 게이트의 consistency가 5200~5230을 건너 5231), listen·fetch 기록도 남는다. Base UI 모달은 Tab 직후 포커스가 모달 밖 `SPAN`·`body`로 찍히고 150ms 뒤 모달 안으로 돌아왔으니 headless 포커스 시험은 키 입력 뒤 잠깐 기다린다(shadcn-skills). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Skill evaluation tooling
- [[anthropic-skills]] skill-creator 평가 형식: `eval-N/<config>/run-K/grading.json`(`expectations[].text|passed|evidence`, `summary.pass_rate`), `timing.json`(`total_tokens`, `total_duration_seconds`), `aggregate_benchmark.py` → `benchmark.json`/`.md`, `generate_review.py --static`. SKILL.md는 `run-K/` 단계를 적지 않아 문서대로 두면 오류 없이 빈 집계가 나오고, `benchmark.md`는 "3 runs each"를 고정 출력한다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 트리거 평가(`run_eval.py`)는 `claude -p --output-format stream-json --include-partial-messages`로 첫 `Skill`/`Read` 도구 호출에 임시 명령 이름이 나오는지 본다. 설명 최적화는 질문 20개를 60/40으로 나누고 질문마다 3회, 최대 5회 반복해 테스트 점수로 고른다(문서·코드, 실행 안 함). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 레포 안 라우팅 평가: [[addyosmani-agent-skills]] `node scripts/run-evals.js --min-rank1 95`는 스킬 설명과 예문의 TF-IDF 코사인으로 1위율을 재고 CI에서 막는다(170 checks, 112/112, 0.05초). 토크나이저가 a-z·숫자만 남겨 한국어 요청은 토큰이 0개이고, 모델이 설명을 읽는 실제 라우팅과는 다르다. 기여자용 Tier 3 행동 평가는 `claude -p --permission-mode acceptEdits`로 돈다(실행 안 함). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Checking LLM review output

- [[open-code-review]] 위임 결과(`result.json`의 `path`, `content`, `start_line`, `end_line`, `category`, `severity`)는 OCR이 받지도 검증하지도 않는다. `delegate preview --format json`과 대조하는 `tools/check_delegate_result.py`로 빠진 파일, 줄 범위, enum 값을 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 심은 문제 6종은 모두 critical이나 high로 잡혔고, XSS 2건은 브라우저에서 재현해 지적이 맞는지 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- LLM 리뷰의 빈틈: `/ponytail-review`는 한쪽의 모달 닫은 뒤 포커스 유실을 줄 번호와 함께 찾았지만 같은 문제가 있는 다른 쪽에는 "Looks good. Ship."을 냈다. headless 브라우저 테스트로 보완해야 한다는 것이 원문의 판단이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 스킬을 새 하위 세션에 SKILL.md·입력만 주고 돌린 뒤 심은 문제 목록과 맞췄다: [[knowledge-work-plugins]] engineering code-review 8/8(162.9초, 토큰 63,025). design accessibility-review는 axe-core 위반 4종을 모두 포함했고, 스킬 본문의 WCAG 표 오류(`2.5.5`는 AAA)를 하위 세션이 짚었다. 스크립트 `work/knowledge-work-plugins/scripts/axe_check.py`, `verify_predictions.py`. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 명세 리뷰도 심은 빈틈으로 잴 수 있다: [[elephant-goldfish-model]] 1라운드 Goldfish 2명이 합성 명세에 심은 빈틈 3개(엑셀 권한, 서버 기간 검증, 상태 복원)를 모두 짚었다(1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 코드만 읽는 LLM UI 리뷰의 정확도 대조: [[vercel-agent-skills]] web-design-guidelines 리뷰 네 벌의 개별 지적(a 8, b 10, c 5, d 12, 공통 7)은 headless·코드 대조에서 대부분 맞았고(대비 계산 1.65·3.32 대 측정 1.65·3.31, 포커스 `BODY` 예측 4/4), 틀린 2개는 모두 레이아웃 예측이었으며, 실제 390px 넘침 3건은 모두 놓쳤다. 리뷰 결과는 "맞힌 수"와 함께 "렌더링해야 보이는 것을 놓친 수"를 따로 센다. 같은 규칙(`rendering-conditional-render`)을 코드를 쓰는 세션은 기계적으로 적용했고 리뷰 세션은 불필요하다고 판단했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 반대 예: [[claude-plugins-official]] `review-pr`는 브라우저 없이 "취소 뒤 포커스 body"와 "408px 미만 모달 10px 넘침"을 찾았고 headless로 둘 다 맞았다. 레이아웃 예측도 맞을 때가 있어 결국 렌더링으로 확인해야 한다. 세션이 답장에 적은 수치도 확인한다([[ui-ux-pro-max]] retheme 세션의 "행 36px"는 실측 45px). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Security

- [[promptfoo]] `promptfoo view`는 바인드 주소 옵션 없이 모든 인터페이스에 열리고(`/api/results`, `POST /api/eval/job` 인증 없음), `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 `feature_used: telemetry disabled` 1건을 보내며, debug 로그에 변수가 들어간 프롬프트 전체가 남는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 문서상 현재 폴더의 `.env`를 자동으로 읽고, 모델 채점의 기본 채점기를 환경의 자격 증명(OpenAI, Anthropic, Gemini, Codex 로그인 등)으로 고른다. `--grader`나 `defaultTest.options.provider`로 명시한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 바깥 요청은 `NODE_OPTIONS="--require egress-guard.cjs"`로 기록하고 막았다(직접 만든 스크립트). 실제로 나간 요청은 없다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Not checked

- 확인 못 함: 모델 채점 어서션과 실제 모델 출력 변동(`--repeat`)의 영향, `redteam eval` 채점, 원격 생성 공격 문장의 품질과 한국어. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 확인 못 함: 같은 과제 비교를 5회 이상, 접근성을 말하지 않은 과제, 더 약한 모델이나 다른 에이전트로. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 확인 못 함(2026-12-04 묶음): 모든 비교가 과제당 1회이고 실제 Claude Code 런타임(플러그인 설치, Skill 도구의 자동 선택, 훅)이 아니라 하위 세션 흉내였다. 원문마다 반복 측정과 `--plugin-dir`·프로젝트 범위 플러그인 세션을 열린 질문으로 남겼다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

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
- [[mattpocock-skills]], [[superpowers]], [[karpathy-skills]], [[addyosmani-agent-skills]], [[gstack]], [[anthropic-skills]] — 2026-12-04 공통 실험대로 잰 스킬 묶음. 결과 표는 [[agent-skills]].
