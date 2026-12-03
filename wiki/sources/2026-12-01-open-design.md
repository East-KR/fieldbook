---
name: 2026-12-01-open-design
description: "원문 글: Open Design을 코드로 읽어 보니, 디자인 시스템은 파일 두 개이고 실제 작업은 내 Claude Code가 해요. Open Design(nexu-io/open-design)은 브리프를 받아 내 컴퓨터의 코딩 에이전트로 HTML 프로토타입·덱·이미지를 만드는 오픈소스 데스크톱 앱이에요. 이 글은 앱을 실행하지 않고 문서와 코드로 구조를 정리했어요."
metadata:
  type: "article"
  title: "Open Design을 코드로 읽어 보니, 디자인 시스템은 파일 두 개이고 실제 작업은 내 Claude Code가 해요"
  date: "2026-12-01"
  repo: "nexu-io/open-design"
  tags: ["AI×FE", "디자인 시스템", "MCP", "Claude Code", "문서 정리"]
  reading_minutes: 27
  byline: "2026년 12월 1일 읽는 데 27분 github.com/nexu-io/open-design 커밋 829d4c6 · package.json 0.27.3 · 릴리스 v0.27.2"
  human_page: "../../site/2026-12-01-open-design.html"
---

# Open Design을 코드로 읽어 보니, 디자인 시스템은 파일 두 개이고 실제 작업은 내 Claude Code가 해요

Open Design(nexu-io/open-design)은 브리프를 받아 내 컴퓨터의 코딩 에이전트로 HTML 프로토타입·덱·이미지를 만드는 오픈소스 데스크톱 앱이에요. 이 글은 앱을 실행하지 않고 문서와 코드로 구조를 정리했어요.

## 세 줄 요약

- Open Design은 Next.js 화면(또는 Electron 셸)과 로컬 데몬(Express + SQLite)으로 된 디자인 작업 공간이에요. 에이전트를 직접 만들지 않고, 내 PATH에 있는 Claude Code·Codex 같은 CLI를 프로젝트 폴더에서 띄워 HTML 파일을 쓰게 해요.
- 디자인 시스템은 `DESIGN.md`(글)와 `tokens.css`(CSS 변수 56개 계약) 두 파일이 중심이고, 데몬이 이것을 템플릿 `SKILL.md`, 'AI 티' 규칙(craft), 브리프와 합쳐 프롬프트 하나로 만들어요. 결과는 규칙 16개짜리 린트를 거쳐 샌드박스 iframe에 떠요.
- Claude Code와는 두 방향으로 붙어요. 앱이 `claude -p … --permission-mode bypassPermissions`로 띄우기도 하고, 다른 레포의 Claude Code가 `od mcp install claude`로 등록한 MCP 서버(도구 22개, 그중 쓰기 10개)로 앱을 부르기도 해요. 공식 빌드는 대화 내용까지 보내는 텔레메트리가 켜진 상태로 시작한다는 점도 알고 쓰세요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> Open Design은 DMG로 설치하는 데스크톱 앱이라 실행하면 화면에 GUI 창이 열리고, 레포가 약 3.5GB(GitHub 기준 3,661,282KB)라 통째로 받기도 부담스러웠어요. 실제로 무언가를 만들려면 Claude Code 같은 코딩 에이전트의 로그인이나 API 키도 필요해요. 그래서 `gh api`로 메타데이터를 보고, 문서와 핵심 소스 폴더만 얕은(blobless, sparse) 클론으로 받아 읽었어요. 앱, 데몬, `od` CLI, 설치 스크립트는 하나도 돌리지 않았어요. 화면 이미지는 레포의 공식 스크린샷이고, 공식 이미지가 없는 구조도 두 장은 코드를 보고 제가 그렸어요.

Fieldbook에서는 코딩 에이전트가 만든 화면을 디자인 쪽에서 다루는 도구를 여럿 써 봤어요. 있는 페이지에서 'AI가 만든 티'를 찾는 Impeccable, 새 페이지를 지을 때 그 티를 막는 Hallmark, 규칙과 검사기를 함께 주는 디자인 시스템 Astryx, 브랜드 토큰 표로 다이어그램을 그리는 diagram-design이에요. 모두 "에이전트에게 디자인 규칙을 어떻게 쥐여 주나"에 대한 서로 다른 답이었어요.

Open Design은 그 질문을 앱 하나로 묶었어요. 브리프를 받고, 디자인 시스템과 템플릿을 고르고, 코딩 에이전트에게 일을 시키고, 결과를 미리보기로 띄워요. 초기 스크린샷의 프로젝트 이름이 "Claude Design Open Source Alternative"였고, 2026년 4월 28일에 만든 레포가 12월 1일 기준 별 110,516개예요. 궁금했던 건 브리프가 프로토타입이 되는 과정, 디자인 시스템과 템플릿을 표현하는 파일, Claude Code·MCP와의 연결, 내 컴퓨터에 남는 것이었어요.

## 한마디로: 내 코딩 에이전트를 디자인 엔진으로 쓰는 로컬 작업 공간

README의 표현으로는 "에이전트를 배포하지 않는다(We don't ship an agent)"예요. PATH에 이미 있는 `claude`, `codex`, `cursor-agent` 같은 CLI가 디자인 엔진이고, Open Design은 그 위의 작업 공간이에요. 구조는 세 층이에요. 브라우저나 Electron 창에 뜨는 Next.js 16 화면, `/api/*`를 맡는 로컬 데몬(Node 24, Express, SSE, `better-sqlite3`), 그리고 데몬이 프로젝트 폴더를 작업 위치로 삼아 띄우는 에이전트 CLI예요. 문서에 따르면 런타임 정의는 27개이고 실제 실행 파일은 26종이에요. CLI가 없으면 API 키를 넣는 BYOK 경로나 자체 클라우드 모델 서비스(OpenDesign Cloud)를 쓸 수 있어요.

