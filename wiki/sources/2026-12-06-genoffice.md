---
name: 2026-12-06-genoffice
description: "원문 글: GenOffice 파일 편집과 실행의 경계. 실제 OOXML 생성·편집·재조회와 수식·렌더 런타임의 경계를 비교했어요."
metadata:
  type: "article"
  title: "GenOffice 파일 편집과 실행의 경계"
  date: "2026-12-06"
  repo: "genspark-ai/genoffice"
  tags: ["AI", "오피스"]
  reading_minutes: 10
  byline: "github.com/genspark-ai/genoffice 읽는 데 10분 CLI0.10.0"
  human_page: "../../site/2026-12-06-genoffice.html"
---

# GenOffice 파일 편집과 실행의 경계

실제 OOXML 생성·편집·재조회와 수식·렌더 런타임의 경계를 비교했어요.

## 요약

격리한 실제 CLI로 DOCX·XLSX·PPTX를 만들고 DOCX·PPTX를 편집·재조회했어요. 같은 출력의 AnyDoc 추출과 Open Slide PPTX 교차 편집도 확인했어요.

**판정: 파일 작업과 런타임을 나눠 보세요** 구조 편집은 확인했어요. native 시트 엔진·시각 렌더·실제 AI 편집은 이번 소스 환경에서 검증하지 않았어요.

### 어떻게 동작하나요

1. **합성 입력**: Markdown·표·ops
2. **실제 생성**: OOXML3형식
3. **편집·재조회**: 문구·요소·해시
4. **교차 확인**: AnyDoc·Open Slide

### AI 판단과 파일 작업을 나누어 봤어요

GenOffice는 문서·시트·슬라이드 에디터와 AI 에이전트를 묶는 도구예요. 이번에는 AI가 설계한 결과를 보여 주기보다 모델 제공자 없이 실행되는 파일 CLI를 확인했어요. 직접 쓴 입력을 실제 create·read·apply에 넣고 나온 파일을 다시 읽었어요. 자연어에서 수정안을 생각하는 단계와 파일에 적용하는 단계는 다른 검증이거든요.

공통 과제는 ROOM\_ALPHA, 아홉 시 개장, Green4·Blue6·Total10, 조용한 방이라는 합성 안내예요. 같은 사실을 Markdown·표 JSON·PPTX ops로 표현했어요. DOCX는 방 이름, PPTX는 방 이름과 시간, XLSX는 수량 변경을 시도했어요. 형식별 실제 기능을 보는 과제이며 모든 편집을 동일하게 맞춘 속도 비교는 아니에요.

기존 문서·키·계정·하네스 설정은 쓰지 않았어요. Node22.23.3에서 고정 소스의 CLI0.10.0을 빌드했고 provider 설정은 빈 JSON이었어요. 검색·이미지·media 제공자는 unavailable이었지만 로컬 파일 생성은 됐어요. 이 결과를 AI 패널이나 모델이 문서를 정확하게 편집했다는 성과로 넓히지 않았어요.

1. **합성 과제**: 같은 도서관 사실
2. **실제 CLI**: 세 형식으로 생성
3. **편집·재조회**: 문단·요소·오류
4. **원본 대조**: ZIP·추출·교차 편집

### 세 형식의 실제 성공 범위가 달랐어요

DOCX는 Markdown에서5블록·표1개가 생겼어요. ROOM\_ALPHA를ROOM\_BETA로 바꾸고 다른 프로세스로 편집본을 다시 읽어 수정 내용을 확인했어요. PPTX는3장에 textbox와rect를 하나씩 두고 요소 ID로 텍스트를 바꿨어요. 재조회와 XML에 새 문장이 있었고 native p:sp6개·그림0개라 화면을 이미지 한 장으로 만든 결과는 아니었어요.

XLSX는8셀·수식1개가 든 파일 생성까지 성공했어요. 다만 formulas\_not\_cached와cached\_values:false가 함께 나왔어요. 실제 B4에는SUM(B2:B3)가 있고 계산 결과 캐시는 없었어요. 독립 계산으로4+6이10이어도 이번 도구가10을 계산했다고 쓰지 않았어요. read와수량편집은native sidecar가 없다는exit3이었어요.

