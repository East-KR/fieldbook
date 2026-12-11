---
name: hyperframes
description: HyperFrames(heygen-com/hyperframes, npm `hyperframes`). HTML·CSS·JS 컴포지션을 헤드리스 Chrome에서 프레임마다 시간을 정해(seek) 찍고 FFmpeg로 MP4·WebM·PNG 시퀀스를 만드는 HeyGen의 Apache-2.0 영상 렌더 CLI와 Studio·에이전트 스킬 묶음. 렌더가 매번 같은지(가상 시간 shim, framemd5), lint·check가 잡는 것, 카탈로그 블록으로 FE 릴리스 영상 만들기, Claude Haiku에게 맡긴 결과(스킬 유무 A/B), Remotion과 같은 장면 비교, 텔레메트리·전역 스킬 설치·`usage`의 자격 증명 읽기, skills.sh 순위와 은퇴한 스킬을 볼 때 읽는다.
aliases: ["HyperFrames", "hyperframes", "heygen-com/hyperframes", "@hyperframes/cli", "@hyperframes/engine", "@hyperframes/producer", "@hyperframes/core", "HyperFrames Studio", "hyperframes render", "hyperframes check", "hyperframes lint", "hyperframes preview", "hyperframes add", "hyperframes catalog", "VIRTUAL_TIME_SHIM", "window.__hf", "window.__timelines", "hyperframes-cli", "media-use", "remotion-to-hyperframes", "reverse-any-video", "Framey", "하이퍼프레임즈"]
metadata:
  type: tool
  repo: heygen-com/hyperframes
  homepage: https://hyperframes.studio
  license: Apache-2.0
  tags: [AI×FE, 영상, 애니메이션, 에이전트 스킬, Claude Code]
  status: partly-tried
  last_verified: 2026-12-11
  sources: [2026-12-11-hyperframes]
  goals: [ui-design, skill-authoring]
  use_when: "릴리스 노트·차트·코드 비교처럼 데이터나 코드가 바뀌면 다시 뽑아야 하는 짧은 영상을 HTML·CSS·GSAP로 만들 때. 같은 버전·설정·워커 수면 MP4가 바이트까지 같게 나와(2회) CI에서 다시 뽑기 좋다. 에이전트에게 영상 초안을 맡길 때(Haiku 4회 모두 완주, 1회 $0.020~0.026)."
  avoid_when: "실제 사람이 나오는 영상·긴 편집·촬영본 편집처럼 Studio와 HeyGen 생성 모델·크레딧이 필요한 일(이번에 확인 안 함). 텔레메트리·전역 스킬 설치·최신판 자동 실행을 끌 수 없는 환경. 바깥 연결이 막힌 곳에서 Google Fonts 글꼴이나 CDN GSAP에 기대는 check·Studio."
  install_risk: medium
  cost: "npm i -D 79개 패키지 2초, node_modules 121MB(패키지 압축 해제 29MB), 1080p30 6초 렌더 3.7~4.6초(-w 1은 8.8초), 14초 릴리스 영상 7.9초 1.1MB, Haiku 10초 영상 80~113초·출력 토큰 1.1만~1.5만·$0.020~0.026(2회씩)"
  evidence: one-run
---

## Current picture

- HyperFrames는 HTML 컴포지션(`data-composition-id`, `data-start`, `data-duration`, `class="clip"`, 멈춘 GSAP 타임라인을 `window.__timelines[id]`에 등록)을 헤드리스 Chrome에서 프레임마다 `window.__hf.seek(t)`로 맞춘 뒤 한 장씩 찍어 FFmpeg로 묶는 렌더러다. npm `hyperframes` 0.10.33(2026-12-10), 커밋 ee94d70. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 2026-12-11 기준 별 98,460개, 포크 9,435개, 저장소 생성 2026-03-10, Apache-2.0. changelog에 2026-11-11~12-10 사이 릴리스 105개, 0.10.0(11-30)~0.10.33(12-10) 열흘에 33개. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 일부러 `Math.random`·`Date.now`·raw rAF·CSS 무한 회전·`<video>`·`<audio>`를 넣은 6초 1080p30 장면을 기본 설정으로 두 번 렌더하니 MP4 md5(`43e21e5d03bcf2d47080d8536e6f86e1`)와 framemd5 180프레임·오디오 패킷이 모두 같았다. `-w 1`(streaming encode)은 135/180 프레임 해시가 달랐지만 SSIM 0.999548. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 렌더 시간: 6초 장면 4.6·3.7초, 14초 릴리스 영상 7.9초(1.1MB), 5초 막대 차트 2.8~3.3초(CLI 표시). Remotion 4.0.549의 같은 장면은 캐시 뒤 3.1~3.4초로 비슷했다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `claude -p --model haiku`로 10초 소개 영상을 스킬 없이·있게 2회씩 맡기니 4회 모두 MP4를 남기고 `check`를 통과했다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 가장 중요한 주의점: 텔레메트리 기본 켜짐(PostHog, 로그인 시 HeyGen 사용자 이름 첨부), 기본 `init`의 전역 스킬 설치, 스킬이 부르게 하는 `usage`의 Claude Code·Codex 토큰 읽기([[cautions-medium-2]] 259~261번), `add`의 클립보드 덮어쓰기·`check`가 남기는 Chrome([[cautions-low-2]] 523번). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

