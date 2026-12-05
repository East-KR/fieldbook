---
name: 2026-12-05-open-slide
description: "원문 글: Open Slide 내보내기의 편집 경계. 같은 다섯 장을 여러 형식으로 보내고 실제 객체·효과·현재 상태가 남는 범위를 확인했어요."
metadata:
  type: "article"
  title: "Open Slide 내보내기의 편집 경계"
  date: "2026-12-05"
  repo: "open-slide/open-slide"
  tags: ["AI×FE", "React"]
  reading_minutes: 12
  byline: "github.com/open-slide/open-slide 읽는 데 12분 core 2.6.0"
  human_page: "../../site/2026-12-05-open-slide.html"
---

# Open Slide 내보내기의 편집 경계

같은 다섯 장을 여러 형식으로 보내고 실제 객체·효과·현재 상태가 남는 범위를 확인했어요.

## 요약

직접 쓴 다섯 장을 HTML·PDF·PPTX로 내보내고 실제 PPTX 객체를 수정했어요. 편집·효과·현재 상태가 남는 경계는 달랐어요.

**판정: 출력의 목적을 나눠 검사해요** 기본 텍스트·도형 수정은 확인했어요. 모든 CSS·표 의미·현재 상태와 Office 화면 동일성까지 보장하는 결과는 아니에요.

### 어떻게 동작하나요

1. **React5장**: 같은 합성 입력
2. **공식 메뉴**: 네 출력 경로
3. **검사**: 텍스트·객체·렌더
4. **실제 수정**: PPTX 저장·재확인

### 같은 다섯 장을 여러 출력으로 보냈어요

Open Slide는 React 페이지를 고정1920×1080 캔버스에 그리는 프레임워크예요. 화면 배율과 페이지 이동, 발표 모드와 내보내기를 맡아요. 이번에는 가상의 별빛 도서관 다섯 장을 직접 썼어요. 같은 입력에서 평문·도형·표·막대·SVG·blur·카운터가 HTML·PDF·PPTX에 어떻게 남는지 비교했어요.

실제 패키지는 @open-slide/core2.6.0, React19.2.8, Node22.23.3이고 Vite8.4.1로 빌드했어요. 클론의 소스 SHA와 npm 배포본은 구분했고 exporter 세 파일이 같은 것도 확인했어요. npm 설치는 작업 폴더에서 --ignore-scripts로 했어요. 에이전트 패널은 꺼서 모델·기존 로그인·새 SDK를 사용하지 않았어요.

공식 production UI의 Download 메뉴로 실제 HTML·PPTX 파일을 받았어요. PDF는 공식 인쇄 준비 DOM·CSS를 만든 뒤 headless Chromium의 PDF 저장을 연결했어요. OS 저장창을 조작한 결과는 아니에요. PowerPoint GUI도 열지 않았으므로 파일 구조의 검증과 Office 화면의 픽셀 일치를 구분해서 읽어 주세요.

*[그림] 직접 만든 가상 도서관 발표의 실제 viewer 첫 장이에요. 공식 데모를 사용하지 않았어요.*

### PPTX의 텍스트와 사각형은 실제 바꿔 봤어요

기본 PPTX는 다섯 장에 native p:sp65개와 그림 p:pic2개였어요. 이 수는 React 부품 수가 아니에요. 글자·셀 배경·테두리가 별도 객체로 나뉠 수 있어요. 첫 장은 native8개이고 그림은 없었어요. 이미지 속 글자를 보고 편집 가능하다고 추정하는 대신 실제 파일을 수정했어요.

python-pptx로 첫 제목의 S1\_COVER를 S1\_EDITED로 바꾸고 사각형 채움을24AA73으로 바꿔 저장했어요. 수정된 파일을 다시 열고 a:t와 색 XML을 확인했어요. 제목과 그 도형은 실제 native 객체였어요. 다만 Office의 글꼴 치환·줄바꿈·도형 메뉴까지 시험한 것은 아니에요. 수정 파일도 공개해서 직접 확인할 수 있어요.

