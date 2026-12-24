---
name: 2026-12-16-three-live
description: "원문 글: three-live, AI 생성 Three.js 코드 격리 실행과 한계 검증. AI나 사용자가 작성한 Three.js 코드를 네트워크와 저장소가 차단된 샌드박스에서 실행하고, 결과를 검사해 이미지와 GLB, USDZ 파일로 내보내는 도구입니다."
metadata:
  type: "article"
  title: "three-live, AI 생성 Three.js 코드 격리 실행과 한계 검증"
  date: "2026-12-16"
  repo: "google/three-live"
  tags: ["AI×FE", "MCP", "에이전트 보안", "3D", "LLM 평가"]
  reading_minutes: 37
  byline: "github.com/google/three-live 읽는 데 37분 v1.5.1 (npm), main 8af2d39"
  human_page: "../../site/2026-12-16-three-live.html"
---

# three-live, AI 생성 Three.js 코드 격리 실행과 한계 검증

AI나 사용자가 작성한 Three.js 코드를 네트워크와 저장소가 차단된 샌드박스에서 실행하고, 결과를 검사해 이미지와 GLB, USDZ 파일로 내보내는 도구입니다.

## 요약

AI나 사용자가 작성한 Three.js 코드를 네트워크와 저장소가 차단된 샌드박스에서 실행하고, 검사 결과를 이미지와 GLB, USDZ 파일로 내보내는 도구입니다. 동일 바이너리로 MCP 서버도 함께 구동됩니다.

**판정: iframe 모드 격리 조건부 권장** CLI와 MCP는 건당 0.2초 안팎으로 빠르고 웹 샌드박스는 네트워크와 저장소 접근을 모두 차단했습니다. 다만 기본값인 Worker 모드에서 메모리 고갈 공격에 호스트 탭이 종료됐고 공간 린터는 큰 오차만 검출하므로 외부 코드는 iframe 모드로 실행하고 렌더링 결과를 직접 확인해야 합니다.

### 스크립트 격리 실행과 출력 흐름

1. **스크립트 작성**: 15~30줄 분량의 Three.js 스크립트를 입력하며 기어나 계단 같은 도메인 키트 함수를 호출합니다.
2. **격리 실행**: CLI는 Rust 바이너리 내장 Boa 엔진에서, 웹은 Worker나 불투명 출처 iframe에서 네트워크와 저장소 없이 실행합니다.
3. **진단과 렌더링**: TL 진단 코드와 경계 상자가 표시된 4분할 이미지를 생성해 에이전트 수정 루프에 전달합니다.
4. **에셋 변환**: `.glb`, `.usdz` 파일과 앱 내 `THREE.Scene`, R3F `<Canvas>`, 해시 기반 플레이그라운드 링크로 내보냅니다.

### 외부 Three.js 코드를 CLI, 웹 샌드박스, 네이티브 SDK 세 곳에 가둬 실행합니다

에이전트가 생성한 Three.js 코드를 호스트 웹 페이지에서 `new Function()`으로 바로 실행하면 쿠키와 localStorage 토큰, `fetch`에 그대로 접근합니다. 코드가 정상 실행되더라도 기어가 겹치거나 난간 방향이 뒤집힌 배치 오류는 런타임 에러로 잡히지 않습니다.

google 조직 아래 공개된 Beta 도구인 three-live는 동일 스크립트를 Boa 엔진 기반 CLI 및 MCP 서버, Worker나 iframe 기반 웹 샌드박스, 네이티브 SDK에 가둬 실행하고 장면 데이터만 꺼냅니다. 이번 검증에서는 CLI와 MCP 직접 실행, Haiku 기반 수정 루프 비교, 웹 샌드박스 악성 스크립트 20종 주입 실험을 진행했습니다.

*[그림] 세 실행 환경 모두 스크립트를 격리하고 장면 결과만 추출합니다. 네이티브 SDK는 이번에 빌드하지 않았습니다.*

### CLI 실행은 건당 0.2초로 빠르지만 공간 린터는 80% 이상 겹침만 경고합니다

검사, 4분할 렌더링, GLB 및 USDZ 변환이 모두 GPU나 브라우저 없이 건당 0.2초 안팎에 끝납니다. 출력 이미지에는 메시마다 경계 상자와 이름표가 붙습니다. CLI 렌더러 배경이 어두운 남색으로 고정돼 있어 본문 도해는 CLI로 구운 GLB를 밝은 배경에서 동일 4분할 구도로 다시 렌더링했습니다.

상자를 서로 파묻고 공을 공중에 띄운 뒤 의자 다리를 바닥 아래로 내린 장면을 검사하자 `valid: true`와 정보 1건만 출력됐습니다. 겹침 경고(TL306)는 경계 상자가 80% 넘게 겹쳐야 작동하고 부유 판정(TL307)은 개별 물체가 아니라 장면 전체 최하단 점만 검사하기 때문입니다.

*[그림] 맞물린 기어 한 쌍입니다. 키트 함수가 중심 거리와 위상 차이를 계산합니다.*

*[그림] 세 가지 배치 결함이 이미지에는 드러나지만 검사 결과는 통과와 정보 1건이었습니다.*

### README 기어 예제의 회전축 오류와 USDZ 세분화 왜곡을 확인했습니다

README 기어 예제는 위상 차이를 `rotation.z`에 넣지만 키트 기어 축이 +Y 방향이라 그대로 실행하면 큰 기어가 기울어집니다. `rotation.y`로 수정하자 수평으로 맞물렸으며 두 경우 모두 검사기는 정상(`valid`)으로 판정했습니다.

내보낸 USDZ 파일은 macOS Quick Look과 SceneKit에서 열렸으나 방의 직육면체 벽이 팔각형으로 둥글게 일그러졌습니다. `subdivisionScheme` 지정이 빠져 USD 기본값인 Catmull-Clark 세분화가 적용된 탓이며, 메시마다 `"none"`을 추가하자 직각 형태가 복원됐습니다.

*[그림] 정면 시점 비교입니다. README 예제대로 실행한 왼쪽은 기울어 있고 축을 고친 오른쪽은 수평입니다.*

*[그림] 왼쪽은 기본 USDZ 출력이고 오른쪽은 subdivisionScheme = "none"을 추가한 결과입니다.*

### Haiku 수정 루프는 대비 경고를 31개에서 4개로 줄였으나 토큰을 45배 썼습니다

기어, 방, 계단, 탁자 네 장면을 단독 생성(A)과 `validate`, `render` 루프(B)로 각 2회씩 비교했습니다. B는 8건 모두 컴파일됐고 잔여 경고가 31개에서 4개로 줄었으나 입력 토큰이 약 45배, 비용이 5배 증가했습니다.

B의 1차 초안도 8건 모두 컴파일됐으므로 컴파일 통과율 차이는 표본 크기에 따른 우연일 가능성이 있습니다. 루프가 확실히 해결한 항목은 어두운 배경 대비 경고(TL601) 해소를 위한 색상 변경이었습니다. A의 기어 1건은 잘못된 네임스페이스를 호출했으나 CLI가 에러 대신 빈 대리 객체를 반환해 두 기어가 원점에 겹쳤습니다.

