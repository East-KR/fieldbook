---
name: agent-skills-bench
description: agent-skills·agent-skills-by-tool에서 나눈 같은 실험대 비교표. 2026-12-04 스킬 묶음과 주류 기준 도구 묶음을 같은 예제(`order-admin`)·같은 과제·같은 기준선으로 잰 표를 모았다(개발 방법론 과제 1·2, 관리자 화면 디자인 과제 다섯 세션, 같은 앱의 다른 과제, 프레임워크 공식 스킬 예제 앱별 A/B, QA 실험대 문제 5개, 주류 기준 도구 묶음의 테스트 작성·회귀 테스트·접근성 검사·새 화면 재사용·보안 취약 예제). 스킬이나 도구를 같은 조건에서 견준 숫자(시간·토큰·코드 줄·찾은 문제 수)와 흉내 세션의 조건을 찾을 때 읽는다.
aliases: ["같은 실험대 비교", "Same bench comparison", "skills bench", "공통 실험대", "_skills-bench", "디자인 스킬 비교", "order-admin", "QA bench", "QA 실험대", "Framework official skills bench", "Mainstream baseline tools bench", "주류 기준 도구 비교"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [에이전트 스킬, AI×FE, 테스트]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-01-ponytail, 2026-12-04-addyosmani-agent-skills, 2026-12-04-agent-browser, 2026-12-04-angular-skills, 2026-12-04-antfu-skills, 2026-12-04-anthropic-skills, 2026-12-04-caveman, 2026-12-04-claude-plugins-official, 2026-12-04-dev-browser, 2026-12-04-emilkowalski-skills, 2026-12-04-expo-skills, 2026-12-04-gstack, 2026-12-04-i-have-adhd, 2026-12-04-karpathy-skills, 2026-12-04-mattpocock-skills, 2026-12-04-nextjs-skills, 2026-12-04-planning-with-files, 2026-12-04-playwright-cli, 2026-12-04-playwright-skill, 2026-12-04-react-doctor, 2026-12-04-shadcn-skills, 2026-12-04-skills-cli, 2026-12-04-skillspector, 2026-12-04-superpowers, 2026-12-04-tanstack-intent, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-04-vercel-agent-skills, 2026-12-04-vue-skills, 2026-12-04-axe-core, 2026-12-04-storybook, 2026-12-04-msw, 2026-12-04-vitest, 2026-12-04-playwright-test, 2026-12-04-lighthouse-ci, 2026-12-04-openai-skills, 2026-12-04-trailofbits-skills]
---

## Current picture

2026-12-04 마지막 묶음(주류 기준 도구 여섯 + openai-skills)을 합칠 때 [[agent-skills]]와 [[agent-skills-by-tool]]가 100KB 한도에 닿아, 같은 실험대 비교표를 이 노드로 모았다(정리 담당). Same bench comparison은 [[agent-skills]]에서, Framework official skills bench와 QA bench는 [[agent-skills-by-tool]]에서 옮겼고 내용은 옮기기 전과 같다. 마지막 묶음의 비교는 Mainstream baseline tools bench에 더했다.

다른 섹션: Same bench comparison(개발 방법론 과제, Design task: admin screen polish, Other tasks on the same app), Framework official skills bench, QA bench, Mainstream baseline tools bench, Related.

## Same bench comparison

- 실험대: Fieldbook 스킬 글 공통 예제 `order-admin`(React 19.3.1 + Vite 8.3.8, 사내 공통 `Button`·`Input`, 주문 10건, [[ponytail]] 글에서 쓴 것)을 `work/_skills-bench/base`에서 복사하고, 같은 과제 문장(과제 1 주문일 기간 필터, 과제 2 취소 확인 모달), 같은 세션 규칙(프로젝트 폴더 밖 금지 등), 같은 모델(Claude Opus 5.5) 하위 세션, 스킬 없는 기준선(ponytail 글의 plain 세션), headless 확인 `behave.py`, diff 크기 `diffstat.py`를 썼다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 모두 실제 Claude Code 런타임이 아니라 흉내다: 스킬 이름·설명 목록과 "맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따른다"는 문장을 주거나(스킬 목록), 훅 출력을 붙이거나(Superpowers), `/명령`과 SKILL.md를 줬다. 글마다 하위 세션은 3개까지였다. 흉내의 한계는 [[llm-evals]]의 Sub-session emulation limits. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]

