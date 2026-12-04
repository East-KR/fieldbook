---
name: 2026-12-04-memory-benchmarks
description: "원문 글: 메모리 벤치마크 1위가 왜 여럿인가. 에이전트 메모리 프로젝트들이 내거는 LoCoMo·LongMemEval 점수를, 무엇을 어떤 조건에서 쟀는지로 나눠 읽는 법이에요."
metadata:
  type: "article"
  title: "메모리 벤치마크 1위가 왜 여럿인가"
  date: "2026-12-04"
  repo: "xiaowu0162/LongMemEval"
  tags: ["AI", "에이전트 메모리", "LLM 평가", "문서 정리"]
  reading_minutes: 17
  byline: "github.com/xiaowu0162/LongMemEval 읽는 데 17분 2026-12-04 기준 README·문서"
  human_page: "../../site/2026-12-04-memory-benchmarks.html"
---

# 메모리 벤치마크 1위가 왜 여럿인가

에이전트 메모리 프로젝트들이 내거는 LoCoMo·LongMemEval 점수를, 무엇을 어떤 조건에서 쟀는지로 나눠 읽는 법이에요.

## 요약

에이전트 메모리 프로젝트들이 내거는 LoCoMo·LongMemEval 점수는 조건이 서로 달라 한 줄로 세울 수 없어요. 새로 실행하지 않고 README와 벤치마크 문서로 정리했고, Fieldbook이 직접 다시 얻은 숫자는 MemPalace의 R@5 0.966과 0.984 두 개뿐이에요.

**판정: 조건을 같이 읽으면 쓸 만해요** README의 벤치마크 숫자는 순위표가 아니라 그 프로젝트가 평가를 얼마나 꼼꼼히 공개하는지 보는 자료로 쓰세요. 종류, 문항 수, 모델, judge가 같은 줄끼리만 견줄 수 있는데 그런 줄이 한 쌍도 없었어요.

### 점수 하나가 나오는 길

1. **문항 세트**: LoCoMo는 1,986, 1,762, 1,540 가운데 하나, LongMemEval은 500, 470, 450 가운데 하나예요.
2. **저장과 검색**: 원문을 넣거나 LLM이 추출해요. 꺼내는 개수는 5개부터 200개까지 달라요.
3. **여기서 멈추면 재현율**: 정답 세션이 위 k개 안에 있는지만 세요. LLM이 필요 없어요.
4. **답 쓰기와 채점**: 답변 모델이 답을 쓰고 judge 모델이 맞음·틀림을 매겨요.
5. **끝까지 가면 QA 정확도**: 답변 모델과 judge의 너그러움이 점수에 같이 들어가요.

### 왜 1위가 여럿일까요

오늘 Fieldbook에 에이전트 메모리 도구 글이 여럿 올라갔어요. README를 연달아 읽다 보니 이상하더라고요. Supermemory는 주요 메모리 벤치마크 모두 1위라고 적었고, Hindsight는 지금까지 시험한 것 가운데 가장 정확하다고 해요. Mem0는 LongMemEval 94.4를, MemPalace는 96.6%를, deja-vu는 97.2%를 첫 화면에 걸어 뒀고요.

다들 거짓말을 하는 걸까요? 읽어 보니 그렇지는 않았어요. 각자 자기 조건에서는 맞는 숫자거든요. 다만 조건이 서로 달라서 한 줄로 세울 수가 없어요.

- 96.6 %: MemPalace, LongMemEval R@5. 검색 재현율이에요
- 94.4 점: Mem0, LongMemEval. 관리형 플랫폼의 QA 정확도예요
- 94.6 %: Hindsight, LongMemEval-S. 자사 하네스의 QA 정확도예요
- #1: Supermemory. README 표에 점수 대신 순위만 있어요

### 두 벤치마크는 공개 문제집이에요

둘 다 긴 대화 기록을 주고 그 내용을 묻는 문제집이에요. 질문과 정답이 든 파일을 누구나 내려받을 수 있고, README에 따로 숨겨 둔 평가용 문항은 나오지 않아요. 문제와 답을 다 본 채로 시스템을 고칠 수 있다는 뜻이죠.

LoCoMo의 원래 채점기는 낱말 겹침을 세는 F1인데, 지금 발표되는 점수는 대부분 LLM judge가 매긴 정확도예요. LongMemEval은 공식 스크립트가 `gpt-4o`를 judge로 부르지만, 데이터에 정답 세션 id가 들어 있어서 검색 재현율만 따로 셀 수도 있어요.

**LoCoMo**

- Snap Research, ACL 2024
- 대화 10개에 질문 1,986개
- 답이 없는 adversarial 446개를 빼면 1,540개
- 원래 채점은 F1, 요즘은 LLM judge

**LongMemEval**

- ICLR 2025, 질문 500개
- S판은 질문마다 세션 약 40~50개
- 공식 채점은 `gpt-4o` judge의 QA 정확도
- 정답 세션 id로 Recall@k도 잴 수 있음

### 어디서 멈추느냐가 가장 큰 갈림이에요

점수는 다섯 단계를 거쳐 나와요. 문항을 정하고, 저장하고, 검색하고, 답을 쓰고, 채점해요. 검색까지만 하고 정답 세션이 위 k개 안에 있는지를 세면 검색 재현율이고, 끝까지 가서 judge가 채점하면 QA 정확도예요.

