---
name: 2026-12-01-fast-anything
description: "원문 글: fast-anything, 느린 함수만 Rust로. 앱을 프로파일링해 느린 함수를 골라 주는 CLI예요. 코딩 에이전트가 그 함수만 Rust로 옮기면 실제 호출을 다시 돌려 결과가 같은지 확인한 뒤 바꿔 끼워요. Claude Code 플러그인과 MCP 서버로도 나와 있고요."
metadata:
  type: "article"
  title: "fast-anything, 느린 함수만 Rust로"
  date: "2026-12-01"
  repo: "EL4CTEO/fast-anything"
  tags: ["AI×FE", "성능", "Rust", "MCP"]
  reading_minutes: 20
  byline: "github.com/EL4CTEO/fast-anything 읽는 데 20분 npm 0.9.0 · 레포 0.9.2 (53161c9)"
  human_page: "../../site/2026-12-01-fast-anything.html"
---

# fast-anything, 느린 함수만 Rust로

앱을 프로파일링해 느린 함수를 골라 주는 CLI예요. 코딩 에이전트가 그 함수만 Rust로 옮기면 실제 호출을 다시 돌려 결과가 같은지 확인한 뒤 바꿔 끼워요. Claude Code 플러그인과 MCP 서버로도 나와 있고요.

## 요약

fast-anything은 느린 함수 하나만 골라 Rust로 바꿔 끼우고, 실제 호출로 결과가 같은지 확인해 주는 CLI예요. diff 함수를 직접 옮겨 보니 앱 전체가 8.1배 빨라졌는데, 같은 요령을 JS에만 써도 6배가 나왔어요.

**판정: 조건부로 추천해요** Node에서 도는 무거운 순수 계산이라면 verify가 결과가 같다는 근거를 남겨 줘서 쓸 만해요. 다만 배수는 늘 원래 JS와 견준 값이라 JS부터 고쳐 보고, 브라우저 코드에는 쓰지 마세요.

### 다섯 단계, 이번 예제에서 나온 값

1. **scan**: 프로파일러로 한 번 돌려 시간의 92.2%를 쓰는 `diff.diffLines`를 찾았어요.
2. **port**: 실제 호출 160개를 녹화하고 Rust 크레이트와 `TASK.md`를 내놓아요.
3. **Rust 작성**: 원래 코딩 에이전트 몫인데 이번엔 제가 세 번 고쳐 썼어요.
4. **verify**: 460개 케이스로 원본과 대조해 1차 포트의 빈 입력 버그를 잡았어요.
5. **enable · bench**: 앱 전체가 1.78초에서 222ms로 줄었고 `disable`하면 파일이 그대로 돌아와요.

### 왜 들여다봤나요

FE 개발자도 Node에서 도는 코드를 꽤 많이 다뤄요. 빌드 스크립트, 목 데이터 생성, 엑셀·CSV 변환, SSR 서버가 다 그렇죠. 이런 코드가 느릴 때 원인은 대개 함수 한두 개예요. "그 부분만 Rust로 다시 쓰자"는 말은 쉽게 나오는데, 막상 하려면 napi 바인딩과 빌드를 챙기고 결과가 정말 같은지까지 확인해야 해요.

fast-anything은 이 일을 도구와 에이전트가 나눠 맡게 해요. 2026년 11월 21일에 공개됐는데 열흘 만에 GitHub 스타가 5천 개를 넘었어요. 써 보며 확인하고 싶었던 건 두 가지예요. 검증이 정말 틀린 포트를 잡아내는지, Node 앱이 얼마나 빨라지는지요. 하다 보니 하나가 더 궁금해지더라고요. 빨라진 만큼이 Rust 덕인지, 알고리즘 덕인지였죠.

**도구가 맡는 일**

- 느린 함수 찾기
- 실제 호출 녹화
- Rust 빌드와 결과 대조
- 바꿔 끼우기와 되돌리기

**코딩 에이전트가 맡는 일**

- `TASK.md`를 읽고 `src/lib.rs` 채우기
- 이번에는 에이전트 대신 제가 썼어요

### 느린 함수 하나만 바꿔 끼워요

Node 앱이라면 `scan`은 V8 프로파일러로 함수마다 시간 비율과 옮길 수 있는지를 매겨요. `port`는 앱을 한 번 더 돌리며 고른 함수의 실제 호출을 인자와 반환값까지 최대 500개 녹화하고요. 포트는 napi-rs로 빌드한 Node 네이티브 애드온이에요. `enable`은 모듈 끝에 블록 하나를 붙이는 방식이라 원래 JS 코드가 그대로 남아요.

핵심은 `verify`예요. 녹화한 호출 5개 중 1개는 에이전트에게 보여 주지 않고 따로 두었다가 검사에만 써요. 보여 준 값만 맞히는 포트를 막으려는 장치죠. 빈 입력이나 비ASCII 문자 같은 엣지 케이스도 원본 함수에 물어 정답을 구해 두었다가 함께 대조해요. 모두 맞고 호출당 시간까지 빨라야 켤 수 있어요.

*[그림] 다섯 단계와, 이번 예제에서 단계마다 실제로 나온 값이에요. 3단계는 원래 코딩 에이전트 몫인데 이번에는 제가 직접 썼어요.*

### 예제를 짜고 scan부터 돌렸어요

현대화 작업에서 쓸 법한 검증 스크립트를 예제로 짰어요. 화면 160개의 as-is/to-be 텍스트 스냅숏을 합성하고 화면마다 바뀐 줄 수를 세는 Node·TypeScript 앱이에요. 줄 수를 세는 `diffLines`는 최장 공통 부분열을 동적 계획법으로 구하니 화면이 커질수록 금방 느려져요. 그냥 돌리면 1.77초가 걸렸어요.

