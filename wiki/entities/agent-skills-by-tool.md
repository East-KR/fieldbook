---
name: agent-skills-by-tool
description: agent-skills 노드에서 나눈 도구별 스킬 메모. 위키의 도구 서른아홉 개가 스킬을 어떻게 싣고 설치하고 부르는지 도구마다 한 섹션씩(modern-web-guidance부터 2026-12-04 둘째 묶음의 claude-plugins-official, vercel-agent-skills, taste-skill, ui-ux-pro-max, emilkowalski-skills, shadcn-skills까지) 모았다. 특정 도구의 스킬 구성·머리말·설치 경로 사실을 찾을 때 읽고, 비교·요약·같은 실험대 표는 agent-skills에서 본다.
aliases: ["도구별 스킬 메모", "agent skills by tool"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-archify, 2026-12-01-astryx, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-diagram-design, 2026-12-01-distilly, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-fast-anything, 2026-12-01-floorplan, 2026-12-01-gpui, 2026-12-01-hallmark, 2026-12-01-impeccable, 2026-12-01-knowledge-work-plugins, 2026-12-01-mastra, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-paperclip, 2026-12-01-plannotator, 2026-12-01-ponytail, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-01-thinkrail, 2026-12-01-truss, 2026-12-01-understand-anything, 2026-12-04-addyosmani-agent-skills, 2026-12-04-anthropic-skills, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-gstack, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-shadcn-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills]
---

## Current picture

2026-12-04에 [[agent-skills]]가 100KB에 가까워져 도구별 섹션을 이 노드로 옮겼다(정리 담당). 섹션 내용은 옮기기 전과 같고, 둘째 묶음 여섯 섹션을 새로 더했다. 비교와 요약(Install paths compared, Same bench comparison, Rules fetched at run time, skills CLI)은 [[agent-skills]]에 남아 있다.

- 둘째 묶음 여섯 가운데 설치 단위가 스킬이 아닌 것은 [[claude-plugins-official]](명령·서브에이전트·훅·LSP를 묶은 플러그인 모음)이고, 실행 코드가 있는 것은 [[taste-skill]](Node 스크립트 12개와 Stop 훅), [[ui-ux-pro-max]](Python 검색 스크립트), [[emilkowalski-skills]](`shifts.cjs` 하나), 지금 상태를 CLI로 읽게 하는 것은 [[shadcn-skills]], 규칙 문서와 계정용 스킬이 섞인 것은 [[vercel-agent-skills]]다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

다른 섹션: modern-web-guidance, open-code-review, qmd, astryx, chrome-devtools-mcp, understand-anything, impeccable, diagram-design, mastra, craft-anything, ponytail, archify, hallmark, plannotator, fast-anything, rea, agency-agents, agentmemory, knowledge-work-plugins, floorplan, ecc, truss, paperclip, elephant-goldfish-model, distilly, gpui-kit, open-design, openagents, thinkrail, mattpocock-skills, superpowers, karpathy-skills, addyosmani-agent-skills, gstack, anthropic-skills, claude-plugins-official, vercel-agent-skills, taste-skill, ui-ux-pro-max, emilkowalski-skills, shadcn-skills, Related.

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
- 동적 스킬 본문: SKILL.md의 `` !`…gstack-skill-load start …` `` 줄이 로드 때 상태 줄(`SKILL_START_PROTO`, `SESSION_KIND`, `TELEMETRY`)과 `GSTACK_INSTRUCTION_BEGIN … END` 지시 블록(첫 실행 블로그 링크 소개, 텔레메트리 질문)을 본문에 넣는다. 하위 세션은 그 안내를 답에 그대로 옮겼다([[cautions-low]] 248번). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 무거운 스킬: `/review` 본문은 섹션 포함 117KB, `/gstack-ship` 343KB다. 문서에 따르면 Core-10만 깔면 세션 시작 설명은 약 2,185토큰이다. Ponytail 규칙 한 장(3.5KB)과 반대편이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## anthropic-skills

