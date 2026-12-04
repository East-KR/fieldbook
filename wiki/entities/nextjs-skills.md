---
name: nextjs-skills
description: Next.js 공식 에이전트 스킬(vercel/next.js 레포의 skills/ 폴더 7개, Claude Code 플러그인 nextjs 0.1.0). 실행 중인 next dev의 /_next/mcp와 agent-browser로 확인하게 하는 next-dev-loop, next analyze로 재며 첫 로드 JS를 줄이는 next-bundle-optimizer, 느린 원인을 가르는 next-performance, Cache Components·Partial Prefetching 도입·최적화 4개. 같은 버그 3개 과제의 스킬 있음/없음 비교, 번들 323KB→181KB 결과, agent-browser 전역 설치 요구, vercel-labs/next-skills에서 옮겨 온 경위, Next.js 16.5의 AGENTS.md·MCP·agentFeedback 기본값을 볼 때 읽는다.
aliases: ["Next.js skills", "Next.js 공식 스킬", "vercel/next.js skills", "nextjs plugin", "nextjs@nextjs", "next-dev-loop", "next-bundle-optimizer", "next-performance", "next-cache-components-adoption", "next-cache-components-optimizer", "next-partial-prefetching-adoption", "next-partial-prefetching-optimizer", "next-ppr-optimizer", "next-compile", "vercel-labs/next-skills", "next-skills", "next-best-practices", "next-upgrade", "next-cache-components", "/_next/mcp", "next analyze", "next analyze export", "graph-v1.schema.json", "agent-browser", "agentFeedback"]
metadata:
  type: agent-skill
  repo: vercel/next.js
  homepage: https://nextjs.org/docs/app/guides/ai-agents
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 플러그인, 번들 분석, 성능, MCP]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-nextjs-skills, 2026-12-04-react-doctor, 2026-12-04-lighthouse-ci]
  goals: [framework-skills, fe-qa, dev-workflow]
  use_when: "Next.js 16.3+ Turbopack 앱에서 에이전트가 고친 화면을 실행 중인 dev 서버와 headless 브라우저로 재현·확인하게 하고 싶을 때(next-dev-loop), 첫 화면 JS를 측정하며 동작을 지킨 채 줄이고 싶을 때(next-bundle-optimizer)."
  avoid_when: "Next.js가 아니거나 16.3 미만·webpack 앱, dev 서버와 브라우저를 띄울 수 없는 환경, agent-browser를 미리 깔아 두지 못해 에이전트가 npm i -g agent-browser@latest를 하게 될 때. 의존성 몇 개 정리 같은 작은 번들 작업을 빨리 끝내야 할 때는 시간·토큰이 크다. Cache Components·Partial Prefetching 스킬 넷은 (문서 기준) 16.3+ 기능 도입용이다."
  install_risk: medium
  cost: "skills CLI 7개 13.6초·208KB. 버그 3개 과제 next-dev-loop 쪽 140.4초·22회·84,284토큰(스킬 없음 233.0초·47회·113,341토큰), next-bundle-optimizer 수정 모드 518.7초·65회·165,202토큰. 각 1회"
  evidence: one-run
---

## Current picture

