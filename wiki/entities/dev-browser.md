---
name: dev-browser
description: Sawyer Hood의 에이전트용 브라우저 CLI(`dev-browser`, npm)와 그 사용법 스킬(`skills/dev-browser/SKILL.md`). 에이전트가 짧은 Puppeteer 스크립트(`dev-browser <<'EOF' … EOF`)를 데몬에 보내 이름 붙인 탭을 이어 쓰는 방식, 공통 QA 실험대 3회 결과(5/5·오탐 0)와 기준선·다른 브라우저 스킬 비교, 기본 headed·`--connect` 자동 탐색(9222~9229)·MCP 호출별 connect 같은 내 브라우저에 붙는 경로를 볼 때 읽는다.
aliases: ["dev-browser", "SawyerHood/dev-browser", "Dev Browser", "데브 브라우저", "dev-browser skill", "dev-browser CLI", "dev-browser mcp", "dev_browser_run", "doobie", "Do Browser", "browser-skill", "dev-browser --connect", "dev-browser chrome", "dev-browser install-skill", "~/.dev-browser/v1", "DEV_BROWSER_HOME", "DEV_BROWSER_CHROME", "DEV_BROWSER_SKIP_DOWNLOAD", "page.snapshot", "page.shot", "ref/e12"]
metadata:
  type: agent-skill
  repo: SawyerHood/dev-browser
  homepage: https://github.com/SawyerHood/dev-browser
  license: MIT
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, 접근성, 에이전트 보안]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-dev-browser, 2026-12-04-playwright-cli, 2026-12-04-agent-browser, 2026-12-04-playwright-skill, 2026-12-16-skydive]
  goals: [fe-qa]
  use_when: "에이전트에게 dev 서버 화면을 여러 단계에 걸쳐 브라우저로 확인시키되 프로젝트에 Playwright·스크립트 파일을 남기고 싶지 않을 때. 공통 QA 실험대에서 같은 요청 2회 모두 심은 문제 5개를 원인 줄까지 찾고 오탐 0이었고, 짧은 스크립트 한 번에 여러 확인을 묶어 도구 호출이 27·37회였다. 소스를 막아도 브라우저만으로 5개 증상을 찾았다(원인 줄은 못 냄)."
  avoid_when: "QA 품질을 올리려는 목적만일 때(스킬 없는 기준선도 5/5·오탐 0). 재현 스크립트나 테스트 코드를 산출물로 남겨야 할 때(파일을 남기지 않음, playwright-skill·playwright-cli 쪽). headless·연결 방식을 정해 두지 못한 환경(기본이 headed라 지시 없으면 창이 뜨고, `--connect` 값 없이 쓰면 9222~9229에서 원격 디버깅이 열린 평소 Chrome에 붙음). `Bash(dev-browser *)`를 허용 목록에 넣어야만 쓸 수 있는 환경(`node:vm`은 보안 경계가 아님)."
  install_risk: medium
  cost: "npm 프로젝트 설치 9.67초·62MB(실행 파일 65,311,970B 내려받기), 첫 호출 0.92초·이후 0.01~0.14초, headless 프로필 35MB, QA 같은 조건 2회 204.7초·87,882토큰·27회 / 305.6초·102,836토큰·37회(기준선 386.6초·103,420토큰·26회), 브라우저만 1회 294.9초·101,579토큰·32회"
  evidence: repeated
---

## Current picture

