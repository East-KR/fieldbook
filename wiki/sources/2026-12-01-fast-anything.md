---
name: 2026-12-01-fast-anything
description: "원문 글: fast-anything, 느린 함수만 Rust로. 앱을 프로파일링해 병목 함수를 찾고, 코딩 에이전트가 작성한 Rust 포트를 실제 호출 기록과 대조해 결과가 일치할 때만 교체하는 CLI입니다. Claude Code 플러그인과 MCP 서버도 함께 제공합니다."
metadata:
  type: "article"
  title: "fast-anything, 느린 함수만 Rust로"
  date: "2026-12-01"
  repo: "EL4CTEO/fast-anything"
  tags: ["AI×FE", "성능", "Rust", "MCP"]
  reading_minutes: 20
  byline: "github.com/EL4CTEO/fast-anything 읽는 데 20분 npm 0.9.0, 레포 0.9.2 (53161c9)"
  human_page: "../../site/2026-12-01-fast-anything.html"
---

# fast-anything, 느린 함수만 Rust로

앱을 프로파일링해 병목 함수를 찾고, 코딩 에이전트가 작성한 Rust 포트를 실제 호출 기록과 대조해 결과가 일치할 때만 교체하는 CLI입니다. Claude Code 플러그인과 MCP 서버도 함께 제공합니다.

## 요약

프로파일링으로 병목 순수 함수 하나를 찾아 Rust 네이티브 애드온으로 교체하고 실제 호출 기록으로 입출력 동치성을 검증하는 CLI입니다. 스냅숏 diff 함수를 직접 이식해 앱 전체 속도를 8.1배 높였으나 동일 기법을 JS에만 적용해도 6배가 단축되었습니다.

**판정: Node 순수 연산 가속과 병목 탐색에 조건부 권장** Node 환경의 무거운 순수 계산 함수라면 verify가 460개 케이스로 결과 일치를 보장해 안전하게 교체할 수 있습니다. 다만 보고되는 배수는 최초 원본 대비이므로 JS 알고리즘 개선을 먼저 시도해야 하며 브라우저 코드에는 사용할 수 없습니다.

### 5단계 동작 구조와 예제 측정치

1. **scan**: V8 프로파일러로 실행 시간의 92.2%를 차지한 `diff.diffLines`를 특정했습니다.
2. **port**: 실제 호출 160건을 녹화하고 napi-rs 크레이트 골격과 `TASK.md`를 생성합니다.
3. **Rust 구현**: 원래 코딩 에이전트 역할이나 이번 검증에서는 직접 3차에 걸쳐 작성했습니다.
4. **verify**: 합성 케이스를 포함한 460건 대조로 1차 포트의 빈 문자열 버그를 차단했습니다.
5. **enable 및 bench**: 앱 전체 시간이 1.78초에서 222ms로 줄었고 `disable` 시 원본 파일이 복원됩니다.

### 전면 재작성 대신 느린 순수 함수 하나만 분리해 이식합니다

빌드 스크립트, 대용량 CSV 변환, SSR 서버, 화면 이관 스냅숏 대조처럼 Node에서 실행되는 작업이 느릴 때 병목은 대개 함수 한두 개에 몰려 있습니다. 하지만 해당 함수만 Rust로 옮기려면 napi 바인딩과 결과 동치 검증을 직접 구축해야 합니다.

fast-anything은 계측과 검증, 교체 인프라를 도구가 맡고 Rust 코드 작성만 코딩 에이전트에 위임합니다. 이번 실험에서는 검증 단계의 버그 검출력과 실제 속도 향상 폭, 그리고 알고리즘 개선 대비 순수 Rust 기여분을 대조했습니다.

**fast-anything CLI 담당**

- 프로파일링 기반 병목 함수 탐색
- 실제 호출 인자 및 반환값 녹화
- 릴리스 빌드 및 460건 결과 동치 대조
- 모듈 하단 교체 블록 부착과 원상 복원

**코딩 에이전트 담당**

- `TASK.md` 명세를 읽고 `src/lib.rs` 구현
- 이번 검증에서는 사람이 직접 작성해 대조

### 비공개 호출 세트와 합성 엣지 케이스로 과적합 포트를 막습니다

Node 앱 대상 `scan`은 V8 프로파일러로 함수별 시간 비중과 이식 가능 여부를 판정하고, `port`는 실제 호출을 최대 500개까지 녹화합니다. 결과물은 napi-rs 네이티브 애드온(`.node`)이며 `enable`은 원본 코드는 둔 채 파일 끝에 재할당 블록만 덧붙입니다.

핵심은 `verify`입니다. 녹화분 중 20%를 에이전트에 숨긴 held out 세트로 분리하고 빈 입력이나 비ASCII 문자열 같은 엣지 케이스 정답을 원본 함수로 미리 구해 함께 대조합니다.

*[그림] 다섯 단계 흐름과 이번 예제에서 측정된 단계별 실제 수치입니다. 3단계는 에이전트 대신 직접 구현했습니다.*

### 화면 160개 비교 앱에서 실행 시간 92.2% 병목 함수를 찾았습니다

레거시 화면 160개의 as-is/to-be 텍스트 스냅숏 변경 줄 수를 최장 공통 부분열(LCS) 동적 계획법으로 계산하는 Node 및 TypeScript 앱을 작성했습니다. 초기 실행 시간은 1.77초였습니다.

`scan` 결과 실행 시간의 92.2%가 `diff.diffLines` 하나에 몰려 이식 대상으로 판정됐고 엔트리 파일 내 함수들은 분리 가이드와 함께 제외되었습니다. 이어 `port`로 호출 160건을 녹화하자 19MB 크기의 `recordings.jsonl`에 실제 인자 전문이 기록되었습니다.

- 92.2 %: `diffLines` 단일 함수 실행 시간 비중, scan 1회
- 160 건: `port` 단계에서 녹화한 실제 함수 호출 수
- 32 건: `TASK.md`에서 숨겨 둔 검증 전용 held out 호출 수

### 미등장 빈 문자열 버그를 verify가 잡아냈고 3차 포트에서 14배 빨라졌습니다

1차 시도에서 줄 분리에 Rust의 `.lines()`를 썼더니 460건 중 27건이 탈락했습니다. 빈 문자열 입력에서 JS의 `split("\n")`은 길이 1 배열을, Rust의 `.lines()`는 빈 결과를 반환하는 차이 때문이었습니다.

실제 앱 호출 160건에는 빈 문자열이 없었으나 verify가 자동 합성한 빈 입력 케이스가 결함을 잡아냈습니다. 빌드부터 검증까지 6.4~7.4초면 끝나 3차 정수 번호 매핑까지 빠르게 개선했습니다.

1. **1차 `.lines()` 사용**: 460건 중 27건 불일치, 빈 문자열 입력에서 줄 수가 1 모자라 차단되었습니다.
2. **2차 `split('\n')` 수정**: 460건 전수 일치, 단순 이식만으로 호출당 10.5ms에서 1.5ms로 7.1배 단축되었습니다.
3. **3차 줄 번호 정수 매핑**: 고유 줄마다 `u32` 번호를 부여해 정수 비교로 바꾸자 호출당 14배까지 향상되었습니다.

### 네이티브 애드온 활성화 후 앱 전체 실행 시간이 8.1배 줄었습니다

`enable`로 `diff.ts` 하단에 애드온 재대입 블록을 붙인 뒤 `bench`로 교차 반복 측정하자 앱 전체 시간이 1.78초에서 222ms로 단축되었고 원본 간 A/A 편차는 ±1.1%였습니다.

