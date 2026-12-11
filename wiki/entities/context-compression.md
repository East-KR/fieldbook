---
name: context-compression
description: 컨텍스트 압축. 에이전트가 읽을 도구 결과·로그·HTML을 LLM에 보내기 전에 줄이는 방식과 그 위험. Headroom으로 FE 도구 출력 6종을 줄여 본 결과(무엇이 줄고 무엇이 빠지는지)와 caveman 프록시의 빌드 로그·JSON 압축(원인 줄 유지, Claude Code 요청은 통과), 버린 원본을 hash로 되찾는 CCR과 그 비용, 토크나이저가 절감률을 바꾸는 문제, 다른 도구가 컨텍스트를 아끼는 방식(compact 검색, 큰 도구 결과 찾기, 중간 결과를 모델에 보내지 않는 코드 모드)을 볼 때 읽는다.
aliases: ["컨텍스트 압축", "context compression", "토큰 압축", "prompt compression", "tool output compression", "도구 결과 압축", "로그 압축", "Retrieve more: hash=", "lossless densify", "토큰 줄이기"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 토큰]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-headroom, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-02-code-mode, 2026-12-04-caveman, 2026-12-04-planning-with-files, 2026-12-04-context-engineering-skills, 2026-12-11-rtk]
---

## Current picture

- 위키의 첫 사례는 [[headroom]]이다. 내용 종류를 감지해(`ContentRouter`) 압축기를 고르고(JSON 행 선택 `SmartCrusher`, 로그 줄 선택 `LogCompressor`, HTML 긴 줄 생략, 글은 ML 모델 Kompress), 버린 원본은 `~/.headroom/ccr_store.db`에 hash로 저장해 `headroom_retrieve(hash)`로 되찾게 한다(CCR). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- FE 합성 샘플 6개(tool 결과만, `o200k_base`): 주문 API JSON 83,636 → 5,762(93.1%), Vite 빌드 실패 로그 9,425 → 490(94.8%), tsc 1,161 → 570(50.9%), 레거시 화면 HTML 49,678 → 27,740(44.2%), Playwright·webpack 로그 0%. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 잘 된 곳: JSON은 이상 행(`CANCELED` 27, `PAYMENT_FAILED` 3, 음수 금액 1)을 원본과 바이트 단위로 같게 남겼다. 사용자 질문이 관련성 점수에 쓰인다(소스). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 빠진 것: Vite 로그의 원인 줄(`"formatKRW" is not exported by …`)과 코드 프레임, tsc 에러 24개 중 8개(hash 없이), HTML 250행의 일자·이름·금액, JSON의 `customer: null` 행. 원인 줄에 "error" 같은 키워드가 없으면 스택만 남을 수 있다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 되찾기의 비용: 프록시가 모델의 `headroom_retrieve` 호출을 가로채 원본을 붙여 업스트림을 다시 부르는데, 돌아온 원본은 JSON 문자열로 감싼 전체(11,076토큰)라 원래 로그(9,425토큰)보다 컸다. retrieve는 일부가 아니라 원본 전체를 돌려줬다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 무손실 모드(`mode="agent"`, `densify()`)는 여섯 샘플 모두 0% 절감이었다. 기본값에서 줄어든 네 샘플(JSON, Vite, tsc, HTML)은 모두 내용을 버렸다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 절감률은 토크나이저에 달렸다: 어휘 파일 없이 추정기로 센 200행 JSON은 2,446 → 623(75%), 실제 `o200k_base`로는 3,640 → 1,449(60%)였다. 오프라인 보고 전에 토크나이저부터 확인한다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 컨텍스트를 아끼는 다른 방식: [[agentmemory]] `memory_smart_search`는 제목·`obsId`만 돌려주고 `expandIds`로 본문을 다시 받게 하고, [[agentsview]] `session diagnose`는 Peak ctx와 큰 도구 결과 목록으로 무엇이 컨텍스트를 채웠는지 보여 준다. [[code-mode]]는 압축 대신 중간 결과를 샌드박스에 두고 스크립트 출력만 모델에 보낸다: 가짜 DevTools 데모에서 MCP 호출 18번이 같을 때 마지막 컨텍스트가 12,800 → 1,845토큰이었다(모델은 부르지 않음). MCP 도구 정의 줄이기는 [[mcp]], 스킬의 컨텍스트 절약은 [[agent-skills]]에 있다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 가장 중요한 주의점: 정보 손실이 조용하다. 에이전트가 원인 줄이 빠진 줄 모르고 작업을 끝낼 수 있고, hash가 없으면 되찾을 수도 없다. 버린 원본은 로컬 SQLite에 평문으로 남는다. 순위는 [[cautions]]. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 두 번째 실측 도구(2026-12-04): [[caveman]] 프록시(`caveman-proxy` bin-v5.1.0, compress 모드, trim-2 `smart_max`)는 합성 Vite 실패 로그 tool_result를 6,892 → 775 o200k(−88.8%)로 줄이면서 원인 줄 `"formatKRW" is not exported by …`와 위치를 남겼다. [[headroom]]은 같은 종류 로그에서 원인 줄을 버렸다(샘플은 다름, 각 1회). 다만 Claude Code 요청(`claude-cli/` 사용자 에이전트)은 MCP 복구 없이는 바이트 그대로 통과시켜 줄이지 않는다. [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-01-headroom | as-of: 2026-12-01]

