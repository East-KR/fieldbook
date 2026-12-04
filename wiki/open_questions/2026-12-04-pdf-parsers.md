실제 한국어 문서(HWP에서 내보낸 PDF, 여러 쪽, 머리글·바닥글)에서도 같은 순위인지: 이번에는 직접 만든 1쪽 PDF 6장뿐이다. 공개 라이선스 문서 묶음이 필요하다.
한국어 스캔본에 맞는 OCR 엔진: macOS Vision(`ocrmac`), RapidOCR korean(onnxruntime 필요), Tesseract kor를 같은 채점표로 재지 않았다. 추가 설치가 필요하다.
opendataloader-pdf 하이브리드가 음수 부호를 지운 원인: 백엔드(docling-fast) 쪽인지 자바 병합 쪽인지 확인하지 않았다. JSON 중간 출력을 비교해야 한다.
한국어 줄바꿈 자리 공백을 없애는 옵션: opendataloader-pdf `--space-ratio`, `--keep-line-breaks`나 후처리로 풀리는지 재지 않았다.
구조 태그가 있는 PDF에서 opendataloader-pdf `--use-struct-tree`가 얼마나 나은지: 시험 PDF가 태그 없는 PDF였다.
세 도구의 MCP 서버(docling MCP, markitdown-mcp, opendataloader-pdf-mcp)와 odl-pdf 스킬: 에이전트 설정을 건드려야 해서 실행하지 않았다.
MarkItDown의 OCR 플러그인과 Azure 변환 품질: 키 필요.
Docling VLM 파이프라인(granite_docling)과 그림 설명 옵션: 모델이 크고 범위 밖이라 실행하지 않았다.
여러 쪽 큰 문서에서의 쪽당 속도: 1쪽 문서만 재서 프로세스 시작 시간이 대부분이다.
