---
name: epoch-eci-laptop-gap
description: 프론티어 AI 역량이 40B 미만 노트북급 오픈웨이트 모델에 도달하기까지 평균 11.2개월이 걸린다는 Epoch AI 리포트(2026-12-22)와 공개 ECI 원천 CSV 7종(292모델·59벤치마크·3,301행)의 직접 재계산·Apple Silicon 메모리/대역폭/TCO 분석·5대 평가 플랫폼 비교를 담은 개념 노드. 로컬 오픈웨이트 LLM 도입 시점, 하드웨어 RAM 선정, 로컬 vs 클라우드 TCO, ECI 해석 한계를 검토할 때 읽는다.
aliases: ["Epoch AI laptop open models ECI gap", "노트북급 오픈 모델 11개월 시차", "ECI", "Epoch Capabilities Index", "Muse Glimmer 1.5", "Inkling 2 Mini", "Qwen4-35B-A3B", "로컬 LLM TCO"]
metadata:
  type: concept
  repo: epoch-research/eci-public
  homepage: https://epoch.ai/data-insights/laptop-open-models-eci-gap
  license: CC-BY-4.0
  tags: [AI, LLM 평가, 성능, 토큰 비용, 개인정보, 에이전트]
  status: partly-tried
  last_verified: 2026-12-27
  sources: [2026-12-27-laptop-open-models-eci-gap]
---

## Current picture

