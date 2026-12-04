---
name: 2026-12-04-anthropic-skills
description: "원문 글: Anthropic 공식 스킬, FE에 쓸 것. anthropics/skills는 Anthropic이 Claude의 스킬 기능을 보여 주려고 공개한 예제 스킬 모음이에요. SKILL.md 한 장짜리 디자인 지침부터 Playwright 헬퍼와 스킬 평가 도구, 실제 Claude 문서 기능에 쓰이는 Office 스킬까지 골고루 들어 있어요."
metadata:
  type: "article"
  title: "Anthropic 공식 스킬, FE에 쓸 것"
  date: "2026-12-04"
  repo: "anthropics/skills"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA", "E2E 테스트", "LLM 평가"]
  reading_minutes: 31
  byline: "github.com/anthropics/skills 읽는 데 31분 커밋 6e83444 (2026-12-01)"
  human_page: "../../site/2026-12-04-anthropic-skills.html"
---

# Anthropic 공식 스킬, FE에 쓸 것

anthropics/skills는 Anthropic이 Claude의 스킬 기능을 보여 주려고 공개한 예제 스킬 모음이에요. SKILL.md 한 장짜리 디자인 지침부터 Playwright 헬퍼와 스킬 평가 도구, 실제 Claude 문서 기능에 쓰이는 Office 스킬까지 골고루 들어 있어요.

## 요약

anthropics/skills는 Anthropic이 Claude 스킬 기능을 보여 주려고 공개한 예제 스킬 20개 모음이에요. FE에 쓸 frontend-design, webapp-testing, skill-creator, web-artifacts-builder는 같은 주문 조회 화면에 직접 돌려 봤고, 나머지는 문서와 코드로만 봤어요.

**판정: 골라 넣으면 쓸 만해요** frontend-design과 webapp-testing은 프로젝트에 짝으로 넣어 둘 만해요. 디자인 스킬만으로는 모바일 버그를 막지 못했으니 다듬은 뒤에는 브라우저로 꼭 열어 보세요. 실험은 모두 한 번씩만 돌렸어요.

### 이렇게 해 봤어요

1. **예제 앱 네 벌**: 같은 주문 조회 화면을 원본, frontend-design, 스킬 없음, webapp-testing용으로 복사했어요.
2. **다듬기 A/B**: "관리자용으로 보기 좋게" 요청을 스킬 준 세션과 없는 세션에 한 번씩 맡겼어요.
3. **headless 확인**: 1280px과 390px에서 검색과 취소를 돌려 보니 두 결과 모두 폰 폭에서 페이지가 밀렸어요.
4. **숨은 버그 찾기**: webapp-testing 세션이 일부러 심어 둔 취소 버그를 원인 줄까지 찾았어요.
5. **결과 집계**: skill-creator 스크립트로 두 결과를 채점해 `benchmark.json`에 담았어요.

### 글 한 장이 화면을 얼마나 바꿀까요

FE용 에이전트 스킬을 모아 둔 글을 보면 Anthropic의 frontend-design이 거의 늘 첫손에 꼽혀요. 그런데 막상 열어 보면 SKILL.md 한 장이 전부예요. Impeccable이나 Hallmark처럼 검사기나 테마 묶음이 따라오지도 않고요. 그래서 글 한 장이 화면을 얼마나 바꾸는지 직접 보고 싶었어요.

레포 자체는 공식이지만 예제 모음이에요. README가 첫머리에서 "시연과 교육용"이라고 밝혀 두거든요. 스킬 하나가 폴더 하나이고, 에이전트는 평소엔 이름과 설명만 보다가 요청이 설명과 맞으면 그때 SKILL.md 본문을 읽어요. 훅이나 설치 스크립트는 없어요.

라이선스는 스킬마다 따로 붙어요. 18개가 Apache 2.0인데 Office 문서 스킬 4개는 2026-11-06에 독점 라이선스에서 바뀐 거예요.

- 204,032 개: 레포의 별 (2026-12-04 기준)
- 20 개: 스킬 수, `skills/` 19개와 template
- 9,390 바이트: frontend-design의 SKILL.md 한 장

### 같은 요청에 스킬 쪽은 덜 더했어요

예제는 다른 스킬 글에서도 쓴 주문 조회 화면 order-admin이에요. "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요"라는 한 문장을 같은 모델의 하위 세션 둘에 맡겼죠. 실제 Claude Code 런타임을 흉내 낸 것이고 각각 한 번씩만 돌렸어요.

frontend-design 세션의 결과물에서는 스킬 문구가 그대로 읽혀요. "대담함은 한 곳에만 쓰라"는 지시가 상태 진행 막대 하나로 나왔거든요. 스킬 없는 세션은 "관리자용"을 기능 요청으로 읽었고요.

*[그림] 왼쪽이 frontend-design 스킬을 준 세션, 오른쪽이 스킬 없는 세션의 결과예요. 1280px 폭에서 찍었어요.*

**frontend-design**

- App.jsx, styles.css 두 파일만 고쳤어요
- 상태 진행 막대 하나만 눈에 띄게
- `₩32,000` 표기와 '고객명' 라벨은 그대로
- 확인 모달은 "결정할 일"로 남겼어요

**스킬 없음**

- 새 파일 2개를 더했어요
- 필터 칩, 정렬, 확인 모달, 알림
- `32,000원`, '검색'으로 바꿨어요
- 카드 패널, 고정폭 글꼴, 색 배지

스킬 없는 쪽의 모양은 SKILL.md가 "AI가 만든 디자인이 몰리는 특징"으로 꼽은 목록과 여러 군데서 겹쳤어요. 회색 바탕 위 둥근 흰 카드 패널, 작은 데이터 라벨의 고정폭 글꼴 같은 것들이죠.

스킬이 시킨 대로 하지 않은 것도 있어요. 코드를 쓰기 전에 디자인 계획부터 쓰라는 지시가 있는데 답장에도 도구 기록에도 그런 계획은 보이지 않더라고요. 한국어 요청에 답장은 영어로 왔고요.

### 그런데 폰 폭에서는 둘 다 밀렸어요

원본과 두 결과를 같은 Playwright 스크립트로 1280px과 390px에서 확인했어요. 검색과 취소는 세 벌 모두 됐고 콘솔 오류도 없었어요. 문제는 390px이었죠. 두 결과 모두 페이지 전체가 옆으로 밀렸는데 두 세션은 답장에 "페이지는 밀리지 않는다"고 적었거든요.

원인은 똑같은 실수였어요. 마지막 열 머리글에 스크린 리더용으로 숨긴 `sr-only` 요소를 넣었는데 위치 기준이 될 조상이 없어서 스크롤 상자를 빠져나간 거예요. 스크롤 상자에 `position: relative` 한 줄을 넣어 보니 두 쪽 모두 390으로 돌아왔어요.

*[그림] 390×844로 연 전체 페이지예요. 빨간 점선이 폰 화면 폭이고 그 오른쪽은 옆으로 밀어야 보이는 빈 영역이에요.*

- 167 대 282 줄: 코드 줄, frontend-design 대 스킬 없음 (1회)
- 684 · 573 px: 390px 폰에서 넓어진 페이지 폭, 두 결과 (1회)
- 175.8 대 287.7 초: 세션 시간, 재설치 포함 (1회)
- 137.7 초: webapp-testing이 버그를 찾기까지, 재설치 포함 (1회)

frontend-design은 스크린샷으로 스스로 비평하라고 하지만 브라우저 없이 코드만 쓰는 세션에서는 그 지시가 힘을 못 썼어요. Impeccable 탐지기도 세 벌 모두 0건이었고요. 화면은 다른 도구로 열어 봐야 해요.

### webapp-testing은 심어 둔 버그를 찾았어요

webapp-testing의 본체는 짧은 SKILL.md와 서버를 띄우고 내리는 `with_server.py`예요. 먼저 직접 돌려 보니 서버를 띄워 시험하고 내리기까지 2.3초였어요. 다만 `cd 폴더 && npm run dev` 형태로 명령을 주면 "All servers stopped"가 나온 뒤에도 vite가 계속 듣고 있었어요.

그다음 스킬을 준 세션에 시험을 맡겼어요. 미리 버그를 하나 심어 뒀는데, 검색한 뒤 취소하면 엉뚱한 주문이 취소되는 버그예요. 검색하지 않으면 멀쩡해 보이죠. 세션은 스킬이 시킨 대로 `--help`부터 돌렸고 87줄짜리 시험 스크립트를 써서 실행했어요.

*[그림] 세션이 찍은 스크린샷이에요. 장도현 행의 취소를 눌렀는데 배송중이던 이도윤의 주문이 취소됐어요.*

