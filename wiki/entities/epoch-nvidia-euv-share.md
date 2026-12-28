---
name: epoch-nvidia-euv-share
description: Nvidia AI 칩이 2026년 전 세계 EUV 노광 설비의 6~9%(2023년 ~1%에서 급증, HBM 비중 ~58%)를 소비한다는 Epoch AI 리포트(2026-12-22)와 원천 CSV·292KB 방법론의 Python 웨이퍼 물리 재계산, 20,000회 몬테카를로·토네이도 민감도, TSMC·SK하이닉스·삼성·마이크론 병목, ASML High-NA EUV 도입, Google TPU·AWS Trainium·AMD Instinct 비교를 담은 개념 노드. AI 칩 공급망, HBM EUV 병목, 클라우드 GPU 단가·납기 리스크, 로컬 추론 분업 전략을 검토할 때 읽는다.
aliases: ["Epoch AI Nvidia EUV capacity share", "Nvidia EUV 6~9%", "HBM EUV 58%", "ASML EUV 공급망", "High-NA EUV EXE:5200B", "HBM4 베이스 다이", "AI 가속기 EUV 비교"]
metadata:
  type: concept
  homepage: https://epoch.ai/data-insights/nvidia-euv-capacity-share
  license: CC-BY-4.0
  tags: [AI, GPU, 성능, 로컬 LLM, 토큰 비용]
  status: partly-tried
  last_verified: 2026-12-28
  sources: [2026-12-28-nvidia-euv-capacity-share]
---

## Current picture

- Epoch AI 리포트(Luukas Heydemann, 2026-12-22)와 공개 원천 CSV(`nvidia_share_of_world_euv_capacity.csv` 18분기, `ai_chip_sales_timelines_by_chip.csv` 177행, `ai_chip_sales_chip_types.csv` 53종), 2,555줄 방법론 원문(292KB)을 Python 웨이퍼 물리 모델로 직접 재계산·검증한 노드다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 칩당 노광량과 2026년 점유율이 정밀 재현됐다: `H100(23)` `0.330`(Epoch 0.33, +0.1%), `B200(26)` `1.195`(1.20, -0.4%), `B300(26)` `1.507`(1.51, -0.2%; 공급사별 마이크론 `0.63` / 혼합 `1.51` / 삼성 `2.21` 완벽 일치), `Rubin` `2.576`(2.64, -2.4%). 20,000회 몬테카를로에서 2026년 전 세계 점유율은 중앙 `7.04%`(평균 `7.10%`, p5~p95 `5.89~8.53%`, Epoch `5.8~8.9%`), HBM 비중은 `57.5%`(원천 CSV `58.0%`, 2023→2026 증가분의 `61.4%`)로 확인됐다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 9대 가정 토네이도 민감도 분석에서 1위 불확실성은 칩 공정이 아니라 분모인 ASML 장비당 연간 실효 노광량(`436K` 대 `590K`, 폭 `2.08%p`)이었고, 2위는 노광→판매 시차 리드타임(1~3분기, `1.27%p`), 3위는 HBM 공급사 믹스(±10%p, `0.97%p`)였다. 낙관(`3.95%`)·기준(`6.76%`)·보수(`12.82%`) 3대 시나리오 모두에서 HBM 비중은 `57.3~60.2%`로 견고했다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 비Nvidia 빅테크 확장 집계(Epoch Chip Sales CSV, 2026년 상반기 연환산)에서 Google TPU `2.43M`(`1.37%`), AI 보조 실리콘(CTS +11%) `1.70M`(`0.96%`), AMD Instinct `0.59M`(`0.33%`), AWS Trainium `0.44M`(`0.25%`), Huawei Ascend `0.00M`(`0.00%`, SMIC DUV)를 합산하면 글로벌 AI 생태계 전체 EUV 점유율은 이미 중앙 `10.08%`(범위 `8.8~11.8%`)를 돌파한다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- [[epoch-eci-laptop-gap]]의 인프라 대응편이다. High-NA EUV(`EXE:5200B`)는 429mm² 하프필드 스티칭 장벽으로 TSMC 본격 양산이 2030년으로 지연되므로, 2026~2029년 공급 천장은 Low-NA(`NXE:3800E/F`) 출하가 결정하며 개발 현장에서는 HBM 없이 LPDDR5X에서 도는 30B 로컬 추론과 클라우드 ASIC·프론티어 하이브리드 분업이 핵심 대응책이다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