의존성은ignore-scripts로 설치해Electron 자동 설치를 하지 않았고 Rust sidecar도 이번 범위에서 빌드하지 않았어요. 분석 클론의 외부 절대경로 링크는 대상에 접근하지 않고 링크만 해제했어요. 따라서 계산·렌더 제한은 이 격리 소스 환경의 결과예요. 정상 패키지 앱에서 같은 기능이 실패한다는 판정과는 달라요.

*[그림] 실제 CLI 재조회와 XML 결과예요. 문서 앱 렌더를 캡처한 화면은 아니에요.*

### 바뀐 부분과 남은 부분을 직접 비교했어요

DOCX 편집 뒤 공통8개 member 중6개 내용이 같았어요. 바뀐 것은word/document.xml과docProps/core.xml로 문서 내용과 수정 메타데이터였어요. PPTX는공통38개 중37개가 같고slide1.xml만 바뀌었어요. 압축된 전체 파일은 달라도 어떤 부품을 고쳤는지 구체적으로 확인할 수 있었어요.

이 검사는 작은 합성 문서의 payload 보존이에요. 복잡한 필드·이미지·추적 변경·기존 템플릿 전체를 시험한 것은 아니에요. CLI로 다시 파싱한 구조와 Word·Excel·PowerPoint 화면의 외형도 별개예요. 원본을 보관한 채 변경 부품과 내용이 의도에 맞는지 검토하는 출발점으로 쓸 수 있겠어요.

PPTX audit는이슈0개였지만 응답에는글리프 폭이heuristic이라근삿값이라고 나와요. 정확한 글꼴·줄바꿈·겹침이 시각적으로 확인됐다는 뜻은 아니에요. 렌더러를 준비하지 않은 환경에서 audit0을 최종 품질 보증으로 사용하지 않았어요. 구조 검사와 사람이 읽는 외형 검수를 나누어 남겼어요.

*[그림] 해제한 ZIP member 내용과 수식 캐시를 비교했어요. 전체 ZIP 바이트 동일성 검사는 아니에요.*

### 거절된 요청은 파일이 그대로인지 봤어요

DOCX에 유효한 findReplace 다음 없는 op를 넣은 배치를 보냈어요. unknown\_op·exit1이었고 전후 파일 해시는 같았어요. 첫 편집만 남는 일이 없었죠. PPTX는 slide999라는 범위 밖 대상을 넣자 out\_of\_range·exit1이었고 파일 해시가 유지됐어요. 오류 응답과 실제 파일 보존을 함께 확인한 사례예요.

렌더는 작업 폴더의 없는app 경로를 명시해 사용자 설치 앱을 자동 발견하지 않게 했어요. 실제 결과는exit4·ENOENT였어요. capabilities는app:true였지만 이는 경로가 설정됐다는 관측과 맞고 실행 건강 상태 검사는 아니었어요. 정상 패키지의 숨김 렌더를 실행한 결과로 바꾸어 설명하지 않아요.

이번에는 각 페이지의 시각 검수가 끝난 Office 완성 문서를 제작한 것은 아니에요. 구조 검증용 실제 파일을 제공했고 앱 렌더·native 재계산·일반 Office GUI 재열기는 미검증으로 남겼어요. 준비되지 않은 런타임과 문서의 내용 오류를 구분해야 다음에 무엇을 설치하고 검증할지 판단하기 쉬워요.

*[그림] 실제 오류와 전후 해시예요. 없는 작업용 앱 경로는 사용자 앱 자동 발견을 막는 환경 설정이에요.*

### AnyDoc과 Open Slide의 겹치는 부분을 돌렸어요

GenOffice 출력 5개의 같은 바이트를 AnyDoc0.2.5에 넣었어요. OCR은 reject, 키 없는 격리 HOME과 Python 네트워크 차단 훅을 썼고 socket 이벤트는 0개였어요. DOCX·PPTX의 ROOM\_BETA는 Markdown에 남았지만 native 좌표·편집 핸들은 없어요. 편집용 원본과 검색용 텍스트의 역할을 나눠 보는 대조예요.

XLSX의 Total 행은 빈칸이었고 수식 문자열도 출력되지 않았어요. 원본 XML에는 수식이 있으나 계산 캐시가 없다는 관찰과 맞아요. 이 결과를 수식이 원본에서 삭제됐다거나 AnyDoc이 재계산했다는 뜻으로 읽지 않아요. 수식·캐시·표시값을 함께 보관해야 계산 근거가 필요한 작업에서 혼동을 줄일 수 있겠어요.

