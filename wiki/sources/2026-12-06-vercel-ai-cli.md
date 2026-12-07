---
name: 2026-12-06-vercel-ai-cli
description: "원문 글: vercel-labs/ai-cli, 멀티모달 생성·타입드 결정·MCP를 묶은 터미널 AI CLI. Vercel Labs가 만든 공식 터미널 도구 ai-cli(v0.9.2, commit fcdf85b)를 소스 코드 끝까지 해부하고, Apple M4 Pro에서 직접 빌드·격리 설치·실시간 공개 카탈로그(482모델) 조회·로컬 Mock Gateway 페이로드 추적까지 돌려 봤어요. llm·mods·aichat·claude -p·codex exec와 어디서 갈라지는지도 정리했어요."
metadata:
  type: "article"
  title: "vercel-labs/ai-cli, 멀티모달 생성·타입드 결정·MCP를 묶은 터미널 AI CLI"
  date: "2026-12-06"
  repo: "vercel-labs/ai-cli"
  tags: ["터미널", "LLM 게이트웨이", "MCP", "에이전트 스킬", "TypeScript"]
  reading_minutes: 19
  byline: "github.com/vercel-labs/ai-cli 읽는 데 19분 v0.9.2 (commit fcdf85b · 2026-12-06)"
  human_page: "../../site/2026-12-06-vercel-ai-cli.html"
---

# vercel-labs/ai-cli, 멀티모달 생성·타입드 결정·MCP를 묶은 터미널 AI CLI

Vercel Labs가 만든 공식 터미널 도구 ai-cli(v0.9.2, commit fcdf85b)를 소스 코드 끝까지 해부하고, Apple M4 Pro에서 직접 빌드·격리 설치·실시간 공개 카탈로그(482모델) 조회·로컬 Mock Gateway 페이로드 추적까지 돌려 봤어요. llm·mods·aichat·claude -p·codex exec와 어디서 갈라지는지도 정리했어요.

## 요약

Vercel Labs의 멀티모달 터미널 도구 `vercel-labs/ai-cli`(v0.9.2, commit fcdf85b)를 소스부터 해부하고, Apple M4 Pro에서 직접 빌드·격리 설치(44 MB, 61 ms 기동)·라이브 공개 카탈로그(482모델) 조회·로컬 Mock Gateway 페이로드 추적까지 검증했어요. 이미지→영상 Unix 파이핑, `ai decide` 확률 평가, 키 탈취를 막는 2026-07-28 MCP 서버는 탄탄하지만, Vercel AI Gateway 전용 종속과 `text`·`audio`의 `baseURL` 무시·비스트리밍 비대칭도 분명히 확인했어요.

**판정: 목적에 따라 나눠 써요** Vercel AI Gateway 계정으로 이미지·영상·음성 파이프라인이나 `ai decide` 확률 분기를 셸·CI에 얹거나, Claude Code·Codex 같은 코딩 에이전트에 `ai mcp`로 미디어 생성 도구를 한 번에 붙일 때 강력해요. 반대로 Ollama 로컬 모델, BYOK 직접 API 키, 텍스트 스트리밍·대화 이력이 필요하면 `llm`·`mods`·`aichat`이 맞아요.

### vercel-labs/ai-cli가 요청을 처리하는 네 갈래 흐름

1. **단일 번들 진입 & 3단계 인증**: `dist/index.js`(222.5 kB)가 61 ms 만에 기동해요. `AI_GATEWAY_API_KEY` → `0600 auth.json` → `@vercel/oidc` 순으로 인증해요.
2. **커스텀 Gateway 경로 (`decide`·`image`·`video`·`models`)**: `mediaSettings()`가 `--base-url`·`--scope`·`--headers`와 `seed=0` 패치를 적용해 Vercel AI Gateway v4 전용 경로로 호출해요.
3. **싱글턴 고정 경로 (`text`·`audio`) — 비대칭**: 기본 `gateway()` 싱글턴을 그대로 써서 `AI_GATEWAY_BASE_URL`을 무시하고 `generateText` 버퍼링(비스트리밍)으로 동작해요.
4. **출력·프리뷰 & 내장 MCP 서버 (`ai mcp`)**: TTY엔 파일+Kitty/OpenH264 WASM 프리뷰, Pipe엔 원시 바이너리를 보내고, `ai mcp`는 detached 자식 프로세스로 8개 도구를 노출해요.

### 의존성 4개로 짠 멀티모달 파이프 CLI와 공개 카탈로그 482모델

`vercel-labs/ai-cli`(v0.9.2, commit `fcdf85b`, ★ 959)는 챗봇이나 코드 수정 에이전트가 아니에요. 대화 이력과 스트리밍을 과감히 빼고, 텍스트·이미지·영상·음성 생성과 `ai decide` 확률 판단을 예측 가능한 파일·JSON·종료 코드(0/1/2)로 실행하는 데 집중해요.

런타임 의존성은 `ai`, `@ai-sdk/gateway`, 지연 로드 `sharp`, `undici` 단 4개예요. CLI 파서, MP4 파서, Kitty 프리뷰, MCP 2026-07-28 서버까지 전부 직접 짰어요. API 키 없이 빈 설정 폴더에서 `ai models`를 돌려 보니 공개 엔드포인트로 56개 크리에이터의 482개 모델과 실시간 프로바이더 지연·TPS·가동률을 바로 받아 왔어요.

*[그림] API 키 없이 조회한 Vercel AI Gateway 공개 카탈로그(482개 모델)와 claude-opus-4.6·--type evaluation 실캡처예요 (직접 실행).*

*[그림] 단일 번들, 3단계 인증 체인, 그리고 mediaSettings()와 싱글턴 gateway()의 라우팅 비대칭 아키텍처예요 (직접 제작).*

`packages/ai-cli/package.json`에는 `Apache-2.0`이 적혀 있지만 저장소 어디에도 실제 `LICENSE` 파일이 없어 GitHub API가 `license: null`을 반환해요.

### Apple M4 Pro 빌드·399개 테스트·격리 설치(44 MB)·61 ms 기동 실측

Apple M4 Pro(Node v24.16.0)에서 `ai-cli` 단일 빌드는 0.22초(`index.js` 222.5 kB + `openh264.wasm` 387.6 kB), `tsc-ts` 타입체크는 0.87초(0오류), `oxlint`는 14 ms(0오류, 경고 25건), `vitest`는 28개 파일 399개 테스트 전부를 10.13초 만에 통과했어요.

