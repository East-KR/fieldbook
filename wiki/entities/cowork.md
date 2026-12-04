---
name: cowork
description: Claude Cowork. Anthropic 데스크톱 앱의 작업 모드로, 역할별 플러그인(스킬·MCP 커넥터)을 claude.com/plugins에서 설치해 쓴다. 위키에서는 실행하지 않았고 knowledge-work-plugins 글의 문서·공식 이미지, Elephant-Goldfish Model의 테스트 기록, agentsview의 세션 경로 설정에 나온 사실만 모았다. Cowork용 플러그인이 어떻게 설치·표시되는지, Claude Code 플러그인과 무엇이 같은지 볼 때 읽는다.
aliases: ["Cowork", "Claude Cowork", "코워크", "Cowork mode", "Cowork 모드", "claude.com/plugins", ".plugin 파일", "local-agent-mode-sessions", "Customize Cowork with plugins"]
metadata:
  type: tool
  repo: none
  homepage: https://claude.com/plugins
  license: none
  tags: [AI, 플러그인, 에이전트 스킬, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-knowledge-work-plugins, 2026-12-01-elephant-goldfish-model, 2026-12-01-agentsview]
  goals: []
  use_when: "(문서 기준) Cowork용 역할 플러그인(knowledge-work-plugins)이 Cowork에서 어떻게 설치·표시되는지, Claude Code 플러그인과 형식이 같은지 확인할 때."
  avoid_when: "(문서 기준) Cowork 앱 동작(플러그인 화면, `.plugin` 업로드, `cowork-plugin-customizer`)을 근거로 무언가를 고를 때(위키에서 실행한 적 없음). 형식은 plugin-format, 돌려 본 스킬 결과는 knowledge-work-plugins."
  install_risk: low
  cost: "미측정(실행 안 함)"
  evidence: docs-only
---

## Current picture

- Claude Cowork는 데스크톱 앱의 작업 모드다. 위키의 어느 글도 실행하지 않았고, 아래는 문서·공식 이미지·다른 도구의 설정에서 읽은 것이다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[knowledge-work-plugins]] README: "Built for Claude Cowork, also compatible with Claude Code." 역할별 플러그인은 Cowork를 먼저 겨냥한다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 문서에 따르면 Cowork에서는 claude.com/plugins에서 플러그인을 설치하고, 플러그인 화면은 플러그인마다 Commands·Skills·Agents·Connectors로 나눠 스킬 파일까지 보여 준다(공식 이미지). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 공식 블로그("Customize Cowork with plugins", 2026-01-30)에 따르면 처음 11개 플러그인을 유료 사용자 리서치 프리뷰로 열었고, 플러그인은 "saved locally to your machine", 조직 공유와 private marketplace는 뒤에 온다고 했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `create-cowork-plugin` 스킬에 따르면 Cowork UI는 옛 형식 `commands/`와 `skills/`를 하나의 "Skills"로 보여 준다. 플러그인 형식 자체(plugin.json, skills/, .mcp.json, CONNECTORS.md)는 Claude Code와 같다([[plugin-format]]). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- [[elephant-goldfish-model]] `TESTING.md`에는 Claude Cowork와 ChatGPT Work의 클라우드 쪽 검증이 남아 있다고 적혀 있다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- [[agentsview]]는 Cowork 세션 폴더 기본값으로 `~/Library/Application Support/Claude/local-agent-mode-sessions`를 본다(가짜 HOME이라 `missing, default`). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
다른 섹션: Verdict, Plugins in Cowork, Not checked, Related.

## Verdict

- (판정) (문서 기준) 참고 노드다: 위키의 어느 글도 Cowork를 실행하지 않았고 [[knowledge-work-plugins]] README·공식 블로그·공식 이미지와 다른 도구 설정에서 읽은 사실만 있어, Cowork 자체를 고르는 판단에는 근거가 약하다. 목표별 근거가 없어 goals는 비웠다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) (문서 기준) 플러그인을 만든다면 Claude Code와 같은 형식([[plugin-format]])으로 쓰면 둘 다에서 쓸 수 있다: `create-cowork-plugin`은 새 플러그인을 `skills/*/SKILL.md`로 쓰라 하고 Cowork UI는 `commands/`와 `skills/`를 하나의 Skills로 보여 준다. 형식 검사는 Cowork가 아니라 `claude plugin validate`로 했다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) install_risk low(문서 기준, 근거 적음): Cowork 자체의 cautions 항목 없음. 블로그에 따르면 플러그인은 "saved locally to your machine"이고, 위험은 고른 플러그인의 커넥터에서 온다: 역할 플러그인 하나가 원격 MCP 서버를 수십 개 등록하고 보내기·쓰기 권한은 커넥터의 allow·ask·block에 맡긴다([[cautions-medium]] 54번). 사용자가 고른 플러그인 설치 자체는 등급에 넣지 않았다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다(실행 안 함). 세션 폴더는 [[agentsview]] 설정상 `~/Library/Application Support/Claude/local-agent-mode-sessions`지만 실제 폴더는 보지 않았다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Plugins in Cowork

- `create-cowork-plugin` 스킬은 대화로 설계한 플러그인을 zip으로 묶은 `.plugin` 파일로 넘기고, `claude plugin validate`를 쓸 수 없으면 같은 항목을 손으로 확인하게 한다(문서, 실행 안 함). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- `cowork-plugin-customizer`는 Cowork의 `mnt/.local-plugins`에서 플러그인을 찾아 `~~` 자리표시자를 실제 도구 이름으로 바꾸고(`~~Jira` → `Asana` 같은 식), 찾지 못하면 "Customizing plugins is currently only available in the desktop app's Cowork mode"라고 멈추라고 적혀 있다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 커넥터(원격 MCP 서버)는 각 서비스 계정과 OAuth 로그인이 있어야 동작하고, 권한은 커넥터의 allow·ask·block 설정에 맡긴다(문서). 순위는 [[cautions-medium]] 54번. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Not checked

- Cowork 앱에서 플러그인 화면, `.plugin` 파일 업로드, `cowork-plugin-customizer` 동작을 확인하지 못했다. 데스크톱 앱과 계정이 필요하다. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Related

- [[knowledge-work-plugins]] — Cowork용으로 만든 역할별 플러그인 모음.
- [[plugin-format]] — Cowork와 Claude Code가 함께 쓰는 플러그인 형식.
- [[claude-code]] — 같은 플러그인을 마켓플레이스로 설치하는 CLI 호스트.
- [[elephant-goldfish-model]] — Cowork 클라우드 검증이 남았다고 적은 플러그인.
- [[agentsview]] — Cowork 세션 폴더 경로를 설정으로 가진 세션 뷰어.
- [[2026-12-01-knowledge-work-plugins]] — 근거 원문.
