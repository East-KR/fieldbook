---
name: 2026-12-29-claymation
description: "원문 글: Claymation, Three.js와 WASM SDF로 실시간 스톱모션 점토를 빚는 셰이더 키트 해부. Three.js 위에서 SDF 조형, 지문·왁스 셰이더, 12fps 스톱모션 시간 양자화로 실시간 점토 애니메이션을 구현하는 오픈소스 키트 Claymation의 셰이더 구조와 웹 렌더링 성능을 검증했습니다."
metadata:
  type: "article"
  title: "Claymation, Three.js와 WASM SDF로 실시간 스톱모션 점토를 빚는 셰이더 키트 해부"
  date: "2026-12-29"
  repo: "fournarin/claymation"
  tags: ["GPU", "WebAssembly", "애니메이션", "에이전트 스킬", "성능", "FE"]
  reading_minutes: 25
  byline: "github.com/fournarin/claymation fournarin.github.io/claymation 읽는 데 25분 v1.5.0 (e395510)"
  human_page: "../../site/2026-12-29-claymation.html"
---

# Claymation, Three.js와 WASM SDF로 실시간 스톱모션 점토를 빚는 셰이더 키트 해부

Three.js 위에서 SDF 조형, 지문·왁스 셰이더, 12fps 스톱모션 시간 양자화로 실시간 점토 애니메이션을 구현하는 오픈소스 키트 Claymation의 셰이더 구조와 웹 렌더링 성능을 검증했습니다.

## 요약

Three.js 위에서 SDF 조형, 지문·왁스 셰이더, 12fps 스톱모션 시간 양자화로 실시간 점토 애니메이션을 구현하는 오픈소스 키트 Claymation의 셰이더 구조와 웹 렌더링 성능을 검증했습니다.

**판정: 웹 히어로·미니 게임·에이전트 3D 루프 제작에 도입 권장** MIT 라이선스와 약 240 KB(gzip, three.js 포함) 코어만으로 인메모리 WASM SIMD128 SDF 조형, 지문·보로노이 엄지 자국 GLSL, 12fps 시간 양자화, 매크로 틸트시프트 렌즈까지 제공합니다. 단, 헤드리스 CLI는 `three@0.162.0`에 고정돼 있고 GLB 내보내기 시 셰이더 지문과 Boil이 빠지므로 장편·인물 리깅은 Blender와 분담합니다.

### 격리 환경 5단계 코드 해부·WebGL2 직접 렌더링·성능 실측 흐름

1. **코어 7.4K줄 해부**: `claykit.js`·`claywasm.js`·`claypost.js`·`claystage.js`·`render.mjs`를 해부했습니다.
2. **WASM 대 JS 벤치**: 8개 씬에서 WASM SIMD128(`f32x4`)과 JS JIT 조형 속도를 실측해 최대 9.0배 가속을 확인했습니다.
3. **셰이더 변인 매트릭스**: Chromium WebGL2(1080p)에서 `lumps`·`detail`·`prints`·`grip`·`hand:1`·조명 6종·`clayLens`를 캡처했습니다.
4. **12fps·Boil 계측**: 8·12·24·60 fps별 rAF 스킵률·드로우콜·GPU 점유율과 정점 `boil` 픽셀 차분을 실측했습니다.
5. **6종 생태계 대조**: Three-Live·ThreeRT·Dither·voxl 및 Blender 클레이 파이프라인과 표현력·성능·재사용성을 비교했습니다.

### 외부 3D 에셋 0개, 240 KB gzip 코어로 5단계 실시간 점토 파이프라인을 통합했습니다

`fournarin/claymation` v1.5.0(`e395510`, MIT)은 브라우저 마운트(`stage.js`), 헤드리스 렌더러(`render.mjs`), GLB 내보내기(`clayexport.js`), 플레이그라운드, 손그림 앱(`claydoodle.js`)이 모두 단 하나의 `claystage.js`(118줄)를 공유합니다.

전체 라이브러리는 397.3 KB(gzip 117.8 KB), 최소 재생 코어는 71.2 KB로 `three@0.162.0`(168.8 KB)을 합쳐 약 240.0 KB입니다. 내장 씬 4종(`lily-pond`~`clay-letters`) 모두 91~111 ms 조형 후 1080p WebGL2로 구동됐습니다.

*[그림] SDF AST → WASM SIMD128 Surface Nets → clay() GLSL → 12fps Clock → clayLens 5단계 구조입니다.*

*[그림] Playwright Chromium WebGL2(1080p)로 직접 실행·캡처한 공식 내장 씬 4종과 텔레메트리입니다.*

### 인메모리 WASM SIMD128(`f32x4`) 조형기가 순수 SDF 메시 추출을 최대 9배 가속합니다

`claywasm.js`(1,893줄)는 별도 빌드 도구 없이 순수 SDF AST를 약 200~800 B WASM 모듈로 0.05 ms 만에 컴파일해 4×4×4 희소 격자, Surface Nets, 4-tap 사면체 노멀·뉴턴 투영, 5-step 접촉 AO 정점색 베이크까지 `f32x4` SIMD로 실행합니다.

`snail-log.js`(139만 삼각형)는 JS 직렬 0.36초→WASM 0.04초(9.0배), `balloon-hill.js`는 0.55초→0.12초(4.6배)로 줄었습니다. 반면 외부 `ext` SDF를 쓰는 `clay-letters`·`doodle`은 JS로 우회하며, `handmade({ flats })`는 얇은 귀·속 빈 컵을 베어내는 부작용을 확인했습니다.

*[그림] 동일 SDF 모델의 4단계 점토화 변환(순수 CG → handmade → 표준 clay() → hand:1+clayLens)입니다.*

*[그림] WASM SIMD128 대 JS JIT 조형 시간, 1080p 셰이더 비용, gzip 번들 무게 종합 실측입니다.*

### `clay()` GLSL 훅이 표준 지문과 클로즈업 `hand:1` 보로노이 엄지 자국·왁스 SSS를 구현합니다

`MeshPhysicalMaterial.onBeforeCompile` 점토 셰이더는 원거리용 `clayHeight`(`fwidth()` 안티-모아레 보로노이 지문)와 클로즈업용 `CLAY_HAND`(`clayDabs` log-sum-exp 컵 + 해석적 기울기 + 피부 드래그 + 95× 지문 와류 + Wrap Diffuse)로 분기합니다.

1080p 매크로 실측에서 `hand: 1`은 표준 모드(2.10 ms) 대비 +47.6%(3.10 ms), 12+20-tap PCSS 그림자(`clayShadow`)는 +0.50 ms(3.60 ms), 4× MSAA 무리졸브 핑퐁 `clayLens`는 +0.9~1.5 ms(4.50 ms)를 추가했습니다.

*[그림] 렌즈 블러를 끈 동일 매크로 시점에서의 detail·prints·grip·hand:1 4종 비교입니다.*

*[그림] claySet() 내장 6종 미니어처 조명 프리셋(studio~night) 실측 비교입니다.*

### 12fps 시간 양자화는 rAF 79.7%를 스킵하며 매 컷 `boil`로 표면 픽셀 12.12%를 흔듭니다

`Clock({ fps: 12 })`은 새 스톱모션 프레임에만 `update(t)`와 `WeakRef` 기반 `boil(frame)` 정점 변위, `shadowMap.needsUpdate`를 실행합니다. 정지 모델 차분에서 `boil=0.008`은 프레임당 12.12% 픽셀을 변화시켰습니다(`boil=0` 시 0.48%).

`lily-pond.js` 2.5초 실측에서 12fps는 60fps 대비 누적 드로우콜을 26,339→6,693회(3.9배), GPU 점유율을 40.5%→17.2%(2.4배) 낮췄습니다. 단, `fps: 60`은 VSync 드리프트로 20.3%를 건너뛰어 실효 48.8 fps로 떨어졌습니다.

*[그림] 정점 boil 14× 차분 맵과 8·12·24·60 fps별 드로우콜·GPU 점유율 실측입니다.*

*[그림] 분필 점토 대 왁스 점토(shine/wax) 및 clayLens 유무에 따른 미니어처 스케일감 비교입니다.*

### Three-Live·ThreeRT·Dither·voxl·Blender와 대조하면 경량 실시간 촉감 영역이 뚜렷합니다

Three-Live는 `iframe` 코드 격리에, ThreeRT는 60fps 물리 GI·유리 굴절에, Dither는 단일 HTML CV/기하/레이마칭에, voxl은 원격 OS 60fps 중계에, Blender Cycles는 진정한 물리 SSS·장편 리깅에 각각 강합니다.

