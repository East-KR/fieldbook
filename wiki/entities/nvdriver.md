---
name: nvdriver
description: nvdriver(`QuixiAI/nvdriver`, 커널 모듈 `nvidia_rs.ko`). NVIDIA 독점 리눅스 커널 드라이버 자리에 들어가는 `#![no_std]` Rust 커널 모듈로, CUDA·PyTorch·llama.cpp·`nvidia-smi` 같은 NVIDIA 유저스페이스는 그대로 두고 P2P·Resizable BAR·NVENC·vGPU 라이선스 검사 같은 제한을 풀고 Tesla V100 메모리 클럭을 올린다고 주장한다. 구조(C shim + Rust 코어, GSP-RM 길과 pre-GSP 길, 원래 uvm·modeset·drm 모듈용 브리지), 자체 측정 벤치마크와 패리티 검증, README와 코드의 어긋남, 설치 스크립트가 바꾸는 시스템 설정, 커널·오버클럭·라이선스·공급망 위험, 안전한 평가 방법(VFIO 가상 머신)을 볼 때 읽는다. 드라이버는 실행하지 않았고 Rust 코어 호스트 테스트만 돌렸다.
aliases: ["nvdriver", "QuixiAI/nvdriver", "nvidia_rs", "nvidia_rs.ko", "nvidia-rs", "nv-rs-core", "nv_rs_core", "nv-rs-abi", "nvidia-driver-rs", "엔브이드라이버", "Rust NVIDIA 드라이버", "NVIDIA 커널 드라이버 Rust 재구현"]
metadata:
  type: tool
  repo: QuixiAI/nvdriver
  homepage: none
  license: MIT
  tags: [AI, GPU, 리눅스 커널, Rust, 로컬 LLM, 역공학, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-02-nvdriver]
  goals: []
  use_when: "(문서 기준) 남는 V100이나 RTX 카드로 로컬 LLM을 돌리며 독점 드라이버 제한(P2P 등)을 풀어 보고 싶고, IOMMU로 격리한 일회용 VFIO VM이나 예비 머신에서 순정 클럭(`v100_hbm_ndiv=0`)으로 출력 해시부터 맞춰 볼 수 있을 때. 커널 없이 Rust 코어 구조만 읽는다면 호스트 테스트가 맥에서 돌았다(984 통과, 1회)."
  avoid_when: "(문서 기준) 회사 PC·사내 GPU 서버·여럿이 쓰는 머신·클라우드 GPU 인스턴스·서비스 중인 추론 서버. 생긴 지 일주일이 안 된 커널 코드이고 메모리 오버클럭이 NaN·호스트 멈춤·ECC 오류를 낸 보고가 있다."
  install_risk: high
  cost: "드라이버는 실행 안 함. 호스트 테스트만: 툴체인 451MB 받기 16.3초, `cargo test --workspace` 21.8초, `target/` 804MB, 얕은 클론 521MB(1회)."
  evidence: docs-only
---

## Current picture

