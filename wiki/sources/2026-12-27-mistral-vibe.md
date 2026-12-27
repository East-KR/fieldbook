---
name: 2026-12-27-mistral-vibe
description: "원문 글: Mistral Vibe 하네스 해부, 모델 가중치 동결로 Mistral 5 Nano 점수를 11점 끌어올린 구조. 모델 가중치를 바꾸지 않고 도구 실행·오류 복구·컨텍스트 압축 하네스만 개편해 Mistral 5 Nano의 Coding Agent Index 점수를 11점 끌어올린 오픈소스 CLI 코딩 에이전트 Mistral Vibe의 내부 구조를 코드와 직접 실행으로 해부했습니다."
metadata:
  type: "article"
  title: "Mistral Vibe 하네스 해부, 모델 가중치 동결로 Mistral 5 Nano 점수를 11점 끌어올린 구조"
  date: "2026-12-27"
  repo: "mistralai/mistral-vibe"
  tags: ["AI", "에이전트", "터미널", "코드 모드", "에이전트 보안", "Rust"]
  reading_minutes: 28
  byline: "github.com/mistralai/mistral-vibe 읽는 데 28분 v3.2.9 (41cad90b)"
  human_page: "../../site/2026-12-27-mistral-vibe.html"
---

# Mistral Vibe 하네스 해부, 모델 가중치 동결로 Mistral 5 Nano 점수를 11점 끌어올린 구조

모델 가중치를 바꾸지 않고 도구 실행·오류 복구·컨텍스트 압축 하네스만 개편해 Mistral 5 Nano의 Coding Agent Index 점수를 11점 끌어올린 오픈소스 CLI 코딩 에이전트 Mistral Vibe의 내부 구조를 코드와 직접 실행으로 해부했습니다.

## 요약

모델 가중치를 바꾸지 않고 도구 실행·오류 복구·컨텍스트 압축 하네스만 개편해 Mistral 5 Nano의 Coding Agent Index 점수를 11점 끌어올린 오픈소스 CLI 코딩 에이전트 Mistral Vibe의 내부 구조를 코드와 직접 실행으로 해부했습니다.

**판정: 소형 MoE 운용·오픈소스 하네스 레퍼런스로 도입 권장** Rust 결정적 상태 머신 코어(`_native.abi3.so` 58 MB) 안에 3중 오류 복구, 16 MiB V8 `run_typescript`, 500도구 3.46 ms 탐색, `r × 4/3` 압축, `tree-sitter` 비밀 차단을 담아 소형 MoE의 한계를 런타임에서 흡수합니다. 공개 미러의 Rust 픽스처 6종 누락과 OS 샌드박스 기본 OFF만 감안하면 오픈소스 하네스 레퍼런스로 가치가 높습니다.

### 격리 환경 5단계 코드 해부·마이크로벤치마크·무키 E2E 검증 흐름

1. **벤치마크·git 추적**: Coding Agent Index Nano 31→42(+11점)·Flash 43→47(+4점)과 `v3.2.2→v3.2.9` 커밋을 대조했습니다.
2. **빌드·테스트 실측**: `uv sync`·`vibe-rs`(37 MB) 빌드 후 `pytest` 34,333건 중 15,917건 통과와 누락 픽스처 6건을 확인했습니다.
3. **Rust 코어 6시나리오**: PyO3 `_native.HarnessSession`으로 3중 복구·V8 병렬 호출·91.6% 스필·`r=4/3` 압축을 실측했습니다.
4. **와이어·보안 실측**: `vibe -p` 모의 E2E(2.58초, 11도구 16.8 KB)와 `_shell_secret_dumps` 12명령 매트릭스를 검증했습니다.
5. **6종 하네스 비교**: Claude Code·Codex·Pi·`claw-code`·`Harness²`와 구조·도구 계약·복구 철학을 비교했습니다.

### 모델 가중치 동결로 Mistral 5 Nano가 +11점(31→42) 뛴 이유는 4계층 Rust 코어에 있습니다

`mistralai/mistral-vibe` v3.2.9는 Rust 결정적 코어(114.7K LOC, `_native.abi3.so` 58 MB), Python 런타임(105.0K LOC), 공유 앱 서버, Rust TUI(`vibe-rs`, 155.3K LOC, 37 MB)로 분리된 133만 줄 Apache-2.0 플랫폼입니다.

활성 6.7B MoE인 Mistral 5 Nano는 툴콜 포맷 이탈과 출력 절단에 취약한데, `v3.2.4→v3.2.9` 개편이 이를 런타임에서 흡수하면서 Nano는 +11점(31→42), Flash는 +4점(43→47) 올라 격차가 12점에서 5점으로 줄었습니다.

*[그림] Mistral Vibe v3.2.9의 4계층 Unified Harness 아키텍처와 단일 실행 소유자 경계(ADR 0002)입니다.*

*[그림] Artificial Analysis Coding Agent Index v2.1 개편 전후 변화(Nano +11, Flash +4)와 Mistral 5 MoE 사양입니다.*

### 3중 결정적 오류 복구 상태 머신이 소형 모델의 턴 조기 종료와 무한 루프를 막습니다

`text_tool_call_recovery.rs`(494줄)는 코드 펜스를 제외한 산문에서 평문 툴콜(9마커·JSON·접두사형)을 잡으면 미커밋 폐기 후 최대 3회 스키마 교정 재시도를 겁니다. `output_limit_recovery.rs`(215줄)는 `max_tokens` 절단 지점을 `Reasoning`·`ToolCall`·`Answer`로 나눠 분할 지시를 주입합니다.

`repeated_tool_failure.rs`(435줄)는 인자를 JSON 값으로 정규화해 키 순서나 공백만 바꿔 재시도하는 루프까지 3회차에 차단합니다. PyO3 `_native.HarnessSession` 직접 구동에서 6대 시나리오와 코드 펜스 오탐 0건을 확인했습니다.

*[그림] Rust 코어의 3중 결정적 오류 복구 상태 머신(텍스트 툴콜·출력 절단·반복 실패 중단) 흐름입니다.*

*[그림] 외부 API 키 없이 PyO3 \_native.HarnessSession을 직접 구동한 6대 시나리오 실측 로그입니다.*

### 밀리초 미만 Rust 코어 위에서 내장 V8 `run_typescript`와 91.6% 대형 출력 스필이 돕니다

릴리스 벤치마크에서 `benchmark-engine`(100세션·14스레드)은 조회 0.090 μs·체크포인트 0.339 μs·병렬 `apply` 0.041 ms를, `benchmark-tool-discovery`(500도구)는 `best_match` p95 3.464 ms·`details` 8.9 μs를 기록했습니다.

내장 16 MiB V8 `run_typescript`는 `Promise.all`로 병렬 지시자 2건을 1턴에 발행했고, `large_output`은 160건 JSON(20,675자)을 파일 스필해 1,736자(-91.6%)와 추론된 TypeScript 인터페이스를 반환했습니다. `context_overflow` 시 보정 계수 `r`이 1.3333(`4/3`)으로 자동 증가합니다.

*[그림] Apple M4 Pro에서 실측한 Rust 코어 릴리스 마이크로벤치마크 결과입니다.*

*[그림] 내장 V8 16 MiB 격리 run\_typescript 병렬 호출과 large\_output 파일 스필·TS 타입 추론 파이프라인입니다.*

### 실제 `vibe -p` E2E에서 11개 도구(16.8 KB)와 `tree-sitter` 비밀 덤프 차단을 확인했습니다

`vibe/core/prompts/`는 2.2 KB에서 7단계 지시 위계·추론 단축 강제·5종 막힘 트리거를 담은 8.4~10.6 KB로 진화했습니다. `127.0.0.1` 모의 서버 E2E에서 `vibe -p`는 2.58초 만에 `calc.py`를 실제 수정했고 와이어에 11개 도구(16,781 B)와 21,237자 프롬프트만 실었습니다.

`_shell_secret_dumps.py`(2,656줄) 12명령 실측에서 `cat .env`·`head -n 80 .env`·`cat ~/.git-credentials`·`git diff .env`·`cd .git && cat config`는 `HOLD`, `.env.example`·`head -n 20 .env`·`grep -n API_KEY .env`는 허용됐습니다.

*[그림] 시스템 프롬프트 3세대 진화와 vibe -p 로컬 모의 서버 E2E 와이어 페이로드 실측입니다.*