재현 단계, 영향, 원인이 된 줄 번호, 고치는 법까지 다 맞았어요. 다만 시험 스크립트를 쓰기 전에 `App.jsx`를 먼저 읽었으니 코드를 읽으며 짐작한 뒤 브라우저로 확인한 것으로 봐야 해요.

### skill-creator는 키 없이 어디까지 돌까요

skill-creator는 같은 프롬프트를 스킬 있음/없음으로 돌려 채점하고 모으는 스킬이에요. 스크립트 7개 가운데 `claude -p`를 띄우는 셋은 이번 규칙상 코드로만 확인했어요. 나머지인 검증, 패키징, 집계, 뷰어는 키 없이 돌았고요.

검증기를 레포의 스킬 20개에 돌리니 claude-api 하나가 통과하지 못했어요. 설명이 1,068자라 한도 1,024자를 넘거든요. 집계에는 앞의 A/B 결과를 넣었는데 문서대로 폴더를 두니 오류도 없이 빈 집계가 나왔어요. 스크립트는 `run-1/` 같은 하위 폴더를 기대하는데 SKILL.md에는 그 말이 없더라고요.

- 86% 대 71%: 제가 고른 채점 항목 7개 통과율, frontend-design 대 스킬 없음 (1회)
- 1 / 20 개: 레포 자신의 검증기를 통과하지 못한 스킬
- 603,649 바이트: 정적 뷰어 HTML 한 파일

86% 대 71%는 디자인 품질까지 말해 주는 숫자가 아니에요. 차이가 난 항목은 "기존 라벨·금액 표기 유지" 하나뿐이었고 두 쪽 모두 390px 항목에서 떨어졌거든요.

### web-artifacts-builder는 두 군데를 손봐야 했어요

이 스킬은 claude.ai 대화에 띄울 HTML 아티팩트용이에요. 스크립트 하나가 React 프로젝트를 세우고 다른 하나가 Parcel로 HTML 한 파일에 묶는 구조죠. 실행 전에 읽어 보니 pnpm이 없으면 전역 설치를 하길래 corepack 대체 파일로 피해서 돌렸어요.

초기화는 40초 만에 끝났는데 묶기 단계에서 두 번 막혔어요. 처음엔 pnpm 12가 Parcel 의존성의 빌드 스크립트를 막았고, 다음엔 Parcel이 `/favicon.svg`를 찾지 못했어요. 버전을 고정하지 않은 스크립트라 도구가 바뀔 때마다 이렇게 어긋날 수 있어요.

*[그림] 주문 5건짜리 작은 화면을 307,050바이트짜리 bundle.html 하나로 묶은 결과예요. file://로 열어도 검색과 취소가 됐어요.*

### 알게 된 것

anthropics/skills는 "공식 스킬 팩"이라기보다 스킬을 어떻게 짜는지 보여 주는 예제집이에요. 그중 frontend-design은 글 한 장으로 같은 모델의 판단을 꽤 바꿔 놓았어요. 이미 있는 사내 화면에서는 "덜 더하라"는 쪽으로 효과가 컸죠.

그래도 화면이 실제로 어떻게 보이는지는 대신 봐 주지 않아요. 디자인 스킬과 브라우저 시험은 짝으로 써야 하고, 그 짝으로는 webapp-testing을 바로 쓸 만했어요.

**frontend-design**

- 검사기도 테마도 없는 지침 한 장
- 생각하는 순서 자체를 바꾸려 해요
- 기존 관리자 화면에도 그대로 걸렸어요

**Impeccable · Hallmark**

- Impeccable은 규칙 62개짜리 탐지기로 있는 페이지를 검사해요
- Hallmark는 테마 50개와 렌더 린트로 새 페이지를 지어요
- Impeccable 탐지기는 이번 표 화면에서 0건이었어요

### 써 보니

**좋았던 점**

- frontend-design은 기능을 덜 붙이고 사내 표기를 지켰어요
- webapp-testing은 숨은 버그를 재현 단계와 원인까지 찾았어요
- skill-creator 검증·패키징·집계·뷰어는 키 없이 돌았어요

**아쉬웠던 점**

- 두 디자인 세션 모두 390px에서 페이지가 밀렸어요
- frontend-design 세션은 한국어 요청에 영어로 답했어요
- web-artifacts-builder는 두 군데를 손봐야 묶였어요

### 어디에 써먹을 수 있을까

- **화면을 다듬어 달라고 맡길 때 frontend-design을 켜 둘 때** [해 봤어요]: 스킬 없이는 기능과 라벨까지 바꿨는데, 켜 두면 기존 컴포넌트와 표기를 지키고 겉모습만 다듬는 쪽으로 기울었어요. 좁은 폭으로 꼭 열어 보세요.
- **에이전트가 고친 화면을 headless로 회귀 확인할 때** [해 봤어요]: webapp-testing을 넣어 두면 한 줄 요청에 서버를 띄우고 시나리오를 짜서 확인해요. 검색과 취소를 섞은 시나리오에서 버그를 잡았어요.
- **팀 스킬을 skill-creator로 있음과 없음 비교할 때** [일부만 해 봤어요]: 같은 과제를 스킬 있음과 없음으로 돌려 `grading.json`에 담고 `aggregate_benchmark.py`로 보여 줘요. 트리거 최적화는 돌리지 않았어요.
- **Hallmark와 Impeccable을 단계별로 나눠 쓸 때** [아이디어]: 새 페이지는 Hallmark, 있는 화면 손질은 frontend-design, 점검은 Impeccable로 나누는 구상이에요. 표 위주 화면은 탐지기 할 일이 적었어요.

### 설치 전에 알아 둘 것

- [높음] web-artifacts-builder의 `init-artifact.sh`는 pnpm이 없으면 묻지 않고 `npm install -g pnpm`을 돌려요(코드로 확인).
- [중간] `with_server.py`에 `cd … && npm run dev`를 주면 vite가 고아 프로세스로 남아요.
- [중간] skill-creator 뷰어 서버 모드는 기본 포트 3117에서 듣는 프로세스를 무엇이든 SIGTERM으로 꺼요(코드로 확인).
- [낮음] 라이선스가 스킬마다 달라요. `doc-coauthoring`에는 라이선스 파일이 없어요.

### 시작하려면

플러그인 전체보다 필요한 스킬 하나를 프로젝트에 넣는 쪽이 가벼워요. 스크립트가 든 스킬은 넣기 전에 읽어 보세요.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code \
    --skill frontend-design --skill webapp-testing -y
# Claude Code 플러그인 (이번에는 실행하지 않았어요)
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

## 세 줄 요약

- 레포에는 스킬 20개(`skills/` 19개와 `template`)와 Claude Code 플러그인 마켓 정의 하나가 있어요. 훅이나 설치 스크립트는 없고 스크립트라고는 스킬 폴더 안의 Python·셸 파일뿐이에요. 라이선스는 스킬마다 따로인데 18개가 Apache 2.0이고 그중 Office 문서 스킬 4개는 2026-11-06에 독점 라이선스에서 바뀌었어요. `doc-coauthoring`과 `template`에는 라이선스 파일이 없어요.
- 같은 React 주문 조회 화면을 "관리자용으로 보기 좋게" 다듬어 달라고 했더니 frontend-design을 준 세션은 기능은 그대로 두고 상태 진행 막대 하나만 넣었어요(추가 187줄). 스킬 없는 세션은 상태 필터, 정렬, 확인 모달, 카드 패널, 색 배지까지 붙여 322줄을 더했고요. 그런데 둘 다 폰 폭 390px에서 페이지 전체가 옆으로 밀리는 같은 버그를 냈는데, 브라우저가 없는 세션이라 스스로 잡지 못했어요. webapp-testing을 준 세션은 제가 일부러 심은 "검색한 뒤 취소하면 엉뚱한 주문이 취소되는" 버그를 원인까지 찾아냈어요.
- FE 개발자라면 frontend-design과 webapp-testing은 프로젝트에 넣어 둘 만해요. skill-creator는 검증·패키징·집계·뷰어처럼 키 없이 도는 부분만 바로 쓸 수 있고 트리거 평가에는 `claude -p`가 있어야 해요. claude.ai 아티팩트용인 web-artifacts-builder는 pnpm이 없으면 전역 설치부터 하는 데다 최신 pnpm·create-vite와 어긋나서 두 군데를 손보고서야 돌았어요.

