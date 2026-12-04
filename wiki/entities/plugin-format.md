---
name: plugin-format
description: Claude Code(와 Cowork)·Codex 플러그인 형식. 스킬·서브에이전트·명령·훅·MCP 설정을 한 폴더로 묶어 마켓플레이스로 배포하는 방식(`.claude-plugin/plugin.json`, `marketplace.json`, `skills/<이름>/SKILL.md`, `.mcp.json`, `.codex-plugin/`)과 스킬 머리말. 팀 스킬을 플러그인으로 묶거나, 남의 플러그인을 설치 없이 재거나(`claude plugin validate`·`details`), 큰 플러그인·하네스가 무엇을 들여오는지, 플러그인과 MCP 서버가 보내는 스킬(Skills over MCP)의 경계를 볼 때 읽는다. Claude Code 기본 마켓 claude-plugins-official의 구조(316항목, SHA 고정, 바꿀 수 없는 이름과 `renames`, 스킬만 있는 외부 레포의 `strict: false`, LSP 플러그인, 외부 제출 경로와 Claude 정책 스캔)와 `claude plugin validate` 2.1.335의 예약 이름·아이콘·`network.hosts` 안내도 있다.
aliases: ["플러그인 형식", "plugin format", "plugin packaging", "플러그인 패키징", "플러그인 묶기", "Claude Code plugin", "Claude 플러그인", "Codex plugin", "plugin.json", "marketplace.json", ".claude-plugin", ".codex-plugin", "claude plugin validate", "claude plugin details", "plugin marketplace", "플러그인 마켓플레이스", "omitClaudeMd", "Always-on 토큰"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, 플러그인, Claude Code]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-02-skills-over-mcp, 2026-12-04-anthropic-skills, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-ui-ux-pro-max, 2026-12-04-taste-skill, 2026-12-04-nextjs-skills, 2026-12-04-vue-skills, 2026-12-04-expo-skills, 2026-12-04-agent-browser, 2026-12-04-trailofbits-skills, 2026-12-04-planning-with-files]
---

## Current picture

