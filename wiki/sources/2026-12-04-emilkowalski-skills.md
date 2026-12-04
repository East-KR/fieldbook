---
name: 2026-12-04-emilkowalski-skills
description: "원문 글: Sonner 만든 Emil Kowalski의 스킬 21개, 확인 모달 애니메이션과 레이아웃 밀림에 써 봤어요. emilkowalski/skills는 Sonner·Vaul을 만든 디자인 엔지니어 Emil Kowalski가 애니메이션, 제스처, 레이아웃 밀림, 최악의 데이터 시험 같은 UI 판단 기준을 SKILL.md로 묶은 레포예요."
metadata:
  type: "article"
  title: "Sonner 만든 Emil Kowalski의 스킬 21개, 확인 모달 애니메이션과 레이아웃 밀림에 써 봤어요"
  date: "2026-12-04"
  repo: "emilkowalski/skills"
  tags: ["AI×FE", "에이전트 스킬", "애니메이션", "디자인 QA", "성능"]
  reading_minutes: 26
  byline: "2026년 12월 4일 읽는 데 26분 github.com/emilkowalski/skills 커밋 f2a50de (2026-12-02)"
  human_page: "../../site/2026-12-04-emilkowalski-skills.html"
---

# Sonner 만든 Emil Kowalski의 스킬 21개, 확인 모달 애니메이션과 레이아웃 밀림에 써 봤어요

emilkowalski/skills는 Sonner·Vaul을 만든 디자인 엔지니어 Emil Kowalski가 애니메이션, 제스처, 레이아웃 밀림, 최악의 데이터 시험 같은 UI 판단 기준을 SKILL.md로 묶은 레포예요.

## 세 줄 요약

- 스킬 21개(파일 33개, 398KB)가 들어 있고 절반이 애니메이션이에요. 훅, MCP, 텔레메트리는 없고, 실행 코드는 레이아웃 밀림을 재는 `shifts.cjs` 하나예요. 스킬은 그의 디자인 철학을 정리해 옮긴 지침이고, 실행 중에 블로그나 강의를 받아 오지는 않아요. 5개(`review-animations` 포함)는 사람이 `/이름`으로 불러야만 돌아요.
- 같은 모델의 하위 세션 둘에게 확인 모달 애니메이션을 시켰더니, 스킬이 없는 쪽도 Emil의 곡선 `cubic-bezier(0.23, 1, 0.32, 1)`과 `scale(0.96)`을 골랐어요(폴더 이름에 emilkowalski가 들어 있었던 영향일 수 있어요). 차이는 순서와 타이밍이었어요. 스킬 쪽은 모달이 사라진 뒤에 행을 바꿨어요. 각자 `/review-animations`를 돌리자 스킬 없는 쪽은 Block(닫힘 150ms, `ease-in-out`), 스킬 쪽은 승인이 나왔어요. `fix-layout-shift`는 느린 4G에서만 생기는 밀림을 찾아 CLS를 0.0929에서 0으로 만들고 전후 영상까지 남겼어요. 대신 휴대폰 표가 가로 스크롤로 바뀌었어요. `break-ui`는 12건을 찾았고, 화면이 하얗게 비는 오류도 그중 하나예요.
- 에이전트가 짠 화면의 모션, 로딩 중 밀림, 실제 데이터에서 깨지는 곳을 점검하고 싶은 FE 개발자에게 맞아요. 스킬 파일만 복사하면 되는 가벼운 구성이에요. 다만 `fix-layout-shift`는 Chrome·ffmpeg·`playwright-core`가 필요하고, 이번에 15분이 걸렸어요. 고치는 과정에서 화면 배치까지 바꾸니 diff를 보고 받아들이세요.

코딩 에이전트에게 "모달에 애니메이션 좀 넣어 줘"라고 하면 대개 돌아가는 코드가 나와요. 그런데 그게 괜찮은 모션인지는 판단하기 어려워요. 몇 ms가 맞는지, 어떤 곡선을 써야 하는지, 닫힐 때도 같은 속도여야 하는지, '동작 줄이기' 설정은 어떻게 할지 같은 것들이요. README는 바로 이 지점을 겨냥해요. 에이전트가 들어오는 애니메이션에 `ease-in`을 쓰거나, 반투명 그림자 대신 진한 테두리를 고르는 작은 실수가 쌓여서 화면이 "그저 그렇게" 된다는 거예요.

만든 사람이 Sonner(토스트)와 Vaul(드로어)을 만든 Emil Kowalski라서 더 궁금했어요. 별은 2026-12-04 기준 62,507개예요. 레거시 화면을 새 스택으로 옮기다 보면 확인 모달, 목록 갱신, 늦게 오는 데이터 같은 곳에서 to-be 화면이 덜컹거리는 일이 생기는데, 이 스킬들이 거기에 바로 닿아 있어요. 그래서 다른 스킬 글과 같은 주문 조회 예제 앱으로 애니메이션 만들기와 리뷰, 레이아웃 밀림 고치기, 최악의 데이터로 깨 보기를 직접 시켜 봤어요.

## 판단 기준을 숫자로 적어 둔 스킬 묶음

레포는 `skills/` 아래 폴더 21개와 Claude Code 플러그인 정의(`.claude-plugin/`), README, 짧은 치트시트 두 장이 전부예요. 커밋은 73개이고 그중 71개가 Emil Kowalski 본인 것이에요. 2026-03-16에 만들어졌고, 마지막 커밋은 2026-12-02의 `Fix Snyk findings in fix-layout-shift`예요. 라이선스는 MIT예요. README 표에는 20개만 나오고 `write-swift`는 빠져 있어요.