세 번째 장의 HTML table과 CSS 막대는 native33개였지만 a:tbl과 native chart는0개였어요. 개별 글자와 막대를 고치는 것과 표 행 추가·차트 데이터 편집은 달라요. 좌표도 원본 설계px당6350EMU 기준으로 봐야 했어요.8px 테두리의 안쪽 fill 차이와 실제 크기 손실을 구분해 검사했어요.

*[그림] 실제 PPTX 객체 수와 수정 저장 결과예요. 객체 편집과 Office GUI 검증을 구분했어요.*

### PDF와 효과의 편집 경계가 보였어요

기본 PPTX의 네 번째 장은 native6개·그림2개였어요. blur 영역의 RASTER\_LABEL은 그림으로 남고 native 텍스트에는 없었어요. 단순 SVG는 PNG fallback과 SVG companion이 있는 그림 객체였어요. SVG 파일이 있다는 사실만으로 선과 원이 native 도형이 됐다고 말할 수는 없어요. Office에서 그룹 해제하는 동작도 미검증이에요.

PDF는 다섯 쪽1440×810pt였고 pypdfium2로 모든 쪽을 렌더했어요. 인쇄 준비 코드가 shadow와 gradient 배경을 없애는 것을 읽었고 실제 print DOM의 backgroundImage도 none이었어요. 렌더된 PDF에서도 gradient가 사라졌어요. blur 글자는 보였지만 텍스트 추출에는 RASTER\_LABEL이 없었어요. 표현과 검색 가능성이 다른 경계예요.

이미지 PPTX 메뉴도 같은 덱으로 실행했어요. 이 파일은 장마다 그림1개, native0개였어요. 기본 방식과 이미지 방식은 편집 대상을 다르게 남겨요. 기본 PPTX의 단순 gradient는 gradient fill이었지만 모든 CSS 효과가 native라는 보장은 아니에요. 수신자가 무엇을 수정해야 하는지에 따라 출력 방식을 고르고 실제 viewer에서 검수할 필요가 있어요.

*[그림] 같은 네 번째 장의 실제 viewer와 실제 PDF 렌더예요. PDF 준비에서 gradient 배경이 빠졌어요.*

### 시각 순서와 파일의 텍스트 순서는 달랐어요

두 번째 장의 A\_LEFT는 왼쪽, B\_RIGHT는 오른쪽에 놓았어요. 소스에서는 오른쪽을 먼저 만들었어요. HTML 텍스트와 PDF 추출, PPTX native 텍스트 모두 B\_RIGHT가 먼저였어요. 시각적으로 잘 보인다고 텍스트를 읽는 도구도 같은 순서를 따른다고 추정하면 놓치는 사례였어요.

BACK\_BOX와 FRONT\_BOX는 z-index로 겹치게 두었어요. 이번 파일의 좌표·객체와 원본 배치를 대조했지만 복잡한 DOM의 모든 페인트 순서나 Office 픽셀 일치를 증명한 것은 아니에요. 의미 순서가 필요한 발표는 소스의 순서를 정하고 추출된 텍스트도 확인하는 편이 좋겠어요. 한 쌍의 상자를 일반 규칙으로 넓히지 않아요.

다섯 번째 장에는1080 높이 밖 y1120에 OVERFLOW\_TOKEN을 넣었어요. 화면에서는 보이지 않지만 HTML DOM과 기본 PPTX native 텍스트에는 남았어요. PPTX 좌표도 캔버스 아래였고 이번 PDF 추출에는 없었어요. 보이지 않는 글자가 결과 파일에서 지워졌다고 가정하지 말고 공개할 출력의 실제 텍스트·객체를 확인해야 해요.

*[그림] 왼쪽 A\_LEFT보다 DOM의 B\_RIGHT를 먼저 썼어요. 세 출력의 추출 순서도 B가 먼저였어요.*

### 현재 값과 React 이벤트는 함께 저장되지 않았어요

원본 viewer에서 카운터를 두 번 눌러 COUNT\_2를 확인한 뒤 내보냈어요. HTML·PDF·기본 PPTX 모두 COUNT\_0을 담았어요. exporter가 페이지를 새로 마운트하는 소스 경로와 맞았어요. 현재 화면의 React 상태를 직렬화하는 기능으로 보면 안 되는 결과예요. 확정된 값은 소스나 입력 데이터에 반영하고 다시 생성해야겠어요.

