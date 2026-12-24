---
name: 2026-12-11-hyperframes
description: "원문 글: HyperFrames, HTML로 결정적 영상을 렌더링하는 도구 검증. HeyGen이 공개한 HyperFrames는 HTML, CSS, JS로 구성한 장면을 프레임별 고정 시각으로 캡처해 MP4를 생성하는 도구입니다. 렌더링 재현성과 에이전트 자율 제작 결과를 직접 확인했습니다."
metadata:
  type: "article"
  title: "HyperFrames, HTML로 결정적 영상을 렌더링하는 도구 검증"
  date: "2026-12-11"
  repo: "heygen-com/hyperframes"
  tags: ["AI×FE", "영상", "애니메이션", "에이전트 스킬", "Claude Code"]
  reading_minutes: 35
  byline: "github.com/heygen-com/hyperframes 읽는 데 35분 hyperframes 0.10.33, 커밋 ee94d70"
  human_page: "../../site/2026-12-11-hyperframes.html"
---

# HyperFrames, HTML로 결정적 영상을 렌더링하는 도구 검증

HeyGen이 공개한 HyperFrames는 HTML, CSS, JS로 구성한 장면을 프레임별 고정 시각으로 캡처해 MP4를 생성하는 도구입니다. 렌더링 재현성과 에이전트 자율 제작 결과를 직접 확인했습니다.

## 요약

HTML과 CSS, JS로 작성한 장면을 헤드리스 Chrome에서 프레임별 고정 시각으로 캡처해 FFmpeg로 MP4를 생성하는 도구입니다. 렌더링 재현성과 에이전트 자율 제작 완성도를 직접 검증했습니다.

**판정: 텔레메트리와 전역 스킬 설치를 끄고 버전을 고정해 조건부 권장** 계정 없이 빠르게 렌더링되며 동일 설정에서 MP4가 바이트 단위까지 일치했습니다. 다만 텔레메트리가 기본 활성화되어 있고 `init`이 전역 경로에 스킬을 설치하며 한 달에 100회 넘게 릴리스됩니다. `HYPERFRAMES_NO_TELEMETRY=1`, `--skip-skills`, 정확한 버전 고정을 먼저 설정하면 프런트엔드 팀의 릴리스 노트와 차트 영상 제작에 적합합니다.

### 단일 HTML 컴포지션의 MP4 변환 흐름

1. **컴포지션 HTML**: `data-start`와 `data-duration` 속성을 단 요소와 정지 상태 GSAP 타임라인을 `window.__timelines`에 등록합니다
2. **가상 시간 고정**: 렌더링 시 `Date.now`, rAF, 타이머를 대상 프레임 시각에 묶고 `Math.random` 시드를 고정합니다
3. **프레임별 캡처**: 복수 헤드리스 Chrome 워커가 `seek(t)` 호출 후 프레임을 찍습니다. macOS는 화면 캡처, 리눅스는 BeginFrame을 씁니다
4. **FFmpeg 인코딩**: 캡처한 프레임을 H.264로 묶고 `<audio>` 및 `<video>` 트랙을 합성해 최종 MP4를 출력합니다

### HTML 파일 하나를 영상 한 편으로 렌더링하는 구조

HyperFrames는 HeyGen이 3월 공개한 오픈소스 도구로 스타 9만 8천 개를 넘겼고 skills.sh 상위 10위 안에 스킬 4개가 올라 있습니다. 영상 한 편을 단일 HTML 파일로 작성하고 각 요소의 등장 시각과 지속 시간을 속성으로 선언합니다.

프런트엔드 팀에서 자주 만드는 릴리스 노트 클립이나 지표 차트 영상에 맞춰 두 가지를 검증했습니다. 브라우저 화면을 영상으로 바꿀 때 매번 동일한 결과가 나오는지, 그리고 소형 에이전트 모델에 맡겼을 때 끝까지 영상을 완성하는지입니다.

로컬 렌더링은 무료이며 수익 모델은 상용 Studio 구독에 있습니다. README 기준 월 25달러 Pro 요금제가 영상, 음성, 음악 생성 모델과 월간 크레딧 2만 5천 개를 제공하며 CLI 렌더링 종료 시마다 데스크톱 앱 안내 문구가 한 줄 출력됩니다.

*[그림] 직접 제작한 14초 분량 릴리스 영상의 네 장면입니다. tiny-store는 가상의 라이브러리이며 수치도 예시입니다.*

### 실시간 녹화 대신 렌더러가 프레임별 시각을 주입

화면을 실시간 재생하며 녹화하지 않습니다. 30fps 영상이라면 렌더러가 프레임 번호를 30으로 나눠 시각을 계산하고 페이지의 `window.__hf.seek(t)`를 호출해 모든 애니메이션을 해당 시각으로 이동시킨 뒤 한 장씩 캡처합니다. GSAP 외에 CSS 애니메이션, Lottie, Three.js, 지도 라이브러리까지 총 13종의 어댑터를 내장하고 있습니다.

시스템 시계를 직접 읽는 코드도 통제합니다. `producer` 패키지의 `VIRTUAL_TIME_SHIM` 스크립트가 페이지 로드 전에 주입되어 `Date.now`와 타이머를 프레임 시각에 고정하고 `Math.random`을 시드 고정 난수로 치환합니다.

*[그림] 0.10.33 소스 코드 기준으로 작성한 렌더링 흐름도입니다. 동일한 HTML을 Studio 미리보기와 lint, check 명령이 함께 읽습니다.*

### 비결정적 API를 일부러 넣은 6초 장면 검증

재현성을 시험하기 위해 `Math.random`으로 흩뿌린 점 40개, `Date.now`와 rAF로 도는 시계, CSS 무한 회전 링, 배경 영상과 효과음을 넣은 6초 장면을 구성했습니다. `lint` 명령은 금지 패턴 3건을 정확히 오류로 잡았으나 `render`는 중단하지 않고 가상 시간 캡처 모드로 자동 전환해 렌더링을 마쳤습니다.

1080p 6초 영상이 첫 실행 4.6초, 재실행 3.7초 만에 생성되었습니다. 추출한 프레임을 확인하면 시계가 정확히 500, 1500, 3000, 5500ms를 가리키고 무작위 점 위치도 매번 동일하게 유지됩니다.

*[그림] lint 실행 결과입니다. 오류 3건과 경고 2건을 정확히 검출했습니다.*

*[그림] 0.5, 1.5, 3, 5.5초 지점 프레임입니다. 시계 숫자가 프레임 목표 시각과 정확히 일치합니다.*

### 동일 설정에서는 MP4 해시까지 일치, 워커 수 변경 시 미세 픽셀 차이

기본 설정으로 2회 연속 렌더링하자 출력 MP4의 md5 해시와 180개 전체 프레임 해시가 완전히 일치했습니다. 워커 수를 1개로 줄여 스트리밍 인코딩 모드로 바꾸자 135개 프레임 해시가 달라졌으나 SSIM 0.99955로 육안상 차이는 없었습니다.

