---
name: truss
description: Truss. 에이전트가 쓰는 코드를 전제로 만든 프로토타입 프로그래밍 언어(Bret Taylor, 2026-11-30 공개). 함수마다 계약(requires·ensures·effects·terminates)을 적으면 컴파일러가 빌드 단계에서 증명하고, provider가 계약 준수 증거를 package.proof로 배포한다. 에이전트가 쓴 코드를 무엇으로 믿을지, 계약·증명 기반 검증이 실제로 어떤 버그를 막는지, 툴체인을 맥에서 가볍게 빌드하는 법, 기계어 검증의 범위를 볼 때 읽는다.
aliases: ["Truss", "truss", "finiteloop/truss", "truss-bootstrap", "truss-compiler", "트러스", "에이전트용 언어", "agent-written software", "package.proof", "truss-proof-v1", "truss-package-author"]
metadata:
  type: tool
  repo: finiteloop/truss
  homepage: https://github.com/finiteloop/truss
  license: Apache-2.0
  tags: [AI, 프로그래밍 언어, 형식 검증, Rust]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-truss, 2026-12-09-anneal]
  goals: [dev-workflow]
  use_when: "에이전트가 쓴 코드를 테스트가 아니라 계약 증명으로 믿는 방식을 작게 체험하거나, 경계 계산(행 범위·페이지네이션·바이트 파서)의 빠진 조건을 찾고 싶을 때. `window_end`에 넣은 버그 5개를 컴파일러가 모두 빌드 전에 거부했다(1회)."
  avoid_when: "FE·업무 코드에 바로 쓸 언어가 필요할 때(공개 이틀째 프로토타입, 미리 빌드한 바이너리 없음). 진단 위치가 꼭 필요하거나 기계어 검증을 넓게 기대할 때(정수 세 개 받는 함수도 거부)."
  install_risk: low
  cost: "C0 cargo 빌드 23.5초(12MB), 작은 패키지 check 0.013~0.023초, cargo부터 자체 호스팅 C3까지 약 1분 10초(1회). Rust·Cargo가 있어야 한다."
  evidence: one-run
---

## Current picture

- Truss는 "코드는 사람이 아니라 에이전트가 쓴다"는 가정에서 만든 프로그래밍 언어다. 함수에 `requires`·`ensures`·`effects`·`terminates`를 적으면 컴파일러가 빌드 단계에서 증명하고, 증명용 코드는 실행 파일에서 지워진다. README는 스스로 "just a prototype"이라고 밝힌다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 직접 해 본 것: 커밋 39827b7(Truss 1.0.0), Apple M5 Pro 48GB, Rust 1.97.1에서 cargo 빌드 한 번(23.5초)으로 Rust 부트스트랩 컴파일러 C0를 만들고, 시작 예제, 제 계약 예제와 버그 5가지, 문서 2장 frame-check, 13장 checked-store 증명 흐름, 자체 호스팅 C1~C3 고정점, 함수 하나의 기계어 검증을 돌렸다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 가상 리스트 행 범위 함수 `window_end`에 넣은 버그 5개(넘칠 수 있는 덧셈, `first` 빼먹기, 호출 쪽 requires 위반, requires 삭제, 결과 틀림)를 C0·C2 모두 빌드 전에 거부했다. 특히 `if first + visible > total`은 테스트 입력으로는 통과하지만 `cannot prove arithmetic fits`로 막혔다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 자체 호스팅: C0이 `compiler/`(347개 파일, 약 10만 8천 줄)를 1.0초에 C1으로, C1이 14.9초에 C2로, C2가 15.6초에 C3으로 빌드했고 C2와 C3이 바이트 단위로 같았다(SHA-256 `6bb012d4…`). [source: 2026-12-01-truss | as-of: 2026-12-01]
- `truss proof update`로 다시 만든 checked-store의 `package.proof`(673바이트)는 레포 공개본과 같은 바이트였다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 아쉬운 점: 산술 실패 메시지는 위치가 없거나(C0) 함수 이름 줄까지만(C2) 나온다. 기계어 검증(`verify --function`)은 지원 범위가 좁아 정수 세 개를 받는 함수도 거부했다. 생성 기계어는 스택에 넣고 빼는 단순한 코드였고, 증명으로 필요 없다고 확인한 트랩 검사(`brk #0`)가 남아 있었다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 가장 중요한 주의점: 컴파일러는 계약에 적은 것만 증명한다. 약한 계약은 틀린 구현도 통과시키므로 사람이 볼 곳은 구현이 아니라 계약이다. 호스트 OS, 검증하지 않은 코드 생성, SQLite·TLS 엔진 동작은 전제로 남는다(문서). [source: 2026-12-01-truss | as-of: 2026-12-01]
- 폴더 밖에 남긴 파일은 없었다. 외부 크레이트 0개, 네트워크 없이(`--offline --locked`) 빌드됐다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 다른 섹션: Verdict, What it is, Design (docs), How to run, Observed results, Self-hosting, Package proofs, Native verification, Limits and gotchas, Security and privacy, Use cases, Related. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Verdict

