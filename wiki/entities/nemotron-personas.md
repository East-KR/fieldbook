---
name: nemotron-personas
description: NVIDIA Nemotron-Personas. 나라별 공식 통계로 사람 속성을 뽑고(확률적 그래프 모델) LLM이 서술을 붙인 합성 페르소나 데이터셋 시리즈(CC BY 4.0, 한국판 100만 레코드·페르소나 700만 개·26필드). 한국판의 실제 분포·서술 패턴·이름 문제, 나라별 필드 차이, 테스트 데이터나 가상 사용자로 쓸 때의 판단이 필요할 때 읽는다.
aliases: ["Nemotron-Personas", "Nemotron-Personas-Korea", "Nemotron Personas Korea", "NPK", "nvidia/Nemotron-Personas-Korea", "Nemotron-Personas-Japan", "Nemotron-Personas-USA", "Nemotron-Personas-Vietnam", "Nemotron-Personas-Finance-Japan", "네모트론 페르소나", "NeMo Data Designer"]
metadata:
  type: tool
  repo: none
  homepage: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea
  license: CC-BY-4.0
  tags: [AI, 페르소나, 합성 데이터]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-08-personas]
  goals: [llm-app, fe-qa]
  use_when: "테스트 데이터·가상 사용자에 한국 성인 분포(고령층·군 단위 지역·무직 포함)를 넣고 싶을 때, 합성 데이터에 특정 집단의 주제를 섞고 싶을 때. 상용 프로젝트에도 쓸 수 있는 CC BY 4.0이다."
  avoid_when: "서술 문장을 그대로 공개하거나 프롬프트에 통째로 넣을 때(실제 이름, 한 모델의 상투어), 실제 설문을 대신하려 할 때, 미성년자가 필요한 시나리오(성인만)."
  install_risk: low
  cost: "한국판 전체 Parquet 9개 약 2GB, 첫 샤드 220MB(111,112행)를 pyarrow로 열었다"
  evidence: one-run
---

## Current picture

- NVIDIA가 나라별로 내는 합성 페르소나 데이터셋 시리즈다. Hugging Face 생성일 기준 USA(2025-06-09)부터 Finance-Japan(2026-11-04)까지 13종, 모두 CC BY 4.0. 한국판은 2026-04-20 공개, 카드 갱신 2026-06-22, 좋아요 620. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 한국판 카드: 100만 레코드에 페르소나 700만 개(직업·스포츠·예술·여행·음식·가족·요약), 26필드(서술 7, 속성 6, 인구·지리 맥락 12, 식별자 1). 속성은 KOSIS, 대법원(이름·출생연도·성별), 국민건강보험공단 건강검진 정보, 농촌경제연구원 식품소비행태조사, NAVER Cloud 자료 기반. 만 19세 이상만. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 만드는 법: 확률적 그래프 모델(PGM)이 속성을 통계 분포대로 뽑고 google/gemma-4-31B-it(Apache-2.0)이 서술을 쓴다. 전체를 NeMo Data Designer(arXiv 2609.17699)로 돌렸다. 카드가 밝힌 한계: 세부 직업 배정에서 성별·소득·학력·전공을 독립으로 가정(교호작용 없음), 젠더 통계 없음. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 직접 연 첫 샤드(111,112행): 평균 50.6세(19~99), 나이대 19-29 14.6%·30대 15.0%·40대 17.6%·50대 19.9%·60대 17.9%·70대 9.7%·80+ 5.5%, 여자 50.35%, 직업 1,632종 중 무직 36.8%, 시군구 252·시도 17, 정확히 같은 페르소나 0. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 서술 패턴: 요약 페르소나 100%가 "<이름> 씨는"으로 시작하고 끝은 거의 "~니다". 2만 개에서 "내 집 마련의" 386번, "통해 삶의 균형을" 366번, "삶의 활력을 찾는" 323번. 한 LLM이 쓴 티가 난다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 가장 중요한 주의점: 카드는 이름 필드를 뺐다고 하지만 서술 문장 안에 대법원 자료 기반의 실제 이름이 있고, 레코드의 약 79%가 다른 레코드와 이름이 같다. 공개 화면에 쓸 때는 가린다. [source: 2026-12-08-personas | as-of: 2026-12-08]

