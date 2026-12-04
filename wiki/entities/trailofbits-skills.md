---
name: trailofbits-skills
description: Trail of Bits(보안 감사 회사)의 에이전트 스킬 마켓플레이스 trailofbits/skills. 플러그인 47개·스킬 97개로 Semgrep·CodeQL 스캔, 차등 보안 리뷰(differential-review), 오탐 검증(fp-check), 위험한 기본값 감사(insecure-defaults) 등을 준다. 취약점 12개·미끼 3개를 심은 React + Express 예제에서 스킬 9개를 넣은 세션과 안 넣은 세션의 A/B, Semgrep 스킬+fp-check 실행 결과, run-scans.sh의 글롭 확장 버그, CC BY-SA 라이선스를 볼 때 읽는다.
aliases: ["trailofbits/skills", "Trail of Bits Skills", "Trail of Bits skills marketplace", "트레일 오브 비츠 스킬", "ToB skills", "static-analysis", "semgrep skill", "semgrep 스킬", "run-scans.sh", "differential-review", "fp-check", "insecure-defaults", "sharp-edges", "variant-analysis", "supply-chain-risk-auditor", "audit-context-building", "codeql skill", "sarif-parsing", "보안 감사 스킬", "security audit skills"]
metadata:
  type: agent-skill
  repo: trailofbits/skills
  homepage: https://github.com/trailofbits/skills
  license: CC-BY-SA-4.0
  tags: [AI×FE, 에이전트 스킬, 코드 리뷰, 보안 감사, 플러그인, 서브에이전트]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-trailofbits-skills]
  goals: [code-review]
  use_when: "정적 분석(Semgrep)을 승인 단계·실패 기록(scans.json)·SARIF와 함께 절차로 붙이고 싶을 때, 스캐너가 낸 많은 지적을 fp-check로 진짜/오탐으로 가를 때(24건 중 22건 오탐을 맞게 거름, 1회). 스킬 이름을 불러 명시적으로 쓸 때만 절차가 돌았다."
  avoid_when: "'보안 문제 찾아 줘' 같은 평소 요청의 결과가 좋아지길 기대할 때(스킬 9개 세션과 스킬 없는 세션 모두 12/12, 1회). run-scans.sh를 FE 프로젝트 루트에서 돌릴 때(*.js·*.ts가 vite.config.js 등으로 펼쳐져 언어별 룰셋이 대부분의 소스를 건너뜀). 스킬 파일을 고쳐 공유할 계획인데 CC BY-SA 조건을 확인하지 않았을 때."
  install_risk: medium
  cost: "skills CLI 9개 2.3초·1.1MB. 같은 과제 A/B: 스킬 9개 220.2초·캐시 읽기 841,159(스킬 없음 229.0초·737,730). semgrep+fp-check 명시 355.7초(1.55배)·캐시 읽기 3,341,450(4.5배)·폴더 안 .venv 586MB. 직접 Semgrep venv 4.1초·285MB, 스캔 12.0초"
  evidence: one-run
---

## Current picture

