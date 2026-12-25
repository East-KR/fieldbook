---
name: demolab
description: Google Gemini 팀이 모델 출시 데모 제작과 재현에 쓴 에이전트 스킬 4종(gemini-frontend-design, nano-banana-parallax, deep-research, research-visuals)과 로컬 4K RGBA 정제 및 Playwright 픽셀 대비 감사 스크립트 묶음. 정량 웹 디자인 지침이나 스크롤 페이지 픽셀 대비 QA 도구를 골라 쓸 때 읽는다.
aliases: ["DemoLab", "Gemini DemoLab", "demolab", "google-gemini/demolab", "gemini-frontend-design", "nano-banana-parallax", "research-visuals", "deep-research", "layer_pipeline.mjs", "qa_capture.mjs"]
metadata:
  type: agent-skill
  repo: google-gemini/demolab
  homepage: none
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 디자인 QA]
  status: partly-tried
  last_verified: 2026-12-25
  sources: [2026-12-24-demolab]
  goals: [ui-design, fe-qa, skill-authoring]
  use_when: "에이전트에게 서체 2종, 본문 3크기, 첫 화면 형식 분기(대시보드·블로그 히어로 생략), 25단어 상한처럼 14개 정량 규칙과 예외를 한 장(16KB)에 잠근 웹 디자인 지침(`gemini-frontend-design`)을 줄 때. API 키 없이 4K 투명 PNG의 미세 잔점 제거와 번짐 방지 WebP 변환(`clean-rgba`, 0.33초)이나 스크롤 스토리텔링 화면의 `1440x900` 및 `1366x768` 하단 마지막 줄 픽셀 대비 감사(`qa_capture.mjs`, 17장 11.20초)를 돌릴 때."
  avoid_when: "전용 정적·렌더 린터가 필수일 때(`gemini-frontend-design`은 순수 마크다운이라 [[impeccable]]·[[hallmark]]·Playwright 캡처와 결합 필요). `?p=`와 `#screenshot-ready` 캡처 훅을 넣을 수 없는 외부 기성 사이트를 그대로 검사하려 할 때([[impeccable]]이나 [[axe-core]] 쪽). `GEMINI_API_KEY` 없이 `gemini-nano-banana-3` 실시간 4K 이미지 생성(`generate`, `nb3.py`)까지 기대할 때."
  install_risk: low
  cost: "npm ci --ignore-scripts 0.87초(52개 패키지, 79MB), 4K WebP 변환 0.27초, 4K RGBA 정제 0.33초, 17장 다중 뷰포트 및 전환 경계 픽셀 대비 QA 11.20초, Kestrel One 동일 브리프 A/B 렌더링 및 check-contrast 9개 영역 감사(A 4/9 PASS 대 B 9/9 PASS)(모두 1회)"
  evidence: one-run
---

## Current picture

