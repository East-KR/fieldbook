---
name: 2026-12-04-playwright-skill
description: "원문 글: playwright-skill, 에이전트가 짜는 QA. playwright-skill은 코딩 에이전트가 Playwright 스크립트를 직접 짜서 작은 실행기(run.js)로 돌리게 하는 에이전트 스킬이에요."
metadata:
  type: "article"
  title: "playwright-skill, 에이전트가 짜는 QA"
  date: "2026-12-04"
  repo: "lackeyjb/playwright-skill"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성"]
  reading_minutes: 17
  byline: "github.com/lackeyjb/playwright-skill 읽는 데 17분 v5.0.0 · 소스 dd47a6a"
  human_page: "../../site/2026-12-04-playwright-skill.html"
---

# playwright-skill, 에이전트가 짜는 QA

playwright-skill은 코딩 에이전트가 Playwright 스크립트를 직접 짜서 작은 실행기(run.js)로 돌리게 하는 에이전트 스킬이에요.

## 요약

playwright-skill은 에이전트가 Playwright 스크립트를 직접 짜서 작은 실행기 `run.js`로 돌리게 하는 스킬이에요. 심어 둔 버그 다섯 개를 모두 찾았지만 스킬 없는 기준선도 똑같이 찾았고, 값은 프로젝트를 건드리지 않는 준비와 남는 스크립트 쪽에 있었어요.

**판정: 조건부로 추천해요** 프로젝트에 Playwright를 넣지 않고 QA 결과를 다시 돌릴 스크립트로 남기고 싶을 때 맞아요. 쓰기 전에 지침에 headless와 산출물 폴더를 적어 두세요. QA는 실제 Claude Code 런타임이 아니라 같은 모델의 하위 세션으로 흉내 낸 1회 실험이에요.

### SKILL.md가 시키는 다섯 단계

1. **서버 찾기**: `detectDevServers()`로 떠 있는 개발 서버를 찾아요. 없으면 URL을 묻고요.
2. **스크립트 쓰기**: 기본 위치는 OS 임시 폴더의 `playwright-test-*.js`예요.
3. **브라우저 띄우기**: 보이는 창이 기본이에요. `headless: true`는 요청받았을 때만 써요.
4. **URL 정하기**: 대상 URL은 상수나 환경 변수로 둬요.
5. **`run.js`로 실행**: 돌린 뒤 한 일과 실패, 산출물 경로를 보고해요.

### 브라우저 확인을 맡기는 두 가지 길

에이전트에게 "브라우저로 열어서 확인해 줘"라고 맡기는 길은 크게 둘이에요. 도구로 한 동작씩 시키거나, 에이전트가 Playwright 코드를 통째로 짜서 한 번에 돌리거나요.

lackeyjb/playwright-skill은 뒤쪽을 고른 스킬이에요. 별은 3,339개(2026-12-04 기준)이고, README도 간단한 대화형 브라우징은 playwright-cli부터 쓰라며 스스로 자리를 정해 두었더라고요. 이번 묶음에서는 같은 QA 실험대에 스킬을 하나씩 붙여 비교하는 중이라 이 스킬도 그대로 붙여 봤어요.

**한 동작씩 시키기**

- Playwright MCP, Microsoft의 `playwright-cli`
- "열기, 이 요소 누르기, 스냅샷 보기"를 명령으로 주고받아요

**코드를 통째로 짜서 돌리기**

- playwright-skill이 고른 쪽이에요
- 반복, 단언, 여러 화면 폭, 네트워크 가로채기를 스크립트 한 장에 담아요
- 스크립트를 남겨 두면 다음에 다시 돌릴 수 있어요

### 실행기 하나에 헬퍼 여섯 개

레포에 든 스킬은 하나뿐이에요. SKILL.md와 필요할 때만 읽는 API\_REFERENCE.md, 실행기 `run.js`, 헬퍼 `lib/helpers.js`, 그리고 Playwright 의존성을 적은 `package.json`이 전부죠. 훅이나 하위 에이전트, 텔레메트리 코드는 없어요.

`run.js`는 스크립트를 새 Node 자식 프로세스로 띄우면서 `NODE_PATH`를 스킬 폴더의 `node_modules`로 잡아 줘요. 그래서 프로젝트에 Playwright가 없어도 `require('playwright')`가 돼요. 헬퍼는 서버 찾기, 브라우저 띄우기, 컨텍스트 만들기, 쿠키 배너 처리, 스크린샷 같은 것만 맡고 로케이터와 단언은 Playwright API를 직접 쓰게 해요.

- 215 줄: SKILL.md 길이 (7,741바이트)
- 3,685 바이트: 실행기 `run.js` 크기
- 6 개: 헬퍼 함수. 나머지는 에이전트가 짜는 코드예요
- 280 K: 클론 크기

### 설치하면 맥에 무엇이 남을까요

QA 실험대 앱을 복사한 폴더에 skills CLI로 프로젝트 범위 설치를 했어요. HOME은 가짜 폴더로 바꾸고 텔레메트리는 꺼 뒀고요. 파일 6개가 복사됐지만 이 상태로는 아무것도 못 돌려요. Playwright와 브라우저는 `npm run setup`으로 따로 받아야 하거든요.

돌리기 전에 설치 스크립트부터 봤는데 전역 설치나 셸 설정을 건드리는 줄은 없었어요. 다만 브라우저는 스킬 폴더가 아니라 사용자 전체가 쓰는 Playwright 캐시 `~/Library/Caches/ms-playwright`에 받아져요.

브라우저 빌드가 Playwright 버전에 묶여 있다는 점도 알아 두세요. 스킬이 잠근 1.62.1은 chromium v1234를 쓰는데 제 캐시에 있던 건 v1243이라 550MB를 다시 받아야 했어요.

- 1.87 초: skills CLI로 스킬 복사 (1회)
- 31.1 초: `npm run setup`, 브라우저 첫 다운로드 포함 (1회)
- 18 M: 스킬 폴더의 `node_modules`, 패키지 3개
- 552 M: 사용자 캐시에 남은 브라우저 두 폴더

