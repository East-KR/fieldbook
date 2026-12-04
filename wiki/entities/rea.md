---
name: rea
description: REA(Reverse Engineer Anything, npm `rea-agents`). 에이전트가 앱 동작을 역공학하도록 돕는 CLI(명령 217개)이자 MCP 서버(도구 274개). 직접 만든 Vite 번들·Electron ASAR에서 라우트·엔드포인트·소스맵·IPC를 정적으로 뽑은 결과, 배포물 노출 점검(`audit-release-exposure`), 한도와 결과 크기, 가짜 HOME으로 돌린 방법이 필요할 때 읽는다.
aliases: ["rea", "REA", "Reverse Engineer Anything", "rea-agents", "morluto/rea", "io.github.morluto/rea", "리버스 엔지니어 애니싱", "역공학 MCP", "reverse-engineer-anything"]
metadata:
  type: mcp-server
  repo: morluto/rea
  homepage: https://rea.tools
  license: MIT
  tags: [AI×FE, MCP, 역공학, 번들 분석, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-02
  sources: [2026-12-01-rea, 2026-12-02-nvdriver, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode]
  goals: [legacy-modernization, code-understanding]
  use_when: "소스를 잃은 as-is 웹 번들에서 라우트·호출 API를 뽑거나, 배포 전 번들 폴더에 원본 포함 소스맵과 접두사 있는 키가 남았는지 볼 때. 직접 만든 Vite 번들에서 메뉴에 없는 경로까지 라우트 7개를 복원했고 `audit-release-exposure`는 0.45초에 소스맵·가짜 키를 exposed high로 잡았다(1회). Electron ASAR의 IPC 경계도 1초에 코드와 맞게 뽑았다."
  avoid_when: "vendor를 나누지 않은 큰 단일 번들에서 API 주소를 기대할 때(`request` 0건), `audit-release-exposure`에 exposed가 없다고 통과로 볼 때(큰 파일은 `unknown`). 화면 조작·콘솔·성능 진단은 chrome-devtools-mcp, 소스가 있는 저장소의 이해는 floorplan이나 understand-anything. 네이티브·.NET 분석은 해 보지 않아 근거가 없다."
  install_risk: medium
  cost: "설치 6.7초(128 packages, node_modules 255MB), 320KB 번들 분석 32~44초·Evidence 45MB(한도 상향 194MB), ASAR 1.0초, MCP 도구 정의 82,922토큰(1회)"
  evidence: one-run
---

## Current picture

- 네이티브 바이너리(Hopper·Ghidra·IDA 연동), JavaScript·Electron 앱, .NET 어셈블리, APK, 펌웨어, 웹 페이지를 다루는 역공학 도구 묶음이다. 셸에서는 `rea` CLI, 에이전트에서는 [[mcp]] 도구로 같은 기능을 부른다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 직접 해 본 범위: 작업 폴더에서 직접 만든 Vite 8 React 번들 네 가지와 최소 Electron ASAR만 정적 분석했다. 이 맥에 설치된 앱, 남의 바이너리·웹사이트는 분석하지 않았다. 네이티브 엔진과 .NET은 해 보지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 된 것: 소스맵 없는 번들에서 숨은 `/admin/audit-log`까지 라우트 7개 전부, 소스맵이 있으면 원본 파일 39개(앱 7, node_modules 32), ASAR의 창 설정·preload·노출 API·IPC 채널 짝·발신자 검사 위치가 코드와 정확히 맞았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 안 된 것: vendor를 나누지 않은 320KB 단일 번들에서는 `fetch`·WebSocket 주소를 엔드포인트로 하나도 뽑지 못했다(시맨틱 노드 한도를 15배 올려도 `request` 0건). vendor 청크를 나누자 나왔다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 핵심 수치: 320KB 번들 분석 32~44초, 전체 Evidence 45MB(한도를 올리면 194MB), ASAR 분석 1.0초, `audit-release-exposure` 약 0.45초, MCP 도구 274개(`tools/list` 412,622바이트, 도구 배열 문자열 길이; UTF-8 412,649바이트, 2026-12-02 재실행). [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- `audit-release-exposure`는 소스맵 `sourcesContent`와 가짜 Stripe 키(`stripe.live_secret`)를 exposed high로 잡고 키 값은 결과에 남기지 않았다. `--fail_on high`는 종료 코드 3. 다만 텍스트는 파일당 262,144바이트, 소스맵은 1,048,576바이트까지만 읽어 큰 메인 번들·맵은 `unknown`이 된다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 가장 중요한 주의점: 요약을 넘는 결과는 `$HOME/Library/Caches/rea/evidence`에 7일간 남고, `analyze-web-bundle --fetch-source-maps` Evidence에는 소스맵 원문(`sourcesContent`)이 그대로 들어간다. `setup`은 사용자 전체 에이전트 설정을 고친다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- Node `^22.23.4 || ^24.22.1 || >=26.12.1`만 받는다. 22.23.3과 24.18.0은 시작 시 거부됐다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `tools/list` 크기 정정(2026-12-02 rea 7.0.0 재실행, 518ms): `{"tools":…}` UTF-8로 412,649바이트다. 2026-12-01 글의 412,622는 도구 배열 문자열 길이였다. 모델용 JSON 정의는 82,922토큰(`o200k_base`)으로 위키가 잰 서버 가운데 가장 크고, TypeScript로 바꾸면 72,632토큰(−12%, 다섯 서버 중 rea만 줄었음), 이름+첫 문장 목록은 7,424토큰(9.0%)이다. [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]

다른 섹션: Verdict, What it is, How to run, Static JavaScript analysis, Source maps, Release exposure audit, Web bundle via CDP, Electron and ASAR, Version comparison, MCP server, Setup, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 소스 없는 as-is 번들 조사에 맞다: 소스맵 없는 Vite 8 번들에서 메뉴에 없는 `/admin/audit-log`까지 라우트 7개를 복원했고, 소스맵이 남아 있으면 원본 파일 39개를 경로·해시와 함께 짚었다(직접 만든 번들, 1회). Electron ASAR의 창 설정·노출 API·IPC 짝·발신자 검사 위치도 코드와 정확히 맞았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (판정) 한계: vendor를 나누지 않은 320KB 단일 번들에서는 `fetch`·WebSocket 주소가 하나도 안 나왔고(시맨틱 한도를 15배 올려도 0건) vendor 청크를 나눈 빌드에서만 나왔다. ASAR 버전 비교는 위치가 밀린 표현식까지 삭제 후 추가로 잡아 잡음이 컸다(1회). [source: 2026-12-01-rea | as-of: 2026-12-01]
- (판정) 배포 전 노출 점검은 `unknown`까지 실패로 다룰 때만 믿는다: 원본 포함 소스맵과 가짜 Stripe 키를 키 값 없이 exposed high로 잡았지만, 파일당 262,144바이트·맵 1MB 한도라 메인 번들과 1.6MB 맵은 `unknown`이었고 `--fail_on high`는 이를 무시한다([[cautions-low]] 169번, [[source-maps]]). [source: 2026-12-01-rea | as-of: 2026-12-01]
- (판정) 같은 CDP를 써도 [[chrome-devtools-mcp]]는 화면 조작·콘솔·성능, rea `analyze-web-bundle`은 이미 띄운 루프백 브라우저가 불러온 스크립트의 정적 분석과 소스맵 역매핑이다. 다시 만들기용 화면 캡처는 [[craft-anything]], 코드가 남은 저장소의 이해는 [[floorplan]]·[[understand-anything]] 쪽이다([[legacy-modernization]] 단계 지도). [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (판정) install_risk medium: 기준 2의 큰 디스크. CLI는 요약을 넘는 결과를 `$HOME/Library/Caches/rea/evidence`에 7일간 남기는데 번들 하나에 45~194MB이고 `--fetch-source-maps`면 원본 소스(`sourcesContent`)가 그대로 든다([[cautions-medium]] 76번). README의 `npx rea-agents setup`은 고른 에이전트의 사용자 전체 설정(`~/.claude.json`, `~/.cursor/mcp.json`, `~/.codex/config.toml`)과 `~/.claude/skills`에 등록한다(102번, dry-run만 함). 사용자가 고른 도구 자체를 등록하는 것이라 high로 세지 않았다. 그 밖에 `frida` 설치 스크립트([[cautions-low]] 211번), 하루 한 번 업데이트 확인(200번), 결과가 모델 제공자로 가는 것(182번). 낮추는 법: `--no-retain`이나 `--evidence_output`, `npm install --ignore-scripts`, `NO_UPDATE_NOTIFIER=1`, 문서의 `claude mcp add --scope local`. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (판정) 비용: 무겁다. 320KB 번들 하나가 32~44초에 Evidence 45MB였고, MCP 도구 정의는 82,922토큰으로 위키가 잰 서버 중 가장 커서 `REA_MCP_TOOL_FAMILIES`로 계열을 좁혀 붙이는 편이 낫다(1회). [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]

## What it is

- GitHub `morluto/rea`, npm `rea-agents` 7.0.0(2026-11-30 배포), MCP 레지스트리 이름 `io.github.morluto/rea`, 라이선스 MIT, 스타 485,354(2026-12-01, GitHub API). 클론 HEAD 6d24049(2026-12-01). [source: 2026-12-01-rea | as-of: 2026-12-01]
- README의 설명: 앱 소스 없이 기능이 어떻게 동작하는지 조사하고 근거를 보여 주며 비슷한 기능을 만들게 한다. 분석은 로컬에서 하고, 결과에 근거와 한계가 붙는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 결과 단위는 Evidence JSON 레코드다. 사실마다 소스 위치(줄·열), authority, confidence(exact, low 등)가 붙고, 모르는 것은 `unknowns`·`limitations`에 따로 적는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- JS 정적 분석(`analyze-javascript-application`)과 .NET 정적 검사는 네이티브 엔진 없이 동작한다. 네이티브 디컴파일은 Hopper, Ghidra, IDA, Kuna 중 하나가 필요하다(README). [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--help`의 명령은 217개다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## How to run

- Node 버전: `engines`가 `^22.23.4 || ^24.22.1 || >=26.12.1`이고 시작 시 검사한다. 22.23.3에서는 `REA requires Node.js 22.x (>=22.23.4), 24.x (>=24.22.1), 26.12.1+; this process runs Node.js 22.23.3. Install a supported release, then retry.`로 exit 1. nodejs.org 공식 릴리스 v24.22.1을 SHASUMS256으로 확인해 작업 폴더에 풀어 썼다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 설치(작업 폴더만): `npm install --ignore-scripts --no-audit --no-fund rea-agents@7.0.0 @modelcontextprotocol/sdk`. 128 packages, 6.687s. 설치 스크립트가 있는 의존성은 선택 의존성 `frida`(`node scripts/install.js`) 하나였다. `prebuild-install@7.1.3` deprecated 경고가 나온다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 크기: `node_modules` 255MB, 그중 rea-agents 228MB(npm 압축 해제 202,449,311바이트, 파일 11,130개). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 격리 래퍼 `sandbox.sh`: `env -i HOME=work/rea/home XDG_CACHE_HOME=… XDG_CONFIG_HOME=… TMPDIR=work/rea/tmp/ PATH=work/rea/node/bin:/usr/bin:/bin:/usr/sbin:/sbin NO_UPDATE_NOTIFIER=1 npm_config_update_notifier=false NO_COLOR=1 npm_config_cache=work/rea/home/.npm`로 모든 rea 명령을 감쌌다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 버전 확인: `npx rea-agents --version --json` → `{"name":"rea-agents","version":"7.0.0","runtime":{"id":"node","version":"24.22.1"},…,"supported_runtime":{…,"satisfied":true}}`. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 업데이트 알림: 터미널 출력에서 하루 한 번 npm 레지스트리를 조회하는 분리 프로세스(`--incur-update-check`)가 있고 `NO_UPDATE_NOTIFIER`, `npm_config_update_notifier=false`, `CI`로 끈다(소스 `src/cli/updateNotice.ts`). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 기본 분석: `npx rea-agents analyze-javascript-application <절대경로> --json`. 결과가 32,768바이트(`delivery.agent_result_budget_bytes`)를 넘으면 요약만 출력하고 전체는 캐시에 저장한다. `--detail summary --evidence_output <path>`로 저장 위치를 정하거나 `--detail complete`로 전부 받거나 `--no-retain`으로 캐시에 안 쓴다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 저장된 Evidence 조회: `npx rea-agents inspect-analysis-view <req.json> --json`, 요청은 `{"source":{"kind":"evidence-file","path":…,"evidence_id":…},"view":{…}}`. 뷰 종류: `javascript-facts`(필수 `property_keys`), `javascript-fact-groups`(`group_by`), `javascript-routes`, `web-bundle`(`endpoints`, `inferences`, `summary`; summary에는 `limit` 불가). [source: 2026-12-01-rea | as-of: 2026-12-01]
- CSV 출력: `--filter-output normalized_result.items --format csv --columns path,classification,…`. 중첩 필드(`mechanisms`, `properties.value`)는 CSV 칸으로 안 나와 `CSV/TSV cells must be scalar values` 오류가 난다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Static JavaScript analysis

- `dist-nomap`(Vite 8.4.0 단일 번들 319.60kB, 소스맵 없음): 36.890초, `relevant_files` 3, `visited_ast_nodes` 108,099, `findings` 314, `modules` 0, 시맨틱 unknowns 18,462, 전체 Evidence 45,554,681바이트(추정 15,184,894토큰). [source: 2026-12-01-rea | as-of: 2026-12-01]
- `modules: 0`: Vite 8(Rolldown)이 모듈을 한 스코프로 합쳐 소스맵 없이는 원래 파일 경계가 남지 않는다. `javascript-module` 사실 303건 중 296건은 `require:n.target.dispatchEvent(r)` 같은 low 신뢰도 `unresolved-reference`였고, 실제 모듈 정보는 청크 2개와 export 5개였다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 라우트: `javascript-routes` 뷰가 중첩 라우트 객체를 풀어 `/`, `/admin/audit-log`, `/customers`, `/orders`, `/orders/:orderId`, `/reports`, `/settings/billing` 7개를 줬다. 메뉴 링크가 없는 `/admin/audit-log`도 나왔다. 모두 confidence low, mechanism `nested-route-object`(링크로도 쓰인 경로는 `route-string-constant` 추가, 출현 2). `/settings/billing`은 `system`(`path-name-heuristic`)으로 분류됐다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 단일 번들 엔드포인트: 라우트 7건 외에는 React 내부 `call:e.delete` 값 `index` 후보 3건(low)뿐이었고 `fetch('/api/customers')`, `fetch('/api/reports/export.csv')`, WebSocket 주소는 빠졌다. 시맨틱 `request` 관계 0건. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 한도 상향 재실행: `--max-semantic-nodes-per-file 300000 --max-semantic-nodes 300000 --max-semantic-unknowns-per-file 100000`(기본 20000/100000) → 44초, Evidence 194,087,154바이트, `request` 여전히 0, 시맨틱 unknowns 65,826. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 문자열 시드: `trace-application-feature`에 `{"seed":{"kind":"string","value":"/api/customers","match":"contains"}}`를 주면 `seed_matches` 0, `semantic_discovery`로 call-site 1건(`9:145762`, 첫 인자 `"/api/customers"`). `trace-javascript-semantics`로 따라가도 관계는 0건이었다. 한 번에 약 10.6초. [source: 2026-12-01-rea | as-of: 2026-12-01]
- vendor 분리 빌드(`manualChunks`로 node_modules를 `vendor` 청크로, 앱 청크 6.24kB): 32.2초, Evidence 48,964,993바이트, `request` 관계 9건. 엔드포인트가 `call:fetch` `/api/customers`, `/api/reports/export.csv`, `` `${f}${e}` ``, `e.href`, `call:WebSocket` `wss://live.acme-demo.internal/orders/stream`로 모두 exact로 나왔다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (추정) 단일 번들에서는 앞쪽 라이브러리 코드가 파일당 시맨틱 노드 한도를 먼저 써서 끝부분 앱 코드의 요청이 빠진 것으로 보인다. 소스에서 확인하지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 데이터 흐름: `trace-javascript-semantics`에 `{"seed":{"kind":"literal","value":"https://api.acme-demo.internal/v2"},"direction":"forward-influence","expected":{"role":"sink","classes":["request"]}}` → 2.9초, 노드 7·관계 6(literal → binding `f` → template → argument 0, 함수 `p`가 캡처). request 싱크 매칭은 0, 관련 unknowns 8,888. 호출부 경로와 합친 완성 URL은 만들지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Source maps

- `dist-map`(`--sourcemap`, 맵 1,626,545바이트): 32.8초, Evidence 45,683,758바이트. `source-module` 사실 39건(앱 `../../src/...` 7개, `node_modules` 32개), 39건 모두 `content_available: true`(맵에 `sourcesContent` 포함)와 `content_sha256`이 붙는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 원본 경로는 맵 기준 상대 경로라 `resolution: unresolved`("Source reference resolves outside the inventoried artifact.")로 남는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--sourcemap hidden`(주석 없는 맵)도 폴더 안 `.map` 파일로 찾았다(`audit-release-exposure` 기준). [source: 2026-12-01-rea | as-of: 2026-12-01]
- `recover-javascript-sources`(Wakaru 기반 소스 복원)는 Wakaru ^1.13.0, Linux x64, `prlimit`이 필요해 macOS에서 해 보지 않았다(문서). [source: 2026-12-01-rea | as-of: 2026-12-01]

## Release exposure audit

- `npx rea-agents audit-release-exposure <dir> --json`은 한 번에 약 0.45초. 항목별 상태는 `exposed`, `not_observed`, `unknown`, `not_assessed`이고 적용 불가 항목은 `coverage.inapplicable_checks`에 들어간다. 통과 판정이나 등급은 없다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 빌드별 결과: `dist-nomap`은 소스맵·자격 증명 둘 다 `unknown`(320KB 번들이 텍스트 한도 초과), `dist-map`·`dist-hidden`은 `javascript.source_map_sources` exposed high(작은 Reports 맵만, 1.6MB 메인 맵은 건너뜀)·자격 증명 `unknown`, `dist-split`은 둘 다 exposed high(맵 2개, `stripe.live_secret` 1건 `assets/index-D-f2bR25.js:2`). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 한도(`coverage.allowances`): 텍스트는 파일당 262,144바이트·합계 4,194,304바이트, 소스맵은 최대 32개·각 1,048,576바이트, 건너뛴 수는 `coverage.omitted`에 적는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `text.credential_markers` 규칙(소스 `src/domain/releaseExposureCredentialMarkers.ts`): `pem.private_key`, `aws.access_key_id`, `github.token`, `github.refresh_token`, `github.fine_grained_pat`, `gitlab.pat`, `slack.token`, `stripe.live_secret`, `google.api_key`, `npm.token`. 접두사 없는 사내 키는 잡지 않는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 결과에는 규칙 이름과 위치만 남고 키 값은 없다. 저장한 JSON에서 가짜 키 문자열 검색 결과 0건. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--fail_on high`는 high exposed가 있으면 종료 코드 3(`medium`, `low`도 있음). `unknown`·`not_assessed`는 종료 코드에 영향이 없다(문서). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 디렉터리 대상에서 Electron 퓨즈 항목 4개는 "No ASAR layout was found, and no fuse read has ruled out an asar: false Electron build."로 `unknown`이 된다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Web bundle via CDP

- `analyze-web-bundle <루프백 CDP 엔드포인트> <targetId>`는 이미 열린 브라우저 탭에 붙어 그 페이지가 불러온 스크립트를 분석한다. 대상 ID는 `list-browser-targets http://127.0.0.1:5622 --json`으로 얻었다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 실행 환경: 직접 만든 `dist-split`을 `vite preview`로 `127.0.0.1:5621`에, 설치된 Chrome 158을 `--headless=new --remote-debugging-address=127.0.0.1 --remote-debugging-port=5622 --user-data-dir=<작업 폴더> --use-mock-keychain`으로 띄웠다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 결과(7,555ms): 스크립트 3개 관찰·분석, 엔드포인트 3(`/api/customers`, `/api/reports/export.csv`, WebSocket), 라우트 7, 추정 `bundle_runtime Vite`(medium), `vendor_fingerprint React`(medium), `endpoint_candidate index`(low). Evidence 20,571,234바이트. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--fetch-source-maps`로 맵 2개를 받았고(processed 2/requested 2), 맵 원문(`sourcesContent` 포함)과 디코딩한 매핑(앱 맵 599개)을 Evidence에 넣는다. 매핑으로 `2:834`가 `src/api/client.js:1:6` `API_BASE`로, `fetch('/api/customers')` `2:1175`가 `src/api/client.js:15:35`로 돌아갔다(조회는 직접 쓴 스크립트). [source: 2026-12-01-rea | as-of: 2026-12-01]

## Electron and ASAR

- 최소 앱(`main.js`, `preload.js`, `index.html`, `renderer.js`)을 `npx asar pack src app.asar`(3,376바이트, Electron 바이너리 없음)로 묶어 분석했다. 1.035초(`command_ms` 580), 전체 Evidence 689,331바이트. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 요약: `browser_windows` 1, `explicit_web_preferences` 4, `preload_entrypoints` 1, `context_bridge_apis` 1, `exposed_api_members` 5, IPC `operations` 8·`literal_channels` 5·`main_handlers` 3·`renderer_transmissions` 4·`renderer_listeners` 1·`paired_renderer_transmissions` 3·`unpaired_literal_renderer_transmissions` 1, `sender_validation_observations` 1, `electron_semantics: recovered`. 코드와 정확히 맞았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `javascript-fact-groups`(`"where":{"kinds":["ipc-channel"]},"group_by":["operation","channel"]`)로 채널 8줄: handle/invoke `orders:list`, handle/invoke `settings:export`, on/send `app:quit`, on `orders:updated`, send `debug:ping`(받는 쪽 없음). [source: 2026-12-01-rea | as-of: 2026-12-01]
- `browser-window` 사실에 `contextIsolation: true`, `nodeIntegration: false`, `preload`, `sandbox: true` 값이, `context-bridge-api`에 `api_key: acme`와 멤버 5개가, `ipc-handler`에 `sender-validation-candidate`(`call:startsWith`, 기대값 `file://`, `enforcement: unknown`, `main.js` 21줄)가 나온다. 검사 없는 `settings:export`를 알아볼 수 있다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 메인 쪽 `win.webContents.send('orders:updated')`는 IPC 목록에 나오지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Version comparison

- `compare-application-versions`에 두 ASAR의 전체 Evidence를 `{"left":…, "right":…}`로 넣었다(각각 `--detail complete --no-retain`으로 받음). 0.53초. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 0.1.0 → 0.2.0(`settings:export` 제거, `orders:refund` 추가)에서 `ipc-channel` 추가·삭제, `context-bridge-api` 멤버 변화(`exportSettings` → `refund`), `package` 버전 변화를 정확히 짚었다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 잡음: 요약이 unchanged 5, added 32, removed 32, changed 8, unknown 7이었다. 위치가 밀린 표현식·핸들러, 바뀌지 않은 `BrowserWindow`까지 삭제 후 추가로 잡혔고, 바뀌지 않은 채널은 부분 커버리지 때문에 `unknown`이었다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## MCP server

- `npx rea-agents mcp`(stdio)는 API 키 없이 떴다. 서버 `rea 7.0.0`, 연결 449ms, capabilities `completions, prompts, resources, tools`, 도구 274개(`tools/list` JSON 412,622, 도구 배열 문자열 길이였고 UTF-8 바이트는 아래 2026-12-02 줄), 프롬프트 6개(`investigate_feature`, `compare_application_versions`, `verify_reconstruction`, `trace_crash`, `audit_residual_unknowns`, `prepare_bounded_process_capture`). [source: 2026-12-01-rea | as-of: 2026-12-01]
- MCP로 `audit_release_exposure {"path": …/dist-split}` 486ms, `analyze_javascript_application {"input_path": …/app.asar, "detail": "summary"}` 325ms. MCP 입력 경로는 절대 경로여야 한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `REA_MCP_TOOL_FAMILIES`로 도구를 줄인다. 계열 ID 19개: `direct, enhanced, native, artifact, managed, firmware, uefi, android, pcap, flutter, frida, apktool, jeb, adb, browser, electron, javascript-runtime, application, session`. 잘못된 값이면 이 목록을 보여 주며 시작을 거부한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 계열별 도구 수: `application` 35(66,879바이트), `application,session` 59(103,522), `electron,javascript-runtime,application` 43(80,351), `electron,application,artifact` 73(150,119). `analyze_javascript_application`은 `electron` 계열, `audit_release_exposure`는 `artifact` 계열이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- HTTP 모드 `rea mcp --http --port 5620`는 기본으로 `127.0.0.1`에만 열렸고(`"url":"http://127.0.0.1:5620/mcp","msg":"MCP transport listening"`), `Host: evil.example` 요청은 403이었다. 루프백 밖에 열려면 `--allowed-hosts`/`MCP_ALLOWED_HOSTS`가 필요하다(문서). 한 번에 클라이언트 하나만 받는다(문서). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 2026-12-02 다시 띄움(`tools/list`만, 가짜 HOME, rea 7.0.0): 도구 274개, `{"tools":…}` UTF-8로 412,649바이트, 518ms. 위 412,622는 도구 배열 문자열 길이였다. [[code-mode]] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 도구 정의 토큰(`o200k_base`): 모델용 JSON(이름·설명·입력 스키마) 82,922 → Cloudflare `generateTypesFromJsonSchema` TypeScript 72,632(−12%). 다섯 서버 중 rea만 줄었다(이유는 확인 안 함, 추정은 enum·중첩 객체). 이름+첫 문장 목록은 7,424토큰(JSON의 9.0%). (아이디어) 도구가 많으면 TS 변환보다 이름 목록·검색을 먼저 적용한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) 스킬 `reverse-engineer-anything`(9개 파일, 272KB, 머리말 `tool_count: 274`)은 도구 목록과 버전을 맞춰야 해서 Skills over MCP로 같은 서버에서 내기 좋은 예다. 전체 크기는 Claude Code 스캔 한도(스킬 400KB) 안이다(파일당 100KB는 미확인). [[skills-over-mcp]] [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]

## Setup

- `npx rea-agents setup`은 선택한 에이전트에 MCP 등록을 더하고 스킬 `reverse-engineer-anything`을 설치한다. 기존 설정은 백업한다(문서). 실행하지 않고 가짜 HOME에서 `--dry-run --json`만 했다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `setup --client claude_code --client cursor --client codex --dry-run --json`(0.4초) 계획: `~/.claude.json`, `~/.cursor/mcp.json`, `~/.codex/config.toml`에 등록 생성, 스킬은 `~/.agents/skills/reverse-engineer-anything`과 `~/.claude/skills/reverse-engineer-anything`에 설치. 등록 명령은 설치 위치의 절대 경로 `node …/rea mcp`다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 지원 클라이언트 상태는 43종(claude_code, claude_desktop, codex, cursor, gemini_cli, windsurf, vscode, zed, goose 등)이었고 가짜 HOME이라 감지 0. 실행 후 가짜 HOME에는 npm 로그 외 파일이 생기지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 클라이언트 감지는 HOME 아래 설정 파일 경로로 한다(소스의 클라이언트 위치 해석 코드). PATH를 작업 폴더 Node와 시스템 폴더로 좁혀 다른 에이전트 CLI를 찾지 못하게 했다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 번들 스킬: 패키지 안 `skills/reverse-engineer-anything`, 파일 9개 272KB, frontmatter `version: "63"`, `tool_count: 274`. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 한 프로젝트에만 붙이는 문서의 방법(실행 안 함): `claude mcp add --scope local rea -- "/absolute/path/to/node" "/absolute/path/to/rea/scripts/rea.mjs" mcp`. 이 경로는 스킬을 설치하지 않는다. `--scope project`는 `.mcp.json`을 저장소에 쓰므로 문서가 피하라고 한다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Limits and gotchas

- 결과가 크다: 320KB 번들 하나에 Evidence 45MB, 시맨틱 한도를 올리면 194MB. 이번 작업 폴더는 정리 전 882MB였다(evidence 305MB, node 199MB, cli/node_modules 255MB 등). Evidence·캐시·Chrome 프로필을 지운 뒤 526MB. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 느리다: 320KB 번들 분석 32~44초. 작은 ASAR는 1초. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 점검 한도가 FE 번들 크기와 안 맞아 vendor를 나누지 않은 메인 번들과 1MB 넘는 소스맵은 `unknown`이 된다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 뷰 요청 스키마가 엄격하다: `javascript-facts`는 `property_keys` 누락 시 `invalid_request`, `web-bundle` summary 뷰는 `limit`을 받지 않는다. 오류는 고칠 필드 경로를 알려 준다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--version`조차 Node 패치 버전이 낮으면 실행되지 않는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- .NET은 이 맥에 SDK가 없어, 네이티브 엔진(Hopper, Ghidra)은 범위 밖이라 해 보지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Security and privacy

- CLI는 요약을 넘는 결과를 `$HOME/Library/Caches/rea/evidence/<hash>.json`에 저장하고 7일 동안 쓰지 않으면 지운다(`delivery.cli_retained_evidence_bytes` 상한). 가짜 HOME으로 돌려 실제 HOME에는 생기지 않았다. 피하기: `--no-retain` 또는 `--evidence_output`. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `analyze-web-bundle --fetch-source-maps` Evidence에는 받아 온 소스맵 원문(`sourcesContent`)이 통째로 들어간다. 사내 번들이면 원본 소스 사본으로 다뤄야 한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `setup`은 사용자 전체 설정(`~/.claude.json`, `~/.cursor/mcp.json`, `~/.codex/config.toml`)과 `~/.agents/skills`, `~/.claude/skills`에 쓴다. 모든 프로젝트에서 rea가 보인다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 설치 시 선택 의존성 `frida`의 설치 스크립트가 바이너리를 받는다. `--ignore-scripts`로 막아도 JS 정적 분석은 동작했다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- README FAQ: 분석은 로컬에서 하고, 에이전트가 받은 도구 결과는 모델 제공자의 데이터 정책을 따른다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `DISCLAIMER.md`는 합법적 연구·상호 운용·보존·"소유했거나 분석 권한이 있는 소프트웨어" 점검을 용도로 들고, DRM·라이선스 우회, 독점 코드·자산 복제, 권한 없는 시스템의 인증 우회를 지원하지 않는다고 한다. 파일을 갖고 있거나 디버깅 포트에 접근할 수 있다고 모든 작업이 허락된 것은 아니라고 적는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- README는 비슷한 저장소 이름이나 복사된 README가 공식 다운로드를 보증하지 않는다며 `morluto/rea`, `rea.tools`, npm `rea-agents`만 공식 출처로 든다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Use cases

- 배포 전 번들 노출 점검: `audit-release-exposure dist --fail_on high`로 원본 포함 소스맵, `VITE_` 변수로 새는 접두사 있는 키를 잡아 배포를 멈춘다. 로컬에서 해 봤고 CI 연동은 해 보지 않았다. `unknown`도 실패로 다루는 편이 안전하다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 소스를 잃은 레거시 번들 이해([[legacy-modernization]]): 라우트 목록, 호출 API, 소스맵이 남아 있으면 원본 파일 구조를 뽑아 to-be 체크리스트로 쓴다. 직접 만든 번들로만 해 봤다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- Electron 앱 IPC 경계 점검: ASAR 하나로 `webPreferences`, 노출 API, 발신자 검사 없는 핸들러, 짝 없는 채널을 1초 안에 본다. 직접 만든 ASAR로 해 봤다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (아이디어) 웹 번들 as-is/to-be 비교로 빠진 라우트·API 찾기. ASAR 비교는 해 봤지만 잡음이 커서 라우트·엔드포인트 단위로 걸러야 할 것이다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (아이디어) 에이전트에 MCP로 붙여 분석·뷰·추적을 이어서 맡기기. `REA_MCP_TOOL_FAMILIES=electron,application,artifact`로 좁히는 것을 권한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (다른 원문에서 본 쓰임) [[nvdriver]](Rust로 다시 쓴 NVIDIA 리눅스 커널 드라이버)의 `AGENTS.md`는 NVIDIA 580.178.04 닫힌 커널 바이너리를 함수 단위로 역공학할 때 "REA MCP tools"를 쓰라고 하고, 적힌 도구 이름 19개(`procedure_pseudo_code`, `procedure_assembly`, `inspect_kernel_module`, `trace_native_values`, `correlate_static_and_runtime`, `capture_process_scenario` 등)가 이 노드의 rea-agents MCP 카탈로그(`mcp-catalog.json`)에 모두 있다. 공유 Ghidra 프로젝트는 읽기 전용으로 다루고 `close_binary`·`reset_investigation` 같은 상태 바꾸는 도구를 부르지 말라고 한다. (추정) 같은 도구다. 이름만 대조했고, nvdriver 레포 루트와 두 단계 아래에는 MCP 설정 파일(`.mcp*`, `.claude/`)이 없다. 이 노드가 해 본 JavaScript·ASAR 분석이 아니라 네이티브 커널 모듈 분석 쪽 쓰임이다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

## Related

- [[mcp]] — rea는 stdio(기본)와 Streamable HTTP를 지원하는 MCP 서버이고, 한 번의 `tools/list`(274개, UTF-8 412,649바이트)가 위키에서 가장 크다. 전체 도구 수는 [[craft-anything]](332개, 처음엔 31개만 보임)가 더 많다. [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- [[agent-skills]] — `setup`이 `reverse-engineer-anything` 스킬을 설치한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[legacy-modernization]] — 소스 없는 번들에서 라우트·API·IPC를 뽑는 단계에 해당한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] — 둘 다 Chrome DevTools Protocol을 쓰지만 rea의 `analyze-web-bundle`은 이미 띄운 루프백 CDP 브라우저에 붙어 스크립트를 정적 분석한다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[craft-anything]] — 둘 다 "앱을 조사해 다시 만든다"는 흐름의 CLI·MCP 서버(도구 수백 개)이고 evidence·coverage·limitations를 붙인 결과를 준다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[claude-code]] — `setup`이 `~/.claude.json`과 `~/.claude/skills`에 쓰고, 로컬 범위 등록 명령이 문서에 있다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[source-maps]] — 소스맵 `sourcesContent`가 배포물에 남을 때 무엇이 드러나는지의 실측. [source: 2026-12-01-rea | as-of: 2026-12-01]
- Electron — ASAR 정적 분석으로 IPC 경계를 본 첫 사례. 원문 하나뿐이라 노드를 만들지 않고 이 노드의 Electron and ASAR에 모았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[codex]] — `setup`이 `~/.codex/config.toml`에 MCP 등록을 계획한다(dry-run). [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[nvdriver]] — 에이전트 규칙(`AGENTS.md`)이 "REA MCP tools"로 NVIDIA 닫힌 커널 바이너리를 역공학하게 하는 레포. 도구 이름 19개가 이 노드의 MCP 카탈로그와 같다(이름만 대조). [source: 2026-12-02-nvdriver | as-of: 2026-12-02]
- [[code-mode]] — `tools/list` 바이트 정정과 도구 정의 토큰·TS 변환 실측.
- [[skills-over-mcp]] — 도구 274개와 버전을 맞추는 스킬을 같은 서버에서 내는 길(아이디어).
