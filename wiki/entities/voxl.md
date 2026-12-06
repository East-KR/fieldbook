---
name: voxl
description: tembo/voxl (v0.4.1, commit cafffbd, 소스 MIT / libx264 링크로 바이너리 배포 시 GPL-2.0). X11/Xvfb·macOS·Windows 데스크톱을 H.264 단일 WebSocket과 37 KB 내장 WebCodecs 클라이언트로 스트리밍하고 /screenshot·/wait·/record 에이전트 HTTP API를 제공하는 Rust 단일 바이너리 서버. 원격 VM·에이전트 샌드박스 스트리밍이나 noVNC·selkies·KasmVNC·Neko·Sunshine·RustDesk 비교가 필요할 때 읽는다.
aliases: ["tembo/voxl", "voxl-server", "Voxl"]
metadata:
  type: tool
  repo: tembo/voxl
  homepage: https://github.com/tembo/voxl
  license: MIT
  tags: [데스크톱, Rust, 성능, 에이전트, 셀프호스팅]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-voxl]
  goals: [agent-ops, dev-workflow]
  use_when: "TURN·UDP 개방이 어려운 리버스 프록시·iframe 뒤의 무GPU 원격 VM·컴퓨터 유즈 에이전트 샌드박스에서 `noVNC`를 60 FPS로 대체하고 `/screenshot`·`/wait`·무재인코딩 `/record` API까지 단일 바이너리로 통합할 때."
  avoid_when: "패킷 손실이 큰 모바일·불안정 무선망(TCP HOL 블로킹), GPU 하드웨어 인코딩 게임 스트리밍(`Sunshine + Moonlight`), Linux Wayland, 개인 PC 원격 지원(`RustDesk`), 또는 컴파일된 바이너리의 MIT 재배포가 필수일 때(`libx264` GPL-2.0 링크)."
  install_risk: medium
  cost: "macOS ARM64 릴리즈 빌드 32.82초(바이너리 5.8 MB, 번들 JS 37 KB) · CLI 기동 4.49 ms · 2516×1626 라이브 `--stripes=1→4` 인코드 3.62→1.93 ms / Chrome 디코드 2.36→0.99 ms / 대역폭 1,247→1,426 kbps · `/screenshot` 16.4 ms · 유휴 CPU 0.00(인코딩 0건, 1회)"
  evidence: one-run
---

## Current picture