- Epoch AI 리포트(Avery Yen, 2026-12-22)와 공개 원천 CSV 7종(`eci_all_models.csv` 24행, `eci_open_weight_under_40b.csv` 12행, `eci_trend_lines.csv`, `eci_scores.csv` 292모델, `benchmarked_models.csv`, `processed_data_for_eci.csv` 3,301행, `edi_scores.csv` 59벤치마크)을 Python으로 직접 재계산해 검증한 노드다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 보고서 핵심 수치는 완전히 재현됐다: 프론티어 OLS 기울기 `17.2427 ECI/yr`(R²=0.9919) 대 40B 미만 오픈웨이트 `13.5002 ECI/yr`(R²=0.9570), 일별 수평 시차 평균 `11.21개월`(6.27m→16.15m, Bootstrap 5,000회 90% CI `[10.03, 12.39]`, GPT-Ada 제외 `11.10m`), `Claude Fable 5`(ECI 163.6) 노트북 도달 전망 `2027-07-22`(`[2027-05-23, 2027-11-02]`). [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 민감도 검증에서 두 가지 핵심 단서가 드러났다: ① 2026년 12월 "16.2개월 확대"는 선형 회귀선 예측치(151.6) 기반이며 실제 최고 모델 `Muse Glimmer 1.5`(30B, 보고서 156.3 / 라이브 156.81)의 프론티어 추세 대비 실측 시차는 `12.1개월`이다; ② 라이브 CSV에서 2024년 2월 이후 `<40B` 14종을 모두 넣어 회귀하면 기울기가 `17.46 ECI/yr`로 프론티어와 평행해지고 시차도 `11.1→10.6개월`(평균 `10.83m`)로 벌어지지 않는다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 3계층 대조에서 전 규모 오픈웨이트(2024.04~ 19종, 최대 2.8T MoE `Kimi K3.1 Pro` 161.08)의 평균 시차는 `6.40개월`이며 30B `Muse Glimmer 1.5`(156.81)와의 격차는 단 `4.27 ECI`다. 영역별로는 에이전트 코딩·STEM(`FrontierCode 2.0` 5.0m, `Terminal-Bench 4.1` 6.4m, `CritPt v2` 6.7m)이 크게 좁혀진 반면, 오프라인 사실 기억(`SimpleQA Verified`)은 오픈웨이트 29종 회귀에서 `log10(Params)` R²=0.76(r=+0.87) 대 출시일 R²=0.01(r=-0.09)로 40B 미만 최고점이 12.9%(시차 28.5m)에 머무른다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- TCO 역설: `benchmarked_models.csv` 기준 ECI 160급 초저가 API(`Muse Ember 1.1` $0.07/$0.35, `Claude Haiku 5.5` $0.10/$0.50)가 월 5,000만 토큰에 `$6.3~$9.0`이라 단순 토큰비 절감용 48GB 맥북 프로($3,299) 구매는 367~524개월 적자지만, 기존 업무용 맥의 RAM 증설 차액(+$800)으로 `Sonnet 5.6`($180/월)·`Opus 5.6`($360/월)·`GPT-6.3 Astra`($720/월) 반복 호출을 덜어내면 `1.1~4.4개월` 만에 회수된다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

다른 섹션: Three-tier ECI recalculation, Benchmark bifurcation and quantization, Apple Silicon memory and bandwidth, TCO and privacy trade-offs, ECI methodology vs 4 trackers, Deployment options, Related.

## Three-tier ECI recalculation

- 프론티어 전체(24종, 2024-01-25 `GPT-4 Turbo` 125.0 → 2026-12-21 `GPT-Ada` 177.4): OLS 기울기 `17.2427 ECI/yr`(90% CI `[16.64, 17.81]`), R²=0.9919. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 전 규모 오픈웨이트(2024-04 `Mixtral 8x22B` 119.09 → 2026-10 `Kimi K3.1 Pro` 2.8T 161.08, 19종): OLS 기울기 `15.22 ECI/yr`, R²=0.977, 평균 시차 `6.40개월`(4.0m→8.8m). [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 40B 미만 오픈웨이트(보고서 12종, `phi-3-small 7.4B` 116.1 → `Muse Glimmer 1.5` 30B 156.3): OLS 기울기 `13.5002 ECI/yr`(90% CI `[11.09, 14.77]`), R²=0.9570, 평균 시차 `11.21개월`(6.27m→16.15m). [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 16B 이하 초경량 오픈웨이트(2024-04~ 6종, 최고 `Qwen3.5-9B` 139.42): OLS 기울기 `14.14 ECI/yr`, R²=0.818, 평균 시차 `12.68개월`. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 2026년 출시 40B 미만 기록 모델 6종 중 5종의 프론티어 추세 대비 실측 시차는 `10.8~12.1개월`(`Qwen3.5-35B-A3B` 11.0m, `Gemma 4 31B IT` 10.8m, `Qwen3.6 27B` 10.9m, `Qwen 3.8 27B` 11.9m, `Muse Glimmer 1.5` 12.1m)이며 `Inkling 2 Mini`만 14.9m였다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## Benchmark bifurcation and quantization

- `processed_data_for_eci.csv`(3,301행) 오픈웨이트 회귀 결과: `GPQA Diamond`(n=77) 출시일 R²=0.90 대 파라미터 R²=0.37, `Mock AIME`(n=70) 출시일 R²=0.85 대 파라미터 R²=0.24, `ARC-AGI-2`(n=23) 출시일 R²=0.67 대 파라미터 R²=0.00, `FrontierMath T1-3`(n=29) 출시일 R²=0.53 대 파라미터 R²=0.15. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- `SimpleQA Verified`(오픈웨이트 n=29): `log10(Params)` r=+0.87(R²=0.76) 대 출시일 r=-0.09(R²=0.01). 40B 미만 최고점은 `Qwen4-35B-A3B` 12.9%, `Muse Glimmer 1.5` 12.5%로 2.8T `Kimi K3.1 Pro`(62.2%) 및 폐쇄형 `Claude Fable 5.2`(94.0%)와 큰 격차를 보인다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 1차 공식 4비트 양자화 손실(Epoch AI 실측): Google `Gemma 4 31B IT` FP16 145.9 → 4-bit QAT 145.4(-0.5 ECI), Meta `Muse Glimmer 1.5` FP16 156.3 → INT4 QAD 154.7(-1.6 ECI, 90% CI 중첩). 서드파티 `Qwen3.8 27B GGUF Q4_K_M`(llama.cpp)은 GPQA 89.2→91.9%, Mock AIME 88.3→97.8%, Mystery 17.0→17.0%, Chess 18.0→15.0%, SimpleQA 9.7→7.7%로 추론 하락이 일관되지 않았다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## Apple Silicon memory and bandwidth

- macOS 기본 GPU 유선 메모리 상한은 통합 메모리의 약 75%(16GB→12GB, 24GB→18GB, 32GB→24GB, 48GB→36GB, 64GB→48GB)이며 `sudo sysctl iogpu.wired_limit_mb`로 조정 가능하나 OS 스왑 위험이 따른다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 티어별 최고 ECI 도달선: 16GB `Qwen3.5-9B`(139.4), 24GB `Inkling 2 Mini`(151.0), 32GB `Muse Glimmer 1.5 INT4`(154.8), 48GB `Muse Glimmer 1.5`·`Qwen4-35B-A3B QAT` 256K 동시 검증(156.3), 64GB 30B Q8·`Llama 3.3 70B`·유선 상한 조정 시 `Mistral 5 Nano 95B-A7B`(157.4). [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 256K 컨텍스트 메모리 분해: 64층 표준 GQA `Qwen3-32B`는 Q8 KV 캐시만 32GB를 먹어 총 53.6GB로 48GB 맥을 초과하지만, 3:1 하이브리드(Gated DeltaNet 30층 + Qwen Sparse Attention 10층) `Qwen4-35B-A3B`는 27.3GB 안에 들어온다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- Epoch AI 48GB M5 Pro OhMyPi 1시간 코딩 에이전트 실측(256K 컨텍스트 전원 완주): `Qwen4 35B QAT`(Splash, ~3B 활성) `157.4 tok/s`(3m56s, 33.5K토큰), `Inkling 2 Mini`(Splash, 12층 3회 루핑·~5.4B 실효 활성) `71.9 tok/s`(16m16s, 60.4K토큰), `Muse Glimmer 1.5 INT4`(muse-inference, 30B Dense + MTP 투기적 디코딩 2.8배 가속) `38.3 tok/s`(6m40s, 15.0K토큰). 동시기 클라우드 OpenRouter 중앙값은 `Claude Fable 5.2` 75 tok/s, `GPT-6.2 Astra` 45 tok/s였다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## TCO and privacy trade-offs

- 월 5,000만 토큰(입력 80%:출력 20%) 기준 `benchmarked_models.csv` 클라우드 API 월액: `Muse Ember 1.1`(ECI 160.3) $6.3, `Claude Haiku 5.5`(160.1) $9.0, `GPT-6.1 Terra`(167.5) $90.0, `Claude Sonnet 5.6`(168.9) $180.0, `Claude Opus 5.6`(174.7) $360.0, `GPT-6.3 Astra`(174.7) $720.0. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 하드웨어 회수 기간: MBP 48GB($3,299) 전액은 초저가 API 대비 367~524개월, Sonnet 5.6 대비 18.3개월, Opus 5.6 대비 9.2개월; Mac Mini 48GB($2,499)는 Sonnet 13.9개월·Opus 6.9개월; 기존 업무용 맥 RAM 증설 차액(+$800)은 Sonnet 4.4개월·Opus 2.2개월·Astra 1.1개월에 회수된다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## ECI methodology vs 4 trackers

- `epoch-research/eci-public`: `μ[m,b] = sigmoid(α_b · (ECI_m − EDI_b))`, Beta 우도 MCMC 베이지안 추정, `[0.05, 0.95]` 중도절단, 최소 4개 중간 난이도 벤치마크 조건, `Claude 3.5 Sonnet = 130` · `GPT-5 = 150` 앵커 고정, 59개 벤치마크 EDI 분포 `37.9(LAMBADA) ~ 177.2(CL-bench)`. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 한계: 단일 차원 압축(코딩 5m vs 암기 28.5m 은폐), 신규 데이터 편입 시 전체 사후 재추정(refit)으로 점수 이동(`Muse 1.5`: 12/21 156.3 → 12/27 156.81), 비용·TPS·양자화 제약 미반영. Artificial Analysis(성능-가격-TPS), LiveBench(오염 방지), SWE-bench/Terminal-Bench(실제 코드 실행), LMArena(인간 선호 Elo)와 교차 해석해야 한다. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## Deployment options

- 방안 A(완전 로컬·에어갭): 보안·규제 환경에서 48GB+ 맥 + `Muse 1.5 INT4`/`Qwen4-35B-A3B` + 사내 RAG·로컬 MCP 결합. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 방안 B(로컬+클라우드 하이브리드, 권장): 32~48GB 맥에서 반복 코딩·테스트·민감 로그 80%를 로컬 처리하고 난제 설계·최종 리뷰 20%만 프론티어 API로 에스컬레이션. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]
- 방안 C(클라우드 전용): 16GB 노트북 유지·외부 전송 허용 환경에서 초저가 ECI 160 API + 프론티어 API 라우팅. [source: 2026-12-27-laptop-open-models-eci-gap | as-of: 2026-12-27]

## Related

- [[llm-evals]] — LLM 평가와 벤치마크 해석 원칙.
- [[memory-benchmarks]] — 벤치마크 헤드라인 수치의 조건·분모 검증 사례.
- [[demolab]] — 1차 원천 데이터 직접 검증 및 무키 인라인 SVG·2배율 시각화 QA 방법론.