- Google Gemini 팀이 공개한 에이전트 스킬 4종(`deep-research` 21줄, `gemini-frontend-design` 245줄, `research-visuals` 30줄+참조 167줄+`nb3.py` 161줄, `nano-banana-parallax` 459줄+참조 138줄+Node 스크립트 1,101줄)과 호스트 매니페스트 6개를 담은 416KB 저장소다(v1.3.0, 커밋 `5fea8df`, Apache-2.0, 스타 8,785). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 네 스킬의 상시 노출 앞머리(`SKILL.md` frontmatter) 합계는 1,470자로 가볍고, `npx skills`와 `npx ctx7` 외에 [[claude-code]], [[codex]], Cursor, Antigravity 플러그인 등록을 지원한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `gemini-frontend-design`(245줄, 15,982B, 스크립트 0개)은 절반(49.8%)을 §1 시각·타이포 규율(62줄)과 §2 첫 화면 형식 분기(60줄)에 배정한다. 서체 최대 2종(`tabular-nums`, 코드·터미널만 고정폭 예외), 히어로 아래 본문 최대 3크기(밀집 표만 4단계 허용, 히어로 `<h1>`·워드마크 면제), 첫 화면 `13px` 미만 금지, 줄 폭 `65ch` 이하, 보조 문구 `<= 25`단어, 블로그·대시보드·문서·도구 히어로 생략, 50/50 분할·하단 KPI 막대·`.eyebrow`·비대화형 배지(둥근·사각)·카드 중첩·버튼 벽·`01` 접두·`<br><em>`·줄표·`transition: all` 금지를 명시적 예외와 함께 숫자로 고정한다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- 동일 브리프(데스크톱 모니터 Kestrel One) 수동 A/B 렌더링(`1440x900`·`390x844`)과 `layer_pipeline.mjs check-contrast` 9개 영역 감사에서 일반 AI 안티패턴 기준선(A)은 `<br><em>` H1 하단(`2.51:1`), 보라 그라데이션 CTA(`4.38:1`), 회색 본문(`3.07:1`–`3.71:1`) 등 5건 탈락(4/9 PASS)과 모바일 `+145px` 넘침(`535px`)을 냈고, 규칙 엄격 적용 화면(B)은 9/9 PASS(최저 `7.09:1`, `bg_std <= 0.15`)와 모바일 `0px` 넘침을 기록했다(1회). [source: 2026-12-24-demolab | as-of: 2026-12-25]
- 타사 유명 FE 스킬 5종([[anthropic-skills]] `frontend-design`, [[impeccable]], [[hallmark]], [[taste-skill]], [[ui-ux-pro-max]])과 비교하면 16KB 초경량·Gemini 4 반사 핀포인트 차단·대시보드 히어로 생략이 차별점이나, 전용 린터가 없어 브라우저 캡처 검수를 생략하면 `390px` 넘침 같은 결함을 놓칠 수 있다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `GEMINI_API_KEY`가 필요한 지점은 `gemini-nano-banana-3`(`v1beta/interactions`)를 부르는 `layer_pipeline.mjs generate`와 `nb3.py`뿐이며, 나머지 4K RGBA 정제 명령 4종과 Playwright 다중 뷰포트 QA(`qa_capture.mjs`), `research-visuals`의 HTML/SVG 2배율 코드 폴백은 키 없이 로컬에서 동작한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 직접 만든 `3840x2160` 합성 레이어에서 `clean-rgba`가 0.33초 만에 상단 `3x3` 알파 잔점 240곳(2,160화소)을 0개로 지우고 투명 화소 6,503,161개의 RGB를 `(18, 30, 42)`로 치환했으며, `inspect-alpha`가 외곽 미고정 레이어에 `floating island` 경고를 띄웠다(1회). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 2.5D 테스트 페이지(`1366x768`)에서 전체 중앙값 대비가 `9.43:1`인 문단의 마지막 줄이 어두운 숲 경계에 걸리자 `check-contrast`가 하단 30% 대비(`1.14:1 < 3.82:1`)와 `3x2` 격자 최솟값(`1.20:1`)으로 잡아냈다(1회). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 주의: 패딩이 `0px`인 짧은 인라인 링크에서는 글자 획 안티앨리어싱 화소(17.1%)가 마스킹 반경(RGB 거리 38) 밖에 남아 단색 배경(`15.11:1`)에서도 `bg_std=0.26 > 0.20` 오탐을 냈고, 투명 패딩(`8px 14px`)과 음수 마진을 주자 `0.17`로 통과했다([[cautions-low-3]] 564번). [source: 2026-12-24-demolab | as-of: 2026-12-24]

