---
name: claude-seo
description: AgriciDaniel/claude-seo(v2.7.1, commit b209a09, MIT, ★35,094). Claude Code에 붙이는 SEO 점검 플러그인. 스킬 29개·서브 에이전트 20개(모두 Sonnet)·파이썬 스크립트 70개·확장 11개로, `/seo audit` 한 번에 크롤링·기술 SEO·구조화 데이터·성능·GEO(AI 검색 인용 준비도)·에이전트 준비도를 나눠 보고 가중 점수·고칠 순서·`fixes/` 수정 파일·HTML/XLSX 보고서를 낸다. Fieldbook 실사용 점검(58점 → 80점), 맞은 지적과 오탐, 전역 설치 없이 돌리는 법(`--plugin-dir`, `CLAUDE_SEO_DATA_DIR`), hooks, 키 없이 되는 것, 토큰·비용을 볼 때 읽는다.
aliases: ["claude-seo", "Claude SEO", "AgriciDaniel/claude-seo", "/seo audit", "seo audit", "SEO 점검", "GEO", "AEO", "Generative Engine Optimization", "Answer Engine Optimization", "AI 검색 최적화", "seo-geo", "seo-agentic", "page_checks.py", "agentic_check.py", "sitemap_discovery.py", "crawl_site.py"]
metadata:
  type: tool
  repo: AgriciDaniel/claude-seo
  homepage: https://github.com/AgriciDaniel/claude-seo
  license: MIT
  tags: [AI×FE, SEO, 에이전트 스킬, 서브에이전트, 접근성, 성능]
  status: tried
  last_verified: 2026-12-08
  sources: [2026-12-08-claude-seo]
  goals: [fe-qa, dev-workflow]
  use_when: "새로 연 블로그·문서 사이트를 처음 점검할 때, 정적 사이트 빌드에 SEO 단계(메타 설명·OG·JSON-LD·sitemap)를 넣을 기준이 필요할 때, llms.txt·AI 크롤러 허용·에이전트 브라우징 같은 AI 검색 준비도를 한 번에 볼 때. 배포 뒤 회귀 확인은 토큰이 들지 않는 결정적 스크립트만으로 충분했다."
  avoid_when: "작은 수정마다 전체 점검을 돌릴 때(한 번에 약 18분, 정가 5.45달러), 실제 순위·검색량이 필요한데 키를 넣을 수 없을 때, 결과를 확인 없이 그대로 고치려 할 때(한국어 제목 길이·HSTS 같은 오탐이 있다)."
  install_risk: medium
  cost: "런타임 setup 6분 19초, 가상 환경 696MB + Chromium 586MB. 전체 점검 1회(Fieldbook 167쪽) 약 18분, API 시간 합계 25분 44초, Sonnet 5.5 출력 199,923토큰·캐시 읽기 785만·쓰기 85만, Haiku 5.5(WebSearch 28번) 입력 413,854, 정가 5.45달러. 결정적 스크립트는 토큰 0, 20초 안팎(크롤링 500쪽 한도 약 3분)."
  evidence: one-run
---

## Current picture

- `AgriciDaniel/claude-seo`(v2.7.1, commit `b209a09`, MIT, ★ 35,094)는 Claude Code 플러그인이다. `skills/` 29개, `agents/` 20개(모두 `model: sonnet`), `scripts/` 파이썬 70개, `extensions/` 11개, 테스트 파일 203개. 스킬 마크다운만 약 882KB. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- `/seo audit <url>`: 사이트 종류를 가늠 → Stage 0에서 `render_page.py`·robots·`sitemap_discovery.py`·`crawl_site.py`(최대 500쪽)·`keyword_discover.py`를 한 번만 돌려 `raw/`에 모음 → 전문 에이전트 동시 실행(블로그인 Fieldbook은 technical·content·schema·sitemap·performance·visual·geo·agentic·cluster·sxo·backlinks 11개) → 가중 점수(기술 22%, 콘텐츠 23%, 온페이지 20%, 구조화 데이터·성능·AI 검색 10%씩, 이미지 5%) → FULL-AUDIT-REPORT.md, ACTION-PLAN.md, audit-data.json, `fixes/`, HTML·XLSX(PDF) 보고서. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- GEO를 따로 노는 기술로 다루지 않는다. `skills/seo-geo/SKILL.md`가 Google 문서를 인용해 생성형 AI 검색 최적화도 "여전히 SEO"라고 하고, llms.txt·AI용 쪼개기·AI용 고쳐 쓰기는 Google이 효과 없다고 한 것이라 적는다. 커뮤니티 조언이 Google 1차 자료와 어긋나면 Google을 따른다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- Fieldbook(fieldbook-wiki.pages.dev) 점검 결과: 고치기 전 58/100(기술 62, 콘텐츠 68, 온페이지 48, 구조화 데이터 15, 성능 74, AI 검색 66, 이미지 68, 발견 50건 중 High 12), 고친 뒤 80/100(기술 86, 콘텐츠 73, 온페이지 84, 구조화 데이터 88, 성능 78, AI 검색 69, 이미지 86, 발견 26건 중 High 7). 남은 High는 웹 검색 대리 질의 6개 0회, 화면에 저자·날짜·소개 페이지 없음, 영어 글 모바일 CLS 약 0.31, 웹폰트 3.1~3.9MB, `.html` 내부 링크 308, 연결 페이지 글 수, 티어 리스트의 미실행 도구 등급 표현. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

