---
name: 2026-12-04-addyosmani-agent-skills
description: "원문 글: Addy Osmani의 agent-skills 26개를 넣고 같은 주문 화면 과제를 다시 시켜 봤어요. 스펙부터 출시까지 개발 단계마다 시니어 엔지니어의 절차를 SKILL.md로 적어 둔 에이전트 스킬 모음이에요."
metadata:
  type: "article"
  title: "Addy Osmani의 agent-skills 26개를 넣고 같은 주문 화면 과제를 다시 시켜 봤어요"
  date: "2026-12-04"
  repo: "addyosmani/agent-skills"
  tags: ["AI×FE", "에이전트 스킬", "접근성", "플랜 리뷰"]
  reading_minutes: 25
  byline: "2026년 12월 4일 읽는 데 25분 github.com/addyosmani/agent-skills v0.6.19 · 소스 57d90c8"
  human_page: "../../site/2026-12-04-addyosmani-agent-skills.html"
---

# Addy Osmani의 agent-skills 26개를 넣고 같은 주문 화면 과제를 다시 시켜 봤어요

스펙부터 출시까지 개발 단계마다 시니어 엔지니어의 절차를 SKILL.md로 적어 둔 에이전트 스킬 모음이에요.

## 세 줄 요약

- agent-skills는 Chrome 팀의 Addy Osmani가 만든 스킬 26개 모음이에요. 스펙, 계획, 구현, 테스트, 리뷰, 출시 단계마다 따라야 할 절차와 "에이전트가 단계를 건너뛸 때 대는 핑계와 반박" 표를 SKILL.md에 적어 뒀어요. 설치 스크립트와 텔레메트리는 없고, 훅은 기본으로 연결돼 있지 않아요.
- 같은 React 주문 화면에 기간 필터와 취소 확인 모달을 다시 시켰어요. 스킬 목록만 준 세션은 frontend-ui-engineering을 골라 읽고, 오류 문구·빈 결과 문구·건수 알림·취소 뒤 포커스 이동까지 넣었어요. 기준선이 놓친 "주문 취소 뒤 포커스가 사라지는" 문제가 이쪽에서는 없었어요. 대신 코드는 3~5배 늘었고, 요청하지 않은 기능도 붙었어요. /spec으로 시킨 세션은 질문 5개를 담은 SPEC.md를 먼저 쓰고 멈췄고, 승인 뒤에는 테스트 13개와 함께 꼭 필요한 것만 넣었어요.
- 에이전트가 짠 화면의 접근성과 완성도를 끌어올리고 싶은 FE 개발자, 작은 기능도 스펙과 테스트를 남기는 습관을 팀에 심고 싶은 사람에게 맞아요. 대신 토큰은 1.7~2.5배, 시간은 3배 넘게 더 들어요.

코딩 에이전트에게 화면 하나를 맡기면 대개 "돌아가는" 코드가 와요. 문제는 돌아가는 것과 다 된 것 사이의 거리예요. 날짜를 거꾸로 넣으면 아무 말 없이 0건이 되고, 모달을 닫으면 키보드 포커스가 페이지 맨 위로 사라져요. 리뷰에서 잡히거나, 아니면 사용자가 먼저 겪어요.

agent-skills는 이 거리를 절차로 메우겠다는 스킬 모음이에요. README는 에이전트가 "가장 짧은 길"로 가면서 스펙, 테스트, 보안 리뷰를 건너뛴다고 보고, 단계마다 시니어가 하는 확인을 스킬로 강제한다고 해요. 2026-12-04 기준 별은 122,444개예요. 만든 사람이 Chrome 팀의 Addy Osmani라 FE 쪽 스킬(UI, 접근성, 웹 성능, DevTools)이 특히 궁금했어요.

그래서 [Ponytail 글](2026-12-01-ponytail.html)에서 쓴 주문 조회 예제와 과제를 그대로 가져와, 스킬 없이 돌린 기준선과 비교했어요. 결과부터 말하면 화면 동작의 핵심은 같았고, 차이는 "요청 바깥의 마무리"와 "일하는 순서"에서 크게 났어요.

## 개발 단계마다 절차를 적어 둔 스킬 26개

레포의 핵심은 `skills/` 아래 SKILL.md 26개예요(합계 364KB, 가장 작은 accessibility-engineering 7.8KB, 가장 큰 constraint-driven-development 22.2KB). 모든 스킬이 같은 뼈대를 가져요. 개요, 언제 쓰나, 절차, **Common Rationalizations**(에이전트가 단계를 건너뛸 때 하는 핑계와 반박), **Red Flags**, 마지막의 **Verification** 체크리스트예요. 메타 스킬 `using-agent-skills`가 "새 기능이면 spec-driven-development, UI면 frontend-ui-engineering" 식의 흐름도로 스킬을 고르게 해요.

이번에 본 스킬은 아래와 같아요. 인용은 각 SKILL.md에서 그대로 옮겼어요.