다른 섹션: Verdict, What it is, How to run, Four skills and rules, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 전체 플러그인 일괄 설치보다 `gemini-frontend-design` 스킬과 `nano-banana-parallax/scripts` 두 가지를 필요한 프로젝트에 골라 쓰는 편이 낫다: 서체 2종과 본문 3크기 같은 정량 규칙은 일반 웹 앱에 바로 쓰이고, `layer_pipeline.mjs`와 `qa_capture.mjs`는 API 키 없이 4K 정제(0.33초)와 다중 뷰포트 픽셀 대비 감사(17장 11.20초)를 수행한다(1회). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- (판정) 사진 위 텍스트 가독성 검사는 단순 중앙값 검사나 정적 코드 리뷰가 놓치는 결함을 잡는다: `1366x768` 노트북 폭에서 문단 전체 중앙값이 `9.43:1`이어도 마지막 줄이 어두운 수평선에 걸린 문제(`last_line p20=1.14:1`)를 검출했다. 다만 페이지에 `?p=`와 `#screenshot-ready` 훅을 넣어야 하므로 일반 기성 페이지 상투성 검사는 [[impeccable]], 새 마케팅 페이지 골격 검사는 [[hallmark]]로 나눈다(1회). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- (판정) install_risk low: 자체 설치 스크립트나 텔레메트리가 없고 `npm ci --ignore-scripts`(0.87초, 79MB)로 `sharp`까지 동작하며, 빈 `HOME`에서도 홈 설정 파일을 읽지 않는다. 다만 안내 문서의 `npx playwright install chromium`이 공용 브라우저 캐시에 영향을 줄 수 있는 점([[cautions-low-3]] 563번)과 패딩 없는 인라인 링크의 `bg_std` 오탐(564번), `.claude-plugin/plugin.json`의 `skills` 키 생략은 알고 쓴다. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## What it is

- 라이선스 Apache-2.0, GitHub 스타 8,785, 포크 562(2026-12-24 조회), 분석 버전 v1.3.0(커밋 `5fea8df`, 2026-12-21), 클론 크기 416KB. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 매니페스트 6종: 루트 `plugin.json`(`displayName` 포함, Antigravity `agy plugin install`), `.claude-plugin/plugin.json`과 `.claude-plugin/marketplace.json`, `.codex-plugin/plugin.json`과 `.agents/plugins/marketplace.json`(`authentication: "ON_INSTALL"`), `.cursor-plugin/plugin.json`. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `.codex-plugin/plugin.json`과 `.cursor-plugin/plugin.json`은 `"skills": "./skills"`를 적지만 `.claude-plugin/plugin.json`에는 `skills` 필드가 빠져 디렉터리 관례에 의존한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `package-lock.json`을 제외한 스킬 본문, 참조 문서, 보조 스크립트 합계는 2,338줄(116,951바이트)이다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- README는 Google 공식 지원 제품이 아니며 Google OSS 취약점 보상 프로그램 대상이 아니라고 명시한다. Gemini API와 SDK 스킬은 별도 저장소(`google-gemini/gemini-skills`)로 안내한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## How to run

- 개별 스킬 설치 명령(문서 기준, 이번에는 에이전트 전역 설정을 건드리지 않으려고 실행하지 않음): `npx skills add google-gemini/demolab --skill gemini-frontend-design` 또는 `npx ctx7 skills install /google-gemini/demolab gemini-frontend-design`. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 보조 스크립트 격리 설치: `skills/nano-banana-parallax/scripts`를 작업 폴더로 복사한 뒤 `npm ci --ignore-scripts --no-audit --no-fund`(0.87초, 52개 패키지, `node_modules` 79MB: `playwright` 1.65.2, `sharp` 0.35.6, `@google/genai` 3.8.0). `sharp`는 `@img/sharp-darwin-arm64` 사전 빌드 바이너리를 받아 설치 스크립트 없이 동작한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 브라우저 재사용: `npx playwright install chromium` 대신 `PLAYWRIGHT_BROWSERS_PATH=~/Library/Caches/ms-playwright`로 이미 캐시된 Chromium revision 1255를 연결해 내려받기 0바이트로 실행했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 로컬 4K 에셋 정제: `node layer_pipeline.mjs export-base --src <png> --out <webp>`, `clean-rgba --src <png> --bleed R,G,B [--flip-x] [--split-left <l> --split-right <r>] --out <webp>`, `inspect-alpha --src <webp>`, `check-contrast --image <png> --boxes <json>|--region "label|#HEX|x0,y0,x1,y1|px|weight"`. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 다중 뷰포트 픽셀 대비 QA: 로컬 정적 서버를 `127.0.0.1`에 띄우고 `node qa_capture.mjs --url "http://127.0.0.1:<port>/" --out-dir ./qa-out --chapters "0.00,0.35,0.85" --transitions "0.56:0.70" --cover-allow-busy-bg`. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Four skills and rules

