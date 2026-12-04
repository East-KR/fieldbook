---
name: 2026-12-04-nextjs-skills
description: "원문 글: Next.js 공식 스킬로 버그 고치기. vercel/next.js의 skills/ 폴더에는 Next.js 공식 에이전트 스킬 7개가 들어 있어요. 지식 문서는 아니고, 실행 중인 dev 서버와 브라우저를 보면서 일하게 하는 작업 절차죠."
metadata:
  type: "article"
  title: "Next.js 공식 스킬로 버그 고치기"
  date: "2026-12-04"
  repo: "vercel/next.js"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "번들 분석", "성능", "MCP"]
  reading_minutes: 18
  byline: "github.com/vercel/next.js 읽는 데 18분 skills/ · 커밋 0b5feee · Next.js 16.5.0"
  human_page: "../../site/2026-12-04-nextjs-skills.html"
---

# Next.js 공식 스킬로 버그 고치기

vercel/next.js의 skills/ 폴더에는 Next.js 공식 에이전트 스킬 7개가 들어 있어요. 지식 문서는 아니고, 실행 중인 dev 서버와 브라우저를 보면서 일하게 하는 작업 절차죠.

## 요약

Next.js 레포의 `skills/`에 든 공식 에이전트 스킬 7개예요. 지식 문서가 아니라 실행 중인 dev 서버와 브라우저를 보면서 일하게 하는 작업 절차인데, 버그 수정과 번들 줄이기를 각 1회씩 시켜 봤어요.

**판정: 조건부로 추천해요** Next.js 16.3+ Turbopack 앱에서 에이전트의 "빌드 통과" 보고를 믿기 어려웠다면 `next-dev-loop`를 권해요. 다만 `agent-browser`는 스킬이 시키는 전역 설치 대신 프로젝트나 별도 폴더에 두는 걸 권하고, 실험은 실제 Claude Code가 아닌 하위 세션으로 흉내 낸 1회예요.

### next-dev-loop는 이렇게 일해요