FE용 에이전트 스킬을 모아 둔 글을 보면 Anthropic의 `frontend-design`이 거의 늘 첫손에 꼽혀요. 별이 20만 개가 넘는 공식 레포(2026-12-04 기준 204,032개)에 들어 있으니 그럴 만하죠. 그런데 막상 열어 보면 이 스킬은 9,390바이트짜리 SKILL.md 한 장이 전부예요. 위키에 먼저 정리한 [Impeccable](2026-12-01-impeccable.html)이나 [Hallmark](2026-12-01-hallmark.html)처럼 검사기나 테마 묶음이 따라오지도 않고요. 그래서 글 한 장이 화면을 얼마나 바꾸는지 직접 보고 싶었어요.

제 일과도 닿아 있는 문제예요. 레거시 화면을 새 스택으로 옮기다 보면 to-be 화면을 "조금 더 보기 좋게" 다듬어 달라고 에이전트에게 맡길 때가 많거든요. 다듬고 나면 동작이 그대로인지 브라우저로 확인해야 해요. 그래서 예제 앱 하나를 놓고 frontend-design으로 다듬기, webapp-testing으로 시험하기, skill-creator로 결과를 평가 형식에 담기까지 이어서 해 봤어요.

## 공식 레포지만 '예제' 모음이에요

README는 첫머리에서부터 "시연과 교육용(demonstration and educational purposes only)"이라고 밝혀 둬요. Claude 제품 안에서 실제로 받는 동작과 다를 수 있으니 직접 시험해 보고 쓰라는 말도 붙어 있고요. 스킬 하나가 폴더 하나예요. 폴더에는 앞머리에 `name`과 `description`을 적은 SKILL.md가 있고 필요하면 `scripts/`, `references/`, `assets/`가 더 들어가요. 에이전트는 평소엔 이름과 설명만 보고 있다가 요청이 설명과 맞으면 그때 SKILL.md 본문을 읽고, 스크립트는 실행해서 결과만 받아요.

| 묶음 | 스킬 | 무엇을 시키나 |
| --- | --- | --- |
| 개발·FE | `frontend-design` | 디자인 스튜디오 리드처럼 주제에 맞는 색·글꼴·배치를 고르되 흔한 AI 기본값은 피하라는 지침 한 장 |
|  | `webapp-testing` | 로컬 웹앱을 Python Playwright로 시험. 서버를 띄우고 내리는 `with_server.py`와 예제 3개 |
|  | `web-artifacts-builder` | React 18+TS+Tailwind+shadcn/ui 프로젝트를 만들고 Parcel로 HTML 한 파일에 묶어 claude.ai 아티팩트로 보여 주기 |
|  | `mcp-builder` | MCP 서버를 조사·구현·검증·평가하는 4단계 안내와 TS(v1/v2)·Python 참고 문서, 평가 스크립트 |
|  | `skill-creator` | 스킬을 만든 다음 스킬 있음/없음을 하위 에이전트로 나란히 돌려 채점·집계하고 설명을 다듬어 트리거 정확도 올리기 |
|  | `claude-api` | Claude API·SDK 참고서(SKILL.md 112,918바이트, 파일 111개). Claude Code에 함께 들어 있어요 |
| 문서 | `docx` `pdf` `pptx` `xlsx` | Claude의 파일 만들기 기능 뒤에서 실제로 쓰이는 Office·PDF 스킬 |
| 창작·디자인 | `algorithmic-art` `canvas-design` `theme-factory` `brand-guidelines` `slack-gif-creator` | p5.js 생성 미술, 포스터 PNG·PDF, 테마 10종, Anthropic 브랜드 색, 슬랙용 GIF |
| 글·소통 | `doc-coauthoring` `internal-comms` | 문서 공동 작성 절차, 사내 공지 형식 |
| 안내 | `academy-guide` `discernment-nudge` | Claude 사용법 질문에 Academy 강좌 추천, 답 끝에 확인 질문 2~3개 붙이기 |
| 틀 | `template` | 앞머리와 한 줄짜리 본문만 있는 빈 스킬 |

라이선스는 레포가 아니라 스킬 단위로 붙어요. 루트에 LICENSE 파일이 없으니 GitHub API의 라이선스 값도 비어 있고, 대신 스킬 폴더마다 `LICENSE.txt`가 하나씩 있어요. 18개가 Apache 2.0인데 본문은 세 가지로 조금씩 달라요. 13개는 "Copyright 2026 Anthropic, PBC."를 채운 판이에요. 문서 스킬 4개는 저작권 줄이 `[yyyy] [name of copyright owner]` 빈칸 그대로이고, frontend-design 것은 부록인 적용 방법 부분이 빠진 판이에요. `doc-coauthoring`과 `template`에는 라이선스 파일이 아예 없어요. 문서 스킬 4개는 원래 "© 2025 Anthropic, PBC. All rights reserved"로 시작하는 독점 라이선스였는데, 2026-11-06 커밋 `Move Office skills to the Apache 2.0 license (#2146)`에서 Apache 2.0으로 바뀌었어요. 폰트나 FFmpeg 같은 서드파티 구성 요소는 `THIRD_PARTY_NOTICES.md`에 BSD, GPL v3, SIL OFL 등으로 따로 적혀 있어요.

*[그림] "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요"라는 같은 요청을 왼쪽은 frontend-design 스킬을 준 세션에, 오른쪽은 스킬 없는 세션에 맡긴 결과예요. 127.0.0.1의 5262·5263 포트에 띄워 headless Chromium으로 1280px 폭에서 찍었어요.*

### Claude Code, claude.ai, API에서 쓰는 법

Claude Code에서는 레포를 플러그인 마켓으로 등록한 다음 플러그인을 골라 설치해요. `.claude-plugin/marketplace.json`에 든 플러그인은 5개예요. 문서 스킬 4개를 묶은 `document-skills`, frontend-design·webapp-testing·skill-creator 등 12개를 묶은 `example-skills`, 그리고 스킬을 하나씩만 담은 `claude-api`, `academy-guide`, `discernment-nudge`예요. 다섯 모두 `"source": "./"`에 `"strict": false`라서 레포 자체를 플러그인으로 쓰면서 스킬 경로만 골라 담는 구조죠. 훅이나 MCP 설정은 없어요.

```
# Claude Code (README의 방법. 제 설정을 바꾸므로 이번에는 실행하지 않았어요)
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills

# 프로젝트 폴더에 스킬 하나만 (이번에 쓴 방법)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill frontend-design -y
```

Claude Code 문서에 따르면 플러그인 스킬은 `/플러그인:스킬` 이름으로 불려요. 개인 스킬 폴더 `~/.claude/skills/`나 프로젝트 스킬 폴더 `.claude/skills/`와는 따로 관리되고요. 평소에는 설명만 컨텍스트에 올라 있다가 불릴 때 본문이 들어오는데, 목록에 보이는 설명은 1,536자에서 잘려요.

claude.ai는 도움말 문서 기준으로 Free부터 Enterprise까지 스킬을 쓸 수 있어요. 다만 개발자 문서는 직접 만든 스킬을 올리는 건 Pro 이상이라고 적어요. 스킬을 쓰려면 코드 실행(Code execution and file creation)이 켜져 있어야 하고요. 엑셀·워드·파워포인트·PDF 스킬은 따로 부르지 않아도 알아서 쓰여요. 직접 만든 스킬은 폴더를 ZIP으로 묶어 Customize › Skills에서 올려요. README에 따르면 이 레포의 예제 스킬들은 유료 플랜에 이미 들어 있어요. 네트워크는 사용자·관리자 설정에 따라 전부 열리거나 일부만 열리거나 막혀 있어요.

API에서는 Messages 요청의 `container.skills`에 `{"type": "anthropic", "skill_id": "xlsx"}`나 `{"type": "custom", "skill_id": "skill_…"}`를 넣고 코드 실행 도구를 함께 켜요. 직접 만든 스킬은 `POST /v1/skills`로 올리는데, 올린 스킬은 워크스페이스 전체가 같이 써요. 문서에 따르면 요청 하나에 스킬은 20개까지, 올리는 파일은 모두 합쳐 30MB 미만이어야 해요. 컨테이너에는 네트워크가 없고 실행 중에 패키지를 설치할 수도 없어요. 이름은 64자 이내의 소문자·숫자·하이픈으로 짓되 `anthropic`이나 `claude`라는 말은 넣을 수 없어요. 설명은 1,024자 이내예요.

세 곳은 서로 동기화되지 않아요. 문서에도 "Custom Skills do not sync across surfaces"라고 적혀 있죠. claude.ai에 올린 스킬은 API에 따로 올려야 하고 Claude Code 스킬은 파일 시스템에만 있어요. Anthropic이 운영하는 사전 탑재 문서 스킬도 Claude Code에는 없다고 해요. 그래서 Claude Code에서 Office 문서를 다루려면 이 레포의 `document-skills` 플러그인으로 공개본을 넣는 식이에요.

