---
name: agent-skills-by-tool
description: agent-skills 노드에서 나눈 도구별 스킬 메모 첫 파일. 2026-12-01·02 도구(modern-web-guidance, open-code-review, qmd, astryx, chrome-devtools-mcp, understand-anything, impeccable, diagram-design, mastra, craft-anything, ponytail, archify, hallmark, plannotator, fast-anything, rea, agency-agents, agentmemory, knowledge-work-plugins, floorplan, ecc, truss, paperclip, elephant-goldfish-model, distilly, gpui-kit, open-design, openagents, thinkrail)가 스킬을 어떻게 싣고 설치하고 부르는지 도구마다 한 섹션씩 두고, agent-skills에서 옮긴 설치 경로 표(Install paths compared, 2026-12-04 묶음 도구 줄 포함)를 둔다. 2026-12-04 스킬 묶음의 도구별 섹션은 agent-skills-by-tool-2, 같은 실험대 표는 agent-skills-bench로 옮겼다. 특정 도구의 스킬 구성·머리말·설치 경로 사실을 찾을 때 읽는다.
aliases: ["도구별 스킬 메모", "agent skills by tool"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-archify, 2026-12-01-astryx, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-diagram-design, 2026-12-01-distilly, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-fast-anything, 2026-12-01-floorplan, 2026-12-01-gpui, 2026-12-01-hallmark, 2026-12-01-impeccable, 2026-12-01-knowledge-work-plugins, 2026-12-01-mastra, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-paperclip, 2026-12-01-plannotator, 2026-12-01-ponytail, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-01-thinkrail, 2026-12-01-truss, 2026-12-01-understand-anything]
---

## Current picture

2026-12-04에 [[agent-skills]]가 100KB에 가까워져 도구별 섹션을 이 노드로 옮겼다(정리 담당). 섹션 내용은 옮기기 전과 같다. 비교와 요약(Rules fetched at run time)은 [[agent-skills]]에 남아 있고(skills CLI 섹션은 2026-12-04 다섯째 스킬 묶음 때 [[skills-cli]]로 옮김), Install paths compared 표는 같은 이유로 이 노드로 옮겼다. 2026-12-04 마지막 묶음 때 이 노드도 100KB에 닿아 2026-12-04 스킬 묶음의 도구별 섹션(mattpocock-skills부터 skills-cli까지, 마지막 묶음의 openai-skills 포함)은 [[agent-skills-by-tool-2]]로, Framework official skills bench와 QA bench 표는 [[agent-skills-bench]]로 옮겼다. 이 노드에는 2026-12-01·02 도구 섹션과 설치 경로 표가 남았다.

다른 섹션: modern-web-guidance, open-code-review, qmd, astryx, chrome-devtools-mcp, understand-anything, impeccable, diagram-design, mastra, craft-anything, ponytail, archify, hallmark, plannotator, fast-anything, rea, agency-agents, agentmemory, knowledge-work-plugins, floorplan, ecc, truss, paperclip, elephant-goldfish-model, distilly, gpui-kit, open-design, openagents, thinkrail, Install paths compared, Related.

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

## Related

- [[agent-skills]] — 스킬 개념, 도구 패턴, 실행 때 받는 규칙.
- [[agent-skills-by-tool-2]] — 2026-12-04 스킬 묶음(mattpocock-skills부터 skills-cli, openai-skills)의 도구별 메모.
- [[agent-skills-bench]] — 같은 실험대 표(개발 방법론, 디자인, 프레임워크, QA, 주류 기준 도구).
- [[skills-cli]] — 스킬 설치 CLI(`npx skills`), `skills-lock.json`, 텔레메트리, skills.sh 순위·감사 표시.
- [[plugin-format]] — 플러그인으로 묶는 형식과 설치 없이 재기.
- [[claude-code]] — 스킬·훅·서브에이전트를 받는 호스트 에이전트.
- [[cautions]] — 스킬·플러그인 설치 주의점 순위.
- [[tanstack-intent]], [[skills-over-mcp]] — 레포 복사 말고 스킬을 나르는 두 경로(npm 패키지, MCP 서버).
- [[skillspector]], [[agentshield]] — 스킬·설정을 설치 전에 정적으로 훑는 두 검사기.
