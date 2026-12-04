---
name: llm-app
description: LLM을 부르는 앱(상담 보조, 요약, 검색 증강, 사내 도우미)을 만들 때 프레임워크·SDK, 게이트웨이, 평가·관측, 벡터 저장소, 모델·임베딩·한국어 검색, 데이터 정책을 고를 때 읽는다. 주류 기본값을 먼저 두고, Fieldbook에서 써 본 게이트웨이(bifrost)·평가(promptfoo)·워크플로(mastra)·한국어 검색 실측(qmd)의 결과와 주의점을 얹는다. 2026-12-04 RAG·문서 검색 묶음의 그래프 RAG(lightrag), 목차 트리 RAG(pageindex), PDF 파서 셋(docling, markitdown, opendataloader-pdf) 실측도 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-bifrost, 2026-12-01-chrome-devtools-mcp, 2026-12-01-ecc, 2026-12-01-headroom, 2026-12-01-mastra, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-paperclip, 2026-12-01-pipelock, 2026-12-01-promptfoo, 2026-12-01-qmd, 2026-12-02-code-mode, 2026-12-02-knowledge-wiki, 2026-12-02-orca-herdr, 2026-12-04-gstack, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-context-engineering-skills, 2026-12-04-caveman, 2026-12-04-mem0, 2026-12-04-hindsight, 2026-12-04-cognee, 2026-12-04-graphiti, 2026-12-04-lightrag, 2026-12-04-pageindex, 2026-12-04-pdf-parsers]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 앱의 뼈대(SDK·프레임워크, 벡터 저장소, 모델·임베딩 선택, 형태소 분석기)는 주류 기본값으로 정한다. Fieldbook은 LLM 에이전트·RAG·평가·모델 라우팅을 실제 모델로 돌린 기록이 없다(Mastra도 결정적 워크플로만 돌렸다). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[litellm]]을 Fieldbook이 실행하지 않았다는 것은 감점 이유가 아니다. 위키의 근거는 headroom·agentsview 안에서 본 가격표 요청뿐이라 게이트웨이 판정을 하지 않았을 뿐이다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 게이트웨이 실측은 [[bifrost]] 하나다: 가짜 공급자 둘로 가중치·폴백·예산·캐시가 SDK `baseURL`만 바꿔 동작했지만, 기본값에서 다른 localhost 페이지가 가상 키 전체를 읽었고 요청 원문을 365일 보관한다(1회). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 평가는 [[promptfoo]] 결정적 어서션을 키 없이 돌려 봤다: 30케이스 약 1.2초, 실패하면 exit=100과 JUnit XML. 모델 채점과 레드팀 품질은 키가 없어 판단 밖이다(1회). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 한국어 검색은 작은 시험에서 방향만 봤다: 키워드(BM25/FTS5)는 조사가 붙은 질의에 0건이 나왔고, 질의 확장 모델이 한국어 질문을 엉뚱한 말로 바꿨으며, 임베딩을 Qwen3-Embedding-0.6B로 바꾸자 한 질문에서 정답이 1위로 올랐다(문서 4개, 질문 3개). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 가장 큰 주의점: 브라우저에 키를 두지 않는다. [[page-agent]]는 `apiKey`가 브라우저 코드에 그대로 들어가고 데모 번들은 화면 글자 전체를 중국 본토 테스트 LLM으로 보냈다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 가장 큰 빈칸: LLM 모델·임베딩 모델·형태소 분석기 선택과, 개인정보 국외이전·공급자 보관 정책은 Fieldbook이 다루지 않는다. 문서로 본 것은 Managed Agents 세션과 프로그래매틱 도구 호출 컨테이너가 ZDR 대상이 아니라는 정도다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02] [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 앱 SDK·프레임워크 — 호출이 몇 개뿐이면 공급자 공식 SDK를 직접 부른다(구조화 출력, 스트리밍, 프롬프트 캐싱, 배치). TypeScript 앱은 Vercel AI SDK, 에이전트·RAG 흐름이 커지면 LangGraph·LlamaIndex 같은 프레임워크를 본다. [[mastra]]도 TS 프레임워크의 하나이고 Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 게이트웨이 — 공급자 여러 개, 팀 키, 예산·폴백이 필요해질 때 둔다. [[litellm]](Python 생태계에서 흔함), OpenRouter, 클라우드(Bedrock·Vertex)의 리전 엔드포인트가 흔한 선택이다. LiteLLM은 2026년 3월(PyPI 1.82.7·1.82.8)과 10월(PyPI 1.107.0 wheel)에 배포판이 오염된 공급망 사고가 보도됐으니(웹 보도: BleepingComputer https://bleepingcomputer.com/news/security/popular-litellm-pypi-package-compromised-in-teampcp-supply-chain-attack , Mend https://www.mend.io/blog/teampcp-supply-chain-series-part-2/ ; Fieldbook 미검증, 공식 공지로 확인) 검증된 버전을 고정하고 `latest`를 쓰지 않는다. Fieldbook 결과는 아래. [일반 지식·웹 보도, Fieldbook 미검증 | as-of: 2026-12-04]
- 평가·관측 — 프롬프트 회귀는 [[promptfoo]]·DeepEval 같은 테스트 도구로 CI에 걸고, 호출 기록·비용·데이터셋 실험은 Langfuse 같은 관측 도구(셀프호스트 가능)로 본다. 실제 사례로 만든 골든셋 100~200건에서 시작한다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 벡터 저장소 — 이미 PostgreSQL이면 pgvector부터 쓴다(필터와 유사도 검색을 한 DB에서). 규모나 운영 요구가 커지면 전용 벡터 DB를 본다. 키워드(BM25)와 벡터를 RRF로 합치는 하이브리드와 재정렬기를 함께 둔다([[hybrid-search]]). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 한국어 검색·형태소 분석 — 키워드 쪽은 Kiwi(kiwipiepy), MeCab-ko, Elasticsearch·OpenSearch의 nori 같은 형태소 분석기로 토큰화하고 공백 토큰화나 영어 분석기를 그대로 쓰지 않는다. [[korean-search]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 모델·임베딩 선택 — 작업별로 싼 모델(요약·분류)과 큰 모델(초안·추론)을 나눈다. 임베딩은 bge-m3, multilingual-e5, Qwen3-Embedding, 한국어로 조정한 모델 등을 자체 골든셋의 Recall@k·nDCG로 비교해 고른다. 가격·한도·토큰 수는 공급자 문서와 토큰 세기 API로 잰다. [[embeddings]] [일반 지식 | as-of: 2026-12-04]
- 개인정보·데이터 정책 — 외부 LLM에 보낼 필드를 정하고 PII를 가린다(Presidio 등). 개인정보 국외이전 근거와 DPA, 공급자의 보관·학습 정책과 ZDR 대상 기능, 국내 리전 엔드포인트 여부를 먼저 확인한다. 검색 결과는 사용자 권한으로 걸러 다른 고객 데이터가 섞이지 않게 한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 사용자별 장기 기억 — 대화 기록 요약이나 자체 테이블로 충분한지 먼저 보고, 따로 계층이 필요하면 Mem0, Zep/Graphiti, Letta, Cognee 같은 메모리 계층을 본다. [[mem0]]·[[graphiti]]·[[cognee]]·[[hindsight]] Fieldbook 결과는 아래(로컬 모델 1회). [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 팀이나 FE 앱의 LLM 호출을 OpenAI 호환 주소 하나로 모으고 가상 키마다 모델·예산을 나눌 때 → [[bifrost]]: 0.7/0.3 가중치가 200건 중 134:66, 500이면 폴백, $0.01 예산이 23건 뒤 402, 의미 유사 캐시(유사도 0.983)가 동작했다. 서킷 브레이커가 없어 폴백마다 실패 공급자에 0.17~0.22초를 쓰고, 실제 공급자 형식 변환은 해 보지 않았으며, 주류 게이트웨이와 같은 조건으로 비교하지 않았다. 비용 바이너리 162.7MB·RSS 497MB, install_risk high, 근거 one-run(가짜 업스트림, 1회). [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- LiteLLM을 사내망·오프라인에서 쓸 때 참고만 → [[litellm]](문서 기준): `import litellm`이 GitHub raw `main`의 가격표를 받으려다 막히면 `Falling back to local backup.`으로 계속 동작했다(headroom 안에서). 게이트웨이·SDK로서의 판정은 없다. 비용 의존성 140MB, install_risk medium, 근거 docs-only. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프롬프트가 만드는 문구·JSON에 결정적 회귀 테스트를 CI로 걸 때 → [[promptfoo]]: `is-json`·`javascript`·`icontains`·`not-regex`·`rouge-n`이 서로 다른 실수를 잡았고, `echo` 프로바이더로 운영 로그 4건을 모델 호출 없이 사후 검사해 3건의 실패를 찾았다. 어서션도 틀리니(이모지 정규식이 ✏️를 놓침) 일부러 틀린 답을 섞어 둔다. 비용 설치 22초·653MB, install_risk high, 근거 one-run(고정 답, 1회). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- TypeScript 앱의 결정적 서버 로직(검증 → 변환 → 분기)을 워크플로로 떼고 단계별 트레이스를 볼 때만 → [[mastra]]: 세 입력이 모두 맞는 갈래로 갔고 워크플로 실행은 2~7ms였다. LLM 에이전트·RAG·평가는 돌리지 않았으니 그 기능으로 고르지 않는다. 비용 `node_modules` 378MB, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 한국어 검색을 설계할 때 실패 모양을 미리 볼 때 → [[qmd]] 실측: 키워드는 "로그인이 자꾸 풀리는 문제" 0건, 기본 질의 확장이 "표가 느려지는 문제"를 "자동차 수선"으로 바꿨고, `lex:`(조사 뺀 명사)·`vec:`(풀어 쓴 문장)로 나누면 정답이 0.99로 1위였다. 작은 시험이라 방향만 참고하고, qmd 자체는 로컬 문서 검색 CLI라 운영 앱의 검색 엔진이나 운영 데이터 시험대로 쓰지 않는다. 근거 one-run(문서 4개, 1회). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 임베딩 모델을 바꿀 때 → [[embeddings]]: qmd 기본 embeddinggemma-300M(318MB)은 영어 위주이고 README는 한국어에 Qwen3-Embedding-0.6B(610MB)를 권한다. 바꾸면 기존 벡터와 호환되지 않아 전부 다시 만든다(`qmd embed -f`). 근거 one-run(질문 3개 중 1개에서 1위 변화). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 페이지가 새로 그려지지 않는 관리 화면에 화면 코드 수정 없이 자연어 도우미를 붙일 때만 → [[page-agent]]: 검색·행 열기·8칸 폼 입력이 두 번 돌려도 같은 행동·값·DOM이었다. 못 하는 일 앞에서 멈추지 않고 삭제를 9번 눌렀으니 삭제·결재 버튼은 속성으로 숨기고 `maxSteps`를 낮춘다. 비용 단계당 prompt 4,283~10,404토큰, install_risk high, 근거 repeated(작업 4개 2회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 브라우저 앱이 LLM을 부를 때 → [[llm-gateway]]: page-agent의 `apiKey`는 브라우저에 드러나고, 브라우저에서 Bifrost 가상 키로 부르면 그 키가 사용자에게 보였다. 일반 사용자용 서비스는 자기 백엔드가 키를 들고 부른다. 근거 one-run. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 에이전트·RAG 앱의 컨텍스트 구성과 평가 계획을 짤 때 빠진 항목을 채우는 점검표로 → [[context-engineering-skills]](설계 지식 스킬, 실측 도구 아님): 설계 과제 A/B에서 스킬 쪽이 구성 요소 제거 실험·저하 실험·판정 모델 운영을 더했고(채점 분석자 10 대 11, 눈가림 8 대 11), 큰 방향은 스킬 없는 쪽과 같았다. 스킬 속 수치 7개 중 4개가 원문과 달랐다. 필요한 스킬 몇 개만 복사한다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- API 키로 부르는 자체 에이전트 앱에서 도구 결과(빌드 로그·큰 JSON)를 모델 앞에서 줄일 때만 → [[caveman]] 프록시(PAYG 요청만 압축, Vite 로그 −88.8%에 원인 줄 유지, 1회). 되찾기용 원본이 `~/.caveman/ccr.db`에 평문으로 남는다([[cautions-medium-2]] 171번). guides/context-cost.md. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 앱 안 챗봇에 사용자별 기억을 붙이고 영어 대화가 중심이면 → [[mem0]] → add 1회에 LLM 1회로 사실만 저장하고 검색은 LLM 없이 0.02~0.06초. add마다 입력 약 9천 토큰이 고정으로 든다(로컬 qwen3:8b, 1회). install_risk medium, 근거 one-run. [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 한국어 대화면 [[mem0]]는 `infer=False` + 다국어 임베딩(`bge-m3`)으로: 추출을 맡기면 기억이 영어로 저장되고 `nomic-embed-text`로는 한국어 질의 7개 중 1위 0개였다(1회). [source: 2026-12-04-mem0 | as-of: 2026-12-04]
- 기억을 서버로 따로 운영하고 추출용 LLM이 있으며 검색 근거를 보고 싶으면 → [[hindsight]] → recall은 LLM 0회·0.2초 안팎에 trace 제공, 대신 저장·답변에 LLM 23회·입력 146,146토큰(대화 5개 + reflect 2회 + mental model 1개, 로컬 qwen3:8b, 1회). (아이디어) 사용자별 bank + recall만 호출하는 구성이 가장 값싸다. install_risk medium, 근거 one-run. [source: 2026-12-04-hindsight | as-of: 2026-12-04]
- 문서에서 관계를 뽑아 물어야 하고 LLM이 있으면 → [[cognee]] → 생각을 끈 로컬 qwen3:8b가 엔티티 21개와 맞는 관계를 뽑았다(1회). 키 없는 GLiNER 길은 원문에 없는 관계를 넣었고 추출이 비어도 `Success`라 그래프를 꺼내 검토해야 한다. 구절 검색만이면 [[qmd]]. install_risk medium, 근거 one-run. [source: 2026-12-04-cognee | as-of: 2026-12-04]
- 바뀌는 사실의 이력이 필요하면 → [[graphiti]] → 로컬 qwen3:8b로 옛 사실 3개가 정확한 날짜로 무효 처리됨(1회), 메모 하나에 LLM 2~6번, 생각 모드는 꺼야 했고 기본 검색은 무효 사실을 섞음, MCP 서버 인증 없음. install_risk medium, 근거 one-run. [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- 문서 RAG에 그래프를 더해 보고 싶을 때 → [[lightrag]] → 패키지 하나에 서버·REST API·그래프 화면이 있고 `mode`만 바꿔 벡터 검색(`naive`)과 그래프 검색을 견줄 수 있다. 로컬 qwen3:8b에서는 그래프 모드가 naive보다 자주 틀렸고(질문 3개, 1회) 색인은 조각 하나에 LLM 2번(한국어 3편에 12번·19분 28초). README는 로컬 추출 모델 하한선으로 30B급을 든다. [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- 목차가 뚜렷한 긴 PDF에 근거 쪽과 함께 답 → [[pageindex]] → 질문 낱말이 본문과 어긋나도 노드 요약이 이어 줘 9/9를 맞혔지만 질문당 입력이 BM25 상위 3쪽의 9.3배(평균 18,961토큰)였다(로컬 qwen3:8b, 문서 15~48쪽, 1회). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- RAG 앞단에서 PDF를 마크다운으로 바꿀 때 → 표·다단이 많으면 [[docling]](22점 중 15, 한 장 6~14초, 1.6GB), 가볍고 빠르게는 [[opendataloader-pdf]] 로컬 모드(14점, 0.4초, 24MB + JRE), 코드 글자를 그대로 꺼내려면 [[markitdown]](6.5점이지만 코드 2/3). 직접 만든 한국어 PDF 6장, 1회. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[shadcn-skills]] — UI 컴포넌트 스킬이다(framework-skills, ui-design). 화면 라이브러리 선택은 LLM 앱 결정과 따로 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[pipelock]], [[agentshield]] — 코딩 에이전트의 바깥 길목·설정 검사 도구다(agent-safety). 앱 사용자 입력의 인젝션 방어가 아니다. [source: 2026-12-01-pipelock | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[headroom]], [[agentmemory]] — 코딩 에이전트의 도구 결과 압축·세션 기억이다(context-cost). 앱 사용자의 대화 기억이나 응답 압축 근거가 아니다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[orca]], [[openagents]], [[paperclip]] — 코딩 에이전트 운영 도구다(agent-ops). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[gstack]], [[superpowers]], [[ecc]], [[taste-skill]] — 코딩 에이전트의 개발 절차·QA·UI 스킬이다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[chrome-devtools-mcp]] — 에이전트용 FE 디버깅 서버다(fe-qa). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Avoid or be careful

- 운영 DB를 마크다운으로 내보내 qmd로 시험하는 식의 우회를 하지 않는다. 검색 품질은 실제 저장소(예: pgvector + 형태소 분석 BM25)에서 골든셋으로 잰다. qmd의 "첫 하이브리드 검색까지 17분"은 모델 2.1GB를 받는 시간이라 다른 측정에 옮기지 않는다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- page-agent: 데모 번들의 화면 전송([[cautions]] 1번), 삭제 9번(18번), 마스킹이 화면 텍스트에만 걸림([[cautions-medium]] 65번), 읽기 질문에도 조회 조건을 바꿈([[cautions-low]] 235번). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- Bifrost 기본값: 다른 localhost 페이지가 관리 API로 가상 키를 읽음([[cautions]] 9번), 요청 원문 365일([[cautions-medium]] 87번), `encryption_key` 없으면 공급자 키 평문(88번), MCP `instructions` 자동 주입(73번), 브라우저 가상 키(70번), 시작마다 가격표([[cautions-low]] 271번). "가격표를 못 받으면 시작하지 못한다"는 문서상 설명이고 Fieldbook이 확인한 것이 아니다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- promptfoo: 뷰어가 모든 인터페이스에 인증 없는 API로 열림([[cautions]] 23번), 끄는 설정에도 남는 텔레메트리([[cautions-medium]] 98번), 프롬프트 전체가 남는 debug 로그(91번), 레드팀 원격 생성의 프롬프트 템플릿 전송(72번), `.env` 자동 읽기와 환경 자격 증명으로 고르는 채점기(45번). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Mastra: `mastra dev`가 모든 인터페이스에 열림([[cautions-medium]] 36번, `MASTRA_HOST=localhost`), 사용 통계 기본 전송(96번, `MASTRA_TELEMETRY_DISABLED=1`), 트레이스에 이메일·전화번호가 남음(83번). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 시작할 때 가격표를 받는 도구(LiteLLM, Bifrost, agentsview)는 사내망에서 막히면 동작이 갈린다: [[cautions]]의 "시작할 때 가격표를 받는 것" 패턴. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 공급자 쪽 보관: Managed Agents 세션은 ZDR·HIPAA 대상이 아니고 지울 때까지 남으며([[cautions-medium]] 76번), 프로그래매틱 도구 호출 컨테이너는 최대 30일 보관·ZDR 아님([[cautions-low]] 252번, 둘 다 문서). 쓰는 기능마다 보관 정책을 확인한다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 1회 실측을 단정으로 옮기지 않는다: Bifrost·promptfoo·qmd 수치는 모두 가짜 업스트림·고정 답·작은 코퍼스에서 한 번 잰 값이다. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 메모리 플랫폼: mem0는 대화 속 비밀값을 기억으로 저장하고([[cautions-medium-2]] 199번) 텔레메트리가 기본 켜짐이며(208번) `mem0 init`은 에이전트 환경에서 클라우드 키를 만든다(200번, 코드로만). hindsight 서버는 `0.0.0.0`에 인증 없이 열리고([[cautions]] 30번) LLM 호출 전문이 `llm_requests`에 남는다([[cautions-medium-2]] 204번). cognee는 추출이 비어도 `Success`다(213번). graphiti는 같은 그룹의 나중 글이 앞 사실을 무효로 만들고(205번) 참고 MCP 서버에 인증이 없다([[cautions]] 35번). 모두 로컬 qwen3:8b 1회 실측이다. [source: 2026-12-04-mem0 | as-of: 2026-12-04] [source: 2026-12-04-hindsight | as-of: 2026-12-04] [source: 2026-12-04-cognee | as-of: 2026-12-04] [source: 2026-12-04-graphiti | as-of: 2026-12-04]
- [[lightrag]]: 서버 기본값 `HOST=0.0.0.0`·인증 없음([[cautions-medium-2]] 221번). `HOST=127.0.0.1`이나 `LIGHTRAG_API_KEY`부터. 로컬 Ollama면 `MAX_ASYNC_LLM=1`([[cautions-low-2]] 478번). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- microsoft/graphrag는 README가 유지보수 모드("won't be accepting new PRs or implementing new features")라고 밝힌다(Fieldbook 미실행, 문서 확인). [source: 2026-12-04-lightrag | as-of: 2026-12-04]
- [[pageindex]]: 50쪽 안쪽 문서는 BM25 상위 3쪽이 정답 쪽 9/9였다. 스캔 PDF는 로컬 모드가 거절한다. 기본 모델이 OpenAI라 모델·backend를 지정하지 않으면 문서가 나간다([[cautions-medium-2]] 224번). [source: 2026-12-04-pageindex | as-of: 2026-12-04]
- 한국어 스캔본은 세 파서 기본값으로 읽지 못했다(최고 71.4%). [[opendataloader-pdf]] 하이브리드 모드는 표에서 로컬 모드보다 나빴다(4점 → 0.5점, 1회). 하이브리드 서버는 `0.0.0.0`에 인증 없이 열리고([[cautions-medium-2]] 222번) 숨은 글 필터는 기본값이 아주 작은 글자만 거른다(226번). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Compared on the same bench

- 같은 코퍼스(영어 문서 22개 + 한국어 회의록 4개)에서 qmd 검색 방식 셋: `search`(BM25) 0.2초, `vsearch`(벡터) 2.5초, `query`(하이브리드와 재정렬) 3초 안팎. 정확한 이름·에러 문구는 키워드, 기억나는 대로 묻는 질문은 하이브리드가 나았고, 하이브리드는 1위와 나머지를 크게 벌렸다(1.00, 0.59, 0.28 대 키워드 0.43, 0.42, 0.41)(1회). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 같은 한국어 질문 3개에 임베딩 둘: 기본 embeddinggemma 대 Qwen3-Embedding-0.6B에서 한 질문은 정답이 1위로 올랐고 다른 한 질문은 2위만 달랐다(문서 4개, 참고용). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 같은 한국어 낱말에 키워드 검색 셋: qmd BM25는 "로그인이 자꾸 풀리는 문제" 0건, agentmemory BM25(앞부분 일치)는 1건, agentsview 웹 FTS5는 `스크롤`로 "스크롤이"를 놓쳤다. 셋 다 형태소 분석이 없다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Not covered

- LLM 모델 선택·가격, 임베딩 모델 벤치마크, 형태소 분석기(Kiwi, MeCab-ko, nori)를 실측하지 않았다. 일반 지식·웹 검색으로 보완한다.
- 공급자 SDK, Vercel AI SDK, LangChain·LlamaIndex, pgvector 같은 벡터 저장소, Langfuse 같은 관측 도구를 써 보지 않았다. 일반 지식·웹 검색으로 보완한다.
- LiteLLM·OpenRouter 등 다른 게이트웨이를 실행하지 않았고 Bifrost도 실제 공급자 형식 변환을 보지 않았다. 일반 지식·웹 검색으로 보완한다.
- 개인정보 국외이전, DPA, 공급자 보관·학습 정책, 검색 결과의 사용자 권한 필터는 다루지 않는다. 일반 지식·웹 검색으로 보완한다.
- promptfoo의 모델 채점(`llm-rubric` 등)과 레드팀 품질은 키가 없어 판단하지 못했다. 일반 지식·웹 검색으로 보완한다.
- 메모리 플랫폼(mem0, hindsight, cognee, graphiti, openviking, letta)은 로컬 qwen3:8b로 한 번씩만 돌렸다. 큰 상용 모델에서의 추출 품질·비용, 관리형 플랫폼, 공개 벤치마크(LoCoMo, LongMemEval) 재현은 다루지 않는다. 일반 지식·웹 검색으로 보완한다.
