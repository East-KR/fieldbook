---
name: claymation
description: Three.js 위에서 인메모리 WASM SIMD128(f32x4) Surface Nets SDF 조형, MeshPhysicalMaterial.onBeforeCompile 지문·보로노이 엄지 자국·왁스 SSS·PCSS 그림자 셰이더, 12fps 스톱모션 시간 양자화(Clock·boil), 4× MSAA 매크로 틸트시프트 렌즈(clayLens)를 약 240 KB(gzip, three.js 포함)로 구현하는 오픈소스 키트 및 에이전트 스킬(fournarin/claymation v1.5.0, e395510, MIT). Three-Live·ThreeRT·Dither·voxl·Blender 클레이 파이프라인 비교와 웹 3D 실측이 필요할 때 읽는다.
aliases: ["Claymation", "fournarin/claymation", "claykit", "claywasm", "claypost", "claystage"]
metadata:
  type: tool
  repo: fournarin/claymation
  homepage: https://fournarin.github.io/claymation/
  license: MIT
  tags: [GPU, WebAssembly, 애니메이션, 에이전트 스킬, 성능, FE]
  status: tried
  last_verified: 2026-12-29
  sources: [2026-12-29-claymation]
  goals: [ui-design, dev-workflow]
  use_when: "브랜드 랜딩 페이지 히어로(mountStage clear:true), 미니 웹 게임(pad-hop 패턴), Git diff로 미세 수정 가능한 2~6초 심리스 점토 루프 영상을 코딩 에이전트와 함께 제작하거나, Three.js onBeforeCompile 프로시저럴 셰이더·인메모리 WASM SIMD128 SDF 조형 기법을 실전 적용할 때."
  avoid_when: "정교한 인간 얼굴·손가락·복잡한 리깅과 진정한 물리 다중 산란 SSS가 필수인 장편 클레이 필름(Blender Cycles 적합), 실내 GI·유리 굴절·WebGPU TSL이 핵심일 때(ThreeRT 적합), 또는 신뢰할 수 없는 외부 Three.js 코드를 보안 격리 실행해야 할 때(Three-Live iframe 모드 결합 필요)."
  install_risk: low
  cost: "최소 웹 코어 71.2 KB + three@0.162.0 168.8 KB = 240.0 KB gzip(풀 키트 117.8 KB) · WASM SIMD128 조형 0.01~0.12 s(JS 직렬 대비 3.3~9.0×) · 1080p WebGL2 프레임 2.1~4.7 ms(매크로)~11.8 ms(snail-log 1.19M tris) · 12fps Clock 시 rAF 79.7% 스킵·GPU 점유 17.2%"
  evidence: one-run
---

## Current picture

- `fournarin/claymation` v1.5.0(커밋 `e395510`, 239커밋, MIT, 스타 1,272·포크 66·오픈 이슈 18, 2026-12-28 HN 1위)은 외부 3D 모델·텍스처·영상 AI 없이 코드만으로 점토 질감과 스톱모션 촬영감을 실시간 웹 3D와 헤드리스 영상으로 구현하는 Three.js 키트이자 코딩 에이전트 스킬이다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 핵심 라이브러리 7,413줄(`claykit.js` 2,281줄 · `claywasm.js` 1,893줄 · `render.mjs` 1,171줄 · `claydoodle.js` 785줄 · `claytext.js` 474줄 · `clayexport.js` 184줄 · `claypost.js` 177줄 · `stage.js` 124줄 · `claystage.js` 118줄)이 단일 `claystage.js` 오케스트레이터를 공유한다. 최소 재생 코어는 256.0 KB(gzip 71.2 KB)로 `three@0.162.0`(168.8 KB)을 더해 약 240.0 KB gzip이다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- Apple Silicon macOS(Node v24.16.0 · Chromium 1255 ANGLE Metal WebGL2 1920×1080) 격리 실측: 인메모리 WASM SIMD128(`f32x4`) 조형기는 JS 직렬 대비 3.3~9.0배 빨랐고(`snail-log.js` 0.36초→0.04초, `balloon-hill.js` 0.55초→0.12초), 1080p 매크로 히어로(87k tris)에서 `hand: 1`(`CLAY_HAND`)은 표준 셰이더(2.10 ms) 대비 +47.6%(3.10 ms), PCSS 그림자(+0.50 ms), 4× MSAA 무리졸브 핑퐁 `clayLens`(+0.9~1.5 ms, 총 4.50 ms)를 보였다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- `lily-pond.js`(125메시, 403,788삼각형, 216 calls/draw) 2.5초 실시간 `rAF` 실측에서 기본 12fps `Clock`은 rAF 79.7%를 스킵해 60fps 대비 누적 드로우콜을 26,339→6,693회(3.9×), GPU 점유율을 40.5%→17.2%(2.4×)로 줄였으며, `boil=0.008`은 매 컷 정지 모델 화면 픽셀의 12.12%를 미세 요동시켰다(`boil=0` 0.48%). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 주의: 헤드리스 CLI(`render.mjs`)의 `three@0.162.0` 버전 고정 및 `onBeforeCompile` 청크 의존([[cautions-medium-3]] 598번), GLB 내보내기 시 셰이더 지문·Boil·렌즈 소실([[cautions-low-3]] 599번), `handmade({ flats })` 얇은 부위 절삭·`Clock({ fps: 60 })` VSync 드리프트(48.8 fps)·`ext` SDF의 WASM 우회·`ffmpeg` `libwebp_anim` 미내장 시 1건 테스트 실패(171/172 PASS)를 확인했다([[cautions-low-3]] 600번). [source: 2026-12-29-claymation | as-of: 2026-12-29]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 랜딩 페이지 3D 히어로(`mountStage clear:true`), 웹 미니 게임, 코딩 에이전트 기반 2~6초 심리스 점토 루프 제작에 즉시 도입을 권장한다(1회 실측). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- (판정) 인간 얼굴·손가락·장편 클레이 필름과 진정한 물리 다중 산란 SSS는 Blender Cycles를, 실내 GI·유리 굴절은 [[threert]]를, 비신뢰 외부 Three.js 코드 격리는 [[three-live]](iframe 모드)를 조합한다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- (판정) install_risk low: MIT 라이선스이며 브라우저 런타임은 완전 로컬·무텔레메트리다. 헤드리스 CLI는 네이티브 애드온 `gl@10.0.0-rc.1` 빌드가 필요하다(npm 12+에서는 install-scripts 승인 필요). [source: 2026-12-29-claymation | as-of: 2026-12-29]

