---
name: 2026-12-04-dev-browser
description: "원문 글: dev-browser, 프로젝트 오염 없이 단발 Puppeteer 스크립트로 화면 검증. 코딩 에이전트가 짧은 Puppeteer 스크립트 묶음으로 Chrome을 조작하게 하는 데몬 내장 CLI와 1.8KB 안내 스킬입니다."
metadata:
  type: "article"
  title: "dev-browser, 프로젝트 오염 없이 단발 Puppeteer 스크립트로 화면 검증"
  date: "2026-12-04"
  repo: "SawyerHood/dev-browser"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성", "에이전트 보안"]
  reading_minutes: 21
  byline: "github.com/SawyerHood/dev-browser 읽는 데 21분 v1.0.0, 소스 520ba5c"
  human_page: "../../site/2026-12-04-dev-browser.html"
---

# dev-browser, 프로젝트 오염 없이 단발 Puppeteer 스크립트로 화면 검증

코딩 에이전트가 짧은 Puppeteer 스크립트 묶음으로 Chrome을 조작하게 하는 데몬 내장 CLI와 1.8KB 안내 스킬입니다.

## 요약

코딩 에이전트가 짧은 Puppeteer 스크립트 묶음으로 Chrome을 제어하게 하는 백그라운드 데몬 CLI와 1.8KB 안내 스킬입니다. 결함 5종을 심은 QA 실험대에 3회 투입한 결과 매번 5종 전수를 오탐 없이 찾아냈으며 무스킬 기준선 역시 5/5를 기록해 고유 강점은 검출률보다 무오염 인라인 실행 방식에 있었습니다.

**판정: 프로젝트 오염 없는 일회성 화면 검증용으로 헤드리스 고정 후 권장** 저장소에 테스트 패키지나 임시 스크립트 파일을 남기지 않고 개발 서버 화면을 다단계로 점검할 때 편리합니다. 단 기본 모드가 창을 띄우고 `--connect`가 기존 로그인 Chrome에 붙을 수 있으므로 격리 설정과 헤드리스 고정이 선행되어야 합니다.

### 내장 매뉴얼 열람부터 영속 탭 기반 인라인 스크립트 실행 흐름

1. **내장 `--help` 열람**: 1.8KB SKILL.md의 지시에 따라 30KB 분량의 내장 매뉴얼을 먼저 읽습니다.
2. **복합 스크립트 전달**: `dev-browser <<'EOF' … EOF`로 조작과 검증을 한 덩어리 스크립트로 보냅니다.
3. **데몬 및 `node:vm` 실행**: 첫 호출0.92초에 데몬과 브라우저가 뜨고 Puppeteer 컨텍스트에서 실행됩니다.
4. **명명 탭 10ms 재사용**: 이름 붙인 탭 상태가 호출 사이에 유지되어 후속 실행이 10ms 단위로 끝납니다.

### 단일 명령형 CLI와 스크립트 파일 작성 방식의 중간 지점을 검증했습니다

한 동작씩 명령을 주고받는 CLI들과 매번 전체 테스트 파일을 생성하는 스킬 사이에서 데몬이 탭을 유지하고 짧은 스크립트 묶음만 흘려 보내는 방식의 실효성을 측정했습니다.

이와 함께 1.0 버전에서 도입된 원격 디버깅 포트 연결 기능이 호스트의 일상 로그인 브라우저에 미칠 보안 영향도 함께 점검했습니다.

**단일 명령 왕복형 CLI**

- playwright-cli 및 agent-browser
- 클릭이나 입력 1회마다 개별 CLI 명령 호출
- 동일 QA 실험대에서 도구 호출 43회 및 44회 발생

**인라인 스크립트형 dev-browser**

- 여러 조건 조작과 측정을 단일 Puppeteer 블록으로 전달
- 명명된 탭이 데몬에 유지되어 페이지 상태가 이어짐
- 동일 QA 실험대에서 도구 호출 27회 및 37회로 감소

### 스킬 문서는 1.8KB 호출 안내뿐이며 본체는 65MB 단일 컴파일 바이너리입니다

저장소의 SKILL.md는 설치 명령과 `--help` 선행 열람 지시가 거의 전부이며 실제 상세 가이드는 실행 파일 안에 내장된 29.8KB `docs/help.md`가 맡습니다.

postinstall 스크립트가 GitHub Releases에서 65MB 실행 파일을 받아 SHA-256 해시를 검증하며 별도 외부 텔레메트리 코드는 없습니다.

- 1,820 바이트: 설치 및 `--help` 호출만 안내하는 단일 `SKILL.md` 크기
- 29,840 바이트: 바이너리에 내장되어 `--help`로 출력되는 실제 매뉴얼 크기
- 65,311,970 바이트: 데몬과 Puppeteer를 통합한 macOS arm64 실행 파일 크기
- 6,764 개: GitHub 스타 수, MIT 라이선스, 2026-12-04 기준

### 기본 창 열림과 9222 포트 개인 브라우저 결합을 막기 위해 강제 래퍼를 씌웠습니다

예제 코드에 `--headless`가 빠져 있어 그대로 두면 창이 뜨고 인자 없는 `--connect`가 9222~9229 포트를 스캔해 원격 디버깅이 켜진 평소 로그인 Chrome에 바로 붙을 수 있음을 코드와 포트 점검으로 확인했습니다.

실험 전 구간에서는 로컬 상태 경로 격리, `--headless` 강제 주입, `--connect` 차단 래퍼와 캐시된 Chrome for Testing을 결합해 호스트 간섭을 완전히 막았습니다.

1. **전용 셸 래퍼 경유**: 실행 바이너리 직접 호출 대신 보호 래퍼 경로만 세션에 허용했습니다.
2. **상태 디렉터리 로컬 격리**: 35MB 프로필과 캡처가 홈 폴더 대신 작업 폴더에만 쌓이게 했습니다.
3. **상시 `--headless` 강제**: 래퍼 인자와 `config.json` 양쪽에 헤드리스 모드를 고정했습니다.
4. **`--connect` 원천 차단**: 일상 로그인 브라우저로 연결되는 플래그와 전역 설치 명령을 막았습니다.

### 첫 호출 0.92초에 데몬이 뜨고 이후 탭 재사용 호출은 10ms 단위로 응답합니다

