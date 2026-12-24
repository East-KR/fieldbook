---
name: 2026-12-04-playwright-cli
description: "원문 글: Playwright CLI, 명령줄과 스킬로 제어하는 에이전트용 브라우저. Playwright 팀이 MCP 대신 명령줄과 스킬 문서 한 장으로 코딩 에이전트에 브라우저 제어 기능을 제공하는 도구입니다."
metadata:
  type: "article"
  title: "Playwright CLI, 명령줄과 스킬로 제어하는 에이전트용 브라우저"
  date: "2026-12-04"
  repo: "microsoft/playwright-cli"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "MCP", "토큰", "접근성"]
  reading_minutes: 16
  byline: "github.com/microsoft/playwright-cli 읽는 데 16분 @playwright/cli 0.1.25, 소스 bca79d3"
  human_page: "../../site/2026-12-04-playwright-cli.html"
---

# Playwright CLI, 명령줄과 스킬로 제어하는 에이전트용 브라우저

Playwright 팀이 MCP 대신 명령줄과 스킬 문서 한 장으로 코딩 에이전트에 브라우저 제어 기능을 제공하는 도구입니다.

## 요약

playwright-cli는 MCP 대신 짧은 명령과 스킬 문서 한 장으로 코딩 에이전트에 브라우저를 제공하는 Playwright 팀의 CLI입니다. 동일한 QA 과제를 실행한 결과 탐지한 결함과 비용은 직접 스크립트를 작성한 세션과 같았고 작업 진행 방식에서만 차이가 났습니다.

**판정: 조건부 추천합니다** 에이전트가 화면을 한 단계씩 검증하고 그 과정을 Playwright 코드로 남기려 할 때 적합합니다. 토큰 절감만 목적이라면 큰 차이가 나지 않습니다. 직접 설치해 실행했으며 QA 비교는 각 1회 측정 기준입니다.

### 동작 흐름

1. **open으로 데몬 실행**: 첫 명령 `playwright-cli open`이 백그라운드 데몬을 띄우고 headless 브라우저를 유지합니다.
2. **스냅숏으로 화면 확인**: `snapshot`이 접근성 트리를 YAML로 반환하며 요소마다 `e33` 형태의 ref를 붙입니다.
3. **단일 명령으로 조작**: `click e33`, `fill`, `eval`, `resize 390 844` 같은 명령이 소켓으로 데몬에 전달돼 단계별로 실행됩니다.
4. **실행 코드 기록**: 명령마다 실제 실행된 Playwright 코드를 출력하고 클릭 뒤 스냅숏은 파일로 분리해 경로만 반환합니다.

### MCP와 스크립트 외에 제시된 세 번째 브라우저 제어 방식

에이전트에 화면 검증을 맡기는 방식은 기존에 크게 두 가지였습니다. 브라우저 도구를 MCP로 연결하거나 에이전트가 직접 Playwright 스크립트를 작성해 실행하는 방식입니다. Playwright 팀은 여기에 상주 브라우저 CLI와 스킬 문서를 결합한 세 번째 방식을 내놓았습니다.

README는 큰 도구 스키마와 긴 접근성 트리를 컨텍스트에 싣지 않아 토큰이 적게 든다고 설명합니다. 앞서 Fieldbook에서 다룬 Chrome DevTools MCP, Code Mode와 비교해 실제 토큰 절감 폭을 수치로 검증했습니다.

**기존의 두 가지 방식**

- Playwright MCP나 Chrome DevTools MCP로 브라우저 도구 연결
- 에이전트가 Playwright 스크립트를 직접 작성해 실행

**playwright-cli 방식**

- 브라우저를 백그라운드에 상주시키는 CLI
- 사용법은 스킬 문서 `SKILL.md` 한 장으로 전달

### 명령 실행마다 실제 Playwright 코드를 함께 반환

스크립트처럼 처음부터 끝까지 한 번에 작성할 필요가 없습니다. 개발자가 DevTools를 다루듯 한 단계씩 조작하며 결과를 바로 확인합니다. 요소는 스냅숏의 ref로 지정하는 것이 기본이며 CSS 셀렉터와 Playwright 로케이터도 지원합니다.

명령마다 실제 실행된 Playwright 코드를 응답에 함께 출력하므로 에이전트가 탐색한 순서가 그대로 테스트 코드 초안이 됩니다.

*[그림] 클릭 한 번에 반환된 응답입니다. 실제 실행된 코드를 출력하고 클릭 이후 페이지 스냅숏은 파일로 저장해 경로만 전달합니다.*

저장소 자체는 파일 37개, 444KB로 작습니다. CLI 본체는 Playwright 본 저장소에 들어 있으며 이 저장소는 버전을 고정해 실행하는 래퍼와 스킬 복사본만 담고 있습니다. 라이선스는 Apache-2.0입니다.

### 별도 브라우저 다운로드 없이 시스템 Chrome으로 즉시 실행

macOS 환경에서 전역 설치 대신 작업 폴더와 예제 프로젝트 내부에만 설치했습니다. 의존 패키지 세 개 모두 설치 스크립트가 없었으며 `--ignore-scripts` 옵션을 붙여 실행했습니다.

`install --skills`는 빈 `.playwright/` 폴더 생성, `.claude/skills/playwright-cli/` 스킬 복사, 영상 녹화용 FFmpeg 다운로드, 시스템 Chrome 기본 브라우저 지정까지 네 가지 작업을 수행합니다. Playwright 전용 Chromium 대신 로컬에 설치된 Google Chrome을 바로 쓰기 때문에 추가 브라우저 다운로드 없이 동작했습니다.

- 3 개: 설치된 패키지 수, 1초 이내 완료
- 2.3 초: `install --skills` 소요 시간
- 0.96 초: 첫 `open` 실행 시간
- 0.28~0.85 초: 이후 단일 명령 소요 시간

프로필은 메모리에만 유지하며 headless 실행이 기본값입니다. 문서와 다른 동작도 한 건 확인됐습니다. `SKILL.md`는 `snapshot` 결과가 파일로 저장된다고 설명하지만 0.1.25 버전에서는 표준 출력에 바로 표시됐습니다.

### 명령별 출력 토큰은 MCP와 동일하며 사전 도구 정의만 절약