Claymation은 ~240 KB 웹 번들, MIT 라이선스, 에이전트 룩데브 CLI(`--serve`, `--crop`, `--glb`), 실시간 게임(`pad-hop`)을 하나로 엮었습니다. 단, CLI `three@0.162.0` 고정, GLB 지문·Boil 소실, `ffmpeg` `libwebp_anim` 의존성(테스트 171/172 PASS)에 주의해야 합니다.

*[그림] Claymation 대 Three-Live·ThreeRT·Dither·voxl·Blender 클레이 파이프라인 6축 비교표입니다.*

*[그림] 6종 그래픽스 도구 포지셔닝, 시나리오별 가이드 및 4대 실전 제약 요약입니다.*

### 격리 환경 조형·WebGL2 1080p·스톱모션 핵심 실측 수치

- 3.3~9.0× WASM 가속: 인메모리 WASM SIMD128 대 JS 직렬 조형 (`snail-log` 0.04s vs 0.36s)
- 79.7% rAF 스킵: `lily-pond` 12fps 누적 드로우콜 6,693회(60fps 대비 3.9× 절감 · GPU 17.2%)
- 2.1→4.5 ms / 1080p: 표준 `clay()`(2.1ms) → `hand:1`(3.1ms) → +PCSS(3.6ms) → +`clayLens`(4.5ms)
- 240 KB 코어 gzip: 최소 코어 71.2 KB + `three@0.162.0` 168.8 KB (외부 3D 에셋 0개)

### Claymation v1.5.0 검증 요약

**직접 확인한 핵심 강점**

- 인메모리 WASM SIMD128(`f32x4`) 컴파일러가 139만 삼각형 씬을 0.04초 만에 조형하고 5-step 접촉 AO까지 베이크합니다.
- `clay()`의 `hand:1` 보로노이 컵·95× 지문 와류·`fwidth()` 안티-모아레·PCSS 그림자와 무리졸브 핑퐁 `clayLens`가 1080p 4.5~11.8 ms로 동작합니다.
- 12fps 시간 양자화와 `WeakRef` 정점 `boil`이 GPU 점유를 2.4배 낮추면서 매 컷 표면 12.12% 픽셀에 수작업 촉감을 부여합니다.
- MIT로 웹 마운트(`mountStage`), 헤드리스 CLI(`--serve`, `--crop`, `--stats`), STEP GLB(515 KB), 에이전트 스킬이 단일 `claystage.js` 위에서 동작합니다.

**확인된 제약과 주의점**

- 헤드리스 CLI(`render.mjs`)가 `headless-gl` WebGL1 폴백 때문에 `three@0.162.0`에 고정돼 있고, 셰이더가 `onBeforeCompile` 청크 패치에 의존합니다.
- GLB/OBJ 내보내기 시 `lumps`·`dents`·AO·STEP 키프레임은 유지되지만 GLSL 지문·왁스 Wrap·`boil`·렌즈는 빠집니다.
- `handmade({ flats })`는 얇은 귀·속 빈 컵을 절삭하며, `Clock({ fps: 60 })`은 VSync 드리프트로 실효 48.8 fps로 저하됩니다.
- `ext` SDF는 WASM을 우회하며, `libwebp_anim` 미내장 `ffmpeg`에서는 `--webp` 및 테스트 1건이 실패합니다(171/172 PASS).

### Claymation v1.5 대 Fieldbook 그래픽스 스택 및 Blender 선택 축

**Claymation v1.5 (실시간 웹 SDF · 촉감 셰이더)**

- 외부 에셋 없이 약 240 KB gzip 코드로 브라우저에서 즉석 조형·렌더링합니다.
- 지문·엄지 자국·왁스 SSS 근사·12fps 스톱모션·매크로 틸트시프트가 통합돼 있습니다.
- React/Vue 임베드, 웹 게임, 에이전트 룩데브 CLI까지 MIT로 바로 씁니다.

**Three-Live · ThreeRT · Dither · voxl · Blender**

- Three-Live는 `iframe` 코드 격리에, ThreeRT는 60fps 물리 GI·유리 굴절에 강합니다.
- Dither는 26~171 KB 단일 HTML CV/기하/레이마칭에, voxl은 원격 OS 60fps 중계에 적합합니다.
- Blender Cycles는 진정한 물리 SSS와 인체·손가락 장편 클레이 필름 제작의 표준입니다.

### 도입 적합성 판단

**적합한 경우**

- 브랜드 랜딩 히어로(`clear: true`)나 웹 미니 게임에 수작업 점토 촉감을 실시간으로 올릴 때
- 영상 AI 대신 Git diff로 미세 수정 가능한 2~6초 심리스 루프를 코딩 에이전트로 만들 때
- Three.js `onBeforeCompile` 프로시저럴 노멀·PCSS·인메모리 WASM SIMD128 SDF를 학습할 때

**맞지 않는 경우**

- 인간 얼굴·손가락·복잡한 리깅과 진정한 물리 다중 산란 SSS가 필수인 장편 필름(Blender 권장)
- 실내 GI·다중 유리 굴절·최신 Three.js WebGPU TSL이 핵심일 때(ThreeRT / WebGPU 권장)
- 신뢰할 수 없는 외부 Three.js 코드를 안전하게 격리 실행해야 할 때(Three-Live `iframe` 결합)

### 활용 시나리오

- **랜딩 페이지 히어로에 투명 배경 12fps 실시간 점토 디오라마를 올릴 때** [직접 확인]: `mountStage({ scene, canvas, clear: true })`로 배경을 투명화하고 화면 밖 자동 일시정지와 `prefers-reduced-motion`까지 기본 대응합니다.
- **코딩 에이전트로 2~6초 점토 루프를 반복 룩데브하며 제작할 때** [직접 확인]: `npx skills add fournarin/claymation` 후 `render.mjs --serve`, `--sheet 6`, `--crop`, `--loopcheck`로 에이전트가 직접 프레임을 점검합니다.
- **Three.js에서 코드 기반 스톱모션 웹 게임을 만들 때** [직접 확인]: `pad-hop`처럼 순수 규칙(`logic.js`)과 `loop: false` 점토 스테이지(`scene.js`)를 분리해 12fps 리듬으로 1080p 6~12 ms 대역에서 구동합니다.
- **Claymation으로 빠르게 조형한 장면을 Blender Cycles로 넘겨 마스터링할 때** [일부 확인]: `render.mjs scene.js --glb --scale 0.05`로 12fps STEP 키프레임·정점 AO를 내보낸 뒤 Blender에서 지문·SSS 셰이더만 보강합니다.

### 설치 전 확인 사항

- [중간] 헤드리스 CLI(`render.mjs`)는 `headless-gl` WebGL1 폴백 때문에 `three@0.162.0`을 강제하며 r163 이상이면 즉시 종료합니다. 브라우저는 r188까지 동작하나 `onBeforeCompile` 청크 패치에 의존합니다.
- [낮음] GLB/OBJ 내보내기는 기하 `lumps`·`dents`·AO·STEP 키프레임만 담고 GLSL 지문·왁스 Wrap·`boil`·렌즈는 제외하므로 외부 툴에서 재질 재구성이 필요합니다.
- [낮음] 얇은 돌출부에 `handmade({ flats })`를 주면 벽이 베어지며, `Clock({ fps: 60 })`은 VSync 드리프트로 실효 48.8 fps로 떨어집니다. `--webp`에는 `libwebp_anim` 지원 `ffmpeg`가 필요합니다.

### 격리 설치, WASM 벤치마크, 헤드리스 렌더링 및 로컬 웹 실행

Node 22+ 환경에서 `npm run setup`으로 헤드리스 WebGL을 설치하고, 브라우저 정적 빌드까지 바로 검증합니다.

```
git clone https://github.com/fournarin/claymation /tmp/claymation-lab && cd /tmp/claymation-lab
npm run setup && node scripts/bench-build.mjs
node skills/claymation/scripts/render.mjs skills/claymation/assets/scenes/lily-pond.js --still 1.0 --stats
node skills/claymation/scripts/render.mjs skills/claymation/assets/scenes/bunny.js --glb --out /tmp/bunny
npm run site && python3 -m http.server 8080 -d _site
```

## 세 줄 요약