내보낸 HTML은 다섯 장을 방향키로 이동할 수 있었고 외부 요청이나 실행 오류 없이 열렸어요. 하지만 카운터를 누른 전후가 모두 COUNT\_0이었어요. 페이지 HTML·CSS와 발표 이동 스크립트가 남는 것과 React의 이벤트 핸들러가 남는 것은 달랐어요. 정적 발표 내보내기를 일반 앱 배포와 구분해야 해요.

HTML/PPTX는 공식 메뉴의 실제 다운로드이고 PDF는 공식 print 준비 뒤 Chromium PDF backend를 쓴 경로예요. 다운로드 파일과 원본 React, npm lock, headless 검사 코드를 공개했어요. 테스트는 서버 포트를 열지 않고 Playwright가 로컬 dist를 응답하는 방식이에요. 원본과 출력 HTML 모두 외부 HTTP(S) 시도0건·page error0건이었어요.

*[그림] viewer의 COUNT\_2와 내보낸 HTML의 COUNT\_0이에요. 정적 HTML에서는 눌러도 값이 바뀌지 않았어요.*

### 마치며

조건부로 써 볼 만해요. React로 쓴 덱을 여러 형식으로 내보내는 흐름과 기본 텍스트·도형의 수정 가능성을 실제로 확인했어요. 동시에 표·차트의 의미, 효과의 이미지 변환, PDF에서 빠지는 배경과 정적 HTML의 상태 경계를 봤어요. 무엇을 고칠 수 있어야 하는지 정한 뒤 출력물을 선택하는 도구로 보는 편이 맞겠어요.

공개 verify.py의 PASS는 이런 관측과 손실이 재현됐다는 뜻이에요. 범용 fidelity 점수나 Office GUI 정상 동작 점수는 아니에요. 수정된 PPTX와 원본도 함께 남겼어요. 파일에 native 객체가 있다는 증거와 실제 Office 환경에서의 시각 검수는 별도예요. 원격 이미지·동영상·복잡한 애니메이션과 여러 viewer는 미검증이에요.

에이전트 패널·데스크톱 앱·협업·모델 생성 품질은 실행하지 않았어요. 새 로그인·유료 API·보안 권한 변경도 없었어요. 설치는 프로젝트 안에 두고 headless 브라우저는 종료했어요. 자동 작성 도구의 능력으로 포장하지 않고 이번에 확인한 코드 작성·고정 덱·내보내기 범위로 판단을 남겨요.

1. **정적 발표**: HTML·PDF 결과를 봐요
2. **부분 편집**: native 객체를 검사해요
3. **시각 스냅샷**: 이미지 PPTX를 구분해요
4. **공통 검수**: 상태·순서·효과를 확인해요

### 써 보니

**된 것**

- 다섯 장의 HTML·PDF·PPTX 출력
- native 텍스트·fill 실제 수정 저장
- 그림·초기 상태·텍스트 순서 경계 확인

**안 된 것 · 아쉬운 것**

- 모든 CSS·표·차트의 native 편집
- 현재 React 상태·이벤트 직렬화
- Office GUI 픽셀 일치·에이전트 품질

### 어디에 써먹을 수 있을까

- **React로 발표를 반복 생성할 때** [해 봤어요]: 다섯 장을 직접 작성·빌드·내보냈어요. 확정된 데이터의 정적 발표에 살펴볼 수 있고 에이전트 생성 품질은 미검증이에요.
- **수신자가 PPTX 일부를 고칠 때** [일부만 해 봤어요]: native 제목과 사각형 색은 수정 저장했어요. 그림 효과와 표·차트 의미까지 편집되는 것은 아니며 Office 검수가 남아요.
- **읽기 전용 발표를 배포할 때** [해 봤어요]: HTML 이동과 PDF 생성은 작동했어요. React 이벤트·현재 상태와 PDF 효과 변화가 있어 정적 출력의 요구부터 확인해야 해요.
- **내보내기를 회귀 검사할 때** [아이디어]: 아이디어예요. 표식·좌표·객체·캡처를 고정 입력에 붙일 수 있겠어요. 여러 Office 렌더러의 픽셀 검사는 구현하지 않았어요.

### 바로 시작하려면