다만 리포트 생성 명령이 합성 케이스 300건을 포함한 460건 전체를 `recorded real calls`로 표기하는 문구 오류가 확인되었습니다.

- 1.78초 → 222ms: Rust 포트 적용 후 앱 전체 시간 8.1배 단축, bench 1회
- ±1.1 %: 원본 함수 반복 측정 간 A/A 잡음 수준
- 460 / 460 건: 녹화 128, 비공개 32, 엣지 100, 변형 200건 전수 일치

### 동일한 줄 번호 매핑을 JS에 적용하자 JS만으로도 6배 빨라졌습니다

언어 효과와 알고리즘 효과를 분리하기 위해 `Map`과 `Int32Array`를 쓴 동일한 줄 번호 매핑 로직을 JS로 구현해 5라운드 중앙값을 비교했습니다.

초기 1.80초였던 앱이 JS 알고리즘 수정만으로 0.30초(6배)까지 단축되었고 Rust 포트는 이를 0.23초로 약 1.3배 더 줄였습니다. 도구가 표시하는 배수는 항상 최초 원본 기준이므로 포팅 전에 JS 내부 개선 여지를 먼저 따져 봐야 합니다.

*[그림] 5라운드 wall time 중앙값 비교입니다. 원본 JS 1.80초, 개선한 JS 0.30초, Rust 포트 0.23초이며 출력 결과는 모두 동일했습니다.*

### 파일 원상 복원은 완벽했으나 브라우저 런타임에서는 실행되지 않습니다

`disable`을 실행하자 추가된 블록이 제거되며 `diff.ts`의 SHA-256 해시가 최초 상태와 바이트 단위로 일치했습니다.

반면 활성화 상태의 모듈을 headless Chromium에서 ES 모듈로 로드하자 `process is not defined` 오류로 즉시 멈췄습니다. 산출물 자체가 호스트 CPU 전용 Node 네이티브 애드온이므로 서버와 브라우저가 공유하는 모듈에는 적용할 수 없습니다.

**Node 런타임**

- `disable` 후 원본 파일 SHA-256 해시 완전 일치
- `FAST_ANYTHING_DISABLE=1`로 즉시 원본 우회 실행
- 머신 CPU 종속 빌드로 배포 환경마다 재빌드 필요

**브라우저 런타임**

- 로드 즉시 `process is not defined` 참조 오류 발생
- Node 전용 `.node` 애드온 구조라 실행 불가
- 클라이언트 코드는 JS 개선이나 Web Worker 필요

### 검증 결과

**된 것**

- 실제 호출에 없던 빈 문자열 합성 케이스로 1차 포트의 버그를 차단함
- `disable` 실행 후 `diff.ts`가 최초 파일과 바이트 단위로 일치함

**안 된 것과 아쉬운 점**

- 8.1배 단축 중 대부분인 6배가 Rust 전환이 아닌 알고리즘 개선 효과였음
- `report.md`가 합성 케이스 300건까지 `recorded real calls`로 표기함

### 적합한 상황

**적합한 경우**

- Node 기반 검증, 빌드, 데이터 변환 스크립트의 무거운 순수 연산
- Rust 설치 없이 `scan` 명령만으로 병목 함수를 빠르게 찾을 때

**맞지 않는 경우**

- 브라우저에서 실행되거나 클라이언트와 공유하는 모듈, `process` 참조 오류 발생
- 파일 및 네트워크 I/O, DOM 조작, 엔트리 스크립트 최상위에 묶인 함수

### 활용 시나리오

- **화면 스냅숏 대조 같은 Node 검증 스크립트를 가속할 때** [직접 확인]: 전체 시간을 8.1배 단축하고 460건 동치성 근거를 확보했습니다. 다만 JS 줄 번호 매핑만으로도 6배 빨라졌으므로 JS 개선을 먼저 시도해야 합니다.
- **느린 빌드나 데이터 변환 스크립트에서 병목 함수를 찾을 때** [일부 확인]: `scan`은 Rust 없이도 동작해 시간 소모 비중을 바로 보여 줍니다. I/O나 전역 상태가 섞인 함수는 포팅 대상에서 제외됩니다.
- **SSR 서버의 고비용 순수 연산 함수만 분리해 가속할 때** [아이디어]: `scan --duration 30`으로 일정 시간 프로파일링하는 방식이며 번들링된 서버 코드의 `.node` 로드 호환성은 별도 확인이 필요합니다.
- **코딩 에이전트의 성능 최적화 코드에 회귀 검증을 붙일 때** [아이디어]: 플러그인이나 MCP로 연결해 에이전트가 작성한 코드의 입출력 일치를 460건 케이스로 검증하는 구성이며 직접 실행하지는 않았습니다.
- **브라우저 클라이언트 코드의 연산 속도를 높이려 할 때** [직접 확인]: Node 전용 네이티브 애드온이라 브라우저에서 돌지 않으며 활성화 모듈 로드 시 즉시 `process is not defined` 오류가 발생했습니다.

### 설치 전 확인 사항

- [중간] `go --agent`는 에이전트 CLI를 `acceptEdits`나 `--full-auto` 모드로 실행하며 실제 인자 일부가 담긴 `TASK.md`를 모델 제공자로 전송합니다, 소스 확인.
- [중간] `recordings.jsonl`에 실제 호출 인자 전문이 평문 저장되므로 민감 데이터는 반드시 합성 입력으로 녹화해야 합니다.
- [중간] MCP 서버의 `fast_scan` 도구는 전달받은 명령 배열을 그대로 실행합니다.
- [낮음] 첫 빌드에 crates.io 접근이 필요하고 예제 `.fast/` 폴더가 192MB를 차지했으며 애드온은 머신마다 다시 빌드해야 합니다.

### 시작 명령

```
npm install @el4cteo/fast-anything          # 프로젝트 로컬 설치 (README는 npm i -g)
npx fast-anything scan -- node app.ts        # 병목 비중 및 포팅 가능 여부 진단
npx fast-anything port <id>                  # 호출 녹화 + Rust 크레이트 + TASK.md 생성
# TASK.md를 참고해 src/lib.rs 구현 (직접 작성 또는 코딩 에이전트)
npx fast-anything verify <id> && npx fast-anything enable <id>
npx fast-anything bench                      # 원상 복원: npx fast-anything disable <id>
```

## 세 줄 요약

- fast-anything은 앱을 프로파일링해 실행 시간 비중이 가장 큰 순수 함수를 찾아내는 CLI입니다. 해당 함수의 실제 입출력 호출을 녹화해 Rust 크레이트 골격과 작업 지시서(TASK.md)를 생성하며, 코딩 에이전트가 Rust 구현을 채우면 녹화 호출과 엣지 케이스를 재실행해 결과가 완전히 같을 때만 교체합니다.
- 화면 스냅숏을 비교하는 Node 및 TypeScript 예제에서 diff 함수 하나를 직접 포팅했습니다. 빈 문자열 입력을 잘못 처리한 1차 포트는 verify 단계에서 차단되었고, 수정한 포트를 적용하자 앱 전체 실행 시간이 1.78초에서 222ms로 8.1배 단축되었습니다. 다만 동일한 정수 번호 비교 기법을 JS에 먼저 적용해도 0.30초까지 줄어들어 순수 Rust 전환 효과는 약 1.3배였습니다.
- Node 빌드 스크립트, 대용량 데이터 변환, SSR 서버처럼 Node 환경에서 도는 무거운 순수 연산에 적합하며 브라우저 런타임 코드에는 사용할 수 없습니다. Rust 포팅 없이 scan 명령만으로 병목 함수를 찾는 용도로도 유용합니다.

