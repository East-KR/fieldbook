---
name: 2026-12-28-dither-lang
description: "원문 글: Dither, 단일 소스로 VM·네이티브 C·웹 HTML·GPU 셰이더를 굽는 크리에이티브 코딩 언어 해부. 단일 소스로 인터프리터 VM·네이티브 C·웹 HTML·GPU 셰이더를 모두 생성하는 크리에이티브 코딩 언어 Dither의 컴파일러와 표준 라이브러리를 코드 해부와 직접 렌더링으로 검증했습니다."
metadata:
  type: "article"
  title: "Dither, 단일 소스로 VM·네이티브 C·웹 HTML·GPU 셰이더를 굽는 크리에이티브 코딩 언어 해부"
  date: "2026-12-28"
  repo: "LingDong-/dither-lang"
  tags: ["프로그래밍 언어", "GPU", "성능", "픽셀아트", "애니메이션", "FE"]
  reading_minutes: 26
  byline: "github.com/LingDong-/dither-lang dither-lang.netlify.app 읽는 데 26분 v0.0.4 (bc41eb0)"
  human_page: "../../site/2026-12-28-dither-lang.html"
---

# Dither, 단일 소스로 VM·네이티브 C·웹 HTML·GPU 셰이더를 굽는 크리에이티브 코딩 언어 해부

단일 소스로 인터프리터 VM·네이티브 C·웹 HTML·GPU 셰이더를 모두 생성하는 크리에이티브 코딩 언어 Dither의 컴파일러와 표준 라이브러리를 코드 해부와 직접 렌더링으로 검증했습니다.

## 요약

단일 소스로 인터프리터 VM·네이티브 C·웹 HTML·GPU 셰이더를 모두 생성하는 크리에이티브 코딩 언어 Dither의 컴파일러와 표준 라이브러리를 코드 해부와 직접 렌더링으로 검증했습니다.

**판정: 실험·프로토타이핑·언어 학습 추천 (상용 도입 전 라이선스 확인 필수)** 11.7K줄 코어와 23개 표준 라이브러리(2D/3D/CV/기하/오디오)만으로 53~217 KB 네이티브 바이너리, 26~171 KB 단일 HTML, `embed` GPU 셰이더를 뽑아내는 완성도가 뛰어납니다. 다만 저장소 루트에 `LICENSE` 파일이 없고 CLI 병렬 경합 SIGSEGV·웹 `mousemove` 오타가 남아 있어 상용 프로젝트보다는 개인 작품·프로토타이핑·컴파일러 학습 용도로 권합니다.

### 격리 환경 5단계 코드 해부·직접 렌더링·성능 실측 흐름

1. **컴파일러·VM 빌드**: 46K줄 저장소를 해부하고 137 KB `build/vm`과 23개 `dynamic.so`를 17초 만에 빌드했습니다.
2. **GPU 셰이더 검증**: 직접 작성한 52줄 셰이더와 `shadow`·`light2d`·`sdf`를 `embed`로 컴파일해 WebGL 구동했습니다.
3. **CPU 대 GPU 실측**: 동일 SDF 소스를 C·JS·VM(320×240)과 WebGL(640×480 58.1 FPS)로 교차 실행해 138배 격차를 확인했습니다.
4. **CV·기하·벤치마크**: 512² 망델브로트(12.2 ms), Floyd–Steinberg(7.0 ms), `imgsink` 12단계 CV, `geomsink`를 실측했습니다.
5. **6종 생태계·버그**: Processing·p5.js·Shadertoy·Hydra·nannou와 대조하고 SIGSEGV·쉼표 오타·라이선스 부재를 포착했습니다.

### 11.7K줄 컴파일러와 41개 옵코드 `.dsm` IR이 VM·네이티브 C·웹 HTML 3개 백엔드를 구동합니다

`LingDong-/dither-lang` v0.0.4(`bc41eb0`, 총 46,071줄)는 `src/parser.js`(4,327줄)에서 정적 타입 추론·제네릭 단형화·매크로 확장을 거쳐 41개 옵코드 `.dsm` IR을 만들고, `interp.c`(137 KB VM)·`to_c.js`(네이티브 C)·`to_js.js`(async `$goto` JS/HTML)로 분기합니다.

`to_js.js`가 `while(1){drw.poll()}`을 `async` 상태 머신과 `requestAnimationFrame` Promise로 자동 변환해 `setup/draw` 콜백을 없앴고, 공식 온라인 에디터에서는 라이브 캔버스(60 FPS)와 `.dsm` IR·JS 출력을 한 화면에서 볼 수 있습니다.

*[그림] Dither v0.0.4의 3단 컴파일 파이프라인과 4대 실행 타깃(VM · C · JS/HTML · GLSL) 아키텍처입니다.*

*[그림] 공식 온라인 에디터에서 60 FPS로 실행되는 constellation.dh와 실시간 .dsm IR·JS 출력 화면입니다.*

### `embed ... as "fragment"` 매크로로 동일 Dither 함수를 CPU와 GPU 셰이더에서 교차 실행합니다

`src/embed_glsl.js`(375줄)는 `@uniform`·`@varying`·`@builtin`·`@derived` 힌트를 해석하고 캡처된 헬퍼·상수·4옥타브 `GLSLIMPL_noise`를 재귀 수집해 GLSL `#version 120`을 생성합니다. 브라우저 `std/frag/static.js`는 WebGL 1 미지원 배열 리터럴을 `if`-체이닝 조회 함수로 자동 치환합니다.

직접 작성한 52줄 노이즈 와류 셰이더(60.0 FPS), `shadow.dh`(59.1 FPS), `light2d.dh`(CPU 거리장 + GPU 12-ray 광선추적)를 모두 구동했고, 동일 `sdf.dh` 소스는 GPU(640×480, 58.1 FPS = 17.2 ms)가 C `-O3` CPU(320×240, 593.4 ms)보다 픽셀 처리량 약 138배 빨랐습니다.

*[그림] Dither 함수로 작성해 embed ... as "fragment"로 컴파일·구동한 GPU 셰이더 3종 실측 캡처입니다.*

*[그림] 동일 SDF 주전자 레이마처(examples/sdf.dh)의 CPU(320×240) 대 GPU(640×480) 실물 출력과 처리량 대조입니다.*

### 23개 표준 라이브러리에 컴퓨터 비전 12종(`std/img`)과 계산 기하 10종(`std/geom`)이 기본 내장됩니다

별도 OpenCV·CGAL·npm 패키지 없이 `std/img`가 가우시안 블러·라플라시안 엣지·Otsu/적응형 이진화·세선화·Suzuki–Abe 윤곽선·연결 요소 라벨링·L2 거리 변환·보로노이를, `std/geom`이 델로네·보로노이·볼록 껍질·Catmull-Rom·OBB를 제공합니다.

직접 실행에서 512² 망델브로트(C 11.3 ms)·Floyd–Steinberg 컬러 디더링(C 7.0 ms) PNG를 `img.encode("png", pix)`로 생성했고, `imgsink.dh`(56.3 FPS)·`geomsink.dh`(60.0 FPS)·`cubes.dh`(59.5 FPS) 모두 오류 없이 렌더링됐습니다.

*[그림] std/img·std/arr·std/drw로 직접 생성한 망델브로트·Floyd–Steinberg·Bayer 순서 디더링·프랙탈 트리 4종입니다.*

*[그림] examples/imgsink.dh 실행으로 캡처한 std/img 12단계 컴퓨터 비전 파이프라인 결과입니다.*

