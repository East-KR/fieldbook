---
name: pleasant
description: Rust 이터레이터 문법으로 map·filter·reduce·prefix scan·32진 Min-Tree를 WGSL 컴퓨트 셰이더로 컴파일해 WebGPU/Metal/Vulkan/DX12에서 실행하는 Apache-2.0 GPU 병렬 컴퓨팅 라이브러리(friendlymatthew/pleasant v0.1.1, 5028e3b) 및 JSON Huang 12스테이지 GPU JSON 파서·RFC 8259 검증기. FSM 전이 합성 모노이드, Brent–Kung 프리픽스 스캔, Apple M4 Pro 1~200 MB 실측(simdjson·serde_json·orjson 대조), 6비트 u8 패킹 4.05배 가속 실험이 필요할 때 읽는다.
aliases: ["JSON Huang", "pleasant", "friendlymatthew/pleasant", "pleasant-derive", "ComposeQuoteTransitions", "gpu-json"]
metadata:
  type: tool
  repo: friendlymatthew/pleasant
  homepage: http://chunkofcoal.com/posts/gpu-json/
  license: Apache-2.0
  tags: [GPU, Rust, 성능, 문서 파싱, 프로그래밍 언어]
  status: tried
  last_verified: 2026-12-28
  sources: [2026-12-28-json-huang-pleasant]
  goals: [dev-workflow]
  use_when: "CUDA 종속 없이 Apple Silicon(Metal)·Vulkan·DX12·WebGPU에서 모노이드 프리픽스 스캔·스트림 압축·32진 요약 트리 등 병렬 알고리즘을 Rust 이터레이터 문법으로 구현·프로파일링하거나, JSON 파싱 결과를 CPU로 회수하지 않고 GPU 버퍼 안에서 후속 필터·집계로 이어 가는 파이프라인을 프로토타이핑할 때."
  avoid_when: "일반 웹 API 서버·CLI·로그 수집기에서 CPU 메모리 객체로 JSON을 빠르게 파싱하거나(simdjson·orjson·sonic-rs 적합), 10 KB~5 MB 소형 문서를 저지연·저메모리로 처리해야 할 때, 또는 200 MB 초과 초대형 NDJSON을 NVIDIA GPU에서 Arrow 테이블로 직접 적재할 때(RAPIDS cuDF 적합)."
  install_risk: low
  cost: "cargo test 292/292 PASS(3.8초, Apple M4 Pro Metal 4) · 100.71 MB JSON resident 136.4 ms(739 MB/s) / checked 147.8 ms(681 MB/s) / host_tape 272.4 ms · 201.43 MB resident 278.2 ms(724 MB/s) · 최악 GPU 버퍼 증폭 69.4배(200 MB 시 ~13.98 GB)"
  evidence: one-run
---

## Current picture

