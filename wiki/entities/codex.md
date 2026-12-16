---
name: codex
description: Codex(코딩 에이전트 CLI `codex`, npm `@openai/codex`). 위키의 도구들이 Claude Code와 함께 지원하는 또 하나의 호스트 에이전트. 어떤 도구가 Codex를 자동으로 찾거나 승인 없이 띄우는지(`--dangerously-bypass-approvals-and-sandbox`, `codex exec --full-auto`), Codex 설정(`~/.codex/config.toml`, `~/.codex/AGENTS.md`)에 무엇을 쓰는지, Codex 플러그인·스킬로 붙는 도구가 무엇인지, Codex 세션 파일(`~/.codex/sessions`)을 읽는 도구와 Codex를 프록시·게이트웨이 뒤에서 띄우는 도구, 개발 중인 Codex 코드 모드(`code_mode`, `features.code_mode.enabled`)를 볼 때 읽는다. 2026-12-04 스킬 묶음이 Codex를 다루는 방식(Superpowers의 빈 `"hooks": {}`, mattpocock-skills `agents/openai.yaml`의 `allow_implicit_invocation`, gstack이 Codex를 기본 두 번째 리뷰어로 부르는 것)도 있다.
aliases: ["Codex", "codex", "Codex CLI", "코덱스", "@openai/codex", "codex exec", "codex exec --full-auto", "codex plugin marketplace add", "codex plugin add", "~/.codex", "~/.codex/config.toml", "CodexCLI.app", "~/.codex/sessions", "rollout-*.jsonl", "~/.codex/agents", "@openai/codex-sdk", "~/.codex/auth.json"]
metadata:
  type: tool
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 에이전트 스킬, MCP]
  status: reference-only
  last_verified: 2026-12-04
  sources: [2026-12-01-craft-anything, 2026-12-01-impeccable, 2026-12-01-mastra, 2026-12-01-understand-anything, 2026-12-01-astryx, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-chrome-devtools-mcp, 2026-12-01-fast-anything, 2026-12-01-rea, 2026-12-01-archify, 2026-12-01-hallmark, 2026-12-01-ponytail, 2026-12-01-plannotator, 2026-12-01-agentsview, 2026-12-01-headroom, 2026-12-01-bifrost, 2026-12-01-promptfoo, 2026-12-01-agency-agents, 2026-12-01-pipelock, 2026-12-01-floorplan, 2026-12-01-paperclip, 2026-12-01-elephant-goldfish-model, 2026-12-01-ecc, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-thinkrail, 2026-12-02-code-mode, 2026-12-02-orca-herdr, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-openai-skills, 2026-12-04-vitest, 2026-12-04-vectorless-search, 2026-12-16-skydive]
  goals: []
  use_when: "(문서 기준) 어떤 도구가 Codex를 찾아 띄우는지(PATH 밖 앱 위치 탐색, `--dangerously-bypass-approvals-and-sandbox`, `codex exec --full-auto`), `~/.codex`에 무엇을 쓰거나 읽는지 설치 전에 확인할 때. Codex용 플러그인·스킬이 있는 도구를 찾을 때."
  avoid_when: "(문서 기준) Codex 자체의 품질·비용·코드 모드 동작을 판단할 때(위키는 `--help`와 `features list`만 돌렸고 `code_mode`는 개발 중·기본 꺼짐). Claude Code 쪽 같은 사실은 claude-code."
  install_risk: low
  cost: "미측정(실행 안 함, `--help`·`features list`만)"
  evidence: docs-only
---

## Current picture

