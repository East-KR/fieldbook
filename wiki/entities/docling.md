---
name: docling
description: PDF 등 문서를 레이아웃·표 모델과 OCR로 읽어 마크다운·JSON으로 바꾸는 로컬 파서. RAG 앞단 PDF 파서를 고르거나 Docling의 기본값(제목 단계, base64 이미지, OCR 언어), 모델 내려받기, 오프라인 실행을 확인할 때 읽는다.
aliases: ["docling", "Docling", "도클링", "docling-project/docling", "docling-slim", "IBM Docling"]
metadata:
  type: tool
  repo: docling-project/docling
  homepage: https://github.com/docling-project/docling
  license: MIT
  tags: [AI, RAG, 문서 파싱, OCR]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-pdf-parsers]
  goals: [llm-app]
  use_when: "병합 칸 표와 다단 지면이 많은 PDF를 RAG용 마크다운으로 바꿀 때. 병합 표를 행마다 값이 반복되는 표로 풀었고 2단 읽기 순서 8/8이 맞았다(1회). `--image-export-mode placeholder --heading-hierarchy`를 같이 준다."
  avoid_when: "코드가 든 문서(코드를 한 줄로 붙이고 `low_stock`을 `low _ stock`으로 바꿈, `--enrich-code`는 글자를 지어냄), 한국어 스캔본을 기본값으로 읽힐 때(4.9%), 한 장에 6초 넘는 속도나 1.6GB 디스크가 부담일 때."
  install_risk: medium
  cost: "가상환경 1,092MB(108 packages, torch 594MB) + 모델 506MB, 첫 변환 231초(모델 받기 포함), 이후 한 장 6.26~13.57초·여섯 장 한 프로세스 20.35초(1회 측정, 3회 중앙값)"
  evidence: one-run
---

## Current picture

