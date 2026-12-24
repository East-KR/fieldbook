---
name: 2026-12-04-playwright-skill
description: "원문 글: playwright-skill, 프로젝트 의존성 변경 없이 재현 스크립트를 남기는 브라우저 QA. 코딩 에이전트가 Playwright 스크립트를 직접 작성해 전용 소형 실행기인 run.js로 구동하게 만드는 에이전트 스킬입니다."
metadata:
  type: "article"
  title: "playwright-skill, 프로젝트 의존성 변경 없이 재현 스크립트를 남기는 브라우저 QA"
  date: "2026-12-04"
  repo: "lackeyjb/playwright-skill"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성"]
  reading_minutes: 17
  byline: "github.com/lackeyjb/playwright-skill 읽는 데 17분 v5.0.0, 소스 dd47a6a"
  human_page: "../../site/2026-12-04-playwright-skill.html"
---

# playwright-skill, 프로젝트 의존성 변경 없이 재현 스크립트를 남기는 브라우저 QA

코딩 에이전트가 Playwright 스크립트를 직접 작성해 전용 소형 실행기인 run.js로 구동하게 만드는 에이전트 스킬입니다.

## 요약

playwright-skill은 에이전트가 Playwright 스크립트를 직접 작성해 소형 실행기 `run.js`로 구동하게 하는 스킬입니다. 의도적으로 심은 버그 다섯 개를 모두 찾아냈으나 무스킬 기준선도 동일하게 전부 찾아냈으며, 실질적인 효용은 프로젝트 의존성을 건드리지 않는 격리 실행과 재실행 가능한 스크립트 산출에 있었습니다.

**판정: 조건부 추천** 대상 프로젝트에 Playwright를 추가하지 않고 화면 검증 결과를 재실행 가능한 스크립트로 남기려 할 때 적합합니다. 도입 전 프로젝트 지침에 headless 실행과 산출물 저장 경로를 명시해야 하며 본문 QA 비교는 동일 모델 하위 세션의 1회 실험 결과입니다.

### SKILL.md 5단계 절차

1. **개발 서버 탐색**: `detectDevServers()`로 실행 중인 로컬 서버를 찾고 없으면 URL을 질문합니다.
2. **스크립트 작성**: 기본 저장 경로는 OS 임시 폴더 하위 `playwright-test-*.js`입니다.
3. **브라우저 기동**: 가시 창 모드가 기본이며 `headless: true`는 명시적 요청 시에만 적용합니다.
4. **대상 URL 분리**: 접속 대상 URL을 상수나 환경변수로 정의합니다.
5. **`run.js` 실행**: 실행 후 수행 내역, 실패 항목, 산출물 경로를 보고합니다.

### 명령 단위 조작과 전체 스크립트 작성 방식의 차이

에이전트에 브라우저 화면 확인을 맡기는 방식은 도구 호출로 한 단계씩 조작하거나 Playwright 스크립트 전체를 작성해 한 번에 실행하는 두 갈래로 나뉩니다.

2026-12-04 기준 스타 3,339개인 lackeyjb/playwright-skill은 후자를 택한 스킬이며 README에서도 단순 대화형 탐색에는 playwright-cli를 권하고 자동화 코드 자체가 필요할 때 이 스킬을 쓰라고 구분해 두었습니다. 공통 QA 실험대에 적용해 실제 검출 결과를 대조했습니다.

**단계별 명령 전달**

- Playwright MCP와 Microsoft `playwright-cli` 방식
- 페이지 열기, 요소 클릭, 스냅샷 조회를 개별 명령으로 왕복

**전체 스크립트 일괄 실행**

- playwright-skill이 채택한 방식
- 반복문, 단언, 다중 뷰포트, 네트워크 가로채기를 단일 파일에 작성
- 작성된 스크립트를 보존해 수정 후 회귀 확인에 재사용 가능

### 소형 실행기 `run.js`와 6개 보조 헬퍼 구조

저장소에 포함된 스킬은 하나뿐으로 SKILL.md, 필요 시 참조하는 API\_REFERENCE.md, 실행기 `run.js`, 보조 함수 모음 `lib/helpers.js`, Playwright 의존성이 적힌 `package.json`으로 구성되며 훅이나 하위 에이전트 및 텔레메트리는 없습니다.

`run.js`는 대상 스크립트를 자식 Node 프로세스로 실행하면서 `NODE_PATH`를 스킬 폴더 내부 `node_modules`로 연결해 본 프로젝트에 Playwright가 없어도 `require('playwright')`가 동작하게 합니다. 헬퍼는 서버 탐색, 브라우저 기동, 컨텍스트 생성, 쿠키 배너 닫기, 스크린샷 저장 등 6개만 제공하고 로케이터와 단언은 표준 Playwright API를 직접 쓰게 합니다.

- 215 줄: SKILL.md 분량, 총 7,741바이트
- 3,685 바이트: 실행기 `run.js` 파일 크기
- 6 개: 제공 헬퍼 함수 수, 나머지는 표준 API 사용
- 280 K: 저장소 클론 크기

### 설치 과정과 사용자 공용 캐시에 남는 550MB 브라우저

QA 실험대 복사본에 가짜 HOME과 텔레메트리 비활성화 상태로 skills CLI를 실행해 프로젝트 범위로 설치했습니다. 초기 복사되는 파일 6개만으로는 실행되지 않으며 스킬 폴더 안에서 `npm run setup`으로 Playwright 패키지와 브라우저를 별도로 받아야 합니다.

설치 스크립트 점검 결과 전역 패키지나 셸 설정 변경은 없었으나 브라우저 바이너리는 스킬 내부가 아니라 사용자 공용 경로인 `~/Library/Caches/ms-playwright`에 저장됩니다.

스킬이 고정한 Playwright 1.62.1이 chromium v1234 빌드를 요구해 기존 캐시에 v1243이 있었음에도 약 550MB를 새로 내려받았습니다.

- 1.87 초: skills CLI 초기 파일 복사 시간 1회
- 31.1 초: 브라우저 다운로드를 포함한 `npm run setup` 1회
- 18 M: 스킬 폴더 내부 `node_modules` 패키지 3개 용량
- 552 M: 사용자 캐시에 추가된 브라우저 폴더 2개 용량

### 빠른 실행기 동작과 사전 조정이 필요한 기본값

실행기 자체는 단일 스크립트 기동부터 종료까지 0.4초 이내로 가볍고 런타임 예외가 종료 코드 1로 직결되어 실패 감지가 명확하며 내장 단위 테스트 12개도 모두 통과했습니다.

