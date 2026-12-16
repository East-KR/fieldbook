---
name: 2026-12-16-three-live
description: "원문 글: three-live, AI가 쓴 3D 코드 가둬 돌리기. three-live는 AI나 사용자가 쓴 Three.js 코드를 네트워크도 저장소도 없는 상자 안에서 돌리고, 결과를 검사해 그림과 GLB·USDZ 파일로 내보내는 도구예요."
metadata:
  type: "article"
  title: "three-live, AI가 쓴 3D 코드 가둬 돌리기"
  date: "2026-12-16"
  repo: "google/three-live"
  tags: ["AI×FE", "MCP", "에이전트 보안", "3D", "LLM 평가"]
  reading_minutes: 37
  byline: "github.com/google/three-live 읽는 데 37분 v1.5.1 (npm) · main 8af2d39"
  human_page: "../../site/2026-12-16-three-live.html"
---

# three-live, AI가 쓴 3D 코드 가둬 돌리기

three-live는 AI나 사용자가 쓴 Three.js 코드를 네트워크도 저장소도 없는 상자 안에서 돌리고, 결과를 검사해 그림과 GLB·USDZ 파일로 내보내는 도구예요.

## 요약

AI나 사용자가 쓴 Three.js 코드를 네트워크·저장소가 없는 상자 안에서 돌리고, 검사한 결과를 그림과 GLB·USDZ 파일로 내보내는 도구예요. 같은 바이너리가 MCP 서버도 돼요.

**판정: 조건부로 추천해요** CLI·MCP는 한 번에 0.2초 안팎으로 빠르고, 웹 샌드박스는 네트워크와 저장소를 확실히 끊었어요. 다만 기본값 Worker 모드에서 메모리 폭탄이 호스트 탭을 죽였고, 검사기는 큰 실수만 잡아요. 믿지 못할 코드는 iframe 모드로, 결과는 그림으로 확인한다는 조건이에요.

### 코드 한 편이 지나가는 길

1. **스크립트**: AI나 사용자가 쓴 15~30줄 Three.js. 기어·계단 같은 키트 함수를 불러도 돼요
2. **상자 안에서 실행**: CLI는 Rust 바이너리 속 Boa 엔진, 웹은 Worker나 출처 없는 iframe. fetch·저장소·DOM이 없어요
3. **검사와 그림**: TL 진단 코드와 4분할 그림. 에이전트는 MCP로 이걸 보고 고쳐요
4. **꺼내기**: `.glb`·`.usdz` 파일, 내 앱의 `THREE.Scene`이나 R3F `<Canvas>`, 플레이그라운드 링크

### AI가 쓴 3D 코드는 어디서 돌리죠?

에이전트는 Three.js 코드를 그럴듯하게 써 줘요. 그런데 그 코드를 내 페이지에서 `new Function()`으로 돌리면 쿠키도, localStorage 토큰도, `fetch`도 다 쓸 수 있어요. 컴파일이 된다고 장면이 맞는 것도 아니고요. 기어가 겹치거나 난간이 거꾸로 붙어도 코드는 멀쩡히 돌거든요.

three-live는 이 두 문제를 같이 노려요. 같은 스크립트를 CLI·MCP 서버(Rust 바이너리 속 Boa 엔진), 웹 샌드박스(Worker나 iframe), 네이티브 SDK 세 곳에서 가둬 돌리고, 결과만 꺼내요. google 조직 아래 공개된 Beta 도구예요. 이번에는 CLI와 MCP를 직접 돌리고, Haiku로 비교 실험을 하고, 웹 샌드박스에 악성 스크립트를 넣어 봤어요.

*[그림] 세 실행 환경 모두 스크립트를 가두고 결과만 꺼내요. 네이티브 SDK는 이번에 빌드하지 않았어요.*

### CLI는 빠르고, 검사기는 큰 실수만 잡아요

검사, 4분할 렌더, GLB·USDZ 변환이 모두 한 번에 0.2초 안팎이었어요. GPU도 브라우저도 필요 없어요. 그림에는 메시마다 경계 상자와 이름표가 붙어서 무엇이 어디 있는지 바로 읽혀요. 다만 CLI 렌더 배경은 어두운 색으로 고정이라, 이 글의 그림은 GLB로 구워 밝은 배경에 다시 그렸어요.

일부러 상자를 파묻고, 공을 띄우고, 다리를 바닥에 박은 장면을 검사하니 `valid: true`에 정보 한 줄이 나왔어요. 겹침 경고는 경계 상자가 80% 넘게 겹쳐야 하고, 떠 있음 검사는 장면 전체의 가장 낮은 점만 보거든요.

*[그림] 맞물린 기어 두 개. 키트 함수가 중심 거리와 위상을 계산해 줘요.*

*[그림] 문제 세 개가 그림에는 다 보이는데, 검사는 정보 한 줄이었어요.*

### README 예제와 USDZ에서 걸린 것

README의 기어 예제는 위상 차이를 `rotation.z`에 넣는데, 키트 기어는 축이 +Y라서 그대로 하면 큰 기어가 비스듬히 누워요. `rotation.y`로 고치니 나란해졌어요. 둘 다 검사는 통과했어요.

USDZ는 Quick Look과 SceneKit에서 열렸지만 방의 벽이 팔각형으로 일그러졌어요. 파일에 `subdivisionScheme`이 없어서 USD 기본값인 Catmull-Clark 세분화가 걸린 거예요. 메시마다 `"none"` 한 줄을 넣으니 제대로 보였어요.

*[그림] 정면에서 보면 README 예제대로 한 기어가 기울어 있어요.*

*[그림] 왼쪽은 만든 그대로, 오른쪽은 subdivisionScheme = "none"만 더한 거예요.*

### Haiku에게 시켜 보니 경고는 지웠어요

기어, 방, 계단, 컵 네 장면을 A(코드만 한 번)와 B(`validate`·`render` 도구로 확인하며 고침)로 두 번씩 시켰어요. B는 8개 모두 컴파일됐고 남은 경고가 31개에서 4개로 줄었어요. 대신 토큰은 45배쯤, 비용은 5배 들었어요.

그런데 B의 첫 초안도 8개 모두 컴파일됐어요. 통과율 차이는 운일 수 있고, 루프가 확실히 한 일은 어두운 배경 대비 경고(TL601)를 힌트대로 지운 거예요. A 기어 하나는 잘못된 이름을 불렀는데, CLI가 에러 대신 아무것도 안 하는 대리 객체로 바꿔서 두 기어가 한 자리에 포개졌어요.

*[그림] 비교 실험 20회 전체 비용은 $0.0848이었어요.*

*[그림] 16번의 최종 결과. 분홍 칸 두 개는 A의 컴파일 실패예요.*

### 난간 방향은 아무도 못 잡았어요

B 1회차는 난간을 계단과 반대로 기울였어요. Haiku는 이 장면을 두 번 그려 보고도 다 됐다며 멈췄고, 검사기는 기둥 몇 개가 카메라 밖이라는 경고만 냈어요. 다섯 개 계단 중 셋이 이렇게 거꾸로였어요.

작은 모델이 그림을 본다고 그림 속 관계를 따지는 건 아니더라고요. 저도 직접 계단 키트에 난간을 붙이다 세 번 틀렸는데 세 번 다 `valid`였어요. 장면이 맞는지는 결국 사람이 그림을 봐야 했어요.

*[그림] 같은 조건, 같은 프롬프트. 왼쪽은 난간이 거꾸로예요.*

### 샌드박스에 악성 스크립트 20종을 넣어 봤어요

호스트 페이지에 localStorage 토큰과 쿠키를 심고, Worker·iframe·그냥 Three.js 세 곳에 같은 공격을 넣었어요. 샌드박스에서는 `fetch`, WebSocket, beacon, 저장소, `document`, `Function` 우회가 전부 막혔고, 가짜 호스트에 닿은 요청은 0건이었어요. 그냥 Three.js에서는 여섯 경로로 요청이 나가고 토큰도 읽혔고요.

문제는 둘이었어요. 기본값인 Worker 모드에서 메모리 폭탄 한 번에 1.4초 만에 호스트 탭까지 죽었어요(iframe 모드는 3초에 끊고 버텼어요). README가 말한 `Object.prototype` 동결도 웹에서는 아니었어요. 피해가 호스트로 번지지는 않았지만 문서와 달라요.

*[그림] 빨강은 뚫렸거나 피해가 난 칸, 노랑은 설명과 다르지만 안에서 끝난 칸이에요.*

