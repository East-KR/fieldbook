---
name: legacy-modernization
description: 레거시 화면 현대화(as-is 조사·기록, 이전 명세, 다시 만들기, as-is/to-be 비교)에 쓸 방식과 도구를 고를 때 읽는다. 주류 기본값(점진 이전, 특성·시각 회귀 테스트, 코드모드)을 먼저 두고, legacy-modernization 개념 노드의 단계 지도에서 써 본 도구의 결과와 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-astryx, 2026-12-01-bifrost, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-floorplan, 2026-12-01-gpui, 2026-12-01-hallmark, 2026-12-01-headroom, 2026-12-01-legacy-modernization-agents, 2026-12-01-mastra, 2026-12-01-modern-web-guidance-src, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-paperclip, 2026-12-01-rea, 2026-12-01-understand-anything, 2026-12-02-orca-herdr, 2026-12-04-gstack, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-vue-skills, 2026-12-04-tanstack-intent, 2026-12-04-antfu-skills, 2026-12-04-angular-skills, 2026-12-04-playwright-skill, 2026-12-04-playwright-test, 2026-12-04-msw, 2026-12-04-storybook]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- [[legacy-modernization]] 개념 노드의 단계 지도가 온보딩 → as-is 조사·기록 → 계획·명세 리뷰 → 다시 만들기 → as-is/to-be 비교 단계마다 써 본 도구와 해 본 정도를 적는다. 모든 시험은 직접 만든 데모·샘플 화면에서 했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 정해진 시나리오를 반복 비교하는 일은 Playwright 스크립트가 더 빠르고 재현하기 쉽다는 것이 Fieldbook의 판단이다. 에이전트용 DevTools(chrome-devtools-mcp)는 차이를 찾은 뒤 원인을 파고들 때 맞다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- as-is 쪽에서 Fieldbook이 보탠 것: craft-anything 세 너비 기록·픽셀 점수, rea 소스 없는 번들의 라우트 복원, modern-web-guidance `legacy-scan` 네이티브 대체 후보, floorplan의 "지금 하는 일" 목록(각 1회). [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 명세 단계: elephant-goldfish-model의 맥락 없는 리뷰어가 'as-is와 같게'에 묻힌 빈틈 3개를 1라운드에 모두 찾았다(합성 명세 40행, 1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 레거시 정적 화면(JSP, `<script src>`)에서는 도구의 결정적 부분이 거의 못 봤다: understand-anything·floorplan의 연결은 모두 LLM 판단이었고 `legacy-scan`은 JSP에서 0건이었다. 결과를 표본으로 확인한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가장 큰 주의점: page-agent 데모 번들이 화면 글자·입력값을 외부 테스트 LLM으로 보내고, craft-anything `rebuild`는 PATH 밖 코딩 에이전트까지 찾아 실행한다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 가장 큰 빈칸: 로그인이 필요한 실제 업무 화면, JSP 서버 렌더링 화면 캡처, 실제 레거시 코드에서의 `legacy-scan` 오탐 비율은 확인하지 못했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 점진 이전(Strangler Fig) — 화면·라우트 단위로 새 앱에 넘기고 라우팅·리버스 프록시로 옛 화면과 함께 띄운다. 기능 플래그로 전환하고 되돌린다. 한 번에 갈아엎지 않는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 특성 테스트(characterization test)·골든 마스터 — 옮기기 전에 as-is 동작을 Playwright E2E 시나리오로 고정하고 같은 시나리오를 to-be에 돌린다. 기대값은 as-is 기록에서 가져오고 AI가 추론한 값으로 대신하지 않는다. Fieldbook 실측([[playwright-test]], 1회): 에이전트에게 "E2E 테스트를 써 줘" 한 줄을 주자 테스트 21개가 넣은 회귀 4개를 4/4로 잡았고, 테스트는 지금 동작이 아니라 "해야 하는 동작"(소스 주석·상식)을 적었다. as-is 특성 테스트로 쓰려면 기대값을 as-is 기록에서 준다. as-is 화면에 돌린 특성 테스트 자체는 Fieldbook 미검증. [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 시각 회귀·네트워크 비교 — 같은 테스트 데이터로 두 화면을 띄워 Playwright 스크린샷을 비교하고, 요청·응답(HAR 등)을 맞대 API 호출 차이를 본다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 같은 응답 재현(API 목킹) — as-is·to-be에 같은 응답·같은 예외(빈 목록, 오류, 느린 응답)를 주는 MSW 핸들러. 서비스 워커는 XHR도 가로챈다. Fieldbook 실측([[msw]], 데모 1회): 같은 핸들러로 XHR 흉내 as-is와 fetch to-be를 열자 행·주문번호는 같고 빈 목록·오류 안내만 달랐다(같은 Vite 서버, 실제 레거시 서버·다른 출처는 미확인). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 코드모드·기계적 변환 — jscodeshift, ts-morph, ast-grep 같은 AST 변환과 프레임워크 공식 업그레이드 도구를 에이전트 수작업보다 먼저 쓴다. 백엔드 Java는 OpenRewrite가 흔하다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 정적 분석·린트 — ESLint·stylelint 규칙으로 옛 패턴(jQuery, 전역 변수, 인라인 핸들러)을 목록화하고 to-be에 다시 들어오지 않게 막는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 차이의 원인 추적 — 브라우저 DevTools, 에이전트에게는 [[chrome-devtools-mcp]]. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 코드가 남은 레거시 화면의 큰 그림과 "옮길 기능 / 버릴 껍데기" 초안 → [[floorplan]]: 저장 코드 없는 폼, 40% 고정 업로드 막대, 쓰지 않는 헬퍼가 지도에 올라왔다. 규칙이 에이전트에게 쓰게 한 것이라 표본 확인이 필요하다. 비용 약 2분 34초·의존성 0, install_risk low, 근거 one-run(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 함수 단위 해설과 팀 공유 그래프가 필요할 때만 → [[understand-anything]]: 레이어 3·투어 6단계·해설 29구간이 나왔고 정적 HTML과 JSP 중복을 짚었지만 엣지 15개가 전부 LLM 판단이었다. 비용 약 4분 46초, 설치 621MB + 폴더 밖 535MB, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 소스를 잃은 as-is 웹 번들 → [[rea]]: 메뉴에 없는 경로까지 라우트 7개를 복원했지만 vendor를 나누지 않은 단일 번들에서는 API 주소가 0건이었다. 비용 번들 하나 32~44초·Evidence 45MB, MCP 정의 82,922토큰, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 옮기기 전 네이티브 대체 후보 목록 → [[modern-web-guidance]] `legacy-scan`: 5개 파일 27건을 0.6초에 뽑았지만 XHR·`var`·jQuery·div 모달을 놓쳤고 JSP는 0건, 결과가 있어도 종료 코드 0이다. ESLint와 브라우저 확인을 같이 쓴다. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- as-is를 세 너비 스크린샷·디자인 토큰으로 기록하고 to-be 조각을 픽셀로 잴 때 → [[craft-anything]]: 캡처 4.5초, 섹션만 잘라 평균 98.0점(짧은 페이지는 빈 영역이 점수를 올림). `rebuild`는 로그인에서 멈춰 품질 근거가 없다. 비용 CLI 빌드 3분 40초·1.5GB, install_risk high, 근거 one-run(1회). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 구현 전 이전 명세의 빈틈 찾기 → [[elephant-goldfish-model]]: as-is JSP를 넘기자 엑셀 권한·서버 기간 검증·상태 복원 빈틈을 모두 짚었고 2라운드가 1라운드 수정의 틀린 근거를 잡았다. 40행에 35건이라 고를 사람이 필요하다. 비용 11분 19초·리뷰어 243,768토큰, install_risk low, 근거 one-run(1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 비교로 찾은 차이의 원인 추적 → [[chrome-devtools-mcp]]: 두 화면의 빠진 버튼 2·컬럼 1·실패 요청을 9초에 뽑았다(비교 로직은 직접 쓴 스크립트). install_risk high, 근거 one-run(1회). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 조회 조건 + 그리드 + 팝업 관리 화면을 React 디자인 시스템으로 다시 만들기 → [[astryx]]: 사람이 따라가 `App.tsx` 266줄, `doctor --built` pass 27이었다. 화면 하나 JS 1,052.59 kB, 베타(0.7.17), 엑셀식 그리드 편집은 확인 안 함. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-astryx | as-of: 2026-12-01]
- React·레거시 화면을 Vue로 옮기며 한글 IME 차이를 짚을 때 → [[vue-skills]]: React 판은 조합 중 1건, Vue `v-model`은 10건인 차이에서 공통 컴포넌트를 건드리지 않는 좁은 수정을 골랐다. 스킬 없는 세션도 원인을 고쳤고 시간은 2.37배였다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 현대화 기간에 화면 코드 수정 없이 자연어 도우미를 붙일 때(페이지가 새로 그려지지 않는 화면만) → [[page-agent]]: 검색·행 열기·8칸 등록을 두 번 돌려 같은 결과를 냈지만 JSP식 폼 제출에서 끊겼고 캔버스 질문에 삭제를 9번 눌렀다. install_risk high, 근거 repeated(작업 4개 2회). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (문서 기준) COBOL 이관 파이프라인이나 FE에 빌려 올 구조(`file:line` 근거 간선, 해시 게이트, parity 점수) → [[legacy-modernization-agents]]: 실행하지 않았고 JSP 파서·테스트 생성이 없다. install_risk high, 근거 docs-only. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- to-be에서 학습 데이터보다 새 라이브러리 메이저를 쓸 때 → [[tanstack-intent]] 방식(패키지에 실린 스킬, `migrate-v8-to-v9` 등): `intent list`로 들어온 스킬을 먼저 보고 불러오게 한다. Table v9 과제에서 세 세션 모두 v9 API를 썼고 스킬을 읽은 두 세션이 첫 편집까지 45초쯤 빨랐다. 버전을 묶어 둔 as-is 의존성을 올릴 때는 [[antfu-skills]] `antfu-upgrade-deps`가 고정 규칙과 빌드 전후 비교를 지켰다(스킬 없는 비교 없음). NgModule 시절 Angular 화면이면 [[angular-skills]] `migrations.md`의 공식 schematic 순서를 따르게 하는 방법이 있다(아이디어, 돌리지 않음). install_risk low, 근거 one-run(각 1회). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- (아이디어) as-is/to-be에 같은 시나리오를 돌려 행 수·합계·모달 문구를 뽑는 비교 스크립트를 에이전트에게 짜게 할 때 → [[playwright-skill]]처럼 결과물이 스크립트인 브라우저 스킬이 대화형 도구보다 다시 돌리기 쉽다. QA 실험대에서는 재현 스크립트 8개를 프로젝트에 남겼다(1회). 비교 용도로는 해 보지 않았다. install_risk medium. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 빈 목록·오류·느린 응답 같은 예외 화면을 as-is·to-be에 똑같이 주고 비교할 때 → [[msw]]: 같은 핸들러로 두 화면을 열어 예외 안내 차이만 드러냈다(데모 1회). 브라우저 도구의 네트워크 기록에는 MSW 응답이 서비스 워커 응답으로 남아 비교에 쓸 수 있다. v3에서 v2 옵션 이름 `onUnhandledRequest`는 조용히 무시되니 `onUnhandledFrame`을 쓴다([[cautions-low-2]] 364번). install_risk low, 근거 one-run(1회). [source: 2026-12-04-msw | as-of: 2026-12-04]
- to-be 컴포넌트의 기준 이미지를 로컬에서 남길 때 → [[storybook]] 11 + Vitest `toMatchScreenshot`(스토리 `run()`으로 렌더): 버튼 여백 변화(799px 차이)를 잡았다(작게 1회, 같은 OS에서 기준 생성 필요). 텔레메트리 기본 켜짐([[cautions-medium-2]] 167번). install_risk medium, 근거 one-run(1회). [source: 2026-12-04-storybook | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[gstack]] — 브라우저 QA·리뷰 묶음이다. `/qa-only`로 to-be에 as-is 조작을 재현하는 것은 아이디어일 뿐이고 setup이 2.2GB·전역 훅이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[superpowers]]·[[ecc]] — 개발 절차(dev-workflow) 묶음이다. ECC `inherit-legacy-style`·`browser-qa`는 파일만 읽은 아이디어다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[orca]]·[[openagents]]·[[paperclip]] — 에이전트 운영 도구다. 이관 작업 트리(paperclip)는 구조만, 화면 묶음별 스레드(openagents)는 문서 기준 아이디어였다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[bifrost]]·[[mastra]] — LLM 게이트웨이·앱 프레임워크다. mastra `.parallel()`로 as-is/to-be API를 비교하는 것은 시험하지 않은 아이디어다. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[taste-skill]]·[[hallmark]] — 새 마케팅 페이지용 디자인 스킬이다. hallmark `--before`/`--kept`("옮기다 잃은 버튼" 검사)는 README 아이디어다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[gpui-kit]]·[[gpui-ce]] — 웹 빌드가 캔버스 한 장이라 DOM으로 as-is/to-be를 비교할 수 없어 이관 대상 스택으로 맞지 않는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## Avoid or be careful

