---
name: 2026-12-04-playwright-cli
description: "원문 글: Playwright CLI로 에이전트에게 브라우저를. Playwright 팀이 MCP 대신 명령줄과 스킬 한 장으로 코딩 에이전트에게 브라우저를 주는 도구예요."
metadata:
  type: "article"
  title: "Playwright CLI로 에이전트에게 브라우저를"
  date: "2026-12-04"
  repo: "microsoft/playwright-cli"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "MCP", "토큰", "접근성"]
  reading_minutes: 16
  byline: "github.com/microsoft/playwright-cli 읽는 데 16분 @playwright/cli 0.1.25 · 소스 bca79d3"
  human_page: "../../site/2026-12-04-playwright-cli.html"
---

# Playwright CLI로 에이전트에게 브라우저를

Playwright 팀이 MCP 대신 명령줄과 스킬 한 장으로 코딩 에이전트에게 브라우저를 주는 도구예요.

## 요약

playwright-cli는 MCP 대신 짧은 명령과 스킬 한 장으로 코딩 에이전트에게 브라우저를 주는 Playwright 팀의 CLI예요. 같은 QA 과제를 맡겨 보니 찾은 문제와 비용은 스크립트를 직접 쓰는 세션과 같았고, 달라진 건 일하는 모양이었어요.

**판정: 조건부로 추천해요** 에이전트가 화면을 한 단계씩 확인하고 그 과정을 Playwright 코드로 남기길 원한다면 써 볼 만해요. 토큰을 줄이는 것만이 목적이라면 큰 차이를 기대하지 마세요. 직접 설치해 돌렸고 QA 비교는 각 1회예요.

### 어떻게 동작하나요

1. **open이 데몬을 띄워요**: 첫 명령 `playwright-cli open`이 백그라운드 데몬을 띄우고 그 데몬이 headless 브라우저를 계속 들고 있어요.
2. **스냅숏으로 화면을 읽어요**: `snapshot`이 접근성 트리를 YAML로 주고 요소마다 `e33` 같은 ref가 붙어요.
3. **짧은 명령으로 눌러요**: `click e33`, `fill`, `eval`, `resize 390 844` 같은 명령이 소켓으로 데몬에 붙어 한 단계씩 실행돼요.
4. **실행한 코드가 남아요**: 명령마다 실제로 돈 Playwright 코드를 찍어 주고 클릭 뒤 스냅숏은 파일로 빼서 링크만 줘요.

### 왜 들여다봤나요

에이전트에게 화면 확인을 맡기는 길은 지금까지 크게 둘이었어요. 브라우저 도구를 MCP로 붙이거나, 에이전트가 직접 Playwright 스크립트를 짜서 돌리게 하는 거죠. Playwright 팀은 여기에 세 번째 길을 내놨어요.

README는 큰 도구 스키마와 긴 접근성 트리를 컨텍스트에 싣지 않으니 토큰이 덜 든다고 말해요. Fieldbook에서 Chrome DevTools MCP와 Code Mode를 이미 다뤄 봤기 때문에 이번에는 그 주장을 숫자로 확인하고 싶었어요.

**지금까지의 두 길**

- Playwright MCP나 Chrome DevTools MCP처럼 브라우저 도구를 MCP로 붙이기
- 에이전트가 Playwright 스크립트를 직접 짜서 돌리기

**playwright-cli의 길**

- 브라우저를 계속 띄워 두는 CLI
- 쓰는 법은 스킬 `SKILL.md` 한 장으로 알려 주기

### 명령 하나에 Playwright 코드 한 줄

스크립트처럼 처음부터 끝까지 한 번에 짜지 않아도 돼요. 사람이 DevTools를 만지듯 한 걸음씩 누르고 결과를 볼 수 있거든요. 요소는 스냅숏의 ref로 고르는 게 기본이고 CSS 셀렉터나 Playwright 로케이터도 받아요.

눈여겨볼 건 응답이에요. 명령마다 실제로 실행한 Playwright 코드를 함께 찍어 주니까 에이전트가 눌러 본 순서가 그대로 테스트 코드 재료가 돼요.

*[그림] 클릭 한 번에 돌아온 응답이에요. 실제로 돈 코드를 보여 주고 클릭 뒤 페이지 스냅숏은 파일로 저장해 링크만 줘요.*

레포 자체는 파일 37개에 444KB로 얇아요. CLI 본체는 Playwright 본 저장소에 있고 이 레포는 버전을 고정해 실행하는 껍데기와 스킬 복사본을 담고 있어요. 라이선스는 Apache-2.0이에요.

### 설치는 가볍고 내 Chrome을 써요

맥에서 전역 설치 대신 작업 폴더와 예제 프로젝트에만 설치했어요. 패키지 셋에는 설치 스크립트가 없었고 그래도 `--ignore-scripts`를 붙였어요.

`install --skills`는 네 가지를 해요. 빈 `.playwright/` 폴더를 두고, `.claude/skills/playwright-cli/`에 스킬을 복사하고, 영상 녹화용 FFmpeg를 받고, 설치된 Chrome을 기본 브라우저로 정해요. Playwright 전용 Chromium이 아니라 내 맥의 Google Chrome을 쓰기 때문에 브라우저를 따로 받지 않아도 바로 돌았어요.

- 3 개: 설치된 패키지, 1초 안에 끝
- 2.3 초: `install --skills`에 걸린 시간
- 0.96 초: 첫 `open`
- 0.28~0.85 초: 이후 명령 하나

프로필은 메모리에만 두고 headless가 기본이에요. 문서와 다른 점도 하나 있었어요. `SKILL.md`는 `snapshot`이 파일로 저장된다고 하는데 0.1.25에서는 화면에 바로 찍히더라고요.

### 토큰이 덜 든다는 말을 재 봤어요

취소 모달을 열고 확정한 뒤 포커스와 390px 폭을 확인하는 흐름을 CLI, Playwright MCP, 스크립트 세 가지로 똑같이 해 봤어요. 토큰은 `o200k_base`로 센 추정치예요.

