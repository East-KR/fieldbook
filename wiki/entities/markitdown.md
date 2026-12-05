---
name: markitdown
description: 여러 파일 형식을 마크다운으로 바꾸는 마이크로소프트의 얇은 파이썬 도구. PDF에서는 글자 추출기에 가깝다. RAG 앞단 파서를 고르거나 MarkItDown이 PDF의 제목·다단·표·스캔본을 어떻게 다루는지 확인할 때 읽는다.
aliases: ["markitdown", "MarkItDown", "마크잇다운", "microsoft/markitdown", "markitdown-mcp", "markitdown-ocr"]
metadata:
  type: tool
  repo: microsoft/markitdown
  homepage: https://github.com/microsoft/markitdown
  license: MIT
  tags: [AI, RAG, 문서 파싱, OCR]
  status: tried
  last_verified: 2026-12-05
  sources: [2026-12-04-pdf-parsers, 2026-12-05-anydoc]
  goals: [llm-app]
  use_when: "단이 하나인 글자 위주 PDF나 코드가 든 문서에서 글자를 바뀌지 않게 꺼낼 때. 코드 들여쓰기와 기호 10/10이 그대로였고 한 장 0.3초였다(1회)."
  avoid_when: "다단 지면(왼쪽·오른쪽 단의 줄이 번갈아 섞임), 제목 구조로 청크를 자를 때(제목 표시가 하나도 없음), 병합 칸 표, 스캔본(OCR은 LLM 플러그인이나 Azure 필요)."
  install_risk: low
  cost: "`markitdown[pdf]` 가상환경 180MB(25 packages), 한 장 0.28~0.34초(1회 측정, 3회 중앙값), 모델 내려받기 없음"
  evidence: one-run
---

## Current picture

