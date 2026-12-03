---
name: 2026-12-01-impeccable
description: "원문 글: 'AI가 만든 티' 나는 랜딩 페이지를 Impeccable로 검사하고 다듬어 봤어요. 코딩 에이전트에게 polish, bolder, critique 같은 디자인 명령어를 주는 스킬이에요. LLM 없이 규칙만으로 'AI 슬롭'을 찾는 탐지기가 함께 나와요."
metadata:
  type: "article"
  title: "'AI가 만든 티' 나는 랜딩 페이지를 Impeccable로 검사하고 다듬어 봤어요"
  date: "2026-12-01"
  repo: "pbakaus/impeccable"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA"]
  reading_minutes: 30
  byline: "2026년 12월 1일 읽는 데 30분 github.com/pbakaus/impeccable 커밋 d0a9235 · npm 4.12.1 · 엔진 0.1.33"
  human_page: "../../site/2026-12-01-impeccable.html"
---

# 'AI가 만든 티' 나는 랜딩 페이지를 Impeccable로 검사하고 다듬어 봤어요

코딩 에이전트에게 polish, bolder, critique 같은 디자인 명령어를 주는 스킬이에요. LLM 없이 규칙만으로 'AI 슬롭'을 찾는 탐지기가 함께 나와요.

## 세 줄 요약

- 코딩 에이전트용 디자인 스킬(명령 24개)과, 규칙 62개로 'AI가 만든 티'를 찾는 탐지기를 한 묶음으로 주는 도구예요. 탐지기는 LLM도 API 키도 쓰지 않아요.
- 일부러 뻔하게 만든 랜딩 페이지에서 탐지기가 정적 검사로 45건, 렌더링 검사(1280px)로 34건을 찾았어요. 스킬 지침대로 critique(15/32점)와 polish를 한 번씩 하자 렌더링 검사는 1건(Inter 글꼴)만 남았어요. "분석 제품인데 데이터가 하나도 안 보인다" 같은 지적은 polish 범위 밖이라 그대로예요.
- 에이전트가 만든 화면을 디자인 QA하거나 팀 디자인 규칙을 DESIGN.md로 걸러 보려는 FE 팀에 맞아요. 텔레메트리 기본값, 에디트 훅, live 모드의 권한 우회 동작은 먼저 확인하세요.

코딩 에이전트에게 "랜딩 페이지 하나 만들어 줘"라고만 하면 비슷한 화면이 나와요. Inter 글꼴, 보라에서 파랑으로 넘어가는 그라데이션, 제목 위의 작은 대문자 라벨, 둥근 사각형 안에 이모지를 넣은 기능 카드 여섯 개. 리뷰에서 "AI가 만든 티가 난다"고 말하기는 쉬운데, 무엇이 왜 문제인지 짚어 주기는 어려워요. 취향 싸움이 되기 쉬우니까요.

Impeccable은 이 문제를 두 갈래로 풀겠다고 해요. 하나는 "더 과감하게", "차분하게", "마무리 손질" 같은 요청을 에이전트가 알아듣는 명령으로 만든 스킬이고, 다른 하나는 그런 티를 규칙으로 찾아내는 탐지기예요. GitHub 스타가 119,867개(2026-12-01)라 많이들 쓰는 것 같아서, 탐지기가 정말 결정적으로 동작하는지, 스킬 지침을 그대로 따르면 어떤 결과가 나오는지 직접 확인해 봤어요.

## 디자인 어휘를 주는 스킬과 규칙 탐지기

Impeccable은 크게 세 부분이에요. 첫째는 에이전트 스킬이에요. 89줄짜리 SKILL.md가 명령 표와 라우팅 규칙을 갖고 있고, `reference/` 폴더의 46개 파일이 명령마다 따로 쓴 작업 지침이에요. 에이전트는 `/impeccable polish 설정 화면`처럼 명령과 대상을 받으면 해당 지침 파일을 읽고 그대로 일해요. 프로젝트 맥락은 `init`이 만드는 PRODUCT.md와 `document`가 만드는 DESIGN.md에 담아요.

둘째는 Rust로 만든 엔진 바이너리예요. macOS arm64용이 21.5MB이고, 탐지기(`detect`), 에디트 훅, live 모드 서버, 크리틱 기록 저장 같은 일을 모두 이 바이너리가 해요. Node는 `npx`로 설치할 때만 필요해요. 셋째는 에이전트가 파일을 고칠 때마다 탐지기를 돌려 결과를 대화에 넣어 주는 훅이에요. Claude Code, Cursor, Codex, Copilot 등 20개 도구용 설치본이 레포 루트에 폴더별로 들어 있어요.

*[그림] 이번에 일부러 뻔하게 만든 랜딩 페이지에 탐지기 오버레이(detect.js)를 주입한 모습이에요. 찾은 문제마다 노란 라벨이 붙어요(로컬 서버, headless Chromium 캡처).*

## 직접 써 봤어요

맥북(Apple M5 Pro, macOS 26.6.2, Node 22.23.3)에서 했어요. 순서는 이래요. 레포를 받아 설치 스크립트와 엔진 다운로드 경로를 확인하고, 일부러 'AI 티'를 잔뜩 넣은 랜딩 페이지를 하나 만들었어요. 그 페이지를 탐지기로 정적 검사와 렌더링 검사를 하고, 규칙이 어떻게 쓰였는지 읽었어요. 그다음 스킬을 이 예제 프로젝트에만 설치하고, 제가 코딩 에이전트 역할로 스킬 지침을 따라 critique 한 번, polish 한 번을 했어요. API 키나 로그인이 필요한 기능은 쓰지 않았어요.

### 레포는 얇게 받고, 엔진이 어디에 깔리는지 먼저 보기

레포는 GitHub 기준 900MB가 넘지만 대부분이 히스토리예요. GitHub 트리 API로 현재 트리를 재 보니 파일 5,064개, 97MB였어요. 그래서 `--depth 1`로 받았고, 체크아웃까지 120MB(.git 16MB)였어요. 같은 스킬이 도구별 폴더와 플러그인 폴더 23곳에 2.3MB씩 복사돼 있는 것이 눈에 띄었어요.

```
git clone --depth 1 --filter=blob:none --no-checkout \
  https://github.com/pbakaus/impeccable.git impeccable
cd impeccable && git checkout main     # d0a9235
```