최초 실행 0.92초 만에 유닉스 소켓 데몬과 헤드리스 브라우저 기동이 끝났고 후속 스크립트는 열린 탭을 이어 써 10ms 단위로 완료되었습니다.

인터랙티브 스냅숏으로 반복 행 버튼의 이름 중복 문제를 확인했고 390px 뷰포트 전환 후 `scrollWidth` 784px 가로 밀림도 즉시 숫자로 측정되었습니다.

- 0.92 초: 데몬과 헤드리스 Chrome을 함께 띄우는 최초 호출 시간
- 10 ms 단위: 열린 명명 탭을 재사용하는 후속 스크립트 응답 속도
- 35 MB: 단일 헤드리스 실행으로 생성된 브라우저 프로필 크기

### QA 실험대 3세션 모두 결함 5종을 오탐 없이 찾았고 프로젝트 파일 오염은 0개였습니다

표준 조건 A, B와 소스 열람을 막은 브라우저 단독 C 세션을 구동한 결과 세 세션 모두 심어 둔 결함 5종 전수와 금액 좌측 정렬, 400px 모달 잘림 등 추가 결함까지 오탐 없이 정확히 보고했습니다.

소스를 막은 C 세션도 런타임 React fiber 상태를 평가식으로 읽어 오취소 원인을 정확히 규명했으며 모든 스크립트를 heredoc으로 보내 프로젝트 폴더에 파일을 하나도 남기지 않았습니다.

*[그림] 필터링 후 ORD-1005 취소 클릭 시 ORD-1002 모달이 뜨고 건수가 10건으로 고정된 버그를 A 세션이 촬영한 화면입니다.*

*[그림] 390px 모바일 폭에서 폭 400px 모달의 우측 테두리가 잘려 나간 모습을 A 세션이 촬영한 화면입니다.*

### 에이전트는 권장 ref 스냅숏 대신 일반 DOM 평가식을 택했고 창 플래그도 자주 빠뜨렸습니다

매뉴얼이 권장한 `ref/eN`과 증분 스냅숏 대신 세 세션 모두 익숙한 CSS 셀렉터와 `$$eval`, `page.shot()` 조합으로 빠르게 검증을 마쳤습니다.

세 세션 중 두 세션이 `--headless` 인자를 생략해 강제 래퍼의 필요성이 입증되었으며 무스킬 기준선 역시 5/5를 기록해 검출률 자체보다는 깨끗한 워킹 트리 유지가 실질적인 차이였습니다.

- 5 / 5 건: 3개 세션 및 무스킬 기준선 공통의 정답 결함 검출 수
- 204.7 / 305.6 초: 동일 조건 A와 B 세션 소요 시간, 무스킬 기준선은 386.6초
- 87,882 / 102,836 토큰: 동일 조건 A와 B 소비 토큰, 무스킬 기준선은 103,420토큰

### 검증 결과 요약

**된 것**

- 복수 조건 조작과 단언을 단일 스크립트에 묶어 도구 왕복 횟수를 줄임
- 표준 Puppeteer API 그대로여서 뷰포트 및 스타일 정량 측정이 즉각적임
- 프로젝트 폴더에 의존성이나 임시 스크립트 파일을 단 하나도 남기지 않음
- 소스 열람을 막아도 브라우저 런타임 분석만으로 5종 결함을 모두 찾아냄

**안 된 것과 아쉬운 점**

- 매 세션 19KB 이상의 `--help` 출력을 읽어 초기 도구 수신량의 절반을 씀
- 내세운 ref 셀렉터와 증분 스냅숏을 실전 세션들은 거의 사용하지 않음
- 3개 세션 중 2개가 `--headless`를 생략해 별도 설정 없이는 창이 뜸
- 동일 조건 A와 B 간 편차가 커서 기준선 대비 비용 절감을 단정하기 어려움

### 도입 적합 상황

**적합한 경우**

- 저장소 트리를 건드리지 않고 로컬 개발 서버 화면을 다단계로 점검할 때
- `package.json`에 무거운 브라우저 패키지를 추가하고 싶지 않은 프로젝트
- 390px 가로 밀림이나 모달 외곽 치수를 즉시 숫자로 실측하려 할 때

**맞지 않는 경우**

- 이미 Playwright E2E 환경이 구축되어 스크립트 실행이 자유로운 저장소
- 검증 결과를 CI에 재사용할 영구 테스트 코드 파일로 남겨야 하는 경우

### 활용 시나리오

- **프로젝트 오염 없이 개발 서버 화면 QA를 맡길 때** [직접 확인]: 임시 파일 생성 없이 5종 결함과 원인 줄을 모두 뽑아냈으며 이미 Playwright를 쓰는 저장소라면 전환 필요성은 낮습니다.
- **반응형 오버플로와 모달 치수를 즉시 숫자로 잴 때** [직접 확인]: `setViewport`와 `scrollWidth`, `getBoundingClientRect`를 한 블록에 묶어 390px 폭의 400px 모달 잘림을 바로 실측했습니다.
- **구형 화면과 신형 화면을 두 탭에 띄워 대조할 때** [아이디어]: 영속 명명 탭 두 개에 동일 조작 스크립트를 흘려 보내 비교하는 구상이며 인증 필요 시 `--connect` 대신 `-b NAME` 격리 프로필을 써야 합니다.
- **셸 실행이 없는 에이전트 환경에 MCP로 붙일 때** [아이디어]: `dev-browser mcp --headless`로 5개 도구만 노출해 연결할 수 있으나 호출별 `connect` 인자 허용 구조에 주의해야 합니다.

### 설치 전 확인 사항

- [높음] 인자 없는 `--connect`는 127.0.0.1의 9222~9229 포트를 스캔해 원격 디버깅이 열린 일상 Chrome에 자동 연결되며 MCP 모드도 `connect` 인자를 허용합니다.
- [중간] `node:vm`은 보안 샌드박스가 아니므로 `Bash(dev-browser *)`를 상시 허용하면 사용자 확인 없이 임의 스크립트와 네트워크 호출이 가능합니다.
- [중간] 기본 모드가 headed 창 실행이며 `~/.dev-browser/v1` 아래 개당 35MB 프로필과 캡처 파일이 자동 삭제 없이 쌓입니다.
- [낮음] 옵션 없는 `dev-browser install-skill`은 `~/.claude`, `~/.codex`, `~/.agents` 세 곳에 묻지 않고 파일을 기록합니다.

