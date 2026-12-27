---
name: tern
description: Chromium·WebView 없이 자체 Rust UI 스택(StencilKit, 100개 크레이트·254만 줄)으로 백그라운드 세션 데몬, Luau JIT 듀얼-하프 플러그인, 13종 네이티브 블록, 73종 커맨드 렌즈, 포스트 양자 QUIC 메시, WebAssembly+WebGPU 브라우저·iOS·Android 연속 실행을 통합한 MIT 오픈소스 멀티플렉싱 터미널(stencil-hq/tern, 공식 사이트 stencil.so/tern — tern.build는 타사 동명 프로젝트). Electron 없는 에이전트 워크스페이스 터미널이나 세션 영속성·Luau 플러그인·7종 터미널 비교가 필요할 때 읽는다.
aliases: ["Tern", "stencil-hq/tern", "stencil.so/tern", "StencilKit", "Tern Surface Protocol", "tern-plugins", "tern web serve"]
metadata:
  type: tool
  repo: stencil-hq/tern
  homepage: https://stencil.so/tern
  license: MIT
  tags: [터미널, AI, 에이전트, 성능, 플러그인, 데스크톱]
  status: tried
  last_verified: 2026-12-27
  sources: [2026-12-27-tern]
  goals: [agent-ops, dev-workflow]
  use_when: "Electron 메모리 부담 없이 MIT 오픈소스 네이티브 터미널 안에서 재부팅·SIGKILL 뒤에도 스크롤백이 살아남는 세션 데몬, omp·ACP 에이전트 채팅, Git·에디터·SQLite·칸반 13종 블록, Luau JIT 플러그인, iOS·Android·WebGPU 멀티 디바이스 연속 실행을 통합해 쓸 때."
  avoid_when: "git worktree별 PR 리뷰·diff 줄 메모·브라우저 Design Mode·예약 봇 오케스트레이션이 핵심일 때(orca 쪽), 최소 디스크·메모리 순수 단말이나 초저대역폭 SSH 텍스트 세션이 필요할 때(Ghostty + tmux/herdr TUI), 또는 폐쇄망 브라우저에서 수 MB 이하 경량 웹 터미널을 띄워야 할 때(Tern Wasm은 40.1 MiB Brotli)."
  install_risk: low
  cost: "macOS v1.0.4 공증 번들 398 MB(단일 바이너리 335.2 MiB) · 유휴 데몬 55.1 MiB / 4-pane 데몬 66.6 MiB(+zsh 4개 90.8 MiB) / 헤드리스 Metal GUI 211.5 MiB RSS(GPU 5.78 MiB) · 웹 Wasm 40.1 MiB Brotli(원본 117.1 MiB) · 무료 MIT (1회)"
  evidence: one-run
---

## Current picture