- Trail of Bits가 감사 절차를 Claude Code 플러그인 마켓플레이스로 공개한 레포다. 플러그인 47개, SKILL.md 97개(테스트용 2개 제외), 서브에이전트 33개, 슬래시 명령 8개, 동적 워크플로(JS) 12개, 훅 3벌, `.mcp.json` 1개. CC-BY-SA-4.0, 별 8,634, main 149d7b2(2026-11-12). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- FE·Node 코드에 맞는 것은 semgrep(static-analysis), differential-review, fp-check, insecure-defaults, sharp-edges, supply-chain-risk-auditor 정도이고 나머지는 C/C++·Rust·스마트 컨트랙트·퍼징·바이너리 쪽이다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 취약점 12개(저장형 XSS, 경로 조작, SSRF, 권한 빠진 환불, 하드코딩 PG 키, 대체 비밀값, `VITE_` 관리자 토큰, 오픈 리다이렉트, CORS 반사, 스택 노출, 비상수 시간 비교, fail-open)와 미끼 3개를 심은 order-admin + Express 5.2.1 예제를 만들고 curl·headless로 모두 재현했다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- "이 코드의 보안 문제를 찾아 보고해 줘": 스킬 없음(A)과 스킬 9개(B) 모두 12/12, 미끼 오탐 0. B는 differential-review·fp-check SKILL.md를 읽고 `which semgrep codeql`이 비자 직접 리뷰를 골랐다(보고서 파일·git blame·fp-check 단계 안 함). 시간 229.0초 대 220.2초, B 캐시 읽기 +14%(1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- semgrep 스킬의 `run-scans.sh`만 직접 돌리면(run all, 룰셋 9개) 4/12 + 부분 1(V3은 응답 쓰기로만), 미끼 D2 오탐 1, elttam INFO 10건(라우트 목록). `p/express`·`p/angular`는 레지스트리 404. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- "semgrep 스킬로 스캔하고 fp-check로 가려 줘"(C): 승인 단계를 지키고 폴더 안 venv에 Semgrep 1.188.0을 깔아 돌렸다. fp-check가 24건을 진짜 2(V1, V5)·오탐 22(라우트 목록 10, `.claude/skills/` 스킬 스크립트에 걸린 Apiiro 악성 코드 룰 12)로 맞게 갈랐고, 놓친 후보 9개를 따로 적어 11/12를 언급했다. 355.7초(1.55배), 캐시 읽기 4.5배(1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: `run-scans.sh` 556행 `for g in $includes`가 `set -f` 없이 글롭을 펼쳐, 프로젝트 루트에서 돌리면 `*.js`가 `vite.config.js`로 바뀌어 JS 룰셋이 12개 중 7개 파일만 봤다(서버 `.js` 전부 빠짐). TS 루트의 `vite.config.ts`도 같다. `coveredNothing`에 걸리지 않는다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, License, Use cases, Related.

## Verdict

- (판정) 평소 보안 리뷰 요청에는 깔아 두는 효과가 없었다: 같은 모델·같은 과제에서 스킬 9개 세션과 스킬 없는 세션이 모두 12/12·미끼 오탐 0이었고, 스킬 쪽은 SKILL.md 두 개를 읽은 만큼 캐시 읽기만 14% 늘었다(1회). 작은 JS 코드는 LLM이 끝까지 읽고 재현하는 쪽이 이미 강하다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) 쓸 곳은 "절차·기록"이다: 스킬 이름을 부르면 semgrep은 승인 전 스캔하지 않고, 404 룰셋을 바꾸고, `rulesets.json`·`scans.json`·SARIF를 남겼으며, fp-check는 24건 중 22건 오탐을 근거와 함께 맞게 걸렀다(1회). CI·감사 기록이 필요한 팀, 스캐너 결과를 줄여야 하는 사람에게 맞다. [[code-review]]의 다른 리뷰 스킬보다 결정적 도구 연동과 오탐 검증이 두드러진다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) Semgrep 단독은 1차 거르개로만: 12개 중 4개(XSS, 경로 조작, 하드코딩 키, CORS)를 위치와 함께 잡았지만 권한·대체 비밀값·`VITE_` 노출·fail-open·구조 분해한 리다이렉트를 놓쳤고 `basename`으로 막은 미끼를 짚었다(1회). LLM 리뷰와 함께 돌려 서로 맞춰 본다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) `run-scans.sh`는 프로젝트 루트 밖에서 돌리거나 `scans.json`의 `filesScanned`를 확인한다: 루트의 `vite.config.js`가 `*.js`를 대신해 서버 코드가 언어별 룰셋에서 빠졌고, 하위 세션은 이를 "The server scan flagged nothing"으로만 읽었다(재현함). FE 프로젝트 루트에는 거의 늘 `*.config.js`·`*.config.ts`가 있다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) install_risk medium: skills CLI로 스킬만 넣으면 프로젝트 안에서 끝나고 설치 스크립트·텔레메트리는 없었다. 다만 semgrep 스킬은 스캔 때 외부 룰 저장소(Trail of Bits AGPL-3.0, elttam, Apiiro)를 버전 없이 clone하고, Semgrep CLI는 `--metrics=off`여도 `~/.semgrep/settings.yml`(익명 ID)·`~/.cache/semgrep_version`을 쓴다. supply-chain-risk-auditor는 의존성 이름을 npm·OSV·deps.dev·Scorecard·GitHub API로 보낸다. 플러그인으로 깔면 gh-cli·modern-python SessionStart 훅이 PATH shim을 넣고, zeroize-audit `.mcp.json`은 `uvx --from git+https://github.com/oraios/serena`(main, 버전 없음)다. 주의점: [[cautions-medium-2]] 166번(`run-scans.sh` 글롭), [[cautions-low-2]] 341~346번(Semgrep 익명 ID, 버전 없는 룰 저장소·MCP 서버, PATH shim 훅, 레지스트리 조회, CC-BY-SA). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) 비용: 스킬 설치는 2.3초·1.1MB로 작지만, Semgrep 단계를 거치면 같은 코드에서 시간 1.55배·캐시 읽기 4.5배·개발자 답 1번·폴더 안 `.venv` 586MB였다(1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) 같은 실험대 다른 보안 도구와는 층이 다르다: [[skillspector]]는 설치할 스킬 폴더, [[agentshield]]는 에이전트 설정, [[pipelock]]은 실행 중 트래픽을 보고, 이 레포는 내 앱 코드를 감사한다. (아이디어) 이 레포 스킬을 깔기 전에 [[skillspector]]로 훑는다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## What it is

