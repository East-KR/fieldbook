---
name: memory-benchmarks
description: 에이전트 메모리 벤치마크(LoCoMo, LongMemEval) 점수를 읽는 법. 메모리 도구 README의 "1위"·R@5·QA 정확도 숫자가 무엇을 어떤 조건에서 잰 것인지, 누가 무엇을 주장하는지, Fieldbook이 직접 재현한 숫자가 무엇인지 볼 때 읽는다.
aliases: ["메모리 벤치마크", "memory benchmarks", "LoCoMo", "LongMemEval", "LongMemEval-S", "locomo10", "Recall@5", "R@5", "hit@5", "QA accuracy", "LLM judge", "메모리 벤치마크 1위", "agent memory benchmark", "AMB", "MemoryBench", "locomo-audit", "검색 재현율", "QA 정확도"]
metadata:
  type: concept
  repo: none
  homepage: https://github.com/xiaowu0162/LongMemEval
  license: none
  tags: [AI, 에이전트 메모리, LLM 평가, 문서 정리]
  status: reference-only
  last_verified: 2026-12-04
  sources: [2026-12-04-memory-benchmarks, 2026-12-04-mempalace, 2026-12-08-supermemory]
---

## Current picture

- 새로 실행하지 않고 프로젝트 README·벤치마크 문서와 벤치마크 저장소 README로 정리한 개념 노드다. Fieldbook이 직접 다시 얻은 숫자는 [[mempalace]]의 LongMemEval R@5 0.966(raw, 500문항)과 0.984(`hybrid_v4`, 450문항)뿐이고 각 1회다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 같은 벤치마크 이름 아래 두 종류의 숫자가 나온다: 검색 재현율(Recall@k, hit@k: 정답 세션이 위 k개 안에 있나, LLM 불필요)과 QA 정확도(찾은 기억으로 답을 쓰고 LLM judge가 채점). 둘은 서로 견줄 수 없다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- "1위"가 여럿인 이유: 종류(재현율/QA), 문항 수, 꺼내는 개수(top-k), 답변 모델, judge 모델과 규칙, 하네스가 프로젝트마다 다르다. 문서에 적힌 조건이 같은 줄은 한 쌍도 없었다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LoCoMo 분모는 1,986(전체) / 1,762(Cognee: 감사에 걸린 143 + open-domain 96 제외) / 1,540(adversarial 446 제외), LongMemEval 분모는 500 / 470(기권 30 제외) / 450(MemPalace held-out)으로 갈린다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 가장 중요한 주의점: README 헤드라인 숫자는 조건을 본문에서 확인하기 전에는 순위로 읽지 않는다. Mem0의 94.4는 관리형 플랫폼 점수이고, MemPalace의 96.6% raw는 MemPalace 모듈을 거치지 않는 ChromaDB 기준선이다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

다른 섹션: What the benchmarks measure, Who claims what, Reproduced by Fieldbook, Cross-citation conflicts, LoCoMo ground truth and judges, Limits, Checklist, Related.

## What the benchmarks measure