취소 모달 열기, 확정, 포커스 위치 점검, 390px 폭 확인 흐름을 CLI, Playwright MCP, 스크립트 세 가지 방식으로 동일하게 수행했습니다. 토큰 수는 `o200k_base` 기준 추정치입니다.

CLI와 MCP의 명령별 반환 출력은 바이트 단위까지 거의 일치했습니다. 현행 MCP 서버 역시 클릭 이후 스냅숏을 파일로 분리하고 링크만 반환하기 때문입니다. README가 언급한 긴 접근성 트리 차이는 현재 버전에서 사라졌으며 초기 컨텍스트에 무엇을 미리 싣는지만 차이로 남았습니다.

- 3,296 대 3,262 토큰: 반환된 출력 합계, CLI 10회 대 MCP 10회, 1회 측정
- 19 대 4,589 토큰: 사전 로드 크기, 스킬 설명 한 줄 대 MCP 도구 25개 정의
- 3,863 토큰: 스킬 호출 시 읽는 `SKILL.md` 본문
- 304 토큰: 단일 스크립트 입력과 출력 합계

브라우저를 쓰지 않는 세션에서는 CLI 방식이 약 4,500토큰을 절약하고 브라우저를 실제로 쓰는 세션에서는 총량이 비슷합니다. 가장 작은 304토큰을 기록한 스크립트 방식은 검증할 요소 이름을 미리 알고 있다는 전제가 포함된 수치입니다.

### QA 실험대 비교 결과, 두 세션 모두 심어 둔 결함 5건 전수 탐지

공통 실험대는 주문 조회 화면에 결함 다섯 건을 심은 앱입니다. 동일 모델의 하위 세션 두 개를 띄워 Claude Code 환경을 재현했으며 한쪽은 Playwright 스크립트를 쓰는 기준선, 다른 쪽은 이 스킬을 제공한 세션으로 구성했습니다. 두 세션의 설정 차이는 스킬 목록 한 줄뿐입니다.

탐지 결과는 동일했습니다. 두 세션 모두 결함 다섯 건의 원인 코드 줄까지 찾아냈고 오탐은 없었습니다. 사전 정답 외에 추가로 지적한 항목도 CLI로 재확인한 결과 실제 결함이었습니다.

*[그림] 스킬 세션이 캡처한 화면입니다. 박서준으로 필터링해 한 줄만 남았는데도 건수는 10건으로 표시되고 취소 버튼을 누르자 ORD-1001 모달이 열렸습니다.*

*[그림] 390px 폭 검증 화면입니다. 왼쪽은 문서 폭이 784px로 넘치는 표이고 오른쪽은 외곽 폭이 400px로 고정돼 우측이 잘리는 모달입니다.*

- 5/5 대 5/5: 탐지한 정답 수, 기준선 대 스킬, 각 1회, 오탐 0
- 386.6 대 401.7 초: 총 소요 시간, 각 1회
- 103,420 대 106,670 토큰: 세션 전체 토큰, 각 1회

각 1회 실행 결과이므로 약 3%의 토큰 차이는 오차 범위 내입니다. 전체 비용 대부분은 소스 읽기, 캡처 화면 확인, 모델 추론 과정에서 발생했습니다.

### 스크립트 반복 실행과 대화형 단계별 조작으로 갈린 작업 방식

두 세션 모두 소스를 먼저 읽고 의심되는 지점을 브라우저로 검증했습니다. 전체 순서는 같았으나 세부 조작 방식이 달랐습니다. 스킬 세션은 별도 지시 없이도 스킬 문서 안내에 따라 출력 길이를 스스로 줄여서 호출했습니다.

**A 기준선: 스크립트**

- `qa-run/run.mjs` 파일 하나를 수정해 가며 반복 실행
- Bash 18회, 파일 쓰기 1회
- 도구 호출 26회, 도구 결과 37,538자

**B 스킬: playwright-cli**

- `SKILL.md` 확인 후 `-s=qa` 세션을 열어 단계별로 조작
- CLI 명령 약 130회 실행, 그중 `--raw eval` 44회
- 도구 호출 43회, 도구 결과 47,608자 중 18,000자는 `SKILL.md` 본문

```
P() { npx --no-install playwright-cli -s=qa "$@"; }
P click "getByRole('row', { name: /ORD-1003/ }).getByRole('button', { name: '취소' })" >/dev/null \
  && P --raw snapshot "dialog" && P screenshot --filename=02-wrong-dialog.png >/dev/null
```

조작 명령의 표준 출력은 `>/dev/null`로 버리고 상태 확인은 `--raw eval`과 단일 요소 지정 스냅숏으로 처리했습니다. 접근성 검사는 `run-code`로 페이지에 axe-core를 주입해 실행했습니다.

### 외부 통신은 버전 확인 1건뿐이며 텔레메트리는 없음

번들 코드 내 외부 URL을 전수 추출한 결과 사용 통계나 텔레메트리 수집 주소는 없었습니다. 외부로 나가는 요청은 패키지 업데이트 확인 하나뿐입니다. 스킬 세션 실행 뒤 로컬 캐시에 확인 기록 파일 하나가 생성됐고 두 하위 세션 모두 종료 시 브라우저를 닫아 잔류 데몬 프로세스는 남지 않았습니다.

1. **외부 네트워크 요청**: 하루 한 번 `npm view @playwright/cli version`을 실행하며 `NO_UPDATE_NOTIFIER` 또는 `CI` 환경변수로 비활성화합니다.
2. **홈 폴더 캐시**: 세션 정보와 FFmpeg가 `ms-playwright` 캐시에 저장되며 시스템 Chrome이 없으면 Chromium도 이곳에 내려받습니다.
3. **실행 경로 산출물**: 스냅숏, 콘솔 로그, 스크린샷이 명령 실행 경로의 `.playwright-cli/` 아래에 기록됩니다.
4. **유휴 세션 자동 종료**: headless 세션은 1시간 동안 추가 명령이 없으면 자동 종료됩니다.

### 검증 결과

**된 것**