### C `-O3`는 VM보다 최대 273배 빠르며, 외부 런타임 0개 네이티브(53~217 KB)·단일 HTML(26~171 KB)로 배포됩니다

5개 예제 실측에서 웹 컴파일(`parser.js` + `to_js.js`)은 52~178 ms에 끝났고, `otool -L` 기준 네이티브 arm64 바이너리는 53~217 KB에 Apple 시스템 프레임워크만 링크했습니다. 반면 VM은 32슬롯 해시 프레임과 `vec` 힙 할당 때문에 Mandelbrot 512²에서 C(12.2 ms) 대비 273배(3,334 ms) 느렸고, `sys.gc_off()`로 Floyd–Steinberg VM 시간을 13.1% 줄였습니다.

`to_js.js`도 `async` `$goto` 변환 때문에 CPU 집중 JS 루프는 C 대비 27~79배 느립니다. 반복은 VM·웹(및 비주얼 블록 에디터 `blocks.html`)에서, 최종 CPU 연산은 `-t c`, 웹 픽셀 연산은 `embed` GPU 셰이더로 분담하는 편이 정석입니다.

*[그림] 5개 예제 컴파일 속도·산출물 크기와 3대 워크로드(Mandelbrot·Floyd–Steinberg·SDF) 백엔드별 실행 시간 실측입니다.*

*[그림] Scratch형 블록을 정적 타입 Dither 코드로 변환·실행하는 공식 블록 에디터(blocks.html) 캡처입니다.*

### 6종 생태계 비교에서 초경량 멀티타깃·CPU/GPU 통합이 돋보이지만, 라이선스 부재와 3건 버그에 주의해야 합니다

Processing·p5.js·Shadertoy·Hydra·nannou와 비교하면 Dither는 벡터·행렬 문법, `while(1)` 간결성, CV/기하 내장, 26~217 KB 초경량 웹·네이티브 동시 배포에서 독특한 공백을 채웁니다. 단, `embed` 매크로는 `fragment`만 지원합니다.

직접 검증에서 ① 루트 `LICENSE` 파일 부재(`license: null`), ② CLI `/tmp/dither/ir.map` 전역 공유 경합 + `interp.c:1227` NULL 역참조 SIGSEGV, ③ `std/win/static.js:54` 쉼표 오타(`evtq[...],y = y`), ④ `v0.0.4` CLI `-V`가 `v0.0.1`을 출력하는 불일치를 확인했습니다.

*[그림] Dither 대 Processing · p5.js · GLSL/Shadertoy · Hydra · nannou 6종 크리에이티브 코딩 생태계 비교표입니다.*

*[그림] 6종 생태계 설계 스펙트럼, 시나리오별 선택 가이드 및 직접 확인한 4대 주의점 요약입니다.*

### 격리 환경 컴파일·실행 성능·배포 크기 핵심 실측 수치

- 273× C 대 VM: Mandelbrot 512² C `-O3`(12.2 ms) 대 VM(3,333.6 ms) 속도비 · JS 961.7 ms
- ~138× GPU 대 C CPU: 동일 SDF 소스 WebGL 640×480(58.1 FPS) 대 C CPU 320×240(593.4 ms) 처리량
- 26~171 KB 단일 HTML: `tree`(26.0 KB)~`shadow`(171.3 KB) 외부 런타임 0개 웹 배포 크기
- 53~217 KB 네이티브 bin: macOS arm64 C `-O3` 실행 파일 (Apple 시스템 프레임워크만 직결)

### Dither v0.0.4 검증 요약

**직접 확인한 핵심 강점**

- 11.7K줄 코어·41개 옵코드 IR만으로 VM(137 KB)·네이티브 C(53~217 KB)·단일 HTML(26~171 KB)·GLSL 셰이더를 모두 생성합니다.
- `embed ... as "fragment"`가 헬퍼 함수·상수·4옥타브 `GLSLIMPL_noise`를 자동 수집하고, WebGL 1 배열 리터럴을 조회 함수로 치환합니다.
- 23개 표준 라이브러리에 `std/img` 12종 CV, `std/geom` 10종 계산 기하, `std/rdr` 3D 메시·FBO, `std/snd` 오디오, `@param` GUI가 기본 내장됩니다.
- 웹 컴파일이 52~178 ms로 빠르고, `setup/draw` 없이 일반 `while(1){drw.poll()}`로 60 FPS 캔버스·WebGL·블록 에디터를 구동합니다.

**확인된 제약과 코드 버그**

- 저장소 루트에 `LICENSE` 파일이 없어(GitHub `license: null`) 상용 프로젝트·재배포 전 저자 확인이 필요합니다.
- CLI가 `/tmp/dither/ir.map`을 전역 공유하고 `src/interp.c:1227` `read_srcmap`에 NULL 검사가 없어 병렬 실행 시 SIGSEGV가 발생합니다.
- `std/win/static.js:54`에 쉼표 오타(`evtq[evtq.length-1],y = y`)가 있어 웹 `mousemove` 병합 시 `y`가 갱신되지 않습니다.
- `embed` 매크로는 `fragment`만 지원하고, `to_js.js`의 `async $goto` 변환으로 CPU 집중 JS 루프는 C `-O3` 대비 27~79배 느립니다.

### Dither v0.0.4 대 기존 크리에이티브 코딩 생태계 선택 축

**Dither v0.0.4 (단일 언어 멀티타깃 · CV/기하 내장)**

- C풍 정적 타입 추론·값 타입 벡터 스위즐링·`@*` 행렬 곱·`while(1)` 루프를 결합했습니다.
- 동일 함수로 CPU와 `embed` GPU 프래그먼트 셰이더를 공유하고 26~217 KB로 초경량 배포합니다.
- `std/img` CV 12종·`std/geom` 기하 10종을 외부 패키지 없이 기본 제공합니다.

**Processing · p5.js · Shadertoy · Hydra · nannou**

- Processing·p5.js는 방대한 커뮤니티·교육 자료·명확한 LGPL/GPL 라이선스가 강점입니다.
- Shadertoy·Hydra는 순수 GLSL 멀티패스 셰이더 아트와 즉흥 라이브 VJing에 특화됩니다.
- nannou(Rust)는 MIT/Apache 라이선스·멀티스레드 CPU·wgpu 컴퓨트 셰이더가 필요한 상용 설치에 맞습니다.

### 도입 적합성 판단

**적합한 경우**

- CPU 컴퓨터 비전(`std/img`)·계산 기하(`std/geom`)와 GPU 프래그먼트 셰이더를 한 언어로 섞어 실험할 때
- 외부 런타임 없이 수십~수백 KB 단일 HTML과 네이티브 실행 파일로 제너레이티브 아트를 배포할 때
- 11.7K줄 소형 컴파일러의 타입 추론·IR·C VM·C/JS 트랜스파일러·GLSL 매크로 설계를 학습할 때

**맞지 않는 경우**

- 명확한 OSS 라이선스와 안정된 장기 유지보수가 필수인 상용 클라이언트·프로덕션 설치 작업
- 커스텀 버텍스·컴퓨트 셰이더, 멀티스레드 CPU, 외부 npm/Cargo 생태계 연동이 핵심일 때
- 브라우저에서 GPU 셰이더 없이 대량 CPU 픽셀 연산을 60 FPS로 돌려야 할 때

### 활용 시나리오