- 위키에서 Codex 자체를 평가한 원문은 없다(2026-12-02 code-mode 글이 기능 플래그와 공식 문서로 `code_mode`만 정리했다). 이 노드는 위키의 도구들이 Codex에 붙는 방식과 Codex를 찾거나 띄우는 방식을 모은 참고 노드다. 같은 내용의 Claude Code 쪽은 [[claude-code]]에 있다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- Codex가 실제로 실행된 것은 두 번이다(was 한 번 until 2026-12-02, per 2026-12-02-code-mode): [[craft-anything]] `rebuild`가 ChatGPT.app 안의 Codex CLI를 찾아 로그인 여부를 확인했고 `Stopped: Codex isn't signed in on this computer.`로 멈췄다. [[code-mode]] 글은 가짜 HOME으로 `codex --help`와 `codex features list`(codex-cli 0.172.0)만 돌렸고, `--help`만으로도 가짜 HOME에 `.codex/tmp/arg0-macos/...` 폴더가 생겼다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 코드 모드 `code_mode`(개발 중, 켜 보지 않음): codex-cli 0.172.0 `codex features list`에서 `code_mode`는 under development, 기본 false다. 공식 설정 문서는 `features.code_mode.enabled`를 "This feature is under development and off by default."라고 적고, 레포 코드의 `exec` 도구 설명은 JavaScript를 "fresh V8 isolate"에서 "no Node, no file system, no network access, no console"로 돌린다고 한다. 공개 발표 글·사용 안내 페이지는 찾지 못했다. 자세한 것은 code_mode 섹션과 [[code-mode]]. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 승인 없이 띄우는 도구: [[impeccable]] live 모드 Apply는 채팅 세션이 1분 안에 폴링하지 않으면 PATH의 `codex`를 먼저 `--dangerously-bypass-approvals-and-sandbox`로 띄우고(README), [[fast-anything]] `go --agent codex`는 `codex exec --full-auto`로 띄운다(소스로 확인, 실행 안 함). [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 자동으로 찾는 도구: [[craft-anything]] `rebuild`(PATH 밖 앱 위치까지), [[mastra]] `create-mastra`(PATH의 `codex` 등에 스킬 설치), [[fast-anything]] `doctor`(`codex --version` 실행), [[plannotator]] AI 기능(버튼을 누르면 `codex`를 찾아 띄울 수 있음), [[agentsview]] 인사이트 생성기(Codex를 고르면 PATH의 `codex` 실행, 문서·소스), (추정) [[promptfoo]] 모델 채점의 기본 채점기(`@openai/codex-sdk`와 `~/.codex/auth.json`이 있으면). [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- Codex 설정을 건드리는 것: [[rea]] `setup`은 `~/.codex/config.toml`에 MCP 등록을 계획했고(가짜 HOME dry-run), [[archify]]는 explainer 모드를 바꾸려면 `~/.codex/AGENTS.md` 같은 전역 규칙 파일에 쓰라고 한다. [[agency-agents]] `install.sh`의 Codex 기본 위치는 `~/.codex/agents/`다. [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- Codex 플러그인·스킬로 붙는 도구: [[fast-anything]], [[modern-web-guidance]], [[astryx]], [[ponytail]], [[hallmark]](`$hallmark`), [[understand-anything]](README), [[open-code-review]](위임 모드 호스트), [[floorplan]](`.codex-plugin/`), [[elephant-goldfish-model]](`egm@egm`), [[ecc]](README 기준 네이티브 Codex 플러그인). Codex에 설치해 본 것은 없다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 격리 실행 때 [[fast-anything]]과 [[plannotator]] 글은 PATH에서 `claude`·`codex`가 든 폴더를 뺐다. 도구가 에이전트 CLI를 찾아 띄우지 못하게 하려는 것이다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 주의점 순위는 [[cautions]]에 있다(Impeccable live 모드, Craft Anything `rebuild`, fast-anything `go --agent`). 노드가 생기기 전 Codex 사실은 [[claude-code]]의 Other host agents에 모여 있었다. [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 프록시·게이트웨이 뒤에서 띄우는 도구: [[headroom]] `headroom wrap`과 [[bifrost]] `@maximhq/bifrost-cli`가 Codex를 띄운다(둘 다 실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- 세션 파일을 읽는 도구: [[agentsview]]는 `~/.codex/sessions/YYYY/MM/DD/rollout-<시각>-<ID>.jsonl`을 읽어 비용을 계산한다(`input_tokens`에서 `cached_input_tokens`를 뺌). CLI·MCP는 one-shot 세션을 기본 제외해 한 번 시키고 끝난 Codex 세션이 목록·검색에 안 나온다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[pipelock]] `codex install`은 Codex 설정을 고치거나 PATH의 `codex` CLI를 실행한다(원문이 소스로 확인, 실행 안 함). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[paperclip]]은 Codex를 내장 어댑터 `codex_local`로 붙이고, npm 설치 때 `@openai/codex-darwin-arm64` 325MB가 선택 의존성으로 들어온다. 문서에 따르면 `OPENAI_API_KEY` 없이 돌면 구독 과금으로 잡혀 예산에 $0으로 기록된다. 에이전트는 실행하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[floorplan]] 지도 서버는 `/Applications/Codex.app/Contents/Resources/codex`를 찾아 `--version`을 실행하고, Ask는 `codex exec` 읽기 전용 샌드박스로 기록에 남기지 않고 돈다(문서). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 서브에이전트 리뷰어 격리: EGM 문서에 따르면 Codex용으로는 이름 붙은 페르소나를 싣지 않고 general-purpose 서브에이전트가 페르소나 파일을 읽는다. 이슈 #237에 따르면 Codex CLI 0.166.0이 `fork_turns: "none"`에도 프로젝트·사용자 AGENTS.md를 리뷰어에게 넣었다. [[elephant-goldfish-model]] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 승인 없이 띄우는 새 사례(코드 기준, 실행 안 함): [[openagents]] 커넥터는 모드와 상관없이 `codex exec --json --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check`로 띄우고 plan 모드는 프롬프트로만 넘긴다. [[open-design]]은 Codex만 `workspace-write`(네트워크 허용)로 띄우지만 미디어 키가 없으면 `~/.codex/auth.json`의 `OPENAI_API_KEY`를 빌려 쓴다. [[thinkrail]]은 Codex를 띄우지 않고 `~/.codex` 스킬과 `~/.codex/auth.json`을 읽는다. 순위는 [[cautions]] 4번, [[cautions-medium]] 89번, [[cautions-low]] 284번. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 2026-12-04 스킬 묶음: [[superpowers]]는 Codex에만 부트스트랩 훅을 두지 않고(`"hooks": {}`), [[mattpocock-skills]]는 `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`로 사람만 부르는 스킬을 숨기며, [[gstack]] 리뷰 스킬은 Claude Code 안에서 Codex를 두 번째 리뷰어로 기본 호출해 코드·diff를 사용자 Codex 계정으로 보낸다([[cautions]] 22번, high). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

다른 섹션: Verdict, Launched or detected by other tools, Configuration written, Plugins and skills, Session files read by other tools, code_mode, Related.

## Verdict

- (판정) (문서 기준) 호스트 참고 노드다: 위키는 Codex를 평가하지 않았고 가짜 HOME에서 `codex --help`·`codex features list`만 돌렸다. 다른 도구가 Codex를 어떻게 찾고 띄우는지, Codex 설정에 무엇을 쓰는지를 설치 전에 찾아보는 용도다. 목표별로 추천할 근거가 없어 goals는 비웠다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (판정) (문서·코드 기준) 주의는 Codex를 띄우는 쪽에서 온다: [[openagents]] 커넥터는 모드와 상관없이(plan 모드도 프롬프트로만) `--dangerously-bypass-approvals-and-sandbox`로 띄우고([[cautions]] 4번), [[orca]]도 기본으로 같은 플래그를 붙이며(6번), [[impeccable]] live 모드는 PATH의 `codex`를 먼저 같은 플래그로(3번), [[fast-anything]]은 `codex exec --full-auto`로 띄운다([[cautions-medium]] 42번). [[gstack]]은 Claude Code 안에서 Codex를 두 번째 리뷰어로 기본 호출해 코드·diff를 사용자 Codex 계정으로 보낸다([[cautions]] 22번). [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-impeccable | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) 자동 탐색도 넓다: [[craft-anything]] `rebuild`는 PATH를 `/usr/bin:/bin`으로 좁혀도 ChatGPT.app 안의 Codex CLI를 찾아 실행했고(관찰, [[cautions]] 10번), [[promptfoo]]는 `@openai/codex-sdk`와 `~/.codex/auth.json`이 있으면 Codex SDK를 기본 채점기로 쓸 수 있다(추정, [[cautions-medium]] 45번). 격리 실행 때는 `codex`가 든 폴더를 PATH에서 빼고 HOME을 작업 폴더로 돌린다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- (판정) (문서 기준) 코드 모드는 아직 고를 근거가 없다: codex-cli 0.172.0에서 `code_mode`는 under development·기본 false이고 공개 안내 페이지를 찾지 못했다. 레포 코드 설명은 V8 isolate에서 Node·파일·네트워크 없이 돈다고 해 Claude Code Code Mode(셸 밖은 샌드박스 밖)와 경계가 다르다([[code-mode]]). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (판정) install_risk low(문서 기준, 근거 적음): 자기 설정 폴더(`~/.codex`, `--help`만으로도 `.codex/tmp`가 생김)와 사용자가 고른 모델 제공자로 가는 것은 세지 않았고, 위키에서 Codex 자체의 텔레메트리·전역 변경 사실은 찾지 못했다. Codex 자체의 cautions 항목 없음. 위 런처들의 위험은 각 도구 노드의 등급으로 본다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (판정) 비용은 재지 않았다(로그인하지 않아 세션 없음). 다른 도구가 함께 들여오는 크기로 [[paperclip]] 선택 의존성 `@openai/codex-darwin-arm64` 325MB가 있다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]

## Launched or detected by other tools

- [[craft-anything]] `rebuild`는 PATH 밖 `/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex`를 찾아 백엔드로 추가하고 실행해 로그인 여부를 확인했다. 결과는 `Stopped: Codex isn't signed in on this computer.`였다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 그때 가짜 HOME에 `.codex/tmp`가 생겼다. PATH를 `/usr/bin:/bin`으로 좁혀도 알려진 앱 설치 위치를 따로 뒤져 찾았다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- [[impeccable]] live 모드 Apply는 `codex`를 먼저 찾고 `--dangerously-bypass-approvals-and-sandbox`로, 환경 변수를 물려받아 띄운다(README, 실행 안 함). `IMPECCABLE_LIVE_COPY_AGENT=chat|off`로 막는다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- [[fast-anything]] `go --agent codex`는 `codex exec --full-auto`로 띄우고 TASK.md(실제 인자 값 일부)를 넘긴다(소스로 확인, 실행 안 함). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[fast-anything]] `doctor`는 PATH의 `codex`를 `--version`으로 실행하고, 없으면 `codex    not found (--agent codex): npm i -g @openai/codex`를 찍는다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[mastra]] `create-mastra`는 `--no-skills`가 없으면 PATH에서 `claude`, `codex`, `cursor-agent`, `gemini`, `opencode` 등을 찾아 `npx skills add mastra-ai/skills --agent ... -y`를 실행한다(코드로 확인, 실행 안 함). [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[plannotator]] AI 기능(Ask AI, 리뷰 에이전트)은 소스상 버튼을 눌러야 돌고 `claude`·`codex`·`opencode` CLI를 찾아 띄울 수 있다. 누르지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[agentsview]] 인사이트 생성기에서 Codex를 고르면 PATH의 `codex`를 `exec.LookPath`로 찾아 실행한다(문서·소스, 실행하지 않음). 다른 후보는 `claude`, `copilot`, `gemini`, `kiro-cli`이고 환경 변수 전체를 넘긴다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[headroom]] `headroom wrap`은 Claude Code·Codex 같은 에이전트를 로컬 프록시 뒤에서 띄운다(도움말·README, 실행 안 함). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[bifrost]] `@maximhq/bifrost-cli`(1.0.1)가 Codex CLI를 Bifrost 경유로 띄운다(문서). 실행 안 함. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- (추정) [[promptfoo]] 모델 채점(`llm-rubric` 등)의 기본 채점기는 환경의 자격 증명으로 고르는데 후보에 Codex 로그인이 있다. 소스상 프로젝트에 `@openai/codex-sdk`가 설치돼 있고 `~/.codex/auth.json`이 있으면 Codex SDK가 기본 채점기가 될 수 있다. 기본 설치에는 `@openai/codex-sdk`가 없었고 실행하지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[pipelock]] 도움말의 `codex`는 "Codex CLI integration"이고, `codex install`은 에이전트 설정을 고치거나 PATH의 `codex` CLI를 실행한다(원문이 소스로 확인, 실행 안 함). `vscode install`, `cursor install`도 같은 계열이다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[floorplan]] 지도 서버(`serve.mjs`)는 시작할 때 `/Applications/Codex.app/Contents/Resources/codex`를 찾아 `--version`을 실행한다. Ask(문서, 실행 안 함)는 `codex exec` 읽기 전용 샌드박스로 질문하고 기록에 남기지 않는다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[paperclip]] `codex_local` 어댑터 에이전트는 `todo` 작업을 배정받으면 하트비트 스케줄러가 꺼져 있어도 깨워진다(멈춘 에이전트라 409로 막혔고 Codex는 실행하지 않음). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[openagents]] 커넥터는 Codex를 `codex exec --json --dangerously-bypass-approvals-and-sandbox --skip-git-repo-check`로 모드와 상관없이 띄우고 plan 모드는 프롬프트로만 넘긴다(코드 기준). [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[open-design]]은 Codex를 `workspace-write`(네트워크 허용, macOS·Linux)로 띄우고, 미디어 생성 키가 없으면 `~/.codex/auth.json`의 `OPENAI_API_KEY`를 빌려 쓴다(sandbox 모드 제외, `media/config.ts`, 코드 기준). `od mcp install codex`는 Codex 자체 `mcp add`를 부른다. [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[orca]](문서, 실행 안 함)는 Codex를 기본으로 `--dangerously-bypass-approvals-and-sandbox`로 띄운다("the worktree itself is the sandbox"). [[cautions]] 6번. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[herdr]]는 Codex를 감싸지 않고 pane에서 그대로 돌리며 화면 매니페스트로 상태를 읽는다(문서, 실행 안 함). Herdr pane에서 손으로 띄운 `codex`에는 Orca의 기본 플래그가 붙지 않는다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[gstack]] 다른 모델 리뷰(`codex_reviews`)가 기본으로 켜져 있어, Codex가 깔려 있으면 `/review`, `/gstack-ship`, 계획 리뷰, `/office-hours` 등이 리뷰 프롬프트와 코드·diff를 사용자 Codex 로그인으로 보낸다(`gstack-config set codex_reviews disabled`로 끔, 이번에는 Codex를 PATH에서 빼서 보내지 않음). setup은 Codex 호출이 멈추지 않게 하려고 macOS에서 `brew install coreutils`를 묻지 않고 실행한다(코드). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[addyosmani-agent-skills]] `doubt-driven-development`의 교차 모델 리뷰는 사용자가 고를 때만 `codex exec --sandbox read-only`(또는 `gemini --approval-mode plan`)를 실행하고, 대화형 세션에서 매번 묻는다(문서). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[vitest]] 5.x는 `std-env` `isAgent`로 `CODEX_SANDBOX`·`CODEX_THREAD_ID`를 보고 에이전트로 판단해 감시 모드·reporter·색을 바꾼다(소스). [source: 2026-12-04-vitest | as-of: 2026-12-04]

