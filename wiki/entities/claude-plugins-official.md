---
name: claude-plugins-official
description: anthropics/claude-plugins-official. Claude Code에 기본으로 들어 있는 플러그인 마켓플레이스(`claude-plugins-official`)와 Anthropic이 만든 플러그인 43개(명령·에이전트·스킬·훅·LSP 설정). 마켓 구조(316항목, SHA 고정, 외부 제출 경로 변경, Claude 정책 스캔), feature-dev·pr-review-toolkit·code-simplifier를 공통 예제 order-admin에 돌린 결과, security-guidance·hookify·ralph-loop 훅을 샘플 입력으로 직접 실행한 결과, typescript-lsp가 TypeScript 7에서 뜨지 않는 문제를 볼 때 읽는다.
aliases: ["claude-plugins-official", "anthropics/claude-plugins-official", "Claude Code 공식 플러그인", "공식 플러그인 디렉터리", "공식 마켓플레이스", "Claude Plugins", "@claude-plugins-official", "feature-dev", "/feature-dev", "pr-review-toolkit", "/pr-review-toolkit:review-pr", "review-pr", "code-review 플러그인", "code-simplifier", "security-guidance", "security_reminder_hook.py", "ensure_agent_sdk.py", "agent-sdk-venv", "claude-security-guidance.md", "ENABLE_CODE_SECURITY_REVIEW", "hookify", "hookify.*.local.md", "ralph-loop", "Ralph Wiggum", "typescript-lsp", "lspServers", "claude-md-management", "playground", "code-modernization", "claude.ai/directory/manage", "scan-plugins.yml", "Anthropic Software Directory Policy"]
metadata:
  type: tool
  repo: anthropics/claude-plugins-official
  homepage: https://claude.ai/directory/manage
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 플러그인, 서브에이전트, 코드 리뷰, 에이전트 보안]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-claude-plugins-official, 2026-12-04-skillspector]
  goals: [dev-workflow, code-review, agent-safety]
  use_when: "코드 전에 질문(추천 답 포함)과 설계안을 받고 승인 뒤 구현하는 절차를 문서 없이 대화 안에서 돌리고 싶을 때(`/feature-dev`). 커밋 전 로컬 변경을 필요한 리뷰 에이전트만 골라 보고 싶을 때(review-pr이 모달 diff에서 포커스·넘침 2건을 브라우저 없이 찾음)."
  avoid_when: "코드를 줄이려고 code-simplifier를 쓰거나(+13줄, 덜 짜게는 ponytail·karpathy-skills) 로컬 변경에 GitHub PR 전용 `code-review` 플러그인을 쓸 때. 끄는 변수를 정하지 않고 security-guidance를 켤 때(자격 증명 없이도 433MB venv를 받음)."
  install_risk: medium
  cost: "/feature-dev 342.6초·96,239토큰·도구 19(기준선 28.6초·49,014·4), review-pr 12줄 diff 221.0초·65,451토큰·52줄 diff 701.2초, security-guidance venv 433MB·15.2초(각 1회)"
  evidence: one-run
---

## Current picture