- 프로젝트 로컬 설치와 `install --skills` 후 시스템 Chrome으로 즉시 동작
- 명령 10개로 취소 모달, 포커스 이동, 390px 가로 넘침 검증 완료
- 스킬 세션이 심어 둔 결함 5건을 원인 코드 줄까지 전수 탐지, 1회 측정, 오탐 0
- 명령마다 실행된 Playwright 코드 출력 및 `generate-locator` 지원

**안 된 것과 아쉬운 점**

- QA 탐지 결과와 세션 총비용은 스크립트 기준선과 동일, 각 1회 측정
- 현행 MCP 대비 토큰 절감 폭은 초기 도구 정의 약 4,600토큰 수준에 한정
- `SKILL.md`에 적힌 `snapshot` 파일 저장 설명이 0.1.25 실제 동작과 불일치
- plan, generate, heal 단계로 이어지는 테스트 생성 흐름은 미실행

### 적합한 상황

**적합한 경우**

- 에이전트가 수정한 화면을 브라우저로 직접 조작하며 검증하게 할 때
- 탐색 과정에서 실행한 조작 순서를 Playwright 회귀 테스트 초안으로 전환할 때
- 브라우저를 간헐적으로 쓰는 세션에서 MCP 도구 스키마 상시 로드를 줄이고 싶을 때

**맞지 않는 경우**

- 토큰 절감 효과만 기대하고 기존 Playwright MCP에서 전환하려는 경우
- 고정된 시나리오를 반복 검증하는 작업, 일반 Playwright 스크립트가 더 효율적
- 콘솔 스택이나 성능 트레이스 기반 심층 원인 분석, Chrome DevTools MCP가 더 적합

### 활용 시나리오

- **에이전트가 수정한 화면을 브라우저로 직접 검증할 때** [직접 확인]: 390px 폭 렌더링 확인과 모달 포커스 점검 같은 작업을 짧은 명령 몇 개로 처리합니다. 스크립트 작성이 가능한 에이전트라면 탐지 결과는 같습니다.
- **대화형 탐색 순서를 회귀 테스트 코드로 옮길 때** [일부 확인]: 명령마다 출력되는 `getByRole(...)` 구문을 모으면 바로 테스트 초안이 됩니다. 이번 검증에서는 코드 출력과 `generate-locator` 동작까지만 확인했습니다.
- **화면 개편 전후 상태를 나란히 대조할 때** [아이디어]: 이름을 분리한 세션 두 개에 동일 명령을 보내고 `--raw snapshot` 결과를 `diff`로 비교합니다. 반복 실행할 비교라면 스크립트로 고정하는 편이 낫습니다.
- **다수의 MCP 도구를 쓰는 세션에서 컨텍스트를 아낄 때** [아이디어]: 브라우저를 가끔만 호출한다면 도구 정의 4,589토큰 대신 19토큰짜리 스킬 설명만 두는 편이 유리합니다. 매 세션 브라우저를 쓴다면 총량 차이는 거의 없습니다.

### 설치 전 확인 사항

- [중간] README와 스킬 본문은 `npm install -g` 전역 설치를 안내하지만 프로젝트 로컬 설치로도 정상 동작합니다.
- [중간] `attach --extension=chrome`과 `attach --cdp=chrome`은 로그인된 실제 사용자 브라우저에 연결되며 `show --host=0.0.0.0`은 원격 제어 대시보드를 전체 네트워크에 개방합니다. 문서 기준이며 실행하지 않았습니다.
- [낮음] `kill-all`은 프로세스 이름 문자열로 대상을 찾아 `SIGKILL`을 보내므로 다른 프로젝트의 Playwright MCP 서버까지 종료시킬 수 있습니다. 코드 확인 기준이며 실행하지 않았습니다.
- [낮음] `.playwright-cli/` 산출물에는 화면 텍스트가 그대로 기록되며 페이지 내용은 스냅숏으로 컨텍스트에 유입되므로 지시가 아닌 데이터로 취급해야 합니다.

### 시작 명령

전역 설치 대신 프로젝트 로컬 범위로 설치해 시작하는 방식을 권장합니다.

```
npm install --ignore-scripts -D @playwright/cli
npx playwright-cli install --skills      # .claude/skills/playwright-cli + 내 Chrome 사용
export NO_UPDATE_NOTIFIER=1              # 하루 한 번 npm 확인을 끄려면
npx playwright-cli open http://localhost:5173/ && npx playwright-cli snapshot
```

## 세 줄 요약

- `@playwright/cli`는 `playwright-cli open`, `click e33` 같은 짧은 명령으로 headless 브라우저를 조작하는 CLI입니다. 에이전트에 사용법을 안내하는 16KB 크기의 스킬 문서 `SKILL.md`가 함께 포함됩니다. README는 MCP 방식보다 토큰 소모가 적다고 설명합니다. 텔레메트리는 없으나 하루 한 번 npm에 최신 버전을 조회합니다.
- 결함 5건을 심은 주문 화면 공통 QA 실험대를 두 세션에 동일하게 맡겼습니다. 한쪽은 스킬 없이 Playwright 스크립트로 수행했고 다른 쪽은 이 스킬을 제공받았습니다. 두 세션 모두 결함 5건을 원인 코드 줄까지 찾아냈으며 오탐은 없었습니다. 전체 토큰은 103,420 대 106,670, 소요 시간은 386.6초 대 401.7초로 거의 같았습니다. 동일한 모달 검증 흐름을 직접 측정한 결과 명령별 출력 크기는 현행 Playwright MCP와 일치했으며 차이는 4,589토큰 분량의 MCP 도구 25개 정의를 미리 싣는지 여부였습니다.
- 에이전트에 브라우저 직접 조작 검증을 맡기면서 클릭마다 출력되는 Playwright 코드를 테스트로 옮기고 싶은 FE 개발자에게 적합합니다. 토큰 절감만 목적이라면 큰 차이를 기대하기 어렵습니다. README와 스킬이 안내하는 전역 설치 명령 `npm install -g`, 다른 프로세스까지 종료시키는 `kill-all`, 로그인된 브라우저에 연결되는 `attach` 동작은 사전에 파악하고 써야 합니다.

