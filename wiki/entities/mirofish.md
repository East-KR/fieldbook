---
name: mirofish
description: MiroFish(666ghj/MiroFish). 씨앗 문서에서 엔티티를 뽑아 LLM 에이전트로 만들고 CAMEL-AI OASIS의 Twitter형·Reddit형 가상 SNS에서 반응을 주고받게 한 뒤 ReportAgent가 "예측 보고서"를 쓰는 군집 시뮬레이션 웹 앱(Flask + Vue, AGPL-3.0). Zep Cloud 없이 어디까지 도는지, 로컬 Gemma와 Claude Haiku로 돌린 단계별 LLM 호출·토큰, 페르소나 환각, 시뮬레이션 안 환각, 인터뷰, "예측"을 얼마나 믿을지, AGPL 의미를 볼 때 읽는다.
aliases: ["MiroFish", "mirofish", "미로피시", "666ghj/MiroFish", "Predicting Anything", "swarm intelligence engine", "군집 지능 엔진", "群体智能引擎", "ReportAgent", "Info Plaza", "Topic Community", "run_parallel_simulation.py", "ZepEntityReader", "INTERVIEW_PROMPT_PREFIX", "interview/batch", "twhin-bert-base", "BettaFish"]
metadata:
  type: tool
  repo: 666ghj/MiroFish
  homepage: https://github.com/666ghj/MiroFish
  license: AGPL-3.0-only
  tags: [AI, 멀티에이전트, 시뮬레이션, 지식 그래프, 토큰 비용]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-08-mirofish]
  goals: [llm-app, agent-ops]
  use_when: "결과를 '일어날 일'이 아니라 '나올 법한 질문과 반응의 초안'으로 읽을 때. 공지·라이선스 변경 같은 글을 넣고 이해관계자 에이전트가 던지는 질문을 FAQ 점검 목록으로 쓰거나, OASIS 행동 기록(SQLite)으로 멀티에이전트 시뮬레이션을 공부할 때. 에이전트 8명·24라운드에서 실제 공지 FAQ와 겹치는 질문이 나왔다(Haiku, 1회)."
  avoid_when: "결정·투자·정책의 근거가 되는 예측이 필요할 때(보정·신뢰도 점수 없음, FAQ Q1·Q25), 문서를 외부 서비스(Zep Cloud, LLM 제공자)로 보낼 수 없을 때, Zep 계정 없이 보고서까지 보고 싶을 때(그래프·보고서는 Zep 필수), 고친 버전을 서비스로 열 계획인데 AGPL 검토가 안 됐을 때."
  install_risk: medium
  cost: "uv sync 165.75초(.venv 860MB, 실행 뒤 958MB) + npm ci 12.34초(50MB) + 첫 시뮬레이션 때 twhin-bert-base 1.1GB. Haiku로 에이전트 8명·24라운드·인터뷰 4명까지 LLM 88회, 입력 1,041,669·출력 118,271토큰, API 정가 환산 $0.272(84%가 시뮬레이션). Zep 사용량·보고서 단계는 미측정(1회)"
  evidence: one-run
---

## Current picture

