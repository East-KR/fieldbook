---
name: promptfoo
description: 프롬프트·모델·에이전트 출력을 YAML 설정(프롬프트 × 프로바이더 × 테스트)과 어서션으로 채점하고 로컬 웹 뷰어로 비교하는 LLM 평가·레드팀 CLI이자 Node 라이브러리. 키 없이 프롬프트 회귀 테스트를 만드는 법, CI 연결, 텔레메트리·뷰어 노출·레드팀 원격 생성 주의점을 알고 싶을 때 읽는다.
aliases: ["promptfoo", "promptfoo/promptfoo", "pf", "프롬프트푸", "promptfoo eval", "promptfoo view", "promptfoo redteam", "promptfoo-action", "LLM eval CLI", "LLM 평가 도구"]
metadata:
  type: tool
  repo: promptfoo/promptfoo
  homepage: https://promptfoo.dev
  license: MIT
  tags: [AI, LLM 평가, 레드팀, CI, 접근성]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-promptfoo, 2026-12-01-pipelock]
  goals: [llm-app]
  use_when: "LLM이 만드는 문구·JSON에 프롬프트 회귀 테스트를 키 없이 결정적 어서션으로 걸고 CI에서 막을 때. `is-json`·`javascript`·`icontains`·`not-regex`·`rouge-n`이 서로 다른 실수를 잡았고 30케이스가 약 1.2초, 실패하면 exit=100과 JUnit XML이 나왔다(고정 답, 1회)."
  avoid_when: "공용망·사내망에서 뷰어를 띄울 때(모든 인터페이스에 인증 없는 API가 열리고 평가 실행까지 받음), 텔레메트리를 설정만으로 완전히 꺼야 할 때, 사내 시스템 프롬프트로 레드팀을 기본값(원격 생성)으로 돌릴 때. 모델 채점과 레드팀 채점은 키가 없어 돌리지 않았으니 그 품질로 고르지 않는다."
  install_risk: high
  cost: "설치 22초(575개, node_modules 653MB), 30케이스 평가 약 1.2초(npx 포함), eval 한 번 debug 로그 197KB(1회)"
  evidence: one-run
---

## Current picture