- `friendlymatthew/pleasant` v0.1.1(커밋 `5028e3b`, Apache-2.0, Rust edition 2024, `wgpu 31.0.1`, 2026-12-28 기준 스타 90·포크 2·오픈 이슈 0)는 비중복 Rust 13,851줄(`src/` 12,283줄 + `pleasant-derive` 127줄 + `examples/json/*.rs` 1,227줄 + 기타 예제 214줄) 규모다. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 원문 블로그(chunkofcoal.com/posts/gpu-json, 2026-12-27) 1편은 3상태 FSM(`Outside`/`Inside`/`Escaped`) 전이 함수 합성 모노이드(`ComposeQuoteTransitions`)와 Brent–Kung 배타적 프리픽스 스캔만 다루지만, `examples/json/`에는 3바이트 윈도 경계 마스크, 스트림 압축, 중첩 깊이 스캔, 32진 Min-Tree 부모 탐색(`find_previous_if`), 20바이트 `TapeEntry` 조립, RFC 8259 문법·숫자·UTF-16 서로게이트·UTF-8 병렬 검증까지 12스테이지(생성 WGSL 14셰이더 1,791줄) 전체가 구현돼 있다. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- Apple M4 Pro(20코어 Metal 4, `TIMESTAMP_QUERY=true`) 격리 실측에서 `cargo test` 292/292 전수 통과(lib 215 + json 18 + doc 31 + compile-fail 28). 1 MB 형태별 비교에서 `dense_1mb`(104만 토큰)는 `find_previous_if` 가드로 Stage 04가 -93.9%(3,782→231 μs), resident가 -67.9%(5.141→1.650 ms) 줄어 `simdjson DOM`(2.548 ms)을 역전했으나, `sparse_1mb`(4.1K 토큰)는 42디스패치 고정비로 `simdjson On-Demand`(0.107 ms)에 12.7배 뒤졌다(1회). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 5~200 MB 대용량 스케일링(`adapter.limits()` 4 GiB 적용)에서 `pleasant`는 699~739 MB/s(resident) · 644~681 MB/s(checked)로 선형 확장해 100.71 MB 기준 `serde_json::Value`(297.0 ms)·`orjson`(318.6 ms)을 2배 이상 앞섰으나, 단일 코어 `simdjson v3.12.3`(DOM 60.3 ms · On-Demand 30.7 ms)과 무할당 `serde_json::IgnoredAny`(118.5 ms)에는 열세였고 CPU `host_tape` 회수 시 272.4 ms(+84%)로 늘었다(1회). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 직접 수행한 6비트 `u8` 패킹 A/B 실험에서 `QuoteTransition`을 12 B 구조체에서 1 B `u8`로 압축하자 `pleasant`의 4-lane 워드 패킹 로컬 스캔이 발동해 Stage 00이 50 MB 11.43→2.82 ms(**17.84 GB/s, 4.05배**), 100 MB 22.85→5.70 ms(**17.68 GB/s, 4.01배**)로 가속되고 VRAM이 12배 절감됐다(1회). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 주의: `Gpu::new()`는 WebGPU 기본 128 MiB 한도만 열어 6.71 MB 초과 JSON에서 컴파일 실패하며, `Dynamic` 최악 용량 예약 때문에 전체 GPU 버퍼가 입력의 69.4배(200 MB 입력 시 약 13.98 GB)까지 증폭된다([[cautions-low-3]] 583·584번). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) CUDA 없이 Apple Silicon·Vulkan·WebGPU에서 모노이드 프리픽스 스캔·스트림 압축·32진 요약 트리 같은 GPU 병렬 알고리즘을 Rust 이터레이터 스타일로 연구·프로토타이핑하거나, 파싱 뒤 GPU 내부 후속 연산으로 연결하는 파이프라인에 권장한다(1회 실측). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- (판정) CPU 메모리로 JSON 객체를 소비하는 일반 백엔드·API·CLI 워크로드에는 단일 코어 1.7~3.6 GB/s를 내는 `simdjson`이나 `orjson`·`serde_json`·`sonic-rs`가 훨씬 적합하다. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- (판정) install_risk low: Apache-2.0 오픈소스, 순수 Rust + `wgpu` 네이티브 컴파일, 네트워크 호출·텔레메트리 없음, `naga` 정적 WGSL 검증과 28건 `compile-fail` 타입 안전성 테스트를 확인했다. 다만 `Gpu::new()` 6.71 MB 한도와 69.4배 버퍼 증폭은 대용량 투입 전 확인해야 한다([[cautions-low-3]] 583·584번). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## What it is

- **4계층 WGSL 컴파일러 (`src/` 12,283줄):** 지연 스트림(`Stream<O, L>`)과 `Fixed`/`Dynamic` 팬텀 타입 → 심볼릭 `Expr` DAG 연산자 퓨전 및 분기 공유 → `src/wgsl/*` 코드 생성(`bool` 32개·`u8` 4개·`u16` 2개 32비트 워드 자동 패킹, `extractBits` 로컬 스캔) → `wgpu 31.0.1` 이식형 실행 + `graph.shaders()`·`graph.profile()`. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- **JSON Huang 12스테이지 파이프라인 (`examples/json/*.rs` 1,227줄):** ① 3상태 FSM 모노이드(`ComposeQuoteTransitions`) Brent–Kung 배타적 프리픽스 스캔, ② 3바이트 윈도 경계 마스크 `unzip` + `starts`/`ends` 스트림 압축, ③ `gather`+`depth_delta` `SumI32` 스캔, ④ 32진 Min-Tree `find_previous_if(MinI32, depth > 1)` 부모 탐색, ⑤ 20 B `TapeEntry` 조립, ⑥ 3-토큰 문법·`MaxU32` 비숫자 마커 숫자 구문·`i±6` UTF-16 서로게이트 쌍·4바이트 UTF-8 병렬 검증(`MinU32` 리덕션). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## How to run

