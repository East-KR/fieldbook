---
name: 2026-12-04-dev-browser
description: "원문 글: 브라우저를 Puppeteer 스크립트로 다루게 하는 dev-browser, QA 실험대에서 세 번 돌려 봤어요. dev-browser는 코딩 에이전트가 짧은 JavaScript(Puppeteer) 스크립트로 Chrome을 조작하게 하는 CLI와, 그 CLI를 쓰라고 알려 주는 한 쪽짜리 스킬이에요."
metadata:
  type: "article"
  title: "브라우저를 Puppeteer 스크립트로 다루게 하는 dev-browser, QA 실험대에서 세 번 돌려 봤어요"
  date: "2026-12-04"
  repo: "SawyerHood/dev-browser"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성", "에이전트 보안"]
  reading_minutes: 21
  byline: "github.com/SawyerHood/dev-browser 읽는 데 21분 v1.0.0 · 소스 520ba5c"
  human_page: "../../site/2026-12-04-dev-browser.html"
---

# 브라우저를 Puppeteer 스크립트로 다루게 하는 dev-browser, QA 실험대에서 세 번 돌려 봤어요

dev-browser는 코딩 에이전트가 짧은 JavaScript(Puppeteer) 스크립트로 Chrome을 조작하게 하는 CLI와, 그 CLI를 쓰라고 알려 주는 한 쪽짜리 스킬이에요.

## 세 줄 요약

- dev-browser 1.0은 Bun으로 묶은 실행 파일(맥 arm64 65MB) 하나에 데몬과 Puppeteer가 들어 있어요. 에이전트는 `dev-browser <<'EOF' … EOF`로 스크립트를 보내고, 이름 붙인 탭은 명령 사이에 그대로 남아요. 스킬(SKILL.md 1.8KB)은 설치법과 "먼저 `dev-browser --help`를 읽어라"가 거의 전부이고, 실제 사용 안내는 30KB짜리 `--help`예요.
- 공통 QA 실험대(문제 5개를 심은 주문 화면)에 같은 요청으로 두 번, 소스를 못 읽게 하고 한 번 맡겼어요. 세 번 모두 5개를 다 찾았고 오탐은 없었어요. 같은 요청 두 번은 원인 줄까지 적었어요(204.7초·87,882토큰, 305.6초·102,836토큰). 스킬 없는 기준선도 5/5(386.6초·103,420토큰)라서 찾는 능력이 늘었다고 할 근거는 없어요.
- 에이전트에게 dev 서버 화면을 여러 단계에 걸쳐 확인시키고 싶은 FE 개발자에게 맞아요. 다만 기본이 창을 띄우는 headed 모드이고, `--connect`를 값 없이 쓰면 127.0.0.1의 9222~9229 포트에서 원격 디버깅이 열린 Chrome을 찾아 붙어요. 제 맥에서는 평소 쓰는 Chrome이 9222를 열어 두고 있어서, 래퍼로 이 경로를 막고 돌렸어요.

에이전트에게 브라우저를 쥐여 주는 방법을 이번 스킬 묶음(검증·브라우저)에서 여러 개 봤어요. [playwright-cli](2026-12-04-playwright-cli.html)와 [agent-browser](2026-12-04-agent-browser.html)는 `click e12`처럼 한 동작씩 명령을 보내고, [playwright-skill](2026-12-04-playwright-skill.html)은 Playwright 스크립트 파일을 짜서 돌려요. dev-browser는 그 중간이에요. 브라우저는 데몬이 계속 들고 있고, 에이전트는 매번 짧은 스크립트를 보내요. 한 번 호출에 "찾고, 누르고, 확인하기"를 함께 넣을 수 있다는 게 이 도구가 내세우는 점이에요.

레포 소개는 "A Claude Skill to give your agent the ability to use a web browser"이고 별은 6,764개(2026-12-04)예요. 처음에는 Claude Code 플러그인이었고, 그때는 Chrome 확장 프로그램을 깔아 내 Chrome의 로그인된 탭을 조작하는 모드도 있었어요(지금은 `archive/browser-skill-v1.0.0` 태그에 남아 있어요). 2026-11-03에 나온 1.0은 같은 저자가 doobie라는 이름으로 만들던 Puppeteer·Bun 구현으로 통째로 바뀌었어요. 확장 프로그램은 없어졌고, 대신 원격 디버깅 포트로 이미 떠 있는 Chrome에 붙는 `--connect`가 생겼어요.

그래서 두 가지가 궁금했어요. 스크립트를 쓰는 도구를 받은 에이전트가 실제로 어떻게 일하는지, 그리고 내 브라우저에 붙는 길이 얼마나 쉽게 열리는지예요. QA 결과는 같은 묶음의 다른 브라우저 스킬과 같은 실험대, 같은 요청 문장으로 비교했어요.

