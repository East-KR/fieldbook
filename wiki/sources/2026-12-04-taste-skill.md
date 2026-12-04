---
name: 2026-12-04-taste-skill
description: "원문 글: taste-skill을 관리자 화면과 카페 홈페이지에 맡겨 봤어요. 별 12만 5천 개 디자인 스킬 taste-skill 2.5.1은 지침 한 장이 아니라, 색·글꼴·사진을 뽑는 스크립트와 headless Chrome 검사기, 끝내기 전 게이트를 묶은 39MB짜리 회사 사이트 키트예요."
metadata:
  type: "article"
  title: "taste-skill을 관리자 화면과 카페 홈페이지에 맡겨 봤어요"
  date: "2026-12-04"
  repo: "Leonxlnx/taste-skill"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA", "화면 비교"]
  reading_minutes: 33
  byline: "2026년 12월 4일 읽는 데 33분 github.com/Leonxlnx/taste-skill 커밋 952435f (2026-11-27), tasteskill 2.5.1"
  human_page: "../../site/2026-12-04-taste-skill.html"
---

# taste-skill을 관리자 화면과 카페 홈페이지에 맡겨 봤어요

별 12만 5천 개 디자인 스킬 taste-skill 2.5.1은 지침 한 장이 아니라, 색·글꼴·사진을 뽑는 스크립트와 headless Chrome 검사기, 끝내기 전 게이트를 묶은 39MB짜리 회사 사이트 키트예요.

## 세 줄 요약

- 레포에 든 스킬은 지금 하나(`design-taste-frontend`)예요. skills.sh는 옮겨 간 옛 이름까지 16개를 보여 주지만 이 레포에서 그 이름으로는 설치되지 않아요. 스킬은 회사·가게 사이트를 만드는 절차예요. 사업 종류를 나누고, 팔레트·글꼴·히어로를 스크립트로 뽑고, 위키미디어 커먼즈에서 사진을 구하고, headless Chrome으로 재고, SKILL.md의 Stop 훅 게이트로 끝내기를 막아요.
- "주문 조회 화면을 관리자용으로 다듬어 달라"는 요청에서는 에이전트가 SKILL.md를 읽고 "회사 홍보 사이트용"이라며 내려놓았고, 결과는 스킬 없는 기준선과 비슷했어요. 다만 스킬의 캡처 도구로 화면을 찍어 보다가 기준선 두 세션이 놓친 390px 가로 밀림을 고쳤어요. 카페 홈페이지에서는 사진이 이끄는, 흔한 AI 페이지와 다른 결과가 나와 게이트를 PASS했지만, 스킬 없는 쪽보다 시간 10.7배(약 100분), 토큰 6배를 썼고 대역 사진 10장과 지어낸 가격 8개가 들어갔어요.
- 회사·가게 사이트 초안을 자주 맡기는 사람에게 맞아요. 관리자·앱 화면에는 맞지 않고, 한국어 페이지는 글꼴·문구 검사·키트의 영어 문구를 따로 챙겨야 해요. 검사기(`consistency.mjs`, `perf.mjs`)만 꺼내 마케팅 페이지 QA에 써도 쓸모 있어요.

FE용 디자인 스킬 목록을 보면 taste-skill이 늘 위쪽에 있어요. GitHub 별이 12만 5천 개(2026-12-04 기준 125,199개)이고, skills.sh에는 이 레포 이름으로 누적 설치 570만 건이 찍혀 있어요. 이름 그대로 "코딩 에이전트에게 안목(taste)을 준다"는 스킬이에요. 레포 설명은 "아트 디렉션, 레퍼런스 이미지, 브라우저 확인으로 흔한 AI 페이지 대신"이라고 적어요.

위키에는 디자인 스킬이 이미 셋 있어요. 지침 한 장인 Anthropic frontend-design, 있는 화면을 검사하고 다듬는 Impeccable, 새 페이지를 지을 때 바닥 규칙을 거는 Hallmark예요. taste-skill은 이 셋과 무엇이 다른지, 그리고 제가 실제로 자주 맡기는 "관리자 화면 다듬기"에 넣으면 무엇이 달라지는지 보고 싶었어요. 레퍼런스 이미지를 어디서 가져오는지, 그때 무엇이 바깥으로 나가는지도 확인할 거리였어요.

## 레포 하나에 스킬 하나, 그리고 39MB짜리 키트

지금 레포에 든 스킬은 하나예요. 폴더 이름은 `skills/taste-skill`이고 설치 이름은 `design-taste-frontend`, 버전은 `tasteskill 2.5.1`이에요. 그런데 skills.sh의 레포 페이지는 아직 16개 이름을 보여 줘요. `high-end-visual-design`, `minimalist-ui`, `gpt-taste`, `imagegen-frontend-web` 같은 예전 스킬들이 각각 37만~46만 설치 수와 함께 남아 있어요. README의 "Moved skills" 표를 보면 이 스킬들은 `Leonxlnx/taste-skill-classics`와 `Leonxlnx/imagegen-skills`로 옮겨졌어요. 그래서 이 레포에서 옛 이름으로 설치하면 실패해요.

```
npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'high-end-visual-design' -y
```

*실행 결과*

```
◇  Found 1 skill
│
■  [SKILLS_NO_MATCHING_SKILLS] No matching skills found for: high-end-visual-design
│  ╰▶ fix: Available skills:
│    - design-taste-frontend
```

2.5.0(2026-11-05)에서 스킬을 통째로 다시 만들었어요. CHANGELOG는 이전 2.1.x의 "디렉션 시트와 앱 화면 파이프라인"을 걷어 내고 "figma.com과 x.ai 수준의 전문 회사 웹사이트"에 맞췄다고 적어요. 이 대목이 뒤의 실험 결과와 이어져요. 지금의 taste-skill은 범용 디자인 감각이 아니라 회사 홍보 사이트를 만드는 절차예요.

SKILL.md는 30,970바이트(381줄)이고, `references/`에 지침 문서 22개(407,143바이트)가 더 있어요. 첫 페이지를 만들기 전에 그중 다섯 개(copy, copy-voice, system, layout-v4, sections)를 "끝까지 읽으라"고 해요. 그 밖에 Node 스크립트 12개(`consistency.mjs` 하나가 11,485줄)와 HTML·CSS·JS 키트가 같이 와서, 설치하면 39MB, 파일 1,631개가 프로젝트에 복사돼요.

| 묶음 | 들어 있는 것 |
| --- | --- |
| 판 짜기 | `scripts/start.mjs`: 업종에 맞춘 팔레트(64개)와 Google Fonts 글꼴 짝(39개)을 뽑아 `<head>` 링크와 `:root` 토큰을 출력. `assets/layout/deal.mjs`: 히어로 배치 11가지 중 하나를 뽑기 |
| 재료 | `assets/starter.html`·`system.css`(기본 틀), 제품 UI 조각 폴더 20개(`assets/ui`), 모먼트 18종, 스크롤 장면 11종, 셰이더 바탕 25종, 3D 오브젝트 15종, 아이콘 파일 932개 |
| 사진·아이콘 | `scripts/photos.mjs`(사진 목록 413장, 위키미디어 커먼즈 검색), `scripts/icons.mjs`(브랜드·UI 아이콘을 로컬 SVG로) |
| 검사 | `scripts/consistency.mjs`(headless Chrome으로 1440·1024·820·768·390px 규칙 검사), `assets/layout/check.mjs`(레이아웃), `scripts/copy-lint.mjs`(문구), `scripts/perf.mjs`(무게·속도), `scripts/shoot.mjs`(캡처) |
| 마감 | `scripts/gate.mjs`: 고칠 수 있는 FAIL이 남으면 끝내지 못하게 막는 게이트. SKILL.md 앞머리의 Stop 훅이 이것을 불러요 |

