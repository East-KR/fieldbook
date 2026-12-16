---
name: claude-bughunter
description: Claude-BugHunter(elementalsouls/Claude-BugHunter). 버그 바운티·외부 레드팀 지식을 에이전트 스킬 87개, 슬래시 명령 17개, 표준 라이브러리 파이썬 엔진·CLI(cbh), HackerOne MCP 서버로 묶은 Claude Code 스킬 번들이자 플러그인. 설치 없이 main 8107feb를 읽고 오프라인 검사만 샌드박스에서 돌려, 번들 구조, 스킬 설명 목록의 컨텍스트 비용(약 12,400토큰), 자동 호출이 열린 정도, "681건" 주장, 안전장치가 코드인지 프롬프트인지, 깔면 기기에 남는 것을 정리했다. 큰 스킬 번들을 깔기 전 판단이나 설계 참고가 필요할 때 읽는다.
aliases: ["Claude-BugHunter", "claude-bughunter", "elementalsouls/Claude-BugHunter", "cbh", "claude-bughunter CLI", "BugHunter 스킬 번들", "버그헌터", "hunt-dispatch", "triage-validation", "cbh triage", "hunt.sh", "setup_harness_mcp.py", "HackerOne MCP"]
metadata:
  type: agent-skill
  repo: elementalsouls/Claude-BugHunter
  homepage: none
  license: MIT AND CC-BY-4.0
  tags: [AI, 에이전트 스킬, 플러그인, 레드팀, 보안 감사, 토큰 비용]
  status: partly-tried
  last_verified: 2026-12-16
  sources: [2026-12-16-claude-bughunter]
  goals: [skill-authoring]
  use_when: "(문서 기준) 개인 장비나 격리된 VM에서 허가받은 버그 바운티·외부 레드팀 연구를 할 때. 또는 깔지 않고 큰 스킬 번들의 설계(근거 링크와 report_count 맞추기, 문서 숫자를 코드로 검사하는 check_doc_counts.py, 이름을 해시로만 든 scan_identifiers.py)를 참고하려고 저장소를 읽을 때."
  avoid_when: "(문서 기준) 업무 기기나 일상 개발에 쓰는 Claude Code. 87개 스킬이 모두 모델 자동 호출에 열려 있고 설명 34개가 로그인·OAuth·업로드 같은 일상 낱말과 겹치며, 설명 목록만 약 12,400토큰이 매 대화에 올라간다. 다른 에이전트 설정 파일에 토큰이 평문으로 남으면 안 되는 환경."
  install_risk: high
  cost: "설명 목록 약 12,380~12,387토큰, 플러그인 이름공간 포함 약 12,905토큰(tiktoken 근사, 매 대화). SKILL.md 합계 약 436,639토큰, 스킬 하나 중앙값 4,665. 클론 약 10MB(blob 필터). 설치·실행 시간 미측정"
  evidence: docs-only
---

## Current picture

- Claude-BugHunter는 README가 "A self-contained Claude skill bundle for bug hunting and external red-team work"라고 부르는 저장소로, 스킬 87개(hunt-* 58개), 슬래시 명령 17개, 파이썬 엔진(`engine/`)과 CLI(`cbh`), HackerOne MCP 서버를 함께 담는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 이 노드는 설치 스크립트·플러그인·pipx·hunt.sh·MCP 서버를 돌리지 않고 main 8107feb를 읽은 결과다. 저장소의 오프라인 검사 스크립트, 단위 테스트 765개, `engine.py --mock`, `cbh triage`만 네트워크를 막은 `sandbox-exec`와 가짜 HOME에서 돌렸다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 스킬 설명 87개를 "- 이름: 설명"으로 이으면 52,690자, tiktoken 근사 12,380~12,387토큰이다. Claude Code 문서의 목록 예산(컨텍스트 창의 1%)을 토큰·글자 어느 쪽으로 세도 번들 하나로 넘는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `disable-model-invocation`을 쓴 스킬은 0개이고, 번들 밖 일에 쓰지 말라는 문구는 `hunt-dispatch`의 "Not for direct user invocation." 하나다. 설명 34개가 Next.js·React·OAuth·JWT·업로드·SPA 같은 일상 FE 낱말을 쓴다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- "681"은 5월 v2.0 때 정해 고정한 "패턴 수"이고 저장소 안에서 다시 셀 목록이 없다. 링크로 셀 수 있는 HackerOne 보고서는 633건이고, 무작위 40건 중 37건이 인용 분류와 맞았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 엔진의 범위 판정·디스패치·증거 재현은 코드가 막지만, 대화 속 `/hunt`는 승인을 묻지 않고 "대역 밖에서 확인됐다고 가정"하며, `/autopilot`의 "Safety Guarantees"(초당 1회, 회로 차단기, PUT/DELETE 승인)는 엔진·CLI 코드에서 찾지 못했다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 판정 cond: 개인 장비나 격리된 환경에서 스킬 번들 설계 교재로 읽어 볼 만하고, 업무 기기에는 깔지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, Skills and descriptions, Context cost, The 681 claim, Safeguards, Operator machine, Scripts and advisories, Quality tooling and checks run, Project, Anthropic notes vs official docs, Use cases, Avoid or be careful, Not covered, Related.

