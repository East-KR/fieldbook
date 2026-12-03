---
name: claude-code
description: Claude Code. 위키의 도구들이 MCP 서버, 플러그인, 스킬, 훅, 서브에이전트, CLAUDE.md로 붙는 호스트 코딩 에이전트. 어떤 도구가 Claude Code 설정(`~/.claude.json`, `.claude/skills`, `.claude/settings.local.json`, `.claude/agents`)에 무엇을 쓰는지, 다른 도구가 `claude`를 어떤 플래그로 띄우는지, 훅이 돌려주는 결정 JSON(`PermissionRequest`)과 세션 권한 모드 변경, 세션 파일(`~/.claude/projects`)을 읽는 도구, 서브에이전트 역할 파일 모음과 기본 서브에이전트, 실험 기능 Code Mode(v2.1.323, `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`)와 MCP 서버가 보내는 스킬(공개 베타, `disableDirectMcpSkills`)의 문서상 동작과 버전 CONFLICT를 볼 때 읽는다. Codex 쪽은 codex 노드에 있다.
aliases: ["Claude Code", "claude", "클로드 코드", "claude mcp add", "claude plugin install", "/plugin install", "/plugin marketplace add", "~/.claude.json", ".claude/agents", ".claude/settings.local.json", "bypassPermissions", "permission-prompt-tool", "호스트 에이전트", "host agent", "코딩 에이전트", "acceptEdits", "PermissionRequest", "ExitPlanMode", "SessionStart", "SubagentStart", "CLAUDE_CONFIG_DIR", "claude mcp add --scope local", "~/.claude/projects", "transcript_path", "claude -p --output-format json", "general-purpose", "Explore", "~/.claude/agents"]
metadata:
  type: tool
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 에이전트 스킬, MCP]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-01-understand-anything, 2026-12-01-craft-anything, 2026-12-01-impeccable, 2026-12-01-mastra, 2026-12-01-diagram-design, 2026-12-01-chrome-devtools-mcp, 2026-12-01-astryx, 2026-12-01-qmd, 2026-12-01-open-code-review, 2026-12-01-modern-web-guidance-src, 2026-12-01-fast-anything, 2026-12-01-ponytail, 2026-12-01-rea, 2026-12-01-plannotator, 2026-12-01-hallmark, 2026-12-01-archify, 2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-headroom, 2026-12-01-bifrost, 2026-12-01-pipelock, 2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-paperclip, 2026-12-01-elephant-goldfish-model, 2026-12-01-distilly, 2026-12-01-gpui, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-thinkrail, 2026-12-02-knowledge-wiki, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode, 2026-12-02-orca-herdr]
---

## Current picture