인코딩 전 원본 PNG 시퀀스로 워커 5개와 1개를 비교하면 180장 중 18장에서 채널값 최대 2/255, 장당 최대 38픽셀 차이가 발생했습니다. 반면 Studio 브라우저 미리보기는 가상 시간 주입 없이 실제 시계로 동작해 3초 지점에서 실제 경과 시간인 10,137ms가 표시되었습니다.

*[그림] 동일 설정에서는 바이트 단위까지 일치하며 워커 구성을 바꾸면 육안 식별이 어려운 미세 차이만 발생합니다.*

*[그림] Studio 미리보기 3초 지점입니다. GSAP 카운터는 50%로 맞지만 Date.now 시계는 실제 경과 시간을 가리킵니다.*

### 카탈로그 부품으로 14초 프런트엔드 릴리스 영상 제작

내장 카탈로그 448개 항목 중 `code-diff` 블록과 `animated-bar-chart` 컴포넌트를 `add` 명령으로 가져와 14초 분량 릴리스 영상을 제작했습니다. `add` 명령은 기본값으로 시스템 클립보드를 덮어쓰므로 `--no-clipboard` 옵션을 함께 써야 합니다.

한글 자막 처리에서는 별도 작업이 필요했습니다. Noto Sans KR이 자동 글꼴 다운로드 목록에 없어 첫 `check`에서 오류가 발생했고 Google Fonts 링크를 직접 추가해 해결했습니다. `check`는 글자 대비 31개와 레이아웃, 오디오 길이에 더해 5.6초간 화면 정지 구간이 있다는 연출 경고까지 출력했으며 최종 렌더링은 7.9초, 파일 크기는 1.1MB였습니다.

*[그림] 글꼴 수정 후 통과한 check 결과입니다. 텍스트 대비 31개 항목이 모두 WCAG AA 기준을 통과했습니다.*

*[그림] 완성된 14초 릴리스 영상을 800px, 10fps로 축소한 미리보기입니다.*

### Haiku 자율 제작 실험과 Remotion 비교

`claude -p --model haiku`로 10초 앱 소개 영상 제작을 스킬 미적용 2회, 프로젝트 스킬 적용 2회씩 실행했습니다. 4회 모두 `check` 통과 및 MP4 생성까지 완주했고 회당 80~113초, 2~3센트가 들었습니다. 스킬 적용군은 초기에 `doctor`를 먼저 실행하고 `check --json` 출력으로 오류를 수정하는 정형 순서를 따랐습니다.

동일한 5초 막대 차트 장면을 Remotion 4.0.549와 비교 렌더링한 결과 번들 캐시 생성 이후 속도는 3.1~3.6초로 대등했고 두 도구 모두 3회 연속 동일 md5를 냈습니다. 실질적 차이는 단일 HTML 대 React 파일 3개, 설치 용량 121MB 대 237MB, Apache-2.0 무제한 무료 대 일정 규모 이상 기업 유료 라이선스 조건에 있습니다.

*[그림] 스킬 미적용 회색 막대와 적용 주황 막대의 각 2회 실행 비교입니다.*

*[그림] 동일 장면과 동일 헤드리스 Chrome으로 각 3회 렌더링한 비교입니다.*

### 초기화 시 전역 스킬 자동 설치와 잦은 릴리스 주기 주의

2026-12-11 기준 skills.sh 순위에서 `hyperframes-cli`가 4위, `hyperframes`가 5위에 올라 있으나 기본 `init` 명령이 내부적으로 skills CLI를 호출해 전역 스킬 설치를 자동 수행하므로 순수 자발적 설치 수로 해석하기는 어렵습니다. 등록된 HyperFrames 스킬 23개 중 14개는 현재 저장소에서 통합 폐기된 구 명칭입니다.

텔레메트리는 기본 켜짐 상태로 PostHog에 전송되며 로그인 시 계정 이름이 포함됩니다. 스킬 지침이 호출하도록 유도하는 `usage` 명령은 호스트의 Claude Code 및 Codex 인증 토큰을 읽어 사용량 API를 조회하므로 이번 검증에서는 모두 차단했습니다.

변경 주기도 매우 빠릅니다. 최근 한 달간 changelog에 105개 버전이 올라왔고 0.10.0부터 0.10.33까지 열흘 동안 33회 배포되었습니다. 스킬 런처가 기본적으로 npm 최신 버전을 받아 실행하므로 팀 환경에서는 `package.json`에 정확한 버전을 고정해야 합니다.

*[그림] skills.sh 전체 누적 순위의 1주일 간격 변화입니다.*

*[그림] 가짜 HOME에서 비활성화한 텔레메트리 상태입니다. 수집된 명령 기록은 0건입니다.*

### 활용 시나리오

- **릴리스 노트를 짧은 요약 영상으로 제작할 때** [직접 확인]: `code-diff`와 `animated-bar-chart` 부품으로 코드 변경점과 번들 크기 차트를 담은 14초 영상을 7.9초 만에 렌더링했습니다. 한글 자막은 글꼴 링크를 직접 지정해야 합니다.
- **PR마다 CI에서 데모 영상을 자동 재생성할 때** [일부 확인]: 동일 설정에서 md5 해시까지 일치함을 확인했습니다. 실제 CI 파이프라인 연동은 하지 않았으며 워커 수가 달라지는 환경에서는 SSIM 지표를 써야 합니다.
- **소형 에이전트 모델에 제품 소개 영상 초안을 맡길 때** [직접 확인]: Haiku가 4회 모두 10초 영상을 회당 2~3센트에 완성했습니다. 한글 폰트 지정과 배경 명도 대비 처리는 사람이 최종 검수해야 합니다.
- **기존 Remotion 장면을 오픈소스 라이선스 환경으로 이전할 때** [아이디어]: 동일 장면을 두 도구로 구현해 렌더링 속도와 용량만 비교했으며 `remotion-to-hyperframes` 스킬을 통한 실전 마이그레이션은 실행하지 않았습니다.

### 설치 전 확인 사항

- [중간] 텔레메트리가 기본 활성화되어 `us.i.posthog.com`으로 전송됩니다. 실행 전 `HYPERFRAMES_NO_TELEMETRY=1`을 설정하거나 `hyperframes telemetry disable`로 비활성화해야 합니다.
- [중간] 기본 `init` 명령이 skills CLI를 호출해 사용자 홈의 전역 에이전트 폴더들에 스킬을 설치하고 복제하므로 `--skip-skills` 플래그를 붙여야 합니다.
- [중간] 스킬 문서가 호출하도록 안내하는 `usage` 명령은 macOS 키체인이나 `~/.claude/.credentials.json`, `~/.codex/auth.json` 토큰을 읽어 외부 사용량 API를 호출합니다.
- [낮음] `add` 명령이 기본값으로 시스템 클립보드를 덮어쓰고 `check` 실행 후 Chrome 프로세스가 5분간 상주하며 월 100회 이상 배포되므로 버전을 명시적으로 고정해야 합니다.

### 시작 명령

본문 검증에서는 가짜 HOME을 지정하고 기존 Playwright 캐시의 헤드리스 Chrome을 `HYPERFRAMES_BROWSER_PATH`로 연결해 실행했습니다.