- Claude Code의 기본 플러그인 마켓플레이스 레포다. `marketplace.json`에 316항목: 레포 안 폴더 55(Anthropic `plugins/` 41 + `external_plugins/` 14), 외부 GitHub 레포 261(`xcode` 하나 빼고 커밋 SHA 고정). `plugins/` 폴더는 43개(목록에 없는 것 `claude-for-manufacturing`, `example-plugin`). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `plugins/` 43개의 구성: 명령 32, 에이전트 45, 스킬 56, 훅 이벤트 21, LSP 설정 12. 스킬 레포가 아니라 명령·서브에이전트·훅·LSP가 섞인 플러그인 모음이라 skills CLI로 스킬만 복사하면 핵심이 빠진다(이 글에서 본 11개 중 스킬은 3개). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 외부 플러그인 제출은 claude.ai/directory/manage로 옮겨졌고, 이 레포 PR은 쓰기 권한이 없으면 자동으로 닫힌다(`close-external-prs.yml`). 외부 항목만 Claude 정책 스캔(`.github/policy/prompt.md`)을 받고, 레포 안 플러그인은 형식·라이선스 검사만 받는다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `/feature-dev`(공통 과제 1, 하위 세션 흉내 1회): 코드 전에 질문 10개(모두 추천 포함) → 설계안 3개 → 승인 뒤 구현 → 리뷰 서브에이전트 3개. 추가 36줄(코드 29, 기준선 11/10), 네 턴 합 342.6초, 96,239토큰, 도구 19회(기준선 28.6초·49,014·4). headless 7줄은 기준선과 같고 뒤집힌 기간 `role="alert"` 안내만 더했다. 탐색·설계 에이전트는 "작은 프로젝트"라며 띄우지 않았다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `/pr-review-toolkit:review-pr`(과제 1 기준선 diff 12줄): 에이전트 6개 중 code-reviewer·comment-analyzer만 골라 돌려 Critical 0·Important 0·제안 2, 221.0초·65,451토큰·도구 9회. 같은 diff에 [[gstack]] `/review` 605.1초·188,612토큰, [[mattpocock-skills]] `code-review` 112.9초·59,088토큰과 결론이 같았다. 이어서 과제 2 모달 diff(52줄)에는 701.2초를 쓰고 "주문 취소 뒤 포커스가 body로 빠짐"(Important)과 "408px보다 좁으면 모달 10px 넘침"(제안)을 브라우저 없이 찾았고, headless로 둘 다 맞았다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `code-simplifier`(디자인 기준선 스킬 없는 결과에 실행): +58/-42로 코드가 13줄 늘었고(기준 대비 코드 282→295, `App.jsx` 177→191줄), 동작은 같았다(ab_check 같음, 스크린샷 4장 픽셀 차이 0, 정렬·필터 13항목 같음). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 가장 중요한 주의점: `security-guidance` SessionStart 훅이 자격 증명이 없어도 PyPI에서 `claude-agent-sdk`(버전 고정 없음, 0.2.189)를 받아 `~/.claude/security/agent-sdk-venv`에 433MB를 만든다(직접 확인, 15.2초). 자격 증명이 있으면 턴마다 diff를 최신 Opus로 보내 리뷰한다(README). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Directory policy, How to run, feature-dev, pr-review-toolkit, code-review, code-simplifier, security-guidance, hookify, ralph-loop, typescript-lsp, Other plugins, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) `/feature-dev`는 과정을 늘리되 문서를 남기지 않는 쪽이다: 질문 10개(모두 추천 포함) → 설계안 3개 → 승인 뒤 구현 → 리뷰 3으로 342.6초·96,239토큰이 들었고, 결과는 기준선과 같은 선택에 뒤집힌 기간 `role="alert"` 안내만 더했다(1회). 같은 자리의 [[superpowers]](673.7초, 설계·계획 문서와 테스트 9개)·[[addyosmani-agent-skills]] `/spec`(380.9초, SPEC.md와 테스트 13개)보다 가볍지만, 탐색·설계 에이전트는 작은 프로젝트라며 건너뛰어 명령의 절차가 그대로 돌지 않을 수 있다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- (판정) review-pr은 로컬 변경 리뷰에 쓸 만하다: 12줄 diff에 221.0초·65,451토큰으로 [[gstack]] `/review`(605.1초·188,612)·[[mattpocock-skills]] `code-review`(112.9초·59,088)와 같은 결론을 냈고, 52줄 모달 diff에서는 취소 뒤 포커스 `body`와 408px 미만 10px 넘침을 브라우저 없이 찾아 headless로 둘 다 맞았다(701.2초, 1회). 이름이 같은 `code-review` 플러그인은 GitHub PR 전용이다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) code-simplifier는 줄이지 않고 읽기 쉽게 바꾼다: 디자인 기준선 결과에 +58/-42, 코드 282 → 295줄, 동작·스크린샷은 같았다(1회). 고정 규칙(`function` 키워드 등)이 팀 규칙과 다를 수 있다([[cautions-low-2]] 361번). 코드를 줄이려면 [[ponytail]]·[[karpathy-skills]] 쪽이다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (판정) 가드·보안 훅은 규칙과 패턴만큼만 막는다: hookify는 예제 규칙 하나로 같은 32개에 deny 8·allow 24였고(커밋 메시지 속 `rm -rf`도 막고 `${IFS}`·base64 변형은 통과), 규칙이 없어도 호출마다 `python3`이 약 29ms 돈다([[cautions-low-2]] 357번). [[gstack]] 가드(허용 12·묻기 15·막기 5)처럼 정해진 목록이 아니라 쓰는 사람이 범위를 정한다. security-guidance 패턴 층은 위험 샘플 13개 중 11개에 경고했고 하드코딩 키는 놓쳤다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) install_risk medium(플러그인마다 다름): `security-guidance`는 켜면 자격 증명이 없어도 버전 고정 없이 `claude-agent-sdk`를 받아 `~/.claude/security/agent-sdk-venv`에 433MB를 만들고([[cautions-medium-2]] 142번), 자격 증명이 있으면 턴마다 diff·관련 파일을 같은 제공자의 Opus로 보내 비용 표시 밖에서 리뷰한다(README·코드 기준, [[cautions-medium-2]] 141번). `typescript-lsp`는 README가 사람에게 `npm install -g`를 시키고 TypeScript 7에서는 뜨지 않으며([[cautions-low-2]] 360번), `ralph-loop`는 기본 무제한 반복이고([[cautions-low-2]] 358번), `playground`는 `open`으로 브라우저를 연다(문서 기준, [[cautions-low-2]] 359번). 낮추는 법: `ENABLE_CODE_SECURITY_REVIEW=0` 또는 `SECURITY_GUIDANCE_DISABLE=1`, `--max-iterations`, `typescript@6`. feature-dev·pr-review-toolkit만 쓰면 명령·에이전트 파일뿐이라 low에 가깝다(추정). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## What it is