- 격리 빌드·테스트: `git clone --depth 1 https://github.com/friendlymatthew/pleasant.git /tmp/pleasant-lab && cd /tmp/pleasant-lab && cargo test --lib && cargo test --examples && cargo test --doc` [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 셰이더 덤프·프로파일러 및 벤치마크: `cargo run --release --example inspect` 및 `cargo run --release --example json -- --bench <file.json>` (6.71 MB 초과 파일은 `Gpu::from_wgpu`에 `adapter.limits()` 적용 필요) [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## Observed results

- 빌드·테스트(1회, Apple M4 Pro Metal 4, `rustc 1.97.1`): `cargo test --lib` 215/215(0.99s), `examples/json` 18/18(1.06s), `doctest` 31 pass + 28 compile-fail pass(1.75s), 합계 292/292 PASS. 생성 WGSL 14셰이더 1,791줄. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 1 MB 형태별 실측(중앙값 15회): `mixed_1mb` pleasant res 1.694 ms(가드 전 2.070, -18.2%) / chk 1.969 / host 3.042 vs simdjson OD 0.317 / DOM 0.615, serde Val 3.057, orjson 2.145; `dense_1mb` pleasant res 1.650 ms(가드 전 5.141, -67.9%; Stage 04 3,782→231 μs, -93.9%) / chk 1.967 vs simdjson DOM 2.548; `sparse_1mb` pleasant res 1.359 vs simdjson OD 0.107; `nested_1mb` 대조군 pleasant res 5.085(가드 전 5.111). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 5~200 MB 대용량 스케일링(`adapter.limits()` 4 GiB): 100.71 MB(27.65M 토큰, 55디스패치) pleasant res 136.35 ms(739 MB/s) / chk 147.79 ms(681 MB/s) / host 272.36 ms vs simdjson OD 30.66 ms(3,285 MB/s) / DOM 60.26 ms(1,671 MB/s) / serde Ign 118.49 ms / serde Val 297.03 ms / orjson 318.59 ms / Py json 629.34 ms; 201.43 MB(55.30M 토큰) pleasant res 278.19 ms(724 MB/s) / chk 309.19 ms vs simdjson DOM 144.60 ms / orjson 524.32 ms / serde Val 582.98 ms. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 6비트 `u8` 패킹 A/B(1회, 7회 중앙값): `scale_50mb.json` Stage 00 struct 12B 11.429 ms(4.41 GB/s) → u32 4B 7.446 ms(6.76 GB/s, 1.54×) → u8 1B 2.822 ms(17.84 GB/s, 4.05×); `scale_100mb.json` 22.852 ms → 14.960 ms(1.53×) → 5.698 ms(17.68 GB/s, 4.01×). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## Limits and gotchas

- `Gpu::new()`는 `wgpu::Limits::default()`(128 MiB storage)만 열어 20 B `TapeEntry`가 6.71 MB 초과 시 실패(7 MB 실측 `140,000,000 > 134,217,728`). `adapter.limits()`(Metal 4 GiB)를 열어도 단일 버퍼 상한이 214.7 MB(220 MB 실측 실패)다([[cautions-low-3]] 583번). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- `Dynamic` 스트림 최악 용량 예약 때문에 전체 GPU 버퍼가 입력의 69.4배(200 MB 입력 시 약 13.98 GB)까지 늘어나고, `Buffer::to_vec()`는 유효 길이가 아닌 전체 예약 용량을 스테이징 복사한다([[cautions-low-3]] 584번). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 현재 프리픽스 스캔이 다단계 Brent–Kung(스캔당 7디스패치, 총 55디스패치) 구조라 소형·희소 문서에서 디스패치 고정비가 크며, `examples/json`은 문자열 언이스케이프·숫자 디코딩·쿼리 API를 포함하지 않는다. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## Security and privacy

- 순수 로컬 GPU 컴퓨트 라이브러리(Apache-2.0)로 네트워크 통신·텔레메트리·임의 명령 실행이 없으며, 모든 생성 WGSL은 `naga`·`wgpu` 경계 검사 및 에러 스코프(`capture_errors`)를 통과한다. [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## Use cases

- Apple Silicon·Vulkan·WebGPU에서 CUDA 없이 모노이드 프리픽스 스캔·스트림 압축 커널을 Rust로 작성·프로파일링(직접 실행). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- 50~200 MB 대용량 JSON의 RFC 8259 유효성 및 Flat Tape 구조를 GPU 상주 상태로 검증(직접 실행). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]
- GPU 상주 `TapeEntry` 위에 후속 필터·집계·벡터 연산을 단일 `ComputeGraph`로 결합하는 파이프라인 설계(아이디어). [source: 2026-12-28-json-huang-pleasant | as-of: 2026-12-28]

## Related

- [[tern]] — 같은 Rust + `naga` WGSL 파이프라인으로 Apple Silicon Metal·WebGPU 크로스 플랫폼 GPU 실행을 구현한 네이티브 터미널.
- [[demolab]] — 본 분석의 1차 소스 해부·직접 A/B 실측·무키 2배율 SVG/시각 QA 방법론 출처.
