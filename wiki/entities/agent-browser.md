---
name: agent-browser
description: Vercel Labs의 에이전트용 브라우저 자동화 CLI(Rust, npm agent-browser 0.45.0). 세션별 데몬이 Chrome을 CDP로 다루고 화면을 @eN ref가 붙은 접근성 트리 텍스트로 준다. skills.sh 스텁 1개 + CLI가 내주는 안내서 10개(core, dogfood, electron, slack 등). 공통 QA 실험대에서 dogfood로 문제 5/5를 찾은 결과, postinstall·첫 실행의 bin 재링크, 평문 상태 파일·보관함 키 위치, 늘 켜진 로컬 스트림 포트, CVE 확인 요청을 볼 때 읽는다.
aliases: ["agent-browser", "vercel-labs/agent-browser", "에이전트 브라우저", "agent-browser CLI", "@agent-browser/cli-darwin-arm64", "dogfood", "agent-browser dogfood", "agent-browser core", "agent-browser electron", "agent-browser skills get", "agent-browser mcp", "agent-browser.dev"]
metadata:
  type: tool
  repo: vercel-labs/agent-browser
  homepage: https://agent-browser.dev
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, 접근성, 에이전트 보안]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-agent-browser, 2026-12-04-nextjs-skills, 2026-12-04-playwright-cli, 2026-12-16-skydive]
  goals: [fe-qa, dev-workflow]
  use_when: "에이전트가 로컬 dev 서버 화면을 headless Chrome으로 직접 열어 재현·확인하고, 재현 영상·스크린숏·axe 결과가 달린 QA 보고를 내게 하고 싶을 때. 공통 QA 실험대에서 스텁만 주고 dogfood 안내서로 심은 문제 5개를 모두 원인 줄까지 찾았고 오탐이 없었다(1회)."
  avoid_when: "앱 소스를 보지 않는 순수 블랙박스 QA 결과가 필요할 때(원인 코드 위치를 함께 요청하면 소스부터 읽었다), 로그인 쿠키를 평문 상태 파일로 남기면 안 되는 환경, 여럿이 쓰는 머신·CI에서 스트림 포트를 내리지 못할 때, 전역 설치(npm i -g)만 허용되는 상황에서 버전 고정이 필요할 때."
  install_risk: medium
  cost: "npm 설치 964ms·20MB, 스텁 3,306B(+CLI로 core 18,292B·dogfood 10,845B), 첫 open 5.2초·snapshot 0.015초. QA 과제 334.2초·도구 44회·112,383토큰(1회)"
  evidence: one-run
---

## Current picture