- vercel/next.js 레포 `skills/`의 Next.js 공식 스킬 7개(파일 19개, 212KB, 마크다운만). 지식 문서가 아니라 작업 절차이고 모두 Next.js 16.3+를 전제한다. 레포 커밋 0b5feee(2026-12-04), MIT, 별 143,956. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 2026-06에 vercel-labs/next-skills(별 993)에서 옮겨 왔다. 그때 `next-best-practices`·`next-upgrade` 같은 지식 스킬은 없애고 Next.js 패키지 안 문서(`node_modules/next/dist/docs`, 6.0MB)와 `next dev`가 관리하는 `AGENTS.md`로 대신했다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 버그 3개(하이드레이션 불일치, 상세 화면 TypeError, Server Action 필드 이름)를 심은 Next.js 16.5 주문 화면에서 스킬 없음·스킬 있음 둘 다 3개를 고쳤다(Playwright 재확인: 하이드레이션 0, 상세 10/10, 취소 동작). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 차이는 확인 방법이었다. `next-dev-loop` 쪽은 `/_next/mcp`와 `agent-browser`로 브라우저에서 증상을 재현하고 같은 화면에서 해결을 확인했다(140.4초, 22회, 84,284토큰). 스킬 없는 쪽은 브라우저 없이 curl·dev 로그·서버 HTML로 확인했고 하이드레이션은 "브라우저 콘솔로는 확인 못 함"이라고 했다(233.0초, 47회, 113,341토큰). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-bundle-optimizer`(수정 모드)는 xlsx·lodash·moment를 넣은 첫 화면 JS를 gzip 323,338B → 181,043B(−44.0%, 기준 앱 180,515B와 528B 차이)로 줄였고, 건수·합계·날짜·검색·엑셀 파일(17,977B, 바이트 동일)이 그대로였다. 518.7초, 65회, 165,202토큰. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: `next-dev-loop`는 `agent-browser` >= 0.31.1을 "hard floor"로 요구하고 설치를 `npm i -g agent-browser@latest`로 안내하며, 조건이 안 맞으면 대체 수단 없이 멈추라고 한다. `next-cache-components-adoption`은 비대화형 실행에서 `next-dev-loop`를 묻지 않고 설치하라고 한다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 모든 실행은 같은 모델(Claude Opus 5.5) 하위 세션 흉내로 1회씩이다. 실제 Claude Code 런타임이 아니다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, History, Next.js agent infrastructure, How to run, Bug-fix comparison, Bundle task, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Next.js 16.3+ Turbopack 앱의 FE 버그 수정에서 "브라우저에서 재현하고 같은 화면에서 확인"을 원하면 `next-dev-loop`를 권한다. 같은 과제에서 스킬 없는 세션도 버그는 다 고쳤지만 하이드레이션 해결을 브라우저로 확인하지 못했다(1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (판정) 비용은 일관되지 않다. 이번 1회는 스킬 쪽이 더 빨랐지만(140.4초 대 233.0초) 스킬 없는 쪽이 react-dom·Next.js 내부 코드를 9번 뒤진 탓이 크다. Next.js 팀의 자체 평가(PR #100962, GPT-6 Sol 1회씩)는 Dev Loop 쪽 입력 토큰 +144%, 비용 +101%, 품질 개선 일관되지 않음이라고 적었다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (판정) `next-bundle-optimizer`는 결과가 독립 측정과 맞고 동작 동등성까지 확인해 신뢰할 만하지만 느리다(518.7초, 1회). 규칙만 적용하는 [[vercel-agent-skills]]의 `bundle-*` 규칙과 달리 재 봐야 알 수 있는 것(정적 import를 별도 모듈로 나눠야 지연 묶음이 139KB→98KB)을 찾았다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (판정) install_risk medium: 스킬 설치 자체는 프로젝트 안 마크다운 복사(skills CLI, 텔레메트리 끌 수 있음)이지만, 스킬을 따르면 `agent-browser@latest` 전역 설치(postinstall이 전역 bin 링크 교체)로 이어진다. agent-browser를 미리 프로젝트·작업 폴더에 깔고 경로를 알려 주면 피할 수 있다. `/_next/mcp`는 인증 없이 Origin 검사만 한다(Next.js 기본값). 주의점은 [[cautions-medium-2]] 144번(전역 설치)·145번(묻지 말고 스킬을 깔라는 문장)·146번(`/_next/mcp`)·147번(`--restore` 평문 세션 파일)과 [[cautions-low-2]] 331번(CVE 확인 요청)·332번(`/tmp` 예시). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (판정) Vite 등 Next.js가 아닌 앱에는 쓸 수 없다. 공통 실험대(React + Vite)의 다른 스킬([[agent-skills]] 비교)과 같은 과제로는 비교하지 못했고, Next.js로 옮긴 같은 화면으로 따로 시험했다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## What it is

- 루트 `.claude-plugin/marketplace.json`(마켓 이름 `nextjs`)이 `./skills`를 플러그인 하나로 가리키고, `skills/.claude-plugin/plugin.json`(`nextjs` 0.1.0, MIT, 작성자 Next.js Team)이 `"skills": ["./"]`로 폴더 안 스킬을 그대로 쓴다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 레포 루트 `.agents/skills/`에는 Next.js 기여자용 스킬 24개(`create-pr`, `run-tests`, `backport-pr` 등)가 따로 있다. `.claude/skills`는 그 폴더의 심볼릭 링크다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 패키지 안 문서 `ai-agents.md`: "Framework knowledge comes from the bundled docs, not from Skills"; 스킬은 runtime foundations, interactive workflows, unattended loops 세 종류의 작업 흐름용. Vercel 블로그 인용으로 번들 문서 100%, 스킬 방식 최대 79% 통과율. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 스킬에는 훅·스크립트·바이너리·텔레메트리가 없다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Skills

- `next-dev-loop` 9,894B: `/_next/mcp`(routes, segments, RSC, server actions, 로그, 오류)와 `agent-browser`(DOM, 콘솔, 네트워크, React fiber, vitals)를 교차 확인. 요구: Next.js 16.3+ Turbopack, `agent-browser` >= 0.31.1. preflight(세션 id, `--restore --enable react-devtools open`, `tools/list`, `get_compilation_issues`, `get_routes`) → loop(Compiles / Runs without errors / Behaves as intended / React-level) → teardown(`close`). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-dev-loop` gotcha 예: `.next`를 지우거나 옮기지 말 것, MCP 응답은 SSE라 `sed -n 's/^data: //p'`, `get_errors`·`get_page_metadata`는 내비게이션이 한 번 있어야 채워짐, 두 시점이 다르면 도구부터 의심. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-performance` 1,606B: "Default: diagnose. Edit only on explicit request." 서버 요청이면 `next experimental-request-insights list|get`(꺼져 있으면 `experimental.requestInsights: true`를 묻고 켬), 브라우저면 `next-bundle-optimizer` audit 모드. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-bundle-optimizer` 12,455B + references 3개(client-dependencies, fix-patterns, graph-methods): audit 기본, fix는 명시적 요청 때. `next analyze --output --snapshot <name>` → `next analyze export | gzip`(예시 경로 `/tmp/analyze-app-before.jsonl.gz`) → 스키마 `next/analyze/graph-v1.schema.json` → 후보(넓은 감사는 community → directed min-cut) → 한 번에 하나 바꾸고 새 스냅샷으로 비교, 동작 확인 실패 시 되돌림. 보고에 Client-dependency scan 표와 Possible server-only leaks 절. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-cache-components-adoption` 32,992B: `cacheComponents` 켜기, Incremental(코드모드 `cache-components-instant-false`)·Direct 두 길, 라우트별 성공 기준 "dev loop 오류 없음 AND `next build` 통과", 기능마다 사용자 확인. 실행 안 함. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-cache-components-optimizer` 23,768B: 실패하는 `@next/playwright` `instant()` 테스트를 먼저 쓰고 RED→GREEN, 테스트를 회귀 방지로 남김. 실행 안 함. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-partial-prefetching-adoption` 27,857B, `next-partial-prefetching-optimizer` 12,266B: Partial Prefetching 도입(먼저 flag-off `instant()` 기준선 통과), 링크별 사전 로드 최적화(무인 실행, 제품 결정이 막힐 때만 질문). 실행 안 함. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## History

- 2026-01-08 레포 루트 Claude Code 플러그인 마켓 + `cache-components` 플러그인(#87993). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 2026-04-08 `skills/`를 `next/dist/skills`로 번들하는 실험(#92493, 첫 스킬 `next-compile`). Next.js 16.5.0 패키지에는 `dist/skills`가 없었다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 2026-05-22 `next-dev-loop`·`next-ppr-optimizer` 추가(#93943), 2026-05-25 `next-ppr-optimizer` → `next-cache-components-optimizer`(#94035). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 2026-06-16 vercel-labs/next-skills에서 스킬 삭제(ae552b1), 2026-06-22 "moved" 안내 README. 옛 스킬: `next-best-practices`(SKILL.md + 주제 문서 19개), `next-cache-components`, `next-upgrade`. 안내문: 앞의 것과 `next-upgrade`는 번들 문서와 `next dev`가 만드는 `AGENTS.md`/`CLAUDE.md`(16.3+)로 대체, `next-cache-components`는 adoption·optimizer 둘로. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 2026-06-20 내장 플러그인 마켓 삭제(#94877, `skills/`와 어긋난 사본), 2026-07-17 `skills/` 자체를 플러그인 루트로(#95907, 외부 카탈로그는 `git-subdir` `path: "skills"`로 sparse clone). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 그 뒤 Partial Prefetching optimizer(2026-09-10, #96471), 번들 분석 스킬(2026-10-05, #99169 → 이름 `next-bundle-optimizer` #99731), server-only 누출 점검(#100330), 성능 진단(2026-12-01, #102097). `skills/`를 건드린 커밋 59개(2026-04-08~2026-12-01). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-performance` PR(#102097) 평가: 스킬 쪽 입력 토큰 중앙값 267,480 → 121,987(−54.4%), 통과 4/5 → 5/5(문서 기준). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Next.js agent infrastructure

- Next.js 16.5.0 기본값(코드 확인): `experimental.mcpServer: true`, `browserDebugInfoInTerminal: 'warn'`, `agentFeedback: false`, `agentUpgrade: 'security'`, `requestInsights: false`. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `/_next/mcp` 도구 9개: `get_project_metadata`, `get_errors`, `get_page_metadata`, `get_logs`, `get_server_action_by_id`, `get_routes`, `get_request_insights`, `get_compilation_issues`, `compile_route`. `next-dev-loop` 표는 7개(뒤의 둘 없음). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `get_errors`는 브라우저 세션이 없으면 `"No browser sessions connected. Please open your application in a browser to retrieve error state."`. 브라우저 오류는 dev 로그(`.next/dev/logs/next-development.log`, `"source":"Browser"`)에도 남는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `AGENTS.md` 관리 블록 `nextjs-agent-rules`("This is NOT the Next.js you know … Read the relevant guide in `node_modules/next/dist/docs/`")와 `nextjs-agent-upgrade`. `next dev`가 지우면 다시 쓴다. 16.5.0 예제에서 `next dev`는 `CLAUDE.md`를 만들지 않았다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `agentFeedback`을 켜면 `nextjs-agent-feedback` 블록이 생기고, 에이전트가 마지막에 `npx --no-install next internal agent-feedback-instructions`를 실행한다. 게이트 `https://next-agent-feedback-gate.playground-vercel.tools/api/enabled`, 검토 양식 `https://nextjs.org/agent-feedback#report=`. PR #98582: 사용자가 양식을 보내기 전에는 전송 없음. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `create-next-app@16.5.0 --yes`(비대화형)는 `cacheComponents: true`, `partialPrefetching: true`와 `AGENTS.md`를 만들고 `agentFeedback`은 켜지 않는다. 대화형 질문 "Would you like to help improve Next.js by letting agents prepare anonymized feedback…"의 기본 선택은 Yes(코드 확인). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## How to run

- `env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y` → 13.6초, `.claude/skills/` 파일 18개(208KB, `plugin.json` 제외), `skills-lock.json`(commit `0b5feee…`). 한 개(`--skill next-dev-loop`) 15.0초, 로그 "Found 30 skills", `--list`는 7개. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `agent-browser` 0.45.0: npm `postinstall`은 플랫폼 패키지가 없을 때만 GitHub 릴리스에서 바이너리를 받고 전역 설치면 bin 링크를 바꾼다. `npm install --ignore-scripts agent-browser@0.45.0`으로 작업 폴더에 넣고 래퍼(HOME 격리, `AGENT_BROWSER_SOCKET_DIR`, `AGENT_BROWSER_SKILLS_DIR`, `--use-mock-keychain`)로 썼다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 깊은 가짜 HOME에서는 `Session name '…' is too long. Socket path would be 109 bytes (max 103)`. 네이티브 바이너리를 바로 부르면 `skills get core`가 `Skills directory not found`. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `agent-browser`는 시스템 Chrome 158을 `--headless=new`, 시스템 TMPDIR의 임시 프로필로 띄웠다(첫 open 5.4초, close 때 프로필 삭제). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next analyze --output --snapshot probe-before` 1.18초, `next analyze export` 레코드 4,779개(part 2,888, module 1,176, output 658, group 51, route 5, meta 1), gzip 108,697B. 분석기 화면은 `.next/diagnostics/analyze`를 정적 서버로 열면 보인다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Bug-fix comparison

- 앱: `create-next-app@16.5.0`(TS, App Router, npm)으로 옮긴 주문 화면. 버그 셋 모두 `tsc --noEmit`과 `next build` 통과. 확인 스크립트로 하이드레이션 오류 1건, 상세 6/10 실패, 취소 POST 500. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 조건: 같은 문장, 같은 세션 규칙, 각자 `next dev`(5211, 5212). B에만 스킬 7개 설명 목록과 `agent-browser` 경로. 비교 대상은 "스킬 + 준비물" 대 "없음". [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- B: `next-dev-loop` SKILL.md와 `agent-browser skills get core`를 읽고 preflight 후 브라우저로 세 증상 재현(`errors`의 Hydration failed, MCP `get_errors` recoverable, 상세 "This page couldn’t load", 취소 POST 500 + 서버 로그 "주문을 찾을 수 없습니다"). 수정 후 같은 순서로 재확인, 브라우저 close. agent-browser가 든 단계 9번, MCP 단계 4번. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- A: `AGENTS.md`를 따라 번들 문서를 읽다 `mcp.md`·`ai-agents.md`에서 `/_next/mcp`를 찾아 `get_errors`를 불렀으나 브라우저가 없어 빈 결과. curl HTML·dev 로그, HTML에서 뽑은 Server Action ID로 직접 POST(500 → 200)해 확인. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 하이드레이션 수정: A는 `use(browser())` + `<Suspense>`(번들 문서 `preventing-flash-before-hydration.md`), B는 `useSyncExternalStore`. diff A +33/−12(코드 28줄), B +21/−5(17줄), 새 의존성 0. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Bundle task

- 앱: 같은 화면에 `xlsx` 0.18.5(엑셀 내보내기), `lodash` 4.18.1(합계·건수), `moment` 2.31.0 + `moment/locale/ko`(날짜) 정적 import. 첫 화면 JS(`next start` HTML의 script를 gzip -9로 합산) 323,338B·스크립트 9개, 넣기 전 180,515B·8개. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 분석기 화면 `/` Client: `xlsx/` 178.39KB, `lodash/` 48.85KB, `moment/` 39.08KB. export의 압축 기여: xlsx 91,355, lodash 25,010, moment 20,011. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 세션은 `next-performance` → `next-bundle-optimizer`(fix) → `next-dev-loop`를 읽고, 고치기 전 headless 브라우저로 동작 기준 기록, 스냅샷 5개(`orders-before-1` … `orders-after-moment-5`)로 한 번에 하나씩: xlsx 지연 로드(별도 모듈 `app/orders-xlsx.ts`로 139KB → 98KB 묶음, buffer 폴리필 제거), lodash → 일반 JS, moment → `lib/date-format.ts`. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 세션 보고 "약 322KB → 179KB(44%), 분석기 기준"과 독립 측정 323,338B → 181,043B(−44.0%)가 맞았다. 엑셀 파일 `orders-20261204.xlsx` 17,977B는 바이트까지 같고, 지연 묶음은 클릭 때만 요청됐다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 쓰지 않게 된 `lodash`·`moment`·`@types/lodash`는 `package.json`에서 지우지 않고 물었다. 잘못된 날짜 값의 표시 차이("Invalid date" → 원래 값)를 먼저 알렸다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 스킬과 달리 한 것: 내보낸 파일을 `/tmp` 대신 프로젝트 안 `.bundle-audit/`에 쓰고 지움(세션 규칙 우선), 보고 형식(Client-dependency scan 표, Possible server-only leaks 다섯 줄)을 한 줄 요약으로 줄임, community·min-cut 대신 직접 importer 추적. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 같은 세 앱을 Lighthouse 13.6.0으로 5회씩 재니 성능 점수는 next-ref·before·after 모두 100(모바일 simulate·devtools·데스크톱), JS 전송 148,369 / 289,659 / 148,901B, TTI(devtools) 2,039 / 2,818 / 2,044ms, `unused-javascript` 30,307 / 138,506 / 30,307B였다. `resource-summary:script:size ≤ 250000` 예산만 before를 실패시켰다. `next-bundle-optimizer`의 효과는 점수가 아니라 크기·TTI로 보인다([[lighthouse-ci]]). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Limits and gotchas

- 요구 조건이 hard floor다: Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` >= 0.31.1. 빠지면 "tell the user how to upgrade and stop". [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 작은 앱에서는 스킬 없이도 코드·로그로 버그를 다 찾았다. 스킬의 이점은 브라우저 전용 문제의 재현·확인에 있었다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 번들 작업은 바꾼 것 3개에 518.7초·165,202토큰이 들었다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 스킬 문서의 MCP 도구 표(7개)와 실제(9개)가 다르다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next build`를 dev 서버가 도는 중에 돌려도 dev 서버는 계속 200을 냈다(16.5.0, dev 출력은 `.next/dev`). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 실험은 각 1회, 하위 세션 흉내. 두 프로젝트 경로에 모두 `nextjs-skills`가 들어 있었다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Security and privacy

- `next-dev-loop`: "Install or upgrade `agent-browser`: `npm i -g agent-browser@latest`. If the CLI isn't on `PATH`, install it before continuing". 버전 고정 없는 전역 설치. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-cache-components-adoption`: "You don't need permission to install `next-dev-loop` itself … In a non-interactive run (CI, dashboard, sandbox), install it without asking". [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `/_next/mcp` 미들웨어에는 인증이 없고, dev 서버 공통 cross-site 검사가 Origin 헤더로만 막는다. Origin 없는 요청은 통과(코드 확인). LAN에 연 dev 서버의 노출은 시험하지 않았다(추정). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `agent-browser`: 기본으로 Chrome CVE 확인을 위해 `chromereleases.googleblog.com`에 요청(`AGENT_BROWSER_NO_VERSION_CHECK`로 끔), `--restore` 상태는 `~/.agent-browser/sessions/*.json` 평문 JSON(`cookies`, `origins`; `AGENT_BROWSER_ENCRYPTION_KEY`로 암호화), 대시보드 기본 포트 4848, AI chat은 `ai-gateway.vercel.sh`(도움말·바이너리 문자열 확인, 실행 안 함). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `npx skills add`는 기본으로 skills.sh에 사용 기록을 보낸다. `DISABLE_TELEMETRY=1`·`DO_NOT_TRACK=1`과 가짜 HOME으로 돌렸다([[skills-cli]]). Next.js는 `NEXT_TELEMETRY_DISABLED=1`로 돌렸다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Use cases

- to-be(Next.js) 화면 버그 제보를 브라우저에서 재현·수정·확인하게 하기: `next-dev-loop`. 해 봤다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 첫 화면이 무거울 때 측정 근거와 동작 동등성을 지키며 번들 줄이기: `next-bundle-optimizer` 수정 모드. 해 봤다. 감사 모드(보고만)는 안 해 봤다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (아이디어) 16.3+로 올린 옛 앱에 Cache Components를 기능 단위 PR로 도입: `next-cache-components-adoption`. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- (아이디어) Vite 앱에는 `agent-browser` 자체 안내서(`skills get core`, `dogfood`)로 브라우저 확인 습관만 붙이기. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## Related

- [[vercel-agent-skills]] — 같은 회사의 규칙 문서형 스킬. `vercel-react-best-practices`의 `bundle-*` 규칙 6개는 정적 규칙, 이 레포는 측정 루프. 옛 next-skills README가 React 패턴은 그쪽을 쓰라고 안내했다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[agents-md]] — `next dev`가 관리하는 `AGENTS.md` 블록(rules, upgrade, feedback). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[mcp]] — `/_next/mcp`(streamable HTTP, SSE 응답)와 `next-devtools-mcp`. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[agent-browser]] — 브라우저 쪽 시점(Vercel Labs, 0.45.0). 자체 안내서 10개(`core`, `dogfood`, `modern-web-guidance` 등). [[modern-web-guidance]]도 그 안에 있다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[plugin-format]], [[llm-evals]]. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- [[react-doctor]] — 이 글의 버그 앱에 돌리면 하이드레이션 분기만 error로 잡고(1/3), 무거운 앱은 lodash·moment만 잡고 xlsx는 못 잡는다(2/3). 스킬 없는 세션의 수정(`use(browser())` + Suspense)에는 `no-unguarded-browser-global-in-render-or-hook-init` error가 걸리는데, 하이드레이션 0을 확인한 코드라 오탐이다. [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