재료는 네 종류예요. 브랜드를 담는 디자인 시스템(`design-systems/`), 결과물의 틀인 디자인 템플릿(`design-templates/`), 에이전트가 일하며 쓰는 기능 스킬(`skills/`), 이것들을 작업 흐름으로 묶는 플러그인(`plugins/`)이고, 브랜드와 무관한 디자인 상식(`craft/`)이 따로 있어요. 모두 폴더와 마크다운이에요.

*[그림] Home 화면. 입력창에 브리프를 쓰고 Prototype 같은 칩으로 결과물 종류를 고르고, 아래에서 작업 폴더를 정해요. 출처: Open Design 공식 README(Product tour)*

## 문서와 코드로 살펴봤어요

기준은 2026년 12월 1일 07:40(UTC)의 커밋 `829d4c6`이에요. 루트의 `package.json`은 0.27.3이고, 최신 릴리스는 11월 19일의 v0.27.2예요. 읽은 문서는 README, `AGENTS.md`, `PRIVACY.md`, `docs/architecture.md`, `docs/agent-adapters.md`, `docs/skills-protocol.md`, `docs/design-systems.md`, `docs/modes.md`, `docs/prompt-composition.md`, `craft/`이고, 코드는 `apps/daemon/src`, `apps/packaged/src`, `packages/contracts/src`를 봤어요. 아래 결과 블록은 모두 `work/open-design/logs/`에 저장한 출력에서 옮겼어요.

### 레포를 다 받지 않고 필요한 폴더만 받았어요

트리와 커밋만 받고 파일 내용(blob)은 필요할 때 받는 클론을 만든 다음, 문서와 핵심 소스 폴더 17곳만 체크아웃했어요.

```
git clone --depth 1 --filter=blob:none --sparse --no-checkout \
  https://github.com/nexu-io/open-design repos/open-design
git sparse-checkout set --cone docs specs/current .claude-plugin templates craft
git sparse-checkout add apps/daemon/src packages/contracts/src design-systems/default …
```

*실행 결과*

```
$ git ls-tree -r --name-only HEAD | wc -l
   14312
$ du -sh . .git
 83M	.
 33M	.git
$ checked-out files
    1657

$ catalog counts (git ls-tree)
design-systems dirs with manifest.json: 152
design-templates with SKILL.md: 115
skills with SKILL.md: 169
craft md: 13
plugins/_official open-design.json: 479
```

파일 14,312개 중 1,657개, `.git`까지 83MB만 받았어요. 받지 않은 파일 몇 개는 `gh api`로 읽었어요.

### 브리프가 프로토타입이 되기까지

Home에서 브리프를 보내면 프로젝트(`kind: prototype` 등)가 생기고 요청이 `POST /api/chat`으로 데몬에 가요. `docs/architecture.md`에 따르면 데몬은 디자인 시스템, 주 스킬 또는 템플릿, 런타임을 정한 뒤 프로젝트 폴더를 작업 위치(cwd)로 에이전트를 띄우고, 출력을 SSE로 화면에 흘려요. 에이전트가 쓴 파일 중 미리볼 수 있는 것이 결과물이 돼요.

*[그림] 브리프에서 미리보기까지. 출처: Fieldbook이 그린 그림(커밋 829d4c6의 docs/architecture.md, docs/agent-adapters.md, apps/daemon/src/prompts/discovery.ts, lint-artifact.ts 기준)*

프롬프트는 데몬이 한 덩어리로 조립해요(`apps/daemon/src/prompts/system.ts`의 `composeSystemPrompt`). 맨 앞에 확인 질문과 계획 규칙(`discovery.ts`)이 오고, 그 뒤로 디자이너 역할 지침, `## Active design system`(DESIGN.md 본문), `## Active design system tokens`(tokens.css), 부품 목록, `## Active craft references`, `## Active skill`(템플릿의 SKILL.md), 플러그인 입력과 프로젝트 메타데이터가 붙어요. 스킬 폴더는 프롬프트에 통째로 넣지 않고 프로젝트 안 `.od-skills/<이름>-<해시>/`에 실제 복사본을 둔 뒤 경로만 알려 줘요. 에이전트가 필요할 때 `references/*.md`를 직접 열어 읽는 방식이에요.

에이전트가 받는 규칙은 세 개가 핵심이에요(`discovery.ts`). RULE 1은 "결과를 바꿀 만큼 중요한 게 비어 있을 때만" `<question-form>` 블록을 출력하고 턴을 끝내라는 거예요. 이 폼은 도구 호출이 아니라 에이전트가 쓰는 텍스트이고, 화면이 파싱해 입력 폼으로 그려요. 답은 다음 사용자 메시지로 돌아가요.

*[그림] 에이전트가 출력한 <question-form>을 화면이 폼으로 그린 모습. 2026년 4월 초기 버전 화면이에요. 출처: Open Design 레포 docs/screenshots*

RULE 2는 브랜드를 정하는 단계예요. 브랜드 가이드나 참고 사이트를 줬으면(Branch A) 에이전트가 CSS에서 실제 hex를 뽑아 색 토큰 6개, 글꼴 3종, 배치 규칙 몇 개를 `brand-spec.md`로 적고 한 문장으로 확인받아요. 주지 않았으면(Branch B) 활성 디자인 시스템을 따르고, 그것도 없으면 다섯 방향(editorial-monocle, modern-minimal 등) 중 하나를 에이전트가 스스로 골라요. 아래 초기 화면처럼 사용자에게 방향을 고르게 하던 때도 있었지만, 지금은 대안을 보여 달라고 할 때만 쓰는 선택 기능이에요(`docs/atoms.md`).