```
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.33
npx hyperframes init my-video --example blank --skip-skills
cd my-video
npx hyperframes check
npx hyperframes render -o renders/out.mp4 --strict
```

## 세 줄 요약

- HyperFrames는 단일 HTML 파일을 영상 장면으로 삼아 헤드리스 Chrome에서 프레임마다 시각을 고정해 캡처한 뒤 FFmpeg로 MP4를 합성하는 도구입니다. Apache-2.0 라이선스를 따르며 별도 계정 없이 로컬 맥에서 곧바로 렌더링되었습니다.
- 의도적으로 `Math.random`, `Date.now`, `requestAnimationFrame`을 섞어 넣은 6초 장면을 2회 연속 렌더링한 결과 MP4 파일이 바이트 단위까지 일치했습니다. 1080p 6초 영상 생성에 3.7~4.6초가 걸렸고 Claude Haiku 역시 스킬 유무와 무관하게 10초 소개 영상을 4회 모두 끝까지 완성했습니다.
- 릴리스 노트와 지표 차트 영상을 코드로 자동 생성하려는 프런트엔드 팀에 적합합니다. 다만 텔레메트리가 기본 켜짐 상태이고 `init`이 전역 경로에 스킬을 자동 설치하며 월 100회 넘게 새 버전이 나오므로 초기 옵션을 끄고 버전을 고정해 사용해야 합니다.

HyperFrames는 이전 분석 글에서도 여러 차례 등장했습니다. [Open Design](2026-12-01-open-design.html)이 MP4 내보내기 엔진으로 HyperFrames를 사용하고, [skills CLI 글](2026-12-04-skills-cli.html)에서 확인한 skills.sh 전체 순위에서도 `hyperframes-cli`, `hyperframes`, `media-use`가 나란히 3위, 5위, 6위에 올라 있었습니다. 올해 3월 공개된 저장소가 이미 스타 9만 8천 개를 넘겼습니다.

프런트엔드 실무에서도 릴리스 노트 요약 클립이나 대시보드 지표 애니메이션, 기능 데모 영상을 만들 일이 잦습니다. 화면 녹화나 편집 프로그램 대신 HTML과 CSS 코드로 영상을 만든다고 할 때 핵심 검증 과제는 두 가지입니다. 브라우저 렌더링 결과물이 실행할 때마다 동일하게 재현되는지, 그리고 코딩 에이전트에 영상 제작을 지시했을 때 수동 개입 없이 완주하는지 확인했습니다.

## 단일 HTML 파일을 영상 컴포지션으로 다루는 구조

HyperFrames에서 영상 한 편은 컴포지션이라 부르는 단일 HTML 파일입니다. 루트 요소에 `data-composition-id`와 전체 길이(`data-duration`), 해상도를 적고 개별 화면 요소마다 `class="clip"`과 시작 시각 및 지속 시간(`data-start`, `data-duration`)을 선언합니다. 모션은 GSAP 타임라인으로 작성하되 초기 정지 상태(`{paused: true}`)로 생성해 `window.__timelines["main"]`에 등록해 두면 렌더러가 시간 축을 직접 제어합니다.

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

배경 영상과 오디오 트랙도 표준 HTML 태그로 배치합니다. `<video>`와 `<audio>` 요소에 `data-volume`, `data-fade-in` 속성을 지정하면 렌더링 단계에서 FFmpeg가 오디오를 믹싱하며, 긴 영상은 `data-composition-src` 속성으로 외부 HTML 장면을 중첩해 연결합니다. 아래는 이 방식으로 제작한 14초 분량 릴리스 영상의 주요 프레임입니다.

*[그림] 직접 제작한 14초 릴리스 영상에서 추출한 1.5, 4, 6, 11.5초 프레임입니다. tiny-store는 가상의 라이브러리이며 수치도 예시입니다.*

### 실시간 재생 대신 프레임별 가상 시각을 주입하는 렌더러

결정적 렌더링의 핵심은 화면을 실시간 재생하며 녹화하지 않는 데 있습니다. 30fps 설정이라면 렌더러가 프레임 번호를 30으로 나눠 목표 시각 t를 정한 뒤 페이지 내부 `window.__hf.seek(t)`를 호출해 모든 애니메이션 상태를 정확히 시각 t로 이동시킵니다. 렌더링 완료 신호를 기다려 정지 화면 한 장을 캡처한 뒤 다음 프레임으로 넘어가므로 시스템 부하가 높아도 프레임 드롭이나 타이밍 밀림이 발생하지 않습니다.

지원 범위는 GSAP에 국한되지 않습니다. `packages/core/src/runtime/adapters` 아래에 총 13종의 타임라인 어댑터가 구현되어 있습니다. CSS 애니메이션과 Web Animations API는 `document.getAnimations()`로 일시 정지시킨 뒤 시각을 맞추고, anime.js, Lottie, Three.js, D3, 지도 라이브러리 4종(Google Maps, Leaflet, Mapbox, MapLibre), TypeGPU도 전용 어댑터로 동기화합니다. 실제 실험에서도 CSS `@keyframes` 무한 회전 링이 매 프레임 정확한 각도로 찍혔습니다.

전역 시간 함수나 난수를 직접 호출하는 스크립트는 `packages/producer/src/services/fileServer.ts` 내부의 `VIRTUAL_TIME_SHIM` 코드가 가로챕니다. 렌더링 모드에서는 사용자 스크립트 실행 전에 이 심(shim)이 먼저 주입되어 `Date.now`, `performance.now`, `requestAnimationFrame`, 타이머 콜백을 현재 캡처 중인 프레임 시각에 고정합니다. 동시에 `Math.random`과 `crypto.getRandomValues`는 가상 시각에서 시드를 파생하는 소형 난수기 Mulberry32로 교체합니다. 관련 소스 주석은 다음과 같습니다.

*실행 결과*

```
/**
 * Page-side virtual-time shim, installed before page scripts on every render path.
 * Holds Date.now, performance.now, rAF and later timers at the seek time, and seeds Math.random and
 * crypto.getRandomValues from it, so a re-render repeats. Draws at page load or inside a frame also match
 * across worker counts; a value resolved on a tween's first render depends on the frame a worker reaches first.
 */
```

주석 마지막 줄은 미세한 예외 조건도 명시합니다. 초기 페이지 로드 시점이나 개별 프레임 콜백 안에서 호출한 난수는 워커 수와 무관하게 일치하지만, 트윈이 최초 평가될 때 지연 계산되는 값은 어느 워커가 해당 프레임 구간에 먼저 진입하느냐에 따라 달라질 수 있다는 설명이며 뒤이어 진행한 실험에서도 그대로 관측되었습니다.

프레임 캡처 백엔드는 운영체제별로 분기합니다. `packages/engine/src/services/beginFramePlatform.ts` 코드를 보면 Chrome DevTools의 헤드리스 BeginFrame 제어는 리눅스에서만 기본 활성화되고 Windows는 플래그 지정 시에만 켜지며 macOS에서는 `Page.captureScreenshot` 호출로 프레임을 찍습니다. 캡처 파이프라인을 담당하는 `frameCapture.ts` 단일 파일만 6,871줄에 달해 브라우저 동기화 예외 처리가 촘촘히 들어가 있음을 알 수 있습니다.