`scan`을 붙여 보니 실행 시간의 92.2%가 `diff.diffLines` 하나에 몰려 있었고 "port it" 표시가 붙었어요. 데이터를 생성하는 함수 둘은 옮길 수 없다고 나왔는데, 엔트리 스크립트에 있어서였어요. 어떻게 고치면 되는지도 같이 알려 주더라고요.

이어서 `port`를 돌리자 호출 160번이 모두 녹화됐고 Rust 크레이트와 `TASK.md`가 생겼어요. 19MB짜리 녹화 파일에는 실제 인자가 통째로 들어 있어요. 개인정보가 섞인 데이터라면 합성 데이터로 녹화하는 게 좋아요.

- 92.2 %: `diffLines` 하나가 쓰는 실행 시간 (scan 1회)
- 160 번: port가 녹화한 실제 호출
- 32 개: 그중 `TASK.md`에 안 나오는 held out 몫

### Rust를 세 번 고쳐 썼어요

첫 시도는 JS 코드를 거의 그대로 옮기면서 줄을 나눌 때만 Rust에서 흔히 쓰는 `.lines()`를 썼어요. 그랬더니 460개 중 27개가 달랐어요. JS의 `"".split("\n")`은 빈 줄 하나를 돌려주는데 Rust의 `"".lines()`는 아무것도 돌려주지 않거든요.

앱이 실제로 넘긴 160개에는 빈 문자열이 없었어요. 녹화한 호출만 대조했다면 그냥 지나쳤을 버그죠. verify가 녹화 값을 줄이거나 비운 입력까지 원본에 물어 둔 덕분에 잡혔어요. 세 번 모두 빌드부터 대조까지 6.4~7.4초면 끝나서 고치고 확인하는 반복은 가벼웠고요.

1. **1차: `.lines()`**: 27/460 불일치. 한쪽이 빈 문자열인 케이스에서 줄 수가 하나 모자랐어요.
2. **2차: `split('\n')`**: 460/460 일치. 호출당 10.5ms가 1.5ms로, 7.1배예요.
3. **3차: 줄 번호 비교**: 줄마다 번호를 매겨 정수로 비교했더니 호출당 14배까지 올라갔어요.

### 켜고 재니 앱 전체 8.1배

`enable`은 `diff.ts` 끝에 블록 하나를 붙여요. 원래 함수 선언은 그대로 두고 애드온의 함수를 `diffLines`에 다시 대입하는 블록이에요. 출력은 그대로인데 시간은 크게 줄었어요.

`bench`는 이걸 더 꼼꼼하게 재요. 원본과 Rust를 순서를 바꿔 가며 돌리고, 원본끼리 잰 차이를 잡음 기준으로 함께 보여 주거든요. 아쉬운 점도 하나 있었어요. `report.md`의 표가 460개를 모두 "recorded real calls"로 적는데, 실제로 녹화한 건 160개이고 나머지 300개는 verify가 생성한 케이스예요.

- 1.78초 → 222ms: 앱 전체 8.1배, Rust 포트 (bench 1회)
- ±1.1 %: 원본끼리 잰 A/A 잡음
- 460/460: 녹화 128, 숨긴 것 32, 엣지 100, 변형 200이 모두 일치

### 같은 요령을 JS에도 써 봤어요

3차 시도의 이득은 Rust라서 생긴 걸까요, 줄 번호 덕일까요? 앱을 다른 폴더에 복사한 뒤 `diff.ts`만 JS에서 같은 요령으로 고쳐 봤어요. `Map`으로 줄 번호를 매기고 `Int32Array`를 쓰는 식으로요.

다섯 라운드를 재 보니 원래 1.80초였던 앱이 JS만 고쳐도 0.30초로 6배 빨라졌어요. Rust 포트는 거기서 0.23초로 1.3배를 더 줄였고요. 이 예제에서는 이득 대부분이 알고리즘에서 나온 셈이에요. 그렇다고 Rust가 한 일이 없지는 않아요. 문자열 비교를 그대로 둔 2차 시도도 호출당 7.1배였으니까요.

다만 verify와 bench가 보여 주는 배수는 언제나 원래 JS와 견준 값이에요. JS로 먼저 고쳐 볼 여지가 있는지는 사람이 따로 봐야 해요.

*[그림] 다섯 라운드 wall time의 중앙값이에요. 원래 JS 1.80초, 고쳐 쓴 JS 0.30초, Rust 포트 0.23초이고 결과는 세 경우 모두 같았어요.*

### 되돌리기는 깔끔했고, 브라우저는 안 됐어요

`disable`하니 블록이 빠지면서 `diff.ts`의 SHA-256이 처음과 같아졌어요. enable과 disable을 두 번 오간 뒤에도 마찬가지였고요. Rust 포트는 `.fast/`에 남아 있어서 다시 enable하면 바로 켜져요.

브라우저 쪽도 확인해 봤어요. enable된 `diff.ts`에서 타입만 지워 headless Chromium에 ES 모듈로 넣었더니 모듈이 아예 실행되지 않더라고요. 바꿔치기 블록이 `process`를 보는데 브라우저에는 그게 없거든요. 포트 자체도 Node 네이티브 애드온이고요. Node와 브라우저가 함께 쓰는 유틸 모듈이라면 enable하지 말아야 해요.

**Node에서**

- `disable` 뒤 파일이 바이트 단위로 원래대로였어요
- `FAST_ANYTHING_DISABLE=1`이면 한 번만 원본으로 돌아요
- 포트는 머신마다 다시 빌드해야 해요

