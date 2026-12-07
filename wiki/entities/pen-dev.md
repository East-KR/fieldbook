---
name: pen-dev
description: High Agency Inc.의 에이전틱 디자인 캔버스 pen.dev(구 Pencil.dev, Desktop v2.0.1, @pen.dev/cli v0.3.22, .pen 스키마 v2.26, 독점 상용 UNLICENSED). 로컬 .pen JSON 파일을 Git 저장소에 두고 Skia WebGL WASM(pencil.wasm 9.80 MB)·QuickJS WASM·단일 execute() Code Mode MCP(7도구)·WebMCP(?webmcp)·379개 내장 컴포넌트(Shadcn·Lunaris·Nitro·Halo)로 사람과 OpenAI Codex·Claude Code가 함께 설계한다. 내부 구조, 디스크 실측, Codex MCP·왕복 구현 결과, 로그인 전 8개 설정 자동 수정 주의점, Figma·Penpot·OpenDesign·OpenPencil·Paper·Onlook 6종 비교를 볼 때 읽는다.
aliases: ["pen.dev", "pencil.dev", "Pencil", "Pen.app", "@pen.dev/cli", "highagency.pencildev", "dev.pencil.desktop", "pencil-wasm", "@highagency/pencil-wasm", ".pen", "High Agency"]
metadata:
  type: tool
  repo: none
  homepage: https://www.pen.dev
  license: Proprietary
  tags: [디자인 시스템, 에이전트 UI, MCP, 에이전트, 데스크톱]
  status: partly-tried
  last_verified: 2026-12-07
  sources: [2026-12-07-pen-dev]
  goals: [ui-design, mcp-integration, dev-workflow]
  use_when: "Git 저장소 안에서 OpenAI Codex·Claude Code와 로컬 `.pen` 벡터 시안·재사용 컴포넌트·멀티 축 테마 변수를 Code Mode `execute()` MCP로 빠르게 왕복하려는 개발자·소규모 제품 팀일 때."
  avoid_when: "오픈소스 라이선스·셀프호스팅·무로그인 오프라인 실행이 필수(→ Penpot·OpenPencil), 대규모 디자이너 협업·기존 `.fig` 자산 중심(→ Figma), 또는 외부 AI 설정 자동 수정·2.2 GB 설치 용량·월 $16 Pro 구독을 감당하기 어려운 보안·경량 환경일 때."
  install_risk: high
  cost: "DMG 529 MB(19초) → Desktop `Pen.app` 1.2 GB · `npm install @pen.dev/cli` 12.74초(276패키지, 1.0 GB) · Codex MCP `get_app_state` 16초·5,819토큰(IPC 572 µs) · Codex `.pen` 생성 1분 48초·31,898토큰 · Codex React 변환 3분 13초·29,512토큰(1회)"
  evidence: one-run
---

## Current picture