| 묶음 | 스킬 | 무엇을 시키나 |
| --- | --- | --- |
| 애니메이션 만들기 | `animate`, `choreograph`, `gestures`, `animate-expo` | 애니메이션 하나를 처음부터 짜기, 여러 요소의 순서와 겹침 맞추기, 손가락을 1:1로 따라가는 드래그·시트, React Native·Expo용 |
| 애니메이션 점검 | `review-animations`\*, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `animation-performance` | diff 리뷰(Block/승인), 코드베이스 감사와 실행 계획서 쓰기, 움직일 만한 곳 찾기, 필요 없는 모션 빼기, 프레임 드롭 원인 찾기 |
| 참고 지식 | `emil-design-eng`, `apple-design`, `animation-vocabulary` | 그의 디자인 엔지니어링 철학 전체, WWDC 디자인 원칙을 웹으로 옮긴 것, "그 통통 튀는 거 뭐라고 불러요?"에 답하는 용어집 |
| UI 품질 | `fix-layout-shift`, `break-ui`, `mobile-native` | 느린 망에서 밀림을 재고 원인을 고치고 전후 영상 남기기, 최악의 데이터로 깨 보기, 폰에서 웹앱이 앱처럼 느껴지게 하기 |
| 도구·흐름 | `pick-ui-library`\*, `prototype`\*, `ask-emil`\*, `learn-taste`\*, `ask-sonner` | 그가 고른 라이브러리 목록, 여러 시안을 전환기로 비교, 어떤 스킬을 쓸지 안내, 세션에서 받은 디자인 지적을 DESIGN.md 규칙으로, Sonner 사용법 |
| 따로 | `write-swift` | Swift 6 동시성 등 최신 Swift 작성법(42,776바이트로 가장 큼) |

표에서 \*표가 붙은 5개는 머리말에 `disable-model-invocation: true`가 있어요. 에이전트가 요청을 보고 스스로 고를 수 없고, 사람이 `/review-animations`처럼 불러야 해요. 리뷰는 기본이 "지적"이라 사람이 원할 때만 돌게 한 것으로 보여요. 나머지 16개는 설명이 늘 에이전트에게 보이는데, 이름과 설명을 목록 한 줄씩으로 합치면 8,774바이트예요.

스킬 본문은 판단 순서와 숫자로 되어 있어요. `animate`는 곡선보다 먼저 "이게 움직여야 하나"를 묻게 해요. 하루 100번 넘게 쓰는 동작(단축키, 명령 팔레트)은 "No animation. Ever."이고, 모달·토스트처럼 가끔 쓰는 것만 표준 애니메이션을 허용해요. 그다음 목적을 한 단어로 대지 못하면 만들지 말라고 해요. 값은 표에서 가져오라고 못 박아요.

```
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);        /* strong ease-out for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);    /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);     /* iOS-like drawer curve (Ionic) */

| Modals, drawers | 200–500ms |
**Never `scale(0)`.** Start from `scale(0.9–0.97)` + `opacity: 0`.
```

`review-animations`는 "Default to flagging; approval is earned"로 시작해요. 기준 10개(목적, 빈도, `ease-out`, 300ms 이하, 시작 위치, 중간에 끊을 수 있는지, GPU 속성, 접근성, 들어올 때와 나갈 때의 비대칭, 일관성)로 보고, 결과는 Before/After/Why 표와 Block 또는 Approve 판정으로만 내게 해요. 그 밖에 21개 중 18개에는 첫 응답 문구가 정해져 있어요. 질문 없이 부르면 "I'm ready to review your animations…"처럼 한 줄만 답하고 기다려요.

### 블로그를 받아 오지는 않아요

스킬이 그의 블로그나 강의를 실행 중에 가져오는지 찾아봤어요. 스킬 파일에 있는 외부 주소는 `emilkowal.ski/ui/you-dont-need-animations` 같은 글 링크, `easing.dev` 같은 참고 사이트, `pick-ui-library`의 라이브러리 홈페이지, 각 스킬의 `aiforui.dev/skills/…` 소개 페이지뿐이에요. 읽어 오라는 지시는 없어요. 내용은 "Distilled from Emil Kowalski's design engineering philosophy"라고 적힌 대로 스킬 파일 안에 이미 옮겨져 있어요. 유료 강의 주소는 어디에도 없어요.

### 설치 경로와 딸려 오는 것

README는 두 가지 설치를 안내해요. `npx skills@latest add emilkowalski/skills`와 Claude Code 플러그인(`/plugin marketplace add emilkowalski/skills` → `/plugin install emil@emilkowalski`)이에요. 플러그인으로 넣으면 `/emil:animate`처럼 이름 앞에 `emil:`이 붙어요. `plugin.json`에는 이름·설명·아이콘만 있고 훅, MCP, 에이전트가 없어서, 어느 쪽으로 넣어도 같은 스킬 파일만 들어가요. 설치 스크립트도 없어요.

실행 코드는 `fix-layout-shift/scripts/shifts.cjs`(275줄) 하나예요. Playwright로 페이지를 열어 Layout Instability API로 밀림을 기록하고, 영상을 찍고, `compare`에서 시스템 `ffmpeg`로 전후 영상을 붙여요. 브라우저는 기본으로 설치된 Google Chrome(`channel: "chrome"`)을 쓰고 `CHROME_PATH`로 바꿀 수 있어요. 바깥으로 나가는 요청은 설정한 `baseURL`을 여는 것뿐이에요. 마지막 커밋은 Snyk 지적을 고친 것인데, 보고서에 요소의 글자 대신 선택자만 적게 바꿨어요. 페이지에 사용자가 쓴 글이 에이전트가 읽는 보고서로 들어가지 않게 하려는 거예요. 같은 커밋에서 로그인 세션 저장 명령(`login`)도 생겼어요. 사용자가 브라우저에서 직접 로그인하고 세션을 `storageState` 파일로 저장해서, 비밀번호가 에이전트를 거치지 않게 해요. 레포에는 내용이 "You get a before and after video of every fix." 한 줄인 `skills/fix-layout-shift/Untitled` 파일과 빈 `.pl` 파일도 들어 있어요. 설치하면 `Untitled`도 함께 복사돼요.

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 했어요. 클론은 `repos/emilkowalski-skills`(2.0MB, 커밋 f2a50de)에, 나머지는 모두 `work/emilkowalski-skills` 안에 뒀어요. 예제는 다른 스킬 글과 같은 `order-admin`이에요. React 19.3.1과 Vite 8.3.8로 만든 주문 조회 화면이고, 사내 공통 컴포넌트 `Button`·`Input`과 주문 10건이 있어요. 여기에 공통 기준선(스킬 없는 같은 모델이 만든 주문일 필터와 취소 확인 모달)을 그대로 적용한 상태에서 시작했어요. 모달은 네이티브 `<dialog>`이고 애니메이션은 없어요.