다른 섹션: Verdict, Fields by country, Observed results, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 모델에게 그냥 사용자를 물으면 30대 수도권으로 모였는데(Sonnet 8/8 34세 경기 교사, 로컬 모델 30/30 서울 30대), Nemotron 30명을 붙이자 60세 이상 11명이 들어오고 가족 도움·글씨 크기 주제가 늘었다(1회). 분포를 정해 주는 표본 틀로 쓸모 있다. [[persona-simulation]] 참고. [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) 서술을 그대로 넣으면 사투리·"어르신" 틀 같은 과장이 따라왔다(Gemma 6/30 사투리, Sonnet 60세 이상 7/11). 속성 위주로 넣고 말투 흉내는 요구하지 않는 편이 낫다(1회). [source: 2026-12-08-personas | as-of: 2026-12-08]
- (판정) install_risk low: 파일 다운로드와 pyarrow 읽기뿐이고 설치 스크립트가 없다. 주의는 이름(개인정보처럼 보이는 행)이다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Fields by country

- 필드 수: 한국 26, 일본 22, 미국 23, 베트남 21, Finance-Japan 50(Hugging Face 첫 행 API로 컬럼만 확인). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 한국판에만 있는 필드: `family_persona`, `family_type`, `housing_type`, `military_status`, 시군구 단위 `district`. 미국판에는 `bachelors_field`, `zipcode`. Finance-Japan은 금융·생활 속성과 `has_smartphone`, `use_internet`. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Observed results

- 다운로드: `curl -sL -o korea-00000.parquet https://huggingface.co/datasets/nvidia/Nemotron-Personas-Korea/resolve/main/data/train-00000-of-00009.parquet`(220,263,908바이트). 전체 download_size 1,982,395,106바이트. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 지역 표기가 섞여 있다: "경상남", "충청남", "전라남"처럼 "도"가 빠진 것과 "전북"처럼 줄인 것. `district`는 `경상북-예천군`처럼 하이픈으로 잇는다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 나이에 따른 서술 단어(요약 + 취미 서술): "트로트" 19~29세 0% → 80세 이상 14%, "손주" 0% → 14.9%, "게임" 20.1% → 1.1%. 실제 세대 차이인지 서술 모델의 고정관념인지는 이 숫자로 가를 수 없다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 분포 진단 논문(Song·Hong, arXiv 2608.28668, 2026-08-24): 100만 행의 성별×나이대×시도 결합 분포를 공식 통계와 TVD로 견주면 2026년 4월 주민등록인구 기준 하위 집단 비율 차이 상한 1.81%p, 2024년 인구총조사 내국인 기준 0.56%p. 기준 통계 선택에 따라 크게 달라지고, 인구 분포가 맞는 것은 답변 타당성의 필요조건일 뿐이라고 한다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 시작 명령(동작 확인): `uv run --with pyarrow python -c "import pyarrow.parquet as pq; t = pq.read_table('korea-00000.parquet', columns=['age','sex','district','occupation','education_level','family_type']); print(t.slice(0, 5).to_pylist())"`. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Limits and gotchas

- 성인만 있어서 미성년 사용자 시나리오에는 맞지 않는다. 젠더(생물학적 성과 구분) 통계가 없다. [source: 2026-12-08-personas | as-of: 2026-12-08]
- 서술은 한 모델이 써서 말투·상투어가 비슷하다. 프롬프트에 그대로 넣으면 결과가 그 말투를 닮는다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Use cases

- 목업·테스트 픽스처에 나이·시군구·직업·가구 유형을 넣어 드문 값(81세, 군 단위 주소, 1,632가지 직업 이름)을 섞는다(일부만 해 봄, 이름은 빼기). [source: 2026-12-08-personas | as-of: 2026-12-08]
- 오류 문구 후보를 나이·학력이 다른 페르소나 대여섯에게 보이고 이해·다음 행동을 묻는다(해 봄, Gemma 4 26B, 1회). [source: 2026-12-08-personas | as-of: 2026-12-08]
- (아이디어) 나라별 판으로 다국어 화면 QA용 입력을 만든다. [source: 2026-12-08-personas | as-of: 2026-12-08]

## Related

- 개념과 실험 전체: [[persona-simulation]]. 실제 기록 + 합성을 섞은 다른 접근: [[matraix]]. [source: 2026-12-08-personas | as-of: 2026-12-08]