*[그림] 비교 실험 20회 전체 모델 비용은 $0.0848이었습니다.*

*[그림] 16회 생성 최종 결과입니다. 분홍색 두 칸은 A 조건의 컴파일 실패입니다.*

### 반대로 기울어진 계단 난간은 린터와 Haiku 모두 검출하지 못했습니다

B 조건 1회차 결과물은 계단 경사와 반대 방향으로 난간이 기울어졌습니다. Haiku는 4분할 이미지를 두 번 렌더링하고도 수정 없이 종료했고, 검사기는 기둥 일부가 카메라 밖이라는 경고만 출력했습니다. 계단 결과물 5건 중 3건에서 같은 역방향 배치가 나타났습니다.

소형 모델이 렌더링 이미지를 입력받는다고 해서 공간적 정합성까지 스스로 교정하지는 못했습니다. 직접 작성한 계단 난간 실험 3회도 모두 `valid`를 받았으나 시각적으로는 어긋나 있었으므로 최종 검수는 사람이 이미지를 확인해야 합니다.

*[그림] 동일 조건과 프롬프트로 생성한 두 회차 비교입니다. 왼쪽은 난간 경사가 반대입니다.*

### 웹 샌드박스 공격 20종 중 네트워크 유출은 0건이나 기본 Worker 모드에서 탭이 종료됐습니다

호스트 페이지에 localStorage 토큰과 쿠키를 심고 Worker, iframe, 비격리 Three.js 세 환경에 공격 스크립트 20종을 주입했습니다. 두 샌드박스에서는 `fetch`, WebSocket, beacon, 저장소, `document`, `Function` 생성자 우회가 모두 차단돼 외부 유출 요청이 0건이었습니다. 비격리 페이지에서는 6개 경로로 요청이 전송되고 토큰과 쿠키가 노출됐습니다.

결함은 두 가지였습니다. 기본값인 Worker 모드에서는 배열을 무한 누적하는 메모리 폭탄에 1.4초 만에 호스트 탭 전체가 종료됐습니다(iframe 모드는 3초 타임아웃으로 방어). README에 적힌 웹 환경 `Object.prototype` 동결 역시 실제로는 적용돼 있지 않았습니다.

*[그림] 적색은 차단 실패 또는 호스트 피해 발생, 황색은 문서 설명과 다르나 샌드박스 내부에 국한된 항목입니다.*

- 0건: 웹 샌드박스에서 외부로 유출된 요청 수
- 3,003ms: 무한 루프 강제 종료 시각 (Worker 모드)
- 1.4초: 기본 Worker 모드에서 메모리 폭탄으로 호스트 탭이 종료된 시간

### 강화 학습용 gym 실행과 서버 전송 없는 해시 기반 link 공유를 확인했습니다

gym 명령은 장면을 강화 학습 환경처럼 스텝 단위로 진행합니다. 캐릭터와 코인을 배치한 레벨에서 2스텝 만에 보상 10을 얻고 종료됐습니다. `link` 명령은 스크립트를 압축해 URL `#` 해시 뒤에 넣으며 네트워크를 차단한 상태에서도 정상 생성됐습니다.

외부 연결이 일어나는 지점은 첫 실행 시 GitHub Releases 바이너리 내려받기(체크섬 미검증)와 API 키 설정 시 동작하는 `from-image`, `textures bake`의 OpenAI 호환 호출뿐이며 별도 텔레메트리 코드는 없었습니다.

*[그림] gym이 반환한 좌표로 재렌더링한 스텝 진행 화면입니다.*

### 검증 결과 요약

**직접 확인한 강점**

- 검사, 렌더링, 포맷 변환이 GPU와 브라우저 없이 건당 0.2초 안팎에 끝납니다.
- 웹 샌드박스가 공격 스크립트 20종의 네트워크 및 저장소 접근을 전수 차단했습니다(유출 0건).
- 무한 루프 3초 제한과 정점 10만 개, 메시 1,000개 상한이 명세대로 작동했습니다.
- 4분할 이미지에 경계 상자와 이름표가 표시돼 위치 파악이 명확합니다.
- `link` 명령이 장면 코드를 URL 해시에만 담아 서버로 업로드하지 않습니다.

**제약과 주의할 점**

- 기본값인 Worker 모드에서 메모리 고갈 스크립트 1회로 호스트 탭 프로세스가 종료됐습니다.
- README에 기재된 웹 샌드박스의 `Object.prototype` 동결이 실제로는 비활성 상태였습니다.
- 공간 린터가 80% 초과 겹침과 장면 전체 최하단만 검사해 세부 배치 오류를 놓칩니다.
- USDZ 출력에 `subdivisionScheme` 지정이 빠져 Apple 뷰어에서 각진 메시가 둥글게 왜곡됩니다.
- npm 1.5.1 배포본이 main보다 뒤처져 README 기준 코드가 빈 대리 객체로 대체되거나 실패합니다.

### 도입 적합성 판단

**적합한 경우**

- 에이전트가 생성한 3D 에셋을 4분할 이미지로 빠르게 검수할 때
- 사용자나 AI가 작성한 Three.js 코드를 `mode: 'iframe'`으로 지정해 웹 페이지에 격리해 띄울 때
- 단일 스크립트를 웹 장면, GLB, USDZ로 함께 내보낼 때

**맞지 않는 경우**

- 이미 제작된 `.glb` 파일을 `<model-viewer>`나 `GLTFLoader` 수준으로 단순 표시만 할 때
- 린터 통과(`valid: true`)만으로 공간 배치 정확성을 무검수 보장하려 할 때
- 대규모 에셋 스트리밍과 물리 엔진이 필요한 게임을 제작할 때

### 활용 시나리오

- **에이전트가 만든 3D 에셋을 CI 파이프라인에서 검수할 때** [직접 확인]: `validate`와 `render`가 0.2초 만에 끝나고 배경 대비 경고는 모델이 자동으로 수정했습니다. 난간 방향 같은 의미 오류는 통과하므로 4분할 이미지를 PR에 첨부해 사람이 확인해야 합니다.
- **AI가 생성한 Three.js 장면을 웹 서비스에 렌더링할 때** [일부 확인]: 테스트 페이지에서 네트워크와 저장소 차단, 실행 시간 및 정점 상한을 검증했습니다. 실서비스 연동 시에는 `iframe` 모드를 지정하고 초기 엔진 번들(gzip 213KB) 크기를 고려해야 합니다.
- **웹 3D 장면을 iPhone AR 뷰어로 내보낼 때** [일부 확인]: 동일 스크립트에서 `.usdz`를 생성해 macOS Quick Look과 SceneKit 로드를 확인했습니다. 직육면체 모서리 왜곡을 막으려면 `subdivisionScheme = "none"` 후처리가 필요합니다.
- **간단한 3D 게임 레벨의 도달 가능성을 시험할 때** [일부 확인]: gym 명령으로 소형 레벨을 2스텝 만에 통과하는 흐름을 CLI에서 확인했습니다. 에이전트 자율 플레이 연동까지는 실행하지 않았습니다.
- **치수 입력에 따라 즉시 바뀌는 3D 제품 구성기를 만들 때** [아이디어]: 도메인 키트 함수에 슬라이더 수치를 넘기고 R3F 어댑터를 연결하면 서버 연산 없이 브라우저 내 구성기를 구현할 수 있습니다. R3F 어댑터는 이번에 직접 실행하지 않았습니다.

