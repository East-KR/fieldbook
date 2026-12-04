---
name: fast-anything
description: 앱을 프로파일링해 가장 느린 순수 함수를 고르고, 실제 호출을 녹화해 Rust 크레이트와 TASK.md를 만든 뒤, 코딩 에이전트가 쓴 Rust 포트를 녹화 호출로 대조해 같을 때만 바꿔 끼우는 CLI·Claude Code 플러그인·MCP 서버. Node·TypeScript 핫스팟을 Rust(napi-rs)로 옮기거나, 포트 검증 방식과 JS 대비 실제 이득, 브라우저 코드에 안 맞는 이유를 볼 때 읽는다.
aliases: ["fast-anything", "fast anything", "@el4cteo/fast-anything", "EL4CTEO/fast-anything", "패스트 애니싱", "Rust 포트", "느린 5%만 Rust로"]
metadata:
  type: tool
  repo: EL4CTEO/fast-anything
  homepage: https://github.com/EL4CTEO/fast-anything
  license: MIT
  tags: [AI×FE, 성능, Rust, MCP]
  status: tried
  last_verified: 2026-12-01
  sources: [2026-12-01-fast-anything, 2026-12-01-truss, 2026-12-02-skills-over-mcp]
  goals: [dev-workflow]
  use_when: "Node·TypeScript 스크립트에서 순수 함수 하나가 실행 시간 대부분을 쓰고, 에이전트가 쓴 Rust 포트를 녹화한 실제 호출과 엣지 케이스로 대조해 같을 때만 바꿔 끼우고 싶을 때. as-is/to-be 스냅숏 비교 스크립트가 1.78s → 222ms(8.1배)였고 verify가 빈 입력 버그(27/460)를 잡았다(1회)."
  avoid_when: "브라우저 코드(Node 네이티브 애드온이라 `process is not defined`), DOM·I/O 코드나 호출당 가벼운 함수, JS 알고리즘부터 고칠 여지가 있을 때(같은 요령을 JS로만 적용해도 6배였고 Rust 몫은 약 1.3배), 팀·CI에 Rust 툴체인을 둘 수 없을 때."
  install_risk: medium
  cost: "npm 설치 1.4초(바이너리 2.8MB), 포트 하나에 .fast/ 192MB, 첫 cargo check 6.3초(크레이트 26MB), verify 6.4~7.4초, 앱 1.78s → 222ms(JS만 고치면 0.30s)(1회)"
  evidence: one-run
---

## Current picture

- fast-anything은 `scan`(프로파일링) → `port`(실제 호출 녹화 + Rust 크레이트·TASK.md 생성) → 에이전트가 `src/lib.rs` 작성 → `verify`(릴리스 빌드 후 녹화 호출·엣지 케이스 대조) → `enable`(바꿔 끼우기) → `bench` 순서로 느린 함수 하나만 Rust로 옮기는 CLI다. Rust는 코딩 에이전트(또는 사람)가 쓴다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 직접 써 본 것: npm 0.9.0(레포는 0.9.2, 53161c9), Apple M5 Pro 48GB, Node 22.23.3, Rust 1.97.1, Node·TypeScript 예제 앱(화면 160개 as-is/to-be 스냅숏 줄 diff)에서 `diff.diffLines` 하나를 사람이 직접 포트했다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `scan`은 실행 시간의 92.2%가 `diff.diffLines`라고 보고 "✓ port it"을 붙였다. 프로파일러 오버헤드는 1.0배였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- verify는 460개 케이스(녹화 128 + 숨김 32 + 엣지 100 + 변형 200)로 대조했다. `.lines()`를 쓴 1차 포트는 빈 입력에서 27/460 불일치로 잡혔고, `split('\n')` 2차는 460/460에 호출당 7.1배, 줄 번호(u32) 매기기 3차는 460/460에 호출당 14배였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `bench`: 앱 전체 1.78s → 222ms(8.1배, CPU 7.8배, A/A ±1.1%). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 같은 줄 번호 요령을 JS로만 적용해도 1.80s → 0.30s(6배)였고 Rust 포트는 0.23s였다. 이 예제에서 Rust만의 몫은 약 1.3배였다. 도구가 보여 주는 배수는 항상 원래 JS 대비다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `disable` 후 `diff.ts` SHA-256이 처음과 같았다(바이트 단위 복원). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 브라우저에서는 쓸 수 없다. 포트는 `target-cpu=native` Node 네이티브 애드온이고, enable된 모듈은 headless Chromium에서 `process is not defined`로 실행되지 않았다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 가장 중요한 주의점: `go --agent claude`/`--agent codex`는 에이전트 CLI를 `acceptEdits`/`--full-auto`로 띄우고, TASK.md(실제 인자 값 일부)가 모델 제공자로 간다. `recordings.jsonl`에는 실제 인자가 통째로 남는다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (아이디어, 2026-12-02) 스킬을 Skills over MCP로 옮기면 지침(`fast_scan` 실행 안내)과 명령 실행 통로(`fast_scan`)가 같은 서버가 된다. 서버 스킬이 시키는 Bash는 Claude Code 평소 권한 규칙을 따르므로 `fast_scan` 호출 승인을 유지한다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 다른 섹션: Verdict, What it is, How to run, Node backend, Verify, Observed results, JS vs Rust, MCP server, Plugins and skill, Limits and gotchas, Security and privacy, Use cases, Related. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Verdict

