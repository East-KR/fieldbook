---
name: taste-skill
description: Leonxlnx/taste-skill(tasteskill 2.5.1, 설치 이름 design-taste-frontend). 회사·가게 웹사이트를 만드는 디자인 스킬로, 사업 종류 분류, 팔레트·글꼴·히어로를 스크립트로 뽑기, 위키미디어 커먼즈 사진, headless Chrome 검사기(consistency.mjs 등)와 SKILL.md Stop 훅 게이트(gate.mjs)를 묶은 39MB 키트. 관리자 화면 과제에서 에이전트가 스스로 내려놓은 결과, 카페 홈페이지 A/B(100분, 게이트 PASS, 대역 사진·가정 가격), 바깥 요청·포트·한국어 한계를 볼 때 읽는다.
aliases: ["taste-skill", "Taste Skill", "tasteskill", "Leonxlnx/taste-skill", "design-taste-frontend", "tasteskill 2.5.1", "tasteskill.dev", "taste-skill-classics", "imagegen-skills", "high-end-visual-design", "redesign-existing-projects", "gate.mjs", "consistency.mjs", "photos.mjs", "copy-lint.mjs", "테이스트 스킬"]
metadata:
  type: agent-skill
  repo: Leonxlnx/taste-skill
  homepage: https://tasteskill.dev
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 디자인 QA, 화면 비교]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-taste-skill, 2026-12-04-react-doctor, 2026-12-04-skills-cli, 2026-12-04-axe-core]
  goals: [ui-design]
  use_when: "회사·가게 소개 페이지를 빈 폴더에서 지을 때(카페 과제에서 사진이 이끄는 7화면 페이지를 게이트 PASS까지 만들었다). 마케팅 페이지 QA에 브라우저 검사기(`consistency.mjs`, `perf.mjs`)만 따로 쓸 때."
  avoid_when: "관리자·앱 화면 작업(검사기가 원래 관리자 화면에 FAIL 26을 냈고 세션이 스스로 내려놓았다, anthropic-skills frontend-design이나 webapp-testing 쪽). 시간·토큰이 빠듯하거나, 의뢰인 사진·가격 없이 결과를 바로 내보낼 때(대역 사진 10장·가정 가격 8개가 표시 없이 들어감). 한국어 페이지를 그대로 맡길 때(글꼴·문구 검사가 한글을 보지 못함)."
  install_risk: medium
  cost: "설치 4.4초·39MB, 관리자 과제 468.8초·128,272토큰·코드 350줄(1회), 카페 과제 5,979.3초·617,037토큰 대 스킬 없음 557.4초·103,171토큰(시간 10.7배, 토큰 6.0배, 1회)"
  evidence: one-run
---

## Current picture

