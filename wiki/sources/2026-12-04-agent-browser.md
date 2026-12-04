---
name: 2026-12-04-agent-browser
description: "원문 글: agent-browser로 에이전트에게 QA 맡기기. Vercel Labs에서 내놓은 에이전트용 브라우저 CLI예요. 스킬로는 안내 스텁 하나만 깔리고 core나 dogfood 같은 실제 사용법은 설치된 CLI가 버전에 맞춰 내줘요."
metadata:
  type: "article"
  title: "agent-browser로 에이전트에게 QA 맡기기"
  date: "2026-12-04"
  repo: "vercel-labs/agent-browser"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성", "에이전트 보안"]
  reading_minutes: 18
  byline: "github.com/vercel-labs/agent-browser 읽는 데 18분 npm 0.45.0 · 커밋 9026633"
  human_page: "../../site/2026-12-04-agent-browser.html"
---

# agent-browser로 에이전트에게 QA 맡기기

Vercel Labs에서 내놓은 에이전트용 브라우저 CLI예요. 스킬로는 안내 스텁 하나만 깔리고 core나 dogfood 같은 실제 사용법은 설치된 CLI가 버전에 맞춰 내줘요.

## 요약

에이전트가 셸 명령 한 줄씩으로 Chrome을 다루고 화면은 ref가 붙은 접근성 트리 텍스트로 읽는 Vercel Labs의 브라우저 CLI예요. 직접 돌려 보니 스텁만 받은 하위 세션이 dogfood 안내서를 스스로 불러 심어 둔 문제 다섯 개를 모두 찾았는데, 브라우저보다 소스를 먼저 읽었어요(1회).

**판정: 써 볼 만해요** 로컬 dev 서버 화면을 에이전트가 스스로 확인하게 하고 싶은 FE 개발자에게 맞아요. 프로젝트에 버전을 고정해 깔아 쓰되 로그인 화면이나 여럿이 쓰는 머신에서는 상태 파일·스트림 포트·CVE 확인 요청의 기본값부터 바꾸세요.

### 에이전트가 브라우저를 다루는 순서

1. **스텁만 설치**: skills CLI로는 3.3KB짜리 `SKILL.md` 스텁 하나만 깔려요.
2. **안내서 꺼내기**: 에이전트가 `skills get dogfood`처럼 버전에 맞는 안내서를 CLI에서 불러와요.
3. **스냅숏 읽기**: `snapshot -i`가 누를 요소마다 `@e1` 같은 ref를 붙여 텍스트로 돌려줘요.
4. **ref로 조작**: `click @e3`처럼 명령 하나로 누르고 화면이 바뀌면 스냅숏을 다시 떠요.
5. **증거 남기기**: dogfood대로 문제마다 재현 영상과 단계별 스크린숏을 남겨요.

### Next.js 스킬이 요구하던 "브라우저 쪽 눈"

Next.js 공식 스킬을 살펴볼 때 next-dev-loop가 agent-browser를 요구했는데, 그때는 설치 경로와 기본값만 훑고 넘어갔어요. 그런데 따로 봐도 별이 5만 개가 넘고 skills.sh 설치 순위에서도 상위권이더라고요. 에이전트에게 "실제 브라우저로 열어 확인해 봐"를 시킬 때 가장 흔히 붙는 도구인 셈이죠.

FE 개발자로서 궁금한 건 두 가지였어요. 그래서 버그 다섯 개를 숨긴 공통 QA 실험대 앱에 하위 세션을 붙여 돌려 보고, 상태 파일과 네트워크도 직접 열어 봤어요.

**궁금한 것 하나**

- 딸린 QA 스킬 dogfood를 주면 에이전트가 화면 버그를 얼마나 찾을까요?
- 기능·접근성·반응형 문제 다섯 개를 숨긴 앱으로 봤어요

**궁금한 것 둘**

- 쿠키와 로그인 상태를 어디에 어떻게 남길까요?
- 로그인이 걸린 레거시 관리 화면을 맡기려면 알아야 하거든요

### 셸 명령 한 줄씩 움직이는 브라우저

agent-browser는 Rust로 짠 CLI예요. 에이전트는 `open`, `snapshot`, `click @e3`처럼 셸 명령을 하나씩 치는데, 첫 명령 때 세션마다 백그라운드 데몬이 떠서 CDP로 Chrome에 계속 붙어 있어요. 명령 하나하나는 짧은 셸 호출이어도 브라우저 상태는 그대로 남는 거죠.

중심은 스냅숏이에요. `snapshot -i`가 화면을 접근성 트리로 읽어 누를 수 있는 요소마다 `@e1` 같은 ref를 붙인 텍스트를 돌려주거든요. 스크린숏 이미지를 읽는 것보다 토큰이 덜 들어서 core 안내서도 스냅숏을 먼저 쓰라고 해요.

*[그림] screenshot --annotate 화면. 번호 [N]이 스냅숏의 @eN이고, '김'으로 걸렀는데 '10건'인 게 심어 둔 버그예요.*

직접 열어 보니 첫 `open`은 데몬과 Chrome을 띄우느라 5.2초가 걸렸고 그다음 스냅숏은 0.015초면 끝났어요. 버튼마다 `hint="in:ORD-1001 …"`처럼 어느 행인지 붙여 줘서 '취소' 버튼이 열 개여도 구분이 되더라고요. 다만 ref는 마지막 스냅숏 기준이라, 모달을 열고 스냅숏을 다시 뜨자 예전 `@e4`는 `Unknown ref`가 됐어요.

### 스킬은 스텁 하나, 안내서는 CLI가 내줘요

skills CLI로 깔든 플러그인으로 깔든 설치되는 스킬은 SKILL.md 하나뿐이에요. 본문도 스스로 "discovery stub"이라고 밝히고 `agent-browser skills get core`부터 읽으라고만 하죠. 실제 안내서는 npm 패키지 안에 있어서 늘 설치된 CLI 버전과 맞아요.

설치는 프로젝트 안에만 했어요. 전역 설치도 `agent-browser install`도 하지 않고, 이미 깔려 있던 Chrome 158을 headless로 썼죠. 하나 알아 둘 건 `--ignore-scripts`로 막아도 런처가 첫 실행에서 bin 링크를 네이티브 바이너리 쪽으로 바꾼다는 점이에요. 프로젝트 설치라면 폴더 안에서 끝나지만 전역 설치라면 전역 bin이 바뀌어요.

- 3,306 B: 설치되는 스텁 `SKILL.md` 하나
- 10 개: CLI가 `skills get`으로 내주는 안내서 (core·dogfood·electron 등)
- 33개 · 29,399 B: `agent-browser mcp` 기본 프로필의 도구 수와 정의 크기

### 스텁만 줬는데 dogfood를 스스로 불렀어요