## 스킬은 안내문 한 장, 본체는 데몬을 품은 CLI

레포에서 스킬은 `skills/dev-browser/SKILL.md` 하나(1,820바이트)예요. 설명은 "Browser automation with persistent named pages via the dev-browser CLI"로 시작하고, "go to [url]", "click on", "test the website" 같은 촉발 문구를 늘어놓아요. 본문은 설치 명령 두 줄(`npm install -g dev-browser`, `dev-browser install`), 짧은 예제, 주의 몇 줄이에요. 핵심 지시는 "Run `dev-browser --help` (full guide; `dev-browser help <topic>` for one section) before non-trivial work."예요. 안내서 본문은 `docs/help.md`(29,840바이트)이고, 실행 파일에 묻혀 나와요.

레포의 나머지는 CLI 소스예요. TypeScript 8,274줄(`src/`)과 테스트 파일 32개가 있고, 릴리스 때 `bun build --compile`로 맥·리눅스용 실행 파일을 만들어 GitHub Releases에 올려요. npm 패키지 `dev-browser`에는 파일이 8개뿐이에요. 실행 파일을 찾아 돌리는 shim, 실행 파일을 내려받는 postinstall 스크립트, README, help.md, SKILL.md 정도예요.

첫 호출이 데몬을 띄우고, 데몬이 Chrome을 띄워요. 데몬은 `~/.dev-browser/v1/daemon.sock` 유닉스 소켓으로 요청을 받고, 스크립트를 매번 새 `node:vm` 컨텍스트에서 실제 Puppeteer `Page` 객체와 함께 돌려요. `browser.getPage("main")`처럼 이름을 붙인 탭은 다음 호출에서도 이어져요. Puppeteer API 위에 에이전트용 도우미가 몇 개 붙어요.

| 도우미 | 하는 일 |
| --- | --- |
| `page.snapshot({ interactive: true })` | 접근성 트리를 YAML로 돌려주고 요소마다 `[ref=e12]`를 붙여요 |
| `page.click("ref/e12")` | 스냅숏의 ref를 Puppeteer 셀렉터로 그대로 써요 |
| `page.snapshot({ track: "main" })` | 같은 이름의 이전 스냅숏과 줄 단위 차이만 돌려줘요 |
| `page.shot()` | JPEG를 `~/.dev-browser/v1/tmp/`에 저장하고 경로를 찍어요. 에이전트는 그 파일을 열어 봐요 |
| `page.waitForLoad()` | 네트워크 300ms, DOM 200ms가 조용해질 때까지 기다려요(최대 3초) |
| `page.fill(sel, text)` | React 입력칸에도 값이 들어가게 지우고 입력하고, 날짜 입력은 값을 바로 넣어요 |

`--help`가 권하는 흐름은 "보기, ref로 행동하기, 가장 싼 방법으로 확인하기"예요. 확인 비용은 url·title, 증분 스냅숏, 인터랙티브 스냅숏, 전체 스냅숏, 스크린샷 순으로 비싸니 싼 것부터 고르라고 해요. 0.2까지 있던 QuickJS 샌드박스와 좌표 클릭 도구(`page.cua`)는 1.0에서 빠졌고, 지금 README는 `node:vm`이 "not a security sandbox"라고 적어요.

브라우저를 잡는 방법은 네 가지예요.

| 방법 | 명령 | 무엇을 쓰나 |
| --- | --- | --- |
| 띄우기(기본) | `dev-browser` | 이름 붙인 전용 프로필(`~/.dev-browser/v1/browsers/<이름>/profile`)로 Chrome을 새로 띄워요. 기본은 창이 보이는 headed이고, `--headless`를 주면 1280×720 headless예요 |
| 붙기 | `dev-browser --connect [URL]` | 이미 떠 있는 Chrome에 붙어요. 값을 안 주면 `dev-browser chrome`이 기억해 둔 포트와 127.0.0.1의 9222~9229를 차례로 찔러 봐요 |
| 내 Chrome 띄우기 | `dev-browser chrome --profile NAME` | 설치된 Chrome을 전용 프로필과 원격 디버깅 포트로 띄우고 포트를 기억해요. Google 로그인처럼 자동화 브라우저를 막는 사이트용이에요 |
| MCP | `dev-browser mcp` | 같은 데몬을 stdio MCP 도구 5개로 내놓아요 |

