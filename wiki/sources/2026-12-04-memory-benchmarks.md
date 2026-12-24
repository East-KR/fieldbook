---
name: 2026-12-04-memory-benchmarks
description: "원문 글: 에이전트 메모리 벤치마크, 측정 지표와 평가 조건이 달라 나란히 비교할 수 없는 점수. 에이전트 메모리 프로젝트들이 내세우는 LoCoMo와 LongMemEval 점수를 평가 지표 종류와 세부 실험 조건별로 구분해 읽는 기준을 정리했습니다."
metadata:
  type: "article"
  title: "에이전트 메모리 벤치마크, 측정 지표와 평가 조건이 달라 나란히 비교할 수 없는 점수"
  date: "2026-12-04"
  repo: "xiaowu0162/LongMemEval"
  tags: ["AI", "에이전트 메모리", "LLM 평가", "문서 정리"]
  reading_minutes: 17
  byline: "github.com/xiaowu0162/LongMemEval 읽는 데 17분 2026-12-04 기준 README 및 문서"
  human_page: "../../site/2026-12-04-memory-benchmarks.html"
---

# 에이전트 메모리 벤치마크, 측정 지표와 평가 조건이 달라 나란히 비교할 수 없는 점수

에이전트 메모리 프로젝트들이 내세우는 LoCoMo와 LongMemEval 점수를 평가 지표 종류와 세부 실험 조건별로 구분해 읽는 기준을 정리했습니다.

## 요약

에이전트 메모리 프로젝트들이 내세우는 LoCoMo와 LongMemEval 점수는 지표 종류와 세부 평가 조건이 서로 달라 단일 순위로 비교할 수 없습니다. 신규 실행 없이 공식 문서와 벤치마크 저장소를 대조해 정리했으며 직접 재현한 수치는 MemPalace의 R@5 0.966과 0.984 두 건뿐입니다.

**판정: 세부 평가 조건을 함께 대조하는 용도로 권장** README 상단 벤치마크 수치는 절대 순위표가 아니라 해당 프로젝트가 평가 조건과 한계를 얼마나 투명하게 공개하는지 가늠하는 자료로 읽어야 합니다. 지표 종류, 문항 분모, 답변 및 채점 모델이 모두 일치하는 조합은 한 쌍도 없었습니다.

### 벤치마크 점수가 산출되는 5단계 경로

1. **평가 문항 선택**: LoCoMo는 1,986, 1,762, 1,540 중 하나를, LongMemEval은 500, 470, 450 중 하나를 씁니다.
2. **적재 및 상위 k 검색**: 원문 색인 또는 LLM 추출 후 상위 5개부터 200개까지 서로 다른 개수를 꺼냅니다.
3. **검색 중단 시 재현율**: 상위 k개 안에 정답 세션이 있는지만 세며 LLM 호출이 필요 없습니다.
4. **답변 생성 및 판정**: 답변 모델이 문장을 작성하고 별도 judge 모델이 정오답을 채점합니다.
5. **최종 채점 시 QA 정확도**: 메모리 검색력 외에 답변 모델 성능과 채점 프롬프트 관대함이 함께 반영됩니다.

### 여러 도구가 동시에 벤치마크 1위를 주장하는 배경

Supermemory는 전 부문 1위, Hindsight는 최고 정확도, Mem0는 94.4점, MemPalace는 96.6%, deja-vu는 97.2%를 각각 첫 화면에 걸어 두고 있습니다.

허위 수치가 아니라 각자 설정한 지표와 조건 안에서 산출된 값이지만 기준이 모두 달라 한 줄로 비교할 수 없습니다.

- 96.6 %: MemPalace LongMemEval R@5, 검색 재현율
- 94.4 점: Mem0 LongMemEval, 유료 플랫폼 QA 정확도
- 94.6 %: Hindsight LongMemEval-S, 자체 하네스 QA 정확도
- #1: Supermemory README 요약표, 구체 점수 미기재

### 문항과 정답이 모두 열려 있는 두 공개 문제집

두 벤치마크 모두 장문 대화 기록 기반 질의응답 데이터셋이며 비공개 평가 세트가 없어 정답을 본 상태로 튜닝이 가능합니다.

LoCoMo는 원래 어절 F1 지표였으나 최근에는 LLM judge 정확도로 바뀌었고 LongMemEval은 `gpt-4o` QA 채점과 정답 세션 ID 기반 검색 재현율 측정을 모두 지원합니다.

**LoCoMo**

- Snap Research, ACL 2024 공개
- 대화 10개, 전체 1,986문항
- 답이 없는 adversarial 446개 제외 시 1,540문항
- 원작 F1 대신 프로젝트별 LLM judge 보편화

**LongMemEval**

- ICLR 2025 공개, 총 500문항
- S판 기준 문항당 약 40~50개 세션
- 공식 스크립트는 `gpt-4o` 채점 QA 정확도
- 정답 세션 ID로 무호출 Recall@k 측정 가능