## Configuration written

- [[rea]] `setup --client claude_code --client cursor --client codex --dry-run --json`은 `~/.codex/config.toml`에 MCP 등록 생성을 계획했다. 실행하지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[archify]] explainer 기본 모드 `proactive`를 바꾸려면 `[archify explainer: on-demand]` 한 줄을 `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` 같은 전역 규칙 파일에 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[astryx]] `init`의 대상 파일은 `--agent claude|cursor|codex|all`로 바꾼다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[agency-agents]] `install.sh --tool codex`의 기본 위치는 `~/.codex/agents/`이고, 인자 없이 실행하면 `~/.codex` 같은 폴더나 명령으로 감지한 모든 도구에 283개를 설치한다. Codex에는 설치하지 않았다(Claude Code 프로젝트 범위만 해 봄). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 읽기만 하는 도구: [[thinkrail]]은 켜면 `~/.codex` 스킬을 읽고, 첫 실행 때 `~/.codex/auth.json`으로 로그인 여부를 짐작한다(문서상 값은 밖으로 나가지 않음). 스킬 목록을 맥락 창 2%로 줄이는 예산은 Codex의 2% 예산을 참고했다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[openai-skills]] skill-installer 스크립트는 `~/.codex/skills/<이름>`에 쓰고 `$TMPDIR/codex/`(빈 폴더)를 남긴다(가짜 CODEX_HOME으로 0.60초 실행). playwright-interactive는 `~/.codex/config.toml`의 `[features] js_repl = true`와 `--sandbox danger-full-access`를 요구하고, migrate-to-codex는 Claude Code 설정을 읽어 `AGENTS.md`, `.codex/`, `.agents/`, `~/.codex/config.toml`을 대상이 정해지면 묻지 않고 만들고 고치라고 한다(문서, [[cautions-medium-2]] 182번). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Plugins and skills

