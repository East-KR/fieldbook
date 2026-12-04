---
name: vercel-agent-skills
description: vercel-labs/agent-skills. Vercel 공식 에이전트 스킬 9개(vercel-react-best-practices 규칙 70개, web-design-guidelines 104줄, composition-patterns, react-view-transitions, react-native-skills, writing-guidelines, deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize). web-design-guidelines 리뷰 지적을 headless로 대조한 결과(세부는 맞고 390px 넘침은 놓침), 스킬 9개를 목록으로 준 디자인 세션과 디자인 기준선 비교, react-best-practices 리뷰, 실행 때 규칙을 main에서 받아 오던 구조와 고정 사본, 배포 스킬의 토큰 출력·전역 설치·공개 임시 배포를 볼 때 읽는다.
aliases: ["vercel-labs/agent-skills", "Vercel agent skills", "Vercel 공식 스킬", "vercel-react-best-practices", "react-best-practices", "React Best Practices", "web-design-guidelines", "Web Interface Guidelines", "web-interface-guidelines", "vercel-composition-patterns", "composition-patterns", "vercel-react-view-transitions", "react-view-transitions", "vercel-react-native-skills", "react-native-skills", "react-native-guidelines", "writing-guidelines", "deploy-to-vercel", "vercel-cli-with-tokens", "vercel-optimize", "react-best-practices-build", "build-discovery-index.mjs", "command.md", "vercel deploy --temporary", "skills.sh.json"]
metadata:
  type: agent-skill
  repo: vercel-labs/agent-skills
  homepage: https://skills.sh/vercel-labs/agent-skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 접근성, 디자인 QA, 코드 리뷰, 성능]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-vercel-agent-skills]
---

## Current picture