주문 조회 화면에 문제 다섯 개를 숨긴 앱을 5221 포트로 띄우고, Claude Opus 5.5의 새 하위 세션에 "브라우저로 열어 써 보고 문제를 찾아 달라"는 요청을 건넸어요. 세션에게 준 건 세션 규칙, 스텁 설명 한 줄, 래퍼 경로뿐이고 dogfood라는 이름은 알려 주지 않았어요. 실제 Claude Code 런타임이 아닌 하위 세션이었고 한 번만 돌렸어요.

세션은 시작 5초 만에 스텁을 읽더니 `skills get core`와 `skills get dogfood`를 한꺼번에 불렀어요. 그다음부터는 dogfood가 시키는 대로 문제마다 webm 재현 영상을 켜고 단계별 스크린숏을 찍었죠. 키보드로 포커스를 따라가 보고 내장 axe 검사도 두 번 돌렸고요.

*[그림] 하위 세션이 남긴 증거. '조현우'로 걸러 ORD-1007의 '취소'를 눌렀는데 모달에는 ORD-1001이 떠요.*

- 5/5 개: 심어 둔 문제를 원인 위치까지 찾음, 오탐 0 (1회)
- 334.2 초: QA 과제 전체, 도구 44회·112,383토큰 (1회)
- 5 건: 정답 밖 지적, 다시 확인하니 모두 실제 문제 (1회)

### 다만 브라우저보다 소스를 먼저 읽었어요

이 결과를 "브라우저만 보고 찾았다"고 읽으면 안 돼요. dogfood 안내서는 "Never read the target app's source code"라고 하는데, 세션은 브라우저를 열기 전에 `src/` 전체를 읽었거든요. 요청이 원인 코드 위치를 달라고 했으니 요청 쪽을 따른 셈이에요. 코드에서 의심한 걸 브라우저로 증명하는 순서였던 거죠.

시간을 가장 많이 잡아먹은 건 날짜 입력이었어요. Chrome의 `type="date"` 칸에는 한 번에 치는 입력이 먹지 않아서, 숫자를 한 글자씩 누르는 함수를 짜기까지 도구 호출 여섯 번에 30초쯤이 들었어요.

*[그림] 하위 세션이 390px 폭에서 찍은 화면. 금액·상태·취소 열이 화면 밖으로 밀려나 있고, 세션은 문서 폭 784px을 재서 함께 보고했어요.*

반응형은 390·360·320px에서 넘치는 요소를 재며 확인했더라고요. 스크린숏만이 아니라 문서 폭이나 대비 같은 숫자로 보고하니 사람이 다시 확인하기도 쉬웠어요. 소스 없이 dogfood만 따랐다면 몇 개를 찾았을지는 재지 못했어요.

### 쿠키와 로그인 상태는 어디에 남을까요?

`FAKE`로 시작하는 가짜 쿠키와 localStorage 값을 넣어 두고 저장 방법을 차례로 써 봤어요. 상태 파일은 권한이 0600이라 다른 사용자는 못 읽지만, 같은 사용자로 도는 프로그램이나 에이전트는 읽을 수 있어요. 64자 hex 키를 주면 AES-256-GCM으로 암호화해 주는데 기본값은 평문이에요.

상태 폴더를 살피다가 데몬이 127.0.0.1의 포트에 스트림 서버도 연다는 걸 알았어요. 브라우저 안의 다른 사이트 페이지가 두드리는 건 막히지만, 로컬 프로그램은 사정이 달랐어요.

**파일에 남는 것**

- `state save`와 `--restore`는 `HttpOnly`·세션 쿠키까지 평문 JSON으로 써요
- `auth save` 보관함은 암호화되지만 키가 같은 폴더의 `.encryption-key`에 생겨요
- Chrome 프로필은 임시 폴더에 새로 만들고 `close` 때 지워요

**네트워크로 열리는 것**

- 스트림 포트에 Origin 헤더만 맞추면 쿠키를 읽고 JavaScript를 돌릴 수 있었어요
- 브라우저를 띄울 때마다 `chromereleases.googleblog.com`에 CVE 확인 요청이 나가요
- 텔레메트리는 소스에서도 프록시 기록에서도 찾지 못했어요

혼자 쓰는 개발 맥에서 로컬 화면만 볼 거라면 큰일은 아니에요. 스텁 하나와 CLI만으로 재현 영상과 원인 줄이 달린 보고가 나왔으니 손은 가장 덜 가는 쪽이었고요. 로그인 화면이나 여럿이 쓰는 머신에 붙일 때만 이 기본값들을 먼저 바꾸면 돼요.

### 써 보니

**된 것**

- 스텁 설명만 보고 dogfood 안내서를 스스로 찾아 불렀어요
- 정답 밖 지적 5건도 모두 실제 문제였어요
- 버튼마다 어느 행인지 `hint`가 붙어 같은 이름 버튼도 구분돼요

**안 된 것 · 아쉬운 것**

- "소스를 읽지 말라"는 dogfood 지시와 달리 소스부터 읽었어요
- 날짜 입력 칸에서 도구 호출 여섯 번, 30초쯤 헤맸어요
- 스킬 없는 기준선과의 비교는 아직 못 했어요

### chrome-devtools-mcp와 나란히

**agent-browser**

- 셸 CLI가 먼저, MCP는 덤이에요
- 컨텍스트엔 3.3KB 스텁과 필요할 때 읽는 18KB 안내서만
- headless·임시 프로필, 텔레메트리 없음

**chrome-devtools-mcp**

- MCP 서버가 먼저라 기본 도구 33개가 세션마다 올라가요
- 성능 트레이스를 글로 요약하는 쪽이 앞서요
- 창이 뜨고 사용 통계·CrUX 전송이 켜져 있었어요

### 어디에 써먹을 수 있을까

- **에이전트가 고친 화면을 스스로 확인하게 할 때** [해 봤어요]: CLI 경로만 알려 주면 dev 서버 화면을 열어 증상을 재현하고 증거를 남겨요. QA 실험대에서 숨겨 둔 문제 다섯 개를 모두 찾았어요.
- **PR 전에 반응형과 접근성을 빠르게 점검할 때** [일부만 해 봤어요]: `set viewport 390 844`, Tab 순서 확인, `a11y` 검사를 명령 몇 줄로 돌려요. 하위 세션이 포커스 문제와 대비 부족을 잡았어요.
- **옮기기 전후 화면을 나란히 볼 때** [아이디어]: `--session`으로 브라우저 둘을 띄워 같은 순서로 조작하고 스냅숏 텍스트를 비교해요. 반복 시나리오는 Playwright가 나아요.
- **로그인한 내부 화면을 확인할 때** [아이디어]: `auth save`와 `--restore`로 로그인 상태를 이어 가요. 상태 파일 위치와 암호화 키를 먼저 정하고 테스트 계정으로만 쓰세요.

### 설치 전에 알아 둘 것

- [중간] `state save`·`--restore`는 `HttpOnly`·세션 쿠키까지 평문 JSON으로 남기고, 보관함 키도 같은 폴더에 생겨요.
- [중간] 데몬마다 로컬 스트림 포트가 늘 열려요. 공용 머신·CI에서는 `agent-browser stream disable`로 내리세요.
- [중간] 전역 설치면 `--ignore-scripts`로 막아도 첫 실행에서 전역 bin 링크를 바꿔요.
- [낮음] 브라우저를 띄울 때마다 CVE 확인 요청이 나가요. `AGENT_BROWSER_NO_VERSION_CHECK=1`로 꺼요.

