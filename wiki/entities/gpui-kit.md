---
name: gpui-kit
description: GPUI Kit(`longbridge/gpui-kit`, crate `gpui-kit`, 스타일 층 crate `gpui-component`). Zed의 Rust UI 프레임워크 GPUI 위에 컴포넌트 75개 이상, JSON 테마, 에디터·데이터 테이블·도킹, WASM 갤러리, AccessKit 접근성, UI 테스트 API를 얹은 데스크톱 UI 라이브러리. FE 관점에서 React·Tailwind와 어떻게 대응되는지, 층 구조(gpui-base/gpui-component/gpui-shell), 테마 형식, 웹(WASM) 지원의 한계, 고를지 말지를 볼 때 읽는다. 실행하지 않고 문서·코드로만 정리했다.
aliases: ["gpui-kit", "GPUI Kit", "longbridge/gpui-kit", "gpui-component", "GPUI Component", "gpui-base", "gpui-shell", "gpui_kit", "지피유아이 킷", "Longbridge GPUI"]
metadata:
  type: tool
  repo: longbridge/gpui-kit
  homepage: https://gpui-kit.com
  license: Apache-2.0
  tags: [FE, Rust, 데스크톱, 디자인 시스템, WebAssembly, 문서 정리]
  status: reference-only
  last_verified: 2026-12-04
  sources: [2026-12-01-gpui, 2026-12-04-shadcn-skills]
  goals: [ui-design]
  use_when: "(문서 기준) Rust를 쓸 사람이 있는 팀이 큰 표·로그·코드를 다루는 사내 데스크톱 도구를 만들면서 완성된 컴포넌트(75개 이상, DataTable·Editor·Dock)와 JSON 의미 토큰 테마(변형 36개)를 바로 쓰고 싶을 때. React·Tailwind·shadcn 대응 설명이 있어 FE 개발자가 읽기 쉽다."
  avoid_when: "(문서 기준) 웹이 주 무대인 제품(WASM은 showcase-only, 캔버스 한 장), DOM 요약으로 as-is/to-be를 비교하는 레거시 화면 이관, Rust를 쓸 사람이 없는 팀. 프레임워크 자체를 다듬으려면 gpui-ce."
  install_risk: low
  cost: "미측정(실행 안 함). 얕은 클론 50MB, `Cargo.lock` 패키지 1,226개, 첫 빌드 10~20분 예상(백로그 추정)."
  evidence: docs-only
---

## Current picture