- [[page-agent]] 데모 번들은 단계마다 URL·화면 글자·입력값을 외부 무료 테스트 LLM으로 보낸다([[cautions]] 1번). `?autoInit=false`로 자기 `baseURL`을 주고, 삭제·결재 버튼은 `data-page-agent-not-interactive`로 숨기고 `maxSteps`를 낮춘다(18번). `apiKey`가 브라우저 코드에 드러난다([[cautions-medium]] 57번). [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[craft-anything]] `rebuild`는 PATH 밖 코딩 에이전트까지 찾아 설정에 넣고 실행했다([[cautions]] 10번). `setup`은 `~/.claude.json`에 쓰고([[cautions-medium]] 101번) 로그인 프로필 복사·Deep `page.html`에 화면 내용이 남는다(73번). 가짜 HOME·`CRAFT_ANYTHING_NO_KEYCHAIN=1`, `setup --dry-run`부터. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[chrome-devtools-mcp]]로 사내 화면을 열면 트레이스 URL이 CrUX로 나가고([[cautions]] 20번) 브라우저 내용 전체가 MCP 클라이언트로 간다(2번). `--no-performance-crux --no-usage-statistics`, `--no-javascript-evaluation`·`--allowedUrlPattern`. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[rea]]는 분석 결과를 `$HOME/Library/Caches/rea/evidence`에 7일간 남기고 `--fetch-source-maps`면 원본 소스가 그대로 든다([[cautions-medium]] 76번). `--no-retain`이나 `--evidence_output`. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 0건·통과를 "문제 없음"으로 읽지 않는다: `legacy-scan` 0건, floorplan Health "No problems found"([[cautions-low]] 181번), rea 노출 점검의 `unknown`(177번). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[headroom]]으로 as-is 그리드 HTML을 줄이면 행마다 가운데를 생략해 주문일자·금액이 모두 빠졌다. 셀 값 비교에는 쓰지 않고 그리드를 JSON으로 뽑아 넘긴다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- AI가 같은 소스에서 추론한 기대값은 독립된 증거가 아니라는 것이 legacy-modernization-agents 문서의 입장이다. to-be 테스트 기대값은 as-is 기록에서 가져온다. 그 도구의 `./doctor.sh setup`은 묻지 않고 `npm install -g @github/copilot@latest`를 돈다([[cautions-medium]] 116번). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- [[understand-anything]] `/understand-dashboard` 빠른 경로는 `npx --yes`로 GitHub 최신 tarball을 실행하고([[cautions-medium]] 84번) `--auto-update` 훅은 커밋마다 갱신을 지시한다(40번). 클론에서 뷰어를 빌드하고 범위를 좁힌다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Compared on the same bench

