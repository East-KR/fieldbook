---
name: code-understanding
description: 코드베이스 이해·온보딩. 낯선 저장소나 레거시 코드를 지도(지식 그래프, 레이어, 가이드 투어, 코드 해설, 쉬운 말 지도)로 만들어 사람과 에이전트가 빨리 파악하게 하는 일과 도구. 레거시 코드 온보딩에 무엇을 써 봤는지(Understand-Anything과 Floorplan을 같은 샘플로 비교), 결정적 추출과 LLM 판단을 어떻게 나누는지, 비용과 한계를 볼 때 읽는다.
aliases: ["코드 이해", "코드베이스 이해", "코드베이스 온보딩", "코드 온보딩", "코드 지도", "코드베이스 지도", "code understanding", "codebase understanding", "codebase onboarding", "codebase map", "knowledge graph", "지식 그래프", "가이드 투어"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 코드 이해, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-08
  sources: [2026-12-01-understand-anything, 2026-12-01-diagram-design, 2026-12-01-floorplan, 2026-12-01-legacy-modernization-agents, 2026-12-04-vectorless-search, 2026-12-08-graphify]
---

## Current picture

- 위키에서 써 본 코드베이스 이해 도구는 둘이다(was "[[understand-anything]] 하나, [[floorplan]]은 설명 한 줄만 보고 돌려 보지 않음" until 2026-12-01, per 2026-12-01-floorplan): [[understand-anything]](지식 그래프, 함수 단위·코드 해설)과 [[floorplan]](쉬운 말 지도, 파트·파일·요청, "지금 하는 일" 설명). 같은 7파일 jQuery·JSP 샘플에서 두 도구 모두 스크립트가 찾은 파일 사이 연결은 0개였고 뼈대는 에이전트가 채웠다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[understand-anything]]은 결정적 스크립트(파일 목록, tree-sitter import·구조 추출, 배치, 병합, 검증, 증분 지문)와 LLM 서브에이전트(요약, 레이어, 투어, 코드 해설)를 나눈다. 결과는 `.ua/knowledge-graph.json` 하나이고 커밋해 공유할 수 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 7파일 레거시 샘플(jQuery, JSP 포함)에서 노드 10, 엣지 15, 레이어 3, 투어 6단계가 나왔고, 투어가 정적 `index.html`과 JSP 뷰의 중복 화면을 짚었다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 레거시 코드에서는 결정적 추출이 거의 보지 못한다. `<script src>`·전역 객체 코드라 import 0개, `Util.x = function` 헬퍼는 함수 0개로 보여 관계 엣지 15개가 전부 LLM 판단이었다. 그래프는 사람이 검토해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 작은 저장소에서는 지침 고정 비용이 지배적이다: 소스 17,418바이트를 분석하려고 지침 184,472바이트를 읽었다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 작업량 비교: 읽은 지침 UA 184,472바이트 대 Floorplan 58,551바이트, 에이전트가 쓴 결과 35,192 대 10,229바이트. 설치는 UA pnpm 512 패키지·621MB 대 Floorplan 의존성 0·스킬 2.9MB. 시간(약 4분 46초 대 약 2분 34초)은 다른 세션 측정이라 참고용. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 레거시 정적 화면(`<script src>`, 전역 객체, JSP)에서는 두 도구의 결정적 스캐너가 import·요청 연결을 못 본다. 관계는 에이전트가 원문을 읽고 적은 것이라 표본 검토가 필요하다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[floorplan]]의 "코드가 지금 하는 일을 쓰라" 설명 규칙을 따르자 저장 코드 없는 배송지 폼, 40% 고정 업로드 막대, 처리 코드 없는 다시 로그인 창, 쓰지 않는 헬퍼·라이브러리, 듣는 곳 없는 커스텀 이벤트가 지도 설명에 올라왔다. 도구가 찾은 것이 아니라 규칙이 에이전트에게 쓰게 한 것이다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 대시보드 "시맨틱" 검색은 퍼지 검색과 결과·점수가 같았다. 문장 질의의 1위가 실제 로딩 코드가 아니었다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) 그림으로 코드 읽는 순서를 안내하는 방법도 있다: [[diagram-design]]으로 폴더를 영역으로 묶고 화살표에 스크립트 이름을 적은 온보딩 첫 장. 그려 본 것은 Fieldbook 구조도뿐이다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- 결정적 코드 그래프의 예(코드로만 확인): [[legacy-modernization-agents]](COBOL)는 간선을 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고 모델은 해설만 한다. 같은 소스면 같은 클러스터가 나오도록 Louvain 방문 순서를 고정했다. LLM 판단 엣지를 사람이 검토해야 했던 [[understand-anything]]과 반대다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

