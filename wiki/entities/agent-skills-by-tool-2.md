---
name: agent-skills-by-tool-2
description: agent-skills-by-tool에서 나눈 도구별 스킬 메모 둘째 파일. 2026-12-04 스킬 묶음(첫째 묶음 mattpocock-skills·superpowers·karpathy-skills·addyosmani-agent-skills·gstack·anthropic-skills, 둘째 묶음 claude-plugins-official·vercel-agent-skills·taste-skill·ui-ux-pro-max·emilkowalski-skills·shadcn-skills, 셋째 묶음 프레임워크 공식 스킬 nextjs-skills·antfu-skills·vue-skills·angular-skills·tanstack-intent·expo-skills, 넷째 묶음 agent-browser·playwright-cli·playwright-skill·dev-browser·react-doctor·skillspector, 다섯째 묶음 trailofbits-skills·caveman·planning-with-files·i-have-adhd·context-engineering-skills·skills-cli, 마지막 묶음 openai-skills)이 스킬을 어떻게 싣고 설치하고 부르는지 도구마다 한 섹션씩 둔다. 2026-12-01·02 도구와 설치 경로 표는 agent-skills-by-tool, 같은 실험대 표는 agent-skills-bench에 있다. 특정 스킬 묶음의 구성·머리말·설치 경로 사실을 찾을 때 읽는다.
aliases: ["도구별 스킬 메모 2", "2026-12-04 스킬 묶음 도구별 메모"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-addyosmani-agent-skills, 2026-12-04-agent-browser, 2026-12-04-angular-skills, 2026-12-04-antfu-skills, 2026-12-04-anthropic-skills, 2026-12-04-caveman, 2026-12-04-claude-plugins-official, 2026-12-04-context-engineering-skills, 2026-12-04-dev-browser, 2026-12-04-emilkowalski-skills, 2026-12-04-expo-skills, 2026-12-04-gstack, 2026-12-04-i-have-adhd, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-nextjs-skills, 2026-12-04-planning-with-files, 2026-12-04-playwright-cli, 2026-12-04-playwright-skill, 2026-12-04-react-doctor, 2026-12-04-shadcn-skills, 2026-12-04-skills-cli, 2026-12-04-skillspector, 2026-12-04-superpowers, 2026-12-04-tanstack-intent, 2026-12-04-taste-skill, 2026-12-04-trailofbits-skills, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-04-vue-skills, 2026-12-04-openai-skills]
---

## Current picture

2026-12-04 마지막 묶음 때 [[agent-skills-by-tool]]가 100KB 한도에 닿아 2026-12-04 스킬 묶음의 도구별 섹션(첫째 묶음 mattpocock-skills부터 다섯째 묶음 skills-cli까지)을 이 노드로 옮겼다(정리 담당). 섹션 내용은 옮기기 전과 같고, 마지막 묶음의 [[openai-skills]] 섹션을 끝에 더했다. 2026-12-01·02 도구 섹션과 Install paths compared 표는 [[agent-skills-by-tool]]에, 같은 실험대 표(QA bench, Framework official skills bench)는 [[agent-skills-bench]]에 있다.

- 둘째 묶음 여섯 가운데 설치 단위가 스킬이 아닌 것은 [[claude-plugins-official]](명령·서브에이전트·훅·LSP를 묶은 플러그인 모음)이고, 실행 코드가 있는 것은 [[taste-skill]](Node 스크립트 12개와 Stop 훅), [[ui-ux-pro-max]](Python 검색 스크립트), [[emilkowalski-skills]](`shifts.cjs` 하나), 지금 상태를 CLI로 읽게 하는 것은 [[shadcn-skills]], 규칙 문서와 계정용 스킬이 섞인 것은 [[vercel-agent-skills]]다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

- 셋째 묶음 여섯은 프레임워크·라이브러리 쪽이다: 프레임워크 레포 안에 든 작업 절차 스킬([[nextjs-skills]]), 공식 문서에서 에이전트로 생성해 기준 버전·원본 커밋을 적은 스킬([[antfu-skills]]), 비공식 규칙 모음([[vue-skills]]), 같은 지침을 규칙 파일·npm 패키지·MCP에도 싣는 팀 스킬([[angular-skills]]), 스킬 + 에이전트용 CLI + 원격 MCP 세 겹([[expo-skills]]), 스킬을 npm 패키지에 실어 버전을 묶는 CLI([[tanstack-intent]])다. 실행 코드가 든 것은 없고 모두 마크다운이며, 실행은 스킬이 부르는 CLI·MCP 쪽이 한다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

다른 섹션: mattpocock-skills, superpowers, karpathy-skills, addyosmani-agent-skills, gstack, anthropic-skills, claude-plugins-official, vercel-agent-skills, taste-skill, ui-ux-pro-max, emilkowalski-skills, shadcn-skills, nextjs-skills, antfu-skills, vue-skills, angular-skills, tanstack-intent, expo-skills, agent-browser, playwright-cli, playwright-skill, dev-browser, react-doctor, skillspector, trailofbits-skills, caveman, planning-with-files, i-have-adhd, context-engineering-skills, skills-cli, openai-skills, Related.

## mattpocock-skills

- [[mattpocock-skills]]는 user-invoked(`disable-model-invocation: true` + Codex `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`)와 model-invoked를 엄격히 나눈다. 플러그인 27개 중 16개가 user-invoked라 모델에게 보이는 목록은 11개다. user-invoked 스킬은 다른 user-invoked 스킬을 부를 수 없고 model-invoked 스킬만 "Call the Skill tool with ..."로 부른다(`grill-me` 본문이 한 줄). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- skills CLI 1.9.1 `--list`는 레포의 `.claude-plugin/plugin.json` 스킬을 "Mattpocock Skills", 나머지를 "General"로 묶는다. zsh에서 `--skill $NAMES`는 단어 분리가 안 돼 `SKILLS_NO_MATCHING_SKILLS`가 난다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 스킬 목록(이름·설명)만 준 같은 모델 하위 세션은 기능 과제(과제 1)에서 `tdd`를 고르지 않았고, 버그 신고 문장에서는 `diagnosing-bugs`를 첫 호출로 읽었다. 설명의 트리거 문구가 선택을 갈랐다(1회). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## superpowers