### 검색 재현율과 QA 정확도는 직접 비교 불가

상위 k개 안에 정답 세션이 하나만 걸려도 적중으로 세는 검색 재현율과 최종 답변까지 채점하는 QA 정확도는 전혀 다른 지표입니다. MemPalace 문서 역시 재현율 100%가 QA 정확도 40%로 이어질 수 있다고 명시합니다.

같은 QA 정확도끼리도 조회 개수가 20개에서 200개로 다르고 채점 모델도 `gpt-4o`, Gemini, `gpt-5.1`, Doubao로 갈려 프롬프트 차이만으로 점수가 두 자릿수씩 움직입니다.

*[그림] 직접 제작한 5단계 구조도입니다. 파란색 검색 단계에서 멈추면 재현율, 주황색 채점까지 거치면 QA 정확도입니다.*

### 지표 종류와 평가 주체에 따라 갈리는 LongMemEval 점수

발표된 LongMemEval 점수를 두 줄로 나누면 상단 MemPalace, deja-vu, ai-memory, Supermemory는 검색 재현율이고 하단 Mem0, Hindsight, EverOS는 QA 정확도입니다.

Mem0의 94.4점은 오픈소스 미포함 최적화가 들어간 관리형 플랫폼 점수이며 타사 블로그 인용에서는 같은 도구가 49.0%나 67.6%로 표기되기도 합니다.

*[그림] 공식 문서 수치를 두 갈래로 분리한 도식입니다. 녹색 칸 두 개만 직접 재현해 확인한 값입니다.*

### 직접 재현한 MemPalace 수치는 순수 ChromaDB 기준선에 해당

277MB 데이터셋으로 MemPalace 스크립트를 1회씩 실행해 500문항 raw 모드 0.966과 450문항 `hybrid_v4` 0.984를 동일하게 얻었습니다.

다만 코드 확인 결과 raw 모드는 제품 고유 모듈 없이 세션 발화를 ChromaDB 기본 임베딩에 바로 넣는 기준선이었으며 정답 세션 전수 포함 기준으로 다시 세면 0.850으로 낮아집니다.

- 0.966 R@5: 500문항 raw 모드 1회 재현치, 공식 96.6% 일치
- 0.984 R@5: 450문항 `hybrid_v4` 1회 재현치, 공식 98.4% 일치
- 18.9 %: 평균 47.7개 세션 중 무작위 5개 선택 시 적중 확률
- 0.850: 정답 세션 전수 포함 기준으로 재집계한 비율

### 원본 정답지 오류와 분모 보정이 뒤섞인 LoCoMo

감사 저장소 locomo-audit은 1,540문항 중 99개 정답지 오류로 이론상 상한이 93.57%이며 메모리 없이 대화 전문만 컨텍스트에 넣어도 92.62%가 나온다고 지적합니다.

이에 따라 프로젝트마다 문제 문항을 수정하거나 제외하면서 동일 실행에서도 분모에 따라 약 6점 격차가 발생합니다.

1. **전체 1,986문항**: 무삭제 전체 세트로 Cognee는 여기서 85.2~85.6%를 기록했습니다.
2. **정제 1,762문항**: 감사 지적 143문항과 open-domain 96문항을 뺀 Cognee 세트로 약 91%가 나옵니다.
3. **기본 1,540문항**: adversarial 446개를 뺀 분모로 Mem0 92.5점과 EverOS 94.61%가 사용합니다.
4. **정답 보정 재채점**: EverOS는 오류 지적 99문항의 정답을 고쳐 채점했습니다.

### 32K 시절 벤치마크의 한계와 5대 확인 기준

벤치마크 참여사들 스스로도 긴 컨텍스트 모델 시대에는 단순 전문 주입만으로도 고득점이 나와 변별력이 낮다고 밝히고 있습니다.

따라서 헤드라인 숫자 대신 아래 핵심 조건들을 먼저 대조해 읽어야 합니다.

- R@k나 hit@k 같은 무호출 검색 재현율인지 최종 답변까지 매긴 QA 정확도인지 구분합니다.
- 전체 문항 분모와 상위 조회 개수 k가 전체 세션 수 대비 과도하지 않은지 확인합니다.
- 답변 모델과 채점 judge 모델 종류 및 부분 정답 허용 기준을 살핍니다.
- 오픈소스 단독 재현 점수인지 유료 관리형 플랫폼 전용 점수인지 구분합니다.
- 튜닝 문항 분리 여부와 반복 실행 횟수, 원시 결과 파일 공개 여부를 점검합니다.

### 검증 결과

**강점**

- 본문과 부속 문서에서 플랫폼 전용 여부와 철회 이력을 투명하게 밝히는 프로젝트 다수
- API 키 없이 수 분 안에 직접 돌려 볼 수 있는 검색 재현율 스크립트 공개
- 주요 벤치마크 평가 하네스 소스 코드의 오픈소스 공개