- 레포에 스킬은 하나다: 폴더 `skills/taste-skill`, 설치 이름 `design-taste-frontend`, `tasteskill 2.5.1`. 2.5.0(2026-11-05)에서 2.1.x의 "디렉션 시트와 앱 화면 파이프라인"을 걷어 내고 "figma.com과 x.ai 수준의 전문 회사 웹사이트"용으로 다시 만들었다(CHANGELOG). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- skills.sh 레포 페이지는 옮겨 간 옛 이름까지 16개(누적 570만 설치)를 보여 주지만, 이 레포에서 `--skill high-end-visual-design`은 `SKILLS_NO_MATCHING_SKILLS`로 실패한다. 옛 스킬은 `Leonxlnx/taste-skill-classics`, `Leonxlnx/imagegen-skills`로 옮겨졌다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 구성: SKILL.md 30,970바이트(381줄), `references/` 22개 407,143바이트, Node 스크립트 12개(`consistency.mjs` 11,485줄), HTML·CSS·JS 키트. 설치본 39MB, 파일 1,631개. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 핵심 지시는 "Deal, never choose by taste": 팔레트(64)·글꼴 짝(39)·히어로 배치(11)·모먼트를 스크립트로 뽑고 `.taste-skill/history.json`에 기록한다. 하우스 규칙 9개(이미지 캡션 금지, 섹션 하나가 화면 하나, 좌우 여백 같게, 실제 사진, 이펙트는 기술 업종만, 보라색 금지 등). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 관리자 화면 과제("주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요", 흉내 하위 세션 1회): 에이전트가 SKILL.md를 읽고 "회사 홍보 사이트용이라 관리자 표에는 맞지 않는다"며 게이트를 켜지 않았다. 결과는 스킬 없는 기준선과 비슷했고(+396/−46줄, 코드 350줄), 스킬의 `shoot.mjs`와 자작 CDP 스크립트로 찍어 보다 기준선 두 세션이 놓친 390px 가로 밀림을 고쳤다(390/390). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 카페 홈페이지 A/B(지어낸 의뢰, 빈 폴더, 1회씩): 스킬 쪽 5,979.3초·239회·617,037토큰, 스킬 없음 557.4초·10회·103,171토큰. 스킬 쪽은 사진이 이끄는 7화면 페이지로 게이트 PASS(면제 2건), 대역 사진 10장(커먼즈)과 가정 가격 8개(`data-assumed`)를 넣었다. 스킬 없는 쪽은 크림+세리프+키커+SVG 그림의 3.4화면 페이지이고 가격을 지어내지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 바깥 요청: 사진 검색어 → `commons.wikimedia.org/w/api.php`, 사진 → `upload.wikimedia.org`·`picsum.photos`, 아이콘 → `cdn.jsdelivr.net`, 페이지 글꼴 → Google Fonts, 지도 부품 → `overpass-api.de`. 텔레메트리 코드는 찾지 못했다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 가장 중요한 주의점: SKILL.md 앞머리 `hooks.Stop`이 `gate.mjs --hook claude`를 부른다. 켜진 빌드가 있으면 멈출 때마다 headless Chrome 검사(최대 9.5분)를 돌리고 끝내기를 막는다. `CHROME_PATH`가 없으면 `/Applications/Google Chrome.app`을 쓰고, 스크립트 포트가 5200~5399·5740~5779에 흩어져 있으며 `check.mjs`는 5770~5779 고정이다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 한국어: 글꼴 짝 39개 모두 라틴 글꼴, `copy-lint.mjs`는 영어 규칙, `hero-lines`는 라틴 폭 가정, 키트 `system.js`가 `aria-label="Show 메뉴 links"`와 "Open now, until …"을 영어로 만든다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Kit and scripts, Photos and network, Browser checks and gate, How to run, Admin screen A/B, Cafe landing A/B, Korean pages, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 새 회사·가게 페이지에서는 결과가 확실히 달랐다: 카페 과제에서 스킬 쪽은 사진이 이끄는 페이지로 게이트 PASS(면제 2)에 닿았고, 스킬 없는 쪽은 크림+세리프+키커+SVG 그림으로 frontend-design 군집 (1)과 키커 규칙에 걸리는 모양이라 이 스킬 검사기에 FAIL 46을 냈다(1회). 새 페이지를 지으며 'AI 티'를 막는 [[hallmark]]와 같은 자리이고, 둘을 나란히 돌린 적은 없다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 비용과 사실 확인이 부담이다: 카페 과제 5,979.3초·239회·617,037토큰으로 스킬 없는 쪽(557.4초·10회·103,171토큰)의 시간 10.7배, 토큰 6.0배였고, 결과 폴더는 키트 복사로 27MB가 됐다([[cautions-low-2]] 323번). 대역 사진·가정 가격이 페이지에 표시 없이 들어가니 답장의 STAND-IN·`data-assumed` 목록을 꼭 확인한다(322번)(1회). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 관리자 화면에는 맞지 않는다: 검사기는 원래 관리자 화면을 랜딩으로 읽어 FAIL 26·WARN 11(`hero-fill`, `cta` 등)을 냈고, 세션은 "회사 홍보 사이트용"이라며 게이트를 켜지 않고 색·움직임 변수·포커스만 가져와 검색·필터·확인 창을 붙였다(코드 350줄, 468.8초, 1회). 같은 과제의 [[anthropic-skills]] frontend-design(167줄, 175.8초)보다 크고 느리다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) 같은 과제에서 390px `.sr-only` 넘침을 고친 유일한 세션이었지만, 스킬 덕이라기보다 화면을 볼 수 있던 조건 차이다: 이 세션만 headless Chrome을 허용받았고 `shoot.mjs`를 본뜬 CDP 스크립트로 찍어 찾았다(규칙 이탈). 브라우저 없이 돈 [[anthropic-skills]]·[[vercel-agent-skills]]·[[ui-ux-pro-max]] 세션은 모두 같은 넘침을 냈다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (판정) install_risk medium(기준 2): 설치는 스킬 파일 복사이고 텔레메트리 코드는 없지만, 기본 경로에서 사진이 없으면 영어 검색어를 Wikimedia Commons로 보내고(카페 세션 Node 요청 48건, 가게 이름은 안 나감, [[cautions-low-2]] 322번), 검사마다 사용자의 Chrome을 `--use-mock-keychain` 없이 headless로 띄우며(321번), 스킬을 한 번 읽은 세션 끝까지 Stop 훅 게이트가 남는다(320번, 문서·코드 기준). 나가는 것이 일반 검색어라 high의 작업 데이터 전송으로는 보지 않았다(추정). 낮추는 법: 회사·가게 사이트 프로젝트에만 설치하고, 의뢰인 사진을 먼저 주고, `CHROME_PATH`에 따로 받은 Chromium을 준다. 하위 세션이 후보 사진을 프로젝트 밖에 받은 일은 312번. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 한국어 페이지에는 보강이 필요하다: 글꼴 짝 39개가 모두 라틴 글꼴이고 `copy-lint.mjs`는 한국어 페이지를 "0 FAIL"로 통과시켰으며 `hero-lines`는 라틴 폭 가정으로 FAIL을 냈고 키트가 영어 `aria-label`을 만든다. 한글 글꼴과 문구 검사는 따로 챙긴다(1회). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## What it is