프런트엔드 개발 환경에서도 빌드 스크립트, 목 데이터 생성, 엑셀 및 CSV 변환, SSR 서버, 레거시 현대화용 as-is/to-be 화면 비교 스크립트 등 Node에서 실행되는 코드가 많습니다. 이런 작업이 느려지는 원인은 대개 연산이 몰리는 함수 한두 개지만, 해당 함수만 Rust로 옮기려면 napi 바인딩과 빌드 설정, 입출력 동치 검증까지 직접 챙겨야 합니다.

fast-anything은 이 과정을 도구와 코딩 에이전트의 역할 분담으로 단순화합니다. 전체 재작성 대신 느린 5%만 Rust로 바꾸자는 표어(Don't rewrite it in Rust. Rewrite the 5% that's slow.)와 함께 2026년 11월 21일 공개되어 열흘 만에 GitHub 스타 5천 개를 넘겼습니다. 병목 탐색, 호출 녹화, Rust 빌드와 결과 대조, 모듈 교체는 도구가 수행하고 실제 Rust 코드 작성은 에이전트가 맡습니다.

이번 검증에서는 verify 단계가 잘못된 포트를 실제로 걸러 내는지, Node 앱 전체 속도가 얼마나 개선되는지, 그리고 단축된 시간이 Rust 언어 덕분인지 알고리즘 개선 덕분인지 세 가지를 확인했습니다.

## 프로파일링부터 동치 검증 및 모듈 교체까지의 5단계 구조

전체 흐름은 다섯 단계입니다. `scan`이 프로파일러 아래에서 앱을 1회 실행해 함수별 시간 비중과 포팅 가능 여부를 판정합니다. 이어서 `port`가 앱을 다시 실행하며 대상 함수의 실제 인자와 반환값을 최대 500개까지 녹화하고 단일 함수용 Rust 크레이트와 작업 지시서 `TASK.md`를 생성합니다. 코딩 에이전트가 `TASK.md`를 참고해 `src/lib.rs`를 구현하면, `verify`가 릴리스 빌드 후 녹화 호출을 대입해 원본 결과와 대조합니다. 전수 일치하고 속도가 개선되면 `enable`로 교체하고 `bench`로 앱 전체 시간을 측정합니다.

Node 환경에서 scan은 V8 내장 `--cpu-prof`를 사용합니다. 호출 녹화 시에는 대상 모듈 파일 끝에 임시 래퍼 블록을 붙였다가 종료 즉시 원본으로 복원합니다. 포팅 결과물은 napi-rs로 컴파일한 네이티브 애드온(`.node`)이며, enable 역시 모듈 끝에 함수 재할당 블록만 덧붙이는 방식이라 원본 JS 코드는 그대로 보존됩니다. 환경변수 `FAST_ANYTHING_DISABLE=1`을 지정하면 일시적으로 원본이 실행되고 `disable`을 실행하면 추가된 블록이 제거됩니다.

핵심 안전장치는 verify 단계입니다. 녹화한 호출 5개 중 1개를 에이전트에 공개하지 않는 검증 전용(held out) 세트로 분리해 예시 값만 하드코딩한 구현을 차단합니다. 여기에 빈 입력, 대용량 입력, 비ASCII 문자열 같은 엣지 케이스와 녹화 입력을 축소한 변형 케이스를 원본 함수에 먼저 실행해 정답을 확보한 뒤 Rust 결과와 대조합니다. 모든 케이스가 일치하고 호출당 실행 시간까지 단축되어야 활성화할 수 있습니다.

*[그림] fast-anything의 다섯 단계 구조와 이번 예제에서 측정된 단계별 수치입니다. 3단계 Rust 구현은 원래 코딩 에이전트 역할이나 이번 검증에서는 직접 작성했습니다.*

설치 경로는 다양합니다. npm 패키지 `@el4cteo/fast-anything`은 플랫폼별 사전 빌드 Rust 바이너리를 optionalDependencies로 내려받는 런처이며 `cargo install fast-anything`으로 직접 빌드할 수도 있습니다. 동일 저장소에 슬래시 명령 `/fast`, 스킬, MCP 설정을 포함한 Claude Code 및 Codex 플러그인이 함께 들어 있고 `fast-anything mcp`로 stdio MCP 서버도 구동됩니다. 지원 언어는 Python, JavaScript/TypeScript, Ruby, Java, Kotlin, Go, PHP, C/C++, C#, R입니다.

배포 버전에는 소폭 시차가 있었습니다. 커밋 53161c9 기준 저장소의 Cargo.toml과 CHANGELOG는 0.9.2였으나 검증 시점의 npm 최신 배포본은 0.9.0이었습니다. 실제 실행은 npm 0.9.0으로 진행했으며 라이선스는 MIT입니다.

## Node 스냅숏 비교 앱을 활용한 포팅 및 알고리즘 대조 실험

Apple M5 Pro(48GB), Node 22.23.3, Rust 1.97.1 환경에서 검증했습니다. 로컬 설치와 doctor 점검 후 예제 앱을 작성해 scan, port, 3회에 걸친 Rust 구현 및 verify, enable과 bench, disable 복원 순서로 진행하고 마지막에 MCP 서버와 브라우저 호환성을 확인했습니다. 모든 명령은 `env -i`로 환경변수를 비운 격리 HOME에서 실행했으며 로그 생략 구간은 …로, 사용자 경로는 `~`로 표기했습니다.

### 전역 설치 대신 작업 디렉터리 로컬 설치

공식 README는 `npm i -g` 전역 설치를 안내하지만 시스템 오염을 피하기 위해 작업 폴더 내부에 설치했습니다. 별도 설치 스크립트 없이 런처와 2.8MB 크기의 darwin-arm64 바이너리 패키지 두 개만 내려받아 1.4초 만에 완료되었습니다.

```
cd ~/Desktop/Dev/OSS/work/fast-anything/tool
npm install --no-audit --no-fund @el4cteo/fast-anything@0.9.0
```

*실행 결과*

```
added 2 packages in 1s
```

이후 모든 실행은 격리 래퍼 스크립트로 감쌌고 cargo가 내려받는 의존 크레이트도 작업 폴더 안에 쌓이도록 `CARGO_HOME`을 지정했습니다. PATH에서 `~/.local/bin`을 제외한 이유는 다음 doctor 단계와 연결됩니다.

```
# scripts/env.sh (W = ~/Desktop/Dev/OSS/work/fast-anything)
exec env -i HOME=$W/home TMPDIR=$W/home/tmp NO_COLOR=1 \
  CARGO_HOME=$W/cargo-home RUSTUP_HOME=~/.rustup \
  PATH=$W/tool/node_modules/.bin:<node 22 bin>:~/.cargo/bin:/usr/bin:/bin:/usr/sbin:/sbin \
  "$@"
```

### doctor 명령의 외부 CLI 버전 호출 확인

`doctor`는 언어별 런타임과 cargo 설치 상태를 점검합니다. scan 단계는 대상 앱의 런타임만 있으면 되지만 port 단계부터는 Rust 툴체인이 필수입니다.

```
fast-anything doctor
```

*실행 결과*