- **동일 수학·SDF 함수를 CPU 오프라인 고해상도 PNG와 GPU 실시간 웹 셰이더 양쪽으로 뽑을 때** [직접 확인]: `examples/sdf.dh`처럼 공용 `render()`를 두고 오프라인은 `-t c` + `img.encode("png")`, 실시간 프리뷰는 `embed ... as "fragment"` + `-t html`로 컴파일합니다.
- **OpenCV나 CGAL 설치 없이 100~160줄로 영상 처리·윤곽선 벡터화·델로네/보로노이 스케치를 만들 때** [직접 확인]: `std/img`의 거리 변환·세선화·윤곽선과 `std/geom`의 델로네·보로노이·OBB를 단일 파일로 묶어 56~60 FPS 캔버스나 네이티브 앱으로 실행합니다.
- **브라우저에서 설치 없이 정적 타입 언어·IR·JS 변환 과정을 교육하거나 비주얼 블록으로 입문할 때** [직접 확인]: `dither-lang.netlify.app/editor.html`에서 `.dh`→`.dsm`→`.js`를 실시간 대조하고, `blocks.html`로 블록→타입 코드 변환을 실습합니다.
- **마이크로 제너레이티브 툴을 서드파티 의존성 0개짜리 100 KB급 macOS/Linux 네이티브 CLI로 만들 때** [아이디어]: `-t c`로 컴파일해 `std/img`·`std/geom` 기반 이미지 디더링·기하 변환 도구를 130~217 KB 단일 바이너리로 배포합니다(라이선스 확인 전제).

### 설치 전 확인 사항

- [중간] 저장소 루트에 `LICENSE` 파일이 없고 GitHub 메타데이터도 `license: null`이므로, 상용 프로젝트·재배포에 쓰기 전에 저자 권리 확인이 필요합니다.
- [낮음] CLI(`editor/cmdline/index.js`)가 `/tmp/dither/ir.map`을 전역 공유하고 `src/interp.c:1227`에 NULL 검사가 없어 병렬 실행 시 SIGSEGV가 나므로 자동화에서는 `src/parser.js`·`to_c.js`·`to_js.js`를 직접 호출합니다.
- [낮음] `std/win/static.js:54` 쉼표 오타로 웹 `mousemove` 병합 시 `y`가 갱신되지 않으며, `img.encode` 확장자는 점 없는 `"png"` + 4채널 RGBA를 써야 macOS CoreGraphics에서 안전합니다.

### 격리 빌드 및 VM · 네이티브 C · 단일 HTML 3타깃 재현

macOS에서 17초 만에 VM과 23개 표준 라이브러리를 빌드하고 세 타깃을 바로 실행합니다.

```
git clone https://github.com/LingDong-/dither-lang.git /tmp/dither-lang-study && cd /tmp/dither-lang-study
(cd std/win/platform && make glcocoa coregraphics) && (cd third_party && bash pull.sh)
make build/config.h std_all build/vm
node editor/cmdline/index.js -x examples/fact.dh
node editor/cmdline/index.js -t html -o /tmp/sdf.html examples/sdf.dh
```

## 세 줄 요약

- **Dither(`LingDong-/dither-lang`)**는 크리에이티브 코딩을 위해 설계된 정적 타입 추론 언어로, 총 11,678줄의 컴파일러·VM 코어와 23개 표준 라이브러리(23,694줄)만으로 단일 `.dh` 소스를 41개 옵코드 `.dsm` 중간 표현을 거쳐 **C 인터프리터 VM(137 KB) · 네이티브 C 바이너리(53~217 KB) · 단일 웹 HTML(26~171 KB) · GLSL GPU 프래그먼트 셰이더** 4개 타깃으로 컴파일합니다.
- 격리 빌드와 직접 실행에서 **동일 SDF 레이마처 함수를 CPU(C `-O3` 593.4 ms · JS 15,855 ms · VM 29,559 ms)와 WebGL GPU 셰이더(640×480 4배 해상도 58.1 FPS = 17.2 ms, 픽셀 처리량 C 대비 약 138배)**로 교차 실행했고, 512² 망델브로트(C 12.2 ms 대 VM 3,334 ms, 273배)·Floyd–Steinberg 디더링(C 7.0 ms, `sys.gc_off()` VM -13.1%)·12단계 컴퓨터 비전 파이프라인(`std/img`)·10종 계산 기하(`std/geom`)까지 모두 실물 렌더링으로 검증했습니다.
- 문법 간결성, `setup/draw` 콜백 제거(`while(1){drw.poll()}`), `embed ... as "fragment"` 셰이더 매크로, 외부 의존성 0개 초경량 배포는 Processing·p5.js·Shadertoy·Hydra·nannou 사이에서 독보적입니다. 다만 **저장소 루트 `LICENSE` 파일 부재(상용 사용 전 확인 필수)**, CLI `/tmp/dither/ir.map` 전역 공유와 `interp.c:1227` NULL 역참조 SIGSEGV, `std/win/static.js:54` 쉼표 오타, `to_js.js` async 상태 머신의 CPU 오버헤드는 실사용 전에 짚어야 합니다.

> **주의: 격리 검증 원칙과 범위**
>
> 모든 저장소 클론(`LingDong-/dither-lang` 커밋 `bc41eb0`, 태그 `v0.0.4`), macOS Cocoa/CoreGraphics/OpenGL 윈도 백엔드와 23개 `std/*/dynamic.so`·`build/vm` 빌드, VM/C/JS 컴파일 속도·출력 크기·실행 시간 벤치마크, 그리고 WebGL·Canvas 아트워크 10종과 공식 온라인/블록 에디터 캡처는 Fieldbook 저장소 밖 임시 디렉터리(`/tmp/dither-lang-study`, `/tmp/dither-bench`)에서 수행했습니다. Apple Silicon macOS(Apple Clang `-O3`, Node.js v24.16.0, Chromium ANGLE Metal WebGL) 단일 머신 실측 기준입니다.

크리에이티브 코딩 생태계는 오랫동안 두 가지 단절 사이에서 타협해 왔습니다. **Processing·p5.js**처럼 빠르게 스케치할 수 있는 도구는 픽셀 단위 연산이나 대규모 시뮬레이션에 부딪히면 성능 벽에 막히고, 반대로 **C++/openFrameworks·Rust/nannou**처럼 빠른 도구는 매번 긴 컴파일 시간과 번잡한 보일러플레이트, 웹 배포의 높은 장벽을 감수해야 합니다. 여기에 GPU 가속을 얹으려 하면 CPU 호스트 언어와 완전히 다른 **GLSL/WGSL 셰이더 문자열**을 따로 작성하고 유니폼·버퍼를 손수 연결해야 하는 이중 언어 고통까지 겹칩니다.

생성 예술가이자 언어 설계자인 **LingDong Huang**(`LingDong-`)이 2025년 4월부터 개발 중인 **Dither(`LingDong-/dither-lang`)**는 바로 이 세 가지 단절을 언어 차원에서 정면 돌파하려는 프로젝트입니다. 작성 시점(2026-12-28) 기준 최신 `main`(`bc41eb0`, 릴리스 `v0.0.4`, 274커밋, GitHub 스타 142개·포크 4개)은 "빠른 반복은 인터프리터 VM으로, 최종 배포는 네이티브 C나 단일 HTML로, GPU 셰이더는 별도 GLSL 없이 Dither 함수 그대로"라는 야심 찬 목표를 **단 46,071줄**짜리 컴팩트한 코드베이스에 구현했습니다.