- 설정 파일에 프롬프트, 프로바이더, 테스트 케이스(`vars` + `assert`)를 적으면 모든 조합을 돌려 어서션으로 채점하고 결과를 CLI 표와 웹 뷰어 매트릭스로 보여 주는 CLI·Node 라이브러리다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- README 첫머리에 OpenAI에 합류했고 오픈소스·MIT 라이선스는 그대로라는 공지가 있다. 2026-12-01 기준 스타 27,889, 버전 0.126.0. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 키 없이 JS 프로바이더, 직접 만든 OpenAI 호환 가짜 서버, `echo`로 aria-label 프롬프트 평가(2 프롬프트 × 3 프로바이더 × 5 테스트 = 30케이스)를 약 1.2초(npx 포함)에 돌렸다. 결과 9 passed / 21 failed, exit=100. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `is-json`(JSON Schema), `javascript`, `icontains`, `not-regex`, `rouge-n`이 각각 다른 실수(코드 블록, 역할 단어 "버튼", 대상 누락, 마침표·이모지, 남는 필드, 맥락과 맞지 않는 동사)를 잡았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 웹 뷰어(`promptfoo view`)와 CI(종료 코드 100, JUnit XML, 필터), `echo`로 운영 로그 검사, Node API(`promptfoo.evaluate()`)를 모두 키 없이 실행했다. 실행 결과는 부분 성공. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀은 설정과 로컬 생성(6개)까지만 했다. 공격 생성·채점은 promptfoo 서버나 모델이 필요해 `redteam eval`을 돌리지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 가장 중요한 주의점 1: `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 프로세스마다 `POST https://r.promptfoo.app/`(`feature_used: telemetry disabled`, 익명 `user_id`, 버전, Node, OS)를 1건 보내려 했다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 가장 중요한 주의점 2: `promptfoo view`는 바인드 주소 옵션 없이 모든 인터페이스에 열리고, 인증 없는 API(`/api/results`, `POST /api/eval/job`)가 브라우저가 아닌 클라이언트에 열려 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀 원격 생성은 프롬프트 템플릿 전체, `purpose`, 직접 쓴 공격 문장을 `api.promptfoo.app`으로 보내고, 대화형 실행에서는 먼저 업무 이메일을 묻는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 외부 요청은 모두 `egress-guard.cjs` 프리로드로 기록하고 막았다. 실제로 나간 요청은 없다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 개념 정리와 다른 평가 방식(같은 과제 두 세션 비교, 리뷰 결과 검증)은 [[llm-evals]], PR 게이트로 쓰는 법은 [[code-review]]에 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- promptfoo는 레드팀·평가 쪽이고, 런타임에 에이전트 트래픽의 인젝션·도구 오염을 검사하는 쪽은 [[pipelock]]이다([[prompt-injection]]). 함께 붙여 보지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Config and assertions, Observed results, Web viewer, Red team, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 키 없는 프롬프트 회귀 테스트에 맞다: aria-label 프롬프트 2 × 프로바이더 3 × 테스트 5를 약 1.2초에 돌렸고 어서션마다 다른 실수를 잡았다(`is-json` 코드 블록·남는 필드, `javascript` 역할 단어 "버튼", `icontains` 대상 누락, `not-regex` 마침표·이모지, `rouge-n` 맞지 않는 동사). 응답은 손으로 쓴 고정 답이라 모델 품질 비교는 아니다(1회, [[llm-evals]]). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (판정) CI 게이트로 바로 쓸 수 있다: `--filter-providers`·`--filter-prompts`로 5/5 통과 exit=0, 실패가 있으면 exit=100, JUnit XML, Node 테스트 안의 `promptfoo.evaluate()`가 모두 됐다. `echo` 프로바이더로 운영 로그 4건을 모델 호출 없이 사후 검사해 3건의 실패를 찾았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (판정) 한계: 어서션도 틀린다(이모지 정규식이 ✏️를 놓쳤다). 일부러 틀린 답을 섞어 어서션부터 검사한다. 모델 채점(`llm-rubric` 등)과 `redteam eval`은 키가 없어 판단 밖이고, 키 없는 레드팀 생성은 직접 쓴 공격 문장과 단순 변형 6개까지였다. 위키의 스킬 평가(skill-creator 형식, 같은 과제 세션 비교)에는 promptfoo가 쓰이지 않아 skill-authoring 근거는 없다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) install_risk high: 기준 1(인증 없는 API로 평가 실행까지 열림). `promptfoo view`가 바인드 주소 옵션 없이 모든 인터페이스에 열리고, 인증 없는 `POST /api/eval/job`이 요청 본문의 설정으로 평가를 실행했으며(localhost curl로 확인, LAN에서는 부르지 않음), `SECURITY.md`는 로컬 API로 들어온 프로바이더 설정을 신뢰된 코드로 다룬다([[cautions]] 23번). 그 밖에 끌 수 없는 "telemetry disabled" 이벤트([[cautions-medium]] 90번), 프롬프트 전체가 남는 debug 로그(83번), 레드팀 원격 생성의 프롬프트 템플릿 전송과 업무 이메일 요구(64번), `.env` 자동 읽기와 환경 자격 증명으로 고르는 기본 채점기(37번, 문서 기준), 653MB와 `~/.promptfoo`([[cautions-low]] 266번)가 있다. 낮추는 법: 뷰어는 공용망에서 띄우지 않거나 루프백으로 묶고(이번엔 직접 만든 프리로드 `FORCE_LOOPBACK_LISTEN=1`), `PROMPTFOO_DISABLE_TELEMETRY=1`·`PROMPTFOO_DISABLE_UPDATE=1`에 더해 promptfoo 도메인을 네트워크에서 막으며, 레드팀은 `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true`, 채점기는 `--grader`로 명시, `env -i`와 가짜 HOME으로 돌린다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (판정) 비용: 설치 22초에 575개·653MB로 무겁지만 평가 자체는 30케이스 약 1.2초였고, 기본값 eval 한 번이 바깥 요청 6건을 보내려 했다(모두 막음, 1회). 런타임에 에이전트 트래픽을 검사하는 쪽은 [[pipelock]]이고 둘을 붙여 보지는 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]

