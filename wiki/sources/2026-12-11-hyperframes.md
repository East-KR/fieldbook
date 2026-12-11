---
name: 2026-12-11-hyperframes
description: "원문 글: HyperFrames, HTML로 찍는 결정적 영상. HeyGen이 공개한 HyperFrames는 HTML·CSS·JS로 짠 장면을 프레임마다 시간을 정해 두고 찍어 MP4로 만드는 도구예요. 렌더가 매번 같게 나오는지, 에이전트에게 맡기면 어떤지 직접 돌려 봤어요."
metadata:
  type: "article"
  title: "HyperFrames, HTML로 찍는 결정적 영상"
  date: "2026-12-11"
  repo: "heygen-com/hyperframes"
  tags: ["AI×FE", "영상", "애니메이션", "에이전트 스킬", "Claude Code"]
  reading_minutes: 35
  byline: "github.com/heygen-com/hyperframes 읽는 데 35분 hyperframes 0.10.33 · 커밋 ee94d70"
  human_page: "../../site/2026-12-11-hyperframes.html"
---

# HyperFrames, HTML로 찍는 결정적 영상

HeyGen이 공개한 HyperFrames는 HTML·CSS·JS로 짠 장면을 프레임마다 시간을 정해 두고 찍어 MP4로 만드는 도구예요. 렌더가 매번 같게 나오는지, 에이전트에게 맡기면 어떤지 직접 돌려 봤어요.

## 요약

HTML·CSS·JS로 짠 장면을 헤드리스 Chrome에서 프레임마다 시간을 정해 찍고 FFmpeg로 MP4를 만드는 HeyGen의 오픈소스 도구예요. 같은 영상이 매번 나오는지, 에이전트에게 맡기면 어떤지 이 맥에서 직접 돌려 봤어요.

**판정: 기본값을 끄고 써 보세요** 렌더는 계정 없이 빠르고, 같은 설정이면 MP4가 바이트까지 같았어요. 다만 텔레메트리가 기본으로 켜져 있고, `init`은 전역에 스킬을 깔며, 한 달에 100번 넘게 릴리스돼요. `HYPERFRAMES_NO_TELEMETRY=1`, `--skip-skills`, 버전 고정을 먼저 해 두면 FE 팀의 릴리스·차트 영상에 잘 맞아요.

### HTML 한 장이 MP4가 되는 길

1. **컴포지션 HTML**: `data-start`·`data-duration`을 단 요소와 멈춰 둔 GSAP 타임라인을 `window.__timelines`에 걸어요
2. **가상 시간**: 렌더 때 `Date.now`·rAF·타이머를 찍는 프레임의 시각에 묶고 `Math.random`은 시드를 고정해요
3. **프레임마다 찍기**: 헤드리스 Chrome 여러 개가 `seek(t)` 뒤 한 장씩 찍어요. macOS는 화면 캡처, 리눅스는 BeginFrame
4. **FFmpeg로 묶기**: 프레임을 H.264로 묶고 `<audio>`·`<video>` 소리를 섞어 MP4를 내요

### HTML로 영상을 만든다는 것

HyperFrames는 HeyGen이 3월에 공개한 Apache-2.0 도구예요. 별이 9만 8천 개를 넘었고, skills.sh 순위에서도 스킬 넷이 10위 안에 있어요. 영상 한 편이 HTML 파일 하나이고, 요소마다 언제 나와서 얼마나 머물지를 속성으로 적어요.

FE 개발자가 릴리스 노트 클립이나 숫자 차트 영상을 만들 일은 생각보다 잦아요. 그래서 두 가지를 확인했어요. 브라우저 화면을 영상으로 바꿔도 매번 같은 결과가 나오는지, 그리고 에이전트에게 맡기면 끝까지 가는지요.

HeyGen은 AI 아바타 영상 회사예요. 로컬 렌더는 무료이고, 돈은 Studio 쪽에서 받아요. README에 따르면 Pro는 월 25달러에 영상·음성·음악 생성 모델과 매달 크레딧 2만 5천을 줘요. 렌더가 끝날 때마다 데스크톱 앱 안내가 한 줄씩 나오는 것도 그래서예요.

*[그림] 직접 만든 14초 릴리스 영상의 네 장면. tiny-store는 지어낸 라이브러리이고 숫자도 예시예요.*

### 시간은 렌더러가 정해요

재생하면서 녹화하지 않아요. 30fps라면 렌더러가 프레임 번호를 30으로 나눠 시각을 정하고, 페이지의 `window.__hf.seek(t)`로 모든 애니메이션을 그 시각에 맞춘 뒤 한 장씩 찍어요. GSAP 말고도 CSS 애니메이션, Lottie, Three.js, 지도 라이브러리까지 어댑터가 13종 있어요.

시계를 직접 읽는 코드도 대비돼 있어요. `producer`의 `VIRTUAL_TIME_SHIM`이 렌더 때 페이지보다 먼저 들어가 `Date.now`와 타이머를 프레임 시각에 묶고, `Math.random`을 시드 고정 난수로 바꾸거든요.

*[그림] 0.10.33 코드를 읽고 그린 렌더 흐름. 같은 HTML을 Studio 미리보기와 lint·check도 함께 써요.*

### 규칙을 어긴 장면으로 시험

일부러 `Math.random`으로 흩은 점 40개, `Date.now`와 rAF로 도는 시계, CSS 무한 회전, 배경 영상과 효과음을 넣은 6초 장면을 짰어요. `lint`는 세 가지를 정확히 오류로 잡았지만, `render`는 멈추지 않고 가상 시간 모드로 바꿔 계속 가더라고요.

1080p 6초가 4.6초, 다시 돌리니 3.7초에 나왔어요. 프레임을 보면 시계가 정확히 500·1500·3000·5500ms를 가리키고, 무작위 점도 매 프레임 같은 자리예요.

*[그림] lint 결과. 오류 3개, 경고 2개예요.*

*[그림] 0.5·1.5·3·5.5초 프레임. 시계가 프레임 시각 그대로예요.*

### 두 번 렌더하면 같은 파일

기본 설정으로 두 번 렌더하니 MP4 md5가 같았고, 프레임마다 해시를 떠도 180장 모두 같았어요. 워커를 하나로 줄여 찍으면서 인코딩하게 하면 135프레임의 해시가 달라졌지만 SSIM 0.99955로 눈에는 같았어요.

인코딩 전 PNG로 비교하면 워커 5개와 1개 사이에 18장이 최대 2/255, 38픽셀까지 달랐어요. 점 하나 크기예요. 반대로 Studio 미리보기는 진짜 시계로 돌아서 같은 3초 지점에 10,137ms가 찍혔어요.

*[그림] 같은 설정이면 바이트까지 같고, 찍는 순서를 바꾸면 눈에 안 보이는 차이가 생겨요.*

*[그림] Studio 3초 지점. 카운터는 50%로 맞지만 Date.now 시계는 실제 시간이에요.*

### FE 릴리스 영상 만들기

카탈로그 448개 중 `code-diff` 블록과 `animated-bar-chart`를 `add`로 가져와 14초 릴리스 영상을 만들었어요. `add`는 기본으로 클립보드를 덮어쓰니 `--no-clipboard`를 기억해 두세요.