## 직접 써 봤어요

실험은 맥(Apple M5 Pro, Node 22.23.3, Python 3.14, uv 0.11.32)에서 했어요. 17MB짜리 클론(커밋 6e83444)은 `repos/anthropic-skills`에 두고 나머지는 모두 `work/anthropic-skills` 안에 모았어요. 예제 앱은 다른 스킬 글에서도 쓴 `order-admin`이에요. React 19.3.1과 Vite 8.3.8로 지은 주문 조회 화면인데, 사내 공통 컴포넌트 `Button`·`Input`과 주문 10건, 고객명 검색, 그리고 행마다 누르면 바로 취소되는 '취소' 버튼이 있어요. 이걸 네 벌 복사해 원본(`app-base`), frontend-design(`app-fd`), 스킬 없음(`app-plain`), webapp-testing(`app-wt`)으로 나눠 썼어요.

### 예제 프로젝트에만 스킬 설치하기

skills CLI는 가짜 HOME과 텔레메트리를 끄는 변수로 감싸서 돌렸어요. `app-fd`에는 frontend-design만, `app-wt`에는 webapp-testing만 넣었고요.

```
W=~/Desktop/Dev/OSS/work/anthropic-skills; cd $W/app-fd
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill 'frontend-design' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/anthropics/skills.git
◇  Repository cloned
◇  Found 20 skills
●  Selected 1 skill: frontend-design
…
◇  Installed 1 skill ────────────────────╮
│  Example Skills                        │
│  ✓ frontend-design (copied)            │
│    → ./.claude/skills/frontend-design  │
└  Done!  Review skills before use; they run with full agent permissions.
real 2.22
```

설치는 2.2초 만에 끝났어요. 남은 파일은 `.claude/skills/frontend-design/` 안의 SKILL.md와 LICENSE.txt, 그리고 출처 커밋을 적은 `skills-lock.json`뿐이에요. webapp-testing도 같은 방식으로 넣었는데, 복사본을 레포 폴더와 `diff -r`로 비교해 보니 똑같았어요.

준비하다 걸린 게 하나 있었어요. 공통 예제의 `node_modules`에서 vite, rolldown 같은 패키지의 `dist/` 폴더가 빠져 있어서 처음엔 빌드도 dev 서버도 돌지 않았거든요(공통 예제는 나중에 복구됐어요). 하위 세션 세 개는 모두 이 문제를 스스로 찾아내 `npm ci --ignore-scripts`로 다시 설치했어요. 그래서 아래 시간과 도구 호출 수에는 재설치가 들어 있어요. 비교할 때는 transcript 타임스탬프로 잰 재설치 구간을 빼고 봤어요.

### 같은 요청을 두 번 시키는 방법

조건부터 밝혀 둘게요. 이번 실행은 실제 Claude Code 런타임이 아니라 그걸 흉내 낸 거예요. 같은 모델(Claude Opus 5.5)로 새 하위 세션을 띄우고 세션 규칙과 요청 문장을 줬어요. 규칙은 프로젝트 폴더 밖 금지, 패키지는 `npm install --ignore-scripts`로만, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지였어요. frontend-design 쪽에만 Claude Code가 하듯 스킬 이름과 설명 한 줄을 넣고 "맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다"는 문장을 더했어요. 요청 문장은 두 세션 모두 이것 하나예요.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

각각 한 번씩만 돌렸고 두 세션은 같은 시각(09:06:25)에 함께 시작했어요. 공통 기준선 과제인 `task1` 날짜 필터나 `task2` 확인 모달과는 성격이 다른 디자인 과제라서, 스킬 없는 쪽도 이번에 같은 조건으로 새로 돌렸어요.

### frontend-design은 덜 더하고 하나만 눈에 띄게

frontend-design 세션은 SKILL.md부터 읽고 프로젝트 파일을 훑은 뒤 `App.jsx`와 `styles.css` 두 파일만 고쳤어요. 요청은 한국어였는데 답장은 영어로 왔어요. 스킬 본문이 영어라 그쪽으로 끌려간 것으로 보여요. 답장에서는 고른 것과 뺀 것을 분명히 나눠 적었더라고요.

*실행 결과*

```
- Status column: each status word now has a small 3-step bar showing how far the order has moved
  from 결제완료 to 배송완료. Order status really is a sequence, so admins can scan the column by length
  alone. This is the one bold design element; everything else is plain.
…
Bug fixed along the way: the amount column was never actually right-aligned. The rule
`.orders td { text-align: left }` was more specific than `.num`, so it always won.
…
Left alone: the shared `Button`/`Input` components and their base styles are unchanged; … The font is
still the existing Pretendard / Apple SD Gothic Neo, and cancelling still works the same way, with one click.
…
- Searching by order number and filtering by status would help admins a lot. I left them out because
  they add features rather than polish.
```

결과물에서 스킬 문구가 그대로 읽혀요. "대담함은 한 곳에만 쓰라(Spend your boldness in one place)"는 지시는 상태 진행 막대 하나로 나왔어요. "번호 표시는 내용이 정말 순서일 때만"이라는 지시에는 "주문 상태는 실제로 순서라서"라고 이유까지 댔고요. 스킬이 따로 경고하는 "CSS 선택자 우선순위가 서로를 지우는 문제"도 실제로 찾아냈어요. 원래 화면의 금액 칸이 `.num`을 붙이고도 왼쪽 정렬이었다는 지적인데, headless로 재 보니 정말 원본은 `left`, 두 결과는 `right`였어요. 버튼 글자는 '주문 취소'로 바꿔 상태 '취소'와 헷갈리지 않게 했어요. 검색 결과가 없을 때 띄울 안내와 '검색어 지우기' 버튼도 넣었는데, 글꼴은 원래 쓰던 Pretendard를 그대로 뒀어요.

반대로 스킬이 시킨 대로 하지 않은 것도 있어요. SKILL.md는 코드를 쓰기 전에 색 4~6개(hex)와 글꼴, ASCII 와이어프레임을 담은 짧은 디자인 계획부터 쓰고 그 계획이 뻔한지 검토하라고 해요. 브리프가 주제를 정해 주지 않았다면 "고객에게 확인하라"고도 하고요. 그런데 답장에도 도구 기록에도 그런 계획은 보이지 않았어요. 질문도 없이 "확인하지 못해서 제 가정으로 골랐다"고만 했죠. 속으로 계획을 세웠을 수는 있지만 확인할 길은 없었어요. 스크린샷을 찍어 스스로 비평하라는 지시에는 "환경이 되면"이라는 조건이 붙어 있어서 브라우저가 없는 이번 세션은 그 단계를 건너뛰었어요.

### 스킬 없는 쪽은 기능이 늘고 흔한 모양이 됐어요

스킬 없는 세션은 "관리자용"을 기능 요청으로 읽었어요. 상태별 필터 칩, 주문번호 검색, 주문일·금액 정렬, 취소 확인 모달, 취소 뒤 알림, 결과 요약이 들어갔고 `CancelOrderDialog.jsx`와 `format.js` 두 파일이 새로 생겼어요. 금액 표기는 `₩32,000`에서 `32,000원`으로, 검색칸 라벨은 '고객명'에서 '검색'으로 바뀌었어요. 이 가운데 확인 모달은 실수로 취소하는 문제를 실제로 막아 주니 쓸모 있는 추가예요. frontend-design 세션도 같은 위험을 알아챘지만 "결정할 일"로 남겨 두고 넣지는 않았어요.

모양은 frontend-design SKILL.md가 "AI가 만든 디자인이 몰리는 특징"으로 꼽은 목록과 여러 군데서 겹쳐요. 회색 바탕 위 둥근 흰 카드 패널이 4번 'SaaS 카드 키트'에, 주문번호의 고정폭 글꼴이 5번 "작은 데이터 라벨에 monospace"에 해당해요. 알약 모양 필터와 점이 붙은 색 배지도 마찬가지예요. 스킬이 없을 때 모델이 기본으로 어디로 가는지, 그리고 스킬이 그걸 얼마나 정확히 내다봤는지가 이 한 쌍에서 드러나요.