- (판정) 에이전트가 쓴 성능 포트를 검증하는 장치로 쓸 만하다: `scan`이 실행 시간의 92.2%를 쓰는 함수를 짚었고, verify는 460개 케이스(녹화 128 + 숨김 32 + 엣지 100 + 변형 200)로 `.lines()`를 쓴 1차 포트의 빈 입력 불일치(27/460)를 잡았다. 앱이 실제로 넘긴 160개에는 빈 문자열이 없어 녹화만으로는 놓쳤을 버그다(1회). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (판정) 배수는 항상 원래 JS 대비라 JS부터 고친다: 같은 줄 번호 요령을 JS에만 적용해도 1.80s → 0.30s(6배)였고 Rust 포트는 0.23s로 Rust만의 몫은 약 1.3배였다. `disable` 뒤 원본 파일은 바이트 단위로 복원됐다(1회). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (판정) 쓰지 말 곳: 브라우저 코드(enable된 모듈이 `process is not defined`로 통째로 실패), 엔트리 스크립트의 함수, I/O·DOM 코드. 애드온은 `target-cpu=native`라 머신마다 다시 빌드하고, 로드 실패는 `catch {}`로 조용히 원본으로 돈다([[cautions-low]] 264번). [[legacy-modernization]]의 비교 스크립트 가속처럼 Node 검증 스크립트에 맞다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2(켜야 생기는 모드와 큰 디스크). 기본 흐름은 작업 폴더에서 끝나지만(설치 스크립트 없음, 가짜 HOME 비어 있음, 네트워크 포트 없음), `go --agent`를 줄 때 에이전트 CLI를 `acceptEdits`·`--full-auto`로 띄우고 실제 인자 일부가 든 TASK.md를 모델 제공자로 넘긴다(소스 기준, [[cautions-medium]] 34번). MCP `fast_scan`은 받은 명령을 그대로 실행하고(49번), `recordings.jsonl`에 실제 인자가 통째로 남으며 TASK.md는 커밋될 수 있다(77번). 포트 하나에 `.fast/` 192MB, 크레이트는 기본 `~/.cargo`에 받고([[cautions-low]] 245번), `doctor`는 PATH의 `claude`·`codex` `--version`을 실행한다(215번). 낮추는 법: 합성 워크로드로 `port`, `--agent` 없이 TASK.md를 확인한 뒤 넘기기, `CARGO_HOME`을 작업 폴더로, MCP는 호출마다 승인. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## What it is

- README 문구는 "Don't rewrite it in Rust. Rewrite the 5% that's slow."이다. 2026-11-21에 공개됐고 2026-12-01 기준 스타 5,207개, MIT 라이선스다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 지원 언어: Python, JavaScript/TypeScript, Ruby, Java, Kotlin, Go, PHP, C/C++, C#, R. Node 포트는 napi-rs로 만든 네이티브 애드온(`.node`)이다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 배포: npm `@el4cteo/fast-anything`(플랫폼별 미리 빌드한 바이너리를 optionalDependencies로 받는 런처), `cargo install fast-anything`, Claude Code 플러그인, Codex 플러그인, stdio MCP 서버(`fast-anything mcp`). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 레포 Cargo.toml·CHANGELOG는 0.9.2인데 2026-12-01 npm 최신은 0.9.0이었다(npm이 레포보다 늦음). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 명령: `scan`, `port`, `verify`, `enable`, `disable`, `bench`, `report`, `status`, `doctor`, `go`(한 번에). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## How to run