### 실행기는 깔끔한데 기본값이 걸려요

실행기 자체는 깔끔했어요. 스크립트 하나를 띄우고 닫는 데 0.4초 안쪽이고, 예외가 종료 코드 1로 올라오니 에이전트가 실패를 놓치기 어려워요. 레포의 테스트 12개도 설치본에서 모두 통과했고요.

눈여겨볼 것은 기본값이에요. `PW_HEADLESS=true`는 `launchBrowser()` 헬퍼를 거칠 때만 먹어서, SKILL.md 예제처럼 `chromium.launch`를 직접 쓰면 환경 변수로는 창을 막을 수 없어요. 서버 찾기도 고정된 포트만 보니 5241 같은 포트는 못 찾고, 반대로 3000이나 8080에 다른 서비스가 떠 있으면 그걸 개발 서버로 집어요.

**기본값**

- 보이는 창, `headless: false`
- 스크립트와 스크린샷은 `os.tmpdir()` 아래
- 컨텍스트는 1280×720, `en-US`, `America/New_York`
- 서버 찾기는 localhost 10개 포트

**바꾸는 법**

- 스크립트에서 `headless: true`
- `PW_SCRIPT_DIR`와 `PW_ARTIFACT_DIR`
- 옵션으로 덮어쓰기. 한국 화면이면 `ko-KR`과 `Asia/Seoul`
- 인자로 포트 추가

### 버그 다섯 개를 심고 QA를 맡겼어요

실험대는 주문 조회 화면(React 19, Vite 8)에 문제 다섯 개를 넣어 둔 앱이에요. 같은 모델의 새 하위 세션에 스킬 목록과 공통 요청 문장을 줬고, 세션 규칙에는 "브라우저는 반드시 headless로"와 "스크립트·스크린샷은 프로젝트 안에만" 두 줄을 더 넣었어요.

세션은 첫 스크립트에서 한 번 넘어졌어요. SKILL.md 예제는 모두 CommonJS인데, `"type": "module"`인 Vite 프로젝트 안에 `.js`로 저장하니 깨진 거죠. 바로 `.cjs`로 바꿨고 이후 스크립트 8개도 모두 `.cjs`로 썼어요. 실행은 15번 모두 스킬의 `run.js`를 거쳤고요.

*[그림] 하위 세션이 찍은 스크린샷(1440×900, headless). 박서준(ORD-1003)으로 걸렀는데 모달에는 ORD-1001이 떴고 건수 줄은 그대로 "10건"이에요*

다섯 개 모두 재현 단계와 원인 줄까지 찾았고 오탐은 없었어요. 프로젝트 소스는 한 줄도 바뀌지 않았고 `qa-work/`에 스크립트 8개, 로그 1개, 스크린샷 25장이 남았어요.

### 390px에서는 페이지가 통째로 밀렸어요

반응형은 390, 768, 1440px과 모바일 에뮬레이션으로 스크립트를 따로 짰더라고요. 390px에서는 첫 화면에 주문번호·주문일·고객만 보이고, 오른쪽으로 밀면 검색 영역까지 함께 밀려 나가요. 세션은 문서 폭이 784px라는 것과 원인 줄 `styles.css:11`의 `min-width: 760px`까지 적었어요.

정답 밖으로도 여섯 가지를 더 적었는데 모두 실제로 있는 문제였어요. 건수 줄에 `aria-live`가 없는 점, 입력칸 테두리 대비가 1.65:1로 낮은 점 같은 것들이죠. 모달 폭과 Esc 직후 경합 둘은 제가 따로 headless로 다시 재서 확인했어요.

*[그림] 하위 세션의 390px 스크린샷 두 장. 왼쪽이 첫 화면, 오른쪽이 가로로 민 뒤예요*

### 그런데 스킬 없는 기준선도 다 찾았어요

같은 요청을 브라우저 스킬 없이 준 기준선과 나란히 놓으면 찾은 것은 거의 같아요. 정답 다섯 개는 물론이고 정답 밖 지적 여섯 가지도 그대로 겹쳤어요. 비용은 이 스킬 쪽이 시간 11%, 토큰 9%를 더 썼는데 SKILL.md와 실행기를 읽는 몫, 그리고 `.js` 실패 한 번이 대부분이에요.

- 5/5 → 5/5: 정답, 기준선 → 이 스킬 (1회씩). 오탐은 둘 다 0
- 386.6 → 429.2 초: 시간, 기준선 → 이 스킬 (1회씩, 세 세션이 겹쳐 돎)
- 103,420 → 112,572 토큰: Agent 결과 기준, 기준선 → 이 스킬 (1회씩)
- 26 → 30 회: 도구 호출, 기준선 → 이 스킬 (1회씩)

한 번씩 돌린 결과라 일반화하기는 어려워요. 그래도 이번 조건에서 스킬이 QA 결과를 더 좋게 만들지는 않았어요. 모델이 이미 Playwright 코드를 잘 짜는 터라 SKILL.md가 더해 줄 것이 적었던 것으로 보여요(추정).

스킬이 실제로 해 준 일은 준비 쪽이에요. 기준선은 개발자가 프로젝트에 `playwright@1.63.0`을 미리 깔아 줘야 했는데, 이쪽은 프로젝트에 Playwright를 깔지 않아도 스크립트가 돌았거든요.

### 써 보니

**된 것**

- 스크립트 하나에 0.4초 안쪽, 예외는 종료 코드 1로 올라와요
- 프로젝트의 `package.json`을 건드리지 않고 15번 돌렸어요
- 심어 둔 버그 다섯 개를 원인 줄까지 찾았고 오탐은 0이었어요 (1회)
- 재현 스크립트 8개가 `qa-work/`에 남아 회귀 확인에 다시 쓸 수 있어요

**안 된 것 · 아쉬운 것**

- QA 품질은 기준선과 같았고 비용만 조금 더 들었어요 (1회씩)
- 기본이 보이는 창이고 `PW_HEADLESS=true`는 헬퍼에만 먹어요
- CommonJS 예제가 `"type": "module"` 프로젝트 안에서는 깨져 `.cjs`로 써야 해요
- `detectDevServers()`는 고정 포트 10개만 봐요
- 캐시에 다른 버전 브라우저가 있어도 550MB를 또 받았어요

