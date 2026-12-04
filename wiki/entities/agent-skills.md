---
name: agent-skills
description: 에이전트 스킬. 코딩 에이전트가 필요할 때 읽어 쓰는 SKILL.md와 딸린 파일 묶음. 위키의 도구 서른세 개가 스킬·플러그인·훅·보조 에이전트를 어디에 어떻게 설치하는지, 개발 방법론 스킬 묶음 여섯(mattpocock-skills, Superpowers, karpathy-skills, addyosmani agent-skills, gstack, Anthropic 예제 스킬)을 같은 예제·과제·기준선으로 비교한 결과(스킬 목록만 줬을 때와 /명령으로 불렀을 때, 시간·토큰·코드 줄 비용, 가드 훅 비교), 플러그인 형식과 스킬 머리말(`argument-hint`, `user-invocable`, `allowed-tools`, `disable-model-invocation`), 같은 역할 파일이 서브에이전트도 스킬도 되는 경우(agency-agents), `npx skills add`의 동작·권한 경고·텔레메트리·well-known 출처, MCP 서버가 스킬을 나르는 Skills over MCP 경로, 스킬이 컨텍스트를 아끼는 방식, 결과를 스스로 검증하는 방식, 설치 뒤 에이전트의 기본 행동을 바꾸는 방식, 스킬·페르소나 효과를 재는 법을 비교할 때 읽는다.
aliases: ["Agent Skills", "에이전트 스킬", "스킬", "SKILL.md", "skills", "skills CLI", "skills-cli", "npx skills add", "skills-lock.json", ".claude/skills", ".agents/skills", "플러그인", "plugin", "서브에이전트", "subagent", "token-budget.json", "well-known", "/.well-known/agent-skills/index.json", "skills.sh", "DISABLE_TELEMETRY", "DO_NOT_TRACK", "SessionStart 주입", "fresh-context review", "페르소나", "persona", "역할 파일", "argument-hint", "user-invocable", "allowed-tools", "disable-model-invocation", "개발 방법론 스킬", "스킬 비교", "공통 실험대", "_skills-bench", "order-admin", "user-invoked", "model-invoked", "스킬 목록 흉내"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-qmd, 2026-12-01-astryx, 2026-12-01-chrome-devtools-mcp, 2026-12-01-understand-anything, 2026-12-01-impeccable, 2026-12-01-diagram-design, 2026-12-01-mastra, 2026-12-01-craft-anything, 2026-12-01-fast-anything, 2026-12-01-ponytail, 2026-12-01-archify, 2026-12-01-rea, 2026-12-01-hallmark, 2026-12-01-plannotator, 2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-truss, 2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-paperclip, 2026-12-01-elephant-goldfish-model, 2026-12-01-distilly, 2026-12-01-gpui, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-thinkrail, 2026-12-02-skills-over-mcp, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills]
---

## Current picture