- 분석 커밋 `e599fbc`(2026-12-02, "bump(slack): ad6be880 → 6ea15dfc (#7272)"), GitHub 별 49,085, 포크 5,194(2026-12-04), 레포 생성 2025-11-20, 얕은 클론 31MB. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 플러그인 하나는 폴더 하나: `.claude-plugin/plugin.json`(필수) + 선택 `commands/`, `agents/`, `skills/`, `hooks/hooks.json`, `.mcp.json`. LSP 플러그인은 `plugin.json`의 `lspServers`만 있다. 마켓 항목 `name`은 바꿀 수 없는 slug이고, 이름을 바꾸면 `renames` 맵(현재 12개)으로 옮긴다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 스킬만 있는 외부 레포는 `strict: false` + `skills` 배열로 마켓 항목에서 직접 스킬을 지정한다(13항목). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 라이선스: 레포 Apache-2.0, CI(`validate-licenses.yml`)가 `plugins/` 아래 모든 폴더의 Apache 2.0 LICENSE를 검사한다. `claude-security`만 독점 라이선스로 예외다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 위키에 있는 도구 중 이 마켓에 외부 항목으로 올라 있는 것: [[superpowers]], [[mattpocock-skills]], [[chrome-devtools-mcp]], [[modern-web-guidance]]. `frontend-design` 스킬은 [[anthropic-skills]]의 것과 SKILL.md·LICENSE.txt가 바이트 단위로 같다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Directory policy

- README: "Submitting a plugin? Submit it at claude.ai/directory/manage", `marketplace.json`의 서드파티 항목은 줄여서 Anthropic 플러그인만 남길 예정. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `scan-plugins.yml`: source가 객체(외부 레포)인 항목만, (plugin, sha)당 한 번 Claude 정책 스캔. PR 실행은 매번 새로, 야간 디스패치는 판정 캐시(30일) 사용. 실패하면 `revert-failed-bumps.yml`이 그 항목을 야간 bump PR에서 뺀다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 정책 프롬프트 기준: "handles user data responsibly, not merely isn't malicious". UserPromptSubmit·PreToolUse·PostToolUse 훅이 프로젝트 관련성 조건 없이 돌면 `has_broad_scope_hooks=true`로 불합격, 설명·README에 밝히고 끄는 법을 주지 않은 기본 켜짐 텔레메트리 불합격, 자격 증명을 다른 서비스로 보내면(cross-service) 위반. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- Anthropic Software Directory Policy(2026-10-27 갱신, 문서에 따르면): 필요한 데이터만 수집, 연결 도메인 소유 증명, 작동하는 예시 프롬프트 3개 이상, 숨기거나 인코딩한 지시 금지, 실행 중 외부에서 행동 지침을 가져오지 않기. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `claude plugin validate`는 "The directory also runs a safety scan and a policy review that this command does not."라고 출력하고, 서드파티에게 `claude-`·`anthropic-` 등으로 시작하는 이름을 예약어로 막는다(`claude-md-management` 폴더 단독 검사가 이 이유로 실패, 마켓 루트 검사는 통과). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## How to run

