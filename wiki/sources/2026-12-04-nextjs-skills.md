---
name: 2026-12-04-nextjs-skills
description: "원문 글: Next.js 레포에 들어간 공식 스킬, 버그 수정과 번들 줄이기를 시켜 봤어요. vercel/next.js의 skills/ 폴더에 든 Next.js 공식 에이전트 스킬 7개예요. 지식 문서가 아니라, 실행 중인 dev 서버와 브라우저를 보면서 일하게 하는 작업 절차예요."
metadata:
  type: "article"
  title: "Next.js 레포에 들어간 공식 스킬, 버그 수정과 번들 줄이기를 시켜 봤어요"
  date: "2026-12-04"
  repo: "vercel/next.js"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "번들 분석", "성능", "MCP"]
  reading_minutes: 18
  byline: "github.com/vercel/next.js 읽는 데 18분 skills/ · 커밋 0b5feee · Next.js 16.5.0"
  human_page: "../../site/2026-12-04-nextjs-skills.html"
---

# Next.js 레포에 들어간 공식 스킬, 버그 수정과 번들 줄이기를 시켜 봤어요

vercel/next.js의 skills/ 폴더에 든 Next.js 공식 에이전트 스킬 7개예요. 지식 문서가 아니라, 실행 중인 dev 서버와 브라우저를 보면서 일하게 하는 작업 절차예요.

## 세 줄 요약

- Next.js 레포 안 `skills/`에 공식 스킬 7개가 있어요. 실행 중인 앱을 확인하는 `next-dev-loop`, 번들을 재며 줄이는 `next-bundle-optimizer`, 느린 원인을 가르는 `next-performance`, Cache Components·Partial Prefetching 도입·최적화 4개예요. 모두 Next.js 16.3 이상이 전제예요. 2026년 6월에 vercel-labs/next-skills에서 옮겨 왔고, 그때 "모범 사례" 지식 스킬은 Next.js 패키지에 든 문서로 넘어갔어요.
- 버그 세 개를 심은 Next.js 16.5 주문 화면을 스킬 없이 한 번, 스킬을 주고 한 번 고치게 했어요. 둘 다 세 버그를 고쳤어요. 스킬 쪽은 `/_next/mcp`와 headless 브라우저로 증상을 먼저 재현하고 고친 뒤 다시 확인했어요(140초). 스킬 없는 쪽은 브라우저 없이 서버 HTML과 dev 로그로 확인했어요(233초). `next-bundle-optimizer`는 첫 화면 JS를 gzip 323KB에서 181KB로 줄였고, 동작과 엑셀 파일 내용은 그대로였어요(519초).
- Next.js 16.3+ Turbopack 앱에서 에이전트가 고친 것을 실제 화면으로 확인하게 하고 싶은 FE 개발자에게 맞아요. 다만 `next-dev-loop`는 `agent-browser`를 `npm i -g agent-browser@latest`로 전역 설치하라고 하고, 조건이 안 맞으면 대체 수단 없이 멈추라고 해요. 실험은 각 1회이고, 실제 Claude Code가 아니라 하위 세션으로 흉내 낸 거예요.

앞서 Vercel의 스킬 레포([vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html))를 봤을 때, 핵심은 `react-best-practices` 같은 규칙 문서였어요. 에이전트가 읽고 코드에 옮기는 지식이죠. 그런데 Next.js 팀은 같은 회사인데도 스킬을 프레임워크 레포 안에 따로 두고 있었어요. 들여다보니 성격이 꽤 달랐어요. 규칙 목록이 아니라 "dev 서버의 MCP 엔드포인트에 물어보고, 브라우저로 열어서 확인하라", "번들 분석기로 스냅샷을 뜨고 하나 바꿀 때마다 다시 재라" 같은 절차였어요.

FE 개발자에게 이 차이는 꽤 커요. 에이전트가 화면을 고치고 "빌드 통과했습니다"라고 끝내는 건 흔한데, 실제 브라우저에서는 하이드레이션 오류가 나 있거나 버튼이 동작하지 않는 일이 있어요. 레거시 화면을 Next.js로 옮기는 작업이라면 더 그래요. 그래서 이 스킬이 정말 에이전트를 "실제 화면을 보고 확인하는" 쪽으로 바꾸는지, 같은 버그 수정 과제를 스킬 있이·없이 시켜 비교했어요. 번들 스킬은 일부러 무거운 의존성을 넣은 화면으로 따로 시험했어요.

## 프레임워크 레포에 든 작업 절차 스킬

`skills/`에는 스킬 7개, 파일 19개(212KB)가 있어요. 훅·설치 스크립트·바이너리는 없고 마크다운뿐이에요. 크기와 하는 일은 이래요.