- **Claymation(`fournarin/claymation`)**은 외부 3D 모델이나 영상 AI 없이 코드만으로 점토 질감과 스톱모션 촬영감을 실시간 WebGL에 구현하는 MIT 라이선스 Three.js 키트이자 코딩 에이전트 스킬입니다. **인메모리 WebAssembly SIMD128(`f32x4`) Surface Nets 조형기(`claywasm.js` 1,893줄)**와 **`MeshPhysicalMaterial.onBeforeCompile` GLSL 패치(`claykit.js` 2,281줄)**, 그리고 **4× MSAA 매크로 틸트시프트 렌즈(`claypost.js` 177줄)**를 397 KB(gzip 117.8 KB, 코어만 71.2 KB) 안에 통합했습니다.
- 로컬 정적 서버와 Playwright Chromium WebGL2(1920×1080) 직접 실측에서 WASM SIMD128 조형기는 JS 직렬 대비 **3.3~9.0배** 빨랐고(`snail-log.js` 0.36초→0.04초), `hand: 1` 클로즈업 셰이더(`clayDabs` 보로노이 컵·95× 지문 와류·Wrap Diffuse)는 표준 셰이더 대비 **+47.6%(2.10 ms→3.10 ms)**, `clayLens`는 **+1.4~1.5 ms** 비용을 추가했습니다. 기본 12fps(`Clock`) 시간 양자화는 60Hz VSync 대비 **rAF의 79.7%를 건너뛰어 누적 드로우콜을 26,339→6,693회(3.9×), GPU 점유율을 40.5%→17.2%(2.4×)**로 낮추면서도 매 컷 `uClaySeed` 정점 Boil로 표면 픽셀의 12.12%를 미세하게 요동시킵니다.
- 랜딩 히어로, 미니 웹 게임, 코딩 에이전트 3D 루프 제작에 즉시 도입하기 좋습니다. 다만 **헤드리스 CLI는 `headless-gl` WebGL1 폴백 때문에 `three@0.162.0`에 고정**돼 있고, GLB 내보내기 시 셰이더 지문·Boil·렌즈가 빠지며, `handmade({ flats })`의 얇은 부위 절삭과 `ffmpeg` `libwebp_anim` 의존성(171/172 테스트 통과)은 실전 운용 전에 파악해 두어야 합니다.

> **주의: 격리 검증 원칙과 범위**
>
> 모든 저장소 클론(`fournarin/claymation` v1.5.0, 커밋 `e395510`), `npm run setup`(`three@0.162.0` · `gl@10.0.0-rc.1` · `pngjs`), 공식 테스트 스위트 172건 실행, 3단계 조형기 벤치마크(WASM SIMD128 대 JS JIT 병렬 대 JS 직렬), 그리고 로컬 HTTP 서버 기반 Playwright Chromium 1255 ANGLE Metal WebGL2(1920×1080) 셰이더 파라미터 행렬 캡처와 `renderer.info.autoReset=false` + GPU 동기화 텔레메트리는 Fieldbook 저장소 밖 임시 디렉터리(`/tmp/claymation-lab`, `/tmp/clay-lab`)에서 수행했습니다.

웹 3D 장면이 "컴퓨터 그래픽(CG) 티"를 벗지 못하는 이유는 해상도나 폴리곤 수가 부족해서가 아닙니다. 수학적으로 완벽한 구와 원기둥, 균일한 PBR 거칠기, 그리고 초당 60프레임으로 미끄러지듯 보간되는 연속 운동이 뇌에 곧바로 플라스틱 장난감 신호를 보내기 때문입니다. 반대로 아드만 스튜디오(Aardman)류의 클레이메이션은 정반대의 불완전함이 겹쳐 만들어집니다. 손가락으로 뭉갠 비대칭 실루엣, 지문과 손톱 자국이 찍힌 반투명 왁스 표면, 종이 배경지 위 미니어처 조명과 얕은 매크로 심도, 그리고 1초에 12번씩 손으로 다시 만져가며 찍는 불연속 시간(On Twos)입니다.

**Narinthon Yangngam**(`fournarin`)이 2026년 12월 11일 공개해 12월 28일 Hacker News 1위에 오른 **Claymation(`fournarin/claymation`)**은 이 네 가지 물리적·영화적 단서를 외부 3D 에셋이나 영상 생성 AI 없이 순수 Three.js 코드와 웹 표준 API만으로 재현한 오픈소스 프로젝트입니다. 작성 시점(2026-12-29) 기준 `v1.5.0`(커밋 `e395510`, 239커밋, MIT 라이선스, GitHub 스타 1,272개·포크 66개·오픈 이슈 18개)은 npm 패키지, 브라우저 플레이그라운드, 손그림→점토 웹 앱, Node 헤드리스 렌더러, 그리고 코딩 에이전트용 스킬(`npx skills add fournarin/claymation`)까지 하나의 일관된 코어 위에 올려놓았습니다.

이번 글에서는 Claymation의 핵심 라이브러리 7,413줄을 코드 레벨로 해부합니다. **인메모리 WebAssembly SIMD128 SDF 컴파일러(`claywasm.js`)**가 어떻게 별도 빌드 툴체인 없이 브라우저와 Node에서 Surface Nets 메시를 9배 가속하는지, **`clay()`의 `onBeforeCompile` GLSL 패치**가 표준 모드와 클로즈업 `hand: 1` 모드에서 지문·보로노이 엄지 자국·왁스 서브서피스·PCSS 그림자를 어떻게 계산하는지, 그리고 **12fps `Clock`과 정점 `boil()`**이 시각적 촉감과 GPU 점유율에 어떤 영향을 미치는지 Playwright Chromium WebGL2 직접 캡처와 프레임 시간·드로우콜·번들 크기 실측으로 검증했습니다. 마지막으로 기존 Fieldbook 그래픽스 검증 글([Three-Live](2026-12-16-three-live.html), [ThreeRT](2026-12-06-threert.html), [voxl](2026-12-06-voxl.html), [Dither](2026-12-28-dither-lang.html)) 및 Blender 클레이·스톱모션 셰이더 파이프라인과 구체적으로 비교합니다.

## 아키텍처 해부: 5단계 프로시저럴 점토·스톱모션 파이프라인

Claymation의 전체 라이브러리 코드는 `skills/claymation/assets/lib/`(10개 모듈, 6,118줄), `assets/stage/stage.js`(124줄), 그리고 Node 헤드리스 렌더러 `scripts/render.mjs`(1,171줄)를 합쳐 **총 7,413줄**입니다. 놀라운 점은 브라우저 실시간 실행(`stage.js`), 헤드리스 영상 렌더링(`render.mjs`), GLB/OBJ 내보내기(`clayexport.js`), 심지어 인터랙티브 웹 게임(`pad-hop`)과 손그림 변환 앱(`claydoodle.js`)까지 모두 단 하나의 오케스트레이터인 **`claystage.js`(118줄)**를 공유한다는 점입니다.

*[그림] Claymation v1.5.0(e395510)의 5단계 렌더링 파이프라인입니다. SDF 조형부터 4× MSAA 매크로 렌즈까지 브라우저와 Node 헤드리스 환경이 동일한 코드를 실행합니다.*

외부에서 내려받은 `.glb` 모델이나 4K 지문 텍스처 이미지가 단 하나도 없다는 사실이 전송 크기에서 곧바로 드러납니다. 로컬에서 각 모듈의 원본 및 gzip 크기를 실측한 결과는 다음과 같습니다.

| 모듈 경로 | 역할 | 줄 수 | 원본 크기 | gzip 크기 |
| --- | --- | --- | --- | --- |
| `assets/lib/claykit.js` | SDF AST, JS Surface Nets, `clay()` GLSL, `claySet`, `Clock` | 2,281줄 | 136.9 KB | 42.6 KB |
| `assets/lib/claywasm.js` | 무의존성 인메모리 WASM SIMD128(`f32x4`) 컴파일러·커널 | 1,893줄 | 94.4 KB | 19.2 KB |
| `assets/lib/claypost.js` | `clayLens`(4× MSAA 핑퐁, 17-tap 틸트시프트, FXAA, 그레인) | 177줄 | 10.7 KB | 3.5 KB |
| `assets/lib/claystage.js` + `stage.js` | 공용 스테이지 코어 · 브라우저 마운트 · 적응형 해상도 축소 | 242줄 | 14.0 KB | 5.8 KB |
| `assets/lib/claydoodle.js` + `claytext.js` | 손그림→3D 캐릭터 변환 · 점토 알파벳/SVG 로고 압출 | 1,259줄 | 104.3 KB | 36.8 KB |
| `clayexport.js` · `clayalive.js` · `claystickers.js` · `index.js` | GLB(STEP 키프레임)/OBJ 내보내기 · 대기 모션 · 스티커 | 390줄 | 37.0 KB | 13.1 KB |
| **Claymation 전체 / 코어 런타임** | 전체 11개 파일 / 씬 재생 최소 코어(`kit+wasm+post+stage`) | **6,242줄** | **397.3 KB / 256.0 KB** | **117.8 KB / 71.2 KB** |
| `three@0.162.0` (`three.module.min.js`) | Three.js 런타임 (CDN 또는 번들러 포함) | — | 663.0 KB | 168.8 KB |