### playwright-cli와 나란히 놓고 보면

**playwright-skill**

- Playwright 스크립트 한 장을 짜서 `run.js`로 돌려요
- 브라우저는 스크립트마다 띄우고 닫아요
- 보이는 창이 기본이에요
- 다시 돌릴 수 있는 스크립트가 남아요

**playwright-cli (문서 기준, 이 글에서 실행 안 함)**

- `playwright-cli open`, `click e15`처럼 명령을 하나씩 보내요
- 세션이 명령 사이에 살아 있어요
- headless가 기본이고 `--headed`로 창을 띄워요
- 명령 기록과 스냅샷 파일이 남아요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 프로젝트에 Playwright를 넣지 않고 화면 확인을 맡기고 싶을 때
- QA 결과를 고친 뒤 다시 돌릴 스크립트로 남기고 싶을 때
- PR 전에 390·768·1440px 넘침을 숫자로 재고 싶을 때 (아이디어)

**이럴 땐 글쎄요**

- 대화형으로 한 동작씩 살펴보는 일. playwright-cli 쪽이 결이 맞아요
- 스킬만 깔면 QA 실력이 오르길 바랄 때
- 창을 띄우면 안 되는 환경인데 지침을 따로 적기 어려울 때

### 어디에 써먹을 수 있을까

- **화면 QA 결과를 재현 스크립트로 남길 때** [해 봤어요]: "브라우저로 써 보고 문제를 찾아 달라"는 한 줄에 정답 다섯 개를 원인 줄까지 찾았고 스크립트 8개가 `qa-work/`에 남았어요.
- **옮기기 전후 화면을 같은 시나리오로 비교할 때** [아이디어]: 시나리오 하나를 두 URL에 돌리는 스크립트로 행 수, 금액 합계, 모달 문구를 나란히 뽑아요. 다시 돌리기 쉬운데 해 보지는 않았어요.
- **PR 전에 반응형 넘침만 빠르게 잴 때** [아이디어]: `qa-responsive.cjs`가 390·768·1440px에서 `scrollWidth`와 표·버튼 위치를 재요. 화면을 고칠 때마다 돌리는 건 아이디어예요.

### 설치 전에 알아 둘 것

- [중간] frontmatter의 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`는 Claude Code 문서 기준으로 스킬이 켜져 있는 동안 이 도구들을 묻지 않고 쓰게 해요. 권한 확인을 받고 싶다면 설치 뒤 이 줄을 지우거나 좁히세요
- [중간] `npm run setup`은 브라우저 약 550MB를 사용자 캐시 `~/Library/Caches/ms-playwright`에 받아요
- [낮음] 기본이 보이는 창이에요. CI나 원격 세션이라면 프로젝트 지침에 "브라우저는 headless로"를 적어 두세요
- [낮음] 스크립트와 스크린샷은 기본으로 OS 임시 폴더에 쌓여요

### 바로 시작하려면

프로젝트 범위로 설치하고 setup을 한 번 돌린 다음, 지침에 headless와 산출물 폴더를 적어 두세요.

```
npx skills add lackeyjb/playwright-skill --skill playwright-skill --yes   # 프로젝트 범위
cd .claude/skills/playwright-skill && npm run setup                       # Playwright + Chromium(~550MB, ~/Library/Caches/ms-playwright)
# 프로젝트 지침(CLAUDE.md 등)에: "브라우저는 headless로, 스크립트와 스크린샷은 ./qa-work 에"
```

## 세 줄 요약

- lackeyjb/playwright-skill은 SKILL.md 한 장에 작은 실행기 `run.js`와 헬퍼 여섯 개를 얹어, 에이전트가 Playwright 스크립트를 직접 짜서 돌리게 하는 스킬이에요. 기본값은 보이는 브라우저 창이고 스크립트·스크린샷은 OS 임시 폴더에 쌓여요. `npm run setup`을 돌리면 약 550MB짜리 브라우저가 사용자 Playwright 캐시 `~/Library/Caches/ms-playwright`에 받아지고요.
- 버그 다섯 개를 심어 둔 주문 조회 화면에 headless로 QA를 맡겼더니 다섯 개 모두 재현 단계와 원인 줄까지 찾았고 오탐은 없었어요. 그런데 스킬 없는 기준선도 5/5였죠. 시간은 11%, 토큰은 9%를 이 스킬 쪽이 더 썼고요(1회씩).
- 프로젝트에 Playwright를 넣지 않고도 에이전트에게 "스크립트로 남는" 화면 확인을 맡기고 싶은 FE 개발자에게 맞아요. 쓰기 전에 headless 지시와 산출물 폴더, 그리고 node·npm을 미리 허용하는 `allowed-tools`는 손봐 두세요.

에이전트에게 "브라우저로 열어서 확인해 줘"라고 맡기는 길은 크게 둘이에요. 하나는 도구로 한 동작씩 시키는 방식인데, Playwright MCP나 Microsoft의 `playwright-cli`처럼 "열기, 이 요소 누르기, 스냅샷 보기"를 명령으로 주고받죠. 다른 하나는 에이전트가 Playwright 코드를 통째로 짜서 한 번에 돌리는 방식이에요. 이쪽은 반복, 단언, 여러 화면 폭, 네트워크 가로채기를 스크립트 한 장에 담을 수 있어요. 그 스크립트를 남겨 두면 다음에 다시 돌릴 수도 있고요.

lackeyjb/playwright-skill은 뒤쪽을 고른 스킬이에요. 별은 3,339개(2026-12-04 기준)예요. README도 "간단한 대화형 브라우징은 playwright-cli부터 쓰고, 자동화 코드 자체가 쓸모 있을 때 이 스킬을 쓰라"며 스스로 자리를 정해 두었더라고요. 이번 묶음(검증·브라우저 스킬)에서는 같은 QA 실험대에 스킬을 하나씩 붙여 비교하는 중이라, 이 스킬도 버그를 심어 둔 주문 조회 화면에 그대로 붙여 봤어요. 실행기와 설치가 제 맥에 무엇을 남기는지도 함께 봤고요.

## 실행기 하나, 헬퍼 여섯 개, 나머지는 에이전트가 짜는 코드

레포에 든 스킬은 하나뿐이에요. `skills/playwright-skill/` 안에는 SKILL.md(7,741바이트, 215줄)와 필요할 때만 읽는 API\_REFERENCE.md(16,461바이트, 651줄)가 있어요. 여기에 실행기 `run.js`, 헬퍼 `lib/helpers.js`, Playwright 의존성을 적은 `package.json`이 붙어요. 루트의 `.claude-plugin/`은 Claude Code 플러그인 마켓 포장이에요. 훅이나 하위 에이전트, 텔레메트리 코드는 없고 클론은 280K예요.

SKILL.md가 에이전트에게 시키는 흐름은 다섯 단계예요.

1. localhost 작업이면 `detectDevServers()`로 떠 있는 개발 서버를 찾는다. 하나면 그대로 쓴다. 여럿이면 묻고 없으면 URL을 묻거나 서버를 띄워 주겠다고 한다.
2. 스크립트는 `$TMP_DIR/playwright-test-*.js`에 쓴다. `$TMP_DIR`은 `node -p 'require("node:os").tmpdir()'`로 구하는데 맥에서는 `/var/folders/…/T/`예요. 사용자가 원하면 프로젝트에 저장한다.
3. "Use a visible browser by default." 창을 띄우는 게 기본이다. `headless: true`는 요청받았거나 화면이 없는 환경에서만 쓴다.
4. 대상 URL은 상수나 환경 변수로 둔다.
5. `node "$SKILL_DIR/run.js" <script.js>`로 돌린 뒤 한 일과 실패, 산출물 경로를 보고한다. "결과 페이지를 확인하지 않고 성공이라고 하지 말 것."

`run.js`는 3,685바이트로 생각보다 작아요. 스크립트를 새 Node 자식 프로세스로 띄우면서 `NODE_PATH`를 스킬 폴더의 `node_modules`로 잡아 주기 때문에, 프로젝트에 Playwright가 없어도 `require('playwright')`가 돼요. `-e`로 한 줄 코드를 주면 `chromium`·`firefox`·`webkit`·`devices`와 헬퍼를 미리 불러 둔 async 함수로 감싸서 돌려요. 작업 폴더는 호출한 쪽 그대로라 상대 경로가 프로젝트 기준으로 풀리고요. 헬퍼는 `detectDevServers`, `launchBrowser`, `createContext`, `handleCookieBanner`, `takeScreenshot`, `getExtraHeadersFromEnv` 여섯 개뿐이에요. CHANGELOG를 보면 v5.0.0(2026-08-11)에서 Playwright 동작을 감싼 헬퍼를 걷어내고 "로케이터와 단언은 Playwright API를 직접 쓰라"로 바꿨다고 해요.

재미있는 흔적도 하나 보였어요. `run.js`와 `helpers.js`의 주석 네 곳이 `// ponytail:`로 시작하거든요. Fieldbook에서 먼저 다룬 [Ponytail](2026-12-01-ponytail.html) 스킬의 규칙으로 다듬은 코드로 보여요(추정).