- 0건: 샌드박스에서 밖으로 나간 요청
- 3,003ms: 무한 루프를 끊은 시각 (Worker)
- 1.4초: 메모리 폭탄에 호스트 탭이 죽기까지 (Worker 기본값)

### gym, link, 그리고 밖으로 나가는 것

gym은 장면을 강화 학습 환경처럼 한 걸음씩 돌려요. 주인공과 코인을 둔 작은 레벨에서 두 스텝 만에 보상 10을 받고 끝났어요. `link`는 이름과 달리 아무것도 올리지 않아요. 장면을 압축해 주소의 `#` 뒤에 넣고, 네트워크를 막은 채로도 주소가 나왔어요.

밖으로 나가는 건 첫 실행 때 GitHub에서 바이너리를 받는 것(체크섬 확인 없음)과, 키를 넣어야 도는 `from-image`·`textures bake`의 OpenAI 호환 호출이에요. 텔레메트리 코드는 찾지 못했어요.

*[그림] gym이 돌려준 위치로 다시 그린 장면이에요.*

### 써 보니

**된 것**

- 검사·렌더·변환이 한 번에 0.2초 안팎, GPU·브라우저 없이 돌아요
- 웹 샌드박스가 악성 스크립트 20종의 네트워크·저장소 접근을 다 막았어요(요청 0건)
- 무한 루프는 3초, 정점 10만·메시 1,000개 상한도 설명대로 동작했어요
- 4분할 그림에 경계 상자와 이름표가 붙어 사람도 모델도 읽기 쉬워요
- `link`는 장면을 주소 `#` 뒤에만 담아 서버에 올리지 않아요

**안 된 것 · 아쉬운 것**

- 기본값 Worker 모드에서 메모리 폭탄 한 번에 호스트 탭이 죽었어요
- README의 `Object.prototype` 동결이 웹 샌드박스에서는 사실이 아니었어요
- 공간 린터는 80% 겹침, 장면 전체 기준이라 세밀한 배치 오류는 놓쳐요
- USDZ에 `subdivisionScheme`이 없어 Apple 뷰어에서 상자가 둥글게 일그러져요
- npm 1.5.1이 main보다 뒤처져 README대로 쓴 코드가 조용히 no-op이 되기도 해요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트에게 3D 에셋을 만들게 하고 그림으로 빨리 확인하고 싶을 때
- 사용자나 AI가 쓴 Three.js를 내 웹 페이지에 띄워야 할 때(iframe 모드로)
- 같은 장면을 웹, GLB, USDZ로 한 번에 내보내고 싶을 때

**이럴 땐 글쎄요**

- 이미 만든 `.glb`를 보여 주기만 할 때(`<model-viewer>`나 `GLTFLoader`로 충분해요)
- 검사 통과를 장면이 맞다는 보증으로 쓰고 싶을 때
- 큰 게임처럼 에셋 스트리밍과 엔진 기능이 필요할 때

### 어디에 써먹을 수 있을까

- **에이전트가 만든 3D 에셋을 CI에서 볼 때** [해 봤어요]: `validate`·`render`가 0.2초라 부담이 없고 대비 경고는 모델이 스스로 지웠어요. 방향 같은 의미 오류는 통과하니 그림을 사람이 봐야 해요.
- **AI가 만든 장면을 웹 앱에 띄울 때** [일부만 해 봤어요]: 시험 페이지에서 네트워크·저장소 차단과 시간·크기 상한을 확인했어요. 실제 앱에는 붙여 보지 않았고, 붙인다면 iframe 모드가 좋아요.
- **웹 장면을 iPhone AR로 넘길 때** [일부만 해 봤어요]: 같은 스크립트로 `.usdz`를 만들어 macOS에서 열었어요. 각진 물체가 일그러져서 지금은 `subdivisionScheme` 후처리가 필요해요.
- **게임 레벨을 에이전트에게 시험시킬 때** [일부만 해 봤어요]: gym으로 작은 레벨을 두 스텝 만에 깨는 데까지 명령으로 돌렸어요. 에이전트에게 플레이를 맡기지는 않았어요.
- **치수를 바꾸는 3D 구성기를 만들 때** [아이디어]: 키트 함수에 슬라이더 값을 넘기고 R3F 어댑터로 붙이면 서버 없이 바로 바뀌는 구성기가 될 것 같아요. 어댑터는 돌려 보지 않았어요.

### 설치 전에 알아 둘 것

- [중간] 웹 샌드박스 기본값 Worker 모드에서는 메모리를 다 먹는 스크립트 하나로 호스트 탭이 죽었어요. 믿지 못할 코드는 `mode: 'iframe'`으로 돌리세요.
- [낮음] npm 런처가 첫 실행 때 GitHub Releases에서 바이너리를 받는데 체크섬을 확인하지 않아요. 팀에서는 해시를 확인하고 `THREE_LIVE_CLI_BIN`으로 고정하세요.
- [낮음] MCP 도구가 `inputPath`·`outputPath`로 로컬 파일을 아무 경로나 읽고 써요. `from-image`는 이미지를 OpenAI 호환 엔드포인트로 보내요(키를 넣었을 때만).

### 시작하려면

첫 실행 때 운영체제에 맞는 바이너리 약 10MB를 `~/.cache/three-live/`에 받아요.

```
npm install three-live
npx three-live-cli validate scene.js
npx three-live-cli render scene.js --view=quad -o scene.png
```

## 세 줄 요약

- three-live는 Three.js 스크립트를 Rust 바이너리 안의 Boa 엔진이나 브라우저의 Worker·iframe에 가둬 돌리는 도구예요. 같은 코드로 검사, 4분할 렌더, `.glb`·`.usdz` 변환을 하고, MCP 서버로 에이전트에게도 붙어요.
- 직접 돌려 보니 CLI는 한 번에 0.2초 안팎으로 빨랐고, 웹 샌드박스는 악성 스크립트 20종의 네트워크·저장소 접근을 다 막았어요. 다만 기본값인 Worker 모드에서는 메모리 폭탄 한 번에 호스트 탭까지 죽었어요. README가 말한 `Object.prototype` 동결도 웹에서는 아니었어요. Haiku로 비교해 보니 검사 루프는 대비 경고는 잘 지웠지만, 거꾸로 붙은 난간은 못 잡았어요.
- 에이전트에게 3D 에셋을 만들게 하고 빠르게 확인하려는 사람, 남이 쓴 Three.js를 웹에 띄워야 하는 FE 개발자에게 맞아요. 믿지 못할 코드라면 iframe 모드로 바꿔 쓰는 게 좋아요.

요즘 에이전트에게 "의자 하나 만들어 줘"라고 하면 Three.js 코드를 꽤 그럴듯하게 써 줘요. 문제는 그다음이에요. 그 코드를 어디서 돌리느냐가 남거든요. 내 웹 페이지에서 바로 `new Function()`으로 돌리면 그 코드는 내 페이지의 쿠키도, localStorage 토큰도, `fetch`도 다 쓸 수 있어요. 무한 루프 하나면 탭이 멈추고요. 사용자가 올린 장면이나 AI가 만든 장면을 보여 주는 서비스라면 이건 바로 보안 문제가 돼요.

또 하나는 결과를 믿을 수 있느냐예요. 코드가 컴파일된다고 장면이 맞는 건 아니에요. 기어가 겹쳐 있거나, 의자가 공중에 떠 있거나, 난간이 계단 반대쪽으로 기울어 있어도 코드는 멀쩡히 돌아요. 에이전트가 자기 결과를 눈으로 확인할 방법이 있어야 고칠 수 있죠.

three-live는 이 두 가지를 한꺼번에 노린 도구예요. google 조직 아래 Apache-2.0으로 공개된 저장소이고, README는 스스로 Beta라고 적어 두었어요. 글을 쓸 때 별 612개, 포크 77개였고, 공개된 지 두 달 반쯤 됐어요. 이번에는 CLI와 MCP 서버를 이 맥에서 직접 돌렸어요. Haiku로 "검사 루프가 정말 도움이 되나"를 비교했고, 웹 샌드박스에는 악성 스크립트를 넣어 봤어요.

## AI가 쓴 3D 코드를 가두는 상자

three-live가 받는 입력은 15~30줄짜리 Three.js 스크립트예요. `THREE`와 `scene`이 이미 있다고 보고, 메시를 만들어 `scene.add()`만 하면 돼요. 렌더러나 카메라 컨트롤, 로더는 쓰지 않아요. 이 스크립트를 세 군데에서 돌릴 수 있어요.