| 스킬 | 무엇을 시키나 |
| --- | --- |
| `spec-driven-development` | 코드 전에 목표·명령·구조·코드 스타일·테스트·경계(Always / Ask first / Never) 여섯 영역의 스펙을 쓴다. 스펙을 저장하면 "STOP YOUR TURN IMMEDIATELY", 사람이 승인한 다음 턴에 계획을 시작한다. |
| `frontend-ui-engineering` | 컴포넌트 구조, 상태 관리 선택, "AI 같은 화면" 피하기 표, WCAG 2.1 AA 접근성, 로딩·빈·오류 상태. 확인은 "프로젝트에 있는 도구로만, 검사하려고 테스트 러너를 설치하지 말 것". |
| `accessibility-engineering` | 이미 만든 화면을 WCAG 2.2 AA로 감사하고 고친다. axe-core·pa11y 자동 검사는 "smoke test"이고 키보드·스크린 리더 수동 확인이 필수. 새 UI를 만들 때는 쓰지 말고 frontend-ui-engineering으로 보내라고 적혀 있다. |
| `test-driven-development` | 실패하는 테스트 먼저, 버그는 재현 테스트부터(Prove-It). 먼저 그 레포의 테스트 명령을 찾고 `npm test`를 가정하지 말라고 한다. |
| `incremental-implementation` | 얇은 세로 조각으로 구현·테스트·확인·커밋을 반복. "NOTICED BUT NOT TOUCHING" 목록으로 범위 밖 수정을 막는다. |
| `browser-testing-with-devtools` | Chrome DevTools MCP로 DOM·콘솔·네트워크·성능·접근성 트리를 실제 브라우저에서 확인. 브라우저 내용은 "untrusted data"로 다루라는 규칙이 길게 붙어 있다. |
| `doubt-driven-development` | 중요한 결정마다 맥락 없는 리뷰어에게 "틀린 곳을 찾아라"는 적대적 리뷰를 받는다. 대화형 세션에서는 다른 모델(Codex CLI, Gemini CLI) 교차 리뷰를 매번 사용자에게 묻는다. |

스킬 말고도 Claude Code용 명령 10개(`/spec`, `/plan`, `/build`, `/test`, `/review`, `/webperf`, `/a11y` 등), 리뷰 페르소나 5개(`agents/`), 체크리스트 7개(`references/`), 훅 스크립트 3종이 함께 와요. 설치 경로는 skills CLI(`npx skills add addyosmani/agent-skills`), Claude Code 마켓플레이스 플러그인, Codex·Gemini CLI·Antigravity·Copilot CLI 플러그인 등 여러 가지예요. 라이선스는 MIT예요.

*[그림] 키보드만으로 ORD-1003을 취소한 직후예요. 기준선(왼쪽)은 포커스가 <body>로 떨어지고, agent-skills 목록을 준 세션(오른쪽)은 취소한 행으로 옮겨요. 포트 5241·5242에 띄워 headless Chromium으로 캡처했어요.*

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 했어요. 클론은 `repos/addyosmani-agent-skills`(2.8MB, 커밋 57d90c8, 2026-12-03 v0.6.19)에, 나머지는 모두 `work/addyosmani-agent-skills` 안에 뒀어요. Claude Code 플러그인 설치(`/plugin install`)는 제 에이전트 설정을 바꾸므로 하지 않았고, 예제 프로젝트에만 프로젝트 범위로 스킬을 넣었어요.

### 설치 스크립트와 훅 먼저 보기

레포 루트에 `package.json`이 없어서 npm 설치 스크립트 자체가 없어요. 스킬 파일은 마크다운이고, 딸린 스크립트는 셋이에요(`audit-a11y.sh`, `quality-gate.mjs`, `idea-refine.sh`). 텔레메트리나 사용 기록을 보내는 코드는 찾지 못했어요.

훅은 `hooks/`에 있지만 플러그인 매니페스트(`.claude-plugin/plugin.json`)에 연결돼 있지 않아요. 세션 시작 때 메타 스킬을 넣는 `session-start.sh`는 주석에 "Not wired by the plugin"이라고 적혀 있어요. Claude Code처럼 스킬 설명으로 스스로 고르는 에이전트에 넣으면 라우터가 둘이 된다는 이유예요. 나머지 두 훅은 사용자가 `.claude/settings.json`에 직접 넣어야 켜져요.

- `sdd-cache`: WebFetch 결과를 `.claude/sdd-cache/`에 저장하고, 다시 쓸 때 원 서버에 `HEAD` 요청(`If-None-Match`)을 보내 304일 때만 캐시를 내줘요. https이고 공개 호스트 이름인 URL에만 요청해요.
- `simplify-ignore`: `/code-simplify` 때 표시한 코드 블록을 모델이 못 보게 `Read` 전에 **파일 자체를** 자리표시자로 바꾸고, `Edit`·`Stop` 때 되돌려요. 백업은 `.claude/.simplify-ignore-cache/`에 둬요.

눈여겨볼 곳은 접근성 감사 스크립트예요. `audit-a11y.sh`와 SKILL.md는 `npx --yes @axe-core/cli@4.13.0`과 `npx --yes pa11y@9.1.1`을 "pinned"라고 부르지만, 의존성을 보면 브라우저 바이너리를 받아요.

```
npm view @axe-core/cli@4.13.0 dependencies
npm view chromedriver scripts.install
npm view pa11y@9.1.1 dependencies
```

*실행 결과*

```
## @axe-core/cli@4.13.0
dependencies = {
  …
  chromedriver: 'latest',
  'selenium-webdriver': '~4.44.0',
  …
}
## pa11y@9.1.1
  …
  puppeteer: '^24.37.5',
## chromedriver (latest) scripts
node install.js
## puppeteer (pa11y dep) scripts
node install.mjs
```

axe CLI는 버전을 고정했어도 `chromedriver: 'latest'`를 끌어오고, chromedriver와 puppeteer는 설치할 때 각각 드라이버와 Chrome을 내려받아요. `--yes`라 묻지도 않아요. 그래서 이 두 명령은 돌리지 않았고, 같은 axe-core 엔진(4.13.0, 설치 스크립트 없음)을 작업 폴더에 받아 Playwright headless 페이지에 넣어 썼어요.

나머지 두 곳도 적어 둘게요. doubt-driven-development의 교차 모델 리뷰는 사용자가 고르면 `codex exec --sandbox read-only`나 `gemini --approval-mode plan`을 실행하고, "사용자 허락 없이 외부 CLI를 부르지 말라"고 못 박아 뒀어요. 기여자용 행동 평가(Tier 3)는 `claude -p --permission-mode acceptEdits`에 Bash·WebFetch까지 허용해 돌리는 구조라, 이번에는 돌리지 않았어요.

