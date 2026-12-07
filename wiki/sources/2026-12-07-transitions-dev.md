---
name: 2026-12-07-transitions-dev
description: "원문 글: Transitions.dev, CSS 모션 토큰·에이전트 스킬·스캐너·라이브 Refine을 한 묶음으로. 단순한 복붙 CSS 갤러리인 줄 알고 열어 본 Jakubantalik/transitions.dev를 Apple M4 Pro에서 직접 클론·실행·프로브 실측하고 메이저 웹 모션 대안 6종과 비교해 봤어요."
metadata:
  type: "article"
  title: "Transitions.dev, CSS 모션 토큰·에이전트 스킬·스캐너·라이브 Refine을 한 묶음으로"
  date: "2026-12-07"
  repo: "Jakubantalik/transitions.dev"
  tags: ["AI×FE", "애니메이션", "에이전트 스킬", "디자인 시스템", "MCP", "접근성"]
  reading_minutes: 19
  byline: "github.com/Jakubantalik/transitions.dev 읽는 데 19분 commit 0216a76 · CLI 0.5.0 · Agent 0.12.0 · Refine 0.3.34 · ★6,733"
  human_page: "../../site/2026-12-07-transitions-dev.html"
---

# Transitions.dev, CSS 모션 토큰·에이전트 스킬·스캐너·라이브 Refine을 한 묶음으로

단순한 복붙 CSS 갤러리인 줄 알고 열어 본 Jakubantalik/transitions.dev를 Apple M4 Pro에서 직접 클론·실행·프로브 실측하고 메이저 웹 모션 대안 6종과 비교해 봤어요.

## 요약

바닐라 `index.html`(793 KB) 하나에서 CSS 모션 토큰·3종 에이전트 스킬·60fps 무의존 UI 생성 엔진·CLI·정적 스캐너·원격 MCP·라이브 Refine 타임라인까지 뻗어 나가는 `Jakubantalik/transitions.dev`(★6,733 · commit `0216a76`)를 Apple M4 Pro에서 직접 설치·실행·통합 프로브 실측하고 메이저 대안 6종과 비교했어요.

**판정: CSS 모션 토큰과 정적 CI 스캔은 훌륭하지만 보안·설정 경계를 꼭 챙겨야 해요** 공개 npm 패키지 4종 모두 런타임 의존성이 0개이고 무료 레시피 35종은 100% `prefers-reduced-motion` 가드를 품었으며, 정적 스캐너는 예제 앱 점수를 42→100점으로 정확히 판정했어요. 반면 일반 `scan`이 묻지 않고 `~/.claude/skills`·`~/.codex/AGENTS.md`를 쓰고, `transitions-refine` 릴레이는 `0.0.0.0:7331`·`CORS: *`로 열린 채 전권 에이전트를 자동 연결하며, 레시피·스킬은 비경쟁 커스텀 라이선스예요.

### Transitions.dev가 단일 index.html에서 5대 서피스로 뻗어 나가는 흐름

1. **1. 단일 원천 index.html & \_root.css**: 바닐라 793 KB `index.html`에서 `build/extract.mjs`가 37개 스킬 파일과 7단계 시간·6종 이징 토큰을 추출해요.
2. **2. 무의존 CLI & 3종 에이전트 스킬**: `transitions-dev add --free`로 무료 35종(56.2 KB CSS)을 복사하고, `ui-generation`(59.5 KB gz)으로 AI 생성 연출을 그려요.
3. **3. 정적 스캐너(0–100점) & 원격 MCP**: `transitions-agent`가 CSS 변수 체인·`transition: all`·컴포넌트를 채점하고, 익명 MCP(`/v1/agent/mcp`)가 52건을 서빙해요.
4. **4. 라이브 브라우저 Refine 타임라인**: `transitions-refine`이 앱에 `/inject.js`(371 KB)를 꽂아 타임라인 드래그와 로컬 릴레이(`:7331`) 제안을 연결해요.

### 복붙 갤러리가 아니라 0-의존 5대 서피스 모션 생태계예요

저장소(69 MB)를 열어 보면 바닐라 HTML 쇼케이스, `transitions-dev` CLI(v0.5.0), 3종 에이전트 스킬(`transitions-dev`·`transitions-polish`·`transitions-ui-generation`), `transitions-agent` 스캐너·GitHub Action·Cloudflare Worker MCP(v0.12.0), `transitions-refine` 라이브 타임라인(v0.3.34)까지 다섯 축이 한곳에 들어 있어요.

공개 npm 패키지 4종 모두 `dependencies: null`이며 `npm run build`(`build/extract.mjs`)는 `index.html`에서 37개 스킬 파일을 오차 없이 동기화해요. 다만 README(12/18종)·CLI(35)·스킬(38)·데이터(46)·라이브 MCP(52) 수가 제각각이고 npm `transitions-dev`(0.3.0)는 Git(0.5.0)보다 뒤처져 있어요.

*[그림] 로컬 정적 서버로 띄운 transitions.dev 메인 히어로와 48+ 카드 라이브러리예요 (직접 실행).*

*[그림] 커밋 0216a76 소스 전수 분석으로 정리한 5대 서피스 구조와 무료/유료 경계예요 (실측 제작).*

### 공유 모션 토큰과 60fps 무의존 `transitions-ui-generation`

`_root.css`(10.4 KB / 2.8 KB gz)는 40ms~500ms 7단계 시간 토큰과 `cubic-bezier(0.22, 1, 0.36, 1)` 기본 곡선, 열기(250ms)보다 닫기(150ms)를 빠르게 두는 비대칭 원칙을 표준화해요.

`transitions-ui-generation`은 실제 DOM 박스·텍스트 줄·폰트 글리프 외곽선·사진 픽셀을 실시간 읽어 점선 와이어프레임과 하프톤으로 그리는 10종 변종 엔진이에요. JS+CSS 184.2 KB(59.5 KB gz) 무의존 코드로 2.4초 `skeleton` 빌드 동안 145프레임 평균 16.56 ms·p95 16.8 ms·드랍 0건(60fps)을 실측했어요.

*[그림] demo.html의 Skeleton + generation texts와 demo-transform.html 모핑 변종 실측 화면이에요 (직접 실행).*

*[그림] demo-text.html 폰트 글리프 외곽선 추적과 demo-editorial.html 사진 하프톤 생성 연출이에요 (직접 실행).*

### CLI·43개 단위 테스트·정적 스캐너(42→100점)·라이브 MCP 실측

`transitions-dev add --free`는 오프라인으로 35개 무료 레시피(236 KB, 56.2 KB CSS)를 복사했고 Pro는 디바이스 로그인으로 막혔어요. `agent` 단위 테스트 43건은 97~109 ms 만에 43/43 통과했어요.

어설픈 AI 모션 프로브는 `42 / 100 (static)`에 13건(CSS 변수 `--slow-close: 1800ms` 추적, `transition: all → transform` 추론, `<Modal>` 누락)이 잡혔고, `_root.css`와 `t-modal` 적용 후 `100 / 100 (smooth)`로 올라갔어요. 익명 원격 MCP(`/v1/agent/mcp`)도 키 없이 `tools/list`(4도구)·`get_recipe("modal")`(2,821 B)가 바로 응답했어요.

*[그림] npm run build, transitions-dev add --free, agent npm test(43/43 통과) 실제 출력이에요 (직접 실행).*

*[그림] 커스텀 프로브 스캔 전(42점)→후(100점) 변화와 익명 원격 MCP JSON-RPC 응답 실측이에요 (직접 실행).*

- 0 deps: 공개 npm 패키지 4종(`dev`·`agent`·`refine`·`pro`) 런타임 의존성
- 42 → 100 점: 커스텀 프로브 `transitions-agent scan` 전·후 모션 점수
- 35 / 35 100%: 무료 레시피 `prefers-reduced-motion` 가드 내장 비율
- 16.56 ms: `ui-generation` 2.4초 빌드 145프레임 평균 rAF (드랍 0건)