```
⚡ fast-anything v0.9.0
  ✓ cargo    cargo 1.97.1 (c980f4866 2026-06-30)
  ✗ python   Python 3.9.6 too old, 3.10 or newer is needed
  ✓ node     v22.23.3
  ✗ ruby     ruby 2.6.10p210 (2022-04-12 revision 67958) [universal.arm64e-darwin25] too old, 3.3 or newer is needed
  ✓ java     openjdk 25.0.4 2026-07-21 LTS
  · go       not found (for Go apps (1.22+)): https://go.dev/dl
…
  · claude   not found (--agent claude): https://claude.com/claude-code
  · codex    not found (--agent codex): npm i -g @openai/codex
  · adb      not found (for scan --android: ranks an Android app's methods with simpleperf on the device): https://developer.android.com/tools/adb
✓ ready to scan
✓ ready to port
```

소스 코드 확인 결과 doctor는 PATH에서 탐색한 도구마다 `--version`을 호출하며 여기에 `claude --version`과 `codex --version`도 포함됩니다. 단순 버전 조회라 위험하지는 않으나 호스트 에이전트 CLI 호출을 막기 위해 두 바이너리가 위치한 `~/.local/bin`을 PATH에서 제외했고 출력에도 두 항목이 not found로 표시되었습니다. Python과 Ruby 버전 경고는 Node 예제 실행과 무관합니다.

### 화면 160개 as-is/to-be 스냅숏을 대조하는 예제 앱 작성

레거시 화면 현대화 검증을 모사해 무거운 순수 함수 하나를 포함한 Node 및 TypeScript 앱을 작성했습니다. 검색 폼과 600~1,200행 규모 그리드를 가진 화면 160개의 텍스트 스냅숏을 합성한 뒤, to-be 스냅숏에서는 날짜 형식을 `2026-11-03`에서 `2026.11.03`으로 바꾸고 일부 행 가감과 버튼 문구 변경을 적용해 화면별 변경 줄 수를 계산합니다.

변경 줄 수를 계산하는 `diffLines`는 두 텍스트의 줄 단위 최장 공통 부분열(LCS)을 동적 계획법으로 구합니다. 줄 수가 n, m일 때 n×m회 비교가 발생해 화면 크기에 따라 연산량이 급증합니다. 엔트리 파일인 `app.ts`가 데이터를 합성해 출력하고 핵심 계산 함수는 별도 모듈 `diff.ts`에 분리했습니다.

```
// Text diff helpers for screen snapshots.

/** Lines that differ between two snapshots (removed + added), from the longest common subsequence of lines. */
export function diffLines(before: string, after: string): number {
  const a = before.split("\n");
  const b = after.split("\n");
  const n = a.length;
  const m = b.length;
  let prev = new Array(m + 1).fill(0);
  let cur = new Array(m + 1).fill(0);
  for (let i = 1; i <= n; i++) {
    for (let j = 1; j <= m; j++) {
      cur[j] = a[i - 1] === b[j - 1] ? prev[j - 1] + 1 : Math.max(prev[j], cur[j - 1]);
    }
    [prev, cur] = [cur, prev];
  }
  return n + m - 2 * prev[m];
}
```

```
time node app.ts
```

*실행 결과*

```
160 screens compared, 34827 changed lines
  SCR-0082: 317 lines
  SCR-0035: 316 lines
  SCR-0123: 309 lines

real	0m1.774s
```

Node 22.23은 별도 트랜스파일 없이 TypeScript 타입을 제거하고 바로 실행하므로 `node app.ts` 명령만으로 구동되며 초기 실행 시간은 1.77초였습니다.

### scan 프로파일링으로 실행 시간 92% 병목 함수 특정

`scan` 뒤에 평소 앱 실행 명령을 그대로 전달하면 프로파일링이 수행됩니다. `--calibrate` 플래그를 추가하면 프로파일러 미적용 상태로 3회 선행 실행해 계측 오버헤드 배수를 함께 산출합니다.

```
fast-anything scan --calibrate -- node app.ts
```

*실행 결과*

```
⚡ fast-anything v0.9.0
▸ profiling node app.ts
▸ timing it 3 times without the profiler
✓ node app.ts ran in 1.78s under the profiler
  without it the app takes 1.76s (median of 3): the profiler made it 1.0× slower, and shares are of the profiled run

   #  function                        total              self      calls  verdict
   1  diff.diffLines                  ████████▎  92.2%  92.2%          -  ✓ port it
   2  app.ts:makeScreen               ▏           1.7%   1.7%          -  ✗ lives in the entry script, which runs on import: put its main code under if (import.meta.main) (or require.main === module)
   3  app.ts:migrate                  ▏           1.0%   1.0%          -  ✗ lives in the entry script, which runs on import: put its main code under if (import.meta.main) (or require.main === module)

  ! this profiler samples the stack instead of counting calls, so there are no call counts

  what the app printed is in ~/Desktop/Dev/OSS/work/fast-anything/app/.fast/app.log
  → fast-anything port diff.diffLines
```

측정 결과 전체 실행 시간의 92.2%가 `diff.diffLines` 하나에 집중되어 `port it` 판정을 받았습니다. 데이터 합성 함수인 `makeScreen`과 `migrate`는 포팅 불가 판정이 나왔는데, 엔트리 스크립트 안에 선언되어 있어 녹화를 위해 모듈을 import하는 순간 앱 전체가 실행되기 때문입니다. 출력에는 메인 로직을 `if (import.meta.main)` 블록으로 감싸라는 구체적인 해결 방법도 함께 안내됩니다. V8 샘플링 프로파일러 특성상 정확한 호출 횟수를 세지 않아 calls 열은 비어 있으며 프로파일러 오버헤드는 1.0배로 무시할 수준이었습니다.

### port 실행으로 실제 호출 160개 녹화 및 napi-rs 크레이트 생성

```
fast-anything port diff.diffLines
```

*실행 결과*

```
⚡ fast-anything v0.9.0
▸ running the app again to record real calls to diff.diffLines
✓ recorded 160 real calls to diff.diffLines (of 160 made)
✓ Rust crate ready: ~/Desktop/Dev/OSS/work/fast-anything/app/.fast/ports/diff.diffLines
  Have your coding agent follow TASK.md and write src/lib.rs, then:
  → fast-anything verify diff.diffLines
```

`port`를 실행하자 앱이 1회 구동되며 `diffLines` 호출 160건이 전수 녹화되었습니다. `.fast/ports/diff.diffLines/` 경로 아래에 napi-rs 크레이트(`Cargo.toml`, `build.rs`, `src/lib.rs`)와 `TASK.md`, 입출력 기록 파일 `recordings.jsonl`이 생성되었습니다. `src/lib.rs`에는 TypeScript 타입(`string`은 `String`, `number`는 `f64`)을 반영한 함수 시그니처와 `todo!()` 본문이 준비됩니다.

```
#[napi(js_name = "diffLines", catch_unwind)]
#[allow(unused_variables)]
pub fn diff_lines(before: String, after: String) -> Result<f64> {
    todo!("port diff.diffLines")
}
```

`TASK.md`는 코딩 에이전트에 전달하는 구현 명세서입니다. 원본 함수 코드와 실제 입출력 예시 8건에 더해 JS와 Rust 간 동작 차이 주의사항이 정리되어 있습니다.

*실행 결과*