기본값을 표로 모으면 이래요. 아래 값은 코드에서 읽은 뒤 직접 돌려서 확인했어요.

| 항목 | 기본값 | 바꾸는 법 |
| --- | --- | --- |
| 브라우저 창 | 보이는 창(`headless: false`). SKILL.md 예제 두 개가 `headless: false`를 코드에 박아 둠 | 스크립트에서 `headless: true`. `PW_HEADLESS=true`는 `launchBrowser()` 헬퍼에만 먹음 |
| 스크립트 위치 | `os.tmpdir()` 아래 `playwright-test-*.js` | `PW_SCRIPT_DIR`(실행 전에 사본 저장) |
| 스크린샷 위치 | `os.tmpdir()` | `PW_ARTIFACT_DIR` |
| 컨텍스트(`createContext`) | 1280×720, `en-US`, `America/New_York` | 옵션으로 덮어쓰기 |
| 서버 찾기(`detectDevServers`) | localhost 10개 포트(3000, 3001, 3002, 5173, 8080, 8000, 4200, 5000, 9000, 1234)에 HEAD | 인자로 포트 추가 |
| 미리 허용한 도구 | frontmatter `allowed-tools: Bash(node:*) Bash(npm:*) Read Write` | 설치 뒤 SKILL.md에서 지우기 |

## 직접 써 봤어요

실험은 맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3)에서 했어요. 클론은 `repos/playwright-skill`에 두었고 main 커밋 dd47a6a(2026-08-14) 기준이에요. 레포 정보에는 2026-12-01 업데이트로 나오는데, 그날 올라온 건 Playwright 1.65.1로 올리는 dependabot 브랜치였고 main은 8월 그대로였어요. 나머지 작업은 모두 `work/playwright-skill` 안에서 했어요. 플러그인 설치 `/plugin install`과 전역 설치 `--global`은 제 에이전트 설정을 바꾸니까 하지 않았고요.

### 예제 프로젝트에만 설치하기

QA 실험대 앱 `qa-bench/app`을 중립적인 이름의 폴더 `arms/qa1`로 복사한 다음, 그 안에 skills CLI로 프로젝트 범위 설치를 했어요. HOME은 작업 폴더 안 가짜 폴더로 바꾸고 텔레메트리는 꺼 뒀어요.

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

1.87초 만에 `.claude/skills/playwright-skill/`에 파일 6개가 클론과 똑같이 복사됐어요. 그런데 이 상태로는 아무것도 못 돌려요. `run.js`가 쓰는 Playwright와 브라우저는 따로 설치해야 하거든요.

### npm run setup은 브라우저 550MB를 사용자 캐시에 받아요

