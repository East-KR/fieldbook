---
name: marlin-4b
description: Qwen3.5-4B 기반 추가 파라미터 없는 침묵 추론 모델 Marlin-4B(2.6 GB Q4_K_M, Apache-2.0)와 Paper 1 루프 모델용 순환 KV 메모리 프리미티브 marlin-kv(473줄, arXiv:2612.39723)의 코드·가중치 해부, Apple M4 Pro llama.cpp 실측, 512토큰 반복 루프 및 4비트 사실 회상 저하 검증 노드. 4 GB 미만 로컬 추론 모델 선택, 8~16GB 장비 오프라인 코딩·RAG 설계, 루프 트랜스포머 KV 메모리 구현 시 읽는다.
aliases: ["Marlin-4B", "simeronAI/marlin", "marlin-kv", "Marlin-9B", "Marlin-4B-Dory", "SimeronAI/Marlin-4B"]
metadata:
  type: tool
  repo: simeronAI/marlin
  homepage: https://huggingface.co/SimeronAI/Marlin-4B
  license: Apache-2.0
  tags: [로컬 LLM, AI, 성능, LLM 평가, 토큰 비용, 개인정보]
  status: tried
  last_verified: 2026-12-30
  sources: [2026-12-30-marlin-4b]
  goals: [llm-app, context-cost]
  use_when: "8~16GB 노트북이나 모바일에서 2.6 GB(Metal 3.01 GiB) 초경량 오프라인 코딩·수학·JSON 추론 엔진을 IDE와 상시 공존시키거나, 로컬 RAG·코드 검색 MCP 앞단에 추론 CPU로 결합하거나, 루프 트랜스포머용 파라미터 없는 순환 KV 메모리(marlin-kv)를 연구할 때."
  avoid_when: "외부 검색 없이 단독 백과사전식 사실 질의·한국어 롱테일 상식 QA를 맡길 때(4비트 Hard SimpleQA 66.7%, 원본 대비 -20.0%p), 첫 글자 200 ms 이내 즉각 스트리밍이 필수일 때(TTFA 평균 3.56초 대기), 또는 24~48GB RAM 여유가 있어 Gemma 4 12B(78.0%)·Qwen4-35B-A3B를 구동할 수 있을 때."
  install_risk: low
  cost: "Q4_K_M 2.55 GiB(2,741 MB, 5.19 BPW) · 16K 활성 Metal 3.01 GiB(CLI RSS 3.13 GiB · 서버 36회 체크포인트 누적 8.66 GiB) · Apple M4 Pro tg256 66.2~67.9 tok/s(8K 깊이 92.3% 유지) · M4 Max 공식 114.9 tok/s · Apache-2.0"
  evidence: one-run
---

## Current picture

- `simeronAI/marlin`(커밋 `cc6168c`, 스타 327·포크 11, Apache-2.0, `arXiv:2612.39723`)은 하나의 이름 아래 두 계층을 담는다: ① Paper 1 `marlin-kv`(473줄)는 루프 언어모델(Ouro·Huginn·Dory)에 추가 가중치 0개로 출력→입력 재사영(`W_out→E_in` + RMS Match)과 BOS 뒤 가상 프리픽스 KV 슬롯(`[BOS, z_1..z_M, x_2..x_T]`)을 얹어 미본 2-Hop을 0%→98.4~99.6%로 끌어올리는 PyTorch 프리미티브이며, ② 배포 모델 `SimeronAI/Marlin-4B`는 비루프 32층 3:1 Gated DeltaNet 하이브리드(`Qwen3_5ForCausalLM`, 4.21B)에 122B 교사 증류·소프트 사영 정규화·RL을 적용해 `<=512`토큰 침묵 추론(`<think>`)으로 압축한 체크포인트다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- Apple M4 Pro(24GB, 273 GB/s)에서 `llama.cpp 1.2.0(b13368)` Metal 백엔드로 `Marlin-4B-Q4_K_M.gguf`(2,741,249,088 B)와 원본 `Qwen3.5-4B-Q4_K_M.gguf`(2,740,937,888 B, 차이 0.01%)를 직접 대조했다. `Marlin-4B`는 `tg256` 66.19(Q8_0 KV)~67.90 tok/s(F16 KV, 대역폭 66.2~67.9% 활용 · M4 Max 공식 114.9 tok/s와 물리적 정합), `pp512` 800.3 tok/s, 깊이 8,192토큰에서도 61.51 tok/s(92.3%)를 유지했고 16K 활성 Metal VRAM은 3.01 GiB(CLI 피크 RSS 3.13 GiB)였다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- 5개 조건 × 16개 추론·코딩·과학·IFEval 과제에서 `Marlin-4B (B=512)`는 12/16(코딩 4/4 실행 통과)·평균 4.44초로 동일 예산 원본 `Qwen3.5-4B (B=512)`(13/16, 12.73초)보다 2.87배 빨랐고 `Qwen3.5-4B No-Think`(12/16, 6.00초) 대비 가시 토큰을 6.25배 줄였다. 다만 숨겨진 `<think>` 동안 사용자가 기다리는 TTFA가 3.56초(No-Think 0.15초)로 길었고, `--reasoning-budget 512` 캡을 풀자(`B=-1`) `if_2_no_e`에서 986토큰 반복 루프·가시 응답 0토큰으로 종료했다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- 원천 `eval_results/*.json` 13종 감사에서 `Marlin-4B`는 4 GB 미만 파레토 선두(6대 시험 BF16 `k=8` 66.0% · 로컬 `k=1` 64.8%, 100 GB/s 11.2초)로 `Devstral 2 24B`(14.3 GB, 65.1%, 85.4초)와 동급이나 최신 `Gemma 4 12B`(7.5 GB, 78.0%, 45.8초)에는 12.0%p 뒤진다. 또한 `Marlin-4B` GPQA `rep_loop_rate`는 96.5%(자체 종료 23.7%)였고, `Marlin-9B`에서는 표준 `k=1`(68.3%)이 `k=8`(66.4%)을 +1.9%p 역전했다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- 35문항 4비트(`Q4_K_M`) 사실 회상 실측에서 `Marlin-4B`는 27/35(77.1%)로 원본 `Qwen3.5-4B`(30/35, 85.7%)보다 낮았고, 특히 Hard SimpleQA 15문항은 66.7%(10/15) 대 86.7%(13/15)로 -20.0%p 하락했다(봉준호 출생지 대구→서울, K2 초등자→에베레스트, 2002 튜링상→디피·헬먼, 서울 1호선 1974→1984). 이는 [[epoch-eci-laptop-gap]]의 SimpleQA 파라미터 장벽(R²=0.76) 및 공식 M4 Max 4비트 GPQA 하락(54.0%→43.3%, -10.7%p)과 일치한다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]