Chrome은 `DEV_BROWSER_CHROME`, 설정 파일, `dev-browser install`이 받은 Chrome for Testing(약 150MB), 시스템 Chrome·Chromium·Edge·Brave 순으로 찾아요. 제 맥에서 `dev-browser chrome --list`는 `/Applications/Google Chrome.app`의 Chrome 하나를 보여 줬어요. 따로 지정하지 않으면 평소 쓰는 Chrome 실행 파일을 전용 프로필로 띄운다는 뜻이에요.

## 직접 써 봤어요

맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3)에서 했어요. 클론은 `repos/dev-browser`(1.4MB, v1.0.0, 커밋 520ba5c)에, 나머지는 모두 `work/dev-browser` 안에 뒀어요. README와 스킬은 `npm install -g`와 `dev-browser install-skill`(플래그가 없으면 `~/.claude`, `~/.codex`, `~/.agents` 세 곳에 SKILL.md를 써요)을 안내하지만 둘 다 하지 않았어요. 앱은 공통 QA 실험대 복사본을 배정 포트(5231~5233)에 띄웠어요.

### 설치 스크립트 확인하기

npm 패키지에는 `postinstall`(`node scripts/postinstall.cjs`)이 있어요. 이 맥에 맞는 실행 파일을 GitHub Releases에서 받아 같은 릴리스의 `SHA256SUMS`와 맞춰 보고, 전역 설치일 때만 전역 `dev-browser` 링크를 실행 파일로 바꿔요. 설치 스크립트를 막아도 첫 실행 때 shim이 같은 다운로드를 해요(`DEV_BROWSER_SKIP_DOWNLOAD=1`로 꺼요). 먼저 npm 타르볼 파일이 레포와 같은지 비교했고(6개 모두 같음), 작업 폴더에 프로젝트 설치로 받았어요.

```
cd work/dev-browser/tool
env -i PATH="$PATH" HOME=$W/home NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    npm_config_cache=$W/home/.npm DO_NOT_TRACK=1 \
    npm install --foreground-scripts dev-browser@1.0.0
```

*실행 결과*

```
> dev-browser@1.0.0 postinstall
> node scripts/postinstall.cjs

dev-browser: downloading dev-browser-darwin-arm64 v1.0.0 from https://github.com/SawyerHood/dev-browser/releases/download/v1.0.0
dev-browser: installed binary at ~/Desktop/Dev/OSS/work/dev-browser/tool/node_modules/dev-browser/bin/dev-browser-bin

added 1 package, and audited 2 packages in 10s
…
real 9.67
```

9.67초 걸렸고 node\_modules는 62MB였어요(거의 실행 파일 65,311,970바이트). 받은 파일의 SHA-256(`24ba8a88…`)은 릴리스의 `SHA256SUMS`와 같았어요. 릴리스 워크플로는 npm에 `--provenance`로 올려요.

소스에서 밖으로 나가는 요청을 찾아보니 이 다운로드 말고는 없었어요. 텔레메트리나 분석 코드도 없어요. 대신 홈 폴더에 상태를 많이 써요. `~/.dev-browser/v1/` 아래에 데몬 소켓·로그, 브라우저 프로필, 스크린샷(`tmp/`), 이름 붙인 탭 목록이 쌓여요. 띄우는 프로필마다 Chrome 환경설정을 고쳐 비밀번호 저장, 유출 경고, 자동 완성을 꺼요. 자동화 입력을 가로채는 팝업을 막으려는 설정이에요. 이번에 headless 프로필 하나가 35MB였어요.

### headless로만 돌게 래퍼 씌우기

스킬과 `--help`의 예제는 대부분 `--headless` 없이 `dev-browser`만 써요. 그대로 따르면 화면에 Chrome 창이 떠요. `--connect`도 걱정이었어요. 이 맥에서는 평소 쓰는 Chrome이 실행 플래그 없이 127.0.0.1:9222에 원격 디버깅을 열어 두고 있었어요(`lsof`로 확인). 에이전트가 `--help`의 예제대로 `dev-browser --connect`를 치면 그 Chrome, 즉 제 계정에 로그인된 브라우저에 붙었을 거예요(코드 기준, 시도하지 않음).

그래서 실행 파일을 직접 부르지 않고 작은 셸 래퍼를 거치게 했어요. HOME과 상태 폴더를 작업 폴더로 돌리고, 늘 `--headless`를 붙이고, 붙기·창 띄우기·홈 폴더에 쓰는 명령은 막았어요. 브라우저는 평소 Chrome과 떨어뜨리려고 Playwright 캐시에 이미 있던 Chrome for Testing 153을 쓰게 했어요. 상태 폴더의 설정 파일에도 `"headless": true`를 넣었어요.