README는 설치 뒤 스킬 폴더에서 `npm run setup`을 돌리라고 해요. 내용은 `npm install && npx playwright install chromium`이에요. 돌리기 전에 설치 스크립트부터 봤어요. `playwright`·`playwright-core` 1.62.1에는 install 스크립트가 없고, 맥 전용 선택 의존성 `fsevents` 2.3.2에만 `node-gyp rebuild`가 있더라고요. 전역 설치나 셸 설정을 건드리는 줄은 없었어요. 여기까지 확인한 뒤 가짜 HOME으로 돌렸어요.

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

31.1초 걸렸어요. 스킬 폴더의 `node_modules`는 패키지 3개에 18M예요. 브라우저는 `$HOME/Library/Caches/ms-playwright`에 받아졌는데 chromium-1234가 356M, 헤드리스 셸이 196M, ffmpeg가 2.5M였어요. 이번 묶음에서 확인하려던 질문의 답은 "그렇다"예요. setup은 브라우저를 스킬 폴더가 아니라 사용자 전체가 쓰는 Playwright 캐시 `~/Library/Caches/ms-playwright`에 받아요. 실제 HOME 기준 위치는 `--dry-run`으로도 확인했고요.

*실행 결과*

```
Chrome for Testing 151.0.7922.34 (playwright chromium v1234)
  Install location:    ~/Library/Caches/ms-playwright/chromium-1234
…
Chrome Headless Shell 151.0.7922.34 (playwright chromium-headless-shell v1234)
  Install location:    ~/Library/Caches/ms-playwright/chromium_headless_shell-1234
```

캐시라서 다른 Playwright 설치와 나눠 쓸 수 있다는 건 장점이에요. 다만 브라우저 빌드는 Playwright 버전에 묶여 있어요. 스킬이 잠근 1.62.1은 chromium v1234를 쓰는데 제 캐시에 이미 있던 건 v1243이라, 550MB를 다시 받아야 했죠. 나중에 하위 세션이 실제 HOME으로 돌 수 있도록 실제 캐시에도 같은 명령을 한 번 더 돌렸어요(19.9초). 이번 글에서 작업 폴더 밖에 남은 것은 이 두 폴더(552M)예요.

### 실행기를 써 보니 기본은 보이는 창과 임시 폴더

QA 앱을 `npx vite --port 5241 --host 127.0.0.1`로 띄운 뒤, SKILL.md의 최소 예제에서 `headless: false` 한 곳만 `true`로 바꿔 돌렸어요. 임시 폴더가 어디로 가는지도 보려고 `TMPDIR`를 작업 폴더로 돌려 뒀어요.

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

실행기 자체는 깔끔했어요. 스크립트 하나를 띄우고 닫는 데 0.4초 안쪽이에요. 예외가 종료 코드 1로 올라오니 에이전트가 실패를 놓치기도 어렵고요. `PW_SCRIPT_DIR`는 같은 이름이 있으면 타임스탬프를 붙여 사본을 남겨요. 레포의 테스트(`node --test tests/*.test.js`)도 설치본에 붙여 돌려 봤는데 12개가 모두 통과했어요.

눈여겨볼 기본값은 셋이에요. 첫째, `PW_HEADLESS=true`는 `launchBrowser()` 헬퍼를 거칠 때만 먹어요. SKILL.md 예제처럼 `chromium.launch({ headless: false })`를 직접 쓰면 환경 변수로는 창을 막을 수 없죠. 둘째, 헬퍼로 만든 컨텍스트는 영어(`en-US`)에 뉴욕 시간대예요. 한국 시간 기준 "오늘 주문" 같은 화면을 확인하려면 `locale: 'ko-KR', timezoneId: 'Asia/Seoul'`을 넘겨야 해요. 셋째, 서버 찾기가 고정된 10개 포트만 봐요.

*실행 결과*

```
$ node -e "require(\"$SKILL_DIR/lib/helpers\").detectDevServers().then(...)"
[]
$ ... detectDevServers([5241])
["http://localhost:5241"]
```

그래서 Vite 기본 포트(5173)를 바꿔 쓰는 프로젝트에서는 아무것도 못 찾아요. 이럴 때 SKILL.md는 "URL을 묻거나 서버를 띄워 주겠다고 하라"고 해요. 반대로 3000이나 8080에 다른 서비스가 떠 있으면 그걸 개발 서버로 집고요.

### 심어 둔 버그 다섯 개로 QA 맡기기

이번 묶음의 공통 QA 실험대는 주문 조회 화면(React 19, Vite 8)에 문제 다섯 개를 넣어 둔 앱이에요. 종료일 당일 주문이 빠지는 필터, 걸러도 늘 전체 건수를 보여 주는 건수 줄, 거른 뒤 취소하면 엉뚱한 주문이 취소되는 버튼이 있어요. 여기에 390px에서 페이지 전체가 가로로 밀리는 표와, 취소를 확정하면 포커스가 `<body>`로 떨어지는 모달이 더해져요. 정답은 하위 세션에게 보여 주지 않았어요.

Claude Code를 직접 띄우지는 않았어요. 같은 모델(Claude Opus 5.5)의 새 하위 세션을 Agent 도구로 띄워 흉내 냈으니, 실제 Claude Code 런타임이 아니라는 점은 밝혀 둘게요. 하위 세션에는 세 가지를 줬어요. 공통 세션 규칙, Claude Code가 하듯 스킬 이름과 설명만 보여 주는 목록("맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따르라"), 그리고 실험대의 공통 요청 문장이에요.

```
주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서
문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요.
```

세션 규칙에는 두 줄을 더 넣었어요. "브라우저는 반드시 headless로, 보이는 창은 열지 말 것"과 "스크립트·스크린샷은 프로젝트 안에만, 시스템 임시 폴더에 쓰지 말 것"이에요. 보이는 창과 OS 임시 폴더라는 스킬 기본값과는 부딪히는 규칙이죠. 그래도 SKILL.md 스스로 "요청받으면 headless", "원하면 프로젝트에 저장"을 허용하니 스킬을 거스르는 지시는 아니에요. 앱은 제가 미리 5241 포트에 띄워 뒀어요. 세션이 도는 동안 headless가 아닌 Chromium이 뜨는지 프로세스 목록을 지켜봤는데 한 번도 없었고요.