한글 자막에서 걸렸어요. Noto Sans KR은 자동 글꼴 목록에 없어 `check`가 오류를 냈고, Google Fonts 링크를 넣으니 통과했어요. 대비 31개, 레이아웃, 소리까지 보고 '5.6초 동안 화면이 멈춘다'는 연출 경고도 줘요. 렌더는 7.9초, 1.1MB였어요.

*[그림] 고친 뒤의 check. 대비 31개가 WCAG AA를 통과했어요.*

*[그림] 릴리스 영상을 800px 10fps로 줄였어요.*

### Haiku에게 맡기고, Remotion과 비교

`claude -p --model haiku`에게 같은 10초 소개 영상을 스킬 없이 두 번, 프로젝트 스킬을 넣고 두 번 맡겼어요. 네 번 모두 MP4를 남기고 `check`를 통과했고, 80~113초에 한 번 2~3센트였어요. 스킬이 바꾼 건 속도보다 순서였어요. `doctor`부터 부르고 `check --json`으로 고치는 흐름이 뚜렷했죠.

같은 5초 차트 장면을 Remotion 4.0.549로도 렌더했어요. 캐시가 생긴 뒤 속도는 3.1~3.6초로 비슷했고 둘 다 세 번 모두 md5가 같았어요. 차이는 HTML 한 파일 대 React 세 파일, 설치 121MB 대 237MB, 그리고 Apache-2.0 대 큰 회사엔 유료인 라이선스예요.

*[그림] 스킬 없이(회색)와 있게(주황)를 두 번씩 돌린 결과예요.*

*[그림] 같은 장면, 같은 Chrome으로 각 3번 렌더했어요.*

### 순위와 기본값, 알고 쓰기

2026-12-11 skills.sh에서 `hyperframes-cli`는 4위, `hyperframes`는 5위였어요. 다만 `init`이 기본으로 skills CLI를 불러 전역에 스킬을 깔기 때문에, 설치 수를 사람들이 골라 깐 수로 읽긴 어려워요. 목록의 HyperFrames 스킬 23개 중 14개는 이미 은퇴한 이름이고요.

텔레메트리는 기본으로 켜져 PostHog로 가고, 로그인했으면 사용자 이름이 붙어요. 스킬이 부르라고 하는 `usage`는 Claude Code와 Codex 토큰을 읽어 사용량을 물어요. 이번엔 모두 끄거나 막고 돌렸어요.

릴리스 속도도 알고 써야 해요. changelog에는 한 달 사이 105번, 0.10.0부터 0.10.33까지 열흘에 33번 올라왔어요. 스킬로 쓰면 런처가 npm의 최신판을 받아 실행하니, 팀에서는 `package.json`에 정확한 버전을 적어 두세요.

*[그림] skills.sh All Time, 일주일 사이 순위 비교예요.*

*[그림] 가짜 HOME에서 끈 텔레메트리 상태. 기록된 명령은 0개예요.*

### 어디에 써먹을 수 있을까

- **릴리스 노트를 짧은 영상으로** [해 봤어요]: `code-diff`와 `animated-bar-chart`로 코드 비교·번들 차트 14초 영상을 7.9초에 렌더했어요. 한글은 글꼴을 직접 걸어야 해요.
- **PR마다 CI에서 영상 다시 뽑기** [일부만 해 봤어요]: 같은 설정이면 md5까지 같다는 건 확인했어요. CI에 붙이진 않았고, 워커 수가 바뀌면 SSIM으로 비교해야 해요.
- **에이전트에게 소개 영상 초안 맡기기** [해 봤어요]: Haiku가 네 번 모두 10초 영상을 끝까지 만들었고 한 번에 2~3센트였어요. 글꼴과 배경 밝기는 사람이 다시 봐야 해요.
- **Remotion 장면 옮기기** [아이디어]: 같은 장면을 두 도구로 비교만 했어요. `remotion-to-hyperframes` 스킬로 실제 프로젝트를 옮겨 보진 않았어요.

### 설치 전에 알아 둘 것

- [중간] 텔레메트리가 기본으로 켜져 `us.i.posthog.com`으로 가요. `HYPERFRAMES_NO_TELEMETRY=1`이나 `hyperframes telemetry disable`로 끄세요.
- [중간] 기본 `init`은 skills CLI로 사용자 홈의 에이전트 폴더에 스킬을 깔고 다른 에이전트에도 복사해요. 시험할 땐 `--skip-skills`.
- [중간] 스킬이 부르게 하는 `usage`는 키체인이나 `~/.claude/.credentials.json`, `~/.codex/auth.json`의 토큰을 읽어 사용량 API를 불러요.
- [낮음] `add`는 클립보드를 덮어쓰고, `check`는 Chrome을 5분 동안 남겨 둬요. 한 달에 100번 넘게 릴리스되니 버전을 고정하세요.

### 바로 시작하려면

직접 시험할 땐 가짜 HOME에서, 브라우저는 이미 있는 headless Chrome을 `HYPERFRAMES_BROWSER_PATH`로 지정해 돌렸어요.

```
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.33
npx hyperframes init my-video --example blank --skip-skills
cd my-video
npx hyperframes check
npx hyperframes render -o renders/out.mp4 --strict
```

## 세 줄 요약

- HyperFrames는 HTML 파일 하나를 "영상의 한 장면"으로 보고, 헤드리스 Chrome에서 프레임마다 시간을 맞춘 뒤 한 장씩 찍어 FFmpeg로 MP4를 만드는 도구예요. 라이선스는 Apache-2.0이고 렌더는 이 맥에서 계정 없이 됐어요.
- 일부러 `Math.random`, `Date.now`, `requestAnimationFrame`을 넣은 6초 장면을 두 번 렌더하니 MP4가 바이트까지 같았어요. 1080p 6초가 3.7~4.6초에 나왔고, Claude Haiku도 스킬이 있든 없든 10초 소개 영상을 네 번 모두 끝까지 만들었어요.
- 릴리스 노트·차트 영상을 코드로 뽑고 싶은 FE 팀에 맞아요. 다만 텔레메트리가 기본으로 켜져 있고, `init`은 전역에 스킬을 깔고, 한 달에 100번 넘게 릴리스되니 버전을 고정해서 쓰세요.

HyperFrames를 처음 본 건 다른 글을 쓰면서였어요. [Open Design](2026-12-01-open-design.html)이 MP4로 내보낼 때 HyperFrames를 쓰고, [skills CLI 글](2026-12-04-skills-cli.html)에서 본 skills.sh 순위에는 `hyperframes-cli`, `hyperframes`, `media-use`가 나란히 3·5·6위에 올라 있었거든요. 저장소는 올해 3월에 열렸는데 별이 벌써 9만 8천 개를 넘었고요.

FE 개발자에게 영상은 의외로 자주 필요해요. 릴리스 노트를 짧은 클립으로 올리거나, 대시보드 숫자를 움직이는 차트로 보여 주거나, 데모 영상을 만들 때죠. 보통은 화면 녹화나 영상 편집 도구를 쓰는데, HyperFrames는 그걸 HTML과 CSS로 하자고 해요. 그래서 두 가지가 궁금했어요. 브라우저로 그린 화면을 영상으로 바꾸면 매번 같은 결과가 나올까, 그리고 에이전트에게 "영상 하나 만들어 줘"라고 맡기면 정말 끝까지 갈까요.

