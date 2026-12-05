---
name: anydoc
description: Rust 기반 Office·PDF 문서 Markdown 변환기. 동일 합성 DOCX·PPTX·XLSX를 MarkItDown과 비교한 표, 읽기 순서, 시트 구조 결과를 볼 때 읽는다.
aliases: ["AnyDoc", "anydoc", "firecrawl/anydoc", "firecrawl-anydoc", "@firecrawl/anydoc"]
metadata:
  type: tool
  repo: firecrawl/anydoc
  homepage: https://github.com/firecrawl/anydoc
  license: MIT
  tags: [AI, 문서 파싱, RAG]
  status: tried
  last_verified: 2026-12-05
  sources: [2026-12-05-anydoc]
  goals: [llm-app, context-cost]
  use_when: "Office 문서의 표를 Markdown으로 옮기며 세로줄 이스케이프와 빈 셀을 보존할 때. 문서별 읽기 순서를 따로 확인한다."
  avoid_when: "슬라이드의 좌우 읽기 순서나 표 병합 범위, 수식 재계산을 자동으로 보장해야 할 때. 스캔 OCR은 로컬 기능이 아니다."
  install_risk: medium
  cost: "비교·입력 생성 전체 Python 환경 250MB; 형식별 변환 0.236~3.498ms(각 1회), 모델 호출 없음"
  evidence: one-run
---

## Current picture

- `firecrawl-anydoc` 0.2.5는 `anydoc`으로 import한다. Rust 문서 모델을 거쳐 Markdown으로 변환하는 도구이며 읽은 커밋은 `6feb6c2aedd69b97fa8af112ffeb187dcf79986e`다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 직접 생성한 합성 DOCX·PPTX·XLSX 각각 하나를 [[markitdown]] 0.1.10과 같은 파일로 변환했다(형식당 1회). [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- DOCX 셀의 `A | B`는 이스케이프했고 XLSX 빈 셀은 비워 뒀다. PPTX는 먼저 생성한 오른쪽 상자를 먼저 읽어 화면의 좌우 기대와 어긋났다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 기본 OCR은 reject이며 hosted를 고르면 스캔 문서 전체가 Firecrawl Parse로 간다고 문서와 Python 코드가 설명한다. 이번에는 OCR을 켜지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Related.

## Verdict

- (판정) 조건부 추천: 표의 구분 기호와 빈 셀은 [[markitdown]]보다 이번 입력에 더 잘 맞았고, PPTX 좌우 순서는 MarkItDown이 더 잘 맞췄다(각 1회). [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (판정) install_risk medium은 선택 가능한 hosted OCR의 외부 전송 경로 때문이다. 기본 로컬 변환만 실행했으며 주의점 [[cautions-medium-2]] 491번을 참고한다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (판정) 빠르게 끝난 1회 측정은 일반적인 속도 순위의 근거로 쓰지 않는다. 설치 전체 250MB에는 비교 도구와 합성 파일 생성기도 포함된다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## How to run

- `uv venv --python 3.12 work/anydoc/venv` 뒤 `uv pip install --python work/anydoc/venv/bin/python --only-binary :all: firecrawl-anydoc==0.2.5`로 바이너리 휠을 설치했다. 소스 빌드와 전역 설치는 하지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- `anydoc.to_markdown("sample.docx")`를 호출하고 같은 방식으로 pptx·xlsx도 변환했다. 비교 도구는 `MarkItDown(enable_plugins=False).convert(path).text_content`다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- env -i, work 안의 가짜 HOME으로 실행했다. AnyDoc의 hosted OCR은 끄고 MarkItDown 플러그인도 껐다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Observed results

- DOCX 앞 본문→표→뒤 본문 순서는 양쪽 모두 보존했다. AnyDoc은 원래 첫 행을 헤더로 썼고 MarkItDown은 빈 헤더를 추가했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- DOCX의 가로 병합 행은 양쪽 모두 빈 셀을 붙인 보통 행이 됐고 최종 Markdown에 colspan 정보는 없었다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- PPTX 표와 메모, 장 순서는 양쪽 모두 보존했다. AnyDoc은 RIGHT_SECOND→LEFT_FIRST, MarkItDown은 LEFT_FIRST→RIGHT_SECOND였으며 MarkItDown 코드의 좌표 정렬 경로를 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- XLSX는 매출→재고 시트 제목과 순서를 양쪽 모두 보존했다. AnyDoc은 빈 셀을 비워 두고 MarkItDown은 NaN, 병합 제목의 빈 헤더에 Unnamed를 출력했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- XLSX 수식 캐시 2·1500을 합성 ZIP XML에 직접 넣었고 양쪽 모두 해당 값을 출력했다. 수식 계산 능력을 검증한 것은 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- import·프로세스 시작을 뺀 함수 호출은 AnyDoc DOCX 3.498ms·PPTX 0.429ms·XLSX 0.236ms, MarkItDown 78.930ms·4.797ms·8.857ms였다(각 1회). [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Limits and gotchas

- PDF, 스캔 OCR, 복잡한 실제 문서와 반복 속도 통계는 범위 밖이다. 같은 작은 합성 문서만 형식당 1회씩 봤다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 표의 병합 범위와 실제 헤더 의미를 보장하지 않는다. 슬라이드 좌우 읽기 순서는 별도로 대조해야 한다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Security and privacy

- Python socket 감사 이벤트는 0건이었고 연결 시도를 거부하는 훅을 뒀다. 네이티브 계층의 모든 패킷을 계측한 결과는 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (문서·코드 기준) `ocr="hosted"`는 스캔 문서 전체를 Firecrawl Parse에 보낸다. 키가 없어도 경로를 선택할 수 있고 환경변수 FIRECRAWL_API_KEY를 읽을 수 있다. 이번에는 사용하지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Related

- [[markitdown]] — 같은 파일로 비교해 표와 좌우 읽기 순서의 차이를 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- [[2026-12-05-anydoc]] — 합성 입력 조건, 출력, 시간, 해석 한계가 있는 원문. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
