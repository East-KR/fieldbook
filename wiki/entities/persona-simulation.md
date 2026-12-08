---
name: persona-simulation
description: 페르소나 데이터·페르소나 시뮬레이션. "어떤 사람인가"를 적은 설명(속성 + 서술)을 대량으로 모아 합성 데이터의 다양성을 넓히거나, LLM에 입혀 가상 사용자·가상 응답자로 쓰는 방식과, 역할 프롬프트("당신은 전문가입니다")와의 차이. 프런티어 모델 시대에 페르소나가 아직 쓸모 있는 곳(테스트 사용자 분포, 합성 데이터의 폭, 웹에 적은 집단)과 아닌 곳(정답률 올리기, 실제 설문 대체), 모델이 기본으로 떠올리는 사용자의 쏠림, 사투리·"어르신" 틀 같은 과장을 볼 때 읽는다.
aliases: ["persona", "personas", "페르소나", "페르소나 데이터", "페르소나 데이터셋", "persona dataset", "persona simulation", "페르소나 시뮬레이션", "silicon sample", "silicon sampling", "실리콘 샘플", "synthetic persona", "합성 페르소나", "user simulator", "사용자 시뮬레이터", "role prompting", "역할 프롬프트", "expert persona", "Persona Hub", "FinePersonas", "PersonaFactory", "UserLM", "UserLM-8b", "Centaur", "digital twin", "디지털 트윈", "SimBench", "homogenization", "동질화"]
metadata:
  type: concept
  repo: none
  homepage: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea
  license: none
  tags: [AI, 페르소나, 합성 데이터, LLM 평가, 로컬 LLM]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-08-personas]
---

## Current picture

- 페르소나 하나는 한 사람의 속성(나이·성별·지역·직업·학력·가구 등)과 그 사람을 그린 몇 문장의 서술이다. 쓰임새는 둘이다: 합성 데이터를 만들 때 매번 다른 페르소나를 붙여 결과를 퍼뜨리기, 페르소나를 입힌 모델로 설문·앱 사용을 시뮬레이션하기(실리콘 샘플). "당신은 30년 경력의 전문가입니다" 같은 역할 프롬프트는 이름이 같지만 모델 한 명을 더 잘 답하게 하려는 것이라 목적이 다르다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 만드는 방식은 네 갈래로 나눴다: 인구 통계로 뽑고 LLM이 서술([[nemotron-personas]], NeMo Data Designer), 웹 글에서 LLM으로 뽑은 페르소나 은행(Persona Hub, FinePersonas, PersonaFactory), 실제 기록 + 합성 섞기([[matraix]] Persona 1M, Stanford 1,052명 디지털 트윈), 사람(사용자)을 흉내 내도록 학습한 모델(Microsoft UserLM-8b, Centaur). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 직접 해 본 것(모두 조건마다 1회, 표본 8~40개): 가상의 배달앱 "한입배달"을 2주 써 본 한국 성인 한 명을 물으면 Sonnet은 따로 물은 8번 모두 34세·여자·경기도·초등(방과후) 교사였고, Gemma 4 26B와 Qwen3 8B는 30번씩 모두 서울·30대(평균 32.1세, 34.9세)였다. 셋 다 60세 이상은 0명. [source: 2026-12-08-personas | as-of: 2026-12-08]
- "흔한 사용자 말고 독특한 사람"을 덧붙이면 서울은 사라졌지만(Gemma 1명, Qwen 0명) 60세 이상은 여전히 0명이었다. Sonnet에게 30명을 한 번에 달라고 하면 31명·17개 시·도·직업 29종으로 퍼졌지만 평균 37.8세, 60세 이상 2명(최고 63세). Nemotron에서 무작위로 뽑은 30명은 평균 50.6세, 60세 이상 11명. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 페르소나를 붙인 후기: 문장끼리의 평균 임베딩 거리(bge-m3, 1 − 코사인)는 Sonnet 30명 한 번에 기준 페르소나 없음 0.377 > 페르소나 0.324였다. 대신 페르소나 쪽에 가족 도움 주제가 14번(없음 2번), 글씨·접근성이 6번(없음 3번) 나왔다. 페르소나가 준 것은 문장의 다양성이 아니라 "누구의 이야기인가"였다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 부작용: Gemma 4 26B는 30명 중 6명에게 사투리를 입혔고(경기 연천 56세에게 "좋네유"처럼 맞지 않는 경우 포함), Sonnet은 60세 이상 11명 중 7명에게 "글씨가 작다·자식이 깔아 줬다"를 붙였다(60세 미만 19명 중 2명). Qwen3 8B는 60세 이상 11명 중 4명, 사투리 없음. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 역할 프롬프트는 정답률을 올리지 못했다: KMMLU 40문제(한국사·법학·경제학·심리학 각 10, 시드 7, 온도 0)에서 역할 없음·전문가·페르소나 순으로 Sonnet 36·35·32, Gemma 4 26B 28·27·25, Qwen3 8B(생각 모드 끔) 13·12·13. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 판단: 프런티어 모델이 좋아져도 모델이 기본으로 떠올리는 사람은 가장 흔한 사람으로 모인다. 그래서 테스트·시뮬레이션 대상의 분포 정하기, 합성 데이터에 특정 집단의 주제 넣기, 한국어·고령층처럼 웹에 적은 집단에는 아직 쓸모 있고, 정답률 올리기와 실제 설문 대체에는 쓰지 않는 게 좋다. [source: 2026-12-08-personas | as-of: 2026-12-08]