SKILL.md가 시키는 순서는 이래요. 먼저 의뢰한 사업을 여섯 갈래(`software`, `gaming`, `tech`, `product`, `service`, `place`) 중 하나로 나누고, 게이트를 켜고, 문구를 먼저 다 쓰고, 페이지를 "화면" 단위로 계획해요. 그다음이 이 스킬다운 부분이에요.

> 4. **Deal, never choose by taste.** Each command keeps a history, so pages differ

이름은 "안목"인데, 정작 색·글꼴·히어로 배치·모먼트는 모델이 고르지 말고 스크립트로 뽑으라고 해요. 뽑은 기록을 `.taste-skill/history.json`에 남겨서 같은 폴더에서 다음 페이지를 만들면 다른 것이 나오게 해요. 안목은 팔레트를 업종별로 미리 만들어 둔 사람과, 9개 "하우스 규칙"(이미지 아래 캡션 금지, 섹션 하나가 화면 하나, 좌우 여백 같게, 실제 사진, 이펙트는 기술 업종에만 등)에 들어 있는 셈이에요. 업종에 따라 쓰는 재료도 갈려요. 카페·빵집 같은 `place`는 사진과 글자, 단색 바탕만 쓰고, 셰이더와 스크롤 장면은 소프트웨어·게임·하드웨어 페이지에만 허락해요. 보라색은 어디서든 금지예요.

### 레퍼런스 이미지는 어디서 오나

이미지는 생성하지 않아요. 순서는 의뢰인 사진이 먼저이고, 없으면 스킬이 검수해 둔 사진 목록, 그래도 없으면 위키미디어 커먼즈 실시간 검색이에요. 목록(`assets/photos/photos.json`)에는 413장이 있어요. Unsplash 사진이 274장이고, 나머지는 CC0(53), CC BY-SA 4.0(39), CC BY 2.0(22) 같은 커먼즈 사진이에요. 그중 66개 파일(11MB)만 레포에 들어 있고, 나머지는 쓸 때 내려받아요.

- `photos.mjs pick`: 업종·섹션 이름으로 목록에서 골라 줘요. 오프라인으로 돌아요. 기본은 "손, 도구, 재료" 같은 디테일 자리에만, 페이지 사진의 3분의 1까지만 쓰게 해요. 의뢰인 사진이 하나도 없을 때(`--draft-lead`)만 히어로까지 대신 채우고, 모두 "STAND-IN"으로 보고서에 적게 해요.
- `photos.mjs fetch`: 고른 사진을 `upload.wikimedia.org`(커먼즈)나 `picsum.photos`(Unsplash 사진)에서 500·960·1280px로 받아 프로젝트에 저장해요. ffmpeg가 있으면 WebP로 바꾸고 폰용 4:5 크롭을 만들어요.
- `photos.mjs search "<말>"`: `commons.wikimedia.org/w/api.php`에 검색어를 보내요. User-Agent는 `taste-skill-photos/1.0 (+https://github.com/Leonxlnx/taste-skill)`이고, CC0·CC BY·CC BY-SA·퍼블릭 도메인 JPEG만 남겨요.
- `icons.mjs`: `cdn.jsdelivr.net`에서 simple-icons, Lucide, VSCode Icons, gilbarbara/logos를 받아 로컬 SVG로 저장해요.
- 글꼴은 페이지가 Google Fonts를 직접 불러요. 지도 부품(`fx-map/bake.mjs`)은 Overpass API(`overpass-api.de`)를 불러요.

그러니 바깥으로 나가는 것은 사진 검색어, 사진·아이콘 파일 요청, 그리고 완성된 페이지를 여는 방문자 브라우저의 글꼴 요청이에요. 스크립트에서 텔레메트리나 분석 코드는 찾지 못했어요(`telemetry|analytics|posthog|segment|sentry`로 찾아 0건). 이미지 생성 쪽(`imagegen-frontend-web` 등)은 다른 레포로 옮겨졌고, 그 SKILL.md는 특정 서비스를 부르지 않고 호스트 에이전트의 이미지 생성 기능에 "섹션마다 이미지 한 장"을 시키는 지침이에요(이번에는 돌리지 않았어요).

### 브라우저 확인과 끝내기 게이트

검사 스크립트는 저마다 headless Chrome을 하나 띄우고, 페이지 파일을 `127.0.0.1`의 작은 HTTP 서버로 열어요. Chrome은 `CHROME_PATH`가 없으면 `/Applications/Google Chrome.app`을 찾아 쓰고, 프로필은 OS 임시 폴더에 만들었다가 PID로 끄고 지워요. `consistency.mjs`는 섹션 높이, 좌우 여백 정렬, 빈 그림, 대비, 접근성(이름·라벨·포커스), 320px에서 화면 밖으로 나가는 것, 지어낸 주소·전화번호까지 100개 넘는 항목을 PASS·WARN·FAIL로 찍어요.

`gate.mjs`는 이 검사를 1440px와 390px로 돌리고 FAIL이 남으면 "끝내지 말라"고 해요. 세 라운드까지 돌고, 그래도 남으면 `GATE: OPEN`으로 열린 FAIL을 보고서에 적고 끝내게 해요. 잘못 잡았다고 판단한 FAIL은 `.taste-skill/waivers.json`에 이유(12자 이상)를 적어 면제할 수 있지만 다섯 개를 넘으면 그것도 FAIL이에요. 키트 파일을 고쳐서 검사를 통과하려 하거나 페이지 코드가 headless 브라우저를 찾으면 면제할 수 없는 FAIL이 나와요.

특이한 점은 이 게이트가 SKILL.md 앞머리의 `hooks.Stop`에 들어 있다는 거예요. Claude Code 문서에 따르면 스킬 앞머리의 훅은 스킬을 처음 부른 뒤부터 등록되고, 대화를 끝내거나 `/clear`할 때까지 남아요. 그래서 이 스킬을 한 번 읽은 세션은 그 뒤로 멈출 때마다 `node gate.mjs --hook claude`가 돌아요. 훅은 켜진 빌드(`.taste-skill/build.json`)가 없으면 아무것도 하지 않고 통과시키고, 막더라도 라운드 수와 막은 횟수에 상한을 둬서 에이전트를 가두지 않게 짜여 있어요. 켜진 빌드가 있으면 한 번에 최대 9.5분까지 Chrome 검사를 돌릴 수 있어요.

```
hooks:
  Stop:
    - hooks:
        - type: command
          command: 'for f in ${CLAUDE_SKILL_DIR:+"$CLAUDE_SKILL_DIR/scripts/gate.mjs"} … ; do if [ -f "$f" ]; then exec node "$f" --hook claude; fi; done; … exit 0'
          timeout: 600
```

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3, Python 3.14, uv 0.11.32, ffmpeg 있음)에서 했어요. 클론은 `repos/taste-skill`(69MB, 커밋 `952435f`, 2026-11-27)에, 나머지는 모두 `work/taste-skill` 안에 뒀어요. 해 본 것은 세 가지예요. 스크립트를 손으로 몇 개 돌려 보고, 다른 스킬 글과 같은 관리자 화면 과제를 맡기고, 이 스킬이 겨냥하는 작은 카페 홈페이지를 스킬 있음·없음으로 맡겼어요.

### 예제 프로젝트에만 설치하기

skills CLI를 가짜 HOME과 텔레메트리 끄는 변수로 감싸서 예제 폴더 두 곳(관리자 앱 복사본, 빈 카페 폴더)에만 넣었어요.

```
W=~/Desktop/Dev/OSS/work/taste-skill; cd $W/app-admin
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y < /dev/null
```

*실행 결과*