설치 전에 스크립트를 봤어요. npm 패키지 `impeccable` 4.12.1에는 `preinstall`, `install`, `postinstall`, `prepare`가 없어요(`prepack`과 `postpack`은 배포할 때만 돌아요). 실제 엔진은 플랫폼별 선택 의존성 `@impeccable/cli-darwin-arm64`(0.1.33)에 들어 있고, 받은 바이너리의 SHA-256이 레포의 `engine-checksums.txt` 값과 같았어요.

신경 쓰인 건 엔진 캐시 위치였어요. npm 실행 파일(`cli/bin/cli.js`)은 플랫폼 패키지를 못 찾으면 `~/.impeccable/bin/`에 엔진을 받고, 스킬 설치(`install`)도 엔진을 같은 곳에 둬요. 홈 폴더에 쓰지 않으려고 `IMPECCABLE_HOME`과 HOME을 작업 폴더 안으로 돌리고, 텔레메트리와 로그인 제안을 끈 래퍼를 만들어 impeccable 명령은 모두 이걸로 돌렸어요.

```
#!/bin/sh
# imp.sh: 작업 폴더 안의 가짜 HOME, 텔레메트리 끔, 로그인 제안 끔
W=~/Desktop/Dev/OSS/work/impeccable
exec env -i PATH="…/node/v22.23.3/bin:/usr/bin:/bin" \
  HOME="$W/home" IMPECCABLE_HOME="$W/home/.impeccable" TMPDIR="$W/home/tmp" \
  IMPECCABLE_BROWSER="…/ms-playwright/chromium-1243/…/Google Chrome for Testing" \
  DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_NO_SIGN_IN_OFFER=1 \
  "$W/sample/node_modules/.bin/impeccable" "$@"
```

`IMPECCABLE_BROWSER`는 렌더링 검사에 쓸 브라우저예요. 엔진은 브라우저를 받지 않고 설치된 Chrome, Chromium, Edge, Brave를 찾아 headless로 띄우는데, 제 Chrome 대신 Playwright 캐시의 Chromium을 가리키게 했어요. 브라우저 프로필은 `TMPDIR` 아래 임시 폴더에 만들고 끝나면 지워졌어요.

### 일부러 뻔한 랜딩 페이지 만들기

검사할 대상으로, 에이전트가 흔히 내놓는 모양을 그대로 흉내 낸 가상의 AI 분석 SaaS "Nexora" 랜딩 페이지를 만들었어요. `index.html` 121줄과 `styles.css` 163줄이에요. Google Fonts의 Inter, 보라-파랑 그라데이션 제목, "✨ Introducing Nexora AI 2.0" 알약 라벨, 히어로 뒤의 방사형 보라 빛, 흘러가는 고객사 로고 띠, 왼쪽에 보라 막대가 붙은 이모지 기능 카드 여섯 개, 그라데이션 숫자 통계, 카드 안의 카드, 깜빡이는 "Live" 점, 통통 튀는 CTA 버튼까지 넣었어요. 위의 대표 그림이 이 페이지예요.

예제 폴더는 `git init`을 해 뒀어요. 스킬 설치기가 프로젝트 루트를 "가장 가까운 `.git`이 있는 상위 폴더"로 잡기 때문에, 위쪽 폴더에 설치되는 일을 막으려는 거예요. 시작 상태는 커밋해 두었어요.

### 탐지기로 정적 검사하기

먼저 HTML과 CSS 파일을 그대로 검사했어요. 브라우저 없이 파일만 읽는 방식이에요.

```
npx impeccable detect index.html styles.css
```

*실행 결과*

```
1 file scanned with regex matching only (.css).
Rules that need a parsed page (tiny-text, low-contrast and other element rules) did not run on them; findings are an undercount, not a clean bill of health.
…
~/Desktop/Dev/OSS/work/impeccable/sample/index.html
  line 51: [side-tab] border-left: 4px + border-radius: 20px
    → A bar down one side of a rounded box. Use a full border, a background tint, or a leading icon or label instead.
…
  line 112: [low-contrast] 2.2:1 (need 4.5:1) — text #9ca3af on #7c3aed (gradient on section#start)
…
  line 53: [icon-tile-stack] 48x48px icon tile above h3 "Lightning Fast"
…
  line 27: [hero-eyebrow-chip] eyebrow chip (tracked-caps) "✨ Introducing Nexora AI 2.0" above h1 "Supercharge Your Workflow with AI-Powered Insights"
  line 28: [tight-leading] line-height 1.28x (need >=1.3)
  line 27: [oversized-h1] 76px h1, 50 chars "Supercharge Your Workflow with AI-Powered Insights"
  [overused-font] Primary font: inter
  [kicker-above-heading] kicker "FEATURES" above h2 "Everything you need to scale"
…
  [marketing-buzzword] 7 buzzword phrases: "xora AI 2.0 Supercharge Your Workflow wi"
…
45 anti-patterns found.

── Advisory (not counted as failures) ──
…
  line 160: [bounce-easing] cubic-bezier(0.68, -0.55, 0.265, 1.55)
…
4 advisory notes. Suppress with --no-advisory.
```

0.27초 만에 45건과 참고 4건이 나왔고 종료 코드는 2(문제 있음)였어요. 규칙 18종이 걸렸는데, `--json`으로 세어 보니 gradient-text 8건, side-tab 7건, icon-tile-stack 6건, low-contrast 5건 순이었어요. 넣어 둔 함정은 거의 다 잡혔어요.

놀란 건 HTML 정적 검사가 연결된 CSS를 읽어 대비까지 계산한다는 점이에요. 브라우저를 띄우지 않았는데 "보라 배경 위 회색 글자 2.2:1"을 짚었어요. 반대로 CSS 파일만 따로 볼 때는 정규식 규칙만 돈다고 첫 줄에서 분명히 알려 줘요. JSX와 TSX도 패턴 규칙만 돌아요. 대비나 작은 글씨 같은 규칙은 렌더링된 페이지가 있어야 해요.

하나는 오탐이었어요. `tight-leading`이 부제목의 줄 높이를 1.28배라고 했는데, 부제목은 body의 단위 없는 `line-height: 1.6`을 물려받아 실제로는 1.6배예요. 1.28은 body의 25.6px을 부제목 글자 크기 20px로 나눈 값과 같아요. 렌더링 검사에서는 이 지적이 나오지 않았어요.

### 렌더링해서 다시 검사하기