*[그림] 방향 고르기 카드. 색 견본 다섯 개와 글꼴 견본이 한 방향이에요. 2026년 4월 초기 버전 화면이고, 지금은 기본 흐름에서 묻지 않아요. 출처: Open Design 레포 docs/screenshots*

RULE 3은 계획이에요. 방향이 정해지면 첫 도구 호출은 `TodoWrite`이고, 화면이 이것을 실시간 할 일 카드로 보여 줘요. 프롬프트에 든 기본 계획은 9단계예요. DESIGN.md와 스킬 자료 읽기, 토큰을 `:root`에 묶기, 섹션 목록 짜기, 시드 템플릿 복사, 레이아웃 채우기, `[REPLACE]` 자리에 진짜 문구 넣기, 체크리스트(P0는 모두 통과), 5축 자기 비평(철학, 위계, 완성도, 구체성, 절제를 1~5점으로 매겨 3점 미만이면 고치기), 쓴 파일 요약이에요.

*[그림] 폼 답이 들어간 뒤 에이전트가 띄운 할 일 카드. 지금 버전은 이 목록을 실행 기록 안에 한 번만 보여 주고, 입력창 위에는 "N / M 단계" 알약만 둬요(AGENTS.md). 출처: Open Design 레포 docs/screenshots*

템플릿은 "처음부터 쓰지 말고 조립하라"고 시켜요. 기본 템플릿 `web-prototype`은 시드 `assets/template.html`, 섹션 골격 8개(`references/layouts.md`), 점검표(`references/checklist.md`)로 되어 있어요.

파일이 써지면 데몬이 `lint-artifact.ts`로 결과를 검사해요. 규칙은 16개(P0 10, P1 5, P2 1)이고, 결과는 화면의 배지와 에이전트에게 보내는 시스템 알림 두 곳으로 가요. `craft/README.md`에 따르면 P0에 걸려도 저장을 막지는 않아요. 미리보기는 샌드박스 iframe이고, 댓글·직접 편집·트윅 같은 기능은 `srcdoc`으로 띄울 때만 붙어요. 내보내기는 HTML(인라인), PDF, PPTX, ZIP, Markdown이에요.

*[그림] 에이전트가 쓴 index.html이 미리보기 창에 뜬 모습(10장짜리 덱의 표지). 개인 경로가 보이는 왼쪽 대화 창은 잘라 냈어요. 2026년 4월 초기 버전 화면이에요. 출처: Open Design 레포 docs/screenshots*

여기까지가 문서에 자세히 적힌 기존(legacy) 프롬프트 경로예요. `docs/prompt-composition.md`에 따르면 프롬프트 구현이 하나 더 있어요. 플러그인 `od-next-strategy`의 "OD Next" 경로가 기본으로 켜져 있고, 조건(사용자가 시나리오를 직접 고르지 않은 프로젝트 등)이 맞으면 그쪽으로 가요. OD Next 프로토타입 지침은 "주 HTML을 디스크에 쓰는 것이 곧 납품"이라며 두 번째 패스를 하지 말라고 해요. 그래서 질문·비평 단계는 실행마다 다를 수 있어요.

### 디자인 시스템은 DESIGN.md와 tokens.css예요

디자인 시스템 하나는 폴더 하나예요. 최소 모양은 파일 세 개예요(`docs/design-systems.md`).

```
design-systems/<slug>/
├── manifest.json  ← 목록 정보, 출처, 선언한 파일 경로
├── DESIGN.md      ← 에이전트가 읽는 디자인 설명(글)
└── tokens.css     ← CSS 변수로 컴파일한 토큰(계약)
```

`DESIGN.md`는 분위기, 색의 역할, 글꼴, 간격, 부품, 움직임, 접근성, 하지 말 것을 글로 설명해요(H2 제목 7개 이상). `tokens.css`는 그 결정을 `:root`의 CSS 변수로 옮긴 것이고, 공통 이름표는 `packages/contracts/src/design-systems/token-schema.ts`의 `TOKEN_SCHEMA`가 정해요.

*실행 결과*

```
$ token-schema.ts TOKEN_SCHEMA layers
      8 layer: "A1-identity"
     18 layer: "A1-structure"
     26 layer: "A2"
      4 layer: "B-slot"
total: 56
```

모든 브랜드가 같은 이름 56개(`--bg`, `--accent`, `--font-display`, `--space-4`, `--radius-md` 등)를 채우니, 디자인 시스템을 바꾸면 다음 결과물은 같은 변수에 다른 값이 들어가요.

프롬프트에서는 두 파일이 다르게 다뤄져요. DESIGN.md는 "색, 글꼴, 간격, 부품 규칙의 기준이니 팔레트 밖 토큰을 만들지 말라"는 머리말과 함께 들어가고, tokens.css는 "이 `:root { … }` 블록을 결과물의 첫 `<style>`에 그대로 붙여 넣고, 이 블록 밖에 raw hex를 쓰지 말라"는 지시와 함께 들어가요. 린트의 `raw-hex`(P1, `:root` 밖 hex가 12개를 넘으면)가 이것을 확인해요.

더 풍부한 패키지는 `USAGE.md`, 부품 견본 `components.html`과 거기서 뽑은 목록, `design-tokens.json`, `tailwind-v4.css`, `preview/`, 근거를 담은 `source/`를 더해요(기본 시스템 "Neutral Modern"이 이 모양). 프롬프트에는 DESIGN.md, tokens.css, 부품 목록만 넣고, 나머지는 에이전트가 `od tools design-systems read`로 필요할 때 꺼내 읽어요.