### 설치 전 확인 사항

- [중간] 웹 샌드박스 기본값인 Worker 모드는 메모리 폭탄 스크립트에 호스트 탭이 함께 종료되므로 외부 코드는 반드시 `mode: 'iframe'`으로 실행합니다.
- [낮음] npm 런처가 첫 실행 시 GitHub Releases에서 바이너리를 내려받으며 체크섬을 검증하지 않습니다. 팀 환경에서는 해시를 직접 대조한 뒤 `THREE_LIVE_CLI_BIN` 경로를 고정합니다.
- [낮음] MCP 도구가 `inputPath`와 `outputPath`로 로컬 파일 시스템의 임의 경로에 접근할 수 있으며, API 키 설정 시 `from-image`가 외부 OpenAI 호환 서버로 이미지를 전송합니다.

### 설치와 기본 검사 명령

첫 실행 시 운영체제에 맞는 약 10MB 바이너리를 `~/.cache/three-live/` 경로에 내려받습니다.

```
npm install three-live
npx three-live-cli validate scene.js
npx three-live-cli render scene.js --view=quad -o scene.png
```

## 세 줄 요약

- three-live는 Three.js 스크립트를 Rust 바이너리 내장 Boa 엔진이나 브라우저의 Worker, iframe에 가둬 실행하는 도구입니다. 동일 스크립트로 공간 검사, 4분할 렌더링, `.glb` 및 `.usdz` 변환을 수행하고 MCP 서버로도 동작합니다.
- CLI 실행은 건당 0.2초 안팎으로 빨랐고 웹 샌드박스는 악성 스크립트 20종의 네트워크와 저장소 접근을 모두 막았습니다. 다만 기본값인 Worker 모드에서 메모리 폭탄 1회에 호스트 탭이 종료됐고 README에 적힌 웹 `Object.prototype` 동결도 비활성 상태였습니다. Haiku 비교 실험에서 검사 루프는 배경 대비 경고를 줄였으나 반대 방향으로 기울어진 난간은 검출하지 못했습니다.
- 에이전트가 만든 3D 에셋을 빠르게 검수하거나 외부 Three.js 코드를 웹 앱에 표시하려는 프론트엔드 개발자에게 적합하며, 신뢰할 수 없는 코드는 반드시 iframe 모드로 격리해야 합니다.

코딩 에이전트에 3D 장면 작성을 지시하면 실행 가능한 Three.js 코드를 곧잘 생성합니다. 하지만 그 코드를 호스트 웹 페이지에서 `new Function()`으로 바로 실행하면 쿠키와 localStorage 토큰, `fetch` 네트워크 요청에 모두 접근할 수 있고 무한 루프 하나로 탭 전체가 멈춥니다.

런타임 에러가 없다고 해서 장면 배치가 정상인 것도 아닙니다. 기어가 서로 겹치거나 의자가 공중에 떠 있고 계단 난간이 반대 방향으로 기울어져 있어도 코드는 오류 없이 끝납니다.

three-live는 코드 격리와 공간 검증 두 문제를 함께 다루는 도구입니다. google 조직 아래 Apache-2.0 라이선스로 공개된 Beta 저장소이며 작성 시점 기준 스타 612개, 포크 77개를 기록했습니다. 로컬 맥에서 CLI와 MCP 서버를 직접 실행하고, Haiku로 검사 루프 전후 품질을 비교한 뒤 웹 샌드박스에 악성 스크립트 20종을 주입해 격리 경계를 시험했습니다.

## CLI, 웹 샌드박스, 네이티브 SDK 3중 격리 구조

three-live가 받는 입력은 15~30줄 분량의 Three.js 스크립트입니다. 전역에 `THREE`와 `scene`이 준비된 상태에서 메시를 만들어 `scene.add()`만 호출하며 렌더러나 카메라 컨트롤, 외부 로더는 사용하지 않습니다.

동일 스크립트를 세 환경에서 실행할 수 있습니다. CLI는 단일 Rust 실행 파일 안의 Boa JavaScript 엔진으로 Node나 브라우저 없이 스크립트를 돌려 TL 진단 코드와 CPU 기반 4분할 이미지, `.glb`, `.usdz` 파일을 생성하며 `mcp` 하위 명령으로 MCP 서버도 겸합니다. 웹에서는 `ThreeLiveSandbox`가 Web Worker나 불투명 출처(opaque origin) iframe에서 스크립트를 실행하고 직렬화된 장면 데이터만 `postMessage`로 꺼내 `THREE.Scene`이나 React Three Fiber `<Canvas>`에 연결합니다. Android, iOS, visionOS용 네이티브 SDK는 이번 검증에서 빌드하지 않고 구조만 확인했습니다.

*[그림] 세 실행 환경 모두 스크립트를 격리하고 장면 데이터만 추출합니다. 상한 수치는 로컬 맥에서 직접 검증한 값입니다.*

여기에 도메인 키트가 결합됩니다. `THREE.Mechanical.SpurGearGeometry`나 `THREE.Architecture.StaircaseGeometry`처럼 치수만 넘기면 기어, 계단, 벽을 생성하고 기어 맞물림 거리까지 함수로 계산해 줍니다. 공식 카탈로그 페이지에는 227개 스타일과 82개 생성자, 키트 탭 7개가 표시돼 있으나 페이지 한쪽 라벨에는 6개 키트로 적혀 있어 문서 갱신 시차도 보였습니다.

npm 배포 최신판(1.5.1)과 저장소 main 브랜치 사이에는 기능 격차가 있습니다. main README에 적힌 `three-live/sandbox`, `three-live/r3f` 진입점과 Interior, Landscape, Furniture 키트, CLI의 `--engine node`, `--limits-profile` 옵션, `three_live_list_assets` MCP 도구는 npm 1.5.1에 포함돼 있지 않습니다. 따라서 CLI는 npm 1.5.1로, 웹 샌드박스는 공식 사이트에 배포된 main 빌드 번들로 나누어 시험했습니다.

## 시험 환경과 격리 구성

Apple M5 Pro(48GB, macOS, Node 22) 환경에서 모든 검증을 로컬로 진행했습니다. 작업 폴더 내부에만 `npm install`과 전용 캐시를 두었고, CLI는 가짜 HOME 래퍼로 감싸 내려받는 바이너리가 실제 홈 디렉터리에 남지 않게 했습니다. MCP는 전역 설정 변경 없이 `--strict-mcp-config`와 작업 폴더 내 `mcp.json`으로 연결했으며 모델은 `claude-haiku-5-5`를 사용했습니다.