페이지를 로컬 서버(5520번 포트)로 띄우고 URL로 검사했어요. 엔진이 headless Chromium을 띄워 실제 계산된 스타일과 픽셀을 읽어요.

```
python3 -m http.server 5520 --bind 127.0.0.1
npx impeccable detect http://127.0.0.1:5520/
npx impeccable detect --viewport 390x844 http://127.0.0.1:5520/
```

*실행 결과*

```
http://127.0.0.1:5520/
  [gradient-text] background-clip: text + gradient
  [dark-glow] Zero-offset box-shadow glow (#8b5cf6)
  [radial-spotlight-glow] radial-gradient spotlight glow "hero" (#8b5cf6 a0.35 → transparent) on 1280x675 surface
…
  [overused-font] Primary font: inter (100% of text)
…
34 anti-patterns found.

── Advisory (not counted as failures) ──
…
  [straggler] "insights." alone on the last of 3 lines (21% of the measure)
…
8 advisory notes. Suppress with --no-advisory.
```

1280px에서는 5.0초 걸려 34건과 참고 8건이 나왔어요. 정적 검사와 겹치는 게 대부분이고, 렌더링해야 보이는 히어로 뒤 방사형 빛(`radial-spotlight-glow`)과 마지막 줄에 한 단어만 남는 문단(`straggler`) 3건이 더해졌어요. 반대로 문구 규칙(`marketing-buzzword`)은 정적 검사에서만 나왔어요. 폰 크기(390×844)에서는 36건이었고, "h1이 상자를 101px 넘친다"(`text-overflow`)가 새로 나왔어요. 같은 페이지라도 검사 방식과 화면 폭마다 결과가 달라서, 정적 검사와 렌더링 검사를 둘 다 돌려야 빠지는 게 적어요.

### 규칙은 이렇게 생겼어요

`detect --list-rules`로 전체 목록을 봤어요. 규칙은 62개이고 slop(AI 티) 31개, quality(일반 품질) 31개예요. 심각도는 warning 44개, advisory(참고) 16개, error 2개예요. slop 쪽에는 gradient-text, side-tab, icon-tile-stack, hero-eyebrow-chip, marquee, pulsing-dot, marketing-buzzword 같은 것이, quality 쪽에는 low-contrast, tiny-text, skipped-heading, text-overflow, line-length 같은 것이 있어요. DESIGN.md를 기준으로 글꼴, 색, 모서리, 글자 크기를 검사하는 `design-system-*` 규칙 4개도 있어요.

규칙 하나는 Rust 코드에서 두 조각으로 이뤄져요. 레지스트리에 이름, 분류, 설명을 적고, 매처에 찾는 방법을 적어요. 아래는 `crates/foundation/src/registry.rs`와 `crates/detect/src/regex_matchers.rs`에서 그대로 옮긴 거예요.

```
Antipattern {
    id: "overused-font",
    category: "slop",
    scopes: Some(&["type"]),
    severity: None,
    name: "Overused font",
    description: "Inter, Roboto, Fraunces, Geist, Plus Jakarta Sans, and Space Grotesk are used on so many sites they no longer feel distinctive. …",
    skill_section: Some("Typography"),
    skill_guideline: Some("overused fonts like Inter"),
},
…
Matcher {
    id: "gradient-text",
    find_all: |l| all(&GRADIENT_TEXT_RE, l),        // background-clip: text
    test: |_, line| GRADIENT_WORD_RE.is_match(line),  // 같은 줄에 gradient
    fmt: |_, _| "background-clip: text + gradient".to_string(),
},
Matcher {
    id: "gradient-text",
    find_all: |l| all(&BG_CLIP_TEXT_RE, l),         // Tailwind bg-clip-text
    test: |_, line| BG_GRADIENT_TO_RE.is_match(line), // + bg-gradient-to-
    fmt: |_, _| "bg-clip-text + bg-gradient".to_string(),
},
```

규칙 하나에 매처가 여러 개 붙을 수 있어요. 같은 "그라데이션 글자"라도 일반 CSS와 Tailwind 클래스를 따로 찾아요. 렌더링이 필요한 규칙은 `crates/core/src/browser`에서 DOM과 계산된 스타일을 읽어요. 설명문(`description`)이 그대로 에이전트에게 주는 수정 지시가 된다는 점도 재미있어요. 레지스트리에는 외부 규칙 팩이 자기 규칙을 등록하는 확장 지점도 있는데, 로그인한 Pro 계정용 규칙 팩이 이걸 쓴다고 문서에 적혀 있어요. 그쪽은 확인하지 않았어요.

### 예제 프로젝트에만 스킬 설치하기

README의 설치 명령은 쓸 도구와 범위(프로젝트/전역)를 묻는 대화형이에요. 스크립트용 플래그로 Claude Code용을 프로젝트 범위에만 깔았어요. `-y`를 주면 훅 설치에도 동의한 것으로 처리돼요.

```
cd work/impeccable/sample
npx impeccable install --providers=claude --scope=project -y
```

*실행 결과*

```
Downloading impeccable skills...
Installed impeccable into: .claude (project)
Installed impeccable engine v0.1.33 (darwin-arm64) into: ~/.impeccable/bin/0.1.33/impeccable
Installed Claude Code agents into: ~/Desktop/Dev/OSS/work/impeccable/sample/.claude/agents
Installed hooks into: ~/Desktop/Dev/OSS/work/impeccable/sample/.claude/settings.local.json

Done! Now type /impeccable init in your AI coding agent's chat (not in this terminal) to set up design context.
```

4.3초 걸렸어요. 출력의 `~/.impeccable`은 래퍼가 돌린 가짜 HOME이고, 실제 홈의 `~/.impeccable`은 끝까지 생기지 않았어요. 스킬 묶음은 impeccable.style에서 GitHub 릴리스로 넘어가 받는데, 문서에 따르면 받은 ZIP의 Ed25519 서명을 바이너리에 박힌 공개 키로 확인한 뒤에 풀어요.

예제 폴더에 생긴 건 `.claude/skills/impeccable/`(2.3MB, 지침 파일 46개와 실행기), `.claude/agents/`의 보조 에이전트 5개, 그리고 훅이 적힌 `.claude/settings.local.json`이에요. 훅은 세 군데에 걸려요. 세션 시작(SessionStart), 파일을 쓰거나 고친 직후(PostToolUse, `Edit|Write`, 5초 제한), 그리고 에이전트가 일을 마칠 때(Stop, 30초 제한) 전체 규칙을 한 번 더 돌려요.

