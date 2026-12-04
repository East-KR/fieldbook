---
name: gpui-ce
description: GPUI-CE(GPUI Community Edition, `gpui-ce/gpui-ce`, crate `gpui-ce`). Zed의 Rust UI 프레임워크 GPUI를 커뮤니티가 갈라 Tailwind식 스타일 API에 선언형 전환(transitions·spring), backdrop blur, 부드러운 모서리, ring, RTL, 인라인 레이아웃, 실험적 핫 패칭을 더한 포크. 업스트림과 무엇이 다른지, 깨지는 변경, 웹(WASM) 예제의 멀티스레드 헤더 요구, 업스트림 동기화·AI 정책을 볼 때 읽는다. 실행하지 않고 문서·코드로만 정리했다.
aliases: ["gpui-ce", "GPUI-CE", "GPUI Community Edition", "gpui community edition", "gpui-ce/gpui-ce", "gpui_ce", "gpui_ce_web", "gpui_ce_platform", "gpui_ce_elements", "GPUI 커뮤니티 에디션"]
metadata:
  type: tool
  repo: gpui-ce/gpui-ce
  homepage: https://gpui-ce.github.io/
  license: Apache-2.0
  tags: [FE, Rust, 데스크톱, 디자인 시스템, WebAssembly, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-gpui]
  goals: []
  use_when: "(문서 기준) Rust 데스크톱 앱에서 backdrop blur·부드러운 모서리·선언형 전환(spring 포함) 같은 자체 디자인 언어를 프레임워크 수준에서 직접 쥐고 컴포넌트는 손수 만들 팀. `render`만 고치며 화면을 다듬는 실험적 핫 패칭도 있다."
  avoid_when: "(문서 기준) 완성된 컴포넌트가 필요할 때(gpui-kit), 웹이 주 무대인 제품, 0.3.0 같은 깨지는 변경(Parley 교체, `hover`→`hover_style`)을 감당하기 어렵거나 업스트림·GPUI Kit 코드를 그대로 옮기려 할 때."
  install_risk: low
  cost: "미측정(실행 안 함). 얕은 클론 25MB, `Cargo.lock` 패키지 805개, 최소 Rust 1.95."
  evidence: docs-only
---

## Current picture

- [[gpui]] 프레임워크 자체의 커뮤니티 포크다. README: "mostly API compatible with upstream, but that is changing!". 컴포넌트 라이브러리가 아니라 GPUI 자리를 대신한다(React로 치면 React와 CSS 엔진 쪽). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 직접 실행하지 않았다(status reference-only). 첫 Rust 빌드가 무겁고(`Cargo.lock` 패키지 805개) 예제가 네이티브 창을 연다. 사실은 README, `CHANGELOG.md`, `crates/gpui/examples/learn/`, `crates/gpui_web`, 업스트림 Zed 파일과의 `grep` 비교에서 왔다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림에 없는 스타일 API가 핵심이다: `.backdrop_blur(px(12.0))`, `.blur(…)`, `.rounded_smoothing(0.8)`, `.transitions(|t| t.bg(millis(200)))`, `.hover_style(…)`, `rtl()`, `inline_flex()`, `disabled_style()`, `border_dashed_length(…)`. Zed main(9393b68)의 `styled.rs`·`elements/div.rs`에서는 이 함수 정의를 찾지 못했다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 핵심 수치: ★ 1,721, 포크 178, crates.io `gpui-ce` 0.3.0(2026-10-20), main의 크레이트 버전 0.4.0, 최소 Rust 1.95, `learn/` 예제 17개. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 가장 중요한 주의점: 0.3.0에서 깨지는 변경이 많았다(텍스트 시스템 Parley로 교체, `AppContext` 분리, `hover()`→`hover_style()` 등 사용 중단). 컴포넌트는 `EditableText`, `BaseSwitch` 정도라 거의 직접 만들어야 한다. [[gpui-kit]]과 서로 참조하지 않는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 주의점은 [[cautions-low]] 256번(전역 `cargo install dioxus-cli`, `trunk serve`가 브라우저 창을 엶, 문서로만). [source: 2026-12-01-gpui | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run (docs, not run), Changes vs upstream, Styling examples, WebAssembly, Hot patching, Upstream sync and AI policy, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 13개 목표 중 딱 맞는 것이 없어 goals를 비웠다. 애니메이션·시각 효과 API가 늘었지만 UI 디자인 품질을 높이는 도구가 아니라 GPUI 자리를 대신하는 프레임워크 포크다. Rust 데스크톱 UI를 디자인 언어부터 직접 만들 때 본다(문서 기준). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) 업스트림에 없는 스타일 API가 고를 이유다: `backdrop_blur`, `rounded_smoothing`, `transitions`(시간 기반과 `spring`을 속성별로), `rtl()`, `inline_flex()` 등 함수 10개 중 9개가 Zed main에서 0건이었다(함수 이름 grep). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) 대가는 직접 만들 몫이다: 컴포넌트는 `EditableText`, `BaseSwitch` 정도이고 문서 사이트는 두 장이라 `learn/` 예제 17개를 읽으며 시작해야 한다. 업스트림 동기화는 2026-09-03이 마지막이고, 웹 예제는 멀티스레드라 COOP/COEP 헤더를 붙일 서버가 필요하며, 한글 글꼴은 직접 넣어야 할 것이다(추정). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) install_risk low: 라이브러리 자체는 `Cargo.toml` 의존성이다. 핫 패칭을 쓰려면 문서대로 전역 `cargo install dioxus-cli --version 0.7.10 --locked`를 사람이 직접 하고, `hello_web`은 `trunk serve` 때 브라우저 창을 연다([[cautions-low]] 256번). 낮추는 법: `CARGO_HOME`을 작업 폴더로 돌린다. `sync-upstream`의 `claude -p` 호출은 유지 보수자용이다. 모두 문서로만 확인했다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) 비교: [[gpui-kit]]은 같은 일을 라이브러리 층(`gpui-base` 모션 API)으로 풀고 컴포넌트·테마를 갖췄다. 완성된 컴포넌트가 필요하면 그쪽이다. 비용은 재지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## What it is