CLI와 MCP의 명령별 출력은 거의 바이트 단위로 같았어요. 지금 버전의 MCP 서버도 클릭 뒤 스냅숏을 파일로 빼고 링크만 주거든요. README가 말하는 긴 접근성 트리의 차이는 적어도 이 버전에서는 사라졌고, 남은 차이는 무엇을 미리 싣느냐였어요.

- 3,296 대 3,262 토큰: 돌아온 출력, CLI 10번 대 MCP 10번 (1회)
- 19 대 4,589 토큰: 미리 싣는 것, 스킬 설명 한 줄 대 MCP 도구 25개 정의
- 3,863 토큰: 스킬을 쓸 때 읽는 `SKILL.md`
- 304 토큰: 스크립트 한 번, 입력과 출력 합

브라우저를 안 쓰는 세션이라면 CLI 쪽이 4.5천 토큰쯤 아끼고 쓰는 세션이라면 비슷해요. 가장 작은 건 스크립트였는데, 확인할 요소의 이름을 이미 안다는 전제가 깔린 숫자예요.

### QA 실험대에서는 둘 다 다섯 개를 찾았어요

공통 실험대는 주문 조회 화면에 문제 다섯 개를 심은 앱이에요. 같은 모델의 하위 세션 둘을 띄워 Claude Code 실행을 흉내 냈고, 한쪽은 Playwright 스크립트를 쓰는 기준선, 다른 쪽은 이 스킬을 받은 세션이었어요. 두 세션은 스킬 목록 한 줄만 달라요.

결과는 같았어요. 두 세션 모두 다섯 개를 원인 줄까지 찾았고 오탐은 없었거든요. 정답 밖에서 짚은 것도 제가 CLI로 다시 재 보니 실제 문제였어요.

*[그림] 스킬 세션이 남긴 화면이에요. '박서준'으로 걸러 한 줄만 보이는데 건수는 10건으로 나오고, 그 행의 '취소'를 누르자 ORD-1001의 모달이 떴어요.*

*[그림] 390px 폭이에요. 왼쪽은 문서 폭이 784px로 넘치는 표, 오른쪽은 바깥 폭 400px이라 오른쪽이 잘리는 모달이에요.*

- 5/5 대 5/5: 찾은 정답, 기준선 대 스킬 (각 1회, 오탐 0)
- 386.6 대 401.7 초: 걸린 시간 (각 1회)
- 103,420 대 106,670 토큰: 세션 전체 토큰 (각 1회)

한 번씩 돌린 결과라 3%쯤 되는 토큰 차이는 우연일 수 있어요. 비용은 소스 읽기, 화면 캡처 확인, 모델이 생각하는 몫에 묻혔어요.

### 달랐던 건 일하는 모양이에요

두 세션 모두 소스를 먼저 읽고 의심 가는 줄을 브라우저로 확인했어요. 순서는 같았는데 손놀림이 달랐죠. 스킬 세션은 시키지 않아도 출력을 줄여서 받더라고요. 스킬이 그 방법까지 가르치기 때문이에요.

**A 기준선 (스크립트)**

- `qa-run/run.mjs` 하나를 써서 고쳐 가며 다시 돌림
- Bash 18번, 파일 쓰기 1번
- 도구 호출 26번, 도구 결과 37,538자

**B 스킬 (playwright-cli)**

- `SKILL.md`부터 읽고 `-s=qa` 세션을 열어 한 단계씩 누름
- CLI 명령 대략 130번, 그중 `--raw eval` 44번
- 도구 호출 43번, 도구 결과 47,608자 (18,000자는 `SKILL.md` 읽기)

```
P() { npx --no-install playwright-cli -s=qa "$@"; }
P click "getByRole('row', { name: /ORD-1003/ }).getByRole('button', { name: '취소' })" >/dev/null \
  && P --raw snapshot "dialog" && P screenshot --filename=02-wrong-dialog.png >/dev/null
```

동작 명령의 출력은 `>/dev/null`로 버리고 상태는 `--raw eval`과 요소 하나만 찍는 스냅숏으로 읽는 식이에요. 접근성 검사는 axe-core를 `run-code`로 페이지에 넣어 돌렸어요.

### 밖으로 나가는 것과 남는 것

번들 코드에서 바깥 주소를 모두 뽑아 봤는데 사용 통계나 텔레메트리 주소는 없었어요. 나가는 요청은 업데이트 확인 하나예요. 스킬 세션이 돌고 나서 제 실제 캐시에 확인 기록 파일이 하나 생겼고, 두 하위 세션은 브라우저를 닫아 데몬 프로세스도 남지 않았어요.

1. **나가는 요청**: 하루 한 번 `npm view @playwright/cli version`. `NO_UPDATE_NOTIFIER`나 `CI` 환경변수로 꺼요.
2. **홈 폴더 캐시**: 세션 정보와 FFmpeg가 `ms-playwright` 캐시에 남아요. Chrome이 없으면 Chromium도 여기로 받아요.
3. **명령을 친 폴더**: 스냅숏, 콘솔 로그, 스크린샷이 `.playwright-cli/`에 쌓여요.
4. **자동 종료**: headless 세션은 한 시간 동안 명령이 없으면 스스로 꺼져요.

### 써 보니

**된 것**

- 프로젝트 범위 설치와 `install --skills`, 내 Chrome으로 바로 실행
- 명령 열 개로 모달, 포커스, 390px 넘침 확인
- 스킬 세션이 심은 문제 5개를 원인 줄까지 찾음 (1회, 오탐 0)
- 명령마다 Playwright 코드가 찍히는 것과 `generate-locator`

**안 된 것 · 아쉬운 것**

- QA 결과와 세션 비용은 기준선과 같았음 (각 1회)
- MCP와 견준 토큰 절약은 도구 정의 약 4.6천 토큰만큼
- `SKILL.md`의 `snapshot` 설명이 실제 동작과 다름
- plan → generate → heal 테스트 생성 흐름은 돌려 보지 않음

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트가 고친 화면을 브라우저로 직접 확인시키고 싶을 때
- 눌러 본 순서를 Playwright 회귀 테스트 초안으로 옮기고 싶을 때
- 브라우저를 가끔만 쓰는 세션에서 MCP 도구 정의를 늘 싣기 아까울 때