다른 섹션: Verdict, What it is, How it renders, Packages, Business model, How to run, Observed results, Agent A/B, Compared with Remotion, Skills and skills.sh, Network, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부(cond) 추천: 로컬 렌더는 계정 없이 빠르고 결정적이다. 기본값 셋(텔레메트리, `init`의 전역 스킬 설치, 스킬 런처의 최신판 실행)을 끄거나 고정하고 쓴다(`HYPERFRAMES_NO_TELEMETRY=1`, `--skip-skills`, `package.json` 정확한 버전). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- (판정) 결정성은 "같은 버전·설정·워커 수"에서 바이트 단위로 성립했다(2회). 워커 수·인코딩 방식이 바뀌면 해시 비교는 깨지고(PNG 18/180장 최대 2/255·38픽셀) SSIM 같은 지표로 봐야 한다(1회). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- (판정) [[remotion]]과 비교: 같은 5초 장면에서 다시 렌더 속도는 비슷했고(3.5~3.6초 대 3.1~3.4초, 각 3회) 둘 다 3회 md5가 같았다. 차이는 HTML 한 파일(35줄) 대 TSX 세 파일(29줄), node_modules 121MB 대 237MB, Apache-2.0 대 직원 3명 넘는 영리 회사는 회사 라이선스. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- (판정) 에이전트 스킬은 완주 여부보다 순서를 바꿨다: 스킬 없이도 Haiku가 `--help`·`docs`로 완주했고, 스킬 쪽은 `doctor`·`memory`(한 번은 `events`)부터 부르고 `check --json`으로 고쳤다(2회씩). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- (판정) install_risk medium: 끌 수 있지만 기본값인 동작이 셋이다(텔레메트리, 홈의 에이전트 폴더에 스킬 설치와 다른 에이전트 폴더 복사, `usage`의 자격 증명 읽기). npm 패키지에는 설치 스크립트가 없었다. [[cautions-medium-2]] 259~261번, [[cautions-low-2]] 523번. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## What it is

- 영상 한 편 = 컴포지션 HTML. 루트에 `data-composition-id`, `data-duration`, `data-width`, `data-height`. 화면 요소는 `class="clip"`과 `data-start`·`data-duration`, 소리·영상은 `<audio>`·`<video>`에 `data-volume`, `data-fade-in`, `data-fade-out`, `data-has-audio`. 다른 파일은 `data-composition-src`로 끼운다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 값만 바꿔 같은 틀을 여러 번 뽑는 `data-composition-variables`가 있다(이번에 쓰지 않음). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 카탈로그는 448개(컴포넌트 238, 블록 210). `catalog --json`과 `add`가 매번 `raw.githubusercontent.com`에서 레지스트리를 받고, 가져온 파일의 sha256을 `hyperframes.lock.json`에 남긴다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## How it renders

