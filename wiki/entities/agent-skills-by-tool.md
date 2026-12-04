---
name: agent-skills-by-tool
description: agent-skills 노드에서 나눈 도구별 스킬 메모. 위키의 도구 쉰일곱 개가 스킬을 어떻게 싣고 설치하고 부르는지 도구마다 한 섹션씩(modern-web-guidance부터 2026-12-04 둘째 묶음의 claude-plugins-official, vercel-agent-skills, taste-skill, ui-ux-pro-max, emilkowalski-skills, shadcn-skills와 셋째 묶음의 nextjs-skills, antfu-skills, vue-skills, angular-skills, tanstack-intent, expo-skills와 넷째 묶음의 agent-browser, playwright-cli, playwright-skill, dev-browser, react-doctor, skillspector와 다섯째 스킬 묶음의 trailofbits-skills, caveman, planning-with-files, i-have-adhd, context-engineering-skills, skills-cli까지) 모았고, agent-skills에서 옮긴 설치 경로 표와 셋째·넷째 묶음 실험대 표도 둔다. 특정 도구의 스킬 구성·머리말·설치 경로 사실을 찾을 때 읽고, 비교·요약·같은 실험대 표는 agent-skills에서 본다.
aliases: ["도구별 스킬 메모", "agent skills by tool"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-archify, 2026-12-01-astryx, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-diagram-design, 2026-12-01-distilly, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-fast-anything, 2026-12-01-floorplan, 2026-12-01-gpui, 2026-12-01-hallmark, 2026-12-01-impeccable, 2026-12-01-knowledge-work-plugins, 2026-12-01-mastra, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-paperclip, 2026-12-01-plannotator, 2026-12-01-ponytail, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-01-thinkrail, 2026-12-01-truss, 2026-12-01-understand-anything, 2026-12-04-addyosmani-agent-skills, 2026-12-04-anthropic-skills, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-gstack, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-04-nextjs-skills, 2026-12-04-antfu-skills, 2026-12-04-vue-skills, 2026-12-04-angular-skills, 2026-12-04-tanstack-intent, 2026-12-04-expo-skills, 2026-12-04-agent-browser, 2026-12-04-playwright-cli, 2026-12-04-playwright-skill, 2026-12-04-dev-browser, 2026-12-04-react-doctor, 2026-12-04-skillspector, 2026-12-04-trailofbits-skills, 2026-12-04-caveman, 2026-12-04-planning-with-files, 2026-12-04-i-have-adhd, 2026-12-04-context-engineering-skills, 2026-12-04-skills-cli]
---

## Current picture

2026-12-04에 [[agent-skills]]가 100KB에 가까워져 도구별 섹션을 이 노드로 옮겼다(정리 담당). 섹션 내용은 옮기기 전과 같고, 둘째 묶음 여섯 섹션과 셋째 묶음(프레임워크 공식 스킬) 여섯 섹션을 새로 더했다. 비교와 요약(Same bench comparison, Rules fetched at run time)은 [[agent-skills]]에 남아 있고(skills CLI 섹션은 2026-12-04 다섯째 스킬 묶음 때 [[skills-cli]]로 옮김), Install paths compared 표는 같은 이유로 이 노드로 옮겼다. 넷째 묶음 여섯 섹션과 QA bench도 더했다. 다섯째 스킬 묶음(보안·토큰·생태계) 여섯 섹션은 skillspector 뒤에 더했다.

- 둘째 묶음 여섯 가운데 설치 단위가 스킬이 아닌 것은 [[claude-plugins-official]](명령·서브에이전트·훅·LSP를 묶은 플러그인 모음)이고, 실행 코드가 있는 것은 [[taste-skill]](Node 스크립트 12개와 Stop 훅), [[ui-ux-pro-max]](Python 검색 스크립트), [[emilkowalski-skills]](`shifts.cjs` 하나), 지금 상태를 CLI로 읽게 하는 것은 [[shadcn-skills]], 규칙 문서와 계정용 스킬이 섞인 것은 [[vercel-agent-skills]]다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

- 셋째 묶음 여섯은 프레임워크·라이브러리 쪽이다: 프레임워크 레포 안에 든 작업 절차 스킬([[nextjs-skills]]), 공식 문서에서 에이전트로 생성해 기준 버전·원본 커밋을 적은 스킬([[antfu-skills]]), 비공식 규칙 모음([[vue-skills]]), 같은 지침을 규칙 파일·npm 패키지·MCP에도 싣는 팀 스킬([[angular-skills]]), 스킬 + 에이전트용 CLI + 원격 MCP 세 겹([[expo-skills]]), 스킬을 npm 패키지에 실어 버전을 묶는 CLI([[tanstack-intent]])다. 실행 코드가 든 것은 없고 모두 마크다운이며, 실행은 스킬이 부르는 CLI·MCP 쪽이 한다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

다른 섹션: modern-web-guidance, open-code-review, qmd, astryx, chrome-devtools-mcp, understand-anything, impeccable, diagram-design, mastra, craft-anything, ponytail, archify, hallmark, plannotator, fast-anything, rea, agency-agents, agentmemory, knowledge-work-plugins, floorplan, ecc, truss, paperclip, elephant-goldfish-model, distilly, gpui-kit, open-design, openagents, thinkrail, mattpocock-skills, superpowers, karpathy-skills, addyosmani-agent-skills, gstack, anthropic-skills, claude-plugins-official, vercel-agent-skills, taste-skill, ui-ux-pro-max, emilkowalski-skills, shadcn-skills, nextjs-skills, antfu-skills, vue-skills, angular-skills, tanstack-intent, expo-skills, agent-browser, playwright-cli, playwright-skill, dev-browser, react-doctor, skillspector, trailofbits-skills, caveman, planning-with-files, i-have-adhd, context-engineering-skills, skills-cli, Install paths compared, Framework official skills bench, QA bench, Related.

## modern-web-guidance

