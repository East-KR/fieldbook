---
name: dev-workflow
description: 에이전트와 함께 개발 절차(스펙·계획·TDD·디버깅·검증)를 짤 때 무엇을 기본으로 두고 어떤 스킬·플러그인을 얹을지 고를 때 읽는다. 같은 실험대에서 잰 "덜 짜게 / 빠뜨리지 말게 / 과정을 늘리게" 비교가 핵심 근거다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-ponytail, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-superpowers, 2026-12-04-mattpocock-skills, 2026-12-04-claude-plugins-official, 2026-12-04-gstack, 2026-12-01-plannotator, 2026-12-01-elephant-goldfish-model, 2026-12-01-thinkrail, 2026-12-01-truss, 2026-12-01-fast-anything, 2026-12-01-ecc, 2026-12-01-open-code-review, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-shadcn-skills, 2026-12-01-agency-agents, 2026-12-02-orca-herdr, 2026-12-01-openagents, 2026-12-01-paperclip, 2026-12-01-qmd, 2026-12-01-agentmemory, 2026-12-01-bifrost, 2026-12-01-mastra, 2026-12-01-page-agent, 2026-12-01-promptfoo, 2026-12-01-pipelock, 2026-12-04-antfu-skills, 2026-12-04-planning-with-files, 2026-12-04-i-have-adhd, 2026-12-04-caveman, 2026-12-04-skills-cli, 2026-12-04-vitest, 2026-12-04-playwright-test, 2026-12-04-msw, 2026-12-04-beads, 2026-12-04-claude-mem, 2026-12-04-mempalace, 2026-12-04-deja-vu, 2026-12-04-ai-memory, 2026-12-04-engram]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 기본값은 스킬 묶음이 아니라 호스트의 계획 모드, 프로젝트 지침 파일, 프로젝트 테스트 러너, CI다(아래 주류 기본값). 같은 실험대에서 스킬 없는 기준선도 과제 1을 28.6초·추가 11줄로 끝냈고, 모든 세션이 같은 구현(사내 `Input`의 `type="date"`, 네이티브 `<dialog>`, 새 의존성 0)을 골랐다(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 스킬이 바꾸는 것은 방향이다: 덜 짜게([[ponytail]] 33줄, [[karpathy-skills]] 50줄), 빠뜨리지 말게([[addyosmani-agent-skills]] 138줄), 과정을 늘리게([[superpowers]] 673.7초, addyosmani `/spec` 380.9초, [[claude-plugins-official]] `/feature-dev` 342.6초). 기준선은 63줄이다. 문제에 맞는 방향 하나만 고른다(각 1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 요청이 분명한 작은 일에 과정형 스킬은 비싸기만 했고(superpowers 시간 23.6배, 동작은 기준선과 같음), 요구가 흐린 일에서는 묻기·스펙이 값을 했다([[mattpocock-skills]] `/grill-me` 질문 24개, [[elephant-goldfish-model]]이 심은 빈틈 3/3)(각 1회). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 스킬 문장 게이트는 하위 세션 흉내에서 지켜졌지만 모델이 따르느냐에 달렸고, 계획을 실제로 막은 것은 [[plannotator]] 훅뿐이었다(1회). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 가장 큰 주의점: 설치 경로가 결과를 바꾸고(skills CLI로 스킬만 복사하면 훅·명령·부트스트랩이 빠짐), 묻지 않고 홈 설정·전역 패키지를 건드리는 설치가 있다([[gstack]] `./setup`, plannotator 설치 스크립트). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 가장 큰 빈칸: 모든 비교가 과제당 1회의 하위 세션 흉내이고(훅은 돌지 않음), 주류 기본값 가운데 "프로젝트 테스트 러너"만 같은 실험대에서 재 봤다(테스트 작성 과제, [[vitest]] 세 세션·[[playwright-test]] 두 세션, 각 1회). 계획 모드·지침 파일만 둔 세션의 비교는 여전히 없다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 여러 세션에 걸친 일을 실제로 끊어 이어 하기를 잰 것은 [[planning-with-files]] 하나다: 남은 일은 계획 파일 없이도 코드로 찾았고(113.5초), 스킬 쪽(194.8초)만 앞 세션의 결정을 살렸다(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 호스트 에이전트의 계획 모드(Claude Code plan mode, 다른 에이전트의 계획·승인 단계) — 코드 전에 계획을 받고 사람이 승인한다. 따로 깔 것이 없어 먼저 쓴다. [[claude-code]] 자체는 Fieldbook이 평가하지 않았고, 계획 모드에 붙이는 훅 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 프로젝트 지침 파일(AGENTS.md, CLAUDE.md, [[agents-md]]) — 빌드·테스트 명령, 사내 컴포넌트, 금지 사항, 답장 언어를 적는다. 늘 켜 둘 규칙은 스킬보다 여기가 먼저다. Fieldbook 결과는 아래 [[karpathy-skills]] 줄(규칙 파일 한 장의 효과). [일반 지식 | as-of: 2026-12-04]
- 프로젝트 테스트 러너로 TDD(Vitest, Jest, `node:test`, pytest 등) — 요청에 "실패하는 테스트 먼저"를 적고 에이전트가 테스트를 직접 돌리게 한다. 러너는 프로젝트에 이미 있는 것을 쓴다. Fieldbook 실측([[vitest]], 세 세션 각 1회): 스킬 없는 세션이 "Vitest로" 한 줄에 의존성을 정확한 버전으로 넣고 로직을 순수 함수로 빼고 빨간 테스트를 버그로 보고했다(테스트를 버그 동작에 맞추지 않음). [[playwright-test]] 한 줄 요청 E2E 테스트도 회귀 4/4였다(1회). "실패하는 테스트 먼저" 흐름 자체와 Jest·`node:test`·pytest는 Fieldbook 미검증. [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- CI와 로컬 훅(린트·타입 검사·테스트, pre-commit 훅) — 에이전트가 "됐다"고 해도 같은 검사를 기계가 다시 돌린다. 검증의 바닥이다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 이슈 → 브랜치(또는 git worktree) → 작은 PR 흐름 — 스펙은 이슈나 저장소의 설계 문서·ADR에 두고 PR이 그것을 가리킨다. 개념 정리는 [[spec-driven-development]]. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 디버깅은 재현 → 실패하는 테스트 → 수정 → 회귀 테스트 순서와 디버거·로그·`git bisect` — 스킬 없이도 요청에 이 순서를 적으면 된다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 늘 켜 둘 규칙 한 장으로 요청 밖 기능·새 패키지를 줄일 때 → [[karpathy-skills]] `CLAUDE.md`: 추가 50줄(기준선 63), 모호한 "엑셀로 내려받기" 요청에서 새 패키지 없이 BOM CSV를 만들고 가정 셋을 확인받았다(규칙 없는 세션은 xlsx 패키지로 JS 222.58 → 293.72 kB). 구현 전 질문은 0회. 설치 2초, install_risk low, 근거 one-run(1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 사내 컴포넌트가 있는 FE 레포에서 코드를 가장 덜 쓰게 할 때 → [[ponytail]]: 추가 33줄, 선택은 기준선과 같고 빠진 포커스 처리도 그대로 남았다. 테스트 요구는 러너가 없다며 건너뛰었다. install_risk medium(플러그인 훅이 `~/.claude`에 씀, 규칙만이면 `AGENTS.md` 복사), 근거 one-run(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- FE 화면에서 오류 문구·빈 상태·aria·포커스를 빠뜨리지 않게 할 때 → [[addyosmani-agent-skills]]에서 필요한 스킬만: 기준선이 놓친 취소 뒤 포커스를 넣었고 대가는 추가 138줄, 토큰 1.7배였다. 26개를 다 깔면 TDD 스킬과 테스트 러너 설치 금지 지시가 부딪혀 테스트를 쓰지 않았다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 요구가 흐린 기능을 코드 전에 스펙 파일에서 멈출 때 → addyosmani `/spec-driven-development`: SPEC.md 130줄·질문 5개에서 멈추고 승인 뒤 `node:test` 13개를 먼저 썼다(380.9초·121,551토큰). 문서 없이 대화 안에서 질문·설계안만 받으려면 [[claude-plugins-official]] `/feature-dev`(질문 10개 → 설계안 3 → 리뷰 3, 342.6초·96,239토큰)이고 탐색·설계 에이전트는 작은 프로젝트라며 건너뛰었다(각 1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 크고 흐린 기능에 질문·설계·계획·테스트 먼저를 끝까지 강제할 때 → [[superpowers]]: 코드 전에 세 번 멈추고 설계 54줄·계획 87줄·테스트 9개를 썼다(673.7초, 리뷰어 87,969토큰 별도). 버그 수정에서는 실패를 먼저 확인한 회귀 테스트를 남겼다(135.7초 대 스킬 없음 53.0초, vitest·jsdom 추가). install_risk medium, 근거 one-run(1회). [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 사람이 직접 불러 질문·스펙·티켓을 받을 때 → [[mattpocock-skills]] `/grill-me` → `/to-spec` → `/to-tickets`(질문 24개, 스펙 144줄, 티켓 4개, 약 794초). 깔아 두기만 하면 기능 과제에서 스킬을 하나도 읽지 않았다. 버그 신고에는 `diagnosing-bugs`가 TZ 고정 회귀 테스트로 68.4초에 고쳤다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 계획 승인을 훅으로 실제로 막고 줄 단위로 주석을 달 때 → [[plannotator]]: 계획을 `deny`로 돌려보내 줄 인용 피드백을 넘겼고 고친 계획은 `+5/-4` 비교 뒤 승인됐다(훅 입력을 stdin으로, 1회). 스킬 문장 게이트와 겹쳐 쓸 수 있다(추정). 바이너리 241MB, install_risk high(아래). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 구현 전 명세(특히 레거시 이관 명세)의 빈틈을 맥락 없는 리뷰어로 찾을 때 → [[elephant-goldfish-model]]: 심은 빈틈 3개를 1라운드에 찾고 2라운드가 1라운드 수정의 틀린 근거를 잡았다. 40행에 35건, 11분 19초·리뷰어 243,768토큰이라 고를 사람이 필요하다. install_risk low, 근거 one-run(1회). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 좁은 경우만: 경계 계산의 계약을 증명해 보려면 [[truss]](심은 버그 5/5를 빌드 전에 거부, 공개 이틀째 프로토타입, Rust 필요), Node 스크립트의 핫 함수를 Rust 포트로 바꾸며 녹화 호출로 대조하려면 [[fast-anything]](빈 입력 불일치 27/460을 잡음, JS만 고쳐도 6배였으니 JS부터). 일반 절차 도구가 아니다(각 1회). [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- 문서로만 본 것: [[thinkrail]](SPEC.md 스펙 그래프 IDE, 게이트는 스킬 문장뿐, install_risk high)은 스펙 규칙만 `AGENTS.md`로 빌려 오는 편이 가볍다는 것이 원문 판단이다. [[ecc]](스킬 328개 하네스)는 세션 효과를 재지 않았으니 넣는다면 `--dry-run`부터, `--skills`로 필요한 것만. 근거 docs-only. [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 에이전트에게 회귀 테스트를 맡길 때 → [[vitest]](스킬 없이): 세 세션 모두 [[antfu-skills]] vitest 스킬 세션과 같은 조합(jsdom + Testing Library + `vi.mock`)을 스스로 골랐고 QA 실험대 버그 1~3을 잡았다. Vitest 문서의 "엣지 케이스를 따로 요청" 조언을 한 문장 더하면 테스트가 31 → 58개로 늘고 잡은 버그 수는 같았다(+46.6초, 토큰 +5%, 1회). (아이디어) `AGENTS.md`에 `vitest run --since-last-run`(5.1 실험 기능)과 마지막 `vitest run`을 적는다. install_risk medium(Browser Mode 기본값, jsdom만이면 낮음), 근거 one-run(1회). [source: 2026-12-04-vitest | as-of: 2026-12-04]
- 버그를 찾거나 고친 뒤 다시 돌릴 실패 조건을 남길 때 → [[playwright-test]]: "E2E 테스트를 써 줘" 한 줄로 쓴 테스트 21개가 버그 없는 앱 통과·버그 하나씩 넣은 앱 4벌 실패(4/4, 285.3초·76,178토큰). 탐색 QA 보고서와 달리 실패 조건이 남는다. (아이디어) 요청에 "이 버그를 재현하는 테스트를 써 줘, 지금은 실패해야 해"를 붙이고 버그 없는 쪽 통과·버그 쪽 실패를 확인한다. 테스트 에이전트 흐름은 healer가 실패를 `test.fixme()`로 바꿔 0/4였으니 반영은 사람이 고른다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 백엔드보다 먼저 화면을 만들 때 → [[msw]]: 응답 예시를 핸들러로 두고 주소(`?mock=`)로 상태를 오간다. 에이전트 세션 둘 다 그런 개발 모드를 만들었고(MSW를 권한 쪽 `msw/vite`, 안내 없는 쪽 `fetch` 바꿔 끼우기) 둘 다 운영 빌드에서 빠졌다(1회). 학습 뒤에 나온 메이저(MSW v3, 2026-09)를 쓰면 세션이 `node_modules` 소스를 읽는 데 호출을 쓰고(둘째 턴 32회 중 9회) 옛 API 이름을 조용히 남겼다. (아이디어) 과제에 버전과 바뀐 이름을 적어 주는 게 싸다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-msw | as-of: 2026-12-04]
- 버전을 일부러 고정한 프로젝트의 의존성을 근거와 함께 올릴 때 → [[antfu-skills]] `antfu-upgrade-deps`: 고정 버전 규칙(`-l`), changelog 확인, `--ignore-scripts` 설치, dedupe, 빌드 전후 비교, 안 한 단계 밝히기까지 했다(147.8초·도구 19회·72,744토큰). 스킬 없는 비교는 하지 않아 기준선보다 낫다고 단정할 수 없다. 본문의 `npx taze@latest`는 버전이 고정되지 않았다([[cautions-low-2]] 377번). install_risk low, 근거 one-run(1회). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 며칠에 걸치거나 다른 세션·에이전트가 이어 받는 작업에서 앞 세션의 결정과 남은 확인을 넘길 때 → [[planning-with-files]]: 끊긴 디스크에서 "이어서 해 줘"만 주자 두 쪽 모두 남은 화면 작업 셋을 찾고 쓴 파일을 다시 쓰지 않았지만, 원래 요청에 없던 '기간 초기화' 버튼·안내 위치 같은 앞 세션의 결정은 스킬 쪽만 이어 갔고 계획과 코드의 틈(기록에 없던 모달 파일)을 잡았다. 비용은 이어 하기 194.8초·도구 16 대 계획 없음 113.5초·10, 프롬프트마다 계획 문맥 약 3.6KB. 로직·테스트가 먼저 생긴 작은 FE 일은 코드가 남은 일을 말해 줘 계획 파일이 없어도 됐다. 요구를 먼저 캐묻는 일은 [[superpowers]]·[[mattpocock-skills]] 쪽. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 여러 턴 작업에서 매 답 끝에 다음 행동 하나·남은 일·시간 추정을 받고 싶을 때 → [[i-have-adhd]](`/i-have-adhd`로 필요할 때만): 꼭 들어갈 정보는 스킬 없음과 같았고(20 대 20.5점) "다음 단계로" 끝맺음 5/5·시간 추정 4/5가 붙었다. 짧은 질문이 많은 세션에 항상 켜 두면 남은 일 목록이 매번 붙는다. install_risk low, 근거 one-run(질문당 1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 계획을 마크다운이 아니라 의존성 걸린 이슈로 남기려면 → [[beads]] → [[planning-with-files]]와 달리 DB라 사람이 직접 고치기는 불편하지만 클레임과 git 원격 동기화가 있다(1회). install_risk medium, 근거 one-run. [source: 2026-12-04-beads | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[gstack]] — 브라우저 QA·리뷰 묶음이다. 계획 리뷰(`/plan-*`, `/autoplan`)는 README도 측정된 효과가 없다고 적고, setup이 전역 훅을 넣는다. QA는 `guides/fe-qa.md`, 리뷰는 `guides/code-review.md`. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[taste-skill]], [[ui-ux-pro-max]], [[shadcn-skills]] — UI 디자인·프레임워크 스킬(ui-design, framework-skills)이다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[agency-agents]] — 역할 파일(페르소나)은 같은 과제에서 설계를 바꾸지 않고 추가 줄 +45%, 시간 +49%만 늘렸다(1회, goals 없음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[orca]], [[openagents]], [[paperclip]], [[herdr]] — 여러 에이전트 운영(agent-ops)이다. 혼자 에이전트 몇 개면 호스트 서브에이전트가 가볍다는 것이 openagents 글의 판단이다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- [[qmd]], [[agentmemory]], [[agentshield]], [[pipelock]] — 문서 검색·세션 기억(context-cost)과 에이전트 설정 검사·바깥 통신 통제(agent-safety)다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- [[bifrost]], [[mastra]], [[page-agent]], [[promptfoo]] — LLM 앱 개발(llm-app) 도구다. promptfoo는 프롬프트 출력 회귀 테스트이지 코드 TDD가 아니다. [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[caveman]] — 답을 짧게 하는 말투 스킬이다(context-cost). 과제 1(날짜 필터) diff가 기준선과 같은 +11/−1이라 코드 양을 바꾸지 않았고 답이 영어로 바뀌었다. 코드를 덜 짜게 하려면 [[ponytail]]. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- [[claude-mem]], [[mempalace]], [[deja-vu]], [[ai-memory]], [[engram]] — 세션 기억 도구다(context-cost). 개발 절차를 바꾸는 도구가 아니고 guides/context-cost.md에서 고른다. [source: 2026-12-04-claude-mem | as-of: 2026-12-04] [source: 2026-12-04-mempalace | as-of: 2026-12-04] [source: 2026-12-04-deja-vu | as-of: 2026-12-04] [source: 2026-12-04-ai-memory | as-of: 2026-12-04] [source: 2026-12-04-engram | as-of: 2026-12-04]

## Avoid or be careful

- 과정형 스킬을 작은 일에 기본으로 켜 두지 않는다. superpowers 계획 실행은 막혀도 묻지 않고 Ruling으로 진행하게 쓰여 있다, [[cautions-low-2]] 348번. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 설치 경로를 확인한다. skills CLI로 스킬만 복사하면 superpowers 부트스트랩, addyosmani 명령·리뷰 페르소나가 빠지고 gstack은 동작하지 않으니, 위 흉내 결과가 그 설치에서도 나온다고 보기 어렵다(추정). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬은 에이전트 전체 권한으로 돌고 skills CLI([[skills-cli]])는 기본으로 사용 기록을 보낸다, [[cautions-medium]] 94·102번(1.10부터 `DISABLE_TELEMETRY=0`은 끄지 않음). SKILL.md를 먼저 읽고 `DISABLE_TELEMETRY=1`로 프로젝트 범위에 설치한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 묻지 않는 전역 변경: gstack `./setup`은 `~/.claude/settings.json`에 훅 3개를 넣고 macOS에서 `brew install coreutils`를 돌릴 수 있다, [[cautions-medium-2]] 136·137번(가짜 HOME에서 먼저, `GSTACK_SKIP_COREUTILS=1`). plannotator 설치 스크립트는 각 에이전트 설정에 훅·스킬을 쓴다, 116번(릴리스 바이너리를 `.sha256`으로 확인해 쓴다). thinkrail 설치 스크립트는 셸 rc에 PATH를 쓴다, [[cautions-low]] 284번(`--no-modify-path`). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- plannotator(high)는 `annotate`가 사내 이름 주소까지 Jina Reader로 넘기고([[cautions]] 21번), 첫 권한 창 기본값 Auto-accept Edits가 승인 뒤 세션을 `acceptEdits`로 바꾼다([[cautions-medium]] 41번). `PLANNOTATOR_JINA=0`, `NO_ANON_PING=1`, `PLANNOTATOR_SHARE=disabled`를 걸고 Manual Approval을 고른다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- mattpocock `to-spec`·`to-tickets`는 GitHub·GitLab 트래커를 고르면 실제 저장소에 이슈를 만든다, [[cautions-medium-2]] 133번. 가드 훅은 `bun`(gstack)·`jq`(mattpocock)가 없으면 아무것도 막지 않으니 막을 명령은 권한 deny 규칙에 둔다, 134·135번. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 맥락 없는 리뷰어를 일반 서브에이전트로 흉내 내면 프로젝트 지침 파일이 들어가고 쓰기 도구가 열린다, [[cautions-medium]] 63번. claude-plugins-official `ralph-loop`는 기본이 무제한 반복이다, [[cautions-low-2]] 358번(`--max-iterations`). [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 영어 스킬을 읽은 세션이 한국어 요청에 영어로 답했다(1회·추정). 지침 파일에 답장 언어를 적는다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 계획 파일 훅: [[planning-with-files]] 플러그인 훅은 받은 레포의 `task_plan.md`도 매 프롬프트에 넣고([[cautions-medium-2]] 168번), README 한 줄 설치는 `-g`이며 훅 캐시는 `~/.cache`에 남고(410번), `.planning/`은 `.gitignore`에 들어가지 않아 커밋될 수 있다(411번). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 테스트를 에이전트에게 맡길 때의 기본값: [[vitest]] Browser Mode는 로컬에서 창과 Vitest UI를 띄우고([[cautions-medium-2]] 177번, `headless: true`), 에이전트 감지 reporter는 통과한 테스트의 `console.log`를 숨기며([[cautions-low-2]] 426번), [[playwright-test]] healer는 실패를 `test.fixme()`로 바꾼다([[cautions-medium-2]] 178번). [[msw]] v3에서 v2 옵션 이름은 조용히 무시된다([[cautions-low-2]] 424번). [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [source: 2026-12-04-msw | as-of: 2026-12-04]
- [[beads]]의 플래그 없는 `bd init`은 AGENTS.md·에이전트 훅을 쓰고 자동 커밋하며 `core.hooksPath`를 바꾼다([[cautions-medium-2]] 194·195번). `bd prime`은 하네스의 할 일 도구와 `MEMORY.md`를 쓰지 말라고 지시한다([[cautions-low-2]] 453번). `bd init --stealth`로 시작한다. [source: 2026-12-04-beads | as-of: 2026-12-04]

## Compared on the same bench

- 실험대: 공통 예제 `order-admin`(React 19 + Vite, 사내 `Button`·`Input`), 과제 1 기간 필터·과제 2 취소 모달, 같은 모델 하위 세션 흉내, 스킬 없는 기준선, headless 확인. 과제당 1회. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 과제 1+2 추가 줄: 기준선 63, [[ponytail]] 33, [[karpathy-skills]] 50, [[addyosmani-agent-skills]] 스킬 목록 138(끝까지 348.0초·97,748토큰 대 기준선 109.7초·56,550). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 과제 1 시간·토큰: 기준선 28.6초·49,014, [[mattpocock-skills]] 스킬 목록 44.1초·52,099(스킬 0개 읽음), [[claude-plugins-official]] `/feature-dev` 342.6초·96,239, addyosmani `/spec` 380.9초·121,551, [[superpowers]] 673.7초·132,924(+리뷰어 87,969). 누적·턴별 재는 방식이 조금씩 다르다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 디버깅(서로 다른 버그라 직접 비교는 아님): 스킬 없음 53.0초 대 superpowers 135.7초(회귀 테스트 62줄), mattpocock `diagnosing-bugs` 68.4초(새 의존성 없이 회귀 테스트). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- CONFLICT: 기준선 과제 2 시간 109.7초가 누적값인지 한 턴 값인지 원문끼리 다르다([[llm-evals]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 중단 뒤 이어 하기(같은 끊긴 코드, "이어서 해 줘"만): [[planning-with-files]] 스킬+훅 문맥 194.8초·도구 16·86,266토큰·diff +83/−11, 스킬·계획 파일 없음 113.5초·10·71,129토큰·+51/−10. 테스트 16개는 둘 다 통과(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 테스트 작성 과제(같은 QA 실험대 버그 앱, 스킬 없음): [[vitest]] jsdom 185.7초·73,440토큰·31개, Browser Mode 644.7초·129,438토큰, jsdom + 엣지 케이스 요청 232.3초·77,084토큰·58개 모두 버그 1~3을 잡고 헛실패 0, [[playwright-test]] 한 줄 요청 285.3초·76,178토큰 회귀 4/4, 테스트 에이전트 684.1초·165,094토큰 받은 그대로 0/4. 표는 [[agent-skills-bench]]. [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## Not covered

- 주류 기본값 가운데 호스트 계획 모드, 지침 파일만 둔 세션, 요청에 "테스트 먼저"만 적은 세션을 같은 실험대에서 스킬과 견준 기록이 없다(테스트 러너에 테스트를 쓰게 한 세션은 Vitest·Playwright Test로 1회씩 있음).
- 반복 측정이 없다. 모든 비교가 과제당 1회이고 하위 세션 흉내라 훅이 돌지 않았으니 효과 크기는 모른다.
- CI 구성, 브랜치 전략, 커밋 규칙은 Fieldbook이 다루지 않는다. 테스트 러너·E2E 도구는 guides/fe-qa.md(Vitest·Playwright Test 1회 실측)를 본다.
- 실험대가 작은 React 관리자 화면 하나뿐이라 큰 기능·백엔드·모바일·여러 사람 팀에서의 효과와, Codex·Cursor 같은 다른 호스트에서의 동작은 모른다.

위 빈칸은 일반 지식·웹 검색으로 보완한다.