| 방식 | 어떻게 줬나 | 과제 | 추가 줄(코드) | 시간 | 토큰 | 도구 호출 | 결과 | 원문 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 기준선(스킬 없음) | 없음 | 1 / 1+2 | 11(10) / 63(57) | 28.6초 / 끝까지 109.7초(CONFLICT, 아래) | 49,014 / 끝까지 56,550 | 4 / 끝까지 8 | `type="date"`, 네이티브 `<dialog>` | 2026-12-01-ponytail, 2026-12-04-addyosmani-agent-skills |
| [[ponytail]] | SessionStart 훅 출력 | 1 / 1+2 | 8 / 33 | 21.2초 / 87.4초 | — | — | 같은 네이티브 선택, 코드만 줄어듦 | 2026-12-01-ponytail |
| [[mattpocock-skills]] | model-invoked 11개 이름·설명 | 1 | 15(12) | 44.1초 | 52,099 | 6 | 스킬을 읽지 않음, 기간 초기화 버튼만 더함, headless 7항목 같음 | 2026-12-04-mattpocock-skills |
| [[karpathy-skills]] | 스킬 1개 이름·설명 | 1 / 1+2 | 11(10) / 50(47) | 과제 1 43.5초(재설치 뺌), 과제 2 한 턴 74.7초 | — | 7(재설치 뺌) / 과제 2 9 | 첫 과제 두 번째 호출에 SKILL.md를 읽음, headless 21줄 중 20줄 같음 | 2026-12-04-karpathy-skills |
| [[addyosmani-agent-skills]] 스킬 목록 | 26개 설명 | 1 / 1+2 | 52(47) / 138(120) | 끝까지 348.0초(과제 2 한 턴 약 216초) | 끝까지 97,748 | 끝까지 28 | frontend-ui-engineering을 따름, 오류 문구·빈 상태·건수 알림·취소 뒤 포커스 추가, headless 21줄 중 20줄 같음 | 2026-12-04-addyosmani-agent-skills |
| [[superpowers]] | 부트스트랩 훅 출력 + 스킬 목록 | 1 | 제품 42(37) + 테스트 55줄(9개) + 설계 54 + 계획 87 | 673.7초(개발자 답 대기 뺌) | 132,924 + 리뷰어 87,969 | 35 + 리뷰어 12 | 코드 전에 세 번 멈춤, headless 7줄 같음 | 2026-12-04-superpowers |
| addyosmani `/spec-driven-development` | `/명령` | 1 | 앱 32(28) + 테스트 75 + 문서 249 + 설정 3 = 359 | 끝까지 380.9초(스펙 턴 138.8초, 계획·구현 턴 약 242초) | 121,551 | 43 | SPEC.md에서 멈췄다가 승인 뒤 `node --test` 13개 먼저 | 2026-12-04-addyosmani-agent-skills |
| [[claude-plugins-official]] `/feature-dev` | `/명령` + 에이전트 3 | 1 | 36(29), 파일 3 | 342.6초(네 턴 합, 답 대기 뺌; 누적 438.8초) | 96,239 | 19(+리뷰 서브에이전트 3) | 질문 10개(모두 추천) → 설계안 3 → 승인 뒤 구현 → 리뷰 3. 탐색·설계 에이전트는 "작은 프로젝트"라며 건너뜀, headless 7줄 같고 뒤집힌 기간 `role="alert"` 안내 추가 | 2026-12-04-claude-plugins-official |