다른 섹션: Landscape, Observed results, What the literature says, Where it still pays off, Limits and gotchas, Security and privacy, Use cases, Related.

## Landscape

- NVIDIA Nemotron-Personas 시리즈(CC BY 4.0) Hugging Face 생성일: USA 2025-06-09, Japan 2025-09-20, India 2025-10-13, Brazil 2026-01-25, Singapore 2026-01-26, France 2026-03-14, Korea 2026-04-20, El-Salvador 2026-06-03, Vietnam 2026-06-04, Belgium 2026-06-17, UK·Germany 2026-10-19, Finance-Japan 2026-11-04. 자세한 것은 [[nemotron-personas]]. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Persona Hub(Tencent, arXiv 2406.20094, 2024-06-28): 웹 글에서 "이 글을 읽거나 쓸 사람"을 LLM으로 뽑는 방법론, 10억 개. 공개분은 20만 개와 2025년 2월에 더한 엘리트 페르소나 3억 7천만 개, CC BY-NC-SA 4.0. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Argilla FinePersonas(2024-09): 같은 방식을 FineWeb-Edu에 적용한 21,071,228개. 데이터 카드가 교육·과학 쪽 치우침을 밝힌다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- PersonaFactory(arXiv 2611.34785, 2026-11-25): 85개 언어, 74만 명의 말투로 사용자 프롬프트를 바꿔 써서 합성 대화가 단조로워지는 걸 막는 파이프라인. [source: 2026-12-08-personas | as-of: 2026-12-08]
- MatrAIx(arXiv 2608.04205, 2026-08-04): 83억 개 페르소나 레코드(Persona 8B)와 설문·챗봇·웹·앱 네 환경의 평가 인프라. 이름의 8B는 모델 파라미터가 아니다. 자세한 것은 [[matraix]]. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Microsoft UserLM-8b(arXiv 2510.06552 "Flipping the Dialogue", 2025-10-08): Llama 3.1 8B를 WildChat의 사용자 턴으로 학습해 사용자 역할을 하게 한 모델, MIT. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Centaur: Llama 3.1 70B를 심리 실험 데이터 Psych-101로 학습, 2025년 7월 Nature. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Park 외(arXiv 2411.10109, 2024-11-15 공개, 2026-11-16 개정): 미국 성인 1,052명 2시간 인터뷰로 만든 개인 시뮬레이션. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 사용자 시뮬레이터 논문: CUE(arXiv 2610.02460, 2026-10-01, 실제 사용자가 언제 실패하는지까지 맞추기), "Towards User Simulators That Stay On Task And Still Sound Natural"(arXiv 2610.31512, 2026-10-22). [source: 2026-12-08-personas | as-of: 2026-12-08]
- NeMo Data Designer 논문(arXiv 2609.17699, 2026-09-15): Nemotron-Personas를 만든 오픈소스 합성 데이터 도구. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Observed results