*[그림] 0.10.33 코드 기준으로 정리한 전체 렌더링 흐름입니다. 단일 HTML 소스를 Studio 미리보기와 lint, check 명령이 공유합니다.*

### 16개 하위 패키지를 단일 CLI로 묶은 모노레포 구성

원본 저장소는 bun 워크스페이스 기반 모노레포로 `packages/` 아래에 16개 패키지가 나뉘어 있습니다. 일반 사용자는 npm에서 단일 패키지인 `hyperframes` 하나만 설치하면 되며 압축 해제 기준 크기는 29MB입니다. 주요 내부 패키지 역할은 다음과 같습니다.

- `core`는 컴포지션 규격과 브라우저 내부 런타임(13종 어댑터, `window.__player`, `__renderReady`)을 담당합니다.
- `engine`은 Puppeteer와 FFmpeg를 결합해 탐색 가능한 웹페이지를 비디오로 변환하는 렌더링 코어입니다.
- `producer`는 로컬 파일 서버, 가상 시간 심 주입, 글꼴 해석, 병렬 워커 분배 등 전체 렌더 잡을 조율합니다.
- `lint`와 CLI의 `check` 명령은 렌더링 전 비결정적 코드 패턴, 글꼴 누락, 색상 대비, 레이아웃, 오디오 길이를 검사합니다.
- `studio`와 `studio-server`는 로컬 브라우저 편집기이며 `player`는 웹앱 임베딩용 재생 컴포넌트입니다.
- `aws-lambda`와 `gcp-cloud-run`은 서버리스 분산 렌더링 어댑터이고 `share`는 HeyGen 호스팅 공유 연동을 맡습니다.

### 무료 로컬 렌더러와 상용 Studio 크레딧을 분리한 수익 모델

개발사 HeyGen은 상용 AI 아바타 영상 플랫폼 기업입니다. HyperFrames 코어는 Apache-2.0 오픈소스이므로 로컬 머신 렌더링에는 계정 가입이나 비용이 들지 않습니다. 과금은 생성형 모델이 결합된 HyperFrames Studio에서 이루어집니다. README 안내 기준 신규 웹 계정에 일회성 무료 크레딧 2만 개가 지급되며, 월 25달러인 Pro 요금제에서 HeyGen Video 1, Seedance 2.5, Lyria 3 Pro 등 영상, 이미지, 음성, 음악 생성 모델과 월간 크레딧 2만 5천 개를 제공합니다.

CLI 곳곳에도 상용 서비스 연결 지점이 들어 있습니다. `cloud`는 클라우드 렌더링, `billing`은 요금제 및 크레딧 관리 화면을 여는 명령이며 로컬 렌더링이 끝날 때마다 데스크톱 앱의 Framey 채팅 편집을 안내하는 문구가 한 줄씩 출력됩니다. Studio 미리보기 우측 상단에도 데스크톱 앱 홍보 배너가 표시되고 `reverse-any-video` 스킬은 Pro 구독 전용으로 묶여 있습니다.

## 격리 환경 구성과 실측 검증

모든 실험은 로컬 맥(Apple M5 Pro 48GB, macOS, Node 22.23.3, FFmpeg 9.0.1)의 작업 폴더 내 가짜 HOME 환경에서 실행했습니다. XDG 경로와 npm 캐시, Puppeteer 캐시를 모두 격리 폴더 안으로 모았고 첫 실행 전 `HYPERFRAMES_NO_TELEMETRY=1`과 `DO_NOT_TRACK=1`로 텔레메트리를 차단했으며 자동 업데이트 확인과 스킬 자동 설치도 환경 변수로 막았습니다. 브라우저는 추가 다운로드 없이 기존 Playwright 캐시의 `chrome-headless-shell` 바이너리를 `HYPERFRAMES_BROWSER_PATH`로 지정했고 매 실행마다 `lsof`로 외부 소켓 연결을 0.2초 간격으로 기록했습니다.

### 설치 스크립트 점검과 전역 스킬 설치 우회

전역 설치 대신 작업 디렉터리에 로컬 개발 의존성으로 설치하자 하위 패키지 79개가 2초 만에 설치되었고 `node_modules` 용량은 121MB였습니다. 사전 확인한 package.json에는 `preinstall`이나 `postinstall` 훅 스크립트가 없었으며 주요 의존성으로 `puppeteer-core`, `@puppeteer/browsers`, `esbuild`, `hono`, `open`이 포함됩니다.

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

`packages/cli/src/browser/manager.ts`의 브라우저 탐색 순서는 환경 변수 지정 경로, 자체 캐시, 호스트 시스템 Chrome 순이며 모두 없을 때만 처음 렌더링 시점에 `chrome-headless-shell`을 내려받습니다. 선택 모듈인 로컬 음성 인식(whisper-cpp), 음성 합성(Kokoro), 배경음 생성(MusicGen)은 실행하지 않았습니다.

프로젝트 초기화 명령인 `init`은 `AGENTS.md`, `CLAUDE.md`, `hyperframes.json`, `index.html`, `meta.json`, `package.json` 여섯 파일을 생성합니다. 이때 반드시 `--skip-skills` 플래그를 붙여야 합니다. 기본 `init`은 내부에서 `npx skills@1.5.13 add … --global --agent claude-code universal --copy`를 자동 실행해 사용자 홈 디렉터리에 스킬을 깔고 `skillsMirror.ts`로 호스트 내 타 에이전트 설정 폴더들에도 일괄 복제하기 때문입니다.

### 금지된 비결정적 함수를 포함한 6초 테스트 장면 렌더링

가상 시간 제어를 검증하기 위해 문서가 금지한 비결정적 API들을 의도적으로 넣은 6초 장면을 작성했습니다. `Math.random`으로 배치한 점 40개, `Date.now` 및 `requestAnimationFrame` 루프로 갱신되는 시계, CSS 무한 회전 링, FFmpeg로 직접 합성한 배경 `<video>`와 효과음 `<audio>`를 배치하고 GSAP 카운터와 타이틀 페이드 효과를 결합했습니다.

정적 검사인 `lint`를 먼저 실행하자 세 가지 위반을 모두 잡아냈습니다. `Math.random()` 대신 mulberry32 같은 시드 고정 난수를 쓰고, `Date.now()` 대신 타임라인 진행률을 읽으며, 직접 호출한 `requestAnimationFrame`은 GSAP 콜백으로 대체하라는 안내가 출력되었습니다.

*[그림] lint 실행 출력입니다. 오류 3건과 경고 2건이 검출되었습니다(경로 표기만 축약).*

단, lint 오류가 있어도 기본 `render` 명령은 중단되지 않고 경고를 출력한 뒤 계속 진행합니다(차단하려면 --strict 필요). 대신 직접 호출된 rAF를 감지하면 렌더링 모드를 가상 시간 스크린샷 캡처 모드로 전환하고 부하를 고려해 병렬 워커 수를 6개에서 5개로 자동 조정합니다.