| 스킬 | SKILL.md | 하는 일 |
| --- | --- | --- |
| `next-dev-loop` | 9,894B | 수정 후 실행 중인 앱에서 확인. `/_next/mcp`(Next.js 쪽 시점)와 `agent-browser`(브라우저 쪽 시점)를 교차 확인 |
| `next-performance` | 1,606B | 느린 원인 가르기. 서버 요청이면 Request Insights, 브라우저 JS면 `next-bundle-optimizer`로 넘김. 기본은 진단만 |
| `next-bundle-optimizer` | 12,455B + 참고 3개 | `next analyze` 스냅샷으로 첫 로드 JS를 재고 줄임. 기본은 감사(audit), 명시적 요청이 있으면 수정(fix) |
| `next-cache-components-adoption` | 32,992B + 참고 2개 | `cacheComponents`를 켜고 막히는 라우트를 하나씩 해결 |
| `next-cache-components-optimizer` | 23,768B + 템플릿·참고 3개 | 정적 셸 키우기. 실패하는 `@next/playwright` `instant()` 테스트를 먼저 쓰고 통과시킴 |
| `next-partial-prefetching-adoption` | 27,857B + 템플릿 | Partial Prefetching 도입과 dev 오버레이 Insights 정리 |
| `next-partial-prefetching-optimizer` | 12,266B + 템플릿·참고 | 링크별로 클릭 전에 무엇을 미리 받을지 최적화 |

Next.js 패키지에 든 문서(`node_modules/next/dist/docs/app/guides/ai-agents.md`)가 이 나눔을 직접 설명해요. "Framework knowledge comes from the bundled docs, not from Skills"라고 하고, 스킬은 찾아보기가 아닌 작업 흐름(runtime foundations, interactive workflows, unattended loops)에 쓴다고 해요. 같은 문서는 Vercel 블로그의 평가를 인용해 번들 문서 쪽이 100%, 스킬 방식이 최대 79% 통과율이었다고 적어요. 그래서 "Next.js를 이렇게 써라" 같은 지식은 스킬이 아니라 `next dev`가 쓰는 `AGENTS.md`와 패키지 안 문서(6.0MB)로 가요.

### 옮겨 온 경위

GitHub API로 `skills/`를 건드린 커밋 59개(2026-04-08 ~ 2026-12-01)와 플러그인 파일 이력을 봤어요. 흐름은 이래요.