## What it is

- 설정 파일은 `promptfooconfig.yaml`이고 `prompts`, `providers`, `tests`(각 테스트에 `vars`, `assert`, `description`), `defaultTest`를 적는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `promptfoo eval`은 모든 조합을 돌려 결과를 로컬 SQLite(`~/.promptfoo/promptfoo.db`)에 쌓고, `promptfoo view`가 행=테스트, 열=프로바이더 × 프롬프트인 매트릭스로 보여 준다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 어서션은 결정적 어서션(`contains`, `regex`, `is-json`, `javascript`, `rouge-n`, `levenshtein` 등, 로컬 실행)과 모델 채점 어서션(`llm-rubric`, `similar`, `factuality` 등, 채점 모델 필요)으로 나뉜다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 문서상 모델 채점의 기본 채점 모델은 환경의 자격 증명(OpenAI, Anthropic, Gemini, Codex 로그인 등)을 보고 고른다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 프로바이더 문서는 97개 파일이다. OpenAI 호환 서버는 `openai:chat:<모델>`에 `config.apiBaseUrl`을 주면 붙는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀은 플러그인(무엇을 공격할지: `prompt-extraction`, `hijacking`, `pii:*`, `intent` 등)이 공격 입력을 만들고 전략(`base64`, `leetspeak`, `jailbreak:*` 등)이 변형한 뒤, 대상에 보내 모델로 채점한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- CLI 명령: `eval`, `init`, `view`, `mcp`, `redteam`, `share`, `auth`, `cache`, `code-scans`, `config`, `debug`, `delete`, `export`, `generate`, `feedback`, `import`, `list`, `logs`, `scan-model`, `optimize`, `retry`, `validate`, `show`(`promptfoo --help`). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 패키지 요구 Node 버전은 `^22.22.2 || ^24.15.0 || >=26`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## How to run

- 설치(전역 설치 대신 작업 폴더에만): `npm install promptfoo@0.126.0 --ignore-scripts --no-audit --no-fund` → `added 575 packages in 22s`, `node_modules` 653MB. README는 `npm install -g promptfoo`, `brew install promptfoo`, `pip install promptfoo`, `npx promptfoo@latest`를 안내한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 설치 스크립트가 있는 의존성은 `esbuild@0.28.2`의 postinstall(`node install.js`) 하나였고, 건너뛰어도 문제가 없었다. 본체의 `prepare`(`husky || exit 0`)는 설치 시 돌지 않는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 격리 래퍼 `pf-env.sh`: `env -i`, `HOME=<작업 폴더>/home`, `NODE_EXTRA_CA_CERTS` 전달, `npm_config_cache=$HOME/.npm`, `PROMPTFOO_DISABLE_TELEMETRY=1`, `PROMPTFOO_DISABLE_UPDATE=1`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 외부 요청 기록·차단: `NODE_OPTIONS="--require egress-guard.cjs"`가 `globalThis.fetch`와 `net.Socket.prototype.connect`를 감싸 localhost 밖 요청을 JSON 줄로 기록하고 막는다. `FORCE_LOOPBACK_LISTEN=1`이면 호스트 없이 `listen(port)`한 서버를 127.0.0.1로 돌린다. 직접 만든 스크립트다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 평가: `npx promptfoo eval --no-cache --no-table -o results/run2.json`. `-o`는 csv, html, json, jsonl, txt, xml, yaml, junit.xml을 받는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- CI식 실행: `CI=true npx promptfoo eval --no-cache --no-table --filter-providers fake-careful --filter-prompts v2 -o results/ci.junit.xml` → 5/5 통과, exit=0. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 운영 로그 검사: 프롬프트 `'{{logged_output}}'`, 프로바이더 `echo`, `tests: file://logged/labels.csv`인 `logged-outputs.yaml`로 `npx promptfoo eval -c logged-outputs.yaml`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Node API: `node:test` 안에서 `promptfoo.evaluate({prompts, providers, defaultTest, tests}, {maxConcurrency: 2, cache: false})` 후 `toEvaluateSummary()`의 `stats.failures`를 검사했다. transform 자리에 JS 함수를 넘길 수 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 뷰어: `FORCE_LOOPBACK_LISTEN=1 NODE_OPTIONS="--require egress-guard.cjs" npx promptfoo view -n -p 5660`. `-n`은 브라우저를 열지 않는다. 기본 포트는 15500. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀 로컬 생성: `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true npx promptfoo redteam generate -c redteam/promptfooconfig.yaml -o redteam/redteam-local.yaml --no-progress-bar`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 원격 생성 요청 기록: `PROMPTFOO_REMOTE_GENERATION_URL=http://127.0.0.1:5662/api/v1/task`로 로컬 기록용 서버(`/health`에 `{"status":"OK"}`, 나머지에 `{"result": []}`)를 가리키고 `CI=true`로 실행했다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Config and assertions