- 설치 명령(실행 안 함): `/plugin install <이름>@claude-plugins-official`. 이 글은 명령·에이전트 파일을 예제 복사본의 `.claude/commands/`, `.claude/agents/`에 복사하고 같은 모델 하위 세션으로 흉내 냈다(에이전트 `model:`·`tools:` 제한은 적용 안 됨). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `claude plugin validate <폴더>`(env -i, 가짜 HOME): 플러그인 하나 0.11~0.13초, 마켓 루트 316항목 0.92초(경고 23개). 11개 중 10개 통과, 모두 `ICON_MISSING` 디렉터리 경고. 훅·LSP 플러그인에는 `Hosts not declared: list what these parts reach under "network.hosts" in plugin.json` 안내. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 훅 스크립트는 Claude Code 없이 `hooks.json`과 같은 명령에 JSON 입력을 stdin으로 넣어 실행할 수 있다(`bash sg-python.sh security_reminder_hook.py`, `python3 hookify/hooks/pretooluse.py`, `bash ralph-loop/hooks/stop-hook.sh`). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## feature-dev

- 명령 `/feature-dev`(5,097바이트) + 에이전트 code-explorer·code-architect·code-reviewer(모두 `model: sonnet`). 7단계: Discovery → 탐색 에이전트 2~3 → 질문("DO NOT SKIP") → 설계 에이전트 2~3(최소 변경·깔끔한 구조·절충) → 승인 뒤 구현("DO NOT START WITHOUT USER APPROVAL") → 리뷰 에이전트 3 → 요약. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 과제 1 실행: 턴 1 질문 10개(87.4초, 도구 4), 턴 2 설계안 3개 표 비교·안 1 추천(86.6초), 턴 3 구현 + 리뷰 서브에이전트 3개(151.8초, 도구 13; 리뷰어 각 9.1·15.2·11.0초), 턴 4 요약(16.8초). 개발자 답은 "전부 추천대로, Chrome", "안 1", "(a) 그대로 마무리". [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 결과: `src/utils/dateRange.js`(`isWithinRange`, `isRangeInverted`) 새 파일, `App.jsx` +23/-1, `styles.css` +1. 새 의존성 0, `type="date"` + 공통 `Input` + `min`/`max`(기준선과 같은 선택). 리뷰어는 확신도 80 이상 문제 0, 낮은 등급으로 연도 타이핑 중 안내 깜빡임·`aria-invalid` 없음. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 세션은 탐색·설계 에이전트를 "소스가 6개 파일에 100줄 남짓"이라며 띄우지 않았다. 명령의 절차가 그대로 돌지 않을 수 있다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## pr-review-toolkit

- 명령 `/pr-review-toolkit:review-pr [aspects]` + 에이전트 6(code-reviewer `model: opus`, silent-failure-hunter, code-simplifier, comment-analyzer, pr-test-analyzer, type-design-analyzer). 변경에 맞는 에이전트만 고르고 Critical/Important/Suggestions/Strengths로 모은다. code-reviewer는 확신도 80 이상만 보고(Critical 90~100, Important 80~89). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 과제 1 diff(커밋 전 변경): code-reviewer(60.7초)·comment-analyzer(65.2초)만 돌리고 나머지 넷은 이유를 적어 건너뜀. 제안 2: 주석이 "지금 데이터에서만 맞는 전제"를 늘 참처럼 적음(시각이 붙으면 종료일 당일 누락), 뒤집힌 기간 안내 없음(신뢰도 40). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 과제 2 diff(네이티브 `<dialog>` 취소 확인 모달, 커밋 전): 같은 두 에이전트(code-reviewer 290.1초, comment-analyzer 265.0초; comment-analyzer는 프로젝트 안 `.review-scratch`에 jsdom을 깔아 흉내 낸 뒤 지움). 턴 701.2초, 도구 8회, 세션 누적 93,033토큰. Important 1(주문 취소 확인 뒤 연 버튼이 사라져 포커스가 `body`로 감, 주석 "닫은 뒤 포커스 복귀를 브라우저에 맡긴다"가 이 경로에서 틀림), 제안 3(`.modal` content-box라 408px 미만에서 10px 넘침 → `box-sizing: border-box`, `onClose` 두 번 호출, 첫 포커스가 버튼 순서에 기댐). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- headless 확인: 주문 취소 뒤 `document.activeElement`가 `BODY`, 모달 오른쪽 끝이 viewport 390·360·320에서 각각 10px 넘침(408에서 0). 포커스 문제는 기준선 behave 로그의 "주문 취소 뒤 포커스 | <body>"와 같다. 기준선 세션의 답은 닫기 경로의 포커스 복귀만 말했다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## code-review

- 명령 하나. `allowed-tools`가 `gh issue/search/pr` 명령과 GitHub 인라인 댓글 MCP 도구뿐이라 GitHub PR 전용이다. haiku(PR 상태·CLAUDE.md 위치) → sonnet 요약 → sonnet 2(CLAUDE.md 준수)·opus 2(버그) 병렬 → 문제마다 검증 에이전트 → 확인된 것만 출력, `--comment`일 때만 PR 댓글. 실행 안 함. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## code-simplifier

- 에이전트 하나(`model: opus`). 지침 2번이 CLAUDE.md를 따르라면서 "Prefer `function` keyword over arrow functions", "explicit return type annotations", "explicit Props types"를 고정으로 적는다. 같은 본문이 `pr-review-toolkit/agents/code-simplifier.md`에도 있다(설명의 예시만 다름). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 디자인 기준선 스킬 없는 결과(+322줄)에 실행: 146.3초, 73,682토큰, 도구 16회. 중첩 삼항식 2곳 풀기, `OrderRow` 컴포넌트 추출, 이름 바꾸기(`q`→`query`, `filtered`→`isFiltered`, `keepRef`→`closeButtonRef`), `format.js` 화살표 함수→`function`, import 정렬, CSS 중복 배경 제거. JS 빌드 226.71→226.87kB, CSS 5.70→5.67kB. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 동작 확인: `ab_check.py` 결과가 `body` 계산 배경색 한 줄(`rgb(244, 245, 247)`→`rgba(0, 0, 0, 0)`, `:root`에 같은 배경) 말고 같고, 스크린샷 4장 픽셀 차이 0, 정렬·상태 필터·검색·초기화 13항목 같음. 390px 가로 밀림(scrollWidth 573)은 그대로. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## security-guidance

- v2.0.21, 99파일 1.6MB, 훅 파이썬 15,830줄, 테스트 83파일. 층 셋: PostToolUse(Edit·Write·MultiEdit·NotebookEdit) 정규식 25개 경고, Stop 때 LLM diff 리뷰, `git commit`·`push`(Bash/PowerShell, `if` 필드) 때 Agent SDK 리뷰어. Stop·커밋 리뷰는 `asyncRewake`로 결과를 Claude에게 다시 넣는다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 패턴 층(`ENABLE_CODE_SECURITY_REVIEW=0`, 가짜 HOME): 위험 샘플 13개 중 11개 경고(dangerouslySetInnerHTML, innerHTML, eval, new Function, document.write, insertAdjacentHTML, SRI 없는 script, TLS 검증 끄기, yaml.load, shell=True, GitHub Actions 워크플로), 놓침 2(`require('child_process').exec(` 꼴, 하드코딩 API 키). 안전한 편집·README 언급은 조용, 같은 파일 같은 규칙은 세션당 한 번. 호출당 56~133ms. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- README는 1층 예로 "hardcoded secrets"를 들지만 `patterns.py` 25개 규칙에 비밀값 규칙은 없다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 자격 증명이 없으면 Stop 훅은 `{}`만 내고 로그에 `Stop hook: no API credentials and no Claude apps gateway sign-in`, 편집 때 일주일에 한 번 "the AI security review of your changes is not running" 안내(`systemMessage`). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 사용자 규칙 `~/.claude/claude-security-guidance.md`, `<project>/.claude/claude-security-guidance.md`, `.local.md`를 LLM diff 리뷰 프롬프트에 붙인다(8KB 예산, 커밋 리뷰어는 안 읽음, README). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## hookify

- 훅 4종(PreToolUse, PostToolUse, Stop, UserPromptSubmit) 모두 `python3` 스크립트, 규칙은 cwd의 `.claude/hookify.*.local.md`(앞머리 `event`, `pattern`/`conditions`, `action: warn|block`). 예제 규칙 4개(dangerous-rm block, console-log warn, sensitive-files warn, require-tests stop block(꺼짐)). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 예제 `block-dangerous-rm`만 넣고 명령 32개: deny 8·allow 24. `rm -rf node_modules dist`와 커밋 메시지 속 `rm -rf`도 막고, `${IFS}`·base64 변형은 통과. 호출 24~36ms, 규칙 없는 폴더에서도 평균 29ms. 막을 때 이유는 `systemMessage`에만 넣는다(`permissionDecisionReason` 없음, 코드). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## ralph-loop

- `/ralph-loop`가 `.claude/ralph-loop.local.md`(iteration, session_id, max_iterations, completion_promise)를 만들고 Stop 훅이 `{"decision": "block", "reason": <같은 프롬프트>}`로 멈춤을 막는다. 다른 세션 ID의 Stop은 통과, `<promise>문구</promise>`가 정확히 같을 때만 끝, `--max-iterations` 도달 시 끝(직접 확인). 기본 max는 0=무제한. `jq`·`perl` 필요. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## typescript-lsp

- `plugin.json`의 `lspServers.typescript`가 `typescript-language-server --stdio`를 `.ts .tsx .js .jsx .mts .cts .mjs .cjs`에 붙인다. 서버는 README대로 `npm install -g typescript-language-server typescript`로 사용자가 깐다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- typescript-language-server 6.1.0 + typescript 7.0.2(최신)는 `tsserver.js`가 없어 initialize가 `Could not find a valid TypeScript installation`으로 실패했다(프로젝트에 TypeScript 없는 JSX 앱). typescript 6.0.3으로는 1.1초에 진단 4개(심은 오타 `Could not find name 'setKeywrd'. Did you mean 'setKeyword'?` 포함), `<Input>` 정의 이동 성공. `// @ts-check`를 넣으면 진단 52개(대부분 `@types/react` 없음). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Other plugins

- `frontend-design`: [[anthropic-skills]] 판과 바이트 단위로 같아 다시 돌리지 않았다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `claude-md-management`: `claude-md-improver` 스킬(점수표로 CLAUDE.md 감사, 승인 뒤 수정)과 `/revise-claude-md`(세션에서 배운 것을 한 줄씩 제안, 승인 뒤 수정). 실행 안 함. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `playground`: 컨트롤·미리보기·프롬프트 출력이 있는 HTML 한 장, 템플릿 6개. 지침에 "Dark theme"과 "run `open <filename>.html`"이 있다. 실행 안 함. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `code-modernization`(v1.2.0): 명령 13, 에이전트 8, 훅 5종(`telemetry.sh`). 평가·지도·업무 규칙 추출·계획·변환·"옛 코드와 같게 동작한다는 증명". 열어 보기만 했다([[legacy-modernization]]). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Limits and gotchas

- 모든 에이전트 실행은 같은 모델 하위 세션 흉내(과제당 1회)이고, 플러그인 에이전트의 `model:`(sonnet·haiku)·`tools:` 제한은 적용되지 않았다([[llm-evals]]). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `code-review` 명령은 이름과 달리 로컬 변경을 리뷰하지 않는다(GitHub PR 전용). 로컬은 `pr-review-toolkit`. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `code-simplifier`는 코드를 줄이지 않았다(+13줄). 지침의 고정 규칙(function 키워드 등)이 팀 규칙과 다를 수 있다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `typescript-lsp` README 설치 명령이 지금은 TypeScript 7을 깔아 JS 프로젝트에서 서버가 뜨지 않는다. `typescript@6`이나 프로젝트 TypeScript가 필요하다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Security and privacy

- `security-guidance` SessionStart 훅(`ensure_agent_sdk.py`)은 `claude_agent_sdk`가 없으면 `<state>/agent-sdk-venv`에 venv를 만들고 `pip install claude-agent-sdk`(버전 고정 없음, `--index-url` 안 줌)를 한다. 직접 실행: 15.2초, 433MB(번들 `claude` 실행 파일 383,795,280바이트), `sdk_no_creds: 1`인데도 설치. PostToolUse 때도 백그라운드로 다시 시도한다(코드). 끄기: `ENABLE_CODE_SECURITY_REVIEW=0` 또는 `SECURITY_GUIDANCE_DISABLE=1`. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `security-guidance` LLM 리뷰는 자격 증명(`ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, Claude Code 로그인, 클라우드 설정)이 있으면 턴마다 변경 파일 경로·diff·관련 파일 내용을 `api.anthropic.com`(또는 게이트웨이·클라우드)로 보낸다. 기본 모델은 최신 Opus, README 예시 리뷰 1회 입력 31,994토큰·추정 0.1930달러, Claude Code 비용 표시에 안 나온다(README). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 훅 출력의 `metrics` 필드로 숫자 사용 통계를 Claude Code 텔레메트리에 넘기는 플러그인이 셋(`security-guidance`, `code-modernization`, `claude-security`). README에 밝히고 `DISABLE_TELEMETRY=1`·`DO_NOT_TRACK=1`·`CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`로 끈다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `security-guidance`·`hookify`는 모든 프로젝트에서 조건 없이 PostToolUse(hookify는 PreToolUse·UserPromptSubmit·Stop도) 훅을 돈다. 외부 플러그인 정책 스캔은 이런 훅을 broad scope로 보지만, 둘은 레포 안 플러그인이라 스캔 대상이 아니다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `ralph-loop` 기본은 무제한 반복이다("No manual stop - Ralph runs infinitely by default!"). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Use cases

- 요구가 덜 정리된 화면 작업을 `/feature-dev`로 시작해 질문 목록(추천 포함)을 기획 확인에 쓰기(해 봄). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 커밋 전 `/pr-review-toolkit:review-pr code comments`처럼 필요한 리뷰만 골라 돌리기(해 봄). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- `security-guidance`를 `ENABLE_CODE_SECURITY_REVIEW=0`으로 패턴 경고만 켜 두기(패턴 층만 해 봄). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- (아이디어) 팀 가드레일을 `hookify` 규칙 파일로 커밋해 공유, 오탐 때문에 `warn`부터. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Related

[[agent-skills]], [[plugin-format]], [[claude-code]], [[code-review]], [[gstack]], [[mattpocock-skills]], [[superpowers]], [[addyosmani-agent-skills]], [[anthropic-skills]], [[legacy-modernization]], [[llm-evals]], [[cautions]]
- [[skillspector]] — 스캐너 RA2 지적으로 찾은 것: `claude-security`의 `install-cli` 스킬은 `~/.local/bin`에 명령을 쓰고(`disable-model-invocation: true`), `code-modernization`의 `modernize-harden`은 git이 아닌 폴더에서 `SECRETS.local.md`·`.local.patch`를 `~/.modernize/<system>/`에 쓴다(원문으로 확인, 실행 안 함, [[cautions-low-2]] 400번). 예전 글에서 돌린 클론의 `__pycache__`(security-guidance·hookify) 때문에 "배포물에 바이트코드"(SC8)가 내 흔적으로 나올 수 있다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- [[autoresearch]] — ralph-loop와 비교: ralph-loop는 판정 없이 같은 프롬프트를 되풀이시키는 Stop 훅(기본 무제한, `--max-iterations`), autoresearch는 숫자로 남기거나 되돌리고 기본 25회 한도가 있는 루프다(README·코드 기준). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
