---
name: impeccable
description: 코딩 에이전트에게 디자인 명령 어휘(polish, bolder, critique, audit 등 24개)를 주는 에이전트 스킬과, LLM 없이 규칙 62개로 'AI 슬롭'을 찾는 탐지기(Rust 엔진)·에디트 훅 묶음. 에이전트가 만든 화면을 디자인 QA하거나 DESIGN.md로 팀 디자인 규칙을 검사할 때 읽는다.
aliases: ["Impeccable", "임페커블", "impeccable", "pbakaus/impeccable", "impeccable.style", "@impeccable/cli-darwin-arm64", "npx impeccable", "impeccable detect", "AI 슬롭 탐지기", "/impeccable"]
metadata:
  type: agent-skill
  repo: pbakaus/impeccable
  homepage: https://impeccable.style
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 디자인 QA]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-impeccable, 2026-12-01-elephant-goldfish-model, 2026-12-01-open-design, 2026-12-04-anthropic-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-ui-ux-pro-max, 2026-12-04-taste-skill]
  goals: [ui-design, fe-qa]
  use_when: "이미 있는 마케팅·랜딩 페이지에서 'AI 티'를 찾아 고칠 때(일부러 뻔하게 만든 페이지의 렌더링 검사 34건이 critique·polish 한 번 뒤 1건). DESIGN.md 앞머리로 팀 색·글꼴·모서리 규칙 위반을 기계로 찾을 때(77건). LLM 없이 CI에 넣을 빠른 검사기가 필요할 때(정적 0.27초, 렌더링 5.0초)."
  avoid_when: "관리자 표 화면의 품질 차이나 레이아웃 넘침을 잡으려 할 때(원본 포함 관리자 화면 다섯 벌 모두 1280·390px 0건, 실제 390px 넘침도 놓침, headless 확인 쪽). 새 페이지를 처음부터 티 안 나게 지을 때(hallmark 쪽). `IMPECCABLE_LIVE_COPY_AGENT`를 정하지 않고 live 모드를 켤 때."
  install_risk: medium
  cost: "npm 설치 1.9초 + 스킬 install 4.3초, 엔진 21.5MB, 정적 검사 0.27초·렌더링 검사 5.0초, critique 격리 리뷰 3분 29초(1회)"
  evidence: repeated
---

## Current picture

