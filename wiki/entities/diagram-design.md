---
name: diagram-design
description: 코딩 에이전트가 52가지 다이어그램(아키텍처, 시퀀스, 트리맵 등)을 HTML 파일 하나(인라인 SVG)로 브랜드에 맞춰 그리게 하는 에이전트 스킬. 규칙 문서, 템플릿, 검사 스크립트, 작은 MCP 서버가 들어 있다. 에이전트에게 설계 문서·리뷰·온보딩용 그림을 맡기거나 Mermaid 대안을 고를 때 읽는다.
aliases: ["diagram-design", "Diagram Design", "다이어그램 디자인", "cathrynlavery/diagram-design", "diagramdesign.dev", "No Mermaid slop", "diagram-design MCP", "mcp_server.py"]
metadata:
  type: agent-skill
  repo: cathrynlavery/diagram-design
  homepage: https://diagramdesign.dev
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 다이어그램, MCP]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-diagram-design, 2026-12-01-open-design, 2026-12-02-skills-over-mcp, 2026-12-04-skills-cli]
  goals: [code-understanding]
  use_when: "설계 문서·발표·온보딩에 브랜드 토큰을 입힌 정적 그림(52종)을 에이전트에게 맡길 때. 세 장 모두 두 검사기 0건으로 첫 초안이 나왔고 style-guide.md 토큰 표 하나로 브랜드가 바뀌었다(1회)."
  avoid_when: "Git에 두고 자주 고치는 문서 그림(같은 시퀀스가 mermaid 617바이트 대 15,329바이트, README도 Mermaid를 권함), 코드 근거를 달고 눌러 보는 구조도(archify), 렌더링해서 볼 수단(Playwright)이 없는 환경(검사 통과 뒤 글자 잘림을 눈으로 찾음)."
  install_risk: medium
  cost: "설치본 327개 6.3MB(75%가 예제 HTML), 시퀀스 한 장 HTML 15,329바이트(Mermaid 617바이트), MCP check 11~27ms·render 1.6초, PNG 미리보기 1.8초(1회)"
  evidence: one-run
---

## Current picture

