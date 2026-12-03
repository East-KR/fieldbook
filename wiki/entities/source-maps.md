---
name: source-maps
description: 소스맵(source map). 압축된 JS 번들의 위치를 원본 파일·줄로 되돌리는 `.map` 파일. 배포물에 남은 소스맵(`sourcesContent`)이 원본 소스를 얼마나 드러내는지, rea로 찾고 원본 위치로 돌린 실측, 배포 전 노출 점검(`audit-release-exposure`)의 한도, chrome-devtools-mcp 스택 트레이스 변환(미확인)을 볼 때 읽는다.
aliases: ["source map", "source maps", "sourcemap", "소스맵", ".map", "sourcesContent", "--sourcemap", "--sourcemap hidden", "hidden source map", "javascript.source_map_sources", "javascript.source_maps", "--fetch-source-maps", "소스맵 노출"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [번들 분석, 역공학, 보안, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-rea, 2026-12-01-chrome-devtools-mcp]
---

## Current picture

- 소스맵은 위키에서 두 갈래로 나온다: 배포물에 남으면 원본 소스가 드러나는 노출 문제([[rea]]로 실측)와, 디버깅 때 스택 위치를 원본으로 돌리는 도구 기능([[chrome-devtools-mcp]], 미확인). [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- Vite `--sourcemap`의 맵에는 `sourcesContent`가 들어간다. rea가 직접 만든 번들의 맵(1,626,545바이트)에서 원본 파일 39개(앱 7, node_modules 32)를 경로·`content_sha256`과 함께 짚었다. 39건 모두 `content_available: true`였다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--sourcemap hidden`(번들에 맵 주석이 없음)도 폴더에 `.map` 파일이 있으면 `audit-release-exposure`가 찾았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 맵으로 압축 위치를 원본으로 돌린다: `analyze-web-bundle --fetch-source-maps`가 맵 2개를 받아 `2:834`를 `src/api/client.js:1:6` `API_BASE`로, `fetch('/api/customers')` `2:1175`를 `src/api/client.js:15:35`로 돌렸다(조회는 직접 쓴 스크립트). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 점검 항목 이름은 `javascript.source_map_sources`(high)와 `javascript.source_maps`(medium)다. 맵은 최대 32개·각 1,048,576바이트까지만 읽어, 1.6MB 메인 맵은 건너뛰고 작은 Reports 맵만 exposed로 잡았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 가장 중요한 주의점: `--fetch-source-maps` Evidence에는 받아 온 맵 원문(`sourcesContent`)이 통째로 들어가고, CLI는 요약을 넘는 결과를 `$HOME/Library/Caches/rea/evidence`에 7일 남긴다. 사내 번들이면 원본 소스 사본이 캐시에 남는 셈이다. [[cautions]] [source: 2026-12-01-rea | as-of: 2026-12-01]
- chrome-devtools-mcp: 스택 트레이스가 `renderRows ((index):56:28)`처럼 줄과 열까지 나왔다. 문서에는 소스맵이 있으면 원본 파일 위치로 바꿔 준다고 적혀 있지만 데모에 소스맵이 없어 확인하지 못했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

다른 섹션: What leaks, Checking a release, Mapping back, Related.

## What leaks

- `dist-map`(`--sourcemap`, 맵 1,626,545바이트) 분석은 32.8초, Evidence 45,683,758바이트였다. `source-module` 사실 39건(앱 `../../src/...` 7개, `node_modules` 32개)에 모두 `content_available: true`와 `content_sha256`이 붙는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 원본 경로는 맵 기준 상대 경로라 `resolution: unresolved`("Source reference resolves outside the inventoried artifact.")로 남는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 반대로 소스맵이 없으면: Vite 8(Rolldown)이 모듈을 한 스코프로 합쳐 원래 파일 경계가 남지 않았다(`modules: 0`). 라우트 7개는 그래도 복원됐다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (아이디어) 소스를 잃은 레거시 번들이라면 남은 맵이 원본 파일 구조를 되찾는 길이다. 직접 만든 번들로만 해 봤다. [[legacy-modernization]] [source: 2026-12-01-rea | as-of: 2026-12-01]

## Checking a release

- `npx rea-agents audit-release-exposure <dir> --json`은 한 번에 약 0.45초. 항목별 상태는 `exposed`, `not_observed`, `unknown`, `not_assessed`이고 통과 판정이나 등급은 없다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 빌드별: `dist-nomap`은 소스맵·자격 증명 둘 다 `unknown`(320KB 번들이 텍스트 한도 초과), `dist-map`·`dist-hidden`은 `javascript.source_map_sources` exposed high(작은 맵만), `dist-split`은 맵 2개와 가짜 키 모두 exposed high. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 한도(`coverage.allowances`): 텍스트는 파일당 262,144바이트·합계 4,194,304바이트, 소스맵은 최대 32개·각 1,048,576바이트. 건너뛴 수는 `coverage.omitted`에 적는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- `--fail_on high`는 high exposed가 있으면 종료 코드 3. `unknown`·`not_assessed`는 종료 코드에 영향이 없어, `unknown`도 실패로 다루는 편이 안전하다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (아이디어) CI에서 `audit-release-exposure dist --fail_on high`로 원본 포함 소스맵이 배포되는 것을 막는다. 로컬에서만 해 봤다. [source: 2026-12-01-rea | as-of: 2026-12-01]

## Mapping back

- `analyze-web-bundle`은 이미 띄운 루프백 CDP 브라우저(`http://127.0.0.1:PORT`)의 탭에 붙어 페이지가 불러온 스크립트를 분석한다. `--fetch-source-maps`로 맵 2개(processed 2/requested 2)를 받았고 디코딩한 매핑(앱 맵 599개)을 Evidence에 넣었다. Evidence는 20,571,234바이트였다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- [[chrome-devtools-mcp]] 콘솔 도구는 소스맵이 있으면 스택을 원본 위치로 바꾼다고 문서에 적혀 있다. 소스맵을 빌드하는 화면으로 `get_console_message`를 불러 봐야 확인된다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]

## Related

- [[rea]] — 소스맵 노출 점검(`audit-release-exposure`)과 원본 위치 매핑(`analyze-web-bundle --fetch-source-maps`)을 해 본 도구.
- [[chrome-devtools-mcp]] — 콘솔 스택 트레이스의 소스맵 변환(문서, 미확인).
- [[legacy-modernization]] — 소스를 잃은 as-is 번들에서 원본 구조를 되찾는 단계.
- [[cautions]] — rea Evidence 캐시에 남는 `sourcesContent`.
