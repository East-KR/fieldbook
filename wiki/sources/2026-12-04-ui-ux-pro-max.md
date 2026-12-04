---
name: 2026-12-04-ui-ux-pro-max
description: "원문 글: 디자인 데이터베이스 스킬 UI UX Pro Max, 관리자 표 화면에서는 추천보다 규칙이 남았어요. UI UX Pro Max는 UI 스타일, 색 팔레트, 글꼴 짝, UX 지침을 CSV 표로 묶고 에이전트가 검색 스크립트로 찾아 쓰게 하는 에이전트 스킬이에요. 같은 레포에 브랜드·로고·배너·슬라이드용 보조 스킬 여섯 개도 들어 있어요."
metadata:
  type: "article"
  title: "디자인 데이터베이스 스킬 UI UX Pro Max, 관리자 표 화면에서는 추천보다 규칙이 남았어요"
  date: "2026-12-04"
  repo: "nextlevelbuilder/ui-ux-pro-max-skill"
  tags: ["AI×FE", "에이전트 스킬", "디자인 시스템", "디자인 QA", "접근성"]
  reading_minutes: 21
  byline: "2026년 12월 4일 읽는 데 21분 github.com/nextlevelbuilder/ui-ux-pro-max-skill v2.15.0 · 커밋 eceaaca (2026-12-03)"
  human_page: "../../site/2026-12-04-ui-ux-pro-max.html"
---

# 디자인 데이터베이스 스킬 UI UX Pro Max, 관리자 표 화면에서는 추천보다 규칙이 남았어요

UI UX Pro Max는 UI 스타일, 색 팔레트, 글꼴 짝, UX 지침을 CSV 표로 묶고 에이전트가 검색 스크립트로 찾아 쓰게 하는 에이전트 스킬이에요. 같은 레포에 브랜드·로고·배너·슬라이드용 보조 스킬 여섯 개도 들어 있어요.

## 세 줄 요약

- 본체는 스타일 80개, 제품별 팔레트 194개, 글꼴 짝 74개, UX 지침 141개를 담은 CSV와, 그것을 BM25로 찾는 Python 스크립트(표준 라이브러리만 씀)예요. 질의 하나로 "패턴·스타일·색·글꼴·피할 것·체크리스트"를 묶어 주는 디자인 시스템 생성기가 대표 기능이에요. 설치 CLI와 검색 스크립트에는 텔레메트리가 없고, 검색은 로컬에서만 돌아요.
- 공통 예제(React 주문 조회 화면)를 "관리자용으로 보기 좋게 다듬어 주세요"로 맡겼더니, 에이전트는 검색을 열네 번 하고도 생성기 추천(어두운 IoT 팔레트, 랜딩 페이지 구조, 한글 없는 Fira 글꼴)을 버리고 접근성 규칙만 가져왔어요. 결과는 스킬 없는 세션과 닮은 카드·배지·필터 화면에 확인 창까지 붙어 추가 517줄로 가장 컸고, 폰 폭 390px에서 페이지가 옆으로 밀리는 같은 버그도 났어요. README 예시처럼 스타일 이름(Data-Dense Dashboard)을 정해 주자 동작은 그대로 두고 팔레트와 간격 토큰만 바꿔 버그 없이 끝냈어요.
- 대비, 터치 크기, 표 넘침 같은 근거를 표에서 찾아 쓰고 싶은 FE 개발자에게 맞아요. 스타일을 먼저 정해 주면 잘 따르고, "예쁘게" 한마디만 주면 기능이 붙기 쉬워요. 한국어로 검색하면 0건이라 영어로 찾아야 해요.

코딩 에이전트에게 화면을 "보기 좋게" 해 달라고 하면 대개 비슷한 결과가 나와요. 회색 바탕에 둥근 흰 카드, 색 점이 붙은 배지, 알약 모양 필터 같은 것들이에요. 이번 스킬 묶음 글들에서는 같은 주문 조회 화면과 같은 요청으로 "스킬 없음"과 Anthropic의 frontend-design 스킬을 이미 비교해 뒀어요. 스킬 없는 쪽은 기능을 잔뜩 붙였고, frontend-design 쪽은 기능을 덜 붙이고 강조 하나만 얹었어요.

UI UX Pro Max는 접근 방법이 달라요. "취향"을 글로 설득하는 대신, 스타일·색·글꼴·UX 규칙을 데이터베이스로 만들고 에이전트가 검색해서 근거를 찾게 해요. GitHub 별이 15만 8천 개가 넘는(2026-12-04 기준 158,226개) 인기 레포인데, 표를 검색하는 방식이 실제 관리자 화면에서 무엇을 바꾸는지 같은 조건에서 보고 싶었어요.

그래서 검색 스크립트를 먼저 직접 돌려 보고, 같은 모델의 새 하위 세션에 스킬을 주고 두 가지 요청을 맡겼어요. 하나는 앞선 글들과 같은 "관리자용으로 보기 좋게"이고, 다른 하나는 README가 권하는 "스타일을 정해서 기존 앱 테마 바꾸기" 프롬프트예요.

## 디자인 판단을 CSV와 검색 스크립트로 옮긴 스킬