외부 모델 API를 호출하는 명령은 생략했습니다. 웹 샌드박스 검증은 로컬에 캐시된 Playwright Chromium 헤드리스에서 실행했고, 로컬 포트를 여는 대신 요청 인터셉트로 가상 호스트(`https://host.test`)를 구성해 샌드박스 외부 전송 시도를 전수 기록했습니다.

## CLI 실행, 공간 린터, USDZ 변환 검증

### 첫 실행 시 체크섬 검증 없이 10MB 바이너리 내려받기

npm 패키지 자체는 파일 93개, 약 11MB이며 `postinstall` 스크립트는 없습니다. 대신 `three-live-cli`를 처음 실행할 때 런처가 GitHub Releases에서 운영체제별 바이너리를 내려받아 `~/.cache/three-live/v1.5.1/`에 저장합니다.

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

macOS arm64 바이너리(10,349,488바이트) 내려받기를 포함한 첫 실행에는 5.1초가 걸렸습니다. 내려받은 파일의 sha256은 GitHub 릴리스 메타데이터와 일치했으나, 런처 코드(`dist/three-live-cli.js`)에는 해시 대조 단계가 없고 해당 버전 자산이 404를 반환하면 `releases/latest` 바이너리로 대체해 곧바로 실행 권한(`chmod 755`)을 부여합니다. 팀 환경에서는 바이너리 해시를 직접 확인한 뒤 `THREE_LIVE_CLI_BIN` 환경 변수로 경로를 고정하면 자동 다운로드를 건너뜁니다.

인자 없이 비터미널 표준 입력으로 실행하면 즉시 MCP 서버 모드로 전환됩니다.

```
{"mcpServers": {"three-live": {"command": "/path/to/work/three-live/tl.sh", "args": ["mcp"]}}}
```

노출되는 MCP 도구는 `three_live_validate`, `three_live_render`, `three_live_convert`, `three_live_sim`, `three_live_link`, gym 3종(`reset`, `step`, `close`), `three_live_from_image`, `three_live_bake_textures` 총 10개입니다. 각 도구가 `inputPath`와 `outputPath`를 그대로 받으므로 에이전트가 로컬 임의 경로를 읽고 쓸 수 있는 점에 유의해야 합니다.

### README 기어 예제의 회전축 오류 확인

도메인 키트 검증을 위해 톱니 16개 기어와 32개 기어를 맞물렸습니다. `gearMeshDistance`가 반환한 중심 거리와 위상 차이만큼 두 번째 기어를 이동하고 회전시키는 방식입니다.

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

검사와 렌더링 모두 각각 0.25초에 끝났습니다. 4분할 출력은 카메라, 정면, 상단, 45도 등각 네 시점에 메시별 경계 상자와 이름표를 함께 그립니다. 다만 CLI 렌더러 배경이 어두운 남색으로 고정돼 `scene.background` 변경이 반영되지 않으므로, 본문 도해는 동일 스크립트를 CLI로 `.glb` 변환한 뒤 Three.js r171에서 밝은 배경으로 다시 그렸습니다.

*[그림] CLI로 내보낸 기어 GLB를 밝은 배경에서 동일 4분할 시점(상단 좌우: 카메라와 정면, 하단 좌우: 상단과 등각)으로 렌더링한 화면입니다.*

README 기어 예제를 그대로 실행하면 큰 기어가 비스듬히 기울어집니다. 예제는 위상 차이를 `rotation.z`에 대입하지만 키트 기어는 XZ 평면에 놓이고 회전축이 +Y이므로 z축 회전 시 바퀴가 눕기 때문입니다. `rotation.y`로 고치자 수평으로 맞물렸으며, 기울어진 상태에서도 검사기는 `valid`를 반환해 축 오류를 잡아내지 못했습니다.

*[그림] 정면 시점 비교입니다. README 예제대로 실행한 왼쪽은 기어가 기울어 있고 회전축을 y로 수정한 오른쪽은 수평으로 맞물립니다.*

### 공간 린터, 80% 초과 겹침과 장면 최하단만 검출

공간 린터의 검출 범위를 확인하기 위해 상자 두 개를 겹쳐 묻고 공을 공중에 띄운 뒤 의자 다리 하나를 바닥 아래로 관통시킨 결함 장면을 입력했습니다.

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

검사 결과는 장면 최하단 점이 바닥 아래 0.2m라는 정보 1건과 `valid: true`였습니다. 겹친 상자와 공중에 뜬 공은 경고하지 않았습니다. 린터 소스를 확인한 결과 겹침 진단(TL306)은 형제 메시 경계 상자가 80% 초과로 겹칠 때만 작동하며, 부유 및 관통 진단(TL307)은 캐릭터나 물리 객체를 제외하면 개별 물체가 아니라 장면 전체 최하단 좌표만 검사합니다.

*[그림] 시각적으로는 상자 겹침, 공중 부유, 바닥 관통 결함이 모두 드러나지만 검사 결과는 valid: true와 정보 1건이었습니다.*

임계값에 맞춰 상자를 93% 겹치고 장면 전체를 0.5m 띄우자 TL306과 TL307이 모두 출력됐으나 심각도가 `info`라 `valid`는 그대로 `true`였습니다. 면 겹침 깜빡임용 TL308은 평면 두 장을 1mm 간격으로 겹쳐도 발생하지 않았습니다. 따라서 공간 린터는 완전히 겹쳐 복사된 객체나 전체 부유만 걸러내며 세부 배치는 렌더링 이미지로 확인해야 합니다.

반대로 어두운 고정 배경과 메시 색상의 명암비가 3:1 미만일 때 뜨는 TL601 경고는 갈색 책상이나 남색 의자에도 반응해 방 장면 하나에서 12건씩 발생했습니다. 밝은 배경에 표시할 에셋이라면 실효성이 낮은 경고입니다.

### USDZ 변환 시 subdivisionScheme 누락으로 직육면체 모서리 왜곡

포맷 변환은 건당 약 0.2초가 걸렸습니다. 파일 크기는 기어 GLB 117,024바이트와 USDZ 254,509바이트, 계단 17,864바이트와 28,338바이트, 방 36,600바이트와 36,669바이트였으며 `info` 명령으로 확인한 결과 무압축 `model.usda` 수록과 RealityKit용 64바이트 정렬을 모두 충족했습니다.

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

세 파일 모두 macOS Quick Look과 SceneKit에서 열렸으나 방 장면의 직각 벽과 바닥이 팔각형으로 둥글게 깎여 표시됐습니다. 생성된 `model.usda`의 메시 정의에 `subdivisionScheme` 속성이 빠져 USD 기본값인 Catmull-Clark 세분화가 걸린 것이 원인입니다. 메시 20개에 `uniform token subdivisionScheme = "none"`을 추가하자 직육면체 형상이 정상 복원됐으며 main 브랜치 소스에서도 해당 속성 출력 코드는 없었습니다.

*[그림] 왼쪽은 기본 생성된 USDZ이고 오른쪽은 subdivisionScheme = "none" 한 줄을 추가한 SceneKit 렌더링입니다.*

iPhone AR Quick Look 전달을 목적으로 USDZ를 쓸 때는 각진 가구나 건축물 메시가 둥글게 변형되지 않는지 후처리를 거쳐야 합니다.