- LoCoMo(`snap-research/locomo`, ACL 2024): 공개본 `locomo10.json`은 두 사람의 대화 10개이고 README에 따르면 처음 공개한 50개 가운데 긴 것을 추린 부분집합이다. 질문마다 정답, 범주, 근거 발화 id가 있다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LoCoMo 문항은 Cognee 보고서 집계로 1,986개: single-hop 841, multi-hop 282, temporal 321, open-domain 96, adversarial 446. 대화마다 세션 19~32개. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LoCoMo 원래 채점기는 낱말 겹침 F1이고, 지금 발표되는 점수는 대부분 LLM judge 정확도다(Cognee 보고서 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LongMemEval(`xiaowu0162/LongMemEval`, ICLR 2025, MIT): 질문 500개, 정보 추출·여러 세션 추론·지식 갱신·시간 추론·기권을 본다. `longmemeval_s`는 약 11만 5천 토큰(세션 약 40개), `longmemeval_m`은 세션 약 500개, `oracle`은 정답 세션만. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LongMemEval 공식 채점 `evaluate_qa.py`는 `gpt-4o`를 judge로 쓴다. 데이터의 `answer_session_ids`로 세션 단위 검색 재현율을 따로 잴 수 있다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 두 벤치마크 모두 질문과 정답이 공개 파일에 들어 있고, README에 숨긴 평가 세트 언급이 없다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LongMemEval은 2025-09에 cleaned 판(`longmemeval-cleaned`)이 나왔고 2026-05에 LongMemEval-V2가 따로 공개됐다(README 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## Who claims what

- [[mempalace]]: LongMemEval R@5 96.6%(raw), 98.4%(hybrid v4, 튜닝에 안 쓴 450문항), ≥99%(LLM 재정렬). 검색 재현율. 100%는 문항 3개를 보고 고친 결과라 헤드라인에서 내렸다(문서 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[mempalace]]: LoCoMo R@10 60.3%(세션 단위, top-10), 88.9%(hybrid v5), 1,986문항, 재정렬 없음(문서 기준). top-50 재정렬의 R@10 100%는 세션이 19~32개뿐이라 공개 표에서 지웠다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[deja-vu]]: LongMemEval-S R@5 97.2%·hit@1 88.2%(500문항), 470문항 판 hit@1 88.9%, LoCoMo hit@1 71.9%, LLM 호출 0회(README 기준, 미재현). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[ai-memory]]: LongMemEval-S hit@5 0.953(LLM 없음)·0.940(로컬 임베딩), 기권 30개를 뺀 470문항, 실제 수집 훅 경유. 세션을 통째로 색인하는 component 모드는 0.972(문서 기준, 미재현). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- Supermemory: README가 LongMemEval·LoCoMo·ConvoMem "#1"이라고 적고 표에는 점수 대신 순위만 있다. LongMemEval Recall@15 95%(README 기준, 클론하지 않음). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[mem0]]: LongMemEval 94.4(472/500), LoCoMo 92.5(1,425/1,540). 관리형 플랫폼, top_200, 오픈소스 SDK에 없는 최적화 포함. 평가 하네스 기본 답변·채점 모델은 `gpt-4o`(문서 기준, 미재현). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[mem0]] 오픈소스 경로: LongMemEval 91.0%(GPT-5 추출), 89.8%(GPT-OSS-120B 추출), GPT-5가 답변·채점(`mem0ai/memory-benchmarks` README 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[hindsight]]: LongMemEval-S 94.6%, LoCoMo 92.0%. AMB 하네스에서 Gemini가 답하고 채점. 예전 블로그 글에는 91.4%(문서 기준, 미재현). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- EverOS(`EverMind-AI/EverOS`): LoCoMo 94.61%(1,540문항, 감사가 짚은 99문항을 고친 정답으로 재채점, `gpt-4.1-mini`), LongMemEval 94.00%(500문항, `gemini-3.6-flash`)(README 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[openviking]]: LoCoMo 80.32~82.86%(에이전트 세 종에 붙였을 때, 붙이기 전 24.20~57.21%), Doubao 2.0 Pro. 단발 비교용 스크립트는 adversarial을 건너뛰고 기본 채점 프롬프트가 느슨한 쪽(`--strict-prompt`가 따로 있음)(문서 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[cognee]]: LoCoMo 약 91%(1,762문항, 두 실행 90.7%·91.3%), 전체 1,986문항으로는 85.2~85.6%. `gpt-5-mini` 답변, `gpt-5.1` judge, 설정을 같은 대화 10개에서 다듬었다고 밝힘(보고서 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- [[claude-mem]]: LoCoMo 1,535개 질의로 검색 순위 방식을 비교(R@10 0.451 → rrf k=5 0.615). 헤드라인이 아니라 내부 비교(문서 기준). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## Reproduced by Fieldbook

- [[mempalace]] 레포 스크립트 `benchmarks/longmemeval_bench.py`를 `longmemeval_s_cleaned.json`(277MB)에 돌려 raw 500문항 Recall@5 0.966(3분 5초), `--mode hybrid_v4 --held-out` 450문항 0.984를 얻었다. 각 1회. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- raw 모드는 mempalace 모듈을 부르지 않는다: 세션별 사용자 발화를 이어 붙여 `chromadb.EphemeralClient()`에 넣고 기본 임베딩 all-MiniLM-L6-v2로 조회하는 기준선이다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 질문당 세션 평균 47.7개라 무작위 5개의 적중률이 18.9%이고, 정답 세션을 전부 찾은 비율(recall_all@5)로 다시 세면 0.850이다. [source: 2026-12-04-mempalace | as-of: 2026-12-04]
- 그 밖의 모든 숫자(QA 정확도 전부, deja-vu·ai-memory 재현율, LLM 재정렬)는 재현하지 않았다. 이 글을 쓰면서 새로 돌린 실행은 없다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

- [[supermemory]]의 LongMemEval·LoCoMo·ConvoMem "#1"은 재현하지 않았다. 대신 셀프 호스팅 서버 0.0.9에 [[mem0]] 글의 합성 대화 8개와 질의 14개를 넣어 1위 적중을 쟀다: qwen3:8b+기본 영어 임베딩 영어 6/7·한국어 2/7, qwen3:8b+bge-m3 5/7·5/7, Haiku+bge-m3 5/7·6/7(각 1회). 벤치마크와 같은 과제가 아니다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
- supermemory 셀프 호스팅 서버의 소스는 비공개다(릴리스 `manifest.json`의 `"source": {"visibility": "private"}`). README 점수가 이 바이너리로도 나오는지는 확인할 수 없다. [source: 2026-12-08-supermemory | as-of: 2026-12-08]
## Cross-citation conflicts

- CONFLICT: Hindsight 블로그(2026-05-12 글)는 Mem0의 LongMemEval을 49.0%, 다른 글(2026-05-21)은 67.6%로 적는다; Mem0 README(2026-12-04 확인)는 94.4를 내걸고 옛 알고리즘 점수를 67.8로 적는다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- CONFLICT: Supermemory README는 LongMemEval 1위라고 적는다; Hindsight 블로그는 Supermemory를 LongMemEval-S 81.6%로 적는다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- Hindsight README는 자기 점수가 Virginia Tech Sanghani Center와 The Washington Post에서 독립 재현됐고 다른 점수는 각 회사의 자체 보고라고 적는다(Fieldbook 미확인). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- AMB README는 하네스·judge 프롬프트·모델을 조금만 바꿔도 정확도가 두 자릿수로 움직일 수 있다고 적는다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## LoCoMo ground truth and judges

- `dial481/locomo-audit`에 따르면 LoCoMo 1,540문항 가운데 99개(6.4%)의 정답이 틀려 이론상 최고점이 93.57%다. 일부러 틀린 두루뭉술한 답의 62.81%를 judge가 맞다고 했고, 메모리 없이 대화 전체를 `gpt-4.1-mini`에 넣으면 92.62%가 나왔다고 한다(감사 저장소 주장, Fieldbook 미검증). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- Cognee 보고서 부록의 judge 비교(2026-10-19 확인분): Mem0 현재 벤치마크는 날짜 14일 이내·여러 항목 중 하나면 정답, Mem0 옛 평가기·Zep·Hindsight AMB·Supermemory 현재 LoCoMo 경로는 "같은 주제" 프롬프트, Cognee는 항목 절반 이상. adversarial은 Cognee가 헤드라인에 넣고 Mem0·Hindsight·Supermemory는 뺀다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- Mem0 문서는 judge 흔들림으로 ±1점, Cognee 보고서는 두 실행 사이에 판정 70개가 뒤집혔다고 적는다. 1점 차이로 순위를 가릴 수 없다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## Limits

- Hindsight 블로그와 AMB README는 LoCoMo·LongMemEval이 32K 컨텍스트 시절 설계라 지금은 대화 전체를 컨텍스트에 넣는 방식도 경쟁력 있는 점수가 나온다고 적는다. Mem0 평가 문서도 큰 컨텍스트·최신 모델로 점수를 올릴 수 있다고 적는다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 두 회사 모두 100만~1,000만 토큰 규모의 BEAM을 더 중요한 벤치마크로 내세운다. BEAM은 이 노드의 범위 밖이다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 어느 숫자도 한국어나 코딩 세션을 재지 않는다. LoCoMo는 두 사람의 대화, LongMemEval은 사용자와 챗 어시스턴트의 대화다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 논문 본문은 읽지 않았고 README와 각 프로젝트 문서의 설명을 따랐다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## Checklist

- 검색 재현율인가 QA 정확도인가(R@k, hit@k면 재현율). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 분모가 몇 문항인가(LoCoMo 1,986 / 1,762 / 1,540, LongMemEval 500 / 470 / 450). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- k가 몇인가. 대화의 세션 수보다 k가 크면 재현율은 뜻이 없다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 답변 모델과 judge 모델, judge가 날짜 오차·부분 정답을 어디까지 인정하는가. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 오픈소스로 나오는 점수인가 관리형 플랫폼 점수인가. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- LLM 재정렬이나 에이전트 반복 검색이 들어갔는가. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 튜닝에 쓴 문항과 채점한 문항이 같은가(held-out 점수가 있으면 그쪽). [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- 누가 몇 번 돌렸는가. 스크립트와 문항별 결과 파일이 있는가. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]
- (아이디어) 도구를 고를 때는 공개 점수보다 자기 세션 기록에서 만든 질문 스무 개쯤으로 직접 재 보는 편이 낫다. [source: 2026-12-04-memory-benchmarks | as-of: 2026-12-04]

## Related

- [[agent-memory]] — 메모리 도구 전체 비교.
- [[mempalace]], [[mem0]], [[hindsight]], [[deja-vu]], [[ai-memory]], [[openviking]], [[cognee]], [[claude-mem]] — 이 노드가 숫자를 모은 프로젝트.