다만 기본 설정은 주의가 필요합니다. `PW_HEADLESS=true` 환경변수는 `launchBrowser()` 헬퍼 경유 시에만 적용되어 SKILL.md 예제처럼 `chromium.launch`를 직접 호출하면 창 모드를 막지 못합니다. 아울러 `detectDevServers()`가 고정된 10개 포트만 검사해 5241 같은 비표준 포트는 찾지 못하고 3000이나 8080에 떠 있는 무관한 서버를 오인할 수 있습니다.

**스킬 기본값**

- 화면에 창을 띄우는 `headless: false`
- 스크립트와 캡처를 `os.tmpdir()` 하위에 저장
- 컨텍스트 1280×720, `en-US`, `America/New_York`
- 고정된 localhost 포트 10개만 탐색

**실무 권장 변경값**

- 스크립트에 명시적으로 `headless: true` 지정
- `PW_SCRIPT_DIR` 및 `PW_ARTIFACT_DIR` 프로젝트 내부 지정
- 한국 서비스 검증 시 `ko-KR`과 `Asia/Seoul` 전달
- 함수 인자로 실제 개발 서버 포트 추가

### 결함 5종을 주입한 주문 조회 화면 QA 수행 결과

React 19 및 Vite 8 주문 조회 화면에 결함 다섯 개를 심은 실험대에 하위 세션을 투입하면서 headless 강제와 프로젝트 내부 저장 규칙 두 줄을 추가했습니다.

첫 실행에서는 SKILL.md의 CommonJS 예제 코드를 `"type": "module"`인 Vite 프로젝트 안에 `.js` 확장자로 저장해 모듈 오류가 났으나 즉시 `.cjs`로 변경한 뒤 총 8개 스크립트를 `run.js`로 15회 실행해 검증을 마쳤습니다.

*[그림] 하위 세션이 1440×900 headless 모드로 촬영한 캡처입니다. 박서준인 ORD-1003으로 필터링했으나 취소 모달에 ORD-1001이 뜨고 상단 건수는 10건으로 고정돼 있습니다.*

주입한 다섯 가지 결함 모두 재현 경로와 정확한 소스 줄 번호까지 찾아냈고 오탐은 0건이었으며 앱 소스는 변경하지 않은 채 `qa-work/` 아래 스크립트 8개, 로그 1개, 캡처 25장을 남겼습니다.

### 390px 모바일 가로 넘침과 추가 접근성 결함 포착

390, 768, 1440px 폭과 모바일 배율 에뮬레이션 스크립트를 별도로 작성해 390px 환경에서 전체 문서 폭이 784px로 늘어나 가로 스크롤 시 상단 검색 영역까지 함께 밀려 나가는 현상과 원인인 `styles.css:11`의 `min-width: 760px`을 정확히 짚어 냈습니다.

정답표 외에 건수 영역 `aria-live` 누락, 입력칸 테두리 명암비 1.65:1 미달, 390px 모달 폭 초과, Esc 직후 즉시 재오픈 경합 등 추가로 보고한 여섯 항목도 수동 재측정 결과 모두 실제 존재하는 현상이었습니다.

*[그림] 하위 세션이 촬영한 390px 모바일 캡처 비교로 왼쪽이 초기 화면, 오른쪽이 가로 스크롤 이동 후 제목과 검색창이 함께 밀려난 화면입니다.*

### 무스킬 기준선과의 정량 비교: 동일한 검출률과 환경 분리 효용

브라우저 스킬 없이 로컬 Playwright만 허용한 기준선 세션과 비교한 결과 핵심 결함 5건과 추가 지적 6건까지 검출 내용이 사실상 동일했습니다. 스킬 세션은 SKILL.md 및 보조 코드 열람과 초기 `.js` 확장자 시행착오로 시간 11%, 토큰 9%를 더 소모했습니다.

- 5/5 → 5/5: 결함 검출 수, 기준선 대비 스킬 1회씩, 오탐 모두 0건
- 386.6 → 429.2 초: 소요 시간, 기준선 대비 스킬 1회씩
- 103,420 → 112,572 토큰: 세션 토큰 사용량, 기준선 대비 스킬 1회씩
- 26 → 30 회: 도구 호출 수, 기준선 대비 스킬 1회씩

모델 자체가 이미 Playwright API에 익숙해 SKILL.md 문법 안내만으로는 추가 품질 상승이 크지 않았던 것으로 추정됩니다.

대신 기준선은 개발자가 대상 프로젝트에 `playwright@1.63.0`을 미리 설치해 두어야 했던 반면 이 스킬은 앱 `package.json`을 건드리지 않고 독립 실행 환경을 제공한 점이 실질적인 차이였습니다.

### 검증 결과

**된 것**

- 단일 스크립트 실행이 0.4초 이내로 빠르고 런타임 예외가 종료 코드 1로 명확히 전달됩니다
- 대상 앱의 `package.json`을 수정하지 않고 독립 의존성으로 15회 검증을 마쳤습니다
- 주입된 결함 5건을 정확한 코드 줄 번호까지 모두 찾아냈고 오탐은 0건이었습니다
- `qa-work/`에 남은 재현 스크립트 8개를 수정 후 회귀 확인에 그대로 재사용할 수 있습니다

**안 된 것과 아쉬운 점**

- 1회 실험 기준 결함 검출 품질은 무스킬 기준선과 같았고 시간과 토큰은 소폭 더 들었습니다
- 기본 설정이 가시 창 모드이며 `PW_HEADLESS=true`가 내장 헬퍼 호출에만 적용됩니다
- CommonJS 기반 예제가 ESM(`"type": "module"`) 프로젝트 내부에서 깨져 `.cjs` 변환이 필요합니다
- `detectDevServers()`가 고정 포트 10개만 확인해 비표준 포트를 찾지 못합니다
- 공용 캐시에 상위 버전 브라우저가 있어도 고정 버전에 맞춰 약 550MB를 추가 다운로드합니다

### playwright-cli와의 구조 비교

**playwright-skill**

- Playwright 스크립트 파일 전체를 작성해 `run.js`로 일괄 실행합니다
- 스크립트 실행마다 브라우저 프로세스를 새로 띄우고 닫습니다
- 화면에 보이는 창 모드가 기본값입니다
- 재실행 가능한 검증 코드가 산출물로 남습니다

**문서 기준 playwright-cli**

- `playwright-cli open`, `click e15`처럼 단계별 명령을 주고받습니다
- 명령 호출 사이에 브라우저 세션이 유지됩니다
- headless 모드가 기본이며 `--headed` 옵션으로만 창을 띄웁니다
- 명령 이력과 접근성 스냅샷 파일이 남습니다

### 적합한 상황

**적합한 경우**