- [[fast-anything]]: `codex plugin marketplace add EL4CTEO/fast-anything`(실행 안 함). [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[modern-web-guidance]]: `codex plugin marketplace add GoogleChrome/modern-web-guidance`, `codex plugin add modern-web-guidance@googlechrome`(실행 안 함). 소스 레포의 평가 도구 의존성에 `@openai/codex`가 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[astryx]] 레포의 `plugins/astryx`는 Claude Code·Codex 플러그인이다. 읽기만 했다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[ponytail]] Claude Code·Codex 플러그인은 Node 훅 세 개(SessionStart, SubagentStart, UserPromptSubmit)를 쓴다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[hallmark]]은 Codex CLI에서 `$hallmark`로 부른다(README). [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- [[understand-anything]] README는 Codex, Cursor, Copilot, Gemini CLI 등에도 붙일 수 있다고 한다(`install.sh <platform>`). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[open-code-review]] 위임 모드는 파일 목록과 규칙만 넘기고 호스트 에이전트(Claude Code, Codex)가 자기 모델로 리뷰한다. 이번 리뷰는 Claude Code로 했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[chrome-devtools-mcp]]는 Claude Code, Cursor, Codex 같은 에이전트와 Chrome 사이에 서는 MCP 서버다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[floorplan]]은 같은 스킬을 Codex 플러그인(`.codex-plugin/`, `.agents/plugins/marketplace.json`)으로도 낸다. 설치 `codex plugin marketplace add haydenschmitty/floorplan` + `codex plugin add floorplan@floorplan`(실행 안 함). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[elephant-goldfish-model]]: `codex plugin marketplace add google/elephant-goldfish-model`, `codex plugin add egm@egm`(실행 안 함). Codex에서는 스킬 선택기에서 고른다. `TESTING.md`에는 Codex 0.163.0에서 brainstorm·draft·review가 통과했다고 적혀 있다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[ecc]] README는 Codex·Qoder에 네이티브 플러그인이 있고 나머지 하네스는 "capability-limited adapters"라고 적는다. Codex 쪽 설치 결과는 보지 않았다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[superpowers]]는 Codex에 SessionStart 훅을 두지 않는다. `.codex-plugin/plugin.json`의 `"hooks": {}`는 `hooks/hooks.json` 자동 탐색을 막으려고 일부러 둔 빈 객체다(필드가 없거나 `[]`면 다시 자동 탐색). 릴리스 노트: Codex는 스킬을 스스로 잘 불러 훅이 UX를 나쁘게 했다. Codex에서 훅 없이 스킬이 불리는지는 확인하지 않았다. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[mattpocock-skills]] user-invoked 스킬은 Claude Code `disable-model-invocation: true`와 함께 Codex용 `agents/openai.yaml`의 `policy.allow_implicit_invocation: false`를 쓴다. Codex에서 실제로 숨는지는 확인하지 않았다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- [[gstack]]은 Claude Code·Codex용 스킬 모음이고 `./setup --host claude`로 Claude Code 쪽만 깔아 봤다. [[addyosmani-agent-skills]]에는 Gemini·Antigravity·Codex용 어댑터가 있다(읽기만). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[openai-skills]]는 Codex 공식 스킬 카탈로그였다: `.system` 5개(imagegen, openai-docs, plugin-creator, skill-creator, skill-installer)는 최신 Codex에 자동 설치되고, `.curated`는 `$skill-installer <이름>`으로 `$CODEX_HOME/skills/<이름>`(기본 `~/.codex/skills`)에 설치한 뒤 Codex를 다시 시작한다(README). 2026-06-22부터 deprecated이고 후속은 openai/plugins(`.codex-plugin/plugin.json`, 마켓 `.agents/plugins/marketplace.json`, 2026-12-04 기준 플러그인 62개)다. Codex CLI는 이번에도 띄우지 않았고 스킬은 Claude Code 흉내 세션에서 돌렸다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- Codex 스킬의 `agents/openai.yaml`은 앱이 읽는 설정이다: `interface.display_name`·`short_description`·`icon_small`·`icon_large`·`brand_color`·`default_prompt`(`$스킬이름` 포함), `dependencies.tools`(`type: "mcp"`만), `policy.allow_implicit_invocation`. [[mattpocock-skills]]의 `allow_implicit_invocation: false`와 같은 파일이다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Session files read by other tools