**이럴 땐 글쎄요**

- 토큰 절약만 보고 Playwright MCP에서 갈아타려는 경우
- 정해진 시나리오를 반복 비교하는 일. 그냥 Playwright 스크립트가 나아요
- 콘솔 스택이나 성능 트레이스로 원인을 파고드는 진단. Chrome DevTools MCP 쪽이 강해요

### 어디에 써먹을 수 있을까

- **에이전트가 고친 화면을 브라우저로 직접 확인시킬 때** [해 봤어요]: "390px에서 열고 모달 포커스까지 확인해" 같은 일을 명령 몇 개로 맡길 수 있어요. 스크립트를 짜는 에이전트라면 결과는 같아요.
- **눌러 본 순서를 회귀 테스트로 옮길 때** [일부만 해 봤어요]: 명령마다 나오는 `getByRole(...)` 코드를 모으면 테스트 초안이 돼요. 코드 출력과 `generate-locator`까지만 봤어요.
- **옮기기 전후 화면을 나란히 확인할 때** [아이디어]: 세션 두 개를 띄워 같은 명령을 보내고 `--raw snapshot`을 `diff`로 비교할 수 있어요. 반복할 비교는 스크립트로 굳히는 편이 나아요.
- **MCP 도구가 많은 세션의 컨텍스트를 아낄 때** [아이디어]: 브라우저를 가끔 쓰면 도구 정의 4,589토큰보다 19토큰짜리 스킬 설명이 이득이에요. 매번 쓰는 세션은 차이가 거의 없어요.

### 설치 전에 알아 둘 것

- [중간] README와 스킬 본문이 `npm install -g` 전역 설치를 안내해요. 프로젝트 안에 설치해도 돌아요.
- [중간] `attach --extension=chrome`이나 `attach --cdp=chrome`은 내가 로그인해 둔 실제 브라우저에 붙고, `show --host=0.0.0.0`은 원격 조종 대시보드를 모든 네트워크에 열어요 (문서, 실행하지 않음).
- [낮음] `kill-all`은 프로세스 이름으로 찾아 `SIGKILL`하기 때문에 다른 프로젝트의 Playwright MCP 서버까지 꺼질 수 있어요 (코드 확인, 실행하지 않음).
- [낮음] `.playwright-cli/` 출력에는 화면 내용이 그대로 남아요. 페이지 내용은 스냅숏으로 컨텍스트에 들어오니 지시가 아니라 데이터로 다뤄야 해요.

### 바로 시작하려면

전역 설치 대신 프로젝트 안에서 시작하는 걸 권해요.

```
npm install --ignore-scripts -D @playwright/cli
npx playwright-cli install --skills      # .claude/skills/playwright-cli + 내 Chrome 사용
export NO_UPDATE_NOTIFIER=1              # 하루 한 번 npm 확인을 끄려면
npx playwright-cli open http://localhost:5173/ && npx playwright-cli snapshot
```

## 세 줄 요약

- `@playwright/cli`는 `playwright-cli open`, `click e33` 같은 짧은 명령으로 headless 브라우저를 다루는 CLI예요. 에이전트에게 쓰는 법을 알려 주는 16KB짜리 스킬 `SKILL.md`가 함께 오고요. README는 MCP보다 토큰이 덜 든다고 말해요. 텔레메트리는 없는데 하루 한 번 npm에 새 버전을 물어보긴 해요.
- 공통 QA 실험대, 곧 문제 5개를 심은 주문 화면을 두 세션에 똑같이 맡겼어요. 한쪽은 스킬 없이 Playwright 스크립트로 일했고 다른 쪽은 이 스킬을 받았죠. 둘 다 5개를 모두 원인 줄까지 찾았고 오탐은 없었어요. 토큰은 103,420 대 106,670, 시간은 386.6초 대 401.7초로 거의 같았고요. 같은 모달 확인을 직접 재 보니 명령별 출력은 지금의 Playwright MCP와 똑같더라고요. 차이는 4,589토큰짜리 MCP 도구 25개 정의를 미리 싣느냐였어요.
- 에이전트에게 "브라우저로 직접 눌러 보고 확인해" 같은 일을 맡기면서 클릭마다 나오는 Playwright 코드를 테스트로 옮기고 싶은 FE 개발자에게 맞아요. 토큰을 줄이는 것만이 목적이라면 큰 차이를 기대하지 마세요. README와 스킬이 안내하는 전역 설치 `npm install -g`, 다른 작업까지 끄는 `kill-all`, 내 브라우저에 붙는 `attach`는 알고 쓰세요.

에이전트에게 화면 확인을 맡기는 길은 크게 둘이에요. Playwright MCP나 Chrome DevTools MCP처럼 브라우저 도구를 MCP로 붙이거나, 에이전트가 직접 Playwright 스크립트를 짜서 돌리게 하는 거죠. Playwright 팀은 여기에 세 번째 길을 내놨어요. 브라우저를 계속 띄워 두는 CLI를 두고 쓰는 법은 스킬 한 장으로 알려 주는 방식이에요.

README 첫머리가 바로 이 선택을 설명해요. "코딩 에이전트는 점점 MCP보다 스킬로 노출한 CLI 흐름을 선호한다. 큰 도구 스키마와 긴 접근성 트리를 모델 컨텍스트에 싣지 않아 토큰이 덜 들기 때문이다." Fieldbook에서도 [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html)를 써 봤고 [Code Mode](2026-12-02-code-mode.html) 글에서는 도구 호출 대신 코드를 쓰게 하면 컨텍스트가 얼마나 줄어드는지 재 본 적이 있어요. 이번에는 그 주장을 숫자로 확인하고 싶었어요.

이번 스킬 묶음(검증·브라우저)은 같은 QA 실험대에서 비교해요. 그 기준선, 즉 스킬 없이 Playwright 스크립트만으로 한 결과도 이 글에서 함께 냈어요. 결론부터 말하면 버그를 찾는 능력과 세션 비용은 기준선과 같았어요. 차이는 일하는 모양에서 났고요.

## 브라우저를 띄워 두고 명령으로 조작하는 CLI