- [[anthropic-skills]](anthropics/skills, 별 204,032)는 Anthropic 예제 스킬 20개(`skills/` 19 + `template`)를 담고 skills CLI가 "Found 20 skills"로 센다. 훅·설치 스크립트·텔레메트리가 없다. 프로젝트 범위로 frontend-design, webapp-testing을 설치했다(2.22초, `.claude/skills/<이름>`에 SKILL.md + LICENSE.txt). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬을 세 곳(Claude Code, claude.ai, API)에서 쓰는 법이 다르고 서로 동기화되지 않는다(문서: "Custom Skills do not sync across surfaces"). API는 `container.skills` + 코드 실행 도구, 요청당 20개, 업로드 30MB 미만, 네트워크 없음, 워크스페이스 공유. claude.ai는 ZIP 업로드, 코드 실행 필요. Claude Code는 파일 시스템. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 이식 가능한 앞머리 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`다(Claude Code 문서, skill-creator `quick_validate.py`의 `ALLOWED_PROPERTIES`도 같다). 위 머리말 줄의 `argument-hint`, `user-invocable`, `disable-model-invocation`은 이 목록 밖이다. API·claude.ai는 이름에 `anthropic`/`claude`를 막고 설명을 1,024자로 제한하는데, Anthropic 자신의 `claude-api` 스킬은 설명 1,068자로 자체 검증기에서 떨어진다(Claude Code 목록은 1,536자에서 자름). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design을 같은 모델 하위 세션 1회로 비교하자 스킬 쪽이 기능을 덜 붙였다(코드 167 대 282줄, 파일 2 대 4). Ponytail·agency-agents 비교와 달리 핵심 선택(무엇을 넣을지)이 달라졌다. 두 쪽 모두 390px 가로 밀림 버그는 같았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## claude-plugins-official

- [[claude-plugins-official]]은 Claude Code 기본 마켓(`marketplace.json` 316항목)이고, 레포 안 `plugins/` 43개(명령 32, 에이전트 45, 스킬 56, 훅 이벤트 21, LSP 설정 12)가 핵심이다. 이 글이 본 11개 중 스킬은 3개(frontend-design, claude-md-management, playground)뿐이라 skills CLI로 옮기면 명령·서브에이전트·훅·LSP가 빠진다. `frontend-design`은 [[anthropic-skills]] 판과 SKILL.md·LICENSE.txt가 바이트 단위로 같다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 명령과 서브에이전트가 함께 오는 플러그인을 흉내 냈다: `/feature-dev`(명령 5,097바이트 + 에이전트 3, 7단계), `/pr-review-toolkit:review-pr`(에이전트 6 중 골라 쓰기), code-simplifier(에이전트 하나). 명령·에이전트 파일을 예제 `.claude/commands/`·`.claude/agents/`에 복사했고, 에이전트 앞머리의 `model:`·`tools:` 제한은 적용되지 않았다([[llm-evals]]). 결과는 [[agent-skills]]의 Same bench comparison과 [[code-review]]. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 훅 플러그인 7개(claude-security, code-modernization, explanatory-output-style, hookify, learning-output-style, ralph-loop, security-guidance)는 Claude Code 없이 `hooks.json`과 같은 명령에 JSON을 stdin으로 넣어 돌려 볼 수 있다(`bash sg-python.sh security_reminder_hook.py`, `python3 hookify/hooks/pretooluse.py`, `bash ralph-loop/hooks/stop-hook.sh`). 주의점은 [[cautions-medium]] 131·132번, [[cautions-low]] 262·263번. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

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
- `fix-layout-shift`: 늦게 오는 공지·건수 줄을 넣은 앱에서 CLS 휴대폰 0.0929·데스크톱 0.0329를 둘 다 0으로 줄였다(899.9초, 도구 36번, 영상 30개 15MB). 확인 없이 화면 배치를 바꿨다([[cautions-low]] 273번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- `break-ui`: 최악 픽스처(45줄)와 개발 전용 전환기를 만들고 12건(깨짐 3, 보기 나쁨 6, 위태로움 3)을 보고한 뒤 멈췄다. 요약 API가 `{}`면 화면 전체가 하얗게 비는 오류를 찾았다(338.8초, 도구 13번). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

## shadcn-skills

- [[shadcn-skills]]는 shadcn-ui/ui의 `shadcn`(파일 22개, SKILL.md 299줄)과 `migrate-radix-to-base`(파일 10개)다. 훅·바이너리·플러그인은 없다. 라이브러리 만든 쪽이 내는 도구 설명서 스킬이 정적 문서에 그치지 않고 `!` 주입과 CLI로 지금 프로젝트·레지스트리를 읽게 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn`은 `user-invocable: false`와 `allowed-tools: Bash(npx shadcn@latest *)`를 쓴다([[cautions-medium]] 139번). 함께 오는 shadcn MCP 서버(`npx shadcn@latest mcp`)는 레지스트리 도구 7개만 내고, 프로젝트 설정은 스킬이 `info`로 읽게 한다([[mcp]]). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base`는 "멈추고 물어라" 규칙을 지켰다: alert-dialog가 아직 Radix인 button에 기대는 것을 보고 변경 없이 질문했고(100.4초), 답 뒤 컴포넌트별 커밋·`.migration/` 보고서·팀 수정 보존(폭 448px)까지 했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 개념, 설치 경로 비교, 같은 실험대 표, 실행 때 받는 규칙, skills CLI.
- [[plugin-format]] — 플러그인으로 묶는 형식과 설치 없이 재기.
- [[claude-code]] — 스킬·훅·서브에이전트를 받는 호스트 에이전트.
- [[cautions]] — 스킬·플러그인 설치 주의점 순위.