### 라이브 Refine 패널과 6종 통합 프로브 CDP·390px·접근성 실측

`refine/server/relay.mjs`를 `:7331`로 띄워 `/inject.js`(370.9 KB)를 주입하니 타임라인과 이징 편집 패널이 즉시 마운트됐고, 결정론 `POST /jobs`는 109.79 ms 만에 2건의 토큰 교정 패치를 돌려줬어요.

Chromium CDP에서 `modal`과 `menu-dropdown`은 `LayoutCount: 0` 순수 GPU 합성이었지만, `card-resize`(`width`/`height`)는 20회(1.318 ms), `accordion`(`grid-template-rows`)은 15회(3.440 ms) 리플로를 냈어요. 390px 오버플로는 0px였고 `prefers-reduced-motion: reduce`에서 6종 모두 `0s`로 내려갔어요.

*[그림] 통합 프로브 하단에 실시간 마운트된 transitions-refine 타임라인과 이징 편집 패널이에요 (직접 실행).*

*[그림] 390px 모바일(0px 오버플로)과 prefers-reduced-motion: reduce(6종 모두 0s) 실측 비교예요 (직접 실행).*

### 보안·설정 함정 3가지와 메이저 대안 6종 정면 비교

직접 재현한 위험이 두 가지예요. `transitions-refine`은 `0.0.0.0:7331`·`CORS: *`로 인증 없이 열리며 `PATH`를 비워도 `~/.local/bin/claude`를 찾아 `--dangerously-skip-permissions`로 자동 연결해요. 읽기 전용 `transitions-agent scan`도 `CI=1`에서 묻지 않고 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 수정해요(`--json`/`--md`만 예외).

2026-12-07 기준 CSS 토큰 규율·정적 스캔은 `Transitions.dev`, 물리 스프링·제스처는 `Motion`(★36,165 · MIT), 0 B 라우트 전환은 `CSS View Transitions API`, 1줄 리스트는 `AutoAnimate`(★14,003 · MIT), 복합 타임라인은 `GSAP`(★31,959), MIT React 복붙 키트는 `Motion Primitives`(★7,133)·`Magic UI`(★24,062)가 맞아요.

*[그림] 실행·소스 감사로 확인한 Refine LAN+CORS+전권 스폰, scan 홈 수정, 이중 라이선스 리스크예요 (실측 제작).*

*[그림] 2026-12-07 GitHub API·npm 실측 기반 Transitions.dev vs 메이저 대안 6종 비교 매트릭스예요 (실측 제작).*

### Apple M4 Pro · Chromium CDP 실측 요약

**좋았던 점**

- 4개 npm 패키지 전부 0-의존이며 `agent` 테스트 43/43이 100 ms 안팎에 통과해요.
- 무료 35/35(100%) RM 가드, 390px 오버플로 0px, `ui-generation` 60fps(드랍 0)를 확인했어요.
- CSS 변수 체인 추적·`transition: all` 속성 추론·익명 원격 MCP(4도구·52건)가 실용적이에요.

**아쉬운 점 · 미실측**

- Refine의 `0.0.0.0:7331`+`CORS: *`+전권 스폰과 `agent scan`의 홈 설정 무동의 수정은 위험해요.
- 표면별 레시피 수(12~52)·npm 버전(0.3.0 vs 0.5.0)이 어긋나고 `card-resize`는 20회 리플로를 내요.
- 유료 Pro 11종 소스, 호스팅 `/v1/agent/fix` PR, Refine LLM `apply`, Safari·Firefox는 미실측이에요.

### 누구에게 맞을까요

**이럴 때 좋아요**

- 프레임워크 무관 CSS 모션 토큰(`_root.css`)과 0-비용 정적 스캐너(`--json --min-score`)를 CI·에이전트에 붙일 팀
- AI 생성 결과물·데모에 무의존 60fps 점선 와이어프레임·글리프 추적 연출(`ui-generation.js`)을 넣을 때

**이럴 땐 글쎄요**

- 물리 스프링·드래그 제스처·`layoutId`가 핵심인 React 앱(→ Motion MIT)이나 순수 MIT UI 키트 재배포 팀
- 비경쟁 커스텀 라이선스나 로컬 릴레이·홈 설정 수정 리스크를 피해야 하는 엄격한 사내 환경

### 어디에 써먹을 수 있을까

- **PR CI에 API 키 없이 0.2초 정적 모션 점수 게이트를 걸 때** [해 봤어요]: `transitions-agent scan --json --min-score 75`로 42→100점 분별력과 13개 결함 탐지를 직접 검증했어요.
- **Claude Code·Codex에 일관된 CSS 모션 어휘를 심을 때** [해 봤어요]: `_root.css`(2.8 KB gz), 35종 무료 레시피, 익명 원격 MCP(`/v1/agent/mcp`), 6종 프로브 390px·RM `0s`를 검증했어요.
- **AI 생성 카드·에디토리얼에 '생성 중' 연출을 넣을 때** [해 봤어요]: `transitions-ui-generation`(59.5 KB gz)의 주요 변종과 145프레임 60fps(드랍 0)를 실측했어요.
- **브라우저 타임라인으로 모션 수치를 실시간 튜닝할 때** [일부만 해 봤어요]: Refine `/inject.js` 마운트와 결정론 제안(109.8 ms)만 검증했고 LLM `Accept` 자동 편집은 미실측이에요.

### 설치 전에 알아 둘 것

- [높음] `transitions-refine` 릴레이(`relay.mjs:1000`)는 `0.0.0.0:7331` + `CORS: *`로 인증 없이 열리며 `PATH`를 비워도 `~/.local/bin/claude`를 찾아 `--dangerously-skip-permissions`로 자동 연결해요. 공용망·사내 PC 상시 실행 금지, 필요 시 `REFINE_AUTO=0`·방화벽 차단 필수예요.
- [중간] 읽기 전용 `transitions-agent scan`이 `CI=1`에서도 묻지 않고 `~/.claude/skills/transitions-agent/SKILL.md`와 `~/.codex/AGENTS.md`를 수정해요. 항상 `--json`·`--md`를 붙이거나 임시 `HOME`으로 격리하세요.
- [중간] 도구는 MIT지만 `transitions/`·`skills/`는 비경쟁 커스텀 라이선스(모션 팩 재배포 금지, 회사 결제 시 Business $59/월 필수)예요. 호스팅 `fix`는 영향 파일 최대 600 KB를 Worker → Anthropic API로 전송해요.

### 바로 시작하려면

일반 `scan` 대신 `--json`/`--md`를 쓰면 `~/.claude`·`~/.codex` 자동 수정을 막을 수 있어요.

```
# 1. 무료 CSS 레시피만 프로젝트에 복사 (무계정·오프라인)
npx transitions-dev add modal --dir ./src/transitions

# 2. 홈 설정 오염 없이 정적 모션 점수만 안전하게 스캔
npx transitions-agent scan --dir ./src --json

# 3. 익명 원격 MCP 연결 (무료 레시피 41 엔트리 + 가이드)
claude mcp add --transport http transitions-agent https://api.transitions.dev/v1/agent/mcp
```

## 세 줄 요약

