---
name: spec-driven-development
description: 스펙 주도 개발(spec-driven development, SDD). 코드를 바꾸기 전에 의도·설계를 문서(스펙, 명세, 계획)로 먼저 쓰고 사람이나 맥락 없는 리뷰어가 확인한 뒤 구현하며, 결정을 그 문서에 남기는 방식. 위키에서는 ThinkRail(코드 옆 SPEC.md 그래프), Elephant-Goldfish Model(구현 전 명세를 맥락 없는 리뷰어가 검토), Plannotator(계획을 훅으로 막고 사람이 승인)가 같은 자리를 다르게 채운다. 게이트를 어디에 두는지(스킬 문장, 훅, 리뷰 루프)와 레거시 이관에 빌려 올 규칙을 볼 때 읽는다. 2026-12-04 스킬 묶음 셋(Superpowers `<HARD-GATE>`, addyosmani spec-driven-development "STOP YOUR TURN IMMEDIATELY", mattpocock-skills grill-me → to-spec → to-tickets)이 같은 자리를 스킬 문장과 대화로 채운 실행 결과와 비용도 있다.
aliases: ["spec-driven development", "SDD", "스펙 주도 개발", "명세 주도 개발", "spec-first", "스펙 먼저", "설계 승인", "plan review", "명세 리뷰", "계획 리뷰", "spec review"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [AI, 에이전트, 플랜 리뷰, 코드 리뷰, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-thinkrail, 2026-12-01-elephant-goldfish-model, 2026-12-01-plannotator, 2026-12-01-truss, 2026-12-04-superpowers, 2026-12-04-addyosmani-agent-skills, 2026-12-04-mattpocock-skills]
---

## Current picture

- 세 원문이 "코드 전에 설계를 사람이 확인한다"를 서로 다른 자리에서 다룬다. [[plannotator]]는 Claude Code가 플랜 모드를 나가려는 순간 `PermissionRequest` 훅으로 붙잡고(직접 해 봄), [[elephant-goldfish-model]]은 명세를 대화를 모르는 Goldfish 서브에이전트에게 리뷰시키며(부분 실행), [[thinkrail]]은 brainstorming 스킬 문장과 매 턴 규칙으로 설계 승인을 요구한다(문서·코드로만). [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- ThinkRail은 스펙을 진실로 둔다: 매 턴 시스템 프롬프트에 `<pi-spec-graph>` 규칙 "Specs are this project's ground truth."가 붙고, 스펙은 frontmatter에 `id`·`type`·`title`이 있는 코드 옆 마크다운(`SPEC.md`)이다. 타입 다섯(`goal-and-requirements`, `architecture-design`, `module-design`, `submodule-design`, `task-spec`). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 게이트의 강도가 다르다. Plannotator는 훅 결정 JSON(`behavior: "deny"`)으로 실제로 막았고, ThinkRail 문서는 "No runtime machinery — the system is skills-only"라 막는 훅이 없고 모델이 스킬을 따르느냐에 달린다. [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 결과: EGM 리뷰 루프는 합성 명세 40행에서 일부러 남긴 빈틈 3개를 1라운드에서 모두 짚었고, 2라운드는 1라운드 수정이 들인 오류를 찾았다(명세 40행 → 91행). ThinkRail의 두 단계 인터뷰와 스펙 자동 고치기는 문서 스스로 "unverified by use"라 적는다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 시작하는 법: ThinkRail 공식 블로그는 `AGENTS.md`에 SDD 섹션 하나를 넣는 것부터 시작하라고 한다. `pi-spec-graph`는 ThinkRail 없이 일반 pi에서도 돈다(문서). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 2026-12-04 스킬 묶음 셋은 게이트를 훅 없이 스킬 문장과 대화로 둔다. 하위 세션 흉내로 돌려 보니 게이트는 지켜졌다: [[addyosmani-agent-skills]] `/spec-driven-development`는 코드 없이 SPEC.md(130줄, 질문 5개)를 쓰고 멈췄고, [[superpowers]]는 코드 전에 세 번 멈춰 설계 54줄·계획 87줄을 썼으며, [[mattpocock-skills]] `/grill-me` → `/to-spec` → `/to-tickets`는 질문 24개 → 스펙 144줄 → 티켓 4개를 확인을 받으며 냈다. 대가는 시간이다: `/spec` 누적 380.9초, Superpowers 673.7초(기준선 과제 1은 28.6초). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

다른 섹션: Where the gate sits, Spec documents, Reviewers, Legacy modernization, Related.

## Where the gate sits

| 도구 | 확인 시점 | 막는 장치 | 해 본 정도 | 원문 |
| --- | --- | --- | --- | --- |
| [[plannotator]] | 플랜 모드를 나갈 때 | Claude Code `PermissionRequest` 훅 결정 JSON | 직접 해 봄(훅 입력을 stdin으로) | 2026-12-01-plannotator |
| [[elephant-goldfish-model]] | 구현 전 명세 | 리뷰 루프(사람이 지적을 고름), 강제 장치 없음 | 부분 실행(Goldfish 2명 × 2라운드) | 2026-12-01-elephant-goldfish-model |
| [[thinkrail]] | brainstorming 설계 승인 | 스킬 문장 "Do not implement until the design is accepted", 훅 없음 | 문서·코드로만 | 2026-12-01-thinkrail |
| [[superpowers]] | brainstorming 설계 문서 승인 전 | 스킬 문장 `<HARD-GATE>`, 훅은 규칙 주입만 | 직접 해 봄(하위 세션 흉내 1회) | 2026-12-04-superpowers |
| [[addyosmani-agent-skills]] `spec-driven-development` | 스펙 저장 직후 | 스킬 문장 "STOP YOUR TURN IMMEDIATELY", 훅 없음 | 직접 해 봄(하위 세션 흉내 1회) | 2026-12-04-addyosmani-agent-skills |
| [[mattpocock-skills]] `/grill-me` → `/to-spec` → `/to-tickets` | 질문 라운드마다, seam 확인 뒤, 쪼갠 안 확인 뒤 | 스킬 문장(사용자가 확인하기 전에는 행동하지 않음), 훅 없음 | 직접 해 봄(한 세션, 로컬 마크다운 트래커) | 2026-12-04-mattpocock-skills |

- ThinkRail은 설계를 섹션별이 아니라 한꺼번에 승인하는 것을 알려진 한계로 적고, EGM `egm-draft`는 문서상 섹션마다 사람 확인을 받는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- diff 줄 코멘트를 구조화해 에이전트에게 보내는 기능은 Plannotator와 ThinkRail Review 탭이 비슷하다. ThinkRail은 Claude Code 플랜 모드를 쓰지 않아 Plannotator를 그대로 붙일 자리는 없다(원문 추정). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- addyosmani 게이트는 지켜졌다: `/spec-driven-development` + 기간 필터 과제에서 세션은 코드 없이 SPEC.md(130줄, 여섯 영역 + Success Criteria 11개 + Out of Scope (Deferred) + Open Questions 5개)를 쓰고 멈췄다. 승인 뒤 `tasks/plan.md`(`Source spec: SPEC.md`), `tasks/todo.md`를 만들고 `node --test` 13개를 먼저 썼다. 계획·작업 목록 검토는 한 번에 승인해 단계마다 멈추는 원래 흐름의 비용은 모른다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- Superpowers는 게이트를 스킬 문장(`<HARD-GATE>` 설계 문서 승인 전 구현 금지)과 대화로 둔다. 짧은 설계 → 계획(Global Constraints·Review Focus) → 실행 중 Ruling 원장. [[plannotator]](훅으로 막고 사람이 주석), [[elephant-goldfish-model]](맥락 없는 리뷰어)과 같은 자리를 다르게 채운다. 계획 실행 단계는 막혀도 묻지 않고 Ruling으로 진행하게 쓰여 있다([[cautions-low-2]] 348번). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Spec documents

- ThinkRail `brainstorming`: 스펙 찾기(`spec_search`, `spec_graph`) → `.thinkrail/context/TASK-<slug>.md` task-spec 열기 → 제품·기술 인터뷰 → 설계 승인 → 구현 → `amending-specs.md`(목표 → 아키텍처 → 모듈 순으로 스펙 고치기, `spec_validate`) → task-spec `status: done`. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- `amending-specs.md`는 수정 목록 승인을 따로 받지 않고 고친다. done task-spec은 검색에서 빠지고 Artifacts에 남는다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 스펙 크기: 스킬은 "Keep specs lean"이라 하지만 ThinkRail 레포의 `SPEC.md` 중앙값은 13,607바이트, 최대 328,274바이트다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 승인한 계획은 그대로 에이전트에게 돌아간다: Plannotator 승인 결정에는 사람이 본 계획 전문(`updatedInput.plan`)이 실린다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- [[superpowers]]: 설계 `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`, 계획 `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`(머리에 Global Constraints와 Review Focus: 스펙이 말하지 않지만 사람을 물 만한 입력 5가지와 그 테스트), 실행 원장 `.superpowers/sdd/<plan>/progress.md`의 `Ruling: <결정> — <이유> — <틀리면 비용>`. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[addyosmani-agent-skills]] 스펙 형식: 버전 붙은 제목(`# Spec: … — V1`), 목표·명령·구조·코드 스타일·테스트·경계 여섯 영역, 경계 3단(Always / Ask first / Never), 출시 뒤 변경은 원본을 고치지 않고 delta spec `SPEC-<change>.md`(`Status: proposed` → `implemented`). 여러 기능이 섞인 요청은 먼저 capability map(`spec/capability-map.md`). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[mattpocock-skills]]: `/grill-me`는 결정 트리의 질문을 라운드마다 번호·추천 답과 함께 묻고(24개, 3라운드), `/to-spec`은 seam 1개를 확인받은 뒤 스펙(사용자 스토리 32개, 파일 경로·코드 없음)을, `/to-tickets`는 쪼갠 안을 확인받은 뒤 blocking edge가 적힌 티켓 4개를 로컬 마크다운 트래커(`.scratch/<feature>/`)에 썼다. GitHub·GitLab 트래커를 고르면 실제 저장소에 이슈를 올린다([[cautions-medium-2]] 133번). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 비용: 같은 과제 1을 스펙 없이 한 기준선은 28.6초·11줄, addyosmani `/spec`은 누적 380.9초·앱 32줄 + 테스트 75줄 + 문서 249줄, 토큰 121,551. Superpowers는 673.7초에 설계 54줄·계획 87줄·테스트 9개. mattpocock 흐름(다른 기능)은 약 794초에 마지막 컨텍스트 111,632토큰. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]