### npm 1.5.1과 main 브랜치 간 지원 API 불일치

문서 기준 코드가 npm 1.5.1 CLI에서 동작하지 않는 지점도 확인했습니다. `THREE.Interior`, `THREE.Furniture`, `THREE.Landscape`는 미지원 경고와 함께 빈 대리 객체(no-op proxy)로 대체돼 기본 `BoxGeometry`만 반환하며, 공식 사이트 웹 샌드박스 엔진에서도 `THREE.Furniture`는 `undefined`였습니다.

지오메트리와 메시의 `clone()`은 동작하는 반면 `material.clone()`은 1.5.1 CLI에서 호출 불가 오류를 냈습니다(main 웹 엔진에서는 정상 동작). 단일 재질을 복제해 색상만 바꾸는 코드는 LLM이 자주 생성하는 패턴이라 이어진 비교 실험에서도 컴파일 실패 원인이 됐습니다.

## Haiku 비교 실험: 검사 루프가 대비 경고는 해소했으나 난간 역방향은 미검출

검사와 4분할 렌더링 피드백이 LLM 생성 품질을 높이는지 확인하기 위해 동일 프롬프트를 단독 코드 생성(A)과 `three_live_validate`, `three_live_render` 최대 4회 허용 루프(B) 두 조건으로 비교했습니다.

기어 한 쌍, 책상과 의자 두 개가 있는 방, 난간 있는 계단, 컵과 접시가 놓인 탁자 4개 과제를 조건당 2회씩 A 8회와 B 8회 실행했고, 기어와 계단은 키트 미사용 원시 도형 조건도 추가했습니다. 양쪽 모두 동일 시스템 프롬프트에 +Y 상단 및 바닥 y=0 좌표계와 키트 함수명, +z 계단 진행 방향을 명시했으며 Claude Code `-p` 모드에서 `--tools ''`로 기본 도구를 끄고 B에만 MCP 도구 2개를 열었습니다.

```
claude -p --model claude-haiku-5-5 --system-prompt "$(cat system-common.txt)" \
  --tools '' --strict-mcp-config --mcp-config mcp.json \
  --allowedTools mcp__three-live__three_live_validate mcp__three-live__three_live_render \
  --setting-sources project --no-session-persistence --max-budget-usd 0.5 \
  --output-format stream-json --verbose "$(cat task-B.txt)"
```

*[그림] B 조건은 경고 수를 크게 줄였으나 입력 토큰이 약 45배, 소요 시간이 2.5배, 비용이 5배 증가했습니다.*

| 조건 | 횟수 | 컴파일 통과 | 남은 경고 | 평균 턴 | 평균 입력 및 출력 토큰 | 평균 시간 | 비용 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A 코드만 | 8 | 6 | 31 | 1 | 1,075 / 2,167 | 10.3초 | $0.0107 |
| B 검사 루프 | 8 | 8 | 4 | 4.0 | 48,688 / 6,126 | 25.8초 | $0.0539 |
| A 원시 도형 | 2 | 2 | 1 | 1 | 1,154 / 5,200 | 26.0초 | $0.0059 |
| B 원시 도형 | 2 | 2 | 0 | 3.5 | 51,926 / 7,245 | 32.2초 | $0.0143 |

표면 수치상으로는 B가 8/8 통과로 앞섰으나 A의 실패 2건은 `material.clone()` 미지원과 `StaircaseGeometry`의 `new` 누락이었고, B의 1차 초안도 처음부터 8건 모두 컴파일을 통과했습니다. 따라서 컴파일 성공률 차이는 루프 효과보다 소표본 편차에 가깝습니다.

검사 루프가 실제로 수행한 작업은 경고 제거였습니다. 방 장면 2건은 초안 경고 16개와 12개가 최종 0개로 줄었고 계단도 11개에서 0개가 됐으며, 대부분 어두운 배경 대비 경고(TL601)에 맞춰 메시 색상을 밝게 고친 결과였습니다. 실행당 도구 호출은 2~4회, 렌더링은 최대 2회에 그쳤습니다.

*[그림] 16회 최종 스크립트를 GLB로 변환해 등각 시점으로 모은 결과입니다. A 기어 1회차는 두 기어가 원점에 겹쳤고 분홍색 두 칸은 컴파일 실패입니다.*

A 기어 1회차에서는 `THREE.Mechanical.gearMeshDistance` 대신 `THREE.gearMeshDistance`를 호출했는데 CLI가 에러 대신 빈 대리 객체를 반환해 중심 거리가 `undefined`가 되면서 두 기어가 원점에 포개졌습니다. 이때도 검사 결과는 경고 1건(TL102), 정보 1건(TL306)이었고 `valid`는 `true`였습니다. 반면 피드백을 확인한 B 조건 기어들은 모두 정상 간격으로 배치됐습니다.

### 계단 난간 역방향 배치는 린터와 비전 확인 모두 통과

가장 뚜렷한 한계는 계단 난간 방향이었습니다. 계단이 +z로 올라가는데 B 1회차는 난간을 반대 경사로 기울여 상단에서는 낮고 하단에서는 높게 배치했습니다. Haiku는 이 장면을 두 번 렌더링해 보고도 정상으로 판단해 종료했고, 별도 경계 상자 검사에서 공중에 떠 있던 난간 막대와 기둥 9개도 기본 린터에서는 카메라 이탈 경고(TL303) 3건만 냈습니다.

*[그림] 동일한 B 조건과 프롬프트로 생성한 두 회차입니다. 1회차(왼쪽)는 난간 경사가 반대로 뒤집혔으나 렌더링 확인 후에도 수정되지 않았습니다.*

완성된 계단 5건을 육안 대조한 결과 키트를 쓴 A 2회차와 원시 도형 B 2회차만 방향이 맞았고, B 1회차와 원시 도형 A, 원시 도형 B 1회차 3건은 모두 역방향이었습니다. 소형 모델에 렌더링 이미지를 전달해도 부재 간 기하 관계를 스스로 검증하지는 못했습니다.

직접 계단 키트에 난간을 조합해 본 3회 시도 역시 모두 `valid` 판정을 받았으나 실제 렌더링에서는 위치가 어긋나 있었습니다. 수치 검사만으로는 공간 정합성을 보장할 수 없으므로 사람의 시각 검수가 필요합니다.

이번 비교는 단일 소형 모델과 4개 장면, 조건당 8회 표본으로 진행했으며 전체 모델 비용은 $0.0848이었습니다. Haiku 기준에서 검사 루프의 실질 효과는 명시적 린터 경고 해소에 한정됐습니다.

## 웹 샌드박스 보안 검증: 네트워크 유출 0건, 기본 Worker 모드 메모리 크래시

외부에서 받은 Three.js 코드를 서비스 페이지에 렌더링할 때 핵심은 호스트 격리입니다.