*[그림] 진행률 표시줄을 제외한 render 실행 로그입니다. 마지막 줄에 데스크톱 앱 홍보 문구가 출력됩니다.*

1920×1080 해상도, 30fps, 6초 분량 렌더링에 첫 실행 4.6초, 두 번째 실행 3.7초가 걸렸습니다. 세부 구간은 프레임 캡처 2.5~2.7초, 브라우저 기동 0.7~0.9초, FFmpeg 인코딩 0.1초로 워커 5개가 프레임을 분할 캡처한 뒤 일괄 인코딩하는 구조입니다.

*[그림] 추출한 0.5, 1.5, 3, 5.5초 프레임입니다. 시계가 정확히 500, 1500, 3000, 5500ms를 표시하고 무작위 점 배치도 흔들리지 않습니다.*

좌측 하단 시계 수치를 보면 실제 렌더링 소요 시간과 무관하게 페이지 내부 `Date.now()`가 정확히 해당 프레임의 목표 밀리초를 반환해 가상 시간 심이 정상 작동했음을 확인할 수 있습니다.

### 반복 렌더링 바이트 일치 검증과 워커 수에 따른 차이

동일 장면을 기본 설정으로 두 번 연속 렌더링하자 두 MP4 파일의 용량(2,465,864바이트)과 md5 해시(`43e21e5d03bcf2d47080d8536e6f86e1`)가 완전히 일치했습니다. FFmpeg `framemd5`로 내부 비디오 180프레임과 오디오 패킷 해시를 개별 대조한 결과에서도 단 한 프레임의 차이도 없었습니다.

이어서 `-w 1` 옵션으로 단일 워커만 지정해 재실행했습니다. 단일 워커에서는 캡처 즉시 파이프로 넘기는 스트리밍 인코딩 모드로 바뀌면서 180프레임 중 135개 해시가 달라졌으나, 화질 비교 지표인 SSIM은 0.99955, PSNR은 59.0dB로 육안 식별이 불가능한 수준이었고 오디오 스트림은 완전히 동일했습니다.

원인이 인코더인지 브라우저 렌더링인지 분리하기 위해 `--format png-sequence`로 무압축 PNG 180장을 뽑아 워커 5개와 1개 결과를 픽셀 단위로 대조했습니다. 총 18장의 프레임(109~121번, 145~149번 구간)에서 채널당 최대 2/255, 프레임당 최대 38픽셀의 미세한 차이가 확인되었으며, 앞서 코드 주석에서 확인한 워커별 최초 트윈 평가 순서 차이 또는 GPU 서브픽셀 래스터화 편차와 부합합니다.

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

*[그림] 동일 설정에서는 파일 바이트까지 일치하며 워커 분할 방식을 바꿀 때만 비가시적 픽셀 편차가 발생합니다.*

따라서 버전과 렌더링 옵션, 워커 수를 고정하면 CI 파이프라인에서 결과물 해시 대조로 회귀 검사를 수행할 수 있으며, 실행 머신 코어 수가 달라 워커 수가 변하는 환경에서는 SSIM 임계치 비교를 쓰는 편이 알맞습니다.

### 실제 시계로 동작하는 Studio 미리보기와의 괴리

브라우저 편집기를 띄우는 `preview` 명령을 지정 포트(`--port`)와 창 열기 방지(`--no-open`) 옵션으로 실행해 127.0.0.1 로컬 바인딩을 `lsof`로 확인한 뒤 헤드리스 브라우저로 접속해 타임라인 3초 지점을 캡처했습니다.

*[그림] Studio 편집기에서 타임라인 3초 지점을 연 화면입니다. GSAP 카운터는 50%로 일치하나 우측 시계는 실제 경과 시간인 10,137ms를 표시합니다.*

캡처 화면을 보면 GSAP 타임라인 카운터는 렌더링본과 똑같이 50%를 가리키지만 `Date.now()` 기반 시계는 페이지 로드 후 실제 흐른 시간인 10,137ms를 표시합니다. 미리보기 서버는 가상 시간 심을 주입하지 않기 때문이며, lint 경고를 무시하고 비결정적 API를 쓰면 편집기 화면과 최종 MP4 결과가 어긋날 수 있습니다.

Studio 인터페이스 상단에는 에이전트 변경 지시와 레퍼런스 영상 리믹스 메뉴가 배치되어 있으며, 화면 로드 과정에서 `static.heygen.ai`의 데스크톱 앱 홍보 이미지 15개와 jsDelivr의 GSAP 스크립트를 외부에서 불러왔습니다(텔레메트리 차단 상태로 PostHog 전송은 0건).

### 카탈로그 부품 조합과 한글 자막 검증: 14초 릴리스 영상 제작

실무 활용성을 확인하기 위해 가상 상태 관리 라이브러리 tiny-store 2.0의 릴리스 소개 영상을 제작했습니다. 타이틀 화면, `subscribe` 5줄이 `useStore` 1줄로 줄어드는 코드 전환 애니메이션, 버전별 번들 크기 비교 차트를 14초 안에 배치했습니다.

기본 템플릿 부품은 내장 카탈로그에서 가져왔습니다. `catalog --json` 조회 시 전체 448개(컴포넌트 238개, 블록 210개)가 반환되며 이 중 `code-diff` 블록과 `animated-bar-chart` 컴포넌트를 `add` 명령으로 내려받았습니다. 카탈로그 조회와 `add` 실행 시에는 매번 `raw.githubusercontent.com`에서 최신 레지스트리를 받아 오며 다운로드한 파일의 sha256 해시를 `hyperframes.lock.json`에 기록합니다.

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

주의할 기본 동작으로 `add` 명령은 파일 생성과 동시에 시스템 클립보드 내용을 덮어씁니다. 소스 코드에도 클립보드 복사가 기본값으로 명시되어 있어 스크립트나 에이전트가 연속 호출할 때는 반드시 `--no-clipboard` 플래그를 추가해야 합니다.

`code-diff` 블록은 Shiki Magic Move를 이용해 코드 전후 상태를 토큰 단위로 부드럽게 이동시킵니다. 스크립트 내 `window.__TOKENS` 데이터를 교체하는 방식이라 shiki와 shiki-magic-move를 로컬에 별도 설치해 토큰 데이터를 추출했고 기본 다크 테마 배경을 라이트 테마 색상으로 수정했습니다.

한글 자막에서는 글꼴 오류가 한 차례 발생했습니다. 첫 `check` 실행 시 `font_family_without_font_face` 오류가 보고되었는데, 영문 글꼴인 Inter나 Montserrat는 렌더러가 자동으로 Google Fonts에서 받아 캐시하는 반면 Noto Sans KR은 자동 처리 목록에 없어 직접 `@font-face`를 선언하거나 Google Fonts `<link>` 태그를 넣어야 했습니다. 링크 추가 및 6초 효과음 길이에 맞춘 `data-duration` 수정 후 검사를 통과했습니다.