본체는 `.claude/skills/ui-ux-pro-max/` 폴더예요. SKILL.md(17,960바이트, 243줄)는 에이전트에게 디자인 결정을 하기 전에 먼저 검색하라고 해요. 검색 대상은 같은 폴더의 CSV 열세 개와 스택별 CSV 스물세 개예요. 스타일 80개(활성 51개), 제품 유형 194개와 짝을 이루는 색 팔레트 194개, 글꼴 짝 74개, UX 지침 141개, 차트 25종, 랜딩 페이지 구조 34개, Google Fonts 1,934개, 아이콘 105개 같은 표가 들어 있어요. 검색은 `scripts/search.py`가 BM25로 하고, 표준 라이브러리만 쓰는 Python이라 따로 설치할 것이 없어요.

가장 앞에 내세우는 기능은 `--design-system`이에요. 질의 하나로 제품 유형, 스타일, 색, 랜딩 구조, 글꼴을 함께 찾고 `ui-reasoning.csv`의 규칙으로 묶어서 "패턴 + 스타일 + 색 16개 + 글꼴 짝 + 효과 + 피할 것 + 납품 전 체크리스트"를 한 장으로 내줘요. `--persist`를 붙이면 `design-system/<프로젝트>/MASTER.md`로 저장하고, `--preview`는 정적 미리보기 HTML을, `--tokens css|dtcg`는 CSS 변수나 W3C 디자인 토큰 JSON을 만들어요. `--density`, `--variance`, `--motion`이라는 1~10 다이얼로 간격 표와 애니메이션 예시를 조절할 수도 있어요.

SKILL.md는 검색을 어떻게 쓸지도 정해 둬요. 새 페이지나 전체 방향이면 `--design-system`, 특정 문제면 `--domain` 하나, 스택이 정해졌으면 `--stack`을 쓰고, 질의는 의도 하나에 의미 있는 단어 2~5개로 짓고, 결과가 비거나 엉뚱하면 한 번만 다시 찾고, 그래도 없으면 "데이터베이스에서 찾지 못했다"고 밝히라고 해요. 규칙 우선순위는 접근성, 터치·상호작용, 성능, 스타일 선택, 레이아웃·반응형 순이에요. 자세한 규칙은 `references/quick-reference.md`(27,369바이트)와 `pro-rules.md`(10,909바이트)에 두고 필요할 때 읽게 해요.

*[그림] search.py "internal operations dashboard" --design-system --density 8 --preview가 만든 미리보기 HTML이에요. 색마다 대비 값과 AA/AAA 표시가 붙어요. 포트 없이 로컬 파일로 열어 headless Chromium으로 캡처했어요.*

레포에는 이 주 스킬 말고 스킬이 여섯 개 더 있어요. 머리말의 `author`가 모두 `claudekit`인 묶음이에요.

| 스킬 | SKILL.md | 파일 | 하는 일(설명과 본문 요지) |
| --- | --- | --- | --- |
| `ui-ux-pro-max` | 17,960바이트 | 87개, 3.8MB | 위에서 본 검색과 디자인 시스템 생성. |
| `ui-styling` | 10,945바이트 | 98개, 5.8MB | shadcn/ui와 Tailwind로 화면 짓기, 캔버스 포스터. `canvas-fonts/`에 TTF 글꼴 54개(5.5MB)와 Apache 2.0 `LICENSE.txt`가 들어 있어요. |
| `design-system` | 7,458바이트 | 29개 | 원시→의미→컴포넌트 3단 토큰, CSS 변수, 슬라이드 생성. |
| `design` | 14,850바이트 | 41개 | 로고(Gemini, Atlas Cloud, MuAPI, UberLLM), CI 패키지, 아이콘, 배너, 소셜 이미지. 이미지 생성은 API 키가 있어야 해요. |
| `brand` | 3,926바이트 | 18개 | 브랜드 목소리, 메시지 틀, 브랜드 색을 토큰으로 옮기는 스크립트. |
| `banner-design` | 7,071바이트 | 2개 | 소셜·광고·히어로 배너 아트 디렉션. |
| `slides` | 1,720바이트 | 6개 | Chart.js를 쓰는 HTML 발표 자료. |

일곱 스킬의 설명을 합하면 2,684바이트예요. 에이전트는 세션마다 이 설명을 보고 어떤 스킬을 읽을지 정하니까, 이만큼은 늘 맥락에 올라가요. README의 "프리미엄 버전" 설명에 브랜드·로고·CI·배너·슬라이드가 나오는데, 이름이 겹치는 스킬이 무료 레포에도 들어 있어요. 두 판이 어떻게 다른지는 공개 자료로 확인하지 못했어요. 레포에는 이 밖에 `stack/` 폴더가 있어요. 이 스킬(지식)에 Anthropic frontend-design(취향), Playwright·Chrome DevTools MCP(눈으로 확인)를 묶은 Claude Code 프로젝트 예시예요. 레포 스스로 "지식만으로는 모자라고, 취향과 시각 피드백이 따로 필요하다"고 보고 있는 셈이에요.

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3, Python 3.14.7)에서 했어요. 클론은 `repos/ui-ux-pro-max`(31MB, 커밋 eceaaca)에, 나머지는 모두 `work/ui-ux-pro-max` 안에 뒀어요. 플러그인 설치(`/plugin install`)와 전역 설치는 제 에이전트 설정을 바꾸므로 하지 않았어요. 앱을 띄울 때는 배정받은 포트 5241~5243만 썼어요.

### 설치: 같은 스킬인데 경로마다 판이 달라요

