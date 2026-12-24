---
name: 2026-12-07-transitions-dev
description: "원문 글: Transitions.dev, 무의존 CSS 모션 토큰과 정적 스캐너 결합. 복사해 쓰는 CSS 모션 레시피에 에이전트 스킬, CLI, 정적 모션 스캐너, 브라우저 라이브 조정 패널을 결합한 웹 모션 도구 모음입니다."
metadata:
  type: "article"
  title: "Transitions.dev, 무의존 CSS 모션 토큰과 정적 스캐너 결합"
  date: "2026-12-07"
  repo: "Jakubantalik/transitions.dev"
  tags: ["AI×FE", "애니메이션", "에이전트 스킬", "디자인 시스템", "MCP", "접근성"]
  reading_minutes: 19
  byline: "github.com/Jakubantalik/transitions.dev 읽는 데 19분 commit 0216a76, CLI 0.5.0, Agent 0.12.0, Refine 0.3.34, 스타 6,733"
  human_page: "../../site/2026-12-07-transitions-dev.html"
---

# Transitions.dev, 무의존 CSS 모션 토큰과 정적 스캐너 결합

복사해 쓰는 CSS 모션 레시피에 에이전트 스킬, CLI, 정적 모션 스캐너, 브라우저 라이브 조정 패널을 결합한 웹 모션 도구 모음입니다.

## 요약

transitions.dev는 단일 바닐라 `index.html`을 원천으로 CSS 모션 토큰과 레시피를 생성합니다. 에이전트 스킬과 CLI가 이를 프로젝트에 이식하고 정적 스캐너가 모션 품질을 채점하며 Refine 패널이 브라우저에서 실시간 조정을 지원합니다.

**판정: CSS 모션 토큰과 정적 CI 스캔은 유용하나 보안 설정 격리가 필수입니다** 공개 npm 패키지 4종 모두 런타임 의존성이 0개이고 무료 레시피 35종 전부에 `prefers-reduced-motion` 가드가 들어 있으며 정적 스캐너는 예제 앱 점수를 42점에서 100점으로 정확히 판정했습니다. 반면 기본 `scan` 명령이 확인 없이 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 수정하고 `transitions-refine` 릴레이가 `0.0.0.0:7331` 및 `CORS: *` 상태에서 전권 에이전트를 자동 연결하며 레시피와 스킬에는 비경쟁 커스텀 라이선스가 적용됩니다.

### 단일 index.html에서 5대 서피스로 확장되는 구조

1. **1. 단일 원천 index.html 및 \_root.css**: 바닐라 793 KB `index.html`에서 `build/extract.mjs`가 스킬 파일 37개와 7단계 시간, 6종 가속도 토큰을 추출합니다.
2. **2. 무의존 CLI 및 3종 에이전트 스킬**: `transitions-dev add --free`로 무료 35종 CSS 56.2 KB를 복사하고 `ui-generation`으로 생성 연출을 그립니다.
3. **3. 정적 스캐너 및 원격 MCP 서버**: `transitions-agent`가 0~100점으로 CSS 변수 체인과 `transition: all`을 채점하고 익명 MCP(`/v1/agent/mcp`)가 52건을 제공합니다.
4. **4. 라이브 브라우저 Refine 타임라인**: `transitions-refine`이 실행 중인 화면에 371 KB `/inject.js`를 주입해 타임라인 조작과 로컬 `:7331` 패치 제안을 연결합니다.

### 단순 스니펫 모음이 아닌 무의존 5대 서피스 모션 생태계

69 MB 저장소를 열어 보면 바닐라 HTML 쇼케이스, `transitions-dev` CLI v0.5.0, 에이전트 스킬 3종(`transitions-dev`, `transitions-polish`, `transitions-ui-generation`), `transitions-agent` 스캐너와 GitHub Action 및 Cloudflare Worker MCP v0.12.0, `transitions-refine` 라이브 타임라인 v0.3.34까지 다섯 구성 요소가 통합돼 있습니다.

공개 npm 패키지 4종 모두 `dependencies: null` 상태이며 `npm run build`를 실행하면 `build/extract.mjs`가 `index.html`에서 스킬 파일 37개를 오차 없이 동기화합니다. 다만 README 표기 12종 및 18종, CLI 35종, 스킬 폴더 38종, 데이터 파일 46종, 원격 MCP 52건으로 수치가 엇갈리고 npm 배포판 0.3.0은 Git 저장소 0.5.0보다 뒤처져 있습니다.

*[그림] 로컬 정적 서버로 기동한 transitions.dev 메인 히어로 영역과 카드 라이브러리 화면입니다.*

*[그림] 커밋 0216a76 소스 코드 전수 분석으로 정리한 5대 서피스 구조와 무료 및 유료 경계입니다.*

### 공유 모션 토큰 체계와 60fps 무의존 UI 생성 연출 엔진

`_root.css`는 원본 10.4 KB, gzip 2.8 KB 크기로 40ms부터 500ms까지 7단계 시간 토큰과 `cubic-bezier(0.22, 1, 0.36, 1)` 기본 가속 곡선, 그리고 열기 250ms보다 닫기 150ms를 더 빠르게 두는 비대칭 원칙을 표준화합니다.

`transitions-ui-generation`은 실제 DOM 박스, 텍스트 줄, 폰트 글리프 외곽선, 이미지 픽셀 밝기를 실시간으로 읽어 점선 와이어프레임과 하프톤으로 그리는 10종 변종 엔진입니다. 무의존 JS 및 CSS 합계 184.2 KB, gzip 59.5 KB 구성으로 2.4초 `skeleton` 연출 동안 145프레임 평균 16.56 ms, p95 16.8 ms, 프레임 드랍 0건의 안정적인 60fps를 기록했습니다.

*[그림] 직접 실행해 캡처한 demo.html의 스켈레톤 생성 연출과 demo-transform.html 모핑 변종 화면입니다.*

*[그림] demo-text.html의 폰트 글리프 외곽선 추적과 demo-editorial.html 이미지 하프톤 생성 연출 화면입니다.*

### CLI, 단위 테스트 43개, 정적 스캐너 42점에서 100점 개선 검증

`transitions-dev add --free` 명령은 오프라인 상태에서 무료 레시피 35개(236 KB, 순수 CSS 56.2 KB)를 즉시 복사했고 Pro 항목은 디바이스 로그인 단계에서 차단됐습니다. `agent` 패키지의 단위 테스트 43건은 97~109 ms 만에 전원 통과했습니다.

의도적으로 결함을 넣은 테스트 앱에서는 `42 / 100` 점수와 함께 CSS 변수 `--slow-close: 1800ms` 역추적, `transition: all`의 `transform` 대체 추론, `<Modal>` 트랜지션 누락 등 13건이 검출됐고 `_root.css`와 `t-modal` 적용 후 `100 / 100` 점수로 올라갔습니다. 원격 MCP `/v1/agent/mcp` 역시 인증 키 없이 4개 도구 목록과 `get_recipe("modal")` 응답 2,821 B를 반환했습니다.

*[그림] npm run build, transitions-dev add --free, agent 단위 테스트 43건 통과 터미널 로그입니다.*

*[그림] 테스트 앱 스캔 전 42점과 수정 후 100점 비교 및 원격 MCP JSON-RPC 호출 응답입니다.*

- 0 deps: 공개 npm 패키지 4종의 외부 런타임 의존성 수
- 42 → 100 점: 테스트 프로브 앱 `transitions-agent scan` 전후 점수
- 35 / 35 100%: 무료 레시피의 `prefers-reduced-motion` 가드 포함 비율
- 16.56 ms: `ui-generation` 2.4초 실행 145프레임 평균 간격, 드랍 0건