- [[gpui]] 위에 스타일 없는 동작 층 `gpui-base`, 스타일 입힌 컴포넌트 층 `gpui-component`, JavaScript 확장 런타임 `gpui-shell`을 얹은 Rust 데스크톱 UI 라이브러리다. 앱은 이들을 다시 내보내는 `gpui-kit` 크레이트 하나를 의존한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 직접 실행하지 않았다(status reference-only). 첫 Rust 빌드가 무겁고(백로그 예상 10~20분, `Cargo.lock` 패키지 1,226개) 갤러리·예제가 네이티브 GUI 창을 연다. 사실은 문서·코드·`grep`·GitHub/crates.io API에서 왔다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- README는 GPUI를 HTML+Tailwind, `gpui-base`를 Base UI, `gpui-component`를 shadcn 스타일 층에 빗댄다. 스타일 문서는 `flex items-center gap-2 px-3`이 `.flex().items_center().gap_2().px_3()`이 된다고 설명한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 핵심 수치: ★ 21,782, crates.io `gpui-kit` 0.12.0, 고정한 GPUI 스냅샷 `gpui-pre` `=0.3.15`, 컴포넌트 문서 페이지 80개, 테마 파일 21개·변형 36개(라이트 11). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 가장 중요한 주의점: 문서에 따르면 WASM 지원은 "showcase-only"(컴포넌트 시연용)이고 전체 앱의 웹 배포는 검증되지 않았다. 웹 빌드는 `<canvas>` 한 장에 그려 DOM이 없다. 접근성은 비교 문서에서 스스로 Partial로 표시한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- [[gpui-ce]]와 서로 참조하지 않는다(양쪽 레포 grep 0건). 백엔드는 업스트림 스냅샷 `gpui-pre`(기본) 또는 Longbridge의 GPUI Fast(`gpui-fast` 기능)만 고를 수 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 주의점은 모두 low다: [[cautions-low]] 293·308·315번(스킬·플러그인 설치, 네이티브 창과 하드코딩된 아이콘 엔드포인트, 전역 `cargo install`, 문서로만). [source: 2026-12-01-gpui | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run (docs, not run), Element model for React developers, Styling vs Tailwind, Components, Theming, WebAssembly, Testing and accessibility, gpui-shell, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) (문서 기준) goals는 ui-design 하나만 넣었다: 스타일 없는 동작 층 `gpui-base` 위에 shadcn식 `gpui-component`와 `$schema`가 있는 JSON 의미 토큰 테마를 둬 디자인 시스템을 Rust 데스크톱에 옮긴 구조다([[design-systems]]). 웹 화면의 디자인 품질을 다루는 스킬들과는 자리가 다르니 Rust 데스크톱일 때만 본다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) 사내 데스크톱 도구에는 맞을 수 있다: 행·열 가상화 DataTable, Tree-sitter Editor, Dock, 헤드리스 창 UI 테스트(`window.find`, `find_by_label`)를 갖췄다. 다만 Rust 뷰 핫 리로드가 문서에 없고 첫 빌드가 무거워 수정→확인 주기가 웹보다 길다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) (문서 기준) 웹으로는 고르지 않는다: WASM은 `maturity: [showcase-only]`이고 캔버스 한 장이라 검색·번역·DOM 테스트가 안 되며, 접근성은 비교 문서에서 스스로 Partial로 표시한다. 문서 숫자도 어긋난다(README 설치 예시 `"0.7"` 대 0.12.0). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) install_risk low: 라이브러리 자체는 `Cargo.toml` 의존성이라 프로젝트 안에서 끝난다. 폴더 밖을 바꾸는 것은 사람이 골라서 하는 단계뿐이다: README의 `npx skills add longbridge/gpui-kit`·Claude Code 플러그인 설치는 에이전트 설정을 바꾸고([[cautions-low]] 293번), WASM 갤러리 문서는 전역 `cargo install wasm-bindgen-cli`와 nightly를 안내하며(315번), 갤러리·예제는 네이티브 창을 열고 WASM 갤러리는 아이콘을 gpui-kit.com에서 받는다(308번). 패키지 1,226개 첫 빌드의 디스크는 클 것이다(추정). 낮추는 법: 스킬·플러그인은 격리 환경에서 깔고 `CARGO_HOME`·`RUSTUP_HOME`을 작업 폴더로 돌린다. 모두 문서로만 확인했다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (판정) 비교: [[gpui-ce]]는 같은 뿌리지만 컴포넌트가 거의 없고 스타일 API를 프레임워크 안에서 넓힌다. Kit의 백엔드 선택지는 `gpui-pre`와 `gpui-fast`뿐이라 GPUI-CE 위에서 Kit 컴포넌트를 쓰는 길은 없다(추정). 비용은 재지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## What it is

- GitHub `longbridge/gpui-kit`, 스타 21,782, 포크 1,362, 레포 생성 2024-06-13, 마지막 push 2026-12-01(GitHub API). GitHub 라이선스 표기는 NOASSERTION이고 README는 소스 Apache-2.0, 문서 글·원본 그림은 CC BY 4.0도 제공한다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 클론 HEAD d9e1d25(2026-12-01, depth 1, 50MB). 워크스페이스 멤버 40개, `examples/` 35개, `Cargo.lock` 패키지 1,226개. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- crates.io: `gpui-kit` 0.12.0, `gpui-component` 0.12.0(같은 레포), `gpui-fast` 0.1.20(레포 `longbridge/gpui-fast`). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- README: "Used to build Longbridge Pro from day one". 기능 목록에 75+ components, WebAssembly, AccessKit accessibility, UI integration testing, 120 FPS, Data Tables(수십만 행), Virtual Lists, Code Editor(200K lines, Tree-sitter, LSP), Dock Layout, Markdown·HTML 렌더링, JavaScript Extensions, macOS·Windows·Linux. 실행해 확인하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- GPUI는 `gpui-pre`라는 이름으로 crates.io에 올린 Zed 커밋 스냅샷을 `=0.3.15`로 고정해 쓴다. 문서에 따르면 `gpui-pre`는 다른 렌더링 구현이 아니라 재현 가능한 게시용 스냅샷이다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `gpui-fast` 기능을 켜면 GPUI, 네이티브 플랫폼, WASM 백엔드, 모든 Kit 층이 함께 GPUI Fast로 바뀐다. 문서는 GPUI Fast를 "retained rendering and layout engine"이라고 부른다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## How to run (docs, not run)