> **주의: 에이전트 실행은 흉내예요**
>
> Claude Code를 직접 띄우지 않고, 같은 모델(Claude Opus 5.5)의 새 하위 세션을 띄워 흉내 냈어요. 세션 규칙(프로젝트 폴더 밖은 읽지 않기, 확인은 `npx vite build`까지, git 금지 등)과 과제 문장은 같게 주고, 스킬 쪽에만 Claude Code처럼 스킬 이름과 설명 목록을 앞에 붙였어요. 맞는 스킬이 있으면 SKILL.md를 읽고 따르라는 한 줄도 넣었어요. 사람이 부르는 스킬은 "개발자가 `/review-animations …`를 입력했다"는 메시지로 대신했어요. 과제마다 한 번씩만 돌렸어요. 한 가지 더 있어요. 두 프로젝트 경로에 모두 `work/emilkowalski-skills`가 들어 있었고, 스킬 없는 세션의 생각 요약에 "Emil Kowalski's principles를 떠올린다"는 줄이 나왔어요. 경로 이름이 영향을 줬는지는 확인할 수 없어서, 스킬 없는 쪽을 '아무것도 모르는 기준'으로 보면 안 돼요.

### 예제 프로젝트에만 설치하기

skills CLI를 가짜 HOME과 텔레메트리 끄는 변수로 감싸서 예제 프로젝트에만 21개를 모두 넣었어요.

```
W=~/Desktop/Dev/OSS/work/emilkowalski-skills; cd $W/app-emil
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/emilkowalski/skills.git
◇  Repository cloned
◇  Found 21 skills
●  Installing all 21 skills
…
◇  Installed 21 skills ───────────────────────────────╮
│  ✓ animate (copied)                                 │
│    → ./.claude/skills/animate                       │
…
│  ✓ review-animations (copied)                       │
│    → ./.claude/skills/review-animations             │
│  ✓ write-swift (copied)                             │
│    → ./.claude/skills/write-swift                   │
└  Done!  Review skills before use; they run with full agent permissions.
elapsed: 2.298788000s
```

2.3초 걸렸어요. `.claude/skills/` 아래 파일 33개가 클론과 똑같이 복사됐고, 커밋 SHA와 해시를 적은 `skills-lock.json`이 생겼어요. 설치 요약에는 `./.agents/skills/…`라고 나왔지만 실제로는 `.claude/skills`만 생겼어요. 다른 스킬 글에서도 본 표시 차이예요. 가짜 HOME에는 npx 캐시 9.1MB만 남았어요.

### 실험 1: 확인 모달에 애니메이션 넣기

기준선 앱을 두 벌 복사해서 한쪽(`app-plain`)은 스킬 없이, 다른 쪽(`app-emil`)은 스킬 21개를 넣고 같은 문장을 줬어요.

```
취소 확인 모달이 열리고 닫힐 때 뚝 나타났다 사라져서 딱딱해 보여요. '주문 취소'를 누르면 그 행의 상태가
'취소'로 바뀌는데, 너무 순식간이라 뭐가 바뀌었는지 잘 안 보여요. 모달 열림·닫힘과 취소 뒤 행 변화에
애니메이션을 넣어 주세요.
```

스킬 쪽 세션은 첫 도구 호출에서 바로 `animate/SKILL.md`를 읽었어요. 이어서 `animate/RECIPES.md`와 `choreograph/SKILL.md`를 통째로 읽고, `emil-design-eng`과 `review-animations/STANDARDS.md`는 필요한 부분만 grep으로 찾았어요. 사람만 부르는 `pick-ui-library`도 파일을 직접 열어 봤어요. 목록에서 숨겨도 파일은 읽을 수 있다는 뜻이에요. 답장 첫머리의 "판단 근거"에는 스킬의 빈도·목적 단계가 그대로 나와요. "주문 취소는 하루에 몇 번 하는 일이라 애니메이션을 넣어도 됩니다."

결과를 놓고 보니 두 쪽이 생각보다 많이 닮았어요. 둘 다 라이브러리 없이 CSS `@starting-style`로 열림을 처리했어요. 닫을 때는 `data-closing` 속성으로 퇴장 전환을 먼저 돌리고, 끝난 뒤에 `dialog.close()`를 불렀어요. Esc도 `cancel` 이벤트를 막아 같은 길로 보냈어요. 곡선은 둘 다 `:root`에 `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`을 새로 만들어 썼어요. 스킬의 표에 있는 바로 그 값이에요. 시작 크기는 둘 다 `scale(0.96)`이었어요.

|  | 스킬 없음 | emil 스킬 |
| --- | --- | --- |
| 읽은 스킬 파일 | 없음 | animate SKILL·RECIPES, choreograph SKILL 전체와 그 밖의 일부 |
| 세션 시간 · 도구 호출 · 토큰 | 377.9초 · 11번 · 89,420 | 378.8초 · 23번 · 120,326 |
| 추가/삭제 줄 (코드 줄) | +103 / −23 (89) | +83 / −7 (67) |
| 새 의존성 · 빌드 JS(gzip) | 0 · 223.87 kB (70.20) | 0 · 223.78 kB (70.16) |
| 모달 열림 / 닫힘 | 200ms / 150ms | 250ms / 200ms |
| 상태 글자가 바뀌는 때 | 클릭 7ms 뒤, 모달 아래에서 | 모달이 닫힌 197ms 뒤 |
| 취소한 행 강조 | 배경색 1000ms `ease-in-out`, 400ms 지연 | 배경색 1500ms `ease`, 40%까지 유지 |
| 상태 글자 | 250ms, 4px 올라오며 나타남 | 200ms 페이드만 (움직이지 않음) |
| 동작 줄이기 | 크기·이동 빼고 페이드 | 크기 빼고 페이드 |

줄 수와 시간은 git diff와 Agent 결과에서, 시간 값은 아래 headless 측정에서 가져왔어요. 기준선 빌드는 JS 223.27 kB(gzip 69.96)였으니 두 쪽 모두 0.5kB 남짓 늘었어요. 스킬 쪽은 스킬 파일을 읽느라 도구 호출이 두 배, 토큰이 35% 더 들었지만 시간은 거의 같았어요.

