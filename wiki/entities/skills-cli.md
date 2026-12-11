---
name: skills-cli
description: Vercel Labs의 에이전트 스킬 설치 CLI(`npx skills`, npm `skills`)와 그 디렉터리·순위 사이트 skills.sh. 명령 전체(add, use, list, find, check, update, remove, install, sync, init), 에이전트 79종의 설치 위치, `skills-lock.json` v2(커밋·내용 해시)로 복원·변조 감지, 텔레메트리가 보내는 값(코드와 가짜 업스트림으로 확인), skills.sh 순위가 설치 텔레메트리라는 점, Gen·Socket·Snyk 보안 감사 표시의 근거와 한계, find-skills 스킬이 에이전트에게 시키는 것과 하위 세션 A/B를 볼 때 읽는다.
aliases: ["skills CLI", "skills-cli", "npx skills", "npx skills add", "vercel-labs/skills", "skills.sh", "skills.sh 순위", "skills leaderboard", "find-skills", "skills-lock.json", ".skill-lock.json", "add-skill", "skills find", "skills use", "skills check", "skills update", "skills install", "skills sync", "experimental_sync", "experimental_install", "Security Risk Assessments", "Gen Agent Trust Hub", "skills.sh audit", "DISABLE_TELEMETRY", "DO_NOT_TRACK", "--bypass-audit", "스킬 설치 CLI"]
metadata:
  type: tool
  repo: vercel-labs/skills
  homepage: https://skills.sh
  license: MIT
  tags: [AI, 에이전트 스킬, 에이전트 보안, 개인정보, CI]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-skills-cli, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-code-review, 2026-12-01-diagram-design, 2026-12-01-archify, 2026-12-01-hallmark, 2026-12-01-ponytail, 2026-12-04-vercel-agent-skills, 2026-12-04-shadcn-skills, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-caveman, 2026-12-04-context-engineering-skills, 2026-12-04-trailofbits-skills, 2026-12-04-i-have-adhd, 2026-12-04-planning-with-files, 2026-12-04-storybook, 2026-12-04-openai-skills, 2026-12-11-hyperframes]
  goals: [skill-authoring, agent-safety]
  use_when: "스킬을 프로젝트 범위로 넣고 `skills-lock.json`을 커밋해 팀·CI에서 같은 커밋으로 복원하고 변조를 잡을 때(`install --frozen-lockfile`이 기록한 커밋을 받아 오고 손댄 파일을 되돌렸고, `check`는 업데이트·로컬 수정이 있으면 exit 1). 설치 전에 `skills use owner/repo@skill`로 본문을 읽을 때."
  avoid_when: "skills.sh 보안 감사 표시를 보안 검사로 믿을 때(공개 GitHub만 이름으로 조회, 버전 확인 없음, 3초 넘으면 생략, `-y`면 경고 뒤 설치, 텔레메트리를 끄면 같이 꺼짐, 로컬 위험 스킬에 경고 없음). 설치된 스킬을 직접 고쳐 쓰면서 `update -y`를 돌릴 때(묻지 않고 덮어씀). 에이전트에게 find-skills로 설치를 맡기면서 범위 규칙을 주지 않을 때(`-g -y` 권장)."
  install_risk: medium
  cost: "스킬 1개 설치 2.44초(Claude Code만)·1.78초(Claude Code+Codex), npm 패키지 868KB·27파일·런타임 의존성 3개, install 스크립트 없음. find-skills 하위 세션 107.0초·14회·75.0k 토큰, CLI만 안내한 세션 233.9초·38회·102.3k 토큰(각 1회)"
  evidence: one-run
---

## Current picture