- 라이선스 MIT, GitHub 별 125,199, 포크 8,477(2026-12-04), 분석 커밋 `952435f`(2026-11-27, "Merge pull request #227"), 홈페이지 tasteskill.dev. 얕은 클론 69MB(.git 29MB), 파일 1,665개. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 설치 경로 세 가지(README): skills CLI(`npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`), Claude Code 플러그인(`/plugin marketplace add Leonxlnx/taste-skill`, `/plugin install taste-skill@taste-skill`), Codex 플러그인, 클론 후 `install.sh`(심볼릭 링크). 이번에는 skills CLI만 썼다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `install.sh`는 `$HOME/.claude/skills/<name>`(기본), `--codex`면 `$HOME/.codex/skills`에 링크만 건다. 패키지 설치·네트워크 없음. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 사업 종류 6갈래: `software`, `gaming`, `tech`, `product`, `service`, `place`. 셰이더·스크롤 장면은 software·gaming·tech에만, place(카페·빵집)는 사진·글자·단색 바탕만. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 실행 순서(SKILL.md 4절): 0 스택 정하기(빈 폴더는 `assets/starter.html`) → 1 의뢰 읽고 `gate.mjs --start`로 게이트 켜기 → 2 문구 먼저 쓰기 → 3 화면 단위 계획 → 4 뽑기 → 5 짓기 → 6 검사(copy-lint, consistency, check, shoot, perf)와 게이트 → 7 보고. 첫 페이지 전에 copy·copy-voice·system·layout-v4·sections를 끝까지 읽으라고 한다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (문서) 옮겨 간 `imagegen-frontend-web` SKILL.md는 특정 이미지 서비스를 부르지 않고 호스트 에이전트의 이미지 생성 기능에 "섹션마다 이미지 한 장"을 시킨다. 실행하지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Kit and scripts

