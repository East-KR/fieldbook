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
  sources: [2026-12-05-anydoc, 2026-12-06-genoffice]
  goals: [llm-app, context-cost]
  use_when: "Office 문서의 표를 Markdown으로 옮기며 세로줄 이스케이프와 빈 셀을 보존할 때. 문서별 읽기 순서를 따로 확인한다."
  avoid_when: "슬라이드의 좌우 읽기 순서나 표 병합 범위, 수식 재계산을 자동으로 보장해야 할 때. 스캔 OCR은 로컬 기능이 아니다."
  install_risk: medium
  cost: "기존 Python 환경250MB 재사용; 초기 형식별 변환0.236~3.498ms 각1회, 추가 경계 실험은 시간 미측정·모델 호출0"
  evidence: one-run
---

## Current picture

- `firecrawl-anydoc` 0.2.5는 `anydoc`으로 import한다. Rust 문서 모델을 거쳐 Markdown으로 변환하는 도구이며 읽은 커밋은 `6feb6c2aedd69b97fa8af112ffeb187dcf79986e`다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 초기 DOCX·PPTX·XLSX 각1개에 중첩·병합 DOCX, 동일좌표 생성순서 대조 PPTX2개, 캐시3조건 XLSX를 추가했다. [[markitdown]] 0.1.10과 파일별 동일 SHA256로 비교했고 새4파일·생성 코드·원본 출력·기대값 검사를 공개했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- DOCX 셀의 `A | B`는 이스케이프했고 XLSX 빈 셀은 비워 뒀다. PPTX는 먼저 생성한 오른쪽 상자를 먼저 읽어 화면의 좌우 기대와 어긋났다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 기본 OCR은 reject이며 hosted를 고르면 스캔 문서 전체가 Firecrawl Parse로 간다고 문서와 Python 코드가 설명한다. 이번에는 OCR을 켜지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 중첩 table와 row_span2·col_span3은 실제 Document 모델에 남고 최종 Markdown에서는 평탄화됐다. [[markitdown]]의 Mammoth 중간 HTML에도 같은 구조가 남았다. Fieldbook의 작은 HTML exporter로 모델의 표2개와 span을 실제 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 같은 좌표의 생성순서만 바꾼 PPTX는 AnyDoc 순서가 D→B→C→A /A→B→C→D로 달랐고 MarkItDown은 모두 A→B→C→D였다. 같은 수식·입력의 캐시30/999/없음을 양쪽 모두 따라갔으며 일반 성능·읽기 의미의 우열은 주장하지 않는다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Related.

## Verdict

