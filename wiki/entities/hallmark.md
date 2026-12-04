---
name: hallmark
description: 코딩 에이전트가 새 페이지를 만들 때 'AI가 만든 티'를 내지 않게 하는 디자인 스킬. 바닥 규칙(Floor) 16개, 테마 50개 뽑기, 페이지 골격 21개, 브라우저 렌더 린트(sloplint)와 서브에이전트 리뷰 두 번을 묶었다. 에이전트에게 마케팅 페이지를 맡기거나 화면을 규칙으로 린트하려 할 때 읽는다.
aliases: ["Hallmark", "할마크", "hallmark", "Nutlope/hallmark", "nutlope/hallmark", "usehallmark.com", "sloplint", "sloplint.mjs", "/hallmark", "$hallmark", "anti-AI-slop design skill"]
metadata:
  type: agent-skill
  repo: Nutlope/hallmark
  homepage: https://www.usehallmark.com/
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 디자인 QA]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-hallmark, 2026-12-01-legacy-modernization-agents, 2026-12-01-open-design, 2026-12-04-anthropic-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-ui-ux-pro-max, 2026-12-04-taste-skill, 2026-12-04-skills-cli]
  goals: [ui-design]
  use_when: "마케팅·소개 페이지를 새로 지으며 처음부터 'AI 티'를 막고 싶을 때(테마 뽑기·히어로 린트·서브에이전트 리뷰 두 번으로 3 FAIL 2 REFLEX에서 0 FAIL 0 REFLEX). 결정 기록과 자료 요청을 함께 넘겨받고 싶을 때."
  avoid_when: "있는 페이지를 검사·다듬을 때(사용자가 `/hallmark redesign`·`audit`로 불러야만 손봄, impeccable 쪽). 관리자·업무 화면(해 보지 않았고 같은 새 페이지용 taste-skill 검사기는 관리자 화면을 랜딩으로 읽었다, anthropic-skills frontend-design 쪽). 한국어 페이지를 테마 그대로 쓸 때(49개가 라틴 Google Fonts, `keep-all` 없음)."
  install_risk: medium
  cost: "설치 5.3초·7.1MB + puppeteer-core 0.89초(32MB), 렌더 린트 1.5~3.4초, 서브에이전트 리뷰 1분 12초·3분 2초, 페이지 하나에 린트 15회(1회)"
  evidence: one-run
---

## Current picture