### 바로 시작하려면

프로젝트 안에만 버전을 고정해 깔고 CVE 확인 요청을 끈 채 열어 보세요.

```
# 프로젝트 안에만, 버전 고정
npm install --save-dev --ignore-scripts agent-browser@0.45.0
npx skills add vercel-labs/agent-browser --agent claude-code --skill agent-browser
# 쓸 때
export AGENT_BROWSER_NO_VERSION_CHECK=1
./node_modules/.bin/agent-browser --session qa --allowed-domains 127.0.0.1 open http://127.0.0.1:5173/
./node_modules/.bin/agent-browser skills get dogfood
./node_modules/.bin/agent-browser --session qa close
```

## 세 줄 요약

- agent-browser는 Rust CLI와 세션마다 뜨는 데몬으로 Chrome을 다루고 화면은 ref가 붙은 접근성 트리 텍스트로 돌려줘요. skills.sh로 깔리는 건 3.3KB짜리 안내 스텁 하나뿐이에요. core·dogfood·electron 등 안내서 10개는 설치된 CLI가 `skills get`으로 버전에 맞춰 내줘요.
- 문제 다섯 개를 숨긴 공통 QA 앱에 스텁만 준 하위 세션을 붙였더니 스스로 dogfood 안내서를 불러와 다섯 개 모두 재현 영상과 원인 줄까지 찾아냈어요. 정답 밖 지적 5건도 전부 실제 문제였죠(1회, 334초, 도구 44회, 11만 토큰). 다만 "앱 소스를 읽지 말라"는 dogfood 지시와 달리 브라우저를 열기 전에 소스부터 읽었어요.
- 상태 파일은 기본이 0600 권한의 평문 JSON인데 HttpOnly·세션 쿠키까지 담기고 보관함 암호화 키는 같은 폴더에 자동으로 생겨요. 데몬마다 열리는 로컬 포트로는 Origin 헤더만 맞추면 쿠키를 읽고 JS를 돌릴 수 있었어요. 브라우저를 띄울 때마다 Chrome CVE 확인 요청도 나가고요. 로컬 화면 확인을 에이전트에게 맡기려는 FE 개발자에게 맞지만 로그인 화면에 쓰려면 이 기본값부터 바꾸세요.

Next.js 공식 스킬을 살펴볼 때 `next-dev-loop`가 "브라우저 쪽 눈"으로 agent-browser를 요구했어요. 그때는 Next.js 스킬이 주인공이라 agent-browser는 설치 경로와 기본값만 훑고 넘어갔죠. 그런데 이 도구는 따로 봐도 별이 5만 개가 넘고 skills.sh 설치 순위에서도 상위권이에요. 에이전트에게 "실제 브라우저로 열어 확인해 봐"를 시킬 때 가장 흔히 붙는 도구인 셈이에요.

FE 개발자 입장에서 궁금한 건 두 가지였어요. 하나는 이 도구에 딸린 QA 스킬 dogfood를 주면 에이전트가 화면 버그를 실제로 얼마나 찾느냐였어요. 다른 하나는 브라우저를 대신 다루는 도구가 쿠키와 로그인 상태를 어디에 어떻게 남기느냐였고요. 레거시 관리 화면처럼 로그인이 걸린 화면을 에이전트에게 맡기려면 이걸 알아야 하거든요. 그래서 버그 다섯 개를 숨긴 공통 QA 실험대 앱에 하위 세션을 붙여 돌려 보고 상태 파일과 네트워크도 직접 열어 봤어요.

## 셸 명령 한 줄씩 움직이는 브라우저

agent-browser는 Rust로 짠 CLI예요. 에이전트는 `agent-browser open`, `snapshot`, `click @e3`처럼 셸 명령을 하나씩 치면서 브라우저를 다뤄요. 첫 명령이 들어오면 세션마다 백그라운드 데몬이 뜨는데, 이 데몬이 Chrome DevTools Protocol(CDP)로 Chrome에 계속 붙어 있어요. CLI는 Unix 소켓 `~/.agent-browser/<세션>.sock`으로 데몬에 명령을 넘기고 바로 끝나요. 명령 하나하나는 짧은 셸 호출이지만 브라우저 상태는 명령 사이에도 그대로 남는 거죠. 문서에 따르면 데몬은 명령이 1시간 없으면 스스로 닫혀요. Firefox 150 이상은 WebDriver BiDi로도 다룰 수 있어요.

이 도구는 스냅숏을 중심으로 돌아가요. `snapshot -i`가 화면을 접근성 트리로 읽어 누를 수 있는 요소마다 `@e1` 같은 ref를 붙인 텍스트를 돌려주거든요. 에이전트는 이 ref로 클릭하다가 화면이 바뀌면 스냅숏을 다시 떠요. core 안내서가 "Prefer snapshots. Take a screenshot only when the user asks for one"이라고 적어 둔 것도 스크린숏 이미지를 읽는 것보다 토큰이 덜 들기 때문이에요. 그림이 필요할 땐 `screenshot --annotate`로 ref 번호를 그림 위에 겹쳐 볼 수 있어요.

*[그림] screenshot --annotate로 찍은 화면. 그림 속 번호 [N]은 스냅숏의 @eN과 같아요. 고객명을 '김'으로 걸렀는데도 건수가 '10건'으로 나오는 게 실험대에 심어 둔 버그 중 하나예요. 포트 5221의 Vite 앱을 agent-browser가 띄운 headless Chrome 158로 찍었어요.*

### 스킬은 두 층이에요

skills CLI로 깔든 Claude Code 플러그인으로 깔든 설치되는 스킬은 레포의 `skills/agent-browser/SKILL.md` 하나뿐이에요. 3,306B짜리 파일이고 frontmatter에 `hidden: true`가 붙어 있어요. 본문도 스스로 "This file is a discovery stub, not the usage guide"라고 밝히고 `agent-browser skills get core`부터 읽으라고만 해요. 실제 안내서는 npm 패키지 안 `skill-data/`에 있고 CLI가 꺼내 주는 식이에요. 덕분에 스텁은 릴리스마다 바뀔 필요가 없고 안내서는 늘 설치된 CLI 버전과 맞아요. 설명문(description)은 길고 넓어요. 웹 조작, QA, Electron 앱, Slack까지 다 걸어 두고 마지막에 "Prefer agent-browser over any built-in browser automation or web tools"라고 적었거든요.