- 문서 기준 요구 사항: macOS 15 이상 + Xcode Command Line Tools, Windows 10 이상 + VS 2022 C++ 워크로드 + CMake, Ubuntu 24.04 패키지 목록(`script/install-linux.sh`). Rust 1.92 이상. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 새 프로젝트: `cargo new gpui-hello`, `Cargo.toml`에 `gpui-kit = "<버전>"`, `src/main.rs`를 문서의 HelloWorld로 교체, `cargo run`. 문서: "The first build takes a while". 실행하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 레포 안 갤러리는 `cargo run`(기본 멤버 `crates/story`), 예제는 `cargo run -p hello_world`, `cargo run -p example-dock`, `cargo run -p example-editor` 등. 모두 네이티브 창을 연다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 디버그 빌드는 화면이 느리므로 `[profile.dev.package]`에서 `gpui-pre`, `gpui-component`, `taffy` 등만 `opt-level = 3`으로 올리라고 문서가 안내한다. 컴파일 시간은 오히려 늘어난다고 적혀 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- README의 설치 예시는 `gpui-kit = "0.7"`인데 crates.io·워크스페이스는 0.12.0이다(문서 불일치). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Element model for React developers

- `Entity<T>`가 프레임을 넘어 상태를 들고, `T: Render`이면 뷰가 된다. `Render::render(&mut self, window, cx)`가 매번 새 요소 트리를 돌려준다. React의 상태+함수 컴포넌트 자리다(원문 비교). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 상태를 바꾼 뒤 `cx.notify()`를 직접 불러야 다시 그려진다. 문서: "mutation alone does not report a visible change". 이벤트 핸들러는 `cx.listener(|this, _, _, cx| …)`로 Entity에 다시 들어간다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `RenderOnce::render(self, …)`는 부모가 만든 값을 소비하는 가벼운 컴포넌트다(props 컴포넌트 자리). GPUI Kit의 `Button`은 `RenderOnce`이고 안에 `gpui_base::Button`을 들고 있다(코드 `crates/component/src/button/button.rs`). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 조건부 렌더링은 `.when(cond, |el| …)`, `.when_some(opt, |el, v| …)`. 문서: 조건은 이번 렌더에서 평가될 뿐 구독이 아니다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서: `render`가 트리를 돌려준다고 바로 칠하지 않고 layout·prepaint·paint를 거치며, 프레임마다 정확히 한 번 `render`가 불린다고 가정하지 말 것. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Styling vs Tailwind

- `Styled` 메서드 이름은 Tailwind 유틸리티의 하이픈을 밑줄로 바꾼 것이고, 문서의 메서드 표가 Tailwind 공식 문서로 링크한다. 간격은 rem 기반(`_1` = 0.25rem, `_4` = 1rem). 임의 값은 `.gap(rems(0.625))`, `.w(px(240.))`, `.w(relative(0.5))`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 스타일 호출은 `StyleRefinement`를 채우고, 레이아웃 필드는 Taffy가 계산하며 색·글자·그림자는 GPUI가 칠한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서상 없는 것: CSS 선택자, 캐스케이드, 반응형 접두사, 모든 Tailwind 유틸리티에 대한 대응. 일반 `Styled`에 `z_index`가 없고 뒤 형제가 위에 그려진다. 반응형은 `render`에서 `window.viewport_size()`로 분기한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 스크롤은 `.id("…").overflow_y_scroll()`처럼 `id`로 `Stateful<Div>`를 만든 뒤에만 쓸 수 있다. hover는 `.hover(|style| style.bg(…))`(업스트림 이름; [[gpui-ce]]는 `hover_style`). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 업스트림·GPUI-CE 코드에는 CSS 컨테이너 쿼리 성격의 `container_query(|size, …| …)` 요소가 있지만 GPUI Kit 문서에는 언급이 없다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 모션은 `gpui-base`의 `transition`, `spring`, `Keyframes`, `Stagger`, `Presence`, `Sequence`가 맡는다(문서 `base/motion`). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Components