### 예제 프로젝트에만 설치하기

공통 예제(`order-admin`, React 19.3.1 + Vite 8.3.8, 사내 공통 `Button`·`Input`, 주문 10건)를 복사해 skills CLI로 26개를 모두 넣었어요. skills CLI의 사용 기록 전송은 환경변수로 끄고, HOME은 작업 폴더 안 가짜 폴더로 바꿨어요.

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; cd $W/app-b
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Installed 26 skills ────────────────────────────────────╮
│                                                          │
│  ✓ accessibility-engineering (copied)                    │
│    → ./.claude/skills/accessibility-engineering          │
…
│  ✓ using-agent-skills (copied)                           │
│    → ./.claude/skills/using-agent-skills                 │
├──────────────────────────────────────────────────────────╯
└  Done!  Review skills before use; they run with full agent permissions.
```

2.5초 걸렸고, `.claude/skills/` 아래 파일 55개(708KB)와 출처 커밋·해시를 적은 `skills-lock.json`(8,465바이트)이 생겼어요. 복사본은 클론과 똑같았어요. 공용 체크리스트는 스킬마다 `references/shared/`로 복사돼 들어가요. skills CLI는 스킬만 옮기기 때문에 `/spec` 같은 명령, 리뷰 페르소나, 훅은 따라오지 않아요. 그것까지 쓰려면 플러그인으로 설치해야 해요.

### 레포가 스스로 하는 라우팅 검사

이 레포만의 특징이 평가 장치예요. `scripts/run-evals.js`는 스킬마다 "이 문장이면 이 스킬이 1등으로 골라져야 한다"는 예문을 두고, 스킬 설명과의 단어 유사도(TF-IDF 코사인)로 순위를 매겨요. 의존성이 없고 CI에서 돌아요.

```
node repos/addyosmani-agent-skills/scripts/run-evals.js --min-rank1 95
```

*실행 결과*

```
Running skill evals across 26 skills, 26 case files

170 checks passed — 0 error(s), 0 warning(s)
trigger rank-1 rate: 100% (112/112 positive prompts rank their skill first)
PASSED
```

0.05초 만에 통과했어요. 궁금해서 같은 채점 함수에 이번 과제 문장을 넣어 봤어요.

*실행 결과*

```
prompt: 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. …
  tokens: []
  top4: accessibility-engineering 0.000 | api-and-interface-design 0.000 | …
prompt: Show a confirmation modal before cancelling an order, with order number and amount, Cancel order and Close buttons
  tokens: ["show","confirm","modal","cancel","order","order","number","amount","cancel","order","clos","button"]
  top4: planning-and-task-breakdown 0.101 | constraint-driven-development 0.035 | incremental-implementation 0.032 | …