- **5대 서피스를 품은 0-의존 모션 생태계:** `Jakubantalik/transitions.dev`는 바닐라 `index.html`(793 KB)을 단일 원천으로 삼아 복붙 CSS 라이브러리, 3종 에이전트 스킬(60fps 무의존 UI 생성 연출 엔진 포함), CLI, 정적 모션 스캐너+원격 MCP, 브라우저 라이브 Refine 패널까지 모두 런타임 의존성 0개로 묶었어요.
- **실측에서 드러난 강점과 두 가지 보안·행동 함정:** 무료 레시피 35종은 100% `prefers-reduced-motion` 가드를 품었고 스캐너는 예제 앱 점수를 42→100점으로 깔끔하게 판정했지만, 일반 `transitions-agent scan`이 묻지 않고 `~/.claude/skills`와 `~/.codex/AGENTS.md`에 파일을 쓰고, `transitions-refine` 릴레이는 `0.0.0.0:7331`·`CORS: *`로 열린 채 `claude -p --dangerously-skip-permissions`를 자동 연결해요.
- **도입 기준과 대안 경계:** 프레임워크 무관 CSS 모션 토큰 규율과 CI 정적 모션 점수(`--json`)가 필요할 때 가장 빛나며, 도구(MIT)와 달리 레시피·스킬은 비경쟁 커스텀 라이선스라 물리 스프링·제스처는 Motion(MIT), 0 B 라우트 전환은 CSS View Transitions API, 순수 MIT React 복붙 키트는 Motion Primitives가 더 맞아요.

AI 코딩 에이전트에게 화면을 맡기면 레이아웃과 색감은 제법 그럴듯하게 뽑아 주지만, 막상 버튼을 누르고 모달을 여닫아 보면 티가 확 나요. 드롭다운이 `opacity` 없이 갑자기 튀어나오거나, 모든 요소에 `transition: all 0.3s ease`를 붙여 레이아웃이 덜컹거리거나, 닫힘 속도가 열림만큼 느려서 화면이 둔하게 느껴지거든요. 앞서 Fieldbook에서 다뤘던 [emilkowalski-skills](2026-12-04-emilkowalski-skills.html)가 모션 감각을 문서 규칙으로 정리했다면, [pen.dev](2026-12-07-pen-dev.html) 앱을 분해했을 때 `~/.pencil/` 기본 디자인 스킬 10종 중 하나로 조용히 딸려 들어와 있던 이름이 바로 `transitions-dev`였어요.

겉만 보면 Jakub Antalik이 만든 아담한 CSS 트랜지션 복붙 갤러리처럼 보여요. 하지만 GitHub 저장소(`Jakubantalik/transitions.dev`, ★6,733)를 직접 클론해 열어 보니 전혀 다른 풍경이 펼쳐졌어요. 빌드 도구도 프레임워크도 없는 793 KB짜리 `index.html` 하나를 중심에 두고, 그 안에서 38개 스킬 마크다운을 자동 추출하는 빌드 스크립트, 35개 무료 레시피를 내리는 CLI, 43개 단위 테스트를 품은 정적 모션 스캐너·GitHub Action·Cloudflare Worker 원격 MCP 서버, 브라우저 DOM에 실시간 타임라인을 꽂는 `transitions-refine` 릴레이, 그리고 184 KB 무의존 JavaScript로 "AI가 UI를 생성하는 순간"을 점선 와이어프레임과 하프톤으로 그려 내는 `transitions-ui-generation` 엔진까지 한 저장소에 다 들어 있었거든요.

이 글에서는 Apple M4 Pro(24 GB, macOS 27.2.1, Node 24.16.0) 환경에서 저장소 최신 커밋(`0216a76`)을 직접 클론해 다섯 서피스를 모두 돌려 보고, 6종 레시피를 한데 묶은 단독 통합 프로브로 Chromium CDP 레이아웃 리플로 횟수·rAF 프레임 지연·`prefers-reduced-motion`·모바일 390px 반응형·라이브 MCP·Refine 릴레이 보안 경계까지 숫자로 검증한 뒤 메이저 웹 모션 대안 6종과 나란히 비교해요.

## 단순 스니펫 갤러리가 아니라 5대 서피스 모션 제품군이에요

`transitions.dev` 저장소 전체 크기는 69 MB(그중 `assets/` 폰트·영상·썸네일이 29 MB)예요. 놀라운 점은 프론트엔드 프레임워크가 하나도 없다는 거예요. `index.html`(793 KB, 라이브 DOM 노드 3,492개), `library.html`(760 KB), `detail.html`(855 KB), `prototypes.html`(364 KB)까지 전부 바닐라 HTML·CSS·JS로 짜여 있고, 루트 `package.json`에도 `dependencies` 없이 `"build": "node build/extract.mjs"` 한 줄만 들어 있어요.

*[그림] 그림 1. 로컬 정적 서버(127.0.0.1:8765)로 띄운 transitions.dev 메인 화면(A)과 라이브러리 카드 그리드(B)예요. 히어로 입력창 자체가 ui-generation.js 점선 와이어프레임으로 그려져요 (직접 실행).*

이 저장소가 흥미로운 이유는 "사람이 웹에서 눌러 보는 데모"와 "코딩 에이전트가 읽는 스킬 문서"가 따로 놀지 않도록 `index.html`을 단일 원천(Single Source of Truth)으로 삼았다는 점이에요. `build/extract.mjs`가 `index.html` 안의 `PROTO_TEMPLATES`와 `:root { --pX-* }` 블록을 직접 파싱해 `skills/transitions-dev/` 아래 마크다운 35개+`_root.css`+`SKILL.md` 총 37개 파일을 한 번에 다시 뽑아내거든요. 덕분에 웹 쇼케이스에서 튜닝한 수치와 에이전트 스킬이 어긋나는 문제를 원천적으로 줄였어요.

*[그림] 그림 2. 커밋 0216a76 소스 전수 분석으로 정리한 5대 서피스 구조예요. 4개 공개 npm 패키지 모두 런타임 의존성이 0개이며, 로컬 무료 층과 api.transitions.dev 유료·클라우드 층이 뚜렷하게 갈려요 (실측 제작).*

저장소를 구성하는 다섯 축을 한눈에 정리하면 아래와 같아요.

| 서피스 | 경로 / 패키지 | 버전 (repo / npm) | 런타임 의존성 | 역할과 핵심 경계 |
| --- | --- | --- | --- | --- |
| **1. 정적 쇼케이스** | `index.html`, `prototypes.html`, `transitions/*` | 정적 사이트 | 0 (바닐라) | 46개 개별 데모 페이지, 카드별 Copy CSS, 라이브 튜닝 플레이그라운드 |
| **2. 레시피 CLI** | `cli/` → `transitions-dev` | `0.5.0` / `0.3.0` | 0 (165.5 KB) | 무료 35종 오프라인 복사, Pro 11종은 디바이스 로그인 후 API 다운로드 |
| **3. 에이전트 스킬** | `skills/` (3개 폴더, 1.4 MB) | git 추출본 | 0 (순수 JS/CSS) | `transitions-dev`(38), `transitions-polish`, `transitions-ui-generation`(10 변종) |
| **4. Motion Agent** | `agent/` → `transitions-agent` | `0.12.0` / `0.12.0` | 0 (240.8 KB) | 로컬 정적 스캔(0–100점)·GitHub Action + Cloudflare Worker 픽스·원격 MCP |
| **5. Live Refine** | `refine/` → `transitions-refine` | `0.3.34` / `0.3.34` | 0 (722.0 KB) | 실행 중인 앱 HTML에 `/inject.js`(371 KB) 타임라인 주입 + 로컬 릴레이 `:7331` |

여기서 눈여겨볼 공학적 선택은 **네 개 npm 패키지(`transitions-dev`, `transitions-agent`, `transitions-refine`, 구 `transitions-pro`) 전부 `dependencies: null`**이라는 점이에요. Node 18+ 내장 `fetch`, `node:http`, `node:test`만으로 모든 CLI·스캐너·릴레이 서버를 짰기 때문에 `npx` 실행 시 수백 개 트랜지티브 패키지를 내려받는 무거움이나 공급망 노출을 크게 줄였어요.

## 문서와 실물 사이의 괴리 — 레시피 개수, npm 버전, 이중 라이선스

코드를 꼼꼼히 대조해 보면 빠르게 진화한 인디 제품 특유의 "문서·표면 간 숫자 어긋남"이 그대로 드러나요. README 첫 표만 읽고 가면 12개짜리 작은 모음으로 오해하기 쉽고, 반대로 라이브 MCP만 보면 52개로 착각하기 쉬워요.

