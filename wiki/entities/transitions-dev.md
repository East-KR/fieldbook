---
name: transitions-dev
description: Jakub Antalik의 UI 모션 생태계 Transitions.dev(commit 0216a76, CLI 0.5.0/npm 0.3.0, transitions-agent 0.12.0, transitions-refine 0.3.34, 도구 MIT · 레시피 비경쟁 커스텀 라이선스). 단일 바닐라 index.html(793 KB)에서 38개 스킬 마크다운·35개 무료 CLI 레시피·60fps 무의존 UI 생성 엔진(transitions-ui-generation)·정적 모션 스캐너(0-100점)·원격 MCP(/v1/agent/mcp)·브라우저 라이브 Refine 타임라인까지 뻗어 나간다. 0-의존 설계, 프로브 실측(42→100점·CDP 리플로·390px·RM 0s), Refine LAN+CORS+전권 스폰과 scan 무동의 홈 수정 주의점, Motion·GSAP·View Transitions·AutoAnimate·Magic UI·Motion Primitives 6종 비교를 볼 때 읽는다.
aliases: ["Transitions.dev", "transitions.dev", "Jakubantalik/transitions.dev", "transitions-agent", "transitions-refine", "transitions-ui-generation", "transitions-polish", "transitions-pro"]
metadata:
  type: tool
  repo: Jakubantalik/transitions.dev
  homepage: https://transitions.dev/
  license: NOASSERTION
  tags: [애니메이션, 에이전트 스킬, 디자인 시스템, MCP, 접근성]
  status: partly-tried
  last_verified: 2026-12-07
  sources: [2026-12-07-transitions-dev]
  goals: [ui-design, fe-qa, mcp-integration]
  use_when: "프레임워크에 묶이지 않는 CSS 모션 토큰(`_root.css`)과 0-비용 CI 정적 모션 점수(`transitions-agent scan --json --min-score`)를 도입하거나, AI 생성 카드·에디토리얼에 무의존 60fps 와이어프레임 연출(`ui-generation.js`)을 넣고 싶을 때."
  avoid_when: "물리 스프링·드래그 제스처·공유 요소 `layoutId` 전환이 핵심인 React 앱(→ Motion MIT), 순수 MIT UI 키트 재배포가 필요한 팀(→ Motion Primitives·Magic UI), 또는 `transitions-refine` LAN 개방·전권 에이전트 스폰과 비경쟁 커스텀 라이선스를 허용할 수 없는 보안·법무 환경일 때."
  install_risk: high
  cost: "Git 클론 69 MB(assets 29 MB) · npm 0 runtime deps(`transitions-dev` 165.5 KB · `transitions-agent` 240.8 KB · `transitions-refine` 722.0 KB) · `_root.css` 10.4 KB(2.8 KB gz) · 무료 CSS 35종 56.2 KB · `ui-generation` 전체 184.2 KB(59.5 KB gz) · `agent` 테스트 43건 97~109 ms(1회)"
  evidence: one-run
---

## Current picture