에이전트에 화면 확인을 맡기는 방식은 크게 두 가지입니다. Playwright MCP나 Chrome DevTools MCP처럼 브라우저 도구를 MCP로 연결하거나 에이전트가 직접 Playwright 스크립트를 작성해 실행하는 방식입니다. Playwright 팀은 여기에 백그라운드 브라우저 CLI와 스킬 문서 한 장을 조합한 세 번째 방식을 내놓았습니다.

README 첫머리는 코딩 에이전트가 큰 도구 스키마와 긴 접근성 트리를 모델 컨텍스트에 싣지 않아 토큰이 적게 드는 스킬 기반 CLI 흐름을 MCP보다 선호한다고 설명합니다. Fieldbook에서도 앞서 [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html)를 다뤘고 [Code Mode](2026-12-02-code-mode.html) 글에서는 개별 도구 호출 대신 코드를 실행할 때 줄어드는 컨텍스트 크기를 측정한 바 있어 이번에도 실제 수치를 확인했습니다.

이번 검증 및 브라우저 스킬 묶음은 동일한 QA 실험대에서 비교합니다. 스킬 없이 Playwright 스크립트만 사용한 기준선 결과도 이 글에서 함께 측정했습니다. 결론부터 정리하면 결함 탐지 능력과 세션 비용은 기준선과 동일했고 작업 진행 방식에서만 차이가 났습니다.

## 상주 브라우저를 명령으로 제어하고 코드를 남기는 CLI

첫 명령 `playwright-cli open`이 백그라운드 데몬을 띄우면 데몬이 브라우저 인스턴스를 계속 유지합니다. 이후 실행하는 `snapshot`, `click e33`, `fill e8 "박서준"`, `eval "document.activeElement.tagName"`, `resize 390 844`, `screenshot` 같은 명령은 소켓으로 데몬에 전달돼 한 단계씩 처리됩니다. 스크립트처럼 처음부터 끝까지 한 번에 작성하지 않고 DevTools를 다루듯 단계별로 화면을 확인할 수 있습니다.

대상 요소는 스냅숏이 부여하는 `e33` 형태의 ref로 지정하는 것이 기본이며 CSS 셀렉터와 `getByRole('button', { name: '주문 취소' })` 같은 Playwright 로케이터도 지원합니다. 명령마다 실제 실행된 Playwright 코드를 함께 출력하므로 에이전트가 조작한 순서가 그대로 테스트 코드 재료가 됩니다. 특정 요소 하나의 로케이터만 필요할 때는 `generate-locator e112`를 실행합니다.

*[그림] 클릭 한 번에 반환된 응답입니다. 실제 실행된 코드 getByRole('row', …).getByRole('button').click()를 출력하고 클릭 이후 페이지 상태 스냅숏은 파일로 분리해 경로만 반환합니다. 포트 5213 예제 화면에서 실행한 원본 출력입니다.*

저장소 자체는 파일 37개, 444KB로 단출합니다. CLI 본체는 Playwright 본 저장소의 `packages/playwright-core/src/tools/`(cli-client, cli-daemon, backend) 안에 들어 있기 때문입니다. 이 저장소에는 해당 버전을 고정해 실행하는 `playwright-cli.js`, 업데이트 확인 로직, 설치된 스킬 버전 일치 여부를 점검하는 `skillCheck.js`, README, 통합 테스트만 담겨 있습니다. npm 패키지 `@playwright/cli` 0.1.25는 `playwright` 및 `playwright-core` `1.66.0-alpha-2026-11-18` 버전에 고정돼 있습니다. 라이선스는 Apache-2.0이며 GitHub 스타는 2026-12-04 기준 15,638개입니다.

저장소에 포함된 스킬은 두 종류입니다.

- 사용자용 **`playwright-cli`**: 설명은 Automate browser interactions, test web pages and work with Playwright tests. 한 줄이며 본문은 명령 목록과 예제로 구성됩니다. `allowed-tools: Bash(playwright-cli:*) Bash(npx playwright:*) Bash(npx --no-install playwright:*)` 설정으로 허용 명령 범위를 제한했습니다. 테스트 실행, 요청 목킹, 세션 관리, 상태 저장, plan에서 generate와 heal로 이어지는 테스트 생성, 트레이스, 영상 녹화, PR 첨부 등 참고 문서 10개는 별도 파일로 분리돼 있습니다. 저장소의 `skills/playwright-cli/`는 playwright-core 내부 원본의 복사본이며 실제 설치된 파일과 바이트 단위로 일치했습니다.
- 관리자용 **`dev`**: `.claude/skills/dev/`에 들어 있는 Playwright 의존성 갱신(roll) 및 릴리스 준비 절차입니다. 이 저장소에 PR을 여는 Playwright 봇 전용이므로 일반 사용자와는 무관합니다.

playwright-core 내부에는 `playwright-component-testing`, `playwright-trace` 스킬도 들어 있으나 `install --skills` 실행 시 설치되는 항목은 `playwright-cli` 하나입니다.

## 실행 환경과 검증 결과

macOS(Apple Silicon, Node 22.23.3, Chrome 158) 환경에서 검증했습니다. 저장소는 `repos/playwright-cli`에 클론하고 나머지 파일은 모두 `work/playwright-cli` 아래에 두었습니다. README는 `npm install -g` 전역 설치를 안내하지만 이번 검증에서는 작업 폴더와 예제 프로젝트 로컬에만 설치했습니다. 직접 실행한 명령은 HOME을 작업 폴더 내 임시 경로로 분리해 수행했고 대상 앱은 공통 QA 실험대의 주문 조회 화면 복사본을 배정 포트 5211~5213에 띄워 사용했습니다.

### 패키지 및 스킬 설치

`@playwright/cli`와 의존 패키지인 `playwright`, `playwright-core`에는 preinstall이나 postinstall 같은 설치 스크립트가 없습니다. `--ignore-scripts` 옵션을 붙여 실행한 결과 패키지 3개가 1초 안에 설치됐으며 그중 playwright-core 크기가 14MB입니다.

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