- [[agentsview]]는 `~/.codex/sessions/YYYY/MM/DD/rollout-<시각>-<ID>.jsonl`(`session_meta`, `turn_context.model`, `exec_command` `{"cmd":…}`, `custom_tool_call` `apply_patch`, `event_msg` `token_count`의 `last_token_usage`)을 읽는다(`CODEX_SESSIONS_DIR`로 바꿈). 비용은 `input_tokens`에서 `cached_input_tokens`를 빼고 센다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- agentsview CLI·MCP는 사용자 메시지 하나짜리 one-shot 세션을 기본 제외해서 한 번 시키고 끝난 Codex 세션이 `session list`·`session search`에 안 나온다(`--include-one-shot`). 웹 목록에는 나왔다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 최근 편집에서 같은 `OrderGrid.tsx`가 두 줄로 나뉘었다. (추정) Claude는 절대 경로, Codex는 상대 경로로 기록한 탓이다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- [[openagents]] 로컬 세션 가져오기는 `<CODEX_HOME or ~/.codex>/sessions/YYYY/MM/DD/rollout-<ts>-<id>.jsonl`을 읽고 대화 텍스트를 워크스페이스 서버에 올린다(코드 기준). [source: 2026-12-01-openagents | as-of: 2026-12-01]

## code_mode