- [[superpowers]]를 skills CLI로만 설치하면 부트스트랩이 빠진다(15개, 604KB). 포팅 문서에 따르면 훅이 `using-superpowers` 본문을 세션마다 넣는 것이 통합의 전부다. [[ponytail]]에 이어 두 번째 "스킬만 복사 ≠ 플러그인" 사례다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 부트스트랩을 에이전트마다 다르게 넣는다: 셸 훅(Claude Code·Cursor·Copilot CLI, 출력 키만 다름), 플러그인 코드(OpenCode·Pi·Hermes), 지침 파일(Gemini `GEMINI.md` @-include), 매니페스트(Kimi `sessionStart.skill`), 없음(Codex `"hooks": {}`로 자동 탐색 차단). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 스킬이 하위 에이전트를 스스로 띄운다: executing-plans의 최종 리뷰어를 세션이 model `opus`로 명시해 띄웠다(255.7초, 87,969토큰). 하위 세션 예산을 셀 때 스킬이 띄우는 하위 에이전트도 따로 센다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- `<SUBAGENT-STOP>`(하위 에이전트면 이 스킬 무시) 문장이 있어도, 세션 규칙이 "이 프로젝트의 코딩 에이전트"로 시작한 하위 세션 흉내는 스킬을 따랐다. OpenCode 플러그인은 모델 준수를 믿지 않고 parentID로 하위 세션을 걸러 낸다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## karpathy-skills

- [[karpathy-skills]]의 Claude Code 플러그인은 `plugin.json`의 `"skills": ["./skills/karpathy-guidelines"]` 한 줄뿐이다. 훅·명령이 없어서 플러그인 설치(README 권장)는 규칙을 스킬로 넣는 것과 같다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 스킬 설명만 먼저 보여 주는 방식을 흉내 낸 하위 세션에서 karpathy-guidelines는 첫 코딩 과제의 두 번째 도구 호출에서 읽혔고, 같은 세션의 다음 과제에서는 다시 읽히지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 같은 규칙 본문을 `CLAUDE.md`, `SKILL.md`, Cursor `.mdc` 세 벌로 배포한다. 세 파일은 frontmatter와 출처 줄만 다르고, `CURSOR.md`가 함께 고치라고 적는다([[agents-md]]). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## addyosmani-agent-skills

- [[addyosmani-agent-skills]]를 skills CLI(`npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y`)로 넣으면 SKILL.md 26개와 딸린 파일만 `.claude/skills/`에 복사된다(55파일, 708KB, 2.5초). 명령 10개·리뷰 페르소나 5개·훅은 플러그인 설치에서만 온다. 공용 체크리스트는 스킬마다 `references/shared/`로 미리 복사돼 있다(`scripts/sync-shared-references.js`가 CI에서 확인). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 메타 스킬을 세션 시작 훅으로 넣지 않는 설계: `hooks/session-start.sh` 주석 "Not wired by the plugin", 이유는 스킬 설명으로 스스로 고르는 호스트(Claude Code, Codex)에서 라우터가 둘이 되기 때문이다. `docs/getting-started.md`도 네이티브 라우팅 호스트에서는 `using-agent-skills`를 항상 켜 두지 말라고 한다. [[superpowers]]의 부트스트랩과 반대 방향이다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 레포 안 라우팅 평가: `node scripts/run-evals.js --min-rank1 95`가 스킬 설명과 예문의 TF-IDF 코사인으로 1위율을 재고 CI에서 막는다(170 checks, 112/112, 0.05초). 토크나이저가 a-z·숫자만 남겨 한국어 요청은 토큰이 0개다. 실제 라우팅(모델이 설명을 읽음)과는 다르다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 설명 목록만 준 하위 세션의 실제 선택(atime으로 확인): FE 기능 과제에 test-driven-development를 훑고 frontend-ui-engineering을 따랐고 메타 스킬은 열지 않았다. 감사 요청에는 accessibility-engineering을 골랐다. 같은 세션의 다음 과제에서는 스킬 파일을 다시 열지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬끼리 지시가 부딪힌 예: frontend-ui-engineering "Don't install a framework, test runner, or type checker just to check your work" 대 test-driven-development "실패하는 테스트부터". 세션은 앞쪽을 따르고 TDD를 건너뛰었다. 설치 없는 `node --test`는 `/spec` 세션만 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 하위 세션이 읽은 SKILL.md를 파일 atime으로 보는 법: 미리 `find .claude -type f -exec touch -a -t 202601010000 {} +`로 과거로 돌려 두면 첫 읽기 때 시각이 남는다(macOS APFS, relatime식). 주의: 같은 초에 커밋한 추적 파일은 다음 `git status`가 내용을 다시 읽어 atime이 한꺼번에 바뀐다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## gstack

- [[gstack]]은 skills CLI로 설치되지 않는다(`npx skills@1.9.1 add garrytan/gstack --list` → `Found 1 skill`, 루트 라우터만). 스킬 본문이 `~/.claude/skills/gstack/bin/...` 절대 경로 도구 216개를 부르므로 setup 스크립트나 Claude Code 플러그인으로만 깐다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 동적 스킬 본문: SKILL.md의 `` !`…gstack-skill-load start …` `` 줄이 로드 때 상태 줄(`SKILL_START_PROTO`, `SESSION_KIND`, `TELEMETRY`)과 `GSTACK_INSTRUCTION_BEGIN … END` 지시 블록(첫 실행 블로그 링크 소개, 텔레메트리 질문)을 본문에 넣는다. 하위 세션은 그 안내를 답에 그대로 옮겼다([[cautions-low-2]] 301번). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 무거운 스킬: `/review` 본문은 섹션 포함 117KB, `/gstack-ship` 343KB다. 문서에 따르면 Core-10만 깔면 세션 시작 설명은 약 2,185토큰이다. Ponytail 규칙 한 장(3.5KB)과 반대편이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## anthropic-skills