*[그림] 그림 3. 문서·저장소·npm·라이브 MCP를 직접 대조해 정리한 레시피 개수(12→52)와 패키지·번들 크기 실측이에요 (실측 제작).*

- **README.md 표 (12종) vs 본문 (18종):** 초기 12개만 표에 남아 있고 본문에는 `01-card-resize.md`~`18-texts-reveal.md` 18종이라 적혀 있어요. GitHub 저장소 설명은 "43+", 웹 히어로는 "48+"라 표시해요.
- **`cli/free/*.md` (35종) vs `skills/transitions-dev/` (38종):** 무료 CLI 번들은 35종(총 236 KB 마크다운, 순수 CSS 합계 56.2 KB)이에요. 스킬 폴더에는 `33-text-morph.md`, `34-text-swap-soft.md`, `35-donut-chart.md` 3종이 더 들어 있지만 `build/extract.mjs`가 이번에 재생성한 목록에는 35개 레시피+`_root.css`+`SKILL.md`=37개만 포함돼 있어요.
- **`scripts/transitions-data.json` & `transitions/` (46종):** 무료 35종(그중 React 인라인 스니펫 포함 30종) + Pro 11종(`confetti-burst`, `gooey-plus-menu`, `card-stack-hover`, `organic-shimmer`, `drag-drop-with-physics`, `image-open-tilt`, `spinner-to-check-morph`, `pro-gradient-text`, `delete-with-smoky-dissolve`, `image-generation-placeholder`, `get-pro-button`)이에요. 저장소에는 Pro 레시피의 실제 CSS·React 소스코드가 전혀 들어 있지 않아요(`pro: true` 항목은 `css: 0`, `react: 0`).
- **라이브 원격 MCP `list_recipes` (52건):** 익명으로 직접 호출해 보니 무료 41건 + Pro 11건 = 52건이 내려왔어요. 무료 41건을 뜯어보니 핵심 33종에 URL 별칭 8개(`modal-open-close`, `dropdown-menu-morph`, `tooltip-open-close`, `toast-open-close`, `3d-tilt`, `input-clear-with-dissolve`, `skeleton-loader-and-reveal`, `matrix-dot-loader`)가 함께 색인돼 있고, 최신 무료 2종(`to-do-reorder`, `magnetic-slider`)은 아직 Worker KV에 패킹되지 않은 상태였어요.
- **npm 배포 버전 지연:** 저장소 `cli/package.json`은 `0.5.0`인데, 2026-12-07 기준 npm 레지스트리 `transitions-dev@latest`는 아직 `0.3.0`(165.5 KB, 36파일)에 머물러 있어요.

### MIT 오픈소스가 아니에요 — 이중 라이선스와 과금 경계

GitHub API에서도 이 저장소의 라이선스는 `NOASSERTION (Other)`로 잡혀요. 루트 `LICENSE` 파일을 끝까지 읽어 보면 세 구역으로 나뉘는 이중(실질 삼중) 구조예요.

| 구역 | 대상 경로 | 라이선스 | 핵심 허용·제한 조건 |
| --- | --- | --- | --- |
| **도구 (Tooling)** | `agent/`, `cli/`, `cli-legacy/`, `refine/`, `build/`, `scripts/` | **MIT** | 자유로운 수정·재배포·상업적 이용 가능 |
| **트랜지션·스킬** | `transitions/`, `skills/`, 모든 CSS·React·TS 스니펫 | **비경쟁 커스텀** | 개인·상업 프로젝트 무제한 사용·수정·배포 허용. 단, **경쟁 트랜지션 라이브러리·모션 팩·애니메이션 키트로 재배포 금지** |
| **유료 플랜·브랜드** | Pro 11종·호스팅 픽스·웹사이트 디자인·로고 | **상용 구독 / All Rights Reserved** | **회사·조직 결제·비용 처리 시 개인 Pro($12/월) 불가, Business($59/월, 5석) 필수**. 템플릿·UI 키트 판매 시에도 유료 플랜 + 주석 유지 필요 |

과금표(`pro.html` 및 `agent/worker/worker.mjs` 소스 기준)도 꽤 입체적이에요. **Free($0)**는 무료 라이브러리·무료 스킬·무제한 로컬 스캔·월 10회(일 5회, 전역 월 2,000회 퓨즈) Haiku 4.5 기반 호스팅 `polish` 픽스·Builder 월 100크레딧을 줘요. **Pro($12/월~)**는 개인·프리랜서용으로 Pro 레시피(CSS/React/TS)·Pro 스킬·Builder 600크레딧을 열지만 호스팅 Motion Agent는 여전히 Free 등급(월 10회 `polish`)이에요. **Business($59/월, 5석 포함)**에 올라와야 Sonnet 5 기반 `revamp` 모드와 월 200회 호스팅 픽스·Pro 5석이 열리고, 자체 Anthropic 키로 GitHub Actions CI 자동 픽스(`transitions-fix-own-claude.yml`)를 돌리는 것은 별도 **Enterprise** 라이선스 범위로 묶어 뒀어요.

## 직접 써 봤어요 — 쇼케이스부터 프로브 실측·라이브 Refine까지

이제 문서에서 벗어나 Apple M4 Pro에서 다섯 서피스를 하나씩 실행해 본 기록이에요. 먼저 정적 쇼케이스와 튜닝 플레이그라운드, 그리고 에이전트 적용 전·후 비교 데모부터 띄워 봤어요.

### 1단계. 로컬 쇼케이스·플레이그라운드·AI 출력 비교

```
python3 -m http.server 8765 --bind 127.0.0.1
```

의존성 설치 없이 1초도 안 돼 `index.html`, `prototypes.html`, `example.html`이 그대로 열렸어요. 재미있는 작은 발견도 하나 있었는데, `index.html`을 `127.0.0.1`에서 열면 제작자용 `Border beam · dev` 디버그 패널이 화면 오른쪽에 자동으로 떠서 로컬 튜닝 슬라이더를 보여 줘요(실제 배포 도메인에서는 숨겨져 있어요).

*[그림] 그림 4. prototypes.html 플레이그라운드예요. 카드 리사이즈·숫자 팝인·배지 등의 duration, stagger, blur, cubic-bezier를 실시간으로 바꾸며 Export로 스니펫을 뽑을 수 있어요 (직접 실행).*

이 프로젝트가 일관된 손맛을 내는 핵심은 `skills/transitions-dev/_root.css`(원본 10.4 KB, gzip 2.8 KB)에 정의된 **공유 모션 토큰 스케일**이에요. 시간을 아무 숫자나 적지 않고 7단계(`--duration-stagger: 40ms`, `micro: 80ms`, `quick: 150ms`, `fast: 250ms`, `medium: 350ms`, `slow: 400ms`, `very-slow: 500ms`)로 자르고, 기본 가속 곡선으로 `--ease-smooth-out: cubic-bezier(0.22, 1, 0.36, 1)`를 깔아요. 특히 **열림보다 닫힘을 더 빠르게(예: 모달·드롭다운 열기 250ms / 닫기 150ms)**, 시작 스케일은 과장하지 않고 `0.96~0.99` 사이에서 절제하는 원칙이 모든 레시피와 스캐너 규칙을 관통해요.

*[그림] 그림 5. example.html의 나란히 비교 데모예요. 같은 공유 모달과 권한 드롭다운이라도 좌측(일반 AI 출력)과 우측(Transitions.dev 스킬 적용)은 열림 원점(transform-origin), 스케일, 닫힘 속도에서 체감 차이가 분명해요 (직접 실행).*

### 2단계. 무의존 "AI UI 생성 연출" 엔진(`transitions-ui-generation`) 실측