- GitHub `gpui-ce/gpui-ce`, 스타 1,721, 포크 178, 레포 생성 2025-12-12, 마지막 push 2026-11-28, Apache-2.0(GitHub API, `LICENSE.md`). 클론 HEAD 50ac6f6(depth 1, 25MB). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 패키지 이름은 `gpui-ce`, 라이브러리 이름은 `gpui`(`[lib] name = "gpui"`)라 코드에서는 `use gpui::*`. 플랫폼은 `gpui_ce_platform`(crates.io 0.3.0), 웹은 `gpui_ce_web` 0.3.0. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 워크스페이스 멤버 25개. 업스트림에 없는 디렉터리: `gpui_render`, `gpui_elements`(`gpui_ce_elements`: `EditableText`, 스위치), `gpui_ce_parley`, `gpui_ce_fonts`(IBM Plex, Lilex, Noto Sans 등), `gpui_media`(macOS CoreMedia, Zed에서 벤더링), `gpui_path` 등. 업스트림의 `gpui_ios`는 없다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- README FAQ: 목표는 "the go-to Rust GUI library for applications of any size", 다른 포크와 달리 특정 앱이 아니라 넓은 범위의 앱과 안정성을 지향한다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서 사이트 원본 `docs/pages/`는 `index.typ`("Hello World!")와 `hot-patching.typ` 두 장뿐(Typst). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## How to run (docs, not run)

- `SETUP.md`: Rust 1.95 이상, `rustup component add rustfmt clippy`, macOS는 Xcode + `xcode-select --install`, Linux는 X11/Wayland 개발 패키지. 데스크톱 예제는 그래픽 세션이 필요하다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 예제는 `crates/gpui/examples/learn/`(actions_and_keybinds, animation, async_tasks, blur, corner_smoothing, creating_components, custom_drawing, haptic_feedback, interactive_elements, keyring, layout, motion_showcase, style_transitions, styling, text, transitions, uniform_list). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 앱 진입은 `gpui_platform::application().run(|cx: &mut App| { cx.open_window(WindowOptions::new()…, |_, cx| cx.new(…)) })`. `WindowOptions`는 0.3.0부터 빌더다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Changes vs upstream