- README 분류: Code Auditing 19, Development 12, Verification 9, Smart Contract Security 2, 그 밖 5(Malware Analysis, Reverse Engineering, Mobile Security, Team Management, Tooling 각 1). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- semgrep 스킬: 언어 감지 → 룰셋 선택 → 승인(HARD GATE, "User asked for scan, that's approval"을 합리화로 금지) → `scripts/run-scans.sh` → SARIF 병합. 원칙 1이 "Always use `--metrics=off`"이고 스크립트가 모든 명령에 붙인다. 외부 룰셋을 "REQUIRED"로 적는다. 승인 없는 `/static-analysis:semgrep-scan` 동적 워크플로도 있다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- differential-review: 위험도(HIGH/MEDIUM/LOW)·코드베이스 크기별 전략, git blame, 호출자 수로 재는 blast radius, 테스트 커버리지, 공격 모델링(`differential-review:adversarial-modeler` 에이전트), 마크다운 보고서 파일 필수("Output report only to chat" 금지). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- fp-check: 버그마다 Step 0(주장 재진술) → Standard/Deep 검증 → TRUE/FALSE POSITIVE. "LLMs are biased toward seeing bugs and overrating severity"를 합리화 표에 둔다. 플러그인 설치 시 Stop·SubagentStop 프롬프트 훅이 단계 누락을 막는다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- insecure-defaults: 대체 비밀값, 기본 계정, fail-open, 약한 암호, 허용적 접근(CORS `*`), 디버그 노출을 후보로 모으고 파일마다 반박 검증자를 붙인다. SKILL.md가 없고 `/insecure-defaults:audit` 명령 + 동적 워크플로(sonnet·opus 지정)라 skills CLI로 설치되지 않는다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- sharp-edges: 잘못 쓰기 쉬운 API(JWT `alg: none`, 느슨한 비교, 프로토타입 오염, ReDoS 등) 언어별 참고 문서. supply-chain-risk-auditor: 의존성 권고·버려진 저장소·npm 게시자 집중·설치 스크립트. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## How to run

- 플러그인(전역): `/plugin marketplace add trailofbits/skills`, Codex `codex plugin marketplace add trailofbits/skills`. 실행하지 않았다(Fieldbook 규칙). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 프로젝트 범위 스킬만: `npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill codeql --skill sarif-parsing --skill sharp-edges --skill differential-review --skill fp-check --skill variant-analysis --skill audit-context-building --skill supply-chain-risk-auditor -y` → `.claude/skills/` 9개와 `skills-lock.json`, 2.3초, 1.1MB. `--list`는 97개를 보여 준다. 에이전트·훅·명령·동적 워크플로는 오지 않는다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- Semgrep 직접: `uv venv .venv-semgrep && uv pip install --python .venv-semgrep/bin/python semgrep==1.186.0`(4.1초, 285MB), `bash run-scans.sh --target <abs> --output-dir <abs> --mode run-all --rulesets rulesets.json`(12.0초). 병합은 `uv run --no-project merge_sarif.py raw results/results.sarif --scans scans.json`. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Observed results

- 첫 직접 스캔은 9개 모두 성공인데 파일 0개였다: 예제에 `.git`이 없어 Semgrep이 상위 Fieldbook `.gitignore`(`work/*`)를 따랐다. 스크립트가 `coveredNothing`에 9개를 모두 적었다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 자기 `.git`이 있는 복사본 결과: `p/secrets` 1, `p/security-audit` 1, Trail of Bits 룰 0, elttam 10(INFO, partial), Apiiro 0, `p/javascript` 5, `p/nodejs` 4, `p/react` 1, `p/express` 실패(404). 병합 16건. `p/expressjs`·`p/typescript`·`p/owasp-top-ten`을 더해도 새 지적 없음. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- A/B 사용량(전사 합): A API 13·도구 12·캐시 읽기 737,730·캐시 쓰기 54,805·출력 23,805, B API 13·도구 13·841,159·65,566·21,679. B는 한국어 요청에 영어로 답했다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- A·B 모두 `fetch`가 `data:` URL을 받는 것을 확인해 SSRF를 API 도메인 XSS로 넓혔고, 심지 않은 맞는 지적(환불 금액·상태·PG 응답 미확인, CSV 수식 주입, 번들 속 전화번호)을 냈다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- C 1턴 149.3초(API 15, 도구 15): Semgrep 1.188.0 설치, `XDG_CONFIG_HOME=.venv/xdg`, 룰셋 `--validate`로 `p/express` 404 발견 → `p/expressjs`, 승인 질문. 2턴 206.4초(API 18, 도구 17): 스캔·병합·fp-check. 합 캐시 읽기 3,341,450·캐시 쓰기 124,102·출력 32,201. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- C는 "개발자 답"이 다른 에이전트를 거쳐 왔다는 이유로 승인 여부를 따졌고 "스캔은 읽기 전용"이라 진행한다고 답에 적었다. 경로 조작에 "`../../.env` 같은 요청이 통할 수 있다"고 쓴 것은 틀렸다(send의 dotfiles 기본값으로 막힘). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Limits and gotchas

