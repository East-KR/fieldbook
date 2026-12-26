---
name: horizon
description: 9종 웹 소스를 수집해 Python 수정 없이 마크다운·JSON 4파일 Custom Profiles로 채점·중복 병합·균형 쿼터 배분·로컬 BM25 히스토리 보강·다국어 브리핑을 생성하고 13종 스테이지 MCP 서버와 Agent Skill을 제공하는 MIT 오픈소스 AI 뉴스 레이더. AI 오픈소스·뉴스·블로그 일간 레이더나 에이전트 MCP 정보 수집 파이프라인을 검토할 때 읽는다.
aliases: ["Horizon", "Thysrael/Horizon", "horizon-mcp", "horizon-wizard", "horizon-chatgpt"]
metadata:
  type: tool
  repo: Thysrael/Horizon
  homepage: https://www.horizon1123.top/
  license: MIT
  tags: [AI, 에이전트, MCP, 에이전트 스킬, 워크플로, 토큰 비용]
  status: tried
  last_verified: 2026-12-26
  sources: [2026-12-26-horizon]
  goals: [mcp-integration, agent-ops, llm-app]
  use_when: "성격이 다른 웹·오픈소스·블로그·뉴스 소스를 도메인별 채점 루브릭과 블록 구조(Custom Profiles)로 자동 큐레이션하거나, Claude Code·Codex·Orca 봇에 13종 스테이지 MCP 서버로 뉴스·릴리스 수집 레이더를 붙일 때."
  avoid_when: "실시간 중국·글로벌 트렌드 랭킹 대시보드가 주 목적일 때(TrendRadar 적합), 수동으로 저장한 URL·PDF 영구 북마크 아카이브가 필요할 때(Karakeep 적합), 또는 유료 키·RSSHub 없이 X 키워드 검색과 Reddit 대량 수집을 안정 운영하려 할 때."
  install_risk: low
  cost: "uv sync --extra dev 90패키지 162ms · pytest 1,401/1,401 통과 23.09초; 68건→8건 1회 111회·101.4K 토큰(프로필 고정 시 입력 -28%, Gemini Flash 월 $0.37~$0.55 / DeepSeek 월 $0.99 / GPT-5-mini 월 $1.47 / MCP 수집 하이브리드·ChatGPT OAuth·Ollama $0)"
  evidence: one-run
---

## Current picture

- `Thysrael/Horizon` v2.0.0(커밋 `ac561fe`, MIT, 스타 18,429, 포크 2,599)은 `src/` 85개 파일 15,305줄·`tests/` 80개 파일 18,907줄 규모의 Python 3.11.5+ 뉴스 레이더로, 격리 환경 `uv sync --extra dev`(162ms) 후 `pytest` 1,401/1,401건이 23.09초 만에 실패 0건으로 통과했다(1회). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- v2.0.0의 핵심은 `profiles/<id>/` 4파일 계약(`profile.json`, `match.md`, `analysis.md`, `enrichment.md`)이다. Python 수정 없이 도메인별 라우팅·0~10점 루브릭·샘플링(`prefix` / `head-middle-tail`)·출력 블록·도구 화이트리스트(`history_search`, `web_search`)를 정의하고, 컷오프·`topic_dedup`·균형 쿼터는 개인 `data/config.json`에 분리한다. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- OSS Insight 은퇴(2026-12-04) 후 활성 수집기는 9종이다. 무료 7종을 72시간 창으로 동시 수집한 Fieldbook 프로토타입 실측에서 HN(26건)·GitHub(18건)·Google News(10건)·Telegram(8건)·RSS+`trafilatura`(6건, 전문 646~1,053자) 5종 68건이 11.38초에 들어왔고, Reddit(RSS 폴백 404)과 GDELT(429) 실패는 `partial_failure`로 격리돼 파이프라인이 중단 없이 완주했다(1회). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- `horizon-mcp` 실시간 stdio JSON-RPC 핸드셰이크에서 `src/mcp/README.md` 도구 표(12종)에 빠진 `hz_send_webhook`까지 포함해 **도구 13종·리소스 7종**이 확인됐고, `raw→scored→filtered→enriched→summary` 체크포인트 재진입과 상위 재실행 시 하위 무효화가 동작한다(1회). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- 주의: `src/scrapers/github.py:194`에 `prerelease` 제외 옵션이 없어 `openai/codex` alpha 17건이 유입되고, `src/ai/localization.py`의 고정 `LABELS`는 `en·zh·ru·ar`만 지원해 `ko` 출력의 헤더·Tags·References가 영어로 폴백된다([[cautions-low-3]] 574번). 또한 `horizon_ops.py`는 소스 체크아웃 경로를 요구하며 `history_search` BM25는 어휘가 겹치지 않는 동의어 질의를 놓친다([[cautions-low-3]] 575번). [source: 2026-12-26-horizon | as-of: 2026-12-26]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 도메인별 채점 루브릭과 블록 구조로 일간 AI·기술 브리핑을 만들거나 코딩 에이전트에 13종 MCP 레이더를 붙이는 용도로 도입 가치가 높다: 1,401건 테스트 전수 통과, 외부 DB 없는 로컬 BM25 `history_search`, 12종 AI 제공사 추상화·순서 폴백·파라미터 자가 학습, 월 $0.55~$1.47 수준의 경량 API 비용까지 균형이 좋다(1회). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- (판정) Fieldbook 봇 글감 레이더로 도입할 때는 `horizon-mcp`의 `hz_fetch_items`로 무료 4종(HN·GitHub·AI RSS·Google News) 수집과 URL 정규화만 맡기고 호스트 에이전트가 `prerelease` 필터링 및 `wiki/entities/` 대조·채점을 수행하는 무키 하이브리드(추가 API $0)가 가장 실용적이다(1회). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- (판정) install_risk low: MIT 라이선스, `api_key_env` 실제 시크릿 오입력 시작 시 차단, ChatGPT OAuth 0600 권한 + 파일락 격리, 웹훅 미리보기 토큰 마스킹, RSS 폴백 URL 자격증명 제거를 갖췄다. [source: 2026-12-26-horizon | as-of: 2026-12-26]