- 실험 모델: 프런티어 모델 자리에 Claude Code의 Sonnet 서브에이전트, 작은 모델 자리에 LM Studio `gemma-4-26b-a4b-it-qat-mlx`와 Ollama `qwen3:8b`(`think: False`). 후기 문장 거리는 Ollama `bge-m3` 임베딩, 주제는 14개 정규식 묶음, distinct-2는 두 어절 묶음 중 서로 다른 것의 비율. 유료 API는 쓰지 않았다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 평균 임베딩 거리 / 나온 주제 수 / distinct-2: Sonnet 따로 8번 0.104/8/0.75, Sonnet 30명 한 번에 0.377/14/0.98, Sonnet 30명 페르소나 0.324/13/0.94, Gemma 기본 0.191/9/0.62, Gemma "독특하게" 0.294/8/0.87, Gemma 페르소나 0.285/9/0.88, Qwen 기본 0.184/6/0.83, Qwen "독특하게" 0.257/7/0.89, Qwen 페르소나 0.163/8/0.75. distinct-2는 표본 수에 따라 달라 n=8 줄은 견주기 어렵다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Gemma 기본 프롬프트 30번 중 "32세 여자 서울 프리랜서 디자이너"가 11번, "독특하게"에서는 제주의 독립서점 운영자 3번·서핑 강사 2번. 독특함을 직업에서만 찾았다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 작은 모델에서 페르소나 효과는 들쭉날쭉했다: Gemma는 0.191 → 0.285(한 줄 "독특하게"로도 0.294), Qwen은 0.184 → 0.163으로 오히려 줄었다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- KMMLU: 페르소나 조건에서 Sonnet이 새로 틀린 4문제는 법학 2·심리학 2. Qwen3 8B는 찍기 수준(10)에 가깝고 D 쪽으로 쏠렸다. KMMLU는 CC BY-ND라 문제는 옮기지 않았다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 오류 문구 검토: "인증 토큰이 만료되었습니다. 세션을 갱신한 뒤 다시 시도해 주세요. (ERR_401)"을 Nemotron 6명(23~81세)에게 보이자 Gemma 4 26B 기준 5명이 앱을 껐다 켜겠다고 했고, 74세·81세는 "처음부터 다시 차근차근"이라고 했다. 고친 문구는 대부분 "로그인 정보가 만료되었으니 다시 로그인해 주세요"로 모였다. Gemma는 여기서도 부산 52세·전남 74세에게 사투리를 썼다(온도 0.7, 각 1회). [source: 2026-12-08-personas | as-of: 2026-12-08]
- Sonnet 서브에이전트 토큰(서브에이전트 기본 프롬프트 약 3만 4천 토큰 포함): 따로 한 번 약 34,650~34,720토큰·2.8~3.9초, 30명 한 번에 38,674토큰·35.7초(페르소나 45,997토큰·32.4초), KMMLU 40문제 55,407~60,132토큰. [source: 2026-12-08-personas | as-of: 2026-12-08]

## What the literature says

- 역할 프롬프트와 정답률: Zheng 외(arXiv 2311.10054, 2023-11-16)는 역할 162개·2,410문제에서 시스템 프롬프트 역할이 성능을 올리지 않는다고 했다. Prompting Science Report 4(arXiv 2512.05858, 2025-12-05)는 GPQA Diamond·MMLU-Pro에서 모델 6개로 같은 분야 전문가 역할이 일관된 이득이 없고 낮은 지식 역할은 정답률을 떨어뜨린다고 했다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- SimBench(arXiv 2510.17516, 2025-10-20): 데이터셋 20개로 잰 시뮬레이션 충실도 최고 40.80/100, 모델 크기에 로그 비례, MMLU-Pro와 상관 r = 0.939. 지시 튜닝은 의견이 모이는 질문에서는 올리고 갈리는 질문에서는 떨어뜨리는 정렬-시뮬레이션 트레이드오프, 특정 인구 집단 흉내에 특히 약함. [source: 2026-12-08-personas | as-of: 2026-12-08]
- UserLM(arXiv 2510.06552): 도우미 모델은 나쁜 사용자 시뮬레이터이고 더 좋은 도우미일수록 더 나쁜 시뮬레이터였다. UserLM으로 코딩·수학 대화를 시뮬레이션하자 GPT-4o 성공률이 74.6%에서 57.4%로 떨어졌다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Park 외(1,052명): GSS 문항 정확도가 인구 속성만 60.4%, 인터뷰 69.4%, 설문 69.3%, 둘 다 72.8%, 본인 2주 재응답 일치 79.5%, 다른 참가자 자료로 미세 조정한 공개 모델 75.2%. 경제 게임의 지나친 합리성은 줄지 않았다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- Pew Research Center(2026-09-30): 실제 패널 6,700명의 디지털 트윈을 Claude Opus 4.6과 GPT-5.1로 만들어 같은 설문을 돌리자 평균 절대 오차 Opus 11.4%p, GPT 13.3%p. 나라 상황에 불만인 비율은 실제 69%, Opus 70%, GPT 100%. 모델을 바꾸면 여론의 그림이 바뀌고 어느 쪽도 실제 여론이 아니라는 결론. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 동질화: "ChatGPT is not A Man but Das Man"(arXiv 2507.02919, 2025-06-25)은 구조적 불일치와 소수 의견이 덜 나오는 동질화를 보고하고 가장 흔한 답을 고르도록 최적화된 탓으로 본다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 세계가치관조사 연구(arXiv 2602.18462, 2026-02-06): 여러 속성을 넣은 페르소나가 전체 정확도를 뚜렷하게 올리지 않고 일부 문항과 소수 집단에서 오차를 크게 키운다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 오디언스 세분화(arXiv 2604.06663, 2026-04-08): 식별자를 많이 넣는다고 나아지지 않고 간결한 구성이 나을 때가 많으며, 식별자 고르는 방식에 따라 좋아지는 충실도 차원이 다르다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- "Tastes without distinction"(arXiv 2606.30085, 2026-06-29): 55만 명분 실리콘 샘플의 문화 취향이 나이와는 젊게, 계층과는 시대착오적으로, 성별·인종과는 캐리커처처럼 연결됐다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 어휘 다양성(Kambhatla 외, arXiv 2505.17390, 2025-05-23): 페르소나는 큰 모델에서 어휘 다양성을 더 올리고, 세밀한 페르소나 설명은 길이 제한을 주는 것과 별 차이가 없다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Where it still pays off