- dev-browser는 코딩 에이전트가 짧은 JavaScript(Puppeteer) 스크립트로 Chrome을 조작하게 하는 CLI와 그 사용법 스킬이다. v1.0.0, 커밋 520ba5c(2026-11-03), MIT, 별 6,764개(2026-12-04), 클론 1.4MB. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 스킬은 `skills/dev-browser/SKILL.md` 하나(1,820바이트)이고 설치법과 "Run `dev-browser --help` … before non-trivial work."가 핵심이다. 실제 안내서는 `docs/help.md`(29,840바이트)로 실행 파일에 묻혀 나온다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 본체는 Bun으로 컴파일한 실행 파일(darwin-arm64 65,311,970바이트) 하나에 데몬과 Puppeteer가 들어 있다. 데몬은 `~/.dev-browser/v1/daemon.sock` 유닉스 소켓으로 스크립트를 받아 새 `node:vm` 컨텍스트에서 실제 Puppeteer `Page`와 함께 돌리고, 이름 붙인 탭(`browser.getPage("main")`)이 명령 사이에 남는다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 1.0은 같은 저자의 doobie(Puppeteer·Bun) 구현으로 통째로 바뀌었다. 옛 플러그인 시절(`archive/browser-skill-v1.0.0`)의 Chrome 확장 프로그램 모드와 0.2의 QuickJS 샌드박스는 없어졌고, 대신 CDP로 붙는 `--connect`와 `dev-browser chrome`이 생겼다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 공통 QA 실험대(흉내 하위 세션 3회): 같은 요청 A·B는 심은 문제 5/5를 원인 줄까지·오탐 0(204.7초·87,882토큰·27회, 305.6초·102,836토큰·37회), 소스를 막은 C는 5/5를 찾았으나 원인 줄은 0(294.9초·101,579토큰·32회). 스킬 없는 기준선도 5/5·오탐 0(386.6초·103,420토큰·26회). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 에이전트는 `--help`가 권하는 ref·증분 스냅숏을 거의 쓰지 않았다(`ref/eN` 0회, `snapshot()` 2~3회). CSS 셀렉터와 `$$eval`·`evaluate`, `page.shot()`(11~18회)으로 일했고 프로젝트에 파일을 남기지 않았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 가장 중요한 주의점: 기본이 headed라 지시가 없으면 창이 뜨고(B·C 세션은 `--headless`를 한 번도 붙이지 않음), `--connect`를 값 없이 쓰면 127.0.0.1의 9222~9229와 기억된 포트에서 처음 응답하는 Chrome에 붙는다. 테스트한 맥에서는 평소 Chrome이 9222를 열어 두고 있어 래퍼로 막았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, QA bench, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) fe-qa에 쓸 수 있지만 찾는 능력이 늘지는 않았다: 같은 요청 2회 모두 심은 5개를 원인 줄까지 찾고 오탐 0이었는데, 스킬 없는 기준선과 [[playwright-cli]]·[[agent-browser]]·[[playwright-skill]] 세션도 모두 5/5·오탐 0이었다(각 1회). [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) 비용은 실험대에서 가장 낮은 값과 기준선 비슷한 값이 함께 나왔다: A 204.7초·87,882토큰, B 305.6초·102,836토큰 대 기준선 386.6초·103,420토큰. 같은 조건 A·B 차이(약 100초·15,000토큰)가 도구 사이 차이만큼 커서 "더 싸다"는 결론은 내리지 않는다(세션들이 겹쳐 돌았음). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- (판정) 강점은 일하는 모양이다: 한 호출에 여러 확인(기간 조건 네 가지 + 캡처)을 묶어 도구 호출이 27·37회로 [[playwright-cli]](43회)·[[agent-browser]](44회)보다 적었고, 프로젝트에 스크립트·의존성을 남기지 않았다. 재현 스크립트·테스트 코드가 산출물이어야 하면 [[playwright-skill]]·[[playwright-cli]]가 맞다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- (판정) 브라우저만으로도 증상은 다 찾는다: 소스를 막은 세션이 React fiber(`__reactFiber…`, `memoizedState`)로 상태를 읽어 `orders[i].id` 버그의 원리를 맞혔지만 줄 번호는 Vite 변환 모듈 기준이라 틀렸다(127·156·78행 대 실제 43·52·37행). 원인 줄까지 원하면 소스 접근을 허용한다(1회). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- (판정) 쓰기 전에 두 가지를 정해야 한다: 상태 폴더 설정 `"headless": true`(또는 늘 `--headless`)와 `--connect` 금지. 스킬 예제에는 `--headless`가 없고 하위 세션 셋 중 둘은 붙이지 않았다. 평소 Chrome에서 원격 디버깅을 켜 두었다면 `--connect`(값 없음)가 그 브라우저에 붙는다(코드 기준, 시도 안 함). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리가 없고 프로젝트 설치로 끝나지만, README·스킬이 `npm install -g`를 안내하고 postinstall이 GitHub Releases에서 실행 파일을 받으며(SHA256 확인, 전역 설치면 전역 bin 링크 교체), `install-skill`은 플래그 없이 `~/.claude`·`~/.codex`·`~/.agents`에 묻지 않고 쓴다. `--connect` 자동 탐색, MCP 호출별 `connect`, `Bash(dev-browser *)` 허용 권장(`node:vm`은 보안 경계 아님, 스크립트에 `fetch` 있음)은 끄거나 피할 수 있다. 주의점 번호: [[cautions]] 26번(`--connect`로 로그인된 Chrome에 붙기, high), [[cautions-medium-2]] 163번(허용 목록 안내), 164번(`install-skill`·전역 설치), [[cautions-low-2]] 392번(headed 기본), 393번(상태 폴더·DevTools 포트). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## What it is