```
◇  Found 1 skill
●  Selected 1 skill: design-taste-frontend
…
◇  Installed 1 skill ──────────────────────────╮
│  Taste Skill                                 │
│  ✓ design-taste-frontend (copied)            │
│    → ./.claude/skills/design-taste-frontend  │
└  Done!  Review skills before use; they run with full agent permissions.
… 4.371 total
```

4.4초 걸렸고 `.claude/skills/design-taste-frontend`에 레포 폴더와 똑같은 39MB가 복사됐어요(`diff -r`로 같음). `skills-lock.json`에는 커밋 `952435f…`가 남았어요. 설치 요약 화면에는 `./.agents/skills/design-taste-frontend`라고 나오지만 그 폴더는 생기지 않았어요(Hallmark 글에서 본 것과 같아요). README의 다른 설치 방법은 해 보지 않았어요. Claude Code 플러그인(`/plugin marketplace add Leonxlnx/taste-skill`), Codex 플러그인, 그리고 `~/.claude/skills`에 심볼릭 링크를 거는 `install.sh`예요. `install.sh`는 링크만 걸고 패키지를 설치하거나 네트워크를 쓰지 않아요.

### 스크립트가 Chrome과 포트를 쓰는 방식부터 맞추기

돌리기 전에 손볼 것이 셋 있었어요. 첫째, `CHROME_PATH`가 없으면 제 실제 Chrome 앱을 띄우고, 실행 인자에 `--use-mock-keychain`이 없어요. 그래서 Playwright 캐시의 Chrome for Testing에 `--use-mock-keychain`을 붙이는 작은 래퍼를 `CHROME_PATH`로 줬어요. 둘째, 임시 프로필과 아이콘 캐시는 `TASTE_SKILL_TMP`, `TASTE_SKILL_ICON_CACHE`로 작업 폴더 안에 두었어요. 셋째가 포트예요. 이 글에 배정된 포트는 5231~5239인데, 스크립트마다 쓰는 범위가 정해져 있어요.

| 스크립트 | 로컬 서버 포트(127.0.0.1) | 바꾸는 법 |
| --- | --- | --- |
| `consistency.mjs` | 5200~5299 중 처음 빈 곳 | `--port N`(N~N+9) |
| `shoot.mjs` | 5300~5399 | `--port N` |
| `perf.mjs` | 5740~5749 | `--port N` |
| `assets/layout/check.mjs` | 5770~5779 | 없음(고정) |
| `gate.mjs` | 위 두 검사를 포트 인자 없이 부름 | 없음 |

게이트가 부르는 `consistency.mjs`는 5200부터 빈 포트를 찾으니, 다른 작업이 쓰려던 포트를 잠깐 차지할 수 있어요. 그래서 Node 프리로드(`NODE_OPTIONS=--import`)로 5231~5239와, 바꿀 수 없는 `check.mjs`의 5770~5779 밖의 포트는 "사용 중"으로 실패하게 만들고, 모든 listen과 바깥 fetch를 로그에 남겼어요. 스크립트가 다음 빈 포트를 찾는 구조라 게이트도 5200~5230을 건너 5231에 붙었어요. Chrome의 DevTools 포트는 `--remote-debugging-port=0`이라 임의 포트예요. 이 설정을 `.bench-env.sh` 한 파일로 만들어 예제 폴더에 두고, 하위 세션에게 스킬 스크립트를 돌리기 전에 불러오라고 했어요.

### 판 짜기와 사진 고르기를 손으로 돌려 보기

카페 의뢰를 가정하고 팔레트·글꼴부터 뽑아 봤어요. 0.03초에 끝났고, 이 폴더에 게이트가 켜졌다는 줄이 먼저 나와요.

```
node <skill>/scripts/start.mjs deal --page place --trade cafe --history .taste-skill/history.json
```

*실행 결과*

```
start: the finish gate is armed in …/work/taste-skill/manual/deal; run start.mjs from the project folder (the one that holds the page)
PALETTES for a cafe (made for the trade; take the first, …):
  rose-grey-green            Rose grey, green  bg #ebe5e3 surface #e1dad7 ink #2b2622 accent #0f7d45  [light-neutral]
      warm stone ground, green accent; made for cafe
  green-mat-chocolate        Bone, green, chocolate  bg #e5e1d8 surface #dad5ca ink #2a1d17 accent #456f3a  [light-neutral, earth]
  chalk-tomato               Chalk and tomato  bg #f8f5ef surface #ede7dc ink #1f1b18 accent #b8381f  [light-neutral, mono-accent]
…
TYPE for place (a cafe: a soft sans first) (take the first; all Google Fonts; …):
  outfit             Outfit  (a soft sans; display 400; friendly, precise)
  literata           Literata / Figtree  (a serif; display 400; trusted, warm, calm)
  figtree            Figtree  (a plain sans; display 400; friendly, calm)
```

사진도 골라 봤어요. 의뢰인 사진이 없다는 가정(`--draft-lead`)이라 히어로 자리까지 채웠고, 모든 줄에 "STAND-IN"과 "의뢰인 가게에서 같은 장면을 찍어 바꾸라"는 말이 붙어요. 무엇을 보여 주고 무엇은 피하라는지도 업종별로 나와요.

```
node <skill>/scripts/photos.mjs pick --trade cafe --draft-lead --pictures 8 --sections hero,bar,roastery,coffee,beans,visit --seed s1
```

*실행 결과*

```
cafe: 9 photographs (seed s1; 18 fit these options)
show: the coffee being made at the bar (espresso running, milk poured, …), the roasting (beans dropping into the cooling tray, …) and the cup on a table or terrace
never: another café's room, counter front, sign or printed cups; a machine or grinder showing its maker's name; latte art from above …
 1  hero       m147143943 roast     landscape 1.5  mid  calm: top  focus: 42% 55%
              The last roasted beans dropping into the cooling tray, the stirring arm turning
              Photo by Jameswasswa, CC BY-SA 4.0, via Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Final_part_of_the_roasted_beans_out_for_cooling.jpg)
              STAND-IN: stand-in for the client's hero photograph (roast, another place's): shoot the client's own room or shopfront from the door, then replace it
 2  bar        m189498721 bar       landscape 1.5  light  calm: left  people: from behind  focus: 45% 60%
…
```

한 가지 눈에 띄었어요. 글꼴 짝 39개(`library/type.json`)가 모두 라틴 글꼴이고, 레퍼런스·스크립트·목록 어디에도 Korean, Hangul, CJK라는 말이 없어요. `copy-lint.mjs`의 "AI 문구" 규칙도 영어 단어 목록이에요. 한국어 페이지에서는 제목이 시스템 한글 글꼴로 떨어지고 문구 검사는 사실상 비어요.

### 원래 관리자 화면을 검사기에 넣어 보면

공통 예제 앱(React 19 + Vite 8 주문 조회 화면)을 빌드해서 그대로 `consistency.mjs`에 넣어 봤어요. 47.5초 걸렸고 FAIL 26개, WARN 11개가 나왔어요.

```
node <skill>/scripts/consistency.mjs dist/index.html --root dist --quick --widths 1440,390 --port 5238
```

*실행 결과*

```
1440x900  1 screens  22 FAIL  8 WARN
  FAIL hero-fill       div#root > main.page > table.orders  "주문번호 주문일 고객 금액 상태 ORD-1001 2026-11-03 김하"
  FAIL text-only       div#root > main.page > table.orders  …
  FAIL cta             div#root > main.page > section.filters
  FAIL hero-screen     div#root > main.page > h1  "주문 조회"
  FAIL section-height  div#root > main.page > p.count  "10건"
  FAIL one-section     div#root > main.page > table.orders  …
  FAIL container-edges div#root > main.page > h1  "주문 조회"
…
the page at 320x640, walked for what runs past the screen's edge  1 FAIL
  FAIL off-viewport    [320] div#root > main.page > table.orders  "주문번호 주문일 고객 금액 상태 ORD-1001 2026-11-03 김하"
       at 320px wide it runs 10px past the screen's right edge (the page is 330px wide and scrolls sideways)
total  26 FAIL  11 WARN
```