두 숫자는 서로 바꿔 읽을 수 없어요. MemPalace의 `docs/HISTORY.md`는 재현율이 100%여도 QA 정확도는 40%일 수 있다고 적어 뒀어요.

*[그림] 직접 그린 도식이에요. 파란 구간에서 멈추면 재현율, 주황 구간까지 가면 QA 정확도예요.*

같은 QA 정확도끼리도 조건이 달라요. Mem0는 기억 200개를 꺼내고 Cognee는 20개를 꺼내요. judge도 `gpt-4o`, Gemini, `gpt-5.1`, Doubao로 제각각이고요. Hindsight 쪽 하네스인 AMB의 README는 프롬프트와 모델을 조금만 바꿔도 정확도가 두 자릿수로 움직일 수 있다고 적고 있어요.

### LongMemEval 숫자를 두 줄로 나누면

프로젝트들이 내건 LongMemEval 숫자를 종류별로 나눠 그렸어요. 위 줄의 MemPalace, deja-vu, ai-memory, Supermemory는 검색 재현율이에요. 아래 줄의 Mem0, Hindsight, EverOS는 QA 정확도고요.

아래 줄 안에서도 사정이 달라요. Mem0의 94.4는 관리형 플랫폼 점수이고, 오픈소스 SDK에 없는 최적화가 들어갔다고 표 아래에 적혀 있어요. 오픈소스로 잰 값은 GPT-5로 추출했을 때 91.0%예요.

*[그림] 직접 그린 도식이에요. 초록 칸만 Fieldbook이 다시 돌려 본 것이고 나머지는 프로젝트가 밝힌 숫자예요.*

남의 점수를 인용할 때는 차이가 더 벌어져요. Hindsight 블로그는 Mem0의 LongMemEval 점수를 한 글에서 49.0%, 다른 글에서 67.6%로 적는데 Mem0의 README는 94.4를 내걸고 있거든요. Supermemory도 자기 README에서는 1위지만 Hindsight 글에서는 81.6%예요.

### Fieldbook이 직접 확인한 건 둘뿐이에요

MemPalace 글에서 277MB짜리 데이터를 받아 레포 스크립트를 그대로 돌렸어요. raw 모드는 500문항에서 Recall@5 0.966이 3분 5초 만에 나왔고, `hybrid_v4`는 튜닝에 쓰지 않았다는 450문항에서 0.984였어요. README와 같았고 둘 다 1회예요.

그런데 코드를 읽어 보니 raw 모드는 MemPalace 모듈을 부르지 않더라고요. 세션별 사용자 발화를 이어 붙여 ChromaDB에 바로 넣고 기본 임베딩으로 조회해요. 96.6%는 제품이 아니라 ChromaDB 기준선의 점수에 가까워요.

- 0.966 R@5: raw 모드 500문항, 1회. README의 96.6%와 같아요
- 0.984 R@5: `hybrid_v4` 450문항, 1회. README의 98.4%와 같아요
- 18.9 %: 세션 평균 47.7개에서 다섯 개를 무작위로 뽑아도 맞는 비율
- 0.850: 다섯 개 안에 정답 세션이 전부 든 비율로 다시 센 값

그 밖의 숫자는 하나도 직접 재지 않았어요. Mem0, Hindsight, Cognee, OpenViking 글의 로컬 qwen3:8b 실험은 조건이 전혀 달라서 프로젝트의 벤치마크 점수와 견줄 수 없어요.

### LoCoMo는 정답지부터 흔들려요

독립 감사 저장소 locomo-audit에 따르면 1,540문항 가운데 99개는 정답지 쪽이 틀렸어요. 그대로 채점하면 이론상 최고점이 93.57%라는 계산이에요. 감사의 주장이고 Fieldbook이 검증하지는 않았어요.

그래서 문항 세트를 고쳐 쓰는 프로젝트가 생겼어요. Cognee는 한 번의 실행을 두 가지 분모로 공개했는데 6점 가까이 차이가 나요. judge 규칙도 제각각이라, Cognee 보고서의 비교표에 따르면 날짜가 14일 안이면 맞다고 보는 곳도 있고 같은 주제만 건드리면 맞다고 보는 곳도 있어요.

1. **1,986문항**: 공개본 전체예요. Cognee는 여기서 85.2~85.6%, MemPalace는 이 분모로 재현율을 재요.
2. **1,762문항**: Cognee가 감사에 걸린 143문항과 open-domain 96문항을 뺀 세트예요. 약 91%가 나와요.
3. **1,540문항**: adversarial 446개를 뺀 세트예요. Mem0의 92.5와 EverOS의 94.61%가 이 분모예요.
4. **재채점**: EverOS는 감사가 짚은 99문항을 고친 정답으로 다시 매겼어요.

### README 숫자를 만나면 물어볼 것

점수를 내건 프로젝트들도 이 벤치마크의 한계를 직접 말해요. Hindsight 블로그는 두 벤치마크가 컨텍스트 32K 시절에 설계돼서, 지금은 대화 전체를 컨텍스트에 붓기만 해도 경쟁력 있는 점수가 나온다고 적었어요. Mem0 문서도 큰 컨텍스트와 최신 모델로 점수를 올릴 수 있고 그게 메모리가 나아졌다는 뜻은 아니라고 해요.