## Verdict

- (판정) cond: 근거 링크 규칙, 문서 숫자 검사, 식별자 검사, 테스트 765개처럼 번들 설계는 배울 게 많지만, 설명 목록 비용과 자동 호출 노출, 대화 속 안전장치가 프롬프트·문서뿐이라는 점 때문에 업무 기기에는 깔지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (판정) install_risk high: 기본 `install.sh`가 묻지 않고 `~/.claude/skills`·`commands`·`scripts`에 복사하고 셸 설정 파일에 `source` 줄을 더한다. `--hackerone-mcp`는 환경 변수의 HackerOne 토큰을 다른 에이전트 설정 파일에 평문으로 쓰고 `--uninstall`이 되돌리지 않는다. cautions의 2026-12-16 [[claude-bughunter]] medium·low 줄. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (판정) 저장소 자체 측정(eval/BASELINE.md, Juice Shop 3문제)에서 스킬을 켠 쪽은 3/3으로 같고 턴 +1, 비용 +$0.076이었다. 저자들은 "pipeline soundness"를 쟀을 뿐 "skill value"는 아니라 적고, 엔진에서는 스킬을 꺼 둔다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (판정) 다시 볼 조건: 모델 자동 호출을 막는 설정이 번들 기본값이 되고, 대화 흐름의 속도 제한이 코드로 옮겨지고, 스킬이 결과를 낫게 만든다는 측정이 나올 때. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (판정) [[decepticon]]이 컨테이너·에이전트 그래프를 직접 띄우는 자율 공격 플랫폼이라면, 이 번들은 이미 쓰는 코딩 에이전트에 스킬을 더하는 길이다. 위험이 컨테이너 권한보다 내 에이전트의 컨텍스트와 설정 쪽에 있다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## What it is

- 한 저장소가 스킬 번들(`skills/` 87개, `commands/` 17개), Claude Code 플러그인(`.claude-plugin/plugin.json` 2.1.1), PyPI 패키지 `claude-bughunter`(`cbh`, 2.1.0), 자동화 엔진(`engine/`)을 겸한다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 파이썬 의존성은 `pyproject.toml`의 `dependencies = []`이고 `requests`는 선택(없으면 urllib). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 엔진은 scope → recon → rank → map을 기본으로 하고 `--hunt`일 때만 hunt → validate → report로 간다. hunt는 `claude -p` 헤드리스 에이전트에게 맡긴다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `scripts/hunt.sh`의 `hunt <이름>`은 `~/Targets/<이름>/` 작업 폴더 틀을 만드는 셸 함수이고 네트워크를 쓰지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `docs/disclosed-reports/`에 HackerOne 보고서 링크를 분류별로 모은 마크다운 48개가 있다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `docs/credits.md`: 원작 58, 커뮤니티 PR 20, shuvonsec/claude-bug-bounty(MIT)에서 가져온 기초 스킬 8(bb-methodology, bug-bounty, triage-validation, report-writing, security-arsenal, web2-recon, web3-audit, meme-coin-audit)과 명령 12(`/hunt`, `/autopilot` 포함). 합계 줄은 87인데 더하면 86이다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- CONFLICT: `NOTICE`는 "does NOT redistribute upstream community skills directly"라 적고, `docs/credits.md`는 "vendored directly into skills/ and commands/"라 적는다(둘 다 main 8107feb). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Skills and descriptions