### 라이브 Refine 타임라인 구동과 Chromium CDP 리플로 및 접근성 측정

`refine/server/relay.mjs`를 `:7331` 포트로 띄워 370.9 KB `/inject.js`를 주입하자 하단 타임라인과 가속 곡선 편집기가 즉시 마운트됐고 결정론 모드 `POST /jobs` 호출이 109.79 ms 만에 토큰 교정 패치 2건을 반환했습니다.

Chromium CDP 측정 결과 `modal`과 `menu-dropdown`은 `LayoutCount: 0`의 순수 GPU 합성으로 동작했으나 너비와 높이를 직접 바꾸는 `card-resize`는 20회(1.318 ms), `grid-template-rows`를 쓰는 `accordion`은 15회(3.440 ms) 레이아웃 리플로를 발생시켰습니다. 390px 모바일 가로 넘침은 0px였고 `prefers-reduced-motion: reduce` 설정 시 6종 모두 지속 시간이 즉시 `0s`로 전환됐습니다.

*[그림] 통합 테스트 페이지 하단에 마운트된 transitions-refine 타임라인과 이징 편집 패널입니다.*

*[그림] 390px 모바일 가로 넘침 0px 검증과 모션 축소 설정 시 0s 전환 측정 화면입니다.*

### 실측으로 확인한 보안 함정 3가지와 주요 대안 6종 비교

로컬 실행 시 주의할 위험 두 가지를 직접 재현했습니다. `transitions-refine` 릴레이는 `0.0.0.0:7331` 바인딩과 `CORS: *` 무인증 상태로 열리며 `PATH`를 비워도 `~/.local/bin/claude`를 찾아 `--dangerously-skip-permissions` 플래그로 자동 연결합니다. 읽기 전용처럼 보이는 기본 `transitions-agent scan`도 `CI=1` 환경에서 확인 없이 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 수정합니다.

2026-12-07 기준 프레임워크 무관 CSS 토큰 규율과 정적 린트는 `Transitions.dev`, 물리 스프링과 제스처는 MIT 라이선스인 스타 36,165개 `Motion`, 무의존 라우트 전환은 브라우저 표준 `CSS View Transitions API`, 한 줄 리스트 애니메이션은 스타 14,003개 `AutoAnimate`, 복합 시퀀스는 스타 31,959개 `GSAP`, 순수 MIT React 스니펫은 `Motion Primitives`와 `Magic UI`가 적합합니다.

*[그림] 소스 감사와 실행으로 검증한 Refine 네트워크 노출 및 전권 스폰, scan 홈 수정, 이중 라이선스 주의점입니다.*

*[그림] 2026-12-07 GitHub 및 npm 지표 기준 Transitions.dev와 주요 웹 모션 대안 6종 비교표입니다.*

### Apple M4 Pro 및 Chromium CDP 실측 요약

**확인된 강점**

- 공개 npm 패키지 4종 모두 무의존 구조이며 `agent` 단위 테스트 43건이 약 100 ms 내에 통과합니다.
- 무료 레시피 35종 전부의 모션 축소 가드, 390px 가로 넘침 0px, `ui-generation` 60fps 무드랍을 입증했습니다.
- CSS 변수 체인 역추적, `transition: all` 대체 속성 추론, 무인증 원격 MCP 4개 도구가 실용적입니다.

**한계 및 미실측 범위**

- Refine의 `0.0.0.0:7331` 바인딩과 `CORS: *` 및 전권 스폰, 기본 `agent scan`의 홈 설정 무단 수정은 위험합니다.
- 표면별 레시피 수(12~52)와 npm 배포 버전이 일치하지 않으며 `card-resize`는 20회 레이아웃 리플로를 유발합니다.
- 유료 Pro 11종 소스, 호스팅 `/v1/agent/fix` PR 품질, Refine LLM 자동 편집, Safari 및 Firefox 렌더링은 미실측입니다.

### 적합한 도입 환경과 비추천 대상

**적합한 경우**

- 프레임워크에 구애받지 않는 CSS 모션 토큰(`_root.css`)과 무비용 정적 스캐너(`--json --min-score`)를 CI에 붙이려는 팀
- AI 생성 카드나 제품 데모 화면에 무의존 60fps 와이어프레임 및 글리프 추적 연출(`ui-generation.js`)을 적용할 때

**맞지 않는 경우**

- 물리 스프링, 드래그 제스처, `layoutId` 공유 전환이 핵심인 React 서비스나 순수 MIT 컴포넌트 재배포가 필요한 팀
- 비경쟁 커스텀 라이선스 제약이나 로컬 포트 개방 및 홈 디렉터리 수정 위험을 원천 배제해야 하는 환경

### 활용 시나리오

- **PR CI에 API 키 없이 0.2초 정적 모션 점수 게이트를 걸 때** [직접 확인]: `transitions-agent scan --json --min-score 75` 명령으로 42점에서 100점으로 오르는 점수 변화와 13개 결함 검출을 확인했습니다.
- **코딩 에이전트에 일관된 CSS 모션 토큰 규칙을 부여할 때** [직접 확인]: `_root.css`와 무료 레시피 35종, 익명 원격 MCP `/v1/agent/mcp`, 6종 통합 프로브의 모바일 및 접근성 동작을 검증했습니다.
- **AI 생성 결과 화면에 실시간 와이어프레임 연출을 넣을 때** [직접 확인]: gzip 59.5 KB 크기의 `transitions-ui-generation` 주요 변종과 145프레임 60fps 무드랍 성능을 실측했습니다.
- **브라우저 타임라인에서 모션 수치를 실시간으로 조정할 때** [일부 확인]: Refine `/inject.js` 마운트와 결정론 패치 제안(109.8 ms)까지만 확인했고 LLM 기반 소스 자동 반영은 실행하지 않았습니다.

### 설치 전 확인 사항

- [높음] `transitions-refine` 릴레이(`relay.mjs:1000`)는 `0.0.0.0:7331`과 `CORS: *` 무인증 상태로 열리며 `PATH`를 비워도 `~/.local/bin/claude`를 찾아 `--dangerously-skip-permissions`로 연결하므로 사내 및 공용망 상시 기동을 피하고 `REFINE_AUTO=0`과 방화벽 차단을 적용해야 합니다.
- [중간] 기본 `transitions-agent scan`은 `CI=1` 환경에서도 동의 없이 `~/.claude/skills/transitions-agent/SKILL.md`와 `~/.codex/AGENTS.md`를 수정하므로 반드시 `--json`이나 `--md` 옵션을 붙이거나 임시 `HOME`으로 격리해야 합니다.
- [중간] CLI 도구는 MIT 라이선스이나 `transitions/`와 `skills/` 자산은 모션 팩 재배포를 금하고 법인 결제 시 월 59달러 Business 플랜을 요구하는 비경쟁 커스텀 라이선스이며 호스팅 `fix` 명령은 최대 600 KB 코드를 외부 서버로 전송합니다.

### 시작 명령

옵션 없는 기본 `scan` 대신 `--json` 또는 `--md` 플래그를 지정하면 `~/.claude`와 `~/.codex` 자동 수정을 막습니다.

```
# 1. 무료 CSS 레시피만 프로젝트에 복사 (무계정·오프라인)
npx transitions-dev add modal --dir ./src/transitions

# 2. 홈 설정 오염 없이 정적 모션 점수만 안전하게 스캔
npx transitions-agent scan --dir ./src --json

# 3. 익명 원격 MCP 연결 (무료 레시피 41 엔트리 + 가이드)
claude mcp add --transport http transitions-agent https://api.transitions.dev/v1/agent/mcp
```

## 세 줄 요약