공개 README에 npm ci·build·headless export·검사 명령이 있어요. 소스와 원본·수정 출력 파일도 함께 공개했어요.

```
cp -R site/examples/open-slide-replay work/open-slide/replay
```

## 세 줄 요약

- Open Slide는 React로 쓴 발표를 1920×1080 캔버스에서 보여 주는 프레임워크예요. 직접 만든 다섯 장으로 HTML·PDF·PPTX와 이미지 PPTX를 내보냈어요.
- 기본 PPTX는 네이티브 도형 65개·그림 2개였어요. 실제 텍스트와 도형 색을 바꿔 다시 저장했지만 표·차트 의미와 모든 효과가 편집 가능한 것은 아니었어요.
- PDF의 그라데이션 제거, 초기 상태로 다시 그리는 내보내기, 정적 HTML의 이벤트 손실을 확인했어요. 배포와 편집의 목적을 나눠 출력물을 검사하는 조건으로 추천해요.

> **주의: 내보내기 범위와 확인 방법**
>
> 실제 공개 패키지의 공식 메뉴를 눌렀어요. PDF는 공식 인쇄 준비 DOM·CSS를 만든 뒤 headless Chromium의 PDF 저장을 연결했어요. OS 저장창과 PowerPoint GUI는 조작하지 않았어요. PPTX의 객체·텍스트·좌표·수정 저장은 파일과 소스로 확인했으며 Office 화면의 픽셀 일치는 미검증이에요.

React로 만든 발표를 PPTX로 보내면 무엇이 남을까요? 화면이 닮은 것과 글자·도형을 다시 고칠 수 있는 것은 다른 요구예요. 공식 데모를 보는 대신 별빛 도서관이라는 가상 발표 다섯 장을 만들었어요. 한 캔버스 안에 평문·사각형·표·막대·SVG·blur·사용자 상태를 넣고 같은 요소가 각 출력에서 어떤 형태가 되는지 확인했어요.

원본과 출력은 [공개 재현 폴더](examples/open-slide-replay/README.md)에 있어요. [내보낸 HTML](examples/open-slide-replay/outputs/html/library.html), [PDF](examples/open-slide-replay/outputs/library.pdf), [기본 PPTX](examples/open-slide-replay/outputs/library.pptx), [실제 수정한 PPTX](examples/open-slide-replay/outputs/library-edited.pptx), [이미지 PPTX](examples/open-slide-replay/outputs/library-image.pptx)를 직접 대조할 수 있어요. 실제 기관·계정·이용 기록은 없고 모델도 호출하지 않았어요.

## React로 쓰고 프레임워크가 발표 화면을 맡아요