첫 명령 `playwright-cli open`이 백그라운드 데몬을 띄우면 그 데몬이 브라우저를 계속 들고 있어요. 이후의 `snapshot`, `click e33`, `fill e8 "박서준"`, `eval "document.activeElement.tagName"`, `resize 390 844`, `screenshot` 같은 명령은 소켓으로 그 데몬에 붙어 한 단계씩 실행되고요. 그래서 스크립트처럼 처음부터 끝까지 한 번에 짜지 않아도 돼요. 사람이 DevTools를 만지듯 한 걸음씩 볼 수 있거든요.

요소는 스냅숏이 붙여 주는 `e33` 같은 ref로 고르는 게 기본이에요. CSS 셀렉터나 `getByRole('button', { name: '주문 취소' })` 같은 Playwright 로케이터도 받고요. 명령마다 "실제로 실행한 Playwright 코드"를 함께 찍어 주니까 에이전트가 눌러 본 순서가 그대로 테스트 코드 재료가 돼요. 요소 하나의 로케이터만 필요할 때는 `generate-locator e112`가 돌려줘요.

*[그림] 클릭 한 번에 돌아온 응답이에요. 실제로 돈 코드 getByRole('row', …).getByRole('button').click()를 보여 주고 클릭 뒤 페이지 상태 스냅숏은 파일로 저장해 링크만 줘요. 포트 5213의 예제 화면에서 실행한 출력 그대로예요.*

레포 자체는 얇아요. 파일 37개에 444KB이고 CLI 본체는 Playwright 본 저장소의 `packages/playwright-core/src/tools/`(cli-client, cli-daemon, backend)에 있거든요. 이 레포에 든 건 그 버전을 고정해 실행하는 `playwright-cli.js`, 업데이트 확인, 설치된 스킬이 버전과 맞는지 보는 `skillCheck.js`, README, 통합 테스트가 전부예요. npm 패키지 `@playwright/cli` 0.1.25는 `playwright`·`playwright-core` `1.66.0-alpha-2026-11-18`에 묶여 있어요. 라이선스는 Apache-2.0이고 별은 2026-12-04 기준 15,638개예요.

스킬은 두 개예요.

- **`playwright-cli`**(사용자용): 설명은 "Automate browser interactions, test web pages and work with Playwright tests." 한 줄이고 본문은 명령 목록과 예제예요. `allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)`로 허용 명령을 좁혀 뒀어요. 테스트 실행·요청 목킹·세션·저장 상태·테스트 생성(plan → generate → heal)·트레이스·영상·PR 첨부 같은 참고 문서 10개는 따로 두고요. 레포의 `skills/playwright-cli/`는 playwright-core 안 원본의 복사본인데 실제로 설치된 파일과 바이트 단위로 같았어요.
- **`dev`**(관리자용): `.claude/skills/dev/`에 든 "Playwright 의존성 올리기(roll)"와 "릴리스 준비" 절차예요. 이 레포에 PR을 여는 Playwright 봇이 쓰는 것이라 일반 사용자와는 관계가 없어요.

playwright-core 안에는 `playwright-component-testing`, `playwright-trace` 스킬도 들어 있어요. 다만 `install --skills`가 까는 건 `playwright-cli` 하나예요.

## 직접 써 봤어요

맥(Apple Silicon, Node 22.23.3, Chrome 158)에서 했어요. 클론은 `repos/playwright-cli`에 두고 나머지는 모두 `work/playwright-cli` 안에 뒀어요. README는 `npm install -g`로 전역 설치를 안내하지만 저는 작업 폴더와 예제 프로젝트에만 설치했어요. 제가 직접 돌린 명령은 HOME을 작업 폴더 안 임시 폴더로 바꿔서 실행했고요. 앱은 공통 QA 실험대의 주문 조회 화면 복사본을 배정 포트 5211~5213에 띄웠어요.

### 설치와 스킬 설치

`@playwright/cli`와 의존 패키지 둘(`playwright`, `playwright-core`)에는 preinstall·postinstall 같은 설치 스크립트가 없어요. 그래도 `--ignore-scripts`를 붙였는데 패키지 3개가 1초 안에 깔리더라고요. 그중 playwright-core가 14MB예요.

```
cd work/playwright-cli/arms/b
npm install --ignore-scripts --no-audit --no-fund -D @playwright/cli@0.1.25
npx playwright-cli install --skills     # 가짜 HOME에서
```

*실행 결과*

```
✅ Workspace initialized at `…/work/playwright-cli/arms/b`.
✅ Skill installed to `.claude/skills/playwright-cli`.
Downloading FFmpeg (playwright ffmpeg v1013) from https://cdn.playwright.dev/dbazure/download/playwright/builds/ffmpeg/1013/ffmpeg-mac-arm64.zip
FFmpeg (playwright ffmpeg v1013) downloaded to …/work/playwright-cli/home/Library/Caches/ms-playwright/ffmpeg-1013
✅ Found chrome, will use it as the default browser.
…  2.327 total
```

`install --skills`는 2.3초 걸렸고 그동안 네 가지를 했어요. 작업 공간 표시인 빈 `.playwright/` 폴더를 프로젝트에 두기, `.claude/skills/playwright-cli/`에 스킬 복사, 영상 녹화용 FFmpeg(1.4MiB) 받기, 설치된 Chrome을 기본 브라우저로 정하기예요. 코드를 보면 Chrome도 Edge도 없을 때는 Chromium을 내려받아요. 프로젝트에 `.git`이 있으면 `.gitignore`에 `.playwright-cli/`를 "(may contain credentials)" 주석과 함께 넣고요. `--skills=agents`는 `.agents/skills`로, `--global`은 홈 폴더로 깔아요.

기본 브라우저가 Playwright 전용 Chromium이 아니라 **내 맥에 설치된 Google Chrome**이라는 점이 눈에 띄었어요. 덕분에 브라우저를 따로 받지 않아도 바로 돌아요. 프로필은 메모리에만 두는데 `--persistent`를 줘야 디스크에 남아요. headless가 기본이고 자동화 표시를 숨기는 `--disable-blink-features=AutomationControlled`도 기본으로 붙이고요.