이전 Open Slide 글의 공개 합성 library.pptx도 GenOffice로 읽고 첫 요소를 GENOFFICE\_IMPORTED\_EDIT로 바꾼 뒤 다시 읽었어요. 5장·native shape65개가 구조상 남고 slide1.xml만 바뀌었어요. 실제 교차 편집본과 응답도 공개했어요. 이 한 파일의 편집 성공이 전체 호환성·외형·속도 비교를 대신하지는 않아요.

**같은 파일의 AnyDoc**

- DOCX·PPTX 수정 문구가 도달해요
- XLSX Total은 캐시가 없어 비어요
- 좌표·native 편집 핸들은 남지 않아요

**Open Slide PPTX 교차 편집**

- 기존 공개5장을 실제로 읽어요
- 요소 ID로 텍스트를 바꿔요
- 5장·native shape65개가 남아요

### 써 보니

모델 없이 로컬 문서를 만드는 경로에는 조건부로 살펴볼 만해요. 실제 DOCX·PPTX 편집·재조회와 잘못된 배치의 파일 보존을 확인했고 XLSX 생성도 됐어요. 반면 앱·native 엔진·제공자 설정 없이 모든 Office 기능이 준비됐다는 뜻은 아니었어요. 필요한 런타임을 구분해야 자신의 환경에서 재현할 범위를 알 수 있어요.

실무에서는 정해진 양식 생성과 작은 문구 수정, 검색용 텍스트 추출을 나누어 보면 좋겠어요. 형식별 원본과 편집본을 남기고 값만 보지 않고 수식·캐시·member 변화를 확인하는 거예요. 외형이 중요하면 앱 렌더를 준비한 뒤 별도 검수하고 AI 판단이 중요하면 provider가 있는 별도 실험으로 평가해야 해요.

공개 재현 자료에는 입력·명령·응답·원본 파일·편집본·해시가 있어요. private 데이터·새 키·로그인·전역 설정·보이는 앱은 사용하지 않았어요. 파일 생성·계산·추출·렌더·모델 판단의 각 단계를 분리해 시험하는 자료로 읽어 주세요. 작은 사례의 성공과 현재 환경의 제한을 함께 남긴 것이 이번 결론이에요.

1. **생성**: 입력을 실제 파일로
2. **편집**: ID·블록을 겨냥해요
3. **재조회**: 내용과 부품을 봐요
4. **추가 검수**: 계산·렌더·AI를 나눠요

### 써 보니

**된 것**

- OOXML3형식 생성·DOCX/PPTX 편집
- 거절된 배치의 원본 hash 보존
- AnyDoc·Open Slide 실제 교차 확인

**안 된 것 · 아쉬운 것**

- native 시트 엔진의 읽기·재계산
- 정상 앱 렌더·Office GUI 재열기
- 모델 제공자와 실제 AI 편집

### 어디에 써먹을 수 있을까

- **정해진 양식의 파일을 만들 때** [일부만 해 봤어요]: 작성한 입력으로 세 OOXML 파일을 만들었어요. 앱 렌더와 native 계산 엔진이 필요한 단계는 별도로 준비해야 해요.
- **기존 문서의 작은 문구를 고칠 때** [해 봤어요]: DOCX 문단과PPTX 요소를 고치고 재조회·member 비교를 했어요. 복잡한 템플릿 전체가 보존된다는 보증은 아니에요.
- **추출과 편집의 경계를 정할 때** [해 봤어요]: 같은 파일의 AnyDoc 추출에서 문구 전달과 수식 캐시·좌표의 차이를 봤어요. 검색용 Markdown과 원본을 함께 보관해요.
- **HTML 발표의 후속 편집을 할 때** [일부만 해 봤어요]: Open Slide의5장 파일을 실제 편집했어요. native shape는 남았지만 렌더 외형과 다른 파일의 호환성은 미검증이에요.

### 바로 시작하려면

고정 소스의 CLI를 ignore-scripts 설치 후 빌드해요. 외부 release 심볼릭 링크는 대상에 접근하지 않고 비활성화해요.

```
python3 -I site/examples/genoffice-replay/replay.py --bundle repos/genoffice/packages/cli/dist/genoffice.cjs --node /path/to/node --out work/genoffice/repro-new
```

