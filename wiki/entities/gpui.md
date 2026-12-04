---
name: gpui
description: GPUI. Zed 편집기의 Rust UI 프레임워크(GPU 가속, Tailwind식 스타일 API). 그 위의 컴포넌트 라이브러리 GPUI Kit과 커뮤니티 포크 GPUI-CE가 공통으로 기대는 뿌리이고, 세 갈래(업스트림 스냅샷 gpui-pre, GPUI Fast, GPUI-CE)의 차이, 요소 모델, 웹(WASM) 플랫폼의 구조를 볼 때 읽는다. 실행하지 않고 문서·코드로만 정리한 노드다.
aliases: ["GPUI", "gpui", "Zed GPUI", "zed-industries/zed crates/gpui", "gpui-pre", "gpui-fast", "GPUI Fast", "gpui_web", "gpui_platform", "지피유아이", "Rust UI 프레임워크", "Tailwind식 Rust UI"]
metadata:
  type: tool
  repo: zed-industries/zed
  homepage: none
  license: Apache-2.0
  tags: [FE, Rust, 데스크톱, WebAssembly, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-gpui]
  goals: []
  use_when: "(문서 기준) Rust로 GPU 가속 데스크톱 UI를 짜려는 팀이 GPUI Kit·GPUI-CE의 뿌리와 세 갈래(gpui-pre 스냅샷, GPUI Fast, GPUI-CE)의 차이, 요소 모델을 먼저 이해하려 할 때."
  avoid_when: "(문서 기준) 웹이 주 무대인 제품이나 레거시 웹 화면 이관(웹 빌드가 `<canvas>` 한 장이라 DOM이 없음), 버전마다 깨지는 변경을 감당하기 어려운 팀(1.0 전). 완성된 컴포넌트가 필요하면 gpui-kit."
  install_risk: low
  cost: "미측정(실행 안 함)."
  evidence: docs-only
---

## Current picture

- Zed 편집기의 Rust UI 프레임워크다. 업스트림 README는 스스로를 "hybrid immediate and retained mode, GPU accelerated, UI framework for Rust"라고 소개하고, 뷰가 요소 트리를 만들고 "tailwind-style API"로 배치·스타일을 정한다고 적는다. 1.0 전이라 버전마다 깨지는 변경이 잦다고 경고한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 실행하지 않았다(reference-only). 원문은 [[gpui-kit]]과 [[gpui-ce]]를 읽으며 업스트림 Zed main(9393b68)의 `crates/gpui/src/styled.rs`, `elements/div.rs`, `crates/gpui_web/src` 목록을 GitHub API로 받아 비교했다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 세 갈래가 있다: Zed 커밋을 스냅샷으로 게시한 `gpui-pre`(0.3.15, GPUI Kit이 `=`로 고정), Longbridge의 GPUI Fast(`gpui-fast` 0.1.20, 문서상 "retained rendering and layout engine"), 커뮤니티 포크 GPUI-CE(`gpui-ce` 0.3.0). 상태 스타일 메서드 이름이 갈라지기 시작했다(업스트림 `hover` 대 GPUI-CE `hover_style`). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 핵심 수치: Zed 레포 ★ 96,112, crates.io `gpui` 0.2.2, 라이선스 Apache-2.0(2026-12-01). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- FE 눈으로 본 요점: CSS 선택자·캐스케이드·반응형 접두사가 없고, 웹 빌드는 `<canvas>` 한 장에 그려 DOM이 없다. 레거시 웹 화면 이관 대상 스택으로는 맞지 않는다는 것이 원문의 판단이다(아이디어 수준). [source: 2026-12-01-gpui | as-of: 2026-12-01]

다른 섹션: Verdict, Crates, Element model, Web platform, Branches, Related.

## Verdict