다른 섹션: Deterministic vs LLM, Legacy code, Cost, Keeping the map current, Understand-Anything vs Floorplan, Related.

## Deterministic vs LLM

- 결정적 부분: `scan-project.mjs`, `extract-import-map.mjs`, `extract-structure.mjs`, Louvain 배치, `merge-batch-graphs.py`, 인라인 검증, 지문. LLM 부분: 프로젝트 설명, 파일 분석, 병합 검토, 레이어, 투어, 코드 해설. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 서브에이전트 프롬프트는 README와 매니페스트를 "신뢰할 수 없는 프로젝트 데이터"로 다루라고 명시한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 결과(`.ua/`)를 커밋하면 팀원은 LLM 없이 뷰어로 본다는 것이 README의 권장이다. 뷰어 실행까지는 해 봤다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `--language ko`로 요약·레이어·투어·대시보드 UI가 한국어로 나온다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 결정적 코드 그래프의 예: [[legacy-modernization-agents]] estate 그래프(`Estate/EstateSourceScanner.cs` 정규식, 간선당 근거 최대 20줄)와 REKT 그래프(cobol-rekt AST·CFG·데이터 구조 → Neo4j `ASTNode` `CONTAINS`, `FOLLOWED_BY`, `JUMPS_TO`, `FLOWS_INTO`). 클러스터는 방문 순서를 고정한 Louvain이라 같은 소스면 같은 결과. 이름이 `DependencyMapperAgent`인 에이전트도 간선을 만들지 않는다. 코드로만 확인했다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 코드 그래프는 벡터 없이 찾는 네 갈래 중 하나로, 관계 질문(호출·의존·경로)에 맞는다는 정리가 [[vectorless-search]]에 있다. (문서 기준) Graphify README는 임베딩·벡터 저장소 없이 tree-sitter로 코드를 파싱하고 간선에 `EXTRACTED`/`INFERRED`를 붙인다고 적는다(실행 안 함, 커밋 32836e2). [source: 2026-12-04-vectorless-search | as-of: 2026-12-04]
- [[graphify]]를 Fieldbook 저장소에 돌려 봤다(2026-12-08): 코드 562파일이 LLM 없이 10.55초 만에 노드 1,329개 그래프가 됐고 간선 96%가 소스에 적힌 `EXTRACTED`였다. 다만 HTTP 요청(`fetch("/api/views")`), JS 문자열 속 SQL, `subprocess` 호출은 간선이 없어 경로가 끊겼다. 결정적 추출도 파서가 읽는 경계까지만 본다는 점은 Understand-Anything의 JSP 샘플(파일 사이 연결 0)과 같다. [source: 2026-12-08-graphify | as-of: 2026-12-08]

## Legacy code

- 프레임워크 감지는 빈 배열이었다(감지 목록에 jQuery, Bootstrap 없음). JSP·HTML·CSS는 구조 추출에서 건너뛴다(`filesSkipped`). [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 진입점 점수는 파일 이름 규칙 때문에 `app.js`가 1위였지만 실제 시작점은 `index.html`이었다. README 없는 레거시 화면에서는 LLM이 판단해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 같은 샘플은 앞서 [[modern-web-guidance]] `legacy-scan`에 쓴 2015년식 주문 관리 화면에 JSP 뷰를 더한 것이다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) 실제 저장소는 `/understand src/main/webapp`처럼 화면 폴더로 좁히고, 시니어가 투어를 검토해 신규 인력 교재로 쓴다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Cost

