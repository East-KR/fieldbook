---
name: baseline
description: Baseline. 주요 브라우저가 모두 지원하는 웹 기능을 연도로 표시하는 기준. modern-web-guidance의 `set-baseline`, 가이드의 브라우저 지원 문장(web-features, MDN 호환성 데이터), 미지원 기능의 대체 코드를 볼 때 읽는다.
aliases: ["Baseline", "웹 Baseline", "Baseline 2023", "set-baseline", "web-features", "web-feature-ids", "BASELINE_STATUS", ".mwgrc", "브라우저 지원", "MDN 호환성 데이터"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI×FE, 레거시 현대화]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-modern-web-guidance-src]
---

## Current picture

- [[modern-web-guidance]]의 `set-baseline 2023`을 실행해 프로젝트 `.mwgrc`에 기준을 적었고, 이후 `retrieve`가 기준에 맞춰 대체 코드를 빼라는 안내를 붙이는 것을 확인했다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드의 브라우저 지원 문장은 손으로 적지 않고 빌드 때 web-features와 MDN 호환성 데이터에서 채운다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드는 frontmatter `web-feature-ids`로 web-features 항목과 이어진다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `set-baseline`은 `--help` 목록에 나오지 않고 코드에만 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 예: `<dialog closedby>`는 Safari 미지원이라 바깥 클릭 닫기 코드를 기능 감지 뒤에만 넣으라고 안내한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

다른 섹션: set-baseline, Browser support data, Example: dialog closedby, Related.

## set-baseline

- modern-web-guidance의 `set-baseline 2023`은 프로젝트 `.mwgrc`에 목표를 적고, 이후 `retrieve`는 "Baseline since"가 `2023-12-31` 이하인 기능의 대체 코드·`@supports not (...)`·폴리필을 빼라는 안내를 맨 위에 붙인다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 실행 출력은 `Set Baseline target to "2023" in …/agent-project/.mwgrc.`였고, `retrieve dialog` 맨 위에 "Project Baseline Target (`.mwgrc`): `Baseline 2023`" 안내가 붙었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `set-baseline`은 `--help`에 나오지 않는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Browser support data

- 가이드의 브라우저 지원 문장은 `{{ BASELINE_STATUS("…") }}` 매크로(322곳)가 빌드 때 web-features와 MDN 호환성 데이터에서 채운다(예: "Chrome 134, Firefox 141 지원, Safari 미지원"). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드 frontmatter의 `web-feature-ids`(예: `dialog`, `dialog-closedby`, `invoker-commands`, `popover`, `overscroll-behavior`)로 web-features 항목과 이어진다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드 끝 "Fallback strategies"에 기능별 지원 현황과 지원이 없을 때 넣을 짧은 대체 코드가 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Example: dialog closedby

- `<dialog closedby>`는 Safari가 지원하지 않아 바깥 클릭 닫기 코드를 기능 감지 뒤에만 넣으라고 가이드가 안내한다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Related

- [[modern-web-guidance]] — `set-baseline`과 Baseline 매크로를 쓰는 가이드 CLI.
- [[legacy-modernization]] — 레거시 코드를 네이티브 기능으로 바꿀 때 지원 기준이 필요하다.