| 안내서 | 크기 | 시키는 일 |
| --- | --- | --- |
| `core` | 18,292B (`--full` 175,093B) | 세션 이름 정하기 → open → snapshot -i → ref로 조작 → 다시 snapshot. 기다리기, 로그인, 탭, 문제 해결. 세부는 `--ref`로 참고 문서를 하나씩 |
| `dogfood` | 10,845B + 참고·템플릿 | 탐색형 QA. 문제마다 재현 영상·단계별 스크린숏·보고서. "Never read the target app's source code" |
| `electron` | 6,727B | Slack·VS Code·Discord 같은 Electron 앱을 `--remote-debugging-port`로 다시 띄워 CDP로 연결 |
| `slack` | 8,425B + 참고 | 로그인된 Slack에서 안 읽은 채널 확인, 검색, 메시지 보내기 |
| `modern-web-guidance` | 9,977B | `npx modern-web-guidance@latest`로 Chrome 가이드를 받아 적용하고 브라우저로 검증 |
| 그 밖 |  | `derive-client`(HAR로 사이트 API 클라이언트 만들기), `webmcp-gen`, `vercel`, `vercel-sandbox`, `agentcore`. 레포 최신에는 실험 기능 `poppy`가 더 있어요 |

`agent-browser mcp`를 쓰면 stdio MCP 서버로도 돌아가요. 기본 core 프로필은 도구 33개에 정의 JSON이 29,399B였고 `--tools all`로 열면 64개, 46,469B까지 늘어나요. 훅이나 에이전트 설정을 건드리는 설치 스크립트는 없어요.

## 직접 써 봤어요

실험은 Apple M5 Pro 48GB 맥(macOS 26.6.2, Node 22.23.3)에서 했어요. 25MB짜리 클론은 `repos/agent-browser`에 두고 나머지는 전부 `work/agent-browser/` 안에 모았어요. 전역 설치도, `agent-browser install`도 하지 않았어요. CLI는 작업 폴더에 받아 가짜 HOME으로 감싼 래퍼를 거쳐 불렀고 브라우저는 이미 깔려 있던 Chrome 158을 headless로 썼어요.

### postinstall과 첫 실행이 하는 일

README가 안내하는 설치는 `npm install -g agent-browser`를 한 뒤 `agent-browser install`을 치는 순서예요. 먼저 `scripts/postinstall.js`를 읽어 보니 하는 일은 네 가지였어요. 우선 플랫폼 패키지 `@agent-browser/cli-darwin-arm64`에서 네이티브 바이너리를 찾고 없으면 GitHub 릴리스에서 받아요. 어떤 패키지 매니저로 깔았는지는 `bin/.install-method`에 적어요. 전역 설치였다면 `npm prefix -g` 등으로 찾은 전역 bin 항목을 Node 런처 대신 네이티브 바이너리로 다시 링크해요. 마지막으로 시스템에 Chrome이 있는지 알려 줘요. 다시 링크하는 건 그 항목이 이 패키지의 런처를 가리킬 때뿐이라 다른 프로그램의 링크를 덮지는 않아요.

```
npm install --ignore-scripts --no-audit --no-fund agent-browser@0.45.0
```

*실행 결과*

```
added 2 packages in 964ms
… node_modules 20M (네이티브 바이너리 20,087,232B)
```

재미있게도 `--ignore-scripts`로 막아도 같은 링크 작업이 일어나요. 런처 `bin/agent-browser.js`의 주석에 "Install scripts are blocked by default in npm 12, pnpm and bun; the launcher then performs the same linking on its first run"이라고 적혀 있거든요. 실제로 `--version`을 한 번 불렀더니 링크가 바뀌었어요.

*실행 결과*

```
## before
agent-browser -> ../agent-browser/bin/agent-browser.js
## run launcher (node_modules/.bin/agent-browser --version)
agent-browser 0.45.0
## after
agent-browser -> ../agent-browser/bin/agent-browser-darwin-arm64
77959585 2 node_modules/agent-browser/bin/agent-browser-darwin-arm64
77959585 2 node_modules/@agent-browser/cli-darwin-arm64/bin/agent-browser
```

바이너리를 패키지 안 `bin/`에 하드링크로 두고 `.bin` 링크를 그쪽으로 돌렸더라고요. 프로젝트 설치라면 폴더 안에서 끝나는 일이에요. 하지만 전역 설치라면 스크립트를 막아도 첫 실행에서 전역 bin이 바뀌죠. 위험한 동작은 아니어도 "스크립트를 껐으니 아무것도 안 바뀐다"는 기대와는 어긋나요.

스킬은 늘 하던 대로 가짜 HOME에 텔레메트리를 끈 채 skills CLI로 예제 프로젝트 안에만 넣었어요. `--list`는 "Found 1 skill"이라고 답했고, 2.3초 걸린 설치가 남긴 것도 스텁 `.claude/skills/agent-browser/SKILL.md` 하나와 `skills-lock.json`뿐이었어요. dogfood 같은 안내서는 skills CLI로 따로 받을 수 없어요.

### 열고, 읽고, 누르기

```
agent-browser --session probe open http://127.0.0.1:5221/
agent-browser --session probe snapshot -i
```

*실행 결과*

```
[agent-browser] launched browser
✓ 주문 관리
  http://127.0.0.1:5221/
… open 5.158초
- generic "주문 조회고객명주문일 시작…" [ref=e1] clickable [onclick]
  - heading "주문 조회" [level=1, ref=e2]
  - region "검색 조건" [ref=e3]
    - textbox "고객명" [ref=e4]
    - spinbutton "연도 연도" [ref=e79]: 0
    …
  - cell "ORD-1001" [ref=e7]
  …
  - cell "취소" [ref=e12]
    - button "취소" [ref=e73] hint="in:ORD-1001 2026-11-03 김하늘 ₩32,000 결제완료"
… snapshot 0.015초
```

첫 `open`은 데몬과 Chrome을 띄우느라 5.2초가 걸렸고 그다음 스냅숏은 0.015초면 끝났어요. 버튼마다 `hint="in:ORD-1001 …"`처럼 어느 행에 있는지 붙여 주니 '취소' 버튼이 열 개여도 구분이 돼요. 날짜 입력은 Chrome 한국어 UI 그대로 "연도 연도" 같은 spinbutton 세 개로 보였고요. ref는 같은 문서 안에서 바뀌는 정도로는 살아 있었어요. 고객명에 '김'을 넣은 뒤에도 앞서 받은 `@e73`으로 클릭이 되더라고요. 다만 모달을 연 상태에서 스냅숏을 다시 뜨자 그 스냅숏에 없던 `@e4`는 `✗ Unknown ref: e4`가 됐어요. ref는 마지막 스냅숏 기준인 거죠.

390px 확인도 명령 두 줄이면 돼요. `set viewport 390 844`를 주고 `eval`로 재 보니 문서 폭이 784px로 화면 폭 390px의 두 배였어요.

*실행 결과*

```
$ set viewport 390 844
✓ Done
$ eval scrollWidth/innerWidth
[
  784,
  390
]
```

### QA 실험대에 dogfood 붙이기