- Docling은 페이지를 이미지로 보고 레이아웃 모델이 제목·문단·표·그림 영역을 찾은 뒤 표 구조 모델과 OCR을 붙이는 로컬 문서 파서다. 모델은 첫 실행 때 내려받는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 써 본 버전은 docling 2.156.0(레포 63524cc), macOS, Apple M5 Pro 48GB, Python 3.12.13 가상환경. MIT, 스타 71,436(2026-12-04). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 시험대는 직접 만든 한국어 PDF 여섯 장(제목 3단계, 2단 소식지, 병합 칸 표, 코드 블록, 그림·캡션·숨은 글, 스캔본)과 미리 정한 채점표 22항목이고 문서마다 1회씩 봤다. 구조 태그가 없는 PDF다(`StructTreeRoot` 0건). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 같은 시험대 점수(22점 만점, 1회): [[docling]] 15, [[opendataloader-pdf]] 로컬 14, [[opendataloader-pdf]] 하이브리드 12, [[markitdown]] 6.5. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 잘한 것: 2단 읽기 순서(8/8), 병합 표(머리글을 "상반기 - 수확(kg)"로 합치고 "동쪽 밭"을 행마다 반복), 캡션, 목록. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 못한 것: 제목이 문서 제목부터 소제목까지 전부 `##`, 코드는 울타리를 치지만 한 줄로 붙고 밑줄 주위에 공백, 숨은 글은 그대로 출력, 한국어 스캔본은 기본값으로 4.9%. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 바꿔야 하는 기본값 셋: `--heading-hierarchy`(소제목이 `###`로, 문서 제목은 여전히 `##`), `--image-export-mode placeholder`(기본 `embedded`는 그림을 base64로 박아 10,000바이트, 바꾸면 762바이트), OCR 엔진·언어. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 가장 중요한 주의점: 첫 실행 때 `huggingface.co`에서 506MB, `modelscope.cn`에서 RapidOCR 모델 약 31MB를 받고, 그 뒤에도 실행마다 `huggingface.co`를 조회한다. `HF_HUB_OFFLINE=1`이면 조회 0건이고 출력이 같았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 표와 다단 문서에는 셋 중 가장 낫다: 표 4/4, 읽기 순서 3/3으로 [[opendataloader-pdf]] 로컬과 같았고, 병합 값을 행마다 반복해 줄 단위로 잘라도 뜻이 남았다(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 코드 문서에는 맞지 않는다: 코드 3/3 항목 중 1.5점으로 [[markitdown]](2점)보다 낮았다. `--enrich-code`는 CodeFormulaV2 1,221MB를 더 받고 한 쪽에 239초가 걸렸으며 열한 줄 함수를 두 줄로 끊고 `"#가게-알림"`을 `"#7>|1|-@=]"`로, `$(date +%F)`를 `${date +%F}`로 바꿨다(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) install_risk medium: GB 단위 디스크와 모델 내려받기(huggingface.co, modelscope.cn). PDF 내용이 밖으로 나가는 경로와 텔레메트리 코드는 찾지 못했다. 주의점은 [[cautions-low-2]] 484·485번. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 비용: 한 장 6.26~13.57초(명령마다 모델을 올림), 여섯 장을 한 프로세스에 넘기면 20.35초. [[opendataloader-pdf]] 로컬은 같은 여섯 장이 0.69초였다(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv-docling && uv pip install docling` (1,092MB, 108 packages). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 기본 변환: `docling convert 01-headings-ko.pdf --to md --output out/docling`. 2.156.0에서는 `convert` 하위 명령을 쓴다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- RAG용 권장 옵션: `docling convert 문서.pdf --to md --image-export-mode placeholder --heading-hierarchy --output out/`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 한국어 OCR: `pip install "docling[easyocr]"` 뒤 `--ocr-engine easyocr --ocr-lang ko,en`. EasyOCR 모델 `craft_mlt_25k.pth` 83MB와 `korean_g2.pth` 16MB를 GitHub 릴리스에서 `~/.EasyOCR`에 받는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 오프라인: 모델을 받은 뒤 `HF_HUB_OFFLINE=1 docling convert ...`. 호스트 조회 0건, 출력 동일. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 엔진 옵션 목록: `docling options ocr rapidocr`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Observed results

- 첫 실행 231초: `docling-layout-heron` 받기 34.82초(164MB), `docling-models` v2.3.0 받기 175.33초(342MB), 변환 완료 로그는 225.27초. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- RapidOCR `.pth` 3개(약 31MB)가 `www.modelscope.cn`, `cdn-lfs-cn-1.modelscope.cn`에서 내려와 가상환경의 `site-packages/rapidocr/models`에 들어갔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 한국어 본문 기준 문장 12/12, 깨진 글자 0건. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 한국어 줄바꿈 자리의 낱말이 "있습 니다"처럼 갈라지는 문제는 세 파서 모두 같았다(11곳 중 11곳, MarkItDown은 공백 대신 문단이 갈라짐). 키워드 검색에서 "있습니다"로 안 걸리는 문장이 생긴다([[korean-search]]). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 스캔본: 기본 엔진 RapidOCR의 언어 기본값이 `["ch"]`라 기준 글자의 4.9%만 맞았다. `--ocr-engine rapidocr --ocr-lang korean`은 `ImportError: onnxruntime is not installed.`로 실패했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- EasyOCR `ko,en`으로는 71.4%(132/185자). 제목과 3행 표는 구조까지 나왔지만 "벼룩시장"→"벼륙시장", "돗자리"→"못자리"이고 첫 문단이 "열립니다"만 남았다. 미리 정한 90% 기준 미달. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- JSON 출력(`--to json`)에는 요소마다 `prov`의 `bbox` 좌표가 들어 있다. [[opendataloader-pdf]] README FAQ의 "docling lacks bounding boxes"와 맞지 않는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Limits and gotchas

- 기본 `--image-export-mode`가 `embedded`라 그림이 base64로 마크다운에 들어간다. 그대로 임베딩하면 base64 문자열이 청크를 채운다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 1px 흰 글자로 숨긴 문장을 본문에 그대로 출력했다. 숨은 글 필터는 없다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 본문 속 `=>`를 `=&gt;`로 바꿔 출력했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 모델 내려받기 로그에 HF 토큰 없이 요청한다는 경고가 나온다(`You are sending unauthenticated requests to the HF Hub`). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Security and privacy

- 변환 중 찾은 호스트 이름: 첫 실행 `huggingface.co` 13회, `www.modelscope.cn` 4회, `cdn-lfs-cn-1.modelscope.cn` 3회. 캐시된 뒤에도 실행마다 `huggingface.co` 조회가 있었다(파이썬 `socket.getaddrinfo` 훅으로 기록). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- telemetry·posthog·sentry 문자열을 `docling/` 소스에서 찾지 못했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- VLM 파이프라인, 원격 서비스 옵션(`--enable-remote-services`), MCP 서버는 써 보지 않았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Use cases

- 병합 칸 표가 많은 보고서를 RAG용으로 바꿀 때(해 본 것). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (아이디어) 느리므로 표가 있는 문서만 Docling으로 보내고 나머지는 [[opendataloader-pdf]] 로컬로 처리한다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (아이디어) 한국어 스캔본은 macOS Vision(`ocrmac`) 등 다른 OCR 엔진을 같은 채점표로 다시 잰다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Related

- [[opendataloader-pdf]]의 하이브리드 모드는 로컬 Docling 서버(`docling-fast`)를 백엔드로 쓴다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- [[markitdown]], [[opendataloader-pdf]]와 같은 시험대에서 비교했다. 파싱 뒤 색인은 [[qmd]], [[cognee]], [[hybrid-search]] 쪽이다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
