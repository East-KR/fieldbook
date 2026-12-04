---
name: open-code-review
description: 알리바바의 오픈소스 코드 리뷰 CLI(ocr). 리뷰할 파일 선별과 언어별 규칙은 코드가, 줄 단위 지적은 LLM이 맡는다. 키 없이 위임 모드로 쓰는 방법, 팀 규칙 파일, 키 자동 탐색 주의점을 알고 싶을 때 읽는다.
aliases: ["Open Code Review", "ocr", "opencodereview", "alibaba/open-code-review", "오픈 코드 리뷰", "open-code-review-delegate"]
metadata:
  type: tool
  repo: alibaba/open-code-review
  homepage: https://github.com/alibaba/open-code-review
  license: Apache-2.0
  tags: [AI, 코드 리뷰, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-open-code-review, 2026-12-01-promptfoo]
  goals: [code-review]
  use_when: "코딩 에이전트로 커밋·PR 전 셀프 리뷰를 하면서 리뷰할 파일 선별과 경로별 팀 규칙(`.opencodereview/rule.json`)을 저장소에 고정하고 싶을 때. 키 없는 위임 모드에서 심은 문제 6종이 모두 critical·high로 잡혔고 건너뛴 파일은 커버리지(8/8)로 드러났다(1회)."
  avoid_when: "설정 없이 회사 PC에서 `ocr review`를 돌릴 때(셸 rc의 `ANTHROPIC_*` 키를 찾아 씀)나 결정적인 정적 분석이 필요할 때(내장 규칙은 LLM 체크리스트). 사람이 단 코멘트를 에이전트에게 넘기려면 plannotator."
  install_risk: high
  cost: "바이너리 61MB, 받기 8초, 설치부터 첫 실행까지 약 1분(1회). 위임 리뷰의 시간·토큰은 재지 않았고 호스트 에이전트가 쓴다."
  evidence: one-run
---

## Current picture