- 위키의 도구 서른세 개가 에이전트 스킬을 함께 배포한다(was 스물일곱 until 2026-12-04, per 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills; 그 전에는 스물셋 until 2026-12-01, per 2026-12-01-distilly, 2026-12-01-gpui, 2026-12-01-open-design, 2026-12-01-thinkrail; 그 전에는 열여덟, per 2026-12-01-truss, 2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model; 그 전에는 열여섯, per 2026-12-01-agency-agents, 2026-12-01-agentmemory; 그 전에는 열, per 2026-12-01-understand-anything, 2026-12-01-impeccable, 2026-12-01-diagram-design, 2026-12-01-mastra, 2026-12-01-craft-anything): 앞의 열([[modern-web-guidance]], [[open-code-review]], [[qmd]], [[astryx]], [[chrome-devtools-mcp]], [[understand-anything]], [[impeccable]], [[diagram-design]], [[mastra]], [[craft-anything]])에 더해 [[fast-anything]](Claude Code·Codex 플러그인), [[ponytail]](스킬 6개, 훅 3개), [[archify]](well-known 출처 스킬 2개), [[rea]](`setup`이 스킬 설치), [[hallmark]](스킬, 편집 훅), [[plannotator]](슬래시 명령 스킬 3개), [[agency-agents]](`convert.sh`가 역할 283개를 Antigravity 등용 SKILL.md로 변환), [[agentmemory]](스킬 17개, README), [[truss]](패키지 작성 스킬 `truss-package-author`를 설치본에 함께 넣음), [[knowledge-work-plugins]](역할 플러그인 22개, 스킬 225개), [[floorplan]](스킬 하나짜리 Claude Code·Codex 플러그인), [[ecc]](스킬 328개), [[elephant-goldfish-model]](스킬 8개, 리뷰어 페르소나 10개), [[distilly]](결과물이 또 다른 SKILL.md인 메타 스킬), [[gpui-kit]](스킬 `gpui-kit`·`gpui-kit-design-guides`), [[open-design]](skills 169, design-templates 115), [[thinkrail]](pi 번들 스킬과 워크플로 스킬, 마지막 넷은 문서·코드로만), 그리고 2026-12-04에 스킬 묶음 자체인 [[mattpocock-skills]](40개), [[superpowers]](15개), [[karpathy-skills]](1개), [[addyosmani-agent-skills]](26개), [[gstack]](62개 + 라우터), [[anthropic-skills]](20개). 도구는 아니지만 [[paperclip]] 인스턴스는 회사별 스킬 패키지를 만들고, [[openagents]] 커넥터는 실행 때 작업 폴더에 토큰이 든 SKILL.md를 쓴다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-gpui | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 직접 설치한 것은 열다섯이고 gstack 말고는 모두 프로젝트 범위였다(was 아홉, 모두 프로젝트 범위 until 2026-12-04, per 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills; 그 전에는 여덟 until 2026-12-01, per 2026-12-01-floorplan; 그 전에는 다섯, per 2026-12-01-diagram-design, 2026-12-01-impeccable): modern-web-guidance, open-code-review-delegate, qmd, diagram-design, impeccable, ponytail, archify(+archify-pr), hallmark, floorplan(스킬 폴더를 프로젝트 `.claude/skills/floorplan`에 복사), 그리고 2026-12-04의 mattpocock-skills(27개), superpowers(15개), karpathy-guidelines, addyosmani agent-skills(26개), anthropic-skills(frontend-design, webapp-testing)는 skills CLI로 프로젝트 범위에, gstack은 `./setup`으로 가짜 HOME의 `~/.claude/skills`와 `~/.claude/settings.json`에 넣었다. 열셋은 HOME을 작업 폴더 안으로 돌린 상태에서 설치했다(was 일곱 until 2026-12-04, per 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills). 설치하지 않고 계획·구조만 본 것은 [[ecc]] `install --dry-run`과 [[knowledge-work-plugins]] `claude plugin validate`·`details`다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 에이전트가 스킬 절차를 끝까지 따라 실제 산출물을 낸 것은 열다섯이다(was 열 until 2026-12-04, per 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-anthropic-skills; 그 전에는 일곱 until 2026-12-01, per 2026-12-01-floorplan, 2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model; 그 전에는 넷, per 2026-12-01-diagram-design, 2026-12-01-impeccable, 2026-12-01-understand-anything): [[open-code-review]] 위임 리뷰(Claude Code), [[diagram-design]] 그림 세 장, [[impeccable]] critique·polish, [[understand-anything]] `/understand` Phase 0~7, [[archify]] 그림 두 장, [[hallmark]] 소개 페이지 한 장, [[ponytail]] `/ponytail-review` 두 번(새 하위 세션), [[floorplan]] 코드베이스 지도 한 장, [[knowledge-work-plugins]] code-review·accessibility-review 한 번씩(새 하위 세션), [[elephant-goldfish-model]] review-loop 두 라운드(Goldfish 서브에이전트 2명씩). 2026-12-04에는 [[mattpocock-skills]] `diagnosing-bugs` 수정과 `/grill-me` → `/to-spec` → `/to-tickets`(스펙 144줄, 티켓 4개), [[superpowers]] brainstorming → writing-plans → executing-plans(설계·계획 문서, 테스트 9개, 최종 리뷰어), [[addyosmani-agent-skills]] `/spec-driven-development`(SPEC.md·계획·테스트 13개)와 `/accessibility-engineering` 감사, [[gstack]] `/review`(`Pre-Landing Review`)와 `/qa`(심은 버그 2/2, 수정 커밋 2개), [[anthropic-skills]] webapp-testing QA(심은 버그 재현·원인 줄)가 더해졌다. open-code-review 말고는 분석 에이전트나 그 하위 세션이 지침을 직접 따랐고, 2026-12-04 다섯은 모두 같은 모델 하위 세션 흉내였다(실제 Claude Code 런타임 아님). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `npx skills add`(Vercel의 skills CLI)는 설치 끝에 "Review skills before use; they run with full agent permissions."라고 경고한다. 1.9.1은 기본으로 skills.sh에 사용 기록을 보내고 `DISABLE_TELEMETRY` 또는 `DO_NOT_TRACK`이 있으면 끈다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 설치 위치는 두 갈래다. skills CLI와 Impeccable은 `./.claude/skills/<이름>`에 복사한다. skills CLI 요약 문구는 `./.agents/skills/<이름>`이라고 하지만 실제로는 `./.claude/skills/<이름>`만 생기는 표시 차이가 다섯 번 나왔다(diagram-design, archify, hallmark, ponytail, karpathy-skills; was 네 번 until 2026-12-04, per 2026-12-04-karpathy-skills). [[qmd]]와 [[astryx]] `init --user`는 `.agents/skills`에 쓰고 `.claude/skills`에 링크하며, [[understand-anything]] `install.sh`와 [[rea]] `setup`도 `~/.agents/skills`를 쓴다(실행 안 함). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 출처: 대부분 GitHub 레포에서 받아 `skills-lock.json`에 커밋 SHA를 남긴다. [[archify]]는 웹사이트 well-known 출처(`https://archify.si/.well-known/agent-skills/index.json`, sha256이 붙은 ZIP)라 커밋 대신 digest(`sourceType: "well-known"`)가 남는다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬이 컨텍스트를 아끼는 방식: [[modern-web-guidance]] `search`→`retrieve`, [[qmd]] 짧은 부트스트랩, [[diagram-design]] SKILL.md 34KB(0.6%)와 타입 문서 하나만 읽기, [[impeccable]] `token-budget.json` 바이트 상한. 반대 사례로 [[understand-anything]]은 7파일 분석에 지침 184,472바이트를 읽었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 결과 검증: [[open-code-review]] 스킬은 형식 검증이 없어 스크립트를 따로 만들었고, [[diagram-design]]은 검사 스크립트를, [[archify]]는 스키마·원자적 교체·정적 검사·실제 Chrome 검사 네 관문을, [[hallmark]]은 렌더 린트와 맥락 없는 서브에이전트 리뷰 두 번을 스킬에 넣었다. 세 도구 모두 검사 통과 뒤 렌더링을 눈으로 봐서만 찾은 흠이 있었다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬이 훅·보조 에이전트와 함께 오는 경우가 늘었다: [[impeccable]](`.claude/settings.local.json` 훅 3개, `.claude/agents/` 5개), [[understand-anything]](PostToolUse·SessionStart 훅, 서브에이전트 12개), [[ponytail]](SessionStart·SubagentStart·UserPromptSubmit 훅), [[hallmark]](PostToolUse 린트 훅), [[plannotator]](계획 리뷰 훅). 자세한 것은 [[claude-code]]. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 스킬이 설치 뒤 에이전트의 기본 행동을 바꾸기도 한다: [[archify]] explainer 기본값 `proactive`는 복잡한 답에 묻지 않고 HTML 페이지를 만들게 하고, [[ponytail]] 플러그인은 SessionStart 훅으로 규칙과 코드베이스 지도를 늘 주입한다. skills CLI로 스킬만 복사하면 Ponytail의 주입과 지도는 빠진다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 스킬 효과 재기: [[ponytail]]을 같은 모델의 새 하위 세션 두 개로 1회 비교하자 두 쪽 모두 같은 네이티브 기능을 골라 코드 양만 달랐다(추가 63 대 33줄). README의 "날짜 선택기 스킬 없이 335줄, Ponytail 10줄"은 이 조건에서 재현되지 않았다(원문 실측과 README 주장의 차이, 원문끼리의 CONFLICT는 아니다). 같은 방법으로 [[agency-agents]] Frontend Developer 역할 파일을 1회 비교하자 핵심 설계(네이티브 table, th 안 button, aria-sort, role=status)와 axe 위반 0건은 같았고 페르소나 쪽에 덤과 비용(추가 줄 +45%, 시간 +49%, 토큰 +18%)이 붙었다. 두 비교 모두 이미 아는 모델에서는 규칙 파일이 핵심 선택이 아니라 코드 양만 바꿨다([[llm-evals]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 2026-12-04 스킬 묶음 여섯을 같은 예제(`order-admin`)·같은 과제·같은 기준선으로 비교했다(각 1회, 같은 모델 하위 세션 흉내). 스킬 목록만 준 세션은 설명이 요청과 맞을 때만 SKILL.md를 읽었고([[mattpocock-skills]] 과제 1은 0개), 과제 1+2 추가 줄은 기준선 63 대비 [[karpathy-skills]] 50, [[addyosmani-agent-skills]] 138이었다. `/명령`으로 부르면 절차가 실제로 돌았지만 비용이 뛰었다: addyosmani `/spec` 누적 380.9초·121,551토큰(기준선 과제 1 28.6초·49,014토큰), [[superpowers]] 673.7초(23.6배), [[gstack]] `/review` 605.1초·188,612토큰(같은 diff 비교 세션 112.9초·59,088토큰). 과제 1을 한 세션은 모두 사내 `Input`의 `type="date"`를, 과제 2를 한 세션은 모두 네이티브 `<dialog>`를 골랐고 새 의존성은 0이었다. 세부는 Same bench comparison. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 규칙 파일이 바꾸는 것이 2026-12-04 비교에서 넓어졌다: Ponytail·agency-agents에서는 코드 양만 달랐지만, Superpowers는 과정(질문 3번, 설계·계획 문서, 테스트 9개), addyosmani는 내용(오류 문구, 빈 상태, 건수 알림, 취소 뒤 포커스), Anthropic frontend-design은 기능 범위(코드 167 대 282줄, 기능을 덜 붙임)를 바꿨다(각 1회). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 설치 경로가 결과를 바꾼다: skills CLI로 스킬만 복사하면 Superpowers 부트스트랩(세션마다 `using-superpowers` 주입), addyosmani 명령 10개·리뷰 페르소나 5개·훅이 빠지고, gstack은 라우터 하나만 잡혀 쓸 수 없다(본문이 `~/.claude/skills/gstack/bin/...` 도구 216개를 부름). karpathy-skills 플러그인은 스킬 한 줄뿐이라 차이가 없다. 누가 부르는지도 나눈다: mattpocock은 27개 중 16개를 사람만 부르게 하고(`disable-model-invocation: true`), addyosmani는 메타 라우터 스킬을 훅으로 넣지 않는다(호스트 라우팅과 라우터가 둘이 됨). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 주의: [[gstack]] 다른 모델 리뷰가 기본으로 코드·diff를 사용자 Codex 계정으로 보낸다([[cautions]] 22번, high). 스킬이 돌리게 하는 스크립트가 묻지 않고 전역에 패키지를 깔고(gstack `brew install coreutils`, anthropic `npm install -g pnpm`, addyosmani `npx --yes`가 받는 `chromedriver: 'latest'`), 가드 훅 둘은 의존 도구가 없으면 아무것도 막지 않는다([[cautions-medium]] 123~128번). 하위 세션 흉내의 한계(이어 쓴 세션의 누적 시간, 환경의 다른 스킬 호출)는 [[llm-evals]]. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 주의: 스킬은 전체 에이전트 권한으로 돈다. `create-mastra`는 감지한 에이전트마다 `npx skills add ... -y`를 묻지 않고 실행한다. 설치 전에 SKILL.md를 읽고 프로젝트 범위로 설치한다. 순위는 [[cautions]]에 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- 같은 글이 서브에이전트도 스킬도 된다: [[agency-agents]] 역할 파일은 Claude Code에선 별도 컨텍스트의 서브에이전트(`.claude/agents/*.md`), Antigravity·Osaurus·DeepSeek Harness에선 `convert.sh`가 머리말만 바꾼 SKILL.md다. 절차·검사 스크립트·참고 문서 없이 역할 설명·규칙 목록·예시 코드뿐이다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 플러그인으로 묶는 형식이 여러 원문에서 쌓였다: `.claude-plugin/plugin.json`(필수 `name`) + `skills/<이름>/SKILL.md` + `.mcp.json` + `CONNECTORS.md`([[knowledge-work-plugins]]), 같은 스킬을 `.codex-plugin/`으로도 내기([[floorplan]], [[elephant-goldfish-model]]), 스크립트·훅·MCP 없이 마크다운만 든 플러그인([[elephant-goldfish-model]]). 설치 없이 `claude plugin validate`·`details`로 잰다. 정리는 [[plugin-format]]. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 스킬 머리말로 동작을 나눈다: `argument-hint`가 있으면 사람이 `/플러그인:스킬`로 부르는 작업, `user-invocable: false`면 Claude가 참고하는 배경 지식([[knowledge-work-plugins]] 최상위 225개 중 74개·27개), `allowed-tools`로 자기 스크립트를 확인 없이 실행([[floorplan]] 8개), `disable-model-invocation: true`로 사람만 부르게([[elephant-goldfish-model]] 8개 모두). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 위키에서 스킬 수가 가장 많은 묶음은 [[ecc]]다(328개, 이름+설명 105,173바이트, SKILL.md 합계 3.2MB, `scripts/`가 있는 스킬 18개). 프로필 설치는 minimal부터 파일 435개, core는 734개와 훅 28개를 `~/.claude`에 쓰므로 `--skills`로 몇 개만 고르는 편이 작다(dry-run으로 확인, 스킬은 실행하지 않음). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 스킬 대신 컴파일러가 결과를 검증하는 예: [[truss]] `truss check --diagnostic-format=json`이 `code`(`proof.postcondition` 등)·위치·`goal`을 한 줄 JSON으로 준다. 단 산술 실패는 C0에서 `primary`·`goal`이 null이었다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- 다섯째 묶음(문서·코드로만)에서 본 스킬 쓰임: 결과물이 스킬인 메타 스킬과 그 사용자 범위 기본 설치([[distilly]]), 같은 "1인칭 역할 지침"이 가상 전문가([[agency-agents]])가 아니라 실존 인물인 경우(Distilly), 실행 때 스킬 폴더를 프로젝트 `.od-skills/`에 복사([[open-design]]), 토큰이 든 SKILL.md를 작업 폴더에 쓰는 커넥터([[openagents]], [[cautions]] 8번), 스킬이 많으면 목록을 맥락 창 2%로 줄이고 `skill_search`로 찾게 하기([[thinkrail]]). 반대로 [[gpui-ce]] `AI_POLICY.md`는 레포에 LLM 지시용 마크다운을 두지 않는다. [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 새 배포 경로 Skills over MCP: MCP 서버가 도구와 함께 스킬을 보내고(SEP-2640), 파일은 내 컴퓨터에 설치되지 않고 서버에서 필요할 때 받으며, 서버 배포로 바뀌고 manifest가 바뀌면 다시 승인한다. Claude Code는 이런 스킬의 `allowed-tools`, `disallowed-tools`, `hooks`, `model`, `effort`, `context`, `agent`, `background`, `shell`, `paths`, `metadata`를 무시하고 `!` 명령을 실행하지 않는다(문서). 프로토콜 수준에서만 주고받았고 Claude Code에는 등록하지 않았다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- Agent Skills 표준은 Anthropic 글(2026-10-22, AAIF 기증)에 따르면 "December 2025"에 공개됐고, 2026-10-22에 Agentic AI Foundation에 기증됐다. 2025-12-18이라는 날짜는 2차 보도에만 있다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Install paths compared, Same bench comparison, Skills over MCP, skills CLI, modern-web-guidance, open-code-review, qmd, astryx, chrome-devtools-mcp, understand-anything, impeccable, diagram-design, mastra, craft-anything, ponytail, archify, hallmark, plannotator, fast-anything, rea, agency-agents, agentmemory, knowledge-work-plugins, floorplan, ecc, truss, paperclip, elephant-goldfish-model, distilly, gpui-kit, open-design, openagents, thinkrail, mattpocock-skills, superpowers, karpathy-skills, addyosmani-agent-skills, gstack, anthropic-skills, Related.

## Install paths compared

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

## Same bench comparison

- 실험대: Fieldbook 스킬 글 공통 예제 `order-admin`(React 19.3.1 + Vite 8.3.8, 사내 공통 `Button`·`Input`, 주문 10건, [[ponytail]] 글에서 쓴 것)을 `work/_skills-bench/base`에서 복사하고, 같은 과제 문장(과제 1 주문일 기간 필터, 과제 2 취소 확인 모달), 같은 세션 규칙(프로젝트 폴더 밖 금지 등), 같은 모델(Claude Opus 5.5) 하위 세션, 스킬 없는 기준선(ponytail 글의 plain 세션), headless 확인 `behave.py`, diff 크기 `diffstat.py`를 썼다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 모두 실제 Claude Code 런타임이 아니라 흉내다: 스킬 이름·설명 목록과 "맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따른다"는 문장을 주거나(스킬 목록), 훅 출력을 붙이거나(Superpowers), `/명령`과 SKILL.md를 줬다. 글마다 하위 세션은 3개까지였다. 흉내의 한계는 [[llm-evals]]의 Sub-session emulation limits. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

| 방식 | 어떻게 줬나 | 과제 | 추가 줄(코드) | 시간 | 토큰 | 도구 호출 | 결과 | 원문 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 기준선(스킬 없음) | 없음 | 1 / 1+2 | 11(10) / 63(57) | 28.6초 / 끝까지 109.7초(CONFLICT, 아래) | 49,014 / 끝까지 56,550 | 4 / 끝까지 8 | `type="date"`, 네이티브 `<dialog>` | 2026-12-01-ponytail, 2026-12-04-addyosmani-agent-skills |
| [[ponytail]] | SessionStart 훅 출력 | 1 / 1+2 | 8 / 33 | 21.2초 / 87.4초 | — | — | 같은 네이티브 선택, 코드만 줄어듦 | 2026-12-01-ponytail |
| [[mattpocock-skills]] | model-invoked 11개 이름·설명 | 1 | 15(12) | 44.1초 | 52,099 | 6 | 스킬을 읽지 않음, 기간 초기화 버튼만 더함, headless 7항목 같음 | 2026-12-04-mattpocock-skills |
| [[karpathy-skills]] | 스킬 1개 이름·설명 | 1 / 1+2 | 11(10) / 50(47) | 과제 1 43.5초(재설치 뺌), 과제 2 한 턴 74.7초 | — | 7(재설치 뺌) / 과제 2 9 | 첫 과제 두 번째 호출에 SKILL.md를 읽음, headless 21줄 중 20줄 같음 | 2026-12-04-karpathy-skills |
| [[addyosmani-agent-skills]] 스킬 목록 | 26개 설명 | 1 / 1+2 | 52(47) / 138(120) | 끝까지 348.0초(과제 2 한 턴 약 216초) | 끝까지 97,748 | 끝까지 28 | frontend-ui-engineering을 따름, 오류 문구·빈 상태·건수 알림·취소 뒤 포커스 추가, headless 21줄 중 20줄 같음 | 2026-12-04-addyosmani-agent-skills |
| [[superpowers]] | 부트스트랩 훅 출력 + 스킬 목록 | 1 | 제품 42(37) + 테스트 55줄(9개) + 설계 54 + 계획 87 | 673.7초(개발자 답 대기 뺌) | 132,924 + 리뷰어 87,969 | 35 + 리뷰어 12 | 코드 전에 세 번 멈춤, headless 7줄 같음 | 2026-12-04-superpowers |
| addyosmani `/spec-driven-development` | `/명령` | 1 | 앱 32(28) + 테스트 75 + 문서 249 + 설정 3 = 359 | 끝까지 380.9초(스펙 턴 138.8초, 계획·구현 턴 약 242초) | 121,551 | 43 | SPEC.md에서 멈췄다가 승인 뒤 `node --test` 13개 먼저 | 2026-12-04-addyosmani-agent-skills |

- 표의 시간·도구 호출 가운데 "끝까지"는 같은 하위 세션을 SendMessage로 이어 쓴 누적값이고, 한 턴 값은 전사 타임스탬프로 잰 것이다. addyosmani 스킬 목록 세션의 과제 1(131.9초, 도구 14회)은 깨진 `node_modules`를 우회한 확인이 들어 있어 기준선과 비교하지 않았고, karpathy-skills 과제 1은 재설치 몫(20.8초·4회)을 뺐다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- CONFLICT: 2026-12-01-ponytail(2026-12-01) says 기준선 세션 시간이 과제 1 28.6초, 과제 2 109.7초다; 2026-12-04-addyosmani-agent-skills(2026-12-04) says 109.7초는 첫 시작부터 끝까지의 누적값이고(과제 2 한 턴은 약 81.1초, 작업 기록의 추정); 2026-12-04-karpathy-skills(2026-12-04) says 기준선의 109.7초가 어느 쪽 값인지 알 수 없다. 기준선 과제 2 시간과 비교할 때는 둘 다 염두에 둔다([[llm-evals]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 스킬 목록만 깔았을 때: SKILL.md는 설명이 요청과 맞을 때 읽혔다. [[mattpocock-skills]] 과제 1은 `tdd`를 고르지 않아 0개(설명이 "test-first를 원할 때"이고 예제에 테스트 러너가 없었다, 추정), 같은 레포의 버그 신고 문장에는 `diagnosing-bugs`를 첫 호출로 읽었다. [[karpathy-skills]]는 첫 코딩 과제의 두 번째 호출에 읽고 다음 과제에서는 다시 읽지 않았고, [[addyosmani-agent-skills]]는 `test-driven-development`를 훑고 `frontend-ui-engineering`을 따랐으며 메타 스킬은 열지 않았다(atime으로 확인). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `/명령`으로 불렀을 때: 절차가 실제로 돌았다. addyosmani `/spec`은 코드 없이 SPEC.md(130줄, 질문 5개)에서 멈춰 스킬의 게이트를 지켰고, mattpocock `/grill-me` → `/to-spec` → `/to-tickets`는 다른 기능(일괄 취소)에 질문 24개(3라운드) → 스펙 144줄(사용자 스토리 32개) → 티켓 4개를 냈다(약 794초, 마지막 컨텍스트 111,632토큰), gstack `/review`는 contract 4항목을 모두 남겼고 `/qa`는 심은 버그 2개를 원인 줄까지 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 방향이 갈린다: 덜 짜게(Ponytail 33줄, karpathy-skills 50줄), 빠뜨리지 말게(addyosmani 138줄, 접근성·상태 처리), 과정을 늘리게(Superpowers: 질문·설계·계획·테스트), 기능을 덜 붙이게(Anthropic frontend-design, 아래). 기준선은 63줄이다. 과제당 1회라 반복 측정은 열린 질문이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 같은 앱의 다른 과제: [[anthropic-skills]] frontend-design A/B("주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요")는 스킬 쪽 +187/-36(코드 167줄, 파일 2개, 175.8초 중 재설치 22.4초, 66,827토큰), 스킬 없음 +322/-39(코드 282줄, 파일 4개, 287.7초 중 재설치 17.3초, 77,096토큰)였고 두 쪽 모두 390px에서 페이지가 가로로 밀렸다(scrollWidth 684, 573). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 리뷰 비용: [[gstack]] `/review`는 12줄 기준선 diff에 첫 답까지 605.1초·188,612토큰·도구 39회로 `1 issues (0 critical, 1 informational) — INCOMPLETE`를 냈고, 같은 diff의 비교 세션(환경의 `code-review` 스킬을 스스로 부름)은 112.9초·59,088토큰·8회로 "막을 문제 없음"을 냈다. 결론은 같고 비용은 시간 5.4배, 토큰 3.2배였다. 두 리뷰 모두 기준선 세션이 처음 답에 밝힌 한계(키보드 입력이 min/max를 넘는 뒤집힌 기간)를 다시 찾았다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 버그 찾기: 같은 종류의 심은 버그(필터된 목록의 순번으로 전체 목록에서 취소)를 [[superpowers]] 디버깅 비교는 스킬 없음·Superpowers 모두 찾았고(53.0초 대 135.7초, Superpowers만 vitest+jsdom 회귀 테스트 62줄), [[anthropic-skills]] webapp-testing 세션은 증상 설명 없이 QA만 요청받고 재현 단계·원인 줄·고칠 법까지 찾았다(137.7초 중 재설치 33.7초). [[mattpocock-skills]] `diagnosing-bugs`는 시간대 버그 신고를 TZ 고정 회귀 테스트(수정 전 0/4, 후 4/4)로 고쳤고(68.4초), [[gstack]] `/qa`는 심은 버그 2개(종료일 `<`, 건수 `orders.length`)를 찾아 기준선과 같은 코드로 고쳤다(첫 답 652.1초, 수정 202.3초). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 접근성: 같은 기준선 코드에 addyosmani `/accessibility-engineering` 감사는 고칠 것 4건과 가벼운 것 4건을 냈고 headless로 모두 맞았다(187.3초). axe-core 4.13.0은 위반 0건, ponytail 글의 `/ponytail-review`는 포커스 1건을 찾았다([[code-review]]). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 가드 훅 비교: 같은 샘플 명령 32개에 [[gstack]] 위험 명령 가드는 허용 12·묻기 15·막기 5, [[mattpocock-skills]] git 가드는 막기 7·허용 25였다. 둘 다 의존 도구(`bun`, `jq`)가 없으면 아무것도 막지 않는다. 정리는 [[cautions]]의 가드 훅 줄. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 모호한 과제([[karpathy-skills]] 과제 3, "엑셀 파일로 내려받을 수 있게 버튼"): `CLAUDE.md` 규칙을 붙인 세션은 새 의존성 없이 BOM CSV를 만들고 가정 세 개를 확인받았고, 규칙 없는 세션은 `write-excel-file` 4.1.1을 넣어 JS가 222.58 → 293.72 kB가 됐다. 두 세션 모두 구현 전에 묻지는 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 영어 스킬 본문을 읽은 세션이 한국어 요청에 영어로 답했다(karpathy-skills `CLAUDE.md` 세션, 추정; anthropic-skills frontend-design 세션, 1회). 한국어 팀은 프로젝트 지침에 답장 언어를 적어 둔다([[agents-md]]). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Skills over MCP

- 서버가 스킬 폴더의 파일을 MCP 리소스(`skill://<skill-path>/<file-path>`)로 내고 `skills/list`로 머리말 원문과 파일별 `{uri, digest, size}` manifest를 준다. 스킬 형식은 agentskills.io 스펙에 맡긴다. 자세한 것은 [[skills-over-mcp]]. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 로컬 스킬과의 차이: 로컬 스킬은 내 파일이고 내가 고칠 때 바뀌며 `allowed-tools`·`!` 명령·훅 필드가 통한다. 서버 스킬은 서버 배포로 바뀌고 manifest가 바뀌면 다시 승인하며, Claude Code는 권한·훅·모델 필드를 무시한다(문서). 스크립트를 실행시키는 스킬은 로컬 스킬이나 플러그인이 아직 맞다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 스펙은 호스트가 MCP 스킬을 캐시하더라도 로컬 스킬 탐색 경로 밖에 두게 해서 로컬 스킬의 권한을 넘겨받지 못하게 하고, 스킬 내용을 untrusted input으로, 원격 도구보다 "higher-risk surface"로 본다. 주의점은 [[cautions-medium]] 35·36번. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## skills CLI

- [[modern-web-guidance]]의 `install`은 내부적으로 Vercel의 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`를 부르고, GitHub에서 배포 레포를 받아 스킬 폴더를 복사한다. 그래서 오프라인에서는 안 된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- Claude Code 안에서 `install -a claude-code -y`를 실행하면 "Agent detected — installing non-interactively"로 묻지 않고 설치되고, 끝 문구는 "Review skills before use; they run with full agent permissions."였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 터미널에서 직접 치면 에이전트 선택과 Project/Global 범위를 묻는다(코드로 확인, 실행하지 않음). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `npx skills@1.9.0 add <소스> --skill <이름> -a claude-code -y --copy`는 프로젝트 범위(`./.claude/skills/<이름>`)로만 설치하고 `skills-lock.json`을 만든다. 실제 `~/.claude`, `~/.agents`는 건드리지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위 설치는 `env -i`와 작업 폴더 안 빈 폴더를 HOME으로 준 상태(`HOME=$W/home`)에서 실행했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `skills add` 끝에 "Review skills before use; they run with full agent permissions."라고 경고한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[diagram-design]]을 skills CLI 1.9.1로 프로젝트 범위 설치했다(`npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes`, 가짜 HOME). `./.claude/skills/diagram-design`에 327개 파일 6.3MB가 복사되고 커밋 SHA가 `skills-lock.json`에 남았다. 요약 문구는 `./.agents/skills/diagram-design`이라고 했지만 그 폴더는 생기지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 설치 전후 `~/.agents`, `~/.claude/skills`의 수정 시각은 그대로였다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 같은 표시 차이(요약은 `./.agents/skills/<이름>`, 실제는 `./.claude/skills/<이름>`만)가 [[archify]], [[hallmark]], [[ponytail]] 설치에서도 다시 나왔다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 텔레메트리: skills CLI 1.9.1은 기본으로 `https://www.skills.sh/tele/t`, `https://www.skills.sh/tele/audit`에 요청하고, `DISABLE_TELEMETRY` 또는 `DO_NOT_TRACK`이 있으면 끈다(패키지 코드로 확인). [[modern-web-guidance]] `install`도 이 CLI를 부른다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- well-known 출처: [[archify]]는 GitHub이 아니라 `https://archify.si/.well-known/agent-skills/index.json`에서 sha256이 붙은 ZIP을 받고, `skills-lock.json`에 커밋 SHA 대신 digest(`sourceType: "well-known"`)를 남긴다. 클론과 diff로 내용이 같은 것(package.json 제외)을 따로 확인했다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 목록만 보기: `npx -y skills@latest add https://archify.si --list --full-depth` → `Found 2 skills`. `skills@latest`는 1.9.1이었다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- CONFLICT: 2026-12-01-archify(2026-12-01) says `env -i`로 격리하면 사설 루트 인증서 경로(`NODE_EXTRA_CA_CERTS`)까지 빠져 skills CLI가 `fetch failed`를 냈고 그 경로를 넘겨 해결했다; 2026-12-01-hallmark(2026-12-01) says 같은 변수를 넘기지 않은 `env -i` 래퍼에서도 skills CLI 설치(npm 레지스트리, GitHub 클론)가 됐다. (추정) 받는 곳이 달라(archify.si well-known ZIP 대 GitHub·npm) 둘 다 맞을 수 있다. TLS 검사 프록시가 있는 네트워크에서 격리 래퍼를 쓸 때는 이 변수를 넘겨 두면 둘 다 피한다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]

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
- 동적 스킬 본문: SKILL.md의 `` !`…gstack-skill-load start …` `` 줄이 로드 때 상태 줄(`SKILL_START_PROTO`, `SESSION_KIND`, `TELEMETRY`)과 `GSTACK_INSTRUCTION_BEGIN … END` 지시 블록(첫 실행 블로그 링크 소개, 텔레메트리 질문)을 본문에 넣는다. 하위 세션은 그 안내를 답에 그대로 옮겼다([[cautions-low]] 238번). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 무거운 스킬: `/review` 본문은 섹션 포함 117KB, `/gstack-ship` 343KB다. 문서에 따르면 Core-10만 깔면 세션 시작 설명은 약 2,185토큰이다. Ponytail 규칙 한 장(3.5KB)과 반대편이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]

## anthropic-skills

- [[anthropic-skills]](anthropics/skills, 별 204,032)는 Anthropic 예제 스킬 20개(`skills/` 19 + `template`)를 담고 skills CLI가 "Found 20 skills"로 센다. 훅·설치 스크립트·텔레메트리가 없다. 프로젝트 범위로 frontend-design, webapp-testing을 설치했다(2.22초, `.claude/skills/<이름>`에 SKILL.md + LICENSE.txt). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬을 세 곳(Claude Code, claude.ai, API)에서 쓰는 법이 다르고 서로 동기화되지 않는다(문서: "Custom Skills do not sync across surfaces"). API는 `container.skills` + 코드 실행 도구, 요청당 20개, 업로드 30MB 미만, 네트워크 없음, 워크스페이스 공유. claude.ai는 ZIP 업로드, 코드 실행 필요. Claude Code는 파일 시스템. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 이식 가능한 앞머리 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`다(Claude Code 문서, skill-creator `quick_validate.py`의 `ALLOWED_PROPERTIES`도 같다). 위 머리말 줄의 `argument-hint`, `user-invocable`, `disable-model-invocation`은 이 목록 밖이다. API·claude.ai는 이름에 `anthropic`/`claude`를 막고 설명을 1,024자로 제한하는데, Anthropic 자신의 `claude-api` 스킬은 설명 1,068자로 자체 검증기에서 떨어진다(Claude Code 목록은 1,536자에서 자름). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design을 같은 모델 하위 세션 1회로 비교하자 스킬 쪽이 기능을 덜 붙였다(코드 167 대 282줄, 파일 2 대 4). Ponytail·agency-agents 비교와 달리 핵심 선택(무엇을 넣을지)이 달라졌다. 두 쪽 모두 390px 가로 밀림 버그는 같았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Related

- [[modern-web-guidance]] — 가이드 검색·읽기 스킬, `npx skills add`로 설치.
- [[open-code-review]] — 전체·위임 스킬 두 개, 위임 스킬은 실제로 써 봤다.
- [[qmd]] — `.agents/skills`에 쓰고 `.claude/skills`에 링크하는 부트스트랩 스킬.
- [[astryx]] — 플러그인 스킬 하나와 `init --user` 전역 스킬.
- [[chrome-devtools-mcp]] — MCP 서버와 함께 플러그인으로 스킬 배포.
- [[understand-anything]] — 스킬 9개, 서브에이전트 12개, 훅 2개짜리 플러그인.
- [[impeccable]] — 디자인 명령 스킬, 보조 에이전트, 에디트 훅, 바이트 예산.
- [[diagram-design]] — 검사 스크립트와 MCP 서버를 담은 다이어그램 스킬.
- [[mastra]] — 프로젝트 생성기가 감지한 에이전트에 스킬을 설치한다.
- [[craft-anything]] — `setup`이 전역 스킬 폴더에 설치한다.
- [[ponytail]] — 규칙 한 장 + 리뷰·감사 명령, SessionStart 주입과 코드베이스 지도, 효과 비교 1회.
- [[archify]] — well-known 출처 설치, 네 관문 `finalize`, explainer 기본 동작.
- [[hallmark]] — 렌더 린트와 맥락 없는 서브에이전트 리뷰, CSS 도장 기록.
- [[plannotator]] — CLI를 Bash로 부르는 슬래시 명령 스킬.
- [[fast-anything]] — 포트 루프를 가르치는 플러그인 스킬.
- [[rea]] — `setup`이 공용·Claude Code 스킬 폴더에 설치하는 역공학 스킬.
- [[codex]] — Codex 플러그인·스킬로도 붙는 도구들.
- [[ai-slop]] — 디자인 스킬 둘(Impeccable, Hallmark)이 막는 'AI 티'.
- [[agents-md]] — 스킬 대신 저장소 지침 파일로 규칙을 주는 방식.
- [[mcp]] — 같은 도구들이 함께 내는 다른 연동 경로.
- [[claude-code]] — 스킬·훅·서브에이전트를 받는 호스트 에이전트.
- [[code-understanding]] — 스킬로 코드베이스 지도를 만드는 방식.
- [[cautions]] — "full agent permissions"와 전역 설치 주의점.
- [[agency-agents]] — 역할 파일 283개, Claude Code 서브에이전트이자 변환된 스킬, 페르소나 효과 1회 비교.
- [[agentmemory]] — 세션 기억 스킬 17개(README).
- [[llm-evals]] — 같은 과제 두 세션으로 스킬·페르소나 효과를 재는 법.
- [[plugin-format]] — 스킬·서브에이전트·훅·MCP를 한 폴더로 묶는 Claude Code·Codex 플러그인 형식.
- [[skills-over-mcp]] — MCP 서버가 도구와 함께 스킬을 보내는 경로, 무시되는 머리말 필드와 버전 승인.
- [[knowledge-work-plugins]] — 역할별 플러그인 22개, `argument-hint`/`user-invocable: false` 두 종류 스킬, 설치 없이 `validate`·`details`.
- [[floorplan]] — 스킬 하나짜리 플러그인, `allowed-tools`로 스크립트 미리 허용, 프로젝트 범위 복사 설치.
- [[ecc]] — 스킬 328개 하네스, `--skills` 선택 설치와 dry-run.
- [[truss]] — 패키지 작성 스킬과 JSON 진단(컴파일러가 검증).
- [[paperclip]] — 인스턴스가 회사별 스킬 패키지를 만든다.
- [[elephant-goldfish-model]] — 마크다운만 든 플러그인, 모든 스킬 `disable-model-invocation: true`.
- [[cowork]] — 같은 플러그인을 쓰는 데스크톱 앱(실행 안 함).
- [[distilly]] — 결과물이 스킬인 메타 스킬, 실존 인물 페르소나(문서·코드로만).
- [[gpui-kit]] — 스킬 두 개와 Claude Code 플러그인(문서).
- [[open-design]] — `od:` 머리말 확장과 `.od-skills/` 복사(코드).
- [[openagents]] — 토큰이 든 SKILL.md를 작업 폴더에 쓰는 스킬 모드(코드).
- [[thinkrail]], [[pi-coding-agent]] — 스킬 목록 예산 2%와 다른 에이전트 스킬 들여오기(문서).
- [[mattpocock-skills]] — user-invoked/model-invoked를 나눈 스킬 40개, 캐묻기·스펙/티켓·버그 진단·git 가드, 같은 실험대 과제 1.
- [[superpowers]] — 묻기·계획·TDD·검증을 강제하는 스킬 15개와 에이전트별 부트스트랩, 같은 과제 1에 23.6배 시간.
- [[karpathy-skills]] — 규칙 네 개짜리 `CLAUDE.md`를 스킬·Cursor 규칙으로도 배포, 같은 과제 1·2와 모호한 과제 3.
- [[addyosmani-agent-skills]] — 단계별 절차 스킬 26개, 스킬 목록 대 `/spec`, 접근성 감사, 라우팅 평가.
- [[gstack]] — 스킬 62개 + 훅 3개 + 브라우저, `/review`·`/qa`·위험 명령 가드, 무거운 setup.
- [[anthropic-skills]] — Anthropic 예제 스킬 20개, frontend-design A/B, webapp-testing, skill-creator 평가 형식.