**브라우저에서**

- `process is not defined`로 멈췄어요
- 네이티브 애드온이라 애초에 못 불러와요
- 번들러를 거쳤을 때는 확인하지 않았어요

### 써 보니

**된 것**

- 앱이 넘긴 적 없는 빈 입력으로 틀린 포트를 잡았어요
- `disable` 뒤 `diff.ts`가 바이트 단위로 원래대로였어요

**안 된 것 · 아쉬운 것**

- 이득 대부분이 Rust가 아니라 알고리즘에서 왔어요
- report.md가 생성한 케이스까지 "recorded real calls"로 적어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- Node 검증·빌드·데이터 변환 스크립트의 무거운 순수 계산
- Rust 없이 scan으로 느린 함수만 찾을 때

**이럴 땐 글쎄요**

- 브라우저 코드 (`process is not defined`로 멈춰요)
- I/O·DOM을 만지거나 엔트리 스크립트에 있는 함수

### 어디에 써먹을 수 있을까

- **화면 스냅숏 비교 같은 Node 검증 스크립트를 빠르게 할 때** [해 봤어요]: 스냅숏 비교가 8.1배 빨라졌고 460개 케이스로 결과가 같다는 근거도 남았어요. JS에서 줄 번호만 매겨도 6배였어요.
- **빌드·데이터 변환 스크립트에서 고칠 함수를 찾을 때** [일부만 해 봤어요]: `scan`은 Rust 없이도 돌아서 어느 함수가 시간을 잡아먹는지 보여 줘요. I/O나 전역 상태가 섞인 함수는 옮길 수 없어요.
- **SSR 서버의 무거운 순수 함수를 고칠 때** [아이디어]: `scan --duration 30`으로 정한 시간만 프로파일링할 수 있어요. 번들링한 서버 코드에서 `.node` 애드온이 살아남는지는 확인하지 못했어요.
- **코딩 에이전트의 성능 개선에 검증을 붙일 때** [아이디어]: 플러그인이나 MCP로 붙이면 에이전트가 `scan`부터 `verify`까지 돌려요. 원본과 같다는 근거가 남지만 직접 해 보지는 않았어요.
- **브라우저 코드를 빠르게 하고 싶을 때** [해 봤어요]: Node 네이티브 애드온이라 브라우저에서는 돌지 않아요. 켠 모듈이 `process is not defined`를 내고 멈췄어요.

### 설치 전에 알아 둘 것

- [중간] `go --agent`는 에이전트 CLI를 `acceptEdits`·`--full-auto`로 띄우고, 실제 인자 일부가 든 TASK.md가 모델 제공자로 가요 (소스로 확인).
- [중간] `recordings.jsonl`에 실제 인자가 통째로 남아요. 민감한 데이터면 합성 데이터로 녹화하세요.
- [중간] MCP 도구 `fast_scan`은 받은 명령을 그대로 실행해요.
- [낮음] 첫 빌드 때 crates.io에서 크레이트를 받아요. 이번 예제의 `.fast/`는 192MB였고, 포트는 머신마다 다시 빌드해야 해요.

### 바로 시작하려면

```
npm install @el4cteo/fast-anything          # 프로젝트 안에 (README는 npm i -g)
npx fast-anything scan -- node app.ts        # 어느 함수가 느리고, 옮길 수 있는지
npx fast-anything port <id>                  # 실제 호출 녹화 + Rust 크레이트 + TASK.md
# TASK.md를 보고 src/lib.rs 작성 (직접 또는 코딩 에이전트)
npx fast-anything verify <id> && npx fast-anything enable <id>
npx fast-anything bench                      # 되돌리기: npx fast-anything disable <id>
```

## 세 줄 요약

- fast-anything은 앱을 프로파일링해 시간을 가장 많이 쓰는 순수 함수를 찾아내는 CLI예요. 그 함수의 실제 호출을 녹화해서 Rust 크레이트와 작업 지시서(TASK.md)까지 준비해 주고요. Rust 코드는 코딩 에이전트가 쓰는데, 도구는 녹화한 호출을 다시 돌려 결과가 모두 같을 때만 바꿔 끼워요.
- 화면 스냅숏을 비교하는 Node·TypeScript 예제에서 diff 함수 하나를 제가 직접 옮겼어요. 빈 입력을 잘못 다룬 첫 포트는 verify에 걸렸는데, 고친 포트로는 앱 전체가 1.78초에서 222ms로 8.1배 빨라졌어요. 그런데 같은 요령을 JS에 써도 0.30초까지 내려가서 Rust만의 몫은 1.3배 정도였어요.
- Node 빌드 스크립트나 데이터 변환, SSR 서버처럼 Node에서 도는 무거운 순수 계산에 맞아요. 브라우저 코드에는 쓸 수 없고요. Rust로 옮길 생각이 없어도 scan 하나로 고칠 함수를 찾는 데는 쓸 만해요.

FE 개발자도 Node에서 도는 코드를 꽤 많이 다뤄요. 빌드 스크립트, 목 데이터 생성, 엑셀·CSV 변환, SSR 서버가 다 그렇죠. 현대화 작업을 한다면 as-is/to-be 화면을 비교하는 검증 스크립트도 있고요. 이런 코드가 느릴 때 원인은 대개 함수 한두 개예요. "그 부분만 Rust로 다시 쓰자"는 말은 쉽게 나오는데, 막상 하려면 napi 바인딩과 빌드를 챙기고 결과가 정말 같은지까지 확인해야 해요.