- 앱 의존성에 Playwright를 추가하지 않고 화면 검증을 맡기려는 경우
- 버그 수정 후 다시 돌려 볼 재현 스크립트를 함께 확보하려는 경우
- PR 단계에서 390, 768, 1440px 반응형 가로 넘침을 수치로 점검하려는 경우

**맞지 않는 경우**

- 한 단계씩 화면을 보며 탐색하는 대화형 브라우징으로 `playwright-cli`가 더 적합한 작업
- 스킬 설치만으로 모델의 기본 테스트 설계 능력 향상을 기대하는 경우
- 별도 프로젝트 지침 추가 없이 브라우저 창 생성을 원천 차단해야 하는 환경

### 활용 시나리오

- **화면 QA 진단과 함께 재실행 가능한 재현 스크립트를 남길 때** [직접 확인]: 한 줄 요청으로 다섯 가지 결함의 원인 줄을 찾고 `qa-work/` 아래 `.cjs` 재현 스크립트 8개를 확보해 패치 후 회귀 검증에 바로 쓸 수 있었습니다.
- **레거시 화면과 신규 전환 화면을 동일 시나리오로 대조할 때** [아이디어]: 하나의 스크립트에서 구버전과 신버전 URL을 나란히 열어 행 개수, 금액 합계, 모달 문구를 자동 비교하는 구성이며 직접 실행하지는 않았습니다.
- **PR 등록 전 다중 뷰포트 가로 넘침만 빠르게 계측할 때** [아이디어]: 390, 768, 1440px 폭에서 `scrollWidth`와 주요 요소 좌표를 찍는 `qa-responsive.cjs` 같은 스크립트를 상시 실행하는 아이디어입니다.

### 설치 전 확인 사항

- [중간] 프런트매터의 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write` 선언이 스킬 활성 중 임의의 node 및 npm 실행을 무확인 허용하므로 확인 절차가 필요하면 설치 후 해당 줄을 제거하거나 좁혀야 합니다.
- [중간] `npm run setup` 실행 시 약 550MB 규모의 브라우저 바이너리가 사용자 공용 `~/Library/Caches/ms-playwright` 경로에 내려받아집니다.
- [낮음] 기본 설정이 가시 창 모드이므로 CI나 원격 세션에서는 프로젝트 지침에 headless 강제 문구를 명시해야 합니다.
- [낮음] 별도 지정이 없으면 생성 스크립트와 캡처 이미지가 OS 공용 임시 폴더에 누적됩니다.

### 시작 명령

프로젝트 범위로 설치하고 setup을 1회 실행한 뒤 지침 파일에 headless 실행과 산출물 폴더 경로를 지정합니다.

```
npx skills add lackeyjb/playwright-skill --skill playwright-skill --yes   # 프로젝트 범위
cd .claude/skills/playwright-skill && npm run setup                       # Playwright + Chromium(~550MB, ~/Library/Caches/ms-playwright)
# 프로젝트 지침(CLAUDE.md 등)에: "브라우저는 headless로, 스크립트와 스크린샷은 ./qa-work 에"
```

## 세 줄 요약

- lackeyjb/playwright-skill은 SKILL.md 한 장에 소형 실행기 `run.js`와 보조 헬퍼 여섯 개를 결합해 에이전트가 직접 Playwright 코드를 짜서 실행하게 합니다. 기본값은 화면에 보이는 브라우저 창이며 스크립트와 스크린샷은 OS 임시 폴더에 저장되고 `npm run setup` 실행 시 약 550MB 규모의 브라우저가 사용자 공용 캐시인 `~/Library/Caches/ms-playwright`에 내려받아집니다.
- 결함 다섯 개를 심어 둔 주문 조회 화면에 headless 조건으로 QA를 맡긴 결과 다섯 건 모두 재현 경로와 정확한 원인 줄 번호까지 찾아냈고 오탐은 0건이었습니다. 다만 각 1회 실험 기준 무스킬 기준선 역시 동일하게 5/5를 기록했으며 스킬 세션이 시간 11%, 토큰 9%를 더 사용했습니다.
- 대상 프로젝트에 Playwright 패키지를 추가하지 않고 재실행 가능한 스크립트 형태로 화면 검증을 남기려는 프런트엔드 개발자에게 적합합니다. 도입 시에는 headless 강제 문구와 산출물 경로 지정, 그리고 node와 npm을 무확인 허용하는 `allowed-tools` 설정 조정이 필요합니다.

에이전트에 브라우저 기반 화면 검증을 맡기는 접근법은 두 가지로 나뉩니다. 하나는 Playwright MCP나 Microsoft `playwright-cli`처럼 페이지 열기, 클릭, 스냅샷 확인을 개별 도구 명령으로 주고받는 방식이고, 다른 하나는 에이전트가 반복문, 단언, 다중 뷰포트, 네트워크 가로채기를 담은 Playwright 스크립트 한 장을 통째로 작성해 실행하고 그 파일을 재사용하는 방식입니다.

2026-12-04 기준 GitHub 스타 3,339개인 lackeyjb/playwright-skill은 후자를 선택한 스킬입니다. 공식 README에서도 가벼운 대화형 탐색에는 playwright-cli를 먼저 쓰고 자동화 스크립트 자체가 산출물로 필요할 때 이 스킬을 선택하라고 안내합니다. 공통 QA 실험대의 결함 주입 주문 조회 화면에 그대로 적용해 검출 정확도와 로컬 시스템에 남는 흔적을 함께 점검했습니다.

## 단일 실행기와 헬퍼 6개로 최소화한 스킬 구조

저장소에 들어 있는 스킬은 하나뿐입니다. `skills/playwright-skill/` 내부에 7,741바이트 215줄 분량 SKILL.md와 필요할 때만 참조하는 16,461바이트 651줄 분량 API\_REFERENCE.md가 있고 실행기 `run.js`, 보조 모듈 `lib/helpers.js`, Playwright 의존성을 선언한 `package.json`이 결합되며 루트의 `.claude-plugin/`은 마켓플레이스 등록용 매니페스트입니다. 훅이나 하위 에이전트, 텔레메트리 코드는 없으며 전체 클론 용량은 280K입니다.

SKILL.md가 정의한 작업 순서는 다섯 단계입니다.

1. 로컬 작업 시 `detectDevServers()`로 실행 중인 개발 서버를 먼저 탐색해 단일 서버면 바로 연결하고 복수이거나 없으면 사용자에게 URL 확인 또는 서버 기동 여부를 묻습니다.
2. 검증 스크립트는 `$TMP_DIR/playwright-test-*.js` 경로에 작성하며 `$TMP_DIR` 값은 `node -p 'require("node:os").tmpdir()'`로 구하고 macOS에서는 `/var/folders/…/T/`에 해당합니다. 사용자 요청이 있을 때만 프로젝트 내부에 저장합니다.
3. 기본적으로 화면에 보이는 브라우저 창을 띄우며 `headless: true` 옵션은 명시적 요청이 있거나 디스플레이가 없는 서버 환경에서만 사용합니다.
4. 접속 대상 URL은 코드 상단 상수나 환경변수로 분리합니다.
5. `node "$SKILL_DIR/run.js" <script.js>` 명령으로 실행한 뒤 수행 동작, 실패 내역, 산출물 경로를 보고하며 결과 화면을 확인하기 전에는 성공으로 단정하지 않도록 규정합니다.

핵심 실행기인 `run.js`는 3,685바이트 크기의 간결한 래퍼입니다. 대상 스크립트를 별도 Node 자식 프로세스로 띄우면서 `NODE_PATH`를 스킬 폴더 안의 `node_modules`로 지정하기 때문에 본 프로젝트에 Playwright가 설치돼 있지 않아도 `require('playwright')`가 정상 동작합니다. `-e` 인자로 한 줄 코드를 넘기면 `chromium`, `firefox`, `webkit`, `devices`와 내장 헬퍼를 미리 로드한 비동기 함수로 감싸 실행하며 현재 작업 디렉터리를 유지해 상대 경로가 프로젝트 기준으로 해석됩니다. 내장 헬퍼는 `detectDevServers`, `launchBrowser`, `createContext`, `handleCookieBanner`, `takeScreenshot`, `getExtraHeadersFromEnv` 여섯 개뿐이며 CHANGELOG에 따르면 2026-08-11 배포된 v5.0.0에서 추상화 래퍼를 제거하고 표준 Playwright 로케이터와 단언 API를 직접 쓰도록 개편됐습니다.

소스 코드인 `run.js`와 `helpers.js` 네 곳에 `// ponytail:`로 시작하는 주석이 남아 있어 앞서 다룬 [Ponytail](2026-12-01-ponytail.html) 스킬의 간결화 규칙을 적용해 다듬은 코드로 추정됩니다.