그러니 숫자를 만나면 순위를 묻지 말고 조건을 물어보세요. 전체 글 끝에 여덟 가지 체크리스트가 있고, 아래는 그중 먼저 볼 것들이에요.

- 검색 재현율인가요, QA 정확도인가요? R@k와 hit@k는 재현율이에요.
- 분모가 몇 문항인가요? k는 몇이고, 대화의 세션 수보다 크지 않나요?
- 답변 모델과 judge는 무엇이고, judge가 어디까지 봐주나요?
- 오픈소스로 나오는 점수인가요, 관리형 플랫폼 점수인가요?
- 튜닝한 문항과 채점한 문항이 같나요? 누가 몇 번 돌렸나요?

### 써 보니

**좋은 점**

- 조건을 숨기는 프로젝트는 적었어요. Mem0는 플랫폼 점수라고 적었고 MemPalace는 철회 기록을 남겼어요
- 검색 재현율 쪽은 키 없이 다시 돌릴 수 있어요
- 평가 하네스 저장소가 열려 있어요

**아쉬운 점**

- 헤드라인에는 숫자만 있고 조건은 본문에 있어요
- 하네스를 만든 회사가 그 하네스의 1위예요
- QA 정확도는 대부분 한두 번 돌린 값이라 1점 차이로 순위를 가릴 수 없어요
- 어느 숫자도 한국어나 코딩 세션을 재지 않아요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 메모리 도구 README의 점수를 어떻게 읽을지 궁금한 분
- 팀에 도구를 소개하며 숫자를 인용해야 하는 분

**이럴 땐 글쎄요**

- 어느 도구가 제일 좋은지 순위를 바라는 분
- BEAM 같은 대규모 벤치마크 결과를 찾는 분

### 어디에 써먹을 수 있을까

- **메모리 도구를 고를 때** [아이디어]: README 점수는 후보를 거르는 데 쓰지 말고 평가를 얼마나 꼼꼼히 공개하는지 보는 데 쓰는 편이 나아 보여요. 저장 대상과 한국어 지원이 더 쓸모 있었어요.
- **팀에 도구를 소개할 때** [아이디어]: "LongMemEval 1위"만 옮기지 말고 "검색 재현율 R@5 96.6%, LLM 없음, 500문항"처럼 종류와 조건을 한 줄로 붙여 주세요.
- **벤치마크를 직접 재 보고 싶을 때** [일부만 해 봤어요]: MemPalace 스크립트 한 가지는 키 없이 3분이면 끝났어요. 내 세션 기록에서 질문 스무 개쯤 만들어 넣어 보는 건 아이디어예요.

### 바로 시작하려면

키 없이 따라 해 볼 수 있는 재현이에요. MemPalace 레포 안에서 돌려요.

```
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
```

## 세 줄 요약

- LoCoMo와 LongMemEval은 긴 대화를 기억하는지 묻는 공개 문제집이에요. 그런데 같은 이름 아래 두 종류의 숫자가 나와요. 정답 세션을 찾았는지만 세는 검색 재현율과, 답까지 쓰게 한 뒤 LLM이 채점하는 QA 정확도예요.
- "1위"가 여럿인 건 조건이 달라서예요. Mem0의 LongMemEval 94.4는 관리형 플랫폼 점수이고, Hindsight의 94.6%는 자기네 하네스에서 Gemini로 채점한 값이고, MemPalace의 96.6%는 재현율이에요. LoCoMo는 문항 수부터 1,986, 1,762, 1,540으로 갈려요.
- Fieldbook이 직접 다시 얻은 숫자는 MemPalace의 LongMemEval R@5 0.966과 0.984뿐이고 각각 1회예요. 나머지는 모두 프로젝트가 밝힌 값이에요. 글 끝에 README 숫자를 볼 때 쓸 체크리스트를 달아 뒀어요.

> **주의: 이 글은 새로 실행하지 않고 문서와 코드로 정리했어요**
>
> 프로젝트의 README·벤치마크 문서와 벤치마크 저장소의 README를 읽고 썼어요. 점수를 재현하려면 대부분 API 키와 큰 모델, 긴 실행이 필요해서요. 직접 돌린 결과는 오늘 MemPalace 글에서 이미 돌려 둔 LongMemEval 두 번뿐이고, 이 글을 쓰면서 다시 돌리지는 않았어요. 그림 두 장은 읽은 내용을 직접 그린 도식이에요.

오늘 Fieldbook에 에이전트 메모리 도구 글이 여럿 올라갔어요. 쓰면서 README를 연달아 읽다 보니 이상한 점이 눈에 들어오더라고요. Supermemory는 "주요 메모리 벤치마크 모두 1위"라고 적어 뒀고, Hindsight는 "지금까지 시험한 것 가운데 가장 정확한 에이전트 메모리"라고 해요. Mem0는 LongMemEval 94.4를, MemPalace는 96.6%를, deja-vu는 97.2%를 첫 화면에 걸어 뒀고요.

다들 거짓말을 하는 걸까요? 읽어 보니 그렇지는 않았어요. 각자 자기 조건에서는 맞는 숫자예요. 다만 조건이 서로 달라서 한 줄로 세울 수가 없어요. 그래서 이 글에서는 두 벤치마크가 무엇을 재는지부터 보고, 누가 어떤 조건에서 어떤 숫자를 냈는지 표 하나로 모아 봤어요.