## 세 줄 요약

- GenOffice의 headless CLI로 같은 합성 도서관 과제를 DOCX·XLSX·PPTX로 만들었어요. 모델 제공자 없이 되는 파일 작업과 별도 런타임이 필요한 기능을 나눠 봤어요.
- DOCX·PPTX는 생성·편집·재조회와 잘못된 요청의 원자성을 확인했어요. XLSX는 수식이 든 파일 생성까지 됐고 native 엔진이 없는 이 환경에서 읽기·편집·계산은 미검증이에요.
- 같은 출력의 AnyDoc 추출과 이전 Open Slide PPTX의 실제 편집을 대조했어요. ZIP·XML·CLI 재조회는 확인했지만 Office 앱의 시각 렌더와 AI 편집 성공까지 넓히지 않았어요.

> **주의: 이번에는 소스 빌드 CLI의 구조를 확인했어요**
>
> 개인 문서·키·로그인·기존 에이전트 설정은 사용하지 않았어요. 앱 패키지와 native XLSX sidecar는 설치·빌드하지 않았고 사용자 앱 자동 실행도 막았어요. 따라서 아래 렌더·계산의 제한은 이 격리 환경의 범위예요. 정상 패키지 앱이 같은 기능을 못 한다는 판정은 아니에요.

AI가 문서를 만든다고 할 때 정말 DOCX·XLSX·PPTX 안의 텍스트와 수식이 바뀌는지 궁금했어요. Markdown 답변을 파일로 감싸는 것과 기존 파일의 요소를 읽고 수정하는 것은 다르니까요. GenOffice는 에디터와 CLI가 같은 엔진을 쓴다고 소개해요. 이번에는 모델이 대신 설계하는 단계보다 실제 파일을 만들고 다시 읽는 경로부터 확인했어요.

입력은 모두 직접 쓴 도서관 안내예요. ROOM\_ALPHA, 아홉 시 개장, Green4·Blue6·Total10, 조용한 방이라는 공통 사실을 Markdown·표 JSON·슬라이드 ops로 표현했어요. DOCX는 방 이름, PPTX는 방 이름과 개장 시간, XLSX는 Green 수량을 바꾸는 형식별 과제를 줬어요. 성능 비교용으로 모든 편집을 동일하게 맞춘 실험은 아니에요.

공개 [재현 절차](examples/genoffice-replay/README.md), [드라이버](examples/genoffice-replay/replay.py), [정확한 명령·응답](examples/genoffice-replay/commands.json), [구조·해시 검사](examples/genoffice-replay/result.json)를 함께 두었어요. 생성한 원본과 편집본도 [DOCX](examples/genoffice-replay/outputs/plan-edited.docx), [XLSX](examples/genoffice-replay/outputs/plan.xlsx), [PPTX](examples/genoffice-replay/outputs/plan-edited.pptx)로 받을 수 있어요. 시각 검수가 끝난 업무용 완성 문서가 아니라 구조 검증용 합성 표본이에요.

## 에디터의 AI와 파일 CLI는 다른 단계예요

