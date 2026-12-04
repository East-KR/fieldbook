---
name: ui-ux-pro-max
description: UI UX Pro Max(nextlevelbuilder/ui-ux-pro-max-skill). 스타일·팔레트·글꼴 짝·UX 지침을 CSV로 담고 BM25 검색 스크립트(search.py)와 디자인 시스템 생성기(--design-system)로 에이전트가 찾아 쓰게 하는 디자인 스킬과, ClaudeKit 계열 보조 스킬 6개(ui-styling, design-system, design, brand, banner-design, slides). 같은 관리자 화면 과제에서 스킬 없음·frontend-design과 비교한 결과, 생성기 추천이 관리자 화면에서 빗나간 방식(랜딩 패턴, IoT 매칭, 한글 없는 Fira, Google Fonts), README retheme 프롬프트 결과, 설치 경로별 판 차이(skills CLI vs npm uipro 2.15.0), design 스크립트의 .env 키 읽기를 볼 때 읽는다.
aliases: ["UI UX Pro Max", "UI/UX Pro Max", "ui-ux-pro-max-skill", "nextlevelbuilder/ui-ux-pro-max-skill", "ui-ux-pro-max-cli", "uipro", "uipro init", "search.py --design-system", "uupm", "uupm.cc", "유아이 유엑스 프로 맥스", "디자인 인텔리전스 스킬"]
metadata:
  type: agent-skill
  repo: nextlevelbuilder/ui-ux-pro-max-skill
  homepage: https://uupm.cc
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 디자인 시스템, 디자인 QA, 접근성]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-ui-ux-pro-max, 2026-12-04-axe-core]
  goals: [ui-design]
  use_when: "스타일 이름과 「구조·동작은 그대로, 토큰만」을 정해 준 retheme 요청(구조를 지키고 팔레트·간격 토큰만 옮겼고 390px 넘침이 없었다). 리뷰 지적의 근거를 `--domain ux` 영어 짧은 질의로 찾을 때."
  avoid_when: "「보기 좋게」 같은 넓은 요청(UX 지침이 기능 요구로 바뀌어 같은 과제 다섯 세션 중 가장 큰 diff, 코드 452줄, 범위를 지키려면 anthropic-skills frontend-design). 관리자 화면에 생성기 추천을 그대로 쓸 때(네 번 모두 랜딩 패턴, IoT 색, 한글 없는 Fira). 한국어 질의(0건)."
  install_risk: medium
  cost: "skills CLI 7개 1.98초·10MB, 관리자 과제 428.8초·131,086토큰·코드 452줄 대 스킬 없음 287.7초·77,096토큰·282줄, retheme 394.2초·117,286토큰(각 1회)"
  evidence: one-run
---

## Current picture