1. **준비 확인**: Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser`가 있는지 봐요. 빠지면 멈춰요
2. **Next.js 쪽 시점**: `/_next/mcp`에 `get_errors`, `get_routes` 같은 도구로 물어봐요
3. **브라우저 쪽 시점**: `agent-browser`가 headless Chrome으로 화면을 열어 증상을 재현해요
4. **고치기**: 코드를 고쳐요
5. **같은 화면에서 확인**: 같은 순서로 다시 보고 브라우저 세션을 닫아요

### 같은 회사인데 스킬의 성격이 달랐어요

앞서 본 vercel-labs/agent-skills는 `react-best-practices` 같은 규칙 문서가 핵심이었어요. 에이전트가 읽고 코드에 옮기는 지식이죠. 그런데 Next.js 팀은 스킬을 프레임워크 레포 안에 따로 두고 있었고, 들여다보니 규칙 목록이 아니라 절차였어요.

FE 개발자에게는 이 차이가 꽤 커요. 에이전트가 "빌드 통과했습니다"로 끝냈는데 막상 브라우저에서는 하이드레이션 오류가 나 있거나 버튼이 동작하지 않을 때가 있거든요. 그래서 이 스킬이 정말 에이전트를 실제 화면을 보고 확인하는 쪽으로 바꾸는지 보려고 했어요.

**vercel-labs/agent-skills**

- "이런 코드를 피하라"는 규칙 문서
- 코드만 보고 적용해요
- 번들 규칙이 6개 있어요

**vercel/next.js의 skills/**

- "dev 서버에 물어보고 브라우저로 확인하라"는 절차
- 실행 중인 앱을 보면서 일해요
- `next analyze`로 재고 바꾸고 다시 재요

### 지식은 문서가, 절차는 스킬이 맡아요

`skills/`에는 스킬 7개가 파일 19개, 212KB로 들어 있어요. 훅이나 설치 스크립트, 바이너리는 없고 마크다운뿐이에요. 실행 중인 앱을 확인하는 `next-dev-loop`, 번들을 재며 줄이는 `next-bundle-optimizer`, 느린 원인을 가려 넘기는 `next-performance`가 있고 나머지 4개는 Cache Components·Partial Prefetching의 도입과 최적화예요.

2026년 6월에 vercel-labs/next-skills에서 옮겨 왔는데, 그때 "모범 사례" 지식 스킬은 스킬을 그만두고 Next.js 패키지에 든 문서로 넘어갔어요. 패키지 안 문서도 "Framework knowledge comes from the bundled docs, not from Skills"라고 적고 있고요.

스킬만 보면 반쪽이에요. 스킬이 기대는 장치가 Next.js 16.5에 기본으로 켜져 있거든요.

1. **스킬 7개**: 확인과 측정의 절차. 마크다운뿐이에요
2. **`/_next/mcp`**: `next dev`가 열어 주는 도구 9개. 스킬 문서의 표에는 7개만 있었어요
3. **dev 로그**: 브라우저 콘솔 오류가 `.next/dev/logs/next-development.log`에도 찍혀요
4. **번들 문서와 `AGENTS.md`**: "Next.js를 이렇게 써라" 같은 지식은 여기로 가요

### 빌드는 통과하는 버그 셋을 심었어요

공통 실험대의 주문 조회 화면은 React + Vite라 Next.js 스킬이 쓸 수 없어요. 그래서 `create-next-app@16.5.0`으로 같은 화면을 옮기고 실제로 흔한 버그 셋을 넣었어요. 하이드레이션 불일치, 출고 전 주문에 없는 `shipping`을 읽다 죽는 상세 화면, 그리고 폼은 `name="id"`인데 Server Action은 `orderId`를 읽어서 안 되는 취소예요.

셋 다 `tsc --noEmit`과 `next build`를 통과해요. 브라우저로 열어야 보이는 버그인 거죠. Playwright 확인 스크립트로 먼저 재 보니 목록에서 하이드레이션 오류가 1건 났고 상세 화면은 10개 중 6개가 실패했어요. 취소는 POST 500에 상태가 그대로였고요.

*[그림] 버그를 심은 앱의 상세 화면(ORD-1001). dev 오버레이가 order.shipping.carrier 줄을 가리켜요.*

### 둘 다 고쳤고 확인하는 방법이 달랐어요

같은 모델 Claude Opus 5.5의 새 하위 세션 둘에 같은 제보 세 건을 줬어요. B 쪽에만 스킬 7개의 설명 목록과 `agent-browser` 경로를 줬으니, 이 비교는 "스킬과 그 준비물" 대 "아무것도 없음"이에요.

끝난 뒤 같은 확인 스크립트를 돌려 보니 둘 다 세 버그를 고쳤어요. B는 `next-dev-loop`를 골라 읽고 MCP와 브라우저로 목록을 열었는데 그 자리에서 세 증상이 다 나왔고, 고친 뒤에도 같은 순서로 다시 봤어요.

**A: 스킬 없음 (1회)**

- 233.0초 · 도구 호출 47회 · 113,341토큰
- 브라우저 없이 `curl`로 받은 HTML과 dev 로그로 확인
- 하이드레이션은 "실제 브라우저 콘솔로는 확인하지 못했다"고 답장
- `react-dom`과 Next.js 내부 코드를 9번 뒤졌어요

**B: 스킬 7개 (1회)**

- 140.4초 · 도구 호출 22회 · 84,284토큰
- `agent-browser` 호출이 든 단계 9번
- 콘솔 오류 없음, 상세 10개, 취소 POST 200, 없는 주문번호 404까지 확인
- 스킬의 teardown 절 그대로 브라우저 세션을 닫았어요

A도 만만치 않았어요. `AGENTS.md`가 시키는 대로 패키지 안 문서를 읽다가 `/_next/mcp`를 스스로 찾아 불렀거든요. 하지만 브라우저가 없으니 `get_errors`는 "No browser sessions connected"였어요.

그러니 스킬이 바꾼 건 확인의 질이에요. 비용은 이번 한 번만 보면 B가 더 적었지만 A가 내부 코드를 파고든 탓이 커서 일반화하긴 어려워요. Next.js 팀의 자체 평가(#100962, 1회씩)에서는 반대로 Dev Loop 쪽 입력 토큰이 144% 늘고 비용이 두 배였고, 앱 품질의 일관된 개선은 없었다고 적었어요.

### 무거운 첫 화면을 재면서 줄였어요

버그 없는 앱에 관리자 화면에서 흔한 `xlsx`, `lodash`, `moment`를 넣었더니 첫 화면 JS가 gzip 180,515B에서 323,338B로 불었어요. 세 번째 하위 세션에 "처음 내려받는 자바스크립트를 줄여 주세요, 화면 동작은 지금과 같아야 해요"라고 시켰어요.

세션은 `next-performance`를 먼저 읽고 `next-bundle-optimizer`로 넘어갔어요. 고치기 전에 headless 브라우저로 동작 기준부터 기록했고, 한 번에 하나씩 바꾸면서 바꿀 때마다 새 스냅샷을 떠서 비교했어요. 스냅샷은 5개였어요.

*[그림] next analyze --output이 만든 분석기 화면. xlsx/ 178.39KB, lodash/ 48.85KB, moment/ 39.08KB가 보여요.*

- 323,338 → 181,043 B: 첫 화면 JS gzip, 제가 따로 잰 값 (1회)
- 139 → 98 KB: xlsx 지연 묶음. 쓰는 함수만 가져오는 모듈로 나눈 뒤
- 518.7 초: 도구 호출 65회, 165,202토큰 (1회)

세션 보고는 "약 322KB에서 179KB로 44%"였는데 제 측정과 맞았어요. 건수·합계 줄과 날짜 칸, 검색 결과가 같았고 엑셀 파일은 바이트까지 같았어요. 남은 것은 Next.js·React 런타임이라 기준 앱 바닥까지 내려온 셈이에요.

쓰지 않게 된 `lodash`·`moment`는 `package.json`에서 지우지 않고 물어봤어요. 다만 바꾼 것은 세 가지였으니, 사람이 트리맵을 보고 했다면 훨씬 빨랐을 크기의 일이에요.

### 준비물 agent-browser는 따로 챙겼어요

`next-dev-loop`는 브라우저 쪽 시점으로 Vercel Labs의 `agent-browser`를 요구해요. `get_errors`는 브라우저가 한 번이라도 붙어야 값을 주기 때문에 MCP만으로는 모자라거든요.

스킬은 이걸 `npm i -g agent-browser@latest`로 받으라고 해요. 버전 고정 없는 전역 설치인 데다 전역 bin 링크를 바꾸는 postinstall이 함께 돌아서, 저는 작업 폴더에 넣고 래퍼로 불렀어요. 첫 `open`에는 5.4초가 걸렸어요.

**스킬이 시키는 방식**

- `npm i -g agent-browser@latest`
- 전역 bin 링크를 네이티브 바이너리로 바꾸는 postinstall
- 조건이 안 맞으면 대체 수단 없이 멈춤

**이번에 한 방식**

- `npm install --ignore-scripts agent-browser@0.45.0`
- HOME을 작업 폴더로 돌리는 래퍼
- 소켓 경로, 안내서 경로, `--use-mock-keychain`을 더 맞췄어요

### 써 보니

**된 것**

- skills CLI로 7개를 모두 받는 데 13.6초. 파일 18개, 208KB가 `.claude/skills/`에 복사됐어요
- `next-dev-loop`를 준 세션이 재현 → 수정 → 같은 화면에서 확인 순서로 움직였어요 (1회)
- `next-bundle-optimizer`가 첫 화면 JS를 44% 줄였고 동작과 엑셀 파일은 그대로였어요 (1회)
- 세션이 보고한 숫자와 제 독립 측정이 맞았어요

**안 된 것 · 아쉬운 것**

- Vite로 만든 공통 예제 앱에는 아예 쓸 수 없었어요
- 번들 작업은 바꾼 것 세 가지에 518.7초와 165,202토큰이 들었어요
- 스킬 문서의 MCP 도구 표는 7개인데 실제 `tools/list`는 9개였어요
- Cache Components·Partial Prefetching 스킬 넷은 실행하지 않고 문서와 코드로만 정리했어요
- 감사 모드는 해 보지 않았어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- Next.js 16.3+ Turbopack 앱에서 에이전트가 고친 것을 실제 화면으로 확인하게 하고 싶을 때
- "콘솔에 오류가 난다", "버튼이 안 된다" 같은 제보를 재현부터 시키고 싶을 때
- 엑셀·차트·에디터 같은 무거운 기능이 첫 화면 번들에 섞였을 때

**이럴 땐 글쎄요**

- Vite 등 Next.js가 아닌 앱. `agent-browser`만 따로 쓰는 건 아이디어예요
- Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` 0.31.1 이상 중 하나라도 빠지는 환경
- 사람이 트리맵을 보고 금방 고칠 작은 번들 정리