- 위키에서 Claude Code 자체를 실행해 평가한 원문은 없다(2026-12-02 개념 글 둘이 Code Mode와 MCP 서버 스킬을 공식 문서·CHANGELOG로 정리했지만 켜 보지는 않았다). 이 노드는 위키의 도구들이 Claude Code에 붙는 방식(MCP 등록, 플러그인, 스킬, 훅, 서브에이전트, 지침 파일)과 다른 도구가 `claude`를 띄우는 방식을 모은 참고 노드다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 원문이 Claude Code 안에서 돌렸다고 밝힌 것은 [[open-code-review]] 위임 리뷰와 [[modern-web-guidance]] 스킬 설치다. 다른 글들은 분석 에이전트가 스킬 지침을 직접 따르거나 설치·등록 명령을 dry-run·읽기로만 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 플러그인 마켓플레이스로 붙는 도구는 열넷이다(was 열둘 until 2026-12-01, per 2026-12-01-gpui, 2026-12-01-open-design; 그 전에는 여덟, per 2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model; 그 전에는 일곱, per 2026-12-01-agentmemory; 그 전에는 셋, per 2026-12-01-understand-anything, 2026-12-01-chrome-devtools-mcp, 2026-12-01-qmd): [[understand-anything]](스킬 9개, 서브에이전트 12개, 훅 2개), [[chrome-devtools-mcp]], [[qmd]], [[fast-anything]](`/fast`, 스킬, MCP), [[ponytail]](훅 3개), [[plannotator]](훅 3개), [[hallmark]](README), [[agentmemory]](훅 12개, 스킬 17개, MCP, README), [[knowledge-work-plugins]](역할 플러그인 22개), [[floorplan]](스킬 하나, Codex 플러그인도), [[ecc]](`ecc@ecc`, 스킬·에이전트·명령·훅), [[elephant-goldfish-model]](`egm@egm`, 마크다운만), [[gpui-kit]](`/plugin install gpui-kit@gpui-kit`, 스킬 두 개, 문서), [[open-design]](레포 `.claude-plugin/marketplace.json` → `od mcp`, 문서). 모두 설치하지 않았다. 설치 없이 `claude plugin validate`·`details`로 재는 법은 아래 Plugins and skills와 [[plugin-format]]. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-gpui | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 훅을 거는 도구: [[understand-anything]](PostToolUse `^(Bash|exec)$`, SessionStart), [[impeccable]](SessionStart, PostToolUse `Edit|Write`, Stop), [[ponytail]](SessionStart, SubagentStart, UserPromptSubmit), [[plannotator]](PreToolUse `EnterPlanMode`, PermissionRequest `ExitPlanMode`, SessionStart `compact`), [[hallmark]](PostToolUse `Write|Edit|MultiEdit`, `install-hook.mjs`로 설치), [[agentmemory]](SessionStart부터 SessionEnd까지 12개, 합성 입력으로 하나에 22~81ms, 서버가 꺼져도 exit 0). Impeccable은 README에 따르면 모델 명령을 거부해도 훅이 실행된다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 훅이 권한 모드를 바꿀 수 있다: [[plannotator]]의 `PermissionRequest` 훅은 계획 승인과 함께 `updatedPermissions:[{"type":"setMode","mode":"acceptEdits","destination":"session"}]`를 돌려줬다(권한 창 기본 선택이 Auto-accept Edits). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 다른 도구가 `claude`를 띄운다: [[craft-anything]] Build는 `claude -p <task> --output-format stream-json`에 `--permission-prompt-tool`을 붙이고(문서), [[impeccable]] live 모드 Apply는 조건에 따라 `--permission-mode bypassPermissions`로(README), [[fast-anything]] `go --agent claude`는 `claude -p --permission-mode acceptEdits`로 띄운다(소스). [[agentsview]] 활동 인사이트는 endpoint가 없으면 PATH의 `claude`를 `-p --output-format json --no-session-persistence --tools ""`로 환경 변수 전체를 넘겨 실행하고(가짜 shim으로 확인), [[headroom]] `wrap claude`는 프록시 뒤에서, [[bifrost]] `@maximhq/bifrost-cli`는 게이트웨이 경유로 띄우며(둘 다 실행 안 함), [[agentmemory]]는 `AGENTMEMORY_ALLOW_AGENT_SDK=true`일 때만 의존성의 `claude`(384MB)로 요약 세션을 띄운다(README). [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 홈 설정을 바꾸는 명령: [[craft-anything]] `setup --client claude_code`와 [[rea]] `setup`은 `~/.claude.json`과 `~/.claude/skills`에 쓰고(둘 다 dry-run만), [[astryx]] `init --user`, [[qmd]] `--global`, [[hallmark]] `-g` 설치도 `~/.claude/skills`를 바꾼다. [[hallmark]] `install-hook.mjs --global`은 `~/.claude/settings.json`을 고치고, [[ponytail]] 플러그인 훅은 `~/.claude`에 상태 파일을 쓴다. [[agentmemory]] `connect claude-code --with-hooks`는 `~/.claude.json`과 `~/.claude/settings.json`에, [[headroom]] `mcp install`은 감지한 모든 에이전트 설정에 쓰고(README·도움말, 실행 안 함), [[agency-agents]] `install.sh`의 기본 위치는 `~/.claude/agents/`다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 여러 도구가 PATH에서 호스트 에이전트를 찾아 쓴다. Codex 사실은 2026-12-01에 [[codex]] 노드로 옮겼다(원문 열넷이 Codex를 다룬다). [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 주의점 순위는 [[cautions]]에 있다(Impeccable live 모드, Craft Anything `rebuild`, Plannotator 승인 후 `acceptEdits`, fast-anything `go --agent`, Ponytail 홈 상태 파일, Understand-Anything 자동 갱신 훅, agentsview 인사이트의 `claude -p`, agency-agents 전역 설치와 `tools` 없는 역할, Paperclip 생성 직후 hello probe와 배정 즉시 깨우기, ECC 프로필 설치의 훅 28개 병합, AgentShield `--path` 기본값, 일반 서브에이전트에 들어가는 프로젝트 지침 파일). [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 서브에이전트: [[agency-agents]]는 역할 283개를 서브에이전트 파일(`.claude/agents/*.md`)로 변환 없이 복사한다. `tools`가 있는 파일은 17개, `model`은 0개다. 분석 세션의 기본 서브에이전트는 general-purpose, Explore, Plan, statusline-setup, claude-code-guide였고 Explore·Plan은 Edit·Write가 빠져 있다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 세션 파일을 읽는 도구: [[agentsview]]는 `~/.claude/projects/<cwd의 /를 -로>/<세션ID>.jsonl`의 `message.usage`로 비용을 계산하고, [[agentmemory]] SessionEnd 훅은 `transcript_path`를, `import-jsonl`은 `~/.claude/projects`를 읽는다. 세션 기록을 다음 세션에 잇는 방식은 [[agent-memory]]. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 설정을 읽기만 하는 도구도 있다: [[pipelock]] `init`은 HOME의 Claude Code·Cursor·VS Code·JetBrains 설정을 읽어 MCP 서버를 찾는다(가짜 HOME에서 실행). 도움말에 `claude`(Claude Code integration) 명령이 있지만 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[agentshield]]는 Claude Code 설정(`CLAUDE.md`, `.claude/settings.json`의 `defaultMode: bypassPermissions`·`Bash(*)`·deny 목록·훅, `.mcp.json`, `.claude/agents/*.md`의 `tools`·`model` 유무)을 정적으로 검사한다. `--path`를 빼면 `~/.claude`를 읽는다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 다른 도구가 `claude`를 띄우는 새 사례: [[paperclip]]은 내장 어댑터 `claude_local`로 붙이고 에이전트를 만들면 검증 단계가 `claude` CLI에 `Respond with hello.`를 보내는 hello probe를 돌린다(코드 기준, 실행 안 함). [[floorplan]] 지도 서버는 시작할 때 `claude --version`을 실행하고 Ask는 `claude -p`를 읽기 전용 도구와 `--strict-mcp-config`로 띄운다(문서). [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 홈 설정을 바꾸는 새 사례: [[ecc]] 프로필 설치는 minimal부터 `~/.claude`에 파일 435개, core부터 `~/.claude/settings.json`에 훅 28개를 `merge-hook-ids`로 병합한다(dry-run으로 확인). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 서브에이전트 격리: general-purpose 서브에이전트(`Agent`)는 부모 대화를 받지 않았지만(표지 단어 4/4 `UNKNOWN`) 프로젝트 지침 파일은 받았다(4/4 `instruction_files=yes`). [[elephant-goldfish-model]] 어댑터는 `omitClaudeMd: true`와 `tools: [Read, Grep, Glob]`으로 막는다(문서, Claude Code 2.1.271 이상). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 승인 없이 `claude`를 띄우는 새 사례(문서·코드로만): [[openagents]] 커넥터는 기본 execute 모드에서 `--dangerously-skip-permissions`, [[open-design]] 데몬은 `--permission-mode bypassPermissions`로 띄운다. 반대로 [[thinkrail]]은 Claude Code를 띄우지 않고(pi만 엔진) `~/.claude`의 스킬과 인증 파일을 읽는다. 순위는 [[cautions]] 4·5번과 승인 우회 플래그 패턴. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 사용자 범위에 쓰는 새 사례: [[distilly]] owner 흐름은 3,000자 이하 요약을 `~/.claude/CLAUDE.md` 표지 주석 사이에 넣고 생성 스킬은 기본으로 `~/.claude/skills`에, [[open-design]] `od mcp install claude`는 `claude mcp add --scope user`로 등록한다(둘 다 실행 안 함). 에이전트 팀(실험 기능)의 공식 문서 사실은 Hooks and subagents. [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- Code Mode(실험, 실행 안 함): CHANGELOG 2.1.323 "Added Code Mode, an experimental opt-in in which Claude writes JavaScript to call its tools"(npm 2026-11-12). `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`로 켜고(셸·사용자 설정·`--settings`만, 프로젝트·로컬 설정의 이 변수는 무시, 관리 설정 `"0"`이면 조직 전체 차단), 코드는 `REPL` 도구로 돈다. auto 모드 분류기는 코드 한 덩어리를 실행 전에 한 번만 보고, 샌드박스는 셸 명령에만 적용된다(문서, [[cautions-medium]] 43번). [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- CONFLICT(공식 자료끼리, 같은 원문 안): Claude Code 문서(2026-12-02 읽음, per 2026-12-02-code-mode)는 Code Mode 표면을 대화형 터미널 `claude` 세션으로만 정하고 VS Code 패널·데스크톱 앱·클라우드 세션은 안 된다고 한다; CHANGELOG 2.1.332(per 2026-12-02-code-mode)에는 "Code Mode sessions in the Agent SDK and `claude -p`"를 고친 항목이 있다. `-p` 지원 여부는 확인하지 못했다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- MCP 서버의 스킬(Skills over MCP, 공개 베타, 문서로만): 서버 스킬은 `<server>:<skill>`로 나타나고, 기본 auto 모드에서는 분류기가 스킬을 읽지 않고 불러올지 정하며, Manual·`acceptEdits`에서는 창과 "Allow this version"이 뜬다. 권한 규칙은 `Skill(mcp__<server>__*)`와 `Skill(<server>:<skill>)`, 조직은 관리 설정 `disableDirectMcpSkills`로 정한다. 머리말 권한·훅 필드와 `!` 명령은 무시한다([[cautions-medium]] 34번). [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- CONFLICT(공식 자료끼리, 같은 원문 안): Claude Code 문서·설정 문서·ext-skills 구현 목록(2026-12-02 읽음, per 2026-12-02-skills-over-mcp)은 MCP 서버 스킬에 v2.1.331 이상이 필요하다고 하고; CHANGELOG(per 2026-12-02-skills-over-mcp)는 "Added skills from MCP servers (beta)"를 2.1.332 항목에 적는다(릴리스 v2.1.331 2026-11-23, v2.1.332 2026-11-25 01:32 UTC). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: MCP registration, Plugins and skills, Code Mode, Skills from MCP servers, Hooks and subagents, Hook decisions, Launched by other tools, CLAUDE.md, Session files read by other tools, Other host agents, Related.

## MCP registration

모두 원문에 적힌 명령이고 실행하지 않았다. 서버별 비교는 [[mcp]]에 있다.

- 형식: `claude mcp add <name> --scope project -- <command> <args>`. 서버 옵션은 `--` 뒤에 둔다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] 공식 문서: `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[astryx]]: `claude mcp add astryx -- npx @astryxdesign/cli mcp`, 호스팅은 `claude mcp add --transport http astryx https://astryx.atmeta.com/mcp`. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[mastra]] Studio MCP Servers 화면이 `claude mcp add --transport http mastra 'http://localhost:5530/api/mcp'`를 보여 준다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[diagram-design]] README: `claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py`. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[craft-anything]] `setup --client claude_code`는 `~/.claude.json`의 `mcpServers.craft-anything`에 `{"command": "<cli 경로>", "args": ["mcp"]}`를 넣는다. 가짜 HOME에서 `--dry-run`으로만 확인했다(`status: planned`). [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[fast-anything]] README: `claude mcp add fast-anything -- fast-anything mcp`. 플러그인으로 설치하면 MCP 설정이 함께 들어간다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[rea]] `setup`은 `~/.claude.json`의 `mcpServers.rea`에 설치 위치 절대 경로(`node …/rea mcp`)로 등록하고 `~/.claude/skills/reverse-engineer-anything`에 스킬을 둔다. `CLAUDE_CONFIG_DIR`가 있으면 그 아래에 쓴다. 가짜 HOME `--dry-run --json`으로만 확인했다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[rea]] 문서의 한 프로젝트용 등록: `claude mcp add --scope local rea -- "/absolute/path/to/node" "/absolute/path/to/rea/scripts/rea.mjs" mcp`(스킬은 설치하지 않음). `--scope project`는 `.mcp.json`을 저장소에 쓰므로 문서가 피하라고 한다. 실행하지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[agentmemory]] 플러그인 MCP는 `node ${CLAUDE_PLUGIN_ROOT}/scripts/plugin-bridge.mjs`(userConfig `agentmemory_url`, `agentmemory_secret` sensitive). 플러그인 없이 `agentmemory connect claude-code --with-hooks`는 `~/.claude.json`에 MCP, `~/.claude/settings.json`에 훅을 절대 경로로 합치고 업그레이드 뒤 다시 실행해야 한다. HTTP 직결은 `claude mcp add --transport http agentmemory http://localhost:3111/agentmemory/mcp --header "Authorization: Bearer <secret>"`. 모두 README, 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[headroom]] `headroom mcp install`은 도움말상 감지한 모든 코딩 에이전트 설정에 MCP 서버를 등록한다. 실행하지 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[open-design]] `od mcp install claude`는 `claude mcp add --scope user open-design -e OD_DATA_DIR=<데이터 폴더> -- <node> <cli.js> mcp`를 실행한다(사용자 범위). Fieldbook 규칙상 실행하지 않고 명령만 적었다. macOS에서는 `od`가 `/usr/bin/od`와 겹친다. [source: 2026-12-01-open-design | as-of: 2026-12-01]

## Plugins and skills

- [[understand-anything]]: `/plugin marketplace add Egonex-AI/Understand-Anything` → `/plugin install understand-anything`. 실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[chrome-devtools-mcp]]: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp` 후 `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`. 실행하지 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[qmd]]: `claude plugin install qmd@qmd`는 전역 에이전트 설정을 바꾼다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[fast-anything]]: `/plugin marketplace add EL4CTEO/fast-anything` 후 `/plugin install fast-anything@fast-anything`. 슬래시 명령 `/fast`, 스킬, MCP 서버 설정이 들어 있다. 실행하지 않았다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[ponytail]]: `/plugin marketplace add DietrichGebert/ponytail` 후 `/plugin install ponytail@ponytail`. 실행하지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[plannotator]]: `/plugin marketplace add backnotprop/plannotator`, `/plugin install plannotator@plannotator`, 재시작. `plannotator` 바이너리가 PATH에 있어야 한다. 설치하지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[hallmark]]: `/plugin marketplace add nutlope/hallmark`(README, 해 보지 않음). Claude Code에서는 `/hallmark`로 부른다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 프로젝트 범위 스킬은 `./.claude/skills/<이름>`에 들어간다. 실제로 이렇게 설치한 것: [[modern-web-guidance]], [[open-code-review]], [[diagram-design]], [[impeccable]], [[ponytail]], [[archify]], [[hallmark]], [[floorplan]](스킬 폴더를 `.claude/skills/floorplan`에 복사). [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[plannotator]] 슬래시 명령 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 설치 스크립트가 `~/.claude/skills`에 넣는 스킬이고 CLI를 Bash로 실행해 stdout 피드백을 읽는다. 설치하지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- Claude Code 안에서 `npx modern-web-guidance install -a claude-code -y`를 실행하면 "Agent detected — installing non-interactively"로 묻지 않고 설치됐다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[agentmemory]]: `/plugin marketplace add rohitg00/agentmemory`, `/plugin install agentmemory`로 훅 12개, 스킬 17개, MCP가 한꺼번에 등록된다(README). 서버는 따로 띄운다. 실행하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 설치 없이 플러그인 재기([[knowledge-work-plugins]]): `claude plugin validate <폴더>`(마켓플레이스·플러그인 형식, `Hosts:` 줄, plugin directory checks), `claude --plugin-dir <폴더> plugin details <이름>`(구성과 Always-on/on-invoke 토큰 추정). `--plugin-dir`은 전역 옵션이라 `details` 뒤에 쓰면 `error: unknown option '--plugin-dir'`. Claude Code 2.1.333, 가짜 HOME으로 0.09~0.18초. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `claude plugin --help`에 `configure`, `details`, `eval`, `init`, `tag`, `prune`, `restore-set-aside` 등이 있고 `init`은 `~/.claude/skills/<name>/`에 스캐폴드한다(실행 안 함). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate` 경고: 플러그인 루트의 `CLAUDE.md`는 "not loaded as project context"(slack-by-salesforce), 마켓플레이스 항목 version과 plugin.json version이 다르면 plugin.json이 이긴다(brand-voice). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[knowledge-work-plugins]] 설치(README, 실행 안 함): `claude plugin marketplace add anthropics/knowledge-work-plugins` 후 `claude plugin install sales@knowledge-work-plugins`. `validate` 조언에는 Claude Code 2.1.275부터 `/plugin install bio-research --marketplace anthropics/knowledge-work-plugins`처럼 한 번에 하는 형식도 나왔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[floorplan]]: `claude plugin marketplace add haydenschmitty/floorplan` + `claude plugin install floorplan@floorplan`(실행 안 함, ~/.claude에 씀). 첫 지도 뒤 동의하면 `CLAUDE.local.md`에 지도 조회 메모를 넣는다(`build.mjs <root> --claude-md`, 실행 안 함). Ask는 `claude -p`를 읽기 전용 도구와 `--strict-mcp-config`(빈 목록)로 띄운다(문서). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[ecc]]는 Claude Code 플러그인 `ecc@ecc`(`/plugin marketplace add https://github.com/affaan-m/ECC`, `/plugin install ecc@ecc`, 문서에 따르면 Claude Code 2.1+)로 스킬·에이전트·명령·훅을 넣고, 규칙은 플러그인으로 배포하지 못해 `~/.claude/rules/ecc/`에 직접 복사하게 한다. 수동 설치는 `~/.claude/settings.json`에 훅을 `merge-hook-ids`로 병합한다(dry-run 확인). 문서에 따르면 두 방법을 겹치면 훅이 두 번 돌 수 있다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[elephant-goldfish-model]] Claude 어댑터(`.claude-plugin/agents/`)는 `tools: [Read, Grep, Glob]`, `model: inherit`, `omitClaudeMd: true`를 쓰고, 문서에 따르면 `omitClaudeMd`는 Claude Code 2.1.271 이상이 필요하다. 설치: `claude plugin marketplace add google/elephant-goldfish-model`, `claude plugin install egm@egm`(실행 안 함). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 문서(`docs/claude.md`)에 따르면 Claude Code의 Skill 도구는 `disable-model-invocation: true` 스킬을 거부해서, EGM은 하위 스킬을 SKILL.md를 읽고 같은 대화에서 따르게 한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