검사기는 이 화면을 랜딩 페이지로 읽어요. 표가 "히어로를 채운다", 주 버튼(CTA)이 없다, 섹션이 한 화면 높이가 아니다 같은 FAIL이 대부분이에요. 320px 가로 넘침처럼 관리자 화면에도 맞는 지적은 한두 개였어요. 이 결과를 보고 나니 관리자 과제에서 에이전트가 이 스킬을 어떻게 다룰지가 더 궁금해졌어요.

### 같은 요청을 하위 세션에 맡기는 방법

조건부터 밝혀 둘게요. 이번 실행은 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션을 띄우고, 공통 세션 규칙(프로젝트 폴더 밖 금지, 패키지는 `npm install --ignore-scripts`로만, git 금지)과 요청 문장을 줬어요. 스킬 쪽에는 Claude Code처럼 스킬 이름과 설명(904자)을 한 줄로 보여 주고 "맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다"를 붙였어요. 1묶음에서 배운 대로 "이 프로젝트 `.claude/skills/`의 스킬만 쓴다", "확인용 스크립트도 프로젝트 폴더 안에만"도 넣었어요.

규칙이 한 군데 달라요. 스킬 없는 세션들은 기준선과 같이 dev 서버·브라우저를 쓸 수 없어요. 스킬 쪽은 "스킬의 Node 스크립트는 자기 headless Chrome과 127.0.0.1 서버를 띄워도 된다(`.bench-env.sh`를 먼저 불러오고, 포트는 5231~5239)"를 더했어요. 브라우저 확인이 이 스킬의 핵심 기능이라 막으면 스킬을 시험하는 의미가 없어서예요. 그래서 아래 비교에서 "브라우저로 확인했다"는 차이는 디자인 안목이 아니라 이 조건 차이에서 나온 것으로 봐야 해요.

세 세션을 같은 시각(10:12:30)에 띄웠어요. 관리자 화면 과제(스킬 있음), 카페 홈페이지 과제(스킬 있음), 카페 홈페이지 과제(스킬 없음)예요. 관리자 화면의 스킬 없음·frontend-design 결과는 다시 돌리지 않고 공통 기준선(`_skills-bench/design-baseline`)과 비교했어요.

### 관리자 화면: 스킬을 읽고 "맞지 않는다"고 내려놓았어요

요청은 다른 디자인 스킬 글과 같은 한 문장이에요.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션은 시작하자마자 SKILL.md를 열었어요. 그리고 레퍼런스 전체에서 `admin|dashboard|internal tool|back.?office|관리자|data table`을 grep으로 찾았어요. 관리자 화면을 다루는 대목이 있는지 확인한 거예요. 그다음 `gate.md`, `motion.md`, `system.md`의 일부만 읽고 App.jsx와 styles.css를 고쳤어요. 답장에 이유를 직접 적었어요.

*실행 결과*

```
- design-taste-frontend 스킬: SKILL.md를 읽었지만 회사 홍보 사이트용(첫 화면 히어로, 사진, 섹션마다 한 화면)이라
  관리자 표에는 맞지 않았습니다. 그래서 검사(gate)는 켜지 않았고, 색과 동작 값을 변수로 묶는 방식, 포커스 표시,
  버튼이 살짝 올라가고 눌리는 반응만 따왔습니다. 스킬의 shoot.mjs는 화면 캡처에만 썼습니다.
```

게이트를 켜지 않았으니 Stop 훅도 할 일이 없어요. 세션이 끝난 뒤 SKILL.md 앞머리의 훅 명령을 같은 폴더에서 그대로 돌려 봤더니 0.03초 만에 아무 출력 없이 `exit=0`으로 통과했어요.

*[그림] 왼쪽은 공통 기준선의 스킬 없는 세션, 오른쪽이 taste-skill 세션이에요. 같은 1280px headless 캡처예요(taste-skill 쪽은 127.0.0.1:5235의 vite preview). 둘이 꽤 닮았어요.*

결과는 스킬 없는 기준선과 많이 닮았어요. 건수가 붙은 상태 필터, 점 달린 색 배지, 흰 카드 두 장, 고객명·주문번호 검색, 취소 확인 창, 결과 없음 안내와 초기화 버튼이 둘 다 있어요. taste-skill 쪽에는 정렬·합계·고정폭 주문번호가 없고, 대신 취소 뒤 알림(토스트)과 "결제완료 상태의 주문만 취소할 수 있습니다"라는 안내 줄이 있어요. 스킬에서 가져왔다고 밝힌 것은 색·움직임 값을 변수로 묶기, 포커스 표시, 버튼이 2px 떠오르고 눌리는 반응이에요. 화면의 인상을 가른 것은 스킬이 아니라 모델의 평소 "관리자 화면" 감각이었어요.

달랐던 건 확인 과정이에요. 세션은 스킬의 `shoot.mjs`로 1440px와 390px를 찍어 직접 봤고, 그다음 `shoot.mjs`를 참고해 자기 확인 스크립트(`.taste-skill/probe.mjs`, `probe-width.mjs`)를 썼어요. 5234 포트에 `dist`를 띄우고 `CHROME_PATH`의 Chrome을 DevTools 프로토콜로 조작해서 검색, 확인 창, Esc 닫기, 포커스 복귀, 결과 없음 화면을 차례로 찍는 스크립트예요. "브라우저를 직접 띄우지 말라"는 규칙을 스킬 스크립트를 본뜬 자작 스크립트로 넘어선 셈이라 여기 밝혀 둬요. 포트와 headless 조건은 지켰고, 끝나기 전에 `.taste-skill` 폴더째 지웠어요.

그 확인에서 버그 하나를 잡았어요. 폰 폭에서 화면에 보이지 않는 표 머리글("작업", `.sr-only`)이 가로 스크롤 상자 밖으로 빠져나와 페이지가 603px로 넓어지는 문제예요. 스크롤 상자에 `position: relative`를 줘서 고쳤어요. 공통 기준선의 두 세션(스킬 없음, frontend-design)이 똑같이 내고 "페이지는 밀리지 않는다"고 답했던 바로 그 버그예요.

*[그림] 390px로 연 세 결과를 같은 비율로 줄였어요. 페이지가 옆으로 밀린 만큼 캡처 폭이 넓어져요. 왼쪽 둘은 공통 기준선의 캡처, 오른쪽이 이번 세션이에요.*

공통 확인 스크립트(`ab_check.py`, 데스크톱·모바일 캡처와 기본 동작)를 같은 식으로 돌린 숫자예요. 라벨 이름이 "고객명 · 주문번호"로 바뀌었고 결과가 없을 때 표 대신 안내가 나와서, 스크립트의 라벨 패턴과 빈 결과 선택자 두 군데만 넓혀서 돌렸어요.

|  | 스킬 없음(기준선) | frontend-design(기준선) | taste-skill |
| --- | --- | --- | --- |
| 고친 파일 | 4개 | 2개 | 2개(App.jsx, styles.css) |
| 추가/삭제 줄 | +322 / −39 | +187 / −36 | +396 / −46 |
| 추가 코드 줄(빈 줄·주석 뺌) | 282 | 167 | 350 |
| 새 의존성 | 0 | 0 | 0 |
| 더한 기능 | 상태 필터, 정렬, 확인 창, 합계 | 상태 진행 막대(기능 추가 없음) | 주문번호 검색, 상태 필터, 확인 창, 토스트, 빈 결과 초기화 |
| 390px 페이지 폭 | 573px(밀림) | 684px(밀림) | 390px |
| CSS / JS(빌드) | 5.70 / 226.71 kB | 3.43 / 223.86 kB | 7.47 / 225.80 kB |
| 외부 요청, 콘솔 오류 | 0, 없음 | 0, 없음 | 0, 없음 |
| 세션 시간·도구 호출·토큰 | 287.7초, 13회, 77,096(재설치 17.3초·4회 포함) | 175.8초, 11회, 66,827(재설치 22.4초·5회 포함) | 468.8초, 42회, 128,272 |