*[그림] 수정 후 통과한 check 출력입니다. 텍스트 색상 대비 31개 항목이 WCAG AA를 통과했고 5.6초간 정지 화면이 이어진다는 연출 경고가 함께 표시됩니다.*

`check` 명령은 단순 정적 lint보다 검증 폭이 넓습니다. 헤드리스 브라우저로 주요 9개 시점을 실제 렌더링해 레이아웃 넘침과 모션을 점검하고 텍스트 31개의 명도 대비를 WCAG AA 기준으로 측정합니다. 5.63초간 정지 구간이 이어진다거나 모바일 가독성 기준인 28px 미만 글자가 8개 있다는 식의 영상 연출 피드백까지 제공합니다. 단, `check` 종료 후에도 재실행 가속을 위해 백그라운드 Chrome 데몬(`warmCheck.js 300000`)을 5분간 살려 두므로 실험 직후 수동으로 프로세스를 종료했습니다.

최종 렌더링은 7.9초 만에 완료되어 1.1MB 크기의 14초 MP4가 생성되었습니다. 아래는 본문 삽입을 위해 가로 800px, 10fps로 축소 변환한 결과물입니다.

*[그림] 원본 1920×1080, 30fps, 1.1MB 분량의 14초 릴리스 영상을 800px, 10fps로 줄인 화면입니다.*

### 명령별 외부 네트워크 연결 내역

로컬 렌더링이라 해도 글꼴과 레지스트리 조회 시 외부 통신이 발생합니다. 매 실행 중 기록한 소켓 연결 대상을 정리하면 아래와 같습니다.

| 실행 | 바깥 연결 | 이유 |
| --- | --- | --- |
| 최초 `render` 실행 | node → Google(443) | Inter 글꼴 11개 웨이트를 내려받아 가짜 HOME의 `.cache/hyperframes/fonts`에 저장 |
| 2회차 이후 `render` | 없음 | 로컬 글꼴 캐시 재사용. HTML 내 jsDelivr GSAP 주소는 내장 번들 사본(3.14.2, 3.15.0)으로 자동 치환 |
| 한글 릴리스 영상 `render` | Chrome → Google(443) | 직접 추가한 Noto Sans KR Google Fonts `<link>` 다운로드 |
| 릴리스 영상 `check` | Chrome → Google, jsDelivr(443) | check 실행 시에는 GSAP 스크립트를 내장 사본 치환 없이 CDN에서 직접 수신 |
| `catalog`, `add` | node → raw.githubusercontent.com | 호출할 때마다 원격 레지스트리 목록 수신 |
| `preview` Studio 실행 | Chrome → static.heygen.ai, jsDelivr | 데스크톱 앱 홍보 이미지 15개 및 CDN GSAP 수신 |
| 전체 | us.i.posthog.com 통신 0건 | 환경 변수로 사전 비활성화 완료 |

렌더링 시 외부 jsDelivr 경로를 로컬 내장 스크립트로 가로채 치환하는 로직은 `packages/producer/src/services/bundledScripts.ts`에 구현되어 있습니다. 덕분에 `render`는 폐쇄망에서도 동작하지만 `check`와 Studio 미리보기는 외부 CDN 연결을 시도하므로 오프라인 환경에서는 글꼴과 스크립트를 모두 로컬 `assets/` 폴더에 두고 `@font-face` 및 상대 경로로 연결해야 합니다.

### Claude Haiku 자율 제작 A/B 실험: 스킬 유무와 무관하게 4회 모두 완주

에이전트 친화성을 검증하기 위해 `claude -p`를 Haiku 모델로 구동해 동일한 한국어 제작 지시를 내렸습니다. FFmpeg로 사전 생성한 배경 영상과 배경음을 주고 Orbit Notes 메모 앱의 10초 소개 영상을 추가 질문 없이 끝까지 만들어 renders 폴더에 MP4로 남기라는 과제입니다.

대조군은 스킬 없이 실행했고 실험군은 저장소의 `hyperframes`와 `hyperframes-cli` 스킬 두 개만 작업 폴더 내부 `.claude/skills/`에 로컬 복사했습니다. `--setting-sources project`와 빈 MCP 설정으로 호스트 환경을 분리했으며, `npx` 앞단에는 버전을 0.10.33으로 고정하고 자격 증명이나 외부 계정에 접근하는 `usage`, `auth`, `cloud`, `memory`, `skills` 하위 명령을 차단하는 래퍼 스크립트를 두었습니다.

*[그림] 스킬 미적용 2회와 적용 2회 비교 결과입니다. 4회 모두 정상 MP4를 생성했으며 회당 비용은 2~3센트였습니다.*

네 번의 실행 모두 1920×1080, 10초, H.264 비디오 및 AAC 오디오 트랙을 갖춘 정상 MP4를 출력했고 `check` 검사까지 통과했습니다. 소요 시간은 80~113초, 출력 토큰은 1.1만~1.5만 개였고 `claude -p` 집계 비용은 회당 0.020~0.026달러였습니다.

작업 진행 순서에서는 뚜렷한 차이가 나타났습니다. 네 세션 모두 첫 시도에 비어 있지 않은 현재 폴더에 `init .`을 호출했다가 거부된 뒤 임시 폴더 초기화 또는 직접 `index.html` 작성으로 우회했습니다. 이후 스킬 미적용군은 `--help`와 `docs` 출력을 읽으며 규칙을 파악했고 한 차례는 래퍼 스크립트를 `cat`으로 확인했습니다. 반면 스킬 적용군은 스킬 문서가 지시한 절차대로 초기에 `doctor`와 `memory`, `events`를 먼저 호출한 뒤 `check --json` 출력으로 대비와 레이아웃 경고를 수정하는 정형 루프를 밟았습니다.

*[그림] 2회차 실행 결과물의 6초 지점 프레임입니다. 왼쪽이 스킬 미적용, 오른쪽이 스킬 적용이며 두 에이전트 모두 밝은 배경 영상 위에 명도 대비 확보용 어두운 오버레이를 깔았습니다.*

산출물 세부 처리에서도 모델의 자율 타협이 관찰되었습니다. 밝은 파스텔 배경 영상을 제공했음에도 두 조건 모두 텍스트 대비 기준을 맞추기 위해 어두운 반투명 레이어를 덧입혔고, 스킬 적용군은 오버레이 투명도를 낮췄다가 3:1 미만 대비 경고에 걸려 되돌렸다고 기록했습니다. 스킬 미적용 2회차는 macOS 내장 Apple SD Gothic Neo를 `local()`로 참조해 타 OS 이식성 경고를 남겼고, 스킬 적용 1회차는 기본 제공 폰트에 한글 글리프가 없다는 이유로 소개 카피를 영문으로 작성했습니다.

### 동일 5초 차트 장면의 Remotion 4.0.549 비교 실험

코드 기반 영상 제작의 대표 격인 Remotion과 직접 비교하기 위해 타이틀 등장 후 막대 7개가 순차 상승하는 동일한 5초 장면을 양쪽에 구현했습니다. 작업 폴더에 Remotion 4.0.549를 로컬 설치하고 동일한 헤드리스 Chrome 실행 파일을 `--browser-executable`로 지정해 각각 3회씩 렌더링했습니다.

