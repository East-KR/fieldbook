---
name: dither-lang
description: 단일 정적 타입 추론 소스로 41개 옵코드 .dsm IR을 거쳐 C 인터프리터 VM(137 KB), 네이티브 C 바이너리(53~217 KB), 단일 웹 HTML(26~171 KB), GLSL GPU 프래그먼트 셰이더(embed ... as "fragment")를 모두 생성하는 크리에이티브 코딩 언어(LingDong-/dither-lang v0.0.4, bc41eb0). Processing·p5.js·Shadertoy·Hydra·nannou 비교, 내장 컴퓨터 비전(std/img)·계산 기하(std/geom) 실측, 라이선스 미지정 및 CLI SIGSEGV·JS 오타 주의점이 필요할 때 읽는다.
aliases: ["Dither", "dither-lang", "LingDong-/dither-lang", "dither", "embed_glsl", "embed_gui"]
metadata:
  type: tool
  repo: LingDong-/dither-lang
  homepage: https://dither-lang.netlify.app/
  license: none-specified
  tags: [프로그래밍 언어, GPU, 성능, 픽셀아트, 애니메이션, FE]
  status: tried
  last_verified: 2026-12-28
  sources: [2026-12-28-dither-lang]
  goals: [ui-design, dev-workflow]
  use_when: "CPU 컴퓨터 비전(std/img)·계산 기하(std/geom)와 GPU 프래그먼트 셰이더(embed)를 한 언어로 섞어 프로토타이핑하거나, 외부 런타임 없이 26~217 KB 단일 HTML·네이티브 실행 파일로 제너레이티브 아트를 배포하거나, 11.7K줄 소형 멀티타깃 컴파일러·VM·GLSL 매크로 구조를 학습할 때."
  avoid_when: "명확한 오픈소스 라이선스가 필수인 상용 클라이언트·프로덕션 배포, 커스텀 버텍스·컴퓨트 셰이더나 멀티스레드 CPU 연산이 필요할 때, 또는 브라우저에서 GPU 셰이더 없이 대량 CPU 픽셀 연산을 60 FPS로 돌려야 할 때."
  install_risk: low
  cost: "macOS arm64 격리 빌드 17초(build/vm 137 KB + 23개 dynamic.so 33~409 KB) · 웹 컴파일 52~178 ms(HTML 26~171 KB) · C -O3 네이티브 바이너리 53~217 KB · Mandelbrot 512² C 12.2 ms / JS 961.7 ms / VM 3,333.6 ms · SDF WebGL 640×480 58.1 FPS 대 C CPU 320×240 593.4 ms"
  evidence: one-run
---

## Current picture