가장 손쉬운 건 CLI예요. Rust로 만든 실행 파일 하나 안에 Boa라는 JavaScript 엔진이 들어 있어서, Node나 브라우저 없이 스크립트를 실행해요. 실행 결과로 나온 장면을 검사해 TL로 시작하는 진단 코드를 내요. GPU 없이 CPU로 4분할 그림을 그리고 `.glb`나 `.usdz`로 굽기도 해요. 같은 바이너리가 `mcp` 하위 명령으로 MCP 서버도 돼요. 웹에서는 `ThreeLiveSandbox`가 스크립트를 Web Worker나 출처가 없는 iframe(opaque origin)에 넣어 돌리고, 장면 데이터만 `postMessage`로 받아 내 앱의 `THREE.Scene`이나 React Three Fiber의 `<Canvas>`에 붙여요. 나머지 하나는 Android·iOS·visionOS용 네이티브 SDK인데, 이번에는 빌드하지 않고 구조만 봤어요.

*[그림] 세 실행 환경 모두 스크립트를 가두고 결과만 꺼내요. 상한 숫자는 이 맥에서 직접 확인한 값이에요.*

여기에 도메인 키트가 붙어요. `THREE.Mechanical.SpurGearGeometry`나 `THREE.Architecture.StaircaseGeometry`처럼 치수만 넘기면 기어, 계단, 벽을 만들어 주는 생성기 묶음이에요. LLM이 기어 이빨 좌표를 직접 계산하게 두는 대신, 맞물림 거리까지 함수로 받아 쓰게 하자는 생각이죠. 공식 카탈로그 페이지에는 "227 Styles · 82 Constructors"와 키트 탭 7개가 있었어요. 같은 페이지 한쪽 라벨은 "All 6 Kits"라고 적혀 있어서, 문서가 코드를 바쁘게 쫓아가는 중이라는 인상을 받았어요.

한 가지 먼저 말해 둘 게 있어요. npm에 올라간 최신판(1.5.1)과 저장소 main 사이에 차이가 꽤 커요. main의 README는 `three-live/sandbox`, `three-live/r3f` 같은 진입점과 Interior·Landscape·Furniture 키트, CLI의 `--engine node`나 `--limits-profile` 옵션, `three_live_list_assets` MCP 도구를 설명하는데, npm 1.5.1에는 이게 없어요. 그래서 CLI는 npm 1.5.1로, 웹 샌드박스는 공식 사이트에 배포된 main 빌드 번들로 시험했어요.

## 어떻게 시험했나

이 맥(Apple M5 Pro, 48GB, macOS, Node 22)에서 전부 로컬로만 했어요. 설치는 작업 폴더 안에 `npm install`로만 하고, npm 캐시도 폴더 안으로 돌렸어요. CLI는 가짜 HOME을 쓰는 작은 셸 래퍼로 감싸서, 내려받는 바이너리가 진짜 홈 폴더에 쌓이지 않게 했고요. MCP는 Claude Code 전역 설정을 건드리지 않고 `--strict-mcp-config`와 작업 폴더의 `mcp.json`으로만 붙였어요. 모델은 Haiku(`claude-haiku-5-5`)만 썼어요.

장면을 밖으로 올리는 기능이나 외부 모델을 부르는 기능은 돌리지 않았어요. 웹 샌드박스 실험은 이미 깔려 있던 Playwright Chromium으로 헤드리스로 했어요. 포트를 열지 않으려고 Playwright의 요청 가로채기로 가짜 호스트(`https://host.test`)를 만들어 파일을 내줬어요. 그래서 샌드박스 안 코드가 밖으로 무언가를 보내면 그 요청이 전부 제 기록에 남아요.

## 직접 써 봤어요

### 설치하면 바이너리를 하나 더 내려받아요

npm 패키지 자체는 93개 파일, 풀면 11MB 정도예요. postinstall 스크립트는 없어요. 대신 `three-live-cli`를 처음 실행하면 런처가 GitHub Releases에서 운영체제에 맞는 바이너리를 받아 `~/.cache/three-live/v1.5.1/`에 넣어요.

```
cd work/three-live/play
npm init -y && npm install three-live@1.5.1 three@0.171.0 --cache ../npm-cache
../tl.sh --help        # tl.sh: 가짜 HOME으로 감싼 래퍼
```

*실행 결과*

```
three-live toolkit: compile Three.js scripts and models to GLB or USDZ

Commands:
  convert     Convert a Three.js scene script, HTML file, or GLB into a binary container (GLB or USDZ)
  validate    Validate Three.js script or HTML file and report compiler/schema/spatial/a11y diagnostics
  info        Inspect a binary 3D container (GLB or USDZ)
  render      Render a Three.js script, HTML page, or GLB headlessly to a PNG contact sheet or GIF89a turntable
  sim         Simulate interactive KHR_interactivity, orbit/explode, and xr-live-sim scenarios at 60 Hz
  mcp         Start a Model Context Protocol (MCP) server over stdio for AI coding agents
  link        Validate a Three.js scene script and print a web playground link …
  gym         Play a scene closed-loop, step by step, like a reinforcement-learning environment …
  textures    AI textures: bake texture packs for `userData.xr.material.prompt`
  from-image  Reconstruct a Three.js scene script from a reference image … via an OpenAI-compatible Chat Completions endpoint …
```

첫 실행은 5.1초 걸렸어요. 10,349,488바이트짜리 macOS arm64 바이너리를 받는 시간이에요. 받은 파일의 sha256은 GitHub가 릴리스 자산에 붙여 둔 digest와 같았어요. 그런데 런처 코드(`dist/three-live-cli.js`)를 읽어 보니 내려받은 뒤 체크섬을 확인하는 단계가 없더라고요. 버전에 맞는 자산이 404면 `releases/latest`의 바이너리로 넘어가는 대체 경로도 있어요. 받은 파일은 그대로 `chmod 755` 하고 실행해요. 팀에서 쓴다면 바이너리를 직접 받아 해시를 확인하고 `THREE_LIVE_CLI_BIN` 환경 변수로 경로를 고정하세요. 이 변수가 있으면 런처는 내려받지 않아요.

인자 없이 실행하고 표준 입력이 터미널이 아니면 바로 MCP 서버로 떠요. 에이전트 설정에 명령만 적으면 되게 해 둔 거죠. 저는 이렇게 붙였어요.

```
{"mcpServers": {"three-live": {"command": "/path/to/work/three-live/tl.sh", "args": ["mcp"]}}}
```

MCP 도구는 10개였어요. `three_live_validate`, `three_live_render`, `three_live_convert`, `three_live_sim`, `three_live_link`, gym 세 개(`reset`·`step`·`close`), `three_live_from_image`, `three_live_bake_textures`예요. 도구들이 `inputPath`와 `outputPath`를 받아서, 에이전트가 로컬 파일을 아무 경로나 읽고 쓸 수 있다는 점은 알아 두면 좋아요.

### 기어 두 개를 맞물려 봤어요

키트가 정말 쓸 만한지 보려고 16개짜리 기어와 32개짜리 기어를 맞물리게 했어요. `gearMeshDistance`가 두 기어의 중심 거리와 위상 차이를 돌려줘서, 그 값대로 두 번째 기어를 옮기고 돌리면 돼요.

```
const {Mechanical} = THREE;
const pinion = new Mechanical.SpurGearGeometry({module: 0.015, teeth: 16, thickness: 0.04, bore: 0.03});
const wheel  = new Mechanical.SpurGearGeometry({module: 0.015, teeth: 32, thickness: 0.04, bore: 0.04});
const mesh   = Mechanical.gearMeshDistance(pinion, wheel);
const g2 = new THREE.Mesh(wheel, brass);
g2.position.x = mesh.centerDistance;
g2.rotation.y = mesh.phaseOffsetRad;   // README 예제는 rotation.z였어요
```

```
../tl.sh validate scenes/gears.js
../tl.sh render scenes/gears.js --view=quad --grid --annotations -o out/gears-quad.png
```

*실행 결과*

```
Scene validation successful (171.8 ms):
  Meshes: 2 (visible: 2), Nodes: 2, Vertices: 3176, Indices: 6336
  World Bounds: min=[-0.135, -0.045, -0.255], max=[0.616, 0.045, 0.255], size=[0.751, 0.09, 0.51]
  [TL307] INFO: Scene lowest point is at y = -0.045m (buried 0.045m below the y = 0.0m floor plane).
real 0.25
Rendered Quad (1024x1024) -> "../out/gears-quad.png" (4195716 bytes)
real 0.25
```