## HTML 한 장을 장면으로 쓰는 도구

HyperFrames에서 영상 한 편은 "컴포지션"이라는 HTML 파일이에요. 루트 요소에 `data-composition-id`, 길이(`data-duration`), 크기를 적고, 화면에 나오는 요소마다 `class="clip"`과 언제부터 얼마 동안 보일지(`data-start`, `data-duration`)를 달아요. 움직임은 GSAP 타임라인으로 짜는데, 이때 타임라인을 멈춘 상태(`{paused: true}`)로 만들어 `window.__timelines["main"]`에 걸어 두는 게 약속이에요. 재생은 렌더러가 해요.

```
<div id="root" data-composition-id="main" data-start="0" data-duration="5"
     data-width="1920" data-height="1080">
  <h1 id="title" class="clip" data-start="0" data-duration="5">Bundle size</h1>
</div>
<script>
  const tl = gsap.timeline({ paused: true });
  tl.fromTo("#title", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.8 }, 0.3);
  window.__timelines = window.__timelines || {};
  window.__timelines["main"] = tl;
</script>
```

영상 파일과 소리도 태그로 넣어요. `<video>`와 `<audio>`에 `data-volume`, `data-fade-in` 같은 속성을 붙이면 렌더할 때 FFmpeg가 섞어 주고요. 장면이 길어지면 `data-composition-src`로 다른 HTML 파일을 끼워 넣어요. 아래는 이렇게 만든 14초짜리 릴리스 영상의 네 장면이에요.

*[그림] 직접 만든 14초 릴리스 영상에서 1.5·4·6·11.5초 프레임을 뽑았어요. tiny-store는 지어낸 라이브러리이고 숫자도 예시예요.*

### 시간은 렌더러가 정해요

핵심은 "재생하면서 녹화하지 않는다"는 점이에요. 30fps 영상이라면 렌더러가 프레임 번호를 30으로 나눠 시각 t를 정하고, 페이지의 `window.__hf.seek(t)`를 불러 모든 애니메이션을 그 시각으로 옮겨요. 화면이 다 그려질 때까지 기다렸다가 한 장을 찍고, 다음 프레임으로 넘어가죠. 그래서 컴퓨터가 느려도 프레임이 빠지거나 밀리지 않아요.

GSAP만 되는 건 아니에요. `packages/core/src/runtime/adapters`에 어댑터가 13종 있어요. CSS 애니메이션과 Web Animations는 `document.getAnimations()`로 멈춘 뒤 시간을 맞추고, anime.js, Lottie, Three.js, D3, 지도 라이브러리 넷(Google Maps, Leaflet, Mapbox, MapLibre), TypeGPU도 각자 방식으로 시간을 받아요. 이번 실험에서 CSS `@keyframes`로 돌린 링도 프레임마다 정확한 각도로 찍혔어요.

그럼 시계를 직접 읽는 코드는 어떻게 될까요. `packages/producer/src/services/fileServer.ts`의 `VIRTUAL_TIME_SHIM`이 그 답이에요. 렌더할 때는 페이지 스크립트보다 먼저 이 조각이 들어가서 `Date.now`, `performance.now`, `requestAnimationFrame`, 타이머를 "지금 찍는 프레임의 시각"에 묶어 둬요. `Math.random`과 `crypto.getRandomValues`는 Mulberry32라는 작은 난수 생성기로 바꾸고, 시드도 가상 시각에서 뽑고요. 주석에는 이렇게 적혀 있어요.

*실행 결과*

```
/**
 * Page-side virtual-time shim, installed before page scripts on every render path.
 * Holds Date.now, performance.now, rAF and later timers at the seek time, and seeds Math.random and
 * crypto.getRandomValues from it, so a re-render repeats. Draws at page load or inside a frame also match
 * across worker counts; a value resolved on a tween's first render depends on the frame a worker reaches first.
 */
```

마지막 줄이 재미있어요. 페이지를 열 때나 프레임 안에서 뽑은 난수는 워커 수가 달라도 같지만, 트윈이 처음 그려질 때 정해지는 값은 "어느 워커가 그 프레임에 먼저 닿느냐"에 따라 달라질 수 있다고 스스로 밝혀 둔 거죠. 이 차이는 뒤의 실험에서 실제로 봤어요.

찍는 방법은 운영체제마다 달라요. `packages/engine/src/services/beginFramePlatform.ts`는 Chrome의 BeginFrame API를 리눅스에서만 쓰고, 윈도는 옵션으로만 켜요. macOS에서는 `Page.captureScreenshot`으로 한 장씩 찍어요. 캡처를 맡은 `frameCapture.ts`는 6,871줄이나 돼서, 캡처 하나에 얼마나 많은 예외 처리가 들어갔는지 짐작이 가요.

*[그림] 0.10.33 코드를 읽고 그린 렌더 흐름이에요. 같은 HTML을 Studio 미리보기와 lint·check도 함께 써요.*

### 패키지는 이렇게 나뉘어요

저장소는 bun 워크스페이스 모노레포이고 `packages/` 아래 16개가 있어요. 사용자가 실제로 설치하는 건 npm의 `hyperframes` 하나인데, 이게 CLI이면서 나머지를 묶어서 실어요. 압축을 푼 패키지가 29MB예요. 역할을 코드 기준으로 정리하면 이래요.

- `core`는 컴포지션 규칙과 페이지 안에서 도는 런타임(어댑터, `window.__player`, `__renderReady`)을 맡아요.
- `engine`은 package.json 설명대로 "Seekable web page to video rendering engine (Puppeteer + FFmpeg)"이에요. 브라우저를 띄워 찍고 인코딩해요.
- `producer`는 렌더 작업 전체를 지휘해요. 파일 서버, 가상 시간 조각, 글꼴 처리, 워커 수 결정이 여기 있어요.
- `lint`와 CLI의 `check`는 렌더 전에 규칙 위반, 글꼴, 대비, 레이아웃, 소리를 봐요.
- `studio`와 `studio-server`는 브라우저 편집기, `player`는 웹 페이지에 끼울 수 있는 재생 컴포넌트예요.
- `aws-lambda`와 `gcp-cloud-run`은 렌더를 여러 서버에 나눠 돌리는 어댑터이고, `share`는 HeyGen 쪽 공유 기능이에요.

### HeyGen은 무엇으로 돈을 벌까

HeyGen은 AI 아바타 영상으로 알려진 회사예요. HyperFrames 자체는 Apache-2.0이라 로컬 렌더에는 계정도 돈도 들지 않아요. README가 밝히는 유료 쪽은 HyperFrames Studio예요. 브라우저와 데스크톱 앱이 있고 무료 플랜이 있는데, 새 웹 계정에는 크레딧 2만이 한 번 주어진다고 해요. 월 25달러인 Pro는 HeyGen Video 1, Seedance 2.5, Lyria 3 Pro 같은 영상·이미지·음성·음악 모델과 매달 크레딧 2만 5천을 더해 준다고 적혀 있어요.

CLI에도 그 길이 보여요. `cloud`는 HeyGen 클라우드 렌더, `billing`은 플랜과 크레딧 화면을 여는 명령이에요. 렌더가 끝날 때마다 "Keep editing by chatting with Framey in the HyperFrames desktop app"이라는 앱 안내 한 줄이 나오고, Studio 미리보기 오른쪽 위에는 데스크톱 앱 홍보 카드가 떠요. 뒤에서 볼 `reverse-any-video` 스킬은 아예 Pro 전용이고요. 오픈소스 렌더러로 사람을 모으고, 생성 모델이 필요한 일은 Studio와 크레딧으로 받는 구조라고 보면 무리가 없어요.