- **5대 서피스를 묶은 무의존 모션 생태계:** `Jakubantalik/transitions.dev`는 793 KB 크기 바닐라 `index.html` 하나를 단일 원천으로 삼아 복사형 CSS 라이브러리, 60fps 무의존 UI 생성 연출 엔진을 포함한 에이전트 스킬 3종, CLI, 정적 모션 스캐너 및 원격 MCP, 브라우저 라이브 Refine 패널까지 외부 런타임 의존성 0개로 구성했습니다.
- **실측으로 확인한 완성도와 두 가지 보안 및 설정 함정:** 무료 레시피 35종 전부에 `prefers-reduced-motion` 가드가 내장돼 있고 정적 스캐너는 예제 앱 점수를 42점에서 100점으로 정확히 판별했으나, 기본 `transitions-agent scan`이 사용자 확인 없이 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 수정하고 `transitions-refine` 릴레이가 `0.0.0.0:7331` 및 `CORS: *` 상태로 열려 `claude -p --dangerously-skip-permissions`를 자동 연결합니다.
- **도입 판단 기준과 대안 경계:** 프레임워크에 종속되지 않는 CSS 모션 토큰 규율과 CI 정적 점수 검사(`--json`)가 필요할 때 가장 유용하며, MIT 도구와 달리 레시피와 스킬은 비경쟁 커스텀 라이선스이므로 물리 스프링과 제스처는 Motion, 무의존 라우트 전환은 CSS View Transitions API, 순수 MIT React 스니펫은 Motion Primitives가 적합합니다.

코딩 에이전트에게 UI 구현을 맡기면 정적 레이아웃과 배색은 준수하게 작성하지만 버튼 클릭이나 모달 전환 같은 상호작용에서는 어색함이 드러납니다. 드롭다운이 `opacity` 전환 없이 즉시 나타나거나 모든 요소에 `transition: all 0.3s ease`가 붙어 레이아웃이 흔들리고 닫힘 속도가 열림만큼 느려 답답한 인상을 줍니다. 앞서 분석한 [emilkowalski-skills](2026-12-04-emilkowalski-skills.html)가 모션 원칙을 텍스트 지침으로 정리했다면 [pen.dev](2026-12-07-pen-dev.html) 앱 내부의 `~/.pencil/` 기본 디자인 스킬 10종 중 하나로 포함돼 있던 도구가 바로 `transitions-dev`입니다.

웹사이트 첫 화면만 보면 Jakub Antalik이 제작한 소규모 CSS 트랜지션 스니펫 갤러리처럼 보입니다. 그러나 GitHub 저장소인 `Jakubantalik/transitions.dev`(스타 6,733개)를 클론해 내부를 확인하면 구성 범위가 훨씬 넓습니다. 프레임워크 없는 793 KB 단일 `index.html`을 중심에 두고 37개 스킬 파일을 자동 추출하는 빌드 스크립트, 무료 레시피 35종을 설치하는 CLI, 단위 테스트 43개를 갖춘 정적 모션 스캐너와 GitHub Action 및 Cloudflare Worker 원격 MCP 서버, 실행 중인 DOM에 실시간 타임라인을 꽂는 `transitions-refine` 릴레이, 그리고 184 KB 무의존 JS로 AI의 UI 생성 과정을 점선 와이어프레임과 하프톤으로 연출하는 `transitions-ui-generation` 엔진까지 한 저장소에 들어 있습니다.

본문에서는 Apple M4 Pro(24 GB, macOS 27.2.1, Node 24.16.0) 환경에서 최신 커밋 `0216a76`을 클론해 다섯 서피스를 직접 실행하고, 6종 레시피 통합 프로브로 Chromium CDP 레이아웃 리플로 횟수, rAF 프레임 간격, `prefers-reduced-motion` 동작, 390px 모바일 반응형, 원격 MCP, Refine 릴레이 보안 경계를 수치로 측정한 뒤 주요 웹 모션 대안 6종과 비교합니다.

## 바닐라 HTML 단일 원천에서 뻗어 나오는 5대 서피스 구조

`transitions.dev` 저장소 전체 용량은 69 MB이며 그중 폰트와 영상, 썸네일이 담긴 `assets/` 폴더가 29 MB입니다. 특징적인 부분은 프런트엔드 프레임워크를 전혀 쓰지 않았다는 점입니다. 793 KB 크기 `index.html`(라이브 DOM 노드 3,492개)을 비롯해 `library.html` 760 KB, `detail.html` 855 KB, `prototypes.html` 364 KB까지 모두 순수 HTML, CSS, JS로 작성됐고 루트 `package.json`에도 외부 `dependencies` 없이 `"build": "node build/extract.mjs"` 스크립트 한 줄만 정의돼 있습니다.

*[그림] 그림 1. 로컬 정적 서버(127.0.0.1:8765)로 띄운 transitions.dev 메인 화면과 라이브러리 카드 목록입니다. 상단 히어로 입력창 자체가 ui-generation.js 점선 와이어프레임으로 렌더링됩니다.*

웹에서 사람이 직접 조작하는 데모와 코딩 에이전트가 참조하는 스킬 문서가 서로 어긋나지 않도록 `index.html`을 단일 원천으로 삼았습니다. `build/extract.mjs` 스크립트가 `index.html` 내부의 `PROTO_TEMPLATES`와 `:root { --pX-* }` 블록을 직접 파싱해 `skills/transitions-dev/` 아래 레시피 마크다운 35개와 `_root.css`, `SKILL.md`까지 총 37개 파일을 일괄 생성하므로 쇼케이스에서 조정한 수치가 에이전트 스킬에 그대로 반영됩니다.

*[그림] 그림 2. 커밋 0216a76 소스 코드 전수 분석으로 정리한 5대 서피스 구조도입니다. 공개 npm 패키지 4종 모두 런타임 의존성이 0개이며 로컬 무료 계층과 원격 api.transitions.dev 유료 계층이 분리됩니다.*

저장소를 이루는 다섯 가지 구성 축은 아래와 같습니다.

| 서피스 | 경로 / 패키지 | 버전 (repo / npm) | 런타임 의존성 | 역할과 핵심 경계 |
| --- | --- | --- | --- | --- |
| **1. 정적 쇼케이스** | `index.html`, `prototypes.html`, `transitions/*` | 정적 사이트 | 0, 바닐라 구성 | 46개 개별 데모 페이지, 카드별 Copy CSS, 실시간 튜닝 플레이그라운드 |
| **2. 레시피 CLI** | `cli/` → `transitions-dev` | `0.5.0` / `0.3.0` | 0 (165.5 KB) | 무료 35종 오프라인 복사, Pro 11종은 디바이스 로그인 후 API 다운로드 |
| **3. 에이전트 스킬** | `skills/` 3개 폴더, 1.4 MB | git 추출본 | 0, 순수 JS 및 CSS | `transitions-dev` 38개, `transitions-polish`, `transitions-ui-generation` 10개 변종 |
| **4. Motion Agent** | `agent/` → `transitions-agent` | `0.12.0` / `0.12.0` | 0 (240.8 KB) | 로컬 정적 스캔 0~100점, GitHub Action, Cloudflare Worker 자동 수정 및 원격 MCP |
| **5. Live Refine** | `refine/` → `transitions-refine` | `0.3.34` / `0.3.34` | 0 (722.0 KB) | 실행 중인 앱 HTML에 371 KB `/inject.js` 타임라인 주입 및 로컬 릴레이 `:7331` 구동 |

공학적 강점은 **공개 npm 패키지 4종(`transitions-dev`, `transitions-agent`, `transitions-refine`, 구버전 `transitions-pro`) 모두 `dependencies: null` 상태**라는 점입니다. Node 18 이상에 내장된 `fetch`, `node:http`, `node:test` 모듈만으로 모든 CLI와 정적 스캐너, 릴레이 서버를 구현해 `npx` 실행 시 수백 개의 하위 의존성을 내려받는 지연을 없애고 공급망 공격 표면을 줄였습니다.