- 컴포넌트 문서 `website/component/*.md` 80개(Theme, Root 같은 안내 페이지 포함). 분류: Basic(Button, Badge, Tooltip …), Form(Input, Select, Combobox, DatePicker, OtpInput, ColorPicker, Editor …), Layout(Dialog, Popover, Sheet, Sidebar, Resizable …), Advanced(DataTable, Diff, Dock, Chart, Command, Tree …). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 변형은 메서드로 고른다: `Button::new("btn-primary").primary().label("Primary")`, `.danger()`, `.warning()`, `.success()`, `.info()`, `.ghost()`, `.link()`, `.text()`. `.outline()`은 변형이 아니라 다른 변형과 조합하는 수식이다(`.primary().outline()`). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 비교 문서(Iced, egui, Qt 6, Slint와 비교)에 따르면 DataTable은 행·열 모두 가상화, Editor는 Rope + Tree-sitter, TextView는 Markdown·기사형 HTML(일반 CSS 레이아웃·스크립트 없음), WebView는 실험적 Wry 통합. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 비교 문서의 Hello World 릴리스 바이너리 "~12 MB"는 문서 스스로 조건이 다른 대략값이라고 밝힌다. 재지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 아이콘은 기본 `assets` 기능이 Lucide 세트를 묶는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Theming

- 색은 `cx.theme().primary`, `cx.theme().background`처럼 `ActiveTheme`에서 읽는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 테마는 `$schema`(`.theme-schema.json`)가 있는 JSON이고 `"primary.background"`, `"primary.hover.background"`, `"ring"` 같은 점 표기 의미 토큰을 쓴다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `themes/` 파일 21개, 변형 36개(라이트 11, 다크 25). 비교 문서의 "38 (36 variants + Light/Dark)"와 맞는다. 기본 테마 Default Light 색 키 100개, Default Dark 95개. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 일부 배경 토큰은 `"linear-gradient(135deg, #4F46E5, #06B6D4)"` 같은 CSS식 두 색 그라디언트를 받는다(문서). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `ThemeRegistry::watch_dir(PathBuf::from("./themes"), cx, …)`로 테마 폴더를 감시해 다시 적용하는 예제가 문서에 있다. (추정) 디자이너가 JSON만 고쳐 확인하는 흐름에 쓸 수 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## WebAssembly

- 문서 머리 경고: WASM은 주로 브라우저에서 컴포넌트를 보여 주고 써 보는 용도(`maturity: [showcase-only]`)이고, 전체 앱 배포 경로로는 검증하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 공식 갤러리 `https://gpui-kit.com/gallery/`가 `crates/story-web`의 WASM 빌드다. 로컬 실행 문서: `rustup target add wasm32-unknown-unknown`, `cargo install wasm-bindgen-cli --version 0.2.121`, Bun, `make dev`, `http://localhost:3000/gallery/`. 툴체인 `nightly-2026-10-31`. 실행하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 웹 플랫폼은 문서 소유 캔버스 하나, 최상위 창 하나. `Auto`는 WebGPU 다음 WebGL2. 키보드·조합 입력은 작게 숨긴 HTML input으로 받는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 글꼴: 웹 플랫폼은 설치된 글꼴 없이 시작한다. 갤러리는 Inter, JetBrains Mono, IBM Plex Sans, Noto Sans SC 서브셋을 `include_bytes!`로 WASM에 넣는다. Noto Sans SC 원본 1,213,236바이트 → 서브셋 42,092바이트(레포 파일 크기). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `CanvasFontFallback::EmojiAndCjk`는 이모지와 한자·가나·현대 한글을 브라우저 로컬 글꼴로 글자 단위 대체 그리기한다. 문서: 간격·모양이 달라질 수 있고 전체 CJK 글꼴 대체는 아니다. 갤러리 코드(`crates/story-web/src/lib.rs`)가 이 정책을 쓴다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 빌드 스크립트가 큰 렌더 트리 때문에 링커 스택을 8MiB(`-zstack-size=8388608`)로 늘린다. Base WASM 예제는 `gpui_platform::single_threaded_web()`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서: GPUI의 접근성 속성이 웹 의미 정보와 같다고 가정하지 말고, 브라우저가 노출하지 못하는 내용에는 접근 가능한 HTML 대안을 둘 것. 아이콘 엔드포인트가 공개 사이트로 하드코딩돼 있어 로컬 갤러리도 아이콘을 거기서 받는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Testing and accessibility