- (판정) 에이전트가 쓴 코드를 무엇으로 믿을지를 계약으로 푸는 방식을 체험하기에 맞다: 테스트 입력으로는 통과하는 `if first + visible > total` 오버플로까지 버그 5/5가 빌드 전에 막혔고, provider 동작을 바꾸면 lock·증거 불일치로 멈췄다(1회). [source: 2026-12-01-truss | as-of: 2026-12-01]
- (판정) 사람이 볼 곳이 구현에서 계약으로 옮겨 갈 뿐 리뷰가 없어지지 않는다: 약한 계약은 틀린 구현도 통과시키고(문서 9장, [[cautions-low]] 242번), `verify` 보고서의 `premises`는 호출 쪽 책임으로 남는다(243번). (아이디어) TS 코드에서도 구현 전에 requires·ensures·effects·terminates를 먼저 리뷰하는 습관만 빌릴 수 있다([[code-review]]). [source: 2026-12-01-truss | as-of: 2026-12-01]
- (판정) 실무 언어로는 이르다: 미리 빌드한 바이너리가 없고, 산술 실패 진단은 위치가 없거나(C0) 함수 이름 줄까지만(C2) 나오며, 기계어 검증은 정수 세 개를 받는 함수도 거부했다. `Math.min` 한 줄이 계약과 비교 순서 선택이 필요한 코드가 됐다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (판정) install_risk low: 외부 크레이트 0개, `--offline --locked` 빌드, 원격 스크립트 없음이고 가짜 HOME이 비어 있어 폴더 밖에 남은 파일이 없었다(1회). 설치 위험에 해당하는 cautions 항목은 없고 [[cautions-low]] 242·243번은 결과를 읽는 법의 주의다. 공식 `tools/install-truss.sh <새 폴더>`는 실행하지 않았다(문서 기준). [source: 2026-12-01-truss | as-of: 2026-12-01]
- (판정) 비용은 가볍다: cargo 빌드 한 번 23.5초로 C0를 만들고 작은 패키지 check는 0.02초 안팎이었다. 자체 호스팅 컴파일러 C1·C2는 같은 소스를 15초 안팎에 빌드해 C0(1.0초)보다 느렸다(1회). [source: 2026-12-01-truss | as-of: 2026-12-01]
- (판정) 비교: [[fast-anything]]은 녹화한 실제 호출로 대조해 믿고, Truss는 계약으로 모든 입력에 대해 증명한다. 같은 실험대 비교는 없다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## What it is

- 레포 `finiteloop/truss`, 2026-11-30 생성, Apache-2.0, 2026-12-01 기준 스타 322개. 미리 빌드한 릴리스 바이너리는 없다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 패키지의 기본 단위는 계약(contract): 데이터 구조, 함수 시그니처, 반환값·접근 메모리·바꾸는 상태에 대한 약속. 구현은 provider이고 한 계약에 여러 provider가 붙을 수 있다(README 예: `Map` ← `HashMap`, `SortedMap`). [source: 2026-12-01-truss | as-of: 2026-12-01]
- provider는 계약 준수 증거를 `package.proof`(`truss-proof-v1` 텍스트)로 소스 옆에 두고 배포한다. 쓰는 쪽은 provider 코드를 다시 증명하지 않고 계약의 약속만으로 자기 코드를 증명하며, `bind`로 provider를 고르면 컴파일러가 그 증거를 다시 확인(replay)한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 절의 뜻: `requires`는 부르는 쪽 의무, `ensures`는 반환 시 보장(`old(...)`는 진입 시 값, `result`는 반환값), `effects`는 읽고 쓰는 대상(`read(x)`, `write(x)`, `write_stdout` 등), `terminates`는 트랩 없이 유한 단계 안에 끝남. `to_natural`은 증명 안의 크기 제한 없는 자연수. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 컴파일러는 둘이다: C0(Rust 부트스트랩, 설치명 `truss-bootstrap`, `bootstrap/src` 약 16만 줄)와 C2(Truss로 쓴 자체 호스팅 컴파일러, 설치하면 `truss`). C0 하나로 `lock`, `check`, `build`, `run`, `proof`가 모두 된다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 지원 대상: ARM64 macOS, ARM64·x86-64 GNU/Linux. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 표준 라이브러리(클론 기준): `package.truss` 987개, `package.proof` 387개, Truss 약 11만 9천 줄. README 예: 정렬, SHA-256, HTTP 응답 경계, ZIP 풀기, JSON 문자열 이스케이프. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Design (docs)