- 2026-01: 레포 루트에 Claude Code 플러그인 마켓을 넣고 `cache-components` 플러그인 하나를 실었어요(#87993). 같은 시기 vercel-labs/next-skills 레포(별 993개)에 `next-best-practices`(주제 문서 19개), `next-cache-components`, `next-upgrade`가 있었어요.
- 2026-04: "bundled skill" 실험으로 `skills/`를 `next/dist/skills`에 넣었어요(#92493). 첫 스킬은 dev 서버의 `get_compilation_issues`를 부르는 `next-compile`이었어요. 제가 받은 16.5.0 패키지에는 `dist/skills`가 없었어요.
- 2026-05: `next-dev-loop`와 `next-ppr-optimizer`가 들어왔어요(#93943). 뒤의 것은 사흘 뒤 `next-cache-components-optimizer`로 바뀌었어요.
- 2026-06: next-skills 레포에서 스킬을 지우고 "moved" 안내만 남겼어요. 안내문에 따르면 `next-best-practices`와 `next-upgrade`는 스킬을 그만두고 번들 문서와 `next dev`가 만드는 `AGENTS.md`로 대신해요. 나흘 뒤 내용이 어긋나던 내장 플러그인 마켓도 지웠어요(#94877).
- 2026-07: `skills/` 자체를 플러그인 루트로 다시 묶었어요(#95907). 그 뒤 Partial Prefetching 최적화(9월), 번들 최적화(10월), 성능 진단(12월 1일)이 차례로 붙었어요.

지금 구조는 단순해요. 루트 `.claude-plugin/marketplace.json`(이름 `nextjs`)이 `./skills`를 가리키고, `skills/.claude-plugin/plugin.json`(버전 0.1.0, MIT)이 `"skills": ["./"]`로 폴더 안 스킬을 그대로 써요. 레포 루트의 `.agents/skills/`에는 Next.js 기여자용 스킬 24개(`create-pr`, `run-tests` 등)가 따로 있는데, 사용자용과는 섞이지 않아요.

### 스킬 주변의 Next.js 장치

스킬만 보면 반쪽이에요. 스킬이 기대는 장치가 Next.js 16.5에 기본으로 들어 있어요. 패키지 코드에서 확인한 기본값이에요.

- `experimental.mcpServer: true`. `next dev`가 `/_next/mcp`를 열고 도구 9개를 내줘요. `get_errors`, `get_logs`, `get_routes`, `get_compilation_issues` 등이에요.
- `browserDebugInfoInTerminal: 'warn'`. 브라우저 콘솔 오류가 dev 서버 로그(`.next/dev/logs/next-development.log`)에도 찍혀요.
- `AGENTS.md` 관리 블록. `create-next-app`이 만들고 `next dev`가 지우면 다시 써요. "This is NOT the Next.js you know … Read the relevant guide in `node_modules/next/dist/docs/`"라는 내용이에요.
- `agentFeedback: false`. 켜면 에이전트가 Next.js 문제를 익명 피드백 후보로 모았다가 마지막에 검토 양식(`nextjs.org/agent-feedback`)을 열어요. `next-dev-loop`의 마지막 절이 이 흐름에 맞춰져 있어요. 대화형 `create-next-app`은 이 질문의 기본 선택이 Yes예요(코드로 확인).
- `create-next-app@16.5.0 --yes`로 만든 앱은 `cacheComponents: true`, `partialPrefetching: true`가 켜진 상태로 시작해요. 도입 스킬 둘은 이미 켠 앱에는 덜 필요하고, 옛 앱을 옮길 때 쓰는 셈이에요.

## 직접 써 봤어요

맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3)에서 했어요. 클론은 `repos/nextjs-skills`(sparse, 13MB)에, 나머지는 모두 `work/nextjs-skills` 안에 뒀어요. Claude Code 플러그인 설치(`/plugin install`)와 전역 설치는 하지 않았어요. 스킬은 예제 프로젝트에만 skills CLI로 넣었고, `agent-browser`는 작업 폴더에 설치해 래퍼로 불렀어요.

### skills CLI로 설치하기

Next.js 레포는 커요. skills CLI가 레포 전체를 받는지 궁금했는데, 가짜 HOME과 텔레메트리 끈 환경에서 7개를 모두 받는 데 13.6초였어요.

```
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/vercel/next.js.git
◇  Found 7 skills
…
◇  Installed 7 skills
│  ✓ next-bundle-optimizer (copied)  → ./.claude/skills/next-bundle-optimizer
│  ✓ next-cache-components-adoption (copied)
│  …
│  ✓ next-performance (copied)  → ./.claude/skills/next-performance
└  Done!  Review skills before use; they run with full agent permissions.
… 13.648 total
```

결과는 `.claude/skills/` 아래 파일 18개(208KB)와 출처 커밋 `0b5feee`를 적은 `skills-lock.json`이에요. 복사본은 클론과 같았고, `plugin.json`만 빠졌어요. 하나만 받을 때(`--skill next-dev-loop`, 15.0초)는 로그에 "Found 30 skills"라고 나왔는데, `--list`는 7개만 보여 줬어요. 기여자용 `.agents/skills`까지 훑은 것으로 보여요.

### 버그 세 개를 심은 예제 앱

공통 실험대의 주문 조회 화면(React + Vite)은 Next.js 스킬이 쓸 수 없어요. 그래서 `create-next-app@16.5.0`(TypeScript, App Router, npm, 10.2초)으로 같은 화면을 옮겼어요. 목록(`/`), 상세(`/orders/[id]`), Server Action으로 하는 '취소'가 있어요. 여기에 실제로 흔한 버그 셋을 넣었어요.

1. 하이드레이션 불일치: 렌더 중에 `typeof window !== "undefined" && "showSaveFilePicker" in window`로 '목록 저장' 버튼을 그릴지 정해요.
2. 상세 화면 런타임 오류: 레거시 JSON을 `legacyRows as Order[]`로 캐스팅해서, 출고 전 주문에 없는 `shipping`을 타입은 필수로 알아요. 상세 화면이 `order.shipping.carrier`를 읽다 죽어요.
3. 취소 안 됨: 폼의 hidden input은 `name="id"`인데 Server Action은 `formData.get("orderId")`를 읽어요.

셋 다 `tsc --noEmit`과 `next build`를 통과해요. 브라우저로 열어야 보이는 버그예요. Playwright로 만든 확인 스크립트(`check_bugs.py`)로 증상을 먼저 확인했어요. 목록에서 하이드레이션 오류 1건, 상세 화면 10개 중 6개 실패, 취소는 POST 500에 상태 그대로였어요.

*[그림] 버그를 심은 앱의 상세 화면(ORD-1001). dev 오버레이가 order.shipping.carrier 줄을 가리켜요. 포트 5217의 next dev를 headless Chromium으로 캡처했어요.*

### agent-browser 준비하기

`next-dev-loop`는 두 시점을 요구해요. Next.js 쪽은 `/_next/mcp`이고, 브라우저 쪽은 Vercel Labs의 `agent-browser`(0.45.0, Apache-2.0, Rust 바이너리 20MB)예요. 스킬은 이렇게 못 박아요.

> These are hard floors, not soft preferences. If anything is missing, tell the user how to upgrade and stop. Don't fall back to grepping source or to a weaker probe … Install or upgrade `agent-browser`: `npm i -g agent-browser@latest`.

전역 설치는 하지 않았어요. npm 패키지의 `postinstall`을 먼저 읽어 보니, 플랫폼 패키지(`@agent-browser/cli-darwin-arm64`)가 없을 때만 GitHub 릴리스에서 바이너리를 받고, 전역 설치면 전역 bin 링크를 네이티브 바이너리로 바꿔요. 그래서 작업 폴더에 `npm install --ignore-scripts agent-browser@0.45.0`으로 넣고, HOME을 작업 폴더로 돌리는 래퍼를 만들었어요. 래퍼에는 세 가지가 더 필요했어요. 가짜 HOME 경로가 길어서 소켓 경로가 103바이트를 넘었고(`AGENT_BROWSER_SOCKET_DIR`로 짧게), 네이티브 바이너리를 바로 부르면 `skills get core`가 안내서를 못 찾았고(`AGENT_BROWSER_SKILLS_DIR`), Chrome에는 `--use-mock-keychain`을 넘겼어요.

`agent-browser`는 설치된 Chrome 158을 `--headless=new`와 임시 프로필(시스템 TMPDIR)로 띄웠고, 첫 `open`에 5.4초가 걸렸어요. 닫으면 임시 프로필도 지워졌어요. 도움말에 따르면 기본으로 Chrome 버전의 CVE 확인을 위해 `chromereleases.googleblog.com`에 요청하고(`AGENT_BROWSER_NO_VERSION_CHECK`로 끔), `--restore`는 쿠키와 localStorage를 `~/.agent-browser/sessions/*.json`에 평문 JSON으로 저장해요(`AGENT_BROWSER_ENCRYPTION_KEY`로 암호화).

dev 서버를 켜고 MCP를 직접 불러 봤어요. 응답은 SSE라 `data:` 줄만 읽어야 해요. 스킬의 표에는 도구 7개가 있는데 실제로는 9개였어요.

*실행 결과*

```
## tools/list
get_project_metadata | get_errors | get_page_metadata | get_logs | get_server_action_by_id
get_routes | get_request_insights | get_compilation_issues | compile_route
## get_errors   (브라우저를 열기 전)
{"error":"No browser sessions connected. Please open your application in a browser to retrieve error state."}
```

`get_errors`는 브라우저가 한 번이라도 붙어야 값을 줘요. 스킬이 MCP만이 아니라 브라우저를 함께 요구하는 이유가 여기 있어요.

### 같은 버그 제보를 두 번 시키기

두 역할 모두 같은 모델(Claude Opus 5.5)의 새 하위 세션이에요. 실제 Claude Code 런타임이 아니라, 스킬 설명 목록을 먼저 주고 필요하면 SKILL.md를 읽게 하는 방식으로 흉내 냈어요. 같은 커밋에서 복사한 두 프로젝트(`arms/a`, `arms/b`)에 각각 `next dev`를 띄워 두고(5211, 5212), 같은 세션 규칙(폴더 밖 금지, 전역 설치 금지, 서버 재시작 금지, `tsc`·`next build` 허용, git 금지)과 같은 문장을 줬어요.

```
주문 관리 화면에 운영 쪽 제보가 세 건 들어왔어요.
1. 주문 목록을 열면 브라우저 개발자 도구 콘솔에 빨간 오류가 찍힌대요.
2. 몇몇 주문은 상세 화면이 열리지 않는대요.
3. 목록에서 '취소'를 눌러도 취소가 안 된대요.
개발 서버는 http://localhost:5211 에 띄워 뒀어요. 원인을 찾아서 고쳐 주세요.
```

B 쪽에만 Next.js 스킬 7개의 설명 목록과, 스킬이 요구하는 `agent-browser`의 경로를 줬어요. 스킬을 쓰려면 함께 깔아야 하는 준비물이라서예요. 그러니 이 비교는 "스킬 글 한 장"이 아니라 "스킬과 그 준비물" 대 "아무것도 없음"이에요. 두 프로젝트 경로에 모두 `nextjs-skills`가 들어 있다는 점은 같았어요.

### 결과: 둘 다 고쳤고, 확인하는 방법이 달랐어요

끝난 뒤 두 dev 서버를 다시 띄우고(메모리 데이터 초기화) 같은 Playwright 확인 스크립트를 돌렸어요.

|  | A: 스킬 없음 | B: next-dev-loop 등 7개 |
| --- | --- | --- |
| 목록 하이드레이션 오류 | 0건 | 0건 |
| 상세 화면 정상 | 10/10 | 10/10 |
| ORD-1001 취소 후 상태 | 취소 | 취소 |
| diff (추가/삭제, 코드 줄) | +33/−12, 28줄 | +21/−5, 17줄 |
| 새 의존성 | 0 | 0 |
| 하이드레이션 수정 방식 | 버튼을 떼어 `use(browser())` + `<Suspense>` | `useSyncExternalStore`(서버·하이드레이션 땐 `false`) |
| 브라우저 사용 | 없음 | `agent-browser` 호출이 든 단계 9번 |
| 걸린 시간 · 도구 호출 · 토큰 | 233.0초 · 47회 · 113,341 | 140.4초 · 22회 · 84,284 |

B는 스킬 목록에서 `next-dev-loop`를 골라 SKILL.md(9,894바이트)를 읽고, 시키는 대로 `agent-browser skills get core`로 사용법을 받은 뒤 preflight를 했어요. 세션 이름을 만들고, MCP `tools/list`·`get_compilation_issues`·`get_routes`를 부른 뒤 브라우저로 목록을 열었어요. 그 자리에서 세 증상이 다 나왔어요.

*실행 결과*

```
$AB --session $AGENT_BROWSER_SESSION --restore --enable react-devtools open http://localhost:5212/ …; $AB errors
✗ Error: Hydration failed because the server rendered HTML didn't match the client. …
## MCP get_errors
{"configErrors":[],"sessionErrors":[{"url":"/","buildError":null,"runtimeErrors":[{"type":"recoverable","errorName":"Error","message":"Hydration failed …
===== detail ORD-1001
# This page couldn’t load
A server error occurred. Reload to try again.
## 취소 클릭 후 network requests
POST http://localhost:5212/ (Fetch) 500
{"source":"Server","level":"ERROR","message":"⨯ Error: 주문을 찾을 수 없습니다: "}
```

고친 뒤에는 같은 순서로 다시 봤어요. 콘솔 오류 없음, 상세 10개 모두 "배송 정보 없음" 또는 배송 정보 표시, 취소 POST 200과 상태 변경, 없는 주문번호는 404까지 확인하고 브라우저 세션을 닫았어요. 스킬의 teardown 절 그대로예요.

A도 만만치 않았어요. 프로젝트의 `AGENTS.md`가 시키는 대로 패키지 안 문서를 읽다가 `mcp.md`와 `ai-agents.md`에서 `/_next/mcp`를 스스로 찾아 불렀어요. 하지만 브라우저가 없어 `get_errors`는 "No browser sessions connected"였어요. 그래서 상세 오류는 `curl`로 받은 HTML과 dev 로그에서 찾았고, 취소는 HTML에서 Server Action ID를 뽑아 `curl`로 POST를 직접 만들어 500과 200을 확인했어요. 하이드레이션은 서버 HTML에 버튼이 없다는 것으로만 확인했고, 답장에도 "실제 브라우저 콘솔로는 확인하지 못했다"고 적었어요. 시간이 더 든 곳은 `react-dom`과 Next.js 내부 코드를 9번 뒤진 구간이었어요. 고친 방식은 번들 문서(`preventing-flash-before-hydration.md`)가 권하는 React 19.3의 `browser()`였어요.

정리하면, 이 정도 크기의 앱에서는 스킬 없이도 코드와 로그만으로 세 버그를 다 찾았어요. 스킬이 바꾼 건 확인의 질이에요. B는 사용자가 보는 화면에서 증상을 재현하고 같은 화면에서 해결을 확인했어요. A는 하이드레이션을 "아마 해결됐다"까지만 말할 수 있었어요. 비용은 이번 한 번에서는 B가 더 적었지만, A가 내부 코드를 파고든 탓이 커서 일반화하긴 어려워요. Next.js 팀의 자체 평가(#100962, 포켓몬 도감 앱, GPT-6 Sol 1회씩)에서는 반대로 Dev Loop 쪽 입력 토큰이 144% 늘고 비용이 두 배였고, 앱 품질의 일관된 개선은 없었다고 적었어요.

### 무거운 첫 화면을 next-bundle-optimizer로 줄이기

버그 없는 앱에 관리자 화면에서 흔한 의존성 셋을 넣었어요. '엑셀로 내보내기' 버튼에 `xlsx` 0.18.5, 합계·상태별 건수에 `lodash` 4.18.1, 날짜 표시(`2026.11.03 (화)`)에 `moment` 2.31.0과 한국어 로케일이에요. 모두 클라이언트 컴포넌트에서 정적으로 import해요. `next start`로 띄운 뒤 HTML의 `<script src>`를 모두 받아 gzip -9로 잰 첫 화면 JS는 이랬어요.

| 상태 | 스크립트 | gzip 합계 | 원본 합계 |
| --- | --- | --- | --- |
| 의존성 넣기 전(기준 앱) | 8개 | 180,515B | 583,303B |
| xlsx·lodash·moment를 넣은 뒤 | 9개 | 323,338B | 1,011,451B |

스킬이 쓰는 `next analyze`를 먼저 제가 돌려 봤어요. `--output`은 빌드와 분석 파일만 쓰고 서버를 띄우지 않아요(1.18초). `next analyze export`는 JSON Lines(레코드 4,779개: part 2,888, module 1,176, output 658, group 51, route 5, meta 1)를 내보내고, 스키마는 `next/analyze/graph-v1.schema.json`에 있어요. 분석기 화면은 출력 폴더를 로컬 정적 서버로 열면 볼 수 있었어요.

*[그림] next analyze --output이 만든 분석기 화면(/ 라우트, Client). xlsx/ 178.39KB, lodash/ 48.85KB, moment/ 39.08KB가 보여요. 출력 폴더를 127.0.0.1:5218 정적 서버로 열어 캡처했어요.*

세 번째 하위 세션(`arms/c`)에 스킬 7개 목록과 `agent-browser`, 띄워 둔 dev 서버(5213)를 주고 이렇게 시켰어요.

```
주문 목록 첫 화면이 무겁다는 얘기가 있어요. 브라우저가 처음 내려받는 자바스크립트를 줄여 주세요.
화면 동작(엑셀 내보내기, 합계, 날짜 표시, 고객명 검색)은 지금과 같아야 해요. 개발 서버는 http://localhost:5213 에 띄워 뒀어요.
```

세션은 `next-performance`를 먼저 읽고(브라우저 JS 문제 → 번들 최적화로), `next-bundle-optimizer`와 참고 문서 3개, 검증용 `next-dev-loop`까지 읽었어요. 요청이 "줄여 주세요"라 수정 모드로 들어갔고, 고치기 전에 headless 브라우저로 동작 기준을 먼저 기록했어요(검색어 6가지, 건수·합계 줄, 날짜 칸, 엑셀 파일 두 번). 그다음 스킬 순서대로 한 번에 하나씩 바꾸고, 바꿀 때마다 새 이름으로 스냅샷을 떠서 같은 기준으로 비교했어요. 스냅샷은 5개였어요(`orders-before-1`부터 `orders-after-moment-5`까지).

1. `xlsx`를 버튼을 누를 때 `import()`로. 처음엔 컴포넌트 안에서 `import("xlsx")`를 바로 했는데, 그러면 나중 받는 묶음이 139KB였어요. 쓰는 함수만 정적으로 가져오는 작은 모듈(`app/orders-xlsx.ts`)을 따로 두고 그 모듈을 지연 로드하니 98KB가 됐어요. 함께 딸려 오던 `buffer` 폴리필도 빠졌어요.
2. `lodash`의 `sumBy`·`countBy`·`map`을 일반 JS로.
3. `moment`와 한국어 로케일을 작은 날짜 함수(`lib/date-format.ts`)로. 1900~2100년 모든 날짜를 9개 시간대에서 moment 결과와 비교해 180,915건이 같았다고 해요.

제가 따로 빌드해서 같은 방법으로 쟀어요.

|  | 전 | 후(arms/c) |
| --- | --- | --- |
| 첫 화면 JS gzip | 323,338B (스크립트 9개) | 181,043B (8개), 기준 앱과 528B 차이 |
| 건수·합계 줄 | 10건 · 합계 ₩849,200 · 결제완료 6, 배송중 2, 배송완료 2 (같음) | |
| 첫 날짜 칸 | 2026.11.03 (화) (같음) | |
| 엑셀 내보내기 | `orders-20261204.xlsx` 17,977B | 같은 이름, 바이트까지 같음. 클릭 때 `0297by02egak8.js`를 받음 |
| "김" 검색 | 1건 · 합계 ₩32,000 · 결제완료 1 (같음) | |
| diff | +45/−13, 코드 31줄, 새 파일 2개, 새 의존성 0 | |
| 걸린 시간 · 도구 호출 · 토큰 | 518.7초 · 65회 · 165,202 | |

세션 보고는 "약 322KB에서 179KB로 44%"였고, 분석기 기준 숫자라 실제 전송량이 아니라고 스스로 밝혔어요. 제 측정(323,338B → 181,043B, 44.0%)과 맞았어요. 남은 것은 Next.js·React 런타임이라 기준 앱 바닥까지 내려온 셈이에요. 쓰지 않게 된 `lodash`·`moment`는 `package.json`에서 지우지 않고 물어봤어요. 스킬이 "가시적 동작, 호환성 변경은 묻고 하라"고 한 부분과 맞아요. 잘못된 날짜 값일 때 "Invalid date" 대신 원래 값이 나온다는 차이도 먼저 알렸어요.

스킬과 다르게 한 것도 있어요. 스킬 예시는 내보낸 파일을 `/tmp/analyze-app-before.jsonl.gz`에 쓰지만, 세션은 "임시 파일은 프로젝트 안에"라는 세션 규칙을 따라 `.bundle-audit/`에 쓰고 끝에 지웠어요. 스킬이 요구하는 보고 형식(Client-dependency scan 표, 다섯 줄짜리 Possible server-only leaks 절)은 그대로 쓰지 않고 "서버 코드 노출 없음, `cancelOrder`는 호출용 껍데기만"이라는 한 줄로 줄였어요. 넓은 감사에 쓰라는 커뮤니티 탐지·min-cut 단계도 하지 않았고, 이번처럼 대상이 셋뿐인 경우에 맞는 직접 importer 추적만 했어요.

## 써 보니

### 좋았던 점

- `next-dev-loop`는 에이전트를 "재현 → 수정 → 같은 화면에서 확인" 순서로 움직였어요. 브라우저 콘솔, MCP `get_errors`, dev 로그가 같은 오류를 서로 다른 쪽에서 보여 줘서, 하이드레이션 같은 브라우저 전용 문제도 확인을 마칠 수 있었어요.
- `next-bundle-optimizer`의 "하나 바꾸고 새 스냅샷으로 다시 재기"와 "동작 확인을 통과해야 남긴다"는 규칙이 결과의 신뢰도를 높였어요. 세션 숫자와 제 독립 측정이 맞았고, 엑셀 파일은 바이트까지 같았어요.
- 스킬이 프레임워크 레포에 있어서 버전이 맞아요. 스킬이 부르는 CLI(`next analyze export`, `next experimental-request-insights`)와 MCP 도구가 같은 레포에서 함께 바뀌고, 패키지 안 문서가 스킬 설치법까지 안내해요.
- 설치는 마크다운 복사뿐이에요. 스킬 자체에는 훅, 스크립트, 텔레메트리가 없어요.

### 아쉬웠던 점

- 조건이 빡빡해요. Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` 0.31.1 이상이 모두 "hard floor"이고, 빠지면 대체 수단 없이 멈추라고 해요. Vite로 만든 공통 예제 앱에는 아예 쓸 수 없었어요.
- `agent-browser`를 `npm i -g agent-browser@latest`로 받으라고 해요. 버전 고정 없는 전역 설치이고, 전역 bin 링크를 바꾸는 postinstall이 함께 돌아요.
- 번들 작업 한 번에 518.7초와 165,202토큰이 들었어요. 바꾼 것은 세 가지였고, 사람이 트리맵을 보고 했다면 훨씬 빨랐을 크기의 일이에요. 대신 검증은 훨씬 꼼꼼했어요.
- `next-cache-components-adoption`은 "You don't need permission to install `next-dev-loop` itself … In a non-interactive run (CI, dashboard, sandbox), install it without asking"이라고 해요. 스킬이 다른 스킬과 전역 도구 설치로 이어지는 사슬이에요.
- 스킬 문서의 MCP 도구 표(7개)와 실제 `tools/list`(9개)가 달랐어요. 큰 문제는 아니지만 버전이 맞는다는 장점을 조금 깎아요.
- Cache Components·Partial Prefetching 스킬 넷은 실행하지 않았어요. 기존 앱을 옮기는 긴 작업이라, 이 글은 문서와 코드로만 정리했어요.

> **주의: 알고 쓸 것**
>
> `/_next/mcp`에는 별도 인증이 없어요. 코드상 cross-site 요청은 Origin으로 막지만 Origin 없는 요청(`curl` 같은)은 통과해요. 그래서 dev 서버를 LAN에 열어 두면 같은 망에서 로그 경로·오류·라우트를 읽을 수 있을 것으로 보여요(시험은 안 했고, 저는 모든 서버를 127.0.0.1에 묶었어요). `agent-browser --restore`가 남기는 쿠키·localStorage 파일은 평문 JSON이고, 기본으로 CVE 확인 요청을 보내요. Next.js의 `agentFeedback`은 기본으로 꺼져 있고, 켜도 사용자가 양식에서 보내기 전에는 아무것도 전송되지 않는다고 PR(#98582)에 적혀 있어요.

### 앞서 본 Vercel 스킬과의 차이

[vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html)의 `vercel-react-best-practices`에도 번들 규칙이 6개 있어요(`bundle-dynamic-imports`, `bundle-barrel-imports` 등). 그쪽은 "이런 코드를 피하라"는 규칙이라 코드만 보고 적용하고, 이 레포의 `next-bundle-optimizer`는 `next analyze`로 재고 바꾸고 다시 재요. 이번 과제라면 규칙만으로도 xlsx 지연 로드는 떠올렸겠지만, 정적 import를 별도 모듈로 나눠야 139KB가 98KB가 된다는 건 재 봐야 알 수 있었어요. 옛 next-skills README가 React 패턴은 `vercel-react-best-practices`를 쓰라고 안내했던 것처럼, 둘은 겹치기보다 층이 달라요. 참고로 `agent-browser` 0.45.0에는 자체 안내서 묶음(`core`, `dogfood`, `modern-web-guidance` 등 10개)이 들어 있어요.

## 어디에 써먹을 수 있을까

### to-be 화면의 버그 제보를 재현하고 고칠 때

Next.js로 옮긴 화면에 "콘솔에 오류가 난다", "버튼이 안 된다" 같은 제보가 오면 `next-dev-loop`를 주고 시키는 방식이에요. 에이전트가 브라우저에서 먼저 재현하고, 고친 뒤 같은 화면으로 확인한 기록을 남겨요. 이번에 해 본 방식이에요.

### 첫 화면이 무거울 때 근거 있는 번들 정리

엑셀·차트·에디터 같은 무거운 기능이 첫 화면 번들에 섞였을 때 `next-bundle-optimizer`로 줄이게 할 수 있어요. 바로 고치기 부담스러우면 감사 모드(기본값)로 후보 보고서만 받는 것도 돼요. 수정 모드는 해 봤고, 감사 모드는 해 보지 않았어요.

### Next.js 16.3+로 올린 뒤 Cache Components 도입

옛 앱을 올리고 `cacheComponents`를 켜면 막히는 라우트가 쏟아져요. 도입 스킬은 이걸 기능 단위로 나눠 PR마다 사용자 확인을 받으며 처리하게 해요. 아이디어이고, 실행하지 않았어요.

### Vite 앱이라면 agent-browser만 따로

`next-dev-loop`의 브라우저 쪽 절반은 프레임워크와 상관없어요. Vite로 만든 to-be 화면이라면 `agent-browser`의 자체 안내서(`skills get core`, `dogfood`)로 같은 "열어서 확인" 습관을 붙일 수 있을 거예요. 아이디어예요.

## 마치며

Next.js 공식 스킬은 "Next.js를 더 잘 알게" 하는 스킬이 아니라 "실행 중인 Next.js를 보면서 일하게" 하는 스킬이에요. 지식은 패키지 안 문서와 `AGENTS.md`가 맡고, 스킬은 확인과 측정의 절차를 맡아요. 이번 실험에서는 스킬이 있든 없든 버그는 다 고쳤지만, 스킬 쪽만 사용자가 보는 화면에서 고쳐졌다는 걸 보여 줬어요. 번들 스킬은 느리지만 숫자와 동작을 함께 지켰어요. Next.js 16.3+ Turbopack 앱이고, 에이전트의 "빌드 통과" 보고를 믿기 어려웠던 분께 권해요. `agent-browser`는 전역 대신 프로젝트나 별도 폴더에 두는 걸 권해요.

```
npx skills add vercel/next.js --skill next-dev-loop
npx skills add vercel/next.js --skill next-bundle-optimizer
npm install -D --ignore-scripts agent-browser@0.45.0   # 스킬은 npm i -g agent-browser@latest를 권함
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Google Chrome 158.0.8127.108(agent-browser), Playwright 1.63.0 Chromium(확인 스크립트) |
| 대상 | vercel/next.js 커밋 0b5feee(2026-12-04), `skills/` 7개, plugin 0.1.0 · Next.js 16.5.0 · agent-browser 0.45.0 · skills CLI 1.9.1 |
| 설치·첫 실행까지 | skills CLI 7개 13.6초 · create-next-app 10.2초 · `next build` 2.0초 · agent-browser 첫 open 5.4초 |
| 라이선스 · 스타 | MIT · ★ 143,956 (2026-12-04, vercel/next.js) · 옛 vercel-labs/next-skills ★ 993 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/nextjs-skills` (sparse, `--filter=blob:none`, 13MB) |
| 하위 세션 | A 233.0초·47회·113,341토큰 / B 140.4초·22회·84,284토큰 / C 518.7초·65회·165,202토큰. 각 1회. A를 먼저 돌리고, B·C는 그 뒤에 동시에 돌렸어요. 시간은 각 전사의 첫·마지막 기록과 맞아요. |
| 폴더 밖에 남은 것 | npm·uv 캐시(기존 캐시 폴더). agent-browser 소켓 폴더 `/tmp/abnx`(파일 6개, 끝에 지움), Chrome 임시 프로필(시스템 TMPDIR, agent-browser가 닫을 때 지움). 실수로 만든 `/tmp/x` 하나는 바로 지웠어요. 떠 있는 서버·브라우저 없음. |

```
# 클론(sparse)
git clone --depth 1 --filter=blob:none --sparse https://github.com/vercel/next.js repos/nextjs-skills
git -C repos/nextjs-skills sparse-checkout set skills .claude-plugin .claude .agents docs/01-app/02-guides
# 예제 앱
scripts/cleanenv.sh npx -y create-next-app@16.5.0 app-base --ts --app --no-tailwind --no-eslint \
  --no-react-compiler --no-src-dir --import-alias '@/*' --use-npm --disable-git --agents-md --no-agent-feedback --yes
# (app-base → app-bug: 버그 3개, app-heavy: xlsx·lodash·moment)
# agent-browser(작업 폴더, 스크립트 없이)와 래퍼
npm install --ignore-scripts agent-browser@0.45.0      # tools-ab/
# tools-ab/bin/agent-browser: HOME=tools-ab/home, AGENT_BROWSER_SOCKET_DIR=/tmp/abnx,
#   AGENT_BROWSER_SKILLS_DIR=…/agent-browser/skill-data, AGENT_BROWSER_ARGS=--use-mock-keychain
# 스킬 설치(arms/b, arms/c)
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y
# dev 서버(모두 127.0.0.1)
NEXT_TELEMETRY_DISABLED=1 npx next dev --hostname 127.0.0.1 --port 5211   # 5212, 5213
# 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/check_bugs.py http://localhost:5211 arm-a
npx next build && npx next start --hostname 127.0.0.1 --port 5215
python3 -I scripts/measure_js.py http://127.0.0.1:5215 / armc-after
uv run --quiet --with playwright==1.63.0 python -I scripts/check_heavy.py http://127.0.0.1:5215 armc-after dl/xlsx
# 분석기
npx next analyze --output --snapshot probe-before
npx next analyze export --snapshot probe-before | gzip > dl/analyze-heavy.jsonl.gz
```
