---
name: headroom
description: 에이전트가 읽을 도구 결과(JSON, 빌드·테스트 로그, HTML, 글)를 LLM에 보내기 전에 로컬에서 압축하고 버린 원본은 hash로 저장해 `headroom_retrieve`로 되찾게 하는 Python 라이브러리·OpenAI/Anthropic 호환 프록시·MCP 서버. FE 도구 출력에서 실제로 얼마나 줄고 무엇이 빠지는지(빌드 로그 원인 줄 누락, hash 없는 손실), 오프라인 설정과 기본 텔레메트리 비콘, 로컬에 남는 원본을 볼 때 읽는다.
aliases: ["Headroom", "headroom", "헤드룸", "headroom-ai", "headroomlabs-ai/headroom", "Headroom Labs", "headroom proxy", "headroom wrap", "headroom mcp serve", "headroom_retrieve", "headroom_compress", "headroom_stats", "compress()", "densify", "CCR", "Compress-Cache-Retrieve", "SmartCrusher", "LogCompressor", "ContentRouter", "Kompress", "kompress-v2-base", "HEADROOM_OFFLINE", "HEADROOM_BEACON"]
metadata:
  type: tool
  repo: headroomlabs-ai/headroom
  homepage: https://docs.headroomlabs.ai/docs
  license: Apache-2.0
  tags: [AI×FE, 토큰, 프록시, MCP]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-headroom, 2026-12-04-caveman, 2026-12-11-rtk]
  goals: [context-cost]
  use_when: "큰 JSON API 응답처럼 구조가 뚜렷한 도구 결과를 에이전트에 넘기기 전에 줄일 때. 주문 JSON이 83,636 → 5,762토큰(93.1%)으로 줄었고 이상 행(취소·결제 실패·음수 금액)은 원본 그대로 남았다(합성 데이터, 1회)."
  avoid_when: "빌드·타입 에러 목록처럼 한 줄도 빠지면 안 되는 출력(Vite 원인 줄이 빠지고 tsc 에러 8개가 hash 없이 사라짐), as-is/to-be 셀 값 비교용 HTML(가운데 값 생략), 짧은 대화. 토큰·비용을 사후에 재는 것은 agentsview 쪽이다."
  install_risk: medium
  cost: "`[proxy]` 설치 3.7초(95개, 가상환경 610MB), 라이브러리 압축 6~605ms, 프록시 왕복 428ms, retrieve한 턴은 원본보다 커짐(9,425 → 11,076토큰)(1회)"
  evidence: one-run
---

## Current picture

