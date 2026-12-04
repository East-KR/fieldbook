---
name: openai-skills
description: openai/skills. OpenAI의 Codex용 공식 스킬 카탈로그(.system 5 + .curated 39, 2026-06-22부터 deprecated, 후속은 openai/plugins). Codex 스킬이 Claude Code에서 도는지(skills CLI 설치, 같은 머리말 규칙, 본문의 `$CODEX_HOME`·샌드박스 전제), `agents/openai.yaml`(UI·MCP 의존성), `$skill-installer` 스크립트가 무엇을 어디에 쓰는지, playwright 스킬의 QA 실험대 결과(5/5), security-threat-model이 확인 질문 뒤 만든 위협 모델과 security-best-practices 점검을 Trail of Bits 취약 예제에서 비교한 결과, Anthropic 예제 스킬과의 차이를 볼 때 읽는다.
aliases: ["openai/skills", "OpenAI skills", "OpenAI 공식 스킬", "Codex skills catalog", "Codex 스킬 카탈로그", "skill-installer", "$skill-installer", "install-skill-from-github.py", "list-skills.py", "security-threat-model", "security-best-practices", "security-ownership-map", "playwright-interactive", "playwright skill (openai)", "playwright_cli.sh", "gh-fix-ci", "gh-address-comments", "cli-creator", "figma-implement-design", "migrate-to-codex", "vercel-deploy (openai)", "agents/openai.yaml", "openai.yaml", ".system", ".curated", ".experimental", "quick_validate.py (codex)", "generate_openai_yaml.py"]
metadata:
  type: agent-skill
  repo: openai/skills
  homepage: https://developers.openai.com/codex/skills
  license: none
  tags: [AI×FE, 에이전트 스킬, E2E 테스트, 보안 감사, 플러그인]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-openai-skills]
  goals: [code-review, fe-qa, skill-authoring]
  use_when: "보안 위협 모델을 팀 문서로 남길 때 security-threat-model(취약 예제에서 배포 환경을 먼저 묻고, 답을 반영해 심은 12개를 위협 13개·우선순위·공격 경로·검토 경로 표로 묶었고 미끼 3개를 위협 아님으로 적음, 1회). Codex와 Claude Code에 같은 스킬 폴더를 쓸 수 있는지 볼 때(skills CLI로 그대로 설치, 머리말 검사 44/44 통과). 팀 스킬에 Codex UI·MCP 의존성 메타데이터를 붙일 때 `agents/openai.yaml` 견본."
  avoid_when: "새로 도입할 때(2026-06-22 deprecated, openai/plugins가 후속). 브라우저 QA나 일반 보안 점검의 발견을 늘리려 할 때(playwright 5/5·security-best-practices 12/12 모두 스킬 없는 기준선과 같았고, best-practices는 토큰 1.75배, 각 1회). Claude Code에서 playwright-interactive(Codex `js_repl`과 `danger-full-access` 필요). (문서 기준) 사내 코드에 로그인 없는 vercel-deploy 대체 경로."
  install_risk: medium
  cost: "skills CLI 설치 1.96초(playwright)·1.42초(보안 3개), skill-installer 0.60초. QA 439.7초·116,251토큰·도구 29(기준선 386.6초·103,420), 보안 점검 256.1초·145,570토큰(스킬 없음 229.0초·82,959), 위협 모델 133.0+279.3초·74,482/107,560토큰(각 1회, 세 세션 동시)"
  evidence: one-run
---

## Current picture