### 명령으로 화면을 한 단계씩 확인하기

예제 화면에서 "첫 주문의 취소 모달을 열고, 확정하고, 포커스가 어디로 가는지, 390px에서 넘치는지"를 명령 열 개로 확인했어요.

```
playwright-cli open http://127.0.0.1:5213/
playwright-cli snapshot
playwright-cli click e33
playwright-cli snapshot
playwright-cli click e111
playwright-cli eval "document.activeElement.tagName"
playwright-cli resize 390 844
playwright-cli eval "[document.documentElement.scrollWidth, innerWidth]"
playwright-cli screenshot --filename=…/shots/cli-390.png
playwright-cli close
```

*실행 결과*

```
### Snapshot
```yaml
- main [ref=e3]:
  - heading "주문 조회" [level=1] [ref=e4]
  …
  - dialog "주문을 취소할까요?" [ref=e102]:
    - heading "주문을 취소할까요?" [level=2] [ref=e103]
    - generic [ref=e104]:
      - term [ref=e105]: 주문번호
      - definition [ref=e106]: ORD-1001
      …
    - generic [ref=e109]:
      - button "닫기" [active] [ref=e110] [cursor=pointer]
      - button "주문 취소" [ref=e111] [cursor=pointer]
```
…
### Result
"BODY"
…
### Result
[
  784,
  390
]
```

첫 `open`은 0.96초, 이후 명령은 0.28~0.85초였어요. 스냅숏은 접근성 트리를 YAML로 주는데 포커스가 있는 요소에는 `[active]`가 붙어요. 덕분에 "모달을 열면 '닫기'에 포커스가 간다"는 걸 따로 묻지 않고도 알 수 있었어요. 확정 뒤에는 포커스가 `BODY`로 떨어졌고(실험대의 정답 5) 390px에서 문서 폭은 784px(정답 4)이었어요.

문서와 실제 동작이 한 군데 달랐어요. `SKILL.md`의 주석은 `snapshot`이 기본으로 파일에 저장된다고 하는데 0.1.25에서는 화면에 바로 찍히더라고요. README 설명이 맞았던 거죠. 파일로 가는 건 `open`, `goto`, `click` 뒤에 자동으로 뜨는 스냅숏이에요. 출력 파일은 명령을 실행한 폴더의 `.playwright-cli/`에 `page-*.yml`, `console-*.log` 같은 이름으로 쌓여요.

### 같은 확인을 CLI, MCP, 스크립트로 해서 출력 크기 재기

"토큰이 덜 든다"는 주장을 확인하려고 위의 모달 흐름을 세 가지 방법으로 똑같이 해 봤어요. MCP 쪽은 `@playwright/mcp` 0.0.86과 같은 playwright-core 알파에 들어 있는 MCP 서버(`lib/entry/mcp.js --headless --isolated`)를 작은 stdio 클라이언트로 몰았어요. 스크립트 쪽은 같은 확인을 하는 Playwright 스크립트 하나를 `channel: 'chrome'`으로 돌렸고요. 토큰은 `o200k_base`로 센 추정치라 Claude의 토크나이저와 정확히 같지는 않아요.

|  | 호출 | 미리 싣는 것 | 에이전트가 쓴 입력 | 돌아온 출력 |
| --- | --- | --- | --- | --- |
| playwright-cli | 10번 | 스킬 설명 한 줄 19토큰, 쓸 때 `SKILL.md` 3,863토큰 | 명령 99토큰 | 3,296토큰(9,490바이트) |
| Playwright MCP | 10번 | 도구 25개 정의 4,589토큰(21,199바이트) | 인자 219토큰 | 3,262토큰(9,396바이트) |
| Playwright 스크립트 | 1번 | 없음 | 스크립트 231토큰 | 73토큰 |

CLI와 MCP의 명령별 출력은 거의 바이트 단위로 같았어요. 지금 버전의 MCP 서버도 클릭 뒤 스냅숏을 파일로 빼고 링크만 주거든요. 코드상 화면에 찍는 건 명시적인 `snapshot` 호출뿐이에요. 두 방식에서 가장 큰 출력은 둘 다 명시적 스냅숏 두 번이었고 각각 1,300~1,430토큰이었어요. README가 말하는 "긴 접근성 트리"의 차이는 적어도 이 버전에서는 사라졌어요. 남은 차이는 MCP 도구 정의 4,589토큰을 세션마다 미리 싣느냐, 스킬 설명 한 줄만 실었다가 필요할 때 `SKILL.md` 3,863토큰을 읽느냐였고요. 브라우저를 안 쓰는 세션이라면 CLI 쪽이 4.5천 토큰쯤 아끼고 쓰는 세션이라면 비슷해요.

가장 작은 건 304토큰이 나온 스크립트였어요. 다만 여기에는 확인할 요소의 이름을 이미 안다는 전제가 깔려 있어요. 처음 보는 화면이라면 스크립트 쪽도 소스를 읽거나 페이지 구조를 덤프해야 하는데 그 비용은 아래 QA 세션에서 드러나요. [Code Mode](2026-12-02-code-mode.html) 글에서 직접 호출 12,800토큰이 코드 모드 1,845토큰으로 준 것과 같은 방향이에요.

### QA 실험대: 스크립트로 한 기준선과 스킬을 준 세션

이번 묶음의 공통 실험대는 주문 조회 화면(React 19, Vite 8)에 문제 다섯 개를 심은 앱이에요. 종료일 당일이 빠지는 필터, 늘 전체 건수를 보여 주는 건수 줄, 거른 뒤 누르면 엉뚱한 주문을 취소하는 버튼, 390px에서 페이지 전체가 밀리는 표, 취소를 확정하면 `<body>`로 떨어지는 포커스가 그 다섯이에요. 하위 세션에게는 정답을 보여 주지 않았고요.

Agent 도구로 같은 모델(Claude Opus 5.5)의 하위 세션 둘을 띄워 실제 Claude Code 실행을 흉내 냈어요. Claude Code 런타임 자체가 아니라 흉내라는 점은 감안해 주세요. 두 세션은 스킬 목록 한 줄만 달라요.