- Headroom은 메시지 목록을 받아 같은 형식으로 줄여 돌려주는 도구다. `ContentRouter`가 내용을 JSON·빌드 로그·HTML·글로 판별해 `SmartCrusher`(JSON), `LogCompressor`(로그), HTML 긴 줄 생략, Kompress-v2-base(글, Hugging Face 모델)로 보낸다. 버린 원본은 `~/.headroom/ccr_store.db`에 hash로 저장하고 결과 끝에 `Retrieve more: hash=…` 같은 표시를 단다(CCR). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 쓰는 법: Python `compress(messages)`, `headroom proxy`(OpenAI·Anthropic 호환, 기본 127.0.0.1), `headroom wrap <agent>`, MCP 서버(`headroom_compress`, `headroom_retrieve`, `headroom_stats`). PyPI `headroom-ai` 0.45.0, Apache-2.0, 스타 81,227(2026-12-01). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 직접 써 본 것: `[proxy]` extra를 작업 폴더 uv venv에 설치하고, FE 합성 샘플 6개를 `compress(messages, model="gpt-4o")` 기본값으로 오프라인 압축, 프록시를 가짜 OpenAI 호환 업스트림 앞에 세워 retrieve 왕복, MCP 서버 stdio 호출, 기본값 네트워크 관찰(sandbox-exec로 차단). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 토크나이저: `gpt-4o`는 tiktoken `o200k_base`, Claude 모델도 `o200k_base`로 대신 센다. 어휘 파일이 없으면 다운로드를 시도하고 실패하면 `EstimatingTokenCounter`로 넘어가는데, 추정치(2,446 → 623)가 실제 BPE(3,640 → 1,449)와 크게 달랐다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 결과(tool 결과만, o200k_base): 주문 API JSON 83,636 → 5,762(93.1%), Vite 빌드 실패 로그 9,425 → 490(94.8%), tsc 1,161 → 570(50.9%), 레거시 화면 HTML 49,678 → 27,740(44.2%), Playwright 6,886(0%), webpack 9,813(0%). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 빠진 것: Vite 로그는 원인 줄 `"formatKRW" is not exported by …`와 코드 프레임이 빠지고 rollup 스택만 남음(꼭 남을 줄 1/12). tsc는 에러 24개 중 8개가 hash 없이 사라짐. HTML은 그리드 250행마다 가운데(일자·이름·금액)를 생략. JSON은 `customer: null` 행 하나만 빠짐(11/12). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `mode="agent"`(무손실 densify)는 여섯 샘플 모두 0% 절감, 꼭 남을 줄 전부 유지. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시는 요청에 `headroom_retrieve` 도구를 끼워 넣고, 모델이 부르면 스스로 원본을 꺼내 업스트림을 한 번 더 부른다. 돌아온 원본은 전체를 JSON 문자열로 감싸 11,076토큰으로 원래 로그 9,425토큰보다 컸다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 가장 중요한 주의점: 익명 비콘이 기본으로 켜져 있어(opt-out) 프록시 종료 시 `headroom-beacon.headroom-beacon.workers.dev/v1/logs`로 약 10KB를 POST한다(로그 내용은 없음 확인). 완전한 오프라인은 `HEADROOM_OFFLINE=1`만으로 안 되고 `HF_HUB_OFFLINE=1`, tiktoken 어휘 캐시, `HEADROOM_SKIP_UPSTREAM_CHECK=1`이 더 필요했다. 버린 원본이 로컬 SQLite에 평문으로 남는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 개념 정리는 [[context-compression]](압축 방식과 위험), 핵심 의존성 LiteLLM은 [[litellm]], 압축 전후 비용을 세는 쪽은 [[agentsview]]에 있다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 다른 섹션: Verdict, What it is, How to run, Tokenizer and offline, Observed results, Routing and detection, Proxy and CCR, MCP server, Network and telemetry, Limits and gotchas, Security and privacy, Use cases, Related. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Verdict