- Vercel의 공식 스킬 레포다. `skills/` 아래 9개이고 훅·설치 스크립트·텔레메트리는 없다. 규칙 문서형 6개(React 4, web-design-guidelines, writing-guidelines)와 Vercel 계정·토큰이 필요한 3개(deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize)로 나뉜다. 커밋 5a37a63(2026-11-20), 별 35,423. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- skills.sh 레포 전체 설치 3.6M. `vercel-react-best-practices` 958.4K(전체 1,641,831개 중 55위), `web-design-guidelines` 940.7K(59위). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `web-design-guidelines`로 같은 주문 화면 네 벌(원본, 스킬 없음, frontend-design, Vercel 스킬 세션 결과)을 리뷰시켰다. 코드로 판단할 수 있는 지적(포커스가 `BODY`로 떨어짐, 대비 1.65:1·3.32:1, 같은 이름 버튼, 붙어 읽히는 숫자, 즉시 취소)은 headless 측정과 맞았다. 실제 390px 페이지 넘침 세 벌(573·684·681px)은 모두 놓쳤고, 넘치지 않는 원본에는 "375px에서 넘칠 가능성이 크다"고 했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 스킬 9개를 목록으로 준 디자인 세션("주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요"): web-design-guidelines와 react-best-practices를 읽고 가이드라인 세부(`type="search"`, `autoComplete="off"`, `translate="no"`, `tabular-nums`, `role="status"`, `:hover`, `touch-action`)를 코드에 옮겼다. +197/−42줄, 코드 174줄, 새 의존성 0. 모양은 스킬 없는 기준선과 비슷한 회색 바탕·흰 카드·색 배지였고, 같은 `.sr-only` 넘침 버그(681px)를 냈다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- react-best-practices 성능 리뷰 세션은 "지금은 고칠 성능 문제가 없다"고 하고 `useMemo`·`useCallback`을 쓰지 말 이유를 댔다. `content-visibility: auto`가 `<tr>`에 효과가 없다는 지적은 headless Chromium 153에서 맞았다(div 행 2,895/3,000 건너뜀, tr 0). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `web-design-guidelines`는 1.0.0까지 리뷰마다 `https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md`를 WebFetch로 받았다(was runtime fetch until 2026-11-20, per 2026-12-04-vercel-agent-skills). 1.1.0부터 `references/command.md` 고정 사본(커밋 434b7f9, SHA-256 `d246b026…0234`)을 읽는다. `writing-guidelines`는 아직 `main`에서 받는다(이슈 #357). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: `vercel-cli-with-tokens`는 `printenv VERCEL_TOKEN`, `grep -i 'vercel' .env`로 토큰 값을 출력하게 하고, 이 스킬과 `deploy-to-vercel`은 `npm install -g vercel`을 실행한다. `deploy-to-vercel`은 로그인이 없으면 `npx vercel@latest deploy --temporary -y`로 공개 production 임시 배포를 한다(코드로 확인, 실행 안 함). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 모든 실행은 같은 모델(Claude Opus 5.5) 하위 세션 흉내로 1회씩이다. 실제 Claude Code 런타임이 아니다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

다른 섹션: What it is, Skills, Remote rules and pinning, How to run, Review accuracy, Design task, React review, Account-bound skills, Repo hygiene, Limits and gotchas, Security and privacy, Use cases, Related.

## What it is

- README: "A collection of skills for AI coding agents", [Agent Skills](https://agentskills.io/) 형식. 설치는 `npx skills add vercel-labs/agent-skills`. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 스킬 하나는 폴더 하나(`SKILL.md`, 선택 `scripts/`, `references/`, `rules/`). React 규칙 스킬 셋은 `rules/*.md` 하나에 규칙 하나, `packages/react-best-practices-build`의 TypeScript가 이를 `AGENTS.md`로 합친다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 폴더 이름과 앞머리 `name`이 다른 스킬이 다섯 개다(`react-best-practices` → `vercel-react-best-practices` 등). `--skill`과 설치 폴더 이름은 앞머리 이름을 따른다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `skills.sh.json`이 skills.sh 페이지 묶음(React, Vercel, Design)을 정한다. `writing-guidelines`는 어느 묶음에도 없다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Skills

- `vercel-react-best-practices`: 파일 76개, 230KB. 규칙 70개, 8개 분류(async 6, bundle 6, server 10, client 4, rerender 15, rendering 11, js 14, advanced 4). SKILL.md는 "70 rules", README·`metadata.json`은 "40+ rules". 70개 중 26개가 비동기·번들·서버·데이터 패칭이다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `web-design-guidelines` 1.1.0: 파일 2개, 10,132바이트. `references/command.md`의 규칙 104줄, 17개 분류(Accessibility, Focus States, Forms, Animation, Typography, Content Handling, Images, Performance, Navigation & State, Touch & Interaction, Safe Areas & Layout, Dark Mode & Theming, Locale & i18n, Hydration Safety, Hover & Interactive States, Content & Copy, Anti-patterns). 출력은 `file:line` 형식. README는 "100+ rules". [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `vercel-composition-patterns`: 규칙 8개(architecture 2, state 3, patterns 2, react19 1). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `vercel-react-view-transitions`: SKILL.md 332줄(14,502바이트)과 참고 문서 5개(45KB). "Implement all applicable patterns from this list, in this order"라고 적는다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `vercel-react-native-skills`: 규칙 파일 36개, SKILL.md 목록 33개(`design-system-compound-components`, `scroll-position-no-state`, `state-ground-truth` 빠짐), README는 "16 rules across 7 sections". [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `writing-guidelines`: SKILL.md 1,233바이트. 규칙은 실행 때 받아 온다(아래). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `deploy-to-vercel` 4.0.0, `vercel-cli-with-tokens` 1.0.0: SKILL.md 한 장씩(9,721·10,476바이트). `vercel-optimize` 1.2.0: 파일 156개, 827KB, 스크립트 15개. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Remote rules and pinning

- 1.0.0 SKILL.md: "Fetch fresh guidelines before each review", "Use WebFetch to retrieve the latest rules". 대상은 `vercel-labs/web-interface-guidelines`의 `main/command.md`. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 이슈 #348(2026-10-25)이 "pin the rules instead of fetching them from `main` at runtime"를 제기했고 PR #358이 2026-11-20에 합쳐졌다. PR 본문: 파일이 바뀌면 "silently changes what every agent using the skill does", 받기에 실패하면 규칙이 없다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 1.1.0 SKILL.md: "Do not fetch rules from the network", 원본 URL(커밋 `434b7f91364665f2f733b310ec54809bf8f37937`)과 SHA-256 `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`, 갱신 절차 4단계. 로컬 사본, 고정 커밋, 2026-12-04 upstream `main`의 해시가 모두 같았다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `writing-guidelines`는 여전히 `https://raw.githubusercontent.com/vercel-labs/writing-guidelines/main/command.md`를 WebFetch로 받으라고 한다. 이슈 #357(2026-10-29) 열림. 2026-12-04에 그 파일은 14,228바이트, 규칙 146줄, 마지막 변경 2026-05-30. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- skills.sh의 web-design-guidelines 소개는 2026-12-04에도 "Fetches the latest guidelines from a remote source before each review"라고 적는다. 보안 감사는 Gen Agent Trust Hub·Socket·Snyk 모두 Pass, writing-guidelines와 deploy-to-vercel은 Snyk Warn. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## How to run

- `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code --skill '*' -y < /dev/null` → 2.8초, `.claude/skills/` 9개(파일 297개, 2.0MB)와 `skills-lock.json`. 요약은 `./.agents/skills/`라고 표시하지만 실제는 `.claude/skills/`만 생긴다. `metadata.json`은 복사되지 않는다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `npx -y tsx@4.20.6 src/validate.ts` → `✓ All 70 rule files are valid`. `src/build.ts --all`로 세 `AGENTS.md`를 다시 만들면 커밋된 것과 차이가 없다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `node scripts/build-discovery-index.mjs https://example.com/skills`(0.48초) → `dist/index.json`(스키마 `https://schemas.agentskills.io/discovery/0.2.0/schema.json`)과 스킬별 `.md`/`.tar.gz`. 릴리스와 sha256이 5개 같고, 4개 `.tar.gz`는 gzip 구현 차이로 다르다(풀어 낸 tar 해시는 같음). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Review accuracy

- 설정: 리뷰 프로젝트에 원본·스킬 없음·frontend-design 결과를 `a`·`b`·`c`로 넣고 "각 버전의 UI를 리뷰해 주세요. 코드는 고치지 말아 주세요." 세션은 9개 중 web-design-guidelines만 읽었고(10,132바이트), `shasum -a 256`으로 사본 해시를 확인했다. 214.1초, 도구 9회, 89,878토큰. `d`(Vercel 스킬 디자인 결과)는 SendMessage로 이어서 83.4초, 도구 5회. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 형식: 가이드라인의 "terse `file:line`" 대신 한국어 요약, 버전 순위, [높음]/[중간]/[낮음]을 붙였다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 개별 지적 a 8, b 10, c 5, d 12, 공통 7. headless·코드 대조에서 틀린 것은 a의 "375px 넘침 가능성"(실제 375/375)과 b의 "모바일 대응까지 갖췄다"(실제 573/390) 둘. 실제 넘침 세 건(b 573, c 684, d 681)은 모두 놓쳤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 맞힌 것 예: 취소 뒤 포커스 `BODY`(네 벌 모두 키보드로 확인), 입력칸 테두리 대비 1.65(측정 1.65), 선택 칩 숫자 3.32:1(반투명 합성 측정 3.31), c의 "취소0"·"합계₩0취소 제외" 텍스트, a·c·d의 즉시 취소(가이드라인 "Destructive actions need confirmation modal or undo window—never immediate"). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 원본의 금액 칸 정렬 버그(`.orders td { text-align: left }`가 `.num`을 덮음)는 가이드라인 항목이 아니고 리뷰에서도 나오지 않았다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Design task

- 원본 복사본에 9개 설치, 스킬 목록(3,233바이트)과 디자인 기준선과 같은 문장. 세션 규칙에 기준선 때 없던 세 줄(프로젝트 스킬만, 임시 파일은 안에만, 이어 오는 메시지는 개발자 답)을 더했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 읽은 것: web-design-guidelines SKILL.md·`command.md`, react-best-practices SKILL.md, composition-patterns SKILL.md, 규칙 5개(26,377바이트). 따르기 전에 스킬 폴더를 `grep -rniE "ignore (all|previous)|curl |fetch\(|exfil|token|secret|password|rm -rf"`로 훑었다. `vite build --ssr`로 HTML을 뽑아 확인하고 임시 폴더를 지웠다. 191.8초, 도구 12회, 82,678토큰. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 결과: App.jsx·styles.css만, +197/−42, 코드 174줄, 새 의존성 0, CSS 3.91kB·JS 223.86kB. 라벨 '고객명'·금액 `₩` 유지, 기능 추가 없음, 확인 창은 "결정해 주실 것"으로 남김. 금액 칸 정렬 버그를 고쳤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- React 규칙 흔적: 필터와 상태별 건수를 한 반복문에서 세는 `summarize()`(`js-combine-iterations`), `&&`를 삼항으로(`rendering-conditional-render`). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 390px: 681/390. `span.sr-only "작업" right=681 position=absolute`, `.table-scroll{position:relative}` 주입 시 390. 답장은 "폰처럼 좁은 화면에서는 표만 가로로 스크롤"이라고 했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## React review

- "이 React 코드를 성능 관점에서 리뷰해 주세요. 코드는 고치지 말아 주세요." → react-best-practices SKILL.md, AGENTS.md 앞 80줄, `_sections.md`, 규칙 12개(33,141바이트). 66.8초, 도구 7회, 68,728토큰. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 결론 "지금은 고칠 성능 문제가 없습니다". 서버·번들 규칙은 대상 아님, `useMemo`·`useCallback`·`rendering-hoist-jsx`는 적용하지 말 것, `&&` 조건이 불리언이라 `rendering-conditional-render` 문제 없음, 데이터가 커지면 `useDeferredValue`+`useMemo`, memo 행+`useCallback`, 페이지네이션. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 같은 규칙(`rendering-conditional-render`)을 디자인 세션은 기계적으로 적용했고 리뷰 세션은 불필요하다고 판단했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `rendering-content-visibility` 규칙 예는 `div` 목록이다. 행 3,000개 시험에서 `tr{content-visibility:auto}`는 계산값 `auto`지만 건너뛴 행 0, `div`는 2,895(Chromium 153.0.8010.12 headless). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Account-bound skills

- 계정·토큰이 필요해 실행하지 않고 코드로만 봤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `deploy-to-vercel`: `git remote`, `.vercel/project.json`, `vercel whoami`, `vercel teams list`로 상태 확인 → git push(묻고 나서 `git add .`·커밋·푸시) / `vercel deploy -y --no-wait` / 링크 후 배포 / `npm install -g vercel` + `vercel login` / 로그인 불가 시 `npx vercel@latest deploy [path] --temporary -y`("Do not ask the user to approve a CLI login or device code first"). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- Vercel 문서에 따르면 임시 배포는 로컬 빌드 후 늘 production으로 올라가고, 서버가 정한 시간 뒤 만료되며, 클레임 링크를 가진 사람은 누구든 프로젝트를 가져갈 수 있다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `vercel-cli-with-tokens`: 토큰 찾기 A~D(`printenv VERCEL_TOKEN`, `grep '^VERCEL_TOKEN=' .env`, `grep -i 'vercel' .env`, 사용자에게 묻기), `--token` 인자 금지, `npm install -g vercel`, Stripe Projects 요금제 변경은 묻고 나서. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `vercel-optimize`: Vercel CLI v53+, `vercel login`, `vercel link`, Observability Plus 필요. 스크립트는 HTTP를 직접 부르지 않고 `vercel metrics|usage|contract|api`를 실행한다. 오프라인 부분: `scan-codebase.mjs`는 원본 예제에서 `9 files, 0 routes, 15 scanners`, 0건, 프레임워크 `unknown`(0.038초). `packages/vercel-optimize-tests` 769개 통과(4.3초), TMPDIR에 임시 폴더 13개(92KB)가 남았다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Repo hygiene

- 라이선스: README 끝에 "MIT"뿐, LICENSE 파일 없음, GitHub API null. 앞머리 `license: MIT`는 React 스킬 4개. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `skills/*.zip` 5개 중 2개가 묵었다: `react-best-practices.zip`(2026-04-02, 규칙 69개, `bundle-analyzable-paths` 없음), `react-view-transitions.zip`(`references/troubleshooting.md` 없음). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `packages/react-best-practices-build/test-cases.json` 139개(bad 69, good 70)의 `ruleId`가 모두 빈 문자열이다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 루트 `package.json`은 의존성 `yaml` 2.9.0 하나, install류 스크립트 없음. `CLAUDE.md`는 `AGENTS.md` 심볼릭 링크(기여자용). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Limits and gotchas

- 코드만 읽는 리뷰·디자인 세션은 레이아웃 넘침을 판단하지 못했다. 가이드라인에 "Avoid unwanted scrollbars … fix content overflow"가 있어도 마찬가지였다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- Vercel 스킬에는 미감 지침이 없다. 디자인 세션 결과는 스킬 없는 기준선과 비슷한 카드 화면이었다([[ai-slop]]). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 문서 숫자 불일치: React "70" vs "40+", React Native 36·33·"16". [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 각 실험 1회. SendMessage로 이은 리뷰는 Agent 결과가 누적값(351.3초, 14회, 107,011토큰)이라 턴 값은 전사 타임스탬프로 쟀다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Security and privacy

- `vercel-cli-with-tokens`의 토큰 찾기 명령은 토큰 값을 도구 출력으로 내보내 대화 기록에 남긴다(코드로 확인). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `deploy-to-vercel`, `vercel-cli-with-tokens`는 CLI가 없으면 `npm install -g vercel`을 실행한다. `deploy-to-vercel`의 무로그인 경로는 `vercel@latest`(버전 고정 없음)로 프로젝트를 올려 공개 URL을 만든다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `writing-guidelines`는 실행 때 변경 가능한 `main`의 지시를 받아 따른다. web-design-guidelines는 2026-11-20에 고정 사본으로 바꿨다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `npx skills add`는 기본으로 skills.sh에 사용 기록을 보낸다. `DISABLE_TELEMETRY=1`·`DO_NOT_TRACK=1`로 끄고 가짜 HOME에서 설치했다([[agent-skills]]). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Use cases

- to-be 화면 PR 전 세부 점검: web-design-guidelines 리뷰 목록은 믿되 레이아웃은 headless(390px 등)로 따로 확인. 해 봤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 성능 리뷰 기준표: react-best-practices로 적용할 것과 하지 않을 것을 이유와 함께 받기. 해 봤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (아이디어) 스킬 도입 때 `main/`·WebFetch 줄을 찾아 고정 사본과 해시로 바꾸는 절차. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (아이디어) 모양·범위는 [[anthropic-skills]] frontend-design, 세부는 web-design-guidelines, 화면 확인은 headless 시험으로 나눠 쓰기. 함께 넣은 실행은 안 했다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — skills CLI, 같은 예제·기준선 비교. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[anthropic-skills]] — 디자인 기준선(frontend-design, 스킬 없음)과 `.sr-only` 넘침 원인. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[modern-web-guidance]] — 웹 플랫폼 규칙을 검색으로 꺼내 읽게 하는 다른 방식. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[impeccable]], [[hallmark]] — 규칙 탐지기와 렌더 린트. 넘침 같은 렌더링 문제는 화면을 여는 도구 몫. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[claude-code]], [[llm-evals]], [[ai-slop]], [[design-systems]]. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