## Verdict

- (판정) 8~16GB 노트북·모바일의 오프라인 코딩·수학·JSON 변환 엔진 또는 로컬 RAG·MCP 앞단 추론 CPU로 조건부 권장한다(1회 실측). [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- (판정) 단독 사실 QA·즉각 스트리밍 챗봇에는 원본 `Qwen3.5-4B`나 클라우드 API가 유리하고, 16~48GB RAM 여유가 있다면 `Marlin-9B`(5.3 GB, 68.3%)·`Gemma 4 12B`(7.5 GB, 78.0%)·`Qwen4-35B-A3B`(157 tok/s)로 올린다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- (판정) install_risk low: Apache-2.0 라이선스(`Marlin-4B-Dory`만 OpenMDW-1.1), 완전 로컬·무텔레메트리로 동작하며 `llama.cpp >= 1.2.0(b13368+)`와 `--reasoning-budget 512` 하드 스톱을 반드시 함께 설정한다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]

## What it is

- **Paper 1 `marlin-kv` (473줄):** `marlin/projection.py`(144줄)의 `soft_decode_topk_module` + `_rms_match_to_embeddings`와 `marlin/prefix_kv.py`(329줄)의 `inject_virtual_prefix`, `overwrite_register_slots`(O(1) 100-hop), `DifferentiableLoopCache`로 구성되며 CPU/MPS 단위 테스트 7/7이 0.031초에 통과했다. M4 Pro MPS FP16에서 `V=32K` 0.61 ms · `V=248K` 5.38 ms(`k=1↔128` 차이 <0.02 ms), 100-hop 덮어쓰기 1.005 ms를 기록했다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- **배포 모델 `Marlin-4B` (2.6 GB `Q4_K_M`):** `Qwen3.5-4B`(32층 = 24층 Gated DeltaNet + 8층 Full GQA, `hidden=2560`, `vocab=248,320`, 256K 문맥)의 구조와 파라미터(4.21B)를 그대로 유지하며 `<=512`토큰 `<think>` 침묵 추론으로 증류·RL했다. 형제 모델로 `Marlin-9B`(5.3 GB, `k=1` 68.3%)와 무교사 자가증류 `Marlin-4B-Dory`(MATH-500 21.4%→70.0%)가 있다. [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]

## How to run

- `llama.cpp 1.2.0(b13368+)`: `llama-cli -hf SimeronAI/Marlin-4B:Q4_K_M -ngl 99 -c 16384 -fa on -ctk q8_0 -ctv q8_0 --reasoning-format deepseek --reasoning-budget 512 --temp 0 -sys "Think concisely and directly inside <think>. Give a clear final answer."` (`--spec-type ngram-simple`은 반복 코드에서만 +16.8% 유효). [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]
- Ollama: `ollama run hf.co/SimeronAI/Marlin-4B --hidethinking` (번들 `Modelfile`에 시스템 프롬프트·`temperature 0.0`·`num_ctx 16384` 포함). [source: 2026-12-30-marlin-4b | as-of: 2026-12-30]

## Related

- [[epoch-eci-laptop-gap]] — Epoch AI 노트북 오픈 모델 11.2개월 시차, Apple Silicon 메모리 티어, SimpleQA 파라미터 장벽(R²=0.76) 분석.
- [[llm-evals]] — LLM 벤치마크 조건·분모 및 프로토콜 비대칭 해석 원칙.
- [[demolab]] — 1차 소스·가중치 해부, 무키 인라인 SVG·2배율 차트 시각화 QA 방법론.