*[그림] tree-sitter 기반 12개 명령 비밀 차단 실측표와 Smart Approve·OS 샌드박스 3중 방어 구조입니다.*

### Pi(극소 4도구)의 대척점에 서 있으며, `Harness²`·`claw-code`와는 상호 보완 관계입니다

프런티어 모델을 신뢰해 4도구·1,000토큰 미만 프롬프트만 둔 Pi Coding Agent와 달리, Mistral Vibe는 소형 MoE의 실패를 Rust 상태 머신으로 흡수합니다. Claude Code·Codex와 비교해도 V8 PTC와 500도구 탐색을 Apache-2.0 기본 경로에 탑재한 점이 차별점입니다.

`Harness²`와는 완벽한 보완 관계입니다. Mistral Vibe가 런타임 복구·압축·도구 루프를 다진다면 `Harness²`는 그 위 프롬프트·스킬·스크립트 8표면을 자동 진화시킵니다. 단, 공개 미러의 Rust 픽스처 6종 누락과 OS 샌드박스 기본 OFF는 확인이 필요합니다.

*[그림] Mistral Vibe v3.2.9 대 Claude Code · Codex · Pi · claw-code · Harness² 6종 비교표입니다.*

*[그림] 6종 코딩 에이전트 하네스 설계 스펙트럼과 실무 시나리오별 도입 의사결정 지도입니다.*

### Coding Agent Index 변화 및 격리 환경 직접 실측 핵심 수치

- 31 → 42 +11점 (Nano): 가중치 동결 · 하네스 개편만으로 Coding Agent Index v2.1 상승 (Flash 43→47)
- 15,917 PASS / 34,333: 핵심 4개 `pytest` 스위트 직접 통과 (E2E 40/40 · macOS `/tmp` 5건 실패)
- 0.34 μs / 3.46 ms Rust 코어: `benchmark-engine` 체크포인트 및 500도구 `best_match` p95 릴리스 실측
- 11개 / -91.6% 도구·출력 압축: 상시 노출 11도구(16.8 KB) vs `claw-code` 57개 · 대형 JSON 스필 감축률

### Mistral Vibe v3.2.9 검증 요약

**직접 확인한 핵심 강점**

- Rust 코어(`_native.abi3.so` 58 MB)에 텍스트 툴콜·출력 절단 3분기·JSON 키 정규화 반복 실패 차단이 내장돼 소형 MoE 실패를 직접 흡수합니다.
- 16 MiB V8 `run_typescript` 1턴 병렬 호출과 500도구 탐색(p95 3.46 ms)으로 상시 도구 표면을 11개(16.8 KB)로 유지합니다.
- `context_overflow` 시 `r × 4/3` 자동 학습과 10K 토큰 초과 대형 JSON 스필(-91.6%)·TypeScript 추론이 결정적으로 동작합니다.
- `tree-sitter-bash` 비밀 차단기(2,656줄)가 `.env`·`.git-credentials`·`git diff .env`·`cd .git && cat config`를 정밀 차단합니다.

**확인된 제약과 주의점**

- 공개 GitHub 미러에 `harness/core/tests/fixtures/checkpoints/` 파일 6종이 빠져 `cargo test`가 그대로 컴파일되지 않습니다.
- V8·Ratatui 내장으로 `_native.abi3.so`(58 MB)·`vibe-rs`(37 MB) 크기가 크고 소스 첫 실행 시 `cargo` 컴파일(1분 27초)이 필요합니다.
- ADR 0024 OS 샌드박스(Seatbelt/bwrap)는 기본 OFF이며 macOS `/private/tmp` 경계에서 도구·샌드박스 테스트 5건이 실패했습니다.
- `backend = "generic"`으로 `mistral-5-nano`를 연결하면 와이어에 `temperature`가 실릴 수 있어 호환 프록시 설정 확인이 필요합니다.

### Mistral Vibe v3.2.9 대 주요 CLI 코딩 에이전트 선택 축

**Mistral Vibe v3.2.9 (방어적 Rust 코어·소형 MoE 특화)**

- Apache-2.0 오픈소스로 3중 복구·V8 PTC·적응형 압축·`tree-sitter` 비밀 차단을 통합합니다.
- 11개 도구 표면과 Mistral 5 팩트로 저가 소형 MoE(Nano $0.105/$0.30) 성능을 극대화합니다.
- `--output-dir export.json`과 40개 모의 서버 E2E 계약으로 CI 회귀 검증에 유리합니다.

**Claude Code · Codex · Pi · `claw-code` · `Harness²`**

- Pi는 4도구·1,000토큰 미만 프롬프트로 프런티어 모델 + 컨테이너 격리의 극소 제어에 특화됩니다.
- Claude Code는 훅·플러그인 마켓, Codex는 기본 활성 OS 샌드박스와 `apply_patch`가 강점입니다.
- `Harness²`는 런타임 위 8종 표면(프롬프트·스킬·스크립트)을 자동 진화시켜 Vibe와 보완합니다.

### 도입 적합성 판단

**적합한 경우**

- Mistral 5 Nano/Flash나 오픈웨이트 소형 MoE 모델로 저비용 코딩 에이전트를 운용할 때
- 자체 런타임에 3중 복구·V8 PTC·`r × 4/3` 압축·셸 비밀 차단 레퍼런스를 이식할 때
- 헤드리스 `-p` + `--max-price`/`--output-dir` 기반 자동화·벤치마크 파이프라인을 짤 때

**맞지 않는 경우**

- V8·Rust 의존성 없는 초경량 4도구 CLI와 최소 프롬프트를 원할 때(Pi Coding Agent 적합)
- 기본 활성 OS 커널 샌드박스나 상용 플러그인 생태계가 최우선일 때(Codex·Claude Code 검토)
- 런타임 수정 없이 도메인 프롬프트·스킬 표면만 자동 연마하려 할 때(`Harness²` 적합)

### 활용 시나리오

- **외부 API 키 없이 로컬 모의 서버로 코딩 에이전트 도구 루프·권한·와이어 계약을 자동 검증할 때** [직접 확인]: `vibe -p --output json --output-dir`을 `127.0.0.1` 모의 서버에 붙여 실제 파일 수정, 도구 바이트, `export.json`을 3초 안에 검증합니다.
- **사내 커스텀 에이전트에 3중 오류 복구·V8 PTC·`tree-sitter` 비밀 덤프 가드를 이식할 때** [직접 확인]: `harness/core/src/core/features/` 3종 복구기와 `_shell_secret_dumps.py` 정책을 참고하거나 PyO3 휠을 직접 호출합니다.
- **Mistral 5 Nano/Flash로 사내 리팩터링·테스트 자동화 배치를 돌릴 때** [일부 확인]: Mistral 네이티브 백엔드로 1M 창·`picks_own_sampling=True`를 활용하고 `--max-price`·`--time-limit`으로 비용을 통제합니다.
- **Vibe 런타임 위에 도메인 전용 스킬·스크립트 표면을 자동 진화시키고 싶을 때** [아이디어]: Vibe의 Rust 복구·V8 런타임을 하부 엔진으로 두고 상부 `AGENTS.md`·스킬은 `Harness²` 루프로 별도 연마합니다.

### 설치 전 확인 사항

- [낮음] 공개 미러에 `harness/core/tests/fixtures/checkpoints/` 6종이 빠져 `cargo test`가 그대로 컴파일되지 않으므로 Rust 포크 시 픽스처 복원이 필요합니다.
- [낮음] ADR 0024 OS 샌드박스는 기본 OFF이며 macOS `/private/tmp`에서 테스트 5건이 실패하므로 자율 실행에는 컨테이너 격리를 병행합니다.
- [낮음] `backend = "generic"` 연결 시 `temperature`가 와이어에 실릴 수 있고, 소스 첫 실행은 `cargo` 컴파일(1분 27초)이 필요합니다.

### 격리 설치, Rust 릴리스 벤치마크 및 무키 E2E 계약 테스트

외부 API 키 없이 릴리스 마이크로벤치마크와 모의 서버 E2E 40건을 바로 재현합니다.

```
git clone --depth 150 https://github.com/mistralai/mistral-vibe.git && cd mistral-vibe
uv sync --group dev
(cd harness/core && cargo run --release --features benchmark --bin benchmark-engine)
.venv/bin/pytest tests/e2e/test_mock_server.py tests/e2e/test_programmatic_headless_contract.py -q
```

## 세 줄 요약