README가 안내하는 설치 방법은 넷이에요. Claude Code 플러그인 마켓, GitHub CLI(`gh skill install`), "권장"이라고 적힌 npm CLI(`npm install -g ui-ux-pro-max-cli` 뒤 `uipro init --ai claude`), 그리고 레포를 읽는 skills CLI예요. 공통 예제 앱 복사본에는 skills CLI로, 빈 폴더에는 npm CLI를 `npx`로 한 번씩 프로젝트 범위에 설치했어요. 둘 다 가짜 HOME에서 텔레메트리를 끄는 변수를 켜고 돌렸어요.

```
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill '*' -y
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude      # 빈 폴더에서, 같은 가짜 HOME
```

*실행 결과*

```
◇  Installed 7 skills ─────────────────╮
│  ✓ banner-design (copied)            │
│    → ./.claude/skills/banner-design  │
…
│  ✓ ui-ux-pro-max (copied)            │
│    → ./.claude/skills/ui-ux-pro-max  │
└  Done!  Review skills before use; they run with full agent permissions.

UI/UX Pro Max Installer
info Installing for: Claude Code (.claude/skills/)
✔ Generated from templates!
info Installed folders:
  + .claude
```

둘 다 일곱 스킬을 `.claude/skills/`에 넣었지만 내용이 달랐어요. skills CLI는 GitHub 최신 커밋을 가져와 파일 281개(10MB)를 썼고 1.98초 걸렸어요. npm의 최신판은 2026-08-13에 올라온 2.15.0이에요. 레포의 `skill.json`도 버전은 2.15.0이지만 그 뒤 커밋이 계속 쌓였어요. npm 판은 파일 172개(4.5MB)였고, 주 스킬 SKILL.md가 739줄에 "79 searchable styles, 192 product palettes, 119 UX guidelines"라고 적혀 있었어요. 레포 판은 243줄에 스타일 80개, 팔레트 194개, UX 지침 141개예요. npm 판에는 README에 적힌 `--dry-run` 옵션이 없었고(`error: unknown option '--dry-run'`), 고를 수 있는 에이전트도 19개와 `all`로 README의 26개보다 적었어요. README가 npm 릴리스보다 앞서 있으니, "권장" 경로로 설치하면 몇 달 전 데이터를 받게 돼요.

|  | skills CLI (커밋 eceaaca) | npm `uipro init` 2.15.0 |
| --- | --- | --- |
| 파일 / 크기 | 281개 / 10MB | 172개 / 4.5MB |
| 주 스킬 SKILL.md | 243줄(참고 문서를 필요할 때 읽음) | 739줄(빠른 참조를 본문에 넣음) |
| `ux-guidelines.csv` 줄 수 | 142(머리줄 포함) | 120 |
| `ui-styling` 파일 | 98개(캔버스 글꼴 포함) | 16개 |

설치 코드도 읽어 봤어요. npm 패키지에는 `preinstall`·`postinstall` 같은 설치 스크립트가 없어요. `init`은 패키지에 든 템플릿으로 파일을 만들고 네트워크를 쓰지 않아요. GitHub API(`api.github.com`)는 `versions`와 `update`만 불러요. 다만 `uipro update`는 새 릴리스가 있으면 묻지 않고 `npm install -g ui-ux-pro-max-cli@<버전>`을 실행해요. 텔레메트리나 분석 코드는 CLI와 검색 스크립트 어디에도 없었어요.

### 검색 스크립트에 "관리자 표 화면"을 물어보기

스킬이 에이전트에게 시키는 첫 단계가 검색이니, 에이전트보다 먼저 제가 직접 물어봤어요. 먼저 한국어 그대로 넣어 봤어요.

```
python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "관리자 대시보드, 표 중심"
```

*실행 결과*

```
## UI Pro Max Search Results
**Domain:** style (auto-detected) | **Query:** 관리자 대시보드, 표 중심
**Source:** styles.csv | **Found:** 0 results

No matches. This is not a match with an empty value -- the query did not hit the database. Retry with broader/different keywords before falling back to general defaults, and say explicitly that no database match was found if you do fall back.
```

0건이에요. 데이터와 `core.py`에는 한글이 거의 없어요(`ux-guidelines.csv`의 예시 한 군데뿐). 바로 전날 커밋이 중국어·일본어 별칭(`管理后台`, `管理画面` → "admin dashboard panel saas")을 넣었고 아랍어 별칭도 있지만 한국어 별칭은 없어요. 에이전트는 영어로 바꿔 검색하니 크게 문제 되지 않지만, 사람이 한국어로 바로 써 보면 빈손이에요. 글꼴 표에는 "Korean Modern"(Noto Sans KR) 한 줄이 있어요.

영어로 바꿔 디자인 시스템을 만들어 봤어요.

```
python3 -I .claude/skills/ui-ux-pro-max/scripts/search.py "admin dashboard data table" --design-system -p "Order Admin"
```

*실행 결과*

```
├─── PATTERN ───────────────────────────────────────────────
│  Name: Real-Time / Operations Landing
│     CTA: Primary CTA in nav + After metrics
│     Sections:
│       1. Hero (product + live preview or status)
│       2. Key metrics/indicators
│       3. How it works
│       4. CTA (Start trial / Contact)
├─── STYLE ─────────────────────────────────────────────────
│  Name: Glassmorphism
…
├─── COLORS ────────────────────────────────────────────────
│     Primary:           #1E293B    (--color-primary)
│     Accent/CTA:        #22C55E    (--color-accent)
│     Background:        #0F172A    (--color-background)
…
│     Notes: Dark tech + status green
├─── TYPOGRAPHY ────────────────────────────────────────────
│  Fira Code / Fira Sans
│     Best For: Dashboards, analytics, data visualization, admin panels
│     CSS Import: @import url('https://fonts.googleapis.com/css2?family=Fira+Code:wgh...
├─── KEY EFFECTS ───────────────────────────────────────────
│     Backdrop blur (10-20px), subtle border (1px solid rgba white 0.2), light
│     reflection, Z-depth
├─── AVOID ─────────────────────────────────────────────────
│     Slow updates + No automation
```