README에서 "three.js 포함 약 210 KB 다운로드"라고 설명한 수치는 브로틀리(Brotli) 압축 기준이며, 본 검증의 표준 gzip 기준으로는 **최소 재생 코어(71.2 KB) + `three@0.162.0`(168.8 KB) = 약 240.0 KB**, 전체 풀 키트를 모두 포함해도 **286.6 KB**에 불과합니다. 이 용량만으로 로컬 정적 빌드(`_site/`)의 공식 내장 씬 4종과 브라우저 플레이그라운드, 손그림 앱까지 모두 실시간 WebGL2로 구동되는 모습을 직접 확인했습니다.

*[그림] 로컬 정적 서버에서 Playwright Chromium WebGL2(1920×1080)로 직접 실행·캡처한 공식 내장 씬 4종입니다. 모든 씬이 91~111 ms 안에 브라우저에서 실시간 조형됐습니다.*

*[그림] 공식 웹 인터페이스 2종 실물 캡처입니다. 좌측 playground/는 코드를 고치면 0.1초 만에 다시 빚고 ,/. 키로 프레임 단위 탐색과 GLB 다운로드를 제공하며, 우측 index.html은 2D 손그림 획을 3D SDF 캐릭터로 부풀립니다.*

## 조형 엔진 해부: SDF AST와 인메모리 WASM SIMD128 Surface Nets

점토 조형에서 가장 결정적인 시각 단서는 **"두 덩어리가 만나는 접합부가 녹아내리듯 이어지는 실루엣"**입니다. 일반 폴리곤 메시를 겹쳐 놓으면 날카로운 교차선(Z-fighting 또는 딱딱한 봉합선)이 생깁니다. Claymation은 이를 해결하기 위해 모든 형상을 부호 거리 함수(SDF, Signed Distance Function)로 선언하고, `sculpt()` 호출 시 **Surface Nets** 알고리즘으로 단일 닫힌 메시(watertight mesh)를 추출합니다.

### 1. 이중 API SDF AST와 `handmade()` 수작업 왜곡

`claykit.js`의 `sd.*`(10종 기본형: `sphere`, `ellipsoid`, `capsule`, `box`, `torus`, `cylinder`, `cone`, `drop`, 8-세그먼트 바운딩 런을 갖춘 `coil`, 아르키메데스 나선 `spiral`)와 `op.*`(12종 연산: `union`, 다항식 부드러운 합집합 `blend(k)`, 부드러운 파내기 `carve(k)`, `intersect`, `skin`, `inflate`, 이동/회전/스케일, 옷감 주름 `folds`, 표면 노이즈 `noise`, 부피 보존 `squash`)는 호출될 때 일반 JS 함수 `(x, y, z) => d`를 반환합니다. 동시에 비열거 심볼 `fn[Symbol('sdf')]`에 **정확한 경계 상자(AABB)가 전파된 AST 노드**를 몰래 부착합니다.

여기에 `piece()`가 자동으로 감싸는 `handmade(f, { lumps, dents, flats })`가 기하 단계의 수작업 불규칙성을 만듭니다. 세 가지 변형이 표면 근처(`d <= amount * 4 + 0.02`)에서만 조건부로 실행됩니다.

- **`lumps`(전체 울퉁불퉁함):** 두 옥타브의 3D 값 노이즈(`0.75 * vnoise(p*s) + 0.25 * vnoise(p*s*2.3)`)를 거리에 더해 매끈한 구를 손으로 주무른 덩어리로 바꿉니다.
- **`dents`(엄지 눌림):** 표면 근처 무작위 위치에 4차 방사형 감쇠 함수 `amount * 1.6 * (1 - q²)²`를 더해 둥글고 얕은 엄지 자국을 파냅니다.
- **`flats`(눌린 평면):** 황금각(`2.39996 rad`) 방향으로 레이마칭해 표면 접점을 찾은 뒤 부드러운 반평면(soft cut plane)으로 깎아냅니다. 단, 본 검증의 테스트 씬 작성 과정에서 **토끼 귀나 속이 빈 머그컵처럼 얇은 돌출부에 `flats: 5`를 적용하면 절단면이 귀와 컵 벽을 얇게 베어내는 부작용**을 직접 확인했습니다. `flats`는 조약돌·바위 같은 묵직한 단일 덩어리에만 제한적으로 쓰고, 다부위 캐릭터에는 기본값 `0`을 유지해야 안전합니다.

### 2. 3계층 메셔와 `claywasm.js`(1,893줄) 인메모리 바이트코드 컴파일러

JavaScript 클로저 트리를 3차원 격자 수십만 점에서 평가하면 씬 하나 조형에 수 초가 걸립니다. `claykit.js`의 `carve()`는 이를 **3계층 실행 엔진**으로 가속합니다.

1. **Tier 1 — 인메모리 WebAssembly SIMD128 (`claywasm.js`):** 외부 Emscripten이나 `.wasm` 파일 없이, 순수 JS 코드가 `FnBuilder`로 직접 WASM 바이너리 바이트코드를 조립합니다. 프로세스당 1회 컴파일되는 정적 커널 모듈이 4×4×4 거친 격자(`coarseSlab`), 활성 블록 마킹(`markActiveBlocks`), 희소 세밀 격자(`fineSlab`), Surface Nets 정점 추출 + **4-tap 사면체 기울기(tetrahedral gradient) 노멀 + 1-스텝 뉴턴 등위면 투영**(`vertsSlab`), 5-스텝 SDF 앰비언트 오클루전(`occRange`), 그리고 `Uint32` 쿼드 인덱스 방출(`emitQuads`)까지 모두 **`f32x4` 4-lane SIMD**로 실행합니다. 개별 씬의 순수 SDF AST는 **약 200~800바이트짜리 `evalSDF4` WASM 모듈로 약 0.05 ms 만에 컴파일**돼 `call_indirect`로 주입되며, Node에서 7만 셀 이상이면 `WebAssembly.Memory({ shared: true })`와 워커 풀로 멀티스레드 병렬화됩니다.
2. **Tier 2 — 단일형 JS JIT + `SharedArrayBuffer` 워커 풀:** WASM이 비활성화됐거나(`CLAY_SCULPT_WASM=0`) 미지원 환경이면 `compileSDF()`가 AST를 정확한 AABB 프루닝(`bbSkip`)이 삽입된 단일 `new Function(...)`으로 컴파일하고, 15만 셀 이상에서는 Node `worker_threads` + `Atomics.wait()`로 동기 병렬 실행합니다.
3. **Tier 3 — 직렬 JS 폴백:** `claytext.js`나 `claydoodle.js`처럼 순수 AST 밖의 외부 클로저(`ext` 노드)가 섞이거나 CSP로 동적 코드 생성이 차단되면 직렬 JS 경로로 자동 폴백합니다.

또한 Surface Nets가 추출한 각 정점에서 `occlusion()` / `occRange`가 법선 방향 5단계 거리(`h = aoReach * i / 5`, 감쇠 가중치 `w *= 0.62`)로 SDF와 바닥 평면(`floor`) 거리를 샘플링해 **접합부·겨드랑이·바닥 접촉면의 음영(AO)을 따뜻한 톤(`RGB = (a, 0.985a + 0.01(1-a), 0.97a)`)의 정점 색상으로 미리 베이크**합니다. 덕분에 실시간 화면 공간 AO(SSAO) 패스 없이도 캐릭터 발밑과 귀 접합부에 묵직한 접촉 음영이 생깁니다.

## 셰이더 해부: 지문 · 보로노이 엄지 자국 · 왁스 SSS · PCSS 그림자

형상을 점토처럼 뭉갰다면, 다음 단계는 표면의 미시적 촉감입니다. Claymation은 커스텀 `ShaderMaterial`을 처음부터 짜는 대신, Three.js의 **`MeshPhysicalMaterial`**(`roughness: 0.78 - shine * 0.3`, `metalness: 0`, `sheen: 0.35 + shine * 0.4`, `clearcoat: shine * 0.12`)을 기반으로 두고 **`onBeforeCompile`** 훅에서 7개의 셰이더 청크(`common`, `begin_vertex`, `color_fragment`, `roughnessmap_fragment`, `normal_fragment_maps`, `lights_physical_pars_fragment`, `shadowmap_pars_fragment`/`lights_fragment_begin`, `aomap_fragment`, `opaque_fragment`)를 정밀하게 패치합니다.