## 표면별 레시피 수 불일치, npm 배포 지연, 비경쟁 이중 라이선스

저장소와 배포물을 대조해 보면 빠르게 확장된 프로젝트에서 흔히 생기는 문서 간 수치 불일치가 확인됩니다. README 첫 표만 보면 12개짜리 소규모 모음으로 오해하기 쉽고 원격 MCP 응답만 보면 52종 전체가 무료인 것처럼 보입니다.

*[그림] 그림 3. 문서, 저장소, npm, 원격 MCP를 직접 대조해 집계한 표면별 레시피 수(12~52)와 패키지 용량입니다.*

- **README.md 표 12종 대 본문 18종:** 상단 요약표에는 초기 12종만 남아 있고 본문 설명에는 `01-card-resize.md`부터 `18-texts-reveal.md`까지 18종이라 적혀 있으며 GitHub 저장소 소개는 43개 이상, 웹사이트 히어로는 48개 이상으로 표기합니다.
- **`cli/free/*.md` 35종 대 `skills/transitions-dev/` 38종:** 무료 CLI 패키지에 포함된 마크다운은 35종(총 236 KB, 순수 CSS 합계 56.2 KB)입니다. 스킬 디렉터리에는 `33-text-morph.md`, `34-text-swap-soft.md`, `35-donut-chart.md` 3종이 추가로 남아 있으나 `build/extract.mjs`가 현재 추출하는 대상은 레시피 35개와 `_root.css`, `SKILL.md`를 합친 37개 파일입니다.
- **`scripts/transitions-data.json` 및 `transitions/` 46종:** 무료 35종(React 인라인 스니펫 포함 30종)과 유료 Pro 11종(`confetti-burst`, `gooey-plus-menu`, `card-stack-hover`, `organic-shimmer`, `drag-drop-with-physics`, `image-open-tilt`, `spinner-to-check-morph`, `pro-gradient-text`, `delete-with-smoky-dissolve`, `image-generation-placeholder`, `get-pro-button`)으로 구성됩니다. 공개 저장소 내부에는 Pro 레시피의 실제 CSS나 React 소스가 들어 있지 않으며 `pro: true` 항목은 `css: 0`, `react: 0`으로 비워져 있습니다.
- **원격 MCP `list_recipes` 응답 52건:** 무인증 호출 결과 무료 41건과 Pro 11건을 합쳐 52건이 반환됐습니다. 무료 41건을 분해해 보면 핵심 33종에 URL 별칭 8개(`modal-open-close`, `dropdown-menu-morph`, `tooltip-open-close`, `toast-open-close`, `3d-tilt`, `input-clear-with-dissolve`, `skeleton-loader-and-reveal`, `matrix-dot-loader`)가 중복 색인돼 있고 최신 무료 레시피 2종(`to-do-reorder`, `magnetic-slider`)은 아직 Worker KV에 반영되지 않았습니다.
- **npm 패키지 배포 지연:** Git 저장소 내 `cli/package.json` 버전은 `0.5.0`이나 2026-12-07 기준 npm 레지스트리의 `transitions-dev@latest` 배포판은 `0.3.0`(165.5 KB, 36파일)에 머물러 있습니다.

### 도구는 MIT, 레시피와 스킬은 비경쟁 커스텀인 다중 라이선스

GitHub API 조회 시 저장소 라이선스가 `NOASSERTION (Other)`로 표시되는 이유는 루트 `LICENSE` 파일이 대상별로 세 구역으로 나뉘어 있기 때문입니다.

| 구역 | 대상 경로 | 라이선스 | 핵심 허용 및 제한 조건 |
| --- | --- | --- | --- |
| **도구 (Tooling)** | `agent/`, `cli/`, `cli-legacy/`, `refine/`, `build/`, `scripts/` | **MIT** | 자유로운 수정, 재배포, 상업적 이용 허용 |
| **트랜지션 및 스킬** | `transitions/`, `skills/`, 모든 CSS, React, TS 스니펫 | **비경쟁 커스텀** | 개인 및 상업 서비스 내 사용과 수정, 배포는 허용하되 **경쟁 트랜지션 라이브러리나 모션 팩, 애니메이션 키트 형태의 재배포 금지** |
| **유료 플랜 및 브랜드** | Pro 11종, 호스팅 자동 수정, 웹사이트 디자인 및 로고 | **상용 구독 / All Rights Reserved** | **법인 결제나 회사 경비 처리 시 월 12달러 개인 Pro 사용 불가, 월 59달러 5석 Business 플랜 필수**이며 상용 템플릿 및 UI 키트 판매 시 유료 플랜 유지와 출처 주석 보존 요구 |

요금제 구조도 `pro.html`과 `agent/worker/worker.mjs` 코드를 대조하면 세분돼 있습니다. 0달러 **Free** 등급은 무료 라이브러리와 스킬, 무제한 로컬 스캔, 월 10회(일 5회, 전체 월 2,000회 상한) Haiku 4.5 기반 호스팅 `polish` 수정, 웹 Builder 월 100크레딧을 제공합니다. 월 12달러부터 시작하는 개인용 **Pro** 등급은 Pro 레시피와 스킬 및 Builder 600크레딧을 열지만 호스팅 Motion Agent 한도는 Free와 동일한 월 10회 `polish`에 머뭅니다. 5석이 포함된 월 59달러 **Business** 등급부터 Sonnet 5 기반 `revamp` 모드와 월 200회 호스팅 수정이 열리며 자체 Anthropic API 키로 GitHub Actions 자동 수정(`transitions-fix-own-claude.yml`)을 운영하는 구성은 별도 **Enterprise** 계약 범위로 구분돼 있습니다.

## 다섯 서피스 직접 실행과 통합 프로브 정량 검증

Apple M4 Pro 환경에서 정적 쇼케이스와 실시간 플레이그라운드, 에이전트 적용 전후 비교 데모부터 차례로 실행해 동작을 확인했습니다.

### 1단계. 로컬 쇼케이스, 튜닝 플레이그라운드, 공유 모션 토큰 분석

```
python3 -m http.server 8765 --bind 127.0.0.1
```

별도 빌드나 패키지 설치 없이 정적 서버만으로 1초 이내에 `index.html`, `prototypes.html`, `example.html`이 구동됐습니다. 로컬 `127.0.0.1` 주소로 `index.html`을 열면 실제 배포 도메인에서는 숨겨진 제작자용 `Border beam · dev` 디버그 패널이 우측에 자동 표시되어 세부 슬라이더를 바로 조작할 수 있습니다.

*[그림] 그림 4. prototypes.html 튜닝 플레이그라운드 화면입니다. 카드 크기 전환, 숫자 등장, 배지 등의 duration, stagger, blur, cubic-bezier 값을 실시간 조정하고 Export 버튼으로 CSS 스니펫을 추출합니다.*

전체 레시피에 일관된 조작감을 부여하는 기준은 원본 10.4 KB, gzip 2.8 KB 크기의 `skills/transitions-dev/_root.css`에 정의된 **공유 모션 토큰 스케일**입니다. 임의의 초 단위 수치를 쓰는 대신 7단계 시간 토큰(`--duration-stagger: 40ms`, `micro: 80ms`, `quick: 150ms`, `fast: 250ms`, `medium: 350ms`, `slow: 400ms`, `very-slow: 500ms`)과 기본 감속 곡선인 `--ease-smooth-out: cubic-bezier(0.22, 1, 0.36, 1)`을 고정합니다. 특히 모달이나 드롭다운을 열 때 250ms, 닫을 때 150ms로 두어 **열림보다 닫힘을 빠르게 처리하는 비대칭 원칙**과 시작 크기를 `0.96~0.99` 범위로 절제하는 규칙이 레시피와 스캐너 전반에 공통 적용됩니다.

