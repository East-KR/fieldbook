---
name: 2026-12-04-storybook
description: "원문 글: Storybook 11, 차이는 테스트에서. 주류 컴포넌트 워크숍 Storybook을 같은 주문 관리 예제에 붙여 봤어요. init부터 Vitest·접근성·상호작용 테스트, 그리고 11에서 기본이 된 에이전트 스킬과 MCP 서버까지요."
metadata:
  type: "article"
  title: "Storybook 11, 차이는 테스트에서"
  date: "2026-12-04"
  repo: "storybookjs/storybook"
  tags: ["AI×FE", "에이전트 스킬", "MCP", "테스트", "접근성", "디자인 시스템"]
  reading_minutes: 31
  byline: "github.com/storybookjs/storybook 읽는 데 31분 storybook 11.0.2 · 소스 c2dbf28 (next, 2026-12-03)"
  human_page: "../../site/2026-12-04-storybook.html"
---

# Storybook 11, 차이는 테스트에서

주류 컴포넌트 워크숍 Storybook을 같은 주문 관리 예제에 붙여 봤어요. init부터 Vitest·접근성·상호작용 테스트, 그리고 11에서 기본이 된 에이전트 스킬과 MCP 서버까지요.

## 요약

Storybook 11을 주문 관리 예제에 붙여 `init`부터 테스트, 에이전트 스킬과 MCP까지 직접 돌려 봤어요. 테스트 묶음은 바로 쓸 만했고, 에이전트 기능은 재사용보다 검증 습관 쪽에서 차이가 났어요.

**판정: 써 볼 만해요** 스토리 18개 테스트가 5.2초에 돌았고 일부러 넣은 버그 셋을 모두 잡았어요. 다만 텔레메트리가 기본으로 켜져 있고 `init`이 무거우니 `STORYBOOK_DISABLE_TELEMETRY=1`과 `"latest"` 고정을 같이 챙기세요. 세 세션 비교는 각 1회예요.

### 어떻게 동작하나요

1. **스토리 쓰기**: 컴포넌트마다 `*.stories.jsx`에 상태를 적고 `play`로 클릭·입력을 넣어요
2. **매니페스트**: 스토리와 prop 타입, JSDoc을 JSON으로 묶어요
3. **스킬·CLI·MCP**: 에이전트가 `docs list`, `docs show`로 컴포넌트 문서를 받아요
4. **테스트 실행**: Vitest가 headless Chromium에서 상호작용과 axe-core 검사를 돌려요
5. **리뷰 페이지**: 바뀐 스토리를 묶어 사람이 로컬에서 훑어봐요

### 왜 지금 Storybook을 봤나

Fieldbook의 디자인·QA 가이드에서 Storybook은 계속 "(Fieldbook 미검증)" 꼬리표를 달고 있었어요. 컴포넌트를 상태별로 보고 문서화하는 도구라는 건 누구나 알지만, 이 실험대에서 붙여 보고 잰 적은 없었거든요.

마침 Storybook 11.0이 12월 1일에 나왔어요. 11부터는 `init`이 에이전트용 스킬과 `AGENTS.md` 섹션을 깔지 묻는데 기본 답이 yes예요. 주류 도구가 직접 내놓은 에이전트 기능은 어떤지, 사내 공통 컴포넌트를 에이전트가 더 잘 재사용하게 되는지 궁금했어요.

1. **붙이기**: 공통 예제 앱 order-admin에 `init`
2. **스토리**: 공통 컴포넌트와 취소 확인 모달
3. **테스트**: 접근성·상호작용·시각 회귀
4. **세 세션**: 스킬 없음, 스킬, MCP에 같은 과제

### 11에서 달라진 건 에이전트 쪽 네 겹

Storybook은 컴포넌트를 앱과 떼어 놓고 상태별로 그려 보는 워크숍이에요. 9 이후로는 테스트 도구가 됐고, 11에서는 에이전트 쪽에 무게가 실렸어요.

스킬은 얇아요. SKILL.md 일곱 개를 합쳐도 8,117바이트이고, 실제 지침은 `npx storybook skills <id>`가 프로젝트 설정을 읽고 그때그때 출력하거든요. MCP는 같은 도구를 개발 서버의 `/mcp`로 내놓는데, 문서는 이제 MCP보다 스킬을 권해요.

1. **스킬**: `component-docs`, `write-stories`, `test-stories`, `ui-review` 등
2. **`AGENTS.md` 섹션**: 컴포넌트 찾기 → 스토리 쓰기 → 테스트 → 리뷰 안내의 네 단계
3. **`storybook tools` CLI**: 문서 목록·상세, 바뀐 스토리 찾기, 테스트 실행. 대부분 개발 서버 없이 돌아요
4. **MCP 서버**: `@storybook/addon-mcp`가 도구 8개를 `/mcp`로 내놓아요

*[그림] 개발 서버의 /mcp 페이지. 도구 8개가 세 묶음(dev, docs, test)으로 보여요.*

### `init` 한 번에 따라오는 것들

기본값 `--yes`에 `--no-dev`만 붙여 돌렸더니 39.5초가 걸렸어요. 컴포넌트 워크숍에 더해 Vitest 브라우저 테스트, 접근성 검사, 스킬 7개, `AGENTS.md` 섹션이 한꺼번에 깔려요.

눈에 띈 건 고정되지 않은 것들이에요. `vitest`와 `playwright`를 포함한 의존성 5개가 `package.json`에 `"latest"`로 들어가고, 스킬은 `npx skills@latest`로 받아 와요. 스킬 내용은 `v11.0.2` 태그로 고정되지만 그걸 까는 CLI는 고정되지 않는 거죠. `CLAUDE.md`는 만들지 않았으니 쓰는 에이전트가 `AGENTS.md`를 읽는지 확인해 두세요.

- 39.5 초: `init` 1회, 브라우저 내려받기 포함
- 39MB → 150MB: `node_modules` 크기
- 49 개: 새로 생기거나 바뀐 파일
- +586 MB: 폴더 밖 Playwright 브라우저 캐시

### 스토리 18개를 쓰고 테스트를 돌렸어요

사내 공통 컴포넌트를 `Button`, `Input`, `Select`, `ConfirmDialog` 넷으로 늘리고 스토리 파일 다섯 개에 스토리 18개를 썼어요. 형식은 `write-stories` 스킬 출력이 알려 준 CSF Factories예요. App 스토리의 `play`는 '취소'를 누르면 모달이 뜨는지, '닫기'를 누르면 주문이 그대로인지 확인해요.

스킬이 안내한 `npx storybook tools test run`을 돌리자 18개가 5.2초 만에 통과했어요. 접근성 검사는 원래 예제 앱에 있던 문제도 하나 찾아냈고요. 주문 표의 제목 칸 `<th></th>`이 비어 있다는 `empty-table-header`인데, 그동안 디자인 스킬을 여러 개 돌리면서도 이걸 알려 준 세션은 없었어요.

*[그림] ConfirmDialog Confirm 스토리. Interactions 패널에 play의 세 단계가 PASS로 나와요.*

*[그림] Accessibility 패널에서 본 빈 표 제목 칸. 사이드바의 노란 세모가 경고가 있는 스토리예요.*

출력 끝에는 에이전트에게 하는 말도 붙어요. 네 변경이 만든 것만 고치고 나머지는 보고하라, 대비 같은 시각 문제는 디자인을 바꾸기 전에 물어보라는 두 줄이에요.

### 일부러 망가뜨리면 무엇이 잡히나