[고정 소스](https://github.com/open-slide/open-slide/tree/94bd950352398dff9066ef6962dc7b26428fdf9b)에서 Open Slide는 각 장을 React 컴포넌트로 만들고 고정 캔버스의 배율·이동·발표 모드를 제공해요. 페이지 컴포넌트 배열을 default export하고 meta·notes를 붙이는 방식이에요. 그 위에 편집·댓글·에이전트 패널도 있지만 이번에는 발표 작성과 내보내기만 직접 시험했어요.

에이전트 패널은 기존 Claude Code·Codex CLI 로그인을 연결하는 별도 기능이에요. 공식 문서에는 처음 열 때 SDK를 workspace에 설치한다고 적혀 있어요. 이 경로의 비용이나 권한을 이번 출력 실험과 합치지 않았어요. 프로젝트 config에서 agent.enabled=false로 두고 초기 생성기와 스킬 동기화도 실행하지 않았어요. 직접 작성한 React 파일을 npm 패키지의 build CLI로 빌드했어요.

*[그림] 직접 작성한 합성 발표 첫 장의 실제 Open Slide viewer 화면이에요. 공식 데모를 캡처한 것이 아니에요.*

## 사용 버전과 같은 입력을 남겼어요

| 항목 | 실제 조건 |
| --- | --- |
| Node / npm runtime | 22.23.3 |
| @open-slide/core | 2.6.0 공개 npm 패키지 |
| React / react-dom | 19.2.8 / 19.2.8 |
| Vite / Playwright | 8.4.1 / 1.63.0 |
| 파일 검사 | python-pptx 1.0.2, pypdfium2 5.15.2 |
| 읽은 소스 SHA | 94bd950352398dff9066ef6962dc7b26428fdf9b |

공개 배포본과 읽은 HEAD의 의존성 범위가 조금 달랐어요. 실제 설치 결과는 package-lock에 고정했고 HTML·PDF·PPTX exporter 세 소스 파일은 클론과 배포본이 같았어요. 저장소 전체를 설치·빌드한 실험은 아니에요. 패키지 스크립트를 읽은 뒤 작업 폴더에서 npm install --ignore-scripts로 118개 패키지를 설치했어요. 전역 설치나 원격 설치 스크립트는 없었어요.

```
cp -R site/examples/open-slide-replay work/open-slide/replay
mkdir -p work/open-slide/replay/shots
cd work/open-slide/replay/project
npm ci --ignore-scripts --no-audit --no-fund
npm run build
cd ..
uv run --quiet --with playwright==1.63.0 python -I export_test.py
```

처음 실행에는 install, 재현에는 공개 lock을 쓰는 ci를 적었어요. 프로젝트의 [다섯 장 원본](examples/open-slide-replay/project/slides/library/index.tsx)과 package.json·lock·config를 그대로 공개했어요. 생성기를 통한 설치나 임의 에이전트가 발표를 만드는 품질을 검증한 결과는 아니에요. 읽은 저장소는 MIT, GitHub 조회 당시 스타는 10,277개였어요. 숫자는 실행 품질의 근거로 쓰지 않아요.

서버는 띄우지 않았어요. Playwright가 https://open-slide.local 요청을 가로채 build의 dist 파일로 응답하게 했어요. 가상 주소가 실제 DNS로 나가는 구조가 아니에요. 공식 경로는 `/s/library`였고 메뉴·컴포넌트는 실제 production 빌드 그대로예요. 외부 HTTP(S) 시도는 막고 기록했으며 원본·내보낸 HTML 검사 모두 외부 시도 0건, 브라우저 실행 오류 0건이었어요.

## 다섯 장에 다른 경계를 넣었어요

| 장 | 입력 | 확인할 것 |
| --- | --- | --- |
| 1 | 제목·둥근 사각형·pill | native text·도형 편집 |
| 2 | DOM 오른쪽 먼저, 겹친 앞뒤 상자 | 시각 순서·텍스트 순서·쌓임 |
| 3 | HTML table·CSS 막대 | 표·차트의 의미와 객체 종류 |
| 4 | gradient·blur·단순 SVG | 벡터·이미지 경계와 PDF 차이 |
| 5 | 클릭 카운터·캔버스 밖 글자 | 현재 상태·이벤트·숨은 텍스트 |

제목 표식 S1\_COVER부터 S5\_STATE까지 페이지마다 달리 넣었어요. 일반 문장뿐 아니라 고유 표식을 두면 텍스트가 어느 출력에 남았는지 확인하기 쉬워요. 원본 viewer에서 페이지를 이동해 캡처하고 마지막 장의 카운터를 실제로 두 번 눌렀어요. 그 뒤 같은 공식 Download 메뉴로 각 형식을 받았어요. 입력과 별개로 그림을 그려 출력이라고 붙이지 않았어요.

## PPTX에는 실제 텍스트와 도형이 있었어요

기본 내보내기의 pptx를 ZIP으로 열고 다섯 slide XML을 읽었어요. 전체 p:sp는 65개, p:pic은 2개였어요. p:sp는 텍스트 상자·도형 같은 네이티브 객체이고 p:pic은 그림이에요. 이 숫자는 React 컴포넌트 수와 같지 않아요. 테두리와 셀 배경이 별도 도형이 될 수 있거든요. 첫 장은 native 8개·그림 0개였어요.

*[그림] 실제 PPTX 객체 수와 수정 파일 검증 결과예요. 수정은 python-pptx·OOXML로 확인했고 PowerPoint GUI 동작은 미검증이에요.*

형태만 보고 편집 가능하다고 말하지 않으려고 실제 파일을 바꿔 봤어요. python-pptx로 첫 장 제목 run의 S1\_COVER를 S1\_EDITED로 바꾸고 사각형 fill을 24AA73으로 바꿨어요. 저장한 library-edited.pptx를 다시 열어 텍스트와 색을 확인했고 XML의 a:t·srgbClr 값도 검사했어요. 평문 제목과 그 사각형은 이미지 속 글자가 아니라 수정 가능한 native 객체였어요.

```
for run in paragraph.runs:
    run.text = run.text.replace("S1_COVER", "S1_EDITED")
shape.fill.solid()
shape.fill.fore_color.rgb = RGBColor(36, 170, 115)
prs.save("library-edited.pptx")
```

좌표 단위도 확인해야 했어요. 출력은 물리적으로 13⅓×7½인치이고 캔버스의 한 설계 px가 6,350 EMU였어요. 일반적인 96dpi의 9,525 EMU로 나누면 잘못된 축소로 보일 수 있어요. 원본 사각형 CSS는 x110·y540·w720·h220, 출력 fill은 x114·y544·w712·h212였어요. 8px 테두리의 안쪽 fill이라는 차이와 좌표 손실을 구분했어요.

세 번째 장의 table과 막대는 native 33개였지만 a:tbl과 native chart는 0개였어요. 셀 글자·선·막대를 개별적으로 고칠 수 있는 것과 PowerPoint 표의 행 추가나 차트 데이터 편집은 달라요. 이번 결과는 후자를 제공하는 근거가 아니에요. 표·차트의 의미가 필요한 작업은 원본 데이터와 연결을 따로 남겨야 해요.

## 효과가 있는 부분은 이미지가 됐어요

네 번째 장은 native 6개와 그림 2개였어요. blur가 있는 RASTER\_LABEL 영역은 그림으로 남았고 native a:t에서 그 글자가 빠졌어요. 단순 SVG도 PNG fallback과 SVG companion을 가진 그림 객체였어요. SVG 파일을 포함했다는 사실을 개별 선·원이 native 도형이 됐다는 말로 바꾸면 안 돼요. SVG의 그룹 해제·편집이 실제 Office에서 되는지는 이번에 시험하지 않았어요.

[PPTX exporter](https://github.com/open-slide/open-slide/tree/94bd950352398dff9066ef6962dc7b26428fdf9b/packages/core/src/app/lib/export-pptx.ts)는 DOM을 측정해 native 객체를 만들고 표현하기 어려운 효과만 raster 처리하는 흐름이에요. 설치한 소스의 measure와 raster 경로, 실제 이미지 관계와 SVG 파일을 함께 확인했어요. 이번 단순 gradient는 기본 PPTX의 gradient fill로 남았어요. CSS 전체를 언제나 native로 바꿔 준다는 범용 보장으로 읽지는 않아요.

공식 이미지 PPTX 메뉴도 같은 발표로 실행했어요. 그 결과는 각 장 그림 1개, native 도형 0개였어요. 총 다섯 장을 그대로 보낼 목적과 개별 글자·도형을 고칠 목적의 선택지가 나뉘는 거죠. 이미지 방식은 픽셀 표현을 택하면서 객체 편집을 포기하는 경로예요. 실제 Office 렌더러의 최종 모양까지 검증한 것은 아니에요.

## PDF는 그라데이션을 그대로 남기지 않았어요

*[그림] 왼쪽은 실제 viewer, 오른쪽은 실제 PDF를 렌더한 네 번째 장이에요. 인쇄 준비에서 그라데이션 배경이 사라졌어요.*

웹 PDF 메뉴는 파일을 바로 내려받는 대신 페이지를 인쇄용 DOM에 새로 마운트하고 window.print를 호출해요. 이번 headless 환경에서는 window.print를 신호로 바꾼 뒤 같은 DOM·CSS를 Chromium page.pdf로 저장했어요. 그 후 afterprint를 보내 정리했어요. 공식 인쇄 준비와 실제 PDF backend를 연결한 실험이며 macOS 저장창을 자동 조작한 결과는 아니에요.

PDF는 5쪽, 한 쪽 1440×810pt였어요. 1920×1080 CSS 캔버스의 16:9 비율과 맞았어요. pypdfium2로 모든 페이지를 렌더하고 텍스트도 꺼냈어요. 일부 표식은 줄바꿈 사이에 나뉘어 텍스트 검사에서 공백을 정규화했어요. 추출기의 줄바꿈을 보고 곧바로 화면 글자가 사라졌다고 판단하지 않았어요.

실제로 사라진 것은 gradient 배경이었어요. [PDF 소스](https://github.com/open-slide/open-slide/tree/94bd950352398dff9066ef6962dc7b26428fdf9b/packages/core/src/app/lib/export-pdf.ts)는 인쇄 지연을 줄이려고 그림자를 제거하고 neutralizeGradientBackgrounds를 호출해요. 인쇄 DOM의 computed backgroundImage도 none이었고 PDF 렌더에서도 배경이 빠졌어요. blur 영역은 눈에 보였지만 텍스트 추출에 RASTER\_LABEL은 없었어요. 화면 보존·텍스트 검색·PDF 렌더 비용은 따로 점검할 항목이에요.

## 보이는 순서가 텍스트 순서는 아니었어요

*[그림] 같은 두 번째 장에서 A\_LEFT는 왼쪽에 보이지만 소스 DOM에는 B\_RIGHT를 먼저 썼어요. 앞뒤 상자는 z-index로 겹쳤어요.*

내보낸 HTML의 텍스트, PDF 추출, PPTX native 텍스트 모두 B\_RIGHT가 A\_LEFT보다 먼저였어요. 시각적으로 왼쪽부터 읽는 기대와 내부 순서가 달랐어요. 슬라이드 한 장이 잘 보인다는 사실만으로 LLM이나 접근성 도구가 같은 순서로 읽는다고 추정하면 안 되는 사례예요. 이 테스트는 한 쌍의 상자이며 모든 복잡한 DOM 정렬의 일반 규칙을 증명하지는 않아요.

다섯 번째 장에는 y1120의 OVERFLOW\_TOKEN을 일부러 넣었어요. 1080 높이 캔버스에서는 보이지 않아요. 최종 HTML DOM과 기본 PPTX에는 이 텍스트가 남았고 PPTX의 실제 텍스트 좌표도 캔버스 아래였어요. 이번 PDF 추출에는 없었어요. 보이지 않는 원문이 파일 안에서 사라졌다고 가정하지 말고 공개할 결과의 객체와 텍스트를 확인할 필요가 있어요. 이 합성 표식에는 민감한 내용이 없어요.

## 조작한 현재 상태는 다시 초기화됐어요

*[그림] 실제 viewer에서 COUNT\_2가 된 뒤 내보냈지만 정적 HTML은 COUNT\_0이었어요. 오른쪽 HTML의 카운터를 눌러도 값은 바뀌지 않았어요.*

viewer에서 버튼을 두 번 눌러 COUNT\_2를 확인했어요. 그런데 HTML·PDF·기본 PPTX는 COUNT\_0을 담았어요. 각 exporter가 페이지 컴포넌트를 새로 마운트하는 경로와 맞는 결과였어요. 현재 화면의 React 상태를 그대로 직렬화하는 기능으로 보면 안 돼요. 확정된 값을 출력하려면 컴포넌트의 입력 데이터나 소스에 그 값을 반영한 뒤 다시 생성하는 방식이 필요해요.

내보낸 HTML은 다섯 장을 방향키로 이동할 수 있었어요. 하지만 카운터를 다시 누른 뒤의 값은 여전히 COUNT\_0이었어요. innerHTML과 CSS, 발표 이동 스크립트가 남는 것과 React 이벤트 핸들러가 남는 것은 달랐죠. 앱의 상호작용을 배포하려면 정적 HTML 내보내기 대신 프레임워크의 전체 build 결과를 검토해야 해요. 이번 공개 HTML은 앱 배포와 구분해서 읽어 주세요.

## 재현 검사는 손실도 확인해요

```
uv run --quiet --with playwright==1.63.0 python -I inspect_html.py
uv run --quiet --with python-pptx==1.0.2 python -I inspect_pptx.py
uv run --quiet --with pypdfium2==5.15.2 python -I inspect_pdf.py
python3 -I verify.py
```

원래 실행에서는 이미 설치된 Python 환경의 python-pptx와 pypdfium2를 썼어요. 위의 uv 명령은 새 환경에서 같은 버전을 준비하는 재현 경로이며 새 설치를 다시 검증했다는 뜻은 아니에요. 공개 verify.py의 PASS는 관측한 손실까지 재현됐다는 뜻이에요. 범용 fidelity 점수나 PowerPoint GUI에서의 정상 동작 점수가 아니에요.

*실행 결과*

```
PASS: 5 pages in HTML/PDF/PPTX; local browser errors/external requests0
PASS: native PPTX65 shapes/2 pictures; text and shape fill edited/saved
PASS: DOM order B_RIGHT before A_LEFT in all extracted representations
PASS: gradient stripped only in print prep; blur text rasterized in PPTX
PASS: live COUNT_2 exports COUNT_0; static HTML handler absent
PASS: overflow text remains off-canvas native PPTX, absent from PDF extraction
PASS: image PPTX has 1 picture/page and 0 native text/shapes
These checks confirm limited observations, including export losses; not a general fidelity score.
```

## 어디에 써먹을 수 있을까

### React로 발표를 반복 생성할 때

해 봤어요. 다섯 장의 합성 발표를 컴포넌트 배열로 쓰고 빌드·이동·내보내기를 실행했어요. 데이터가 확정된 정적 발표를 코드로 관리하는 데 살펴볼 수 있어요. 에이전트가 좋은 발표를 자동 작성하는 품질은 이번 실험 밖이에요.

### 수신자가 PPTX 일부를 고쳐야 할 때

일부 해 봤어요. native 텍스트와 단색 도형 fill은 파일에서 실제 바꿔 저장했어요. CSS 효과·SVG 그림·표·차트 의미까지 모두 편집 가능하다고 기대하면 범위가 달라져요. 전달 전 실제 Office 버전의 글꼴·줄바꿈·표시 검사가 남아요.

### 읽기 전용으로 배포할 때

해 봤어요. 정적 HTML의 다섯 장 이동과 PDF 페이지 생성은 작동했어요. 출력에 현재 React 상태와 이벤트가 유지되는 것은 아니었고 PDF 효과도 바뀌었어요. 앱 배포·정적 발표·이미지 PPTX 중 필요한 결과를 고르는 판단이 필요해요.

### 내보내기를 회귀 검사할 때

아이디어예요. 표식 텍스트·객체 수·좌표·화면 캡처를 같은 고정 입력에 붙여 변경 전후를 대조할 수 있겠어요. 이번 verify는 그 작은 예시예요. 픽셀 비교와 여러 Office 렌더러까지 자동화한 범용 테스트는 만들지 않았어요.

## 마치며

조건부로 써 볼 만해요. 코드로 발표를 만들고 여러 출력으로 보내는 흐름은 실제로 작동했어요. 기본 PPTX의 텍스트와 사각형을 수정해 본 결과도 유용했어요. 다만 같은 화면을 다른 형식으로 보내는 일에는 초기 상태·그림으로 바뀌는 효과·텍스트 순서 같은 경계가 있었어요. 어떤 객체가 남아야 하는지 정하고 그 출력 자체를 검사하는 작업까지 포함해야겠어요.

## 부록 실행 기록과 미검증 범위

클론은 repos/open-slide 17MB, 프로젝트는 work/open-slide/deeper/project 약174MB였어요. HTML·PDF·두 PPTX 방식·수정 파일 등 출력 폴더는 약3.2MB였어요. 로그·캡처는 같은 work/open-slide/deeper 아래에 있어요. npm 허용 캐시 외에 새 전역 도구·설정은 설치하지 않았고 서버도 띄우지 않았어요. 헤드리스 브라우저는 검사 뒤 종료했어요.

원격 이미지·동영상·외부 폰트·복잡한 애니메이션·임의 React 컴포넌트·여러 Office 버전은 미검증이에요. 에이전트 패널·데스크톱 앱·협업 기능·모델 생성 품질도 실행하지 않았어요. 공개 재현 폴더의 [MIT 원문](examples/open-slide-replay/UPSTREAM-LICENSE.txt)과 [HTML에 묶인 Geist 폰트 OFL](examples/open-slide-replay/FONT-LICENSE.txt)을 함께 남겼어요. 출력 파일에는 합성 자료만 들어 있어요.