주문 관리 표 화면에 유리 효과(Glassmorphism), 어두운 남색 바탕, "히어로 → 지표 → 작동 방식 → 체험 신청" 구조의 랜딩 페이지 패턴이 나왔어요. 같은 질의로 `--preview`를 만들면 부제에 "Glassmorphism · Smart Home/IoT Dashboard"라고 적혀요. 제품 표에서 "admin dashboard"를 찾으면 1위가 스마트홈·IoT 대시보드라서, 그 제품의 추천(유리 효과 + OLED 다크)이 그대로 넘어온 거예요.

질의를 조금씩 바꾸면 방향이 크게 흔들렸어요.

| 질의 | 패턴 | 스타일 | 바탕 | 글꼴 |
| --- | --- | --- | --- | --- |
| `admin dashboard data table` | Real-Time / Operations Landing | Glassmorphism | #0F172A | Fira Code / Fira Sans |
| `order management admin panel` | Real-Time / Operations Landing | Glassmorphism | #0F172A | Fira Code / Fira Sans |
| `internal operations dashboard` | Hero + Features + CTA | Minimalism & Swiss Style | #F8FAFC | Fira Code / Fira Sans |
| `ecommerce order admin back office` | Feature-Rich Showcase | Vibrant & Block-based | #ECFDF5 | Rubik / Nunito Sans |

네 번 모두 "패턴"은 랜딩 페이지 구조였어요. 생성기가 랜딩 패턴 표에서 하나를 꼭 고르고, 못 찾으면 기본값 "Hero + Features + CTA"를 넣기 때문이에요(`design_system.py`). 관리자 화면에는 맞지 않는 칸이라 걸러 읽어야 해요. 글꼴은 대부분 Fira Code / Fira Sans였고, 결과마다 Google Fonts `@import` 줄이 붙어요. 그대로 붙이면 화면이 외부 글꼴 서버를 부르게 되고, Fira에는 한글 글리프도 없어요.

반면 한 가지 문제를 좁게 묻는 `--domain` 검색은 쓸 만했어요. `"data table sort filter" --domain ux`는 1위로 "Table Handling: Tables can overflow on mobile → Use horizontal scroll or card layout"을, `"confirm destructive action" --domain ux`는 "Confirmation Dialogs"를 돌려줬어요. 다만 `"table" --stack react`는 0건이었어요(`Closest known terms: stable, tab`). 에이전트가 넓혀 찾은 `"table list key filter" --stack react`도 key 규칙, 제네릭 컴포넌트, 입력 디바운스가 나왔고 표 UI 항목은 없었어요.

### 같은 과제를 스킬을 준 세션에 맡기기

이제 에이전트에게 맡겼어요. 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에 공통 세션 규칙(프로젝트 폴더 밖 금지, 브라우저·개발 서버 금지, 확인은 `npx vite build`), 설치된 일곱 스킬의 이름과 설명, "맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다"는 한 줄, 그리고 앞선 글들과 같은 요청 문장을 줬어요. Claude Code가 스킬 설명만 먼저 보여 주고 본문은 필요할 때 읽는 방식을 따라 한 거예요. 앞선 스킬 글들에서 배운 대로 "이 프로젝트 스킬만 쓴다", "확인용 스크립트도 프로젝트 안에만"도 넣었어요.