세 군데를 일부러 망가뜨렸어요. 모달의 '닫기'에 `onConfirm`을 연결하고, 위험 버튼 글자색을 흐리게 하고, `Input`의 `<label>`에서 `htmlFor`를 뺐어요. 뒤바꾼 핸들러와 끊긴 라벨은 상호작용 테스트가 잡아 실패 3건이 나왔어요. 입력칸에 `placeholder`가 있어서 axe는 라벨 문제를 놓쳤거든요.

대비 2.59:1은 serious로 잡혔지만 기본이 "경고"라 실행은 실패하지 않았어요. 게다가 `npx vitest run --project=storybook`을 직접 돌리면 이 경고가 한 줄도 안 보여요. `.storybook/preview.jsx`에 `a11y: { test: 'error' }`를 넣어야 실패가 돼요.

시각 회귀의 기본 경로인 Chromatic은 계정이 필요해서 해 보지 않았어요. 대신 Vitest의 `toMatchScreenshot`으로 비교했는데, 버튼 좌우 여백을 14px에서 18px로 바꾸자 바로 실패했어요.

*[그림] 왼쪽부터 기준, 버튼 여백을 바꾼 뒤, 차이 이미지. 버튼 둘레만 빨갛게 나와요.*

기준 이미지는 OS마다 따로 생겨요. CI에서 쓰려면 CI와 같은 OS에서 기준을 만들어야 해요.

### 같은 과제를 세 세션에 줬더니

이제 본론이에요. 프로젝트를 세 벌 복사해 '반품 요청' 화면을 새로 만드는 같은 과제를 줬어요. A는 스킬·`AGENTS.md`·MCP를 뺀 프로젝트, B는 `init` 기본 그대로, C는 스킬 대신 MCP예요. 셋 다 같은 모델의 하위 세션이고 실제 런타임이 아니라 흉내라는 건 감안해야 해요.

재사용은 갈리지 않았어요. 셋 다 공통 컴포넌트 4/4를 썼고 날 태그는 0이었고, 스토리도 같은 수만큼 썼어요. 컴포넌트가 네 개뿐이고 한 폴더에 있으니 A도 README와 기존 스토리만 보고 찾아낸 거예요.

갈린 곳은 검증이에요. A는 평범한 `npx vitest`를 돌려 접근성 경고를 볼 길이 없었고, B와 C는 Storybook 테스트 명령을 써서 기존 경고를 사용자에게 알렸어요.

*[그림] C 세션이 쓴 ReturnRequest 스토리. 공통 Select·Input·Button을 그대로 써서 원래 화면과 모양이 같아요.*

- 69,986 토큰: A 없음, 146.1초 (1회)
- 76,119 토큰: B 스킬, 142.4초, 1.09배 (1회)
- 90,451 토큰: C MCP, 197.3초, 1.29배 (1회)

MCP는 개발 서버가 떠 있어야 하고 도구 8개의 설명만 19,707바이트예요. 이 작은 저장소에서는 스킬 쪽이 싸게 먹혔어요. 다만 재사용을 가르기에는 너무 쉬운 저장소였어요. 컴포넌트가 다른 저장소에 있거나 기존 스토리가 없을 때는 결과가 다를 수 있어요.

### 리뷰 페이지, 그리고 밖으로 나가는 것

B와 C는 답장 끝에 `/ui-review`를 안내했어요. `AGENTS.md` 4단계가 시킨 그대로죠. MCP `review-create`를 직접 불러 보니 바뀐 스토리를 묶은 페이지가 로컬 개발 서버 안에 생겼고, 바깥으로 올라가지는 않았어요. 무엇을 보여 줄지는 에이전트가 고르니 "AI가 고른 일부"로 봐야 해요.

텔레메트리는 로컬 수신기로 돌려 확인했어요. 명령 세 개에 이벤트가 7개 나왔고, 모든 이벤트에 에이전트 이름 `claude`가 들어 있었어요. 패키지 판과 애드온 목록, 테스트·접근성 위반 수 같은 숫자도 함께 가요. 컴포넌트 이름이나 파일 경로, 소스 내용은 보지 못했어요.

*[그림] review-create가 만든 리뷰 페이지. 그룹 제목과 이유는 에이전트가 적은 글이에요.*

하나 걸린 것도 있어요. MCP `test-run`을 부른 개발 서버가 포트 23315를 계속 잡고 있어서, 다른 복사본의 테스트가 "Port 23315 is already in use"로 실패했어요. 개발 서버를 끄자 다시 통과했고요.

### 써 보니

**된 것**

- `init` 한 번에 스토리·Vitest 브라우저 테스트·접근성 검사가 묶여 돌아가요
- `play`가 핸들러 뒤바뀜과 라벨 연결 끊김을 잡았어요
- `storybook tools test run` 출력에 에이전트가 따를 행동 지침까지 나와요
- JSDoc 한국어 설명이 `docs list`·`docs show`에 그대로 실려요
- Vitest `toMatchScreenshot`으로 로컬 시각 회귀가 됐어요

**안 된 것 · 아쉬운 것**

- 이 저장소에서는 스킬·MCP가 재사용을 늘리지 않았어요 (1회)
- 접근성 검사 기본이 "경고"라 실행이 실패하지 않아요
- JS 프로젝트에서는 props 타입이 `any`로 나와요
- 문서와 11.0.2 동작이 한 곳 달라요. `storybook-init` 스킬까지 설치해요
- Chromatic 시각 테스트는 계정이 필요해서 해 보지 않았어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 사내 공통 컴포넌트가 있고 에이전트에게 화면을 맡기는 팀
- 에이전트 작업의 마지막 검증을 `npx storybook tools test run --changed`로 묶고 싶을 때
- to-be 컴포넌트의 상태별 모양을 기준 이미지로 남기고 싶을 때

**이럴 땐 글쎄요**

- 컴포넌트 몇 개가 한 폴더에 있는 작은 저장소에서 재사용 효과만 기대할 때
- 의존성과 디스크가 늘어나는 걸 받기 어려운 프로젝트
- 스토리를 바깥 클라우드로 보낼 수 없는데 Chromatic 기본 경로를 쓰려 할 때

### 어디에 써먹을 수 있을까

- **공통 컴포넌트를 에이전트에게 알려 줄 때** [해 봤어요]: JSDoc에 언제 쓸지 적고 스토리를 달면 `docs list`와 `docs show`가 그대로 에이전트에게 줘요. 이번 저장소에서는 효과가 드러나지 않았어요.
- **에이전트 작업의 마지막 검증을 테스트로 할 때** [해 봤어요]: `npx storybook tools test run --changed`는 바뀐 스토리만 골라 상호작용·접근성 검사를 돌려요. 접근성 검사는 새 화면만 먼저 막을 수 있어요.
- **새 컴포넌트의 기준 이미지를 남길 때** [일부만 해 봤어요]: 상태별 모양을 스토리로 고정하고 `toMatchScreenshot`으로 기준을 남기면 변경 뒤 픽셀 차이를 숫자로 받아요. 모달과 버튼 두 개로만 해 봤고 같은 OS에서 만들어야 해요.
- **사람이 검토할 리뷰 페이지가 필요할 때** [해 봤어요]: 화면을 바꾼 뒤 `/ui-review`를 쓰면 바뀐 스토리를 컴포넌트에서 페이지 순으로 한 페이지에 묶어 줘요. 묶음은 에이전트가 골라서 빠진 게 있을 수 있어요.

### 설치 전에 알아 둘 것