이번 묶음에서 함께 쓰는 공통 QA 실험대를 그대로 썼어요. 앞선 글들에서 쓴 React 19 + Vite 8 주문 조회 화면에 기간 필터와 취소 확인 모달을 더한 뒤 기능·접근성·반응형 문제 다섯 개를 숨겨 둔 앱이에요. 복사본 `arms/a`를 5221 포트로 띄우고 같은 모델(Claude Opus 5.5)의 새 하위 세션에 공통 요청 문장을 그대로 건넸어요.

> 주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요.

세션에게는 세 가지만 줬어요. 프로젝트 폴더 밖을 건드리지 말라는 세션 규칙, skills CLI로 넣은 스텁의 설명 한 줄, 작업 폴더에 깔아 둔 `agent-browser` 래퍼 경로예요. 설명을 한 줄만 준 건 Claude Code가 스킬 설명만 먼저 보여 주는 방식을 흉내 내려는 거였어요. dogfood라는 이름은 알려 주지 않았어요. 실제 Claude Code 런타임이 아니라 Agent 도구로 띄운 하위 세션이었고 돌린 것도 한 번뿐이에요.

세션은 시작 5초 만에 스텁을 읽더니 `agent-browser skills get core`와 `skills get dogfood`를 한꺼번에 불렀어요. 스텁 설명에 "exploratory testing, dogfooding, QA"가 들어 있어서 길을 찾은 거죠. 그러고는 곧바로 `src/` 전체를 `cat`으로 읽었어요. dogfood 안내서는 "Never read the target app's source code. You are testing as a user"라고 하는데, 요청이 원인 코드 위치를 달라고 했으니 요청 쪽을 따른 셈이에요. 브라우저는 33초째에 열었고 `--allowed-domains 127.0.0.1`은 스스로 붙였어요.

그다음부터는 dogfood가 시키는 대로 움직였어요. 문제마다 `record start`로 webm 재현 영상을 켜고 단계별 스크린숏을 찍었어요. 접근성은 키보드 Tab·Enter·Esc로 포커스를 따라가 보고 내장 `a11y`(axe-core) 검사를 두 번 돌린 다음 `eval`로 대비까지 계산했어요. 반응형은 390·360·320px에서 넘치는 요소를 재며 스크린숏을 남겼고 끝나자 브라우저도 닫았어요. dogfood 템플릿의 `report.md`는 쓰지 않고 증거 파일만 `qa-output/`에 남긴 채 답장으로 보고했는데, 2.7MB 가운데 영상 3개가 1.8MB, 스크린숏이 20장이었어요. 그 폴더가 `.gitignore`에 없다는 말도 덧붙였고요.

*[그림] 하위 세션이 남긴 증거 중 하나. '조현우'로 걸러 ORD-1007의 '취소'를 눌렀는데 모달에는 ORD-1001이 떠요. 세션은 이 흐름을 영상으로도 남겼어요. 찍은 건 agent-browser이고 파일은 qa-output/에 있어요.*

하위 세션에게는 보여 주지 않은 정답표와 맞춰 보면 이래요.

| 심어 둔 문제 | 결과 |
| --- | --- |
| 1. 종료일 당일 주문이 빠짐 | 찾음, 원인 줄까지 (`App.jsx:20` `o.date < toDate`) |
| 2. 건수가 거른 결과가 아니라 늘 전체 건수 | 찾음, 원인 줄까지 (`App.jsx:37`) |
| 3. 거른 뒤 '취소'를 누르면 다른 주문이 취소됨 | 찾음, 원인 줄까지 (`App.jsx:52` `orders[i].id`), 재현 영상 |
| 4. 390px에서 페이지 전체가 가로로 밀림 | 찾음, 원인 줄까지 (`styles.css:11` `min-width: 760px`) |
| 5. '주문 취소' 뒤 포커스가 `<body>`로 떨어짐 | 찾음, 원인 설명까지(버튼이 사라져 돌아갈 곳이 없음), 재현 영상 |
| 정답 밖 지적 | 5건. 빈 결과 안내 없음과 키보드로 넣은 거꾸로 된 기간, 같은 이름의 '취소' 버튼 6개와 빈 열 머리글, 입력칸 테두리 대비 1.52:1, 390px에서 모달 오른쪽 10px 넘침, 금액 열 정렬. 하나씩 직접 다시 확인해 보니 모두 실제로 있는 문제였어요(오탐 0) |
| 비용 | 334.2초, 도구 호출 44회(Bash 35, 이미지 읽기 8 등), 112,383토큰 |

다섯 개를 모두 찾았고 원인 위치도 맞았어요. 없는 문제를 지어내지도 않았고요. 모달이 10px 넘친다는 지적은 뜻밖이라 제가 다시 재 봤어요. `.modal`이 `content-box`라 폭 358px에 안쪽 여백 48px이 더해지니 390px 화면에서 400px이 되는 게 맞더라고요. 금액 열도 `.orders td`가 `.num`보다 우선순위가 높아서 실제로 왼쪽 정렬이었어요.

다만 이 결과를 "브라우저만 보고 찾았다"고 읽으면 안 돼요. 세션은 코드를 먼저 읽었고 첫 재현부터 '검색 → 취소'로 곧장 갔거든요. 코드에서 의심한 걸 브라우저로 증명하는 순서였던 거예요. 소스 없이 dogfood만 따랐다면 몇 개를 찾았을지는 재지 못했어요. 같은 실험대의 기준선, 그러니까 브라우저 스킬 없이 Playwright 스크립트만 허용한 쪽은 이 글을 쓸 때 아직 없었어요. 그래서 스킬 없는 쪽과의 비교도 다음으로 미뤘어요.

시간을 가장 많이 잡아먹은 건 날짜 입력이었어요. Chrome의 `type="date"` 칸에는 `keyboard type "20261121"`이 먹지 않았거든요. 숫자를 한 글자씩 `press`하고 Tab으로 칸을 넘기는 함수를 짜기까지 도구 호출 여섯 번, 30초쯤이 들었어요. 이런 네이티브 위젯은 접근성 트리에서도 "연도 연도" 같은 spinbutton 세 개로 쪼개져 보이니 에이전트가 헤매기 쉬워요.

*[그림] 하위 세션이 390px 폭에서 찍은 화면. 금액·상태·취소 열이 화면 밖으로 밀려나 있어요. 세션은 문서 폭 784px을 재서 함께 보고했어요.*

### 세션 상태와 쿠키는 어디에 남나

`HttpOnly` 세션 쿠키와 localStorage 값을 넣어 두고 저장 방법 세 가지를 차례로 써 봤어요. 값은 모두 FAKE로 시작하는 가짜예요.

```
agent-browser --session probe cookies set demo_sid FAKE-SESSION-123 --http-only
agent-browser --session probe storage local set demo_token FAKE-TOKEN-456
agent-browser --session probe state save state-out/probe-state.json
```

*실행 결과*

```
-rw-------  474 probe-state.json
{
  "cookies": [
    {
      "name": "demo_sid",
      "value": "FAKE-SESSION-123",
      "domain": "127.0.0.1",
      …
      "httpOnly": true,
      "secure": false,
      "session": true
    }
  ],
  "origins": [
    {
      "origin": "http://127.0.0.1:5221",
      "localStorage": [ { "name": "demo_token", "value": "FAKE-TOKEN-456" } ],
      …
```