```
Request:
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션은 일곱 스킬 중 `ui-ux-pro-max`만 골라 SKILL.md를 읽었어요. 그다음 SKILL.md가 시킨 대로 `--design-system`을 다이얼과 함께 한 번 돌리고(`"admin order management dashboard internal" --density 8 --variance 2 --motion 2`), `--domain ux`로 표 정렬·취소 확인·빈 결과·색만으로 의미 전달·건수 알림·정렬 머리글·대화상자 포커스·숫자 정렬을, `--domain product`·`--domain color`·`--stack react`로 나머지를 찾았어요. 검색만 열네 번이었고, `quick-reference.md`와 `pro-rules.md`도 통째로 읽었어요. 도구 결과 기준으로 SKILL.md와 참고 문서 두 개가 약 57KB, 검색 결과가 약 28KB였어요. 다른 스킬이나 플러그인은 부르지 않았고, 프로젝트 밖에 쓴 파일도 없었어요.

재미있는 건 답장의 이 부분이에요.

> `ui-ux-pro-max` 스킬로 검색했지만 디자인 시스템 추천은 이 화면과 맞지 않아 쓰지 않았습니다. 어두운 IoT 색상표, 랜딩 페이지 구성, 한글이 없는 Fira 폰트였습니다. 업종(product) 검색도 다시 해 봤지만 맞는 결과가 없었습니다. 그래서 색과 폰트는 기존 파란색과 한글 폰트를 유지했고, 스킬의 기본 규칙만 적용했습니다. 글자 대비 4.5:1 이상, 색만으로 의미 전달 금지, 취소 전 확인, 결과 없음 안내, 정렬 상태 표시, 동작 줄이기 설정 반영이 그것입니다.

제가 직접 검색해서 본 문제(엉뚱한 제품 매칭, 랜딩 패턴, 한글 없는 글꼴)를 에이전트도 똑같이 알아보고 버렸어요. SKILL.md의 "결과를 검증하고, 맞지 않으면 기본 규칙으로 돌아가고 그렇다고 밝혀라"를 그대로 지킨 거예요. 남은 것은 데이터베이스가 아니라 우선순위 표의 접근성 규칙이었어요.

*[그림] 같은 요청을 받은 세 세션과 원본(1280px). 원본·스킬 없음·frontend-design은 anthropic-skills 글의 기준선 캡처이고, ui-ux-pro-max는 이번에 같은 스크립트(ab\_check.py)로 포트 5242에서 찍었어요.*

화면은 스킬 없는 세션과 많이 닮았어요. 회색 바탕 위 둥근 흰 패널, 색 점이 붙은 상태 배지, 상태별 건수로 거르는 필터(알약 대신 큰 카드 다섯 개), 주문번호 검색, 주문일·금액 정렬(기본 최신순), 취소 확인 창이 붙었어요. 다른 점은 표기를 지킨 쪽이에요. 스킬 없는 쪽은 금액을 `32,000원`으로 바꾸고 주문번호를 고정폭 글꼴로 바꿨지만, 이쪽은 `₩32,000`과 기존 글꼴을 그대로 뒀어요. 확인 창은 처음 포커스를 "주문 유지"에 두고, Esc로 닫으면 포커스가 누른 버튼으로 돌아가는 것까지 headless로 확인했어요. 흰 바탕 대비 1.65:1이던 입력칸 테두리를 3.33:1로 진하게 바꾼 것, 정렬 머리글의 `aria-sort`, 줄인 움직임 설정 반영처럼 접근성 쪽 손질이 많았어요.

|  | 스킬 없음 | frontend-design | ui-ux-pro-max |
| --- | --- | --- | --- |
| 추가 / 삭제 줄 | +322 / −39 | +187 / −36 | +517 / −46 |
| 추가 코드 줄(빈 줄·주석 제외) | 282 | 167 | 452 |
| 바뀐 파일(새 파일) | 4(2) | 2(0) | 5(3) |
| 새 의존성 | 0 | 0 | 0 |
| 빌드 CSS / JS | 5.70 / 226.71 kB | 3.43 / 223.86 kB | 8.59 / 227.89 kB |
| 걸린 시간 / 도구 호출 | 287.7초 / 13회 | 175.8초 / 11회 | 428.8초 / 22회 |
| 하위 세션 토큰 | 77,096 | 66,827 | 131,086 |
| 확인 창 | 있음 | 없음 | 있음 |
| 외부 요청(글꼴·CDN) | 0 | 0 | 0 |
| 390px 페이지 폭 | 573px | 684px | 681px |
| Impeccable 탐지(1280·390px) | 0건 | 0건 | 0건 |

기준선 두 세션의 시간에는 그때 깨져 있던 `node_modules`를 다시 설치한 구간(스킬 없음 17.3초, frontend-design 22.4초)이 들어 있어요. 그걸 빼도 ui-ux-pro-max 쪽이 가장 오래 걸렸고 토큰도 가장 많이 썼어요. 모두 한 번씩 돌린 결과라 차이를 일반화하기는 어려워요.

SKILL.md에는 "이 스킬은 관련 없는 변경을 허락하지 않는다(does not … authorize unrelated changes)"는 문장이 있어요. 그런데 검색 결과로 받은 UX 지침이 "삭제 전 확인", "결과 없음 안내", "정렬 상태 표시"처럼 하나하나는 옳은 기능 요구라서, 에이전트는 그걸 다 넣는 쪽으로 갔어요. frontend-design이 "강조는 한 곳에만"으로 기능을 덜 붙이게 했던 것과 반대 방향이에요. 다만 이번 세션은 바꾼 동작(취소 확인 단계, 기본 정렬 변경, 공통 스타일 변경)을 답장에 "확인해 주셨으면 하는 동작 변경"으로 따로 적었어요.

### 390px에서 또 같은 버그

폰 폭 390px에서 열어 보니 페이지 전체가 681px로 넓어져 옆으로 밀렸어요. 앞선 두 세션과 같은 버그이고 원인도 같아요. 표는 `overflow-x: auto` 상자에 잘 넣었는데, 표 머리의 빈 칸에 넣은 스크린리더용 글자(`span.sr-only "작업"`, `position: absolute`)가 그 상자를 기준으로 잡지 못하고 오른쪽 681px 지점에 놓였어요. `.table-wrap{position:relative}` 한 줄을 넣으면 390px로 돌아와요.

```
uv run --with playwright==1.63.0 python -I fixcheck.py http://127.0.0.1:5242/ uupm
uv run --with playwright==1.63.0 python -I abspos_uupm.py http://127.0.0.1:5242/ uupm
```

*실행 결과*

```
uupm | scrollWidth before=681 after .table-wrap{position:relative}=390
uupm | h2.sr-only "상태별 주문 수" right=16
uupm | h2.sr-only "주문 목록" right=17
uupm | span.sr-only "작업" right=681
uupm | dialog.dialog "" right=0
```

스킬의 우선순위 표 5번이 "No horizontal scroll"이고, UX 지침에도 "Table Handling"이 있고, 에이전트는 그 지침대로 가로 스크롤 상자를 만들었어요. 그래도 브라우저 없이 CSS만 읽어서는 이 버그를 잡지 못했어요. 세션도 답장 끝에 "375px 폭에서 타일과 표가 어떻게 보이는지 봐 주세요"라고 적었어요. 규칙 데이터는 무엇을 확인할지 알려 주지만, 확인 자체는 렌더링해 봐야 된다는 걸 세 번째 세션에서도 봤어요. 레포의 `stack/` 예시가 브라우저 MCP를 따로 붙이는 이유이기도 해요.

### README 예시처럼 스타일을 정해 주기

README에는 "기존 앱에 테마 적용하기" 예시 프롬프트가 있어요. 버전과 기존 토큰을 먼저 살피고, 컴포넌트 구조·동작·비즈니스 로직은 그대로 두고, 의미 토큰을 고쳐 하드코딩된 스타일을 하나씩 바꾸고, 대비·키보드 포커스·반응형을 확인하라는 내용이에요. 스타일 이름만 `Minimalism & Swiss Style`에서 제가 검색에서 본 `Data-Dense Dashboard`로 바꿔, 새 복사본과 새 하위 세션에 그대로 줬어요.

```
Use the ui-ux-pro-max skill to retheme my existing React app.
Target style: Data-Dense Dashboard.
First inspect the framework and styling-library versions, routes, components,
styles, and existing theme tokens. Keep the current component structure,
behavior, and business logic.
…
Verify contrast, keyboard focus, responsive layouts, and all supported light/dark
modes. Summarize changed files and any remaining hard-coded styles.
```

이번에도 첫 `--design-system`은 Glassmorphism과 랜딩 패턴을 돌려줬고, 세션은 질의를 `"data-dense dashboard admin data table"`로 좁혀 다시 찾았어요. 그 결과(스타일 Data-Dense Dashboard, 주색 `#1E40AF`, 바탕 `#F8FAFC`, 2~32px 간격 단계)는 실제로 썼어요. 패턴 칸에는 여전히 "Enterprise Gateway(Contact Sales + Login)"라는 랜딩 구조가 나왔지만 무시했어요. 글꼴은 Fira 대신 `"korean dashboard sans" --domain typography`로 찾은 Noto Sans KR을 기존 글꼴 목록 뒤에 대비용으로만 넣어, 웹 글꼴을 내려받지 않게 했어요. 팔레트의 빨강(`#DC2626`)은 연한 배경 위에서 4.41:1이라 더 진한 빨강으로 바꿨다고 밝혔어요. 검색은 열세 번이었고 React 스택 검색은 두 번 모두 0건이었어요.