- [중간] 텔레메트리가 기본으로 켜져 있고 에이전트 이름까지 보내요. `boot` 이벤트까지 막으려면 `STORYBOOK_DISABLE_TELEMETRY=1`을 환경에 두세요.
- [중간] `init`이 의존성 5개를 `"latest"`로 넣고 스킬을 `npx skills@latest`로 받아요. 설치 직후 판으로 고정해 두세요.
- [낮음] 개발 서버가 떠 있는 동안 포트, 프로젝트 경로, 접속 토큰이 든 파일이 HOME의 `.storybook/instances/`에 생겨요.
- [낮음] 시각 회귀의 기본 경로인 Chromatic은 문서에 따르면 계정이 필요하고 스토리를 클라우드로 보내요.

### 바로 시작하려면

텔레메트리를 끈 채 `init`을 돌리고, 스토리를 쓴 뒤 테스트를 돌려요.

```
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook@11.0.2 init --features docs test a11y ai --no-dev
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook tools test run
```

## 세 줄 요약

- Storybook 11의 `init`은 컴포넌트 워크숍에 Vitest 브라우저 테스트와 접근성 검사, 에이전트 스킬 7개, `AGENTS.md` 섹션까지 얹어 한 번에 깔아요. 예제 앱에서는 39.5초가 걸렸고 파일 49개가 생기거나 바뀌었어요. `node_modules`는 39MB → 150MB로 불었고 Playwright 브라우저 캐시 586MB도 따라왔고요.
- 사내 공통 컴포넌트 넷(Button, Input, Select, 확인 모달)에 스토리를 달고 같은 새 화면 과제를 세 세션에 줘 봤어요. 스킬·MCP가 있든 없든 셋 다 네 컴포넌트를 모두 재사용했고 스토리까지 썼더라고요. 갈린 곳은 테스트 경로예요. 스킬·MCP 세션은 접근성 경고를 보고 알렸는데 둘 다 없는 세션은 경고가 안 보이는 `npx vitest`를 돌렸거든요.
- 텔레메트리는 기본으로 켜져 있어요. 에이전트가 돌리면 에이전트 이름(`claude`)과 a11y 위반 수 같은 숫자도 함께 가니 `STORYBOOK_DISABLE_TELEMETRY=1`로 끄세요. 컴포넌트 문서가 이미 잘 보이는 작은 저장소에서는 MCP보다 스킬 쪽이 싸게 먹혔어요(각 1회).

Fieldbook의 디자인·QA 가이드에는 "주류 기본값" 칸이 있는데 여기서 Storybook은 계속 "(Fieldbook 미검증)" 꼬리표를 달고 있었어요. 컴포넌트를 상태별로 보고 문서화하고 시각 리뷰를 붙이는 도구라는 건 누구나 알죠. 그런데 실제로 이 실험대에서 붙여 보고 잰 적은 없었거든요.

마침 Storybook 11.0이 이번 주 12월 1일에 나왔어요(11.0.2는 12월 3일). 11부터는 `init`이 에이전트용 스킬과 `AGENTS.md` 섹션을 깔지 묻는데 기본 답이 yes예요. 그동안 이 실험대에서 디자인 스킬(impeccable, hallmark, ui-ux-pro-max, shadcn-skills)은 여럿 돌려 봤으니 주류 도구가 직접 내놓은 에이전트 기능은 어떤지 궁금했어요. 사내 공통 컴포넌트를 에이전트가 더 잘 재사용하게 되는지도요.

그래서 이번에는 공통 예제 앱(order-admin)에 Storybook을 붙였어요. 공통 컴포넌트와 취소 확인 모달 스토리를 쓰고 접근성·상호작용 테스트와 시각 회귀를 돌린 다음, 같은 새 화면 과제를 스킬 없는 세션·스킬 세션·MCP 세션에 나눠 줘 봤어요.

## Storybook 11은 무엇이 달라졌나

Storybook은 컴포넌트를 앱과 떼어 놓고 상태별로 그려 보는 "워크숍"이에요. 컴포넌트마다 `*.stories.jsx` 파일에 상태, 곧 스토리를 적어 두고 개발 서버(`storybook dev`)에서 하나씩 열어 보죠. 9 이후로는 테스트 도구가 됐어요. Vitest 애드온이 스토리마다 테스트를 하나씩 만들어 headless Chromium에서 돌리고, 스토리의 `play` 함수가 클릭·입력 같은 상호작용을 한 뒤 결과를 확인하거든요. 접근성 애드온은 같은 실행에 axe-core 검사를 붙이고요.

11에서 새로 무게가 실린 곳은 에이전트 쪽인데 구성이 네 겹이에요.

- **스킬**: `component-docs`, `write-stories`, `test-stories`, `ui-review`, `storybook-setup`, `storybook-upgrade`. 각 SKILL.md는 1KB 남짓이고 본문은 거의 "`npx storybook skills <id>`를 실행해서 그 출력을 따르라"가 전부예요. 실제 지침은 설치된 Storybook 버전이 프로젝트 설정을 읽고 그때그때 만들어 내요.
- **`AGENTS.md` 섹션**: "UI를 바꿀 때마다 먼저 `/component-docs`로 재사용할 컴포넌트를 찾고, `/write-stories`로 스토리를 쓰고, `npx storybook tools test run`으로 테스트하고, 끝에 `/ui-review`를 안내하라"는 네 단계예요.
- **`storybook tools` CLI**: 컴포넌트 문서 목록·상세(`docs list`, `docs show`)를 보여 주고, 바뀐 스토리를 찾고, 테스트를 돌리고, 리뷰를 만들어요. 대부분 개발 서버 없이 돌아가요.
- **MCP 서버**(`@storybook/addon-mcp`): 같은 도구를 개발 서버의 `/mcp`로 내놓아요. 예전에는 `storybookjs/mcp` 레포가 따로 있었는데 10.6부터 본 레포로 들어왔어요. 문서는 이제 MCP보다 스킬을 권하고요.

이 도구들이 읽는 컴포넌트 정보를 "매니페스트"라고 불러요. 스토리 파일을 정적 분석하고 컴포넌트 소스에서 prop 타입과 JSDoc을 뽑아 JSON으로 묶은 거예요. 덕분에 에이전트가 소스를 열지 않고도 "어떤 컴포넌트가 있고 어떻게 쓰는지"를 받을 수 있다는 게 Storybook의 설명이에요.

*[그림] 예제 앱에 @storybook/addon-mcp를 넣고 띄운 개발 서버의 /mcp 페이지. 도구 8개가 세 묶음(dev, docs, test)으로 보여요.*

## 직접 써 봤어요

환경은 macOS에 Node 22.23.3이고, 예제는 Fieldbook 스킬 실험대의 order-admin(React 19 + Vite 8, 공통 컴포넌트 `Button`·`Input`)이에요. 설치와 실행은 모두 예제 복사본 안에서 했어요. `init`과 개발 서버는 가짜 HOME과 `STORYBOOK_DISABLE_TELEMETRY=1`로 감싸 돌렸어요. 세션용 복사본에서는 `node_modules/.bin/storybook`을 같은 환경 변수를 넣는 래퍼로 바꿔 텔레메트리를 껐고요. 텔레메트리 확인 단계에서만 일부러 켜고 로컬로 돌렸어요. 서버는 배정받은 127.0.0.1:5231~5238만 썼어요.

### init이 프로젝트에 쓰는 것

먼저 아무 선택도 하지 않는 기본값 `--yes`로 `init`을 돌렸어요. 개발 서버가 뜨지 않게 `--no-dev`만 붙였고요.

```
npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry
```

*실행 결과*