*[그림] 그림 5. example.html의 좌우 비교 데모이며 동일한 공유 모달과 권한 드롭다운에서 좌측 일반 AI 기본 출력과 우측 Transitions.dev 토큰 적용본의 기준점(transform-origin) 및 닫힘 속도 차이를 보여 줍니다.*

### 2단계. 무의존 UI 생성 연출 엔진 `transitions-ui-generation` 60fps 측정

저장소 내부에서 기술적 완성도가 가장 돋보인 모듈은 `skills/transitions-ui-generation/`입니다. 에이전트가 새 카드나 헤드라인, 이미지를 렌더링할 때 단순 회색 박스를 덮는 대신 **실제 DOM 요소의 경계 상자, 텍스트 줄 위치, SVG 아이콘, 폰트 글리프 외곽선, 이미지 픽셀 명도를 실시간으로 측정해 점선 와이어프레임과 모서리 핸들, 좌표 조준선, 하프톤 도트로 먼저 그린 뒤 스캔라인과 함께 실제 UI를 드러내는** 엔진입니다.

*[그림] 그림 6. demo.html의 Skeleton + generation texts 모드와 demo-transform.html의 transform 모핑 변종 실행 도중 캡처한 화면입니다.*

*[그림] 그림 7. demo-text.html의 실제 폰트 글리프 외곽선 점선 추적과 demo-editorial.html의 헤드라인, 본문, 사진 하프톤 동시 생성(auto 변종) 실행 화면입니다.*

외부 라이브러리 의존성이 전혀 없는 순수 ESM 및 CSS 구성이며 실측한 번들 용량과 Chromium 프레임 유지 성능은 다음과 같습니다.

- **번들 크기:** 컴포넌트용 1,454줄 `ui-generation.js`가 원본 119.2 KB, gzip 36.8 KB이고 `ui-generation.css`가 원본 6.9 KB, gzip 2.1 KB입니다. 헤드라인 및 이미지용 788줄 `text-image-generation.js`는 원본 54.4 KB, gzip 19.2 KB이고 CSS는 원본 3.7 KB, gzip 1.4 KB로 전체 합계는 **원본 184.2 KB, gzip 59.5 KB**입니다.
- **런타임 60fps 유지 성능:** `demo.html`의 기본 2,400ms `skeleton` 연출 구간에서 Chromium `requestAnimationFrame` 간격을 전수 기록한 결과 **총 145프레임 동안 평균 16.56 ms, p95 16.8 ms, 최대 16.8 ms, 22 ms 초과 드랍 프레임 0건**을 기록했습니다.
- **권장 적용 범위:** 내장 `SKILL.md` 지침도 명시하듯 연출 시간이 2.4초에 달하고 gzip 59.5 KB 스크립트가 추가되므로 일반 로딩 스피너나 120px 미만 소형 버튼, 일상적인 페이지 이동에 남발하면 사용성을 해칩니다. AI가 방금 생성한 결과 카드나 에디토리얼 히어로, 제품 시연 화면처럼 생성 순간을 강조할 위치에만 제한적으로 써야 합니다.

### 3단계. 빌드 추출기, CLI, 단위 테스트 43개, 정적 스캐너 및 원격 MCP 검증

이어서 터미널 도구 3종(`build/extract.mjs`, `transitions-dev` CLI, `transitions-agent` 스캐너 및 테스트)과 원격 MCP 엔드포인트를 순서대로 검증했습니다.

```
npm run build
node cli/bin/transitions-dev.mjs add modal --dir /tmp/probe-one
node cli/bin/transitions-dev.mjs add --free --dir /tmp/probe-all
node cli/bin/transitions-dev.mjs add confetti-burst --dir /tmp/probe-pro
cd agent && npm test
```

*[그림] 그림 8. Apple M4 Pro에서 실행한 npm run build 37개 파일 재생성, transitions-dev 무료 35종 복사 및 Pro 차단 확인, agent 단위 테스트 43건 통과(97.2 ms) 실제 출력입니다.*

세 도구 모두 오류 없이 동작했습니다. `npm run build` 실행 후 `index.html`에서 추출된 37개 파일은 기존 커밋본과 완전히 일치해 `git status` 변경분이 0건이었고, `transitions-dev add --free`는 로그인이나 외부 통신 없이 마크다운 35개(236 KB)를 즉시 복사했습니다. 유료 항목인 `confetti-burst` 요청은 `This is a Pro transition. Run transitions-dev login first.` 메시지와 함께 정상 차단됐고 `agent` 패키지의 내장 단위 테스트(`node --test`) 43건은 외부 러너 없이 **97~109 ms 만에 전원 통과**했습니다.

정적 스캐너의 검출력을 확인하기 위해 코딩 에이전트가 흔히 작성하는 결함 코드 모음인 `probe/before`(`:root { --slow-close: 1800ms }` 선언, `transition: all 0.45s ease` 남발, 트랜지션 없는 `<Modal>`, 즉시 바뀌는 호버 버튼, `1.4s linear` 토스트, `left 620ms` 탭 이동, `prefers-reduced-motion` 누락)를 작성해 `transitions-agent scan`을 실행한 뒤 `_root.css` 토큰과 `t-modal` 레시피 및 모션 축소 가드를 반영한 `probe/after`와 비교했습니다. 아울러 `https://api.transitions.dev/v1/agent/mcp` 원격 MCP 서버도 무인증 요청으로 직접 호출했습니다.

*[그림] 그림 9. 결함 프로브 앱에 transitions-agent scan을 실행해 수정 전 static 등급 42점 및 13건 검출 상태에서 수정 후 smooth 등급 100점 및 0건으로 개선한 결과와 원격 MCP(/v1/agent/mcp) 익명 호출 응답입니다.*

정적 스캐너는 단순 문자열 검색을 넘어 세 가지 구문 추론을 수행합니다.

1. **최대 깊이 8단계 CSS 변수 체인 추적:** `.dropdown-menu` 규칙이 참조한 `var(--slow-close)`를 프로젝트 전체 스타일시트에서 역추적해 선언 위치인 `styles.css:1`의 `1800ms` 과다 지연을 정확히 짚어냈습니다.
2. **`transition: all` 대체 대상 속성 자동 추론:** `.card` 기본 상태와 `.card:hover` 사이에 실제로 값이 변하는 속성인 `transform`만 계산해 `Replace it with ... transform` 형태로 구체적인 수정안을 제시합니다.
3. **UI 컴포넌트 역할별 규칙 대조:** React JSX, Tailwind 클래스, Framer Motion, 일반 CSS 선택자에서 모달, 토스트, 탭, 드롭다운, 아코디언 역할을 식별해 토스트 닫힘 모션 누락이나 탭의 레이아웃 속성 `left` 직접 애니메이션 같은 구조 결함(`recipe-mismatch`)과 비표준 시간값(`off-scale`)을 분리해 감점합니다.

원격 MCP 서버인 `https://api.transitions.dev/v1/agent/mcp`(프로토콜 버전 `2025-06-18`) 역시 별도 인증 헤더 없이 `initialize` 핸드셰이크와 4개 도구(`scan_instructions`, `fix_guidance`, `list_recipes`, `get_recipe`)를 담은 `tools/list`, 52건을 반환하는 `list_recipes`, 그리고 2,821 B 분량의 무료 `get_recipe("modal", "css")` 조회까지 모두 HTTP 200으로 즉시 응답했습니다. 유료 항목인 `confetti-burst` 조회 시에만 `isError: true`와 함께 Bearer 라이선스 키 입력을 안내했습니다.