- 설치(작업 폴더 안): `npm install --no-audit --no-fund @el4cteo/fast-anything@0.9.0` — 설치 스크립트 없음, 패키지 2개, 1.4초, 바이너리 `@el4cteo/fast-anything-darwin-arm64` 2.8MB. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 격리 실행: `env -i`, 가짜 HOME, `CARGO_HOME=<work>/cargo-home`, `RUSTUP_HOME=~/.rustup`, PATH에서 `~/.local/bin`(claude, codex) 제외. 이 상태에서 모든 명령이 동작했다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast-anything doctor` — cargo, 언어 런타임, bun, deno, claude, codex, adb를 확인한다. "✓ ready to scan", "✓ ready to port". [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast-anything scan --calibrate -- node app.ts` — 앱 실행 명령을 `--` 뒤에 그대로 붙인다. `--calibrate`는 프로파일러 없이 3번 더 돌려 오버헤드를 보여 준다. `--explain`은 실행 없이 무엇을 프로파일할지만 보여 준다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast-anything port diff.diffLines` → `.fast/ports/diff.diffLines/`(Cargo.toml, build.rs, src/lib.rs, TASK.md, recordings.jsonl). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast-anything verify diff.diffLines` → `fast-anything enable diff.diffLines` → `fast-anything bench` → `fast-anything report` → `fast-anything disable diff.diffLines`. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `FAST_ANYTHING_DISABLE=1 node app.ts`로 enable 상태에서도 한 번만 원본 JS를 돌린다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- Node 22.23은 TypeScript 타입을 지우고 바로 실행해서 `node app.ts`로 빌드 없이 scan할 수 있었다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Node backend