- 에이전트가 읽는 다이어그램 규칙 묶음이다. `SKILL.md`(388줄)와 레퍼런스 71개(그중 타입별 52개), 템플릿, 예제 238개, 파이썬 스크립트 10개로 이루어진다. 에이전트가 타입 문서를 읽고 SVG 좌표를 직접 쓴다(렌더러가 배치하지 않는다). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 프로젝트 범위로 설치(`npx skills add`, `./.claude/skills/diagram-design`, 327개 파일 6.3MB)하고, 스킬 절차를 직접 따라 세 장을 그렸다. Fieldbook 구조도(Architecture), MCP 호출 시퀀스(Sequence), 설치본 트리맵(Treemap)이다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 두 검사기 `self_check.py`·`verify_geometry.py`는 세 장 모두 첫 초안부터 0건이었다. 렌더링해서 보는 단계에서만 결함이 나왔다: 시퀀스 LOOP 가드 문구가 라벨 마스크에 잘림, 트리맵 범례 한글이 아래 가장자리에서 잘림. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 브랜드는 `references/style-guide.md`의 토큰 표 하나다. Fieldbook 토큰을 넣자 레포의 `verify-contrast.py`가 `ink-strong`(#111111, 빨강 위) 3.95:1을 잡았고 `#ffffff`로 바꿔 20개 검사를 통과했다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 동봉 MCP 서버(`scripts/mcp_server.py`, stdio)는 도구 3개(`check`, `render`, `export`)를 준다. `check`는 11~27ms, `render`는 1,581ms였다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 같은 시퀀스가 [[mermaid]]로는 19줄 617바이트, diagram-design으로는 HTML 193줄 15,329바이트였다. README도 Git에서 자주 바뀌는 문서에는 Mermaid가 낫다고 인정한다. 코드 기반 인터랙티브 구조도는 [[archify]]와 비교된다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 주의: 생성된 HTML과 SVG는 열 때마다 Google Fonts에 요청한다. 브랜드 프로필과 기본 스킨 백업은 홈 폴더 `~/.diagram-design/profiles/`에 저장된다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[open-design]]도 토큰을 결과물에 그대로 구워 넣어(`:root` 블록), 디자인 시스템을 바꿔도 이미 만든 결과물은 그대로일 것으로 보인다(원문 추정). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (아이디어, 2026-12-02) 설치본 327개 6.3MB는 MCP 스킬 확장(SEP-2640)이 권하는 한도(파일 512개, 16MiB) 안이지만 예제 HTML이 75%라 Claude Code 디렉터리 커넥터 스캔 한도(스킬 400KB)는 넘는다. 스킬 안에 서버를 넣은 지금 구조는 Skills over MCP와 방향이 반대다. [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, Brand onboarding, Checks and gates, MCP server, Mermaid comparison, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 브랜드를 입힌 정적 그림에 맞다: 규칙(4px 격자, 노드 9개·화살표 12개 한도)과 두 검사기를 따르자 세 장 모두 첫 초안부터 검사 0건이었고, 브랜드는 style-guide.md 토큰 표 하나로 바뀌었으며 레포의 대비 검사기가 3.95:1 미달 색을 잡았다(1회). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (판정) 검사기만으로는 부족하다: 시퀀스 LOOP 가드 문구 잘림과 트리맵 범례 한글 잘림은 검사 0건인 그림을 PNG로 렌더링해서 볼 때만 나왔다. 렌더링 단계에 Playwright가 필요하고, 대비·트리맵·CI 검사기는 설치본이 아니라 레포 클론에만 있다(1회). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (판정) 그림 도구 나눠 쓰기: 같은 시퀀스가 [[mermaid]]로 19줄 617바이트, 이 스킬로 HTML 15,329바이트였고 README도 자주 바뀌는 문서에는 Mermaid를 권한다. 코드 근거를 검증하는 눌러 보는 구조도는 [[archify]]다(다른 그림, 939,724바이트). 브랜드가 hex로 인라인돼 브랜드를 바꾸면 다시 생성해야 한다(1회). [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- (판정) install_risk medium: 스킬 자체는 프로젝트 안에서 끝난다(스크립트에 네트워크·홈 폴더 쓰기 코드 없음, grep). medium은 README 첫 설치 경로인 skills CLI가 기본으로 사용 기록을 보내기 때문이다(기준 2, [[cautions-medium]] 102번). 스킬은 에이전트 권한 그대로 돈다(94번). 그 밖에 결과 HTML·SVG가 열 때마다 Google Fonts에 요청하고(그림 내용은 안 감, [[cautions-low]] 246번), URL 브랜드 onboarding은 사이트를 방문하며(262번), 프로필 백업을 `~/.diagram-design/profiles/`에 쓴다(290번). 낮추는 법: `DISABLE_TELEMETRY=1`로 프로젝트 범위 설치, style-guide.md 직접 수정, `Font source`를 `system`으로(문서 기준). [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (판정) 비용: 설치본 6.3MB 중 75%가 예제 HTML이고 한 장에 실제로 읽는 것은 SKILL.md·타입 문서·스타일 가이드·템플릿 정도다(추정). 동봉 MCP `check`는 11~27ms, `render`는 1.6초였다(1회). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## What it is

- README는 "An agent skill that draws diagrams as one self-contained HTML + SVG file, in your brand. 52 diagram types. No shadows. No Mermaid slop."라고 소개한다. 라이선스 MIT, GitHub 스타 76,615(2026-12-01), 분석 커밋 `c2ca51d`, 플러그인 매니페스트 2.6.185. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 결과물은 CSS와 인라인 SVG가 다 들어 있는 HTML 파일 하나다. 외부 요청은 Google Fonts뿐이다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 진행 순서: 템플릿(`assets/template.html`) 복사 → 타입 문서 읽기 → SVG 쓰기 → `self_check.py`·`verify_geometry.py` → PNG로 렌더링해 보기. 렌더링 단계에서는 결함을 적어도 하나 찾거나, 점검 항목마다 왜 해당이 없는지 말하라고 한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 그리기 전에 타입, 크기 프리셋, 예산 때문에 빠지는 것을 한 줄로 밝히라고 한다(SKILL.md §3). 사용자가 답할 수 없으면 진행하고 가정을 적는다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 숫자 규칙: 좌표는 4px 격자, 한 장에 노드 9개·화살표 12개, 강조색은 한두 곳, 화살표 라벨은 선에서 6~10px 띄우고, 대각선 연결선은 쓰지 않는다. 노드가 9개를 넘으면 두 장으로 나눈다. 시퀀스는 생명선 5개·메시지 12개까지다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 타입 문서의 코드 조각은 색과 글꼴을 역할 자리표시자(`{ink}`, `{accent @ 0.50}`, `{node-name}`)로 쓰고, 에이전트가 style-guide.md 값으로 바꿔 넣는다. 결과 HTML에는 hex 값이 인라인된다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 한글 규칙: 글꼴 스택에 Noto Sans KR과 Noto Serif KR이 들어 있다. 글자 폭은 글자마다 계산(한글 1em)하고, 한글은 12px 아래로 줄이지 않는다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- Mermaid, draw.io, Excalidraw, PlantUML 원본을 읽어 다시 그리는 import 절차가 있다. 렌더러의 좌표·색·글꼴은 버리고 내용만 가져간다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## How to run

- 프로젝트 범위 설치(실행함, 가짜 HOME과 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`): `npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes`. skills CLI 1.9.1. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 설치 결과는 `./.claude/skills/diagram-design`(레포 `skills/diagram-design`과 `diff -rq` 동일)과 커밋 SHA가 적힌 `skills-lock.json`이다. 요약 문구에는 `./.agents/skills/diagram-design`이 나왔지만 그 폴더는 생기지 않았다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 검사: 스킬 폴더에서 `python3 scripts/self_check.py <file>`, `python3 scripts/verify_geometry.py <file>`. 표준 라이브러리만 쓴다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 미리보기: `uv run --with playwright==1.63.0 python -I scripts/export_png.py <file> preview/<name>.png 1`(1.8초). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- SVG 내보내기: `python3 scripts/export_svg.py <file> <out.svg>`. 표준 라이브러리만으로 돌았고, 13,955바이트 SVG에 Google Fonts `@import`가 들어 있었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- Mermaid 다이제스트: `python3 scripts/mermaid_extract.py <file.mmd>`. 생명선 4, 메시지 12, `loop` 구간, 예산 통과 여부, 타입 후보를 표로 냈다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 레포 클론에만 있는 검사기: `scripts/verify-contrast.py --style-guide <path>`, `scripts/verify-treemap.py <file>`, `scripts/verify-skin-polarity.py <file>`, `scripts/check-diagrams.py '<glob>'`(GitHub Action이 부르는 러너). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 에이전트 등록 명령(README, 실행하지 않음): `claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py`. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Brand onboarding

- 첫 그림 전 게이트(SKILL.md §0): style-guide.md가 기본값(paper `#f5f5f5`, ink `#2d3142`, accent `#bf4520`)이면 먼저 묻는다. 선택지는 (a) URL (b) 설치된 스킬 (c) 로컬 폴더 (d) 토큰 붙여넣기 (e) 기본값 (f) 저장된 프로필. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (c) 로컬 폴더로 Fieldbook `tools/template.html`의 `:root`를 읽어 매핑했다: paper `#fff`→`#fafaf7`(순백이면 따뜻한 흰색으로 바꾸라는 규칙), ink `#1d1d1f`, muted `#4a4a4f`, soft `#8a8a90`(3.28:1 미달)→`#6b6b71`(5.06:1), accent `#d6002a`(5.16:1), link는 기본 `#2e5aa8` 유지. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 글꼴: Pretendard(jsDelivr)는 단일 파일 허용 목록(`fonts.googleapis.com/css2`만)에 없어 fallback(Geist + Noto Sans KR)으로 두었고, 코드 글꼴 `"SF Mono", Menlo, Consolas, monospace`는 시스템 스택이라 그대로 썼다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- onboarding은 덮어쓰기 전에 `~/.diagram-design/profiles/default.md` 백업과 이름 붙인 프로필 저장을 요구한다. 홈 폴더에 쓰는 일이라 하지 않고, 프로젝트 설치본 style-guide.md를 직접 고쳤다(README의 "Manual override"). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- URL onboarding은 요청 전에 사이트 신뢰 여부를 묻도록 되어 있다. URL을 준 것만으로는 동의가 아니다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 같은 원본을 기본 스킨과 Fieldbook 스킨으로 뽑으면 배치는 같고 종이색, 강조색, 회색(`#4f5d75`→`#4a4a4f`), 고정폭 글꼴(Geist Mono→SF Mono)만 바뀌었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Checks and gates

- `verify_geometry.py`는 겹침, 라벨 마스크가 나중에 그린 상자에 가리는지, 연결선 규칙을 본다. 글자와 다른 라벨 마스크의 겹침은 보지 않아 시퀀스 가드 문구 잘림을 놓쳤다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `self_check.py`는 접근성, 단일 파일 안전성, 상자 안 글자 넘침을 본다(`svg 1 aria-labelledby must name title then desc`를 잡음). 트리맵 범례 한글이 아래 가장자리에서 잘린 것은 잡지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 메시지는 줄 번호, 라벨, px를 담는다. 예: `the label 'EMBED.PY' is covered by the box at 528,72 (144x64), drawn later at line 126, by 24x12px - move the label and its mask up 28px`. 이 제안을 따르면 라벨이 화살표에서 36px 떨어져, 원래 자리로 돌리는 게 맞았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `verify-treemap.py`는 칸 넓이가 비율과 상대 오차 8% 안인지, 라벨이 칸 안에 들어가는지를 본다. 첫 배치에서 템플릿 칸이 -9.8%였고(옆 칸에서 4px 옮겨 -2.8%), `label '공통 규칙 19개' overflows its 102x184 cell by 2.8 right`가 나왔다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `check-diagrams.py`는 그린 네 파일을 통과시키고, 망가뜨린 사본은 MCP `check`와 같은 두 문제로 종료 코드 1을 냈다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## MCP server

- `scripts/mcp_server.py`는 stdio MCP 서버다. 그림을 그리지는 않고 이미 쓴 HTML을 다룬다. `initialize`(`protocolVersion` `2025-06-18`)에 `serverInfo` `{"name": "diagram-design", "version": "1.0.0"}`로 답했다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 도구와 annotations: `check`(검사, readOnlyHint true, openWorldHint false), `render`(미리보기 PNG를 base64로 반환, readOnlyHint true, openWorldHint true), `export`(파일로 내보내기, readOnlyHint false, destructiveHint true). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `instructions`는 "call check ... then call check again until it reports 0 problems. Call render to look at the result. Call export only when the user asks"라고 에이전트에게 순서를 준다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `.html`이 아닌 경로는 거절한다: `export(/etc/hosts)` → `isError=True`, `/etc/hosts is not an .html file`. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- `render`는 Playwright가 필요하다. MCP 서버를 쓰고 나니 설치본 `scripts/__pycache__`에 148KB가 생겼다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) 지금은 스킬 안에 MCP 서버를 넣은 구조다. 반대로 서버가 스킬을 보내는 Skills over MCP로 옮기면, 설치본 327개 6.3MB는 SEP-2640 권장 한도(512개, 16MiB) 안이지만 Claude Code 디렉터리 커넥터 스캔 한도(스킬 400KB)는 넘는다(예제 HTML이 75%). [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Mermaid comparison

- 같은 MCP 시퀀스: Mermaid 19줄 617바이트, diagram-design HTML 193줄 15,329바이트(자리표시자 원본 13,918바이트). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[mermaid]] — mermaid 11.4.1 기본 테마 렌더링의 모양과 README의 "Git에 두고 스프린트마다 바뀌는 문서라면 Mermaid가 낫다"는 나눠 쓰기 권고는 Mermaid 노드로 옮겼다(2026-12-01, archify 글이 같은 결론을 더함).

## Observed results

- Fieldbook 구조도: Architecture, 본문 폭 960, 노드 7, 화살표 6, 폴더 영역 2(`SITE/`, `WIKI/`). `tools/`는 상자 대신 화살표 라벨(스크립트 이름)로 그렸다. 검사 0건, 렌더링 후 위쪽 빈 띠 88px와 꽉 찬 부제를 고쳤다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- MCP 시퀀스: 생명선 4, 메시지 12(한도와 같음), LOOP 1. 검사 0건이었지만 가드 문구가 잘려 반복 구간을 8px 내렸다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 설치본 트리맵: 5,945,872바이트 중 예제 HTML 238개 74.8%, 타입 레퍼런스 52개 8.6%, 스크립트 7.1%, 공통 레퍼런스 19개 5.6%, 갤러리·아이콘 2.3%, 템플릿 1.0%, SKILL.md 0.6%(34KB). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (추정) 한 장을 그릴 때 실제로 읽는 건 SKILL.md, 타입 문서 하나, style-guide.md, 템플릿 정도다(스킬의 progressive disclosure 설계 기준). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Limits and gotchas

- 설치본에는 `self_check.py`, `verify_geometry.py`만 있다. 대비·트리맵·CI 검사기는 레포 클론에만 있다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 렌더링해서 보는 단계 없이는 놓치는 결함이 있다(가드 문구, 범례 한글). 이 단계에 Playwright가 필요하다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 트리맵 타입 문서의 범례 자리는 8.5px 라틴 글자 기준이라 12px 한글 범례가 아래에서 잘렸다. 높이를 12px 늘렸다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 브랜드가 생성 시점에 hex로 인라인돼, 브랜드를 바꾸면 다시 생성해야 한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- Claude Desktop 스킬 업로드는 파일 200개를 넘으면 거절해서, 예제를 줄인 ZIP을 따로 빌드해야 한다(README, 실행하지 않음). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Security and privacy

- PRIVACY.md: 생성된 HTML과 내보낸 SVG는 `fonts.googleapis.com`에서 글꼴을 받아 Google이 보는 사람의 IP와 브라우저 정보를 받는다. 그림 내용은 가지 않는다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) 외부 요청을 피하려면 style-guide.md의 `Font source`를 `system`으로 두고 `self_check.py --offline`으로 확인한다(문서, 실행하지 않음). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 스킬 파이썬 스크립트에는 네트워크 요청이나 홈 폴더 쓰기 코드가 없었다(grep). 레포에 `package.json`·Makefile이 없어 설치 스크립트도 없다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 브랜드 프로필과 기본 스킨 백업은 `~/.diagram-design/profiles/`에 저장되고, 프로젝트 마커 `.diagram-design`도 이 경로를 가리킨다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- skills CLI는 "Review skills before use; they run with full agent permissions."라고 경고한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Use cases