*[그림] 디자인 시스템 2.0 추출기의 이전·이후 비교. 가져온 토큰을 고정된 TOKEN\_SCHEMA로 정리하고 근거와 점수(needs-rebuild 17/100 등)를 남겨요. 출처: Open Design 레포 specs/current/design-system-2-backfill-plan.md의 그림(위쪽만 잘라 씀)*

번들 카탈로그에는 Stripe, Linear, Vercel, Apple, Notion처럼 실제 서비스 브랜드를 본뜬 시스템이 많아요. README에 따르면 그중 70개가 `VoltAgent/awesome-design-md`에서 왔고, 57개는 `bergside/awesome-design-skills`의 디자인 스킬이에요. 내 브랜드를 쓰려면 `design-systems/<brand>/`에 패키지를 넣거나, 브랜드 스크린샷·URL을 주고 에이전트에게 DESIGN.md를 만들게 해요(README).

브랜드와 무관한 규칙 묶음 `craft/`(규칙 파일 11개)는 스킬이 `od.craft.requires: [typography, color, anti-ai-slop]`처럼 필요한 것만 받아요. 값은 브랜드를 따르고 자간, 강조색 남용 상한, 'AI 티' 패턴은 craft를 따라요. refero\_skill(MIT)을 고쳐 쓴 `craft/anti-ai-slop.md`는 P0 "일곱 가지 죄"로 Tailwind 인디고 강조색, 보라→파랑 히어로 그라데이션, 이모지 아이콘, 세리프로 묶었는데 Inter로 쓴 제목, 왼쪽 색 막대 둥근 카드, 지어낸 지표("10× faster"), 채우기 문구를 들어요.

### 템플릿, 스킬, 플러그인은 이렇게 나뉘어요

디자인 템플릿과 기능 스킬은 둘 다 Claude Code의 `SKILL.md` 형식을 그대로 쓰고, 머리말에 `od:` 확장을 더해요. 예를 들어 `web-prototype`의 머리말은 이래요.

```
od:
  mode: prototype
  platform: desktop
  scenario: design
  preview:
    type: html
    entry: index.html
  design_system:
    requires: true
    sections: [color, typography, layout, components]
```

`od.mode`로 분류하고, `design_system.requires`로 디자인 시스템을 합칠지, `od.critique.policy`로 비평 패널을 켤지 정해요. `od:`가 없는 일반 Claude Code 스킬도 기본값으로 그대로 들어와요. 렌더링 틀은 `design-templates/`(115개), 일하며 부르는 기능은 `skills/`(169개)로 나뉘고, 사용자 폴더에 같은 이름을 넣으면 번들 것을 덮어요.

플러그인은 `open-design.json`이 중심인 폴더예요. 단계(`od.pipeline.stages`)마다 "원자(atom)"를 나열하고, 필요한 권한(`od.capabilities`)과 입력(`od.inputs`)을 적어요. README에 따르면 제한 설치는 기본으로 `prompt:inject`만 허락해요. Home의 자유 입력을 받는 기본 플러그인 `od-default`의 파이프라인이 브리프→프로토타입 흐름을 가장 짧게 보여 줘요.

*실행 결과*

```
$ od-default open-design.json pipeline
{"stages": [{"id": "discovery", "atoms": ["discovery-question-form"]}, {"id": "plan", "atoms": ["direction-picker", "todo-write"]}, {"id": "generate", "atoms": ["file-write", "media-image", "media-video", "media-audio", "live-artifact"]}, {"id": "critique", "atoms": ["critique-theater"], "repeat": true, "until": "critique.score>=4 || iterations>=3"}]}
['prompt:inject', 'pipeline:*', 'media:image', 'media:video', 'media:audio', 'fs:write']
{'craft': ['typography', 'color', 'anti-ai-slop'], 'skills': [{'path': './SKILL.md'}]}
```

질문 → 계획 → 생성 → 비평을 점수가 4 이상이거나 세 번 돌 때까지 반복해요. 비평의 `critique-theater`(화면 이름 Design Jury)는 문서에 따르면 같은 세션 안에서 다섯 역할(디자이너, 비평가, 브랜드, 접근성, 카피)이 점수를 매겨 10점 만점 8.0을 넘으면 내보내요. 기본으로 켜지는지는 롤아웃 단계에 달려 있다고만 적혀 있어요.

### Claude Code와는 두 방향으로 붙어요

*[그림] Claude Code와 붙는 두 방향. A는 앱이 엔진으로 쓰는 경우, B는 내 작업 중인 Claude Code가 MCP로 앱을 부르는 경우예요. 출처: Fieldbook이 그린 그림(커밋 829d4c6의 README, mcp.ts, mcp-agent-install.ts, runtimes/defs/claude.ts 기준)*

**A. 앱이 Claude Code를 띄울 때.** 런타임 정의는 데이터 객체 하나예요(`apps/daemon/src/runtimes/defs/claude.ts`). 데몬은 PATH에서 `claude`를 찾아 버전을 확인하고, 실행할 때 이렇게 띄워요.

*실행 결과*

```
$ claude runtime args (runtimes/defs/claude.ts)
      const args = ['-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose'];
      args.push('--permission-mode', 'bypassPermissions');
```

프롬프트는 JSONL `user` 메시지로 표준 입력에 쓰고, 실행 중에 사용자가 말을 더 얹을 수 있게(`POST /api/runs/:id/steer`) 턴이 끝날 때까지 입력을 열어 둬요. 실행 전에는 사용자가 등록한 외부 MCP 서버를 프로젝트 폴더의 `.mcp.json`에 써 둬요. Claude Code가 시작할 때 그 파일을 읽기 때문이에요.