- 프레임마다 t = 프레임 번호 ÷ fps를 정해 `window.__hf.seek(t)` → 화면이 다 그려질 때까지 대기 → 한 장 캡처. 재생하며 녹화하지 않는다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 런타임 어댑터 13종(`packages/core/src/runtime/adapters`): gsap, css·waapi(`document.getAnimations()`), animejs, lottie, three, d3, google-maps, leaflet, mapbox, maplibre, typegpu, video-texture-compat 등. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `packages/producer/src/services/fileServer.ts`의 `VIRTUAL_TIME_SHIM`이 렌더 때 페이지 스크립트보다 먼저 들어가 `Date.now`, `performance.now`, rAF, 타이머를 seek 시각에 묶고 `Math.random`·`crypto.getRandomValues`를 가상 시각으로 시드한 Mulberry32로 바꾼다. 주석은 "a value resolved on a tween's first render depends on the frame a worker reaches first"라고 한계를 밝힌다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 캡처: `beginFramePlatform.ts`가 BeginFrame을 linux에서만(win32는 옵션) 쓰고 macOS는 `Page.captureScreenshot`. `frameCapture.ts`는 6,871줄. raw rAF를 발견하면 "screenshot capture mode with virtual time"으로 바꾸고 워커 수를 줄인다(6→5). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 렌더 때 jsDelivr GSAP 주소(`https://cdn.jsdelivr.net/npm/gsap@3.x.y/dist/*.min.js`)를 번들 사본으로 바꾼다(`packages/producer/src/services/bundledScripts.ts`). `check`와 Studio는 CDN에서 그대로 받았다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 글꼴: Inter, Montserrat 등 자동 목록의 글꼴은 Google Fonts에서 받아 `~/.cache/hyperframes/fonts`에 캐시(Inter 11개 면). Noto Sans KR은 목록에 없어 `font_family_without_font_face` 오류가 났고 Google Fonts `<link>`나 `@font-face`가 필요했다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Packages

- bun 워크스페이스 `packages/` 16개. 사용자는 npm `hyperframes` 하나(CLI, 나머지를 묶어 실음, 압축 해제 29MB)를 설치. Node `>=22.19.0`. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `core`(규칙·페이지 런타임), `engine`("Seekable web page to video rendering engine (Puppeteer + FFmpeg)"), `producer`(렌더 지휘, 파일 서버, 가상 시간, 글꼴, 워커 수), `lint`, `studio`·`studio-server`(편집기), `player`(웹 컴포넌트), `sdk`, `aws-lambda`·`gcp-cloud-run`(분산 렌더), `share`(HeyGen 공유), `shader-transitions`, `inspector`, `parsers`. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 브라우저 찾는 순서(`packages/cli/src/browser/manager.ts`): 환경 변수 `HYPERFRAMES_BROWSER_PATH` → 받아 둔 캐시 → 시스템 Chrome → 자동 다운로드(`@puppeteer/browsers`, chrome-headless-shell). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Business model

- README: HyperFrames Studio(브라우저·데스크톱 앱) 무료 플랜, 새 웹 계정에 크레딧 2만 한 번. Pro 월 25달러에 HeyGen Video 1, Seedance 2.5, Lyria 3 Pro 등 생성 모델과 매달 크레딧 2만 5천. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- CLI의 `cloud`(HeyGen 클라우드 렌더), `billing`(플랜·크레딧 화면), 렌더마다 "Keep editing by chatting with Framey in the HyperFrames desktop app" 안내 줄, Studio의 데스크톱 앱 홍보 카드. `reverse-any-video`는 HyperFrames Pro 전용. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## How to run

- 가짜 HOME·XDG·npm 캐시·Puppeteer 캐시를 작업 폴더로, `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 HYPERFRAMES_NO_UPDATE_CHECK=1 HYPERFRAMES_NO_AUTO_INSTALL=1 HYPERFRAMES_SKIP_SKILLS=1`, `HYPERFRAMES_BROWSER_PATH`=Playwright 캐시의 chrome-headless-shell. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `npm i -D hyperframes@0.10.33` → `npx hyperframes doctor` → `npx hyperframes init hello --example blank --non-interactive --skip-skills` → `lint` → `render -o renders/run1.mp4` → `check` → `preview --port <포트> --no-open`(127.0.0.1에 열림). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `init`이 만드는 파일: `AGENTS.md`, `CLAUDE.md`, `hyperframes.json`, `index.html`, `meta.json`, `package.json`. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Observed results