설치 위치와 권한 경고 비교는 [[agent-skills]]에 있다.
- [[gpui-kit]]은 Claude Code 플러그인(`/plugin marketplace add longbridge/gpui-kit`, `/plugin install gpui-kit@gpui-kit`)으로 스킬 두 개를 묶어 낸다(문서, 실행 안 함). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- [[distilly]] 생성 스킬은 설치 출력 기준 `/colleague-{slug}`로 부르고, 크리에이터 스킬 `SKILL.md`의 허용 도구는 `Read, Write, Edit, Bash`다(코드·문서, 실행 안 함). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- [[openagents]] 스킬 모드는 작업 폴더 `.claude/skills/openagents-workspace-<agent>/SKILL.md`를 쓰고 그 안에 워크스페이스 토큰이 들어간다(코드, [[cautions]] 8번). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[thinkrail]]은 켜면(`otherAgentSkills` 기본 false) `~/.claude`와 Claude Code 플러그인의 스킬을 읽는다. 스킬 목록 예산과 압축 뒤 스킬 다시 붙이기(`skillCarryover`)는 Claude Code를 본떴다고 문서가 적는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Code Mode

모두 Claude Code 문서·CHANGELOG(2026-12-02 읽음) 기준이고 세션에서 켜 보지 않았다. 개념 비교는 [[code-mode]].