**한계**

- 상단 배너에 조건 없이 숫자만 걸려 재현율과 QA 정확도가 혼동됨
- 하네스 제작사가 자체 하네스 1위를 차지하고 타사 인용 수치는 수십 점 격차 발생
- 1~2회 실행 기준 채점 흔들림이 커서 1점 안팎 차이로 우열 판별 불가
- 한국어 대화나 실제 코딩 에이전트 세션 시나리오는 전혀 다루지 않음

### 적합한 상황

**적합한 경우**

- 메모리 도구 README의 고득점 수치를 객관적으로 해석하려는 개발자
- 팀 기술 검토 자료에 벤치마크 지표를 정확한 조건과 함께 인용해야 할 때

**맞지 않는 경우**

- 단일 점수로 메모리 도구 절대 순위를 가려내려는 경우
- 백만 토큰급 BEAM 벤치마크의 직접 실측 결과를 찾는 경우

### 활용 시나리오

- **메모리 도구 후보의 기술 문서 신뢰도를 평가할 때** [아이디어]: 헤드라인 점수 대신 제외 문항과 채점 기준 공개 수준을 보고 후보를 거르며 실무 선택은 저장 구조와 한국어 품질로 판단합니다.
- **팀에 메모리 도구의 벤치마크 성적을 공유할 때** [아이디어]: 단순 1위 표기 대신 500문항 무호출 검색 재현율 R@5 96.6%처럼 지표 종류와 분모 조건을 한 줄로 병기합니다.
- **공개 벤치마크 구조를 익힌 뒤 자체 평가셋을 만들 때** [일부 확인]: MemPalace 무키 스크립트 실행까지 확인했으며 이후 실제 팀 코딩 세션 질문 20개로 후보를 비교하는 구성은 아이디어입니다.

### 시작 명령

MemPalace 저장소 안에서 API 키 없이 LongMemEval 데이터 구조와 재현율을 확인하는 명령입니다.

```
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
```

## 세 줄 요약

- LoCoMo와 LongMemEval은 장문 대화 기억력을 평가하는 공개 데이터셋이지만 동일 벤치마크 이름 아래 두 가지 다른 지표가 혼용됩니다. 정답 세션 검색 여부만 세는 검색 재현율과 최종 답변문을 생성해 LLM이 채점하는 QA 정확도입니다.
- 여러 프로젝트가 동시에 1위를 주장하는 까닭은 측정 조건이 서로 다르기 때문입니다. Mem0의 LongMemEval 94.4점은 관리형 플랫폼 QA 정확도이고 Hindsight의 94.6%는 자체 하네스 Gemini 채점값이며 MemPalace의 96.6%는 검색 재현율입니다. LoCoMo 역시 평가 문항 분모부터 1,986, 1,762, 1,540으로 갈립니다.
- 이번 비교표 가운데 직접 재현한 수치는 MemPalace의 LongMemEval R@5 0.966과 0.984 두 건뿐이며 각 1회 측정치입니다. 나머지 수치는 각 프로젝트 공개 문서를 대조해 정리했고 말미에 벤치마크 수치 검토용 8개 점검 항목을 덧붙였습니다.

> **주의: 신규 실행 없이 공식 문서와 기존 기록으로 정리한 글입니다**
>
> 각 프로젝트의 README 및 벤치마크 문서와 원본 데이터셋 저장소 문서를 대조해 작성했습니다. QA 정확도 재현에는 상용 API 키와 대형 모델 비용이 필요해 생략했으며 직접 실행 수치는 당일 MemPalace 검증에서 확보한 LongMemEval 재현율 두 건만 인용했습니다. 도식 두 장은 수집한 구조를 바탕으로 직접 제작했습니다.

여러 에이전트 메모리 도구의 README를 나란히 읽어 보면 일제히 최고 성능을 내세웁니다. Supermemory는 주요 메모리 벤치마크 전 부문 1위라 적고 Hindsight는 현존 최고 정확도를 주장하며 Mem0는 LongMemEval 94.4점, MemPalace는 96.6%, deja-vu는 97.2%를 상단에 배치합니다.

허위 수치가 아니라 각자 설정한 평가 조건 안에서는 성립하는 결과입니다. 다만 지표 종류와 세부 설정이 모두 달라 단일 순위표로 줄 세울 수 없으므로 두 벤치마크의 구조부터 짚고 프로젝트별 산출 조건을 한 표에 모았습니다.

## 공개 문제집인 LoCoMo와 LongMemEval의 기본 구조

두 데이터셋 모두 긴 대화 기록을 입력한 뒤 세부 사실을 묻는 질의응답 문제집입니다. 문항과 정답 파일 전체가 공개되어 있고 별도 비공개 평가 세트가 없어 문제와 정답을 모두 열람한 상태에서 시스템을 튜닝할 수 있습니다.