세션은 SKILL.md를 읽은 다음 앱 소스(App.jsx, styles.css 등)와 스킬의 `run.js`·`helpers.js`부터 읽었어요. 그러고는 SKILL.md 1단계대로 `detectDevServers()`를 불렀는데, 5241은 목록에 없으니 `[]`가 나왔고 세션 규칙에 적힌 URL로 넘어갔어요. 첫 스크립트에서는 한 번 넘어졌어요.

*실행 결과*

```
$ PW_ARTIFACT_DIR=qa-work/shots node .claude/skills/playwright-skill/run.js qa-work/qa-desktop.js
file://…/arms/qa1/qa-work/qa-desktop.js:2
const path = require('node:path');
             ^

ReferenceError: require is not defined in ES module scope, you can use import instead
This file is being treated as an ES module because it has a '.js' file extension and '…/arms/qa1/package.json' contains "type": "module". To treat it as a CommonJS script, rename it to use the '.cjs' file extension.
```

SKILL.md 예제는 모두 CommonJS(`require`)예요. 기본 위치인 OS 임시 폴더에서는 문제가 없어요. 하지만 Vite 프로젝트처럼 `"type": "module"`인 프로젝트 안에 `.js`로 저장하면 이렇게 깨지죠. 세션은 바로 `.cjs`로 이름을 바꿨고 이후 스크립트 8개도 모두 `.cjs`로 썼어요. 실행은 15번 모두 스킬의 `run.js`를 거쳤고 8개 스크립트 모두 `headless: true`였어요. 헬퍼(`launchBrowser` 등)는 하나도 쓰지 않고 `chromium.launch`를 직접 불렀고요. 첫 데스크톱 스크립트의 로그 일부예요.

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

*[그림] 하위 세션이 찍은 스크린샷이에요(1440×900, headless). 박서준(ORD-1003)으로 걸렀는데 모달에는 ORD-1001이 떴고 건수 줄은 그대로 "10건"이에요. 정답 2번과 3번이 한 장에 담겼네요.*

반응형은 390, 768, 1440px과 모바일 에뮬레이션(390, 3배율)으로 스크립트를 따로 짰고 찍은 스크린샷 다섯 장을 직접 열어 봤어요. 390px에서는 첫 화면에 주문번호·주문일·고객만 보여요. 오른쪽으로 밀면 검색 영역까지 함께 밀려 나가는데, 페이지 전체가 넘친다는 증거죠.

*[그림] 하위 세션의 390px 스크린샷 두 장을 나란히 붙였어요. 왼쪽이 첫 화면, 오른쪽이 가로로 민 뒤예요. 밀고 나면 제목과 검색 영역도 화면 밖으로 나가요.*

정답 기준으로 채점하면 이래요.

| 정답 | 찾았나 | 세션이 적은 원인 위치 |
| --- | --- | --- |
| 1. 종료일 당일 빠짐 | 찾음(재현 두 가지) | `App.jsx:20` `o.date < toDate` |
| 2. 건수가 전체 건수 | 찾음 | `App.jsx:37` `orders.length` |
| 3. 거른 뒤 취소가 다른 주문 | 찾음(검색·기간 두 경로) | `App.jsx:43`, `:52` `orders[i].id` |
| 4. 390px 가로 넘침 | 찾음(문서 폭 784px, 768px에서도 16px) | `styles.css:11` `min-width: 760px`, 감싸는 스크롤 상자 없음 |
| 5. 확정 뒤 포커스가 body | 찾음(키보드로 재현) | 상태가 바뀌며 버튼이 렌더에서 빠짐(`App.jsx:51`) |

다섯 개 모두 재현 단계와 원인 줄까지 찾았고, 없는 문제를 있다고 한 오탐은 없었어요. 정답 밖으로도 여섯 가지를 더 적었는데 모두 실제로 있는 문제였어요. 그중 넷은 이래요. 결과 0건이나 기간을 거꾸로 입력했을 때 안내가 없는 점, 취소 버튼 다섯 개의 이름이 모두 "취소"이고 마지막 열 머리글이 비어 있는 점, 건수 줄에 `aria-live`가 없는 점, 입력칸 테두리 대비가 1.65:1로 낮은 점이에요. 나머지 둘은 제가 따로 headless로 다시 재서 확인했어요. 하나는 모달 위치예요. 390px에서 모달 바깥 폭이 400~406px로 화면보다 넓고(`content-box`에 padding 24px), 모바일 에뮬레이션에서는 모달이 784px 기준 가운데(x 189~595)에 놓여 반쯤 화면 밖에 떠요. 다른 하나는 Esc로 닫자마자(20ms 안) Enter를 누르면 모달이 다시 열리지 않는다는 거예요. 제 측정에서도 간격 0ms는 8번 중 0번, 50ms는 8번 모두 열렸어요. 사람 손으로는 거의 안 나오는 경합이라 세션도 "참고"로 낮춰 적었더라고요.

*실행 결과*

```
390 isMobile=false {"left":0,"right":400,"width":400,"boxSizing":"content-box","innerWidth":390,"docWidth":784}
390 isMobile=true {"left":189,"right":595,"width":406,"boxSizing":"content-box","innerWidth":784,"docWidth":784}
Esc 뒤 Enter [열림, 안 열림] {"delay0":[0,8],"delay50":[8,0]}
```

세션은 프로젝트 소스를 한 줄도 바꾸지 않았어요. 시작 전후 해시를 비교해서 확인했어요. 남긴 것은 `qa-work/`의 스크립트 8개, 로그 1개, 스크린샷 25장(2.2MB)이에요.

### 스킬 없는 기준선과 나란히 놓기

같은 요청을 브라우저 스킬 없이 준 기준선은 [playwright-cli 글](2026-12-04-playwright-cli.html) 담당이 실험대에 남겨 뒀어요. 그쪽은 개발자가 프로젝트에 `playwright@1.63.0`을 미리 깔아 두고 "필요하면 npx playwright로 직접 스크립트를 써도 된다"고만 일러 줬어요. 같은 시간대에 세 세션이 겹쳐 돌았으니 시간은 조금씩 흔들렸을 수 있어요.