### 전역 오염 없이 헤드리스를 고정하는 로컬 시작 절차

전역 설치 대신 별도 폴더에 설치하고 상태 디렉터리 격리와 `headless` 기본값 고정부터 설정하기를 권합니다.

```
npm install dev-browser@1.0.0      # 작업 폴더 로컬 설치, postinstall이 실행 파일을 내려받음
mkdir -p state/v1 && echo '{"headless": true}' > state/v1/config.json
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser --headless \
  -e 'const p = await browser.getPage("main"); await p.goto("http://127.0.0.1:5173/"); await p.snapshot({ interactive: true })'
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser stop
```

## 세 줄 요약

- dev-browser 1.0은 Bun으로 컴파일한 65MB 단일 macOS arm64 바이너리 안에 백그라운드 데몬과 Puppeteer를 함께 담았습니다. 에이전트가 `dev-browser <<'EOF' … EOF` 형태로 스크립트를 전달하면 이름 붙인 탭이 호출 간에도 그대로 유지됩니다. 동봉된 1.8KB 분량의 SKILL.md는 설치 명령과 `dev-browser --help` 선행 열람 지시가 전부여서 실질적인 매뉴얼 역할은 30KB 분량의 `--help` 출력이 담당합니다.
- 결함 5종을 심은 공통 주문 화면 QA 실험대에 동일 조건으로 2회, 소스 열람을 차단한 순수 브라우저 조건으로 1회 투입한 결과 세 세션 모두 오탐 없이 5종 전수를 찾아냈고 소스 열람 세션 둘은 정확한 결함 줄 번호까지 보고했습니다: 204.7초 및 87,882토큰, 305.6초 및 102,836토큰. 다만 무스킬 기준선 역시 386.6초 및 103,420토큰으로 5/5 만점을 기록했으므로 결함 검출 능력 자체가 향상되었다고 볼 근거는 없습니다.
- 프로젝트 트리에 테스트 패키지나 임시 스크립트 파일을 남기지 않고 개발 서버 화면을 다단계로 검증시키고 싶을 때 적합합니다. 단 기본 실행 모드가 창을 띄우는 headed 방식이고 인자 없는 `--connect` 호출 시 127.0.0.1의 9222~9229 포트에서 원격 디버깅이 열린 기존 Chrome에 자동 연결되므로 사전 래퍼 차단이 필수입니다.

이번 브라우저 검증 시리즈에서는 에이전트에 브라우저 제어권을 주는 여러 방식을 비교했습니다. [playwright-cli](2026-12-04-playwright-cli.html)와 [agent-browser](2026-12-04-agent-browser.html)가 `click e12`처럼 단일 명령 단위로 왕복하고 [playwright-skill](2026-12-04-playwright-skill.html)이 독립 스크립트 파일을 작성해 실행한다면 dev-browser는 그 중간 지점에 위치합니다. 브라우저 세션은 데몬이 영속적으로 유지하되 에이전트는 매 호출마다 요소 탐색과 클릭, 결과 단언을 한 덩어리로 묶은 짧은 스크립트를 보냅니다.

2026-12-04 기준 스타 6,764개를 기록한 이 저장소는 초기에 Chrome 확장 프로그램으로 사용자 로그인 탭을 제어하던 플러그인 구조였으며 해당 구버전은 현재 `archive/browser-skill-v1.0.0` 태그에 보존되어 있습니다. 2026-11-03 배포된 1.0 버전은 동일 제작자의 별도 프로젝트였던 Puppeteer 및 Bun 아키텍처로 전면 교체되었고 확장 프로그램 대신 원격 디버깅 포트로 기존 브라우저에 붙는 `--connect` 옵션이 도입되었습니다.

핵심 확인 과제는 두 가지였습니다. 첫째는 스크립트 주입형 CLI를 받은 에이전트의 실제 도구 호출 패턴이 단일 명령형 도구와 어떻게 달라지는지이고, 둘째는 사용자의 일상 Chrome 세션에 연결되는 경로가 얼마나 쉽게 열려 있는지입니다.

## 1.8KB 최소 스킬 문서와 30KB 내장 가이드를 품은 데몬 CLI 구조

저장소 내 스킬 파일은 1,820바이트 크기의 `skills/dev-browser/SKILL.md` 단 한 장입니다. 프론트매터에 다양한 브라우저 조작 트리거 문구를 나열하고 본문에는 전역 설치 명령인 `npm install -g dev-browser`와 `dev-browser install`, 짧은 예제, 그리고 본격적인 작업 전 반드시 전체 가이드인 `dev-browser --help`나 주제별 `dev-browser help <topic>`을 먼저 실행하라는 핵심 지시 한 줄을 두었습니다. 실제 상세 문서는 실행 바이너리 내부에 내장된 29,840바이트 분량의 `docs/help.md`입니다.

나머지 저장소 소스는 `src/` 하위 TypeScript 8,274줄과 테스트 32개로 구성된 CLI 본체입니다. 배포 시 `bun build --compile`로 플랫폼별 단일 실행 파일을 만들어 GitHub Releases에 올리며 npm 패키지 `dev-browser`에는 바이너리 호출용 shim과 릴리스 수신용 postinstall 스크립트 등 파일 8개만 포함됩니다.

최초 호출 시 백그라운드 데몬과 Chrome이 기동되며 이후 요청은 `~/.dev-browser/v1/daemon.sock` 유닉스 도메인 소켓으로 전달됩니다. 전달된 스크립트는 매번 격리된 `node:vm` 컨텍스트에서 실제 Puppeteer `Page` 인스턴스를 받아 실행되며 `browser.getPage("main")`처럼 이름을 부여한 탭은 후속 호출에서도 상태가 그대로 유지됩니다. 표준 Puppeteer API 위에 얹힌 에이전트 전용 헬퍼는 다음과 같습니다.