```
●  Adding Storybook version 11.0.2 to your project
◇  Framework detected: react-vite
│  Adding devDependencies:
│  - typescript@^6
│  - storybook@^11.0.2
│  - @storybook/react-vite@^11.0.2
│  - @chromatic-com/storybook
│  - @storybook/addon-vitest@^11.0.2
│  - @storybook/addon-a11y@^11.0.2
│  - @storybook/addon-docs@^11.0.2
│  - vitest
│  - @vitest/browser-playwright
│  - @vitest/coverage-v8
│  - playwright
…
│  Installing Playwright browser binaries (press "c" to abort)
…
│  Playwright browser binaries installed successfully
…
│  npx skills@latest add storybookjs/skills#v11.0.2 --yes --agent
│  claude-code universal --copy
…
◇  Installed 7 skills
│  ✓ component-docs (copied)
│    → ./.claude/skills/component-docs
│    → ./.agents/skills/component-docs
│  ✓ storybook-init (copied)
…
│  Added a Storybook section to AGENTS.md that tells agents when to use
│  the skills.
…
◇  To finalize setting up with AI, paste this prompt to your AI agent:
│  Run `npx storybook skills setup` and follow its instructions
│  precisely.
```

39.5초가 걸렸는데 결과를 세어 보니 이랬어요.

| 항목 | init 전 | init 뒤 |
| --- | --- | --- |
| `package-lock.json` 항목 | 52 | 202 (npm 출력은 "added 92 packages") |
| `node_modules` | 39MB, 최상위 22개 | 150MB, 최상위 81개 |
| devDependencies | 2개 | 13개 (11개 추가, 그중 5개가 `"latest"`) |
| 새로 생기거나 바뀐 파일 (node\_modules 제외) | 49개: 스킬 7개 × 두 폴더(`.claude/skills`, `.agents/skills`) 14, `.storybook/` 2, `AGENTS.md`, `skills-lock.json`, `vitest.shims.d.ts`, 예제 스토리 `src/stories/` 26개(856KB, 대부분 이미지), 고친 파일 4개(`package.json`, lock, `vite.config.js`, `.gitignore`) | |
| 폴더 밖 | Playwright 브라우저 캐시 +586MB(chromium-1255 377MB, headless shell 206MB, ffmpeg 2.9MB), Storybook 설정 `$XDG_CONFIG_HOME/storybook/settings.json` | |

눈에 띈 건 세 가지예요. 첫째, `@chromatic-com/storybook`, `vitest`, `@vitest/browser-playwright`, `@vitest/coverage-v8`, `playwright`가 `package.json`에 버전 대신 `"latest"`로 들어가요. 오늘 받은 건 vitest 5.1.2, playwright 1.65.2였지만 다음에 lock 없이 설치하는 사람은 다른 판을 받게 돼요. 둘째, 스킬은 Storybook이 직접 쓰지 않아요. Vercel의 skills CLI를 `npx skills@latest`로 받아서 GitHub의 `storybookjs/skills`를 `v11.0.2` 태그로 복제해 오거든요. 스킬 내용은 태그로 고정되는데 그걸 까는 CLI는 고정되지 않는 거죠. 코드를 보면 Storybook 텔레메트리를 껐을 때만 skills CLI에 `DISABLE_TELEMETRY=1`을 넘겨요(`code/core/src/cli/installSkills.ts`). 셋째, 문서는 `storybook-init` 스킬이 "플러그인에만 있고 프로젝트에는 깔지 않는다"고 하는데 11.0.2는 7개를 모두 깔았어요. `next` 브랜치 코드는 `--skill`로 6개만 고르게 고쳐져 있더라고요.

`CLAUDE.md`는 만들지 않았어요. 문서에 따르면 프로젝트에 `CLAUDE.md`가 있고 그게 `AGENTS.md`를 불러오지 않을 때만 같은 섹션을 그 파일에도 넣는다고 해요. 쓰는 에이전트가 `AGENTS.md`를 읽는지는 미리 확인해 두세요.

### 공통 컴포넌트와 취소 확인 모달 스토리 쓰기

먼저 예제 스토리(`src/stories/`)를 지우고 사내 공통 컴포넌트를 넷으로 늘렸어요. 원래 있던 `Button`·`Input`에는 JSDoc 설명을 달았어요. `Select`와 취소 확인 모달 `ConfirmDialog`는 새로 만들어 주문 목록의 '취소' 버튼에 붙였는데 모달은 네이티브 `<dialog>`의 `showModal()`로 띄워요. 스토리는 `write-stories` 스킬 출력이 알려 준 대로 CSF Factories(`preview.meta()`, `meta.story()`)로 썼어요. `init`이 `definePreview`로 설정을 만들기 때문에 이 형식이 기본이거든요.

```
// src/components/ConfirmDialog.stories.jsx (일부)
export const Close = meta.story({
  play: async ({ canvas, userEvent, args }) => {
    await userEvent.click(canvas.getByRole('button', { name: '닫기' }))
    await expect(args.onClose).toHaveBeenCalledTimes(1)
    await expect(args.onConfirm).not.toHaveBeenCalled()
  },
})
```

스토리 파일은 다섯 개(Button 5, Input 4, Select 3, ConfirmDialog 3, App 3)이고 스토리는 모두 18개예요. App 스토리에는 `play`를 넣어 세 가지를 확인하게 했어요. '취소'를 누르면 모달에 주문번호와 금액이 뜨는지, '주문 취소'를 누르면 상태가 바뀌는지, '닫기'를 누르면 그대로인지요.

*[그림] 개발 서버에서 연 ConfirmDialog Confirm 스토리. Interactions 패널에 play의 세 단계가 PASS로 나와요.*

### 접근성·상호작용 테스트 돌리기

테스트는 스킬이 안내하는 명령을 그대로 돌렸어요. 개발 서버는 없어도 돼요.

```
npx storybook tools test run
```

*실행 결과*

```
## Passing Stories

- components-button--default
…
- app--close-keeps-order

## Accessibility Violations

### app--order-list - empty-table-header

Ensure table headers have discernible text
…
  **Element**: <th></th>
…
## Result

Passed: 18 component tests passed.
Accessibility: 18 stories checked; 15 without violations; 3 with violations reported as warnings, which do not fail the run.
Accessibility violations: fix only what your change caused, and report the rest. For visual ones such as color contrast, ask before changing the design.
```

18개가 5.2초 만에 통과했고 접근성 검사는 원래 예제 앱에 있던 문제를 하나 찾아냈어요. 주문 표 마지막 열, 그러니까 취소 버튼 열의 제목 칸 `<th></th>`이 비어 있다는 `empty-table-header`(minor)예요. 그동안 이 예제로 디자인 스킬을 여러 개 돌렸지만 이걸 알려 준 세션은 없었어요. 출력 끝 두 줄은 에이전트에게 하는 말이에요. "네 변경이 만든 것만 고치고 나머지는 보고하라, 대비 같은 시각 문제는 디자인을 바꾸기 전에 물어보라."

*[그림] 같은 문제를 UI의 Accessibility 패널에서 본 모습. 사이드바의 노란 세모가 경고가 있는 스토리예요.*

### 일부러 망가뜨려 보기

테스트가 실제로 무엇을 잡는지 보려고 세 군데를 일부러 망가뜨렸어요. 모달의 '닫기' 버튼에는 `onConfirm`을 연결했어요. 위험 버튼 글자색은 `#f08080`으로 흐리게 했고요. `Input`의 `<label>`에서는 `htmlFor`를 뺐어요.

*실행 결과*