- npm 패키지 `dev-browser` 1.0.0은 파일 8개(shim `bin/dev-browser.cjs`, `scripts/postinstall.cjs`, `scripts/download-binary.cjs`, README, LICENSE, package.json, `docs/help.md`, `skills/dev-browser/SKILL.md`)이고 레포 파일과 같았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 소스는 TypeScript 8,274줄(`src/`)과 테스트 파일 32개. 릴리스 때 `bun build --compile`로 맥·리눅스용 실행 파일을 만들어 GitHub Releases에 올리고 npm에는 `--provenance`로 올린다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 도우미: `page.snapshot({ interactive: true })`(ARIA YAML, `[ref=eN]`), `page.click("ref/eN")`, `page.snapshot({ track: "main" })`(줄 단위 차이), `page.shot()`(JPEG를 `~/.dev-browser/v1/tmp/`에 저장하고 경로 출력), `page.waitForLoad()`(네트워크 300ms·DOM 200ms 조용, 최대 3초), `page.fill()`(React 입력·date 값 직접). 스크립트 전역에 `fetch`도 있다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `--help`가 권하는 흐름: 보기 → ref로 행동 → 가장 싼 확인(url·title < 증분 스냅숏 < 인터랙티브 스냅숏 < 전체 스냅숏 < 스크린샷). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 브라우저 잡기 네 가지: 띄우기(기본 headed, `--headless`면 1280×720, 전용 프로필 `browsers/<이름>/profile[-headless]`), `--connect [URL]`(값 없으면 기억된 포트 + 127.0.0.1:9222~9229), `dev-browser chrome --profile NAME`(설치된 Chrome을 전용 프로필·디버깅 포트로 띄우고 포트를 기억), `dev-browser mcp`(stdio MCP). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- Chrome 찾는 순서: `DEV_BROWSER_CHROME` > 설정 `chrome` > `dev-browser install`의 Chrome for Testing(약 150MB, 문서 기준) > 시스템 Chrome·Chromium·Edge·Brave > Playwright 캐시 Chromium. 테스트한 맥의 기본 선택은 `/Applications/Google Chrome.app`이었다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 옛 버전: 처음에는 Claude Code 플러그인이었고 Chrome 확장 프로그램으로 내 Chrome의 로그인된 탭을 조작하는 모드가 있었다(`archive/browser-skill-v1.0.0` 태그). 0.2까지의 QuickJS 샌드박스와 좌표 클릭 도구 `page.cua`는 1.0에서 빠졌다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## How to run

- 설치(작업 폴더, 가짜 HOME): `npm install --foreground-scripts dev-browser@1.0.0` → postinstall이 `https://github.com/SawyerHood/dev-browser/releases/download/v1.0.0`에서 `dev-browser-darwin-arm64`를 받음, 9.67초, node_modules 62MB. SHA-256 `24ba8a88…`이 릴리스 `SHA256SUMS`와 같았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 스킬은 `npx -y skills@1.9.1 add SawyerHood/dev-browser --agent claude-code --skill dev-browser -y`(가짜 HOME, `DISABLE_TELEMETRY=1`)로 예제 프로젝트 `.claude/skills/dev-browser/SKILL.md` 한 파일만 깔았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 래퍼: `HOME`·`DEV_BROWSER_HOME`을 작업 폴더로, `DEV_BROWSER_CHROME`을 Playwright 캐시의 Chrome for Testing 153으로, `DEV_BROWSER_SKIP_DOWNLOAD=1`, 늘 `--headless`, `-c|--connect|--headed|chrome|install|install-skill|mcp|migrate-from-doobie`는 막음. 상태 폴더 `config.json`에 `"headless": true`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 최소 실행(동작 확인): `DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser --headless -e 'const p = await browser.getPage("main"); await p.goto(…); await p.snapshot({ interactive: true })'` 뒤 `… dev-browser stop`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Observed results

