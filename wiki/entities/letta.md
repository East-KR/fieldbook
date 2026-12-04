---
name: letta
description: MemGPT를 만든 팀의 Letta와 Letta Code. 에이전트가 자기 시스템 프롬프트의 메모리 블록을 마크다운 파일로 고치고 git으로 커밋하는 구조(MemFS), 코어·디퍼드·리콜 메모리 구분, 백그라운드 dreaming(reflection), 계정 없이 로컬 백엔드와 Ollama로 돌리는 법과 기본값 주의점을 찾을 때 읽는다.
aliases: ["letta", "Letta", "Letta Code", "letta-code", "letta-ai/letta", "letta-ai/letta-code", "@letta-ai/letta-code", "MemGPT", "멤지피티", "레타", "MemFS", "memory blocks", "메모리 블록", "core memory", "archival memory", "deferred memory", "dreaming", "sleep-time compute", "reflection subagent", "Memory Palace", "letta dream", "letta trajectories"]
metadata:
  type: tool
  repo: letta-ai/letta-code
  homepage: https://docs.letta.com
  license: Apache-2.0
  tags: [AI, 에이전트 메모리, 로컬 LLM, Git]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-letta]
  goals: [context-cost, agent-ops]
  use_when: "에이전트가 자기 프롬프트(메모리 블록)를 고쳐 가는 구조를 보거나 참고 구현이 필요할 때, 오래 가는 개인 에이전트를 큰 모델로 돌릴 때. 로컬 qwen3:8b에서 커밋한 메모리 수정이 다음 대화의 답을 npm → pnpm → bun으로 바꿨다(각 1회)."
  avoid_when: "Claude Code나 Codex에 기억만 더하려 할 때(하니스 자체를 바꾸는 선택이다), 작은 로컬 모델만 쓸 때(8B 모델은 혼자서는 엉뚱한 파일을 쓰고 커밋하지 않았다, 1회), 계정 없이 dreaming·동기화까지 기대할 때."
  install_risk: high
  cost: "npm 설치 44초·node_modules 407MB, 한 턴 입력 15,771~15,788토큰(메모리 자체는 208토큰 추정), 로컬 qwen3:8b 한 턴 37~50초(1회)"
  evidence: one-run
---

## Current picture