- 문서에 따르면 출발점은 "코드를 더는 손으로 쓰지 않는다"는 가정이다. 사람이 편하게 고치기보다 검증하기 쉽게, 작성 시간을 줄이기보다 작성할 때 토큰을 더 써서 오래가는 정확성과 성능을 얻는 쪽을 택한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- README는 Rust의 컴파일 시간 메모리 안전을 이 방향의 작은 한 걸음으로 들고, Truss는 메모리 관리를 넘어 동작까지 형식 검증한다고 설명한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 증명 비용은 패키지를 내는 쪽이 한 번 치르고, 쓰는 쪽은 되풀이하지 않는다. README에 따르면 증거 재확인은 증명을 처음 찾는 것보다 한 자릿수 빠를 수 있다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 에이전트용 장치: 루트 `AGENTS.md`, 설치본에 함께 들어가는 패키지 작성 스킬(`skills/truss-package-author/SKILL.md` → `share/truss/skills/...`), `--diagnostic-format=json` 진단. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 문서에 따른 검증 층: 소스 증명(obligation 재구성, 산술은 affine 정수 부등식 인증서로 replay), 패키지 증명(`package.proof` + lock의 SHA-256 고정), 기계어 대조(지원 범위 안의 함수 단위, scope와 premises 보고), 컴파일러 자체(C0·C2가 같은 증명 형식을 읽음, C2=C3 고정점, Lean 모델 35개 파일 1만 2,923줄). [source: 2026-12-01-truss | as-of: 2026-12-01]
- 문서에 따르면 호스트 OS, 검증하지 않은 코드 생성, SQLite·Rustls TLS 엔진·macOS Security 프레임워크 동작은 전제로 남고, Truss는 그 경계의 소유권과 전송 범위를 확인한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 문서 9장: "잔액은 늘지 않는다"만 약속하면 잔액을 0으로 만드는 구현도 통과한다. 예제는 쓴 금액만큼 정확히 줄었다는 합을 약속으로 적는다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## How to run

- 설치 스크립트 확인: `tools/install-truss.sh`는 `--offline --locked`로 빌드하고 임시 폴더를 설치 위치의 부모 폴더 안에 만든다. `bootstrap/Cargo.lock`에는 truss 자신만 있다. 소스에서 `clang`·`codesign`을 부르는 곳은 테스트 코드뿐이고 실행 파일은 컴파일러가 직접 쓴다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- C0 빌드(실제로 동작): `cargo build --release --locked --offline --manifest-path repos/truss/bootstrap/Cargo.toml --target-dir work/truss/target --bin truss` → 23.48s, 12MB. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 격리 실행: `env -i`, 가짜 HOME, `CARGO_HOME`·`TRUSS_PACKAGE_CACHE`를 작업 폴더 안으로, `TRUSS_LIBRARY_ROOT`=클론 루트(설치본 없이 C0만 쓸 때 표준 라이브러리 위치). [source: 2026-12-01-truss | as-of: 2026-12-01]
- 시작 예제: `package "hello" {}` + `function main() -> UInt8 effects { write_stdout } { write_byte('H') … 0 }`, 그다음 `truss lock --offline hello`, `truss check hello`, `truss build hello`, `truss run hello` → `Hi`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 진단 JSON: `truss check <pkg> --diagnostic-format=json` → `code`, `message`, `primary`, `related`, `goal` 필드. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 자체 호스팅을 손으로: `truss fetch --offline --locked --target aarch64-apple-darwin compiler`, `truss build compiler -o truss-c1`, `./truss-c1 build compiler`, `truss-compiler check compiler --replay-only`, `truss-compiler build compiler -o truss-c3`, `cmp`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- provider 증명: `truss lock --target aarch64-apple-darwin <dir>`, `truss proof update <dir>`, `truss proof inspect <dir>`, `truss-bootstrap proof check <dir>`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 기계어 검증: C2로 빌드한 뒤 `truss-bootstrap verify <pkg> --image <exe> --function <name>`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 공식 설치는 `sh tools/install-truss.sh <새 폴더>`이다. 안에서 cargo 빌드를 한 번 더 하므로 이번에는 실행하지 않았다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Observed results