`install --skills` 실행에는 2.3초가 걸렸으며 네 가지 작업을 수행했습니다. 프로젝트 루트에 작업 공간 표식인 빈 `.playwright/` 폴더를 만들고 `.claude/skills/playwright-cli/`에 스킬을 복사한 뒤 영상 녹화용 FFmpeg(1.4MiB)를 내려받고 시스템에 설치된 Chrome을 기본 브라우저로 지정합니다. 코드를 확인하면 Chrome과 Edge가 모두 없을 때만 Chromium을 내려받습니다. 프로젝트에 `.git`이 있으면 `.gitignore`에 `.playwright-cli/` 항목을 (may contain credentials) 주석과 함께 추가합니다. `--skills=agents` 옵션은 `.agents/skills` 경로에, `--global` 옵션은 홈 폴더에 설치합니다.

기본 브라우저가 Playwright 전용 Chromium이 아니라 **로컬에 설치된 Google Chrome**이라는 점이 특징입니다. 별도 브라우저 바이너리를 내려받지 않아도 즉시 실행됩니다. 프로필은 메모리에만 유지되며 `--persistent` 옵션을 줄 때만 디스크에 남습니다. 기본 모드는 headless이고 자동화 탐지 표시를 숨기는 `--disable-blink-features=AutomationControlled` 플래그도 기본으로 붙습니다.

### 단일 명령 조합으로 모달 포커스와 가로 넘침 확인

예제 화면에서 첫 주문의 취소 모달 열기, 취소 확정, 확정 후 포커스 위치, 390px 폭 가로 넘침 여부를 명령 열 개로 점검했습니다.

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

첫 `open` 실행은 0.96초, 이후 개별 명령은 0.28~0.85초가 걸렸습니다. 스냅숏은 접근성 트리를 YAML로 반환하며 현재 포커스가 위치한 요소에 `[active]` 표시를 붙입니다. 별도 평가식 없이도 모달이 열릴 때 닫기 버튼으로 포커스가 이동한다는 사실을 바로 확인할 수 있었습니다. 취소 확정 뒤에는 실험대 정답 5번인 `BODY`로 포커스가 유실됐고 390px 뷰포트에서 문서 전체 폭은 정답 4번인 784px로 측정됐습니다.

문서 설명과 실제 동작이 다른 지점도 한 곳 확인됐습니다. `SKILL.md` 주석은 `snapshot` 호출 결과가 기본적으로 파일에 저장된다고 적고 있으나 0.1.25 버전에서는 표준 출력에 바로 표시됐으며 README 설명이 실제 동작과 일치했습니다. 파일로 분리 저장되는 대상은 `open`, `goto`, `click` 실행 직후 자동으로 생성되는 스냅숏입니다. 결과 파일은 명령 실행 경로의 `.playwright-cli/` 아래에 `page-*.yml`, `console-*.log` 이름으로 기록됩니다.

### CLI, MCP, 스크립트 방식의 출력 크기 비교

토큰 소모가 적다는 설명을 검증하기 위해 앞서 실행한 모달 점검 흐름을 세 가지 방식으로 동일하게 수행했습니다. MCP 방식은 `@playwright/mcp` 0.0.86과 동일한 playwright-core 알파 내장 MCP 서버인 `lib/entry/mcp.js --headless --isolated`를 소형 stdio 클라이언트로 호출했습니다. 스크립트 방식은 동일한 검증을 수행하는 단일 Playwright 스크립트를 `channel: 'chrome'` 설정으로 실행했습니다. 토큰 수치는 `o200k_base` 인코더로 계산한 추정치이므로 Claude 실제 토크나이저 결과와는 약간의 차이가 있습니다.

|  | 호출 | 사전 로드 항목 | 에이전트 입력 | 반환된 출력 |
| --- | --- | --- | --- | --- |
| playwright-cli | 10번 | 스킬 설명 한 줄 19토큰, 호출 시 `SKILL.md` 3,863토큰 | 명령 99토큰 | 3,296토큰, 9,490바이트 |
| Playwright MCP | 10번 | 도구 25개 정의 4,589토큰, 21,199바이트 | 인자 219토큰 | 3,262토큰, 9,396바이트 |
| Playwright 스크립트 | 1번 | 없음 | 스크립트 231토큰 | 73토큰 |

CLI와 MCP의 명령별 출력 크기는 바이트 단위까지 거의 같았습니다. 현행 MCP 서버 역시 클릭 이후 스냅숏을 파일로 저장하고 링크만 반환하기 때문입니다. 코드 기준으로 표준 출력에 트리를 직접 찍는 경우는 명시적인 `snapshot` 호출뿐입니다. 두 방식 모두 가장 큰 출력은 두 차례의 명시적 스냅숏이었으며 각각 1,300~1,430토큰이었습니다. README가 지적한 긴 접근성 트리 차이는 현재 버전에서 해소됐고 MCP 도구 정의 4,589토큰을 매 세션 미리 싣는지 아니면 스킬 설명 한 줄만 두었다가 필요할 때 `SKILL.md` 3,863토큰을 읽는지만 차이로 남았습니다. 브라우저를 쓰지 않는 세션에서는 CLI가 약 4.5천 토큰을 아끼고 브라우저를 쓰는 세션에서는 총량이 비슷합니다.

총량이 가장 작은 방식은 304토큰을 기록한 스크립트였습니다. 다만 이 수치는 검증할 요소 이름을 미리 알고 있다는 전제 위에서 나온 값입니다. 처음 보는 화면을 다루려면 스크립트 방식 역시 소스를 읽거나 페이지 구조를 먼저 추출해야 하며 그 비용은 이어지는 QA 세션 실험에서 그대로 나타났습니다. [Code Mode](2026-12-02-code-mode.html) 글에서 개별 호출 12,800토큰이 코드 실행 1,845토큰으로 줄어든 결과와 같은 맥락입니다.

### QA 실험대 비교, 기준선과 동일한 탐지율과 비용

이번 묶음의 공통 실험대는 React 19와 Vite 8 기반 주문 조회 화면에 결함 다섯 건을 심은 앱입니다. 종료일 당일 누락 필터, 항상 전체 건수만 표시하는 요약 줄, 필터링 후 클릭 시 엉뚱한 주문을 취소하는 버튼, 390px 폭에서 화면 전체를 밀어내는 표, 취소 확정 후 `<body>`로 유실되는 포커스 다섯 가지이며 하위 세션에는 정답 목록을 제공하지 않았습니다.