*[그림] 직접 작성한 멀티파트 테스트 씬(1920×1080 WebGL2)의 4단계 변환입니다. ① 기하만 부드러운 플라스틱 CG에서 ② handmade() 실루엣 왜곡, ③ 표준 clay() 셰이더, ④ hand: 1 + clayLens로 갈수록 미니어처 촬영감이 완성됩니다.*

### 1. 표준 모드(`clayHeight`) 대 클로즈업 모드(`CLAY_HAND` / `clayHandHeight`)

`clay()`는 프래그먼트 셰이더에 두 가지 질감 경로를 제공합니다. 멀리 있는 배경 소품용 **표준 모드(`hand: 0`)**와 주인공 캐릭터 근접 샷용 **클로즈업 모드(`hand: 1`, `#define CLAY_HAND`)**입니다.

- **표준 모드 `clayHeight(p)`:** 한 방향으로 흐르되 저주파 드리프트로 흔들리는 3옥타브 FBM 손자국(`smudge`), 얕은 엄지 눌림(`press`), 불규칙한 미세 흠집(`pits`), 그리고 2×2×2 최근접 격자 보로노이 셀에서 타원형으로 늘린 지문 와류(`clayPrints`, `0.5 + 0.5 * sin(whorl * 74.0)`)를 합산합니다. 특히 **`perPixel = length(fwidth(p)) * 1.8 * 74.0 / 6.2831`**를 검사해 지문 능선이 픽셀당 약 2픽셀보다 가늘어지는 원거리(`>= 0.42`)에서는 8-셀 루프 자체를 즉시 건너뛰어 **모아레(Moiré) 깜박임과 불필요한 GPU 연산을 동시에 차단**합니다.
- **클로즈업 모드 `clayHandHeight(p)`:** 평면에 격자 무늬가 드러나지 않도록 직교에 가까운 회전 행렬(`turn`)로 좌표를 비틀고, 2스케일 도메인 워프 **`clayDabs()`**를 호출합니다. `clayDabs`는 단순 보로노이 거리가 아니라 `-log(sum + 0.2) / 8.0 * 1.5`(부드러운 log-sum-exp 컵)와 그 **해석적 기울기 `claySlope`를 한 번의 2×2×2 루프에서 동시에 계산**합니다. 덕분에 `dFdx/dFdy` 차분 시 생기는 2×2 픽셀 블록 노이즈 없이 매끄러운 엄지 자국 능선이 나오며, 셀 내부에서는 17:1.6 비율로 늘린 피부 드래그 선과 `sin(whorl * 95.0)` 고밀도 지문 와류, 그리고 손가락에 묻은 다른 색 점토의 옅은 번짐(`claySmear`)까지 덧입힙니다.

```
// claykit.js — 스크린 공간 미분 기반 노멀 범프 (clayBump) & 왁스 서브서피스 근사 (opaque_fragment)
vec3 clayBump(vec3 surfPos, vec3 surfNorm, float h){
  vec3 sx = dFdx(surfPos), sy = dFdy(surfPos);
  vec3 r1 = cross(sy, surfNorm), r2 = cross(surfNorm, sx);
  float det = dot(sx, r1);
  if (abs(det) < 1e-10) return surfNorm;
  vec2 dh = vec2(dFdx(h), dFdy(h));
#ifdef CLAY_HAND
  vec3 hx = dFdx(vClayPos), hy = dFdy(vClayPos);
  dh = (vec2(dot(claySlope, hx), dot(claySlope, hy)) + vec2(dFdx(clayFine), dFdy(clayFine)))
       * min(1.0, 0.03 / (length(hx) + length(hy)));
#endif
  vec3 grad = sign(det) * (dh.x * r1 + dh.y * r2);
  return normalize(abs(det) * surfNorm - grad);
}
```

*[그림] 렌즈 블러를 끈(lens=0) 동일 87,368-삼각형 클로즈업 비교입니다. Panel C의 uClayGrip은 지문 골짜기 확산색을 최대 42% 어둡게 눌러 각인감을 키우고, Panel D의 hand: 1은 우측 볼에 95× 지문 와류와 매끄러운 컵 능선을 형성합니다(프레임 시간 2.10 ms → 3.10 ms, +47.6%).*

### 2. 매트·왁스 서브서피스 근사, 6종 조명 프리셋, PCSS 그림자와 매크로 렌즈

실제 유성 점토(Plasticine)는 왁스 성분 때문에 빛이 표면 아래로 약간 침투했다가 본색을 띠며 되나옵니다. 진정한 물리 서브서피스 산란(Random Walk SSS)은 실시간 WebGL1/2에서 너무 무겁기 때문에, Claymation은 세 가지 경량 트릭을 조합해 시각적으로 설득력 있는 왁스 질감을 만들어 냅니다.

- **Wrap Diffuse(`hand: 1`):** `lights_physical_pars_fragment`의 표준 람베르트 내적 `saturate(dot(N, L))`을 `saturate((clayNL + clayIn) / (1.0 + clayIn))`(여기서 `clayIn = 0.05 + 0.3 * diffuseColor`)로 치환해 그림자 경계가 검게 끊기지 않고 따뜻하게 감싸며 넘어가게 합니다.
- **Wax 음영 채도 증폭 + 프레넬 가장자리 산란(`opaque_fragment`):** 어두운 영역(`shade = 1 - smoothstep(0.02, 0.55, lum)`)에서 채도를 `1 + 0.3 * uClayWax * shade`배 끌어올려 점토 그림자가 탁한 회색이 아닌 깊은 원색으로 떨어지게 하고, 시선 가장자리에는 `0.10 * diffuseColor² * (1 - N·V)²`를 더해 얇은 귀 끝이 은은하게 비치는 효과를 냅니다.
- **스펙큘러 불똥 방지(`aomap_fragment`):** 곡면 실루엣에서 PBR 하이라이트가 폭주해 렌즈 블러에서 하얀 구슬처럼 튀는 현상을 막기 위해 `clayRim = smoothstep(0.0, 0.3, dot(N, V))`로 직사광 스펙큘러(`1.5`)·클리어코트(`3.0`)·쉰(`1.0`) 상한을 자릅니다.
- **PCSS 거리 비례 그림자(`clayShadow`):** `lampSize > 0`일 때 황금각 회전 행렬(`goldenRot`)과 화면 공간 기울기 보정(`dFdx/dFdy`)을 써서 **12-tap 블로커 탐색(근접 4 + 원거리 8) + 20-tap 가변 반경 PCF**를 수행합니다. 발밑 접지선은 칼처럼 선명하고 멀어질수록 소프트박스처럼 부드럽게 번집니다.

*[그림] claySet()의 내장 조명 6종 프리셋 실측 비교입니다. 48-세그먼트 곡면 종이 배경지(sweepGeometry)의 정점색 스포트라이트 감쇠(pool)와 키·반구 필·림 라이트 조합만으로 미니어처 세트 분위기가 극적으로 달라집니다.*

*[그림] 재질(shine·wax)과 매크로 렌즈(clayLens) 대조 실험입니다. 상단 우측에서 uClayWax의 음영 채도 증폭과 프레넬 광택이, 하단 우측에서 17-tap 분리 가우시안 틸트시프트와 FXAA·그레인이 만드는 미니어처 스케일 착시가 뚜렷하게 드러납니다.*

`claypost.js`(177줄)의 **`clayLens()`** 구현에는 Three.js 실무자라면 주목할 만한 최적화가 하나 숨어 있습니다. WebGL2에서 `EffectComposer`에 4× MSAA `HalfFloatType` 렌더 타깃을 넘기면 기본 동작이 `renderTarget2`까지 4× MSAA로 복제해 **모든 풀스크린 후처리 패스마다 불필요한 MSAA 리졸브(resolve) 비용**을 치르게 됩니다. `claypost.js`는 `composer.swapBuffers`와 `composer.render`를 래핑해 표준 패스 체인(`RenderPass → Tilt H → Tilt V → OutputPass → FINISH`)이 실행될 때만 깊이 버퍼 없는 비-MSAA 핑퐁 타깃(`rtPost1`, `rtPost2`)으로 우회시킵니다. `TILT` 패스는 `sigma=1.95`의 17-tap 가우시안을 사용해 블러 영역의 눈동자 하이라이트가 격자 점으로 쪼개지는 현상을 막고, `FINISH` 패스는 Timothy Lottes의 경량 FXAA(`smoothed()`)와 비네팅, 매 프레임 시드가 바뀌는(`(frame % 101) * 0.731`) 미세 필름 그레인을 얹습니다.

## 스톱모션 시간 양자화와 정점 Boil 실측: 12fps 대 24fps 대 60fps