- NVIDIA GPU용 리눅스 커널 드라이버를 Rust로 다시 쓴 프로젝트다. 커널 모듈 `nvidia.ko` 자리만 `nvidia_rs.ko`로 바꾸고 `libcuda.so`, `libnvidia-ml.so`, `nvidia-smi`, PyTorch, llama.cpp는 고치지 않고 쓰는 것이 목표다(README). 기준 드라이버는 NVIDIA `580.178.04`다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 실행 범위: 드라이버는 빌드·로드하지 않았다(맥, NVIDIA GPU·리눅스 커널 없음, sudo 금지). Rust 코어 호스트 테스트 `cargo test --workspace`만 Rust 1.100.0으로 돌려 통과 984, 실패 0, 건너뜀 124, 컴파일 14.40초, 전체 21.8초였다. 나머지는 README·docs·코드·GitHub API에서 읽었다(status partly-tried). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 구조: `kernel-open/nvidia/`의 C shim(.c 26개) + `nv_rs_kernel`(FFI, 86개 파일 56,644줄) + `nv_rs_core`(`#![no_std]`, `#![forbid(unsafe_code)]`, 488개 파일 266,168줄). Turing~Rubin은 NVIDIA GSP-RM 펌웨어를 부팅해 쓰고, Maxwell~Volta(pre-GSP)는 Rust가 직접 초기화한다. 원래 `nvidia-uvm.ko`·`nvidia-modeset.ko`·`nvidia-drm.ko`는 브리지 모듈로 붙인다(README·코드). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 주장(문서에 따르면, 재현 안 함): 8× Tesla V100-SXM2-32GB에서 CUDA Parity Suite 77/77, PyTorch/cuDNN/NCCL·llama.cpp 출력 해시가 독점 드라이버와 같고, V100 한 장 STREAM Triad 821.85 → 1,041.72 GB/s(+26.8%), llama.cpp pp512 31,067 → 34,884 tok/s. 큰 이득은 HBM2 메모리 오버클럭(877.5 → 1107 MHz)에서 오고, 순정 클럭 nvdriver는 tg128 461.38 대 516.84 tok/s로 독점 드라이버보다 느리다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 실물 검증은 Volta(V100, 개발 서버 `geodd03`)에 몰려 있다. README는 RTX 3090, RTX 3050 Ti Laptop, RTX 4060에서 GSP 경로를 확인했다고 적고, Maxwell·Pascal과 나머지 세대는 오프라인 검증만이다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- CONFLICT(README 대 코드): README는 `v100_hbm_ndiv=82`(1107 MHz)를 기본값이라 하지만 f817744의 `kernel-open/nvidia/gpu_owner.c`는 `static unsigned int v100_hbm_ndiv = 0;`(순정 877.5 MHz)이다. 이슈 #76(NaN 로짓, GPU 멈춤, 커널 GPF, ECC 오류) 뒤 커밋 `3899321`(2026-12-02)에서 바뀌었다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 가장 중요한 주의점: 레포 생성 2026-11-27, 첫 커밋 2026-11-23의 커널 코드가 커널 권한으로 돈다. 메모리 오버클럭은 조용히 틀린 결과와 호스트 멈춤을 낸 보고가 있다([[cautions]] 24번). `install.sh`는 sudo로 원래 NVIDIA 모듈을 막고 `/etc` 등에 쓰며, README의 `tools/validate_all.sh`는 마지막에 호스트에 모듈을 올린다([[cautions-medium]] 114번). `unpriv_profiling=1` 기본값([[cautions-medium]] 115번). 디스크는 [[cautions-low]] 246번. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 라이선스·제품 등급 제한(vGPU 라이선스 타이머, 클라우드 사업자 허용 목록, NVENC 브랜드 제한)을 푸는 일이 NVIDIA 라이선스나 클라우드 약관과 맞는지는 레포가 다루지 않는다(README·docs·AGENTS.md·CLAUDE.md에서 EULA·약관·법적 검토 언급 0건). 원문은 법적 결론을 내리지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, Architecture, How to run, Host test (tried), Claimed unlocks, Claimed performance, Verification claims, README vs code, Install and validate scripts, Maintainers and development process, Limits and gotchas, Security and privacy, Licensing as the repo states it, Safe evaluation, Use cases, Related.

## Verdict

- (판정) 코딩 에이전트 쪽 목표 13개 중 맞는 것이 없어 goals를 비웠다. 로컬 LLM용 GPU 커널 드라이버이고, 위키에서는 하드웨어를 만지는 에이전트 규칙([[agents-md]])과 녹화·재생으로 as-is/to-be를 맞대는 검증 방식([[legacy-modernization]], 아이디어)의 참고로만 이어진다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (판정) (문서 기준) 성능 주장은 골라 읽는다: 큰 이득(STREAM Triad +26.8%, pp512 31,067 → 34,884 tok/s)은 HBM2 메모리 오버클럭에서 오고 순정 클럭 nvdriver는 tg128 461.38 대 516.84 tok/s로 독점 드라이버보다 느리다. 실물 검증은 V100 한 서버에 몰려 있고, README 기본값(`v100_hbm_ndiv=82`)과 코드(`0`)가 어긋난다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (판정) 직접 확인한 범위는 좁다: Rust 코어 `cargo test --workspace`가 Apple Silicon에서 통과 984·실패 0·건너뜀 124였다(1회). 커널 모듈 빌드·로드·GPU 동작은 확인하지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (판정) install_risk high: `install.sh`가 sudo로 원래 NVIDIA 모듈을 내리고 `blacklist`·`install nvidia /bin/false`로 막으며 `/etc`·`/lib/firmware`·systemd·udev에 쓰고 V100이면 다른 레포의 설치 스크립트를 받아 실행한다. README의 첫 검증 명령 `tools/validate_all.sh`도 마지막에 `sudo -n`으로 호스트 커널에 모듈을 올린다([[cautions-medium]] 114번). 여기에 커널 권한 코드와 오버클럭의 되돌리기 어려운 실패([[cautions]] 24번), `unpriv_profiling=1` 같은 격리 해제 기본값([[cautions-medium]] 115번)이 겹친다. 낮추는 법: `make modules_install INSTALL_MOD_PATH=<스테이징 폴더>`로 결과만 보고, `CONFIGURE_MODPROBE=0`·`CONFIGURE_UDEV=0`·`BIND_DEV_NODES=0`·`SKIP_VOLTA_FOREVER=1`·`MODPROBE_ARGS="pci_target=<BDF> runtime_engines=1"`, `v100_hbm_ndiv=0`, 공유 머신이면 `unpriv_profiling=0`을 주고, 검증 스크립트도 VFIO VM(`tools/vm/run_vfio_guest.py`) 안에서 돌린다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (판정) 비용: 호스트 테스트만으로도 툴체인 451MB와 `target/` 804MB가 생기고 클론은 521MB(그중 `reports/` 421MB)다. `RUSTUP_HOME`·`CARGO_HOME`·`CARGO_TARGET_DIR`를 작업 폴더로 돌리면 한 번에 지울 수 있다([[cautions-low]] 246번). 라이선스·약관 문제는 레포가 다루지 않고 원문도 결론을 내리지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## What it is