눈여겨볼 건 `--permission-mode bypassPermissions`예요. `docs/agent-adapters.md` 10절에 따르면 Claude는 `bypassPermissions`, Cursor는 `--force`, Copilot은 `--allow-all-tools`, Qoder·Trae는 `--yolo`처럼 묻지 않는 모드로 띄워요(Codex는 `workspace-write`). 같은 절은 "프로젝트 cwd는 실행 위치일 뿐 Open Design의 샌드박스가 아니"며 "신뢰하는 에이전트 실행으로 다루라"고 적어요. 폴더 가져오기(`POST /api/import/folder`)로 내 레포를 프로젝트로 만들면 그 폴더가 그대로 작업 위치가 돼요.

**B. Claude Code가 앱을 부를 때.** 다른 레포에서 일하던 Claude Code가 Open Design 프로젝트의 파일을 읽거나 새 디자인을 시키게 하는 길이에요. README가 안내하는 명령은 한 줄이에요(이번에는 실행하지 않았어요).

```
od mcp install claude --print   # 무엇을 바꿀지 보기만
od mcp install claude           # 등록
od mcp install claude --uninstall
```

코드를 보면 Claude Code 설정 파일을 직접 고치지 않고 Claude Code 자신의 명령을 불러요(`mcp-agent-install.ts`).

*실행 결과*

```
    case 'claude':
      return {
        kind: 'cli',
        slug,
        bin: 'claude',
        addArgv: [
          'mcp', 'add', '--scope', 'user',
          serverName,
          ...envFlags(spec.env, '-e'),
          '--', spec.command, ...spec.args,
        ],
```

즉 `claude mcp add --scope user open-design -e OD_DATA_DIR=<데이터 폴더> -- <node> <cli.js> mcp`가 돼서 모든 프로젝트에 보이는 사용자 범위로 등록돼요. 대상 17종 중 Cursor·Copilot 등 열 곳은 JSON 설정에 한 항목을 병합하고, 형식을 확인하지 못한 pi, hermes, vibe에는 쓰지 않고 스니펫만 보여 줘요. 레포의 `.claude-plugin/marketplace.json`으로 Claude Code 플러그인처럼 넣는 길도 있어요.

macOS에서는 `od`가 시스템 명령 `/usr/bin/od`(8진수 덤프)와 이름이 겹쳐서, README는 DMG 사용자에게 앱의 Settings → MCP server에서 절대 경로가 든 스니펫을 복사하라고 해요.

MCP 서버 `od mcp`는 상태 없이 모든 도구 호출을 데몬 HTTP로 넘겨요. 도구는 22개예요.

*실행 결과*

```
$ awk TOOL_DEFS mcp.ts | name + annotations
'collect_brief' ...WRITE_ANNOTATIONS
'confirm_brief' ...WRITE_ANNOTATIONS
'list_projects' ...READ_ANNOTATIONS
'get_active_context' ...READ_ANNOTATIONS
'get_artifact' ...READ_ANNOTATIONS
…
'create_artifact' ...WRITE_ANNOTATIONS
'write_file' ...WRITE_ANNOTATIONS
'delete_file' ...WRITE_ANNOTATIONS destructiveHint: true
'delete_project' ...WRITE_ANNOTATIONS destructiveHint: true
'create_project' ...WRITE_ANNOTATIONS
…
'start_run' ...WRITE_ANNOTATIONS
'get_run' ...READ_ANNOTATIONS
'cancel_run' ...WRITE_ANNOTATIONS
'list_agents' ...READ_ANNOTATIONS
```

읽기 12개, 쓰기 10개예요. 쓰기 쪽에는 파일 쓰기·지우기, 프로젝트 지우기(`confirm: true`를 꼭 요구해요), 새 실행 시작이 있어요. 외부 에이전트는 `start_run`으로 일을 맡기고(데몬이 A 방식으로 자기 에이전트를 띄움) `get_run`으로 `previewUrl`을 받아요. 디자인 시스템은 리소스 `od://design-systems/<id>/DESIGN.md`로 읽고, 프로젝트를 생략하면 최근 5분 안에 화면에서 보던 "활성 프로젝트"를 써요.

문서와 코드가 다른 곳이 하나 있어요. README의 보안 설명은 "Read-only by default"라고 하는데, 커밋 829d4c6의 `mcp.ts`는 쓰기 도구 10개를 조건 없이 목록에 내놓아요. 도구 정의 위 주석("Every tool here is a read …")도 쓰기 도구가 생기기 전 내용으로 보여요(추정).

### 내 컴퓨터에 남는 것

`AGENTS.md`는 데이터 경로를 문서에 구체적으로 적지 말라는 규칙을 두고 있어서, 아래는 코드에서 읽은 내용이에요. 데몬은 시작할 때 `OD_DATA_DIR`을 한 번 풀어 `RUNTIME_DATA_DIR`로 쓰고, 데몬이 가진 데이터는 모두 그 아래에 둬요. 소스에서 돌리면 기본값은 레포 안 `.od/`예요(`daemon-paths.ts`). 데스크톱 앱은 Electron `userData` 아래 `namespaces/<namespace>/data`를 쓰는데, 제품 이름이 "Open Design"이고 기본 namespace가 `default`라서 macOS에서는 `~/Library/Application Support/Open Design/namespaces/default/data`쯤으로 보여요(추정, 채널에 따라 앱 폴더 이름이 달라요).