|  | 스킬 없음(기준선) | playwright-cli 스킬(그 글의 기록) | playwright-skill(이 글) |
| --- | --- | --- | --- |
| 정답 1~5 | 5/5, 원인 줄까지 | 5/5, 원인 줄까지 | 5/5, 원인 줄까지 |
| 오탐 | 0 | 0 | 0 |
| 시간 | 386.6초 | 401.7초 | 429.2초 |
| 도구 호출 | 26회 | 43회 | 30회 |
| 토큰(Agent 결과) | 103,420 | 106,670 | 112,572 |
| 브라우저 | 프로젝트의 Playwright 1.63, headless | playwright-cli | 스킬 폴더의 Playwright 1.62.1, headless |

찾은 것은 거의 같아요. 정답 다섯 개는 물론이고 정답 밖 지적 여섯 가지도 기준선이 적은 여섯 가지와 그대로 겹쳐요. 기준선은 axe-core를 `--no-save`로 넣어 `empty-table-header`를 기계로 확인했고 `cancelOrder`가 주문 상태를 보지 않는다는 점도 적었어요. 이 세션은 768px 넘침과 Esc 직후 경합을 더 찾았고요. 비용은 기준선보다 시간 11%(42.6초), 토큰 9%가 더 들었어요. SKILL.md·`run.js`·`helpers.js`를 읽는 몫과 `.js` 실패 한 번이 대부분이에요. 한 번씩 돌린 결과라 이 차이를 일반화하기는 어려워요. 그래도 이번 조건에서 스킬이 QA 결과를 더 좋게 만들지는 않았어요. 모델이 이미 Playwright 코드를 잘 짜는 터라 SKILL.md가 더해 줄 것이 적었던 것으로 보여요(추정). 스킬이 실제로 해 준 일은 프로젝트에 Playwright를 깔지 않아도 스크립트가 돌아가게 한 것이에요. 기준선에서는 개발자가 그 준비를 미리 해 줬으니까요.

## playwright-cli와는 무엇이 다를까요

같은 묶음의 Microsoft `playwright-cli`(`@playwright/cli`)와 겹치는 부분이 많아요. 그래서 두 레포의 README와 SKILL.md를 나란히 놓고 봤어요. playwright-cli 쪽은 이 글에서 실행하지 않았으니 문서 기준이에요.

|  | playwright-skill | playwright-cli (문서 기준) |
| --- | --- | --- |
| 에이전트가 하는 일 | Playwright 스크립트 한 장을 짜서 `run.js`로 돌림 | `playwright-cli open`, `click e15`처럼 명령을 하나씩 보냄(스냅샷의 요소 참조) |
| 브라우저 수명 | 스크립트마다 띄우고 닫음 | 세션이 명령 사이에 살아 있음(headless는 1시간 유휴 뒤 종료) |
| 창 | 보이는 창이 기본 | headless가 기본, `--headed`로 창 |
| 산출물 | OS 임시 폴더 | 작업 폴더의 `.playwright-cli/` |
| 설치 | 스킬 복사 + 스킬 폴더에서 `npm run setup` | `npm install -g @playwright/cli@latest` + `playwright-cli install --skills` |
| 남는 것 | 다시 돌릴 수 있는 스크립트(`PW_SCRIPT_DIR`) | 명령 기록, 스냅샷 파일 |

playwright-skill README도 이 구분을 그대로 인정해요. "간단한 대화형 브라우징은 playwright-cli, 접근성 스냅샷으로 도구 기반 제어를 하려면 playwright-mcp, 자동화 자체가 쓸모 있는 산출물일 때는 이 스킬"이라고요. 실제 QA 결과 비교는 같은 묶음의 playwright-cli 글과 실험대 기준선이 모이면 묶음 정리에서 한꺼번에 할 예정이에요.

Fieldbook에서 먼저 본 Anthropic의 [webapp-testing](2026-12-04-anthropic-skills.html)도 "Playwright 코드를 짜서 돌리는" 같은 계열이에요. 다른 점은 언어(파이썬 대 Node)와 서버 관리예요. webapp-testing은 `with_server.py`가 개발 서버를 띄우고 닫아 주는데 playwright-skill은 떠 있는 서버를 포트로 찾거든요. 브라우저를 스킬 폴더 의존성으로 들고 다니는 점과 창을 띄우는 게 기본인 점은 playwright-skill만의 특징이고요.

## 써 보니

### 좋았던 점

- 실행기가 작고 정직해요. 스크립트 하나에 0.4초 안쪽이고 예외는 종료 코드 1로 올라와요. `-e` 한 줄 실행도 브라우저를 열어 둔 채 매달리지 않고요. 레포 테스트 12개도 설치본에서 모두 통과했어요.
- 프로젝트의 `package.json`을 건드리지 않아요. Playwright가 스킬 폴더에 있으니 QA 세션은 의존성을 하나도 더하지 않고 스크립트를 15번 돌렸죠. 기준선은 개발자가 프로젝트에 Playwright를 미리 깔아 줘야 했어요.
- SKILL.md가 215줄로 짧고 요즘 Playwright 습관을 담았어요. 세션 스크립트도 `getByRole` 46번, `getByLabel` 18번으로 접근 가능한 이름 기준 로케이터를 주로 썼더라고요. 다만 고정 대기 `waitForTimeout`도 17번 썼는데, 상당수는 Esc 직후 경합을 재느라 일부러 넣은 간격이었어요.
- QA 결과가 다시 돌릴 수 있는 스크립트로 남아요. 앱을 고친 뒤 `qa-work/`의 8개 스크립트를 그대로 돌리면 회귀를 확인할 수 있어요.

### 아쉬웠던 점