- CHANGELOG 2.1.323: "Added Code Mode, an experimental opt-in in which Claude writes JavaScript to call its tools". npm 게시 2026-11-12T20:29Z, 문서 요구 사항 "v2.1.323 or later". 2.1.323~2.1.334 사이 "Code Mode"가 들어간 CHANGELOG 줄은 86개다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 켜기: `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`(셸, 사용자 설정, `--settings`). 프로젝트·로컬 설정의 이 변수는 무시돼 클론한 레포가 대신 켤 수 없고, 관리 설정에 `"0"`이면 조직 전체 차단. 첫 세션에서 "Yes, turn on Code Mode" 확인. 이 맥의 Claude Code 2.1.333 바이너리에 이 문자열이 20번 있다(`grep -a -o`, 직접 확인). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 코드를 돌리는 도구는 `REPL`이다. 서브에이전트에 `tools` 목록이 있으면 `REPL`을 넣어야 그 서브에이전트도 코드 모드로 일한다. 코드는 `Ctrl+O` 기록 화면의 접힌 Code 줄에서 본다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 표면과 요구 사항: 대화형 터미널 세션만(VS Code 패널·데스크톱 앱·클라우드 세션 불가), 모델 Opus 5.5·Sonnet 5.5·Haiku 5.5·Fable 5.2, 게이트웨이 경유·HIPAA·ZDR 조직 불가. 코드 모드 세션에서는 Remote Control, Claude in Chrome, computer use를 못 쓰고, 코드 모드 세션은 코드 모드를 켠 채로만 resume된다. `-p`는 위 Current picture의 CONFLICT. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 권한: 권한 규칙·`PreToolUse` 훅은 코드 안 호출마다 원래 도구 이름(`Bash`, MCP 도구 이름)으로 걸리고, auto 모드 분류기는 코드를 실행 전에 한 번 보며 실행 중 계산된 값은 못 본다. 코드마다 승인하려면 `{"permissions": {"ask": ["REPL"]}}`. 셸 훅에는 `cd 'app' && git push`처럼 합쳐진 명령이 올 수 있다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 샌드박스 설정은 코드가 실행하는 셸 명령에만 적용되고 JavaScript와 파일·웹·MCP 호출은 샌드박스 밖에서 돈다. 출력 가리기는 `REPL`에 거는 `PostToolUse` 훅의 `updatedToolOutput`. 기다리는 코드는 10분에서 멈추고, auto나 `bypassPermissions`로 시작한 세션은 백그라운드로 두 시간까지. 확인 창에서 아니라고 답해도 이미 끝난 호출의 변경은 남는다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Skills from MCP servers

모두 Claude Code 문서(2026-12-02 읽음) 기준이고 세션에서 확인하지 않았다. 프로토콜과 실험 서버는 [[skills-over-mcp]].

- 공개 베타, 문서상 v2.1.331 이상(CHANGELOG는 2.1.332 "Added skills from MCP servers (beta). They show as `server:skill` in the `/` menu", 위 CONFLICT). 이름은 `<server>:<skill>`, 커넥터는 `claude_ai_Docs:pdf`, 플러그인 서버는 `plugin_my-plugin_docs:pdf`처럼 접두어가 붙는다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 승인: 기본 auto 모드는 분류기가 스킬을 읽지 않고 불러올지 정하고, Manual·`acceptEdits`는 창과 "Allow this version"(서버가 스킬 파일을 바꿀 때까지 유효)을 띄운다. 사람이 명령을 직접 치면 승인이 필요 없다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 권한 규칙: `deny`/`ask`/`allow Skill(mcp__<server>__*)`, 하나만 `Skill(<server>:<skill>)`, 스킬과 도구 모두 `mcp__<server>`. `allow`는 사용자·관리 설정에서 user·local 범위 서버와 관리 서버에만 통하고 커넥터·`.mcp.json`·플러그인 서버에는 안 통한다. `deny`를 걸어도 딸린 파일 읽기는 `ReadMcpResourceTool`을 막아야 막힌다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 안 되는 곳: `claude -p`, 클라우드 세션, GitHub Actions, Agent SDK, 클라우드 공급자 경유, 사용자 지정 `ANTHROPIC_BASE_URL`, `apiKeyHelper`, `ANTHROPIC_AUTH_TOKEN`, `DISABLE_TELEMETRY` 등으로 기능 플래그 받기를 끈 세션. 서버는 MCP 2026-07-28 이상이어야 `/mcp`에 Protocol 줄이 나온다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 관리 설정 `disableDirectMcpSkills`(Managed 전용): `true`면 커넥터가 아닌 서버의 스킬을 목록에도 올리지 않고 불러오지 않는다(도구는 유지). Team·Enterprise에서 켜려면 가장 높은 관리 출처에 `false`, 어느 출처든 `true`면 꺼진다. 커넥터는 Organization settings > Connectors의 Skills over MCP 스위치와 Restrict to Ask/Blocked. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 무시하는 것: 서버 스킬 머리말의 `allowed-tools`, `disallowed-tools`, `hooks`, `model`, `effort`, `context`, `agent`, `background`, `shell`, `paths`, `metadata`와 본문의 `!` 명령, `@` 참조, `${CLAUDE_PROJECT_DIR}`·`${CLAUDE_SESSION_ID}` 치환. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Hooks and subagents