fast-anything은 이 일을 도구와 에이전트가 나눠 맡게 해요. "Don't rewrite it in Rust. Rewrite the 5% that's slow."라는 문구를 내걸고 2026년 11월 21일에 공개됐는데, 열흘 만에 GitHub 스타가 5천 개를 넘었어요. 느린 함수 찾기, 실제 호출 녹화, Rust 빌드와 결과 대조, 바꿔 끼우기까지는 도구가 맡아요. Rust 코드를 쓰는 건 코딩 에이전트고요.

직접 써 보며 두 가지를 확인하고 싶었어요. 검증이 정말 틀린 포트를 잡아내는지, 그리고 Node 앱이 얼마나 빨라지는지요. 그런데 하다 보니 하나가 더 궁금해지더라고요. 빨라진 만큼이 Rust 덕인지, 알고리즘 덕인지였죠.

## 느린 함수만 골라 Rust로 바꿔 끼우는 도구

흐름은 다섯 단계예요. `scan`이 앱을 프로파일러 아래에서 한 번 돌려 함수마다 시간 비율과 옮길 수 있는지를 매겨요. 이어서 `port`가 앱을 한 번 더 돌리며 고른 함수의 실제 호출을 인자와 반환값까지 최대 500개 녹화해요. 그 함수 하나짜리 Rust 크레이트와 작업 지시서 `TASK.md`도 이때 생기죠. 코딩 에이전트는 TASK.md를 읽고 `src/lib.rs`를 채우고요. `verify`는 릴리스 빌드를 한 뒤 녹화한 호출을 Rust 쪽에 다시 넣어 원본과 결과를 맞춰 봐요. 모두 맞으면 `enable`로 바꿔 끼우고 `bench`로 앱 전체 시간을 재요.

Node 앱이라면 scan은 V8의 `--cpu-prof`를 써요. 녹화할 때는 함수가 든 모듈 끝에 블록을 잠깐 붙였다가 끝나면 원래 파일로 되돌려 놓고요. 포트는 napi-rs로 빌드한 Node 네이티브 애드온(`.node`)이에요. enable은 모듈 끝에 "이 함수를 애드온의 것으로 바꾼다"는 블록을 붙이는 방식이라 원래 JS 코드가 그대로 남아요. 그래서 `FAST_ANYTHING_DISABLE=1`을 주면 원본이 돌고 `disable`하면 블록이 빠져요.

verify가 이 도구의 핵심이에요. 녹화한 호출 5개 중 1개는 에이전트에게 보여 주지 않고 따로 두었다가(held out) 검사에만 써요. 보여 준 값만 맞히는 포트를 막으려는 장치죠. 빈 입력, 아주 큰 입력, 비ASCII 문자 같은 엣지 케이스와 녹화 값을 줄인 변형도 원본 함수에 물어 정답을 구해 두었다가 함께 대조해요. 모두 맞는 데다 호출당 시간까지 빨라야 켤 수 있어요.

*[그림] fast-anything의 다섯 단계와, 이번 예제에서 단계마다 실제로 나온 값. 3단계는 원래 코딩 에이전트가 맡는 일인데 이번에는 제가 직접 썼어요.*

받는 길은 여러 가지예요. npm 패키지 `@el4cteo/fast-anything`는 런처라서 플랫폼별로 미리 빌드한 Rust 바이너리를 optionalDependencies로 받아 실행해요. `cargo install fast-anything`으로 받아도 되고요. 같은 레포는 슬래시 명령 `/fast`와 스킬, MCP 서버 설정을 담은 Claude Code 플러그인이면서 Codex 플러그인이기도 해요. `fast-anything mcp`로는 stdio MCP 서버를 띄울 수 있어요. 지원 언어는 Python, JavaScript/TypeScript, Ruby, Java, Kotlin, Go, PHP, C/C++, C#, R이에요.

버전은 조금 엇갈려요. 레포의 Cargo.toml과 CHANGELOG는 커밋 53161c9 기준 0.9.2인데, 이 글을 쓸 때 npm의 최신 버전은 0.9.0이었거든요. 실행은 npm 0.9.0으로 했어요. 라이선스는 MIT예요.

## 직접 써 봤어요

메모리 48GB짜리 Apple M5 Pro 맥에서 Node 22.23.3, Rust 1.97.1로 했어요. 설치한 뒤 doctor로 상태를 보고 예제 앱을 짰어요. 그다음은 scan, port, Rust 작성 세 번, verify, enable과 bench, 되돌리기 순서였어요. 마지막엔 MCP 서버와 브라우저에서 어떻게 도는지 봤고요. 모든 명령은 `env -i`로 환경변수를 비운 가짜 HOME에서 돌렸어요. 실행 결과는 실제 출력에서 필요한 부분만 옮겼는데, 줄인 곳은 …로 표시했고 경로의 사용자 폴더는 ~로 줄였어요.

### 전역 대신 작업 폴더에 설치

README는 `npm i -g`를 안내하지만 저는 작업 폴더 안에 설치했어요. 설치 스크립트는 없었어요. 런처와 2.8MB짜리 darwin-arm64 바이너리 패키지, 이렇게 두 개만 받아서 1.4초 만에 끝났고요.

```
cd ~/Desktop/Dev/OSS/work/fast-anything/tool
npm install --no-audit --no-fund @el4cteo/fast-anything@0.9.0
```

*실행 결과*

```
added 2 packages in 1s
```

그다음 모든 명령을 아래 래퍼로 감쌌어요. cargo가 받는 크레이트도 작업 폴더에 쌓이도록 `CARGO_HOME`을 옮겼고요. PATH에서 `~/.local/bin`을 뺀 이유는 바로 다음 단계에서 설명할게요.