## What it is

- **SDF 조형·3계층 메셔:** 10종 `sd.*` + 12종 `op.*` + `handmade(lumps/dents/flats)`에 `Symbol(sdf)` AABB AST를 부착하고, ① 인메모리 WASM SIMD128(`claywasm.js`, 200~800 B `evalSDF4` 0.05 ms 컴파일 + Node ≥70k셀 SharedMemory 병렬) → ② `compileSDF()` JS JIT + SAB 워커 → ③ 직렬 JS 폴백으로 Surface Nets 메시, 4-tap 사면체 노멀·뉴턴 투영, 5-step 접촉 AO 정점색을 추출한다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- **점토 셰이더(`clay()`):** `MeshPhysicalMaterial.onBeforeCompile`로 버텍스 `boil` 변위, 표준 `clayHeight`(`fwidth()` 안티-모아레 보로노이 지문) 대 클로즈업 `CLAY_HAND`(`clayDabs` log-sum-exp 컵·해석적 기울기·피부 드래그·95× 지문 와류·이색 얼룩·Wrap Diffuse), `dFdx/dFdy` 스크린공간 노멀 범프, `uClayGrip` 골 음영, Wax 채도·프레넬 산란, 12+20-tap 황금각 PCSS 그림자(`clayShadow`)를 주입한다. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- **세트·시계·렌즈·에이전트 스킬:** `claySet`(사이클로라마 + 6종 `LIGHTS`), `Clock`(12fps 양자화 + `WeakRef` `boil` + `shadowMap.autoUpdate=false`), `clayLens`(4× MSAA 무리졸브 핑퐁 + 17-tap 분리 가우시안 틸트시프트 + FXAA + 그레인), `render.mjs`(`--serve`, `--watch`, `--crop`, `--loopcheck`, `--stats`, `--glb`, `--obj`), `skills/claymation/SKILL.md`로 구성된다. [source: 2026-12-29-claymation | as-of: 2026-12-29]

## How to run