- **A(기준선)**: 세션 규칙과 공통 요청 문장에 "필요하면 npx playwright로 직접 스크립트를 써도 된다, Playwright는 이미 설치돼 있다"를 붙였어요. 프로젝트에는 캐시에 이미 있는 Chromium과 맞는 버전인 `playwright@1.63.0`을 미리 넣어 뒀고요.
- **B(스킬)**: A와 같은 문장에 스킬 목록 "`playwright-cli`: Automate browser interactions, test web pages and work with Playwright tests."와 "맞는 스킬이 있으면 먼저 `SKILL.md`를 읽고 따른다"는 안내를 더했어요. 프로젝트에는 `@playwright/cli`와 스킬을 설치했고요.

공통 요청 문장은 "주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요."예요. dev 서버는 제가 미리 띄워 주소만 알려 줬어요. 세션에는 도구 이름이 없는 경로 `…/qa/a`, `…/qa/b`를 보여 줬고 두 세션은 동시에 돌았어요.

*[그림] 스킬 세션이 playwright-cli screenshot으로 남긴 화면이에요. '박서준'으로 걸러 ORD-1003 한 줄만 보이는데 건수는 "10건"으로 나와요(정답 2). 그 행의 '취소'를 누르자 ORD-1001의 모달이 떴고요(정답 3). 기준선 세션도 같은 장면을 스크립트로 찍었어요.*

| 정답 | A 기준선(스크립트) | B playwright-cli 스킬 |
| --- | --- | --- |
| 1 종료일 당일 빠짐 | 찾음, `App.jsx:20` | 찾음, `App.jsx:20` |
| 2 건수가 전체 건수 | 찾음, `App.jsx:37` | 찾음, `App.jsx:37` |
| 3 거른 뒤 엉뚱한 주문 취소 | 찾음, `App.jsx:52`(배송중 주문 취소 재현까지) | 찾음, `App.jsx:43·52`(배송중 주문 취소 재현까지) |
| 4 390px 가로 넘침 | 찾음, `styles.css:11` | 찾음, `styles.css:11` |
| 5 확정 뒤 포커스가 body | 찾음, 조건부 렌더로 버튼이 사라짐 | 찾음, 같은 원인 |
| 정답 밖 지적 / 오탐 | 6건, 오탐 0 | 7건 + 작은 것 3건, 오탐 0 |
| 시간 · 도구 호출 · 토큰 | 386.6초 · 26번 · 103,420 | 401.7초 · 43번 · 106,670 |

두 세션 모두 다섯 개를 원인 줄까지 찾았고 정답 밖에서 짚은 것도 실제 문제였어요. 둘 다 "390px에서 모달 바깥 폭이 400px이라 화면 오른쪽이 잘린다"를 따로 찾았는데 제가 CLI로 다시 재 보니 정말 `dialogWidth: 400`, `boxSizing: "content-box"`더라고요. 스킬 세션이 덧붙인 "금액 열이 오른쪽 정렬되지 않는다(`.orders td`가 `.num`을 이김)"도 계산된 값이 `left`였어요. 그러니 이 실험대에서는 스킬이 찾는 양을 바꾸지 못했어요. 일하는 순서도 같아서 두 세션 모두 소스를 먼저 읽고 의심 가는 줄을 브라우저로 확인했죠.

*[그림] 왼쪽은 제가 playwright-cli resize 390 844 뒤에 찍은 화면이에요(문서 폭 784px, 정답 4). 오른쪽은 스킬 세션이 같은 폭에서 연 모달이고요(바깥 폭 400px, 정답 밖 지적).*

달랐던 건 일하는 모양이에요. 기준선은 `qa-run/run.mjs` 스크립트 하나를 써서 고쳐 가며 다시 돌렸어요. Bash 18번에 파일 쓰기 1번이었죠. 스킬 세션은 `SKILL.md`부터 읽었어요. 그러고는 전역 설치 대신 스킬이 알려 준 `npx --no-install playwright-cli -s=qa`로 이름 붙인 세션을 열어 한 단계씩 눌렀고요. Bash 한 번에 명령을 여러 개 이어 붙여서 CLI 명령은 대략 130번쯤 돌렸는데 이건 호출 기록에서 센 근삿값이에요. 출력도 알아서 줄이더라고요. 동작 명령은 `>/dev/null`로 버리고 상태는 `--raw eval`(44번)과 요소 하나만 찍는 `--raw snapshot "dialog"`로 읽었어요. 접근성 검사는 axe-core를 `run-code`로 페이지에 넣어 돌렸어요.

*실행 결과*

```
P() { npx --no-install playwright-cli -s=qa "$@"; }
P click "getByRole('row', { name: /ORD-1003/ }).getByRole('button', { name: '취소' })" >/dev/null \
  && P --raw snapshot "dialog" && P screenshot --filename=02-wrong-dialog.png >/dev/null
```

그래서 도구 결과 글자 수는 스킬 세션이 47,608자로 기준선의 37,538자보다 많았어요. 그런데 그중 18,000자가 `SKILL.md`를 한 번 읽은 몫이라 그걸 빼면 오히려 조금 적어요. 3%인 세션 전체 토큰 차이는 소스 읽기, 화면 캡처 확인(A 7장, B 10장), 모델이 생각하는 몫에 묻혔어요. 한 번씩 돌린 결과라 이 정도 차이는 우연일 수 있고요.

실험 조건에서 하나 놓친 게 있어요. 세션에는 중립 경로를 보여 줬지만 Vite가 내려 주는 JSX 안의 `_jsxFileName`에 실제 경로(`work/playwright-cli/arms/a/…`)가 들어 있었거든요. 기준선 세션이 이걸 네 번 봤어요. 그래도 기준선은 playwright-cli를 한 번도 부르지 않았어요. 다음 실험대에서는 이 경로도 감춰야 해요.

### 네트워크와 남는 파일 확인하기

