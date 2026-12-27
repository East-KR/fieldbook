---
name: mistral-vibe
description: 모델 가중치를 동결한 채 도구 실행·3중 결정적 오류 복구·내장 V8 Programmatic Tool Calling·적응형 압축 하네스만 개편해 Mistral 5 Nano의 Coding Agent Index를 31→42(+11점)로 끌어올린 Apache-2.0 오픈소스 CLI 코딩 에이전트(mistralai/mistral-vibe v3.2.9, 41cad90b). Rust 결정적 코어(_native.abi3.so 58 MB), 11개 압축 도구 표면과 500도구 온디맨드 탐색, tree-sitter 셸 비밀 덤프 차단기, Claude Code·Codex·Pi·claw-code·Harness² 비교가 필요할 때 읽는다.
aliases: ["Mistral Vibe", "mistral-vibe", "mistralai/mistral-vibe", "vibe-rs", "mistralai-vibe-harness", "mistralai-unified-harness", "run_typescript", "search_tool_functions"]
metadata:
  type: tool
  repo: mistralai/mistral-vibe
  homepage: https://mistral.ai/
  license: Apache-2.0
  tags: [AI, 에이전트, 터미널, 코드 모드, 에이전트 보안, Rust]
  status: tried
  last_verified: 2026-12-27
  sources: [2026-12-27-mistral-vibe]
  goals: [agent-ops, dev-workflow, agent-safety, context-cost]
  use_when: "Mistral 5 Nano/Flash 등 저비용 소형 MoE 코딩 에이전트를 실전 운용하거나, 사내 커스텀 코딩 에이전트 런타임에 Apache-2.0 Rust 결정적 상태 머신·3중 오류 복구(텍스트 툴콜·출력 절단·반복 실패 차단)·내장 V8 PTC·적응형 r×4/3 압축·tree-sitter 셸 비밀 차단을 참고·이식할 때."
  avoid_when: "V8·Rust 툴체인 의존성 없는 초경량 4도구 CLI를 원할 때(Pi Coding Agent 적합), 기본 활성 OS 커널 샌드박스나 상용 플러그인 마켓플레이스가 최우선일 때(Codex·Claude Code 검토), 또는 런타임 대신 프롬프트·스킬·스크립트 표면만 자동 진화하려 할 때(Harness² 적합)."
  install_risk: low
  cost: "uv sync --group dev 147패키지 1m 58s(_native.abi3.so 58 MB), vibe-rs(37 MB) 1m 27s 빌드 · pytest 34,333건 중 핵심 4스위트 15,917 PASS(E2E 40/40 32.38s) · Rust benchmark-engine inspect 0.090 μs / checkpoint 0.339 μs / 500도구 best_match p95 3.464 ms · vibe -p 로컬 모의 E2E 2.58s(외부 API 키 0)"
  evidence: one-run
---

## Current picture