- `stencil-hq/tern`(v1.0.4 `9f6b5a5` / `main` `a429c8ff2`, MIT, 스타 3,363, 포크 374, 오픈 이슈 855)은 `lib/` 84개 + `app/` 15개 + `sdk/rust` 1개 총 100개 워크스페이스 크레이트, Rust 3,966파일 2,546,243줄 규모의 네이티브 멀티플렉싱 터미널이다. 공식 사이트는 `stencil.so/tern`이며, `tern.build`는 타사(`Shubham-1994/homebrew-tern`)의 동명 프로젝트다([[cautions-low-3]] 580번). [source: 2026-12-27-tern | as-of: 2026-12-27]
- 공식 `Tern-1.0.4-macos-arm64.zip`(141.9 MB)은 `SHA256SUMS.txt` 일치, `Developer ID Application: Can Boluk (VTLHGQC72S)` 서명, `Notarization Ticket=stapled`, `spctl accepted`를 통과했다. `install.sh`는 RSA 공개키 핀·`openssl` 매니페스트 서명 검증·다운그레이드 하한(`0.9.60`)을 적용한다. Python SDK(`pytest` 193/193)와 TypeScript SDK(`bun test` 116/116) 테스트 309건이 전수 통과했다(1회). [source: 2026-12-27-tern | as-of: 2026-12-27]
- 격리 데몬(`TERN_CONFIG_DIR`·`TERN_DAEMON_SOCKET`) 실측 결과 유휴 55.1 MiB, 2탭 4-pane 66.6 MiB(+zsh 4개 90.8 MiB), 헤드리스 Metal GUI(`tern serve`, 1,021 DOM 노드) 211.5 MiB RSS·GPU 5.78 MiB였다. `tern daemon stop`은 물론 `kill -9` 크래시 뒤에도 `daemon.sock.state`(1,973 B)와 페인 스냅샷(~1.9 KB/pane)으로 중첩 분할·3개 CWD·한글 UTF-8·82줄 스크롤백이 100% 복원됐고, `tern wait --until exit`는 종료 코드 `7`을 그대로 반환했다(1회). [source: 2026-12-27-tern | as-of: 2026-12-27]
- `app/tern/src/daemon/server/successor.rs`는 무중단 업그레이드 시 `TDS1` 프로토콜로 최대 65,536개 FD를 신 데몬에 `SCM_RIGHTS` 인계하고, macOS에서는 자식 프로세스의 TCC 권한 상속을 유지하는 최소 `Reaper` 모드로 내려앉는다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- Luau 플러그인 실측에서 네이티브 JIT 활성(`jit: true`), `io`·`os.execute` 제거, 무한 루프 호스트 훅의 2,000 ms 강제 차단과 5초 백오프 정지(`paused_ms=5000`)를 확인했다(1회). 단, 서명·권한 프롬프트 없이 사용자 전권(`tern.fs`·`tern.process.run`·`tern.fetch`·`cx:run`)을 행사하므로 커밋을 고정해 로컬 설치해야 한다([[cautions-medium-3]] 579번). [source: 2026-12-27-tern | as-of: 2026-12-27]
- `tern web serve`(49.5 MiB RSS)는 256-bit 랜덤 토큰·`no-referrer`·SRI `sha256` 핀을 적용하지만, 브라우저 Wasm이 40.1 MiB Brotli(원본 117.1 MiB)이며 기본값으로 `build.stencil.so`에서 내려받아 폐쇄망에서는 `--assets DIR`가 필수다([[cautions-low-3]] 580번). [source: 2026-12-27-tern | as-of: 2026-12-27]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Electron 없이 네이티브 속도·세션 영속성·리치 워크스페이스 블록·멀티 디바이스 연속 실행을 한 번에 원하는 개발자에게 도입 가치가 높다: Apple 공증 통과, 4-pane 데몬 66.6 MiB / 헤드리스 GUI 211.5 MiB([[orca]] 앱 코어 1,041.2 MB 대비 1/5), `SIGKILL` 뒤에도 스크롤백 100% 복원, Luau JIT 2,000 ms 예산 격리를 실측했다(1회). [source: 2026-12-27-tern | as-of: 2026-12-27]
- (판정) git worktree 1급 관리·diff 줄 메모·PR·브라우저 Design Mode·봇 자동화는 [[orca]]가, 20 MB 미만 SSH 텍스트 멀티플렉싱은 [[herdr]] TUI·tmux가, 순수 터미널 최저 지연은 Ghostty가 낫다. Tern은 `tmux -CC` 제어 모드와 Ghostty 키·테마 가져오기로 점진 전환을 지원한다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- (판정) install_risk low: MIT 라이선스, Apple Developer ID 서명·공증·Stapled, `install.sh` 내장 RSA 공개키 핀·`0.9.60` 다운그레이드 하한, 포스트 양자 `Ed448+ML-DSA-44` QUIC 인증을 갖췄다. 단, 서드파티 Luau 플러그인은 사용자 전권 실행 모델이므로 코드 검토와 커밋 고정이 필수다([[cautions-medium-3]] 579번). [source: 2026-12-27-tern | as-of: 2026-12-27]

## What it is