- GitHub `QuixiAI/nvdriver`, 언어 Rust, 라이선스 MIT, 스타 4,412, 포크 562, 열린 이슈+PR 59(GitHub API), 생성 2026-11-27T20:42Z, 마지막 push 2026-12-02T03:20Z. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 클론 HEAD f817744(2026-12-02, depth 1). 디스크 521MB 중 `.git` 67MB, `reports/` 421MB(파일 5,271개). `version.mk`는 `PROJECT_VERSION := 0.1.0`, `REFERENCE_DRIVER_VERSION := 580.178.04`, `dkms.conf`는 `PACKAGE_VERSION="0.2.0"`. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README 첫 문장: "a clean-room, open-source `#![no_std]` Rust Linux kernel driver for NVIDIA GPUs", NVIDIA 독점 커널 드라이버의 드롭인 교체. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- Rust 파일 588개 332,010줄. `Cargo.lock`에는 자기 패키지 `nv-rs-abi`, `nv-rs-core` 두 개뿐이고 외부 크레이트가 없다. `tools/` 항목 504개. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 모듈 넷: `nvidia_rs.ko`(내장 UVM 포함), `nvidia_rs_modeset.ko`, `nvidia_rs_drm.ko`, `nvidia_rs_peermem.ko`. 브리지 둘: `nvidia_rs_uvm_bridge.ko`, `nvidia_rs_modeset_bridge.ko`(README). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 지원: x86_64와 arm64(`ARCH=arm64`), 커널 5.15~7.0+(README) 또는 5.15~7.3+(`docs/KERNEL_COMPAT.md`). Tegra 내장 GPU(Jetson Orin·Thor)는 지원하지 않는다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Architecture

- C shim `kernel-open/nvidia/*.c`(26개)가 PCI, DMA, 인터럽트, 타이머, 스레드, `/dev` 노드, 사용자 메모리 복사를 맡는다. `src/nvidia/kernel/README.txt`: 버퍼 소유와 사용자 복사는 C가 하고 Rust는 커널이 복사한 바이트만 받는다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `nv_rs_kernel`(src/nvidia/kernel)은 커널 쪽 FFI와 실제 GPU 기동을 맡고 `unsafe`가 이 경계에 모인다(`unsafe` 문자열 2,301회, `grep`). `nv_rs_core`(src/nvidia/src)는 RM API, UVM, MMU, FIFO, 세대별 초기화를 담고 `#![forbid(unsafe_code)]`다. `nv_rs_abi`(786줄)는 580.178.04 x86_64 wire layout이다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 빌드: cargo가 아니라 `rustc`를 커널용 플래그(soft-float, red zone 없음, `panic=abort`)로 직접 불러 정적 라이브러리를 만들고 `ld -r --gc-sections`로 묶어 `kernel-open/nvidia/nv-rust.o_binary`를 Kbuild가 링크한다(`src/nvidia/Makefile`, CLAUDE.md). 커널 `CONFIG_RUST` 불필요. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README 주장: 커널 ABI·하드닝 검사 통과(GOT 재배치 0, SIMD/x87 0, `memcpy`/`memset` 런타임 누출 0, unwind 섹션 0, 스택 프레임 1,024바이트 이하, `CONFIG_X86_KERNEL_IBT` 등 지원). 실행해 확인하지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- GSP-RM 길(Turing·Ampere·Hopper·Ada·Blackwell·Rubin): NVIDIA GSP-RM 펌웨어(`gsp_*.bin`)를 부팅하고 RPC로 일을 시킨다. 관련 파일 `ga10x_gsp.rs`, `gsp_rpc.rs`, `gsp_boot.rs` 등. 메시지 형식 `gsp_abi=620` 기본, `580` 호환. `ga10x_gsp=1` 기본. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- pre-GSP 길(Maxwell·Pascal·Volta): 드라이버가 PMU, ACR, Falcon, FIFO, GR 초기화를 직접 한다(gv100 관련 Rust 파일 24, pmu 41, acr 10, falcon 5). 펌웨어 조각은 설치된 580.178.04 패키지의 `nv-kernel.o_binary`에서 `tools/extract_gv100_firmware.py`로 추출한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 문서에 따르면 NVIDIA 오픈 커널 모듈은 Maxwell·Pascal·Volta를 받지 않는다(`arch <= 0x15` 거절). nvdriver가 V100에 가장 공을 들인 이유로 원문이 든다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 브리지: `nvidia_rs_uvm_bridge.ko`는 `nvUvmInterface*` 심벌 76개를 580.178.04와 같은 C 원형·`CONFIG_MODVERSIONS` CRC로 내보내 Rust `nv_rs_uvm_iface_*`로 넘긴다. `nvidia_rs_modeset_bridge.ko`는 `nvidia_get_rm_ops` 하나를 같은 방식으로 내보낸다(파일 머리 주석). 문서에 따르면 R620 심벌 5개를 더해 81개다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `nvidia-smi`는 `tools/rmapi_namespace_launcher.py`로 감싸 `/sys/module/nvidia_rs`를 `/sys/module/nvidia`에 바인드 마운트해 돌리라고 README가 안내한다(NVML이 `/sys/module/nvidia/initstate`를 봄). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- NVIDIA 것이 여전히 필요하다: 유저스페이스 라이브러리, GSP 펌웨어 파일, pre-GSP 펌웨어를 뽑을 원본 바이너리. `NOTICE.txt`: 레포에는 NVIDIA 독점 RM 오브젝트, `libcuda`, 독점 펌웨어 바이너리가 없다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## How to run