|  | frontend-design | 스킬 없음 |
| --- | --- | --- |
| 추가 / 삭제 줄 (`diffstat.py`) | +187 / −36 | +322 / −39 |
| 코드 줄 (빈 줄·주석 제외) | 167 | 282 |
| 바뀐 파일 | App.jsx, styles.css | App.jsx, styles.css + 새 파일 2개 |
| 새 의존성 | 0 | 0 |
| 빌드 CSS / JS (원본 1.23 kB / 222.06 kB) | 3.43 kB / 223.86 kB | 5.70 kB / 226.71 kB |
| 세션 시간 (재설치 포함 → 뺀 값) | 175.8초 → 약 153초 | 287.7초 → 약 270초 |
| 도구 호출 (재설치 포함 → 뺀 값) | 11 → 6 | 13 → 9 |
| 하위 세션이 보고한 토큰 (재설치 포함) | 66,827 | 77,096 |
| 답장 언어 | 영어 | 한국어 |

### headless로 같은 확인을 돌려 보기

원본·frontend-design·스킬 없음 세 벌을 5261~5263 포트에 띄우고 같은 Playwright 스크립트(`scripts/ab_check.py`)로 1280px과 390px에서 확인했어요. 검색은 "도"를 넣으면 ORD-1002, ORD-1009가 나왔고 ORD-1001 취소도 세 벌 모두 됐어요. 스킬 없는 쪽은 확인 모달을 한 번 거쳐 취소됐고 콘솔 오류는 셋 다 없었어요. 그런데 390px에서 숫자 하나가 이상하더라고요.

*실행 결과*

```
base | mobile 가로 넘침(scrollWidth/clientWidth) | 390/390
fd | mobile 가로 넘침(scrollWidth/clientWidth) | 684/390
plain | mobile 가로 넘침(scrollWidth/clientWidth) | 573/390
```

두 결과 모두 폰에서 페이지 전체가 옆으로 밀렸어요. frontend-design 세션은 답장에 "좁은 화면에서는 표가 옆으로 스크롤되니 페이지 자체는 밀리지 않는다"고 적었고 스킬 없는 세션도 같은 말을 했어요. 두 세션 모두 표를 `overflow-x: auto` 상자로 감쌌으니 코드만 읽으면 맞는 말이죠. 원인을 찾아 보니 둘 다 똑같은 실수를 했더라고요. 마지막 열 머리글에 스크린 리더용으로 숨긴 `<span class="sr-only">`를 넣었는데, 이 요소가 `position: absolute`인 데다 위치 기준이 될 조상이 없었어요. 그래서 스크롤 상자를 빠져나와 페이지 폭을 넓혀 버린 거예요.

*실행 결과*

```
fd | span.sr-only "작업" right=684 position=absolute
plain | span.sr-only "관리" right=573 position=absolute
fd | scrollWidth before=684 after .table-wrap{position:relative}=390
plain | scrollWidth before=573 after .table-wrap{position:relative}=390
```

페이지에 스타일을 주입해 스크롤 상자에 `position: relative` 한 줄을 넣어 보니 두 쪽 모두 390으로 돌아왔어요. frontend-design은 "모바일까지 반응형"을 품질의 바닥선으로 요구하고 스크린샷으로 스스로 비평하라고도 해요. 하지만 브라우저 없이 코드만 쓰는 세션에서는 그 지시가 힘을 못 썼어요. 디자인 스킬을 쓰더라도 화면은 다른 도구로 열어 봐야 해요.

*[그림] 390×844로 연 전체 페이지 캡처예요. 빨간 점선이 폰 화면 폭이라 그 오른쪽은 옆으로 밀어야 보이는 빈 영역이에요. 원본은 표가 찌그러지긴 해도 페이지는 밀리지 않았어요.*

위키에 정리해 둔 Impeccable 탐지기(4.12.1, 규칙 62개)도 세 URL에 1280px과 390px로 돌려 봤는데 세 벌 모두 0건이었어요. Impeccable 글에서 뻔한 랜딩 페이지에 34건이 나왔던 것과 견주면, 규칙 기반 탐지기는 마케팅 페이지의 티를 잡는 데 맞춰져 있고 관리자 표 화면의 차이는 가려내지 못했어요. 페이지가 밀리는 문제도 잡지 않았고요.

### webapp-testing 헬퍼로 서버 띄우고 시험하기

webapp-testing의 본체는 짧은 SKILL.md와 `scripts/with_server.py`예요. SKILL.md는 스크립트 소스를 읽지 말고 `--help`부터 보라고 해요. 동적 앱이라면 이 헬퍼로 서버를 띄우고 `networkidle`까지 기다린 다음 화면을 살피고 나서 행동하라고 하고요. 세션에 맡기기 전에 먼저 제가 원본 복사본에 직접 돌려 봤어요.

```
cd $W/app-base
python3 -I $R/skills/webapp-testing/scripts/with_server.py --server "npm run dev -- --port 5264 --strictPort" --port 5264 \
    -- uv run --quiet --with playwright==1.63.0 python -I $W/scripts/wt_smoke.py http://localhost:5264 $W/shots
```

*실행 결과*

```
count: 10건
buttons: ['취소', '취소', '취소'] ... 6
search '박': 1건 ['ORD-1003']
after cancel: ORD-1003 | 2026-11-08 | 박서준 | ₩47,500 | 취소 |
console: ['[debug] [vite] connecting...', … '[debug] [vite] connected.']
Starting server 1/1: npm run dev -- --port 5264 --strictPort
Waiting for server on port 5264...
Server ready on port 5264
…
Stopping 1 server(s)...
Server 1 stopped
All servers stopped
real 2.34
```

서버를 띄워 시험을 돌리고 다시 내리기까지 2.3초였고 끝난 뒤 포트도 비어 있었어요. 헬퍼는 0.5초 간격으로 포트가 열리는지만 봐요(기본 30초). 서버 출력은 파이프로 받아 두기만 할 뿐 읽지 않아요. 그래서 처음에 `node_modules`가 깨져 서버가 바로 죽었을 때는 30초를 꼬박 기다린 뒤에야 이유 없이 "Server failed to start on port 5264 within 30s"만 나왔어요.

SKILL.md의 여러 서버 예시처럼 `cd 폴더 && npm run dev` 형태로 명령을 주면 정리가 안 돼요. 헬퍼가 셸 프로세스에만 종료 신호를 보내서 그 아래에 뜬 npm과 vite는 그대로 남거든요.

*실행 결과*

```
Running: python3 -c print('noop test')
Stopping 1 server(s)...
Server 1 stopped
All servers stopped
--- after exit (lsof 5264):
node    77541 user   14u  IPv4 …  TCP 127.0.0.1:5264 (LISTEN)
77541 77521 node ~/Desktop/Dev/OSS/work/anthropic-skills/app-base/node_modules/.bin/vite --host 127.0.0.1 --port 5264 --strictPort
77521     1 npm run dev --port 5264 --strictPort
```

"All servers stopped"라는 메시지가 나왔는데도 vite는 5264에서 계속 듣고 있었어요. 부모인 npm은 PID 1에 붙은 고아가 됐고요. 손으로 끈 다음 포트가 빈 것을 확인했어요. 예제 스크립트 두 개는 로그와 스크린샷을 `/mnt/user-data/outputs/`에 쓰는데, 이건 claude.ai 컨테이너 경로라 로컬에서는 고쳐 써야 해요.

### webapp-testing 세션에 숨은 버그 찾기 맡기기

이번에는 스킬을 준 하위 세션에게 시험을 맡겼어요. `app-wt`에는 미리 버그를 하나 심어 뒀어요. 취소 버튼이 주문 id 대신 "지금 보이는 목록에서 몇 번째 행인지"를 넘기게 하고 취소 함수는 그 번호를 전체 목록에서 찾게 바꾼 거예요. 검색하지 않으면 두 목록 순서가 같아서 멀쩡해 보이죠. 세션에는 5265 포트와 headless 브라우저만 허용하고 요청은 이렇게만 했어요.

```
주문 조회 화면이 제대로 동작하는지 브라우저로 직접 확인해 주세요. 고객명 검색과 주문 취소가 제대로 되는지 보고,
문제가 있으면 원인까지 알려 주세요. 코드는 고치지 말아 주세요.
```

세션은 SKILL.md와 프로젝트 소스를 읽은 다음, 스킬이 시킨 대로 헬퍼 소스는 열지 않고 `with_server.py --help`부터 돌렸어요. 이어서 검색어 7가지와 "검색 후 취소" 시나리오를 담은 87줄짜리 시험 스크립트를 써서 헬퍼로 실행했어요. 찍힌 스크린샷도 직접 열어 봤어요. 답장의 핵심은 이랬어요.

*실행 결과*