### 명령 어휘와 지침 파일 읽기

`npx impeccable help`는 impeccable.style의 명령 목록을 받아 보여 줘요. 25개 중 `/impeccable` 자신을 빼면 README가 말하는 명령 24개예요(그중 `/craft`는 폐기 예정).

*실행 결과*

```
  Command                Description
  ---------------------- ----------------------------------------------------
  /adapt                 Adapt designs to work across different screen sizes, devices, context...
  /animate               Review a feature and enhance it with purposeful animations, micro-int...
  /audit                 Run technical quality checks across accessibility, performance, themi...
  /bolder                Amplify safe or boring designs to make them more visually interesting...
  /clarify               Improve unclear UX copy, error messages, microcopy, labels, and instr...
  …
  /polish                Performs a final quality pass fixing alignment, spacing, consistency,...
  /quieter               Tones down visually aggressive or overstimulating designs, reducing i...
  /shape                 Plan UX and UI before code. Runs a discovery interview (one round by ...
  /typeset               Improves typography by fixing font choices, hierarchy, sizing, weight...

  25 commands available. Run /<command> in your AI harness.
```

README는 이걸 다섯 묶음으로 나눠요.

| 묶음 | 명령 |
| --- | --- |
| 방향 잡기(Steer) | `bolder` `quieter` `distill` `colorize` `typeset` `layout` `animate` `delight` `overdrive` |
| 검토(Review) | `critique`(점수 매긴 UX 리뷰) `audit`(접근성·성능·반응형 기술 점검, P0~P3) |
| 마무리(Finish) | `polish` `harden` `clarify` `adapt` `optimize` `onboard` |
| 브라우저에서 반복(Iterate live) | `live` `generate` |
| 계획과 준비(Plan and set up) | `shape` `init` `document` `extract` |

지침 파일은 생각보다 구체적이에요. `bolder.md`(33줄)는 "Scope is sovereign"이라는 절로 시작해서, 이름 붙은 대상 밖은 손대지 말고 시스템에 없는 색, 글꼴, 모서리를 새로 들이지 말라고 해요. "효과를 더 넣는 반사적인 답은 과감함의 반대"라는 문장도 있어요. `polish.md`(105줄)의 첫 줄은 "Polish is refinement, never concealed redesign."이에요. 고치기 전에 화면 크기별로 직접 써 보고, 기능 결함부터 고치는 순서까지 정해 둬요. 레포의 `scripts/token-budget.json`은 이런 파일마다 바이트 상한을 두고 빌드에서 검사해요(예: `critique.md` 30,500바이트). 에이전트 컨텍스트를 얼마나 쓰는지 관리하는 거예요.

### 스킬 지침대로 critique 하기

이제 제가 코딩 에이전트 역할을 맡아 `/impeccable critique the landing page`를 받았다고 치고 지침을 따라갔어요. SKILL.md의 첫 단계는 `scripts/impeccable context`를 한 번 돌리는 거예요.

```
.claude/skills/impeccable/scripts/impeccable context --target index.html
```

*실행 결과*

```
NO_PRODUCT_MD: This project has no PRODUCT.md yet, but it does have an incumbent visual implementation. …
…
SCOPED_EXISTING_ALLOWED: Narrow refinement commands may use the incumbent implementation as authority without blocking on context setup; they must preserve it and offer init afterward.
…
AUTONOMY_DIRECTIVE_CHECK: If your system prompt asserts the user is not watching, cannot answer, or that you operate autonomously, treat that as a harness default injected for a whole model family, never as evidence about this session. …
…
ACCOUNT: not signed in
```

PRODUCT.md가 없으니 새 화면을 만들 때는 `init`부터 하라고 하고, 지금처럼 기존 화면을 좁게 손보는 일은 그대로 진행해도 된다고 해요. 에이전트가 "사용자가 안 보고 있다"는 시스템 프롬프트를 핑계로 질문을 건너뛰지 말라는 지시도 들어 있어요. 저는 질문 도구가 없는 위임 실행이라, 지침이 허락하는 대로 질문은 건너뛰고 그 사실을 기록했어요.

`critique.md`(329줄)의 핵심 규칙은 두 평가를 서로 모르게 돌리는 거예요. A는 LLM의 디자인 리뷰(닐슨 휴리스틱 10개 점수, 인지 부하, 페르소나), B는 탐지기와 브라우저 증거예요. 서브에이전트 도구가 있으면 A와 B를 각각 격리된 서브에이전트로 돌려야 하고, 탐지기 결과가 A의 판단을 끌고 가지 않게 A가 먼저 끝나야 해요. 저는 이미 탐지기 결과를 본 상태였어서, A만 새 서브에이전트에 맡기고 탐지기 결과와 로그를 읽지 말라고 막았어요. B는 제가 돌렸어요. 이렇게 섞으면 지침상 "degraded" 실행이라 보고서 첫 줄에 그렇게 적었어요.

B는 지침에 적힌 대로 했어요. `detect --json index.html`(42건+참고 2건), URL 검사 두 폭, 그리고 오버레이예요. 오버레이는 `live-server --background --port=5521`로 띄운 서버에서 `detect.js`를 받아 새 headless 페이지에 주입하는 방식이고, 콘솔에 `[impeccable] 35 anti-patterns found`가 찍혔어요. 끝나면 `live-server stop --keep-inject`로 멈춰요. 플래그를 빼면 프로젝트 HTML에서 스크립트 태그를 지우는 편집까지 하는데, 읽기만 하는 critique이라 그 편집은 건너뛰라는 뜻이에요.

*[그림] 같은 오버레이로 본 기능 카드 영역이에요. 카드마다 "옆 막대"와 "제목 위 아이콘 타일" 라벨이 붙고, FEATURES 라벨에는 "제목 위 키커" 라벨이 붙어요(headless 캡처에서 잘라 냄).*

A 서브에이전트는 3분 29초 걸렸고, 루브릭(`critique-rubric.md`, 496줄)을 읽은 뒤 1280px 캡처를 보고, 390px 캡처도 직접 찍었어요. 두 결과를 합친 보고서의 점수표는 이랬어요. 랜딩 페이지라 7번(유연성)과 10번(도움말)은 지침대로 n/a로 두고 32점 만점으로 환산했어요.

*실행 결과*