```
# scripts/env.sh (W = ~/Desktop/Dev/OSS/work/fast-anything)
exec env -i HOME=$W/home TMPDIR=$W/home/tmp NO_COLOR=1 \
  CARGO_HOME=$W/cargo-home RUSTUP_HOME=~/.rustup \
  PATH=$W/tool/node_modules/.bin:<node 22 bin>:~/.cargo/bin:/usr/bin:/bin:/usr/sbin:/sbin \
  "$@"
```

### doctor로 준비 상태 보기

`doctor`는 언어별 런타임과 cargo가 깔려 있는지 보여 줘요. scan은 앱의 런타임만 있으면 되지만 port부터는 Rust가 필요해요.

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

소스를 보면 doctor는 PATH에서 찾은 도구마다 `--version`을 실행하는데, 여기에는 `claude --version`과 `codex --version`도 들어가요. 버전만 묻는 명령이니 해롭지는 않아요. 그래도 이번에는 다른 에이전트 CLI가 뜨지 않도록 두 CLI가 있는 `~/.local/bin`을 PATH에서 뺐어요. 그래서 출력에는 둘 다 not found로 나와요. Python과 Ruby가 오래됐다는 줄은 Node 앱과는 상관없고요.

### 화면 160개의 as-is/to-be 스냅숏을 비교하는 예제 앱

무거운 순수 함수 하나가 든 작은 Node·TypeScript 앱을 짰어요. 현대화 작업에서 쓸 법한 검증 스크립트예요. 레거시 관리 화면처럼 조회 폼과 행 600~1,200개짜리 그리드가 붙은 화면 160개를 텍스트 스냅숏으로 합성해요. to-be 쪽은 날짜 일부를 `2026-11-03`에서 `2026.11.03`으로 바꾸고 행 몇 개를 빼거나 더했어요. 버튼 이름도 하나 바꿨고요. 그러고 나서 화면마다 바뀐 줄 수를 세요.

줄 수를 세는 `diffLines`는 두 텍스트의 줄 단위 최장 공통 부분열(LCS)을 동적 계획법으로 구해요. 줄 수가 n, m이면 n×m번 비교해야 하니 화면이 커질수록 금방 느려지죠. `app.ts`가 데이터를 생성해 결과를 출력하고, 이 함수는 `diff.ts`에 들어 있어요.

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

Node 22.23은 TypeScript 타입을 지우고 바로 실행하기 때문에 빌드 단계 없이 `node app.ts`로 돌아요. 실행해 보니 1.77초가 걸렸어요.

### scan으로 보니 시간의 92%가 diffLines 하나

`scan` 뒤에는 앱을 평소 실행하는 명령을 그대로 붙이면 돼요. `--calibrate`를 주면 프로파일러 없이도 세 번 돌려 본 뒤 프로파일러가 앱을 얼마나 느리게 하는지 알려 줘요.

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

실행 시간의 92.2%가 `diff.diffLines` 하나에 몰려 있었고 "✓ port it"이 붙었어요. 데이터를 생성하는 `makeScreen`과 `migrate`는 ✗였는데, 시간 비중 때문이 아니라 엔트리 스크립트에 있어서였어요. 녹화하려면 모듈을 불러와야 하는데 엔트리 스크립트는 불러오는 순간 앱 전체가 돌아 버리거든요. 메인 코드를 `if (import.meta.main)` 아래로 옮기라는 고치는 법까지 알려 줘요. calls 칸이 비어 있는 건 V8 프로파일러가 호출 횟수를 세지 않고 스택을 샘플링하기 때문이에요. 프로파일러 오버헤드는 1.0배라 거의 없었어요.

### port로 실제 호출 160개를 녹화하고 크레이트까지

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

앱을 한 번 더 돌리자 `diffLines` 호출 160번이 모두 녹화됐어요. `.fast/ports/diff.diffLines/` 폴더에는 napi-rs 크레이트(`Cargo.toml`, `build.rs`, `src/lib.rs`)와 `TASK.md`, 녹화 파일 `recordings.jsonl`이 생겼고요. `src/lib.rs`에는 시그니처만 있고 몸체는 `todo!()`예요. 타입은 TypeScript 쪽을 보고 옮겨 놓았더라고요. `string`은 `String`으로, `number`는 `f64`로요.

```
#[napi(js_name = "diffLines", catch_unwind)]
#[allow(unused_variables)]
pub fn diff_lines(before: String, after: String) -> Result<f64> {
    todo!("port diff.diffLines")
}
```

TASK.md는 에이전트에게 건네는 작업 지시서예요. 원본 함수와 실제 호출 예시 8개에 더해 JS와 Rust가 다르게 동작하는 부분까지 규칙으로 적어 둬요. 일부만 옮겨 보면 이래요.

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

녹화한 160개 가운데 5개 중 1개꼴인 32개는 TASK.md에 나오지 않는 held out 몫이에요. 19MB짜리 `recordings.jsonl`에는 실제 인자가 통째로 들어 있어요. 자동으로 생기는 `.fast/.gitignore`가 `*.jsonl`을 커밋에서 빼 주긴 해요. 하지만 TASK.md의 예시 줄에도 실제 값의 앞 110자가 들어가요. 개인정보가 섞인 데이터로 앱을 돌린다면 합성 데이터로 녹화하는 게 좋아요. 레포에 든 스킬도 그렇게 권하고요.

### 1차 시도는 .lines()로 나눴다가 verify에 걸렸어요

원래는 코딩 에이전트가 할 일인데, 이번에는 제가 TASK.md를 따라 직접 썼어요. 첫 시도에서는 JS 코드를 거의 그대로 옮기면서 줄을 나눌 때만 Rust에서 흔히 쓰는 `.lines()`를 썼어요.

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