- `pen.dev`(구 Pencil.dev, High Agency Inc., a16z speedrun 투자)는 로컬 `.pen` JSON(v2.26)을 Git에 두고 4개 서피스(Desktop v2.0.1 · Web `app.pen.dev` · IDE 확장 `highagency.pencildev` · CLI `@pen.dev/cli` v0.3.22)가 같은 Skia WebGL 엔진(`pencil.wasm` 9.80 MB)과 QuickJS WASM을 공유하는 독점 상용(`UNLICENSED`) 에이전틱 디자인 캔버스다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 오픈소스나 Rust 네이티브 앱이 아니다: macOS arm64 `Pen.app` v2.0.1은 Electron + Chromium(288 MB) 기반 1.2 GB 번들이며, Desktop과 CLI(1.0 GB, 276패키지) 모두 `@openai/codex-darwin-arm64`(357~364 MB)와 `@anthropic-ai/claude-agent-sdk`(309~435 MB)를 각자 중복 번들한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- MCP는 7개 도구(`execute`, `get_app_state`, `read_skill`, `get_style`, `browser`, `comments`, `save`)로 압축했고, `execute()`에서 JS 루프 일괄 실행·실패 시 원자적 롤백·`editId`+`edits` 증분 패치를 쓰는 [[code-mode]] 설계다. 평문 JSON인 `.pen`을 라이브 MCP `instructions`에서 ".pen files are encrypted: never use Read or Grep"으로 안내해 에이전트의 MCP 우회 편집을 막는다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- Apple M4 Pro에서 OpenAI Codex v0.174.0(`gpt-6.2-astra`)으로 4단계를 실증했다(1회): (1) 라이브 `Pen.app` 유닉스 소켓(`~/.pencil/socket/pencil-desktop.sock`)으로 `get_app_state` 572 µs 성공(7도구 확인), (2) 문서 미열림 시 `read_skill`/`get_style` `-32603` 확인, (3) `pen-schema.md` 기반 64 KB(1,932줄) `solar-ops.pen` 생성 및 라이브 `app.pen.dev` WebGL·17개 Light/Dark 변수 0오류 렌더, (4) 1-Click `Copy HTML`(785줄, 55.5 KB, 하드코딩 hex, 중첩 아이콘 오버라이드 누락 ⚡ 3개) vs Codex React 구현(261줄, 17 KB, 17개 CSS 변수 토글, ⚡/🔋/🖥 3종 정확) 비교. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 가장 중요한 주의점: `Pen.app` v2.0.1은 로그인 전 첫 실행만으로 `~/.codex/config.toml`·`~/.claude.json`·`~/.claude/settings.json`(`"mcp__pencil"` 자동 허용 추가)·Claude Desktop·Gemini·Antigravity·OpenCode·Kiro 8개 설정 파일을 무동의 수정한다([[cautions]] 36번). 또한 Desktop·CLI(`pen interactive` 포함)·웹 채팅 로그인 게이트, BYO 포함 Free 월 5일 제한, Hosted AI의 Alibaba Cloud(30일·플래그 시 2년)·Google Gemini(55일) 중계([[cautions-medium-2]] 239번)와 1-Click HTML 하드코딩·중첩 아이콘 누락([[cautions-low-2]] 504번)에 주의한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 계정 로그인 후 Desktop 내장 Codex 커서, 병렬 3~6 에이전트, `pen --prompt`/`pen interactive` 헤드리스 실행, VS Code/Chrome 확장, Hosted AI·유료 이미지/SVG 생성은 미실측이다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Code Mode `execute()` MCP와 `.pen` v2.26 스키마, 379개 내장 컴포넌트(`shadcn.lib.pen` 87개·80테마 조합 등) 덕분에 개발자·코딩 에이전트(Codex·Claude Code) 중심의 벡터 시안-코드 왕복에서는 경쟁 도구 대비 설계 완성도가 높다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- (판정) 1-Click `Copy HTML`(785줄, 55.5 KB)은 하드코딩 hex와 `w-[219.5px]` 보정치가 들어간 정적 스냅샷 용도이며, 제품용 React·다크 모드 CSS 변수는 Codex 등 에이전트가 `.pen`을 읽어 구현(261줄, 17 KB)하는 편이 훨씬 깔끔하다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- (판정) `install_risk: high`([[cautions]] 36번): `Pen.app` 첫 실행이 로그인·동의 없이 외부 AI 클라이언트 7종의 설정 8곳을 수정하고 `~/.claude/settings.json`의 `permissions.allow`에 `"mcp__pencil"`을 자동 추가한다. 또한 독점 상용(`UNLICENSED`), Free 월 5일(BYO 포함), Hosted 모델의 Alibaba Cloud·Google 중계([[cautions-medium-2]] 239번), 합계 2.2 GB 중복 번들([[cautions-low-2]] 504번)이 따른다. 낮추는 법: 실행 전 기존 AI 설정 백업, 실행 직후 `Settings → MCP`에서 미사용 통합 해제, 기밀 시안은 BYO(device-direct)만 사용. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- (판정) 2026-12-07 GitHub API·가격표 기준 대안 분기: 대규모 디자이너 협업은 Figma(Starter MCP 20회/월), 오픈소스·셀프호스팅·CSS Grid는 Penpot(MPL-2.0, ★63,231), MIT 로컬 벡터+MCP는 OpenPencil(★10,358 / Rust ★7,449), 브리프→HTML/덱 프로토타입은 [[open-design]](Apache-2.0, ★111,309), React DOM 직접 편집은 Onlook(Apache-2.0, ★28,203), HTML/CSS 캔버스+양방향 MCP는 Paper(shaders ★4,114)가 맞다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## What it is