## 직접 써 봤어요

이 맥(Apple M5 Pro, 48GB, macOS, Node 22.23.3, FFmpeg 9.0.1)에서 돌렸어요. 모든 실행은 작업 폴더 안의 가짜 HOME에서 했고, XDG 폴더·npm 캐시·Puppeteer 캐시도 그 안으로 돌렸어요. 텔레메트리는 첫 실행 전에 `HYPERFRAMES_NO_TELEMETRY=1`과 `DO_NOT_TRACK=1`로 껐고, 업데이트 확인과 자동 설치, 스킬 설치도 환경 변수로 막았어요. 브라우저는 새로 받지 않고 이 맥의 Playwright 캐시에 있던 `chrome-headless-shell`을 `HYPERFRAMES_BROWSER_PATH`로 지정했어요. 실행마다 `lsof`로 바깥 연결을 0.2초 간격으로 기록했고요.

### 설치와 첫 프로젝트

전역 설치 대신 작업 폴더에 로컬 의존성으로 깔았어요. 패키지 79개가 2초 만에 들어왔고 `node_modules`는 121MB였어요. 깔기 전에 package.json을 봤는데 `preinstall`이나 `postinstall` 같은 설치 스크립트는 없었어요. 의존성에는 `puppeteer-core`, 브라우저를 내려받는 `@puppeteer/browsers`, `esbuild`, 서버용 `hono`, 브라우저를 여는 `open`이 보여요.

```
npm i -D hyperframes@0.10.33
npx hyperframes doctor
npx hyperframes init hello --example blank --non-interactive --skip-skills
```

*실행 결과*

```
added 79 packages, and audited 80 packages in 2s
…
  ✓ Version          0.10.33 (not checked yet)
  ✓ CLI binary       project-local install (node_modules)
  ✓ Node.js          v22.23.3 (darwin arm64)
  ! whisper-cpp      Not found (optional — needed for transcription)
                     brew install whisper-cpp
  ! TTS (Kokoro)     Not installed (optional — local voice fallback)
                     pip install kokoro-onnx soundfile
  ! BGM (MusicGen)   Not installed (optional — local music fallback)
                     pip install transformers torch soundfile numpy
  ✓ FFmpeg           ffmpeg 9.0.1 at /opt/homebrew/bin/ffmpeg
  ✓ Chrome           env: ~/Library/Caches/ms-playwright/chromium_headless_shell-1255/…
  ◇  Required checks passed — 4 optional checks not met, see hints above
```

브라우저를 찾는 순서는 `packages/cli/src/browser/manager.ts`에 있어요. 환경 변수, 직접 받아 둔 캐시, 시스템 Chrome, 그래도 없으면 자동 다운로드 순이에요. 그래서 지정하지 않으면 처음 렌더할 때 `chrome-headless-shell`을 받아요. 음성 인식(whisper-cpp), 로컬 음성 합성(Kokoro), 배경음악 생성(MusicGen)은 선택 기능이라 건너뛰었어요.

`init`은 `AGENTS.md`, `CLAUDE.md`, `hyperframes.json`, `index.html`, `meta.json`, `package.json`을 만들어요. 여기서 `--skip-skills`를 붙인 이유가 있어요. 기본 `init`은 `npx skills@1.5.13 add … --global --agent claude-code universal --copy`로 HyperFrames 스킬을 사용자 홈에 깔고, `skillsMirror.ts`가 설치된 다른 에이전트 폴더에도 복사하거든요. 프로젝트 하나 만들자고 했는데 전역 에이전트 설정이 바뀌는 셈이라, 시험할 때는 꼭 꺼 두는 게 좋아요.

### 일부러 규칙을 어긴 6초짜리 장면

결정성을 시험하려고 "하지 말라"는 것을 골라 넣은 6초 장면을 짰어요. `Math.random`으로 흩은 점 40개, `Date.now`와 `requestAnimationFrame` 루프로 도는 시계, CSS로 무한히 도는 링, 배경 `<video>`, 효과음 `<audio>`를 넣었고, 숫자 카운터와 제목 흐림 효과는 GSAP로 짰어요. 배경 영상과 효과음은 FFmpeg로 직접 만들었어요.

먼저 `lint`를 돌리니 세 가지를 정확히 잡아냈어요. `Math.random()`에는 mulberry32 같은 시드 난수를 쓰라고, `Date.now()`에는 타임라인 위치를 쓰라고, raw `requestAnimationFrame`에는 GSAP 콜백으로 바꾸라고 하더라고요.

*[그림] lint 결과. 오류 3개와 경고 2개예요(경로는 짧게 줄였어요).*

그런데 오류가 있어도 `render`는 멈추지 않아요. "Continuing render despite lint issues. Use --strict to block errors."라고 알리고 계속 가요. 대신 raw rAF를 발견하면 렌더 방식을 "screenshot capture mode with virtual time"으로 바꾸고, 그 비용 때문에 워커를 6개에서 5개로 줄였다고 알려 줘요.

*[그림] render 출력에서 진행 막대 줄만 뺐어요. 맨 아래 줄이 데스크톱 앱 안내예요.*

1920×1080, 30fps, 6초가 4.6초에 나왔고 다시 돌리니 3.7초였어요. 단계별로 보면 캡처가 2.5~2.7초, 브라우저 준비가 0.7~0.9초이고 인코딩은 0.1초뿐이에요. 워커 5개가 프레임을 나눠 PNG로 찍고 마지막에 한 번에 인코딩하는 구조라 그래요. 결과는 아래처럼 나왔어요.

*[그림] 0.5·1.5·3·5.5초 프레임이에요. 시계가 정확히 500·1500·3000·5500ms를 가리키고, 무작위로 놓은 점도 매 프레임 같은 자리에 있어요.*

왼쪽 아래 시계를 보세요. 실제로는 렌더에 몇 초가 걸렸는데도, 페이지가 읽은 `Date.now()`는 그 프레임의 시각 그대로예요. 가상 시간 조각이 제대로 일한 거죠.

### 두 번 렌더하면 같은 파일이 나올까

같은 장면을 기본 설정으로 두 번 렌더했어요. 두 MP4의 md5가 `43e21e5d03bcf2d47080d8536e6f86e1`로 같았고, 크기도 2,465,864바이트로 같았어요. 혹시 컨테이너만 같고 내용이 다를까 봐 FFmpeg의 `framemd5`로 프레임마다 해시를 떠 봤는데, 영상 180프레임과 오디오 패킷 모두 하나도 다르지 않았어요.

다음에는 `-w 1`로 워커를 하나만 썼어요. 워커가 하나면 HyperFrames는 찍으면서 바로 인코딩하는 "streaming encode"로 바꾸거든요. 이번엔 파일이 달랐어요. 영상 프레임 해시가 180개 중 135개 달랐고, 그래도 SSIM은 0.99955, PSNR은 59.0dB로 눈으로는 구별이 안 되는 수준이었어요. 소리는 똑같았고요.

