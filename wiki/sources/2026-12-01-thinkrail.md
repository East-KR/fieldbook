---
name: 2026-12-01-thinkrail
description: "원문 글: ThinkRail을 문서와 코드로 뜯어보니, '쓸수록 나아지는' 비결은 코드 옆 SPEC.md였어요. ThinkRail은 JetBrains 인큐베이터의 에이전트 IDE예요. pi 코딩 에이전트를 프로세스 안에서 돌리고, 작업마다 git worktree를 나누고, 프로젝트의 의도를 SPEC.md 그래프로 남겨요."
metadata:
  type: "article"
  title: "ThinkRail을 문서와 코드로 뜯어보니, '쓸수록 나아지는' 비결은 코드 옆 SPEC.md였어요"
  date: "2026-12-01"
  repo: "JetBrains/thinkrail"
  tags: ["AI", "에이전트", "에이전트 스킬", "플랜 리뷰", "에이전트 메모리", "문서 정리"]
  reading_minutes: 29
  byline: "2026년 12월 1일 읽는 데 29분 github.com/JetBrains/thinkrail v0.5.0 · 클론 9970369"
  human_page: "../../site/2026-12-01-thinkrail.html"
---

# ThinkRail을 문서와 코드로 뜯어보니, '쓸수록 나아지는' 비결은 코드 옆 SPEC.md였어요

ThinkRail은 JetBrains 인큐베이터의 에이전트 IDE예요. pi 코딩 에이전트를 프로세스 안에서 돌리고, 작업마다 git worktree를 나누고, 프로젝트의 의도를 SPEC.md 그래프로 남겨요.

## 세 줄 요약

- ThinkRail은 `pi`를 프로세스 안에서 돌리는 얇은 호스트와 React 웹 UI예요. 데스크톱 앱이나 브라우저로 열어요. 작업 공간은 `~/.thinkrail/worktrees/…` 아래 git worktree이고, 프로젝트 지식은 코드 옆 `SPEC.md` 그래프와 `spec_*` 도구 8개로 다뤄요. 확장은 pi 패키지와 ThinkRail 확장(API 1.0) 두 길로 붙어요.
- "쓸수록 나아진다"는 모델을 학습시키거나 숨은 기억 저장소를 쌓는 게 아니었어요. 레포와 설정에 남는 파일(스펙, 스킬, 확장)을 뜻해요. 스펙을 먼저 읽고 작업 뒤 고치게 하는 건 스킬 문장과 매 턴 붙는 규칙이고, 호스트가 막아 주는 장치는 아니에요. 프로젝트 스스로 "unverified by use"라고 적어 둔 단계도 있어요.
- 에이전트 여러 개를 나란히 돌리면서 설계 결정을 세션 너머로 남기고 싶은 사람에게 맞아요. 다만 배포판은 기본 사용 이벤트와 오류 보고를 PostHog로 보내고 이걸 끄는 설정이 없어요. 확장은 리뷰 없이 이 컴퓨터에서 코드를 돌린다는 점도 알고 시작하세요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> ThinkRail은 GUI 창을 여는 데스크톱 IDE예요. CLI로 띄워도 브라우저 창이 열려요. 에이전트 세션은 모델 제공자 키나 JetBrains AI 로그인이 있어야 돌아가요. 설치 스크립트는 셸 설정 파일(`~/.zshrc`)에 PATH 줄을 쓰고, 배포판은 첫 실행부터 사용 이벤트를 보내요. 그래서 설치와 실행은 하지 않았어요. 레포를 얕게 클론해 README, 레포 안의 공식 블로그·문서(`apps/website/content`), `SPEC.md`, `SKILL.md`, 코드를 읽었어요. 직접 돌린 건 GitHub API 조회와 클론 안 파일 세기뿐이에요. 화면은 공식 README의 라이트 이미지 두 장과 제가 문서를 보고 그린 그림 세 장이에요.

Fieldbook에서 이미 비슷한 문제를 다른 각도로 다룬 도구를 둘 봤어요. [Plannotator](2026-12-01-plannotator.html)는 Claude Code의 계획을 사람이 브라우저에서 주석 달고 승인하게 해 줘요. [Elephant-Goldfish Model(EGM)](2026-12-01-elephant-goldfish-model.html)은 맥락 없는 새 서브에이전트에게 설계 명세를 리뷰시켜요. 둘 다 Claude Code에 붙이는 부품이에요. ThinkRail은 같은 고민을 IDE 한 벌로 묶으려는 쪽이에요. 작업마다 분리된 폴더를 주고, 결정을 스펙 그래프에 남기고, 설계 인터뷰부터 PR까지를 워크플로 스킬로 이어요.

레거시 화면을 새 스택으로 옮기다 보면 "엑셀 내려받기는 MANAGER만" 같은 결정이 채팅 속에 묻혀요. 다음 세션의 에이전트는 그걸 다시 묻거나 다르게 만들어요. ThinkRail의 제품 스펙(`goal-and-requirements.md`)은 이 문제를 "Intent evaporates"라고 적어요. 그리고 README 첫 줄은 "gets better every time you use it"이에요. 이 문장이 코드에서 실제로 무엇인지 확인해 보고 싶었어요.

## pi를 품은 얇은 IDE예요

ThinkRail은 JetBrains GitHub 조직의 인큐베이터 프로젝트예요. 2026-07-08에 만들어졌고, 2026-12-01 기준 스타 8,516개, 포크 545개, 라이선스는 Apache-2.0이에요. 마지막 안정판은 v0.5.0(2026-11-27)이고, 그 뒤 나흘 동안 v0.6.0 나이틀리가 세 번 나왔어요.