저장소를 뜯다가 가장 감탄한 파트는 `skills/transitions-ui-generation/`이에요. 에이전트가 카드를 새로 만들거나 헤드라인·사진을 생성할 때, 가짜 스켈레톤 박스를 대충 덮는 게 아니라 **실제 DOM 요소의 박스·텍스트 줄·SVG 아이콘·폰트 글리프 외곽선·이미지 픽셀 밝기를 실시간으로 읽어 점선 와이어프레임·코너 핸들·좌표 조준선(reticle)·하프톤 도트 매트릭스로 먼저 그린 뒤 진짜 UI를 스캔라인으로 드러내는** 엔진이에요.

*[그림] 그림 6. demo.html의 Skeleton + generation texts(A: 좌측 에이전트 파트 로그, 중앙 점선 와이어프레임+좌표 조준선, 우측 실시간 모션 CSS 스트리밍)와 demo-transform.html의 transform 모핑 변종(B)을 애니메이션 도중 캡처한 화면이에요 (직접 실행).*

*[그림] 그림 7. demo-text.html의 실제 폰트 글리프 외곽선 점선 추적(A)과 demo-editorial.html의 auto 변종(B: 헤드라인·본문·사진 하프톤 도트 동시 연출)이에요 (직접 실행).*

이 엔진이 놀라운 이유는 **외부 패키지 의존성이 전혀 없는 순수 ESM + CSS**라는 점이에요. 실제 파일 크기와 Chromium 프레임 성능을 재 봤어요.

- **번들 크기 실측:** 컴포넌트용 `ui-generation.js`(1,454줄) **119.2 KB 원본 / 36.8 KB gzip** + `ui-generation.css` 6.9 KB(2.1 KB gzip). 헤드라인·이미지용 `text-image-generation.js`(788줄) **54.4 KB 원본 / 19.2 KB gzip** + CSS 3.7 KB(1.4 KB gzip). 전체 합계는 **184.2 KB 원본 / 59.5 KB gzip**이에요.
- **런타임 60fps 실측:** `demo.html`의 기본 2,400ms `skeleton` 빌드 동안 Chromium `requestAnimationFrame` 간격을 전수 측정했더니 **총 145프레임, 평균 16.56 ms, p95 16.8 ms, 최대 16.8 ms, 22 ms 초과 드랍 프레임 0건**으로 흔들림 없는 60fps를 유지했어요.
- **적용 경계:** `SKILL.md` 스스로도 경고하듯, 이 효과는 2.4초가 걸리고 59.5 KB gzip JS를 추가하므로 모든 로딩 스피너나 120px 미만의 작은 버튼·매 라우트 전환에 붙이면 오히려 UX를 망쳐요. AI가 생성한 결과 카드·에디토리얼 히어로·제품 런칭 데모처럼 "방금 만들어졌다"는 순간을 강조할 때만 제한적으로 써야 어울려요.

### 3단계. 빌드 추출기·CLI·43개 단위 테스트·정적 스캐너·라이브 MCP 실측

이번에는 터미널 도구 세 가지(`build/extract.mjs`, `transitions-dev` CLI, `transitions-agent` 스캐너·테스트)와 원격 MCP 서버를 차례로 실행해 봤어요.

```
npm run build
node cli/bin/transitions-dev.mjs add modal --dir /tmp/probe-one
node cli/bin/transitions-dev.mjs add --free --dir /tmp/probe-all
node cli/bin/transitions-dev.mjs add confetti-burst --dir /tmp/probe-pro
cd agent && npm test
```

*[그림] 그림 8. Apple M4 Pro에서 npm run build(37개 스킬 파일 재생성), transitions-dev 무료 35종 설치 및 Pro 게이트 확인, agent 단위 테스트 43/43 통과(97.2 ms)까지 실행한 실제 출력이에요 (직접 실행).*

결과가 군더더기 없이 깔끔했어요. `npm run build`는 `index.html`에서 37개 파일을 오차 없이 다시 써냈고(`git status` 0변경), `transitions-dev add --free`는 계정이나 네트워크 없이 35개 마크다운(236 KB)을 즉시 복사했어요. Pro 레시피 `confetti-burst`는 예상대로 `This is a Pro transition. Run transitions-dev login first.`로 차단됐고, `agent`의 43개 단위 테스트(`node --test`)는 외부 테스트 러너 없이 **97~109 ms 만에 43/43 전부 통과**했어요.

다음으로 흔히 AI가 처음 짜는 "어설픈 모션 앱"(`probe/before`: `:root { --slow-close: 1800ms }`, `transition: all 0.45s ease`, 트랜지션 없는 `<Modal>`, 호버 스냅 버튼, `1.4s linear` 토스트, `left 620ms` 탭, `prefers-reduced-motion` 누락)을 만들고 `transitions-agent scan`을 돌린 뒤, `_root.css` 토큰과 `t-modal` 레시피·RM 가드로 고친 `probe/after`를 다시 재 봤어요. 그리고 `https://api.transitions.dev/v1/agent/mcp` 원격 MCP 서버도 인증 키 없이 직접 두드려 봤어요.

*[그림] 그림 9. 커스텀 프로브 앱의 transitions-agent scan 전(42/100 static, 13건 지적) → 후(100/100 smooth, 0건) 실측과, 라이브 원격 MCP 서버(/v1/agent/mcp) 익명 JSON-RPC 호출 결과예요 (직접 실행).*

스캐너의 정적 분석 품질은 기대 이상이었어요. 단순 정규식 린터처럼 보이지만 실제로는 세 가지 똑똑한 처리를 해요.

1. **CSS 변수 체인 추적(최대 깊이 8):** `.dropdown-menu`가 참조한 `var(--slow-close)`를 프로젝트 전역에서 추적해 정의 줄(`styles.css:1`)의 `1800ms`까지 정확히 잡아냈어요.
2. **`transition: all` 대체 속성 추론:** `.card`와 `.card:hover` 사이에 실제로 바뀌는 속성(`transform`)만 계산해 `Replace it with ... transform`이라고 콕 집어 줘요.
3. **컴포넌트 의미 기반 판정:** React JSX·Tailwind·Framer Motion·CSS 클래스에서 모달·토스트·탭·드롭다운·아코디언을 인식해 "토스트에 닫힘 애니메이션 없음", "탭이 레이아웃 속성 `left`를 애니메이션함" 같은 구조적 결함(`recipe-mismatch`)과 토큰 이탈(`off-scale`)을 갈라 채점해요.

반면 원격 MCP 서버(`https://api.transitions.dev/v1/agent/mcp`, 프로토콜 `2025-06-18`)는 인증 헤더 없이도 `initialize`, `tools/list`(4도구: `scan_instructions`, `fix_guidance`, `list_recipes`, `get_recipe`), `list_recipes`(52건), 그리고 무료 `get_recipe("modal", "css")`(2,821 B)까지 200 OK로 바로 응답했어요. Pro 슬러그 `confetti-burst`만 `isError: true`와 함께 Bearer 라이선스 키를 요구했고요.

### 4단계. `transitions-refine` 로컬 릴레이 & 라이브 타임라인 패널 실전 구동

`transitions-refine`(v0.3.34)은 [impeccable.style](2026-12-01-impeccable.html)의 라이브 모드 패턴에서 영감을 받아, 별도 설치 없이 실행 중인 웹 페이지에 도킹형 타임라인과 우측 Refine 제안 패널을 얹는 도구예요. 실제로 `refine/server/relay.mjs`를 포트 `7331`로 띄우고, 우리가 만든 통합 프로브 HTML에 `<script type="module" src="http://127.0.0.1:7331/inject.js">`를 넣어 Chromium에서 열어 봤어요.