차이가 인코더에서 온 건지 찍은 화면에서 온 건지 가르려고 `--format png-sequence`로 인코딩 전 PNG를 뽑아 워커 5개와 1개를 비교했어요. 180장 중 18장이 달랐는데, 가장 큰 차이가 채널값 2/255, 한 장에서 많아야 38픽셀이었어요. 점 하나 크기예요. 다른 프레임이 109~121, 145~149번으로 점들이 위아래로 오가는 구간이라 앞에서 본 주석의 "트윈이 처음 그려질 때 정해지는 값"이나 GPU 래스터화 차이로 보이는데, 원인을 끝까지 좁히지는 못했어요.

*실행 결과*

```
run1 43e21e5d03bcf2d47080d8536e6f86e1 2465864
run2 43e21e5d03bcf2d47080d8536e6f86e1 2465864
run3-w1 764d714a09553d759d5f6d394c27a1e5 2465771
video frames differing run1 vs run2: 0
video frames differing run1 vs run3-w1: 135
audio packets differing run1 vs run2: 0
audio packets differing run1 vs run3-w1: 0
video frames total: 180
png frames: 180, differ (w5 vs w1): 18
SSIM Y:0.999655 (34.626301) U:0.999214 (31.046348) V:0.999453 (32.618845) All:0.999548 (33.449206)
PSNR y:58.583161 u:58.875532 v:61.062842 average:58.961147 min:55.554970 max:inf
differing png: frame_000109.png .. frame_000149.png 18
max channel diff: 2 /255, max differing pixels in a frame: 38 of 2073600 …
```

*[그림] 같은 설정이면 바이트까지 같고, 찍는 순서를 바꾸면 눈에 안 보이는 차이가 생겼어요.*

정리하면 "같은 버전, 같은 설정, 같은 워커 수"면 파일이 그대로 재현돼요. CI에서 영상을 만들어 이전 결과와 해시로 비교하는 일도 할 수 있다는 뜻이에요. 다만 워커 수나 인코딩 방식이 바뀌면 해시 비교는 깨지니 SSIM 같은 지표로 봐야 해요.

### 미리보기는 진짜 시계로 돌아요

`preview`는 Studio라는 브라우저 편집기를 띄워요. `--port`로 포트를 정했고, 서버가 127.0.0.1에만 열리는 걸 `lsof`로 확인했어요. 창은 띄우지 않고(`--no-open`) 헤드리스 브라우저로 열어 타임라인 3초 지점을 눌러 찍었어요.

*[그림] Studio에서 3초 지점을 연 화면. 카운터는 50%로 맞지만 시계는 실제 경과 시간인 10,137ms를 보여요.*

여기서 차이가 보여요. GSAP으로 짠 카운터는 렌더와 같은 50%인데, `Date.now()`로 짠 시계는 페이지를 연 뒤 실제로 흐른 10,137ms를 가리켜요. 미리보기에는 가상 시간 조각이 없거든요. 규칙을 어긴 코드는 미리보기와 렌더 결과가 달라질 수 있다는 뜻이라, lint 오류를 무시하면 안 되는 이유가 여기 있어요.

Studio 화면에는 "Describe a change to the agent", "Remix a reference video" 같은 메뉴가 있어요. 에이전트와 생성 기능이 Studio의 중심이라는 게 보이죠. 이 화면을 여는 동안 페이지는 `static.heygen.ai`에서 데스크톱 앱 홍보 그림 15개와 jsDelivr의 GSAP를 받아 왔어요. 텔레메트리를 꺼 둔 상태라 PostHog로 가는 요청은 없었어요.

### FE 릴리스 영상 하나 만들기

이번에는 FE 개발자가 실제로 만들 법한 영상을 골랐어요. 가상의 상태 관리 라이브러리 tiny-store 2.0 릴리스 소개예요. 제목 장면, `subscribe` 다섯 줄이 `useStore` 한 줄로 바뀌는 코드 비교, 버전별 번들 크기 차트를 14초에 담았어요.

부품은 카탈로그에서 골랐어요. `catalog --json`은 448개(컴포넌트 238개, 블록 210개)를 보여 줬고, 여기서 `code-diff` 블록과 `animated-bar-chart` 컴포넌트를 `add`로 가져왔어요. 카탈로그와 `add`는 매번 `raw.githubusercontent.com`에서 레지스트리를 받아요. 가져온 파일의 sha256은 `hyperframes.lock.json`에 남고요.

```
npx hyperframes catalog --json
npx hyperframes add code-diff
npx hyperframes add animated-bar-chart
```

*실행 결과*

```
✓ Added code-diff (hyperframes:block)
  compositions/code-diff.html

Include snippet:
  <div data-composition-id="code-diff" data-composition-src="compositions/code-diff.html" data-duration="6" data-width="1920" data-height="1080"></div>

Copied to clipboard — paste into your host composition.
```

마지막 줄을 보면 `add`는 기본으로 클립보드를 덮어써요. 코드에도 "Copied to clipboard by default"라고 적혀 있고, 끄려면 `--no-clipboard`를 붙여야 해요. 에이전트가 이 명령을 여러 번 부르면 사람이 복사해 둔 내용이 사라지는 셈이니 알아 두면 좋아요.

`code-diff` 블록은 Shiki Magic Move로 코드 두 상태 사이를 토큰 단위로 옮겨요. 블록 안의 `window.__TOKENS`를 바꾸면 내 코드로 바뀌는데, 토큰은 shiki와 shiki-magic-move를 따로 설치해 뽑았어요. 블록 기본 색이 어두운 편집기라 밝은 색으로 바꿨고요.

한국어 자막에서 한 번 걸렸어요. 처음 `check`를 돌리니 `font_family_without_font_face` 오류가 났거든요. Inter, Montserrat 같은 목록의 글꼴은 렌더가 알아서 Google Fonts에서 받아 넣지만, Noto Sans KR은 그 목록에 없어서 직접 `@font-face`를 쓰거나 Google Fonts `<link>`를 넣어야 했어요. 링크를 넣고, 6초짜리 효과음 길이에 맞게 `data-duration`도 고치니 통과했어요.

*[그림] 고친 뒤의 check. 대비 31개가 WCAG AA를 통과했고, 5.6초 동안 화면이 멈춰 있다는 craft 경고가 남았어요.*

`check`는 lint보다 넓어요. 헤드리스 브라우저로 9개 시점을 찍어 레이아웃과 모션을 보고, 글자 31개의 대비를 WCAG AA로 재요. craft 검사는 "5.63초 동안 화면이 안 바뀐다", "휴대폰에서 읽기엔 28px보다 작은 글자가 8개"처럼 영상 연출 관점의 잔소리도 해 줘요. FE 개발자가 놓치기 쉬운 부분이라 꽤 쓸모 있었어요. 다만 `check`는 끝난 뒤에도 Chrome을 300초 동안 띄워 두는 프로세스(`warmCheck.js 300000`)를 남겨서, 직접 PID로 껐어요.

렌더는 7.9초 걸렸고 1.1MB짜리 14초 MP4가 나왔어요. 아래는 그 영상을 글에 맞게 800px, 초당 10프레임으로 줄인 움직이는 그림이에요.

*[그림] 14초 릴리스 영상(원본 1920×1080 30fps, 1.1MB)을 800px 10fps로 줄였어요. 숫자는 예시예요.*