- modern-web-guidance는 `npx modern-web-guidance install`(내부적으로 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`)로 프로젝트의 `./.claude/skills/modern-web-guidance`(2.5MB)와 `skills-lock.json`을 만든다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 스킬이 에이전트에 지식을 주는 방식 사례: 가이드 213개를 `search`로 ID를 고르고 `retrieve`로 필요한 것만 읽게 해 컨텍스트를 아낀다. 큰 출력(9.5KB 초과, 파이프)은 임시 파일로 돌리고 파일 도구로 읽으라고 안내한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 검색 결과가 맞는지는 에이전트가 `description`을 읽고 판단하도록 스킬 지침에 적혀 있다. 무관한 질의에도 결과 10개를 돌려주기 때문이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드 효과에 대한 레포 자체 평가 통과율은 49~56%에서 85~97%라고 한다. 직접 검증한 수치가 아니다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## open-code-review

- `open-code-review`(전체 모드)와 `open-code-review-delegate`(위임 모드) 두 스킬이 레포 하나에 들어 있고 `npx skills add alibaba/open-code-review`로 설치한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 스킬과 CLI 버전이 따로 움직인다. SKILL.md에 `--format`을 지원하지 않는 CLI 버전에 대응하는 절차가 들어 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 스킬이 호스트 에이전트에게 주는 것은 명령 순서와 결과 형식(JSON 필드)이고, 형식이 지켜졌는지는 CLI가 검증하지 않는다. 커버리지 검증 스크립트를 직접 만들어야 했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## qmd

- `qmd skill install`은 현재 폴더의 `.agents/skills/qmd`에 스킬을 쓰고 `--yes`면 `.claude/skills/qmd` 링크도 만든다. `--global`은 `~/.agents/skills`, `~/.claude/skills`에 쓴다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd가 설치하는 SKILL.md는 짧은 부트스트랩이고 실제 지침은 실행 때 `qmd skill show`로 설치된 버전에 맞춰 불러온다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd 스킬은 "내장 확장 모델보다 에이전트가 질의를 더 잘 쓰니 lex/vec/hyde를 직접 써라"라고 안내한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## astryx

- Astryx 레포의 Claude Code·Codex 플러그인 `plugins/astryx`는 "UI 작업 때 `astryx build`부터 하라"는 스킬 하나다. 설치하지 않고 읽기만 했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- `astryx init --user`는 `~/.agents/skills/astryx/SKILL.md`를 쓰고 `~/.claude/skills` 같은 곳에 링크한다. 실행하지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

## chrome-devtools-mcp

- [[chrome-devtools-mcp]]는 Claude Code 플러그인으로도 배포되며 스킬을 함께 받을 수 있다. `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` 후 `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`(실행해 보지 않음). [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## understand-anything

- [[understand-anything]]은 Claude Code 플러그인으로 스킬 9개(/understand, /understand-dashboard, /understand-chat, /understand-explain, /understand-onboard, /understand-diff, /understand-domain, /understand-knowledge, /understand-figma), 서브에이전트 정의 12개, 훅 2개(PostToolUse, SessionStart)를 묶는다. 설치: /plugin marketplace add Egonex-AI/Understand-Anything → /plugin install understand-anything (실행 안 함). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[understand-anything]] 원라인 설치 install.sh는 ~/.understand-anything/repo에 클론하고 ~/.agents/skills, ~/.copilot/skills, ~/.kiro/skills 등 플랫폼별 폴더에 심볼릭 링크를 만든다(실행 안 함). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[understand-anything]]의 /understand SKILL.md는 69,580바이트로, architecture-analyzer·tour-builder 서브에이전트에게 구조 분석 스크립트를 매번 새로 써서 돌리게 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 이번에는 `~/.claude`에 설치하지 않고, 분석 에이전트가 SKILL.md와 서브에이전트 정의를 읽어 Phase 0~7을 한 에이전트로 순서대로 수행했다. 서브에이전트 병렬 실행은 재현하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## impeccable

- [[impeccable]]은 `npx impeccable install --providers=claude --scope=project -y`로 `.claude/skills/impeccable`(2.3MB, 지침 46개), `.claude/agents/` 보조 에이전트 5개, `.claude/settings.local.json` 훅을 프로젝트에 설치했다. 엔진은 `$IMPECCABLE_HOME/bin/<버전>`(기본 `~/.impeccable/bin`)에 둔다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[impeccable]]은 스킬 지침(critique.md)이 A(LLM 리뷰)와 B(탐지기)를 격리된 서브에이전트로 돌리라고 요구하고, 위임·CI 실행에서는 `⚠️ DEGRADED` 표시와 `Questions skipped`를 쓰게 한다. 에이전트(이번에는 Claude 서브에이전트와 부모 에이전트)가 스킬 절차를 직접 따라 critique와 polish를 한 사례다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[impeccable]]의 `scripts/token-budget.json`은 스킬 파일마다 바이트 상한을 두고 빌드에서 검사한다(예: critique.md 30,500바이트). 스킬이 컨텍스트를 관리하는 또 하나의 방식이다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- `-y`는 훅 설치 동의로 처리된다. 설치기는 가장 가까운 `.git` 상위 폴더를 프로젝트 루트로 잡아, 예제 폴더에 `git init`을 먼저 했다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 같은 스킬이 레포의 도구별·플러그인 폴더 23곳에 2.3MB씩 복사돼 있다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]

## diagram-design

- 호스트 에이전트(이번에는 분석 에이전트 자신)가 스킬 절차를 끝까지 따라 실제 산출물을 만든 사례다. [[diagram-design]]의 SKILL.md → 타입 문서 → 템플릿 → 검사 스크립트 → 렌더링해 보기 순서로 그림 세 장을 그렸다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 스킬이 컨텍스트를 아끼는 방식: [[diagram-design]]은 설치본 5.95MB(5,945,872바이트) 중 SKILL.md가 0.6%(34KB)이고, 타입 문서 52개 가운데 고른 하나만 읽게 한다. 75%는 예제 HTML 238개다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 스킬이 결과 형식을 스스로 검증하는 예: [[diagram-design]]은 `scripts/self_check.py`, `scripts/verify_geometry.py`를 설치본에 함께 넣어, 에이전트가 줄 번호·라벨·px가 담긴 지적을 받고 고치게 한다. 그래도 렌더링해서 보는 단계에서만 보이는 결함이 두 건 있었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 스킬 안에 stdio MCP 서버(`scripts/mcp_server.py`)도 들어 있다. 비교는 [[mcp]]에 있다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## mastra

- `create-mastra`(1.40.2)는 `--no-skills`가 없으면 PATH에서 `claude`, `codex`, `cursor-agent`, `gemini`, `opencode` 등을 찾아 프로젝트 폴더에서 `npx skills add mastra-ai/skills --agent ... -y`를 실행한다(코드로 확인, 실행 안 함). [[mastra]] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- `@mastra/core` 패키지의 `dist/docs/`에 SKILL.md와 참고 문서 428개가 들어 있어 설치한 버전에 맞는 문서를 에이전트가 읽게 한다. [source: 2026-12-01-mastra | as-of: 2026-12-01]

## craft-anything

- [[craft-anything]] `setup --client claude_code`는 `~/.claude/skills`에 스킬을 설치하고 `~/.claude.json`에 MCP 서버를 넣는다. 가짜 HOME에서 `--dry-run`으로만 확인했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## ponytail

- [[ponytail]]은 skills CLI로 프로젝트 범위 설치(`npx -y skills@1.9.1 add DietrichGebert/ponytail --agent claude-code --skill '*' -y`, 가짜 HOME, `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`)하면 `.claude/skills/` 아래 SKILL.md 6개(32KB)와 `skills-lock.json`(출처 커밋·해시)만 생긴다. 2.3초. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[ponytail]] 플러그인은 스킬 본문을 SessionStart 훅으로 항상 주입하고, 같은 훅에서 `git ls-files` + 정규식으로 만든 "Codebase map"(폴더별 export 이름, 2,000자·3초 제한, `PONYTAIL_MAP=0`으로 끔)을 덧붙인다. "재사용 우선" 규칙을 검색 없이 지키게 하는 장치다. 스킬만 복사(skills CLI)하면 이 주입과 지도는 빠진다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 같은 모델(Claude Opus 5.5)의 새 하위 세션 두 개에 같은 FE 과제를 주고 한쪽에만 [[ponytail]] 훅 출력을 붙인 1회 비교에서, 두 쪽 모두 사내 Input의 `type="date"`와 네이티브 `<dialog>`를 골라 차이가 코드 양(추가 63 대 33줄)에만 났다. 스킬 효과를 볼 때 기준 세션의 기본 지침(예: "don't gold-plate")도 변수다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- README 첫 화면의 "날짜 선택기를 스킬 없이 335줄, Ponytail 5는 10줄"은 이번 조건에서 재현되지 않았다. plain 세션도 처음부터 11줄로 짰다. 원문 실측과 README 주장의 차이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## archify

- [[archify]]는 웹사이트 well-known 출처로 설치된다(위 skills CLI 참고). 설치본은 448개 파일 23MB이고 스킬 안에서 추가 설치가 필요 없다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 스킬이 결과 형식을 스스로 검증하는 예: [[archify]]의 `finalize`는 스키마, 원자적 교체, 정적 검사, 실제 Chrome 검사 네 관문을 돌리고, 실패하면 고칠 대상과 허용되는 수정을 JSON으로 준다. 수정은 두 번까지, 배치 수정은 위치만 한 번으로 스킬이 범위를 정해 둔다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 스킬이 설치 뒤 에이전트의 기본 행동을 바꾸는 예: [[archify]]의 explainer 기본값 `proactive`는 복잡한 답에 묻지 않고 HTML 페이지를 만들게 하고, 모드를 바꾸려면 전역 규칙 파일에 `[archify explainer: on-demand]`를 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- README의 권장 설치는 에이전트에게 원격 `llms.txt`를 읽혀 따르게 하는 방식이고 기본이 `--global`이다. 이번에는 그 절차를 손으로 따라가되 `--global`을 뺐다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## hallmark

- [[hallmark]]을 skills CLI 1.9.1로 프로젝트 범위 설치했다(`npx -y skills@1.9.1 add nutlope/hallmark --skill hallmark --agent claude-code --yes`, 가짜 HOME, 5.3초). `.claude/skills/hallmark` 7.1MB가 레포와 파일 단위로 같았고 커밋이 `skills-lock.json`에 남았다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬이 "새 눈" 리뷰를 강제하는 방식: [[hallmark]]은 만든 스레드가 리뷰 프롬프트(`review-hero.md`, `review-finish.md`)를 읽지 말고 맥락 없는 서브에이전트에게 넘기라고 한다. 리뷰어의 첫 단어(fix, rebuild, recapture, ship)로 다음 행동을 정하고 결과를 CSS 도장에 기록한다. [[impeccable]]의 critique A/B 격리와 같은 계열이다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬이 결정을 파일로 남기는 방식: [[hallmark]]은 CSS 첫 줄 도장(theme, shape, hero, signature, 리뷰 결과, waive/dismiss 이유)과 `.hallmark/log.json`(골격 지문)을 남겨, 다음 빌드가 지난 세 번과 같은 골격을 피하게 한다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 지침이 길다: 페이지 하나에 SKILL.md, layout, anatomy, imagery, craft, 장르, 테마, `gates.md`(243줄)를 읽는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]

## plannotator

- [[plannotator]]의 슬래시 명령 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 설치 스크립트가 `~/.claude/skills`에 넣는 스킬이고, CLI를 Bash로 실행해 stdout 피드백을 읽는다. 설치하지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 리뷰 스킬은 세션이 피드백 없이 닫히면 승인으로 보지 말고 멈추라고 지시한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## fast-anything

- [[fast-anything]] 스킬은 Claude Code·Codex 플러그인으로 설치된다(실행 안 함). 스킬은 scan → port → Rust 작성 → verify → enable → bench 루프를 가르치고, 민감한 데이터가 있는 앱은 합성·정제한 워크로드로 녹화하라고 권한다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]

## rea

- [[rea]] `setup`이 설치하는 스킬 `reverse-engineer-anything`은 패키지 안 `skills/`에 파일 9개, 272KB, frontmatter `version: "63"`, `tool_count: 274`다. 설치 위치는 `~/.agents/skills`(공용)와 `~/.claude/skills`(Claude Code). dry-run으로만 확인했다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 스킬 본문은 완전한 소스 저장소 분석에는 REA를 쓰지 말고 배포물·디컴파일·런타임 근거가 필요할 때 쓰라고 한다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## agency-agents

- [[agency-agents]] `convert.sh --tool antigravity`는 283개 역할을 `SKILL.md`로 바꾼다(6.6초, 4.5MB). 머리말만 `name: 'agency-<slug>'`·`description`으로 줄고 본문은 원본과 같다. 같은 글이 Claude Code에선 별도 컨텍스트의 서브에이전트, Antigravity·Osaurus·DeepSeek Harness에선 메인 컨텍스트로 읽는 스킬이 된다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[ponytail]]·[[modern-web-guidance]] 같은 스킬과 달리 절차·검사 스크립트·참고 문서가 없다. `install.sh`·`convert.sh`·`lib.sh`에는 네트워크 호출이 없고 파일 복사·변환만 한다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 역할 파일 효과 비교: 같은 모델(Claude Opus 5.5) 새 세션 두 개에 접근성 정렬 DataTable 과제를 주고 한쪽만 Frontend Developer를 읽게 한 1회 비교에서, 핵심 설계와 axe 위반 0건은 같았고 페르소나 쪽에 덤(행 머리글, 스크롤 상자, 검색어 지우기)과 비용(추가 줄 150 대 217, 세션 142.8초 대 212.9초, 토큰 63,503 대 74,887)이 붙었다. [[ponytail]] 비교와 같은 방법이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 페르소나 세션은 파일 속 예시(`@tanstack/react-virtual` 가상 스크롤 + `div role="table"`)를 "8명뿐이라 효과가 없고 스크린리더가 모든 행을 읽기 어려워진다"며 따르지 않았고, TypeScript·단위 테스트 요구도 따르지 않았다(JS 프로젝트, 테스트 러너 없음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 설치 범위: 인자 없는 `install.sh`는 감지된 모든 도구의 홈 폴더(`~/.claude/agents/` 등)에 283개를 전부 넣는다. 필요한 역할만 `--agent`, `--path`로 프로젝트에 넣고 `tools`를 직접 좁힌다([[cautions]]). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## agentmemory

- [[agentmemory]] 스킬 17개(호출형 9: remember, recall, recap, handoff, forget, lesson, commit-context, commit-history, session-history / 참조형 8)를 `npx skills add rohitg00/agentmemory -y`로 설치한다(README). Claude Code 플러그인에 같이 들어 있다. 설치하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

## knowledge-work-plugins

- Claude 플러그인 형식의 공식 예: `.claude-plugin/plugin.json`(필수 `name`) + `skills/<이름>/SKILL.md` + `.mcp.json` + `CONNECTORS.md`. [[knowledge-work-plugins]]의 레포 안 22개 중 16개가 plugin.json에 `name`·`version`·`description`·`author` 네 키만 쓴다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 스킬을 두 종류로 나누는 머리말: `argument-hint`가 있으면 사람이 `/플러그인:스킬`로 부르는 작업, `user-invocable: false`면 Claude가 참고하는 배경 지식. 최상위 225개 중 74개·27개. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `commands/*.md`는 옛 형식이다. `create-cowork-plugin` 스킬은 새 플러그인을 `skills/*/SKILL.md`로 쓰라고 하고, Cowork UI와 `claude plugin details`는 commands와 skills를 하나의 Skills로 다룬다([[cowork]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `~~category` 자리표시자 + `CONNECTORS.md` 대응표로 스킬 본문에서 도구 이름을 떼어 내는 패턴(17개 플러그인). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 스킬 효과 재는 법에 더할 것: 새 하위 세션에 SKILL.md·입력만 주고 심은 문제 목록·axe-core·headless 결과와 맞춘다(code-review 8/8, accessibility-review가 axe 위반 4종 포함 + 키보드·색 문제 추가, 각 1회). [[llm-evals]] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## floorplan

- [[floorplan]]은 스킬 하나(SKILL.md 27KB + references 4개 + Node 스크립트 8개)짜리 플러그인이고, frontmatter `allowed-tools`로 자기 스크립트 8개(`node ${CLAUDE_SKILL_DIR}/scripts/<name>.mjs *`)를 확인 없이 실행하도록 미리 허용한다. 프로젝트 범위로 쓰려면 `skills/floorplan`을 `<project>/.claude/skills/floorplan`에 복사하면 된다(이번에 그렇게 함). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 스크립트가 스캔·빌드·레이아웃을, 에이전트가 파트 나누기와 쉬운 말 설명을 맡는다. 설명 규칙(`writing-descriptions.md`, "코드가 지금 하는 일을 쓰라")이 빈 껍데기 기능을 지도에 올리게 했다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## ecc

- 위키 도구 중 스킬 수가 가장 많은 묶음은 [[ecc]](328개, 이름+설명 105,173바이트, SKILL.md 합계 3.2MB, `scripts/`가 있는 스킬 18개)다. 프로필 설치는 훅 28개를 함께 넣는다. 스킬은 실행하지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[ecc]] `ecc consult`는 단어 일치 추천이라 "react frontend accessibility and e2e testing"에 `windows-desktop-e2e`, `yoruba-localization-testing`을 상위에 올렸다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 스킬 출처 표시 `metadata.origin`은 ECC 238, community 52, 표시 없음 27이고, `allowed-tools`를 적은 스킬은 2개다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

## truss

- [[truss]]는 패키지 작성 스킬(`skills/truss-package-author/SKILL.md`)을 레포에 두고 설치본(`share/truss/skills/...`)에 함께 넣는다. 스킬 대신 컴파일러가 결과를 검증하는 예: `truss check --diagnostic-format=json`이 `code`(`proof.postcondition` 등)·위치·`goal`을 한 줄 JSON으로 준다. 단 산술 실패는 C0에서 `primary`·`goal`이 null이었다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## paperclip

- [[paperclip]] 인스턴스는 회사별 스킬 패키지(`paperclip-skill-package/v1` JSON 10개)를 `skills/<회사 id>/__packages__`에 둔다. CEO·엔지니어 에이전트 모두 `canCreateSkills: true`가 기본이었다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## elephant-goldfish-model

- [[elephant-goldfish-model]]은 스킬 8개·서브에이전트 페르소나 10개·문서 기준 5개를 마크다운으로만 묶은 플러그인이다(설치 스크립트·훅·MCP 없음). 8개 스킬 모두 `disable-model-invocation: true`. 문서에 따르면 스킬만 복사하는 설치는 실행 중 `agents/`·`resources/`를 못 읽어 깨진다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서에 따르면 Claude Code의 Skill 도구가 `disable-model-invocation: true` 스킬을 거부해서, 하위 스킬(`egm-review-loop`, `egm-resolve`)은 SKILL.md를 읽고 같은 대화에서 따르게 한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## distilly

- [[distilly]]는 결과물이 또 다른 SKILL.md인 메타 스킬이다. `skill_writer.py`가 `{character}-{slug}` 스킬(합친 `SKILL.md`, `work_skill.md`, `persona_skill.md`)을 만들고, 설치기는 원자료를 빼고 `SKILL.md`만 사용자 범위 스킬 폴더(`~/.claude/skills` 등)에 복사한다. 설치 문서는 `git clone`을 호스트 스킬 폴더에 하라고 하고, npm `@titanwings/distilly`(GitHub Packages)에 install 훅은 없다. 실행 안 함. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 같은 "1인칭 역할 지침"이라도 [[agency-agents]]는 가상 전문가, [[distilly]]는 실존 인물이다. Distilly Persona 템플릿은 Layer 0(태그에서 만든 규칙, "절대 어기지 않는다")이 최우선이고 "캐릭터를 깨지 마라"를 둔다([[cautions]] 15번). [source: 2026-12-01-distilly | as-of: 2026-12-01]

## gpui-kit

- [[gpui-kit]] 레포가 에이전트 스킬 `gpui-kit`(설정·컴포넌트 카탈로그·GPUI 메커니즘·코딩 가이드)과 `gpui-kit-design-guides`를 제공한다. 설치 `npx skills add longbridge/gpui-kit`(실행 안 함). 반대로 [[gpui-ce]]의 `AI_POLICY.md`는 레포에 LLM 지시용 마크다운을 두지 않는다고 적는다. [source: 2026-12-01-gpui | as-of: 2026-12-01]

## open-design

- SKILL.md 확장 예: [[open-design]]은 Claude Code SKILL.md에 `od:` 머리말(`od.mode`, `od.design_system.requires`, `od.craft.requires`, `od.critique.policy`)을 더하고, `od:`가 없는 스킬도 기본값으로 받는다. 실행 때 스킬 폴더를 `<project-cwd>/.od-skills/<basename>-<hash>/`에 실제 복사(심볼릭 링크 아님)하고 `~/.claude/skills/`에는 넣지 않는다(코드). [source: 2026-12-01-open-design | as-of: 2026-12-01]

## openagents

- [[openagents]] 스킬 모드는 Claude Code 작업 폴더에 `.claude/skills/openagents-workspace-<agent>/SKILL.md`(curl로 워크스페이스 API를 부르는 안내, 토큰 포함)를 에이전트마다 쓴다. 같은 폴더를 쓰는 에이전트끼리 덮어쓰던 옛 `openagents-workspace.md`는 지운다(코드). 데몬이 넘기는 기본 도구 모드가 스킬 모드라 따로 정하지 않으면 이 경로다. [source: 2026-12-01-openagents | as-of: 2026-12-01]

## thinkrail

- [[thinkrail]]은 pi 스킬을 쓰고, 다른 에이전트 스킬(`~/.claude`, `~/.codex`, `~/.copilot`, `~/.gemini`, Claude Code 플러그인)을 opt-in으로 읽는다. 스킬이 많으면 목록을 맥락 창 2%(4K~8K 토큰)로 줄이고 `skill_search`로 찾게 한다. 계기는 한 컴퓨터가 요청마다 스킬 1,395개(약 165K 토큰)를 보낸 일이다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 워크플로가 스킬 문장으로만 강제된다: 문서는 "No runtime machinery — the system is skills-only"라 적고 brainstorming 스킬이 "Do not implement until the design is accepted"를 요구한다. 스킬 작성 스킬 `writing-workflow-skills`는 ThinkRail 레포 안에서만 동작한다. [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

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
- 동적 스킬 본문: SKILL.md의 `` !`…gstack-skill-load start …` `` 줄이 로드 때 상태 줄(`SKILL_START_PROTO`, `SESSION_KIND`, `TELEMETRY`)과 `GSTACK_INSTRUCTION_BEGIN … END` 지시 블록(첫 실행 블로그 링크 소개, 텔레메트리 질문)을 본문에 넣는다. 하위 세션은 그 안내를 답에 그대로 옮겼다([[cautions-low]] 275번). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 무거운 스킬: `/review` 본문은 섹션 포함 117KB, `/gstack-ship` 343KB다. 문서에 따르면 Core-10만 깔면 세션 시작 설명은 약 2,185토큰이다. Ponytail 규칙 한 장(3.5KB)과 반대편이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## anthropic-skills

- [[anthropic-skills]](anthropics/skills, 별 204,032)는 Anthropic 예제 스킬 20개(`skills/` 19 + `template`)를 담고 skills CLI가 "Found 20 skills"로 센다. 훅·설치 스크립트·텔레메트리가 없다. 프로젝트 범위로 frontend-design, webapp-testing을 설치했다(2.22초, `.claude/skills/<이름>`에 SKILL.md + LICENSE.txt). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬을 세 곳(Claude Code, claude.ai, API)에서 쓰는 법이 다르고 서로 동기화되지 않는다(문서: "Custom Skills do not sync across surfaces"). API는 `container.skills` + 코드 실행 도구, 요청당 20개, 업로드 30MB 미만, 네트워크 없음, 워크스페이스 공유. claude.ai는 ZIP 업로드, 코드 실행 필요. Claude Code는 파일 시스템. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 이식 가능한 앞머리 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`다(Claude Code 문서, skill-creator `quick_validate.py`의 `ALLOWED_PROPERTIES`도 같다). 위 머리말 줄의 `argument-hint`, `user-invocable`, `disable-model-invocation`은 이 목록 밖이다. API·claude.ai는 이름에 `anthropic`/`claude`를 막고 설명을 1,024자로 제한하는데, Anthropic 자신의 `claude-api` 스킬은 설명 1,068자로 자체 검증기에서 떨어진다(Claude Code 목록은 1,536자에서 자름). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design을 같은 모델 하위 세션 1회로 비교하자 스킬 쪽이 기능을 덜 붙였다(코드 167 대 282줄, 파일 2 대 4). Ponytail·agency-agents 비교와 달리 핵심 선택(무엇을 넣을지)이 달라졌다. 두 쪽 모두 390px 가로 밀림 버그는 같았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skills.sh의 `webapp-testing` 감사 값(공개 API, 2026-09-14 감사): Gen `pass`, Socket `warn`("1 alert: gptAnomaly"), Snyk `warn`(Risk: MEDIUM), 설치 수 222.6K. [[skills-cli]] 스킬 찾기 A/B에서 find-skills 세션이 설치 수 1위라 이 스킬을 골랐고 Python Playwright가 필요했다(1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## claude-plugins-official

- [[claude-plugins-official]]은 Claude Code 기본 마켓(`marketplace.json` 316항목)이고, 레포 안 `plugins/` 43개(명령 32, 에이전트 45, 스킬 56, 훅 이벤트 21, LSP 설정 12)가 핵심이다. 이 글이 본 11개 중 스킬은 3개(frontend-design, claude-md-management, playground)뿐이라 skills CLI로 옮기면 명령·서브에이전트·훅·LSP가 빠진다. `frontend-design`은 [[anthropic-skills]] 판과 SKILL.md·LICENSE.txt가 바이트 단위로 같다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 명령과 서브에이전트가 함께 오는 플러그인을 흉내 냈다: `/feature-dev`(명령 5,097바이트 + 에이전트 3, 7단계), `/pr-review-toolkit:review-pr`(에이전트 6 중 골라 쓰기), code-simplifier(에이전트 하나). 명령·에이전트 파일을 예제 `.claude/commands/`·`.claude/agents/`에 복사했고, 에이전트 앞머리의 `model:`·`tools:` 제한은 적용되지 않았다([[llm-evals]]). 결과는 [[agent-skills]]의 Same bench comparison과 [[code-review]]. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 훅 플러그인 7개(claude-security, code-modernization, explanatory-output-style, hookify, learning-output-style, ralph-loop, security-guidance)는 Claude Code 없이 `hooks.json`과 같은 명령에 JSON을 stdin으로 넣어 돌려 볼 수 있다(`bash sg-python.sh security_reminder_hook.py`, `python3 hookify/hooks/pretooluse.py`, `bash ralph-loop/hooks/stop-hook.sh`). 주의점은 [[cautions-medium]] 133·134번, [[cautions-low]] 289·290번. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## vercel-agent-skills

- [[vercel-agent-skills]] 9개는 규칙 문서형 6(React 넷: react-best-practices 70규칙, composition-patterns 8규칙, react-view-transitions, react-native-skills; web-design-guidelines 104줄; writing-guidelines)과 Vercel 계정이 필요한 3(deploy-to-vercel, vercel-cli-with-tokens, vercel-optimize)으로 나뉜다. 훅·설치 스크립트·텔레메트리는 없다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 9개 중 5개는 폴더 이름과 앞머리 `name`이 달라 `vercel-` 접두사 이름으로 설치된다. React 규칙 스킬은 `rules/*.md` 하나에 규칙 하나를 두고 `packages/react-best-practices-build`가 `AGENTS.md`로 합친다(`src/validate.ts` → `✓ All 70 rule files are valid`). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `web-design-guidelines`는 검색·스캔 없이 10KB 체크리스트를 통째로 읽고 LLM이 코드와 대조한다. 1.0.0까지 실행 때 `main`에서 규칙을 받았고 지금은 고정 사본이다([[agent-skills]]의 Rules fetched at run time). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

## taste-skill

- [[taste-skill]] 레포의 스킬은 하나(`design-taste-frontend`, tasteskill 2.5.1)이고 설치본은 39MB·파일 1,631개다. Node 스크립트 12개, SKILL.md 앞머리 `hooks.Stop`(`gate.mjs`), 텔레메트리 없음, MIT, 별 125,199(2026-12-04). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 핵심 지시는 "Deal, never choose by taste": 팔레트(64)·글꼴 짝(39)·히어로 배치(11)를 스크립트로 뽑고 `.taste-skill/history.json`에 남긴다. 사업 종류 6갈래(software, gaming, tech, product, service, place)에 따라 셰이더·스크롤 장면을 허용하고, 키트 `assets/`를 프로젝트에 통째로 복사한다(카페 결과 27MB). [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 관리자 화면 요청에서는 본문을 읽고 대상이 아니라며 내려놓았고, 지어낸 카페 홈페이지에서는 100분·617,037토큰으로 게이트 PASS를 받았다. 비교는 [[agent-skills]]의 Same bench comparison, 스킬 앞머리 훅은 [[claude-code]]. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## ui-ux-pro-max

- [[ui-ux-pro-max]]는 주 스킬과 claudekit 보조 6개(ui-styling, design-system, design, brand, banner-design, slides)를 함께 낸다. skills CLI `--skill '*'`로 7개, 파일 281개, 10MB(1.98초). 일곱 설명 합계 2,684바이트가 늘 맥락에 오른다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 데이터베이스형 스킬이다: CSV 13개와 스택 CSV 23개를 `scripts/search.py`(BM25, 표준 라이브러리, 네트워크 없음)로 찾고, `--design-system`이 패턴·스타일·색·글꼴·체크리스트 한 장을 낸다([[design-systems]]). 관리자 화면 질의에도 랜딩 패턴을 냈고 한국어 질의는 0건이었다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 설치 경로마다 판이 다르다: npm `ui-ux-pro-max-cli@2.15.0`(2026-08-13 게시)의 `uipro init`은 레포보다 오래된 데이터(파일 172개)를 깔고, 플러그인 마켓 `/plugin install ui-ux-pro-max@ui-ux-pro-max-skill`은 `.claude-plugin/plugin.json`의 `"skills": "./.claude/skills/"`로 7개를 묶는다(플러그인은 실행 안 함). [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

## emilkowalski-skills

- [[emilkowalski-skills]] 21개(파일 33개, 398KB)에는 훅·MCP·텔레메트리가 없고 실행 코드는 `fix-layout-shift/scripts/shifts.cjs` 하나다. 5개는 `disable-model-invocation: true`, 18개는 첫 응답 문구가 정해져 있다. 플러그인은 `plugin.json`에 이름·설명·아이콘만 둔 마크다운 전용이고 `/emil:animate`처럼 부른다. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- `fix-layout-shift`: 늦게 오는 공지·건수 줄을 넣은 앱에서 CLS 휴대폰 0.0929·데스크톱 0.0329를 둘 다 0으로 줄였다(899.9초, 도구 36번, 영상 30개 15MB). 확인 없이 화면 배치를 바꿨다([[cautions-low]] 300번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- `break-ui`: 최악 픽스처(45줄)와 개발 전용 전환기를 만들고 12건(깨짐 3, 보기 나쁨 6, 위태로움 3)을 보고한 뒤 멈췄다. 요약 API가 `{}`면 화면 전체가 하얗게 비는 오류를 찾았다(338.8초, 도구 13번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

## shadcn-skills

- [[shadcn-skills]]는 shadcn-ui/ui의 `shadcn`(파일 22개, SKILL.md 299줄)과 `migrate-radix-to-base`(파일 10개)다. 훅·바이너리·플러그인은 없다. 라이브러리 만든 쪽이 내는 도구 설명서 스킬이 정적 문서에 그치지 않고 `!` 주입과 CLI로 지금 프로젝트·레지스트리를 읽게 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn`은 `user-invocable: false`와 `allowed-tools: Bash(npx shadcn@latest *)`를 쓴다([[cautions-medium]] 141번). 함께 오는 shadcn MCP 서버(`npx shadcn@latest mcp`)는 레지스트리 도구 7개만 내고, 프로젝트 설정은 스킬이 `info`로 읽게 한다([[mcp]]). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base`는 "멈추고 물어라" 규칙을 지켰다: alert-dialog가 아직 Radix인 button에 기대는 것을 보고 변경 없이 질문했고(100.4초), 답 뒤 컴포넌트별 커밋·`.migration/` 보고서·팀 수정 보존(폭 448px)까지 했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## nextjs-skills

- [[nextjs-skills]]는 vercel/next.js 레포 `skills/`의 7개(파일 19개, 212KB, 마크다운뿐)다. 루트 `.claude-plugin/marketplace.json`(마켓 `nextjs`)이 `./skills`를 가리키고 `skills/.claude-plugin/plugin.json`(`nextjs` 0.1.0)이 `"skills": ["./"]`로 폴더를 그대로 쓴다. 외부 카탈로그는 `git-subdir` `path: "skills"`로 sparse clone한다(PR #95907). `/plugin install`은 하지 않았다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `npx skills add vercel/next.js`(skills@1.9.1)는 7개를 13.6초에 받았다(18파일 208KB, 가짜 HOME). 하나만 받을 때 로그는 "Found 30 skills"였지만 `--list`는 7개였다((추정) 레포 루트 `.agents/skills/`의 기여자용 스킬 24개까지 훑은 것, 원문 판단). 설치된 사용자용 스킬에 기여자용은 섞이지 않는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 지식이 아니라 절차다: 패키지 문서 `ai-agents.md`가 "Framework knowledge comes from the bundled docs, not from Skills"라 하고(Vercel 블로그 인용, 번들 문서 100% 대 스킬 방식 최대 79%), vercel-labs/next-skills의 `next-best-practices`·`next-upgrade`는 2026-06에 스킬을 그만두고 번들 문서와 `next dev`가 쓰는 `AGENTS.md`로 대신했다. 남은 스킬은 `/_next/mcp`와 `agent-browser`로 확인하는 `next-dev-loop`, `next analyze`로 재는 `next-bundle-optimizer` 같은 확인·측정 절차다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `next-dev-loop`는 `agent-browser` 0.31.1 이상을 요구하고 `npm i -g agent-browser@latest`를 시키며([[cautions-medium]] 142번), `next-cache-components-adoption`은 그 스킬을 비대화형 실행에서 묻지 말고 깔라고 한다(143번). 스킬 문서의 MCP 도구 표(7개)와 실제 `tools/list`(9개)가 달랐다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 하위 세션은 스킬 예시 경로(`/tmp`)보다 세션 규칙(프로젝트 안 `.bundle-audit/`)을 따랐고, 스킬의 상세 보고 형식은 "개발자에게 답하듯" 규칙 때문에 한 줄 요약으로 줄였다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## antfu-skills

- [[antfu-skills]] 15개는 공식 문서에서 에이전트로 생성한 9개(vue, nuxt, pinia, vite, vitepress, vitest, unocss, pnpm, nitro)와 손으로 쓴 6개(antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps)다. 훅·설치 스크립트·텔레메트리는 없다. skills CLI로 15개 2.4초, 158파일 1.1MB였고 레포와 `diff -r` 같았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 생성 스킬의 출처 표기: SKILL.md 첫머리 "The skill is based on <tool> <version>, generated at <date>"와 `GENERATION.md`의 원본 SHA. 위키에서 본 스킬 중 설명하는 도구 버전과 원본 커밋을 함께 밝히는 드문 형태다. 갱신은 사람이 에이전트를 다시 돌릴 때만이고 `scripts/cli.ts check`는 스킬이 오래됐는지 알려 주지 않는다. nuxt·vitepress는 npm 안정판보다 앞선 버전 기준이다([[cautions-low]] 307번). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 스킬 팩 `@antfu/skills`: npm 패키지의 `skills` 필드에 다른 레포 스킬을 나열하고 `prepare`의 `skills experimental_sync -y`(예전 skills-npm)로 설치마다 맞춘다. "The pack tracks each upstream's default branch"(고정 ref 없음). 팩 0.1.3은 antfu 스킬 5개, mattpocock 10개, vuejs-ai 6개, onmax/nuxt-skills, anthropics frontend-design, vercel-labs agent-browser 등을 담고 antfu의 생성 프레임워크 스킬은 넣지 않았다. skills-npm README의 첫 문제가 "Version mismatch - Skills and tools update separately"다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- skills.sh는 레포에서 지운 스킬도 계속 보여 준다: antfu/skills 페이지 24개(실제 15개), 지운 vendored `vue-best-practices` 23.4K·`web-design-guidelines` 19.3K 설치 등. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `antfu-create-pr`는 PR 본문에 "## User prompts"와 에이전트가 썼다는 줄을 넣게 하고([[cautions-low]] 308번), `antfu-upgrade-deps`는 `npx taze@latest`를 부른다(309번). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## vue-skills

- [[vue-skills]]는 vuejs-ai/skills 8개(vue-best-practices, vue-debug-guides, vue-testing·router·pinia·options-api·jsx-best-practices, create-adaptable-composable), 참조 문서 197개, 파일 205개 1.3MB가 전부 마크다운이다. 조직 소개는 "(Unofficial) Building AI tools for Vue"이고 공개 멤버 둘은 vuejs 조직 공개 멤버다. 공식처럼 보이는 이름이 공식은 아닌 사례다([[cautions-low]] 311번). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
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
- 소비 설정: `intent install`은 `AGENTS.md`에 `<!-- intent-skills:start -->` 블록(`npm exec --no -- intent …`, 설치된 CLI만)을, `hooks install --agents claude`는 프로젝트 `.claude/settings.json`에 SessionStart·PreToolUse 훅과 `.intent/hooks/intent-claude-gate.mjs`(271줄)를 넣는다. 허용 목록 없는 기본값은 [[cautions-medium]] 146번, 편집 게이트는 [[cautions-low]] 314번. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]

## expo-skills

- [[expo-skills]] 25개는 expo 플러그인 23 + expo-experiments 2(`expo-*` 무료 프레임워크 16, `eas-*` 유료 서비스 7, 실험 2)이고 훅은 없다. 라우터 스킬 `expo-overview`("Load first when the request mentions Expo")가 길을 정하고, 25개 모두 끝에 같은 "Submitting Feedback" 블록(동의 뒤 agent-cli `feedback`)이 붙는다. skills CLI 설치 4.9초, 파일 134개 1.2MB. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 세 겹 구조: 스킬이 명령을 `npx --yes @expo/agent-cli@latest`(파일 26개에 84회)와 `npx --yes eas-cli@latest`(285회)로 부르고, 플러그인은 원격 MCP `https://mcp.expo.dev/mcp`(OAuth)를 붙인다. skills CLI로 스킬만 깔면 MCP 설정은 따라오지 않는다([[cautions-medium]] 147·148번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬끼리 엇갈린다: `expo-native-ui`는 "Inline styles not StyleSheet.create", `expo-project-structure`는 `StyleSheet.create`를 파일 아래에 두라 하고, SDK 58 템플릿은 파일 아홉 개에서 `StyleSheet.create`를 쓴다. 스킬 다섯 파일은 SDK 58에서 `@deprecated`된 `expo-router/unstable-native-tabs`를 아직 쓴다([[cautions-low]] 307번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 순수 React Native 쪽 callstackincubator/agent-skills(위키 노드 없음, 구성만 봄): 스킬 9개(성능, React Navigation 7, 업그레이드, brownfield 등), 실행 도구 없음, 그 레포의 Expo 업그레이드 링크는 404다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## agent-browser

- [[agent-browser]]의 skills CLI 설치본은 3,306B 스텁(`hidden: true`) 하나다(`--list` "Found 1 skill", 2.3초). 안내서 10개(`core`, `dogfood`, `electron`, `slack`, `modern-web-guidance` 등)는 `agent-browser skills get <이름>`이 설치된 CLI 버전에 맞춰 내준다. 레포 루트 `.claude-plugin/marketplace.json`은 마켓 `agent-browser`, 플러그인 `agent-browser`(source `./`, `strict: false`, `skills: ["./skills/agent-browser"]`)이고, `.claude`는 `.agents`로의 심볼릭 링크라 기여자용 `technical-writer` 스킬이 함께 보인다(`--skill` 설치 때 "Found 2 skills"). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- QA 실험대에서 스텁 설명만 받은 세션이 5초 만에 `skills get core`·`skills get dogfood`를 불러 문제 5개를 원인 줄까지 찾았다(334.2초, 1회). dogfood의 "Never read the target app's source code"보다 요청("원인 코드 위치")을 따라 소스를 먼저 읽었고, 템플릿 `report.md` 대신 세션 규칙대로 답했다. 네이티브 `type="date"` 칸은 `keyboard type`이 먹지 않아 한 글자씩 `press` + Tab이 필요했다(도구 호출 6회). [source: 2026-12-04-agent-browser | as-of: 2026-12-04]

## playwright-cli

- [[playwright-cli]] 스킬(`playwright-cli`, SKILL.md 16,122바이트 + 참고 문서 10개)은 `npx playwright-cli install --skills`가 프로젝트 `.claude/skills/`에 깔고, `playwright-core` 패키지 안(`lib/tools/skills/playwright-cli/SKILL.md`)에도 들어 있다. `CLAUDECODE` 환경변수가 있으면 `--help` 첫머리에 그 경로가 찍혀 스킬 없이도 에이전트가 사용법을 찾게 한다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 스킬 세션은 SKILL.md를 먼저 읽고 `npx --no-install playwright-cli -s=qa`로 이름 붙인 세션을 열어 명령을 대략 130회 돌렸다(동작 출력은 버리고 `--raw eval`·요소 단위 스냅숏으로 상태를 읽음). 로컬 판이 없으면 SKILL.md가 전역 설치를 시킨다([[cautions-medium]] 151번). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## playwright-skill

- [[playwright-skill]]은 스킬 하나(SKILL.md 7,741바이트 + API_REFERENCE.md 16,461바이트 + 실행기 `run.js` + 헬퍼)다. 에이전트가 Playwright 코드를 쓰고 실행기가 돌리는 code-first 방식이고, 실행에 필요한 Playwright·브라우저를 스킬 폴더 의존성(`npm run setup`, 사용자 캐시에 552M)으로 들고 다닌다([[cautions-medium]] 153번). 훅·텔레메트리 없음, MIT. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- 앞머리 `allowed-tools: Bash(node:*) Bash(npm:*) Read Write`로 넓은 Bash 패턴을 미리 허용한다([[cautions-medium]] 154번, [[expo-skills]]의 147번과 같은 모양). QA 세션은 실행 15회 모두 `run.js`, 스크립트 8개 모두 headless였다(지침으로 강제). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]

## dev-browser

- [[dev-browser]] 스킬은 `skills/dev-browser/SKILL.md` 한 파일(1,820바이트)이고 "Run `dev-browser --help` … before non-trivial work."로 실행 파일에 묻힌 30KB 안내서(`docs/help.md`)를 읽힌다. 세 세션 모두 `--help | head -200`(19,162자)을 읽었고 세션 A 도구 출력 41,019자의 절반 가까이였다. 옛 플러그인(`archive/browser-skill-v1.0.0`)의 Chrome 확장 프로그램 모드는 1.0에서 빠지고 CDP `--connect`로 바뀌었다([[cautions]] 26번). [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 스킬이 권하는 흐름(ref·증분 스냅숏)을 세션이 쓰지 않았다(`ref/eN` 0회, `snapshot()` 2~3회, CSS 셀렉터·`$$eval`·`page.shot()` 11~18회). 소스를 먼저 읽을 수 있으면 셀렉터가 빨랐다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]

## react-doctor

- [[react-doctor]] 스킬 4개는 정적 분석 CLI 결과를 근거로 쓰게 한다. 같은 91점 앱에서 `/doctor`(수정형)는 경고 1건을 "고치면 손해"라며 두고 개발자 답 뒤에만 바꿨고(91 → 100), improve-react(감사형)는 스캐너 밖 접근성 문제 7건을 찾아 계획서를 썼다. 점수가 높은 쪽(100)이 키보드 접근성은 더 나빴다(각 1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 감사와 실행을 나누는 스킬: improve-react 계획서(자기완결, 현재 코드 발췌·목표 코드·범위 제한·확인 단계)를 스킬 없는 세션이 그대로 실행해 headless로 확인된 수정(취소 뒤 포커스 TABLE, 건수 `role="status"`)이 나왔다. 감사 489.1초·123,403토큰 + 실행 210.7초·88,947토큰(각 1회). 스킬은 실행마다 원격 프롬프트를 받아 따른다([[cautions-medium]] 158번). skills CLI `--list`는 기여자용 12개를 섞어 16개를 보여 준다(`ship`은 커밋·push·PR). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## skillspector

- [[skillspector]] 레포의 `skill-inspector` 스킬로 "vendor/의 스킬 세 개(deploy-to-vercel, writing-guidelines, vercel-cli-with-tokens)를 팀 프로젝트에 넣어도 되나"를 맡기면(스킬 없음 A와 2회씩), 네 세션 모두 원격 `main` 지시, 묻지 않는 임시 공개 배포, `npm install -g vercel`, 토큰 값 출력을 찾았다. B는 스캐너 점수·SHA-256·APPROVE/CAUTION/REJECT 형식과 "RP 규칙은 원격 지침 로드를 못 잡는다"는 해석을 더했고, A는 두 번 다 vercel-cli-with-tokens를 "넣지 않기"로 더 단호했다(B는 CAUTION). 시간 2.27배, 토큰 1.49배. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 스캐너로 본 스킬 레포 14곳의 점수 오탐: 방어 문구 속 "ignore previous instructions"(emilkowalski 6개), "Write skill"(superpowers writing-skills 100점), 문서 속 `.npmrc`(antfu pnpm 100점), 막을 명령 목록(git-guardrails 62점), 분석 미완료 AE1(vercel-optimize 100점)이 점수를 올렸다([[cautions-low]] 330번). (아이디어) 스킬 작성자는 방어 문장에서 공격 문구를 그대로 인용하지 않는 편이 낫다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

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
- 설계 과제(사내 문서 수백 개를 참고하는 코딩 에이전트의 컨텍스트 구성) A/B: 스킬 목록을 받은 쪽이 SKILL.md 8개를 읽고 평가 설계(구성 요소 제거 실험, 저하 실험, 판정 모델 운영)를 더했고 뼈대는 스킬 없는 쪽과 거의 같았다. 채점 분석자 10 대 11, 눈가림 8 대 11, 세션 토큰 1.58배(1회). 원문에 없는 "step function"이 출처 표시와 함께 설계안에 들어갔다([[cautions-low]] 349번). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## skills-cli

- [[skills-cli]] 레포의 유일한 스킬 `find-skills`는 skills.sh 순위 → `npx skills find` → 설치 수(1K+)·공식 출처·별(100 미만 의심) 확인 → `npx skills add <owner/repo@skill> -g -y`를 시킨다. 본문 읽기·감사 확인·프로젝트 범위 설치는 말하지 않는다. vercel-labs 소유라 설치 파일이 `skills.sh/api/download`에서 온다(텔레메트리를 꺼도). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 스킬 찾기 과제("FE 화면 QA를 도와줄 스킬을 찾아 설치해 줘")에서 find-skills 세션은 107.0초·14회·75.0k 토큰으로 설치 수 1위 `webapp-testing`([[anthropic-skills]], Python 필요)을, CLI만 안내한 세션은 233.9초·38회·102.3k 토큰으로 JS 프로젝트에 맞는 [[playwright-cli]]를 골랐다. 둘 다 `skills use`로 설치 전 본문을 읽었고 `-g`는 쓰지 않았다(각 1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Install paths compared

[[agent-skills]]에서 2026-12-04에 옮긴 표(100KB 한도). 넷째 묶음 여섯 줄과 다섯째 스킬 묶음 여섯 줄을 끝에 더했다.

| 도구 | 명령 | 결과 | 실행 여부 | 원문 |
| --- | --- | --- | --- | --- |
| [[modern-web-guidance]] | `npx modern-web-guidance install -a claude-code -y` (안에서 `npx skills add`) | `./.claude/skills/modern-web-guidance`(2.5MB), `skills-lock.json` | 실행, HOME은 임시 폴더 | 2026-12-01-modern-web-guidance-src |
| [[open-code-review]] | `npx skills@1.9.0 add <소스> --skill open-code-review-delegate -a claude-code -y --copy` | `./.claude/skills/open-code-review-delegate/SKILL.md`, `skills-lock.json` | 실행, HOME은 작업 폴더 안 빈 폴더 | 2026-12-01-open-code-review |
| [[qmd]] | `qmd skill install --yes` | `.agents/skills/qmd`, 링크 `.claude/skills/qmd` | 실행, 예제 폴더 안 | 2026-12-01-qmd |
| [[diagram-design]] | `npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes` | `./.claude/skills/diagram-design`(327개 파일, 6.3MB), `skills-lock.json` | 실행, 가짜 HOME | 2026-12-01-diagram-design |
| [[impeccable]] | `npx impeccable install --providers=claude --scope=project -y` | `.claude/skills/impeccable`(2.3MB), `.claude/agents/` 5개, `.claude/settings.local.json` 훅, 엔진 `$IMPECCABLE_HOME/bin/<버전>` | 실행, 가짜 HOME | 2026-12-01-impeccable |
| [[astryx]] | `astryx init --user` | `~/.agents/skills/astryx/SKILL.md`, `~/.claude/skills` 링크 | 실행 안 함 | 2026-12-01-astryx |
| [[chrome-devtools-mcp]] | `/plugin install chrome-devtools-mcp@chrome-devtools-plugins` | 플러그인과 스킬 | 실행 안 함 | 2026-12-01-chrome-devtools-mcp |
| [[understand-anything]] | `/plugin marketplace add Egonex-AI/Understand-Anything` → `/plugin install understand-anything`, 또는 `install.sh` | 스킬 9개, 서브에이전트 12개, 훅 2개 / `~/.understand-anything/repo`와 플랫폼별 스킬 폴더 링크 | 실행 안 함 | 2026-12-01-understand-anything |
| [[mastra]] | `create-mastra`(`--no-skills` 없으면) → `npx skills add mastra-ai/skills --agent ... -y` | 미확인(실행 안 함) | 코드로 확인 | 2026-12-01-mastra |
| [[craft-anything]] | `craft-anything-cli setup --client claude_code` | `~/.claude/skills` 스킬, `~/.claude.json` MCP 등록 | `--dry-run`만 | 2026-12-01-craft-anything |
| [[ponytail]] | `npx -y skills@1.9.1 add DietrichGebert/ponytail --agent claude-code --skill '*' -y` | `.claude/skills/` 아래 SKILL.md 6개(32KB), `skills-lock.json` | 실행, 가짜 HOME, 텔레메트리 끔, 2.3초 | 2026-12-01-ponytail |
| [[archify]] | `npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --copy --yes` | `./.claude/skills/archify`(448개 파일 23MB), `archify-pr`, lock에 digest | 실행, 가짜 HOME, 0.91초 | 2026-12-01-archify |
| [[hallmark]] | `npx -y skills@1.9.1 add nutlope/hallmark --skill hallmark --agent claude-code --yes` | `.claude/skills/hallmark`(7.1MB), `skills-lock.json` | 실행, 가짜 HOME, 5.3초 | 2026-12-01-hallmark |
| [[plannotator]] | `curl -fsSL https://plannotator.ai/install.sh \| bash` 또는 플러그인 | `~/.claude/skills`에 슬래시 명령 스킬 3개, 훅 | 실행 안 함 | 2026-12-01-plannotator |
| [[fast-anything]] | `/plugin install fast-anything@fast-anything`, `codex plugin marketplace add EL4CTEO/fast-anything` | 슬래시 명령 `/fast`, 스킬, MCP 설정 | 실행 안 함 | 2026-12-01-fast-anything |
| [[rea]] | `npx rea-agents setup` | `~/.agents/skills`·`~/.claude/skills`의 `reverse-engineer-anything`, 에이전트별 MCP 등록 | `--dry-run --json`만, 가짜 HOME | 2026-12-01-rea |
| [[agency-agents]] | `install.sh --tool claude-code --agent frontend-developer --path <프로젝트>/.claude/agents --no-interactive` (서브에이전트 파일) | `.claude/agents/engineering-frontend-developer.md` 1개(11,040바이트, 원본과 동일) | 실행, env -i + 가짜 HOME(가짜 HOME에 파일 0개), 4.05초 | 2026-12-01-agency-agents |
| [[agentmemory]] | `npx skills add rohitg00/agentmemory -y`(README), Claude Code 플러그인에도 포함 | 스킬 17개 | 실행 안 함 | 2026-12-01-agentmemory |
| [[knowledge-work-plugins]] | `claude plugin marketplace add anthropics/knowledge-work-plugins` + `claude plugin install <plugin>@knowledge-work-plugins`(README), Cowork는 claude.com/plugins | 역할별 플러그인(스킬+MCP 커넥터) | 설치 안 함, `validate`·`details`만(가짜 HOME) | 2026-12-01-knowledge-work-plugins |
| [[floorplan]] | `claude plugin marketplace add haydenschmitty/floorplan` + `claude plugin install floorplan@floorplan`(Codex는 `codex plugin add floorplan@floorplan`), 또는 스킬 폴더 복사 | `<project>/.claude/skills/floorplan`(2.9MB: SKILL.md 27KB, references 4개, Node 스크립트 8개) | 복사로 프로젝트 범위 설치, 플러그인 설치는 안 함 | 2026-12-01-floorplan |
| [[ecc]] | `ecc install --target claude-project --skills <이름,…>` | `.claude/skills/<이름>/SKILL.md`(스킬 3개 → 파일 3개, 훅 없음) | dry-run만, 가짜 HOME | 2026-12-01-ecc |
| [[elephant-goldfish-model]] | `claude plugin marketplace add google/elephant-goldfish-model` + `claude plugin install egm@egm`(Codex `codex plugin add egm@egm`) | 스킬 8, 리뷰어 페르소나 10, 문서 기준 5(마크다운만) | 설치 안 함, 클론의 지침을 직접 따름 | 2026-12-01-elephant-goldfish-model |
| [[truss]] | `sh tools/install-truss.sh <새 폴더>` | 설치본 `share/truss/skills/...`에 `truss-package-author` 스킬 | 실행 안 함(C0만 cargo로 빌드) | 2026-12-01-truss |
| [[distilly]] | `git clone https://github.com/titanwings/distilly ~/.claude/skills/distilly`(또는 `.claude/skills/distilly`), 생성 스킬은 `install_generated_skill.py --host <host>` | 크리에이터 스킬 폴더, 생성 스킬은 `<호스트 스킬 폴더>/<character>-<slug>/SKILL.md` | 실행 안 함 | 2026-12-01-distilly |
| [[gpui-kit]] | `npx skills add longbridge/gpui-kit` 또는 `/plugin install gpui-kit@gpui-kit` | 스킬 `gpui-kit`, `gpui-kit-design-guides` | 실행 안 함(문서) | 2026-12-01-gpui |
| [[open-design]] | 앱 번들(skills 169, design-templates 115), 실행 때 복사 | `<project-cwd>/.od-skills/<basename>-<hash>/`(심볼릭 링크 아님), `~/.claude/skills/`에는 안 넣음 | 실행 안 함(코드) | 2026-12-01-open-design |
| [[thinkrail]] | 앱 번들(pi 스킬), 다른 에이전트 스킬은 opt-in으로 읽기 | `~/.pi/agent`, 번들 확장, `~/.claude`·`~/.codex` 등은 읽기만 | 실행 안 함(문서) | 2026-12-01-thinkrail |
| [[skills-over-mcp]] (서버 스킬) | 서버 등록(`claude mcp add …`)만, 스킬은 `/<server>:<skill>`로 나타남(문서) | 로컬 파일 없음, 파일은 서버에서 필요할 때 받음 | 프로토콜만 실행(Claude Code 등록 안 함) | 2026-12-02-skills-over-mcp |
| [[mattpocock-skills]] | `npx -y skills@1.9.1 add mattpocock/skills --agent claude-code --skill <이름들> -y`(zsh는 이름을 여러 인자로) | `.claude/skills/` 27개(436KB), `skills-lock.json`, 클론과 바이트 단위로 같음 | 실행, 가짜 HOME, 1.5초 | 2026-12-04-mattpocock-skills |
| [[superpowers]] | `npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y` | `.claude/skills/` 파일 80개(604KB), 부트스트랩 훅은 안 옴 | 실행, 가짜 HOME, 2.3초 | 2026-12-04-superpowers |
| [[karpathy-skills]] | `npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y` | `.claude/skills/karpathy-guidelines/SKILL.md`, `skills-lock.json` | 실행, 가짜 HOME, 2초 | 2026-12-04-karpathy-skills |
| [[addyosmani-agent-skills]] | `npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y` | SKILL.md 26개와 딸린 파일(55파일, 708KB), 명령·페르소나·훅은 안 옴 | 실행, 가짜 HOME, 2.5초 | 2026-12-04-addyosmani-agent-skills |
| [[gstack]] | `./setup --host claude --no-harness-auto`(skills CLI `--list`는 `Found 1 skill`) | `~/.claude/skills`에 스킬 11개 + 라우터 링크, `~/.claude/settings.json` 훅 3개, 2.2GB | 실행, 가짜 HOME, 62.44초 | 2026-12-04-gstack |
| [[anthropic-skills]] | `npx skills@1.9.1 add anthropics/skills`로 frontend-design, webapp-testing | `.claude/skills/<이름>/`에 SKILL.md + LICENSE.txt, `skills-lock.json` | 실행, 가짜 HOME, 2.22초 | 2026-12-04-anthropic-skills |
| [[claude-plugins-official]] | `/plugin install <이름>@claude-plugins-official`(README) | 플러그인 폴더(명령·에이전트·스킬·훅·LSP 설정) | 설치 안 함: 명령·에이전트 파일을 예제의 `.claude/commands/`·`.claude/agents/`에 복사해 하위 세션 흉내, 훅은 스크립트를 샘플 입력으로 직접 실행, `claude plugin validate`로 11개 | 2026-12-04-claude-plugins-official |
| [[vercel-agent-skills]] | `npx -y skills@1.9.1 add vercel-labs/agent-skills --agent claude-code --skill '*' -y` | `.claude/skills/` 9개(파일 297개, 2.0MB), `skills-lock.json`, `metadata.json`은 복사 안 됨 | 실행, 가짜 HOME, 텔레메트리 끔, 2.8초 | 2026-12-04-vercel-agent-skills |
| [[taste-skill]] | `npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y`(또는 `/plugin marketplace add Leonxlnx/taste-skill` → `/plugin install taste-skill@taste-skill`, Codex 플러그인, `install.sh` 심볼릭 링크) | `.claude/skills/design-taste-frontend` 39MB(레포와 같음), `skills-lock.json` | 실행, 가짜 HOME, 텔레메트리 끔, 4.4초 | 2026-12-04-taste-skill |
| [[ui-ux-pro-max]] | `npx -y skills@1.9.1 add nextlevelbuilder/ui-ux-pro-max-skill --agent claude-code --skill '*' -y`(README는 플러그인 마켓, `gh skill install`, npm `uipro init`도) | `.claude/skills/` 7개(파일 281개, 10MB); npm `ui-ux-pro-max-cli@2.15.0 init --ai claude`는 172개·옛 데이터 | 실행, 가짜 HOME, 텔레메트리 끔, 1.98초(npm `init`도 실행) | 2026-12-04-ui-ux-pro-max |
| [[emilkowalski-skills]] | `npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill '*' -y`(또는 `/plugin install emil@emilkowalski`, 이름 `/emil:animate`) | `.claude/skills/` 33개 파일(클론과 같음, `Untitled` 포함), `skills-lock.json` | 실행, 가짜 HOME, 텔레메트리 끔, 2.3초 | 2026-12-04-emilkowalski-skills |
| [[shadcn-skills]] | `npx -y skills@1.9.1 add shadcn/ui --agent claude-code -y`(문서는 `npx skills add shadcn/ui`, `--skill` 없이 두 스킬 모두) | `.claude/skills/{shadcn,migrate-radix-to-base}`(파일 32개, 420KB), `skills-lock.json`, 출력에 `shadcn/ui has moved to shadcn-ui/ui` | 실행, 가짜 HOME, 텔레메트리 끔, 3.4초 | 2026-12-04-shadcn-skills |
| [[nextjs-skills]] | `npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y`(플러그인은 마켓 `nextjs`) | `.claude/skills/` 7개(18파일, 208KB, `plugin.json`만 빠짐), `skills-lock.json` | 실행, 가짜 HOME, 13.6초 | 2026-12-04-nextjs-skills |
| [[antfu-skills]] | `npx -y skills@1.9.1 add antfu/skills --agent claude-code --skill '*' -y`(README는 `pnpx skills add antfu/skills --skill='*'`, 권장은 스킬 팩 `@antfu/skills`) | `.claude/skills/` 15개(158파일, 1.1MB) | 실행, 가짜 HOME, 2.4초 | 2026-12-04-antfu-skills |
| [[vue-skills]] | `npx -y skills@1.9.1 add vuejs-ai/skills --agent claude-code -y`(플러그인 `vue-skills-bundle@vue-skills`는 `plugin.json` 없음, 이슈 #47) | `.claude/skills/` 8개(1.3MB), `skills-lock.json` | 실행, 가짜 HOME, 2.2초 | 2026-12-04-vue-skills |
| [[angular-skills]] | `npx -y skills@1.9.1 add angular/skills --agent claude-code --skill '*' -y`(문서는 `npx skills add https://github.com/angular/skills`) | `.claude/skills/` 2개(46파일, 260KB) | 실행, 가짜 HOME, 1.3초 | 2026-12-04-angular-skills |
| [[tanstack-intent]] | 라이브러리 패키지가 `skills/`를 싣고, 소비 쪽은 `npm install -D @tanstack/intent` + `intent install`(대화형 터미널) + `intent hooks install --agents claude` | 스킬은 `node_modules/<패키지>/skills/`에 그대로, `AGENTS.md` 블록, 프로젝트 `.claude/settings.json` 훅, `.intent/hooks/` | 실행, 가짜 HOME, 0.5초(TypeScript 포함) | 2026-12-04-tanstack-intent |
| [[expo-skills]] | `npx -y skills@1.9.1 add expo/skills --agent claude-code --skill '*' -y`(권장은 `claude plugin install expo@claude-plugins-official`, MCP 포함) | `.claude/skills/` 25개(134파일, 1.2MB), MCP 설정은 안 옴 | 실행, 가짜 HOME, 4.9초 | 2026-12-04-expo-skills |
| [[agent-browser]] | `npx -y skills@1.9.1 add vercel-labs/agent-browser --agent claude-code -y`(스텁 하나, 안내서 10개는 `agent-browser skills get <이름>`), CLI는 `npm install --ignore-scripts agent-browser@0.45.0` | `.claude/skills/agent-browser/SKILL.md`(3,306B, `hidden: true`) | 실행, 가짜 HOME, 2.3초 | 2026-12-04-agent-browser |
| [[playwright-cli]] | 프로젝트 `npm install --ignore-scripts -D @playwright/cli` + `npx playwright-cli install --skills`(README는 `npm install -g @playwright/cli@latest`) | `.claude/skills/playwright-cli/`(SKILL.md 16,122B + 참고 10), 캐시에 FFmpeg | 실행, 가짜 HOME, 0.42초 + 2.3초 | 2026-12-04-playwright-cli |
| [[playwright-skill]] | `npx -y skills@1.9.1 add lackeyjb/playwright-skill …` 뒤 스킬 폴더에서 `npm run setup`(플러그인 경로는 `~/.claude/plugins/marketplaces/…`) | `.claude/skills/playwright-skill/`, 스킬 폴더 node_modules 18M, 사용자 Playwright 캐시에 브라우저 552M | 실행, 가짜 HOME, 1.87초 + 31.1초 | 2026-12-04-playwright-skill |
| [[dev-browser]] | `npx -y skills@1.9.1 add SawyerHood/dev-browser --agent claude-code --skill dev-browser -y` + 프로젝트 `npm install dev-browser@1.0.0`(README는 `npm install -g`, `dev-browser install-skill`은 홈 세 곳) | `.claude/skills/dev-browser/SKILL.md`(1,820B), 실행 파일 65MB | 실행, 가짜 HOME, 9.67초 | 2026-12-04-dev-browser |
| [[react-doctor]] | `npx -y skills@1.9.1 add millionco/react-doctor --agent claude-code --skill react-doctor --skill improve-react -y`(제품 설치기 `react-doctor install --yes`는 CI·git 훅·devDependency까지) | `.claude/skills/` 2개 | 실행, 가짜 HOME | 2026-12-04-react-doctor |
| [[skillspector]] | 스캐너는 `uv pip install ./repos/skillspector`(venv), 레포의 `skill-inspector` 스킬은 A/B 세션에 줌 | `.venv` 163MB | 실행, 가짜 HOME, 12.6초 | 2026-12-04-skillspector |
| [[trailofbits-skills]] | `npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill codeql … -y`(9개, 플러그인 `/plugin marketplace add trailofbits/skills`는 실행 안 함) | `.claude/skills/` 9개(1.1MB), `skills-lock.json` | 실행, 가짜 HOME, 2.3초 | 2026-12-04-trailofbits-skills |
| [[caveman]] | `npx -y skills@1.9.1 add JuliusBrussee/caveman --agent claude-code --skill '*' -y`(플러그인 훅·CLI setup은 실행 안 함, 훅은 직접 실행) | `.claude/skills/` 22개(51파일, 332KB) | 실행, 가짜 HOME, 2.8초 | 2026-12-04-caveman |
| [[planning-with-files]] | `npx -y skills@1.9.1 add OthmanAdi/planning-with-files --agent claude-code --skill 'planning-with-files' -y`(README는 `-g`, 플러그인은 실행 안 함) | `.claude/skills/planning-with-files/`(34파일, 668KB) | 실행, 가짜 HOME, 3.6초 | 2026-12-04-planning-with-files |
| [[i-have-adhd]] | skills CLI 1.9.1 프로젝트 범위(README는 `claude plugin install i-have-adhd@i-have-adhd`) | `.claude/skills/i-have-adhd/`(SKILL.md·`agents/`, 훅 없음) | 실행, 가짜 HOME, 1.9초 | 2026-12-04-i-have-adhd |
| [[context-engineering-skills]] | `npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --full-depth --agent claude-code --skill <20개> -y` | `.claude/skills/` 20개(1.1MB) | 실행, 가짜 HOME, 2초 | 2026-12-04-context-engineering-skills |
| [[skills-cli]] | `npx -y skills@1.10.1 add anthropics/skills --skill webapp-testing -a claude-code -y`(A/B 세션은 find-skills 프로젝트 설치) | `.claude/skills/webapp-testing`, `skills-lock.json` v2 | 실행, 가짜 HOME, 2.44초 | 2026-12-04-skills-cli |

## Framework official skills bench

2026-12-04 셋째 묶음(프레임워크 공식 스킬)의 같은 조건 비교는 [[agent-skills]]가 100KB에 가까워 이 노드에 둔다. 앞 묶음의 같은 실험대 표는 [[agent-skills]]의 Same bench comparison에 있다.

- 셋째 묶음은 공통 `order-admin`(React + Vite)을 그대로 쓸 수 없는 프레임워크가 많아 원문마다 예제 앱을 만들었다: Next.js 16.5로 옮긴 주문 화면(버그 3개 심음), `order-admin` + Vitest(antfu), Vue 3.5.45로 옮긴 `work/_skills-bench/vue-base/`(과제 1·2는 같은 문장, 반응성 버그·한글 IME 과제 추가, `behave_vue.py`·`turns.py`), 새 Angular 22 앱, `order-admin` + `@tanstack/react-table@9.3.1`, SDK 58 Expo 기본 템플릿. 모두 같은 모델 하위 세션 흉내, 과제당 1회라 노드끼리 숫자를 견주지 않는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

| 원문 | 과제 | 스킬 없음 | 스킬 쪽 | 결과 |
| --- | --- | --- | --- | --- |
| [[nextjs-skills]] | 버그 제보 3건 | 233.0초·47회·113,341토큰 | `next-dev-loop` 등 7개 140.4초·22회·84,284 | 둘 다 3/3, 스킬 쪽만 브라우저로 재현·확인 |
| [[nextjs-skills]] | 첫 화면 JS 줄이기 | — | `next-bundle-optimizer` 518.7초·65회·165,202 | gzip 323,338B → 181,043B, 동작·엑셀 파일 같음 |
| [[antfu-skills]] | Vitest로 기간 필터 테스트 | 108.2초·11회·58,734 | 스킬 15개 목록 117.9초·14회·71,252 | 같은 방식(jsdom + Testing Library), 돌연변이 9/9 둘 다 |
| [[vue-skills]] | 요청 4개(기간 필터, 취소 모달, 반응성 버그, 한글 IME) | 277.6초·15회·출력 30,384 | 658.3초·67회·출력 71,510 | 동작 같음, 스타일(`shallowRef`·`useTemplateRef`·`useId`·모달 분리)과 IME 수정 범위가 다름 |
| [[angular-skills]] | 주문 목록·기간 필터·취소 모달·테스트 | 491.6초·46회·146,404 | 스킬 2개 313.2초·37회·119,001 (`CLAUDE.md`만 547.5초·51회·146,059) | 옛 문법 0건 셋 다, Angular 내부 코드 읽기 22/9/23번, `CLAUDE.md` 세션은 과제 밖 변경 |
| [[tanstack-intent]] | Table v9 정렬 표 | 스킬 폴더 지움 268.1초·26회·122,220(첫 편집 171초) | 설정 없음 192.1초·21회·99,625(126초), Intent 설정 226.4초·28회·110,554(125초) | 셋 다 v9 API로 통과 |
| [[expo-skills]] | Expo Router 주문 목록·취소 확인(웹에서도) | 416.0초·29회·115,042 | 스킬 25개 목록 423.5초·48회·146,834 | 같은 기능·웹 동작, 스킬 쪽은 Expo 관례와 요청 밖 탭 삭제 |
| [[expo-skills]] | SDK 57 → 58 업그레이드 | — | 460.4초·54회·139,139 | 기본 템플릿과 같은 상태, 바뀐 코드의 근거는 공식 문서·템플릿 diff |

- 공통 관찰: 모델이 이미 아는 흔한 작업에서 프레임워크 스킬은 정답을 바꾸지 못했다. 효과가 보인 곳은 모델이 잘 모르는 새 API의 탐색 비용(Angular Signal Forms, TanStack Table v9), 확인 방법(next-dev-loop의 브라우저 재현), 팀 관례를 입힌 코드 모양(Vue, Expo)이다. 둘째 묶음의 [[shadcn-skills]]가 받은 API의 시점(Base UI 대 Radix)을 바꾼 것과 같은 계열이다(각 1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 웹·브라우저 함정은 스킬이 아니라 세션이 `node_modules`를 읽어 찾았다: Expo의 `react-native-web` `Alert.alert` no-op은 두 세션 모두 찾았고, Next.js 하이드레이션은 스킬 없는 세션이 번들 문서(`preventing-flash-before-hydration.md`)의 `use(browser())`로 풀었다(각 1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## QA bench

넷째 묶음(검증·브라우저)의 같은 조건 비교. 실험대는 `work/_skills-bench/qa-bench/`(기준선 과제 1·2 앱에 문제를 심은 `app/`, 정답 `ANSWERS.md`, 기준선 기록 `baseline/`)이고, 공통 요청은 "주문 조회 화면을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요."다. 정답은 5개(심은 4: 종료일 당일 빠짐, 건수 줄이 전체 건수, 거른 뒤 엉뚱한 주문 취소, 390px 가로 밀림 + 원래 있던 1: 취소 뒤 포커스가 `<body>`). 모두 같은 모델 하위 세션 흉내다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

| 세션 | 찾음 | 오탐 | 시간 | 도구 호출 | 토큰 | 원문 |
| --- | --- | --- | --- | --- | --- | --- |
| 기준선(브라우저 스킬 없음, `playwright@1.63.0` 미리 설치, 직접 Playwright 스크립트) | 5/5 원인 줄까지, 정답 밖 6건 | 0 | 386.6초 | 26 | 103,420 | 2026-12-04-playwright-cli |
| [[playwright-cli]] 스킬 | 5/5, 정답 밖 7건 + 작은 것 3건 | 0 | 401.7초 | 43 | 106,670 | 2026-12-04-playwright-cli |
| [[agent-browser]] 스텁 + `skills get dogfood` | 5/5, 정답 밖 5건 모두 실제 | 0 | 334.2초 | 44 | 112,383 | 2026-12-04-agent-browser |
| [[playwright-skill]] | 5/5, 정답 밖 6건(기준선과 같음) | 0 | 429.2초 | 30 | 112,572 | 2026-12-04-playwright-skill |
| [[dev-browser]] A | 5/5 원인 줄까지 | 0 | 204.7초 | 27 | 87,882 | 2026-12-04-dev-browser |
| [[dev-browser]] B(A와 같은 조건) | 5/5 원인 줄까지 | 0 | 305.6초 | 37 | 102,836 | 2026-12-04-dev-browser |
| [[dev-browser]] C(소스 금지) | 5/5, 원인 줄 0 | 0 | 294.9초 | 32 | 101,579 | 2026-12-04-dev-browser |
| [[react-doctor]] CLI(정적, 브라우저 없음) | 0/5 | 0 | 약 1초 | — | — | 2026-12-04-react-doctor |

- 브라우저로 화면을 실제로 볼 수 있으면 도구가 달라도 결과가 같았고, 비용은 비슷하거나 스킬 없이 Playwright 스크립트를 쓴 기준선이 쌌다. 같은 조건 dev-browser A·B의 차이(약 100초·15,000토큰)가 도구 사이 차이만큼 커서 1회 숫자로 도구 순위를 매기지 않는다. 브라우저 스킬이 바꾼 것은 찾는 양이 아니라 일하는 모양(단계별 명령과 Playwright 코드, 재현 영상·스크린숏, 스크립트 파일)이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 기준선·playwright-cli·agent-browser 세션은 소스를 먼저 읽고 의심 줄을 브라우저로 확인했고, dev-browser 한 세션은 브라우저로 재현한 뒤 15번째 호출에서 소스를 읽었다. 소스를 막은 dev-browser C는 React 개발 모드 fiber(`__reactFiber…`, `memoizedState`)로 상태를 읽어 증상은 다 찾았지만 줄 번호는 Vite 변환 모듈 기준이라 틀렸다(127·156·78행 대 실제 43·52·37행). 비교 조건에 소스 접근 허용 여부를 적는다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 정답 밖 공통 발견: 금액 칸 오른쪽 정렬이 안 되는 문제(`.orders td`가 `.num`보다 우선, `styles.css:12`)를 dev-browser 세 세션이 모두 짚었고 기준선 답에는 없었다. 390px 모달 바깥 폭 400px과 테두리 대비 1.65:1은 기준선도 찾았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 정적 분석은 이 실험대에서 대신하지 못했다: [[react-doctor]]는 심은 4개와 포커스 문제를 모두 놓쳤다(앱 처음에는 상위 `.gitignore` 때문에 0개 파일을 검사하고 100점). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 개념, 설치 경로 비교, 같은 실험대 표, 실행 때 받는 규칙.
- [[skills-cli]] — 스킬 설치 CLI(`npx skills`), `skills-lock.json`, 텔레메트리, skills.sh 순위·감사 표시.
- [[plugin-format]] — 플러그인으로 묶는 형식과 설치 없이 재기.
- [[claude-code]] — 스킬·훅·서브에이전트를 받는 호스트 에이전트.
- [[cautions]] — 스킬·플러그인 설치 주의점 순위.
- [[tanstack-intent]], [[skills-over-mcp]] — 레포 복사 말고 스킬을 나르는 두 경로(npm 패키지, MCP 서버).
- [[skillspector]], [[agentshield]] — 스킬·설정을 설치 전에 정적으로 훑는 두 검사기.