- (판정) 아직 쓸모 있음: 테스트·시뮬레이션 대상의 분포 정하기, 합성 데이터에 특정 집단의 주제 넣기, 한국어·고령층·지방처럼 웹에 적은 집단, 사용자 역할 시뮬레이터(학습된 사용자 모델이 더 낫다). [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) 기대하지 않는 게 좋음: 전문가 역할로 정답률 올리기, 실제 설문·여론 조사 대체, 인구 속성만으로 한 사람의 반응 예측. [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) "프런티어 모델이 좋아지면 페르소나가 필요 없다"는 절반만 맞다. 문장 다양성은 "다양하게"나 "한꺼번에 30명"으로도 꽤 나오지만, 누구를 볼지 밖에서 정해 주는 표본 틀의 역할은 남는다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Limits and gotchas

- 모든 실험이 조건마다 1회, 표본 8~40개다. Sonnet 결과는 Claude Code 서브에이전트 기본 샘플링 설정 그대로다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 긴 페르소나 서술을 그대로 넣으면 서술의 말투(Nemotron은 "○○○ 씨는 … 니다")와 상투어를 닮는다. 나이·지역을 줄 때 말투까지 흉내 내라고 하면 사투리·"어르신" 틀 같은 과장이 따라온다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 비슷한 결과가 역할 파일에서도 나왔다: [[agency-agents]]의 Frontend Developer 역할은 핵심 선택을 바꾸지 않고 코드만 45% 늘렸다(1회). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Security and privacy

- Nemotron-Personas-Korea 서술에는 대법원 자료 기반의 실제 이름이 들어 있고 카드에 따르면 레코드의 약 79%가 다른 레코드와 이름이 같다. 공개 화면·데모에 쓸 때는 이름을 가린다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 라이선스: Nemotron CC BY 4.0, MatrAIx Persona 1M 비상업 연구용, Persona Hub CC BY-NC-SA 4.0, KMMLU CC BY-ND(문제 재게시 금지). [source: 2026-12-08-personas | as-of: 2026-12-08]

## Use cases

- 오류·안내 문구 후보를 나이·학력이 다른 페르소나 대여섯에게 보여 아무도 못 알아듣는 말을 걸러내기(해 봤음, 사용성 테스트 대체는 아님). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 목업·테스트 데이터에 Nemotron의 나이·시군구·직업·가구를 넣어 드문 값(81세, 군 단위 주소, 긴 직업 이름)을 섞기(일부만 해 봄, 이름은 빼기). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 설문·온보딩 흐름을 [[matraix]]처럼 집단별 가상 사용자로 미리 돌리기(설문 과제만 해 봄). [source: 2026-12-08-personas | as-of: 2026-12-08]
- (아이디어) 나라별 Nemotron 판으로 다국어 화면 QA용 검색어·주소·문의 글 만들기. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Related

- 데이터·인프라 노드: [[nemotron-personas]], [[matraix]]. 역할 파일 하나의 효과를 같은 과제로 잰 글: [[agency-agents]]. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 문서에서 엔티티를 뽑아 LLM 페르소나를 만들고 가상 SNS에서 하루를 돌린 시뮬레이션 앱: [[mirofish]](페르소나에 문서에 없는 사실이 붙고, 반응 분위기가 모델 성향을 따랐다, 1회). [source: 2026-12-08-mirofish | as-of: 2026-12-08]