- 설계 문서와 아키텍처 리뷰에 브랜드 맞춘 구조도를 넣는다. Fieldbook 구조도로 해 봤고, `check-diagrams.py`는 로컬에서 돌려 봤다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) 레포가 주는 GitHub Action으로 커밋된 그림의 겹침·잘림을 CI에서 막는다. 같은 러너 `check-diagrams.py`는 로컬에서 돌려 봤다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) 온보딩 자료 첫 장: 폴더를 영역으로 묶고 화살표마다 그 일을 하는 스크립트 이름을 적어 코드 읽는 순서를 안내한다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) 레거시 현대화 설명에 IT current-state와 Architecture delta 타입을 쓴다. 그려 보지 않았다. [[legacy-modernization]] [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 에이전트 흐름에 MCP `check`를 붙여 겹침을 스스로 고치게 한다. stdio 연결과 check·render까지 확인했고 실제 에이전트 등록은 하지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]

## Related

- [[skills-cli]] — 같은 skills CLI 설치 경로와 경고. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[mcp]] — 동봉된 stdio 검사 서버. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[design-systems]] — 토큰 표로 브랜드를 입히는 방식. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[mermaid]] — 텍스트로 쓰고 자동 배치하는 대안. Git에서 자주 바뀌는 문서 그림에 낫다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[archify]] — 비교 대상. 에이전트가 좌표 대신 JSON을 쓰고 렌더러가 배치한다. 결과는 뷰어가 든 인터랙티브 HTML(시퀀스 한 장 939,724바이트), 열 때 외부 요청 0건, 노드별 코드 근거를 커밋 기준으로 검증한다. 정적 브랜드 그림은 diagram-design, 눌러 보며 읽는 코드 기반 구조도는 archify로 나눠 쓰자는 결론. [source: 2026-12-01-archify | as-of: 2026-12-01]
- [[legacy-modernization]] — as-is/to-be 설명 그림의 후보. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[code-understanding]] — (아이디어) 코드 읽는 순서를 안내하는 온보딩 첫 장. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[claude-code]] — `--agent claude-code` 설치와 README의 `claude mcp add` 등록 명령. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- [[cautions]] — Google Fonts 요청, 홈 폴더 프로필 주의점 순위.
- [[open-design]] — 토큰을 결과물에 굽는 방식이 닮았다: diagram-design은 HTML에 hex를 인라인해 브랜드를 바꾸면 다시 생성해야 했고, Open Design도 `:root` 블록을 결과물에 그대로 붙여 넣게 하니 이미 만든 결과물은 디자인 시스템을 바꿔도 그대로일 것이다(원문 추정, 문서·코드로만). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[skills-over-mcp]] — 서버가 스킬을 보내는 반대 방향과 크기 한도(아이디어).