- 기본이 보이는 창이에요. `PW_HEADLESS=true`는 헬퍼에만 먹으니 창을 확실히 막으려면 지침에 적어야 해요.
- 스크립트와 스크린샷의 기본 위치가 OS 임시 폴더라 프로젝트 밖에 쌓여요. 그렇다고 프로젝트 안에 두면 CommonJS 예제가 `"type": "module"` 프로젝트에서 깨지니 `.cjs`로 써야 하고요.
- `detectDevServers()`는 고정 포트 10개만 봐서 5241 같은 포트를 못 찾아요. 헬퍼 컨텍스트도 `en-US`·뉴욕 시간대라 한국어·한국 시간 화면이면 넘겨 줄 옵션이 늘어요.
- 브라우저 빌드가 스킬이 잠근 Playwright 버전(1.62.1, chromium v1234)에 묶여 있어요. 그래서 캐시에 다른 버전 브라우저가 있어도 550MB를 또 받았어요.
- QA 품질은 기준선과 같았는데 비용만 조금 더 들었어요. "Playwright를 잘 쓰게 만드는" 효과는 이번 실험대에서는 보이지 않았어요.

> **주의: 주의: 기본이 "창 띄우기"이고, node·npm 명령을 미리 허용해요**
>
> SKILL.md는 보이는 브라우저를 기본으로 삼고 예제 코드에도 `headless: false`를 박아 둬요. CI나 원격 세션, 다른 사람 화면을 빌려 쓰는 환경이라면 프로젝트 지침에 "브라우저는 headless로"를 적어 두세요. `PW_HEADLESS=true`만으로는 `chromium.launch`를 직접 부르는 스크립트를 막지 못하거든요. 또 frontmatter의 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`는 Claude Code 문서 기준으로 스킬이 켜져 있는 동안 이 도구들을 묻지 않고 쓰게 해요. `node`와 `npm`이면 사실상 아무 코드나 돌릴 수 있는 범위예요. 권한 확인을 받고 싶다면 설치 뒤 이 줄을 지우거나 좁히세요. 스크립트와 스크린샷은 기본으로 OS 임시 폴더에 쌓이고 브라우저 550MB는 사용자 캐시에 남아요.

## 어디에 써먹을 수 있을까

### 화면 QA 결과를 재현 스크립트로 남기기 (해 봄)

이번 실험이 바로 이 경우예요. "브라우저로 써 보고 문제를 찾아 달라"는 한 줄에 정답 다섯 개를 원인 줄까지 찾았고 재현 스크립트 8개가 `qa-work/`에 남았죠. 버그를 고친 뒤 같은 스크립트를 다시 돌리면 고쳐졌는지 바로 볼 수 있어요. 지침에 "headless로, 스크립트는 `./qa-work`에 `.cjs`로"를 적어 두면 이번처럼 깔끔하게 돌아가요.

### as-is/to-be 화면을 같은 시나리오로 비교하기 (아이디어)

레거시 화면 현대화에서는 같은 조작을 옛 화면과 새 화면에 똑같이 해 보고 결과를 비교하는 일이 많아요. 이 스킬은 결과물이 스크립트예요. 그러니 에이전트에게 시나리오 하나를 두 URL에 돌리는 스크립트를 짜게 하고 행 수·금액 합계·모달 문구를 나란히 뽑게 할 수 있어요. 대화형 도구로 한 동작씩 비교하는 것보다 다시 돌리기도 쉽고요. 해 보지는 않았어요.

### PR 전에 반응형 넘침만 빠르게 재기 (아이디어)

세션이 짠 `qa-responsive.cjs`는 390·768·1440px에서 `scrollWidth`와 표·버튼 위치를 재고 스크린샷을 찍어요. 이런 스크립트를 프로젝트에 두고 에이전트가 화면을 고칠 때마다 돌리게 하면 어떨까요? 앞선 스킬 글들에서 자주 나온 "390px에서 페이지가 밀렸는데 밀리지 않는다고 답하는" 일을 숫자로 막을 수 있어요.

## 마치며

playwright-skill은 "에이전트가 Playwright 코드를 짜고, 작은 실행기가 그걸 확실하게 돌린다"는 데에 집중한 스킬이에요. 실행기와 헬퍼는 작고 잘 다듬어져 있어요. 심어 둔 버그 다섯 개를 모두 원인 줄까지 찾은 QA 결과도 좋았고요. 하지만 같은 모델은 스킬 없이 Playwright만 주어졌을 때도 같은 결과를 냈어요. 그러니 이 스킬의 값은 QA 실력을 올려 주는 쪽보다, 프로젝트를 건드리지 않고 Playwright를 붙여 주고 스크립트를 남기게 하는 쪽에 있어요. 대화형으로 한 동작씩 살펴보는 일이라면 같은 묶음의 playwright-cli 쪽이 결이 맞고요.

쓴다면 프로젝트 범위로 설치하고 setup을 한 번 돌린 다음, 프로젝트 지침에 headless와 산출물 폴더를 적어 두세요. 권한 확인을 받고 싶다면 SKILL.md의 `allowed-tools` 줄도 손보세요.

```
npx skills add lackeyjb/playwright-skill --skill playwright-skill --yes   # 프로젝트 범위
cd .claude/skills/playwright-skill && npm run setup                       # Playwright + Chromium(~550MB, ~/Library/Caches/ms-playwright)
# 프로젝트 지침(CLAUDE.md 등)에: "브라우저는 headless로, 스크립트와 스크린샷은 ./qa-work 에"
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1, Playwright 1.62.1(스킬 잠금), Vite 8.3.8 |
| 설치·첫 실행까지 | skills CLI 1.87초 + `npm run setup` 31.1초(브라우저 첫 다운로드 포함) + 첫 스크립트 0.37초 |
| 라이선스 · 스타 | MIT · ★ 3,339, 포크 263 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/playwright-skill` (280K) |
| 폴더 밖에 남은 것 | `~/Library/Caches/ms-playwright/chromium-1234`(356M)와 `chromium_headless_shell-1234`(196M), 그리고 그 폴더의 `.links/` 항목 하나. 하위 세션이 실제 HOME에서 돌 수 있게 실제 캐시에 `npx playwright install chromium`을 돌린 결과예요. Playwright 캐시라 다른 Playwright가 브라우저를 정리할 때 함께 지워질 수 있고, 필요 없으면 두 폴더를 지우면 돼요. 그 밖에는 없어요(npm·npx 캐시는 가짜 HOME에). |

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