`npm pack`(198.2 kB)을 빈 폴더에 `npm install --omit=dev`로 깔아 보니 18패키지·0.82초·취약점 0건·총 44 MB였어요. 터미널 프리뷰용 `sharp`(libvips 포함 19 MB)가 용량의 43%를 차지하지만 동적 `import()`라 기동 시 로드되지 않아, 콜드 스타트 중앙값은 60.7~62.1 ms(Max RSS 75.8 MiB)로 `codex --version`(59.9 ms)과 거의 같았어요.

*[그림] M4 Pro 로컬 빌드·타입체크·399/399 테스트 통과 기록과 격리 설치 44 MB 분해 실캡처예요 (직접 실행).*

*[그림] 44 MB 디스크 구성, claude·codex·ai-cli 콜드 스타트 비교, 공개 카탈로그 482개 모델 분포 차트예요 (직접 제작).*

- 482 모델: 무인증 공개 카탈로그 (56개 크리에이터)
- 61.4 ms: `ai --help` 중앙값 (Max RSS 75.8 MiB)
- 44 MB: 격리 설치 18패키지 (취약점 0, sharp 43%)
- 399/399 통과: Vitest 28개 테스트 파일 (10.13초)

영상 프리뷰는 `ffmpeg` 설치 없이 378 KiB `openh264.wasm`과 자체 MP4 파서로 중간 키프레임을 뽑아 Kitty 그래픽스로 출력해요.

### 로컬 Mock Gateway 실증 — 와이어 페이로드, 멀티모달 파이프, 라우팅 비대칭

바이너리를 손대지 않고 `127.0.0.1` 로컬 HTTP Mock Gateway를 띄워 실제 요청을 추적했어요. `ai login`은 `/v1/credits` 401 시 파일을 만들지 않고, 200 시 `0700` 디렉터리와 `0600` `auth.json`을 원자적으로 저장했어요. `ai decide`는 `POST /v4/ai/decision-model`에 `ai-decision-model-specification-version: 4`, `ai-model-id`, `x-vercel-ai-gateway-team`, `http-referer`, `x-title` 헤더를 실어 보내며 1차 503 장애를 자동 재시도해 성공했어요.

`ai image "a glass dragon" -q | ai video "animate wings"`는 비-TTY에서 68바이트 원시 PNG를 곧장 파이핑해 `video-model/start`와 2회 상태 폴링을 거쳐 `.webm`을 저장했어요. `--seed 0` 패치와 멀티모델 부분 실패 종료 코드 `2`도 정상 동작했지만, `AI_GATEWAY_BASE_URL`을 준 `ai text`는 로컬 서버 적중 0건으로 실제 프로덕션 게이트웨이를 치며 실패해 코드에서 본 비대칭을 그대로 확증했어요.

*[그림] 로컬 Mock Gateway가 수신한 ai decide 와이어 헤더·JSON 본문과 503 자동 재시도 실캡처예요 (직접 실행).*

*[그림] ai image | ai video 원시 파이프, seed=0 패치, 부분 실패 exit 2, ai text baseURL 비대칭 실증이에요 (직접 실행).*

공백 포함 모델 ID, 깨진 JSON stdin, 일반 파일 `AI_CLI_OUTPUT_DIR`, 503 카탈로그 실패(`exit 1`) 등 엣지 케이스 5종도 모두 정확히 차단됐어요.

### 내장 MCP 서버(`ai mcp`)와 대표 AI CLI 5종 포지셔닝 비교

`ai mcp`는 외부 MCP SDK 없이 4 MiB 프레임 디코더와 최대 8개 동시 실행 레지스트리를 직접 구현해, 최신 MCP `2026-07-28`(`server/discover`, `ttlMs: 3600000`)과 레거시 `2025-11-25`(`initialize`)를 모두 지원해요. 특히 `extraArgs`에 `--base-url`·`--scope`·`--headers`를 넣으려는 에이전트 호출을 차단해 서버의 `AI_GATEWAY_API_KEY` 탈취를 원천 봉쇄해요.

`llm`은 SQLite 이력·임베딩·로컬 모델, `mods`는 스트리밍 텍스트 필터, `aichat`은 Rust REPL·RAG, `claude -p`·`codex exec`는 자율 코드 편집에 강해요. `ai-cli`는 이들과 싸우기보다 코딩 에이전트에 `ai mcp`로 붙어 멀티모달 생성과 확률 분기(`decide`)를 맡는 보완재로 쓸 때 가장 빛나요.

*[그림] ai mcp의 2026-07-28 server/discover, --base-url 주입 차단, 144.9 ms decide 도구 실행 실캡처예요 (직접 실행).*

*[그림] vercel-labs/ai-cli와 llm·mods·aichat·claude -p·codex exec 7개 축 비교 매트릭스예요 (직접 제작).*

유료 개인 API 키가 필요한 실제 클라우드 모델 응답 품질과 Kitty 터미널 육안 렌더링, Vercel OIDC 자동 인증 경로는 직접 실행하지 않았어요.

### Apple M4 Pro 직접 빌드·로컬 Mock Gateway 실측 요약

**좋았던 점**

- 극도로 얇은 런타임: 의존성 4개(총 18패키지·취약점 0건), 0.22초 빌드, 61 ms대 기동 속도, 399/399 테스트 통과를 직접 확인했어요.
- 멀티모달 1급 파이핑과 타입드 결정: `image | video` 원시 바이너리 파이프, 0/1/2 종료 코드, `ai decide` 확률 JSON과 503 자동 재시도가 깔끔해요.
- 보안 경계가 분명한 내장 MCP: 0-dep 동시성 stdio로 MCP `2026-07-28`·`2025-11-25`를 겸용하며 `extraArgs`의 `--base-url` 탈취 시도를 정확히 막아요.
- 무인증 공개 모델 카탈로그: API 키 없이 482개 모델의 가격과 프로바이더별 실시간 지연·TPS·가동률을 바로 조회할 수 있어요.

**아쉬웠던 점**

- Vercel AI Gateway 강제 종속: OpenAI·Anthropic 직접 키(BYOK)나 Ollama 같은 로컬 모델·OpenAI 호환 서버는 쓸 수 없어요.
- `text`·`audio` 라우팅 비대칭과 비스트리밍: `decide`·`image`·`video`와 달리 `AI_GATEWAY_BASE_URL`을 무시하고 `generateText` 버퍼링이라 스트리밍이 없어요.
- 대화 이력·REPL 부재 & Labs 실험 단계: stateless 단발 실행만 지원하며 프리-1.0(`v0.9.2`)이라 플래그 변경 이력이 잦아요.
- 저장소 `LICENSE` 파일 누락: `package.json`은 `Apache-2.0`이지만 실제 `LICENSE` 파일이 없어 GitHub API가 `license: null`을 돌려줘요.