[고정한 소스](https://github.com/genspark-ai/genoffice/tree/0917fd540c77a4f1dada5820fa9a6136db5ecbf2)는 문서·시트·슬라이드·PDF·Markdown·HTML 편집기와 에이전트 기능을 묶어요. 자연어로 무엇을 할지 판단하는 쪽과 그 결과를 파일에 적용하는 CLI를 분리해 볼 수 있어요. 이번 create·read·apply 명령은 작성한 입력을 로컬 엔진에 전달했어요. 모델이 문서를 계획하고 수정안을 제안한 결과는 아니에요.

capabilities도 격리한 빈 제공자 설정으로 실행했어요. search·image search·image generation·media analysis는 모두 unavailable이었어요. 반면 app은true였는데 실제 실행 가능 상태를 검증한 값은 아니었어요. 뒤에서 설명할 작업용 app 경로를 지정했다는 의미였죠. 클라우드 명령과 AI 패널·실제 모델 편집·검색·이미지 생성은 사용하지 않았어요. 파일 생성 성공을 제공자 기능 성공으로 바꾸어 말하지 않아요.

## 소스 CLI만 안전하게 준비했어요

| 항목 | 실제 조건 |
| --- | --- |
| 고정 소스 | 0917fd540c77a4f1dada5820fa9a6136db5ecbf2 |
| 루트 / CLI 버전 | 0.1.0 / 0.10.0 |
| 실행 환경 | Node22.23.3 · npm10.9.9 · Python3.14.7 |
| 라이선스 / GitHub | Apache-2.0 / 관측13,371 stars |
| 의존성 / 빌드 | npm ci --ignore-scripts / CLI workspace build |
| 미설치 | Electron 앱·native XLSX sidecar·전역CLI·스킬 |

루트 postinstall은 install-electron을 실행해요. 이를 자동 실행하지 않도록 npm ci --ignore-scripts --no-audit --no-fund로 의존성만 준비했어요. 그 뒤 검토한 CLI build는 esbuild로 genoffice.cjs를 만들고 외부 의존성을 dist에 복사했어요. source checkout에서 CLI를 빌드하는 방식은 README에도 나와 있어요. 전체 앱 빌드와 배포용 설치는 하지 않았어요.

분석 클론에는 native 엔진 release 경로가 폴더 밖의 절대 경로를 가리키는 심볼릭 링크였어요. 대상은 읽거나 실행하지 않고 클론 안 링크만 해제했어요. 공개 재현 코드는 그 링크가 남아 있으면 실행을 거부해요. 이 과정은 native 계산 엔진을 새로 설치한 것이 아니어서 아래 XLSX 제한과 연결돼요. 원본 저장소나 실제 사용자 프로젝트는 수정하지 않았어요.

```
cd repos/genoffice
npm ci --ignore-scripts --no-audit --no-fund
npm run build -w @genoffice/cli
# Fieldbook 루트로 돌아와 실제 Node 절대 경로를 지정해요
python3 -I site/examples/genoffice-replay/replay.py \
  --bundle repos/genoffice/packages/cli/dist/genoffice.cjs \
  --node /path/to/node --out work/genoffice/repro-new
```

드라이버는 새 빈 출력만 받고 가짜 HOME·TMP·user-data, 빈 AI 설정, 작업용 audit log를 써요. GENOFFICE\_ALLOWED\_ROOTS는 그 출력 폴더로 제한했어요. 기존 앱을 자동 발견해 띄우지 않도록 GENOFFICE\_APP\_BIN에는 작업 폴더의 없는 경로를 명시했어요. 정상 앱 렌더를 시도하는 구성과 의도적으로 다른 환경이에요. 키나 기존 문서·하네스 설정은 넘기지 않았어요.

## DOCX는 표를 남기고 문단을 수정했어요

```
genoffice create --type docx --from plan.md --out plan.docx --json
genoffice docs read plan.docx --json
genoffice docs apply plan.docx --ops doc-edit.json --out plan-edited.docx --json
genoffice docs read plan-edited.docx --json
```

```
[{"op":"findReplace","find":"ROOM_ALPHA","replace":"ROOM_BETA"}]
```

생성한 DOCX는 제목·본문·소제목·표·마지막 문단의5블록이었어요. 표는3행2열로 남았고 ROOM\_ALPHA를ROOM\_BETA로 바꾼 편집본을 새 프로세스로 다시 읽었어요. 전체 파일을 다시 만들어 바뀐 척한 것이 아니라 실제 CLI의 apply 응답과 편집본 재조회에서 결과를 확인했어요.

ZIP 안의 해제한 member payload도 비교했어요. 공통8개 중6개는 내용이 같고 word/document.xml과docProps/core.xml만 바뀌었어요. 문서 내용과 수정 메타데이터가 변한 것이죠. 이는 공통 member의 내용 비교이며 전체 ZIP 압축 바이트의 동일성 검사는 아니에요. 복잡한 필드·이미지·추적 변경·기존 템플릿 모두가 보존된다는 검증으로 확대하지 않았어요.

*[그림] 실제 CLI 재조회와 XML 결과를 내보낸 화면이에요. GenOffice나 Office 앱의 문서 렌더 캡처는 아니에요.*

## XLSX는 생성과 계산 엔진의 경계가 있었어요

```
{"sheets":[{"name":"Cards","rows":[["Item","Count"],["Green",4],["Blue",6],["Total","=SUM(B2:B3)"]]}]}
```

```
genoffice create --type xlsx --from cards.json --out plan.xlsx --json
genoffice sheet read plan.xlsx --sheet Cards --range A1:B4 --json
genoffice sheet apply plan.xlsx --cells cells.json --out plan-edited.xlsx --json
```

create는 exit0과8셀·수식1개를 반환했어요. 동시에 formulas\_not\_cached 경고와 cached\_values:false가 있었어요. 실제 worksheet XML의 B4에는 SUM(B2:B3) 수식이 있고 계산 결과를 담는 v는 없었어요. 독립적으로4+6은10이지만 이번 엔진이10을 계산했다고 쓰지 않았어요. 경고의 “열 때 재계산”도 실제 Excel을 열어 확인한 결과는 아니에요.

read와Green4→7 편집은 둘 다 xlsx-sidecar not found, exit3이었어요. 편집본은 생기지 않았고 원본 해시는 그대로였어요. 구조를 만드는 JavaScript 경로와 읽기·계산을 맡는 native sidecar의 필요 조건이 달랐어요. Rust 엔진을 이번 범위에서 빌드하지 않았으므로 이 환경의 제한으로 남겼어요. 정상 패키지의 계산·편집이 실패한다는 결론은 아니에요.

## PPTX의 텍스트와 도형은 요소로 편집됐어요

```
genoffice create --type pptx --ops deck.json --out plan.pptx --json
genoffice slides read plan.pptx --full --json
genoffice slides apply plan.pptx --ops deck-edit.json --out plan-edited.pptx --json
genoffice slides audit plan-edited.pptx --json
```

슬라이드는3장으로 만들었어요. 각 장에는 textbox와글자가 든rect가 하나씩 있어요. read가 돌려준 첫 장의 요소 ID로setText를 적용해 ROOM\_BETA opens at ten.으로 바꿨어요. 다시 읽은 내용과 실제 slide1.xml의 a:t에서 수정 문장을 확인했어요. 편집본의 native p:sp는6개, p:pic은0개여서 그림 한 장으로 납작해진 결과는 아니었어요.

공통38개 payload 중37개가 같았고 slide1.xml만 변했어요. CLI audit도 레이아웃 이슈0개였지만 응답은 글리프 폭이 heuristic이라 근삿값이라고 밝혀요. 실제 글꼴 렌더·줄바꿈·그림 위치가 정확하다는 시각 판정과 구분해야 해요. 앱 렌더가 없는 이 환경에서 audit0을 완성 문서 품질 보증으로 쓰지 않았어요.

*[그림] 실제 DOCX·PPTX member 비교와 XLSX B4예요. 수식 보존과 계산 캐시, 파일 편집과 텍스트 추출은 다른 결과예요.*

## 거절된 편집은 파일 해시로 다시 확인했어요

DOCX에는 유효한 findReplace 다음에 없는 op를 넣은 배치를 보냈어요. exit1·unknown\_op였고 첫 편집만 남는 일 없이 이전 파일 해시와 같았어요. PPTX는slide999라는 범위 밖 대상을 넣자 exit1·out\_of\_range였고 해시가 같았어요. 단순히 오류 메시지를 받았다는 데서 끝내지 않고 파일이 실제로 그대로인지 확인했어요.

*실행 결과*

```
DOCX bad batch → exit1 / unknown_op / SHA-256 unchanged
PPTX slide999 → exit1 / out_of_range / SHA-256 unchanged
XLSX read/edit → exit3 / xlsx-sidecar not found
DOCX render → exit4 / task-local missing app path / ENOENT
```

*[그림] 실제 거절·런타임 오류와 전후 해시예요. 렌더 오류는 명시한 미설치 경로의 환경 검사예요.*

render는 앞서 명시한 없는 작업용 앱 경로에서 exit4·ENOENT였어요. capabilities의app:true와 함께 보면 설정된 경로가 있다는 사실과 실제 실행 준비가 됐다는 사실을 구별할 수 있어요. 렌더러를 설치하지 않은 상태라 각 페이지 시각 검수는 미완료예요. 정상 설치된 앱의 숨김 렌더나 DOCX·PPTX 화면 품질은 미검증으로 남겼어요.

## 같은 출력 파일을 AnyDoc과 대조했어요

[AnyDoc 글](2026-12-05-anydoc.html)과 겹치는 부분은 파일에서 내용을 읽는 경로예요. 실제 GenOffice 출력5개의 동일한 바이트를 firecrawl-anydoc0.2.5로 변환했어요. OCR은reject, 키 없는 격리 HOME, Python socket connect를 막는 감사 훅을 썼고 관측 이벤트는0개였어요. 각 입력 해시와 전체 Markdown을 [비교 기록](examples/genoffice-replay/anydoc/comparison.json)에 남겼어요.

DOCX와PPTX의 편집된 ROOM\_BETA는 Markdown에 도달했어요. 하지만 native 도형의 좌표와 편집 핸들은 Markdown의 구조로 남지 않아요. XLSX의Total 행은 `| Total | |`로 비었고 수식 문자열도 출력되지 않았어요. 원본에는 수식이 있으나 계산 캐시가 없다는 앞의 관찰과 맞아요. AnyDoc이 수식을 재계산했다거나 원본 수식이 삭제됐다고 해석할 수 없어요.

## Open Slide 출력도 실제로 읽고 편집했어요

[Open Slide 글](2026-12-05-open-slide.html)에서 만든 공개 합성 library.pptx를 그대로 새 테스트 폴더에 복사했어요. GenOffice로5장을 읽고 첫 텍스트 요소 ID를 찾아 GENOFFICE\_IMPORTED\_EDIT로 바꾼 뒤 다시 열었어요. 마커가 반영됐고5장·native shape65개가 구조상 유지됐어요. 변경 payload는slide1.xml 하나였어요.

실제 [교차 편집본](examples/genoffice-replay/cross/open-slide-genoffice-edited.pptx)과 [입력 해시·세 명령의 응답](examples/genoffice-replay/cross/cross-result.json)을 공개했어요. Open Slide의 HTML→PPTX 내보내기와 GenOffice의 native 요소 수정이 이어지는 작은 사례예요. 이 한 파일로 모든 Open Slide 결과의 호환성이나 시각 레이아웃·속도의 우열을 주장하지 않아요. 다른 슬라이드의 의미·외형까지 렌더 비교한 실험은 아니에요.

## 어디에 써먹을 수 있을까

### 정해진 양식의 파일을 만들 때

일부만 해 봤어요. 작성한 입력으로 세 OOXML 파일을 만들었어요. 앱 렌더와 native 계산 엔진이 필요한 단계는 별도 준비해야 해요.

### 기존 문서의 작은 문구를 고칠 때

해 봤어요. DOCX 문단과PPTX 요소를 수정하고 재조회·member 비교를 했어요. 복잡한 템플릿 전체의 보존 보증은 아니에요.

### 추출과 편집의 경계를 정할 때

해 봤어요. 같은 파일을 AnyDoc으로 읽어 내용 전달과 수식 캐시·좌표 손실을 봤어요. 검색용 Markdown과 편집용 원본을 나누어 보관할 이유가 있어요.

### HTML 발표의 후속 편집을 할 때

일부만 해 봤어요. Open Slide의5장 PPTX를 실제 편집했어요. native shape는 유지됐지만 렌더 외형과 다른 파일의 호환성은 미검증이에요.

## 마치며

모델 없이 로컬 파일을 만드는 경로에는 조건부로 살펴볼 만해요. 실제 DOCX·PPTX의 구조 편집과 재조회, 실패 배치의 보존을 확인했어요. 반면 앱·native 엔진·제공자 설정이 없어도 모든 Office 기능이 준비됐다는 뜻은 아니었어요. 파일 생성·계산·추출·시각 렌더·AI 판단을 나누어 필요한 부분부터 검증하는 데 이 재현 자료를 쓸 수 있겠어요.

## 부록 실행 범위

설치된 의존성은약1.2GB, 클론·의존성·CLI dist를 합친 폴더는약1.4GB였어요. 가중치·유료 API·새 키·계정·스킬 등록은 사용하지 않았어요. 원본 업무 문서와 기존 하네스 설정도 읽지 않았어요. 출력·가짜 HOME·감사 로그는work 안에 있고 공개 로그의 절대 경로는 치환했어요. 서버·보이는 앱·모델 프로세스는 없어요. 시각 레이아웃·native 재계산·일반 Office GUI 재열기·실제 AI 편집·대규모 복합 문서는 미검증이에요.