### 4단계. `transitions-refine` 로컬 릴레이와 라이브 타임라인 구동

v0.3.34 버전인 `transitions-refine`은 [impeccable.style](2026-12-01-impeccable.html)의 라이브 편집 방식에서 착안해 실행 중인 웹 애플리케이션 하단에 도킹형 타임라인과 우측 패치 제안 패널을 주입하는 도구입니다. 로컬에서 `refine/server/relay.mjs`를 `7331` 포트로 기동하고 통합 프로브 HTML에 `<script type="module" src="http://127.0.0.1:7331/inject.js">` 태그를 추가해 Chromium에서 확인했습니다.

*[그림] 그림 10. 로컬 :7331 릴레이가 제공한 370.9 KB /inject.js가 테스트 페이지 하단에 마운트된 화면입니다. 선택한 #btn-resize 요소의 Background-Color 및 Transform 트랙과 가속 곡선 0.22, 1, 0.36, 1, 상단 Reset, Accept, Refine 버튼이 동작합니다.*

전달되는 `/inject.js` 번들 크기는 **379,808 B(370.9 KB)**였으며 비표준 `340ms ease` 버튼을 대상으로 `POST http://127.0.0.1:7331/jobs`에 결정론 모드(`mode: "deterministic"`) 요청을 보내자 100ms 폴링 주기를 포함해 **109.79 ms**(순수 서버 연산 10 ms 미만) 만에 `opacity`와 `transform` 가속 곡선을 `cubic-bezier(0.22, 1, 0.36, 1)`로 교정하는 JSON 패치 2건을 반환했습니다. 타임라인 막대를 드래그해 실제 DOM 인라인 `transition` 값을 즉시 덮어쓰고 눈으로 확인한 뒤 `Accept` 버튼으로 소스 반영을 넘기는 조작 흐름은 직관적이나 아래 보안 절에서 다루듯 기본 서버 설정에 심각한 노출 위험이 있습니다.

### 5단계. 6종 레시피 통합 프로브의 CDP 리플로, 모션 축소 접근성, 390px 검증

실제 화면에 여러 레시피를 함께 배치했을 때의 렌더링 부하를 측정하기 위해 `_root.css`와 무료 레시피 6종(`card-resize`, `menu-dropdown`, `modal`, `tabs-sliding`, `accordion`, `error-state-shake`)을 한 페이지에 결합한 통합 프로브를 구성하고 Chromium DevTools Protocol의 `Performance.getMetrics` API로 레이아웃 리플로 횟수와 프레임 간격을 계측했습니다.

*[그림] 그림 11. \_root.css와 무료 레시피 6종을 한 화면에 배치해 카드 확장, 드롭다운, 모달, 슬라이딩 탭, grid-template-rows 아코디언, 오류 입력창 흔들림을 구동한 프로브 화면입니다.*