*[그림] README의 retheme 프롬프트 결과(1280px, 포트 5243). 구조와 기능은 원본 그대로이고 색·간격·테두리만 바뀌었어요.*

결과는 첫 세션과 딴판이었어요. `App.jsx`는 표를 스크롤 상자로 감싸고 금액 머리글을 오른쪽 정렬한 것 말고는 그대로였고(+23/−21), 나머지는 `styles.css`의 `:root`에 색·글꼴·간격·모서리·그림자·포커스 링 토큰을 만들고 규칙을 토큰으로 바꾼 것이었어요. 전체 +277/−39줄(코드 237줄), 새 의존성 0, 빌드 CSS 6.18 kB예요. 같은 `ab_check.py`로 보면 검색·취소 동작은 원본과 똑같았고, 390px에서 페이지 폭이 390px로 넘치지 않았어요. 표는 상자 안에서만 옆으로 스크롤됐어요. 원본부터 있던 버그(`.orders td`가 `.num`을 이겨 금액이 왼쪽 정렬되던 것)도 찾아 고쳤어요. 걸린 시간은 394.2초, 도구 호출 26회, 117,286토큰이었어요.

*[그림] 390px 전체 페이지 캡처의 위쪽. 왼쪽(자유 과제)은 페이지가 681px로 넓어졌고, 오른쪽(retheme)은 표만 상자 안에서 스크롤돼요.*

세션이 적은 숫자 하나는 실제와 달랐어요. "행 높이 36px"라고 했지만 headless로 재 보니 행마다 45px이었어요(원본은 버튼 있는 행 52px, 없는 행 40px). 그래도 원본보다 촘촘하고 모든 행 높이가 같아졌어요. 남은 일로 "마지막 머리 칸이 비어 있다", "취소 버튼이 주문번호 없이 다 같은 이름으로 읽힌다", "건수가 바뀌어도 알리지 않는다"를 적고 손대지 않았어요. 테마 변경이라는 요청 범위를 지킨 거예요.

### 탐지기와 외부 요청

1묶음과 같은 방법으로 [Impeccable](2026-12-01-impeccable.html) 탐지기(4.12.1, 가짜 HOME, 텔레메트리 끔)를 두 결과에 1280px·390px로 돌렸어요. 둘 다 0건이었어요. 앞선 세 화면도 0건이었으니, 관리자 표 화면에서는 이 탐지기로 차이를 가려낼 수 없어요. 탐지기가 고장 난 건 아니에요. 스킬이 만든 디자인 시스템 미리보기 HTML에 돌리면 제목 위 작은 라벨(`kicker-above-heading`) 등 5건이 잡혔어요. 외부 요청은 두 결과 모두 0이었어요. 에이전트가 생성기의 Google Fonts `@import`를 따라 넣지 않았기 때문이에요.

## 위키의 다른 디자인 도구와 비교하면