- 7파일 샘플 한 번(Phase 0~7): 지침 184,472바이트, 소스 17,418바이트, LLM 몫 출력 35,192바이트, 약 4분 46초. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- README는 첫 `/understand`가 큰 프로젝트에서 토큰을 많이 쓴다며 구독 요금제나 로컬 모델을 권한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]

## Keeping the map current

- 증분 판단은 `Util.formatAmount = function`으로 함수를 더한 커밋을 SKIP(cosmetic)으로 분류했고, `function` 선언이면 PARTIAL_UPDATE였다. 네임스페이스 패턴 레거시에서는 `--auto-update`만 믿으면 그래프가 낡는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- `--auto-update` 훅은 커밋마다 확인 없이 갱신을 지시한다(기본 꺼짐). 순위는 [[cautions]]에 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 같은 시험을 [[floorplan]] `refresh.mjs`에 하면 `Util.x = function`·`function` 선언 추가 모두 "1 edited, 0 flagged", export 추가만 검토 표시, JSP만 수정은 "0 edited"였다. Floorplan은 JSP·데이터·설정 파일에 지문(`h`·`sig`)이 없다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Understand-Anything vs Floorplan

- README의 자기 구분: [[understand-anything]]은 큰 코드베이스를 함수 단위로 익히는 도구, [[floorplan]]은 AI와 같이 만든 내 앱이 어떻게 맞물리고 무엇을 걱정할지 보는 도구다. Floorplan README에 "Floorplan, Archify or Understand Anything?" 비교표가 있다([[archify]]). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 스크립트가 찾은 함수: UA는 tree-sitter로 `app.js` 4개(`util.js` 0개), Floorplan은 0개(export만 센다). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 결과물: UA는 노드 10·엣지 15·레이어 3·투어 6·코드 해설 29구간, Floorplan은 파트 6·파일 7·연결 12·흐름 2·투어 6. 함수 노드와 줄 범위 해설은 Floorplan에 없다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 두 도구 모두 정적 HTML과 JSP의 중복을 짚었다. 같은 샘플의 `index.html`과 `WEB-INF/views/order.jsp`는 JSP 지시문 한 줄만 다르다(`diff` 결과 `<%@ page contentType=…%>` 한 줄). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) 큰 그림은 Floorplan, 함수 단위 해설은 Understand-Anything으로 나눠 쓴다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Related

- [[understand-anything]] — 써 본 코드베이스 지식 그래프 도구.
- [[floorplan]] — 쉬운 말 코드베이스 지도 스킬, partly-tried(was "미분석, 아직 노드 없음" until 2026-12-01, per 2026-12-01-floorplan).
- [[legacy-modernization]] — 이전 전 온보딩 단계.
- [[modern-web-guidance]] — 같은 레거시 샘플을 정적 스캔한 도구.
- [[diagram-design]] — 온보딩 그림 아이디어.
- [[claude-code]] — 플러그인의 기본 실행 환경.
- [[archify]] — Floorplan README 비교표에 함께 나오는 다이어그램 도구.
- [[legacy-modernization-agents]] — 파서·스캐너가 간선을 만드는 COBOL estate 그래프(문서·코드로만).
- [[vectorless-search]] — 그래프를 벡터 없이 찾는 네 갈래 중 하나로 놓은 개념 노드.
- [[graphify]] — 코드는 tree-sitter로 LLM 없이, 문서·PDF는 LLM으로 그래프를 만들고 에이전트가 `callers`·`affected`로 묻는 CLI·스킬(Fieldbook 저장소로 1회씩).