### LoCoMo

[LoCoMo](https://github.com/snap-research/locomo)는 Snap Research가 ACL 2024 논문과 함께 공개한 데이터셋으로 배포본 `locomo10.json`에 두 화자의 장문 대화 10개가 들어 있습니다. 초기 arXiv 50개 대화 중 긴 대화만 추린 부분집합이며 각 문항마다 정답, 유형 범주, 근거 발화 ID가 붙어 있습니다.

Cognee의 LoCoMo 분석 보고서 집계 기준 전체 문항은 1,986개이며 single-hop 841, multi-hop 282, temporal 321, open-domain 96, adversarial 446개로 나뉩니다. 대화에 없는 내용을 물어 언급 없음으로 답해야 하는 adversarial 446개를 제외하면 1,540개가 남으며 다수 프로젝트가 이 1,540개를 분모로 씁니다.

논문 원작 채점기는 정답과 어절 중복을 세는 F1 지표였으나 최근 프로젝트들이 발표하는 점수는 대부분 별도 채점 모델인 LLM judge가 정오답을 판정한 정확도라 원논문 수치와 직접 비교하기 어렵습니다.

### LongMemEval

[LongMemEval](https://github.com/xiaowu0162/LongMemEval)은 ICLR 2025 채택 벤치마크로 총 500문항으로 단편 정보 추출, 다중 세션 추론, 변경 사실 추적, 시간 추론, 기권 응답을 평가합니다. 문항별 대화 기록 규모에 따라 Llama 3 기준 약 11만 5천 토큰인 `longmemeval_s`와 약 500세션 규모인 `longmemeval_m`, 정답 세션만 추린 `oracle` 파일로 나뉩니다.

공식 평가 스크립트 `evaluate_qa.py`는 `gpt-4o`를 채점 모델로 호출해 답변 정확도를 매기지만 데이터셋에 정답 세션 식별자인 `answer_session_ids`도 들어 있어 답변 생성 없이 검색 재현율만 별도 계산할 수 있습니다. 2025년 9월 노이즈를 정제한 cleaned 판이, 2026년 5월 LongMemEval-V2가 추가로 공개되었습니다.

|  | LoCoMo | LongMemEval |
| --- | --- | --- |
| 출처 학회 | Snap Research, ACL 2024 | ICLR 2025 |
| 문항 규모 | 대화 10개, 총 1,986문항이며 adversarial 제외 시 1,540문항 | 총 500문항이며 S판은 문항당 약 40~50개 세션 |
| 원작 기본 지표 | 어절 중복 F1 | `gpt-4o` 채점 기반 QA 정확도 및 세션 검색 재현율 병행 가능 |
| 최근 발표 지표 | 대부분 LLM judge 정확도를 쓰나 채점 프롬프트는 프로젝트마다 상이 | QA 정확도와 검색 Recall@k 혼용 |
| 비공개 평가 세트 | 없음, 문항과 정답 전체 공개 | 없음, 문항과 정답 전체 공개 |
| 데이터 라이선스 | 감사 저장소 표기 기준 CC BY-NC 4.0 | MIT |

## 점수를 좌우하는 다섯 단계 설정 변수

벤치마크 수치는 평가 문항 선별, 대화 적재, 질의 검색, 답변 생성, 정오답 채점 다섯 단계를 거쳐 산출되며 각 단계의 선택지가 최종 점수를 크게 바꿉니다.

*[그림] 평가 파이프라인 5단계 도식입니다. 3단계 검색에서 멈추면 재현율이 되고 5단계 채점까지 거치면 QA 정확도가 됩니다.*

가장 근본적인 차이는 중단 지점입니다. 검색 단계까지만 실행해 상위 k개 결과 안에 정답 세션이 포함되었는지 세면 R@5, hit@5, Recall@15 등으로 표기하는 검색 재현율이며 LLM 호출 없이 측정할 수 있습니다. 반면 답변 생성과 채점까지 마친 QA 정확도에는 검색 성능뿐 아니라 답변 모델의 추론력과 채점 모델의 관대함이 함께 반영됩니다.

따라서 두 지표는 직접 비교할 수 없습니다. MemPalace의 `docs/HISTORY.md`가 명시하듯 상위 5개 안에 정답 세션이 하나만 걸려도 적중으로 세는 검색 재현율이 100%라도 최종 답변 생성 단계에서 틀리면 QA 정확도는 40%에 그칠 수 있습니다.

동일한 QA 정확도 안에서도 조회 개수와 채점 모델이 다릅니다. Mem0는 상위 200개 기억을 꺼내는 top\_200 조건인 반면 Cognee는 top-k 20을 씁니다. 기본 채점 모델 역시 Mem0 하네스는 `gpt-4o`, Hindsight의 AMB는 Gemini, Cognee는 `gpt-5.1`, OpenViking은 Doubao를 사용하며 AMB 문서는 프롬프트와 모델 변경만으로 정확도가 두 자릿수 이상 흔들린다고 밝히고 있습니다.

## 프로젝트별 발표 수치와 세부 산출 조건 대조

먼저 LongMemEval 발표 수치만 검색 재현율과 QA 정확도 두 갈래로 분리해 시각화했습니다.

*[그림] 각 프로젝트 공식 문서 수치를 재현율과 QA 정확도로 나누어 그린 도식입니다. 녹색 항목만 Fieldbook이 직접 재현한 수치입니다.*

LoCoMo까지 포함한 2026-12-04 기준 각 프로젝트 공식 발표 수치와 측정 조건 전체 비교표입니다.

| 프로젝트 | 발표 수치 | 지표 종류 | 세부 측정 조건 | Fieldbook |
| --- | --- | --- | --- | --- |
| MemPalace | raw 모드 LongMemEval R@5 96.6%, hybrid v4 98.4%, LLM 재정렬 99% 이상 | 검색 재현율 | 오픈소스 내장 스크립트이며 raw와 hybrid는 LLM 미사용. 98.4%는 튜닝 제외 450문항 기준이며 100% 수치는 상단에서 철회 | 각 1회 실행으로 0.966, 0.984 재현 확인. 재정렬은 API 키 필요 |
| MemPalace | 세션 단위 LoCoMo R@10 60.3%, hybrid v5 88.9% | 검색 재현율 | 전체 1,986문항, top-10, 재정렬 미사용 | 미실행 |
| deja-vu | LongMemEval-S R@5 97.2%, hit@1 88.2%. LoCoMo hit@1 71.9% | 검색 재현율 | 500문항, LLM 호출 0회이며 470문항 기준에서는 hit@1 88.9% | 미실행 |
| ai-memory | LLM 없는 LongMemEval-S hit@5 0.953, 로컬 임베딩 기준 0.940 | 검색 재현율 | 기권 30문항 제외 470문항 대상이며 실제 수집 훅 경유 적재. 세션 통째 색인 시 0.972 | 미실행 |
| Supermemory | LongMemEval, LoCoMo, ConvoMem 1위 표기 및 LongMemEval Recall@15 95% | 순위 표기 및 검색 재현율 | README 요약표에 구체 점수 대신 1위만 기재하고 k=15 적용 | README 문서만 확인 |
| Mem0 플랫폼 | LongMemEval 94.4 (472/500), LoCoMo 92.5 (1,425/1,540) | QA 정확도 | 유료 관리형 플랫폼 top\_200 기준이며 오픈소스 SDK 미포함 최적화 적용. 하네스 기본 모델 `gpt-4o` | API 키 필요로 미실행 |
| Mem0 오픈소스 | GPT-5 추출 기준 LongMemEval 91.0%, GPT-OSS-120B 추출 기준 89.8% | QA 정확도 | 셀프 호스팅 구성이며 답변과 채점 모두 GPT-5 사용 | API 키 필요로 미실행 |
| Hindsight | LongMemEval-S 94.6%, LoCoMo 92.0% | QA 정확도 | 자체 운영하는 AMB 하네스에서 Gemini로 답변 및 채점 수행, 구형 문서 수치는 91.4% | 미실행 |
| EverOS | 1,540문항 기준 LoCoMo 94.61%, 500문항 기준 LongMemEval 94.00% | QA 정확도 | 외부 감사가 오류로 지목한 99문항 정답을 수정해 LoCoMo 재채점. 답변 모델은 `gpt-4.1-mini`와 `gemini-3.6-flash` | README 문서만 확인 |
| OpenViking | 에이전트 3종 연결 기준 LoCoMo 80.32~82.86% | 에이전트 종단 QA 정확도 | Doubao 2.0 Pro 기반이며 미연결 시 24.20~57.21%. 단발 비교 스크립트는 adversarial을 건너뛰고 관대한 채점 프롬프트 사용 | 미실행 |
| Cognee | 1,762문항 기준 LoCoMo 약 91%, 전체 1,986문항 기준 85.2~85.6% | QA 정확도 | `gpt-5-mini` 답변 및 `gpt-5.1` 채점으로 2회 실행해 90.7%, 91.3% 기록. 동일 대화 10개에서 설정을 튜닝했음을 명시 | 미실행 |
| claude-mem | rrf k=5 기준 LoCoMo R@10 0.451에서 0.615 | 검색 재현율 | 1,535개 질의 대상이며 대외 홍보용이 아닌 내부 순위 결합 방식 비교 수치 | 미실행 |

표에서 확인되듯 지표 종류부터 두 갈래로 나뉘고 문항 분모, 상위 k값, 답변 모델, 채점 모델까지 완전히 일치하는 조합은 단 한 쌍도 없습니다.

### 평가 주체에 따라 수십 점씩 벌어지는 타사 인용 수치

경쟁사 점수를 인용할 때는 격차가 더욱 커집니다. Hindsight 블로그는 글에 따라 Mem0의 LongMemEval 점수를 49.0% 또는 67.6%로 인용하는 반면 Mem0 공식 README는 현행 플랫폼 94.4점과 구형 알고리즘 67.8점을 함께 기재합니다. 측정 버전과 실행 하네스에 따라 동일 제품 점수가 49점에서 94점까지 달라집니다.

Supermemory 역시 자체 문서에서는 3관왕 1위지만 Hindsight 비교 글에서는 LongMemEval-S 81.6%로 낮게 인용되며 Hindsight 자체 수치도 문서별로 91.4%와 94.6%가 혼재합니다. Hindsight README는 자사 수치만 Virginia Tech Sanghani Center와 The Washington Post에서 독립 재현되었다고 적고 있으며 해당 외부 재현 여부는 문서 기재 내용만 확인했습니다.

## MemPalace 스크립트로 직접 재현해 확인한 ChromaDB 기준선 구조

위 표에서 직접 실행해 재확인한 수치는 [MemPalace 글](2026-12-04-mempalace.html)에서 277MB `longmemeval_s_cleaned.json`으로 측정한 두 건입니다. raw 모드는 500문항에서 3분 5초 만에 Recall@5 0.966을, `hybrid_v4`는 튜닝 제외 450문항에서 0.984를 기록해 공식 README 수치와 일치했습니다. 두 측정 모두 1회 실행입니다.

*실행 결과*

```
    Recall@ 1: 0.806    NDCG@ 1: 0.806
    Recall@ 3: 0.926    NDCG@ 3: 0.831
    Recall@ 5: 0.966    NDCG@ 5: 0.860
    Recall@10: 0.982    NDCG@10: 0.878
```

다만 스크립트 소스를 열어 보면 raw 모드는 MemPalace 고유 모듈을 호출하지 않고 세션별 사용자 발화를 이어 붙여 순수 ChromaDB와 기본 all-MiniLM-L6-v2 임베딩으로 바로 조회합니다. 96.6%는 고유 제품 성능이라기보다 세션 단위 ChromaDB 기본 임베딩 기준선에 해당하며 공식 벤치마크 문서 역시 이를 Raw ChromaDB로 표기합니다.

판정 기준 자체도 관대한 편입니다. 문항당 평균 세션 수가 47.7개라 무작위로 5개를 뽑아도 18.9% 확률로 걸리고 평균 1.9개인 정답 세션 중 하나만 들어도 적중으로 계산됩니다. 상위 5개 안에 모든 정답 세션이 다 들어간 비율로 엄격히 다시 집계하면 0.850으로 낮아지며 ai-memory 문서가 hit@k와 recall-all@k를 구분해 적는 이유도 여기에 있습니다.

나머지 프로젝트의 벤치마크는 직접 재현하지 않았으며 Mem0, Hindsight, Cognee, OpenViking 검증에서 돌린 로컬 qwen3:8b 소규모 합성 실험은 이 벤치마크 수치와 비교할 수 없습니다.

## 정답지 오류 지적과 채점 프롬프트 편차가 큰 LoCoMo

독립 감사 저장소인 [locomo-audit](https://github.com/dial481/locomo-audit) 분석에 따르면 LoCoMo 1,540문항 중 6.4%인 99개는 원본 정답지 자체가 잘못되어 수정 없이는 이론상 상한이 93.57%에 묶입니다. 의도적으로 모호하게 작성한 오답의 62.81%가 채점 모델을 통과했고 별도 메모리 도구 없이 대화 전문을 `gpt-4.1-mini` 컨텍스트에 그대로 넣기만 해도 92.62%가 나왔다고 보고합니다. 해당 수치는 감사 저장소 발표값이며 별도 재검증은 하지 않았습니다.

이 문제 때문에 프로젝트마다 문항 세트를 자체 보정하기 시작했습니다. EverOS는 오류 지적 99문항의 정답을 고쳐 94.61%를 산출했고, Cognee는 문제 문항 143개와 open-domain 96개를 뺀 1,762문항 기준 약 91%와 무삭제 1,986문항 기준 85.2~85.6%를 나란히 공개해 동일 실행에서도 분모 선택에 따라 약 6점 차이가 남을 보여 주었습니다.

채점 기준 편차도 큽니다. Cognee 보고서 부록 비교표에 따르면 현행 Mem0 벤치마크는 날짜 오차 14일 이내와 다중 정답 중 1개 일치를 정답으로 인정하고 구형 Mem0, Zep, Hindsight AMB, Supermemory 경로는 관련 주제를 언급하면 정답으로 처리하는 반면 Cognee는 항목 절반 이상 일치를 요구하며 adversarial 문항 포함 여부도 프로젝트마다 갈립니다.

MemPalace가 자체 철회한 LoCoMo R@10 100% 사례도 시사하는 바가 큽니다. 대화당 전체 세션이 19~32개뿐인데 상위 50개를 꺼내 재정렬했으므로 사실상 전 세션을 다 읽은 셈이라는 지적을 수용해 공식 표에서 삭제했습니다.

## 장문 컨텍스트 시대에 낮아진 32K 시절 벤치마크의 변별력

고득점을 발표한 벤치마크 당사자들 스스로도 두 데이터셋의 노후화를 지적합니다. Hindsight 기술 블로그와 AMB 문서는 LoCoMo와 LongMemEval이 32K 컨텍스트 한계 시절에 설계되어 현재는 대화 전체를 프롬프트에 통째로 넣는 단순 방식과 정교한 메모리 아키텍처를 변별하지 못하며 대다수 시스템이 90점대에 몰려 있다고 설명합니다.

Mem0 평가 문서 역시 소규모 벤치마크에서는 공격적인 다량 검색이나 대형 최신 모델 교체만으로 점수를 끌어올릴 수 있어 메모리 엔진 자체의 우위를 뜻하지 않는다고 밝히며 양사 모두 100만에서 1,000만 토큰 규모인 BEAM을 대안으로 제시합니다.

## 투명한 세부 문서 공개와 헤드라인 수치 착시의 장단점

### 강점

- 세부 문서를 들여다보면 산출 조건을 투명하게 밝히는 프로젝트가 많습니다. Mem0는 유료 플랫폼 전용 점수임을 명시했고 MemPalace는 수치 철회 경위를 `docs/HISTORY.md`에 남겼으며 Cognee는 채점 프롬프트와 제외 문항 목록을 전부 공개했습니다.
- LLM 호출이 없는 검색 재현율 스크립트는 외부 키 없이 로컬에서 몇 분 만에 동일 수치를 재확인할 수 있습니다.
- Mem0의 memory-benchmarks, Hindsight의 AMB, Supermemory의 MemoryBench 등 주요 평가 하네스 코드가 오픈소스로 열려 있습니다.

### 한계

- README 최상단 배너에는 조건 설명 없이 단일 숫자만 걸려 있어 검색 재현율 96.6%와 QA 정확도 94.4점이 동일 선상의 점수처럼 오해받기 쉽습니다.
- 각 평가 하네스를 제작한 회사가 해당 하네스 기준 1위를 차지하며 타사 도구를 인용한 점수는 당사자 발표치와 수십 점씩 차이 납니다.
- QA 정확도는 대개 1~2회 실행 결과이며 채점 모델 변동만으로 ±1점 또는 70개 문항 판정이 뒤집힌다는 보고가 있어 소수점이나 1~2점 격차는 순위 근거가 되지 못합니다.
- 일상 대화와 챗봇 상담 데이터만 다룰 뿐 한국어 환경이나 실제 코딩 에이전트 세션 기록은 전혀 평가하지 않습니다.

## 활용 시나리오

### 후보 메모리 도구의 엔지니어링 투명성 판별

아이디어 단계의 기준으로 상단 고득점 자체로 후보를 추리기보다 제외 문항, top-k 크기, 채점 모델 한계를 얼마나 솔직하게 공개했는지 점검하는 척도로 삼고 실제 도입 판단은 저장 구조와 LLM 호출 횟수, 한국어 처리 품질로 내리는 편이 정확합니다.

### 팀 내 기술 검토 보고서 작성 시 조건 병기

아이디어 단계로 사내 공유 자료에 벤치마크 1위 문구를 그대로 옮기는 대신 500문항 무호출 검색 재현율 R@5 96.6%처럼 지표 종류와 핵심 제약 조건을 한 줄로 함께 적으면 착시를 막을 수 있습니다.

### 무키 재현 스크립트 실습 후 자체 세션 평가셋 구축

일부 확인한 경로로 3분 만에 끝나는 MemPalace 재현 스크립트로 데이터 구조를 먼저 익힌 뒤 실제 팀 코딩 세션에서 뽑은 질문 20개 안팎으로 후보 도구를 직접 대조하는 방식을 권장합니다.

## 단일 순위 대신 8가지 산출 조건 체크리스트로 비교 읽기 권장

여러 도구가 동시에 1위를 내세우는 이유는 검색 재현율과 QA 정확도가 섞여 있고 문항 분모, 검색 k값, 답변 및 채점 모델, 평가 하네스가 모두 다르기 때문입니다. 메모리 벤치마크 수치를 검토할 때는 아래 여덟 가지 항목을 순서대로 대조해야 합니다.

1. 검색 재현율인지 QA 정확도인지 먼저 구분합니다. R@k와 hit@k 표기는 답변 생성이 빠진 검색 재현율입니다.
2. 전체 평가 문항 분모를 확인합니다. LoCoMo는 1,986, 1,762, 1,540 중 어느 쪽인지, LongMemEval은 500, 470, 450 중 어느 쪽인지 대조합니다.
3. 검색 조회 개수인 k값을 확인합니다. 대화 전체 세션 수보다 k가 크면 검색 성능 지표로서 의미가 없습니다.
4. 답변 생성 모델과 채점 judge 모델 종류 및 날짜 오차나 부분 정답 허용 범위를 확인합니다.
5. 오픈소스 패키지만으로 재현되는 수치인지 비공개 최적화가 들어간 유료 관리형 플랫폼 수치인지 구분합니다.
6. LLM 재정렬이나 다단계 에이전트 반복 검색 포함 여부와 그에 따른 토큰 비용 및 지연 시간을 함께 따집니다.
7. 파라미터 튜닝에 사용한 문항과 최종 채점 문항이 분리되어 있는지 확인합니다.
8. 실행 주체와 반복 측정 횟수, 문항별 원시 결과 파일 및 재현 스크립트 공개 여부를 점검합니다.

외부 API 키 없이 로컬에서 바로 데이터셋 구조를 확인해 볼 수 있는 MemPalace 재현 명령은 아래와 같습니다.

```
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json --mode hybrid_v4 --held-out --split-file benchmarks/lme_split_50_450.json
```

## 부록: 검토 자료와 기록

|  |  |
| --- | --- |
| 신규 실행 내역 | 자체 도식 두 장을 제작해 PNG로 변환한 작업 외 신규 코드 실행 없음. LongMemEval 재현 2건은 당일 MemPalace 검증 로그 인용 |
| 참조한 Fieldbook 글 | 2026-12-04 작성된 mempalace, mem0, hindsight, deja-vu, ai-memory, openviking, claude-mem, cognee 분석 글 및 agent-memory 위키 노드 |
| 로컬 클론 저장소 검토 문서 | mem0 `cae3d8c` (README, `docs/core-concepts/memory-evaluation.mdx`), mempalace `b55134e` (README, `benchmarks/BENCHMARKS.md`, `docs/HISTORY.md`), hindsight `4b8dfb6` (README, `hindsight-docs/blog`, `hindsight-system-evals/README.md`), OpenViking `104af1b` (README, `benchmark/`), deja-vu `cdc1c9a` (README), ai-memory `57227ac` (`docs/comparison.md`, `evals/README.md`), cognee `f63e43e` (`cognee/eval_framework/locomo/REPORT.md`), claude-mem `1b4532d` (`scripts/eval/README.md`) |
| 원격 API로 확인한 README | 2026-12-04 기준 `gh api repos/<owner>/<repo>/readme` 명령으로 열람한 [snap-research/locomo](https://github.com/snap-research/locomo) 스타 1,301개, [xiaowu0162/LongMemEval](https://github.com/xiaowu0162/LongMemEval) MIT 및 스타 1,258개, [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) MIT 및 스타 32,059개, [EverMind-AI/EverOS](https://github.com/EverMind-AI/EverOS) Apache-2.0 및 스타 14,047개, [dial481/locomo-audit](https://github.com/dial481/locomo-audit) 스타 24개, [mem0ai/memory-benchmarks](https://github.com/mem0ai/memory-benchmarks), [vectorize-io/agent-memory-benchmark](https://github.com/vectorize-io/agent-memory-benchmark), [supermemoryai/memorybench](https://github.com/supermemoryai/memorybench) |
| 원문 논문 식별자 | LoCoMo [arXiv 2402.17753](https://arxiv.org/abs/2402.17753) 및 LongMemEval [arXiv 2410.10813](https://arxiv.org/abs/2410.10813), 논문 본문 대신 공식 저장소 README와 각 프로젝트 기술 문서 설명을 기준으로 정리함 |
| 직접 검증하지 않은 항목 | 비교표 내 모든 QA 정확도, deja-vu와 ai-memory의 재현율, LLM 재정렬 수치, Hindsight 도표 내 타사 점수 및 외부 독립 재현 여부, locomo-audit 감사 실험 수치, BEAM 벤치마크 |
| 도식 파일 경로 | 직접 제작한 `work/memory-benchmarks/shots/01-pipeline.svg` 및 `02-lanes.svg` |
| 폴더 밖에 남은 파일 | 없음 |

```
gh api repos/snap-research/locomo/readme -H "Accept: application/vnd.github.raw"
gh api repos/xiaowu0162/LongMemEval/readme -H "Accept: application/vnd.github.raw"
gh api repos/supermemoryai/supermemory/readme -H "Accept: application/vnd.github.raw"
gh api repos/EverMind-AI/EverOS/readme -H "Accept: application/vnd.github.raw"
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html work/memory-benchmarks/shots/01-pipeline.html work/memory-benchmarks/shots/01-pipeline.png --width 1200 --selector svg
```