- `LingDong-/dither-lang` v0.0.4(커밋 `bc41eb0`, 274커밋, 스타 142, 포크 4, 오픈 이슈 4, **루트 `LICENSE` 파일 부재 / GitHub `license: null`**)는 총 46,071줄(`src/` 11,678줄 + `std/` 23모듈 23,694줄 + `editor/` 7,217줄) 규모의 크리에이티브 코딩 전용 정적 타입 추론 언어다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- `src/parser.js`(4,327줄)가 정적 타입 추론·제네릭 단형화·`embed_glsl.js`(375줄)·`embed_gui.js`(143줄) 컴파일 타임 매크로를 처리해 41개 옵코드 `.dsm` IR을 만들고, `interp.c`(137 KB C VM)·`to_c.js`(네이티브 C `-O3`)·`to_js.js`(async `$goto` JS/HTML) 3개 백엔드로 분기한다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- Apple Silicon macOS 격리 실측: 17초 만에 VM과 23개 `dynamic.so`를 빌드했고, 생성 네이티브 바이너리(`tree` 97.3 KB·`shadow` 217.4 KB)는 `otool -L` 기준 Apple 시스템 프레임워크만 링크했다(외부 런타임 0). 동일 `examples/sdf.dh` 소스는 CPU 320×240에서 C `-O3` 593.4 ms·JS Node v24 15,855.4 ms·VM 29,559.3 ms, WebGL GPU 640×480(4배 해상도)에서 58.1 FPS(17.2 ms, C 대비 픽셀 처리량 ~138배)를 기록했다. Mandelbrot 512²는 C 12.2 ms 대 JS 961.7 ms(78.9×) 대 VM 3,333.6 ms(273.4×), Floyd–Steinberg 256²는 C 7.0 ms 대 VM `gc_off` 607.2 ms / `gc_on` 699.1 ms(-13.1%)였다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- 직접 작성한 52줄 노이즈 와류 셰이더(`custom_fieldbook.dh`, 60.0 FPS, `GLSLIMPL_noise` 자동 주입 확인) 포함 10종 WebGL/Canvas 아트워크와 공식 온라인·블록 에디터를 모두 실측 렌더링했다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- 주의: 루트 `LICENSE` 부재([[cautions-medium-3]] 587번), CLI `/tmp/dither/ir.map` 전역 공유 경합 + `src/interp.c:1227` NULL 역참조 ASan SIGSEGV, `std/win/static.js:54` 쉼표 오타(`evtq[evtq.length-1],y = y`), `embed` 매크로 fragment 전용 제한을 확인했다([[cautions-low-3]] 588·589번). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) CPU 컴퓨터 비전(`std/img`)·계산 기하(`std/geom`)와 GPU 프래그먼트 셰이더(`embed`)를 단일 언어로 섞어 프로토타이핑하거나, 26~217 KB 초경량 단일 HTML·네이티브 바이너리 배포와 11.7K줄 소형 멀티타깃 컴파일러 구조를 탐구하려는 개인 창작자·개발자에게 추천한다(1회 실측). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- (판정) 상용 클라이언트·프로덕션 설치 작업은 루트 `LICENSE` 파일 부재와 초기 버그(CLI 경합 SIGSEGV, 웹 `mousemove` 오타)가 해소될 때까지 보류하고 Processing·p5.js·nannou(Rust)를 우선 검토한다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- (판정) install_risk low: C/JS 로컬 빌드만으로 격리 구동되며 텔레메트리나 외부 API 키가 없다. 다만 저장소에 `LICENSE`가 없고 `third_party/pull.sh`가 외부 GitHub 원본 헤더 6종을 내려받는다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## What it is

- **언어 스펙:** C풍 정적 타입 추론(`:=`), 10종 수치(`i8`~`f64`), 값 타입 `vec[T,N]`·행렬 리터럴(`{a,b; c,d}`)·스위즐링(`.xy/.rgb`)·행렬 곱(`@*`)·최소/최대 갱신(`<?=`/`>?=`)·제네릭 단형화·유니온(`is`)·`while(1){drw.poll()}` 명령형 루프. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- **컴파일 타임 매크로:** `embed_glsl.js`(375줄)가 `embed f as "fragment"`에서 헬퍼·상수·4옥타브 `GLSLIMPL_noise`를 재귀 수집해 GLSL `#version 120`을 만들고 `std/frag/static.js`가 WebGL 1 배열 리터럴을 조회 함수로 치환. `embed_gui.js`(143줄)는 `@param`을 `slider`/`toggle`/`field`로 자동 확장. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- **표준 라이브러리 23모듈:** `drw`(2D), `rdr`(3D 메시·인스턴싱), `frag`(FBO·셰이더), `img`(가우시안·라플라시안·Otsu·적응형 이진화·세선화·Suzuki–Abe 윤곽선·거리 변환·보로노이), `geom`(델로네·보로노이·볼록 껍질·OBB·Catmull-Rom), `snd`(오디오), `vin`(웹캠), `gui`, `font`, `exch`(JSON), `req`, `regx` 등. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## How to run