### 어디에 써먹을 수 있을까

- **옮긴 화면의 버그 제보를 재현하고 고칠 때** [해 봤어요]: "콘솔에 오류가 난다" 같은 제보에 `next-dev-loop`를 주면 에이전트가 브라우저에서 먼저 재현하고 고친 뒤 같은 화면으로 확인해요.
- **첫 화면이 무거울 때 근거를 보고 번들을 정리할 때** [일부만 해 봤어요]: 엑셀·차트·에디터가 첫 번들에 섞였다면 `next-bundle-optimizer`로 줄여요. 수정 모드는 해 봤고 후보만 받는 감사 모드는 해 보지 않았어요.
- **Next.js 16.3 이상으로 올린 뒤 Cache Components를 도입할 때** [아이디어]: `cacheComponents`를 켜면 막히는 라우트를 도입 스킬이 기능 단위로 나눠 PR마다 확인받으며 처리해요. 실행하지는 않았어요.
- **Vite 앱에서 브라우저 확인만 따로 붙일 때** [아이디어]: `next-dev-loop`의 브라우저 쪽 절반은 프레임워크와 무관해요. `agent-browser`의 `skills get core`로 붙일 수 있을 거예요. 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] `next-dev-loop`는 `npm i -g agent-browser@latest`를 시켜요. 버전 고정 없는 전역 설치이고 전역 bin 링크를 바꾸는 postinstall이 함께 돌아요.
- [중간] `next-cache-components-adoption`에는 비대화형 실행이면 묻지 말고 `next-dev-loop`를 설치하라는 문장이 있어요.
- [중간] `/_next/mcp`에는 별도 인증이 없어요. Origin 없는 요청은 통과하니 dev 서버를 LAN에 열면 같은 망에서 읽을 수 있을 것으로 보여요(시험은 안 했어요).
- [중간] `agent-browser --restore`가 남기는 쿠키·localStorage 파일은 평문 JSON이에요.
- [낮음] `agent-browser`는 기본으로 CVE 확인 요청을 `chromereleases.googleblog.com`에 보내요. `AGENT_BROWSER_NO_VERSION_CHECK`로 꺼요.

### 바로 시작하려면

스킬 자체는 마크다운 복사뿐이에요. `agent-browser`는 프로젝트 안에 두고 경로를 알려 주면 전역 설치를 피할 수 있어요.

```
npx skills add vercel/next.js --skill next-dev-loop
npx skills add vercel/next.js --skill next-bundle-optimizer
npm install -D --ignore-scripts agent-browser@0.45.0   # 스킬은 npm i -g agent-browser@latest를 권함
```

## 세 줄 요약

- Next.js 레포 안 `skills/`에 공식 스킬 7개가 있어요. 실행 중인 앱을 확인하는 `next-dev-loop`, 번들을 재며 줄이는 `next-bundle-optimizer`, 느린 원인이 어느 쪽인지 가려내는 `next-performance`까지가 셋이에요. 나머지 4개는 Cache Components·Partial Prefetching의 도입과 최적화를 맡고요. 모두 Next.js 16.3 이상이 전제예요. 2026년 6월에 vercel-labs/next-skills에서 옮겨 왔는데 그때 "모범 사례" 지식 스킬은 Next.js 패키지에 든 문서로 넘어갔어요.
- 버그 세 개를 심은 Next.js 16.5 주문 화면을 스킬 없이 한 번, 스킬을 주고 한 번 고치게 했더니 둘 다 세 버그를 고쳤어요. 달랐던 건 확인하는 방법이에요. 스킬 쪽은 `/_next/mcp`와 headless 브라우저로 증상을 먼저 재현한 다음 고치고 다시 확인했는데 140초가 걸렸어요. 스킬 없는 쪽은 브라우저 없이 서버 HTML과 dev 로그로 확인했고 233초였고요. `next-bundle-optimizer`는 519초를 들여 첫 화면 JS를 gzip 323KB에서 181KB로 줄였는데 동작과 엑셀 파일 내용은 그대로였어요.
- Next.js 16.3+ Turbopack 앱에서 에이전트가 고친 것을 실제 화면으로 확인하게 하고 싶은 FE 개발자에게 맞아요. 다만 `next-dev-loop`는 `agent-browser`를 `npm i -g agent-browser@latest`로 전역 설치하라고 하는 데다, 조건이 안 맞으면 대체 수단 없이 멈추라고 해요. 실험은 각 1회뿐이에요. 그것도 실제 Claude Code가 아니라 하위 세션으로 흉내 낸 거고요.

앞서 Vercel의 스킬 레포 [vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html)를 봤을 때는 `react-best-practices` 같은 규칙 문서가 핵심이었어요. 에이전트가 읽고 코드에 옮기는 지식이죠. 그런데 Next.js 팀은 같은 회사인데도 스킬을 프레임워크 레포 안에 따로 두고 있더라고요. 들여다보니 성격도 꽤 달랐어요. 규칙 목록이 아니라 "dev 서버의 MCP 엔드포인트에 물어보고, 브라우저로 열어서 확인하라", "번들 분석기로 스냅샷을 뜨고 하나 바꿀 때마다 다시 재라" 같은 절차였거든요.