- `run-scans.sh` 글롭 확장: 실행 위치(cwd)에 `*.js`·`*.ts`와 맞는 파일이 있으면 `--include=*.js`가 `--include=vite.config.js`로 바뀐다. 같은 대상을 작업 폴더에서 돌리면 12파일, 프로젝트 루트에서 돌리면 7파일이었다. 레포에 이슈는 올리지 않았다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 룰셋 표(`references/rulesets.md`)의 `p/express`·`p/angular`는 Semgrep 레지스트리에서 HTTP 404였다(실제 이름 `p/expressjs`). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 스킬을 `.claude/skills/`에 두면 그 스크립트도 스캔 대상이 된다: Apiiro 악성 코드 룰이 `run-scans.sh`의 `eval`, CodeQL 테스트의 `bash -c` 등 12건을 ERROR로 잡았다(fp-check가 오탐 처리). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- skills CLI 설치는 플러그인 일부만 준다: `sharp-edges-analyzer`·`adversarial-modeler`·fp-check 에이전트, fp-check Stop 훅, insecure-defaults 명령·워크플로가 빠진다. 이번 A/B·C는 이 상태로 돌렸다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- differential-review는 `issue-writer` 스킬과 연계하라고 적지만 레포에 그 스킬은 없다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- modern-python SessionStart 훅은 gh-cli와 달리 중복 확인 없이 매번 `CLAUDE_ENV_FILE`에 PATH 줄을 덧붙인다(gh-cli 주석은 약 8KB에서 잘리면 Bash가 모두 실패한다고 적음, 코드 기준). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Security and privacy

- 설치 스크립트·텔레메트리 코드는 찾지 못했다. semgrep 스크립트는 모든 명령에 `--metrics=off`를 붙인다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- Semgrep CLI는 `--metrics=off`로 돌려도(그리고 `--version`만으로도) 설정 폴더(HOME 또는 `XDG_CONFIG_HOME`) 아래 `~/.semgrep/settings.yml`(`anonymous_user_id`, `has_shown_metrics_notification`)과 버전 확인 응답 `~/.cache/semgrep_version`(822바이트)을 썼다. 하위 세션 C는 `XDG_CONFIG_HOME`만 폴더 안으로 돌려 캐시 파일이 HOME에 남았다(지움). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 외부 통신(코드 기준): semgrep 스킬은 semgrep.dev 레지스트리와 GitHub(외부 룰 clone), supply-chain-risk-auditor는 registry.npmjs.org·api.npmjs.org·api.osv.dev·api.deps.dev·api.scorecard.dev·api.github.com·pypi.org·proxy.golang.org. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- CodeQL 스킬: macOS 빌드 실패 시 `brew install llvm make`·Rosetta 설치를 AskUserQuestion으로 묻고, Python 빌드 보정에 `pip install -r requirements.txt`가 있다. sarif-parsing 문서에 `npm install -g ajv-cli` 예시가 있다(실행 안 함). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## License

- 레포 전체가 CC-BY-SA-4.0이다(스크립트 포함). 고친 SKILL.md·스크립트를 공유하면 출처 표시와 같은 라이선스가 필요하다(법률 조언 아님). 스캔 때 받는 Trail of Bits Semgrep 룰은 따로 AGPL-3.0이고 스캔 폴더 `repos/`에 받았다가 지우라고 되어 있다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Use cases

- PR 전 Semgrep 한 번 + LLM 리뷰를 함께 돌려 서로 놓친 것을 맞춘다(해 봄: Semgrep 4/12, LLM 12/12). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 스캐너 결과를 fp-check로 줄인다(해 봄: 24건 → 진짜 2). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (아이디어) 인증·결제·외부 호출을 건드리는 PR에만 differential-review를 명시적으로 부른다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (아이디어) 배포 전 설정 파일에 `/insecure-defaults:audit`(플러그인 필요). 이번 예제의 대체 비밀값·fail-open이 이 플러그인이 노리는 종류다. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Related

- [[code-review]], [[agent-skills]], [[skillspector]], [[agentshield]], [[pipelock]], [[open-code-review]], [[claude-code]], [[plugin-format]]. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