- **Mistral Vibe v3.2.9**은 가벼운 CLI 래퍼가 아니라 Rust 결정적 상태 머신 코어(`mistralai-unified-harness`, 114.7K LOC, PyO3 `_native.abi3.so` 58 MB), Python 로컬 런타임(105.0K LOC), 공유 앱 서버(`vibe.app_server`), Rust TUI(`vibe-rs`, 155.3K LOC, 37 MB) 4계층으로 분리된 Apache-2.0 코딩 에이전트 플랫폼입니다.
- 2026년 12월 하네스 개편(`v3.2.2 → v3.2.9`)은 모델 가중치를 한 바이트도 바꾸지 않고 **3중 결정적 오류 복구(텍스트 툴콜 폐기·출력 절단 3분기·반복 실패 중단)**, **내장 V8 `run_typescript` 병렬 도구 호출**, **11개 압축 도구 표면과 500도구 3.46 ms 온디맨드 탐색**, **적응형 `r × 4/3` 압축**, 그리고 Mistral 5의 `picks_own_sampling=True`·1M 창 팩트를 정비해 Artificial Analysis Coding Agent Index에서 **Mistral 5 Nano를 31→42(+11점), Flash를 43→47(+4점)**로 끌어올렸습니다.
- 외부 API 키 없는 격리 환경에서 **15,917건 테스트 통과**, Rust 릴리스 벤치마크(`inspect` 0.090 μs · `checkpoint` 0.339 μs · 500도구 `best_match` p95 3.464 ms), `_native.HarnessSession` 6대 시나리오, `vibe -p` 로컬 모의 서버 E2E(2.58초, 실제 파일 수정)까지 직접 실측했습니다. 동시에 공개 미러의 Rust 테스트 픽스처 6종 누락과 macOS `/private/tmp` 경계 실패 5건, 그리고 Claude Code·Codex·Pi·[Harness²](2026-12-06-harness2.html)·[claw-code](2026-12-09-claw-code.html) 대비 설계 트레이드오프를 정리했습니다.

> **주의: 격리 검증 원칙과 범위**
>
> 모든 저장소 클론, `uv sync --group dev`, Rust `cargo` 릴리스 벤치마크, `pytest` 4개 스위트, PyO3 `_native.HarnessSession` 상태 머신 시뮬레이션, 그리고 `127.0.0.1` 로컬 모의 서버 대상 `vibe -p` 헤드리스 E2E 실행은 Fieldbook 저장소 밖 임시 디렉터리(`/tmp/mistral-vibe-lab`)에서만 수행했습니다. 유료 Mistral API 키나 클라우드 계정은 일절 사용하지 않았으므로 Artificial Analysis Coding Agent Index 점수(Nano 31→42, Flash 43→47)는 공개 벤치마크 1차 출처 수치이며, 내부 상태 전이·복구 로직·마이크로벤치마크·와이어 페이로드·셸 보안 차단·테스트 결과는 모두 로컬 직접 실측값입니다.

코딩 에이전트 성능이 오를 때마다 대부분의 관심은 새 모델의 파라미터 수나 사후 학습(RL) 기법에 쏠립니다. 그러나 2026년 12월 말 Mistral AI가 보여 준 사례는 그 통념을 정면으로 뒤집었습니다. **모델 가중치를 그대로 동결한 채 CLI 에이전트 하네스(`mistralai/mistral-vibe`)만 개편했는데, Artificial Analysis Coding Agent Index v2.1에서 Mistral 5 Nano 점수가 31점에서 42점으로 11점(+35.5%) 뛰어올랐고, 상위 모델인 Mistral 5 Flash도 43점에서 47점(+4점)으로 상승**했습니다.

단순히 프롬프트 몇 줄을 다듬어 점수가 출렁인 사건이 아닙니다. 작성 시점(2026-12-27) 기준 `mistralai/mistral-vibe` 최신 릴리스인 **v3.2.9(커밋 `41cad90b`, Apache-2.0, GitHub 스타 5,781개·포크 872개)**를 클론해 뜯어보면, 이 저장소는 Python 스크립트 몇 개짜리 미니멀 CLI가 아니라 **총 133만 줄(Rust 27만 줄 + Python 106만 줄)** 규모의 정교한 4계층 에이전트 런타임입니다. 특히 `harness/core/src/` 안에는 V8 엔진(`deno_core`)을 직접 품은 11.4만 줄짜리 Rust 결정적 상태 머신 코어가 들어 있습니다.

이번 글에서는 `mistralai/mistral-vibe` v3.2.9의 `git log`와 핵심 Rust·Python 소스를 코드 레벨로 해부하고, 외부 API 키 없이 격리 환경에서 테스트 스위트·릴리스 마이크로벤치마크·PyO3 네이티브 엔진 6대 시나리오·실제 `vibe -p` 헤드리스 E2E 루프까지 직접 돌려 실측했습니다. 나아가 기존 Fieldbook에서 검증한 [Harness²](2026-12-06-harness2.html)(모델 가중치 고정 자동 표면 진화) 및 [claw-code](2026-12-09-claw-code.html)(평면 57개 도구·목 패리티 하네스)와 연결하고, Claude Code·OpenAI Codex·Pi Coding Agent와 아키텍처·도구 계약·오류 복구 관점에서 정밀하게 대조합니다.

## 왜 하네스만으로 Mistral 5 Nano가 +11점 뛰었는가

Artificial Analysis Coding Agent Index v2.1은 소프트웨어 구현 역량을 재는 **FrontierCode-AA 2.0**, 실제 터미널 환경에서의 자율 문제 해결을 재는 **Terminal-Bench 4.1**, 그리고 대형 코드베이스 기술 질의를 평가하는 **SWE-Atlas-QnA-AA** 세 벤치마크를 동일 가중으로 합산합니다. 단일 정답 생성이 아니라 수십 턴에 걸친 파일 탐색·수정·테스트 실행·오류 복구·컨텍스트 유지 전 과정을 끝까지 완주해야 점수를 얻는 구조입니다.

*[그림] Artificial Analysis Coding Agent Index v2.1 하네스 개편 전후 비교와 Mistral 5 Nano/Flash 사양 대조입니다. 활성 파라미터가 6.7B인 Nano가 24B인 Flash보다 하네스 개편 레버리지를 2.75배 크게 받았습니다.*

주목할 대목은 두 모델의 상승폭 차이입니다. 총 95.2B·활성 **6.7B MoE** 모델인 **Mistral 5 Nano**(입력 1M 토큰당 $0.105 · 캐시 $0.0125 · 출력 $0.30)는 **+11점(31 → 42)**을 얻어 Grok Build(Grok 4.7)와 어깨를 나란히 했고, 총 422B·활성 **24B MoE**인 **Mistral 5 Flash**(입력 $0.21 · 출력 $0.60)는 **+4점(43 → 47)**을 얻었습니다. 그 결과 Nano와 Flash 사이의 점수 격차가 12점에서 단 5점으로 절반 이상 줄어들었습니다.

왜 소형 활성 파라미터 MoE 모델이 하네스 개편의 수혜를 2.75배 더 크게 받았을까요? `mistral-vibe`의 `v3.2.2 → v3.2.9` 커밋을 뜯어보면 추측이 아니라 코드 차원의 정확한 인과가 드러납니다.

1. **소형 모델 특유의 포맷 이탈(텍스트 툴콜)을 런타임이 구제했습니다:** 활성 6.7B급 모델은 긴 코딩 턴 후반부에서 추론 서버의 툴콜 파서가 깨지는 JSON을 뱉어 `[TOOL_CALLS]`나 `read_file{"file_path":...}`를 일반 텍스트로 흘리는 빈도가 대형 모델보다 훨씬 높습니다. 기존 하네스는 이를 "도구 호출 없는 최종 응답"으로 받아들여 턴을 조기 종료했지만, v3.2.4에서 신설된 `text_tool_call_recovery.rs`가 이를 가로채 폐기하고 최대 3회까지 스키마 교정 재시도를 겁니다.
2. **추론 폭주·대형 편집 절단을 위치별로 복구했습니다:** 1M 컨텍스트 창을 가진 모델이라도 단일 출력 한도(`max_tokens`)에 걸려 추론 도중이나 `write_file` JSON 중간에서 응답이 잘리면 턴 전체가 망가집니다. `output_limit_recovery.rs`는 절단 지점을 `Reasoning`·`ToolCall`·`Answer` 3가지로 분류해 맞춤형 분할 지시를 주입합니다.
3. **Mistral 5 전용 모델 팩트와 HTTP 400 압축 버그를 해소했습니다:** `known_models.py` 실측에서 확인했듯 Mistral 5 Nano와 Flash는 추론 수준(`low/high/max`)을 끌 수 없고(`can_turn_off=False`) 외부 `temperature`·`top_p` 지정을 거부(`picks_own_sampling=True`)합니다. v3.2.8에서 이 팩트를 코드에 내장해 컨텍스트 압축 중 HTTP 400 오류와 Smart Approve 분류기 실패를 일거에 제거했습니다.
4. **상시 도구 표면 축소와 V8 병렬 호출로 주의력 분산을 막았습니다:** MCP·커넥터·서브에이전트 도구를 모두 평면 나열하지 않고 최상위 11개 도구만 남긴 채 `search_tool_functions`와 `run_typescript`로 감춰, 작은 모델이 50개 넘는 도구 스키마 속에서 헤매는 현상을 구조적으로 줄였습니다.