- 0.3.0(2026-10-20) 추가: 선언형 스타일 전환(`InteractiveElement::transitions`, `Animated`, `Easing`, `spring`), Tailwind식 `ring`·`inset_ring`, 테두리·그림자 그라디언트, 점선 테두리 길이·간격, 양방향 텍스트(`rtl()`, `ltr()`, `unicode_bidi`), 인라인 레이아웃(`inline()`, `inline_flex()`, `vertical_align`), `disabled()`·`disabled_style()`, `aria_disabled`·`aria_modal`·`aria_live`·`aria_hidden`, 코너 스무딩, 커스텀 셰이더 Surface API, WGSL 통합 셰이더와 opt-in macOS WGPU 렌더러, 핫 리로딩(`hot-patching`), 가변 글꼴 폭. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 0.3.0 깨지는 변경: `AppContext` 하위 트레이트 분리, `DefiniteLength::Fraction`→`Relative`, 일부 색 타입 `Hsla`→`Background`, `AssetRegistry` API, 텍스트 시스템을 Parley(`linebender/parley`)로 교체, `Window::activate_window()`→`activate()`, `WindowOptions::window_background` 제거. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 사용 중단: `hover()`→`hover_style()`, `active()`→`active_style()`, `focus()`→`focus_style()`, `focus_visible()`→`focus_visible_style()` 등 상태 스타일 메서드에 `_style` 접미사. `quad()`·`fill()`·`outline()`→`PaintQuad::new` 빌더. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- MSRV 1.92.0 → 1.95.0(`Vec::push_mut` 때문). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- Unreleased(클론 시점): `ParleyTextSystem::new` 시그니처 변경, `gpui/wayland`·`gpui/x11` 기능 토글, Parley 0.12, Windows CBDT 이모지 네이티브 렌더링, `Application::run_embedded` 사용 중단. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- API 존재 비교(`grep 'fn <name>'`, gpui-ce `crates/gpui/src` vs Zed main 9393b68 `styled.rs`+`elements/div.rs`): `backdrop_blur` 1/0, `blur` 2/0, `rounded_smoothing` 1/0, `transitions` 2/0, `hover_style` 1/0, `hover` 2/1, `rtl` 1/0, `inline_flex` 1/0, `disabled_style` 1/0, `border_dashed_length` 2/0. 함수 이름만 본 것이라 다른 파일·다른 이름의 유사 기능은 배제하지 못한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `container_query` 요소는 업스트림과 GPUI-CE 모두에 있다(`elements/container_query.rs`). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Styling examples

- README 예제: `div().id("some_id_123").flex().items_center().gap_2().rounded_lg().rounded_smoothing(0.8).bg(rgba(0xffffff30)).backdrop_blur(px(12.0)).transitions(|transitions| transitions.bg(millis(200))).hover_style(|style| style.bg(rgba(0xffffff60))).child("Hello, GPUI")`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `learn/style_transitions.rs`: `.transitions(|t| t.bg(millis(200).with_easing(ease_in_out)).p(spring(600.0, 22.0, 1.0)))` + `.hover_style(|r| r.bg(hover_color).p(px(50.)))`. 시간 기반과 스프링 전환을 속성별로 섞는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `learn/blur.rs` 주석: `backdrop_blur`는 CSS backdrop-filter처럼 뒤를 흐리게(frosted glass), `blur`는 CSS `filter: blur`처럼 자기와 자식을 한 그룹으로 흐리게 한다. `deferred()` 팝오버 위에서도 뒤 스냅샷을 잡는다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (비교) [[gpui-kit]]은 같은 일을 `gpui-base` 모션 API(라이브러리 층)로, GPUI-CE는 프레임워크 스타일 층 안에서 해결한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## WebAssembly

- `crates/gpui_web` 크레이트 문서 주석: 문서 소유 캔버스 하나, 최상위 창 하나, WebGPU 우선·WebGL2 자동 대체, 두 번째 창은 `WebWindowError`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `gpui_web` 기본 기능 `multithreaded`(`wasm_thread`, `scheduler/wasm-threads`). `hello_web` 예제의 `Trunk.toml`은 `Cross-Origin-Embedder-Policy: require-corp`, `Cross-Origin-Opener-Policy: same-origin`, `Cache-Control: no-store` 헤더를 붙이고 127.0.0.1:8080, `open = true`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `hello_web`은 소수 세기를 백그라운드 스레드 여러 개로 나눠 도는 화면이고, `?backend=webgl`로 WebGL을 강제할 수 있다. 툴체인 nightly, 대상 `wasm32-unknown-unknown`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림 `gpui_web/src`에는 `canvas_fallback.rs`, `canvas_text.rs`, `glyph_cache.rs`, `text_system.rs`, `viewport.rs` 등이 더 있는데 GPUI-CE에는 없다. GPUI-CE 코드에서 `CanvasFontFallback`은 0건. (추정) 한글은 글꼴을 직접 넣어야 한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Hot patching