- `lint`는 `Math.random()`·`Date.now()`(`non_deterministic_code`), raw rAF(`requestanimationframe_in_composition`)를 오류로 잡았지만(3 errors, 2 warnings) `render`는 "Continuing render despite lint issues. Use --strict to block errors."라며 계속했다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 렌더된 프레임의 `Date.now()-t0`는 0.5·1.5·3·5.5초에서 정확히 500·1500·3000·5500 ms였고, Studio 미리보기 3초 지점에서는 실제 경과 10,137 ms였다(미리보기에는 가상 시간 없음). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- PNG 시퀀스 비교(워커 5 대 1): 180장 중 18장(109~121, 145~149) 최대 채널 차이 2/255, 한 장 최대 38픽셀. 원인은 좁히지 못함. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 릴리스 영상 `check`(고친 뒤): Lint 0 errors·2 warnings, Layout 9 samples 0 issues, Contrast 31/31 WCAG AA, Craft `dead_stretch` 5.63 s·`text_below_floor` 28 px, "Check passed". `check`는 끝난 뒤 `warmCheck.js 300000`으로 Chrome을 300초 남겼다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Agent A/B

- 설정: `claude -p --model haiku --setting-sources project --strict-mcp-config`(빈 MCP), 스킬 쪽만 작업 폴더 `.claude/skills/`에 `hyperframes`·`hyperframes-cli`. `npx` 래퍼로 0.10.33 고정, `usage`·`auth`·`cloud`·`memory`·`skills` 등 하위 명령 차단. 배경 영상·음악은 FFmpeg로 직접 만듦. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 결과(스킬 없이 1·있게 1·없이 2·있게 2): 벽시계 79.9·81.2·102.9·113.1초, 출력 토큰 10,985·13,272·15,403·13,539, 턴 35·34·35·33, 도구 오류 7·6·7·3, 비용(목록가) $0.0196·$0.0217·$0.0264·$0.0216. 4회 모두 1920×1080 10초 H.264+AAC와 `check` 통과. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 4회 모두 `init .`이 비어 있지 않은 폴더라 거절됐다. 밝은 배경 영상을 줬는데 두 쪽 다 대비 때문에 어두운 막을 깔았다. 스킬 없는 2회차는 Apple SD Gothic Neo를 `local()`로, 스킬 1회차는 기본 글꼴에 한글이 없다며 영어 문구를 썼다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Compared with Remotion

- 같은 5초 장면(제목 페이드인 + 막대 7개), 같은 chrome-headless-shell 지정, 각 3회: 첫 렌더 벽시계 3.9초 대 8.1초(webpack 번들), 다시 렌더 3.5·3.6초 대 3.4·3.1초, 결과 80KB 대 97.6KB, 둘 다 3회 md5 같음. 바깥 연결은 HyperFrames 첫 렌더의 Google Fonts뿐. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `remotion-to-hyperframes` 스킬: `lint_source.py`로 `useState`, `useReducer`, 의존성 있는 `useEffect`, 비동기 `calculateMetadata`, React UI 키트를 걸러 내고, Native·Hosted·Media 세 단계로 들여오며 `npx hyperframes diff`로 원본과 SSIM 비교. 벽시계·물리·네트워크에 기대는 코드는 영상 파일로만. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Skills and skills.sh