[frontend-design](2026-12-04-anthropic-skills.html)은 디자인 지침 한 장이고 "강조는 한 곳에"처럼 취향과 절제를 말해요. 같은 요청에서 기능을 가장 덜 붙였어요. UI UX Pro Max는 반대로 규칙과 데이터가 많고, 그 규칙 하나하나가 기능 요구가 되기 쉬워 결과가 가장 커졌어요. 레포의 `stack/` 예시가 둘을 함께 쓰라고 하는 것도 이 차이 때문으로 보여요(함께 써 보지는 않았어요).

[Impeccable](2026-12-01-impeccable.html)은 이미 있는 페이지를 검사기와 critique·polish 명령으로 다듬고, [Hallmark](2026-12-01-hallmark.html)는 새 페이지를 지을 때 테마와 골격을 뽑고 바닥 규칙과 렌더 린트를 걸어요. 둘 다 'AI 티'를 규칙으로 정의하고 결과를 기계로 검사해요. UI UX Pro Max에는 결과를 검사하는 도구가 없어요. 대신 무엇을 고를지 정하는 쪽(스타일, 팔레트, 글꼴, UX 규칙)을 표로 줘요. 납품 전 체크리스트는 있지만 에이전트가 스스로 읽고 따르는 글이에요. Hallmark 글에서 본 한글 문제(테마가 한국어를 다루지 않음)는 여기서도 같았어요. 한국어 별칭이 없고, 생성기가 고르는 글꼴은 대부분 한글이 없는 라틴 글꼴이에요.

## 써 보니

### 좋았던 점

- 검색 스크립트가 가볍고 닫혀 있어요. 표준 라이브러리 Python이고 네트워크를 쓰지 않아요. 결과가 없을 때 "No matches … say explicitly that no database match was found"라고 에이전트에게 대놓고 말해 줘서, 두 세션 모두 엉뚱한 추천을 그대로 쓰지 않고 이유를 밝혔어요.
- 좁은 질의의 `--domain ux` 검색과 우선순위 표가 접근성 손질을 끌어냈어요. 입력칸 테두리 대비, 확인 창의 첫 포커스, `aria-sort`, 줄인 움직임 설정처럼 세 세션 중 가장 꼼꼼했어요.
- 스타일 이름을 정해 주면 데이터가 실제로 쓰였어요. retheme 세션은 팔레트와 간격 단계를 토큰으로 옮기고, 맞지 않는 값(빨강 대비, 한글 없는 글꼴)은 근거를 대고 바꿨어요. 구조와 동작은 그대로였어요.
- `--preview`와 `--tokens css`는 사람이 방향을 고를 때도 쓸 만해요. 색마다 대비 값이 붙은 미리보기가 몇 초 만에 나와요.

### 아쉬웠던 점

- 디자인 시스템 생성기는 랜딩 페이지 중심이에요. 관리자 화면 질의 네 번 모두 랜딩 패턴이 나왔고, "admin dashboard"는 스마트홈·IoT 제품에 묶여 어두운 유리 효과를 추천했어요. 질의 단어 하나에 방향이 크게 흔들려요.
- 한국어 질의는 0건이고, 추천 글꼴은 대부분 한글이 없어요. 결과마다 Google Fonts `@import`가 붙어 그대로 쓰면 외부 요청이 생겨요.
- "보기 좋게"처럼 넓은 요청에서는 UX 지침이 기능 추가로 이어져 diff가 가장 컸어요(+517줄, 새 파일 3개). 390px 가로 밀림도 막지 못했어요.
- 설치 경로마다 판이 달라요. "권장" npm CLI(2.15.0)는 몇 달 전 데이터와 SKILL.md를 깔고, README의 `--dry-run`도 없어요. 검색을 한 번 돌리면 스킬 폴더에 `scripts/__pycache__/`가 생겨 `git status`에 잡혀요.
- 스킬 일곱 개가 함께 깔려요. 화면 작업에는 주 스킬 하나만 쓰였지만 나머지 여섯의 설명(합계 2,684바이트 중 대부분)이 늘 맥락에 올라가고, 파일은 10MB가 들어와요.

> **주의: 설치 전에 알아 둘 것**
>
> `design` 스킬의 로고·아이콘·CI 생성 스크립트는 스킬 폴더의 `.env`, `~/.claude/skills/.env`, `~/.claude/.env`를 차례로 읽어 `GEMINI_API_KEY`, `ATLASCLOUD_API_KEY`, `MUAPI_API_KEY`, `UBERLLM_API_KEY`를 찾고, 프롬프트를 Google Gemini, `api.atlascloud.ai`, `api.muapi.ai`, `api.uberllm.dev`로 보내요(키가 필요해 실행하지 않았어요). `uipro update`는 묻지 않고 `npm install -g`를 실행해요. `stack/` 예시의 `.claude/settings.json`은 `"enableAllProjectMcpServers": true`로 `.mcp.json`의 MCP 서버 세 개(`@playwright/mcp@latest`, `chrome-devtools-mcp@latest`, `shadcn@latest`, 모두 버전 고정 없음)를 확인 없이 켜요. 주 스킬의 검색 스크립트와 설치 CLI에는 텔레메트리가 없어요.

## 어디에 써먹을 수 있을까

### 스타일을 정해 둔 화면 테마 바꾸기 (해 봄)

