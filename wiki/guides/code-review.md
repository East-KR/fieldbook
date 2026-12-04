---
name: code-review
description: 코드·PR 리뷰를 에이전트와 함께 할 때 CI·정적 분석·사람 리뷰를 기본으로 두고 어떤 LLM 리뷰 스킬·도구를 얹을지, 무엇을 조심할지 고를 때 읽는다. 같은 12줄 diff에 리뷰 셋을 돌린 비용 비교가 핵심 근거다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-04-gstack, 2026-12-04-claude-plugins-official, 2026-12-04-mattpocock-skills, 2026-12-01-open-code-review, 2026-12-01-ponytail, 2026-12-01-knowledge-work-plugins, 2026-12-04-vercel-agent-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-01-elephant-goldfish-model, 2026-12-01-plannotator, 2026-12-01-promptfoo, 2026-12-01-impeccable, 2026-12-04-superpowers, 2026-12-01-ecc, 2026-12-01-agency-agents, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-02-orca-herdr, 2026-12-01-openagents, 2026-12-01-qmd, 2026-12-01-bifrost, 2026-12-01-mastra, 2026-12-01-distilly, 2026-12-04-react-doctor, 2026-12-04-trailofbits-skills, 2026-12-04-axe-core, 2026-12-04-playwright-test, 2026-12-04-openai-skills]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 기본은 CI의 린트·타입·테스트와 사람 리뷰이고, LLM 리뷰는 그 앞에 붙는 보조다. 코드만 읽는 LLM 리뷰는 렌더링 문제를 놓쳤다: web-design-guidelines 리뷰 네 벌이 실제 390px 넘침 세 건을 모두 놓쳤고, `/ponytail-review`는 같은 포커스 문제를 한쪽에서만 잡았다(각 1회). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 같은 12줄 diff에 리뷰 셋이 같은 결론(막을 문제 없음)을 냈고 비용은 크게 갈렸다: 비교 세션 `code-review` 112.9초·59,088토큰, [[claude-plugins-official]] review-pr 221.0초·65,451, [[gstack]] `/review` 605.1초·188,612(각 1회). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- LLM 리뷰가 잘한 곳은 심은 문제 찾기와 흐름 문제다: [[knowledge-work-plugins]] code-review 8/8, [[open-code-review]] 6종 모두 critical·high, review-pr이 모달 포커스·10px 넘침을 브라우저 없이, addyosmani 감사가 axe 0건 화면에서 4건(입력이 서로 달라 수치는 견주지 않음). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 결정적 부분과 LLM 부분을 나눌 때 믿을 만했다: open-code-review는 파일 선별을 CLI가 하고 지적만 LLM이 해 커버리지 8/8이 드러났고, [[impeccable]] critique는 LLM 리뷰와 탐지기가 서로 놓친 것을 잡았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 가장 큰 주의점: 리뷰 도구가 기본값으로 코드를 다른 모델로 보내거나 키를 찾아 쓴다(gstack `codex_reviews` 기본 켜짐, `ocr`가 셸 rc의 `ANTHROPIC_*`를 읽음). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 가장 큰 빈칸: 정적 분석기·PR 리뷰 봇·호스트 내장 리뷰를 써 본 기록이 없고, 모든 리뷰 실험이 몇십 줄 합성 diff에 1회다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- CI 필수 검사로 린트·타입 검사·테스트(ESLint·Biome·oxlint 같은 린터, `tsc`, 프로젝트 테스트 러너, 브랜치 보호) — 결정적이고 매번 같다. 새 템플릿의 기본 린터·TypeScript 버전은 공식 문서로 확인한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 정적 분석·보안 스캔(CodeQL·GitHub 코드 스캐닝, Semgrep, SonarQube류, 의존성 알림) — LLM 체크리스트가 아니라 규칙 엔진이 필요할 때. (CodeQL·SonarQube류는 Fieldbook 미검증, Semgrep OSS는 아래 Fieldbook 칸에 1회 실측) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 접근성 규칙 엔진(axe-core 등) — 대비·이름 없음 같은 숫자로 떨어지는 규칙은 LLM 리뷰보다 규칙 엔진에 맡긴다. Fieldbook 실측([[axe-core]], 1회): web-design-guidelines 리뷰가 코드로 계산한 칩 대비 3.32:1(실측 3.31)을 axe `color-contrast`는 분석 한 번(0.2초 남짓)에 같은 숫자로 짚었고, 같은 리뷰가 놓친 390px 넘침은 axe도 못 잡았다. [source: 2026-12-04-axe-core | as-of: 2026-12-04]
- 호스트 에이전트의 내장 리뷰(Claude Code의 리뷰·보안 리뷰 명령, Codex의 리뷰 기능 등) — 따로 깔지 않고 커밋 전 셀프 리뷰를 시작한다. 명령 이름은 공식 문서 확인. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- PR 리뷰 봇(GitHub Copilot 코드 리뷰, Claude Code GitHub Actions, CodeRabbit 등) — PR마다 자동 코멘트. 코드가 어느 서비스로 가는지와 비용을 먼저 확인한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 사람 리뷰 체계(작은 PR, PR 템플릿, CODEOWNERS, 체크리스트) — LLM 리뷰는 이것을 대신하지 않는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- UI 변경은 렌더링 확인(Playwright 뷰포트 시험·스크린샷, 시각 회귀) — 코드만 읽는 리뷰가 놓친 레이아웃 문제를 잡는다. 세부는 `guides/fe-qa.md`. 에이전트에게 Playwright Test로 회귀 테스트를 쓰게 한 것은 Fieldbook이 1회 쟀다([[playwright-test]], 넣은 회귀 4/4). 뷰포트 시험·스크린샷 비교·시각 회귀 서비스는 Fieldbook 미검증. [source: 2026-12-04-playwright-test | as-of: 2026-12-04] [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 커밋 전 로컬 변경을 리뷰 에이전트 몇 개로 볼 때 → [[claude-plugins-official]] `pr-review-toolkit` `review-pr`: 12줄 diff에 221.0초·65,451토큰으로 다른 둘과 같은 결론, 52줄 모달 diff에서 취소 뒤 포커스 `body`와 408px 미만 10px 넘침을 브라우저 없이 찾아 headless로 둘 다 맞았다(701.2초). 이 플러그인만이면 명령·에이전트 파일뿐이다(추정). install_risk medium, 근거 one-run(1회). 이름이 같은 `code-review` 플러그인은 GitHub PR 전용이다(실행 안 함). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 같은 diff를 가장 싸게 볼 때 → [[mattpocock-skills]] `code-review`(Standards·Spec 두 하위 에이전트): gstack 글의 비교 세션이 스스로 불러 112.9초·59,088토큰에 같은 결론을 냈다(1회, 의도한 실행이 아님). install_risk medium. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- 리뷰 대상 선별과 경로별 팀 규칙을 저장소에 고정할 때 → [[open-code-review]] 위임 모드: 13개 중 8개 파일을 LLM 없이 골라 커버리지 8/8, 심은 문제 6종 모두 critical·high, XSS 2건 브라우저 재현(1회). 지적의 질은 호스트 모델 몫이고 위임 결과 JSON은 직접 검증해야 했다. 바이너리 61MB, install_risk high(아래). [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 커넥터 없이 스킬 하나로 PR diff를 볼 때 → [[knowledge-work-plugins]] engineering `code-review`: 합성 React diff 67줄에 심은 문제 8/8(162.9초·63,025토큰, 1회, 흉내). 리뷰 축에 접근성이 없어 FE 팀은 축을 더해 쓴다. install_risk medium(역할 플러그인을 켤 때). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 군더더기·의존성 기준의 싼 리뷰 → [[ponytail]] `/ponytail-review`(118~160초): 한쪽에서 포커스 문제를 줄 번호와 찾았지만 같은 문제가 있는 다른 쪽에는 Ship을 냈다. `Not checked:`를 스스로 적는 형식이다. headless 확인과 함께만(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 접근성 흐름 감사 → [[addyosmani-agent-skills]] `/accessibility-engineering`: axe-core 위반 0건 화면에서 흐름 문제 4건을 WCAG 기준과 함께 찾고 headless로 모두 맞았다(187.3초, 1회). install_risk medium(감사 스크립트, 아래). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- UI 세부 규칙 리뷰 → [[vercel-agent-skills]] web-design-guidelines(규칙 스킬만 넣을 때): 포커스 `BODY` 4/4, 대비 1.65·3.32는 측정과 맞았지만 390px 넘침 세 건은 모두 놓쳤다(214.1초·89,878토큰, 1회). react-best-practices 성능 리뷰는 불필요한 `useMemo`를 말렸다(66.8초). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 사람이 단 diff·계획 코멘트를 에이전트에게 넘길 때(반대 방향) → [[plannotator]]: 줄 코멘트를 "unverified review input"으로 넘겨 판정 뒤 고치게 한다(1회). install_risk high(아래). 구현 전 명세 리뷰는 [[elephant-goldfish-model]](맥락 없는 리뷰어가 심은 빈틈 3/3, 두 라운드 35건, install_risk low, 1회). [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 큰 변경을 브라우저로 재현까지 시킬 때만 → [[gstack]] `/review`·`/qa`: 리뷰는 같은 결론에 시간 5.4배·토큰 3.2배였고 `/qa`는 심은 버그 2개를 원인 줄까지 찾아 고쳤다(첫 답 652.1초). setup 62.44초·2.2GB, install_risk high, 근거 one-run. 작은 diff 리뷰에는 쓰지 않는다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- LLM이 만드는 문구·JSON이 앱에 있으면 → [[promptfoo]]: 키 없는 결정적 어서션 30케이스 약 1.2초, 실패 시 exit=100·JUnit XML로 PR 게이트가 됐다(고정 답, 1회). 코드 리뷰가 아니라 프롬프트 회귀 게이트다. install_risk high(아래). [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- React 코드의 흔한 실수를 결정적으로 거를 때 → [[react-doctor]] CLI(`--no-score --no-supply-chain`, 작은 앱 1벌 1초 안쪽): Fieldbook React 결과물 78벌에서 17벌·27건, 앱 코드 지적 19건 중 11건이 맞고 8건은 실제 문제가 아니었다(`prefer-tag-over-role` 6건). 직접 만든 안티패턴은 9개 중 7개를 잡았지만 동작·레이아웃은 못 잡았다(QA 실험대 0/5, 390px 넘침 0/2). 점수를 목표로 삼지 말고 의미 없는 규칙은 끈다. 감사·계획은 improve-react 스킬. 기본 실행은 진단·저장소 이름을 바깥 점수 API로 보낸다([[cautions]] 27번). install_risk medium, 근거 one-run(1회). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 보안 리뷰를 에이전트에 맡길 때 → 작은 JS 코드는 스킬 없이도 12/12였으니 기본은 LLM 리뷰 + 재현, 기록·CI가 필요하면 [[trailofbits-skills]] semgrep(프로젝트 밖에서 실행, `filesScanned` 확인) + fp-check를 이름으로 부른다: 같은 예제(취약점 12, 미끼 3)에 "이 코드의 보안 문제를 찾아 보고해 줘"를 주자 스킬 9개 세션(220.2초)과 스킬 없는 세션(229.0초)이 모두 12/12·미끼 오탐 0이었고, 스킬 쪽은 SKILL.md를 읽고도 직접 리뷰를 골랐다. 이름을 넣은 요청에서만 승인 단계·`scans.json`·SARIF와 fp-check(Semgrep 24건 → 진짜 2·오탐 22, 맞게 판정)가 돌았다. Semgrep 단독은 4/12 + 부분 1·미끼 오탐 1. 비용 1.55배·캐시 읽기 4.5배·폴더 안 `.venv` 586MB, install_risk medium, 근거 one-run(1회). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 보안 리뷰를 버그 목록이 아니라 위협 모델 문서로 남길 때 → [[openai-skills]] security-threat-model: 취약 예제에서 심은 12개를 위협 13개(critical 2, high 6, medium 3, low 2) 안에 모두 넣고 미끼 3개를 위협 아님으로 적었다. 보고 전에 배포 환경 질문 3개로 멈췄고 개발자 답(사내망 전용, role)이 우선순위를 바꿨다. 133.0 + 279.3초, 질문에 답할 사람이 필요하다. 이 스킬 자체는 스크립트가 없다(카탈로그 전체 install_risk medium), 근거 one-run(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 일반 보안 점검의 발견 수는 스킬과 상관없이 같았다: 같은 요청에 스킬 없음·[[trailofbits-skills]]·[[openai-skills]] security-best-practices 모두 12/12·미끼 오탐 0이었고, best-practices는 보고서 파일 형식을 주는 대신 토큰 1.75배였다(145,570 대 82,959, 1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04] [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[superpowers]] — 개발 절차 묶음(dev-workflow)이다. 최종 리뷰어(opus)의 브라우저 동작 지적은 절반만 재현됐고, 리뷰만 쓰려고 깔 근거가 없다. 절차는 `guides/dev-workflow.md`. [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[ecc]] — `/code-review`·`react-reviewer` 에이전트가 있지만 한 번도 돌리지 않은 스킬 328개 하네스다(docs-only). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[agency-agents]] — Code Reviewer 역할 파일은 돌려 보지 않았고 호스트 리뷰 명령과 겹친다(goals 없음). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[taste-skill]], [[ui-ux-pro-max]] — 페이지를 새로 짓거나 다듬는 UI 디자인 스킬(ui-design)이다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- [[orca]], [[openagents]] — 여러 에이전트 운영 앱(agent-ops)이다. Orca의 diff 리뷰 화면은 문서로만 봤고 기본 실행 플래그가 승인 우회다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[agentshield]] — 에이전트 설정 파일(settings.json, 훅) 정적 검사(agent-safety)이지 앱 코드 리뷰가 아니다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[qmd]], [[bifrost]], [[mastra]] — 문서 검색(context-cost)과 LLM 앱 도구(llm-app)다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[distilly]] — 사람을 흉내 내는 스킬 생성기다. 팀 리뷰 기준을 뽑는 구조만 아이디어로 빌릴 수 있고 리뷰 도구로 쓰지 않는다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Avoid or be careful

- LLM 리뷰의 "Ship"·"문제 없음"을 통과 판정으로 쓰지 않는다. 한쪽만 잡은 `/ponytail-review`, 넘침을 놓친 web-design-guidelines, 절반만 재현된 superpowers 리뷰어처럼 브라우저 동작 추론이 흔들렸다. 테스트·렌더링으로 확인한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- gstack(high): 다른 모델 리뷰 `codex_reviews`가 기본 켜짐이라 Codex가 있으면 코드·diff를 보낸다, [[cautions]] 22번(`gstack-config set codex_reviews disabled`). `./setup`은 묻지 않고 전역 훅을 넣고 `brew install coreutils`를 돌릴 수 있다, [[cautions-medium-2]] 136·137번. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- open-code-review(high): 설정이 없으면 환경변수와 셸 rc의 `export ANTHROPIC_*`를 키로 쓴다, [[cautions]] 7번. `install.sh`는 필요하면 sudo로 `/usr/local/bin`에 쓴다, [[cautions-medium]] 121번. `ocr config`로 제공자를 먼저 정하거나 `env -i`·가짜 HOME 래퍼로 돌리고, 릴리스 바이너리를 `sha256sum.txt`로 맞춘다. 테스트 파일은 기본으로 리뷰하지 않는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- claude-plugins-official `security-guidance`는 자격 증명이 있으면 턴마다 diff·관련 파일을 Opus로 보내 리뷰하고([[cautions-medium-2]] 141번), 없어도 433MB venv를 받는다(142번). `SECURITY_GUIDANCE_DISABLE=1` 또는 `ENABLE_CODE_SECURITY_REVIEW=0`을 정하고 켠다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- plannotator(high): `annotate`가 사내 이름 주소를 Jina Reader로 넘긴다, [[cautions]] 21번(`PLANNOTATOR_JINA=0`). promptfoo(high): `promptfoo view`가 모든 인터페이스에 인증 없는 API로 열린다, [[cautions]] 23번(공용망에서 띄우지 않음, `PROMPTFOO_DISABLE_TELEMETRY=1`로도 이벤트 1건이 남음, [[cautions-medium]] 98번). [source: 2026-12-01-plannotator | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- addyosmani `audit-a11y.sh`는 `npx --yes`로 받은 axe CLI가 `chromedriver: 'latest'`와 Chrome을 묻지 않고 받는다, [[cautions-medium-2]] 139번(axe-core를 Playwright 페이지에 주입). vercel 스킬 9개를 통째로 깔면 `vercel-cli-with-tokens`가 토큰 값을 대화에 남긴다, [[cautions]] 25번(규칙 스킬만 `--skill`로). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 리뷰 스킬은 에이전트 전체 권한으로 돌고 skills CLI는 기본으로 사용 기록을 보낸다, [[cautions-medium]] 94·102번. 이름이 같은 리뷰가 여럿이니(`code-review` 스킬, `code-review` 플러그인) 무엇이 실제로 불렸는지 확인한다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 정적 도구의 "No issues found"를 믿기 전에 검사한 파일 수를 본다: [[react-doctor]]는 상위 `.gitignore`에 걸린 폴더에서 "Scanned 0 files"인데 100점·`complete: true`였다([[cautions-low-2]] 380번). 정적 리뷰 계열(web-design-guidelines, improve-react 감사)은 둘 다 취소 뒤 포커스를 짚고 390px 넘침을 놓쳤으니 화면을 여는 도구와 짝짓는다(guides/fe-qa.md). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 보안 스캔의 "성공"을 믿기 전에 검사한 파일 수를 본다: [[trailofbits-skills]] `run-scans.sh`(556행 `for g in $includes`)는 프로젝트 루트의 `vite.config.js`가 `--include=*.js`를 대신해 JS 룰셋이 12개 중 7개 파일만 보고 "9개 스캔 성공"을 냈고 하위 세션은 "The server scan flagged nothing"으로 읽었다([[cautions-medium-2]] 174번, 재현). semgrep 스킬은 외부 룰 저장소를 버전 없이 받고(388번) Semgrep은 `--metrics=off`에도 익명 ID를 쓴다([[cautions-low-2]] 387번). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Compared on the same bench

- 같은 12줄 기준선 diff(과제 1 기간 필터): [[gstack]] `/review` 605.1초·188,612토큰·도구 39, [[claude-plugins-official]] review-pr 221.0초·65,451·9, 비교 세션 `code-review`([[mattpocock-skills]]) 112.9초·59,088·8. 결론은 모두 막을 문제 없음이었고 기준선 세션이 이미 밝힌 한계(뒤집힌 기간 안내 없음)를 다시 찾았다. 각 1회. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 비교 세션은 환경의 `code-review` 스킬을 스스로 불러 '스킬 없는' 비교군이 오염됐다([[llm-evals]]). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- 같은 기준선 코드의 접근성: axe-core 4.13.0 위반 0건, addyosmani 감사 고칠 것 4건·가벼운 것 4건(headless로 모두 맞음), `/ponytail-review` 포커스 1건. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 같은 관리자 화면 네 벌의 web-design-guidelines UI 리뷰: 취소 뒤 포커스 4/4와 대비 수치는 맞혔고, 틀린 지적 둘은 모두 레이아웃 예측이었으며 실제 390px 넘침 세 건은 모두 놓쳤다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 입력이 달라 위와 견주지 않는 것: open-code-review(13파일 브랜치, 6종 모두 잡음), knowledge-work-plugins(67줄 diff, 8/8). [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 같은 보안 예제(order-admin + Express 5.2.1, 취약점 12·미끼 3, 각 1회): 스킬 없음 12/12·229.0초, [[trailofbits-skills]] 스킬 9개 깔아 두기 12/12·220.2초, semgrep+fp-check 이름 불러 쓰기 355.7초(fp-check 판정 24/24 맞음), Semgrep 단독 4/12 + 부분 1·미끼 오탐 1. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 같은 보안 예제의 OpenAI 스킬(각 1회): [[openai-skills]] security-best-practices 12/12·256.1초·145,570토큰(스킬 없음 229.0초·82,959), security-threat-model 질문 3개 뒤 위협 13개 문서에 12/12. 표는 [[agent-skills-bench]]. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 대비 같은 숫자 규칙: [[vercel-agent-skills]] web-design-guidelines 리뷰의 3.32:1(실측 3.31)과 [[axe-core]] `color-contrast`가 같은 숫자였다. 숫자로 떨어지는 대비는 axe에, LLM 리뷰는 흐름 문제에 쓰는 분업이 맞았다(1회). [source: 2026-12-04-axe-core | as-of: 2026-12-04]

## Not covered

- 결정적 정적 분석·보안 스캐너 가운데 CodeQL, Semgrep Pro, SonarQube류와 린터 규칙 설정을 써 본 기록이 없다. Semgrep OSS는 2026-12-04 trailofbits-skills 글에서 한 예제에 처음 돌렸다(was Semgrep도 기록 없음 until 2026-12-04, per 2026-12-04-trailofbits-skills).
- PR 리뷰 봇과 호스트 내장 리뷰 명령의 품질·비용 실측이 없다. GitHub PR 전용 code-review 플러그인, open-code-review의 키가 필요한 전체 모드도 돌리지 않았다.
- 큰 diff, 실제 팀 PR, 백엔드·다른 언어 코드에서의 리뷰 품질과 반복 측정이 없다. 모든 실험이 몇십 줄 합성 diff에 1회다.
- 지적이 많을 때 사람이 고르는 부담(지적 피로)과 리뷰 봇 비용을 재지 않았다.

위 빈칸은 일반 지식·웹 검색으로 보완한다.