| 무엇 | 어디(데이터 폴더 기준) | 코드에서 본 것 |
| --- | --- | --- |
| 프로젝트·대화·메시지·탭·댓글 등 | `app.sqlite` | 테이블 20개(`projects`, `conversations`, `messages`, `preview_comments`, `templates` …) |
| 프로젝트 파일 | `projects/<id>/` | 에이전트 작업 위치. `.od-skills/` 복사본, `.mcp.json`, `brand-spec.md`도 여기 생겨요. 가져온 폴더 프로젝트는 원래 폴더(`metadata.baseDir`)를 그대로 씀 |
| 결과물·실행 기록 | `artifacts/`, `critique-artifacts/`, `runs/` | 실행마다 `runs/<run id>` |
| 내가 더한 재료 | `skills/`, `design-systems/`, `design-templates/`, `brands/`, `library/` | 같은 이름이면 번들보다 먼저 읽힘 |
| 플러그인 | `od-plugin-lock.json`, `plugin-asset-cache/` |  |
| 메모리 | `memory/` | 마크다운 메모리 트리, 다음 실행 프롬프트에 들어감 |
| 앱 설정·텔레메트리 선택 | `app-config.json` | 새 설치 기본값 `telemetry: { metrics: true, content: true }` |
| 미디어 공급자 키 | `media-config.json` | `providers.*.apiKey`를 JSON 평문으로 씀, 권한 지정 없음 |
| MCP OAuth 토큰 | `mcp-tokens.json` | `chmod 0600` |
| 웹 화면 설정 | 브라우저 localStorage `open-design:config` | 저장 전에 에이전트 CLI용 비밀 환경변수 4종을 지움. BYOK `apiKey` 칸이 남는지는 확인하지 못함 |
| 데이터 폴더 밖 | Claude Code 사용자 설정 | `od mcp install claude`를 실행했을 때만(`--scope user`) |

데스크톱 앱은 같은 namespace 폴더 아래 `cache/`, `logs/`, `updates/`, `user-data/`도 만들어요. 화면의 Template 탭에 뜨는 것은 번들 템플릿이 아니라 내가 Share로 저장한 프로젝트예요(`docs/modes.md`).

## 읽어 보니

### 좋았던 점