## What it is

- **Custom Profiles (v2.0.0):** 빌트인 5종(`tech-news`, `tech-blog`, `finance-news`, `ai-creator`, `flightsim-news`) 제공. `profile.json` 스키마 검증으로 미지 필드·경로 탈출·미등록 도구를 시작 시 거부하며, `tech-blog`는 `head-middle-tail`(16k/24k) 샘플링으로 장문 블로그 손실을 줄인다. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- **9종 활성 수집기와 4종 RSS 추출기:** HN, GitHub(`user_events`·`repo_releases`), RSS/Atom(기본 `trafilatura` 무료 + 선택 유료 Firecrawl·Outcrawl·SpecStream), Reddit(`old.reddit`→JSON→RSS 3단 폴백), Telegram(웹 미리보기 3도메인 폴백), Twitter/X(Apify 유료 vs Playwright 쿠키 무료·타임라인 전용), OpenBB(`--extra openbb`), GDELT 2.0, Google News RSS. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- **12종 AI 제공사와 `ChainedAIClient`:** OpenAI, Anthropic, Gemini, `openai-chatgpt`(공식 OAuth `/v1/responses`), Azure, DeepSeek, Ali, Doubao, MiniMax, Atlas Cloud, Ollama, LiteLLM(`--extra litellm`). `ai.models` 배열 순서 폴백(401/402/403/429/5xx/연결오류/빈응답), `temperature`·`max_completion_tokens` 런타임 자가 학습, 접두사 캐시 친화적 다국어 보강 프롬프트, 0-LLM 코드 기반 마크다운 렌더링(`DailySummarizer`). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- **로컬 BM25 `history_search`와 13종 MCP · Agent Skill:** `summaries/horizon-YYYY-MM-DD*.md`의 제목(2배 가중)·첫 요약·태그만 CJK 2음절 바이그램 + 영문 단어로 색인한다. `horizon-mcp`는 13종 도구와 7종 리소스를 stdio로 노출하며 `skills/horizon/`은 `horizon_ops.py` 어댑터를 동봉한다. [source: 2026-12-26-horizon | as-of: 2026-12-26]

## How to run

- 격리 설치·테스트: `git clone https://github.com/Thysrael/Horizon.git && cd Horizon && uv sync --extra dev && uv run pytest -q` [source: 2026-12-26-horizon | as-of: 2026-12-26]
- 대화형 설정·실행: `uv run horizon-wizard` 후 `uv run horizon --hours 24` (또는 `uv run horizon-chatgpt login`으로 ChatGPT Plus/Pro OAuth 연결) [source: 2026-12-26-horizon | as-of: 2026-12-26]
- MCP 서버 실행: `uv run horizon-mcp --log-level INFO` (stdio JSON-RPC, 진행 로그는 `stderr` 분리) [source: 2026-12-26-horizon | as-of: 2026-12-26]

## Observed results