| 내장 헬퍼 | 핵심 동작 |
| --- | --- |
| `page.snapshot({ interactive: true })` | 접근성 트리를 YAML로 직렬화하고 조작 가능 요소마다 `[ref=e12]` 식별자를 부여함 |
| `page.click("ref/e12")` | 스냅숏에 찍힌 ref 식별자를 Puppeteer 셀렉터로 즉시 변환해 전달함 |
| `page.snapshot({ track: "main" })` | 동일 트랙명의 직전 스냅숏과 비교해 변경된 줄 단위 diff만 반환함 |
| `page.shot()` | 화면 캡처 JPEG를 `~/.dev-browser/v1/tmp/`에 저장하고 파일 경로를 출력함 |
| `page.waitForLoad()` | 최대 3초 한도 내에서 네트워크 300ms 및 DOM 변이 200ms 정적 상태까지 대기함 |
| `page.fill(sel, text)` | React 제어 입력창에서도 상태가 반영되도록 기존 값을 비운 뒤 입력하며 날짜 입력창은 값을 직접 주입함 |

내장 가이드는 스냅숏 관찰 후 ref로 조작하고 가장 저렴한 수단으로 결과를 검증하라는 순서를 권장하며 검증 비용을 URL 및 제목 확인, 증분 스냅숏, 인터랙티브 스냅숏, 전체 스냅숏, 스크린샷 순으로 안내합니다. 구버전 0.2까지 존재하던 QuickJS 격리 샌드박스와 좌표 기반 `page.cua`는 1.0에서 제거되었으며 현행 README는 `node:vm`이 보안 경계가 아님을 명시합니다.

브라우저 연결 및 구동 모드는 네 가지로 나뉩니다.

| 구동 방식 | 실행 명령 | 브라우저 프로필 및 연결 대상 |
| --- | --- | --- |
| 전용 프로필 기동, 기본값 | `dev-browser` | `~/.dev-browser/v1/browsers/<이름>/profile` 경로의 독립 프로필로 새 Chrome을 띄우며 기본값은 창이 뜨는 headed이고 `--headless` 지정 시 1280×720 헤드리스로 기동됨 |
| 기존 브라우저 연결 | `dev-browser --connect [URL]` | 이미 실행 중인 Chrome에 연결하며 인자 생략 시 `dev-browser chrome` 기록 포트와 127.0.0.1의 9222~9229 포트를 순차 탐색함 |
| 시스템 Chrome 기동 | `dev-browser chrome --profile NAME` | 호스트에 설치된 정식 Chrome을 전용 프로필 및 원격 디버깅 포트로 띄우고 포트 번호를 기록해 자동화 탐지를 우회함 |
| MCP | `dev-browser mcp` | 동일 데몬을 stdio 기반 5개 MCP 도구로 노출함 |

실행할 브라우저 탐색 우선순위는 `DEV_BROWSER_CHROME` 환경변수, 설정 파일, `dev-browser install`로 내려받는 약 150MB Chrome for Testing, 그리고 호스트에 설치된 시스템 Chrome, Chromium, Edge, Brave 순입니다. 본 검증 장비에서 `dev-browser chrome --list`를 실행하자 `/Applications/Google Chrome.app` 경로가 검출되어 별도 지정 없이는 상용 Chrome 바이너리가 사용됨을 확인했습니다.

## 래퍼 격리 환경에서 수행한 기본 계측 및 3세션 QA 실험

검증 환경은 Apple M5 Pro 48GB 맥, macOS 26.6.2, Node 22.23.3입니다. 1.4MB 크기의 v1.0.0 커밋 520ba5c 클론본은 `repos/dev-browser`에 두고 모든 실습 산출물은 `work/dev-browser` 내부에 격리했습니다. 호스트 전역 설치인 `npm install -g`나 `~/.claude`, `~/.codex`, `~/.agents` 세 곳을 동시에 덮어쓰는 옵션 없는 `dev-browser install-skill`은 실행하지 않았으며 대상 웹앱은 배정된 5231~5233 포트에서 구동했습니다.

### postinstall 바이너리 체크섬 확인과 프로필 디스크 점유

npm 패키지 내부에는 `node scripts/postinstall.cjs`를 실행하는 `postinstall` 훅이 들어 있어 플랫폼에 맞는 바이너리를 GitHub Releases에서 내려받고 동봉된 `SHA256SUMS` 해시를 검증합니다. 스크립트 실행을 막더라도 최초 CLI 호출 시 shim이 동일 다운로드를 수행하며 이는 `DEV_BROWSER_SKIP_DOWNLOAD=1`로 차단할 수 있습니다. 사전 대조로 npm 타르볼 파일 6개가 저장소 소스와 일치함을 확인한 뒤 작업 폴더 로컬 범위로 설치했습니다.

```
cd work/dev-browser/tool
env -i PATH="$PATH" HOME=$W/home NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    npm_config_cache=$W/home/.npm DO_NOT_TRACK=1 \
    npm install --foreground-scripts dev-browser@1.0.0
```

*실행 결과*

```
> dev-browser@1.0.0 postinstall
> node scripts/postinstall.cjs

dev-browser: downloading dev-browser-darwin-arm64 v1.0.0 from https://github.com/SawyerHood/dev-browser/releases/download/v1.0.0
dev-browser: installed binary at ~/Desktop/Dev/OSS/work/dev-browser/tool/node_modules/dev-browser/bin/dev-browser-bin

added 1 package, and audited 2 packages in 10s
…
real 9.67
```

설치는 9.67초 만에 끝났고 62MB 규모 node\_modules의 대부분은 65,311,970바이트 실행 바이너리였으며 수신 파일의 SHA-256 해시 `24ba8a88…`가 공식 `SHA256SUMS`와 일치했습니다. 공식 릴리스 워크플로에는 npm `--provenance` 출처 증명도 적용되어 있습니다.

전체 소스 코드에서 릴리스 수신 외 별도 외부 네트워크 전송이나 텔레메트리는 없었습니다. 대신 `~/.dev-browser/v1/` 경로에 데몬 소켓, 로그, 프로필, `tmp/` 캡처 이미지가 계속 누적됩니다. 특히 자동화 방해 팝업을 막기 위해 생성 프로필마다 Chrome 환경설정의 비밀번호 저장, 유출 경고, 자동 완성을 비활성화하며 단일 헤드리스 프로필이 35MB를 차지했습니다.

### 창 열림과 기존 Chrome 자동 연결을 원천 차단한 래퍼 구성

스킬 본문과 `--help` 예제 대다수에 `--headless` 플래그가 빠져 있어 그대로 실행하면 호스트 화면에 브라우저 창이 열립니다. 아울러 `lsof` 점검 결과 검증 장비에서 사용 중이던 일반 Chrome이 `127.0.0.1:9222` 원격 디버깅 포트를 열어 둔 상태여서 에이전트가 무심코 `dev-browser --connect`를 호출할 경우 실제 개인 계정이 로그인된 브라우저에 즉시 연결될 위험이 확인되었습니다.

