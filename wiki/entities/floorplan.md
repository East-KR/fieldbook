---
name: floorplan
description: Claude Code·Codex 플러그인(스킬 하나). 의존성 없는 Node 스크립트가 스캔·빌드·레이아웃을 하고 에이전트가 파트·이름·쉬운 말 설명을 써서 floorplan/index.html 대화형 코드베이스 지도를 만든다. 코드베이스 지도, 레거시 화면의 "지금 하는 일" 정리, Understand-Anything과의 비교, 증분 갱신 한계, 지도 서버 보안을 볼 때 읽는다.
aliases: ["Floorplan", "floorplan", "haydenschmitty/floorplan", "floorplan@floorplan", "/floorplan:floorplan", "$floorplan", "플로어플랜", "쉬운 말 코드베이스 지도", "floorplan/index.html"]
metadata:
  type: agent-skill
  repo: haydenschmitty/floorplan
  homepage: https://haydenschmitty.github.io/floorplan-demo/
  license: MIT
  tags: [AI×FE, 코드 이해, 에이전트 스킬, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-floorplan]
  goals: [code-understanding, legacy-modernization]
  use_when: "작은 앱이나 레거시 화면의 큰 그림을 쉬운 말 지도로 보고, 이관 전에 코드가 지금 실제로 하는 일(저장 안 하는 폼, 쓰지 않는 헬퍼 등)을 목록으로 뽑을 때. 같은 7파일 샘플에서 Understand-Anything의 3분의 1 지침을 읽고 약 2분 34초에 지도를 만들었다(1회)."
  avoid_when: "함수 단위 노드와 줄 범위 해설이 필요할 때(understand-anything), 스캐너가 연결을 찾아 주길 기대하는 레거시 정적 화면(`<script src>`·JSP는 import·요청 0개라 연결 12개를 에이전트가 적음), JSP 변경을 refresh로 따라가야 할 때(0 edited)."
  install_risk: low
  cost: "의존성 0, 스킬 폴더 2.9MB, 7파일 샘플 스캔~지도 서버 약 2분 34초, 읽은 지침 58,551바이트(Understand-Anything 184,472), 에이전트가 쓴 결과 10,229바이트(1회)"
  evidence: one-run
---

## Current picture