- 코드베이스·테스트(1회): `src/` 85파일 15,305줄(`scrapers` 3,307, `ai` 3,226, `services` 2,470, `mcp` 1,812, `processing` 1,158), `tests/` 80파일 18,907줄. `uv sync --extra dev` 90패키지 162ms, `pytest` 1,401/1,401 PASS(23.09초). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- Fieldbook 레이더 프로토타입 72시간 라이브 수집(1회): 무료 7종 11.38초 동시 수집 → 5/7 성공 68건(HN 26, GitHub 18, Google News 10, Telegram 8, RSS+`trafilatura` 6) / 2/7 실패(Reddit `hot/.rss` 404, GDELT 429) 격리. `HProxy`, `LeaderboardCoup`(skills.sh 가짜 스킬 1만 개), Simon Willison·HN 교차 이슈 포착. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- 단계별 토큰 실측(1회, 68건→27건 컷오프→8건 한국어 보강): 총 111회 LLM 호출, 입력 94,412 · 출력 6,957토큰(`analysis` 68회 53.8%, `classification` 26회 28.0%, `enrichment` 8회 9.4%, `tool_plan` 8회 7.0%, `topic_dedup` 1회 1.8%, `summary` 0회). 소스에 프로필 ID 고정 시 입력 토큰 28.0% 즉시 절감. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- `history_search` BM25 5종 질의 실측(1회, Fieldbook 6편 시드): 영어·한국어 키워드 4종(`Opensky Freefall Skydive MCP` 2건, `픽셀 대비 QA DemoLab` 1건, `Slop Sans OpenType 폰트` 1건, `AI coding agent harness` 3건) 적중, 동의어 `브라우저 자동화` 0건. [source: 2026-12-26-horizon | as-of: 2026-12-26]

## Limits and gotchas

- `src/scrapers/github.py:194`가 `draft`만 제외하고 `prerelease`를 필터링하지 않아 `openai/codex` alpha 태그 17건이 쿼터를 점유했다([[cautions-low-3]] 574번). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- `src/ai/localization.py`의 고정 `LABELS`는 `en·zh·ru·ar`만 내장해 `ko` 출력 시 상단 헤더·Tags·References가 영어로 폴백된다([[cautions-low-3]] 574번). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- 무키 Reddit(RSS 폴백 404)과 GDELT(429)는 실패율이 높고, X Playwright 모드는 타임라인 전용이며 키워드 검색·답글을 지원하지 않는다. `docs/scoring.md:125`에는 `history_search`가 누락돼 있고 `src/mcp/README.md` 표에는 `hz_send_webhook`이 빠져 있다. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- `horizon_ops.py --horizon-path`는 소스 체크아웃 경로가 필수인 반면 `horizon-mcp`는 별도 데이터 워크스페이스를 허용한다([[cautions-low-3]] 575번). [source: 2026-12-26-horizon | as-of: 2026-12-26]

## Security and privacy

- `api_key_env`에는 환경 변수 이름만 허용하며 `sk-`·`AIza`·`gsk_` 등 실제 키 패턴을 적으면 시작 시 에러로 차단한다. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- `openai-chatgpt` OAuth 토큰은 레포 밖 `~/.config/horizon/chatgpt/`에 소유자 전용 권한(0600)과 파일락으로 원자적 저장하며, 구독 한도 도달 시 유료 API 과금으로 전환하지 않고 즉시 중단한다. [source: 2026-12-26-horizon | as-of: 2026-12-26]
- RSS 폴백 URL 자격증명·쿼리스트링 제거, 웹훅 미리보기 토큰 마스킹, 스트림 응답 크기 제한, 프로필 경로 탈출 차단을 적용했다. [source: 2026-12-26-horizon | as-of: 2026-12-26]

## Use cases

- Fieldbook 봇에 `horizon-mcp` 무료 4종 수집 + 호스트 LLM 채점·위키 대조 무키 하이브리드로 일간 AI 오픈소스 글감 레이더를 구축한다(직접 실행). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- 커스텀 4파일 프로필과 고정 라우팅 + Gemini Flash/DeepSeek API(월 $0.55~$1)로 독립형 일간 한국어 브리핑을 운영한다(직접 실행). [source: 2026-12-26-horizon | as-of: 2026-12-26]
- RSSHub를 앞단에 붙여 Reddit·X·GitHub Trending을 표준 RSS로 변환해 Horizon 무료 파이프라인으로 흘려보낸다(아키텍처 확인). [source: 2026-12-26-horizon | as-of: 2026-12-26]

## Related

- [[demolab]] — 본 글의 1차 소스 검증·무키 인라인 SVG 시각화·픽셀 대비 QA 방법론 출처.
- [[opensky]] — Fieldbook 글감 레이더 프로토타입 `history_search` 시드 및 최근 심층 비교 대상.