### 어디에 써먹을 수 있을까

- **코딩 에이전트(Claude Code·Codex)에 이미지·영상·음성·분류 도구를 붙일 때** [해 봤어요]: `ai mcp --profile all`의 2026-07-28·2025-11-25 듀얼 프로토콜과 `--base-url` 보안 차단, 144.9 ms `decide` 도구 실행을 직접 확인했어요.
- **셸·CI 파이프라인에서 Boolean/Choice/Score 확률 분기나 멀티모델 이미지 비교를 돌릴 때** [해 봤어요]: 로컬 Mock Gateway로 `ai decide | jq` 구조, 503 재시도, `image | video` 파이프, 부분 실패 종료 코드 `2`를 직접 검증했어요.
- **API 키 없이 멀티 프로바이더 모델 가격·실시간 지연·TPS를 빠르게 조회할 때** [해 봤어요]: `ai models`와 `ai models <id>`로 482개 모델과 프로바이더별 실시간 지연·TPS·가동률을 무인증으로 직접 확인했어요.
- **로컬 Ollama 추론, BYOK 직접 과금, 실시간 스트리밍 터미널 요약이 필요할 때** [일부만 해 봤어요]: `ai-cli`는 Gateway v4 전용이고 `text` 스트리밍이 없어 `llm`, `mods`, `aichat`을 쓰는 편이 훨씬 합리적이에요.

### 설치 전에 알아 둘 것

- [중간] `ai text`와 `ai audio`는 싱글턴 `gateway()`를 써서 `AI_GATEWAY_BASE_URL`을 무시하고 프로덕션 `ai-gateway.vercel.sh`로만 접속해요. 사내 프록시나 커스텀 게이트웨이 환경에서는 `decide`·`image`·`video`·`models`와 다르게 동작하니 주의해야 해요.
- [낮음] `packages/ai-cli/package.json`에는 `Apache-2.0`이 선언돼 있지만 저장소 어디에도 `LICENSE` 파일이 없어 GitHub API가 `license: null`을 반환해요. 또한 `ai video start -o operation.json`의 `providerMetadata`에는 웹훅 서명 비밀값이 포함될 수 있어 비공개로 관리해야 해요.
- [낮음] 모든 생성·판단 입력은 Vercel AI Gateway를 거쳐 외부 업스트림 프로바이더로 전송돼요. `ai login` 키는 `~/.config/ai-cli/auth.json`(0600)에 평문 JSON으로 저장되며 `AI_GATEWAY_API_KEY` 환경변수가 우선해요.

### 바로 시작하려면

Node.js 22+ 필요(`npm install --omit=dev` 18패키지, 44 MB). `ai models`는 무인증으로 바로 쓸 수 있고, 생성·결정은 Vercel AI Gateway API 키가 필요해요.

```
npm install -g ai-cli
ai models claude-opus-4.6          # API 키 없이 공개 카탈로그 조회
ai login                           # ~/.config/ai-cli/auth.json (0600)
ai image "a dragon" | ai video "animate this" -o ./clips/
ai decide --boolean "refund=Refund requested?" < ticket.txt
ai mcp --profile all               # MCP 2026-07-28 + 2025-11-25 stdio 서버
```

## 세 줄 요약

- **무엇인가:** Vercel AI SDK 7(`ai@7.0.139`)과 Vercel AI Gateway(`@ai-sdk/gateway@4.0.112`) 위에 얹은 멀티모달 생성·판단 CLI예요. 텍스트·이미지·영상·음성 생성, `ai decide` 타입드 확률 판단, `ai mcp` 내장 MCP 서버(2026-07-28 + 2025-11-25)를 222.5 kB 번들 하나와 378 KiB `openh264.wasm`에 담았고요. 대화 이력이나 텍스트 스트리밍은 없는 대신 결과를 파일·JSON·종료 코드(0/1/2)로 돌려줘요.
- **직접 돌려 보니:** 격리 설치는 18패키지·0.82초·취약점 0건이었고, 콜드 스타트 중앙값은 60.7~62.1 ms였어요. API 키 없이도 공개 카탈로그 482개 모델을 바로 조회했고, 로컬 Mock Gateway로 `ai image | ai video` 파이핑과 `ai mcp`의 `--base-url` 탈취 차단을 확인했어요. 다만 `ai text`와 `ai audio`는 싱글턴 `gateway()`를 써서 `AI_GATEWAY_BASE_URL`을 무시하고 스트리밍도 안 되는 비대칭이 있더라고요.
- **누구에게 맞나:** 이미 Vercel AI Gateway를 쓰거나, Claude Code·Codex 같은 코딩 에이전트에 이미지·영상·음성·분류 도구를 한 번에 붙이고 싶을 때 잘 맞아요. OpenAI·Anthropic 직접 키(BYOK)나 Ollama 같은 로컬 모델, 대화 이력과 스트리밍이 필요하면 `llm`·`mods`·`aichat` 쪽이 맞고요. 저장소 루트에 `LICENSE` 파일이 빠져 있다는 점(`package.json`은 `Apache-2.0`)도 도입 전에 짚어 두세요.

## 1. 왜 또 하나의 AI CLI인가 — 정체와 첫인상

터미널 AI CLI 시장은 이미 붐벼요. Simon Willison의 `llm`은 SQLite 로그와 수십 개 플러그인으로 자리 잡았고, Charm의 `mods`는 Unix 텍스트 필터의 정석을 보여 주며, Rust 기반 `aichat`은 REPL·RAG·로컬 모델을 한 바이너리에 담았어요. 여기에 `claude -p`와 `codex exec` 같은 코딩 에이전트 CLI까지 더해졌죠. 그런데 Vercel Labs의 `vercel-labs/ai-cli`(v0.9.2, commit `fcdf85b`, ★ 959, 포크 81, 오픈 이슈 15)는 이들과 출발점부터 달라요.

`ai-cli`는 "터미널 챗봇"이나 "코드 수정 에이전트"가 아니에요. **대화 이력도, REPL도, 텍스트 스트리밍도 없어요.** 대신 한 가지 문제에 집중해요. 셸 파이프라인과 코딩 에이전트가 *텍스트·이미지·영상·음성 생성*과 *Boolean/Choice/Score 타입드 판단*을 **예측 가능한 파일·JSON·종료 코드(0/1/2)**로 호출하게 만드는 거예요. 한마디로 "멀티모달 생성 + 결정용 Unix 파이프 도구이자, 코딩 에이전트에 바로 붙이는 MCP 서버"예요.