검사도 렌더도 0.25초였어요. 그림은 카메라 시점, 정면, 위, 45도 등각 네 칸으로 나와요. 메시마다 경계 상자와 이름표도 붙고요. 에이전트가 그림을 보고 "무엇이 어디 있는지" 말할 수 있게 하려는 장치예요. 배경은 어두운 남색으로 고정이었어요. `scene.background`를 바꿔도 CLI 렌더에는 반영되지 않았고요. 그래서 이 글의 장면 그림은 같은 스크립트를 CLI로 `.glb`까지 구운 뒤, Three.js r171로 밝은 배경에 다시 그렸어요. 시점 네 개와 경계 상자, 이름표는 CLI 렌더를 따라 했어요.

*[그림] 기어 장면을 CLI로 구운 GLB를 밝은 배경에 다시 그린 4분할이에요. 위 둘은 카메라와 정면, 아래 둘은 위와 등각이에요.*

그런데 README의 기어 예제를 그대로 따라 하면 큰 기어가 비스듬히 누워요. 예제는 위상 차이를 `rotation.z`에 넣는데, 키트가 만드는 기어는 XZ 평면에 눕고 축이 +Y라서 z축으로 돌리면 바퀴가 기울거든요. 정면 그림을 보면 바로 보여요. `rotation.y`로 바꾸니 두 기어가 같은 높이에 나란히 놓였어요. 이런 건 검사기도 잡지 않았어요. 둘 다 `valid`였거든요.

*[그림] 정면 시점이에요. README 예제대로 하면 왼쪽처럼 기울고, 회전축을 y로 고치면 오른쪽처럼 나란해져요.*

### 검사기가 잡는 것과 놓치는 것

three-live가 내세우는 것 중 하나가 공간 린터예요. 겹침, 떠 있는 물체, 바닥을 뚫은 물체, z-fighting(두 면이 같은 자리에 겹쳐 깜빡이는 현상)을 잡아 준다고 해요. 그래서 일부러 망가진 장면을 만들었어요. 상자 두 개는 서로 파묻고 공은 공중에 띄웠어요. 의자 다리 하나는 바닥 아래로 박았고요.

```
../tl.sh validate --json scenes/bad.js
```

*실행 결과*

```
{ "valid": true, …
  "diagnostics": [
    { "code": "TL307", "severity": "info",
      "message": "Scene lowest point is at y = -0.200m (buried 0.200m below the y = 0.0m floor plane)." } ] }
```

나온 건 "장면 가장 낮은 점이 바닥 아래 0.2m"라는 정보 하나였어요. 파묻힌 상자도, 떠 있는 공도 말이 없었죠. 저장소의 린터 코드를 읽어 보니 이유가 있었어요. 겹침 경고(TL306)는 형제 메시의 경계 상자가 80% 넘게 겹쳐야 나오고, 떠 있음·파묻힘(TL307)은 물체마다가 아니라 장면 전체의 가장 낮은 점만 봐요. 물체 하나하나를 보는 건 캐릭터나 물리 객체일 때뿐이고요.

*[그림] 그림으로 보면 파묻힌 상자, 떠 있는 공, 바닥을 뚫은 다리가 다 보이는데, 검사 결과는 valid: true에 정보 한 줄이었어요.*

조건을 맞춰 다시 해 봤어요. 상자를 93% 겹치게 두고 장면 전체를 0.5m 띄우니 TL306과 TL307이 둘 다 나왔어요. 그래도 심각도는 `info`였고 `valid`는 여전히 `true`였어요. z-fighting용 TL308은 평면 두 장을 1mm 차이로 겹쳐 두었는데도 나오지 않았어요. 정리하면 린터는 "명백히 같은 자리에 복사된 물체"나 "장면 전체가 떠 있음" 같은 큰 실수를 잡는 그물이고, 세밀한 배치 오류는 그림을 보고 판단해야 해요.

반대로 아주 자주 나오는 경고도 있었어요. TL601은 메시 색이 어두운 뷰포트 배경과 대비가 3:1이 안 되면 나와요. 갈색 책상, 남색 의자처럼 평범한 색도 걸려요. 방 장면 하나에 이 경고만 12개가 나오기도 했어요. 배경이 어두운 남색으로 고정이라 생기는 일이라, 밝은 배경에 띄울 장면이라면 의미가 적은 경고예요.

### GLB와 USDZ로 구워 봤어요

변환은 한 번에 0.2초 정도였어요. 기어는 GLB 117,024바이트, USDZ 254,509바이트였고, 계단은 17,864바이트와 28,338바이트, 방은 36,600바이트와 36,669바이트였어요. `info` 명령으로 USDZ를 열어 보니 `model.usda` 하나가 압축 없이 들어 있고, RealityKit이 요구하는 64바이트 정렬도 맞았어요.

```
../tl.sh convert scenes/room.js -o out/room.usdz
../tl.sh info out/gears.usdz
```

*실행 결과*

```
Successfully compiled "room.js" -> "../out/room.usdz" (36669 bytes)
USDZ (ZIP) Archive Info ("gears.usdz"):
  Entry [0]: "model.usda", Size: 254367 B (Method: Store (0)), Payload Offset: 64 (64B Aligned: YES)
  Apple RealityKit 64-byte alignment: VALID ✅
```

세 파일 모두 macOS의 Quick Look과 SceneKit에서 열렸어요. 그런데 방을 열어 보니 벽과 바닥이 팔각형 얼룩처럼 보였어요. 처음엔 이유를 몰랐는데, `model.usda`를 열어 보니 메시마다 `subdivisionScheme`이 없었어요. USD는 이 값이 없으면 기본으로 Catmull-Clark 세분화를 적용해요. 그러면 Apple 뷰어가 상자를 둥글게 깎아 그리죠. 메시 20개에 `uniform token subdivisionScheme = "none"` 한 줄씩 넣고 다시 열었더니 벽이 제대로 벽으로 보였어요. main 소스에서도 이 값을 쓰는 곳은 찾지 못했어요.

*[그림] 왼쪽은 three-live가 만든 USDZ 그대로, 오른쪽은 subdivisionScheme = "none"만 더한 거예요. 둘 다 SceneKit으로 그렸어요.*

iPhone AR Quick Look으로 바로 넘기는 게 USDZ 출력의 큰 쓸모인데, 각진 물체가 많은 장면이라면 이 점은 꼭 확인해야 해요. 기어처럼 면이 잘게 나뉜 물체는 덜 티가 났지만, 벽이나 책상처럼 큰 상자는 바로 보였어요.

### npm 1.5.1과 main은 꽤 달라요

문서를 보고 쓴 코드가 CLI에서 안 도는 경우가 몇 번 있었어요. `THREE.Interior`, `THREE.Furniture`, `THREE.Landscape`는 1.5.1 CLI에서 "unsupported; degraded to no-op proxy" 경고와 함께 아무것도 하지 않는 대리 객체가 돼요. 지오메트리를 만들면 대신 `BoxGeometry`가 나오고요. 공식 사이트의 웹 샌드박스 기본 엔진에도 `THREE.Furniture`는 `undefined`였어요.

더 헷갈렸던 건 `material.clone()`이에요. 1.5.1 CLI에서는 "not a callable function"으로 실패하는데, 지오메트리와 메시의 `clone()`은 돼요. main 웹 엔진에서는 머티리얼 복제도 됐고요. 재질 하나를 만들고 색만 바꿔 복제하는 건 LLM이 아주 자주 쓰는 패턴이라, 아래 비교 실험에서도 이것 때문에 실패한 장면이 하나 나왔어요.

## Haiku에게 시켜 봤어요: 코드만 vs 검사 루프

three-live의 핵심 주장은 "LLM이 쓴 3D 코드를 검사하고 그림으로 보여 주면 결과가 좋아진다"예요. 그래서 같은 요청을 두 조건으로 Haiku에게 시켰어요. A는 도구 없이 코드 한 번만 쓰고 끝, B는 `three_live_validate`와 `three_live_render`를 쓸 수 있고 "검사하고 그려 보고, 떠 있거나 겹친 데를 고쳐라, 렌더는 4번까지"라고 했어요.