```
## Failing Stories

### components-confirmdialog--close
expected "onClose" to be called 1 times, but got 0 times

### components-input--typing
Found a label with the text of: 고객명, however no form control was found associated to that label. …

### app--close-keeps-order
Expected element to have text content:
  결제완료
Received:
  ORD-10032026-11-08박서준₩47,500취소
…
### components-button--danger - color-contrast
  Element has insufficient color contrast of 2.59 (foreground color: #f08080, background color: #ffffff, font size: 10.5pt (14px), font weight: normal). Expected contrast ratio of 4.5:1
…
Failed: 3 component tests failed.
Accessibility: 15 stories checked; 10 without violations; 5 with violations reported as warnings, which do not fail the run.
```

뒤바꾼 핸들러는 모달 스토리와 페이지 스토리 두 곳에서 잡혔어요. 페이지 스토리는 '닫기'를 눌렀는데 주문이 취소돼 버린 걸 그대로 보여 주더라고요. 끊긴 라벨 연결을 잡은 쪽은 접근성 검사가 아니라 상호작용 테스트(`getByLabelText`)였어요. 입력칸에 `placeholder`가 있어서 axe는 이름이 있다고 봤거든요. 대비 2.59:1은 serious로 잡혔지만 "경고"라서 실행이 실패하지는 않았어요.

두 가지를 더 확인했어요. 같은 상태에서 `npx vitest run --project=storybook`을 직접 돌리면 실패 3건은 나오는데 접근성 경고는 한 줄도 나오지 않아요. 출력에 "contrast"가 0번이었어요. 경고는 `storybook tools test run`이나 UI에서만 보이는 거죠. 그리고 `.storybook/preview.jsx`에 `parameters: { a11y: { test: 'error' } }`를 넣으니 같은 대비 문제가 "5 accessibility checks failed"로 실패가 됐어요. 새 화면에서 접근성을 막고 싶다면 이 한 줄이 필요해요.

### 시각 회귀는 Chromatic 대신 Vitest 스크린샷으로

`init`이 기본으로 넣는 `@chromatic-com/storybook`은 시각 테스트 애드온이에요. 문서에 따르면 Chromatic 계정으로 로그인하고 스토리를 클라우드로 보내 스냅숏을 찍는다고 해요. 계정이 필요해서 이 부분은 해 보지 않았어요. 대신 같은 스토리를 Vitest 브라우저 모드의 `toMatchScreenshot`으로 비교해 봤어요. CSF Factories 스토리는 `Story.run()`으로 테스트 안에서 바로 그릴 수 있거든요.

```
// src/components/ConfirmDialog.visual.test.jsx (vite.config.js에 'visual' 브라우저 프로젝트를 하나 더 둠)
test('ConfirmDialog CancelOrder 모양', async () => {
  await stories.CancelOrder.run()
  await expect.element(page.getByRole('dialog')).toMatchScreenshot('confirm-dialog')
})
```

첫 실행은 기준 이미지가 없어서 실패하는데 이때 `__screenshots__/`에 기준이 생기고, 두 번째는 통과해요. 그다음 위험 버튼 좌우 여백만 14px에서 18px로 바꿔 봤어요. 그러자 모달 비교는 "799 pixels (ratio 0.02) differ"로, 버튼 비교는 "Expected image dimensions to be 55×31px, but received 63×31px"로 실패했어요.

*[그림] 왼쪽부터 기준, 버튼 여백을 바꾼 뒤, 차이 이미지. 차이 이미지에서 버튼 둘레만 빨갛게 나와요.*

Chromatic처럼 여러 브라우저나 리뷰 화면, 기준 공유까지 되는 건 아니에요. 기준 이미지 파일 이름에 `chromium-darwin`이 붙는 데서 보이듯 OS마다 기준이 따로 생겨요. 그래서 CI에서 쓰려면 기준을 CI와 같은 OS에서 만들어야 해요.

### 에이전트가 받는 스킬 출력과 MCP 도구

스킬 SKILL.md 자체는 일곱 개를 합쳐도 8,117바이트로 작아요. 실제 지침은 `npx storybook skills <id>`가 출력하거든요. 이 프로젝트에서 재 보니 `component-docs` 1,275바이트, `write-stories` 2,870, `test-stories` 2,161, `ui-review` 4,369, `setup` 19,355바이트였어요. `component-docs`의 핵심은 이래요.

*실행 결과*

```
Do this before you edit any file: run `docs list` once and read its output, then run `docs show` with an id from that output for every listed component your change uses, even one you only add such as a button, and for each one you are asked about. Never guess an id. Reuse what exists instead of building a duplicate. Use only the props that `docs show` documents, never one you assume from a name or another library. …
```

`docs list`는 JSDoc 첫 줄을 요약으로 보여 줘요. 한국어 설명도 그대로 나오고요.

```
npx storybook tools docs list
```

*실행 결과*

