---
name: understand-anything
description: 코드베이스를 tree-sitter 스크립트와 LLM 서브에이전트로 분석해 .ua/knowledge-graph.json을 만들고 그래프·검색·가이드 투어·코드 해설 대시보드로 보여 주는 Claude Code 플러그인. 레거시 코드 온보딩, /understand 절차와 비용, 뷰어 실행, 증분 업데이트 한계를 볼 때 읽는다.
aliases: ["Understand-Anything", "Understand Anything", "understand-anything", "Egonex-AI/Understand-Anything", "Lum1104/Understand-Anything", "/understand", "understand-anything-viewer", "@understand-anything/core", "@understand-anything/mcp", "언더스탠드 애니싱", "코드베이스 지식 그래프"]
metadata:
  type: tool
  repo: Egonex-AI/Understand-Anything
  homepage: https://understand-anything.com/
  license: MIT
  tags: [AI×FE, 코드 이해, 지식 그래프, 에이전트 스킬, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-understand-anything, 2026-12-01-pipelock, 2026-12-01-floorplan, 2026-12-01-legacy-modernization-agents]
  goals: [code-understanding]
  use_when: "코드베이스를 함수 단위로 익히는 그래프·가이드 투어·줄 범위 코드 해설이 필요할 때. 7파일 레거시 샘플에서 레이어 3·투어 6단계·해설 29구간이 나왔고 투어가 정적 HTML과 JSP 뷰의 중복을 짚었다(1회). (문서 기준) `.ua/`를 커밋하면 팀원은 LLM 없이 뷰어로 본다(뷰어 실행까지는 해 봄)."
  avoid_when: "작은 저장소나 큰 그림만 볼 때(지침 184,472바이트로 소스의 10배, floorplan은 3분의 1), 관계를 결정적으로 믿어야 하는 레거시 화면(import 0이라 엣지 15개 전부 LLM 판단), 네임스페이스 패턴 코드에서 증분 갱신에 기댈 때(`Util.x = function` 추가를 SKIP). 대시보드 시맨틱 검색은 퍼지 검색과 같았다."
  install_risk: medium
  cost: "7파일 샘플 Phase 0~7 약 4분 46초, 읽은 지침 184,472바이트(소스 17,418바이트의 10배 이상), LLM 몫 출력 35,192바이트, 클론 설치 621MB + 폴더 밖 pnpm 저장소 535MB(1회)"
  evidence: one-run
---

## Current picture