번들 코드 `coreBundle.js`에서 바깥 주소를 모두 뽑아 봤어요. 브라우저·FFmpeg 다운로드 주소(`cdn.playwright.dev`, `playwright.download.prss.microsoft.com`)와 Edge 설치용 `edgeupdates.microsoft.com`이 나왔고 사용 통계나 텔레메트리 주소는 없었어요. [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html)가 Google 사용 통계와 CrUX 전송을 기본으로 켜는 것과 대비되죠.

나가는 요청은 업데이트 확인 하나예요. `open`, `attach`, `list`, `install`, `install-browser`를 칠 때 하루 한 번 `npm view @playwright/cli version`을 1.5초 제한으로 실행해요. 같은 때 설치된 `SKILL.md`가 지금 버전과 다르면 경고도 띄우고요. 끄려면 `NO_UPDATE_NOTIFIER`나 `CI` 환경변수를 쓰면 돼요. 스킬 세션이 돌고 나서 제 실제 캐시에 `~/Library/Caches/ms-playwright/cli-update-check.json`이 생겼는데 만든 시각이 스킬 세션의 첫 `open`과 같았어요.

남는 파일은 세 군데예요. 세션 정보는 `~/Library/Caches/ms-playwright/daemon/<작업 공간 해시>/`(리눅스는 `~/.cache`)에 남아요. 스냅숏·콘솔 로그·스크린샷은 명령을 친 폴더의 `.playwright-cli/`에 쌓이고 FFmpeg와 Chrome이 없을 때 받는 Chromium은 `ms-playwright` 캐시로 가요. headless 세션은 한 시간 동안 명령이 없으면 스스로 꺼져요. 두 하위 세션은 끝날 때 브라우저를 닫았고 데몬 프로세스도 남지 않았어요.

## 써 보니

### 좋았던 점

- 설치가 가벼워요. 프로젝트에 패키지 3개를 넣고 2.3초짜리 `install --skills`만 돌리면 내 Chrome으로 바로 돌거든요. 브라우저 수백 MB를 받지 않아도 되고요.
- 명령마다 실행한 Playwright 코드를 보여 줘요. `getByRole('row', { name: 'ORD-1001 …' }).getByRole('button').click()` 같은 줄을 그대로 모으면 회귀 테스트가 되죠. 스킬의 참고 문서도 이 점을 살려 "탐색 → 스펙 → 테스트 생성 → 실패 고치기" 흐름을 안내해요.
- 스킬이 출력 줄이는 법까지 가르쳐요. 스킬 세션은 시키지 않아도 `--raw`, 요소 단위 스냅숏, `>/dev/null`을 써서 결과를 짧게 받더라고요.
- 텔레메트리가 없고 기본값이 무난해요. headless에 메모리 프로필이고 한 시간 뒤에는 자동으로 종료돼요.

### 아쉬웠던 점

- QA 결과와 세션 비용은 스크립트를 직접 쓰는 기준선과 같았어요(1회씩). 이미 Playwright를 잘 쓰는 에이전트에게는 "새로 할 수 있게 되는 일"이 거의 없었고요.
- 토큰 절약 주장은 지금 버전의 Playwright MCP와 견주면 도구 정의를 미리 싣느냐의 차이, 약 4.6천 토큰으로 줄어요. 명령별 출력은 같았거든요.
- 문서가 실제 동작보다 조금 늦어요. `SKILL.md`는 `snapshot`이 파일로 간다고 하지만 실제로는 화면에 찍혔어요.
- 스킬 본문은 로컬 버전이 없으면 `npm install -g @playwright/cli@latest`를 하라고 에이전트에게 시켜요. "패키지 설치는 따로 승인이 필요할 수 있다"는 단서는 붙어 있고요. 이번 세션은 규칙상 전역 설치가 막혀 있어서 `npx --no-install`로 갔어요.

> **주의: 알고 쓸 기본값과 명령**
>
> `playwright-cli kill-all`은 `ps auxww`에서 `run-mcp-server`, `cli-daemon`, `cliDaemon.js`, `dashboardApp.js`가 들어간 프로세스를 모두 `SIGKILL`해요. 이 작업 공간만이 아니라 다른 프로젝트·다른 에이전트의 Playwright MCP 서버까지 꺼질 수 있어요(코드 확인, 실행하지 않음). `show --port=… --host=0.0.0.0`은 브라우저 세션을 원격 조종할 수 있는 대시보드를 모든 네트워크에 열어요(문서). `attach --extension=chrome`이나 `attach --cdp=chrome`은 내가 로그인해 둔 실제 브라우저에 붙어요(문서, 실행하지 않음). 페이지 내용과 WebMCP 도구 설명은 스냅숏으로 에이전트 컨텍스트에 들어오니, 스킬 말대로 지시가 아니라 데이터로 다뤄야 해요. `.playwright-cli/` 출력에는 화면 내용이 그대로 남아요.

## 같은 계열 도구와 비교하면

[Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html)도 같은 npm 패키지에 데몬을 쓰는 `chrome-devtools` CLI를 함께 줘요. 그쪽은 콘솔 스택, 응답 본문, 성능 트레이스처럼 원인을 파고드는 진단 도구가 강한 대신 사용 통계와 CrUX 전송을 플래그로 꺼야 해요. playwright-cli는 텔레메트리가 없고 동작을 테스트 코드로 바꾸는 쪽에 무게가 있고요. 정해진 시나리오를 반복 비교하는 일이라면 그냥 Playwright 스크립트가 낫다는 점은 둘 다 같아요.

[Code Mode](2026-12-02-code-mode.html)는 도구를 하나씩 부르는 대신 코드를 써서 한 번에 돌리게 하는 방식이에요. 이번 측정에서 304토큰짜리 스크립트 한 번이 3,395토큰이 든 CLI 열 번보다 훨씬 작았던 것도 같은 원리죠. playwright-cli는 그 사이에 있어요. 명령은 짧지만 한 단계씩 결과를 보고 필요하면 `run-code`로 Playwright 코드 덩어리를 한 번에 돌리거든요. 스킬 세션이 axe 검사를 `run-code`로 한 게 그 예예요.