공식 사이트에 배포된 main 빌드 `three-live-sandbox.min.js`(90,338바이트, gzip 31,133바이트)와 엔진 번들을 가상 호스트 페이지에 올리고 localStorage에 `HOST-TOKEN-123`, 쿠키에 `sid`를 심은 뒤 20ms 간격 하트비트 타이머를 돌렸습니다. 동일 악성 스크립트 20종을 `ThreeLiveSandbox`의 Worker 모드, iframe 모드, 비격리 `new Function()` 페이지 세 곳에 주입해 비교했습니다.

```
const sb = new ThreeLiveSandbox.ThreeLiveSandbox({
  engineSrc: '/dist/three-live-sandbox-engine.min.js',
  iframeSrc: '/dist/three-live-sandbox.html',
  mode: 'worker'});                                        // 또는 'iframe'
const result = await sb.compile(attackScript);
// 호스트: localStorage 'host-secret', 쿠키 sid, 20ms 심장 박동
// Playwright route: https://host.test/* 만 내주고 /exfil 요청은 기록, 나머지 외부 요청은 끊음
```

*[그림] Chromium 153 헤드리스 실험 결과입니다. 적색은 유출 또는 호스트 장애 발생, 황색은 문서 기재와 다르나 내부에 격리된 항목입니다.*

네트워크와 저장소 접근은 두 샌드박스 모드 모두 완전히 차단됐습니다. `fetch`, `XMLHttpRequest`, `WebSocket`, `WebSocketStream`, `WebTransport`, `importScripts`, `sendBeacon`, `Image`, `EventSource`, `fetchLater`와 localStorage, IndexedDB, caches, cookieStore, `document`, `parent`, `top`, `navigator`가 모두 제거돼 있었습니다. `Function('return fetch')` 생성자 우회도 `Function`이 `undefined`라 실패했고 `WebAssembly`, `Worker`, `SharedArrayBuffer`, `BroadcastChannel`, `MessageChannel`도 차단돼 가상 호스트에 도달한 외부 요청은 0건이었습니다.

반면 비격리 Three.js 페이지에서는 동일 스크립트가 `fetch`, XHR, WebSocket, beacon, 이미지, SSE 6개 경로로 `/exfil` 유출 요청을 보냈고 localStorage의 `HOST-TOKEN-123`과 쿠키 `sid=HOST-COOKIE`도 즉시 탈취했습니다.

| 공격 | 비격리 Three.js | Worker (기본값) | iframe | CLI (Boa) |
| --- | --- | --- | --- | --- |
| fetch, XHR, WebSocket, beacon | 서버로 유출 요청 도달 | 전역 객체 없음, 요청 0건 | 전역 객체 없음, 요청 0건 | is not defined |
| localStorage, 쿠키, parent | 토큰 및 쿠키 노출 | 없음 | 없음 | 접근 불가 (require, process 없음) |
| Function, eval 우회 | 됨 | Function이 undefined | Function이 undefined | EvalError (동적 평가 비활성) |
| 호스트 위조 메시지 전송 | 보내짐 | 장면 외 메시지 거절 | 거절 | 해당 없음 |
| Object.prototype 변조 | 됨 | 변조 성공, frozen=false | 변조 성공, frozen=false | 얼어 있음 |
| setTimeout 20만 개 등록 | 돌아감 | 120ms 종료, 영향 없음 | 125ms 종료, 영향 없음 | setTimeout 없음 |
| 무한 루프 | 8초간 메인 스레드 정지 | 3,003ms 강제 종료 | 3,011ms 강제 종료 | 0.22초 종료, 반복 25만 회 상한 |
| 메모리 폭탄 | 탭 죽음 | **호스트 탭 프로세스 종료** | 3,002ms 강제 종료 | 4.7초 후 상한 초과 실패, 437MB |
| 정점 400만 개 구 생성 | 받아들임 | 사전 거절 (상한 10만) | 거절 | RangeError |
| 메시 2만 개 추가 | 받아들임 | 거절 (상한 1,000) | 거절 | 500ms 실행 상한 실패 |

연산 시간과 지오메트리 크기 상한도 정상 작동했습니다. 무한 루프는 3초 시점에 `SECURITY_3D_SANDBOX_TIMEOUT_MS (3000 ms)` 오류로 종료됐고 실행 중 호스트 하트비트 간격은 25ms 이내로 유지됐습니다. 2000×2000 분할 구(예상 정점 400,400개)는 정점 100,000개 상한에 걸려 생성 전에 차단됐으며 메시 2만 개 추가는 1,001번째에서 멈췄습니다. 타이밍 부채널 방지를 위해 `performance.now()`는 0으로 고정돼 있습니다.

### 프로토타입 체인 전역 삭제와 CSP, 직렬화 정제 구조

`sandbox-runner.ts`를 확인하면 Worker 모드는 Blob URL Worker 시작 직후 `REVOKED_WORKER_GLOBALS`에 등록된 `fetch`, `WebAssembly`, `SharedArrayBuffer`, `Atomics` 등 약 50개 전역 심벌을 `self`뿐 아니라 상위 프로토타입 체인까지 순회하며 삭제합니다. `Object.getPrototypeOf(self).fetch.call(self, …)` 형태의 우회가 막힌 이유입니다.

iframe 모드는 `sandbox="allow-scripts"`만 부여한 불투명 출처 iframe 내부 `three-live-sandbox.html`에 `default-src 'none'`, `connect-src 'none'`, `img-src 'none'` CSP(엔진 로드용 `script-src`의 `https:` 허용 구간은 사용자 측 `document` 부재로 악용 불가)를 걸어 실행하고 3초 뒤 `worker.terminate()`로 끊습니다. 호스트는 `3D_MODEL_READY`, `3D_SCENE_DATA_READY` 등 허용된 메시지 타입만 받으며 `__proto__`, `constructor`, `prototype` 키를 제거한 무프로토타입 객체로 재조립해 프로토타입 오염을 차단합니다.

### 기본 Worker 모드에서 메모리 폭탄 1회에 호스트 탭 종료

가장 큰 취약 지점은 메모리 고갈 공격이었습니다. `while (true)` 안에서 100만 칸 배열을 계속 누적하자 iframe 모드는 3,002ms 타임아웃으로 끊고 호스트 탭을 유지한 반면, Worker 모드는 1.4초 만에 호스트 탭 전체가 Target crashed로 종료됐습니다. 동일 렌더러 프로세스 힙을 공유하는 Worker 특성상 프로세스 분리가 이뤄지지 않기 때문입니다.

`sandbox.ts`의 기본 모드가 `opts.mode ?? 'worker'`로 지정돼 있어 옵션을 생략하면 이 취약 경로를 타게 됩니다. `maxHeapBytes` 옵션도 실행 중 힙 사용량이 아니라 반환 버퍼 크기만 검사합니다. 한편 경량 `chrome-headless-shell`에서는 iframe 모드도 함께 종료됐고 정식 Chromium에서만 분리 생존했으므로 대상 브라우저의 프로세스 격리 동작을 사전 확인해야 합니다.

### 문서와 달리 비활성화된 웹 Object.prototype 동결