- MarkItDown은 PDF, Office 문서, 이미지 등을 마크다운으로 바꾸는 얇은 파이썬 도구다. PDF는 pdfminer와 pdfplumber로 글자를 꺼내고 레이아웃 모델을 쓰지 않는다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 써 본 버전은 markitdown 0.1.10(레포 06dd724), `markitdown[pdf]` 추가 기능만 설치. MIT, 스타 199,741(2026-12-04). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 시험대는 직접 만든 한국어 PDF 여섯 장(제목 3단계, 2단 소식지, 병합 칸 표, 코드 블록, 그림·캡션·숨은 글, 스캔본)과 미리 정한 채점표 22항목이고 문서마다 1회씩 봤다. 구조 태그가 없는 PDF다(`StructTreeRoot` 0건). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 같은 시험대 점수(22점 만점, 1회): [[docling]] 15, [[opendataloader-pdf]] 로컬 14, [[opendataloader-pdf]] 하이브리드 12, [[markitdown]] 6.5. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 잘한 것: 코드 들여쓰기(4칸·8칸·12칸)와 기호 토막 10/10, 표 칸 값 20/20, 숫자 12/12, 속도. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 못한 것: 제목 표시 없음(0/3), 2단 지면에서 [문단 1] 첫 줄 다음에 [문단 4] 첫 줄이 오는 식으로 줄이 섞임(읽기 순서 0/3), 병합 표가 세 조각, 스캔본 0바이트. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 가장 중요한 주의점: README가 밝히듯 프로세스 권한으로 파일과 URL을 읽는다. 서버에서 쓰면 입력 경로를 제한해야 한다(문서 기준). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) PDF에서는 구조 파서가 아니라 글자 추출기다: 22점 중 6.5점으로 셋 중 가장 낮았고, 제목·읽기 순서·스캔본이 모두 0점이었다(1회). 같은 시험대에서 [[docling]] 15점, [[opendataloader-pdf]] 로컬 14점. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 코드 글자는 가장 정확했다: 코드 3항목 2점으로 [[docling]] 1.5점, [[opendataloader-pdf]] 로컬 0.5점보다 높았다. 울타리(```)는 치지 않는다(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) install_risk low: 가상환경 안에서 끝나고, 변환 중 호스트 이름 조회가 0건이었다. 텔레메트리 코드는 찾지 못했다(Azure Content Understanding 변환기의 user-agent 주석만 있음). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (판정) 비용: 180MB, 한 장 0.28~0.34초(1회). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## How to run

- 설치: `uv venv --python 3.12 venv-markitdown && uv pip install 'markitdown[pdf]'` (180MB, 25 packages, onnxruntime 81MB 포함). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 변환: `markitdown 01-headings-ko.pdf -o out/markitdown/01-headings-ko.md`. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (문서 기준) 스캔본 OCR은 `markitdown-ocr` 플러그인에 `llm_client`·`llm_model`을 넘기거나 Azure Document Intelligence·Content Understanding을 쓴다. 키 필요라 실행하지 않았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (문서 기준) `markitdown-mcp`는 HTTP 모드에서 기본으로 localhost에 묶이고 인증이 없다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Observed results

- 한국어 본문 기준 문장 12/12(공백 정규화 뒤), 깨진 글자 0건. 줄바꿈 자리에서는 문단이 갈라졌다("있습" / "니다."). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 글머리 목록의 기호가 사라졌고, 번호 목록은 "1. …" 글자가 남았다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 2단 지면: 표식 7/8만 찾았고 순서가 뒤섞였다. 참고 상자 글이 [문단 8] 사이에 끼었다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 단순 4열 표가 빈 열이 끼어 10열이 됐다. 병합 표는 세 조각으로 갈라지고 "동쪽 밭", "서쪽 밭"이 표 밖 줄로 나왔다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 그림이 있었다는 표시를 남기지 않는다. 캡션 글은 본문에 있다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 1px 흰 글자로 숨긴 문장을 그대로 출력했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- 스캔본(이미지뿐인 PDF) 출력은 0바이트였다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Limits and gotchas

- 변환할 때 stderr에 `Could not get FontBBox from font descriptor because None cannot be parsed as 4 floats` 경고가 수십 줄 나온다(Chromium이 만든 PDF에서). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- PDF에는 레이아웃 분석이 없어 다단 지면은 페이지를 위에서 아래로 훑은 순서로 나온다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Security and privacy

- 변환 중 호스트 이름 조회 0건(파이썬 `socket.getaddrinfo` 훅으로 기록). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (문서 기준) README: MarkItDown은 현재 프로세스 권한으로 I/O를 하므로 신뢰할 수 없는 환경에서는 입력을 걸러야 한다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Use cases

- 코드 글자가 한 자라도 바뀌면 안 되는 기술 문서에서 글자 꺼내기(해 본 것). [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- (아이디어) 제목은 다른 파서 결과에서 가져오고 코드 구간만 MarkItDown 출력으로 바꿔 끼운다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Related

- [[docling]], [[opendataloader-pdf]]와 같은 시험대에서 비교했다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]
- [[opendataloader-pdf]] README의 자체 벤치마크는 markitdown을 0.589(제목 0.000)로 적는다(문서 기준). 이번 시험대에서도 제목 항목이 0점이었다. [source: 2026-12-04-pdf-parsers | as-of: 2026-12-04]

## Office comparison

- [[anydoc]] 0.2.5와 같은 합성 DOCX·PPTX·XLSX를 0.1.10으로 변환했다. PPTX는 좌→우 순서를 지켰고 DOCX 셀 안의 세로줄은 이스케이프하지 않았으며 XLSX 빈 셀에는 NaN을 출력했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 추가 합성4파일에서 동일좌표·서로 다른 생성순서의 두 PPTX 모두 top·left 순서 A→B→C→D였다. 이는 행 우선 정책과 맞았고 다단 문서의 의미를 자동 판단했다는 뜻은 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 중첩·병합 DOCX의 Mammoth 중간 HTML에는 표2개·rowspan2·colspan3이 남았지만 마지막 Markdown은 중첩 구분선이 바깥 행에 들어갔고 span이 없었다. 세로 병합 뒤 빈 첫 자리도 최종 텍스트에서 빠졌다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 동일 수식·입력의 XLSX 캐시30·오래된999·없음은 각각30·999·NaN으로 출력됐고 식은 빠졌다. fullCalcOnLoad=true여도 이 입력에서 재계산하지 않았다. AnyDoc도 같은 캐시를 따라갔다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