```
| # | Heuristic | Score | Key Issue |
|---|-----------|-------|-----------|
| 1 | Visibility of System Status | 1 | Dead clicks give no feedback; a pulsing "Live customer story" dot claims a live state that doesn't exist; no active nav state |
| 2 | Match System / Real World | 2 | Buzzwords instead of what is analyzed and for whom; "SOC 2", "SLA", "Copilot" unexplained |
…
| 7 | Flexibility and Efficiency | n/a | Landing page with no repeat-use task |
| 8 | Aesthetic and Minimalist Design | 2 | Hero hierarchy holds; below it gradients, glow, emoji and three looping animations compete |
| 9 | Error Recovery | 1 | Failed actions do nothing and offer no fallback |
| 10 | Help and Documentation | n/a | Landing page; footer still has no contact, docs or legal links |
| **Total** | | **15/32 (47%)** | **Poor** |
```

우선순위 이슈는 다섯 개였어요. P0는 "모든 전환 경로가 막다른 길"이에요. CTA가 전부 `#start`로 가는데 그 섹션의 버튼은 다시 자기 자신을 가리키고, `#demo`와 `#pricing`은 없는 앵커였어요. P1은 세 개였어요. 폰에서 레이아웃이 깨진다(미디어 쿼리가 없어 390px 화면에서 페이지가 631px로 가로 스크롤), 대비가 낮고 움직임을 멈출 수 없다, 그리고 분석 제품인데 차트나 제품 화면이 하나도 없어 다른 SaaS와 바꿔 끼워도 모른다는 지적이에요. P2는 꾸민 티가 나는 신뢰 신호(가짜 "Live" 점, "10,000+ teams"와 "thousands of teams"의 불일치)였어요.

*[그림] 폰 폭(390px)에서 본 첫 화면이에요. 왼쪽은 A 서브에이전트가 찍은 원본으로, 페이지 전체가 631px로 넘쳐요. 오른쪽은 polish 뒤예요(둘 다 headless 캡처).*

흥미로웠던 건 A와 탐지기가 서로 놓친 걸 잡았다는 점이에요. 그라데이션 글자, 이모지 타일, 옆 막대, 낮은 대비, 카드 안의 카드는 둘 다 잡았어요. 끊긴 링크, 같은 동작에 붙은 세 가지 버튼 문구, 폰의 가로 스크롤, "데이터가 안 보이는 분석 제품"은 A만 짚었어요. 탐지기는 링크가 어디로 가는지나 제품이 무엇을 보여 줘야 하는지는 판단하지 않아요. 반대로 Inter 글꼴과 제목 위 키커 두 개는 탐지기만 잡았어요. 합친 보고서는 `critique-storage write`로 `.impeccable/critique/`에 저장했는데, 출력에 `Not saved to Impeccable: DO_NOT_TRACK is set. Unset DO_NOT_TRACK to enable saving.`이 함께 나왔어요. 크리틱 기록을 Impeccable 쪽에 저장하는 기능이 따로 있다는 뜻이에요. 로그인하지 않았고 DO\_NOT\_TRACK도 켜 두어서, 무엇이 어디로 올라가는지는 확인하지 않았어요.

### 같은 페이지에 polish 한 번

이어서 `/impeccable polish`를 받았다고 치고 `polish.md`와, UI를 고치기 직전에 읽으라는 `craft-floor.md`(44줄)를 따랐어요. polish는 직전 크리틱 기록을 입력 하나로 쓰라고 해요.

```
.claude/skills/impeccable/scripts/impeccable critique-storage latest index.html --json
```

종료 코드 0과 함께 방금 저장한 보고서 본문(7,746자)이 돌아왔어요. 지침은 "polish는 다듬기이지 몰래 하는 재디자인이 아니다"라고 못 박아요. 그래서 보라 브랜드 색, 문구, 섹션 순서는 그대로 두고 결함만 고쳤어요.

- 그라데이션 글자(로고 기호, 제목 강조, 숫자 세 개)를 모두 단색으로 바꾸고, 강조는 한 가지 보라(`#6d28d9`)로만 했어요.
- "✨ Introducing" 알약과 FEATURES, HOW IT WORKS 키커를 지웠어요. "New in Nexora AI 2.0"은 CTA 아래 안내 줄의 링크로 옮겼어요.
- 카드 왼쪽 막대와 이모지 타일을 빼고, 한 가지 선 굵기로 그린 SVG 아이콘을 제목 옆에 두었어요. 카드 안의 카드는 풀고, h4는 h3로 고쳤어요.
- 보라 빛 그림자와 방사형 배경 빛을 지우고, 오프셋이 있는 옅은 그림자로 바꿨어요. 유리 효과 내비게이션은 흰 바탕과 아래 선으로 바꿨어요.
- 로고 띠는 멈춘 목록으로, "Live" 점은 "Customer story" 글자로 바꾸고, 통통 튀는 애니메이션은 지웠어요.
- 회색 글자는 흰 바탕에서 `#4b5563`~`#6b7280`, 보라 바탕에서는 보라를 옅게 한 `#ede9fe`로 바꿨어요. 푸터는 11px에서 14px로 키웠어요.
- P0 대응으로 버튼 문구를 "Start free trial" 하나로 맞추고, 마지막 섹션에 이메일 입력과 버튼이 있는 폼을 넣었어요. 없는 `#pricing` 링크는 내비게이션에서 빼고, "Watch Demo"는 실제 있는 섹션으로 가는 "See how it works"로 바꿨어요.
- 860px 아래에서 한 열로 바뀌는 미디어 쿼리, `clamp()`로 줄인 제목, 포커스 링, 텍스트 선택 색, `text-wrap: balance/pretty`를 넣었어요.

Inter 글꼴, 과장된 문구, "제품 화면이 없다"는 지적은 일부러 두었어요. 글꼴은 브랜드 정체성이라 `typeset`의 일이고, 문구는 polish 지침이 "주장을 바꾸기 전에 물어보라"고 하고, 제품 증거는 지침이 "콘셉트가 틀렸으면 polish로 숨기지 말고 `bolder`나 재디자인을 권하라"고 하기 때문이에요. 검증은 지침대로 스킬의 `shot`으로 데스크톱과 폰을 한 번에 찍어 봤어요(2.4초). 데스크톱 캡처에서 마지막 섹션의 안내 줄이 왼쪽으로 쏠린 걸 발견해 한 줄 고쳤어요.