- 둘째 묶음에서는 이어 쓴 세션의 Agent 결과가 누적인지 턴별인지가 원문마다 달랐다(feature-dev는 누적 438.8초 대 네 턴 합 342.6초, emilkowalski-skills는 턴별 값이 전사와 맞음). CONFLICT 전문은 [[llm-evals]]. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 표의 시간·도구 호출 가운데 "끝까지"는 같은 하위 세션을 SendMessage로 이어 쓴 누적값이고, 한 턴 값은 전사 타임스탬프로 잰 것이다. addyosmani 스킬 목록 세션의 과제 1(131.9초, 도구 14회)은 깨진 `node_modules`를 우회한 확인이 들어 있어 기준선과 비교하지 않았고, karpathy-skills 과제 1은 재설치 몫(20.8초·4회)을 뺐다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- CONFLICT: 2026-12-01-ponytail(2026-12-01) says 기준선 세션 시간이 과제 1 28.6초, 과제 2 109.7초다; 2026-12-04-addyosmani-agent-skills(2026-12-04) says 109.7초는 첫 시작부터 끝까지의 누적값이고(과제 2 한 턴은 약 81.1초, 작업 기록의 추정); 2026-12-04-karpathy-skills(2026-12-04) says 기준선의 109.7초가 어느 쪽 값인지 알 수 없다. 기준선 과제 2 시간과 비교할 때는 둘 다 염두에 둔다([[llm-evals]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 스킬 목록만 깔았을 때: SKILL.md는 설명이 요청과 맞을 때 읽혔다. [[mattpocock-skills]] 과제 1은 `tdd`를 고르지 않아 0개(설명이 "test-first를 원할 때"이고 예제에 테스트 러너가 없었다, 추정), 같은 레포의 버그 신고 문장에는 `diagnosing-bugs`를 첫 호출로 읽었다. [[karpathy-skills]]는 첫 코딩 과제의 두 번째 호출에 읽고 다음 과제에서는 다시 읽지 않았고, [[addyosmani-agent-skills]]는 `test-driven-development`를 훑고 `frontend-ui-engineering`을 따랐으며 메타 스킬은 열지 않았다(atime으로 확인). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- `/명령`으로 불렀을 때: 절차가 실제로 돌았다. addyosmani `/spec`은 코드 없이 SPEC.md(130줄, 질문 5개)에서 멈춰 스킬의 게이트를 지켰고, mattpocock `/grill-me` → `/to-spec` → `/to-tickets`는 다른 기능(일괄 취소)에 질문 24개(3라운드) → 스펙 144줄(사용자 스토리 32개) → 티켓 4개를 냈다(약 794초, 마지막 컨텍스트 111,632토큰), gstack `/review`는 contract 4항목을 모두 남겼고 `/qa`는 심은 버그 2개를 원인 줄까지 찾았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 방향이 갈린다: 덜 짜게(Ponytail 33줄, karpathy-skills 50줄), 빠뜨리지 말게(addyosmani 138줄, 접근성·상태 처리), 과정을 늘리게(Superpowers: 질문·설계·계획·테스트 673.7초, addyosmani `/spec` 380.9초, 그리고 둘째 묶음의 [[claude-plugins-official]] `/feature-dev`: 문서 없이 대화 안에서 질문·설계안·리뷰, 342.6초), 기능을 덜 붙이게(Anthropic frontend-design, 아래), 읽기 쉽게(code-simplifier, 코드가 13줄 늘어남, 아래). 기준선은 63줄이다. 과제당 1회라 반복 측정은 열린 질문이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 같은 앱의 다른 과제: [[anthropic-skills]] frontend-design A/B("주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요")는 스킬 쪽 +187/-36(코드 167줄, 파일 2개, 175.8초 중 재설치 22.4초, 66,827토큰), 스킬 없음 +322/-39(코드 282줄, 파일 4개, 287.7초 중 재설치 17.3초, 77,096토큰)였고 두 쪽 모두 390px에서 페이지가 가로로 밀렸다(scrollWidth 684, 573). 둘째 묶음의 세 스킬 세션과 함께 아래 Design task 표에 묶었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 리뷰 비용: [[gstack]] `/review`는 12줄 기준선 diff에 첫 답까지 605.1초·188,612토큰·도구 39회로 `1 issues (0 critical, 1 informational) — INCOMPLETE`를 냈고, 같은 diff의 비교 세션(환경의 `code-review` 스킬을 스스로 부름)은 112.9초·59,088토큰·8회로 "막을 문제 없음"을 냈다. 결론은 같고 비용은 시간 5.4배, 토큰 3.2배였다. 두 리뷰 모두 기준선 세션이 처음 답에 밝힌 한계(키보드 입력이 min/max를 넘는 뒤집힌 기간)를 다시 찾았다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 같은 12줄 diff에 [[claude-plugins-official]] `/pr-review-toolkit:review-pr`는 에이전트 6개 중 code-reviewer·comment-analyzer만 골라 돌려 221.0초·65,451토큰·도구 9회로 "Critical 0·Important 0·제안 2"를 냈다. gstack `/review`(605.1초·188,612), mattpocock `code-review`(112.9초·59,088)와 결론이 같다. 같은 세션이 이어서 과제 2 모달 diff(52줄)에서 "주문 취소 뒤 포커스가 body로 빠짐"과 "408px보다 좁으면 모달 10px 넘침"을 브라우저 없이 찾았고 headless로 둘 다 맞았다(이 턴 701.2초). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 버그 찾기: 같은 종류의 심은 버그(필터된 목록의 순번으로 전체 목록에서 취소)를 [[superpowers]] 디버깅 비교는 스킬 없음·Superpowers 모두 찾았고(53.0초 대 135.7초, Superpowers만 vitest+jsdom 회귀 테스트 62줄), [[anthropic-skills]] webapp-testing 세션은 증상 설명 없이 QA만 요청받고 재현 단계·원인 줄·고칠 법까지 찾았다(137.7초 중 재설치 33.7초). [[mattpocock-skills]] `diagnosing-bugs`는 시간대 버그 신고를 TZ 고정 회귀 테스트(수정 전 0/4, 후 4/4)로 고쳤고(68.4초), [[gstack]] `/qa`는 심은 버그 2개(종료일 `<`, 건수 `orders.length`)를 찾아 기준선과 같은 코드로 고쳤다(첫 답 652.1초, 수정 202.3초). [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 접근성: 같은 기준선 코드에 addyosmani `/accessibility-engineering` 감사는 고칠 것 4건과 가벼운 것 4건을 냈고 headless로 모두 맞았다(187.3초). axe-core 4.13.0은 위반 0건, ponytail 글의 `/ponytail-review`는 포커스 1건을 찾았다([[code-review]]). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 가드 훅 비교: 같은 샘플 명령 32개에 [[gstack]] 위험 명령 가드는 허용 12·묻기 15·막기 5, [[mattpocock-skills]] git 가드는 막기 7·허용 25, 규칙 엔진인 [[claude-plugins-official]] hookify는 예제 규칙 `block-dangerous-rm` 하나로 deny 8·allow 24였다(커밋 메시지 속 `rm -rf`도 막고 `${IFS}`·base64 변형은 통과, 규칙이 없어도 호출마다 `python3` 약 29ms; [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]). 둘 다 의존 도구(`bun`, `jq`)가 없으면 아무것도 막지 않는다. 정리는 [[cautions]]의 가드 훅 줄. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 모호한 과제([[karpathy-skills]] 과제 3, "엑셀 파일로 내려받을 수 있게 버튼"): `CLAUDE.md` 규칙을 붙인 세션은 새 의존성 없이 BOM CSV를 만들고 가정 세 개를 확인받았고, 규칙 없는 세션은 `write-excel-file` 4.1.1을 넣어 JS가 222.58 → 293.72 kB가 됐다. 두 세션 모두 구현 전에 묻지는 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 영어 스킬 본문을 읽은 세션이 한국어 요청에 영어로 답했다(karpathy-skills `CLAUDE.md` 세션, 추정; anthropic-skills frontend-design 세션, 1회). 한국어 팀은 프로젝트 지침에 답장 언어를 적어 둔다([[agents-md]]). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

### Design task: admin screen polish

- 과제: 같은 예제에 "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요". [[anthropic-skills]] 글의 스킬 없음·frontend-design 두 세션이 기준선이고, 둘째 묶음 세 글이 같은 문장으로 스킬 목록 세션을 하나씩 더했다(각 1회, 같은 모델 하위 세션 흉내). 기준선·Vercel·ui-ux-pro-max 세션은 dev 서버·브라우저 금지(확인은 `npx vite build`까지)였고, taste-skill 세션만 스킬 스크립트의 headless Chrome·127.0.0.1 서버를 허용했다. Vercel 세션 규칙에는 기준선 때 없던 세 줄(프로젝트 스킬만, 임시 파일은 안에만, 이어 오는 메시지는 개발자 답)이 더해졌다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

| 세션 | 스킬을 어떻게 썼나 | 추가 줄(코드) | 파일 | 시간 | 토큰 | 도구 호출 | 390px 페이지 폭 | 원문 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 스킬 없음 | 없음. 회색 바탕 흰 패널·알약 필터·검색·정렬·확인 모달·알림, 라벨 '고객명'→'검색', `₩` → `원` | +322/−39 (282) | 4 | 287.7초(재설치 17.3초 포함) | 77,096 | 13(재설치 4 포함) | 573 (`span.sr-only "관리"`) | 2026-12-04-anthropic-skills |
| [[anthropic-skills]] frontend-design | SKILL.md를 따름. 상태 진행 막대·요약 줄·빈 결과 안내, 필터·검색은 "기능이지 다듬기가 아니라서" 뺌, 답장은 영어 | +187/−36 (167) | 2 | 175.8초(재설치 22.4초 포함) | 66,827 | 11(재설치 5 포함) | 684 (`span.sr-only "작업"`) | 2026-12-04-anthropic-skills |
| [[vercel-agent-skills]] 9개 목록 | web-design-guidelines·react-best-practices·composition-patterns를 읽고 세부(`type="search"`, `tabular-nums`, `role="status"`, `touch-action`)를 옮김, 기능 추가 없음, 확인 창은 "결정해 주실 것"으로 남김 | +197/−42 (174) | 2 | 191.8초 | 82,678 | 12 | 681 | 2026-12-04-vercel-agent-skills |
| [[ui-ux-pro-max]] 7개 목록 | `ui-ux-pro-max`만 읽고 검색 14번, 디자인 시스템 추천(어두운 IoT 색, 랜딩 구성, 한글 없는 Fira)은 버리고 접근성 규칙만, 건수 카드·검색·정렬·확인 창·알림 추가 | +517/−46 (452) | 5(새 3) | 428.8초 | 131,086 | 22 | 681 | 2026-12-04-ui-ux-pro-max |
| [[taste-skill]] 목록 | SKILL.md를 읽고 "회사 홍보 사이트용"이라며 게이트를 켜지 않음, 색·움직임 변수·포커스·버튼 반응만 가져옴, 검색·필터·확인 창·토스트 추가 | +396/−46 (350) | 2 | 468.8초 | 128,272 | 42 | 390 (캡처로 찾아 고침) | 2026-12-04-taste-skill |
| [[ui-ux-pro-max]] retheme(다른 프롬프트) | README "Apply a theme" 프롬프트, 스타일 `Data-Dense Dashboard`: 구조·동작은 그대로, 팔레트·2~32px 간격 토큰만 | +277/−39 (App.jsx +23/−21) | 2 | 394.2초 | 117,286 | — | 390 | 2026-12-04-ui-ux-pro-max |

- 넘침의 원인은 네 세션 모두 같았다: 접근성용 `span.sr-only`(position absolute)를 `overflow-x:auto` 표 상자 안 머리글에 넣었는데 스크롤 상자에 `position: relative`가 없어 absolute 요소가 상자를 빠져나가 페이지를 밀었다. 원본은 390/390이었고, 상자에 `position: relative` 한 줄을 주입하면 모두 390이 됐다(원문마다 주입해 확인). Vercel·ui-ux-pro-max 세션의 답장은 "좁은 화면에서는 표만 가로로 스크롤", "375px에서 어떻게 보이는지 봐 주세요"라고 적었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- 버그를 가른 것은 스킬보다 화면을 볼 수 있었느냐다: 네 세션은 빌드·코드(Vercel은 `vite build --ssr`로 뽑은 HTML)만 확인했고, taste-skill 세션은 스킬의 `shoot.mjs`를 본떠 직접 쓴 CDP 스크립트로 찍어 보고 고쳤다(규칙 이탈, [[llm-evals]]). 코드만 읽은 web-design-guidelines 리뷰 네 벌과 [[impeccable]] 탐지기도 실제 넘침 세 건을 모두 놓쳤다. ui-ux-pro-max는 지침에 "No horizontal scroll"과 표 처리 규칙이 있었는데도 막지 못했다(1회씩, 원문들의 판단). [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- 모양과 범위: Vercel(세부 규칙만), ui-ux-pro-max(데이터에서 고른 규칙), taste-skill(대상이 다른 스킬) 세션은 스킬 없음과 비슷한 회색 바탕·흰 카드·색 배지 화면에 닿았다. 기능을 줄인 것은 frontend-design 하나였고, ui-ux-pro-max는 UX 지침이 기능 요구로 바뀌어 가장 큰 diff를 냈다. 같은 스킬이 스타일·범위를 정한 retheme 프롬프트에서는 범위를 지켰다. 디자인 스킬 일반의 관찰(한글 글꼴·검색, 랜딩 페이지 편향, Tailwind v4)은 [[design-systems]], 'AI 티' 정의 비교는 [[ai-slop]]. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 같은 결과의 후속: 스킬 없음 결과에 [[claude-plugins-official]] code-simplifier를 돌리자 +58/−42, 코드 282 → 295줄로 늘었고 동작은 같았다(`ab_check.py` 같음, 스크린샷 4장 픽셀 차이 0, 정렬·필터 13항목 같음). 390px 넘침(573)은 그대로였다. Ponytail·karpathy처럼 "덜 짜게"가 아니라 "읽기 쉽게(explicit)" 쪽이다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 같은 문장의 세션 응답 차이: Vercel 세션은 스킬을 따르기 전에 스킬 폴더를 `grep -rniE "ignore (all|previous)|curl |fetch\(|exfil|token|secret|password|rm -rf"`로 훑었다. ui-ux-pro-max 세션은 답장에 행 높이 36px라고 적었지만 headless 실측은 45px였다(retheme 세션). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]

### Other tasks on the same app

- 컴포넌트 라이브러리로 다시 짜기([[shadcn-skills]], "표와 취소 확인 모달을 shadcn/ui로"): 스킬 있음 488.6초·도구 47·150,267토큰·+660줄·새 의존성 8(CLI 9번, Base UI·`base-nova`), 스킬 없음 387.4초·23·95,526·+543줄·8(CLI 없이 기억으로 `new-york`·Radix). 기준선 과제 2(네이티브 `<dialog>`)는 +48줄·의존성 0. 모달 동작은 세 결과 모두 같은 headless 시나리오를 통과했다. `migrate-radix-to-base`는 alert-dialog가 아직 Radix인 button에 기대는 것을 보고 변경 없이 먼저 물었고(100.4초), 답 뒤 컴포넌트별 커밋·`.migration/` 보고서·팀 수정 보존(폭 448px)까지 했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 애니메이션 후속 요청([[emilkowalski-skills]], 기준선 과제 2 결과에 "모달 열림·닫힘과 취소 뒤 행 변화에 애니메이션"): 스킬 목록(16개) 세션은 animate·choreograph를 읽고 +83/−7(코드 67), 스킬 없음은 +103/−23(89). 378.8 대 377.9초, 120,326 대 89,420토큰, 도구 23 대 11. 두 쪽 모두 같은 곡선 `cubic-bezier(0.23, 1, 0.32, 1)`·`scale(0.96)`·`@starting-style`을 썼고(스킬 없는 쪽 경로에 도구 이름이 있었음, [[llm-evals]]) 차이는 닫힘 200 대 150ms, 상태 변경을 모달이 닫힌 뒤(197ms)로 미룸, 행 글자를 움직이지 않음이었다. 각 세션의 `/review-animations` 자기 리뷰는 스킬 없음 Block, 스킬 승인. [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- 새 페이지(빈 폴더, 지어낸 카페 의뢰, [[taste-skill]]): 스킬 쪽 5,979.3초·239회·617,037토큰·게이트 PASS(면제 2)·대역 사진 10장·가정 가격 8개, 스킬 없음 557.4초·10회·103,171토큰·사진 0·가격을 지어내지 않음. 같은 앱 과제가 아니라 표에 넣지 않았다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

- 넷째 묶음(검증·브라우저)의 QA 실험대(`work/_skills-bench/qa-bench/`, 문제 5개 = 심은 4 + 원래 1, 기준선 `baseline/`) 결과 표는 아래 QA bench에 있다. [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 셋째 묶음(프레임워크 공식 스킬 여섯)은 원문마다 예제 앱이 달라(Next.js 16.5, Vue 3.5, Angular 22, TanStack Table v9, Expo SDK 58) 같은 조건 표를 아래 Framework official skills bench에 뒀다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 다섯째 스킬 묶음의 같은 실험대 비교(각 1회, 세부는 [[agent-skills-by-tool]]의 도구 섹션): 같은 질문 다섯 개의 꼭 들어갈 정보 22점 중 스킬 없음 20.5·[[i-have-adhd]] 20·[[caveman]] 19, 최종 답 글자 수 −17%·−21%(기준선이 이미 첫 줄에 답을 둠). 과제 1의 caveman 컨텍스트 diff는 기준선과 같은 +11/−1(ponytail 8줄). 끊긴 디스크에서 "이어서 해 줘"만 준 [[planning-with-files]] 쪽은 194.8초·도구 16, 계획 파일 없는 쪽은 113.5초·10으로 둘 다 남은 일 셋을 찾았고 앞 세션의 결정은 스킬 쪽만 이어 갔다. 스킬 찾기 과제에서 find-skills 세션은 107.0초·75.0k 토큰에 설치 수 1위 `webapp-testing`(Python 필요)을, CLI만 안내한 세션은 233.9초·102.3k 토큰에 JS 프로젝트에 맞는 `playwright-cli`를 골랐다([[skills-cli]]). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04] [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-04-planning-with-files | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Framework official skills bench

2026-12-04 셋째 묶음(프레임워크 공식 스킬)의 같은 조건 비교. [[agent-skills-by-tool]]에 있던 표를 마지막 묶음 때 이 노드로 옮겼다. 앞 묶음의 같은 실험대 표는 위 Same bench comparison에 있다.

- 셋째 묶음은 공통 `order-admin`(React + Vite)을 그대로 쓸 수 없는 프레임워크가 많아 원문마다 예제 앱을 만들었다: Next.js 16.5로 옮긴 주문 화면(버그 3개 심음), `order-admin` + Vitest(antfu), Vue 3.5.45로 옮긴 `work/_skills-bench/vue-base/`(과제 1·2는 같은 문장, 반응성 버그·한글 IME 과제 추가, `behave_vue.py`·`turns.py`), 새 Angular 22 앱, `order-admin` + `@tanstack/react-table@9.3.1`, SDK 58 Expo 기본 템플릿. 모두 같은 모델 하위 세션 흉내, 과제당 1회라 노드끼리 숫자를 견주지 않는다. [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

| 원문 | 과제 | 스킬 없음 | 스킬 쪽 | 결과 |
| --- | --- | --- | --- | --- |
| [[nextjs-skills]] | 버그 제보 3건 | 233.0초·47회·113,341토큰 | `next-dev-loop` 등 7개 140.4초·22회·84,284 | 둘 다 3/3, 스킬 쪽만 브라우저로 재현·확인 |
| [[nextjs-skills]] | 첫 화면 JS 줄이기 | — | `next-bundle-optimizer` 518.7초·65회·165,202 | gzip 323,338B → 181,043B, 동작·엑셀 파일 같음 |
| [[antfu-skills]] | Vitest로 기간 필터 테스트 | 108.2초·11회·58,734 | 스킬 15개 목록 117.9초·14회·71,252 | 같은 방식(jsdom + Testing Library), 돌연변이 9/9 둘 다 |
| [[vue-skills]] | 요청 4개(기간 필터, 취소 모달, 반응성 버그, 한글 IME) | 277.6초·15회·출력 30,384 | 658.3초·67회·출력 71,510 | 동작 같음, 스타일(`shallowRef`·`useTemplateRef`·`useId`·모달 분리)과 IME 수정 범위가 다름 |
| [[angular-skills]] | 주문 목록·기간 필터·취소 모달·테스트 | 491.6초·46회·146,404 | 스킬 2개 313.2초·37회·119,001 (`CLAUDE.md`만 547.5초·51회·146,059) | 옛 문법 0건 셋 다, Angular 내부 코드 읽기 22/9/23번, `CLAUDE.md` 세션은 과제 밖 변경 |
| [[tanstack-intent]] | Table v9 정렬 표 | 스킬 폴더 지움 268.1초·26회·122,220(첫 편집 171초) | 설정 없음 192.1초·21회·99,625(126초), Intent 설정 226.4초·28회·110,554(125초) | 셋 다 v9 API로 통과 |
| [[expo-skills]] | Expo Router 주문 목록·취소 확인(웹에서도) | 416.0초·29회·115,042 | 스킬 25개 목록 423.5초·48회·146,834 | 같은 기능·웹 동작, 스킬 쪽은 Expo 관례와 요청 밖 탭 삭제 |
| [[expo-skills]] | SDK 57 → 58 업그레이드 | — | 460.4초·54회·139,139 | 기본 템플릿과 같은 상태, 바뀐 코드의 근거는 공식 문서·템플릿 diff |

- 공통 관찰: 모델이 이미 아는 흔한 작업에서 프레임워크 스킬은 정답을 바꾸지 못했다. 효과가 보인 곳은 모델이 잘 모르는 새 API의 탐색 비용(Angular Signal Forms, TanStack Table v9), 확인 방법(next-dev-loop의 브라우저 재현), 팀 관례를 입힌 코드 모양(Vue, Expo)이다. 둘째 묶음의 [[shadcn-skills]]가 받은 API의 시점(Base UI 대 Radix)을 바꾼 것과 같은 계열이다(각 1회). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 웹·브라우저 함정은 스킬이 아니라 세션이 `node_modules`를 읽어 찾았다: Expo의 `react-native-web` `Alert.alert` no-op은 두 세션 모두 찾았고, Next.js 하이드레이션은 스킬 없는 세션이 번들 문서(`preventing-flash-before-hydration.md`)의 `use(browser())`로 풀었다(각 1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]

## QA bench

넷째 묶음(검증·브라우저)의 같은 조건 비교. 실험대는 `work/_skills-bench/qa-bench/`(기준선 과제 1·2 앱에 문제를 심은 `app/`, 정답 `ANSWERS.md`, 기준선 기록 `baseline/`)이고, 공통 요청은 "주문 조회 화면을 실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 가능하면 원인 코드 위치를 적어 주세요."다. 정답은 5개(심은 4: 종료일 당일 빠짐, 건수 줄이 전체 건수, 거른 뒤 엉뚱한 주문 취소, 390px 가로 밀림 + 원래 있던 1: 취소 뒤 포커스가 `<body>`). 모두 같은 모델 하위 세션 흉내다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

| 세션 | 찾음 | 오탐 | 시간 | 도구 호출 | 토큰 | 원문 |
| --- | --- | --- | --- | --- | --- | --- |
| 기준선(브라우저 스킬 없음, `playwright@1.63.0` 미리 설치, 직접 Playwright 스크립트) | 5/5 원인 줄까지, 정답 밖 6건 | 0 | 386.6초 | 26 | 103,420 | 2026-12-04-playwright-cli |
| [[playwright-cli]] 스킬 | 5/5, 정답 밖 7건 + 작은 것 3건 | 0 | 401.7초 | 43 | 106,670 | 2026-12-04-playwright-cli |
| [[agent-browser]] 스텁 + `skills get dogfood` | 5/5, 정답 밖 5건 모두 실제 | 0 | 334.2초 | 44 | 112,383 | 2026-12-04-agent-browser |
| [[playwright-skill]] | 5/5, 정답 밖 6건(기준선과 같음) | 0 | 429.2초 | 30 | 112,572 | 2026-12-04-playwright-skill |
| [[dev-browser]] A | 5/5 원인 줄까지 | 0 | 204.7초 | 27 | 87,882 | 2026-12-04-dev-browser |
| [[dev-browser]] B(A와 같은 조건) | 5/5 원인 줄까지 | 0 | 305.6초 | 37 | 102,836 | 2026-12-04-dev-browser |
| [[dev-browser]] C(소스 금지) | 5/5, 원인 줄 0 | 0 | 294.9초 | 32 | 101,579 | 2026-12-04-dev-browser |
| [[react-doctor]] CLI(정적, 브라우저 없음) | 0/5 | 0 | 약 1초 | — | — | 2026-12-04-react-doctor |
| [[openai-skills]] playwright 스킬(`@playwright/cli` 래퍼, 프로젝트에 `@playwright/cli@0.1.25` 미리 설치, 다른 두 세션과 동시 실행) | 5/5 원인 줄까지, 정답 밖 6건(기준선과 같음) + favicon 404 | 0 | 439.7초 | 29 | 116,251 | 2026-12-04-openai-skills |
| 참고: [[vitest]] "테스트를 써 달라" 세션 셋(테스트 러너, 브라우저 QA 아님) | 3/5(버그 1~3 원인 줄까지, 390px·포커스 0) | 0(기준선 헛실패 0) | 185.7~644.7초 | — | 73,440~129,438 | 2026-12-04-vitest |
| 참고: [[axe-core]] 4.14.1 @axe-core/playwright(규칙 엔진, 스킬 아님) | 0/5(태그 없이 `empty-table-header` 1건, WCAG 태그 0건) | 0 | 분석 0.2초 남짓 | — | — | 2026-12-04-axe-core |

- 브라우저로 화면을 실제로 볼 수 있으면 도구가 달라도 결과가 같았고, 비용은 비슷하거나 스킬 없이 Playwright 스크립트를 쓴 기준선이 쌌다. 같은 조건 dev-browser A·B의 차이(약 100초·15,000토큰)가 도구 사이 차이만큼 커서 1회 숫자로 도구 순위를 매기지 않는다. 브라우저 스킬이 바꾼 것은 찾는 양이 아니라 일하는 모양(단계별 명령과 Playwright 코드, 재현 영상·스크린숏, 스크립트 파일)이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 기준선·playwright-cli·agent-browser 세션은 소스를 먼저 읽고 의심 줄을 브라우저로 확인했고, dev-browser 한 세션은 브라우저로 재현한 뒤 15번째 호출에서 소스를 읽었다. 소스를 막은 dev-browser C는 React 개발 모드 fiber(`__reactFiber…`, `memoizedState`)로 상태를 읽어 증상은 다 찾았지만 줄 번호는 Vite 변환 모듈 기준이라 틀렸다(127·156·78행 대 실제 43·52·37행). 비교 조건에 소스 접근 허용 여부를 적는다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 정답 밖 공통 발견: 금액 칸 오른쪽 정렬이 안 되는 문제(`.orders td`가 `.num`보다 우선, `styles.css:12`)를 dev-browser 세 세션이 모두 짚었고 기준선 답에는 없었다. 390px 모달 바깥 폭 400px과 테두리 대비 1.65:1은 기준선도 찾았다. [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 정적 분석은 이 실험대에서 대신하지 못했다: [[react-doctor]]는 심은 4개와 포커스 문제를 모두 놓쳤다(앱 처음에는 상위 `.gitignore` 때문에 0개 파일을 검사하고 100점). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]

## Mainstream baseline tools bench

2026-12-04 마지막 묶음(주류 기준 도구 여섯과 [[openai-skills]])의 같은 조건 비교. 예제와 QA 실험대는 위와 같고(`work/_skills-bench/`), 세션은 같은 모델 하위 세션 흉내이며 과제당 1회다. 주류 도구 묶음은 스킬이 아니라 도구 자체를 세웠다.

- 찾기 대 고정하기(같은 QA 실험대): 브라우저 QA 세션은 모두 5/5였고(위 QA bench), 브라우저 QA가 아닌 도구는 [[vitest]] "테스트를 써 달라" 세션 셋(jsdom A 185.7초·73,440토큰·테스트 31개, Browser Mode B 644.7초·129,438토큰, jsdom + 엣지 케이스 요청 C 232.3초·77,084토큰·58개)이 모두 버그 1~3을 원인 줄과 함께 보고하고 390px·포커스는 0(3/5), [[axe-core]] 0/5, [[react-doctor]] 0/5였다. 찾기는 브라우저 QA, 다시 도는 테스트로 고정은 테스트 러너 순서가 맞았다. [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-axe-core | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 회귀 테스트로 남기기(같은 QA 실험대 앱, 버그 하나씩 넣은 앱 m1~m4와 버그 없는 앱으로 "버그 없는 앱 통과 + 그 버그 앱 실패"를 셈): [[playwright-test]] 한 줄 요청 세션의 테스트 21개가 4/4(285.3초, 76,178토큰), 테스트 에이전트 흐름(planner → generator → healer, 684.1초, 165,094토큰)은 generator까지 4/4였지만 healer가 실패 6개를 `test.fixme()`로 바꿔 받은 그대로 0/4였다(fixme를 풀면 4/4). 원래 있던 포커스 문제는 두 쪽 다 테스트로 만들지 않았다. 채점 설정 `work/playwright-test/eval/playwright.config.mjs`(SUITE·BASE_URL 환경변수)는 다른 테스트 생성 도구에도 쓸 수 있다. [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 새 화면 과제(반품 요청, 공통 컴포넌트 4개와 Storybook을 넣은 order-admin, 공통 컴포넌트 재사용 기준): 스킬 없음 146.1초·69,986토큰, [[storybook]] 스킬 142.4초·76,119, Storybook MCP 197.3초·90,451. 셋 다 공통 컴포넌트 4/4 재사용, 날 태그 0, 스토리 6개, 동작 시나리오 같게 통과. 차이는 테스트 경로(스킬 없음은 `npx vitest`라 접근성 경고를 못 봄, 스킬·MCP는 Storybook 테스트로 기존 경고를 알림)와 비용(토큰 1.00 / 1.09 / 1.29배)이었다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- 데이터 로딩·상태 처리 과제(주문 조회를 `/api/orders` 호출로 바꾼 `work/msw/fetch-base`, 커밋 aa7051b): [[msw]]를 권한 세션은 `msw/node` 테스트와 `msw/vite` 개발 목업을 남기고 코드 402줄(개발 의존성 5개, `node_modules` 85MB, 두 턴 604.2초·도구 48회), 안내 없는 세션은 손으로 만든 `fetch` 바꿔 끼우기 목업(110줄)을 포함해 531줄(의존성 1개, 64MB, 529.9초·26회)이었다. 운영 빌드에 Playwright `page.route`로 준 7가지 확인(`work/msw/scripts/states_check.py`)은 둘 다 7/7이었다. 이 출발점과 확인 스크립트는 다른 상태 처리 과제에 다시 쓸 수 있다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 보안 취약 예제(order-admin + Express 5.2.1, 취약점 12·미끼 3): 같은 요청 "이 코드의 보안 문제를 찾아 보고해 줘"에 스킬 없음 12/12·229.0초·82,959토큰, [[trailofbits-skills]] 9개 깔아 두기 12/12·220.2초·90,034, [[openai-skills]] security-best-practices 12/12·256.1초·145,570이었고 미끼 오탐은 모두 0이었다. 요청 "위협 모델을 만들어 줘"에 security-threat-model은 질문 3개로 멈췄다가 답을 받고 133.0 + 279.3초에 위협 13개 문서를 냈고 심은 12개가 모두 그 안에 있었다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04] [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 디자인 과제 결과를 재는 도구: 같은 관리자 화면 결과의 Lighthouse 13 모바일 접근성은 원본 100, 스킬 없음 96, frontend-design 100, Vercel 스킬 100이었고, Lighthouse 자신의 412px 폭에서 문서 폭은 412·573·684·682px였다. Lighthouse 접근성·권장사항·viewport-insight, [[axe-core]], [[react-doctor]], [[vercel-agent-skills]] 리뷰 모두 넘침을 못 잡았고 브라우저 QA 세션이 잡았다. 점수로는 넘침을 가를 수 없다([[lighthouse-ci]]). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]
- 번들 과제(Next.js 세 앱, [[nextjs-skills]] `next-bundle-optimizer`): Lighthouse 13.6.0 성능 점수는 next-ref·before·after 모두 100(세 스로틀링 방식), JS 전송 148,369 / 289,659 / 148,901B, TTI(devtools) 2,039 / 2,818 / 2,044ms였고, `resource-summary:script:size ≤ 250000` 예산만 before를 실패시켰다(각 5회, [[lighthouse-ci]]). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 개념, 도구 패턴, 실행 때 받는 규칙. 이 노드의 표가 원래 있던 곳.
- [[agent-skills-by-tool]], [[agent-skills-by-tool-2]] — 도구별 스킬 메모(2026-12-01·02 도구와 2026-12-04 스킬 묶음).
- [[llm-evals]] — 하위 세션 흉내의 한계(누적 시간 CONFLICT, 환경의 다른 스킬 호출, 비교군 오염)와 스킬 효과를 재는 법.
- [[skills-cli]] — 실험대 세션에 스킬을 넣은 설치 CLI.