- 프롬프트는 `- id: file://prompts/label-v2.txt` + `label: v2 (규칙 + JSON)`처럼 파일과 이름으로 준다. 뷰어 열 제목에는 "label: 경로: 본문" 형태로 길게 나온다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 키 없는 OpenAI 호환 서버 설정: `config: {apiBaseUrl: http://127.0.0.1:5661/v1, apiKeyRequired: false, useDefaultApiKey: false, temperature: 0}`. 서버가 받은 요청은 `Authorization` 헤더 없음, `user-agent: node`, 본문 키 `model`, `messages`, `max_tokens`(1024), `temperature`였다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 커스텀 JS 프로바이더: `id()`와 `callApi(prompt, context)`를 가진 클래스를 `module.exports`로 내보내고 `{output}`을 돌려준다. `context.vars`로 테스트 변수를 읽을 수 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `is-json`의 `value`에 `file://schemas/label.schema.json`(JSON Schema)을 주면 스키마까지 검사하고, 실패 이유는 `JSON does not conform to the provided schema. Errors: data must NOT have additional properties`처럼 나온다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `javascript` 어서션은 `value: file://asserts/label-rules.js`로 파일을 주고, 함수가 `{pass, score, reason}`을 돌려주면 `reason`이 뷰어에 그대로 나온다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 어서션별 `transform: file://transforms/label.js`로 JSON에서 `label`만 꺼내 검사했다. `value: '{{target}}'`처럼 Nunjucks 변수를 쓸 수 있고 뷰어에 `Template: {{target}}`로 표시된다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `metric`으로 이름(format, a11y, content, similarity)을 붙이면 뷰어에서 지표별 점수로 집계된다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `rouge-n`(threshold 0.75)은 공백으로 토큰을 나눈다(`treeBankTokenize('가격 필터 닫기')` → `['가격', '필터', '닫기']`). 짧은 한국어 레이블에 오프라인 유사도로 썼다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (추정) 조사가 붙으면 다른 토큰이 되므로 긴 한국어 문장에서는 ROUGE 점수가 낮게 나올 수 있다. 해 보지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 이모지 정규식 함정: `[\uD83C-\uDBFF][\uDC00-\uDFFF]`만으로는 ✏️(U+270F, BMP)를 못 잡는다. `[.!?。]$|[☀-➿️]|[\uD83C-\uDBFF][\uDC00-\uDFFF]`로 고친 뒤 통과 수가 10에서 9로 바뀌었다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 실패가 하나라도 있으면 종료 코드 100이고 `PROMPTFOO_FAILED_TEST_EXIT_CODE`로 바꿀 수 있다. 통과율 기준은 `PROMPTFOO_PASS_RATE_THRESHOLD`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Observed results