다른 섹션: Verdict, How to run, Hooks, Findings checked, What was fixed, Keys and limits, Cautions, Related.

## Verdict

- (판정) 처음 한 번은 돌려 볼 만하다: 발견마다 근거·수정 방법·노력·확인 방법이 붙어 있어 고친 뒤 검증이 쉬웠고, 요약 보기 사진의 `cloneNode` 지연 로딩 버그처럼 원인까지 정확한 지적도 있었다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- (판정) 스크립트가 넓게 잡고 에이전트가 거르는 구조가 실제로 돈다: `page_checks.py`의 CJK 제목 "too short"와 `transport_check.py`의 .dev HSTS 지적을 최종 보고서에서 에이전트가 빼거나 Low로 내렸다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- (판정) 무겁다: 전체 점검 1회 약 18분, 정가 5.45달러, 런타임 1.2GB. 고친 뒤 확인은 결정적 스크립트(토큰 0)로 충분했다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- (판정) install_risk medium: `install.sh`가 v2.7.1 태그를 새로 받아 스킬을 `~/.claude/skills/`, 에이전트를 `~/.claude/agents/`에 복사하고 `claude-seo setup`으로 가상 환경과 Chromium을 깐다(전역 변경). `--plugin-dir`와 `CLAUDE_SEO_DATA_DIR`로 한 폴더에 가둘 수 있다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## How to run