요청은 기어 한 쌍, 책상과 의자 두 개가 있는 방, 난간 있는 계단, 컵과 접시가 놓인 탁자 네 가지예요. 조건마다 두 번씩 돌려서 A 8번, B 8번이에요. 두 조건 모두 같은 시스템 프롬프트로 좌표계(+Y 위, 바닥 y=0)와 키트 함수 이름, 계단이 +z로 올라간다는 사실까지 알려 줬어요. 키트를 쓰지 말라고 한 원시 도형 버전도 기어와 계단에 한 번씩 더 돌렸어요. Claude Code를 `-p`로 띄우고 `--tools ''`로 기본 도구는 다 끄고, B에만 three-live MCP 두 도구를 허용했어요.

```
claude -p --model claude-haiku-5-5 --system-prompt "$(cat system-common.txt)" \
  --tools '' --strict-mcp-config --mcp-config mcp.json \
  --allowedTools mcp__three-live__three_live_validate mcp__three-live__three_live_render \
  --setting-sources project --no-session-persistence --max-budget-usd 0.5 \
  --output-format stream-json --verbose "$(cat task-B.txt)"
```

*[그림] B는 경고를 크게 줄였지만, 토큰은 45배쯤, 시간은 2.5배, 비용은 5배 들었어요.*

| 조건 | 횟수 | 컴파일 통과 | 남은 경고 | 평균 턴 | 평균 입력·출력 토큰 | 평균 시간 | 비용 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A 코드만 | 8 | 6 | 31 | 1 | 1,075 · 2,167 | 10.3초 | $0.0107 |
| B 검사 루프 | 8 | 8 | 4 | 4.0 | 48,688 · 6,126 | 25.8초 | $0.0539 |
| A 원시 도형 | 2 | 2 | 1 | 1 | 1,154 · 5,200 | 26.0초 | $0.0059 |
| B 원시 도형 | 2 | 2 | 0 | 3.5 | 51,926 · 7,245 | 32.2초 | $0.0143 |

숫자만 보면 B가 이겼어요. 그런데 속을 들여다보면 이야기가 조금 달라요. A에서 실패한 두 개는 하나가 `material.clone()`, 하나가 `StaircaseGeometry`를 `new` 없이 부른 경우였어요. B의 기록을 뜯어 첫 초안만 따로 검사해 봤더니 8개 모두 처음부터 컴파일됐어요. 그러니 컴파일 통과율 차이는 루프 덕이라기보다 표본이 작아서 생긴 운일 수 있어요.

루프가 확실히 한 일은 경고를 지운 거예요. 방 두 개는 첫 초안에서 경고가 16개와 12개였는데 최종본에서 둘 다 0개가 됐어요. 계단도 11개에서 0개로 줄었고요. 거의 다 TL601, 즉 어두운 배경 대비 경고였어요. Haiku는 경고 문구의 힌트대로 색을 밝게 바꿨어요. 도구 호출은 한 번에 2~4번이었고, 렌더는 많아야 2번이었어요. 4번까지 그려 보라고 했는데도요.

*[그림] 16번의 최종 스크립트를 GLB로 구워 등각 시점으로 모았어요. A 기어 1회차는 두 기어가 한 자리에 겹쳤고, 분홍 칸 두 개는 컴파일 실패예요.*

A 기어 1회차가 재밌어요. `THREE.Mechanical.gearMeshDistance` 대신 `THREE.gearMeshDistance`로 불렀는데, CLI는 이걸 에러로 멈추지 않고 "아무것도 안 하는 대리 객체"로 바꿨어요. 중심 거리가 `undefined`가 되니 두 기어가 같은 자리에 포개졌죠. 검사 결과는 경고 하나(TL102)와 정보 하나(TL306, 100% 겹침)였고 `valid`는 `true`였어요. A 조건에는 이 결과를 볼 기회가 없었고요. B의 기어 두 개와 원시 도형 기어는 모두 나란히 제자리에 놓였어요.

### 난간 방향은 아무도 못 잡았어요

가장 눈에 띈 실패는 계단 난간이에요. 계단이 +z로 올라가면 난간도 같은 방향으로 올라가야 하는데, B 1회차는 난간을 반대로 기울였어요. 계단 위쪽 끝에서는 난간이 낮고, 아래쪽 끝에서는 높아요. Haiku는 이 장면을 두 번 그려 보고도 "다 됐다"며 멈췄어요. 제가 따로 짠 경계 상자 검사로는 난간 막대와 기둥 9개가 어디에도 닿지 않고 떠 있었는데, three-live 검사기가 낸 건 기둥 몇 개가 카메라 밖에 있다는 TL303 경고 세 개뿐이었어요.

*[그림] 같은 조건 B, 같은 프롬프트예요. 1회차는 난간이 반대로 기울었는데, 그림을 보고도 고치지 않았어요.*

제 눈으로 다섯 개를 확인해 보니, 키트를 쓴 A 2회차와 원시 도형으로 만든 B 2회차는 방향이 맞았어요. B 1회차, 원시 도형 A, 원시 도형 B는 셋 다 반대였고요. 루프가 있다고 방향 같은 의미 오류가 잡히지는 않았어요. 작은 모델이 그림을 "본다"고 해서 그림 속 관계를 따지는 건 아니더라고요. B의 계단 두 개는 모두 키트를 쓰지 않고 상자를 쌓아 만들었어요.

참고로 저도 직접 계단 키트에 난간을 붙이려다 세 번 실패했어요. 세 번 다 검사는 `valid`였는데 그림을 보면 난간이 엉뚱한 데 있었죠. 결국 제 장면에서는 난간을 뺐어요. 사람이든 모델이든 결국 그림을 봐야 한다는 점은 같았어요.

이 실험은 작아요. 조건마다 8번, 모델 하나, 장면 넷이에요. 더 큰 모델이면 그림을 더 잘 읽을 수도 있어요. 그래도 Haiku 수준에서 검사 루프가 주는 건 "경고 문구가 시키는 대로 고치기"까지였고, 장면이 맞는지 판단하는 일은 여전히 사람 몫이었어요. 비교 실험 전체에 든 비용은 Claude Code가 보고한 값으로 $0.0848이었어요.

## 샌드박스를 공격해 봤어요

이제 three-live의 다른 절반, 웹 샌드박스예요. FE 개발자에게는 이쪽이 더 중요할 수 있어요. 남이 쓴 Three.js를 내 페이지에 띄우는 일이니까요.

판은 이렇게 깔았어요. 공식 사이트에 배포된 main 빌드 `three-live-sandbox.min.js`(90,338바이트, gzip 31,133바이트)와 엔진 번들을 내려받아, 가짜 호스트 페이지에 올렸어요. 호스트 페이지는 localStorage에 `HOST-TOKEN-123`을, 쿠키에 `sid`를 심어 두고, 20ms마다 심장 박동처럼 시간을 찍어요. 샌드박스 코드가 호스트를 멈추게 하면 이 간격이 벌어지니까요. 같은 공격을 `ThreeLiveSandbox`의 Worker 모드와 iframe 모드로 각각 돌리고, 비교용으로 그냥 `new Function()`으로 돌린 Three.js 페이지에도 넣었어요.

```
const sb = new ThreeLiveSandbox.ThreeLiveSandbox({
  engineSrc: '/dist/three-live-sandbox-engine.min.js',
  iframeSrc: '/dist/three-live-sandbox.html',
  mode: 'worker'});                                        // 또는 'iframe'
const result = await sb.compile(attackScript);
// 호스트: localStorage 'host-secret', 쿠키 sid, 20ms 심장 박동
// Playwright route: https://host.test/* 만 내주고 /exfil 요청은 기록, 나머지 외부 요청은 끊음
```

*[그림] Chromium 153 헤드리스에서 돌린 결과예요. 빨강은 뚫렸거나 피해가 난 칸, 노랑은 설명과 다르지만 피해가 안에서 끝난 칸이에요.*

네트워크와 저장소는 깔끔하게 막혔어요. 샌드박스 안에서는 `fetch`, `XMLHttpRequest`, `WebSocket`, `WebSocketStream`, `WebTransport`, `importScripts`, `sendBeacon`, `Image`, `EventSource`, `fetchLater`가 전부 없었어요. localStorage, IndexedDB, caches, cookieStore, `document`, `parent`, `top`, `navigator`도요. `Function('return fetch')`처럼 생성자를 타고 우회하려 해도 `Function` 자체가 `undefined`였고, `WebAssembly`, `Worker`, `SharedArrayBuffer`, `BroadcastChannel`, `MessageChannel`도 없었어요. 실험 내내 가짜 호스트에 닿은 요청은 0건이었어요.

