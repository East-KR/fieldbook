---
name: 2026-12-28-json-huang-pleasant
description: "원문 글: JSON Huang과 pleasant 해부, FSM 모노이드 스캔으로 JSON을 GPU에서 병렬 파싱하는 구조. 유한상태머신 전이 합성과 배타적 프리픽스 스캔으로 JSON 파싱·검증을 GPU에서 병렬화하는 알고리즘과 오픈소스 Rust 라이브러리 pleasant의 내부 구조를 코드와 실측으로 해부했습니다."
metadata:
  type: "article"
  title: "JSON Huang과 pleasant 해부, FSM 모노이드 스캔으로 JSON을 GPU에서 병렬 파싱하는 구조"
  date: "2026-12-28"
  repo: "friendlymatthew/pleasant"
  tags: ["GPU", "Rust", "성능", "문서 파싱", "프로그래밍 언어"]
  reading_minutes: 26
  byline: "github.com/friendlymatthew/pleasant chunkofcoal.com/posts/gpu-json 읽는 데 26분 v0.1.1 (5028e3b)"
  human_page: "../../site/2026-12-28-json-huang-pleasant.html"
---

# JSON Huang과 pleasant 해부, FSM 모노이드 스캔으로 JSON을 GPU에서 병렬 파싱하는 구조

유한상태머신 전이 합성과 배타적 프리픽스 스캔으로 JSON 파싱·검증을 GPU에서 병렬화하는 알고리즘과 오픈소스 Rust 라이브러리 pleasant의 내부 구조를 코드와 실측으로 해부했습니다.

## 요약

유한상태머신 전이 합성과 배타적 프리픽스 스캔으로 JSON 파싱·검증을 GPU에서 병렬화하는 알고리즘과 오픈소스 Rust 라이브러리 pleasant의 내부 구조를 코드와 실측으로 해부했습니다.

**판정: GPU 병렬 알고리즘 학습·WebGPU 파이프라인 연구에 권장 (일반 CPU 파싱은 simdjson 권장)** CUDA 종속 없이 WebGPU/WGSL(`wgpu 31`) 위에서 이터레이터형 커널 퓨전, 워드 자동 패킹, FSM 모노이드 스캔, 32진 Min-Tree, RFC 8259 전수 검증을 통합한 완성도가 돋보입니다. 50~200 MB에서 `serde_json::Value`·`orjson`을 2배 이상 앞서지만, CPU `simdjson` 단일 코어에는 2.3~4.8배 뒤지고 69.4배 GPU 버퍼 증폭과 `Gpu::new()` 6.71 MB 기본 한계가 있어 GPU 상주 분석 파이프라인이나 병렬 알고리즘 레퍼런스로 적합합니다.

### Apple M4 Pro 격리 환경 5단계 코드 해부·대용량 실측·최적화 A/B 흐름

1. **원문·코드 해부**: `pleasant` v0.1.1(13,851 Rust LOC)과 생성 WGSL 14셰이더(1,791줄), 12스테이지 JSON 파이프라인을 분석했습니다.
2. **빌드·한계 프로브**: Metal 4에서 292/292 테스트를 통과시키고 `Gpu::new()` 6.71 MB 대 `adapter.limits()` 214.7 MB 상한을 실측했습니다.
3. **1 MB 형태·가드 A/B**: `mixed`·`sparse`·`dense`·`nested` 4종에서 9개 파서 모드와 `find_previous_if` 가드 효과(-67.9%)를 대조했습니다.
4. **5~200 MB 스케일링**: `simdjson`·`serde_json`·`orjson`·Python `json`과 201.4 MB(5,530만 토큰)까지 처리량·지연시간을 실측 비교했습니다.
5. **6비트 u8 A/B 실험**: `QuoteTransition` 12B→1B(`u8`) 압축으로 Stage 00 4.05배 가속(17.84 GB/s)과 12배 메모리 절감을 실증했습니다.

### 3상태 FSM 전이 함수를 모노이드로 합성해 이스케이프 따옴표 판별을 GPU에서 병렬화합니다

`["6\"", 28]`처럼 이스케이프 따옴표가 섞이면 단순 따옴표 누적합이 깨집니다. JSON Huang은 각 바이트를 `Outside`·`Inside`·`Escaped` 3상태 전이 함수(3-원소 LUT)로 추측 매핑하고, 결합법칙을 만족하는 함수 합성(`ComposeQuoteTransitions`)에 Brent–Kung 배타적 프리픽스 스캔을 적용해 O(n) 작업량·O(log n) 깊이로 문자열 경계를 복원합니다.

원문 블로그 1편이 1단계만 다룬 것과 달리 `examples/json/`에는 3바이트 윈도 경계 마스크, 스트림 압축, 중첩 깊이 스캔, 32진 Min-Tree 부모 탐색, 20바이트 Flat Tape 조립, RFC 8259 전수 검증까지 12스테이지 전체가 이미 구현돼 있습니다.

*[그림] JSON Huang 12스테이지 GPU 파싱·RFC 8259 검증 전체 파이프라인과 100 MB 실측 GPU 시간입니다.*

*[그림] 문자열 경계 3상태 FSM 상태 전이도와 전이 함수 합성 모노이드 대수 구조입니다.*

### pleasant 컴파일러는 Rust 이터레이터를 WGSL로 퓨전·패킹해 Apple M4 Pro Metal에서 바로 돌립니다

`pleasant` v0.1.1(13,851 Rust LOC, `wgpu 31.0.1`)은 `map(quote_transition)`을 로컬 프리픽스 스캔 셰이더에 직접 퓨전하고, `bool` 32개·`u8` 4개·`u16` 2개를 32비트 워드에 자동 패킹합니다. 격리 빌드에서 292/292 테스트(컴파일 실패 타입 검증 28건 포함)가 3.8초 만에 전수 통과했습니다.

단, `Gpu::new()`는 WebGPU 기본 한도(128 MiB)만 요청해 20바이트 `TapeEntry` 할당이 6.71 MB 초과 시 실패합니다. `Gpu::from_wgpu`에 `adapter.limits()`(Metal 4 GiB)를 넘기면 단일 버퍼 한도가 214.7 MB까지 열려 201.43 MB(5,530만 토큰)까지 통과합니다.

*[그림] Rust Iterator → Symbolic IR → WGSL 퓨전·패킹으로 이어지는 pleasant 4계층 컴파일러 구조입니다.*

*[그림] Apple M4 Pro 292/292 테스트 통과 로그와 128 MiB(6.71 MB) 대 4 GiB(214.7 MB) 한계 실측입니다.*

### 1 MB 형태별 비교에서는 dense에서 simdjson DOM을 역전했고, depth ≤ 1 가드가 -67.9%를 줄였습니다

32진 Min-Tree(`find_previous_if`)에 `depth > 1` 가드를 걸어 평탄 배열의 `depth==1` 부모를 인덱스 0으로 단축하자 `dense_1mb` Stage 04가 3,782 μs에서 231 μs(-93.9%)로, 전체 resident가 5.141 ms에서 1.650 ms(-67.9%)로 줄었습니다. `depth=2` 대조군 `nested_1mb`(5.085 ms)는 불변이어서 원인이 입증됐습니다.

104만 토큰이 밀집한 `dense_1mb`에서는 `pleasant` resident(1.650 ms)·checked(1.967 ms)가 `simdjson DOM`(2.548 ms)과 `serde_json::Value`(3.473 ms)를 앞질렀지만, 긴 문자열 위주 `sparse_1mb`(4.1K 토큰)에서는 42디스패치 고정비 탓에 `simdjson On-Demand`(0.107 ms)에 12.7배 뒤졌습니다.

*[그림] 32진 Min-Tree 부모 괄호 탐색 경로와 depth ≤ 1 가드 A/B 실측 비교입니다.*

*[그림] 1 MB 4대 JSON 형태별 9개 파서 모드 지연시간 실측과 가드 A/B 요약표입니다.*

### 5~200 MB 스케일링에서 serde\_json·orjson을 2배 압도하지만, simdjson 단일 코어에는 2.3배 열세입니다

5.04 MB에서 201.43 MB까지 `pleasant`는 699~739 MB/s(resident) · 644~681 MB/s(checked)로 흔들림 없이 선형 확장했습니다. 100.71 MB 기준 `checked`(147.8 ms)는 `serde_json::Value`(297.0 ms)와 `orjson`(318.6 ms)보다 2배 이상, Python `json`(629.3 ms)보다 4.3배 빨랐습니다.

