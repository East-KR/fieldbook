---
name: archify
description: 에이전트가 타입이 정해진 JSON으로 다이어그램(architecture, sequence 등 10종)을 쓰면 렌더러가 배치하고 실제 Chrome 검사를 거쳐 인터랙티브 HTML 한 파일로 내주는 에이전트 스킬. 코드 근거 검증, 아키텍처 진단(Code Analysis), 변경 비교(Architecture Delta)가 들어 있다. 코드와 맞춘 구조도나 요청 흐름 그림을 에이전트에게 맡길 때, 또는 diagram-design과 고를 때 읽는다.
aliases: ["archify", "Archify", "아키파이", "tt-a1i/archify", "archify.si", "archify-pr", "Architecture Diagnosis", "아키텍처 진단", "Code Analysis", "Architecture Delta", "archify.mjs"]
metadata:
  type: agent-skill
  repo: tt-a1i/archify
  homepage: https://archify.si
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 다이어그램, 코드 이해]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-archify, 2026-12-01-floorplan, 2026-12-01-git-ai, 2026-12-04-skills-cli]
  goals: [code-understanding]
  use_when: "코드 근거(파일·줄 범위)를 커밋 기준으로 검증한 구조도나 요청 흐름 그림을 눌러 보며 읽게 만들 때. Fieldbook `tools/` 구조도의 근거 31곳이 `verified`였고 한 장이 약 10초에 실제 Chrome 검사를 포함한 네 관문을 통과했다(1회)."
  avoid_when: "문서에 두고 자주 고치는 정적 그림(결과 HTML 한 장 0.94MB, mermaid나 diagram-design), 검사 통과를 보기 좋음으로 믿을 때(구간 이름·경계선 라벨 걸침은 눈으로 찾음), 한국어 문장으로 타입 추천을 받을 때(`guide`가 low 신뢰도라 타입을 직접 지정)."
  install_risk: medium
  cost: "설치 0.91초(448 파일 23MB), 한 장 finalize 약 10초(위치 지정 재실행 1.8초), 결과 HTML 939,724바이트(diagram-design 시퀀스 15,329바이트)(1회)"
  evidence: one-run
---

## Current picture