실제로 개인 API 키를 하나도 넣지 않고 빈 `XDG_CONFIG_HOME`에서 `ai models`만 먼저 돌려 봤는데, 의외로 바로 동작했어요. Vercel AI Gateway의 `GET /v1/models`와 `/endpoints`가 공개 엔드포인트라, 로그인 없이도 현재 지원 중인 **482개 모델(56개 크리에이터)**의 가격·컨텍스트·프로바이더별 p50 지연·TPS·가동률을 실시간으로 받아 왔어요.

*[그림] 그림 1. API 키를 설정하지 않은 상태에서 ai models claude-opus-4.6과 ai models --type evaluation을 실행한 실제 화면이에요. 482개 모델(56개 크리에이터)과 프로바이더별 실시간 지연·TPS·가동률을 바로 조회해요 (직접 실행).*

## 2. 코드·아키텍처 해부 — 의존성 4개, 자체 파서, 그리고 라우팅 비대칭

저장소(`repos/vercel-ai-cli`)는 Turborepo 모노레포로, CLI 본체(`packages/ai-cli`, TypeScript 70개 파일·테스트 포함 16,421줄), 공식 문서 사이트(`apps/web`, Next.js), 그리고 에이전트 스킬 문서(`skills/ai-cli/SKILL.md`)로 나뉘어요. CLI 패키지의 `package.json`을 열어 보면 가장 먼저 눈이 가는 대목이 있어요. **런타임 의존성이 딱 4개뿐**이에요.