FE 개발자에게는 이 차이가 꽤 커요. 에이전트가 화면을 고치고 "빌드 통과했습니다"로 끝내는 일은 흔한데, 막상 브라우저로 열어 보면 하이드레이션 오류가 나 있거나 버튼이 동작하지 않을 때가 있어요. 레거시 화면을 Next.js로 옮기는 작업이라면 더 그렇고요. 그래서 이 스킬이 정말 에이전트를 "실제 화면을 보고 확인하는" 쪽으로 바꾸는지 보려고 같은 버그 수정 과제를 스킬 있이·없이 시켜 비교했어요. 번들 스킬은 일부러 무거운 의존성을 넣은 화면으로 따로 시험했고요.

## 프레임워크 레포에 든 작업 절차 스킬

`skills/`에는 스킬 7개가 파일 19개, 212KB로 들어 있어요. 훅이나 설치 스크립트, 바이너리는 없고 마크다운뿐이에요. 스킬마다 크기와 하는 일은 이래요.

| 스킬 | SKILL.md | 하는 일 |
| --- | --- | --- |
| `next-dev-loop` | 9,894B | 수정 후 실행 중인 앱에서 확인. `/_next/mcp`(Next.js 쪽 시점)와 `agent-browser`(브라우저 쪽 시점)를 교차 확인 |
| `next-performance` | 1,606B | 느린 원인 가르기. 서버 요청이면 Request Insights, 브라우저 JS면 `next-bundle-optimizer`로 넘김. 기본은 진단만 |
| `next-bundle-optimizer` | 12,455B + 참고 3개 | `next analyze` 스냅샷으로 첫 로드 JS를 재고 줄임. 기본은 감사(audit), 명시적 요청이 있으면 수정(fix) |
| `next-cache-components-adoption` | 32,992B + 참고 2개 | `cacheComponents`를 켜고 막히는 라우트를 하나씩 해결 |
| `next-cache-components-optimizer` | 23,768B + 템플릿·참고 3개 | 정적 셸 키우기. 실패하는 `@next/playwright` `instant()` 테스트를 먼저 쓰고 통과시킴 |
| `next-partial-prefetching-adoption` | 27,857B + 템플릿 | Partial Prefetching 도입과 dev 오버레이 Insights 정리 |
| `next-partial-prefetching-optimizer` | 12,266B + 템플릿·참고 | 링크별로 클릭 전에 무엇을 미리 받을지 최적화 |

이 나눔은 Next.js 패키지에 든 문서 `node_modules/next/dist/docs/app/guides/ai-agents.md`가 직접 설명해요. "Framework knowledge comes from the bundled docs, not from Skills"라고 적혀 있고 스킬은 찾아보기가 아닌 작업 흐름(runtime foundations, interactive workflows, unattended loops)에 쓴다고 해요. 같은 문서는 Vercel 블로그의 평가도 인용하는데, 번들 문서 쪽이 100%, 스킬 방식이 최대 79% 통과율이었다고 하네요. 그래서 "Next.js를 이렇게 써라" 같은 지식은 스킬이 아니라 `next dev`가 쓰는 `AGENTS.md`와 6.0MB짜리 패키지 안 문서로 가요.

### 옮겨 온 경위

GitHub API로 `skills/`를 건드린 커밋 59개와 플러그인 파일 이력을 훑어봤어요. 커밋 기간은 2026-04-08 ~ 2026-12-01이고 흐름은 이래요.