`state save`는 쿠키와 localStorage를 평문 JSON으로 써요. 권한이 0600이라 다른 사용자는 못 읽어도 같은 사용자로 도는 프로그램이나 에이전트는 읽어요. 페이지 JavaScript가 못 읽는 `HttpOnly` 쿠키 값도 그대로 들어가고요. 브라우저를 닫으면 사라져야 할 세션 쿠키(`"session": true`)까지 저장돼서 다음에 불러오면 되살아나요. 그런데 dogfood 안내서는 로그인 뒤 이 명령으로 `{OUTPUT_DIR}/auth-state.json`에 저장하라고 해요. 기본 출력 폴더가 프로젝트 안 `./dogfood-output/`이니 `.gitignore`를 챙겨야 하죠.

`--restore`는 같은 내용을 `~/.agent-browser/sessions/`에 자동으로 저장해요. 닫을 때 한 번 쓰고 문서에 따르면 열려 있는 동안에도 30초마다 써요.

```
agent-browser --session rs --restore open http://127.0.0.1:5221/
… (쿠키·localStorage 설정) …
agent-browser --session rs close
agent-browser --session rs --restore open http://127.0.0.1:5221/
agent-browser --session rs cookies get
```

*실행 결과*

```
[agent-browser] restore: missing; save: saved
✓ Browser closed
--- ~/.agent-browser (fake HOME) ---
drwx------ sessions
-rw------- 478 sessions/rs-rs.json
…
[agent-browser] launched browser; restore: loaded
demo_sid=FAKE-RESTORE-789
```

폴더는 0700, 파일은 0600 권한이고 내용은 `state save`와 똑같은 평문 JSON이에요. 64자 hex인 `AGENT_BROWSER_ENCRYPTION_KEY`를 주면 AES-256-GCM으로 암호화해 `.json.enc`로 저장해요. 그래도 기본값은 평문이에요.

반대로 로그인 정보 보관함인 `auth save`는 기본이 암호화예요. 그런데 키를 어디에 두는지 보면 얘기가 좀 달라져요.

```
echo 'FAKE-PASSWORD-000' | agent-browser auth save demo-app --url http://127.0.0.1:5221/ --username demo --password-stdin
```

*실행 결과*

```
drwx------ .agent-browser/auth
-rw------- 65 .agent-browser/.encryption-key
-rw------- 254 .agent-browser/auth/demo-app.json
--- auth file head
{ "authTag": "acA+…", "data": "3Kuq…", "encrypted": true, "iv": "LVPb…", "version": 1 }
```

파일 안에 비밀번호가 평문으로 들어 있지는 않았어요. 하지만 키가 같은 폴더의 `.encryption-key`에 자동으로 생겨요. 같은 사용자 권한이면 둘 다 읽을 수 있으니 이 암호화는 파일만 따로 새어 나갈 때를 막아 주는 정도예요. 덧붙이면 이 명령은 브라우저를 띄우지 않았는데도 `default` 세션 데몬을 띄웠어요.

### 데몬이 여는 로컬 포트

상태 폴더를 살피다가 세션마다 `<세션>.stream` 파일에 숫자가 적혀 있는 게 눈에 띄었어요. 알고 보니 데몬은 Unix 소켓 말고도 `127.0.0.1`에서 OS가 고른 포트에 스트림 서버를 열더라고요. 이번에는 57077과 57147이었어요. 이 서버에는 대시보드 미리보기용 WebSocket과 `/api/tabs`, `/api/command` 같은 HTTP 경로가 있어요. 문서는 "Streaming is always available"이라고 하면서 브라우저 페이지에서 오는 요청은 `Origin`과 `Host`가 같아야 받는다고 적어요. 그래서 `curl`로 직접 두드려 봤어요.

*실행 결과*

```
stream port (OS-assigned): 57147
$ curl GET /api/tabs (no Origin)
[{"active":true,…,"title":"127.0.0.1:5221","type":"page","url":"http://127.0.0.1:5221/"}]
$ curl POST /api/command {"action":"cookies_get"} with Origin: http://127.0.0.1:57147
{"data":{"cookies":[{…,"httpOnly":true,"name":"demo_sid",…,"value":"FAKE-TCP-111"}],…},"success":true}
$ curl POST /api/command evaluate (Origin forged)
{"data":{…,"origin":"http://127.0.0.1:5221/","result":"주문 관리"},…,"success":true}
$ curl POST /api/command without Origin
{"success":false,"error":"Origin or Referer does not match Host header."}
$ curl POST with Origin: https://evil.example
403
```

브라우저 안에서 다른 사이트의 페이지가 이 포트를 두드리는 건 막혀요. 하지만 로컬 프로그램은 `Origin` 헤더를 그 포트로 맞추기만 하면 에이전트 브라우저의 `HttpOnly` 쿠키를 읽고 JavaScript를 돌릴 수 있었어요. Unix 소켓은 소유자만 쓸 수 있는 파일 권한으로 막혀 있어요. 반면 TCP 포트는 같은 맥의 다른 사용자 계정에서도 닿을 것으로 보이는데, 다른 계정으로 시험해 보지는 않았어요. 혼자 쓰는 개발 맥이라면 큰일은 아니에요. 여럿이 쓰는 서버나 CI라면 `agent-browser stream disable`로 내려 두는 편이 나아요.

### 밖으로 나가는 요청

텔레메트리는 Rust 소스를 뒤져도 찾지 못했어요. 밖으로 나가는 요청을 직접 보려고 5229 포트에 작은 로깅 프록시를 띄우고 `HTTPS_PROXY`로 그쪽을 거치게 했어요. agent-browser가 이 값을 Chrome의 `--proxy-server`로도 넘겨 주니 데몬과 Chrome의 요청을 한곳에서 볼 수 있었죠. 아래는 브라우저를 다섯 번 띄우는 동안 접속한 호스트예요.

*실행 결과*

```
  20 CONNECT www.google.com:443
  15 CONNECT www.gstatic.com:443
  10 CONNECT ogads-pa.clients6.google.com:443
   9 CONNECT play.google.com:443
   5 GET http://clients2.google.com/time/1/current
   5 CONNECT content-autofill.googleapis.com:443
   5 CONNECT accounts.google.com:443
   4 CONNECT chromereleases.googleblog.com:443
   3 CONNECT optimizationguide-pa.googleapis.com:443
```

agent-browser 자신이 보낸 요청은 `chromereleases.googleblog.com` 하나뿐이었어요. 브라우저를 띄울 때마다 Chrome 버전에 알려진 CVE가 있는지 확인하는 요청인데, `User-Agent: agent-browser/0.45.0`을 달고 나가요. 기본값으로 띄운 네 번에는 모두 있었고 `AGENT_BROWSER_NO_VERSION_CHECK=1`로 띄운 한 번에는 없었어요. 나머지 Google 호스트는 Chrome 자체의 요청이에요. `--disable-background-networking`을 붙여 띄우는데도 매번 나갔어요. 새 탭 페이지 때문인지까지는 가르지 못했어요. 사내망에서 localhost 화면만 확인하는 용도라도 Google 쪽 요청은 나간다고 보면 돼요.