- **StencilKit(84개 `lib/*` 크레이트):** Retained DOM(`lib/ui`), 349개 CSS 속성(`lib/css`), Taffy 기반 레이아웃(`lib/layout`), `harfrust` 텍스트 셰이핑(`lib/text`), 41개 WGSL 셰이더를 `naga 30.0.1`로 번역하는 5종 GPU 백엔드(`lib/gfx`: Metal, D3D11, Vulkan, OpenGL, WebGPU). [source: 2026-12-27-tern | as-of: 2026-12-27]
- **세션 데몬과 `TDS1` 업그레이드:** 사용자별 단일 데몬이 모든 PTY와 압축 스크롤백을 소유하고, `daemon.sock.state`·`daemon.sock.panes/*`에 주기적 스냅샷을 저장한다. `OSC 7501`(상태)·`OSC 7577`(재개 레코드)·`tmux -CC`·kitty 프로토콜을 지원한다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- **Surface Protocol·ACP·13종 블록·73종 렌즈:** PTY 인밴드 `ESC _ tsp;…`로 카드·테이블·Mermaid·TeX·diff를 그리며 4종 SDK(Rust·Python·Go·TypeScript)를 제공한다. `omp` 네이티브와 Claude Code·Codex·Copilot·Antigravity ACP 채팅, Git(`gitoxide`), Rope+LSP+Vim 에디터, SQLite/Parquet, `TODO.md` 칸반, 무한 캔버스, 노트북, 화면 공유 블록을 내장한다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- **Luau 듀얼-하프 플러그인과 포스트 양자 QUIC 메시:** Host Half(2 s)·Window Half(50 ms / 4 ms)·Restricted UI(`[ui.<name>]`) 3계층, VM당 256 MiB 제한, 데스크톱 릴리스 JIT. 원격은 32 B 시드에서 파생한 `Ed448+ML-DSA-44`(2,534 B 하이브리드 서명) QUIC UDP 8376 + Stencil Relay→직접 홀펀칭 전환 + iOS Live Activity·Android·WebGPU 클라이언트를 제공한다. [source: 2026-12-27-tern | as-of: 2026-12-27]

## How to run

- 공식 설치(RSA 매니페스트 서명 검증): `curl -fsSL https://stencil.so/tern.sh | sh` (또는 GitHub Releases `Tern-1.0.4-macos-arm64.zip` + `SHA256SUMS.txt` 직접 검증) [source: 2026-12-27-tern | as-of: 2026-12-27]
- 격리 데몬·CLI 제어: `export TERN_CONFIG_DIR=/tmp/tern-lab/cfg TERN_DAEMON_SOCKET=/tmp/tern-lab/daemon.sock && tern daemon & && tern new session lab --cwd "$PWD" --json` [source: 2026-12-27-tern | as-of: 2026-12-27]
- 헤드리스 시나리오 렌더링: `STENCIL_FIXTURE_ROOT=<repo>/app/tern tern shot split fleet-thread-omp git-diff --size 1280x800@2 --theme light` [source: 2026-12-27-tern | as-of: 2026-12-27]

## Observed results

- 코드베이스·바이너리(1회): 100개 크레이트 Rust 2,546,243줄, `Tern.app` 398 MB(`MacOS/tern` 335.2 MiB, `Tern Tray.app` 47 MB), `spctl accepted (Notarized Developer ID)`, Python SDK `pytest` 193/193 PASS(4.55 s), TypeScript SDK `bun test` 116/116 PASS(5.98 s). [source: 2026-12-27-tern | as-of: 2026-12-27]
- 데몬·크래시 복구·메모리(1회): 유휴 55.1 MiB, 4-pane 66.6 MiB(+zsh 4개 90.8 MiB), `tern serve` 헤드리스 Metal GUI 211.5 MiB(1,021 노드, GPU 5.78 MiB, 6패스 15드로우, encode 0.091 ms). `daemon stop`과 `kill -9` 뒤 4-pane 중첩 분할·3개 CWD·한글 UTF-8·82줄 스크롤백 100% 복원, `tern wait --until exit` 종료 코드 `7` 전파 확인. [source: 2026-12-27-tern | as-of: 2026-12-27]
- Luau·WebGPU 실측(1회): `dirvars`·`jsonx`·`terraform` 3종 동시 로드 시 `jit: true`·67.2 MiB RSS, `tern.d.luau` 3,500줄 생성. 커스텀 `budget-probe`에서 `io=false, os.execute=false`와 2,000 ms 인터럽트→`paused_ms=5000` 실측. `tern web serve`(49.5 MiB RSS)의 `stencil_tern_web_bg.wasm`은 117.1 MiB 원본 / 40.1 MiB Brotli 전송. [source: 2026-12-27-tern | as-of: 2026-12-27]