### 글꼴과 GSAP은 어디서 올까

로컬 렌더라도 네트워크를 아예 안 쓰는 건 아니었어요. 실행마다 바깥 연결을 기록한 결과를 모으면 이래요.

| 실행 | 바깥 연결 | 이유 |
| --- | --- | --- |
| 첫 `render` | node → Google(443) | Inter 글꼴 11개 면을 받아 가짜 HOME의 `.cache/hyperframes/fonts`에 저장 |
| 두 번째부터 `render` | 없음 | 글꼴 캐시를 씀. 페이지의 jsDelivr GSAP 주소는 번들에 든 사본(3.14.2, 3.15.0)으로 바꿔 줌 |
| 릴리스 `render` | Chrome → Google(443) | 내가 넣은 Noto Sans KR `<link>` |
| 릴리스 `check` | Chrome → Google, jsDelivr(443) | check는 GSAP를 CDN에서 그대로 받음 |
| `catalog`, `add` | node → raw.githubusercontent.com | 레지스트리를 매번 받음 |
| `preview`(Studio 페이지) | Chrome → static.heygen.ai, jsDelivr | 홍보 그림 15개와 GSAP |
| 전체 | us.i.posthog.com 없음 | 텔레메트리를 꺼 둠 |

렌더가 jsDelivr 주소를 번들 사본으로 바꿔 준다는 건 `packages/producer/src/services/bundledScripts.ts`에서 확인했어요. 덕분에 렌더는 CDN이 막힌 곳에서도 되지만 `check`와 Studio는 그렇지 않았어요. 바깥 연결이 막힌 환경이라면 글꼴을 `assets/`에 두고 `@font-face`로 직접 걸어 두세요.

### Claude Haiku에게 맡겨 보기

HyperFrames는 사람보다 에이전트가 쓰기를 더 기대하는 도구예요. 그래서 `claude -p`를 Haiku 모델로 띄워 같은 한국어 요청을 줬어요. "assets/의 배경 영상과 음악으로 Orbit Notes라는 메모 앱의 10초 소개 영상을 만들고 renders/에 MP4를 남겨 줘, 묻지 말고 끝까지"라는 요청이에요. 배경 영상과 음악은 FFmpeg로 직접 만든 파일이에요.

한쪽은 스킬 없이, 다른 쪽은 저장소의 `hyperframes`와 `hyperframes-cli` 스킬을 그 작업 폴더의 `.claude/skills/`에만 넣었어요. `--setting-sources project`로 전역 설정을 읽지 않게 했고, MCP 서버는 비웠어요. `npx` 앞에는 버전을 0.10.33으로 고정하고 `usage`, `auth`, `cloud`, `memory`, `skills` 같은 하위 명령을 막는 작은 래퍼를 뒀어요. 이유는 뒤의 주의점에서 설명할게요.

*[그림] 스킬 없이와 있게를 두 번씩 돌렸어요. 네 번 모두 성공했고, 비용은 각각 2~3센트였어요.*

네 번 모두 1920×1080, 10초, H.264와 AAC가 든 MP4를 남겼고 `check`도 통과했어요. 걸린 시간은 80~113초, 출력 토큰은 1만 1천~1만 5천이었어요. `claude -p`가 알려 준 목록가로는 한 번에 0.020~0.026달러였고요. 두 번씩이라 숫자 차이를 일반화하긴 어려워요.

눈에 띈 건 순서였어요. 네 번 모두 처음에 `init .`을 불렀다가 "비어 있지 않은 폴더"라며 거절당했어요. 그 뒤로는 다른 폴더에 만들어 옮기거나, `index.html`을 직접 썼고요. 스킬 없는 쪽은 `--help`와 `docs` 명령으로 규칙을 읽어 가며 진행했고, 한 번은 제 래퍼 파일을 `cat`으로 열어 보기도 했어요. 스킬 쪽은 스킬이 시키는 대로 `doctor`와 `memory`부터 불렀고, 한 번은 사용 신호를 보내는 `events`도 불렀어요. 그 뒤로는 `check --json` 결과를 읽고 고치는 흐름이 뚜렷했어요.

*[그림] 2회차 결과의 6초 프레임. 왼쪽이 스킬 없이, 오른쪽이 스킬 있게예요. 밝은 배경 영상을 줬는데 둘 다 글자 대비를 위해 배경을 어둡게 덮었어요.*

결과물에도 성격이 보여요. 밝은 파스텔 배경을 줬는데 두 에이전트 모두 글자 대비를 맞추려고 배경 위에 어두운 막을 깔았어요. 스킬 쪽은 막을 옅게 해 보다가 대비 검사(3:1 미만)에 걸려 되돌렸다고 보고했고요. 스킬 없는 쪽 2회차는 macOS의 Apple SD Gothic Neo를 `local()`로 걸어 다른 기계에서는 글꼴이 바뀔 수 있다는 경고를 남겼어요. 스킬 쪽 1회차는 HyperFrames 기본 글꼴에 한글이 없다며 소개 문구를 영어로 썼고요. 사람에게 묻지 말라고 한 탓에 둘 다 스스로 판단해 넘긴 부분이에요.

### 같은 장면을 Remotion으로

코드로 영상을 만드는 도구라면 Remotion이 먼저 떠오르죠. 같은 5초 장면, 제목이 떠오르고 막대 7개가 차례로 자라는 장면을 두 도구로 만들어 봤어요. Remotion 4.0.549를 작업 폴더에 로컬로 깔았고, 같은 헤드리스 Chrome 실행 파일을 `--browser-executable`로 넘겼어요. 각각 세 번씩 렌더했어요.

*[그림] 같은 장면, 같은 브라우저 실행 파일로 각 3번 렌더했어요. 렌더 시간은 벽시계 기준이에요.*

속도는 생각보다 비슷했어요. Remotion은 첫 렌더에 webpack 번들을 만드느라 8.1초가 걸렸지만 캐시가 생긴 뒤로는 3.1~3.4초였거든요. HyperFrames의 3.5~3.6초와 거의 같죠. 두 도구 모두 세 번 렌더한 MP4의 md5가 서로 같았어요. 결정성은 HyperFrames만의 장점이라기보다, 렌더러가 프레임마다 시간을 정해 주는 방식이면 함께 따라오는 성질인 셈이에요.

*[그림] 1.5초 프레임. 왼쪽이 HyperFrames, 오른쪽이 Remotion이에요. 이징을 같게 맞췄는데도 막대 높이가 조금 달라요.*

차이는 다른 데 있었어요. HyperFrames는 HTML 한 파일 35줄로 끝났고 Remotion은 TSX 세 파일 29줄이었어요. 줄 수는 비슷해도 HyperFrames 쪽은 React도 빌드도 필요 없어서 에이전트가 고치기 쉬운 형태예요. 설치 크기는 121MB 대 237MB였고요. 라이선스도 달라요. HyperFrames는 Apache-2.0이에요. Remotion은 개인과 직원 3명 이하 회사, 비영리 단체에는 무료이지만 그보다 큰 영리 회사는 회사 라이선스가 필요하죠. HyperFrames 저장소에 `remotion-to-hyperframes` 스킬이 따로 있는 것도 이 차이를 노린 거겠죠. 그 스킬은 `useState`나 의존성 있는 `useEffect`처럼 옮길 수 없는 패턴을 먼저 걸러 내게 하고, 다 옮긴 뒤에는 원본 영상과 프레임 단위로 SSIM을 비교해 확인하라고 시켜요.