```
## Real calls

fast-anything recorded 128 real calls (out of 160 while the app ran). A few:

diffLines("<h1>거래처 관리 (SCR-0000)</h1>\n<form id=\"search\">\n  <label>거래처명</label><input name=\"거래처명\" class=…  ->  245
…
32 more recorded calls are held out: verify checks them too and reports a mismatch there without the values.

## Rules

- Same result for every input, edge cases included: empty input, zero, negatives, NaN and infinity, non-ASCII text, very long input. verify tests these too.
- JavaScript strings are UTF-16: `.length`, indexing and `charCodeAt` count UTF-16 code units. Use `s.encode_utf16()` for anything index- or length-based (bytes are fine after checking `is_ascii()`).
- JavaScript numbers are f64. Integer math is exact only up to 2^53; use `f64` unless the values are clearly small integers.
…
- Each call crosses from JavaScript into Rust: keep conversions cheap, don't clone big inputs.
…
```

녹화된 160건 중 5개 중 1개꼴인 32건은 에이전트에 노출하지 않는 held out 검증용으로 분리됩니다. 주의할 점은 19MB 크기의 `recordings.jsonl`에 실제 호출 인자 전문이 평문으로 저장된다는 사실입니다. 자동 생성되는 `.fast/.gitignore`가 `*.jsonl` 커밋은 막아 주지만 `TASK.md` 예시에도 실제 인자 앞부분 110자가 포함되므로 민감 데이터를 다루는 앱은 반드시 합성 데이터로 녹화해야 합니다.

### 1차 포트 시도: .lines() 줄 분리 차이로 엣지 케이스 27건 탈락

에이전트 대신 `TASK.md` 지침을 따라 직접 Rust 코드를 작성했습니다. 1차 시도에서는 원본 JS 로직을 그대로 옮기면서 줄 분리 함수만 Rust 표준인 `.lines()`를 사용했습니다.

```
pub fn diff_lines(before: String, after: String) -> Result<f64> {
    let a: Vec<&str> = before.lines().collect();
    let b: Vec<&str> = after.lines().collect();
    let (n, m) = (a.len(), b.len());
    let mut prev = vec![0u32; m + 1];
    let mut cur = vec![0u32; m + 1];
    for i in 1..=n {
        for j in 1..=m {
            cur[j] = if a[i - 1] == b[j - 1] { prev[j - 1] + 1 } else { prev[j].max(cur[j - 1]) };
        }
        std::mem::swap(&mut prev, &mut cur);
    }
    Ok((n + m) as f64 - 2.0 * prev[m] as f64)
}
```

```
fast-anything verify diff.diffLines
```

*실행 결과*

```
⚡ fast-anything v0.9.0
▸ building fa_diff_difflines (release)
▸ replaying 160 recorded calls against the Rust port
✗ 27/460 calls don't match
    (edge) diffLines("", "<h1>거래처 관리 (SCR-0000)</h1>\n<form id=\"search\">\n  <tr><td>NEW</td>")
      expected 4
      got      3
    (edge) diffLines("<h1>거래처 관리 (SCR-0000)</h1>\n<form id=\"search\">\n  <label>거래처명</lab", "")
      expected 4
      got      3
…
✗ diff.diffLines doesn't match the original yet
```

verify 실행 결과 총 460개 검증 케이스 중 27건이 불일치로 탈락했습니다. 실패 원인은 한쪽 입력이 빈 문자열인 엣지 케이스였습니다. JS의 `"".split("\n")`은 빈 요소 하나가 든 길이 1 배열 `[""]`을 반환하지만 Rust의 `"".lines()`는 길이 0인 빈 이터레이터를 반환해 계산 결과가 1만큼 어긋났습니다. 실제 앱 호출 160건에는 빈 문자열이 없었으므로 녹화 데이터만 대조했다면 놓쳤을 결함이며, verify가 자동 생성한 축소 및 빈 입력 케이스 덕분에 사전 차단되었습니다.

### 2차 포트 시도: `split('\n')` 수정으로 460건 전수 통과 및 호출당 7.1배 단축

줄 분리 로직 두 곳을 JS 동작과 동일한 `split('\n')`으로 수정한 뒤 다시 검증했습니다.

```
    let a: Vec<&str> = before.split('\n').collect();
    let b: Vec<&str> = after.split('\n').collect();
```

*실행 결과*

```
▸ building fa_diff_difflines (release)
▸ replaying 160 recorded calls against the Rust port
✓ 460/460 calls give the same result (128 recorded + 32 held out + 100 edge cases + 200 derived)
✓ diff.diffLines per call: 10.5ms in JavaScript, 1.5ms in Rust: 7.1× faster
  → fast-anything enable diff.diffLines
```

공개 녹화본 128건, 비공개 held out 32건, 엣지 케이스 100건, 축소 변형 200건을 합친 460건 전수가 일치했습니다. 동일 입력 재측정 기준 호출당 시간이 10.5ms에서 1.5ms로 줄어 알고리즘 변경 없는 단순 이식만으로도 호출당 7.1배 속도가 향상되었습니다.

### 3차 포트 시도: 고유 줄 정수 번호 매핑 적용으로 호출당 14배 달성

`TASK.md`의 성능 최적화 지침에 맞춰 내부 반복문의 반복 문자열 비교를 제거했습니다. 고유한 줄 문자열마다 `u32` 정수 번호를 먼저 부여하고 DP 배열 비교 시 정수끼리만 대조하도록 바꿨으며 핵심 DP 점화식은 유지했습니다.

```
//! Rust port of diff.diffLines (diff.ts:4), generated by fast-anything.
//! Attempt 3: the same LCS DP, but each distinct line gets a u32 id first,
//! so the inner loop compares integers instead of strings. Equal lines get equal ids,
//! so the result is the same as comparing the strings.

use napi::bindgen_prelude::*;
use napi_derive::napi;
use std::collections::HashMap;

#[napi(js_name = "diffLines", catch_unwind)]
pub fn diff_lines(before: String, after: String) -> Result<f64> {
    let mut ids: HashMap<&str, u32> = HashMap::new();
    let mut intern = |line| {
        let next = ids.len() as u32;
        *ids.entry(line).or_insert(next)
    };
    // split('\n') like JavaScript: "" is one empty line, a trailing "\n" adds an empty line
    let a: Vec<u32> = before.split('\n').map(&mut intern).collect();
    let b: Vec<u32> = after.split('\n').map(&mut intern).collect();
    let m = b.len();
    let mut prev = vec![0u32; m + 1];
    let mut cur = vec![0u32; m + 1];
    for &x in &a {
        let (mut diag, mut left) = (0u32, 0u32);
        for (j, &y) in b.iter().enumerate() {
            let up = prev[j + 1];
            let v = if x == y { diag + 1 } else { up.max(left) };
            cur[j + 1] = v;
            diag = up;
            left = v;
        }
        std::mem::swap(&mut prev, &mut cur);
    }
    Ok((a.len() + m) as f64 - 2.0 * prev[m] as f64)
}
```

*실행 결과*

```
✓ 460/460 calls give the same result (128 recorded + 32 held out + 100 edge cases + 200 derived)
✓ diff.diffLines per call: 10.6ms in JavaScript, 745.3µs in Rust: 14× faster
  → fast-anything enable diff.diffLines
```

수정 후 호출당 속도 향상 폭이 14배로 뛰었습니다. 세 차례 시도 모두 릴리스 빌드부터 460건 검증 완료까지 6.4~7.4초밖에 걸리지 않아 수정 후 재검증 주기가 짧았습니다. 최초 `cargo check` 실행 시에는 crates.io에서 napi 관련 크레이트 36개(26MB)를 내려받느라 6.3초가 소요되었습니다.

### enable 교체 및 bench 측정 결과 앱 전체 실행 시간 8.1배 단축