- 격리 설치·벤치·렌더: `git clone https://github.com/fournarin/claymation /tmp/claymation-lab && cd /tmp/claymation-lab && npm run setup && node scripts/bench-build.mjs` [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 헤드리스 스틸/GLB 및 정적 사이트: `node skills/claymation/scripts/render.mjs skills/claymation/assets/scenes/lily-pond.js --still 1.0 --stats`, `--glb --out /tmp/bunny`, `npm run site && python3 -m http.server 8080 -d _site`. 에이전트 스킬 설치는 `npx skills add fournarin/claymation`. [source: 2026-12-29-claymation | as-of: 2026-12-29]

## Observed results

- WASM SIMD128 대 JS JIT 조형(Apple Silicon, Node v24.16.0): `snail-log` 0.04 s vs 0.21 s(병렬)/0.36 s(직렬, 9.0×), `breakfast` 0.08 s vs 0.30 s/0.46 s(5.8×), `balloon-hill` 0.12 s vs 0.47 s/0.55 s(4.6×), `lily-pond` 0.09 s vs 0.26 s/0.30 s(3.3×). `clay-letters`(0.12 vs 0.10 s)·`doodle`(0.15 vs 0.14 s)은 `ext` 노드로 WASM 우회. [source: 2026-12-29-claymation | as-of: 2026-12-29]
- WebGL2 1920×1080 텔레메트리(Chromium 1255, `autoReset=false` + GPU 동기화): 씬별 포즈+그림자 `bunny` 7.40 ms(15 calls, 24.6k tris), `clay-letters` 4.10 ms(48 calls, 92.9k tris), `lily-pond` 5.80 ms(216 calls, 403.8k tris; `nolens` 3.90 ms), `balloon-hill` 7.70 ms(147 calls, 851.2k tris), `breakfast` 8.60 ms(162 calls, 994.7k tris), `snail-log` 11.80 ms(170 calls, 1.19M tris). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 셰이더 변인(87k tris 매크로, 1080p): `std+nolens+PCF` 2.10 ms → `hand:1+nolens+PCF` 3.10 ms(+47.6%) → `+PCSS` 3.60 ms → `+clayLens` 4.50 ms(+shadow 4.70 ms). 2.5초 FPS 스텝핑(`lily-pond`): 8fps 4,534 calls(10.1% GPU), 12fps 6,693 calls(17.2%, rAF 79.7% 스킵), 24fps 13,170 calls(23.4%), 60fps 26,339 calls(40.5%, 실효 48.8 fps). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 테스트·내보내기: `npm test` 172건 중 171 PASS · 1 FAIL(`tests/render.test.mjs:331` `ffmpeg` `libwebp_anim` 미내장, `mp4`·`gif` PASS). `bunny.js --glb` 515 KB(12fps STEP 키프레임) 0.0 s 출력. [source: 2026-12-29-claymation | as-of: 2026-12-29]

## Limits and gotchas

- `render.mjs`는 `headless-gl` WebGL1 폴백 때문에 `three@0.162.0`을 강제하며 r163 이상이면 종료한다. 브라우저는 r188까지 지원하지만 `onBeforeCompile` 청크 문자열 패치에 의존한다([[cautions-medium-3]] 598번). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- `toGLB`/`toOBJ`는 `lumps`·`dents`·정점 AO·12fps STEP 키프레임만 내보내며 GLSL 지문·왁스 Wrap·`boil`·렌즈는 포함하지 않는다([[cautions-low-3]] 599번). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 얇은 귀·속 빈 컵에 `handmade({ flats })`를 주면 반평면 절삭으로 벽이 파이며, `Clock({ fps: 60 })`은 60Hz VSync 드리프트로 20.3%를 건너뛰어 48.8 fps로 저하된다. `ext` SDF는 WASM을 우회하고 `--webp`는 `libwebp_anim` 내장 `ffmpeg`를 요구한다([[cautions-low-3]] 600번). [source: 2026-12-29-claymation | as-of: 2026-12-29]

## Security and privacy

- 브라우저 라이브러리와 플레이그라운드·드로잉 앱은 100% 클라이언트 로컬 WebGL로 동작하며 외부 업로드나 텔레메트리가 없다. 단, 신뢰할 수 없는 사용자 씬 코드를 호스트 페이지에서 직접 `import()`하는 경우 별도 격리가 없으므로 [[three-live]]식 불투명 출처 `iframe` 격리가 필요하다. [source: 2026-12-29-claymation | as-of: 2026-12-29]

## Use cases

- 브랜드 랜딩 페이지 히어로(`mountStage({ clear: true })`) 실시간 투명 점토 디오라마 임베드(직접 실행). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- 코딩 에이전트 스킬 + `render.mjs --serve`/`--crop`/`--loopcheck`로 편집 가능한 2~6초 점토 루프 제작(직접 실행). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- `pad-hop` 패턴(`logic.js` + `loop: false` 점토 스테이지) 기반 12fps 스톱모션 웹 게임(직접 실행). [source: 2026-12-29-claymation | as-of: 2026-12-29]
- `render.mjs --glb --scale 0.05` 초안 블로킹 후 Blender Cycles SSS 최종 마스터링 하이브리드(일부 확인). [source: 2026-12-29-claymation | as-of: 2026-12-29]

## Related

- [[three-live]] — 비신뢰 Three.js 코드의 Boa CLI·iframe 보안 격리 런타임 대 Claymation의 점토 아트 디렉션 엔진 비교.
- [[threert]] — 60fps 실시간 패스 트레이싱·네이티브 WebGPU 런타임 대 Claymation의 ~240 KB WebGL 촉감 근사 비교.
- [[dither-lang]] — 26~171 KB 단일 HTML 크리에이티브 코딩 언어 대 Claymation의 표준 JS/Three.js npm 생태계 통합 비교.
- [[voxl]] — 원격 OS 60fps WebCodecs 영상 중계 대 클라이언트 브라우저 무서버 실시간 WebGL 렌더링 대조.
- [[demolab]] — 본 분석에 적용한 1차 소스 해부·WebGL2 파라미터 매트릭스 캡처·무키 2배율 시각 QA 방법론.