- Vercel Labs의 에이전트용 브라우저 CLI다. Rust 바이너리 하나와 세션별 데몬이 Chrome을 CDP로 다루고, `snapshot -i`가 화면을 `@eN` ref가 붙은 접근성 트리 텍스트로 준다. npm 0.45.0, Apache-2.0, 별 55,373. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 스킬은 두 층이다: skills CLI·플러그인으로 설치되는 것은 3,306B 스텁 하나이고, `core`·`dogfood`·`electron` 등 안내서 10개는 CLI가 `agent-browser skills get <name>`으로 설치 버전에 맞춰 내준다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 직접 써 봤다: 작업 폴더에 `--ignore-scripts`로 깔고 가짜 HOME 래퍼로 open·snapshot·click·viewport·annotate 스크린숏·상태 저장·`--restore`·`auth save`·MCP `tools/list`를 돌렸다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 공통 QA 실험대(심은 문제 5개)에 스텁 설명만 준 하위 세션은 스스로 `skills get dogfood`를 불러 5개를 모두 재현하고 원인 줄까지 적었다. 정답 밖 지적 5건도 실제 문제였고 오탐 0. 334.2초, 도구 44회, 112,383토큰(1회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 그 세션은 dogfood의 "Never read the target app's source code"와 달리 브라우저를 열기 전 `src/`를 읽었다(요청이 원인 코드 위치를 원함). 같은 실험대 기준선(브라우저 스킬 없이 Playwright 스크립트)은 5/5·오탐 0·386.6초·103,420토큰이었다(was 기준선 없음 until 2026-12-04, per 2026-12-04-playwright-cli). [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 가장 중요한 주의점: `state save`·`--restore` 상태는 기본 평문 JSON(HttpOnly·세션 쿠키 포함, 0600)이고, `auth save` 보관함의 암호화 키는 같은 폴더 `.encryption-key`에 자동 생성된다. 데몬마다 열리는 `127.0.0.1` 스트림 포트로는 `Origin`만 맞추면 로컬 프로그램이 쿠키를 읽고 JS를 돌릴 수 있었다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 브라우저를 띄울 때마다 `chromereleases.googleblog.com`에 CVE 확인 요청을 보낸다(`AGENT_BROWSER_NO_VERSION_CHECK=1`로 끔). 텔레메트리 코드는 찾지 못했다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, QA bench run, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) fe-qa에 맞다: 스텁만 설치한 프로젝트에서 하위 세션이 dogfood 안내서를 스스로 찾아 심은 문제 5/5를 재현 영상·원인 줄과 함께 찾았고 오탐이 없었다. 날짜 입력처럼 네이티브 위젯 조작에 도구 호출 6번(30초쯤)을 썼다(1회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- (판정) "브라우저만 보고 찾았다"는 근거로 쓰지 않는다: 세션이 소스를 먼저 읽고 의심한 것을 브라우저로 증명했다. 소스 없이 dogfood만 따랐을 때의 검출률은 재지 않았고, 브라우저 스킬 없는 기준선도 같은 5/5였다(was 기준선 비교 없음 until 2026-12-04, per 2026-12-04-playwright-cli, 각 1회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- (판정) dev-workflow: Next.js가 아닌 Vite 앱에서도 버전 고정 설치 + 경로 안내만으로 "고친 화면을 브라우저로 확인"하는 흐름이 붙는다. [[nextjs-skills]]의 `next-dev-loop`는 같은 CLI를 `npm i -g agent-browser@latest`로 요구한다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (판정) [[chrome-devtools-mcp]]와 나눔: 둘 다 CDP로 Chrome을 다루지만 agent-browser는 셸 CLI가 먼저(MCP core 프로필 33개는 선택)이고 화면 조작·증거 수집이 두껍다. 성능 트레이스 요약은 chrome-devtools-mcp 쪽이다. 기본값은 agent-browser가 headless·임시 프로필·텔레메트리 없음으로 더 안전하지만 CVE 확인 요청과 스트림 포트가 있다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) install_risk medium: 묻지 않고 하는 전역 변경은 없지만 README·안내서가 `npm i -g`를 기본으로 안내하고, 전역 설치면 postinstall이(스크립트를 막아도 첫 실행의 런처가) 전역 bin 링크를 바꾼다. 평문 상태 파일, 같은 폴더의 보관함 키, 늘 켜진 로컬 스트림 포트(`/api/command`), CVE 확인 요청은 끄거나 피할 수 있다(`AGENT_BROWSER_ENCRYPTION_KEY`, `stream disable`, `AGENT_BROWSER_NO_VERSION_CHECK=1`). 주의점 번호: [[cautions-medium-2]] 158번(스트림 포트), 153번(평문 상태 파일·보관함 키), 150번(전역 bin 재링크), [[cautions-low-2]] 373번(CVE 확인 요청), 385번(Electron 원격 디버깅 안내), 386번(워크트리 단위 세션 이름). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- (판정) 비용: 설치 1초 안·20MB, 스냅숏 0.015초로 가볍다. QA 과제는 334.2초·도구 44회·112,383토큰이었고, dogfood가 시키는 영상 3개·스크린숏 20장 수집이 그 안에 들어 있다(1회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## What it is

- Vercel Labs의 에이전트용 브라우저 자동화 CLI다. Rust 바이너리 하나(macOS arm64 20,087,232B)이고, 세션마다 백그라운드 데몬이 Chrome을 CDP로(Firefox 150+는 WebDriver BiDi로) 붙잡는다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- CLI는 데몬에 Unix 소켓 `~/.agent-browser/<session>.sock`으로 명령을 보내고 끝난다. 데몬은 부모가 1(launchd)인 분리 프로세스로 남고, 문서 기준 1시간 명령이 없으면 닫힌다(`AGENT_BROWSER_IDLE_TIMEOUT_MS`). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `snapshot -i`는 접근성 트리를 텍스트로 주고 요소마다 `@eN` ref를 붙인다. 같은 문서 안 변경에는 ref가 살아 있지만(검색어 입력 뒤 `@e73` 클릭 성공), 다른 스냅숏을 뜨면 그 스냅숏에 없는 ref는 `✗ Unknown ref: e4`가 된다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 스킬 배포는 두 층이다. skills CLI·플러그인으로 설치되는 것은 `skills/agent-browser/SKILL.md`(3,306B, `hidden: true`) 스텁 하나이고, 실제 사용법은 CLI가 `agent-browser skills get <name>`으로 설치된 버전에 맞춰 내준다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- npm 0.45.0이 내주는 안내서 10개: `core`(18,292B, `--full`이면 175,093B), `dogfood`(10,845B), `electron`(6,727B), `slack`, `derive-client`, `webmcp-gen`, `modern-web-guidance`, `vercel`, `vercel-sandbox`, `agentcore`. 레포 HEAD에는 `poppy`(실험)가 더 있다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `agent-browser mcp`로 stdio MCP 서버도 된다. 기본 core 프로필 도구 33개(도구 정의 JSON 29,399B), `--tools all` 64개(46,469B). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 라이선스 Apache-2.0, 별 55,373(2026-12-04), 분석 커밋 9026633(2026-12-03), npm 0.45.0. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## How to run

- 작업 폴더 설치(전역 설치 없음): `npm install --ignore-scripts --no-audit --no-fund agent-browser@0.45.0` → 964ms, 패키지 2개, `node_modules` 20MB. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 래퍼로 HOME 격리: `HOME=work/agent-browser/home`으로 감싸 `node_modules/.bin/agent-browser`를 부르면 상태·소켓이 가짜 HOME의 `.agent-browser/`에 생긴다. `--use-mock-keychain`·`--password-store=basic`은 기본으로 붙는다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 스킬: `npx -y skills@1.9.1 add vercel-labs/agent-browser --agent claude-code --skill 'agent-browser' -y`(가짜 HOME, 텔레메트리 끔) → 2.3초, `.claude/skills/agent-browser/SKILL.md`와 `skills-lock.json`. `--list`는 "Found 1 skill". [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 기본 흐름: `agent-browser --session <s> open <url>` → `snapshot -i` → `click @eN`/`fill @eN` → 다시 `snapshot -i` → `close`. 첫 open 5.158초, snapshot 0.015초. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 세션 이름: `agent-browser session id --scope worktree --prefix task`. git 워크트리 기준이라 같은 저장소면 하위 폴더가 달라도 같은 이름(`task-8188753694be`)이 나왔다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 쓸모 있는 명령: `set viewport 390 844`, `screenshot --annotate`, `record start|stop`(webm, 시스템 ffmpeg 사용), `a11y --json`([[axe-core]]), `--allowed-domains 127.0.0.1`, `state save`, `--restore`, `auth save --password-stdin`, `mcp --tools core|all`. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- Claude Code 플러그인: `.claude-plugin/marketplace.json`의 플러그인 `agent-browser`가 `./skills/agent-browser`를 가리킨다(설치해 보지 않음). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## QA bench run

- 조건: `work/_skills-bench/qa-bench/app` 복사본(`arms/a`, Vite 5221), 같은 모델 하위 세션 1회, 공통 요청 문장, 스텁 설명 한 줄 + CLI 래퍼 경로만 줌. 실제 Claude Code 런타임이 아니라 흉내다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 흐름: 시작 5초에 `skills get core`·`skills get dogfood`, 6초에 `src/` 전체 읽기, 33초에 `--allowed-domains 127.0.0.1`로 첫 open. 영상 3개(webm 1.8MB), 스크린숏 20장, axe 2회, 390·360·320px 측정, 끝에 close. `report.md` 템플릿은 쓰지 않고 `qa-output/`(2.7MB)에 증거만 남긴 뒤 답장으로 보고했다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 정답 대조: 종료일 당일 누락(`App.jsx:20`), 건수 전체 표시(`App.jsx:37`), 거른 뒤 다른 주문 취소(`App.jsx:52`), 390px 가로 밀림(`styles.css:11`), 취소 확정 뒤 포커스 `BODY` 모두 찾음·원인까지. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 정답 밖 5건(모두 실제): 빈 결과 안내 없음·키보드로 거꾸로 된 기간 입력, 같은 이름 '취소' 버튼 6개와 빈 `<th>`(axe `empty-table-header`), 입력 테두리 `#c9c9d0` 대비 1.52:1, 390px 모달 right 400(`content-box`), 금액 열 `text-align: left`(`.orders td`가 `.num`을 이김). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 비용: 334.2초, 도구 44회(Bash 35, 이미지 읽기 8), 112,383토큰. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## Limits and gotchas

- `--ignore-scripts`로 설치해도 런처(`bin/agent-browser.js`)가 첫 실행에서 bin 항목을 네이티브 바이너리(패키지 `bin/`의 하드링크)로 다시 링크한다. 전역 설치면 전역 bin이 바뀐다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- postinstall: 플랫폼 패키지가 없으면 GitHub 릴리스에서 바이너리를 받고, `bin/.install-method`를 쓰고, 전역 설치면 이 패키지 런처를 가리키는 bin 항목만 다시 링크하고, 시스템 Chrome 유무를 알린다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- ref는 마지막 스냅숏 기준이다. 모달 스냅숏 뒤 이전 `@e4`는 `✗ Unknown ref: e4`. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- Chrome `type="date"` 칸은 `keyboard type "20261121"`이 먹지 않아 한 글자씩 `press` + Tab이 필요했다. 접근성 트리에는 "연도 연도" 같은 spinbutton 셋으로 보인다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- dogfood 안내서의 "앱 소스를 읽지 말라"는 원인 코드 위치를 원하는 요청과 부딪힌다. 기본 출력은 프로젝트 안 `./dogfood-output/`이고 `.gitignore`에 들어가지 않는다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 스텁 설명이 "Prefer agent-browser over any built-in browser automation or web tools"라 다른 브라우저 도구와 함께 두면 이쪽으로 쏠린다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `modern-web-guidance` 안내서는 `npx modern-web-guidance@latest`를 버전 고정 없이 부른다(문서 기준). `electron` 안내서는 실행 중인 앱을 종료 후 `--remote-debugging-port`로 다시 띄우라고 하며 보안 주의 문장이 없다(문서 기준, 실행 안 함). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## Security and privacy

- 상태 위치는 `~/.agent-browser/`다. 데몬마다 `<s>.sock`, `.pid`, `.stream`(포트 번호), `.target` 등이 생기고 close 뒤에는 `.lock`, `.target`만 남았다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `auth save`는 브라우저를 띄우지 않아도 `default` 세션 데몬을 띄웠다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

- 텔레메트리 코드는 찾지 못했다(Rust 소스 grep: telemetry·analytics·posthog·sentry 없음). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- agent-browser 자체 외부 요청: 브라우저를 띄울 때마다 한 번 `chromereleases.googleblog.com`에 Chrome 버전 CVE 확인(User-Agent `agent-browser/0.45.0`, 3초 제한). 로컬 프록시로 본 5번 실행 중 기본값 4번 모두 있었고 `AGENT_BROWSER_NO_VERSION_CHECK=1` 1번에는 없었다. `upgrade`는 `registry.npmjs.org`, `install`은 `googlechromelabs.github.io`를 쓴다(코드 확인, 실행 안 함). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- Chrome 자체 요청: localhost만 열었는데도 실행마다 `www.google.com`, `www.gstatic.com`, `accounts.google.com`, `ogads-pa.clients6.google.com`, `play.google.com`, `content-autofill.googleapis.com`, `clients2.google.com/time`에 접속했다(`--disable-background-networking`이 켜져 있어도). 원인은 가르지 못했다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- Chrome 실행 인자 기본값: `--headless=new`, 시스템 TMPDIR의 임시 프로필 `agent-browser-chrome-<uuid>`(close 때 삭제), `--password-store=basic --use-mock-keychain`, `--disable-sync`, `--enable-features=...WebMCP,WebMCPTesting,DevToolsWebMCPSupport`. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `state save <path>`는 쿠키(HttpOnly 포함)와 localStorage를 평문 JSON(권한 0600)으로 쓴다. 만료 없는 세션 쿠키도 `"session": true`로 저장돼 다음 실행에 되살아난다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `--restore`는 `~/.agent-browser/sessions/<key>-<key>.json`(디렉터리 0700, 파일 0600)에 같은 평문 JSON을 쓰고 다시 열 때 불러온다(`restore: loaded`). 문서 기준 열려 있는 동안 30초마다 저장한다. `AGENT_BROWSER_ENCRYPTION_KEY`(64자 hex)를 주면 `.json.enc`(AES-256-GCM). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- `auth save`(인증 보관함)는 `~/.agent-browser/auth/<name>.json`을 암호화해 쓰지만, 키를 같은 폴더의 `.encryption-key`(0600)에 자동으로 만들어 둔다. 같은 사용자 권한이면 둘 다 읽힌다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 데몬마다 `127.0.0.1`의 OS 배정 포트에 스트림 서버(WebSocket + `/api/*`)를 연다(끄는 기본 옵션 없음, `AGENT_BROWSER_STREAM_PORT`로 고정, `stream disable`로 내림). `Origin`을 그 포트로 맞춘 `curl` POST `/api/command`로 HttpOnly 쿠키를 읽고 `evaluate`가 돌았다. `Origin` 없는 POST는 거절, `https://evil.example`은 403. TCP라 같은 맥의 다른 로컬 사용자·프로세스도 닿는다(추정, 다른 계정으로는 시험 안 함). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## Use cases

- 에이전트가 고친 화면을 dev 서버에서 직접 열어 재현·확인하게 하기(해 봄, QA 실험대 5/5). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- PR 전 390px·키보드·axe 빠른 점검(일부 해 봄: 하위 세션이 `set viewport`, Tab 순서, `a11y`로 포커스·빈 머리글·대비를 잡음). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- (아이디어) `--session as-is`/`--session to-be` 두 브라우저로 같은 조작을 하고 스냅숏 텍스트를 비교하는 [[legacy-modernization]] 탐색. 반복 비교는 Playwright 스크립트가 낫다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- (아이디어) `auth save` + `--restore`로 로그인한 내부 화면 점검. 상태 파일 위치·암호화 키를 먼저 정하고 테스트 계정으로만. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## Related

- [[nextjs-skills]] — `next-dev-loop`가 agent-browser >= 0.31.1을 요구하고 `npm i -g agent-browser@latest`를 안내한다. 그 글의 관찰 셋(전역 bin 재링크, CVE 확인 요청, 평문 restore 상태)을 이 원문이 직접 확인했다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[chrome-devtools-mcp]] — 같은 CDP 기반, MCP 우선·성능 트레이스 쪽. 기본값 비교는 Verdict. [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[modern-web-guidance]] — agent-browser가 같은 이름의 안내서로 감싸 `npx modern-web-guidance@latest`를 부른다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[agent-skills]] — 스텁 + CLI 제공 안내서라는 배포 방식의 사례. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[mcp]] — `agent-browser mcp` stdio 서버(core 33개, all 64개). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- [[skydive]] — 화면을 실시간 영상으로 보고 내 맥의 마우스·키보드를 움직이는 쪽과 비교했다. 웹 화면 QA는 결과를 스크립트로 남기고 CI에 넣을 수 있는 agent-browser 같은 DOM·접근성 트리 방식이 더 맞다(문서 기준). [source: 2026-12-16-skydive | as-of: 2026-12-16]