## v3.2.9 아키텍처와 코드베이스 133만 줄 해부

Mistral Vibe v3.2.9의 설계 철학은 저장소 내 `docs/adr/0002-core-engine-and-delivery-surfaces.md`(Ownership Boundaries)에 한 문장으로 압축돼 있습니다. **"단일 실행 소유자(One execution owner)"**입니다. 초기 코딩 에이전트들이 UI·도구 실행·상태 머신·설정 파일 쓰기를 한 프로세스에 뒤섞어 유지보수와 재현 테스트가 무너졌던 전철을 밟지 않기 위해, Vibe는 책임을 엄격한 4계층으로 절단했습니다.

*[그림] Mistral Vibe v3.2.9(41cad90b)의 4계층 아키텍처입니다. Rust 코어가 I/O 없는 순수 결정적 상태 머신으로 동작하고, Python 런타임과 앱 서버가 실제 부수효과를 집행합니다.*

저장소 전체의 실제 코드 규모를 `wc -l`로 집계해 보면 왜 이 프로젝트가 단순 래퍼가 아닌지 숫자로 확인됩니다. 전체 코드와 테스트는 **1,333,151줄**에 달하며, Rust 엔진 두 개(`harness/core/src` 114,712줄 + `vibe/cli-rust/src` 155,328줄 = 270,040줄)와 Python 런타임·앱 서버(`harness/runtimes/python` 104,959줄 + `vibe/` 331,403줄 = 436,362줄), 그리고 본체 전체에 육박하는 테스트 코드(`tests/` 626,749줄)로 균형이 잡혀 있습니다.

*[그림] 5개 계층별 실측 코드 규모와 격리 환경 설치·빌드·15,917건 테스트 실행 기록입니다. 전체 수집 테스트만 34,333건에 이릅니다.*

격리 환경(`/tmp/mistral-vibe-lab`, Apple M4 Pro, Python 3.12.13, `rustc 1.97.1`)에서 직접 빌드와 테스트를 돌려 본 결과, 문서만 읽어서는 알 수 없는 세 가지 실전 사실이 포착됐습니다.

- **PyO3 58 MB 네이티브 휠 + 37 MB Rust TUI 이원 배포:** `uv sync --group dev`는 147개 패키지를 1분 58초 만에 설치하면서 PyPI의 사전 빌드된 `mistralai-vibe-harness==0.1.53`(22.1 MiB 휠, 압축 해제 시 `_native.abi3.so` **58 MB** — V8 엔진 내장 포함)을 내려받습니다. 반면 소스 체크아웃에서 `vibe` CLI를 처음 띄울 때는 `vibe/cli-rust`를 로컬 `cargo`로 1분 27초간 릴리스 컴파일해 37 MB짜리 `vibe-rs` 바이너리를 생성합니다(`cargo`가 `PATH`에 없으면 친절한 오류 메시지로 중단합니다).
- **공개 미러의 Rust `cargo test` 픽스처 6종 누락:** `harness/core`에서 `cargo test`를 직접 실행하자 컴파일 자체는 `deno_core 0.409.0`과 `deno_ast 0.53.3`까지 매끄럽게 진행됐으나, `harness/core/tests/fixtures/checkpoints/` 아래 6개 JSON 파일(`retired-v1-agents/*.json` 5건 + `v1/active-skill-read.json` 1건)을 읽는 `include_str!` 매크로에서 실패했습니다. 공개 GitHub 저장소 동기화 과정에서 `harness/core/tests/` 디렉터리가 빠진 것으로 확인됐습니다. 반대로 `#[cfg(test)]`를 타지 않는 릴리스 벤치마크 바이너리 2종(`benchmark-engine`, `benchmark-tool-discovery`)은 오류 없이 컴파일·실행됐습니다.
- **34,333건 중 핵심 4개 스위트 15,917건 통과와 macOS `/private/tmp` 5건 실패:** `pytest --collect-only`로 총 **34,333건**(46.89초)이 수집됐고, 핵심 4개 스위트를 병렬 실행(`pytest -n auto`)한 결과 `tests/tools + core + permissions`에서 11,660건 통과·5건 실패(130.99초), `backend_contract`에서 2,966건 통과·1건 타임아웃(200.14초), `smart_approve + approvals + completion_facts`에서 1,251건 통과(4.31초), `tests/e2e` 모의 서버 계약 테스트에서 **40/40 전수 통과**(32.38초)를 기록했습니다. 주목할 점은 `tools/core` 실패 5건(`test_jq_reads_outside_the_workspace_ask` 4건, `test_protected_paths_outside_writable_ones_follow_a_blocked_default` 1건) 모두 macOS에서 `/tmp`가 `/private/tmp` 심볼릭 링크이고 기본 샌드박스 정책이 `TMPDIR`을 쓰기 허용 영역으로 잡는 환경 특성에서 비롯됐다는 사실입니다.

## git log로 복원한 12월 하네스 대개편 타임라인

`git log --stat v3.2.0..v3.2.9 -- harness/core/src/core/features/`로 2026년 9월부터 12월 23일까지의 커밋 흐름을 추적하면, Mistral Vibe 팀이 어떤 순서로 하네스의 병목을 걷어냈는지 한눈에 보입니다.

*[그림] git log 실측 기반 하네스 개편 타임라인입니다. 12월 15일(v3.2.4)부터 23일(v3.2.9) 사이 단 9일 동안 핵심 복구·V8·압축·Mistral 5 팩트 커밋이 집중적으로 들어왔습니다.*