- 에이전트가 `candidate.json`(타입이 정해진 JSON)을 쓰고, 스킬에 든 렌더러가 배치한다. `finalize` 한 번이 `validate` → `deliver` → `check` → `browser-check`(실제 Chrome) 네 관문을 돌리고, 통과할 때만 결과 HTML을 바꾼다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 프로젝트 범위로 설치(`npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --copy --yes`, 448개 파일 23MB)하고 스킬 절차대로 두 장을 그렸다: 캐시 미스 시퀀스, Fieldbook `tools/` 구조도. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 시퀀스는 첫 초안이 10.1초 만에 네 관문을 통과했지만, 두 번째 구간 이름이 상자 안에 들어간 것은 눈으로 보고 고쳤다(구간 사이 13px → 25px 이동). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 구조도는 근거 31곳이 커밋 `9cd9de7` 기준으로 `verified`였다. 자동 배치(`layout.mode: "auto"`)가 교차 9개·우회 1개를 만들었고 결과 기록(`visualReviewRecommendation`)이 먼저 경고했다. 위치만 한 번 고쳐 경고가 사라졌다(1.8초). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 결과 HTML은 시퀀스 한 장이 939,724바이트(뷰어 스크립트 약 540KB, CSS 약 350KB 중 글꼴 88KB)이고, 열 때 외부 네트워크 요청은 0건이었다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 레포는 GitHub 기준 1,974,326KB, 커밋 3,087개지만 최신 트리는 134.8MB다. 얕은·blobless·sparse 클론은 41MB였다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 가장 중요한 주의점: explainer 기본값이 `proactive`라 설치하면 에이전트가 복잡한 답에 묻지 않고 HTML 페이지를 만든다. `finalize`는 약 24시간마다 업데이트를 확인한다(`ARCHIFY_UPDATE_CHECK_DISABLED=1`로 끔). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 이 글의 얕은·blobless·sparse 클론(41MB)은 [[git-ai]] 글이 `.git` 없는 graft 작업 공간과 견주는 기준 예로 쓰였다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Observed results, Repository evidence, Code Analysis, Architecture Delta, Viewer and exports, Comparison with diagram-design, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 코드 기반 구조도에 맞다: 노드마다 파일·줄 근거를 달아 `--repo-root`로 커밋 기준 검증(31곳 `verified`)을 받고, 노드를 누르면 줄 범위가 보인다. 결과 HTML은 열 때 외부 요청 0건이었다(1회). [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) 검사 통과가 보기 좋음을 보장하지 않는다: 시퀀스는 첫 초안이 네 관문을 통과했지만 구간 이름이 상자 안에 들어간 것을 눈으로 보고 고쳤고, 13노드 구조도의 자동 배치는 교차 9개를 만들어 위치를 직접 정해야 했다(결과 기록이 먼저 경고함)(1회). [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) 그림 도구 나눠 쓰기: 정적 브랜드 그림은 [[diagram-design]](같은 성격 시퀀스 15,329바이트, 열 때 Google Fonts 요청), 눌러 보는 코드 근거 구조도는 archify(939,724바이트, 외부 요청 0), Git에 두고 자주 고치는 문서 그림은 [[mermaid]]다. 두 스킬 모두 검사 뒤 눈으로 한 번 더 봐야 했다. 서로 다른 그림을 잰 비교다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (판정) Code Analysis와 Architecture Delta는 가볍게만 확인했다: 파이썬 7파일 진단 0.8초(복잡도 지적 2), 스킬 예제 구조도 비교 0.65초. JS·JSP 레거시 결합도 진단과 as-is/to-be 비교는 아이디어 단계이고([[legacy-modernization]]), Delta는 작성한 IR끼리의 비교라 런타임 영향은 추론하지 않는다(1회). [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 기본 켜짐 사용 기록 텔레메트리. README 설치 경로인 skills CLI가 기본으로 사용 기록을 보낸다([[cautions-medium]] 102번, `DISABLE_TELEMETRY=1`로 끔). 설치하면 explainer가 기본 `proactive`라 복잡한 답에 묻지 않고 HTML 페이지를 만들고, 끄려면 전역 규칙 파일에 `[archify explainer: on-demand]`를 쓰라고 한다(53번). README 기본 설치는 `--global`이고 원격 `llms.txt`를 에이전트에게 따르게 한다([[cautions-low]] 278번). 그 밖에 24시간마다 업데이트 확인(267번), 127.0.0.1 로컬 서버(286번), 결과·레포 크기(318번). 낮추는 법: 프로젝트 범위 설치, `ARCHIFY_UPDATE_CHECK_DISABLED=1`, 서버 없이 `code-analysis prepare`. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## What it is

- GitHub 설명: "Turn any idea, plan, or codebase into an interactive diagram or one-page answer". 스타 101,972, 포크 6,981, 라이선스 Apache-2.0(예전 릴리스의 MIT 허락 유지), 분석 커밋 `601d044`, 버전 v3.3.3. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 설치본: `SKILL.md`(160줄), 렌더러, 스키마, 예제, Node CLI `bin/archify.mjs`. 스킬 안에서 추가 설치가 필요 없다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 타입 10종: architecture, workflow, sequence, dataflow, lifecycle, ERD, class, tree, timeline, waterfall. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 요청마다 작업 폴더 `.archify/<타입>-<이름>-<시각>/`을 새로 만들고, 작성 기본값 문서·타입 예제·스키마를 읽은 뒤 `candidate.json`을 쓴다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 실패하면 결과를 바꾸지 않고 고칠 대상과 허용되는 수정 방법을 JSON으로 돌려준다. 스킬은 수정을 두 번까지로 제한한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 함께 든 기능: 아키텍처 진단(Code Analysis), Story(1080p 영상), PR 변경 그림 동반 스킬 `archify-pr`, 한 페이지 답 explainer. [source: 2026-12-01-archify | as-of: 2026-12-01]

## How to run

- 목록 확인(실행함): `npx -y skills@latest add https://archify.si --list --full-depth` → `Found 2 skills`(archify 448, archify-pr 4). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 프로젝트 범위 설치(실행함, `--global` 없이): `npx -y skills@latest add https://archify.si --skill archify --skill archify-pr --agent claude-code --copy --yes`. skills CLI 1.9.1, 0.91초. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 설치 점검: `node .claude/skills/archify/bin/archify.mjs doctor` → 28개 `[ok]`, `Archify is ready.` [source: 2026-12-01-archify | as-of: 2026-12-01]
- 타입 고르기: `node .claude/skills/archify/bin/archify.mjs guide "<문장>"` (`--json` 가능). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 그리기: `node .claude/skills/archify/bin/archify.mjs finalize <type> <candidate.json> <output.html> --quality showcase --json`. 코드 근거가 있으면 `--repo-root <repo>`를 붙인다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 다시 그리기: 한 번 browser-check를 거친 출력 경로에는 새 `--out-dir <folder>/review-2`를 준다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 배치 확인: `validate architecture <candidate.json> --layout-json --repo-root <root>`로 렌더러가 고른 좌표를 본다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 캡처 증거: `visual-check <output.html> --out-dir <dir> --summary --require-provenance` → 1440×900, 2048×1320 라이트·다크 PNG 4장과 모아 보기 HTML(1.7초). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 정적 SVG: `node .claude/skills/archify/bin/export-svg.mjs <diagram.html> <image.svg> light`(5.8초). 같은 이름 파일이 있으면 `Output already exists`로 거절한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 격리 실행에 쓴 환경: `env -i`, 가짜 HOME·TMPDIR, `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`, `ARCHIFY_UPDATE_CHECK_DISABLED=1`, `ARCHIFY_CHROME=<Chrome for Testing + --use-mock-keychain 래퍼>`. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Observed results

- 설치 출처는 GitHub이 아니라 `archify.si`의 `/.well-known/agent-skills/index.json`(sha256 붙은 ZIP)이다. `skills-lock.json`에는 커밋 대신 digest(`sourceType: "well-known"`)가 남는다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 설치본은 클론 `archify/`와 비교해 스크립트 목록을 뺀 `package.json` 하나 말고 같았다. 요약 문구의 `./.agents/skills/archify`는 생기지 않았고 실제는 `./.claude/skills/archify`였다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `guide`: 영어 문장 → `API request chain [sequence]`, Confidence medium. 같은 내용의 한국어 문장 → `System overview [architecture]`, Confidence low. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 시퀀스(참가자 4, 메시지 11, 구간 2, 카드 2, `meta.locale: "ko"`): 1차 10.1초, 2차 9.9초 통과. browser-check는 라이트 4개 화면 크기 + 다크 2개를 재고, 최소 글자 노드 7px·라벨 8.5px였다. 통과 기록에는 `visualReview: "not-requested"`가 남는다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 구조도(노드 13, 관계 15, 경계 1): 1차 10.3초, `resolvedCrossovers: 9`, `routesOverSuggestedBends: 1`. 위치만 고친 2차 1.8초, `visualReviewRecommendation: null`. 남은 흠: "글 한 파일" 라벨이 경계선 위에 걸침. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Repository evidence

- `meta.repository`에 `origin` 주소와 40자리 커밋을 고정하고, 노드마다 `sources`(경로, `line`, `end_line`, 최대 3개)를 단다. `--repo-root`로 finalize하면 `repositoryReferences`가 `verified`와 개수를 보고한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- `origin` 원격이 반드시 있어야 한다. git이 아닌 폴더는 복사해 커밋하고, 접속되지 않는 식별용 주소(`https://fieldbook.invalid/oss/tools.git`)와 `link_mode: "local-only"`로 검증했다. local-only면 웹 링크 없이 경로와 줄 번호만 보인다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- (추정) 공개 GitHub·Gitee·GitLab 레포는 `link_mode: "web"`으로 근거가 커밋 링크가 된다. 해 보지 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 노드를 누르면 "시맨틱 패스포트"에 "검증된 소스"(예: `html2md.py` L19–27, L49–51, L71–72)와 업스트림·다운스트림 개수가 나온다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Code Analysis

- 근거가 있는 architecture가 통과하면 결과 기록에 `codeAnalysisOffer`가 붙는다. 제안 명령 `archify start`는 `127.0.0.1`의 임의 포트에 서버를 연다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 서버 없이: `archify.mjs code-analysis prepare <repo> --out <dir> --language py --locale en --ir <candidate.json>` → `analysis/repo.analysis.html`. Fieldbook `tools/`에서 0.8초, 파일 7, 함수 18, 모듈 7, 파일 의존 0, info 지적 2(`cmd_search` 복잡도 23, `cmd_check` 복잡도 20·중첩 5). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 파이썬 분석기는 `pyright-parser@1.1.414/python-3.14`로 Node만으로 돈다. README에는 JS/TS와 Java도 지원한다고 적혀 있다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- `--ir`로 구조도를 주면 노드별 지적 수가 붙는다. 근거 파일로 매핑하므로 같은 파일을 근거로 단 노드끼리 숫자가 겹친다(`ambiguousModules` 5건, "LLM 에이전트" 노드에도 2). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 진단 화면 언어는 `en`, `zh-CN`만 된다. Atlas 탭은 다크로 열리고 테마 버튼으로 라이트로 바꿀 수 있다. 지적마다 "Copy task for AI" 버튼이 있다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Architecture Delta

- `archify.mjs compare architecture <base.json> <head.json> <out.html> --json`. 스킬 예제 `checkout-platform.base/head`로 0.65초, 컴포넌트 추가 1·변경 1·삭제 1·이동 1, 연결 추가 1·변경 2·삭제 1·경로 변경 1, Before / Delta / After를 오가는 HTML 약 2.67MB. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 한계 문구: "Authored Architecture IR only; no runtime impact, causality, risk, or mergeability is inferred." 화면은 다크로 열리고 Theme 버튼으로 라이트가 된다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Viewer and exports

- 키: `T` 테마(`data-theme` light ↔ dark), `S` 시각 스타일(classic → signal-flow → blueprint → editorial), `E` 내보내기, `R` 경로, `/` 노드 찾기. 주소 `#route=a~b`, `#focus=<id>&reach=downstream`으로 상태를 공유한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 내보내기 메뉴에서 받은 파일: PNG 4096×3128 596,079바이트, 라이트 SVG 188,332바이트, WebM(6초) 354,202바이트(6.2초 걸림). SVG에는 글꼴이 data URI로 들어 있다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- `meta.locale: "ko"`면 범례, 버튼, 접근성 문구까지 한국어다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Comparison with diagram-design

- [[diagram-design]]은 에이전트가 SVG 좌표를 직접 쓰고, archify는 JSON을 쓰고 렌더러가 배치한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 같은 성격의 시퀀스가 diagram-design은 정적 HTML 15,329바이트, archify는 뷰어가 든 HTML 939,724바이트였다(서로 다른 그림, 각 글 기준). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 열 때 외부 요청: diagram-design은 Google Fonts, archify는 없음. 코드 근거 검증은 archify에만 있다. 타입은 52종 대 10종. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 나눠 쓰기: 문서·발표용 정적 브랜드 그림은 diagram-design, 눌러 보며 읽는 코드 기반 구조도는 archify. 둘 다 검사 통과 뒤 눈으로 한 번 더 봐야 했다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Limits and gotchas

- 자동 배치는 경계(boundary) 밖에 저장소를 둔 13노드 구조도에서 교차 9개를 만들었다. 스킬 규칙상 수정은 위치·크기만 한 번이고, 교차가 늘면 되돌리고 두 번째 배치 수정은 하지 않는다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 네 관문 통과가 보기 좋음을 보장하지 않는다: 시퀀스 구간 이름 위치, 경계선에 걸친 라벨은 어느 검사도 짚지 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 결과 HTML 한 장이 약 0.94MB로 대부분 뷰어 코드다. (추정) 레포에 커밋해 가며 고치면 히스토리가 커진다. archify 레포의 HTML 80개가 53.8MB다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- `guide`는 한국어 문장에 low 신뢰도 기본값을 낸다. 한국어로는 타입을 직접 지정하는 편이 낫다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 레포가 크다: 최신 트리에서 `docs/` 47.7MB, `examples/` 26.9MB, `archify/` 24.0MB, 가장 큰 파일은 `typescript.cjs` 9.9MB. 클론은 `--depth 1 --filter=blob:none --sparse` 권장(41MB, 2.2초). [source: 2026-12-01-archify | as-of: 2026-12-01]
- `env -i`로 돌리면 사설 루트 인증서 경로(`NODE_EXTRA_CA_CERTS`)가 빠져 skills CLI가 `fetch failed`를 냈다. 그 경로만 넘겨 해결했다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Security and privacy

- explainer 기본 모드 `proactive`: 복잡한 흐름·진단·비교·테스트 보고 같은 답에 묻지 않고 HTML 페이지를 만든다. 바꾸려면 `[archify explainer: on-demand]` 한 줄을 에이전트 전역 규칙 파일(`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md` 등)에 쓰라고 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 업데이트 확인: `finalize`가 약 24시간마다 `https://tt-a1i.github.io/archify/skill-updates/archify/stable.json`을 받고 상태를 `~/Library/Caches/archify-skill`에 쓴다. `ARCHIFY_UPDATE_CHECK_DISABLED=1`로 끈다. README는 서버가 IP와 시각만 본다고 적었다. 이번에는 꺼서 요청을 관찰하지 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- `preview`, `start`, `code-analysis serve`는 `127.0.0.1`의 임의 포트(`listen(0)`)에 서버를 연다. `open`은 `--open`을 줄 때만 부른다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 설치된 다른 에이전트 CLI를 찾아 실행하는 코드는 없었다(grep). PR 첨부는 요청할 때만 `gh`를 부른다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- README의 기본 설치는 `--global`이고, 에이전트에게 원격 `llms.txt`를 읽혀 설치하게 한다. llms.txt 절차는 범위 확인과 두 스킬 목록 확인을 요구한다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Use cases

- 아키텍처 설명과 온보딩: Fieldbook `tools/` 구조도를 근거 검증과 함께 그리고, 패스포트로 줄 범위를 보여 줬다(해 봄). [source: 2026-12-01-archify | as-of: 2026-12-01]
- (아이디어) 레거시 화면 흐름 설명: "저장 버튼 → 화면 스크립트 → 서버 API → DB → 다음 화면"을 sequence로, 화면 이동이 많으면 workflow로 그리고 레거시 코드 줄 범위를 근거로 단다. [[legacy-modernization]] [source: 2026-12-01-archify | as-of: 2026-12-01]
- (아이디어) 레거시 프론트엔드 결합도 먼저 보기: Code Analysis를 JS/TS 레거시 코드에 돌린다. 이번에는 파이썬만 해 봤다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- as-is / to-be 비교 리뷰: `compare`로 두 구조도의 추가·삭제·변경을 센다. 스킬 예제로만 해 봤다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- README·API 문서의 정적 그림: `export-svg.mjs`로 라이트 SVG(188KB, 글꼴 내장)를 뽑았다(해 봄). [source: 2026-12-01-archify | as-of: 2026-12-01]

## Related

- [[skills-cli]] — skills CLI well-known 출처 설치와 프로젝트 범위 설치. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[diagram-design]] — 좌표를 직접 쓰는 정적 다이어그램 스킬, 비교 대상. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[mermaid]] — 문서에 둘 자주 고치는 정적 그림은 Mermaid나 diagram-design으로 두고 나눠 쓰자는 결론. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[legacy-modernization]] — 화면 흐름 설명과 as-is/to-be 비교의 후보. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[agents-md]], [[codex]] — explainer 모드를 바꾸는 줄을 전역 규칙 파일(`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`)에 쓰게 한다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[floorplan]] — Floorplan README에 "Floorplan, Archify or Understand Anything?" 비교표가 있다. Floorplan은 Archify와 [[understand-anything]]을 같은 종류의 다른 질문에 답하는 도구로 구분한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[cautions]] — explainer 기본 동작, 업데이트 확인, 로컬 서버, 결과·레포 크기, well-known 설치 출처.
- [[git-ai]] — gitai 글이 archify의 `--depth 1 --filter=blob:none --sparse` 클론(41MB, GitHub 기준 1,974,326KB)을 graft 작업 공간(`.git` 없음, 이력은 서버 API)과 비교하는 예로 인용했다. 얕은·sparse 클론은 잘린 `.git`이 남고 착륙은 일반 클론과 같다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