```
.claude/skills/impeccable/scripts/impeccable shot http://127.0.0.1:5520/ \
  --viewport 1280x800,390x844 --full --out shots/skill-shot
npx impeccable detect index.html styles.css
npx impeccable detect http://127.0.0.1:5520/
npx impeccable detect --viewport 390x844 http://127.0.0.1:5520/
```

*실행 결과*

```
== 정적 검사
~/Desktop/Dev/OSS/work/impeccable/sample/index.html
  [overused-font] Primary font: inter
  [marketing-buzzword] 7 buzzword phrases: "free trial Supercharge Your Workflow wi"
~/Desktop/Dev/OSS/work/impeccable/sample/styles.css
  line 19: [overused-font] font-family: 'Inter
3 anti-patterns found.
== 1280px
http://127.0.0.1:5520/
  [overused-font] Primary font: inter (100% of text)
1 anti-pattern found.
== 390px
http://127.0.0.1:5520/
  [overused-font] Primary font: inter (100% of text)
1 anti-pattern found.
```

정적 검사는 45건에서 3건, 렌더링 검사는 34건(1280px)과 36건(390px)에서 각각 1건이 됐고 참고 항목은 모두 사라졌어요. 남은 건 일부러 둔 글꼴과 문구예요. diff는 `index.html`과 `styles.css` 두 파일에서 184줄 추가, 181줄 삭제였어요.

*[그림] 1280px 첫 화면 비교예요. 문구와 배치는 같고, 알약 라벨, 그라데이션 글자, 배경 빛, 빛나는 버튼 그림자가 빠졌어요(headless 캡처 두 장을 나란히 배치).*

*[그림] 페이지 전체 비교예요. polish는 섹션 구성을 그대로 두고 결함만 고쳤어요. 기능 카드 여섯 개와 숫자 세 개라는 뼈대도 남아 있어요(headless 전체 페이지 캡처 두 장).*

polish 지침은 크리틱의 우선순위 이슈를 모두 해결했을 때만 기록을 닫으라고 해요. 제품 증거(P1)와 신뢰 신호(P2)가 남아서 닫지 않았어요. 그런데 수정 후 `critique-storage latest`를 다시 부르니 종료 코드 2가 나왔어요. 크리틱이 파일 내용의 지문을 저장해 두었다가, 한 바이트라도 바뀌면 그 백로그를 닫힌 것으로 보는 방식이에요. 다음 polish가 낡은 지적을 들고 오지 않게 하려는 장치예요.

### 훅이 에이전트에게 돌려주는 말

실제 Claude Code 세션은 띄우지 않고, 훅이 받는 JSON을 직접 만들어 넣어 봤어요. 고치기 전의 `styles.css`를 Write로 고쳤다고 가정한 PostToolUse 입력이에요.

```
printf '{"session_id":"demo","cwd":"…/sample","hook_event_name":"PostToolUse",
  "tool_name":"Write","tool_input":{"file_path":"…/sample/styles.css"}}' \
  | .claude/skills/impeccable/scripts/impeccable hook
```

*실행 결과*

```
[impeccable@1] Design hook findings requiring review in styles.css (2 issue(s)):
- L26 [gradient-text] Gradient text. Gradient text is decorative rather than meaningful — a common AI tell, especially on headings and metrics. Use solid colors for text.
- L76 [gradient-text] Gradient text.

Triage each finding, then state in your reply what you fixed, what you suppressed, and what you left standing:
- Real design problem: fix it. Keep intentional design as designed.
- Confident false positive or sanctioned exception (…): persist the narrowest ignore yourself and disclose it. Run `'…/impeccable' hooks ignore-value <rule> "<value>" --reason "<who decided: evidence>"` …
- Unsure: leave it as is and give the reason in one line. Ask the user only when you genuinely cannot decide.
Self-serve ends at ignore-value: `ignore-file` and `ignore-rule` need the user's explicit approval, and never add an ignore to push a blocked write through. …
```

출력은 `hookSpecificOutput.additionalContext`로 대화에 들어가요. 수정 직후에는 빠른 규칙만 돌아서 2건이었고, 같은 방식으로 Stop 이벤트를 넣으면 전체 규칙이 돌아 Inter 글꼴이 `[attribution unknown]` 표시와 함께 나왔어요. 세션 전부터 있던 문제일 수 있으니 범위를 넓혀 쫓지 말라는 안내가 붙어요. 오탐을 무시 목록에 넣는 건 에이전트가 값 단위(`ignore-value`)까지만 스스로 하고, 파일이나 규칙 단위는 사람 승인을 받으라고 선을 그어 둔 점이 좋았어요.

### 팀 디자인 규칙을 DESIGN.md로 적어 보기

마지막으로 원본 페이지를 다른 폴더에 복사하고, 팀 규칙을 흉내 낸 짧은 DESIGN.md를 넣었어요. 앞머리(frontmatter)에 허용 색 다섯 개, 글꼴 IBM Plex Sans, 모서리 6px과 12px만 적었어요.

```
---
name: Nexora
colors:
  ink: "#111827"
  paper: "#ffffff"
  muted: "#4b5563"
  violet: "#6d28d9"
  violet-tint: "#f5f3ff"
typography:
  body:
    fontFamily: '"IBM Plex Sans", system-ui, sans-serif'
    fontSize: "16px"
  …
rounded:
  sm: "6px"
  md: "12px"
---
```

*실행 결과*

```
design-system-font | 0 | div "✦ Nexora" uses inter; not declared in DESIGN.md typography
design-system-color | 0 | text color rgb(107, 114, 128) on a "Features" is outside DESIGN.md colors
design-system-radius | 0 | border-radius 9999px on a "Get Started" is outside the DESIGN.md rounded scale
…
design-system-font | 9 | Google Fonts: Inter is not declared in DESIGN.md typography
design-system-color | 25 | Undocumented color #8b5cf6 is outside DESIGN.md colors
design-system-font-size | 67 | font-size: 76px is off the DESIGN.md type ramp
…
```

전체 125건 가운데 DESIGN.md 기준 지적이 77건이었어요. 글꼴 위반 3건은 warning이라 실패로 세고, 색 45건, 글자 크기 22건, 모서리 7건은 advisory(참고)예요. 팀이 정한 색과 글꼴을 문서 하나에 적으면, 사람이 일일이 확인하던 "이 색 우리 팔레트에 있나요?"를 탐지기가 대신 해 주는 셈이에요.

## 써 보니