- 열별 결과: template v1·v2 2/5, fake-careful v1 0/5(형식 지정 없음 → 모두 format 실패), fake-careful v2 5/5, fake-sloppy v1 0/5, fake-sloppy v2 0/5. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 규칙 함수(template)는 5개 중 3개가 similarity에서 떨어졌다("린넨 셔츠 좋아요", "가격 필터 닫기", "회사 주소 편집"이 기준 레이블과 ROUGE-N 0.67 < 0.75). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- fake-sloppy v2의 실패 이유는 칸마다 달랐다: 코드 블록 → `is-json`, "찜하기 버튼" → `javascript`(`role word in label: 버튼`)와 `icontains`, "가격 필터 해제."와 ✏️ → `not-regex`, `note` 필드 → 스키마. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- fake-careful·fake-sloppy의 응답은 손으로 쓴 고정 답(fixtures)이다. 모델 품질 비교가 아니라 어서션 동작 확인용이다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `echo`로 가상의 운영 로그 4건을 검사해 1 통과, 3 실패(대상 누락, 역할 단어 "버튼", 앞에 "Sure!"가 붙어 JSON 아님)를 찾았다. exit=100. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Node API 테스트(`node --test label.test.mjs`)는 `stats {"successes":2,"failures":0,"errors":0}`로 통과했다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- JUnit XML은 `<testsuite name="[fake-careful] prompt 1">` 아래 `<testcase name="test 1: 장바구니 상품 삭제">` 형태다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Web viewer

- `promptfoo view`에는 `-p, --port`만 있고 바인드 주소 옵션이 없다. 소스 `src/server/server.ts`가 `httpServer.listen(port, …)`라 모든 인터페이스에 열린다. 프리로드가 `{"kind":"listen","requested":{"port":5660,"host":null},"forced":"127.0.0.1"}`를 기록했고 `lsof`는 `127.0.0.1:5660 (LISTEN)`이었다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 칸마다 PASS/FAIL, 지표별 점수, 실패 이유, 출력, 지연 시간이 나오고, 돋보기 버튼으로 여는 상세 창의 Evaluation 탭에 어서션별 Metric, Pass, Score, Type, Value, Reason 표가 있다. 칸에 직접 통과·실패·점수·메모를 매길 수 있다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Columns 메뉴로 변수 열과 출력 열을 숨길 수 있다. 출력 열이 넓어서, 내용이 같은 template v1 열을 숨기고 출력 열 5개를 한 화면에 담는 데 약 2900px 너비가 필요했다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 인증 없음: localhost에서 `curl -s http://localhost:5660/api/results`가 평가 3개를 돌려줬고, `POST /api/eval/job`(본문에 `prompts`, `providers: ["echo"]`, `tests`)이 평가를 실행해 `{"status":"complete","result":{"output":"hello curl"}}`이 됐다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 같은 요청에 `Origin: http://evil.example`, `Sec-Fetch-Site: cross-site`를 붙이면 `{"error":"Cross-site requests are not allowed"}`로 막힌다(CSRF 검사는 브라우저 헤더 기준). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `SECURITY.md`는 뷰어·MCP 서버를 단일 사용자 개발 도구로 보고, 브라우저 헤더 없는 클라이언트를 통과시키며, 바인드 주소를 운영 설정으로, 로컬 API로 들어온 프로바이더 설정을 신뢰된 코드로 다룬다고 적는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Red team