- Go 단일 바이너리 `ocr`로, Git diff에서 리뷰할 파일을 고르고 파일마다 규칙 문서를 붙여 LLM에게 넘기는 코드 리뷰 CLI다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 모드는 둘이다. 전체(네이티브) 모드는 OCR이 직접 LLM을 부르고(키 필요), 위임 모드는 파일 목록과 규칙만 넘기고 호스트 에이전트(Claude Code, Codex)가 자기 모델로 리뷰한다(키 불필요). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 직접 써 본 것은 위임 모드와 키 없이 되는 기능이다. 전체 모드는 키가 없어 `exit=1`로 끝났다. 실행 결과는 부분 성공. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 버그를 심은 브랜치(13개 파일, +178)에서 8개를 리뷰 대상으로 골랐고 5개는 사유와 함께 제외했다. 위임 리뷰는 8/8(100%) 커버, 코멘트 18건(critical 2, high 7, medium 6, low 3). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 지적은 OCR이 아니라 호스트 에이전트(Claude Code)의 LLM이 한 것이다. 위임 모드에서는 OCR의 리뷰 에이전트, 위치 보정, 반성 모듈이 돌지 않는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- "내장 규칙"은 정적 분석기가 아니라 LLM에게 주는 언어별 마크다운 체크리스트(70개 문서)다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 가장 중요한 주의점: OCR 설정이 없으면 `ANTHROPIC_*` 환경변수와 `~/.zshrc` 등의 `export ANTHROPIC_*`에서 키를 찾아 쓴다. `env -i`와 가짜 HOME을 쓰는 `ocr-sandbox.sh` 래퍼로 막았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 결과 JSON은 SKILL.md의 형식 약속일 뿐이고 CLI가 검증하지 않는다. 검증 스크립트는 직접 만들었다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- LLM 출력 평가 쪽에서 같은 구조를 쓰는 도구는 [[promptfoo]]다. OCR은 리뷰 대상 선별·규칙 매칭을, promptfoo는 출력 조건 검사(JSON 스키마, JS 규칙, 정규식, ROUGE)를 결정적으로 하고 판단은 LLM에 맡긴다([[llm-evals]]). [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Team rule file, Delegate result format, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 키 없는 위임 모드로 쓸 만하다: 리뷰할 파일 선별(13개 중 8개, 제외 사유 `secret_exclude`·`default_path`·`binary`)과 규칙 매칭은 LLM 없이 결정적으로 되고, 호스트 에이전트(Claude Code)가 심은 문제 6종을 모두 critical·high로 잡았으며 XSS 2건은 브라우저에서 재현됐다(1회). 지적의 질은 OCR이 아니라 호스트 모델 몫이다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (판정) 팀 규칙을 저장소에 두는 용도에 맞다: `rule.json`의 FE 보안 규칙이 실제 지적(`search.ts:14` 인코딩 누락, `UserCard.tsx:8-12` useEffect 의존성 누락)의 근거가 됐고, 기본으로 빠지는 `.jsp`도 `include`로 넣을 수 있었다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (판정) 한계: 내장 규칙은 정적 분석기가 아니라 LLM 체크리스트라 결과가 결정적이지 않고, 위임 결과 JSON은 CLI가 검증하지 않아 커버리지 대조 스크립트를 따로 둬야 했으며, 테스트 파일은 기본으로 리뷰하지 않는다. 전체 모드와 README 벤치마크(Claude Code 대비 토큰 약 1/9)는 키가 없어 확인하지 못했다(문서 기준). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (판정) install_risk high: 설정이 없으면 `ANTHROPIC_*` 환경변수와 `~/.zshrc` 등 셸 rc의 `export ANTHROPIC_*`를 찾아 키로 쓰고([[cautions]] 7번), README의 `install.sh`는 `/usr/local/bin`에 필요하면 sudo로 쓴다([[cautions-medium]] 121번). 낮추는 법: 릴리스 바이너리를 `sha256sum.txt`로 맞춰 받고, `--skill open-code-review-delegate`로 위임 스킬만 프로젝트 범위에 넣고(스킬 권한은 [[cautions-medium]] 94번), 전체 모드는 `ocr config`로 제공자를 먼저 정하거나 `env -i`·가짜 HOME 래퍼로 돌린다. 그 밖에 [[cautions-low]] 259번(목록 밖 비밀 파일), 275번(저장소 밖 diff 조각), 309번(61MB). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (판정) 비교: [[plannotator]]는 사람이 단 줄 코멘트를 에이전트에게 넘기는 반대 방향이라 대체가 아니라 짝이다. 같은 실험대에 올린 적은 없고, 2026-12-04 스킬 리뷰([[claude-plugins-official]] `review-pr` 221.0초·65,451토큰, [[gstack]] `/review` 605.1초)는 12줄 diff에서 잰 값이라 이 도구의 13개 파일 브랜치와 바로 비교하지 않는다([[code-review]])(1회). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

## What it is

- 알리바바가 사내에서 쓰던 AI 코드 리뷰 도구이며 2026년 5월에 공개됐다. 라이선스는 Apache-2.0이다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 2026-12-01 기준 GitHub 스타는 57,555개이고 버전은 `open-code-review v1.14.6 (9791d18) darwin/arm64`다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 본체는 Go 바이너리 하나다. lock 파일, `dist/`, 테스트, `.npmrc` 같은 비밀 파일, 바이너리를 제외하고 경로에 맞는 규칙 문서를 붙인 뒤 LLM 에이전트가 파일을 읽고 코드를 검색하며 줄 단위 코멘트를 만든다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 명령은 12개이고 주로 쓰는 것은 `review`(diff 리뷰), `scan`(파일 전체 리뷰), `delegate`(위임 모드), `rules`, `session`, `viewer`다. 나머지는 `auth`, `completion`, `config`, `help`, `llm`, `version`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `delegate`의 도움말은 "Output review spec for host-agent delegation (no LLM required)"다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 전체 모드는 파일을 묶어(bundling) 하위 에이전트마다 따로 리뷰하고, 큰 파일은 plan 단계를 먼저 거친다. 그 뒤 코멘트 위치 보정과 반성 필터가 돌고 `--analysis`를 주면 동작·영향 분석이 붙는다. (README와 소스 설명, 직접 실행하지 못함) [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 출력 형식은 text, json, sarif 중에 고르고 세션이 저장돼 `ocr viewer`로 다시 볼 수 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 내장 LLM 제공자는 Anthropic, OpenAI, Gemini, Bedrock, DeepSeek, Kimi, 로컬 LiteLLM 등 30개이고 `ocr llm providers`는 키 없이 돈다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 지원 확장자는 144개다. `.vue`, `.svelte`, `.html`, `.css`는 들어 있고 `.jsp`는 없다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 에이전트용 스킬이 두 개 들어 있다: `open-code-review`(전체 모드)와 `open-code-review-delegate`(위임 모드). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## How to run

- 설치: GitHub 릴리스에서 darwin-arm64 바이너리를 받고 `sha256sum.txt`와 `shasum -a 256`으로 맞춘다. Go는 필요 없다. 필요한 것은 Git 2.41+와 `ocr` 바이너리. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `curl -fsSL -o opencodereview-darwin-arm64 https://github.com/alibaba/open-code-review/releases/download/v1.14.6/opencodereview-darwin-arm64` 후 `ln -s opencodereview-darwin-arm64 ocr`, `ocr --version && ocr --help`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 리뷰 대상 미리 보기(키 불필요): `ocr review --preview --from main`. 13개 중 8개를 "Will review", 5개를 "Excluded from review"로 보여 주고 제외 사유(`secret_exclude`, `default_path`, `binary`)를 붙인다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 스킬을 프로젝트 범위로만 설치: `npx skills@1.9.0 add <레포 경로> --skill open-code-review-delegate -a claude-code -y --copy`. 결과는 `.claude/skills/open-code-review-delegate/SKILL.md`와 `skills-lock.json`이고 실제 `~/.claude`, `~/.agents`는 그대로였다. 이때 HOME도 작업 폴더 안 빈 폴더로 돌렸다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 팀 저장소 등록은 `npx skills add alibaba/open-code-review`다. 이 명령 그대로는 실행하지 않았고 로컬 클론을 소스로 지정해 설치했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- Claude Code 플러그인은 `/plugin marketplace add alibaba/open-code-review`, `/plugin install open-code-review@open-code-review` 순서이고 `/open-code-review:delegate-review` 명령이 생긴다. 이번에 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 스킬 흐름(설치된 SKILL.md 순서): `ocr delegate preview --format json --from main`으로 mode, merge_base, 리뷰 대상 목록을 받는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 이어서 `ocr delegate rule --format json --from main <리뷰할 파일 경로들>`로 같은 규칙을 쓰는 파일끼리 묶은 `groups`를 받는다. 이번에는 4묶음(기본 규칙, TS/JS 규칙, 팀 규칙, Java 규칙)이 나왔다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- diff는 파일마다 저장소 밖에 받는다: `git --no-pager diff --no-ext-diff --no-textconv --no-color --output=<저장소 밖 경로> <merge_base>..HEAD -- "<path>"`. 8개 모두 exit 0, 리뷰 뒤 삭제했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 호스트 에이전트가 파일별로 리뷰해 `result.json`을 적고 요약(total/reviewed/skipped/coverage_rate)과 동작 변화를 적는다. 형식은 SKILL.md의 Step 5~6을 따랐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 워크스페이스 모드는 `--from` 없이 `ocr delegate preview`다. 텍스트 형식에서는 제외 파일이 취소선과 사유로 표시된다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 규칙 확인: `ocr rules check <파일>`. 파일에 붙는 Source, Pattern, Rule을 보여 준다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 전체 모드(키 있을 때, 실행하지 않음): `ocr config provider`(대화형), `ocr llm test`, `ocr review --from main --analysis --format json -o result.json`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 세션 뷰어: `ocr viewer --addr localhost:5460 --open=never`가 `Viewer ready: http://localhost:5460`을 출력한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `ocr scan --path`(diff 없는 폴더 전체 리뷰)와 `--background-file`(요구사항 문서 전달)은 존재만 확인했고 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Team rule file

- 저장소에 `.opencodereview/rule.json`을 두고 경로 패턴과 규칙 문장을 적으면 그 경로의 파일에 리뷰 기준으로 붙는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 형식: 최상위 `include`(glob 배열)와 `rules` 배열. 각 항목은 `path`(glob), `rule`(문장), 선택적 `merge_system_rule`(boolean). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `merge_system_rule: true`이면 내장 규칙 뒤에 팀 규칙이 붙는다. `ocr rules check` 출력에서 `## System-Specific Rules (Mandatory)` 뒤에 `## User-Specific Rules (Mandatory)`가 이어졌다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 예: `{"include":["**/*.jsp"],"rules":[{"path":"src/client/**/*.{ts,tsx}","rule":"FE security (team rule):\n- innerHTML ... DOMPurify.sanitize() ...","merge_system_rule":true},{"path":"**/*.jsp","rule":"Legacy JSP: flag <%= %> or ${} output ... fn:escapeXml or <c:out>."}]}`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 규칙을 넣기 전 `ocr rules check src/client/UserCard.tsx`는 `Source: System built-in`, 넣은 뒤에는 `Source: Project (.opencodereview/rule.json)`과 `Pattern: src/client/**/*.{ts,tsx}`였다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 규칙 우선순위는 `--rule` 플래그, 프로젝트 `.opencodereview/rule.json`, `~/.opencodereview/rule.json`, 내장 규칙 순이다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 팀 규칙은 실제 지적의 근거로 쓰였다. `search.ts:14` 인코딩 누락과 `UserCard.tsx:8-12` useEffect 의존성 누락 지적이 이 규칙에서 나왔다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 전용 규칙이 없는 `public/search.html`에는 `Source: System built-in`, `Pattern: default` 규칙(Correctness, Security 등 질문 목록)이 붙는다. `.vue`, `.svelte`도 일반 규칙(default.md)이 적용된다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 기본으로 리뷰하지 않는 것: lock 파일, `dist/*.min.js`, `*.test.ts`, `__tests__/`, `__snapshots__/`, `.npmrc`, 바이너리. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `.jsp`는 기본으로 `unsupported_ext`로 제외된다. `"include": ["**/*.jsp"]`를 넣으면 리뷰 대상이 된다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Delegate result format

- 위임 결과는 호스트 에이전트가 `result.json`에 적는 코멘트 목록이다. 필드는 `path`, `content`, `start_line`, `end_line`, `category`, `severity`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 예: `{"path":"src/client/search.ts","start_line":11,"end_line":11,"category":"security","severity":"critical","content":"DOM-based XSS: ..."}`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 관찰된 category 값은 `security`, `bug`, `maintainability`, `other`이고 severity는 critical, high, medium, low다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `delegate preview --format json`의 키: `schema_version`("1"), `mode`("range" 또는 "workspace"), `merge_base`, `total_files`, `reviewable_count`, `excluded_count`, `reviewable_files[]`(`path`, `status`, `insertions`, `deletions`), `excluded_files[]`(여기에 `exclude_reason`). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `delegate rule --format json`의 키: `schema_version`, `groups[]`(`group_id`, `source`, `pattern`, `files`, `rule`). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- OCR은 위임 결과를 받지 않는다. CLI가 검증하거나 PR에 올리거나 뷰어에 저장하지 않으므로 빠진 파일, 줄 범위, enum 값은 preview JSON과 대조하는 스크립트(`tools/check_delegate_result.py`)를 직접 만들어 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 세션은 전체 모드 리뷰에서만 생겨서 위임 모드 결과는 `ocr viewer`에 나오지 않는다(뷰어가 빈 화면). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Observed results

- 예제 저장소 `sample-shop`(Express와 React)의 `feature/user-search` 브랜치는 13개 파일, +178줄이다. 노이즈로 넣은 lock, dist, 테스트, `.npmrc`, PNG는 모두 제외됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 리뷰는 8/8(100%) 커버, 코멘트 18건. 심은 문제 6종(SQL 인젝션, DOM XSS, 저장형 XSS 2곳, null 역참조, TS와 Java의 레이스)은 모두 critical이나 high로 잡혔다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 심지 않은 문제도 나왔다: Express 4의 async 예외 미처리, qty 검증 누락, useEffect 의존성 누락, profile API가 bio를 돌려주지 않는 계약 불일치. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `search.ts:11`(DOM XSS)과 `:17-19`(저장형 XSS) 지적은 헤드리스 브라우저에서 `onerror`가 실제로 실행되어 재현됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- JSP: include 전 `Files (0 reviewable / 1 total)`와 `excluded: unsupported_ext`, include 후 `Files (2 reviewable / 2 total)`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 키 없이 전체 모드: 0.25초 만에 `Error: resolve LLM endpoint: no valid LLM endpoint configured; ...`, `exit=1`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 바이너리 61MB, 다운로드 8초, 설치부터 첫 실행까지 약 1분. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- README의 벤치마크(정밀도·F1, Claude Code 대비 토큰 약 1/9)와 위치 보정·반성 모듈의 효과는 확인하지 못했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Limits and gotchas

- 전체(네이티브) 모드는 키가 필요해 돌려 보지 못했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- "내장 규칙"은 LLM 프롬프트라서 정적 분석처럼 결정적으로 잡아 주지 않는다. 지적의 질은 모델에 달려 있다. 결정적인 부분은 파일 선별, 제외 사유, 규칙 매칭까지다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 위임 모드에서는 OCR의 리뷰 에이전트, 위치 보정, 반성 모듈이 돌지 않는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 커버리지 검사 명령이 CLI에 없다. 에이전트가 파일을 건너뛰면 preview 목록과 대조해야 드러난다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 변화가 빠르다. 2026년 5월 공개 후 한 주에 패치 릴리스가 세 번(v1.14.4~v1.14.6) 나왔다. 스킬과 CLI 버전이 따로 움직여서 SKILL.md에 `--format`을 지원하지 않는 CLI 버전용 절차가 들어 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `install.sh`의 기본 경로는 `/usr/local/bin`이고 필요하면 sudo를 쓴다. npm 패키지는 postinstall에서 61MB 바이너리를 받는다(체크섬 확인). 둘 다 쓰지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `.vue`, `.svelte`에는 전용 규칙이 없다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Security and privacy

- 키 탐색 순서: `OCR_LLM_URL`/`OCR_LLM_TOKEN`/`OCR_LLM_MODEL`, `~/.opencodereview/config.json`, `ANTHROPIC_BASE_URL`/`ANTHROPIC_AUTH_TOKEN`/`ANTHROPIC_MODEL`. 에러 메시지에 드러난다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 소스(`internal/llm/resolver.go`)는 그 다음 `~/.zshrc`, `~/.bashrc`, `~/.bash_profile`, `~/.profile`의 `export ANTHROPIC_*`까지 읽는다. 회사 PC에서는 셸에 넣어 둔 개인 키가 모르는 사이에 리뷰에 쓰일 수 있다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 대응: `ocr-sandbox.sh` 래퍼로 `env -i`로 환경을 비우고 `HOME`과 `OCR_HOME`을 작업 폴더 안 빈 폴더로 바꿔 실행했다. 처음 쓸 때는 빈 환경에서 돌리거나 `ocr config`로 제공자를 먼저 정하는 편이 안전하다. OCR 설정이 먼저라서 이 방식이 통한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 래퍼 요지: `exec env -i PATH="$W/bin:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin" HOME="$W/home" OCR_HOME="$W/ocrhome" TERM=xterm-256color LANG=en_US.UTF-8 "$W/bin/ocr" "$@"`. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `.npmrc` 같은 비밀 파일은 `secret_exclude`로 리뷰 대상에서 빠진다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 설치 경로(릴리스 URL, npm postinstall)에서 예상 밖의 호스트는 없었다. 바이너리는 `sha256sum.txt`와 일치했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `skills add` 완료 메시지는 "Review skills before use; they run with full agent permissions."다. 설치한 SKILL.md는 에이전트 권한으로 실행되므로 읽고 쓴다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- `HOME`을 비운 덕에 `~/.opencodereview`는 생기지 않았다. 폴더 밖에 남은 것은 `~/.npm/_npx`와 uv 캐시뿐이었다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Use cases

- FE 보안 규칙 점검(해 봤다): `rule.json`에 innerHTML·dangerouslySetInnerHTML에는 DOMPurify, URL 값에는 encodeURIComponent 규칙을 커밋해 둔다. XSS 3곳과 인코딩 누락 1곳이 이 기준으로 지적됐고 2건은 브라우저에서 재현됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 키 없이 커밋 전 셀프 리뷰(해 봤다): Claude Code나 Codex에 위임 스킬을 프로젝트 범위로 설치하고 "main 대비 이 브랜치 리뷰해 줘"라고 시킨다. 목록은 OCR이 정하므로 건너뛴 파일이 커버리지에서 드러난다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 리뷰 대상 선별기만 따로 쓰기(해 봤다): `ocr delegate preview --format json`은 LLM 없이 제외 사유가 붙은 파일 목록 JSON을 준다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) PR 자동 리뷰, 키 필요: `action.yml`(GitHub Actions)로 인라인 코멘트와 고정 요약 코멘트를 남긴다. `examples/`에 GitLab CI, Gerrit, Bitbucket, Codeup용 게시 스크립트가 있고 `--format sarif`와 custom provider(사내 LLM 게이트웨이)도 가능하다고 한다. 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) 현대화(as-is → to-be) 화면의 PR 검토: 레거시 JSP는 `include`로 넣고 to-be 경로에 "as-is 입력 검증·권한 체크를 빠뜨리지 말 것" 같은 규칙을 붙이고, 요구사항은 `--background-file`로 넘긴다. JSP include까지만 확인했다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) 폴더 전체 훑기: diff가 없는 레거시 폴더에 `ocr scan --path`를 쓴다. 키가 필요해 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 맞는 사용자: 코딩 에이전트를 이미 쓰면서 팀 규칙을 저장소에 넣어 PR 리뷰 기준을 맞추고 싶은 팀. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Related

- [[code-review]] — AI 코드 리뷰 일반과 이 도구에서 얻은 교훈. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[agent-skills]] — `open-code-review`, `open-code-review-delegate` 스킬과 `npx skills add`([[skills-cli]]). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[legacy-modernization]] — JSP `include`와 to-be PR 검토 아이디어. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[claude-code]] — 이번 위임 모드의 호스트 에이전트. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[codex]] — 위임 모드가 지원하는 다른 호스트 에이전트. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[plannotator]] — 반대 방향의 리뷰 도구. 사람이 diff에 단 줄 코멘트를 "검증되지 않은 리뷰 입력"으로 에이전트에게 넘긴다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[promptfoo]] — "조건은 코드가, 판단은 LLM이" 같은 구조. OCR은 리뷰 대상 선별·규칙 매칭을, promptfoo는 LLM 출력 조건 검사(JSON 스키마, JS 규칙, 정규식, ROUGE)를 결정적으로 한다. 위임 결과 JSON을 검증 스크립트로 확인한 것도 같은 계열이다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[llm-evals]] — LLM 출력 평가 개념과 결과 검증 방식.
- [[cautions]] — 키 자동 탐색(high)과 설치 주의점 순위.
- [[2026-12-01-open-code-review]] — 원문 글.