- MiroFish는 씨앗 문서(PDF·MD·TXT)와 자연어 예측 요구를 받아, 온톨로지 → Zep 그래프 → 환경 구성(페르소나·설정) → OASIS 이중 플랫폼 시뮬레이션 → ReportAgent 보고서·대화의 다섯 단계를 도는 Flask + Vue 3 웹 앱이다. 라이선스 AGPL-3.0, commit 7657031(0.1.0), 스타 87,816. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 그래프 구축, 엔티티 읽기, 시뮬레이션 중 그래프 갱신, 보고서 검색 도구는 모두 Zep Cloud다. `run.py`의 `Config.validate()`가 `ZEP_API_KEY`가 없으면 끝내고 `ZEP_API_URL`(자체 호스팅)은 거절한다. FAQ Q11도 Zep Cloud가 유일한 공식 백엔드라고 적는다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 써 본 조건: Zep 대신 `ZepEntityReader`의 두 메서드만 손으로 쓴 `entities.json`(엔티티 8, 관계 7)을 읽게 바꾸고 나머지 코드는 그대로, LLM은 로컬 프록시 뒤 `claude -p --model haiku`(1차는 LM Studio Gemma 4 26B), 지어낸 534단어 라이선스 변경 사건, 127.0.0.1, 가짜 HOME. 이 우회는 Fieldbook 실험 장치이며 공식 지원이 아니다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 결과: 온톨로지(Haiku 13.25초), 환경 구성(LLM 11회, 63초), 시뮬레이션 24라운드(Twitter형 60건, Reddit형 93건), 인터뷰 4명×2플랫폼(19.1초)까지 돌았다. 그래프 구축은 `ZEP_API_KEY not configured`, 보고서는 409 `The project graph must be completely built before reporting`로 멈췄다(1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 비용: LLM 88회, 입력 1,041,669·출력 118,271토큰, API 정가 환산 $0.272, 토큰의 84%가 시뮬레이션. 에이전트가 대화 기록을 들고 다녀 시뮬레이션 호출 입력이 5,902 → 63,970토큰으로 커졌다(Haiku, 1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 품질: 페르소나에 문서에 없는 사실(소속 바뀜, 거주지·나이)이 붙고 국가 칸이 중국어로 나왔다. 시뮬레이션 글은 정중하고 신중했고("We hear you" 6회), 한 매체 에이전트가 메인테이너 이름 "Marco Ruiz"와 계획을 지어냈다가 정정 글을 올렸다. 엔티티에 없던 포크 이름 "OpenLumen"은 153건 어디에도 나오지 않았다(1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 가장 중요한 주의점: 기본 `0.0.0.0:5001`, `/api/*` CORS `*`, 인증 없음(FAQ Q16)이고, 넣은 문서가 Zep Cloud와 LLM 제공자로 나간다. 3단계 화면은 열릴 때마다 `force: true`로 시뮬레이션을 다시 시작한다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

다른 섹션: Verdict, What it is, How to run, Observed results, LLM cost, Trust in "prediction", License, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천: 예측 도구가 아니라 시나리오 초안 도구로 쓸 때만. 에이전트 8명·24라운드에서 인원 세는 규칙, 사내 도구 취급, 구버전 지원 기간, 유예 기간, 숫자의 근거 같은 질문이 나와 실제 공지 FAQ 목록과 거의 겹쳤다(Haiku, 1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (판정) 결정 근거로는 쓰지 않는다: 세계는 엔티티 목록이 전부이고(목록에 없는 포크는 0회 언급), 분위기는 모델 성향을 따르며(정중·신중, 인터뷰는 "아직 모른다"), 시뮬레이션 안에서도 이름·계획 환각이 생겼다. FAQ Q1은 보정된 ABM이 아니라고, Q25는 신뢰도 점수가 없다고 적는다(1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (판정) install_risk medium: 설치 스크립트는 esbuild·fsevents와 순수 파이썬 sdist(docopt, langdetect)뿐이지만, 기본 바인딩이 `0.0.0.0`·CORS `*`·인증 없음이고, 문서가 Zep Cloud로 나가며, 첫 시뮬레이션이 Hugging Face에서 1.1GB 모델을 받는다. Vite dev 서버는 `server.open: true`. 순위는 [[cautions]]. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (판정) 비용: 호출 수는 에이전트 수 × 라운드에 비례하고 호출 크기도 라운드가 갈수록 커져, 규모를 키우면 비용이 그 곱보다 빨리 는다(추정). 에이전트 8명·24라운드·인터뷰 4명이 Haiku 정가 $0.272였고 Zep·보고서는 빠졌다(1회). 첫 화면의 "Avg. $5/sim"은 조건을 찾지 못했다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (판정) 로컬 모델: LM Studio Gemma 4 26B는 온톨로지 66.45초, 환경 구성 85초로 Haiku(13.25초, 63초)보다 느렸고, LM Studio가 `json_object`를 거절해 프록시 변환 없이는 돌지 않았다. 시뮬레이션은 Gemma로 돌리지 않았다(1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## What it is

- 1단계 온톨로지: LLM이 문서와 요구를 읽고 엔티티 유형("반드시 정확히 10개")과 관계 유형(6~10개)을 JSON으로 낸다. 프롬프트는 중국어. Haiku는 9개를 냈는데 그대로 통과했다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 2단계 그래프: Zep에 그래프를 만들고 온톨로지를 등록한 뒤 문서를 500자(겹침 50자) 조각으로 보내고 처리를 기다린다. 엔티티·사실 추출은 Zep 쪽 LLM이 한다([[graphiti]]가 Zep의 엔진). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 3단계 환경 구성: 엔티티마다 LLM 1회로 페르소나, 설정은 시간 흐름 1회 + 사건·첫 글 1회 + 에이전트 15명마다 1회. 활동 시간, 시간당 글·댓글 수, 입장(stance), 감정 편향, 영향력을 정한다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 4단계 시뮬레이션: CAMEL-AI OASIS(camel-oasis 0.2.5, Apache-2.0)로 "Info Plaza"(Twitter형, 행동 6가지: CREATE_POST, LIKE_POST, REPOST, FOLLOW, DO_NOTHING, QUOTE_POST)와 "Topic Community"(Reddit형, 13가지)를 한 프로세스에서 동시에 돌린다. 라운드 = 가상 1시간, 깨어난 에이전트마다 LLM 1회(도구 호출). 스크립트 `backend/scripts/run_parallel_simulation.py`. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 5단계 보고서: ReportAgent가 Zep에서 시뮬레이션 맥락을 모아 목차(LLM 1회, 장 2~5개)를 짜고, 장마다 ReACT 최대 5번 반복·도구 최대 5번. 도구 `insight_forge`(LLM 하위 질문 + Zep 검색), `panorama_search`, `quick_search`(Zep 그래프 검색, 인터넷 아님, FAQ Q5), `interview_agents`(LLM 3회 + 에이전트 최대 5명 × 2플랫폼). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 시뮬레이션이 끝나도 프로세스는 명령 대기 모드로 남아 인터뷰(`/api/simulation/interview`, `/interview/batch`, `/interview/all`)를 받고, `close-env` 뒤에야 상태가 `completed`가 된다. 보고서는 `completed`나 `stopped`에서만 시작된다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 첫 화면은 "Low Cost Avg. $5/sim", "Millions of Agents"를 적는다(문서 기준, 확인 안 함). 권장 모델 설정 옆에 "소모가 크니 먼저 40라운드 미만으로 해 보라"고 적는다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## How to run

- 공식: `cp .env.example .env`(LLM_API_KEY, LLM_BASE_URL, LLM_MODEL_NAME, ZEP_API_KEY) → `npm run setup:all` → `npm run dev`(프런트 :3000, 백엔드 :5001). Docker 배포도 있다(돌리지 않음). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- Fieldbook 설치: `uv sync --frozen`(backend, 165.75초, 78개 받음·132개 설치, .venv 860MB, torch 352MB), `npm ci --ignore-scripts`(frontend, 12.34초, 107개, 50MB). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 로컬 바인딩: 백엔드와 Vite 개발 서버를 모두 127.0.0.1로 묶고 브라우저 창을 열지 않는 로컬 설정 파일로 띄웠다. 백엔드는 환경변수를 비우고(`env -i`) 가짜 HOME을 줬다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- LM Studio 연결: MiroFish가 보내는 `response_format: json_object`를 LM Studio가 400 `'response_format.type' must be 'json_schema' or 'text'`로 거절하고, MiroFish 폴백은 dict 모양 오류만 알아봐 502 `LLM provider request failed (HTTP 400)`가 된다. 프록시에서 `json_schema`(`{"type":"object"}`)로 바꿔 넘기면 돈다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- Claude Code 연결(실험 장치): OpenAI 호환 프록시가 요청마다 `claude -p --model haiku --output-format json --tools "" --strict-mcp-config`를 한 번 실행하고, 도구는 프롬프트에 적은 뒤 `--json-schema` 결과를 OpenAI `tool_calls`로 바꾼다. 동시 4개. MiroFish는 구독 로그인을 지원하지 않는다(FAQ Q9). 호출당 Claude Code 시스템 토큰 약 920~1,400개가 더 붙는다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 3단계 화면의 시작 요청은 `enable_graph_memory_update: true`라 Zep 없이는 `Graph memory update requires a valid graph_id. Ensure the graph is built.`로 멈춘다. Fieldbook은 headless 브라우저에서 그 요청의 플래그만 false로 바꿔 보냈다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Observed results

- 온톨로지: Gemma 66.45초(2,384 + 1,310토큰, 유형 10·관계 8), Haiku 13.25초(4,458 + 2,788토큰, 유형 9·관계 9). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 환경 구성(LLM 11회, 동시 4): Gemma 85초(10,362 + 6,334토큰, 페르소나 하나 17.9~31.1초·2.5~2.9천 자), Haiku 63초(25,627 + 29,344토큰, 15.3~22.1초·3.1~6.0천 자). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- Haiku 페르소나: 소속 없는 튜토리얼 작가가 "Brightloom의 developer advocate"가 됨, CEO는 텍사스 오스틴, 프리랜서는 발렌시아 34세(문서에 없음), 국가 칸 "中国"·"美国"·"西班牙", 첫머리 "This is a simulated social media profile" 면책 문장. 설정은 라이선스를 바꾼 회사와 CEO에게 stance "opposing". [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 설정: 72시간, 60분/라운드, 72라운드, 시간당 활성 2~7, 피크 13~16·20~22시 ×1.5, 새벽 3~5시 ×0.05. `max_rounds` 24로 줄여 첫날만 돌렸다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 시뮬레이션: 루프 557.9초(Twitter형 514.8초, Reddit형 185.2초), 그중 `Twitter/twhin-bert-base`(1,116,349,998바이트) 내려받기 약 6분 동안 두 플랫폼 모두 멈춤(같은 이벤트 루프). 내려받은 뒤 24라운드는 약 3분. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 0~7시(라운드 1~8)는 깨어 있는 에이전트가 없어 행동 0건. 시뮬레이션 시계는 늘 0시에서 시작한다. FAQ Q23: 라운드는 글 수가 아니다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 행동: Twitter형 60건(새 글 25, 인용 14, 아무것도 안 함 11, 좋아요 8, 팔로 1, 리포스트 1), Reddit형 93건(댓글 40, 새 글 20, 댓글 좋아요 20, 글 좋아요 12, 팔로 1). 최다 DevWire(Twitter형 16), Marco(Reddit형 24). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 내용: 확인된 것과 모르는 것을 나눠 말하는 정중한 글이 대부분이었다. 회사 계정 "We hear you" 6회, 프리랜서 "To be fair" 6회. 매체 에이전트가 메인테이너를 "Marco Ruiz"로 부르고 계획을 지어냈다가, 당사자 댓글 뒤 정정 글을 올렸다. "OpenLumen"은 0회. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 인터뷰: `/interview/batch`로 4명에게 질문, 플랫폼 지정 없이 8회·19.1초. 백엔드가 질문 앞에 `结合你的人设、所有的过往记忆与行动，不调用任何工具直接用文本回复我：`를 붙여 메인테이너·쇼핑몰 회사는 중국어로 답했다. 답은 대부분 "아직 정하지 않았다, 목요일 Q&A를 보자". CEO는 Reddit형에서만 바꿀 수 있는 것 6가지를 꼽았다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## LLM cost

- 단계별(Haiku, `claude -p` 보고값): 온톨로지 1회 4,458 + 2,788토큰 $0.003, 환경 구성 11회 25,627 + 29,344토큰 $0.024, 시뮬레이션 68회 896,666 + 79,901토큰 $0.209, 인터뷰 8회 114,918 + 6,238토큰 $0.036. 합계 88회 $0.272(API 정가 환산, 구독 사용량으로 처리). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 시뮬레이션 호출 입력은 첫 5,902토큰 → 마지막 63,970토큰, 메시지 수 2 → 52, 앞 절반 평균 9,600 · 뒤 절반 평균 16,773토큰. OASIS 에이전트가 본 피드와 자기 행동을 대화 기록으로 들고 다닌다. 호출 평균 8.4초. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 인터뷰 호출 하나 평균 14천 토큰 이상(질문은 한 줄, 기억이 통째로 들어감). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 호출 수 규칙(코드 기준): 온톨로지 1 + 페르소나 N + 설정 2 + ceil(N/15) + Σ(라운드별 깨어난 에이전트, 두 플랫폼) + 보고서(목차 1 + 장마다 최대 5 + 도구 안 LLM과 인터뷰). FAQ Q22: 토큰 총량에 고정값 없음, 프로바이더 대시보드가 기준. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Trust in "prediction"

- FAQ(이슈 #726, 2026-07-23 확인, main@60757b3c) Q1: "must not be equated with a scientifically calibrated classical ABM". Q5: 탐색적 시나리오 시뮬레이션, 진지한 결론에는 여러 시드·기준선·시간창·지표를 미리 정하고 전문가 검토. 금융은 백테스트·보정 안 된 출력. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- FAQ Q25: 보정된 신뢰도 점수 없음. PR #734가 모델이 지어낸 `<tool_result>`를 걸러 내지만 출력 정리일 뿐 정확도 보장이 아니다. 관련 이슈 #529(지어낸 `<tool_result>`로 엔티티 환각), #599(tool_call JSON이 보고서에). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 이슈 #17(여러 번 돌려 합의 보고서) 메인테이너 답(2026-10-01): "Agreement across repeated samples can reveal stability, but does not by itself establish predictive accuracy." [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 실행에서 본 한계: 세계는 엔티티 목록이 전부, 분위기는 모델 성향(정중·신중), 페르소나 오류가 이어짐(내부자가 된 외부인의 말투), 시뮬레이션 안 환각, 시드 하나 1회라 분산 미측정. 모델이 흔하고 무난한 사람으로 모이는 현상은 [[persona-simulation]]. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## License

- AGPL-3.0. 고치지 않고 혼자 쓰면 의무 없음, 고친 버전을 배포하면 소스 공개, 13조에 따라 고친 버전을 네트워크 서비스로 열면 원격 사용자에게 소스를 줄 방법을 줘야 한다. 사내 직원 전용 서비스가 원격 사용자에 드는지는 해석이 하나로 정리되지 않았다. 법률 자문 아님. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 부품: camel-oasis 0.2.5·camel-ai 0.2.78은 Apache-2.0, `twhin-bert-base` 모델 Apache-2.0. Zep Cloud와 LLM 제공자는 각자 약관. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Limits and gotchas

- Zep 없이 도는 모드가 없다(그래프·기억 갱신·보고서). 대안 백엔드는 이슈 #56, PR #634·#650 미병합(FAQ Q11). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 3단계 화면(`Step3Simulation.vue`의 `doStartSimulation`)은 마운트될 때마다 `force: true`로 시작 요청을 보낸다. 끝난 결과를 보려고 열면 시뮬레이션이 다시 돈다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 프롬프트가 중국어라 영어 시나리오에도 중국어 출력(국가 칸, 인터뷰 답)이 섞인다. 화면 언어는 영어·중국어 둘(기본 중국어). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 첫 시뮬레이션에서 1.1GB 모델을 받는 동안 두 플랫폼이 모두 멈추고 안내가 없다. 실행이 끝나도 전체 토큰 사용량을 보여 주지 않는다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 온톨로지 유형 개수 요구("정확히 10개")를 어겨도 통과한다(Haiku 9개). [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Security and privacy

- FAQ Q16: 기본 `0.0.0.0` 바인딩, `/api/*` 와일드카드 CORS, 개발용 Secret 기본값, 사용자·테넌트·인증·권한 없음. 열린 보안 보고 #306(경로 검증), #489(임의 SQLite 읽기) 등. 신뢰하는 개인·로컬 네트워크에서만 쓰라고 적는다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 넣은 문서가 Zep Cloud(그래프 구축)와 LLM 제공자로 나간다. 첫 시뮬레이션은 Hugging Face에서 `Twitter/twhin-bert-base`를 받는다. Vite dev 서버는 `server.open: true`로 브라우저 창을 연다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Use cases

- 공지를 내기 전 예상 질문 뽑기: 라이선스 변경 공지로 하루치를 돌려 FAQ 점검 목록을 얻었다(해 봄, 1회). 반응의 세기는 모델 성향을 따른다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- 이해관계자별 입장 정리: 인터뷰로 4명에게 한 번씩 물었다(일부만). 페르소나를 먼저 읽어야 한다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (아이디어) 기능 변경 안내와 사용자 유형을 넣어 사용자 인터뷰 질문지를 다듬기. 실제 인터뷰를 대신하지 못한다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- (아이디어) OASIS 행동 기록(SQLite, `actions.jsonl`)으로 에이전트 수·활성 시간·모델을 바꿔 가며 멀티에이전트 시뮬레이션 비교. Zep 없이 도는 부분만으로 충분하다. [source: 2026-12-08-mirofish | as-of: 2026-12-08]

## Related

- [[graphiti]] — Zep의 그래프 엔진. MiroFish 2단계에서 Zep Cloud 안에서 도는 부분. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- [[persona-simulation]] — 페르소나를 LLM에 입힌 가상 사용자·응답자의 쓸모와 한계. [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- [[claude-code]] — `claude -p` 헤드리스 호출(이번 실험의 LLM 백엔드). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
- OASIS(camel-oasis) — CAMEL-AI의 소셜 시뮬레이션 엔진(MiroFish 4단계). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