그러나 Apple M4 Pro 단일 코어 NEON 기반 `simdjson v3.12.3`이 DOM 60.3 ms(1,671 MB/s)·On-Demand 30.7 ms(3,285 MB/s)로 여전히 압도적 1위였고, `host_tape` CPU 회수(272.4 ms)를 포함하면 GPU 우위가 크게 줄어듭니다.

*[그림] 5 MB~200 MB 대용량 JSON 처리량 스케일링 곡선과 파서별 중앙값 지연시간 비교표입니다.*

*[그림] 100.71 MB graph.profile() 12스테이지 GPU 타임스탬프 순위와 69.4배 버퍼 증폭 해부입니다.*

### 직접 실험한 6비트 u8 패킹이 Stage 00을 4.05배(17.84 GB/s) 끌어올리며 최적화 경로를 입증했습니다

100 MB 프로파일에서 검증 5스테이지가 40.8%(77.2 ms), `QuoteTransition` 스캔이 22.9 ms, GPU 최악 예약 메모리가 입력의 69.4배(200 MB 시 약 13.98 GB)에 달했습니다. 3상태 전이표는 6비트면 충분하므로 `struct { u32×3 }`(12 B)를 `u8`(1 B)로 압축하는 A/B 실험을 직접 실행했습니다.

`pleasant`의 `u8` 4-lane 워드 패킹과 로컬 스캔이 자동 발동하며 Stage 00이 50 MB에서 11.43 ms→2.82 ms(17.84 GB/s, 4.05배), 100 MB에서 22.85 ms→5.70 ms(17.68 GB/s, 4.01배)로 뛰고 메모리도 12배 줄었습니다. 여기에 단일 패스 decoupled look-back 스캔과 청크 스트리밍이 더해지면 CPU SIMD와의 격차를 크게 좁힐 수 있습니다.

*[그림] 12바이트 구조체 대 u32 대 u8 6비트 패킹 A/B 실측(4.05배 가속, 17.84 GB/s)입니다.*

*[그림] JSON 파서 생태계 6종 비교표와 GPU 파싱 도입 의사결정 프레임워크입니다.*

### Apple M4 Pro Metal 4 격리 환경 직접 실측 핵심 수치

- 292 / 292 PASS (3.8초): lib 215 · examples/json 18 · doctest 59 (compile-fail 28) 전수 통과
- 739 / 681 MB/s (100 MB): pleasant GPU resident(136.4 ms) · checked(147.8 ms) vs serde 297 ms · orjson 319 ms
- 4.05× 17.84 GB/s: 직접 실측 6비트 u8 패킹 A/B: Stage 00 11.43→2.82 ms · VRAM 12배 절감
- 6.71 / 214.7 MB 상한: Gpu::new() 128 MiB 기본 한도 vs adapter.limits() 4 GiB · 최악 증폭 69.4배

### JSON Huang & pleasant v0.1.1 검증 요약

**직접 확인한 핵심 강점**

- CUDA 없이 표준 WGSL(`wgpu 31`)로 Apple M4 Pro Metal 4에서 292/292 테스트와 201.43 MB(5,530만 토큰) 파싱·RFC 8259 검증을 완주했습니다.
- 연산자 퓨전, `bool`/`u8`/`u16` 자동 워드 패킹, `Fixed`/`Dynamic` 타입 안전성, `graph.profile()` 하드웨어 타임스탬프가 내장돼 있습니다.
- `find_previous_if` 가드로 `dense_1mb` Stage 04를 -93.9% 줄여 `simdjson DOM`(2.548 ms)을 역전(1.650 ms)했고, 50~200 MB에서 `serde_json::Value`·`orjson`을 2배 이상 앞섰습니다.
- 6비트 `u8` 패킹 A/B에서 `pleasant`의 워드 패킹 스캔이 17.84 GB/s(4.05배 가속)를 달성해 높은 최적화 잠재력을 실증했습니다.

**확인된 제약과 주의점**

- 100 MB 실전 JSON에서 단일 코어 `simdjson v3.12.3`(DOM 60.3 ms · On-Demand 30.7 ms)이 여전히 2.3~4.8배 빠릅니다.
- `Gpu::new()` 기본 128 MiB 한도로 6.71 MB 초과 JSON이 실패하며, 4 GiB 한도를 열어도 최악 버퍼 증폭이 69.4배(200 MB 시 약 13.98 GB)에 달합니다.
- `host_tape`로 CPU 회수 시 전체 예약 용량을 스테이징 복사해 100 MB 지연시간이 147.8 ms→272.4 ms로 84% 증가합니다.
- 다단계 Brent–Kung 스캔(스캔당 7디스패치, 총 55디스패치) 구조라 `sparse_1mb` 같은 소형·저밀도 문서에서는 고정비로 CPU에 크게 밀립니다.

### pleasant(JSON Huang) 대 CPU SIMD·CUDA GPU 파서 선택 축

**pleasant v0.1.1 (WebGPU/WGSL · GPU 상주 파이프라인)**

- Apple Silicon·Vulkan·DX12·WebGPU에서 CUDA 없이 실행되는 이식형 Rust GPU DSL입니다.
- 파싱 결과(Flat Tape)를 GPU 버퍼에 둔 채 후속 필터·집계·시각화로 곧바로 연결할 수 있습니다.
- FSM 모노이드·32진 Min-Tree·병렬 RFC 8259 검증이 1,227줄 예제 코드로 깔끔하게 공개돼 있습니다.

**simdjson · orjson · serde\_json · RAPIDS cuDF**

- `simdjson`은 단일 CPU 코어로 1.7~3.6 GB/s를 내며 일반 백엔드·API 서버의 부동의 표준입니다.
- `orjson`·`serde_json`은 Python/Rust 생태계 통합과 CPU 객체 역직렬화 편의성이 강점입니다.
- `RAPIDS cuDF`는 NVIDIA CUDA 전용 단일 패스 스캔으로 수 GB/s 컬럼 적재를 지원하지만 macOS·웹에서 실행할 수 없습니다.

### 도입 적합성 판단

**적합한 경우**

- CUDA 없이 Apple Silicon·Vulkan·WebGPU에서 모노이드 스캔·스트림 압축 등 GPU 병렬 알고리즘을 Rust로 구현·학습할 때
- 대용량 JSON을 GPU 메모리에 올린 뒤 CPU로 회수하지 않고 GPU 내부 후속 연산으로 연결하는 프로토타입을 짤 때
- `graph.shaders()`와 `graph.profile()`로 커널 퓨전·워드 패킹의 실제 WGSL과 GPU 마이크로초를 계측하며 연구할 때

**맞지 않는 경우**

- 일반 웹 API 서버·CLI·로그 수집기에서 CPU 메모리 객체로 JSON을 빠르게 파싱할 때(`simdjson`·`orjson`·`sonic-rs` 적합)
- 10 KB~5 MB 소형 JSON을 1 ms 미만 저지연·저메모리로 처리해야 할 때
- 200 MB를 넘는 초대형 NDJSON을 NVIDIA 데이터센터 GPU에서 Arrow 테이블로 직접 적재할 때(`RAPIDS cuDF` 적합)

### 활용 시나리오

- **Apple Silicon에서 CUDA 없이 범용 GPU 프리픽스 스캔·모노이드 커널을 프로토타이핑하고 프로파일링할 때** [직접 확인]: `pleasant`의 `Monoid` 트레이트와 `graph.shaders()`·`graph.profile()`로 15줄 만에 17.84 GB/s급 패킹 스캔 커널을 생성·계측합니다.
- **50~200 MB 대용량 JSON의 RFC 8259 유효성과 Flat Tape 구조를 GPU 상주 상태로 일괄 검증할 때** [직접 확인]: `Gpu::from_wgpu`에 `adapter.limits()`를 적용해 100 MB를 147.8 ms(checked)에 전수 검증합니다.
- **JSON 파싱 직후 GPU 버퍼에서 특정 키·경로 필터링이나 수치 집계까지 단일 ComputeGraph로 묶고 싶을 때** [아이디어]: `TapeEntry`를 `to_vec()`로 회수하지 않고 후속 `filter`·`reduce` 스트림을 같은 그래프에 이어 붙여 CPU 복사 병목을 제거합니다.

### 설치 전 확인 사항

- [낮음] `Gpu::new()`는 WebGPU 기본 한도(128 MiB)만 요청하므로 `examples/json`은 6.71 MB 초과 JSON에서 컴파일 실패합니다. 대용량 처리에는 `Gpu::from_wgpu`와 `adapter.limits()`가 필요합니다.
- [낮음] `Dynamic` 버퍼 최악 용량 예약 때문에 전체 GPU 메모리가 입력의 약 69.4배(200 MB 입력 시 약 13.98 GB)까지 늘어나고, `Buffer::to_vec()`는 전체 예약 용량을 스테이징 복사합니다.