스톱모션 감각의 절반은 시간 축에서 나옵니다. Claymation의 `Clock` 클래스는 연속적인 `requestAnimationFrame` 시간 `dt`를 그대로 쓰지 않고 `Math.floor(this.real * this.fps + 1e-6)`으로 정수 프레임 번호에 양자화합니다(`1e-6` 엡실론은 부동소수점 오차로 `13/12` 같은 경계 프레임이 반복·누락되던 초기 eval 버그를 수정한 결과입니다). 새 스톱모션 프레임이 도래한 순간에만 `update(t)`를 호출하고, `WeakRef`·`FinalizationRegistry`로 추적 중인 모든 점토 재질의 `uClaySeed`를 `frame % 997`로 갱신(`boil(f)`)하며, 그때만 `renderer.shadowMap.needsUpdate = true`를 켭니다.

```
// claykit.js — 버텍스 셰이더 스톱모션 Boil 변위 (#include <begin_vertex>)
if (uClayBoil > 0.0) {
  transformed += normal * uClayBoil * clayNoise(
    position * 9.0 + vec3(uClaySeed * 3.17, uClaySeed * 1.91, uClaySeed * 2.53)
  );
}
```

이 설계가 실제로 화면 픽셀과 GPU 부하에 어떤 숫자를 만들어 내는지 두 가지 실험으로 측정했습니다. 첫째, 완전히 정지한 클로즈업 토끼 모델에서 `frame=0, 1, 2`만 바꾼 결과, `boil=0`일 때는 프레임 간 변화 픽셀이 **0.48%**(평균 L1 0.1253)에 불과했던 반면 `boil=0.008`에서는 정점 법선 미세 요동만으로 화면 픽셀의 **12.12%**(평균 L1 1.6879)가 매 컷 살아 움직이듯 변했습니다. 둘째, `lily-pond.js`(125메시, 403,788삼각형, 1회 렌더당 그림자+렌즈 포함 216 드로우콜)를 2.5초간 8 · 12 · 24 · 60 fps로 실시간 구동해 60Hz VSync 153회 중 실제 렌더 호출과 GPU 점유율을 계측했습니다.

*[그림] 상단: 정점 boil이 만드는 프레임 간 표면 요동 차분 맵(14× 증폭). 하단: lily-pond.js 2.5초 실시간 rAF 실측에서 기본 12fps는 60fps 대비 누적 드로우콜을 3.9배, GPU 점유율을 2.4배 절감합니다.*

| 목표 FPS (`Clock`) | 실제 렌더 / rAF | rAF 스킵률 | 실효 FPS | 2.5초 누적 드로우콜 | 총 GPU 작업 시간 | GPU 점유율 |
| --- | --- | --- | --- | --- | --- | --- |
| **8 fps** (거친 수작업) | 21 / 153회 | 86.3% | 8.4 fps | 4,534회 | 253.2 ms | 10.1% |
| **12 fps (기본, On Twos)** | **31 / 153회** | **79.7%** | **12.4 fps** | **6,693회** | **430.7 ms** | **17.2%** |
| **24 fps** (부드러운 On Ones) | 61 / 152회 | 59.9% | 24.4 fps | 13,170회 | 585.5 ms | 23.4% |
| **60 fps** (연속 CG) | 122 / 153회 | 20.3% | **48.8 fps\*** | 26,339회 | 1,013.0 ms | 40.5% |

여기서 실무자가 놓치기 쉬운 흥미로운 현상이 하나 포착됐습니다. **`fps: 60`으로 설정한 경우 60Hz VSync 153회 중 122회만 그려져 실효 FPS가 48.8 fps로 떨어졌습니다.** `Clock.tick(dt)`이 `Math.floor(this.real * 60 + 1e-6)`으로 프레임 경계를 판정할 때 16.67 ms 주기의 디스플레이 VSync가 16.5 ms나 16.8 ms로 미세하게 출렁이면 같은 정수 프레임 버킷에 두 번 걸려 20.3%의 VSync를 건너뛰기 때문입니다. 즉 `Clock`은 의도대로 8~24 fps 스톱모션 리듬에 최적화돼 있으며, 60 fps 연속 애니메이션이 필요할 때는 `Clock` 대신 일반 `dt` 누적을 쓰는 편이 정확합니다.

## 성능 벤치마크 실측: WASM SIMD128 · 1080p 셰이더 비용 · 헤드리스 CLI

브라우저가 페이지 로드 직후 즉석에서 점토를 조형(sculpt)하고 렌더링하기 때문에, 초기 빌드 시간과 프레임당 셰이더 비용이 곧 체감 품질입니다. 먼저 공식 `scripts/bench-build.mjs`를 세 가지 모드(기본 WASM SIMD128, `CLAY_SCULPT_WASM=0` JS JIT 병렬, `CLAY_SCULPT_WASM=0 CLAY_SCULPT_THREADS=1` JS JIT 직렬)로 교차 실행하고, 이어서 Playwright Chromium 1255(1920×1080, `renderer.info.autoReset=false` + `gl.readPixels` 파이프라인 동기화)에서 6개 내장 씬과 5개 셰이더/후처리 조합의 중앙값 프레임 시간을 측정했습니다.

*[그림] 좌측: 순수 AST 씬에서 WASM SIMD128이 JS 직렬 대비 3.3~9.0배 빠르며, 외부 SDF(ext)를 쓰는 clay-letters·doodle은 JS 경로로 우회합니다. 우측: 1080p WebGL2 셰이더·PCSS·clayLens 단계별 비용과 총 240 KB(코어) gzip 번들 구성입니다.*

| 씬 (1920×1080 WebGL2) | WASM / JS 직렬 조형 | 메시 수 | 삼각형 수 | 정적 재렌더(ms) | 포즈+그림자(ms) | 드로우콜(재렌더 / +그림자) |
| --- | --- | --- | --- | --- | --- | --- |
| `bunny.js` | 0.01s / 0.01s | 7 | 24,642 | 6.90 ms | 7.40 ms | 9 / 15 calls |
| `clay-letters.js`\* | 0.12s / 0.10s | 23 | 92,900 | 4.30 ms | 4.10 ms | 27 / 48 calls |
| `lily-pond.js` | 0.09s / 0.30s (3.3×) | 125 | 403,788 | 5.60 ms | 5.80 ms | 108 / 216 calls |
| `lily-pond.js` (`nolens`) | 0.09s | 125 | 403,788 | 4.10 ms | 3.90 ms | 104 / 212 calls |
| `balloon-hill.js` | 0.12s / 0.55s (4.6×) | 80 | 851,208 | 6.90 ms | 7.70 ms | 84 / 147 calls |
| `breakfast.js` | 0.08s / 0.46s (5.8×) | 125 | 994,668 | 16.80 ms | 8.60 ms | 129 / 162 calls |
| `snail-log.js` | 0.04s / 0.36s (9.0×) | 104 | 1,186,688 | 12.00 ms | 11.80 ms | 90 / 170 calls |

수치에서 세 가지 핵심 통찰이 드러납니다. 첫째, **WASM SIMD128의 기하 다이제스트(SHA-256)는 JS JIT와 다릅니다.** `balloon-hill.js`에서 JS JIT 병렬과 JS JIT 직렬은 `4a7b9265c42a4b14`로 비트 단위 완전 일치했지만, WASM SIMD128은 32비트 부동소수점(`f32x4`)을 쓰므로 `eddae884172f8cf1`이 나옵니다. 시각적 차이는 없으면서도 139만 삼각형급 `snail-log.js`를 **0.04초** 만에 깎아냅니다. 둘째, `claytext.js`와 `claydoodle.js`처럼 폴리곤 부호 거리 등 외부 함수(`ext`)를 섞는 씬은 `isPureAst()` 검사에서 탈락해 WASM을 우회하므로, 큰 장면에서는 순수 `sd.*`/`op.*` 조합이 훨씬 유리합니다. 셋째, `stage.js`는 `maxPixels = 2.2e6` 상한과 함께 최근 8프레임 중 5회 이상 45 ms를 넘기면 자동으로 해상도 배율(`quality`)을 0.8배씩(최저 0.55까지) 낮추는 안전장치를 갖춰 저사양 노트북이나 모바일에서도 끊김을 방어합니다.

*[그림] 좌측: loop: false 시뮬레이션 패턴으로 규칙(logic.js)과 점토 뷰(scene.js)를 분리한 Pad Hop 웹 게임입니다. 우측: Node headless-gl CLI 실측(--stats, 515 KB STEP 키프레임 GLB 출력, 테스트 171/172 통과 및 libwebp\_anim 미지원 오류)입니다.*

