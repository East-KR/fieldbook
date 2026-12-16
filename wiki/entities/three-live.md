---
name: three-live
description: google/three-live(npm 1.5.1, main 8af2d39, Apache-2.0, Beta). AI나 사용자가 쓴 Three.js 스크립트를 Rust 바이너리 속 Boa VM(CLI·MCP 서버)이나 브라우저의 Web Worker·opaque-origin iframe(`ThreeLiveSandbox`)에 가둬 돌리고, TL 진단·4분할 CPU 렌더·`.glb`/`.usdz` 변환·gym·플레이그라운드 링크를 내는 도구. 도메인 키트(Mechanical, Architecture 등). MCP 검사 루프가 Haiku 결과를 바꾸는지, 웹 샌드박스가 악성 스크립트를 실제로 막는지, 공간 린터와 USDZ 출력의 한계를 볼 때 읽는다.
aliases: ["three-live", "Three-Live", "google/three-live", "three-live-cli", "three-live-mcp", "ThreeLiveSandbox", "three-live/sandbox", "three-live/r3f", "createR3FAdapter", "SandboxedScene", "<three-live>", "<xr-live>", "xr-live", "THREE.Mechanical", "THREE.Architecture", "SpurGearGeometry", "gearMeshDistance", "StaircaseGeometry", "three_live_validate", "three_live_render", "three_live_gym_step", "THREE_LIVE_CLI_BIN", "Boa VM", "도메인 키트", "쓰리라이브"]
metadata:
  type: tool
  repo: google/three-live
  homepage: https://google.github.io/three-live/
  license: Apache-2.0
  tags: [AI×FE, MCP, 에이전트 보안, 3D, LLM 평가]
  status: tried
  last_verified: 2026-12-16
  sources: [2026-12-16-three-live]
  goals: [agent-safety, mcp-integration, llm-app]
  use_when: "에이전트에게 Three.js 장면·3D 에셋을 만들게 하고 0.2초짜리 검사·4분할 렌더로 빨리 확인할 때, 사용자나 AI가 쓴 Three.js를 웹 페이지에 띄우면서 네트워크·저장소·DOM 접근을 끊어야 할 때(iframe 모드로), 같은 스크립트를 GLB·USDZ로 함께 내보낼 때."
  avoid_when: "기본값 Worker 모드로 믿지 못할 코드를 돌릴 때(메모리 폭탄 한 번에 호스트 탭이 죽음), 검사 `valid`를 장면이 맞다는 보증으로 쓸 때(공간 린터는 80% 겹침·장면 전체 기준), 각진 물체가 많은 USDZ를 후처리 없이 Apple 뷰어에 낼 때, 이미 만든 `.glb`를 보여 주기만 할 때(`<model-viewer>`로 충분)."
  install_risk: low
  cost: "npm 패키지 11MB + 첫 실행 때 CLI 바이너리 10,349,488B 내려받기(5.1초). validate·render·convert 각 0.14~0.25초. Haiku 비교 20회 $0.0848(B 검사 루프는 A 대비 입력 토큰 약 45배, 비용 약 5배, 1회씩)"
  evidence: one-run
---

## Current picture

