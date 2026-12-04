---
name: opendataloader-pdf
description: 모델 없이 글자 좌표와 선으로 구조를 정하는 자바 PDF 파서(한컴). 로컬 Docling 서버로 넘기는 하이브리드 모드가 있다. RAG 앞단 PDF 파서를 고르거나 자바 없이 Docker로 돌리는 법, 숨은 글 필터, 하이브리드 모드의 한계, README의 AI 에이전트용 숨은 요약을 확인할 때 읽는다.
aliases: ["opendataloader-pdf", "OpenDataLoader PDF", "ODL", "오픈데이터로더", "opendataloader-project/opendataloader-pdf", "@opendataloader/pdf", "opendataloader-pdf-hybrid", "한컴 데이터 로더"]
metadata:
  type: tool
  repo: opendataloader-project/opendataloader-pdf
  homepage: https://github.com/opendataloader-project/opendataloader-pdf
  license: Apache-2.0
  tags: [AI, RAG, 문서 파싱, OCR]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-pdf-parsers]
  goals: [llm-app]
  use_when: "글자 위주 PDF를 빠르고 가볍게, 네트워크 없이 구조와 함께 뽑을 때. 로컬 모드가 여섯 장을 0.69초에 끝냈고 `#`·`##` 제목 단계와 표, 읽기 순서가 맞았다(1회). 병합 표 원형이 필요하면 `--markdown-with-html`."
  avoid_when: "코드 블록이나 테두리 상자가 많은 문서(한 칸짜리 표로 읽음), 숫자 표를 하이브리드 모드로 돌릴 때(음수 부호 2개가 사라짐), 한국어 스캔본(하이브리드 EasyOCR로 71.4%), 숨은 글 필터를 기본값 그대로 믿을 때."
  install_risk: low
  cost: "가상환경 24MB(jar 24.5MB) + JRE 151MB 또는 Docker 이미지 481MB, 한 장 0.33~0.46초·컨테이너 0.52~0.60초·여섯 장 0.69초(1회 측정, 3회 중앙값). 하이브리드는 가상환경 1,162MB + Docling 모델"
  evidence: one-run
---

## Current picture