- 격리 빌드(macOS): `git clone https://github.com/LingDong-/dither-lang.git /tmp/dither-lang-study && cd /tmp/dither-lang-study && (cd std/win/platform && make glcocoa coregraphics) && (cd third_party && bash pull.sh) && make build/config.h std_all build/vm` [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- 단일 실행: `node editor/cmdline/index.js -x examples/fact.dh` (VM), `-xvt c` (네이티브 C), `-t html -o /tmp/out.html` (단일 웹 HTML). 병렬 배치 시에는 `node src/parser.js` → `to_c.js` / `to_js.js`를 고유 출력 경로로 직접 호출한다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## Observed results

- 빌드·크기(1회, Apple Silicon macOS): `build/vm` 137 KB + 23개 `dynamic.so`(33~409 KB) 17초 빌드. 5개 예제 컴파일: `parser.js` 28.4~148.5 ms, `to_js.js` 23.7~29.1 ms, `gcc -O3` 104.8~944.7 ms; 산출물 크기 단일 HTML 6.8~171.3 KB, 네이티브 arm64 바이너리 53.0~217.4 KB(`otool -L` 외부 의존성 0). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- 실행 성능(3~5회 중앙값): Mandelbrot 512² C `-O3` 12.2 ms(PNG 11.3 ms) / JS Node v24 961.7 ms(78.9×) / VM 3,333.6 ms(273.4×); Floyd–Steinberg 256² C 7.0 ms / VM `gc_off` 607.2 ms vs `gc_on` 699.1 ms(-13.1%); SDF 3D CPU 320×240 C 593.4 ms / JS 15,855.4 ms / VM 29,559.3 ms vs GPU WebGL 640×480 58.1 FPS(17.2 ms, 픽셀 처리량 C 대비 ~138×). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- WebGL·Canvas 직접 렌더(1회): `custom_fieldbook.dh` 60.0 FPS, `sdf_gpu` 58.1 FPS, `shadow` 59.1 FPS, `light2d` 9.2 FPS, `imgsink` 56.3 FPS, `geomsink` 60.0 FPS, `tree` 60.0 FPS, `odither` 24.4 FPS, `boids` 60.0 FPS, `cubes` 59.5 FPS, 온라인 에디터(`constellation.dh` 60 FPS)·블록 에디터 캡처 완료. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## Limits and gotchas

- 저장소 루트에 `LICENSE` 파일이 없고 GitHub API에서도 `license: null`이다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- `editor/cmdline/index.js`가 `/tmp/dither/ir.map`을 전역 공유하고 `src/interp.c:1227` `read_srcmap`에 `node == NULL` 검사가 없어 병렬 실행 시 즉시 SIGSEGV가 발생한다([[cautions-low-3]] 588번). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- `std/win/static.js:54` 쉼표 오타(`evtq[evtq.length-1],y = y`)로 웹 `mousemove` 병합 시 `y`가 갱신되지 않는다. `img.encode`는 macOS CoreGraphics에서 점 없는 `"png"`와 4채널 RGBA를 써야 하며, `embed_glsl.js`는 `fragment`만 지원한다([[cautions-low-3]] 589번). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- `to_js.js`의 `async` + `switch($goto)` 변환 때문에 CPU 집중 JS 루프는 C `-O3` 대비 27~79배 느리며, `v0.0.4` CLI `-V`가 `v0.0.1`을 출력한다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## Security and privacy

- 컴파일러·VM·트랜스파일러 모두 로컬 오프라인으로 동작하며 텔레메트리나 외부 API 키 요구가 없다. 단, `third_party/pull.sh`가 빌드 시 GitHub 원시 URL에서 `stb`/`miniaudio`/`mingw` 헤더 6종을 내려받는다. [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## Use cases

- 동일 SDF·수학 함수를 CPU 오프라인 PNG(`-t c` + `img.encode`)와 GPU 실시간 웹 셰이더(`embed` + `-t html`)로 교차 출력(직접 실행). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- OpenCV·CGAL 없이 `std/img` 12종 CV·`std/geom` 10종 계산 기하로 제너레이티브 아트워크 프로토타이핑(직접 실행). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]
- 온라인 에디터(`.dh`→`.dsm`→`.js` 실시간 대조)와 블록 에디터(`blocks.html`)를 활용한 컴파일러·크리에이티브 코딩 교육(직접 실행). [source: 2026-12-28-dither-lang | as-of: 2026-12-28]

## Related

- [[three-live]] — 기존 Three.js 런타임 위 AI 에이전트 핫 리로드 워크플로 대 Dither의 언어·런타임 자체 경량 설계 대조.
- [[nanolize]] — 코드 기반 3D 영상 렌더링 스킬·하네스 대 Dither의 크리에이티브 코딩 언어 접근 비교.
- [[pixelcore]] — 픽셀·스프라이트 편집 도구 축과의 연관 참고.
- [[demolab]] — 본 분석에 적용한 1차 소스 해부·직접 렌더링·무키 2배율 시각 QA 방법론.