- 저장소 공개 스킬 9개: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`, `remotion-to-hyperframes`, `reverse-any-video`, `slideshow`, `style-sampling`, `figma`. 모두 `scripts/plugin-cli.mjs`로 CLI를 띄우며 플러그인이면 매니페스트 고정판, 스킬만이면 `hyperframes@>=0.10.31`(npm 최신)을 받는다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 2026-12-11 skills.sh All Time(1,765,260개): `hyperframes-cli` 4위 1.9M, `hyperframes` 5위 1.9M, `media-use` 6위 1.8M, `hyperframes-registry` 9위 1.6M. 2026-12-04에는 `hyperframes-cli` 3위 1.8M, `hyperframes` 5위 1.8M, `media-use` 6위 1.7M(전체 1,641,840)이었다([[skills-cli]]). [source: 2026-12-11-hyperframes | as-of: 2026-12-11] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- skills.sh의 heygen-com/hyperframes 스킬 23개 중 14개(`hyperframes-animation` 29위 1.0M, `pr-to-video` 229위, `talking-head-recut` 242위 등)는 CLI `RETIRED_SKILLS`에 든 은퇴한 이름이고, 내용은 `hyperframes`·`media-use` 스킬 참고 문서로 합쳐졌다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `reverse-any-video`(읽기만): 영상을 프레임 단위로 다시 지어 편집 가능한 프로젝트로 만들고 화면 속 사람은 HeyGen 생성 모델로 다시 찍는다. Pro 전용, 본문에 "Reverse videos the person has the right to use". [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Network

- 첫 `render`: node → Google Fonts(Inter). 이후 `render`: 없음. 릴리스 `render`: Chrome → Google Fonts(작성한 `<link>`). 릴리스 `check`: Chrome → Google Fonts·jsDelivr. `catalog`·`add`: raw.githubusercontent.com. Studio 페이지: static.heygen.ai(홍보 그림 15개)·jsDelivr. PostHog(`us.i.posthog.com`) 요청은 없었다(텔레메트리 끔). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Limits and gotchas

- lint 오류가 있어도 렌더가 계속된다(`--strict`로 막음). 미리보기와 렌더의 시계가 달라 규칙을 어긴 코드는 결과가 다를 수 있다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 한글 글꼴은 자동 해결되지 않는다(Noto Sans KR). 바깥 연결이 막힌 환경에서는 `assets/`의 글꼴을 `@font-face`로 건다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `init .`은 비어 있지 않은 폴더를 거절한다(에이전트 4회 모두 걸림). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 릴리스가 잦다(30일에 105개). 스킬 런처가 최신판을 실행하므로 결과가 버전에 따라 바뀔 수 있다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Security and privacy

- 텔레메트리 기본 켜짐: PostHog `https://us.i.posthog.com`, 첫 실행 안내, 로그인했으면 HeyGen 사용자 이름을 이벤트마다 붙임(`telemetry/signedInUser.ts`). 끄기: `HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`, `hyperframes telemetry disable`. `events --skill=<이름>`(스킬 사용 신호)도 같은 설정을 따른다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 기본 `init`은 `npx skills@1.5.13 add … --global --agent claude-code universal --copy`로 홈에 스킬을 깔고 `skillsMirror.ts`가 설치된 다른 에이전트 폴더에 복사한다. skills CLI에 `DISABLE_TELEMETRY`를 넘기지 않는다. `--skip-skills`나 `HYPERFRAMES_SKIP_SKILLS=1`로 끈다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `usage`(코드: "Read remaining harness subscription usage without telemetry")는 macOS 키체인 `Claude Code-credentials` 또는 `~/.claude/.credentials.json`, `~/.codex/auth.json`, `~/.grok/auth.json`의 토큰으로 `https://api.anthropic.com/api/oauth/usage`, `https://chatgpt.com/backend-api/wham/usage` 등을 부른다(`utils/harnessUsage.ts`). `hyperframes` 스킬이 새 영상마다 `usage --json`을 부르라고 한다. 이번엔 막고 실행하지 않음. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- `add`는 기본으로 클립보드를 덮어쓴다(`--no-clipboard`). npm 패키지에는 preinstall·postinstall 스크립트가 없었다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Use cases

- 릴리스 노트를 짧은 영상으로: `code-diff` 블록(Shiki Magic Move 토큰 `window.__TOKENS`)과 `animated-bar-chart`로 14초 영상, 7.9초 렌더(해 봄). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- PR마다 CI에서 같은 영상 다시 뽑기: md5 재현은 확인, CI 연결은 안 함(일부만). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- 에이전트에게 제품 소개 영상 초안 맡기기: Haiku 4회 완주(해 봄). [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- (아이디어) `remotion-to-hyperframes`로 Remotion 프로젝트 옮기기: 비교만 하고 옮겨 보지 않음. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]

## Related

- [[remotion]] — React로 영상을 짜는 대안. 같은 장면 비교는 위 "Compared with Remotion". [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[open-design]] — MP4 내보내기에 HyperFrames를 쓴다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[json-render]] — 카탈로그 안에서 JSON 명세를 여러 대상(Remotion 포함)으로 그리는 Generative UI. HyperFrames는 에이전트가 HTML을 직접 쓴다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[skills-cli]] — `init`·`skills update`가 `skills@1.5.13`을 불러 스킬을 깐다. skills.sh 순위의 근거. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[claude-code]] — `init`이 `--agent claude-code`로 스킬을 깔고, `usage`가 Claude Code 토큰을 읽는다. A/B는 `claude -p`로. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[playwright-cli]] — 렌더에 Playwright 캐시의 chrome-headless-shell을 빌려 씀. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[agent-skills]] — 스킬 묶음 9개, 은퇴한 스킬 14개, 최신판을 받는 런처. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
- [[gsap]] — 컴포지션의 기본 애니메이션 라이브러리. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