```
for a in "$@"; do
  case "$a" in
    -c|--connect|--connect=*|--headed|chrome|install|install-skill|mcp|migrate-from-doobie)
      echo "dev-browser (bench wrapper): '$a' is disabled here. …" >&2; exit 2;;
  esac
done
export HOME="$W/home"
export DEV_BROWSER_HOME="$W/home/.dev-browser/v1"
export DEV_BROWSER_CHROME="…/ms-playwright/chromium-1243/…/Google Chrome for Testing"
export DEV_BROWSER_SKIP_DOWNLOAD=1
exec "$W/tool/node_modules/dev-browser/bin/dev-browser-bin" --headless "$@"
```

### 기본 기능 써 보기

QA 앱(포트 5231)에 대고 첫 호출과 이어지는 호출 시간을 쟀어요.

*실행 결과*

```
$ time dev-browser -e "1+1"   (cold)
2
real 0.92

$ time dev-browser (cold browser) getPage + goto + title
주문 관리
real 0.14

$ time dev-browser (warm) getPage + title
주문 관리
real 0.01
```

첫 호출 0.92초 동안 데몬과 headless Chrome이 떴고(데몬 로그 `launched default (headless) in 494ms`), 그다음부터는 탭을 이어 쓰니 10ms 단위였어요. 인터랙티브 스냅숏은 이렇게 나와요.

*실행 결과*

```
- main [ref=e3]:
  - heading "주문 조회" [level=1] [ref=e4]
  - region "검색 조건" [ref=e5]:
    - textbox "고객명" [ref=e8]:
      - /placeholder: 이름으로 찾기
    - textbox "주문일 시작" [ref=e11]
    - textbox "주문일 종료" [ref=e14]
  - table [ref=e16]:
    - row [ref=e26]:
      - button "취소" [ref=e33]
    - row [ref=e41]:
      - button "취소" [ref=e48]
…
```

인터랙티브 모드는 셀 글자를 빼고 컨트롤만 남겨서, 이 화면에서는 어느 줄의 "취소"인지 스냅숏만으로 알 수 없어요. 버튼 이름이 모두 "취소"인 접근성 문제가 그대로 드러난 셈이에요. 고객명에 "김"을 넣고 같은 이름(`track: "main"`)으로 다시 찍으면 증분 대신 `(page changed substantially; showing full snapshot)`이 나왔어요. 줄이 6개에서 1개로 바뀌어 변화가 60%를 넘었기 때문이에요. `page.setViewport({ width: 390, height: 844 })` 뒤 `scrollWidth`를 재니 784였고, `page.shot()`은 `[image] …/tmp/smoke-390.jpg (390x844)`를 찍었어요.

`lsof`로 보니 데몬은 TCP 포트를 열지 않고 유닉스 소켓만 썼어요. 대신 Puppeteer가 띄운 Chrome이 127.0.0.1의 임의 포트(이번에는 56777)에 DevTools 포트를 열었어요. 바깥에서는 닿지 않지만 배정 포트 밖이라 적어 둬요. 그리고 `dev-browser status`는 데몬이 없으면 데몬을 새로 띄웠어요. 정리할 때는 `dev-browser stop`을 따로 불러야 해요.

MCP 모드는 빈 상태 폴더에서 `dev-browser mcp --headless`에 initialize와 tools/list만 보내 봤어요.

*실행 결과*

```
initialize -> {'name': 'dev-browser', 'version': '1.0.0'} protocol 2025-06-18
tool dev_browser_run ['browser', 'connect', 'headless', 'script', 'timeout']
tool dev_browser_pages ['browser', 'connect']
tool dev_browser_browsers []
tool dev_browser_stop ['browser']
tool dev_browser_help ['topic']
```

서버를 `--headless`로 띄워도 그건 기본값일 뿐이에요. `dev_browser_run`이 호출마다 `headless`와 `connect`를 받기 때문에, 모델이 `connect: "auto"`를 넘기면 붙기 경로로 가요(코드 기준).

### QA 실험대에 맡기기

실험대는 기간 필터와 취소 확인 모달이 있는 주문 조회 화면(React 19 + Vite)에 문제 5개를 심은 앱이에요. 종료일 당일 주문이 빠지는 비교, 거른 결과 대신 전체 건수를 보여 주는 줄, 거른 뒤 다른 주문을 취소하는 버그, 390px에서 페이지 전체가 가로로 밀리는 표, 취소 확정 뒤 포커스가 `<body>`로 떨어지는 문제예요. 정답은 하위 세션에게 보여 주지 않았고, 요청 문장은 묶음 공통이에요.

"주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요."