이번 글에서는 Dither를 공식 데모 영상이나 README 수준에서 훑지 않고, 격리 환경에 저장소를 직접 클론·빌드해 **컴파일러(`src/parser.js`), 41개 옵코드 IR, C VM(`src/interp.c`), C/JS 트랜스파일러(`src/to_c.js`, `src/to_js.js`), GPU 셰이더·GUI 컴파일 타임 매크로(`src/embed_glsl.js`, `src/embed_gui.js`)**를 코드 레벨로 해부했습니다. 나아가 10종 이상의 제너레이티브 아트워크·셰이더·CV·기하 결과물을 직접 생성·캡처하고, 컴파일 속도·산출물 크기·VM/C/JS/GPU 실행 성능을 실측한 뒤 Processing·p5.js·GLSL/Shadertoy·Hydra·nannou와 구체적으로 비교합니다.

## 아키텍처 해부: 11.7K줄 코어와 41개 옵코드 `.dsm` IR

Dither 저장소 전체의 소스 코드(`.js`·`.c`·`.h`·`.m`·`.cpp`·`.dh`)를 집계하면 **총 46,071줄**입니다. 이 가운데 언어의 심장부인 `src/` 디렉터리는 불과 **11,678줄(8개 파일)**에 지나지 않으며, 나머지 절반 이상인 **23,694줄**이 23개 표준 라이브러리(`std/`)에, **7,217줄**이 온라인·블록·macOS 데스크톱·CLI 에디터(`editor/`)에 배치돼 있습니다. 컴파일러 자체를 극도로 작게 유지하고, 크리에이티브 코딩에 필요한 실질적 역량을 표준 라이브러리에 집중 투자한 구조입니다.

*[그림] Dither v0.0.4(bc41eb0)의 3단 컴파일 파이프라인과 4개 타깃(VM · C · JS/HTML · GLSL) 구조입니다. 세 실행 백엔드가 모두 동일한 .dsm 텍스트 IR을 소비합니다.*

언어 파이프라인은 교과서적이면서도 실용적인 3단계로 나뉩니다.

1. **프런트엔드 (`src/parser.js`, 4,327줄):** Node.js와 브라우저 양쪽에서 그대로 실행되도록 순수 JavaScript 단일 파일로 작성했습니다. `tokenize → parse(CST) → abstract(AST) → infertypes → compile` 5개 패스를 거쳐 `.dh` 소스를 3-주소 중간 표현(`.dsm`)과 소스맵(`ir.map`)으로 내립니다. 정적 타입 추론, 10종 수치 타입(`i8`~`f64`) 암묵적 승격, 함수 오버로딩, 컴파일 타임 제네릭 단형화(`func f[T,N](...)`), 그리고 `embed` 매크로 확장이 모두 이 파일에서 일어납니다.
2. **중간 표현 (`.dsm` IR, 41개 옵코드):** `decl`, `alloc`, `mov`, `cast`, `add/sub/mul/div/mod/pow`, `matmul`, `jmp/jeqz`, `call/rcall/ccall`, `argw/argr`, `fpak/dcap`(클로저 값 캡처), `utag`(유니온 태그 검사), `incl`, `eoir` 등 **41개 명령**과, `eoir` 뒤에 이어지는 구조체 바이트 크기·필드 오프셋 테이블로 이뤄진 읽기 쉬운 텍스트 어셈블리입니다.
3. **3개 실행 백엔드 + 23개 이중/삼중 표준 라이브러리:** `std/` 아래 23개 모듈은 각각 공용 인터페이스(`header.dh`), VM용 동적 공유 라이브러리(`dynamic.c → dynamic.so`), 네이티브 C용 정적 소스(`static.c`), 웹용 구현(`static.js`)을 한 폴더에 모아 둡니다. 덕분에 macOS에서 `./build.sh` 핵심 단계(`std/win/platform` + `third_party/pull.sh` + `make std_all build/vm`)를 돌리자 **17초 만에 137 KB `build/vm` 바이너리와 23개 `dynamic.so`(각 33~409 KB), `glcocoa.so`(54 KB), `coregraphics.so`(55 KB)**가 한 번에 빌드됐습니다.

*[그림] 공식 온라인 에디터(dither-lang.netlify.app/editor.html) 실측 캡처입니다. parser.js와 to\_js.js가 브라우저 안에서 직접 돌며 constellation.dh의 실시간 캔버스(60 FPS), .dsm IR, 생성 JS를 한 화면에 보여 줍니다.*

### 백엔드별 내부 설계가 성능을 가르는 결정적 이유

같은 `.dsm` IR을 받아 실행하는데도 세 백엔드의 내부 메모리 모델은 완전히 다릅니다. 코드를 직접 열어 보니 뒤이어 실측할 50~273배 성능 격차의 원인이 정확히 드러났습니다.

- **C 인터프리터 VM (`src/interp.c` 3,663줄 + `src/run.c` 261줄):** 실행 파일 크기가 137 KB로 극도로 가볍고 C 컴파일 대기 없이 즉시 실행되며, `--tcp 127.0.0.1:<port>` 소켓 모드로 대화형 REPL(`dither -i`)까지 지원합니다. 하지만 `interp.c`의 변수 프레임은 **32슬롯 XOR 해시 테이블(`map_t`, `src/common.h`)의 연결 리스트**로 구현돼 있어 매 연산마다 문자열 해시 조회가 일어나고, `var_new()`(2317행)에서는 작은 `vec[f32,3]`조차 **매번 힙에 `gc_alloc()`**합니다. 마크-스윕 GC는 함수 프레임 종료 시(`frame_end()`) 누적 객체 32,768개 이상이면서 2초 경과 시(`GC_THRESH_SIZE`·`GC_THRESH_TIME`) 자동 발동하며, 핫 루프용으로 `sys.gc_off()` / `sys.gc_on()` 수동 제어를 제공합니다.
- **네이티브 C 트랜스파일러 (`src/to_c.js`, 1,698줄):** `.dsm` IR을 `gcc/clang/MSVC -O3`용 독립 C 소스로 변환합니다. VM과 달리 고정 차원 `vec[T,N]`을 C 스택 값으로 배치하고, 힙 컨테이너(`list`·`arr`·`dict`·`str`·`struct`)만 침습형 이중 연결 리스트 GC(`__gc_list`)로 관리합니다. 무엇보다 `otool -L`로 직접 링크 의존성을 확인해 보니, 생성된 macOS arm64 바이너리(`tree` 97.3 KB · `shadow` 217.4 KB)는 **Apple 시스템 프레임워크(CoreGraphics·OpenGL·ImageIO·CoreAudio·Accelerate 등)만 직접 링크할 뿐 외부 런타임이나 서드파티 동적 라이브러리가 단 하나도 없었습니다.**
- **웹 JavaScript 트랜스파일러 (`src/to_js.js`, 825줄):** Dither에는 Processing/p5.js의 `setup()`·`draw()` 콜백 강제가 없습니다. 일반 명령형 프로그램처럼 `while (1) { ... drw.poll(); }`를 쓰면 됩니다. 브라우저 메인 스레드를 얼리지 않고 이 무한 루프를 실행하기 위해, `to_js.js`는 **모든 함수와 최상위 본문을 `async function` + `switch ($goto)` 상태 머신**으로 변환하고, `ccall` 명령마다 반환값이 `Promise`이면 `await`합니다(`std/win/static.js`의 `poll()`이 `requestAnimationFrame` Promise를 반환). 창의적인 코루틴 해법이지만, 일반 수치 루프까지 `async` + `$goto` + 박싱된 TypedArray로 돌아가므로 CPU 집중 JS 연산에서는 큰 오버헤드를 치릅니다.

## 언어 스펙과 벡터·행렬·픽셀 문법 해부