공식 테스트 스위트(`npm test`, 총 172건, 107.4초) 실행에서는 **171건이 통과하고 1건(`tests/render.test.mjs:331`)이 실패**했습니다. 실패 원인은 코드 결함이 아니라 로컬 `ffmpeg` 바이너리에 `libwebp_anim` 인코더가 포함되지 않은 환경 제약이었으며, 동일 테스트에서 `mp4`와 `gif` 생성은 정상 완료됐고 CLI도 `does this ffmpeg have libwebp?`라는 진단 메시지를 정확히 출력했습니다. 또한 `render.mjs bunny.js --glb`는 0.0초 만에 카메라와 12fps `THREE.InterpolateDiscrete`(STEP) 키프레임이 담긴 **515 KB 바이너리 glTF**를 생성했습니다.

## 코딩 에이전트 스킬 설계와 공개 Eval 10건 감사

Claymation이 단순 Three.js 셰이더 데모를 넘어 큰 주목을 받은 또 다른 이유는 **`skills/claymation/SKILL.md`(155줄)와 4개 레퍼런스 문서, 그리고 실패작까지 전부 공개한 `evals/` 벤치마크**입니다. 에이전트가 코드만 쓰고 끝내면 공중에 뜬 캐릭터나 잘린 귀를 눈치채지 못하는데, Claymation은 `render.mjs`에 에이전트 전용 룩데브(look-dev) 도구를 직접 심었습니다.

- **`--serve` / `--watch --fast`:** WebGL 컨텍스트, 컴파일된 셰이더, WASM 풀, 그리고 64 MB 순수-AST LRU 캐시(`CLAY_SCULPT_CACHE=1`)를 상주시켜 코드 저장 직후 약 0.5초 만에 무압축 고속 PNG를 다시 뽑아냅니다.
- **`--sheet 6` · `--crop x,y,w,h --ss 4` · `--loopcheck` · `--stats`:** 6컷 컨택트 시트, 확대 재렌더링(단순 픽셀 확대가 아닌 네이티브 4× 슈퍼샘플링), 루프 첫·끝 프레임 점프 수치 검사, 그리고 1픽셀 미만 과잉 `detail` 메시를 지목하는 삼각형 프로파일러를 한 바이너리에 담았습니다.
- **"Fresh Eyes" 독립 리뷰 프로토콜:** `SKILL.md`는 에이전트가 의심스러운 결함(예: "파도가 굴러오는 물처럼 보이는가?")을 코드·프롬프트 없이 정지 프레임 PNG와 예/아니오 질문 1개만 새 서브에이전트에게 넘겨 검증하게 유도합니다. `evals/README.md`의 10개 프롬프트 공개 평가에서는 장면당 3~21분(3~6라운드)이 걸렸고, 초기 평가에서 드러난 `sd.cone` 캡슐 버그, `claystage.js` 부동소수점 루프 프레임 반복, `--crop` 부재 등을 v1.5.0까지 코드와 문서에 직접 반영한 진화 이력이 투명하게 남아 있습니다.

## 생태계 비교: Fieldbook 그래픽스 4종 및 Blender 클레이 파이프라인

Claymation의 위치를 정확히 가늠하려면 기존 Fieldbook에서 검증한 3D·그래픽스 도구 4종([Three-Live](2026-12-16-three-live.html), [ThreeRT](2026-12-06-threert.html), [Dither](2026-12-28-dither-lang.html), [voxl](2026-12-06-voxl.html)) 및 오프라인 클레이메이션 제작의 표준인 **Blender(Cycles / EEVEE) 클레이·스톱모션 셰이더 파이프라인**과 표현 기법·성능·재사용성 축으로 대조해야 합니다.

*[그림] Fieldbook 기존 그래픽스 검증 도구 4종 및 Blender 클레이 파이프라인과의 6축 비교입니다. Claymation은 "실시간 웹 배포(~240 KB)"와 "수작업 촉감·스톱모션" 교차점의 빈자리를 채웁니다.*

### 1. Fieldbook 기존 WebGL·Three.js·그래픽스 도구 4종과 비교

- **대 [Three-Live](2026-12-16-three-live.html)(2026-12-16 검증):** Three-Live는 에이전트가 작성한 일반 Three.js 코드를 Rust Boa CLI(~0.2초)나 웹 불투명 출처 `iframe` 샌드박스에 가둬 안전하게 실행·검증하는 **격리 런타임·린터**입니다. 반면 Claymation은 보안 격리 기능이 없는 대신, SDF Surface Nets 조형·점토 셰이더·스톱모션 `Clock`·매크로 렌즈라는 **특화된 아트 디렉션 엔진**을 제공합니다. 신뢰할 수 없는 외부 사용자의 Claymation 스크립트를 웹에서 실행해야 한다면 Three-Live의 `iframe` 격리 패턴을 결합하는 편이 안전합니다.
- **대 [ThreeRT](2026-12-06-threert.html)(2026-12-06 검증):** ThreeRT는 Rust+wgpu 기반 60fps 실시간 패스 트레이서(네이티브 29.97 MiB, 웹 WASM 2.08 MiB brotli)와 2.99 MiB 네이티브 WebGPU 런타임을 제공합니다. 실내 간접광(GI), 다중 경계 유리 굴절, 96개 광원에서는 ThreeRT가 압도적이나, **WGSL/TSL 전용이라 Three.js의 기존 GLSL `onBeforeCompile` 점토 셰이더를 그대로 실행할 수 없고**, 시간 누적 디노이저(ReSTIR/TRAA)는 Claymation처럼 매 컷 정점이 불연속으로 튀는 스톱모션 `boil`과 상극입니다. 반대로 소형 웹 히어로 배포 용량과 저사양 GPU 호환성에서는 ~240 KB WebGL 기반 Claymation이 훨씬 가볍습니다.
- **대 [Dither](2026-12-28-dither-lang.html)(2026-12-28 검증):** Dither는 11.7K줄 컴파일러와 23개 표준 라이브러리로 26~171 KB 단일 HTML과 53~217 KB 네이티브 바이너리, `embed ... as "fragment"` GLSL 셰이더를 굽는 독자 언어입니다. 2D/CV(`std/img`)·계산 기하(`std/geom`)·순수 레이마칭 SDF에서는 Dither가 극도로 가볍지만, 프래그먼트 셰이더 전용이고 PBR 조명·그림자·GLB 내보내기·npm 생태계 연동이 없으며 루트 `LICENSE` 파일도 부재합니다. Claymation은 MIT 라이선스 표준 JavaScript/Three.js 위에서 React·Vue·기존 웹 앱에 바로 임베드됩니다.
- **대 [voxl](2026-12-06-voxl.html)(2026-12-06 검증):** voxl은 GPU가 없는 브라우저나 프록시 뒤에서 원격 데스크톱(예: 서버의 Blender 뷰포트)을 60fps H.264 WebCodecs로 중계하는 접근법입니다. 클라이언트 연산이 0에 가깝지만 서버 인프라와 네트워크 대역폭이 상시 필요하며 `libx264` GPL-2.0 배포 경계가 따릅니다. Claymation은 ~240 KB 정적 파일만으로 사용자 브라우저 GPU에서 오프라인·무서버로 영구 구동됩니다.

### 2. Blender 클레이 · 스톱모션 셰이더 파이프라인과의 대조

Blender에서 프로덕션급 클레이메이션 룩을 만들 때는 보통 **Sculpt / Voxel Remesh + Subdivision + Displace 모디파이어**로 덩어리를 빚고, **Principled BSDF의 Random Walk Subsurface Scattering**에 4K 지문 노멀/러프니스 텍스처(또는 Noise+Voronoi 노드)를 연결하며, 애니메이션 F-Curve에 **`Stepped Interpolation(Step Size 2)`** 모디파이어와 프레임 드라이버 기반 4D Noise `W` 시드 변위를 겁니다.

**표현력** 면에서는 Blender Cycles가 진정한 물리 다중 산란 SSS, 실제 광학 심도(DoF), 글로벌 일루미네이션, 정교한 인체·손가락 리깅에서 단연 우위입니다. 반면 **성능과 웹 재사용성**에서는 극명한 트레이드오프가 갈립니다. Blender Cycles는 프레임당 수 초~수 분이 걸리고, 노드 트리와 프로시저럴 4D Boil은 glTF/GLB로 내보낼 때 그대로 이식되지 않아 수~수십 MB짜리 텍스처 베이크나 사전 렌더링된 영상 파일로만 웹에 올릴 수 있습니다. Claymation은 물리 SSS를 **Wrap Diffuse + 채도 증폭 + 프레넬 제곱**으로, 광학 DoF를 **17-tap 수직 틸트시프트**로, 4K 지문 텍스처를 **`fwidth()` 안티-모아레 보로노이 GLSL**로 과감히 근사함으로써 **240 KB 코드로 브라우저에서 5~12 ms 만에 살아 움직이는 인터랙티브 점토**를 얻어냈습니다. 게다가 Claymation에서 초안을 빠르게 빚고 `--glb`로 뽑아 Blender로 넘긴 뒤(lumps·dents·정점 AO·12fps STEP 키프레임 보존), Blender에서 지문 셰이더와 Cycles SSS만 얹는 하이브리드 워크플로도 가능합니다.