- 분류(`scripts/gen_skill_catalog.py` 규칙): hunt-* 58, 기업 플랫폼 공격 10, 보고·검증 7, 방법론 7, 정찰·OSINT 5. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 본문 토큰(o200k 근사): hunt-* 23.4만, 기업 플랫폼 6.1만, 보고·검증 3.2만, 방법론 6.1만, 정찰 4.9만. 가장 큰 `osint-methodology` 1,640줄·약 23,083토큰. 500줄 넘는 스킬 11개(린터 경고). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 머리말 키: `name`, `description`, `sources`(87), `report_count`(67), `curation`(3), `triggers`·`version`(2). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 설명 길이: 합 52,690자, 평균 606, 중앙값 599, 최대 `hunt-auth-bypass` 1,016, 최소 `hunt-misc` 114. 200자 구간 분포 4/9/31/21/19/3. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 설명 73개가 "Use when/for/BEFORE" 호출 조건을, 14개가 이웃 스킬이 맡는 범위("owned by")를 적는다(예: `hunt-spa-api`는 빌드 산출물 노출은 `hunt-source-leak`, API 버전 목록은 `hunt-shadow-api`가 맡는다고 적음). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 참조 그래프: 스킬당 평균 6.4개 스킬 이름을 가리킨다. 많이 가리켜지는 쪽 `triage-validation` 51, `security-arsenal` 31, `bug-bounty` 26(셋 다 가져온 기초 스킬). `hunt-dispatch`는 74개를 가리킨다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `hunt-dispatch`(`SKILL.md:135-176`)는 대상 지문 → 우선순위 → 플랫폼 스킬 8개 상한으로 고르고, WAPT 모드(`:229-262`)는 60개 목록을 다 불러오라고 적는다. 적힌 대로 합치면 레드팀 세트 약 73,534토큰, WAPT 약 250,302토큰. 실제 호출 수는 돌려 보지 않았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Context cost

- Claude Code 문서(2026-12-16): 평소에는 스킬 설명만 컨텍스트에 오르고 본문은 부를 때 실린다. 목록 예산은 "1% of the model's context window", 항목당 1,536자 상한(`skillListingMaxDescChars`), 넘치면 덜 부르는 스킬의 설명부터 빼고 이름은 남긴다. 예산은 `skillListingBudgetFraction`이나 `SLASH_COMMAND_TOOL_CHAR_BUDGET`으로 바꾼다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 문서는 예산을 글자 예산이라 부르지만 1%를 글자로 바꾸는 식은 적지 않는다. 100만 토큰 창 1% = 1만, 20만 창 = 2,000으로 쳐도, 설명 5.3만 자·1.2만 토큰은 어느 쪽으로든 넘는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 저장소도 `engine/agent.py:25`에 스킬을 켜면 "~12-15k tokens/agent"가 들고 능력은 거의 늘지 않는다고 적어 헤드리스 에이전트에서는 스킬을 끈다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 설명 84개가 공격 쪽 어휘를 쓰고, 34개는 일상 FE 낱말도 쓴다(login/auth 27, API 16). (추정) 로그인·OAuth·업로드를 다루는 업무 대화에서 공격 스킬이 불릴 수 있다. 실행해 확인하지 않았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## The 681 claim

- README:5는 "681 disclosed-report patterns (633 now individually cited & auditable)", README:37·:275는 "681 disclosed HackerOne reports"라 적는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 681은 `CHANGELOG.md:496` "574 → 681"(v2.0, 2026-05-26)에서 정해 고정한 값이고, `research/reports/README.md:68`은 사람이 정한다고 적는다. `check_doc_counts.py`는 681을 검사하지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 패턴 파일 48개의 HackerOne 링크: 파일별 고유 합 639, 전체 고유 633, 두 파일 이상 6. 파일이 있는 스킬은 `report_count`와 링크 수가 모두 같다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 패턴 파일이 없는 스킬 19개 중 11개가 `report_count`를 적었고 합 43, 본문에도 HackerOne 보고서 링크가 없다. 린터 검사(`lint_skills.py:261-284`)는 파일이 있을 때만 돈다. 67개 `report_count` 합은 682다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 시드 20261216으로 633건에서 40건을 뽑아 공개 JSON(`hackerone.com/reports/<번호>.json`)을 받았다: 40건 모두 열림, 37건 분류 맞음, 3건 어긋남(DOM XSS·postMessage 보고서가 `hunt-rce` "Further disclosed reports (this class)"에, `graphql_secret_token` 낱말만 있는 보고서가 `hunt-graphql`에), 14건은 제목만 공개. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 표본 40건 중 17건이 2020년까지 공개된 보고서다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Safeguards