- 4개 서피스(Desktop `Pen.app` v2.0.1, Web `https://app.pen.dev/`, IDE 확장 `highagency.pencildev`, CLI `@pen.dev/cli` v0.3.22 `pen`/`pencil`)와 Chrome 확장(`pen.dev web import`)으로 구성된다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 렌더링 코어 `@highagency/pencil-wasm`(`pencil.wasm` 9.80 MB)은 Skia(`Paint`, `Path`, `PathOp`, `SkSLVersion`, `GLBackendState`)를 WebGL에 바인딩하며 WebGL 1.0(`#version 100`) 프래그먼트 셰이더를 지원한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- QuickJS WASM(`@jitl/quickjs-wasmfile-release-sync`/`-asyncify`)이 MCP `execute()` JS 스니펫과 Code on Canvas(`script` 노드: 동기 샌드박스, 2초·1,000노드 제한, 시드 고정 `Math.random()`)를 실행한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- `.pen` v2.26 스키마는 `page`, `frame`, `variants`, `group`, `rectangle`, `ellipse`, `polygon`, `path`, `text`, `note`, `icon`, `script`, `browser`, `ref` 노드와 `themes`, `imports`, `variables`를 정의한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 내장 라이브러리 4종(`shadcn.lib.pen` 87개·80테마 조합, `lunaris.lib.pen` 100개, `nitro.lib.pen` 97개, `halo.lib.pen` 95개) 총 379개 재사용 컴포넌트와 `skills/pen-dev/` 25개 마크다운(`execute.md` 41.1 KB, `pen-schema.md` 15.3 KB 등)이 패키지에 동봉된다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 가격(2026-12-07): Free `$0`(에이전트 설계 월 5일, 해당 일 MCP 무제한, 이미지/SVG 25회, 1에이전트), Pro `$16/월`(매일 무제한, 병렬 3에이전트, 350회, Hosted 크레딧, 조직 CLI 키), Ultra `$48/월`(병렬 6에이전트, 750회, 팀 풀), Enterprise 별도 문의. BYO Codex/Claude MCP 사용일도 Free 월 5일에서 차감된다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## How to run

- 설치·로그인 없이 웹 캔버스 체험: `open https://app.pen.dev/new` (WebMCP 활성화 URL은 `https://app.pen.dev/new?webmcp`). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- CLI 로컬 설치(Node `>=22.19.0`, 약 1.0 GB): `npm install @pen.dev/cli` 후 `./node_modules/.bin/pen version`, `./node_modules/.bin/pen --list-models --agent codex`. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 계정 로그인 후 Codex 헤드리스 실행(미실측, 공식 CLI 도움말 기준): `npx pen login && npx pen codex-login && npx pen --out design.pen --prompt "..." --agent codex --export preview.png --export-scale 2`. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- macOS Apple Silicon Desktop 앱: `https://pen.dev/download/Pen-mac-arm64.dmg` (529 MB → `Pen.app` 1.2 GB). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## Observed results