- `tembo/voxl`(v0.4.1, commit `cafffbd`, ★ 2,163, 포크 118, 오픈 이슈 42, 총 16,750줄)은 X11/Xvfb·macOS(`ScreenCaptureKit`)·Windows(`DXGI`) 데스크톱을 `libx264` H.264 단일 WebSocket으로 송출하고 37 KB 내장 WebCodecs 웹 클라이언트로 디코딩하는 Rust 단일 바이너리 서버다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Apple M4 Pro(macOS 27.2.1, 격리 Rust 1.100.1, Homebrew `x264 0.165.3222`·`opus 1.6.1`)에서 웹 클라이언트 `npm run check`(0오류), `cargo build --release`(32.82초, 5.8 MB 바이너리, CLI 기동 4.49 ms), `cargo test --release`(**22/22 통과**, 1.14초)를 직접 확인했다(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 내장 2560×1600 `encode_cost` 벤치마크(순정 Homebrew x264, 640×360 변경)에서 `X264_MBINFO_CONSTANT` 힌트만으로 1스레드 5.41→3.82 ms(-29.4%, 997 B 동일), 4스레드 슬라이스 벽시계 2.55→1.72 ms(-32.5%)·총 CPU 9.19→5.47 ms(**-40.5% CPU**) 절감을 직접 측정했다(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 라이브 macOS `ScreenCaptureKit`(1728×1117 pt → 자동 스케일 2516×1626) + Chrome WebCodecs 동일 조건 `--stripes=1/2/4/4+adaptive` 비교에서 `stripes=4`가 인코드 3.62→1.93 ms(-46.7%), Chrome 디코드 2.36→0.99 ms(-58.1%), 송신 지연 9.64→6.93 ms(-28.1%), H.264 레벨 L5.1→L4.2 하향을 달성했다(대역폭 1,247→1,426 kbps +14.4%, 1회). 단, `stripes ≥ 2`에서는 `POST /record/start`가 `409 Conflict`를 반환하며 시청자 0명일 때는 `captured: 0, encoded: 0, bytes: 0`이다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 에이전트 API E2E(`POST /record/start` 2.4 ms → `GET /screenshot` `X-Voxl-Seq` → WS 16B 빅엔디안 헤더+Annex-B NAL 파싱·`a,<id>` ACK·`--read-only` 5종 명령 화이트리스트 검증 → `GET /wait?region=…&since=28` 386.8 ms → `POST /record/stop` 4.5 ms VFR MP4 `ftyp@0→moov@32→mdat@971` + `ffprobe` 30프레임)와 보안 방어(401 기본 인증, 로그인 전단 DNS Rebinding·Origin 403, 심볼릭 링크 탈출 403, `0600` 자체 서명 `--tls`, `--read-only` 403)를 실증했다(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 가장 중요한 주의점: 소스는 MIT지만 GPL-2.0 `libx264`를 링크하므로 사내 서버·SaaS 내부 실행은 GPL-2.0 convey가 미발동하나 바이너리·컨테이너 이미지를 외부 배포할 때는 GPL-2.0 준수(소스·빌드 스크립트·고지)나 별도 프로세스 분리·대안 검토가 필요하며, Linux 기본 바인딩(`0.0.0.0`)·평문 HTTP·기본 `--files-root=$HOME`·`stripes ≥ 2` `/record` 409 제약을 운영 전에 반드시 확인해야 한다. [[cautions-low-2]] 499·500번. [source: 2026-12-06-voxl | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) TURN 서버·UDP 개방이 어려운 리버스 프록시·iframe 뒤의 무GPU 원격 VM이나 컴퓨터 유즈 에이전트 샌드박스에서 `noVNC`를 60 FPS로 대체하고 `/screenshot`·`/wait`·무재인코딩 `/record` API를 한 번에 쓸 때 추천한다(1회 실측, 2516×1626 라이브 디코드 1.1~1.6 ms·`/screenshot` 16.4 ms·유휴 인코딩 0건 검증). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- (판정) 패킷 손실이 큰 모바일·불안정 무선망(TCP HOL 블로킹), GPU 하드웨어 인코딩 게임 스트리밍(`Sunshine + Moonlight`), Linux Wayland, NAT 통과 개인 PC 원격 지원(`RustDesk`), 바이너리 MIT 재배포가 필수인 제품에는 비추천이다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- (판정) install_risk medium: 기본 128-bit 인증, macOS/Windows `127.0.0.1` 바인딩, DNS Rebinding·Origin·심볼릭 링크 차단이 기본 내장돼 있으나, Linux는 `0.0.0.0` 평문 HTTP가 기본이고 `--files-root` 기본값이 `$HOME`이며 `libx264` GPL-2.0 링크에 따른 배포 라이선스 주의가 필요하다. [[cautions-low-2]] 499·500번. [source: 2026-12-06-voxl | as-of: 2026-12-06]

## What it is

- OS 변경 사각형(`XDamage`+`MIT-SHM`, `SCStreamFrameInfoDirtyRects`, `DXGI DirtyRects`)을 16×16 매크로블록 힌트(`X264_MBINFO_CONSTANT`), 정지 300 ms 지역 선명화(`Refiner`, CRF 24→16), 에이전트 `/wait` 16×16 `Activity` 맵 세 곳에 재사용하는 아키텍처다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- x264는 `ultrafast`/`zerolatency`에 모션 탐색 `X264_ME_UMH`(범위 64)를 조합하고, 프레임 ACK 지연 기반 `RateCtl`(8→30 Mbps Slow Start, `queue_ms > 30 ms` 시 0.85배 감속), 드래그 블록화 방지 `MotionQuality`, 과부하 시에만 멀티스레드로 확장하는 `ThreadGovernor`(`--adaptive-threads`)를 얹는다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 단일 WebSocket(`TCP_NODELAY`, `ws.max_message_size = 64 MiB`) 위에서 16바이트 빅엔디안 비디오 헤더(`0x01`)·7종 바이너리 오피코드(`0x01`~`0x13`)와 콤마 구분 텍스트 제어 명령을 멀티플렉싱하며, `flow_ok` 캡처 게이트(`max_n` 3~40, `rtt + 120 ms`), `RateCtl`(`queue_ms > 30 ms` 시 0.85× 감속), `age > 4000 ms` 멈춘 클라이언트 키프레임 재동기화·`inflight > 600` 강제 종료(`{"t":"close"}`)의 3단계 백프레셔로 버퍼블로트를 차단한다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- `build.rs`가 `esbuild`로 웹 클라이언트 4개(`client.js` 31 KB, `worker.js` 4.8 KB, `audio.js` 889 B, `mic.js` 358 B)를 번들링해 Rust 바이너리에 `include_bytes!`로 내장하며 멀티 디스플레이 전환(`ds,<id>` + `hub.input_floor` 오입력 방지), 양방향 오디오/마이크, 모바일 `pointer: coarse` 터치 트랙패드, 드래그 업로드·텍스트/PNG 클립보드 동기화를 포함한다. Chrome은 `MediaStreamTrackGenerator`로 `<video class="stripe">`에 YUV를 직접 출력하고 그 외 브라우저는 `OffscreenCanvas 2D`로 폴백한다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Nix 빌드(`x264.nix`, `xvfb.nix`)는 `patches/x264/0001~0006`(상수 MB 직접 `P_SKIP`·변경 MB 입력 복사·Lowres 부분 필터링·AVX-512 64B 정렬, bit-exact 출력)와 `patches/xorg-server-xtest-scroll.patch`(부드러운 스크롤)를 제공한다. [source: 2026-12-06-voxl | as-of: 2026-12-06]

## How to run

- macOS 빌드·실행: `brew install x264 opus pkgconf esbuild && cargo install voxl-server` 후 `voxl --port=6901 --files-root=/tmp/voxl-share --read-only` 실행, 출력된 `http://localhost:6901/?token=<pw>&stats` 링크를 Chrome에서 연다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Linux X11/Xvfb: `nix-shell && cargo build --release` 또는 시스템 `x264`·`libyuv`·`opus`·`libpulse`·`esbuild` 설치 후 `DISPLAY=:1 voxl --port=6901` 실행(`--no-default-features`로 PulseAudio 제거·정적 musl 빌드 가능). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 원격 HTTPS: `voxl --addr=0.0.0.0 --tls`(자체 서명 PEM 자동 생성) 또는 `--tls-cert`/`--tls-key`, 혹은 앞단 TLS 프록시 + `--allowed-hosts=<host>` 설정. [source: 2026-12-06-voxl | as-of: 2026-12-06]

## Observed results

- 빌드·정적 검증(Apple M4 Pro, Node v24.16.0, 격리 Rust 1.100.1): `npm ci` 0.90초(6패키지, devDependencies npm audit critical 2건), `oxfmt` 134 ms(33파일 0오류), `oxlint` 14 ms(20파일 0경고/0오류), `tsc` 3종 0오류, `cargo build --release` 32.82초(5.8 MB, 비-Apple 동적 링크는 `libx264.165.dylib`·`libopus.0.dylib` 2개), `cargo test --release` 1.14초(**22/22 통과**), CLI 기동 10회 중앙값 `--version` 4.49 ms / `--help` 4.19 ms(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 내장 2560×1600 `encode_cost` 벤치마크(순정 Homebrew `x264 0.165.3222`, 640×360 변경, 100프레임): 1스레드 `no hints` 5.41 ms → `hints` 3.82 ms(-29.4%, 997 B 동일), 4스레드 `no hints` wall 2.55 ms / CPU 9.19 ms → `hints` wall 1.72 ms(-32.5%) / CPU 5.47 ms(-40.5%)(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 라이브 `ScreenCaptureKit`(2516×1626) + Chrome WebCodecs 4종 스트라이프 비교(각 265~267프레임, 8샘플 평균, 57.9~58.2 fps): `--stripes=1` 인코드 3.62 ms·디코드 2.36 ms·송신 9.64 ms·1,246.7 kbps(`avc1.42c033`, `/record/start` 200 OK), `--stripes=2` 인코드 3.98 ms·디코드 1.21 ms·1,342.2 kbps(`avc1.42c02a`, `/record/start` 409), `--stripes=4` 인코드 1.93 ms(-46.7%)·디코드 0.99 ms(-58.1%)·송신 6.93 ms·1,426.4 kbps(`avc1.42c02a`, `/record/start` 409), `--stripes=4 --adaptive-threads=true` 인코드 2.94 ms·디코드 1.13 ms·1,412.0 kbps(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 에이전트 API E2E·보안 실증: `POST /record/start`(2.4 ms) → `GET /screenshot`(16.4~48.9 ms, 2516×1626 PNG, `X-Voxl-Seq` 원자적 발행) → WS 16B 헤더+Annex-B NAL(`7:SPS`·`8:PPS`·`5:IDR`·`1:Non-IDR` ×3)·`a,<id>` ACK·`--read-only` 차단 → `GET /wait?region=0,0,400,300&idle=200&since=28`(386.8 ms, 정지 영역 202 ms) → `POST /record/stop`(4.5 ms, 837.5 KiB VFR MP4, `ftyp@0→moov@32→mdat@971`, `ffprobe` 30프레임 0.671s), 2초 `/record?seconds=2`(416.7 KiB, 116프레임), 비인증 `401`, 로그인 전단 DNS Rebinding·Origin `403`, `x-voxl-upload` 누락 `403`, `../../etc` `400`, `/etc/hosts` 심볼릭 링크 차단·ZIP 제외, `--tls` `0600` PEM 생성, `--read-only` 업로드 `403`(1회). [source: 2026-12-06-voxl | as-of: 2026-12-06]

## Limits and gotchas

- `--stripes ≥ 2`에서는 `src/record.rs:141`이 `409 Conflict`를 반환해 무재인코딩 `/record` API와 동시 사용할 수 없다. 또 녹화 영상에는 로컬 커서가 포함되지 않으며 녹화 중 화면 리사이즈가 일어나면 종료된다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- `http://127.0.0.1:<port>`는 브라우저 보안 컨텍스트가 아니어서 WebCodecs 클라이언트가 `Connecting…`에서 멈춘다. 로컬은 `http://localhost:<port>`, 원격은 `--tls` 또는 앞단 HTTPS 프록시가 필수다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Linux Wayland와 GPU 하드웨어 인코딩을 아직 지원하지 않으며, XDnD 원격 앱 직접 파일 드롭은 Linux/X11 전용이다. macOS에서는 디스플레이가 잠들면 프로세스가 종료되므로 상시 운영 시 `launchd KeepAlive`가 필요하다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Linux Xvfb + `patches/x264` 6종, Windows DXGI, 패킷 손실 WAN·모바일 망, `BlackHole` 가상 마이크 루프백, 다중 물리 모니터 Display 전환은 이번 검증에서 직접 실행하지 않았다. [source: 2026-12-06-voxl | as-of: 2026-12-06]

## Security and privacy

- 기본 128-bit 랜덤 비밀번호(상수 시간 비교 `same()`), `Host` IP/localhost 화이트리스트(DNS Rebinding 403), `Origin` 동일 출처 검사(403), 파일 루트 정규화 및 심볼릭 링크 탈출 차단(403), `x-voxl-upload` 커스텀 헤더 CSRF 방어, `--read-only` 서버 측 명령 allowlist(`READ_ONLY_COMMANDS`), `0600` 원자적 자체 서명 TLS(`tls.rs`)를 기본 제공한다. [source: 2026-12-06-voxl | as-of: 2026-12-06]
- Linux 기본 바인딩은 `0.0.0.0` 평문 HTTP이고 `--files-root` 기본값이 `$HOME` 전체이며 `?token=` URL에 비밀번호가 노출된다. 원격 노출 시 `--tls`·`--files-root` 제한·비밀번호 링크 관리가 필요하다. [[cautions-low-2]] 499·500번. [source: 2026-12-06-voxl | as-of: 2026-12-06]

## Use cases

- 컴퓨터 유즈 에이전트 샌드박스의 `noVNC`를 60 FPS로 교체하고 `/screenshot` → 액션 → `/wait?region=…&since=…` 루프 및 무재인코딩 `/record` 리플레이를 결합(macOS 로컬 API 전 과정 실증). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- (아이디어) TURN/UDP가 막힌 사내 리버스 프록시나 대시보드 iframe 안에 `--allowed-hosts`·`--allowed-origins`로 원격 VM 데스크톱을 임베드(미들웨어 403/200 분기 실증). [source: 2026-12-06-voxl | as-of: 2026-12-06]
- 로컬 Mac·Windows 화면을 SSH 포트 포워딩이나 `tailscale serve`로 뷰어 앱 없이 브라우저에서 공유(macOS 라이브 스트리밍·`--read-only`·`--tls` 실증). [source: 2026-12-06-voxl | as-of: 2026-12-06]

## Related

- [[agent-orchestration]], [[agent-egress]]. [source: 2026-12-06-voxl | as-of: 2026-12-06]