차이는 순서에 있었어요. 스킬 없는 쪽은 '주문 취소'를 누르는 순간 상태를 바꾸고, 강조를 400ms 미뤄서 모달이 걷힌 뒤에 보이게 했어요. 스킬 쪽은 `onConfirm`을 클릭이 아니라 모달의 `close` 이벤트로 옮겨서, 모달이 다 사라진 뒤에 행이 바뀌게 했어요. 어느 버튼으로 닫혔는지는 `dialog.returnValue`로 구분해서 Esc를 두 번 눌러도 확인한 취소가 빠지지 않게 했어요. 상태 글자를 움직이지 않은 것도 스킬에서 왔어요. `animate`는 "data the user is reading or acting on should not move for style"이라고 적고 있고, 세션도 "표의 데이터라서 행은 움직이지 않고 색만 바뀝니다"라고 답했어요.

### headless로 시간과 프레임 확인하기

두 앱을 127.0.0.1의 5251·5252 포트에 띄우고 Playwright(headless Chromium)로 확인했어요. 버튼을 누른 직후 `document.getAnimations()`로 무엇이 몇 ms 도는지 적고, '주문 취소' 뒤에는 `close` 이벤트와 상태 칸이 바뀌는 시점을 기록했어요. `reduced_motion="reduce"`로도 한 번 더 돌렸어요.

```
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5251/ plain shots/probe
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5252/ emil shots/probe
```

*실행 결과*

```
plain | no-preference | 주문 취소 직후 애니메이션 | ['dialog.modal transition opacity 150ms … cubic-bezier(0.23, 1, 0.32, 1)', …,
  'tr.just-cancelled animation row-cancelled 1000ms delay 400ms … keyframe-easing ease-in-out',
  'span.status-changed animation status-changed 250ms delay 150ms … keyframe-easing cubic-bezier(0.23, 1, 0.32, 1)']
plain | no-preference | 주문 취소 타임라인 | ['0ms 주문 취소 클릭', '7ms 상태 칸 → 취소', '8ms 시작 opacity@DIALOG 150ms', …, '160ms dialog close 이벤트', …]
plain | reduce | 열림 직후 애니메이션 | ['dialog.modal transition opacity 200ms …', 'dialog.modal::backdrop transition opacity 200ms …']
emil | no-preference | 주문 취소 타임라인 | ['0ms 주문 취소 클릭', '1ms 시작 opacity@DIALOG 200ms', '1ms 시작 transform@DIALOG 200ms',
  '1ms 시작 opacity@DIALOG::backdrop 200ms', '197ms 상태 칸 → 취소', '197ms dialog close 이벤트',
  '197ms 시작 row-cancelled@TR 1500ms', '197ms 시작 status-in@TD 200ms', '3007ms 끝']
emil | reduce | 열림 직후 애니메이션 | ['dialog.modal transition opacity 250ms …', 'dialog.modal::backdrop transition opacity 250ms …']
emil | reduce | 콘솔 경고·오류 | 없음
```

두 쪽 모두 '동작 줄이기'에서는 크기 변화(`transform`)가 빠지고 투명도만 남았어요. 스킬이 말하는 "gentler, not zero" 그대로예요. 닫기, Esc, Esc 두 번 연타 모두 모달이 닫히고 주문은 그대로였고, 콘솔 오류도 없었어요. 프레임은 CDP `Animation.setPlaybackRate`로 재생 속도를 10분의 1로 낮춰서 찍었어요. 스킬이 권하는 "느린 재생으로 확인하기"를 headless로 한 셈이에요.

*[그림] 모달이 열리는 모습(위: 스킬 없음 200ms, 아래: emil 스킬 250ms). 같은 곡선이라 96ms에 이미 대부분 보이고, 눈으로는 거의 구분되지 않아요. 재생 속도 0.1배에서 찍은 프레임이고, 시간은 애니메이션 기준으로 환산했어요.*

*[그림] ORD-1003에서 '주문 취소'를 누른 뒤(왼쪽: 스킬 없음, 오른쪽: emil 스킬). 128ms에 모달은 두 쪽 모두 거의 사라졌어요. 스킬 없는 쪽은 행이 이미 강조되고 상태 글자는 150ms 지연 때문에 잠깐 비어 있어요. 스킬 쪽은 아직 '결제완료'와 버튼 그대로이고, 256ms에 바뀐 뒤 769ms까지 강조를 진하게 붙잡아요. 바뀐 행이 낮아지는 것도 보여요.*

공통 동작 시나리오(`behave.py`, 21개 확인)도 돌렸어요. 날짜 필터, 포커스, Tab 순서, 배경 클릭 차단, Esc, 닫기, 주문 취소는 두 쪽 모두 기준선과 같았어요. 딱 한 줄이 달랐어요. 스킬 쪽은 '주문 취소'를 누른 바로 다음에 읽으면 상태가 아직 "결제완료"예요. 상태가 200ms 뒤에 바뀌도록 설계했으니 당연한 결과지만, 클릭 직후 값을 확인하는 E2E 테스트가 있다면 기다리는 코드로 바꿔야 해요.

*실행 결과*

```
plain-anim | 주문 취소 뒤 ORD-1001 상태 | 취소
emil-anim | 주문 취소 뒤 ORD-1001 상태 | 결제완료
```

### 실험 2: 각자 만든 것에 /review-animations

이어서 두 세션에 각자 만든 모션을 리뷰하게 했어요. 스킬 없는 쪽에는 이때 처음으로 `review-animations` 하나만 설치해 줬어요. 같은 세션이 자기 코드를 리뷰한 것이라 후한 쪽으로 기울 수 있다는 점은 감안해 주세요. 결과는 갈렸어요.

*실행 결과*