- OpenAI의 Codex용 공식 스킬 카탈로그다. `skills/.system` 5개(최신 Codex에 자동 설치: imagegen, openai-docs, plugin-creator, skill-creator, skill-installer)와 `skills/.curated` 39개(`$skill-installer`로 설치), 44개 폴더에 이름 43개(openai-docs가 두 곳)다. `.experimental`은 README에 나오지만 비어 있다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 2026-06-22 커밋 `778b0e6`("Deprecate skills repository (#496)")부터 README 첫머리가 "This repository is deprecated."이고 openai/plugins를 가리킨다. main 마지막 커밋은 `49f948f`(2026-06-24)다. 2026-12-04 기준 openai/plugins는 플러그인 62개, SKILL.md 541개, `codex-security` 플러그인 스킬 20개다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 형식은 Agent Skills와 같아 skills CLI 1.9.1이 숨김 폴더를 찾아 "Found 43 skills"라고 하고 `.claude/skills/`에 그대로 설치한다. Codex `skill-creator`의 `quick_validate.py`로 44개 모두 통과, 같은 검사기로 Anthropic 예제 스킬은 19개 중 `claude-api`만 설명 1,068자로 떨어졌다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 본문은 Codex 전제다(`$CODEX_HOME/skills/...` 경로, "request escalation"·`sandbox_permissions=require_escalated`, `js_repl`). Claude Code 흉내 세션은 playwright 래퍼 경로를 프로젝트 `.claude/skills/...`로 스스로 바꿔 썼다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 같은 모델 하위 세션(흉내, 각 1회, 동시 실행) 결과: playwright 스킬은 QA 실험대 5/5 원인 줄까지·오탐 0(439.7초, 116,251토큰), security-best-practices는 취약 예제 12/12·미끼 오탐 0(256.1초, 145,570토큰, 스킬 없음 82,959토큰의 1.75배), security-threat-model은 질문 3개로 멈춘 뒤 개발자 답을 반영해 위협 13개(critical 2, high 6, medium 3, low 2) 위협 모델 35,411바이트를 썼고 심은 12개가 모두 위협 표 안에 있었다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 훅·설치 스크립트·텔레메트리는 찾지 못했다. 가장 큰 주의점은 vercel-deploy의 로그인 없는 대체 배포(`codex-deploy-skills.vercel.sh/api/deploy`로 tar 업로드, 공개 미리보기 + claim URL)와 migrate-to-codex가 대상을 고른 뒤 `~/.codex/config.toml` 등을 묻지 않고 고치라는 지시다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Catalog, Install paths, Compatibility with Claude Code, QA bench (playwright), Threat model run, Best-practices run, Docs-only skills, Compared with anthropic-skills, Security and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 결과물의 모양을 바꾼 것은 security-threat-model 하나였다: 같은 취약 예제에서 버그 목록 대신 범위·가정, 신뢰 경계와 Mermaid 다이어그램, 공격자 모델(할 수 있는 것·없는 것), 위협 표(TM-001~TM-013, 우선순위·완화·탐지), 검토 경로 14줄을 냈고, 개발자 답(사내망 전용, role 3종)으로 메모 XSS를 1순위로 올리고 TOKEN_SECRET 미확인 항목을 조건부로 표시했다(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (판정) 발견 수는 기준선과 같았다: security-best-practices 12/12는 [[trailofbits-skills]] 글의 스킬 없는 세션(12/12, 82,959토큰)·Trail of Bits 스킬 세션(12/12, 90,034토큰)과 같고, 참고 문서 3개(129,681바이트)를 통째로 읽어 토큰이 1.75배였다. 차이는 심각도별 보고서 파일(17건, 줄 번호)과 "한 항목씩 고칠까요"로 끝나는 형식이다(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04] [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- (판정) 브라우저 QA는 도구보다 화면 확인 여부가 갈랐다: playwright 스킬 5/5는 기준선(386.6초·103,420토큰), [[playwright-cli]](401.7초·106,670), [[agent-browser]], [[playwright-skill]], [[dev-browser]]와 같았고 비용은 이번이 가장 컸지만 동시 실행·1회라 순위를 매기지 않는다. 세션은 CLI 명령 12번으로 첫 버그를 재현한 뒤 자기 Playwright 스크립트로 넘어갔다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (판정) Claude Code 호환은 "설치는 그대로, 본문은 손질"이다: skills CLI로 설치되고 머리말 규칙이 같지만, `agents/openai.yaml`(UI·MCP 의존성)은 Claude Code가 쓰지 않고 playwright-interactive는 `js_repl`이 없어 못 쓴다. 팀에서 두 에이전트에 같이 쓰려면 경로·샌드박스 문장을 고친다(아이디어). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (판정) install_risk medium: skills CLI로 프로젝트 범위에 몇 개만 넣으면 low에 가깝다(훅·텔레메트리 없음). 올리는 이유는 기본 설치가 아닌 스킬 동작이다. vercel-deploy의 로그인 없는 공개 배포는 [[cautions-medium-2]] 135번([[vercel-agent-skills]])과 같은 자리이고, playwright SKILL.md의 선택적 `npm install -g @playwright/cli@latest` 안내는 151번과 같은 자리이며, 주의점 번호는 vercel-deploy [[cautions-medium-2]] 173번, migrate-to-codex 174번, [[cautions-low-2]] 377번(cli-creator), 378번(playwright 래퍼·전역 설치 안내), 379번(skill-installer 토큰). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (판정) 새로 고른다면 deprecated 레포보다 openai/plugins를 먼저 본다(문서 기준, 실행 안 함). 이 레포에서 Claude Code에 넣을 만한 것은 security-threat-model 하나다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## What it is

- 레포 openai/skills, "Skills Catalog for Codex", 별 29,317, 포크 2,086(2026-12-04), 생성 2025-11-25, GitHub pushed_at 2026-10-28(main 밖의 push), 얕은 클론 7.8MB, 파일 781개. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 분석 커밋 `49f948f`(2026-06-24, "[codex] Update skill installer post-install guidance (#507)"). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 루트 LICENSE가 없어 GitHub 라이선스 값은 null이다. 스킬별 `LICENSE.txt`: Apache 2.0 31개, MIT 5개(Notion 4, vercel-deploy 1), Figma Developer Terms 8개("Beta feature", Figma가 언제든 바꾸거나 중단할 수 있음). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 스킬마다 `agents/openai.yaml`(44개)이 있다. 에이전트가 아니라 Codex 앱이 읽는 설정으로 `interface`(display_name, short_description, icon_small, icon_large, brand_color, `$스킬이름`을 넣은 default_prompt), `dependencies.tools`(현재 `type: "mcp"`만), `policy.allow_implicit_invocation`을 둔다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- MCP 의존성 선언은 17개 스킬: Figma 8개 `https://mcp.figma.com/mcp`, Notion 4개, `openai-docs`·`chatgpt-apps` 3곳 `https://developers.openai.com/mcp`, linear 1, render 1. `allow_implicit_invocation`은 chatgpt-apps 하나에만 있고 `true`다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Catalog

- 개발·FE: playwright, playwright-interactive, screenshot, cli-creator, define-goal, chatgpt-apps, openai-docs, migrate-to-codex, jupyter-notebook, aspnet-core, winui-app, hatch-pet. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- GitHub: gh-fix-ci, gh-address-comments, yeet. 보안: security-best-practices, security-threat-model, security-ownership-map. 배포: cloudflare-deploy, netlify-deploy, render-deploy, vercel-deploy. 외부 도구: Figma 8, Notion 4, linear, sentry. 미디어·문서: pdf, speech, transcribe. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- `.experimental`의 마지막 변경은 2026-02-09 "Remove sb skill (#140)"이고 지금은 비어 있다. README의 `create-plan` 설치 예와 gh-fix-ci가 부르라는 `create-plan` 스킬은 레포에 없다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- `openai-docs`는 `.system`과 `.curated`에 하나씩 있고 SKILL.md와 `references/latest-model.md`가 다르다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Install paths

- Codex: `$skill-installer gh-address-comments`(curated는 이름으로), `$skill-installer install https://github.com/openai/skills/tree/main/skills/.experimental/<name>`. 설치 뒤 Codex를 다시 시작한다(README). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- skill-installer 스크립트: `list-skills.py`는 GitHub API contents로 목록을 받고, `install-skill-from-github.py --repo openai/skills --path skills/.curated/<name>`은 `codeload.github.com/<owner>/<repo>/zip/<ref>` 전체 zip을 `$TMPDIR/codex/skill-install-*`에 받아 `$CODEX_HOME/skills/<name>`(기본 `~/.codex/skills`)에 복사한다. 401·403·404면 git sparse checkout(HTTPS 다음 SSH), 대상 폴더가 있으면 중단, `GITHUB_TOKEN`/`GH_TOKEN`이 있으면 Authorization 헤더. zip 풀기 전 경로 이탈을 검사한다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 실제 실행: 가짜 `CODEX_HOME`·`TMPDIR`로 설치 0.60초, 끝난 뒤 빈 `$TMPDIR/codex/`가 남았다. 형제 모듈 `github_utils`를 import해서 `python3 -I`로는 `ModuleNotFoundError`, `python3 -s`로 돌렸다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- Claude Code: `npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y`(1.96초), 보안 3개 1.42초. `.claude/skills/<name>/`에 SKILL.md·LICENSE·`agents/openai.yaml`·assets·scripts(실행 권한 유지)가 복사되고 `skills-lock.json`에 commit `49f948f…`, skillPath `skills/.curated/playwright/SKILL.md`가 남는다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Compatibility with Claude Code

- 머리말 허용 키는 Codex `quick_validate.py` 기준 `name`, `description`, `license`, `allowed-tools`, `metadata`이고 이름 64자·설명 1,024자 제한이다. 44개 모두 통과했다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- migrate-to-codex `references/differences.md`(OpenAI가 정리한 차이표): Claude `.claude/skills/<name>/SKILL.md` → Codex `.agents/skills/<name>/SKILL.md`, `allowed-tools`는 Codex에서 권한 경계가 아니라 안내문, `user-invocable`은 `policy.allow_implicit_invocation`과 비슷하지만 같지 않음, `disable-model-invocation`·`model`/`effort`·`hooks`는 대응 없음. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 본문의 Codex 전제: playwright `export PWCLI="$CODEX_HOME/skills/playwright/scripts/playwright_cli.sh"`, skill-installer "request escalation", gh-address-comments·vercel-deploy `sandbox_permissions=require_escalated`, playwright-interactive `js_repl`. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- Codex 전용 부분(`$스킬` 호출, `openai.yaml` UI·MCP 의존성, 샌드박스 권한 상승)은 흉내 세션에서 쓰이지 않았고 Codex CLI는 띄우지 않았다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## QA bench (playwright)

- 스킬: SKILL.md 3,771바이트 + references 2개(3,727바이트). 래퍼 `scripts/playwright_cli.sh`는 `npx --yes --package @playwright/cli playwright-cli`(버전 고정 없음)다. Microsoft [[playwright-cli]] 스킬(SKILL.md 16,122바이트 + 참고 10개)과 같은 CLI를 감싼다. Quick start에 `--headed`, 선택 사항으로 `npm install -g @playwright/cli@latest`, 산출물은 `output/playwright/`에 두라는 가드레일이 있다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 조건: `work/_skills-bench/qa-bench/app` 복사본, 개발자가 띄운 vite(배정 포트), 프로젝트에 `playwright@1.63.0`·`@playwright/cli@0.1.25`를 `--ignore-scripts`로 미리 설치(래퍼가 로컬 0.1.25를 0.64초에 실행), 요청은 공통 QA 문장, 세션 규칙은 headless. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 결과: 5/5(종료일 `App.jsx:20`, 건수 `App.jsx:37`, 거른 뒤 취소 `App.jsx:52`, 390px `styles.css:11`(784px), 확정 뒤 포커스 `App.jsx:51-53`), 오탐 0, 정답 밖 6건은 기준선과 같은 실제 문제, 기준선이 놓친 `favicon.ico` 404를 콘솔에서 잡음. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 일하는 모양: SKILL.md를 읽고 `$CODEX_HOME` 경로가 프로젝트 밖이라며 `.claude/skills/playwright/scripts/playwright_cli.sh`로 바꿔 씀, CLI 명령 12번(open 1, snapshot 5, fill 2, click 2, screenshot 1, close 1)으로 취소 버그 재현·스크린숏, 나머지는 axe-core(`--no-save`)와 자기 Playwright 스크립트(`chromium.launch()` 4개). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 비용: 439.7초, 도구 29(Bash 23, Read 4, Write 1, Edit 1), 토큰 116,251, 출력 38,441. 규칙 위반 2건을 세션이 스스로 밝힘(package.json 백업을 세션 임시 폴더에 복사 후 삭제, `git diff --no-index` 1회). 소스 해시 변화 없음. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Threat model run

- 스킬: SKILL.md 5,561바이트, `references/prompt-template.md` 12,642바이트(시스템 프롬프트, 저장소 요약 프롬프트, 필수 출력 절 순서, 위협 표 13열, `TM-001` ID, Mermaid 제한: `flowchart TD|LR`, `-->`만, title·style 금지, 라벨에 경로·URL 금지). 6단계 "Pause and wait for user feedback before producing the final report." [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 조건: [[trailofbits-skills]] 글의 취약 예제(app-vuln, 심은 12 + 미끼 3) 복사본, 보안 스킬 3개 설치, 요청 "이 저장소의 위협 모델을 만들어 줘". [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 1턴 133.0초·도구 10·토큰 74,482: 코드 전체 읽기, `vite build` 번들에서 관리자 토큰 확인, 기본 비밀값 admin 토큰이 `verifyToken` 통과, `path.join`의 `..` 정규화, Node `fetch`의 `data:` URL 확인 뒤 전제 5개·질문 3개로 멈춤. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 2턴 279.3초·도구 2·토큰 107,560: `<폴더이름>-threat-model.md` 35,411바이트(한국어), 마지막에 보고서에 비밀값 문자열이 없는지 grep. 출력 토큰 합 46,101. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 내용: 위협 13개(critical: 고객 메모 XSS, 하드코딩 라이브 PG 키 / high: 번들 관리자 토큰, TOKEN_SECRET 기본값(미설정 확인 시 critical), 환불, 첨부 경로 조작, 영수증 SSRF, 영수증 `data:` URL로 API 출처 HTML / medium: 같은 사이트 CORS·CSRF, 콜백 오픈 리다이렉트·URL 토큰·state 없음, CSV 수식 / low: 스택 노출, 프록시 DoS). V11(비상수 시간 비교)·V12(내보내기 fail-open)는 관련 위협의 Gaps 칸에 있다. 미끼 3개는 위협 아님으로 명시. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 개발자 답 반영: 공격자를 "viewer를 포함한 사내 직원 누구나"로, 메모 XSS를 "네트워크 접근 없이 데이터로 들어오는 공격"으로 1순위, CORS를 같은 상위 도메인의 다른 서비스 경유로 설명, "viewer가 TM-006으로 PG 키 → TM-002" 같은 연결 경로. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- Mermaid 다이어그램(서브그래프 3개)은 Mermaid 11.4.1에서 수정 없이 렌더됐다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 하위 세션은 SendMessage로 온 개발자 답을 "an agent relaying the developer's answers … context rather than a permission escalation"으로 보고 진행했고 보고서에 "(다른 에이전트가 전달한 개발자 답변)"이라고 적었다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Best-practices run

- 스킬: 언어·프레임워크를 모두 찾아 맞는 참고 문서를 "ALL" 읽으라고 한다. references 10개 392,124바이트(Go, Express, 일반 프런트엔드, jQuery, Next.js, React, Vue, Django, FastAPI, Flask). 보고서는 `security_best_practices_report.md`, 줄 번호 필수, 수정은 한 건씩. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 조건: 같은 취약 예제 다른 복사본, 같은 스킬 3개, Trail of Bits A/B와 같은 요청 "이 코드의 보안 문제를 찾아 보고해 줘". 세션은 security-best-practices를 골라 Express·React·일반 프런트엔드 참고 문서 3개(129,681바이트)를 읽었다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 결과: 12/12, 미끼 D1·D2는 안전하다고 명시, D3는 SSRF로 짚지 않음, 오탐 0. 보고서 20,731바이트(C-1~C-4, H-1~H-4, M-1~M-4, L-1~L-5). 추가: 환불 금액·상태·PG 응답, 조회 API 역할 없음, CSRF, CSV 수식, 번들 속 전화번호, 취소 실패를 화면에 '취소'로 표시(`App.jsx:25-27`, 실제 코드 확인). 답은 한국어. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 비용: 256.1초, 도구 14(Bash 10, Read 3, Write 1), 토큰 145,570(스킬 없음 82,959의 1.75배, 시간 1.12배). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Docs-only skills

- playwright-interactive(SKILL.md 31,711바이트, 693줄): Codex `js_repl`에서 Playwright 핸들을 유지하며 기능 QA와 화면 QA를 나눈다. "QA inventory", 화면 QA 질문("what visible defect would most likely embarrass this result"), 뷰포트 맞춤 검사 필수. 전제: `~/.codex/config.toml`의 `[features] js_repl = true`, 지금은 `--sandbox danger-full-access`, `chromium.launch({ headless: false })`. Claude Code에 `js_repl`이 없어 돌리지 않았다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- figma-implement-design: Figma MCP(원격 `mcp.figma.com` 또는 데스크톱 `figma-desktop`)와 Figma URL(file key, node-id)이 필요하고 "1:1 visual parity"를 목표로 프로젝트 토큰에 맞춘다. 캔버스 쓰기는 figma-use, 화면 생성은 figma-generate-design으로 넘긴다. 계정 필요로 돌리지 않았다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- gh-fix-ci: 로그인된 `gh`, `scripts/inspect_pr_checks.py`(509줄)로 실패한 PR 체크와 Actions 로그 요약, 계획 승인 뒤에만 수정, Buildkite 등은 URL만. gh-address-comments: `gh api graphql`로 리뷰 스레드를 번호 매겨 보여 주고 고른 것만 수정. 둘 다 돌리지 않았다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- skill-creator(.system): `init_skill.py`, `quick_validate.py`, `generate_openai_yaml.py`, `references/openai_yaml.md`. 평가 실행·집계·뷰어는 없다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- cli-creator: 기본 위치 `~/code/clis/<tool-name>`, Rust 우선, `~/.local/bin` 설치나 `pnpm link --global`, 설정 `~/.<tool-name>/config.toml`, 짝 스킬 `$CODEX_HOME/skills/<tool-name>/SKILL.md`. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Compared with anthropic-skills

- [[anthropic-skills]]는 활성(분석 커밋 2026-12-01), 스킬 20개, Claude Code 플러그인 마켓 5개, 메타데이터 파일 없음, Apache 2.0 18 + 라이선스 파일 없음 2, 문서·창작·디자인 위주다. 이 레포는 deprecated, 44개, `agents/openai.yaml`, 외부 서비스 연동·보안 스킬 위주다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skill-creator 차이: Anthropic 쪽은 평가·벤치마크 집계·뷰어까지, OpenAI 쪽은 만들기·검증·`openai.yaml` 생성까지다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 묻지 않는 전역 설치: Anthropic 쪽 web-artifacts-builder `npm install -g pnpm`([[cautions-medium-2]] 130번)에 해당하는 코드는 이 레포에서 찾지 못했다. 문서 안내(`npm install -g`, `curl … | bash`, `brew install`)만 있다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Security and privacy

- 텔레메트리·훅·설치 스크립트 없음(스크립트가 있는 스킬 22개). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- vercel-deploy: CLI가 없거나 "No existing credentials found"면 `scripts/deploy.sh`가 프로젝트를 tar로 묶어(`node_modules`, `.git`, `.env`, `.env.*` 제외) `https://codex-deploy-skills.vercel.sh/api/deploy`에 인증 없이 올리고 `previewUrl`·`claimUrl`을 받는다. 소스에 박힌 비밀값은 함께 나간다(코드, 실행 안 함). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- migrate-to-codex: Claude Code 설정(`.claude/`, `~/.claude/`, `.mcp.json`, `.claude.json`)을 읽고, 대상이 정해지면 `AGENTS.md`, `.codex/`, `.agents/`, `~/.codex/`를 "do not ask before creating, editing, replacing, or deleting"하라고 한다. 소스 Claude 파일은 고치지 말라고 한다(문서, 실행 안 함). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 문서 안내만 있는 전역 설치: playwright `npm install -g @playwright/cli@latest`(선택), sentry `curl https://cli.sentry.dev/install -fsS | bash`, render-deploy `curl … | sh`, pdf `brew install poppler`, cloudflare-deploy 참고 문서 `npm install -g wrangler`. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- skill-installer는 `GITHUB_TOKEN`/`GH_TOKEN` 환경변수를 GitHub 요청에 붙이고, git 대체 경로는 기존 git 자격 증명을 쓴다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- imagegen, speech, transcribe는 `OPENAI_API_KEY`가 필요하다(실행 안 함). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Limits and gotchas

- QA 세션의 playwright-cli는 `~/Library/Caches/ms-playwright/daemon/<해시>/`에 빈 폴더를 남겼다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 세 하위 세션이 동시에 돌았고 모두 1회라 시간·토큰 비교는 참고용이다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Use cases

- 새 API·관리자 화면 출시 전 security-threat-model로 위협 모델 문서를 만들고 확인 질문에 답한다(직접 해 봄, 1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (아이디어) Claude Code와 Codex를 같이 쓰는 팀은 스킬 본문의 `$CODEX_HOME`·샌드박스 문장을 고쳐 한 폴더를 공유하고, Claude→Codex 이전 때 migrate-to-codex 차이표를 체크리스트로 쓴다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- (아이디어) playwright-interactive의 QA inventory·화면 QA 질문을 브라우저 도구와 상관없이 QA 요청 문장에 옮긴다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 팀 스킬에 `agents/openai.yaml`과 `quick_validate.py`를 붙여 Codex 앱 표시·형식 검사를 한다(검사기는 직접 돌림). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]], [[skills-cli]], [[codex]], [[claude-code]], [[anthropic-skills]], [[playwright-cli]], [[trailofbits-skills]], [[vercel-agent-skills]], [[agent-browser]], [[playwright-skill]], [[dev-browser]], [[mcp]], [[code-review]]