### 격리 클론, 292건 테스트 및 내장 프로파일러 실행

Apple Silicon(Metal)·Linux(Vulkan)·Windows(DX12)에서 Rust 툴체인만으로 바로 빌드·실행됩니다.

```
git clone --depth 1 https://github.com/friendlymatthew/pleasant.git /tmp/pleasant-lab && cd /tmp/pleasant-lab
cargo test --lib && cargo test --examples && cargo test --doc
cargo run --release --example inspect
cargo run --release --example json -- --bench examples/json/sample.json
```

## 세 줄 요약

- **JSON Huang**(`chunkofcoal.com`)과 오픈소스 Rust 라이브러리 **`pleasant`**(`v0.1.1`, Apache-2.0, 13,851줄)는 CUDA 대신 WebGPU 표준 WGSL(`wgpu 31.0.1`) 위에 이터레이터형 병렬 프리머티브를 올려, 문자열 이스케이프 판별부터 32진 Min-Tree 부모 탐색, RFC 8259 전수 검증까지 **JSON 파싱 전 과정을 Apple Silicon Metal·Vulkan·DX12 GPU에서 병렬 실행**합니다.
- Apple M4 Pro(20코어 Metal 4) 격리 환경에서 **292/292 테스트가 모두 통과**했고, `adapter.limits()`(4 GiB)를 적용해 1 MB~201.43 MB(5,530만 토큰) 실측을 수행한 결과 `pleasant`는 **100 MB에서 136.4 ms resident(739 MB/s) · 147.8 ms checked(681 MB/s)**로 `serde_json::Value`(297.0 ms)·`orjson`(318.6 ms)을 2배 이상 앞섰습니다. 단, 단일 코어 ARM64 NEON 기반 **`simdjson v3.12.3`(DOM 60.3 ms · On-Demand 30.7 ms)에는 여전히 2.3~4.8배 뒤졌으며**, CPU로 Tape를 회수(`host_tape` 272.4 ms)하면 GPU 우위가 대부분 상쇄됐습니다.
- 코드 해부로 **`Gpu::new()` 기본 128 MiB 한계(6.71 MB 초과 실패)**와 **69.4배 GPU 버퍼 증폭(200 MB 입력 시 약 13.98 GB)**을 포착했습니다. 나아가 12바이트 `QuoteTransition` 구조체를 6비트 `u8`(1바이트)로 압축하는 A/B 실험을 직접 실행해 Stage 00 문자열 스캔을 **22.85 ms → 5.70 ms(4.01배, 17.68 GB/s)**로 끌어올리며, 향후 `simdjson`에 근접하기 위한 구체적 최적화 경로를 실증했습니다.

> **주의: 격리 검증 원칙과 측정 범위**
>
> 모든 저장소 클론, `cargo test`(292건), C++ `simdjson v3.12.3`(`-O3 -DNDEBUG -mcpu=native`) 컴파일, Python `orjson 3.13.0`·표준 `json` 계측, 1 MB~200 MB JSON 픽스처 생성, `find_previous_if` 가드 A/B, 그리고 6비트 `u8` 패킹 최적화 A/B 실험은 Fieldbook 저장소 밖 격리 디렉터리(`/tmp/pleasant-research`)에서 수행했습니다. Apple M4 Pro(20코어 GPU, Metal 4, `TIMESTAMP_QUERY` 지원) 환경에서 네이티브 Metal 백엔드로 직접 실행한 1차 실측값이며, 원문 저자가 Apple M5 Pro에서 측정한 `examples/json/benchmark.md` 수치와는 하드웨어·데이터셋 구분을 명확히 표시했습니다.

JSON 파싱은 전통적으로 "앞에서부터 한 바이트씩 읽어야 하는 대표적인 순차 문제"로 꼽혀 왔습니다. `["hello, world", 28]`처럼 쉼표 두 개가 나란히 놓여 있어도 첫 번째 쉼표는 문자열 안의 일반 문자이고 두 번째 쉼표만 배열 원소 구분자이기 때문입니다. 각 바이트에 GPU 스레드 하나씩을 배정해도, 왼쪽에 어떤 따옴표와 역슬래시가 지나갔는지 모르면 스레드가 스스로 상태를 결정할 수 없는 것처럼 보입니다.