- 코드가 막음: `engine/scope.py:321-327` 제외 우선·기본 거부(샌드박스 실행으로 IN/OUT/OUT 확인), `cbh scope import`는 애매한 자산을 규칙으로 만들지 않음, `engine.py:288` 범위 밖에 hunt 에이전트를 보내지 않음, `verifier.py:7-25` 깨끗한 GET 한 번만 재현, `recon.py:726` `--allow-intrusive` 없으면 GET 외 생략, HackerOne MCP는 읽기 전용 도구 7개뿐(제출 도구 없음). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 엔진 hunt 에이전트는 `claude -p --permission-mode bypassPermissions --allowedTools "Bash(curl:*) Bash(python3:*) …"`(`agent.py:28-35`). Claude Code 문서상 `--allowedTools`는 묻지 않고 실행할 목록이고 제한은 `--tools`이며 "Allow rules have no effect in bypassPermissions". (추정) 허용 목록이 이 에이전트를 묶지 못한다. 범위는 프롬프트(`engine.py:76-90`)와 사후 `_scope_audit`. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 프롬프트만: `commands/hunt.md:44-49` "Authorization is assumed to be established out-of-band", `/scope`, `triage-validation` 7가지 질문, `hunt-dispatch:338-365` 서브에이전트 범위 상속. 대화형 Claude Code에서 실제로 멈추는 것은 Claude Code의 셸 명령 승인이다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 문서만: `commands/autopilot.md:63-70` "Safety Guarantees"(1 req/sec, circuit breaker, PUT/DELETE 승인). `engine/`·`cbh/`에서 강제 코드를 찾지 못했다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `cbh triage`(`cli.py:680-830`, 저자 주석 "heuristic ceiling")는 9줄짜리 합성 글(`example.com`, `GET /profile`, 증거 없음)을 7개 질문 모두 YES로 통과시켰다. Q3는 `target:`·`scope`·`asset:` 낱말이 있으면 통과한다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Operator machine