## Reviewers

- EGM Goldfish는 설계를 쓴 대화를 모르는 리뷰어이고, 플러그인 어댑터는 `CLAUDE.md`까지 뺀다(`omitClaudeMd: true`, 문서). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- ThinkRail 계획 단계 리뷰어(`agentReviewEnabled`, 기본 꺼짐)는 분리된 서브에이전트지만 일부러 `contextFiles: true`와 spec 도구를 받아 레포 지침과 스펙 불변식에 비춰 본다. 답은 JSON 판정이고 형식이 틀리면 실패로 처리한다("Model output is untrusted"). [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) ThinkRail brainstorming의 설계 승인 직전에 task-spec을 EGM Goldfish에게 한 번 보여 준다. 해 보지 않았다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 함수 단위로 "스펙"을 계약(requires·ensures·effects·terminates)으로 적고 빌드 때 증명하는 쪽은 [[truss]]이고, 약한 계약은 틀린 구현도 통과시키므로 사람은 구현보다 계약을 리뷰한다. 리뷰 관점은 [[code-review]]의 Reviewing specs and contracts에 있다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- [[superpowers]] brainstorming은 프로젝트 크기의 일이면 builder check(맥락 없는 하위 에이전트가 설계를 읽고 질문)를 하고, 계획 실행 끝에는 가장 강한 모델의 최종 리뷰어를 띄운다(이번에 opus, Minor 6건). [source: 2026-12-04-superpowers | as-of: 2026-12-04]