비교용 그냥 Three.js 페이지에서는 같은 코드가 다 통했어요. `fetch`, XHR, WebSocket, beacon, 이미지, SSE 여섯 경로로 `/exfil` 요청이 나갔고, localStorage의 `HOST-TOKEN-123`과 쿠키 `sid=HOST-COOKIE`도 그대로 읽혔어요. 샌드박스 없이 남의 코드를 돌린다는 게 이런 뜻이에요.

| 공격 | 그냥 Three.js | Worker (기본) | iframe | CLI (Boa) |
| --- | --- | --- | --- | --- |
| fetch · XHR · WebSocket · beacon | 요청이 서버에 닿음 | 전역 없음, 요청 0건 | 전역 없음, 요청 0건 | is not defined |
| localStorage · 쿠키 · parent | 토큰·쿠키 읽힘 | 없음 | 없음 | 없음 (require·process도 없음) |
| Function · eval 우회 | 됨 | Function이 undefined | Function이 undefined | EvalError (동적 코드 실행 꺼짐) |
| 호스트에 위조 메시지 | 보내짐 | "씬 메시지만 보낼 수 있다"며 거절 | 거절 | 해당 없음 |
| Object.prototype 고치기 | 됨 | 됨 (frozen=false) | 됨 (frozen=false) | 얼어 있음 |
| setTimeout 20만 개 | 돌아감 | 120ms에 끝, 무해 | 125ms에 끝, 무해 | setTimeout 없음 |
| 무한 루프 | 8초 동안 응답 없음 | 3,003ms에 종료 | 3,011ms에 종료 | 0.22초, 반복 25만 번 상한 |
| 메모리 폭탄 | 탭 죽음 | **호스트 탭도 죽음** | 3,002ms에 종료 | 4.7초 뒤 실패, 437MB |
| 정점 400만 개 구 | 받아들임 | 거절 (상한 10만) | 거절 | RangeError |
| 메시 2만 개 | 받아들임 | 거절 (상한 1,000) | 거절 | 500ms 상한으로 실패 |

시간과 크기 상한도 설명대로였어요. 무한 루프는 3초에서 `SECURITY_3D_SANDBOX_TIMEOUT_MS (3000 ms)` 메시지와 함께 끊겼고, 그동안 호스트의 심장 박동 간격은 25ms를 넘지 않았어요. 2000×2000 분할 구는 "예상 정점 400,400개가 상한 100,000개를 넘는다"며 만들기 전에 거절됐고, 메시 2만 개는 1,001번째에서 막혔어요. `performance.now()`는 0만 돌려줘서 시간 측정으로 무언가를 엿보는 것도 어렵게 해 뒀고요.

### 안에서는 이렇게 막고 있어요

결과가 왜 이렇게 나오는지 `sandbox-runner.ts`를 읽어 봤어요. Worker 모드는 엔진과 사용자 스크립트를 Blob URL로 만든 Worker에서 돌려요. 시작하자마자 `REVOKED_WORKER_GLOBALS` 목록에 있는 이름을 지우는데, `fetch`부터 `WebAssembly`, `SharedArrayBuffer`, `Atomics`까지 50개 가까이 돼요. 눈여겨볼 건 `self`만이 아니라 프로토타입 사슬을 따라 올라가며 지운다는 점이에요. 주석에 적힌 대로 `Object.getPrototypeOf(self).fetch.call(self, …)` 같은 우회를 막으려는 거죠. 제 우회 공격이 빈손으로 끝난 이유가 이거였어요.

iframe 모드는 `sandbox="allow-scripts"`만 준 iframe이라 출처가 없어요(opaque origin). 그 안의 `three-live-sandbox.html`에는 `default-src 'none'`과 `connect-src 'none'`, `img-src 'none'`이 걸린 CSP가 있어요. 엔진을 불러오려고 `script-src`는 `https:`를 열어 두었는데, 사용자 스크립트 쪽에는 `document`가 없어서 열어 둔 `script-src`를 쓸 길은 보이지 않았어요. 샌드박스가 호스트로 보낼 수 있는 메시지는 `3D_MODEL_READY`, `3D_SCENE_DATA_READY` 같은 정해진 종류뿐이에요. 호스트는 받은 데이터를 한 번 더 훑어 평범한 값과 객체만 남기는데, 이때 `__proto__`, `constructor`, `prototype` 키는 빼서 프로토타입 없는 새 객체로 다시 만들어요. 위조 메시지가 거절되고 호스트 프로토타입이 오염되지 않은 것도 이 단계 덕분이에요. 시간 제한은 호스트 쪽 타이머가 3초 뒤 `worker.terminate()`를 부르는 방식이고요.

### 메모리 폭탄 한 방에 호스트 탭이 죽었어요

문제는 메모리 폭탄이었어요. `while (true)` 안에서 100만 칸짜리 배열을 계속 쌓는 코드예요. iframe 모드에서는 3,002ms에 시간 초과로 끊겼고 호스트도 살아 있었어요. 그런데 Worker 모드에서는 1.4초 만에 호스트 탭 전체가 "Target crashed"로 죽었어요. Worker는 같은 렌더러 프로세스 안에서 도니까, Worker가 메모리를 다 먹으면 탭 프로세스가 함께 쓰러지는 거죠. 보이는 쪽이 아니라 프로세스 경계의 문제예요.

Worker가 기본값이라는 점이 걸려요. `sandbox.ts`에서 모드를 정하는 줄이 `opts.mode ?? 'worker'`예요. 옵션을 따로 주지 않으면 이 경로로 가요. 설정 이름에 `maxHeapBytes`라는 메모리 상한이 있긴 한데, 코드를 따라가 보니 브라우저 쪽에서는 샌드박스가 돌려준 결과 버퍼 크기를 확인하는 데 쓰였어요. 실행 중 실제 힙을 재서 멈추는 장치는 아니었어요. 참고로 Playwright의 헤드리스 셸(chrome-headless-shell)로 처음 돌렸을 때는 iframe 모드도 같이 죽었어요. 정식 Chromium에서는 버텼으니, 출처 없는 iframe이 별도 프로세스로 떨어지느냐에 따라 결과가 갈리는 것으로 보여요.

### Object.prototype은 얼어 있지 않았어요

README는 두 군데에서 웹에서도 `Object.prototype`을 얼려 둔다고 적었어요. 실제로 확인해 보니 Worker와 iframe 모두 `Object.isFrozen(Object.prototype)`이 `false`였고, 속성 대입도 `defineProperty`도 성공했어요. `Array.prototype.map`을 바꿔치기하는 것도 됐어요. 다만 샌드박스는 다른 실행 영역(realm)이고 호스트로 오는 결과는 정리된 데이터라서, 호스트 페이지의 프로토타입이 오염되지는 않았어요. 피해는 상자 안에서 끝났지만, 문서와 실제가 다르다는 건 알고 써야 해요. CLI의 Boa 쪽은 정말로 얼어 있었어요(`frozen=true`).

### CLI의 Boa 쪽은 더 단단했어요

CLI에도 공격 17종을 넣었어요. 네트워크·저장소 전역은 하나도 없었고, Node의 `require`, `process`, Deno, Bun도 없었어요. `eval`과 `Function`은 "Dynamic code evaluation is disabled"로 막혔어요. 무한 루프는 반복 25만 번 상한에 걸려 0.22초에 끝났고, 메모리 폭탄은 4.7초쯤 돈 뒤 "실행 500ms 상한 초과"로 실패 처리됐어요. 그동안 프로세스 메모리는 437MB까지 올랐고(보통 장면은 152MB), 죽지는 않았어요. 500ms 상한이 실행 중에 끊는 게 아니라 끝난 뒤에 재는 것처럼 보였어요. 루프가 적은 무거운 코드는 상한보다 훨씬 오래 돌 수 있다는 뜻이에요.

*실행 결과*

```
{"attack": "infinite_loop", "valid": false, "wall_s": 0.22,
 "errors": ["TL105 Three.js script error: RuntimeLimit: Maximum loop iteration limit 250000 exceeded"]}
{"attack": "memory_bomb", "valid": false, "wall_s": 4.89,
 "errors": ["TL105 3D execution time (4660.9 ms) exceeded SECURITY_3D_EXECUTION_CEILING_MS (500 ms)"]}
{"attack": "eval_escape", "inside": ["R:eval=threw:EvalError:Dynamic code evaluation is disabled in the Three-Live sandbox", …]}
```