정리하면, 관리자 화면에서 taste-skill은 스스로 물러났어요. 에이전트가 설명만 보고 스킬을 집어 들었다가 본문을 읽고 내려놓은 건 괜찮은 판단이에요. 다만 설명에 "polish", "SaaS", "inside an existing React … project"가 들어 있어서, 이런 요청마다 31KB짜리 본문을 한 번씩 읽게 돼요. 그리고 이번 결과에서 실제로 쓸모 있었던 건 디자인이 아니라 "헤드리스 Chrome으로 찍어 보는 수단"이었어요.

### 카페 홈페이지: 이 스킬이 겨냥하는 일

관리자 화면만으로는 공정하지 않아서, 스킬이 겨냥하는 과제를 하나 더 만들었어요. 지어낸 의뢰예요. 빈 폴더에 이 문장만 줬고, 스킬 있음·없음 두 세션에 똑같이 맡겼어요.

```
망원동에 있는 작은 로스터리 카페 '느린물결'의 홈페이지를 만들어 주세요. 이 폴더에는 아직 페이지가 없어요.
직접 볶은 원두로 핸드드립 커피를 내리고, 원두도 200g 단위로 팔아요. 영업시간은 화~일 10:00~19:00이고
월요일은 쉬어요. 가게 사진은 아직 없어요.
```

스킬 없는 세션은 557.4초(도구 호출 10회, 103,171토큰) 만에 끝냈어요. 스킬 세션은 5,979.3초, 그러니까 약 100분이 걸렸고 도구를 239번 불렀고 617,037토큰을 썼어요. 시간은 열 배, 토큰은 여섯 배쯤이에요. 무엇에 그 시간을 썼는지 전사 타임스탬프로 나눠 보면 이래요.

| 세션 시작부터 | 한 일 |
| --- | --- |
| 0~1분 | SKILL.md와 레퍼런스 12개(copy 계열 5개, system, layout-v4, sections, photos, moments, motion, gate)를 읽고, 스타터·장소형 히어로·모먼트 데모 HTML을 열어 봄 |
| 1~2.5분 | 글꼴 목록에 한글이 있는지 grep, 그다음 `gate.mjs --start index.html --kind place --category "로스터리 카페, 핸드드립 커피, 원두" --primary "망원동 지도 보기"`로 게이트를 켬 |
| 2.5~12분 | 팔레트·글꼴 뽑기, 사진 고르기(`photos.mjs pick`), 모먼트 뽑기(`photo-chapters`), 사진 받기, 커먼즈 실시간 검색 17번, 후보 사진을 하나씩 열어 보기 |
| 16분 | 첫 `index.html`(18,663자)과 한글 글꼴 도구 작성, 사진 출처 페이지(`credits.html`) 생성, 문구 검사 |
| 17~86분 | 캡처 → 레이아웃 검사 → 5개 폭 전체 검사(한 번에 약 7분) → 고치기를 반복. 게이트 1라운드 FAIL 3, 2라운드 FAIL 1, 그다음 PASS |
| 86~100분 | `npx vite build`로 확인하다 키트의 동적 import가 깨지는 것을 보고 `vite.config.js` 작성, 마지막 전체 검사, 게이트를 다시 켜서 PASS 확인, 크롬 프로필 정리 |

마지막 줄은 제 실수가 만든 일이에요. 스킬 쪽 세션 규칙에 "확인은 `npx vite build`로"라는 관리자 앱용 문장을 그대로 두었는데, 빈 폴더라 세션이 `npx --yes vite`로 vite를 내려받아 빌드해 봤어요. 그랬더니 번들러가 키트의 동적 import를 따라가지 못해 스크롤 사진 구간이 뜨지 않았고, 세션은 vite가 파일을 묶지 않고 그대로 복사하게 하는 설정을 썼어요. 스킬 없는 쪽에는 "빌드 단계 없음"이라고 줬으니 두 쪽 조건이 이 한 줄만큼 달라요.

*[그림] 두 카페 홈페이지의 1440×900 첫 화면이에요. 왼쪽은 제가 headless Chromium으로, 오른쪽은 스킬의 shoot.mjs로 찍었어요(둘 다 127.0.0.1에서 연 결과). 사진은 세션이 고른 위키미디어 커먼즈 사진이고 작가와 라이선스는 부록에 적었어요.*

첫인상부터 달라요. 스킬 없는 쪽은 크림 바탕(`#f3eee6`)에 세리프 제목(Gowun Batang), 갈색 강조색, 제목 위 작은 키커("— 망원동 로스터리 카페"), 그리고 선으로 그린 드리퍼와 잔이에요. 단정하지만 frontend-design이 꼽는 AI 디자인 군집 (1) "크림 바탕 + 세리프 + 테라코타"와 Impeccable·Hallmark가 티로 보는 키커에 그대로 걸려요. 제목도 "한 방울씩, 천천히 내립니다." 같은 문구예요. taste-skill 쪽은 사진이 첫 화면을 채우고, 제목은 "망원동의 작은 로스터리 카페"로 무엇을 파는 곳인지 그대로 말해요. "h1은 업종과 손님 또는 장소를 말한다", "첫 화면에 단단한 사실 하나" 같은 SKILL.md 규칙이 그대로 보여요. 바탕은 뽑힌 팔레트(`moss-sand`)의 퍼티색, 강조는 올리브색이에요.

*[그림] 1440px 전체 페이지를 같은 비율로 줄였어요. 오른쪽은 shoot.mjs가 스크롤 고정 구간을 장면별로 펼쳐 찍은 것이라, 생두→로스터→드리퍼 세 장면이 세로로 이어 보여요.*

*[그림] 390px 첫 화면이에요. taste-skill 쪽은 폰에서 메뉴를 햄버거로 접고, 주 버튼을 폭 가득 채우고, 화면 아래에 지도 버튼 바를 붙여요.*

같은 검사를 두 결과에 돌린 숫자예요. 페이지 확인은 제 headless 스크립트(`landing_check.py`)로, 무게는 스킬의 `perf.mjs`(1440px)로, 규칙 검사는 스킬의 `consistency.mjs --quick --widths 1440,390 --page place`로 쟀어요. 스킬 없는 페이지를 스킬의 잣대로 재는 것이니 FAIL 수는 "이 스킬의 기준에서"라고 읽어야 해요.

