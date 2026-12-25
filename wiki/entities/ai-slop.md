---
name: ai-slop
description: 'AI 슬롭'(AI가 만든 티). 코딩 에이전트가 만든 화면에 반복해 나오는 기본값 패턴(보라-파랑 그라데이션, 제목 위 키커·eyebrow, 카드 안 카드, 이모지 아이콘, Inter 글꼴, 지어낸 숫자·후기 등)을 규칙으로 정의한 개념. Impeccable(있는 페이지를 탐지하고 다듬기)과 Hallmark(새 페이지를 지을 때 막기), 문서·코드로만 본 Open Design(자기 생성 루프 안 린트), 검사기 없는 지침인 Anthropic frontend-design 스킬(네 번째 정의, 관리자 화면 A/B), 2026-12-04 둘째 묶음의 taste-skill(하우스 규칙과 브라우저 검사기, 여섯째 정의)과 ui-ux-pro-max(정의 없이 AVOID 칸이 있는 데이터베이스), 미감 지침이 없는 Vercel 스킬 세션이 닿은 기본값 화면이 각각 무엇을 티로 보고 어떻게 검사하는지, 어떻게 나눠 쓰는지, 영어 문구 검사가 한국어를 놓치는 것을 볼 때 읽는다.
aliases: ["AI slop", "AI 슬롭", "AI 티", "AI가 만든 티", "slop", "슬롭", "anti-AI-slop", "AI slop detector", "eyebrow", "kicker", "키커", "The Floor", "바닥 규칙", "overused-font", "anti-ai-slop.md", "copy-lint.mjs", "consistency.mjs", "하우스 규칙"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 디자인 QA, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-25
  sources: [2026-12-01-impeccable, 2026-12-01-hallmark, 2026-12-01-open-design, 2026-12-04-anthropic-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-24-demolab]
---

## Current picture

- 'AI 슬롭'은 코딩 에이전트가 만든 화면에 반복해 나오는 기본값 패턴을 부르는 말이다. 위키의 두 도구가 이것을 규칙으로 정의한다: [[impeccable]] 탐지기의 slop 규칙 31개, [[hallmark]]의 바닥 규칙(Floor) 16개와 렌더 린트 `sloplint`의 게이트 105개. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 둘 다 그라데이션 글자, 제목 위 작은 라벨, Inter 글꼴 같은 것을 똑같이 문제로 본다. 차이는 끼어드는 시점이다: Impeccable은 있는 페이지를 검사하고 polish·critique 명령으로 다듬고, Hallmark는 새 페이지를 지을 때 테마·골격을 뽑고 바닥 규칙을 건다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- Impeccable: 일부러 뻔하게 만든 랜딩 페이지의 렌더링 검사 34건이 critique·polish 한 번 뒤 1건(`overused-font`, Inter)이 됐다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Hallmark: Fieldbook 소개 페이지를 스킬 흐름대로 지어 히어로 린트 3 FAIL 2 REFLEX에서 최종 0 FAIL 0 REFLEX(1 DISMISSED)까지 갔다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 두 검사기를 같은 페이지에 나란히 돌린 적은 없다. Hallmark 글은 Impeccable 글에 적힌 결과만 기준으로 비교했다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 규칙 검사는 '티'까지만 본다. "분석 제품인데 데이터가 없다"(Impeccable), "섹션 제목이 흔하다"(Hallmark) 같은 지적은 LLM 리뷰(critique, 맥락 없는 서브에이전트 리뷰)에서 나왔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 한국어 주의: Hallmark 테마는 한글을 다루지 않아 375px에서 제목이 단어 중간에서 끊겼고 린트가 잡지 않았다. Impeccable `overused-font`는 Arial·Helvetica까지 걸어서 브랜드 글꼴이 목록에 있으면 예외가 필요하다. [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 세 번째 정의(문서·코드로만): [[open-design]] `craft/anti-ai-slop.md`의 P0 "seven cardinal sins"와 `lint-artifact.ts` 규칙 16개(P0 10, P1 5, P2 1). 자기가 띄운 에이전트의 생성 루프 안에서 결과를 에이전트에게 되돌리고 저장은 막지 않는다. 기본 시스템이 Inter라 Impeccable `overused-font`와 부딪힌다. 세 검사기를 나란히 돌린 적은 없다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 네 번째 정의(검사기 없는 지침): [[anthropic-skills]] frontend-design SKILL.md가 AI 디자인 군집 5개를 든다. 관리자 화면 A/B(1회)에서 스킬 없는 세션의 화면이 군집 (4)·(5)와 겹쳤고(둥근 흰 패널, 알약 칩, 점 달린 배지, monospace 주문번호) frontend-design 세션은 평평한 표에 강조 하나였다. [[impeccable]] 탐지기는 세 화면 모두 1280px·390px에서 0건이라 이 차이를 잡지 못했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 여섯째 정의(검사기를 품은 키트): [[taste-skill]]은 하우스 규칙 9개(이미지 캡션 금지, 섹션 하나가 화면 하나, 좌우 여백 같게, 실제 사진, 이펙트는 기술 업종만 등)와 "Never" 목록(스크롤 페이드인, 대역 사진을 의뢰인 것처럼, 그린 로고, 지어낸 후기·수치, 보라·라벤더)을 두고, `consistency.mjs`(100개 넘는 브라우저 검사)와 `copy-lint.mjs`(영어 슬롭 단어·상투 문구)로 잰다. 카페 과제(1회)에서 스킬 없는 세션의 페이지는 크림 `#f3eee6` + Gowun Batang 세리프 + 갈색 강조 + `.eyebrow` 키커 + SVG 그림으로 frontend-design 군집 (1)과 Impeccable·Hallmark 키커에 걸리는 모양이었고, taste-skill 검사기는 그 페이지에 FAIL 46(quick 1440·390: `tilt` −3.0°, 본문 대비 6.7:1(이 스킬은 7:1 요구), `cta`, 섹션 높이)을 냈다. 스킬 세션 결과는 사진이 이끄는 페이지(퍼티 바탕, 올리브 강조, Gabarito 산세리프)였다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 정의 없는 데이터베이스: [[ui-ux-pro-max]]는 'AI 티'를 정의·검사하지 않고 스타일·팔레트·UX 규칙을 표로 주며 생성기 결과에 AVOID(Anti-patterns) 칸이 있다. 관리자 과제 결과는 스킬 없음과 닮았고(둥근 흰 패널, 색 점 배지, 상태 필터) [[impeccable]] 탐지기는 두 결과 모두 1280·390px 0건이었다(앞선 세 화면과 같음). 스킬이 만든 `--preview` HTML에는 탐지기가 `kicker-above-heading` 등 5건을 잡았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 미감 지침이 없으면 기본값으로 간다: [[vercel-agent-skills]] 9개(세부 규칙만)를 준 디자인 세션은 스킬 없는 기준선과 비슷한 회색 바탕·흰 카드 패널·알약 색 배지·고정폭 주문번호에 닿았다(frontend-design이 'AI 기본값'으로 꼽는 모양, 1회). 같은 관리자 과제의 다섯 세션 비교는 [[agent-skills-bench]]의 Same bench comparison. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

- 일곱째 정의(Google Gemini 공식 스킬): [[demolab]]의 `gemini-frontend-design`(245줄, 16KB, 스크립트 0개)은 따뜻한 베이지·테라코타와 어두운 슬레이트·보라 네온 반사 선택을 막고, 서체 최대 2종(`tabular-nums`, 코드·터미널만 예외), 본문 3크기(밀집 표만 4단계 허용, 히어로 `<h1>`·워드마크 면제), 첫 화면 `13px` 미만 금지, 줄 폭 `<= 65ch`, 히어로 보조 문구 25단어 이하, 블로그·대시보드·문서·도구 히어로 생략, 좌우 50/50 분할 히어로·하단 KPI 막대·`.eyebrow` 키커·비대화형 배지(둥근·사각)·카드 중첩·버튼 벽·`01` 접두사·`<br><em>` 분할·줄표·`transition: all` 금지를 숫자로 묶는다. 동일 브리프(Kestrel One) A/B 렌더링과 `check-contrast` 감사에서 일반 AI 기준선(A)은 `<br><em>` H1 하단(`2.51:1`), 보라 CTA(`4.38:1`), 회색 본문 3건 등 5건 탈락(4/9 PASS)과 모바일 `+145px` 넘침을 냈고 규칙 적용(B)은 9/9 PASS와 넘침 `0px`을 기록했다(1회). 짝 스킬 `nano-banana-parallax`는 `qa_capture.mjs`와 `check-contrast`로 `1440x900`·`1366x768` 실렌더링 화소(하단 30% 마지막 줄 대비, `3x2` 격자, `bg_std`)를 검사한다. [source: 2026-12-24-demolab | as-of: 2026-12-25]

다른 섹션: Definitions compared, Detect or prevent, Related.

## Definitions compared

- Impeccable의 정의(노드가 생기기 전에는 [[impeccable]] Detector rules에 모아 두었다): Inter, 보라-파랑 그라데이션, 그라데이션 글자, 제목 위 키커·알약, 이모지 아이콘 타일, 옆 막대 카드, 중첩 카드, 색 빛 그림자, marquee, pulsing dot. 탐지기 규칙 31개(slop)로 정의한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Impeccable slop 규칙 ID 예: `gradient-text`, `side-tab`, `icon-tile-stack`, `hero-eyebrow-chip`, `kicker-above-heading`, `marquee`, `pulsing-dot`, `dark-glow`, `ai-color-palette`, `overused-font`, `marketing-buzzword`, `nested-cards`, `oversized-h1`. 나머지 31개(quality)는 대비·글자 크기·넘침 같은 품질 규칙이다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- Hallmark Floor가 막는 티(설치본 SKILL.md "The Floor", 괄호는 게이트 번호): 제목 위 eyebrow와 자간 넓힌 대문자·small caps 라벨(54, 67), 로만 제목 속 이탤릭 한 단어(38i), 가운데점으로 이은 메타 문자열·링크 글자에 붙인 화살표·장식용 상태 점(63), 보라-파랑 그라데이션·카드 안 카드·이모지 아이콘·손으로 그린 브라우저·OS 창(2a, 4, 30a, 47a), 지어낸 지표·후기·로고 벽·사례 수(46a). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- Hallmark Floor에는 마감 규칙도 함께 있다: 모든 색·글꼴은 `:root` 토큰, `transition: all` 금지, 1280×800에서 히어로 제목·한 문장·주 버튼이 보일 것, 화면당 약 80단어. Floor는 면제할 수 없다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 등급: Hallmark는 Floor(면제 불가, FAIL) 위에 Reflex(모델이 습관처럼 빠지는 기본값, 이유를 적으면 waive)와 Finish(마감 디테일, 막지 않음)를 둔다. Impeccable은 slop·quality로 나누고 심각도를 warning·advisory·error로 매긴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 지어낸 숫자 막기: Hallmark는 Picks 블록에 있는 것(real)·그림·없는 것(absent)을 나눠 적게 해 없는 후기나 숫자를 만들지 않게 한다(게이트 46a). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 세 번째 정의: [[open-design]] `craft/anti-ai-slop.md`(refero_skill을 고친 것)의 P0 "seven cardinal sins"와 `lint-artifact.ts` 규칙 16개(P0 10: `ai-default-indigo`, `purple-gradient`, `trust-gradient`, `emoji-icon`, `left-accent-card`, `sans-display`, `invented-metric`, `filler-copy`, `scroll-into-view`, `slide-theme-missing`; P1 5: `raw-hex`, `accent-overuse`, `all-caps-no-tracking`, `external-image`, `slide-rhythm`; P2 1: `missing-section-anchor`). 문서·코드로만 봤다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 겹침: 보라-파랑 그라데이션·이모지 아이콘은 Impeccable·Hallmark·Open Design 모두, 왼쪽 색 막대 카드는 Impeccable(`side-tab`)·Open Design(`left-accent-card`), 지어낸 지표는 Hallmark(46a)·Open Design(`invented-metric`). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 어긋남: Impeccable은 Inter를 `overused-font`로 잡는데 [[open-design]] 기본 시스템은 제목·본문 모두 Inter이고, Open Design `sans-display`는 시드가 세리프를 묶었을 때만 Inter 제목을 잡는다. 도구끼리 기준이 다른 것이지 원문끼리 사실이 어긋난 것은 아니다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 네 번째 정의: [[anthropic-skills]] frontend-design SKILL.md의 AI 디자인 군집 5개. (1) 크림 #F4F1EA + 세리프 + 테라코타 #D97757(Anthropic 자신의 Claude 강조색이라 사용자 브리프에서는 티), (2) 검정 + 형광 초록·주홍 하나, (3) 가는 선·각진 모서리 신문형, (4) 같은 둥근 카드·같은 그림자·그라데이션 SaaS 카드 키트, (5) 대문자 eyebrow·가운데점 메타·`WORD — fragment`·#0B0B0B·작은 라벨 monospace·버튼 글자 뒤 `→`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 겹침: 대문자 eyebrow, 가운데점 메타, 링크 화살표, 제목 속 한 단어 강조는 [[hallmark]] Floor와 같다. frontend-design만 Anthropic 브랜드색을 티로 짚는다. 현재 판은 Inter를 이름으로 대지 않는다(2025-12 첫 판은 "NEVER … Inter, Roboto, Arial, system fonts"). 같은 레포 web-artifacts-builder는 "avoid … Inter font"를 유지한다. 원문끼리 어긋난 것이 아니라 같은 스킬의 판이 바뀐 것이다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 다섯째로 [[addyosmani-agent-skills]] `frontend-ui-engineering`에도 "AI aesthetic" 피하기 표가 있다(문서, 다른 정의와 나란히 비교하지 않음). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 여섯째 정의: [[taste-skill]] 하우스 규칙 9개와 "Never" 목록(위 Current picture). 겹침: 기울인 요소(`tilt`)·이미지 캡션은 `consistency.mjs` FAIL, 키커는 `copy-lint.mjs`가 5개 이상이면 WARN(`copy-eyebrows`)으로 [[hallmark]] Floor와 같은 쪽이다. 보라색 전면 금지는 Impeccable·Hallmark·Open Design의 보라-파랑 그라데이션 금지보다 넓다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 어긋남: taste-skill 글꼴 목록(`library/type.json` 39개)에 Geist, Fraunces가 있는데 Impeccable `overused-font`는 둘 다 잡는다. 도구끼리 기준이 다른 것이지 원문끼리 사실이 어긋난 것은 아니다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## Detect or prevent

- 검사기: Hallmark는 Node 스크립트 `sloplint`(정적은 의존성 없음, `--render`는 puppeteer-core와 Chrome), Impeccable은 Rust 엔진 바이너리(21.5MB). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 종료 코드: Hallmark는 FAIL이 있으면 1, 깨끗하면 0(이번에 본 값). Impeccable은 0 깨끗함, 2 문제 있음, 1 검사 실패. [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 에디트 훅: Hallmark는 PostToolUse에서 Floor 정적 검사만 4초 제한으로 돌리고 막지 않는다. Impeccable은 SessionStart, PostToolUse, Stop 세 군데에 훅을 건다. 자세한 것은 [[claude-code]]. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- LLM 리뷰: Hallmark는 히어로 리뷰와 마무리 리뷰를 맥락 없는 서브에이전트에게 맡기고 첫 단어(fix, rebuild, recapture, ship)로 다음 행동을 정한다. Impeccable critique는 LLM 리뷰(A)와 탐지기(B)를 서로 격리하고 점수(15/32)를 매긴다. [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 나눠 쓰기: 처음부터 티가 안 나게 짓는 쪽은 Hallmark, 이미 난 티를 찾아 고치는 쪽은 Impeccable이다. 있는 페이지를 검사하려면 Impeccable이 더 바로 쓰기 좋다. Hallmark 기존 페이지 손보기는 사용자가 `/hallmark redesign`·`audit`로 불러야만 한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (아이디어) Hallmark 검사기는 정적 검사만으로도 쓸 수 있어 Impeccable 탐지기 자리에 넣어 볼 수 있다. 해 보지 않았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 디자인 시스템과의 관계: Impeccable은 디자인 시스템이 없어도 slop 규칙으로 티를 찾고 DESIGN.md 앞머리로 팀 규칙도 검사한다. Hallmark는 프로젝트 루트에 `design.md`가 있으면 테마 뽑기를 건너뛰고 그 시스템을 따른다. [[design-systems]] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 끼어드는 위치: Open Design은 자기가 띄운 에이전트의 생성 루프 안에서 린트 결과를 에이전트에게 되돌리고 저장은 막지 않는다(`craft/README.md`). 있는 페이지 검사(Impeccable), 새 페이지 짓기(Hallmark)와 세 번째 자리다. 세 검사기를 나란히 돌린 적은 없다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- LLM 비평 비교에 추가: [[open-design]] 기존 프롬프트의 5축 자기 비평(philosophy, hierarchy, execution, specificity, restraint 1~5점, 3 미만이면 고침)과 Design Jury(한 세션 안 다섯 역할, 8.0/10, 최대 3라운드, 문서 기준). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어) Open Design `lint-artifact.ts`(16개), Impeccable 탐지기(62개), Hallmark `sloplint`(105개)를 같은 HTML에 돌려 정의가 어디서 겹치고 갈리는지 숫자로 본다. `lint-artifact.ts`는 데몬 안 모듈이라 따로 부르는 법부터 찾아야 한다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 규칙 탐지기는 관리자 표 화면에서 할 일이 적었다: [[anthropic-skills]] frontend-design A/B의 세 화면(원본·스킬·스킬 없음)에 Impeccable `detect`(4.12.1)를 1280px·390px로 돌려 모두 0건. 두 디자인 세션 모두 390px에서 페이지가 가로로 밀렸고(scrollWidth 684, 573) 탐지기도 세션도 잡지 못했다. 새 페이지(랜딩)에서 frontend-design과 Hallmark·Impeccable을 나란히 돌리지는 않았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 규칙 검사가 한국어를 못 보는 사례 하나 더: taste-skill `copy-lint.mjs`가 한국어 카페 페이지를 "209 words, 0 FAIL, 0 WARN"으로 통과시켰다(영어 규칙). `hero-lines`는 라틴 48자 폭 가정이라 한글 46자로 FAIL을 내 면제됐다. 위의 Hallmark 한국어 제목 끊김과 같은 쪽이다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 렌더링 검사가 관리자 화면을 랜딩 페이지로 읽는다: taste-skill `consistency.mjs`는 원래 관리자 화면에 FAIL 26·WARN 11(`hero-fill`, `cta`, `one-section` 등)을 냈다. 대신 이 스킬의 브라우저 검사를 쓸 수 있던 세션만 관리자 화면의 390px `.sr-only` 넘침을 찾았고, 탐지기(Impeccable)와 코드만 읽는 LLM 리뷰(web-design-guidelines)는 같은 넘침을 놓쳤다([[design-systems]]). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Related

- [[impeccable]] — slop 규칙 31개 탐지기와 critique·polish 명령. 있는 페이지를 다듬는 쪽.
- [[hallmark]] — Floor 16개, 테마 뽑기, 렌더 린트 `sloplint`, 서브에이전트 리뷰. 새 페이지를 짓는 쪽.
- [[design-systems]] — 팀 디자인 규칙 검사(DESIGN.md), 테마 토큰.
- [[code-review]] — LLM 리뷰와 결정적 검사기를 함께 쓰는 디자인 리뷰.
- [[cautions]] — Impeccable 텔레메트리·live 모드, Hallmark 홈 폴더 설치·Chrome 경로 주의점.
- [[open-design]] — 생성 루프 안 'AI 티' 린트 16개와 5축 자기 비평(문서·코드로만).
- [[anthropic-skills]] — 검사기 없는 지침 frontend-design(군집 5개, Anthropic 브랜드색), 관리자 화면 A/B.
- [[taste-skill]] — 하우스 규칙·"Never" 목록과 브라우저 검사기(여섯째 정의).
- [[ui-ux-pro-max]] — 정의 없이 AVOID 칸이 있는 디자인 데이터베이스.
- [[vercel-agent-skills]] — 미감 지침 없는 규칙 스킬이 닿은 기본값 화면.
- [[demolab]] — Gemini 팀의 정량 웹 디자인 규칙(`gemini-frontend-design`)과 2.5D 스크롤 페이지 픽셀 대비 QA(`qa_capture.mjs`).