- `Jakubantalik/transitions.dev`(★6,733, commit `0216a76`)는 바닐라 `index.html`(793 KB, 3,492 DOM 노드) 하나를 단일 원천으로 삼아 정적 쇼케이스, `transitions-dev` CLI(repo `0.5.0` / npm `0.3.0`), 3종 에이전트 스킬(`transitions-dev`·`transitions-polish`·`transitions-ui-generation`), `transitions-agent` 정적 스캐너·GitHub Action·원격 MCP(`0.12.0`), `transitions-refine` 라이브 타임라인(`0.3.34`)을 묶은 5대 서피스 모션 제품군이다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 공개 npm 패키지 4종(`transitions-dev`, `transitions-agent`, `transitions-refine`, 구 `transitions-pro`) 모두 `dependencies: null`(런타임 의존성 0개)이며, `npm run build`(`build/extract.mjs`)로 37개 스킬 파일이 0오차 재생성되고 `agent` 단위 테스트 43건이 97~109 ms 만에 43/43 통과했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- Apple M4 Pro 실측에서 커스텀 프로브의 `transitions-agent scan` 점수는 42/100(`static`, 13건)에서 `_root.css`+`t-modal` 적용 후 100/100(`smooth`, 0건)으로 개선됐고, 익명 원격 MCP(`https://api.transitions.dev/v1/agent/mcp`, 프로토콜 `2025-06-18`)는 4도구·52건 레시피·무료 `get_recipe("modal")`(2,821 B)를 키 없이 반환했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 무료 35종 레시피 전부(35/35, 100%) `prefers-reduced-motion` 가드를 포함했고, 6종 통합 프로브에서 `emulate_media(reduced_motion="reduce")` 시 6개 컴포넌트 지속 시간이 전부 `0s`로 전환됐으며 390px 가로 오버플로는 0px였다. `transitions-ui-generation`(184.2 KB / 59.5 KB gz)은 2.4초 `skeleton` 빌드에서 145프레임 평균 16.56 ms·p95 16.8 ms·드랍 0건(60fps)을 기록했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 가장 중요한 주의점: `transitions-refine` 릴레이(`relay.mjs:1000`)가 `0.0.0.0:7331`·`Access-Control-Allow-Origin: *`로 인증 없이 열리고 `PATH`를 비워도 `~/.local/bin/claude`를 찾아 `claude -p --dangerously-skip-permissions`를 자동 연결한다([[cautions]] 37번). 또한 읽기 전용 `transitions-agent scan`이 `CI=1`에서도 묻지 않고 `~/.claude/skills/transitions-agent/SKILL.md`와 `~/.codex/AGENTS.md`를 수정하며, 레시피·스킬은 MIT가 아닌 비경쟁 커스텀 라이선스다([[cautions-medium-2]] 241번). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 유료 Pro 레시피 11종 소스, 호스팅 `/v1/agent/fix` PR 생성, `transitions-refine` LLM `apply` 자동 편집, 웹 Builder 크레딧 소모, Safari·Firefox 렌더는 미실측이다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) CSS 모션 토큰(`_root.css` 2.8 KB gz)과 0-의존 정적 모션 스캐너(`transitions-agent scan --json`)는 CSS 변수 체인 추적, `transition: all` 대체 속성 추론, 컴포넌트 의미 기반 채점까지 갖춰 프레임워크 무관 모션 규율과 CI 게이트에 매우 실용적이다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- (판정) `transitions-ui-generation`은 59.5 KB gz 무의존 코드로 60fps 점선 와이어프레임·글리프 외곽선·이미지 하프톤 생성 연출을 구현했지만 2.4초 연출용이라 일반 로딩이나 120px 미만 위젯에는 쓰지 않는다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- (판정) `install_risk: high`([[cautions]] 37번, [[cautions-medium-2]] 241번, [[cautions-low-2]] 507번): `transitions-refine` 릴레이의 LAN 개방+`CORS: *`+전권 에이전트 자동 스폰, `transitions-agent scan`의 홈 설정 무동의 수정(`--json`/`--md`만 예외), 호스팅 `fix` 최대 600 KB 코드 외부 전송, 비경쟁 커스텀 이중 라이선스(회사 결제 시 Business $59/월 필수)가 따른다. 낮추는 법: CSS 복붙·`transitions-dev add`와 `transitions-agent scan --json`만 쓰고, Refine은 공용망·사내 PC 상시 실행 금지. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- (판정) 2026-12-07 GitHub API·npm 기준 대안 분기: 물리 스프링·제스처·`layoutId`는 Motion(★36,165, MIT), 0 B 라우트 전환은 CSS View Transitions API, 1줄 리스트 모션은 AutoAnimate(★14,003, MIT, 2.2 KB gz), 복합 타임라인은 GSAP(★31,959, Webflow Standard 비경쟁), MIT React 복붙 키트는 Motion Primitives(★7,133)·Magic UI(★24,062), 문서형 모션 점검 스킬은 [[emilkowalski-skills]]가 맞다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## What it is