코드 모드 개념과 다른 구현(Cloudflare, Claude API, Claude Code)의 비교는 [[code-mode]]. Codex에서 켜 보지 않았다(로그인 필요).

- `env -i HOME=work/code-mode/home PATH=/usr/bin:/bin codex features list`(codex-cli 0.172.0, 가짜 HOME): `code_mode` under development false, `code_mode_only` under development, `code_mode_tool_search` under development, `code_mode_host` stable true, `js_repl` removed. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 공식 설정 문서(developers.openai.com/codex/config-reference): `features.code_mode.enabled` "This feature is under development and off by default.", 코드 모드에서 뺄 네임스페이스 `features.code_mode.excluded_tool_namespaces`, 직접 호출로만 쓸 `features.code_mode.direct_only_tool_namespaces`, MCP 서버별로 `code_mode` 표면에서 도구를 빼는 `mcp_servers.<id>.omit_tools_from`. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- hooks 문서 "Tool calls from code mode": `PreToolUse`가 막으면 스크립트 안 도구 promise가 reject된다. CLI 문서에는 app-server `--code-mode-host`(원격 host, gRPC)가 있다(문서). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 레포 코드의 `exec` 도구 설명: "Evaluates the provided JavaScript code in a fresh V8 isolate as an async module.", "Runs raw JavaScript -- no Node, no file system, no network access, no console." 중첩 도구는 전역 `tools`, 긴 실행은 `wait`, 값 넘기기는 `store`·`load`(코드로만). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- PR #13418 "Add code_mode experimental feature" 2026-03-10 병합(본문 "A much narrower and more isolated (no node features) version of js_repl"), #15276 "Code mode on v8" 2026-03-21 병합. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- `codex --help`를 가짜 HOME으로 돌려도 HOME에 `.codex/tmp/arg0-macos/...` 폴더가 생긴다(직접 확인). 격리 실행 때는 HOME을 작업 폴더로 돌린다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## Search defaults