```
[스킬 없음 → 판정: Block]
| `styles.css:29` 닫힘 `transition-duration: 150ms`
| 닫힘 `200ms`. 열림(`styles.css:24-25`)은 `250ms`로 올려 닫힘보다 길게 유지
| STANDARDS의 모달 시간은 200–500ms인데 150ms는 그보다 짧습니다. …
  150ms면 약 28ms에 66%, 50ms에 88%가 사라집니다. …
| `styles.css:40` 붉은 바탕 `ease-in-out` | `ease` | STANDARDS에서 색 변화는 `ease`입니다. …
| `App.jsx:70-74` 취소 후 버튼이 빠지면서 행 높이가 줄어듦 … | 표 행 높이를 버튼 있는 행에 맞춰 고정 | …
**판정: Block**
통과(Approve)하려면 "시간과 easing이 기준 범위 안"이어야 하는데,
닫힘 150ms와 색 변화의 `ease-in-out`이 기준을 벗어납니다.

[emil 스킬 → 결정: 승인]
| `src/styles.css:22` … status-in 200ms …
| 지우고 행 배경색 강조만 남깁니다 …
| 행이 바뀐 뒤 80ms 안에 페이드의 92%가 끝납니다. …
| `src/App.jsx:106-107, 113` 행 변화가 200ms 퇴장 전환이 끝난(`finished`) 뒤 `close` 이벤트에서 시작됨
| 먼저 녹화로 확인합니다. …
| … 그 뒤 약 100~120ms 동안 아무것도 안 움직이다가 행이 바뀝니다. …
| `src/App.jsx:61-63` 취소 뒤 버튼이 사라지면서 행 높이가 줄어듦(이번 변경 전부터 있던 문제)
| 버튼이 있든 없든 행 높이를 같게 맞춥니다(fix-layout-shift로 따로 처리) | …
```

스킬 없는 쪽이 Block을 받은 두 가지(닫힘 150ms, 색 변화의 `ease-in-out`)는 정확히 스킬 쪽이 처음부터 다르게 한 부분이에요(200ms, `ease`). 스킬을 처음부터 넣으면 리뷰에서 걸릴 값을 미리 피한다고 볼 수 있어요. 다만 두 번 모두 한 번씩만 돌린 결과예요. 스킬 쪽이 받은 첫 지적은 자기가 넣은 상태 글자 페이드를 지우라는 것이었어요. 고치는 방법의 첫 순위가 "애니메이션 지우기"인 스킬다운 지적이에요. 두 리뷰 모두 곡선이 시간에 따라 얼마나 진행되는지를 직접 계산해서 근거로 댔어요. 스킬 쪽은 이를 위해 임시 스크립트를 프로젝트 안에 만들었다가 지웠어요. 리뷰는 스킬 없는 쪽이 160.0초·도구 4번, 스킬 쪽이 218.1초·도구 6번이었고, 둘 다 코드는 건드리지 않았어요.

두 리뷰가 모두 짚은 것이 하나 더 있어요. 취소 버튼이 사라지면 그 행이 낮아져서 아래 행들이 튀어 오른다는 점이에요. 사실 두 세션 모두 첫 답장에서 이미 이 문제를 "손대지 않은 것"으로 적었어요. 기준선 모달에서부터 있던 문제라서, 다음 실험에서 `fix-layout-shift`가 이걸 어떻게 다루는지 봤어요.

### 실험 3: 늦게 오는 데이터로 밀리는 화면 고치기

기준선 앱을 하나 더 복사해서 실제 화면에서 흔한 밀림 두 개를 일부러 넣었어요. 하나는 `/api/notice.json`에서 받아 제목 아래에 끼우는 점검 공지, 다른 하나는 `/api/summary.json`의 월 합계가 와야 그려지는 건수 줄이에요. 둘 다 자리를 비워 두지 않았어요. 빌드를 `python3 -m http.server`로 5253 포트에 띄우고, 스킬과 별개로 만든 측정 스크립트로 먼저 쟀어요.

```
uv run --quiet --with playwright==1.63.0 python -I scripts/cls_probe.py http://127.0.0.1:5253/ before
```

*실행 결과*

```
before | slow4g | mobile | CLS 0.0929 | shifts 2 | 3080ms 0.0693 [table.orders dy=74, section.filters dy=74]; 3107ms 0.0236 [table.orders dy=43]
before | slow4g | desktop | CLS 0.0317 | shifts 2 | 2966ms 0.0194 [table.orders dy=57, section.filters dy=57]; 2976ms 0.0123 [table.orders dy=43]
before | fast | mobile | CLS 0 | shifts 0 |
before | fast | desktop | CLS 0 | shifts 0 |
```

제 맥에서 그냥 열면 밀림이 하나도 잡히지 않아요. 느린 4G와 캐시 끔을 걸어야 표가 74px, 이어서 43px 내려가요. 휴대폰 폭에서는 합쳐서 117px로 행 하나보다 커요. 그런데 CLS는 0.0929라서 흔히 쓰는 "좋음" 기준(0.1)은 통과해요. 스킬의 말투 지침이 "사용자는 숫자가 0.1을 넘었는지가 아니라 버튼이 움직였는지를 신경 쓴다"고 적은 이유가 여기 있어요. 첫 번째 규칙인 "Slow, cold, and two widths, every time"도 같은 얘기예요.

세션에는 "처음 열 때 표가 덜컹 내려가요. 휴대폰에서 '취소'를 누르려다 다른 행 버튼을 누를 뻔했다는 말도 들었어요. 화면이 밀리는 걸 찾아서 고쳐 주세요."라고만 했어요. 이 세션에는 headless 브라우저와 5253 포트 사용을 허락하고, Playwright 캐시에 있는 Chromium 경로를 알려 줬어요. 세션은 스킬 목록에서 `fix-layout-shift`를 골랐고, 스킬 순서대로 진행했어요. `playwright-core@1.63.0`을 devDependency로 설치하고, `shifts.cjs`를 프로젝트에 복사하고, 화면 하나와 흐름 네 개(이름 검색, 날짜 필터, 주문 취소, 필터한 목록에서 취소)를 설정 파일에 적어 돌렸어요.

*실행 결과*

```
$ node shifts.cjs run shifts.config.cjs before
× / mobile: 2 shifts, CLS 0.0929
× / desktop: 2 shifts, CLS 0.0329
× search-name mobile: 4 shifts, CLS 0.0929
…
× cancel-filtered desktop: 4 shifts, CLS 0.0317

$ node shifts.cjs run shifts.config.cjs after
✓ / mobile: 0 shifts, CLS 0
✓ / desktop: 0 shifts, CLS 0
× search-name mobile: 2 shifts, CLS 0
× filter-date mobile: 1 shifts, CLS 0
✓ cancel-order mobile: 0 shifts, CLS 0
…
$ node shifts.cjs compare before after
out/layout-shift/compare/cancel-filtered-desktop.mp4
…
```