- `mistralai/mistral-vibe` v3.2.9(커밋 `41cad90b`, Apache-2.0, 스타 5,781, 포크 872, 오픈 이슈 475)는 총 1,333,151줄(`harness/core/src` Rust 114,712줄 + `vibe/cli-rust/src` Rust 155,328줄 + `harness/runtimes/python` 104,959줄 + `vibe/` 331,403줄 + `tests/` 626,749줄) 규모의 4계층 코딩 에이전트 플랫폼이다(ADR 0002 단일 실행 소유자). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 1차 출처(Artificial Analysis Coding Agent Index v2.1 = FrontierCode-AA 2.0 + Terminal-Bench 4.1 + SWE-Atlas-QnA-AA): 모델 가중치를 동결한 채 Vibe 하네스만 개편해 Mistral 5 Nano(95.2B/6.7B 활성 MoE, 1M, $0.105/$0.30)가 **31 → 42(+11점)**, Mistral 5 Flash(422B/24B 활성 MoE, 1M, $0.21/$0.60)가 **43 → 47(+4점)**으로 상승했고 두 모델 간 격차가 12점에서 5점으로 줄었다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- `git log` 추적 결과 `v3.2.2`(12-09 `compaction/context.rs` +414L) → `v3.2.4`(12-15 `text_tool_call_recovery.rs` +494L, V8 +317L, `round_deadline.rs` +161L) → `v3.2.5`(12-18 V8 +509L, `orchestration.rs` +185L) → `v3.2.8`(12-22 Mistral 5 `known_models.py` 1M·`picks_own_sampling=True`·압축 HTTP 400 수정, `tool_discovery` +266L) → `v3.2.9`(12-23 서브에이전트 +264L, `_shell_command_policy` +205L)에 핵심 개편이 집중됐다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- Apple M4 Pro 격리 환경 실측: `pytest --collect-only` 34,333건 중 핵심 4스위트 15,917건 통과(`e2e` 40/40 포함), Rust 릴리스 `benchmark-engine` 조회 0.090 μs·체크포인트 0.339 μs·14스레드 apply 0.041 ms, `benchmark-tool-discovery`(500도구) `best_match` p95 3.464 ms·`details` 8.9 μs, PyO3 `_native.HarnessSession`(58 MB) 6대 시나리오 전수 확인, `vibe -p` 127.0.0.1 모의 서버 E2E 2.58초(`calc.py` 실제 수정, 11도구 16,781 B, 시스템 프롬프트 21,237자, `export.json` 9,435 tok)를 검증했다(1회). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 주의: 공개 GitHub 미러에 `harness/core/tests/fixtures/checkpoints/` JSON 파일 6종이 누락돼 `cargo test`가 컴파일되지 않으며, ADR 0024 OS 샌드박스(Seatbelt/bwrap)는 `experimental_enable_sandbox` 뒤 기본 OFF 상태이고 macOS `/private/tmp` 경계에서 도구·샌드박스 테스트 5건이 실패했다([[cautions-low-3]] 581·582번). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 소형·중형 MoE(Mistral 5 Nano/Flash 등)로 저비용 코딩 에이전트를 돌리거나, 자체 에이전트 런타임에 Apache-2.0 레퍼런스 구현(3중 결정적 오류 복구, 16 MiB V8 `run_typescript`, `r × 4/3` 적응형 압축, `tree-sitter` 셸 비밀 차단)을 이식하려는 팀에 적극 권장한다(1회 실측). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- (판정) 극소 4도구·1,000토큰 미만 프롬프트를 원하는 프런티어 모델 사용자는 Pi Coding Agent, 상용 플러그인·훅 생태계는 [[claude-code]], 기본 활성 OS 샌드박스는 [[codex]], 프롬프트·스킬·스크립트 표면 자동 진화는 [[harness2]]와 보완 결합하는 편이 낫다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- (판정) install_risk low: Apache-2.0 라이선스, `tree-sitter-bash` 닫힌 세계 비밀 덤프 차단(12/12 정밀 판정), Smart Approve 프롬프트 인젝션 격리·10초 fail-closed, 헤드리스 무키 모의 실행 지원을 확인했다. 다만 OS 샌드박스가 기본 OFF이고 공개 미러에 Rust 테스트 픽스처 6종이 빠져 있다([[cautions-low-3]] 581·582번). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## What it is