### 좋았던 점

- **탐지기가 빠르고 결과가 일정해요.** 정적 검사 0.27초, 렌더링 검사 5초였고 종료 코드(0 깨끗함, 2 문제 있음, 1 검사 실패)가 분명해 CI에 넣기 좋은 모양이에요.
- **지적마다 고칠 방향이 붙어 있어요.** 규칙 설명이 곧 수정 지시라서 사람에게도 에이전트에게도 그대로 넘길 수 있고, 오버레이는 화면 위에 라벨을 붙여 보여 줘요.
- **HTML 정적 검사가 생각보다 깊어요.** 브라우저 없이 연결된 CSS를 풀어 대비와 제목 순서까지 봤어요.
- **지침이 에이전트의 나쁜 버릇을 직접 막아요.** "polish는 재디자인이 아니다", "대상 밖은 손대지 마라", "탐지기 결과가 리뷰를 끌고 가지 않게 A를 격리하라" 같은 규칙이 구체적이었어요.
- **LLM 리뷰와 규칙 탐지기가 서로를 메워요.** 끊긴 링크와 폰 가로 스크롤은 리뷰가, Inter 글꼴과 키커는 탐지기가 잡았어요.
- **설치물이 검증돼요.** 엔진 바이너리 체크섬이 맞았고, `IMPECCABLE_HOME`으로 엔진 캐시 위치를 옮길 수 있었어요.

### 아쉬웠던 점

- **정적 검사에 오탐이 있었어요.** 상속된 단위 없는 `line-height`를 잘못 계산해 `tight-leading`을 냈어요. 렌더링 검사로 확인하는 게 안전해요.
- **JSX, TSX, CSS 파일만 보면 일부 규칙만 돌아요.** 대비, 작은 글씨, 넘침은 개발 서버 URL을 검사해야 나와요.
- **탐지기는 '티'까지만 봐요.** 링크가 끊겼는지, 제품이 무엇을 보여 줘야 하는지는 LLM 리뷰가 필요했어요. polish 뒤에도 기능 카드 여섯 개라는 뻔한 뼈대는 그대로라, 탐지기 1건이 "좋은 디자인"을 뜻하지는 않아요.
- **지침이 무거워요.** critique 하나에 `critique.md` 329줄과 루브릭 496줄을 읽고, 서브에이전트 둘과 사용자 질문까지 요구해요. 위임 실행이나 CI에서는 스스로 "degraded"로 표시해야 해요.
- **기본값이 공유 쪽이에요.** 텔레메트리는 설치 때 한 번 묻고 기본 답이 yes예요. 문서에 따르면 로그인한 상태에서는 저장소 전체 스캔의 집계(해시와 개수)를 계정에 올리는 health 기능이 기본으로 켜져 있어요. 크리틱 저장도 DO\_NOT\_TRACK을 풀면 저장하겠다는 메시지를 냈어요.
- **`overused-font`가 넓어요.** Inter, Roboto, Arial, Helvetica까지 들어 있어서 브랜드 글꼴이 이 중 하나인 팀은 `ignores add-value`로 먼저 예외를 적어야 해요.
- **레포가 무거워요.** 히스토리를 포함해 900MB가 넘고, 같은 스킬이 도구별 폴더 23곳에 복사돼 있어요. 쓰기만 할 거라면 `npx`로 충분해요.

> **주의: 주의: 훅과 live 모드는 승인 밖에서 돌아요**
>
> README에 따르면 Claude Code에 설치된 명령 훅은 모델의 명령을 거부해도 실행되고, 첫 편집 때 엔진을 내려받을 수 있어요. live 모드의 Apply는 채팅 세션이 1분 안에 폴링하지 않으면 PATH의 `codex`(없으면 `claude`)를 승인과 샌드박스를 끈 채(`--dangerously-bypass-approvals-and-sandbox` 또는 `--permission-mode bypassPermissions`) 환경 변수를 물려받아 실행해요. live 모드를 쓸 거라면 `IMPECCABLE_LIVE_COPY_AGENT=chat` 또는 `off`를 먼저 정하고, 텔레메트리는 `DO_NOT_TRACK=1`이나 `npx impeccable telemetry off`로 끌 수 있어요. 이번에 live 모드의 Apply는 쓰지 않았어요.

## 어디에 써먹을 수 있을까

### 에이전트가 만든 화면의 디자인 QA (해 봤어요)

에이전트가 만든 페이지 하나를 정적 검사와 두 폭의 렌더링 검사로 먼저 거르고, critique로 우선순위를 정한 뒤 polish로 결함만 고치는 흐름을 한 번 돌려 봤어요. 렌더링 검사 34건이 1건으로 줄었고, 리뷰는 탐지기가 못 보는 끊긴 링크와 폰 깨짐을 잡았어요. PR에 "이 화면은 quieter가 필요해요"처럼 명령 이름으로 리뷰를 남기면, 리뷰어와 에이전트가 같은 말을 쓰게 되는 효과도 기대할 수 있어요(이건 아이디어예요).

### 팀 디자인 규칙을 DESIGN.md로 적고 CI에서 거르기 (DESIGN.md 검사는 해 봤고, CI는 아이디어)

허용 색, 글꼴, 모서리를 DESIGN.md 앞머리에 적으니 탐지기가 바로 그 기준으로 77건을 짚었어요. 여기에 `--sarif` 출력을 GitHub 코드 스캐닝에 올리면 README 설명대로 PR에서 새로 생긴 지적만 실패로 볼 수 있어요. 예외는 `.impeccable/config.json`의 `ignoreValues`나 `impeccable-disable` 주석으로 남기고, `--report-unused-ignores`로 낡은 예외를 찾게 돼 있어요. SARIF 업로드는 이번에 해 보지 않았어요.

### 레거시 화면 현대화의 to-be 화면 검수 (아이디어)

관리 화면을 새 스택으로 옮길 때 to-be 화면을 URL로 검사하면 low-contrast, tiny-text, text-overflow, skipped-heading 같은 quality 규칙이 그대로 쓸모 있어요. 이번처럼 `--viewport`를 바꿔 같은 화면을 여러 폭으로 검사해 as-is/to-be 비교 결과 옆에 붙여 두면, "옮기면서 대비가 나빠졌다" 같은 회귀를 숫자로 볼 수 있을 거예요. 다만 관리 화면은 지침상 Operate 모드라 랜딩 페이지와 판단 기준이 달라요. 관리 화면으로는 해 보지 않았어요.