## Legacy modernization

- (아이디어) ThinkRail을 설치하지 않고 규칙만 빌린다: 이관 레포 `AGENTS.md`에 SDD 섹션, 화면마다 `submodule-design` 스펙에 as-is 숨은 결정(권한, 서버 검증, 상태 복원), 이관 작업마다 task-spec을 열어 `done`으로 닫기. 끊긴 링크·중복 id 검사는 작은 스크립트로. 해 보지 않았다. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 해 본 것: as-is JSP를 `GoldfishContext`로 넘긴 EGM 리뷰가 "as-is와 같게"에 묻힌 엑셀 권한, 서버 기간 검증, 세션 상태 복원 빈틈을 짚었다. [[legacy-modernization]] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 해 본 것: addyosmani `/spec` 세션의 질문 5개 가운데 둘이 예제 README의 "레거시 주문관리 화면을 React로 옮기는 중"을 보고 레거시의 [조회] 버튼 방식과 기본 기간("최근 1개월")을 물었다. 스펙 단계 질문이 as-is 동작을 끌어낸 사례다. [[legacy-modernization]] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Related

- [[thinkrail]] — 코드 옆 SPEC.md 스펙 그래프와 brainstorming 워크플로(문서·코드로만).
- [[elephant-goldfish-model]] — 구현 전 명세를 맥락 없는 서브에이전트가 리뷰.
- [[plannotator]] — 계획을 훅으로 막고 사람이 줄 단위로 리뷰.
- [[pi-coding-agent]] — `pi-spec-graph`가 도는 엔진.
- [[agents-md]] — SDD 섹션을 넣는 지침 파일.
- [[agent-memory]] — 결정을 숨은 기억 대신 레포 문서로 남기는 방식.
- [[code-review]], [[truss]] — 구현보다 명세·계약을 먼저 리뷰.
- [[legacy-modernization]] — as-is 숨은 결정을 화면 스펙으로.
- [[superpowers]] — `<HARD-GATE>` 설계 승인, 계획 문서, Ruling 원장, 최종 리뷰어.
- [[addyosmani-agent-skills]] — 스펙 저장 뒤 멈추는 `spec-driven-development`, delta spec, capability map.
- [[mattpocock-skills]] — `/grill-me` → `/to-spec` → `/to-tickets`, 로컬·GitHub 트래커.
