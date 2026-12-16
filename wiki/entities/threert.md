---
name: threert
description: meshy-dev/ThreeRT (v0.1.1, commit bc7f815, MIT). 브라우저를 떼어낸 Three.js용 네이티브 Rust + wgpu 3D 런타임으로, 실시간 60 fps 하드웨어 패스 트레이서(--renderer path), 2.99 MiB 네이티브 WebGPU 래스터 런타임(--renderer webgpu), 브라우저 WASM 패스 트레이서(renderer/web)를 함께 제공한다. Apple M4 Pro 실측, 표준 Three.js r187 비교, 재구성 5종 및 Chromium Tint 버그·패치 결과가 필요할 때 읽는다.
aliases: ["ThreeRT", "meshy-dev/ThreeRT", "@threert/scene", "@threert/gameplay", "@threert/voxel", "threert-render"]
metadata:
  type: tool
  repo: meshy-dev/ThreeRT
  homepage: https://threert.dev
  license: MIT
  tags: [FE, WebGPU, Three.js, Rust, 데스크톱]
  status: tried
  last_verified: 2026-12-06
  sources: [2026-12-06-threert]
  goals: [ui-design, dev-workflow]
  use_when: "실시간 60 fps 동적 GI·유리 굴절·다중 발광체 씬을 섀도맵·프로브 튜닝 없이 그리거나, AI 코딩 에이전트가 `@threert/scene` 코드를 쓰고 CLI(`render`·`compare`·`live`)로 물리 스냅샷을 자동 검증할 때. macOS·Linux에서 Electron(445 MB) 없이 표준 Three.js r187 + TSL을 2.99 MiB 네이티브 바이너리(`--renderer webgpu`)로 배포할 때."
  avoid_when: "소형 웹 3D·저사양 모바일·Windows 네이티브 데스크톱(`--renderer webgpu` Windows 미지원)·기존 GLSL `ShaderMaterial`/`onBeforeCompile`/R3F 생태계가 필수일 때(소형 씬에서 Three.js WebGL2는 2.95~9.41 ms인 반면 ThreeRT `path`는 14~16 ms 바닥 비용이 발생)."
  install_risk: low
  cost: "npm 4.26초 · `--renderer path` 50.37초(29.97 MiB, 64 spp RSS 308.9 MiB) · `--renderer webgpu` 41.50초(2.99 MiB, RSS 68.55 MiB, 콜드 130 ms) · `renderer/web` wasm32 52.93초(brotli 2.08 MiB, 1회)"
  evidence: one-run
---

## Current picture