다른 섹션: Wafer physics & Monte Carlo verification, Tornado sensitivity & 3 scenarios, HBM 3-supplier & CoWoS-L bottlenecks, ASML Low-NA vs High-NA roadmap, Big Tech AI accelerator EUV comparison, Cloud-edge split & strategy, Related.

## Wafer physics & Monte Carlo verification

- 300mm 웨이퍼 기하학 `DPW = (π × 150²) / A − (π × 300) / √(2A)`에서 814mm² 로직 다이(`H100`/`B200`/`B300`)는 웨이퍼당 `63.5`개, 106.31mm² SK하이닉스 HBM3E 다이는 `599.9`개가 산출된다. 포아송 무결함 수율(`exp(-D0×A)`)에 결함 회수율(0~66.7%, 중앙 1/3)을 더해 실효 수율 73~80%를 얻고, 패키징 수율(`CoWoS-S` 99%, `CoWoS-L` 90→94%, `Rubin` 90%)로 나눈 뒤 재작업률(+7.5%, 5~10%)을 곱한다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 칩당 EUV 노광량(로직+HBM): `A100` 0회, `H100(23)` 0.33회(HBM 1%), `H200` 0.65~0.67회(HBM 54%), `B200(26)` 1.20회(HBM 47~48%), `B300(26)` 1.51회(HBM 58~59%), `Rubin` 2.58~2.64회(HBM 58%). [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 연산 1단위(H100e)당 EUV 집약도는 2023년 `0.30` → 2025년 피크 `0.59`(Q1 `0.62`) → 2027년 `Rubin` `0.34`(Q4 `0.31`, 피크 대비 `-42%`)의 역U자 곡선을 그린다. `Rubin`이 `B300` 대비 EUV는 1.75배만 늘면서 연산은 3.5배 뛰기 때문이다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## Tornado sensitivity & 3 scenarios

- 2026년 기준선 `6.76%` 대비 단일 변수 변동 폭: ① ASML 장비당 노광량(`590K↔436K`) `5.88~7.96%`(`2.08%p`), ② 리드타임(`1↔3분기`) `6.14~7.41%`(`1.27%p`), ③ HBM 공급사 믹스(`마이크론 +10%p ↔ 삼성 +10%p`) `6.38~7.35%`(`0.97%p`), ④ TSMC 4N/N3P 층수(`11/17↔16/21`) `6.28~7.13%`(`0.85%p`), ⑤ 로직 결함 회수율(`67%↔0%`) `6.41~7.25%`(`0.84%p`), ⑥ SK하이닉스 HBM 수율(`80%↔60%`) `6.42~7.22%`(`0.80%p`). [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 3대 시나리오(2026년 노광 연도): 낙관(공급여유) `8.03M` / `3.95%`(HBM 60.2%), 기준(Epoch 중앙) `11.95M` / `6.76%`(HBM 57.7%), 보수(병목심화) `19.26M` / `12.82%`(HBM 57.3%). [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## HBM 3-supplier & CoWoS-L bottlenecks

- SK하이닉스(`B300` 72.5% · `Rubin` 62.5%): HBM3E/4 모두 `1b` DRAM(EUV 4층) + HBM4 베이스 다이 `TSMC N12`(0층) + `MR-MUF` 종합 수율 70%(60~80%). 100% 탑재 시 `B300` 1.68회, `Rubin` 2.30회. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 삼성전자(`B300` 7.5% → `Rubin` 30%): HBM3E `1a`(5층) → HBM4 `1c`(6~7층) + 자체 파운드리 `SF4`(4nm, EUV ~12층) 베이스 다이 + `TC-NCF` 수율 60~65%(50~80%). 100% 탑재 시 `B300` 2.21회, `Rubin` 3.52회. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 마이크론(`B300` 20% · `Rubin` 7.5%): HBM3E/4 모두 `1β` ArFi DUV(EUV 0층) + 자체 CMOS 베이스 다이(0층). SK→마이크론 10%p 이동 시 2025~2026년 총 EUV 6~7% 감소. 100% 탑재 시 `B300` 0.63회, `Rubin` 1.08회. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- TSMC `CoWoS-L` 패키징 수율이 90%에서 70%로 하락하면 로직 2다이+HBM 8스택 전량 폐기로 `B200` EUV 소모가 29% 증가한다. 2025년 하반기 이후 94~98%로 안정화됐다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## ASML Low-NA vs High-NA roadmap

- ASML 전 세계 EUV 가동 대수는 2021년 연초 85대 → 2026년 연초 312대(+65대, 연평균 344.5대, 150.2~203.3M 노광) → 2027년 377대(+85대, +30% 대수 / +45% 웨이퍼 용량)로 연 24~25% 성장한다. 장비 세대는 `NXE:3600D`(160 WPH) → `NXE:3800E`(230 WPH) → `NXE:3800F`(260 WPH, 2027 소량 개시)로 이행 중이다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- High-NA EUV(`EXE:5200B`, 0.55 NA, ~$400M, 175 WPH)는 아나모픽 4×/8× 축소로 노광 필드가 `429mm²`(Low-NA 858mm²의 절반)로 줄어 풀-레티클 AI 칩(800~814mm²) 제조 시 마스크 2장 스티칭이 필요하다. Intel(18A/14A), SK하이닉스(이천 M16 EXE:5200B), 삼성(2028 DRAM)이 선제 도입하는 반면, TSMC는 N2·A16·초기 A14까지 Low-NA를 고수하고 2030년 High-NA 양산과 2031~2033년 12인치 포토마스크 전환을 목표로 한다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## Big Tech AI accelerator EUV comparison

- 칩당 추정 EUV: `Nvidia Rubin` 2.58, `Google TPU v8i` 1.98, `Nvidia B300` 1.51, `AMD MI355X` 1.48, `AMD MI325X` 1.28, `Google TPU v7 Ironwood` 1.18, `AWS Trainium3` 0.86, `AMD MI300X` 0.37, `Google TPU v6e` 0.23, `AWS Trainium2` 0.23, `Huawei Ascend 910C/950PR` 0.00(SMIC DUV). [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 2026년 글로벌 AI 생태계 EUV 합산(전 세계 중앙 176.7M 노광 대비): Nvidia 12.65M(7.16%) + Google TPU 2.43M(1.37%) + AI 보조 실리콘 1.70M(0.96%) + AMD 0.59M(0.33%) + AWS 0.44M(0.25%) = `17.81M` 노광(`10.08%`, 범위 `8.8~11.8%`). [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## Cloud-edge split & strategy

- AI EUV 수요(+50%/yr 외삽)가 ASML 증설(+25%/yr)을 계속 웃돌면 2028년 ~15.8%, 2029년 ~19.5%에 도달해 스마트폰·PC·자동차 반도체와 EUV 슬롯을 정면 경합한다. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]
- 전략 A(하이퍼스케일러): TPU/Trainium 병행, HBM 3사 멀티벤더, Rubin 조기 전환. 전략 B(개발팀 권장): 32~48GB 맥 로컬 30B(LPDDR5X · 비HBM) 및 초저가 API로 80% 오프로딩 + 프론티어 20% 집중 + 모델 중립 라우팅. 전략 C(인프라 기획): HBM 1b→1c 전환, HBM4 베이스 다이 파운드리화, ASML Low-NA `NXE:3800E/F` 출하 모니터링. [source: 2026-12-28-nvidia-euv-capacity-share | as-of: 2026-12-28]

## Related

- [[epoch-eci-laptop-gap]] — 어제 발행한 Epoch AI 노트북 오픈 모델 11.2개월 추격 해부(엣지·알고리즘 편).
- [[demolab]] — 1차 원천 데이터 직접 검증 및 무키 `#FFFFFF` 2배율 인라인 SVG 시각화·뷰포트 QA 방법론.