- **4계층 소유권 분리 (ADR 0002):** Rust `mistralai-unified-harness` 코어(I/O 없는 22커맨드 결정적 상태 머신, PyO3/NAPI 바인딩) → Python `mistralai_vibe_local_harness` 런타임(`known_models.py`, Smart Approve, append-only 세션 저널) → 공유 `vibe.app_server`(NDJSON JSON-RPC 2.0, MCP, OS 샌드박스) → `vibe-rs` Rust TUI(Ratatui, 단방향 `Action→reduce→Effect`) 및 `vibe-acp` IDE 어댑터. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- **3중 결정적 오류 복구 (`harness/core/src/core/features/`):** `text_tool_call_recovery.rs`(494L, 코드 펜스 제외 후 9마커·JSON·접두사형 탐지, 미커밋 폐기 최대 3회 재시도), `output_limit_recovery.rs`(215L, `CutOffAt::{Reasoning, ToolCall, Answer}` 3분기 맞춤 지시), `repeated_tool_failure.rs`(435L, JSON 키 순서 정규화·병렬 배치·V8 내부 포함 연속 실패 중단). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- **내장 V8 PTC & 온디맨드 도구 탐색:** `code_mode/v8.rs`(6,062L, `deno_core 0.409` + `deno_ast 0.53.3`, 4~16 MiB 힙·ArrayBuffer 16 MiB·`MAX_LIVE_ISOLATES=1`·승인 대기 중 `ProgramClock` 일시정지) + `search_tool_functions`(500도구 p95 3.46 ms)로 상시 도구 표면을 11개(16.8 KB)로 유지. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- **대형 출력 스필 & 적응형 압축:** `large_output`이 10K tok(하드 상한 25K tok) 초과 응답을 세션 파일로 스필하고 `type_inference.rs`(배열 15건·깊이 8·키 60개 상한)로 `export interface Output` TypeScript 선언을 첨부하며, `compaction/overflow.rs`가 `context_overflow` 시 보정 계수 `r × 4/3`을 자동 학습해 압축을 재피팅한다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## How to run

