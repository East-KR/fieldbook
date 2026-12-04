---
name: design-systems
description: 디자인 시스템. 컴포넌트, 디자인 토큰, 테마, 사용 규칙을 묶은 UI 기반. 코딩 에이전트가 디자인 시스템을 지키며 화면을 만들게 하려면 무엇이 필요한지(Astryx의 CLI·doctor, A2UI 카탈로그), 팀 디자인 규칙을 기계로 검사하는 법(Impeccable DESIGN.md), 브랜드 토큰을 입히거나 as-is 토큰을 뽑는 법(diagram-design, craft-anything), 디자인 스킬의 테마 토큰과 `design.md` 처리(Hallmark)를 볼 때 읽는다. 2026-12-04 디자인 스킬 묶음(taste-skill, ui-ux-pro-max, vercel-agent-skills, emilkowalski-skills, shadcn-skills)에서 본 디자인 스킬 일반의 관찰(한국어 글꼴·검색 미지원, 관리자 화면을 랜딩 페이지로 읽는 편향, 화면을 볼 수 없는 세션이 낸 같은 390px 넘침, Tailwind v4가 `.claude/skills`를 훑는 문제)과 디자인 시스템 생성기(ui-ux-pro-max), 업종별 팔레트 뽑기(taste-skill), shadcn 레지스트리·프리셋 현황, 모션 토큰도 있다.
aliases: ["디자인 시스템", "design system", "design systems", "design-system", "컴포넌트 라이브러리", "디자인 토큰", "테마", "agent ready", "에이전트 친화 디자인 시스템", "DESIGN.md", "브랜드 토큰", "design tokens", "디자인 QA", "tokens.css", "design.md", "Hallmark 테마", "JSON 테마", "디자인 시스템 생성기", "--design-system", "shadcn 프리셋", "base-nova", "모션 토큰", "@source not"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [디자인 시스템, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-astryx, 2026-12-01-a2ui, 2026-12-01-impeccable, 2026-12-01-diagram-design, 2026-12-01-craft-anything, 2026-12-01-hallmark, 2026-12-01-open-design, 2026-12-01-gpui, 2026-12-04-anthropic-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-emilkowalski-skills, 2026-12-04-shadcn-skills, 2026-12-04-storybook]
---

## Current picture

- 위키에서 직접 써 본 디자인 시스템은 [[astryx]] 하나다. 컴포넌트 174개, 테마, 페이지 템플릿 58개에 에이전트용 CLI·MCP·`doctor`가 붙어 있다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Astryx가 말하는 "agent ready"는 에이전트가 따를 순서(AGENTS.md 규칙)와 결과 검사 도구(`doctor`)를 프로젝트에 깔아 준다는 뜻이었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 에이전트 친화 특징: `--json` 봉투, 고정 오류 코드, 다음에 칠 명령을 출력에 포함, 출력 줄이기 옵션. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 테마는 CSS 변수 묶음이라 화면 코드를 고치지 않고 전체 룩이 바뀌었다. 테마 에디터는 변경이 닿지 않은 곳(missed 6)과 대비 문제를 알려 줬다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 팀 디자인 규칙을 기계가 검사하는 사례가 둘이다: [[astryx]] `doctor --built`(raw 요소·직접 그린 아이콘 검사, pass 27)와 [[impeccable]] 탐지기의 DESIGN.md 규칙(앞머리 colors·typography·rounded를 허용 목록으로 읽어 77건). [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 디자인 시스템이 없어도 [[impeccable]]은 'AI 티'(slop) 규칙 31개로 Inter 글꼴, 그라데이션 글자, 키커 같은 반복 패턴을 찾는다. 두 도구의 정의 비교는 [[ai-slop]]. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 디자인 스킬의 테마: [[hallmark]] 테마 50개는 "재료"(종이색, 글꼴, 표면, 컨트롤, 움직임, 금지 사항)만 정하고 레이아웃은 정하지 않는다. `theme.mjs scaffold`가 `tokens.css`와 `base.css`를 쓰고, 프로젝트 루트에 `design.md`가 있으면 테마 뽑기를 건너뛰고 그 시스템을 따른다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 한국어 주의: [[hallmark]] 테마 50개 중 49개가 Google Fonts 라틴 글꼴을 불러오고 문서에 Hangul/CJK 언급이 없다. `base.css`에 `word-break: keep-all`이 없어 한국어 제목이 단어 중간에서 끊겼다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 브랜드를 토큰 표로 받는 도구: [[diagram-design]]은 역할 토큰 표(paper, ink, muted, soft, accent, link)에 Fieldbook 토큰을 넣었고, 레포의 대비 검사가 `ink-strong` 3.95:1을 잡았다. 결과 HTML에 hex가 인라인돼 브랜드를 바꾸면 다시 생성해야 한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) [[craft-anything]] `capture.json`의 `design`(색, 글자 크기, 반경, 여백을 쓰인 횟수와 함께)을 to-be 디자인 시스템 토큰에 대응시켜 빠지거나 새로 생긴 값을 찾는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 약점: Astryx 컴포넌트 문서 요약에 타입이 빠져(`TableColumn.width`가 `width?`로만 표시) 타입 정의를 열어 봐야 했다. 타입 검사가 오류 8건으로 잡아 줬다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[a2ui]]는 반대 방향의 접근이다. 앱이 등록한 카탈로그 컴포넌트로만 에이전트가 화면을 그리게 하므로, 사내 디자인 시스템을 에이전트용 카탈로그로 감싸는 안이 나온다(아이디어). [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 실제 에이전트에게 여러 화면을 맡겨 규칙 준수 효과를 잰 적은 없다. [source: 2026-12-01-astryx | as-of: 2026-12-01] 작은 저장소에서 한 화면으로만 재 봤다: 공통 컴포넌트 4개에 스토리가 있는 예제에 새 화면을 맡기자 Storybook 스킬·MCP 유무와 상관없이 4/4 재사용이었다(각 1회, [[storybook]]). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 문서·코드로만 본 두 모양(실행 안 함): [[open-design]]은 디자인 시스템을 폴더 하나(`manifest.json` + 글 `DESIGN.md` + 값 `tokens.css`, 공통 `TOKEN_SCHEMA` 56개)로 주고 결과물 첫 `<style>`에 `:root` 블록을 그대로 붙이게 한다. [[gpui-kit]]은 웹의 Base UI(동작)·shadcn(스타일) 구분을 Rust 데스크톱에 옮겨 `$schema` 있는 JSON 의미 토큰 테마로 준다. [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-gpui | as-of: 2026-12-01]
- DESIGN.md라는 이름의 세 가지 모양: [[impeccable]]은 앞머리(colors, typography, rounded)를 허용 목록으로 읽고, [[hallmark]]은 루트 `design.md`가 있으면 그 시스템을 따르고, [[open-design]]은 글(DESIGN.md)과 값(tokens.css)을 나눈다. 한 프로젝트에서 섞으려면 형식부터 맞춰야 한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 2026-12-04 디자인 스킬 묶음에서 본 디자인 스킬 일반의 관찰(각 1회): 한국어를 다루지 않고(라틴 글꼴만, 한국어 검색 0건, 영어 문구 검사), 관리자 화면을 랜딩 페이지로 읽으며, 화면을 볼 수 없는 세션은 다섯 중 네 세션이 같은 `.sr-only` 390px 넘침을 냈고, 프로젝트에 깐 스킬 폴더가 Tailwind v4 CSS에 섞였다. 세부는 Design skills in general, 비교 표는 [[agent-skills-bench]]의 Same bench comparison. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 디자인 시스템을 주는 방식이 넷 더해졌다: [[ui-ux-pro-max]] `search.py --design-system`(질의 하나로 색 16개·글꼴 짝·효과·피할 것·체크리스트, `--tokens css|dtcg`), [[taste-skill]] 업종별 팔레트 64개·글꼴 짝 39개 뽑기(`:root` 토큰 출력), [[shadcn-skills]] 레지스트리 프리셋(오늘 기본 Base UI·`base-nova`), [[emilkowalski-skills]] `animate`의 모션 값 표("Extend the codebase's tokens, don't fork them"). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

다른 섹션: Astryx lessons, Storybook manifests, Checking team rules with DESIGN.md, Brand tokens in diagram-design, Themes in Hallmark, As-is tokens from craft-anything, Agent catalogs in A2UI, Design system packages in Open Design, Themes in GPUI Kit, Design skills in general, Generated design systems in ui-ux-pro-max, Palettes and font pairs in taste-skill, shadcn registry and presets, Motion tokens, Related.

## Astryx lessons

- Astryx는 컴포넌트 174개, 테마, 페이지 템플릿 58개에 에이전트용 CLI·MCP·doctor를 묶은 디자인 시스템이다. 규칙 준수 검사(`doctor --built`)를 갖춘 점이 특징이다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- Astryx의 테마는 CSS 변수 묶음이고, 테마 에디터는 변경이 닿지 않은 부분(missed)과 대비 문제를 알려 준다. 화면 코드 수정 없이 전체 룩이 바뀌었다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 에이전트 친화 디자인 시스템의 특징: `--json` 봉투, 고정 오류 코드(`ERR_UNKNOWN_COMPONENT`), 다음에 칠 명령을 출력에 포함, `--dense`/`--detail brief`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (추정) 컴포넌트 문서 요약에 타입이 빠지면 에이전트도 같은 곳에서 막힐 수 있다(`TableColumn.width`가 `width?`로만 표시). 사람이 따라갈 때는 타입 검사(`tsc -b`)가 오류 8건으로 잡아 줘서 마지막 방어선이 됐다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `AGENTS.md` 규칙은 `<div>`와 raw hex/px를 금지하고 컴포넌트 props, 그다음 토큰(`var(--color-*|--spacing-*|--radius-*)`)을 쓰게 한다. 팔레트와 색은 테마로만 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 없는 아이콘 이름은 타입 오류도 콘솔 경고도 없이 무시됐다(`SideNavItem icon="person"`). [source: 2026-12-01-astryx | as-of: 2026-12-01]

## Storybook manifests

- [[storybook]] 11은 스토리 파일 정적 분석과 props·JSDoc 추출로 컴포넌트 매니페스트를 만들고 `docs list`/`docs show`(CLI·MCP)로 에이전트에게 준다. JSDoc 한국어 설명이 그대로 실렸고, JSX 프로젝트는 props 타입이 `any`였다(1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- (문서 기준) 사내 디자인 시스템 Storybook을 composition으로 붙이면 그 컴포넌트도 매니페스트에 보인다. [[astryx]] `doctor`처럼 날 요소 사용을 검사하지는 않는다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 같은 새 화면(반품 요청) 과제에서 스킬 없음·Storybook 스킬·Storybook MCP 세 세션이 모두 공통 컴포넌트 4/4를 재사용하고 날 태그 0, 스토리 6개였다. 스킬·MCP가 바꾼 것은 재사용이 아니라 테스트 경로(Storybook 테스트로 기존 접근성 경고를 알림)와 비용(토큰 1.09·1.29배)이었다(각 1회). 표는 [[agent-skills-bench]]. [source: 2026-12-04-storybook | as-of: 2026-12-04]

## Checking team rules with DESIGN.md

- [[impeccable]] 탐지기는 DESIGN.md 앞머리(colors, typography, rounded)를 허용 목록으로 읽어 `design-system-font|color|radius|font-size`를 낸다. 원본 페이지에서 77건(font 3 warning, 나머지 advisory). [[astryx]]의 doctor와 함께 "팀 디자인 규칙을 기계가 검사"하는 사례로 묶을 수 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 그 DESIGN.md에는 색 5개, 글꼴 IBM Plex Sans, 모서리 6px·12px만 적었고, 전체 125건 중 77건이 `design-system-*`였다(color 45, font-size 22, radius 7, font 3). [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 예외는 `.impeccable/config.json`의 `ignoreValues`, `ignores add-value`, `impeccable-disable` 주석으로 남긴다(README, 해 보지 않음). 브랜드 글꼴이 `overused-font` 목록(Inter, Roboto, Arial, Helvetica 등)에 있으면 예외가 필요하다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 비교(아이디어): Astryx는 디자인 시스템 규칙 준수를 `doctor`로 검사하고, Impeccable은 디자인 시스템 없이도 'AI 티'를 규칙으로 찾는다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## Brand tokens in diagram-design

- [[diagram-design]]은 브랜드를 `references/style-guide.md`의 역할 토큰 표(paper, ink, muted, soft, accent, link …)로 받는다. Fieldbook 토큰을 넣고 레포의 `verify-contrast.py`를 돌리자 `ink-strong` 3.95:1이 걸려 `#ffffff`로 바꿨다. 결과 HTML에는 hex가 인라인돼 브랜드를 바꾸면 다시 생성해야 한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[diagram-design]] onboarding은 순백 배경을 `#fafaf7`로 바꾸라고 하고, Google Fonts(`fonts.googleapis.com/css2`)에 없는 브랜드 글꼴(Pretendard)은 fallback으로 둔다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 같은 원본을 기본 스킨과 Fieldbook 스킨으로 뽑으면 배치는 같고 종이색, 강조색, 회색, 고정폭 글꼴만 바뀌었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Themes in Hallmark

- [[hallmark]] 테마는 "재료"(종이색, 글꼴, 표면, 컨트롤, 움직임, 금지 사항)만 정하고 레이아웃은 정하지 않는다. `theme.mjs scaffold`가 `tokens.css`와 `base.css`를 쓴다. 프로젝트 루트에 `design.md`가 있으면 테마 뽑기를 건너뛰고 그 시스템을 따른다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 테마 50개: 장르 editorial 20, modern-minimal 12, playful 9, atmospheric 9 / 종이 light 31, dark 13, mid 6. 뽑기에 "밝은 테마만" 같은 조건을 주는 방법은 찾지 못했다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 바닥 규칙(Floor) 첫 줄이 "모든 색·글꼴은 `:root` 토큰으로"다. 토큰 밖 색·`font-family`는 렌더 린트가 FAIL로 잡는다(게이트 48). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 한국어 주의: 테마 50개 중 49개가 Google Fonts 라틴 글꼴을 불러오고 문서에 Hangul/CJK 언급이 없다. `base.css`에 `word-break: keep-all`이 없어 한국어 제목이 단어 중간에서 끊겼다. 한글 글꼴 토큰(Pretendard)과 `keep-all`을 직접 넣었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## As-is tokens from craft-anything

- [[craft-anything]] `web_site_capture`의 `README.md`·`capture.json`은 글꼴, 글자 크기, 글자색, 배경색, 반경, 여백, 콘텐츠 폭을 빈도순으로 준다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (아이디어) [[craft-anything]] `capture.json`의 `design`(색, 글자 크기, 반경, 여백을 쓰인 횟수와 함께)을 to-be 디자인 시스템 토큰에 대응시켜 빠지거나 새로 생긴 값을 찾는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 여백 목록에 `0.015625px`, `49.2656px` 같은 계산 중간값이 섞여, 토큰으로 옮길 때 정리가 필요하다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Agent catalogs in A2UI

- (아이디어) 사내 디자인 시스템을 Zod 스키마 + `createComponentImplementation`(React) 또는 Universal Web Component로 감싸 에이전트용 카탈로그로 내놓는다. README에 따르면 허용 부모·자식을 제한할 수 있다. 오류 케이스는 시험하지 않았다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- 원문은 이렇게 되면 FE의 일이 화면을 만드는 데서 컴포넌트 API와 카탈로그를 설계하는 쪽으로 옮겨 간다고 본다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- A2UI 기본 카탈로그의 화면 모양은 `--a2ui-color-*`, `--a2ui-spacing-*` 같은 `--a2ui-*` CSS 변수가 정한다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]

## Design system packages in Open Design

- 에이전트용 디자인 시스템 패키지의 또 다른 모양: [[open-design]]은 `manifest.json` + `DESIGN.md`(글, H2 7개 이상) + `tokens.css`(공통 `TOKEN_SCHEMA` 56개: A1-identity 8, A1-structure 18, A2 26, B-slot 4)로 나누고, 프롬프트에 "tokens.css의 `:root` 블록을 결과물 첫 `<style>`에 그대로 붙여 넣고 그 밖에 raw hex를 쓰지 말라"고 넣는다. 린트 `raw-hex`(P1)가 확인한다. 코드·문서로만 봤다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[open-design]] 기본 시스템 "Neutral Modern"(`design-systems/default`)은 `--font-display`·`--font-body` 모두 `"Inter", -apple-system, system-ui`다. 번들 카탈로그(README 151개)는 실제 서비스 브랜드를 본뜬 시스템이 많다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (추정) [[diagram-design]]처럼 토큰을 결과물에 구워 넣으므로, 이미 만든 결과물은 디자인 시스템을 바꿔도 그대로일 것이다(원문 추정). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어) [[open-design]]의 `TOKEN_SCHEMA` 56개 이름표(포커스 링, 섹션 간격, 움직임 시간 포함)를 사내 to-be 토큰의 빠진 칸 점검표로 쓴다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Themes in GPUI Kit

