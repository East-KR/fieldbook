---
name: vercel-ai-cli
description: vercel-labs/ai-cli (v0.9.2, commit fcdf85b, package.json Apache-2.0 / 루트 LICENSE 파일 미존재). Vercel AI SDK 7과 Vercel AI Gateway v4 위에 구축된 멀티모달 생성·타입드 결정·내장 MCP stdio 서버 CLI. Apple M4 Pro 격리 설치·콜드 스타트·라이브 공개 카탈로그(482모델)·로컬 Mock Gateway 와이어 추적·대표 AI CLI 5종 비교 결과가 필요할 때 읽는다.
aliases: ["ai-cli", "vercel-labs/ai-cli", "Vercel AI CLI", "ai mcp", "ai decide"]
metadata:
  type: tool
  repo: vercel-labs/ai-cli
  homepage: https://ai-cli.dev
  license: Apache-2.0
  tags: [터미널, LLM 게이트웨이, MCP, 에이전트 스킬, TypeScript]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-vercel-ai-cli]
  goals: [llm-app, mcp-integration, dev-workflow]
  use_when: "Vercel AI Gateway 키 하나로 셸·CI에서 이미지→영상 파이핑, TTS/STT, `ai decide` 확률 분기를 예측 가능한 JSON·종료 코드(0/1/2)로 실행하거나, Claude Code·Codex 같은 코딩 에이전트에 `ai mcp --profile all`로 멀티모달·결정 도구를 한 번에 붙일 때."
  avoid_when: "Ollama·MLX 등 로컬/오프라인 모델, OpenAI·Anthropic 직접 키(BYOK), 텍스트 실시간 스트리밍, 대화 이력·REPL이 필요할 때(`ai-cli`는 Vercel AI Gateway v4 전용이며 `ai text`는 `generateText` 버퍼링으로 스트리밍을 지원하지 않음)."
  install_risk: low
  cost: "격리 설치 0.82초(18패키지, 44 MB, 취약점 0건; `sharp` 19 MB가 43%) · 콜드 스타트 60.7~62.1 ms(Max RSS 75.8 MiB) · 라이브 `ai models --json` 1.22초(Max RSS 129.5 MiB) · `ai mcp` 도구 호출 144.9 ms(로컬 Mock, 1회)"
  evidence: one-run
---

## Current picture

- `vercel-labs/ai-cli`(v0.9.2, commit `fcdf85b`, ★ 959, 포크 81, 오픈 이슈 15)는 Vercel Labs의 멀티모달 터미널 CLI로, 텍스트·이미지·영상·음성(TTS/STT) 생성, 타입드 확률 평가(`ai decide`), 공개 모델 조회(`ai models`), 내장 동시성 MCP stdio 서버(`ai mcp`)를 런타임 의존성 4개(`ai@7.0.139`, `@ai-sdk/gateway@4.0.112`, 지연 로드 `sharp@0.35.5`, `undici@7.30.2`)로 묶는다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- Apple M4 Pro(Node v24.16.0)에서 직접 빌드(0.22초, `dist/index.js` 222.5 kB + `dist/openh264.wasm` 387.6 kB), `tsc-ts` 타입체크(0.87초, 0오류), `oxlint`(14 ms, 0오류/25경고), `vitest`(28파일 **399/399 통과**, 10.13초)를 확인했다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `npm pack`(198.2 kB, 4파일) 격리 설치(`npm install --omit=dev`)는 **18패키지 · 0.82초 · 44 MB · 런타임 취약점 0건**이었고, `sharp`가 지연 로드되어 콜드 스타트 중앙값은 **60.7~62.1 ms**(Max RSS 75.8 MiB)로 로컬 `codex --version`(59.9 ms)과 거의 같았다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- API 키 없이 라이브 `ai models`를 조회해 **482개 모델(56개 크리에이터: text 328, image 50, video 37, speech 27, evaluation 27, transcription 20; 7개는 text+image 겸용)**과 프로바이더별 실시간 지연·TPS·가동률을 확인했다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 로컬 HTTP Mock Gateway(`127.0.0.1`)로 `ai login`/`logout`(0700/0600 atomic), `ai decide`(503 재시도 및 `POST /v4/ai/decision-model` 와이어 헤더), `ai image | ai video` 원시 PNG 파이핑, `seed=0` 패치, 부분 실패 종료 코드 `2`, `ai mcp` 2026-07-28 + 2025-11-25 듀얼 프로토콜과 `--base-url` 주입 차단을 검증했다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 가장 중요한 주의점: Vercel AI Gateway 전용(BYOK·Ollama 불가)이고, `ai text`와 `ai audio`는 싱글턴 `gateway()`를 써서 `AI_GATEWAY_BASE_URL`을 무시하고 비스트리밍으로 동작한다. 또한 `package.json`은 `Apache-2.0`이나 저장소에 `LICENSE` 파일이 없어 GitHub API가 `license: null`을 반환한다. [[cautions-low-2]] 496·497번. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Vercel AI Gateway 계정으로 이미지→영상 파이핑, TTS/STT, `ai decide` 확률 분기를 자동화하거나 코딩 에이전트(`claude -p`, `codex exec`)에 `ai mcp --profile all`로 미디어 생성·평가 도구를 붙일 때 추천한다(1회 실측, `ai mcp` 도구 호출 144.9 ms·`--base-url` 탈취 차단 검증). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- (판정) API 키 없이 멀티 프로바이더 모델 가격과 실시간 지연·TPS·가동률을 조회하는 용도로도 `ai models`를 바로 쓸 수 있다(1회 실측, 482모델 1.22초). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- (판정) Ollama 등 로컬 모델, OpenAI·Anthropic 직접 키(BYOK), 텍스트 실시간 스트리밍, SQLite 대화 이력·REPL이 필요하면 비추천이다. 이 영역은 `llm`, `mods`, `aichat`이 적합하다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- (판정) install_risk low: 격리 런타임 설치는 18패키지 44 MB에 취약점 0건이고 `ai login`은 `0600` 원자적 저장을 사용한다. 단 모든 생성 입력이 Vercel AI Gateway로 전송되고 `text`·`audio`가 `AI_GATEWAY_BASE_URL`을 무시하며 루트 `LICENSE` 파일이 누락돼 있다. [[cautions-low-2]] 496·497번. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## What it is