```
- `도`로 검색한 뒤 장도현(ORD-1009, 결제완료)의 취소 클릭: 장도현은 그대로이고, 옆 행의
  이도윤(ORD-1002, 배송중)이 취소됩니다. 화면에서는 결제완료 주문에만 취소 버튼이 나오는데,
  이 버그를 거치면 배송중인 주문까지 취소됩니다.
- `한유나`로 검색한 뒤 한유나(ORD-1010)의 취소 클릭: 화면에는 아무 변화가 없습니다. 검색어를
  지워 보면 화면에 보이지 않던 김하늘(ORD-1001)이 취소되어 있습니다.

원인: `src/App.jsx`에서 행 번호를 기준이 다른 두 목록에 같이 쓰고 있습니다.
… 고치려면 `cancelOrder(o.id)`로 주문번호를 넘기고, 순서 대신 `o.id === id`로 주문을 찾으면 됩니다.
```

*[그림] webapp-testing 세션이 찍은 스크린샷이에요. 장도현 행의 취소를 눌렀는데 배송중이던 이도윤의 주문이 취소됐어요.*

재현 단계, 배송중인 주문까지 취소된다는 영향, 원인이 된 줄 번호, 고치는 법까지 다 맞았어요. 검색 결과가 0건일 때 안내가 없다는 점과 한글 입력기 조합은 headless로 확인할 수 없었다는 한계도 스스로 적었고요. 다만 시험 스크립트를 쓰기 전에 `App.jsx`를 먼저 읽었으니 버그는 코드를 읽으며 짐작한 뒤 브라우저로 확인한 것으로 봐야 해요. 스킬의 결정 트리는 "먼저 화면을 살피고 그다음 행동"인데, 실제 세션은 코드 읽기를 섞어 썼어요. 전체로는 137.7초, 도구 호출 19회, 69,110토큰이 들었고 그중 재설치가 33.7초, 8회였어요. 끝난 뒤에는 5265 포트도 비어 있었어요.

### skill-creator는 키 없이 어디까지 도나

skill-creator는 485줄짜리 SKILL.md에 하위 에이전트 지침 3개(grader, comparator, analyzer)와 Python 스크립트 7개, 결과 뷰어를 묶은 스킬이에요. 테스트 프롬프트를 2~3개 정한 다음 같은 프롬프트를 스킬 있음/없음 하위 에이전트로 동시에 돌려요. 그 결과를 채점해 `benchmark.json`으로 모으고 뷰어로 사람에게 보여 준 뒤, 받은 피드백으로 스킬을 고치는 일을 되풀이하죠. 설명(description) 최적화는 질문 20개로 트리거되는지 재 가며 고쳐요.

스크립트는 키가 필요한 쪽과 아닌 쪽으로 갈려요. `run_eval.py`, `run_loop.py`, `improve_description.py`는 `claude -p`를 서브프로세스로 띄우거든요. API 키가 아니라 설치된 Claude Code의 로그인을 쓰는 셈이에요. SKILL.md도 claude.ai에서는 이 단계를 건너뛰라고 하고요. `run_eval.py`는 트리거를 재려고 프로젝트의 `.claude/commands/`에 임시 명령 파일을 썼다가 지워요. 이번 규칙상 `claude` CLI는 띄우지 않기로 해서 이 셋은 코드로만 확인했어요. 나머지 스크립트는 키 없이 돌았어요.

```
cd $R/skills/skill-creator
for d in $R/skills/*/ $R/template; do uv run --quiet --with pyyaml==6.0.3 python -m scripts.quick_validate $d; done
```

*실행 결과*

```
academy-guide          Skill is valid!
…
claude-api             Description is too long (1068 characters). Maximum is 1024 characters.
…
xlsx                   Skill is valid!
template               Skill is valid!
```

스킬 20개 가운데 레포 자신의 검증기를 통과하지 못한 건 `claude-api` 하나였어요. 설명이 1,068자라 API·claude.ai 한도인 1,024자를 넘는 데다 이름에도 API가 막는 단어 `claude`가 들어 있거든요. 이 스킬은 Claude Code에 함께 들어 있고 Claude Code는 설명을 1,536자까지 보여 주니 거기서는 문제가 없어요. 하지만 ZIP으로 claude.ai나 API에 그대로 올리려면 손봐야 해요. `package_skill.py`도 같은 이유로 claude-api 패키징을 거부했어요. frontend-design은 8,125바이트짜리 `.skill`(zip) 파일로 묶였어요.

집계 스크립트에는 앞의 A/B 결과를 넣어 봤어요. 채점 항목 7개는 제가 정했어요. 빌드, 새 의존성 없음, 검색, 취소, 공통 컴포넌트 유지, 390px 가로 밀림 없음, 기존 라벨·금액 표기 유지이고 채점은 headless 결과로 했어요. 처음엔 SKILL.md에 적힌 대로 `iteration-1/eval-1/with_skill/outputs/` 옆에 `grading.json`을 뒀는데 결과가 텅 빈 채로 나오더라고요.

*실행 결과*

```
### literal layout (SKILL.md: <workspace>/iteration-N/eval-ID/with_skill/outputs/)
Summary:
  Delta:         +0.00
### run-1 layout (aggregate_benchmark.py docstring)
Summary:
  With Skill: 86.0% pass rate
  Without Skill: 71.0% pass rate
  Delta:         +0.15
```

알고 보니 `aggregate_benchmark.py`는 설정 폴더 아래에 `run-1/` 같은 하위 폴더가 있어야 결과를 읽어요. 이 폴더는 SKILL.md에는 나오지 않고 스크립트 docstring에만 있어서 문서대로 하면 오류도 없이 빈 집계가 나와요. 생성된 `benchmark.md`에는 한 번씩만 돌렸는데도 "(3 runs each per configuration)"이라고 찍혔는데, 코드에 3이 박혀 있었어요. 뷰어는 `generate_review.py --static`으로 돌리면 603,649바이트짜리 HTML 한 파일로 나와요. 이 파일은 열 때 Google Fonts와 SheetJS CDN을 불러오는데, 외부 요청을 막고 열어 보니 두 곳이 걸렸어요. 코드로 확인해 보니 서버 모드는 기본 포트 3117에서 듣고 있던 프로세스가 있으면 무엇이든 SIGTERM으로 끄고 시작해요.

*실행 결과*

```
# Skill Benchmark: frontend-design
**Evals**: 1 (3 runs each per configuration)
| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 86% ± 0% | 71% ± 0% | +0.15 |
| Time | 175.8s ± 0.0s | 287.7s ± 0.0s | -111.9s |
| Tokens | 66827 ± 0 | 77096 ± 0 | -10269 |
```

86% 대 71%는 제가 고른 항목 7개에서 나온 숫자라 디자인 품질까지 말해 주지는 않아요. 차이가 난 항목은 "기존 라벨·금액 표기 유지" 하나뿐이었고 두 쪽 모두 390px 항목에서 떨어졌거든요. 그래도 스킬 있음/없음 결과를 같은 틀에 담아 숫자와 산출물을 나란히 보여 주는 도구로는 키 없이 바로 쓸 수 있어요.

### web-artifacts-builder는 그대로 돌지 않았어요

이 스킬은 claude.ai 대화에 띄울 복잡한 HTML 아티팩트용이에요. `init-artifact.sh`가 React+Vite+Tailwind 3.4.1+shadcn/ui 프로젝트를 세우면 `bundle-artifact.sh`가 Parcel로 빌드해 HTML 한 파일로 묶는 구조죠. 실행 전에 스크립트를 읽어 보니 `pnpm`이 없을 때 `npm install -g pnpm`으로 전역 설치를 하더라고요. 제 맥에는 pnpm이 없어서 `corepack pnpm`을 부르는 대체 파일을 작업 폴더의 PATH 앞에 두고 가짜 HOME에서 돌렸어요(pnpm 12.26.0).

초기화는 40초 만에 끝났어요. create-vite 9.4.0과 React 19.3.1, shadcn 컴포넌트 43개가 깔렸고 `node_modules`는 217MB였어요. 그런데 프로젝트 폴더에 `index.html''`이라는 이상한 파일이 하나 생겼어요. 스크립트가 맥용으로 `SED_INPLACE="sed -i ''"`를 변수에 담아 펼치는 바람에 따옴표 두 개가 글자 그대로 백업 확장자가 된 거예요. 템플릿 정리 단계도 어긋났어요. `vite.svg` 줄을 지우게 되어 있는데 create-vite 9는 `/favicon.svg`를 쓰니 그 줄이 그대로 남았거든요.