2026년 12월 27일 공개된 블로그 연재 **"JSON Huang: an algorithm for parsing JSON on GPUs"**(원문: [chunkofcoal.com/posts/gpu-json](http://chunkofcoal.com/posts/gpu-json/))와 그 기반 오픈소스 Rust 크레이트 **`friendlymatthew/pleasant`**(작성 시점 2026-12-28 기준 `v0.1.1`, 커밋 `5028e3b`, Apache-2.0, 스타 90개·포크 2개)는 Raph Levien이 "겸손하게 병렬적인(humblingly parallel)" 문제라 부른 이 벽을 대수학으로 정면 돌파합니다. 문자열 상태를 3상태 결정적 유한상태머신(FSM)의 전이 함수 합성 **모노이드(Monoid)**로 환원해 배타적 프리픽스 스캔(exclusive prefix scan)으로 풀고, 나아가 블로그 1편이 아직 다루지 않은 나머지 5단계와 **완전한 RFC 8259 검증기까지 `examples/json/`에 이미 통째로 구현**해 두었습니다.

특히 흥미로운 대목은 백엔드 선택입니다. 기존 GPU JSON 파서 연구(`RAPIDS cuDF`, `gpJSON` 등)가 대부분 NVIDIA CUDA에 묶여 macOS나 웹에서 돌려 볼 수 없었던 반면, `pleasant`는 Rust 2024와 `wgpu 31.0.1` 위에서 표준 WGSL 컴퓨트 셰이더를 동적 생성합니다. 덕분에 Apple Silicon Mac의 Metal 4 GPU에서 별도 수정 없이 곧바로 빌드·프로파일링할 수 있습니다. 이번 글에서는 `pleasant` 소스 13,851줄과 생성된 WGSL 1,791줄을 코드 레벨로 해부하고, Apple M4 Pro에서 1 MB 형태별 스위트와 5 MB~200 MB 대용량 스위트를 `simdjson`·`serde_json`·`orjson`·Python `json`과 정면 비교하며, 직접 설계한 6비트 `u8` 패킹 최적화 A/B 실험까지 실측으로 검증했습니다.

## JSON Huang 전체 파이프라인: 블로그 1편 너머 12스테이지 해부

원문 블로그 1편은 전체 6단계 알고리즘의 개요와 1단계(문자열 경계 판별)까지만 설명합니다. 그러나 `friendlymatthew/pleasant` 저장소의 `examples/json/main.rs`(132줄), `strings.rs`(60줄), `token.rs`(475줄), `tape.rs`(12줄), `validate.rs`(419줄)를 열어 보면 **6단계 Flat Tape 생성은 물론 7~8단계 RFC 8259 문법·숫자·이스케이프·UTF-8 검증까지 완성된 12개 GPU 스테이지 파이프라인**이 그대로 들어 있습니다.

*[그림] examples/json/main.rs를 해부해 재구성한 JSON Huang 12스테이지 GPU 파이프라인입니다. 바이트 단위 병렬 스캔에서 동적 토큰 스트림으로 전환한 뒤, 최종 출력 (tape, token\_error, byte\_error)를 단일 ComputeGraph로 컴파일합니다.*

파이프라인은 크게 세 페이즈로 갈라집니다. **Phase A(바이트 단위)**에서는 입력 JSON 바이트마다 GPU 스레드 1개가 붙어 문자열 상태(`Outside`/`Inside`/`Escaped`)를 계산하고, 3바이트 슬라이딩 윈도(`bytes.window::<3>(i, b' ')`)로 토큰 시작·끝 비트마스크를 `unzip`한 뒤 두 번의 스트림 압축(`filter`)으로 유효 토큰의 시작 오프셋(`starts`)과 끝 오프셋(`ends`)만 촘촘히 모읍니다.

**Phase B(토큰 단위)**에서는 스레드 배정 단위가 바이트에서 토큰으로 바뀝니다. 각 토큰의 첫 바이트를 `gather`로 읽어 여는 괄호(`{`, `[`)는 `+1`, 닫는 괄호(`}`, `]`)는 `-1`, 나머지는 `0`으로 바꾼 뒤 `exclusive_prefix_scan(SumI32)`를 돌리면 모든 토큰의 중첩 깊이(`depths`)가 한 번에 나옵니다. 이어 `find_previous_if`가 각 토큰 왼쪽에서 자신보다 깊이가 작은 가장 가까운 괄호(`parents`)를 찾아내고, 마지막으로 `TapeEntry { start, end, depth, parent, kind }`(20바이트 고정 구조체)를 조립합니다. 문자열 언이스케이프나 부동소수점 디코딩은 의도적으로 생략해 원본 바이트 슬라이스를 가리키는 Flat Tape만 남깁니다.

**Phase C(병렬 검증)**는 `examples/json/`에서 가장 코드 비중이 큰 영역입니다. 토큰 단위 문법·리터럴 검증(`token_error`)과 바이트 단위 숫자·이스케이프·UTF-8 검증(`byte_error`)이 모든 위치에서 독립적으로 오류 오프셋(정상이면 `u32::MAX`)을 내고, 이를 `MinU32`로 리덕션해 문서에서 가장 이른 구문 오류 바이트 1개를 반환합니다.

## 유한상태머신 전이 합성, 모노이드, Brent–Kung 프리픽스 스캔 원리

GPU JSON 파싱에서 가장 먼저 넘어야 할 산은 문자열 경계 판별입니다. 단순히 따옴표(`"`)를 `1`, 나머지를 `0`으로 두고 누적합의 홀짝을 보면 `["hello, world", 28]`까지는 맞지만, 이스케이프 따옴표가 들어간 `["6\"", 28]`에서 즉시 무너집니다. 가운데 `\"`의 따옴표까지 카운트해 버려 실제 구분자 쉼표(`,`)가 문자열 내부로 오인되기 때문입니다. 심지어 역슬래시 자체도 `"\\"`처럼 이스케이프될 수 있으므로 앞 바이트 하나만 쳐다봐서는 해결되지 않습니다.

*[그림] 문자열 경계 3상태 FSM과 전이 함수 합성 모노이드 대수입니다. 가능한 입력 상태가 3개뿐이므로 각 스레드가 모든 입력 상태에 대한 출력을 미리 계산(speculation)해 의존성을 끊어 냅니다.*

### 추측 계산(Speculation)과 전이 함수 합성 모노이드

순차 파서라면 `Outside(0)`, `Inside(1)`, `Escaped(2)` 3상태 FSM을 돌리며 바이트를 하나씩 읽으면 끝납니다. 병렬화의 핵심 발상은 **"가능한 입력 상태가 단 3개뿐이라면, 왼쪽 스레드의 결과를 기다리는 대신 3가지 입력 상태 각각에 대한 출력 상태 3개를 전부 계산해 두자"**는 것입니다. 즉 각 바이트 `b`를 상태 전이 함수 $f\_b : S \to S$로 매핑합니다. JSON 문자열 FSM은 따옴표(`"`), 역슬래시(`\`), 그 외 바이트 3부류만 구분하므로 전이 함수도 단 3개뿐입니다.

이제 바이트 구간을 합치는 연산은 **함수 합성($\circ$)**이 됩니다. 예컨대 `\"` 두 바이트의 합성 함수 $h = \text{quote} \circ \text{backslash}$는 `Outside → Inside`, `Inside → Inside`, `Escaped → Outside`를 담은 3-원소 룩업 테이블 1개로 닫힙니다(Closure). 바이트가 1개든 1억 개든 합성 결과는 여전히 3개 숫자짜리 테이블입니다. 그리고 함수 합성은 **교환법칙은 성립하지 않지만 결합법칙($(h \circ g) \circ f = h \circ (g \circ f)$)이 항상 성립**하고, 빈 구간의 항등원 $\mathrm{id}(s) = s$가 존재하므로 정확한 **모노이드(Monoid)**를 이룹니다.

결합법칙이 보장되면 왼쪽부터 차례로 합칠 필요가 사라집니다. 입력 순서만 보존한 채 임의의 이진 트리 형태로 묶어 병렬 합성하는 **Brent–Kung 배타적 프리픽스 스캔**을 적용할 수 있습니다. 작업량은 $O(n)$으로 순차 스캔과 같고(work-efficient), 병렬 깊이는 $O(\log n)$으로 줄어듭니다.

*[그림] ["6\"", 28]의 Brent–Kung 배타적 프리픽스 스캔 트레이스입니다. 인덱스 3의 역슬래시(\)와 인덱스 4의 이스케이프 따옴표(")가 서로 다른 서브트리에 갈라져 있어도, f[4..5] = (O→O, I→I, E→O)가 E 입력을 보존해 다운스윕에서 정확히 복원됩니다.*

위 그림에서 가장 아름다운 지점은 업스윕 `stride=1`의 경계입니다. 인덱스 2~3(`6\`)과 인덱스 4~5(`""`)가 서로 다른 서브트리로 쪼개졌는데도, `f[4..5]`는 앞쪽에 역슬래시가 있었는지 모르는 상태에서 `O→O, I→I, E→O` 세 경로를 모두 계산해 둡니다. 이후 다운스윕에서 왼쪽 누적 전이 `f[0..3] = (O→E, I→O, E→O)`가 도착하는 순간, 인덱스 4는 `p₄(O) = E`(이스케이프된 따옴표), 인덱스 5는 `p₅(O) = I`(실제 닫는 따옴표), 인덱스 6은 `p₆(O) = O`(실제 배열 구분자 쉼표)로 정확히 확정됩니다. 문서가 항상 문자열 밖(`Outside`)에서 시작하므로 최종 `.map(|prefix| prefix.from_outside)` 한 줄이면 모든 바이트의 직전 상태가 복원됩니다.

## pleasant 컴파일러 해부: Rust Iterator에서 WGSL 퓨전·패킹까지

알고리즘을 논문에서 GPU 코드로 옮길 때 개발자를 가로막는 것은 대수학이 아니라 보일러플레이트입니다. 워크그룹 공유 메모리, 배리어 동기화, 256원소 초과 시 다단계 블록 총합 재귀 스캔, `wgpu` 바인드 그룹·스테이징 버퍼 관리까지 직접 짜야 합니다. `pleasant`(`src/` 12,283줄 + `pleasant-derive/` 127줄)는 이 전 과정을 **Rust 이터레이터 스타일의 지연 스트림(`Stream<O, L>`)과 심볼릭 `Expr<T>` 컴파일러** 뒤로 숨겼습니다.

*[그림] pleasant v0.1.1의 4계층 컴파일러 구조와 examples/json의 실제 생성 WGSL 14셰이더(1,791줄) 분포입니다. map(quote\_transition)이 local prefix scan 셰이더 내부로 직접 퓨전됩니다.*

실제로 `["6\"", 28]` 입력으로 `string_state` 파이프라인의 생성 WGSL을 덤프해 보면, `pleasant`가 어떤 최적화를 수행하는지 한눈에 드러납니다.

```
// pleasant가 자동 생성한 Stage 00 local prefix scan WGSL (핵심 발췌)
struct Record_u32_u32_u32 { f0: u32, f1: u32, f2: u32 }
const WIDTH = 256u;
var<workgroup> scratch: array<Record_u32_u32_u32, WIDTH>;

fn transform(arg0: u32) -> Record_u32_u32_u32 {
    let v2 = arg0 == 34u;                       // b'"'
    let v4 = arg0 == 92u;                       // b'\\'
    let v7 = select(0u, 1u, v2);                // from_outside
    let v10 = select(1u, 2u, v4);
    let v12 = select(v10, 0u, v2);              // from_inside
    return Record_u32_u32_u32(v7, v12, 1u);     // from_escaped = INSIDE(1)
}
...
if i < count {
    // u8 입력 버퍼는 32비트 워드에 4바이트 패킹 → extractBits로 언패킹 후 transform 퓨전
    value = transform(extractBits(input[i / 4u], (i % 4u) * 8u, 8u));
}
scratch[lane] = value;
workgroupBarrier();
for (var stride = 1u; stride < WIDTH; stride *= 2u) { /* Brent-Kung Up-Sweep */ }
for (var stride = WIDTH / 4u; stride > 0u; stride /= 2u) { /* Brent-Kung Down-Sweep */ }
```

소스 코드를 뜯어보며 확인한 `pleasant` 컴파일러의 핵심 설계 특징은 네 가지입니다.

1. **연산자 퓨전(Kernel Fusion)과 DAG 분기 공유:** `.map(quote_transition).exclusive_prefix_scan(...)`은 중간 버퍼를 만들지 않고 `transform()`을 스캔 커널 로드 지점에 인라이닝합니다. 또한 `string_state`와 `start_flags`처럼 여러 하류 연산(토큰화·검증)이 참조하는 스트림은 `ComputeGraph` DAG에서 한 번만 계산해 공유합니다.
2. **WGSL 32비트 워드 자동 패킹(`src/wgsl/storage.rs`):** WGSL 스토리지 버퍼에는 네이티브 `u8`·`u16`·호스트 공유 `bool`이 없습니다. `pleasant`는 `bool` 32개, `u8` 4개, `u16` 2개를 32비트 워드 하나에 자동 패킹하고 `extractBits`로 꺼내 씁니다. 특히 패킹 타입의 프리픽스 스캔(`src/wgsl/prefix_scan.rs`)은 스레드 1개가 1워드(`u8` 4바이트)를 로컬 루프로 먼저 스캔한 뒤 워드 합계만 공유 메모리 트리에 올리므로 배리어 횟수와 메모리 대역폭을 크게 아낍니다. 이 기능은 뒤에서 볼 6비트 `u8` 최적화 A/B 실험에서 결정적 역할을 합니다.
3. **`Fixed` 대 `Dynamic` 팬텀 타입 안전성:** `filter`처럼 GPU 실행 전에는 결과 길이를 모르는 버퍼를 `Buffer<T, Dynamic>`으로 구분해, `.len()`이나 `.copy_from_slice()` 호출을 컴파일 타임에 차단합니다(`doctest` 내 28건의 `compile-fail` 테스트로 검증).
4. **다단계 256-와이드 브렌트-쿵 스캔의 구조적 한계:** 현재 `prefix_scan.rs`는 단일 패스 decoupled look-back(Merrill & Garland, CUB/Raph Levien 방식) 대신 256원소 블록 스캔 → `totals` 재귀 스캔 → `emit_propagate` 다단계 패스를 씁니다. 100 MB 입력에서는 스캔 하나당 **7개 디스패치**(로컬 → 1차 totals → 2차 totals → 3차 totals → 3단 전파)가 필요해, 전체 그래프가 **55개 디스패치**로 늘어나는 원인이 됩니다.

### 32진 Min-Tree 부모 탐색(`find_previous_if`)과 `depth ≤ 1` 가드

JSON의 중첩 구조(각 토큰을 감싸는 가장 가까운 여는 `{` 또는 `[` 찾기)는 스택 기반 순차 파서에서는 `stack.last()` 한 줄이지만, GPU에서는 스택을 쓸 수 없습니다. `pleasant`는 `src/find_previous.rs`(501줄)와 `src/wgsl/find_previous.rs`(218줄)에서 **32진 최솟값 요약 트리(`WIDTH = 32`, 최대 `LEVELS = 7` → $32^7 \approx 343$억 원소 커버)**로 이 문제를 풉니다.

*[그림] 32진 Min-Tree(MinI32)의 부모 탐색 경로와 depth > 1 가드 유무 A/B 실측 결과입니다. dense\_1mb에서 Stage 04 GPU 시간이 3,782 μs에서 231 μs로 93.9% 줄었습니다.*

각 스레드는 현재 토큰 `i`의 깊이 `d`보다 작은 값이 나올 때까지 32개 단위 요약 블록을 왼쪽으로 건너뛰며 트리를 올라간 뒤, 처음 조건(`min < d`)을 만족하는 블록을 만나면 최우측 자식부터 아래로 내려가 정확한 부모 인덱스를 $O(\log\_{32} n)$ 단계에 찾습니다. 그런데 `[0,0,0,...,0]` 같은 평탄 배열(`dense`)에서는 104만 개 토큰이 전부 `depth = 1`이라, 가드가 없으면 모든 스레드가 4~5단계 트리를 타고 올라가 인덱스 0으로 몰리는 최악의 메모리 경합이 발생합니다. `examples/json/main.rs`는 유효한 단일 루트 JSON에서 `depth == 1`의 부모는 언제나 `0`이라는 불변식을 이용해 `find_previous_if(MinI32, |d| d.gt(1), ...)` 가드를 추가했고, 아래 실측에서 그 효과가 극적으로 재현됐습니다.

## Apple M4 Pro 격리 빌드, 292/292 테스트 및 wgpu 버퍼 한계 실측

격리 디렉터리(`/tmp/pleasant-research/pleasant`)에서 `rustc 1.97.1`로 라이브러리 테스트·JSON 예제 테스트·문서 테스트를 전수 실행한 결과, **292건 중 단 한 건의 실패도 없이 Apple M4 Pro Metal 4 GPU에서 3.8초 만에 통과**했습니다. `examples/json`의 18개 테스트에는 워크그룹 경계를 넘는 이스케이프 따옴표, 무작위 바이트 변이 검증, UTF-16 서로게이트 쌍, UTF-8 오버롱 시퀀스가 모두 포함돼 있으며 `serde_json`과 100% 일치했습니다.

*[그림] Apple M4 Pro 격리 환경의 코드 규모 집계(총 13,851 Rust LOC), 292/292 테스트 통과, 그리고 Gpu::new() 6.71 MB 기본 한계와 adapter.limits() 214.7 MB 한계 프로브 실측 결과입니다.*

### 코드에서 발견한 숨은 제약: `Gpu::new()`의 6.71 MB 단일 버퍼 천장

대용량 JSON 테스트를 준비하며 `src/gpu.rs`와 `src/buffer.rs`를 읽는 과정에서 중요한 실무 제약을 발견했습니다. `Gpu::new()`는 `wgpu::DeviceDescriptor::default()`를 그대로 넘기므로, 실제 Metal 어댑터가 **4 GiB(`4,294,967,292` B)** 스토리지 바인딩을 지원함에도 WebGPU 보수 기본값인 **128 MiB(`134,217,728` B)**로 장치를 엽니다. 그런데 `TapeEntry`는 20바이트(`5 × u32`)이고 동적 스트림(`Dynamic`) 출력 버퍼는 최악의 토큰 수인 입력 바이트 길이 `N`만큼 미리 할당됩니다.

*실행 결과*

```
$ ./pleasant-bench-suite probe-limits
ADAPTER name="Apple M4 Pro" backend=Metal device_type=IntegratedGpu
  default_max_storage = 134,217,728 (128 MiB)
  adapter_max_storage = 4,294,967,292 (4 GiB - 4 B)
  timestamp_query     = true

default_gpu  5MB -> OK
default_gpu  6MB -> OK
default_gpu  7MB -> ERR: Condition failed: `size <= limit` (140,000,000 > 134,217,728)
max_limits 200MB -> OK (55,299,481 tokens, 278.193 ms resident)
max_limits 220MB -> ERR: Condition failed: `size <= limit` (4,400,000,000 > 4,294,967,292)
```

실측이 수학 계산과 1바이트 오차 없이 일치했습니다. 기본 `Gpu::new()`로는 `134,217,728 / 20 = 6,710,886`바이트(**약 6.71 MB**)가 넘어가는 순간 컴파일 단계에서 실패합니다. 다행히 `pleasant`는 공개 API `Gpu::from_wgpu(device, queue)`를 제공하므로, `adapter.limits()`로 장치를 열어 넘기면 단일 버퍼 한도가 **`4,294,967,292 / 20 = 214.7 MB`**까지 확장돼 201.43 MB JSON까지 무리 없이 파싱·검증할 수 있었습니다.

## 실측 벤치마크 ①: 1 MB 4대 JSON 형태별 비교 & 가드 A/B 검증

먼저 원문 저장소(`examples/json/benchmark.md`)가 Apple M5 Pro에서 실험했던 4가지 JSON 형태—실전 API 객체 배열(`mixed_1mb`), 509바이트 긴 문자열 2,048개(`sparse_1mb`), 0이 524,288개 나열된 평탄 배열(`dense_1mb`), 그리고 `dense`를 배열 한 겹으로 더 감싼 대조군(`nested_1mb`)—을 Apple M4 Pro에서 5회 워밍업·15회 중앙값으로 실측 비교했습니다. 비교군에는 `simdjson v3.12.3`(DOM & On-Demand), `serde_json 1.0.157`(`Value` DOM & 무할당 `IgnoredAny` 검증기), `orjson 3.13.0`, Python 표준 `json.loads`를 모두 포함했습니다.

*[그림] 1 MB 4대 JSON 형태별 지연시간 실측(중앙값)과 find\_previous\_if 가드 A/B 대조입니다. 토큰 밀도가 100%인 dense와 극소인 sparse에서 GPU와 CPU의 승패가 정반대로 갈립니다.*

형태별 실측은 GPU 파싱의 성격을 적나라하게 보여 줍니다.

- **`dense_1mb`(1,048,577토큰) — GPU가 `simdjson DOM`을 역전한 유일한 구간:** 바이트 하나당 토큰 하나가 쏟아지는 극한 밀도에서 CPU 분기·테이프 쓰기가 포화되며 `simdjson DOM`이 **2.548 ms**(411 MB/s)까지 떨어졌습니다. 반면 `pleasant`는 가드 적용 상태에서 **resident 1.650 ms(636 MB/s) · checked 1.967 ms(533 MB/s)**로 `simdjson DOM`을 23~35% 앞질렀고 `serde_json::Value`(3.473 ms)의 절반 시간으로 끝냈습니다.
- **`find_previous_if` 가드 A/B 재현:** 가드를 끈 `find_previous`와 직접 A/B 비교하자 `dense_1mb` resident가 **5.141 ms → 1.650 ms(-67.9%)**, `mixed_1mb` resident가 **2.070 ms → 1.694 ms(-18.2%)**로 단축됐습니다(원문 M5 Pro의 -63.5%·-31.9%와 동일한 경향). 반면 모든 원소가 `depth=2`인 대조군 `nested_1mb`는 5.111 ms → 5.085 ms(-0.5%)로 거의 변하지 않아, 단축 효과가 정확히 `depth ≤ 1` 스킵에서 비롯됨을 증명했습니다.
- **`sparse_1mb`(4,097토큰) — CPU SIMD의 압도적 승리:** 1 MB 파일에 토큰이 4천 개뿐이면 `simdjson On-Demand`(**0.107 ms, 9.77 GB/s**)와 `serde_json::IgnoredAny`(**0.071 ms**)가 긴 문자열을 초고속으로 건너뛰는 반면, `pleasant`는 42개 컴퓨트 디스패치 제출·동기화 고정비 때문에 **1.359 ms**가 걸려 12~19배 느렸습니다.

## 실측 벤치마크 ②: 5 MB → 200 MB 대용량 스케일링 (simdjson · serde\_json · orjson 대조)

GPU의 진짜 무대는 소형 1 MB 문서가 아니라 수십~수백 MB 대용량 JSON입니다. `adapter.limits()`(4 GiB)를 활성화해 실전 구조화 JSON(이스케이프 따옴표 `\"`·역슬래시 `\\`·부동소수점·중첩 객체·배열·불리언·`null` 포함)을 **5.04 MB → 20.14 MB → 50.36 MB → 100.71 MB → 201.43 MB(5,530만 토큰)**까지 키우며 처리량과 지연시간을 실측했습니다.

*[그림] 5 MB~200 MB 대용량 JSON 스케일링 실측입니다. 빨간 점선은 Gpu::new() 기본 상한(6.71 MB), 오른쪽 검은 점선은 Apple M4 Pro Metal 4 GiB 단일 버퍼 상한(214.7 MB)입니다.*

5단계 스케일링 결과에서 네 가지 냉정한 사실이 드러납니다.

1. **흔들림 없는 선형 확장(724~739 MB/s):** 5 MB에서 200 MB로 입력이 40배 커져도 `pleasant`의 GPU resident 처리량은 **699 → 697 → 723 → 739 → 724 MB/s**로 거의 평탄하게 유지됐습니다. 컴파일·버퍼 준비 시간도 5 MB 6.8 ms, 100 MB 17.1 ms, 200 MB 27.5 ms로 짧고, 한 번 컴파일한 그래프는 `copy_from_slice`로 재사용할 수 있습니다.
2. **`serde_json::Value`와 `orjson` 대비 2배 이상 우세:** 100.71 MB 기준 `pleasant checked`(업로드+파싱+RFC 8259 전수 검증+오류 회수)는 **147.8 ms(681 MB/s)**로, Rust `serde_json::Value`(**297.0 ms, 2.01배**), Python `orjson 3.13`(**318.6 ms, 2.16배**), Python 표준 `json`(**629.3 ms, 4.26배**)을 여유 있게 따돌렸습니다. 201.43 MB에서도 `checked` **309.2 ms** 대 `orjson` 524.3 ms·`serde_json::Value` 583.0 ms로 격차가 유지됐습니다.
3. **단, `simdjson`과 무할당 CPU 검증기에는 아직 열세:** `simdjson v3.12.3`은 Apple M4 Pro 단일 CPU 코어(ARM64 NEON)만으로 100.71 MB를 **DOM 60.26 ms(1,671 MB/s) · On-Demand 30.66 ms(3,285 MB/s)**에 주파했습니다. 심지어 순수 스칼라 Rust 무할당 검증기인 `serde_json::IgnoredAny`(**118.49 ms, 850 MB/s**)도 `pleasant resident`(136.35 ms)보다 13% 빨랐습니다. 즉 "현재 버전의 `pleasant` JSON 파서가 `simdjson`을 이긴다"는 주장은 성립하지 않으며, 원문 저자 역시 에디터 노트에서 아직 로컬 최적화 진행 중임을 솔직히 밝혔습니다.
4. **`host_tape` 회수 비용이 성패를 가른다:** `pleasant`가 만든 `TapeEntry`를 `to_vec()`로 CPU 메모리에 복사하면 100.71 MB 기준 **147.8 ms(checked) → 272.4 ms(host\_tape)**로 시간이 84% 급증합니다. Apple Silicon은 통합 메모리(Unified Memory)를 쓰지만 `wgpu`의 안전한 `Buffer::to_vec()`가 동적 버퍼의 **전체 예약 용량(100 MB × 20 B = 2.01 GB)**을 스테이징 버퍼로 복사한 뒤 유효 길이(27.6M × 20 B = 553 MB)만 잘라 내기 때문입니다. GPU 파싱은 파싱 결과(Tape)를 CPU로 끌어올리지 않고 **GPU 안에서 필터링·집계·벡터 연산까지 이어 갈 때** 비로소 실질적 이득이 생깁니다.

## 병목 해부: `graph.profile()` 타임스탬프와 69.4배 VRAM 증폭

왜 20코어 Metal 4 GPU(메모리 대역폭 수백 GB/s급)를 쓰고도 현재 `pleasant` JSON 파서가 739 MB/s에 머무는 것일까요? `graph.profile()`이 출력한 100.71 MB(55 디스패치) 하드웨어 `TIMESTAMP_QUERY` 프로파일과 중간 버퍼 할당량을 나란히 놓으면 병목의 정체가 숫자로 드러납니다.

*[그림] 100.71 MB 기준 12개 스테이지 GPU 타임스탬프 프로파일과 최악 용량 기준 GPU 버퍼 메모리 증폭 해부입니다. 검증 5개 스테이지가 전체 GPU 시간의 40.8%(77.2 ms)를 차지합니다.*

프로파일을 뜯어보면 세 가지 구조적 병목이 또렷합니다.

- **① 최악 용량 예약에 따른 69.4배 메모리 증폭:** `starts`·`ends`·`depths`·`parents`·`tape`가 모두 동적 길이(`Dynamic`) 스트림이라 컴파일 시점에 입력 바이트 길이 `N` 전체를 예약합니다. 그 결과 `TapeEntry`(20 B) + `QuoteTransition`(12.1 B) + `filter` 2종(16 B) + `depths/parents`(8.1 B) + 검증 스캔 3종(12 B) + 입력/마스크(1.25 B)를 합쳐 **입력 크기의 약 69.4배**에 이르는 GPU 버퍼가 잡힙니다. 100 MB JSON에 약 7 GB, 200 MB JSON에 약 14 GB의 통합 메모리가 필요해 16~24 GB 노트북에서는 200 MB 이상 단일 버퍼 처리가 현실적으로 벅찹니다.
- **② 검증 패스의 중복 스캔(77.2 ms · 40.8%):** `Stage 08 token_starts`(19.22 ms, 7디스패치)와 `Stage 09 markers`(18.05 ms, 7디스패치)가 같은 입력 바이트를 대상으로 별도의 `MaxU32` 프리픽스 스캔을 두 번 돌립니다. 원문 `benchmark.md`에서도 짚었듯 두 바이트 스캔을 하나의 튜플 모노이드로 퓨전하면 스캔 패스를 절반으로 줄일 수 있습니다.
- **③ 12바이트 `QuoteTransition`의 대역폭 낭비(22.94 ms):** Stage 00은 불과 3개 상태의 전이표인데 `u32` 3개짜리 12바이트 구조체를 씁니다. 100 MB JSON을 스캔할 때 1.21 GB를 읽고 쓰는 셈입니다.

## 직접 검증한 최적화 A/B: 6비트 `u8` 패킹으로 Stage 00 4.05배(17.84 GB/s) 가속

병목 ③을 이론으로만 넘기지 않고 Apple M4 Pro에서 직접 A/B 실험으로 증명해 보았습니다. 3가지 상태(`0`, `1`, `2`)는 각각 2비트면 표현되므로, 전이 함수 $f : S \to S$ 전체는 **단 6비트**(`from_outside | (from_inside << 2) | (from_escaped << 4)`)에 들어갑니다. 즉 12바이트 구조체를 4바이트 `u32` 하나, 더 나아가 **1바이트 `u8`** 하나로 줄일 수 있습니다.

```
// 6비트 u8 인코딩: id=36(0b100100), quote=17(0b010001), slash=24(0b011000), other=20(0b010100)
fn qt_packed_u8(byte: Expr<'_, u8>) -> Expr<'_, u8> {
    byte.eq(b'"').select(17u8, byte.eq(b'\\').select(24u8, 20u8))
}
impl Monoid for ComposeU8 {
    type Element = u8;
    fn identity(&self) -> u8 { 36u8 }
    fn combine<'a>(&self, e: Expr<'a, u8>, l: Expr<'a, u8>) -> Expr<'a, u8> {
        let (eu, lu) = (e.cast::<u32>(), l.cast::<u32>());
        let r0 = (lu >> ((eu & 3u32) * 2u32)) & 3u32;
        let r1 = (lu >> (((eu >> 2u32) & 3u32) * 2u32)) & 3u32;
        let r2 = (lu >> (((eu >> 4u32) & 3u32) * 2u32)) & 3u32;
        (r0 | (r1 << 2u32) | (r2 << 4u32)).cast::<u8>()
    }
}
```

`u8`로 바꾸면 단순히 메모리만 12배 줄어드는 것이 아닙니다. 앞서 `src/wgsl/prefix_scan.rs`에서 확인한 `pleasant`의 **자동 워드 패킹(4 lanes/word)**이 발동해, 스레드 1개가 4바이트를 레지스터 안에서 먼저 스캔하고 워드 합계만 공유 메모리 트리에 올립니다. 동일 입력(`scale_50mb.json`, `scale_100mb.json`)에서 3가지 표현을 직접 겨뤄 본 결과는 압도적이었습니다.

*[그림] 6비트 u8 패킹 A/B 실험 결과입니다. 이스케이프 따옴표·이중 역슬래시 테스트 문자열에서 비트 단위 100% 동일 출력을 확인한 뒤, 50 MB·100 MB에서 4.01~4.05배 가속과 17.84 GB/s 처리량을 실측했습니다.*

단 15줄의 비트 연산 교체만으로 Stage 00의 GPU 처리량이 **4.41 GB/s → 17.84 GB/s(4.05배)**로 뛰었고, Stage 00 메모리 점유도 1.21 GB에서 100.7 MB로 12분의 1로 줄었습니다. `simdjson`의 전체 파싱 속도(1.7~3.6 GB/s)를 감안하면, Apple M4 Pro GPU의 메모리 대역폭 잠재력 자체는 CPU 단일 코어를 훌쩍 넘고 있음을 실증한 셈입니다. 현재 전체 파이프라인이 느린 이유는 GPU 하드웨어나 WebGPU 오버헤드 때문이 아니라, **(1) 비패킹 12 B/20 B 구조체, (2) 7디스패치 다단계 스캔 대신 단일 패스 decoupled look-back 미적용, (3) `token_starts`·`markers` 스캔 미병합**에 있습니다.

## 단순 토크나이저를 넘어서: GPU 병렬 RFC 8259 전수 검증 해부

많은 교육용 GPU 파서 데모가 "따옴표와 괄호만 뽑고 검증은 생략"하는 것과 달리, `examples/json/validate.rs`(419줄 → 생성 WGSL 822줄)는 RFC 8259 전체 규격을 단 하나의 순차 루프도 없이 병렬화했습니다. 실전 데이터 파이프라인에서 이 파서가 `serde_json`과 동일한 유효성 판정을 내릴 수 있었던 비결은 네 가지 병렬 트릭에 있습니다.

*[그림] validate.rs가 분기 없는 select와 MaxU32·MinU32 프리머티브만으로 RFC 8259 전 규격을 GPU에서 병렬 검증하는 구조입니다.*

- **3-토큰 문맥 창 + 부모 1회 조회(`token_error`):** 각 토큰 `i`는 `[previous, current, next]` 3개 엔트리와 `entries[current.parent]`만 읽고 모든 문법 전이를 검사합니다. `}`의 부모가 `{`인지, 객체 안에서 `{`나 `,` 뒤에 오는 문자열 키 다음이 반드시 `:`인지, 그리고 루트 값(`depth==0` 스칼라 또는 `depth==1` 닫는 괄호) 뒤에 쓰레기 토큰이 없는지 한 패스에 끝냅니다.
- **비숫자 `MaxU32` 마커 스캔으로 임의 길이 숫자 검증:** JSON 숫자(`-12.34e+5`)는 길이가 가변적이라 `1.2.3`이나 `1e2.0`처럼 소수점이 두 번 나오거나 지수부 뒤에 소수점이 오는 오류를 고정 윈도로 잡을 수 없습니다. `main.rs`는 숫자가 아닌 바이트의 인덱스를 `exclusive_prefix_scan(MaxU32)`로 전파한 `markers` 배열을 만듭니다. 그러면 각 바이트 `i`는 자신의 토큰 시작 `start`와 직전 비숫자 위치 `marker`만 비교해 현재 정수부(`marker <= start`)인지, 소수부(`bytes[marker] == b'.'`)인지, 지수부인지를 $O(1)$에 판별합니다.
- **`i ± 6` 대칭 UTF-16 서로게이트 쌍 검사:** 문자열 안의 상위 서로게이트(`\uD800..\uDBFF`)는 반드시 6바이트 뒤(`i + 6`)에 하위 서로게이트(`\uDC00..\uDFFF`)가 따라와야 하며, 그 반대로 고아 하위 서로게이트는 `i - 6`에 상위 서로게이트가 있어야 합니다. 이때 `states.get(j) == ESCAPED`를 함께 확인해 `\\uD800`처럼 역슬래시가 이미 이스케이프된 가짜 시퀀스를 정확히 걸러 냅니다.
- **4바이트 슬라이딩 윈도 UTF-8 검증:** UTF-8은 한 문자가 최대 4바이트이므로, 각 스레드 `i`가 `i-1`, `i-2`, `i-3`만 들여다보면 자신이 연속 바이트(`0x80..0xBF`)여야 하는지, 선행 바이트라면 오버롱(`0xE0` 뒤 `<0xA0`, `0xF0` 뒤 `<0x90`)·서로게이트(`0xED` 뒤 `≥0xA0`)·`U+10FFFF` 초과(`0xF4` 뒤 `≥0x90`)가 아닌지를 100% 분기 없이 검증합니다.

## JSON 파서 생태계 6종 정밀 비교와 도입 판단

실무 관점에서 `pleasant`(JSON Huang)를 기존 CPU SIMD 파서 및 CUDA 전용 GPU 파서와 나란히 세워 보면, 각 도구의 경계가 명확해집니다.

*[그림] JSON 파서 생태계 6종 정밀 비교표와 워크로드별 선택 기준입니다. GPU 파싱은 CPU 회수(host\_tape) 없는 GPU 상주 분석 파이프라인에서 진가를 발휘합니다.*

### 확인한 핵심 강점

- **CUDA 종속 없는 이식형 GPU 병렬 알고리즘 플랫폼:** 표준 WGSL과 `wgpu 31`을 채택해 Apple Silicon Metal 4, Linux Vulkan, Windows DX12, 브라우저 WebGPU에서 동일한 Rust 코드가 그대로 돕니다. `examples/balanced_parentheses.rs`(93줄)나 `examples/json/`처럼 복잡한 병렬 알고리즘을 수십 줄 이터레이터 체인으로 표현할 수 있습니다.
- **연산자 퓨전·자동 워드 패킹·내장 프로파일러의 높은 완성도:** `v0.1.1` 초기 릴리스임에도 `naga` WGSL 검증, 28건의 `compile-fail` 타입 테스트, `bool`/`u8`/`u16` 자동 워드 패킹, `graph.shaders()` 셰이더 덤프, `graph.profile()` 스테이지별 하드웨어 타임스탬프까지 개발자 경험이 매우 탄탄합니다.
- **`serde_json::Value`·`orjson` 대비 2배 빠른 50~200 MB 대용량 검증·테이프 생성:** `adapter.limits()`를 열면 50~200 MB JSON을 651~739 MB/s로 선형 처리하며, 6비트 `u8` 패킹 실험에서 입증했듯 커널·데이터 레이아웃 최적화 여력이 4배 이상 남아 있습니다.

### 아쉬운 점과 도입 전 주의할 한계

- **일반 CPU 백엔드에서는 `simdjson`이 여전히 2.3~4.8배 빠름:** 100 MB 실측에서 `simdjson` 단일 코어가 DOM 60.3 ms(1,671 MB/s)·On-Demand 30.7 ms(3,285 MB/s)로 `pleasant`(136.4~147.8 ms)를 압도했습니다. CPU 메모리로 결과를 돌려받는 `host_tape`(272.4 ms)까지 포함하면 격차는 4.5~8.9배로 벌어집니다.
- **`Gpu::new()` 6.71 MB 한계와 69.4배 VRAM 증폭:** 기본 128 MiB 제한 때문에 7 MB 이상 JSON에서 바로 실패하며, `adapter.limits()`(4 GiB)를 열더라도 단일 버퍼 상한이 214.7 MB이고 200 MB 입력 시 약 13.98 GB의 GPU 버퍼를 예약합니다. 프로덕션 대용량 처리에는 청크(chunk) 단위 스트리밍 분할이나 버퍼 풀 재사용이 필수입니다.
- **문자열 언이스케이프·숫자 파싱·쿼리 API 미포함:** `examples/json`은 예제 크레이트 수준의 Flat Tape + RFC 8259 검증기이며, 실제 문자열 디코딩이나 JSONPath/컬럼 투영 API는 사용자가 `TapeEntry` 위에 추가로 작성해야 합니다.

## 종합 판단: 누구에게 맞고, 무엇부터 실행해 볼 것인가

JSON Huang과 `pleasant`의 진짜 가치는 "당장 백엔드의 `simdjson`이나 `orjson`을 교체하는 드롭인 파서"에 있지 않습니다. **① CUDA 없이 Apple Silicon·Vulkan·WebGPU에서 모노이드 프리픽스 스캔, 스트림 압축, 32진 요약 트리 같은 고난도 GPU 병렬 알고리즘을 Rust 이터레이터 문법으로 설계·검증하려는 시스템 엔지니어**, **② 원시 로그·JSON 데이터를 GPU에 적재한 뒤 CPU로 되돌리지 않고 GPU 내부에서 필터·집계·시각화·추론 전처리까지 끝내는 파이프라인 연구자**에게 `pleasant`는 지금 당장 뜯어볼 만한 최상급 레퍼런스입니다.

반대로 API 서버, CLI 도구, 일반 Python/Rust 데이터 파이프라인처럼 파싱 결과를 CPU 객체로 소비하거나 10 KB~5 MB 소형 JSON을 낮은 지연시간과 적은 메모리로 처리해야 한다면 `simdjson`, `sonic-rs`, `orjson`, `serde_json`을 쓰는 편이 합리적입니다. 직접 체험해 보려면 아래 네 줄로 292건 테스트와 셰이더 퓨전·프로파일러 출력을 곧바로 확인할 수 있습니다.

```
git clone --depth 1 https://github.com/friendlymatthew/pleasant.git /tmp/pleasant-lab && cd /tmp/pleasant-lab
cargo test --lib && cargo test --examples && cargo test --doc
cargo run --release --example inspect
cargo run --release --example json -- --bench examples/json/sample.json
```

## 부록: Apple M4 Pro 격리 실행 환경, 실측 원본 수치 및 재현 명령

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (Darwin 27.3.0, Apple M4 Pro, 20-Core GPU, Metal 4, `TIMESTAMP_QUERY=true`), `rustc 1.97.1` / `cargo 1.97.1`, Apple Clang (`-O3 -DNDEBUG -mcpu=native -std=c++17`), Python 3.12 (`orjson 3.13.0`) |
| 대상 저장소·원문 | `friendlymatthew/pleasant` `v0.1.1` (커밋 `5028e3b`, Apache-2.0, Rust edition 2024, `wgpu 31.0.1`, 2026-12-28 기준 GitHub 스타 90 · 포크 2 · 오픈 이슈 0) · 원문 `http://chunkofcoal.com/posts/gpu-json/` (2026-12-27) |
| 코드 규모 (비중복 Rust) | 총 13,851줄 — `src/` 12,283줄 (`stream·expr·ir·compiled` 5,340L, `buffer·layout·gpu·profile` 2,687L, `wgsl/*` 2,153L, `scan·reduce·find_prev` 2,103L) + `pleasant-derive` 127L + `examples/json/*.rs` 1,227L + 기타 예제 214L |
| 테스트 & 버퍼 한도 | 292/292 PASS (`lib` 215/215 0.99s, `examples/json` 18/18 1.06s, `doc` 31 + 28 compile-fail 1.75s) · `Gpu::new()` 기본 storage 128 MiB → 6 MB OK / 7 MB 실패(6.71 MB 상한) · `adapter.limits()` 4 GiB → 201.43 MB OK / 220 MB 실패(214.7 MB 상한) |
| 1 MB 형태별 실측 (ms) | `mixed`(1.06 MB, 290K tok): simdjson OD 0.317 / DOM 0.615, serde Ign 1.244 / Val 3.057, orjson 2.145, pleasant res 1.694 (unguarded 2.070) / chk 1.969 / host 3.042 · `sparse`(4.1K tok): serde Ign 0.071, simdjson OD 0.107 / DOM 0.144, pleasant res 1.359 · `dense`(1.05M tok): simdjson OD 1.072 / DOM 2.548, pleasant res 1.650 (unguarded 5.141, -67.9%) / chk 1.967 · `nested`(depth=2 대조군): pleasant res 5.085 (unguarded 5.111) |
| 5~200 MB 스케일링 (ms) | 5.04 MB: OD 1.40 / DOM 2.94 / Ign 5.95 / res 7.21 / chk 7.82 / orjson 11.00 / host 13.46 / Val 14.84 · 20.14 MB: OD 6.08 / DOM 11.94 / Ign 23.71 / res 28.90 / chk 31.10 / orjson 49.28 / host 52.13 / Val 57.61 · 50.36 MB: OD 14.00 / DOM 29.56 / Ign 59.85 / res 69.63 / chk 74.79 / orjson 138.35 / host 143.99 / Val 148.65 · 100.71 MB: OD 30.66 / DOM 60.26 / Ign 118.49 / res 136.35 / chk 147.79 / host 272.36 / Val 297.03 / orjson 318.59 / Py 629.34 · 201.43 MB: OD 88.32 / DOM 144.60 / Ign 248.80 / res 278.19 / chk 309.19 / orjson 524.32 / Val 582.98 / Py 1,234.21 |
| 6비트 u8 패킹 A/B | `scale_50mb.json`(50.36 MB): struct 12B 11.429 ms (4.41 GB/s) → u32 4B 7.446 ms (6.76 GB/s, 1.54×) → u8 1B 2.822 ms (17.84 GB/s, 4.05×) · `scale_100mb.json`(100.71 MB): 22.852 ms (4.41 GB/s) → 14.960 ms (6.73 GB/s, 1.53×) → 5.698 ms (17.68 GB/s, 4.01×) |

```
# 1) 격리 클론 및 전체 테스트 (292건)
git clone --depth 1 https://github.com/friendlymatthew/pleasant.git /tmp/pleasant-research/pleasant
cd /tmp/pleasant-research/pleasant
cargo test --lib && cargo test --examples && cargo test --doc

# 2) simdjson v3.12.3 싱글헤더 컴파일
clang++ -O3 -DNDEBUG -mcpu=native -std=c++17 -I/tmp/pleasant-research/simdjson \
  examples/json/simdjson.cpp /tmp/pleasant-research/simdjson/simdjson.cpp -o /tmp/pleasant-research/simdjson/simdjson-bench

# 3) pleasant 내장 벤치마크 실행 (기본 128 MiB 한도 내 6.71 MB 이하 파일)
cargo run --release --example json -- --bench /tmp/pleasant-research/data/scale_5mb.json
# 7 MB~200 MB 입력은 Gpu::from_wgpu + adapter.limits() 적용 하네스로 실행
```