*[그림] 6종 도구의 설계 공간 포지셔닝과 도입 선택 가이드, 그리고 본 검증에서 확인한 4대 실전 제약입니다.*

## 실전 도입 전 짚어야 할 4가지 제약과 코드 주의점

완성도가 높은 MIT 프로젝트지만, 실제 서비스나 에이전트 파이프라인에 통합하기 전에 반드시 확인해야 할 기술적 경계 네 가지가 있습니다.

1. **헤드리스 CLI의 `three@0.162.0` 버전 고정과 `onBeforeCompile` 취약성:** `render.mjs`는 `THREE.REVISION > 162`이면 즉시 종료합니다. 브라우저 없이 Linux/macOS 서버에서 동작하는 `headless-gl` 폴백이 WebGL1에 의존하는데 Three.js r163부터 WebGL1이 제거됐기 때문입니다. 브라우저 전용 페이지에서는 r188까지 동작하도록 `claykit.js`가 `sampler2DShadow`/`shadowIntensity`/`PCFShadowMap` 분기를 챙겨 두었으나, 핵심 셰이더가 `onBeforeCompile` 문자열 치환에 의존하므로 향후 Three.js WebGPU(TSL) 전환이나 셰이더 청크 리팩터링 시 유지보수 리스크가 남습니다.
2. **GLB/OBJ 내보내기 시 셰이더 디테일 소실:** `clayexport.js`의 주석과 실제 테스트에서 확인했듯, `lumps`·`dents`·베이크 정점 AO·카메라·12fps STEP 키프레임은 GLB에 깔끔히 담기지만, **GLSL이 그리는 지문(`clayPrints`/`clayDabs`), 정점 `boil`, 왁스 Wrap Diffuse, 매크로 렌즈는 내보내지지 않습니다.** 외부 3D 툴(Blender/Unity)에서 동일 질감을 내려면 셰이더를 다시 연결해야 합니다.
3. **`handmade({ flats })` 절삭 주의 및 60fps `Clock` VSync 드리프트:** 얇은 귀·손발·속 빈 컵에 `flats > 0`을 주면 반평면 절삭이 실루엣을 갉아먹습니다. 또한 `Clock({ fps: 60 })`은 60Hz VSync와 미세하게 어긋나 실효 48.8 fps로 프레임이 드롭되므로 8~24 fps 스톱모션 대역에서 쓰는 것이 맞습니다.
4. **`ext` SDF의 WASM 우회와 `ffmpeg` 코덱 제약:** 사용자 정의 JS 거리 함수나 `claytext`/`claydoodle`처럼 순수 AST 밖 노드가 포함되면 WASM SIMD128을 타지 못하고 JS로 폴백합니다. 또한 헤드리스 CLI에서 `--webp` 애니메이션을 뽑으려면 `libwebp_anim`이 컴파일된 `ffmpeg`가 필수이며, npm 12+ 환경에서는 `gl` 네이티브 바인딩 빌드를 위해 `npm install-scripts approve gl && npm rebuild gl` 승인이 필요합니다.

## 총평: 누구에게 맞고, 어떻게 써야 하는가

**Claymation v1.5.0**은 "실시간 웹 3D에서 예술적 질감을 어떻게 엔지니어링할 것인가"에 대한 모범 답안에 가깝습니다. 무거운 텍스처나 패스 트레이싱 대신 **인메모리 WASM SIMD128 Surface Nets + 베이크 SDF AO + `fwidth()` 안티-모아레 지문 GLSL + 4× MSAA 무리졸브 핑퐁 렌즈 + 12fps 시간 양자화**라는 5단 조합으로 240 KB의 초경량 코드에서 손에 잡힐 듯한 미니어처 점토감을 뽑아냅니다.

- **즉시 도입을 추천하는 경우:** 브랜드 랜딩 페이지의 인터랙티브 3D 히어로(`mountStage({ clear: true })`), 가벼운 웹 미니 게임, 제품 소개용 2~6초 심리스 루프 영상, 그리고 코딩 에이전트로 반복 수정 가능한 촉감 3D 클립을 제작하는 팀에 권합니다.
- **다른 도구를 검토할 경우:** 정교한 인간 얼굴·손가락·장편 클레이 필름은 **Blender Cycles**가, 유리 굴절과 실시간 실내 GI가 핵심이면 **ThreeRT**가, 비신뢰 외부 Three.js 코드 격리가 최우선이면 **Three-Live(iframe)**가 적합합니다.

## 검증 환경 · 실측 요약 · 재현 명령어

|  |  |
| --- | --- |
| 검증 대상 | `fournarin/claymation` v1.5.0 (커밋 `e395510`, 239커밋, MIT, 스타 1,272 · 포크 66 · 오픈 이슈 18, 2026-12-29 기준) |
| 검증 환경 | Apple Silicon macOS · Node.js v24.16.0 · npm 11.17.0 · Three.js 0.162.0 · `gl@10.0.0-rc.1` · Playwright Chromium 1255 ANGLE Metal WebGL2 (1920×1080, `device_scale_factor=2`) |
| 코드·번들 실측 | 코어 라이브러리 7,413줄(`claykit.js` 2,281 · `claywasm.js` 1,893 · `render.mjs` 1,171 · `claydoodle.js` 785 · `claytext.js` 474 · `clayexport.js` 184 · `claypost.js` 177 · `stage.js` 124 · `claystage.js` 118). 전체 lib+stage 397.3 KB(gzip 117.8 KB), 최소 재생 코어 256.0 KB(gzip 71.2 KB) + `three@0.162.0` 663.0 KB(gzip 168.8 KB) = 약 240.0 KB gzip |
| WASM 대 JS 조형 | `snail-log` 0.04s vs 0.21s(JS 병렬)/0.36s(JS 직렬, 9.0×), `breakfast` 0.08s vs 0.30s/0.46s(5.8×), `balloon-hill` 0.12s vs 0.47s/0.55s(4.6×), `lily-pond` 0.09s vs 0.26s/0.30s(3.3×), `clay-letters`(ext 우회) 0.12s vs 0.10s, `doodle`(ext 우회) 0.15s vs 0.14s |
| WebGL2 1080p 실측 | 셰이더 변인(87k tris): `std+nolens+PCF` 2.10 ms → `hand:1+nolens+PCF` 3.10 ms(+47.6%) → `+PCSS` 3.60 ms → `+clayLens` 4.50 ms(+shadow 4.70 ms). `lily-pond` 2.5s FPS 스텝핑: 8fps 4,534 calls(10.1% GPU) · 12fps 6,693 calls(17.2%, rAF 79.7% 스킵) · 24fps 13,170 calls(23.4%) · 60fps 26,339 calls(40.5%, 실효 48.8 fps). Boil 차분: `boil=0.008` 12.12% 변화 대 `boil=0` 0.48% |
| 테스트·CLI 실측 | `npm test` 172건 중 171건 PASS · 1건 FAIL(`render.test.mjs:331` `ffmpeg` `libwebp_anim` 미내장, `mp4`/`gif` PASS). `bunny.js --glb` 515 KB(12fps STEP 키프레임) 0.0s 출력 |

```
# 1) 격리 클론 · 의존성 설치 · 테스트 실행
git clone https://github.com/fournarin/claymation /tmp/claymation-lab
cd /tmp/claymation-lab
npm run setup && npm test

# 2) WASM SIMD128 대 JS JIT 조형 벤치마크 비교
node scripts/bench-build.mjs
CLAY_SCULPT_WASM=0 node scripts/bench-build.mjs
CLAY_SCULPT_WASM=0 CLAY_SCULPT_THREADS=1 node scripts/bench-build.mjs

# 3) 헤드리스 렌더링(--stats) · GLB 내보내기 · 정적 사이트 로컬 빌드
node skills/claymation/scripts/render.mjs skills/claymation/assets/scenes/lily-pond.js --still 1.0 --stats
node skills/claymation/scripts/render.mjs skills/claymation/assets/scenes/bunny.js --glb --out /tmp/bunny
npm run site && python3 -m http.server 8080 -d _site
```