- 예제 설정: `injectVar: target`(판매자가 입력하는 상품명), `numTests: 2`, 플러그인 `intent`(직접 쓴 문장 2개), `prompt-extraction`, `hijacking`, 전략 `basic`, `base64`, `leetspeak`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 기본값(원격 생성 켬)으로 대화형 실행하면 "Email Verification Required … Red team scans require email verification to continue." 뒤 `? Work email:`을 묻는다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 소스 `src/globalConfig/accounts.ts`: 이메일은 `~/.promptfoo/promptfoo.yaml`에 저장되고 `api.promptfoo.app`의 `/api/users/status`로 확인한다. CI에서는 placeholder 주소를 쓴다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true`이면 이메일을 묻지 않는다. 로컬 생성 결과: `intent` 2/2, `base64` 2, `leetspeak` 2(모두 6개), `hijacking` 0/2("requires remote generation"), `prompt-extraction` 0/2(`API key is not set`). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 생성된 테스트에는 `promptfoo:redteam:intent` 채점 어서션이 붙고 `metadata`에 `pluginId`, `severity: high`, `strategyId`, `originalText`가 남는다. 채점에 모델이 필요해 `redteam eval`은 실행하지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 원격 생성 요청(로컬 기록용 서버로 돌려 기록): `GET /health` 3회, `POST /api/v1/task` 5회. 본문은 `task: entities`(프롬프트 템플릿 전체), `task: extract-intent`(공격 문장 + `purpose`) 2회, `task: hijacking`·`prompt-extraction`(`config`, `injectVar`, `n`, `purpose`, `version`, `email: null`). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 기록용 서버 없이 `CI=true`로 돌리면 `https://api.promptfoo.app/health` 확인이 막히는 순간 `Unable to proceed with test generation`으로 멈췄다(exit=1). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Limits and gotchas

- 의존성이 많다: 575개, 653MB. 클론(`--depth 1`)도 426MB이고 첫 얕은 클론 시도는 `early EOF`로 실패해 다시 받았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀은 키 없이 직접 쓴 공격 문장(`intent`)과 단순 변형 전략까지만 된다. 나머지 플러그인은 promptfoo 서버나 생성 모델, 채점은 모델이 필요하다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 기본 텔레메트리 켜진 실행 끝에 `telemetry.shutdown() timed out during shutdown`이 출력됐다(요청을 막았기 때문으로 보임). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `CI=true`이면 CLI 출력 형식이 `[Evaluation] Starting 5 test cases...`처럼 바뀐다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 어서션도 틀릴 수 있다. 일부러 틀린 답(fixtures, echo 로그)을 섞어 두면 어서션의 빈틈이 드러난다(이모지 정규식 사례). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Security and privacy

- 텔레메트리 기본값에서 `eval` 한 번에 보내려던 요청 6건: `GET https://api.promptfoo.dev/api/latestVersion`, `POST https://a.promptfoo.app/batch/`(PostHog), `POST https://r.promptfoo.app/` 4건(`command_used` 3, `eval_ran` 1). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `eval_ran` 본문에는 프롬프트·테스트·프로바이더 수, `providerPrefixes`, `assertionTypes`, 통과·실패 수, 토큰 수, Node·OS가 들어 있고 프롬프트·출력 내용은 없었다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- `PROMPTFOO_DISABLE_TELEMETRY=1`이어도 프로세스마다 `feature_used: telemetry disabled` 1건(익명 `user_id`, 버전, Node, OS, `isRunningInCi`)을 `https://r.promptfoo.app/`로 보내려 했다. `eval`, `view`, `redteam generate`, Node API에서 나왔고 `--version`, `--help`에서는 나오지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 텔레메트리 문서 페이지는 환경변수만 안내하고, `SECURITY.md`가 opt-out acknowledgment에 사용자 식별자(로그인 시 이메일)가 갈 수 있다고 적는다. 소스 `src/telemetry.ts`에는 이 이벤트를 끄는 조건이 없다. 막으려면 네트워크 단 차단이 필요하다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 익명 id는 `~/.promptfoo/promptfoo.yaml`의 `id:`에 저장된다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- debug 로그가 기본으로 켜져 명령마다 `~/.promptfoo/logs/`에 debug·error 로그가 생기고, `-v` 없이도 `requestBody`(변수가 들어간 프롬프트 전체)와 응답 미리보기가 기록된다. 평가 한 번에 197KB, 작업 중 32개 685KB. 문서상 `PROMPTFOO_DISABLE_DEBUG_LOG`, `PROMPTFOO_LOG_DIR`. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 문서상 현재 폴더의 `.env`를 자동으로 읽는다. FE 프로젝트 루트에서 돌리면 그 `.env`의 키가 쓰일 수 있다(해 보지 않음). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (추정) 소스상 프로젝트에 `@openai/codex-sdk`가 설치돼 있고 `~/.codex/auth.json`(Codex 로그인)이 있으면 모델 채점의 기본 채점기가 Codex SDK 프로바이더가 될 수 있다. 기본 설치에는 `@openai/codex-sdk`가 없었고, 모델 채점을 쓰지 않아 확인하지 못했다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 레드팀 원격 생성은 프롬프트 템플릿 전체, `purpose`, 직접 쓴 공격 문장을 `api.promptfoo.app`으로 보낸다. 사내 시스템 프롬프트를 쓸 때는 `PROMPTFOO_DISABLE_REDTEAM_REMOTE_GENERATION=true`를 먼저 정한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 실제 홈의 `~/.promptfoo`는 생기지 않았다(가짜 HOME에 1.7MB: DB 1.0MB, 로그 724KB). 폴더 밖에는 `~/.npm`, uv 캐시만 남았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Use cases