- (판정) 조건부 추천: 표의 구분 기호와 빈 셀은 [[markitdown]]보다 이번 입력에 더 잘 맞았고, PPTX 좌우 순서는 MarkItDown이 더 잘 맞췄다(각 1회). [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (판정) install_risk medium은 선택 가능한 hosted OCR의 외부 전송 경로 때문이다. 기본 로컬 변환만 실행했으며 주의점 [[cautions-medium-2]] 491번을 참고한다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (판정) 빠르게 끝난 1회 측정은 일반적인 속도 순위의 근거로 쓰지 않는다. 설치 전체 250MB에는 비교 도구와 합성 파일 생성기도 포함된다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## How to run

- `uv venv --python 3.12 work/anydoc/venv` 뒤 `uv pip install --python work/anydoc/venv/bin/python --only-binary :all: firecrawl-anydoc==0.2.5`로 바이너리 휠을 설치했다. 소스 빌드와 전역 설치는 하지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- `anydoc.to_markdown("sample.docx")`를 호출하고 같은 방식으로 pptx·xlsx도 변환했다. 비교 도구는 `MarkItDown(enable_plugins=False).convert(path).text_content`다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- env -i, work 안의 가짜 HOME으로 실행했다. AnyDoc의 hosted OCR은 끄고 MarkItDown 플러그인도 껐다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 공개 `site/examples/anydoc-boundaries/generate.py <inputs>` → `compare.py <inputs> <outputs>` → `verify.py <outputs>`를 Python3.12.13에서 실행했다. 생성기 버전은 python-docx1.2.0·python-pptx1.0.2·openpyxl3.1.5이며 기존 venv 재사용, 새 설치·키·계정 변경 없음이다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Observed results

- DOCX 앞 본문→표→뒤 본문 순서는 양쪽 모두 보존했다. AnyDoc은 원래 첫 행을 헤더로 썼고 MarkItDown은 빈 헤더를 추가했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- DOCX의 가로 병합 행은 양쪽 모두 빈 셀을 붙인 보통 행이 됐고 최종 Markdown에 colspan 정보는 없었다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- PPTX 표와 메모, 장 순서는 양쪽 모두 보존했다. AnyDoc은 RIGHT_SECOND→LEFT_FIRST, MarkItDown은 LEFT_FIRST→RIGHT_SECOND였으며 MarkItDown 코드의 좌표 정렬 경로를 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- XLSX는 매출→재고 시트 제목과 순서를 양쪽 모두 보존했다. AnyDoc은 빈 셀을 비워 두고 MarkItDown은 NaN, 병합 제목의 빈 헤더에 Unnamed를 출력했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- XLSX 수식 캐시 2·1500을 합성 ZIP XML에 직접 넣었고 양쪽 모두 해당 값을 출력했다. 수식 계산 능력을 검증한 것은 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- import·프로세스 시작을 뺀 함수 호출은 AnyDoc DOCX 3.498ms·PPTX 0.429ms·XLSX 0.236ms, MarkItDown 78.930ms·4.797ms·8.857ms였다(각 1회). [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 추가 DOCX는 NEST_BEFORE·INNER_KEY·CODE_A·NEST_AFTER가 양쪽 한 번씩 남았다. AnyDoc은 중첩 행을 `/`·`<br>`로 평탄화하고 세로줄을 이스케이프, MarkItDown은 안쪽 표 구분선을 바깥 행 안에 넣고 세로줄을 그대로 출력했다. 최종 Markdown은 양쪽 span이 없다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 추가 XLSX의 B3=10·B4=20·B5=`SUM(B3:B4)`와 fullCalcOnLoad=true는 같고 저장 캐시만30·999·없음으로 달랐다. 양쪽30·999·결측을 출력하고 수식 문자열은 빠졌다. 결측은 AnyDoc 빈칸/MarkItDown NaN, 병합 범위도 최종 Markdown에서 사라졌다. 이 입력에서 재계산하지 않았다는 결과다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- `to_document`의 origin/covered·row_span/col_span과 안쪽 Table을 JSON으로 저장했다. `model_html.py`는 HTML escape·재귀 table로 표2개·rowspan2·colspan3을 브라우저에서 확인한 실증용이며 AnyDoc 공식 exporter나 전체 서식 지원은 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- Mammoth1.13.0의 실제 중간 HTML도 table2개·rowspan2·colspan3이다. 구조 보존 대안이 AnyDoc만의 고유 기능은 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 추가 비교는 시간을 측정하지 않았다. `verify.py` PASS는 관측한 손실의 재현도 포함하며 완벽한 품질 점수가 아니다. 동일 환경에서 생성2회 manifest 일치, 같은 입력 해시·Python socket 이벤트0·모델 호출0을 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Limits and gotchas

- PDF, 스캔 OCR, 복잡한 실제 문서와 반복 속도 통계는 범위 밖이다. 같은 작은 합성 문서만 형식당 1회씩 봤다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- 표의 병합 범위와 실제 헤더 의미를 보장하지 않는다. 슬라이드 좌우 읽기 순서는 별도로 대조해야 한다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (아이디어) 검색용 Markdown 옆에 원본·중간 모델/HTML·슬라이드 좌표·수식/캐시/병합 JSON을 보관한다. 외부 계산 엔진·범용 수식 검산·적대적 문서·그룹/겹침 슬라이드는 이번 미검증이다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Security and privacy

- Python socket 감사 이벤트는 0건이었고 연결 시도를 거부하는 훅을 뒀다. 네이티브 계층의 모든 패킷을 계측한 결과는 아니다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- (문서·코드 기준) `ocr="hosted"`는 스캔 문서 전체를 Firecrawl Parse에 보낸다. 키가 없어도 경로를 선택할 수 있고 환경변수 FIRECRAWL_API_KEY를 읽을 수 있다. 이번에는 사용하지 않았다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]

## Related

- [[genoffice]] — 같은실제출력5개를0.2.5로추출해DOCX/PPTX수정문구전달과native좌표손실,계산캐시없는XLSX Total빈칸을확인했다. 수식삭제·재계산성공이아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

- [[markitdown]] — 같은 파일로 비교해 표와 좌우 읽기 순서의 차이를 확인했다. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
- [[2026-12-05-anydoc]] — 합성 입력 조건, 출력, 시간, 해석 한계가 있는 원문. [source: 2026-12-05-anydoc | as-of: 2026-12-05]