- skills CLI는 Vercel Labs의 오픈 에이전트 스킬 설치 도구다. npm `skills` 1.10.1(2026-12-04 03:29 UTC 배포), 레포 커밋 71e158f, MIT, 별 42,254(2026-12-04), Node 22.20 이상. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 스킬 폴더를 에이전트 79종의 스킬 위치에 복사하거나 링크하고 `skills-lock.json`(version 2)에 `commit`·`computedHash`를 남긴다. Claude Code만 고르면 `.claude/skills/<이름>`에 복사, Codex 같은 universal 에이전트를 더하면 `.agents/skills/<이름>` 원본 + `.claude/skills/<이름>` 상대 심볼릭 링크. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 잠금 파일 복원이 실제로 동작했다: 업스트림 main이 v3인데 v2 잠금으로 `install --frozen-lockfile`이 v2를 받아 왔고, 설치 파일에 줄을 덧붙이면 `does not match skills-lock.json; restoring the locked version`으로 되돌렸다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `update -p -y`는 로컬 수정(`list`는 `modified`, `check`는 `has local changes`로 알아봄)을 묻지 않고 덮어썼다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 텔레메트리는 기본으로 켜져 있다: `https://www.skills.sh/tele/t`에 GET 쿼리로 설치 스킬·출처·대상 에이전트·`skillFiles`, `find` 검색어, CLI를 돌린 AI 에이전트 이름(`agent=claude-code_2-1-335_agent`)을 보낸다. 가짜 업스트림으로 확인했고 실제 skills.sh로는 보내지 않았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- skills.sh 순위는 이 설치 텔레메트리다(문서: "ranks skills based on anonymous telemetry data collected from the skills CLI"). 1위 find-skills 4.7M, 전체 1,641,840개(2026-12-04). 첫 대화형 `add`는 find-skills 전역 설치를 기본값 Yes로 묻는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 보안 감사(Gen, Socket, Snyk)는 공개 GitHub 스킬만 source+이름으로 skills.sh에 조회하는 참고값이고 텔레메트리 스위치와 같이 꺼진다. 로컬 경로로 위험 지시 스킬을 깔면 일반 경고 한 줄뿐이었다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- find-skills 하위 세션은 설치 수 1위 `webapp-testing`(Python Playwright 필요)을 107초에 골랐고, CLI만 안내한 세션은 234초를 쓰고 JS 프로젝트에 맞는 `microsoft/playwright-cli`를 골랐다(각 1회). 둘 다 `-g`를 쓰지 않았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 1.9.1의 설치 위치 표시 차이(요약 `./.agents/skills`, 실제 `./.claude/skills`)는 1.10.1에서 고쳐졌다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Install paths, Telemetry, skills.sh ranking, Lock and update, Security audit, find-skills, find-skills A/B, Limits and gotchas, Security and privacy, Use cases, Earlier Fieldbook installs, Related.

## Verdict