- 시작 예제: lock 0.020s, check 0.017s, build 0.015s, run 0.228s(`Hi`). 결과는 33,424바이트 `Mach-O 64-bit executable arm64`. lock 파일 첫 줄은 `truss-bootstrap-lock-v2`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 같은 폴더에 `.truss` 파일을 복사해 두면 `truss: duplicate or reserved function window_end`. 폴더 안의 `.truss` 파일은 모두 한 패키지의 소스다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 버그 A(`if first + visible > total`): C0 `window_end: cannot prove arithmetic fits`, C2 `main.truss:3:10: source verification failed to establish a proof obligation`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 버그 B(`if visible > total`, `first` 빼먹음): A와 같은 메시지. 결과가 `total`을 넘는 버그인데 오버플로로 먼저 잡혀 구별되지 않는다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 버그 C(`window_end(120, 20, 100)`): C0 `main: precondition of window_end is not established`, C2 `main.truss:14:17: … call precondition is not established`와 `main.truss:4:5: required by this declaration`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 버그 D(`requires` 삭제): C0 `cannot prove arithmetic lower bound`, C2 `3:10 … failed to establish a proof obligation`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 버그 E(`else { first }`): `main.truss:6:13: … postcondition is not established on every return`, 실패한 절, `main.truss:10:1: returning here`. JSON `code` `proof.postcondition`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 산술 실패의 C0 JSON은 `"code":"proof.unestablished"`, `"primary":null`, `"goal":null`이다. 종료 코드는 C0 1, C2 4. [source: 2026-12-01-truss | as-of: 2026-12-01]
- frame-check: 정상 status 0, 배열 `[0, 4, 10, 20, 30]`은 status 1(실행 시 판단), `assert bytes.len >= 3`은 `proof assertion is not established on every reachable path`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- frame-check provider의 바이트 순서를 바꾸면 먼저 `dependency or manifest pin mismatch; run truss lock to update pins`, 다시 lock하면 `implementation BigEndian: provider success value does not satisfy the contract's exact result`. 되돌려 lock하면 lock 파일이 처음과 같은 바이트. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Self-hosting

- C0 → C1 1.007s(7.1MB), C1 → C2 14.853s(7.5MB), C2 `check compiler --replay-only` 14.391s, C2 → C3 15.580s, `cmp` 결과 C2 == C3. cargo 빌드부터 C3까지 약 1분 10초. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 같은 컴파일러 소스를 빌드하는 데 C0는 1.0초, C1·C2는 15초 안팎이었다. 이유는 확인하지 않았다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (추정) 속도 차이는 자체 호스팅 컴파일러의 기계어가 아직 단순한 것과 관련 있을 수 있다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- C0의 `truss check compiler --proof-work-stats`: 0.54초, 의존 패키지 15개 `package.proof` replay, `proof-work caller replayed=1080 searched=26`. C1은 이 옵션을 받지 않고 사용법을 출력했다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Package proofs

- checked-store: `truss proof update` 0.014s, `truss proof inspect` → `example/inline-store package proof, 673 bytes, SHA-256 22d7e533…`, `InlineStore.replace (2 proof roots)`, `truss-bootstrap proof check` 통과. 공개본과 같은 바이트. [source: 2026-12-01-truss | as-of: 2026-12-01]
- `package.proof`는 사람이 읽을 수 있는 텍스트(`truss-proof-v1`, `claim operation …`, `witness logic-v2 … { assume p0 … chain-order @1 @2 }`)라서 Git diff로 볼 수 있다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 구현에서 `words[other] = value`를 `words[place] = value`로 바꾸면 `InlineStore.replace: portable program write frame differs from its contract`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- lock 파일은 계약과 provider 패키지의 소스를 SHA-256으로 고정한다(`contract FrameLength net/frame-length 1.0.0 <sha> <sha>`, `provider FrameLength …`). [source: 2026-12-01-truss | as-of: 2026-12-01]