- 같은 7파일 jQuery·JSP 샘플에서 floorplan 대 understand-anything: 읽은 지침 58,551 대 184,472바이트, 에이전트가 쓴 결과 10,229 대 35,192바이트, 설치 의존성 0 대 512 패키지, 스크립트가 찾은 파일 사이 연결은 둘 다 0이었다. 시간(2분 34초 대 4분 46초)은 다른 세션 측정이라 참고용이다(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 같은 React 요청을 Vue로 옮긴 판에서 vue-skills 있음/없음: 한글 IME 차이(React 1건, Vue `v-model` 10건)를 두 세션 모두 고쳤고, 스킬 쪽만 공통 컴포넌트를 건드리지 않는 좁은 수정을 골랐다(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Not covered

- 로그인이 필요한 실제 업무 화면, JSP 서버 렌더링 화면 캡처, 큰 레거시 코드베이스에서의 도구 오탐·누락 비율은 확인하지 못했다. 일반 지식·웹 검색으로 보완한다.
- 점진 이전 아키텍처(라우팅·리버스 프록시, 마이크로 프런트엔드, 세션·인증 공유)와 데이터·API 이전은 다루지 않았다. 일반 지식·웹 검색으로 보완한다.
- jscodeshift·ast-grep·OpenRewrite 같은 코드모드와 시각 회귀 서비스, as-is 화면에 돌린 특성 테스트를 Fieldbook에서 직접 써 보지 않았다(Playwright Test로 회귀 테스트 쓰기는 QA 실험대에서 1회, 같은 응답 재현은 MSW 데모 1회, 컴포넌트 기준 이미지는 Storybook + Vitest로 작게만). 일반 지식·웹 검색으로 보완한다.
- 백엔드(Java·COBOL) 이관은 문서로만 봤고, 이관 범위 산정·병행 운영·사용자 전환은 범위 밖이다. 일반 지식·웹 검색으로 보완한다.