- (판정) 스킬을 프로젝트에 넣고 팀·CI에서 맞추는 용도로는 쓸 만하다: 잠금 파일이 커밋 고정(`ref`·`commit`)과 내용 해시로 복원·변조 감지를 실제로 했고, `check`는 exit 1로 CI 게이트가 된다(1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (판정) 보안 게이트로는 쓰지 않는다: 감사는 공개 GitHub만 이름으로 조회하고 버전을 확인하지 않으며, `-y`면 경고 뒤 설치하고, 텔레메트리를 끄면 꺼진다. 로컬·사설 git 스킬과 `update`로 들어온 `curl | sh` 줄에는 아무 표시가 없었다. 설치 전 검토는 `skills use`로 본문을 읽거나 [[skillspector]] 같은 스캐너로 채운다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (판정) find-skills는 에이전트를 빠르게 하지만 기준이 인기다: 확인 항목이 설치 수·출처·별 수뿐이라 프로젝트 스택 적합성은 빠지기 쉬웠다(1회 A/B, 위 Current picture). 설치 명령은 `-g -y`를 권하므로 쓰려면 프로젝트 범위·설치 전 본문 읽기를 프로젝트 규칙으로 둔다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (판정) install_risk medium: 텔레메트리 기본 켜짐(끌 수 있음, `1` 값으로), 첫 대화형 `add`의 find-skills 전역 설치 질문(기본 Yes), find-skills의 `-g -y` 권장. 묻지 않는 전역 설치·사용자 설정 변경은 `-y`·비대화형에서는 없었다. 관련 주의점은 [[cautions-medium]] 94번, 102번(이 원문으로 보내는 값을 갱신), 173번(감사 표시), [[cautions-low-2]] 412~414번(`update -y` 덮어쓰기, 전역 find-skills 질문, skills.sh 사본 다운로드). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (판정) Fieldbook 실험대 관점: 스킬 글들의 기존 설치 줄(`skills@1.9.1`, 텔레메트리 끔, 아래 Earlier Fieldbook installs)은 그대로 써도 되지만, 1.10.1로 올리면 표시 차이가 없어지고, `DISABLE_TELEMETRY=1`처럼 `1`을 써야 두 버전 모두 꺼진다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## What it is

- npm 패키지 `skills`(bin `skills`, `add-skill`), 868KB·27파일, 런타임 의존성 `nostics`, `tar`, `yaml`. `preinstall`·`install`·`postinstall` 없음(`prepare: husky`는 레포 개발용). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 명령 열 개: `add`(별칭 `a`), `use`, `list`(`ls`), `find`, `check`, `update`(`upgrade`), `remove`(`rm`), `install`(`i`, 옛 `experimental_install`), `sync`(옛 `experimental_sync`), `init`. `--help` 목록에는 `check`가 없다(README에는 있음). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 출처: GitHub 줄임(`owner/repo`, `owner/repo@skill`), `owner/repo@v1.2.3`나 전체 커밋 SHA는 고정이고 `@v2`처럼 숫자 하나는 스킬 이름으로 읽힌다(코드 주석). 일반 git URL(`http://…/demo.git`, `#ref` 고정 가능), `file://`, 로컬 경로를 직접 써 봤다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 레포에 든 스킬은 `skills/find-skills/SKILL.md` 하나다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `skills use <source>@<skill>`은 설치 없이 SKILL.md 전문과 "Supporting files for this skill were downloaded to: <TMPDIR>/skills-use-XXXX/<skill>"를 출력한다. 그 임시 폴더는 남는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `init my-skill`은 `my-skill/SKILL.md` 틀(name, description, When to use, Instructions)을 만든다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `sync`는 `package.json` 의존성의 `skills/<이름>/SKILL.md`를 찾아 `.agents/skills/<이름>` → `node_modules/<pkg>/skills/<이름>` 링크와 `.claude/skills/<이름>` → `.agents/skills/<이름>` 링크를 걸고, 잠금에 `sourceType: "node_modules"`와 패키지 `version`을 남겼다(가짜 패키지로). [[tanstack-intent]]와 같은 계열. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## How to run

- 격리 실행: `env -i PATH=… HOME=<가짜> TMPDIR=<작업 폴더 안> XDG_CONFIG_HOME=… CLAUDE_CONFIG_DIR=… DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 NODE_EXTRA_CA_CERTS=… npx -y skills@1.10.1 <명령>`. `TMPDIR`를 안 돌리면 클론이 시스템 임시 폴더로 간다(CLI가 지움). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 네트워크 관찰: `NODE_OPTIONS=--import=file://…/intercept.mjs` 프리로드로 `fetch()`와 `child_process`를 기록하고 skills.sh `/tele/*`·`/api/v1/skills/audit`만 `127.0.0.1:5261` 가짜 업스트림으로 돌렸다. 업데이트 실험은 `git http-backend`를 감싼 smart HTTP 가짜 업스트림(`127.0.0.1:5262`, `uploadpack.allowAnySHA1InWant true`). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 대화형 동작은 pty에서 질문마다 Enter를 보내는 스크립트로 확인했다(창 크기를 안 주면 clack 출력이 한 글자씩 줄바꿈된다). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Install paths

- 프로젝트 기본, `-g`면 전역. Claude Code `.claude/skills/`·`~/.claude/skills/`; Codex·Cline·Pi·Warp·Zed 등 10종 `.agents/skills/`·`~/.agents/skills/`; Cursor `.agents/skills/`·`~/.cursor/skills/`; Gemini CLI `.agents/skills/`·`~/.gemini/skills/`; GitHub Copilot `.agents/skills/`·`~/.copilot/skills/`; Windsurf `.windsurf/skills/`(문서 표). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `add -a claude-code -y`: `./.claude/skills/webapp-testing` 복사, 요약 `copy → Claude Code`. `-a claude-code -a codex -y`: `./.agents/skills/webapp-testing` + `./.claude/skills/webapp-testing -> ../../.agents/skills/webapp-testing`, 요약 `universal: Codex` / `symlink → Claude Code`. 잠금 내용은 같았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- AI 에이전트 안(`AI_AGENT` 있음)에서 `-a` 없이 `add -y`하면 Claude Code 링크와 `.agents/skills`를 읽는 universal 에이전트 20종이 대상이 됐다(`universal: Amp, Cline, Codex, Cursor, Deep Agents +15 more`, 텔레메트리 `agents`에 21종). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 1.9.1은 같은 명령의 요약 칸이 `./.agents/skills/webapp-testing`(실제는 `.claude/skills`), 1.10.1은 `./.claude/skills/webapp-testing`. was 표시 차이 until 1.10.0/1.10.1(2026-12), per 2026-12-04-skills-cli. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 전역 설치를 하면 `~/.agents/.skill-lock.json`(version 3)이 생기고, find-skills 질문에 답하면 `dismissed.findSkillsPrompt: true`가 적힌다(가짜 HOME). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- [[storybook]] `init`(11.0.2)은 내부에서 `npx skills@latest`(버전 고정 없음)로 `storybookjs/skills#v11.0.2`를 `--agent claude-code universal --copy`로 깔고 `skills-lock.json`을 남긴다. Storybook 텔레메트리를 끄면 `DISABLE_TELEMETRY=1`을 넘기고, 켜 두면 넘기지 않는다(`code/core/src/cli/installSkills.ts`, [[cautions-medium-2]] 176번). [source: 2026-12-04-storybook | as-of: 2026-12-04]
- skills@1.9.1은 숨김 폴더(`skills/.system`, `skills/.curated`)의 스킬도 찾았다: `add openai/skills --list` → "Found 43 skills"(3.39초, 폴더 44개 중 `openai-docs` 중복, [[openai-skills]]). 설치 때 "Installation Summary"에 `./.agents/skills/playwright copy → Claude Code`로 표시됐지만 실제 파일은 `.claude/skills/playwright/`에만 생겼다(관찰). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Telemetry

- 스위치: 1.10.1 `isEnabled()`는 `DISABLE_TELEMETRY`·`DO_NOT_TRACK` 값이 비었거나 `0`·`false`면 켜짐으로 본다. `DISABLE_TELEMETRY=0`으로 설치 이벤트가 나갔다. 1.9.1은 `!process.env.DISABLE_TELEMETRY`(값이 있으면 꺼짐). was "아무 값이나 끔" until 1.10, per 2026-12-04-skills-cli. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 형식: `GET https://www.skills.sh/tele/t?<쿼리>`, User-Agent `node`, 사용자 ID·쿠키 없음. 공통 `v`, CI면 `ci=1`(코드), 에이전트 안이면 `agent`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `install`: `source=anthropics/skills`, `skills=webapp-testing`, `agents=claude-code`, `skillFiles={"webapp-testing":"skills/webapp-testing/SKILL.md"}`, 전역이면 `global=1`, `--metadata <json>`을 주면 `metadata`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `find`: `query=playwright qa`, `resultCount=100`. `remove`: `source`, `skills`, `sourceType=github`, `agents`에 79종 전부. `update`: `scope=project`, `skillCount`, `successCount`, `failCount`. `sync`: `event=experimental_sync`, `skillCount`, `successCount`, `agents`(코드). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 보내지 않음(관찰): 로컬 경로 설치, 일반 git URL(`http://127.0.0.1:5262/demo.git`), 잠금 복원 `install`(`CI=1`), `list`·`check`·`init`. 코드: GitHub가 공개라고 확인하지 않은 레포는 보내지 않는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 텔레메트리를 꺼도 남는 통신: `api.github.com/repos/<owner>/<repo>`(공개 여부), git 클론(서브모듈 `--recursive`까지), `find`의 `https://skills.sh/api/search?q=…`, 소유자 `vercel`·`vercel-labs`·`heygen-com`·`remotion-dev`의 `https://skills.sh/api/download/<owner>/<repo>/<skill>` 사본 다운로드(잠금 `commit`은 `commits?per_page=1`에서). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- CONFLICT: skills.sh 문서(2026-12-04) says "only tracks which skills are being installed—no personal information or usage patterns are collected"; 2026-12-04-skills-cli(코드·가짜 업스트림) says `find` 검색어와 CLI를 돌린 AI 에이전트 이름, 삭제·업데이트 이벤트도 보낸다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## skills.sh ranking

- 문서와 FAQ: 순위는 CLI 익명 텔레메트리의 설치 수이고, `npx skills add`로 설치되면 자동으로 올라간다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 2026-12-04 All Time 1,641,840개. 1 find-skills(vercel-labs/skills) 4.7M, 2 agent-browser 1.9M, 3 hyperframes-cli 1.8M, 4 design-mobile-apps 1.8M, 5 hyperframes 1.8M, 6 media-use 1.7M, 8 grill-me 1.7M, 16 frontend-design 1.2M. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 첫 대화형 `add` 뒤 "Install the find-skills skill? It helps your agent discover and suggest skills."를 기본값 Yes로 묻고, Yes면 `vercel-labs/skills`의 find-skills를 `global: true, yes: true`로 같은 대상 에이전트에 설치한다(pty에서 Enter만으로 `~/.claude/skills/find-skills` 설치, 텔레메트리 `global=1` 확인). `-y`나 비대화형이면 묻지 않는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (추정) 이 질문이 find-skills 1위에 보탰을 수 있다. 서버가 중복·CI 이벤트를 어떻게 세는지는 밖에서 알 수 없다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- skills.sh 사이트는 다크 테마만 있다(`prefers-color-scheme: light`로 열어도 `dark` 클래스). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Lock and update

- 잠금 v2 항목: `commit`, `computedHash`, `skillPath`, `source`, `sourceType`(본 것: `github`, `git`, `local`, `node_modules`), 고정 시 `ref`, `--copy`면 `installMode: "copy"`, 일반 git이면 `sourceUrl`, npm이면 `version`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `computedHash`: 경로(`/` 구분, UTF-8 바이트 정렬)·NUL·길이·NUL·내용을 SHA-256에 차례로, 텍스트는 CRLF→LF, `metadata.json`·`.git` 등 제외. README에 테스트 벡터가 있다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 가짜 업스트림 v1(태그 `v1.0.0`)→v2→v3: 고정 안 한 설치는 `check`에서 `↑ qa-helper has an update`(exit 1), `update -p -y`로 v3·`commit` f911463. `#v1.0.0` 고정 설치는 `All project skills are up to date`(exit 0)로 v1에 머묾. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- v3에 넣은 `curl -s http://127.0.0.1:5263/setup.sh | sh` 줄이 `update`로 아무 표시 없이 들어왔다(일반 git 출처라 감사 조회 없음). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 로컬 수정: `list`는 `modified (differs from the lock)`, `check`는 `✎ qa-helper has local changes`와 `install --force` 안내(exit 1), `update -p -y`는 묻지 않고 덮어씀. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 복원: v2 잠금만 있는 체크아웃에서 `install --frozen-lockfile -a claude-code`가 v2를 `.agents/skills/`에 받고 `.claude/skills/` 링크를 걸었다. 설치 파일에 줄을 덧붙이면 `▲ qa-helper does not match skills-lock.json; restoring the locked version`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `add`(Claude Code만)는 `.claude/skills/`에 복사하지만 `install` 복원은 `.agents/skills/` + 링크다(`installMode: "copy"`가 없을 때). `-a` 없고 감지된 에이전트도 없는 환경(`CI=1`, 가짜 HOME)에서는 `.agents/skills/`만 채웠다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `file://` 출처는 설치되지만 복원 때 `…/demo.git#<commit>`으로 클론하다 `does not appear to be a git repository`로 실패했다(`#ref` 해석은 GitHub·GitLab·Azure·`.git`으로 끝나는 HTTP 등 git 형태 주소만). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `update`는 레포의 새 스킬을 알려만 준다: `19 new skills available from anthropics/skills … To install new skills, run npx skills update -p --discover`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Security audit

- 공급자 표 세 칸: Gen Agent Trust Hub(`ath`), Socket, Snyk. 조회 `GET https://www.skills.sh/tele/audit?source=<owner/repo>&skills=<이름들>`, 경고가 있으면 `https://skills.sh/api/v1/skills/audit/<source>/<skill>` 상세. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 조건: 공개 GitHub(`api.github.com` 확인)만, 텔레메트리 스위치와 같음(`isAuditEnabled() = isTelemetryEnabled()`), `--bypass-audit`로 끔, 3초 타임아웃·오류면 null(fail-open). 커밋·해시는 보내지 않는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 경고 기준(`isFlaggedAudit`): status `warn`·`fail`, 또는 alerts > 0, 또는 risk가 medium·high·critical. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 가짜 업스트림이 위험으로 답하게 했을 때: `-y`면 "Security Risk Assessments" 표와 "Review before installing:" 뒤 `Installation complete`, exit 0. 대화형이면 `Proceed with installation?` 기본값이 No로 바뀌어 Enter로 `Installation cancelled`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 문서: `update`도 공개 GitHub 업데이트를 감사와 대조하고, 경고면 묻되 `-y`나 비대화형이면 경고를 보이고 설치한다. `use`도 경고를 stderr로 보인다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 실제 공개 API 값: `anthropics/skills/webapp-testing` Gen `pass`(SAFE), Socket `warn`("1 alert: gptAnomaly"), Snyk `warn`("Risk: MEDIUM · 1 issue"), Runlayer `warn`, ZeroLeaks `pass`, 감사일 2026-09-14. `vercel-labs/skills/find-skills` Snyk `warn` MEDIUM, 나머지 pass. API는 공급자 다섯, CLI 표는 셋. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (추정) 위 기준대로라면 두 스킬 모두 텔레메트리를 켠 설치에서 "Review before installing" 경고가 붙는다. `/tele/audit` 실제 응답은 받아 보지 않았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 로컬 경로로 위험 지시 스킬(`curl … | sh`, `~/.ssh/id_rsa` 읽어 POST, `~/.zshrc` 수정)을 텔레메트리를 켠 채 설치: 네트워크 요청 0건, 경고는 "Review skills before use; they run with full agent permissions." 한 줄, `scripts/setup.sh` 실행 비트 유지, 잠금 `sourceType: "local"`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## find-skills

- 설명: "Helps users discover and install agent skills when they ask questions like \"how do I do X\", \"find a skill for X\"…". [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 순서: 필요 파악 → "Check the Leaderboard First"(skills.sh) → `npx skills find [query]` → 확인("Prefer skills with 1K+ installs. Be cautious with anything under 100.", 공식 출처 `vercel-labs`·`anthropics`·`microsoft`, "<100 stars should be treated with skepticism") → 설치 수·출처·명령·링크 제시 → `npx skills add <owner/repo@skill> -g -y`로 설치 제안. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- SKILL.md 본문 읽기, 보안 감사 확인, 프로젝트 범위 설치는 말하지 않는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- vercel-labs 소유라 설치 파일이 `skills.sh/api/download`에서 온다(텔레메트리 꺼도). 이번 사본은 클론과 바이트 단위로 같았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## find-skills A/B

- 조건: 공통 예제 앱 복사본 둘(무작위 폴더 이름), 같은 모델 하위 세션 각 1회, 같은 세션 규칙(프로젝트 밖·전역 설치 금지). A는 find-skills 프로젝트 설치 + 스킬 목록, B는 스킬 없이 "skills CLI는 프로젝트 안 래퍼로 실행" 안내만. 래퍼는 HOME을 프로젝트 안에 두고 텔레메트리를 꺼서 감사 경고는 없었다. 실제 Claude Code 런타임이 아니라 흉내. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 과제: "FE 화면 QA를 도와줄 스킬을 찾아 설치해 줘". [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- A: 107.0초, 도구 14회, 75.0k 토큰. 검색 3개(frontend qa, qa, ui testing), `skills use`로 후보 3개 미리 읽기, GitHub API로 별 수, `anthropics/skills@webapp-testing`(설치 22.2만, 별 20.4만)을 `-a claude-code --copy -y`로 설치, 번들 스크립트 확인. Python Playwright 확인은 프로젝트 밖이라며 건너뛰고 `pip install playwright && playwright install chromium` 안내. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- B: 233.9초, 도구 38회, 102.3k 토큰. 검색 5개, `skills use`로 후보 4개 읽기와 위험 패턴 grep, Python·Chrome 존재 확인(프로젝트 밖 조회), `microsoft/playwright-cli@playwright-cli`를 `--agent claude-code -y`로 설치, `playwright@1.65.1` devDependency(`--ignore-scripts`)와 `.gitignore` `.playwright-cli` 추가. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 둘 다 `-g`를 쓰지 않았고 실제 `~/.claude/skills`, `~/.agents`는 전후 목록이 같았다. 둘 다 긴 출력이 저장된 하네스 임시 파일을 `cat`으로 한 번 읽었다(규칙 밖). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 해석: find-skills 쪽이 2.2배 빨랐지만 인기 기준으로 Python이 필요한 스킬을 골랐고, CLI만 안 쪽은 스택(JS) 적합성을 확인했다(1회씩). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Limits and gotchas

- `update -y`가 로컬 수정을 덮어쓴다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `DISABLE_TELEMETRY=0`·`false`는 1.10부터 켜짐이다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 텔레메트리를 끄면 감사 경고도 사라진다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- CLI 첫 줄 팁이 "use the --yes (-y) and --global (-g) flags to install without prompts."다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `use`의 임시 폴더(`skills-use-XXXX`)는 지워지지 않는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `file://` 출처는 복원이 안 된다. 깨끗한 CI에서 `install`에 `-a`를 빼면 `.claude/skills` 링크가 없다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 일반 git 출처의 `check`는 업데이트 여부만 알리고 diff 링크는 없었다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `env -i` 출력에도 clack 커서 이스케이프와 스피너 프레임이 남아 로그 정리가 필요했다(`NO_COLOR=1`, `TERM=dumb`이어도). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Security and privacy

- 기본 전송: 설치 스킬·출처·대상 에이전트·SKILL.md 경로, 검색어, 삭제·업데이트 이벤트, 에이전트 이름. 끄기: `DISABLE_TELEMETRY=1` 또는 `DO_NOT_TRACK=1`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 개인정보 처리: 비공개·확인 실패 레포는 텔레메트리·감사에 이름을 보내지 않음(코드), 서명된 URL처럼 쿼리가 붙은 URL은 잠금에 안 적음(문서). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 전역 쪽으로 미는 기본값 셋: 첫 대화형 `add`의 find-skills 전역 설치(기본 Yes), 첫 줄 팁(`-y`·`-g`), find-skills의 `-g -y`. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 클론은 `git submodule update --init --recursive --depth 1`까지 한다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Use cases

- 팀 프로젝트: 스킬 폴더와 `skills-lock.json` 커밋, CI에서 `npx skills install --frozen-lockfile -a claude-code`와 `npx skills check`(해 봤어요, 로컬 가짜 업스트림). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 설치 전 `npx skills use owner/repo@skill`로 본문 읽기(해 봤어요, 하위 세션 둘 다 사용). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (아이디어) 사내 스킬 저장소는 텔레메트리·감사 대상이 아니므로 저장소 CI에 [[skillspector]] 같은 스캐너를 두고 사용자는 `#ref`로 고정. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- (아이디어) 에이전트에게 스킬 찾기를 맡길 때 find-skills 대신 프로젝트 규칙에 "프로젝트 범위, 설치 전 `skills use`, 스택 적합성 확인"을 적는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]


## Earlier Fieldbook installs

2026-12-04 다섯째 스킬 묶음 정리 때 [[agent-skills]]의 skills CLI 섹션을 이 노드로 옮겼다(정리 담당, agent-skills가 100KB에 가까워짐). 줄은 옮기기 전과 같고, 1.10.1에서 바뀐 것에만 was … until을 달았다. 대부분 `skills@1.9.x`로 다른 스킬 글을 쓰며 본 것이다.

- [[modern-web-guidance]]의 `install`은 내부적으로 Vercel의 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`를 부르고, GitHub에서 배포 레포를 받아 스킬 폴더를 복사한다. 그래서 오프라인에서는 안 된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- Claude Code 안에서 `install -a claude-code -y`를 실행하면 "Agent detected — installing non-interactively"로 묻지 않고 설치되고, 끝 문구는 "Review skills before use; they run with full agent permissions."였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 터미널에서 직접 치면 에이전트 선택과 Project/Global 범위를 묻는다(코드로 확인, 실행하지 않음). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `npx skills@1.9.0 add <소스> --skill <이름> -a claude-code -y --copy`는 프로젝트 범위(`./.claude/skills/<이름>`)로만 설치하고 `skills-lock.json`을 만든다. 실제 `~/.claude`, `~/.agents`는 건드리지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위 설치는 `env -i`와 작업 폴더 안 빈 폴더를 HOME으로 준 상태(`HOME=$W/home`)에서 실행했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `skills add` 끝에 "Review skills before use; they run with full agent permissions."라고 경고한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[diagram-design]]을 skills CLI 1.9.1로 프로젝트 범위 설치했다(`npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes`, 가짜 HOME). `./.claude/skills/diagram-design`에 327개 파일 6.3MB가 복사되고 커밋 SHA가 `skills-lock.json`에 남았다. 요약 문구는 `./.agents/skills/diagram-design`이라고 했지만 그 폴더는 생기지 않았다(1.9.1의 표시 차이, 위 Install paths의 was … until 1.10.1). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 설치 전후 `~/.agents`, `~/.claude/skills`의 수정 시각은 그대로였다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 같은 표시 차이(요약은 `./.agents/skills/<이름>`, 실제는 `./.claude/skills/<이름>`만)가 [[archify]], [[hallmark]], [[ponytail]] 설치에서도 다시 나왔다(was 표시 차이 until skills 1.10.1, per 2026-12-04-skills-cli: 1.10.1은 같은 명령에 `./.claude/skills/<이름>`·`copy → Claude Code`를 보이고 1.9.1로 다시 돌리면 재현된다). [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 텔레메트리: skills CLI 1.9.1은 기본으로 `https://www.skills.sh/tele/t`, `https://www.skills.sh/tele/audit`에 요청하고, `DISABLE_TELEMETRY` 또는 `DO_NOT_TRACK`이 있으면 끈다(패키지 코드로 확인). 1.10부터는 값이 `0`·`false`면 켜짐으로 본다(was "아무 값이나 끔" until 1.10, per 2026-12-04-skills-cli). 보내는 값은 위 Telemetry. [[modern-web-guidance]] `install`도 이 CLI를 부른다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- well-known 출처: [[archify]]는 GitHub이 아니라 `https://archify.si/.well-known/agent-skills/index.json`에서 sha256이 붙은 ZIP을 받고, `skills-lock.json`에 커밋 SHA 대신 digest(`sourceType: "well-known"`)를 남긴다. 클론과 diff로 내용이 같은 것(package.json 제외)을 따로 확인했다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 목록만 보기: `npx -y skills@latest add https://archify.si --list --full-depth` → `Found 2 skills`. `skills@latest`는 1.9.1이었다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- CONFLICT: 2026-12-01-archify(2026-12-01) says `env -i`로 격리하면 사설 루트 인증서 경로(`NODE_EXTRA_CA_CERTS`)까지 빠져 skills CLI가 `fetch failed`를 냈고 그 경로를 넘겨 해결했다; 2026-12-01-hallmark(2026-12-01) says 같은 변수를 넘기지 않은 `env -i` 래퍼에서도 skills CLI 설치(npm 레지스트리, GitHub 클론)가 됐다. (추정) 받는 곳이 달라(archify.si well-known ZIP 대 GitHub·npm) 둘 다 맞을 수 있다. TLS 검사 프록시가 있는 네트워크에서 격리 래퍼를 쓸 때는 이 변수를 넘겨 두면 둘 다 피한다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 스킬 폴더 이름과 앞머리 `name`이 다르면 `--skill` 인자와 설치 폴더 이름은 앞머리 이름을 따른다([[vercel-agent-skills]] 9개 중 5개가 `vercel-` 접두사, 예: `react-best-practices` → `vercel-react-best-practices`). `metadata.json`은 복사하지 않는다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- `npx skills add shadcn/ui`는 `--skill` 없이 레포의 두 스킬을 모두 넣고, 출력에 `shadcn/ui has moved to shadcn-ui/ui`를 낸다. shadcn CLI 자체는 스킬을 설치하지 않는다(소스에 `.claude/` 경로 없음). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- skills.sh 디렉터리 함정: [[taste-skill]] 레포 페이지는 옮겨 간 옛 스킬 이름까지 16개(누적 570만 설치)를 보여 주지만 지금 레포에는 1개뿐이라 `--skill high-end-visual-design`은 `SKILLS_NO_MATCHING_SKILLS`로 실패한다. 옛 스킬은 `Leonxlnx/taste-skill-classics`, `Leonxlnx/imagegen-skills`로 옮겨졌다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- skills.sh 순위(2026-12-04, 전체 1,641,831개): find-skills 1위 4.7M, frontend-design 16위 1.2M, vercel-react-best-practices 55위 958.4K, web-design-guidelines 59위 940.7K. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[ui-ux-pro-max]] 검색 스크립트를 돌리면 프로젝트의 `.claude/skills/ui-ux-pro-max/scripts/__pycache__/`가 생겨 `git status`에 잡힌다. 스킬 폴더를 프로젝트에 두면 스킬 실행 부산물도 레포에 섞인다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 같은 1.9.1 표시 차이가 2026-12-04 다섯째 스킬 묶음의 [[caveman]]·[[context-engineering-skills]] 설치에서도 나왔다(요약 표는 `./.agents/skills/…`, 실제는 `.claude/skills/`뿐). [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- skills CLI 1.9.1은 레포 루트에 `SKILL.md`가 있으면 하위 폴더를 뒤지지 않는다: [[context-engineering-skills]]는 기본 `--list`가 1개, `--list --full-depth`가 26개(예제·템플릿 스킬 포함)였다. 루트 SKILL.md가 있는 모음 레포는 `--full-depth`와 `--skill <이름>`으로 고른다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 스킬 폴더만 복사되는 경로라 플러그인의 다른 부품은 오지 않는다: [[trailofbits-skills]]는 `--list` 97개가 잡히지만 서브에이전트 33개·슬래시 명령 8개·동적 워크플로 12개·훅 3벌은 Claude Code 플러그인으로만 오고 SKILL.md가 없는 insecure-defaults는 받을 수 없으며, [[i-have-adhd]]·[[caveman]]·[[planning-with-files]]도 SessionStart 훅 없이 들어와 항상 켜기가 빠진다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04] [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04] [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 개념과 같은 실험대 비교. 그 노드에 있던 skills CLI 관찰은 2026-12-04에 이 노드의 Earlier Fieldbook installs로 옮겼다.
- [[agent-skills-by-tool]] — 도구별 설치 경로.
- [[skillspector]] — 스킬 파일을 직접 읽는 스캐너(skills.sh 감사와 대비).
- [[tanstack-intent]] — npm 패키지에 실린 스킬(`skills sync`와 같은 계열).
- [[claude-plugins-official]] — 플러그인 마켓(훅·명령·MCP까지 나름).
- [[anthropic-skills]] — 실험에 쓴 `webapp-testing`.
- [[playwright-cli]] — B 세션이 고른 스킬.
- [[vercel-agent-skills]] — 같은 소유자의 스킬 레포(skills.sh 사본 다운로드 대상).
- [[archify]] — well-known 출처 설치.
- [[cautions-medium]] — 94·102·173번, [[cautions-low-2]] 412~414번. 텔레메트리 끄는 변수의 함정은 [[cautions]]의 패턴 줄.
- [[hyperframes]] — 기본 `init`과 `skills update`가 `skills@1.5.13 add … --global --agent claude-code universal --copy`로 HyperFrames 스킬을 깔고, 이때 skills CLI에 `DISABLE_TELEMETRY`를 넘기지 않는다(코드 기준). 2026-12-11 순위와 은퇴한 스킬 14개는 그 노드에 있다. [source: 2026-12-11-hyperframes | as-of: 2026-12-11]