스킬은 skills CLI(1.9.1)로 복사본에만 프로젝트 범위로 깔았어요(`.claude/skills/dev-browser/SKILL.md` 한 파일). 에이전트 실행은 실제 Claude Code가 아니라 Agent 도구로 띄운 하위 세션(같은 모델 Claude Opus 5.5)으로 흉내 냈어요. 세션 규칙, 스킬 설명 한 줄("필요하면 SKILL.md를 먼저 읽어라"), 요청 문장을 주고, CLI는 전역 설치 대신 위 래퍼 경로로 쓰라고 알려 줬어요. 세 번 돌렸어요. A와 B는 같은 조건이고, C에는 "소스 파일과 dev 서버의 `/src` 모듈은 읽지 말고 브라우저로만 보라"는 규칙을 더했어요. A는 기준선·playwright-cli 세션과 같은 시각에, B와 C는 서로 같은 시각에 돌았어요.

| 세션 | 찾음(정답 5개 중) | 원인 줄까지 | 오탐 | 시간 | 도구 호출 | 토큰 |
| --- | --- | --- | --- | --- | --- | --- |
| dev-browser A | 5 | 5 | 0 | 204.7초 | 27 | 87,882 |
| dev-browser B | 5 | 5 | 0 | 305.6초 | 37 | 102,836 |
| dev-browser C(브라우저만) | 5 | 0(원인 설명은 맞음) | 0 | 294.9초 | 32 | 101,579 |
| 기준선(스킬 없음, Playwright 스크립트) | 5 | 5 | 0 | 386.6초 | 26 | 103,420 |
| playwright-cli | 5 | 5 | 0 | 401.7초 | 43 | 106,670 |
| agent-browser | 5 | 5 | 0 | 334.2초 | 44 | 112,383 |
| playwright-skill | 5 | 5 | 0 | 429.2초 | 30 | 112,572 |

아래 넷은 각 글의 결과를 옮긴 거예요(모두 1회). 정답별로 보면 이래요.

| 정답 | A | B | C(브라우저만) |
| --- | --- | --- | --- |
| 1 종료일 당일이 빠짐 | `App.jsx:20` `o.date < toDate` | `App.jsx:20` | 찾음, "`<`로 되어 있는 것 같다"(시간대 세 개로 바꿔 보고 시간대 문제가 아니라고 확인) |
| 2 건수가 늘 10건 | `App.jsx:37` `orders.length` | `App.jsx:37` | 찾음, "약 78행"(실제 37행) |
| 3 거른 뒤 다른 주문이 취소됨 | `App.jsx:52` `orders[i].id`, 배송중 주문 취소까지 | `App.jsx:52`, 배송중 주문 취소까지 | 찾음, React 상태를 읽어 원인 설명, "약 127·156행"(실제 43·52행) |
| 4 390px 가로 넘침 | `styles.css:11` `min-width: 760px` | `styles.css:11`, 768px에서도 넘침 | 찾음, 계산된 스타일 `min-width: 760px`(줄 없음) |
| 5 확정 뒤 포커스가 body | 찾음, `App.jsx:51-53, 61-64` | 찾음, `App.jsx:51` | 찾음, "버튼이 없어지면서"(줄 없음) |

*[그림] 세션 A가 남긴 캡처예요. 주문일 시작을 2026-11-10으로 거른 뒤 둘째 줄(ORD-1005)의 '취소'를 눌렀는데 모달에는 ORD-1002가 떠요. 보이는 줄은 7개인데 건수는 '10건'이에요. 포트 5231의 headless Chrome for Testing에서 세션이 page.shot()으로 찍은 그대로예요.*

정답 밖 지적은 A가 8건, B가 9건, C가 10건 남짓이었어요. 구체적인 수치를 댄 것은 제가 dev-browser로 다시 재 봤어요. 금액 칸의 `text-align`은 실제로 `left`였고(`.orders td`가 `.num`보다 우선), 390px에서 모달 바깥 폭은 400px(`innerWidth` 390, `content-box`)였고, 입력칸 테두리 대비는 흰 바탕에서 1.65:1이었어요. 오탐으로 볼 만한 것은 없었어요. 금액 정렬 문제는 dev-browser 세 세션이 모두 찾았고 기준선 답에는 없었어요. 390px 모달 폭과 테두리 대비는 기준선도 찾은 것이에요.

*[그림] 390px 폭에서 표 때문에 페이지가 오른쪽으로 밀린 상태로 '취소'를 누른 화면이에요(세션 A의 캡처). 모달이 왼쪽 끝에 붙고 오른쪽이 잘려요. 정답 목록에는 없던 문제이고, 다시 재 보니 모달 폭 400px, 창 폭 390px이었어요.*