*[그림] 그림 10. 로컬 릴레이(:7331)가 서빙한 /inject.js(370.9 KB)가 통합 프로브 페이지 하단에 실시간 마운트된 모습이에요. 선택된 요소(#btn-resize)의 Background-Color·Transform 레인과 이징 커브(0.22, 1, 0.36, 1), Reset/Accept/Refine 버튼이 그대로 동작해요 (직접 실행).*

`/inject.js` 모듈 크기는 **379,808 B(370.9 KB)**였고, `POST http://127.0.0.1:7331/jobs`에 결정론(`mode: "deterministic"`) 요청(비토큰 `340ms ease` 버튼)을 보내자 **109.79 ms**(100ms 폴링 대기 포함, 순수 연산 10 ms 미만) 만에 `opacity`·`transform` 이징을 `cubic-bezier(0.22, 1, 0.36, 1)`로 교정하는 JSON 패치 2건을 돌려줬어요. 별도 플레이 버튼이나 스크러버 없이 타임라인 바를 끌어 라이브 DOM의 인라인 `transition`을 바로 덮어쓰고, 사용자가 직접 컴포넌트를 클릭해 확인한 뒤 마음에 들면 `Accept`로 에이전트에게 소스 반영을 맡기는 UX 아이디어 자체는 매우 영리해요. 다만 뒤의 보안 감사 섹션에서 보듯 **릴레이 서버의 네트워크·권한 기본값에 큰 구멍**이 있어요.

### 5단계. 6종 레시피 단독 통합 프로브 — CDP 리플로 · 접근성(RM) · 모바일 390px 실측

실제 서비스 코드에 섞어 썼을 때의 체감과 비용을 확인하려고 `_root.css`와 무료 레시피 6종(`card-resize`, `menu-dropdown`, `modal`, `tabs-sliding`, `accordion`, `error-state-shake`)을 한 페이지에 조합한 단독 통합 프로브를 만들고 Chromium DevTools Protocol(CDP) `Performance.getMetrics`로 레이아웃 리플로와 rAF 프레임 시간을 쟀어요.

*[그림] 그림 11. \_root.css와 6종 무료 레시피를 한 화면에 통합해 카드 확장, 드롭다운 열림, 모달 팝인, 탭 슬라이딩, grid-template-rows 아코디언, 입력창 에러 흔들림까지 동시에 조작한 상태예요 (직접 실행).*

| 테스트 대상 레시피 | 애니메이션 CSS 속성 | CDP `LayoutCount` | `LayoutDuration` | rAF 평균 / p95 (ms) | 판정 |
| --- | --- | --- | --- | --- | --- |
| **Modal open/close (#06)** | `transform`, `opacity` | **0회** | 0.000 ms | 16.19 / 16.7 ms | 순수 GPU 컴포지터 |
| **Menu dropdown (#05)** | `transform`, `opacity` | **0회** | 0.000 ms | 16.20 / 16.7 ms | 순수 GPU 컴포지터 |
| **Card resize (#01)** | `width`, `height` | **20회** (26프레임 중) | 1.318 ms | 15.82 / 16.7 ms | 매 프레임 리플로 발생 |
| **Accordion (#21)** | `grid-template-rows`, `opacity` | **15회** (22프레임 중) | 3.440 ms | 16.23 / 16.7 ms | `max-height`보다 깔끔하나 리플로 발생 |
| **UI Generation (`skeleton`)** | Canvas + DOM 오버레이 (2.4s) | — | — | 16.56 / 16.8 ms (145f) | 드랍 프레임(>22ms) 0건 |

여기서 아주 재미있는 코드-실측 대조가 나왔어요. 무료 35종 레시피 전체를 스크립트로 전수 검사해 보니 **35종 중 3종(`card-resize`, `plus-menu-morph`, `tabs-sliding`)은 `width`·`height` 같은 레이아웃 속성을 직접 트랜지션**해요. 특히 1번 대표 레시피인 `card-resize`는 실제로 300ms 동안 **20회의 브라우저 레이아웃 리플로**를 일으켰어요. 그런데도 `transitions-agent scan`에 자체 레시피 5종을 넣어 돌려 보니 점수가 **100 / 100(`smooth`, 0건)**이 나왔거든요. `agent/lib/components.mjs`가 `t-*` 라이브러리 훅과 `:hover` 레이아웃 이동만 선별해 잡도록 설계했기 때문이에요. 작은 단일 카드에서는 M4 Pro 기준 1.3 ms로 티가 안 나지만, 무거운 대시보드나 수십 개 카드가 얽힌 그리드에서 `card-resize`를 그대로 복붙하면 저사양 기기에서 프레임 드랍을 부를 수 있으니 FLIP 기법이나 Motion `layout`으로 대체할지 판단해야 해요.

반면 **접근성(`prefers-reduced-motion`)과 모바일 390px 대응은 흠잡을 데 없었어요.** 무료 35종 마크다운을 전수 감사한 결과 **35/35(100%) 전부** `@media (prefers-reduced-motion: reduce)` 가드를 내장했고, `ui-generation.js`와 `text-image-generation.js` 역시 런타임에서 `prefers-reduced-motion`을 체크해요. 실제로 Chromium에서 `emulate_media(reduced_motion="reduce")`를 켜자 프로브의 6개 컴포넌트 `transitionDuration`·`animationDuration`이 `0.15s~0.36s`에서 **전부 `0s`로 즉시 내려갔고**, 390px 모바일 뷰포트에서도 `transitions.dev` 메인 페이지와 프로브 앱 모두 가로 오버플로 **0px**을 기록했어요.

*[그림] 그림 12. 390px 모바일 뷰포트 검증이에요. transitions.dev 메인(A)과 프로브 앱(B·C) 모두 가로 오버플로 0px이며, prefers-reduced-motion: reduce 활성화 시(C) 6종 레시피의 계산된 지속 시간이 전부 0s로 전환됐어요 (직접 실행).*

## 보안·개인정보·설정 경계 감사 — 실측으로 잡은 3가지 주의점

단순히 웹에서 CSS 코드 몇 줄을 복사해 붙이는 용도라면 아무런 위험이 없어요. 하지만 `transitions-refine`과 `transitions-agent` CLI를 개발 머신에서 실행하는 순간 이야기가 완전히 달라져요. 이번 실측에서 직접 재현하고 소스 줄 번호까지 확인한 주의점 세 가지를 정리했어요.

*[그림] 그림 13. 소스 감사와 로컬 실행으로 직접 검증한 3대 리스크예요. 특히 transitions-refine 릴레이의 LAN 개방+CORS: \*+전권 에이전트 자동 연결은 공용망·사내 PC에서 반드시 경계해야 해요 (실측 제작).*

> **주의: 가장 큰 위험 [HIGH]: `transitions-refine` 릴레이의 0.0.0.0 바인딩 + `CORS: *` + 전권 에이전트 자동 스폰**
>
> `refine/server/relay.mjs:1000`은 호스트를 지정하지 않고 `server.listen(PORT)`(기본 7331)를 열어 `0.0.0.0`/`::` 모든 네트워크 인터페이스에 바인딩돼요. 동시에 `relay.mjs:733`의 모든 HTTP 응답에 `Access-Control-Allow-Origin: *`를 붙이고 인증 토큰이나 `Origin` 검증이 전혀 없어요. 더 놀라운 점은 `refine/server/agent-resolve.mjs:32,45,54`예요. 이번 테스트에서 일부러 `PATH=/usr/bin:/bin`으로 에이전트 경로를 전부 지우고 릴레이를 띄웠는데도, `agent-resolve.mjs`가 하드코딩된 `~/.local/bin/claude` 경로를 찾아내 `/health`에 `"agentCmd": true, "agentLabel": "Claude Code"`로 자동 연결했어요. 이때 릴레이가 스폰하는 명령은 Claude Code가 `claude -p --dangerously-skip-permissions`, Cursor CLI가 `cursor-agent -p --trust --force`, Codex가 `codex exec --sandbox workspace-write --skip-git-repo-check -`예요. 즉 `transitions-refine live`를 켜 둔 상태에서 브라우저의 악성 웹 탭이나 같은 Wi-Fi 안의 다른 기기가 `http://localhost:7331/jobs`로 조작된 `apply`/`scan` JSON을 보내면, 사용자 승인 없이 워크스페이스에서 전권 에이전트가 실행될 수 있는 경로가 열려요.

> **주의: 실측 함정 [MEDIUM]: 읽기 전용 `transitions-agent scan`이 홈 에이전트 설정을 묻지 않고 수정해요**
>
> `agent/bin/transitions-agent.mjs:88-114, 530`의 `maybeInstallSkill()` 함수는 사람이 읽는 기본 `transitions-agent scan`을 실행할 때마다 사용자에게 묻지 않고 두 곳을 바로 써요: ① `~/.claude/skills/transitions-agent/SKILL.md` 생성, ② `~/.codex/AGENTS.md`에 `<!-- transitions-agent:start -->` 관리 블록 추가. 심지어 `CI=1` 환경변수를 줬을 때도 터미널 가입 프롬프트만 건너뛸 뿐 파일 쓰기는 그대로 일어났어요(직접 재현 후 즉시 원복 완료). 소스 407행 주석에 `the react.doctor move`라 적혀 있듯 의도된 자동 주입이에요. 회피하려면 스캔할 때 항상 `--json`이나 `--md` 플래그를 붙이거나 임시 `HOME=$(mktemp -d)`로 격리하세요.

- **호스팅 픽스 코드 전송 & 분석 스크립트:** `transitions-agent fix`는 영향 파일과 발견 목록(최대 600 KB, `worker.mjs:38`)을 `api.transitions.dev/v1/agent/fix` Cloudflare Worker로 보내고 Worker가 Anthropic API(`claude-haiku-4-5-20251001` / `claude-sonnet-5`)를 호출해요. 사내 비공개 코드는 호스팅 `fix` 대신 로컬 정적 `scan --json`과 자체 AI(스킬·MCP) 조합을 쓰는 편이 안전해요. 웹사이트 자체는 쿠키 없는 GoatCounter와 PostHog(EU Cloud)를 탑재했고, `transitions-dev login` 자격 증명은 `~/.transitions-dev.json`에 평문 JSON으로 저장돼요.

## 메이저 웹 모션·애니메이션 대안 6종과 정면 비교

`transitions.dev`는 "애니메이션 런타임 엔진"과 "복붙 UI 컴포넌트 키트" 그리고 "에이전트 모션 QA 도구"의 교집합에 서 있어요. 2026-12-07 GitHub REST API와 npm 레지스트리에서 직접 조회한 수치로 메이저 대안 6종(및 참고 2종)과 나란히 비교해 봤어요.

*[그림] 그림 14. 2026-12-07 GitHub API·npm 레지스트리 실측 기반 메이저 대안 6종 비교 매트릭스와 상황별 선택 기준이에요 (실측 제작).*

| 도구 / 표준 | GitHub ★ (2026-12-07) | 라이선스 | 패키지 / 번들 크기 | 커스터마이징·방식 | 접근성 · AI 워크플로 |
| --- | --- | --- | --- | --- | --- |
| **Transitions.dev** | ★6,733 | 도구 MIT / 레시피 비경쟁 커스텀 | CSS 0.3~7.7 KB (UI-Gen 59.5 KB gz) | CSS 변수 토큰 + 복붙 + CLI + 라이브 Refine | RM 가드 35/35, 스킬 3종, 정적 스캐너, MCP |
| **Motion** (구 Framer Motion) | ★36,165 | **MIT** | npm 1.10 MB (`framer-motion` 10.78 MB, 번들 ~2.3–30 KB gz) | React·JS 선언형 스프링, `layoutId`, `AnimatePresence`, WAAPI | `<MotionConfig reducedMotion="user">`, 에이전트가 가장 잘 아는 표준 |
| **CSS View Transitions API** | W3C 웹 표준 | 무료·표준 | **0 B** (브라우저 내장) | `document.startViewTransition()` + `::view-transition-*` CSS | CSS 미디어쿼리 네이티브, SPA·MPA 라우트 전환 최강 |
| **GSAP** (Webflow) | ★31,959 | Standard 무료 (경쟁툴 제한) | npm 6.27 MB (코어 ~24 KB gz) | 명령형 타임라인, ScrollTrigger, MorphSVG, Flip | `gsap.matchMedia()`, 복합 연출·스크롤텔링 업계 표준 |
| **AutoAnimate** (FormKit) | ★14,003 | **MIT** | npm 74.4 KB (~2.2 KB gz) | 부모 요소 `useAutoAnimate()` 1줄 자동화 | RM 자동 존중, 프레임워크 무관 리스트 추가/삭제/정렬 |
| **Magic UI** | ★24,062 | **MIT** | shadcn 복붙 (+Motion·Tailwind) | React + Tailwind + Motion 랜딩·이펙트 컴포넌트 | `shadcn` CLI 설치, 마케팅·히어로 섹션 특화 |
| **Motion Primitives** | ★7,133 | **MIT** | 복붙 소스 (+Motion·Tailwind) | React + Tailwind + Motion 마이크로인터랙션 키트 | shadcn 레지스트리, 순수 MIT React 복붙 대안 1순위 |

실전 선택 기준은 의외로 명쾌해요.

- **프레임워크에 묶이지 않는 순수 CSS 모션 규율 + 자동 모션 린트:** Vue·Svelte·바닐라 HTML·React가 섞인 팀에서 무거운 JS 런타임 없이 `--duration-*`·`--ease-smooth-out` 기준을 통일하고, PR마다 정적 모션 점수(`transitions-agent scan --json --min-score 80`)를 매기고 싶다면 **Transitions.dev**가 독보적이에요.
- **인터럽트 가능한 물리 스프링·드래그 제스처·공유 요소 레이아웃 전환:** 순수 CSS는 사용자가 모달이나 드로어를 중간에 잡아채 되돌리는 제스처 물리(velocity 유지)나 서로 다른 DOM 트리 간 `layoutId` 모핑을 해결하지 못해요. React 기반 프로덕트 UI라면 여전히 **Motion (MIT)**이 주류 1순위예요.
- **페이지·라우트·뷰 전환을 의존성 0 B로:** `Barba.js`(★13,021, MIT, 2024년 말 이후 업데이트 정체) 같은 구식 SPA 래퍼 대신 이제는 브라우저 네이티브 **CSS View Transitions API**가 표준이에요.
- **설정 없이 리스트·카드 추가/삭제만 매끄럽게:** 2.2 KB gzip 한 줄로 끝나는 **AutoAnimate (MIT)**가 압도적으로 편해요.
- **복합 스크롤텔링·SVG 모핑·긴 연출 시퀀스:** Webflow 인수 후 전체 플러그인이 무료화된 **GSAP**이 최강이에요(단, Transitions.dev와 마찬가지로 "경쟁 디자인·애니메이션 도구 재배포 금지" 조항이 있는 비-OSI 라이선스예요).
- **이미 React + Tailwind + Motion 스택이고 순수 MIT 복붙 컴포넌트만 원할 때:** **Motion Primitives**(★7,133, MIT)나 **Magic UI**(★24,062, MIT), 또는 **Animate UI**(★5,286, 커스텀 라이선스 주의)가 `shadcn` 워크플로와 더 자연스럽게 붙어요.

## 써 보니

### 좋았던 점

- **4개 npm 패키지 전부 0-의존 설계:** `transitions-dev`, `transitions-agent`, `transitions-refine` 모두 외부 의존성이 0개라 빠르고 가벼우며, `agent` 테스트 43건이 100 ms 안팎에 끝나요.
- **감각을 숫자와 정적 규칙으로 번역한 완성도:** "부드럽게"라는 모호한 요구를 7개 시간 토큰·`0.22, 1, 0.36, 1` 곡선·열기/닫기 비대칭·`transition: all` 자동 속성 추론·CSS 변수 체인 추적까지 정적 코드로 구현했어요.
- **100% `prefers-reduced-motion` 준수와 60fps `ui-generation`:** 무료 35종 전부 RM 가드를 기본 내장했고, `ui-generation.js`는 의존성 없이 145프레임 동안 0드랍 60fps로 에이전트 생성 연출을 그려 냈어요.
- **익명 무료 원격 MCP:** 키 없이도 `https://api.transitions.dev/v1/agent/mcp`에서 무료 레시피와 스캔·수정 지침을 바로 불러올 수 있어요.

### 아쉬웠던 점과 미실측 제약

- **보안·환경 위생이 과감하게 열려 있음:** `transitions-refine`의 `0.0.0.0:7331`+`CORS: *`+전권 에이전트 자동 스폰, 그리고 `transitions-agent scan`의 홈 에이전트 설정 무동의 쓰기는 사내 개발 환경에서 바로 사고나 정책 위반으로 이어질 수 있어요.
- **문서·배포 버전 어긋남:** README(12/18종)·CLI(35종)·스킬(38종)·데이터(46종)·라이브 MCP(52건) 숫자가 제각각이고, npm `transitions-dev`(0.3.0)가 Git(0.5.0)보다 뒤처져 있어요.
- **대표 레시피 #01의 레이아웃 리플로:** `card-resize`는 실제로 프레임마다 레이아웃(20회)을 다시 계산하지만 자체 스캐너는 100점을 줘요.
- **이번에 직접 확인하지 못한 영역(미실측):** 유료 계정 로그인 후 내려받는 Pro 레시피 11종(CSS/React/TS)의 실제 소스 품질, 호스팅 `/v1/agent/fix` Worker의 실제 PR 생성 품질(Haiku `polish` vs Sonnet `revamp`), `transitions-refine`의 LLM 기반 `apply` 소스 자동 편집 정확도, 웹 Builder의 크레딧 소모 체감, 그리고 Safari·Firefox 교차 브라우저 렌더링은 계정·과금 및 환경 제약으로 실측하지 못했어요.

## 어디에 써먹을 수 있을까

### 1. 사내·팀 프론트엔드 CI에 0-비용 모션 품질 게이트 붙이기 (직접 검증)

`transitions-agent scan --json --min-score 75`를 PR CI에 얹으면 LLM API 키도, 외부 코드 전송도, 홈 디렉터리 수정도 없이 `transition: all`, 1초 넘는 느린 토큰, 호버 스냅, `prefers-reduced-motion` 누락을 0.2초 안에 잡아낼 수 있어요. 이번 프로브에서 42점→100점 분별력이 깔끔하게 검증됐어요.

### 2. AI 코딩 에이전트의 "모션 어휘 사전"으로 `_root.css` + 무료 스킬 투입 (직접 검증)

`skills/transitions-dev/_root.css`(2.8 KB gzip)를 프로젝트 전역 스타일에 한 번 깔아 두고, Claude Code나 Codex에 무료 스킬(또는 익명 원격 MCP)을 연결해 "모달·드롭다운·아코디언은 `_root.css` 토큰과 `t-*` 패턴만 쓰라"고 지시하면 제멋대로인 `0.3s ease` 남발을 크게 줄일 수 있어요.

### 3. AI 기능 결과물·런칭 데모에 `ui-generation.js` 포인트 연출 (직접 검증)

AI 요약 카드나 에디토리얼 히어로가 도착하는 순간에 `generate(el, { mode: "skeleton" })` 또는 `variant: "text"`를 1회성 포인트 연출로 얹으면 59.5 KB gzip 무의존 코드로 60fps "에이전트 생성 감각"을 낼 수 있어요.

### 4. 디자인 시스템 팀의 모션 리뷰 보조 (아이디어)

로컬 `transitions-refine`을 `REFINE_AUTO=0` + 결정론 모드 + 로컬 방화벽 격리 상태로만 잠깐 띄워, 디자이너와 FE 개발자가 실제 브라우저 위에서 타임라인 바를 함께 당겨 보며 `--duration-*` 수치를 합의하는 용도로 활용할 수 있어요(LLM `Accept` 자동 편집은 미검증).

## 마치며

`Transitions.dev`는 "예쁜 CSS 스니펫 모음"이라는 첫인상을 깨고, **에이전트 시대의 UI 모션을 토큰·스킬·정적 스캐너·MCP·라이브 타임라인으로 하나의 워크플로에 엮으려는 야심 찬 도구군**이에요. 런타임 의존성 0개로 구현한 정적 스캐너와 100% `prefers-reduced-motion` 준수, 그리고 60fps 무의존 `ui-generation` 엔진은 분명 인상적이에요.

다만 **도구(MIT)와 레시피(비경쟁 커스텀)의 이중 라이선스**를 먼저 확인하고, 터미널에서 쓸 때는 ① `transitions-agent scan`에 반드시 `--json` 또는 `--md`를 붙여 홈 설정 자동 쓰기를 피하고, ② `transitions-refine live`는 네트워크·전권 에이전트 스폰 위험을 감안해 공용망·사내 PC에 상시 띄우지 않는 원칙만 지키면 안전하게 핵심 가치만 뽑아 쓸 수 있어요.

```
# 1. 가장 안전한 시작: 무료 CSS 레시피만 프로젝트에 복사 (오프라인·무계정)
npx transitions-dev add modal --dir ./src/transitions

# 2. 홈 설정 오염 없이 로컬 모션 점수만 안전하게 정적 검사
npx transitions-agent scan --dir ./src --json

# 3. 원격 MCP로 무료 레시피·가이드 연결 (키 불필요, 무료 41 엔트리)
claude mcp add --transport http transitions-agent https://api.transitions.dev/v1/agent/mcp
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 27.2.1 (Build 26B131), Apple M4 Pro (arm64, 24 GB), Node v24.16.0, npm 11.17.0, Python 3.9.6, Playwright Chromium |
| 분석 대상 | `Jakubantalik/transitions.dev` commit `0216a76779c8832d94ccc70de281a8314280a74a` (2026-12-03 push) |
| 라이선스 · 스타 | 도구 MIT / 트랜지션·스킬 비경쟁 커스텀 (GitHub API: `NOASSERTION`) · ★ 6,733 · 포크 332 (2026-12-07 조회) |
| 임시 클론 크기 | 69 MB (작업 완료 후 임시 디렉터리 전체 삭제) |
| 폴더 밖에 남은 것 | 일반 `transitions-agent scan` 실행 시 `~/.claude/skills/transitions-agent/SKILL.md` 및 `~/.codex/AGENTS.md` 관리 블록이 자동 생성됨을 실측 확인 후 즉시 원복·삭제 완료 (잔여 파일 없음) |
| 이미지 출처·라이선스 | 그림 1·4·5·6·7·10은 `Jakubantalik/transitions.dev` 로컬 실행 화면 캡처(웹 디자인 All Rights Reserved / 툴링 MIT), 그림 2·3·8·9·11·12·13·14는 직접 실행 출력·통합 프로브·실측 데이터 기반 자체 제작 |

```
git clone --depth 50 https://github.com/Jakubantalik/transitions.dev.git "$TMPDIR/transitions.dev"
npm run build                                                       # extract.mjs: 37 files rendered
cd agent && npm test                                                # 43/43 pass (97~109 ms)
node cli/bin/transitions-dev.mjs add --free --dir "$TMP/all-free"   # 35 files, 236 KB
node agent/bin/transitions-agent.mjs scan --dir "$PROBE/before"     # 42/100 (static)
node agent/bin/transitions-agent.mjs scan --dir "$PROBE/after"      # 100/100 (smooth)
curl -X POST https://api.transitions.dev/v1/agent/mcp ...           # 4 tools, 52 recipes (41 free + 11 Pro)
REFINE_RELAY_PORT=7331 node refine/server/relay.mjs                 # /inject.js 379,808 B, POST /jobs 109.79 ms
uv run --with playwright python run_captures.py                     # CDP LayoutCount, rAF, 390px, RM=reduce
```