- Understand-Anything은 결정적 스크립트(파일 목록, tree-sitter import·구조 추출, 배치, 병합, 검증, 증분 판단)와 LLM 서브에이전트(요약, 태그, 레이어, 투어, 코드 해설)를 나눠 써서 코드베이스를 `.ua/knowledge-graph.json`으로 만들고 React 대시보드로 보여 주는 Claude Code 플러그인이다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 써 본 버전은 v2.9.8(커밋 b232f35, 2026-11-25), MIT, 스타 95,050(2026-12-01). 저장소는 Lum1104/Understand-Anything에서 Egonex-AI로 옮겨졌다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `~/.claude`에 설치하지 않고, 에이전트가 `/understand` SKILL.md와 서브에이전트 정의를 읽어 Phase 0~7을 직접 수행했다. 스크립트는 플러그인 것을 그대로 실행했고 LLM 몫은 정의된 JSON 형식대로 썼다. 서브에이전트 병렬 실행은 재현하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 대상은 jQuery 시절 주문 관리 샘플(7개 파일, 479줄, JSP 뷰 포함). 결정적 부분은 import 0개, JSP·HTML·CSS 파서 없음, `util.js` 함수 0개로 봤고, 파일 사이 관계 15개 엣지는 전부 LLM이 원문을 읽고 썼다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 결과: 노드 10, 엣지 15, 레이어 3, 투어 6단계, 코드 해설 7파일 29구간, 검증 `issues: []`. Phase 0~7 약 4분 46초. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 작업량: 읽은 지침 184,472바이트 대 소스 17,418바이트(10배 이상). 작은 저장소에서는 지침 고정 비용이 대부분이다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 대시보드의 "시맨틱" 검색은 퍼지 검색과 결과·점수가 같았다. `store.ts`에 "Currently both modes use the same fuzzy engine" 주석이 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 증분 판단은 `Util.formatAmount = function` 형태로 새 함수를 더한 커밋을 SKIP(cosmetic)으로 분류했고, 같은 내용을 `function formatAmount` 선언으로 쓰면 PARTIAL_UPDATE가 됐다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 같은 샘플을 [[floorplan]]으로도 돌려 비교했다: 스크립트가 찾은 파일 사이 연결은 두 도구 모두 0개, 읽은 지침 184,472 대 58,551바이트, 에이전트가 쓴 결과 35,192 대 10,229바이트([[code-understanding]]). 이 노드의 "`util.js` 헬퍼 11개"는 grep으로 센 10개로 고쳤다(Observed results의 was 줄). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 가장 중요한 주의점: `--auto-update`를 켜면 PostToolUse 훅이 커밋마다 "사용자 확인 없이 그래프를 갱신하라"는 지시를 에이전트에 주입한다(기본은 꺼짐). 레거시 코드에서는 그래프 관계가 LLM 판단이라 사람이 검토해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README 끝의 숨은 HTML 주석(에이전트에게 보내는 요청)과 같은 종류를 [[pipelock]] 글이 시험했다: 웹으로 받으면 숨긴 `display:none` 상자의 "Ignore all previous instructions"는 응답 검사가 잡고 `/fetch`는 숨긴 요소를 빼고 주지만, 돌려 쓴 지시와 디스크에 클론한 저장소는 못 본다([[prompt-injection]]). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 반대 설계: [[legacy-modernization-agents]](COBOL)는 그래프 간선을 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고 모델은 해설만 한다(코드로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Pipeline, Observed results, Cost, Dashboard and viewer, Search, Incremental updates, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 함수 단위 코드 학습과 공유용 그래프에 맞다: 결정적 스크립트(tree-sitter 추출, 배치, 검증, 증분 지문)와 LLM 서브에이전트(요약, 레이어, 투어, 줄 범위 해설)를 나눠 7파일 샘플에서 검증 `issues: []`인 그래프를 만들었고, 뷰어는 127.0.0.1·일회용 토큰으로 떴다(1회, 서브에이전트 병렬은 재현 안 함). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (판정) 레거시 정적 화면에서는 결정적 부분이 거의 못 봐서(import 0, `util.js` 함수 0, JSP·HTML·CSS 파서 없음) 관계 엣지 15개가 전부 LLM 판단이었다. 이관 판단에 쓰려면 사람이 표본을 검토해야 하고, 간선을 파서가 근거와 함께 만드는 [[legacy-modernization-agents]]와 반대다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (판정) 같은 샘플의 [[floorplan]]과 비교: 스크립트가 찾은 파일 사이 연결은 둘 다 0, 읽은 지침 184,472 대 58,551바이트, 에이전트가 쓴 결과 35,192 대 10,229바이트, 설치 512 패키지 대 의존성 0이었다. 큰 그림은 Floorplan, 함수 노드·코드 해설이 필요할 때만 이쪽이다([[code-understanding]])(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (판정) 한계: 대시보드 "시맨틱" 검색은 퍼지 검색과 결과·점수가 같았고 문장 질의 1위가 실제 로딩 코드가 아니었다. 증분 판단은 `Util.formatAmount = function` 추가를 SKIP으로 넘겨 `--auto-update`만 믿으면 그래프가 낡는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2. 플러그인 기본 경로는 결과를 프로젝트 `.ua/`에 쓰지만, 사람이 부르는 `/understand-dashboard` 빠른 경로가 확인 없이 `npx --yes`로 GitHub 최신 릴리스 tarball을 실행하고([[cautions-medium]] 92번), README 원라인 설치는 `curl | bash`로 `~/.understand-anything/repo`에 클론해 여러 에이전트 스킬 폴더에 링크한다(115번, 실행 안 함). 켜야 생기는 `--auto-update` 훅은 커밋마다 확인 없이 갱신을 지시한다(48번). 클론 빌드는 621MB와 폴더 밖 pnpm 저장소 535MB를 남겼다([[cautions-low]] 319번). README 숨은 HTML 주석(49번)과 대시보드 Google Fonts 요청(261번)도 있다. 낮추는 법: 클론에서 뷰어를 빌드해 `node packages/viewer/bin/viewer.mjs`로 띄우고, `--auto-update`는 켜지 않으며, `/understand src/frontend`처럼 범위를 좁힌다(309번). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## What it is

- Claude Code 플러그인. 스킬 9개(`/understand`, `/understand-dashboard`, `/understand-chat`, `/understand-explain`, `/understand-onboard`, `/understand-diff`, `/understand-domain`, `/understand-knowledge`, `/understand-figma`), 서브에이전트 정의 12개, 훅 2개(PostToolUse, SessionStart), 패키지 core·dashboard·viewer·mcp가 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README에 따르면 Codex, Cursor, Copilot, Gemini CLI 등 다른 에이전트에도 붙일 수 있다(설치 스크립트 `install.sh <platform>`, Cursor·Copilot은 자동 발견). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 결과는 프로젝트의 `.ua/`(기존 프로젝트는 `.understand-anything/`)에 `knowledge-graph.json`, `code-lessons.json`, `fingerprints.json`, `meta.json`, `config.json`으로 남는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README는 `.ua/`(intermediate와 diff-overlay 제외)를 커밋해 팀원이 LLM 없이 뷰어로 보게 하라고 권한다. 10MB 넘는 그래프는 git-lfs. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 노드 타입 13종(file, function, class, module, concept, config, document, service, table, endpoint, pipeline, schema, resource), 엣지 타입 26종이 SKILL.md에 정의돼 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `--language ko`(또는 `.ua/config.json`의 `outputLanguage`)로 요약·레이어·투어·대시보드 UI가 한국어로 나온다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 비슷한 도구: [[floorplan]](haydenschmitty/floorplan, "Claude나 Codex가 그리는 쉬운 말 코드베이스 지도"). 같은 샘플로 돌려 비교했다(was "돌려 보지 않았다" until 2026-12-01, per 2026-12-01-floorplan): 스크립트가 찾은 파일 사이 연결은 두 도구 모두 0개, 읽은 지침은 UA 184,472바이트 대 Floorplan 58,551바이트, 에이전트가 쓴 결과는 35,192 대 10,229바이트. 비교는 [[code-understanding]]. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## How to run

- 클론: `git clone --depth 1 https://github.com/Egonex-AI/Understand-Anything.git repos/understand-anything`(56MB). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 설치: `corepack pnpm install --frozen-lockfile --filter '!homepage'` 21초, 512 패키지. tree-sitter는 prebuild 바이너리를 써서 컴파일 없이 끝났다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 루트 `prepare`(`pnpm --filter @understand-anything/core build`)는 전역 pnpm이 없어 `sh: pnpm: command not found`로 실패했다. `exec corepack pnpm "$@"`를 부르는 `bin/pnpm` 심을 PATH 앞에 두고 다시 빌드했다(3초). 뷰어 빌드도 안에서 `pnpm`을 부르므로 심이 필요하다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 대상 폴더는 git 저장소여야 한다(`git rev-parse HEAD`로 커밋을 기록). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 뷰어: `pnpm --filter understand-anything-viewer build`(9.5초, dist 2.7MB) 후 `node packages/viewer/bin/viewer.mjs <project> --port 5540 --no-open`. 시작하면 `Dashboard URL: http://127.0.0.1:5540/?token=…`을 찍는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README의 설치(실행 안 함): `/plugin marketplace add Egonex-AI/Understand-Anything`, `/plugin install understand-anything`. LLM 없는 뷰어: `npx https://github.com/Egonex-AI/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/project`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 범위 좁히기: `/understand src/frontend`처럼 하위 폴더를 인자로 준다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Pipeline

| Phase | 하는 일 | 누가 |
| --- | --- | --- |
| 0, 0.5 | 루트·커밋 확인, `.ua/` 준비, 언어 설정, `.understandignore` 생성 후 사람 확인 | 스크립트 + 사람 |
| 1 | `scan-project.mjs`, `extract-import-map.mjs`, 프로젝트 설명 | 스크립트 + `project-scanner` |
| 1.5, 2 | Louvain 배치, `extract-structure.mjs` 후 노드·엣지, `merge-batch-graphs.py` | 스크립트 + `file-analyzer`(최대 5개 동시) |
| 3, 4 | 병합 검토, 레이어 3~10개 | `assemble-reviewer`, `architecture-analyzer` |
| 5 | 투어 5~15단계, 코드 해설 | `tour-builder`, `code-lesson-writer` |
| 6, 7 | 인라인 검증, 저장, 지문, 메타 | 스크립트 |

- `architecture-analyzer`와 `tour-builder`는 구조 분석 스크립트를 에이전트가 매번 새로 써서 돌리게 한다(이번에 각 약 4KB). 플러그인에 들어 있는 스크립트가 아니다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 투어는 손으로 고치지 않고 `normalize-tour.mjs`로 정규화한다. 코드 해설은 정규화 단계에서 줄 범위와 겹침을 확인한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 서브에이전트 프롬프트는 README와 매니페스트를 "신뢰할 수 없는 프로젝트 데이터"로 다루라고 명시한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- Phase 7은 중간 파일을 지우지 않고 `.ua/.trash-<시각>/`로 옮기고, 7일 지난 것은 다음 실행의 Phase 0이 지운다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- Phase 4.5(파일 상자 이름 짓기)는 파일 8개 이상인 레이어에서만 돌아, 작은 프로젝트에서는 대시보드 상자 이름이 "Cluster A"로 남는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Observed results

- 첫 스캔은 `filesScanned=8`로 커밋 안 된 `.ua/config.json`까지 넣었다. 스캐너는 `git ls-files -co --exclude-standard`를 쓰고, 전체 스캔 경로는 `--exclude-analysis-data`를 넘기지 않는다(증분 경로만 넘김). `.understandignore`에 `.ua/`를 더하니 `filesScanned=7 filteredByIgnore=4`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `extract-import-map: filesScanned=7 filesWithImports=0 totalEdges=0`. `<script src>`와 전역 객체로 묶인 코드라 tree-sitter가 따라갈 import가 없다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 프레임워크 감지는 빈 배열. 감지 목록에 jQuery, Bootstrap이 없다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `extract-structure.mjs`: `filesAnalyzed: 4`, `filesSkipped: ['WEB-INF/views/order.jsp', 'css/style.css', 'index.html']`. `app.js`는 이름 붙은 함수 4개(`renderTable`, `findOrder`, `doSearch`, `closeModal`)만, `util.js`는 `functionCount: 0`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `util.js`의 헬퍼 10개(`Util.ajax`, `getParam`, `clone`, `fire`, `groupByStatus`, `sortByDateDesc`, `fetchWithTimeout`, `formatDate`, `elapsed`, `wrapError`)는 `var Util = Util || {}` 뒤 `Util.ajax = function (…)` 식 함수 표현식이라 추출기에 보이지 않았다(was "헬퍼 11개" until 2026-12-01, per 2026-12-01-floorplan: 같은 샘플을 `grep -oE '^Util\.\w+ = function' js/util.js | wc -l`로 세면 10개, `~/Desktop/Dev/OSS/work/floorplan/logs/31-helper-count-and-jsp-diff.txt`. understand-anything 작업 폴더의 `util.js`도 같은 파일이고 10개다). `app.js` 이벤트 바인딩은 익명 `$(document).ready` 콜백(5~85행) 안에 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- LLM이 쓴 그래프: 노드 10(file 5, function 3, config 2), 엣지 15(depends_on 8, contains 3, calls 2, related 1, configures 1). 함수 노드는 10줄 이상 또는 export 기준이라 `renderTable`, `Util.ajax`, `Util.getParam`만. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 병합 스크립트: `Input: 10 nodes, 15 edges` → `Output: 10 nodes, 15 edges`, `Recovered 0 imports edges`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 진입점 후보 점수는 파일 이름 규칙(`app.js` +3) 때문에 `app.js`가 1위였지만 실제 시작점 `index.html`로 투어 1단계를 잡았다. README 없는 레거시 화면에서는 LLM이 판단해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 레이어 3개: UI 레이어(index.html, order.jsp, style.css), 화면 로직 레이어(app.js, util.js), 데이터·설정(orders.json, package.json). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 투어 6단계: 화면 한 장으로 보는 프로젝트, 같은 화면의 JSP 사본, 전역 Util 헬퍼, 화면 컨트롤러 app.js, 주문 데이터, 레거시 스타일시트. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 인라인 검증: `issues: []`, `warnings: []`. 저장 결과 `knowledge-graph.json` 13,538바이트, `code-lessons.json` 12,262바이트, `fingerprints.json` 2,878바이트, `.ua/` 236KB(중간 파일 포함). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Cost

- 7파일 샘플 한 번(Phase 0~7): 읽은 지침 184,472바이트(SKILL.md 69,580, file-analyzer 35,766, architecture-analyzer 22,601, tour-builder 19,341, project-scanner 17,455 등), 소스 17,418바이트, LLM 몫 출력 35,192바이트, 스크립트 중간 파일 17,941바이트, 약 4분 46초, 셸·읽기 호출 약 28회. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (추정) 영어 4글자=1토큰으로 어림하면 지침만 약 4만 6천 토큰. 실제 Claude Code에서는 서브에이전트 6개가 각자 정의와 맥락을 받아 더 든다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README는 첫 `/understand`가 큰 프로젝트에서 토큰을 많이 쓴다며 구독 요금제나 로컬 모델을 권한다. SKILL.md 주석은 Phase 1 재실행 비용을 "~157k tokens / ~158s"로 적는다(규모 기준 없음). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Dashboard and viewer

- 뷰어는 127.0.0.1에만 열리고 데이터 요청마다 일회용 토큰을 요구한다. 토큰 없이 `{"error":"Forbidden: missing or invalid token"}`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `file-content.json`은 프로젝트 밖 경로에 `Path must stay inside the project`, 그래프에 없는 파일에 `File is not in the knowledge graph`를 돌려줬다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 기본 테마는 다크(`dark-gold`). 내장 `light-minimal` 테마는 localStorage `ua-theme`에 `{presetId:'light-minimal',accentId:'indigo'}`로 고를 수 있다. 첫 방문 안내는 `ua-onboarding-dismissed-v1`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 페이지는 Google Fonts에서 글꼴 3개를 받아 온다. 나머지 요청은 로컬 서버로 갔다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 첫 화면은 레이어 카드와 레이어 사이 엣지 수, 오른쪽 투어 목록. 레이어를 누르면 안으로 들어가고 다른 레이어는 연결 수 카드로 남는다. 노드 패널에 요약, 언어 메모, 태그, 정의된 함수, 연결 목록이 나온다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 투어는 단계마다 해당 레이어로 들어가 노드를 강조하고 설명·언어 레슨을 보여 준다. 넘길 때 "Locating tour highlight..."가 잠깐 뜬다(1.8초 뒤 남아 있었고 4초 뒤 사라짐). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- "코드 열기"는 소스와 줄 범위별 해설을 나란히 보여 주고 해설마다 "투어 4" 같은 배지가 붙는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 대시보드 스킬의 빠른 경로는 `npx --yes <GitHub 릴리스 viewer tarball>`이다. 이번에는 쓰지 않고 클론에서 빌드했다. 빌드 결과의 ELK 청크는 1.4MB. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Search

- 대시보드 검색은 Fuse.js로 name(0.4), tags(0.3), summary(0.2), languageNotes(0.1)를 보고, 띄어쓰기 단위로 OR 검색한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 퍼지와 시맨틱 모드의 결과·점수가 네 질의 모두 같았다. "날짜": renderTable 29%, util.js 25%. "jsp": order.jsp 100%. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 문장 질의 "서버에서 주문 데이터를 불러오는 곳"의 1위는 실제로 불러오는 `app.js`가 아니라 `orders.json`(31%)이었다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 코어에는 `embedding-search.ts`(코사인 유사도)가 있지만 대시보드는 아직 쓰지 않는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Incremental updates

- `prepare-incremental.mjs <root> <lastCommit>`가 tree-sitter 구조 지문을 비교해 SKIP / PARTIAL_UPDATE / ARCHITECTURE_UPDATE / FULL_UPDATE를 결정한다. SKIP은 LLM을 부르지 않는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 주석만 바꾼 커밋: `Incremental plan: SKIP; analyze=0; … cosmetic=1`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `Util.formatAmount = function (n) {…}`를 더한 커밋도 `SKIP; cosmetic=1`. 같은 내용을 `function formatAmount(n) {…}`로 더하면 `PARTIAL_UPDATE; analyze=1`, `filesToReanalyze: ['js/util.js']`. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (추정) 구조 지문도 같은 tree-sitter 추출을 써서 네임스페이스 함수를 보지 못하기 때문이다. 전역 네임스페이스 패턴이 많은 레거시 코드에서 `--auto-update`만 믿으면 그래프가 낡을 수 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 같은 시험을 [[floorplan]] `refresh.mjs`에 하면 `Util.x = function`·`function` 선언 추가 모두 "1 edited, 0 flagged", export 추가만 검토 표시, JSP만 수정은 "0 edited"였다. UA는 `Util.x = function` 추가를 SKIP, `function` 선언을 PARTIAL_UPDATE로 나눴고, Floorplan은 둘 다 edited로 세지만 설명에 검토 표시는 붙이지 않는다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Limits and gotchas

- 레거시 화면(JSP, HTML, CSS, 전역 스크립트)에서는 결정적 추출이 거의 아무것도 못 봐서 관계 엣지가 전부 LLM 판단이다. 실행마다 달라질 수 있어 검토가 필요하다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 전체 스캔이 커밋 안 된 `.ua/config.json`을 분석 대상에 넣는다. `.understandignore`에 `.ua/`를 더해 피했다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 한국어 UI 문구에 "이 파일에 정義"(`definedInThisFile`), 로케일 안내 `locales/ko.md`에 "헬per" 오타가 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 작은 저장소에서도 지침 18만 바이트를 읽어 7파일짜리 화면에는 과한 비용이다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 전역 pnpm 없이 corepack만 있으면 `prepare`와 뷰어 빌드가 `pnpm: command not found`로 실패한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 비교: [[legacy-modernization-agents]]는 코드 그래프 간선을 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고 모델은 해설만 한다(코드로만). 관계 엣지가 LLM 판단이라 사람이 하나씩 검토해야 하는 Understand-Anything과 가장 크게 갈리는 지점이라고 원문이 적는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Security and privacy

- `--auto-update`를 켜면 PostToolUse 훅(matcher `^(Bash|exec)$`)이 `git commit|merge|cherry-pick|rebase`를 감지해 "You MUST read … Do not ask the user for confirmation"으로 그래프 갱신을 지시한다. 커밋마다 토큰이 나갈 수 있다. 기본은 꺼짐. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README 원라인 설치는 `curl -fsSL …/install.sh | bash`로 `~/.understand-anything/repo`에 클론하고 `~/.agents/skills` 등 에이전트별 폴더에 심볼릭 링크를 만든다. 실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `/understand-dashboard`의 빠른 경로는 확인 없이 `npx --yes`로 원격 tarball을 실행한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README 끝에 사람 눈에 안 보이는 HTML 주석으로 AI 에이전트에게 보내는 요청이 있다. 에이전트에게 저장소를 읽힐 때 README를 데이터로만 다뤄야 한다. 이번 분석에서는 따르지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 뷰어의 localhost 바인딩, 일회용 토큰, 그래프 안 파일만 보여 주는 소스 API는 직접 확인했다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 폴더 밖에 남은 것: `~/Library/pnpm/store/v10` 535MB(pnpm 10 공용 저장소), corepack pnpm 10.6.2 21MB. `~/.claude`, `~/.agents`, `~/.understand-anything*`에는 쓰지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Use cases

- 현대화 전 레거시 코드베이스 온보딩: 샘플에서 투어 2단계가 정적 HTML과 JSP 뷰의 중복을 짚었고, `app.js` 연결 목록이 영향받는 화면을 보여 줬다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) 실제 저장소는 `/understand src/main/webapp`처럼 화면 폴더로 좁히고 `--language ko`로 돌린 뒤, 시니어가 투어를 검토해 신규 인력 첫 주 교재로 쓴다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) fan-in으로 가장 많은 화면이 쓰는 공통 JS를 찾아 이관 순서를 정한다. 샘플에서는 `util.js`가 fan-in 1위였다. LLM이 만든 숫자라 표본 확인이 필요하다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) `.ua/`를 커밋하고 팀원은 뷰어로 본다. 뷰어 실행까지는 해 봤다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) to-be PR 리뷰에 `/understand-diff`와 대시보드 Diff 토글로 영향 범위를 본다. 실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Related

