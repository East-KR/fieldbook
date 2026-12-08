---
name: code-understanding
description: 낯선 코드베이스를 이해·문서화하거나 구조도·다이어그램을 만들 때 IDE·검색·텍스트 다이어그램을 기본으로 두고 어떤 지도·그림 도구를 얹을지 고를 때 읽는다. 같은 7파일 레거시 샘플에서 Understand-Anything과 Floorplan을 견준 결과와 같은 시퀀스를 Mermaid와 diagram-design으로 그린 비교가 근거다.
metadata:
  type: guide
  last_verified: 2026-12-08
  sources: [2026-12-01-understand-anything, 2026-12-01-floorplan, 2026-12-01-archify, 2026-12-01-diagram-design, 2026-12-01-rea, 2026-12-01-thinkrail, 2026-12-01-legacy-modernization-agents, 2026-12-04-claude-plugins-official, 2026-12-04-superpowers, 2026-12-04-mattpocock-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-01-chrome-devtools-mcp, 2026-12-01-qmd, 2026-12-01-agentmemory, 2026-12-01-craft-anything, 2026-12-01-modern-web-guidance-src, 2026-12-01-open-design, 2026-12-04-taste-skill, 2026-12-02-orca-herdr, 2026-12-01-ecc, 2026-12-04-storybook, 2026-12-08-graphify]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 기본은 IDE·언어 서버 탐색, 텍스트 검색·git 기록, 호스트 에이전트에게 묻기다. Fieldbook에서 써 본 이해 도구 둘은 레거시 정적 화면에서 결정적 스캐너가 파일 사이 연결을 0개 찾아 관계를 에이전트가 채웠으니, 기본값을 대신하지 않고 그 위에 지도·투어를 얹는 도구다(1회). [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 큰 그림과 이관 범위 초안은 [[floorplan]]이 싸고(읽은 지침 58,551 대 184,472바이트, 의존성 0), 함수 단위 투어·줄 범위 해설은 [[understand-anything]]이다(같은 샘플, 1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 그림은 용도로 나눈다: 자주 고치는 문서 그림은 [[mermaid]](같은 시퀀스 617 대 15,329바이트), 브랜드를 입힌 정적 그림은 [[diagram-design]], 코드 근거를 커밋 기준으로 검증한 눌러 보는 구조도는 [[archify]](31곳 `verified`). 세 도구 모두 검사 통과 뒤 눈으로 고친 것이 있었다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- 소스를 잃은 웹 번들만 남았을 때는 [[rea]]가 라우트를 복원했다(메뉴에 없는 경로 포함 7개, 1회). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 가장 큰 주의점: 설치형 도구가 큰 디스크·전역 등록·확인 없는 실행을 가져온다(Understand-Anything 클론 621MB + 폴더 밖 pnpm 535MB와 `npx --yes` 뷰어, rea `setup`의 사용자 범위 등록과 번들당 45MB 이상 캐시). [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01]
- 가장 큰 빈칸: 7파일 jQuery·JSP 샘플 하나뿐이라 큰 저장소·모던 TypeScript 앱·백엔드 코드에서의 결과가 없고, 주류 도구(언어 서버, 문서 생성기)는 재지 않았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- IDE와 언어 서버(정의로 이동, 참조 찾기, 호출 계층, 타입 정보; VS Code·JetBrains 등) — 결정적이고 큰 저장소에서도 빠르다. 에이전트에도 언어 서버를 붙일 수 있다(방법은 호스트 공식 문서). (Fieldbook 미검증, 플러그인 주의는 아래) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 텍스트 검색과 git 기록(ripgrep·`git grep`, `git log -p`, `git blame`) — 에이전트도 이것으로 탐색한다. 호스트의 탐색용 서브에이전트에 맡기면 메인 컨텍스트를 아낀다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 호스트 에이전트에게 저장소를 훑어 README·ARCHITECTURE.md·온보딩 문서 초안을 쓰게 하고 사람이 고친다 — 요약은 프로젝트 지침 파일에 남겨 다음 세션에 넘긴다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 문서 생성기와 의존성 그래프(TypeDoc·JSDoc, Sphinx, Storybook 컴포넌트 문서, dependency-cruiser·madge 같은 import 그래프) — 코드에서 결정적으로 뽑는다. Storybook 컴포넌트 문서는 Fieldbook 실측([[storybook]] 11 `docs list`/`docs show` 매니페스트, 1회): JSDoc·props·스토리 코드를 에이전트에게 주고 JSDoc 한국어 설명이 그대로 실렸으며, JSX 프로젝트는 props 타입이 `any`였다. TypeDoc·Sphinx·import 그래프 도구는 Fieldbook 미검증. [source: 2026-12-04-storybook | as-of: 2026-12-04] [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 텍스트 다이어그램 [[mermaid]](PlantUML, C4 모델 도구도) — Git에 두고 diff로 리뷰하며 GitHub 등이 바로 렌더링한다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 작은 앱·레거시 화면의 큰 그림과 "코드가 지금 실제로 하는 일"(이관 범위 초안)이 필요할 때 → [[floorplan]]: 저장 코드 없는 폼, 40% 고정 업로드 막대, 쓰지 않는 헬퍼가 지도에 올라왔다(도구가 아니라 규칙이 에이전트에게 쓰게 한 것이라 표본 확인 필요). 7파일 약 2분 34초, 의존성 0·스킬 폴더 2.9MB, install_risk low, 근거 one-run(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 함수 단위로 익힐 그래프·가이드 투어·줄 범위 해설을 `.ua/`로 커밋해 팀이 LLM 없이 볼 때 → [[understand-anything]]: 레이어 3·투어 6단계·해설 29구간, 투어가 정적 HTML과 JSP 중복을 짚었다. 지침 184,472바이트(소스의 10배), 약 4분 46초, install_risk medium, 근거 one-run(1회). 작은 저장소에는 과하다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 코드 근거(파일·줄)를 단 구조도·요청 흐름을 눌러 보며 읽게 할 때 → [[archify]]: 근거 31곳이 커밋 기준 `verified`, 한 장 약 10초에 실제 Chrome 검사까지 네 관문을 통과했다. 결과 HTML 0.94MB(열 때 외부 요청 0), 자동 배치의 교차 9개는 손으로 고쳤다. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-archify | as-of: 2026-12-01]
- 설계 문서·발표·온보딩용으로 브랜드를 입힌 정적 그림 → [[diagram-design]]: 세 장 모두 첫 초안부터 두 검사기 0건, 토큰 표 하나로 브랜드가 바뀌었다. 검사 0건인 그림의 글자 잘림은 PNG로 렌더링해 볼 때만 나왔다(Playwright 필요). install_risk medium, 근거 one-run(1회). [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 자주 고치는 문서 그림 → [[mermaid]]: 같은 시퀀스(생명선 4, 메시지 12, loop 1)가 19줄 617바이트로 diagram-design HTML의 약 4%였고 기본 테마로 다 담았다. 강조·범례는 직접 지정해야 한다. Mermaid 자체를 평가한 글은 없어 근거가 얕다(1회 렌더링, install_risk low). [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- 소스를 잃은 as-is 웹 번들에서 라우트·API를 뽑을 때만 → [[rea]]: 라우트 7개를 복원했지만 vendor를 나누지 않은 단일 번들에서는 API 주소가 0건이었다. 320KB 번들에 32~44초·Evidence 45MB, MCP 도구 정의 82,922토큰, install_risk medium, 근거 one-run(1회). 소스가 있으면 위 도구 쪽이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 함수를 바꾸기 전에 부르는 곳·영향 범위를 `파일:줄`로 받거나, 큰 저장소의 코드 구조를 LLM 없이 몇 초 만에 훑을 때 → [[graphify]]: Fieldbook 562파일 10.55초·토큰 0, `callers`가 `rg` 교차 확인으로 그래프가 놓친 호출 줄까지 알렸다. 문서·PDF를 넣으면 LLM이 읽는다(문서 5개 Haiku 203초·입력 164,495토큰). 파일 수십 개 규모의 문장 질문에서는 grep과 정확도가 같고 입력 토큰은 29~43% 많았다. HTTP·문자열 SQL·프로세스 호출은 그래프에 없다. install_risk medium, 근거 one-run(1회). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 문서로만 본 것: [[thinkrail]] `importing-a-codebase`는 `AGENTS.md`·README·매니페스트·코드 순으로 첫 스펙 그래프를 만든다(실행 안 함, install_risk high, 한국어 스펙 검색 어간 처리 없음). COBOL이면 [[legacy-modernization-agents]]가 파서로 `file:line` 근거가 달린 의존성 간선을 만드는 반대 예다(코드로만 확인). [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[superpowers]], [[mattpocock-skills]], [[addyosmani-agent-skills]] — 개발 절차 스킬(dev-workflow)이다. 지도·그림 같은 이해 산출물을 만들지 않는다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[gstack]], [[chrome-devtools-mcp]] — 브라우저 QA·런타임 디버깅(fe-qa)이다. 실행 중 원인을 찾는 도구이지 코드 구조를 보는 도구가 아니다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- [[qmd]], [[agentmemory]] — 이미 글로 남긴 문서 검색과 세션 기억(context-cost)이다. 코드 사이 관계를 뽑지 않는다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[craft-anything]], [[modern-web-guidance]] — 레거시 화면 캡처·네이티브 대체 후보 스캔(legacy-modernization)이다. 이관 작업은 `guides/legacy-modernization.md`. [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- [[open-design]], [[taste-skill]] — UI 시안·페이지를 만드는 도구(ui-design)다. 코드 다이어그램이 아니다. [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[orca]], [[ecc]] — 에이전트 운영 앱과 하네스 묶음이다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Avoid or be careful

- Understand-Anything: `/understand-dashboard` 빠른 경로가 `npx --yes`로 GitHub 최신 릴리스를 확인 없이 실행하고([[cautions-medium]] 92번), README 원라인 설치는 `curl | bash`로 홈에 클론해 여러 에이전트 스킬 폴더에 링크하며(115번), `--auto-update` 훅은 커밋마다 확인 없이 갱신을 지시한다(48번). 클론에서 뷰어를 빌드하고, `--auto-update`는 켜지 않고, `/understand src/frontend`처럼 범위를 좁힌다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 레거시 정적 화면(`<script src>`, 전역 객체, JSP)에서는 두 도구의 관계 간선이 모두 에이전트 판단이었다. 이관 판단에 쓰기 전에 표본을 검토하고, Floorplan Health의 "No problems found"는 볼 것이 없었다는 뜻일 수 있다, [[cautions-low]] 241번. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 지도가 낡는다: Understand-Anything 증분 판단은 `Util.x = function` 추가를 SKIP했고, Floorplan refresh는 JSP만 고친 변경을 "0 edited"로 봤다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Floorplan 지도 서버는 시작할 때 `claude`·`codex` `--version`을 돌리고 Ask는 그 CLI가 사용자 계정으로 코드를 읽는다, [[cautions-low]] 247번(`FLOORPLAN_NO_PROMPTS=1`, `open.mjs --no-open`). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- archify는 설치하면 explainer 기본값 `proactive`로 복잡한 답에 묻지 않고 HTML 페이지를 만든다, [[cautions-medium]] 53번. archify·diagram-design의 README 설치 경로인 skills CLI는 기본으로 사용 기록을 보낸다, 102번(`DISABLE_TELEMETRY=1`, 프로젝트 범위 설치). [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- rea `npx rea-agents setup`은 사용자 전체 설정(`~/.claude.json` 등)에 등록하고([[cautions-medium]] 110번), 분석 결과를 7일간 홈 캐시에 남기며 `--fetch-source-maps`면 원본 소스까지 든다(84번). `claude mcp add --scope local`, `--no-retain`을 쓴다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- graphify: 스킬은 graphify가 없으면 `uv tool install`로 전역 설치를 하고 uv가 없으면 `pip install --break-system-packages`를 시도한다([[cautions-medium-2]] 249번). API 키 없이 `claude`가 PATH에 있으면 공동체 이름 짓기가 묻지 않고 `claude -p`(기본 Opus)로 넘어간다(250번). 가상 환경에 깔고 `GRAPHIFY_BACKEND=none`으로 코드 그래프부터 만든다. 그래프에 경로가 없다고 연결이 없는 것은 아니다(HTTP·문자열 SQL·`subprocess`). [source: 2026-12-08-graphify | as-of: 2026-12-08]
- 검사 통과를 보기 좋음으로 믿지 않는다. archify는 네 관문을 통과한 시퀀스의 구간 이름 걸침을, diagram-design은 검사 0건 그림의 글자 잘림을 눈으로 찾았다. [source: 2026-12-01-archify | as-of: 2026-12-01] [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 에이전트에 언어 서버를 붙이는 claude-plugins-official `typescript-lsp`는 README의 전역 설치가 TypeScript 7을 깔아 서버가 뜨지 않았고 플러그인은 조용히 진단을 주지 않았다, [[cautions-low-2]] 360번(`typescript@6`). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]

## Compared on the same bench

- 같은 7파일 jQuery·JSP 레거시 샘플: [[understand-anything]] 대 [[floorplan]]은 스크립트가 찾은 파일 사이 연결 0 대 0, 읽은 지침 184,472 대 58,551바이트, 에이전트가 쓴 결과 35,192 대 10,229바이트, 설치 512 패키지·621MB 대 의존성 0이었다. 시간(약 4분 46초 대 약 2분 34초)은 다른 세션 측정이라 참고용이다(각 1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 같은 샘플의 결과물: UA는 노드 10·엣지 15·레이어 3·투어 6·코드 해설 29구간, Floorplan은 파트 6·파일 7·연결 12·흐름 2·투어 6이었다. 함수 노드와 줄 범위 해설은 Floorplan에 없다. 두 도구 모두 정적 HTML과 JSP의 중복을 짚었다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 같은 시퀀스 한 장: [[mermaid]] 19줄 617바이트 대 [[diagram-design]] HTML 193줄 15,329바이트. [[archify]]는 다른 그림(939,724바이트)이라 나란히 재지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]

## Not covered

- IDE·언어 서버, 문서 생성기(TypeDoc 등), import 의존성 그래프 도구를 재 본 기록이 없다(컴포넌트 문서는 Storybook 매니페스트만 1회).
- 큰 저장소·모노레포에서 지도 도구의 토큰 비용과 정확도가 어떻게 바뀌는지 모른다. 샘플은 7파일 하나다.
- 모던 TypeScript·React 앱과 백엔드 언어(Java, Python 등)에서의 결과가 없다. 샘플이 jQuery·JSP 레거시다.
- 호스팅형 코드 문서·위키 서비스, 호스트 에이전트의 탐색 서브에이전트만 쓴 경우와의 비교가 없다.

위 빈칸은 일반 지식·웹 검색으로 보완한다.