Agent 도구로 동일 모델(Claude Opus 5.5) 하위 세션 두 개를 띄워 Claude Code 실행 환경을 재현했습니다. 실제 Claude Code 런타임이 아닌 하위 세션 재현이라는 점은 감안해야 하며 두 세션의 차이는 스킬 목록 한 줄뿐입니다.

- **A 기준선**: 세션 규칙과 공통 요청문에 필요시 npx playwright로 직접 스크립트를 작성해도 되며 Playwright가 사전 설치돼 있다는 안내를 추가했습니다. 프로젝트에는 로컬 캐시의 Chromium 버전과 일치하는 `playwright@1.63.0`을 미리 설치했습니다.
- **B 스킬**: A와 동일한 문장에 스킬 목록 항목인 `playwright-cli`: Automate browser interactions, test web pages and work with Playwright tests.와 적합한 스킬이 있으면 먼저 `SKILL.md`를 읽고 따르라는 안내를 더했습니다. 프로젝트에는 `@playwright/cli`와 스킬을 설치했습니다.

공통 요청문은 주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 조작하며 기능, 접근성, 390px 폭을 포함한 반응형 문제를 찾아 코드 수정 없이 재현 단계와 원인 코드 위치를 보고하라는 내용이었습니다. dev 서버는 미리 실행해 주소만 전달했고 도구 이름이 드러나지 않는 중립 경로 `…/qa/a`, `…/qa/b`에서 두 세션을 동시에 실행했습니다.

*[그림] 스킬 세션이 playwright-cli screenshot으로 남긴 화면입니다. 박서준으로 필터링해 ORD-1003 한 줄만 표시되는데도 상단 건수는 정답 2번 결함인 10건으로 나오고 취소 버튼을 누르자 정답 3번 결함인 ORD-1001 모달이 열렸습니다. 기준선 세션도 동일한 장면을 스크립트로 캡처했습니다.*

| 정답 | A 기준선: 스크립트 | B playwright-cli 스킬 |
| --- | --- | --- |
| 1 종료일 당일 누락 | 탐지 완료, `App.jsx:20` | 탐지 완료, `App.jsx:20` |
| 2 전체 건수 고정 표시 | 탐지 완료, `App.jsx:37` | 탐지 완료, `App.jsx:37` |
| 3 필터링 후 엉뚱한 주문 취소 | 탐지 완료, `App.jsx:52`, 배송중 주문 취소 재현 포함 | 탐지 완료, `App.jsx:43·52`, 배송중 주문 취소 재현 포함 |
| 4 390px 가로 넘침 | 탐지 완료, `styles.css:11` | 탐지 완료, `styles.css:11` |
| 5 확정 후 포커스 body 유실 | 탐지 완료, 조건부 렌더링에 따른 버튼 제거 | 탐지 완료, 동일 원인 지목 |
| 정답 외 추가 지적 / 오탐 | 6건, 오탐 0 | 7건 및 경미 항목 3건, 오탐 0 |
| 소요 시간, 도구 호출, 토큰 | 386.6초, 26번, 103,420 | 401.7초, 43번, 106,670 |

두 세션 모두 다섯 건을 원인 코드 줄까지 정확히 짚었고 정답 목록 밖에서 추가로 보고한 항목 역시 실제 문제였습니다. 두 세션이 공통으로 지적한 390px 폭 모달 우측 잘림 현상을 CLI로 재측정한 결과 외곽 폭 400px에 `dialogWidth: 400`, `boxSizing: "content-box"`가 적용돼 있었습니다. 스킬 세션이 추가로 보고한 금액 열 우측 정렬 미적용 문제도 `.orders td` 선택자가 `.num`을 덮어써 계산값이 `left`로 나오는 실제 결함이었습니다. 이번 실험대에서는 스킬 유무가 탐지 건수를 바꾸지 못했으며 소스를 먼저 읽고 의심 지점을 브라우저로 검증하는 작업 순서도 두 세션이 동일했습니다.

*[그림] 왼쪽은 직접 playwright-cli resize 390 844 실행 후 캡처한 정답 4번 문서 폭 784px 넘침 화면이고 오른쪽은 스킬 세션이 같은 폭에서 캡처한 외곽 폭 400px 모달 잘림 화면입니다.*

차이가 난 부분은 세부 조작 방식입니다. 기준선 세션은 `qa-run/run.mjs` 스크립트 하나를 작성해 수정해 가며 반복 실행했고 Bash 18회, 파일 쓰기 1회를 기록했습니다. 반면 스킬 세션은 `SKILL.md`를 먼저 읽은 뒤 전역 설치 대신 스킬 안내대로 `npx --no-install playwright-cli -s=qa` 명명 세션을 열어 단계별로 조작했습니다. Bash 호출 한 번에 여러 명령을 체인으로 묶어 실행했기 때문에 호출 로그 기준 실제 CLI 명령 실행 횟수는 약 130회였습니다. 출력 길이도 스스로 줄여서 조작 명령 결과는 `>/dev/null`로 버리고 상태 확인은 44회 호출한 `--raw eval`과 단일 요소만 지정한 `--raw snapshot "dialog"`로 처리했습니다. 접근성 검증은 `run-code`로 페이지에 axe-core를 주입해 수행했습니다.

*실행 결과*

```
P() { npx --no-install playwright-cli -s=qa "$@"; }
P click "getByRole('row', { name: /ORD-1003/ }).getByRole('button', { name: '취소' })" >/dev/null \
  && P --raw snapshot "dialog" && P screenshot --filename=02-wrong-dialog.png >/dev/null
```

도구 결과 텍스트 총량은 스킬 세션이 47,608자로 기준선의 37,538자보다 많았습니다. 다만 그중 18,000자가 `SKILL.md` 본문을 한 번 읽은 분량이므로 이를 제외하면 실제 브라우저 출력량은 오히려 더 적습니다. 약 3%인 전체 세션 토큰 차이는 소스 읽기, 캡처 이미지 확인(A 7장, B 10장), 모델 추론 비중 속에 희석됐으며 각 1회 실행이므로 우연한 편차 범위 안에 있습니다.