## Native verification

- `truss-bootstrap verify frame-check --image … --function payload_fits` → `verified linked ARM64 body of payload_fits at __text+0x0..0xe4`, `scope`(반환, 트랩, 메모리 경계, effects, 빌린 메모리 최종값), `premises`, `image-sha256`, `source-sha256`, `lock-sha256`. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 제 `window_end`(UInt32 세 개)는 `linked memory body differs from window_end: typed function is outside the admitted native memory-validation subset`으로 거부됐다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- `otool -tv`로 본 `window_end` 기계어는 값마다 스택에 넣었다 빼는 코드였고, `total - first` 뒤 `subs`/`b.hs`로 `brk #0` 트랩 검사가 남아 있었다(소스 증명으로 일어나지 않음을 확인한 트랩). [source: 2026-12-01-truss | as-of: 2026-12-01]

## Limits and gotchas

- 미리 빌드한 바이너리가 없어 Rust·Cargo로 소스 빌드해야 한다. 공개 이틀째 프로토타입이다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 산술 실패 진단에 위치·목표가 없거나 부족해 어떤 연산인지 사람이 찾아야 한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 기계어 검증 지원 범위가 좁다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 증명 문법(`old`, `snapshot`, `to_natural`, `forall`, `instantiate`)이 낯설고 문서가 촘촘하다. `Math.min(first + visible, total)` 한 줄이 계약과 비교 순서 선택이 필요한 코드가 됐다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Security and privacy

- 외부 크레이트 0개, `--offline --locked` 빌드, 원격 스크립트 없음. 폴더 밖에 남은 파일 없음(가짜 HOME 비어 있음, `~/.cache/truss` 생기지 않음). 클론은 실행 후에도 `git status` 변경 없음. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 컴파일러가 바깥 프로그램을 부르는 곳은 원격 패키지를 받을 때의 `git`과 `run`이 띄우는 결과 실행 파일 정도였다(소스 기준). 이번에는 원격 의존성이 없어 `git`은 쓰이지 않았다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 계약이 약하면 틀린 구현도 통과한다. 에이전트에게 맡길 때 사람은 계약을 검토해야 한다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Use cases

- 경계 계산(가상 스크롤 행 범위, 페이지네이션, 바이트 파서)을 계약으로 먼저 적어 빠진 조건을 찾기. `window_end`로 해 봤다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (아이디어) 에이전트에게 계약만 주고 구현을 맡긴 뒤 `--diagnostic-format=json` 출력을 돌려주며 고치게 하는 루프. 패키지 작성 스킬을 함께 준다. 에이전트는 붙여 보지 않았다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization]]에서 as-is 계산 로직(금액 반올림, 기간 계산)을 계약으로 적고 to-be 구현이 같은 계약을 만족하는지 확인. frame-check의 두 provider 구조와 같다. 화면은 옮길 수 없고 계산 로직에 한정된다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (아이디어) TS [[code-review]]에서 에이전트에게 구현 전에 requires·ensures·effects·terminates 네 칸을 주석으로 먼저 쓰게 해, 구현보다 짧은 약속부터 리뷰하기. [source: 2026-12-01-truss | as-of: 2026-12-01]

## Related

- [[fast-anything]] — 에이전트가 쓴 코드(Rust 포트)를 녹화한 실제 호출로 대조해 믿는 방식. Truss는 계약 증명으로 모든 입력에 대해 확인한다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[agent-skills]] — Truss는 패키지 작성 스킬을 설치본에 함께 넣는다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[agents-md]] — 레포 루트에 `AGENTS.md`가 있다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[formal-verification]] — 계약·증명 기반 검증 개념 노드(2026-12-09에 생김). Lean 4의 tactic·커널 분업과 Truss·Anneal 비교표가 있다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- [[anneal]] — 기존 Rust 함수의 MIR을 Lean 4로 옮겨 사람이 쓴 명세를 Lean 커널로 증명하게 하는 구글의 실험적 검증기. Truss는 새 언어의 컴파일러가 계약을 증명하고, Anneal은 기존 Rust에 명세를 붙인다. 둘 다 사람이 볼 곳을 구현에서 계약·명세로 옮긴다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- [[code-review]], [[legacy-modernization]] [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[cautions-low]] 242·243번 — 약한 계약은 틀린 구현도 통과, 검증 보고서의 전제(`premises`).