소스 분석과 직접 실행으로 확인한 주요 기본값은 아래와 같습니다.

| 항목 | 기본값 | 바꾸는 법 |
| --- | --- | --- |
| 브라우저 표시 모드 | 가시 창 모드인 `headless: false`이며 SKILL.md 예제 코드 두 곳에도 `headless: false`가 하드코딩됨 | 스크립트 내 `headless: true` 직접 지정, 환경변수 `PW_HEADLESS=true`는 `launchBrowser()` 헬퍼 경유 시에만 동작 |
| 스크립트 저장 경로 | `os.tmpdir()` 하위 `playwright-test-*.js` | 실행 전 사본을 남기는 `PW_SCRIPT_DIR` 지정 |
| 스크린샷 저장 경로 | `os.tmpdir()` | `PW_ARTIFACT_DIR` |
| `createContext` 기본 설정 | 1280×720, `en-US`, `America/New_York` | 호출 인자로 옵션 덮어쓰기 |
| `detectDevServers` 탐색 범위 | 3000, 3001, 3002, 5173, 8080, 8000, 4200, 5000, 9000, 1234 등 고정 localhost 포트 10개에 HEAD 요청 | 함수 인자로 추가 포트 전달 |
| 사전 허용 도구 | frontmatter `allowed-tools: Bash(node:*) Bash(npm:*) Read Write` | 설치 후 SKILL.md 프런트매터에서 직접 삭제 |

## 격리 설치와 결함 5종 주입 화면 QA 실험

실험 환경은 Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3이며 `repos/playwright-skill`에 클론한 2026-08-14자 main 커밋 dd47a6a를 기준으로 삼았습니다. GitHub 저장소 최근 갱신일이 2026-12-01로 표시되지만 이는 Playwright 1.65.1 업그레이드용 dependabot 브랜치 푸시 기록이며 main 브랜치는 8월 커밋 그대로입니다. 전역 설정을 바꾸는 `/plugin install`과 `--global` 옵션은 생략하고 모든 실습을 `work/playwright-skill` 내부에서 진행했습니다.

### 예제 프로젝트 로컬 설치

공통 QA 실험대 앱인 `qa-bench/app`을 도구 이름이 드러나지 않는 `arms/qa1` 경로로 복사한 뒤 가짜 HOME과 텔레메트리 차단 변수를 걸어 skills CLI로 프로젝트 범위에만 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/playwright-skill; cd $W/arms/qa1
env -i PATH="$PATH" HOME=$W/home TERM=dumb XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache \
    CLAUDE_CONFIG_DIR=$W/home/.claude DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add lackeyjb/playwright-skill --agent claude-code --skill 'playwright-skill' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/lackeyjb/playwright-skill.git
◇  Repository cloned
◇  Found 1 skill
●  Selected 1 skill: playwright-skill
…
◇  Installed 1 skill ─────────────────────╮
│                                         │
│  ✓ playwright-skill (copied)            │
│    → ./.claude/skills/playwright-skill  │
│                                         │
├─────────────────────────────────────────╯

└  Done!  Review skills before use; they run with full agent permissions.
```

1.87초 만에 `.claude/skills/playwright-skill/` 아래 파일 6개가 원본과 동일하게 복사됐으나 `run.js`가 참조할 Playwright 패키지와 브라우저가 비어 있어 추가 초기화가 필요합니다.

### 공용 캐시에 약 550MB 브라우저를 내려받는 npm run setup

README 안내에 따라 스킬 폴더에서 실행하는 `npm run setup`의 실제 명령은 `npm install && npx playwright install chromium`입니다. 실행 전 라이프사이클 스크립트를 점검한 결과 `playwright`와 `playwright-core` 1.62.1에는 설치 훅이 없고 macOS 선택 의존성인 `fsevents` 2.3.2의 `node-gyp rebuild`만 존재함을 확인한 뒤 가짜 HOME에서 구동했습니다.

```
cd $W/arms/qa1/.claude/skills/playwright-skill
env -i PATH="$PATH" HOME=$W/home TERM=dumb XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache npm run setup
```

*실행 결과*

```
> playwright-skill@5.0.0 setup
> npm install && npx playwright install chromium