### 에이전트는 어떻게 일했나

세 세션 모두 SKILL.md를 먼저 읽고 `dev-browser --help | head -200`을 한 번 돌렸어요. 이 출력이 19,162자로, 세션 A가 도구에서 받은 글자(41,019자)의 절반 가까이였어요. 스킬이 짧은 대신 안내서를 통째로 읽히는 구조라서 생기는 비용이에요. A는 소스(App.jsx, styles.css)를 먼저 다 읽고 브라우저를 열었고, B는 브라우저로 여러 증상을 재현한 뒤 15번째 호출에서 소스를 읽었어요.

스크립트는 한 번에 여러 확인을 묶었어요. 세션 A가 기간 필터를 본 호출이에요.

```
$DB --headless -t 30 <<'EOF'
const page = await browser.getPage("orders");
const rows = () => page.$$eval("tbody tr", trs => trs.map(tr => tr.cells[0].textContent + "(" + tr.cells[1].textContent + ")").join(", "));
const count = () => page.$eval(".count", el => el.textContent);
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const FROM = ".filters .field:nth-child(2) input", TO = ".filters .field:nth-child(3) input";
await page.fill(FROM, "2026-11-15"); await page.fill(TO, "2026-11-15"); await sleep(150);
console.log("11-15~11-15:", await count(), "|", await rows());
…
console.log((await page.shot({ name: "desk-reversed.png" })).path);
EOF
```

*실행 결과*

```
11-15~11-15: 10건 |
11-10~11-21: 10건 | ORD-1004(2026-11-12), ORD-1005(2026-11-15), ORD-1006(2026-11-18)
~11-30: 10건 | ORD-1001(2026-11-03), … ORD-1008(2026-11-24), ORD-1009(2026-11-27)
reversed 11-20~11-10: 10건 |  [{"v":"2026-11-20","min":"","max":"2026-11-10","valid":false,"msg":"값은 2026. 11. 10. 이전이어야 합니다."}, …]
[image] ~/Desktop/Dev/OSS/work/dev-browser/home/.dev-browser/v1/tmp/desk-reversed.png (1280x800)
```

호출 하나로 같은 날짜 범위, 넓은 범위, 종료일만 준 경우, 뒤집힌 범위를 모두 확인하고 캡처까지 남겼어요. 명령형 CLI라면 여러 번 오갔을 일이에요. 도구 호출이 27·37회로 playwright-cli(43회)·agent-browser(44회)보다 적었던 데는 이런 묶음이 한몫했을 거예요(추정).

반면 `--help`가 권하는 ref·증분 스냅숏 흐름은 거의 쓰지 않았어요. 세 세션의 `ref/eN` 사용은 0번, `snapshot()`은 2~3번이었고, `page.shot()`이 11~18번, `$$eval`·`evaluate`가 수십 번이었어요. 소스를 알거나 DOM을 바로 읽을 수 있으니 CSS 셀렉터와 평가식이 더 빨랐던 거예요. 캡처는 A가 8장, B가 10장, C가 7장을 열어 봤어요. headless는 A만 14번 모두 스스로 `--headless`를 붙였고, B와 C는 한 번도 붙이지 않았어요. 래퍼와 설정 파일이 없었다면 B·C는 화면에 Chrome 창을 띄웠을 거예요.

세 세션 모두 프로젝트 폴더에 파일을 남기지 않았어요. 기준선 세션은 `qa-run/run.mjs` 스크립트를 쓰고 axe-core를 `--no-save`로 넣었는데, dev-browser 쪽은 스크립트가 모두 heredoc이라 흔적이 상태 폴더의 캡처뿐이었어요.

소스를 막은 C는 React 개발 모드가 DOM 요소에 붙여 두는 fiber(`__reactFiber…`, `_debugStack`, `memoizedState`)를 읽었어요. App 상태를 보고 "한유나 줄을 눌러도 선택값이 `ORD-1001`로 저장된다"며 원인을 정확히 짚었지만, 줄 번호는 Vite가 변환한 모듈 기준이라 실제와 달랐어요. 세션도 "몇 줄 다를 수 있다"고 밝혔어요. 브라우저만으로도 증상과 원인 설명까지는 충분했고, 원인 줄은 소스를 봐야 나왔어요.

### 같은 묶음의 브라우저 스킬과 견주면

이 실험대에서는 스킬 없는 기준선을 포함해 다섯 쪽이 모두 5/5, 오탐 0이었어요. 그러니 차이는 비용과 일하는 모양에서 봐야 해요. dev-browser A는 표에서 가장 빠르고 쌌지만, 같은 조건의 B는 기준선과 비슷했어요. A와 B 사이의 차이(약 100초, 15,000토큰)가 도구 사이 차이만큼 커서, 이 숫자로 "dev-browser가 더 싸다"고 말하기는 어려워요. 세션들이 서로 겹쳐 돌아 시간이 흔들렸을 수도 있어요.