```
fast-anything enable diff.diffLines
cat diff.ts
```

*실행 결과*

```
✓ diff.diffLines now runs in Rust
  → fast-anything bench

// Text diff helpers for screen snapshots.
…
export function diffLines(before: string, after: string): number {
  …
}

// >>> fast-anything: diff.diffLines >>>
// Uses the verified Rust port. FAST_ANYTHING_DISABLE=1 runs the JavaScript above instead.
// Undo with:  fast-anything disable diff.diffLines
if (!process.env.FAST_ANYTHING_DISABLE) {
  try {
    diffLines = process.getBuiltinModule("node:module").createRequire(import.meta.url)("./.fast/lib/fa_diff_difflines.node").diffLines;
  } catch {}
}
// <<< fast-anything: diff.diffLines <<<
```

`enable`은 원본 함수 코드는 건드리지 않고 `diff.ts` 파일 맨 끝에 `createRequire`로 `.fast/lib` 내 네이티브 애드온을 로드해 `diffLines` 식별자에 재대입하는 블록을 추가합니다. ESM 환경에서도 모듈 내부 재대입이 반영되어 이를 가져다 쓰는 `app.ts`는 네이티브 함수를 호출하게 되며, 애드온 로드에 실패하면 빈 `catch {}` 블록을 거쳐 조용히 원본 함수로 폴백합니다.

```
time node app.ts
time env FAST_ANYTHING_DISABLE=1 node app.ts
```

*실행 결과*

```
## Rust port (enabled)
160 screens compared, 34827 changed lines
  SCR-0082: 317 lines
  SCR-0035: 316 lines
  SCR-0123: 309 lines

real	0m0.232s
…
## FAST_ANYTHING_DISABLE=1 (original JS)
160 screens compared, 34827 changed lines
  SCR-0082: 317 lines
  SCR-0035: 316 lines
  SCR-0123: 309 lines

real	0m1.787s
```

교체 직후 출력 결과는 동일하면서 전체 실행 시간은 1.787초에서 0.232초로 단축되었습니다. 이어 실행한 `bench`는 라운드마다 원본 2회와 Rust 포트 1회를 순서를 섞어 실행하고 원본 간 편차(A/A)를 측정 잡음 지표로 함께 제시합니다.

```
fast-anything bench
```

*실행 결과*

```
⚡ fast-anything v0.9.0
▸ timing node app.ts (5 rounds of JavaScript twice and Rust once, rotated)

  JavaScript   ████████████████████████ 1.78s
  Rust         ███                      222ms

✓ node app.ts is 8.1× faster end to end (median of 5 rounds, 7.7–8.1×; CPU time 7.8×; A/A ±1.1%)
  → fast-anything report
```

벤치마크 결과 앱 전체 시간이 1.78초에서 222ms로 줄어 8.1배 빨라졌고 A/A 잡음은 ±1.1%로 안정적이었습니다. `fast-anything report`를 실행하면 PR 첨부용 `report.md`와 공유 카드 `report.svg`가 생성되며 카드 배경이 다크 테마 고정이라 본문에는 싣지 않았습니다. 다만 생성된 `report.md` 표가 실제 녹화 160건과 합성 케이스 300건을 합친 460건 전체를 `recorded real calls`로 표기하는 부정확함이 확인되었습니다.

### 동일한 정수 번호 매핑을 JS에 적용한 공정 비교: JS 단독 6배 개선

3차 시도의 속도 향상이 순수 Rust 덕분인지 줄 번호 매핑 알고리즘 덕분인지 분리하기 위해 앱을 별도 폴더에 복제하고 `diff.ts`만 JS에서 동일한 기법(Map 기반 줄 번호 부여 및 `Int32Array` 사용)으로 수정했습니다.

```
// Same LCS DP as app/diff.ts, with the line-interning trick from the Rust port, in plain JS.
export function diffLines(before: string, after: string): number {
  const ids = new Map<string, number>();
  const intern = (line: string) => {
    let id = ids.get(line);
    if (id === undefined) { id = ids.size; ids.set(line, id); }
    return id;
  };
  const a = Int32Array.from(before.split("\n"), intern);
  const b = Int32Array.from(after.split("\n"), intern);
  const m = b.length;
  let prev = new Int32Array(m + 1);
  let cur = new Int32Array(m + 1);
  for (let i = 0; i < a.length; i++) {
    const x = a[i];
    let diag = 0, left = 0;
    for (let j = 0; j < m; j++) {
      const up = prev[j + 1];
      const v = x === b[j] ? diag + 1 : (up > left ? up : left);
      cur[j + 1] = v; diag = up; left = v;
    }
    [prev, cur] = [cur, prev];
  }
  return a.length + m - 2 * prev[m];
}
```

원본 JS, 알고리즘을 개선한 JS, 3차 Rust 포트 세 버전을 라운드마다 1회씩 번갈아 실행하며 총 5라운드를 측정했습니다.

```
scripts/timing.sh   # 라운드마다 원래 JS(FAST_ANYTHING_DISABLE=1), js-intern/, Rust 포트를 한 번씩
```

*실행 결과*

```
round 1  original-js 1.80s  js-intern 0.31s  rust-port 0.24s
round 2  original-js 1.79s  js-intern 0.30s  rust-port 0.22s
round 3  original-js 1.82s  js-intern 0.30s  rust-port 0.22s
round 4  original-js 1.77s  js-intern 0.30s  rust-port 0.23s
round 5  original-js 1.83s  js-intern 0.30s  rust-port 0.23s
```

*[그림] 5라운드 wall time 중앙값 비교입니다. 실행 결과 출력은 세 버전 모두 160 screens compared, 34827 changed lines로 일치했습니다.*

측정 결과 초기 1.80초였던 실행 시간이 JS 코드 개선만으로 0.30초(6배 향상)까지 줄었고, Rust 포트는 이를 0.23초로 약 1.3배 추가 단축했습니다. 이번 예제에서 얻은 성능 이득의 대부분은 언어 전환이 아니라 자료구조와 비교 방식 개선에서 나왔습니다. 물론 문자열 비교를 그대로 둔 2차 단순 이식도 호출당 7.1배 빨랐으므로 Rust 자체 이점도 분명히 존재하지만, 도구가 출력하는 배수는 항상 최초의 비효율적인 JS 대비 수치이므로 포팅 전에 JS 수준 최적화 여지를 먼저 점검해야 합니다.

### disable 실행 시 바이트 단위 원본 파일 완벽 복원

```
fast-anything disable diff.diffLines
shasum -a 256 diff.ts
```

*실행 결과*

```
✓ diff.diffLines is back to the original code

e4b3054c1dbd5094be6d4a44069f293e270f5a88096fe7ef6b07727cf85517ff  diff.ts
--- before port:
e4b3054c1dbd5094be6d4a44069f293e270f5a88096fe7ef6b07727cf85517ff  diff.ts
```

`disable`을 실행하자 하단 교체 블록이 제거되며 `diff.ts`의 SHA-256 해시가 최초 상태와 정확히 일치했습니다. 녹화 시점의 임시 계측과 두 차례의 enable 및 disable 반복 후에도 바이트 단위 변경이 전혀 남지 않았습니다. 빌드된 Rust 포트는 `.fast/` 내부에 보존되어 `status`에서 `verified, off` 상태로 표시되며 재차 `enable`하면 즉시 활성화됩니다.

### stdio MCP 서버 구동 및 도구 목록 확인