스킬 스크립트의 측정값은 제 스크립트와 휴대폰에서 같았고(0.0929), 데스크톱은 0.0329와 0.0317로 조금 달랐어요. 세션 보고에 따르면 제가 넣은 두 원인 말고도 네 가지가 더 있었어요. 주문을 취소하면 그 행이 12px(휴대폰 19px) 줄어 아래 행 버튼이 올라오는 것, 필터한 목록에서 마지막 버튼이 사라지면 표 열이 옆으로 110px 움직이는 것, 이름을 입력하는 동안 열 너비가 5~15px 흔들리는 것, 스크롤바가 늘 보이는 환경(윈도우 등)에서 공지가 와서 페이지가 길어지면 7px 옆으로 밀리는 것이에요. 마지막 것은 headless의 `--hide-scrollbars`를 끈 별도 스크립트로 확인했어요.

*[그림] compare/home-mobile.mp4의 3.0초 프레임이에요(왼쪽 전, 오른쪽 후, 390px). 빨간 상자는 스크립트가 움직인 요소를 표시한 거예요. 후 화면에서는 공지가 아래로 내려가고, 표는 가로로 스크롤되며 취소 버튼 열이 오른쪽에 붙어 있어요.*

고친 방법은 이래요. 건수 줄은 처음부터 그리고 늦게 오는 월 합계만 줄 오른쪽 끝에 붙였어요. 공지는 아무것도 밀지 않는 페이지 맨 끝으로 옮기고 `position: sticky`로 화면 아래에 붙였어요. 표는 `table-layout: fixed`와 `<colgroup>`으로 열 너비를 고정하고, `--row-control-h: 32px` 변수로 버튼이 있든 없든 모든 행을 53px로 맞췄어요. 여기에 `html { scrollbar-gutter: stable }`을 더했어요. 숨기기, 페이드, 지연으로 덮지 말라는 규칙도 지켰어요. 고친 뒤 제 스크립트로 다시 재니 느린 4G·빠른 망, 두 폭 모두 밀림이 0건이었어요.

*실행 결과*

```
after | slow4g | mobile | CLS 0 | shifts 0 |
after | slow4g | desktop | CLS 0 | shifts 0 |
after | fast | mobile | CLS 0 | shifts 0 |
after | fast | desktop | CLS 0 | shifts 0 |
```

대신 고치면서 화면 설계가 바뀌었어요. 원래 휴대폰 표는 342px에 6열을 우겨넣어서 이름과 상태가 한 글자씩 줄바꿈됐어요. 세션은 그래서 글자가 바뀔 때마다 행 높이가 따라 바뀐다고 보고 표를 가로 스크롤로 바꿨어요. 그 결과 휴대폰에서는 금액과 상태를 보려면 옆으로 밀어야 해요. 공지는 스크롤하는 동안 화면 아래 약 70px를 가려요. 세션은 답장에서 이 대가와 "위에 두고 자리를 미리 비우는" 다른 방법을 함께 적었지만, 고르기 전에 묻지는 않았어요. 스킬 지침에 확인을 받는 단계가 없어요(`audit only`로 부르면 고치기 전에 멈춰요). 점검 공지에는 "점검 중에는 취소 처리가 되지 않아요"라는 중요한 내용이 있어서, 저라면 아래로 내리는 것보다 자리를 비워 두는 쪽을 골랐을 거예요.

시간도 꽤 들었어요. 세션은 899.9초 동안 도구를 36번 썼고 토큰은 157,739였어요. 측정 한 번(5개 대상 × 2폭)이 2분쯤 걸렸어요. 결과물로 `out/layout-shift/`에 영상 30개, 15MB가 남았어요. 스크립트 보고서에는 표가 아니라 버튼이 움직인 건데도 "Moved an interactive element" 칸이 0으로 나오는 한계가 있었어요. 움직인 요소가 `table`로 잡히면 그 안의 버튼은 세지 않아요. 세션은 스크린샷과 영상 프레임을 직접 보고 1·2번을 '오탭(Mis-tap)'으로 분류했어요. "숫자만 보지 말고 영상을 보라"는 규칙이 여기서 쓸모가 있었어요.

세션은 규칙을 두 번 어겼다고 스스로 밝혔어요. 프로젝트 밖의 Playwright 캐시 폴더를 한 번 `ls`로 봤고, 정리 명령에 `git status`가 한 번 섞였어요. 전사로 확인해 보니 둘 다 읽기만 했어요.

### 실험 4: break-ui로 최악의 데이터 넣기

같은 세션에 이어서 "고객 이름이 아주 길거나 금액이 아주 크거나 하는 최악의 경우를 넣어서 한번 깨 봐 주세요"라고 했어요. 세션은 `break-ui`를 골랐고, 스킬 순서대로 진행했어요. 먼저 값마다 길이 제한을 찾았고(스키마·API 타입·`maxLength`가 없어 "제한 없음"이라고 적었어요), 데모 데이터와 같은 모양의 `src/data/orders.worst.js`(45줄)를 만들었어요. 그리고 개발 서버에서만 붙는 Demo data / Worst case / Empty / One / 1,284 rows 전환기를 `?data=` 주소 값으로 연결했어요. 컴포넌트는 건드리지 않고 데이터가 들어오는 경계에서만 바꾸라는 규칙에 따라, `App`에는 `seedOrders` prop 하나만 더했어요.

*[그림] 개발 서버(5255 포트)에서 ?data=worst로 연 390px 화면이에요. 레거시식 긴 주문번호가 주문일과 겹치고, 고객 이름은 고정된 취소 열 밑에 가려져요. 아래쪽 회색 막대가 스킬이 만든 개발용 전환기예요.*

보고는 스킬 형식대로 "깨짐 / 보기 나쁨 / 위태로움" 12건이었고, 고치지 않고 멈췄어요(규칙 5 "Report before fixing"). 몇 개만 옮기면 이래요.

*실행 결과*

```
| 1 | 깨짐 | 월 합계, 고객명 | API가 `{}`를 보냄 / `customer: null` | **화면 전체가 하얗게 빔.** 렌더 중 TypeError가 납니다 | …
| 2 | 깨짐 | 금액 | `amount: null` | 표에 `₩0`으로 나오고, 취소 확인 창도 "금액 ₩0"으로 물어봄. …
| 3 | 깨짐 | 주문번호 | `ORD-20261105-0012847` (레거시식 긴 번호) | 주문일 칸을 침범. 휴대폰에서는 두 글자가 겹쳐 읽을 수 없습니다 | …
| 6 | 보기 나쁨 | 금액 정렬 | `₩128,450,000` 옆에 `₩9,900` | 금액이 왼쪽 정렬이라 자릿수가 안 맞음. 오른쪽 정렬 규칙이 선택자 우선순위에서 짐 | …
| 10 | 위태로움 | 목록 길이 | 1,284행 (이번 달 실제 규모) | 요소 9,552개. 휴대폰(CPU 4배 감속)에서 고객명 입력 한 글자 반응이 최대 256ms (데모 데이터는 24ms) | …
| 11 | 위태로움 | 공지 | 약 120자 공지 | 320px 화면에서 5줄(126px)이 화면 아래에 붙어 행을 가림. 지난번 제가 공지를 아래에 붙여서 생긴 문제입니다 | …
```