- scan은 V8 `--cpu-prof`(샘플링)를 쓴다. 호출 횟수는 없다("this profiler samples the stack instead of counting calls"). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 엔트리 스크립트의 함수는 ✗: "lives in the entry script, which runs on import: put its main code under if (import.meta.main) (or require.main === module)". [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- port는 앱을 한 번 더 돌리며 모듈 끝에 임시 블록을 붙여 호출을 녹화하고, 끝나면 파일을 원래대로 되돌린다. 160번 호출 중 160번을 녹화했다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 생성된 `src/lib.rs`는 `#[napi(js_name = "diffLines", catch_unwind)] pub fn diff_lines(before: String, after: String) -> Result<f64>`와 `todo!()`였다. TS `string`→`String`, `number`→`f64`. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 생성된 크레이트는 napi-rs 크레이트다: `Cargo.toml` 의존성 `napi` 3(`serde-json` 기능), `napi-derive` 3, 빌드 의존성 `napi-build` 2, `crate-type = ["cdylib"]`. napi-rs는 원문이 하나뿐이라 노드를 만들지 않고 이 섹션에 모았다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- enable은 원래 함수를 두고 모듈 끝에 `// >>> fast-anything: <id> >>>` 블록을 붙인다. ESM에서는 `diffLines = process.getBuiltinModule("node:module").createRequire(import.meta.url)("./.fast/lib/fa_diff_difflines.node").diffLines;`를 `try { } catch {}`로 감싼다. 애드온 로드에 실패하면 조용히 원본이 남는다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 블록의 `if (!process.env.FAST_ANYTHING_DISABLE)`는 `try` 밖에 있다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `.fast/lib`의 애드온은 `target-cpu=native`로 빌드돼 머신마다 다시 빌드해야 한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 첫 `cargo check`는 crates.io에서 napi 관련 크레이트 36개(26MB)를 받는 데 6.3초 걸렸다. verify 한 번(빌드+대조)은 6.4~7.4초였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Verify

- TASK.md는 녹화 128개 중 예시 8개를 보여 주고, 32개(5개 중 1개)는 held out으로 숨긴다: "32 more recorded calls are held out: verify checks them too and reports a mismatch there without the values." [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- TASK.md 규칙: 엣지 케이스까지 같은 결과, JS 문자열은 UTF-16(`s.encode_utf16()`), 숫자는 f64(2^53), -0 구분, 빈 float 합은 `fold(0.0, ...)`, 호출 경계에서 큰 입력 복제 금지, `#[napi(js_name = ..., catch_unwind)]` 유지. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- verify 케이스 구성: 녹화 128 + 숨김 32 + 엣지 케이스 100(녹화 값을 짧게 줄이거나 비우거나 키운 입력, 원본이 답함) + 변형 200(녹화 값을 줄인 입력, 원본이 답함) = 460. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `before.lines()`로 줄을 나눈 1차 포트: `✗ 27/460 calls don't match`, 실패는 `(edge) diffLines("", "…")` expected 4 got 3. JS `"".split("\n")`은 `[""]`, Rust `"".lines()`는 빈 결과라서 생긴 차이다. 앱이 실제로 넘긴 160개에는 빈 문자열이 없었다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- verify는 결과가 맞아도 호출당 더 느린 포트는 켜지 않는다(README). 호출당 시간을 잴 수 없을 만큼 가벼운 포트도 켜지 않는다(CHANGELOG 0.8.9). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Observed results

- scan: `diff.diffLines` total 92.2% / self 92.2%, `app.ts:makeScreen` 1.7% ✗, `app.ts:migrate` 1.0% ✗. 프로파일 1.78s, 프로파일러 없이 1.76s. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 2차 포트(문자열 비교 DP 그대로): 호출당 10.5ms → 1.5ms, 7.1배. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 3차 포트(줄마다 u32 번호 후 정수 비교 DP): 호출당 10.6ms → 745.3µs, 14배. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- enable 후 `node app.ts` 0.232s, `FAST_ANYTHING_DISABLE=1` 1.787s, 출력 동일("160 screens compared, 34827 changed lines"). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- bench: "node app.ts is 8.1× faster end to end (median of 5 rounds, 7.7–8.1×; CPU time 7.8×; A/A ±1.1%)". [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `report`는 `.fast/report.md`와 `.fast/report.svg`(어두운 배경 고정 카드)를 만든다. report.md는 460개를 모두 "recorded real calls"로 적지만 실제 녹화는 160개였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `status`: `diff.diffLines ● on (Rust) 14× per call`, disable 후 `○ verified, off`. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## JS vs Rust

- 같은 앱에서 `diff.ts`만 JS로 줄 번호(Map) + `Int32Array`로 고친 버전을 함께 5라운드 쟀다: 원래 JS 1.80s, JS 고친 버전 0.30s, Rust 포트 0.23s(중앙값). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 이 예제에서 이득의 대부분(6배)은 알고리즘에서 왔고 Rust는 그 위에 약 1.3배를 더했다. 단, 알고리즘을 바꾸지 않은 단순 Rust 옮김도 호출당 7.1배였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- verify·bench의 배수는 원래 JS 대비라서 JS로 먼저 고칠 여지가 있는지는 알려 주지 않는다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## MCP server

- `fast-anything mcp`는 stdio JSON-RPC MCP 서버이고 protocol `2025-06-18`로 응답했다. serverInfo 이름은 `fast-anything` 0.9.0. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 도구 8개: `fast_scan(android, calibrate, command, device, duration, path)`, `fast_port(id, path, samples)`, `fast_verify(id, path)`, `fast_enable(force, id, path)`, `fast_disable(id, path)`, `fast_bench(path, runs)`, `fast_report(path)`, `fast_status(path)`. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast_status`는 마지막 bench의 before/after/A/A 통계를 JSON으로 돌려줬다. 클라이언트가 stdin을 닫자 exit 0. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `fast_scan`은 실행할 명령을 `command` 배열로 받아 그대로 실행한다. 서버를 붙이면 에이전트가 명령을 실행할 통로가 하나 더 생긴다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Plugins and skill

- (실행 안 함) Claude Code: `/plugin marketplace add EL4CTEO/fast-anything`, `/plugin install fast-anything@fast-anything`. 플러그인에는 슬래시 명령 `/fast`, 스킬, MCP 서버 설정이 들어 있다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (실행 안 함) Codex: `codex plugin marketplace add EL4CTEO/fast-anything`. MCP만: `claude mcp add fast-anything -- fast-anything mcp`. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `go --agent claude`는 `claude -p --permission-mode acceptEdits`에 `Bash(cargo build:*)` 같은 명령을 허용해 띄우고, `--agent codex`는 `codex exec --full-auto`로 띄운다(소스로 확인, 실행 안 함). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 동봉 스킬은 민감한 데이터가 있으면 합성·정제한 워크로드로 녹화하라고 권한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (아이디어) 스킬을 Skills over MCP로 옮기면 지침(`fast_scan` 실행 안내)과 받은 명령을 그대로 실행하는 통로(`fast_scan`)가 같은 출처가 된다. 서버 스킬의 Bash 사용은 Claude Code 권한 규칙을 따르니 도구 호출 승인을 그대로 둔다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Limits and gotchas

- 최상위에 있고, 결정적이고, 평범한 데이터(숫자, 문자열, 배열, 객체)를 주고받는 함수만 옮길 수 있다(README). 엔트리 스크립트에 있는 함수는 ✗. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 포트는 Node 네이티브 애드온이라 브라우저에서 돌 수 없다. enable된 모듈을 브라우저 ES 모듈로 넣으면 `process is not defined`로 모듈 전체가 실패했다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `.fast/` 아래가 192MB가 됐다(릴리스 빌드 `target` 106MB, `ports` 81MB에 cargo check 디버그 산출물과 녹화 19MB 포함, `holdout` 4.7MB). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 첫 빌드는 crates.io에서 크레이트를 받는다. 사내망·오프라인에서는 미리 준비가 필요하다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 팀원, CI, 서버 모두 Rust 툴체인이 필요하고 `.fast/lib`는 머신마다 다시 빌드해야 한다. 배포 흐름은 확인하지 않았다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- npm 패키지(0.9.0)가 레포(0.9.2)보다 늦다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Security and privacy

- `recordings.jsonl`(19MB)에 실제 인자가 통째로 저장된다. `.fast/.gitignore`가 `*.jsonl`을 제외하지만 TASK.md 예시 줄에는 실제 값 앞부분(110자)이 들어가고 TASK.md는 제외 대상이 아니다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `--agent`를 쓰면 TASK.md 내용(실제 인자 일부)이 에이전트를 거쳐 모델 제공자로 간다. 에이전트는 `acceptEdits`(claude) 또는 `--full-auto`(codex)로 돈다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `cargo build`는 `build.rs`와 의존 크레이트의 빌드 코드를 실행한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- `doctor`는 PATH의 `claude`, `codex`를 `--version`으로 실행한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 격리 실행에서 fast-anything은 HOME에 설정·캐시를 쓰지 않았다(가짜 HOME이 비어 있음). 네트워크 포트를 열지 않는다(MCP는 stdio). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Use cases

- (해 봄) as-is/to-be 화면 스냅숏 비교 같은 Node 검증 스크립트: 8.1배, 460개 케이스로 결과 동일 근거. JS로 먼저 고치고 부족할 때 포트하는 순서를 권한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (부분: scan만 해 봄) 빌드·데이터 변환 스크립트(목 데이터, CSV·엑셀 변환, i18n, 코드 생성)에서 Rust 없이 scan으로 고칠 함수 찾기. 순수 계산을 별도 모듈로 빼는 리팩터링 길잡이. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (아이디어) SSR 서버의 무거운 순수 함수(`scan --duration 30`). 번들링된 SSR에서 `.node` 로드가 살아남는지는 미확인. 서버 이미지에 Rust 빌드 단계 필요. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (아이디어) Claude Code 플러그인·MCP로 에이전트의 성능 개선에 verify를 검증 장치로 붙이기. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (해 봄, 부적합) 브라우저 코드, DOM·I/O 코드, 호출당 너무 가벼운 함수. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## Related

- [[mcp]] — stdio MCP 서버, 도구 8개, protocol 2025-06-18. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[claude-code]] — 플러그인(`/fast`), `go --agent claude`가 `claude -p --permission-mode acceptEdits`로 띄움. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[agent-skills]] — 레포에 든 스킬이 scan→port→verify 루프를 안내하고 민감 데이터는 합성 워크로드로 녹화하라고 권함. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[legacy-modernization]] — as-is/to-be 스냅숏 비교 스크립트를 빠르게 하는 데 써 봄. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- napi-rs — 포트가 쓰는 Node 네이티브 애드온 바인딩. 노드 없이 이 노드의 Node backend에 모았다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[codex]] — `go --agent codex`가 `codex exec --full-auto`로 띄우는 호스트, Codex 플러그인. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[truss]] — 에이전트가 쓴 코드를 믿는 다른 방식. fast-anything은 녹화한 실제 호출과 엣지 케이스로 대조하고, Truss는 계약을 모든 입력에 대해 증명한다(Truss에서 `first + visible` 오버플로 가능성은 테스트 입력으로는 통과하지만 빌드에서 거부됐다). [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[skills-over-mcp]] — 지침과 실행 통로가 같은 서버가 되는 경우의 주의(아이디어).
