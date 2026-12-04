---
name: pi-coding-agent
description: pi(pi 코딩 에이전트, npm `@earendil-works/pi-coding-agent`). 터미널 CLI이자 라이브러리로 쓰는 코딩 에이전트. ThinkRail이 엔진으로 품고, 위키의 여러 도구(Distilly, Paperclip, OpenAgents, Open Design)가 지원 대상으로 이름을 올린다. pi 설정 폴더 `~/.pi/agent`에 무엇이 있고 어떤 도구가 pi에 붙는지 볼 때 읽는다. pi 자체는 실행하지 않았다.
aliases: ["pi", "Pi", "pi coding agent", "pi 코딩 에이전트", "@earendil-works/pi-coding-agent", "pi.dev", "~/.pi/agent", ".pi", "pi 패키지", "pi package"]
metadata:
  type: tool
  repo: none
  homepage: https://pi.dev/
  license: none
  tags: [AI, 에이전트, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-thinkrail, 2026-12-01-distilly, 2026-12-01-paperclip, 2026-12-01-openagents, 2026-12-01-open-design]
  goals: []
  use_when: "(문서 기준) pi를 엔진으로 품은 thinkrail을 보거나, 어떤 도구가 pi를 지원 대상으로 올렸는지(Paperclip 어댑터, OpenAgents 커넥터, Distilly, Open Design) 확인할 때. 클론한 레포의 `.pi/` 설정·MCP 서버를 프로젝트 신뢰 뒤에만 읽는 방식을 참고할 때."
  avoid_when: "(문서 기준) pi 자체의 품질·비용을 판단할 때(위키에서 pi를 돌린 적이 없고 사실은 모두 ThinkRail 문서와 다른 도구의 지원 목록에서 왔다)."
  install_risk: low
  cost: "미측정(실행 안 함)"
  evidence: docs-only
---

## Current picture

- 위키에서 pi를 직접 돌린 원문은 없다. 이 노드는 pi를 엔진으로 품은 [[thinkrail]]의 문서와, pi를 지원 대상으로 적은 다른 도구들의 사실을 모은 참고 노드다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- [[thinkrail]]은 `@earendil-works/pi-coding-agent` 1.6.1을 라이브러리로 넣어 채팅마다 pi 세션 하나를 호스트 프로세스 안에서 띄운다. 제품 스펙 원칙은 "pi is the only engine"(두 번째 런타임과 `claude-agent-sdk`를 두지 않음)이다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 설정 폴더 `~/.pi/agent`에 pi 패키지, 스킬, 모델 목록(`models.json`), `mcp.json`, 세션 파일(`sessions/`)이 있고 pi CLI와 ThinkRail이 같이 쓴다. 문서에 따르면 터미널에서 하던 세션을 ThinkRail에서 이어 갈 수 있다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- pi를 지원 대상으로 적은 도구: [[distilly]](스킬을 찾는 호스트 8개 중 하나, 문서), [[paperclip]](새 에이전트 마법사의 어댑터 목록, 화면으로 확인), [[openagents]](커넥터 레지스트리 27종 중 `pi`, 코드), [[open-design]](`od mcp install`이 형식을 확인하지 못해 pi 설정에는 쓰지 않고 스니펫만 출력, 코드). [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 가장 중요한 주의점(ThinkRail 문서 기준): 클론한 레포의 `.pi/` 설정·확장·스킬·서브에이전트 정의와 레포가 정의한 MCP 서버는 프로젝트 신뢰를 준 뒤에만 읽는다. 레포 MCP 서버는 항목마다 승인하고 항목이 바뀌면 승인이 풀린다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

다른 섹션: Verdict, Extensions and skills, Used by, Related.

## Verdict

- (판정) (문서 기준) 참고 노드다: 위키에서 pi를 직접 돌린 원문이 없고 [[thinkrail]] 문서(`@earendil-works/pi-coding-agent` 1.6.1을 라이브러리로 품음)와 다른 도구의 지원 목록뿐이라 pi를 고르는 판단에는 쓰지 않는다. 목표별 근거가 없어 goals는 비웠다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (판정) (문서 기준) 클론한 레포를 다루는 방식은 참고할 만하다: 레포의 `.pi/` 설정·확장·스킬·서브에이전트 정의와 레포 MCP 서버는 프로젝트 신뢰를 준 뒤에만 읽고, 레포 MCP 서버는 항목마다 승인하며 항목이 바뀌면 승인이 풀린다(ThinkRail 문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (판정) 여러 도구가 pi를 붙일 자리를 둔다: [[paperclip]] 마법사의 Pi 어댑터(화면으로 확인), [[openagents]] 커넥터 레지스트리의 `pi`(코드), [[distilly]] 스킬 호스트 목록(문서), [[open-design]]은 형식을 몰라 스니펫만 출력한다(코드). 붙인 결과는 어디에서도 보지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- (판정) install_risk low(문서 기준, 근거 적음): pi 자체의 cautions 항목 없음. 설정 폴더 `~/.pi/agent`(패키지·스킬·`models.json`·`mcp.json`·세션)는 자기 폴더라 세지 않았다. [[thinkrail]]의 high는 ThinkRail 설치 스크립트·사용 이벤트·설치형 확장에서 온 것이라 pi에 옮기지 않았다. 비용은 재지 않았다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Extensions and skills

- pi 확장 `pi-spec-graph`(스펙 그래프와 `spec_*` 도구 8개)는 ThinkRail에 의존하지 않아 일반 pi에서도 돈다(문서). [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- ThinkRail Settings에서 npm·git·폴더로 pi 패키지를 사용자나 레포 단위로 설치하고, 레포 단위 패키지는 프로젝트를 신뢰한 뒤에 읽는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 본문 파일은 pi의 평범한 `read`·`write`·`edit` 도구로 쓴다(spec 도구는 frontmatter만 고친다). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 모델 인증은 pi 인증, JetBrains AI(`central` CLI), 사내 게이트웨이나 로컬 OpenAI 호환 서버 중에서 고른다(ThinkRail 문서). Claude 모델도 pi의 제공자로 쓴다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- ThinkRail Insights는 `~/.pi/agent/sessions`의 pi 세션 파일을 로컬에서 규칙으로 분석한다(네트워크·LLM 없음, 문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]

## Used by

| 도구 | pi와의 관계 | 확인 범위 | 원문 |
| --- | --- | --- | --- |
| [[thinkrail]] | 유일한 엔진, 프로세스 안 pi 세션 | 문서·코드 | 2026-12-01-thinkrail |
| [[distilly]] | 스킬을 찾는 호스트 8개 중 하나 | 문서 | 2026-12-01-distilly |
| [[paperclip]] | 새 에이전트 마법사의 어댑터 선택지 | 화면 | 2026-12-01-paperclip |
| [[openagents]] | 커넥터 레지스트리의 `pi` | 코드 | 2026-12-01-openagents |
| [[open-design]] | `od mcp install pi`는 스니펫만 출력 | 코드 | 2026-12-01-open-design |

## Related

- [[thinkrail]] — pi를 품은 에이전트 IDE.
- [[claude-code]], [[codex]] — 같은 도구들이 함께 지원하는 다른 호스트 에이전트.
- [[agent-skills]] — pi 스킬과 다른 에이전트 스킬 들여오기.
- [[mcp]] — pi의 `mcp.json`과 레포 MCP 서버 승인.
- [[spec-driven-development]] — `pi-spec-graph`.