- 시간: `dev-browser -e '1+1'` 첫 호출 0.92초(데몬 로그 `launched default (headless) in 494ms`), 이어서 getPage+goto+title 0.14초, 데몬이 떠 있으면 0.01초. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 인터랙티브 스냅숏은 셀 글자를 빼고 컨트롤만 남겨 예제 화면에서 `row` 아래 `button "취소"`만 보였다(어느 주문 줄인지 알 수 없음). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `track: "main"`으로 필터 전후를 찍으니 줄 6개 → 1개 변화에 증분 대신 `(page changed substantially; showing full snapshot)`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `page.setViewport({ width: 390, height: 844 })` 뒤 `scrollWidth` 784, `page.shot()`은 `[image] …/tmp/smoke-390.jpg (390x844)`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- MCP: `dev-browser mcp --headless`가 initialize에 `{'name': 'dev-browser', 'version': '1.0.0'}`, 도구 5개 `dev_browser_run`(browser, connect, headless, script, timeout), `dev_browser_pages`, `dev_browser_browsers`, `dev_browser_stop`, `dev_browser_help`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## QA bench

- 조건: `work/_skills-bench/qa-bench/app` 복사본(포트 5231~5233), 공통 요청 문장, Agent 도구 하위 세션(Claude Opus 5.5, 실제 Claude Code 런타임이 아닌 흉내), 스킬 설명 한 줄 + "SKILL.md를 먼저 읽어라", CLI는 래퍼 경로. C에는 "소스 파일과 dev 서버 `/src` 모듈은 읽지 말 것" 추가. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- A: 204.7초, 도구 27회(Bash 18, Read 9), 87,882토큰, 5/5 원인 줄까지(`App.jsx:20`, `:37`, `:52`, `styles.css:11`, 포커스 `App.jsx:51-53, 61-64`), 정답 밖 8건, 오탐 0. 소스를 먼저 읽고 브라우저를 열었다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- B: 305.6초, 도구 37회(Bash 26, Read 11), 102,836토큰, 5/5 원인 줄까지, 768px에서도 넘침, 정답 밖 9건, 오탐 0. 브라우저로 재현한 뒤 15번째 호출에서 소스를 읽었다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- C(브라우저만): 294.9초, 도구 32회(Bash 24, Read 8), 101,579토큰, 5/5 찾음, 원인 줄 0(설명은 맞음), 시간대 세 개로 바꿔 종료일 문제가 시간대 탓이 아님을 확인. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 정답 밖 지적 중 수치가 있는 것은 다시 쟀다: 금액 칸 `text-align` `left`(`.orders td`가 `.num`보다 우선, 세 세션 모두 지적, 기준선 답에는 없음), 390px 모달 바깥 폭 400px(`innerWidth` 390, `content-box`, `max-width: calc(100% - 38px)`), 입력칸 테두리 대비 1.65:1(흰 바탕)·1.52:1(`#f5f6f8`). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `dev-browser --help | head -200` 출력 19,162자(C 19,939자)가 세션 A 도구 출력 글자 41,019자의 절반 가까이였다. B 46,589자, C 48,123자. 연 캡처 A 8장, B 10장, C 7장. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `--headless`: A는 스크립트 14번 모두 스스로 붙였고 B·C는 한 번도 붙이지 않았다(래퍼·설정 파일이 headless를 강제). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 세 세션 모두 `--connect`를 쓰지 않았고, 프로젝트 폴더에 파일을 만들지 않았다(스크립트는 heredoc, 캡처는 상태 폴더 `tmp/`). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Security and privacy