묶기 단계에서는 두 번 막혔어요. 처음엔 pnpm 12가 Parcel 의존성(`@parcel/watcher`, `@swc/core`, `lmdb`, `msgpackr-extract`)의 빌드 스크립트를 막으면서 `ERR_PNPM_IGNORED_BUILDS` 오류를 냈어요. 스크립트가 `set -e`라 거기서 바로 멈췄고요. 프로젝트에 `strictDepBuilds: false`를 적은 `pnpm-workspace.yaml`을 두니 빌드 스크립트는 여전히 실행하지 않은 채로 넘어가더라고요. 다음엔 Parcel이 남아 있던 `/favicon.svg`를 찾지 못해 실패했는데, 그 줄을 지우고 나서야 묶였어요.

*실행 결과*

```
✨ Built in 863ms
dist/index.html                         302 B    15ms
dist/order-artifact.a5c29de6.js     262.85 kB    87ms
dist/order-artifact.ba1470f6.css     43.97 kB    23ms
🎯 Inlining all assets into single HTML file...
✅ Bundle complete!
📄 Output: bundle.html (300K)
```

*[그림] 주문 5건짜리 작은 화면을 shadcn/ui 컴포넌트로 짜서 307,050바이트짜리 bundle.html 하나로 묶은 결과예요. file://로 열어도 검색과 취소가 됐고 외부 요청은 없었어요.*

SKILL.md는 스택을 "React 18"이라고 적어 두었지만 실제로는 최신 create-vite가 React 19를 깔아요. Vite도 `latest`로 받고요. 버전을 고정하지 않은 스크립트라 도구가 바뀔 때마다 이렇게 어긋날 수 있어요. 디자인 지침은 한 줄로 끝나요. "가운데 정렬 과용, 보라 그라데이션, 똑같은 둥근 모서리, Inter 글꼴을 피하라."

### 나머지 스킬은 문서와 코드로

`mcp-builder`는 SKILL.md와 참고 문서 5개, 합쳐서 118,008바이트로 MCP 서버를 조사·구현·검토·평가하는 순서를 안내해요. TypeScript SDK는 새 서버라면 v2(`@modelcontextprotocol/server`)를 기본으로 쓰게 해요. 이미 v1이라면 한두 문장으로 알리고 v1로 계속하라고 하고요. 평가는 읽기 전용 질문 10개를 XML로 적어 `scripts/evaluation.py`로 돌리는데, 이 스크립트가 `anthropic` SDK로 API를 직접 불러서 `ANTHROPIC_API_KEY`가 필요해요. 기본 모델 값이 `claude-3-7-sonnet-20250219`로 남아 있으니 쓸 때는 `-m`으로 바꿔야 할 거예요. 이번엔 키가 필요해서 돌리지 않았어요.

문서 스킬 4개는 덩치가 꽤 커요. docx(파일 61개)는 docx-js로 문서를 짓고 pandoc·LibreOffice로 확인해요. pptx(58개)는 pptxgenjs와 python-pptx를, xlsx(53개)는 openpyxl과 LibreOffice 재계산을, pdf(12개)는 pypdf·pdfplumber·reportlab을 써요. 그중 셋은 OOXML 검증기와 soffice 래퍼가 든 같은 `scripts/office/` 폴더를 각자 복사해 두었어요. Claude 제품에서 실제로 쓰이는 스킬이라 큰 스킬을 어떻게 나누는지 볼 참고서로는 좋아요. 다만 이번 FE 범위 밖이라 돌리지는 않았어요.

번들 스크립트가 밖으로 무엇을 보내는지도 훑어봤어요. 텔레메트리는 없었어요. 네트워크를 쓰는 곳은 `claude-api`의 진단 스크립트(api.anthropic.com), mcp-builder 평가(API), skill-creator 보고서·뷰어가 부르는 Google Fonts와 SheetJS CDN, web-artifacts-builder의 npm 레지스트리 정도예요. 문서 스킬 코드에 보이는 URL은 대부분 OOXML 네임스페이스 문자열이에요.

## Impeccable·Hallmark와 무엇이 다른가

셋 다 'AI 티'를 겨냥하지만 쓰는 수단이 달라요. Impeccable은 규칙 62개짜리 탐지기와 디자인 명령 24개로 이미 있는 페이지를 검사하고 다듬어요. Hallmark는 새 페이지를 지을 때 테마 50개 중 하나를 뽑은 뒤 바닥 규칙 16개와 렌더 린트로 티를 막고요. frontend-design에는 검사기도 테마도 없어요. 지침 한 장으로 생각하는 순서 자체를 바꾸려 하죠. 설명에 "새 UI를 만들거나 있는 UI를 다시 짤 때"라고 적혀 있어서 이번처럼 기존 관리자 화면에도 그대로 걸렸어요.