- 전역 설치 없이: `export CLAUDE_SEO_DATA_DIR=<폴더>/runtime` → `scripts/claude-seo setup`(6분 19초) → `scripts/claude-seo doctor` → `claude -p '/seo audit <url>' --plugin-dir <클론> --model sonnet --setting-sources project --strict-mcp-config --no-session-persistence`. `CLAUDE_SEO_PYTHON`으로 인터프리터를 고른다(지원 3.11~3.14, Fieldbook 점검은 3.12.13). [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- `--plugin-dir` 세션은 `~/.claude/plugins/data/claude-seo-inline/` 빈 폴더를 만든다. 스킬은 `claude-seo:` 이름으로 올라온다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 결정적 스크립트는 `scripts/claude-seo run <script> …`로 따로 부를 수 있다: `agentic_check.py`(robots·llms.txt·마크다운 사본·AI UA), `sitemap_discovery.py --expand`, `transport_check.py`, `page_checks.py --url`(47가지), `crawl_site.py --max-pages`. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 점검 폴더는 저장소 밖 빈 폴더에 둔다. 에이전트가 Read·Glob으로 작업 폴더 근처를 읽어, Fieldbook 저장소 안에서 돌렸을 때 "아직 커밋하지 않은 로컬 글이 라이브에서 404"라는 내용이 보고서에 들어갔다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## Hooks

- `hooks/hooks.json`: PreToolUse `pretool-guard.py`(`node hooks/run-python-hook.js`로 실행)와 PostToolUse `validate-schema.py`. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- pretool-guard: `~/.config/claude-seo/`·`.shopify-env` 같은 자격 증명 저장소 직접 Read는 exit 2로 막고, `~/.claude/settings.json`·`~/.claude.json` Read는 `permissionDecision: ask`, PostHog MCP는 읽기 쿼리만, DataForSEO MCP는 하루 예산을 넘으면 막는다. 가짜 입력으로 확인했고, DataForSEO 경로가 `~/.config/claude-seo/dataforseo-ledger.lock`(0바이트)을 만들었다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- validate-schema: Edit/Write한 HTML·JSX 등의 JSON-LD를 검사한다. Fieldbook 빌드 결과물에 exit 0. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## Findings checked

- 맞음: 글 목록 카드가 JS로만 그려짐(JS 끈 브라우저에서 링크 6개·글 링크 0개, 정적 크롤러 16쪽·글 2편), sitemap 없음, 메타 설명·OG·JSON-LD 없음, llms.txt가 404 페이지(`oss-tier-list-2`)를 가리킴, 연결 페이지 글 수가 낡음(101 대 117), 떠 있는 버튼 두 개에 접근 가능한 이름 없음, 요약 보기 사진이 스크롤 전에 모두 받아짐(12장), 내부 링크가 `.html`이라 308을 거침, 루트가 meta refresh에 상대 canonical. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 오탐·과함: 한국어 28자 제목에 라틴 기준(30~60자) "too short"(스크립트, 최종 보고서는 무시), .dev HSTS 없음(브라우저 사전 등록 도메인), "점검 렌더가 조회수를 올렸을 수 있다"(렌더러 UA `… ClaudeSEO/2.0`을 Fieldbook 조회수 API의 봇 규칙이 이미 거름), 메타 설명 160자 초과(도구 스스로 "표시 휴리스틱"이라 적음). [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 정적 크롤러가 막히자 메인 세션이 목록의 `<script id="posts">` 데이터로 167쪽을 받는 스크립트(`raw/fetch_all.py`)를 즉석에서 써서 돌렸다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## What was fixed

- 화면·주소를 바꾸지 않는 것만 빌드 도구에 넣었다: `tools/seo.py`(메타 설명·OG·Twitter·JSON-LD BlogPosting/BreadcrumbList/WebSite/CollectionPage·마크다운 alternate·sitemap.xml), 목록 카드 정적 렌더(JS 켬/끔 목록 HTML 100,473바이트로 같음), llms.txt 링크 수정, `_headers`(마크다운 사본·README noindex), robots.txt(`Content-Signal: search=yes, ai-input=yes`, `/api/` 차단, Sitemap), aria-label, `views.js` 지연 로딩(새 img에 loading 먼저·src 마지막, 첫 화면 요청 12장 → 3장), IndexNow 키·스크립트(제출 안 함). [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- lastmod는 HTML 커밋 날짜가 아니라 원천 파일(`wiki/sources/`, `summaries/`, `i18n/<언어>/`)의 커밋 날짜. 빌드가 모든 HTML을 다시 쓰고 번역이 일괄 커밋되기 때문이다(보고서도 일괄 커밋 날짜를 쓰지 말라고 함). [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 남긴 것(운영자 결정): 자기 도메인, Search Console·Bing 등록, `ai-train`, IndexNow 제출, 제목 바꾸기, 화면의 날짜·저자·소개 페이지, 연결 페이지 숫자, 회색 글자 대비(#8a8a90, 3.43:1), 폰트 부분 집합, 자산 캐시 버전, 영어 글 모바일 CLS 0.317, 404 정적 글자, 루트 301, 확장자 없는 내부 링크, main 랜드마크. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## Keys and limits

- 키 없이 됨: 크롤링, 페이지 점검, 구조화 데이터, sitemap, robots·llms.txt, Playwright 실험실 성능, 화면 캡처, WebSearch 대리 질의(미국 기준), HTML·XLSX 보고서. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 안 됨: GSC·GA4·CrUX·Moz·Bing 웹마스터·DataForSEO(키·계정 필요), PageSpeed Insights(키 없이 HTTP 429), Common Crawl 링크 그래프(약 11분 뒤 결과 없이 멈춤), PDF 보고서(weasyprint의 Pango 없음). 확장 중 Unlighthouse는 키가 필요 없지만 설치가 `~/.claude/skills/` 복사라 쓰지 않았다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 점수는 이 점검의 판단 점수이지 검색엔진 지표가 아니다(보고서에 명시). [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## Cautions

- 렌더러는 Web Analytics 비콘을 막지 않는다. 막으려면 도구를 고쳐야 한다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]
- 보고서 끝에 제작자 커뮤니티 홍보 문구가 붙는다. 남에게 넘길 보고서라면 지운다. [source: 2026-12-08-claude-seo | as-of: 2026-12-08]

## Related

- [[agent-skills]] — 스킬·서브 에이전트로 된 플러그인 구조.
- [[agent-browser]] — 에이전트 브라우징 점수와 접근성 트리.
- [[code-mode]] — 같은 깊이로 정리한 개념 글.