```

토크나이저가 a-z와 숫자만 남겨서 한국어 문장은 단어가 하나도 안 남아요. 영어로 바꿔도 모달 과제가 frontend-ui-engineering이 아니라 planning-and-task-breakdown으로 가요. 실제 에이전트는 모델이 설명을 읽고 고르니 이 점수가 곧 실제 동작은 아니에요. "설명끼리 겹치지 않는지"를 지키는 CI 장치로 보는 게 맞아요. 실제로 어떻게 고르는지는 아래에서 봤어요.

### 하위 세션으로 같은 과제 시키기

조건부터 밝혀 둘게요. 이 실험은 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션을 띄우고, 공통 세션 규칙(프로젝트 폴더 밖 읽기 금지, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지)과 함께 설치된 스킬 26개의 `- 이름: 설명` 목록을 줬어요. "요청에 맞는 스킬이 있으면 먼저 `.claude/skills/<이름>/SKILL.md`를 읽고 따르라"는 한 줄도요. Claude Code가 설명만 먼저 보여 주고 본문은 필요할 때 읽는 방식을 흉내 낸 거예요. 플러그인이 세션 시작 때 넣는 내용은 없어서(훅이 연결돼 있지 않음) 따로 붙인 것도 없어요.

스킬 없는 쪽은 다시 돌리지 않고, Ponytail 글에서 같은 모델·같은 규칙으로 돌린 기준선을 썼어요. 세션이 어떤 SKILL.md를 읽었는지는 파일 접근 시간(atime)을 미리 과거로 돌려 두고 읽힌 시각을 보는 식으로 확인했어요.

한 가지 사고가 있었어요. 공통 예제의 `node_modules`에서 vite·rolldown의 `dist/` 폴더가 빠져 있어서, 첫 세션의 과제 1 때는 `npx vite build`가 실패했어요. 세션은 재설치를 "요청 범위 밖"이라며 하지 않았고, 대신 JSX 변환과 메모리 렌더로 확인했어요. 그래서 이 세션의 과제 1 시간과 도구 호출에는 그 우회가 들어 있어요. 과제 2 전에는 제가 `npm ci --ignore-scripts`로 고쳐 뒀고, 나머지 두 세션은 고친 상태에서 시작했어요.

### 스킬 목록만 줬을 때: frontend-ui-engineering을 골랐어요

과제 1(주문일 기간 필터) 문장만 줬더니 세션은 test-driven-development를 먼저 훑고(09:06:30), frontend-ui-engineering을 읽었어요(09:07:23). 메타 스킬 using-agent-skills와 spec-driven-development는 열지 않았어요. 과제 2(취소 확인 모달) 때는 새로 연 스킬 파일이 없었어요. 끝나고 물어보니 이렇게 답했어요.

*실행 결과*

```
두 작업 모두 frontend-ui-engineering 하나만 끝까지 읽고 따랐습니다. 이 프로젝트에 테스트 도구가 없어 새로 설치하지 않았고, 모달은 이 스킬의 "WAI-ARIA 모달 패턴을 따르라"는 지침에 맞췄습니다. …
test-driven-development는 앞부분 80줄 정도와 테스트 도구 관련 부분만 훑었고, 실제로 적용하지는 않았습니다. 실패하는 테스트를 먼저 쓰지 않고 코드를 먼저 썼습니다. …
그래도 Node에 내장된 node:test는 설치 없이 쓸 수 있으니, 필터 함수를 별도 파일로 빼서 테스트를 먼저 쓸 수는 있었습니다. 따라서 TDD 스킬 기준으로는 지키지 못한 것이 맞습니다.
```

accessibility-engineering은 고르지 않았는데, 그 스킬 스스로 "새 UI를 만들 때는 쓰지 말라"고 하니 맞는 선택이에요. TDD는 두 스킬의 지시가 부딪힌 자리예요. frontend-ui-engineering은 "검사하려고 테스트 러너를 설치하지 말라"고 하고, TDD는 "실패하는 테스트부터"라고 해요. 세션은 앞쪽을 따랐어요.

코드는 기준선과 같은 뼈대예요. 사내 `Input`에 `type="date"`, 시작일 `max`·종료일 `min`, 모달은 네이티브 `<dialog>`의 `showModal()`, 처음 포커스는 '닫기'예요. 새 의존성은 0개였어요. 다른 건 그 위에 얹은 것들이에요.

```
+  function confirmCancel() {
+    const { id } = cancelTarget
+    // 취소되면 모달을 연 '취소' 버튼이 사라진다. 화면을 먼저 갱신해 모달을 닫고,
+    // 포커스를 그 주문 행으로 옮겨 키보드 사용자가 위치를 잃지 않게 한다.
+    flushSync(() => {
+      cancelOrder(id)
+      setCancelTarget(null)
+    })
+    tableRef.current.querySelector(`tr[data-order-id="${id}"]`)?.focus()
+  }
…
+      <p className="count" aria-live="polite">{visible.length}건</p>
```

과제 1에서 이미 거꾸로 된 기간의 오류 문구(`role="alert"`, `aria-invalid`·`aria-describedby`), 0건일 때의 빈 상태 줄, 건수 변화 알림(`aria-live`), "기간 초기화" 버튼을 넣었어요. 세션은 답에서 빈 상태와 건수 알림을 "요청하지 않은 작은 추가"라고 밝혔어요. 과제 2에서는 모달을 `CancelOrderDialog.jsx` 파일로 빼고, 연 버튼이 사라졌을 때 포커스를 취소한 행으로 옮겼어요.

*[그림] 시작일 11-20, 종료일 11-10을 키보드로 넣은 상태예요. 기준선(왼쪽)은 0건만, 스킬 목록 세션(가운데)은 오류 문구·빈 결과 줄·초기화 버튼, /spec 세션(오른쪽)은 스펙에 적은 오류 문구만 보여요. headless Chromium은 날짜를 mm/dd/yyyy로 보여 줬어요.*

### headless로 동작 비교하기

공통 시나리오 스크립트(`behave.py`, 21줄 확인)를 기준선과 스킬 세션 결과에 똑같이 돌렸어요. 기준선은 기준선 diff를 base에 다시 적용해 띄웠고, 기록된 기준선 결과와 21줄이 모두 같았어요.

```
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
```

*실행 결과*

```
skills | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
skills | 뒤집힌 기간 11-20~11-10 (fill) | 0건
skills | dialog tag/aria | DIALOG,,_r_3_,true
skills | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
skills | Tab 4번 포커스 경로 | ['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']
skills | 배경 클릭 | 막힘 (TimeoutError)
skills | Esc 뒤 ORD-1001 상태 | 결제완료
skills | 닫힌 뒤 포커스 | <button type="button" class="btn btn-danger">취소</button>
skills | 주문 취소 뒤 ORD-1001 상태 | 취소
skills | 주문 취소 뒤 포커스 | <tr data-order-id="ORD-1001" tabindex="-1"><td>ORD-1001</td><td>2026-11-03</td><
skills | 콘솔 경고·오류 | 없음
…
plain | 주문 취소 뒤 포커스 | <body> …
```

21줄 가운데 20줄이 기준선과 같았어요. 다른 한 줄이 "주문 취소 뒤 포커스"예요. 기준선은 `<body>`, 스킬 세션은 취소한 행이에요. 키보드로 취소한 뒤 Tab을 한 번 더 누르면 기준선은 맨 위 고객명 칸으로, 스킬 세션은 다음 행의 '취소' 버튼으로 가요.

짚어 둘 곳도 있어요. 스킬 세션은 답에 "Tab도 모달 안에서만 돕니다"라고 했지만, 기준선과 똑같이 마지막 버튼 다음에 포커스가 브라우저 UI로 나갔다 돌아와요. 네이티브 모달은 뒤 페이지를 inert로 만들 뿐 포커스를 가두지는 않아요. 기준선 세션도 같은 말을 했었어요. 스킬이 "확인했다"는 말까지 정확하게 만들어 주지는 않았어요.

### 과제 1을 /spec으로 시켜 보기

두 번째 세션에는 같은 스킬 목록에 "개발자가 `/spec-driven-development`로 이 요청을 보냈다"고 붙였어요. skills CLI로 설치하면 스킬 이름이 곧 슬래시 명령이 되는 걸 흉내 낸 거예요. 세션은 SKILL.md를 읽고(09:08:42), 코드를 건드리지 않은 채 `SPEC.md`(130줄)를 쓰고 멈췄어요.

*실행 결과*

```
코드는 아직 건드리지 않았고, 먼저 명세를 `SPEC.md`에 정리했습니다. 승인해 주시면 계획을 세우고 구현을 시작하겠습니다.
…
**정해 주셔야 할 것**
1. **달력 모양:** 브라우저 기본 달력은 Chrome, Safari, Firefox마다 생김새와 날짜 표시 형식이 다릅니다. …
2. **시작일이 종료일보다 늦을 때:** 0건과 안내 문구를 보여 줄까요, 두 날짜를 자동으로 맞바꿀까요?
3. **반영 시점:** 예전 화면에 [조회] 버튼이 있었고 그 방식을 따라야 한다면 즉시 반영 대신 그렇게 바꾸겠습니다.
4. **처음 열 때 기간:** 비워 두고 전체를 보여 줄까요? 예전 화면에 "최근 1개월" 같은 기본 기간이 있었다면 알려 주세요.
5. **테스트 실행:** `package.json`에 `"test": "node --test"` 한 줄을 넣어도 될까요? 패키지는 추가하지 않습니다.