- 마크다운과 Node 스크립트로만 된 에이전트 스킬이다. SKILL.md 154줄이 바닥 규칙(Floor) 16개와 0~7단계 흐름을 정하고, 테마 50개, 페이지 골격 21개, 장르 4개, 위키미디어 사진 755장 목록을 참고 파일로 둔다. 설치본 7.1MB. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 검사기 `sloplint.mjs`(4,426줄)는 의존성 없는 정적 검사이고, `--render`는 puppeteer-core와 Chrome으로 여러 폭을 잰다. 게이트는 `TIERS` 표에 105개(Floor 47, Reflex 57, Ledger 1). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 분석 에이전트가 스킬 흐름을 그대로 따라 Fieldbook 소개 페이지 하나를 만들었다. 테마 뽑기는 첫판이 모두 어두워 한 번 다시 뽑았고(Furrow), 히어로 린트 3 FAIL 2 REFLEX에서 시작해 서브에이전트 리뷰 두 번(지적 5건, 6건)을 거쳐 최종 0 FAIL 0 REFLEX(1 DISMISSED)로 끝났다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 렌더 린트는 1.5~3.4초에 히어로 아래 빈 공간(px), 짓눌린 칸 폭, 다른 요소 밑에 깔린 글자 같은 것을 숫자로 짚었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬 스크립트는 LLM을 부르지 않는다. 키가 필요한 건 이미지 생성(`imagegen.mjs`, Together AI) 하나다. 리뷰의 "새 눈"은 호스트 에이전트의 서브에이전트다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 한국어 주의: 테마 파일·참고 문서에 Korean/CJK/Hangul 언급이 없고, `base.css`에 `word-break: keep-all`이 없어 제목이 단어 중간에서 끊겼다. 린트는 이를 잡지 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 주의: `CHROME_PATH`가 없으면 렌더 린트와 캡처가 `/Applications/Google Chrome.app`을 headless로 띄운다. README 설치 명령은 `-g`(홈 폴더)와 `npm i -g puppeteer-core`다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 같은 생각의 다른 사례: [[legacy-modernization-agents]] parity 점수(이름이 남았는지)는 `--before`/`--kept`와 같은 생각이고, [[open-design]]은 생성 루프 안 린트 16개와 글·값을 나눈 `DESIGN.md` + `tokens.css`로 'AI 티'를 막는다(둘 다 문서·코드로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Build flow as followed, Sloplint results, Fresh-context reviews, Edit-time hook, Korean pages, External services, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 새 페이지에서 'AI 티'를 막는 쪽으로 맞다: 스킬 흐름대로 소개 페이지 하나를 지어 히어로 린트 3 FAIL 2 REFLEX에서 최종 0 FAIL 0 REFLEX(1 DISMISSED)까지 갔고, 렌더 린트(1.5~3.4초)가 리뷰를 고치다 생긴 회귀(1920px 히어로 넘침, 다른 요소 밑에 깔린 글자)를 숫자로 잡았다. 맥락 없는 서브에이전트 리뷰 두 번은 린트 밖 지적(흔한 섹션 제목, 캡처 잘림 등) 11건을 냈다(1회). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (판정) 'AI 티' 검사를 나눠 쓴다: 처음부터 짓는 쪽은 Hallmark, 있는 페이지를 찾아 고치는 쪽은 [[impeccable]]이다. 같은 "새 회사 페이지 + 브라우저 검사기" 계열인 [[taste-skill]]은 대상을 회사·가게 사이트로 좁히고 사진을 구해 오며 카페 과제에 5,979.3초가 들었다. 셋을 같은 페이지에 나란히 돌린 적은 없다(1회). [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 검사기 없는 지침과의 차이: [[anthropic-skills]] frontend-design과 'AI 티' 목록(대문자 eyebrow, 가운데점 메타, 링크 화살표, 한 단어 강조)이 겹치지만 Hallmark는 그것을 게이트 105개 린트로 검사한다. 관리자 화면 과제에는 넣어 보지 않았고, 같은 새 페이지용인 taste-skill 검사기가 관리자 화면에 FAIL 26을 낸 것으로 보아 업무 화면에는 기대를 낮춘다(추정). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 한국어 페이지는 미리 손봐야 한다: 테마 50개 중 49개가 라틴 Google Fonts이고 `base.css`에 `word-break: keep-all`이 없어 375px 제목이 단어 중간에서 끊겼는데 린트가 잡지 않았다. 한글 글꼴 토큰과 `keep-all`을 먼저 둔다(1회). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (판정) install_risk medium(기준 2): 스킬 스크립트는 LLM·텔레메트리가 없지만, README 설치가 `-g`로 홈의 스킬 폴더에 쓰고 `npm i -g puppeteer-core`를 권하며, `install-hook.mjs --global`은 켜면 `~/.claude/settings.json`을 고친다([[cautions-medium]] 118번). README 명령의 skills CLI는 사용 기록을 기본으로 보낸다(102번). `TOGETHER_API_KEY`가 환경에 있으면 comp 단계에서 Together AI를 부르고([[cautions-low]] 249번), 렌더 린트는 `CHROME_PATH`가 없으면 사용자 Chrome을 띄운다(268번). 낮추는 법: `-g` 없이 프로젝트 범위 설치, `npm install -D puppeteer-core --ignore-scripts`, `CHROME_PATH`, `DISABLE_TELEMETRY=1`(이번 방식, 홈 설정 폴더 수정 시각이 전후 같았다). 결과 페이지의 Google Fonts·위키미디어 핫링크는 248번. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## What it is

- 라이선스 MIT, GitHub 스타 63,911(2026-12-01), 분석 커밋 `04977e1`(2026-11-11), 스킬 `version: 2.0.0`. README는 "Made by Together AI"라고 적는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 지원 하네스: Claude Code(`/hallmark`), Codex CLI(`$hallmark`), Cursor, OpenCode. Claude Code 플러그인(`/plugin marketplace add nutlope/hallmark`)으로도 설치할 수 있다(README, 해 보지 않음). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 바닥 규칙(Floor) 예: 모든 색·글꼴은 `:root` 토큰으로, `transition: all` 금지, 제목 위 eyebrow 금지, 자간 넓힌 대문자 라벨 금지, 보라-파랑 그라데이션·카드 안 카드·이모지 아이콘 금지, 1280×800에서 히어로 제목·한 문장·주 버튼이 보일 것, 화면당 약 80단어, 지어낸 숫자·후기·로고 금지. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 게이트 등급: Floor(면제 불가, FAIL), Reflex(모델의 습관, 이유를 적어 waive 가능, REFLEX), Finish(마감 디테일, 막지 않음), Ledger(반복 기록, NOTE). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마는 "재료"다. 종이색, 글꼴, 표면, 컨트롤, 움직임, 금지 사항을 정하고 페이지 내용과 순서는 정하지 않는다. 테마 파일은 각 8KB 이하 마크다운 + 완성 페이지 그림 한 장. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마 50개: 장르 editorial 20, modern-minimal 12, playful 9, atmospheric 9 / 종이 light 31, dark 13, mid 6(`references/themes/index.json`). 50개 중 49개가 Google Fonts를 불러온다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 동사: `/hallmark redesign <path>`(내용과 연결을 지키며 다시 디자인), `/hallmark audit <path>`(보고만). 기존 디자인에는 사용자가 Hallmark를 이름으로 부를 때만 쓴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 레포 현재 트리는 파일 860개, 66MB이고 그중 57.7MB가 공식 사이트 `site/`다. 얕은 클론은 123MB(.git 59MB). [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## How to run

- 프로젝트 범위 설치: `npx -y skills@1.9.1 add nutlope/hallmark --skill hallmark --agent claude-code --yes`(가짜 HOME, `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`, 5.3초). `.claude/skills/hallmark`에 레포와 같은 7.1MB가 복사되고 커밋이 `skills-lock.json`에 남았다. 요약 문구의 `./.agents/skills/hallmark`는 생기지 않았다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 렌더 린트 준비: 전역 대신 `npm install -D puppeteer-core@25.19.0 --ignore-scripts`(0.89초, 25개 패키지, 설치 스크립트 없음). `CHROME_PATH`로 Playwright 캐시의 Chrome for Testing 153을 가리켰다. puppeteer 기본 인자에 `--use-mock-keychain`이 있어 가짜 HOME에서 멈추지 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 린트: `node <skill-dir>/scripts/sloplint.mjs <files> --genre <genre> --render [--stage hero] [--json] [--scope page|component|app] [--url http://localhost:<port>/<route>]`. 스크린샷은 대상 옆 `.hallmark/shots/`에 쓴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마: `theme.mjs deal --genre <g> --prompt "<p>" --log .hallmark/log.json [--reroll 1]`, `theme.mjs draw --material photo|product|words --job <job> --theme <slug>`, `theme.mjs scaffold <slug> --dealt "<n>/3, seed <seed>" --dir .`, `theme.mjs log --entry '<json>'`. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 제품 캡처: `capture.mjs <url|file.html> [--sizes desktop,phone] [--selector "<css>"] [--full]`이 2x PNG와 `<img>` 줄을 출력한다. `--cdp <port>`로 DevTools 포트가 열린 데스크톱 앱 창도 찍는다(문서, 해 보지 않음). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 사진: `theme.mjs photos "<subject>" --theme <slug>`는 로컬 `photos.json`에서 골라 오프라인으로 돈다. 결과는 `upload.wikimedia.org` 핫링크와 크레딧 줄이고, `--save <dir>`일 때만 내려받는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Build flow as followed

- 0단계 pre-flight: 제품이 다른 곳에 있으면 띄워 찍는다. Fieldbook 목록과 글 하나를 `capture.mjs`로 찍었다(3.7초, 2.1초). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- brand-truth 절차는 실제 브랜드의 홈페이지 CSS에서 색·글꼴을 뽑는데 `localhost`, `file:`, 사설 IP를 거부한다. 공개 주소가 없는 Fieldbook은 "브랜드 고정 없음"으로 갔다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 1단계 질문 네 개(자료, 대상, 할 일, 톤)는 headless 실행이면 묻지 않고 추정해 한 줄로 적는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 장르는 요청 낱말로 정한다. "AI tool"(atmospheric)과 "developer tool"(modern-minimal)이 둘 다 걸려 modern-minimal을 골랐다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `deal` r0은 Console, Blueprint, Vantage(모두 dark 또는 mid)였고 0.03초. Fieldbook의 라이트 원칙 때문에 `--reroll 1`, r1은 Furrow, Dusk, Ultraviolet. Furrow(light/grotesk-sans/warm)를 골랐다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- README가 Furrow를 소개하는 예시 페이지 이름이 "Fieldbook, farm records"다(이름만 같은 농장 기록 앱). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `draw 578c3d`는 Stat-Led·Index 히어로·masthead·colophon block을 냈다. Stat-Led는 "사용자가 준 숫자"가 필요한데 글 수가 계속 바뀌어 Index-First로 바꾸고 Picks 블록에 이유를 적었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 6단계: `scaffold`가 `tokens.css`·`base.css`를 쓰고 CSS 첫 줄 도장(stamp) 틀을 준다. 히어로만 먼저 짓고 `--stage hero` 린트 → 히어로 리뷰 → 나머지 섹션 순서. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 결과 페이지: index.html 242줄, styles.css 169줄. 히어로 Index(글 여섯 편 표), Showcase, Switcher, Split(수첩 카드), Grid(나머지 여섯 편), colophon 바닥글. 보이는 단어 362개(코드 제외, 분석 에이전트가 셈). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 7단계 마무리: 자료 요청(슬롯마다 크기와 들어갈 것), Picks 갱신, `theme.mjs log`로 `.hallmark/log.json`에 기록. 다음 빌드는 지난 세 번과 같은 골격을 피한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Sloplint results

- 레포 `fixtures/eyebrow-fail` 복사본: `10 FAIL, 5 REFLEX, 3 WARN`, 2.1초, 스크린샷 5장, 종료 코드 1. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 첫 히어로 린트: `FAIL 49a`(375px에서 내비 링크 접힘) 3건, `REFLEX 44a`(히어로가 아래로 치우침), `REFLEX 79`(1440px에서 167px 빈 띠). 1.5초. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 첫 전체 린트: `REFLEX 49b`(320px 링크 접힘), `WARN F4`(채운 주 버튼 레시피 둘: `.btn--primary`와 선택된 탭). 3.4초. F4는 Furrow 규칙(주황은 주 버튼과 선택된 탭)을 근거로 CSS에 `dismissed F4`로 기록했다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 마무리 리뷰를 고치다 생긴 회귀를 린트가 잡았다: `FAIL 44d`(1920px 히어로가 화면을 넘음), `REFLEX 44c`, `WARN F17`(제목 칸 136px로 짓눌림), `FAIL 73`(글자가 다른 요소 밑에 깔림). 원인은 분석 에이전트가 만든 클래스 이름 충돌이었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 최종: `sloplint: 0 FAIL, 0 WARN, 1 DISMISSED across 2 file(s).`, exit 0, `--json` summary `{"fails": 0, "reflex": 0, ..., "dismissed": 1, "render": "ran"}`. 히어로 린트 6회, 전체 린트 8회 + 최종 1회. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 종료 코드는 FAIL이 있으면 1, 깨끗하면 0이었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Fresh-context reviews

- gates.md § 6: 만든 쪽은 `review-hero.md`·`review-finish.md`를 열지 말고, 서브에이전트에게 그 파일을 읽으라고 한 뒤 캡처와 도장 등을 넘긴다. 서브에이전트가 없을 때만 직접 읽고 `in-thread`로 기록한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 히어로 리뷰: 1분 12초, 첫 단어 `fix`, 지적 5건(시그니처가 가장 조용함, 제목이 어느 블로그에나 맞음, 테마 글꼴이 한글에 안 보임, 테마 그림보다 덜 완성됨, 표 캡션 위치). 분석 에이전트 판정 3 resolved 2 partial. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 마무리 리뷰: 3분 2초, 첫 단어 `fix`, 지적 6건(탭이 위 캡처와 같은 내용으로 열림, 폰 캡처 잘림, 목록 캡처 왼쪽 잘림, 가로 스크롤 카드 잘림, 375px 경로 한 글자 넘김, 섹션 제목이 흔함). 6 resolved. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 결과는 도장에 `hero-review: fix · 5 findings · 3 resolved 2 partial · finish-review: subagent · 6 findings · 6 resolved`처럼 남긴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Edit-time hook

- `install-hook.mjs --print`는 `PostToolUse`, matcher `Write|Edit|MultiEdit`, `node ".../lint-hook.mjs"`, timeout 10을 출력한다. 기본 쓰기 위치는 현재 폴더 `.claude/settings.json`, `--global`이면 `~/.claude/settings.json`. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `lint-hook.mjs`는 `/* Hallmark` 도장이 있는 .html/.css(또는 `.hallmark` 폴더가 있는 프로젝트의 jsx·tsx·vue·svelte·astro)만 `--tier floor`로 4초 제한 검사하고, FAIL을 `additionalContext`로 돌려준다. 막지 않는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `transition: all`, `#fff`, 자간 0.2em 대문자를 넣은 복사본에 JSON을 넣자 `Hallmark Floor check on styles.css: 3 FAILs.`(10a, 48, 67). 같은 파일 전체 렌더 린트는 6 FAIL(정적 7a 추가, 렌더 40·41 대비 1.13:1). [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Korean pages

- 테마 파일과 참고 문서에 Korean, CJK, Hangul이 나오지 않는다. Furrow의 Red Hat에는 한글이 없어 한국어가 시스템 글꼴로 떨어졌다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `base.css`에 `word-break: keep-all`이 없어 375px에서 제목이 "보/고"처럼 끊겼고 린트는 잡지 않았다(버튼·링크 접힘만 본다). 직접 `body { word-break: keep-all; }`를 넣었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 히어로 리뷰 뒤 글꼴 토큰에 Pretendard(jsDelivr)를 넣어 한글을 맞췄다. 테마의 글꼴 목소리는 라틴 글자에만 남는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 한국어 본문에서도 화면당 단어 게이트(58)는 걸리지 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## External services

- `imagegen.mjs`: `TOGETHER_API_KEY`가 있을 때만 `https://api.together.xyz/v1/images/generations`(기본 모델 `black-forest-labs/FLUX.1.1-pro`). comp 단계(signal 9). 키 필요라 쓰지 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `theme.mjs photos --save`만 `upload.wikimedia.org`에서 내려받는다(User-Agent `Hallmark/2.0`). 저장 없이 쓰면 페이지가 위키미디어를 핫링크한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마 Build hint가 Google Fonts `<link>`를 넣는다. 페이지를 여는 브라우저가 `fonts.googleapis.com`에 요청한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- Inspo MCP 서버(`mcp__inspo__*`)가 세션에 있으면 그쪽이 디자인을 맡고 Hallmark는 검사(sweep)만 한다(flow.md signal 8, 해 보지 않음). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 레포의 `eval/`은 설치본에 들어가지 않는다. `eval/gen-cli.mjs`는 `claude` CLI를 띄우고, `eval/judge.py`는 `ANTHROPIC_API_KEY` 또는 `TOGETHER_API_KEY`로 비전 심사를 한다(읽기만 함). [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Limits and gotchas

- 지침이 길다. 페이지 하나에 SKILL.md, layout, anatomy, imagery, craft, 장르, 테마, `gates.md`(243줄)를 읽는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 뽑기에 "밝은 테마만" 같은 조건을 주는 방법을 찾지 못했다. 다시 뽑기는 "요청이 있을 때만". [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마 재료가 업종에 묶이기도 한다. Furrow의 대표 표면은 농장 측량 지도라 쓰지 않았고, 마무리 리뷰는 "히어로 아래 테마 재료가 수첩 카드 하나뿐"이라고 짚었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- `base.css`의 사진 보정 필터(`[data-slot] > img { filter: contrast(1.08) saturate(0.94); }`)가 제품 캡처 슬롯에도 걸려, `data-kind="product"`에서 `filter: none`으로 껐다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (추정) 스킬을 프로젝트 안에 설치하면 렌더 린트가 스킬 폴더에서 위로 올라가며 프로젝트의 `node_modules/puppeteer-core`를 찾는다. puppeteer 없이 정적 검사만 도는 경로는 확인하지 못했다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Security and privacy

- 주의(브라우저, medium): `sloplint-render.mjs`·`capture.mjs`·`picture.mjs`는 `CHROME_PATH`가 없으면 `/Applications/Google Chrome.app`부터 찾아 headless로 띄우고, puppeteer를 못 찾으면 `npm root -g`를 실행한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 주의(홈 폴더, medium): README 설치 `npx skills add nutlope/hallmark -g`와 `install.mjs`는 `~/.claude/skills`, `~/.agents/skills`, `~/.config/opencode/skills`에 쓴다. `install-hook.mjs --global`은 `~/.claude/settings.json`을 고친다. 렌더 검사용으로 `npm i -g puppeteer-core`를 권한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 주의(네트워크, low): 레포 `package.json`의 `serve`는 `python3 -m http.server --directory site 4173`이라 모든 인터페이스에 열린다(실행하지 않음). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 설치되는 스킬에는 텔레메트리 코드와 다른 에이전트 CLI를 띄우는 코드가 없었다. `fetch`는 imagegen과 photos `--save` 두 곳뿐. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 이번 실행은 가짜 HOME으로 돌렸고 `~/.claude`, `~/.claude/skills`, `~/.agents`의 수정 시각이 전후 같았다. 래퍼는 처음에 `NODE_EXTRA_CA_CERTS`를 넘기지 않았는데도 npm과 GitHub 클론이 됐다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Use cases

- 마케팅·소개 페이지 초안을 에이전트에게 맡김(해 봤다): 테마 뽑기 → 제품 캡처 → 히어로 린트·리뷰 → 전체 린트·리뷰로 0 FAIL 0 REFLEX. 결정 기록과 자료 요청이 함께 남는다. 한국어 페이지는 한글 글꼴 토큰과 `word-break: keep-all`을 먼저 둔다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (아이디어) 사내 도구 화면: flow.md의 App screens 갈래(컨트롤 32~40px, 표 우선, 로딩·비었음·오류·채움 네 상태)와 `sloplint --scope app`. 문서만 읽었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (아이디어) CI에서 바뀐 화면을 `sloplint --render --json`이나 `--url`로 검사하고 종료 코드로 막기. [[code-review]] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (아이디어) 레거시 현대화: `sloplint --before`가 원래 페이지의 링크·입력칸·핸들러·제목을 `.hallmark/before.json`에 기록하고 `--kept`가 하나라도 빠지면 실패시킨다(README). as-is/to-be 비교에 붙일 수 있다. [[legacy-modernization]] [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## Related

- [[impeccable]] — 비교 대상. Hallmark는 새 페이지를 짓는 쪽, Impeccable은 있는 페이지를 탐지기와 명령으로 다듬는 쪽. README의 영감 목록 첫 줄. 두 검사기를 같은 페이지에 나란히 돌리지는 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[agent-skills]] — 서브에이전트 리뷰를 요구하는 스킬. 프로젝트 범위 설치는 [[skills-cli]]. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[design-systems]] — 테마 토큰(`tokens.css`), `design.md`가 있으면 테마 뽑기를 건너뛴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[ai-slop]] — 'AI가 만든 티'. Hallmark Floor와 Impeccable slop 규칙의 정의 비교. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[code-review]] — 렌더 린트가 회귀를 잡고 서브에이전트 리뷰가 린트 밖 지적을 낸 사례. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[claude-code]], [[codex]] — `/hallmark`, `$hallmark`로 부르는 호스트, PostToolUse 린트 훅. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[legacy-modernization]] — `--before`/`--kept` 아이디어. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[cautions]] — 브라우저 경로, 홈 폴더 쓰기, 핫링크 주의.
- [[2026-12-01-hallmark]] — 원문 글.
- [[legacy-modernization-agents]] — parity 점수(COBOL이 선언한 이름이 생성 코드에 남았는지)는 `sloplint --before`/`--kept`(옮기다 잃은 요소 검사)와 같은 생각이다. 둘 다 "남았는지"만 보고 동작은 보지 않는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- [[open-design]] — 새 결과물을 만들며 'AI 티'를 막는 다른 방식(craft 규칙 + 린트 + 5축 비평, 문서·코드로만). `craft/typography.md`에 CJK 규칙(제목 line-height 1.3~1.4, 음수 자간 금지)이 있고 `.od-keep`(keep-all)은 짧은 라벨에만 있다. 루트 `design.md`를 따르는 Hallmark와 달리 글(DESIGN.md)과 값(tokens.css)을 나눈다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[anthropic-skills]] — frontend-design은 같은 'AI 티' 목록 일부(대문자 eyebrow, 가운데점, 화살표, 한 단어 강조)를 검사기 없이 지침으로만 다룬다. 새 페이지에서 나란히 돌린 적은 없다([[ai-slop]]). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[vercel-agent-skills]] — 넘침 같은 렌더링 문제는 렌더 린트처럼 화면을 여는 검사가 필요하다는 사례(코드만 읽는 리뷰가 390px 넘침 세 건을 놓침). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[ui-ux-pro-max]] — 한국어 질의 0건, 한글 없는 추천 글꼴로 이 스킬의 한국어 문제와 같다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[taste-skill]] — 새 회사·가게 페이지를 짓는 다른 스킬. 기울인 요소·키커를 Floor처럼 잡고 `consistency.mjs`로 브라우저 검사를 한다([[ai-slop]]). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