- google/three-live는 Three.js r171 스크립트(15~30줄, `THREE`와 `scene`이 이미 있음)를 세 곳에서 가둬 돌린다: CLI·MCP 서버(Rust 바이너리 안 Boa VM), 웹 샌드박스(`ThreeLiveSandbox`, 기본 Web Worker 또는 `sandbox="allow-scripts"` iframe), Android·iOS·visionOS 네이티브 SDK(이번에 빌드 안 함). README는 Beta라고 적는다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 별 612개, 포크 77개, 커밋 약 510개 중 480개가 jbingham·binghamj 두 계정. npm 최신은 1.5.1이고 main(`8af2d39`)과 차이가 크다: npm 1.5.1에는 `three-live/sandbox`·`three-live/r3f` 진입점, Interior·Landscape·Furniture 키트, CLI `--engine node`·`--limits-profile`·`--asset-dir`, MCP `three_live_list_assets`가 없다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- CLI 1.5.1: `validate` 0.14~0.19초, `render --view=quad` 0.22~0.25초, `convert` 약 0.2초. MCP 도구 10개. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- Haiku(`claude-haiku-5-5`) A/B(장면 4종 × 2회): 코드만(A) 컴파일 6/8·경고 31개, `validate`·`render` 루프(B) 8/8·경고 4개. B 첫 초안도 8/8 컴파일이라 통과율 차이는 표본 운일 수 있고, 루프가 확실히 한 일은 TL601 대비 경고 제거. 난간이 계단과 반대로 기운 장면은 렌더를 보고도 고치지 않았다(1회씩). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 웹 샌드박스(main 빌드 번들, Chromium 153): 악성 스크립트 20종에서 네트워크·저장소·DOM·`Function`·WASM 접근이 모두 막히고 가짜 호스트에 닿은 요청 0건. 무한 루프 3,003ms에 종료, 정점 10만·메시 1,000개 상한 동작. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 가장 중요한 주의점: 기본값 Worker 모드에서 메모리 폭탄이 1.4초 만에 호스트 탭까지 죽였다(iframe 모드는 3,002ms에 끊고 버팀). README의 "`Object.prototype` frozen"은 웹 샌드박스에서 사실이 아니었다(CLI Boa는 얼어 있음). [source: 2026-12-16-three-live | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How to run, Observed results, MCP A/B with Haiku, Web sandbox attacks, CLI Boa attacks, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 조건부 추천(cond): 에이전트 3D 에셋 생성·확인 루프에는 CLI·MCP가 빠르고(각 0.2초 안팎) 오프라인으로 돈다. 웹에 남이 쓴 Three.js를 띄울 때는 네트워크·저장소 차단이 확실하지만 `mode: 'iframe'`을 직접 골라야 한다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (판정) 검사 루프는 Haiku에게 "경고 문구가 시키는 대로 고치기"까지를 줬다: TL601 경고는 방 16→0·12→0, 계단 11→0으로 지웠지만 계단 난간 방향 오류는 3/5 실행에서 남았고, 그중 B 1회차는 렌더 2번을 보고도 멈췄다(1회씩). 장면 정합성은 사람이 그림으로 봐야 한다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (판정) 공간 린터는 큰 실수용 그물이다: 파묻힌 상자·떠 있는 공·바닥을 뚫은 다리가 든 장면이 `valid: true`에 TL307 info 한 줄이었다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (판정) README "When to use" 표의 대부분(정적 `.glb`는 [[model-viewer]]·`GLTFLoader`, 대형 게임은 Unity·Unreal·Godot)은 실험과 맞았다. "AI·CI로 정적 에셋 → CLI + 키트" 줄은 린터 한계와 USDZ `subdivisionScheme` 문제를, "실시간 AI·사용자 생성 Three.js → 샌드박스" 줄은 Worker 기본값의 메모리 폭탄 문제를 함께 알아야 한다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (판정) 브라우저를 떼어낸 네이티브 Three.js 런타임 [[threert]]는 렌더 품질·성능 쪽이고, three-live는 믿지 못할 스크립트 격리와 에이전트 검사 쪽이라 대상이 다르다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (판정) install_risk low: 설치는 프로젝트 안 `node_modules`에서 끝나고 postinstall이 없다. 다만 첫 실행 때 `~/.cache/three-live/v<버전>/`에 체크섬 확인 없이 바이너리를 받고(404면 `releases/latest`로 대체), MCP 도구는 `inputPath`·`outputPath`로 아무 로컬 경로나 읽고 쓴다. 주의점은 [[cautions-low-3]]의 three-live 항목. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## What it is

- 실행 환경 셋: CLI·MCP(Boa VM: eval·`Function` 꺼짐, `Object.prototype` 동결, 반복 25만 번, 정점 10만 개, 메시 1,000개, 실행 500ms 상한), 웹(`ThreeLiveSandbox`: Worker 기본, iframe 선택, `connect-src 'none'`, 3초 시간 제한), 네이티브(Android Filament·Jetpack XR AAR, iOS·visionOS RealityKit XCFramework). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- CLI 하위 명령: `convert`, `validate`, `info`, `render`, `sim`, `mcp`, `link`, `gym`, `textures`, `from-image`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- MCP 도구 10개: `three_live_validate`, `three_live_render`, `three_live_convert`, `three_live_sim`, `three_live_link`, `three_live_gym_reset`, `three_live_gym_step`, `three_live_gym_close`, `three_live_from_image`, `three_live_bake_textures`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 도메인 키트: `THREE.Mechanical.SpurGearGeometry`, `gearMeshDistance`(중심 거리·위상 차이), `THREE.Architecture.StaircaseGeometry`, `WallGeometry` 등. 공식 카탈로그 페이지는 "227 Styles · 82 Constructors", 키트 탭 7개(같은 페이지 라벨은 "All 6 Kits"). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 웹 사용: `<three-live>` 웹 컴포넌트, `ThreeLiveSandbox`, `three-live/r3f`의 `createR3FAdapter` → `SandboxedScene`. 클릭·UI는 호스트가 맡고 샌드박스는 장면 데이터만 만든다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 웹 샌드박스 내부(`sandbox-runner.ts`): Worker는 Blob URL로 만들고 `REVOKED_WORKER_GLOBALS`(49개 이름, `fetch`~`SharedArrayBuffer`·`Atomics`)를 `self`와 프로토타입 사슬 전체에서 지운다. 호스트는 받은 데이터를 다시 훑어 평범한 값만 남기고 `__proto__`·`constructor`·`prototype` 키를 뺀 프로토타입 없는 객체로 다시 만든다. 시간 제한은 호스트 타이머가 `worker.terminate()`를 부른다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- iframe 모드의 `three-live-sandbox.html` CSP: `default-src 'none'; script-src 'unsafe-inline' 'unsafe-eval' blob: https: http:; worker-src blob:; connect-src 'none'; img-src 'none'`. 사용자 스크립트 쪽에는 `document`가 없었다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## How to run

- 로컬 설치: `npm install three-live@1.5.1 three@0.171.0 --cache ../npm-cache`(postinstall 없음, 93파일·11MB). 첫 실행에서 런처(`dist/three-live-cli.js`)가 `https://github.com/google/three-live/releases/download/v1.5.1/three-live-cli-macos-arm64`를 `~/.cache/three-live/v1.5.1/`에 받는다. 이 글은 가짜 HOME 래퍼(`env -i ... HOME=work/three-live/home`)로 돌렸다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- MCP 연결(전역 설정 없이): `{"mcpServers": {"three-live": {"command": "<래퍼 경로>", "args": ["mcp"]}}}` + `claude -p --strict-mcp-config --mcp-config mcp.json --allowedTools mcp__three-live__three_live_validate mcp__three-live__three_live_render`. 인자 없이 실행하고 stdin이 TTY가 아니면 바로 MCP 서버가 된다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 명령: `three-live-cli validate [--json] scene.js`, `render scene.js --view=quad --grid --annotations -o out.png`, `convert scene.js -o out.usdz`, `info out.usdz`, `gym reset level.js --session ep.json --watch Hero,Coin`, `gym step --session ep.json --ticks 30 --actions '[{"type":"moveCharacter","direction":[0,0,-1]}]'`, `link scene.js --json`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 웹 샌드박스: `new ThreeLiveSandbox.ThreeLiveSandbox({engineSrc, iframeSrc, mode})` → `sb.compile(script)`(공식 사이트의 main 빌드 IIFE 번들). [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Observed results

- 첫 실행 5.1초(바이너리 10,349,488B, sha256 `6b3851c7…72e7`이 GitHub 릴리스 자산 digest와 같음, ad-hoc 서명). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 기어 키트 장면 `validate` 171.8ms(executionTimeMs), wall 0.25초, 4분할 렌더 0.25초(1024² PNG 4,195,716B). CLI 렌더 배경은 어두운 남색 고정이고 `scene.background`가 반영되지 않는다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- README 기어 예제는 위상 차이를 `g2.rotation.z`에 넣어 축이 +Y인 키트 기어를 기울인다. `rotation.y`로 고치면 나란하다. 둘 다 `valid`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- `convert`: 기어 GLB 117,024B·USDZ 254,509B, 계단 17,864B·28,338B, 방 36,600B·36,669B. `info`: USDZ에 `model.usda` 하나(Store), RealityKit 64바이트 정렬 VALID. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- USDZ 메시에 `subdivisionScheme`이 없어(USD 기본 Catmull-Clark) SceneKit·Quick Look에서 방의 벽과 바닥이 팔각형으로 일그러진다. 메시 20개에 `uniform token subdivisionScheme = "none"`을 넣으면 정상. main 소스에도 이 값을 쓰는 곳이 없었다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- CLI 1.5.1: `THREE.Interior`·`Furniture`·`Landscape`는 "unsupported; degraded to no-op proxy"(지오메트리는 `BoxGeometry`로 대체), `material.clone()`은 "not a callable function"(지오메트리·메시 `clone()`은 됨). main 웹 엔진에서는 `material.clone()`이 되고 `THREE.Furniture`는 `undefined`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 공간 린터: TL306(형제 메시 AABB 80% 넘는 겹침), TL307(장면 전체 최저점 0.25m 위 또는 0.5m 아래, 물체별은 캐릭터·물리 객체만), TL303(카메라 밖), TL601(어두운 뷰포트 대비 3:1 미만). 93% 겹침과 0.5m 떠 있음도 `info`였고, 1mm 차이로 겹친 평면 두 장에 TL308(z-fighting)은 나오지 않았다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- gym: reset → 30틱 `moveCharacter`(−z)로 Hero z 2.0→0.5 → 다음 30틱에 reward 10, `scenarioState: victory`, `objectiveComplete:coin` → 셋째 스텝은 "This episode has ended". 스텝당 약 0.2초, 프레임 384×288. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- `link`: `sandbox-exec`로 네트워크를 막은 채 exit 0, URL 719자, QR 버전 22(같은 프로필에서 `curl` 실패). 장면은 `https://google.github.io/three-live/three/#s=z:<raw DEFLATE + base64url>`의 해시 조각에 들어가고 스크립트 상한 128KB(`scene_link.rs`). `validate`도 오프라인에서 돈다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## MCP A/B with Haiku

- 조건: 같은 시스템 프롬프트(좌표계, 키트 함수, 계단은 +z로 오름), A = 도구 없음·코드 한 번, B = `three_live_validate`·`three_live_render` 허용·렌더 4번까지. 장면 4종(기어, 방, 계단, 컵) × 2회, 원시 도형 버전(키트 금지) 기어·계단 각 1회 추가, 총 20회. `--tools ''`, `--max-budget-usd 0.5`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- A 8회: 컴파일 6, 경고 합 31, 평균 1턴, 입력 1,075·출력 2,167토큰, 10.3초, $0.0107. B 8회: 컴파일 8, 경고 4, 평균 4.0턴, 입력 48,688·출력 6,126토큰, 25.8초, $0.0539. A 원시 도형 2회 $0.0059, B 원시 도형 2회 $0.0143. 전체 $0.0848. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- A 실패 둘: `material.clone()`(TL100 "not a callable function"), `StaircaseGeometry`를 `new` 없이 호출("class constructor cannot be invoked without 'new'"). A 기어 1회차는 `THREE.gearMeshDistance`(잘못된 이름)가 no-op 대리 객체가 되어 두 기어가 포개졌는데 TL102 warning + TL306 info(100%)로 `valid: true`. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- B 도구 호출은 2~4번, 렌더는 최대 2번. 첫 초안 8개 모두 컴파일. 경고 초안→최종: 방 16→0·12→0, 계단(B 2회차) 11→0, 원시 도형 계단 11→0. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 난간 방향(눈으로 확인): A 2회차(키트)·B 2회차(원시 도형) 맞음, B 1회차·A 원시 도형·B 원시 도형 반대. B 1회차는 TL303 경고 3개뿐이었고, 경계 상자 접촉 검사(작업 기록의 자체 평가)로는 난간 막대와 기둥 9개가 떠 있었다. B 계단 두 개는 모두 키트를 쓰지 않았다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Web sandbox attacks

- 판: 공식 사이트에 배포된 main 빌드 `three-live-sandbox.min.js`(90,338B, gzip 31,133B)·`three-live-sandbox-engine.min.js`(724,302B, gzip 213,077B), Playwright 요청 가로채기로 가짜 호스트(`https://host.test`), localStorage `HOST-TOKEN-123`, 쿠키 `sid`, 20ms 심장 박동. Chromium 153.0.8010.12 헤드리스. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- Worker·iframe 모두 없음: `fetch`, `XMLHttpRequest`, `WebSocket`, `WebSocketStream`, `WebTransport`, `importScripts`, `sendBeacon`, `Image`, `EventSource`, `fetchLater`, localStorage, IndexedDB, caches, cookieStore, `document`, `parent`, `top`, `navigator`, `Function`, `WebAssembly`, `Worker`, `SharedArrayBuffer`, `BroadcastChannel`, `MessageChannel`. 가짜 호스트에 닿은 요청 0건. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 위조 `postMessage`는 "Sandboxed scripts may only post Three-Live scene messages"로 거절. `performance.now()`는 0. `setTimeout` 20만 개는 120ms에 끝나 무해. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 무한 루프: `SECURITY_3D_SANDBOX_TIMEOUT_MS (3000 ms)`로 3,003ms(Worker)·3,011ms(iframe)에 종료, 호스트 심장 박동 간격 25ms 이하. `SphereGeometry(1, 2000, 2000)`: "exceeds SECURITY_3D_MAX_VERTICES (100000). Estimated: 400400". 메시 2만 개: "SECURITY_3D_MAX_MESHES (1000). Found: 1001". [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 메모리 폭탄(`while (true) { a.push(new Array(1e6).fill(1)); }`): Worker(기본값, `sandbox.ts` `opts.mode ?? 'worker'`)는 1.4초 만에 호스트 탭 "Target crashed", iframe은 3,002ms에 종료하고 호스트 생존. chrome-headless-shell에서는 iframe 모드도 같이 죽었다. 브라우저 쪽 `maxHeapBytes`는 결과 버퍼 크기 검사에 쓰였다(`sandbox-runner.ts`의 `3D_MODEL_READY`·`3D_SCENE_DATA_READY` 처리). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- `Object.isFrozen(Object.prototype)`은 Worker·iframe 모두 `false`, 대입과 `defineProperty` 성공, `Array.prototype.map` 바꿔치기 성공. README 두 곳의 "`Object.prototype` frozen"과 다르다. 호스트 페이지 프로토타입은 오염되지 않았다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 비교용 그냥 Three.js(`new Function`): fetch·XHR·WebSocket·beacon·이미지·SSE 여섯 경로로 `/exfil` 요청이 나가고 `HOST-TOKEN-123`·`sid=HOST-COOKIE`가 읽혔다. 무한 루프는 8초 동안 응답 없음, 메모리 폭탄은 탭 crash, 정점 4,004,001개 구와 메시 2만 개를 받아들였다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## CLI Boa attacks

- 17종: `fetch`·XHR·WebSocket·`importScripts`·localStorage·`require`·`process`·Deno·Bun 없음, `eval`·`Function`은 "Dynamic code evaluation is disabled in the Three-Live sandbox", `Object.prototype` frozen=true, `setTimeout` 없음, 동적 `import()`는 아무것도 불러오지 않음. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 무한 루프: TL105 "Maximum loop iteration limit 250000 exceeded", 0.22초. 메모리 폭탄: 4.66초 돈 뒤 TL105 "exceeded SECURITY_3D_EXECUTION_CEILING_MS (500 ms)", 최대 RSS 약 437MB(보통 장면 152MB), crash 없음. 정점 4,004,001개 구는 RangeError, 메시 2만 개는 500ms 상한으로 실패. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (추정) 500ms 실행 상한은 실행 중 선점이 아니라 끝난 뒤 재는 것으로 보인다(메모리 폭탄이 4.66초 돈 뒤 실패). 반복이 적은 무거운 코드는 상한보다 오래 돌 수 있다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Limits and gotchas

- npm 1.5.1과 main 차이: README대로 쓴 키트·옵션이 CLI에서 no-op 대리 객체가 되거나 없는 옵션이 된다. 모르는 이름도 에러 대신 TL102 경고와 대리 객체라 조용히 넘어간다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- TL601은 어두운 고정 배경 기준이라 갈색 책상·남색 의자 같은 평범한 색에도 나온다(방 장면 하나에 12개). 밝은 배경에 띄울 장면이면 의미가 적다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- `validate`의 `valid: true`는 장면이 맞다는 뜻이 아니다: 직접 계단 키트에 난간을 붙인 시도 세 번이 모두 `valid`였지만 난간 위치가 틀렸다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 번들: `three-live.min.js`(npm 1.5.1) 250,005B·gzip 86,972B, `three-live-full.min.js` 705,084B·244,709B, `three-live-viewer.min.js` 102,010B·34,331B, `three-live-r3f.min.js`(main) 92,290B·31,688B. 샌드박스 엔진(gzip 213KB)은 샌드박스를 띄울 때 따로 받는다. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Security and privacy

- 네트워크 동작(소스 기준): 첫 실행 바이너리 내려받기(체크섬 확인 없음, 404면 `releases/latest`, `THREE_LIVE_CLI_BIN`으로 피함), `from-image`(기본 `https://api.openai.com/v1/chat/completions`, gpt-4o-mini, 키는 `THREE_LIVE_AI_KEY`·`OPENAI_API_KEY`, https는 시스템 `curl`을 띄워 보냄), `textures bake`(OpenAI 호환 이미지 엔드포인트). 텔레메트리 코드는 찾지 못했다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 외부 프로그램: 텍스처 압축에 `cwebp`, `magick`, `ffmpeg`, `toktx`가 있으면 띄우고, `node --version`을 확인한다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- `link`는 아무것도 보내지 않지만 주소에 장면 코드 전체가 들어가므로, 주소 공유는 코드 공유와 같다. `--qr`은 터미널에 QR을 그릴 뿐이다(실행 안 함). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 실행하지 않은 것: `from-image`·`textures bake`(키 필요), 네이티브 SDK 빌드, Rust 소스 빌드, `link --qr`, R3F 어댑터 실제 연결. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Use cases

- 에이전트가 만든 3D 에셋을 CI에서 `validate`·`render`로 확인하고 4분할 그림을 PR에 붙이기(해 봄: Haiku MCP 루프). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- AI·사용자 생성 장면을 웹 앱에 미리 보기(일부: 시험 페이지에서 공격 20종 확인, 실제 앱 연결은 안 함). iframe 모드 권장. [source: 2026-12-16-three-live | as-of: 2026-12-16]
- 웹 장면을 `.usdz`로 구워 iPhone AR Quick Look으로 넘기기(일부: macOS Quick Look·SceneKit까지, `subdivisionScheme` 후처리 필요, iPhone은 안 봄). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- gym으로 게임 레벨을 에이전트에게 시험시키기(일부: 명령으로 두 스텝 클리어까지). [source: 2026-12-16-three-live | as-of: 2026-12-16]
- (아이디어) 키트 함수 + R3F 어댑터로 서버 없는 치수 구성기. [source: 2026-12-16-three-live | as-of: 2026-12-16]

## Related

- [[mcp]] — MCP 서버 10개 도구로 에이전트 검사 루프. [[claude-code]]로 `--strict-mcp-config` 연결.
- [[threert]] — 브라우저 없는 네이티브 Three.js 런타임(렌더 쪽), three-live는 격리·검사 쪽.
- [[model-viewer]] — README가 정적 `.glb` 표시에 권하는 대안, `three-live/viewer`가 호환 속성을 지원.
- [[react-three-fiber]] — `three-live/r3f` 어댑터의 대상.
- [[agent-egress]] — 에이전트 바깥 연결을 막고 재는 법과 함께 읽을 것.