460개 중 27개가 달랐어요. 보이는 실패는 모두 한쪽이 빈 문자열인 엣지 케이스였고요. JS의 `"".split("\n")`은 빈 줄 하나(`[""]`)를 돌려주는데 Rust의 `"".lines()`는 아무것도 돌려주지 않아요. 그래서 줄 수가 하나 모자라죠. 앱이 실제로 넘긴 160개에는 빈 문자열이 없었으니, 녹화한 호출만 대조했다면 그냥 지나쳤을 버그예요. verify가 녹화 값을 짧게 줄이거나 비운 입력을 원본 함수에 물어 정답을 마련해 둔 덕분에 잡을 수 있었어요.

### 2차 시도는 split('\n')으로 고쳐서 460/460, 호출당 7.1배

줄을 나누는 두 줄을 JS와 똑같이 `split('\n')`으로 바꿨어요.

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

이번에는 460개가 모두 맞았어요. 녹화 128개, 숨겨 둔 32개, 엣지 케이스 100개, 녹화 값을 줄여 얻은 변형 200개를 합친 숫자예요. verify가 원본과 포트를 같은 입력으로 다시 재 보니 호출당 10.5ms가 1.5ms로, 7.1배 빨라졌다고 나와요. 문자열 비교를 그대로 둔 단순한 옮김인데도 이만큼 빨라지더라고요.

### 3차 시도는 줄마다 번호를 매겨 정수로 비교해서 14배

TASK.md에는 빠르게 쓰라는 주문도 있어요. 가장 비싼 건 안쪽 반복문에서 매번 하는 문자열 비교라서, 서로 다른 줄마다 번호(`u32`)를 먼저 매기고 번호끼리 비교하도록 바꿨어요. 같은 줄은 같은 번호를 받으니 결과는 달라지지 않아요. DP는 손대지 않았고요.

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

호출당 14배까지 올라갔어요. 세 번 모두 빌드부터 대조까지 6.4~7.4초면 끝나서 고치고 확인하는 반복이 가벼웠어요. 처음 `cargo check`를 돌릴 때는 crates.io에서 napi 관련 크레이트 36개, 26MB를 받느라 6.3초가 걸렸고요.

### enable하고 bench로 재니 앱 전체 8.1배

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

enable은 `diff.ts` 끝에 블록 하나를 붙여요. 원래 함수 선언은 그대로 둔 채 `createRequire`로 `.fast/lib`의 애드온을 불러와 `diffLines`에 다시 대입하는 블록이에요. ESM에서 함수 선언은 다시 대입할 수 있으니 이 모듈을 import한 `app.ts`도 바뀐 함수를 보게 되죠. 애드온을 불러오지 못하면 `catch {}`가 아무 말 없이 원본을 남겨 두고요.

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

출력은 그대로인데 시간은 1.787초에서 0.232초로 줄었어요. bench는 이걸 더 꼼꼼하게 재요. 한 라운드에 원본을 두 번, Rust를 한 번씩 순서를 바꿔 가며 돌리고 원본끼리 잰 차이(A/A)를 잡음 기준으로 함께 보여 주거든요.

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

앱 전체가 1.78초에서 222ms로 8.1배 빨라졌어요. A/A 잡음은 ±1.1%였고요. `fast-anything report`를 돌리면 PR에 붙일 `report.md`와 공유용 카드 `report.svg`가 나와요. 카드는 배경이 어둡게 고정돼 있어서 여기에는 싣지 않았어요. 그런데 report.md의 표는 460개를 모두 "recorded real calls"로 적어요. 실제로 녹화한 건 160개이고 나머지 300개는 verify가 생성한 케이스예요.

### 공정하게 보려고 JS에도 같은 요령을

3차 시도의 이득은 Rust라서 생긴 걸까요, 줄 번호 덕일까요? 확인해 보려고 앱을 다른 폴더에 복사한 뒤 `diff.ts`만 JS에서 같은 요령으로 고쳤어요. Map으로 줄 번호를 매기고 `Int32Array`를 쓰는 식으로요.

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

원래 JS, 고친 JS, Rust 포트를 라운드마다 한 번씩 돌리는 식으로 다섯 라운드를 쟀어요.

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

*[그림] 다섯 라운드 wall time의 중앙값. 결과는 세 경우 모두 "160 screens compared, 34827 changed lines"로 같았어요.*

원래 1.80초였던 앱이 JS만 고쳐도 0.30초로 6배 빨라졌어요. Rust 포트는 거기서 0.23초로 1.3배를 더 줄였고요. 이 예제에서는 이득 대부분이 알고리즘에서 나온 셈이에요. 그렇다고 Rust가 한 일이 없지는 않아요. 문자열 비교를 그대로 둔 2차 시도의 단순한 옮김도 호출당 7.1배였으니까요. 다만 verify와 bench가 보여 주는 배수는 언제나 원래 JS와 견준 값이에요. 그러니 JS로 먼저 고쳐 볼 여지가 있는지는 사람이 따로 봐야 해요.

### disable로 원래대로 되돌리기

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

블록이 빠지면서 `diff.ts`의 SHA-256이 처음과 같아졌어요. 녹화 때 잠깐 붙였던 블록을 뗀 뒤에도, enable과 disable을 두 번 오간 뒤에도 파일은 바이트 단위로 원래대로였어요. Rust 포트는 `.fast/`에 그대로 남아 `status`에 "verified, off"로 나와요. 다시 `enable`하면 바로 켜지고요.

### MCP 서버로 불러 보기