*[그림] 동일 장면, 동일 브라우저 바이너리 기준 각 3회 벽시계 렌더링 소요 시간 비교입니다.*

렌더링 속도는 대등했습니다. Remotion은 1회차에만 webpack 번들링으로 8.1초가 걸렸고 캐시 생성 후인 2~3회차는 3.1~3.4초를 기록해 HyperFrames(3.5~3.6초)와 큰 차이가 없었습니다. 두 도구 모두 3회 결과물 MP4의 md5 해시가 전수 일치해 프레임별 시간 고정 방식의 결정성은 양쪽 모두 검증되었습니다.

*[그림] 1.5초 지점 프레임 비교입니다. 왼쪽이 HyperFrames, 오른쪽이 Remotion이며 동일 이징 수식을 주었음에도 세부 보간 곡선 차이로 막대 높이가 미세하게 다릅니다.*

실질적인 차별점은 작성 구조와 라이선스입니다. HyperFrames는 빌드 도구 없이 단일 HTML 35줄로 끝난 반면 Remotion은 TSX 파일 3개(29줄)와 번들러 설정이 필요해 단일 파일 수정에 강한 코딩 에이전트 입장에서는 HyperFrames 쪽 진입 장벽이 낮습니다. 로컬 설치 용량도 121MB 대 237MB로 가볍고, 무엇보다 임직원 4인 이상 영리 기업에 유료 회사 라이선스를 요구하는 Remotion과 달리 HyperFrames는 Apache-2.0 라이선스입니다. 저장소에 `remotion-to-hyperframes` 변환 스킬을 별도 포함해 `useState`나 의존성 있는 `useEffect` 같은 비호환 패턴을 걸러내고 프레임별 SSIM 대조를 안내하는 것도 이 전환 수요를 겨냥한 구성입니다.

### 내장 스킬 9종 구성과 skills.sh 순위 해석 시 주의점

현재 저장소 `skills/` 디렉터리에는 총 9개의 공개 스킬이 들어 있습니다. 핵심 작성 규칙인 `hyperframes`, 명령 안내인 `hyperframes-cli`, 부품 검색용 `hyperframes-registry`, 미디어 생성 및 믹싱용 `media-use`, 마이그레이션용 `remotion-to-hyperframes`, 영상 역설계용 `reverse-any-video`, 그리고 `slideshow`, `style-sampling`, `figma`입니다. 모든 스킬은 `scripts/plugin-cli.mjs` 런처를 거치는데 플러그인 설치가 아닌 단독 스킬 설치 상태에서는 버전 범위가 `hyperframes@>=0.10.31`로 열려 있어 실행 시마다 npm 최신 버전을 내려받습니다.

Pro 전용인 `reverse-any-video` 스킬은 정적 열람만 수행했습니다. 기존 영상을 프레임 단위로 분해해 편집 가능한 HTML 프로젝트로 재구성하고 인물 영역은 HeyGen 생성 모델로 대체하는 기능이며, 저작권 및 사용 권한 확인 책임은 전적으로 사용자에게 있습니다.

*[그림] skills.sh 전체 누적 순위 추이입니다. 2026-12-04 수치는 이전 분석 글 기록이며 2026-12-11 수치를 새로 대조했습니다.*

2026-12-11 기준 skills.sh 누적 순위에서 `hyperframes-cli`가 4위(1.9M, 전주 3위에서 `design-mobile-apps`와 순위 교체), `hyperframes`가 5위(1.9M), `media-use`가 6위(1.8M), `hyperframes-registry`가 9위(1.6M)를 기록 중입니다. 다만 이 집계는 skills CLI 실행 시 전송되는 설치 이벤트 기반인데, HyperFrames의 기본 `init` 명령이 `DISABLE_TELEMETRY` 없이 skills CLI를 자동 호출해 스킬을 설치하므로 새 프로젝트를 초기화할 때마다 카운트가 함께 올라간다는 점을 감안해 읽어야 합니다.

skills.sh 목록에 노출되는 heygen-com/hyperframes 소속 스킬 23개 가운데 29위 1.0M인 `hyperframes-animation`, 229위인 `pr-to-video`, 242위인 `talking-head-recut` 등 14개는 현재 저장소에서 삭제되어 CLI의 `RETIRED_SKILLS` 목록으로 옮겨졌고 본문 내용은 메인 `hyperframes` 스킬 참조 문서로 통합되었습니다(`skills update` 실행 시 구버전 정리).

## 장단점 요약

### 확인한 장점

- 렌더링 재현성이 확실합니다. `Date.now`와 `Math.random`을 포함한 장면도 동일 설정에서 바이트 단위까지 일치하는 MP4를 생성하며 가상 시간 주입 구조를 코드로 투명하게 확인할 수 있습니다.
- 렌더링 속도가 빠릅니다. 1080p 6초 영상이 3.7~4.6초, 14초 릴리스 영상이 7.9초 만에 완료되어 수동 편집 프로그램 내보내기보다 간편합니다.
- 별도 프레임워크나 번들러 없이 표준 HTML과 CSS만으로 작성하므로 프런트엔드 개발자와 코딩 에이전트 모두 다루기 쉽습니다.
- 사전 검사인 `check`가 글꼴 누락, 명도 대비, 정지 구간, 미세 폰트 크기를 한꺼번에 짚어 주어 에이전트의 자율 수정 루프와 잘 맞물립니다.
- CLI 자체의 `--help`와 `docs` 안내가 체계적이어서 소형 모델인 Haiku가 별도 스킬 없이도 영상을 끝까지 완성했습니다.

### 확인한 한계

- lint 오류가 있어도 기본 렌더링이 멈추지 않으므로 `--strict` 플래그를 빠뜨리면 미리보기 화면과 다른 결과물이 조용히 출력될 수 있습니다.
- 한글 글꼴은 자동 캐시 목록에 없어 직접 `@font-face`나 외부 폰트 링크를 지정해야 하며 외부 링크 사용 시 렌더링 중 네트워크 연결이 발생합니다.
- `add` 명령의 클립보드 자동 덮어쓰기와 `check` 종료 후 5분간 남는 백그라운드 Chrome 프로세스 등 기본 동작에 주의가 필요합니다.
- 배포 주기가 지나치게 잦습니다. 2026-11-11 이후 한 달간 changelog에 105개 버전이 기록되었고 11-30 0.10.0부터 12-10 0.10.33까지 열흘 새 33회 배포되었으며 단독 스킬 런처는 매번 최신판을 받아 실행합니다.
- 상용 Studio, 클라우드 렌더링, 생성형 AI 모델, `reverse` 기능 등 HeyGen 계정이 필요한 영역은 이번 검증에서 제외했습니다.