- README Quick Start(실행 안 함): 리눅스 x86_64/arm64 + 커널 헤더(`/lib/modules/$(uname -r)/build`), `x86_64-unknown-none` 타깃 Rust, NVIDIA 유저스페이스. `sh tools/validate_all.sh`, `ARCH=arm64 make modules`, `make uvm-bridge`, `make modeset-bridge`, 설치는 `./install.sh`. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 모듈 옵션 예: `options nvidia_rs pci_target=* runtime_engines=1`. GV100 펌웨어 추출 `sudo python3 tools/extract_gv100_firmware.py --out /lib/firmware/nvidia-rs/580.178.04/gv100.fw`(README, 실행 안 함). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 실물 시험(README, 실행 안 함): `sudo python3 tools/vm/run_vfio_guest.py --bdf 0000:b3:00.0 --driver rust`(일회용 VFIO VM에서 CUDA Parity Suite v19). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 커널·GPU 없이 되는 것: `make test` = `cargo test --workspace`. `rust-toolchain.toml`이 `channel = "1.100.0"`을 고정한다. `make check`는 fmt, clippy, `cargo test --workspace --lib`, `tools/generate_hardware.py --check`, `tests/kernel-module-gate/test_gate_cases.py`를 돈다(Makefile, 실행한 것은 테스트만). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Host test (tried)

- 명령: `RUSTUP_HOME`·`CARGO_HOME`·`HOME`을 `~/Desktop/Dev/OSS/work/nvdriver` 안으로 돌리고 `rustup toolchain install 1.100.0 --profile minimal --no-self-update`(16.3초, 451MB), 툴체인 `bin`을 `PATH`에 넣고 `env -i … CARGO_TARGET_DIR=$W/target cargo test --workspace --manifest-path $R/Cargo.toml`. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 첫 시도는 rustup 대리 실행 파일만 부르고 `PATH`에 툴체인이 없어 `error: could not execute process `rustc -vV` (never executed)`로 0.6초 만에 실패했다. 툴체인 `bin`을 `PATH`에 직접 넣어 해결. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 결과(aarch64-apple-darwin, rustc 1.100.0 0ef1bc386): `nv-rs-abi` 2 통과, `nv-rs-core` 라이브러리 966 통과·124 건너뜀, 통합 테스트 파일 10개 16 통과(`stock_capture_controls`, `transport_replay` 포함), 합계 통과 984·실패 0·건너뜀 124. `Finished` 14.40s, 전체 21.819초. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 건너뛴 124개는 NVIDIA 원본 바이너리로 만든 오라클, V100 실물 BAR0 기록(`target/trace/b3-bar0.txt`), 580 패키지 펌웨어 컨테이너가 필요하다(테스트 `#[ignore]` 사유). 26개는 `NV_RS_*` 환경변수로 경로를 받는다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 이 결과가 말하는 범위: Rust 코어 순수 로직이 Apple Silicon에서도 컴파일되고 자기 테스트를 통과한다는 것까지. 커널 모듈 빌드·로드·GPU 동작은 확인하지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 실행하지 않은 것: Unicorn 오라클 `tools/mock_gv100_diff.py`(NVIDIA `nv-kernel.o_binary`, `target/trace/b3-bar0.txt`, `/usr/src/nvidia-srv-580.178.04` 필요), `tools/oracle_gsp_620.py`(NVIDIA open-gpu-kernel-modules 620.70.06 체크아웃 필요, 기본 `OPEN_GPU_ROOT=/home/geodd/open-gpu-kernel-modules`), `cargo fmt`·`clippy`(최소 툴체인). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Claimed unlocks