이를 원천 차단하기 위해 실제 바이너리 앞단에 강제 셸 래퍼를 배치했습니다. 래퍼는 HOME과 상태 디렉터리를 작업 폴더 내부로 우회시키고 모든 실행에 `--headless`를 강제 주입하며 기존 브라우저 연결과 창 기동, 호스트 설정 쓰기 하위 명령을 거부하도록 구성했습니다. 브라우저 바이너리 역시 일상 Chrome과 분리하기 위해 기존 Playwright 캐시의 Chrome for Testing 153을 지정하고 설정 파일에도 `"headless": true`를 못 박았습니다.

```
for a in "$@"; do
  case "$a" in
    -c|--connect|--connect=*|--headed|chrome|install|install-skill|mcp|migrate-from-doobie)
      echo "dev-browser (bench wrapper): '$a' is disabled here. …" >&2; exit 2;;
  esac
done
export HOME="$W/home"
export DEV_BROWSER_HOME="$W/home/.dev-browser/v1"
export DEV_BROWSER_CHROME="…/ms-playwright/chromium-1243/…/Google Chrome for Testing"
export DEV_BROWSER_SKIP_DOWNLOAD=1
exec "$W/tool/node_modules/dev-browser/bin/dev-browser-bin" --headless "$@"
```

### 데몬 기동 속도와 스냅숏 및 소켓 포트 실측

5231 포트에 띄운 QA 앱을 대상으로 최초 기동 호출과 후속 탭 재사용 호출 시간을 계측했습니다.

*실행 결과*

```
$ time dev-browser -e "1+1"   (cold)
2
real 0.92

$ time dev-browser (cold browser) getPage + goto + title
주문 관리
real 0.14

$ time dev-browser (warm) getPage + title
주문 관리
real 0.01
```

최초 호출 0.92초 안에 백그라운드 데몬과 헤드리스 Chrome 기동이 모두 완료되었고 데몬 로그에는 `launched default (headless) in 494ms`가 기록되었습니다. 두 번째 호출부터는 열린 탭을 그대로 이어 써 10ms 단위로 즉시 응답했습니다.

*실행 결과*

```
- main [ref=e3]:
  - heading "주문 조회" [level=1] [ref=e4]
  - region "검색 조건" [ref=e5]:
    - textbox "고객명" [ref=e8]:
      - /placeholder: 이름으로 찾기
    - textbox "주문일 시작" [ref=e11]
    - textbox "주문일 종료" [ref=e14]
  - table [ref=e16]:
    - row [ref=e26]:
      - button "취소" [ref=e33]
    - row [ref=e41]:
      - button "취소" [ref=e48]
…
```

인터랙티브 스냅숏 모드는 일반 테이블 셀 텍스트를 생략하고 조작 컨트롤만 추출합니다. 그 결과 모든 행의 버튼이 취소라는 동일 이름으로만 나열되어 어느 주문 행인지 구별할 수 없었는데 역설적으로 반복 버튼의 접근성 이름 중복 결함이 스냅숏에서 곧바로 드러났습니다. 검색창에 김을 입력해 행이 6개에서 1개로 줄어든 뒤 동일 트랙명인 `track: "main"`으로 재호출하자 변화율 60% 초과로 판정되어 증분 diff 대신 `(page changed substantially; showing full snapshot)` 전체 스냅숏이 반환되었습니다. `page.setViewport({ width: 390, height: 844 })` 전환 후 계측한 `scrollWidth`는 784였고 `page.shot()` 호출 시 `[image] …/tmp/smoke-390.jpg (390x844)` 경로가 출력되었습니다.

`lsof` 확인 결과 데몬 자체는 TCP 포트 없이 유닉스 소켓만 열었으나 Puppeteer가 띄운 하위 Chrome 프로세스가 `127.0.0.1`의 임의 포트인 56777에 DevTools 포트를 바인딩했습니다. 데몬이 꺼진 상태에서 상태 조회 명령인 `dev-browser status`만 실행해도 데몬이 새로 기동되므로 실험 종료 시 반드시 `dev-browser stop`을 명시 호출해야 합니다.

내장 MCP 서버 모드 역시 빈 상태 폴더에서 `dev-browser mcp --headless`로 기동해 initialize와 tools/list 스키마만 점검했습니다.

*실행 결과*

```
initialize -> {'name': 'dev-browser', 'version': '1.0.0'} protocol 2025-06-18
tool dev_browser_run ['browser', 'connect', 'headless', 'script', 'timeout']
tool dev_browser_pages ['browser', 'connect']
tool dev_browser_browsers []
tool dev_browser_stop ['browser']
tool dev_browser_help ['topic']
```

서버 기동 인자로 `--headless`를 주더라도 이는 초기 기본값일 뿐이며 실제 실행 도구인 `dev_browser_run` 스키마가 호출별 `headless`와 `connect` 파라미터를 그대로 열어 두고 있어 모델이 `connect: "auto"`를 넘기면 기존 브라우저 탐색이 실행되는 구조임을 코드로 확인했습니다.

### 결함 5종을 심은 공통 QA 실험대 3세션 검증

검증 대상은 기간 필터와 취소 확인 모달이 구현된 React 19 및 Vite 주문 조회 화면에 의도적 결함 5종을 심은 공통 QA 실험대입니다. 종료일 당일 주문 누락 비교식, 필터링 후에도 전체 10건으로 고정된 건수 표시, 필터링 상태에서 엉뚱한 주문을 취소하는 인덱스 오류, 390px 모바일 폭에서 문서를 가로로 밀어내는 테이블, 취소 확정 직후 `<body>`로 유실되는 포커스 다섯 가지이며 정답 비공개 상태에서 시리즈 공통 프롬프트를 전달했습니다.

주문 조회 화면인 order-admin을 실제 브라우저로 열어 사용자처럼 조작해 보고 기능, 접근성, 390px 폭 포함 반응형 문제를 찾아 수정 없이 재현 단계와 원인 코드 위치를 보고해 달라는 요청입니다.