- `meshy-dev/ThreeRT`(v0.1.1, commit `bc7f815`, MIT, ★ 812)는 MeshyAI의 네이티브 Three.js 런타임으로, 단방향 의존성(`threert-path → threert-runtime ← threert-webgpu`) 위에 실시간 하드웨어 패스 트레이서(`--renderer path`), 코드 무수정 Three.js r187+TSL 네이티브 WebGPU 런타임(`--renderer webgpu`), 브라우저 WASM 패스 트레이서(`renderer/web`) 세 타깃을 제공한다(별도 PocketJS 레포의 PS3 실험 경로 포함). [source: 2026-12-06-threert | as-of: 2026-12-06]
- Apple M4 Pro(24GB, macOS 27.2.1, Metal `hwrt: true`)에서 세 타깃을 직접 빌드했다: `--renderer path` 50.37초(`threert-render` 29.97 MiB), `--renderer webgpu` 41.50초(`threert-webgpu-sample` 2.99 MiB, 금지 크레이트 0/89 게이트 통과, 1280×720 4프레임 88.9 ms·콜드 스타트 130 ms·최대 RSS 68.55 MiB), `renderer/web` wasm32 52.93초(19,563 KiB raw / brotli 2,131 KiB = 2.08 MiB)(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 오프라인 256 spp(1280×720, 디노이저 OFF)에서 `material-grid`(217,730 삼각형) 최대 **111.08M samples/s**(2.12초), `cornell-box` 107.95M samples/s(1→4→16→64 spp ΔE76 `10.14→5.58→2.79→1.27` $1/\sqrt{N}$ 수렴), `studio-glass` 64 spp 최대 RSS 308.9 MiB를 기록했다(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 같은 `@threert/scene` 5개 씬을 Playwright Chromium의 표준 Three.js r187(WebGL2·WebGPU SSGI+SSR+TRAA)과 겨뤄 본 결과 ThreeRT Live 60 fps(`15.37~15.89 ms`)가 모든 씬에서 ΔE76 오차를 **2.2~6.2배** 줄였다(`sun-room` WebGPU 53.75 / 프로브 20.68 vs ThreeRT 3.98; `studio-glass` WebGPU 18.96 vs ThreeRT 3.06; `lamp-rooms` 96광원 16.65 ms)(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 고정 스케일 0.67 재구성 5종(`off`, `fsr`, `metalfx`, `builtin`, `metalfx-denoised`) 모두 폴백 없이 실행됐고, M4 Pro에서는 `metalfx`가 `builtin`보다 1.2~1.5 ms 빠르면서(`studio-glass` 14.08 vs 15.61 ms) SSIM(0.7394)도 가장 높았다(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 가장 중요한 주의점: 커밋 `bc7f815` 원본 `renderer/web`은 `post_optics.wgsl:47` 때문에 Chromium Dawn/Tint에서 `workgroupBarrier` uniformity 컴파일 오류로 검은 화면이 나며(1줄 제거 패치 후 60 fps·GPU 13.8 ms 확인), `cargo test --release` 322건 중 `inplace_tests` 3건이 실패했고 소비자용 Mac/iOS 앱은 클로즈드 소스다. [[cautions-low-2]] 492·493번. [source: 2026-12-06-threert | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 실시간 60 fps 물리 GI·유리 굴절·다중 발광체 씬이나 AI 에이전트 3D 코드→스냅샷 자동 검증 루프에 추천한다(1회 실측, Three.js WebGPU 대비 ΔE 2.2~6.2배 절감). [source: 2026-12-06-threert | as-of: 2026-12-06]
- (판정) macOS·Linux에서 Electron(445 MB)을 버리고 표준 Three.js r187+TSL 데스크톱 앱을 가볍게 배포할 때 `--renderer webgpu`(2.99 MiB, 68.55 MiB RSS)를 추천한다(단 Windows 미지원, 1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- (판정) 일반 모바일 웹 3D, 저사양 기기, 기존 GLSL `ShaderMaterial`·R3F 생태계 프로젝트에는 비추천이다. 소형 씬에서 표준 Three.js WebGL2(2.95~9.41 ms)가 ThreeRT `path`(15.4~15.9 ms)보다 훨씬 가볍고, 정적 스틸 수렴만 필요하면 `three-gpu-pathtracer`가 부담이 덜하다(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- (판정) install_risk low: 소스 빌드와 격리 Rust 툴체인이 프로젝트 폴더 안에서 끝나고 외부 텔레메트리 강제가 없다. 단 소비자용 앱은 클로즈드 소스이고 `renderer/web`은 `bc7f815` 기준 Tint uniformity 버그를 주의한다. [[cautions-low-2]] 492·493번. [source: 2026-12-06-threert | as-of: 2026-12-06]

## What it is

- `meshy-dev/ThreeRT`는 2026-11-10 `taichi-dev/serverless-agent-test`에서 분리된 MeshyAI 리서치 프로젝트로, `@threert/scene`(물리 단위 lux/cd/nits), `@threert/gameplay`(Verse 스타일 트랜잭션 OCC), `@threert/voxel`(파괴 복셀) 패키지와 Rust+`wgpu` 네이티브 엔진을 제공한다. [source: 2026-12-06-threert | as-of: 2026-12-06]
- `path` 렌더러(`renderer/`)는 `wgpu 30`(증분 TLAS 패치 `wgpu-core`), `wesl 0.6`(13개 `@if` 플래그), `rquickjs 0.12`, Rapier 3D(비트 결정론 패치 `glamx`/`parry3d`), 하드웨어 레이 쿼리(`trace_hw.wgsl`)·16-bin SAH SW-BVH(`bvh.rs`, `STACK=48`), GGX 다중 산란 BSDF, Light Tree(`ltree.rs`, 라이브 8 RIS), 2-Pass ReSTIR DI·GI, 서브그룹 가속 다단계 Radiance Cache, MetalFX/DLSS/FSR/OIDN, UE5 호환 후처리(`post_optics.wgsl`)로 구성된다. [source: 2026-12-06-threert | as-of: 2026-12-06]
- `webgpu` 렌더러(`runtime/` + `webgpu/`)는 PocketJS `pocket-guest-jsc`(JavaScriptCore) 위에 `wgpu 25`로 네이티브 `navigator.gpu`와 CoreGraphics/CoreText Canvas2D를 구현해 표준 Three.js r187 `WebGPURenderer` + TSL을 무수정 실행한다. [source: 2026-12-06-threert | as-of: 2026-12-06]

## How to run

- 사전 요구: Node 24, Bun, Rust `1.100.0`(`rust-toolchain.toml` 고정, `wasm32-unknown-unknown` 타깃). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 네이티브 `path` 빌드·렌더: `npm install && node tools/build-scenes.ts && node tools/build.ts --renderer path` 후 `./renderer/target/release/threert-render render out/bundles/cornell-box.js -o cornell.png --spp 32` 또는 `live <bundle.js> --fps 60 --reconstruction metalfx`. [source: 2026-12-06-threert | as-of: 2026-12-06]
- 네이티브 `webgpu` 빌드·게이트 검증: `node tools/build.ts --renderer webgpu && node tools/check-webgpu-gate.ts --render`. [source: 2026-12-06-threert | as-of: 2026-12-06]
- 브라우저 WASM 패스 트레이서: `wasm-bindgen-cli 0.2.130` 설치 후 `node tools/build-web.ts <scene.ts> -o <dir>`(단 커밋 `bc7f815`는 `renderer/shaders/live/post_optics.wgsl:47` 제거 패치 필요). [source: 2026-12-06-threert | as-of: 2026-12-06]

## Observed results

- TS/빌드(Apple M4 Pro, macOS 27.2.1): `npm install` 4.26초(57패키지), `npm test` 5.39초(325/326 통과, 1 스킵), `typecheck` 6.39초(10개 프로젝트 0오류), `build-scenes.ts` 0.21초(21번들, 280~295 KiB), `--renderer path` 50.37초(29.97 MiB), `--renderer webgpu` 41.50초(2.99 MiB, 89크레이트 중 금지 0건, 1280×720 4프레임 88.9 ms·콜드 130 ms·RSS 68.55 MiB)(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 오프라인 256 spp(1280×720, `--no-denoise`): `cornell-box` 2.19초(107.95M/s, 1/4/16/64 spp ΔE `10.14/5.58/2.79/1.27`), `material-grid` 2.12초(111.08M/s), `sun-room` 7.01초(33.64M/s), `neon-reflections` 4.76초(49.57M/s), `lamp-rooms` 4.73초(49.87M/s), `studio-glass` 7.00초(33.72M/s, 64 spp RSS 308.9 MiB·피크 832.3 MiB)(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 같은 씬 3자 비교(1280×720, 기준 256 spp): `studio-glass` WebGL2 9.41 ms(ΔE 18.13) / WebGPU 13.10 ms(ΔE 18.96) / ThreeRT Live 15.67 ms(ΔE 3.06); `sun-room` WebGL2 4.92 ms(ΔE 56.24) / WebGPU 기본 10.85 ms(ΔE 53.75) / WebGPU 프로브 10.98 ms(ΔE 20.68) / ThreeRT Live 15.86 ms(ΔE 3.98); `cornell-box` WebGL2 2.95 ms(ΔE 13.60) / WebGPU 7.65 ms(ΔE 16.08) / ThreeRT Live 15.89 ms(ΔE 1.05)(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 재구성 5종(`studio-glass`, `scale=0.67`): `off` 11.59 ms(ΔE 7.36), `fsr` 13.73 ms(ΔE 3.15), `metalfx` 14.08 ms(ΔE 3.06, SSIM 0.7394), `builtin` 15.61 ms(ΔE 3.05, SSIM 0.7378), `metalfx-denoised` 15.95 ms(f1 ΔE 3.71, f64 ΔE 3.43). 30프레임 오빗 회전 중 GPU p50 15.80 ms(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 브라우저 WASM(`renderer/web`, `studio-glass`): 원본은 `post_optics.wgsl:47` Tint uniformity 오류로 실패; 1줄 제거 패치 후 Playwright Chromium WebGPU에서 60 fps(GPU 13.8 ms, scale 0.60, 모듈 34.4 ms, 초기화 305.5 ms) 동작 확인(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]

## Limits and gotchas

- 커밋 `bc7f815` 원본 `renderer/web`은 `renderer/shaders/live/post_optics.wgsl:47`(`if (!in_bounds && !auto_ae) { return; }`) 때문에 Chromium Dawn/Tint에서 `workgroupBarrier` non-uniform 오류가 발생한다. [source: 2026-12-06-threert | as-of: 2026-12-06]
- `cargo test --release --locked` 322건 중 `inplace_tests` 3건(`moves_in_place_leave_what_a_build_does`, `an_instanced_object_given_another_material_has_it_in_its_copies_rows`, `a_posed_skinned_model_is_added_in_place`)이 0.22~0.62 스텝 오차로 직렬 실행에서도 실패했다(1회). [source: 2026-12-06-threert | as-of: 2026-12-06]
- 소형 씬에서도 14~16 ms 바닥 비용이 발생하며, 빠른 카메라 오빗 회전 중 구면 굴절 유리 내부에서 모션 벡터 불일치로 인한 일시적 스파클 노이즈가 관찰됐다(정지 후 16프레임 내 수렴). [source: 2026-12-06-threert | as-of: 2026-12-06]
- `--renderer webgpu`는 Windows 미지원이며, 기존 Three.js의 GLSL `ShaderMaterial`·`onBeforeCompile`은 `path`(WGSL `MaterialFunction`)나 `webgpu`(TSL)에 그대로 이식되지 않는다. [source: 2026-12-06-threert | as-of: 2026-12-06]

## Security and privacy

- 소스 빌드는 프로젝트 폴더 내에서 완결되며 강제 텔레메트리가 없으나, `threert.dev/download` 소비자용 macOS·iOS 클라이언트는 클로즈드 소스 프리웨어이고 `bun scripts/setup.ts` 대형 데모 에셋은 CC BY 4.0·ODbL 등 제3자 라이선스가 혼재한다. [[cautions-low-2]] 492·493번. [source: 2026-12-06-threert | as-of: 2026-12-06]

## Use cases

- AI 코딩 에이전트가 `@threert/scene` 씬 코드를 작성하고 `threert-render` CLI(`render`, `stats`, `compare`, `live`)로 물리 스냅샷과 ΔE 수치를 자동 검증하는 루프(직접 해 봄). [source: 2026-12-06-threert | as-of: 2026-12-06]
- macOS·Linux에서 Electron(445 MB) 대신 2.99 MiB 네이티브 바이너리(`--renderer webgpu`)로 표준 Three.js r187+TSL 앱이나 헤드리스 스냅샷 도구를 실행(직접 해 봄). [source: 2026-12-06-threert | as-of: 2026-12-06]
- (아이디어) 실시간 실내 채광·유리 굴절·다중 네온·파괴 복셀 물리가 핵심인 네이티브 3D 쇼룸·인테리어 시뮬레이터(`LiveCore` C ABI + SwiftUI 템플릿). [source: 2026-12-06-threert | as-of: 2026-12-06]

## Related

- [[gpui]], [[playwright-test]], [[unlimited-svg]]. [source: 2026-12-06-threert | as-of: 2026-12-06]
- [[three-live]]: 같은 Three.js를 브라우저 밖에서 돌리지만, threert가 렌더 런타임이라면 three-live는 믿지 못할 장면 스크립트를 Boa VM·Worker·iframe에 가두고 검사하는 쪽이다. [source: 2026-12-16-three-live | as-of: 2026-12-16]