Dither의 문법(`SYNTAX.md`, `doc/grammar.bnf`)은 C/Go/GLSL의 장점만 크리에이티브 코딩 시나리오에 맞게 압축해 놓은 인상입니다. 세미콜론은 자동 삽입되고, 변수 선언은 `:=`로 타입을 추론하되 원할 때만 `x : f32 = 2`처럼 명시합니다. 크리에이티브 코딩에서 가장 빈번한 기하·색상 연산을 줄이기 위해 언어 코어에 직접 박아 둔 문법 장치가 특히 돋보입니다.

```
// 1) 1D/2D 벡터·행렬 리터럴, 아다마르 곱(*) vs 행렬 곱(@*), GLSL풍 스위즐링
a := {1.0, 2.0; 3.0, 4.0}     // vec[f32, 2, 2] (행 구분은 ';')
b := {5.0; 6.0}               // vec[f32, 2, 1] 열 벡터
c := a @* b                   // 행렬 곱 → {17.0, 39.0}
v := {3.0, 4.0, 0.0}          // 불변 값 타입 vec[f32, 3]
u := v.yxz                    // .xyzw / .rgba 스위즐링 → {4.0, 3.0, 0.0}

// 2) 최솟값/최댓값 갱신 연산자(<?= / >?=), 언패킹(...), 구조 분해 대입
M.tmin <?= M.head             // M.tmin = MIN(M.tmin, M.head)
M.tmax >?= M.head             // M.tmax = MAX(M.tmax, M.head)
({H, W, chan}) := pixels.shape()
drw.line(...dots[i].xy, ...dots[j].xy)

// 3) 컴파일 타임 @param GUI 자동 생성 매크로 (src/embed_gui.js)
@param[1, 10]   n   := 4      // → gui.slider("n", 4, 1, 10)
@param[0, 1]    inv := 0      // → gui.toggle("inv", 0) 자동 인식
@param          lbl := "hi"   // → gui.field("lbl", "hi") 자동 인식
embed global as "gui/layout"
```

직접 코드를 작성하고 컴파일해 보면서 문서만 읽어서는 지나치기 쉬운 흥미로운 타입 규칙 두 가지를 확인했습니다. 첫째, `rot2(a) @* uv`처럼 `vec[f32,2,2]` 행렬과 1D 벡터 `vec[f32,2]`를 행렬 곱하면 결과 타입이 1D `vec[f32,2]`가 아니라 **2D 열 행렬 `vec[f32,2,1]`**로 추론됩니다. 그래서 바로 `.mag()`를 부르면 1D 벡터 전용 제네릭 `vec.mag[N](v:vec[f32,N])`과 매칭되지 않아 타입 오류가 나며, `(rot2(a) @* uv).xy`처럼 스위즐링으로 1D 벡터를 꺼내야 합니다. 둘째, `@param[0, 1]`처럼 정수 범위가 `0, 1`인 변수는 `src/embed_gui.js`가 슬라이더 대신 자동으로 `gui.toggle()`로 치환하고, `str` 변수는 `gui.field()`로 치환하는 세심한 규칙이 IR 출력에서 그대로 확인됐습니다.

*실행 결과*

```
$ node editor/cmdline/index.js -x -c 'include "std/io"; include "std/vec"; a := {1.0,2.0; 3.0,4.0}; b := {5.0; 6.0}; c := a @* b; v := {3.0, 4.0, 0.0}; io.println("matmul=%{c} mag=%{v.mag()} swiz=%{v.yxz}")'
matmul={17.000000,39.000000} mag=5.000000 swiz={4.000000,3.000000,0.000000}

$ grep -E "slider|toggle|field" /tmp/dither-bench/test_gui.dsm
        call    __r_11  __func_ovld_slider_UTZQSM_func[tup[str,i32,i32,i32],void]
        call    __r_12  __func_ovld_slider_UTZQSM_func[tup[str,f32,f32,f32],void]
        call    __r_13  __func_ovld_toggle_KHHYXV_func[tup[str,i32],void]
        call    __r_14  __func_ovld_field_ZPHBHV_func[tup[str,str],void]
```

## CPU·GPU 단일 소스 해부: `embed ... as "fragment"`

Dither가 내세우는 가장 독창적인 기능은 **"CPU와 GPU, 웹과 네이티브를 한 번만 작성한다"**는 약속입니다. 임의의 루프를 자동 병렬화하는 마법이 아니라, **`src/embed_glsl.js`(375줄)**라는 컴파일 타임 AST 매크로가 이 역할을 깔끔하게 해냅니다.

*[그림] src/embed\_glsl.js(375줄)와 std/frag/static.js가 협력해 Dither 함수를 데스크톱 OpenGL과 브라우저 WebGL 1 양쪽에서 실행하는 컴파일 흐름입니다.*

`embed f as "fragment"`를 만나면 컴파일러는 일반 실행 코드를 만드는 대신, 타입 추론이 끝난 함수 `f`의 AST를 `embed_glsl_frag.exec()`에 넘깁니다. 매크로는 함수 `f`가 스코프에서 캡처한 헬퍼 함수(`searchfunc`)와 전역 상수·배열(`searchvar`)을 재귀적으로 끌어모은 뒤, `@uniform`·`@varying`·`@builtin`(`frag_coord` → `gl_FragCoord`)·`@derived`(`d_position_dx` → `dFdx(v_position)`) 힌트를 GLSL 선언으로 변환합니다. `vec.mag`는 `length`, `vec.dir`는 `normalize`, `@*`는 `*`, `**`는 `pow`, `tex.sample`은 `texture2D`로 1:1 매핑되고, 심지어 `rand.noise()`를 쓰면 4옥타브 Perlin풍 GLSL 함수(`GLSLIMPL_noise`)를 셰이더 맨 위에 온디맨드로 삽입합니다. 음수 알파(`gl_FragColor.a < 0.0`)는 자동으로 `discard;`로 처리됩니다.

더 영리한 설계는 데스크톱 OpenGL(`#version 120`)과 브라우저 WebGL 1(GLSL ES 1.00) 사이의 호환성 처리입니다. WebGL 1은 `float a[64] = float[64](...)` 같은 배열 리터럴이나 비상수 인덱싱을 허용하지 않습니다. 그래서 `embed_glsl.js`는 배열 리터럴과 첨자 접근 주위에 `/*ARRAY_LITERAL_BEGIN*/.../*ARRAY_LITERAL_END*/` 주석 마커를 심어 두고, 브라우저 런타임(`std/frag/static.js:66~73`)이 셰이더 컴파일 직전에 이를 `float a(int idx){ if (idx == 0) return ...; }` 조회 함수로 정규식 치환합니다. 다만 `embed_glsl.js`의 내보내기 목록은 현재 `{fragment: embed_glsl_frag}` 하나뿐이므로, **커스텀 버텍스 셰이더나 컴퓨트 셰이더는 지원하지 않고** `std/frag`·`std/rdr`에 내장된 고정 버텍스 셰이더를 공유합니다.

### 직접 작성·실행한 GPU 셰이더 3종 갤러리

실제로 `embed ... as "fragment"`가 얼마나 매끄럽게 동작하는지 검증하기 위해, 공식 3D 섀도맵(`examples/shadow.dh`)과 2D 글로벌 일루미네이션(`examples/light2d.dh`)에 더해 **직접 작성한 52줄짜리 Dither 셰이더(`custom_fieldbook.dh`)**까지 모두 웹 HTML로 컴파일하고 Chromium(Apple Metal ANGLE WebGL)에서 실측 렌더링했습니다.