- 격리 설치: `git clone --depth 150 https://github.com/mistralai/mistral-vibe.git && cd mistral-vibe && uv sync --group dev` [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- Rust 릴리스 벤치마크: `(cd harness/core && cargo run --release --features benchmark --bin benchmark-engine && cargo run --release --features benchmark --bin benchmark-tool-discovery)` [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 무키 E2E 계약 테스트 및 헤드리스 실행: `.venv/bin/pytest tests/e2e/test_mock_server.py tests/e2e/test_programmatic_headless_contract.py -q` 및 `vibe -p "<prompt>" --output json --output-dir <dir> --max-price <usd> --time-limit <sec>` [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## Observed results

- 코드·빌드·테스트(1회, Apple M4 Pro): 총 1,333,151줄, `uv sync --group dev` 147패키지 1m 58s(`_native.abi3.so` 58 MB), `vibe-rs` 37 MB 1m 27s 빌드. `pytest --collect-only` 34,333건(46.89s), 4개 스위트 15,917 PASS(`tools+core+permissions` 11,660 PASS / 5 FAIL, `backend_contract` 2,966 PASS / 1 TIMEOUT, `smart_approve+approvals+facts` 1,251 PASS, `e2e` 40/40 PASS). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- Rust 릴리스 마이크로벤치마크(1회, 무경합): `benchmark-engine`(100세션·14스레드·10,000조회) create 0.623 ms, inspect 0.090 μs, checkpoint 0.339 μs, restore 0.528 ms, concurrent_apply 0.041 ms, close 0.109 ms(누수 0); `benchmark-tool-discovery`(500도구) render p50 0.745 ms(p95 0.814 ms), `best_match` p50 3.377 ms(p95 3.464 ms < 10 ms), `details` p50 8.7 μs(p95 8.9 μs). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- PyO3 `_native.HarnessSession` 6대 시나리오(1회): ① 텍스트 툴콜 폐기·피드백 주입 및 코드펜스 수락(오탐 0), ② 출력 한도 절단 3분기(`Reasoning`/`ToolCall`/`Answer`) 맞춤 피드백, ③ JSON 키 순서·공백 변형 3회차 `repeated_tool_failure` 중단, ④ 160건 JSON(20,675B/29,327B) → 파일 스필 영수증 1,736B(-91.6%), ⑤ V8 `Promise.all` 1턴 2병렬 `provided_tool_call` 발행, ⑥ `context_overflow` 후 `estimate_correction r = 1.3333333333333333` 자동 학습. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 헤드리스 E2E & 셸 보안 매트릭스(1회): `vibe -p` 127.0.0.1 모의 서버 2.58초 exit 0(`calc.py` 실제 수정, 11도구 16,781 B, 시스템 프롬프트 21,237자, 1단계 HTTP 38,650 B, `export.json` 9,435 tok). `_shell_secret_dumps` 12명령 중 `cat .env`·`head -n 80 .env`·`cat ~/.git-credentials`·`git diff .env`·`cd .git && cat config` HOLD, `.env.example`·`head -n 20 .env`·`grep -n API_KEY .env` 허용. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## Limits and gotchas

- 공개 미러에 `harness/core/tests/fixtures/checkpoints/` JSON 파일 6종이 누락돼 `cargo test`가 그대로 컴파일되지 않는다([[cautions-low-3]] 581번). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- ADR 0024 로컬 OS 샌드박스(Seatbelt/bubblewrap)는 `experimental_enable_sandbox` 플래그 뒤 기본 OFF 상태이며 macOS `/tmp → /private/tmp` 환경에서 `test_jq_reads_outside_the_workspace_ask`(4건)와 `test_protected_paths_outside_writable_ones_follow_a_blocked_default`(1건)가 실패했다([[cautions-low-3]] 582번). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- `backend = "generic"`으로 `mistral-5-nano`를 연결하면 와이어에 `temperature`가 포함될 수 있으며, V8·Ratatui 내장으로 네이티브 휠(58 MB)과 CLI 바이너리(37 MB) 크기가 크다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## Security and privacy

- `tree-sitter-bash` 기반 `_shell_secret_dumps.py`(2,656L) + `_shell_command_policy.py`(2,455L) 닫힌 세계 정책으로 `.env`, `.git-credentials`, `.netrc`, `git config`, `VIBE_HOME` 로그·히스토리 전체 출력을 차단한다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- Smart Approve는 도구 인자(3,000자)와 현재 사용자 메시지(2,000자)만 격리 전달하며 10초 타임아웃·오류 시 fail-closed(`PROMPT`)로 동작한다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- ADR 0024 OS 샌드박스 활성화 시 `.git`·`.vibe`·`.agents`가 읽기 전용으로 잠기고, 샌드박스 밖 실행(`bash_outside_sandbox`)은 자동 승인·Smart Approve가 허가할 수 없으며 헤드리스에서는 무조건 거부된다. [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## Use cases

- Mistral 5 Nano/Flash 등 저가 소형 MoE 코딩 에이전트 실전 운용(Mistral 네이티브 백엔드 + `--max-price`·`--time-limit` 예산 제어). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 자체 에이전트 런타임에 3중 오류 복구·16 MiB V8 PTC·`r × 4/3` 적응형 압축·`tree-sitter` 셸 비밀 차단 패턴 이식(직접 실행). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]
- 로컬 `127.0.0.1` 모의 서버 + `vibe -p --output-dir export.json`으로 무키 CI 회귀 검증(직접 실행). [source: 2026-12-27-mistral-vibe | as-of: 2026-12-27]

## Related

- [[harness2]] — 같은 "모델 가중치 고정 + 하네스 개편" 명제를 자동 표면 진화(Propose–Probe–Compose)로 푸는 상호 보완 도구.
- [[claw-code]] — 평면 57개 도구(20.3 KB) 대 Vibe 11개 도구(16.8 KB) 및 무키 모의 서버 E2E 패턴 비교.
- [[claude-code]] — 상용 호스트 CLI의 훅·플러그인·실험 Code Mode(REPL)와 비교.
- [[codex]] — Rust CLI·네이티브 OS 샌드박스·개발 중 V8 `code_mode`와 비교.
- [[code-mode]] — V8 Isolate 기반 Programmatic Tool Calling(`run_typescript`) 계보.
- [[demolab]] — 본 분석의 1차 소스 검증·무키 인라인 SVG·2배율 시각 QA 방법론 출처.