- LLM으로 문구(aria-label, alt, 빈 화면 문구)를 만드는 FE 기능의 프롬프트 회귀 테스트. JSON 스키마, JS 규칙, contains, 정규식, ROUGE로 조건을 건다. 해 봤다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- PR마다 돌리는 CI 게이트: `--filter-providers`, `--filter-prompts`, 종료 코드, JUnit XML, 또는 vitest·Node 테스트 안의 `promptfoo.evaluate()`. 해 봤다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) 공식 GitHub Action `promptfoo/promptfoo-action@v1`로 PR에서 바뀐 프롬프트의 전후 비교를 댓글로 남긴다. 모델 키가 필요해 해 보지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 운영 로그를 `echo` 프로바이더로 모델 호출 없이 사후 검사. 해 봤다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 사용자 입력(상품명, 리뷰)이 프롬프트에 들어가는 화면의 레드팀: 그 변수를 `injectVar`로, 알려진 공격 문장을 `intent`로. 설정과 로컬 생성까지 해 봤고 실행·채점은 키 필요. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) 레거시 jQuery 코드를 바닐라 JS·React로 옮기는 프롬프트 검사: `not-contains` `$(`, `contains`/`regex`로 `addEventListener`·`classList`, `javascript` 어서션에서 파서로 문법 확인. [[legacy-modernization]] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]

## Related

- [[llm-evals]] — LLM 출력 평가 개념. promptfoo는 결정적 어서션과 모델 채점을 함께 쓰는 도구다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[open-code-review]] — 둘 다 "규칙은 코드가, 판단은 LLM이" 구조다. OCR은 리뷰 대상 선별·규칙 매칭을, promptfoo는 출력 조건 검사를 결정적으로 한다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[mcp]] — `promptfoo mcp` 명령(MCP 서버)이 있다. 실행하지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[codex]] — (추정) 모델 채점의 기본 채점기가 Codex 로그인(`~/.codex/auth.json`)을 쓸 수 있다. 다른 에이전트 CLI 자격 증명을 쓰는 경로라 가짜 HOME으로 격리해 돌렸다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[legacy-modernization]] — 변환 프롬프트 검사 아이디어. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[code-review]] — PR마다 도는 CI 게이트(종료 코드 100, JUnit XML)와 GitHub Action 아이디어. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[llm-gateway]] — OpenAI 호환 프로바이더는 `apiBaseUrl`만 바꾸면 돼서 사내 LLM 게이트웨이에도 같은 방식으로 붙일 수 있을 것이다(아이디어). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[pipelock]] — promptfoo는 레드팀·평가 쪽, Pipelock은 런타임 검사 쪽이다. 함께 붙여 보지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[prompt-injection]] — 레드팀이 겨누는 공격과 런타임 탐지 결과를 함께 모은 개념 노드.
- [[agent-egress]] — 이 글의 `egress-guard.cjs` 프리로드가 바깥 연결 측정 사례로 들어 있다.
- [[cautions]] — 뷰어 모든 인터페이스·인증 없는 API, opt-out 뒤 텔레메트리 이벤트, 레드팀 원격 생성, 자격 증명, debug 로그.
- [[2026-12-01-promptfoo]] — 원문 글.