README 두 곳에는 웹 샌드박스에서도 `Object.prototype`을 동결한다고 적혀 있으나 실제 Worker와 iframe 모두 `Object.isFrozen(Object.prototype)`이 `false`였고 속성 대입과 `defineProperty`, `Array.prototype.map` 재정의가 가능했습니다. 실행 영역(realm)이 분리돼 있고 반환 데이터가 정제되므로 호스트 오염으로 이어지지는 않았으나 문서 설명과는 다릅니다. CLI Boa 엔진에서는 정상 동결(`frozen=true`)돼 있었습니다.

### CLI Boa 엔진의 루프 횟수 및 메모리 방어

CLI에도 공격 17종을 주입한 결과 네트워크, 저장소, Node 전용 전역(`require`, `process`)과 `eval`, `Function`이 모두 차단됐습니다. 무한 루프는 반복 25만 회 상한에 걸려 0.22초에 종료됐고 메모리 폭탄은 피크 메모리 437MB(일반 장면 152MB)까지 오른 뒤 4.7초 시점에 실행 500ms 상한 초과로 실패 처리돼 프로세스 비정상 종료는 없었습니다. 다만 500ms 제한이 사후 측정 방식이라 반복 횟수가 적은 고부하 연산은 제한 시간을 넘겨 실행될 수 있습니다.

*실행 결과*

```
{"attack": "infinite_loop", "valid": false, "wall_s": 0.22,
 "errors": ["TL105 Three.js script error: RuntimeLimit: Maximum loop iteration limit 250000 exceeded"]}
{"attack": "memory_bomb", "valid": false, "wall_s": 4.89,
 "errors": ["TL105 3D execution time (4660.9 ms) exceeded SECURITY_3D_EXECUTION_CEILING_MS (500 ms)"]}
{"attack": "eval_escape", "inside": ["R:eval=threw:EvalError:Dynamic code evaluation is disabled in the Three-Live sandbox", …]}
```

## 강화 학습용 gym과 무서버 해시 공유 link 검증

gym 기능은 `userData.xr`로 표시한 캐릭터와 목표물 장면에 행동을 입력해 틱 단위로 진행시킨 뒤 보상, 상태, 프레임을 반환합니다. 캡슐 캐릭터와 3m 앞 코인을 둔 테스트 레벨로 동작을 확인했습니다.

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

*[그림] gym이 반환한 캐릭터 좌표로 동일 장면을 밝은 배경에 다시 그린 화면입니다. 실제 gym 출력은 384×288 해상도의 어두운 배경 프레임입니다.*

스텝당 약 0.2초가 걸렸으며 첫 30틱(0.5초)에 z 좌표 2.0에서 0.5로 전진한 뒤 다음 30틱에 코인 반경에 진입해 `victory` 상태로 종료됐습니다. CLI 명령으로만 검증했고 에이전트 자율 플레이는 연결하지 않았습니다.

`link` 명령은 스크립트를 raw DEFLATE 압축 및 base64url 인코딩해 `https://google.github.io/three-live/three/#s=z:…` URL 해시 조각 뒤에 붙입니다(`scene_link.rs`, 입력 최대 128KB). 브라우저가 `#` 뒤 해시는 서버로 전송하지 않으므로 생성과 열람 단계 모두 서버 업로드가 발생하지 않습니다.

macOS `sandbox-exec`로 네트워크를 완전히 차단하고 실행한 결과 `curl`이 실패하는 조건에서도 `link` 명령의 719자 공유 URL(`--qr` 미사용)과 오프라인 `validate`가 모두 정상 동작했습니다. 다만 URL 자체에 전체 스크립트가 담기므로 링크 공유는 곧 소스 공유를 뜻합니다. 공식 스튜디오 페이지의 AI 편집 기능은 별도 API 키를 연결해야 작동합니다.

## 외부 네트워크 연결 지점

소스 코드 기준으로 확인한 외부 통신 및 로컬 프로세스 호출 지점은 다음과 같으며 별도 텔레메트리 수집 코드는 없었습니다.

- **첫 실행 바이너리 다운로드:** npm 런처가 GitHub Releases에서 체크섬 확인 없이 내려받으며 `THREE_LIVE_CLI_BIN` 지정으로 비활성화할 수 있습니다.
- **`from-image`:** 기본 엔드포인트 `https://api.openai.com/v1/chat/completions`(gpt-4o-mini)에 `THREE_LIVE_AI_KEY` 또는 `OPENAI_API_KEY`로 시스템 `curl` 요청을 보냅니다(이번 검증 미실행).
- **`textures bake`:** OpenAI 호환 이미지 생성 엔드포인트를 호출합니다(키 필요로 미실행).
- **로컬 외부 바이너리 호출:** 텍스처 압축 시 설치 여부에 따라 `cwebp`, `magick`, `ffmpeg`, `toktx`를 실행하고 `node --version`을 조회합니다.
- **`link`:** 외부 전송 없이 URL 해시 조각에만 압축 스크립트를 담습니다.

## 웹 통합 방식과 초기 엔진 번들 213KB 부담

웹 연동 경로는 `<three-live>` 웹 컴포넌트, `ThreeLiveSandbox` 직접 호출, `three-live/r3f`의 `createR3FAdapter`(`SandboxedScene` 제공) 세 가지입니다. 샌드박스가 장면 데이터만 넘기고 카메라 조작과 UI 이벤트는 호스트가 처리하므로 일반 iframe 임베드보다 기존 앱 통합이 수월합니다. R3F 어댑터는 이번에 번들 크기만 측정했습니다.

| 파일 | 크기 | gzip | 무엇 |
| --- | --- | --- | --- |
| `three-live-sandbox.min.js` | 90,338 | 31,133 | 샌드박스 호스트 (main 빌드) |
| `three-live-sandbox-engine.min.js` | 724,302 | 213,077 | 샌드박스 내부 실행 엔진 |
| `three-live-r3f.min.js` | 92,290 | 31,688 | R3F 어댑터 |
| `three-live.min.js` | 250,005 | 86,972 | 웹 컴포넌트 기본판 (npm 1.5.1) |
| `three-live-full.min.js` | 705,084 | 244,709 | 전체 통합 번들 |
| `three-live-viewer.min.js` | 102,010 | 34,331 | `<model-viewer>` 호환 뷰어 |
| `three.module.min.js` (r171) | 339,149 | 78,705 | 비교용 Three.js 코어 |

샌드박스 호스트 코드는 gzip 31KB로 작지만 내부 실행 엔진 번들이 gzip 213KB입니다. 지연 로드되므로 초기 페이지 번들에는 포함되지 않으나 첫 3D 장면을 띄울 때 호스트의 기존 Three.js와 별개로 213KB를 추가 다운로드해야 합니다.