- (판정) 큰 JSON 결과 줄이기에 맞다: 주문 API JSON 300건이 93.1% 줄었고 남은 31행(취소 27, 결제 실패 3, 음수 금액 1)이 원본과 바이트 단위로 같았다. 빠진 것은 `customer: null` 행 하나와 첫·끝 행이었다(합성 데이터, 1회). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) 로그 압축은 원인을 조용히 버린다: Vite 실패 로그는 94.8% 줄었지만 원인 줄(`"formatKRW" is not exported by …`)과 코드 프레임이 빠지고 rollup 스택만 남았으며, tsc는 결과가 원본의 50%를 넘어 에러 8개를 hash 없이 버렸고, Playwright·webpack 로그는 라우터 판별 때문에 0%였다. 에러 목록이 중요한 출력은 압축 대상에서 빼고 retrieve 경로를 붙인다([[context-compression]])(1회). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) 되찾기는 절감을 되돌린다: 프록시가 `headroom_retrieve`를 가로채 원본 전체를 JSON 문자열로 다시 실어 그 턴이 11,076토큰으로 원래 로그 9,425토큰보다 컸다. 무손실 `mode="agent"`는 여섯 샘플 모두 0% 절감이었다. 줄어드는 만큼 내용을 버린다고 보고 고른다(1회). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) [[agentsview]]와는 반대쪽 자리다: Headroom은 모델 앞에서 도구 결과를 줄이고 agentsview는 세션이 쓴 토큰·비용과 큰 도구 결과를 사후에 센다. 같은 과제로 전후를 잰 적은 없다(아이디어: Headroom 전후 세션을 agentsview로 비교). 세션 기억을 남기는 `headroom learn`은 실행하지 않았다([[agent-memory]]). [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 "기본으로 켜진 사용 기록 텔레메트리"와 "수백 MB". 익명 비콘이 기본 켜짐이라 프록시 종료 때 약 10KB(통계·모델 이름·OS·무작위 설치 ID, 로그 내용 없음)를 보내고, 시작 때 PyPI 업데이트 확인·LiteLLM 가격표·Hugging Face 모델 받기를 한다([[cautions-medium]] 101번). 버린 원본은 `~/.headroom`에 평문 SQLite로 남고(90번), `headroom mcp install`·`wrap claude`·`learn`은 따로 부르면 에이전트 설정·지침 파일을 고친다(113번, 실행 안 함). `HEADROOM_OFFLINE=1`만으로는 오프라인이 아니고([[cautions-low]] 269번), `[proxy]` 가상환경이 610MB다(325번). 조용한 정보 손실은 238번. 낮추는 법: `HEADROOM_OFFLINE=1`, `HF_HUB_OFFLINE=1`, 미리 받은 어휘 파일의 `TIKTOKEN_CACHE_DIR`, `HEADROOM_SKIP_UPSTREAM_CHECK=1`을 함께 주면 루프백 밖 연결이 0이었다. README 권장 전역 `uv tool install` 대신 프로젝트 venv에 필요한 extra만 넣는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (판정) 비용: 설치 3.7초·610MB, 압축은 라이브러리 6~605ms, 프록시 왕복 428ms였다(1회). 오프라인에서 어휘 파일이 없으면 토큰 수가 추정치로 바뀌어(같은 JSON 75% 대 실제 60%) 절감률이 부풀 수 있으니 토크나이저부터 확인한다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## What it is

- README 문구: "Same answers, fewer input tokens". 2026-01-07 공개, 2026-12-01 기준 스타 81,227개, Apache-2.0. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 배포: PyPI `headroom-ai`(CLI `headroom` 포함), npm `headroom-ai`(TypeScript SDK만, CLI 없음). 핵심 로직 상당수가 Rust로 옮겨져 휠 안에 28MB `_core.abi3.so`가 있다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 실행한 버전은 PyPI 0.45.0(2026-11-22 업로드, macosx_11_0_arm64 휠). 클론한 레포 HEAD는 3fc26ba(2026-11-30), pyproject는 같은 0.45.0에 CHANGELOG Unreleased 항목이 더 있다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- CCR(Compress-Cache-Retrieve): 압축 결과에 hash 표시를 남기고 원본은 `~/.headroom/ccr_store.db`(SQLite, 행마다 `ttl` 1800)에 저장, 모델이 `headroom_retrieve(hash)`로 되찾는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `compress(..., mode="agent")`(줄임 `densify()`)는 되돌릴 수 있는 변환만 하고 왕복 검증에 실패한 메시지는 원본으로 되돌리는 무손실 모드다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## How to run

- 설치(작업 폴더): `uv venv --python 3.13 .venv` → `uv pip install --python .venv/bin/python "headroom-ai[proxy]==0.45.0"` — 패키지 95개, 3.7초, 설치 스크립트 없음(arm64 휠이라 Rust 빌드 없음). 가상환경 610MB(litellm 140MB, onnxruntime 80MB, transformers 57MB, headroom 40MB). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- README 권장 `uv tool install "headroom-ai[all]"`(전역)은 쓰지 않았다. `[all]`은 `[proxy]`에 이미지 OCR, tree-sitter 코드 압축, 임베딩 관련성, HTML 본문 추출 등을 더한다. `[proxy]`만 쓰면 프록시 배너에 `Code-Aware: NOT INSTALLED (pip install headroom-ai[code])`가 뜬다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 라이브러리: `compress(messages, model="gpt-4o")`, 진단은 `diagnostics=True`(메시지마다 `MessageDecision`의 action, 예: `passthrough:lossy_unrecoverable`). 사용자 메시지는 기본값에서 압축하지 않는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시: `headroom proxy --host 127.0.0.1 --port 5680 --openai-api-url http://127.0.0.1:5681/v1`. 응답 헤더 `x-headroom-tokens-before`, `x-headroom-tokens-after`, `x-headroom-tokens-saved`, `x-headroom-transforms`. 대시보드 `/dashboard`, 통계 `/stats`, 상태 `/health`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- macOS에서 프록시는 메모리 할당 튜닝을 위해 `python -P -m headroom.cli`로 자신을 다시 실행한다. 감사 훅 등으로 감쌀 때는 `HEADROOM_MALLOC_TUNING=0`으로 막았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- MCP: `headroom mcp serve`(stdio 기본, `--transport http` 가능, `--proxy-url`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 오프라인으로 돌린 설정: `HEADROOM_OFFLINE=1`, `HF_HUB_OFFLINE=1`, `TIKTOKEN_CACHE_DIR=<o200k_base 어휘 파일을 미리 받은 폴더>`, 프록시는 추가로 `HEADROOM_SKIP_UPSTREAM_CHECK=1`. 이 상태에서 외부 연결 시도 0. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Tokenizer and offline

- `HEADROOM_OFFLINE=1`이어도 tiktoken은 어휘 파일을 `openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken`에서 받으려 했고, 막히자 `Failed to create tokenizer for gpt-4o … Falling back to estimation.` 후 `EstimatingTokenCounter`를 썼다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 같은 200행 JSON 프로브: 추정기 2,446 → 623(75% 절감), 실제 `o200k_base` 3,640 → 1,449(60% 절감). 오프라인 절감률 보고 전에 토크나이저를 확인해야 한다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 어휘 파일은 `curl`로 받아 `TIKTOKEN_CACHE_DIR`에 두었다(파일 이름은 URL의 SHA-1, SHA-256 `446a9538…`이 tiktoken 기댓값과 일치). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 어휘 캐시 후에도 라이브러리 `compress()`는 `huggingface.co`에 연결을 시도했다. 호출 스택은 `huggingface_hub/utils/_detect_agent.py`의 `_fetch_registry`(에이전트 하네스 목록, 하루 한 번)였고 Kompress 모델 로드 시도 중에 생겼다. `HF_HUB_OFFLINE=1`을 주자 사라졌다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 소스상 프록시는 시작할 때 `HF_HUB_OFFLINE=1`을 대신 켜 주지만 라이브러리 `compress()` 경로에는 그 호출이 없다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 오프라인이면 Kompress 모델(`chopratejas/kompress-v2-base`)을 받을 수 없어 글로 분류된 내용은 ML 압축을 건너뛴다. 경고 문구 `Kompress requires onnxruntime or torch. Install with: pip install headroom-ai[proxy]`는 onnxruntime이 설치돼 있어도 나왔다(원인은 오프라인). [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Observed results

- 측정 방법: 샘플을 시스템 메시지 + 사용자 질문 + bash tool_call + tool 결과(샘플 전체)로 감싸 `compress(messages, model="gpt-4o")` 기본값, tool 결과만 tiktoken `o200k_base`로 다시 세고 미리 정한 "꼭 남을 문자열" 개수를 셈. 샘플은 시드 20261201로 만든 합성 데이터. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 주문 API JSON(300건, 283KB): 83,636 → 5,762(93.1%), 605ms, `router:smart_crusher:0.06`. 31행만 남김: `CANCELED` 27, `PAYMENT_FAILED` 3, 금액 -15000인 `DELIVERED` 1. 남은 행은 원본과 바이트 단위로 같았다. 끝에 `{"_ccr_dropped":"<<ccr:439abb343391 269_rows_offloaded>>"}`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 주문 JSON에서 빠진 것: `customer`가 `null`인 `PAID` 행(ORD-20261103-00089), 첫 행과 마지막 행. README는 first/last 경계를 남긴다고 하지만 이번에는 남지 않았다. `"total":12873` 같은 바깥 필드는 유지. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- Vite 빌드 실패 로그(1,004줄): 9,425 → 490(94.8%), 24줄, `router:log:0.04`. 남은 것: `x Build failed in 38.91s`, `error during build:`, rollup 스택 12줄, Sass 경고 2종. 빠진 것: 원인 줄 `"formatKRW" is not exported by "src/utils/currency.ts"`, `SettlementGrid.tsx:7:9` 코드 프레임, `eval` 경고, 동적 import 경고 6개. 표시: `[983 lines omitted: 118 WARN, 119 INFO]`, `Retrieve more: hash=1d13dfb91f15b1993870df92`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (추정) Rollup 원인 줄에 "error" 낱말이 없어 에러로 분류되지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- tsc(53줄, 에러 24개/17파일): 1,161 → 570(50.9%), 23줄, `router:log:0.51`. 앞 12개와 끝 4개, `Found 24 errors in 17 files.`는 남고 가운데 8개가 빠짐. 표시는 `[32 lines omitted: 10 ERROR]`뿐이고 hash가 없다(`cache_key=None`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 레거시 화면 HTML(133KB, 250행 그리드): 49,678 → 27,740(44.2%), `router:html:0.65`. 긴 줄 250개마다 가운데를 `...[249 chars of dense machine-generated content elided]...`로 생략해 주문일자·주문자·결제금액이 빠짐(`2026.11.03` 250번 → 0번). 메뉴 링크 60개, 오류 알림 `ERR-4031`, 조회 조건, 컬럼 머리글은 유지. 끝에 `Retrieve original: hash=a5a1928f03403d0f8a9c2920`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- Playwright 실패 로그(150개 테스트): 0% 절감, `passthrough:lossy_unrecoverable`. webpack 빌드 실패 로그(315줄): 0% 절감, `passthrough:ratio_too_high`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `mode="agent"`: 여섯 샘플 모두 0% 절감, 꼭 남을 문자열 전부 유지, `lossless=True`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 시간: 주문 JSON 0.6초, 나머지 6~274ms(라이브러리). 프록시 경유 Vite 요청 왕복 428ms. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Routing and detection

- 내용 종류 감지(`detect_content_type`): Playwright 로그와 webpack 로그는 `text`(confidence 0.5), Vite·tsc 로그는 `build`(1.0), 주문 JSON은 `json_array`, HTML은 `html`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 로그 감지는 앞 200줄만 보고 그중 10% 이상이 로그 패턴과 맞아야 한다. webpack 로그는 앞 260줄이 `asset js/…chunk.js`라 `text`가 됐다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 같은 webpack 로그를 `LogCompressor`에 직접 넣으면 316 → 26줄, `ERROR in` 줄과 `Module not found` 줄, hash가 남았다. 압축기는 동작하지만 라우터가 보내지 않은 것이다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 라우터는 되찾을 표시를 달 수 없는 손실 압축을 하지 않고 원문을 둔다(`lossy_unrecoverable`). `text`로 분류된 Playwright 로그가 오프라인(Kompress 없음)에서 이 경우였다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `LogCompressor`(Rust)는 결과가 원본의 50% 미만(글자 수 기준, `min_compression_ratio_for_ccr: 0.5`)일 때만 원본을 저장하고 hash 표시를 단다. tsc 로그는 51.1%(3,927 → 2,007자)라 줄은 버리면서 hash는 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Proxy and CCR

- 시작 배너(오프라인): `Security: OFFLINE (all egress disabled)`, `Telemetry: OFF …`, `Mode: cache`. 배너 뒤 `Headroom Proxy started`까지 약 5초. `NODE_EXTRA_CA_CERTS`를 스스로 읽었다(`event=ssl_ca_bundle_loaded env_var=NODE_EXTRA_CA_CERTS … additive=true`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 업스트림이 받은 요청: 메시지는 라이브러리 결과와 같고 시스템 프롬프트는 그대로, 도구 목록에 `headroom_retrieve`(인자 `hash`)가 추가됨, Authorization 헤더는 그대로 전달. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- retrieve 왕복: 모델이 `headroom_retrieve(hash)`를 부르면 프록시가 가로채 로컬에서 원본을 꺼내 assistant tool_call + tool 결과로 붙여 업스트림을 다시 부른다. 클라이언트는 최종 답 하나만 받는다. 로그 `CCR: retrieval tool call on the direct chat path, resolving before replying`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 되찾은 tool 결과는 `{"hash", "original_content", "original_item_count"}` JSON으로 원본 1,004줄 전체(37,849자, 11,076토큰)였다. 원래 로그 9,425토큰보다 크다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `savings_events.jsonl`에는 클라이언트 요청마다 `"saved":8935`가 기록됐고, 원본을 다시 실은 업스트림 호출은 따로 기록되지 않았다. `/stats`의 `compression.ccr_retrievals`는 1이 됐다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시 경유 절감량은 라이브러리와 같았다: 주문 JSON 77,874, HTML 21,938, tsc 591, Playwright 0. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 대시보드 `/dashboard`는 라이트 테마이고 상단에 "Headroom for Teams" 유료 배너가 뜬다. 가짜 업스트림이 사용량 1토큰을 돌려줘서 비용·퍼센트 값은 의미 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## MCP server

- `headroom mcp serve`(stdio): serverInfo `headroom`, protocol `2025-06-18`, 도구 3개 `headroom_compress(content)`, `headroom_retrieve(hash)`, `headroom_stats()`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `headroom_retrieve(hash=1d13dfb91f15b1993870df92)`는 다른 프로세스가 저장한 원본을 같은 `ccr_store.db`에서 꺼냈다(36,319자, `"source": "local"`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `headroom_compress`로 tsc 로그를 줄이면 압축 본문에는 hash 표시가 없지만 응답 JSON에 `"hash": "9e18e592169993a715d79b78"`와 note가 따로 들어 있었다. 라이브러리·프록시 경로에는 같은 로그의 hash가 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `headroom mcp install`(감지한 모든 코딩 에이전트 설정에 등록)은 실행하지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Network and telemetry

- 오프라인 설정을 모두 준 라이브러리 실행과, 3분 넘게 켜 둔 프록시는 루프백 외 연결 시도가 없었다(Python 감사 훅 + 거절·기록 프록시로 확인). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 예외: `/health`(대시보드가 부름)는 업스트림 상태 점검으로 `api.anthropic.com`에 HEAD 요청을 보냈다. OpenAI 호환 업스트림만 지정했는데도 기본 Anthropic 주소였다. 결과는 30초 재사용, `HEADROOM_SKIP_UPSTREAM_CHECK=1`이면 연결 없이 `disabled`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 기본값(HEADROOM_OFFLINE 없음, sandbox-exec로 차단): 시작 시 `pypi.org`(UA `headroom-update-check`, `GET https://pypi.org/pypi/headroom-ai/json`), `raw.githubusercontent.com`(litellm 모델 가격표, `import litellm`만으로 생김), `huggingface.co` 7번(Kompress `prefetching model artifacts`). 종료(SIGINT) 시 `POST https://headroom-beacon.headroom-beacon.workers.dev/v1/logs` 10,175B(UA `headroom-beacon/0.45.0`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 비콘 본문(붙잡아 확인): OTLP logs. resource에 `service.name`, `service.version` 0.45.0, `os.type` darwin, `host.arch` arm64, `headroom.install_id`(무작위), `headroom.stack` proxy. 본문에 모델 이름 `gpt-4o`는 있었고 로그 내용·주문번호·경로·가짜 키는 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 이번에는 프로세스 종료(SIGINT) 때 비콘 전송 시도를 봤다. 끄기: `HEADROOM_BEACON=off`, `DO_NOT_TRACK=1`, `HEADROOM_OFFLINE=1`. `headroom telemetry --show`가 보낼 수 있는 필드 전체를 예시 값으로 보여 준다(엔드포인트 `https://headroom-beacon.headroom-beacon.workers.dev/v1/logs`). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 설치 ID는 온라인 실행에서 `~/.headroom/config/install_id`에 생겼다(오프라인 실행에서는 생기지 않음). [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Limits and gotchas

- 원인 줄에 "error" 같은 키워드가 없는 빌드 로그(Rollup)는 원인이 빠지고 스택만 남을 수 있다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 로그 압축 결과가 원본의 50% 이상이면 줄을 버리면서도 hash를 달지 않아 되찾을 수 없다(tsc 에러 8개). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 로그 종류 감지는 앞 200줄만 본다. 앞부분이 asset 목록 같은 로그는 `text`로 가서 오프라인에서는 압축되지 않는다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- retrieve는 일부가 아니라 원본 전체를 JSON 문자열로 돌려줘 그 턴은 원본보다 커진다(9,425 → 11,076토큰). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- HTML은 긴 줄 가운데를 잘라 셀 값이 사라진다. 구조 질문에는 충분하지만 값 비교에는 쓸 수 없다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `HEADROOM_OFFLINE=1`만으로는 tiktoken 어휘 다운로드와 `huggingface_hub` 하네스 목록 요청을 막지 못했다. 어휘가 없으면 토큰 수가 추정치가 된다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `[proxy]` 설치만으로 가상환경 610MB. objc 경고 `Class MATStreamingSessionDelegate is implemented in both …libonnxruntime.1.32.0.dylib … and …onnxruntime_pybind11_state.so`가 매번 출력됐다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- CCR 저장소 행의 `ttl`이 1800이라 (추정) 30분 뒤에는 hash로 되찾을 수 없다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 같은 종류의 Vite 실패 로그에서 [[caveman]] 프록시는 원인 줄 `"formatKRW" is not exported by …`와 위치를 남겼다(−88.8%, 샘플은 이 노드의 것과 다름, 1회). 빌드 로그를 줄여야 하면 그쪽을 비교해 본다([[context-compression]]). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Security and privacy

- 비콘 기본 켜짐(opt-out). 내용은 통계·모델 이름·OS·무작위 설치 ID이고, 이번 캡처에서 로그 내용·경로·키는 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 버린 원본은 `~/.headroom/ccr_store.db`, 압축 결과는 `~/.headroom/compression_cache.db`에 평문으로 남는다(`formatKRW`, 주문번호가 검색됨). 프록시 로그 `~/.headroom/logs/proxy-<port>.log`와 `savings_events.jsonl`에는 내용이 없었다(`--log-messages`는 기본 꺼짐). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- `/health`가 업스트림(기본 `api.anthropic.com`)에 HEAD를 보낸다. 사내망에서는 `HEADROOM_SKIP_UPSTREAM_CHECK=1`. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 프록시는 기본 127.0.0.1에 열린다. Authorization 헤더는 업스트림에 그대로 전달된다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 다른 에이전트 설정을 바꾸는 명령: `headroom mcp install`(감지한 모든 에이전트), `headroom wrap claude`(Claude Code를 프록시 뒤에서 실행, README상 `--code-memory serena`면 `~/.claude.json`에 Serena MCP 등록, `headroom unwrap`으로 되돌림), `headroom learn`(`CLAUDE.local.md` 기본, `CLAUDE.md`, `AGENTS.md` 등에 씀). 모두 실행하지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 가짜 HOME으로 돌려 실제 `~/.headroom`(이 맥에 원래 있던 것)과 `~/.cache/huggingface`는 바뀌지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Use cases

- 큰 JSON API 응답을 에이전트에 넘기기(해 봄): 93% 절감, 결제 실패·음수 금액 행 유지. 통계적으로 눈에 띄지 않는 문제(`null` 필드 행)는 빠질 수 있다. 사용자 질문이 관련성 점수에 쓰인다(소스 확인). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 빌드·테스트 로그를 코딩 에이전트에 주기(해 봄, 조건부): retrieve 경로(프록시 또는 MCP)를 붙이고 생략 표시가 있으면 원본을 꺼내라고 지시. 꺼내면 그 턴은 원본보다 커진다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (아이디어) 에러 개수가 중요한 tsc·ESLint 출력은 압축하지 않거나 프록시 `--protect-tool-results`로 제외(옵션 설명만 읽음). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 레거시 화면 HTML 읽히기(해 봄): 조회 조건·컬럼 구성 질문에는 충분, as-is/to-be 셀 값 비교에는 부적합. (아이디어) 값 비교는 그리드를 JSON 배열로 뽑아 넘기기. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 사내망·오프라인 프록시(절반 해 봄): 네 가지 설정으로 루프백 밖 연결 0. 사내 LLM 게이트웨이 앞 구성과 답 품질은 미확인. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 맞지 않는 곳: 짧은 대화, 사람이 쓴 글, 원인이 키워드 없는 한 줄뿐인 로그. [source: 2026-12-01-headroom | as-of: 2026-12-01]

## Related

- [[mcp]] — stdio MCP 서버, 도구 3개(`headroom_compress`, `headroom_retrieve`, `headroom_stats`), protocol 2025-06-18. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[claude-code]] — `headroom wrap claude`, `headroom mcp install`, `headroom learn`이 Claude Code 설정·지침 파일을 건드린다(실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agents-md]] — `headroom learn`의 쓰기 대상 중 하나. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[legacy-modernization]] — as-is 화면 HTML을 압축하면 그리드 셀 값이 생략돼 값 비교에 쓸 수 없었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[context-compression]] — 도구 결과·로그를 모델 앞에서 줄이는 개념과 그 위험. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[litellm]] — 핵심 의존성. `import litellm`만으로 GitHub raw의 모델 가격표를 받으려 한다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agentsview]] — 토큰 비용의 다른 쪽. headroom은 도구 결과를 모델 앞에서 줄이고, agentsview는 세션이 쓴 토큰·비용을 사후에 센다. 둘 다 LiteLLM 가격표(`model_prices_and_context_window.json`)를 받으려 했다. (아이디어) headroom 전후 세션을 agentsview로 비교한다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[codex]] — `headroom wrap`이 Codex 같은 에이전트도 프록시 뒤에서 띄운다(실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[llm-gateway]] — 사내 LLM 게이트웨이 앞에 프록시를 두는 구성은 아이디어 단계다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agent-memory]] — `headroom learn`이 지난 세션 실패를 지침 파일에 쓰는 방식. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[cautions]] — 기본 비콘, 평문 원본 저장, 완전하지 않은 오프라인, 조용한 정보 손실.
- [[2026-12-01-headroom]] — 원문 글.
- [[caveman]] — 같은 자리의 로컬 프록시(빌드 로그 원인 줄 유지, Claude Code UA는 통과).
- [[rtk]] — 같은 Vite 실패 로그(1,004줄)를 넣어 비교: Headroom 94.8%(1/12) 대 rtk 훅 기본 1.0%(12/12), 사람이 부르는 `rtk log` 97.5%(1/12, 원인 줄 빠짐), `rtk:posthook` 체인 69.7%(12/12). rtk는 셸 명령이 실행될 때 출력을 줄이고 Headroom은 API 요청의 도구 결과를 줄인다(1회). [source: 2026-12-11-rtk | as-of: 2026-12-11]