- 플러그인은 스킬·서브에이전트·명령·훅·MCP 설정을 한 폴더에 묶은 배포 단위다. 위키에서 형식을 가장 자세히 본 원문은 [[knowledge-work-plugins]](레포 안 22개 구조 스캔, `claude plugin validate`·`details`, 예제 팀 플러그인)이다. 직접 설치(`claude plugin install`)한 플러그인은 없다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 최소 형식: `.claude-plugin/plugin.json`(필수는 `name`, 22개 중 16개가 `name`·`version`·`description`·`author` 네 키만) + `skills/<이름>/SKILL.md`. 선택: `agents/*.md`, `hooks/hooks.json`, `.mcp.json`, `CONNECTORS.md`, `commands/*.md`(옛 형식). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 설치 없이 재기(해 봄, 가짜 HOME): `claude plugin validate <폴더>`(형식, 붙는 호스트 `Hosts:` 줄, 디렉터리 점검), `claude --plugin-dir <폴더> plugin details <이름>`(구성과 Always-on·on-invoke 토큰 추정). 한 번에 0.09~0.18초. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 같은 스킬을 Codex 플러그인으로도 낸다: [[floorplan]](`.codex-plugin/`, `.agents/plugins/marketplace.json`), [[elephant-goldfish-model]](`codex plugin add egm@egm`, Antigravity `agy plugin install`). [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 크기 편차가 크다: 스킬 하나짜리([[floorplan]], 스킬 폴더 2.9MB, 의존성 0), 마크다운만([[elephant-goldfish-model]], 스킬 8·페르소나 10·문서 기준 5), 역할 플러그인([[knowledge-work-plugins]] sales 원격 MCP 23개, small-business 35개, Always-on ~8,847 토큰), 하네스 묶음([[ecc]] `ecc@ecc`, 스킬 328·에이전트 72·명령 99·훅 28). [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 스킬 머리말이 동작을 나눈다: `argument-hint`(사람이 `/플러그인:스킬`로 부름), `user-invocable: false`(Claude가 참고하는 배경 지식), `allowed-tools`(자기 스크립트를 확인 없이 실행), `disable-model-invocation: true`(사람만 부름). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 가장 중요한 주의점: 플러그인 하나가 원격 MCP 서버 수십 개나 훅 수십 개를 들여올 수 있다. 켜기 전에 `validate`의 `Hosts:` 줄과 훅 목록을 보고, 프로필 대신 필요한 스킬만 고른다([[cautions]]의 큰 하네스 판단 패턴, [[cautions-medium]] 62·108번). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 플러그인과 Skills over MCP의 경계: 플러그인은 스킬·훅·서브에이전트·`.mcp.json`을 설치 묶음으로 내고, Skills over MCP는 서버가 자기 사용법 스킬만 같이 낸다(훅·권한 필드는 오지 않음, Claude Code는 서버 스킬의 `hooks`·`allowed-tools`를 무시, 문서). MCP Skills WG 헌장은 "Plugin/bundle packaging"을 범위 밖으로 둔다. 훅이 핵심인 도구는 플러그인이 계속 필요하다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 2026-12-04 스킬 묶음: 레포 하나를 마켓 하나의 여러 플러그인으로 나누는 예([[anthropic-skills]] `"source": "./"`, `"strict": false`, 플러그인 5개), 스킬 한 줄짜리 플러그인([[karpathy-skills]]), 훅을 일부러 안 거는 플러그인([[addyosmani-agent-skills]], Codex 쪽 [[superpowers]] `"hooks": {}`)이 더해졌다. skills CLI로 스킬만 복사하면 훅·명령·페르소나·부트스트랩이 빠지고, [[gstack]]처럼 스킬이 설치 경로의 도구를 부르면 아예 동작하지 않는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 2026-12-04 [[claude-plugins-official]](Claude Code 기본 마켓): `marketplace.json`에 316항목(레포 안 55, 외부 261, 외부는 `xcode` 하나 빼고 커밋 SHA 고정), 마켓 항목 `name`은 바꿀 수 없는 slug라 이름 변경은 `renames` 맵으로 옮긴다. 플러그인 하나에 명령·에이전트·스킬·훅·LSP 설정이 함께 오고, 외부 항목만 Claude 정책 스캔을 받는다. 마크다운만 든 플러그인([[emilkowalski-skills]], 이름·설명·아이콘만)과 레포의 스킬 폴더를 통째로 가리키는 플러그인([[ui-ux-pro-max]] `"skills": "./.claude/skills/"`)도 더해졌다. 세부는 Official marketplace. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

다른 섹션: Official marketplace, Manifest and layout, Skill frontmatter, Measuring without installing, Codex and other hosts, What a plugin can't ship, Plugins and Skills over MCP, Security, Related.

## Official marketplace

- [[claude-plugins-official]] `marketplace.json`(190,756바이트): 316항목, 레포 안 55(`plugins` 41, `external_plugins` 14) + 외부 261(`url` 162, `git-subdir` 98, `command` 1). 외부는 `xcode` 빼고 SHA 고정. 항목 키는 name, description, source, category(302), homepage(300), author(234), displayName(15), version(14), strict(13), lspServers(12), skills(3), tags(3). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 마켓 항목 `name`은 바꿀 수 없는 slug이고, 이름 변경은 최상위 `renames` 맵(12개)으로 자동 이전한다. 보이는 이름만 바꾸려면 `displayName`을 쓴다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 스킬만 있는 외부 레포는 마켓 항목에서 `"strict": false` + `"skills": ["./skill-a", …]`로 스킬을 지정하고, Claude Code에는 `<plugin>:<skill>`로 등록된다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- LSP 플러그인은 `plugin.json`의 `lspServers.<이름>`(command, args, extensionToLanguage)만 있는 폴더다(공식 12개). 서버 바이너리는 사용자가 깔고, `typescript-lsp` README의 전역 설치는 지금 TypeScript 7을 깔아 서버가 뜨지 않았다([[cautions-low-2]] 346번). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 외부 플러그인 제출은 claude.ai/directory/manage로 옮겨졌고(README), 레포는 쓰기 권한 없는 PR을 자동으로 닫는다(`close-external-prs.yml`). 외부 항목만 (plugin, sha)당 한 번 Claude 정책 스캔(`scan-plugins.yml`, `.github/policy/prompt.md`)을 받는다: 프로젝트 관련성 조건 없이 도는 UserPromptSubmit·PreToolUse·PostToolUse 훅은 불합격(`has_broad_scope_hooks=true`), 밝히지 않은 기본 켜짐 텔레메트리 불합격, 자격 증명을 다른 서비스로 보내면 위반. 레포 안 Anthropic 플러그인은 형식·라이선스 검사만 받아, 모든 프로젝트에서 조건 없이 도는 `security-guidance`·`hookify` 훅은 스캔 대상이 아니다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 다른 마켓 모양: [[taste-skill]]은 Claude Code 플러그인(`taste-skill@taste-skill`)과 Codex 플러그인을 함께 내고, [[emilkowalski-skills]] 플러그인(`emil@emilkowalski`)은 `plugin.json`에 훅·MCP 없이 이름·설명·아이콘만 둔다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]

## Manifest and layout

- 마켓플레이스: 루트 `.claude-plugin/marketplace.json`의 `plugins[]` 항목 source는 레포 안 폴더 문자열, `{"source": "url", url, sha}`, `{"source": "git-subdir", url, path, ref, sha}` 세 가지다. knowledge-work-plugins는 외부 101개를 SHA로 고정해 123개를 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `commands/*.md`는 옛 형식이다. `create-cowork-plugin` 스킬은 새 플러그인을 `skills/*/SKILL.md`로 쓰라고 하고, Cowork UI와 `claude plugin details`는 commands와 skills를 하나의 Skills로 다룬다([[cowork]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `~~category` 자리표시자 + `CONNECTORS.md` 대응표로 스킬 본문에서 도구 이름을 떼어 낸다(17개 플러그인). 스킬은 `~~project tracker`처럼 범주로 부르고 CONNECTORS.md가 범주 → 포함 서버 → 다른 선택지를 둔다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `.mcp.json` 원격 서버: 22개 합계 http 185 + stdio 1. `"url": ""`인 서버는 이름이 커넥터 디렉터리 항목과 같으면 연결되고, `oauth`(`clientId`, `callbackPort`)는 Slack에만 있다([[mcp]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 예제 팀 플러그인(해 봄): `fe-team-marketplace/.claude-plugin/marketplace.json` + `plugins/fe-team/`(plugin.json, `.mcp.json`에 stdio [[chrome-devtools-mcp]], 명령형 `screen-compare`와 `user-invocable: false` `component-rules` 스킬)이 `validate`를 통과했고 Always-on ~93 토큰이었다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 스크립트를 품은 플러그인: [[floorplan]]은 SKILL.md 27KB + references 4개 + 의존성 없는 Node 스크립트 8개, 훅·MCP 서버 없음. [[ecc]] 훅 28개는 모두 `node -e` 인라인 부트스트랩으로 설치 위치를 찾아 `scripts/hooks/`를 부른다. [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 레포 하나를 여러 플러그인으로: [[anthropic-skills]] `marketplace.json`은 플러그인 항목마다 `"source": "./"`, `"strict": false`, `skills: ["./skills/xlsx", …]`로 같은 레포의 스킬을 나눠 담는다(`document-skills` 4, `example-skills` 12, `claude-api`·`academy-guide`·`discernment-nudge` 각 1). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 한 줄짜리 플러그인: [[karpathy-skills]] `plugin.json`은 `"skills": ["./skills/karpathy-guidelines"]`뿐이라 플러그인 설치가 스킬 설치와 같다. [[mattpocock-skills]] `.claude-plugin/plugin.json`에는 승격된 27개만 들어가고 `misc/`·`in-progress/`는 빠진다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 훅을 일부러 안 거는 매니페스트: [[superpowers]] `.codex-plugin/plugin.json`의 `"hooks": {}`는 `hooks/hooks.json` 자동 탐색을 막는 빈 객체다(필드가 없거나 `[]`면 다시 자동 탐색). [[addyosmani-agent-skills]] `hooks/session-start.sh`는 주석 "Not wired by the plugin"대로 매니페스트에 연결돼 있지 않다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 훅의 `if` 필드(`"if": "Bash(git*commit*)"`)로 도구 호출 내용에 따라 훅을 거르고, `asyncRewake`·`rewakeMessage`·`rewakeSummary`로 백그라운드 훅 결과를 Claude에게 다시 넣는다([[claude-plugins-official]] security-guidance `hooks.json`). 훅 출력 `metrics`(숫자)는 Claude Code 사용 통계로 갈 수 있다([[claude-code]]). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 스킬 폴더를 그대로 플러그인으로: vercel/next.js는 루트 `.claude-plugin/marketplace.json`(마켓 `nextjs`)이 `./skills`를 가리키고 `skills/.claude-plugin/plugin.json`(`nextjs` 0.1.0, MIT)이 `"skills": ["./"]`로 폴더 안 스킬을 쓴다. 외부 카탈로그는 `git-subdir` `path: "skills"`로 sparse clone한다(PR #95907). skills CLI로 받으면 `plugin.json`만 빠진다. `/plugin install`은 하지 않았다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- `plugin.json` 없는 마켓: vuejs-ai/skills는 `marketplace.json`만 두어, 열린 이슈 #47대로 `/plugin install vue-skills-bundle@vue-skills` 뒤 `/skills`에 스킬이 안 보일 수 있다(설치는 안 함). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬만 옮기면 빠지는 것: Expo 플러그인(`expo@claude-plugins-official`)은 스킬 23개와 원격 MCP `https://mcp.expo.dev/mcp` 등록을 함께 주는데, skills CLI로 스킬만 깔면 MCP 설정이 따라오지 않는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 레포 루트가 곧 플러그인: agent-browser `.claude-plugin/marketplace.json`은 마켓 `agent-browser`, 플러그인 `agent-browser`(source `./`, `strict: false`, `skills: ["./skills/agent-browser"]`)이고, 루트 `.claude`는 `.agents`로의 심볼릭 링크라 기여자용 `technical-writer` 스킬이 skills CLI `--skill` 설치 때 함께 보인다("Found 2 skills"). 설치본은 3,306B 스텁이고 안내서는 CLI가 낸다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 플러그인 루트 `workflows/*.js`(동적 워크플로)는 `meta.name`으로 `/<plugin>:<name>`이 되고 서브에이전트 모델(sonnet·opus)을 코드에서 지정한다. 스킬 안의 `workflows/`(산문 절차)와 이름이 같아 헷갈린다고 [[trailofbits-skills]] AGENTS.md가 적는다(코드·문서 기준, 동적 워크플로는 실행 안 함). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 언어판 스킬: [[planning-with-files]]는 아랍어·독일어·스페인어·중국어 간체·번체 번역 SKILL.md(15~21KB)를 따로 두고 상태 값만 영어로 남긴다. 플러그인 경로는 `skills/*/SKILL.md`만 읽어 영어판 하나만 등록해 세션마다 설명 다섯 개가 붙지 않게 했다(문서 기준). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

## Skill frontmatter

- [[knowledge-work-plugins]] 최상위 SKILL.md 225개의 머리말: `name`·`description` 225, `argument-hint` 74, `allowed-tools` 44(small-business), `user-invocable` 30(false 27, true 3), `triggers` 19(zoom-plugin), `compatibility` 4, `version` 2. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[floorplan]] SKILL.md `allowed-tools`는 자기 스크립트 8개(`node ${CLAUDE_SKILL_DIR}/scripts/<name>.mjs *`)를 확인 없이 실행하도록 미리 허용한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[elephant-goldfish-model]] 스킬 8개는 모두 `disable-model-invocation: true`다. 문서에 따르면 Claude Code의 Skill 도구가 이런 스킬을 거부해서 하위 스킬은 SKILL.md를 읽고 같은 대화에서 따르게 한다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 서브에이전트 어댑터 머리말: EGM `.claude-plugin/agents/`는 `tools: [Read, Grep, Glob]`, `model: inherit`, `omitClaudeMd: true`(문서상 Claude Code 2.1.271 이상)를 쓴다. [[ecc]] 에이전트 72개는 모두 `tools`와 `model`을 적었다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 이식 가능한 앞머리 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`다(Claude Code 문서, [[anthropic-skills]] skill-creator `quick_validate.py`의 `ALLOWED_PROPERTIES`). API·claude.ai는 이름에 `anthropic`/`claude`를 막고 설명을 1,024자로 제한한다. 위의 `argument-hint`, `user-invocable`, `disable-model-invocation`은 이 목록 밖의 Claude Code 키다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[mattpocock-skills]] user-invoked 스킬 16개는 `disable-model-invocation: true`와 Codex `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`를 함께 쓴다. user-invoked 스킬은 model-invoked 스킬만 Skill 도구로 부를 수 있어 `grill-me`(157바이트)는 `Call the Skill tool with "grilling".` 한 줄이다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Measuring without installing

- `--plugin-dir`은 전역 옵션이라 `details` 뒤에 쓰면 `error: unknown option '--plugin-dir'`이다. Claude Code 2.1.333, 가짜 HOME으로 실행했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- Always-on 토큰(`details`, MCP 도구 스키마를 뺀 추정치): apollo ~133부터 small-business ~8,847까지. engineering ~695, design ~495, sales ~3,286. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `validate` 경고: 플러그인 루트의 `CLAUDE.md`는 "not loaded as project context", 마켓플레이스 항목 version과 plugin.json version이 다르면 plugin.json이 이긴다. 디렉터리 제출 점검은 `ICON_MISSING`, `PRIVACY_URL_MISSING`, `README_MISSING`, `LICENSE_MISSING`, "Hosts not declared: list what these parts reach under \"network.hosts\" in plugin.json". [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `claude plugin --help`에는 `configure`, `details`, `eval`, `init`, `tag`, `prune`, `restore-set-aside` 등이 있고 `init`은 `~/.claude/skills/<name>/`에 스캐폴드한다(실행 안 함). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 하네스 자체 설치기의 계획 보기: [[ecc]] `ecc install … --dry-run [--json]`은 작업 종류 `copy-file`과 `update-claude-settings`(전략 `merge-hook-ids`)를 보여 주고 파일을 쓰지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 받은 코드 확인: [[floorplan]] `node tools/checksums.mjs --check .`(`all 61 files are identical`), `node --test tests/supply-chain.test.mjs`(9개 통과). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) CI에서 `claude plugin validate --strict`와 `details`의 Always-on 값으로 팀 플러그인 형식과 토큰 예산을 지킨다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `claude plugin validate`(2.1.335, 가짜 HOME): 플러그인 하나 0.11~0.13초, 마켓 루트 316항목 0.92초(경고 23개). 디렉터리 검사 `ICON_MISSING`(512~2048px PNG, 첫 제출 때만 아이콘으로 쓰임), 서드파티 예약 이름(`claude-`·`anthropic-`·`anthropics-`·`cc-plugin-` 접두, `official`을 claude·anthropic 옆에), 훅·LSP 플러그인에 `Hosts not declared: list what these parts reach under "network.hosts" in plugin.json`, 끝 줄 "The directory also runs a safety scan and a policy review that this command does not." 레포 안 Anthropic 플러그인을 폴더 하나로 검사하면 예약 이름으로 실패하고(`claude-md-management`) 마켓 루트로 검사해야 통과한다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Codex and other hosts

- [[floorplan]]: `codex plugin marketplace add haydenschmitty/floorplan` + `codex plugin add floorplan@floorplan`(실행 안 함). Claude Code는 `claude plugin install floorplan@floorplan`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[elephant-goldfish-model]]: Claude Code `claude plugin install egm@egm`, Codex `codex plugin add egm@egm`, Antigravity `agy plugin install https://github.com/google/elephant-goldfish-model`(실행 안 함). 문서에 따르면 Codex용으로는 이름 붙은 페르소나를 싣지 않고 general-purpose 서브에이전트가 페르소나 파일을 읽는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[ecc]] README는 Claude Code에서 가장 잘 되고 Codex·Qoder는 네이티브 플러그인이 있으며 나머지는 "capability-limited adapters"라고 적는다(어댑터 폴더 22개). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- Cowork는 claude.com/plugins에서 설치하고 `.plugin` zip 파일을 받는다(문서, [[cowork]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

다른 도구의 마켓플레이스 설치 명령(understand-anything, chrome-devtools-mcp, qmd, fast-anything, ponytail, plannotator, hallmark, agentmemory)은 [[claude-code]]의 Plugins and skills에 모여 있다.
- [[trailofbits-skills]]의 `.claude-plugin/marketplace.json`은 Claude Code와 Codex(`codex plugin marketplace add trailofbits/skills`)가 함께 쓰고, ChatGPT 워크스페이스 가져오기는 스킬마다 `agents/openai.yaml`의 `interface.display_name`·`short_description`을 요구한다(README 기준, 실행 안 함). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## What a plugin can't ship

- [[ecc]] 문서에 따르면 플러그인은 스킬·에이전트·명령·훅을 넣지만 규칙은 배포하지 못해 `rules/common`과 쓰는 언어 하나를 `~/.claude/rules/ecc/`에 직접 복사하라고 한다. 같은 하네스에 플러그인과 수동 설치를 겹치면 훅이 두 번 돌 수 있다고도 적는다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[elephant-goldfish-model]] 문서에 따르면 스킬만 복사하는 설치는 실행 중 `agents/`·`resources/`를 못 읽어 깨진다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 플러그인 루트의 `CLAUDE.md`는 로드되지 않으니 스킬로 옮기라고 `validate`가 권한다([[agents-md]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 반대로 skills CLI가 플러그인을 다 옮기지 못한다: [[superpowers]]는 부트스트랩 훅, [[addyosmani-agent-skills]]는 명령 10개·리뷰 페르소나 5개·훅이 빠지고, [[gstack]]은 `--list`가 라우터 하나만 찾는다(`Found 1 skill`, 본문이 설치 경로의 `bin/` 도구 216개를 부름). [[ponytail]]에 이어 "스킬만 복사 ≠ 플러그인" 사례다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

## Plugins and Skills over MCP

- 플러그인은 스킬·훅·서브에이전트·`.mcp.json`을 설치 묶음으로 낸다. Skills over MCP는 서버가 자기 사용법 스킬만 같이 내고(SEP-2640), 훅·권한 필드는 오지 않는다. MCP Skills WG 헌장은 "Plugin/bundle packaging"을 범위 밖으로 둔다. 훅이 핵심인 도구는 플러그인이 계속 필요하다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 스킬 폴더에 `.claude-plugin/plugin.json`을 두면 `<name>@skills-dir` 플러그인으로 자기 MCP 서버·훅·에이전트를 가져온다(Claude Code 문서, 변경 기록 2.1.282에 이미 등장). Skills over MCP와 이름이 비슷한 이웃 개념이다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 방향이 반대인 두 예: [[knowledge-work-plugins]]는 `~~category` 자리표시자와 `CONNECTORS.md`로 스킬과 서버를 떼어 놓고, Skills over MCP는 스킬을 그 서버에 붙인다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- (아이디어) [[agentmemory]]의 스킬 17개는 서버 스킬로 옮길 수 있지만 훅 12개는 MCP로 오지 않아 플러그인이 계속 필요하다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Security

- 역할 플러그인 하나가 원격 MCP 서버를 수십 개 등록하고, 문서에 따르면 영업 스킬은 메일 발송·CRM 수정을 커넥터의 allow·ask·block 설정에 맡긴다. 순위는 [[cautions-medium]] 62번. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (추정) `allowed-tools`로 미리 허용한 스크립트는 플러그인 업데이트로 바뀌어도 확인 없이 돈다. 업데이트 전 체크섬으로 확인한다([[cautions-low]] 235번). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 하네스 묶음의 프로필 설치는 `~/.claude`에 파일 수백 개와 `settings.json` 훅 28개를 넣는다(dry-run, [[cautions-medium]] 108번). 설정 정적 검사기 [[agentshield]]의 등급만으로는 안전을 판단하지 못한다([[cautions-medium]] 68번). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 마크다운만 든 플러그인도 리뷰어 격리는 호스트 설정에 달려 있다: 어댑터 없이 일반 서브에이전트로 돌리면 프로젝트 지침 파일이 들어가고 쓰기 도구가 막히지 않았다([[cautions-medium]] 63번). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]

## Related

- [[knowledge-work-plugins]] — 역할별 플러그인 22개, 형식의 공식 예와 설치 없는 검사.
- [[floorplan]] — 스킬 하나짜리 Claude Code·Codex 플러그인, `allowed-tools`, 체크섬.
- [[elephant-goldfish-model]] — 마크다운만 든 플러그인, `disable-model-invocation`, `omitClaudeMd`.
- [[ecc]] — 스킬 328·훅 28짜리 하네스 묶음, dry-run 설치 계획.
- [[agent-skills]] — 도구별 스킬 설치 위치와 스킬 효과 재기.
- [[claude-code]] — 플러그인 설치·검사 명령과 다른 도구의 마켓플레이스 명령 모음.
- [[codex]] — `.codex-plugin/`과 Codex 마켓플레이스 명령.
- [[cowork]] — 같은 플러그인을 쓰는 데스크톱 앱 모드.
- [[mcp]] — 플러그인의 `.mcp.json`이 등록하는 서버.
- [[cautions]] — 큰 하네스를 깔기 전에 판단하는 패턴.
- [[skills-over-mcp]] — 서버가 스킬만 같이 보내는 이웃 경로, 훅·권한 필드는 오지 않음.
- [[anthropic-skills]], [[karpathy-skills]], [[mattpocock-skills]], [[superpowers]], [[addyosmani-agent-skills]], [[gstack]] — 2026-12-04 스킬 묶음의 마켓·매니페스트·머리말과 skills CLI로 빠지는 것.
- [[claude-plugins-official]] — Claude Code 기본 마켓의 구조, 외부 제출 경로, 정책 스캔, LSP·훅 플러그인.
- [[trailofbits-skills]] — Claude Code·Codex 겸용 마켓플레이스와 동적 워크플로.