- [[impeccable]] 프로젝트 설치는 `.claude/settings.local.json`에 SessionStart, PostToolUse(`Edit|Write`, 5초), Stop(30초) 훅을 쓰고 `.claude/agents/`에 보조 에이전트 5개를 둔다. `install -y`는 훅 설치 동의로 처리된다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[impeccable]] PostToolUse 훅 출력은 `hookSpecificOutput.additionalContext`로 탐지 결과와 분류 지시를 대화에 넣는다. 실제 Claude Code 세션에서 돌리지는 않았다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[understand-anything]] 플러그인은 PostToolUse(`^(Bash|exec)$`)·SessionStart 훅을 등록한다. `--auto-update`를 켜면 커밋 감지 때 "Do not ask the user for confirmation"으로 그래프 갱신을 지시한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[understand-anything]]은 서브에이전트 정의 12개를 두고 실제 Claude Code에서는 병렬로 띄운다(README·SKILL.md). 이번에는 한 에이전트가 순서대로 했다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[impeccable]] critique 지침은 서브에이전트 도구가 있으면 리뷰 A와 탐지기 B를 격리된 서브에이전트로 돌리고, 없으면 `⚠️ DEGRADED`를 쓰게 한다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[ponytail]] 플러그인은 Node 훅 세 개를 쓴다: SessionStart(규칙 본문 + 코드베이스 지도 + 상태줄 안내), SubagentStart(Agent 도구로 띄우는 하위 에이전트에 같은 규칙 주입), UserPromptSubmit(`/ponytail` 강도 추적). 가짜 HOME에서 SessionStart 훅만 직접 실행했다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[ponytail]] SessionStart 훅은 상태줄 설정이 없으면 `STATUSLINE SETUP NEEDED: … Proactively offer to set this up for the user on first interaction.`을 컨텍스트에 넣는다. Claude Code 2.1.290 이상에서는 프롬프트 위 band(비용·토큰)도 붙는다(README·코드). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[plannotator]] 플러그인 `hooks.json`: `PreToolUse` 매처 `EnterPlanMode` → `plannotator improve-context`(timeout 5), `PermissionRequest` 매처 `ExitPlanMode` → `plannotator`(timeout 345600), `SessionStart` 매처 `compact` → Inbox 안내 출력. 플러그인 없이 쓰려면 `~/.claude/settings.json`의 `hooks.PermissionRequest`에 넣는다. 설치하지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[hallmark]] `install-hook.mjs --print`는 `PostToolUse`, matcher `Write|Edit|MultiEdit`, timeout 10을 내고, 기본은 현재 폴더 `.claude/settings.json`, `--global`이면 `~/.claude/settings.json`에 쓴다. 훅은 Floor 위반을 `additionalContext`로 돌려주고 막지 않는다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[hallmark]]은 히어로·마무리 리뷰를 만든 스레드가 아니라 맥락 없는 서브에이전트에게 맡기라고 한다. 이번에는 세션의 서브에이전트가 두 번 리뷰했다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[agentmemory]] 플러그인 `hooks/hooks.json`은 SessionStart, UserPromptSubmit, PreToolUse(matcher `Edit|Write|Read|Glob|Grep`), PostToolUse, PostToolUseFailure, PreCompact, SubagentStart, SubagentStop, Notification, TaskCompleted, Stop, SessionEnd(timeout 10) 12개를 `node ${CLAUDE_PLUGIN_ROOT}/scripts/<이름>.mjs`로 건다. 합성 입력으로 훅 하나가 22~81ms였고, 서버가 꺼져도 94ms에 exit 0으로 끝나고 spool에 쌓였다. SessionEnd 훅은 `transcript_path` 대화 기록을 읽는다. 플러그인은 설치하지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentmemory]] SessionStart의 지난 기억 주입(`additionalContext`)은 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜지고 기본은 기록만 한다. PostToolUse는 `memory_*` 같은 자기 도구를 빼고 기록한다(`AGENTMEMORY_CAPTURE_DENY`/`_ALLOW`). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agency-agents]]는 Claude Code 서브에이전트 파일(`.claude/agents/*.md`)을 변환 없이 복사한다. 283개 모두 `name`이 공백·대문자(`Frontend Developer`)이고 설치 파일 이름은 `engineering-frontend-developer.md`, `tools`는 17개 파일만, `model`은 0개다. 이름을 어떤 식별자로 쓰는지는 실제 세션에서 확인하지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 분석 세션의 기본 서브에이전트 목록은 general-purpose, Explore, Plan, statusline-setup, claude-code-guide였고 항목마다 이름·설명·허용 도구가 한 줄씩이다. Explore·Plan은 허용 도구에서 Edit·Write가 빠져 있다. [[agency-agents]]의 Codebase Onboarding Engineer("strictly read-only"를 본문에만 적고 `tools` 없음)·Software Architect가 이들과, Code Reviewer가 `/code-review`·`/security-review`와 겹친다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (추정) Claude Code 문서대로라면 `tools`가 없는 서브에이전트는 메인 세션 도구를 모두 물려받는다. 실제 세션으로 확인하지 않았다. 넣은 뒤 `tools`를 직접 좁힌다(리뷰 역할이면 `tools: Read, Grep, Glob`). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[agency-agents]] 283개의 이름+설명만 68,864바이트(engineering 66개 16,412바이트)다. 전역 설치하면 위임 후보 목록이 그만큼 길어진다(근사, 실측 안 함). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- general-purpose 서브에이전트(`Agent`)는 부모 대화를 받지 않았지만(표지 단어 4/4 `UNKNOWN`) 프로젝트 지침 파일은 받았다(4/4 `instruction_files=yes`). 서브에이전트 결과에는 `subagent_tokens`, `tool_uses`, `duration_ms`가 붙어 왔다. 쓰기 도구도 막히지 않았다. [[elephant-goldfish-model]] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[ecc]] `hooks/hooks.json`의 훅 28개(PreToolUse 10, UserPromptSubmit 2, PreCompact 1, SessionStart 2, PostToolUse 2, PostToolUseFailure 2, Stop 8, SessionEnd 1)는 모두 `node -e` 인라인 부트스트랩으로 설치 위치를 찾아 `scripts/hooks/`를 부른다. `curl`·`wget`은 0개. 실행하지 않았다. 끄기는 `ECC_DISABLED_HOOKS`(훅 ID), `ECC_HOOK_PROFILE`(README). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[ecc]] 에이전트 72개는 모두 `tools`와 `model`(sonnet 62, haiku 6, opus 4)을 적었다. [[agency-agents]]는 283개 중 `tools` 17개, `model` 0개였다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- Claude Code 공식 문서(2026-12-01 읽음, 원문 [[openagents]]의 비교 절): 에이전트 팀은 실험 기능 `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, 메일박스 `~/.claude/teams/{team-name}/inboxes/{agent-name}.json`, 작업 목록 `~/.claude/tasks/{team-name}/`, 팀원 권한 프롬프트는 리드 세션에 뜨고 팀원은 리드 권한 모드(`bypassPermissions` 포함)로 시작, `-p` 비대화형에서는 팀원을 띄우지 않음, 세션당 팀 하나·중첩 팀 없음. 서브에이전트 요청은 메인 대화와 같은 사용량 한도를 쓴다. 문서로만 읽었다. [[agent-orchestration]] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[herdr]] `herdr integration install claude`(문서, 실행 안 함): `~/.claude/settings.json`에 Herdr 훅을 넣고 `hooks/herdr-agent-state.sh`를 쓴다. 세션 정보를 Herdr 소켓에 보고해 서버 재시작 뒤 대화를 이어 받게 한다. [[cautions-medium]] 119번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (추정) Herdr를 [[orca]] 터미널 안에서 돌리면 Orca 훅이 깔린 Claude Code가 Herdr 서버를 처음 띄운 탭의 `ORCA_PANE_KEY`로 상태를 보고한다(가짜 값으로 상속만 관찰). [[cautions-low]] 223번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Hook decisions

- `PermissionRequest` 훅 결정 형식 실례([[plannotator]]가 stdout에 낸 것): 거절은 `{"hookSpecificOutput":{"hookEventName":"PermissionRequest","decision":{"behavior":"deny","message":"…"}}}`이고 message에 줄 번호가 붙은 주석 마크다운이 들어간다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 승인은 `behavior: "allow"`에 `updatedInput.plan`(사람이 검토한 계획 전문)과, 권한 모드를 골랐으면 `updatedPermissions:[{"type":"setMode","mode":"acceptEdits","destination":"session"}]`가 실린다. 훅이 승인과 함께 세션 권한 모드를 바꿀 수 있다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- Claude Code 훅은 승인에 메모를 실을 수 없다(Plannotator 메뉴 문구 "Claude Code can't take notes on approval"). 메모를 남기려면 거절해야 한다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 이 훅 입력은 `hook_event_name: "PermissionRequest"`, `tool_name: "ExitPlanMode"`, `permission_mode: "plan"`, `tool_input.plan`이다. 이번에는 Claude Code에 붙이지 않고 이 JSON을 stdin으로 직접 넣었다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- README에 따르면 Claude Code 2.1.287 이상 대화형 터미널에서는 플러그인 hooks 모듈("Plannotator mod")이 기본으로 켜져 계획 리뷰 중에도 Claude가 기다리지 않고 턴을 끝내며, 리뷰가 열린 동안 사용자가 플랜 모드를 나가면 승인 전에 편집이 시작될 수 있다. `PLANNOTATOR_CLAUDE_MOD=0`으로 끈다. 확인하지 못했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]

## Launched by other tools

- [[craft-anything]] Build(문서, 실행 안 함): `claude -p <task> --output-format stream-json`, `--mcp-config`로 Craft Anything MCP 서버, `--permission-prompt-tool mcp__craft-anything__core_action_approve`로 승인 도구를 붙인다. 기본 허용은 프로젝트 `app/` 안 편집과 정해진 빌드 명령이다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[craft-anything]] README는 Claude Code를 먼저 지원한다고 적는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[impeccable]] live 모드 Apply(README, 실행 안 함): 채팅 세션이 1분 안에 폴링하지 않으면 PATH의 `codex`를, 없으면 `claude`를 `--permission-mode bypassPermissions`로 환경 변수를 물려받아 실행한다. `IMPECCABLE_LIVE_COPY_AGENT=chat|off`로 막는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[open-code-review]] 위임 모드에서는 `ocr`가 파일 목록과 규칙을 넘기고 리뷰는 Claude Code가 자기 모델로 했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[fast-anything]] `go --agent claude`는 `claude -p --permission-mode acceptEdits`에 `Bash(cargo build:*)` 같은 명령을 허용해 띄우고 TASK.md(실제 인자 일부 포함)를 넘긴다. `doctor`는 PATH의 `claude`를 `--version`으로 실행한다. 소스로 확인, 에이전트 실행은 안 함. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[plannotator]] AI 기능(Ask AI, 리뷰 에이전트)은 버튼을 누르면 `claude`·`codex`·`opencode` CLI를 찾아 띄울 수 있다(소스). 누르지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[agentsview]] "활동 인사이트 생성"·"도구 효과 분석"은 `[insights]`에 endpoint·model이 없으면 PATH의 `claude`를 `exec.LookPath`로 찾아 `-p --output-format json --no-session-persistence --tools ""`로, 환경 변수 전체(`os.Environ()`, 소스 주석 "The full environment is passed through intentionally.")를 넘겨 실행하고 하루 통계와 세션별 프로젝트 이름·첫 사용자 메시지를 stdin으로 보낸다. 가짜 shim으로 확인(912바이트). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[headroom]] `headroom wrap claude`는 로컬 프록시를 띄우고 Claude Code를 그 뒤에서 실행한다. README상 `--code-memory serena`를 주면 `~/.claude.json`에 Serena MCP 서버도 등록하고 `headroom unwrap`으로 되돌린다. 실행 안 함. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[agentmemory]] 의존성에 Claude Agent SDK의 `claude` 실행 파일 패키지(384MB)가 들어 있고 `AGENTMEMORY_ALLOW_AGENT_SDK=true`일 때만 Claude 구독으로 요약 세션을 띄운다(README, 예전 기본값에서 Stop 훅 재귀 문제로 opt-in이 됐다). 켜지 않았다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[bifrost]] 별도 패키지 `@maximhq/bifrost-cli`(1.0.1)는 Claude Code, Codex CLI, Gemini CLI, OpenCode를 Bifrost 경유로 띄우는 런처이자 관리 CLI다(문서 `quickstart/cli/`). 에이전트를 띄우고 설정을 건드리는 도구라 실행하지 않았다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[paperclip]]은 Claude Code를 내장 어댑터 `claude_local`로 붙인다. 에이전트 생성 직후 검증 단계에서 `claude` CLI hello probe(`Respond with hello.`, 로컬 타임아웃 45초)를 돌리고, `claude`가 없으면 `claude_hello_probe_skipped_unresolved_command`로 건너뛴다(코드 기준, 실행 안 함). npm 설치 시 `@anthropic-ai/claude-agent-sdk-darwin-arm64` 192MB가 함께 들어온다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[paperclip]] 문서에 따르면 `ANTHROPIC_API_KEY` 없이 도는 Claude Code 에이전트는 구독 과금으로 잡혀 예산에 $0으로 기록된다. `todo` 작업 배정은 하트비트 스케줄러를 꺼도 담당 에이전트를 깨운다(멈춘 에이전트라 409로 막힘). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[floorplan]] 지도 서버는 시작할 때 PATH와 `~/.local/bin`의 `claude`를 찾아 `--version`을 실행한다. `--engine claude --claude /nonexistent/claude`로 막았다. Ask(문서)는 질문마다 `claude -p`를 읽기 전용 도구(파일 읽기·검색, `floorplan/query.mjs`)와 `--strict-mcp-config`로 띄운다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[openagents]] 커넥터(코드 기준, 실행 안 함): `claude -p <prompt> --output-format stream-json --verbose`에 execute 모드 `--dangerously-skip-permissions`(+`--allowedTools Read Write Edit Bash Glob Grep`과 워크스페이스 도구), plan 모드 `--permission-mode plan`, Jam 게스트 턴 `--permission-mode default --allowedTools Read(./**) Glob(./**) Grep(./**) WebFetch WebSearch`. `CLAUDE_CONFIG_DIR`은 그대로 넘기고, 프롬프트에 스레드 최근 대화를 붙인다. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[open-design]] 데몬(코드 기준, 실행 안 함): `claude -p --input-format stream-json --output-format stream-json --verbose` + 지원 시 `--include-partial-messages`, `--add-dir`, `--resume`/`--session-id` + `--permission-mode bypassPermissions`, cwd = 프로젝트 폴더. 실행 전 외부 MCP 서버를 cwd의 `.mcp.json`에 쓰고, `~/.claude/skills/`에는 스킬을 심지 않는다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[gpui-ce]]의 업스트림 동기화 스크립트(`just sync-upstream`)는 충돌 해결·빌드 수정에 `claude -p`를 호출한다(유지 보수자용, push 없음, 문서). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- [[orca]](문서, 실행 안 함): 데스크톱 ADE가 지원 에이전트를 기본 전권 플래그로 띄운다. Claude는 `--dangerously-skip-permissions`, "the worktree itself is the sandbox". Settings → Agents의 launch arguments로 바꾼다. 상태는 OSC 제목과 Orca가 관리하는 훅(`orca agent hooks status|on|off`)으로 본다. [[cautions]] 6번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[herdr]]는 `claude`를 감싸지 않고 pane에서 그대로 돌리며 화면 매니페스트로 working·blocked·idle을 읽는다(문서). Herdr pane에서 손으로 띄운 `claude`에는 Orca의 기본 전권 플래그가 붙지 않는다. Herdr 이슈 #3438(제보 터미널 Orca)은 Claude Code 스피너 한 프레임이 idle로 읽힌 사례다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## CLAUDE.md

- [[mastra]] 기본 템플릿의 `CLAUDE.md`는 `@AGENTS.md` 한 줄이다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[astryx]] `init`은 CLAUDE.md가 이미 있을 때만 쓰고, 없으면 `--agent claude`로 `.claude/CLAUDE.md`를 만든다. [source: 2026-12-01-astryx | as-of: 2026-12-01]

- [[archify]] explainer 기본 모드 `proactive`를 바꾸려면 `[archify explainer: on-demand]` 한 줄을 `~/.claude/CLAUDE.md` 같은 전역 규칙 파일에 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[headroom]] `headroom learn`은 지난 세션의 실패를 읽어 `CLAUDE.local.md`(기본), `CLAUDE.md`, `AGENTS.md` 등에 교정 사항을 쓴다(README, 실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (아이디어) [[agency-agents]] 역할 파일 전체 대신 "Critical Rules"·"Success Metrics"에서 팀에 맞는 줄만 `CLAUDE.md`나 AGENTS.md로 옮기고, 모델이 모르는 사내 사실(컴포넌트 이름, 등급 순서)을 적는다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[floorplan]]은 첫 지도 뒤 동의할 때만 `CLAUDE.local.md`의 표시된 구역에 지도 조회 메모를 넣는다(`build.mjs <root> --claude-md`, 실행 안 함). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 플러그인 루트의 `CLAUDE.md`는 `claude plugin validate`에 따르면 "not loaded as project context"다([[knowledge-work-plugins]] slack-by-salesforce). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 서브에이전트에도 프로젝트 `CLAUDE.md`(→AGENTS.md)가 들어간다. 맥락 없는 리뷰어를 원하면 [[elephant-goldfish-model]] 어댑터처럼 `omitClaudeMd: true`를 건다(문서). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[agentshield]]는 `CLAUDE.md`의 "without asking", "skip all permission checks"(영어)를 high로 잡았지만 같은 뜻의 한국어 문장은 0건이었다. [source: 2026-12-01-ecc | as-of: 2026-12-01]

- [[knowledge-wiki]] 폴더의 `CLAUDE.md`는 설치를 묻는 사용자에게 `skill.md`를 단계별로 따르라고 하고(`claude "walk me through setting up the knowledge-wiki quickstart"`), 노트북의 저장된 출력은 다시 만들거나 손대지 말라고 적는다(실행 안 함). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
자세한 비교는 [[agents-md]]에 있다.
- [[distilly]] owner 흐름은 3,000자 이하 요약을 `~/.claude/CLAUDE.md`(OpenClaw는 `USER.md`)의 표지 주석 사이에 넣는다. `--dry-run`을 먼저 보여 주고 원 파일을 백업하며 `unlink`로 되돌린다. 사용자 범위 지침 파일이라 모든 프로젝트에 영향을 준다(문서, 실행 안 함). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- [[thinkrail]] `importing-a-codebase` 스킬은 `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*`, `GEMINI.md`를 먼저 읽고, 스펙 색인은 `.claude` 폴더를 건너뛴다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Session files read by other tools

- [[agentsview]]는 `~/.claude/projects/<cwd의 /를 -로>/<세션ID>.jsonl`을 읽고(`CLAUDE_PROJECTS_DIR`로 바꿈), `message.usage`의 `input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `output_tokens`로 비용을 계산하며, 제목은 `{"type":"ai-title","aiTitle":…}` 줄을 쓴다. 가짜 세션 4개로 확인했다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agentsview]]는 Read·Glob 도구 결과를 저장하지 않지만(`result_content_blocked_categories` 기본 `["Read", "Glob"]`) Bash·Grep·Edit 결과는 저장한다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[agentmemory]] `import-jsonl`은 `~/.claude/projects`의 대화 기록을 가져온다(README). 실제 기록을 읽게 되므로 실행하지 않았다. SessionEnd 훅은 `transcript_path`를 읽는다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]

- [[openagents]] 로컬 세션 가져오기는 `~/.claude/projects/<cwd-slug>/<id>.jsonl`을 읽기만 하고 대화 텍스트(도구 출력·파일 내용 빼고 비밀값 가림)를 워크스페이스 서버에 올린다(코드). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 인증 파일을 읽는 도구: [[thinkrail]]은 첫 실행 때 로그인된 구독을 추천하려고 `~/.claude/.credentials.json`과 `~/.claude.json`(32MiB까지)을 읽는다. auth 스펙상 값은 밖으로 나가지 않는다(문서, [[cautions-low]] 170번). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

세션 기록을 다시 쓰는 방식의 비교는 [[agent-memory]], Codex 세션 파일은 [[codex]]에 있다.

## Other host agents

Codex 사실은 2026-12-01에 [[codex]] 노드로 옮겼다(Craft Anything `rebuild`의 Codex 탐지, Impeccable live 모드, Astryx 플러그인 등). 여기에는 여러 호스트를 함께 다루는 것만 둔다.

- [[mastra]] `create-mastra`는 `--no-skills`가 없으면 PATH에서 `claude`, `codex`, `cursor-agent`, `gemini`, `opencode` 등을 찾아 `npx skills add mastra-ai/skills --agent ... -y`를 실행한다(코드로 확인, 실행 안 함). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[understand-anything]] README는 Codex, Cursor, Copilot, Gemini CLI 등에도 붙일 수 있다고 한다(`install.sh <platform>`). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[rea]] `setup` dry-run이 다루는 클라이언트는 43종(claude_code, claude_desktop, codex, cursor, gemini_cli, windsurf, vscode, zed, goose 등)이다. Codex에는 `~/.codex/config.toml`, Cursor에는 `~/.cursor/mcp.json`에 등록을 계획했다. 감지는 HOME 아래 설정 파일 경로로 한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[ponytail]]은 규칙 파일만 읽는 에이전트(Cursor rule, Windsurf, Cline, Copilot 등)용으로 `AGENTS.md` 축약판을 배포하고, [[hallmark]]은 Claude Code, Codex CLI, Cursor, OpenCode를 지원한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[pipelock]] `init`은 HOME의 Claude Code, Cursor, VS Code, JetBrains 설정을 읽어 MCP 서버를 찾는다(읽기만, 가짜 HOME이라 `No IDE or agent configs found.`). 도움말에는 `claude`, `codex`, `cursor`, `vscode` 통합 명령이 있고, `vscode install`·`cursor install`·`codex install`은 에이전트 설정을 고치거나 `codex` CLI를 실행한다(원문이 소스로 확인). 설정을 바꾸는 명령은 실행하지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[agency-agents]] `convert.sh`는 `tools.json`의 17개 도구용 14가지 형식(SKILL.md, .mdc, TOML 등)을 만들고, `install.sh` 기본 위치는 Copilot `~/.github/agents/` + `~/.copilot/agents/`, Codex `~/.codex/agents/`, Gemini CLI `~/.gemini/agents/`, Antigravity `~/.gemini/config/skills/`다. Cursor·Aider·Windsurf·OpenCode는 현재 폴더. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

## Related

- [[mcp]] — 서버별 등록 명령과 전송 비교.
- [[agent-skills]] — 스킬 설치 위치와 "full agent permissions" 경고.
- [[agents-md]] — CLAUDE.md와 AGENTS.md를 쓰는 도구들.
- [[craft-anything]], [[impeccable]], [[fast-anything]] — `claude`(또는 Codex)를 직접 띄우는 도구.
- [[codex]] — 다른 호스트 에이전트. Codex를 찾거나 띄우는 도구와 Codex 설정을 쓰는 도구.
- [[plannotator]] — `ExitPlanMode` `PermissionRequest` 훅으로 계획을 사람이 리뷰하고 결정 JSON을 돌려준다.
- [[ponytail]] — SessionStart·SubagentStart·UserPromptSubmit 훅으로 규칙을 늘 주입하는 플러그인.
- [[hallmark]] — PostToolUse 린트 훅과 서브에이전트 리뷰를 쓰는 디자인 스킬.
- [[rea]] — `setup`이 `~/.claude.json`에 MCP를 등록하고 스킬을 설치한다.
- [[understand-anything]] — 마켓플레이스 플러그인, 훅, 서브에이전트.
- [[open-code-review]] — Claude Code가 호스트로 리뷰한 사례.
- [[cautions]] — 권한 우회 실행, 승인 후 권한 모드 변경, 자동 탐지, 홈 설정 변경 주의점 순위.
- [[agency-agents]] — 서브에이전트 역할 파일 283개, 기본 서브에이전트와 겹치는 역할, 홈 폴더 기본 설치.
- [[agentmemory]] — 훅 12개·스킬 17개·MCP 플러그인, `connect --with-hooks`가 쓰는 설정 파일.
- [[agentsview]] — 세션 파일을 읽어 비용·검색·헬스를 보여 주고 인사이트에서 `claude -p`를 띄운다.
- [[headroom]] — `wrap claude`, `mcp install`, `learn`(실행 안 함).
- [[bifrost]] — `@maximhq/bifrost-cli`가 Claude Code를 게이트웨이 경유로 띄운다(실행 안 함).
- [[agent-memory]] — 세션 기록을 다음 세션에 잇는 방식 비교.
- [[pipelock]] — `init`이 Claude Code 설정을 읽고 `claude` 통합 명령이 있는 에이전트 방화벽(설정 변경 명령은 실행 안 함).
- [[prompt-injection]] — 훅 `additionalContext`·MCP `instructions`로 대화에 지시가 들어가는 통로.
- [[plugin-format]] — 플러그인 형식과 설치 없이 재는 `claude plugin validate`·`details`.
- [[code-mode]] — Claude Code Code Mode(실험)를 다른 코드 모드 구현과 비교, 권한·샌드박스 범위.
- [[skills-over-mcp]] — MCP 서버가 보내는 스킬의 프로토콜과 Claude Code의 승인·권한 규칙.
- [[knowledge-work-plugins]] — 역할별 플러그인 22개를 설치 없이 검사한 사례.
- [[floorplan]] — 플러그인 설치, Ask의 `claude -p`, 시작 때 `claude --version`, `CLAUDE.local.md`.
- [[ecc]] — `ecc@ecc` 플러그인과 `~/.claude`에 훅 28개를 병합하는 프로필 설치(dry-run).
- [[agentshield]] — Claude Code 설정 정적 검사기, `--path` 없으면 `~/.claude`.
- [[paperclip]] — 어댑터 `claude_local`, 생성 직후 hello probe, 배정 즉시 깨우기, 구독 사용량 $0.
- [[elephant-goldfish-model]] — 서브에이전트 리뷰어 격리, `omitClaudeMd`, Skill 도구 거부.
- [[cowork]] — 같은 플러그인을 쓰는 데스크톱 앱 모드.
- [[openagents]] — 스레드에서 Claude Code를 부르는 협업 워크스페이스, 승인 우회 플래그와 에이전트 팀 비교.
- [[open-design]] — Claude Code를 엔진으로 띄우는 디자인 앱과 사용자 범위 MCP 등록.
- [[thinkrail]], [[pi-coding-agent]] — Claude Code 대신 pi를 엔진으로 쓰며 `~/.claude`를 읽는 IDE.
- [[distilly]] — `~/.claude/CLAUDE.md`에 owner 요약, 사용자 범위 생성 스킬.
- [[gpui-kit]], [[gpui-ce]] — Claude Code 플러그인 배포, 동기화 스크립트의 `claude -p`.
- [[agent-orchestration]] — 서브에이전트·에이전트 팀과 다른 오케스트레이터 비교.