일하는 모양은 확실히 달랐어요. playwright-cli 세션은 한 동작씩 CLI 명령을 대략 130번 돌렸고, agent-browser 세션은 안내서대로 재현 영상과 스크린숏을 모았고, playwright-skill 세션은 재현 스크립트 8개를 프로젝트에 남겼어요. dev-browser 세션은 이름 붙인 탭 하나를 이어 쓰며 짧은 스크립트로 여러 확인을 한 번에 했고, 프로젝트에는 아무것도 남기지 않았어요. 테스트 코드나 재현 스크립트를 산출물로 원하면 앞의 둘이, 확인만 빨리 하고 싶으면 dev-browser가 결이 맞아요.

## 써 보니

### 좋았던 점

- 한 호출에 여러 단계를 묶을 수 있어 도구 호출이 적었어요. 기간 조건 네 가지를 스크립트 하나로 확인하는 식이에요.
- Puppeteer API를 그대로 쓰니 `setViewport({ isMobile: true })`, `keyboard.press("Tab")`, `getComputedStyle` 같은 확인을 새로 배울 것 없이 했어요. 세 세션 모두 키보드로 포커스 흐름을 따라가 정답 5를 찾았어요.
- 프로젝트를 더럽히지 않았어요. Playwright 설치도 스크립트 파일도 필요 없었어요.
- 설치는 체크섬을 확인하는 실행 파일 하나이고, 텔레메트리가 없어요. 데몬이 떠 있으면 호출 하나가 10ms 단위예요.

### 아쉬웠던 점

- 스킬 자체는 거의 비어 있어요. 실제 안내는 `--help`를 읽혀야 하고, 그 출력이 세션 도구 출력의 절반 가까이를 차지했어요.
- 기본이 headed라서 지시가 없으면 창이 떠요. 스킬 예제에는 `--headless`가 없고, 세 세션 중 둘은 붙이지 않았어요.
- 대표 기능인 ref·증분 스냅숏을 에이전트가 이번 과제에서는 거의 쓰지 않았어요. 장점으로 내세운 흐름과 실제 쓰임이 달랐어요.
- 상태가 홈 폴더(`~/.dev-browser/v1`)에 쌓여요. headed·headless·`-b NAME`마다 프로필이 따로 생기고(이번에 하나 35MB), 스크린샷은 지워지지 않아요.
- Chrome의 DevTools 포트가 127.0.0.1의 임의 포트로 열리고, `dev-browser status`가 데몬을 새로 띄워요.

> **주의: 내 Chrome에 붙는 길이 여러 개예요**
>
> `--connect`를 값 없이 쓰면 127.0.0.1의 9222~9229와 기억해 둔 포트를 찔러 처음 응답하는 Chrome에 붙어요. Chrome 자체 설정으로 원격 디버깅을 켜 둔 평소 브라우저도 여기에 걸려요. MCP 모드는 서버를 `--headless`로 띄워도 호출마다 `connect`를 받아요. README는 권한 확인을 줄이려면 `Bash(dev-browser *)`를 허용 목록에 넣으라고 하면서도 `node:vm`은 보안 경계가 아니라고 적어요. 스크립트에는 `fetch`도 있어요. 허용해 두면 에이전트가 묻지 않고 임의 스크립트를 돌리고, 붙은 브라우저에서는 로그인된 상태로 움직일 수 있다는 뜻이에요. `dev-browser install-skill`을 플래그 없이 치면 `~/.claude`, `~/.codex`, `~/.agents` 세 곳에 묻지 않고 써요. 쓴다면 headless 기본값(설정 파일 `"headless": true`)과 붙기 금지를 먼저 정해 두세요.

## 어디에 써먹을 수 있을까

### dev 서버 화면 QA 보조(해 봄)

이번처럼 요청 한 문장으로 재현 단계와 원인 줄이 달린 문제 목록을 받을 수 있어요. 결과는 스킬 없이 Playwright를 쥐여 준 경우와 같았으니, 이미 Playwright가 있는 프로젝트라면 굳이 바꿀 이유는 약해요. 프로젝트에 브라우저 의존성을 넣고 싶지 않을 때 쓸 만해요.

### 반응형 수치를 바로 재기(해 봄)

`setViewport`와 `scrollWidth`, `getBoundingClientRect`를 한 스크립트에 넣으면 390px 넘침이나 모달 폭을 숫자로 바로 확인해요. 저도 세션이 낸 지적을 이 방식으로 다시 쟀어요.