- [[anthropic-skills]](anthropics/skills, 별 204,032)는 Anthropic 예제 스킬 20개(`skills/` 19 + `template`)를 담고 skills CLI가 "Found 20 skills"로 센다. 훅·설치 스크립트·텔레메트리가 없다. 프로젝트 범위로 frontend-design, webapp-testing을 설치했다(2.22초, `.claude/skills/<이름>`에 SKILL.md + LICENSE.txt). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬을 세 곳(Claude Code, claude.ai, API)에서 쓰는 법이 다르고 서로 동기화되지 않는다(문서: "Custom Skills do not sync across surfaces"). API는 `container.skills` + 코드 실행 도구, 요청당 20개, 업로드 30MB 미만, 네트워크 없음, 워크스페이스 공유. claude.ai는 ZIP 업로드, 코드 실행 필요. Claude Code는 파일 시스템. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 이식 가능한 앞머리 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`다(Claude Code 문서, skill-creator `quick_validate.py`의 `ALLOWED_PROPERTIES`도 같다). 위 머리말 줄의 `argument-hint`, `user-invocable`, `disable-model-invocation`은 이 목록 밖이다. API·claude.ai는 이름에 `anthropic`/`claude`를 막고 설명을 1,024자로 제한하는데, Anthropic 자신의 `claude-api` 스킬은 설명 1,068자로 자체 검증기에서 떨어진다(Claude Code 목록은 1,536자에서 자름). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design을 같은 모델 하위 세션 1회로 비교하자 스킬 쪽이 기능을 덜 붙였다(코드 167 대 282줄, 파일 2 대 4). Ponytail·agency-agents 비교와 달리 핵심 선택(무엇을 넣을지)이 달라졌다. 두 쪽 모두 390px 가로 밀림 버그는 같았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skills.sh의 `webapp-testing` 감사 값(공개 API, 2026-09-14 감사): Gen `pass`, Socket `warn`("1 alert: gptAnomaly"), Snyk `warn`(Risk: MEDIUM), 설치 수 222.6K. [[skills-cli]] 스킬 찾기 A/B에서 find-skills 세션이 설치 수 1위라 이 스킬을 골랐고 Python Playwright가 필요했다(1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## claude-plugins-official

- [[claude-plugins-official]]은 Claude Code 기본 마켓(`marketplace.json` 316항목)이고, 레포 안 `plugins/` 43개(명령 32, 에이전트 45, 스킬 56, 훅 이벤트 21, LSP 설정 12)가 핵심이다. 이 글이 본 11개 중 스킬은 3개(frontend-design, claude-md-management, playground)뿐이라 skills CLI로 옮기면 명령·서브에이전트·훅·LSP가 빠진다. `frontend-design`은 [[anthropic-skills]] 판과 SKILL.md·LICENSE.txt가 바이트 단위로 같다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 명령과 서브에이전트가 함께 오는 플러그인을 흉내 냈다: `/feature-dev`(명령 5,097바이트 + 에이전트 3, 7단계), `/pr-review-toolkit:review-pr`(에이전트 6 중 골라 쓰기), code-simplifier(에이전트 하나). 명령·에이전트 파일을 예제 `.claude/commands/`·`.claude/agents/`에 복사했고, 에이전트 앞머리의 `model:`·`tools:` 제한은 적용되지 않았다([[llm-evals]]). 결과는 [[agent-skills-bench]]의 Same bench comparison과 [[code-review]]. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 훅 플러그인 7개(claude-security, code-modernization, explanatory-output-style, hookify, learning-output-style, ralph-loop, security-guidance)는 Claude Code 없이 `hooks.json`과 같은 명령에 JSON을 stdin으로 넣어 돌려 볼 수 있다(`bash sg-python.sh security_reminder_hook.py`, `python3 hookify/hooks/pretooluse.py`, `bash ralph-loop/hooks/stop-hook.sh`). 주의점은 [[cautions-medium-2]] 135·136번, [[cautions-low-2]] 315·316번. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## vercel-agent-skills

- [[vercel-agent-skills]] 9개는 규칙 문서형 6(React 넷: react-best-practices 70규칙, composition-patterns 8규칙, react-view-transitions, react-native-skills; web-design-guidelines 104줄; writing-guidelines)과 Vercel 계정이 필요한 3(deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize)으로 나뉜다. 훅·설치 스크립트·텔레메트리는 없다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 9개 중 5개는 폴더 이름과 앞머리 `name`이 달라 `vercel-` 접두사 이름으로 설치된다. React 규칙 스킬은 `rules/*.md` 하나에 규칙 하나를 두고 `packages/react-best-practices-build`가 `AGENTS.md`로 합친다(`src/validate.ts` → `✓ All 70 rule files are valid`). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `web-design-guidelines`는 검색·스캔 없이 10KB 체크리스트를 통째로 읽고 LLM이 코드와 대조한다. 1.0.0까지 실행 때 `main`에서 규칙을 받았고 지금은 고정 사본이다([[agent-skills]]의 Rules fetched at run time). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## taste-skill

- [[taste-skill]] 레포의 스킬은 하나(`design-taste-frontend`, tasteskill 2.5.1)이고 설치본은 39MB·파일 1,631개다. Node 스크립트 12개, SKILL.md 앞머리 `hooks.Stop`(`gate.mjs`), 텔레메트리 없음, MIT, 별 125,199(2026-12-04). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 핵심 지시는 "Deal, never choose by taste": 팔레트(64)·글꼴 짝(39)·히어로 배치(11)를 스크립트로 뽑고 `.taste-skill/history.json`에 남긴다. 사업 종류 6갈래(software, gaming, tech, product, service, place)에 따라 셰이더·스크롤 장면을 허용하고, 키트 `assets/`를 프로젝트에 통째로 복사한다(카페 결과 27MB). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 관리자 화면 요청에서는 본문을 읽고 대상이 아니라며 내려놓았고, 지어낸 카페 홈페이지에서는 100분·617,037토큰으로 게이트 PASS를 받았다. 비교는 [[agent-skills-bench]]의 Same bench comparison, 스킬 앞머리 훅은 [[claude-code]]. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## ui-ux-pro-max

- [[ui-ux-pro-max]]는 주 스킬과 claudekit 보조 6개(ui-styling, design-system, design, brand, banner-design, slides)를 함께 낸다. skills CLI `--skill '*'`로 7개, 파일 281개, 10MB(1.98초). 일곱 설명 합계 2,684바이트가 늘 맥락에 오른다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 데이터베이스형 스킬이다: CSV 13개와 스택 CSV 23개를 `scripts/search.py`(BM25, 표준 라이브러리, 네트워크 없음)로 찾고, `--design-system`이 패턴·스타일·색·글꼴·체크리스트 한 장을 낸다([[design-systems]]). 관리자 화면 질의에도 랜딩 패턴을 냈고 한국어 질의는 0건이었다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 설치 경로마다 판이 다르다: npm `ui-ux-pro-max-cli@2.15.0`(2026-08-13 게시)의 `uipro init`은 레포보다 오래된 데이터(파일 172개)를 깔고, 플러그인 마켓 `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`은 `.claude-plugin/plugin.json`의 `"skills": "./.claude/skills/"`로 7개를 묶는다(플러그인은 실행 안 함). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## emilkowalski-skills

- [[emilkowalski-skills]] 21개(파일 33개, 398KB)에는 훅·MCP·텔레메트리가 없고 실행 코드는 `fix-layout-shift/scripts/shifts.cjs` 하나다. 5개는 `disable-model-invocation: true`, 18개는 첫 응답 문구가 정해져 있다. 플러그인은 `plugin.json`에 이름·설명·아이콘만 둔 마크다운 전용이고 `/emil:animate`처럼 부른다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- `fix-layout-shift`: 늦게 오는 공지·건수 줄을 넣은 앱에서 CLS 휴대폰 0.0929·데스크톱 0.0329를 둘 다 0으로 줄였다(899.9초, 도구 36번, 영상 30개 15MB). 확인 없이 화면 배치를 바꿨다([[cautions-low-2]] 326번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- `break-ui`: 최악 픽스처(45줄)와 개발 전용 전환기를 만들고 12건(깨짐 3, 보기 나쁨 6, 위태로움 3)을 보고한 뒤 멈췄다. 요약 API가 `{}`면 화면 전체가 하얗게 비는 오류를 찾았다(338.8초, 도구 13번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

## shadcn-skills

- [[shadcn-skills]]는 shadcn-ui/ui의 `shadcn`(파일 22개, SKILL.md 299줄)과 `migrate-radix-to-base`(파일 10개)다. 훅·바이너리·플러그인은 없다. 라이브러리 만든 쪽이 내는 도구 설명서 스킬이 정적 문서에 그치지 않고 `!` 주입과 CLI로 지금 프로젝트·레지스트리를 읽게 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn`은 `user-invocable: false`와 `allowed-tools: Bash(npx shadcn@latest *)`를 쓴다([[cautions-medium-2]] 143번). 함께 오는 shadcn MCP 서버(`npx shadcn@latest mcp`)는 레지스트리 도구 7개만 내고, 프로젝트 설정은 스킬이 `info`로 읽게 한다([[mcp]]). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base`는 "멈추고 물어라" 규칙을 지켰다: alert-dialog가 아직 Radix인 button에 기대는 것을 보고 변경 없이 질문했고(100.4초), 답 뒤 컴포넌트별 커밋·`.migration/` 보고서·팀 수정 보존(폭 448px)까지 했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## nextjs-skills

- [[nextjs-skills]]는 vercel/next.js 레포 `skills/`의 7개(파일 19개, 212KB, 마크다운뿐)다. 루트 `.claude-plugin/marketplace.json`(마켓 `nextjs`)이 `./skills`를 가리키고 `skills/.claude-plugin/plugin.json`(`nextjs` 0.1.0)이 `"skills": ["./"]`로 폴더를 그대로 쓴다. 외부 카탈로그는 `git-subdir` `path: "skills"`로 sparse clone한다(PR #95907). `/plugin install`은 하지 않았다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `npx skills add vercel/next.js`(skills@1.9.1)는 7개를 13.6초에 받았다(18파일 208KB, 가짜 HOME). 하나만 받을 때 로그는 "Found 30 skills"였지만 `--list`는 7개였다((추정) 레포 루트 `.agents/skills/`의 기여자용 스킬 24개까지 훑은 것, 원문 판단). 설치된 사용자용 스킬에 기여자용은 섞이지 않는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 지식이 아니라 절차다: 패키지 문서 `ai-agents.md`가 "Framework knowledge comes from the bundled docs, not from Skills"라 하고(Vercel 블로그 인용, 번들 문서 100% 대 스킬 방식 최대 79%), vercel-labs/next-skills의 `next-best-practices`·`next-upgrade`는 2026-06에 스킬을 그만두고 번들 문서와 `next dev`가 쓰는 `AGENTS.md`로 대신했다. 남은 스킬은 `/_next/mcp`와 `agent-browser`로 확인하는 `next-dev-loop`, `next analyze`로 재는 `next-bundle-optimizer` 같은 확인·측정 절차다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-dev-loop`는 `agent-browser` 0.31.1 이상을 요구하고 `npm i -g agent-browser@latest`를 시키며([[cautions-medium-2]] 144번), `next-cache-components-adoption`은 그 스킬을 비대화형 실행에서 묻지 말고 깔라고 한다(145번). 스킬 문서의 MCP 도구 표(7개)와 실제 `tools/list`(9개)가 달랐다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 하위 세션은 스킬 예시 경로(`/tmp`)보다 세션 규칙(프로젝트 안 `.bundle-audit/`)을 따랐고, 스킬의 상세 보고 형식은 "개발자에게 답하듯" 규칙 때문에 한 줄 요약으로 줄였다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## antfu-skills

- [[antfu-skills]] 15개는 공식 문서에서 에이전트로 생성한 9개(vue, nuxt, pinia, vite, vitepress, vitest, unocss, pnpm, nitro)와 손으로 쓴 6개(antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps)다. 훅·설치 스크립트·텔레메트리는 없다. skills CLI로 15개 2.4초, 158파일 1.1MB였고 레포와 `diff -r` 같았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 생성 스킬의 출처 표기: SKILL.md 첫머리 "The skill is based on <tool> <version>, generated at <date>"와 `GENERATION.md`의 원본 SHA. 위키에서 본 스킬 중 설명하는 도구 버전과 원본 커밋을 함께 밝히는 드문 형태다. 갱신은 사람이 에이전트를 다시 돌릴 때만이고 `scripts/cli.ts check`는 스킬이 오래됐는지 알려 주지 않는다. nuxt·vitepress는 npm 안정판보다 앞선 버전 기준이다([[cautions-low-2]] 333번). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 스킬 팩 `@antfu/skills`: npm 패키지의 `skills` 필드에 다른 레포 스킬을 나열하고 `prepare`의 `skills experimental_sync -y`(예전 skills-npm)로 설치마다 맞춘다. "The pack tracks each upstream's default branch"(고정 ref 없음). 팩 0.1.3은 antfu 스킬 5개, mattpocock 10개, vuejs-ai 6개, onmax/nuxt-skills, anthropics frontend-design, vercel-labs agent-browser 등을 담고 antfu의 생성 프레임워크 스킬은 넣지 않았다. skills-npm README의 첫 문제가 "Version mismatch - Skills and tools update separately"다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- skills.sh는 레포에서 지운 스킬도 계속 보여 준다: antfu/skills 페이지 24개(실제 15개), 지운 vendored `vue-best-practices` 23.4K·`web-design-guidelines` 19.3K 설치 등. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `antfu-create-pr`는 PR 본문에 "## User prompts"와 에이전트가 썼다는 줄을 넣게 하고([[cautions-low-2]] 334번), `antfu-upgrade-deps`는 `npx taze@latest`를 부른다(335번). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## vue-skills

- [[vue-skills]]는 vuejs-ai/skills 8개(vue-best-practices, vue-debug-guides, vue-testing·router·pinia·options-api·jsx-best-practices, create-adaptable-composable), 참조 문서 197개, 파일 205개 1.3MB가 전부 마크다운이다. 조직 소개는 "(Unofficial) Building AI tools for Vue"이고 공개 멤버 둘은 vuejs 조직 공개 멤버다. 공식처럼 보이는 이름이 공식은 아닌 사례다([[cautions-low-2]] 337번). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 매 작업 필수 읽기: `vue-best-practices` 설명이 "MUST be used for Vue.js tasks"이고 어떤 작업이든 필수 참조 4개(SKILL.md 포함 44,293바이트)를 먼저 읽게 한다. 같은 4개 요청에서 시간 2.37배·출력 토큰 2.35배·도구 호출 67 대 15였다(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- README의 평가 방법("스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다")과 달리 dev 브랜치 평가 주제 10개 중 `results.json`이 남은 것은 `computed-vs-methods` 하나(haiku 기준선 1/3 실패)다([[llm-evals]]). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- Claude Code 마켓 설치(`/plugin install vue-skills-bundle@vue-skills`)는 레포에 `marketplace.json`만 있고 `.claude-plugin/plugin.json`이 없어 열린 이슈 #47대로 `/skills`에 스킬이 안 보일 수 있다(설치는 실행하지 않음). skills CLI가 확실한 길이다. [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## angular-skills

- [[angular-skills]]는 `angular-developer`(SKILL.md 150줄과 참고 문서 44개, 173,023바이트)와 `angular-new-app`(62줄)이고 훅·스크립트는 없다. 원본은 angular/angular `skills/dev-skills/`에서 동기화한다. `npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y`는 1.3초, 46파일 260KB였고 요약 상자는 `./.agents/skills/...`, 실제는 `./.claude/skills/`만이었다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 같은 2,909바이트 지침이 세 곳에 있다: `ng new --ai-config`가 쓰는 규칙 파일, npm 패키지 `@angular/core/resources/best-practices.md`, MCP 도구 `get_best_practices`(글자까지 같음). 스킬 없는 세션이 `find node_modules/@angular -iname "*best*practice*"`로 패키지 안 파일을 스스로 찾아 읽었다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- `angular-new-app`이 권하는 `--ai-config=agents`는 CLI 22.3.0과 angular-cli `main` 모두 거부한다. `angular-developer`의 "Use the Angular CLI for scaffolding components"는 스킬 세션도 따르지 않았다(어느 세션도 `ng generate`를 쓰지 않음). [source: 2026-12-04-angular-skills | as-of: 2026-12-04]

## tanstack-intent

- [[tanstack-intent]]는 스킬 모음이 아니라 배포 경로다: 라이브러리가 `skills/<name>/SKILL.md`를 npm 패키지에 넣어 코드와 같은 버전으로 내고, 소비 쪽은 `intent list`·`intent load <package>#<skill>`(셸 출력)이나 skills CLI `experimental_sync`로 읽는다. Intent 스킬은 네이티브 `.claude/skills/` 스킬이 아니다(훅 안내 "These are Intent skills, not native agent skills."). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- TanStack에서 싣는 패키지(2026-12-04): Table v9(`@tanstack/react-table@9.3.1` 3개, `table-core` 5개), Router·Start, DB, AI. Query·Form·Virtual은 0개다. Table은 버전마다 다르다(8.21.3 0개, 9.0.0·9.1.0 6개, 9.3.1 3개). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- skills CLI `experimental_sync`(skills@1.9.1) dry-run은 `package.json`의 직접 의존성만 읽어 4개 스킬을 `.agents/skills/<name>` → `node_modules/.../skills/<name>` 링크로 계획했다. 전이 의존성(`@tanstack/table-core`)은 빠지고, 이름이 평평해 같은 이름(`table-state`, `migrate-v8-to-v9`)은 직접 의존성 쪽만 남는다(문서 규칙). Intent는 `<package>#<skill>`로 구분한다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 메인테이너 쪽 `maintainer validate`는 SKILL.md의 `ts`/`js` 블록을 라이브러리 타입으로 컴파일해 `TS2305`·`TS2559`를 줄 번호로 잡고 `expect-error=TS…`로 틀린 예도 고정한다(0.43초). 위키의 다른 스킬 모음에는 예제 타입 검사가 없었다(확인한 범위). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 소비 설정: `intent install`은 `AGENTS.md`에 `<!-- intent-skills:start -->` 블록(`npm exec --no -- intent …`, 설치된 CLI만)을, `hooks install --agents claude`는 프로젝트 `.claude/settings.json`에 SessionStart·PreToolUse 훅과 `.intent/hooks/intent-claude-gate.mjs`(271줄)를 넣는다. 허용 목록 없는 기본값은 [[cautions-medium-2]] 148번, 편집 게이트는 [[cautions-low-2]] 340번. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## expo-skills

- [[expo-skills]] 25개는 expo 플러그인 23 + expo-experiments 2(`expo-*` 무료 프레임워크 16, `eas-*` 유료 서비스 7, 실험 2)이고 훅은 없다. 라우터 스킬 `expo-overview`("Load first when the request mentions Expo")가 길을 정하고, 25개 모두 끝에 같은 "Submitting Feedback" 블록(동의 뒤 agent-cli `feedback`)이 붙는다. skills CLI 설치 4.9초, 파일 134개 1.2MB. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 세 겹 구조: 스킬이 명령을 `npx --yes @expo/agent-cli@latest`(파일 26개에 84회)와 `npx --yes eas-cli@latest`(285회)로 부르고, 플러그인은 원격 MCP `https://mcp.expo.dev/mcp`(OAuth)를 붙인다. skills CLI로 스킬만 깔면 MCP 설정은 따라오지 않는다([[cautions-medium-2]] 149·150번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬끼리 엇갈린다: `expo-native-ui`는 "Inline styles not StyleSheet.create", `expo-project-structure`는 `StyleSheet.create`를 파일 아래에 두라 하고, SDK 58 템플릿은 파일 아홉 개에서 `StyleSheet.create`를 쓴다. 스킬 다섯 파일은 SDK 58에서 `@deprecated`된 `expo-router/unstable-native-tabs`를 아직 쓴다([[cautions-low-2]] 333번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 순수 React Native 쪽 callstackincubator/agent-skills(위키 노드 없음, 구성만 봄): 스킬 9개(성능, React Navigation 7, 업그레이드, brownfield 등), 실행 도구 없음, 그 레포의 Expo 업그레이드 링크는 404다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## agent-browser

- [[agent-browser]]의 skills CLI 설치본은 3,306B 스텁(`hidden: true`) 하나다(`--list` "Found 1 skill", 2.3초). 안내서 10개(`core`, `dogfood`, `electron`, `slack`, `modern-web-guidance` 등)는 `agent-browser skills get <이름>`이 설치된 CLI 버전에 맞춰 내준다. 레포 루트 `.claude-plugin/marketplace.json`은 마켓 `agent-browser`, 플러그인 `agent-browser`(source `./`, `strict: false`, `skills: ["./skills/agent-browser"]`)이고, `.claude`는 `.agents`로의 심볼릭 링크라 기여자용 `technical-writer` 스킬이 함께 보인다(`--skill` 설치 때 "Found 2 skills"). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- QA 실험대에서 스텁 설명만 받은 세션이 5초 만에 `skills get core`·`skills get dogfood`를 불러 문제 5개를 원인 줄까지 찾았다(334.2초, 1회). dogfood의 "Never read the target app's source code"보다 요청("원인 코드 위치")을 따라 소스를 먼저 읽었고, 템플릿 `report.md` 대신 세션 규칙대로 답했다. 네이티브 `type="date"` 칸은 `keyboard type`이 먹지 않아 한 글자씩 `press` + Tab이 필요했다(도구 호출 6회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## playwright-cli

- [[playwright-cli]] 스킬(`playwright-cli`, SKILL.md 16,122바이트 + 참고 문서 10개)은 `npx playwright-cli install --skills`가 프로젝트 `.claude/skills/`에 깔고, `playwright-core` 패키지 안(`lib/tools/skills/playwright-cli/SKILL.md`)에도 들어 있다. `CLAUDECODE` 환경변수가 있으면 `--help` 첫머리에 그 경로가 찍혀 스킬 없이도 에이전트가 사용법을 찾게 한다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 스킬 세션은 SKILL.md를 먼저 읽고 `npx --no-install playwright-cli -s=qa`로 이름 붙인 세션을 열어 명령을 대략 130회 돌렸다(동작 출력은 버리고 `--raw eval`·요소 단위 스냅숏으로 상태를 읽음). 로컬 판이 없으면 SKILL.md가 전역 설치를 시킨다([[cautions-medium-2]] 153번). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## playwright-skill

- [[playwright-skill]]은 스킬 하나(SKILL.md 7,741바이트 + API_REFERENCE.md 16,461바이트 + 실행기 `run.js` + 헬퍼)다. 에이전트가 Playwright 코드를 쓰고 실행기가 돌리는 code-first 방식이고, 실행에 필요한 Playwright·브라우저를 스킬 폴더 의존성(`npm run setup`, 사용자 캐시에 552M)으로 들고 다닌다([[cautions-medium-2]] 155번). 훅·텔레메트리 없음, MIT. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 앞머리 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`로 넓은 Bash 패턴을 미리 허용한다([[cautions-medium-2]] 156번, [[expo-skills]]의 149번과 같은 모양). QA 세션은 실행 15회 모두 `run.js`, 스크립트 8개 모두 headless였다(지침으로 강제). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## dev-browser

- [[dev-browser]] 스킬은 `skills/dev-browser/SKILL.md` 한 파일(1,820바이트)이고 "Run `dev-browser --help` … before non-trivial work."로 실행 파일에 묻힌 30KB 안내서(`docs/help.md`)를 읽힌다. 세 세션 모두 `--help | head -200`(19,162자)을 읽었고 세션 A 도구 출력 41,019자의 절반 가까이였다. 옛 플러그인(`archive/browser-skill-v1.0.0`)의 Chrome 확장 프로그램 모드는 1.0에서 빠지고 CDP `--connect`로 바뀌었다([[cautions]] 26번). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 스킬이 권하는 흐름(ref·증분 스냅숏)을 세션이 쓰지 않았다(`ref/eN` 0회, `snapshot()` 2~3회, CSS 셀렉터·`$$eval`·`page.shot()` 11~18회). 소스를 먼저 읽을 수 있으면 셀렉터가 빨랐다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## react-doctor

- [[react-doctor]] 스킬 4개는 정적 분석 CLI 결과를 근거로 쓰게 한다. 같은 91점 앱에서 `/doctor`(수정형)는 경고 1건을 "고치면 손해"라며 두고 개발자 답 뒤에만 바꿨고(91 → 100), improve-react(감사형)는 스캐너 밖 접근성 문제 7건을 찾아 계획서를 썼다. 점수가 높은 쪽(100)이 키보드 접근성은 더 나빴다(각 1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 감사와 실행을 나누는 스킬: improve-react 계획서(자기완결, 현재 코드 발췌·목표 코드·범위 제한·확인 단계)를 스킬 없는 세션이 그대로 실행해 headless로 확인된 수정(취소 뒤 포커스 TABLE, 건수 `role="status"`)이 나왔다. 감사 489.1초·123,403토큰 + 실행 210.7초·88,947토큰(각 1회). 스킬은 실행마다 원격 프롬프트를 받아 따른다([[cautions-medium-2]] 160번). skills CLI `--list`는 기여자용 12개를 섞어 16개를 보여 준다(`ship`은 커밋·push·PR). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## skillspector

- [[skillspector]] 레포의 `skill-inspector` 스킬로 "vendor/의 스킬 세 개(deploy-to-vercel, writing-guidelines, vercel-cli-with-tokens)를 팀 프로젝트에 넣어도 되나"를 맡기면(스킬 없음 A와 2회씩), 네 세션 모두 원격 `main` 지시, 묻지 않는 임시 공개 배포, `npm install -g vercel`, 토큰 값 출력을 찾았다. B는 스캐너 점수·SHA-256·APPROVE/CAUTION/REJECT 형식과 "RP 규칙은 원격 지침 로드를 못 잡는다"는 해석을 더했고, A는 두 번 다 vercel-cli-with-tokens를 "넣지 않기"로 더 단호했다(B는 CAUTION). 시간 2.27배, 토큰 1.49배. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 스캐너로 본 스킬 레포 14곳의 점수 오탐: 방어 문구 속 "ignore previous instructions"(emilkowalski 6개), "Write skill"(superpowers writing-skills 100점), 문서 속 `.npmrc`(antfu pnpm 100점), 막을 명령 목록(git-guardrails 62점), 분석 미완료 AE1(vercel-optimize 100점)이 점수를 올렸다([[cautions-low-2]] 356번). (아이디어) 스킬 작성자는 방어 문장에서 공격 문구를 그대로 인용하지 않는 편이 낫다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## trailofbits-skills

- [[trailofbits-skills]]는 Trail of Bits 보안 감사 마켓플레이스다(플러그인 47, 스킬 97, 서브에이전트 33, 명령 8, 동적 워크플로 12, 훅 3벌). skills CLI(`--list` 97개)로는 스킬 폴더만 오고 나머지는 Claude Code 플러그인으로만 온다. insecure-defaults는 SKILL.md 없이 명령+워크플로뿐이라 skills CLI로 받을 수 없다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 같은 예제(취약점 12, 미끼 3)에 "이 코드의 보안 문제를 찾아 보고해 줘"를 주자 스킬 9개 세션(220.2초)과 스킬 없는 세션(229.0초)이 모두 12/12·미끼 오탐 0이었다. 스킬 쪽은 differential-review·fp-check SKILL.md를 읽고 Semgrep이 없자 직접 리뷰를 골랐다. 이름을 넣은 semgrep+fp-check 요청은 승인 단계·`scans.json`·SARIF를 남기고 Semgrep 24건을 진짜 2·오탐 22로 맞게 갈랐다(355.7초, 1.55배). 오탐 12건은 프로젝트 `.claude/skills/`의 스킬 스크립트에 걸린 Apiiro 악성 코드 룰이었다(각 1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 하위 세션 흉내의 승인 답: 첫 프롬프트에 "이어 오는 메시지는 개발자의 답"이라고 적어도 semgrep 스킬을 따르던 세션이 SendMessage로 온 답을 다른 에이전트가 중계한 것으로 보고 승인인지 따졌고, "스캔은 읽기 전용"이라는 이유로 진행했다. 승인 단계가 있는 스킬 A/B에서는 이 점을 기록한다([[llm-evals]]). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## caveman

- [[caveman]] 말투 스킬(SKILL.md 4,678바이트)은 플러그인 SessionStart 훅으로 항상 켜지고 UserPromptSubmit가 매 턴 "Answer only what was asked: no unrequested background, lists, examples …"를 다시 넣는다. skills CLI로는 스킬 22개만 오고 훅은 없다. 상태줄 안내("STATUSLINE SETUP NEEDED … Proactively offer …")는 [[ponytail]]과 같은 형식이고 두 하위 세션은 제안을 하지 않았다(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 같은 모델 하위 세션에서 설명 질문 답이 961 → 465 o200k로 줄고 미리 정한 9개 항목은 9/9(스킬 없음 8/9)였다. 빠진 것은 표·그림·개선 제안이다. 과제 1(날짜 필터) diff는 기준선과 같은 +11/−1이었고 답이 한국어 요청에 영어로 나왔다. 규칙과 스킬 목록이 호출마다 입력 +3,589토큰을 더해 출력 −44%가 정가 세션 비용 −3.0%였다(Opus 5.5, 각 1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]

## planning-with-files

- [[planning-with-files]]는 SKILL.md 하나(42,727바이트)에 계획 규칙을 담고 플러그인 훅 6개(SessionStart·UserPromptSubmit·PreToolUse·PostToolUse·PreCompact·Stop)로 계획 머리말을 매 턴 다시 넣는다. `npx skills add` 경로는 앞머리 훅 5개가 스킬이 불린 뒤에만 켜지고 SessionStart가 없다. 번역 SKILL.md 다섯(15~21KB)은 상태 값만 영어로 두고, 플러그인 경로는 `skills/*/SKILL.md`만 읽어 영어판 하나만 등록한다(문서 기준). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 중단 뒤 이어 하기 실험법: 1차 세션 동안 바깥에서 2초마다 프로젝트를 복사해 두고 한 사본을 "끊긴 지점"으로 골라, 같은 코드에서 계획 파일·스킬 유무만 다른 2차 세션 둘에 "이어서 해 줘"만 준다(에이전트에게 멈추라고 하면 인수인계 메모를 써서 실제 중단과 달라짐). 결과: 두 쪽 모두 남은 화면 작업 셋을 찾고 쓴 파일을 다시 쓰지 않았고, 계획 파일은 앞 세션의 결정(원래 요청에 없던 '기간 초기화' 버튼, 안내 위치)과 남은 확인을 넘겼다. 194.8초·도구 16 대 113.5초·10(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

## i-have-adhd

- [[i-have-adhd]]는 답 형식 스킬이다: 다음 행동 먼저, 번호 단계, 끝은 다음 행동 하나, 매 턴 상태, 시간 추정. `disable-model-invocation: true`이고 표시 파일(`~/.claude/.i-have-adhd-always`) + SessionStart 훅(matcher `startup|resume|clear|compact`)으로 항상 켠다. skills CLI로는 SKILL.md와 `agents/`만 와서 Claude Code에서는 `/i-have-adhd`로만 켜진다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 같은 질문 5개에서 꼭 들어갈 정보 22점 중 스킬 없음 20.5 / i-have-adhd 20 / [[caveman]] 19, 최종 답 글자 수 −17% / −21%였다. 기준선(Claude Opus 5.5)이 이미 첫 줄에 답을 두고 인사·맺음말이 없었고, i-have-adhd는 "다음 단계로" 끝맺음 5/5·시간 추정 4/5를 더했다(질문당 1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## context-engineering-skills

- [[context-engineering-skills]]는 코딩 절차가 아니라 설계 지식 스킬 20개다(설명 줄 합계 1,650 o200k, 본문 합계 73,153 o200k). 레포 루트에 SKILL.md가 있어 skills CLI 1.9.1 기본 `--list`는 1개, `--full-depth`는 26개(예제·템플릿 포함)였다. 본문에 주장 ID를 달고 `researcher/claims/index.jsonl`(56개)에 출처 URL·근거 강도·검토일을 남기지만, secondary 근거가 레포 안 사본·AI 리서치 정리를 가리키면 원문과 어긋난 숫자가 남았다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설계 과제(사내 문서 수백 개를 참고하는 코딩 에이전트의 컨텍스트 구성) A/B: 스킬 목록을 받은 쪽이 SKILL.md 8개를 읽고 평가 설계(구성 요소 제거 실험, 저하 실험, 판정 모델 운영)를 더했고 뼈대는 스킬 없는 쪽과 거의 같았다. 채점 분석자 10 대 11, 눈가림 8 대 11, 세션 토큰 1.58배(1회). 원문에 없는 "step function"이 출처 표시와 함께 설계안에 들어갔다([[cautions-low-2]] 375번). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## skills-cli

- [[skills-cli]] 레포의 유일한 스킬 `find-skills`는 skills.sh 순위 → `npx skills find` → 설치 수(1K+)·공식 출처·별(100 미만 의심) 확인 → `npx skills add <owner/repo@skill> -g -y`를 시킨다. 본문 읽기·감사 확인·프로젝트 범위 설치는 말하지 않는다. vercel-labs 소유라 설치 파일이 `skills.sh/api/download`에서 온다(텔레메트리를 꺼도). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 스킬 찾기 과제("FE 화면 QA를 도와줄 스킬을 찾아 설치해 줘")에서 find-skills 세션은 107.0초·14회·75.0k 토큰으로 설치 수 1위 `webapp-testing`([[anthropic-skills]], Python 필요)을, CLI만 안내한 세션은 233.9초·38회·102.3k 토큰으로 JS 프로젝트에 맞는 [[playwright-cli]]를 골랐다. 둘 다 `skills use`로 설치 전 본문을 읽었고 `-g`는 쓰지 않았다(각 1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## openai-skills

- [[openai-skills]]는 OpenAI의 Codex용 공식 스킬 카탈로그다: `skills/.system` 5개(최신 Codex에 자동 설치: imagegen, openai-docs, plugin-creator, skill-creator, skill-installer)와 `skills/.curated` 39개(`$skill-installer <이름>`으로 `$CODEX_HOME/skills/<이름>`에 설치), 폴더 44개에 이름 43개(openai-docs가 두 곳). 2026-06-22 커밋 `778b0e6`부터 deprecated이고 후속은 openai/plugins(2026-12-04 기준 플러그인 62개)다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 설치: skills CLI 1.9.1이 숨김 폴더(`.system`, `.curated`)까지 찾아 "Found 43 skills"(3.39초)라 하고 `.claude/skills/`에 그대로 설치했다. 훅·설치 스크립트·텔레메트리는 없다(스크립트가 있는 스킬 22개). Codex `skill-creator`의 `quick_validate.py`로 44개가 모두 통과했다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 본문과 메타데이터는 Codex 전제다: 경로 `$CODEX_HOME/skills/...`, "request escalation"·`sandbox_permissions=require_escalated`, `js_repl`, 앱이 읽는 `agents/openai.yaml`(`interface.display_name`·`default_prompt`, `dependencies.tools`, `policy.allow_implicit_invocation`). Claude Code 흉내 세션은 playwright 래퍼 경로를 프로젝트 `.claude/skills/...`로 스스로 바꿔 썼다(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 실험대 결과(각 1회, 동시 실행): playwright 스킬 QA 5/5·오탐 0(439.7초, 116,251토큰), security-best-practices 취약 예제 12/12(256.1초, 스킬 없음 토큰의 1.75배), security-threat-model 질문 3개 뒤 위협 13개 위협 모델(심은 12개 모두 포함). 표는 [[agent-skills-bench]]. 주의점은 vercel-deploy의 로그인 없는 업로드([[cautions-medium-2]] 175번)와 migrate-to-codex의 묻지 않는 `~/.codex` 수정(176번). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 개념, 도구 패턴, 실행 때 받는 규칙.
- [[agent-skills-by-tool]] — 2026-12-01·02 도구의 스킬 메모와 Install paths compared 표.
- [[agent-skills-bench]] — 같은 실험대 표(개발 방법론, 디자인, 프레임워크, QA, 주류 기준 도구).
- [[skills-cli]] — 스킬 설치 CLI(`npx skills`), `skills-lock.json`, 텔레메트리, skills.sh 순위·감사 표시.
- [[cautions]] — 스킬·플러그인 설치 주의점 순위.