Chrome 실행 인자도 살펴봤어요. 기본으로 붙는 건 `--headless=new`, `--password-store=basic --use-mock-keychain`, `--disable-sync`이고 `WebMCP` 관련 기능 플래그도 켜요. 프로필은 시스템 임시 폴더에 새로 만드는 `agent-browser-chrome-<uuid>`를 쓰고 close 때 지워요. 키체인을 건드리지 않는 플래그가 기본이라 가짜 HOME에서도 키체인 창 없이 떴어요.

세션 이름에도 짚을 게 하나 있어요. core 안내서는 세션 이름을 `agent-browser session id --scope worktree --prefix task`로 정하라고 해요. 그런데 이 이름은 git 워크트리 기준이라 같은 저장소 안이면 폴더가 달라도 똑같이 `task-8188753694be`가 나왔어요. 한 워크트리에서 에이전트 둘이 동시에 브라우저를 쓰면 같은 브라우저를 나눠 쓰게 되는 거죠.

## chrome-devtools-mcp, Next.js 스킬과 비교하면

Fieldbook에서 먼저 다룬 [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html)도 에이전트가 CDP로 Chrome을 다루게 하는 도구예요. 출발점은 서로 달라요. chrome-devtools-mcp는 MCP 서버가 먼저라 기본 도구 33개가 세션마다 컨텍스트에 올라가요. agent-browser는 셸 CLI가 먼저고 MCP는 덤이에요. 공교롭게도 agent-browser의 MCP 기본 프로필 역시 33개였어요. CLI로 쓰면 도구 정의 대신 3.3KB 스텁 하나와 필요할 때 읽는 18KB짜리 core 안내서만 컨텍스트에 들어와요. 성능 트레이스를 글로 요약하는 기능은 chrome-devtools-mcp가 앞서요. agent-browser는 스냅숏 ref, 재현 영상, axe 검사처럼 화면을 조작하고 증거를 남기는 쪽이 두껍고요. 기본값도 반대예요. chrome-devtools-mcp는 창이 뜨고 프로필이 남았고 사용 통계와 CrUX 전송도 켜져 있었어요. agent-browser는 headless에 임시 프로필을 쓰고 텔레메트리도 없어요. 대신 CVE 확인 요청과 늘 켜진 로컬 스트림 포트가 있죠.

[Next.js 공식 스킬](2026-12-04-nextjs-skills.html) 글에 적어 둔 관찰 세 가지는 모두 맞았어요. 전역 설치면 postinstall이 bin을 다시 링크하는데, 스크립트를 막아도 첫 실행에서 같은 일을 해요. 브라우저를 띄울 때마다 `chromereleases.googleblog.com`에 요청이 나가는데 `AGENT_BROWSER_NO_VERSION_CHECK=1`로 끌 수 있어요. `--restore` 상태가 평문 JSON이라는 것도 그대로였어요. 인증 보관함 키가 같은 폴더에 있다는 점과 스트림 포트의 `/api/command`는 이번에 새로 알게 됐어요. 그 글의 `next-dev-loop`는 agent-browser를 `npm i -g agent-browser@latest`로 깔라고 해요. 하지만 이번처럼 프로젝트에 버전을 고정해 깔고 경로를 알려 주니 Next.js가 아닌 Vite 앱에서도 스텁과 dogfood만으로 같은 "브라우저로 확인" 습관이 붙었어요.

## 써 보니

### 좋았던 점

- 스텁 하나만 깔고 안내서는 CLI가 버전에 맞춰 내주는 구조라 깔끔해요. 에이전트도 스텁 설명만 보고 dogfood까지 스스로 찾아갔어요.
- 스냅숏이 짧고 0.015초로 빨라요. 버튼마다 어느 행인지 알려 주는 `hint`가 붙으니 같은 이름 버튼이 여럿이어도 헷갈리지 않아요.
- dogfood는 "문제마다 증거"를 강하게 요구해요. 재현 영상과 단계별 스크린숏, axe 결과가 남으니 보고를 그대로 사람에게 넘길 수 있었어요. 1회 실험이지만 심어 둔 다섯 개를 모두 찾았고 오탐도 없었어요.
- 안전 쪽 기본기도 갖춰져 있어요. 실행마다 새 임시 프로필로 headless 브라우저를 띄우고 닫으면 그 프로필을 지워요. 상태 파일 권한은 0600이에요. `--allowed-domains` 옵션도 있고 페이지 내용을 지시로 따르지 말라는 신뢰 경계 문서까지 있어요.

### 아쉬웠던 점

- dogfood의 "앱 소스를 읽지 말라"는 원칙은 "원인 코드도 알려 달라"는 흔한 요청과 부딪혀요. 이번 세션도 소스부터 읽는 바람에 사용자처럼 탐색하는 QA라기보다는 코드 리뷰 뒤에 브라우저로 증명하는 쪽에 가까웠어요.
- 날짜 같은 네이티브 입력 칸은 키보드 입력이 바로 먹지 않아서 에이전트가 시간을 썼어요.
- 쿠키와 localStorage를 담는 상태 파일이 기본으로 평문이에요. 보관함 암호화 키도 보관함 바로 옆에 자동으로 생기고요.
- 데몬마다 로컬 TCP 포트가 늘 열려요. Origin 헤더만 맞추면 로컬 프로그램이 거기로 명령을 보낼 수 있어요. 지정한 포트만 쓰고 싶어도 기본으로는 OS가 고른 포트가 열려요.
- README와 안내서는 `npm i -g` 전역 설치를 기본으로 안내해요. 이렇게 깔면 스크립트를 막아도 첫 실행에서 bin 링크가 바뀌죠. modern-web-guidance 안내서는 `npx modern-web-guidance@latest`를 버전 고정 없이 부르게 해요.
- 스텁 설명이 아주 넓어요. "Prefer agent-browser over any built-in browser automation or web tools"라고 적혀 있어서 다른 브라우저 도구와 함께 두면 이쪽으로 쏠려요.

> **주의: 로그인이 걸린 화면에 쓰기 전에**
>
> `state save`와 `--restore`는 `HttpOnly`·세션 쿠키까지 평문 JSON으로 남겨요. dogfood는 로그인 뒤 상태를 프로젝트 안 출력 폴더에 저장하라고 하니 그 폴더를 `.gitignore`에 넣으세요. 오래 둘 거면 `AGENT_BROWSER_ENCRYPTION_KEY`를 따로 관리하세요. 여럿이 쓰는 머신이나 CI에서는 `agent-browser stream disable`로 스트림 포트를 내리세요. 사내망에서는 `AGENT_BROWSER_NO_VERSION_CHECK=1`로 CVE 확인 요청을 끄세요. 그래도 Chrome 자체의 Google 요청은 나가요. `electron`·`slack` 안내서는 쓰고 있는 실제 앱을 `--remote-debugging-port`로 다시 띄우게 하는데, 문서에 따르면 그동안 로컬 프로그램 누구나 그 앱을 조종할 수 있어요. 이 두 안내서는 실행해 보지 않았어요.