- Turborepo 모노레포로 CLI 패키지(`packages/ai-cli`, 70개 TS 파일·16,421줄), Next.js 문서 사이트(`apps/web`), 에이전트 스킬(`skills/ai-cli/SKILL.md`)로 구성된다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `commander`·`chalk`·`@modelcontextprotocol/sdk` 같은 외부 프레임워크 없이 CLI 파서(`src/lib/command.ts`), MP4 파서(`mp4.ts`), PNG 인코더(`png.ts`), Kitty 그래픽스(`kitty.ts`), OpenH264 WASM 디코더(`h264-wasm.ts` + `openh264.wasm` 378 KiB), 동시성 MCP stdio 서버(`mcp-protocol.ts`·`mcp-transport.ts`)를 자체 구현했다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 인증은 1순위 `AI_GATEWAY_API_KEY`, 2순위 `~/.config/ai-cli/auth.json`(`ai login`), 3순위 `@ai-sdk/gateway` 내부 `@vercel/oidc` 폴백(`authMethod: "oidc"`) 순으로 해석한다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `decide`·`image`·`video`·`models`는 `mediaSettings()`로 커스텀 `createGateway({ baseURL, teamIdOrSlug, headers })`를 생성하고 `seed=0` 누락 버그 우회 `fetch` 래퍼를 얹는 반면, `text`·`audio`는 기본 싱글턴 `gateway()`를 그대로 호출한다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## How to run

- 전역 설치: `npm install -g ai-cli` (Node.js 22+ 필요). 소스 개발은 Node.js 24+에서 `npm ci && npm run build --workspace ai-cli && npm test --workspace ai-cli`. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 무인증 공개 카탈로그 조회: `ai models`, `ai models claude-opus-4.6`, `ai models --type evaluation`, `ai models --json`. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 인증 및 멀티모달·결정 실행: `ai login`(또는 `AI_GATEWAY_API_KEY` 설정) 후 `ai image "a glass dragon" | ai video "animate wings" -o ./clips/`, `ai decide --boolean "refund=Refund requested?" < ticket.txt`. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- MCP 서버 실행: `ai mcp --profile core`(4개 도구), `ai mcp --profile media`(4개 도구), `ai mcp --profile all`(8개 도구). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## Observed results