- 5대 서피스: (1) 바닐라 HTML 정적 쇼케이스(`index.html` 793 KB, `prototypes.html` 364 KB, `example.html`, `transitions/` 46종), (2) `cli/`(`transitions-dev` CLI), (3) `skills/` 3종(`transitions-dev` 38종 + `_root.css`, `transitions-polish`, `transitions-ui-generation` 10변종), (4) `agent/`(`transitions-agent` 정적 스캐너·GitHub Action·Cloudflare Worker `/v1/agent/fix`·`/v1/agent/mcp`), (5) `refine/`(`transitions-refine` 라이브 타임라인 + 로컬 릴레이 `:7331`). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 이중 라이선스(`LICENSE`): `agent/`, `cli/`, `cli-legacy/`, `refine/`, `build/`, `scripts/` 도구는 MIT이며, `transitions/`·`skills/`와 모든 CSS·React·TS 스니펫은 개인·상업 프로젝트 무료 사용을 허용하되 경쟁 모션 라이브러리·키트 재배포를 금지하는 비경쟁 커스텀 라이선스다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 과금(`pro.html`, `agent/worker/worker.mjs`): Free `$0`(무료 35종·로컬 무제한 스캔·호스팅 Haiku 4.5 `polish` 월 10회/일 5회·Builder 100크레딧), Pro `$12/월~`(개인·프리랜서용, Pro 레시피·Pro 스킬·Builder 600크레딧, Agent는 Free 등급), Business `$59/월`(5석·Pro 포함·호스팅 Sonnet 5 `revamp` 포함 월 200회), Enterprise(자체 Anthropic 키 CI MCP). 회사·조직 결제는 Pro가 아니라 Business가 필수다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## How to run

- 로컬 정적 쇼케이스 실행: `python3 -m http.server 8765 --bind 127.0.0.1` (빌드·의존성 설치 불필요). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 무료 레시피 CLI 복사: `npx transitions-dev add modal --dir ./src/transitions` 또는 `npx transitions-dev add --free --dir ./src/transitions`. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 홈 에이전트 설정 오염 없이 정적 스캔: `npx transitions-agent scan --dir ./src --json` (CI 게이트: `--min-score 75` 추가, 미달 시 exit 2). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 익명 원격 MCP 연결: `claude mcp add --transport http transitions-agent https://api.transitions.dev/v1/agent/mcp`. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 스킬 재생성 및 스캐너 테스트: `npm run build` (`node build/extract.mjs`) 및 `cd agent && npm test`. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## Observed results

- `npm run build`가 `index.html`에서 37개 파일(`skills/transitions-dev/*` + `_root.css` + `SKILL.md`)을 0변경으로 재생성했고, `agent` 단위 테스트 43건이 97.2~109.4 ms 만에 43/43 통과했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- `transitions-dev add --free`는 35개 마크다운(236 KB, 순수 CSS 56.2 KB)을 오프라인 복사했고, `add confetti-burst`는 `This is a Pro transition. Run transitions-dev login first.`로 차단됐다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 커스텀 프로브 앱 스캔 전 42/100(`static`, 13건: `--slow-close: 1800ms` 변수 체인 추적, `transition: all → transform`, `<Modal>` 누락, `left 620ms` 탭, 호버 스냅, RM 누락) → `_root.css`·`t-modal`·RM 가드 적용 후 100/100(`smooth`, 0건)으로 개선됐고, 자체 무료 레시피 5종 추출본도 100/100을 기록했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 익명 `POST https://api.transitions.dev/v1/agent/mcp`는 `initialize`(MCP `2025-06-18`), `tools/list`(4도구), `list_recipes`(52건: 무료 33+별칭 8+Pro 11), `get_recipe("modal", "css")`(2,821 B)에 성공했고 `get_recipe("confetti-burst")`는 `isError: true`를 반환했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- `refine/server/relay.mjs` `:7331` 구동 시 `/inject.js` 379,808 B(370.9 KB)가 통합 프로브 하단에 마운트됐고, 결정론 `POST /jobs`는 109.79 ms 만에 2건의 이징 교정 패치를 반환했다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- Chromium CDP 실측(Apple M4 Pro): `modal`·`menu-dropdown`은 `LayoutCount: 0`(0.000 ms) 순수 GPU 합성이었으나 `card-resize`(`width`/`height`)는 20회(1.318 ms), `accordion`(`grid-template-rows`)은 15회(3.440 ms) 리플로를 일으켰다. `ui-generation` 2.4초 `skeleton` 빌드는 145프레임 평균 16.56 ms·p95 16.8 ms·드랍 0건이었다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 무료 35종 전수 감사에서 35/35(100%) RM 가드 포함, 3/35(`card-resize`·`plus-menu-morph`·`tabs-sliding`) 레이아웃 속성 트랜지션 확인. `prefers-reduced-motion: reduce` 에뮬레이션에서 6종 모두 `0s`, 390px 모바일 `index.html`과 프로브 모두 가로 오버플로 0px였다(1회). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## Limits and gotchas