`fast-anything mcp`는 stdio MCP 서버예요. 작은 파이썬 스크립트로 띄운 다음 initialize와 tools/list, 그리고 읽기만 하는 `fast_status`를 불러 봤어요.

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

도구는 8개로, CLI 명령과 하나씩 짝을 이뤄요. `fast_port`가 TASK.md 내용을 돌려주면 에이전트가 Rust를 쓰고 `fast_verify`를 부르는 흐름이에요. `fast_scan`은 실행할 명령을 배열(`command`)로 받아 그대로 돌려요. 이 서버를 붙이면 에이전트가 명령을 실행할 통로가 하나 더 생기는 셈이죠. Claude Code 플러그인 설치와 MCP 등록은 전역 설정을 바꾸기 때문에 실행하지 않았어요. README의 명령은 이래요.

```
# 이번에는 실행하지 않았어요
/plugin marketplace add EL4CTEO/fast-anything        # Claude Code 안에서
/plugin install fast-anything@fast-anything
codex plugin marketplace add EL4CTEO/fast-anything   # Codex
claude mcp add fast-anything -- fast-anything mcp     # MCP만
```

### 브라우저에서 불러 보면

FE 개발자라면 브라우저 코드에도 쓸 수 있을지 궁금할 거예요. 그래서 enable된 `diff.ts`에서 타입만 지운 뒤 headless Chromium에 ES 모듈로 넣어 봤어요.

```
uv run --with playwright==1.63.0 python -I scripts/browser_check.py browser-check/diff-enabled.js
```

*실행 결과*

```
page text: loading
page errors: ['process is not defined']
```

모듈이 아예 실행되지 않더라고요. 바꿔치기 블록의 `if (!process.env.FAST_ANYTHING_DISABLE)`가 `try` 밖에 있어서 브라우저처럼 `process`가 없는 곳에서는 모듈을 불러오는 순간 에러가 나요. 게다가 포트 자체가 이 머신의 CPU에 맞춰 `target-cpu=native`로 빌드한 Node 네이티브 애드온이라 브라우저에서는 쓸 수 없어요. Node와 브라우저가 함께 쓰는 유틸 모듈이라면 enable하지 말아야 해요. Vite나 webpack 같은 번들러를 거쳤을 때 어떻게 되는지는 확인하지 않았어요.

## 써 보니

### 좋았던 점

- verify가 실제로 틀린 포트를 잡았어요. 앱이 한 번도 넘긴 적 없는 빈 입력까지 원본에 물어 정답을 마련해 두었거든요. 녹화의 5분의 1은 숨겨 두니까 보여 준 값만 맞히는 포트도 걸러져요.
- 원래 코드는 건드리지 않아요. 모듈 끝에 블록 하나를 붙였다 떼는 방식이라 되돌린 파일은 처음과 해시가 같았어요. `FAST_ANYTHING_DISABLE=1`을 주면 한 번만 원본으로 돌릴 수도 있고요.
- 숫자를 믿을 만하게 재요. scan은 프로파일러 오버헤드를, bench는 A/A 잡음을 같이 보여 주거든요.
- 옮길 수 없는 함수에는 왜 안 되는지와 어떻게 고치면 되는지를 함께 적어 줘요.
- TASK.md가 UTF-16 길이, f64, -0, 빈 합계처럼 JS와 Rust가 다르게 동작하는 부분을 미리 알려 줘요. 덕분에 에이전트 없이 사람이 따라 써도 충분했어요.

### 아쉬웠던 점

- 이번 예제에서는 이득 대부분이 Rust가 아니라 알고리즘에서 왔어요. 도구가 보여 주는 배수는 늘 원래 JS와 견준 값이라 JS로 먼저 고쳐 볼 여지가 있는지는 알려 주지 않아요.
- npm 패키지가 레포보다 한 발 늦어요. 레포는 0.9.2인데 npm은 아직 0.9.0이었어요.
- report.md는 verify가 생성한 케이스까지 "recorded real calls"로 적어요. 공유 카드 SVG는 배경이 어둡게 고정돼 있고요.
- 첫 빌드 때 crates.io에서 크레이트를 받기 때문에 사내망이나 오프라인이라면 미리 준비해 둬야 해요. 빌드 산출물도 커서 `.fast/` 아래가 192MB까지 불었어요. 릴리스 빌드가 106MB, 제가 따로 돌린 cargo check 산출물과 녹화 파일을 합친 게 81MB예요.
- 포트가 빌드한 머신의 CPU에 맞춰져 있어서 `.fast/lib`는 머신마다 다시 빌드해야 해요. 그러려면 팀원, CI, 서버 모두에 Rust 툴체인이 있어야 하고요. 배포 흐름은 확인하지 못했어요.

> **주의: 주의: 에이전트에게 맡길 때 넘어가는 것**
>
> `go --agent claude`는 `Bash(cargo build:*)` 같은 명령을 허용한 채 `claude -p --permission-mode acceptEdits`로 띄우고 `--agent codex`는 `codex exec --full-auto`로 띄워요. 소스로 확인했을 뿐 실행하지는 않았어요. 이때 TASK.md, 곧 실제 인자 값의 일부가 에이전트를 거쳐 모델 제공자에게 넘어가요. `cargo build`는 `build.rs`와 의존 크레이트의 빌드 코드를 실행하고요. `recordings.jsonl`에는 실제 인자가 통째로 남으니 민감한 데이터를 다루는 앱이라면 합성 데이터로 돌린 실행을 녹화하세요. 끝으로 `doctor`는 PATH에 있는 `claude`, `codex`를 `--version`으로 실행해요.