빠른 기간 버튼(오늘, 최근 7일), 기간 초기화 버튼, 새로고침 뒤 조건 유지 같은 것은 이번 범위에서 빼고 명세의 "나중에 할 것" 목록에 적어 두었습니다.
```

질문 3과 4가 좋았어요. 예제 README의 "레거시 주문관리 화면을 React로 옮기는 중"이라는 한 줄을 읽고, 레거시 화면의 [조회] 버튼과 기본 기간을 물었어요. 현대화 작업에서 실제로 빠뜨리기 쉬운 숨은 동작이에요. 스펙에는 완료 조건 11개가 실제 주문 데이터 기준으로 적혀 있었어요("2026-11-05 ~ 2026-11-15 → ORD-1002, 1003, 1004, 1005가 보이고 4건"). 기간 초기화 버튼과 건수 알림(`aria-live`)은 "Out of Scope (Deferred)"에 이유와 함께 들어갔어요.

개발자 역할로 다섯 질문에 짧게 답하고 "계획 세우고 구현까지 이어서 진행해 주세요"라고 보냈어요. 스킬은 계획과 작업 목록에서도 사람 검토를 받으라고 하지만, 이번에는 한 번에 승인했어요. 세션은 planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering을 차례로 읽고(09:12:13~09:12:22) `tasks/plan.md`, `tasks/todo.md`를 만든 뒤 구현했어요.

```
+export function filterOrders(orders, { keyword = '', from = '', to = '' } = {}) {
+  const name = keyword.trim()
+  return orders.filter(
+    (o) => o.customer.includes(name) && (!from || o.date >= from) && (!to || o.date <= to),
+  )
+}
```

```
npm test
```

*실행 결과*

```
# tests 13
# suites 3
# pass 13
# fail 0
```

이번에는 TDD가 실제로 적용됐어요. 거르기 규칙을 `src/lib/orderFilters.js`로 빼고, 설치 없이 쓸 수 있는 Node 내장 `node --test`로 테스트 13개를 먼저 쓴 뒤 "아무것도 거르지 않는 가짜 함수에서 실패하는 것을 본 뒤에" 구현했다고 했어요. 첫 세션이 "할 수 있었는데 안 했다"고 한 바로 그 방식이에요. headless 확인에서도 날짜 필터 7줄이 기준선과 같았고, 거꾸로 된 기간에는 스펙대로 오류 문구가 나왔어요.

규칙 위반도 하나 있었어요. 세션은 "확인용 명령에 `git status`를 실수로 한 번 넣어 실행했다"고 스스로 밝혔어요. 읽기만 하는 명령이지만 세션 규칙은 git 금지였어요.

### 숫자로 비교하기

줄 수는 `git diff`로, 코드 줄은 빈 줄과 주석을 뺀 수예요. 시간·도구 호출·토큰은 하위 세션이 보고한 값이에요.

|  | 기준선 (스킬 없음) | 스킬 목록 | /spec (과제 1만) |
| --- | --- | --- | --- |
| 과제 1 추가 줄 (코드 줄) | 11 (10) | 52 (47) | 앱 32 (28) + 테스트 75 (61) + 문서 249 + 설정 3 = 359 |
| 과제 2 추가 줄 (코드 줄) | 52 (47) | 86 (73) | - |
| 세션 시간 (누적) | 과제 1 28.6초, 끝까지 109.7초 | 과제 1 131.9초\*, 끝까지 348.0초 | 스펙 턴 138.8초, 끝까지 380.9초 |
| 도구 호출 (세션 누적) | 과제 1 4회, 끝까지 8회 | 과제 1 14회\*, 끝까지 28회 | 6회 + 37회 = 43회 |
| 세션 누적 토큰 | 56,550 | 97,748 | 121,551 |
| 새 의존성 | 0 | 0 | 0 |
| 빌드 JS (gzip) | 223.27 kB (69.96 kB) | 224.20 kB (70.39 kB) | 222.68 kB (69.84 kB) |
| 읽은 스킬 | - | test-driven-development(훑음), frontend-ui-engineering | spec-driven-development, planning-and-task-breakdown, incremental-implementation, test-driven-development, frontend-ui-engineering |
| 단위 테스트 | 없음 | 없음 | node:test 13개 |

\* 깨진 `node_modules`를 우회한 확인이 들어 있어 기준선과 바로 비교하지 않아요. 과제 2는 고친 상태에서 돌렸지만, 세션은 빌드를 다시 시도하지 않고 과제 1 때 판단을 되풀이했어요. 하위 세션을 이어 쓰면 보고되는 시간과 도구 호출이 첫 시작부터 누적돼서, 표에는 누적값을 적었어요. 스킬 목록 세션의 과제 2 한 턴은 약 216초, /spec 세션의 계획·구현 턴은 약 242초예요.

스킬을 넣은 쪽은 코드가 4~5배(과제 1), 1.6배(과제 2) 늘었고, 토큰은 1.7배, 누적 시간은 3.2배 들었어요. 늘어난 코드는 대부분 접근성·상태 처리였고, 그 일부가 바로 아래 감사에서 기준선의 문제로 잡혀요. /spec 쪽은 앱 코드만 보면 기준선의 세 배쯤이지만, 스펙에 적은 오류 문구 말고는 덧붙인 게 없어요. 대신 문서 249줄과 테스트 75줄을 남겼어요.

### accessibility-engineering으로 기준선을 감사하기

세 번째 세션은 기준선 결과(스킬 없이 만든 코드)에 `/accessibility-engineering`을 부르고 "점검 결과만, 코드는 고치지 말 것"이라고 했어요. 세션은 SKILL.md, 체크리스트, `audit-a11y.sh`를 읽었고, 브라우저를 띄울 수 없어 axe·pa11y 없이 코드와 색 계산으로 점검했다고 먼저 밝혔어요.

*실행 결과*

```
코드는 고치지 않고 점검만 했습니다. 손볼 곳은 네 가지입니다. …
**1. [심각] 주문 취소를 확정하면 포커스가 사라집니다** (App.jsx 51-53, 61-64, 76-80)
- … `dialog.close()`가 포커스를 원래 눌렀던 버튼으로 돌려보내려 하지만, 그 버튼이 이미 없어서 포커스가 페이지 맨 위(`body`)로 떨어집니다.
- 코드 주석은 "포커스 복귀를 브라우저에 맡긴다"고 하지만, 이건 Esc와 "닫기"로 닫을 때만 맞습니다. …
**2. [중간] 기간을 거꾸로 넣으면 안내 없이 0건이 됩니다** (App.jsx 34-35)
**3. [중간] 결과 건수가 바뀌어도 스크린 리더가 알려 주지 않습니다** (App.jsx 37)
**4. [중간] 모달을 열었을 때 어떤 주문인지 들리지 않습니다** (App.jsx 83-92)
…
- 입력칸 테두리(`#c9c9d0`) 대비가 흰 배경에서 1.65:1, 필터 영역 배경에서 1.52:1로, 기준인 3:1에 못 미칩니다.
```

1번은 headless 측정(`<body>`)과 정확히 맞아요. 2번(`role="alert"` 없음), 3번(`aria-live` 없음), 4번(`aria-describedby` 없음), 테두리 대비 1.65:1도 제가 Playwright와 계산으로 다시 확인했어요. 가벼운 것으로 짚은 "행 버튼 이름이 모두 '취소'"와 "마지막 열 제목이 비어 있음"도 실제와 같았어요. 6번의 도구 호출, 187초였어요.

같은 화면에 axe-core 4.13.0(WCAG 2.0~2.2 A·AA 규칙)을 headless로 돌리면 이래요.

*실행 결과*

```
plain | axe page | violations=0 passes=19 incomplete=0
plain | axe modal-open | violations=0 passes=14 incomplete=0
skills | axe page | violations=0 passes=19 incomplete=0
skills | axe modal-open | violations=0 passes=14 incomplete=0
```

두 쪽 모두 위반 0건이에요. 감사가 찾은 네 가지는 전부 동작이나 흐름의 문제라 정적 규칙으로는 안 잡혀요. 스킬이 "자동 검사는 smoke test"라고 거듭 말하는 이유가 여기서 보여요. 재미있는 건 1~3번이 스킬 목록 세션이 처음부터 넣은 것과 겹친다는 점이에요. 짓는 스킬(frontend-ui-engineering)과 감사하는 스킬(accessibility-engineering)이 같은 체크리스트를 공유하고 있어서, 만들 때 쓰면 감사에서 나올 지적의 일부를 미리 막아요. 4번(모달 설명 연결)과 행 버튼 이름은 스킬 세션도 하지 않았어요.

### browser-testing-with-devtools는 문서로만

이 스킬은 Chrome DevTools MCP가 연결돼 있어야 해요. 하위 세션에 MCP를 붙이려면 `claude mcp add`나 `.mcp.json`이 필요해서 돌리지 않았고, 세 세션 모두 이 스킬을 고르지 않았어요. 대신 스킬이 말하는 확인(콘솔 깨끗한지, 키보드 흐름, 스크린샷 전후 비교, 접근성 트리)을 위의 Playwright 스크립트로 같은 화면에 했어요.

설정은 짚어 둘 게 있어요. 스킬이 권하는 설정은 아래예요.

```
"chrome-devtools": { "command": "npx", "args": ["-y", "chrome-devtools-mcp@latest", "--isolated"] }
```

[Chrome DevTools MCP 글](2026-12-01-chrome-devtools-mcp.html)에서 확인한 대로라면 이 설정은 창을 띄우고, Google 사용 통계와 CrUX 전송이 켜진 채로 돌아요. 사내 URL을 다룬다면 `--headless --no-usage-statistics --no-performance-crux`를 더하고, `@latest` 대신 버전을 고정하는 게 좋아요. 스킬 본문에 프로필 격리, 페이지 내용을 지시로 따르지 말 것, `evaluate_script`로 쿠키·토큰을 읽지 말 것 같은 규칙이 꼼꼼한 것과 대조돼요.

스킬 본문에서 하나 더 걸린 게 있어요. frontend-ui-engineering의 포커스 관리 예시는 `<dialog open={isOpen}>`에 "Trap focus inside dialog when open" 주석을 달아 뒀어요. open 속성으로 연 dialog는 모달이 아니에요. headless로 확인하면 이래요.

*실행 결과*

```
matches(':modal') | False
배경 버튼 클릭 | 눌림
Tab 두 번 뒤 포커스 | bg
Esc 뒤 open | True
```

배경이 눌리고, Tab이 밖으로 나가고, Esc로 닫히지 않아요. 이번 세션은 예시를 베끼지 않고 `showModal()`을 썼지만, 예시를 그대로 옮기는 모델이라면 모달이 아닌 모달을 만들 수 있어요. 같은 스킬이 WCAG 2.1 AA를, accessibility-engineering은 2.2 AA를 기준으로 적은 것도 맞춰 두면 좋겠어요.

## 다른 스킬 모음과는 어떻게 다른가

[Ponytail](2026-12-01-ponytail.html)은 "덜 짜라"는 규칙 한 장이고, 이번 agent-skills는 "빠뜨리지 말라"는 절차 26장이에요. 같은 모달 과제에서 Ponytail 쪽은 기준선보다 코드가 줄었고(33줄), agent-skills 쪽은 늘었어요(86줄). 방향이 반대라 둘을 함께 켜면 서로 당기겠다는 생각이 들어요. 레포 문서(`docs/comparison.md`)는 Superpowers, Matt Pocock의 skills와 비교하며 "라우터 역할을 하는 모음은 하나만 켜고 나머지는 스킬 단위로 골라 쓰라"고 권해요. 그 둘은 이번 묶음의 다른 글에서 다뤄요. 문서에 따르면 agent-skills의 차별점은 전체 개발 주기를 덮는 범위와 레포 안의 평가 장치예요. 이번에 돌려 본 평가는 단어 유사도 단계(Tier 2)까지였어요.

## 써 보니

### 좋았던 점

- 스킬 고르기가 정확했어요. 화면 과제에는 frontend-ui-engineering을, 감사 요청에는 accessibility-engineering을 골랐고, 새 UI에 감사 스킬을 쓰지 않았어요.
- frontend-ui-engineering이 "돌아가는 코드"와 "다 된 화면"의 거리를 꽤 메웠어요. 오류 문구와 aria 연결, 빈 상태, 건수 알림, 취소 뒤 포커스 이동이 들어갔고, 기준선의 실제 접근성 문제(포커스 소실)가 이쪽에는 없었어요.
- spec-driven-development의 멈춤이 잘 지켜졌어요. 코드를 한 줄도 쓰지 않고 SPEC.md와 질문 5개로 멈췄고, 레거시 화면의 숨은 동작을 물었어요. 승인 뒤에는 스펙에 없는 기능을 넣지 않고 Deferred로 남겼어요.
- accessibility-engineering 감사는 axe가 0건이라 말한 화면에서 실제 문제 네 가지를 줄 번호와 WCAG 기준과 함께 찾았고, 브라우저를 못 띄워 확인하지 못한 것을 먼저 밝혔어요.
- 설치 스크립트와 텔레메트리가 없고, 훅은 기본으로 꺼져 있어요. 자주 쓰는 SKILL.md를 그대로 읽어 볼 수 있는 크기예요.

### 아쉬웠던 점

- 시간과 토큰이 많이 들어요. 스킬 목록 쪽은 토큰 1.7배, 시간 3.2배, /spec 쪽은 과제 1 하나에 토큰 12만, 시간 6분 21초가 들었어요(기준선은 과제 1에 28.6초).
- 요청하지 않은 기능이 붙었어요. 기간 초기화 버튼과 빈 상태 줄은 쓸모 있지만, using-agent-skills가 말하는 "범위 규율"과는 어긋나요. 세션이 메타 스킬을 열지 않았으니 그 규칙도 몰랐어요.
- 스킬끼리 지시가 부딪혀요. "테스트 러너 설치 금지"(frontend-ui)와 "실패하는 테스트부터"(TDD)가 만나자, 스킬 목록 세션은 TDD를 건너뛰었어요. node:test라는 길은 /spec 세션만 찾았어요.
- "Tab이 모달 안에서만 돈다"처럼 확인하지 않은 동작을 확인한 것처럼 말하는 버릇은 그대로였어요.
- 권하는 도구 설정이 느슨해요. axe·pa11y는 `npx --yes`로 브라우저 바이너리를 받고, DevTools MCP 설정에는 headless와 통계·CrUX 끄기가 없어요. 레포의 라우팅 평가는 영어 단어만 봐서 한국어 요청에는 의미가 없어요.

> **주의: 주의: 감사 스크립트와 권장 MCP 설정이 바깥에 무엇을 받고 보내는지 알고 쓰세요**
>
> `accessibility-engineering`의 `audit-a11y.sh`는 `npx --yes @axe-core/cli@4.13.0`과 `npx --yes pa11y@9.1.1`을 실행해요. 앞의 것은 `chromedriver: 'latest'`를 끌어와 설치할 때 드라이버 바이너리를 받고, 뒤의 것은 puppeteer가 설치할 때 Chrome을 받아요(npm 메타데이터로 확인, 실행하지 않음). `browser-testing-with-devtools`가 권하는 `chrome-devtools-mcp@latest --isolated`는 버전이 고정되지 않았고, 창이 뜨며 사용 통계와 CrUX 전송이 켜진 기본값 그대로예요. 사내 화면에 쓸 때는 버전을 고정하고 `--headless --no-usage-statistics --no-performance-crux`를 붙이세요. 선택 훅 `simplify-ignore`는 켜면 읽기 전에 소스 파일 자체를 고쳐 썼다가 되돌리니, 켜기 전에 커밋해 두는 게 안전해요.

## 어디에 써먹을 수 있을까

### to-be 화면 과제에 frontend-ui-engineering 하나만 넣기 (해 봤어요)

26개를 다 넣지 않아도 돼요. 이번에 실제로 차이를 만든 건 frontend-ui-engineering 하나였어요. `npx skills add addyosmani/agent-skills --skill frontend-ui-engineering`로 넣으면 오류·빈 상태, aria 연결, 포커스 처리가 기본으로 따라와요. 요청 밖 기능이 붙을 수 있으니 리뷰 때 "요청하지 않은 추가" 목록을 확인하세요.

### 현대화 화면마다 /spec으로 숨은 동작 묻기 (해 봤어요)

/spec 세션은 README 한 줄만 보고 레거시 화면의 [조회] 버튼과 기본 기간을 물었어요. as-is 화면을 옮길 때 이런 질문 목록을 먼저 받고 답을 SPEC.md에 남기면, to-be 검증의 완료 조건이 그대로 생겨요. 스펙에 적힌 완료 조건 11개는 Playwright 시나리오로 옮기기 좋은 모양이었어요. 다만 작은 필터 하나에 6분 넘게 걸렸으니, 화면 흐름이 복잡한 곳부터 쓰는 게 맞아요.

### PR 전에 accessibility-engineering으로 감사하고 headless로 확인하기 (해 봤어요)

감사 결과는 axe가 못 보는 흐름 문제를 잡았어요. 감사가 짚은 항목을 Playwright로 한 줄씩 확인하는 식으로 쓰면, 감사의 말과 실제 동작을 맞춰 볼 수 있어요. 감사 스크립트(`audit-a11y.sh`)를 쓰려면 브라우저 바이너리를 받는 걸 감수하거나, 이번처럼 axe-core를 Playwright에 넣어 돌리세요.

### Ponytail과 짝으로 쓰기 (아이디어)

Ponytail은 덜 짜게 하고 agent-skills는 빠뜨리지 않게 해요. "Ponytail 사다리로 무엇을 쓸지 고르고, frontend-ui-engineering의 Verification 목록으로 다 됐는지 본다"는 조합을 생각해 볼 만해요. 두 규칙을 같이 켰을 때 코드 양과 접근성 항목이 어떻게 되는지는 돌려 보지 않았어요.

## 마치며

agent-skills는 "시니어라면 여기서 이걸 확인한다"를 단계마다 적어 둔 두꺼운 절차서예요. 이번 FE 과제에서 화면의 뼈대는 스킬이 있든 없든 같았고, 차이는 마무리에서 났어요. frontend-ui-engineering은 기준선이 놓친 포커스·오류 안내를 챙겼고, spec-driven-development는 질문과 테스트를 남기며 범위를 지켰어요. 그 대가로 시간과 토큰이 몇 배 들고, 코드도 늘어요.

처음이라면 26개를 다 넣기보다 frontend-ui-engineering과 spec-driven-development 두 개만 프로젝트 범위로 넣어 보세요. 접근성 감사는 필요할 때 accessibility-engineering을 부르고, 브라우저 확인은 headless로 따로 하세요.

```
# 예제 프로젝트에 필요한 스킬만 (텔레메트리 끄고, 프로젝트 범위)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code \
    --skill frontend-ui-engineering --skill spec-driven-development -y