`fast-anything mcp`는 표준 입출력 기반 MCP 서버로 동작합니다. 간단한 Python 스크립트로 프로세스를 띄워 initialize, tools/list, 읽기 전용 도구인 `fast_status` 호출을 검증했습니다.

```
python3 -I scripts/mcp_stdio.py   # 안에서 fast-anything mcp를 띄워 JSON-RPC를 주고받고 종료
```

*실행 결과*

```
server: fast-anything 0.9.0 | protocol 2025-06-18
instructions: fast-anything speeds up Python, Node.js, Ruby, Java, Go, PHP, C, C++ and C# apps by porting their hottest pure functions to Rust (PyO3 / napi-rs / a C ABI bridg…
tools (8):
- fast_scan(android, calibrate, command, device, duration, path)
- fast_port(id, path, samples)
- fast_verify(id, path)
- fast_enable(force, id, path)
- fast_disable(id, path)
- fast_bench(path, runs)
- fast_report(path)
- fast_status(path)
fast_status -> {
  "bench": {
    "aa": {
      "median": -0.46105206011126665,
…
exit 0
```

노출되는 도구는 총 8개로 CLI 하위 명령과 1대1로 대응합니다. `fast_port`가 반환한 `TASK.md` 본문을 보고 에이전트가 Rust 코드를 작성한 뒤 `fast_verify`를 호출하는 자동화 구조입니다. 다만 `fast_scan`이 전달받은 명령 배열(`command`)을 그대로 셸에서 실행하므로 MCP 연결 시 에이전트에 임의 명령 실행 경로가 열립니다. 전역 설정을 수정하는 Claude Code 플러그인 설치와 MCP 등록은 실행하지 않았으며 공식 README 안내 명령은 아래와 같습니다.

```
# 이번에는 실행하지 않았어요
/plugin marketplace add EL4CTEO/fast-anything        # Claude Code 안에서
/plugin install fast-anything@fast-anything
codex plugin marketplace add EL4CTEO/fast-anything   # Codex
claude mcp add fast-anything -- fast-anything mcp     # MCP만
```

### 브라우저 런타임 로드 시험: process 미정의 오류로 실행 불가

프런트엔드 프로젝트 내 공용 유틸리티 적용 가능성을 확인하기 위해 enable 상태인 `diff.ts`에서 타입 표기만 제거한 뒤 headless Chromium의 ES 모듈로 로드했습니다.

```
uv run --with playwright==1.63.0 python -I scripts/browser_check.py browser-check/diff-enabled.js
```

*실행 결과*

```
page text: loading
page errors: ['process is not defined']
```

로드 즉시 스크립트 실행이 중단되었습니다. 교체 블록 첫 줄의 `if (!process.env.FAST_ANYTHING_DISABLE)` 조건문이 `try` 블록 바깥에 위치해 `process` 전역 객체가 없는 브라우저 환경에서는 ReferenceError가 발생합니다. 설령 조건문을 감싸더라도 포팅 산출물 자체가 호스트 CPU에 맞춘(`target-cpu=native`) Node 전용 네이티브 애드온이므로 브라우저에서는 구동될 수 없습니다. 따라서 서버와 브라우저가 함께 import하는 공용 모듈에는 enable을 적용해서는 안 됩니다(Vite, webpack 번들러 통과 시의 동작은 별도 미확인).

## 검증으로 확인한 강점과 한계

### 확인한 강점

- verify 단계가 미묘한 동치성 버그를 실제로 차단했습니다. 실제 실행에서는 등장하지 않았던 빈 문자열 입력을 자동 합성해 원본과 대조한 덕분에 1차 포트의 줄 수 오차를 잡아냈고 녹화분 5분의 1을 비공개 세트로 분리해 과적합도 방지합니다.
- 원본 소스 코드 훼손이 없습니다. 모듈 하단 블록 탈부착 방식이라 비활성화 후 SHA-256 해시가 원본과 일치하며 `FAST_ANYTHING_DISABLE=1` 환경변수로 런타임 중 즉시 우회할 수 있습니다.
- 측정 신뢰도를 함께 제시합니다. scan은 프로파일러 계측 오버헤드를, bench는 원본 간 A/A 변동 폭을 나란히 출력합니다.
- 포팅 불가 판정을 받은 함수에 구체적인 사유와 코드 구조 분리 방법을 함께 안내합니다.
- `TASK.md`에 UTF-16 문자열 길이, f64 숫자 처리, -0 부호, 빈 배열 합산 등 JS와 Rust의 세부 규격 차이가 정리되어 있어 에이전트 없이 사람이 직접 이식할 때도 가이드로 유용합니다.

### 아쉬운 점과 한계

- 도구가 보고하는 배수는 최초 원본 대비 수치일 뿐 JS 내부 알고리즘 개선 여지는 알려 주지 않습니다. 이번 예제에서도 8.1배 단축 중 6배는 JS 코드 개선만으로 달성 가능했습니다.
- npm 레지스트리 배포 버전(0.9.0)이 저장소 최신 태그(0.9.2)보다 뒤처져 있습니다.
- `report.md` 요약 표가 합성 케이스 300건을 포함한 460건 전체를 `recorded real calls`로 잘못 표기하며 공유용 SVG 카드는 다크 테마로 고정되어 있습니다.
- 최초 빌드 시 crates.io 네트워크 다운로드가 필요해 폐쇄망에서는 사전 캐시 구성이 필요하며 빌드 산출물 용량이 큽니다. 이번 단일 함수 예제에서도 `.fast/` 폴더가 192MB(릴리스 빌드 106MB, cargo check 및 녹화 파일 합산 81MB)를 차지했습니다.
- 네이티브 애드온이 빌드 머신 아키텍처에 종속되므로 `.fast/lib`를 공유할 수 없고 팀원, CI, 운영 서버마다 Rust 툴체인으로 재빌드해야 합니다(컨테이너 배포 파이프라인은 미검증).

> **주의: 자동 실행 및 데이터 유출 주의사항**
>
> 소스 코드 확인 결과(직접 미실행) 자동화 명령인 `go --agent claude`는 `Bash(cargo build:*)` 권한을 열어 둔 채 `claude -p --permission-mode acceptEdits`로 실행되고 `--agent codex`는 `codex exec --full-auto`로 구동됩니다. 이 과정에서 실제 호출 인자 일부가 담긴 `TASK.md`가 외부 모델 제공자로 전송되며 `cargo build` 실행 시 의존 크레이트의 `build.rs` 코드가 수행됩니다. `recordings.jsonl`에도 호출 인자 전문이 기록되므로 실서비스 데이터 대신 합성 데이터로 녹화해야 하며 `doctor` 실행 시 PATH 내 `claude`, `codex` 바이너리의 `--version`이 호출됩니다.

## 실무 적용 시나리오

### as-is/to-be 대조 등 Node 기반 대량 검증 스크립트 가속, 직접 확인

이번 본문 예제로 직접 검증한 영역입니다. 화면 160개 스냅숏 대조 시간을 8.1배 단축했고 460건 입출력 동치성 근거를 확보했습니다. 실무 적용 시에는 JS 수준 자료구조 최적화를 먼저 적용해 본 뒤 추가 가속이 필요할 때 Rust 포트를 붙이는 순서를 권합니다.

### 빌드 및 데이터 변환 스크립트의 병목 함수 탐색, 일부 확인