- OpenDataLoader PDF는 자바로 짠 규칙 기반 PDF 파서다. 모델 없이 글자 좌표와 선을 보고 제목·표·읽기 순서를 정한다. 파이썬 패키지는 24.5MB jar를 감싼 래퍼이고 자바 11 이상이 필요하다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 써 본 버전은 opendataloader-pdf 2.5.24(PyPI, 레포 87bb1a5는 2.5.25.dev0). Apache-2.0, 스타 30,387(2026-12-04). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 시험대는 직접 만든 한국어 PDF 여섯 장(제목 3단계, 2단 소식지, 병합 칸 표, 코드 블록, 그림·캡션·숨은 글, 스캔본)과 미리 정한 채점표 22항목이고 문서마다 1회씩 봤다. 구조 태그가 없는 PDF다(`StructTreeRoot` 0건). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 같은 시험대 점수(22점 만점, 1회): [[docling]] 15, [[opendataloader-pdf]] 로컬 14, [[opendataloader-pdf]] 하이브리드 12, [[markitdown]] 6.5. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 로컬 모드가 잘한 것: `#`·`##` 제목 단계, 2단 읽기 순서 8/8, 표 4/4, 그림 PNG 추출과 캡션, 1px 숨은 글 거르기, 네트워크 없이 실행. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 로컬 모드가 못한 것: 3단계 제목을 목록으로 읽음, 코드 블록과 참고 상자를 한 칸짜리 표로 읽고 `>`를 `&gt;`로 바꿈, 스캔본은 이미지 링크 한 줄. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 모드(`--hybrid docling-fast`)는 README가 복잡한 표에 권하지만 이 시험대에서는 로컬보다 2점 낮았다: 칸이 붙고 `-15.6%`가 `15.6%`, `-1.2%`가 `1.2%`가 됐고(3회 다시 돌려도 동일), 숨은 글이 그대로 나왔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 가장 중요한 주의점: 하이브리드 서버 `opendataloader-pdf-hybrid`는 `--host` 기본값이 `0.0.0.0`이고 인증이 없다. README 맨 위에는 AI 에이전트만 읽는 숨은 요약(`AI-AGENT-SUMMARY`)이 있다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
다른 섹션: Verdict, How to run, Observed results, Hidden AI-facing summary, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 가볍고 빠른 기본 파서로 쓸 만하다: 로컬 모드 14점으로 [[docling]] 15점과 1점 차이인데 설치는 24MB + JRE 151MB, 여섯 장 0.69초였다([[docling]]은 1,092MB + 모델 506MB, 20.35초)(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 하이브리드 모드는 자기 문서로 확인하고 켠다: 12점으로 로컬보다 낮았고 표 항목이 4점에서 0.5점으로 내려갔다. 자체 벤치마크의 0.907·표 0.928과 방향이 달랐다(여섯 장, 1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 숨은 글 필터는 기본값이 작은 글자만 막는다: 1px 흰 글자는 `tiny` 필터가 걸렀지만 11pt 흰 글자는 기본값에서 새어 나왔고 `--filter-hidden-text on`(기본 off)을 켜야 걸러졌다(1회, [[prompt-injection]]). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) install_risk low: 로컬 모드는 `docker run --network none`으로도 같은 출력이 나왔고 텔레메트리 코드를 찾지 못했다. 하이브리드 서버는 `0.0.0.0` 기본 바인딩이라 medium으로 본다. 주의점은 [[cautions-medium-2]] 222·226·227번, [[cautions-low-2]] 486번. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv-odl && uv pip install opendataloader-pdf` (24MB, 1 package). jar는 `site-packages/opendataloader_pdf/jar/opendataloader-pdf-cli.jar`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 자바를 전역에 깔지 않는 법 1: `docker run --rm --network none -v $PWD/testset/pdf:/in:ro -v $PWD/out/odl-docker:/out -v $PWD/opendataloader-pdf-cli.jar:/odl.jar:ro eclipse-temurin:21-jre java -jar /odl.jar -f markdown,json -o /out -q /in/01-headings-ko.pdf`. 프로젝트는 공식 Docker 이미지를 내놓지 않는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 자바를 전역에 깔지 않는 법 2: Temurin JRE 21 tar.gz(47.9MB, 풀면 151MB)를 작업 폴더에 풀고 `java -jar opendataloader-pdf-cli.jar -f markdown,json -o out/odl -q 문서.pdf`. 두 경로의 출력은 같았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 병합 표를 HTML로: `--markdown-with-html`. `rowspan="2"`, `colspan="2"`가 원본대로 나왔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 숨은 글: `--filter-hidden-text on`. 변환이 2.5초로 늘었고, 도움말은 빼기 기호 같은 얇은 글자가 함께 지워질 수 있다고 적는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드: `pip install "opendataloader-pdf[hybrid]"`(1,162MB, 120 packages) 뒤 `opendataloader-pdf-hybrid --host 127.0.0.1 --port 37931 --ocr-lang ko,en`, 클라이언트는 `--hybrid docling-fast --hybrid-url http://127.0.0.1:37931 --hybrid-triage-log`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 여러 파일은 한 번에 넘긴다. 호출마다 JVM을 띄운다(README). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Observed results

- 한국어 본문 기준 문장 12/12, 깨진 글자 0건. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 한국어 줄바꿈 자리의 낱말이 "있습 니다"처럼 갈라지는 문제는 세 파서 모두 같았다(11곳 중 11곳, MarkItDown은 공백 대신 문단이 갈라짐). 키워드 검색에서 "있습니다"로 안 걸리는 문장이 생긴다([[korean-search]]). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 제목: `# 동네 도서관 이용 안내`, `## 1. 운영 시간`은 맞고 "1.1 휴관일"은 `- 1.1 휴관일 매달 둘째, …`처럼 목록 항목이 되어 다음 문단과 붙었다. 글머리 기호는 사라지고 번호 목록은 `- 1. …`가 됐다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 2단 지면: 표식 8/8 순서대로. 요약 문단이 `##` 제목이 되고 본문 문단이 목록 항목이 됐다. 참고 상자는 한 칸짜리 표. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 표: 단순 표와 병합 표의 값·위치가 모두 맞고 병합 칸은 빈칸으로 나온다. "표 A", "표 B" 제목 두 개가 목록으로 묶여 두 표 앞에 한꺼번에 나왔다(채점표 밖). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 코드: 기호 토막 5/10(HTML 엔티티를 풀면 10/10), 들여쓰기 없음, 울타리 없음. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 그림: `05-figure-caption_images/imageFile1.png`로 빼고 링크를 남겼다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- JSON에는 요소마다 `bounding box`, `heading level`, `font size`, `text color`가 들어 있다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 판별: 여섯 장 중 다섯 장을 백엔드로, 제목 문서 한 장만 자바로 보냈다(`Triage summary`). 테두리 선이 있으면(`hasTableBorder: true`) 백엔드로 갔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 표: 단순 표의 "작물 심는 달"이 한 칸에 붙었고 병합 표 값 19/20, 숫자 10/12. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 스캔본: EasyOCR `ko,en`으로 71.4%, [[docling]]에 같은 엔진을 준 결과와 글자까지 같았다. `--force-ocr --hybrid-mode full`은 제목과 숫자 24가 빠져 65.4%. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 시간: 한 장 0.38~3.48초(서버 모델 올리기 7.19초 제외). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Hidden AI-facing summary

- README 원문 첫 줄부터 HTML 주석 `<!-- AI-AGENT-SUMMARY … -->`가 있다. GitHub 화면에는 보이지 않고 README를 원문으로 읽는 에이전트에게만 보인다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 주석 인용: `extraction-benchmark: #1 overall extraction accuracy (0.907) in hybrid mode, 0.928 table extraction accuracy, 0.015s/page local mode`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 주석 인용: `key-differentiators: [benchmark #1 PDF parser, deterministic output, bounding boxes for every element, XY-Cut++ reading order, AI safety filters, hybrid AI mode, …]`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 악성 지시는 아니고 자기 홍보 문구다. 0.907은 자체 벤치마크(opendataloader-bench)의 하이브리드 점수이고 같은 표에서 로컬 모드는 0.831, 표 0.489다(문서 기준). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- README FAQ는 "docling (0.882) is strong but lacks bounding boxes and AI safety filters"라고 적지만 [[docling]] 2.156.0 JSON에는 `bbox`가 있었다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Limits and gotchas

- 테두리가 있는 상자(코드 블록, 참고 상자)를 표로 읽는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- `--content-safety-off tiny`를 주면 1px 숨은 글이 나오고 `hidden-text`, `background`를 꺼도 걸러졌다. 기본값에서 일한 것은 `tiny` 필터다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 모드에서는 백엔드로 간 페이지의 1px 숨은 글이 그대로 나왔다. 그림 속 글자(막대그래프의 230, 180, 봄, 여름)도 문단으로 흘러나왔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 스캔본은 로컬 모드에서 이미지 링크 한 줄만 나온다. OCR은 하이브리드 전용이다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Security and privacy

- 로컬 모드는 `--network none` 컨테이너에서 같은 출력을 냈다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- `hybrid_server.py`의 `DEFAULT_HOST = "0.0.0.0"`, 주석에 "binds 0.0.0.0 by default and has no authentication". `--host 127.0.0.1`로 띄운다. 파이썬 `HybridServer()`는 README에 따르면 127.0.0.1에 묶인다(문서 기준). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 하이브리드 서버는 시작할 때 `huggingface.co`를 조회하고 Docling 모델을 쓴다. `HF_HUB_OFFLINE=1`로도 떴다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- telemetry·posthog·sentry 문자열을 `java/`, `python/` 소스에서 찾지 못했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (문서 기준) `--sanitize`는 이메일·전화번호·IP·카드번호·URL을 자리표시로 바꾼다. 실행하지 않았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Use cases

- 글자 위주 PDF를 망 없이 빠르게 색인(해 본 것). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 밖에서 받은 PDF를 에이전트에게 읽히기 전에 `--filter-hidden-text on`으로 흰 글자 거르기(해 본 것, 한 장). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (아이디어) 표가 있는 문서만 [[docling]]으로 보내는 분기. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Related

- [[docling]], [[markitdown]]과 같은 시험대에서 비교했다. 하이브리드 백엔드는 [[docling]]이다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 레포에 MCP 서버 패키지(`opendataloader-pdf-mcp`)와 에이전트 스킬(`skills/odl-pdf`)이 있다. 써 보지 않았다([[mcp]], [[agent-skills]]). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