# Claude Code 플러그인 (명령 10개와 페르소나까지. 이번에는 실행하지 않았어요)
/plugin marketplace add addyosmani/agent-skills
/plugin install agent-skills@addy-agent-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro, Node 22.23.3, uv, Playwright 1.63.0(동작 확인·캡처), axe-core 4.13.0(작업 폴더에 `--ignore-scripts` 설치). 예제: React 19.3.1, Vite 8.3.8. 하위 세션은 Claude Opus 5.5 3개(스킬 목록 세션, /spec 세션, 접근성 감사 세션) |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 2.5초(26개, 55파일, 708KB). 라우팅 평가 0.05초 |
| 라이선스 · 스타 | MIT · ★ 122,444, 포크 12,740 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/addyosmani-agent-skills` (2.8MB, depth 1, 57d90c8) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/addyosmani-agent-skills` (143MB: 예제 세 벌 각 43MB(node\_modules 포함), 가짜 HOME 9.1MB(npx 캐시), axe-core 3.0MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 npm 메타데이터·패키지 캐시(`npm view`, `npm ci`), uv·Playwright 캐시. skills CLI는 가짜 HOME에만 썼고 `~/.claude`, `~/.agents`는 바뀌지 않았어요. dev 서버 세 개(5241~5243)는 확인 뒤 끄고 `lsof`로 닫힌 것을 확인했어요. |

```
W=~/Desktop/Dev/OSS/work/addyosmani-agent-skills; R=~/Desktop/Dev/OSS/repos/addyosmani-agent-skills
git clone --depth 1 https://github.com/addyosmani/agent-skills $R
gh api repos/addyosmani/agent-skills                      # 스타·라이선스
node $R/scripts/run-evals.js --min-rank1 95               # Tier 2 라우팅 평가
node $W/scripts/rank.js $R "<과제 문장>" …                # 같은 채점 함수로 과제 문장 순위
npm view @axe-core/cli@4.13.0 dependencies; npm view pa11y@9.1.1 dependencies   # 감사 도구 의존성
cp -R ../_skills-bench/base app-b                         # app-a: 기준선 diff 재적용, app-c: /spec 세션
cd app-b && env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add addyosmani/agent-skills --agent claude-code --skill '*' -y
find .claude -type f -exec touch -a -t 202601010000 {} +  # 읽힌 SKILL.md를 atime으로 보려고 미리 과거로
# 하위 세션 1(app-b): 과제 1 → 커밋 → (npm ci --ignore-scripts로 node_modules 복구) → 과제 2 → 커밋 → 따른 스킬 질문
# 하위 세션 2(app-c): /spec-driven-development + 과제 1 → SPEC.md → 개발자 답·승인 → 계획·테스트·구현
# 하위 세션 3(app-a): /accessibility-engineering 감사(코드 수정 금지)
python3 -I ../_skills-bench/diffstat.py app-b 4c474b5 HEAD
npx vite --port 5241 --strictPort --host 127.0.0.1        # app-a, app-b는 5242, app-c는 5243. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I ../_skills-bench/behave.py http://127.0.0.1:5242/ skills shots
uv run --quiet --with playwright==1.63.0 python -I scripts/axe_check.py http://127.0.0.1:5242/ skills axe/node_modules/axe-core/axe.min.js
uv run --quiet --with playwright==1.63.0 python -I scripts/extras.py …; scripts/after_cancel.py …; scripts/claims.py …
uv run --quiet --with playwright==1.63.0 python -I scripts/dialog_open_check.py render/dialog-open-attr.html
```