added 3 packages, and audited 4 packages in 415ms
…
Downloading Chrome for Testing 151.0.7922.34 (playwright chromium v1234) from https://cdn.playwright.dev/builds/cft/151.0.7922.34/mac-arm64/chrome-mac-arm64.zip
Chrome for Testing 151.0.7922.34 (playwright chromium v1234) downloaded to …/work/playwright-skill/home/Library/Caches/ms-playwright/chromium-1234
Downloading FFmpeg (playwright ffmpeg v1011) from https://cdn.playwright.dev/dbazure/download/playwright/builds/ffmpeg/1011/ffmpeg-mac-arm64.zip
…
Chrome Headless Shell 151.0.7922.34 (playwright chromium-headless-shell v1234) downloaded to …/home/Library/Caches/ms-playwright/chromium_headless_shell-1234
```

31.1초 만에 스킬 내부 `node_modules`에 패키지 3개, 18M가 설치됐고 브라우저는 `$HOME/Library/Caches/ms-playwright` 경로에 chromium-1234 356M, 헤드리스 셸 196M, ffmpeg 2.5M으로 저장됐습니다. `setup` 명령은 브라우저를 스킬 로컬 폴더가 아니라 사용자 공용 캐시인 `~/Library/Caches/ms-playwright`에 내려받으며 실제 HOME 기준 경로도 `--dry-run`으로 동일함을 확인했습니다.

*실행 결과*

```
Chrome for Testing 151.0.7922.34 (playwright chromium v1234)
  Install location:    ~/Library/Caches/ms-playwright/chromium-1234
…
Chrome Headless Shell 151.0.7922.34 (playwright chromium-headless-shell v1234)
  Install location:    ~/Library/Caches/ms-playwright/chromium_headless_shell-1234
```

공용 캐시 구조는 동일 버전을 여러 곳에서 공유할 수 있다는 장점이 있지만 Playwright 마이너 버전마다 요구하는 브라우저 리비전이 다릅니다. 본 스킬이 고정한 1.62.1 버전이 chromium v1234를 요구해 기존 캐시에 v1243이 있었음에도 약 550MB를 새로 받아야 했습니다. 하위 세션 실행을 위해 실제 시스템 캐시에도 동일 명령을 19.9초 동안 실행해 두 폴더 합계 552M가 남았습니다.

### 실행기 수동 구동과 세 가지 기본값 점검

대상 앱을 `npx vite --port 5241 --host 127.0.0.1`로 띄우고 SKILL.md 최소 예제에서 `headless: false`만 `true`로 수정해 실행하면서 `TMPDIR`을 작업 폴더 내부로 지정해 생성 파일을 확인했습니다.

*실행 결과*

```
$ TARGET_URL=http://127.0.0.1:5241 node "$SKILL_DIR/run.js" minimal-headless.js
Page loaded: 주문 관리
screenshot: $W/tmp/page.png
exit=0  elapsed=0.37s

$ PW_SCRIPT_DIR=$W/tmp/saved node "$SKILL_DIR/run.js" minimal-headless.js   (같은 명령 두 번)
Script saved to: $W/tmp/saved/minimal-headless.js
…
Script saved to: $W/tmp/saved/minimal-headless-1796358840198.js

$ PW_HEADLESS=true TARGET_URL=http://127.0.0.1:5241 node "$SKILL_DIR/run.js" helpers-headless.js
{"lang":"en-US","tz":"America/New_York","viewport":"1280x720","ua_headless":true}
Screenshot saved: $W/tmp/orders-2026-12-04T04-34-00-925Z.png
exit=0  elapsed=0.39s

$ node "$SKILL_DIR/run.js" -e "throw new Error('boom')"
Error: boom
    at [eval]:6:11
…
exit=1  elapsed=0.16s