*[그림] 모두 Dither 코드만으로 작성해 embed ... as "fragment"로 컴파일·구동한 GPU 셰이더 3종 실측 캡처입니다. custom\_fieldbook.dh에서는 GLSLIMPL\_noise 자동 주입과 60.0 FPS 무오류 구동을 확인했습니다.*

특히 세 번째 `examples/light2d.dh`(106줄)는 Dither의 진가를 가장 극명하게 보여 주는 작품입니다. 매 프레임 `std/drw`로 2D 도형을 오프스크린 버퍼에 그린 뒤, `pg.read_pixels()`로 픽셀을 읽어 CPU의 `std/img`로 이진화·침식·**L2 유클리드 거리 변환(`img.dist_transform`)**을 계산하고, 이 거리장 텍스처를 GPU `frag.Texture`에 올려 12방향 2D 레이마칭 글로벌 일루미네이션 셰이더를 돌립니다. 웹 JS 백엔드에서 매 프레임 CPU 거리 변환을 수행해 9.2 FPS에 머물렀지만(C 네이티브에서는 훨씬 빠름), **2D 드로잉 + CPU 컴퓨터 비전 + GPU 셰이더를 외부 라이브러리 0개·단일 언어 106줄로 결합**했다는 사실 자체가 기존 생태계에서 보기 드문 경험입니다.

### 동일 SDF 레이마처(`examples/sdf.dh`) CPU 대 GPU 실측

단일 소스 이중 타깃의 극단적인 증거가 `examples/sdf.dh`(214줄)입니다. 타원체·토러스·원기둥·원뿔을 `op_smooth_union`으로 결합해 주전자 형상을 정의한 `scene()`·`cast_ray()`·`calc_normal()`·`render()` 함수가 맨 위에 놓이고, 아래쪽에서는 `USE_CPU`와 `USE_GPU` 플래그 하나만 바꿔 똑같은 `render(ro, rd)`를 CPU 픽셀 루프 또는 GPU 프래그먼트 셰이더로 실행합니다.

*[그림] 동일한 Dither SDF 레이마처 코드를 CPU(std/img PNG 출력, 320×240)와 GPU(embed ... as "fragment", 640×480 4배 해상도)로 각각 실행해 얻은 실물 출력과 처리량 대조입니다.*

실측 결과는 압도적입니다. 320×240(76,800픽셀) 1프레임을 CPU로 렌더링하는 데 **Dither VM은 29,559.3 ms(약 30초)**, **Node.js v24 JS 백엔드는 15,855.4 ms(약 16초)**, **`gcc -O3` 네이티브 C는 593.4 ms(1.7 FPS)**가 걸렸습니다. 반면 똑같은 `render()` 함수를 `embed ... as "fragment"`로 감싸 4배 더 큰 **640×480(307,200픽셀)**으로 돌린 WebGL GPU 셰이더는 **58.1 FPS(프레임당 17.2 ms)**를 유지했습니다. 픽셀 처리량으로 환산하면 GPU(17.85 Mpx/s)가 C `-O3` 단일 스레드(0.129 Mpx/s)보다 **약 138배**, VM(0.0026 Mpx/s)보다 **약 6,870배** 빠릅니다.

## 픽셀 지향 표준 라이브러리 23종 실전 검증

Dither가 단순 토이 언어가 아닌 결정적 이유는 23개 표준 라이브러리(`std/`, 23,694줄)의 폭과 깊이입니다. `drw`(2D)·`rdr`(3D 메시·인스턴싱)·`frag`(셰이더·FBO)·`snd`(CoreAudio/DirectSound/miniaudio/WebAudio)·`vin`(AVFoundation/DirectShow 웹캠)·`gui`(네이티브 Cocoa/Win32/X11/HTML 위젯)·`font`(Hershey 벡터 + TTF 윤곽선)·`exch`(JSON)·`req`(HTTP)·`regx`까지 갖췄을 뿐 아니라, 특히 **`std/img`(컴퓨터 비전)**와 **`std/geom`(계산 기하)**이 언어 기본 패키지로 들어 있습니다.

*[그림] std/arr·std/img·std/drw만으로 직접 생성한 4종 결과물입니다. 망델브로트와 Floyd–Steinberg는 Dither 네이티브 바이너리가 img.encode("png", pix)로 디스크에 직접 기록한 원본 PNG입니다.*

직접 실행 중 `std/img`의 `impl_io_coregraphics.c`에서 실무적으로 꼭 알아야 할 세부 규칙도 발견했습니다. `img.encode(ext, pix)`의 첫 번째 인자는 `".png"`가 아니라 점 없는 **`"png"`**를 넘겨야 하며(점을 붙이면 `uti_for_extension()`이 `NULL`을 반환해 macOS CoreGraphics `CFRelease(NULL)`에서 SIGTRAP 발생), CoreGraphics 백엔드는 3채널 RGB 대신 1채널 그레이스케일 또는 **4채널 RGBA(`arr[u8,3]`, 마지막 차원 4)**로 맞춰야 안정적으로 인코딩됩니다.

### `std/img` 12단계 컴퓨터 비전 & `std/geom` 계산 기하 실물 렌더

`examples/imgsink.dh`(161줄)와 `examples/geomsink.dh`(5.1 KB), `examples/cubes.dh`(3.8 KB)를 웹 타깃으로 컴파일해 브라우저에서 직접 돌려 보았습니다. OpenCV나 CGAL 같은 무거운 외부 라이브러리 설치 없이 단 한 줄의 `include "std/img"`·`include "std/geom"`만으로 12단계 영상 처리와 10종 계산 기하 알고리즘이 즉시 60 FPS 가까이 돌아가는 모습은 인상적입니다.

*[그림] examples/imgsink.dh(161줄, JS 117.0 KB, 56.3 FPS) 직접 실행 캡처입니다. 가우시안 분리 합성곱, Otsu·적응형 이진화, 세선화, Suzuki–Abe 윤곽선 벡터화, 연결 요소 라벨링, L2 거리 변환·보로노이가 모두 std/img 내장 함수입니다.*

*[그림] std/geom 계산 기하 쇼케이스(geomsink.dh, 60.0 FPS)와 std/rdr 3D 메시 렌더링(cubes.dh, 59.5 FPS) 실측 캡처입니다.*

## 실측 벤치마크: 컴파일 속도 · 산출물 크기 · VM 대 JS 대 C 대 GPU

공식 예제 5종(`helloworld.dh`, `tree.dh`, `fsdither.dh`, `sdf.dh`, `shadow.dh`)의 단계별 컴파일 시간·산출물 크기와, 3대 연산 워크로드(Mandelbrot 512², Floyd–Steinberg 256², SDF 320×240)의 백엔드별 실행 시간을 단독 실행으로 측정했습니다.

*[그림] 격리 환경에서 실측한 5개 예제 컴파일 속도·출력 크기 표와 3대 워크로드 백엔드별 실행 시간(3~5회 중앙값)입니다.*

| 워크로드 | C (`-O3`) | JS (Node v24) | Dither VM | GPU WebGL | 핵심 비율 |
| --- | --- | --- | --- | --- | --- |
| **Mandelbrot 512×512** (64 iter, 순수 연산) | **12.2 ms** | 961.7 ms | 3,333.6 ms | — | C가 VM 대비 **273.4×**, JS 대비 **78.9×** 빠름 |
| **Floyd–Steinberg 256×256** (`gc_off`) | **7.0 ms** | (브라우저 전용 `img`) | 607.2 ms | — | C가 VM 대비 **86.5×** 빠름 |
| **Floyd–Steinberg 256×256** (`gc_on` 기본) | 7.2 ms | (브라우저 전용 `img`) | 699.1 ms | — | `sys.gc_off()`로 VM 시간 **-13.1%** 단축 |
| **SDF 3D 주전자** (CPU 320×240 / GPU 640×480) | 593.4 ms | 15,855.4 ms | 29,559.3 ms | **17.2 ms** (58.1 FPS) | GPU가 C CPU 대비 픽셀 처리량 **~138×** |