다른 섹션: How it chooses, What gets lost, Retrieving originals, Tokenizers, Where it fits, Other ways to save context, Not checked, Related.

## How it chooses

- 내용 종류 감지(`detect_content_type`): Vite·tsc 로그는 `build`(1.0), 주문 JSON은 `json_array`, HTML은 `html`, Playwright·webpack 로그는 `text`(confidence 0.5)였다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 로그 감지는 앞 200줄만 보고 그중 10% 이상이 로그 패턴과 맞아야 한다. 앞 260줄이 `asset js/…chunk.js`인 webpack 로그는 `text`가 됐고, 같은 로그를 `LogCompressor`에 직접 넣으면 316 → 26줄로 `ERROR in`·`Module not found` 줄이 남았다. 압축기보다 라우터가 결과를 갈랐다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 라우터는 되찾을 표시를 달 수 없는 손실 압축을 하지 않고 원문을 둔다(`lossy_unrecoverable`). 오프라인(Kompress 없음)에서 `text`로 분류된 Playwright 로그가 이 경우였다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## What gets lost

- Vite 빌드 실패 로그(1,004줄 → 24줄): `x Build failed in 38.91s`, `error during build:`, rollup 스택 12줄은 남고 원인 줄 `"formatKRW" is not exported by "src/utils/currency.ts"`와 `SettlementGrid.tsx:7:9` 코드 프레임이 빠졌다. 꼭 남을 줄 1/12. (추정) 원인 줄에 "error" 낱말이 없어 에러로 분류되지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- tsc(에러 24개/17파일): 앞 12개와 끝 4개, `Found 24 errors in 17 files.`는 남고 가운데 8개가 빠졌다. 결과가 원본의 50% 미만일 때만 원본을 저장하는 규칙(`min_compression_ratio_for_ccr: 0.5`) 때문에 51.1%였던 이 로그에는 hash가 없다(`[32 lines omitted: 10 ERROR]`뿐). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 레거시 화면 HTML(250행 그리드): 긴 줄마다 가운데를 `...[249 chars of dense machine-generated content elided]...`로 생략해 `2026.11.03`이 250번에서 0번이 됐다. 메뉴 링크, 오류 알림 `ERR-4031`, 조회 조건, 컬럼 머리글은 남았다. 구조 질문에는 충분하고 셀 값 비교에는 쓸 수 없다([[legacy-modernization]]). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 주문 JSON: 통계적으로 눈에 띄지 않는 `customer: null` 행과 첫 행·마지막 행이 빠졌다(README는 첫·끝 경계를 남긴다고 함). 바깥 필드 `"total":12873`은 남았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[caveman]] 프록시는 코드 프레임·스택을 `… 8 lines (2 error/fail) …`로 접고 원인 줄을 남겼다. JSON 압축은 뺀 자리에 `{"__caveman_elided__":N,"__caveman_invariants__":"…"}` 요약 객체를 남겼고, 주문 200건 중 62건을 남기며 이상 행 23건을 모두 남겼다(−72.5%, 합성 데이터 1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Retrieving originals

- 압축 결과 끝에 `Retrieve more: hash=…`나 `{"_ccr_dropped":"<<ccr:… 269_rows_offloaded>>"}` 같은 표시가 붙는다. 원본은 `~/.headroom/ccr_store.db`(행마다 `ttl` 1800)에 있다. (추정) 30분 뒤에는 hash로 되찾을 수 없다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시는 요청에 `headroom_retrieve` 도구를 끼워 넣고, 모델이 부르면 스스로 원본을 꺼내 업스트림을 한 번 더 부른다. 클라이언트는 최종 답 하나만 받는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 되찾은 tool 결과는 `{"hash", "original_content", "original_item_count"}` JSON으로 원본 1,004줄 전체(37,849자, 11,076토큰)였다. `savings_events.jsonl`에는 `"saved":8935`만 기록되고 원본을 다시 실은 호출은 따로 기록되지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- MCP 서버의 `headroom_retrieve(hash)`는 다른 프로세스가 저장한 원본도 꺼냈다. 같은 tsc 로그를 `headroom_compress`로 줄이면 응답 JSON에 `"hash"`가 따로 있었지만 라이브러리·프록시 경로에는 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 되찾기는 [[caveman]]에서도 절감을 되돌렸다: query를 줬어도 원본 25,200자 중 25,188자를 다시 실어 그 턴이 원래 요청보다 컸다(o200k 7,642 → 8,726). 되찾기용 원본은 `~/.caveman/ccr.db`에 평문으로 남는다([[cautions-medium-2]] 171번). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Tokenizers

- `gpt-4o`는 tiktoken `o200k_base`로 세고 Claude 모델도 `o200k_base`로 대신 센다. 어휘 파일이 없으면 다운로드를 시도하고 실패하면 `EstimatingTokenCounter`로 넘어간다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 같은 200행 JSON 프로브에서 추정기 2,446 → 623(75% 절감), 실제 BPE 3,640 → 1,449(60% 절감). 추정치로 낸 절감률은 크게 달라질 수 있다. 어휘 파일은 미리 받아 `TIKTOKEN_CACHE_DIR`에 두었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Where it fits

- 큰 JSON API 응답을 에이전트에 넘기기(해 봄): 93% 절감에 이상 행 유지. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 빌드·테스트 로그(해 봄, 조건부): retrieve 경로(프록시 또는 MCP)를 붙이고 생략 표시가 있으면 원본을 꺼내라고 지시한다. 꺼내면 그 턴은 원본보다 커진다. 에러 개수가 중요한 tsc·ESLint 출력은 압축하지 않거나 프록시 `--protect-tool-results`로 뺀다(옵션 설명만 읽음, 아이디어). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 맞지 않는 곳: 짧은 대화, 사람이 쓴 글, 원인이 키워드 없는 한 줄뿐인 로그. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (아이디어) 압축 전후 세션의 토큰·비용을 [[agentsview]]로 비교한다. agentsview는 세션마다 컨텍스트·출력 토큰과 캐시 효율을 보여 준다. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시가 무엇을 압축하는지는 요청 종류로 갈린다: [[caveman]]은 구독 사용자 에이전트(`claude-cli/` 등) 요청을 MCP 복구 없이는 바이트 그대로 통과시키고(바이트를 바꾼 요청이 429를 받은 이력 때문이라는 코드 주석), API 키(PAYG) 요청만 서버 쪽 되찾기로 압축한다. Claude Code를 줄이려면 `caveman claude` 래핑이 필요하다(실행 안 함, [[cautions-low-2]] 409번). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 압축 전후 복구를 훅으로 하는 예: [[planning-with-files]] PreCompact는 "진행을 파일에 적어라" 알림만 내고 파일을 쓰지는 않으며(SKILL.md도 저장을 보장하지 않는다고 적음), SessionStart `compact`가 압축 뒤 계획을 다시 넣는다. 실제 압축 세션에서는 보지 않았다. [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 압축을 가르치는 지식 스킬: [[context-engineering-skills]]의 `context-compression` 스킬은 "tokens-per-task"와 재조회 빈도를 품질 신호로, artifact trail(파일 경로·식별자)은 요약기 밖에서 기록하라고 가르친다. 근거 표(3.70/3.44/3.35, 98.6/98.7/99.3%)는 Factory Research(2025-12-16)의 자체 평가 숫자를 회사 이름 대신 방식 이름으로 옮긴 것이고, 딸린 평가 스크립트의 판정 호출은 stub이다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Other ways to save context

- [[agentmemory]] `memory_smart_search`는 제목·`obsId`만 돌려주고 필요한 것만 `expandIds`로 본문을 다시 받는 compact 방식이다. 이번 질의에서 본문까지 주는 `memory_recall`과 건수·순위가 같았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentsview]] `session diagnose <id>`는 출력 토큰, Peak ctx, 컨텍스트 관측값, 큰 도구 결과 목록을 보여 준다. 무엇이 컨텍스트를 채우는지 먼저 찾는 쪽이다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agentsview]]는 Read·Glob 도구 결과를 기본으로 저장하지 않는다(`result_content_blocked_categories`). 세션 저장 쪽의 크기 줄이기다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[code-mode]]: 모델이 도구를 하나씩 부르는 대신 도구 API를 부르는 스크립트를 쓰고, 중간 결과는 샌드박스에 두고 스크립트가 돌려준 값만 모델에 보낸다. 가짜 DevTools 데모(요청 120개 중 실패 7개)에서 MCP 호출은 둘 다 18번이었고 마지막 답을 쓸 때 컨텍스트는 직접 호출 12,800토큰(도구 결과 11,948), 코드 모드 1,845토큰(코드 616 + 결과 443)이었다. 압축과 달리 버리는 것을 스크립트가 정하므로 결과 모양을 미리 알아야 한다. 호출과 스크립트는 글쓴이가 모델 역할로 만들었다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 반대로 코드 모드의 도구 정의 고정 비용은 더 컸다(도구 4개 서버에서 직접 458토큰, 코드 도구 1개 732토큰). 도구 정의 자체를 줄이는 것은 이름 목록·검색·단계적 공개였다([[mcp]]). [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Not checked

- 확인 못 함: 압축한 입력으로 실제 LLM이 같은 답을 내는지(README의 "same answers"), Kompress-v2-base ML 압축, `[html]` extra가 HTML 결과를 바꾸는지, `ttl` 1800 뒤의 retrieve 실패. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[caveman]] — 도구 결과를 줄이는 로컬 프록시(원인 줄 유지, Claude Code UA는 통과).
- [[planning-with-files]] — 압축 뒤 계획을 훅으로 다시 넣는 스킬.
- [[context-engineering-skills]] — 압축 설계를 가르치는 지식 스킬.
- [[headroom]] — 라이브러리·프록시·MCP 서버로 도구 결과를 압축하고 원본을 hash로 되찾게 하는 도구.
- [[agentsview]] — 세션이 쓴 토큰·비용과 큰 도구 결과를 사후에 보는 쪽.
- [[agentmemory]] — compact 검색 응답.
- [[mcp]] — 도구 정의 수 줄이기, `headroom_retrieve`.
- [[agent-skills]] — 스킬이 컨텍스트를 아끼는 방식.
- [[legacy-modernization]] — as-is HTML 압축에서 셀 값이 빠진 사례.
- [[litellm]] — Headroom의 핵심 의존성.
- [[code-mode]] — 중간 결과를 샌드박스에 두고 스크립트 출력만 모델에 보내는 방식.
- [[cautions]] — 조용한 정보 손실, 평문 원본 저장, 기본 비콘.
- [[rtk]] — 셸 명령 단계에서 출력을 줄이는 방식. 같은 Vite 로그에서 많이 줄이는 일반 로그 필터 `rtk log`(97.5%)는 [[headroom]](94.8%)처럼 원인 줄을 잃었고, 덜 줄이는 `rtk:posthook` 체인(69.7%)은 꼭 남을 문자열 12개를 다 지켰다(1회). [source: 2026-12-11-rtk | as-of: 2026-12-11]