- 밖으로 나가는 요청은 실행 파일 다운로드(GitHub Releases, `DEV_BROWSER_SKIP_DOWNLOAD=1`로 끔)뿐이고 텔레메트리·분석 코드는 소스에서 찾지 못했다. `dev-browser install`은 Chrome for Testing(약 150MB)을 받는다(문서 기준). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `--connect`(값 없음)는 `dev-browser chrome`이 기억해 둔 포트와 127.0.0.1:9222~9229를 차례로 찔러 응답한 Chrome에 붙는다. 테스트한 맥에서는 평소 Chrome이 실행 플래그 없이 127.0.0.1:9222에서 듣고 있었다(`lsof`). 붙으면 로그인된 프로필을 에이전트 스크립트가 다룬다(코드 기준, 시도 안 함). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- MCP 서버의 `--headless`·`--connect`는 기본값일 뿐이고 `dev_browser_run`이 호출마다 `headless`·`connect`를 받는다(코드 기준). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- README는 `Bash(dev-browser *)`를 `.claude/settings.json` 또는 `~/.claude/settings.json` 허용 목록에 넣는 법을 안내하면서 "`node:vm` gives each script fresh globals, but it is not a security sandbox"라고 적는다. 스크립트 전역에 `fetch`가 있다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `dev-browser install-skill`은 플래그가 없으면 `~/.claude/skills`, `~/.codex/skills`, `~/.agents/skills` 세 곳에 SKILL.md를 묻지 않고 쓴다(코드 기준, 실행 안 함). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 띄우는 프로필마다 Chrome 환경설정을 고쳐 비밀번호 저장·유출 경고·자동 완성을 끈다(자동화 입력을 가로채는 팝업 방지). 상태(소켓·로그·프로필·스크린샷·탭 목록)는 `~/.dev-browser/v1/`에 쌓인다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- Puppeteer가 띄운 Chrome은 127.0.0.1의 임의 포트(관찰 56777)에 DevTools 포트를 연다. 데몬은 TCP 포트를 열지 않고 유닉스 소켓만 쓴다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Limits and gotchas

- 기본 headed. 스킬 예제에 `--headless`가 없다. headed·headless·`-b NAME`마다 프로필이 따로 생긴다(headless 프로필 하나 35MB). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- `dev-browser status`는 데몬이 없으면 데몬을 새로 띄운다. 정리는 `dev-browser stop`. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 스크린샷(`tmp/shot-*.jpg` 등)은 자동으로 지워지지 않는다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Use cases

- dev 서버 화면 QA 보조: 요청 한 문장으로 재현 단계·원인 줄이 달린 문제 목록(해 봄, 기준선과 같은 결과). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 반응형 수치 재기: `setViewport` + `scrollWidth`/`getBoundingClientRect` 한 스크립트로 넘침·모달 폭 확인(해 봄). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- (아이디어) as-is/to-be 화면 비교: 이름 붙인 탭 두 개에 같은 단계 스크립트를 보내 DOM 요약·캡처를 나란히. 로그인은 `-b NAME` 전용 프로필로, `--connect`는 피함. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- (아이디어) 셸 없는 클라이언트에 `dev-browser mcp --headless`로 붙이기(도구 5개, 호출별 `connect` 주의). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## Related

- [[playwright-cli]]: 한 동작씩 명령, 명령마다 Playwright 코드 출력. 같은 실험대 5/5, 401.7초·106,670토큰·43회. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- [[agent-browser]]: 셸 CLI + dogfood 안내서, 재현 영상·스크린숏 수집. 같은 실험대 5/5, 334.2초·112,383토큰·44회. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[playwright-skill]]: Playwright 스크립트 파일을 짜서 남김. 같은 실험대 5/5, 429.2초·112,572토큰·30회. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 같은 묶음·관련 노드: [[gstack]](`browse`), [[chrome-devtools-mcp]], [[puppeteer]], [[agent-skills]], [[claude-code]], [[mcp]]. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- [[skydive]] — 화면 영상 기반 컴퓨터 사용(ChatGPT 맥 앱)과 DOM·접근성 트리 기반 브라우저 자동화를 견준 표에 dev-browser가 들어갔다. 웹 안의 반복 QA는 브라우저 자동화 쪽이 맞다(문서 기준). [source: 2026-12-16-skydive | as-of: 2026-12-16]