> **주의: 설치 및 초기화 전 필수 확인 사항**
>
> 텔레메트리가 기본 활성화되어 첫 실행 시 안내 출력과 함께 `us.i.posthog.com`으로 명령 실행 기록을 전송하며 HeyGen 로그인 상태에서는 계정 이름이 함께 붙습니다. 반드시 `HYPERFRAMES_NO_TELEMETRY=1` 또는 `DO_NOT_TRACK=1` 환경 변수를 설정하거나 `hyperframes telemetry disable`을 먼저 실행해야 합니다. 기본 `init`은 호스트 홈의 에이전트 폴더들에 전역 스킬을 설치하므로 `--skip-skills`를 붙이고, 스킬이 호출을 유도하는 `usage` 명령은 macOS 키체인이나 `~/.claude/.credentials.json`, `~/.codex/auth.json`의 인증 토큰을 읽어 외부 사용량 API를 조회하므로 업무 환경에서는 실행을 차단해야 합니다.

*[그림] 가짜 HOME 환경에서 환경 변수와 설정 파일 양쪽으로 텔레메트리를 끈 상태이며 누적 기록 명령 수는 0건입니다.*

## 유사 도구들과의 역할 구분

기존에 분석한 도구들과의 경계도 명확합니다. [Open Design](2026-12-01-open-design.html)은 시안 제작 데스크톱 앱이면서 최종 MP4 추출 단계에 HyperFrames를 내부 엔진으로 호출합니다. [json-render](2026-12-06-json-render.html)는 제한된 컴포넌트 카탈로그의 JSON 명세를 받아 Remotion 등 여러 타깃으로 그리는 방식인 반면, HyperFrames는 에이전트가 카탈로그 부품을 가져다 HTML 마크업 자체를 직접 편집하게 합니다.

스킬 배포 측면에서는 [skills CLI](2026-12-04-skills-cli.html)를 고정 버전으로 내장 호출해 `init`과 `skills update`를 처리하며, 헤드리스 브라우저는 이번 검증처럼 [Playwright](2026-12-04-playwright-cli.html) 캐시의 Chrome 바이너리를 공유해 쓸 수 있습니다. 렌더링 픽셀 일관성이 브라우저 버전에 종속되므로 팀 단위 운영 시에는 Chrome 바이너리 버전도 함께 고정하는 편이 안전합니다.

## 프런트엔드 팀 도입 기준과 초기 설정 3가지

코드나 수치 데이터가 바뀔 때마다 반복 생성해야 하는 단편 영상에 가장 잘 맞습니다. 릴리스 노트 요약 클립, 지표 상승 차트, 전후 코드 비교, 신기능 안내 영상을 CI에서 PR마다 자동 생성하거나 디자인 토큰 변경 시 일괄 재렌더링할 수 있으며 `data-composition-variables` 속성으로 변수값만 바꿔 다수의 파생 영상을 찍어 낼 수도 있습니다.

반면 실사 인물 편집이나 장시간 영상 컷 편집은 유료 Studio와 생성 모델 영역에 속하며, 실시간 외부 상태나 물리 엔진에 의존하는 화면 역시 정적 비디오 클립으로 구워 넣어야 한다고 `remotion-to-hyperframes` 문서가 직접 한계를 명시하고 있습니다.

팀 프로젝트에 도입할 때는 세 가지 원칙을 먼저 고정해야 합니다. 첫째, 개발자 로컬과 CI 환경 모두 `HYPERFRAMES_NO_TELEMETRY=1`을 기본 주입합니다. 둘째, 계정이 불필요한 로컬 렌더링 및 검사와 HeyGen 과금 계정이 연결되는 `cloud`, `share`, `reverse`, `media-use` 명령을 분리해 에이전트 도구 허용 목록에서 유료 명령을 제외합니다. 셋째, 하루에도 수차례 버전이 올라가므로 `package.json`에 정확한 버전을 고정하고 스킬이 `npx`로 최신판을 임의 실행하지 못하게 막습니다.

## 활용 시나리오

### 릴리스 노트를 단편 요약 영상으로 자동 제작

직접 제작해 검증했습니다. 카탈로그의 `code-diff`와 `animated-bar-chart`를 조합해 코드 변경점과 번들 크기 차트를 담은 14초 영상을 7.9초 만에 뽑아냈으며 한글 폰트 링크만 별도로 추가하면 됩니다.

### PR마다 CI에서 데모 영상을 결정적으로 재생성

일부 단계까지 확인했습니다. 동일 설정에서 2회 렌더링 결과물이 md5 해시까지 일치하는 점은 검증했으나 실제 CI 워크플로 연동은 하지 않았으며 러너 코어 수에 따라 워커 수가 달라지면 SSIM 비교를 병행해야 합니다.

### 코딩 에이전트에 제품 소개 영상 초안 제작 위임

직접 실행해 검증했습니다. Claude Haiku가 제공된 배경 영상과 음악으로 10초 소개 영상을 4회 연속 완성했고 회당 비용은 2~3센트였습니다. 단, 한글 글꼴 선택과 배경 오버레이 명도는 사람이 마지막에 확인해야 합니다.

### 기업 라이선스 부담이 있는 Remotion 장면의 이전 검토

구상 단계의 시나리오입니다. 5초 차트 장면을 양쪽에 구현해 속도와 해시 재현성만 대조했으며 `remotion-to-hyperframes` 스킬을 활용한 실제 프로덕션 코드 이전은 수행하지 않았습니다.

## 최종 판정: 초기 비활성 설정과 버전 고정을 전제로 조건부 권장

HyperFrames는 화면 실시간 녹화 대신 프레임별 가상 시각 주입을 택해 표준 HTML과 CSS만으로 바이트 단위 재현성을 달성하고 에이전트 자율 편집 효율까지 확보한 도구입니다. 다만 상용 플랫폼 유입을 겸하는 구조 탓에 기본 텔레메트리 활성, 전역 스킬 자동 설치, 최신판 자동 호출 같은 기본값이 켜져 있으므로 로컬 렌더링 도입 시에는 해당 옵션들을 먼저 끄고 버전을 고정해 운영하기 바랍니다.

```
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.33
npx hyperframes init my-video --example blank --skip-skills
cd my-video
npx hyperframes check
npx hyperframes render -o renders/out.mp4 --strict
```

## 부록: 실행 환경과 측정 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, FFmpeg 9.0.1, Playwright 캐시 내 chrome-headless-shell 지정, hyperframes 0.10.33, Remotion 4.0.549, Claude Code `claude -p --model haiku` |
| 설치 및 첫 렌더링 시간 | `npm i -D` 설치 2초, 1080p 6초 첫 렌더링 4.6초, 전체 검증 약 1시간 소요 |
| 라이선스 및 스타 | Apache-2.0, 스타 98,460개, 포크 9,435개 (2026-12-11) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/hyperframes` (431MB, 얕은 클론) |
| 작업 폴더 외부 잔여물 | `add` 실행 시 시스템 클립보드 덮어쓰기 발생 및 `claude -p` 실행에 따른 Claude Code 자체 세션 기록 생성. 에이전트가 `/tmp`에 생성한 확인용 PNG 3개와 빈 폴더는 즉시 삭제했으며 나머지 모든 설정과 캐시는 작업 폴더 내 가짜 HOME에 격리됨 |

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