- 문서에 따르면 근거는 NVIDIA 580.178.04 `nv-kernel.o_binary`(SHA-256 `5269a23f…`)의 정적 역공학이다(`docs/blog-nvidia-artificial-restrictions.md`, `reports/nvidia-580-artificial-restrictions-rea.md`). NVIDIA 바이너리로 확인하지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- PCIe P2P·BAR1 P2P: 문서에 따르면 GeForce·Titan(Ampere+)과 VFIO 패스스루에서 막는 50개 항목 표가 있다. nvdriver 기본값 `force_p2p=0x11`(`0x211`이면 P2P Atomics), `dyn_bar1_p2p=1`(GSP 레지스트리 `RMDynBar1P2PEnable=1`, `RMDisableFeatureDisablement=1`). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- Resizable BAR1: `enable_resizable_bar=1` 기본, 지원하는 가장 큰 크기로 키운다. GPUDirect RDMA(`NV50_THIRD_PARTY_P2P`)는 브랜드·CC·OS 플래그 거절 없이 허용(문서). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- vGPU·SR-IOV: 문서에 따르면 독점 드라이버는 하이퍼바이저 CPUID(`KVMKVMKVM`), 게스트·클라우드 사업자별 PCI ID 허용 목록, 미라이선스 GRID 20분·24시간 타이머를 둔다. nvdriver는 이 검사와 타이머가 없다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- NVENC: 브랜드 표식에 따른 세션·용량 제한 없음. CMP 채굴 카드(`CMP 100-210`, `170HX`~`30HX`) 전체 연산 해제(README). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 기본으로 켜진 것: `unpriv_profiling=1`(`RMRestrictProfilingToAdminUsers=0`, 일반 사용자도 CUPTI·`ncu`·`nsys`), `live_pci_irq=1`. 직접 켜야 하는 것: `disable_ecc=0`(재부팅 없는 ECC 끄기), `unlock_ada_tensor=0`(Ada SM speed-select), `v100_p0_volt_uv=0`(실험 전압). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- V100 HBM2: 877.5 MHz(`NDIV=65`) → 1107 MHz(`v100_hbm_ndiv=82`, README는 V100S 공장 사양이라 함). `80`=1080 MHz, `78`=1053 MHz, `67`=905 MHz, `0`=순정. 런타임에 sysfs로 바꿀 수 있고(`0644`), BDF별 `v100_hbm_ndiv_map`이 있다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- GPC 클럭: `v100_p0_gpc_ndiv=190`(1425 MHz) 기본이지만 전압 스케일링이 없으면 172(1290 MHz)로 자동 제한. 문서: 1425 MHz에서 8장 중 2장이 `SM_HWW_GLOBAL_ESR` 오류를 내 모든 칩의 기본을 1290 MHz로 정했다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Claimed performance

- 모두 프로젝트 자체 측정이고 재현하지 않았다. 같은 V100-SXM2-32GB를 VFIO VM 두 개에 번갈아 넘겨 비교했다고 한다(README). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README 표(독점 580.178.04 → nvdriver 기본): STREAM Triad 821.85 → 1,041.72 GB/s, FP16 GEMM 97.69 → 107.17 TFLOPS, FP32 GEMM 14.18 → 14.37 TFLOPS, llama.cpp pp512 31,067 → 34,884 tok/s, CUDA Graph 50개 연산 76.17 → 80.20 µs(느림), PCIe H2D/D2H 12.39/13.16 → 12.40/13.16 GB/s. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `docs/PARITY_AND_UNLOCKS.md` 세 열 표(독점 / nvdriver 순정 클럭 P0 / nvdriver 기본): STREAM Triad 821.85 / 831.78 / 1,040.75 GB/s, FP32 GEMM 14.45 / 13.91 / 14.30 TFLOPS, llama.cpp tg128(135M) 516.84 / 461.38 / 498.70 tok/s(96.5%). 원문 해석: 큰 이득은 메모리 오버클럭에서 오고 토큰 생성은 느리다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 8× V100 서버 `geodd03`(README): STREAM Triad 합계 8,334.1 GB/s, NCCL AllReduce 59.71 GB/s BusBW, 8장 동시 FP16 GEMM 776.14 TFLOPS, 레이어 분할 llama.cpp pp512 30,169.8 tok/s·tg128 492.28 tok/s(모델 이름 없음), DDP 트랜스포머 497,072 tok/s. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- CONFLICT(README 대 docs): STREAM Triad 1,041.72 대 1,040.75 GB/s, pp512 34,884 대 35,162 tok/s, 독점 FP32 GEMM 14.18 대 14.45 TFLOPS. docs NVLink 행은 nvdriver 40.05 GB/s가 독점 47.80 GB/s보다 작은데 "+10.5%"로 적혀 있다(README NVLink 행은 94.0/48.1 → 96.98/48.49 GB/s). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Verification claims

- 문서에 따르면 CUDA Parity Suite v19(`tools/cuda_parity_suite.c`) 77/77 키 0 diffs, PyTorch 2.5.1+cuDNN 9.1.0+NCCL 2.21.5 1·4·8장 해시 0 diffs, llama.cpp `SmolLM2-135M-Instruct-Q4_K_M.gguf` 출력 해시 같음, S3/S4·SIGKILL·Xid 31 복구·3회 재적재 뒤 `clean_unload: true`. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- RM 컨트롤 2,096/2,096을 Unicorn에서 NVIDIA 바이너리와 비교(`mock_gv100_diff.py` 119/119), `oracle_gsp_620.py` 19/19, 독점 620.73.04 `ioctl` 기록 대비 열린 차이 0(`captures/golden/known-gaps.tsv` 비어 있음). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 실물 꼬리표: Volta만 "LIVE PHYSICAL SILICON VERIFIED (0-diff)". README Limits: 비 Volta·화면 연결 GPU는 실물 미검증(README의 "verified on RTX 3090, RTX 3050 Ti Laptop, RTX 4060" 표기와 함께). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 테스트 수가 문서마다 다르다: README 961, docs 869/869, `HANDOFF.md` `nv-rs-core` 1,075. 원문이 f817744에서 센 값은 통과 984, 전체 1,108. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `docs/REPLAY_TESTING.md`: `LD_PRELOAD` 캡처 shim으로 독점 드라이버의 `/dev/nvidia*` `ioctl`을 JSONL로 녹화 → `golden` 정규화 → nvdriver에서 재생·`diff`, 받아들인 차이(baseline)는 줄기만 한다. 오프라인 표 검사는 `cargo test --test stock_capture_controls`(원문에서 통과). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## README vs code