- 주 스킬 `ui-ux-pro-max`(SKILL.md 17,960바이트, 243줄)와 CSV 13개 + 스택 CSV 23개, BM25 검색 스크립트 `scripts/search.py`(표준 라이브러리 Python, 네트워크 없음)로 된 디자인 스킬이다. 스타일 80개(활성 51), 제품별 팔레트 194개, 글꼴 짝 74개, UX 지침 141개, 차트 25종, 랜딩 패턴 34개, Google Fonts 1,934개를 담는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 레포에는 `author: claudekit` 보조 스킬 6개(`ui-styling`, `design-system`, `design`, `brand`, `banner-design`, `slides`)가 함께 있고, skills CLI로 7개 모두 설치하면 파일 281개, 10MB다. 일곱 설명 합계 2,684바이트. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 디자인 시스템 생성기(`--design-system`)는 관리자 화면 질의 네 번 모두 랜딩 페이지 패턴을 냈고, `admin dashboard data table`은 제품 표 1위 "Smart Home/IoT Dashboard"에 묶여 Glassmorphism·어두운 바탕(#0F172A)·Fira Code/Fira Sans를 추천했다. 한국어 질의는 0건이다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 같은 관리자 과제(같은 모델 하위 세션 1회, 흉내): 세션은 검색 14번 뒤 생성기 추천을 버리고 접근성 규칙만 적용했다. 결과는 스킬 없음과 닮은 카드·배지·필터·확인 창 화면으로 +517/−46줄(코드 452줄, 파일 5개 중 새 3개), 428.8초, 131,086토큰이었다(스킬 없음 +322줄, frontend-design +187줄). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 같은 390px 가로 밀림 버그가 세 번째로 났다(scrollWidth 681). 원인도 같다: `th` 안 `span.sr-only`(absolute)가 `overflow-x:auto` 상자를 빠져나감, `.table-wrap{position:relative}`로 390. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- README retheme 프롬프트(Target style: Data-Dense Dashboard)를 준 세션은 구조·동작을 그대로 두고 팔레트(#1E40AF, #F8FAFC)와 2~32px 간격 토큰만 옮겼다. +277/−39줄(App.jsx +23/−21), 390px 넘침 없음, 394.2초, 117,286토큰. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[impeccable]] 탐지기는 두 결과 모두 1280px·390px 0건이었다. 외부 요청도 0(에이전트가 생성기의 Google Fonts `@import`를 넣지 않음). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 주의: `design` 스킬 스크립트가 `~/.claude/skills/.env`, `~/.claude/.env`에서 이미지 API 키를 읽어 Gemini·Atlas Cloud·MuAPI·UberLLM으로 보낸다. `uipro update`는 묻지 않고 `npm install -g`를 실행한다. 검색 스크립트와 CLI에는 텔레메트리가 없다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, Install paths, How to run, Search results on admin queries, Same bench comparison, Retheme prompt, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 넓은 요청에서는 범위가 가장 많이 늘었다: 같은 관리자 과제에서 세션은 생성기 추천을 버리고 접근성 규칙만 썼는데도 검색으로 받은 UX 지침(확인 창, 빈 결과, 정렬)이 기능 추가로 이어져 다섯 세션 중 가장 큰 diff(+517/−46, 코드 452줄, 파일 5개)를 냈고 모양은 스킬 없음과 닮았다. 기능을 덜 붙인 [[anthropic-skills]] frontend-design(167줄)과 반대쪽이다(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) 스타일과 범위를 정해 주면 쓸 만하다: README retheme 프롬프트에 `Data-Dense Dashboard`를 준 세션은 구조·동작을 두고 팔레트·2~32px 간격 토큰만 옮겼으며(App.jsx +23/−21) 390px 넘침이 없었고 원본 금액 정렬 버그도 고쳤다(1회). 첫 생성기 결과는 또 Glassmorphism·랜딩 패턴이라 질의를 좁혀야 했다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (판정) 규칙 데이터는 확인을 대신하지 못한다: 지침에 "No horizontal scroll"과 표 처리 규칙이 있었는데도 넓은 요청 세션은 같은 `.sr-only` 390px 넘침(681)을 냈고 답장은 "375px에서 어떻게 보이는지 봐 주세요"로 넘겼다. [[impeccable]] 탐지기도 두 결과 모두 0건이었고, 넘침을 고친 것은 화면을 찍어 본 [[taste-skill]] 세션뿐이다. retheme 답장의 "행 36px"도 실측 45px였다(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 관리자·한국어 화면에서 생성기는 빗나간다: 관리자 질의 네 번 모두 랜딩 패턴을 냈고 `admin dashboard`는 Smart Home/IoT로 묶여 어두운 Glassmorphism·Fira를 추천했으며 한국어 질의는 0건이다. 결과마다 Google Fonts `@import`가 붙으니 그대로 넣지 않는다([[cautions-low-2]] 367번)(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (판정) install_risk medium(기준 2): 주 스킬의 `search.py`는 표준 라이브러리만 쓰고 네트워크가 없지만, npm CLI의 `uipro update`는 사람이 부르면 묻지 않고 `npm install -g`를 돌리고([[cautions-medium-2]] 147번), 함께 깔리는 `design` 스킬은 키가 있을 때 `~/.claude/.env` 등에서 이미지 API 키를 읽어 Gemini·Atlas Cloud·MuAPI·UberLLM으로 프롬프트를 보낸다(146번, 코드 기준). 키 파일이 스킬용 `.env`라 high의 다른 도구 키 차용으로는 보지 않았다(추정). 낮추는 법: skills CLI로 `--skill ui-ux-pro-max`만 프로젝트 범위에 넣고, `stack/` 예시의 `enableAllProjectMcpServers`·`@latest` MCP는 복사하지 않는다(366번). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (판정) 같은 과제에서 무거운 편이다: 428.8초·131,086토큰·도구 22회로 스킬 없음(287.7초·77,096토큰, 재설치 포함)의 약 1.5배·1.7배이고, 지침 약 57KB와 검색 결과 약 28KB를 읽었다. 함께 깔린 6개 설명도 늘 맥락에 오른다(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## What it is

- 설명: "An AI skill that provides design intelligence for building professional UI/UX across multiple platforms and frameworks." 2026-12-04 기준 별 158,226, 포크 16,664, MIT, 분석 커밋 eceaaca(2026-12-03). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `skill.json`·`.claude-plugin/plugin.json` 버전 2.15.0. npm `ui-ux-pro-max-cli`의 latest도 2.15.0(2026-08-13 게시)이지만 레포는 그 뒤 커밋이 쌓여 내용이 다르다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 대표 기능 `--design-system`: 제품·스타일·색·랜딩·글꼴을 함께 찾고 `ui-reasoning.csv` 규칙으로 "패턴 + 스타일 + 색 16개 + 글꼴 짝 + 효과 + 피할 것 + 납품 전 체크리스트"를 한 장으로 낸다. `--persist`(design-system/<slug>/MASTER.md, pages/), `--preview`(정적 HTML), `--tokens css|dtcg`, 다이얼 `--density`·`--variance`·`--motion`(1~10). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- SKILL.md의 질의 계약: 새 페이지는 `--design-system`, 특정 문제는 `--domain` 하나, 스택은 `--stack`; 의도 하나에 단어 2~5개; 비거나 엉뚱하면 한 번만 다시 찾고 "no verified match"를 밝힌다. 우선순위는 접근성 → 터치·상호작용 → 성능 → 스타일 선택 → 레이아웃·반응형 순. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `stack/` 폴더: 이 스킬(지식) + Anthropic frontend-design(취향) + Playwright·Chrome DevTools MCP(시각 피드백) + `design-review` 서브에이전트를 묶은 Claude Code 프로젝트 예시. 실행하지 않았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Skills

- `ui-ux-pro-max`: 17,960바이트, 87파일, 3.8MB. 참고 문서 `references/quick-reference.md`(27,369바이트), `references/pro-rules.md`(10,909바이트). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `ui-styling`: 10,945바이트, 98파일, 5.8MB. shadcn/ui + Tailwind, 캔버스 디자인. `canvas-fonts/` TTF 54개(5.5MB)와 Apache 2.0 `LICENSE.txt`. `scripts/shadcn_add.py`는 `npx shadcn@<버전> add`를 실행한다(package.json에 없으면 `2.3.0`). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `design-system`: 7,458바이트, 29파일. 3단 토큰, 슬라이드 생성. `design`: 14,850바이트, 41파일. 로고·CI·아이콘·배너·소셜 이미지(이미지 생성은 키 필요). `brand`: 3,926바이트, 18파일. `banner-design`: 7,071바이트, 2파일. `slides`: 1,720바이트, 6파일. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- README "프리미엄 버전" 설명(브랜드·로고·CI·배너·슬라이드)과 이름이 겹치는 스킬이 무료 레포에 있다. 두 판의 차이는 확인하지 못했다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Install paths

- README 경로 넷: 플러그인 마켓(`/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill`, `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`), `gh skill install nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max`, npm CLI `npm install -g ui-ux-pro-max-cli` + `uipro init --ai claude`("Recommended"), 그리고 skills CLI. 플러그인·전역 설치는 하지 않았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- skills CLI(1.9.1, 가짜 HOME, 텔레메트리 끔): `--skill '*'`로 7개, 파일 281개(10MB), 1.98초. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- npm `npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude`: 7개, 파일 172개(4.5MB). 주 SKILL.md 739줄(빠른 참조 포함), "79 searchable styles … 119 UX guidelines"로 레포보다 오래된 데이터. `--dry-run`은 `error: unknown option '--dry-run'`. 에이전트 선택지 19개 + `all`(README는 26개). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 레포 템플릿 기준 지원 에이전트 26개와 설치 위치: claude `.claude/skills/`, codex·antigravity·openclaw·universal `.agents/skills/`, copilot `.github/skills/`(전역 `~/.copilot`), kiro `.kiro/steering/`, amazonq `.amazonq/rules/ui-ux-pro-max.md` 등. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## How to run

- `python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "<질의>" --domain ux` (한 번 0.08초). `-I`로 돌려도 import가 된다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `search.py "admin dashboard data table" --design-system -p "Order Admin"`, `-f markdown`, `--preview --output-dir <dir>`, `--persist --tokens css --output-dir <dir>`. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 검색을 돌리면 스킬 폴더에 `scripts/__pycache__/`가 생겨 `git status`에 잡힌다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Search results on admin queries

- `"관리자 대시보드, 표 중심"`: `Found: 0 results`. 데이터와 `core.py`에 한글이 거의 없고(ux-guidelines.csv 한 곳), 별칭은 아랍어·중국어(`管理后台`)·일본어(`管理画面`)만 있다(2026-12-03 커밋 #630). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `admin dashboard data table` / `order management admin panel` → Real-Time / Operations Landing, Glassmorphism, #0F172A, Fira Code/Fira Sans. `internal operations dashboard` → Hero + Features + CTA, Minimalism & Swiss Style, #F8FAFC. `ecommerce order admin back office` → Feature-Rich Showcase, Vibrant & Block-based, Rubik/Nunito Sans. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 패턴 칸은 늘 랜딩 패턴이다. 못 찾으면 기본값 "Hero + Features + CTA"(`design_system.py`). 결과마다 Google Fonts `@import`가 붙는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `--domain product "admin dashboard"` 1위는 Smart Home/IoT Dashboard(Glassmorphism + Dark Mode (OLED)). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 좁은 `--domain ux`는 쓸 만했다: `data table sort filter` → "Table Handling"(overflow-x-auto), `confirm destructive action` → "Confirmation Dialogs". `"table" --stack react`는 0건(`Closest known terms: stable, tab`). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `--preview` HTML은 Google Fonts를 `<link>`로 불러온다. [[impeccable]] 탐지기는 미리보기에서 `kicker-above-heading` 등 5건을 잡았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Same bench comparison

- 방법: 공통 예제 order-admin 복사본에 skills CLI로 7개 설치, 같은 모델 general-purpose 하위 세션에 세션 규칙 + 스킬 7개 이름·설명 + "맞으면 SKILL.md를 먼저 읽고 따른다" + "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요." 실제 Claude Code 런타임이 아니라 흉내. 1회. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 세션은 `ui-ux-pro-max`만 읽고 검색 14번(`--design-system` 1, `--domain ux` 9, product 2, color 1, react 1), `quick-reference.md`·`pro-rules.md`를 통째로 읽었다. 도구 결과 기준 지침 약 57KB, 검색 결과 약 28KB. 다른 스킬·플러그인 호출 없음, 프로젝트 밖 파일 없음. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 답장: "디자인 시스템 추천은 이 화면과 맞지 않아 쓰지 않았습니다. 어두운 IoT 색상표, 랜딩 페이지 구성, 한글이 없는 Fira 폰트였습니다." [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 추가한 것: 상태별 건수 카드 5개(필터), 주문번호 검색, 조건 초기화, 주문일·금액 정렬(기본 최신순, `aria-sort`), 색 점 배지, 확인 창(`<dialog>`, 첫 포커스 "주문 유지", Esc 뒤 포커스 복귀 확인), 4초 알림, 빈 결과 안내, 입력칸 테두리 #c9c9d0(1.65:1) → #8c8c95(3.33:1). 금액 `₩` 표기와 글꼴은 유지. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 숫자(스킬 없음 / frontend-design / ui-ux-pro-max): 추가 줄 322 / 187 / 517, 코드 282 / 167 / 452, 파일 4 / 2 / 5, 빌드 CSS 5.70 / 3.43 / 8.59 kB, 시간 287.7 / 175.8 / 428.8초, 도구 13 / 11 / 22회, 토큰 77,096 / 66,827 / 131,086, 390px 페이지 폭 573 / 684 / 681. 기준선 두 세션 시간에는 node_modules 재설치 구간(17.3초, 22.4초)이 들어 있다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 행 높이(1280px): 원본 52px(버튼 없는 행 40), ui-ux-pro-max 69px, retheme 45px. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- SKILL.md는 "does not … authorize unrelated changes"라고 하지만, 검색으로 받은 UX 지침(확인 창, 빈 결과, 정렬 표시)이 기능 추가로 이어졌다. 바뀐 동작은 답장에 "확인해 주셨으면 하는 동작 변경"으로 따로 적었다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 결과의 상태 타일 버튼 5개가 [[axe-core]] `label-content-name-mismatch`(2.5.3)로 나왔다: 보이는 "전체"·"10"과 `aria-label="전체 10건"`. 음성 입력으로는 확인하지 않았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Retheme prompt

- README "Apply a theme to an existing app" 프롬프트에서 스타일만 `Data-Dense Dashboard`로 바꿔 새 복사본·새 하위 세션에 줬다(1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 첫 `--design-system`은 또 Glassmorphism·랜딩 패턴이었고, 세션이 `"data-dense dashboard admin data table"`로 좁혀 Data-Dense Dashboard·#1E40AF·#F8FAFC·2~32px 간격을 썼다. 패턴 칸 "Enterprise Gateway(Contact Sales + Login)"는 무시했다. 검색 13번, React 스택 검색 2번 모두 0건. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 글꼴은 `"korean dashboard sans" --domain typography`로 찾은 Noto Sans KR을 기존 목록 뒤에 대비용으로만 넣었다(웹 글꼴 다운로드 없음). 팔레트 빨강 #DC2626은 연한 배경에서 4.41:1이라 #B91C1C로 바꿨다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 결과: App.jsx +23/−21(표를 스크롤 상자로 감쌈, 금액 머리 오른쪽 정렬), styles.css +254/−18(토큰 블록), 새 의존성 0, CSS 6.18 kB. 검색·취소 동작은 원본과 같고 390px 페이지 폭 390. 원본 버그(`.orders td`가 `.num`을 이겨 금액 왼쪽 정렬)도 고쳤다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 답장의 "행 36px"는 headless 실측 45px와 달랐다. 빈 머리 칸, 같은 이름의 취소 버튼, 건수 알림 없음은 범위 밖이라 남겼다고 적었다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Limits and gotchas

- 생성기는 랜딩 페이지 중심이라 관리자 화면에서는 패턴 칸을 걸러야 하고, 질의 단어 하나에 스타일·바탕색이 크게 바뀐다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 한국어 질의 0건, 추천 글꼴 대부분 한글 없음, 결과마다 Google Fonts `@import`. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 넓은 요청("보기 좋게")에서는 diff가 가장 컸고 390px 넘침을 막지 못했다. 스타일을 정한 retheme 요청에서는 범위를 지켰다(각 1회). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- npm "권장" 경로는 레포보다 오래된 판을 깐다. README가 npm 릴리스보다 앞서 있다(`--dry-run`, 에이전트 26개). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 7개가 함께 깔려 화면 작업에 안 쓰는 6개 설명도 늘 맥락에 오른다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Security and privacy

- npm 패키지에 설치 스크립트 없음. `uipro init`은 번들 템플릿으로 쓰고 네트워크를 쓰지 않는다. `versions`·`update`만 `api.github.com`을 부른다. 텔레메트리·분석 코드 없음. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `uipro update`는 새 릴리스가 있으면 묻지 않고 `npm install -g ui-ux-pro-max-cli@<버전>`을 실행한다(`execFileSync`). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `design/scripts/{logo,icon,cip}/generate.py`는 스킬 폴더 `.env`, `~/.claude/skills/.env`, `~/.claude/.env`를 읽어 `GEMINI_API_KEY`·`GOOGLE_API_KEY`·`ATLASCLOUD_API_KEY`·`MUAPI_API_KEY`·`UBERLLM_API_KEY`를 환경에 넣고, 프롬프트를 Google Gemini, `api.atlascloud.ai`, `api.muapi.ai`, `api.uberllm.dev`로 보낸다. 키가 필요해 실행하지 않았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- `stack/.claude/settings.json`: `"enableAllProjectMcpServers": true`, 허용 목록에 `Read(//home/**)`. `stack/.mcp.json`: `@playwright/mcp@latest`, `chrome-devtools-mcp@latest`, `shadcn@latest`(버전 고정 없음). `stack/scripts/setup.sh`는 `npm install`, `npx playwright install chromium`, `npx --yes ui-ux-pro-max-cli init --ai claude`를 실행한다. 실행하지 않았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Use cases

- (해 봄) 스타일 이름을 정하고 "구조·동작은 그대로, 토큰만"을 적은 retheme 요청: 기존 CSS를 토큰으로 정리하며 팔레트·간격을 바꿨다. 현대화 to-be 화면의 하드코딩 색 정리에 맞다. 결과는 좁은 폭에서 렌더링해 확인. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (해 봄) 디자인 리뷰 지적의 근거 찾기: `--domain ux` 영어 짧은 질의로 Do/Don't와 심각도를 붙인다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (아이디어) 랜딩·마케팅 시안: `--preview`로 후보를 만들어 사람이 고르고 `--persist`로 MASTER.md를 남겨 에이전트에게 준다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (아이디어) 규칙·근거는 이 스킬, 절제는 frontend-design([[anthropic-skills]]), 검사는 [[impeccable]] 탐지기와 headless 확인으로 나누기. 함께 켠 효과는 확인하지 않았다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## Related

- [[anthropic-skills]] — 같은 과제의 frontend-design 결과(+187줄, 기능 덜 붙임). 이 스킬은 반대로 가장 컸다(+517줄). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[impeccable]], [[hallmark]], [[ai-slop]] — 결과를 규칙으로 검사하는 도구들. 이 스킬은 고르는 쪽(스타일·팔레트·글꼴·UX 규칙)을 표로 주고 검사기는 없다. Hallmark처럼 한국어를 다루지 않는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[design-systems]] — `--tokens css|dtcg`, MASTER.md + pages 덮어쓰기 구조. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[llm-evals]] — 설치 경로별 판 차이, 하위 세션 흉내 비교. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