- 빌드·검증(Apple M4 Pro, Node v24.16.0): 모노레포 `npm ci` 13.09초(956패키지), `ai-cli` 빌드 0.22초(`dist/index.js` 222.5 kB + `dist/openh264.wasm` 387.6 kB), `tsc-ts` 0.87초(0오류), `oxlint` 14 ms(0오류, 경고 25건), `vitest` 10.13초(28파일 399/399 통과)(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 격리 런타임 설치(`npm pack` 198.2 kB → `npm install --omit=dev`): 0.82초, 18패키지, 취약점 0건, 총 44 MB(`@img/sharp-libvips-darwin-arm64`+`sharp` 19 MB 43%, `ai` 9.5 MB, `zod` 8.1 MB, `@ai-sdk/*` 4.3 MB, `undici` 2.1 MB, `ai-cli` 636 KB)(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 콜드 스타트·메모리(10회 중앙값): `--version` 60.7 ms(최초 1회 449.3 ms), `--help` 61.4 ms(Max RSS 75.8 MiB / 피크 38.6 MiB), `image --help` 61.0 ms, `decide --help` 61.6 ms, `video --help` 62.1 ms. 같은 장비 8회 비교: `claude --version` 9.9 ms, `codex --version` 59.9 ms, `ai --version` 61.1 ms(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 라이브 공개 카탈로그(`GET https://ai-gateway.vercel.sh/v1/models`, 1.22초, Max RSS 129.5 MiB): 482개 모델(56개 크리에이터 — text 328, image 50, video 37, speech 27, evaluation 27, transcription 20; 7개는 text+image 겸용). `ai models claude-opus-4.6`은 가격과 3개 프로바이더(`anthropic` 0.9s/45tps, `bedrock` 0.7s/66tps, `vertexAnthropic` 1.2s) 실시간 표를 출력했다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 로컬 Mock Gateway(`127.0.0.1`) 실증: `ai login` 401 미저장·200 `0700`/`0600` 저장, `ai decide` 1차 503 → 2회차 성공(`POST /v4/ai/decision-model`, `ai-decision-model-specification-version: 4`, `x-vercel-ai-gateway-team`, `http-referer`, `x-title`), `ai image --seed 0 --n 2 --max-images-per-call 1`에서 와이어 본문 `seed: 0` 2회 확인, 멀티모델 부분 실패 exit `2` / 전체 실패 exit `1`, `ai image | ai video` 68바이트 PNG 파이핑 + 2회 폴링 `.webm` 저장, `ai mcp` 2026-07-28 `server/discover`(`ttlMs: 3600000`)·2025-11-25 `initialize`·`--base-url` 주입 차단·`decide` 도구 호출 144.9 ms를 확인했다(1회). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## Limits and gotchas

- `ai text`와 `ai audio`는 싱글턴 `gateway()`를 사용해 `AI_GATEWAY_BASE_URL`을 무시한다(로컬 Mock Gateway 실행 시 로컬 서버 적중 0건, 프로덕션 `ai-gateway.vercel.sh`로 접속해 키 거부 `exit 1` 확인). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `ai text`는 `streamText`가 아닌 `generateText`를 써서 실시간 토큰 스트리밍이 없고, 대화 이력·REPL·로컬 모델(Ollama)·BYOK 직접 키를 지원하지 않는다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `packages/ai-cli/package.json`에는 `Apache-2.0`이 선언돼 있지만 저장소에 실제 `LICENSE` 파일이 없어 GitHub API가 `license: null`을 반환하고 README 라이선스 링크가 깨져 있다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 유료 개인 키 기반 실제 클라우드 모델 추론 품질·과금, Kitty/Ghostty 실터미널 육안 프리뷰, Vercel OIDC 자동 인증은 직접 검증하지 않았다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## Security and privacy

- `ai login`은 `~/.config/ai-cli/auth.json`을 임시 파일 `wx` + `chmod(0o600)` + `fsync` + `rename`으로 원자적 저장하고 디렉터리를 `0o700`으로 조인다. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `ai mcp`는 `headers`·`baseUrl`·`teamIdOrSlug`·`scope`를 도구 스키마에서 제외하고 `extraArgs` 주입도 차단해 서버의 `AI_GATEWAY_API_KEY` 탈취를 막는다(로컬 JSON-RPC 실증). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- `ai models`를 제외한 모든 요청은 입력 데이터를 Vercel AI Gateway와 업스트림 프로바이더로 전송하며, `ai video start -o operation.json`의 `providerMetadata`에는 웹훅 서명 비밀값이 포함될 수 있어 비공개 보관이 필요하다. [[cautions-low-2]] 496·497번. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## Use cases

- Claude Code·Codex 등 코딩 에이전트에 `ai mcp --profile all`을 MCP 서버로 붙여 이미지·영상·음성 생성과 `decide` 확률 분기를 도구로 위임(로컬 Mock MCP 실증). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- 셸·CI 파이프라인에서 `ai decide ... | jq -e`로 티켓·PR 분류를 자동화하거나 `ai image | ai video`로 멀티모달 파이프를 구성(로컬 Mock Gateway 실증). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
- API 키 없이 `ai models`로 482개 모델의 가격과 프로바이더별 실시간 지연·TPS·가동률을 비교 조회(라이브 실증). [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]

## Related

- [[mcp]], [[agent-skills]], [[vercel-agent-skills]]. [source: 2026-12-06-vercel-ai-cli | as-of: 2026-12-06]