엔진은 [pi](https://pi.dev/)예요. 레포는 `@earendil-works/pi-coding-agent` 1.6.1을 라이브러리로 넣어서 채팅 하나마다 pi 세션 하나를 프로세스 안에서 띄워요. README에 따르면 엔진 호스트(`packages/server`, `Bun.serve` HTTP+WS)와 GUI(`apps/web`, React 19 + Zustand + Tailwind v4)가 타입 붙은 프로토콜(`packages/contracts`)로만 이어져요. 데스크톱 앱은 이 호스트를 Electrobun으로 감싼 것이고, `thinkrail` CLI는 같은 호스트를 띄운 뒤 브라우저를 열어요(기본 포트 24242, 호스트 `localhost`).

제품 스펙의 원칙 두 줄이 성격을 보여 줘요. "pi is the only engine"이라 두 번째 런타임도 `claude-agent-sdk`도 두지 않고, "Influence by feeding, never by assembling"이라 기능은 pi에게 프롬프트 맥락, 파일, 스킬, 확장을 먹이는 방식으로만 에이전트를 움직여요. pi 설정 폴더(`~/.pi/agent`)를 pi CLI와 같이 써서, 터미널에서 하던 세션을 ThinkRail에서 이어 갈 수도 있다고 해요.

*[그림] 왼쪽부터 격리된 워크스페이스 목록, 그 워크스페이스의 에이전트 채팅, 에이전트가 만든 변경(diff), 스펙 트리예요. 상단에 브랜치 workspace-3이 origin/main에서 나왔다고 보여요. 출처: ThinkRail 공식 README (workbench-light.png)*

## 문서와 코드로 살펴봤어요

질문 다섯 개를 들고 읽었어요. 스펙 그래프는 무엇이고 스펙·작업·코드가 어떻게 이어지는지, 워크스페이스는 어떻게 격리되는지, 확장은 어떻게 붙는지, "쓸수록 나아진다"는 무엇인지, 무엇이 로컬에 남고 무엇이 나가는지예요. ThinkRail 레포는 스스로 스펙을 먼저 쓰는 프로젝트라 모듈마다 있는 `SPEC.md`가 설계 문서 역할을 해요. 경로는 모두 클론 `9970369` 기준이에요.

### 스펙 그래프: 코드 옆 SPEC.md를 id로 잇는 그래프예요

스펙 그래프는 `pi-spec-graph`라는 pi 확장(`packages/spec-graph`)이 맡아요. 마크다운 frontmatter에 `id`와 `type`이 있으면 스펙이고, 필수 필드는 여기에 `title`을 더한 셋이에요. `parent`는 하나만 가리키고 코드 폴더 구조를 따라 트리를 만들어요. `depends-on`, `references`, `implements`는 트리를 가로지르는 링크예요. 모두 다른 스펙의 `id`를 적어요.

ThinkRail 레포 자체의 스펙 하나를 보면 이렇게 생겼어요.

```
# packages/server/src/workspaces/SPEC.md 맨 위 (파일 내용 그대로)
---
id: submodule-server-workspaces
type: submodule-design
status: active
title: workspaces — git worktrees
parent: module-server
depends-on: [module-contracts]
tags: [public-surface-checked]
---
```

타입은 다섯 가지예요. 그래프의 뿌리인 `goal-and-requirements`, 시스템 전체의 `architecture-design`, 패키지 단위 `module-design`, 그 안 폴더 단위 `submodule-design`, 그리고 한 작업용 임시 문서인 `task-spec`이에요. `status`는 `draft` → `active`, 그다음 코드와 어긋나면 `stale`, 끝나면 `done`이나 `deprecated`로 가요.

에이전트는 도구 8개로 그래프를 다뤄요. 읽기용은 `spec_search`(질문에 답하는 섹션 찾기), `spec_grep`, `spec_get`(frontmatter와 풀린 링크, 경로만), `spec_graph`(하위 트리·조상·이웃 일부)예요. 관리용은 `spec_create`, `spec_update`(frontmatter만), `spec_delete`, `spec_validate`(끊긴 링크, 중복 id, parent 순환)예요. 본문 산문은 어떤 spec 도구도 고치지 않아요. 본문은 pi의 평범한 `read`·`write`·`edit`로 써요.

여기에 확장이 매 턴 시스템 프롬프트에 규칙 한 덩어리를 붙여요(`before_agent_start`에서 `<pi-spec-graph>` 섹션). 코드 `packages/spec-graph/index.ts`에 그대로 있어요.

```
Specs are this project's ground truth.
- Consult the relevant spec when work is governed by or may alter a documented boundary, contract, invariant, behavior, or architecture decision; localized work need not read unrelated specs.
- spec_search finds the governing sections by words; spec_grep matches an exact pattern.
- Treat applicable decisions and contracts as authoritative; reconcile contradictions instead of diverging.
- When a change alters a boundary, contract, invariant, or decision, update the owning spec as part of that change.
```

색인은 따로 저장하지 않고 읽을 때마다 파일시스템에서 다시 맞춰요. 이때 `.claude`, `.superpowers`, `.gsd` 같은 다른 도구의 폴더는 건너뛰어요. 그 안의 계획 파일도 비슷한 frontmatter를 달고 있어서래요.

`spec_search`는 임베딩 없이 단어로 순위를 매겨요(`packages/spec-graph/core/SPEC.md`). 제목과 id에 3배, 제목 경로에 2배, 본문에 1배 가중치를 준 BM25F예요. 영어는 `renaming`과 `rename`처럼 어형을 맞추지만, 비ASCII 단어는 어간 처리를 하지 않아요. 단어가 겹치지 않는 바꿔 말하기나 다른 언어는 에이전트가 표현을 바꿔 다시 찾을 일이라고 해요. 검색 팔레트의 `#` 질문도 같은 엔진이에요. (추정) 스펙을 한국어로 쓰면 조사가 붙은 어절 그대로 색인될 테니, 한국어 스펙 검색은 영어보다 약할 거예요. 확인하지 않았어요.

*[그림] 오른쪽 Specs 도구가 스펙 그래프를 parent 트리로 보여 주고, 가운데에 제품 스펙(goal-and-requirements.md)이 읽기 전용으로 열려 있어요. 출처: ThinkRail 공식 README (specs-light.png)*

ThinkRail 레포가 이 방식을 얼마나 쓰는지 세어 봤어요. 실행이 아니라 클론 안 파일 세기예요.

*실행 결과*

```
$ find . -name SPEC.md -not -path "*/node_modules/*" | wc -l
     129
$ grep -h "^type:" over all SPEC.md | sort | uniq -c
  39 type: module-design
  90 type: submodule-design
$ find . -name SPEC.md … | xargs -0 wc -c | tail -1
 3435633 total
$ largest SPEC.md files (bytes)
  328274 ./apps/web/src/panels/SPEC.md
  225438 ./apps/web/src/chat/SPEC.md
  200452 ./packages/server/src/agent/SPEC.md
…
$ median SPEC.md size
13607
```

루트의 스펙 문서 5개(`goal-and-requirements.md`, `architecture.md` 등)까지 더하면 스펙이 134개예요. 흥미로운 건 크기예요. spec-graph 스킬은 "Keep specs lean"이라며 코드를 다시 적지 말라고 하는데, 이 레포의 중앙값이 13.6KB이고 가장 큰 파일은 328KB예요. 검색이 섹션 단위라 버티는 것으로 보여요. (추정) 다만 "가장 가까운 SPEC.md를 읽으라"는 지시대로 200KB짜리 파일을 통째로 읽으면 맥락이 크게 들 거예요.

### 스펙·작업·코드는 brainstorming 스킬이 이어요

스펙과 코드를 잇는 순서는 또 다른 번들 확장 `pi-thinkrail-workflow`의 스킬에 있어요. 이 확장도 매 턴 규칙을 붙여요. 새 작업이 기능 추가, 동작 변경, 버그 수정이면 라우터 스킬 `choosing-a-workflow`로 보내요. 프로젝트 첫 설정이면 `setting-up-a-project`, PR 작업이면 `shipping-a-pr`나 `reviewing-a-pr`로 가요. 오타나 문서만 고치는 일은 워크플로 없이 바로 해요.

*[그림] 스펙 트리는 커밋되어 오래 남고, task-spec은 한 작업 동안만 git 밖에 있어요. 아래 줄은 brainstorming 스킬의 단계예요. 그림: Fieldbook 직접 그림(공식 SKILL.md·SPEC.md를 읽고 그림)*

기능이나 버그는 `brainstorming` 스킬로 들어가요. 먼저 `spec_search`·`spec_graph`로 그 영역을 다스리는 스펙을 찾고 코드는 그다음에 봐요. 그리고 `spec_create`로 `.thinkrail/context/TASK-<slug>.md`에 task-spec을 열어요. `parent`는 가장 가까운 모듈 스펙이고 `status`는 `draft`예요. 그다음 제품 인터뷰(무엇을, 누구를 위해, 빈·오류 상태, 완료 기준)와 기술 인터뷰(남은 결정, 버린 대안)를 채팅 안 객관식 카드(`ask_user_question`)로 하고, 답을 Product와 Design 섹션에 적어요.

스킬은 "Do not implement until the design is accepted"라고 쓰고, "Red flags — stop" 목록에 "설계가 승인되기 전에 소스 코드를 고치고 있다"를 넣어 둬요. 구현이 끝나면 `amending-specs.md`가 이어받아요. 실제 diff를 기준으로 목표 → 아키텍처 → 모듈 순서로 스펙을 고치고, 사용자에게 수정 목록 승인을 따로 받지 않아요. `spec_validate`를 돌린 뒤 task-spec은 지우지 않고 `status: done`으로 바꿔요. done이 된 task-spec은 검색에서 빠지고 Artifacts 도구에는 남아요.

중요한 건 이 게이트들이 어디에 있느냐예요. 워크플로 시스템 스펙(`skills/SPEC.md`)은 "No runtime machinery — the system is skills-only"라고 적어요. 승인 전에 코드를 고치면 막는 훅 같은 장치는 문서에서 찾지 못했어요. 모델이 스킬을 따르느냐에 달린 거예요. 같은 스펙의 스킬 표는 상태도 솔직하게 적어요. brainstorming의 진입 경로는 라우팅 테스트로 확인했지만 "the two-phase interview and self-driven amendment are unverified by use"래요. "실제 요청이 스킬을 지나가는 걸 봐야 완료"라는 규칙 14도 지금은 보류 중이에요. 설계를 섹션마다가 아니라 한꺼번에 승인한다는 점도 알려진 한계로 올라 있어요.

레포에는 실제 task-spec이 하나 커밋되어 있어서 모양을 볼 수 있어요.

```
# .thinkrail/context/TASK-1179-conflation.md 맨 위 (파일 내용 그대로)
---
id: task-1179-conflation
type: task-spec
title: "#1179 E′: skip intermediate stream snapshots for a backpressured socket, resend the last one on drain"
status: draft
parent: submodule-server-host
---
```

본문은 Request, "Product (decided by the user)", "Draft design (to review)" 순이고, 설계 초안에 고칠 파일과 줄 위치까지 적혀 있어요. 문서대로라면 이 폴더는 커밋되지 않아야 해요. (추정) 이 파일은 그 장치가 없는 폴더(본문에 `/tmp/trpi-1179` worktree가 나와요)에서 만들어져 커밋된 것으로 보여요.

스펙이 아직 없는 기존 코드베이스라면 `importing-a-codebase` 스킬이 첫 그래프를 만들어요. `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*` 같은 에이전트 지침 파일을 먼저 읽고 README, 매니페스트, 코드 순으로 봐요. 파일로 알 수 없는 것만 묻고, 추정한 내용은 확인 안 됨으로 표시해 둬요.

### 워크스페이스는 git worktree 하나예요

*[그림] 워크스페이스 네 종류와 폴더 위치예요. 그림: Fieldbook 직접 그림(packages/server/src/workspaces/SPEC.md와 README를 읽고 그림)*

ThinkRail이 새로 만드는 워크스페이스는 `~/.thinkrail/worktrees/<project-slug>/<branch>`에 생기는 git worktree예요. `git worktree add --no-checkout -b`로 브랜치와 폴더를 만들고 checkout은 따로 돌려 진행률을 보여 줘요. 새 브랜치에는 `--no-track`을 줘요. 그러지 않으면 워크스페이스 터미널의 `git push`가 기준 브랜치를 향하기 때문이래요. 실패하면 자기가 만든 것만 지워요.

새 worktree 안에는 `.thinkrail/context/` 폴더를 만들고 `*` 한 줄짜리 `.gitignore`를 넣어요. task-spec, 목업, 보고서, 첨부 파일이 여기에 모여요. git에는 안 들어가지만 spec 도구는 이 폴더를 읽어요. 에이전트가 지운 산출물도 Artifacts 도구에서 되살릴 수 있대요(0.5.0 블로그).

나머지 세 종류도 있어요. 프로젝트마다 하나 있는 Default 워크스페이스는 프로젝트 폴더 자체예요. 제품 스펙은 이걸 "명시적 선택이지 기본이 아니다"라고 적어요. 이미 있던 worktree는 그 자리에서 등록만 하고(`kind: "external"`), 프로젝트 없는 채팅은 `~/.thinkrail/chats/<날짜>-<id>`의 git 없는 폴더에서 돌아요. 끝난 워크스페이스는 PR이 병합·종료되거나 일주일 조용하면 Settled 선반으로 가요.

에이전트가 워크스페이스를 스스로 만들 수도 있어요. 채팅에서 "옆 워크스페이스에서 해 줘"라고 하면 `start_workspace` 도구로 열린 프로젝트 어디에나 워크스페이스와 채팅을 열어요. 에이전트 스펙(`packages/server/src/agent/SPEC.md`)은 이 도구에 대해 "no cap or confirmation"이라고 적어요. 아직 없는 레포를 클론하는 `open_project`만 Clone · Deny 확인을 받아요.

그럼 격리는 어디까지일까요. 문서가 말하는 격리는 폴더와 브랜치예요. 에이전트가 원래 체크아웃을 건드리지 않고, 병합하기 전까지 main이 깨끗하다는 뜻이에요. HTML 미리보기에 브라우저 CSP 샌드박스를 거는 것 말고, 에이전트의 셸 명령을 가두는 OS 수준 샌드박스는 문서와 코드에서 찾지 못했어요. (추정) 워크스페이스 안의 에이전트도 사용자 권한으로 워크스페이스 밖 파일에 닿을 수 있어요.

대신 레포가 에이전트에게 무언가를 몰래 넣는 길은 막아 둬요. 클론한 레포의 `.pi/` 설정·확장·스킬·서브에이전트 정의, 커밋된 스킬, 레포가 정의한 MCP 서버는 프로젝트별 신뢰를 준 뒤에만 읽어요. 레포의 MCP 서버는 항목마다 따로 승인해야 하고, 항목이 바뀌면 승인이 풀려요. MCP 호출 중 서버가 읽기 전용이라고 표시하지 않은 건 채팅에서 확인을 받아요. 레포의 서브에이전트 정의는 내장 이름을 덮어쓸 수 없어요. 서브에이전트 스펙은 이걸 "repo ships `Explore.md`" 공격을 막으려는 것이라고 적어요.

### 확장은 세 층으로 붙어요

*[그림] 확장이 붙는 층과 설치 경로예요. 그림: Fieldbook 직접 그림(thinkrail-extensions/SPEC.md, 설치 확장 스펙, 공식 확장 가이드를 읽고 그림)*

첫 층은 pi 자체예요. `~/.pi/agent`의 pi 패키지, 스킬, `mcp.json`을 그대로 읽고, Settings에서 npm·git·폴더로 pi 패키지를 사용자나 레포 단위로 설치해요. 레포 단위 패키지는 프로젝트를 신뢰한 뒤에 읽어요. 둘째 층은 번들 확장이에요. `pi-spec-graph`, `pi-thinkrail-workflow`, `pi-todos`는 늘 들어가고, `visualize`, `web-access` 같은 일곱 개는 Settings에서 하나씩 끌 수 있어요(`packages/server/src/extensions/registry.ts`).

셋째 층이 0.5.0에서 열린 설치형 ThinkRail 확장이에요. npm 패키지에 server 절반과 web 절반을 둬요. server 절반은 호스트 프로세스 안에서 돌며 에이전트 도구, 스킬, on/off 설정, 사람 답을 기다리는 도구를 더해요. web 절반은 미리 빌드한 ESM 파일로 그 도구 호출을 채팅 카드로 그려요. 공식 예제 Palette의 `package.json`은 이렇게 선언해요.

```
// extension-examples/palette/package.json 일부
"keywords": ["thinkrail-extension", …],
"thinkrail": {
  "api": "1.0",
  "server": "./server/index.ts",
  "web": "./dist/web.js",
  "styles": "./dist/web.css",
  "title": "Palette"
}
```

설치 목록은 `~/.thinkrail/extensions.json`이고, 호스트가 이 파일을 감시하다 `extensions/installs/<id>/`에 버전마다 따로 설치해요. 도구 이름이 겹치면 호스트 도구가 이겨요.

설치형 확장 스펙에는 보안 쪽 결정이 분명하게 적혀 있어요. "Installing is the consent." 설치하면 추가 확인 창도 격리도 없이 바로 로드돼요. server 절반은 어차피 무엇이든 실행할 수 있으니 확인 창을 하나 더 두는 건 보호가 아니라는 논리예요. 범위는 사용자 전역뿐이라 레포가 확장을 끌고 들어올 수는 없어요. 앱 안의 Browse는 npm에서 `thinkrail-extension` 키워드를 단 패키지를 자동으로 모은 목록이고, README도 "not reviewed"라고 적어요.

에이전트가 확장을 직접 만들 수도 있어요. 호스트 스킬 `making-thinkrail-extensions`를 따라 `~/thinkrail-extensions/<slug>/`에 확장을 쓰고 빌드한 뒤, `scripts/extensions.mjs add`로 `extensions.json`에 등록해요. 문서는 "The agent may install what it writes … with no confirmation click: the user asked for it"이라고 적어요.

### "쓸수록 나아진다"는 무엇을 말하나

출처부터 흥미로웠어요. 웹사이트 스펙(`apps/website/src/vibecoding/SPEC.md`)에 따르면 이 문구는 `/agentic-ide/` 페이지에서 기본 문구 "Vibe code without losing control." 대신 시험한 "positioning test"예요. 근거로 든 것은 living specs, reusable skills, upcoming extensions예요. 그 페이지의 데모 채팅은 이렇게 답해요. "Decisions land in living specs I check before touching code, and workflows I repeat become skills. Extensions are next."

코드에서 이 셋과 하나를 더 찾았어요.

- **살아 있는 스펙.** 매 턴 붙는 규칙과 brainstorming·amending-specs 스킬이 "고치기 전에 읽고, 바꾼 뒤 고친다"를 시켜요. 앞에서 본 대로 문장으로 시키는 것이지 강제는 아니에요.
- **다시 쓰는 스킬.** pi 스킬, 프로젝트 스킬, 번들 스킬을 읽고, 켜면 `~/.claude`, `~/.codex`, `~/.copilot`, `~/.gemini`, Claude Code 플러그인의 스킬까지 읽어요(기본값 꺼짐). 스킬이 많으면 목록을 맥락 창의 2%(4K~8K 토큰) 안으로 줄이고 나머지는 `skill_search`로 찾게 해요. 다른 에이전트 스킬을 들이자 한 컴퓨터가 요청마다 스킬 1,395개(약 165K 토큰)를 보냈던 일이 계기였대요. 다만 "반복한 워크플로가 스킬이 된다"를 자동으로 해 주는 장치는 찾지 못했어요(추정). 스킬 작성 스킬 `writing-workflow-skills`는 ThinkRail 레포 안에서만 동작하게 막혀 있어요.
- **확장.** 0.5.0부터 에이전트가 확장을 쓰고 설치할 수 있어요. 그런데 `/agentic-ide/` 페이지의 확장 카드는 아직 "coming soon"이에요. 시험용 문구가 README보다 늦게 따라온 것으로 보여요(추정).
- **Insights.** pi 세션 파일(`~/.pi/agent/sessions`)을 로컬에서 분석해 "로드된 적 없는 스킬", "계속 실패하는 명령" 같은 규칙 기반 발견을 보여 줘요. 네트워크도 LLM도 쓰지 않고, 고치는 건 사람 몫이에요("nothing is applied for you").

모델을 파인튜닝하거나 대화를 숨은 기억 저장소에 쌓는 장치는 없었어요. "feeding" 원칙대로 나아지는 건 전부 레포의 `SPEC.md`, 스킬 폴더, 확장 폴더, 설정 같은 파일이에요. 사람이 읽고 고칠 수 있는 대신, 얼마나 나아지는지는 모델이 규칙을 지키느냐에 달려 있어요. 위키의 [에이전트 메모리](../wiki/entities/agent-memory.md) 분류로 보면, 훅으로 대화를 자동 기록하는 agentmemory보다는 결정을 문서로 남기고 문서 검색으로 꺼내는 쪽에 가까워요.

### 로컬에 남는 것과 밖으로 나가는 것

README의 "Analytics & privacy"와 analytics·persistence·auth 모듈 스펙, 코드의 바깥 주소를 맞춰 봤어요. 먼저 로컬에 남는 것이에요.

| 위치 | 무엇 | 메모 |
| --- | --- | --- |
| `~/.thinkrail/` | 앱 상태(프로젝트·워크스페이스·채팅 목록, 터미널 기록, 환경 설정, 설치 ID), `worktrees/`, `chats/`, `extensions/`, 테마·폰트·언어 파일 | `THINKRAIL_DATA_DIR`로 옮겨요. 스펙에 따르면 새로 쓰는 JSON은 소유자만 읽게(0600) 저장해요. 셸 출력이 든 `terminals.json`도 여기 있어요 |
| `~/.thinkrail/logs/crash.log` | 치명적 오류의 오류 문구와 스택 | 흔한 자격 증명 형식을 가리고 64KiB까지. 전송하지 않지만 프로젝트 텍스트가 들어갈 수 있대요 |
| `~/.pi/agent/` | pi 설정, 모델 목록(`models.json`), `mcp.json`, 세션 파일 | pi CLI와 같이 써요. Insights가 여기 세션을 읽어요 |
| 레포 안 `SPEC.md`들 | 스펙 그래프 | 커밋돼요. 팀과 공유되는 부분이에요 |
| `<worktree>/.thinkrail/context/` | task-spec, 목업·보고서, 첨부 파일(파일당 100MB까지) | git에 안 들어가요. 워크스페이스를 지우면 같이 사라질 수 있어요(추정) |
| `~/thinkrail/`, `~/thinkrail-extensions/` | 새 프로젝트·클론의 기본 위치, 에이전트가 만든 확장 | 앞의 것은 Settings → Workspaces에서 바꿔요 |
| `~/.local/bin/thinkrail`, `~/.config/thinkrail/install.json` | CLI 설치 스크립트가 두는 것 | 셸 설정 파일(`~/.zshrc` 등)에 PATH 블록도 써요. `--no-modify-path`로 막아요 |

다음은 밖으로 나가는 것이에요. 모델 호출을 빼면 코드에 박힌 바깥 주소는 많지 않았어요.

| 어디로 | 무엇이 | 언제, 끌 수 있나 |
| --- | --- | --- |
| 고른 모델 제공자 | 프롬프트, 에이전트가 읽은 코드·파일, 이미지 첨부 | 대화할 때마다. pi 인증, JetBrains AI(`central` CLI), 사내 게이트웨이나 로컬 모델(OpenAI 호환) 중 골라요 |
| `eu.i.posthog.com` | 기본 이벤트(`app_installed`, `app_started`, `chat_started`, `message_sent`, `provider_login`, 제공자·모델·인증 방식 포함)와 오류 보고(오류 종류·코드, ThinkRail 코드 안 위치). 무작위 설치 ID에 묶여요 | 배포판에서 늘 켜져 있어요. README와 스펙에 끄는 설정이 없어요. `--no-analytics`와 `THINKRAIL_NO_ANALYTICS`는 추가 데이터만 꺼요 |
| `eu.i.posthog.com` | 추가 사용 데이터(실행 결과, 계획·리뷰·PR 동작 같은 정해진 값) | Settings → Privacy의 "Share additional usage data". 스펙에 따르면 첫 실행 창이 뜰 때 Done을 누르기 전부터 켜진 상태로 저장돼요 |
| `thinkrail.ai` | 추가 데이터가 켜져 있으면 설치와 웹사이트 방문을 잇는 블로그 열기 한 번(README), Browse를 열면 확장 목록 `catalog.json` | 앞의 것은 추가 데이터 설정을 따르고, 뒤의 것은 호스트 IP만 간대요 |
| `api.github.com`, `raw.githubusercontent.com` | 업데이트 확인(CLI·데스크톱 모두 6시간 주기), `thinkrail update` 때 설치 스크립트, 레포 스타 수 조회 | CLI는 설치 스크립트가 둔 위치의 배포판만 확인해요. 소스·개발 빌드는 확인하지 않아요 |
| 웹 | 에이전트의 `web_search`, `fetch_content`(번들 확장 web-access) | 에이전트가 부를 때. Jina Reader 같은 외부 추출 서비스는 `web-search.json`에서 켜야 써요. 확장을 꺼서 막아요 |
| `huggingface.co`, `central-cli.labs.jb.gg` | 음성 입력 모델(NVIDIA Nemotron), JetBrains AI용 `central` CLI | 사용자가 시작할 때만(문서) |

코드로 확인한 것도 두 가지 있어요. 분석 키는 소스에 비어 있어요(`packages/shared/src/version.ts`의 `posthogProjectKey = ""`). 릴리스 빌드에서만 GitHub Action이 키를 채워 넣어서, 소스로 빌드하면 아무것도 보내지 않아요. 그리고 키가 있어도 `CI`가 있거나 `NODE_ENV=test`이면 보내지 않아요(`analytics/mute.ts`). 사용자용으로 문서화된 끄기 방법은 아니에요.

다른 에이전트의 인증 파일도 읽어요. 첫 실행 때 "이미 로그인된 구독"을 추천하려고, auth 스펙에 따르면 Claude Code의 `~/.claude/.credentials.json`과 `~/.claude.json`(프로젝트별 기록이 있어 32MiB까지 읽음), Codex의 `~/.codex/auth.json`, Copilot·Kimi·Grok 설정 파일을 읽어요. 스펙은 "suggests, never borrows"라며, 값은 함수 밖으로 나가지 않고 OS 키체인은 건드리지 않는다고 적어요. 실제 로그인은 pi의 흐름으로 따로 해요.

## Plannotator·EGM·Claude Code와 견주면

Fieldbook에서 본 세 가지와 나란히 놓아 봤어요. Plannotator와 EGM 칸은 각 글에서 직접 돌려 본 결과이고, ThinkRail 칸은 이번에 문서와 코드로만 본 것이에요. Claude Code 칸은 위키의 [claude-code](../wiki/entities/claude-code.md) 노드에 모인 사실이에요.

|  | Plannotator | EGM | Claude Code | ThinkRail |
| --- | --- | --- | --- | --- |
| 무엇 | 계획·diff를 브라우저에서 주석 다는 리뷰 도구 | 명세 리뷰용 스킬·페르소나 묶음(마크다운만) | 호스트 코딩 에이전트 | pi를 품은 IDE |
| 계획·설계가 사는 곳 | Claude Code 플랜 모드의 계획(훅 입력 `tool_input.plan`) | 설계 문서(`design_draft.md` 등) | 플랜 모드, `CLAUDE.md` | task-spec(`.thinkrail/context/`)에서 스펙 트리로 |
| 사람 승인을 거는 곳 | `PermissionRequest` 훅이 결정 JSON을 돌려줘서 막음 | 사람이 트레이드오프를 정하고 승인(스킬 지시) | 훅, 권한 모드 | 스킬 문장과 매 턴 규칙. 막는 훅은 문서에 없음 |
| 리뷰어 | 사람 | 대화 없는 새 서브에이전트(Claude 어댑터 `omitClaudeMd: true`) | 서브에이전트 | 사람의 diff 코멘트, 그리고 계획 단계마다 독립 리뷰어 서브에이전트(기본 꺼짐) |
| 끝난 뒤 남는 것 | 사람이 본 계획 전문이 결정 JSON(`updatedInput.plan`)에 실려 에이전트로 돌아감 | 설계 문서, drift-report로 코드와 비교(문서) | 세션 파일 | 고친 스펙, done이 된 task-spec |

**Plannotator와는 게이트의 위치가 달라요.** Plannotator는 Claude Code가 플랜 모드를 나가려는 순간 `PermissionRequest` 훅으로 붙잡아요. 그 글에서 훅 결정 JSON을 직접 확인했어요. ThinkRail은 같은 약속을 스킬 문장으로 해요. diff 줄에 코멘트를 달아 에이전트에게 구조화된 맥락으로 보내는 기능은 둘이 비슷하고, ThinkRail에서는 IDE 안의 Review 탭이에요. ThinkRail은 Claude Code의 플랜 모드를 쓰지 않으니 Plannotator를 그대로 붙일 자리는 없어요(추정).

**EGM과는 리뷰어에게 무엇을 보여 주느냐가 달라요.** EGM의 Goldfish는 설계를 쓴 대화를 모르는 리뷰어예요. Claude 어댑터는 `CLAUDE.md`까지 빼요. ThinkRail의 계획 단계 리뷰어(`agentReviewEnabled`, 기본 꺼짐)도 일한 에이전트와 분리된 서브에이전트지만, 일부러 `contextFiles: true`와 spec 도구를 줘서 레포 지침과 스펙의 불변식에 비춰 검사하게 해요. 답은 JSON 판정이고, 형식이 틀리면 승인이 아니라 실패로 처리해요("Model output is untrusted"). ThinkRail의 일반 서브에이전트는 반대로 기본이 좁아요. 부모 대화를 물려받지 않고, 프로젝트 지침(`AGENTS.md`)은 정의에서 켤 때만 받아요. EGM 글에서 Claude Code general-purpose 서브에이전트가 부모 대화는 몰랐지만 `CLAUDE.md`는 받았던 것과 비교해 볼 만해요(ThinkRail 쪽은 확인 안 함). 또 EGM의 `egm-draft`는 섹션마다 사람 확인을 받는다고 문서에 적혀 있는데, ThinkRail은 설계를 한꺼번에 승인하는 것을 알려진 한계로 적어 뒀어요.

**Claude Code와는 엔진을 섞지 않아요.** ThinkRail은 Claude Code를 띄우지 않고 `claude-agent-sdk`도 쓰지 않아요. Claude 모델은 pi의 제공자로 써요(README 그림의 모델 선택기에 Claude Sonnet 4.5가 보여요). 닿는 곳은 여럿이에요. 켜면 `~/.claude`와 Claude Code 플러그인의 스킬을 읽고, 첫 실행에서 Claude Code 인증 파일로 로그인 여부를 짐작해요. 스킬 목록 예산과 압축 뒤 스킬 다시 붙이기(`skillCarryover`)는 Claude Code를 본떴다고 적혀 있어요. Codex도 같아요. `~/.codex` 스킬과 `~/.codex/auth.json`을 읽고, 2% 예산은 Codex를 참고했대요.

(아이디어) 셋을 섞는다면 ThinkRail의 brainstorming 7단계 직전에 task-spec을 EGM Goldfish에게 한 번 보여 주는 게 자연스러워 보여요. task-spec은 파일이라 넘기기 쉽고, EGM은 리뷰어를 마크다운 지시로만 띄우니 pi에서도 흉내 낼 수 있을 거예요. 해 보지 않았어요.

## 읽어 보니

### 좋았던 점

- 스펙 규칙이 작고 옮기기 쉬워요. frontmatter 필드 몇 개와 타입 다섯 개뿐이에요. `pi-spec-graph`는 ThinkRail에 의존하지 않아서 일반 pi에서도 돌고, 블로그는 `AGENTS.md`에 섹션 하나 넣는 것부터 시작하라고 해요.
- 프로젝트 문서가 자기 약점을 숨기지 않아요. 스킬 표의 "unverified by use", 보류한 규칙 14, Outputs가 모델이 도구를 부르는 데 달렸다는 한계를 그대로 적어요.
- worktree 만들기와 레포가 끌고 들어오는 것(`.pi`, 스킬, MCP 서버, 서브에이전트 정의)의 신뢰 단계가 이유와 함께 꼼꼼히 적혀 있어요.

### 아쉬웠던 점

- "설계 승인 전 구현 금지"와 "작업 뒤 스펙 고치기"가 스킬 문장이에요. 막는 장치가 없으니 스펙이 코드와 어긋나지 않는다는 보장도 모델의 성실함에 달려 있어요.
- 배포판은 기본 이벤트와 오류 보고를 늘 보내고, 이걸 끄는 설정이 없어요. 추가 데이터는 첫 실행 창에서 기본으로 켜져요.
- 설치형 확장은 격리도 리뷰도 없어요. 에이전트가 만든 확장은 클릭 없이 로드되고, Browse 목록은 자동 등재예요.
- 워크스페이스 격리는 폴더·브랜치 수준이에요. 에이전트가 워크스페이스를 만드는 데 개수 제한도 확인도 없어요.
- 스펙 검색이 단어 기반이에요. 한국어 스펙이라면 검색 품질을 따로 봐야 해요(추정). ThinkRail 자신의 스펙도 "lean"이라는 말과 달리 큰 편이에요.
- CLI 바이너리가 커요. v0.5.0 `thinkrail-darwin-arm64`가 235,276,352바이트, 데스크톱 DMG(arm64)가 66,522,309바이트예요(GitHub API의 릴리스 자산 크기).

> **주의: 설치 전에 기본값 세 가지를 알고 시작하세요**
>
> 배포판은 첫 실행부터 기본 사용 이벤트와 오류 보고를 PostHog EU로 보내요. 프롬프트·코드·파일은 넣지 않는다고 README가 밝히지만 끄는 설정은 없고, `--no-analytics`는 추가 데이터만 꺼요. 확장은 설치가 곧 동의라 server 절반이 이 컴퓨터에서 바로 돌아요. 목록은 리뷰되지 않아요. 설치 스크립트를 `curl … | bash`로 돌리면 셸 설정 파일에 PATH 블록을 쓰니, 받아서 읽어 본 뒤 `--no-modify-path`를 붙이세요.

## 어디에 써먹을 수 있을까

모두 해 보지 않은 아이디어예요.

### 현대화 레포에 스펙 그래프 규칙만 들여오기

ThinkRail을 설치하지 않아도 규칙은 가져올 수 있어요. 레거시 이관 레포의 `AGENTS.md`에 블로그가 제안한 SDD 섹션을 넣고, 화면 하나마다 `submodule-design` 스펙을 둬요. 권한, 서버 검증, 상태 복원 같은 as-is의 숨은 결정을 그 스펙의 "결정" 섹션에 적고, 이관 작업마다 task-spec을 열어 끝나면 `done`으로 닫아요. Claude Code에는 `spec_*` 도구가 없으니 규칙과 파일 모양만 빌려 오는 셈이고, 끊긴 링크·중복 id 검사는 작은 스크립트로 대신할 수 있을 거예요.

### 화면 이관을 워크스페이스로 나눠 나란히 돌리기

주문 목록, 주문 상세, 엑셀 내려받기를 워크스페이스 셋으로 나눠 에이전트 셋에게 맡기는 그림이에요. 각자 브랜치와 폴더가 있으니 서로의 미완성 코드를 밟지 않아요. 다만 격리가 폴더 수준이라, 공용 디자인 토큰처럼 여러 화면이 같이 고치는 파일은 병합 때 충돌을 각오해야 해요.

### PR 리뷰 스킬의 단계를 참고하기

`reviewing-a-pr`는 intake → measuring → mapping → hunting → challenging → assessing → brief → posting 순서로 형제 문서를 나눠 둬요. 지적마다 재현하거나 반박해 보고 살아남은 것만 요약에 올리며, GitHub 리뷰는 사람이 확인한 뒤에만 `gh`로 올려요. 팀 리뷰 스킬을 짤 때 단계 나누기 예시로 볼 만해요.

## 마치며

ThinkRail의 "쓸수록 나아진다"는 마법 같은 학습이 아니었어요. 결정을 코드 옆 `SPEC.md`에 적게 하고, 일하는 방식을 스킬과 확장 파일로 남기게 하는 규칙이었어요. 남는 게 전부 사람이 읽고 고칠 수 있는 파일이라 오히려 좋다고 느꼈어요. 대신 규칙을 지키게 하는 힘이 프롬프트뿐이라는 점, 배포판의 기본 통계와 리뷰 없는 확장은 알고 쓰는 게 좋아요.

pi를 이미 쓰고 있거나, 에이전트 여러 개를 워크트리로 나눠 돌리면서 설계 결정을 남기고 싶은 사람에게 권해요. Claude Code를 주로 쓴다면 앱보다 스펙 그래프 규칙과 brainstorming 스킬의 흐름을 먼저 빌려 오는 편이 가벼워요. 시작한다면 문서 기준으로 이 정도예요. 이번에는 실행하지 않았어요.

```
# 문서 기준 명령, 실행하지 않았어요
curl -fsSL https://raw.githubusercontent.com/JetBrains/thinkrail/main/install.sh -o install.sh
less install.sh                      # 먼저 읽기: ~/.local/bin, ~/.config/thinkrail, 셸 rc 파일
bash install.sh --no-modify-path     # PATH 줄을 쓰지 않음
THINKRAIL_DATA_DIR=~/thinkrail-data ~/.local/bin/thinkrail --no-analytics ~/code/my-repo   # 추가 데이터만 끔
```

## 부록: 확인 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB. Orca 안의 Claude Code 에이전트(Opus 5.5)가 파일을 읽고 셌어요. ThinkRail은 설치·실행하지 않았어요 |
| 설치·첫 실행까지 | 실행하지 않음. 얕은 클론 3.68초 |
| 필요한 것(문서) | macOS 14+, `git`, 모델 제공자(pi 인증·JetBrains AI·OpenAI 호환 서버 중 하나). 개발은 Bun 1.4.4, Node 22.23.4 이상 |
| 라이선스 · 스타 | Apache-2.0 · ★ 8,516, 포크 545 (2026-12-01). 레포 생성 2026-07-08, 안정판 v0.5.0(2026-11-27), 최신 나이틀리 v0.6.0-nightly.3(2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/thinkrail` (74MB, `.git` 24MB, depth 1, 9970369) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/thinkrail` (로그 6개, 그림 HTML 3개, 이미지 5장) |
| 폴더 밖에 남은 것 | 없음. 그림 캡처에 쓴 uv·Playwright 캐시뿐이에요. 서버나 브라우저 창은 띄우지 않았어요 |
| 이미지 출처 | `00-official-workbench-light.png`, `01-official-specs-light.png`: [공식 README 이미지](https://github.com/JetBrains/thinkrail/tree/9970369bc1b09b15897440dcf30b2ecf361c88d5/.github/readme-assets)(`.github/readme-assets/`, 라이트 버전, 레포 라이선스 Apache-2.0). `02-spec-task-code.png`, `03-workspaces.png`, `04-extensions.png`: 직접 그린 그림(문서·스펙을 읽고 HTML로 그려 headless로 캡처). 레포 안 블로그 스크린샷은 거의 다크 테마라 쓰지 않았어요. 목록은 `work/thinkrail/image-sources.txt` |
| 주로 읽은 파일 | `README.md`, `goal-and-requirements.md`, `architecture.md`, `packages/spec-graph/`(SPEC.md, core/SPEC.md, skills, index.ts), `packages/pi-thinkrail-workflow/`(SPEC.md, skills/), `packages/server/src/workspaces/SPEC.md`, `agent/SPEC.md`, `analytics/SPEC.md`, `auth/SPEC.md`, `extensions/installed/SPEC.md`, `host/planReview.SPEC.md`, `thinkrail-extensions/SPEC.md`, `packages/pi-subagents/SPEC.md`, `apps/cli/SPEC.md`, `apps/website/content/blog/*`, `apps/website/content/docs/build-an-extension`, `install.sh` |

```
W=~/Desktop/Dev/OSS/work/thinkrail; R=~/Desktop/Dev/OSS/repos/thinkrail
git clone --depth 1 https://github.com/JetBrains/thinkrail.git $R          # logs/03-clone.txt
gh api repos/JetBrains/thinkrail; gh api repos/JetBrains/thinkrail/releases  # logs/01-gh-repo.txt, 02-releases.txt
find/grep/wc로 SPEC.md 세기, task-spec 확인                                  # logs/04-specs.txt
grep -rEo "https?://…"로 바깥 주소 찾기, version.ts·mute.ts·기본값 확인        # logs/05-outbound.txt
install.sh 옵션·rc 파일, 설치 확장 저장 위치 확인                             # logs/06-install-and-extensions.txt
cp $R/.github/readme-assets/{workbench,specs}-light.png $W/shots/           # 공식 이미지 2장
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/diagrams/<그림>.html $W/shots/<그림>.png --width 1264 --selector .fig
```