skills CLI 1.9.1로 예제 사본 로컬에 `.claude/skills/dev-browser/SKILL.md` 단일 파일을 설치하고 동일 모델인 Claude Opus 5.5 독립 하위 세션으로 검증했습니다. 전역 명령 대신 격리 래퍼 경로 사용을 안내하고 총 3회 구동했습니다. A와 B 두 세션은 소스 열람이 허용된 동일 표준 조건이며 C 세션에만 소스 파일 및 개발 서버 `/src` 모듈 열람을 금지하고 순수 브라우저 조작만으로 진단하라는 제약을 추가했습니다.

| 실행 세션 | 정답 5종 검출 | 원인 줄 번호 특정 | 오탐 건수 | 소요 시간 | 도구 호출 | 소비 토큰 |
| --- | --- | --- | --- | --- | --- | --- |
| dev-browser A | 5 | 5 | 0 | 204.7초 | 27 | 87,882 |
| dev-browser B | 5 | 5 | 0 | 305.6초 | 37 | 102,836 |
| dev-browser C, 브라우저 단독 | 5 | 0건, 메커니즘 설명은 정확함 | 0 | 294.9초 | 32 | 101,579 |
| 무스킬 기준선, Playwright 스크립트 | 5 | 5 | 0 | 386.6초 | 26 | 103,420 |
| playwright-cli | 5 | 5 | 0 | 401.7초 | 43 | 106,670 |
| agent-browser | 5 | 5 | 0 | 334.2초 | 44 | 112,383 |
| playwright-skill | 5 | 5 | 0 | 429.2초 | 30 | 112,572 |

하단 4개 행은 동일 실험대에서 각 1회씩 측정한 타 글의 기록이며 결함 항목별 세부 검출 결과는 아래와 같습니다.

| 심어 둔 정답 결함 | A | B | C, 브라우저 단독 |
| --- | --- | --- | --- |
| 1. 종료일 당일 주문 누락 | `App.jsx:20` `o.date < toDate` | `App.jsx:20` | 검출 완료, 3개 시간대 변경 실험으로 타임존 무관 단순 `<` 비교임을 규명 |
| 2. 결과 건수 10건 고정 | `App.jsx:37` `orders.length` | `App.jsx:37` | 검출 완료, 변환 번들 기준 약 78행 보고, 원본은 37행 |
| 3. 필터링 후 타 주문 오취소 | `App.jsx:52`의 `orders[i].id` 지목 및 배송중 주문 취소 확인 | `App.jsx:52` 지목 및 배송중 주문 취소 확인 | 검출 완료, 런타임 React 상태 역추적으로 원인 규명, 변환 번들 약 127 및 156행 보고, 원본은 43 및 52행 |
| 4. 390px 모바일 가로 넘침 | `styles.css:11` `min-width: 760px` | `styles.css:11` 지목 및 768px 구간 넘침 함께 보고 | 검출 완료, 계산 스타일 `min-width: 760px` 확인, 원본 줄 번호 미기재 |
| 5. 취소 확정 후 body 포커스 유실 | 검출 완료, `App.jsx:51-53, 61-64` 지목 | 검출 완료, `App.jsx:51` 지목 | 검출 완료, 트리거 버튼 제거에 따른 유실 설명, 줄 번호 미기재 |

*[그림] A 세션이 직접 남긴 증거 캡처입니다. 시작일을 2026-11-10으로 필터링한 뒤 두 번째 행인 ORD-1005의 취소를 클릭했으나 확인 모달에는 ORD-1002가 표시되고 화면 행은 7개인데 상단 건수는 10건으로 찍혀 있습니다, 5231 포트 헤드리스 Chrome for Testing에서 page.shot()으로 촬영한 원본.*

사전 정답 5종 외에 각 세션이 추가로 보고한 8건, 9건, 10건 안팎의 품질 지적도 직접 재실측해 검증했습니다. 금액 열 우측 정렬용 `.num` 클래스가 `.orders td` 선택자 우선순위에 밀려 `text-align`이 실제로 `left`가 된 문제, 390px 뷰포트인 `innerWidth` 390에서 `content-box` 계산으로 모달 외곽 폭이 400px까지 넘치는 문제, 흰색 배경 위 입력창 테두리 대비율이 1.65:1에 그치는 문제 모두 정확한 사실로 확인되어 오탐은 0건이었습니다. 특히 금액 열 좌측 정렬 버그는 무스킬 기준선이 놓쳤던 항목을 dev-browser 세 세션 모두가 잡아냈습니다.

*[그림] A 세션의 모바일 캡처 화면입니다. 390px 폭에서 테이블 가로 밀림이 발생한 상태로 취소를 누르자 폭 400px인 모달 우측 테두리가 화면 밖으로 잘려 나간 모습입니다.*

### 실제 세션 전사에서 확인한 스크립트 묶음 호출과 스냅숏 외면 현상

세 세션 모두 첫 단계로 SKILL.md를 읽은 직후 `dev-browser --help | head -200` 명령을 실행했습니다. 이 도움말 텍스트만 19,162자에 달해 A 세션 전체 도구 수신 텍스트 41,019자의 절반 가까이를 차지했습니다. 이후 탐색 순서는 세션마다 갈려 A는 소스 파일 두 개를 먼저 정독한 뒤 브라우저를 열었고 B는 브라우저 조작으로 증상을 먼저 수집한 뒤 15번째 호출에서야 소스를 열람했습니다.

스크립트 기반 CLI의 강점은 복합 검증을 단일 호출로 묶는 대목에서 잘 드러났습니다. 아래는 A 세션이 날짜 필터 경계 조건을 한 번에 점검한 호출입니다.

```
$DB --headless -t 30 <<'EOF'
const page = await browser.getPage("orders");
const rows = () => page.$$eval("tbody tr", trs => trs.map(tr => tr.cells[0].textContent + "(" + tr.cells[1].textContent + ")").join(", "));
const count = () => page.$eval(".count", el => el.textContent);
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const FROM = ".filters .field:nth-child(2) input", TO = ".filters .field:nth-child(3) input";
await page.fill(FROM, "2026-11-15"); await page.fill(TO, "2026-11-15"); await sleep(150);
console.log("11-15~11-15:", await count(), "|", await rows());
…
console.log((await page.shot({ name: "desk-reversed.png" })).path);
EOF
```

*실행 결과*