- `deep-research`(`SKILL.md` 21줄, 2,200바이트): 복잡한 주제를 겹치지 않는 하위 질문 3~5개(느린 고추론 모델은 2~3개)로 나눠 병렬 `research` 서브에이전트에 검색 8~12회 상한을 걸고, 검색 스니펫 대신 1차 원천 문서를 확인하게 하며, 멈춘 작업자는 취소하고 Simplified Technical English와 2문장 요약, 미해결 절로 합성한다. 문서에 따르면 Gemini 4 블라인드 평가 수백 건에서 90% 이상 선호됐다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `gemini-frontend-design`(`SKILL.md` 245줄, 15,982바이트, 앞머리 160자, 스크립트 0개): 서문 19줄 + 5개 섹션(§1 시각 방향·배색·타이포 62줄 25.3%, §2 첫 화면 형식 분기 60줄 24.5%, §3 맞춤 시각물·모션 29줄 11.8%, §4 금지 안티패턴·카피 34줄 13.9%, §5 납품 전 4대 체크리스트·시각 검수 41줄 16.7%). [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `gemini-frontend-design` 정량 제약과 예외: 따뜻한 베이지·테라코타와 어두운 슬레이트·보라 네온 반사 차단(명시 요청 예외), 서체 최대 2종(`tabular-nums`, 코드·문서·터미널만 고정폭 예외), 본문 3크기(밀집 대시보드·다열 표만 4단계 허용, 히어로 `<h1>`·브랜드 워드마크 면제), 첫 화면 `13px`(`0.8125rem`) 미만 금지, 본문 줄 폭 `<= 65ch`, 보조 텍스트 WCAG AA `4.5:1`, 강조색 1종, 전환 `140ms–240ms` ease-out(`ease-in`·`transition: all` 금지), `prefers-reduced-motion` 준수. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `gemini-frontend-design` 첫 화면·장식·카피 금지: 뉴스·블로그·대시보드·문서·검색·도구·이력서는 `100vh` 마케팅 히어로 생략, 히어로 허용 페이지는 좌우 50/50 분할·하단 3–4열 KPI 막대 금지·보조 문구 `<= 25`단어·주 CTA 최대 1개·4종 공간 해법(중앙 대형 H1+와이드 무대, `100dvh` 풀블리드, Z축 전경 가림, 벽면 포스터·대각 구도) 제시. `.eyebrow` 키커, 비대화형 배지·칩(둥근·사각 모두, 데이터 표 상태 셀만 예외), 카드 중첩, 버튼 벽(세그먼트·탭·라디오 대체), `01`·로마 숫자 접두사, 가짜 `LIVE`·`SCROLL`, 원시 스펙 제목(혜택 우선), `<br><em>` 분할, 줄표(`—`, 사용자 원문 예외) 금지([[ai-slop]]). 문서에 따르면 무스킬 대비 67%, 인기 서드파티 프론트엔드 스킬 대비 75% 선호됐다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `research-visuals`(`SKILL.md` 30줄, `references/nano-banana-3.md` 167줄, `scripts/nb3.py` 161줄): 텍스트 전용 요청에는 그림 0개, 표는 마크다운·네이티브 HTML 유지, 정량 차트와 무키 폴백은 단독 HTML+인라인 CSS/SVG(`#FFFFFF` 바탕, `#111111` 본문, `#575B5F` 보조, `#D8DCE0` 구분선, `tabular-nums`, 카드·그림자·키커 제거)를 헤드리스 Chrome 2배율(`960x640`)로 찍는다. 문서에 따르면 40개 주제 양방향 블라인드 평가(80회)에서 Mermaid 단독 대비 78승(97.5%, 스왑 쌍 38-0-2), 이전 57줄 버전 대비 54-17-7을 기록했고 DeepSearchQA 부분집합 5/5와 텍스트 전용 요청 그림 0개를 유지했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `nano-banana-parallax`(`SKILL.md` 459줄, `references/prompt-recipes.md` 138줄, `layer_pipeline.mjs` 743줄, `qa_capture.mjs` 358줄): `3840x2160` 4K 기준 3평면(`z-scene` + `z-mid` + `z-near`), `p = 0`에서 상단 헤더 숨김과 Z축에 끼운 대형 표지 제목, 한 방향 물리 전환(기둥·대칭 문 닫힘 뒤 장면 교체), 고정 무대(`position: fixed; inset: 0`)와 `16:9` 오버스캔 컨테이너, 활성 4K 텍스처 6개 이하 유지를 규정한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Observed results

- `export-base` 실측(1회): `3840x2160` 합성 풍경 PNG(178KB)를 불투명 4K WebP(195KB)로 내보내는 데 0.27초가 걸렸다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `clean-rgba` 실측(1회): `boxSum2d` 2차원 누적합(`windowRadius=12`, `25x25` 창, `minNeighbors=80`)이 0.33초 만에 상단 투명 하늘에 심은 `3x3` 알파 잔점 240곳(2,160화소)을 0화소로 제거했고, `alpha=0`인 화소 6,503,161개 전부의 숨은 RGB를 `(255, 255, 255)`에서 `--bleed 18,30,42`로 치환해 17KB WebP(`exact: true`, `alphaQuality: 100`)로 저장했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `clean-rgba` 대칭 분할과 `inspect-alpha` 실측(1회): `--split-left`와 `--split-right`가 좌우 25% 셔터를 각각 15KB 4K WebP로 나눴고, `inspect-alpha`는 우하단 컷아웃에 `anchored outer borders: right, bottom`(`transparent=78.4%`)을, 외곽 4화소에 닿지 않는 중앙 사각형에 `anchored outer borders: NONE (warning: floating island!)`를 정확히 출력했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `qa_capture.mjs` 결함 주입 실행(1회, 12.16초, exit 1): `?bug=1`로 어두운 숲 수평선을 높이 46% 부근에 두고 돌리자 `1366x768`(`p=0.35`) 첫 문단이 전체 중앙값 `9.43:1`인데도 `worst-subcell 1.20:1 < 3.82:1`과 `last-line(bot-30%) 1.14:1 < 3.82:1`로 탈락했고, 회청색 보조 문단(`#6d8092`)도 `median 3.18:1 < 4.50:1`로 잡혔다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 안티앨리어싱 `bg_std` 오탐 발견과 해결(1회): 수평선을 66% 아래로 내린 뒤에도 단색 하늘 위 `a: Nordkapp Lab`(`109x20`, 2,180화소, `med=15.11:1`)가 `bg_std=0.26 > 0.20`으로 실패했다. `patchBgStats`가 글자색과 RGB 거리 `38` 이하인 획 중심 468화소만 마스킹해 중간 회색 안티앨리어싱 화소 372개(17.1%)가 배경 표본에 남은 탓이었다. `padding: 8px 14px; margin: -8px -14px`로 시각 위치 변화 없이 하늘 표본을 넓히자 `bg_std=0.17`로 내려가 3차 실행(11.20초)에서 데스크톱 감사 6/6 통과, 전환 경계(`pre`, `start`, `25%`, `50%`, `95%`)와 모바일·`reducedMotion` 포함 17장 캡처, 오류 0건(exit 0)을 기록했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- Kestrel One 동일 브리프 A/B 렌더링 및 `check-contrast` 실측(1회): 일반 AI 안티패턴 기준선(A)은 서체 4종·하단 본문 8크기(`11–36px`)·최소 `10px`·히어로 36단어·CTA 3개·4열 KPI·장식 칩 9개·중첩 카드 3개·`transition: all` 4건·모바일 `390x844` 가로 넘침 `+145px`(`535px`)를 냈고, `check-contrast` 9개 영역에서 `<br><em>` 그라데이션 H1 하단(`2.51:1`), 보라 CTA(`4.38:1`), `#64748b` 보조 문구(`3.39:1`, `3.71:1`, `3.07:1`) 5건이 탈락했다(4/9 PASS). 규칙 엄격 적용(B)은 서체 1종+`tabular-nums`·본문 3크기(`14·17·28px`)·최소 `14px`·히어로 19단어·주 CTA 1개·장식 0건·모바일 넘침 `0px`·`check-contrast` 9/9 PASS(최저 `7.09:1`, 최고 `16.37:1`, `bg_std <= 0.15`)를 기록했다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `nb3.py` 입력 검증 확인: 빈 `HOME`에서 `GEMINI_API_KEY`가 없으면 네트워크 연결 없이 즉시 `GEMINI_API_KEY is not set`으로 종료하며, 네트워크 호출 전에 `--ratio 16:10`(`Unsupported ratio '16:10'`), `upscale --size 1K`, PNG가 아닌 `--mask`를 모두 차단했다. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Limits and gotchas

- `gemini-frontend-design`은 전용 린터가 없는 순수 마크다운(16KB)이므로 에이전트가 §5 시각 검수를 건너뛰면 `390px` 넘침이나 대비 결함을 놓칠 수 있다. 한국어 페이지에는 `word-break: keep-all`과 한글 지원 서체 지침을 덧붙여야 한다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- 2배율(`deviceScaleFactor: 2`) 캡처 이미지에 `layer_pipeline.mjs check-contrast`를 단독 실행할 때 박스 좌표만 2배 물리 픽셀로 넘기고 `--region` 글자 크기는 CSS 픽셀로 넘겨야 한다. 글자 크기까지 2배(`28px`·`30px`)로 넘기면 WCAG 대형 텍스트 완화(`3.0:1`)가 걸려 `3.07:1`–`3.71:1` 본문 대비 실패가 조용히 통과한다. [source: 2026-12-24-demolab | as-of: 2026-12-25]
- 패딩이 없는 인라인 텍스트나 둥근 테두리 버튼(어두운 전경 모서리 노출)은 `medRatio`가 12~15대 1이어도 `bg_std > 0.20`으로 실패한다([[cautions-low-3]] 564번). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `qa_capture.mjs`는 페이지가 `?screenshot=1`과 `?p=<0..1>`을 받아 이미지 로드와 글꼴 준비 뒤 `document.body.id = "screenshot-ready"`를 붙여야 동작하며, 없으면 기본 25초 타임아웃으로 실패한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `nb3.py`와 `layer_pipeline.mjs generate`는 `https://generativelanguage.googleapis.com/v1beta/interactions`(`Api-Revision: 2026-05-20`, 기본 모델 `gemini-nano-banana-3`) 전용이라 다른 생성 모델과 호환되지 않는다. [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Security and privacy

- `nano-banana-parallax/scripts/package.json` 자체에는 `preinstall`·`install`·`postinstall` 스크립트가 없고, 잠금 파일 76개 패키지 중 `protobufjs` 하나만 설치 스크립트를 가지며 `--ignore-scripts`로 막아도 모든 기능이 정상 동작한다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 텔레메트리나 업데이트 확인 요청이 없으며, `layer_pipeline.mjs`와 `nb3.py`는 환경 변수(`GEMINI_API_KEY`, `GOOGLE_API_KEY`)만 읽고 사용자 홈 폴더의 인증 파일을 탐색하지 않는다. 생성된 정적 사이트 번들에는 런타임 API 호출이나 키가 남지 않는다. [source: 2026-12-24-demolab | as-of: 2026-12-24]
- `SKILL.md`의 `npx playwright install chromium` 안내를 그대로 실행하면 기존 공용 브라우저 캐시에 영향을 줄 수 있으므로 `PLAYWRIGHT_BROWSERS_PATH` 재사용을 권한다([[cautions-low-3]] 563번). [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Use cases

- 스크롤 스토리텔링·브랜드 출시 페이지에 `?p=`와 `#screenshot-ready` 훅을 넣어 `1440x900`·`1366x768` 마지막 줄 대비와 장면 전환 직전 깜빡임을 배포 전에 자동 검사한다(직접 실행). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 외부 누끼 도구나 디자이너에게 받은 4K 투명 PNG를 `clean-rgba`와 `inspect-alpha`로 정제해 잔점과 하얀 테두리 번짐 없는 경량 WebP를 만들고 외곽 밀착 여부를 수치로 검수한다(직접 실행). [source: 2026-12-24-demolab | as-of: 2026-12-24]
- 코딩 에이전트가 만드는 웹 화면의 서체·글자 크기 난립과 50/50 분할 히어로·보라 네온 반사를 가볍게 막기 위해 `gemini-frontend-design/SKILL.md`(16KB)만 프로젝트에 추가하고 Playwright `390x844` 캡처나 `check-contrast`와 결합한다(동일 브리프 수동 A/B 렌더링·픽셀 대비 감사 확인, Gemini 4 실모델 자동 생성 A/B는 미실행). [source: 2026-12-24-demolab | as-of: 2026-12-25]
- `research-visuals`의 코드 폴백 규격(`#FFFFFF` 바탕, 인라인 SVG, `tabular-nums`, 2배율 크로미움 캡처)으로 외부 차트 라이브러리 없는 보고서 차트를 만든다(직접 렌더링 확인, 컷아웃 생성은 키 필요). [source: 2026-12-24-demolab | as-of: 2026-12-24]

## Related

- [[ai-slop]] — `gemini-frontend-design`의 정량 디자인 금지 규칙과 [[impeccable]], [[hallmark]], [[anthropic-skills]], [[taste-skill]]의 상투성 정의 비교.
- [[impeccable]] — 캡처 훅 없이 기존 웹 페이지의 상투적 패턴 31개와 품질 규칙 31개를 검사하는 도구.
- [[hallmark]] — 새 마케팅 페이지를 지을 때 Floor 16개와 `sloplint` 105개 게이트를 거는 디자인 스킬.
- [[anthropic-skills]] — 모델 회사 공식 스킬 묶음 선례(`frontend-design` 9.4KB, `webapp-testing`).
- [[taste-skill]] — 회사·가게 랜딩용 39MB 키트와 `Stop` 훅 게이트(카페 100분·관리자 `FAIL 26`) 대 `gemini-frontend-design` 16KB 경량 지침·대시보드 히어로 생략 비교.
- [[ui-ux-pro-max]] — BM25 CSV 디자인 검색 DB(3.8–10MB, 지정 리테마 안정·넓은 요청 452줄 팽창)와 비교.
- [[openai-skills]] — OpenAI의 Codex용 공식 스킬 카탈로그.
- [[playwright-test]] — `qa_capture.mjs`가 의존하는 Playwright 브라우저 엔진과 공용 캐시 주의점.
- [[diagram-design]] — 단독 HTML+인라인 SVG로 정적 다이어그램을 그리는 스킬(`research-visuals` 코드 폴백과 같은 결).