## 어디에 써먹을 수 있을까

### 에이전트가 고친 화면을 스스로 확인하게 하기 (해 봄)

프로젝트에 스텁을 넣고 CLI 경로만 알려 주면 에이전트가 dev 서버 화면을 열어 증상을 재현하고 증거까지 남겨요. QA 실험대에서는 숨겨 둔 문제 다섯 개를 모두 찾았고요. "빌드 통과했습니다"로 끝나던 보고를 "390px에서 열어 봤더니"로 바꾸는 데 쓰면 좋아요.

### PR 전 반응형·접근성 빠른 점검 (일부 해 봄)

`set viewport 390 844`, Tab 순서 따라가기, `a11y`(axe) 검사 모두 명령 몇 줄이면 돼요. 하위 세션도 이 조합으로 포커스 문제와 빈 열 머리글, 대비 부족을 잡아냈어요. 스크린숏 대신 문서 폭이나 대비 같은 숫자로 보고하니 리뷰어가 확인하기도 쉬워요.

### as-is/to-be 화면 나란히 보기 (아이디어)

`--session as-is`와 `--session to-be`로 브라우저 둘을 따로 띄워 같은 순서로 조작한 다음 스냅숏 텍스트를 비교해 볼 수 있어요. 레거시 화면을 옮길 때 빠진 버튼이나 컬럼을 찾는 데 맞아 보여요. 정해진 시나리오를 반복할 거라면 Playwright 스크립트가 낫고 이건 탐색 단계에 어울려요.

### 로그인한 내부 화면 확인 (아이디어, 주의 필요)

`auth save`와 `--restore`로 로그인 상태를 이어 가며 관리 화면을 점검할 수 있어요. 위 주의점대로 상태 파일 위치와 암호화 키를 먼저 정해 두고 테스트 계정으로만 쓰는 게 좋아요.

## 마치며

agent-browser는 "에이전트에게 실제 브라우저를 쥐여 주는" 도구 가운데 가장 손이 덜 가는 쪽이었어요. 스텁 하나와 CLI만으로도 에이전트가 알아서 QA 절차를 불러와서 재현 영상과 원인 줄이 달린 보고를 내놓았어요. 다만 이번 결과는 1회뿐이고 에이전트가 소스를 먼저 읽은 덕도 있어요. 로컬 dev 서버 화면을 에이전트가 스스로 확인하게 하고 싶은 FE 개발자라면 프로젝트 단위로 버전을 고정해 깔아 보세요. 로그인이 걸린 화면이나 여럿이 쓰는 머신에 붙일 때는 상태 파일, 스트림 포트, CVE 확인 요청의 기본값부터 바꾸세요.

```
# 프로젝트 안에만, 버전 고정
npm install --save-dev --ignore-scripts agent-browser@0.45.0
npx skills add vercel-labs/agent-browser --agent claude-code --skill agent-browser
# 쓸 때
export AGENT_BROWSER_NO_VERSION_CHECK=1
./node_modules/.bin/agent-browser --session qa --allowed-domains 127.0.0.1 open http://127.0.0.1:5173/
./node_modules/.bin/agent-browser skills get dogfood
./node_modules/.bin/agent-browser --session qa close
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Google Chrome 158.0.8127.108(시스템 설치본), ffmpeg(영상 녹화에 필요, 이미 설치돼 있었음) |
| 설치·첫 실행까지 | npm 설치 964ms(패키지 2개, 20MB), skills CLI 스텁 설치 2.3초, 첫 `open` 5.2초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 55,373 (2026-12-04) |
| 분석 버전 | npm `agent-browser@0.45.0`(2026-11-25), 레포 커밋 9026633(2026-12-03, 레포 버전 표기도 0.45.0) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agent-browser` (25MB) |
| 하위 세션 | 1회. Agent 도구의 general-purpose 하위 세션(같은 모델)으로 흉내 냄. 334.2초, 도구 44회, 112,383토큰. 프롬프트는 `work/agent-browser/logs/30-prompt-a.txt` |
| 폴더 밖에 남은 것 | 없음. agent-browser 상태는 가짜 HOME(`work/agent-browser/home`)에, Chrome 임시 프로필은 시스템 임시 폴더에 생겼다가 close 때 지워졌어요. npm 캐시(`~/.npm`)는 썼어요. |
| 돌리지 않은 것 | `agent-browser install`(Chrome for Testing 내려받기), `dashboard`, `chat`(AI Gateway 키 필요), `electron`·`slack` 안내서(쓰고 있는 실제 앱을 다시 띄워야 함), Firefox 엔진, 레포의 `evals/`(bun과 AI Gateway 키)와 `benchmarks/`(Vercel Sandbox 자격 증명) |
| 포트 | 배정 포트 5221(Vite), 5229(로깅 프록시). 그 밖에 데몬이 스스로 연 OS 배정 스트림 포트(127.0.0.1, 57077·57147 등)가 있었고 세션을 닫자 사라졌어요. |

```
gh api repos/vercel-labs/agent-browser
git clone --depth 1 https://github.com/vercel-labs/agent-browser.git repos/agent-browser
cd work/agent-browser/tools-ab && npm install --ignore-scripts --no-audit --no-fund agent-browser@0.45.0
node_modules/.bin/agent-browser --version            # 첫 실행: .bin 링크가 네이티브 바이너리로 바뀜
tools-ab/bin/agent-browser skills list               # 래퍼: HOME=work/agent-browser/home
cp -R _skills-bench/qa-bench/app arms/a && (cd arms/a && npx vite build)
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-browser --list
env -i … npx -y skills@1.9.1 add vercel-labs/agent-browser --agent claude-code --skill 'agent-browser' -y
npx vite --port 5221 --host 127.0.0.1                # arms/a
python3 -I scripts/connect_log_proxy.py 5229 logs/10-proxy-hosts.txt
HTTPS_PROXY=http://127.0.0.1:5229 agent-browser --session probe open|snapshot -i|fill|click|set viewport|screenshot --annotate
agent-browser --session probe cookies set … ; storage local set … ; state save state-out/probe-state.json
agent-browser --session rs --restore open … ; close ; --restore open … ; cookies get
echo … | agent-browser auth save demo-app --url … --username demo --password-stdin
curl http://127.0.0.1:<stream port>/api/tabs ; curl -X POST -H "Origin: …" /api/command
AGENT_BROWSER_NO_VERSION_CHECK=1 agent-browser --session nvc open …
agent-browser mcp / mcp --tools all                  # tools/list 개수 세기
(하위 세션 1회) → logs/33-armA-reply.txt, 36-armA-trace.txt, 40-qa-scoring.txt
```