- 에이전트 스킬(SKILL.md 89줄 + `reference/` 지침 46개, 명령 24개), Rust 엔진 바이너리(macOS arm64 21.5MB), 에디트 훅을 한 묶음으로 주는 도구다. 20개 에이전트 도구를 지원한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 탐지기 `impeccable detect`는 규칙 62개(slop 31, quality 31)로 LLM과 API 키 없이 동작한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 일부러 뻔하게 만든 랜딩 페이지에서 정적 검사 45건(+참고 4, 0.27초), 렌더링 검사 34건(+참고 8, 1280px, 5.0초), 390px 36건이 나왔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 스킬 지침대로 critique(15/32, Poor)와 polish를 한 번씩 하자 정적 검사 3건, 렌더링 검사 1건(`overused-font`, Inter)만 남았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- LLM 리뷰(critique Assessment A)와 탐지기가 서로 놓친 것을 잡았다. 끊긴 링크와 폰 가로 스크롤은 리뷰만, Inter 글꼴과 키커는 탐지기만 잡았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 탐지기는 '티'까지만 본다. "분석 제품인데 데이터가 없다" 같은 지적은 LLM 리뷰가 필요하고 polish 범위 밖이었다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- DESIGN.md 앞머리에 색·글꼴·모서리를 적으면 `design-system-*` 규칙이 팀 규칙 위반을 짚는다(77건). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 주의: 엔진 캐시 기본 위치는 `~/.impeccable/bin/`, 텔레메트리는 설치 때 묻고 기본 yes, live 모드 Apply는 조건에 따라 `codex`/`claude`를 승인·샌드박스 없이 실행한다(README). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 같은 'AI 티'를 새 페이지를 지을 때 막는 쪽은 [[hallmark]]이고, 두 도구의 정의 비교는 [[ai-slop]]에 있다. 두 검사기를 같은 페이지에 나란히 돌리지는 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 세 번째 'AI 티' 정의: [[open-design]] `lint-artifact` 16개(문서·코드로만). 기본 시스템이 Inter라 `overused-font`와 부딪힌다([[ai-slop]]). [source: 2026-12-01-open-design | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Detector rules, Detector results, Skill commands and playbooks, Critique workflow, Polish workflow, Design hook, Team rules with DESIGN.md, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 있는 페이지의 'AI 티' 검사·다듬기에 맞다: 탐지기는 LLM·키 없이 규칙 62개로 일부러 뻔하게 만든 랜딩 페이지에서 렌더링 34건을 찾았고, critique(15/32)와 polish 한 번 뒤 1건(`overused-font`, Inter)만 남았다. LLM 리뷰와 탐지기가 서로 놓친 것(끊긴 링크·폰 가로 스크롤 대 Inter·키커)을 잡아 둘을 함께 써야 한다(1회). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (판정) 'AI 티' 검사는 있는 페이지는 Impeccable, 새 페이지는 [[hallmark]]로 나눈다: Hallmark는 짓는 흐름 안에서 Floor와 렌더 린트를 걸고, 기존 페이지는 사용자가 `/hallmark redesign`·`audit`로 불러야만 손본다. 두 검사기를 같은 페이지에 나란히 돌린 적은 없고, [[open-design]] `lint-artifact`(문서 기준)와는 Inter 기준이 부딪힌다. [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) 관리자 표 화면에서는 할 일이 적었다: [[anthropic-skills]] A/B 세 화면과 [[ui-ux-pro-max]] 두 결과 모두 1280·390px 0건이라, 스킬 없는 화면이 frontend-design의 'AI 티' 군집과 겹친 차이도 가리지 못했고 실제 390px `.sr-only` 넘침(573~684px)도 놓쳤다. 넘침은 화면을 찍어 본 [[taste-skill]] 세션만 찾았다. 반대로 ui-ux-pro-max의 `--preview` 랜딩 HTML에서는 `kicker-above-heading` 등 5건을 잡았다(각 1회). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (판정) DESIGN.md 팀 규칙 검사는 [[astryx]] `doctor`(디자인 시스템 컴포넌트·토큰 준수)와 다른 축이다: 색 5개·글꼴·모서리만 적은 DESIGN.md로 원본 페이지에서 `design-system-*` 77건을 냈다. 브랜드 글꼴이 `overused-font`(Arial·Helvetica 포함)에 있으면 예외를 먼저 둔다(1회). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (판정) install_risk medium(기준 2): live 모드 Apply가 승인 우회 플래그로 `codex`/`claude`를 띄우는 것은 켜야 생기는 모드이고(README 기준, [[cautions]] 3번), 설치·업데이트는 텔레메트리를 묻되 기본 답이 yes다([[cautions-medium]] 104번). 훅 3개는 `-y` 동의로 `.claude/settings.local.json`에 들어가 모델 명령을 거부해도 돌고 첫 편집 때 엔진을 받을 수 있다(51번). `critique-storage write`가 `DO_NOT_TRACK` 없이 Impeccable에 무엇을 저장하는지는 확인하지 못했다. 낮추는 법: `DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_NO_SIGN_IN_OFFER=1`, `IMPECCABLE_LIVE_COPY_AGENT=chat` 또는 `off`, `IMPECCABLE_HOME`을 작업 폴더로, 예제 폴더에 `git init`(위쪽 저장소 설치 방지). 그 밖에 [[cautions-low]] 245번(로그인 시 health 업로드), 280번(`~/.impeccable/bin`). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (판정) 검사 비용은 가볍고 리뷰가 무겁다: 탐지기는 정적 0.27초·렌더링 5.0초로 CI에 넣을 만하고, critique는 지침 약 825줄을 읽고 격리 서브에이전트 리뷰에 3분 29초가 들었다(1회). [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## What it is

- 라이선스 Apache-2.0, GitHub 스타 119,867(2026-12-01), 분석 커밋 `d0a9235`, npm `impeccable` 4.12.1, 엔진 `@impeccable/cli-darwin-arm64` 0.1.33. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 세 부분: (1) 스킬 — SKILL.md가 명령 표와 라우팅을, `reference/<명령>.md`가 명령별 작업 지침을 담는다. (2) Rust 엔진 — `detect`, 훅, live 서버, `critique-storage`, `shot` 등을 한 바이너리가 한다. (3) 에디트 훅 — 에이전트가 파일을 고칠 때 탐지기를 돌려 결과를 대화에 넣는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 프로젝트 맥락은 `init`이 만드는 PRODUCT.md와 `document`가 만드는 DESIGN.md에 담고, 이후 명령이 이를 읽는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Node는 `npx` 설치에만 필요하다. 엔진은 플랫폼별 선택 의존성 패키지에 들어 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 레포는 GitHub 기준 900MB가 넘지만 대부분 히스토리다. 현재 트리는 파일 5,064개, 97MB이고 같은 스킬이 도구별·플러그인 폴더 23곳에 2.3MB씩 복사돼 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## How to run

- 얕은 클론: `git clone --depth 1 --filter=blob:none --no-checkout https://github.com/pbakaus/impeccable.git` 후 `git checkout main`(6초, 120MB, .git 16MB). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 설치 없이 탐지기: `npx impeccable detect src/`, `npx impeccable detect http://localhost:5173`, `--viewport 390x844`, `--json`, `--list-rules`, `--sarif`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 이번에는 예제 폴더에 `npm install -D impeccable@4.12.1`(1.9초) 후 래퍼로 실행했다. 래퍼는 `env -i`로 HOME·`IMPECCABLE_HOME`·`TMPDIR`을 작업 폴더 안으로 돌리고 `DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_NO_SIGN_IN_OFFER=1`을 켠다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 렌더링 검사 브라우저는 `IMPECCABLE_BROWSER`로 지정한다. 엔진은 브라우저를 받지 않고 설치된 Chrome/Chromium/Edge/Brave를 찾아 headless로 띄우며, 프로필은 `TMPDIR` 아래 임시 폴더에 만들고 지운다. 이번에는 Playwright 캐시의 Chromium(Chrome for Testing 153.0.8010.12)을 썼다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 프로젝트 범위 스킬 설치: `npx impeccable install --providers=claude --scope=project -y`(4.3초). `-y`는 훅 설치 동의로 처리된다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 설치 결과: `.claude/skills/impeccable/`(2.3MB), `.claude/agents/` 보조 에이전트 5개, 훅이 적힌 `.claude/settings.local.json`, 엔진은 `$IMPECCABLE_HOME/bin/0.1.33/impeccable`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 설치기는 프로젝트 루트를 가장 가까운 `.git`이 있는 상위 폴더로 잡는다. 예제 폴더에 `git init`을 해 두면 위쪽 폴더에 설치되지 않는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 스킬 실행기: `.claude/skills/impeccable/scripts/impeccable context --target index.html`, `critique-storage slug|write|trend|latest`, `live-server --background --port=5521`, `live-server stop --keep-inject`, `shot <url> --viewport 1280x800,390x844 --full --out <dir>`(2.4초). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `npx impeccable help`는 impeccable.style에서 명령 목록을 받아 25개(`/impeccable` 포함)를 보여 준다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Detector rules

- `detect --list-rules`: 규칙 62개, slop 31·quality 31, 심각도 warning 44·advisory 16·error 2. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[ai-slop]] — 'AI 슬롭'(AI가 만든 화면의 반복되는 티)의 정의는 Impeccable 규칙 31개(slop)와 [[hallmark]] Floor를 함께 비교하는 노드로 옮겼다(2026-12-01).
- slop 예: `gradient-text`, `side-tab`, `icon-tile-stack`, `hero-eyebrow-chip`, `kicker-above-heading`, `marquee`, `pulsing-dot`, `dark-glow`, `radial-spotlight-glow`, `ai-color-palette`, `overused-font`, `marketing-buzzword`, `nested-cards`, `oversized-h1`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- quality 예: `low-contrast`, `gray-on-color`, `tiny-text`, `skipped-heading`, `text-overflow`, `line-length`, `tight-leading`, `straggler`(advisory). DESIGN.md 기준 `design-system-font|color|radius|font-size` 4개도 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 규칙은 Rust 코드 두 조각이다. `crates/foundation/src/registry.rs`의 `Antipattern { id, category, scopes, severity, name, description, skill_section, skill_guideline }`과 `crates/detect/src/regex_matchers.rs`의 `Matcher { id, find_all, test, fmt }`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 한 규칙에 매처가 여럿 붙는다. `gradient-text`는 CSS(`background-clip: text` + 같은 줄 `gradient`)와 Tailwind(`bg-clip-text` + `bg-gradient-to-`)를 따로 찾는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 렌더링이 필요한 규칙은 `crates/core/src/browser`에서 DOM과 계산된 스타일을 읽는다. 규칙 설명문이 그대로 수정 지시로 쓰인다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `overused-font` 목록에는 Inter, Roboto, Fraunces, Geist, Plus Jakarta Sans, Space Grotesk에 더해 Arial, Helvetica까지 들어 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 레지스트리에는 규칙 팩이 자기 규칙을 등록하는 확장 지점이 있고, 문서에 따르면 로그인한 Pro 계정용 규칙 팩이 쓴다. 확인하지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 종료 코드: 0 깨끗함, 2 문제 있음, 1 검사 실패. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Detector results

- 정적 검사 `detect index.html styles.css`: 45건+참고 4, 0.27초, exit 2, 규칙 18종. 많은 순 gradient-text 8, side-tab 7, icon-tile-stack 6, low-contrast 5. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- HTML 정적 검사는 연결된 CSS를 읽어 대비까지 계산했다(예: `low-contrast` 2.2:1, `#9ca3af on #7c3aed`). CSS 파일만 볼 때는 `1 file scanned with regex matching only (.css).` 경고와 함께 정규식 규칙만 돈다. JSX·TSX도 패턴 규칙만 돈다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 렌더링 검사 1280px: 34건+참고 8, 5.0초. 정적 검사에 없던 `radial-spotlight-glow`와 `straggler` 3건이 더해졌고 `marketing-buzzword`는 정적 검사에서만 나왔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 390×844: 36건. `text-overflow`(h1 overflows its box by 101px)와 `oversized-h1`(57vh)이 새로 나왔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 오버레이: `live-server`의 `/detect.js`를 headless 페이지에 주입하면 화면에 노란 라벨이 붙고 콘솔에 `[impeccable] 35 anti-patterns found`가 찍혔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 오탐: 정적 검사의 `tight-leading`(1.28x)은 상속된 단위 없는 `line-height: 1.6`을 잘못 계산한 값(25.6px/20px)이었다. 렌더링 검사에서는 나오지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- polish 뒤: 정적 3건(`overused-font` 2, `marketing-buzzword` 1), 렌더링 1280px·390px 각 1건(`overused-font`), 참고 0. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Skill commands and playbooks

- 명령 24개: Steer `bolder` `quieter` `distill` `colorize` `typeset` `layout` `animate` `delight` `overdrive` / Review `critique` `audit` / Finish `polish` `harden` `clarify` `adapt` `optimize` `onboard` / Iterate live `live` `generate` / Plan `shape` `init` `document` `extract`, 그리고 폐기 예정 `craft`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `bolder.md`(33줄)는 "Scope is sovereign"으로 대상 밖 수정과 새 색·글꼴·모서리 도입을 막는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `polish.md`(105줄)는 "Polish is refinement, never concealed redesign."으로 시작하고, 화면 크기별로 직접 써 본 뒤 기능 결함부터 고치는 순서를 정해 둔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `craft-floor.md`(44줄)는 UI를 고치기 직전에 읽으라고 SKILL.md가 지시한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `scripts/token-budget.json`이 스킬 파일마다 바이트 상한을 두고 빌드에서 검사한다(예: `critique.md` 30,500바이트). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `context` 출력은 `NO_PRODUCT_MD`, `SCOPED_EXISTING_ALLOWED`, `AUTONOMY_DIRECTIVE_CHECK`, `SUBAGENT_AUTHORIZATION`, `ACCOUNT: not signed in` 같은 지시문 블록이다. 기존 화면을 좁게 다듬는 명령은 PRODUCT.md 없이 진행해도 된다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Critique workflow

- `critique.md`(329줄)는 A(LLM 디자인 리뷰: 닐슨 휴리스틱 10개 0~4점, 인지 부하, 감정 여정, 페르소나)와 B(탐지기+브라우저 증거)를 서로 모르게 돌리라고 한다. 서브에이전트 도구가 있으면 둘 다 격리된 서브에이전트여야 하고, 아니면 보고서 첫 줄에 `⚠️ DEGRADED`를 쓴다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 이번에는 A만 격리된 서브에이전트(탐지기 결과·로그 접근 금지, 3분 29초)로, B는 부모가 돌려 degraded로 표시했다. 질문 도구가 없는 위임 실행이라 `Questions skipped: delegated run`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 결과: 15/32(47%, Poor). 랜딩 페이지라 7번·10번 휴리스틱은 n/a로 두고 32점 만점으로 환산했다. 루브릭은 `critique-rubric.md`(496줄). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 우선순위: P0 모든 전환 경로가 막다른 길(`#start` 자기 링크, 없는 `#demo`·`#pricing`), P1 폰 레이아웃 깨짐(390px에서 페이지 631px), P1 대비·멈출 수 없는 애니메이션, P1 데이터가 없는 분석 제품(카테고리 교체 가능), P2 꾸민 신뢰 신호. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 기록: `critique-storage write`가 `.impeccable/critique/<시각>__index-html.md`에 저장하고 `IMPECCABLE_CRITIQUE_META` JSON으로 점수를 받는다. `trend`로 최근 점수를 읽는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 저장 출력에 `Not saved to Impeccable: DO_NOT_TRACK is set. Unset DO_NOT_TRACK to enable saving.`이 나왔다. 외부 저장의 내용과 조건은 확인하지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Polish workflow

- polish는 `critique-storage latest <대상> --json`으로 직전 크리틱을 읽는다(exit 0, 본문 7,746자). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 보라 브랜드 색·문구·섹션 순서는 두고 결함만 고쳤다. 그라데이션 글자→단색, 키커·알약 삭제, 옆 막대·이모지 타일→SVG 아이콘, 중첩 카드 해제, 색 그림자→오프셋 그림자, marquee·pulse·bounce 제거, 회색 글자 대비 개선, CTA 문구 통일과 이메일 폼, 860px 미디어 쿼리, 포커스 링. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Inter 글꼴(→`typeset`), 과장 문구(지침 "Ask before changing claims"), 제품 증거(지침 "recommend redesign or bolder")는 일부러 두었다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- diff: `index.html`, `styles.css` 두 파일 +184 −181. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 수정 뒤 `critique-storage latest`가 exit 2를 냈다. 크리틱이 파일 내용 지문을 저장해 두고 한 바이트라도 바뀌면 그 백로그를 닫힌 것으로 본다. 우선순위 이슈가 남아 명시적 `close`는 하지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Design hook

- Claude Code 훅은 `.claude/settings.local.json`에 SessionStart, PostToolUse(`Edit|Write`, 5초), Stop(30초, 전체 규칙 "deep pass") 세 개로 걸린다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- PostToolUse 입력을 직접 넣으면 `hookSpecificOutput.additionalContext`로 `[impeccable@1] Design hook findings requiring review in styles.css (2 issue(s))`와 분류 지시가 돌아왔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Stop 입력에서는 Inter 글꼴이 `[attribution unknown]` 표시와 함께 나왔고, 세션 전부터 있던 문제를 쫓지 말라는 안내가 붙었다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 에이전트가 스스로 할 수 있는 예외는 `hooks ignore-value`까지이고 `ignore-file`·`ignore-rule`은 사용자 승인이 필요하다고 출력에 적혀 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 실제 Claude Code 세션에서 훅을 돌리지는 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Team rules with DESIGN.md

- DESIGN.md 앞머리(`colors`, `typography.<역할>.fontFamily|fontSize`, `rounded`)를 탐지기가 허용 목록으로 읽는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 색 5개, 글꼴 IBM Plex Sans, 모서리 6px·12px만 적은 DESIGN.md로 원본 페이지를 검사하니 전체 125건 중 77건이 `design-system-*`였다: font 3(warning), color 45, font-size 22, radius 7(모두 advisory). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 예외는 `.impeccable/config.json`의 `ignoreValues`, `ignores add-value`, `impeccable-disable` 주석으로 남기고, `--report-unused-ignores`가 낡은 예외를 찾는다(README, 해 보지 않음). [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Limits and gotchas

- 정적 검사 `tight-leading` 오탐(상속된 단위 없는 line-height). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- CSS·JSX·TSX 파일만 보면 패턴 규칙만 돈다. 대비, 작은 글씨, 넘침은 URL 검사가 필요하다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 탐지기 결과 1건이 좋은 디자인을 뜻하지 않는다. polish 뒤에도 기능 카드 여섯 개와 숫자 세 개라는 뻔한 뼈대는 남았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- critique 하나에 지침 약 825줄(critique.md 329 + rubric 496)을 읽고 서브에이전트 둘과 사용자 질문을 요구한다. 위임·CI 실행은 degraded로 표시해야 한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `overused-font`는 Arial, Helvetica까지 포함해 브랜드 글꼴이 목록에 있으면 `ignores add-value`가 필요하다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Security and privacy

- 주의(보안, high): README에 따르면 live 모드 Apply는 채팅 세션이 1분 안에 폴링하지 않으면 PATH의 `codex`(없으면 `claude`)를 `--dangerously-bypass-approvals-and-sandbox` 또는 `--permission-mode bypassPermissions`로 환경 변수를 물려받아 실행한다. `IMPECCABLE_LIVE_COPY_AGENT=chat|off`로 막는다. 이번에 Apply는 쓰지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 주의(보안, medium): README에 따르면 Claude Code에 설치된 명령 훅은 모델 명령을 거부해도 실행되고 첫 편집 때 엔진을 내려받을 수 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 주의(텔레메트리, medium): 설치·업데이트가 터미널에서 한 번 묻고 기본 답이 yes다. 끄기: `npx impeccable telemetry off` 또는 `DO_NOT_TRACK=1`. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 주의(개인정보, low): 문서에 따르면 로그인 상태에서는 저장소 전체 스캔의 집계(해시와 개수)를 계정에 올리는 health 기능이 기본으로 켜져 있다. 로그인하지 않아 확인하지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 주의(디스크·홈 폴더, low): 엔진 캐시 기본 위치는 `~/.impeccable/bin/<버전>/`이다. `IMPECCABLE_HOME`으로 옮길 수 있고, 이번에는 실제 홈에 `~/.impeccable`이 생기지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- npm `impeccable` 4.12.1에는 `preinstall|install|postinstall|prepare` 스크립트가 없고, 엔진 SHA-256이 `engine-checksums.txt`와 같았다. 스킬 묶음은 문서에 따르면 Ed25519 서명을 확인한 뒤 푼다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Use cases

- 에이전트가 만든 화면의 디자인 QA(해 봤다): 정적+두 폭 렌더링 검사 → critique → polish 한 번으로 렌더링 검사 34건이 1건이 됐다. [[code-review]] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (아이디어) PR 리뷰에 명령 이름("quieter가 필요")을 써서 리뷰어와 에이전트가 같은 말을 쓰게 한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 팀 디자인 규칙을 DESIGN.md로 적어 검사(해 봤다). (아이디어) `--sarif`를 GitHub 코드 스캐닝에 올려 PR의 새 지적만 실패로 본다. [[design-systems]] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (아이디어) 레거시 현대화의 to-be 화면을 `--viewport`별로 URL 검사해 as-is/to-be 비교 옆에 대비·넘침 회귀를 숫자로 남긴다. 관리 화면은 Operate 모드라 기준이 다르다. [[legacy-modernization]] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- (아이디어) 에디트 훅으로 에이전트 작업 중 자동 검사. 훅 출력은 직접 넣어 확인했고 실제 세션 준수는 재지 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Related

- [[agent-skills]] — 프로젝트 범위 `.claude/skills/impeccable` 설치와 보조 에이전트 5개, 훅. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[design-systems]] — DESIGN.md를 기준으로 한 `design-system-*` 규칙. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[astryx]] — (아이디어) 비교 대상. Astryx는 디자인 시스템 규칙 준수를 `doctor`로 검사하고, Impeccable은 디자인 시스템 없이 'AI 티'를 규칙으로 찾는다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[code-review]] — LLM 리뷰와 결정적 탐지기를 함께 쓰는 리뷰 흐름. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[legacy-modernization]] — to-be 화면 검수 아이디어. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[claude-code]] — 훅 3개와 보조 에이전트 5개를 받는 호스트, live 모드 Apply가 띄우는 에이전트. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[hallmark]] — 같은 'AI 티'를 새 페이지를 지을 때 막는 쪽(테마 뽑기, Floor 규칙, Node 렌더 린트, 서브에이전트 리뷰). README 영감 목록 첫 줄이 Impeccable이다. 두 검사기를 같은 페이지에 나란히 돌리지는 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[elephant-goldfish-model]] — 둘 다 격리된 서브에이전트 리뷰를 요구하지만, 서브에이전트가 없을 때 Impeccable critique는 `DEGRADED`를 표시하고 진행하고 EGM은 멈춘다. 대상은 화면 대 명세. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[ai-slop]] — Impeccable slop 규칙과 Hallmark Floor의 'AI 티' 정의 비교.
- [[cautions]] — live 모드 권한 우회, 훅, 텔레메트리 주의점 순위.
- [[2026-12-01-impeccable]] — 원문 글.
- [[open-design]] — 같은 'AI 티' 패턴을 생성 루프 안 `lint-artifact`(16개)로 다루는 디자인 앱(문서·코드로만). 기본 시스템이 Inter라 `overused-font`와 부딪히고, DESIGN.md를 앞머리 허용 목록이 아니라 글(DESIGN.md)과 값(tokens.css)으로 나눈다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[anthropic-skills]] — frontend-design A/B의 세 화면(원본·스킬·스킬 없음)에 `detect`(4.12.1)를 1280px·390px로 돌려 모두 0건. 관리자 표 화면에서는 탐지기가 차이를 가려내지 못했다([[ai-slop]]). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[vercel-agent-skills]] — 같은 관리자 화면에서 탐지기는 0건(anthropic-skills 글), web-design-guidelines LLM 리뷰는 개별 지적 5~12줄. 둘 다 390px 넘침은 놓쳤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[ui-ux-pro-max]] — 관리자 과제 두 결과에 탐지기 1280·390px 0건, 스킬이 만든 `--preview` HTML에는 `kicker-above-heading` 등 5건. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[taste-skill]] — 이 스킬의 글꼴 목록에 `overused-font`가 거르는 Geist·Fraunces가 있다([[ai-slop]]). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