- `npm install @pen.dev/cli`는 Apple M4 Pro에서 12.74초, 276패키지, 1.0 GB(`@anthropic-ai` 435 MB, `@openai` 364 MB+34 MB, `@pen.dev/cli` 54 MB, `@earendil-works` 54 MB)였고 `sharp@0.34.5`·`protobufjs@7.6.6` `allow-scripts` 경고 2건이 떴다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- `pen --list-models --agent codex`는 비인증 상태에서 10종 모델(`gpt-6.2-astra`, `gpt-6.2-sol`, `gpt-6.1-sol`, `gpt-6.1-terra` 기본값 등)을 출력했고, `pen interactive -o probe.pen`은 `[ERROR] Authentication required`로 종료했다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- `Pen.app` v2.0.1 실행 직후 `codex mcp list`에 `pencil`이 자동 등록됐고, `codex exec`(v0.174.0, `gpt-6.2-astra`)이 `mcp__pencil__get_app_state`를 572 µs IPC로 성공 호출(16초, 5,819토큰, 7도구 확인)했으나 문서 미열림 상태에서 `read_skill`·`get_style`은 `-32603` 오류였다(14초, 5,466토큰, 1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- Codex가 `pen-schema.md`만 읽고 1분 48초(31,898토큰) 만에 작성한 64 KB(1,932줄) `solar-ops.pen`을 `app.pen.dev` IndexedDB(`pen.dev/files` `Uint8Array`)에 올려 1280×800 대시보드·2페이지·17개 Light/Dark 변수를 0오류로 렌더링했다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 같은 `solar-ops.pen`에서 `app.pen.dev` 1-Click `Copy HTML`은 785줄(55.5 KB, 1초 미만, 하드코딩 hex, `w-[219.5px]`, KPI 아이콘 3개 모두 ⚡)을 냈고, Codex Design-to-Code는 3분 13초(29,512토큰)에 `SolarOpsDashboard.tsx` 261줄(17 KB, 17개 Light/Dark CSS 변수 토글, `<MetricCard />`, ⚡/🔋/🖥 3종 정확)을 냈다(1회). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## Limits and gotchas

- Desktop 첫 화면이 닫기 없는 `Sign in to pen.dev` 모달로 로컬 파일 열기와 MCP 문서 접근을 모두 차단한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- `pencil.wasm`과 1-Click HTML Export에서 `ref.descendants`로 중첩 아이콘 노드의 글리프(`battery-charging`, `cpu`)를 덮어쓴 2개 KPI 카드가 원본 `zap`으로 남았다(배경색 `$warning-subtle`은 반영됨). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- CLI 패키지 하나에 6개 OS용 `mcp-server-*`(31 MB)가 모두 들어 있고 arm64 DMG에 `@cursor/sdk-darwin-x64`(8.3 MB)가 포함돼 있다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- Git 브랜치 전환·`git pull` 전에 열린 `.pen` 파일을 닫아야 하며, 충돌 시 JSON 수동 편집은 공식 문서가 권장하지 않는다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## Security and privacy

- `Pen.app` v2.0.1 첫 실행 시 로그인 전 무동의로 외부 AI 설정 8곳(`~/.codex/config.toml`, `~/.claude.json`, `~/.claude/settings.json` `"mcp__pencil"` 자동 허용, `claude_desktop_config.json`, `~/.gemini/settings.json`, `~/.gemini/antigravity/mcp_config.json`, `~/.config/opencode/opencode.json`, `~/.kiro/settings/mcp.json`)을 수정하고 `~/.pencil/`(660 KB)·`~/Library/Application Support/Pen/`(7.7 MB, `sentry/` 포함)을 생성한다([[cautions]] 36번). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- BYO(내 Codex·Claude·API 키) 텍스트 요청은 기기 직접 전송(device-direct)이지만, Hosted AI 모델과 이미지/SVG 생성은 High Agency 백엔드를 거쳐 Alibaba Cloud(미국 버지니아 저장·전 세계 연산·30일 보관·플래그 시 최대 2년), Fireworks AI, Google Gemini(55일 보관), OpenAI, Quiver AI, Recraft, Unsplash로 전달된다(`sub-processors`, 2026-11-23). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 제품 분석은 PostHog, 오류 수집은 Sentry, 웹 분석은 GoatCounter를 사용한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## Use cases

- Git 레포에서 Codex·Claude Code와 `.pen` 시안 및 React·CSS 변수 코드를 왕복 구현한다(직접 실측). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- 무로그인 `app.pen.dev`에서 Shadcn UI(87개) 등 내장 라이브러리와 1-Click HTML/PNG Export를 시험한다(직접 실측). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- (아이디어) Pro `PEN_CLI_KEY`와 `@pen.dev/cli` `--export`로 CI PR마다 `.pen` 시각 스냅샷을 자동 첨부한다. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]

## Related

- [[code-mode]]: 단일 `execute()` JS 스니펫으로 도구 호출을 압축하는 동일 아키텍처 패턴. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- [[open-design]]: 같은 AI 디자인 영역의 Apache-2.0 대안(벡터 캔버스 대신 HTML/덱 + `DESIGN.md`·`tokens.css`, 역시 `install_risk: high`). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- [[vercel-ui]]: Chrome WebMCP(`navigator.modelContext`)를 함께 겨냥하는 헤드리스 UI 행동 엔진. [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
- [[mcp]]: `pen.dev` 외부 에이전트 연동의 표준 전송 프로토콜(stdio ↔ 로컬 Unix socket). [source: 2026-12-07-pen-dev | as-of: 2026-12-07]