- `install.sh` 기본: `~/.claude/skills/` 87개, `~/.claude/commands/` 17개 복사(:212-229), 같은 이름·다른 내용이면 `~/.claude/install-backups/<시각>-XXXXXX`에 백업(:168-176), `~/.claude/scripts/hunt.sh` 백업 없이 덮어씀(:232-236), `--no-shell` 없으면 `$ZDOTDIR/.zshrc`→`~/.zshrc`→`~/.bashrc` 중 하나에 주석+`source` 두 줄(:238-263), 매니페스트 `~/.claude/.skill-manifests/claude-bughunter.txt`(:268-277). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `install.ps1`은 `-NoProfile` 없으면 PowerShell `$PROFILE`에 dot-source 줄을 더하고(:306-338), `-Uninstall`은 그 두 줄만 지우고 `.bak`을 남긴다(:232-248). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `--all`은 실행 파일·설정 폴더를 찾아 `~/.agents/skills`, `~/.hermes`, `~/.gemini/config`에도 복사하고(:145-164, :287-342), `~/.agents` 복사본은 1,024자 넘는 설명을 자른다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `--burp-mcp`/`--hackerone-mcp` → `setup_harness_mcp.py`: `~/.claude.json`에서 Burp MCP를 찾아(:32) `~/.config/opencode/opencode.json`, `~/.codex/config.toml`, `~/.gemini/config/mcp_config.json`에 쓰고 `.bak-<시각>-NNN`을 남긴다. `HACKERONE_API_*` 환경 변수가 있으면 값을 평문으로 쓴다(:90). Hermes는 출력만. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `--uninstall`(:79-134): 매니페스트대로 지우고 이상한 줄은 건너뜀(:95-98, #282), 다른 번들이 가진 스킬은 남김, rc 두 줄은 `sed`로 지우고 `.bak`, 설치 백업은 남김, MCP 설정과 토큰은 되돌리지 않음. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (추정) `install.sh:221`은 같은 이름의 명령이 심볼릭 링크면 백업을 건너뛰고 `:226` `cp`가 링크 대상에 덮어쓴다. 설치기는 돌리지 않았고 임시 폴더에서 `cp` 동작만 확인했다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 플러그인: README:54 "no files copied into ~/.claude/"와 달리 Claude Code 문서는 `~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`에 복사한다고 적는다. `enabledPlugins`에 기록, 제3자 마켓 자동 업데이트 기본 꺼짐. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 플러그인 MCP: `plugin.json`의 `python3 ${CLAUDE_PLUGIN_ROOT}/mcp/hackerone/server.py`. 서버는 시작 때 네트워크 없이 stdin만 기다리고, 공개 도구는 `hackerone.com/graphql`, 로그인 도구는 Basic 인증으로 `api.hackerone.com/v1/hackers`에 간다. 토큰은 `userConfig` `sensitive`라 자격 증명 저장소. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 쓰면서 생기는 것: `~/Targets/<이름>/`, `~/.bughunter-engagements/`, `~/.cache/claude-bughunter/`, `~/.claude/bughunter/`(메모리·공격 지표). uninstall이 지우지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 스킬 본문의 설치 지시: `pip install` 14개 스킬 38줄, `brew` 11개 21줄, `go install` 7개 9줄, `npm -g` 2개 3줄, `git clone` 8개 9줄, `docker run` 3개 13줄. `web2-recon`(`SKILL.md:18-19`)은 API 키를 `~/.zshrc`에 export로 더하라고 적는다. 도구는 `~/tools`, `~/wordlists`, `~/nuclei-templates`를 가정. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Scripts and advisories

- `skills/offensive-osint/scripts/`: `secret_scan.py`(오프라인 정규식 48개), `h1_reference.py`(`hackerone.com/graphql`, 브라우저 같은 User-Agent·Origin·Referer, :49-54), `dashboard.py`(`127.0.0.1:8765`, `--host 0.0.0.0` 가능, `h1_reference.py`를 하위 프로세스로). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 보안 권고 5건(2026-11-25~29, 모두 고쳐졌다고 적힘): GHSA-pmmw-qpcm-xcgj high(엔진 탐색이 테스트 사이트 URL에 심은 셸 명령을 실행), GHSA-4wf7-g5hc-fwv5·GHSA-vf2h-gj32-wqpj medium(대시보드 Host·Origin 미확인, DNS 리바인딩으로 로컬 파일 읽기·비밀값 유출), GHSA-9583-mjmp-hpcj medium(URL 권한의 백슬래시로 범위 검사 우회), GHSA-7r2g-4cwq-g66g low(스킬이 지금은 PyPI에서 격리된 이름을 `pip install`하라고 시킴). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 이슈 #442(2026-12-12, 열림): v2.1.0 태그(c73e5b3)가 main보다 약 93커밋 뒤라 공개된 권고 수정이 없다고 지적, v2.1.1은 2026-12-15. PyPI는 2.1.0(2026-11-27). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Quality tooling and checks run

- 돌리기 전 각 스크립트 코드를 읽어 네트워크 호출과 홈 폴더 쓰기가 없는지 확인했다. 실행은 저장소 복사본에서 `sandbox-exec`(바깥 네트워크 거부, 쓰기는 작업 폴더 scratch·/private/tmp만), `env -i`, 가짜 HOME, `/usr/bin/python3`. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `lint_skills.py`: 87개, 오류 0, 경고 11(500줄 초과). 파일 설명(:13)은 오류라 하고 코드(:327-328)는 경고만. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `check_doc_counts.py`: 문서 주장 55개 + 구조 합 2 + 배너, 오류 0. `scan_identifiers.py`: 파일 472개, 일치 0, denylist 7개(해시로만 보관). `gen_skill_index.py --check`, `gen_skill_catalog.py --check`, `engine/skill_map.py` 통과. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `unittest`: engine 454 OK(skip 1), tests 296 OK(skip 4, 설치기를 돌리는 `test_installer_backup_paths.py` 제외), scripts 12, research/reports 3, 합 765. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `engine.py --mock --hunt`(localhost 예제): surface 3, candidates 2, confirmed 1. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 돌리지 않음: `install.sh`, `install.ps1`, `/plugin install`, `pipx install`, `hunt.sh`, MCP 서버, 대시보드, eval 하네스, `scripts/test_uninstall_safety.sh`. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Project

- 별 38,774, 포크 3,615, 2026-05-05 생성, 커밋 501(github-actions 별 그래프 갱신 126, Claude 공동 작성 표기 168). "Sachin Sharma" 281 = elementalsouls 188 + injectifytest 93. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 월별 커밋 5월 69, 6월 71, 7월 7, 8월 49, 9월 31, 10월 34, 11월 144, 12월 96. 이슈 86(열림 8), 최근 34건 닫기 중앙값 18.4시간, PR 354(머지 170). 릴리스 v2.0(05-25), v2.1(06-05), v2.1.1(12-15). 후원 ApiSmart, ThreatWatch360. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 라이선스: `*.py`·`*.sh` MIT, `*.md` 문서·단어 목록·정규식·루브릭 CC BY 4.0(README:342-345). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Anthropic notes vs official docs

- README:212가 링크한 support 글 14604842는 2026-12-16에 "Cyber Verification Program" 페이지(2026-10-06 갱신)로 열리고, README가 인용한 "vulnerability exploitation or offensive security tooling development" 문구가 없다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- README는 CVP를 "free"라 하지만 페이지는 무료라 적지 않고 "It isn't available on the Free plan"이라 적는다. 조정 불가 목록도 README(대량 데이터 유출, 랜섬웨어)와 페이지(데이터·기기 대량 파괴, DoS, 물리 피해, 갈취, 선거 개입, 악의를 밝힌 요청)가 다르다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 모델 전환 안내는 공식 페이지와 맞다: Opus 5·5.5의 익스플로잇 생성·바이너리 취약점 스캔·침투 테스트 요청은 Opus 4.8로 넘어갈 수 있고 답한 모델이 표시된다. 끄기는 Settings > Capabilities, Claude Code는 Config > MODEL & OUTPUT. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Use cases

- (일부만) 큰 스킬 번들을 설계할 때 `report_count`·링크 맞추기, `check_doc_counts.py`, `scan_identifiers.py`를 빌려 온다. 세 스크립트는 샌드박스에서 돌려 봤고 다른 저장소에 옮겨 보지는 않았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- 내 스킬 목록의 컨텍스트 비용을 잴 때 설명을 이어 붙여 글자 수와 tiktoken 토큰을 세고 창의 1%와 견준다(이 번들로 해 봄). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (아이디어) 회사 기기 점검: 스킬 폴더(`~/.claude/skills/hunt-*`, 매니페스트), 셸 설정의 `scripts/hunt.sh`, `~/.claude/plugins/cache/*/claude-bughunter`, 다른 에이전트 MCP 설정의 `HACKERONE_API` 순서로 확인한다. 돌려 보지 않았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- (아이디어) 스킬 이름·설명을 바깥 테스터가 먼저 보는 자리 목록으로 읽어 우리 앱 점검 순서(JS 번들·소스맵, 로그인·OAuth, 업로드, CORS, GraphQL)를 정한다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- AI가 붙인 인용을 확인할 때 링크를 세어 헤드라인과 맞추고 시드를 고정한 표본을 공개 페이지로 대조한다(40건으로 해 봄). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Avoid or be careful

- 업무 기기의 Claude Code에 깔지 않는다: 87개 모두 자동 호출 가능, 일상 FE 낱말과 겹침, 설명만 약 12,400토큰. 세션 단위로 끄려면 `--disable-slash-commands`(스킬·명령), `--strict-mcp-config`(플러그인 MCP 건너뜀)가 CLI 문서에 있다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- `--hackerone-mcp`를 쓸 때 설치 셸에 `HACKERONE_API_*`가 있으면 다른 에이전트 설정 파일에 평문으로 남고 uninstall이 지우지 않는다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]
- pipx로 받는 PyPI 2.1.0에 11월 보안 수정이 들어 있는지 확인되지 않았다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Not covered

- 실제 대화에서 모델이 스킬을 얼마나 자주 부르는지, 범위 확인·7가지 질문·속도 제한을 지키는지(실행 안 함). Claude 토크나이저로 잰 정확한 토큰 수. 목록이 넘칠 때 어떤 설명이 먼저 빠지는지. 681개 패턴 목록. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]

## Related

- [[agent-skills]], [[claude-code]], [[plugin-format]], [[decepticon]](자율 공격 플랫폼, 다른 길), [[trailofbits-skills]](보안 감사 스킬 묶음), [[skillspector]](스킬 설치 전 정적 점검), [[mcp]].
