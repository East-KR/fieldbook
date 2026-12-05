---
name: genoffice
description: Genspark의 Office 편집기와 headless CLI. 실제 DOCX·XLSX·PPTX 생성·구조 편집·원자성, native 엔진·렌더·제공자 경계와 AnyDoc/Open Slide 교차 사례를 볼 때 읽는다.
aliases: [GenOffice, genspark-ai/genoffice, genoffice CLI]
metadata:
  type: tool
  repo: genspark-ai/genoffice
  homepage: https://genoffice.ai
  license: Apache-2.0
  tags: [AI, 오피스]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-genoffice]
  goals: [dev-workflow]
  use_when: "작성한 Markdown·JSON·ops로 로컬 OOXML을 만들고 DOCX/PPTX의 작은 문구를 수정·재조회할 때. 계산과 렌더 런타임은 따로 준비한다."
  avoid_when: "이 소스 CLI 사례만으로 전체 Office 호환성·시각 외형·native 재계산·모델 편집 정확도를 보장해야 할 때."
  install_risk: medium
  cost: "node_modules1.2GB·전체분석클론1.4GB, 모델/유료API0, Electron·native sidecar 미설치"
  evidence: one-run
---

## Current picture

- source0917fd540c77a4f1dada5820fa9a6136db5ecbf2, 루트0.1.0/CLI0.10.0, Node22.23.3/npm10.9.9/Python3.14.7. ignore-scripts 설치 후 소스 CLI만 빌드했다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- 같은합성도서관사실을Markdown·표JSON·슬라이드ops로표현해DOCX/XLSX/PPTX를생성했다. DOCX5블록·1표와PPTX3장·native p:sp6개/그림0개는실제편집·재조회됐다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- XLSX는8셀·수식1개 생성까지성공했지만native sidecar없는환경에서read/edit exit3이었다. B4의SUM(B2:B3)는보존됐고캐시는없었다. 실제계산10·편집성공은아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- DOCX유효편집+unknown op배치와PPTXslide999는exit1·파일hash불변이었다. DOCX공통payload6/8·PPTX37/38불변이며변경member를기록했다. 전체ZIP압축byte동일성·모든문서보존보장은아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- AnyDoc0.2.5로같은출력5개를읽었고마커수정은전달됐지만XLSX Total은캐시없음으로빈칸·수식미출력이었다. 이전Open Slide5장PPTX를실제로GenOffice로읽고편집·재조회해5장·native shape65개와slide1.xml만변경됨을확인했다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

다른 섹션: Verdict, How to run, Boundaries, Cross-tool evidence, Security and limits.

## Verdict

- (판정) 조건부: 작은OOXML생성·DOCX/PPTX구조편집·실패배치보존은확인했다. native계산·시각렌더·일반OfficeGUI호환성·모델AI편집은미검증이다. 설치·경로·로그범위는 [[cautions-medium-2]] 496번을 본다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

## How to run

- 공개 `site/examples/genoffice-replay/README.md`의고정SHA에서 `npm ci --ignore-scripts`·CLIworkspace build후 `replay.py --bundle <dist/genoffice.cjs> --node <absolute-node> --out <new-dir>`를실행한다. 외부절대경로release심볼릭링크가남아있으면거부한다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- fake HOME/TMP/user-data,빈provider설정,작업용audit,GENOFFICE_ALLOWED_ROOTS와사용자앱자동발견을막는없는task-local APP_BIN을지정했다. 실제입력·명령·응답·원본/편집OOXML·해시를공개했다. verify.py는공개저장관측을검사한다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

## Boundaries

- DOCX방이름수정은ROOM_BETA로재조회됐다. 8개중변경2개는word/document.xml·docProps/core.xml이었다. PPTX요소ID setText는새문장으로재조회됐고38개중slide1.xml만변경됐다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- XLSXcreate exit0은formulas_not_cached/cached_values:false경고를동반했다. read/edit exit3이고편집본없음·원본hash불변이다. sidecar를빌드하지않은환경의한계며정상패키지실패가아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- slides audit0은heuristic glyph widths의구조검사다. 실제앱renderer는미설치이며없는명시경로의render exit4/ENOENT는의도한환경검사다. capabilities app:true는설정경로를알릴뿐실행health check가아니었다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- capabilities의search/image_search/image_generation/media_analysis는unavailable이었다. 실제모델·클라우드호출은안했고파일CLI만실행했다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

## Cross-tool evidence

- [[anydoc]] 0.2.5는같은5개output hash로변환했다. Python socket이벤트0·OCRreject이며DOCX/PPTX의수정마커는남고native좌표/편집핸들은Markdown에없었다. XLSX합계행빈칸과수식미출력은원본수식삭제가아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- [[open-slide]]의이전공개library.pptx를실제import/read→요소ID수정→reopen했다.5장·native shape65개·새마커확인,changedpayload는slide1.xml이다. 파일한개의구조사례이며외형·전체호환성·속도벤치마크가아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

## Security and limits

- 원격설치·전역CLI·스킬등록·키·계정·기존설정은사용하지않았다. source의외부절대경로심볼릭링크는대상에접근하지않고클론안링크만해제했다. 원본사용자문서·프로젝트접근없음이다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
- 루트postinstall install-electron을자동실행하지않았다. 앱·sidecar·시각렌더·native재계산·일반OfficeGUI재열기·providerAI편집·복합문서전반은미검증이다. 서버·보이는앱·모델프로세스는없다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]