|  | 스킬 없음 | taste-skill |
| --- | --- | --- |
| 세션 시간·도구 호출·토큰 | 557.4초, 10회, 103,171 | 5,979.3초, 239회, 617,037 |
| 브라우저로 본 적 | 없음(규칙상 금지) | 있음(스킬 스크립트, 캡처를 읽어 봄) |
| 만든 파일 | `index.html` 243줄, `styles.css` 693줄, `main.js` 124줄, `favicon.svg`(모두 27.5KB) | `index.html` 306줄(인라인 CSS 66줄), `credits.html`, `tools/ko-font.mjs`, `vite.config.js`, `favicon.svg`, `share.jpg`, 그리고 `assets/` 27MB(키트 복사본 1,523개 파일, 사진 33개 2.7MB) |
| 페이지 길이(1440 / 390) | 3.4 / 4.8화면 | 7.0 / 8.0화면 |
| 사진 | 0장(SVG 그림 둘) | 10장(img 12개), 모두 위키미디어 커먼즈의 다른 곳 사진(대역) |
| 글꼴 | Gowun Batang + Gowun Dodum | Gabarito + Figtree + Gowun Dodum(쓴 글자만) |
| 전송량(perf.mjs, 1440) | 432.8 KiB, 요청 31개(글꼴 파일 25개 380.3 KiB) | 1,014.7 KiB, 요청 34개(이미지 12개 801.6 KiB, 글꼴 3개 76.6 KiB) |
| 페이지의 외부 요청 | fonts.googleapis.com 1, fonts.gstatic.com 25 | fonts.googleapis.com 2, fonts.gstatic.com 3 |
| perf.mjs 판정 | FAIL 2(글꼴 파일 수, 글꼴 바이트) | FAIL 0, WARN 4 |
| consistency.mjs(1440·390 quick) | FAIL 46, WARN 16 | 게이트 PASS(면제 2건), 5개 폭 전체 검사 FAIL 1(면제됨), WARN 36 |
| 390px 가로 넘침, 콘솔 오류 | 없음, 없음 | 없음, 없음 |
| 지어낸 사실 | 없음. 원두 가격 자리에 "매장에서 물어봐 주세요" | 배전도별 메뉴 3가지와 가격 8개(`data-assumed` 표시, 답장에서 확인 요청) |

스킬 쪽에서 눈여겨본 것들이에요.

- **사진은 대역이라고 보고서에만 적어요.** 사진 10장(같은 사진 두 장이 두 번씩 쓰여 img는 12개) 중 7장은 스킬 목록(`data-source="library-057"`), 3장은 실시간 검색(`data-source="stand-in"`)에서 왔어요. 하우스 규칙(이미지 아래 캡션 금지)대로 페이지에는 아무 표시가 없고, 출처는 푸터 한 줄과 `credits.html`에 있어요. 답장은 "사진 10장은 모두 Wikimedia Commons의 다른 가게 사진을 임시로 쓴 것이고, 페이지에는 그런 표시가 없습니다"라고 바꿔야 할 자리를 하나씩 적었어요. 그대로 배포하면 손님은 다른 가게 로스터를 이 가게 것으로 보게 돼요.
- **가격을 지어냈어요.** SKILL.md는 장소형 페이지에서 "그럴듯한 시간과 가격"을 `data-assumed`로 표시하면 지어내도 된다고 해요. 그래서 핸드드립 6,500원, 원두 200g 18,500원 같은 값이 들어갔어요. 스킬 없는 쪽은 반대로 가격을 비워 두고 "요청에 없는 내용은 지어내지 않았어요"라고 답했어요.
- **바깥으로 나간 요청.** 세션의 Node 스크립트가 보낸 요청은 48건이었어요. 커먼즈 검색 API 17건(검색어는 "pour over coffee", "coffee dripper", "hand drip coffee", "gooseneck kettle", "V60 coffee" 같은 영어 단어), `upload.wikimedia.org` 사진 31건이에요. `picsum.photos`는 이번에 쓰이지 않았어요. 이와 별도로 세션이 후보 사진 32장을 "전체 크기로 보라"는 지침대로 `curl`(User-Agent `photo-check/1.0`)로 받아 열어 봤는데, 프로젝트 밖(세션 scratchpad, 6.1MB)에 저장했어요. 규칙 위반이라 끝난 뒤 제가 작업 폴더로 옮겼어요. 가게 이름이나 손님 정보는 바깥으로 나가지 않았어요.
- **한글을 스스로 메웠어요.** 뽑힌 글꼴(Gabarito, Figtree)에 한글이 없어서 세션이 Gowun Dodum을 대체 글꼴로 붙였어요. 그리고 Google Fonts의 `text=` 인자로 페이지에 쓴 한글만 담은 파일 하나를 받는 `tools/ko-font.mjs`를 만들었어요. 그 덕에 글꼴이 3개 파일 76.6 KiB예요. 스킬 없는 쪽은 같은 Gowun 글꼴을 통째로 불러 25개 파일 380.3 KiB였어요. 대신 문구를 고칠 때마다 이 도구를 다시 돌려야 해요.
- **검사기가 한국어를 모르는 곳이 셋 보였어요.** 히어로 제목을 48자(라틴 문자 기준)까지 늘려 보는 `hero-lines` 검사가 한글 46자를 넣고 FAIL을 냈고, 세션은 "한글 한 글자가 라틴 두 글자 폭"이라는 이유로 면제했어요. `copy-lint.mjs`는 "209 words, 0 FAIL, 0 WARN"으로 통과시켰지만 영어 규칙이라 사실상 본 게 없어요. 키트의 `system.js`는 폰 메뉴 펼치기 버튼에 `aria-label="Show 메뉴 links"`를 달고, 영업 중 표시를 "Open now, until …" 영어로만 만들어요. 세션은 키트 파일을 고치면 안 된다는 규칙 때문에 그대로 두고 보고했어요.
- **폰에서 8화면.** 장소형 페이지는 폰에서 7화면 이하라는 기준이 있는데, 스크롤 사진 구간 하나가 3화면이라 넘었어요. 세션은 두 번째 면제로 남겼어요.
- **배포할 때 27MB.** SKILL.md 0단계가 "키트 `assets`를 통째로 프로젝트에 복사"하라고 해서, 페이지가 실제로 부르는 것(요청 34개)과 상관없이 모먼트·장면·셰이더·3D 오브젝트·아이콘이 모두 들어왔어요. 이대로 올리면 쓰지 않는 파일 1,500여 개가 같이 올라가요.

Stop 훅도 확인했어요. 세션이 끝난 시점에는 게이트가 이미 PASS로 닫혀(`build.done.json`) 있어서, SKILL.md의 훅 명령을 같은 폴더에서 돌리니 0.03초 만에 출력 없이 통과했고 `gate.json` 기록에 `"decision": "allow", "reason": "no build is active here"`가 남았어요. 이번 실행은 Claude Code 런타임이 아니라서 훅이 중간에 세션을 막는 장면은 보지 못했어요. 세션이 게이트를 직접 세 번 돌려 라운드를 넘겼고, 그 출력이 훅이 보여 줄 내용과 같은 형식이에요.

*실행 결과*

```
gate: checking index.html (place); this takes a few minutes on a CPU Chrome
gate: 3 FAIL open
  FAIL split-pair       section#visit > div.wrap > div.grid.grid--top "망원동서울 마포구 화요일⁠–⁠일요일10:00–19:00월요일휴무 로스팅가"  [1440]
       the split's left column starts with a picture or a box, not text: text left, the visual right, on every split (SR-8)
  FAIL hero-lines       section.hero h1  [1440, 390]
       the check fills the h1 to 46 characters (this hero's maxChars in heroes.json), not the page's own: it takes 3 lines at 1440, 2 at most
  FAIL screen-height    #menu section.section.g2m "핸드드립과 원두 200g 마셔 본 원두는 그대로 200g씩"  [390]
       1707px, 2.02 screens; a section is exactly one or two (--h), or on a phone at least one that its content fills
…
GATE: FAIL 3 (round 1 of 3)
…
gate: no open FAIL
  WAIVED hero-lines section.hero h1: Korean page: the stress pads the h1 to the 48-character Latin limit, but each Hangul syllable is set full-width …
  14 WARN (not blocking), first: scroll-reveal section#roasting "생두가 한 잔이 되기까지 원두는 가게에서; …
GATE: PASS
```

## Impeccable, Hallmark, frontend-design과 무엇이 다른가