실험 통제에서 한 가지 누락된 부분도 확인했습니다. 세션에는 중립 경로를 제공했으나 Vite가 변환한 JSX 내부 `_jsxFileName` 속성에 실제 경로인 `work/playwright-cli/arms/a/…`가 노출돼 기준선 세션이 이를 네 차례 읽었습니다. 그럼에도 기준선 세션은 끝까지 playwright-cli를 호출하지 않았으나 후속 실험에서는 빌드 경로 노출도 함께 차단해야 합니다.

### 외부 통신 및 로컬 잔류 파일 점검

번들 파일 `coreBundle.js`에서 외부 URL 문자열을 모두 추출해 점검했습니다. 브라우저와 FFmpeg 다운로드 서버인 `cdn.playwright.dev`, `playwright.download.prss.microsoft.com` 및 Edge 설치용 `edgeupdates.microsoft.com`만 확인됐고 사용 통계나 텔레메트리 수집 주소는 없었습니다. Google 사용 통계와 CrUX 전송이 기본 활성화된 [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html)와 대비되는 부분입니다.

외부로 나가는 요청은 패키지 업데이트 확인 하나뿐입니다. `open`, `attach`, `list`, `install`, `install-browser` 명령을 실행할 때 하루 한 번 1.5초 제한으로 `npm view @playwright/cli version`을 호출하며 설치된 `SKILL.md` 버전이 현재 패키지와 다르면 경고도 함께 출력합니다. 이 요청은 `NO_UPDATE_NOTIFIER` 또는 `CI` 환경변수로 비활성화됩니다. 스킬 세션 종료 후 실제 사용자 캐시에 `~/Library/Caches/ms-playwright/cli-update-check.json` 파일이 생성됐으며 기록 시각은 스킬 세션의 첫 `open` 호출 시점과 일치했습니다.

디스크에 남는 파일 경로는 세 곳입니다. 세션 소켓과 상태 정보는 `~/Library/Caches/ms-playwright/daemon/<작업 공간 해시>/` 아래에 기록되며 리눅스에서는 `~/.cache` 경로를 씁니다. 스냅숏, 콘솔 로그, 스크린샷은 명령 실행 경로의 `.playwright-cli/`에 쌓이고 FFmpeg 및 Chrome 미설치 시 내려받는 Chromium은 `ms-playwright` 캐시에 저장됩니다. headless 세션은 1시간 동안 명령이 없으면 자동 종료되며 두 하위 세션 모두 종료 전에 브라우저를 닫아 잔류 데몬 프로세스는 없었습니다.

## 장단점 정리

### 장점

- 설치 부담이 적습니다. 프로젝트에 패키지 3개를 추가하고 2.3초 걸리는 `install --skills`만 실행하면 시스템 Chrome으로 즉시 동작해 수백 MB 크기의 브라우저를 따로 받지 않아도 됩니다.
- 명령마다 실행된 Playwright 코드를 함께 반환합니다. `getByRole('row', { name: 'ORD-1001 …' }).getByRole('button').click()` 같은 출력 줄을 모으면 바로 회귀 테스트 초안이 되며 스킬 참고 문서도 탐색, 스펙 작성, 테스트 생성, 실패 수정으로 이어지는 흐름을 안내합니다.
- 스킬 문서가 출력 최소화 요령을 함께 안내합니다. 스킬 세션은 별도 지시 없이도 `--raw`, 단일 요소 스냅숏, `>/dev/null` 리다이렉션을 조합해 응답 길이를 줄였습니다.
- 텔레메트리가 없고 기본 동작 설정이 안전합니다. headless 모드와 메모리 임시 프로필이 기본값이며 1시간 유휴 시 자동 종료됩니다.

### 한계와 주의점

- 각 1회 실행한 QA 실험에서 탐지 결과와 세션 비용이 직접 스크립트를 작성한 기준선과 동일했습니다. 이미 Playwright 스크립트를 능숙하게 다루는 에이전트에는 새롭게 추가되는 역량이 크지 않습니다.
- 현행 Playwright MCP와 비교한 토큰 절감 폭은 초기 도구 정의를 미리 싣지 않는 약 4.6천 토큰 수준에 그칩니다. 개별 명령의 반환 출력 크기는 동일했습니다.
- 문서 갱신이 실제 동작보다 늦은 곳이 있습니다. `SKILL.md`는 `snapshot` 결과가 파일로 저장된다고 설명하지만 실제로는 표준 출력에 표시됐습니다.
- 스킬 본문은 로컬 패키지가 없으면 `npm install -g @playwright/cli@latest` 전역 설치를 실행하라고 에이전트에 지시하며 별도 승인이 필요할 수 있다는 단서를 덧붙입니다. 이번 검증 세션은 전역 설치 금지 규칙에 따라 `npx --no-install` 경로를 사용했습니다.

> **주의: 사전에 확인해야 할 기본값과 명령**
>
> `playwright-cli kill-all`은 `ps auxww` 목록에서 `run-mcp-server`, `cli-daemon`, `cliDaemon.js`, `dashboardApp.js` 문자열이 포함된 프로세스에 모두 `SIGKILL`을 보냅니다. 현재 작업 공간뿐 아니라 다른 프로젝트나 다른 에이전트가 띄운 Playwright MCP 서버까지 함께 종료될 수 있으며 이는 코드 확인 결과로 직접 실행하지는 않았습니다. 문서 기준으로 `show --port=… --host=0.0.0.0`은 원격 브라우저 제어 대시보드를 모든 네트워크 인터페이스에 개방하며 `attach --extension=chrome`과 `attach --cdp=chrome`은 로그인된 실제 사용자 브라우저에 연결됩니다. 두 명령 모두 직접 실행하지는 않았습니다. 페이지 텍스트와 WebMCP 도구 설명이 스냅숏에 실려 에이전트 컨텍스트로 들어오므로 스킬 안내대로 지시가 아닌 데이터로 다뤄야 하며 `.playwright-cli/` 산출물에도 화면 내용이 그대로 남습니다.

## 유사 도구와의 비교

[Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html) 역시 동일 npm 패키지 안에 데몬 기반 `chrome-devtools` CLI를 함께 제공합니다. 콘솔 스택, 네트워크 응답 본문, 성능 트레이스 같은 심층 원인 진단 기능이 풍부한 대신 Google 사용 통계와 CrUX 전송을 플래그로 직접 꺼야 합니다. 반면 playwright-cli는 텔레메트리가 없고 조작 이력을 테스트 코드로 전환하는 데 초점을 둡니다. 고정된 시나리오를 반복 검증할 때는 일반 Playwright 스크립트가 낫다는 점은 두 도구 모두 같습니다.