- 재료가 전부 폴더와 마크다운이에요. 디자인 시스템, 템플릿, 스킬, 'AI 티' 규칙, 프롬프트 지침까지 열어 보고 고칠 수 있어서, 결과가 왜 그렇게 나왔는지 따라갈 수 있어요.
- DESIGN.md(글)와 tokens.css(56개 변수 계약)를 나눈 설계가 실용적이에요. 사람이 읽는 설명과 에이전트가 복사하는 값을 따로 두고, 린트(`raw-hex`)로 계약을 지켰는지 확인해요.
- "묻는 건 결과가 갈릴 때만", "계획은 TodoWrite로 보이게", "시드를 복사해 조립"처럼 에이전트 행동 규칙이 구체적이에요. 다른 프로젝트의 에이전트 지침을 쓸 때 참고하기 좋아요.
- MCP 설치기가 Claude Code 설정 파일을 직접 고치지 않고 `claude mcp add`를 부르고, 형식을 모르는 에이전트에는 쓰지 않고 스니펫만 보여 주는 점이 조심스러워요. `--print`로 먼저 볼 수 있어요.
- 개발 문서가 솔직해요. `docs/prompt-composition.md`는 두 프롬프트 경로가 어긋난 곳과, 한쪽만 고쳐 두 번째 PR이 필요했던 사례(#7568, #7651)를 그대로 적어 둬요.

### 아쉬웠던 점

- 프롬프트 경로가 둘이라 같은 브리프라도 실행마다 질문·비평 단계가 다를 수 있어요. 문서가 자세히 설명하는 쪽은 기존 경로인데 기본은 OD Next예요.
- 숫자가 문서마다 조금씩 달라요. 디자인 시스템은 README 151개, 트리 152개, Claude 플러그인 설명 150개예요.
- README는 기존 코드베이스를 브랜드 규격으로 다시 만드는 기능을 앞에 내세우지만, 같은 README의 로드맵에는 그 플러그인("Refresh-existing-codebase plugin")이 아직 체크되지 않았어요.
- 한국어는 덜 챙겼어요. MCP `collect_brief`의 언어는 en, zh-CN, zh-TW, ja이고 나머지는 영어로 대체돼요. `craft/typography.md`의 CJK 규칙(제목 줄 간격 1.3~1.4, 음수 자간 금지)은 중국어 예시 중심이고, 기본 시스템 글꼴은 `"Inter", -apple-system, system-ui`예요. `word-break: keep-all`은 OD Next 프로토타입의 짧은 라벨용 `.od-keep` 클래스에만 보였어요.
- 카탈로그의 상당수가 실제 회사 브랜드를 본뜬 시스템이라, 사내에서 쓰려면 결국 우리 DESIGN.md를 새로 써야 해요.

> **주의: 쓰기 전에 알아 둘 점**
>
> 첫째, 앱이 띄우는 Claude Code는 `--permission-mode bypassPermissions`로 돌아요. 작업 폴더로 내 레포를 고르면 그 레포 안에서 승인 없이 파일을 쓰고 명령을 실행할 수 있어요. 둘째, `PRIVACY.md`에 따르면 텔레메트리 주소가 설정된 공식 빌드에서는 제품 분석이 기본으로 켜져 있고(첫 실행 배너에서 Don't share로 끔), 코드(`app-config.ts`)의 새 설치 기본값은 `metrics: true, content: true`예요. content 채널은 프롬프트, 응답, 도구 입출력을 잘라내고 걸러서 Langfuse로 보내요. 코드 주석은 배너가 뜨기 전 이벤트를 놓치지 않으려고 기본값을 켰다고 설명해요. 안전·안정성 텔레메트리는 끌 수 없어요. 셋째, MCP 서버에는 파일·프로젝트를 지우는 도구가 있어요. 넷째, 미디어 생성 키는 평문 JSON(`media-config.json`)에 저장되고, 키가 없으면 데몬이 `~/.codex/auth.json`의 `OPENAI_API_KEY`와 `~/.hermes/auth.json`의 xAI 토큰을 빌려 써요(sandbox 모드에서는 안 함).

## Fieldbook에서 써 본 도구들과 견주면

아래 표에서 Open Design 칸은 문서와 코드로 본 것이고, 나머지 네 칸은 Fieldbook에서 직접 돌려 본 결과예요. 같은 조건에서 나란히 돌린 비교는 아니에요.

|  | 디자인 규칙을 주는 방식 | 검사 | 만드는 것 | 에이전트와 연결 |
| --- | --- | --- | --- | --- |
| **Open Design** | `DESIGN.md` + `tokens.css`(56개 변수) + craft 규칙 | 린트 16개(P0 10), 5축 자기 비평, Design Jury | 단일 HTML 프로토타입·덱·미디어 | 앱이 CLI를 띄움 + MCP 22개 도구 |
| Impeccable | DESIGN.md 앞머리(colors, typography, rounded)를 허용 목록으로 | Rust 탐지기 규칙 62개(slop 31) | 기존 페이지를 다듬는 명령 24개 | 스킬 + 에디트 훅 |
| Hallmark | 테마 50개가 `tokens.css`·`base.css`를 씀, 루트 `design.md`가 있으면 따름 | Floor 16개, `sloplint` 게이트 105개, 서브에이전트 리뷰 | 새 마케팅 페이지 | 스킬 + 에디트 훅 |
| Astryx | React 컴포넌트 174개 + 테마(CSS 변수) + AGENTS.md 규칙 | `doctor --built` | 실제 React 앱 코드 | CLI + MCP 서버 |
| diagram-design | 역할 토큰 표(paper, ink, accent …) | 대비·좌표 검사 스크립트 | HTML 한 장짜리 SVG 다이어그램 | 스킬 + MCP 도구 3개 |

**Impeccable·Hallmark와는 'AI 티' 정의가 겹쳐요.** 보라-파랑 그라데이션과 이모지 아이콘은 세 도구가 모두 문제로 보고, 왼쪽 색 막대 카드는 Impeccable과, 지어낸 숫자는 Hallmark와 겹쳐요. 차이는 끼어드는 위치예요. Impeccable은 이미 있는 페이지를 검사하고, Hallmark는 새 페이지를 지을 때 막고, Open Design은 자기가 띄운 에이전트의 생성 루프 안에서 린트 결과를 에이전트에게 돌려보내요(저장은 막지 않아요). 재미있는 어긋남도 있어요. Impeccable은 Inter를 `overused-font`로 잡는데, Open Design의 기본 시스템 "Neutral Modern"은 제목과 본문 모두 Inter예요. Open Design의 `sans-display` 규칙은 시드가 세리프를 묶었을 때만 Inter 제목을 잡아요.

**DESIGN.md라는 이름은 같아도 모양이 달라요.** Impeccable은 앞머리 값을 허용 목록으로 읽고, Hallmark는 루트에 `design.md`가 있으면 테마 뽑기를 건너뛰고, Open Design은 글(DESIGN.md)과 값(tokens.css)을 나눠요. 셋을 같이 쓰려면 형식부터 맞춰야 해요.

**Astryx와는 결과물의 층이 달라요.** Astryx는 실제 React 컴포넌트와 `doctor`로 제품 코드를 만들게 하고, Open Design은 디자인 시스템을 글·토큰·견본 HTML로 주고 결과도 HTML 프로토타입이에요. README도 결과를 Claude Code나 Cursor에 넘겨 React로 바꾸라고 안내해요.

**diagram-design과는 토큰을 결과물에 굽는 방식이 닮았어요.** diagram-design은 HTML에 hex를 인라인해 브랜드를 바꾸면 다시 생성해야 했는데, Open Design도 `:root` 블록을 결과물에 그대로 붙여 넣게 하니 이미 만든 결과물은 디자인 시스템을 바꿔도 그대로일 것으로 보여요(추정).

## 어디에 써먹을 수 있을까

아래는 모두 해 보지 않은 아이디어예요.

### 사내 디자인 시스템을 DESIGN.md + tokens.css로 정리해 to-be 시안 받기

레거시 화면을 새 스택으로 옮길 때, to-be 디자인 규칙을 Open Design 패키지 모양(`manifest.json`, `DESIGN.md`, `tokens.css`, `USAGE.md`)으로 적어 두면 에이전트가 시안을 그 토큰으로만 만들게 할 수 있어요. 56개 변수 이름표는 우리 토큰에 빠진 칸(포커스 링, 섹션 간격, 움직임 시간 등)을 찾는 점검표로도 쓸 수 있어요. 앱을 쓰지 않아도 이 파일 구성은 다른 에이전트에게 그대로 줄 수 있어요.

### Claude Code에서 MCP로 시안의 토큰과 HTML을 읽어 실제 구현하기

시안은 Open Design에서 만들고, 실제 React 구현은 작업 레포의 Claude Code가 `get_artifact`로 시안 파일을 한 번에 받아 진행하는 흐름이에요. 컴포넌트는 Astryx 같은 디자인 시스템이나 사내 라이브러리로 바꾸고 토큰만 가져오는 식이에요. 쓰기·지우기 도구가 열려 있으니 Claude Code 쪽 MCP 권한을 읽기 위주로 묶어 두는 게 좋아요.

### 'AI 티' 규칙 세 벌을 같은 페이지에 돌려 보기

Open Design의 `lint-artifact.ts`(16개), Impeccable 탐지기(62개), Hallmark `sloplint`(105개)를 같은 HTML에 돌리면 정의가 어디서 겹치고 갈리는지 숫자로 볼 수 있어요. `lint-artifact.ts`는 데몬 안 모듈이라 따로 떼어 부르는 방법부터 찾아야 해요.

### 한국어 화면 규칙을 craft 파일로 더하기

`craft/`는 스킬이 필요한 파일만 골라 받는 구조라, 한국어 제목 줄바꿈(`word-break: keep-all`), 한글 글꼴 토큰, 한영 혼용 자간 같은 규칙을 `craft/korean.md`처럼 하나 더하면 모든 템플릿에 붙일 수 있어요. Hallmark에서 한국어 제목이 단어 중간에서 끊겼던 문제를 생성 단계에서 막는 방법이에요.

## 마치며

Open Design은 에이전트를 만들지 않고 에이전트에게 줄 재료와 작업대를 만드는 쪽을 택했어요. 질문 폼 → 계획 → 시드 복사와 토큰 붙이기 → 린트·비평 → 미리보기가 모두 파일과 프롬프트로 열려 있어서, 앱을 쓰지 않더라도 에이전트에게 디자인 규칙을 주는 법을 배우기 좋아요. 디자이너나 PM과 시안을 빨리 주고받고 싶고 이미 Claude Code나 Codex를 쓰는 FE 개발자에게 맞아요. 다만 에이전트가 권한 확인 없이 돌고, 텔레메트리가 대화 내용까지 켜진 채 시작하니 첫 실행 배너와 작업 폴더 선택은 신경 써서 고르세요.

바로 해 본다면 앱 설치 전에 레포의 `design-systems/default`와 `craft/anti-ai-slop.md`를 먼저 읽어 보길 권해요. MCP로 붙일 때는 등록 내용을 먼저 확인하세요.

```
# 앱: https://github.com/nexu-io/open-design/releases 에서 DMG(macOS) 또는 exe(Windows)
# Claude Code에 MCP로 붙이기 전에 무엇을 바꿀지 보기만(README, 이번에 실행하지 않음)
od mcp install claude --print
```

## 부록: 확인 환경, 출처, 실행한 명령

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro. 앱·데몬·CLI는 실행하지 않음 |
| 분석한 버전 | 커밋 `829d4c6386089cbbbcf18b85220a1848f8409a3c`(2026-12-01 07:40 UTC), `package.json` 0.27.3, 최신 릴리스 `open-design-v0.27.2`(2026-11-19) |
| 라이선스 · 스타 | Apache-2.0 · ★ 110,516, 포크 12,462, 열린 이슈 1,493 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/open-design` (blobless sparse, 17개 경로, 파일 1,657개, 83MB. 전체 트리는 파일 14,312개, GitHub 기준 3,661,282KB) |
| 폴더 밖에 남은 것 | 없음. 확인용 렌더링·변환 파일은 세션 임시 폴더에만 두었고, uv 캐시(playwright, pillow)를 썼어요 |

이미지 출처(`work/open-design/image-sources.txt`에도 있어요)

- `01-home.jpg`: [docs/screenshots/product-tour/home-workspace-2026-09-30-220844.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots/product-tour/home-workspace-2026-09-30-220844.png), 공식 README Product tour, Apache-2.0(레포), 1600px로 줄임
- `02-question-form.jpg`, `03-direction-picker.jpg`, `04-todo-progress.jpg`: [docs/screenshots/0N-\*.png](https://github.com/nexu-io/open-design/tree/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots), 2026-04-28 초기 버전 화면, Apache-2.0(레포)
- `05-preview.jpg`: [docs/screenshots/05-preview-iframe.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots/05-preview-iframe.png), 개인 경로가 보이는 왼쪽 대화 창을 잘라 냄
- `06-token-contract.png`: [docs/assets/design-system-2-backfill/data-comparison.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/assets/design-system-2-backfill/data-comparison.png), 위쪽 690px만 씀
- `07-diagram-brief-to-prototype.svg`, `08-diagram-claude-code.svg`: Fieldbook이 코드를 보고 그린 그림
- 쓰지 않은 것: 사람이 그려진 배경 그림이 있는 `studio-prototype-2026.webp`, 실제 회사 로고가 크게 나오는 디자인 시스템 화면들

```
gh api repos/nexu-io/open-design                       # 메타데이터 (logs/01-repo-meta.txt)
gh api repos/nexu-io/open-design/releases/latest
git clone --depth 1 --filter=blob:none --sparse --no-checkout https://github.com/nexu-io/open-design repos/open-design
git sparse-checkout set --cone docs specs/current .claude-plugin templates craft
git sparse-checkout add apps/daemon/src packages/contracts/src design-systems/default design-systems/stripe \
  design-systems/_schema design-templates/web-prototype design-templates/dashboard \
  plugins/_official/scenarios/od-default plugins/_official/scenarios/od-next-strategy plugins/spec \
  apps/packaged packages/sidecar-proto                  # logs/02-sparse-clone.txt
gh api repos/nexu-io/open-design/contents/apps/web/src/state/config.ts?ref=829d4c6…
gh api repos/nexu-io/open-design/contents/plugins/open-design/.mcp.json?ref=829d4c6…
grep / awk / sed 로 코드 읽기                            # logs/03-mcp.txt, 04-lint-tokens-pipeline.txt, 05-storage-security.txt
```