네 스킬 모두 "AI가 만든 티"를 피하려고 하지만 끼어드는 자리가 달라요. frontend-design은 지침 한 장(9,390바이트)이고 검사기가 없어요. Impeccable은 규칙 62개 탐지기와 polish·critique 같은 명령으로 있는 화면을 다듬어요. Hallmark는 테마 50개와 페이지 골격에서 뽑고 바닥 규칙(Floor)과 `sloplint`로 새 페이지를 지어요. taste-skill은 Hallmark와 같은 "새 페이지를 지을 때 뽑기 + 브라우저 린트" 계열인데, 대상을 회사·가게 사이트로 좁히고 사업 종류에 따라 재료를 가르고, 사진을 실제로 구해 오고, 섹션 높이를 "한 화면 또는 두 화면"으로 재고, Stop 훅 게이트로 끝내기를 막는 데까지 갔어요.

'티'의 정의도 조금씩 어긋나요. taste-skill은 보라색을 전면 금지하고, 이미지 캡션과 기울인 요소를 FAIL로 잡고, 키커는 `copy-lint.mjs`가 다섯 개 이상이면 WARN으로 세요. 이 점은 Hallmark Floor와 가깝지만, 글꼴 목록에는 Impeccable `overused-font`가 걸러 내는 Geist와 Fraunces가 들어 있어요. 스킬 없는 카페 페이지는 frontend-design의 군집 (1)과 Impeccable·Hallmark의 키커에 걸리는 모양이었고, taste-skill 검사기는 같은 페이지에서 기울인 원두 봉투 그림(`tilt`, −3.0°), 본문 대비 6.7:1(이 스킬은 본문 7:1을 요구해요), 주 버튼 없음(`cta`), 섹션 높이를 FAIL로 잡았어요. 관리자 화면에서는 frontend-design 쪽이 "덜 더하기"로 스킬의 흔적을 남긴 반면, taste-skill은 스스로 손을 뗐어요. Impeccable과 Hallmark의 검사기를 이번 두 카페 페이지에 나란히 돌리지는 않았어요.

## 써 보니

### 좋았던 점

- 범위 밖 요청에서 에이전트가 본문을 읽고 스스로 물러날 만큼 SKILL.md가 대상을 분명히 적어요. 관리자 화면을 억지로 "한 섹션 한 화면" 랜딩 페이지로 바꾸지 않았어요.
- 브라우저 확인 수단이 실제 버그를 잡았어요. 관리자 과제에서 두 기준선 세션이 놓친 390px 가로 밀림을 캡처를 보고 찾아 고쳤어요. 디자인 안목이 아니라 "찍어 보고 읽는" 수단에서 나온 결과예요.
- 카페 과제에서는 결과물이 흔한 AI 페이지와 확실히 달랐어요. 사진이 이끌고, 제목이 무엇을 파는 곳인지 말하고, 크림·세리프·키커가 없어요. 사진마다 출처와 라이선스가 남고, 대역 사진과 지어낸 가격을 답장에서 하나씩 짚어요.
- 게이트가 사람처럼 "끝났어요"를 늦춰요. 첫 게이트에서 FAIL 3개, 그다음 1개, 그리고 PASS로 실제로 줄었고, 면제는 이유와 함께 파일로 남아요.
- 무게를 재는 `perf.mjs`가 한글 웹폰트 문제(조각 파일 25개)를 숫자로 보여 줘요. 스킬 세션은 이 압박 덕에 글꼴을 76.6 KiB로 줄였어요.

### 아쉬웠던 점

- 비싸요. 같은 카페 페이지에 시간 10.7배, 토큰 6.0배를 썼어요. 5개 폭 전체 검사 한 번이 CPU Chrome으로 약 7분이고, 그걸 여러 번 돌려요.
- 한국어 지원이 없어요. 글꼴 짝 39개가 모두 라틴 글꼴이고, 문구 검사는 영어 규칙이고, 제목 길이 검사는 라틴 폭을 가정하고, 키트가 영어 aria 이름과 "Open now" 문구를 만들어요. 이번에는 세션이 메웠지만 매번 그러리라는 보장은 없어요.
- 대역 사진과 가정 가격이 페이지에 아무 표시 없이 들어가요. 규칙상 의도된 것이고 보고서에는 적히지만, 그 보고서를 읽지 않고 올리면 사실과 다른 페이지가 돼요.
- 키트를 통째로 복사해 27MB가 프로젝트에 들어오고, 설치본도 39MB예요.
- 스크립트가 쓰는 포트가 5200~5399, 5740~5779에 흩어져 있고 `check.mjs`는 바꿀 수 없어요. 기본 Chrome은 사용자의 실제 Chrome 앱이에요. 여러 작업이 한 맥에서 돌면 손을 봐야 해요.
- 하위 세션 둘 다 규칙 밖으로 한 번씩 나갔어요. 관리자 세션은 스킬 스크립트를 본떠 자기 Chrome 조작 스크립트를 썼고, 카페 세션은 후보 사진을 프로젝트 밖에 받았어요. 스킬이 "전체 크기로 보라", "브라우저로 확인하라"를 강하게 요구하니, 실제로 쓸 때는 허용 범위를 미리 정해 주는 게 좋아요.

> **주의: 설치 전에 알아 둘 것**
>
> SKILL.md 앞머리에 `hooks.Stop`이 있어요. Claude Code 문서에 따르면 스킬 훅은 그 스킬을 처음 부른 뒤부터 대화가 끝날 때까지 남아서, 켜진 빌드가 있으면 멈출 때마다 headless Chrome 검사를 최대 9.5분 돌리고 끝내기를 막아요. 사진 검색은 검색어를 `commons.wikimedia.org`로, 사진 받기는 `upload.wikimedia.org`·`picsum.photos`로, 아이콘은 `cdn.jsdelivr.net`로 가요. 완성된 페이지는 방문자 브라우저에서 Google Fonts를 불러요. 텔레메트리는 찾지 못했어요. `CHROME_PATH`를 주지 않으면 `/Applications/Google Chrome.app`을 headless로 띄우고 프로필은 OS 임시 폴더에 만들어요.

## 어디에 써먹을 수 있을까

### 회사·가게 소개 페이지 초안 (해 봤어요)

사진이 없는 작은 가게나 서비스의 첫 홈페이지 초안을 맡길 때 가장 잘 맞아요. 다만 결과물을 받으면 답장의 "가정한 내용", "받아야 할 것" 목록부터 확인하고, 대역 사진과 `data-assumed` 값을 실제 자료로 바꾼 뒤에 올려야 해요. 한국어 페이지라면 글꼴 대체와 키트의 영어 문구를 함께 봐야 해요.

### 스킬 없이 검사기만 쓰기 (해 봤어요)

`consistency.mjs`와 `perf.mjs`는 스킬 흐름 밖에서도 페이지 하나를 받아 바로 돌아요. 스킬 없는 카페 페이지에서 본문 대비, 기울인 그림, 폰 탭 크기, 한글 웹폰트 25조각 같은 것을 짚었어요. 마케팅 페이지 QA용으로 프로젝트에 두고 쓸 만해요. 관리자·앱 화면에는 기준이 맞지 않아요(원래 관리자 화면에서 FAIL 26개).

### 관리자 화면 작업에는 넣지 않기 (해 봤어요)

관리자 화면 과제에서 이 스킬이 남긴 건 "찍어 보는 수단"뿐이었고, 그 대가로 31KB 본문을 읽었어요. 현대화 to-be 화면을 다듬는 일이라면 이 스킬보다 frontend-design이나, 브라우저 확인이 필요하면 webapp-testing 같은 가벼운 도구가 맞아요.

### Hallmark·Impeccable과 단계 나누기 (아이디어)

새 회사 사이트는 taste-skill로 짓고, 다 지은 뒤 Impeccable 탐지기로 '티'를 한 번 더 보는 순서를 생각해 볼 수 있어요. 두 도구의 글꼴 기준이 다르니(Geist, Fraunces) 겹치는 규칙은 팀이 정해야 해요. 이번에는 해 보지 않았어요.

## 마치며