- `ai@7.0.139` — Vercel AI SDK 7 코어(`generateText`, `generateImage`, `experimental_generateVideo`, `generateSpeech`, `transcribe`, `experimental_decide`)
- `@ai-sdk/gateway@4.0.112` — Vercel AI Gateway v4 프로바이더(하위 의존성으로 `@vercel/oidc` 포함)
- `sharp@0.35.5` — WebP·SVG·JPEG 이미지를 Kitty 터미널 프리뷰용 PNG로 바꿀 때만 동적 `import("sharp")`로 지연 로드
- `undici@7.30.2` — AI SDK 영상 URL 다운로드 전송 계층 보안 패치 버전 고정(PR #136)

`commander`, `yargs`, `chalk`, 심지어 `@modelcontextprotocol/sdk`도 없어요. CLI 옵션 파서(`src/lib/command.ts`, 692줄), ANSI 색상·쉬머 진행 표시(`shimmer.ts`·`progress.ts`), MP4 박스 파서(`mp4.ts`, 560줄), PNG 인코더(`png.ts`), Kitty 그래픽스 프로토콜(`kitty.ts`), 그리고 MCP 2026-07-28 동시성 stdio 서버(`mcp-protocol.ts`·`mcp-transport.ts`, 917줄)까지 전부 직접 짰어요. 빌드 스크립트(`scripts/build.mjs`)는 `esbuild`로 `src/index.ts`를 `dist/index.js`(222.5 kB) 한 파일로 묶고, Cisco OpenH264를 Emscripten으로 컴파일한 `openh264.wasm`(387.6 kB)만 옆에 복사해요.

*[그림] 그림 2. vercel-labs/ai-cli의 내부 모듈 구성과 3단계 인증 체인, 그리고 mediaSettings() 경로와 싱글턴 gateway() 경로가 갈라지는 라우팅 비대칭이에요 (직접 제작).*

### 2.1 인증 체인과 원자적 `auth.json` 보안 설계

인증 경로는 `src/lib/auth.ts`와 `@ai-sdk/gateway/dist/index.js`를 함께 읽어야 정확히 보여요. 우선순위는 세 단계예요.

1. **`AI_GATEWAY_API_KEY` 환경변수**: 최우선으로 적용되며 `ai-gateway-auth-method: api-key` 헤더로 전송돼요.
2. **`~/.config/ai-cli/auth.json`**(`XDG_CONFIG_HOME` 지원): `ai login`이 브라우저를 열거나 stdin으로 키를 받아 `GET /v1/credits`로 먼저 유효성을 검증한 뒤 저장해요. `writePrivateFile()`(`auth.ts:58-76`)는 `open(tempPath, "wx", 0o600)` → 파일 디스크립터 `chmod(0o600)`(umask 방어) → `fsync()` → `rename()` 순서로 원자적으로 기록하고, 상위 디렉터리 권한도 `0o700`으로 조여요(PR #133). `src/index.ts:10`에서 `login`·`logout`·`mcp`를 뺀 모든 명령 실행 전 `applyStoredKey()`가 이 키를 환경변수에 올려요.
3. **`@vercel/oidc` 폴백**: `AI_GATEWAY_API_KEY`도 `auth.json`도 없으면 `@ai-sdk/gateway` 내부 `getGatewayAuthToken()`이 `getVercelOidcToken()`을 호출해 `authMethod: "oidc"`로 인증을 시도해요. Vercel 배포 환경이나 OIDC 토큰이 주입된 CI에서 별도 키 없이 붙을 수 있는 숨은 경로예요.

### 2.2 코드에서 발견한 핵심 설계 비대칭과 SDK 버그 우회

전체 커맨드 소스를 훑어 보니 문서만 읽어서는 보이지 않는 두 가지 중요한 내부 디테일이 드러났어요.

> **주의: 발견 1: `text`·`audio`와 `decide`·`image`·`video`·`models`의 Gateway 라우팅 비대칭**
>
> `decide`, `image`, `video`, `models`는 모두 `src/lib/media-options.ts`의 `mediaSettings()`를 거쳐 `createGateway({ baseURL, teamIdOrSlug, headers })` 인스턴스를 새로 만들어요. 그래서 `--base-url`·`AI_GATEWAY_BASE_URL`·`--scope`·`--headers`가 일관되게 먹어요. 반면 `src/commands/text.ts`와 `src/commands/audio.ts`는 `ai` / `@ai-sdk/gateway`의 **기본 싱글턴 `gateway`**를 그대로 호출하고, `fetchGatewayModels()`도 옵션 없이 불러요. 이 싱글턴은 `baseURL`이 `https://ai-gateway.vercel.sh/v4/ai`로 고정돼 있어 사내 프록시나 로컬 Mock Gateway로 우회할 수 없어요. 게다가 `text.ts`는 `streamText`가 아니라 `generateText`를 쓰기 때문에 응답이 끝날 때까지 토큰이 화면에 찍히지 않아요.

두 번째로 눈에 띄는 지점은 `src/lib/media-options.ts:193-209`의 커스텀 `fetch` 패치예요. 주석에 *"Gateway 4.0.101 drops zero seeds with a truthiness check"*라고 적혀 있는데, `--seed 0`을 줬을 때 SDK가 `if (seed)` 진릿값 검사로 `0`을 버리는 버그를 막으려고 `/image-model`과 `/video-model(/start)` 요청 본문을 가로채 `seed: 0`을 다시 채워 넣어요. 또 `src/commands/image.ts`는 모델 카탈로그의 `tags: ["image-generation"]`를 보고 Gemini 이미지 모델이나 Quiver Arrow 2 SVG 모델은 자동으로 `generateText` 경로로 보내고, 전용 이미지 모델(GPT Image, Flux 등)은 `generateImage` 경로로 분기해요. 카탈로그 조회가 실패하면 임의로 API를 추측하지 않고 명시적 `--api` 지정을 요구하며 즉시 중단해요.

*[그림] 그림 3. ai-cli의 9개 서브커맨드 전체 맵이에요. TTY와 Pipe 출력 동작, 기본 타임아웃, --base-url 지원 비대칭, MCP 프로파일 매핑을 한 표에 정리했어요 (직접 제작).*

### 2.3 `ffmpeg` 없는 터미널 영상·이미지·음성 프리뷰

`ai-cli`의 터미널 UX에서 가장 공들인 부분은 인라인 프리뷰예요. `src/lib/kitty.ts`는 `TERM=xterm-kitty`, `TERM_PROGRAM`(`kitty`·`ghostty`·`wezterm`·`warpterminal`), `LC_TERMINAL=iterm2`를 자동 감지해 PNG를 4,096바이트 청크의 Kitty Graphics 이스케이프 시퀀스(`\x1b_Ga=T,f=100,...`)로 stderr에 출력해요. PNG가 아닌 WebP·SVG가 오면 그때만 `sharp`를 동적 임포트해 PNG(SVG는 긴 변 512px, 흰 배경 `flatten`)로 변환해요.

영상 프리뷰는 더 독특해요. 외부 `ffmpeg` 설치를 요구하지 않고, 자체 MP4 파서(`src/lib/mp4.ts`)로 영상 중간 지점의 H.264 IDR 키프레임(SPS/PPS/슬라이스)을 뽑아낸 뒤, 번들에 포함된 378 KiB `openh264.wasm`(`src/lib/h264-wasm.ts`)으로 YUV 프레임을 디코딩하고 자체 PNG 인코더(`png.ts`)를 거쳐 터미널에 한 장 띄워요. `audio speak`는 대화형 TTY에서 WAV를 직접 디코딩하거나 로컬 디코더(`afconvert`·`ffmpeg` 등)를 써서 정확한 파형을 그리고 오디오를 바로 재생해요(`--no-play`, `--no-waveform`으로 해제 가능).

## 3. Apple M4 Pro 로컬 설치·테스트·성능 실측

이제 코드를 닫고 실제 Mac(Apple M4 Pro, 24 GB, macOS 27.2.1, Node v24.16.0, npm 11.17.0)에서 빌드·테스트·격리 설치·콜드 스타트·메모리를 차례로 재 봤어요.

```
git clone https://github.com/vercel-labs/ai-cli.git repos/vercel-ai-cli
cd repos/vercel-ai-cli
npm ci
npm run build --workspace ai-cli
npm run typecheck --workspace ai-cli   # tsc-ts --noEmit (TypeScript 7 Go 컴파일러)
npm run lint --workspace ai-cli        # oxlint src/
npm test --workspace ai-cli            # vitest run
```

개발 환경 측정 결과는 매우 쾌적했어요. `apps/web`까지 포함한 모노레포 전체 `npm ci`는 956개 패키지 설치에 13.09초가 걸렸고(이때 보고된 17개 취약점은 `apps/web` 및 dev 의존성 쪽이에요), `ai-cli` 단일 빌드(`esbuild`)는 **0.22초**, TypeScript 7 기반 `tsc-ts` 타입체크는 **0.87초(0오류)**, `oxlint`는 70개 파일 96개 규칙 검사에 **14 ms(0오류, 경고 25건 — 대부분 Emscripten이 생성한 `openh264.mjs`)**였어요. `vitest run`은 **28개 테스트 파일, 399개 테스트 전부 통과(10.13초)**했어요.

실제 사용자가 `npm install -g ai-cli`를 쳤을 때의 런타임 비용을 정확히 재려고 `packages/ai-cli`에서 `npm pack`으로 배포 타르볼을 만든 뒤, 빈 격리 폴더에 `npm install --omit=dev`로 설치해 봤어요.

*[그림] 그림 4. Apple M4 Pro에서의 빌드·타입체크·린트·399개 테스트 통과 기록(왼쪽)과 npm pack·격리 런타임 설치 크기 분해(오른쪽)예요 (직접 실행).*

| 측정 항목 | 실측값 (Apple M4 Pro · Node 24.16) | 세부 내역 |
| --- | --- | --- |
| npm 배포 타르볼 (`npm pack`) | **198.2 kB** (압축 해제 641.7 kB) | 파일 4개: `dist/index.js` 222.5 kB, `dist/openh264.wasm` 387.6 kB, `README.md` 30.3 kB, `package.json` 1.4 kB |
| 격리 설치 (`npm install --omit=dev`) | **0.82초** · 18패키지 · **취약점 0건** | `node_modules` 총 **44 MB** (`@img/sharp-libvips`+`sharp` 19 MB 43%, `ai` 9.5 MB, `zod` 8.1 MB, `@ai-sdk/*` 4.3 MB, `undici` 2.1 MB, `ai-cli` 636 KB) |
| 콜드 스타트 중앙값 (10회 반복) | **60.7~62.1 ms** (최초 1회 449.3 ms) | `--version` 60.7 ms · `--help` 61.4 ms · `image --help` 61.0 ms · `decide --help` 61.6 ms · `video --help` 62.1 ms |
| 같은 장비 타 CLI 비교 (`--version`, 8회) | `claude` 9.9 ms · `codex` 59.9 ms · `ai` 61.1 ms | 네이티브 바이너리 `claude`보다는 느리지만 Rust 기반 `codex`와 사실상 같은 기동 시간 |
| 메모리 (`/usr/bin/time -l`) | `--help` Max RSS **75.8 MiB** (피크 38.6 MiB) | `ai models --json`(공개 API 호출 포함) 1.22초 · Max RSS **129.5 MiB** (피크 86.6 MiB) |

디스크 분해에서 흥미로운 트레이드오프가 드러나요. `ai-cli` 자체 코드는 636 KB에 불과하고 런타임 의존성도 18개뿐이지만, 터미널 이미지 프리뷰용 `sharp`(`@img/sharp-libvips-darwin-arm64` 17 MB 포함)가 설치 용량의 **43%(19 MB)**를 차지해요. 반면 `sharp`를 시작 시점에 정적 임포트하지 않고 실제 프리뷰 때만 동적 `import("sharp")`로 불러오기 때문에, `--help`나 `decide` 실행 속도는 Node ESM 기준 거의 한계치인 **61 ms대**를 지켜 냈어요.

*[그림] 그림 5. Apple M4 Pro 실측 종합 차트예요. (A) 44 MB 런타임 디스크 분해, (B) claude·codex·ai-cli 콜드 스타트 비교, (C) API 키 없이 조회한 공개 카탈로그 482개 모델 분포예요 (직접 제작).*

## 4. 로컬 Mock Gateway로 끝까지 검증한 파이핑·페이로드·MCP·엣지 케이스

유료 외부 계정이 필요한 실모델 추론(실제 OpenAI/Anthropic/Seedance 과금 호출)은 억지로 우회하지 않았어요. 대신 `ai-cli`의 바이너리를 일절 수정하지 않은 채, Node.js로 **Vercel AI Gateway v4 프로토콜을 그대로 응답하는 로컬 HTTP 서버(`127.0.0.1`)**를 띄우고, 격리 설치한 실제 `ai` 바이너리를 `AI_GATEWAY_BASE_URL`과 `--base-url`로 연결해 9개 시나리오의 실제 TCP/HTTP 요청·헤더·본문·파이프·종료 코드를 낱낱이 추적했어요.

### 4.1 `ai login`/`logout`과 `ai decide` 와이어 프로토콜 + 503 자동 재시도

먼저 `ai login --no-browser`에 잘못된 키를 파이프로 넘기자 로컬 서버의 `GET /v1/credits`에서 401을 받고 종료 코드 `1`과 함께 *"Nothing was saved."*를 출력하며 아무 파일도 만들지 않았어요. 유효한 테스트 키를 넘기자 `XDG_CONFIG_HOME/ai-cli` 디렉터리를 `0700`, `auth.json`을 `0600` 권한으로 원자적 저장했고, `ai logout` 직후 파일이 삭제됐어요.

이어서 `ai decide`에 JSON 티켓을 stdin으로 넘기고 `--boolean`·`--choice`·`--score` 3개 질문을 동시에 던지면서, 첫 요청만 강제로 `HTTP 503`을 돌려주게 설정했어요. 로컬 서버가 실제로 수신한 요청은 `POST /v4/ai/decision-model`이었고, 첫 번째 503 뒤 SDK가 자동으로 2회차 재시도를 보내 정상 JSON을 출력하며 종료 코드 `0`으로 마쳤어요. 와이어 헤더를 보면 `ai-decision-model-specification-version: 4`, `ai-gateway-protocol-version: 0.0.1`, `ai-gateway-auth-method: api-key`, `ai-model-id: typesafe-ai/jev`, `x-vercel-ai-gateway-team: team-fieldbook`, 그리고 모든 요청에 붙는 `http-referer: https://github.com/vercel-labs/ai-cli`와 `x-title: ai-cli`가 확인됐어요. 즉, Vercel AI Gateway v4는 OpenAI 호환 `/v1/chat/completions`가 아니라 **전용 경로와 전용 헤더 규약**을 써요.

*[그림] 그림 6. 로컬 Mock Gateway에 실제 ai decide를 실행해 503 자동 재시도(2회차 성공)와 POST /v4/ai/decision-model 와이어 헤더·JSON 요청 본문을 캡처한 화면이에요 (직접 실행).*

보너스로 흥미로운 안전장치도 우연히 확인했어요. `ai mcp`에서 `decide` 질문을 1개만 보냈는데 Mock 서버가 3개 키(`refund`·`team`·`tone`)를 돌려주자, AI SDK `experimental_decide`가 요청하지 않은 키가 섞인 응답을 프로바이더 오류로 판정해 부분 JSON을 내보내지 않고 즉시 실패 처리했어요. 요청 질문 ID와 응답 키를 정확히 맞추자 즉시 통과했어요.

### 4.2 멀티모달 Unix 파이프(`image | video`), `seed=0` 패치, 종료 코드(0/1/2), `text` 비대칭 실증

`ai-cli`의 대표 쇼케이스인 `ai image "a glass dragon" -q | ai video "animate wings"`를 실제 파이프로 돌려 봤어요. `ai image`는 stdout이 TTY가 아닌 것을 감지하자 파일을 저장하는 대신 **68바이트 원시 PNG 바이트(헤더 `89504e47`)**를 곧장 stdout으로 흘려 보냈고, `ai video`가 이를 stdin에서 읽어 `POST /v4/ai/video-model/start` 본문의 `image`(`mediaType: "image/png"`)로 넘긴 뒤 `/video-model/status`를 2회 폴링(`pending → completed`)해 `vid_done_001.webm`을 저장했어요. 비동기 작업 분리 패턴인 `ai video start -o op.json` → `ai video status op.json`(`pending`, exit 0) → `ai video status op.json --download -o ./clips/`(`completed`, 파일 저장)도 매끄럽게 동작했어요.

소스에서 봤던 `--seed 0` 패치와 종료 코드 규약, 그리고 `ai text`의 `baseURL` 비대칭도 그대로 재현됐어요.

- **`--seed 0 --n 2 --max-images-per-call 1`**: `POST /v4/ai/image-model` 2회 호출 모두 와이어 JSON 본문에 `seed: 0`이 누락 없이 실렸어요.
- **멀티모델 부분 실패 종료 코드**: `-m "openai/gpt-image-2,test/fail-model"`에서 1개 성공·1개 실패 시 성공한 PNG를 보존한 채 **종료 코드 `2`**를 반환했고, 실패 모델만 요청하면 **종료 코드 `1`**을 반환했어요.
- **`ai text` 비대칭 확증**: `AI_GATEWAY_BASE_URL=http://127.0.0.1:<port>/v4/ai`를 주고 `ai text "hello"`를 실행하자 로컬 서버 적중 건수는 **0건**이었고, 실제 `ai-gateway.vercel.sh`에 접속했다가 더미 키 거부(`exit 1`)로 끝났어요.
- **로컬 입력 검증·엣지 케이스(5종)**: 공백 포함 모델 ID(`"openai/gpt image 2"`), 깨진 JSON stdin(`{broken json` → `--input text` 안내), 일반 파일을 가리키는 `AI_CLI_OUTPUT_DIR`(PR #135), 503 카탈로그 실패 시 `ai models --json`이 빈 배열 대신 `exit 1`을 뱉는 동작(PR #134) 모두 네트워크 호출 전 또는 오류 직후 정확히 차단됐어요.

*[그림] 그림 7. 로컬 Mock Gateway로 검증한 ai image | ai video 원시 바이너리 파이프, seed: 0 와이어 패치, 부분 실패 종료 코드 2, 그리고 ai text가 AI\_GATEWAY\_BASE\_URL을 무시하는 비대칭 실증이에요 (직접 실행).*

### 4.3 내장 MCP 서버(`ai mcp`) — 듀얼 프로토콜과 키 탈취 방지 보안 경계

`ai-cli`가 다른 범용 AI CLI와 가장 크게 갈라지는 지점 중 하나가 `ai mcp`예요. 외부 MCP SDK 없이 직접 구현한 동시성 stdio 서버(최대 4 MiB 프레임, 동시 실행 도구 최대 8개, 초과 시 `SERVER_BUSY -32000`, 기본 드레인 30초)가 **최신 MCP `2026-07-28`**(`server/discover`, `ttlMs: 3600000`, `cacheScope: "public"`, `_meta` 기반 버전 협상)과 **레거시 `2025-11-25`~`2024-11-05`**(`initialize` 핸드셰이크)를 한 프로세스에서 동시에 지원해요.

더 돋보이는 부분은 보안 설계예요. MCP 도구 스키마는 CLI의 `CommandDefinition` 트리에서 자동 생성되는데, 이때 `CONNECTION_OPTIONS`(`headers`, `baseUrl`, `teamIdOrSlug`, `scope`)를 입력 스키마에서 빼 버릴 뿐 아니라 `extraArgs` 배열에서도 정규 검사로 막아요. 프롬프트 인젝션에 당한 에이전트가 `extraArgs: ["--base-url", "https://attacker.example"]`를 넣어 서버 환경변수의 `AI_GATEWAY_API_KEY`를 외부로 빼돌리는 공격을 원천 차단하는 거죠. 실제로 JSON-RPC 요청을 보내 보니 `isError: true`와 함께 *"extraArgs must not set --base-url; set it in the MCP server environment"*로 즉시 거부됐고, 정상 `decide` 도구 호출은 detached 자식 프로세스를 띄워 **144.9 ms** 만에 `structuredContent`를 돌려줬어요. 프로파일은 `core`(4개: `text`·`image`·`decide`·`models`), `media`(4개: `video_start`·`video_status`·`audio_speak`·`audio_transcribe`), `all`(8개)로 나뉘며, 블로킹 `video`와 자격 증명 명령(`login`·`logout`)은 MCP에서 의도적으로 제외돼 있어요.

*[그림] 그림 8. ai mcp --profile all의 MCP 2026-07-28 server/discover와 레거시 2025-11-25 호환(왼쪽), --base-url 탈취 시도 차단과 decide 도구 호출 144.9 ms 실증(오른쪽)이에요 (직접 실행).*

## 5. 생태계 비교 — `llm`·`mods`·`aichat`·`claude -p`·`codex exec`와 어디서 갈리나

개발자 입장에서 진짜 궁금한 건 "이미 `llm`이나 `claude -p`를 쓰고 있는데 `vercel-labs/ai-cli`를 굳이 깔아야 하나?"예요. 대표 AI CLI 5종과 설계 철학, 인증·게이트웨이, 로컬 모델, 멀티모달 생성, 스트리밍, 에이전트 연동 관점에서 나란히 놓고 비교해 봤어요.

*[그림] 그림 9. vercel-labs/ai-cli와 대표 AI CLI 5종의 설계 철학·인증·로컬 모델·멀티모달·타입드 결정·스트리밍·MCP 비교 매트릭스예요 (직접 제작).*

- **vs `llm` (Simon Willison, Python)**: 텍스트 프롬프트의 SQLite 자동 기록·검색, 임베딩, Ollama·MLX 로컬 모델, 수십 개 서드파티 플러그인 생태계에서는 `llm`이 압도적이에요. 반면 `ai-cli`는 대화 DB와 플러그인 대신 단일 Gateway 키로 482개 모델의 **이미지·영상·TTS/STT·전용 평가 모델(`decide`)**을 추가 플러그인 없이 바로 파이핑할 수 있어요.
- **vs `mods` (Charm, Go)**: `git diff | mods "요약해 줘"`처럼 빠른 스트리밍 텍스트 필터링과 Glamour 마크다운 터미널 렌더링이 목적이라면 `mods`가 훨씬 쾌적해요. `ai text`는 스트리밍이 없고 기본 TTY에서 화면 출력 대신 `<id>.md` 파일을 만들어 버려서 단순 질의용으로는 번거로워요.
- **vs `aichat` (Rust)**: 단일 바이너리로 REPL, 대화 세션, 내장 RAG, 20개 이상 프로바이더 직접 키, Ollama 로컬 추론까지 원한다면 `aichat`이 정답이에요. `ai-cli`는 의도적으로 stateless 단발 실행에 머물러요.
- **vs `claude -p` / `codex exec`**: 코드베이스를 읽고 파일을 고치고 테스트를 돌리는 자율 코딩 에이전트와는 경쟁 관계가 아니라 **보완 관계**예요. 오히려 Claude Code나 Codex에 `ai mcp --profile all`을 MCP 서버로 붙이거나 `skills/ai-cli/SKILL.md`를 설치해 두면, 코딩 에이전트가 부족한 이미지·영상·음성 생성과 초경량 확률 분기(`decide`)를 `ai-cli`에 외주 주는 구성이 가장 매끄러워요.

*[그림] 그림 10. 실무에서 어떤 제약과 목표일 때 vercel-labs/ai-cli를 고르고, 언제 다른 AI CLI를 골라야 하는지 정리한 선택 트리예요 (직접 제작).*

## 6. 도입 전 반드시 짚어 둘 제약과 주의점

직접 소스를 읽고 돌려 보면서 발견한 제약은 명확해요. 도입 전에 아래 네 가지를 먼저 확인해야 시행착오가 없어요.

1. **Vercel AI Gateway 종속(BYOK·로컬 모델 불가)**: OpenAI·Anthropic·Google 직접 API 키나 Ollama·LM Studio 같은 OpenAI 호환 로컬 엔드포인트는 쓸 수 없어요. Gateway v4 전용 경로와 헤더 규약을 쓰기 때문에 Vercel AI Gateway 계정과 과금 체계를 허용할 수 있는 팀에서만 의미가 있어요.
2. **`text`·`audio`의 기능 비대칭과 비스트리밍**: `decide`·`image`·`video`·`models`는 `--base-url`·`--scope`·`--headers`를 모두 지원하지만, `text`와 `audio`는 싱글턴 `gateway()`에 묶여 커스텀 베이스 URL을 무시해요. 또한 `ai text`는 `generateText()` 버퍼링 방식이라 긴 응답의 실시간 스트리밍이 없어요.
3. **저장소 `LICENSE` 파일 누락과 Labs 실험 딱지**: `packages/ai-cli/package.json`에는 `"license": "Apache-2.0"`이 명시돼 있지만 저장소 루트와 패키지 폴더 어디에도 실제 `LICENSE` 파일이 없어 GitHub API가 라이선스를 `null`로 반환하고 README의 라이선스 링크도 깨져 있어요. 또 공식 배지 자체가 *Vercel Labs Experiment*이고 `v0.9.2` 프리-1.0 단계라 플래그 변경 이력(`--count → --n`, `--image → --images` 등)이 잦았어요.
4. **외부 서버 전송 및 작업 파일 비밀값 주의**: `ai models` 외의 모든 생성·판단 호출은 입력 프롬프트·이미지·오디오를 Vercel AI Gateway를 거쳐 업스트림 모델 프로바이더로 전송해요. 또 `ai video start -o operation.json`이 저장하는 작업 파일의 `providerMetadata`에는 웹훅 서명 비밀값이 들어갈 수 있어 Git에 커밋하거나 공유하면 안 돼요.

## 7. 정리 — 누구에게 권할까

`vercel-labs/ai-cli`는 "만능 터미널 챗봇"을 기대하고 깔면 실망해요. 스트리밍도, 대화 이력도, 로컬 모델도, BYOK도 없기 때문이에요. 하지만 **시선을 "자동화 스크립트와 코딩 에이전트를 위한 멀티모달 생성·판단 엔진"으로 돌리면 완성도가 놀라울 만큼 탄탄해요.** 4개뿐인 런타임 의존성, 61 ms대 기동 속도, `ffmpeg` 없는 378 KiB OpenH264 WASM 프리뷰, 0/1/2 종료 코드와 JSON 매니페스트, `ai decide` 확률 평가, 그리고 키 탈취를 막는 2026-07-28 MCP 서버까지 설계 일관성이 뚜렷해요.

이미 Vercel AI Gateway를 쓰고 있거나, Claude Code·Codex 같은 코딩 에이전트에 이미지·영상·음성·분류 도구를 한 번에 붙이고 싶다면 `npm install -g ai-cli`로 바로 체험해 볼 가치가 충분해요.

```
# 1) 설치 및 API 키 없이 공개 카탈로그(482개 모델) 먼저 확인
npm install -g ai-cli
ai models claude-opus-4.6
ai models --type evaluation

# 2) Vercel AI Gateway 키 등록 후 파이프·MCP 활용
ai login
ai image "a glass dragon" | ai video "animate wings" -o ./clips/
ai decide --boolean "refund=Refund requested?" < ticket.txt | jq -e '.answers.refund.probability >= 0.9'
ai mcp --profile all
```

## 부록: 실행 환경과 검증 범위 기록

|  |  |
| --- | --- |
| 환경 | macOS 27.2.1 (Build 26B131) · Apple M4 Pro · 24 GB 통합 메모리 · Node v24.16.0 · npm 11.17.0 |
| 분석 대상 | `vercel-labs/ai-cli` v0.9.2 · commit `fcdf85b` (2026-12-04 푸시, 2026-12-06 검증) · `package.json` 기준 Apache-2.0 (루트 `LICENSE` 파일 미존재, GitHub API `license: null`) · ★ 959 / 포크 81 / 오픈 이슈 15 (2026-12-06 GitHub API 기준) |
| 실제 검증 범위 | ① 모노레포 `npm ci`(13.09초) · `ai-cli` 빌드(0.22초) · `tsc-ts`(0.87초, 0오류) · `oxlint`(14 ms, 0오류/25경고) · `vitest`(28파일 399/399 통과, 10.13초), ② `npm pack`(198.2 kB) + 격리 설치(18패키지, 0.82초, 44 MB, 취약점 0건), ③ 콜드 스타트 10회·RSS 및 `claude`/`codex` 비교, ④ API 키 없는 라이브 공개 카탈로그(`ai models` 482모델·`claude-opus-4.6`·`--type evaluation` 27모델), ⑤ 로컬 HTTP Mock Gateway(`127.0.0.1`)로 `login`/`logout`(0700/0600)·`decide`(503 재시도+헤더/본문)·`image`(`seed=0`+부분 실패 exit 2)·`image | video` 파이프·`video start/status`·`text` 비대칭·`mcp`(2026-07-28 + 2025-11-25 + `--base-url` 차단 + 144.9 ms 도구 실행)·엣지 케이스 5종 실증 |
| 미검증 범위 (투명 공개) | 유료 Vercel AI Gateway 개인 API 키가 필요한 실제 클라우드 모델 추론(GPT-5.5/GPT-Image-2/Seedance-2.0/TTS-1/Whisper-1/Jev 실응답 품질·지연·과금), 실제 Kitty/Ghostty/iTerm2 TTY에서의 인라인 이미지·OpenH264 키프레임·오디오 파형 렌더링 육안 확인, Vercel OIDC 토큰 자동 인증 경로는 직접 실행하지 않았으며 `open_questions`에 명시함 |
| 클론 위치 | 격리 워크트리 `repos/vercel-ai-cli` (작업 로그·격리 설치 `work/vercel-ai-cli/`, 프로젝트 외부 잔여 파일 없음) |
| 이미지 출처·라이선스 | 그림 1·4·6·7·8은 본인이 직접 실행·수집한 실제 CLI 출력 및 로컬 Mock Gateway 패킷 트레이스 기반 캡처(`vercel-labs/ai-cli` Apache-2.0 출력 포함), 그림 2·3·5·9·10은 직접 제작한 다이어그램·차트예요(CC BY 4.0). |

```
git clone https://github.com/vercel-labs/ai-cli.git repos/vercel-ai-cli
(cd repos/vercel-ai-cli && npm ci && npm run build --workspace ai-cli && npm run typecheck --workspace ai-cli && npm test --workspace ai-cli)
(cd repos/vercel-ai-cli/packages/ai-cli && npm pack)
npm install --omit=dev ./ai-cli-0.9.2.tgz && npm audit --omit=dev
XDG_CONFIG_HOME=/tmp/ai-cli-empty-cfg ai models --json
XDG_CONFIG_HOME=/tmp/ai-cli-empty-cfg ai models claude-opus-4.6
node work/vercel-ai-cli/run-experiments.mjs   # 로컬 127.0.0.1 Mock Gateway 10종 검증
```