- Floorplan은 Claude Code·Codex 플러그인이고 안에 스킬 하나(`skills/floorplan`)가 있다. SKILL.md(27KB)가 절차를 지시하고 Node 스크립트 8개(status, scan, plan, build, describe, refresh, recent, open)가 스캔·빌드·레이아웃을 하며, 파트 나누기와 이름·설명은 에이전트가 쓴다. 결과는 `floorplan/index.html`과 127.0.0.1 전용 지도 서버다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 써 본 버전은 0.11.0(커밋 94f81b4, 2026-11-16), MIT, 스타 7,392(2026-12-01). 의존성 0개, 훅·MCP 서버 없음, `package.json`은 `node --test`용. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `~/.claude`에 설치하지 않고 스킬 폴더를 `work/floorplan/.claude/skills/floorplan`(프로젝트 범위)에 복사한 뒤, 에이전트가 SKILL.md 절차를 그대로 따랐다. 스크립트는 `env -i`, 가짜 HOME, `FLOORPLAN_NO_PROMPTS=1`로 돌렸다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 대상은 [[understand-anything]] 글과 같은 jQuery 주문 관리 샘플(7개 파일, 479줄, JSP 뷰 포함). 스캔 0.1초, import 0개, HTTP 매칭 0개. 지도의 연결 12개는 모두 에이전트가 `edges`로 적었다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 결과: 파트 6(외부 1), 파일 7, 연결 12, 흐름 2, 투어 6단계(첫 흐름이 붙어 7단계), 파일 메모 2. 스캔 시작~지도 서버 시작 약 2분 34초. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 작업량: 읽은 지침 58,551바이트(Understand-Anything 184,472의 약 3분의 1), 에이전트가 쓴 결과 10,229바이트(UA 35,192). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- "코드가 지금 하는 일을 쓰라"는 설명 규칙(`writing-descriptions.md`)을 따르자 저장 코드 없는 배송지 폼, 40% 고정 업로드 막대, 처리 코드 없는 다시 로그인 창, 쓰지 않는 헬퍼 2개, 불러오지 않는 라이브러리 3개, 듣는 곳 없는 `orders:filtered` 신호가 지도 설명에 올라왔다. 도구가 찾은 것이 아니라 규칙이 에이전트에게 쓰게 한 것이다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 레거시 정적 화면에서는 스캐너가 거의 못 본다: `<script src>`는 연결이 아니고, `.jsp`는 "other"라 기본 제외(넣어도 0줄), 이름 붙은 함수도 export가 아니면 정의 0개. Health는 "No problems found"였지만 엔드포인트가 없어 로그인 점검은 "not checked"였다. Screens 버튼도 없었다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `refresh.mjs`는 `Util.x = function`·`function` 선언 추가를 "1 edited"로 세지만 설명에 검토 표시는 붙이지 않는다(export 추가만 표시). JSP 변경은 감지하지 못했다(0 edited). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 가장 중요한 주의점: 지도 서버는 시작할 때 `claude`·`codex` CLI를 찾아 `--version`을 실행하고, Ask는 그 CLI가 사용자 계정으로 코드를 읽는다(읽기 전용). 문서에 따르면 2분 뒤 대기자 명단 카드가 뜨고 "Use my Claude email"이 로그인 이메일을 채운다. `FLOORPLAN_NO_PROMPTS=1`로 끈다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Pipeline, Observed results, Compared with Understand-Anything, Incremental updates, Viewer and server, Docs-only features, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 이관 범위 초안을 만드는 데 맞다: "코드가 지금 하는 일을 쓰라" 설명 규칙을 따르자 저장 코드 없는 배송지 폼, 40% 고정 업로드 막대, 처리 코드 없는 로그인 창, 쓰지 않는 헬퍼·라이브러리, 듣는 곳 없는 신호가 지도에 올라왔다. 도구가 찾은 것이 아니라 규칙이 에이전트에게 쓰게 한 것이라 표본 확인이 필요하다(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (판정) 같은 7파일 jQuery·JSP 샘플에서 [[understand-anything]]과 견주면 큰 그림은 이쪽이 싸다: 읽은 지침 58,551 대 184,472바이트, 에이전트가 쓴 결과 10,229 대 35,192바이트, 설치 의존성 0 대 512 패키지. 함수 노드와 줄 범위 해설은 없어 함수 단위로 익히려면 Understand-Anything 쪽이다([[code-understanding]]). 시간(2분 34초 대 4분 46초)은 다른 세션 측정이라 참고용이다(1회). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (판정) 레거시 정적 화면에서는 스캐너가 거의 못 본다: import 0, HTTP 매칭 0, export 아닌 함수 정의 0이라 연결 12개를 모두 에이전트가 적었고, 흐름 단계가 실제로 이어졌는지 빌드가 확인하지 않는다. refresh는 JSP 변경을 못 보고, Health "No problems found"는 볼 것이 없었다는 뜻일 수 있다([[cautions-low]] 173번). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (판정) Ask, Screens, Blueprint는 실행하지 않았거나 공식 데모로만 봤다(문서 기준). Screens는 Next.js·React Router 같은 라우트 규칙 기반이라 레거시 샘플에서는 버튼이 없었다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (판정) install_risk low: 의존성 0, 훅·MCP 없음, 공급망 테스트 9개와 체크섬 61개가 맞았고 폴더 밖에 남은 것이 없었다(1회). 주의는 모두 [[cautions-low]]다: 지도 서버가 시작할 때 `claude`·`codex` `--version`을 실행하고 Ask는 그 CLI가 사용자 계정으로 코드를 읽는다(179번), `allowed-tools`의 스크립트 미리 허용(181번), 2분 뒤 대기자 명단 이메일 카드(187번, 누르기 전엔 전송 없음), `/graph.json`의 절대 경로(219번). 낮추는 법: `FLOORPLAN_NO_PROMPTS=1`, `open.mjs --no-open`, `--engine claude --claude <없는 경로>`, 공유는 `serve.mjs --export`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## What it is

- Claude Code와 Codex 플러그인으로 함께 배포되고 같은 스킬을 쓴다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- README의 자기 구분: [[understand-anything]]은 큰 코드베이스를 함수 단위로 익히는 도구, Floorplan은 AI와 같이 만든 내 앱이 실제로 어떻게 맞물리고 무엇을 걱정할지 보는 도구. README에 "Floorplan, Archify or Understand Anything?" 비교표가 있다([[archify]]). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 기본 대상 `audience: "everyone"`은 코드를 읽지 않는 앱 주인. 개발 용어→쉬운 말 표가 있고, 빌드는 파트 레이블·요약의 개발 용어를 경고한다. `"developers"`로 바꿀 수 있다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 레이아웃 엔진 elkjs 0.9.3과 글꼴이 `assets/vendor/`에 들어 있어 지도는 오프라인에서 열린다. `index.html`은 약 2.1MB. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 프로젝트에 쓰는 것: `floorplan/`(스스로를 git에서 빼는 `.gitignore` 포함), 동의할 때만 `CLAUDE.local.md`의 표시된 구역. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## How to run

- 클론: `git clone --depth 1 https://github.com/haydenschmitty/floorplan.git repos/floorplan`(16MB). 설치할 패키지 없음. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 받은 코드 확인: `node --test tests/supply-chain.test.mjs`(9개 통과), `node tools/checksums.mjs --check .`(`all 61 files are identical`). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 프로젝트 범위 사용: `cp -R repos/floorplan/skills/floorplan work/floorplan/.claude/skills/floorplan`(2.9MB). 대상 폴더는 git 저장소로 만들었다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 절차: `node $SKILL/scripts/scan.mjs <root>` → 에이전트가 `floorplan/architecture.json` → `build.mjs <root>` → `describe.mjs <root>` → 에이전트가 `floorplan/descriptions/*.json` → `build.mjs` → `recent.mjs` → `recent-work.json` → `build.mjs` → `open.mjs <root>`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 브라우저와 CLI 탐색을 막은 실행: `open.mjs legacy-order-admin --no-open --port 5700 --engine claude --claude /nonexistent/claude`. 출력 `ASK  needs the Claude Code CLI, which was not found; the map itself works`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 끄기: `node floorplan/serve.mjs --stop`. 서버는 마지막 탭이 닫히고 2시간 뒤 스스로 꺼진다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 내보내기: `node floorplan/serve.mjs --export` → `floorplan/<project>-map.html`. 조회: `node floorplan/query.mjs overview | find "<words>" | show <id> | path <fromId> <toId>`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- README의 설치(실행 안 함): `claude plugin marketplace add haydenschmitty/floorplan`, `claude plugin install floorplan@floorplan`, `codex plugin marketplace add haydenschmitty/floorplan`, `codex plugin add floorplan@floorplan`. 사용: "Make me a floorplan of this app.", "Update the floorplan." [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Pipeline

| 단계 | 하는 일 | 누가 |
| --- | --- | --- |
| 1 scan | 레포·파일·import·엔드포인트·요청 → `.cache/scan.json`, 요약 출력 | 스크립트 |
| 2~4 | `architecture.json`(파트, 외부 서비스, 스캔이 못 보는 연결, 흐름, 투어) | 에이전트 |
| 5 build | 파일 배정, 연결, Health, Screens → `graph.json`, `index.html` | 스크립트 |
| 6 describe | 파트별 워크시트 → 파일·엔드포인트 이름과 한 줄 설명 | 스크립트 + 에이전트 |
| 7 recent | 최근 커밋·변경을 카드에 매칭 → `recent-work.json` | 스크립트 + 에이전트 |
| 8 open | 127.0.0.1 지도 서버, 브라우저 열기 | 스크립트 |

- 표의 출처: [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- SKILL.md는 파일이 150개를 넘으면 워크시트를 병렬 서브에이전트에 나누라고 한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Observed results

- 스캔 출력: `FILES  code 4 · other 1 · data 1 · config 1`, `NOT MAPPED  1 config · 1 data · 1 other`, `IMPORT EDGES  0 file->file resolved`, `HTTP  0 route definitions, 0 call->route matches`. 진입점 후보 `js/app.js`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `scan.json`의 모든 파일 정의 수가 0이었다(export만 센다). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `include`에 `config`, `data`, `other`를 넣어 JSP와 데이터 파일을 지도에 올렸다. 첫 빌드 경고 3개: `node "cdn" packages match nothing imported`, `node "cdn" hosts match no host called from code`, 한국어 요약 안의 "CDN"을 짚은 `plain language:` 경고. 고친 뒤 `0 unassigned (0.0%)`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `describe.mjs`: 워크시트 5개, 7,542바이트. 인용된 코드 없음(파일이 짧은 파일 기준보다 길었다). 뼈대 기본 이름은 `"Js app"`, `"."`(index.html), `"Order"`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 다시 로그인 폼은 처리 코드가 없어, headless로 가짜 값을 넣고 제출하면 `index.html?userid=demo&password=dummy-pass`가 된다(외부 요청 차단 상태). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `recent.mjs`는 들여온 커밋 하나만 보여 줬고, 세션 중 코드 변경이 없어 `{ "tasks": [] }`를 썼다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 흐름에서 "도우미 → 주문 파일" 사이 연결을 빠뜨렸는데 빌드는 경고하지 않았다. 연결을 더해 다시 빌드하자 열린 탭이 저절로 새로고침됐다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 지도 UI: 첫 열기에 "Start here" 투어, 파트 더블클릭으로 안으로 들어가기, 파일 메모는 오른쪽 패널의 노란 칸, JSP 카드는 "0 Lines". [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Compared with Understand-Anything

- 같은 샘플에서 스크립트가 찾은 파일 사이 연결은 [[understand-anything]] 0개, Floorplan 0개. 둘 다 뼈대를 에이전트가 채웠다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 스크립트가 찾은 함수: UA는 tree-sitter로 `app.js` 4개(util.js 0), Floorplan은 0개(export만). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 결과물: UA는 노드 10·엣지 15·레이어 3·투어 6·코드 해설 29구간, Floorplan은 파트 6·파일 7·연결 12·흐름 2·투어 6. 함수 노드와 줄 범위 해설은 Floorplan에 없다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 설치: UA는 pnpm 512 패키지·클론 621MB, Floorplan은 의존성 0·스킬 폴더 2.9MB. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 두 도구 모두 정적 HTML과 JSP의 중복을 짚었다. 저장 안 하는 폼 같은 빈 껍데기는 Floorplan 설명 규칙을 따를 때 지도에 올라왔다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 시간(UA 약 4분 46초, Floorplan 약 2분 34초)은 다른 세션에서 잰 것이라 참고용. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Incremental updates

- `refresh.mjs`는 파일별 내용 해시(`h`)와 서명(`sig`: export, 엔드포인트, 문서 주석)을 `graph.json`과 비교한다. 서명이 바뀐 파일만 설명에 `review`를 붙인다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 시험 결과: 주석만 → `1 edited`, 검토 0. `Util.formatAmount = function` 추가 → `1 edited`, 검토 0. `function formatAmount` 추가 → `1 edited`, 검토 0. `export function formatAmount` 추가 → `1 flagged for review`. JSP 사본만 수정 → `0 edited`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 비교: [[understand-anything]]은 `Util.x = function` 추가를 SKIP, `function` 선언을 PARTIAL_UPDATE로 분류했다(2026-12-01-understand-anything). Floorplan은 둘 다 edited로 세지만 검토 표시는 안 한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- JSP·데이터·설정 파일은 `graph.json`에 `h`·`sig`가 없어 refresh가 변경을 못 본다. `recent.mjs`는 git 커밋 목록으로 JSP 커밋을 보여 준다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 아무 변경 없이 refresh해도 "(the previous map predates content fingerprints, …)" 안내가 떴다. `refresh.mjs`가 `graph.json` 첫 파일의 지문만 보는데 첫 파일이 지문 없는 JSP였다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Recent work: `recent-work.json`에 작업·카드·메모를 쓰고 빌드하면 카드에 "Changed" 표시가 붙고, 헤더의 Recent work 버튼이 바뀐 카드만 한 보드에 모은다. 시험 커밋 두 개로 확인 후 되돌렸다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Viewer and server

- `serve.mjs`는 127.0.0.1에만 열리고, Host가 `127.0.0.1:<port>`·`localhost:<port>`가 아니면 `unknown host`, `/api/*`는 토큰 없으면 403, `floorplan/` 밖 경로(`%2e%2e`)는 404. 페이지에 스크립트 SHA-256 해시로 묶은 CSP(`default-src 'none'`)가 있다. 직접 확인. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `/graph.json`은 토큰 없이 받아지고 `meta.root`에 절대 경로가 들어 있다(127.0.0.1 전용). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 내보낸 파일(`acme-map.html`, 2.1MB)에는 Ask 막대가 없고 `/Users/` 경로가 0번 나오며 CSP는 `connect-src 'none'`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 지도 페이지가 보낸 요청은 모두 로컬 서버로 갔다: `/api/cloud/prompt`, `/api/events`, `/api/flows`, `/api/health/dismissed`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `query.mjs find "주문 목록"`과 `path index.html data/orders.json`은 JSON으로 노드·경로를 돌려줬다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Docs-only features

- Ask(실행 안 함, Claude Code CLI와 계정 필요): 문서에 따르면 질문마다 `claude -p`를 읽기 전용 도구(파일 읽기·검색, `floorplan/query.mjs`)와 빈 MCP 목록(`--strict-mcp-config`)으로 띄운다. Codex는 `codex exec` 읽기 전용 샌드박스, 기록에 남기지 않음. README는 두 레포에 걸친 흐름 답을 31초에 받았다고 소개한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Health(공식 데모로 확인): Brewline 데모에서 "2 things need attention"(코드에 적힌 비밀 키, 로그인 없이 데이터를 바꾸는 엔드포인트)과 항목별 Show on map, Fix with Claude 버튼. 비밀 값은 저장하지 않고 위치와 가린 힌트만 남긴다고 문서에 적혀 있다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Screens(공식 데모로 확인): Gift page(/gift)를 고르면 화면, 폼, 요청, 서버 코드, 데이터베이스, Stripe·SendGrid까지 14개 카드. 화면 감지는 Next.js, React Router, Vue 등 프레임워크 라우트 규칙 기반. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Blueprint(실행 안 함): PRD로 `plan.json`을 쓰면 점선 카드 지도와 설계 검토가 나오고, 코드가 생기면 `refresh.mjs --from-code`. 무인 실행은 `workflow.json`, `docs/unattended.md`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Limits and gotchas

- `<script src>`와 HTML의 CDN 주소는 스캔 대상이 아니라 외부 노드의 `packages`·`hosts`가 맞지 않는다. 레거시 화면의 연결은 `edges`로 직접 적어야 한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `.jsp`는 언어 목록에 없어 category `other`. `include`에 넣으면 지도에 오르지만 줄 수 0, 지문 없음. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 흐름의 연속 단계가 실제로 연결돼 있는지 빌드가 확인하지 않는다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 지도 UI 문구는 영어 고정. 카드 이름·설명은 에이전트가 쓴 언어(이번엔 한국어). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- Health "No problems found"는 볼 것이 없었다는 뜻일 수 있다. "What was checked"의 `not checked` 줄을 함께 봐야 한다. GET으로 비밀번호를 보내는 폼 같은 것은 범위 밖이다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Security and privacy

- 지도 서버 시작 시 PATH와 `~/.local/bin`의 `claude`, `/Applications/Codex.app`의 `codex`를 찾아 `--version`을 실행한다. `--engine claude --claude <없는 경로>`로 막았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `open.mjs`는 macOS `open`으로 브라우저를 연다. `--no-open`으로 막았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 문서에 따르면 지도를 2분 넘게 열면 Floorplan Cloud 대기자 명단 카드가 한 번 뜨고, "Use my Claude email"은 Claude Code 로그인 이메일을 채운다. 누르기 전엔 보내지 않고 답은 `~/.floorplan/settings.json`에 남는다. `FLOORPLAN_NO_PROMPTS=1`로 꺼 두었고 `~/.floorplan`은 생기지 않았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- SKILL.md frontmatter `allowed-tools`가 자기 스크립트 8개를 확인 없이 실행하도록 미리 허용한다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- `CLAUDE.local.md` 메모는 동의할 때만 `build.mjs <root> --claude-md`로 넣는다. 실행하지 않았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 폴더 밖에 남은 것 없음. `~/.claude`, `~/.codex`, `~/.floorplan`에 쓰지 않았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Use cases

- 레거시 화면 이관 전 "지금 실제로 하는 일" 목록: 샘플에서 저장 안 하는 폼, 고정 업로드 막대, 처리 안 하는 로그인 창, 쓰지 않는 헬퍼가 설명에 남았다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) 카드 설명을 to-be "옮길 기능 / 버릴 껍데기" 목록 초안으로 쓴다. 연결은 에이전트가 적은 것이라 표본 확인 필요. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) Next.js·React Router로 옮긴 to-be 앱의 화면→요청→서버 지도로 빠진 요청이나 로그인 없는 엔드포인트를 찾는다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 기획·QA와 나눌 한 장: 내보내기는 해 봤다(경로·Ask 제거). 실제 공유는 (아이디어). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 에이전트가 코드 대신 지도를 먼저 조회: `query.mjs`는 해 봤고 `CLAUDE.local.md` 메모는 (아이디어). [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) 큰 그림은 Floorplan, 함수 단위 해설은 [[understand-anything]]으로 나눠 쓴다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]

## Related

- [[understand-anything]] — 같은 샘플로 비교한 코드베이스 지식 그래프 도구. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[code-understanding]] — 코드베이스 이해·온보딩 도구 묶음. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[legacy-modernization]] — 이관 전 "지금 하는 일" 정리에 쓴 맥락. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[agent-skills]] — SKILL.md와 스크립트로 된 스킬 하나짜리 플러그인. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[claude-code]] — 플러그인 마켓플레이스 설치, Ask의 `claude -p`, `CLAUDE.local.md`. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[codex]] — 같은 플러그인, Ask의 `codex exec` 읽기 전용. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[archify]] — README 비교표에 함께 나오는 다이어그램 도구. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[modern-web-guidance]] — 같은 레거시 샘플을 처음 만든 글의 도구. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- [[plugin-format]] — 같은 스킬을 Claude Code·Codex 플러그인으로 내는 형식.
- [[cautions-low]] 173·179·181·187·219번 — Health 빈칸, 시작 때 CLI 탐지와 Ask, `allowed-tools` 미리 허용, 대기자 명단 이메일, `/graph.json` 경로.