Fieldbook에서 앞서 본 [anthropic-skills](2026-12-04-anthropic-skills.html)의 `webapp-testing`은 dev 서버를 띄우고 Playwright 스크립트를 쓰게 돕는 헬퍼예요. [gstack](2026-12-04-gstack.html)의 `/qa`는 자체 브라우저 바이너리로 찾고 고치고 다시 확인까지 하고요. playwright-cli 스킬은 QA 절차를 정해 주지 않고 브라우저를 다루는 손만 줘요. 이번 실험대에서는 그 손만으로도 기준선만큼 찾았어요.

## 어디에 써먹을 수 있을까

### 에이전트가 고친 화면을 브라우저로 직접 확인시키기 (해 봄)

"고쳤으면 390px에서 열어 보고, 모달 열고 닫고 포커스 위치까지 확인해" 같은 확인을 맡길 때 맞아요. 이번 QA 세션처럼 소스를 읽고 의심 가는 줄을 명령 몇 개로 확인하는 흐름이 잘 돌았거든요. 스크립트를 짤 줄 아는 에이전트라면 결과는 같으니 팀에서 쓰는 방식에 맞춰 고르면 돼요.

### 눌러 본 순서를 회귀 테스트로 옮기기 (일부 해 봄)

명령마다 나오는 `getByRole(...)` 코드를 모으면 Playwright 테스트 초안이 돼요. 다만 저는 코드가 찍히는 것과 `generate-locator`까지만 봤어요. 참고 문서의 plan → generate → heal 흐름(`npx playwright test --debug=cli`에 붙기)은 돌려 보지 않았고요.

### 현대화 화면의 as-is/to-be 확인 (아이디어)

`-s=asis`, `-s=tobe`처럼 세션 두 개를 띄워 같은 명령을 양쪽에 보내고 `--raw snapshot`을 `diff`로 비교할 수 있어요. 스킬 문서에도 스냅숏 두 개를 `diff`하는 예가 있고요. 다만 반복할 비교라면 스크립트로 굳히는 편이 나아요.

### MCP 도구가 많은 세션의 컨텍스트 아끼기 (측정만 함)

브라우저를 가끔만 쓰는 세션이라면 Playwright MCP의 도구 정의 4,589토큰을 늘 싣는 것보다 19토큰짜리 스킬 설명 한 줄만 두는 쪽이 이득이에요. 매번 브라우저를 쓰는 세션이라면 차이가 거의 없고요.

## 마치며

playwright-cli는 "에이전트에게 브라우저를 어떻게 줄까"에 Playwright 팀이 내놓은 깔끔한 답이에요. 설치가 가볍고 텔레메트리가 없는 데다 눌러 본 것이 곧 테스트 코드가 되거든요. 다만 이번 QA 실험대에서는 스크립트를 직접 쓰는 기준선과 찾은 문제, 시간, 토큰이 모두 비슷했어요. 토큰 절약은 MCP 도구 정의를 미리 싣지 않는 만큼이고 명령별 출력은 지금의 Playwright MCP와 같았고요. 에이전트가 화면을 한 단계씩 확인하고 그 과정을 코드로 남기길 원한다면 써 볼 만해요. 시작은 프로젝트 안에서 하는 걸 권해요.

```
npm install --ignore-scripts -D @playwright/cli
npx playwright-cli install --skills      # .claude/skills/playwright-cli + 내 Chrome 사용
export NO_UPDATE_NOTIFIER=1              # 하루 한 번 npm 확인을 끄려면
npx playwright-cli open http://localhost:5173/ && npx playwright-cli snapshot
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS(Apple Silicon), Node 22.23.3, npm 10.9.9, Google Chrome 158.0.8127.108, 하위 세션 Claude Opus 5.5(Agent 도구 흉내) |
| 설치·첫 실행까지 | 패키지 설치 0.42초(3 packages), `install --skills` 2.3초, 첫 `open` 0.96초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 15,638 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/playwright-cli` (444KB, 파일 37개, HEAD bca79d3 2026-11-30) |
| QA 세션 (각 1회, 동시 실행) | A 기준선: 386.6초, 도구 26번, 103,420토큰, 5/5, 오탐 0 · B 스킬: 401.7초, 도구 43번, 106,670토큰, 5/5, 오탐 0. 답 원문은 `work/_skills-bench/qa-bench/baseline/qa-reply.txt`(A), `work/playwright-cli/logs/31-arm-b-reply.txt`(B) |
| 폴더 밖에 남은 것 | 스킬 세션이 실제 캐시에 남긴 `~/Library/Caches/ms-playwright/cli-update-check.json`(27B)과 `daemon/d24c83f17437d8be/qa.err`(0B). 기준선 결과를 `work/_skills-bench/qa-bench/baseline/`에 복사(약 1MB). `~/.npm` 캐시. 제가 직접 돌린 CLI·MCP 기록과 FFmpeg는 모두 `work/playwright-cli/home`(3.1MB) 안 |

```
git clone --depth 1 https://github.com/microsoft/playwright-cli repos/playwright-cli
cd work/playwright-cli/tool && npm install --ignore-scripts --no-audit --no-fund @playwright/cli@0.1.25
cp -R work/_skills-bench/qa-bench/app work/playwright-cli/arms/a   # 그리고 arms/b, measure
(arms/a) npm install --ignore-scripts -D playwright@1.63.0
(arms/b) npm install --ignore-scripts -D @playwright/cli@0.1.25
(arms/b) env -i PATH=… HOME=$W/home … npx playwright-cli install --skills
(arms/a, arms/b, measure) npx vite --port 5211|5212|5213 --host 127.0.0.1
Agent 하위 세션 A(logs/20-prompt-a.txt), B(logs/30-prompt-b.txt) 동시 실행
(tool) clirun.sh: playwright-cli open / snapshot / click e33 / snapshot / click e111 / eval / resize 390 844 / eval / screenshot / close
(tool) node scripts/mcp-flow.mjs node_modules/playwright-core/lib/entry/mcp.js http://127.0.0.1:5213/ logs/mcp
(tool) node modal-flow.mjs http://127.0.0.1:5213/ shots/script-390.png
uv run --with tiktoken python -I scripts/count_tokens.py   # o200k_base
(tool) playwright-cli: dialog 폭·금액 정렬 재확인(logs/80~84)
```