| 측정 대상 레시피 | 애니메이션 CSS 속성 | CDP `LayoutCount` | `LayoutDuration` | rAF 평균 / p95 (ms) | 판정 |
| --- | --- | --- | --- | --- | --- |
| **Modal open/close (#06)** | `transform`, `opacity` | **0회** | 0.000 ms | 16.19 / 16.7 ms | 순수 GPU 컴포지터 합성 |
| **Menu dropdown (#05)** | `transform`, `opacity` | **0회** | 0.000 ms | 16.20 / 16.7 ms | 순수 GPU 컴포지터 합성 |
| **Card resize (#01)** | `width`, `height` | 총 26프레임 중 **20회** | 1.318 ms | 15.82 / 16.7 ms | 매 프레임 레이아웃 재계산 발생 |
| **Accordion (#21)** | `grid-template-rows`, `opacity` | 총 22프레임 중 **15회** | 3.440 ms | 16.23 / 16.7 ms | `max-height` 방식보다 자연스러우나 리플로 동반 |
| **UI Generation (`skeleton`)** | Canvas 및 DOM 오버레이, 2.4s | 해당 없음 | 해당 없음 | 16.56 / 16.8 ms (145f) | 22ms 초과 드랍 프레임 0건 |

정적 스캐너 점수와 실제 브라우저 렌더링 메트릭을 대조하면서 중요한 차이를 확인했습니다. 무료 레시피 35종 전체를 스크립트로 전수 검사한 결과 **`card-resize`, `plus-menu-morph`, `tabs-sliding` 3종은 `width`와 `height` 같은 레이아웃 속성을 직접 트랜지션**하며 실제로 1번 레시피인 `card-resize`는 300ms 동안 **20회의 브라우저 레이아웃 리플로**를 발생시켰습니다. 그럼에도 자체 레시피 5종을 포함한 페이지에 `transitions-agent scan`을 실행하면 `agent/lib/components.mjs`가 공식 `t-*` 클래스 훅을 예외 처리하고 `:hover` 상태의 레이아웃 변경만 감점하도록 짜여 있어 **100점(`smooth`, 지적 0건)**이 나옵니다. 단일 카드에서는 M4 Pro 기준 1.3 ms로 체감 지연이 없으나 수십 개 요소가 얽힌 복잡한 대시보드 그리드에서는 저사양 기기 프레임 저하를 유발할 수 있으므로 FLIP 기법이나 Motion의 `layout` 기능으로 대체할지 검토해야 합니다.

반면 **모션 축소 접근성(`prefers-reduced-motion`)과 390px 모바일 레이아웃 대응은 빠짐없이 적용돼 있었습니다.** 무료 레시피 마크다운 35종을 전수 검사한 결과 **35종 전부(100%)** `@media (prefers-reduced-motion: reduce)` 규칙을 포함하고 있었고 `ui-generation.js`와 `text-image-generation.js` 역시 런타임에 시스템 설정을 확인합니다. Chromium에서 `emulate_media(reduced_motion="reduce")`를 활성화하자 통합 프로브 내 6개 컴포넌트의 `transitionDuration`과 `animationDuration` 계산값이 기존 `0.15s~0.36s`에서 **모두 즉시 `0s`로 전환**됐으며 390px 모바일 너비에서도 공식 `transitions.dev` 메인 페이지와 프로브 앱 모두 가로 넘침 **0px**을 기록했습니다.

*[그림] 그림 12. 390px 모바일 너비 검증 화면입니다. 공식 transitions.dev 메인과 프로브 앱 모두 가로 넘침이 0px이며 prefers-reduced-motion: reduce 활성화 시 6종 레시피의 지속 시간이 모두 0s로 바뀝니다.*

## 보안 및 로컬 설정 경계 감사에서 확인한 3가지 위험

웹사이트에서 CSS 코드만 복사해 붙여 넣는 방식에는 보안 위험이 없습니다. 그러나 개발 장비 터미널에서 `transitions-refine`이나 `transitions-agent` CLI를 실행할 때는 아래 세 가지 동작을 사전에 통제해야 합니다.

*[그림] 그림 13. 소스 코드 감사와 로컬 재현으로 확인한 3대 주의점입니다. 특히 transitions-refine 릴레이의 전체 네트워크 바인딩과 CORS: \* 허용 및 전권 에이전트 자동 연결은 업무용 장비에서 각별히 주의해야 합니다.*

> **주의: 위험도 높음: `transitions-refine` 릴레이의 0.0.0.0 개방, `CORS: *`, 전권 에이전트 자동 연결**
>
> `refine/server/relay.mjs:1000` 코드는 호스트 주소를 지정하지 않은 채 기본 7331 포트로 `server.listen(PORT)`를 호출해 `0.0.0.0` 및 `::` 모든 네트워크 인터페이스에 열립니다. 동시에 `relay.mjs:733`에서 모든 응답에 `Access-Control-Allow-Origin: *` 헤더를 붙이고 별도 인증 토큰이나 `Origin` 검사를 수행하지 않습니다. 여기에 `refine/server/agent-resolve.mjs:32,45,54` 로직 때문에 검증 시 `PATH=/usr/bin:/bin`으로 환경변수를 비우고 띄웠음에도 `agent-resolve.mjs`가 하드코딩된 `~/.local/bin/claude` 바이너리를 직접 찾아내 `/health` 응답에 `"agentCmd": true, "agentLabel": "Claude Code"` 상태로 자동 연결했습니다. 작업 실행 시 스폰하는 명령도 Claude Code는 `claude -p --dangerously-skip-permissions`, Cursor는 `cursor-agent -p --trust --force`, Codex는 `codex exec --sandbox workspace-write --skip-git-repo-check -`입니다. 따라서 `transitions-refine live`를 켜 둔 동안 브라우저의 다른 외부 웹 탭이나 동일 무선망 기기가 `http://localhost:7331/jobs`로 `apply` 또는 `scan` 요청을 보내면 사용자 승인 없이 로컬 프로젝트에서 전권 에이전트가 실행될 수 있습니다.

> **주의: 위험도 중간: 읽기 전용 검사 명령인 `transitions-agent scan`의 홈 설정 무단 수정**
>
> `agent/bin/transitions-agent.mjs:88-114, 530`에 정의된 `maybeInstallSkill()` 함수는 기본 터미널 출력 모드로 `transitions-agent scan`을 실행할 때마다 동의 절차 없이 `~/.claude/skills/transitions-agent/SKILL.md` 파일을 생성하고 `~/.codex/AGENTS.md` 끝에 `<!-- transitions-agent:start -->` 블록을 추가합니다. 검증 과정에서 `CI=1` 환경변수를 지정했을 때도 대화형 가입 안내만 생략됐을 뿐 홈 디렉터리 파일 쓰기는 그대로 실행됐습니다(재현 확인 직후 원상 복구 완료). 소스 407행 주석에 `the react.doctor move`라 적혀 있는 의도된 동작이므로 이를 막으려면 실행 시 항상 `--json` 또는 `--md` 플래그를 붙이거나 `HOME=$(mktemp -d)` 임시 경로로 격리해야 합니다.

- **호스팅 자동 수정 시 소스 외부 전송 및 평문 토큰 저장:** `transitions-agent fix` 명령은 수정 대상 파일과 진단 내역을 최대 600 KB(`worker.mjs:38`)까지 원격 `api.transitions.dev/v1/agent/fix` Worker로 전송하며 해당 Worker가 외부 Anthropic API(`claude-haiku-4-5-20251001` 또는 `claude-sonnet-5`)를 호출합니다. 비공개 업무 코드는 원격 `fix` 대신 로컬 정적 `scan --json`과 자체 에이전트 조합으로 다루어야 하며 `transitions-dev login` 인증 정보가 `~/.transitions-dev.json`에 평문 저장되는 점과 공식 웹사이트의 GoatCounter 및 EU PostHog 탑재도 참고해야 합니다.

## 주요 웹 모션 및 애니메이션 대안 6종과의 비교

`transitions.dev`는 애니메이션 런타임 라이브러리, 소스 복사형 UI 스니펫, 에이전트용 정적 모션 린터 세 영역이 겹치는 지점에 위치합니다. 2026-12-07 시점 GitHub API와 npm 레지스트리에서 확인한 수치로 주요 대안 6종과 비교했습니다.

*[그림] 그림 14. 2026-12-07 GitHub API 및 npm 레지스트리 수치 기준 주요 웹 모션 대안 6종 비교표와 상황별 선택 기준입니다.*

| 도구 / 표준 | GitHub 스타 (2026-12-07) | 라이선스 | 패키지 / 번들 크기 | 구현 및 커스터마이징 방식 | 접근성 및 AI 에이전트 연동 |
| --- | --- | --- | --- | --- | --- |
| **Transitions.dev** | 스타 6,733 | 도구 MIT / 레시피 비경쟁 커스텀 | CSS 0.3~7.7 KB (UI-Gen 59.5 KB gz) | CSS 변수 토큰, 소스 복사, CLI, 라이브 Refine | RM 가드 35/35, 스킬 3종, 정적 스캐너, 원격 MCP |
| **Motion** (구 Framer Motion) | 스타 36,165 | **MIT** | npm 1.10 MB, 구 `framer-motion` 10.78 MB, 번들 약 2.3~30 KB gz | React 및 JS 선언형 스프링, `layoutId`, `AnimatePresence`, WAAPI | `<MotionConfig reducedMotion="user">`, 코딩 에이전트 학습 데이터가 가장 풍부 |
| **CSS View Transitions API** | W3C 웹 표준 | 무료 웹 표준 | **0 B**, 브라우저 내장 | `document.startViewTransition()` + `::view-transition-*` CSS | CSS 미디어쿼리 기본 연동, SPA 및 MPA 라우트 전환에 적합 |
| **GSAP** (Webflow) | 스타 31,959 | Standard 무료, 경쟁 도구 재배포 제한 | npm 6.27 MB, 코어 약 24 KB gz | 명령형 타임라인, ScrollTrigger, MorphSVG, Flip | `gsap.matchMedia()` 지원, 복합 시퀀스 및 스크롤 연동 표준 |
| **AutoAnimate** (FormKit) | 스타 14,003 | **MIT** | npm 74.4 KB (~2.2 KB gz) | 부모 요소 `useAutoAnimate()` 한 줄 선언 | 시스템 모션 축소 자동 반영, 프레임워크 무관 목록 추가/삭제/정렬 |
| **Magic UI** | 스타 24,062 | **MIT** | shadcn 방식 복사, Motion 및 Tailwind 의존 | React, Tailwind, Motion 기반 랜딩 및 시각 효과 컴포넌트 | `shadcn` CLI 설치 지원, 마케팅 및 히어로 영역 특화 |
| **Motion Primitives** | 스타 7,133 | **MIT** | 소스 복사 방식, Motion 및 Tailwind 의존 | React, Tailwind, Motion 기반 마이크로인터랙션 키트 | shadcn 레지스트리 호환, 순수 MIT 라이선스 React 스니펫 대안 |

프로젝트 성격에 따른 선택 기준은 여섯 갈래로 정리됩니다.

- **프레임워크 무관 순수 CSS 모션 규율과 CI 자동 점수 검사:** Vue, Svelte, 바닐라 HTML, React가 혼재된 환경에서 JS 런타임 추가 없이 `--duration-*`와 `--ease-smooth-out` 기준을 통일하고 PR마다 `transitions-agent scan --json --min-score 80` 정적 검사를 걸고자 할 때 **Transitions.dev**가 가장 알맞습니다.
- **중도 개입 가능한 물리 스프링, 드래그 제스처, 공유 요소 레이아웃 전환:** 순수 CSS만으로는 열리던 드로어를 손가락으로 다시 잡아채 되돌리는 속도 보존 물리 연산이나 서로 다른 DOM 노드 간 `layoutId` 모핑을 처리할 수 없으므로 React 제품 UI에서는 **Motion(MIT)**이 주력 선택지입니다.
- **추가 번들 0 B로 구현하는 페이지 및 뷰 전환:** 2024년 말 이후 갱신이 멈춘 스타 13,021개 `Barba.js` 같은 구형 래퍼 대신 브라우저 내장 **CSS View Transitions API**를 쓰는 편이 표준에 부합합니다.
- **별도 수치 조정 없는 목록 추가, 삭제, 재정렬 모션:** gzip 2.2 KB 크기에 훅 한 줄로 끝나는 **AutoAnimate(MIT)**가 가장 간편합니다.
- **복합 스크롤 연동 시퀀스와 정밀 SVG 모핑:** Webflow 인수 이후 플러그인 전체가 무료로 풀린 **GSAP**이 유리하나 경쟁 애니메이션 도구 제작 시 재배포를 제한하는 비-OSI 라이선스 조항은 Transitions.dev와 마찬가지로 유의해야 합니다.
- **React, Tailwind, Motion 스택 위의 순수 MIT 복사형 키트:** 스타 7,133개 **Motion Primitives**나 스타 24,062개 **Magic UI**가 기존 `shadcn` 워크플로와 라이선스 제약 없이 결합됩니다. 참고로 스타 5,286개 **Animate UI**는 별도 커스텀 라이선스를 확인해야 합니다.

## 장단점 및 미실측 범위 요약

### 장점

- **패키지 4종 모두 외부 런타임 의존성 0개:** `transitions-dev`, `transitions-agent`, `transitions-refine` 모두 무의존으로 동작해 설치가 가볍고 `agent` 단위 테스트 43건이 약 100 ms 만에 완료됩니다.
- **모호한 모션 감각의 정적 규칙화:** 자연스러운 움직임이라는 추상적인 목표를 7단계 시간 토큰, `0.22, 1, 0.36, 1` 곡선, 열기/닫기 비대칭 속도, `transition: all` 대체 속성 추론, CSS 변수 체인 역추적 코드로 구체화했습니다.
- **무료 레시피 전수 `prefers-reduced-motion` 내장 및 60fps `ui-generation`:** 무료 35종 모두 모션 축소 가드를 기본 포함하며 `ui-generation.js`가 외부 라이브러리 없이 145프레임 연속 무드랍 60fps 연출을 구현했습니다.
- **무인증 원격 MCP 즉시 연결:** 계정이나 API 키 없이도 `https://api.transitions.dev/v1/agent/mcp` 주소만으로 무료 레시피와 스캔 가이드를 에이전트에 연결할 수 있습니다.

### 한계와 미실측 범위

- **기본 네트워크 및 홈 설정 위생 취약:** `transitions-refine`의 `0.0.0.0:7331` 바인딩과 `CORS: *` 및 전권 에이전트 자동 연결, 그리고 기본 `transitions-agent scan`의 사용자 홈 설정 무동의 수정은 업무용 장비에서 보안 사고나 설정 오염을 일으킬 수 있습니다.
- **문서 수치와 배포판 버전 불일치:** README 표기 12종 및 18종, CLI 35종, 스킬 38종, 데이터 46종, 원격 MCP 52건으로 숫자가 제각각이고 npm의 `transitions-dev` 0.3.0이 Git 저장소 0.5.0보다 뒤처져 있습니다.
- **1번 대표 레시피의 레이아웃 리플로 미감점:** `card-resize`가 실행 중 20회의 레이아웃 재계산을 유발하지만 내장 정적 스캐너에서는 공식 클래스 예외 처리로 100점을 부여합니다.
- **계정 및 환경 제약으로 제외한 미실측 영역:** 유료 로그인 후 내려받는 Pro 레시피 11종 실제 소스 품질, 원격 `/v1/agent/fix` Worker가 생성하는 PR 품질(Haiku `polish` 대 Sonnet `revamp`), `transitions-refine`의 LLM 기반 `apply` 자동 파일 수정 정확도, 웹 Builder 크레딧 차감 체감, Safari 및 Firefox 교차 렌더링은 직접 실행하지 않았습니다.

## 실무 활용 방안

### 1. 프런트엔드 PR CI에 무비용 정적 모션 점수 게이트 추가, 직접 검증

PR 검사 단계에 `transitions-agent scan --json --min-score 75` 명령을 넣으면 외부 LLM API 키나 소스 전송, 홈 디렉터리 오염 없이 `transition: all` 남발, 1초 초과 지연 토큰, 즉시 튀는 호버, `prefers-reduced-motion` 누락을 0.2초 안에 걸러낼 수 있으며 프로브 실험에서 42점 대 100점 변별력을 확인했습니다.

### 2. 코딩 에이전트의 공통 모션 기준표로 `_root.css`와 무료 스킬 연결, 직접 검증

gzip 2.8 KB 크기의 `skills/transitions-dev/_root.css`를 프로젝트 전역 스타일시트에 등록하고 Claude Code나 Codex에 무료 스킬 또는 원격 MCP를 연결해 모달과 드롭다운, 아코디언 작성 시 `_root.css` 토큰과 `t-*` 클래스 규칙만 따르도록 지정하면 중구난방이던 `0.3s ease` 코드가 정돈됩니다.

### 3. AI 생성 결과 카드나 제품 시연 화면에 `ui-generation.js` 포인트 적용, 직접 검증

AI 요약 카드나 주요 히어로 섹션이 처음 렌더링되는 지점에 `generate(el, { mode: "skeleton" })` 또는 `variant: "text"` 호출을 일회성으로 적용하면 gzip 59.5 KB 무의존 스크립트로 60fps 생성 연출을 구현할 수 있습니다.

### 4. 격리된 로컬 환경에서 디자이너와 개발자 간 모션 수치 합의, 아이디어

네트워크가 차단된 로컬 환경에서 `REFINE_AUTO=0` 환경변수와 결정론 모드만으로 `transitions-refine`을 잠시 띄우면 디자이너와 FE 개발자가 실제 화면 위에서 타임라인 막대를 함께 조절하며 `--duration-*` 토큰 값을 확정하는 보조 도구로 쓸 수 있습니다(LLM 기반 `Accept` 반영은 미검증).

## 결론 및 안전 도입 원칙

`Transitions.dev`는 단순 CSS 스니펫 모음을 넘어 에이전트 개발 환경의 UI 모션을 공통 토큰, 스킬, 정적 스캐너, 원격 MCP, 라이브 타임라인 하나로 묶어낸 도구군입니다. 외부 의존성 없이 구현한 정적 분석기와 무료 레시피 전수 `prefers-reduced-motion` 내장, 60fps 무의존 `ui-generation` 엔진은 실무에 바로 참고할 만한 완성도를 보여 줍니다.

도입 시에는 MIT 도구와 비경쟁 커스텀 레시피로 나뉜 이중 라이선스 조건을 먼저 확인하고, 터미널 실행 시 `transitions-agent scan`에 항상 `--json`이나 `--md` 플래그를 붙여 홈 설정 수정을 막으며 `transitions-refine live`는 포트 노출과 전권 에이전트 스폰 위험 때문에 업무용 장비나 공용망에 상시 띄우지 않는 원칙을 지켜야 합니다.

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
| 라이선스 및 스타 | 도구 MIT 및 트랜지션과 스킬 비경쟁 커스텀, GitHub API 표기 `NOASSERTION`, 스타 6,733개, 포크 332개(2026-12-07 기준) |
| 임시 클론 용량 | 69 MB, 검증 완료 후 임시 디렉터리 전체 삭제 |
| 폴더 밖에 남은 파일 | 기본 `transitions-agent scan` 실행 시 자동 생성된 `~/.claude/skills/transitions-agent/SKILL.md` 및 `~/.codex/AGENTS.md` 추가 블록을 재현 확인 직후 원상 복구 및 삭제해 잔여 파일 없음 |
| 이미지 출처 및 라이선스 | 그림 1, 4, 5, 6, 7, 10은 `Jakubantalik/transitions.dev` 로컬 실행 화면 캡처(웹 디자인 All Rights Reserved, 툴링 MIT)이며 그림 2, 3, 8, 9, 11, 12, 13, 14는 직접 실행 로그와 통합 프로브 실측 데이터 기반 자체 제작 |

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