수치가 들려주는 실전 전략은 명확합니다.

1. **반복 스케치는 VM·웹 에디터(52~178 ms 컴파일), 최종 CPU 연산은 무조건 `-t c`:** `parser.js`(28~149 ms)와 `to_js.js`(24~29 ms)는 눈 깜짝할 사이에 끝나므로 2D 벡터 드로잉이나 프로토타이핑 반복에 쾌적합니다. 반면 픽셀 루프가 들어가는 순간 VM은 C `-O3`보다 **50~273배**, JS 백엔드조차 **27~79배** 느려집니다. C `-O3` 컴파일(`gcc` 105~945 ms) 한 번만 거치면 512² 망델브로트가 3.3초에서 12 ms로, 256² Floyd–Steinberg가 699 ms에서 7 ms로 줄어듭니다.
2. **배포 크기는 크리에이티브 코딩 생태계 최경량급:** 31줄짜리 `tree.dh`(449 B)는 외부 런타임 없는 **26.0 KB 단일 HTML**과 **97.3 KB macOS 네이티브 바이너리**로 떨어지고, 3D 듀얼 패스 섀도맵(`shadow.dh`, 139줄)조차 **171.3 KB 단일 HTML**과 **217.4 KB 네이티브 바이너리**에 전부 담깁니다. p5.js가 라이브러리 본체만 약 1 MB이고 Processing이 JVM 수십~백 MB를 동봉하는 것과 극명하게 대비됩니다.
3. **비주얼 블록 에디터까지 동일 파이프라인으로 통합:** `editor/blocks/make_site.js`(1,599줄)로 빌드된 `blocks.html`을 직접 캡처해 확인해 보니, Scratch형 블록을 조립하면 우측 하단에 타입 어노테이션이 붙은 정식 Dither 소스 코드가 실시간 생성되고 우측 상단 캔버스에서 곧바로 실행됐습니다.

*[그림] 공식 비주얼 블록 에디터(dither-lang.netlify.app/blocks.html) 캡처입니다. 블록 조립 결과를 Dither 텍스트 코드로 즉시 내보내고 parser.js → to\_js.js로 실시간 실행합니다.*

## 기존 크리에이티브 코딩 생태계 6종 정밀 비교

Dither의 위치를 객관적으로 가늠하기 위해 **Processing 4(Java)**, **p5.js(JavaScript)**, **GLSL/Shadertoy**, **Hydra(라이브 비디오 신스)**, 그리고 네이티브 고성능 진영의 **nannou(Rust)**까지 6개 생태계를 7개 축으로 대조했습니다.

*[그림] 크리에이티브 코딩 생태계 6종의 핵심 설계·성능·배포·성숙도 비교표입니다.*

- **문법 간결성과 벡터 연산:** Processing과 p5.js는 `PVector`/`p5.Vector` 객체 메서드를 써야 해 `a.copy().mult(2).add(b)`처럼 장황해지고 스위즐링이 없습니다. Dither는 GLSL의 `vec` 산술·`.xy/.rgb` 스위즐링·`@*` 행렬 곱을 일반 프로그래밍 언어에 그대로 녹이면서 `:=` 타입 추론과 `while(1){drw.poll()}` 구조로 보일러플레이트를 크게 줄였습니다. 프랙탈 트리 애니메이션이 단 31줄(449 B)입니다.
- **CPU/GPU 이중 타깃:** GLSL/Shadertoy는 GPU 픽셀 연산의 절대 강자지만 CPU 자료구조·파일 I/O·계산 기하가 없고, Processing과 nannou는 CPU와 셰이더 언어가 완전히 분리됩니다. p5.js v2가 최근 `p5.strands`로 JS→GLSL 단일 언어 셰이더를 실험 도입했지만, Dither는 **CPU 네이티브 C 바이너리(`-O3`) + 웹 HTML + GLSL 프래그먼트 셰이더**를 하나의 정적 타입 언어로 관통한다는 점에서 결이 다릅니다.
- **성능과 배포:** 순수 CPU 최고 성능과 멀티스레드·WebGPU 컴퓨트 셰이더가 필요하면 nannou(Rust)가 앞서고, 즉흥 라이브 코딩·VJing은 Hydra가 압도적으로 빠릅니다. 그러나 **"수십~수백 KB짜리 단일 HTML과 서드파티 의존성 0개 네이티브 실행 파일을 동시에 뽑아내는 편의성"**에서는 Dither가 6종 가운데 가장 독보적입니다.
- **Fieldbook 선행 그래픽스 글과의 연결:** 브라우저 Three.js 코드를 AI 에이전트가 핫 리로드로 편집하는 [Three-Live](2026-12-16-three-live.html)나, Three.js·ModernGL·Blender 코드로 3D 영상을 렌더링하는 [NVlabs Nanolize](2026-12-27-nanolize.html)가 기존 대형 그래픽스 런타임 위의 에이전트 워크플로에 집중한다면, Dither는 반대로 **언어와 런타임 자체를 11.7K줄로 재설계해 크리에이티브 코드의 표현 밀도와 멀티타깃 배포를 극대화**한 접근입니다.

*[그림] 6종 크리에이티브 코딩 도구의 설계 스펙트럼, 시나리오별 선택 분기, 그리고 직접 확인한 Dither v0.0.4 주의점 4건입니다.*

## 코드 해부·직접 실행에서 잡아낸 5가지 주의점과 버그

README 상단에도 "현재 활발히 개발 중(🚧)"이라고 밝혀 두었듯, 실제 소스를 뜯어보고 격리 환경에서 돌려 본 결과 도입 전 반드시 알아야 할 실질적 결함과 제약 5건이 포착됐습니다.