1번은 제가 실험 3에서 대충 넣은 코드(`summary.monthTotal.toLocaleString()`)의 진짜 버그예요. 6번 금액 정렬은 기준선부터 있던 CSS 우선순위 문제예요(`.orders td`가 `.num`을 이김). 같은 세션이 실험 3 답장에서도 짚었고, 실험 1·2의 세션들은 짚지 않았어요. 11번에서는 앞 실험에서 자기가 공지를 아래에 붙인 결정이 문제를 만들었다고 스스로 적었어요. "버틴 것"에는 `<b>홍길동</b>`이 태그가 아니라 글자로 나오는 이스케이프, 이모지 닉네임, 한 글자 이름 등을 적었어요. 고객명 `null`과 1,284건의 천 단위 쉼표는 코드만 보고 판단했다고 밝혔어요. 338.8초, 도구 13번이었고, 확인용 스크립트 `break-check.cjs`(78줄)와 전환기 파일은 프로젝트에 남겼어요. 스킬이 픽스처를 "다음 사람의 회귀 테스트"로 남기라고 하거든요.

## 다른 스킬과 비교하면

위키의 [Ponytail](2026-12-01-ponytail.html)은 "덜 짜기" 규칙 한 장과 리뷰 명령으로 코드 양을 줄이는 쪽이었어요. 같은 모달 과제에서 스킬 유무가 코드 양만 바꿨어요. 이번 스킬은 반대로 무엇을 할지보다 어떤 값으로 할지를 정해 줘요. 두 세션의 차이도 코드 양이 아니라 타이밍(150 대 200ms)과 순서에서 났어요. [Impeccable](2026-12-01-impeccable.html)은 탐지기 바이너리로 'AI 티'(글꼴, 그라디언트 등)를 규칙으로 잡는 도구예요. Emil의 스킬에는 탐지기가 없고, 모션과 상호작용의 판단 순서를 글로 줘요. 겹치는 건 Impeccable의 `/animate` 명령 정도예요. 같은 날 본 [Anthropic frontend-design](2026-12-04-anthropic-skills.html)은 화면 전체 미감을 다뤄요. 모션은 원칙 한 문단(사용자 동작에 답하는 모션은 좋고, 섹션마다 붙는 페이드 업은 AI 티)뿐이고 시간·곡선 값은 없어요. 함께 쓰면 Emil 쪽이 값을 채우는 관계로 보여요(함께 돌려 보지는 않았어요).

## 써 보니

### 좋았던 점

- 값이 구체적이에요. 모달 200–500ms, 버튼 누름 100–160ms, `scale(0.9–0.97)` 같은 숫자가 있어서 리뷰가 "느낌상 느려요"가 아니라 "기준 범위 밖"으로 나와요. Block과 승인의 기준도 미리 적혀 있어요.
- 판단 순서가 결과에 보였어요. 빈도와 목적을 먼저 따졌고, "읽는 데이터는 움직이지 않는다"는 원칙 때문에 상태 글자를 움직이지 않았어요. 모달이 사라진 뒤 행을 바꾸는 순서도 스킬 쪽에서만 나왔어요.
- `fix-layout-shift`는 측정 도구까지 함께 와요. 느린 망과 캐시 끔, 두 폭, 흐름별 기록, 빨간 상자가 그려진 전후 영상이 한 번에 나와서 "고쳤어요"를 눈으로 확인할 수 있었어요. 제가 넣지 않은 밀림 네 개도 찾았어요.
- `break-ui`의 최악 데이터가 그럴듯했어요. 아무 글자나 길게 넣지 않고 법인명, 레거시 주문번호, 비회원, null 금액처럼 실제로 올 값을 골라서, 화면이 하얗게 비는 진짜 버그를 찾았어요.
- 훅이나 텔레메트리 없이 마크다운 파일만 복사돼요. 지우기도 폴더만 지우면 돼요.

### 아쉬웠던 점

- 이번 조건에서는 스킬이 없어도 같은 곡선과 같은 구조가 나왔어요. 모델이 이미 그의 글을 아는 데다 경로 이름도 영향을 줬을 수 있어요. 차이를 확실히 보려면 여러 번 돌리고 경로를 중립으로 해야 해요.
- `fix-layout-shift`가 화면 배치를 크게 바꿨어요(휴대폰 표 가로 스크롤, 공지 위치). 그 결정을 묻지 않았고, 다음 실험의 `break-ui`가 그 결정에서 새 문제를 찾았어요. diff를 보고 받아들이는 과정이 꼭 필요해요.
- 무거워요. 레이아웃 밀림 하나에 15분, 영상 15MB, devDependency 하나, 설정 파일 둘이 생겼어요. 스크립트는 기본으로 시스템 Chrome을 쓰고, `compare`에는 ffmpeg가 필요해요.
- 모션을 바꾸면 상태가 바뀌는 시점도 바뀔 수 있어요(스킬 쪽은 200ms 뒤). 기존 테스트가 있다면 함께 손봐야 해요.
- `review-animations`는 사람이 불러야만 돌아요. 에이전트가 모션을 짠 뒤 알아서 리뷰하길 바란다면, 규칙 파일에 따로 적어 둬야 해요.

> **주의: 쓰기 전에 알아 둘 것**
>
> `fix-layout-shift`는 에이전트에게 `npm i -D playwright-core`와 `npx playwright-core install ffmpeg`를 시켜요. 앞의 것은 `package.json`을 바꾸고, 뒤의 것은 Playwright 캐시(`~/Library/Caches/ms-playwright`)에 내려받아요. 이번에는 이미 캐시가 있어서 내려받지 않았어요. 로그인이 필요한 앱이면 `node shifts.cjs login`이 로그인 세션을 `storageState` 파일(기본 `auth.json`)에 저장해요. 이 파일에는 쿠키가 들어 있으니 git에서 빼세요. 스킬도 그렇게 하라고 해요. `break-ui`는 `main.jsx`에 개발용 분기를 넣고 픽스처를 남겨요. 프로덕션 번들에 들어가지 않는지는 세션이 빌드 결과에서 직접 확인했어요.