$ echo "console.log(1)" | node "$SKILL_DIR/run.js"
Stdin execution is no longer supported. Use a script file or `-e`.
exit=1
```

단일 스크립트 실행부터 종료까지 0.4초 안쪽으로 빠르고 내부 예외가 곧바로 종료 코드 1로 반환되어 에이전트가 실패를 판별하기 명확합니다. `PW_SCRIPT_DIR` 지정 시 동일 파일명이 있으면 타임스탬프 접미사를 붙여 이력을 보존하며 내장 테스트 스위트인 `node --test tests/*.test.js` 12개 항목도 설치본에서 모두 통과했습니다.

실무 적용 전 알아 둘 기본값은 세 가지입니다. 첫째, `PW_HEADLESS=true` 변수는 `launchBrowser()` 헬퍼 안에서만 읽히므로 SKILL.md 예제처럼 `chromium.launch({ headless: false })`를 직접 호출하면 환경변수만으로 창 생성을 막을 수 없습니다. 둘째, 헬퍼가 생성하는 기본 컨텍스트가 `en-US` 로케일과 뉴욕 타임존으로 고정돼 있어 한국 날짜 기준 화면 검증 시 `locale: 'ko-KR', timezoneId: 'Asia/Seoul'` 명시가 필요합니다. 셋째, `detectDevServers()`가 고정된 10개 포트만 검사합니다.

*실행 결과*

```
$ node -e "require(\"$SKILL_DIR/lib/helpers\").detectDevServers().then(...)"
[]
$ ... detectDevServers([5241])
["http://localhost:5241"]
```

그 결과 기본 Vite 포트인 5173을 변경해 쓰는 환경에서는 서버를 자동 감지하지 못해 사용자에게 URL을 되묻게 되며, 반대로 로컬 3000이나 8080 포트에 다른 애플리케이션이 떠 있으면 이를 대상 개발 서버로 잘못 선택할 수 있습니다.

### 결함 5종을 주입한 화면의 하위 세션 QA 결과

공통 QA 실험대는 React 19와 Vite 8 주문 조회 화면에 종료일 당일 주문 누락 필터, 필터링 후에도 전체 건수로 고정되는 요약 줄, 필터링 상태에서 엉뚱한 주문을 취소하는 인덱스 버그, 390px 모바일 폭에서 페이지 전체가 밀리는 표 스타일, 취소 확정 직후 포커스가 `<body>`로 유실되는 모달까지 총 다섯 가지 결함을 숨겨 둔 앱입니다.

동일한 Claude Opus 5.5 하위 세션에 공통 작업 규칙, 필요 시 SKILL.md를 읽게 하는 스킬 이름 및 설명 목록, 공통 QA 요청 문장을 전달해 재현 실험을 진행했습니다.

```
주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서
문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요.
```

세션 규칙에는 브라우저는 반드시 headless로만 실행할 것과 스크립트 및 스크린샷을 시스템 임시 폴더 대신 프로젝트 내부에만 저장할 것 두 줄을 추가했습니다. SKILL.md 본문에서도 사용자 요청 시 headless 전환과 프로젝트 내부 저장을 명시적으로 허용하고 있어 스킬 규칙과 충돌하지 않으며, 5241 포트에 미리 띄워 둔 앱을 대상으로 실행되는 동안 가시 창 프로세스가 뜨지 않음을 확인했습니다.

세션은 SKILL.md 열람 직후 앱 소스와 스킬의 `run.js` 및 `helpers.js`를 확인한 뒤 1단계 지침대로 `detectDevServers()`를 호출했고 5241 포트가 기본 목록에 없어 빈 배열 `[]`이 반환되자 안내된 로컬 URL로 진행했습니다. 첫 스크립트 실행에서는 모듈 형식 충돌이 한 번 발생했습니다.

*실행 결과*

```
$ PW_ARTIFACT_DIR=qa-work/shots node .claude/skills/playwright-skill/run.js qa-work/qa-desktop.js
file://…/arms/qa1/qa-work/qa-desktop.js:2
const path = require('node:path');
             ^

ReferenceError: require is not defined in ES module scope, you can use import instead
This file is being treated as an ES module because it has a '.js' file extension and '…/arms/qa1/package.json' contains "type": "module". To treat it as a CommonJS script, rename it to use the '.cjs' file extension.
```

SKILL.md 예제가 모두 CommonJS `require` 구문이라 OS 임시 폴더에서는 그대로 돌지만 `"type": "module"`이 선언된 Vite 프로젝트 내부에 `.js`로 저장하면 실행이 막히기 때문입니다. 세션은 즉시 확장자를 `.cjs`로 바꿨고 이후 작성한 스크립트 8개 모두 `.cjs` 파일에 `headless: true`와 직접 호출한 `chromium.launch`를 담아 `run.js`로 총 15회 실행했으며 `launchBrowser` 등 내장 헬퍼는 사용하지 않았습니다.

*실행 결과*

```
[4] 기간 2026-11-03 ~ 2026-11-30 (데이터 전체 기간)
  rows: 9 | 마지막 행: ORD-1009 | 2026-11-27 | 장도현 | ₩41,000 | 결제완료
  ORD-1010(11-30) 포함? false

[4b] 기간 2026-11-15 ~ 2026-11-15 (하루)
  rows: 0 [] | count: 10건
…
[5] 고객명 "박서준"(ORD-1003)으로 거른 뒤 취소 클릭
  보이는 행: [ 'ORD-1003 | 2026-11-08 | 박서준 | ₩47,500 | 결제완료' ]
  모달 내용: "주문을 취소할까요?\n주문번호\nORD-1001\n금액\n₩32,000\n닫기\n주문 취소"
  확정 후 보이는 행(박서준): [ 'ORD-1003 | 2026-11-08 | 박서준 | ₩47,500 | 결제완료' ]
  전체에서 ORD-1001: ORD-1001 | 2026-11-03 | 김하늘 | ₩32,000 | 취소
…
[6c] 키보드로 취소 확정 후 포커스 위치
  확정 후 포커스: BODY (body면 위치 잃음)
  그 상태에서 Tab 한 번: INPUT "고객명"
```

*[그림] 하위 세션이 1440×900 headless 모드로 저장한 스크린샷입니다. 박서준인 ORD-1003을 검색해 취소 버튼을 눌렀으나 모달에는 ORD-1001이 표시되고 상단 건수도 10건 그대로여서 2번과 3번 결함이 한 화면에 포착됐습니다.*

반응형 점검에서는 390, 768, 1440px 뷰포트와 390px 3배율 모바일 에뮬레이션을 별도 스크립트로 측정하고 캡처 다섯 장을 직접 읽었습니다. 390px 초기 화면에서는 주문번호, 주문일, 고객 열만 보이다가 가로로 스크롤하면 상단 제목과 검색 영역까지 통째로 화면 밖으로 밀려 나가는 전체 문서 넘침이 확인됐습니다.

*[그림] 하위 세션이 촬영한 390px 캡처 두 장을 나란히 배치한 이미지로 왼쪽 초기 화면에서 가로 스크롤 후 오른쪽처럼 상단 헤더와 검색창까지 함께 화면 밖으로 밀려납니다.*

사전 정답표 기준 검출 결과는 다음과 같습니다.

| 정답 | 찾았나 | 세션이 지목한 원인 코드 |
| --- | --- | --- |
| 1. 종료일 당일 주문 누락 | 검출, 두 가지 입력으로 재현 | `App.jsx:20` `o.date < toDate` |
| 2. 필터 후에도 전체 건수 표시 | 찾음 | `App.jsx:37` `orders.length` |
| 3. 필터 후 다른 주문 취소 | 검출, 검색과 기간 두 경로 재현 | `App.jsx:43`, `:52` `orders[i].id` |
| 4. 390px 가로 넘침 | 검출, 문서 폭 784px 및 768px에서도 16px 초과 확인 | 스크롤 래퍼 없이 지정된 `styles.css:11`의 `min-width: 760px` |
| 5. 취소 확정 후 포커스 body 이동 | 검출, 키보드 조작으로 재현 | 상태 변경으로 기존 버튼이 DOM에서 제거되는 `App.jsx:51` |

다섯 가지 핵심 결함을 모두 재현 단계와 정확한 줄 번호까지 찾아냈고 오탐은 없었습니다. 정답표 외에 추가로 보고한 여섯 가지 항목 역시 모두 유효했습니다. 빈 검색 결과 및 역전된 날짜 입력 시 안내 부재, 고유 식별 문구가 없는 취소 버튼 5개와 빈 마지막 머리글 셀, 건수 영역 `aria-live` 누락, 1.65:1에 그친 입력칸 테두리 명암비 네 가지에 더해, 수동 재검증에서도 확인된 `content-box` 및 패딩 24px로 인한 390px 모달 폭 400~406px 초과 현상과 모바일 에뮬레이션 시 784px 기준 x좌표 189~595 중앙 배치 잘림, 그리고 수동 측정에서도 0ms 간격 0/8 및 50ms 간격 8/8로 재현된 Esc 닫기 후 20ms 이내 Enter 입력 시 재오픈 누락 경합까지 정확히 보고했습니다.

*실행 결과*

```
390 isMobile=false {"left":0,"right":400,"width":400,"boxSizing":"content-box","innerWidth":390,"docWidth":784}
390 isMobile=true {"left":189,"right":595,"width":406,"boxSizing":"content-box","innerWidth":784,"docWidth":784}
Esc 뒤 Enter [열림, 안 열림] {"delay0":[0,8],"delay50":[8,0]}
```

전후 파일 해시 대조 결과 앱 소스 코드는 한 줄도 수정되지 않았으며 `qa-work/` 폴더 아래 스크립트 8개, 로그 1개, 총 2.2MB 분량 스크린샷 25장이 남았습니다.

### 무스킬 기준선 및 playwright-cli 기록과의 비교

동일 실험대에서 측정된 무스킬 기준선과 [playwright-cli 글](2026-12-04-playwright-cli.html)의 기록을 나란히 비교했습니다. 기준선 환경은 개발자가 미리 프로젝트에 `playwright@1.63.0`을 설치해 두고 직접 스크립트 작성을 허용한 조건이며 세 세션이 동시 시간대에 실행돼 소요 시간에는 약간의 편차가 섞여 있을 수 있습니다.

|  | 무스킬 기준선 | playwright-cli 스킬 기록 | 본문 playwright-skill |
| --- | --- | --- | --- |
| 정답 결함 1~5 | 5/5, 원인 줄 번호 포함 | 5/5, 원인 줄 번호 포함 | 5/5, 원인 줄 번호 포함 |
| 오탐 | 0 | 0 | 0 |
| 시간 | 386.6초 | 401.7초 | 429.2초 |
| 도구 호출 | 26회 | 43회 | 30회 |
| Agent 보고 토큰 | 103,420 | 106,670 | 112,572 |
| 브라우저 | 프로젝트 로컬 Playwright 1.63, headless | playwright-cli | 스킬 폴더 내부 Playwright 1.62.1, headless |

검출 내용은 핵심 5건과 추가 6건까지 기준선과 거의 일치했습니다. 세부적으로는 기준선이 `--no-save`로 axe-core를 실행해 `empty-table-header`를 점검하고 `cancelOrder`의 상태 미검사를 짚은 반면, 본 스킬 세션은 768px 폭 넘침과 Esc 직후 재오픈 경합을 추가로 잡아냈습니다. 소요 비용은 기준선 대비 시간 11%(42.6초), 토큰 9%가 더 들었는데 SKILL.md와 `run.js` 및 `helpers.js` 열람 비용과 첫 `.js` 실행 오류 1회가 주원인입니다. 각 1회 측정치이지만 모델이 이미 Playwright 코드 작성에 능숙해 스킬 문서 자체가 탐지 능력을 높이지는 않은 것으로 추정되며, 실질적인 기여는 대상 프로젝트에 Playwright를 설치하지 않고도 독립적으로 검증 스크립트를 돌릴 수 있게 해 준 환경 격리에 있었습니다.

## playwright-cli 및 webapp-testing과의 설계 차이

Microsoft의 `playwright-cli`(`@playwright/cli`)와 역할을 구분하기 위해 두 저장소의 공식 문서를 대조했습니다.

|  | playwright-skill | 문서 기준 playwright-cli |
| --- | --- | --- |
| 에이전트 작동 방식 | Playwright 스크립트 한 장을 작성해 `run.js`로 일괄 실행 | 스냅샷 요소 참조를 보고 `playwright-cli open`, `click e15` 등 개별 명령 전송 |
| 브라우저 프로세스 수명 | 스크립트 실행마다 기동 후 종료 | 호출 간 세션 유지, headless 기준 유휴 1시간 후 종료 |
| 창 | 가시 창 모드 기본 | headless 기본, `--headed` 지정 시에만 창 표시 |
| 산출물 | OS 공용 임시 폴더 | 작업 디렉터리 내 `.playwright-cli/` |
| 설치 | 스킬 복사 후 스킬 폴더 내부에서 `npm run setup` 실행 | `npm install -g @playwright/cli@latest` + `playwright-cli install --skills` |
| 남는 것 | `PW_SCRIPT_DIR`에 남는 재실행 가능 스크립트 | 실행 명령 로그와 접근성 스냅샷 파일 |

playwright-skill 공식 README 역시 가벼운 대화형 탐색에는 playwright-cli를, 접근성 트리 기반 도구 제어에는 playwright-mcp를, 재사용 가능한 자동화 코드 자체가 필요할 때는 본 스킬을 쓰도록 권장하고 있습니다.

앞서 살펴본 Anthropic의 [webapp-testing](2026-12-04-anthropic-skills.html) 역시 에이전트가 직접 Playwright 코드를 작성해 돌리는 동일 계열이지만 Python 대 Node라는 언어 차이와 서버 관리 방식이 다릅니다. webapp-testing이 `with_server.py`로 개발 서버 기동과 종료까지 감싸는 반면 playwright-skill은 이미 떠 있는 로컬 포트를 탐색하며 스킬 폴더 자체 의존성과 가시 창 기본값을 택하고 있습니다.

## 장단점 정리

### 장점

- 실행기 구조가 단순하고 명확합니다. 단일 실행이 0.4초 이내로 끝나고 예외 발생 시 종료 코드 1을 반환하며 `-e` 인라인 실행도 잔류 브라우저 없이 깔끔히 종료되고 내장 테스트 12개를 모두 통과했습니다.
- 대상 앱의 `package.json`과 의존성을 전혀 건드리지 않습니다. 스킬 폴더 내장 패키지만으로 15회 검증을 마쳐 사전에 프로젝트 의존성을 수정해야 했던 기준선보다 도입이 간편합니다.
- 215줄 분량의 간결한 SKILL.md가 권장 로케이터 패턴을 잘 안내해 실제 생성된 스크립트에서도 `getByRole` 46회, `getByLabel` 18회 등 접근성 기반 선택자가 주로 쓰였으며 17회 사용된 `waitForTimeout` 역시 대부분 Esc 직후 경합 재현을 위한 의도적 지연이었습니다.
- 검증 과정이 `qa-work/` 아래 8개 스크립트 파일로 남아 버그 수정 후 동일 명령으로 즉시 재검증할 수 있습니다.

### 한계와 주의점

- 기본 모드가 가시 창이며 `PW_HEADLESS=true` 환경변수가 헬퍼 함수에만 적용되므로 창 생성을 확실히 막으려면 프롬프트나 프로젝트 지침에 직접 명시해야 합니다.
- 기본 산출물 경로가 OS 임시 폴더라 프로젝트 외부에 파일이 쌓이고, 반대로 프로젝트 내부에 저장하면 ESM 설정인 `"type": "module"` 환경에서 CommonJS 예제가 충돌해 `.cjs` 확장자를 써야 합니다.
- `detectDevServers()`가 고정 포트 10개만 확인해 비표준 포트를 놓치며 기본 컨텍스트가 `en-US`와 뉴욕 시간대여서 한국어 및 한국 시간 검증에는 추가 옵션 지정이 필요합니다.
- 스킬이 고정한 Playwright 1.62.1과 chromium v1234 조합 때문에 시스템에 다른 버전 브라우저가 이미 있어도 약 550MB를 별도로 내려받습니다.
- 이번 실험대 기준 결함 탐지 수준은 무스킬 기준선과 동일했고 문서 열람만큼 시간과 토큰이 소폭 더 들었습니다.

> **주의: 가시 창 기본값과 광범위한 `allowed-tools` 사전 허용 주의**
>
> SKILL.md 본문과 예제 코드가 모두 `headless: false` 가시 창 실행을 기본으로 두고 있으며 `PW_HEADLESS=true`만으로는 직접 호출한 `chromium.launch`를 제어하지 못하므로 CI나 원격 환경에서는 지침에 headless 강제를 적어야 합니다. 아울러 프런트매터의 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write` 설정은 스킬 활성 중 모든 `node` 및 `npm` 실행을 사용자 확인 없이 통과시키므로 통제가 필요하면 설치 직후 해당 줄을 삭제하거나 범위를 좁혀야 합니다. 기본 저장 위치가 OS 임시 폴더이고 브라우저 550MB가 공용 캐시에 남는 점도 함께 유의해야 합니다.

## 활용 시나리오

### 화면 QA 진단과 재실행 스크립트 동시 확보: 직접 확인

단일 요청으로 다섯 가지 결함의 원인 줄 번호를 찾으면서 `qa-work/` 폴더에 재현 스크립트 8개를 확보했습니다. 패치 후 동일 스크립트를 다시 돌려 수정 여부를 즉시 확인할 수 있으며 프로젝트 지침에 headless 모드와 `./qa-work` 경로의 `.cjs` 저장 규칙을 미리 적어 두면 시행착오 없이 동작합니다.

### as-is/to-be 화면을 동일 시나리오로 대조: 아이디어

레거시 현대화 작업에서 구버전과 신버전 두 URL에 동일한 조작을 수행해 행 개수, 금액 합계, 모달 문구를 나란히 비교하는 스크립트를 작성하게 하면 대화형 도구보다 반복 검증이 간편하며 직접 실행하지는 않았습니다.

### PR 등록 전 다중 뷰포트 가로 넘침 수치 계측: 아이디어

이번 세션이 작성한 `qa-responsive.cjs`처럼 390, 768, 1440px 폭에서 `scrollWidth`와 표 및 버튼 좌표를 측정하고 캡처하는 스크립트를 프로젝트에 두고 UI 변경 때마다 실행해 모바일 레이아웃 밀림을 사전에 차단할 수 있습니다.

## 결론

playwright-skill은 에이전트가 작성한 Playwright 스크립트를 소형 실행기로 안정적으로 구동하는 데 집중한 도구입니다. 주입된 결함 다섯 개를 모두 원인 줄까지 찾아냈으나 동일 모델의 무스킬 기준선도 같은 결과를 낸 만큼, 핵심 가치는 모델의 QA 실력 향상보다 앱 의존성을 오염시키지 않는 격리 실행과 재사용 가능한 스크립트 산출에 있습니다. 단계별 대화형 탐색이 목적이라면 같은 묶음의 playwright-cli가 더 적합합니다.

실무에 적용할 때는 프로젝트 로컬 범위로 설치해 초기 setup을 마친 뒤 프로젝트 지침에 headless 모드와 산출물 저장 폴더를 명시하고 필요에 따라 SKILL.md의 `allowed-tools` 권한 범위를 조정하기를 권합니다.

```
npx skills add lackeyjb/playwright-skill --skill playwright-skill --yes   # 프로젝트 범위
cd .claude/skills/playwright-skill && npm run setup                       # Playwright + Chromium(~550MB, ~/Library/Caches/ms-playwright)
# 프로젝트 지침(CLAUDE.md 등)에: "브라우저는 headless로, 스크립트와 스크린샷은 ./qa-work 에"
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1, 스킬 고정 버전 Playwright 1.62.1, Vite 8.3.8 |
| 설치 및 초기 실행 시간 | skills CLI 복사 1.87초, 브라우저 첫 다운로드를 포함한 `npm run setup` 31.1초, 첫 스크립트 실행 0.37초 |
| 라이선스 및 스타 | MIT, 2026-12-04 기준 스타 3,339개 및 포크 263개 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/playwright-skill` (280K) |
| 작업 폴더 외부 잔류 파일 | 하위 세션의 실제 HOME 실행을 위해 `npx playwright install chromium`으로 설치한 `~/Library/Caches/ms-playwright/chromium-1234` 356M, `chromium_headless_shell-1234` 196M, 해당 경로의 `.links/` 참조 1건만 남았으며 npm과 npx 캐시는 모두 가짜 HOME 내부에 격리 |

```
W=~/Desktop/Dev/OSS/work/playwright-skill
git clone --depth 1 https://github.com/lackeyjb/playwright-skill repos/playwright-skill      # dd47a6a
cp -R work/_skills-bench/qa-bench/app $W/arms/qa1 && (cd $W/arms/qa1 && npx vite build)
cd $W/arms/qa1 && env -i … HOME=$W/home DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add lackeyjb/playwright-skill --agent claude-code --skill 'playwright-skill' -y   # 1.87s
cd .claude/skills/playwright-skill && env -i … HOME=$W/home npm run setup            # 31.1s, 가짜 HOME 캐시에 552M
npx playwright install --dry-run chromium                                              # 실제 HOME 위치 확인
npx playwright install chromium                                                        # 실제 캐시, 19.9s (하위 세션용)
cd $W/arms/qa1 && npx vite --port 5241 --host 127.0.0.1 &                              # QA 앱
node -e "require('$SKILL_DIR/lib/helpers').detectDevServers()…"                         # [] / [5241]로 찾음
TMPDIR=$W/tmp node $SKILL_DIR/run.js minimal-headless.js | helpers-headless.js | -e …   # 0.37s, 0.39s, exit 1 전달
node --test tests/*.test.js && node skills/playwright-skill/run.js tests/smoke.js       # 12/12, smoke exit 0
Agent(general-purpose, 같은 모델) ← 세션 규칙 + 스킬 목록 + 공통 요청 문장           # 429.2s, 도구 30회, 112,572 토큰
node $SKILL_DIR/run.js $W/scripts/verify-extra.cjs                                      # 모달 폭·Esc 경합 재확인
kill ; lsof -nP -iTCP:5241                                                    # 정리

기록: work/playwright-skill/logs/
  00-repo-facts  02-skills-add  03-npm-run-setup  04-setup-sizes  05-real-cache-install
  11-runjs-tries  12-repo-tests  20-session-prompt  23-qa-reply  24-qa-transcript.jsonl
  25-qa-tool-calls  26-verify-extra  31-qa-cost-compare  32-qa-grading
```