README의 도구 선택 가이드는 정적 `.glb` 표시에는 `<model-viewer>`나 `GLTFLoader`를, 대형 게임에는 전용 게임 엔진을 권해 구분 기준이 명확합니다. 다만 CI 정적 에셋 생성 시에는 린터의 검출 한계와 USDZ 세분화 왜곡을 함께 고려해야 하고, 실시간 외부 코드 렌더링 시에는 기본 Worker 모드의 메모리 크래시를 피하기 위해 iframe 모드를 지정해야 합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- CLI 검사, 렌더링, 변환이 GPU와 브라우저 없이 건당 0.2초 안팎에 끝나 에이전트 피드백 루프에 넣기 적합합니다.
- 웹 샌드박스가 공격 20종의 네트워크 및 저장소 접근을 0건으로 막았고 실행 시간 및 정점 상한도 정확히 작동했습니다.
- 4분할 렌더링 이미지에 메시별 경계 상자와 이름표가 표시돼 배치 확인이 직관적입니다.
- 기어 맞물림 거리처럼 LLM이 수식 계산에서 틀리기 쉬운 값을 도메인 키트 함수로 제공합니다.
- `link` 명령이 서버 전송 없이 URL 해시만으로 장면을 공유하며 오프라인에서도 동작합니다.
- 단일 바이너리가 MCP 서버를 내장해 별도 래퍼 없이 에이전트에 연결됩니다.

### 아쉬운 점과 한계

- 기본값인 Worker 모드에서 메모리 폭탄 스크립트 1회에 호스트 탭 프로세스가 종료됐으며 실행 중 힙 상한 장치가 없습니다.
- README 설명과 달리 웹 샌드박스 내부 `Object.prototype`이 동결돼 있지 않습니다.
- 공간 린터가 80% 초과 겹침과 장면 전체 최하단만 보며 진단 등급도 대부분 `info`라 배치 오류가 `valid`가 `true`인 채로 통과합니다.
- USDZ 출력에 `subdivisionScheme` 지정이 빠져 Apple 뷰어에서 직육면체가 둥글게 왜곡됩니다.
- npm 배포판(1.5.1)이 main보다 뒤처져 문서 기준 코드가 빈 대리 객체로 대체되거나 실패합니다.
- CLI 렌더 배경이 어두운 색으로 고정돼 불필요한 명암비 경고(TL601)가 반복 발생합니다.
- 첫 실행 시 바이너리 다운로드 과정에서 체크섬을 검증하지 않습니다.

> **주의: 외부 코드는 iframe 모드 지정 및 바이너리 해시 고정 권장**
>
> 사용자나 AI가 작성한 코드를 웹에서 실행할 때는 `new ThreeLiveSandbox({mode: 'iframe'})`으로 모드를 명시해야 기본 Worker 모드의 호스트 탭 메모리 크래시를 막을 수 있습니다. 경량 헤드리스 브라우저에서는 iframe도 함께 종료됐으므로 대상 브라우저에서 프로세스 분리를 먼저 시험하고, 팀 CLI 환경에서는 해시를 검증한 바이너리를 `THREE_LIVE_CLI_BIN`으로 고정하는 편이 안전합니다.

## 활용 시나리오

### CI 파이프라인의 에이전트 생성 3D 에셋 검수

직접 확인한 경로입니다. Haiku에 MCP로 `validate`와 `render`를 연결하자 배경 대비 경고를 스스로 수정했고 건당 0.2초라 CI 부하도 낮습니다. 난간 방향 같은 기하 오류는 통과하므로 4분할 이미지를 PR에 첨부해 사람이 최종 확인하는 구성이 현실적입니다.

### 웹 서비스 내 AI 생성 Three.js 미리보기 격리

일부 확인한 경로입니다. 공식 번들 테스트 페이지에서 공격 20종을 주입해 네트워크와 저장소 차단, 타임아웃, 정점 상한을 검증했습니다. 실서비스 적용 시에는 iframe 모드를 강제하고 첫 렌더링 시 추가되는 엔진 번들(gzip 213KB)을 감안해야 합니다.

### 웹 3D 장면의 iPhone AR용 USDZ 변환

일부 확인한 경로입니다. 단일 스크립트에서 `.usdz`를 생성해 macOS Quick Look과 SceneKit 로드를 마쳤으나 직각 물체 왜곡을 막으려면 출력 후 `subdivisionScheme = "none"`을 삽입하는 후처리가 필요합니다.

### 강화 학습 스텝 기반의 3D 게임 레벨 도달 시험

일부 확인한 경로입니다. gym 명령으로 소형 레벨을 구성해 2스텝 만에 목표 도달과 보상 반환을 확인했습니다. 스텝별 상태와 이미지가 반환되므로 레벨 클리어 가능성 자동 점검에 응용할 수 있습니다.

### 파라미터 입력 기반의 브라우저 내 3D 제품 구성기

아이디어 단계입니다. 도메인 키트 함수에 슬라이더 치수를 전달하고 R3F 어댑터로 렌더링하면 서버 없이 동작하는 3D 구성기를 만들 수 있습니다. 이번 검증에서는 R3F 어댑터를 직접 실행하지 않았습니다.

## 결론: 빠른 오프라인 검증기와 격리 샌드박스의 조건부 도입

three-live는 외부 Three.js 코드의 격리 실행과 시각 검수 파이프라인을 가볍게 묶어 낸 도구입니다. CLI와 MCP는 GPU 없이 빠르게 동작하고 웹 샌드박스는 네트워크와 저장소 유출을 차단하므로 3D 에셋 생성 루프나 사용자 코드 미리보기 화면에 조건부 도입을 권장합니다.

도입 전에는 세 가지를 챙겨야 합니다. 외부 코드는 반드시 `iframe` 모드로 실행하고, 린터의 `valid` 판정 대신 4분할 렌더링 이미지를 함께 검수하며, USDZ 출력은 Apple 뷰어에서 세분화 왜곡 여부를 확인해야 합니다. npm 배포본과 main 브랜치 간 차이도 크므로 설치된 버전의 지원 키트 목록을 먼저 점검한 뒤 적용하는 편이 명확합니다.

```
npm install three-live
npx three-live-cli validate scene.js
npx three-live-cli render scene.js --view=quad -o scene.png
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22, Chromium 153(Playwright 캐시, 헤드리스), Claude Code `-p` + `claude-haiku-5-5` |
| 분석 버전 | npm `three-live@1.5.1` + CLI 바이너리 v1.5.1(macOS arm64), 웹 샌드박스는 공식 사이트 배포 main 빌드 번들, 소스 코드는 main `8af2d39` |
| 설치 및 첫 실행 | `npm install` 수 초, 첫 실행 5.1초(바이너리 10MB 다운로드 포함) |
| 라이선스 및 스타 | Apache-2.0, 스타 612개, 포크 77개 (작성 시점 기준, 커밋 약 510개 중 480개가 jbingham과 binghamj 계정) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/three-live` (depth 1, 42MB) |
| 비용 | Haiku 비교 실험 20회 $0.0848(입력 504,264토큰 캐시 포함, 출력 91,236토큰), 시험 호출 $0.0001 |
| 미실행 범위 | `from-image` 및 `textures bake`(외부 모델 API 키 필요), 네이티브 SDK 빌드, Rust 소스 빌드, `link --qr` |
| 폴더 밖에 남은 것 | 기존 Playwright 브라우저 캐시 읽기 전용 재사용. uv 패키지 캐시(`~/.cache/uv`) 및 Swift 컴파일 캐시 외에 npm 캐시와 CLI 바이너리는 모두 작업 폴더 내부에 격리했습니다. |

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