## 어디에 써먹을 수 있을까

### to-be 화면 모션을 PR 전에 점검하기 (해 봤어요)

확인 모달, 토스트, 드로어처럼 현대화하면서 새로 생기는 모션에 `/review-animations`를 돌리면, 시간·곡선·동작 줄이기를 숫자 기준으로 짚어 줘요. 이번에는 닫힘 150ms와 `ease-in-out`을 잡았어요. 처음부터 `animate`로 만들게 하면 그런 값을 미리 피해요.

### as-is/to-be 비교에 '로딩 중 밀림' 항목 넣기 (해 봤어요, 비교 자동화는 아이디어)

새 스택으로 옮기면 데이터가 API에서 늦게 오면서 레거시에 없던 밀림이 생기기 쉬워요. `shifts.cjs`를 to-be 화면에 돌리면 느린 4G 기준 CLS와 움직인 요소가 화면별로 나와요. 같은 설정을 as-is 화면에도 돌려 나란히 놓는 건 아직 해 보지 않았어요.

### 실데이터 이관 전에 최악 데이터 픽스처 만들기 (해 봤어요)

레거시 데이터에는 긴 주문번호, 빈 고객명, null 금액처럼 데모에 없는 값이 섞여 있기 마련이에요. `break-ui`가 만든 픽스처와 전환기를 남겨 두면 화면을 고칠 때마다 다시 볼 수 있어요. 이 픽스처를 테스트로 묶는 것은 아이디어예요.

### 디자이너와 모션 용어 맞추기 (아이디어)

`animation-vocabulary`는 "팝오버 열릴 때 통통 튀는 거" 같은 설명을 정확한 이름으로 바꿔 주는 용어집이에요. 에이전트나 디자이너에게 모션을 요청할 때 쓸 수 있어 보여요. 이번에는 돌려 보지 않았어요.

## 마치며

Emil Kowalski의 스킬은 "애니메이션을 넣을까 말까, 넣으면 몇 ms에 어떤 곡선으로"를 판단 순서와 숫자로 적어 둔 묶음이에요. 확인 모달 하나로는 스킬 없는 세션도 꽤 비슷하게 해냈지만, 리뷰에서 걸린 값과 모달 뒤에서 상태가 바뀌는 순서는 스킬 쪽에서만 처음부터 맞았어요. 실제로 시간을 벌어 준 건 `fix-layout-shift`와 `break-ui`예요. 측정과 영상, 그럴듯한 최악 데이터로 사람이 놓치기 쉬운 문제를 찾아 줬어요. 다만 고칠 때 화면 설계까지 바꾸니 결과는 꼭 확인하세요. 처음이라면 프로젝트에 리뷰 스킬 하나만 넣고, 에이전트가 짠 모션에 `/review-animations`를 돌려 보는 것부터 권해요.

```
# 프로젝트에 리뷰 스킬 하나만 (텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill review-animations -y
# Claude Code에서
/review-animations 방금 넣은 모달 애니메이션을 리뷰해 주세요
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro, Node 22.23.3, Python 3.14(시스템)·3.13(uv), Playwright 1.63.0(Python), playwright-core 1.63.0(Node), Chromium 153(chromium-1243), ffmpeg(Homebrew) |
| 예제 앱 | order-admin(React 19.3.1, Vite 8.3.8) + 공통 기준선 과제 1·2(`21-armA-task1.diff`, `31-armA-task2.diff`) |
| 설치 | skills CLI 1.9.1, 21개, 2.3초, 가짜 HOME, `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1` |
| 하위 세션 | 3개(같은 모델). S1 스킬 없음(애니메이션 377.9초 → 리뷰 160.0초), S2 emil 스킬(378.8초 → 218.1초), S3 emil 스킬(fix-layout-shift 899.9초 → break-ui 338.8초). 시간은 Agent 결과의 턴별 값이고 전사 타임스탬프와 맞춰 봤어요 |
| 포트 | 5251(스킬 없음), 5252(emil), 5253(밀림 실험 빌드, `http.server`), 5254(기준선), 5255(break-ui 개발 서버). 모두 127.0.0.1, 끝난 뒤 종료 |
| 라이선스 · 스타 | MIT · ★ 62,507, 포크 3,752 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/emilkowalski-skills` (2.0MB) |
| 폴더 밖에 남은 것 | 없음. 캐시만 썼어요(npm·uv 캐시, 기존 Playwright 캐시). 작업 폴더 안의 큰 것: `app-cls/out/` 15MB(영상 30개), 가짜 HOME 9.1MB |

```
# 1. 클론과 메타데이터
git clone --depth 1 https://github.com/emilkowalski/skills repos/emilkowalski-skills
gh api repos/emilkowalski/skills
# 2. 예제 복사, 기준선 적용
cp -R work/_skills-bench/base work/emilkowalski-skills/app-plain
git apply 21-armA-task1.diff; git apply 31-armA-task2.diff   # app-emil, app-cls는 여기서 복사
# 3. app-emil에 21개 설치, app-cls에 같은 파일 복사, app-plain에는 실험 2 직전에 review-animations만
npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill '*' -y
# 4. 하위 세션 S1·S2(애니메이션 요청 → /review-animations), S3(밀림 요청 → 최악의 데이터 요청)
# 5. 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5251/ plain shots/probe
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5252/ emil shots/probe
uv run --quiet --with playwright==1.63.0 python -I work/_skills-bench/behave.py http://127.0.0.1:5251/ plain-anim shots/behave
uv run --quiet --with playwright==1.63.0 python -I scripts/cls_probe.py http://127.0.0.1:5253/ before   # 고친 뒤 after
python3 -I work/_skills-bench/diffstat.py app-plain HEAD~1 HEAD
# 6. 서버 종료와 확인
lsof -nP -iTCP -sTCP:LISTEN | grep -E ':525[0-9]'   # 출력 없음
```