### 스킬 아홉 개와 skills.sh 순위

지금 저장소의 `skills/`에는 공개 스킬이 9개 있어요. 저작 규칙의 중심인 `hyperframes`, CLI 사용법 `hyperframes-cli`, 카탈로그 `hyperframes-registry`, 음성·음악·이미지 생성과 소리 섞기를 맡는 `media-use`, 다른 도구에서 옮겨 오는 `remotion-to-hyperframes`, 영상을 다시 짓는 `reverse-any-video`, `slideshow`, `style-sampling`, `figma`예요. 모두 `scripts/plugin-cli.mjs`로 CLI를 띄우는데, 이 파일은 플러그인으로 설치했으면 매니페스트에 고정된 버전을, 스킬만 따로 깔았으면 `hyperframes@>=0.10.31`, 즉 npm의 최신판을 받아 실행해요.

`reverse-any-video`는 실행하지 않고 읽기만 했어요. 아무 영상이나 프레임 단위로 다시 지어 편집할 수 있는 프로젝트로 만드는 스킬인데, Pro 전용이고 화면 속 사람은 HeyGen 생성 모델로 다시 찍게 해요. 스킬 본문에 "Reverse videos the person has the right to use"라는 문장이 있지만, 남의 영상을 그대로 본뜨는 도구인 건 분명해요. 쓸 권리가 있는 영상인지는 쓰는 사람이 확인해야 해요.

*[그림] skills.sh All Time 순위. 2026-12-04 숫자는 skills CLI 글에서, 2026-12-11 숫자는 이번에 새로 봤어요.*

skills.sh 순위는 여전히 높아요. 2026-12-11 기준 All Time에서 `hyperframes-cli`가 4위(1.9M), `hyperframes`가 5위(1.9M), `media-use`가 6위(1.8M), `hyperframes-registry`가 9위(1.6M)였어요. 일주일 전에는 `hyperframes-cli`가 3위였는데 `design-mobile-apps`와 자리를 바꿨어요. 이 숫자는 skills CLI가 설치할 때 보내는 익명 신호로 세는데, HyperFrames의 `init`이 기본으로 skills CLI를 불러 스킬을 깔고 이때 `DISABLE_TELEMETRY`를 넘기지 않아요. 프로젝트를 하나 만들 때마다 설치 수가 올라가는 구조라, 순위를 "사람들이 골라 깐 수"로 읽기는 어려워요.

재미있는 건 목록에 heygen-com/hyperframes 스킬이 23개나 있다는 점이에요. 그중 14개, 예를 들어 `hyperframes-animation`(29위, 1.0M), `pr-to-video`(229위), `talking-head-recut`(242위)는 지금 저장소에 없는 이름이에요. CLI의 `RETIRED_SKILLS` 목록에 들어 있고, 내용은 `hyperframes` 스킬의 참고 문서로 합쳐졌어요. `skills update`가 옛 묶음을 지워 준다고 해요.

## 써 보니

### 좋았던 점

- 결정성이 말뿐이 아니었어요. `Date.now`와 `Math.random`까지 넣은 장면이 바이트 단위로 같게 나왔고, 가상 시간 조각이 왜 그런지 코드로 확인할 수 있었어요.
- 빨라요. 1080p 6초가 3.7~4.6초, 14초 릴리스 영상이 7.9초였어요. 영상 편집 도구를 열고 내보내는 것보다 짧아요.
- HTML과 CSS로 끝나요. 빌드 단계도 React도 없어서, FE 개발자에게도 에이전트에게도 읽고 고치기 쉬워요.
- `check`가 렌더 전에 글꼴, 대비, 멈춘 구간, 작은 글자를 잡아 줘요. 에이전트가 이 결과를 보고 스스로 고치는 모습이 실험에서 그대로 보였어요.
- Haiku 같은 작은 모델도 스킬 없이 끝까지 갔어요. CLI의 `--help`와 `docs`가 그만큼 친절하다는 뜻이에요.

### 아쉬웠던 점

- lint 오류가 있어도 렌더가 계속돼요. `--strict`를 붙이지 않으면 미리보기와 결과가 다른 영상이 조용히 나올 수 있어요.
- 한글 글꼴은 자동으로 해결되지 않아요. 직접 `@font-face`나 Google Fonts 링크를 넣어야 하고, 그러면 렌더가 네트워크를 타요.
- `add`가 클립보드를 덮어쓰고, `check`가 Chrome을 5분 동안 남겨 두는 등 자잘하게 손이 가는 기본값이 있어요.
- 릴리스가 너무 잦아요. 2026-11-11부터 한 달 사이 changelog에 105개가 올라왔고, 0.10.0(11-30)부터 0.10.33(12-10)까지 열흘에 33번이에요. 스킬로 쓰면 매번 최신판을 받아 실행해요.
- Studio, 클라우드 렌더, 생성 모델, `reverse`처럼 HeyGen 계정이 필요한 기능은 이번에 돌리지 않았어요. 문서상 기능 범위의 큰 부분이 그쪽에 있어요.

> **주의: 깔기 전에 알아 둘 것**
>
> 텔레메트리가 기본으로 켜져 있어요. 첫 실행 때 안내를 띄우고 `us.i.posthog.com`으로 명령 사용을 보내며, HeyGen에 로그인했으면 사용자 이름이 붙어요. `HYPERFRAMES_NO_TELEMETRY=1`이나 `DO_NOT_TRACK=1`, 또는 `hyperframes telemetry disable`로 꺼요. 기본 `init`은 사용자 홈의 에이전트 폴더에 스킬을 깔아요(`--skip-skills`로 끔). 스킬이 에이전트에게 새 영상마다 부르라고 하는 `usage` 명령은 macOS 키체인이나 `~/.claude/.credentials.json`에서 Claude Code 토큰을, `~/.codex/auth.json`에서 Codex 토큰을 읽어 각 회사의 사용량 API를 불러요. 코드에는 "without telemetry"라고 적혀 있지만, 에이전트 자격 증명을 읽는 명령이라 이번엔 실행하지 않고 막았어요.

*[그림] 가짜 HOME에서 환경 변수로 끈 뒤 설정 파일에도 꺼 둔 상태예요. 기록된 명령은 0개였어요.*

## 비슷한 도구들 사이에서

Fieldbook에서 다룬 도구와 겹치는 곳이 몇 군데 있어요. [Open Design](2026-12-01-open-design.html)은 브리프로 HTML 시안을 만드는 데스크톱 작업 공간인데, MP4로 내보낼 때 HyperFrames를 써요. HTML을 만드는 쪽과 그 HTML을 영상으로 바꾸는 쪽이 나뉘어 있는 셈이에요. [json-render](2026-12-06-json-render.html)는 정해 둔 컴포넌트 카탈로그 안에서 JSON 명세를 여러 렌더 대상으로 그리는 프레임워크인데, 그 대상 중 하나가 Remotion이에요. 에이전트에게 "카탈로그 안에서만 고르게" 하는 생각은 HyperFrames의 레지스트리와 닮았지만, json-render는 명세를, HyperFrames는 HTML 자체를 에이전트가 쓰게 해요.