## Limits and gotchas

- `tern.build`는 Stencil Labs의 공식 사이트(`stencil.so/tern`)가 아니라 타사 동명 프로젝트(`Shubham-1994/homebrew-tern`)다([[cautions-low-3]] 580번). [source: 2026-12-27-tern | as-of: 2026-12-27]
- Luau VM 샌드박스는 버그·무한 루프 격리용이며 호스트·윈도 반쪽은 사용자 전권을 가진다. `tern plugin install github.com/…`은 커밋을 고정하지 않는다([[cautions-medium-3]] 579번). [source: 2026-12-27-tern | as-of: 2026-12-27]
- 단일 번들 398 MB, 브라우저 Wasm 40.1 MiB Brotli(기본 CDN 로드, 폐쇄망 `--assets DIR` 필수), 소스 빌드는 `nightly-2026-12-13` 필수(안정판 `rustc 1.97.1`에서 `profile-rustflags`·`trim-paths` 거절), 공개 3주 차 기준 오픈 이슈 855건. [source: 2026-12-27-tern | as-of: 2026-12-27]

## Security and privacy

- 공식 macOS 릴리스는 Apple Developer ID 서명·공증·Stapled 통과, `install.sh`는 내장 RSA 공개키 핀·`0.9.60` 하한·SHA-256·크기 검증을 수행한다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- 데몬 소켓(`daemon.sock`)과 상태 파일(`daemon.sock.state`, `daemon.sock.panes/*`)은 모두 `0600` 권한으로 격리되며, 원격 QUIC은 `Ed448+ML-DSA-44` 하이브리드 키 + TLS Exporter 바인딩 SSH 증명 + `access.toml` 정책을 적용한다. [source: 2026-12-27-tern | as-of: 2026-12-27]
- Luau 플러그인 비밀값은 `tern.secrets`를 통해 플러그인별 키체인 계정으로 분리되지만, `tern.kv`·`plugin-data`는 평문 파일이며 호스트·윈도 반쪽의 `tern.fs`·`tern.process.run`·`cx:run`은 권한 게이트가 없다([[cautions-medium-3]] 579번). [source: 2026-12-27-tern | as-of: 2026-12-27]

## Use cases

- 격리 세션 데몬과 `tern new/split/run/wait/capture` CLI로 크래시·재부팅에도 스크롤백이 유지되는 다중 페인·에이전트 작업 허브를 운영한다(직접 실행). [source: 2026-12-27-tern | as-of: 2026-12-27]
- `tern plugin types`(3,500줄 `tern.d.luau`)와 `host.luau`로 팀 전용 CLI 출력을 표·배지로 바꾸는 커맨드 렌즈 플러그인을 개발한다(직접 실행). [source: 2026-12-27-tern | as-of: 2026-12-27]
- `tern remote setup`·`tern remote pair`로 원격 Linux 서버의 에이전트 세션을 Mac·iPhone·브라우저에서 연속 제어한다(아키텍처·CLI 확인). [source: 2026-12-27-tern | as-of: 2026-12-27]

## Related

- [[orca]] — Electron 기반 에이전트 데스크톱 ADE(1,041.2 MB 코어). git worktree·PR·브라우저 Design Mode·봇 자동화와 대비.
- [[rex]] — `libghostty` 기반 비공개 네이티브 터미널(336.6 MB, 서버 재시작 시 스크롤백 초기화).
- [[herdr]] — Rust 경량 에이전트 멀티플렉서(TUI 19.8 MB, GPUI 앱 211.4 MB).
- [[gpui]] — Zed의 Rust GPU UI 프레임워크(`bench/perf`에서 StencilKit과 직접 비교).
- [[demolab]] — 본 분석에서 1차 소스 검증·무키 인라인 SVG·2배율 픽셀 대비 QA 기법 출처.