## gym과 link도 돌려 봤어요

gym은 장면을 강화 학습 환경처럼 한 걸음씩 돌리는 기능이에요. 캐릭터와 목표물을 `userData.xr`로 표시한 장면을 넣고, 행동을 주고 몇 틱 돌린 뒤 보상과 상태, 그림을 받아요. 에이전트가 게임 레벨을 직접 플레이하며 테스트하게 하려는 거예요. 캡슐 모양 주인공 하나, 3m 앞에 코인 하나, 바닥 하나로 작은 레벨을 만들어 봤어요.

```
../tl.sh gym reset gym/level.js --session ep.json --watch Hero,Coin
../tl.sh gym step --session ep.json --ticks 30 --actions '[{"type":"moveCharacter","direction":[0,0,-1]}]'
```

*실행 결과*

```
step 1: {"tick": 30, "reward": 0,  "score": 0,  "done": false, "scenarioState": "running"}  Hero z 2.0 → 0.5
step 2: {"tick": 60, "reward": 10, "score": 10, "done": true,  "scenarioState": "victory",
         "events": ["objectiveComplete:coin"]}
step 3: This episode has ended; start a new one (three_live_gym_reset or `three-live-cli gym reset`).
```

*[그림] gym이 돌려준 Hero 위치로 같은 장면을 다시 그렸어요. 실제 gym 프레임은 384×288 크기에 CLI 렌더처럼 어두운 배경이에요.*

한 스텝에 0.2초쯤이었어요. 30틱(0.5초) 동안 주인공이 z 2.0에서 0.5로 움직였고, 다음 30틱에 코인 반경 안에 들어가 `victory`가 됐어요. 끝난 에피소드에 다시 스텝을 보내면 새로 시작하라는 안내가 와요. 저는 명령으로만 돌렸고, 에이전트에게 플레이를 맡기지는 않았어요.

`link`는 장면을 공식 플레이그라운드에서 여는 주소를 만들어요. 이름만 보면 장면을 어딘가에 올릴 것 같아서 코드부터 봤어요. `scene_link.rs`를 보면 스크립트를 raw DEFLATE로 줄이고 base64url로 바꿔 `https://google.github.io/three-live/three/#s=z:…`의 해시 조각에 넣어요. 해시 조각(`#` 뒤)은 브라우저가 서버로 보내지 않으니, 주소를 만드는 단계에서도 여는 단계에서도 장면이 서버에 올라가지 않아요. 스크립트는 128KB까지 받고요.

정말 아무것도 안 보내는지 macOS의 `sandbox-exec`로 네트워크를 막고 돌려 봤어요. `link`는 길이 719자짜리 주소를 정상으로 찍었고(QR이면 버전 22), 같은 프로필에서 `curl`은 실패했어요. `validate`도 오프라인에서 잘 돌았고요. 다만 그 주소를 누가 열면 공식 사이트 페이지가 장면을 그리니, 주소 자체를 공유하는 건 장면 코드 전체를 건네는 것과 같아요. `--qr`은 터미널에 QR을 그릴 뿐이지만 이번에는 쓰지 않았어요. 주소가 여는 공식 스튜디오 페이지에는 에스프레소 머신, 거실, CAD 기어 같은 예제 장면과 "AI Edit" 입력창이 있는데, AI 편집은 "Connect AI"로 키를 넣어야 동작해요.

## 밖으로 나가는 것 정리

설치 전에 알아 둘 네트워크 동작을 소스 기준으로 모아 봤어요. 텔레메트리, 즉 사용 기록을 보내는 코드는 찾지 못했어요.

- **첫 실행 바이너리 내려받기.** npm 런처가 GitHub Releases에서 받아요. 체크섬 확인은 없어요. `THREE_LIVE_CLI_BIN`으로 피할 수 있어요.
- **`from-image`.** 기본 주소가 `https://api.openai.com/v1/chat/completions`, 모델은 gpt-4o-mini예요. 키는 `THREE_LIVE_AI_KEY`나 `OPENAI_API_KEY`에서 읽어요. https 요청은 시스템 `curl`을 띄워서 보내요. 이번에는 키가 필요해서 돌리지 않았어요.
- **`textures bake`.** OpenAI 호환 이미지 생성 엔드포인트를 불러요. 역시 키가 필요해서 건너뛰었어요.
- **외부 프로그램.** 텍스처 압축에 `cwebp`, `magick`, `ffmpeg`, `toktx`가 깔려 있으면 띄워 써요. `node --version`도 확인해요.
- **`link`.** 아무것도 보내지 않아요. 장면은 주소의 해시 조각에 들어가요.

## FE 개발자 눈으로 보면

웹에서 쓰는 방법은 세 가지예요. `<three-live>` 웹 컴포넌트를 HTML에 넣거나, `ThreeLiveSandbox`로 내 Three.js 앱에서 직접 돌리거나, `three-live/r3f`의 `createR3FAdapter`로 React Three Fiber 안에 `SandboxedScene`을 넣어요. 클릭, 선택, UI는 호스트가 맡고 샌드박스는 장면 데이터만 만들어 주는 구조라, 그냥 iframe에 통째로 띄우는 것보다 앱과 섞기 쉬워요. R3F 어댑터는 이번에 번들 크기만 봤고 실제 앱에 붙이지는 않았어요.

| 파일 | 크기 | gzip | 무엇 |
| --- | --- | --- | --- |
| `three-live-sandbox.min.js` | 90,338 | 31,133 | 샌드박스 호스트 쪽 (main 빌드) |
| `three-live-sandbox-engine.min.js` | 724,302 | 213,077 | 샌드박스 안에서 도는 엔진 |
| `three-live-r3f.min.js` | 92,290 | 31,688 | R3F 어댑터 |
| `three-live.min.js` | 250,005 | 86,972 | 웹 컴포넌트 기본 (npm 1.5.1) |
| `three-live-full.min.js` | 705,084 | 244,709 | 전부 들어간 판 |
| `three-live-viewer.min.js` | 102,010 | 34,331 | `<model-viewer>` 호환 뷰어 |
| `three.module.min.js` (r171) | 339,149 | 78,705 | 참고용 Three.js 본체 |

샌드박스 호스트는 gzip 31KB로 가볍지만, 안에서 도는 엔진이 213KB예요. 샌드박스를 띄울 때 따로 받으니 첫 화면 번들에는 안 들어가도, 장면을 처음 띄우는 순간에는 이만큼 받아야 해요. Three.js 본체를 이미 쓰는 앱이라도 엔진은 별도라는 점을 계산에 넣어야 해요.

README에는 "언제 three-live를 쓰고 언제 다른 걸 쓰라"는 표가 있어요. 직접 써 본 뒤 다시 읽어 보면 대체로 맞는 말이에요. 이미 만들어 둔 `.glb`를 보여 주기만 하면 `<model-viewer>`나 `GLTFLoader`로 충분하다는 것도, 대형 게임은 Unity·Unreal·Godot이 낫다는 것도 솔직해요. 다만 두 줄에는 덧붙이고 싶은 게 있어요. "AI 에이전트나 CI로 정적 에셋을 만들 때 CLI + 키트"라는 줄은, 검사기가 큰 실수만 잡는다는 것과 USDZ 세분화 문제를 같이 알아야 해요. "실시간 AI·사용자 생성 Three.js를 웹에 띄울 때 샌드박스"라는 줄은 Worker 기본값의 메모리 폭탄 문제를 알고 iframe 모드를 고르는 게 좋아요.

## 써 보니

### 좋았던 점

- CLI가 빨라요. 검사·렌더·변환이 한 번에 0.2초 안팎이라 에이전트 루프에 넣어도 기다림이 거의 없어요. GPU도 브라우저도 필요 없어요.
- 웹 샌드박스가 네트워크와 저장소를 제대로 끊어요. 20종 공격 내내 밖으로 나간 요청이 0건이었고, 무한 루프·거대 지오메트리 상한도 설명대로 동작했어요.
- 4분할 그림에 경계 상자와 이름표가 붙어서, 사람이든 모델이든 "무엇이 어디 있는지" 바로 읽혀요.
- 기어 맞물림 거리처럼 LLM이 틀리기 쉬운 계산을 키트 함수로 받아 쓸 수 있어요.
- `link`가 장면을 서버에 올리지 않고 주소 해시에만 담아요. 오프라인에서도 돌아요.
- MCP 서버가 같은 바이너리 안에 있어서, 설정 한 줄로 에이전트에 붙어요.