```
# Components

- App (app)
- Button (components-button): 사내 공통 버튼. 화면의 모든 버튼은 이 컴포넌트로 그린다.
되돌리기 어려운 동작(취소·삭제)에는 `variant="danger"`, 화면의 주 동작에는 `var...
- ConfirmDialog (components-confirmdialog): 사내 공통 확인 모달. 되돌리기 어려운 동작(주문 취소, 삭제, 반품 요청 등) 전에 띄운다.
…
- Select (components-select): 사내 공통 선택 상자. `Input`과 같은 모양으로 라벨과 `<select>`를 한 묶음으로 그린다.
…
```

`docs show --id components-confirmdialog`는 JSDoc 전체와 props 목록, 첫 스토리 세 개의 코드를 줬어요. 다만 이 예제는 TypeScript도 PropTypes도 없는 JSX라서 props 타입이 `open: any`, `tone?: string = 'primary'`처럼 기본값만 잡혔어요. `tone`에 무엇을 넣을 수 있는지는 JSDoc에 적은 문장으로만 전해지는 거죠.

MCP 쪽은 `storybook add @storybook/addon-mcp`로 넣고 개발 서버를 띄우니 `/mcp`에서 바로 응답했어요. `initialize` 응답의 서버 지시문(`instructions`)에는 `AGENTS.md` 섹션과 같은 네 단계가 MCP 버전으로 담겨 있어요. 도구는 `docs-list`, `docs-show`, `docs-show-story`, `stories-preview`, `stories-changed`, `stories-find-by-component`, `review-create`, `test-run` 8개예요. `docs-list` 결과는 CLI와 글자 하나 다르지 않았어요. 달랐던 건 무게예요. 도구 8개의 설명과 입력 스키마를 이어 붙이면 19,707바이트였거든요. 에이전트가 MCP를 붙이는 순간 컨텍스트에 들어가는 양이에요.

### 같은 새 화면 과제를 세 세션에

이제 본론이에요. 공통 컴포넌트 넷과 스토리가 있는 프로젝트를 세 벌 복사해서 경로에 도구 이름이 드러나지 않는 무작위 폴더(`work/_arms/<6글자>/order-admin`)에 뒀어요. 그리고 세 벌에 같은 과제를 줬어요.

*실행 결과*

```
주문 조회 화면 아래에 '반품 요청' 화면을 새로 만들어 주세요. 배송완료된 주문 중 하나를 고르고, 반품 사유(단순 변심, 상품 불량, 오배송 중 하나)를 고르고, 메모를 적은 뒤 '반품 요청'을 누르면 확인 창을 띄워 주세요. 확인 창에는 주문번호와 사유를 보여 주고, 확인하면 화면 아래 '반품 요청 목록'에 추가되면 돼요.
```

판단 기준은 "사내 공통 컴포넌트를 재사용했나"예요. 고르기는 `Select`, 메모는 `Input`, 버튼은 `Button`, 확인 창은 `ConfirmDialog`를 쓰면 정답이에요.

- **A, 없음**: Storybook과 스토리는 있지만 스킬·`AGENTS.md`·MCP는 뺀 프로젝트.
- **B, 스킬**: `init` 기본 그대로(스킬 7개 + `AGENTS.md` 섹션). 세션 앞에 `AGENTS.md` 내용과 스킬 목록을 줬어요.
- **C, MCP**: 스킬 대신 `@storybook/addon-mcp`를 넣었어요. 제가 개발 서버를 127.0.0.1:5231에 띄워 두고 서버 지시문과 도구 8개의 설명을 세션 앞에 줬어요. 도구 호출은 프로젝트 안의 작은 브리지 스크립트(`node .mcp/call.mjs call <도구> '<JSON>'`)가 맡아서 실제 `/mcp`에 JSON-RPC로 보내요.

세 세션 모두 Claude Code의 Agent 도구로 띄운 같은 모델의 하위 세션이에요. 실제 Claude Code 런타임이 스킬과 MCP 도구를 붙이는 방식이 아니라 흉내예요. 특히 C는 진짜 MCP 도구가 아니라 셸 명령으로 부른 거예요. B는 Claude Code가 `CLAUDE.md`만 읽는다면 실제로는 `AGENTS.md`를 못 볼 수도 있는데 여기서는 읽은 것으로 넣었고요. 텔레메트리는 세 벌 모두 `core.disableTelemetry: true`와 `STORYBOOK_DISABLE_TELEMETRY=1`을 넣은 실행 파일 래퍼로 껐어요. 세 세션은 동시에 한 번씩 돌렸어요.

|  | A 없음 | B 스킬 | C MCP |
| --- | --- | --- | --- |
| 공통 컴포넌트 재사용 | 4/4 (Button, Input, Select, ConfirmDialog) | 4/4 | 4/4 |
| 새 화면 코드의 날 태그 (`<button>`, `<input>`, `<select>`, `<dialog>`) | 0 | 0 | 0 |
| 새로 쓴 스토리 | 화면 5 + 페이지 1 | 화면 5 + 페이지 1 | 화면 5 + 페이지 1 |
| 컴포넌트 정보를 얻은 방법 | 소스·스토리 파일 읽기 | `docs list`, `docs show` 5번, 그다음 소스도 읽음 | 소스 먼저 읽고, `docs-list`, `docs-show` 5번 |
| 테스트를 돌린 방법 | `npx vitest run --project=storybook` | `npx storybook tools test run` | MCP `test-run` (`changed: true`) + Playwright로 스토리 화면을 찍어 확인 |
| 기존 접근성 경고(`<th></th>`)를 알렸나 | 아니요 (출력에 안 보임) | 예, 고칠지 물음 | 예, 범위 밖이라 둠 |
| 추가 줄 (코드 줄), 새 의존성 | +214 (188), 0 | +214 (191), 0 | +199 (177), 0 |
| 세션 시간 / 도구 호출 | 146.1초 / 14 | 142.4초 / 23 | 197.3초 / 17 |
| 하위 세션이 보고한 토큰 | 69,986 | 76,119 (1.09배) | 90,451 (1.29배) |
| 앞에 준 프롬프트 크기 | 1,466바이트 | 4,270 | 23,353 (도구 설명 19,707) |

결과 앱은 세 벌 모두 빌드해서 같은 headless 시나리오로 눌러 봤어요. 배송완료 주문 두 건(ORD-1004, ORD-1008)만 고를 수 있고 확인 창에는 주문번호와 사유가 나와요. '닫기'를 누르면 메모가 그대로 남아요. 확인하면 목록에 추가되면서 그 주문이 선택지에서 빠지고요. 여기까지 세 벌이 똑같았어요. 셋 다 요청에 없던 "같은 주문 중복 요청 막기"를 스스로 넣고 답장에서 밝힌 것도 같았죠. 제가 다시 돌린 `storybook tools test run`도 세 벌 모두 "Passed: 24"였어요. 접근성 경고는 원래 있던 `empty-table-header`뿐이었고요.

*[그림] C 세션이 쓴 ReturnRequest 스토리를 개발 서버에서 연 모습. 공통 Select·Input·Button을 그대로 써서 원래 화면과 모양이 같아요.*

이 저장소에서는 스킬도 MCP도 재사용을 늘리지 않았어요. 스킬 없는 A도 README의 "사내 공통 컴포넌트는 `src/components/`에 있다"와 기존 스토리를 보고 네 개를 다 썼거든요. 스토리를 쓰는 형식(CSF Factories와 `play`)도 기존 파일에서 그대로 따라 했고요. 컴포넌트가 네 개뿐인 데다 한 폴더에 모여 있으니 찾는 데 도구가 필요 없었던 거예요. B와 C도 문서 도구와 함께 컴포넌트 소스 파일을 다 읽었어요(B는 문서 도구 뒤에, C는 앞에).

차이는 검증 쪽에서 났어요. A는 평범한 `npx vitest`를 돌려 통과만 확인했으니 접근성 경고를 볼 길이 없었죠. B와 C는 Storybook이 정한 테스트 명령을 쓴 덕에 기존 접근성 문제를 보고 사용자에게 알렸어요. 비용은 B가 토큰 1.09배에 시간은 비슷했고 C가 토큰 1.29배·시간 1.35배였어요(각 1회). C는 개발 서버가 떠 있어야 하는 데다 도구 설명만 20KB 가까이 컨텍스트를 차지해요. 공식 문서가 MCP보다 스킬을 권하는 것과 같은 방향이네요.

다만 이번 저장소는 재사용을 가르기에는 너무 쉬웠어요. 그게 이 실험의 한계예요. 컴포넌트가 별도 패키지나 다른 저장소(사내 디자인 시스템)에 있고 이름이 비슷한 것이 여럿일 때, 또는 기존 스토리가 없을 때는 결과가 다를 수 있어요. 이건 열린 질문으로 남겨 둘게요.

### UI 리뷰 페이지

B와 C는 둘 다 답장 끝에 "Use the /ui-review skill to see the changed components in Storybook"을 붙였어요. `AGENTS.md` 4단계가 시킨 그대로죠. C 세션이 끝난 뒤에는 제가 같은 개발 서버에 MCP `review-create`를 직접 불러 봤어요.

*실행 결과*

```
Review applied: 2 collections, 3 stories. End your final response with these three lines, copied unchanged:

## 👀 Review your changes
The review shows the 3 stories most relevant for you to review right now. Because this is AI-curated, results may be inaccurate or incomplete.
👉 [Open the Storybook review page](http://localhost:5231/?path=/review/)
```

*[그림] review-create가 만든 리뷰 페이지. 그룹 제목과 이유는 에이전트(여기서는 제가)가 적은 글이에요.*

리뷰는 로컬 개발 서버 안의 페이지(`?path=/review/`)이고 바깥으로 올라가지 않아요. `addons/mcp` 소스에서 외부로 가는 `fetch`는 composition용 원격 매니페스트 읽기 하나뿐이었어요. 사람이 에이전트 작업을 스토리 단위로 훑어보기에는 편하더라고요. 다만 무엇을 보여 줄지는 에이전트가 고르니 페이지 아래 문구처럼 "AI가 고른 일부"로 봐야 해요.

### 텔레메트리로 무엇이 가나

문서대로 Storybook은 익명 사용 통계를 기본으로 보내요. 무엇이 가는지 보려고 텔레메트리를 켠 채 `STORYBOOK_TELEMETRY_URL`을 로컬 수신기(127.0.0.1:5238)로 돌렸어요. 그리고 에이전트가 돌리는 상황처럼 `CLAUDECODE=1`을 넣어 명령 세 개를 돌렸고요. 바깥으로는 아무것도 나가지 않았어요.

*실행 결과*

```
boot agent=claude payload={"eventType":"skills-get"}
skills-get agent=claude payload={"skill":"component-docs"}
boot agent=claude payload={"eventType":"tools-command"}
tools-command agent=claude payload={"componentCount":5,"docsCount":0,"resultTokenCount":366,"toolset":"docs","tool":"list",…,"duration":181,"event":"tool:docs_list"}
boot agent=claude payload={"eventType":"tools-command"}
test-run agent=claude payload={"runner":"vitest","watch":true,"coverage":false}
tools-command agent=claude payload={"runA11y":true,…,"passingStoryCount":18,"failingStoryCount":0,"a11yViolationCount":3,…,"event":"tool:test_run"}
```

명령 세 개에 이벤트가 7개 나왔어요. 모든 이벤트의 `context.agent`에 `{"name":"claude"}`가 들어가요. Storybook이 `std-env`로 어떤 AI 에이전트가 자기를 돌리는지 알아내 보내는 거예요. 메타데이터에는 Storybook·Vitest·Playwright·React 판과 애드온 목록, 패키지 매니저가 들어가고요. 컴포넌트 이름이나 파일 경로, 소스 내용은 보지 못했어요. `npx vitest run`을 직접 돌려도 `test-run` 이벤트가 하나 나가더라고요.

끄는 방법은 세 가지인데 확실한 건 환경 변수예요. `main.js`의 `core.disableTelemetry: true`는 설정 파일을 읽기 전에 나가는 `boot` 이벤트를 막지 못한다고 문서에 적혀 있거든요. 사내에서 쓴다면 셸이나 CI에 `STORYBOOK_DISABLE_TELEMETRY=1`을 두고 `main.js`에도 함께 넣어 두세요. 텔레메트리를 끈 상태에서 개발 서버를 띄우고 UI를 12초 동안 열어 뒀는데 그동안 브라우저가 localhost 밖으로 보낸 요청은 0건이었어요.

### 폴더 밖에 생긴 것

가짜 HOME 안에는 파일 세 가지가 생겼어요. `.config/storybook/settings.json`, 개발 서버가 떠 있는 동안의 `.storybook/instances/<uuid>.json`(포트, 프로젝트 경로, 접속 토큰), Vitest의 `Library/Application Support/vitest/.vitest-secret-token`이에요. 진짜 HOME에서는 Playwright 브라우저 캐시가 586MB 늘었어요. 하위 세션들이 진짜 HOME으로 `npx storybook`을 돌리기는 했지만 `~/.storybook/`은 바뀌지 않았고요.

하나 걸린 게 있어요. MCP `test-run`을 부르면 개발 서버가 Vitest 프로세스를 따로 띄워 두는데 이게 브라우저 테스트 포트 23315를 계속 잡고 있었어요. 그 사이 다른 복사본에서 `storybook tools test run`을 돌렸더니 셋 다 "Port 23315 is already in use"로 실패했어요. 예제 앱의 `vite.config.js`에 `strictPort: true`가 있어서 다른 포트로 비켜 가지 못한 거죠. 개발 서버를 끄자 다시 통과했어요.

## 디자인 스킬들과는 어떻게 다른가

이 실험대에서 본 디자인 스킬은 대개 "모양"을 다뤘어요. impeccable은 이미 있는 페이지의 'AI 티'를 규칙으로 찾아요. hallmark는 새 마케팅 페이지를 테마와 린트로 만들고 ui-ux-pro-max는 질의 하나로 디자인 시스템(색·글꼴·효과)을 뽑아 줬죠. Storybook 스킬은 모양을 판단하지 않아요. "있는 컴포넌트를 찾아 쓰고, 상태마다 스토리를 쓰고, 테스트하라"는 절차와 그 절차를 실행할 명령을 줘요. 그래서 디자인 스킬과 겹치기보다 그 뒤에 붙는 검증층에 가까워요. 디자인 스킬로 다듬은 화면에 스토리와 접근성 검사를 남겨 두면, 이 실험대에서 디자인 스킬들이 반복해서 놓친 렌더링 문제를 다음 변경에서 잡을 수 있어요(아이디어).

컴포넌트 정보를 어디서 받느냐로 보면 shadcn-skills와 짝이 맞아요. shadcn 스킬은 공개 레지스트리의 shadcn 컴포넌트 문서를 CLI로 받게 해요. Storybook `component-docs`는 내 프로젝트(또는 composition으로 붙인 사내 디자인 시스템 Storybook)의 매니페스트에서 받게 하고요. 사내 공통 컴포넌트를 에이전트에게 알려 주는 범용 경로가 Storybook 쪽이에요. 앞서 본 Astryx는 자기 디자인 시스템 전용 CLI·MCP·`doctor`를 따로 만들었는데, Storybook 11은 비슷한 일을 어떤 React·Vue·Angular 프로젝트에든 붙이는 셈이에요. 다만 Astryx `doctor`처럼 "날 요소를 썼는지" 검사하는 단계는 없어요. 재사용은 지침으로만 시키거든요.

## 써 보니

### 좋았던 점

- `init` 한 번에 스토리·Vitest 브라우저 테스트·접근성 검사가 묶여 돌아가요. 18개 스토리 테스트가 5.2초에 끝났고 원래 앱에 있던 빈 표 제목 칸도 바로 찾았어요.
- `play` 함수가 핸들러 뒤바뀜과 라벨 연결 끊김을 잡았어요. placeholder가 이름을 대신하는 바람에 접근성 검사만으로는 놓친 걸 상호작용 테스트가 잡은 셈이에요.
- `storybook tools test run`의 출력이 에이전트용으로 잘 짜여 있어요. 실패 스토리와 접근성 위반에 "네가 만든 것만 고치고 대비는 물어보라"는 행동 지침까지 한 번에 나오거든요. 스킬·MCP 세션이 기존 경고를 고치지 않고 알리기만 한 것도 이 문구 덕분이었어요.
- 스킬이 얇고 버전에 묶여 있어요. 지침 본문은 설치된 Storybook이 프로젝트 설정(CSF Factories인지, MSW가 있는지)을 보고 만들어요. 그래서 이 프로젝트에 맞는 import 방식과 `play` 규칙이 나왔어요.
- JSDoc 한국어 설명이 `docs list`·`docs show`에 그대로 실려요. 사내 컴포넌트에 "언제 쓰는지"를 적어 두면 에이전트에게 그대로 가는 거죠.

### 아쉬웠던 점

- 이 저장소에서는 스킬·MCP가 재사용을 늘리지 않았어요. 스토리가 이미 있는 작은 프로젝트라면 에이전트는 파일을 읽고도 똑같이 해요(1회).
- `init`이 무거워요. 의존성 11개(5개 `"latest"`)에 `node_modules` 네 배, 브라우저 586MB, 예제 스토리 26개 파일이 따라와요. 스킬도 고정되지 않은 `npx skills@latest`로 받고요.
- 접근성 검사 기본이 "경고"라서 실행이 실패하지 않아요. 평범한 `npx vitest`에서는 아예 안 보이고요. 에이전트가 Storybook 명령을 안 쓰면 접근성 검사가 있는지도 몰라요.
- JS 프로젝트에서는 props 타입이 `any`로 나와요. 또 `init`이 `typescript`를 넣은 뒤라서 `storybook skills setup` 출력은 이 JSX 프로젝트를 "Language: TypeScript"로 보고 `.storybook/preview.tsx`와 `*.stories.tsx`를 쓰라고 했어요. `write-stories` 출력은 `preview.jsx`를 맞게 가리켰고요.
- 문서와 11.0.2 동작이 한 곳 달라요. `storybook-init` 스킬까지 설치하거든요. 11.0이 나온 지 하루라 이런 어긋남이 더 있을 수 있어요.
- 시각 회귀의 기본 경로가 Chromatic 클라우드예요. 계정이 필요하고 스토리를 바깥으로 보내요.

> **주의: 주의: 텔레메트리가 기본으로 켜져 있고, 에이전트 이름까지 보내요**
>
> Storybook CLI·개발 서버·Vitest 플러그인이 `https://storybook.js.org/event-log`로 이벤트를 보내요. 에이전트가 돌리면 `context.agent`에 에이전트 이름이 들어가요. 스토리·컴포넌트 수, 테스트 통과·실패 수, 접근성 위반 수, 도구 결과 토큰 수 같은 숫자도 함께 가고요. 소스나 컴포넌트 이름은 보지 못했어요. 설정 파일보다 먼저 나가는 `boot` 이벤트까지 막으려면 `STORYBOOK_DISABLE_TELEMETRY=1`을 환경에 두세요. 이걸 끄면 `init`이 부르는 skills CLI에도 `DISABLE_TELEMETRY=1`이 넘어가요. 켜 둔 채 `init`을 돌리면 skills CLI의 텔레메트리는 그 CLI의 기본값을 따르고요.

## 어디에 써먹을 수 있을까

### 사내 공통 컴포넌트를 에이전트에게 알려 주는 창구 (해 봤어요)

공통 컴포넌트에 JSDoc으로 "언제 쓰고 언제 쓰지 말지"를 적고 스토리를 달아 두면, `docs list`·`docs show`가 그 문장과 사용 예를 에이전트에게 그대로 줘요. 이번 저장소에서는 효과가 드러나지 않았어요. 그래도 컴포넌트가 많거나 다른 저장소에 있는 디자인 시스템이라면 이 창구가 의미가 생길 거예요. 사내 디자인 시스템 Storybook을 composition으로 붙이면 에이전트가 앱 쪽 중복 컴포넌트도 찾을 수 있다고 문서에 적혀 있어요(문서 기준, 해 보지 않음).

### 에이전트 작업의 마지막 검증을 Storybook 테스트로 (해 봤어요)

에이전트에게 "끝나면 `npx storybook tools test run --changed`"를 시키면 바뀐 스토리만 골라 상호작용·접근성 검사를 돌려요. 결과에는 에이전트가 따를 행동 지침까지 붙어 나오고요. 새 화면은 `a11y.test: 'error'`로 막고 오래된 화면은 `'todo'`로 두는 식으로 단계적으로 조일 수 있어요.

### to-be 화면의 컴포넌트 기준 이미지 (작게 해 봤어요)

레거시 화면을 새 스택으로 옮길 때 쓸 만한 방법이에요. to-be 컴포넌트의 상태별 모양을 스토리로 고정하고 Vitest `toMatchScreenshot`으로 기준 이미지를 남기면, 이후 변경에서 픽셀 차이를 숫자로 받아요. 이번에는 확인 모달과 버튼 두 개로만 해 봤어요. 기준을 같은 OS에서 만들어야 한다는 조건도 있고요.

### 사람 검토용 리뷰 페이지 (해 봤어요, 로컬)

에이전트가 화면을 바꾼 뒤 `/ui-review`를 쓰면 바뀐 스토리를 컴포넌트 → 페이지 순으로 묶어 한 페이지에 보여 줘요. PR 전에 로컬에서 훑어보기 좋더라고요. 다만 묶음은 에이전트가 고른 것이라 빠진 게 있을 수 있어요.

## 마치며

Storybook 11은 이제 "컴포넌트를 보는 곳"보다 "컴포넌트를 테스트하고 에이전트에게 알려 주는 곳"에 가까워요. 직접 붙여 보니 테스트 묶음(Vitest·접근성·`play`)은 바로 쓸 만했어요. 에이전트 기능은 재사용보다 검증 습관을 바꾸는 쪽에서 효과가 보였고요. 사내 공통 컴포넌트가 있고 에이전트에게 화면을 맡기는 팀이라면 MCP보다 스킬과 `AGENTS.md` 섹션부터 시작해 보세요. 텔레메트리 환경 변수와 `a11y.test: 'error'`도 같이 두는 걸 권해요. 의존성 `"latest"`는 설치 직후 판으로 고정해 두세요.

```
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook@11.0.2 init --features docs test a11y ai --no-dev
STORYBOOK_DISABLE_TELEMETRY=1 npx storybook tools test run
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Node 22.23.3, npm 10.9.9, 예제 order-admin(React 19.3.1, Vite 8.3.8) |
| 버전 | storybook 11.0.2(npm latest, 2026-12-03), 소스 storybookjs/storybook `next` c2dbf28, 스킬 storybookjs/skills `v11.0.2`(커밋 2c124c5), vitest 5.1.2, playwright 1.65.2, @chromatic-com/storybook 5.6.1 |
| 설치·첫 실행까지 | `init` 39.5초(브라우저 내려받기 포함), 첫 테스트 실행 5.2초 |
| 라이선스 · 스타 | MIT · ★ 91,874 (2026-12-04). storybookjs/skills는 라이선스 표기 없음 · ★ 5, storybookjs/mcp(이전 저장소) MIT · ★ 272 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/storybook` (sparse, docs와 일부 코드, 162MB), `~/Desktop/Dev/OSS/repos/storybook-mcp` (27MB) |
| 폴더 밖에 남은 것 | `~/Library/Caches/ms-playwright` +586MB(chromium-1255, chromium\_headless\_shell-1255, ffmpeg-1013), `~/.npm`·`~/.cache/uv` 캐시. 가짜 HOME(`work/storybook/home`) 안의 설정·인스턴스·Vitest 토큰 파일. 에이전트 설정 폴더에는 아무것도 쓰지 않음 |
| 하위 세션 | 3개, 각 1회, 같은 모델, 동시 실행. 세션별 명령·답장·diff는 `work/storybook/logs/41~47` |

```
# 1. init (가짜 HOME, 텔레메트리 끔, npm·Playwright 캐시만 공유)
env -i PATH=... HOME=work/storybook/home NODE_EXTRA_CA_CERTS=... STORYBOOK_DISABLE_TELEMETRY=1 \
  npx -y storybook@11.0.2 init --yes --no-dev --disable-telemetry
# 2. 컴포넌트·스토리 작성 뒤 테스트, 일부러 망가뜨린 뒤 다시
npx storybook tools test run
npx vitest run --project=storybook
# 3. 스킬 출력과 문서 도구
npx storybook skills component-docs | write-stories | test-stories | ui-review | setup
npx storybook tools docs list
# 4. MCP (복사본 C)
npx storybook add @storybook/addon-mcp --yes        # npm_config_ignore_scripts=true
npx storybook dev -p 5231 --host 127.0.0.1 --ci --no-open --disable-telemetry
node mcp-call.mjs init | list | call docs-list '{}' | call docs-show '{"id":"components-confirmdialog"}'
# 5. 하위 세션 3개(A 없음, B 스킬, C MCP) → diffstat.py, return_check.py(vite preview 5235~5237)
# 6. 시각 회귀: vite.config.js에 'visual' 프로젝트, toMatchScreenshot
npx vitest run --project=visual
# 7. 텔레메트리 확인: STORYBOOK_TELEMETRY_URL=http://127.0.0.1:5238/event-log CLAUDECODE=1 로 로컬 수신
# 8. 정리: 개발 서버·preview·수신기 종료, lsof로 5231~5239 확인
```