1. **저장소 루트 `LICENSE` 파일 부재 (GitHub API `license: null`):** `LingDong-/dither-lang` 저장소에는 `LICENSE` 파일이나 명시적 오픈소스 라이선스 선언이 없습니다(`third_party/pull.sh`가 내려받는 `stb`·`miniaudio`·`mingw` 헤더만 각자 라이선스를 따름). 개인 실험·학습에는 문제없지만, 상용 작품·사내 툴·재배포 파이프라인에 넣으려면 저자 확인이 먼저입니다.
2. **CLI 전역 임시 경로 경합 + `src/interp.c:1227` NULL 역참조 SIGSEGV:** `editor/cmdline/index.js`는 실행할 때마다 PID 격리 없이 고정 경로 `/tmp/dither/out.dsm`·`/tmp/dither/ir.map`에 쓰고 전체 `std/`를 매번 `/tmp/dither/std`로 복사합니다. 두 개의 `dither` 명령을 동시에 실행해 `ir.map`이 덮어써지자, `src/interp.c:1227`의 `read_srcmap()`이 `node == NULL` 검사를 생략한 채 `((instr_t*)(node->data))->loc = ll;`를 역참조해 **AddressSanitizer가 확인한 즉시 SIGSEGV**로 죽었습니다. CI나 병렬 배치에서는 `cmdline` 대신 `node src/parser.js`·`to_c.js`·`to_js.js`를 고유 출력 경로로 직접 호출해야 안전합니다.
3. **웹 `mousemove` 이벤트 병합의 쉼표 오타 (`std/win/static.js:54`):** 웹 백엔드의 마우스 이동 병합 로직에 `evtq[evtq.length-1].x = x; evtq[evtq.length-1],y = y;`라는 점(`.`)→쉼표(`,`) 오타가 들어 있습니다. 연속 `mousemove`가 들어오면 `y` 좌표가 갱신되지 않고 전역 변수 `y`가 암묵적으로 오염됩니다.
4. **`embed` 매크로 범위 제한과 사소한 CLI·포맷 불일치:** `embed_glsl.js`는 현재 `fragment` 셰이더만 지원하며(버텍스·컴퓨트 셰이더 불가), 컴파일마다 생성 GLSL을 `console.log(ret)`로 표준 출력에 찍습니다. 또한 `v0.0.4` 태그에서도 `editor/cmdline/index.js`의 `-V`는 `v0.0.1`을 출력하고, 부동소수 문자열화는 VM/C(`4.000000`)와 JS(`4`) 사이에 소수점 자리 차이가 있습니다.
5. **JS 백엔드의 CPU 집중 연산 한계:** `to_js.js`가 모든 함수를 `async` + `$goto` 상태 머신으로 컴파일하므로, 브라우저에서 대량 픽셀을 CPU 루프로 돌리면(`light2d.dh` 9.2 FPS, `sdf` CPU 15.8초) 급격히 느려집니다. 웹 타깃에서는 무거운 픽셀 계산을 반드시 `embed ... as "fragment"` GPU 셰이더로 옮기거나 네이티브 `-t c`로 빌드해야 합니다.

## 종합 판단: 누가 Dither를 써 볼 만한가

Dither v0.0.4는 아직 1인 개발 초기 언어의 거친 모서리(라이선스 미지정, CLI 임시 경로 경합, JS `mousemove` 오타, 제한된 커뮤니티)를 그대로 안고 있습니다. 따라서 당장 프로덕션 클라이언트 프로젝트나 대규모 팀 표준으로 Processing·p5.js·nannou를 대체할 단계는 아닙니다.

그럼에도 불구하고 **크리에이티브 코딩 언어 설계의 모범적인 실험**으로서 직접 만져 볼 가치는 매우 큽니다. 특히 **① CPU 컴퓨터 비전(`std/img`)·계산 기하(`std/geom`)와 GPU 프래그먼트 셰이더(`embed`)를 한 언어·수십 줄 코드로 섞어 프로토타이핑하려는 제너레이티브 아티스트**, **② 50~200 KB짜리 초경량 단일 HTML 또는 외부 런타임 없는 네이티브 실행 파일로 인터랙티브 작품·시뮬레이션을 배포하고 싶은 개발자**, **③ 단 11.7K줄로 정적 타입 추론·단형화·3-주소 IR·C VM·C/JS 트랜스파일러·GLSL AST 매크로를 모두 구현한 소형 언어 아키텍처를 공부하려는 컴파일러 관심자**에게 Dither는 더없이 흥미로운 놀이터이자 레퍼런스입니다.

## 부록: 격리 빌드 환경, 실측 수치 원표 및 재현 명령

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (Apple Silicon), Apple Clang (`gcc -O3`), Node.js v24.16.0, Chromium 1255 (ANGLE Metal WebGL), 격리 디렉터리(`/tmp/dither-lang-study`, `/tmp/dither-bench`) |
| 대상 저장소·커밋 | `LingDong-/dither-lang` `v0.0.4` / `main` `bc41eb0` (2026-11-01, 274커밋, GitHub API 기준 스타 142 · 포크 4 · 오픈 이슈 4 · `license: null`) |
| 코드베이스 규모 | 총 46,071줄 — `src/` 11,678줄(`parser.js` 4,327 · `interp.c` 3,663 · `to_c.js` 1,698 · `to_js.js` 825 · `common.h` 386 · `embed_glsl.js` 375 · `run.c` 261 · `embed_gui.js` 143), `std/` 23개 모듈 23,694줄, `editor/` 7,217줄 |
| 빌드·바이너리 실측 | `glcocoa.so`(54 KB) + `coregraphics.so`(55 KB) + `third_party/pull.sh` + 23개 `std/*/dynamic.so`(33~409 KB) + `build/vm`(137 KB) 전체 빌드 17초 exit 0. `otool -L` 기준 생성 네이티브 바이너리(`tree` 97.3 KB · `shadow` 217.4 KB) 외부 라이브러리 0개 |
| 컴파일·크기 실측 | `helloworld`(46 B → IR 366 B 28.4 ms · JS 6.8 KB 23.7 ms · bin 53.0 KB gcc 104.8 ms), `tree`(449 B → IR 9.8 KB 71.3 ms · JS 26.0 KB 25.3 ms · bin 97.3 KB gcc 200.7 ms), `fsdither`(1.2 KB → bin 157.2 KB), `sdf`(4.5 KB → GLSL 3.7 KB · JS 94.6 KB · bin 142.8 KB), `shadow`(3.2 KB → JS 171.3 KB · bin 217.4 KB) |
| 실행 성능 실측 | Mandelbrot 512²(64 iter): C `-O3` 12.2 ms(PNG 11.3 ms) · JS Node v24 961.7 ms(78.9×) · VM 3,333.6 ms(273.4×). Floyd–Steinberg 256²: C 7.0 ms(`gc_off`)/7.2 ms(`gc_on`) · VM 607.2 ms(`gc_off`)/699.1 ms(`gc_on`, -13.1%). SDF 3D: CPU 320×240 C 593.4 ms · JS 15,855.4 ms · VM 29,559.3 ms vs GPU WebGL 640×480 58.1 FPS(17.2 ms, 픽셀 처리량 C 대비 ~138×) |
| 직접 렌더링·버그 검증 | WebGL/Canvas 10종 실측(`custom_fieldbook` 60.0 FPS · `sdf_gpu` 58.1 FPS · `shadow` 59.1 FPS · `light2d` 9.2 FPS · `imgsink` 56.3 FPS · `geomsink` 60.0 FPS · `tree` 60.0 FPS · `odither` 24.4 FPS · `boids` 60.0 FPS · `cubes` 59.5 FPS), 공식 `editor.html`·`blocks.html` 캡처, `embed_gui` IR 검증, `interp.c:1227` ASan SIGSEGV 및 `std/win/static.js:54` 쉼표 오타 확인 |

```
# 1) 격리 클론 및 macOS VM + 23개 표준 라이브러리 빌드
git clone https://github.com/LingDong-/dither-lang.git /tmp/dither-lang-study
cd /tmp/dither-lang-study
(cd std/win/platform && make glcocoa coregraphics)
(cd third_party && bash pull.sh)
make build/config.h std_all build/vm

# 2) 단일 소스를 VM / 네이티브 C / 웹 HTML로 컴파일·실행
node editor/cmdline/index.js -x examples/fact.dh
node editor/cmdline/index.js -xvt c examples/fact.dh
node editor/cmdline/index.js -t html -o /tmp/tree.html examples/tree.dh

# 3) 병렬 안전 직접 파이프라인 (parser.js → to_c.js / to_js.js)
node src/parser.js examples/sdf.dh -o /tmp/sdf.dsm
node src/to_js.js /tmp/sdf.dsm -o /tmp/sdf.js
node src/to_c.js /tmp/sdf.dsm -o /tmp/sdf.c
```