## 어디에 써먹을 수 있을까

### as-is/to-be 비교 같은 Node 검증 스크립트

직접 해 봤어요. 이 글의 예제가 바로 이 경우죠. 화면 스냅숏 비교가 8.1배 빨라졌고 결과가 같다는 근거도 460개 케이스로 남았어요. 다만 이번에는 JS에서 줄 번호만 매겨도 6배였어요. 그러니 JS로 먼저 고쳐 보고 그래도 모자랄 때 Rust 포트를 붙이는 순서를 권해요.

### 빌드·데이터 변환 스크립트에서 고칠 함수 찾기

scan만 해 봤어요. scan은 Rust 없이도 돌기 때문에 느린 Node 스크립트에서 어느 함수가 시간을 잡아먹는지 바로 보여 줘요. 여기부터는 아이디어예요. 목 데이터 생성, CSV·엑셀 변환, i18n 메시지 처리, 코드 생성 스크립트에 돌려 볼 만해요. 문서에 따르면 최상위에 있고 같은 입력에 같은 결과를 내며 숫자·문자열·배열·객체 같은 평범한 데이터만 주고받는 함수만 옮길 수 있어요. I/O나 전역 상태가 섞이면 ✗가 나오니 순수한 계산을 별도 모듈로 빼는 리팩터링의 길잡이로도 쓸 수 있어요.

### SSR 서버의 무거운 순수 함수

아이디어예요. README에 따르면 서버처럼 끝나지 않는 앱은 `scan --duration 30`으로 정한 시간만 프로파일링할 수 있어요. 마크다운 렌더링, 큰 JSON 가공, 검색 점수 계산처럼 요청마다 도는 순수 함수가 후보예요. 바꿔치기 블록이 `process.getBuiltinModule`을 쓰기 때문에 최신 Node가 필요하고요. Next.js나 Vite SSR처럼 서버 코드를 번들링한다면 `.node` 애드온을 불러오는 부분이 번들에서 살아남는지는 확인하지 못했어요. 서버 이미지를 빌드할 때 Rust 빌드 단계도 넣어야 해요.

### 코딩 에이전트의 성능 개선에 검증 붙이기

아이디어예요. Claude Code 플러그인이나 MCP로 붙이면 에이전트가 scan부터 verify까지 알아서 돌려요. 에이전트가 쓴 최적화 코드를 사람이 줄마다 검토하기 어려울 때 이 도구가 쓸모 있어요. "실제 호출과 엣지 케이스 460개에서 원본과 같다"는 근거가 남거든요. 프롬프트에는 "먼저 JS로 고칠 수 있는지 보고, 안 되면 포트하라"는 순서를 넣어 두면 좋겠어요.

### 브라우저 코드에는 맞지 않아요

직접 확인했어요. 포트는 Node 네이티브 애드온이라 브라우저에서 돌 수 없어요. 실제로 enable된 모듈은 브라우저에서 `process is not defined`를 내고 멈췄어요. CHANGELOG를 보면 호출당 시간을 잴 수 없을 만큼 가벼운 함수는 verify가 켜 주지 않아요. DOM이나 I/O를 만지는 코드는 애초에 대상이 아니고요. 브라우저 쪽 성능은 여전히 JS 알고리즘이나 Web Worker 같은 다른 방법으로 풀어야 해요.

## 마치며

fast-anything은 "Rust로 다시 쓰자"를 함수 하나 크기로 줄여 주는 도구였어요. 그중에서도 verify가 가장 좋았어요. 제가 일부러 넣은 빈 입력 버그를 앱이 한 번도 넘긴 적 없는 케이스로 잡아냈고 통과한 포트는 앱 전체를 8.1배 빠르게 했죠. 다만 같은 예제에서 JS만 고쳐도 6배가 나왔다는 점은 함께 기억해 두면 좋겠어요. scan으로 고칠 곳을 찾는 일은 JS로 고칠 때도 그대로 쓸모 있으니까요.

Node에서 도는 무거운 계산이 있다면 scan부터 돌려 보세요. Rust가 없어도 되고 앱을 한 번 돌리는 시간이면 끝나요.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB(논리 CPU 18개), Node 22.23.3, Rust·cargo 1.97.1(rustup), 캡처용 uv + Playwright 1.63.0 |
| 버전 | npm `@el4cteo/fast-anything` 0.9.0(바이너리 `@el4cteo/fast-anything-darwin-arm64` 2.8MB), 레포 0.9.2(53161c9, 2026-11-30 커밋) |
| 설치·첫 실행까지 | npm install 1.4초, 설치부터 첫 scan 결과까지 2분 안쪽, 첫 cargo check 6.3초(크레이트 36개 다운로드), verify 한 번 6.4~7.4초 |
| 라이선스 · 스타 | MIT · ★ 5,207 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/fast-anything` (3.4MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/fast-anything` (221MB). `app/.fast` 192MB(릴리스 빌드 `target` 106MB, `ports` 81MB, `holdout` 4.7MB, 애드온 `lib` 612KB), `cargo-home` 26MB, `tool` 2.7MB |
| 폴더 밖에 남은 것 | `~/.npm` 캐시(npm install, npm view), `~/.cache/uv`와 Playwright 브라우저 캐시(캡처). 가짜 HOME은 비어 있었고 `~/.cargo/registry` 크기도 그대로였어요. fast-anything은 홈에 설정이나 캐시를 쓰지 않았어요. |
| 떠 있는 프로세스 | 없음. MCP 서버는 stdio로 띄웠다가 클라이언트가 입력을 닫자 exit 0으로 끝났어요. 네트워크 포트는 쓰지 않았어요. |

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