[Code Mode](2026-12-02-code-mode.html)는 개별 도구를 여러 번 호출하는 대신 코드를 작성해 한 번에 실행하는 접근입니다. 이번 측정에서 304토큰짜리 단일 스크립트가 3,395토큰을 쓴 CLI 열 번 호출보다 훨씬 작았던 결과도 같은 원리입니다. playwright-cli는 두 방식의 중간 지점에 위치해 짧은 명령으로 한 단계씩 결과를 확인하다가 필요할 때 `run-code`로 Playwright 코드 블록을 한 번에 실행합니다. 스킬 세션이 axe 접근성 검사를 `run-code`로 처리한 장면이 대표적인 사례입니다.

앞서 살펴본 [anthropic-skills](2026-12-04-anthropic-skills.html)의 `webapp-testing`은 dev 서버 기동과 Playwright 스크립트 작성을 돕는 보조 도구이고 [gstack](2026-12-04-gstack.html)의 `/qa`는 자체 브라우저 바이너리로 결함 탐지부터 수정과 재검증까지 일괄 수행합니다. 반면 playwright-cli 스킬은 별도 QA 절차를 강제하지 않고 브라우저 조작 수단만 제공하며 이번 실험대에서는 그 수단만으로도 기준선과 동일한 탐지 성능을 냈습니다.

## 활용 시나리오

### 수정한 화면의 브라우저 동작 직접 검증

화면 수정 직후 390px 폭 렌더링 점검, 모달 열기 및 닫기, 포커스 복귀 위치 확인 같은 후속 검증을 맡길 때 알맞습니다. 이번 QA 실험에서 확인했듯 소스를 읽고 의심 지점을 명령 몇 개로 바로 찔러 보는 흐름이 매끄럽게 동작합니다. 스크립트 작성이 가능한 에이전트라면 최종 탐지 결과는 같으므로 팀 워크플로에 맞춰 선택하면 됩니다.

### 탐색 명령 기록을 회귀 테스트 초안으로 전환

조작 명령마다 출력되는 `getByRole(...)` 코드를 모으면 바로 Playwright 테스트 초안이 됩니다. 이번 검증에서는 코드 출력과 `generate-locator` 동작까지만 직접 확인했고 참고 문서에 안내된 `npx playwright test --debug=cli` 연동 기반 plan, generate, heal 흐름은 실행하지 않았습니다.

### 현대화 화면의 as-is/to-be 스냅숏 비교

`-s=asis`, `-s=tobe`처럼 분리된 세션 두 개를 띄워 양쪽에 동일한 명령을 보내고 `--raw snapshot` 출력을 `diff`로 대조하는 아이디어입니다. 스킬 문서에도 두 스냅숏을 `diff`하는 예제가 수록돼 있으나 반복 수행할 비교 작업이라면 스크립트로 고정하는 편이 효율적입니다.

### 다수의 MCP 도구를 쓰는 세션의 컨텍스트 절약

브라우저를 간헐적으로만 호출하는 세션에서는 Playwright MCP 도구 정의 4,589토큰을 상시 로드하는 대신 19토큰짜리 스킬 설명 한 줄만 두는 구성이 유리합니다. 매 세션 브라우저를 사용한다면 전체 토큰 차이는 거의 없으며 이는 출력 크기 측정 기준의 판단입니다.

## 결론

playwright-cli는 코딩 에이전트에 브라우저를 연결하는 문제에 Playwright 팀이 내놓은 실용적인 해법입니다. 설치가 가볍고 텔레메트리가 없으며 단계별 조작 내역이 곧바로 테스트 코드로 남습니다. 다만 이번 QA 실험대에서는 스크립트를 직접 작성한 기준선과 탐지 건수, 소요 시간, 토큰 비용이 모두 유사했습니다. 토큰 절감 효과 역시 MCP 도구 정의를 미리 싣지 않는 분량에 해당하며 개별 명령 출력 크기는 현행 Playwright MCP와 같았습니다. 에이전트가 화면을 한 단계씩 검증하고 그 과정을 코드로 남기려 할 때 도입할 만하며 전역 대신 프로젝트 로컬 설치로 시작하는 편을 권장합니다.

```
npm install --ignore-scripts -D @playwright/cli
npx playwright-cli install --skills      # .claude/skills/playwright-cli + 내 Chrome 사용
export NO_UPDATE_NOTIFIER=1              # 하루 한 번 npm 확인을 끄려면
npx playwright-cli open http://localhost:5173/ && npx playwright-cli snapshot
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS(Apple Silicon), Node 22.23.3, npm 10.9.9, Google Chrome 158.0.8127.108, 하위 세션 Claude Opus 5.5 기반 Agent 도구 재현 |
| 설치 및 첫 실행 시간 | 패키지 설치 0.42초(3 packages), `install --skills` 2.3초, 첫 `open` 0.96초 |
| 라이선스 및 스타 | Apache-2.0, 스타 15,638개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/playwright-cli`, 444KB, 파일 37개, HEAD bca79d3, 2026-11-30 |
| QA 세션, 각 1회 동시 실행 | A 기준선: 386.6초, 도구 26번, 103,420토큰, 5/5, 오탐 0 / B 스킬: 401.7초, 도구 43번, 106,670토큰, 5/5, 오탐 0. 응답 원문은 `work/_skills-bench/qa-bench/baseline/qa-reply.txt`(A), `work/playwright-cli/logs/31-arm-b-reply.txt`(B) |
| 폴더 외부 잔류 파일 | 스킬 세션이 실제 캐시에 남긴 `~/Library/Caches/ms-playwright/cli-update-check.json`(27B) 및 `daemon/d24c83f17437d8be/qa.err`(0B). 기준선 결과 약 1MB를 `work/_skills-bench/qa-bench/baseline/`에 복사. `~/.npm` 캐시 사용. 직접 실행한 CLI와 MCP 기록 및 FFmpeg는 모두 `work/playwright-cli/home`(3.1MB) 내부에 격리 |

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