- CONFLICT(README 대 코드): README "+26.2% Tesla V100 Memory Bandwidth Out of the Box", 파라미터 목록 `v100_hbm_ndiv=82` *(default)*. 코드 `kernel-open/nvidia/gpu_owner.c`: `static unsigned int v100_hbm_ndiv = 0;`, 설명 "default 0=stock 877.5MHz safe across all silicon bins". 결정에 쓰기 전에 현재 코드를 다시 확인한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 바뀐 경위(이슈 #76, GitHub API): V100-PCIE-32GB에서 1107·1053 MHz에 NaN 로짓과 GPU 멈춤 → 자동 하향(`c037ded`) 뒤 한 빌드에서 `nv_rs_rmapi_alloc_put` 커널 general protection fault(`LIST_POISON`), 호스트 무응답·약 11분 재부팅 → 다음 빌드(`50b8154`)에서 하향이 동작, DRAM ECC 단일 비트 21·이중 비트 6건 뒤 999 MHz(`NDIV 74`)에서 멈춤 → `3899321`(2026-12-02T02:55Z)에서 기본값 `0`. 이 커밋 뒤 master에 5개 커밋, README 문장은 그대로. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `src/nvidia/kernel/README.txt` 앞부분은 "No PCI binding, NVIDIA-named device nodes, GPU initialization … or original-driver replacement"라는 초기 상태를 적고, 뒤에서 앞 절이 역사적 한계라고 밝힌다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Install and validate scripts

- `install.sh`(읽기만, 실행 안 함): 빌드 먼저(실패하면 기존 드라이버를 건드리지 않음) → `sudo systemctl stop nvidia-persistenced` → 원래 `nvidia_drm`·`nvidia_modeset`·`nvidia_uvm` `rmmod` → `/lib/modules/<커널>/updates/nvdriver`에 설치, `depmod`. `sudo`가 든 줄 35개. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 쓰는 곳: `/etc/modprobe.d/nvdriver.conf`(`blacklist nouveau`, `blacklist nvidia` 계열, `install nvidia /bin/false` 등, `options nvidia_rs runtime_engines=1 pci_target=*`), `/etc/modules-load.d/nvdriver.conf`, `/etc/udev/rules.d/70-nvdriver.rules`, `/etc/systemd/system/nvdriver-devnodes.service`, `/usr/local/sbin/nvdriver-bind-dev-nodes`·`nvdriver-cdi-patch`, `nvidia-cdi-refresh.service.d` 드롭인, `/lib/firmware/nvidia-rs/…`·`/lib/firmware/nvidia/<ver>/`. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 원격 스크립트: Volta GPU가 있으면 `https://raw.githubusercontent.com/nbald/volta-forever/v0.1.6/install.sh`를 받아 실행한다. 기본 버전은 SHA-256 `c71507aa…` 고정, 다르면 실행 거부. `SKIP_VOLTA_FOREVER=1`로 끈다. README: CUDA 13 호환용. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 끄는 변수: `CONFIGURE_MODPROBE=0`, `CONFIGURE_UDEV=0`, `BIND_DEV_NODES=0`, `BUILD_BRIDGES=0`, `EXTRACT_FIRMWARE=0`, `MODPROBE_ARGS`. Secure Boot가 켜져 있는데 MOK 키가 없거나 등록되지 않았으면 중단("the box would come up GPU-less"). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `dkms.conf`는 `AUTOINSTALL="yes"`(커널 업데이트 때 자동 재빌드). `make modules_install`은 `INSTALL_MOD_PATH` 스테이징 폴더가 없으면 거부한다(Makefile 주석 "this project must never replace the working driver"). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `tools/validate_all.sh`(README의 첫 검증 명령): fmt·clippy·테스트·모듈 빌드·QEMU EDU 게스트 테스트 뒤 마지막 `step live sudo -n python3 tools/run_live_control.py`가 호스트 커널에 `insmod nvidia_rs.ko pci_target=`(GPU를 잡지 않는 빈 대상)로 올렸다가 `rmmod`한다. 암호 없는 sudo면 검증만으로 호스트에 모듈이 올라간다(코드 기준, 실행 안 함). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Maintainers and development process

- 레포 주인 QuixiAI 조직, `LICENSE` 저작권 "QuixiAI / Eric Hartford". README 맨 위에 공동 메인테이너 모집 문장(연락처 포함). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- GitHub API(2026-12-02): master 커밋 246, 첫 커밋 2026-11-23("Baseline: validated 30/30 tree…", 레포 생성보다 앞섬), 기여자 24, 릴리스 v0.1.0(2026-11-29)·v0.2.0(2026-12-01), 이슈 열림 44·닫힘 42, PR 병합 58·열림 15. `SECURITY.md`, `.github/SECURITY.md`, `CONTRIBUTING.md`, `.github/CODEOWNERS` 없음. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 레포 루트에 `AGENTS.md`(11.9KB), `CLAUDE.md`(8.3KB), `HANDOFF.md`(115KB), `.step`이 있다. `AGENTS.md`는 "every agent and subagent working in this directory"에게 주는 규칙으로 시작한다. (추정) 코딩 에이전트에 크게 기대는 프로젝트다. [[agents-md]] [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `AGENTS.md`의 7단계: 원래 드라이버 구조 역공학 → 함수별 알고리즘 역공학 → 구현 후 Unicorn 오라클·단위 테스트·QEMU로 오프라인 검증 → 실제 카드+독점 드라이버 동작 녹화 → `nvidia_rs.ko`로 재생 비교 → 어긋나면 원래 드라이버를 다시 역공학해 근본 수정 → V100 8장을 VFIO VM과 `--no-rebind`로 운용. 증거 종류(`[T]`/`[O]` 관찰, `[A]`/`[D]`/`[E]` 정적·에뮬레이션)를 나눠 적게 한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `AGENTS.md`는 역공학에 "REA MCP tools"와 공유 Ghidra 프로젝트(읽기 전용)를 쓰라고 한다. 적힌 도구 이름 19개(`procedure_pseudo_code`, `inspect_kernel_module`, `trace_native_values`, `correlate_static_and_runtime` 등)가 [[rea]](rea-agents)의 MCP 카탈로그에 모두 있다(`grep` 대조). 같은 도구인지는 이름만 확인했다. `Makefile`에는 `REA_PYTHON ?= …/.local/opt/rea-python/bin/python`이 있다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `AGENTS.md` "Machine safety rules (geodd03)": V100 8장 서버는 데이터센터에 있고 전원 재시작이 필요한 멈춤은 사람이 가기까지 약 4시간. 2026-11-18·19 사고: GPU 하나를 PCI 버스 리셋한 뒤 원래 `nvidia` 드라이버가 `nv_open_q` 정리 경로에서 죽으며 잠금을 쥔 채 남아 모든 `/dev/nvidia*` 열기가 `D` 상태로 멈췄고, `sudo reboot`도 끝나지 않아 전원을 내렸다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Limits and gotchas

- 실물 검증이 한 서버의 V100 8장에 몰려 있고 대부분 세대는 오프라인 검증뿐이다(문서). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README 숫자 상당수는 드라이버 교체가 아니라 HBM2 오버클럭에서 온다. 순정 클럭 nvdriver는 tg128·FP32 GEMM에서 독점 드라이버보다 느리다(docs 표). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- NVIDIA에서 독립한 드라이버가 아니다. 580 패키지의 유저스페이스·GSP 펌웨어·원본 바이너리가 있어야 한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `AGENTS.md`/`CLAUDE.md`: nvdriver나 `vfio-pci`가 만진 GPU를 독점 `nvidia.ko`로 다시 붙이지 말 것(rebind 금지). 실험한 카드는 재부팅으로 돌려놓는 전제가 필요하다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 문서 어조가 홍보에 가깝다("Smoking Gun", "(>1 TB/s!)"). README 배너도 1107 MHz를 내세우고 `sudo insmod nvdriver.ko`(실제 모듈 이름은 `nvidia_rs.ko`)를 그린다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 클론 521MB(`reports/` 421MB). 호스트 테스트만으로 툴체인 451MB, `target/` 804MB가 작업 폴더에 생겼다([[cautions-low]] 246번). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Security and privacy

- 커널 권한: 며칠 된 커널 코드가 모든 메모리·PCI 장치에 접근한다. 이슈 #76에서 커널 GPF와 호스트 무응답이 보고됐다. 메모리 오버클럭은 NaN 로짓 같은 조용히 틀린 결과와 ECC 오류를 냈다. [[cautions]] 24번. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `install.sh`는 sudo로 원래 드라이버를 막고 시스템 파일을 쓰며 Volta에서는 원격 설치 스크립트를 실행한다. `validate_all.sh` 마지막 단계는 호스트에 모듈을 올린다. [[cautions-medium]] 114번. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `unpriv_profiling=1` 기본으로 일반 사용자에게 GPU 성능 카운터를 연다. (추정) 여러 사람이 쓰는 머신에서는 다른 사용자의 GPU 작업을 엿볼 여지가 생긴다. P2P·`RMDisableFeatureDisablement=1`도 기본으로 켠다. [[cautions-medium]] 115번. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 공급망: 한 조직이 이끌고 공동 메인테이너를 모집 중, 보안 제보 문서 없음, DKMS 자동 재빌드, 다른 레포 스크립트 실행. (아이디어) 태그·커밋에 고정하고 변경을 읽고 직접 빌드해 자기 MOK 키로 서명한다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Licensing as the repo states it

- 레포 MIT. 커널 C 모듈 대부분 `MODULE_LICENSE("Dual MIT/GPL")`, `modeset_bridge.c`는 `MIT`. `NOTICE.txt`: "The kernel C shim declares GPL licensing." [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- `NOTICE.txt`: 이 재구성에 NVIDIA 580.178.04 패키지에서 파생한 데이터와 같은 버전 오픈 커널 소스 태그의 인터페이스 정의가 들어 있다. Turing GSP-RM 부트 ucode 이미지는 MIT 라이선스 오픈 커널 소스에서 파생(`licenses/gsp-rm-boot-tu10x-mit.txt`). `supported-gpus.json`은 NVIDIA 2020 저작권의 별도 허가 문구(`licenses/supported-gpus.txt`). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README는 스스로를 "clean-room"이라 부르고, 같은 레포의 docs와 `AGENTS.md`는 NVIDIA 닫힌 바이너리를 디스어셈블해 동작을 옮겼다고 설명한다. 둘을 어떻게 볼지는 법률 판단이라 원문은 결론을 내리지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- README는 제한을 "artificial software locks"라 부르고 "giving you back full control of the hardware you own"이라 적으며, docs 글은 nvdriver로 "bypass those limitations"할 수 있다고 한다. NVIDIA 라이선스, EULA, 클라우드 약관, 보증을 다룬 문장은 README·docs·AGENTS.md·CLAUDE.md에 없다(MIT의 "AS IS" 문구뿐). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Safe evaluation

- 문서에 따르면 `tools/vm/run_vfio_guest.py`는 IOMMU로 격리한 GPU 하나를 QEMU/KVM VM에 넘겨 그 안에서만 `nvidia_rs.ko`를 올리고, 모듈이 oops·교착·panic을 내도 VM만 약 3초 만에 끝나고 호스트 커널은 오염되지 않는다. IOMMU 그룹이 GPU별로 나뉘는 메인보드가 필요하다(실행 안 함). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (아이디어) 원문이 권하는 순서: 스테이징 설치(`make modules_install INSTALL_MOD_PATH=<폴더>`)로 결과만 보기, `install.sh`는 `CONFIGURE_MODPROBE=0`·`CONFIGURE_UDEV=0`·`BIND_DEV_NODES=0`·`SKIP_VOLTA_FOREVER=1`·`MODPROBE_ARGS="pci_target=<BDF> runtime_engines=1"`, `v100_hbm_ndiv=0` 유지, 공유 머신이면 `unpriv_profiling=0`, `validate_all.sh`도 VM 안에서, 속도보다 독점 드라이버와 같은 출력 해시부터 비교. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Use cases

- (아이디어) 중고 Tesla V100으로 로컬 LLM을 돌리는 사람: 실물 검증이 가장 많은 카드다. 예비 머신이나 VFIO VM에서 순정 클럭으로 출력이 같은지부터 보고, 메모리 클럭은 카드별로 한 칸씩. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (아이디어) RTX 여러 장의 P2P 시험: README가 확인했다는 카드는 RTX 3090·3050 Ti Laptop·4060 정도라 VM 실험으로만. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (아이디어) 읽을거리: `analysis/`·`reports/`의 NVIDIA 드라이버 내부 기록, 커널 `CONFIG_RUST` 없이 `#![no_std]` Rust를 커널 모듈에 링크하는 `src/nvidia/Makefile`. 기록 상당수가 닫힌 바이너리 역공학 결과라는 점을 알고 읽는다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- (아이디어) 레거시 화면 현대화의 as-is/to-be 비교에 옮길 검증 방식: 원래 동작 녹화 → 황금 기록 정규화 → 새 구현에서 재생해 단계별 비교 → 알려진 차이 목록(`known-gaps.tsv`)은 새 항목에도, 낡은 항목에도 실패해 줄어들기만 하게. [[legacy-modernization]] [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- 고르지 않을 자리: 회사 PC·사내 GPU 서버, 공유 머신, 클라우드 GPU 인스턴스, 서비스 중인 추론 서버(원문 판단). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Related

- [[rea]] — `AGENTS.md`가 쓰라는 "REA MCP tools"의 도구 이름 19개가 rea-agents MCP 카탈로그와 같다(이름만 대조).
- [[agents-md]] — 하드웨어를 만지는 에이전트용 규칙(7단계 역공학 우선 순서, 머신 안전 규칙, 증거 종류 구분) 예.
- [[legacy-modernization]] — 녹화·재생·줄어들기만 하는 차이 목록으로 as-is와 to-be를 맞대는 방식.
- [[cautions]] 24번, [[cautions-medium]] 114·115번, [[cautions-low]] 246번.
- 노드 없이 이름만: NVIDIA open-gpu-kernel-modules, tinygrad open-gpu-kernel-modules(P2P 연구 출처로 README가 언급), volta-forever, Unicorn, Ghidra, llama.cpp, PyTorch, NCCL. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