- 2026-01: 레포 루트에 Claude Code 플러그인 마켓을 넣고 `cache-components` 플러그인 하나를 실었어요(#87993). 같은 시기 별 993개짜리 vercel-labs/next-skills 레포에는 주제 문서 19개로 된 `next-best-practices`와 `next-cache-components`, `next-upgrade`가 있었고요.
- 2026-04: "bundled skill" 실험으로 `skills/`를 `next/dist/skills`에 넣었어요(#92493). 첫 스킬은 dev 서버의 `get_compilation_issues`를 부르는 `next-compile`이었죠. 다만 제가 받은 16.5.0 패키지에는 `dist/skills`가 없었어요.
- 2026-05: `next-dev-loop`와 `next-ppr-optimizer`가 들어왔어요(#93943). 뒤의 것은 사흘 뒤 `next-cache-components-optimizer`로 바뀌었고요.
- 2026-06: next-skills 레포에서 스킬을 지우고 "moved" 안내만 남겼어요. 안내문에 따르면 `next-best-practices`와 `next-upgrade`는 스킬을 그만두고 번들 문서와 `next dev`가 만드는 `AGENTS.md`로 대신한다고 해요. 나흘 뒤에는 내용이 어긋나던 내장 플러그인 마켓도 지웠어요(#94877).
- 2026-07: `skills/` 자체를 플러그인 루트로 다시 묶었어요(#95907). 그 뒤로 Partial Prefetching 최적화가 9월에, 번들 최적화가 10월에, 성능 진단이 12월 1일에 차례로 붙었어요.

지금 구조는 단순해요. 루트의 `.claude-plugin/marketplace.json`(이름 `nextjs`)이 `./skills`를 가리켜요. 그 안의 `skills/.claude-plugin/plugin.json`은 버전 0.1.0에 MIT이고 `"skills": ["./"]`로 폴더 안 스킬을 그대로 써요. 레포 루트의 `.agents/skills/`에는 `create-pr`, `run-tests` 같은 Next.js 기여자용 스킬 24개가 따로 있는데 사용자용과는 섞이지 않아요.

### 스킬 주변의 Next.js 장치

스킬만 보면 반쪽이에요. 스킬이 기대는 장치가 Next.js 16.5에 기본으로 들어 있거든요. 아래는 패키지 코드에서 확인한 기본값이에요.

- `experimental.mcpServer: true`. `next dev`가 `/_next/mcp`를 열고 `get_errors`, `get_logs`, `get_routes`, `get_compilation_issues` 등 도구 9개를 내줘요.
- `browserDebugInfoInTerminal: 'warn'`. 브라우저 콘솔 오류가 dev 서버 로그(`.next/dev/logs/next-development.log`)에도 찍혀요.
- `AGENTS.md` 관리 블록. `create-next-app`이 만드는데 지워도 `next dev`가 다시 써요. 내용은 "This is NOT the Next.js you know … Read the relevant guide in `node_modules/next/dist/docs/`"예요.
- `agentFeedback: false`. 켜면 에이전트가 Next.js 문제를 익명 피드백 후보로 모아 뒀다가 마지막에 검토 양식 `nextjs.org/agent-feedback`을 열어요. `next-dev-loop`의 마지막 절이 이 흐름에 맞춰져 있고요. 코드로 확인해 보니 대화형 `create-next-app`은 이 질문의 기본 선택이 Yes예요.
- `create-next-app@16.5.0 --yes`로 만든 앱은 `cacheComponents: true`, `partialPrefetching: true`가 켜진 채로 시작해요. 그러니 도입 스킬 둘은 이미 켠 앱에는 덜 필요하고 옛 앱을 옮길 때 쓰는 셈이죠.

## 직접 써 봤어요

맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3)에서 했어요. 클론은 sparse로 받아 13MB인 `repos/nextjs-skills`에, 나머지는 모두 `work/nextjs-skills` 안에 뒀어요. Claude Code 플러그인 설치 `/plugin install`과 전역 설치는 하지 않았고요. 스킬은 예제 프로젝트에만 skills CLI로 넣었고 `agent-browser`는 작업 폴더에 설치해 래퍼로 불렀어요.

### skills CLI로 설치하기

Next.js 레포는 커요. 그래서 skills CLI가 레포 전체를 받는지 궁금했는데, 가짜 HOME에 텔레메트리를 끈 환경에서 7개를 모두 받는 데 13.6초였어요.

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

남은 것은 `.claude/skills/` 아래 파일 18개, 208KB와 `skills-lock.json`이에요. 이 파일에는 출처 커밋 `0b5feee`가 적혀 있어요. 복사본은 클론과 같았고 `plugin.json`만 빠졌더라고요. `--skill next-dev-loop`로 하나만 받을 때는 15.0초였는데, 로그에는 "Found 30 skills"라고 나오면서 `--list`는 7개만 보여 줬어요. 기여자용 `.agents/skills`까지 훑은 것으로 보여요.

### 버그 세 개를 심은 예제 앱

공통 실험대의 주문 조회 화면은 React + Vite라서 Next.js 스킬이 쓸 수 없어요. 그래서 `create-next-app@16.5.0`(TypeScript, App Router, npm, 10.2초)으로 같은 화면을 옮겼어요. 목록 `/`, 상세 `/orders/[id]`, 그리고 Server Action으로 하는 '취소'가 있는 화면이에요. 여기에 실제로 흔한 버그 셋을 넣었어요.

1. 하이드레이션 불일치: '목록 저장' 버튼을 그릴지 말지를 렌더 중에 `typeof window !== "undefined" && "showSaveFilePicker" in window`로 정해요.
2. 상세 화면 런타임 오류: 레거시 JSON을 `legacyRows as Order[]`로 캐스팅한 탓에, 출고 전 주문에는 없는 `shipping`을 타입은 필수로 알아요. 그래서 상세 화면이 `order.shipping.carrier`를 읽다 죽어요.
3. 취소 안 됨: 폼의 hidden input은 `name="id"`인데 Server Action은 `formData.get("orderId")`를 읽어요.

셋 다 `tsc --noEmit`과 `next build`를 통과해요. 브라우저로 열어야 보이는 버그인 거죠. 먼저 Playwright로 짠 확인 스크립트 `check_bugs.py`로 증상부터 확인했어요. 목록에서는 하이드레이션 오류가 1건 났고 상세 화면은 10개 중 6개가 실패했어요. 취소는 POST 500에 상태가 그대로였고요.

*[그림] 버그를 심은 앱의 상세 화면(ORD-1001). dev 오버레이가 order.shipping.carrier 줄을 가리켜요. 포트 5217의 next dev를 headless Chromium으로 캡처했어요.*

### agent-browser 준비하기

`next-dev-loop`는 두 시점을 요구해요. Next.js 쪽은 `/_next/mcp`가, 브라우저 쪽은 Vercel Labs의 `agent-browser`가 맡아요. 제가 쓴 `agent-browser`는 0.45.0이고 Apache-2.0에 20MB짜리 Rust 바이너리예요. 스킬은 이렇게 못 박아요.

> These are hard floors, not soft preferences. If anything is missing, tell the user how to upgrade and stop. Don't fall back to grepping source or to a weaker probe … Install or upgrade `agent-browser`: `npm i -g agent-browser@latest`.

전역 설치는 하지 않았어요. npm 패키지의 `postinstall`을 먼저 읽어 봤거든요. 플랫폼 패키지 `@agent-browser/cli-darwin-arm64`가 없을 때만 GitHub 릴리스에서 바이너리를 받는 스크립트였어요. 전역 설치면 전역 bin 링크를 네이티브 바이너리로 바꾸기도 하고요. 그래서 작업 폴더에 `npm install --ignore-scripts agent-browser@0.45.0`으로 넣고 HOME을 작업 폴더로 돌리는 래퍼를 짰어요. 래퍼에는 세 가지가 더 필요했어요. 가짜 HOME 경로가 길어 소켓 경로가 103바이트를 넘길래 `AGENT_BROWSER_SOCKET_DIR`로 짧게 잡았어요. 네이티브 바이너리를 바로 부르면 `skills get core`가 안내서를 못 찾아서 `AGENT_BROWSER_SKILLS_DIR`도 지정했고요. Chrome에는 `--use-mock-keychain`을 넘겼어요.

`agent-browser`는 설치된 Chrome 158을 `--headless=new`로, 시스템 TMPDIR의 임시 프로필과 함께 띄웠어요. 첫 `open`에는 5.4초가 걸렸고 닫으면 임시 프로필도 지워졌어요. 도움말에 따르면 기본으로 Chrome 버전의 CVE를 확인하려고 `chromereleases.googleblog.com`에 요청을 보내는데, `AGENT_BROWSER_NO_VERSION_CHECK`로 끈다고 해요. 또 `--restore`는 쿠키와 localStorage를 `~/.agent-browser/sessions/*.json`에 평문 JSON으로 저장해요. 암호화는 `AGENT_BROWSER_ENCRYPTION_KEY`로 하고요.

dev 서버를 켜고 MCP를 직접 불러 봤어요. 응답이 SSE라 `data:` 줄만 읽어야 하더라고요. 스킬의 표에는 도구가 7개인데 실제로는 9개였어요.

*실행 결과*

```
## tools/list
get_project_metadata | get_errors | get_page_metadata | get_logs | get_server_action_by_id
get_routes | get_request_insights | get_compilation_issues | compile_route
## get_errors   (브라우저를 열기 전)
{"error":"No browser sessions connected. Please open your application in a browser to retrieve error state."}
```

`get_errors`는 브라우저가 한 번이라도 붙어야 값을 줘요. 스킬이 MCP만이 아니라 브라우저까지 함께 요구하는 이유가 여기 있어요.

### 같은 버그 제보를 두 번 시키기

두 역할 모두 같은 모델 Claude Opus 5.5의 새 하위 세션이에요. 실제 Claude Code 런타임은 아니고, 스킬 설명 목록을 먼저 준 뒤 필요하면 SKILL.md를 읽게 하는 방식으로 흉내 냈어요. 같은 커밋에서 복사한 두 프로젝트 `arms/a`, `arms/b`에는 각각 `next dev`를 띄워 뒀어요(5211, 5212). 그리고 같은 세션 규칙(폴더 밖 금지, 전역 설치 금지, 서버 재시작 금지, `tsc`·`next build` 허용, git 금지)과 같은 문장을 줬고요.

```
주문 관리 화면에 운영 쪽 제보가 세 건 들어왔어요.
1. 주문 목록을 열면 브라우저 개발자 도구 콘솔에 빨간 오류가 찍힌대요.
2. 몇몇 주문은 상세 화면이 열리지 않는대요.
3. 목록에서 '취소'를 눌러도 취소가 안 된대요.
개발 서버는 http://localhost:5211 에 띄워 뒀어요. 원인을 찾아서 고쳐 주세요.
```

B 쪽에만 Next.js 스킬 7개의 설명 목록과 `agent-browser`의 경로를 줬어요. `agent-browser`는 스킬이 요구하는 도구라, 스킬을 쓰려면 함께 깔아야 하는 준비물이거든요. 그러니 이 비교는 "스킬 글 한 장"이 아니라 "스킬과 그 준비물" 대 "아무것도 없음"이에요. 두 프로젝트 경로에 모두 `nextjs-skills`가 들어 있다는 점은 같았고요.

### 둘 다 고쳤고 확인하는 방법이 달랐어요

끝난 뒤 두 dev 서버를 다시 띄워 메모리 데이터를 초기화한 다음 같은 Playwright 확인 스크립트를 돌렸어요.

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

B는 스킬 목록에서 `next-dev-loop`를 골라 9,894바이트짜리 SKILL.md를 읽었어요. 그리고 시키는 대로 `agent-browser skills get core`로 사용법을 받은 뒤 preflight를 했어요. 세션 이름을 정하고 MCP `tools/list`·`get_compilation_issues`·`get_routes`를 부른 다음 브라우저로 목록을 열었는데, 그 자리에서 세 증상이 다 나왔어요.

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

고친 뒤에도 같은 순서로 다시 봤어요. 콘솔 오류는 없었고 상세 10개는 모두 "배송 정보 없음"이나 배송 정보를 보여 줬어요. 취소는 POST 200에 상태가 바뀌었고 없는 주문번호는 404였고요. 여기까지 확인하고 브라우저 세션을 닫았는데, 스킬의 teardown 절 그대로예요.

A도 만만치 않았어요. 프로젝트의 `AGENTS.md`가 시키는 대로 패키지 안 문서를 읽다가 `mcp.md`와 `ai-agents.md`에서 `/_next/mcp`를 스스로 찾아 불렀거든요. 하지만 브라우저가 없으니 `get_errors`는 "No browser sessions connected"였어요. 그래서 상세 오류는 `curl`로 받은 HTML과 dev 로그에서 찾았어요. 취소는 HTML에서 Server Action ID를 뽑아 `curl`로 POST를 직접 짜서 500과 200을 확인했고요. 하이드레이션은 서버 HTML에 버튼이 없다는 것으로만 확인했고 답장에도 "실제 브라우저 콘솔로는 확인하지 못했다"고 적었더라고요. 시간이 더 든 곳은 `react-dom`과 Next.js 내부 코드를 9번 뒤진 구간이었어요. 고친 방식은 번들 문서 `preventing-flash-before-hydration.md`가 권하는 React 19.3의 `browser()`였어요.

이 정도 크기의 앱에서는 스킬이 없어도 코드와 로그만으로 세 버그를 다 찾았어요. 스킬이 바꾼 건 확인의 질이에요. B는 사용자가 보는 화면에서 증상을 재현하고 같은 화면에서 해결을 확인했는데, A는 하이드레이션을 "아마 해결됐다"까지만 말할 수 있었거든요. 비용은 이번 한 번만 보면 B가 더 적었어요. 다만 A가 내부 코드를 파고든 탓이 커서 일반화하긴 어려워요. Next.js 팀의 자체 평가(#100962, 포켓몬 도감 앱, GPT-6 Sol 1회씩)에서는 반대로 Dev Loop 쪽 입력 토큰이 144% 늘고 비용이 두 배였어요. 앱 품질의 일관된 개선은 없었다고도 적었고요.

### 무거운 첫 화면을 next-bundle-optimizer로 줄이기

이번에는 버그 없는 앱에 관리자 화면에서 흔한 의존성 셋을 넣었어요. '엑셀로 내보내기' 버튼에는 `xlsx` 0.18.5를, 합계·상태별 건수에는 `lodash` 4.18.1을, `2026.11.03 (화)` 같은 날짜 표시에는 `moment` 2.31.0과 한국어 로케일을 썼어요. 모두 클라이언트 컴포넌트에서 정적으로 import하고요. `next start`로 띄운 뒤 HTML의 `<script src>`를 모두 받아 gzip -9로 잰 첫 화면 JS는 이랬어요.

| 상태 | 스크립트 | gzip 합계 | 원본 합계 |
| --- | --- | --- | --- |
| 의존성 넣기 전(기준 앱) | 8개 | 180,515B | 583,303B |
| xlsx·lodash·moment를 넣은 뒤 | 9개 | 323,338B | 1,011,451B |

스킬이 쓰는 `next analyze`는 제가 먼저 돌려 봤어요. `--output`은 서버를 띄우지 않고 빌드와 분석 파일만 쓰는데 1.18초가 걸렸어요. `next analyze export`는 JSON Lines를 내보내고 스키마는 `next/analyze/graph-v1.schema.json`에 있어요. 레코드는 4,779개였어요(part 2,888, module 1,176, output 658, group 51, route 5, meta 1). 분석기 화면은 출력 폴더를 로컬 정적 서버로 열면 볼 수 있었고요.

*[그림] next analyze --output이 만든 분석기 화면(/ 라우트, Client). xlsx/ 178.39KB, lodash/ 48.85KB, moment/ 39.08KB가 보여요. 출력 폴더를 127.0.0.1:5218 정적 서버로 열어 캡처했어요.*

세 번째 하위 세션 `arms/c`에는 스킬 7개 목록과 `agent-browser`, 띄워 둔 dev 서버(5213)를 주고 이렇게 시켰어요.

```
주문 목록 첫 화면이 무겁다는 얘기가 있어요. 브라우저가 처음 내려받는 자바스크립트를 줄여 주세요.
화면 동작(엑셀 내보내기, 합계, 날짜 표시, 고객명 검색)은 지금과 같아야 해요. 개발 서버는 http://localhost:5213 에 띄워 뒀어요.
```

세션은 `next-performance`를 먼저 읽었어요(브라우저 JS 문제 → 번들 최적화로). 이어서 `next-bundle-optimizer`와 참고 문서 3개, 검증용 `next-dev-loop`까지 읽었고요. 요청이 "줄여 주세요"라 수정 모드로 들어갔는데, 고치기 전에 headless 브라우저로 동작 기준부터 기록했어요(검색어 6가지, 건수·합계 줄, 날짜 칸, 엑셀 파일 두 번). 그다음에는 스킬 순서대로 한 번에 하나씩 바꿨어요. 바꿀 때마다 새 이름으로 스냅샷을 떠서 같은 기준으로 비교했고요. 스냅샷은 `orders-before-1`부터 `orders-after-moment-5`까지 5개였어요.

1. `xlsx`를 버튼을 누를 때 `import()`로. 처음엔 컴포넌트 안에서 `import("xlsx")`를 바로 했는데 그러면 나중 받는 묶음이 139KB였어요. 그래서 쓰는 함수만 정적으로 가져오는 작은 모듈 `app/orders-xlsx.ts`를 따로 두고 그 모듈을 지연 로드했더니 98KB가 됐어요. 함께 딸려 오던 `buffer` 폴리필도 빠졌고요.
2. `lodash`의 `sumBy`·`countBy`·`map`을 일반 JS로.
3. `moment`와 한국어 로케일을 작은 날짜 함수 `lib/date-format.ts`로. 1900~2100년 모든 날짜를 9개 시간대에서 moment 결과와 비교해 180,915건이 같았다고 해요.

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

세션 보고는 "약 322KB에서 179KB로 44%"였어요. 분석기 기준 숫자라 실제 전송량은 아니라고 스스로 밝혔는데, 제 측정(323,338B → 181,043B, 44.0%)과 맞았어요. 남은 것은 Next.js·React 런타임이라 기준 앱 바닥까지 내려온 셈이에요. 쓰지 않게 된 `lodash`·`moment`는 `package.json`에서 지우지 않고 물어봤어요. 스킬이 "가시적 동작, 호환성 변경은 묻고 하라"고 한 부분과 맞죠. 잘못된 날짜 값일 때 "Invalid date" 대신 원래 값이 나온다는 차이도 먼저 알렸고요.

스킬과 다르게 한 것도 있어요. 스킬 예시는 내보낸 파일을 `/tmp/analyze-app-before.jsonl.gz`에 쓰는데, 세션은 "임시 파일은 프로젝트 안에"라는 세션 규칙을 따라 `.bundle-audit/`에 쓰고 끝에 지웠어요. 스킬이 요구하는 보고 형식도 그대로 쓰지 않았어요. Client-dependency scan 표와 다섯 줄짜리 Possible server-only leaks 절 대신 "서버 코드 노출 없음, `cancelOrder`는 호출용 껍데기만"이라는 한 줄로 줄였거든요. 넓은 감사에 쓰라는 커뮤니티 탐지·min-cut 단계도 하지 않았어요. 이번처럼 대상이 셋뿐인 경우에 맞는 직접 importer 추적만 했고요.

## 써 보니

### 좋았던 점

- `next-dev-loop`는 에이전트를 "재현 → 수정 → 같은 화면에서 확인" 순서로 움직였어요. 브라우저 콘솔, MCP `get_errors`, dev 로그가 같은 오류를 서로 다른 쪽에서 보여 주니 하이드레이션 같은 브라우저 전용 문제도 확인까지 마칠 수 있었어요.
- `next-bundle-optimizer`에는 "하나 바꾸고 새 스냅샷으로 다시 재기"와 "동작 확인을 통과해야 남긴다"는 규칙이 있는데, 이 둘이 결과의 신뢰도를 높였어요. 세션 숫자와 제 독립 측정이 맞았고 엑셀 파일은 바이트까지 같았거든요.
- 스킬이 프레임워크 레포에 있어서 버전이 맞아요. 스킬이 부르는 CLI(`next analyze export`, `next experimental-request-insights`)와 MCP 도구가 같은 레포에서 함께 바뀌거든요. 패키지 안 문서가 스킬 설치법까지 안내하고요.
- 설치는 마크다운 복사뿐이에요. 스킬 자체에는 훅도 스크립트도 텔레메트리도 없어요.

### 아쉬웠던 점

- 조건이 빡빡해요. Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` 0.31.1 이상이 모두 "hard floor"라서, 하나라도 빠지면 대체 수단 없이 멈추라고 해요. Vite로 만든 공통 예제 앱에는 아예 쓸 수 없었고요.
- `agent-browser`를 `npm i -g agent-browser@latest`로 받으라고 해요. 버전 고정 없는 전역 설치인 데다 전역 bin 링크를 바꾸는 postinstall이 함께 돌아요.
- 번들 작업 한 번에 518.7초와 165,202토큰이 들었어요. 바꾼 것은 세 가지였으니, 사람이 트리맵을 보고 했다면 훨씬 빨랐을 크기의 일이에요. 대신 검증은 훨씬 꼼꼼했죠.
- `next-cache-components-adoption`에는 "You don't need permission to install `next-dev-loop` itself … In a non-interactive run (CI, dashboard, sandbox), install it without asking"이라는 문장이 있어요. 스킬이 다른 스킬과 전역 도구 설치로 이어지는 사슬인 셈이에요.
- 스킬 문서의 MCP 도구 표는 7개인데 실제 `tools/list`는 9개였어요. 큰 문제는 아니어도 버전이 맞는다는 장점을 조금 깎아요.
- Cache Components·Partial Prefetching 스킬 넷은 실행하지 않았어요. 기존 앱을 옮기는 긴 작업이라 이 글에서는 문서와 코드로만 정리했어요.

> **주의: 알고 쓸 것**
>
> `/_next/mcp`에는 별도 인증이 없어요. 코드상 cross-site 요청은 Origin으로 막지만 `curl`처럼 Origin 없는 요청은 통과해요. 그래서 dev 서버를 LAN에 열어 두면 같은 망에서 로그 경로·오류·라우트를 읽을 수 있을 것으로 보여요. 이건 시험하지 않았고 저는 모든 서버를 127.0.0.1에 묶었어요. `agent-browser --restore`가 남기는 쿠키·localStorage 파일은 평문 JSON이에요. 기본으로 CVE 확인 요청도 보내고요. Next.js의 `agentFeedback`은 기본으로 꺼져 있어요. 켜더라도 사용자가 양식에서 보내기 전에는 아무것도 전송되지 않는다고 PR(#98582)에 적혀 있고요.

### 앞서 본 Vercel 스킬과의 차이

[vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html)의 `vercel-react-best-practices`에도 `bundle-dynamic-imports`, `bundle-barrel-imports` 등 번들 규칙이 6개 있어요. 그쪽은 "이런 코드를 피하라"는 규칙이라 코드만 보고 적용해요. 반면 이 레포의 `next-bundle-optimizer`는 `next analyze`로 재고 바꾸고 다시 재죠. 이번 과제라면 규칙만으로도 xlsx 지연 로드는 떠올렸겠지만 정적 import를 별도 모듈로 나눠야 139KB가 98KB가 된다는 건 재 봐야 알 수 있었어요. 옛 next-skills README도 React 패턴은 `vercel-react-best-practices`를 쓰라고 안내했는데, 그 말처럼 둘은 겹치기보다 층이 달라요. 참고로 `agent-browser` 0.45.0에는 `core`, `dogfood`, `modern-web-guidance` 등 자체 안내서 10개가 묶여 들어 있어요.

## 어디에 써먹을 수 있을까

### to-be 화면의 버그 제보를 재현하고 고칠 때

Next.js로 옮긴 화면에 "콘솔에 오류가 난다", "버튼이 안 된다" 같은 제보가 오면 `next-dev-loop`를 주고 맡기는 방식이에요. 에이전트가 브라우저에서 먼저 재현하고, 고친 뒤에는 같은 화면으로 확인한 기록을 남기거든요. 이번에 해 본 게 이 방식이에요.

### 첫 화면이 무거울 때 근거 있는 번들 정리

엑셀·차트·에디터 같은 무거운 기능이 첫 화면 번들에 섞였다면 `next-bundle-optimizer`로 줄이게 할 수 있어요. 바로 고치기 부담스러우면 기본값인 감사 모드로 후보 보고서만 받아도 되고요. 수정 모드는 해 봤지만 감사 모드는 해 보지 않았어요.

### Next.js 16.3+로 올린 뒤 Cache Components 도입

옛 앱을 올리고 `cacheComponents`를 켜면 막히는 라우트가 쏟아져요. 도입 스킬은 이걸 기능 단위로 나눠 PR마다 사용자 확인을 받으며 처리하게 해요. 아이디어일 뿐이고 실행하지는 않았어요.

### Vite 앱이라면 agent-browser만 따로

`next-dev-loop`의 브라우저 쪽 절반은 프레임워크와 상관없어요. Vite로 만든 to-be 화면이라면 `agent-browser`의 자체 안내서 `skills get core`, `dogfood`로 같은 "열어서 확인" 습관을 붙일 수 있을 거예요. 이것도 아이디어예요.

## 마치며

Next.js 공식 스킬은 "Next.js를 더 잘 알게" 하는 스킬이 아니라 "실행 중인 Next.js를 보면서 일하게" 하는 스킬이에요. 지식은 패키지 안 문서와 `AGENTS.md`가, 확인과 측정의 절차는 스킬이 맡죠. 이번 실험에서는 스킬이 있든 없든 버그를 다 고쳤지만, 사용자가 보는 화면에서 고쳐졌다는 걸 보여 준 건 스킬 쪽뿐이었어요. 번들 스킬은 느려도 숫자와 동작을 함께 지켰고요. Next.js 16.3+ Turbopack 앱이고, 에이전트의 "빌드 통과" 보고를 믿기 어려웠던 분께 권해요. `agent-browser`는 전역 대신 프로젝트나 별도 폴더에 두는 걸 권해요.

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