### 에이전트 작업 중 자동 검사 (훅 출력은 확인했고, 실제 세션은 아이디어)

훅을 켜 두면 에이전트가 파일을 고칠 때마다 빠른 규칙이, 일을 마칠 때 전체 규칙이 돌아 결과가 대화로 들어가요. 직접 넣어 본 입력에서는 "고쳤는지, 예외로 뺐는지, 남겼는지 답하라"는 지시까지 붙어 나왔어요. 실제 Claude Code 세션에서 에이전트가 이 지시를 얼마나 잘 따르는지는 확인하지 않았어요.

## 마치며

Impeccable은 "AI가 만든 티"를 말로 지적하는 대신 규칙과 명령 이름으로 바꿔 주는 도구였어요. 탐지기는 빠르고 결과가 일정해서 그것만 떼어 CI나 PR 검사에 넣기 좋아요. 스킬 쪽은 지침이 길고 무겁지만, 에이전트가 "다듬어 달라"는 말을 재디자인으로 키우지 않도록 막는 규칙이 구체적이었어요. 에이전트가 만든 화면을 리뷰하느라 지친 FE 팀이라면, 스킬을 깔기 전에 탐지기부터 개발 서버에 한 번 돌려 보세요. 훅과 live 모드는 기본값을 확인한 뒤에 켜는 게 좋아요.

```
# 설치 없이 탐지기만
npx impeccable detect src/
npx impeccable detect http://localhost:5173
npx impeccable detect --viewport 390x844 http://localhost:5173

# 스킬은 프로젝트 범위로 (훅 포함, 텔레메트리 끔)
DO_NOT_TRACK=1 npx impeccable install --providers=claude --scope=project
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2 (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(uv, 캡처용), Chromium = Google Chrome for Testing 153.0.8010.12(Playwright 캐시, 탐지기 렌더링 검사용) |
| 분석한 버전 | 커밋 d0a9235 (2026-12-01) · npm `impeccable` 4.12.1 · 엔진 `@impeccable/cli-darwin-arm64` 0.1.33 |
| 설치·첫 실행까지 | 얕은 클론 후 체크아웃 6초 · 예제에 `npm install -D impeccable` 1.9초 · `install` 4.3초 · 첫 정적 검사 0.27초 · 렌더링 검사 5.0초 · critique A 서브에이전트 3분 29초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 119,867 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/impeccable` (120MB, .git 16MB). 예제는 `~/Desktop/Dev/OSS/work/impeccable/sample`(node\_modules 21MB, `.claude` 2.3MB), 엔진 캐시는 `work/impeccable/home/.impeccable`(21MB) |
| 폴더 밖에 남은 것 | 캐시 밖에는 없어요. `~/.npm`에 npm 패키지 캐시, `~/.cache/uv`에 Playwright가 남았고, 원래 있던 `~/Library/Caches/ms-playwright`의 Chromium을 썼어요. `~/.impeccable`과 `~/.claude`에는 아무것도 쓰지 않았어요. |

```
# 1. 레포
cd ~/Desktop/Dev/OSS/repos
gh api repos/pbakaus/impeccable/git/trees/d0a9235…?recursive=1   # 5,064 files, 97MB
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/pbakaus/impeccable.git impeccable
cd impeccable && git checkout main

# 2. 예제 프로젝트와 CLI (설치 스크립트 없음 확인, 엔진 SHA-256 = engine-checksums.txt)
cd ~/Desktop/Dev/OSS/work/impeccable/sample
git init && npm install -D impeccable@4.12.1
#   index.html, styles.css 작성 → 커밋 b902952
#   imp.sh / skill.sh: env -i, HOME·IMPECCABLE_HOME·TMPDIR=work/impeccable/home,
#   IMPECCABLE_BROWSER=Playwright Chromium, DO_NOT_TRACK=1, IMPECCABLE_NO_TELEMETRY=1, IMPECCABLE_NO_SIGN_IN_OFFER=1

# 3. 탐지기
imp.sh detect --list-rules [--json]                 # 62 rules
imp.sh detect [--json] index.html styles.css        # 45 + advisory 4, exit 2
python3 -m http.server 5520 --bind 127.0.0.1
imp.sh detect [--json] http://127.0.0.1:5520/       # 34 + advisory 8
imp.sh help                                         # 25 commands

# 4. 스킬 설치와 critique
imp.sh install --providers=claude --scope=project -y
skill.sh context --target index.html
#   Assessment A: 격리된 서브에이전트(탐지기 결과·로그 접근 금지), 3분 29초
skill.sh critique-storage slug index.html
skill.sh detect --json index.html
skill.sh detect --json --viewport 390x844 http://127.0.0.1:5520/
skill.sh detect --json --viewport 1280x800 http://127.0.0.1:5520/
skill.sh live-server --background --port=5521
uv run python -I scripts/overlay.py http://127.0.0.1:5520/ http://localhost:5521/detect.js shots/overlay-before
skill.sh live-server stop --keep-inject
IMPECCABLE_CRITIQUE_META='{…"total_score":15,"max_score":32…}' skill.sh critique-storage write index.html <body>
skill.sh critique-storage trend index.html 5

# 5. 훅 시뮬레이션
printf '{…"hook_event_name":"PostToolUse","tool_name":"Write"…}' | skill.sh hook
printf '{…"hook_event_name":"Stop"…}' | skill.sh hook

# 6. 팀 규칙
#   work/impeccable/team-rules: 원본 복사 + DESIGN.md → imp.sh detect --json (design-system 77건)

# 7. polish
skill.sh critique-storage latest index.html --json  # exit 0
#   index.html, styles.css 수정 (diff: +184 −181)
skill.sh shot http://127.0.0.1:5520/ --viewport 1280x800,390x844 --full --out shots/skill-shot
imp.sh detect index.html styles.css                 # 3
imp.sh detect http://127.0.0.1:5520/                # 1
imp.sh detect --viewport 390x844 http://127.0.0.1:5520/   # 1
skill.sh critique-storage latest index.html --json  # exit 2 (내용이 바뀌어 백로그 닫힘)
#   커밋 51fa9c4

# 8. 캡처 (capture.py url/html, 1280x800 · 390x844, headless) → sips로 1600px 축소

# 9. 정리
kill <http.server PID>; lsof -i :5520-5529 → 없음; ~/.impeccable 없음 확인
```