## 두 벤치마크는 무엇을 재나

둘 다 긴 대화 기록을 주고 그 내용을 묻는 질문에 답하게 하는 문제집이에요. 질문과 정답이 든 파일을 누구나 내려받을 수 있고, README 어디에도 따로 숨겨 둔 평가용 문항은 나오지 않아요. 문제와 답을 다 본 채로 시스템을 고칠 수 있다는 뜻이죠.

### LoCoMo

[LoCoMo](https://github.com/snap-research/locomo)는 Snap Research가 ACL 2024 논문과 함께 낸 데이터예요. 공개본 `locomo10.json`에는 두 사람이 나눈 대화 10개가 들어 있어요. README에 따르면 처음 arXiv에 올린 50개 가운데 긴 것만 추린 부분집합이고요. 질문마다 정답과 범주, 그리고 근거가 되는 발화의 id가 붙어 있어요.

문항 수는 Cognee의 LoCoMo 보고서가 세어 둔 것을 빌리면 1,986개예요. single-hop 841, multi-hop 282, temporal 321, open-domain 96, adversarial 446으로 나뉘어요. adversarial은 대화에 답이 없는 질문이라 "언급되지 않았다"고 해야 맞아요. 이 446개를 빼면 1,540개가 남는데, 점수표에서 가장 자주 보이는 분모가 이 숫자예요.

원래 채점기는 정답 문장과 겹치는 낱말을 세는 F1이에요. 지금 발표되는 점수는 대부분 LLM judge, 즉 채점을 맡은 다른 모델이 맞음·틀림을 매긴 정확도고요. 채점 방식이 원본과 달라졌다는 것만으로도 숫자를 논문 표와 나란히 놓기 어려워져요.

### LongMemEval

[LongMemEval](https://github.com/xiaowu0162/LongMemEval)은 ICLR 2025에 실린 벤치마크로, 질문이 500개예요. 정보 추출, 여러 세션에 걸친 추론, 바뀐 사실 따라가기, 시간 추론, 그리고 모르면 모른다고 하기를 봐요. 질문마다 따로 대화 기록 더미가 붙는데, 크기에 따라 파일이 나뉘어요. `longmemeval_s`는 Llama 3 기준 약 11만 5천 토큰이고 `longmemeval_m`은 세션이 500개쯤 돼요. 정답 세션만 남긴 `oracle` 파일도 있고요.

공식 채점 스크립트 `evaluate_qa.py`는 `gpt-4o`를 judge로 불러 답을 매겨요. 그런데 데이터에는 정답 세션 id인 `answer_session_ids`도 들어 있어서, 답을 쓰지 않고 검색 결과만으로 재현율을 셀 수도 있어요. LongMemEval 숫자가 두 갈래로 나오는 까닭이 여기 있어요. 2025년 9월에는 기록 세션을 다듬은 cleaned 판이 나왔고, 2026년 5월에는 LongMemEval-V2가 따로 공개됐어요.

|  | LoCoMo | LongMemEval |
| --- | --- | --- |
| 나온 곳 | Snap Research, ACL 2024 | ICLR 2025 |
| 크기 | 대화 10개, 질문 1,986개. adversarial을 빼면 1,540개 | 질문 500개. S판은 질문마다 세션 약 40~50개 |
| 원래 채점 | 낱말 겹침 F1 | `gpt-4o` judge의 QA 정확도. 검색 재현율도 따로 잴 수 있음 |
| 요즘 발표되는 점수 | LLM judge 정확도가 대부분. judge 규칙은 프로젝트마다 다름 | QA 정확도와 Recall@k가 섞여 있음 |
| 숨긴 평가 세트 | README에 없음. 정답까지 공개 | README에 없음. 정답까지 공개 |
| 라이선스 | CC BY-NC 4.0 (감사 저장소의 표기) | MIT |

## 점수 하나에 손잡이가 다섯 개

벤치마크 점수는 다섯 단계를 거쳐 나와요. 어느 문항을 채점할지 정하고, 대화를 저장하고, 질문으로 검색하고, 찾은 기억으로 답을 쓰고, 그 답을 채점해요. 단계마다 프로젝트가 고를 수 있는 값이 있고, 그 값이 점수를 움직여요.

*[그림] 직접 그린 도식이에요. 검색에서 멈추면 재현율, 채점까지 가면 QA 정확도가 돼요.*

가장 큰 갈림은 어디서 멈추느냐예요. 검색까지만 하고 "정답이 든 세션이 위 k개 안에 있나"를 세면 검색 재현율이에요. R@5, hit@5, Recall@15 같은 이름으로 불리고, LLM을 한 번도 안 불러도 잴 수 있어요. 끝까지 가서 답을 쓰게 하고 judge가 채점하면 QA 정확도예요. 이쪽은 답변 모델의 실력과 judge의 너그러움이 점수에 같이 들어가요.

두 숫자는 서로 바꿔 읽을 수 없어요. MemPalace의 `docs/HISTORY.md`는 이걸 한 문장으로 적어 뒀어요. 검색 재현율이 100%여도 QA 정확도는 40%일 수 있다고요. 정답 세션을 찾아 놓고도 답을 틀릴 수 있고, 반대로 세션 다섯 개 안에 정답이 하나만 들어도 재현율은 적중으로 세니까요.

같은 QA 정확도끼리도 조건이 달라요. 몇 개를 꺼내는지부터 그래요. Mem0는 기억 200개를 꺼내는 top\_200 기준이고, Cognee는 top-k 20이에요. judge도 달라서 Mem0의 평가 하네스는 기본이 `gpt-4o`, Hindsight가 쓰는 AMB는 Gemini, Cognee는 `gpt-5.1`, OpenViking은 기본값이 Doubao예요. AMB의 README는 이런 프롬프트와 모델을 조금만 바꿔도 정확도가 두 자릿수로 움직일 수 있다고 직접 적고 있어요.

## 누가 무엇을 내걸었나

먼저 LongMemEval 숫자만 종류별로 나눠 그려 봤어요. 위 줄은 검색 재현율, 아래 줄은 QA 정확도예요.

*[그림] 직접 그린 도식이에요. 숫자는 각 프로젝트의 README와 문서에서 가져왔고, 초록 칸만 Fieldbook이 다시 돌려 본 거예요.*

아래 표는 LoCoMo까지 넣은 전체예요. 숫자는 모두 2026-12-04에 읽은 README와 벤치마크 문서에 적힌 그대로고, 마지막 칸이 Fieldbook이 한 일이에요.

| 프로젝트 | 내건 숫자 | 종류 | 조건 | Fieldbook |
| --- | --- | --- | --- | --- |
| MemPalace | LongMemEval R@5 96.6% (raw), 98.4% (hybrid v4), ≥99% (LLM 재정렬) | 검색 재현율 | 오픈소스 레포 스크립트. raw와 hybrid는 LLM 없음. 98.4%는 튜닝에 안 쓴 450문항. 100%는 헤드라인에서 내림 | 0.966, 0.984 재현 (각 1회). 재정렬은 키 필요 |
| MemPalace | LoCoMo R@10 60.3% (세션 단위), 88.9% (hybrid v5) | 검색 재현율 | 1,986문항, top-10, 재정렬 없음 | 돌리지 않음 |
| deja-vu | LongMemEval-S R@5 97.2%, hit@1 88.2%. LoCoMo hit@1 71.9% | 검색 재현율 | 500문항, LLM 호출 0회. 470문항 판에서는 hit@1 88.9% | 돌리지 않음 |
| ai-memory | LongMemEval-S hit@5 0.953 (LLM 없음), 0.940 (로컬 임베딩) | 검색 재현율 | 기권 문항 30개를 뺀 470문항. 실제 수집 훅을 거쳐 넣음. 세션을 통째로 색인하면 0.972 | 돌리지 않음 |
| Supermemory | LongMemEval·LoCoMo·ConvoMem "#1". LongMemEval Recall@15 95% | 순위 주장, 검색 재현율 | README 표에는 점수 대신 #1만 있음. k가 15 | README만 읽음 |
| Mem0 플랫폼 | LongMemEval 94.4 (472/500), LoCoMo 92.5 (1,425/1,540) | QA 정확도 | 관리형 플랫폼, top\_200. 오픈소스 SDK에 없는 최적화 포함. 하네스 기본 답변·채점 모델 `gpt-4o` | 돌리지 않음 (키 필요) |
| Mem0 오픈소스 | LongMemEval 91.0% (GPT-5 추출), 89.8% (GPT-OSS-120B 추출) | QA 정확도 | 셀프 호스팅. GPT-5가 답하고 채점 | 돌리지 않음 (키 필요) |
| Hindsight | LongMemEval-S 94.6%, LoCoMo 92.0% | QA 정확도 | 자사가 운영하는 AMB 하네스. Gemini가 답하고 채점. 예전 글에는 91.4% | 돌리지 않음 |
| EverOS | LoCoMo 94.61% (1,540문항), LongMemEval 94.00% (500문항) | QA 정확도 | LoCoMo는 재채점. 감사가 정답이 틀렸다고 본 99문항을 고친 정답으로 매김. 답변 모델 `gpt-4.1-mini`, `gemini-3.6-flash` | README만 읽음 |
| OpenViking | LoCoMo 80.32~82.86% (에이전트 세 종에 붙였을 때) | QA 정확도, 에이전트 종단 | Doubao 2.0 Pro. 붙이기 전은 24.20~57.21%. 에이전트마다 답변·채점 프롬프트가 따로 있음. 단발 비교용 스크립트는 adversarial을 건너뛰고 기본 채점 프롬프트가 느슨한 쪽 | 돌리지 않음 |
| Cognee | LoCoMo 약 91% (1,762문항), 85.2~85.6% (1,986문항 전체) | QA 정확도 | `gpt-5-mini`가 답하고 `gpt-5.1`이 채점. 두 번 돌려 90.7%, 91.3%. 설정을 같은 대화 10개에서 다듬었다고 밝힘 | 돌리지 않음 |
| claude-mem | LoCoMo R@10 0.451에서 0.615 (rrf k=5) | 검색 재현율 | 1,535개 질의. 헤드라인이 아니라 검색 순위 방식을 고르려는 내부 비교 | 돌리지 않음 |

표를 세로로 훑으면 "종류" 칸에서 먼저 둘로 갈려요. 그다음 "조건" 칸에서 문항 수, 꺼내는 개수, 답변 모델, judge가 제각각이고요. 같은 조건으로 잰 줄은 한 쌍도 없어요.

### 같은 프로젝트를 두고도 숫자가 달라요

남의 점수를 인용할 때는 차이가 더 벌어져요. Hindsight 블로그의 한 글은 Mem0의 LongMemEval 점수를 49.0%로, 다른 글은 67.6%로 적어요. Mem0의 README는 지금 94.4를 내걸고 있고, 같은 표에 옛 알고리즘 점수를 67.8로 적어 뒀어요. 어느 시점의 어느 버전을 누구의 하네스로 쟀느냐에 따라 같은 제품이 49점도 되고 94점도 되는 셈이에요.

Supermemory도 그래요. 자기 README에서는 세 벤치마크 모두 1위인데, Hindsight 글에서는 LongMemEval-S 81.6%로 Hindsight 아래에 놓여요. Hindsight 자신의 숫자도 글에 따라 91.4%와 94.6%가 같이 보이고요. Hindsight README는 자기 점수가 Virginia Tech의 Sanghani Center와 The Washington Post에서 독립적으로 재현됐고, 다른 프로젝트 점수는 각 회사가 스스로 보고한 값이라고 밝혀요. 이 재현은 Fieldbook이 확인한 게 아니라 문서의 말이에요.

## Fieldbook이 직접 확인한 것

이 표에서 Fieldbook이 다시 얻은 숫자는 두 개뿐이에요. [MemPalace 글](2026-12-04-mempalace.html)에서 277MB짜리 `longmemeval_s_cleaned.json`을 받아 레포 스크립트를 그대로 돌렸거든요. raw 모드는 500문항에서 Recall@5 0.966이 3분 5초 만에 나왔고, `hybrid_v4`는 튜닝에 쓰지 않았다는 450문항에서 0.984였어요. README 숫자와 같았고, 둘 다 한 번씩만 돌렸어요.

*실행 결과*

```
    Recall@ 1: 0.806    NDCG@ 1: 0.806
    Recall@ 3: 0.926    NDCG@ 3: 0.831
    Recall@ 5: 0.966    NDCG@ 5: 0.860
    Recall@10: 0.982    NDCG@10: 0.878
```

숫자는 맞았는데, 코드를 읽어 보니 재는 대상이 생각과 달랐어요. raw 모드는 MemPalace의 모듈을 부르지 않아요. 세션마다 사용자 발화를 이어 붙여 ChromaDB에 바로 넣고, 기본 임베딩 all-MiniLM-L6-v2로 조회해요. 그러니 96.6%는 제품의 점수라기보다 "세션 단위 문서에 ChromaDB 기본 임베딩을 쓴 기준선"의 점수에 가까워요. 프로젝트의 벤치마크 문서도 이 모드를 "Raw ChromaDB"라고 불러요.

적중 조건도 따져 봤어요. 질문 하나에 세션이 평균 47.7개라서 다섯 개를 무작위로 뽑아도 18.9%는 맞아요. 정답 세션이 평균 1.9개인데 하나만 들어도 적중이고요. 다섯 개 안에 정답 세션이 전부 든 비율을 결과 파일로 다시 세면 0.850으로 내려가요. ai-memory 문서가 hit@k와 recall-all@k를 따로 적는 것도 같은 이유예요.

그 밖의 숫자는 하나도 직접 재지 않았어요. Mem0, Hindsight, Cognee, OpenViking 글에서는 로컬 qwen3:8b로 작은 합성 대화를 넣어 봤을 뿐이라, 그 결과를 프로젝트의 벤치마크 점수와 견줄 수 없어요. deja-vu와 ai-memory의 LongMemEval 스크립트도 돌리지 않았고요.

## LoCoMo는 정답지부터 흔들려요

LoCoMo에는 문제가 하나 더 있어요. [locomo-audit](https://github.com/dial481/locomo-audit)라는 독립 감사 저장소에 따르면 1,540문항 가운데 99개, 6.4%는 정답지 쪽이 틀렸어요. 그대로 채점하면 이론상 최고점이 93.57%라는 계산이고요. 같은 감사는 일부러 틀리게 쓴 두루뭉술한 답의 62.81%를 judge가 맞다고 했다는 실험과, 메모리 없이 대화 전체를 `gpt-4.1-mini`에 넣기만 해도 92.62%가 나왔다는 실험도 실었어요. 이 수치들은 감사 저장소의 주장이고 Fieldbook이 검증하지는 않았어요.

그래서 문항 세트를 고쳐 쓰는 프로젝트가 생겼어요. EverOS는 감사가 짚은 99문항을 고친 정답으로 다시 채점해 94.61%를 적었어요. Cognee는 두 감사가 문제 삼은 143문항과 open-domain 96문항을 빼고 1,762문항으로 약 91%를 냈고, 아무것도 빼지 않은 1,986문항 점수 85.2~85.6%도 같이 공개했어요. 한 시스템의 한 번 실행인데 분모에 따라 6점 가까이 달라지는 거예요.

judge 규칙도 제각각이에요. Cognee 보고서의 부록이 여러 프로젝트의 LoCoMo judge를 비교해 뒀는데요. 그 표에 따르면 Mem0의 현재 벤치마크는 날짜가 14일 안이면 맞다고 보고, 여러 항목짜리 정답은 하나만 맞아도 인정해요. Mem0의 옛 평가기와 Zep, Hindsight의 AMB, 그리고 Supermemory의 현재 LoCoMo 경로는 "같은 주제를 건드리면" 맞다고 보는 프롬프트를 써요. Cognee 자신은 항목의 절반 이상을 요구하고요. adversarial 문항은 Cognee가 헤드라인에 넣었고, 표에 나온 Mem0와 Hindsight, Supermemory는 뺐어요.

MemPalace도 LoCoMo 숫자 하나를 스스로 내렸어요. top-50으로 재정렬해 R@10 100%가 나온다는 줄이었는데, 대화 하나의 세션이 19~32개뿐이라 50개를 꺼내면 전부 나올 수밖에 없다는 지적을 받았거든요. 검색을 잰 게 아니라 LLM의 독해력을 잰 셈이라는 설명과 함께 공개 표에서 지웠어요.

## 벤치마크가 낡았다는 말도 나와요

재미있는 건 점수를 내건 프로젝트들이 직접 이 벤치마크의 한계를 말한다는 점이에요. Hindsight 블로그와 AMB README는 LoCoMo와 LongMemEval이 컨텍스트가 32K이던 시절에 설계됐다고 적어요. 지금은 대화 전체를 컨텍스트에 붓기만 해도 경쟁력 있는 점수가 나와서, 진짜 메모리 구조와 그냥 다 넣는 방식을 가르지 못한다는 거죠. LongMemEval에서는 웬만한 시스템이 90점대라 변별력이 거의 없다는 말도 같은 블로그에 있어요.

Mem0 평가 문서도 비슷해요. LoCoMo와 LongMemEval 같은 작은 벤치마크는 공격적인 검색이나 큰 컨텍스트, 최신 모델로 점수를 꽤 올릴 수 있고, 그게 메모리 시스템이 나아졌다는 뜻은 아니라고 적었어요. 두 회사 모두 그래서 100만~1,000만 토큰 규모의 BEAM을 더 중요한 벤치마크로 내세워요. BEAM은 이 글의 범위 밖이라 다루지 않았어요.

## 읽어 보니

### 좋은 점

- 조건을 숨기는 프로젝트는 생각보다 적었어요. Mem0는 표 바로 아래에 플랫폼 점수라고 적었고, MemPalace는 철회 기록을 `docs/HISTORY.md`에 남겼고, Cognee는 judge 규칙과 뺀 문항 목록까지 공개했어요.
- 검색 재현율 쪽은 키 없이 다시 돌릴 수 있어요. MemPalace는 실제로 3분 만에 같은 숫자가 나왔어요.
- 평가 하네스가 공개돼 있어요. Mem0의 memory-benchmarks, Hindsight의 AMB, Supermemory의 MemoryBench 모두 저장소가 열려 있어요.

### 아쉬운 점

- 조건은 본문에 있고 헤드라인에는 숫자만 있어요. 첫 화면만 보면 96.6%와 94.4가 같은 종류로 읽혀요.
- 하네스를 만든 회사가 그 하네스의 1위예요. 남의 점수를 인용한 숫자는 그 프로젝트가 스스로 밝힌 숫자와 수십 점씩 달라요.
- QA 정확도는 대부분 한두 번 돌린 값이에요. Mem0는 judge 흔들림으로 ±1점, Cognee는 두 실행 사이에 판정 70개가 뒤집혔다고 적었어요. 1점 차이로 순위를 가릴 수 없다는 뜻이죠.
- 어느 숫자도 한국어나 코딩 세션을 재지 않아요. LoCoMo는 두 사람의 대화이고, LongMemEval은 사용자와 챗 어시스턴트의 대화예요.

## 어디에 써먹을 수 있을까

### 메모리 도구를 고를 때

아이디어예요. README 점수는 후보를 거르는 데 쓰지 말고, 그 프로젝트가 평가를 얼마나 꼼꼼히 공개하는지를 보는 데 쓰는 편이 나아 보여요. 고르는 기준은 Fieldbook의 메모리 도구 글들에서 본 것처럼 무엇을 저장하는지, 저장할 때 LLM을 몇 번 부르는지, 한국어가 통하는지 쪽이 더 쓸모 있었어요.

### 팀에 도구를 소개할 때

이것도 아이디어예요. "LongMemEval 1위"를 그대로 옮기지 말고 종류와 조건을 한 줄로 붙여 주세요. "검색 재현율 R@5 96.6%, LLM 없음, 500문항"처럼요. 아래 체크리스트를 그대로 써도 돼요.

### 직접 재 보고 싶을 때

해 본 건 MemPalace 스크립트 한 가지예요. 키 없이 3분이면 끝나서 벤치마크가 어떻게 생겼는지 손으로 익히기에 좋아요. 그다음 단계는 아이디어인데, 우리 세션 기록에서 질문 스무 개쯤을 직접 만들어 후보 도구에 넣어 보는 쪽이 공개 점수보다 많은 걸 알려 줄 거예요. Hindsight 블로그도 공개 벤치마크는 참고일 뿐 자기 평가를 대신하지 못한다고 적고 있어요.

## 마치며

1위가 여럿인 까닭은 간단했어요. 재는 종류가 둘이고, 문항 수와 꺼내는 개수와 모델과 judge가 프로젝트마다 다르고, 하네스도 각자 만든 것이라서예요. README에서 메모리 벤치마크 숫자를 만나면 아래 여덟 가지를 물어보세요.

1. 검색 재현율인가요, QA 정확도인가요? R@k, hit@k라면 재현율이에요.
2. 분모가 몇 문항인가요? LoCoMo는 1,986, 1,762, 1,540 가운데 무엇인지, LongMemEval은 500, 470, 450 가운데 무엇인지 보세요.
3. k가 몇인가요? 대화의 세션 수보다 k가 크면 재현율은 뜻이 없어요.
4. 답변 모델과 judge 모델이 무엇인가요? judge가 날짜 오차와 부분 정답을 어디까지 봐주는지도요.
5. 오픈소스로 나오는 점수인가요, 관리형 플랫폼 점수인가요?
6. LLM 재정렬이나 에이전트 반복 검색이 들어갔나요? 들어갔다면 그 비용과 지연도 같이 봐야 해요.
7. 튜닝에 쓴 문항과 채점한 문항이 같나요? 따로 떼어 둔 문항 점수가 있으면 그쪽을 보세요.
8. 누가 돌렸고 몇 번 돌렸나요? 스크립트와 문항별 결과 파일이 있으면 직접 돌려 볼 수 있어요.

키 없이 따라 해 볼 수 있는 재현은 이 정도예요. MemPalace 글에서 실제로 돌린 명령이에요.

```
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json --mode hybrid_v4 --held-out --split-file benchmarks/lme_split_50_450.json
```

## 부록: 읽은 자료와 기록

|  |  |
| --- | --- |
| 이번에 실행한 것 | 없음. 도식 두 장을 그려 PNG로 캡처한 것뿐이에요. LongMemEval 재현 두 번은 오늘 MemPalace 글에서 돌린 기록을 가져왔어요 |
| Fieldbook 글 | 2026-12-04의 mempalace, mem0, hindsight, deja-vu, ai-memory, openviking, claude-mem, cognee 글과 위키 노드 agent-memory |
| 클론해 둔 레포에서 읽은 것 | mem0 `cae3d8c` (README, `docs/core-concepts/memory-evaluation.mdx`), mempalace `b55134e` (README, `benchmarks/BENCHMARKS.md`, `docs/HISTORY.md`), hindsight `4b8dfb6` (README, `hindsight-docs/blog`, `hindsight-system-evals/README.md`), OpenViking `104af1b` (README, `benchmark/`), deja-vu `cdc1c9a` (README), ai-memory `57227ac` (`docs/comparison.md`, `evals/README.md`), cognee `f63e43e` (`cognee/eval_framework/locomo/REPORT.md`), claude-mem `1b4532d` (`scripts/eval/README.md`) |
| 클론 없이 README만 읽은 것 | [snap-research/locomo](https://github.com/snap-research/locomo) (★ 1,301), [xiaowu0162/LongMemEval](https://github.com/xiaowu0162/LongMemEval) (MIT, ★ 1,258), [supermemoryai/supermemory](https://github.com/supermemoryai/supermemory) (MIT, ★ 32,059), [EverMind-AI/EverOS](https://github.com/EverMind-AI/EverOS) (Apache-2.0, ★ 14,047), [dial481/locomo-audit](https://github.com/dial481/locomo-audit) (★ 24), [mem0ai/memory-benchmarks](https://github.com/mem0ai/memory-benchmarks), [vectorize-io/agent-memory-benchmark](https://github.com/vectorize-io/agent-memory-benchmark), [supermemoryai/memorybench](https://github.com/supermemoryai/memorybench). 2026-12-04에 `gh api repos/<owner>/<repo>/readme`로 읽었어요 |
| 논문 | LoCoMo [arXiv 2402.17753](https://arxiv.org/abs/2402.17753), LongMemEval [arXiv 2410.10813](https://arxiv.org/abs/2410.10813). 논문 본문은 읽지 않았고 README와 각 프로젝트 문서의 설명을 따랐어요 |
| 확인하지 못한 것 | 표의 모든 QA 정확도, deja-vu·ai-memory의 재현율, LLM 재정렬 점수, Hindsight README 그림 속 숫자, Hindsight 점수의 외부 재현, 감사 저장소의 수치, BEAM |
| 이미지 출처 | 두 장 모두 직접 그린 도식이에요. `work/memory-benchmarks/shots/01-pipeline.svg`, `02-lanes.svg` |
| 폴더 밖에 남은 것 | 없음 |

```
gh api repos/snap-research/locomo/readme -H "Accept: application/vnd.github.raw"
gh api repos/xiaowu0162/LongMemEval/readme -H "Accept: application/vnd.github.raw"
gh api repos/supermemoryai/supermemory/readme -H "Accept: application/vnd.github.raw"
gh api repos/EverMind-AI/EverOS/readme -H "Accept: application/vnd.github.raw"
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html work/memory-benchmarks/shots/01-pipeline.html work/memory-benchmarks/shots/01-pipeline.png --width 1200 --selector svg
```