- (판정) 13개 목표 중 맞는 것이 없어 goals를 비웠다. Rust 데스크톱 UI 프레임워크이고, [[gpui-kit]](컴포넌트·테마)과 [[gpui-ce]](프레임워크 포크) 가운데 어느 쪽으로 갈지 정하기 전에 보는 지도 역할이다(문서 기준). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) FE 눈으로는 Tailwind식 메서드 이름이 익숙하지만 CSS 선택자·캐스케이드·반응형 접두사가 없고, 웹 빌드는 캔버스 한 장이라 headless 브라우저의 DOM 요약이 안을 보지 못한다. 그래서 레거시 웹 화면 이관 대상 스택으로는 맞지 않는다는 것이 원문 판단이다([[legacy-modernization]]). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) 갈래가 갈라지는 중이라 코드가 그대로 옮겨지지 않는다: 업스트림 `hover` 대 GPUI-CE `hover_style`, GPUI Kit은 `gpui-pre` `=0.3.15`로 고정하고 두 파생은 서로 참조하지 않는다. 업스트림 웹 플랫폼에는 한글 음절을 로컬 글꼴로 대신 그리는 `CanvasFontFallback`이 있고 GPUI-CE에는 아직 없다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) install_risk low(근거 약함): cautions 항목 없음. 노드에 Security 사실도 없어, crates.io·Zed 모노레포의 크레이트를 의존성으로 쓰는 것이라 프로젝트 안에서 끝난다고 봤다(추정). macOS 텍스트 렌더링에는 `gpui_platform`의 `font-kit` 기능이 필요하다(README). 비용은 재지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Crates

- Zed 모노레포 `crates/gpui*`에 있다. main 9393b68 기준 `gpui`, `gpui_apple`, `gpui_ios`, `gpui_linux`, `gpui_macos`, `gpui_macros`, `gpui_platform`, `gpui_shared_string`, `gpui_tokio`, `gpui_util`, `gpui_web`, `gpui_wgpu`, `gpui_windows`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림 README에 따르면 macOS 텍스트 렌더링에는 `gpui_platform`의 `font-kit` 기능이 필요하고, 없으면 글자가 그려지지 않는 자리 표시 텍스트 시스템으로 떨어진다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Element model

- GPUI Kit 문서 기준: `Entity<T>`가 상태, `T: Render`이면 뷰, 상태를 바꾼 뒤 `cx.notify()`로 다시 그리고, 재사용 컴포넌트는 `RenderOnce`. 스타일은 `StyleRefinement`를 채우고 레이아웃은 Taffy, 페인트는 GPUI가 한다. React 대응표는 원문과 [[gpui-kit]]에 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 반응형은 접두사 대신 `render`에서 `window.viewport_size()`를 읽어 나누거나, 받은 크기로 내용을 고르는 `container_query(|size, window, cx| …)` 요소를 쓴다. 이 요소는 업스트림 `crates/gpui/src/elements/`와 GPUI-CE 코드에 있고 GPUI Kit 문서에는 언급이 없다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Web platform

- 문서 기준 `gpui_web`은 문서가 소유한 캔버스 하나, 최상위 창 하나, WebGPU 우선·WebGL2 자동 대체, 숨은 HTML input으로 키보드·IME를 받는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림 `gpui_web/src`에는 `canvas_fallback.rs`(`CanvasFontFallback`: 이모지·CJK·현대 한글 음절을 브라우저 로컬 글꼴로 대신 그리기)가 있고, GPUI-CE 쪽에는 아직 없다. 문서는 글자 단위 대체라 간격과 모양이 달라질 수 있다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (아이디어) DOM이 없어 headless 브라우저의 DOM 요약으로 화면을 비교하는 방식([[legacy-modernization]])이 안을 보지 못한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Branches

- [[gpui-kit]]: 업스트림 스냅샷 `gpui-pre` `=0.3.15`(기본) 또는 `gpui-fast` 기능으로 GPUI Fast를 고른다. 문서에 따르면 `gpui-pre`는 다른 렌더링 구현이 아니라 재현 가능한 게시용 스냅샷이다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- [[gpui-ce]]: GPUI 자리를 대신하는 포크. 패키지 이름은 `gpui-ce`, 라이브러리 이름은 `gpui`라 코드에서는 `use gpui::*`이고, 업스트림에 없는 스타일 API(backdrop blur, 선언형 전환, 부드러운 모서리 등)를 더했다. 업스트림 동기화는 `just sync-upstream`(마지막 2026-09-03). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 두 파생은 서로 참조하지 않는다(양쪽 레포 grep 0건). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Related

- [[gpui-kit]] — GPUI 위 컴포넌트 라이브러리(75개 이상, JSON 테마).
- [[gpui-ce]] — 커뮤니티 포크.
- [[design-systems]] — Base UI·shadcn식 층 구분을 Rust 데스크톱에 옮긴 GPUI Kit 테마.
- [[legacy-modernization]] — 캔버스 한 장이라 DOM 비교가 안 보인다는 판단.