- Letta(구 MemGPT)의 현재 코드는 `letta-ai/letta-code`(TypeScript, v0.34.89, 9326bb8)에 있고, `letta-ai/letta`의 main은 README와 정책 문서만 남아 letta-code를 가리킨다. 옛 Python API 서버(V1)는 `archive` 브랜치에 있다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Letta Code는 터미널 에이전트 하니스다. 에이전트마다 메모리 폴더(MemFS, git 저장소)가 있고, 루트의 마크다운 파일이 시스템 프롬프트의 블록(`<human>`, `<persona>`, `<memory>`)으로 들어간다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 직접 돌린 것: 작업 폴더에 npm 설치, 가짜 HOME, `letta backend local`, `letta connect ollama`, 로컬 qwen3:8b로 대화 9개. 로그인과 API 키는 쓰지 않았다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 커밋된 메모리 수정만 다음 대화에 반영됐다: 커밋 전 새 대화는 npm이라고 답하려 했고, `human.md`를 고쳐 커밋한 뒤 새 대화는 pnpm, 다시 고쳐 커밋한 뒤는 "Bun."이라고 답했다(각 1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- qwen3:8b는 혼자서는 `human.md` 대신 frontmatter 없는 `human_memory.md`를 쓰고 커밋하지 않은 채 저장했다고 답했다(1회). 절차를 일러 준 뒤에야 고치고 커밋했다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- dreaming(reflection)은 코드와 문서로만 확인했다. `--reflection-step-count 1`로 한 턴을 돌린 1회 시도에서는 시작되지 않았다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 가장 중요한 주의점: 기본 백엔드는 Letta Cloud, 기본 권한 모드는 `unrestricted`, 텔레메트리는 기본으로 켜져 있고 코드상 로컬 백엔드에서도 `api.letta.com`으로 보낸다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 훅이 받아 적는 메모리 도구([[claude-mem]], [[ai-memory]], [[agentmemory]])와의 비교는 Compared with hook-based memory와 [[agent-memory]]. [source: 2026-12-04-letta | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Memory model, Dreaming, How to run, Observed results, Limits and gotchas, Security and privacy, Compared with hook-based memory, Not run, Use cases, Related.

## Verdict

- (판정) 메모리 구조는 약속대로 동작했다: 조립된 프롬프트(`system-prompt.json`)에 `memfsRevision`이 커밋 `30fbb92`로 찍혔고 `<human>` 블록 첫 줄이 고친 문장이었다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- (판정) 메모리 관리가 전부 모델 몫이라 작은 모델에는 맞지 않는다: qwen3:8b는 엉뚱한 파일을 쓰고 커밋하지 않았으며, 커밋 전 대화에서는 같은 쓰기 시도를 다섯 번 되풀이했다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- (판정) [[claude-mem]]·[[ai-memory]]·[[agentmemory]]는 쓰던 에이전트 옆에 붙이는 부품이고 Letta Code는 에이전트 하니스를 바꾸는 선택이다. Claude Code에 기억만 더하려는 목적에는 맞지 않는다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- (판정) install_risk high: 기본 권한 모드가 `unrestricted`(`src/permissions/mode.ts`)이고 기본 백엔드가 Letta Cloud이며 텔레메트리가 기본으로 켜져 있다. README 설치는 `npm install -g`에 자동 업데이트다. 직접 돌린 경로는 폴더 설치·가짜 HOME·`standard` 모드로 피했다. 순위는 [[cautions]] 32번, [[cautions-medium-2]] 202·203·211번, [[cautions-low-2]] 467·468번. [source: 2026-12-04-letta | as-of: 2026-12-04]
- (판정) 비용: 메모리 세 파일은 208토큰 추정인데 한 턴 입력은 15,771~15,788토큰이었다. 기본 시스템 프롬프트와 도구 설명이 대부분이다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- (판정) 로컬 백엔드는 실험 단계다: `--memfs`는 "not supported by this backend yet"으로 끝났고, `standard` 모드에서 메모리 폴더의 커밋 명령이 자동 허용되지 않았다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]

## What it is

- `letta-ai/letta`(스타 25,648, Apache-2.0)의 main 브랜치는 파일 9개(README, 정책 문서)이고 README가 "현재 소스는 `letta-ai/letta-code`"라고 안내한다. main 커밋 8816d3a(2026-10-18), archive 56ba9c2(2026-08-14), 마지막 릴리스 0.16.8(2026-05-14). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta-ai/letta-code`(스타 3,966, Apache-2.0)는 npm `@letta-ai/letta-code`, 실행 파일 `letta`. `engines`는 Node `^22.23.4 || ^24.22.1 || ^26.12.1`, Bun `>=1.3.2`. [source: 2026-12-04-letta | as-of: 2026-12-04]
- README에 따르면 CLI, 브라우저(chat.letta.com), Slack·Telegram·Discord 채널로 같은 에이전트와 대화하고, 스킬·서브에이전트·훅·권한·cron·원격 컴퓨터를 제공한다. 원격 컴퓨터와 Secrets는 로그인이 필요하다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 에이전트 하나에 대화(conversation)가 여러 개 붙고 메모리는 에이전트에 속한다. [source: 2026-12-04-letta | as-of: 2026-12-04]

## Memory model

- 메모리 블록은 시스템 프롬프트 안의 고칠 수 있는 구역이다. V1 서버(`archive` 브랜치 `letta/functions/function_sets/base.py`)의 도구는 코어 메모리용 `core_memory_append`, `core_memory_replace`, `memory_replace`, `memory_insert`, `memory_rethink`, 아카이벌용 `archival_memory_insert`, `archival_memory_search`, 리콜용 `conversation_search`다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- `core_memory_replace`는 블록 값을 읽어 문자열을 바꾸고 `update_block_value`로 저장하는 여섯 줄이다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Letta Code에서는 메모리 폴더 루트의 `*.md`가 블록이 된다(`src/agent/memory-format.ts`의 `isCoreMemoryPath`, memfs-v2). `human.md` → `<human>`, `persona.md` → `<persona>`, 루트 `MEMORY.md` → `<memory>`. 파일 이름 알파벳 순으로 들어가고 `MEMORY.md`가 마지막이다(스킬 `maintaining-core-memory`). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 디퍼드 메모리(deferred memory)는 하위 폴더의 파일이다. 프롬프트의 `<deferred-memory>`에는 자기 `MEMORY.md`가 있는 최상위 폴더 경로만 실리고, 에이전트가 `Memory("projects")` 도구로 한 단계씩 연다(`src/tools/descriptions/Memory.md`). 벡터 검색은 없다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 리콜 메모리는 대화 기록이다. 로컬 백엔드에서는 `letta messages search`가 기록 전문 검색이라고 `src/agent/prompts/recall_subagent_local.md`가 적는다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 전용 메모리 편집 도구는 없고 `Edit`, `Write`, `Bash`와 `git commit`을 쓴다. 메모리 수정은 커밋된 뒤 다음 프롬프트 조립(새 대화, 재조립, 커밋 리비전 변경) 때 반영되고 현재 턴은 바뀌지 않는다(`src/agent/prompts/letta_local_memfs.md`). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 루트 파일(`MEMORY.md` 제외)에는 `name`, `description` 두 필드의 frontmatter가 필요하다. pre-commit 훅(`src/agent/memory-git-hooks.ts`, `memory-constraints.ts`)이 검사한다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 스킬 문서에 따르면 기본 한도는 코어 메모리 전체 65,536자(`maxCoreMemoryCharacters`), 파일 하나 20,000자(`maxFileCharacters`), 폴더 깊이 2(`maxDepth`)이고 `.memfs.config.json`으로 바꾼다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 스킬 문서는 커밋 메시지를 `memory(self|dream): <배운 것>` 제목, 무슨 일이 있었는지 본문, `Sources:`(대화 ID·메시지 ID)로 쓰라고 한다. 출처와 사연은 메모리 파일이 아니라 커밋에 둔다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 새 에이전트의 기본 블록은 `persona`, `human`과 루트 `MEMORY.md`(`# Memory`)다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 로컬 백엔드의 메모리 폴더는 `~/.letta/lc-local-backend/memfs/<agent-id>/memory`, 클라우드 모드는 `~/.letta/agents/<agent-id>/memory`다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 코드상 클라우드 모드의 MemFS 원격은 `<서버>/v1/git/<agent-id>/state.git`이고, `/memory-repository set <url>`로 추가 git 원격(GitHub 등)에 올린다(실행하지 않음). [source: 2026-12-04-letta | as-of: 2026-12-04]

## Dreaming

- README에 따르면 dreaming은 이 팀의 sleep-time compute 논문을 지금 부르는 이름이다. 코드에서는 reflection이라는 이름을 쓴다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 가짜 HOME에 생긴 `settings.json`의 기본값: `reflectionTrigger: "step-count"`, `reflectionStepCount: 25`, `reflectionMerge: "auto"`. 트리거 선택지는 `off`, `step-count`, `compaction-event`(`src/reflection-settings.ts`, `src/cli/helpers/post-turn-reflection.ts`). [source: 2026-12-04-letta | as-of: 2026-12-04]
- reflection 서브에이전트(`src/agent/subagents/builtin/reflection-v2.md`)의 도구는 `Bash`, `Edit`. 대화 기록(`$TRANSCRIPT_PATH`)에서 실수와 교정, 선호, 새 사실, 모순, 재사용할 절차 순으로 고르고 일회성 작업 상태는 버리라고 한다(문서). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 작업은 메모리 저장소의 git worktree, 브랜치 `letta/<label>/<id>`에서 하고 본 메모리에 병합한다(`src/agent/memory-worktree.ts`). 커밋 작성자는 `Reflection Subagent <agent-id@letta.com>`, 트레일러 `Generated-By: Reflection`(문서). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta dream <폴더>`는 `-p <dream 프롬프트> --new-agent --memfs --base-tools none --yolo`로 바뀌어 실행된다(`src/cli/subcommands/dream.ts`). `--budget-usd`로 한도를 건다(문서). 실행하지 않았다. [source: 2026-12-04-letta | as-of: 2026-12-04]

## How to run

- 설치(폴더 안): `npm install @letta-ai/letta-code@0.34.89`. 343개 패키지, 44초, `node_modules` 407MB. Node 22.23.3에서는 `EBADENGINE` 경고가 났지만 실행됐다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 환경 변수: `LETTA_CODE_TELEM=0 DO_NOT_TRACK=1 DISABLE_AUTOUPDATER=1 LETTA_SKIP_KEYCHAIN_CHECK=1`, 가짜 HOME, `env -i`. [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta backend local` → "Default backend set to local mode." `letta connect ollama --base-url http://127.0.0.1:11434/v1` → "Connected Ollama (local) (ollama) in local storage." [source: 2026-12-04-letta | as-of: 2026-12-04]
- 새 에이전트: `letta -p "<프롬프트>" --new-agent --backend local --model ollama/qwen3:8b --permission-mode standard --reflection-trigger off --no-skills --output-format json`. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 같은 에이전트의 새 대화: `letta -p "<프롬프트>" --agent <id> --new ...`. 메모리 커밋을 시킬 때는 `--allowedTools "Bash(cd:*)"`를 더했다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta memory status --agent <id>`(dirty 여부), `letta memory tokens --agent <id>`(파일별 토큰 추정), `letta messages search --query <text> --agent <id> --compact`가 로컬 백엔드에서 동작했다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Memory Palace: TUI에서 `/palace`. `~/.letta/viewers/memory-<agent-id>.html`(116KB)이 생긴다. `TMUX` 환경 변수가 있으면 브라우저 열기를 건너뛴다(코드, 그렇게 캡처함). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta trajectories detect`, `letta trajectories export --out <dir>`, `list`, `view`가 모델 없이 동작했다(합성 Claude Code 세션 1개). [source: 2026-12-04-letta | as-of: 2026-12-04]

## Observed results

- 첫 대화(사용자 정보를 human 블록에 저장해 달라는 요청): 169초, 2스텝, 입력 32,264토큰. 결과는 미커밋 새 파일 `human_memory.md`(267자)였다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 커밋 전 새 대화: 패키지 매니저 질문에 npm이라고 적은 README를 프로젝트에 쓰려 했고 "Tool requires approval (headless mode)"로 다섯 번 막혔다. 되풀이해서 프로세스를 종료했다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `human_memory.md`를 직접 커밋하려 하자 훅이 "Memory validation failed: human_memory.md: missing frontmatter (must start with ---)"로 막았다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 에이전트 커밋 `30fbb92` "memory(self): Haru uses pnpm and Korean commit messages" 뒤 새 대화 답: "The project uses pnpm as the package manager and commit messages should be written in Korean."(37초, 입력 15,788토큰, 1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 에이전트 커밋 `44d0a5d` "memory(self): Haru switched from pnpm to bun"(75초) 뒤 새 대화 답: "Bun."(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 커밋 작성자는 자동으로 `Letta Code <agent-id@letta.com>`였다. 초기 커밋은 "chore: initialize local memory". [source: 2026-12-04-letta | as-of: 2026-12-04]
- 조립된 시스템 프롬프트 본문은 21,918자였다. Ollama는 qwen3:8b를 컨텍스트 32,768로 올렸고 에이전트 설정의 `context_window_limit`은 40,960이었다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Memory Palace의 Context 탭은 6k/41k 토큰, System 5k, Messages 825로 추정했다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 도구를 쓰는 두세 스텝짜리 대화는 72~219초, 모델이 올라와 있던 한 턴은 6초였다(로컬 qwen3:8b, 1회). [source: 2026-12-04-letta | as-of: 2026-12-04]
- 로컬 저장 위치: `~/.letta/lc-local-backend/` 아래 `agents/`, `conversations/<base64 키>/messages.jsonl`·`system-prompt.json`, `memfs/`, `providers/auth.json`. 가짜 HOME 전체 3.7MB. [source: 2026-12-04-letta | as-of: 2026-12-04]

## Limits and gotchas

- `--memfs`를 로컬 백엔드에 붙이면 "Error: --memfs is not supported by this backend yet"으로 끝난다. 빼도 로컬 에이전트는 MemFS를 쓴다(태그 `git-memory-enabled`). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `standard` 권한 모드의 로컬 백엔드에서 `cd "$MEMORY_DIR" && git add -A && git commit ...`이 승인을 요구했다. (추정) 자동 허용 목록 `getAllowedMemoryPrefixes`(`src/permissions/agent-memory-prefixes.ts`)가 `<config>/agents/<id>/memory`만 넣고 로컬 경로 `lc-local-backend/memfs/<id>/memory`를 넣지 않아서다. `Edit`·`Write`는 허용됐다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Ollama 제공자는 `/api/ps`로 실제 컨텍스트 크기를 확인하고, 알 수 없으면 프롬프트를 보내지 않는다. (`src/backend/dev/pi-ollama-provider.ts`, 코드). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `-p` 한 번짜리 실행에 `--reflection-trigger step-count --reflection-step-count 1`을 줘도 7초 만에 끝났고 worktree·브랜치가 생기지 않았다(1회). [source: 2026-12-04-letta | as-of: 2026-12-04]

## Security and privacy

- 기본 권한 모드는 `unrestricted`다(`DEFAULT_PERMISSION_MODE`, `src/permissions/mode.ts`). 이 모드는 모든 도구를 허용한다. `--permission-mode standard|acceptEdits|strict`로 바꾼다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- README에 따르면 Letta Cloud가 기본이고 첫 실행 때 로그인 또는 로컬을 고른다. `letta backend cloud|local`, `--backend`로 바꾼다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 텔레메트리는 `LETTA_CODE_TELEM=0|false` 또는 `DO_NOT_TRACK=1`이 아니면 켜진다(`src/telemetry/index.ts`). 이벤트는 `session_start`, `session_end`, `tool_usage`(도구 이름·성공 여부), `user_input`(입력 길이), `error`(오류 메시지) 등이고 기기 ID 헤더와 함께 `https://api.letta.com`의 `/v1/metadata/telemetry`로 간다. 로컬 백엔드도 같은 주소로 보낸다(`src/backend/api/metadata.ts`, 코드). 꺼 두고 돌렸고 패킷은 잡지 않았다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 자동 업데이트는 npm 레지스트리를 확인하고 `DISABLE_AUTOUPDATER=1`로 끈다(코드). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `letta trajectories export`는 HOME의 Claude Code, Codex, Hermes, Letta, OpenClaw, OpenHands 세션 저장소를 읽어 기본 `/tmp/letta-trajectories`에 정규화한 사본을 쓴다. 가짜 HOME에서는 0건, 합성 세션을 넣자 1건이었다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- letta-code README 끝(151행)에 Scarf 추적 픽셀 `static.scarf.sh/a.png?x-pxid=...`이 있다. `letta-ai/letta`의 main README에는 없고 archive README에는 있다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- Memory Palace HTML은 Google Fonts(`fonts.googleapis.com`)를 불러온다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 시스템 프롬프트는 메모리에 비밀값을 적지 말라고 하지만(git으로 동기화될 수 있음) 훅에서 비밀값을 검사하는 코드는 찾지 못했다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 진짜 HOME에 `~/.letta`는 생기지 않았다. 폴더 밖에 남은 것은 Ollama 모델 qwen3:8b 5.2GB다. [source: 2026-12-04-letta | as-of: 2026-12-04]

## Compared with hook-based memory

- [[claude-mem]], [[ai-memory]], [[agentmemory]]는 훅이 세션을 받아 적어 다음 세션에 주입하거나 검색하게 한다. Letta Code는 에이전트 본인이 프롬프트의 일부를 고치고, 고친 이유를 커밋으로 남긴다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- [[ai-memory]]도 마크다운을 git에 커밋하지만 쓰는 주체가 서버다. Letta Code는 쓰는 주체가 에이전트(또는 reflection 서브에이전트)이고 pre-commit 훅이 형식을 지킨다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 검색: Letta Code 로컬은 대화 기록 전문 검색과 색인 파일 따라가기이고 벡터가 없다. 의미 검색이 필요하면 [[qmd]] 같은 쪽이다(비교 실험은 하지 않음). [source: 2026-12-04-letta | as-of: 2026-12-04]
- `trajectories export`는 [[agentsview]]·[[deja-vu]]처럼 디스크의 세션 기록을 읽지만 색인이 아니라 dream의 재료로 내보낸다. [source: 2026-12-04-letta | as-of: 2026-12-04]

## Not run

- 로그인, Letta Cloud 동기화, `letta server`(원격 컴퓨터, App Server, `--openai-api`, 채널), `/reflect`, `/sleeptime`, `letta dream`, `/memory-repository`, `letta skills install`, 전역 설치. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 큰 모델에서 에이전트가 지시 없이 메모리를 얼마나 잘 관리하는지는 보지 못했다(키 필요). [source: 2026-12-04-letta | as-of: 2026-12-04]

## Use cases

- (아이디어) "루트 파일은 항상 프롬프트에, 하위 폴더는 색인만, 고친 이유는 커밋 메시지에" 규칙을 Letta 없이 `CLAUDE.md`와 메모 폴더에 적용한다. `maintaining-core-memory` 스킬 문서가 작성 지침으로 쓸 만하다. [source: 2026-12-04-letta | as-of: 2026-12-04]
- (문서 기준) 같은 에이전트를 터미널·브라우저·메신저에서 이어 쓰고 cron으로 깨우는 개인 에이전트. 로그인 전제. [source: 2026-12-04-letta | as-of: 2026-12-04]
- 세션 기록을 한 형식으로 모으기: `trajectories export`까지는 모델 없이 해 봤다. `letta dream`으로 메모리를 쓰게 하는 단계는 (아이디어). [source: 2026-12-04-letta | as-of: 2026-12-04]
- (아이디어) 레거시 화면 이전 작업의 반복 교정을 에이전트가 블록에 합쳐 두고, 사람이 `git log`로 검토한다. [[legacy-modernization]] [source: 2026-12-04-letta | as-of: 2026-12-04]

## Related

- [[agent-memory]], [[claude-mem]], [[ai-memory]], [[agentmemory]], [[agentsview]], [[deja-vu]], [[qmd]], [[agent-skills]], [[ollama]]. [source: 2026-12-04-letta | as-of: 2026-12-04]