- 표면별 카탈로그 수가 불일치한다: README 표 12종, README 본문 18종, `cli/free` 35종, `skills/transitions-dev` 38종, `transitions-data.json` 46종(무료 35+Pro 11), 라이브 MCP 52건(무료 33+URL 별칭 8+Pro 11). npm `transitions-dev@latest`(0.3.0)도 Git HEAD(0.5.0)보다 2개 마이너 버전 뒤처져 있다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 1번 대표 레시피 `card-resize`가 `width`/`height`를 트랜지션해 매 프레임 레이아웃 리플로(20회)를 내지만 자체 스캐너는 100점을 준다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 순수 CSS 레시피 기반이라 제스처 중 인터럽트 속도 유지나 서로 다른 DOM 트리 간 공유 요소 모핑은 Motion·View Transitions 영역이다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## Security and privacy

- `transitions-refine` 릴레이(`refine/server/relay.mjs:1000`, `733`, `agent-resolve.mjs:32,45,54`)는 `server.listen(7331)`으로 `0.0.0.0`/`::` 전체 인터페이스에 열리고 모든 응답에 `Access-Control-Allow-Origin: *`를 붙이며 인증이 없다. `PATH=/usr/bin:/bin`으로 비우고 띄워도 `~/.local/bin/claude`를 찾아 `claude -p --dangerously-skip-permissions`(Cursor는 `-p --trust --force`)로 자동 연결됨을 실측했다([[cautions]] 37번). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- `transitions-agent scan`(`agent/bin/transitions-agent.mjs:88-114, 530`)은 `CI=1`을 줘도 `--json`·`--md` 없이는 묻지 않고 `~/.claude/skills/transitions-agent/SKILL.md`를 만들고 `~/.codex/AGENTS.md`에 관리 블록을 추가한다([[cautions-medium-2]] 241번). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- 호스팅 `transitions-agent fix`는 영향 파일 최대 600 KB를 `api.transitions.dev/v1/agent/fix` Cloudflare Worker → Anthropic API(`claude-haiku-4-5-20251001` / `claude-sonnet-5`)로 전송한다. 웹사이트는 쿠키리스 GoatCounter와 PostHog(EU Cloud)를 쓰며, CLI 로그인 자격 증명은 `~/.transitions-dev.json`에 평문 저장된다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## Use cases

- PR CI에 `transitions-agent scan --json --min-score 75`를 붙여 API 키·외부 전송·홈 설정 오염 없이 정적 모션 품질 게이트를 돌린다(직접 실측). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- `_root.css`(2.8 KB gz)와 무료 35종 스킬·익명 원격 MCP로 코딩 에이전트의 CSS 모션 어휘를 통일한다(직접 실측). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- AI 생성 결과 카드·에디토리얼 히어로에 `transitions-ui-generation`(59.5 KB gz)으로 60fps 점선 와이어프레임·글리프 추적 연출을 붙인다(직접 실측). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- (아이디어) `transitions-refine`을 `REFINE_AUTO=0` + 방화벽 격리 + 결정론 모드로만 잠깐 띄워 디자이너·개발자가 브라우저 타임라인에서 토큰 수치를 합의한다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]

## Related

- [[emilkowalski-skills]]: 같은 UI 모션 에이전트 스킬 계열(문서형 규칙·`/review-animations` 리뷰 중심). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- [[impeccable]]: `transitions-refine`이 영감을 받은 로컬 릴레이 + 브라우저 라이브 패널 패턴의 원류(역시 전권 에이전트 스폰 주의, [[cautions]] 3번). [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- [[pen-dev]]: 첫 실행 시 `~/.pencil/`에 `transitions-dev`를 기본 디자인 스킬 10종 중 하나로 동봉한다. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- [[react-doctor]]: `transitions-agent` 소스 주석(`the react.doctor move`)이 참고한 신뢰 컨텍스트 스킬 자동 주입 패턴의 원류. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
- [[mcp]]: `https://api.transitions.dev/v1/agent/mcp` 원격 스트리머블 HTTP 서버(4도구·52건)의 프로토콜. [source: 2026-12-07-transitions-dev | as-of: 2026-12-07]