- 판 짜기: `scripts/start.mjs`(업종별 팔레트와 Google Fonts 짝, `<head>` 링크와 `:root` 토큰 출력), `assets/layout/deal.mjs`(히어로 11가지), `scripts/moments.mjs`. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 재료: `starter.html`·`system.css`, 제품 UI 조각 폴더 20개, 모먼트 18종, 스크롤 장면 11종, 셰이더 바탕 25종, 3D 오브젝트 15종, 아이콘 파일 932개. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `start.mjs deal --page place --trade cafe`는 0.03초에 끝나고 "the finish gate is armed"를 먼저 출력한다. 첫 팔레트 `rose-grey-green`(bg #ebe5e3, accent #0f7d45), 글꼴 `outfit`, `literata`, `figtree`. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 글꼴 목록에 Geist, Fraunces가 들어 있다(Impeccable `overused-font`가 거르는 글꼴). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Photos and network

- 순서: 의뢰인 사진 → 스킬 사진 목록 → 커먼즈 실시간 검색 → 없으면 UI나 글자. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 목록 `assets/photos/photos.json` 413장: Unsplash 274, CC0 53, CC BY-SA 4.0 39, CC BY 2.0 22 등. 파일 66개(11MB)만 레포에 있고 나머지는 쓸 때 받는다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `photos.mjs pick`은 오프라인. 기본은 디테일 자리에만, 페이지 사진의 3분의 1까지. `--draft-lead`(의뢰인 사진 없음)일 때만 히어로까지 채우고 줄마다 "STAND-IN … replace it"을 출력한다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `photos.mjs fetch`는 `upload.wikimedia.org`(커먼즈)·`picsum.photos`(Unsplash)에서 500·960·1280px로 받고 ffmpeg가 있으면 WebP와 폰 4:5 크롭을 만든다. `search`는 `commons.wikimedia.org/w/api.php`에 검색어를 보내고(User-Agent `taste-skill-photos/1.0 (+https://github.com/Leonxlnx/taste-skill)`) CC0·CC BY·CC BY-SA·PD JPEG만 남긴다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 카페 세션의 Node 요청 48건: 커먼즈 검색 17건(영어 검색어 "pour over coffee", "V60 coffee" 등), `upload.wikimedia.org` 31건, `picsum.photos` 0건. 가게 이름은 나가지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `icons.mjs`는 `cdn.jsdelivr.net`에서 simple-icons, Lucide, VSCode Icons, gilbarbara/logos를 받는다. `fx-map/bake.mjs`는 `overpass-api.de`. 이번 실행에서 쓰이지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Browser checks and gate

- 검사 스크립트마다 headless Chrome 하나(`--headless=new`, `--remote-debugging-port=0`, 자기 프로필)를 띄우고 페이지를 127.0.0.1 HTTP로 연다. 실행 인자에 `--use-mock-keychain`은 없다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 포트: `consistency.mjs` 5200~5299(`--port N` → N~N+9), `shoot.mjs` 5300~5399(`--port`), `perf.mjs` 5740~5749(`--port`), `check.mjs` 5770~5779(고정), `gate.mjs`는 포트 인자 없이 consistency·check를 부른다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `consistency.mjs`는 100개 넘는 항목을 PASS·WARN·FAIL로 찍는다. 본문 대비는 7:1을 요구한다(`text-contrast`). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `gate.mjs`: 1440·390 검사, 3라운드, `GATE: PASS|FAIL|OPEN|QUICK|DONE|SETUP|ERROR|OFF`. 면제는 `.taste-skill/waivers.json`(이유 12자 이상, 5개 초과면 FAIL), 키트 파일 수정·headless 탐지는 면제 불가. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- SKILL.md 앞머리 `hooks.Stop`이 `gate.mjs --hook claude`(timeout 600)를 부른다. Claude Code 문서에 따르면 스킬 훅은 스킬을 처음 부른 뒤부터 대화가 끝나거나 `/clear`할 때까지 남는다. 켜진 빌드가 없으면 통과시키고, 막는 횟수에 상한이 있다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 훅 흉내: 두 예제 폴더에서 훅 명령을 stdin JSON과 함께 돌리니 둘 다 0.03초에 출력 없이 `exit=0`. 카페 폴더 `gate.json`에 `"decision": "allow", "reason": "no build is active here"`가 남았다. Claude Code 런타임에서 훅이 세션을 막는 장면은 보지 못했다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 설치: `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y < /dev/null`(4.4초). `.claude/skills/design-taste-frontend` 39MB, `skills-lock.json`에 커밋 `952435f…`. 설치 요약의 `./.agents/skills/…`는 생기지 않았다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 벤치 환경: `CHROME_PATH`에 `--use-mock-keychain`을 붙인 Chrome for Testing 래퍼, `TASTE_SKILL_TMP`·`TASTE_SKILL_ICON_CACHE`·`TMPDIR`을 작업 폴더로, `NODE_OPTIONS=--import=portguard.mjs`로 5231~5239·5770~5779 밖 listen을 "사용 중"으로 실패시켰다. 게이트의 consistency는 5200~5230을 건너 5231에 붙었다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 검사기 단독: `node <skill>/scripts/consistency.mjs dist/index.html --root dist --quick --widths 1440,390 --port 5238`(원래 관리자 화면 47.5초), `perf.mjs index.html --port 5233`(약 29초), `shoot.mjs --url index.html --w 1440 --out … --port 5232`(약 20초). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Admin screen A/B

- 방법: 흉내 하위 세션(같은 모델 Claude Opus 5.5), 스킬 이름·설명 904자 한 줄 + "맞으면 SKILL.md를 먼저 읽는다". 스킬 쪽만 스킬 스크립트의 headless Chrome·127.0.0.1 서버 허용. 비교 대상은 공통 기준선 [[anthropic-skills]] A/B의 스킬 없음·frontend-design. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 원래 관리자 화면을 `consistency.mjs`에 넣으면 FAIL 26, WARN 11(`hero-fill`, `cta`, `one-section`, `section-height`, `container-edges`, 320px `off-viewport`). 관리자 화면을 랜딩 페이지로 읽는다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 세션은 SKILL.md를 읽고 레퍼런스에서 `admin|dashboard|internal tool|back.?office|관리자|data table`을 grep한 뒤 "회사 홍보 사이트용"이라며 게이트를 켜지 않았다. 가져온 것은 색·움직임 변수 묶기, 포커스 표시, 버튼 떠오름·눌림 반응. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 결과: App.jsx +182/−29, styles.css +214/−17, 추가 코드 350줄, 새 의존성 0, CSS 7.47 kB·JS 225.80 kB. 주문번호 검색, 상태 필터, 확인 창(`<dialog>`), 토스트, 결과 없음 초기화. 기준선 스킬 없음(+322/−39, 282줄, 파일 4개)과 모양이 비슷하다. 468.8초, 도구 42회, 128,272토큰. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 390px: 스킬 없음 573px, frontend-design 684px로 밀렸던 `.sr-only` 머리글 버그를 이 세션은 캡처로 찾아 `position: relative`로 고쳤다(390/390). 브라우저 허용이라는 조건 차이에서 나온 결과다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 세션은 스킬의 `shoot.mjs`를 본떠 `.taste-skill/probe.mjs`(5234 포트 + `CHROME_PATH` Chrome을 DevTools 프로토콜로 조작)를 직접 썼다. "브라우저를 직접 띄우지 말라"는 규칙을 넘어선 것이고, 끝나기 전에 폴더째 지웠다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- Fieldbook 코퍼스 29벌 중 [[axe-core]] WCAG 0건이면서 취소 뒤 포커스가 body로 떨어지지 않고(DIV), 390px에서 넘치지 않고, 행 버튼 이름이 서로 다른 코드는 taste-skill 관리자 화면 하나였다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Cafe landing A/B

- 과제(지어낸 의뢰): "망원동에 있는 작은 로스터리 카페 '느린물결'의 홈페이지를 만들어 주세요 … 가게 사진은 아직 없어요." 빈 폴더, 스킬 있음·없음 1회씩. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 스킬 세션 흐름: 0~1분 SKILL.md와 레퍼런스 12개 읽기 → 2분 게이트 켜기 → 2.5~12분 뽑기·사진(커먼즈 검색 17번) → 16분 첫 `index.html` → 17~86분 캡처·레이아웃·5개 폭 검사(한 번 약 7분)·고치기, 게이트 1라운드 FAIL 3, 2라운드 FAIL 1, PASS → 86~100분 vite 확인과 마지막 검사. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 스킬 결과: 1440 7.0화면, 390 8.0화면, img 12개(사진 10장: 목록 7, 실시간 검색 3), 글꼴 Gabarito+Figtree+Gowun Dodum 부분 집합, 전송량 1,014.7 KiB·요청 34(perf.mjs 1440), FAIL 0·WARN 4. 5개 폭 전체 검사 FAIL 1(폰 8화면, 면제)·WARN 36. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 면제 2건: `hero-lines`("한글 한 글자가 라틴 두 글자 폭"), `section-height`(스크롤 사진 구간 3화면으로 폰 8화면). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 스킬 결과는 키트 `assets/`를 통째로 복사해 프로젝트가 27MB(키트 1,523개 파일 + 사진 33개 2.7MB)다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 스킬 없음 결과: 4개 파일 27.5KB, 1440 3.4화면, 사진 0(SVG 그림 둘), 크림 `#f3eee6` + Gowun Batang 세리프 + 갈색 강조 + `.eyebrow` 키커. 전송량 432.8 KiB 중 글꼴 25개 파일 380.3 KiB로 perf.mjs FAIL 2. 스킬 검사기(quick 1440·390) FAIL 46·WARN 16(`tilt` −3.0°, 본문 대비 6.7:1, `cta`, 섹션 높이 등). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 지어낸 사실: 스킬 쪽은 SKILL.md가 장소형에 허용하는 대로 배전도 메뉴 3가지와 가격 8개를 `data-assumed`로 넣고 답장에서 확인을 요청했다. 스킬 없는 쪽은 가격 자리에 "매장에서 물어봐 주세요"를 쓰고 지어내지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 세션 규칙 차이: 스킬 쪽 규칙에 "확인은 `npx vite build`"가 남아 있어 세션이 `npx --yes vite`를 받아 빌드했고, 동적 import가 깨지자 파일을 그대로 복사하는 `vite.config.js`를 썼다. 스킬 없는 쪽 규칙은 "빌드 단계 없음". [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Korean pages

- 글꼴 짝 39개가 모두 라틴 글꼴이고 레퍼런스·스크립트·목록에 Korean, Hangul, CJK가 없다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 카페 세션은 Gowun Dodum을 대체 글꼴로 붙이고 Google Fonts `text=` 인자로 쓴 글자만 받는 `tools/ko-font.mjs`를 만들었다(글꼴 3개 파일 76.6 KiB). 문구를 고칠 때마다 다시 돌려야 한다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `copy-lint.mjs`는 한국어 페이지를 "209 words, 0 FAIL, 0 WARN"으로 통과시켰다. 규칙이 영어 단어 목록이다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 키트 `system.js`: 폰 메뉴 버튼 `aria-label="Show ${label} links"`, 영업 중 표시 "Open now, until …"/"Closed, opens …". 키트 수정 금지 규칙 때문에 세션이 고치지 않고 보고했다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Limits and gotchas

- 비용: 카페 과제에서 스킬 없는 쪽 대비 시간 10.7배, 토큰 6.0배. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 관리자·앱 화면에는 기준이 맞지 않는다. 설명에 "polish", "SaaS", "inside an existing React … project"가 있어 그런 요청마다 본문을 읽게 된다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 대역 사진과 가정 가격이 페이지에는 표시 없이 들어간다(캡션 금지 규칙). 보고서를 읽지 않고 배포하면 사실과 다른 페이지가 된다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 카페 세션이 후보 사진 32장을 `curl`(User-Agent `photo-check/1.0`)로 받아 프로젝트 밖(세션 scratchpad, 6.1MB)에 저장했다. 분석자가 작업 폴더로 옮겼다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 1회씩만 돌린 결과다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Security and privacy

- Stop 훅이 스킬을 부른 세션 내내 남고, 켜진 빌드가 있으면 멈출 때마다 Chrome 검사를 최대 9.5분 돌린다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `CHROME_PATH`가 없으면 사용자의 `/Applications/Google Chrome.app`을 headless로 띄우고 프로필은 `os.tmpdir()` 아래(또는 `TASTE_SKILL_TMP`)에 만든 뒤 지운다. `--use-mock-keychain` 없음. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- `TASTE_SKILL_RECENT=<file>`을 켜야만 프로젝트 밖(공유 기록 파일)에 쓴다. 기본은 프로젝트의 `.taste-skill/`. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 스크립트에서 `telemetry|analytics|posthog|segment|sentry` 0건. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Use cases

- 회사·가게 소개 페이지 초안(해 봤다): 결과를 받으면 답장의 가정·대역 목록부터 확인한다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 검사기만 쓰기(해 봤다): `consistency.mjs`, `perf.mjs`를 마케팅 페이지 QA에. 관리자 화면에는 맞지 않는다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 관리자 화면 작업에는 넣지 않기(해 봤다): [[anthropic-skills]] frontend-design이나 webapp-testing이 가볍다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (아이디어) taste-skill로 짓고 [[impeccable]] 탐지기로 한 번 더 보기. 글꼴 기준(Geist, Fraunces)이 다르다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Related

- [[hallmark]]: 같은 "새 페이지를 뽑아 짓고 브라우저 린트" 계열. taste-skill은 대상을 회사·가게 사이트로 좁히고 사진을 구해 오며 Stop 훅 게이트를 둔다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[impeccable]]: 있는 화면을 탐지·다듬는 쪽. [[anthropic-skills]] frontend-design: 검사기 없는 지침 한 장. [[ai-slop]]: '티' 정의 비교. [[agent-skills]], [[claude-code]](스킬 앞머리 훅). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[react-doctor]] — 관리자 화면 결과의 `<dialog onClick>`(바깥 클릭 닫기)에 `no-noninteractive-element-interactions`가 걸리지만 Enter로 열리고 Esc로 닫혀 키보드 문제는 없었다(headless). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
