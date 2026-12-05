---
name: open-slide
description: React 발표 프레임워크. 자체5장 HTML·PDF·PPTX 출력과 native 객체 편집, 효과·상태·읽기 순서의 경계를 볼 때 읽는다.
aliases: ["Open Slide", "open-slide", "open-slide/open-slide", "@open-slide/core", "@open-slide/cli"]
metadata:
  type: tool
  repo: open-slide/open-slide
  homepage: https://open-slide.dev
  license: MIT
  tags: [AI×FE, React]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-open-slide, 2026-12-06-genoffice]
  goals: [ui-design]
  use_when: "React로 확정된 발표를 작성하고 HTML·PDF·native 또는 이미지 PPTX로 보낼 때. 결과 파일 검수를 포함한다."
  avoid_when: "모든 CSS·표·차트 의미·현재 React 상태와 이벤트·Office 시각 일치를 자동 보장해야 할 때."
  install_risk: medium
  cost: "클론17MB·프로젝트174MB·출력약3.2MB, npm118패키지, 모델0회; 일반 성능 측정 없음"
  evidence: one-run
---

## Current picture

- 실제 npm core2.6.0·React19.2.8·Vite8.4.1·Node22.23.3으로 자체 가상 도서관5장을 작성·빌드했다. 읽은 SHA는94bd950352398dff9066ef6962dc7b26428fdf9b이며 exporter3파일이 배포본과 같았다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- 공식 메뉴로 HTML·기본/이미지 PPTX 다운로드, PDF는 공식 print 준비 DOM/CSS 뒤 headless Chromium PDF backend를 연결했다. OS 저장창·PowerPoint GUI·데스크톱 앱은 미검증이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- 기본 PPTX는 native p:sp65개·그림2개. python-pptx로 제목S1_EDITED와 fill24AA73을 바꿔 저장·재열기·XML 확인했다. HTML table·막대는 native33개이나 a:tbl/native chart0, 효과 영역은 그림이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- PDF gradient 배경이 제거되고 blur 글자는 검색 텍스트에 없다. live COUNT_2는 새 마운트된 COUNT_0으로 출력되며 정적 HTML의 React 클릭 이벤트는 남지 않았다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- agent.enabled=false, 초기 생성기·스킬 sync·에이전트 SDK·모델·새 로그인 미사용. 원본/출력 HTML의 외부 HTTP(S) 시도0·page error0, 서버 없이 Playwright local route로 실행했다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

다른 섹션: Verdict, How to run, Export boundaries, Security and privacy, Limits, Related.

## Verdict

- (판정) 조건부 추천: 고정 React 발표의 출력과 일부 native 객체 편집은 확인했지만 Office GUI·전체 CSS·표/차트 의미·현재 상태 보존은 보장하지 않는다. 목적별 결과 검수가 조건이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

## How to run

- 공개 `site/examples/open-slide-replay`를 새 work 폴더로 복사한 뒤 project에서 `npm ci --ignore-scripts`, `npm run build`, 루트의 `export_test.py`를 Playwright1.63.0으로 실행한다. 실제 최초 설치는 npm install --ignore-scripts였다. lock·입력·원본/수정 출력·검사 코드를 공개했다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- source는 Page 컴포넌트 배열·meta·notes,1920×1080캔버스다. CLI init이 아니라 수동 프로젝트+core build CLI를 썼다. static route는 `/s/library`다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

## Export boundaries

- PDF5쪽1440×810pt, 기본 PPTX5장13⅓×7½in이다. PPTX 설계px당6350EMU, 사각형 CSS110/540/720/220에 fill114/544/712/212는8px 테두리의 안쪽 차이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- 기본 PPTX4장은 native6·그림2, SVG는 PNG+SVG companion인 그림이며 native path 편집은 확인하지 않았다. 단순 gradient는 gradient fill, blur 문구는 native a:t에 없다. 이미지 PPTX는 장당 그림1·native0이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- PDF 인쇄 코드가 shadow·gradient를 제거한다. computed backgroundImage:none과 렌더된 PDF에서 제거를 확인했다. pypdfium2 추출의 줄바꿈은 정규화해 표식을 비교했다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- 시각적으로 A_LEFT가 왼쪽이나 DOM의 B_RIGHT를 먼저 썼고 HTML/PDF/PPTX 텍스트도 B→A였다. 캔버스 밖 OVERFLOW_TOKEN은 HTML DOM·native PPTX에는 남고 이번 PDF 추출에는 없다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- 실제 viewer 카운터2에서 export하면 HTML/PDF/PPTX는0으로 새 마운트됐다. 내보낸 HTML은 방향키 이동은 되지만 카운터 클릭은0 그대로다. 정적 HTML과 React 앱 build를 구분한다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

## Security and privacy

- 에이전트 패널은 별도 기존 CLI 로그인·SDK 설치 경로다(문서). 이번에는 off, 유료 API·키·권한 설정 변경이 없다. 원본과 출력은 합성 자료이며 감춘 글자가 파일에 남을 수 있어 출력 텍스트도 확인한다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- HTML 출력에 포함된 Geist font는 OFL1.1, runtime은 MIT이며 라이선스를 공개 예시에 보관했다. headless 브라우저 종료·새 서버 없음이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

## Limits

- Office native 렌더의 픽셀·폰트 치환·그룹 해제, 원격 media·복잡한 animation·임의 React, 에이전트 생성 품질·협업·데스크톱은 미검증이다. verify PASS는 한 입력의 손실까지 재현한 결과이며 범용 fidelity 점수가 아니다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]

## Related

- [[genoffice]] — 이전공개합성library.pptx를실제로읽고요소ID로문구수정·재조회했다.5장/native shape65개·새마커확인,slide1.xml만변경됐다. 새로운시각렌더/전체호환성평가는아니다. [source: 2026-12-06-genoffice | as-of: 2026-12-06]

- [[anydoc]] — 발표의 실제 읽기 순서와 객체/텍스트를 분리해 검사한다는 연결점이다. 생성·파싱은 다른 역할이다. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
- [[2026-12-05-open-slide]] — 출력과 재현 입력, 소스·직접 수정 파일이 있는 원문. [source: 2026-12-05-open-slide | as-of: 2026-12-05]