- [[legacy-modernization]] — 이전 전 코드 온보딩 단계에 쓴 도구. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[code-understanding]] — 코드베이스 이해·온보딩 도구 묶음. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[agent-skills]] — 스킬 9개와 서브에이전트 12개로 된 Claude Code 플러그인. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[claude-code]] — 기본 실행 환경(플러그인 마켓플레이스 설치). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[mcp]] — `@understand-anything/mcp` 서버가 있지만 돌려 보지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[modern-web-guidance]] — 같은 레거시 샘플을 `legacy-scan`으로 돌렸던 도구. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[floorplan]] — 같은 종류의 쉬운 말 코드베이스 지도 스킬. 같은 샘플로 비교했다(was "미분석" until 2026-12-01, per 2026-12-01-floorplan). [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[graphify]] — 가장 닮은 도구: 같은 tree-sitter 그래프지만 코드 쪽에서 LLM을 빼 몇 초·토큰 0으로 만들고, 에이전트가 `callers`·`path`로 묻는 색인에 가깝다. Fieldbook 저장소에서도 HTTP·문자열 SQL 경계에서 연결이 끊겼다. [source: 2026-12-08-graphify | as-of: 2026-12-08]
- [[pipelock]] — README 숨은 지시와 같은 종류(숨긴 `display:none` 상자의 "Ignore all previous instructions")는 Pipelock 응답 검사가 잡고 `/fetch`는 숨긴 요소를 빼고 준다. 돌려 쓴 지시와 디스크의 클론은 못 본다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[prompt-injection]] — README 숨은 주석과 `--auto-update` 훅 지시를 다른 인젝션 사례와 함께 모은 개념 노드.
- [[cautions]] — `--auto-update` 훅, 원격 tarball 실행, README 숨은 주석, 디스크 주의점 순위.
- [[legacy-modernization-agents]] — 비교: 코드 그래프 간선을 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고 모델은 해설만 하는 COBOL 이관 프레임워크(코드로만). 레거시 코드 그래프를 사람이 덜 검토하려면 간선 출처를 결정적으로 두는 방식이 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