초기 `v2.25.7`(2026-09-22)에서 `harness/` Rust 코어의 뼈대를 세우고 `v3.0.0`(2026-10-19)에서 Ratatui 기반 `vibe-rs`와 공유 `vibe-app-server`로 표면을 분리한 뒤, 진짜 성능 점프를 만든 집중 개편은 12월 둘째·셋째 주에 몰려 있습니다. `v3.2.2`(12-09)에서 `compaction/context.rs`를 +414줄 재설계했고, `v3.2.4`(12-15, PR #1900)에서 **`text_tool_call_recovery.rs`(+494줄)**와 `compaction/context_usage.rs`(+188줄), `programmatic_tool_calling/round_deadline.rs`(+161줄), `code_mode/v8.rs`(+317줄)를 한꺼번에 투입했습니다.

이어 `v3.2.5`(12-18, PR #1943)에서 V8 격리 메모리·실행 경계(`code_mode/v8.rs` +509줄)와 압축 오케스트레이션(+185줄)을 다듬었고, `v3.2.8`(12-22, PR #2007)에서 **Mistral 5 Flash·Nano의 1M 컨텍스트·샘플링 거부 대응·압축 HTTP 400 수정**과 온디맨드 도구 탐색(`tool_discovery/mod.rs` +266줄), 애니메이션 GIF 첨부 시 세션 깨짐 차단을 마무리했습니다. 마지막 `v3.2.9`(12-23, PR #2014)에서는 서브에이전트 프롬프트·도구(+264줄)와 셸 명령 정책(`_shell_command_policy.py` +205줄, `bash.py` +259줄)을 보강했습니다.

## Rust 코어 정밀 해부: 3중 결정적 오류 복구 루프

Mistral Vibe 하네스가 모델 가중치 없이 벤치마크 점수를 끌어올린 가장 직접적인 무기는 `harness/core/src/core/features/` 아래 구현된 **3중 결정적 오류 복구 상태 머신**입니다. LLM 응답을 그대로 대화 기록에 커밋하기 전, Rust 코어가 세 관문으로 실패 패턴을 먼저 거릅니다.

*[그림] Rust 코어에 내장된 3중 오류 복구 메커니즘입니다. 잘못된 후보 응답을 대화 이력에 남기지 않고(candidate\_discarded) 즉시 교정 피드백으로 덮어씁니다.*

### 1. 텍스트 툴콜 복구 (`text_tool_call_recovery.rs`, 494줄)

추론 서버가 모델의 툴콜 토큰을 JSON으로 파싱하지 못하면(예: 따옴표 누락이나 괄호 불일치), 많은 서버가 해당 구문을 일반 텍스트로 돌려보내며 `finish_reason: "stop"`으로 응답을 끝냅니다. 에이전트 루프가 이를 정상 완료로 간주하면 "파일을 읽으려다 `read_file{"file_path":...}` 글자만 뱉고 멈추는" 치명적인 턴 실패가 발생합니다.

`text_tool_call_recovery.rs`는 구조화된 `tool_call`이 0개이고 텍스트만 돌아온 응답에서 먼저 **추론(Reasoning), 백틱(```` ``` ````)·물결표(`~~~`) 펜스 코드 블록, 인라인 코드 스팬(`` `...` ``)을 모두 제거**합니다. 개발자에게 툴콜 문법 예시를 코드 블록으로 설명하는 정상 답변을 오탐하지 않기 위한 정교한 전처리입니다. 그 뒤 남은 산문에서 ① 활성 도구 이름이 `"name"`에 들어가고 `"arguments"` 또는 `"parameters"` 키를 가진 JSON 객체, ② 도구 이름 바로 뒤에 JSON 인자가 붙은 형태(`read_file{"path": ...}`), ③ 9종 채팅 템플릿 마커(`<tool_call>`, `<function=`, `[TOOL_CALLS]`, `<|tool_call`, DeepSeek 전각 마커, `<function_calls>`, `<invoke name=` 등)를 탐지합니다. 적중 시 해당 응답을 커밋하지 않고 폐기한 뒤, 최대 **연속 3회(`MAX_CONSECUTIVE_RETRIES = 3`)**까지 유효한 JSON 스키마로 다시 호출하라고 요구합니다. 한 번이라도 정상 응답이 수락되면 카운터는 0으로 초기화되므로 긴 세션 전체에서 반복 구제가 가능합니다.

### 2. 출력 토큰 한도 절단 복구 (`output_limit_recovery.rs`, 215줄)

`finish_reason == "length"`로 응답이 잘렸을 때 단순 "계속하세요(continue)"를 보내면 반쪽짜리 JSON 인자가 대화에 남아 후속 턴 전체가 깨지거나, 모델이 처음부터 긴 추론을 다시 반복해 토큰만 태우기 쉽습니다. Vibe 코어는 잘린 응답의 구성 요소를 스캔해 절단 지점을 **`CutOffAt::Reasoning`**(텍스트·툴콜 없이 추론만 하다 절단), **`CutOffAt::ToolCall(name)`**(도구 인자 생성 도중 절단), **`CutOffAt::Answer`**(가시 응답 도중 절단) 3가지로 분류합니다. 그리고 잘린 응답을 통째로 폐기한 뒤 소비된 출력 토큰 수와 함께 위치별 복구 전략("분석을 재시작하지 말고 다음 행동 1개를 선택하라" / "긴 편집을 여러 개의 작은 도구 호출로 분할하라" / "짧게 답하고 긴 내용은 파일에 써라")을 주입합니다.

### 3. 반복 동일 도구 실패 차단 (`repeated_tool_failure.rs`, 435줄)

반대로 소형 모델이 같은 오류 메시지를 받고도 동일한 실패 명령을 무한 반복하며 컨텍스트와 예산을 소진하는 문제도 흔합니다. `repeated_tool_failure.rs`는 실패한 도구 호출의 인자를 raw 문자열이 아니라 **파싱된 JSON 값으로 비교**하므로, 모델이 키 순서나 공백만 바꿔 재시도(`{"path":"a","mode":"s"}` vs `{"mode":"s","path":"a"}`)해도 동일 실패로 정확히 잡습니다. 한 응답 안의 병렬 배치와 `run_typescript` 프로그램 내부에서 발생한 실패까지 모두 포함해 연속 실패 횟수가 `max_identical_tool_failures`에 도달하면, 다음 LLM 호출을 아예 차단하고 `stop_reason: "repeated_tool_failure"`로 턴을 깔끔하게 종료합니다.

### 외부 API 키 0개: PyO3 `_native.HarnessSession` 6대 시나리오 직접 실측

위 설계가 문서상의 설명에 그치지 않고 실제로 컴파일된 바이너리에서 정확히 동작하는지 검증하기 위해, PyPI 휠에 담긴 58 MB짜리 Rust 네이티브 확장(`mistralai.vibe.harness.core._native.HarnessSession`)을 Python 스크립트(`/tmp/vibe-harness-lab.py`)로 직접 구동해 6개 시나리오를 단계별로 실행했습니다.

*[그림] 외부 API 키 없이 \_native.HarnessSession을 직접 호출해 검증한 6대 하네스 시나리오 실측 출력입니다. 6개 시나리오 모두 소스 코드의 계약과 한 글자 오차 없이 일치했습니다.*

*실행 결과*

```
# 1) known_models.py 실측 (mistral-5-nano / mistral-5-flash)
context_window=1,048,576 | reasoning_levels=['low', 'high', 'max'] (can_turn_off=False)
picks_own_sampling=True  | image_cost_tokens=3,080 (55×55 + 55 cells @ 1,540px)

# 2) text_tool_call_recovery 실측
plain text 'read_file{"file_path": "/app/auth.py"}' → 폐기 + 스키마 교정 피드백 주입
fenced ```json [TOOL_CALLS]read_file{...} ```       → fenced_code_accepted=True (오탐 0)

# 3) repeated_tool_failure 실측 (limit=3, 키 순서·공백 변형)
attempt 1: {"path": "/app/missing.py", "mode": "strict"} → llm_call
attempt 2: {"mode": "strict", "path": "/app/missing.py"} → llm_call
attempt 3: { "path" : "/app/missing.py" , "mode" : "strict" } → turn_completed (stop_reason="repeated_tool_failure")

# 4) adaptive_compaction 실측 (context_overflow 주입)
estimate_correction r: 1.0 → 1.3333333333333333 (REFUSAL_GROWTH = 4/3) + compaction llm_call 발행
```

## Rust 코어 릴리스 마이크로벤치마크와 내장 V8 PTC·스필 설계

하네스 계층이 무거워지면 에이전트 턴 지연과 메모리 점유율이 따라 커지지 않을지 의문이 듭니다. Mistral Vibe는 `harness/core/Cargo.toml` 안에 공식 릴리스 벤치마크 바이너리 두 개(`benchmark-engine`, `benchmark-tool-discovery`)를 아예 내장해 두었습니다. Apple M4 Pro에서 CPU 경합 없는 상태로 `--release --features benchmark` 바이너리를 단독 실행해 실측했습니다.

*[그림] benchmark-engine(100세션·14스레드·10,000회 조회)과 benchmark-tool-discovery(500도구 카탈로그) 릴리스 실측 결과입니다. 모든 코어 연산이 밀리초 이하에서 끝납니다.*

수치는 인상적입니다. 100개 세션을 동시에 띄우고 10,000회 상태를 조회할 때 조회당 **0.090 마이크로초(0.898 ms 총합)**, 체크포인트 생성은 **0.339 마이크로초**, 14개 스레드 병렬 상태 전이(`concurrent_apply`)는 세션당 **0.041 ms**에 끝났으며 종료 후 누수 세션은 0개였습니다. 또한 `python_binding.rs`가 모든 Rust 코어 진입점을 `py.detach(...)`로 감싸 Python GIL을 해제하므로, 서브에이전트 세션 트리가 수십 개 동시에 돌아도 이벤트 루프를 막지 않습니다.

도구 탐색(`benchmark-tool-discovery`) 역시 500개 도구 카탈로그에서 `best_match` 키워드 검색이 중앙값 **3.377 ms(p95 3.464 ms, 목표 10 ms 이내 통과)**, 정확한 함수 선언 조회(`details`)는 중앙값 **8.7 마이크로초(p95 8.9 μs)**를 기록했습니다. 이 빠른 Rust 인덱싱 덕분에 MCP 서버가 수십 개 붙어도 모델에 매 턴 전체 도구 스키마를 밀어 넣지 않고 필요할 때만 `search_tool_functions`로 TypeScript 시그니처를 꺼내 쓸 수 있습니다.

### 내장 V8 `run_typescript`와 대형 출력 스필 · TS 타입 추론

Mistral Vibe의 도구 루프 효율을 결정짓는 또 하나의 핵심은 `code_mode/v8.rs`(6,062줄)에 구현된 **내장 V8 Programmatic Tool Calling(`run_typescript`)**과 `large_output/`(1,442줄 + `type_inference.rs` 460줄)의 결합입니다.

*[그림] run\_typescript(16 MiB V8 Isolate)의 병렬 도구 오케스트레이션과 large\_output 파일 스필·결정적 TypeScript 타입 추론 구조입니다.*

모델이 `run_typescript`에 `await Promise.all([tools.repo.fetch_doc(...), tools.repo.fetch_doc(...)])` 같은 TypeScript 코드를 넘기면, Rust 코어는 `deno_ast`(SWC)로 트랜스파일한 뒤 **초기 힙 4 MiB · 최대 힙 16 MiB · ArrayBuffer 외부 메모리 16 MiB · 동시 활성 Isolate 1개(`MAX_LIVE_ISOLATES = 1`, FIFO 세마포어)**로 강하게 묶인 V8 Isolate에서 실행합니다. 파일 시스템·네트워크·Node API 접근은 원천 차단되며, `await` 지점에 도달하면 스냅샷을 멈추고 호스트에 `provided_tool_call` 지시자를 한꺼번에 병렬 발행합니다. 실제 `_native.HarnessSession` 실측에서도 단 1회의 LLM 호출로 `typescript:3:ptc-1:0:tool:0`과 `tool:1` 두 지시자가 동시에 발급됐습니다. 특히 `ProgramClock`(`time_budget.rs`)은 실행 시간 예산(기본 60초)을 재되, 사용자 승인이나 훅 대기 시간은 자동으로 시계를 일시 정지해 정당한 대기 때문에 프로그램이 오중단되지 않게 설계했습니다.

여기에 `large_output` 정책이 맞물립니다. 도구 응답이 10,000토큰(40,000자, 하드 인라인 상한 25,000토큰)을 넘기면 Rust 코어는 결과를 세션 폴더 파일로 흘려보내는 `filesystem::write` 지시자를 발행하고, 모델에는 앞·뒤 발췌와 파일 경로만 남긴 영수증을 전달합니다. 160건 JSON 이슈 목록(원본 20,675자 / 포맷 29,327자) 실측에서 컨텍스트 유입량이 1,736자로 **91.6% 감축**됐습니다. 더 영리한 지점은 `type_inference.rs`가 배열 최대 15건·깊이 8·키 60개 상한으로 JSON 구조를 결정적으로 추론해 **`export interface Output { ... }` TypeScript 선언을 영수증에 함께 실어 준다**는 점입니다. 모델은 저장된 대용량 JSON을 다시 열어 구조를 파악하느라 턴을 낭비하지 않고 곧바로 필요한 필드만 정밀하게 추출할 수 있습니다.

### 적응형 컨텍스트 압축과 보정 계수 `r × 4/3`

멀티 프로바이더 코딩 에이전트에서 컨텍스트 압축이 자주 깨지는 이유는, 모델마다 토크나이저가 달라 바이트 기반 추정치(약 4바이트/토큰)가 실제 토큰 수보다 작게 계산되기 때문입니다. Base64나 코드 기호가 많은 구간에서 추정치는 안전권인데 프로바이더 API가 HTTP 400(`context_overflow`)을 던지며 세션이 죽는 일이 비일비재합니다.

`compaction/overflow.rs`는 각 세션에 **추정 보정 계수 `r`**(초기값 `1.0`)을 두고 매 정상 응답마다 `max(1.0, 보고된 입력 토큰 / 추정 토큰)`으로 재계산합니다. 만약 프로바이더가 `context_overflow`를 반환하면 즉시 `r = max(r × 4/3, context_window / 거절된 추정치)`로 보정 계수를 키운 뒤 요청을 `REFUSAL_GROWTH(4/3)` 비율로 줄여 자동 압축을 재시도합니다. 직접 실측한 시나리오 6에서도 `context_overflow` 주입 직후 체크포인트의 `estimate_correction`이 정확히 `1.3333333333333333`으로 올라가며 `purpose="compaction"` LLM 호출이 자동 발행됐습니다. 토크나이저를 내장하지 않고도 모든 프로바이더에서 반복 거절이 지수적으로 수렴하도록 만든 교과서적인 제어 공학입니다.

## 시스템 프롬프트 진화와 실제 `vibe -p` 헤드리스 E2E 실측

코드만큼 흥미로운 변화가 `vibe/core/prompts/` 디렉터리 안의 세 프롬프트 파일(`cli_2026-08_v3.md`, `cli.md`, `cli_ml4_2026-10_v2.md`)에 그대로 남아 있습니다. 초기 21줄(2.2 KB)짜리 단순 안내에서 최신 122줄(`cli.md`, 8.4 KB)과 Mistral Large 4·Mistral 5 계열 튜닝본(`cli_ml4_2026-10_v2.md`, 99줄, 10.6 KB)으로 진화하면서, 에이전트 실패 모드를 정조준하는 구체적 행동 규율이 촘촘히 들어갔습니다.

*[그림] vibe/core/prompts/ 3세대 진화와 실제 컴파일된 vibe-rs CLI(vibe -p)를 로컬 모의 서버에 연결해 포착한 HTTP 와이어 페이로드 실측 결과입니다.*

- **추론 단축 강제 (`cli_ml4_2026-10_v2.md`):** 맨 첫 줄에 `"IMPORTANT: keep your reasoning short. NEVER draft your answer in your reasoning; write it directly in your reply."`를 못 박았습니다. 추론 모델이 생각(reasoning) 블록 안에서 답안 전체를 초안 작성하다 `max_output_tokens`에 걸려 `CutOffAt::Reasoning`으로 절단되는 현상을 프롬프트와 Rust 복구기 양쪽에서 동시에 막습니다.
- **7단계 지시 위계와 Blast Radius:** 1순위 비재정의 핵심 규칙(`git push`, `git reset --hard`, `rm -rf`, 배포·마이그레이션 등 되돌리기 어려운 작업의 폭발 반경 고지)부터 2순위 최신 사용자 메시지, 3순위 경로상 가장 가까운 `AGENTS.md`, 4순위 사용자 `AGENTS.md`, 5순위 시스템 기본값, 6순위 스킬·MCP 출력, 7순위 외부 데이터(지시 원천 취급 금지)까지 우선순위를 번호로 잠갔습니다.
- **Stop when stuck 5종 트리거와 3곳 쓰기 분리:** 파일 무변경 편집, `old_string not found` 반복, 동일 오류 2연속, 같은 파일 3회 편집 무해결, 개행 불일치를 명시하고 "2회 실패 시 전략을 근본적으로 바꾸거나 질문하라"고 규정했습니다. 또한 임시 스크립트·탐색 노트는 레포를 더럽히지 말고 세션 전용 `scratchpad`에 쓰도록 출력을 응답·레포·스크래치패드 3곳으로 갈랐습니다.

실제 네트워크 와이어에 무엇이 실리는지 확인하기 위해, 컴파일된 37 MB `vibe-rs` 바이너리를 `127.0.0.1` 로컬 OpenAI 호환 모의 서버(`/tmp/vibe-e2e-live.py`)에 연결해 `vibe -p "Fix the bug in calc.py" --auto-approve --trust --thinking high --output json --output-dir out`를 실행했습니다. 전체 3단계 루프(초기 요청 → `edit` 실제 디스크 수정 → 최종 응답 및 `export.json` 기록)가 **2.58초, 종료 코드 0**으로 완주했고, `calc.py`의 `return a - b`가 `return a + b`로 실제 수정됐습니다.

모의 서버가 가로챈 1단계 HTTP 본문은 **총 38,650바이트**였습니다. 시스템 프롬프트는 기본 `cli.md`(8.4 KB)에 Rust `system.rs`가 동적 합성한 `run_typescript`·`search_tool_functions`·`agents`·`project_context` 안내가 합쳐져 **21,237자**였고, 도구 정의는 정확히 **11개(16,781바이트)**—`todo`, `unified_harness_scratchpad`, `web_fetch`, `search_tool_functions`, `run_typescript`, `wait`, `read_file`, `write_file`, `edit`, `bash`, `skill`—만 실렸습니다. [claw-code](2026-12-09-claw-code.html)가 평면 도구 57개(20,253바이트)를 매 요청에 싣는 것과 선명하게 대비됩니다. 아울러 `backend = "generic"`으로 연결한 모의 설정에서는 와이어에 `temperature`가 포함됐으나, Mistral 네이티브 어댑터와 Smart Approve는 `known_models.py`의 `picks_own_sampling=True`를 참조해 `temperature/top_p`를 제거한다는 경계도 확인했습니다.

## 방어 심층 보안: tree-sitter 셸 비밀 차단 · Smart Approve · OS 샌드박스

도구 실행이 강해질수록 에이전트가 `.env`나 `~/.git-credentials`를 출력해 LLM 컨텍스트로 유출하거나 워크스페이스 밖을 망가뜨릴 위험도 커집니다. Mistral Vibe v3.2.9는 **정적 AST 분석 → 위험 분류기(Smart Approve) → OS 커널 샌드박스(ADR 0024)**의 3중 방어선을 구축했습니다.

*[그림] \_shell\_secret\_dumps.py(2,656줄)에 12개 POSIX 명령을 직접 넣어 실측한 판정표와 3중 권한 파이프라인 구조입니다.*

가장 공들인 모듈은 `vibe/core/tools/builtins/_shell_secret_dumps.py`(2,656줄)와 `_shell_command_policy.py`(2,455줄)입니다. 흔한 정규식 블랙리스트 대신 **`tree-sitter-bash` AST 파서**로 파이프·체이닝·리다이렉트·히어독·`sed -i/-e` 플래그까지 해석하는 닫힌 세계(closed-world) 정책을 씁니다. 실제 12개 명령을 함수에 직접 넣어 본 결과 정밀도가 매우 높았습니다. `cat .env`, `head -n 80 .env`(50줄 상한 초과), `cat ~/.git-credentials`, `git diff .env`, 심지어 디렉터리를 먼저 옮기는 `cd .git && cat config`까지 정확히 `HOLD`로 잡아냈습니다. 반면 작업에 꼭 필요한 `cat .env.example`(템플릿 접미사 예외), `head -n 20 .env`(50줄 이하 제한 읽기), `grep -n API_KEY .env`(명시적 영숫자 패턴 부분 매칭)는 불필요한 승인 팝업 없이 통과시켰습니다.

정적 정책으로 판단이 안 서는 명령은 `_smart_approve.py`(982줄)가 맡습니다. Smart Approve는 프롬프트 인젝션을 막기 위해 전체 대화 기록이나 도구 결과를 분류기 모델에 넘기지 않고 **오직 현재 도구 호출 인자(최대 3,000자)와 사용자 원문(최대 2,000자)만 격리 전달**합니다. 10초 타임아웃이나 분류기 오류는 무조건 `PROMPT`(fail-closed)로 떨어져 조용한 자동 승인이 원천 불가능합니다.

가장 바닥에는 `docs/adr/0024-local-os-sandbox.md`에 명세된 **로컬 OS 샌드박스**(현재 `experimental_enable_sandbox` 플래그 뒤)가 자리합니다. macOS에서는 **Seatbelt**, Linux에서는 **bubblewrap + seccomp**으로 자식 프로세스를 감싸 프로젝트 루트와 `/tmp` 외 쓰기를 막고 `.git`·`.vibe`·`.agents`는 읽기 전용으로 잠급니다. 네트워크는 기본 차단되며 허용 도메인 목록을 쓰면 세션 전용 로컬 HTTP/SOCKS 프록시를 경유합니다. 무엇보다 샌드박스 밖 실행이 필요할 때는 별도 도구(`bash_outside_sandbox`)로 분리해 자동 승인이나 Smart Approve가 절대 허가할 수 없고 반드시 사람 승인만 받도록(헤드리스에서는 거부) 못 박았습니다.

## 주요 CLI 코딩 에이전트 하네스 6종 정밀 비교

Mistral Vibe v3.2.9의 설계 위치를 객관적으로 파악하기 위해, 상용 투톱(**Claude Code**, **OpenAI Codex**), 극소주의 오픈소스(**Pi Coding Agent**), 그리고 Fieldbook에서 이미 직접 해부한 [**claw-code**](2026-12-09-claw-code.html)와 [**Harness²**](2026-12-06-harness2.html)까지 6종을 구조·도구 계약·코드 모드·오류 복구·컨텍스트·보안 축으로 대조했습니다.

*[그림] 주요 CLI 코딩 에이전트 하네스 6종의 핵심 설계 축 대조표입니다. Mistral Vibe는 오픈소스 가운데 유일하게 Rust 상태 머신·3중 오류 복구·내장 V8 PTC를 한 패키지에 결합했습니다.*

### 극단적 미니멀리즘(Pi) 대 방어적 상태 머신(Mistral Vibe)

가장 극명한 철학 대조는 Mario Zechner의 **Pi Coding Agent**(`pi-mono`)와 Mistral Vibe 사이에서 나타납니다. Pi는 `read`, `write`, `edit`, `bash` 단 **4개 도구**와 **1,000토큰 미만 시스템 프롬프트**만 남기고, 서브에이전트·플랜 모드·권한 팝업을 의도적으로 모두 빼 버린 뒤 Docker/microVM 격리와 TypeScript 확장에 맡깁니다. 이 전략은 Claude Opus나 GPT 최상위 프런티어 모델처럼 스스로 포맷을 거의 틀리지 않고 추론 일관성이 높은 모델에서 빛을 발합니다.

반면 Mistral Vibe는 **6.7B~24B 활성 MoE처럼 빠르고 저렴하지만 가끔 툴콜 포맷을 흘리거나 출력 한도에 걸리고 반복 실패에 빠지는 실용 모델**까지 최전선에 끌어올려야 합니다. 그 해답이 바로 11개 압축 도구 표면 + V8 `run_typescript` + 3중 결정적 오류 복구 + `r × 4/3` 적응형 압축 + tree-sitter 비밀 덤프 차단기입니다. 모델 크기와 신뢰도가 다르면 "최적의 하네스 두께"도 달라진다는 점을 두 프로젝트가 완벽하게 대조해 보여 줍니다.

### Claude Code · OpenAI Codex와의 코드 모드·보안 경계 비교

**Claude Code**는 풍부한 플러그인 마켓플레이스, `PreToolUse`·`PermissionRequest` 훅 생태계, 실험 기능인 `Code Mode`(`REPL` JavaScript, 단 셸 밖 파일·웹·MCP 호출은 샌드박스 밖)가 강점이지만 코어가 비공개 소스라 내부 복구 상태 머신을 직접 수정하거나 자체 모델에 이식하기 어렵습니다. **OpenAI Codex**는 Apache-2.0 Rust CLI에 네이티브 Seatbelt/Landlock OS 샌드박스와 `apply_patch`를 안정적으로 녹였고 V8 isolate 기반 `code_mode`(Node·FS·네트워크 없음)를 개발 중이지만 기본값은 아직 꺼져 있습니다. Mistral Vibe v3.2.9는 V8 `run_typescript`와 `search_tool_functions`(500도구 p95 3.46 ms)를 이미 기본 코어 경로에 올려두고, 모든 `run_typescript` 내부 호출을 기존 권한·훅 게이트에 통과시킨 점에서 한 발 앞서 오픈소스 레퍼런스를 제시했습니다.

### Fieldbook 선행 글(`claw-code`, `Harness²`)과의 연결

기존 Fieldbook 분석과 이어 보면 세 프로젝트의 역할 분담이 또렷해집니다. [**claw-code**](2026-12-09-claw-code.html)는 57개 평면 도구(20.3 KB)를 매 턴 전송하고 macOS 샌드박스가 작동하지 않아 실전 CLI로는 권하기 어렵지만, 1,308줄짜리 상태 없는 `mock-anthropic-service`로 12개 시나리오를 2.16초에 검증하는 **무키 E2E 패리티 테스트 패턴**이 돋보였습니다. Mistral Vibe 역시 `tests/e2e/mock_server.py` + `--output-dir export.json` 조합으로 같은 패턴을 40개 계약 테스트로 프로덕션 수준까지 끌어올렸습니다.

더 중요한 연결은 Google Research의 [**Harness²**](2026-12-06-harness2.html)입니다. Harness²와 Mistral Vibe는 **"모델 가중치를 고정하고 하네스만 개선해 점수를 올린다"**는 동일한 명제를 서로 다른 층위에서 입증했습니다. Mistral Vibe가 **엔지니어가 수작업으로 설계한 결정적 Rust 런타임(오류 복구·압축·V8 PTC)**으로 범용 코딩 점수를 +11점 끌어올렸다면, Harness²는 그 위에서 돌아가는 **프롬프트·가드레일·스킬·스크립트 8종 표면**을 정답 없는 행동 대조(`Propose–Probe–Compose`)로 자동 진화시킵니다. 둘은 경쟁이 아니라 완벽한 상호 보완 관계입니다.

*[그림] 런타임 개입 강도와 표면 확장성 축에 배치한 6종 하네스 지형도와 실무 시나리오별 선택 기준입니다.*

## 종합 판단: 무엇을 가져가고, 어디를 주의해야 하는가

Mistral Vibe v3.2.9 해부에서 얻은 가장 값진 교훈은 **"에이전트 하네스 엔지니어링은 프롬프트 문구 다듬기가 아니라, 모델의 실패 확률 분포를 결정적 시스템 코드로 흡수하는 제어 공학"**이라는 사실입니다. Mistral 5 Nano 같은 6.7B 활성 MoE 모델이 $0.105/$0.30이라는 초저가 API 단가로 Coding Agent Index 42점에 도달한 배경에는 `text_tool_call_recovery.rs`, `output_limit_recovery.rs`, `repeated_tool_failure.rs`, `overflow.rs`의 `r × 4/3` 보정, 그리고 16 MiB V8 `run_typescript`와 `large_output` 타입 추론이라는 구체적인 시스템 장치가 있었습니다.

따라서 **① Mistral 5 Nano/Flash나 오픈웨이트 소형 MoE·로컬 모델로 비용 효율적인 코딩 에이전트를 운영하려는 팀**, **② 사내 커스텀 코딩 에이전트나 멀티 에이전트 런타임을 만들면서 Apache-2.0 레퍼런스 구현(Rust 결정적 상태 머신, 3중 복구, tree-sitter 셸 비밀 차단, V8 PTC)을 참고·이식하려는 팀**에 Mistral Vibe v3.2.9는 당장 뜯어볼 가치가 충분합니다.

반면 도입·포크 전에 반드시 짚고 넘어가야 할 제약 네 가지도 분명합니다.

1. **공개 미러의 Rust `cargo test` 픽스처 6종 누락:** `harness/core/tests/fixtures/checkpoints/`가 빠져 있어 오픈소스 체크아웃 그대로는 Rust 단위 테스트를 컴파일할 수 없습니다(릴리스 벤치마크와 Python 34,333개 테스트는 정상 동작). Rust 코어를 직접 포크해 수정하려면 픽스처 복원이나 해당 `include_str!` 분리가 필요합니다.
2. **무거운 바이너리·빌드 발자국:** 내장 V8(`deno_core`)과 Ratatui TUI 덕분에 PyO3 `_native.abi3.so`가 58 MB, `vibe-rs`가 37 MB이며 소스 체크아웃 첫 실행 시 Rust 툴체인(`cargo`) 컴파일에 1분 27초가 걸립니다. 초경량 스크립트형 CLI를 원한다면 Pi Coding Agent가 훨씬 가볍습니다.
3. **OS 샌드박스의 실험 플래그 상태와 macOS `/tmp` 경계:** ADR 0024 Seatbelt/bubblewrap 샌드박스는 아직 `experimental_enable_sandbox` 뒤에 있으며 기본값이 OFF입니다. 또한 macOS `/tmp → /private/tmp` 환경에서 `jq` 외부 읽기 및 보호 경로 테스트 5건이 실패했듯, 프로덕션 격리가 필수라면 당분간 컨테이너나 워크트리 격리를 병행해야 합니다.
4. **제네릭 백엔드 연결 시 `known_models.py` 샘플링 보호 확인:** 모의 서버 실측에서 `backend = "generic"`으로 연결하면 `mistral-5-nano` 별칭이어도 와이어에 `temperature`가 실렸습니다. Mistral 5 계열을 서드파티 프록시나 호환 게이트웨이로 붙일 때는 샘플링 파라미터 거절 여부를 반드시 점검해야 합니다.

## 부록: 격리 실행 환경, 실측 로그 및 재현 명령

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (Apple M4 Pro), Python 3.12.13 (`uv 0.13.4`), `rustc 1.97.1` / `cargo 1.97.1`, 외부 API 키 0개·오프라인 격리 디렉터리(`/tmp/mistral-vibe-lab`) |
| 대상 저장소·커밋 | `mistralai/mistral-vibe` `v3.2.9` (`41cad90b`, 2026-12-23, Apache-2.0, GitHub API 기준 스타 5,781 · 포크 872 · 오픈 이슈 475) |
| 코드베이스 규모 | 총 1,333,151줄 — `harness/core/src` 114,712줄(Rust), `vibe/cli-rust/src` 155,328줄(Rust), `harness/runtimes/python` 104,959줄, `vibe/` 331,403줄, `tests/` 626,749줄 |
| 설치·바이너리·테스트 | `uv sync --group dev` 147패키지 1m 58s (`mistralai-vibe-harness==0.1.53`, `_native.abi3.so` 58 MB) · `vibe-rs` 37 MB (1m 27s 빌드) · `pytest --collect-only` 34,333건(46.89s) · 4개 핵심 스위트 15,917 PASS / 6 FAIL(macOS `/private/tmp` 5 + timeout 1) · Rust `cargo test`는 미러 누락 픽스처 6종으로 미컴파일 |
| Rust 릴리스 벤치마크 | `benchmark-engine`(100세션·14스레드·10,000조회): create 0.623 ms, inspect 0.090 μs, checkpoint 0.339 μs, restore 0.528 ms, concurrent\_apply 0.041 ms, close 0.109 ms(누수 0) · `benchmark-tool-discovery`(500도구): render p50 0.745 ms(p95 0.814 ms), `best_match` p50 3.377 ms(p95 3.464 ms < 10 ms), `details` p50 8.7 μs(p95 8.9 μs) |
| 직접 시뮬레이션 & E2E | PyO3 `_native.HarnessSession` 6대 시나리오 전수 확인(텍스트 툴콜 폐기·코드펜스 수락, 출력 절단 3분기, 키 순서 정규화 3회 중단, 20,675B→1,736B 91.6% 스필, V8 `Promise.all` 2병렬 지시자, `context_overflow` `r=1.3333`) · `_shell_secret_dumps` 12명령 매트릭스 · `vibe -p` `127.0.0.1` 모의 서버 E2E 2.58s(`calc.py` 실제 수정, 11도구 16,781 B, 시스템 프롬프트 21,237자, `export.json` 9,435 tok) |
| 1차 출처 벤치마크 | Artificial Analysis Coding Agent Index v2.1 (FrontierCode-AA 2.0 + Terminal-Bench 4.1 + SWE-Atlas-QnA-AA): Mistral 5 Nano(95.2B/6.7B MoE, 1M, $0.105/$0.30) 31→42(+11점), Mistral 5 Flash(422B/24B MoE, 1M, $0.21/$0.60) 43→47(+4점) |

```
# 1) 격리 클론 및 Python·Rust 환경 설치
git clone --depth 150 https://github.com/mistralai/mistral-vibe.git /tmp/mistral-vibe-lab
cd /tmp/mistral-vibe-lab
uv sync --group dev

# 2) Rust 코어 릴리스 벤치마크 실행 (외부 API 키 불필요)
cd harness/core
cargo run --release --features benchmark --bin benchmark-engine
cargo run --release --features benchmark --bin benchmark-tool-discovery

# 3) 핵심 pytest 스위트 및 무키 모의 서버 E2E 계약 테스트
cd /tmp/mistral-vibe-lab
.venv/bin/pytest -n auto tests/app_server/smart_approve/ tests/app_server/approvals/ tests/app_server/test_completion_facts.py -q
.venv/bin/pytest tests/e2e/test_mock_server.py tests/e2e/test_programmatic_headless_contract.py tests/e2e/test_programmatic_reasoning_effort.py -q
```