README의 retheme 프롬프트처럼 "구조·동작은 그대로, 토큰만"을 적고 스타일 이름을 하나 정해 주면, 기존 CSS를 토큰으로 정리하면서 팔레트와 간격을 바꿔 줘요. 레거시 화면을 새 스택으로 옮긴 뒤 to-be 화면의 하드코딩된 색을 정리할 때 쓸 만해요. 결과는 꼭 390px 같은 좁은 폭에서 렌더링해서 확인하세요.

### 디자인 리뷰의 근거 찾기 (해 봄)

"표가 폰에서 넘친다", "취소에 확인이 없다" 같은 지적을 할 때 `--domain ux`로 해당 지침(Do/Don't, 심각도)을 찾아 붙이면 근거가 생겨요. 질의는 영어로, 의도 하나에 단어 몇 개로 짧게 짓는 게 잘 맞았어요.

### 시안 단계에서 방향 고르기 (아이디어)

새 마케팅 페이지나 랜딩 페이지라면 생성기의 패턴·스타일·팔레트가 제 역할을 할 거예요. `--preview`로 후보 몇 개를 만들어 사람이 고르고, 고른 것을 `--persist`로 MASTER.md에 남겨 에이전트에게 주는 흐름이에요. 이번 글에서는 관리자 화면만 해 봤어요.

### 다른 스킬과 나눠 쓰기 (아이디어)

규칙과 근거는 UI UX Pro Max, 절제와 강조는 frontend-design, 결과 검사는 Impeccable 탐지기와 headless 확인으로 나누는 조합이에요. 레포의 `stack/`도 비슷한 조합을 권해요. 함께 켰을 때 기능 덧붙이기가 줄어드는지는 확인하지 못했어요.

## 마치며

UI UX Pro Max는 "감 대신 데이터"를 약속하는 스킬이에요. 관리자 표 화면에서 해 보니 데이터베이스의 큰 추천(디자인 시스템)은 맞지 않아 버려졌고, 쓸모가 있었던 건 좁게 찾은 UX 규칙과, 사람이 스타일을 정해 줬을 때의 팔레트·간격 토큰이었어요. 그래서 "보기 좋게 해 줘" 한마디를 대신해 주는 도구라기보다, 무엇을 할지 정한 사람이 근거와 값을 빨리 찾게 해 주는 도구에 가까워요. 써 본다면 skills CLI로 프로젝트에만 주 스킬 하나를 넣고, 검색부터 직접 돌려 보세요.

```
npx skills add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill ui-ux-pro-max
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "data table" --domain ux
python3 .claude/skills/ui-ux-pro-max/scripts/search.py "Data-Dense Dashboard" --domain style
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | skills CLI 설치 1.98초, 검색 한 번 0.08초. 하위 세션: 자유 과제 428.8초, retheme 394.2초 |
| 라이선스 · 스타 | MIT(ui-styling 폴더에 Apache 2.0 LICENSE.txt) · ★ 158,226 (2026-12-04), 포크 16,664 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/ui-ux-pro-max` (31MB) |
| 폴더 밖에 남은 것 | 없음. npm·skills CLI 캐시는 가짜 HOME(`work/ui-ux-pro-max/home`, 18MB)에, uv 캐시는 `~/.cache/uv`에 |

```
# 읽기
git clone --depth 1 https://github.com/nextlevelbuilder/ui-ux-pro-max-skill repos/ui-ux-pro-max
npm view ui-ux-pro-max-cli version scripts       # 2.15.0, 설치 스크립트 없음
# 설치(예제 복사본, 가짜 HOME, DISABLE_TELEMETRY=1 DO_NOT_TRACK=1)
npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --list
npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill '*' -y
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude --dry-run   # error: unknown option '--dry-run'
npx -y ui-ux-pro-max-cli@2.15.0 init --ai claude             # 빈 폴더 cli-try
# 검색
python3 -I search.py "관리자 대시보드, 표 중심"                      # 0 results
python3 -I search.py "admin dashboard data table" --design-system -p "Order Admin"
python3 -I search.py "<질의 3개>" --design-system -f markdown
python3 -I search.py "internal operations dashboard" --design-system --density 8 --motion 3 --variance 4 -f markdown
python3 -I search.py "<질의>" --design-system --preview --output-dir ds-out/...
python3 -I search.py "internal operations dashboard" --design-system --density 8 --persist --tokens css --output-dir ds-out/ops
python3 -I search.py "<질의>" --domain style|ux|typography|product|chart / --stack react
# 하위 세션 2개(Agent 도구, general-purpose, 같은 모델): logs/30-prompt-uupm.txt, logs/50-prompt-retheme.txt
# 확인(포트 5241 원본, 5242 자유 과제, 5243 retheme; vite preview --host 127.0.0.1)
python3 -I diffstat.py app-uupm HEAD~1 HEAD
uv run --with playwright==1.63.0 python -I ab_check.py|ab_check_uupm.py <url> <label> shots
uv run --with playwright==1.63.0 python -I overflow.py|fixcheck.py|abspos_uupm.py|ext_check.py|uupm_behave.py|rowh.py <url> <label>
scripts/imp.sh detect <url> [--viewport 390x844] --json      # Impeccable 4.12.1, 가짜 HOME
# 정리: 서버 3개 종료, 포트 5241~5249 비어 있음 확인
```

`ab_check_uupm.py`는 기준선 `ab_check.py`에서 검색칸 라벨("고객명 또는 주문번호")과 첫 칸이 `<th scope="row">`인 점만 받아들이게 고친 판이에요. 확인 항목은 같아요.