- AccessKit로 역할·이름·상태·동작을 플랫폼 보조 기술에 넘긴다. 문서: 맨 문자열 `.child("Hello")`는 보조 기술에 노출되지 않아 `Label`을 쓴다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- UI 테스트는 헤드리스 창에서 실제 컴포넌트를 그리고 `window.find("agree")`, `window.click("agree", cx)`, `find_by_label`, `find_all_by_role`로 찾고 누른다(Testing Library와 비슷한 모양). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 문서: 고정된 GPUI 버전이 그려진 텍스트 목록을 내놓지 않아 `getByText`에 해당하는 일반 `HasText` 검사는 없다. 헤드리스 트리 검사는 스크린 리더가 실제로 읽는 것을 증명하지 못한다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## gpui-shell

- 다 만든 Rust 앱에 JavaScript로 패널과 업무 로직을 더하는 런타임. 웹뷰·DOM·Node.js 없이 QuickJS가 호스트 스레드에서 돌고 GPUI가 그린다. 문서 `maturity: [preview]`. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- JS 예제는 `import { v_flex, Button } from "gpui-base"`와 `v_flex().items_center().gap(20)` 체인을 쓴다. 독립 앱은 저장 시 핫 리로드, `types`로 TypeScript 선언 생성. 문서가 잰 바이너리 증가 +13.5 MiB(stripped). [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Limits and gotchas

- 문서 숫자 불일치: README 설치 예시 `"0.7"` vs 0.12.0, 공식 `og.png`의 "60+ UI components" vs README "75+", 루트 `release-notes.md`는 v0.8.0. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- Rust 뷰용 핫 리로드는 문서에서 찾지 못했다(`gpui-shell` JS에는 있음). 수정→확인 주기가 웹보다 길다(첫 빌드, 디버그 빌드 성능). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (추정) [[gpui-ce]] 위에서 GPUI Kit 컴포넌트를 쓰는 길은 없다. Kit의 백엔드 선택지는 `gpui-pre`와 `gpui-fast`뿐이고, GPUI-CE는 상태 스타일 메서드 이름(`hover`→`hover_style`)도 바꾸고 있다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 모바일은 문서상 experimental. 주 대상은 데스크톱이고 Flutter 같은 모바일 프레임워크가 될 계획은 없다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Security and privacy

- 문서대로 하면 전역 설치가 생긴다: `cargo install wasm-bindgen-cli --version 0.2.121`. (아이디어) `CARGO_HOME`을 작업 폴더로 돌려 격리. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- README의 `npx skills add longbridge/gpui-kit`와 Claude Code `/plugin marketplace add longbridge/gpui-kit`는 에이전트 설정을 바꾼다. 실행하지 않았다. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- `build.rs`는 `crates/component`, `crates/assets`, `examples/speech`에 있고 훑어본 범위에서 외부 다운로드 코드는 없었다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Use cases

- (아이디어) 행이 많고 갱신이 잦은 사내 데스크톱 도구(운영 모니터링, 주문 화면, 대용량 로그 뷰어): DataTable, Editor, Dock. Rust를 쓸 사람이 있는 FE 팀. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (아이디어) 자체 디자인 시스템: `gpui-base`(동작만) 위에 스타일을 직접 입힘. [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (아이디어) 코딩 에이전트와 함께 시작: 레포가 에이전트 스킬 `gpui-kit`, `gpui-kit-design-guides`와 Claude Code 플러그인을 제공한다. 비교 문서: "AI can edit GPUI Kit's Rust UI code directly; a drag-and-drop editor is unnecessary." [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 고르지 않을 자리: 웹이 주 무대인 제품(캔버스, 검색·번역·DOM 테스트 불가), [[legacy-modernization]]처럼 DOM 요약으로 as-is/to-be를 비교하는 작업. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Related

- [[gpui]] (기반 프레임워크), [[gpui-ce]] (같은 뿌리의 커뮤니티 포크), [[design-systems]], [[agent-skills]], [[claude-code]], [[legacy-modernization]].
- [[cautions-low]] 293·308·315번(스킬·플러그인 설치, 네이티브 창과 하드코딩된 아이콘 엔드포인트, 전역 `cargo install`). 모두 문서로만 확인.
- [[shadcn-skills]] — 비유 대상인 shadcn/Base UI의 현재 상태(기본 프리미티브 Base UI, 프리셋, `cn`). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