- [[gpui-kit]]은 웹 생태계의 Base UI(스타일 없는 동작)·shadcn(스타일 층) 구분을 Rust 데스크톱에 옮겼다(`gpui-base`/`gpui-component`). 테마는 `$schema` 있는 JSON 의미 토큰(`primary.background`, `primary.hover.background`, `ring`), 테마 파일 21개·변형 36개, 일부 토큰은 CSS식 `linear-gradient(...)`. 문서로만 확인했다. [[gpui]] [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Design skills in general

- 한국어: [[taste-skill]] 글꼴 짝 39개는 모두 라틴 글꼴이고 레퍼런스·스크립트에 Korean·Hangul·CJK가 없으며, `copy-lint.mjs`는 한국어 페이지를 "209 words, 0 FAIL, 0 WARN"으로 통과시켰다(영어 단어 목록). `hero-lines`는 라틴 48자 폭 가정이라 한글 46자로 FAIL을 내 면제됐다. 카페 세션은 Gowun Dodum을 대체 글꼴로 붙이고 Google Fonts `text=`로 쓴 글자만 받는 `tools/ko-font.mjs`를 만들었다(76.6 KiB). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 한국어: [[ui-ux-pro-max]] 검색은 한국어 질의에 0건이다. 별칭은 아랍어·중국어(`管理后台`)·일본어(`管理画面`)만 있고(2026-12-03 커밋 #630) 데이터에 한글이 거의 없다. 글꼴 표에 "Korean Modern"(Noto Sans KR) 한 줄이 있고 생성기가 고르는 Fira Code/Fira Sans 등에는 한글이 없다. retheme 세션은 `"korean dashboard sans" --domain typography`로 Noto Sans KR을 찾아 대비용으로만 넣었다. [[hallmark]] 테마(50개 중 49개가 라틴 글꼴)와 같은 문제다. [[shadcn-skills]] 스킬 세션은 기본 Geist(한글 없음)를 지우고 Pretendard로 맞췄다. [[korean-search]] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 랜딩 페이지 편향: [[ui-ux-pro-max]] 생성기는 관리자 화면 질의 네 번 모두 랜딩 패턴을 냈고(못 찾으면 "Hero + Features + CTA"), `admin dashboard`가 Smart Home/IoT Dashboard에 묶여 Glassmorphism·#0F172A를 추천했으며, 질의 단어에 따라 Glassmorphism / Minimalism & Swiss / Vibrant & Block-based로 흔들렸다. [[taste-skill]] `consistency.mjs`는 원래 관리자 화면에 FAIL 26·WARN 11(`hero-fill`, `cta`, `one-section`, `section-height`)을 냈다(2.5.0부터 "회사 웹사이트"용). 새 페이지용인 [[hallmark]]와 같은 쪽이다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 화면을 못 보는 세션의 한계: 같은 관리자 과제의 다섯 세션 가운데 브라우저가 없던 넷(스킬 없음, frontend-design, Vercel, ui-ux-pro-max)이 모두 접근성용 `span.sr-only`를 `overflow-x:auto` 표 상자 머리글에 넣어 390px 페이지를 573~684px로 밀었고, 스킬 스크립트의 headless Chrome을 쓴 taste-skill 세션만 찾아 고쳤다. ui-ux-pro-max 지침에 "No horizontal scroll"과 표 처리 규칙이 있어도 막지 못했다. 스크롤 상자에 `position: relative` 한 줄로 고쳐진다. 규칙 데이터는 무엇을 확인할지 알려 주지만 확인은 렌더링해야 된다(원문의 판단). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 모양: 미감 지침이 없는 [[vercel-agent-skills]] 9개를 준 세션은 스킬 없는 기준선과 비슷한 회색 바탕·흰 카드 패널·알약 색 배지·고정폭 주문번호에 닿았다(frontend-design이 'AI 기본값'으로 꼽는 모양). 세부 규칙 스킬은 모양을 바꾸지 않았다(1회). [[ai-slop]] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 스킬 폴더와 Tailwind v4: 스킬을 프로젝트 범위(`.claude/skills/`)에 깔면 Tailwind v4 자동 소스 감지가 스킬 마크다운의 클래스 이름(`bg-blue-500`, `space-y-4`, `text-emerald-600` 등 스킬이 "쓰지 마라"고 든 것 포함)까지 CSS에 넣는다. [[shadcn-skills]] 예제 앱 32.11 → 53.05 kB(+65%), 이전 실험 앱 32.78 → 53.65 kB. CSS에 `@source not "../.claude";` 한 줄로 해결된다. 스킬 일반의 문제다([[cautions-low-2]] 312번). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Generated design systems in ui-ux-pro-max

- [[ui-ux-pro-max]] `search.py --design-system`: 질의 하나로 패턴·스타일·색 16개(semantic: primary, on-primary, background, foreground, card, muted, border, destructive, ring …)·글꼴 짝·효과·피할 것·납품 전 체크리스트를 낸다. `--tokens css|dtcg`(W3C DTCG JSON), `--persist`로 `design-system/<slug>/MASTER.md` + `pages/<page>.md`를 덮어쓰고, `--preview`는 색마다 대비 값·AA/AAA를 적은 정적 HTML을 만든다. `--density 8`이면 간격 2~32px(다이얼 `--density`·`--variance`·`--motion` 1~10). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 관리자 과제 세션은 생성기 추천(어두운 IoT 색, 랜딩 구성, 한글 없는 Fira)을 버리고 접근성 규칙만 썼고, retheme 세션은 질의를 `"data-dense dashboard admin data table"`로 좁혀 Data-Dense Dashboard·#1E40AF·#F8FAFC·2~32px 간격을 옮기고 빨강 #DC2626(연한 배경 4.41:1)을 #B91C1C로 바꿨다. 생성기 결과마다 Google Fonts `@import`가 붙는다([[cautions-low-2]] 307번). DESIGN.md 비슷한 모양이 하나 더 생긴 셈이다(`MASTER.md` + 페이지별 파일). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Palettes and font pairs in taste-skill

- [[taste-skill]]은 업종별 팔레트 64개(`palettes.json`, 팔레트마다 `trades` 필드)와 글꼴 짝 39개를 "뽑기"로 고르고 `:root` 토큰과 `<head>` 글꼴 링크로 출력한다(`start.mjs deal --page place --trade cafe` 0.03초, 첫 팔레트 `rose-grey-green`). 한글 글꼴은 없고, 글꼴 목록에 Impeccable `overused-font`가 거르는 Geist·Fraunces가 들어 있다([[ai-slop]]). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## shadcn registry and presets

- 2026-12-04 현황([[shadcn-skills]]): 기본 프리미티브 Base UI(2026-07-02부터), 스타일 `base-nova`/`radix-nova` 등과 프리셋 8개(nova, vega, maia, lyra, mira, luma, rhea, sera), `cn()`은 `cn` 패키지. `new-york`(옛 이름) alert-dialog는 `@radix-ui/react-alert-dialog`, `new-york-v4`는 `cn`+`radix-ui`, `base-nova`는 `cn`+Base UI에 기댄다. `shadcn init`은 CLI 패키지 `shadcn`을 앱 런타임 의존성으로 넣는다(`@import "shadcn/tailwind.css"`). 스킬 빠른 참조의 `--preset base-nova`는 CLI 4.24.0에서 `Invalid preset: base-nova`로 실패했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn` 스킬은 DESIGN.md → 테마 앱 워크플로(`design-system.md`, `design-system-page.md`, `scripts/showcase-coverage.mjs`)도 갖는다(문서로만 확인). [[gpui-kit]]이 빌려 간 Base UI·shadcn 층 구분의 현재 모습이다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Motion tokens

- [[emilkowalski-skills]] 애니메이션 A/B의 두 세션(스킬 있음·없음) 모두 `:root`에 `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`을 새로 만들었다. `animate`는 "Extend the codebase's tokens, don't fork them"을 규칙으로 두고 값은 표에서 가져오게 한다(모달 200–500ms, `scale(0.9–0.97)`). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

## Related

- [[astryx]] — 에이전트용 CLI와 `doctor`가 붙은 React 디자인 시스템.
- [[impeccable]] — DESIGN.md 기준 `design-system-*` 규칙과 'AI 티' 탐지기.
- [[hallmark]] — 재료만 정하는 테마 50개, `tokens.css`·`base.css` scaffold, `design.md`가 있으면 그 시스템을 따름.
- [[ai-slop]] — 디자인 시스템 없이도 잡는 'AI 티'의 두 정의.
- [[diagram-design]] — 역할 토큰 표로 브랜드를 입히는 다이어그램 스킬.
- [[craft-anything]] — as-is 화면에서 디자인 토큰을 뽑는 캡처.
- [[a2ui]] — 카탈로그에 등록한 컴포넌트로만 그리는 에이전트 UI 형식.
- [[agents-md]] — 디자인 시스템 규칙을 에이전트에 주는 지침 파일.
- [[legacy-modernization]] — to-be 관리 화면을 디자인 시스템으로 다시 만들기.
- [[code-review]] — `doctor`와 탐지기를 리뷰 기준으로 쓰는 아이디어.
- [[open-design]] — `DESIGN.md` + `tokens.css` 패키지와 `TOKEN_SCHEMA` 56개(문서·코드로만).
- [[gpui-kit]], [[gpui]] — Base UI·shadcn 층 구분을 옮긴 Rust 데스크톱 컴포넌트와 JSON 테마(문서로만).
- [[ui-ux-pro-max]] — CSV·BM25 디자인 데이터베이스와 디자인 시스템 생성기(랜딩 편향, 한국어 0건).
- [[taste-skill]] — 업종별 팔레트·글꼴 짝 뽑기와 headless Chrome 검사기(회사·가게 사이트용).
- [[shadcn-skills]] — shadcn 레지스트리·프리셋 현황, Tailwind v4 스캔 문제.
- [[emilkowalski-skills]] — 모션 값 표와 모션 토큰.
- [[vercel-agent-skills]] — 미감 지침 없는 규칙 스킬이 만든 기본값 화면.
- [[agent-skills]] — 같은 관리자 과제의 디자인 스킬 비교 표.