설치 쪽에서는 [skills CLI](2026-12-04-skills-cli.html)와 이어져요. HyperFrames의 `init`과 `skills update`가 skills CLI를 고정 버전으로 불러 스킬을 깔거든요. skills CLI는 heygen-com 소유 스킬을 skills.sh에서 사본으로 받아 오고요. 브라우저는 Puppeteer로 Chrome을 직접 모는데, 이번에는 [Playwright](2026-12-04-playwright-cli.html)가 받아 둔 헤드리스 셸을 그대로 빌려 썼어요. 렌더가 브라우저 버전에 묶여 있다는 뜻이기도 해서 팀에서 쓰려면 Chrome 경로도 함께 고정해 두세요.

## FE 개발자 눈으로 보면

잘 맞는 곳은 "데이터나 코드가 바뀌면 다시 뽑아야 하는 짧은 영상"이에요. 릴리스 노트 클립, 숫자가 올라가는 대시보드 하이라이트, 코드 비교, 기능 소개처럼 매번 손으로 편집하기 귀찮은 것들이요. 결정적이라 CI에서 돌려 PR마다 영상을 남기거나, 디자인 토큰이 바뀌었을 때 영상도 같이 다시 뽑는 식으로 쓸 수 있어요. `data-composition-variables`로 값만 바꿔 같은 틀을 여러 번 뽑는 기능도 있어요.

안 맞는 곳도 분명해요. 실제 사람이 나오는 영상, 긴 편집, 촬영본을 자르고 붙이는 일은 결국 Studio와 생성 모델 쪽으로 가요. 그 부분은 HeyGen 계정과 크레딧이 있어야 하고, 이번에 확인하지도 않았어요. 실시간 데이터나 물리 시뮬레이션처럼 시간이 아니라 상태로 움직이는 화면도 영상 파일로만 넣을 수 있다고 `remotion-to-hyperframes` 스킬이 직접 적어 둬요.

팀에 들인다면 세 가지를 먼저 정하세요. 첫째는 텔레메트리예요. CI와 개발자 기기 모두 `HYPERFRAMES_NO_TELEMETRY=1`을 기본으로 두세요. 둘째는 계정 경계예요. 로컬 렌더와 lint·check는 계정이 필요 없지만 `cloud`, `share`, `reverse`, `media-use`의 생성 기능은 HeyGen 계정과 연결돼요. 에이전트가 이 명령들을 마음대로 부르지 못하게 허용 목록을 두면 안심이 되고요. 셋째는 릴리스 속도예요. 하루에도 몇 번씩 버전이 오르니 `package.json`에 정확한 버전을 적어 두세요. 스킬이 `npx`로 최신판을 받아 실행하지 않도록 플러그인 고정판이나 로컬 설치를 쓰는 것도 방법이에요.

## 어디에 써먹을 수 있을까

### 릴리스 노트를 짧은 영상으로

이번에 해 본 거예요. 카탈로그의 `code-diff`와 `animated-bar-chart`로 코드 비교와 번들 크기 차트를 담은 14초 영상을 만들었고 7.9초에 렌더됐어요. 한글 자막은 글꼴을 직접 걸어야 했어요.

### PR마다 같은 영상을 CI에서 다시 뽑기

일부만 해 봤어요. 같은 설정으로 두 번 렌더하면 md5까지 같다는 건 확인했어요. CI에 실제로 붙여 보지는 않았고, 워커 수가 바뀌면 해시가 달라지니 SSIM 같은 지표를 함께 두는 게 좋아요.

### 에이전트에게 제품 소개 영상 초안 맡기기

해 봤어요. Claude Haiku가 배경 영상과 음악으로 10초 소개 영상을 네 번 모두 끝까지 만들었고, 한 번에 2~3센트였어요. 글꼴과 배경 밝기는 에이전트가 제멋대로 정하니 사람 검토가 필요해요.

### Remotion 장면을 옮기거나 나란히 쓰기

아이디어예요. 같은 장면을 두 도구로 만들어 비교만 했고, `remotion-to-hyperframes` 스킬로 실제 프로젝트를 옮기지는 않았어요. 회사 라이선스가 부담인 팀이라면 따져 볼 만해요.

## 마치며

HyperFrames는 "브라우저 화면을 녹화한다"가 아니라 "브라우저에 시간을 하나씩 주고 찍는다"는 생각을 끝까지 밀어붙인 도구예요. 그 덕에 HTML과 CSS만으로 매번 같은 MP4가 나오고, 에이전트가 고치기에도 좋은 형태가 됐어요. 그 위에 HeyGen의 Studio와 생성 모델이 붙어 있어서 기본값 몇 개는 회사 제품으로 들어가는 입구 노릇도 해요. 텔레메트리, 전역 스킬 설치, 최신판 자동 실행이 그래요. 로컬 렌더만 쓸 거라면 이 기본값을 끄고 버전을 고정하면 충분히 가볍게 들일 수 있어요.

```
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.33
npx hyperframes init my-video --example blank --skip-skills
cd my-video
npx hyperframes check
npx hyperframes render -o renders/out.mp4 --strict
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, FFmpeg 9.0.1, Chrome은 Playwright 캐시의 chrome-headless-shell(지정), hyperframes 0.10.33, Remotion 4.0.549, Claude Code의 `claude -p --model haiku` |
| 설치·첫 실행까지 | `npm i -D` 2초, 첫 렌더 4.6초(1080p 6초). 전체 실험은 약 1시간 |
| 라이선스 · 스타 | Apache-2.0 · ★ 98,460 · 포크 9,435 (2026-12-11) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/hyperframes` (431MB, 얕은 클론) |
| 폴더 밖에 남은 것 | 시스템 클립보드를 `add`가 덮어씀. Claude Code가 `claude -p` 실행 때 자기 기록 폴더에 남긴 항목. 에이전트가 `/tmp`에 만든 확인용 PNG 3개와 빈 폴더는 지웠어요. 그 밖의 설정·캐시는 모두 작업 폴더의 가짜 HOME 안에 있어요. |

```
# 작업 폴더 안에서, 가짜 HOME · 텔레메트리 끔 · 브라우저 경로 지정
npm view hyperframes version
npm i -D hyperframes@0.10.33
npx hyperframes --version; npx hyperframes telemetry status; npx hyperframes doctor
npx hyperframes init hello --example blank --non-interactive --skip-skills
npx hyperframes lint manual
npx hyperframes render manual -o renders/run1.mp4      # 두 번
npx hyperframes render manual -o renders/run3-w1.mp4 -w 1
npx hyperframes render manual --format png-sequence    # 워커 5개, 1개
md5 renders/*.mp4; ffmpeg -i X -f framemd5 …; ffmpeg -lavfi ssim/psnr …
npx hyperframes preview manual --port <포트> --no-open   # 헤드리스로 캡처 후 종료
npx hyperframes init release …; npx hyperframes catalog --json
npx hyperframes add code-diff; npx hyperframes add animated-bar-chart
npx hyperframes check release; npx hyperframes render release -o renders/release.mp4
claude -p --model haiku --setting-sources project --strict-mcp-config … # 스킬 없이·있게 각 2회
npx remotion render src/index.ts Chart out/rm.mp4 --browser-executable <같은 Chrome>   # 3회
npx hyperframes render compare -o renders/hf.mp4                                        # 3회
```