`scan` 기능만 단독 실행해 확인한 활용법입니다. Rust 미설치 환경에서도 동작하므로 목 데이터 생성, CSV 및 엑셀 파싱, 다국어 리소스 변환, 코드 생성 스크립트에서 시간을 소모하는 함수를 즉시 찾아낼 수 있습니다. 문서상 숫자, 문자열, 배열, 순수 객체만 오가는 최상위 순수 함수만 포팅 가능하므로 I/O가 섞여 포팅 불가 판정이 나온 지점을 순수 연산 모듈로 분리하는 리팩터링 지표로도 쓸 수 있습니다.

### SSR 서버 내 고비용 순수 연산 함수 분리 가속, 아이디어

공식 README 기준 상시 구동 서버는 `scan --duration 30` 옵션으로 지정 시간 동안만 프로파일링할 수 있습니다. 마크다운 파싱, 대형 JSON 정규화, 검색 점수 산출처럼 요청마다 반복되는 순수 연산이 대상입니다. 교체 코드가 `process.getBuiltinModule`을 사용하므로 최신 Node 버전이 요구되며, Next.js나 Vite SSR 번들링 환경에서 `.node` 애드온 로드가 유지되는지는 별도 검증이 필요합니다.

### 코딩 에이전트의 성능 리팩터링 결과물 동치성 검증, 아이디어

Claude Code 플러그인이나 MCP 서버로 연결해 에이전트가 scan부터 verify까지 수행하게 하는 구상입니다. 사람이 에이전트의 최적화 코드를 한 줄씩 대조하기 어려울 때 460건 케이스 통과 기록이 객관적인 회귀 방지 근거가 됩니다. 에이전트 프롬프트에 JS 최적화를 먼저 시도한 뒤 부족할 때만 포팅하라는 제약을 두는 편이 효율적입니다.

### 브라우저 클라이언트 번들 코드 최적화에는 부적합, 직접 확인

직접 로드해 불가능함을 확인했습니다. 산출물이 Node 전용 네이티브 애드온인 데다 교체 코드가 브라우저에서 즉시 `process is not defined` 오류를 발생시킵니다. CHANGELOG 기준 호출당 시간이 계측 한계 미만인 초경량 함수는 verify가 활성화를 거부하고 DOM 및 네트워크 I/O 함수도 제외되므로 클라이언트 성능은 JS 알고리즘 개선이나 Web Worker로 해결해야 합니다.

## 도입 판단과 시작 방법

fast-anything은 전면 재작성 부담 없이 단일 병목 함수만 네이티브 코드로 교체하도록 설계된 도구이며, 그중에서도 미등장 엣지 케이스까지 합성해 검증하는 verify 단계의 완성도가 높습니다. 빈 문자열 버그를 사전에 차단하고 전체 실행 시간을 8.1배 줄였으나, 동일 예제에서 JS 알고리즘 개선만으로 6배 단축이 가능했다는 점을 함께 고려해야 합니다.

Node 환경에서 느리게 도는 연산 스크립트가 있다면 Rust 설치 없이도 앱 1회 실행 시간만으로 끝나는 `scan`부터 실행해 병목 비중을 확인해 보기를 권합니다.

```
npm install @el4cteo/fast-anything          # 프로젝트 안에 (README는 npm i -g)
npx fast-anything scan -- node app.ts        # 어느 함수가 느리고, 옮길 수 있는지
npx fast-anything port <id>                  # 실제 호출 녹화 + Rust 크레이트 + TASK.md
# TASK.md를 보고 src/lib.rs 작성 (직접 또는 코딩 에이전트)
npx fast-anything verify <id> && npx fast-anything enable <id>
npx fast-anything bench                      # 되돌리기: npx fast-anything disable <id>
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, 논리 CPU 18코어, Node 22.23.3, Rust 및 cargo 1.97.1(rustup), 캡처용 uv 및 Playwright 1.63.0 |
| 버전 | npm `@el4cteo/fast-anything` 0.9.0 및 바이너리 `@el4cteo/fast-anything-darwin-arm64` 2.8MB, 저장소 0.9.2, 커밋 53161c9, 2026-11-30 |
| 설치 및 첫 실행 소요 시간 | npm install 1.4초, 설치부터 첫 scan 완료까지 2분 이내, 최초 cargo check 6.3초(크레이트 36개 다운로드), verify 1회당 6.4~7.4초 |
| 라이선스 및 스타 | MIT, 스타 5,207개 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/fast-anything` (3.4MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/fast-anything` 총 221MB: `app/.fast` 192MB(릴리스 빌드 `target` 106MB, `ports` 81MB, `holdout` 4.7MB, 애드온 `lib` 612KB), `cargo-home` 26MB, `tool` 2.7MB |
| 폴더 밖에 남은 것 | `~/.npm` 캐시(npm install, npm view), `~/.cache/uv` 및 Playwright 브라우저 캐시 외 없음. 격리 HOME은 비어 있었고 `~/.cargo/registry` 용량 변화도 없었으며 홈 디렉터리에 설정이나 캐시를 생성하지 않음 |
| 상주 프로세스 | 없음. stdio MCP 서버는 클라이언트가 표준 입력을 닫자 종료 코드 0으로 즉시 종료되었으며 네트워크 포트는 사용하지 않음 |

```
# 1. 클론과 설치 (W = ~/Desktop/Dev/OSS/work/fast-anything)
git clone --depth 1 https://github.com/EL4CTEO/fast-anything.git ~/Desktop/Dev/OSS/repos/fast-anything   # 53161c9, 0.9.2
npm view @el4cteo/fast-anything versions          # 최신 0.9.0 (0.9.2 없음)
cd $W/tool && npm install --no-audit --no-fund @el4cteo/fast-anything@0.9.0   # 1.4초, 설치 스크립트 없음

# 2. 예제 앱 (app/package.json, app/app.ts, app/diff.ts) - 이후 명령은 모두 scripts/env.sh로 감싸 app/에서 실행
time node app.ts                                  # 1.77초
fast-anything doctor
fast-anything scan --explain -- node app.ts
fast-anything scan -- node app.ts                 # diff.diffLines 92.2%
fast-anything scan --calibrate -- node app.ts     # 오버헤드 1.0배
fast-anything port diff.diffLines                 # 160/160 녹화, recordings.jsonl 19MB

# 3. 포트 작성 (attempts/1-lines.rs, 2-split.rs, 3-intern.rs)
cargo check                                       # 크레이트 36개 다운로드, 6.3초 (CARGO_HOME=$W/cargo-home)
fast-anything verify diff.diffLines               # 1차 27/460 불일치
fast-anything verify diff.diffLines               # 2차 460/460, 7.1배
fast-anything verify diff.diffLines               # 3차 460/460, 14배

# 4. 켜고 재기
fast-anything enable diff.diffLines
time node app.ts; time env FAST_ANYTHING_DISABLE=1 node app.ts
fast-anything bench                               # 1.78s → 222ms, 8.1배, A/A ±1.1%
fast-anything report; fast-anything status

# 5. 비교와 확인
(cd $W/js-intern && time node app.ts)             # JS로 줄 번호, 0.29초
python3 -I scripts/mcp_stdio.py                   # stdio MCP: initialize → tools/list → fast_status
fast-anything disable diff.diffLines; shasum -a 256 diff.ts   # 처음과 같음
fast-anything enable diff.diffLines; scripts/timing.sh $W; fast-anything disable diff.diffLines   # 3가지 5라운드
uv run --with playwright==1.63.0 python -I scripts/browser_check.py browser-check/diff-enabled.js   # process is not defined
# 로그 원본: work/fast-anything/logs/*.txt
```