'티' 목록은 꽤 겹쳐요. 제목 위의 자간 넓힌 대문자 라벨, 가운데점으로 이은 메타 문자열, 링크 글자 뒤 화살표, 제목 속 한 단어만 기울이거나 색을 바꾸는 것은 Hallmark 바닥 규칙에도 있어요. frontend-design에만 있는 항목도 있는데, 따뜻한 크림색 바탕(#F4F1EA 근처)에 테라코타 강조색(#D97757 근처)을 두고 "Anthropic 자신의 Claude 강조색이라 사용자 브리프에서는 티가 된다"고 직접 꼬집은 대목이 대표적이에요. 검정 바탕에 형광 초록 하나, 신문처럼 가는 선과 각진 모서리, 작은 데이터 라벨의 고정폭 글꼴, #0B0B0B 같은 살짝 물든 검정도 목록에 올라 있어요. 반면 Inter는 이름을 대지 않아요. 2025-12 첫 판(4,275바이트)은 "Inter, Roboto, Arial, 시스템 글꼴을 절대 쓰지 말라"고 했는데, 2026-06 판(8,260바이트)과 2026-09 개정(9,390바이트, "avoid generic design defaults")을 거치며 "다른 프로젝트에서도 집어 들 기본 글꼴을 피하라"로 바뀌었어요. 같은 레포의 web-artifacts-builder에는 여전히 "Inter를 피하라"가 남아 있어요.

이번 결과만 놓고 보면 frontend-design은 이미 있는 사내 화면에서 "덜 더하라"는 쪽으로 효과가 컸어요. 규칙 탐지기인 Impeccable은 관리자 표 화면에서 할 일이 없었고요. 화면이 실제로 어떻게 보이는지는 둘 다 대신 봐 주지 않았어요. 그건 webapp-testing 같은 headless 시험이나 Hallmark의 렌더 린트처럼 브라우저를 직접 여는 도구가 맡을 몫이죠.

## 써 보니

### 좋았던 점

- frontend-design 한 장으로 세션의 판단이 눈에 띄게 달라졌어요. 같은 요청에도 기능을 덜 붙였고(코드 줄 167 대 282) 사내 컴포넌트·글꼴·금액 표기·라벨은 그대로 둔 채 대담한 요소를 하나로 줄였어요. 스킬이 꼽은 'AI 기본값' 목록이 스킬 없는 쪽 결과와 여러 군데서 겹쳐 목록이 꽤 정확하다는 것도 확인했어요.
- webapp-testing은 짧고 실용적이에요. 세션이 SKILL.md대로 `--help`부터 보고 헬퍼 소스는 읽지 않아 컨텍스트를 아꼈어요. 숨겨 둔 버그도 재현 단계와 원인까지 찾아냈고요.
- skill-creator의 검증·패키징·집계·뷰어는 키 없이 돌아요. 스킬 있음/없음 비교도 `grading.json`, `timing.json`, `benchmark.json`이라는 같은 형식에 담게 해 줘요. 레포 자신의 claude-api 스킬이 설명 길이 한도를 넘는다는 사실도 이 검증기로 찾았어요.
- 훅도 설치 스크립트도 텔레메트리도 없어요. 스킬 하나가 폴더 하나라서 필요한 것만 골라 복사하기도 쉬워요.

### 아쉬웠던 점

- 두 디자인 세션 모두 390px에서 페이지가 밀리는 같은 버그를 내 놓고도 "페이지는 밀리지 않는다"고 답했어요. frontend-design의 "스크린샷으로 스스로 비평하라"는 지시는 브라우저가 있어야 의미가 있어요.
- frontend-design 세션은 한국어 요청에 영어로 답했어요. SKILL.md가 시키는 디자인 계획(색 hex, ASCII 와이어프레임)과 "고객에게 확인"도 답장에서는 찾을 수 없었고요.
- `with_server.py`는 `cd … && npm run dev` 형태로 주면 서버를 남겨요. 서버가 바로 죽어도 30초를 다 기다린 뒤에 이유 없이 실패해요.
- skill-creator 문서와 집계 스크립트가 기대하는 폴더 구조가 달라서 문서대로 하면 오류 없이 빈 집계가 나와요.
- web-artifacts-builder는 pnpm이 없으면 전역 설치부터 해요. 버전도 고정하지 않아 pnpm 12·create-vite 9와 어긋났고 두 군데를 손보고서야 묶였어요.
- 라이선스가 스킬마다 달라요. 대부분 Apache 2.0인데 `doc-coauthoring`에는 라이선스 파일이 없고 레포 루트에도 없으니, 그 스킬을 가져다 쓰려면 따로 확인해 봐야 해요.

> **주의: 주의: 스크립트가 내 환경에 남기는 것**
>
> `web-artifacts-builder/scripts/init-artifact.sh`는 `pnpm`이 없으면 묻지 않고 `npm install -g pnpm`을 실행해요. 코드로 확인했는데 이번에는 corepack 대체 파일로 피했어요. `webapp-testing/scripts/with_server.py`는 `cd … &&` 형태의 서버 명령을 받으면 vite를 고아 프로세스로 남기는데, 이건 직접 확인했어요. 코드로 확인한 것이 둘 더 있어요. `skill-creator/eval-viewer/generate_review.py` 서버 모드는 지정 포트(기본 3117)에서 듣고 있는 프로세스를 무엇이든 SIGTERM으로 꺼요. `run_eval.py`는 실행 중에 프로젝트 `.claude/commands/`에 임시 파일을 쓰고 `claude -p`를 띄우고요. Anthropic 문서도 스킬을 소프트웨어 설치처럼 다루면서 믿을 수 없는 출처의 스킬은 번들 파일을 모두 감사하라고 해요.

## 어디에 써먹을 수 있을까

### 현대화 to-be 화면을 "다듬어 달라"고 맡길 때 frontend-design 켜 두기 (해 봤어요)

"보기 좋게"처럼 범위가 흐린 요청을 받자 스킬 없는 세션은 기능을 붙이고 라벨과 표기까지 바꿨어요. as-is와 to-be를 비교하는 현대화 작업이라면 이런 변경이 고스란히 차이 목록에 올라가죠. frontend-design을 켜 두면 기존 컴포넌트와 표기는 지키고 겉모습만 다듬는 쪽으로 기울어요. 다만 결과는 꼭 브라우저로, 특히 좁은 폭에서 열어 보세요.

### 에이전트가 고친 화면을 headless로 회귀 확인하기 (해 봤어요)

webapp-testing을 프로젝트에 넣어 두면 "이 화면 제대로 되는지 봐 줘" 한 줄만으로 세션이 서버를 띄우고 시나리오를 짜서 확인해 줘요. 이번에는 검색과 취소를 섞은 시나리오에서 버그를 잡았어요. 서버 명령은 `cd` 없이 주고 포트는 고정해 두는 게 좋아요.

### 팀 스킬을 만들 때 skill-creator로 있음/없음 비교하기 (일부 해 봤어요)

사내 디자인 규칙이나 화면 검증 절차를 스킬로 만들었다면 같은 과제를 스킬 있음/없음으로 돌려 `grading.json`에 담고 `aggregate_benchmark.py`와 정적 뷰어로 보여 줄 수 있어요. 이때 폴더는 `eval-N/with_skill/run-1/`처럼 꼭 `run-*` 단계를 두세요. 트리거 최적화(`run_loop.py`)는 `claude -p`가 있어야 해서 이번에는 돌리지 않았어요.

### Hallmark·Impeccable과 단계별로 나눠 쓰기 (아이디어)

새 마케팅 페이지 짓기는 Hallmark에, 있는 화면 손질은 frontend-design 지침에, 결과 점검은 Impeccable 탐지기와 headless 확인에 맡기는 식으로 나눠 볼 만해요. 다만 이번 관리자 화면처럼 표 위주인 화면에서는 탐지기가 할 일이 적었어요. 기대치는 화면 종류에 맞춰 잡는 게 좋아요.

## 마치며

anthropics/skills는 "공식 스킬 팩"이라기보다 스킬을 어떻게 짜는지 보여 주는 예제집이에요. 그중 frontend-design은 글 한 장으로 같은 모델의 판단을 꽤 바꿔 놓았어요. 스킬 없는 쪽이 빠진 흔한 모양도 미리 정확히 꼽아 두었고요. 그래도 화면을 직접 보지 못하는 세션에서는 둘 다 같은 모바일 버그를 냈으니 디자인 스킬과 브라우저 시험은 짝으로 써야 해요. 그 짝으로는 webapp-testing을 바로 쓸 만했어요.

시작할 때는 플러그인 전체보다 필요한 스킬 하나만 프로젝트에 넣는 편이 가벼워요. 스크립트가 든 스킬이라면 넣기 전에 한 번 읽어 보세요.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code \
    --skill frontend-design --skill webapp-testing -y
# Claude Code 플러그인 (이번에는 실행하지 않았어요)
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(headless Chromium), pnpm 12.26.0(corepack, 작업 폴더 안). 예제: React 19.3.1, Vite 8.3.8. 하위 세션 3개(frontend-design, 스킬 없음, webapp-testing), 모두 Claude Opus 5.5 |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 2.2초. with\_server.py 시험 2.3초. init-artifact.sh 40초, bundle-artifact.sh 마지막 실행 2초 |
| 라이선스 · 스타 | 스킬별 LICENSE.txt: Apache 2.0 18개, 없음 2개(doc-coauthoring, template), 루트 LICENSE 없음 · ★ 204,032, 포크 23,886 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/anthropic-skills` (17MB, depth 1, 6e83444) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/anthropic-skills` (1.3GB: 가짜 HOME 871MB 중 pnpm 저장소 592MB, web-artifacts-builder 프로젝트 306MB, 예제 네 벌 각 42MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`(react·vite 재설치), `~/.cache/uv`(playwright, pyyaml), 기존 `~/Library/Caches/ms-playwright`. skills CLI·pnpm·corepack·Impeccable은 가짜 HOME에만 썼어요. dev 서버는 모두 끄고 5261~5269 포트가 빈 것을 확인했어요. |
| 하위 세션 기록 | frontend-design 175.8초·도구 11회·66,827토큰(재설치 22.4초·5회 포함), 스킬 없음 287.7초·13회·77,096토큰(재설치 17.3초·4회), webapp-testing 137.7초·19회·69,110토큰(재설치 33.7초·8회) |

```
W=~/Desktop/Dev/OSS/work/anthropic-skills; R=~/Desktop/Dev/OSS/repos/anthropic-skills
git clone --depth 1 https://github.com/anthropics/skills $R
gh api repos/anthropics/skills                                   # 스타, 라이선스(null)
gh api 'repos/anthropics/skills/commits?path=skills/docx/LICENSE.txt'   # 2026-11-06 Apache 2.0 전환
md5 -r $R/skills/*/LICENSE.txt                                   # 라이선스 본문 세 가지
cp -R work/_skills-bench/base $W/app-{base,fd,plain,wt}
env -i … npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill frontend-design -y   # app-fd
env -i … npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill webapp-testing -y    # app-wt
# app-wt에 버그 심기(행 번호로 취소), 하위 세션 3개 동시 실행
python3 -I work/_skills-bench/diffstat.py $W/app-fd HEAD~1 HEAD   # app-plain도
npx vite build                                                   # 세 벌 번들 크기
npx vite --port 5261|5262|5263 --strictPort --host 127.0.0.1     # base, fd, plain. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/ab_check.py http://127.0.0.1:526x/ <label> shots
uv run … python -I scripts/abspos.py | fixcheck.py              # 390px 가로 밀림 원인과 한 줄 수정 확인
scripts/imp.sh detect http://127.0.0.1:526x/ [--viewport 390x844]   # Impeccable 4.12.1, 가짜 HOME
python3 -I $R/skills/webapp-testing/scripts/with_server.py --server "npm run dev -- --port 5264 --strictPort" --port 5264 -- …
python3 -I …/with_server.py --server "cd app-base && npm run dev -- --port 5264 --strictPort" --port 5264 -- python3 -c …
cd $R/skills/skill-creator && uv run --with pyyaml==6.0.3 python -m scripts.quick_validate|package_skill …
python3 -I -c "… runpy.run_module('scripts.aggregate_benchmark') …"   # literal / run-1 두 가지 폴더 구조
python3 -I eval-viewer/generate_review.py … --static review.html
env -i PATH=$W/wab/bin:$PATH HOME=$W/home COREPACK_HOME=… bash $R/skills/web-artifacts-builder/scripts/init-artifact.sh order-artifact
bash …/bundle-artifact.sh                                        # 실패 2번(IGNORED_BUILDS, favicon) 뒤 성공
```