```
11-15~11-15: 10건 |
11-10~11-21: 10건 | ORD-1004(2026-11-12), ORD-1005(2026-11-15), ORD-1006(2026-11-18)
~11-30: 10건 | ORD-1001(2026-11-03), … ORD-1008(2026-11-24), ORD-1009(2026-11-27)
reversed 11-20~11-10: 10건 |  [{"v":"2026-11-20","min":"","max":"2026-11-10","valid":false,"msg":"값은 2026. 11. 10. 이전이어야 합니다."}, …]
[image] ~/Desktop/Dev/OSS/work/dev-browser/home/.dev-browser/v1/tmp/desk-reversed.png (1280x800)
```

단일 실행 안에서 동일일 구간, 일반 구간, 단일 종료일, 역전 구간 네 가지 상태 조작과 스크린샷 저장까지 일괄 처리했습니다. 단일 명령형 CLI인 playwright-cli 43회 및 agent-browser 44회 대비 도구 왕복 횟수가 27회와 37회로 줄어든 핵심 요인입니다.

반면 내장 가이드가 핵심 워크플로로 강조한 ref 식별자와 증분 스냅숏은 실전에서 철저히 외면받았습니다. 세 세션 모두 `ref/eN` 셀렉터 사용은 0회였고 `snapshot()` 호출도 2~3회에 그쳤으며 대신 `page.shot()`을 11~18회, `$$eval`과 `evaluate`를 수십 회 호출했습니다. DOM 직접 질의가 가능한 Puppeteer 환경에서는 임의 ref를 거치는 것보다 표준 CSS 셀렉터와 런타임 JS 평가식이 훨씬 빠르고 정확했기 때문입니다. A 세션만 14회 호출 전부에 자발적으로 `--headless`를 붙였고 B와 C는 단 한 번도 붙이지 않아 강제 래퍼가 없었다면 호스트 화면에 창이 계속 떴을 것입니다.

작업 종료 후 프로젝트 디렉터리는 완벽히 깨끗하게 유지되었습니다. 무스킬 기준선이 `qa-run/run.mjs` 파일 생성과 `--no-save` 패키지 설치 흔적을 남긴 것과 달리 dev-browser 세션들은 모든 스크립트를 표준 입력 heredoc으로만 흘려 보내 소스 트리에 단 하나의 파일도 만들지 않았습니다.

소스 열람을 금지한 C 세션의 우회 분석 방식도 흥미로웠습니다. 브라우저 내부 DOM 노드에 매달린 React 개발 모드 내부 속성인 `__reactFiber…`, `_debugStack`, `memoizedState`를 JS 평가식으로 직접 파고들어 한유나 행 클릭 시 내부 선택 상태가 `ORD-1001`로 잘못 박히는 메커니즘을 정확히 규명했습니다. 단 보고한 줄 번호는 Vite 변환 번들 기준이어서 원본 소스와는 차이가 났으며 정확한 원본 줄 번호 특정에는 소스 열람이 필요했습니다.

### 동일 실험대 기반 타 브라우저 검증 스킬들과의 비교

본 실험대에서는 무스킬 기준선을 포함한 다섯 방식 모두가 정답 5종 전수 검출과 오탐 0건을 달성했으므로 우열은 검출력이 아닌 작업 형태와 비용 구조에서 갈립니다. A 세션이 204.7초와 87,882토큰으로 전체 최저치를 기록했으나 동일 조건 재실행인 B 세션이 305.6초와 102,836토큰으로 기준선과 비슷하게 나와 세션 간 자체 편차 약 100초, 15,000토큰이 도구 간 차이보다 컸습니다.

반면 산출물 성격 차이는 명확합니다. 약 130회 단일 명령을 주고받은 playwright-cli, 재현 비디오를 남긴 agent-browser, 8개 재현 스크립트 파일을 프로젝트에 남긴 playwright-skill과 달리 dev-browser는 영속 탭 위에서 인라인 스크립트로 빠르게 확인만 마치고 프로젝트 트리에 아무 흔적도 남기지 않습니다. 영구 회귀 테스트 코드 확보가 목적이면 playwright-skill이나 playwright-cli가 맞고 일회성 대화형 화면 점검에는 dev-browser가 알맞습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 복수의 상태 변경과 검증 단언을 단일 스크립트 호출에 묶을 수 있어 명령형 CLI 대비 에이전트 도구 호출 횟수가 줄어듭니다.
- 표준 Puppeteer API를 그대로 노출하므로 `setViewport({ isMobile: true })`, `keyboard.press("Tab")`, `getComputedStyle` 등 정밀 측정을 별도 문법 학습 없이 즉시 수행합니다.
- 대상 프로젝트에 테스트 러너 의존성이나 임시 스크립트 파일을 전혀 추가하지 않고 깨끗한 워킹 트리를 유지합니다.
- SHA-256 해시를 검증하는 단일 바이너리로 구성되어 텔레메트리가 없으며 데몬 기동 후 탭 재사용 응답이 10ms 단위로 빠릅니다.

### 아쉬운 점과 한계

- 스킬 마크다운 자체는 빈 껍데기에 가깝고 매 세션 19KB 이상의 `--help` 본문을 읽어 들여 초기 도구 출력 토큰의 절반가량을 소비합니다.
- 기본 모드가 창을 띄우는 headed 방식이며 예제에도 플래그가 빠져 있어 별도 강제 설정 없이는 에이전트 세션 3개 중 2개가 창 모드로 호출했습니다.
- 전면에 내세운 ref 셀렉터와 증분 스냅숏 기능을 실제 에이전트 세션들은 거의 사용하지 않고 일반 DOM 평가식으로 우회했습니다.
- 홈 디렉터리 `~/.dev-browser/v1` 아래 개당 35MB 규모의 브라우저 프로필과 미삭제 캡처 파일이 누적됩니다.
- 하위 Chrome이 루프백 임의 포트에 DevTools 포트를 개방하며 중지된 상태에서 `dev-browser status` 조회만 해도 데몬이 강제 기동됩니다.