- `hot-patching` 기능 + Dioxus CLI(Subsecond 0.7.10 호환, `cargo install dioxus-cli --version 0.7.10 --locked`) + `dx serve --hot-patch`. `Render::render`를 고쳐 저장하면 프로세스·창을 유지한 채 다시 그린다고 문서에 있다. 실행하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서상 한계: 실험 기능, 패치가 실패하거나 앱이 죽을 수 있음, WASM·릴리스 빌드에서 안 됨, 간접 워크스페이스 의존성 변경은 재빌드 필요, GPUI-CE 워크스페이스 안 예제를 직접 띄우면 `Cycle in workspace dependency graph` 오류가 날 수 있음. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Upstream sync and AI policy

- `just sync-upstream`(`scripts/sync-upstream/sync_upstream.py`): 업스트림 Zed의 `crates/gpui*` 커밋만 걸러 벤더 브랜치 `vendor/zed-gpui`로 재생하고 병합한다. 충돌 해결과 빌드·테스트 수정은 `claude -p`(`resolve-conflicts.prompt.md`, `fix-build.prompt.md`)에 맡겨 별도 커밋으로 남기고, 아무것도 push하지 않는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `scripts/sync-upstream/state.json`의 마지막 동기화: `last_synced_date` 2026-09-03, `last_synced_sha` b1a7ef0. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `AI_POLICY.md`: 문서·변경 기록·이슈·PR 설명 등 바깥으로 나가는 글과 이미지를 LLM으로 만들지 말 것, 모든 LLM 사용 공개, LLM 보조 커밋은 테스트 필수, 레포에 LLM 지시용 마크다운을 두지 않음. 새 기여자는 vouch 시스템 승인이 필요하다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Limits and gotchas

- 컴포넌트가 거의 없다(`EditableText`, `BaseSwitch`). 문서 사이트도 두 장이라 예제 코드를 읽으며 시작해야 한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림과의 API 이름이 갈라지기 시작했다(`hover`→`hover_style`). (추정) 업스트림용 코드·[[gpui-kit]] 코드는 그대로 옮기면 사용 중단 경고나 컴파일 오류가 날 수 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 웹 예제는 멀티스레드라 COOP/COEP 헤더를 붙일 수 있는 서버가 필요하다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Security and privacy

- 핫 패칭 문서는 전역 `cargo install dioxus-cli`를 안내한다. (아이디어) `CARGO_HOME`을 작업 폴더로 돌려 격리. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `hello_web`의 `Trunk.toml`이 `open = true`라 `trunk serve` 시 브라우저 창이 열린다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `build.rs`는 `crates/gpui`, `crates/gpui_render`(셰이더), `crates/gpui_media`(macOS에서 `xcrun`으로 SDK 경로 조회)에 있고 훑어본 범위에서 외부 다운로드 코드는 없었다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `sync-upstream` 스크립트는 로컬에서 `claude -p`를 호출한다(유지 보수자용). 일반 사용자는 돌릴 일이 없다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Use cases

- (아이디어) 블러·부드러운 모서리·전환 효과를 많이 쓰는 자체 디자인 언어를 Rust 데스크톱에 옮기는 팀. 컴포넌트는 직접 만든다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (아이디어) 수정→확인 주기가 중요한 실험: `hot-patching`으로 `render`만 고치며 화면을 다듬기(실험 기능). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 고르지 않을 자리: 완성된 컴포넌트가 필요한 팀(→ [[gpui-kit]]), 웹이 주 무대인 제품, LLM으로 기여 글을 쓰려는 기여자. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Related

- [[gpui]] (업스트림), [[gpui-kit]] (같은 뿌리의 컴포넌트 라이브러리), [[design-systems]], [[claude-code]] (동기화 스크립트가 `claude -p` 사용).
- [[cautions-low]] 256번(전역 `cargo install dioxus-cli`, `trunk serve`가 브라우저 창을 엶). 문서로만 확인.