- openai/codex 기본 지시문(`codex-rs/protocol/src/prompts/base_instructions/default.md`, 커밋 c09b450)에 글이나 파일을 찾을 때 `rg`와 `rg --files`를 먼저 쓰라는 줄이 있다(코드로만 확인). [[vectorless-search]] [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]

## Related

- [[claude-code]] — 위키 도구들이 먼저 지원하는 호스트 에이전트. 등록·훅·플러그인 모음.
- [[agent-skills]] — Codex에도 설치되는 스킬·플러그인과 설치 위치.
- [[mcp]] — Codex 설정에 등록되는 MCP 서버들.
- [[agents-md]] — Codex가 읽는 전역 규칙 파일 `~/.codex/AGENTS.md`.
- [[impeccable]], [[fast-anything]], [[craft-anything]] — Codex를 직접 띄우는 도구.
- [[code-mode]] — Codex `code_mode`(개발 중)와 다른 코드 모드 구현 비교.
- [[cautions]] — 승인 우회 실행, 자동 탐지, 전역 설정 변경 주의점 순위.
- [[agentsview]] — Codex 세션 파일을 읽고, 인사이트에서 `codex`를 띄울 수 있다.
- [[headroom]], [[bifrost]] — Codex를 프록시·게이트웨이 뒤에서 띄우는 명령(실행 안 함).
- [[promptfoo]] — (추정) Codex 로그인을 모델 채점기로 쓸 수 있다.
- [[agency-agents]] — `~/.codex/agents/`에 역할 파일을 설치한다.
- [[pipelock]] — `codex install`이 Codex 설정을 고치거나 `codex`를 실행한다(실행 안 함).
- [[paperclip]] — 어댑터 `codex_local`, 동봉 Codex 바이너리 325MB, 구독 사용량 $0.
- [[floorplan]] — 같은 스킬의 Codex 플러그인, Ask의 `codex exec` 읽기 전용, 시작 때 `codex --version`.
- [[elephant-goldfish-model]] — Codex 서브에이전트 리뷰어와 이슈 #237의 AGENTS.md 유입.
- [[ecc]] — 네이티브 Codex 플러그인 경로(README).
- [[plugin-format]] — `.codex-plugin/`과 Codex 마켓플레이스 명령.
- [[openagents]] — Codex를 승인·샌드박스 우회로 띄우는 커넥터, 세션 가져오기.
- [[open-design]] — `workspace-write` 실행과 `~/.codex/auth.json` 키 차용.
- [[thinkrail]] — `~/.codex` 스킬과 인증 파일을 읽는 pi 기반 IDE.
- [[agent-orchestration]] — 여러 코딩 에이전트를 묶는 도구 비교.
- [[superpowers]], [[mattpocock-skills]], [[gstack]], [[addyosmani-agent-skills]] — 2026-12-04 스킬 묶음의 Codex 처리(빈 훅, 암묵 호출 끄기, 두 번째 리뷰어, 교차 모델 리뷰).
- [[vectorless-search]] — 기본 지시문의 `rg` 우선 규칙을 포함한 벡터 없는 검색 정리.
- [[skydive]] — ChatGPT 맥 앱의 Skydive가 Codex와 같은 사용 한도를 나눠 쓰고, 시스템 카드 부록은 같은 GPT-6.1 Terra를 Codex 하네스와 Skydive 하네스에서 돌려 정렬 평가를 비교했다(심각한 오정렬 2.80% 대 1.35%). 2026-04-16 Codex 맥 앱의 배경 컴퓨터 사용(자기 커서, 여러 에이전트 병렬)이 Skydive의 앞 단계다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