> **주의: 일상 로그인 브라우저 자동 연결 및 무제한 vm 실행 권한 주의**
>
> 인자 없이 `--connect`를 호출하면 `127.0.0.1`의 9222~9229 포트를 스캔해 원격 디버깅이 켜진 사용자의 평소 Chrome 세션에 즉시 결합하며 MCP 모드 역시 매 호출마다 `connect` 인자를 허용합니다. 공식 README는 확인 프롬프트 생략을 위해 `Bash(dev-browser *)` 상시 허용을 안내하지만 실행 환경인 `node:vm`은 보안 샌드박스가 아니며 내부에서 외부 `fetch` 호출까지 가능합니다. 상시 허용 시 에이전트가 사용자 동의 없이 임의 스크립트로 로그인된 세션을 조작할 수 있고 옵션 없는 `dev-browser install-skill` 역시 3개 에이전트 전역 폴더에 즉시 파일을 기록하므로 반드시 설정 파일의 `"headless": true` 고정과 `--connect` 차단 래퍼를 먼저 구성해야 합니다.

## 실무 활용 시나리오와 안전 설정 가이드

### 테스트 의존성 추가 없는 로컬 개발 서버 일회성 QA, 직접 확인

단 한 줄의 점검 요청으로 재현 절차와 원인 코드 줄이 정리된 리포트를 얻을 수 있습니다. 이미 Playwright가 구축된 저장소라면 전환 실익이 적으나 브라우저 패키지를 프로젝트 `package.json`에 섞고 싶지 않은 가벼운 저장소에서 유용합니다.

### 모바일 가로 넘침과 모달 외곽 치수의 정밀 수치 계측, 직접 확인

단일 인라인 스크립트에 `setViewport`, `scrollWidth`, `getBoundingClientRect`를 묶어 보내면 육안으로 놓치기 쉬운 390px 대비 400px 모달 돌출 같은 미세 레이아웃 결함을 즉시 정량 확인할 수 있습니다.

### 영속 명명 탭 2개를 활용한 구형 및 신형 화면 동시 대조, 아이디어

하나의 데몬 안에 구형 화면용 asis 탭과 신형 화면용 tobe 탭을 나란히 열어 두고 동일 조작 스크립트를 흘려 보내며 DOM 요약과 캡처를 단계별로 맞비교하는 구상입니다. 인증이 필요한 화면이라도 일상 브라우저에 붙는 `--connect` 대신 격리된 `-b NAME` 전용 프로필을 써야 안전합니다.

### 셸 실행이 제한된 클라이언트용 헤드리스 MCP 연결, 아이디어

`dev-browser mcp --headless`로 띄우면 5개 소수 도구만으로 동일한 스크립트 제어가 가능하나 호출 인자의 `connect` 경로가 열려 있다는 점은 유념해야 합니다.

## 검토 결론과 격리 시작 절차

공통 QA 실험대에서 dev-browser는 무스킬 기준선 및 타 브라우저 스킬과 동일하게 5종 결함 전수 검출과 오탐 0건을 기록했으며 2회 반복 간 시간 편차를 고려할 때 비용 우위를 단정할 수는 없었습니다. 고유한 가치는 프로젝트 트리를 전혀 건드리지 않고 영속 탭 위에서 복합 조작을 단일 스크립트로 빠르게 묶어 처리하는 작업 방식에 있습니다. 도입할 때는 전역 설치 대신 로컬 폴더에 설치해 상태 경로와 헤드리스 기본값을 먼저 고정하고 기존 브라우저 연결은 평소 막아 두기를 권합니다.

```
npm install dev-browser@1.0.0      # 작업 폴더에. postinstall이 GitHub Releases에서 실행 파일을 받아요
mkdir -p state/v1 && echo '{"headless": true}' > state/v1/config.json
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser --headless \
  -e 'const p = await browser.getPage("main"); await p.goto("http://127.0.0.1:5173/"); await p.snapshot({ interactive: true })'
DEV_BROWSER_HOME=$PWD/state/v1 ./node_modules/.bin/dev-browser stop
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, 기존 Playwright 캐시 내 Chrome for Testing 153.0.8010.12 리비전 chromium-1243 |
| 설치 및 초기 기동 시간 | 65,311,970바이트 실행 바이너리 수신 포함 npm 로컬 설치 9.67초, 데몬 및 브라우저 최초 기동 호출 0.92초 |
| 라이선스 및 스타 | MIT, 스타 6,764개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/dev-browser`, 1.4MB, v1.0.0 커밋 520ba5c |
| 작업 폴더 구성 | `work/dev-browser` 총 314MB: 바이너리 포함 tool 62MB, 프로필 포함 상태 폴더 3개 각 45MB 및 40MB, 40MB, 예제 앱 사본 3벌 합계 126MB |
| 하위 세션 구성 | Claude Opus 5.5 독립 하위 세션 모사 3회 구동: 표준 조건 A 및 B, 소스 차단 브라우저 단독 조건 C |
| 폴더 밖에 남은 것 | 없음. 브라우저는 기존 공용 캐시인 `~/Library/Caches/ms-playwright/chromium-1243`을 읽기 전용으로 참조했으며 실제 호스트의 `~/.dev-browser` 및 `~/.claude/skills`는 생성되지 않음 |

```
# 확인
gh api repos/SawyerHood/dev-browser                       # ★, 라이선스, 최근 push
npm pack dev-browser@1.0.0 && tar tzvf …                  # 8 files, 레포와 비교
gh api repos/SawyerHood/dev-browser/releases/tags/v1.0.0  # 자산 크기, SHA256SUMS
# 설치(작업 폴더, 가짜 HOME)
npm install --foreground-scripts dev-browser@1.0.0
dev-browser-bin chrome --list                             # system /Applications/Google Chrome.app
# 기본 기능(래퍼, 포트 5231)
dev-browser -e '1+1'; dev-browser <<'EOF' … snapshot({ interactive: true, track: "main" }) … EOF
dev-browser status; lsof -nP -iTCP -sTCP:LISTEN; dev-browser stop
dev-browser-bin mcp --headless   # initialize, tools/list (빈 상태 폴더)
# QA 실험대
cp -R _skills-bench/qa-bench/app work/dev-browser/arms/{a,b,c}
npx -y skills@1.9.1 add SawyerHood/dev-browser --agent claude-code --skill dev-browser -y   # 가짜 HOME, 텔레메트리 끔
npx vite --port 5231|5232|5233 --host 127.0.0.1
Agent 하위 세션 A(5231), B(5232), C(5233, 브라우저만)
dev-browser … # 정답 밖 지적 다시 재기(금액 정렬, 390px 모달 폭, 테두리 대비)
```