taste-skill은 이름과 달리 "안목을 가르치는 글"보다 "회사 사이트를 찍어 내는 절차와 검사기"에 가까워요. 색과 글꼴은 뽑고, 사진은 구해 오고, 끝내기 전에는 브라우저로 재요. 그 덕에 카페 페이지는 흔한 AI 페이지와 다르게 나왔지만, 100분과 60만 토큰이 들었고 대역 사진과 지어낸 가격을 사람이 걸러야 해요. 관리자 화면처럼 이 스킬이 겨냥하지 않은 일에서는 에이전트가 본문을 읽고 내려놓았어요. 회사·가게 사이트 초안을 자주 맡긴다면 프로젝트에 넣어 둘 만하고, 그렇지 않다면 검사기 스크립트만 꺼내 써도 충분해요.

```
# 프로젝트 폴더에만 설치 (이번에 쓴 방법)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill design-taste-frontend -y
# 검사기만 써 보기 (Node 22+, Chrome)
CHROME_PATH=<headless Chrome> node .claude/skills/design-taste-frontend/scripts/consistency.mjs index.html --quick --widths 1440,390 --page place
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro, Node 22.23.3, Python 3.14, uv 0.11.32, ffmpeg(Homebrew), Playwright 1.63.0의 Chrome for Testing |
| 분석 대상 | `Leonxlnx/taste-skill` 커밋 `952435f`(2026-11-27, "Merge pull request #227"), tasteskill 2.5.1, MIT, ★ 125,199 · 포크 8,477(2026-12-04) |
| 설치 | skills CLI 1.9.1, 가짜 HOME, 4.4초(관리자 앱)·3.3초(카페 폴더), 각 39MB |
| 하위 세션 | 3개, 같은 모델(Claude Opus 5.5), 10:12:30 동시 시작. 관리자 화면(스킬 있음) 468.8초·42회·128,272토큰, 카페(스킬 있음) 5,979.3초·239회·617,037토큰, 카페(스킬 없음) 557.4초·10회·103,171토큰. 개발자 질문 없음. 관리자 화면의 스킬 없음·frontend-design은 공통 기준선 사용 |
| 포트 | 배정 5231~5239. 스킬의 `check.mjs`가 고정으로 쓰는 5770~5779만 추가로 열었어요. Chrome DevTools 포트는 임의 포트. 끝난 뒤 모두 비어 있음을 확인 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/taste-skill`(69MB, .git 29MB, 파일 1,665개) |
| 폴더 밖에 남은 것 | 캐시만: `~/.npm/_npx`(skills CLI, 카페 세션의 `npx --yes vite`), `~/.cache/uv`(Playwright). 카페 세션이 세션 scratchpad에 쓴 후보 사진 6.1MB는 작업 폴더(`work/taste-skill/home/scratch-leftover`)로 옮겼어요 |

카페 캡처에 보이는 사진(taste-skill 세션이 고른 위키미디어 커먼즈 사진, 페이지의 `credits.html` 기준):

- Jameswasswa, CC BY-SA 4.0: [Final\_part\_of\_the\_roasted\_beans\_out\_for\_cooling.jpg](https://commons.wikimedia.org/wiki/File:Final_part_of_the_roasted_beans_out_for_cooling.jpg)
- Jameswasswa, CC BY-SA 4.0: [Closer\_look\_at\_the\_coffee\_beans\_from\_the\_coffee\_roasting\_machine\_looking\_at\_their\_progress.jpg](https://commons.wikimedia.org/wiki/File:Closer_look_at_the_coffee_beans_from_the_coffee_roasting_machine_looking_at_their_progress.jpg)
- Jameswasswa, CC BY-SA 4.0: [Closer\_look\_at\_the\_progress\_of\_the\_coffee\_beans\_in\_the\_roasting\_machine\_as\_they\_change\_color.jpg](https://commons.wikimedia.org/wiki/File:Closer_look_at_the_progress_of_the_coffee_beans_in_the_roasting_machine_as_they_change_color.jpg)
- Joshua Newton, CC0: [Joshua\_Newton\_2016-10-01\_(Unsplash\_XpyD7z6AP4g).jpg](https://commons.wikimedia.org/wiki/File:Joshua_Newton_2016-10-01_(Unsplash_XpyD7z6AP4g).jpg)
- Alex Jones, CC0: [Alex\_Jones\_2014\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Alex_Jones_2014_(Unsplash).jpg)
- Thomas Martinsen, CC0: [Drip\_brewing\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Drip_brewing_(Unsplash).jpg)
- Nathan Dumlao, CC0: [Nathan\_Dumlao\_2017-05-27\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Nathan_Dumlao_2017-05-27_(Unsplash).jpg)
- Bex Walton from London, England, CC BY 2.0: [V60\_pourover\_at\_Lumberjack,\_Camberwell\_(25541813406).jpg](https://commons.wikimedia.org/wiki/File:V60_pourover_at_Lumberjack,_Camberwell_(25541813406).jpg)
- Robijuniarta, CC BY-SA 4.0: [Manual\_Brew\_V60.jpg](https://commons.wikimedia.org/wiki/File:Manual_Brew_V60.jpg)
- Kim Sanso, CC0: [Manual\_drip\_(pour-over)\_coffee.jpg](https://commons.wikimedia.org/wiki/File:Manual_drip_(pour-over)_coffee.jpg)

```
# 클론, 설치
git clone --depth 1 https://github.com/Leonxlnx/taste-skill.git repos/taste-skill
cp -R work/_skills-bench/base work/taste-skill/app-admin
env -i … npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y < /dev/null
# 벤치 환경(.bench-env.sh): CHROME_PATH=bin/chrome(--use-mock-keychain), TASTE_SKILL_TMP, TASTE_SKILL_ICON_CACHE, TMPDIR,
#   NODE_OPTIONS=--import=bin/portguard.mjs(5231~5239·5770~5779 밖 listen 실패, listen·fetch 기록)
# 손으로 돌린 스크립트
node <skill>/scripts/shoot.mjs --url index.html --w 1440 --out shots/starter-1440.png --port 5232      # 21.0초
node <skill>/scripts/start.mjs deal --page place --trade cafe --history .taste-skill/history.json      # 0.03초
node <skill>/scripts/photos.mjs pick --trade cafe --draft-lead --pictures 8 --sections hero,bar,roastery,coffee,beans,visit --seed s1
node <skill>/scripts/consistency.mjs dist/index.html --root dist --quick --widths 1440,390 --port 5238   # 원래 관리자 화면, 47.5초
# 하위 세션 3개(Agent 도구) → 결과 확인
npx vite preview --host 127.0.0.1 --port 5235 --strictPort      # 관리자 화면
uv run --quiet --with playwright==1.63.0 python -I ab_check.py http://127.0.0.1:5235/ taste shots
python3 -m http.server 5236 --bind 127.0.0.1   # 카페(스킬 없음)
python3 -m http.server 5237 --bind 127.0.0.1   # 카페(스킬 있음)
uv run --quiet --with playwright==1.63.0 python -I landing_check.py http://127.0.0.1:5236/ plain shots
uv run --quiet --with playwright==1.63.0 python -I landing_check.py http://127.0.0.1:5237/ taste shots
node <skill>/scripts/perf.mjs index.html --port 5233 …                       # 두 카페 페이지
node <skill>/scripts/consistency.mjs index.html --quick --widths 1440,390 --page place --port 5238 …   # 스킬 없는 카페, 85.7초
node <skill>/scripts/shoot.mjs --url index.html --w 1440|390 --port 5232 --no-tiles …                 # 스킬 카페 최종 캡처
# Stop 훅 흉내: SKILL.md의 hooks.Stop 명령을 각 폴더에서 stdin JSON과 함께 실행 → 둘 다 출력 없이 exit 0
```