### as-is/to-be 화면 비교(아이디어)

이름 붙인 탭 두 개("asis", "tobe")에 같은 단계 스크립트를 보내 DOM 요약과 캡처를 나란히 남기는 식이에요. 탭이 명령 사이에 남아 있어 단계마다 멈춰 보기 좋아요. 로그인이 필요하면 `-b NAME` 전용 프로필을 쓰고, 평소 브라우저에 붙는 `--connect`는 피하는 게 좋겠어요.

### 셸이 없는 클라이언트에서 MCP로(아이디어)

`dev-browser mcp --headless`로 같은 데몬을 MCP 도구 5개로 붙일 수 있어요. 도구 정의는 스크립트 한 덩어리를 받는 `dev_browser_run`이 중심이라 도구 수가 적어요. 다만 호출마다 `connect`를 넘길 수 있다는 점은 위에 적은 대로예요.

## 마치며

공통 QA 실험대에서 dev-browser는 기준선, 다른 브라우저 스킬과 같은 5/5·오탐 0을 냈어요. 한 번은 가장 짧고 싸게, 한 번은 기준선 비슷하게 끝났어요. "브라우저를 쥐여 주면 더 많이 찾는다"는 이번 실험대에서 확인되지 않았어요. 눈에 띈 건 일하는 모양이에요. 짧은 스크립트 한 덩어리로 여러 확인을 묶고, 프로젝트에는 흔적을 남기지 않아요. 써 본다면 전역 설치 대신 작업 폴더에 깔고, headless 기본값과 상태 폴더를 먼저 정하고, `--connect`는 쓸 일이 있을 때만 여세요.

```
npm install dev-browser@1.0.0      # 작업 폴더에. postinstall이 GitHub Releases에서 실행 파일을 받아요
mkdir -p state/v1 && echo '{"headless": true}' > state/v1/config.json
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser --headless \
  -e 'const p = await browser.getPage("main"); await p.goto("http://127.0.0.1:5173/"); await p.snapshot({ interactive: true })'
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser stop
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Chrome for Testing 153.0.8010.12(Playwright 캐시의 chromium-1243) |
| 설치·첫 실행까지 | npm 설치 9.67초(실행 파일 65,311,970바이트 내려받기 포함), 첫 호출 0.92초 |
| 라이선스 · 스타 | MIT · ★ 6,764 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/dev-browser` (1.4MB, v1.0.0, 커밋 520ba5c) |
| 작업 폴더 | `work/dev-browser` 314MB: tool 62MB, 상태 폴더 세 개 45·40·40MB(프로필 포함), 앱 복사본 세 개 126MB |
| 하위 세션 | 3회(A·B 같은 조건, C 브라우저만). Agent 도구 general-purpose, Claude Opus 5.5. 실제 Claude Code 런타임이 아니라 흉내예요 |
| 폴더 밖에 남은 것 | 없음. Chrome for Testing은 이미 있던 `~/Library/Caches/ms-playwright/chromium-1243`을 읽기만 했고, `~/.dev-browser`, `~/.claude/skills`는 생기지 않았어요 |

```
# 확인
gh api repos/SawyerHood/dev-browser                       # ★, 라이선스, 최근 push
npm pack dev-browser@1.0.0 && tar tzvf …                  # 8 files, 레포와 비교
gh api repos/SawyerHood/dev-browser/releases/tags/v1.0.0  # 자산 크기, SHA256SUMS
# 설치(작업 폴더, 가짜 HOME)
npm install --foreground-scripts dev-browser@1.0.0
dev-browser-bin chrome --list                             # system /Applications/Google Chrome.app
# 기본 기능(래퍼, 포트 5231)
dev-browser -e '1+1'; dev-browser <<'EOF' … snapshot({ interactive: true, track: "main" }) … EOF
dev-browser status; lsof -nP -iTCP -sTCP:LISTEN; dev-browser stop
dev-browser-bin mcp --headless   # initialize, tools/list (빈 상태 폴더)
# QA 실험대
cp -R _skills-bench/qa-bench/app work/dev-browser/arms/{a,b,c}
npx -y skills@1.9.1 add SawyerHood/dev-browser --agent claude-code --skill dev-browser -y   # 가짜 HOME, 텔레메트리 끔
npx vite --port 5231|5232|5233 --host 127.0.0.1
Agent 하위 세션 A(5231), B(5232), C(5233, 브라우저만)
dev-browser … # 정답 밖 지적 다시 재기(금액 정렬, 390px 모달 폭, 테두리 대비)
```