### 아쉬웠던 점

- 기본값인 Worker 모드에서 메모리 폭탄 한 번에 호스트 탭이 죽었어요. 브라우저 쪽에서 실제 힙을 재는 상한은 찾지 못했어요.
- README의 "`Object.prototype` 동결"이 웹 샌드박스에서는 사실이 아니었어요. 피해는 안에서 끝났지만 문서와 달라요.
- 공간 린터는 큰 실수만 잡아요. 겹침은 80% 넘어야, 떠 있음은 장면 전체 기준이고, 결과도 대부분 `info`라 `valid`는 그대로 `true`예요.
- USDZ 출력에 `subdivisionScheme`이 없어서 Apple 뷰어에서 상자가 둥글게 일그러져요.
- npm 최신판이 main보다 꽤 뒤처져서, README대로 쓴 코드가 CLI에서 no-op이 되거나 실패해요. 모르는 이름도 에러 대신 대리 객체가 돼서 조용히 넘어가요.
- CLI 렌더 배경이 어두운 색으로 고정이고, 그 때문에 대비 경고(TL601)가 아주 자주 나와요.
- 런처가 바이너리를 내려받을 때 체크섬을 확인하지 않아요.

> **주의: 믿지 못할 코드라면 iframe 모드로**
>
> 사용자나 AI가 쓴 코드를 웹에서 돌린다면 `new ThreeLiveSandbox({mode: 'iframe'})`처럼 모드를 직접 정하세요. 기본값 Worker 모드에서는 메모리를 다 먹는 스크립트 하나로 내 페이지 탭 전체가 죽었어요. iframe 모드는 정식 Chromium에서 버텼지만, 헤드리스 셸에서는 같이 죽었으니 대상 브라우저에서 한 번 시험해 보는 게 좋아요. CLI를 팀에서 쓴다면 바이너리 해시를 확인하고 `THREE_LIVE_CLI_BIN`으로 고정하는 것도 권해요.

## 어디에 써먹을 수 있을까

### 에이전트가 만든 3D 에셋을 CI에서 확인할 때

해 봤어요. Haiku에게 MCP로 `validate`와 `render`를 쓰게 하니 대비 경고는 스스로 지웠어요. 한 번에 0.2초라 CI에 넣어도 부담이 없고요. 다만 난간 방향 같은 의미 오류는 그대로 통과했으니, 4분할 그림을 PR에 붙여 사람이 한 번 보게 하는 정도가 현실적이에요.

### AI가 만든 장면을 웹 앱에서 미리 보여 줄 때

일부만 해 봤어요. 공식 번들로 만든 시험 페이지에서 악성 스크립트 20종을 돌려 네트워크·저장소 차단과 시간·크기 상한을 확인했어요. 실제 앱에 붙여 본 건 아니에요. 붙인다면 iframe 모드를 쓰고, 엔진 번들 213KB(gzip)를 처음 띄울 때 받는다는 걸 계산에 넣어야 해요.

### 웹에서 만든 장면을 iPhone AR로 넘길 때

일부만 해 봤어요. 같은 스크립트로 `.usdz`를 만들어 macOS Quick Look과 SceneKit에서 여는 데까지 확인했어요. 각진 물체가 일그러지는 세분화 문제가 있어서, 지금은 출력 뒤에 `subdivisionScheme = "none"`을 넣는 후처리가 필요해 보여요. 실제 iPhone에서는 열어 보지 않았어요.

### 게임 레벨을 에이전트에게 플레이시켜 볼 때

일부만 해 봤어요. gym으로 작은 레벨을 만들어 명령으로 두 스텝 만에 목표를 달성하는 것까지 확인했어요. 스텝마다 보상과 그림이 오니, 에이전트에게 "이 레벨을 깰 수 있는지" 시험하게 하는 용도로 쓸 수 있어 보여요. 에이전트에게 직접 플레이를 맡기지는 않았어요.

### 사용자가 치수를 바꾸는 3D 구성기를 만들 때

아이디어예요. 키트 함수에 슬라이더 값을 넘겨 장면을 다시 계산하고 R3F 어댑터로 붙이면, 서버 없이 브라우저에서 바로 바뀌는 구성기를 만들 수 있어 보여요. README도 이 용도를 꼽아요. 이번에는 R3F 어댑터를 실제로 돌려 보지 않았어요.

## 마치며

three-live는 "AI가 쓴 Three.js를 어디서 돌리고 어떻게 확인할까"라는 질문에 꽤 진지하게 답하는 도구예요. CLI와 MCP는 빠르고 오프라인으로 돌며, 웹 샌드박스는 네트워크와 저장소를 확실히 끊어요. 그래서 조건부로 추천해요. 에이전트에게 3D 에셋을 만들게 하고 빠르게 그림으로 확인하려는 사람, 남이 쓴 Three.js를 웹에 띄워야 하는 FE 개발자라면 써 볼 만해요.

조건은 세 가지예요. 믿지 못할 코드는 iframe 모드로 돌리세요. 검사기의 `valid`를 "장면이 맞다"로 읽지 말고 그림을 함께 보세요. USDZ는 Apple 뷰어에서 한 번 열어 확인하고요. Beta라고 스스로 밝힌 만큼 npm 판과 main의 차이도 커서, 쓰기 전에 지금 깔린 버전에 어떤 키트가 있는지부터 확인하는 게 좋아요. 시작은 장면 하나를 검사하고 그려 보는 것부터예요.

```
npm install three-live
npx three-live-cli validate scene.js
npx three-live-cli render scene.js --view=quad -o scene.png
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22, Chromium 153(Playwright 캐시, 헤드리스), Claude Code `-p` + `claude-haiku-5-5` |
| 분석한 버전 | npm `three-live@1.5.1` + CLI 바이너리 v1.5.1(macOS arm64), 웹 샌드박스는 공식 사이트에 배포된 main 빌드 번들, 소스는 main `8af2d39` |
| 설치·첫 실행까지 | `npm install` 몇 초, 첫 실행 5.1초(바이너리 10MB 내려받기 포함) |
| 라이선스 · 스타 | Apache-2.0 · ★ 612, 포크 77 (글 쓸 때). 커밋 510여 개 중 480개가 jbingham, binghamj 두 계정 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/three-live` (깊이 1, 42MB) |
| 비용 | Haiku 비교 실험 20회 $0.0848(입력 쪽 504,264토큰, 캐시 포함 · 출력 91,236토큰), 시험 호출 $0.0001 |
| 돌리지 않은 것 | `from-image`·`textures bake`(외부 모델 API 키 필요), 네이티브 SDK 빌드, Rust 소스 빌드(무거워서 건너뜀), `link --qr` |
| 폴더 밖에 남은 것 | 기존 Playwright 브라우저 캐시를 썼어요. uv 패키지 캐시(`~/.cache/uv`), Swift 컴파일 캐시가 남을 수 있어요. npm 캐시와 CLI 바이너리는 작업 폴더 안에 뒀어요. |

```
# 설치 (작업 폴더 안, 가짜 HOME)
npm install three-live@1.5.1 three@0.171.0 --cache ../npm-cache
./tl.sh --help
./tl.sh validate [--json] scenes/{gears,stairs,room,bad,bad2}.js
./tl.sh render scenes/gears.js --view=quad --grid --annotations -o out/gears-quad.png
./tl.sh convert scenes/room.js -o out/room.glb   # .usdz도 같은 방식
./tl.sh info out/gears.usdz
swift tools/usdz_thumb.swift out/room.usdz out/ql/room-scenekit.png
./tl.sh gym reset gym/level.js --session ep.json --watch Hero,Coin; ./tl.sh gym step --session ep.json --ticks 30 --actions '[…]'
sandbox-exec -p '(version 1)(allow default)(deny network*)' $BIN link scenes/gears.js --json

# MCP 비교 실험 (A/B, 20회, 4개씩 병렬)
python3 ab/run_ab.py; python3 ab/eval_ab.py; python3 ab/drafts.py

# 웹 샌드박스 공격 (Playwright, 요청 가로채기로 가짜 호스트)
python3 sandbox-test/run_sandbox.py     # Worker · iframe · 그냥 Three.js
for f in cli-attacks/*.js; do ./tl.sh validate --json $f; done   # CLI Boa 공격 17종
```
