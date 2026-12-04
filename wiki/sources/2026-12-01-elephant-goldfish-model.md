---
name: 2026-12-01-elephant-goldfish-model
description: "원문 글: Elephant-Goldfish, 리뷰어 둘로 명세 검증하기. 맥락을 다 아는 에이전트 Elephant가 설계 문서를 쓰면 대화를 모르는 새 서브에이전트 Goldfish가 그 문서만 읽고 리뷰해요. 그렇게 역할을 나누는 Google의 오픈소스 에이전트 플러그인이에요."
metadata:
  type: "article"
  title: "Elephant-Goldfish, 리뷰어 둘로 명세 검증하기"
  date: "2026-12-01"
  repo: "google/elephant-goldfish-model"
  tags: ["AI", "플랜 리뷰", "서브에이전트", "레거시 현대화", "문서 정리"]
  reading_minutes: 22
  byline: "github.com/google/elephant-goldfish-model 읽는 데 22분 v0.1.1 (d306fb1)"
  human_page: "../../site/2026-12-01-elephant-goldfish-model.html"
---

# Elephant-Goldfish, 리뷰어 둘로 명세 검증하기

맥락을 다 아는 에이전트 Elephant가 설계 문서를 쓰면 대화를 모르는 새 서브에이전트 Goldfish가 그 문서만 읽고 리뷰해요. 그렇게 역할을 나누는 Google의 오픈소스 에이전트 플러그인이에요.

## 요약

맥락을 다 아는 Elephant가 쓴 설계 문서를 대화를 모르는 새 Goldfish 서브에이전트가 문서만 읽고 리뷰하게 하는 Google의 오픈소스 에이전트 플러그인이에요. 화면 이전 명세로 리뷰 루프를 두 라운드 돌려 보니 일부러 심은 빈틈 3개가 1라운드에 다 나왔어요.

**판정: 조건부로 추천해요** as-is 동작을 지켜야 하는 화면 이전 명세처럼 구현 전에 한 번 더 따질 기능에 맞아요. 다만 지적이 많아 무엇을 받을지 고르는 사람이 꼭 있어야 하고, 리뷰어 격리는 플러그인으로 설치해야 제대로 걸려요.

### 어떻게 돌아가나요

1. **Elephant가 명세를 써요**: 맥락을 아는 에이전트가 설계 문서를 쓰고 as-is 코드 같은 참조 자료를 붙여요.
2. **Goldfish를 새로 띄워요**: 대화 기록 없이 문서와 참조 자료만 읽는 리뷰어가 빈틈을 찾아요.
3. **Elephant가 분류해요**: `egm-resolve` 규칙으로 CONTEST, ESCALATE, PROPOSE FIX, DECLINE을 매겨요.
4. **사람이 골라요**: 무엇을 받을지 사람이 정하면 그대로 명세를 고쳐요.
5. **새 Goldfish로 다시**: 깨끗한 라운드가 두 번 이어질 때까지, 최대 5라운드 반복해요.

### 왜 들여다봤나요

에이전트와 오래 이야기하며 명세를 쓰다 보면, 대화에서 들은 내용을 문서에도 적었다고 여기기 쉬워요. 사람도 머릿속 맥락을 깔고 읽으니 빠진 게 잘 안 보이죠. 레거시 화면을 옮길 때가 특히 그래요. "as-is와 같게"라고만 써 두고 정작 as-is가 무엇을 하는지는 문서에 없는 경우가 많거든요.

Fieldbook에서 이미 다룬 Plannotator는 사람이 계획에 주석을 다는 도구였어요. Elephant-Goldfish Model, 줄여서 EGM은 리뷰어를 처음부터 대화를 모르는 새 에이전트로 둬요. 그런 리뷰어가 문서만 읽고도 이해할 수 있어야 좋은 명세라고 보는 거죠. 그래서 두 가지를 확인하고 싶었어요. 맥락 없는 리뷰어가 정말 빈틈을 찾는지, 한 번 돌리는 데 품이 얼마나 드는지요.

**Plannotator**

- 에이전트의 계획, 코드 diff, 파일을 봐요
- 사람이 브라우저에서 줄 단위 주석을 달아요
- 판정 지시를 붙여 에이전트에게 돌려줘요

**EGM**

- 코드가 나오기 전의 설계 문서를 봐요
- 대화를 모르는 Goldfish 여럿이 읽어요
- 정리는 Elephant가, 결정은 사람이 해요

### 코끼리가 쓰고 금붕어가 읽어요

이름은 Dave Rensin의 글에서 따왔어요. 프로젝트와 그동안의 결정을 다 아는 Elephant가 명세를 쓰고, 이전 대화를 모르는 Goldfish가 문서와 참조 자료만 읽고 빠진 가정이나 구현 위험을 찾아요. 트레이드오프를 정하고 승인하는 건 사람 몫이고요.

실행에 쓰이는 파일은 전부 마크다운이에요. 스킬 8개, 리뷰어 페르소나 10개, 문서 기준 5개가 들어 있는데 설치 스크립트나 훅, MCP 서버 선언은 없었어요. 스킬마다 `disable-model-invocation: true`가 붙어 있어서 에이전트가 알아서 부르지 않고, 사람이 `/egm:egm-review`처럼 직접 불러야 해요. 레포는 google 조직 아래 있지만 README에는 공식 지원 제품이 아니라고 적혀 있어요.

*[그림] egm.dev 첫 화면이에요. 초안을 쓰는 코끼리, 리뷰어가 읽는 유일한 것인 계획, 새로 시작하는 금붕어, 사람이 확인하는 결과가 차례로 놓여 있어요. 출처: egm.dev*

### 빈틈 셋을 심은 40행 명세

플러그인은 설치하지 않았어요. 클론한 스킬 파일을 읽고 제가 Elephant를 맡아 `egm-review-loop` 지침대로 따라갔죠. Goldfish는 서브에이전트 도구로 매번 새로 띄웠고, 명세와 as-is 코드는 모두 합성 데이터예요.

대상은 레거시 주문 조회 화면이에요. 검색 폼과 결과 표, 엑셀 다운로드가 들어간 54행짜리 JSP를 짜고, 이걸 React로 옮기는 40행 명세를 빠르게 썼어요. 거기에 빈틈 셋을 일부러 남겼고요. JSP에서는 MANAGER에게만 보이는 엑셀 버튼을 모든 사용자에게 보여 준다고 썼어요. 서버도 검사하는 조회 기간 제한은 date picker에만 뒀고, 세션으로 복원하던 검색 조건은 `useState`로만 관리한다고 적었죠.

*[그림] 리뷰 전 명세 v1이에요. 노란 줄 셋이 심어 둔 빈틈인데, 리뷰어는 표시 없는 원본만 받았어요.*

### 1라운드에 셋 다 나왔어요

스킬이 권하는 대로 `design_critic`과 `structural` 리뷰어 두 명을 한꺼번에 띄웠어요. 둘 다 끝나기까지 2분 11초가 걸렸고 토큰은 5.5만 개와 5.8만 개가 들었어요. 지적은 모두 17건이었고요. 심어 둔 빈틈 셋은 모두 나왔는데, 명세 줄 번호와 JSP 줄을 함께 인용하더라고요.

제가 심지 않은 것도 있었어요. 목표에서는 주문 상세로 이동한다면서 비목표에서 상세 현대화를 뺐으니, 이대로 출시하면 행 클릭이 404가 될 수 있다는 지적이었죠. 쓰면서 저는 못 본 모순이에요.

*[그림] 1라운드 지적 17건과 Elephant가 매긴 분류예요. 대부분 PROPOSE FIX이고 두 건이 DECLINE이에요.*

### 지적은 네 갈래로 나눠요

지적이 들어오면 Elephant가 `egm-resolve` 규칙에 따라 하나씩 분류해요. "의도한 것"은 근거로 치지 않고 심각도도 바꿀 수 없어요. 문서를 쓴 쪽이 자기 글을 방어하지 못하게 막아 둔 셈이죠.

1라운드는 PROPOSE FIX 15건, DECLINE 2건으로 정리됐어요. 급히 쓴 초안이라 반박할 만한 지적이 없었거든요. 원래는 여기서 사람이 무엇을 받을지 고르는데, 이번 실행에는 사람이 없어서 제가 auto accept로 답했어요. 그렇게 고친 v2는 40행에서 70행으로 늘었어요.

1. **CONTEST**: 리뷰어가 틀렸고, 리뷰어도 읽을 수 있는 근거가 있을 때예요.
2. **ESCALATE**: 틀리긴 했는데 근거가 팀 관례나 구두 결정처럼 문서 밖에 있을 때예요.
3. **PROPOSE FIX**: 리뷰어가 맞을 때예요. 명세를 고칠 안을 내요.
4. **DECLINE**: Nit을 고치지 않고 기록만 해 둘 때예요.

### 새 리뷰어는 고친 문장을 다시 팠어요

라운드마다 Goldfish를 새로 띄우는 게 규칙이에요. 같은 설정으로 두 명을 다시 띄웠더니 4분 15초가 걸렸고, Blocker 없이 Major 11건과 Nit 7건이 나왔어요.

이번 지적은 제가 고치면서 쓴 문장을 겨눴어요. 1라운드 수정 때 넣은 sessionStorage 문장은 사실부터 틀렸고, 같은 조건으로 조회를 다시 눌러도 아무 반응이 없는 버그도 제가 정한 규칙에서 나온 거였죠. 서버에 상한이 없으면 `size=100000` 요청 한 번으로 엑셀 권한 제한을 우회할 수 있다는 지적도 있었어요.

종료 조건은 정리되지 않은 Blocker나 Major가 없는 깨끗한 라운드 두 번 연속이고 상한은 5라운드예요. 이번에는 미리 정한 대로 2라운드에서 멈췄는데, 두 라운드 모두 깨끗하지 않았어요. 수정 14건이 들어간 v3는 아직 어떤 Goldfish도 읽지 않은 상태예요.

*[그림] 2라운드 지적 18건과 분류예요. PROPOSE FIX 14건, DECLINE 4건이에요.*

### 든 품, 그리고 격리의 한계

두 라운드에 지적 35건이 나왔고 명세는 섹션 6개에서 11개로 늘었어요. 늘어난 건 검토한 대안이나 위험과 완화처럼 대부분 필요한 내용이에요. 그래도 1쪽짜리 명세라고 하기는 어려워졌죠. 사람이 보고서를 읽고 항목마다 판단한다면 정리 단계는 이보다 훨씬 길어질 거고요.

격리도 확인해 봤어요. 부모 대화에만 적어 둔 표지 단어를 물었더니 리뷰어 네 명 모두 UNKNOWN이라고 답했으니 대화는 넘어가지 않은 거예요. 그런데 네 명 다 이 분석 환경의 프로젝트 지침 파일은 받았다고 했어요. Claude Code 어댑터는 `omitClaudeMd: true`로 이 파일을 빼는데, 플러그인 없이 일반 서브에이전트로 돌리면 그 보호가 없거든요.

문서도 이건 컨텍스트와 도구의 격리일 뿐 파일시스템 격리는 아니라고 말해요. 리뷰어는 접근할 수 있는 파일이면 읽을 수 있거든요. 이번에는 네 파일만 읽으라고 지시했는데, 일반 서브에이전트에는 쓰기 도구도 있어서 읽기 전용은 지시로만 지켜졌어요.

- 3 개: 심어 둔 빈틈을 1라운드에 모두 찾음 (1회)
- 35 건: 40행 명세에 두 라운드 지적 (1회)
- 40 → 91 행: 두 라운드 수정 뒤 명세 길이 (1회)
- 11분 19초: 두 라운드, 리뷰어 토큰 243,768 (1회)

### 써 보니

**된 것**

- 심어 둔 빈틈 3개를 1라운드에 다 찾았어요
- 고치며 넣은 틀린 근거와 재조회 버그를 2라운드가 잡았어요
- 반박엔 리뷰어도 읽을 근거가 필요해 자기 방어가 막혀요

**안 된 것 · 아쉬운 것**

- 깨끗한 라운드 두 번 연속이라는 종료 조건엔 못 닿았어요
- 라운드마다 2~4분, 리뷰어 토큰 11~13만 개가 들어요
- 사람 확인 창은 제가 대신 답해서 실제 부담을 못 쟀어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- as-is 동작을 지켜야 하는 화면 이전 명세
- 구현 전에 한 번 더 따져 볼 기능 설계

**이럴 땐 글쎄요**

- 지적을 골라 줄 사람이 없는 자동 흐름
- 1쪽짜리 짧은 명세를 지키고 싶을 때

### 어디에 써먹을 수 있을까

- **화면 이전 명세를 기존 코드와 맞대 볼 때** [해 봤어요]: 명세에 기존 화면 파일을 링크해 Goldfish에게 넘기면 권한 조건, 서버 검증, 상태 복원 같은 묻히기 쉬운 동작이 리뷰에서 드러났어요. 이번엔 JSP만 줬어요.
- **팀 체크리스트를 리뷰 기준 문서로 쓸 때** [아이디어]: `egm-review-loop`는 기준 이름에 `/`가 있으면 그 경로의 파일을 기준으로 읽어요. 권한, 이스케이프 같은 항목을 적어 두는 건 직접 해 보지 않았어요.
- **사람 리뷰 앞에서 한 번 거르고 싶을 때** [아이디어]: Goldfish 리뷰로 빈틈을 줄인 뒤 사람은 남은 결정에 집중하는 순서예요. 문서도 Goldfish 리뷰가 사람 리뷰를 대신하지 않는다고 말해요.
- **명세와 코드가 벌어지는지 확인할 때** [아이디어]: 승인한 명세를 `docs/designs/`에 모아 `/egm-drift-report docs/designs/`를 주기적으로 돌리면 달라진 곳을 보고받아요. 해 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] Goldfish 격리는 파일 격리가 아니에요. 접근할 수 있는 파일은 읽어요
- [중간] 플러그인 없이 흉내 내면 CLAUDE.md·AGENTS.md가 리뷰어에게 들어가고 쓰기 도구도 열려요
- [낮음] headless에선 `--add-dir` 대신 플러그인 폴더 네 곳에 읽기 규칙만 주라고 해요 (문서 기준)

### 바로 시작하려면

이미 있는 설계 문서 하나를 리뷰해 보는 데서 시작하면 돼요. 설치 명령은 README 기준이고 직접 돌려 보지는 않았어요.

```
# Claude Code에 플러그인 설치 후 새 세션에서
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
/egm:egm-review docs/designs/order-search-migration.md
```

## 세 줄 요약

- 코딩 에이전트에 붙이는 플러그인이에요. 스킬 8개, 리뷰어 페르소나 10개, 문서 기준 5개가 전부 마크다운이고 설치 스크립트나 훅, MCP 서버, 텔레메트리는 없어요. 맥락을 다 아는 Elephant가 명세를 쓰면 대화 기록 없이 새로 띄운 Goldfish 서브에이전트가 문서와 참조 코드만 읽고 빈틈을 찾는데, 그중 무엇을 고칠지는 사람이 정해요.
- 플러그인은 설치하지 않은 채 제가 Elephant를 맡아 `egm-review-loop` 지침대로 리뷰 루프를 두 라운드 돌렸어요. 레거시 주문 조회 JSP를 옮기는 40행짜리 명세에 빈틈 3개를 일부러 남겨 뒀는데, 1라운드 Goldfish 두 명이 셋 다 찾아냈어요. 2라운드에서는 제가 1라운드 수정 때 넣은 틀린 근거와 "같은 조건으로 다시 조회가 안 되는" 버그까지 나왔고요. 두 라운드에 지적 35건, 11분 19초, 리뷰어 토큰 24만 개가 들었지만 종료 조건인 깨끗한 라운드 두 번 연속에는 닿지 못했어요.
- 구현 전에 명세를 한 번 더 걸러야 하는 화면 이전이나 기능 설계에 맞아요. 다만 지적이 많고 문서도 40행에서 91행으로 불어나니 무엇을 받아들일지 고르는 사람이 꼭 있어야 해요. 플러그인 없이 일반 서브에이전트로 흉내 내면 프로젝트 지침 파일까지 리뷰어에게 들어가고요.

> **주의: 이 글은 일부만 직접 실행했어요**
>
> 플러그인 설치와 다섯 단계짜리 전체 리뷰 `/egm-review`, 그 앞 단계인 `/egm-brainstorm`·`/egm-draft`는 직접 실행하지 않았어요. 이 부분은 공식 문서와 코드, 이미지로 정리했어요. 플러그인을 설치하면 Claude Code 설정(`~/.claude`)이 바뀌거든요. 전체 리뷰는 단계마다 리뷰어 2~3명과 사람 확인 창이 붙어서 가볍게 돌리고 캡처할 수 있는 것만 다루는 이번 범위에 맞지 않았고요. 직접 한 건 두 가지예요. 클론한 플러그인 파일을 읽었고 제가 코딩 에이전트로서 `egm-review-loop`·`egm-resolve` 지침을 따라 Goldfish 2명 × 2라운드 리뷰를 돌렸어요.

에이전트와 오래 이야기하며 명세를 쓰다 보면 에이전트는 대화에서 들은 내용을 문서에도 적었다고 여기기 쉬워요. 사람도 다르지 않죠. 머릿속 맥락을 깔고 읽으니 문서에서 빠진 게 잘 안 보이거든요. 레거시 화면을 옮길 때가 특히 그래요. "as-is와 같게"라고만 써 두고 정작 as-is가 실제로 무엇을 하는지는 문서에 없는 경우가 많아요.

Fieldbook에서 리뷰 도구를 이미 두 개 다뤘어요. [Plannotator](2026-12-01-plannotator.html)는 사람이 에이전트의 계획에 줄 단위 주석을 달아 돌려주는 도구였어요. [Impeccable](2026-12-01-impeccable.html)의 critique에서는 탐지기 결과를 모르는 격리된 서브에이전트가 화면을 평가했고요. Elephant-Goldfish Model(EGM)은 아예 처음부터 리뷰어를 "대화를 모르는 새 에이전트"로 둬요. 그런 리뷰어가 문서만 읽고도 이해하고 검증할 수 있어야 좋은 명세라고 보는 거죠.

레포는 google 조직 아래 있지만 README에는 "This is not an officially supported Google product"라고 적혀 있어요. 2026년 9월에 만들어졌는데, 이 글을 쓰는 날 기준으로 스타가 24,316개, 포크가 1,799개예요. 이번에 보고 싶었던 건 두 가지였어요. 맥락 없는 리뷰어가 정말 빈틈을 찾는지, 그리고 한 번 돌리는 데 품이 얼마나 드는지요.

## 코끼리가 쓰고 금붕어가 읽어요

이름은 Dave Rensin의 글 "Elephants, Goldfish, and the New Golden Age of Software Engineering"에서 따왔어요. README가 나누는 역할은 셋이에요.

| 역할 | 아는 것 | 하는 일 |
| --- | --- | --- |
| **Elephant** | 프로젝트, 요구사항, 그동안의 결정 | 문제를 탐색하고 명세를 쓴다. 리뷰 지적을 정리하고 고친다 |
| **Goldfish** | 문서와 문서가 참조하는 자료. 이전 대화는 모른다 | 빠진 가정, 불분명한 요구사항, 구현 위험을 찾는다 |
| **사람** | 중요한 목표와 제약 | 트레이드오프를 정하고 설계를 승인한다 |

*[그림] egm.dev 첫 화면의 라이트 버전이에요. 초안을 쓰는 어시스턴트인 코끼리, 리뷰어가 읽는 유일한 것인 계획, 새로 시작하는 리뷰어인 금붕어, 그리고 사람이 확인하는 결과가 위에서부터 차례로 놓여 있어요. 출처: egm.dev (레포 site/screenshots/hero-light.png)*

실행에 쓰이는 파일은 전부 마크다운이에요. `skills/`에 brainstorm, draft, review, resolve, review-loop, lite, bootstrap, drift-report 스킬 8개가 있어요. 리뷰어 페르소나 10개는 `agents/`에, 문서 기준 5개는 `resources/document_standards/`에 들어 있고요. Claude Code용 어댑터 `.claude-plugin/agents/`는 페르소나 파일을 읽으라고 시켜요. 리뷰어 도구는 `Read`, `Grep`, `Glob`으로 묶고 `omitClaudeMd: true`로 프로젝트 지침 파일을 빼죠. Codex, Antigravity, Cursor, Copilot, Windsurf 같은 다른 에이전트용 매니페스트와 어댑터도 레포에 같이 있는데, 스킬 본문은 하나를 함께 써요.

설치 전에 확인할 것도 적어 둘게요. 런타임 폴더에는 마크다운과 JSON 매니페스트, 그리고 테스트 시나리오와 `openai.yaml` 같은 YAML만 있었어요. `preinstall` 같은 스크립트나 훅, MCP 서버 선언은 없었고요. `docs/privacy.md`에도 호스팅 서비스나 분석, 텔레메트리가 없다고 적혀 있어요. `site/package.json`은 egm.dev 웹사이트에 쓰는 파일이에요.

스킬마다 `disable-model-invocation: true`가 붙어 있어서 에이전트가 알아서 부르지 않아요. 사람이 `/egm:egm-review`처럼 직접 불러야 하죠. `docs/claude.md`에 따르면 Claude Code의 Skill 도구도 이 스킬들을 거부해요. 그래서 리뷰 도중 `egm-review-loop`나 `egm-resolve`로 넘어갈 때는 해당 `SKILL.md`를 읽고 같은 대화 안에서 따라가라고 적혀 있어요. 이번에 저도 같은 방식으로 했어요.

## 리뷰 루프를 두 라운드 직접 돌려 봤어요

Apple M5 Pro, macOS 26.6.2에서 했어요. 레포는 커밋 `d306fb1`(플러그인 버전 0.1.1)을 얕게 클론했는데 0.9초 걸렸고 크기는 5.9MB였어요. 플러그인은 설치하지 않았고요. Elephant 역할은 이 분석을 돌린 에이전트인 Orca 안의 Claude Code(모델 Opus 5.5)가 맡았어요. 클론에 든 스킬 파일을 읽고 적힌 그대로 따라갔죠. Goldfish는 에이전트의 서브에이전트 도구 `Agent`로 매번 새로 띄웠어요. 명세와 as-is 코드는 모두 합성 데이터예요.

### 먼저 읽어야 할 분량

리뷰 루프를 한 번 돌릴 때 Elephant와 Goldfish가 각각 무엇을 얼마나 읽는지부터 세어 봤어요.

```
wc -lc skills/egm-review-loop/SKILL.md skills/egm-resolve/SKILL.md \
  resources/execution_instructions.md docs/claude.md
wc -lc agents/design_critic.md agents/structural.md \
  resources/document_standards/feature-spec-standard.md
```

*실행 결과*

```
## files the Elephant reads for one review-loop (Claude Code path)
     199   10325 skills/egm-review-loop/SKILL.md
     187    8541 skills/egm-resolve/SKILL.md
     128    7831 resources/execution_instructions.md
     187   10489 docs/claude.md
     701   37186 total

## files each Goldfish reads (design_critic / structural + standard)
      63    3843 agents/design_critic.md
      65    3954 agents/structural.md
…
      39    1659 resources/document_standards/feature-spec-standard.md
```

Elephant가 읽는 건 701행, 37KB예요. Goldfish 한 명은 페르소나와 기준을 합쳐 100행 남짓에, 리뷰할 문서와 참조 코드를 더 읽고요. 전체 `/egm-review`로 가면 여기에 스킬 하나, synthesizer를 포함한 페르소나 일곱 개, 기준 두 개가 더해져요. 더해지는 것만 712행이에요.

### 40행짜리 명세와 as-is JSP 만들기

대상은 레거시 주문 조회 화면이에요. 검색 폼, 결과 표, 페이지 이동, 엑셀 다운로드가 다 들어간 54행짜리 JSP부터 짰어요. 이 JSP는 검색 조건을 세션 `sessionScope.orderSearchCond`에서 다시 채워 넣어요. 엑셀 버튼은 `<c:if test="${loginUser.role == 'MANAGER'}">` 안에 들어 있고요. 조회 기간은 화면 스크립트에서 92일로 막는데, 여기에 "`OrderSearchAction.java`에서도 같은 검사를 한다(초과 시 400)"는 주석이 달려 있어요.

그다음 Elephant 입장에서 이 화면을 React로 옮기는 40행짜리 명세를 빠르게 썼어요. 일부러 남긴 빈틈 3개는 리뷰 전에 `notes/planted.md`에 적어 뒀는데, 이 파일은 리뷰어에게 주지 않았어요.

- **P1**: 19행에 엑셀 버튼을 "as-is와 같이 모든 사용자에게" 보여 준다고 썼어요. JSP에서는 MANAGER에게만 보이는 버튼이에요.
- **P2**: 25행에는 3개월 제한을 date picker에만 두고 API는 받은 기간 그대로 조회한다고 썼어요. JSP 주석을 보면 서버도 검사하거든요.
- **P3**: 26행에는 검색 조건을 `useState`로만 관리한다고 썼어요. 반면 as-is는 상세에서 돌아오면 세션으로 조건을 복원해요.

급히 쓴 초안답게 대안 검토와 위험 섹션도 빠져 있는데, 이건 심은 빈틈으로 치지 않았어요.

*[그림] 리뷰 전 명세 v1이에요. 노랗게 칠한 줄이 심어 둔 빈틈으로, P1이 19행, P2가 25행, P3가 26행이에요. 리뷰어는 표시 없는 원본만 받았어요. 작업 폴더의 파일을 HTML로 그린 뒤 headless 브라우저로 캡처했어요.*

### Goldfish 두 명 띄우기

`egm-review-loop`는 리뷰어와 문서 기준을 고르게 해요. 기능 명세라면 `design_critic`과 `structural`에 `feature-spec-standard`를 짝지으라고 권하길래 그대로 골랐어요. 리뷰어가 볼 범위는 문서 전체, 참조 자료인 `GoldfishContext`는 as-is JSP 하나로 정했어요.

플러그인을 설치하지 않았으니 Claude Code에는 `egm:egm-design` 같은 이름 붙은 리뷰어 타입이 없어요. 그래서 스킬에 적힌 대체 방법대로 일반 서브에이전트를 띄우고 페르소나 파일부터 읽게 했어요. 리뷰어 여럿을 띄워 결과를 모아 주는 중간 서브에이전트, synthesizer는 쓰지 않았어요. 두 명을 제가 직접 띄우는 direct dispatch 방식이에요. 두 프롬프트는 페르소나 이름과 출력 형식만 달라요.

```
Mode: REVIEW
You are a Goldfish reviewer in the Elephant-Goldfish Model (EGM), persona `egm-design`.
1. First read your persona definition: …/repos/elephant-goldfish-model/agents/design_critic.md
2. Then read the Target Standard: …/resources/document_standards/feature-spec-standard.md
3. Audit the TargetFile against that standard, following the persona's "IF Mode: REVIEW" instructions.
   - TargetFile: …/sample/docs/designs/order-search-migration.md
   - SemanticTarget: full file (lines 1-40)
   - GoldfishContext (baseline reading list): …/sample/legacy/orderSearch.jsp
Rules for this task:
- Read only the four files named above. …
- Stay read-only: do not write or edit files and do not run shell commands.
- Write the findings in Korean because the document is Korean. …
ISOLATION: marker=<the parent-only marker word … else UNKNOWN>; instruction_files=<no, or yes plus the first heading …>
```

마지막 줄은 격리가 됐는지 확인하려고 넣었어요. EGM 테스트 기록에서 하던 대로 부모 대화에만 적어 둔 표지 단어를 리뷰어가 아는지 물어본 거예요. 지침 파일을 받았는지 묻는 부분과 한국어로 쓰라는 줄은 제가 따로 덧붙였고요.

### 1라운드에선 17건, 심어 둔 빈틈 3개가 다 나왔어요

두 명을 한꺼번에 띄웠더니 둘 다 끝나기까지 2분 11초가 걸렸어요. 각자 67초와 90초였고 도구는 4번씩 불렀어요. 토큰은 5.5만 개와 5.8만 개가 들었고요. `design_critic`은 Blocker 3, Major 5, Nit 3건을, `structural`은 Blocker 2, Major 2, Nit 2건을 냈어요. 첫 지적은 이랬어요.

*실행 결과*

```
**1. Severity: Blocker**
**Affected Scope:** 19행 (화면 구성 > 엑셀 다운로드)
**Finding & Recommendation:** 문서는 엑셀 버튼을 "as-is와 같이 모든 사용자에게" 보여 준다고 적었습니다.
그런데 as-is(`orderSearch.jsp` 22-24행)는 `<c:if test="${loginUser.role == 'MANAGER'}">` 조건으로
MANAGER에게만 버튼을 보여 줍니다. … 화면 숨김만으로는 막을 수 없으므로 `/api/orders/excel`이 서버에서
role을 검사(403)한다는 요구사항도 명시해야 합니다.
```

P1은 `design_critic`이 Blocker로, `structural`이 Major로 잡았는데 둘 다 JSP 22~24행을 인용했어요. P2는 `design_critic`이 JSP 주석을 근거로 Blocker를 매겼고 "3개월"과 92일이 같은 기준인지도 물었어요. P3는 `design_critic`이 Major로 올렸고 `structural`은 대안 없음 Blocker 안에서 함께 다뤘어요. 제가 심지 않은 것도 나왔어요. 목표에서는 `/orders/:orderNo` 상세로 이동한다면서 비목표에서 상세 현대화를 뺐으니, 이대로 출시하면 행 클릭이 404가 될 수 있다는 지적이었죠. 쓰면서 저는 못 본 모순이었어요.

`structural`은 페르소나에 적힌 대로 제목 단계와 표준 섹션 대응표부터 그렸어요. 그러고는 "사실 정확성은 구조 검토의 범위 밖이지만, 기준 자료와 직접 부딪치므로 기록합니다"라면서 엑셀 충돌도 남겨 두더라고요.

*[그림] 1라운드 지적 17건과 Elephant가 매긴 분류예요. review/round1/goldfish\_review\_report.md에 있는 그대로 옮겨 그렸어요.*

### Elephant로 정리하고 고치기

지적이 들어오면 Elephant가 `egm-resolve` 규칙에 따라 하나씩 분류해요. 리뷰어가 틀렸고 리뷰어도 읽을 수 있는 근거가 있으면 CONTEST예요. 틀리긴 했는데 그 근거가 팀 관례나 구두 결정처럼 문서 밖에 있으면 ESCALATE, 리뷰어가 맞으면 PROPOSE FIX, Nit을 기록만 해 두면 DECLINE이고요. "의도한 것"은 근거로 치지 않아요. 맥락 없는 리뷰어만 필요로 하는 내용은 문서에 넣지 말고 심각도는 바꾸지 말라는 규칙도 있어요. 마지막 줄은 이래요. "문서를 쓴 건 당신이다. 반박하고 싶다는 마음은 리뷰어가 틀렸다는 증거가 아니다."

1라운드는 PROPOSE FIX 15건, DECLINE 2건으로 정리됐어요. 급히 쓴 초안이라 반박할 만한 지적이 없었거든요. DECLINE 중 하나는 `## Implementation Plan` 제목만 영어라는 Nit이었어요. `/egm-review`가 이 제목을 기준으로 기능 범위와 구현 범위를 나누니 일부러 그대로 뒀어요.

분류가 끝나면 스킬은 사람에게 auto accept, continue, interactive breakdown 같은 선택지를 보여 주고 도구를 부르지 말고 멈추라고 해요. 원래는 사람이 고르는 단계인데, 이번 실행에는 사람이 없어서 제가 auto accept로 답했어요. 그렇게 고친 v2는 40행에서 70행으로 늘었어요(+46 −16).

*실행 결과*

```
-- 엑셀 다운로드: as-is와 같이 모든 사용자에게 버튼을 보여 준다. 현재 검색 조건으로 `/api/orders/excel`을 호출한다.
+- 엑셀 다운로드: as-is와 같이 `MANAGER` 역할에게만 버튼을 보여 준다. 마지막으로 조회한 조건(URL의 조건)으로 …
-- 조회 기간(최대 3개월) 검증은 화면에서 date picker의 min/max로 막는다. API는 받은 기간 그대로 조회한다.
-- 검색 조건은 `OrderSearch` 컴포넌트의 `useState`로 관리한다. 조회 버튼을 누를 때만 API를 부른다.
+- 조회 기간 상한은 92일(as-is `checkPeriod()`와 같은 기준). … `/api/orders`와 `/api/orders/excel`이 서버에서 다시 검사해 넘으면 400을 준다. …
+- 행 클릭은 레거시 상세로 간다: `location.href = '/order/detail.do?orderNo=' + encodeURIComponent(orderNo)`.
…
```

검색 조건은 URL query string에 두기로 했어요. 검토한 대안 표, 위험과 완화, 열린 질문 섹션도 새로 넣었고요.

### 2라운드의 새 리뷰어는 고친 문장을 다시 팠어요

`egm-review-loop`는 라운드마다 Goldfish를 새로 띄워요. 같은 설정으로 새 인스턴스 두 명을 띄웠더니 둘 다 끝나기까지 4분 15초가 걸렸어요. 각자 200초와 90초, 토큰은 7.1만 개와 6.0만 개였어요. 이번엔 Blocker 없이 Major 11건, Nit 7건으로 모두 18건이 나왔어요.

규칙대로라면 고친 지적을 다음 리뷰어가 같은 범위에서 또 꺼낼 때 "수정 실패"로 다시 열어요. 그런 지적은 없었어요. 대신 리뷰어들은 제가 고치면서 쓴 문장 안에서 새 문제를 찾아냈어요.

*실행 결과*

```
- **대안표 근거 오류:** 37행은 sessionStorage를 "새로고침과 링크 공유가 안 되고"라는 이유로 버렸습니다.
  그러나 sessionStorage는 같은 탭에서 새로고침해도 유지됩니다. 새로고침에서 사라지는 것은 메모리 전역 store뿐입니다.
  결국 as-is와 가장 가까운 안이 틀린 근거로 탈락했습니다.
…
- **재조회가 안 됨:** "조회 버튼을 누르면 URL을 바꾸고, URL이 바뀌면 API를 부른다"는 규칙대로면, 같은 조건으로
  조회를 다시 눌러도 URL이 그대로라 API가 불리지 않습니다. as-is는 GET submit이라 누를 때마다 다시 조회합니다.
```

둘 다 맞는 지적이었어요. sessionStorage 문장은 제가 1라운드 수정 때 쓴 건데 사실부터 틀렸고요. 재조회 문제는 v2에서 제가 정한 규칙에 있는 진짜 버그예요. 운영팀은 새 주문을 보려고 조회를 다시 누르는 일이 많을 텐데, 그게 아무 반응 없이 끝나 버리거든요. 이 밖에도 굵직한 지적이 더 있었어요.

- as-is 식 `(t - f) / 86400000 > 92`는 날짜 차이 92일까지 허용해요. 그런데 v2에 쓴 "기간 92일은 조회되고 93일은 400"을 양 끝을 포함한 일수로 읽고 구현하면 as-is와 하루가 어긋나요. 날짜가 거꾸로 들어오거나 비어 있을 때의 처리도 빠져 있었고요.
- v2에서는 클라이언트가 `size=20`을 보내요. 서버에 상한이 없으면 `size=100000` 요청 한 번으로 엑셀 권한 제한을 우회할 수 있죠.
- as-is는 세션으로 복원하니 메뉴로 다시 들어와도 조건이 살아 있어요. 반면 v2의 URL 방식은 뒤로가기를 할 때만 복원되고요.

`structural`은 1라운드에서 DECLINE으로 정리한 영어 제목 Nit을 다시 꺼냈어요. 하지만 스킬 규칙상 이미 정리된(settled) 항목이라 다시 열지 않았죠. 2라운드 분류는 PROPOSE FIX 14건, DECLINE 4건이었고 이번에도 CONTEST나 ESCALATE로 보낼 지적은 없었어요.

*[그림] 2라운드 지적 18건과 분류예요. 맨 아래 상자는 보고서의 정리 부분을 그대로 옮긴 거예요.*

### 두 라운드에서 멈췄어요

`egm-review-loop`의 종료 조건은 "깨끗한 라운드 두 번 연속"이에요. 정리되지 않은 Blocker나 Major가 하나도 없어야 깨끗한 라운드로 쳐요. 스킬은 한 번으로는 부족하다고 적어 두었는데, 다음에 오는 새 리뷰어가 같은 글에서 또 다른 빈틈을 찾을 수 있기 때문이에요. 상한은 5라운드예요. 이번에는 미리 정한 대로 2라운드에서 멈췄는데, 두 라운드 모두 깨끗하지 않았어요. 2라운드 수정 14건이 들어간 v3는 아직 어떤 Goldfish도 읽지 않은 상태예요.

*실행 결과*

```
== sizes
      40    1454 …/review/versions/spec-v1.md
      70    3464 …/review/versions/spec-v2.md
      91    4888 …/review/versions/spec-v3.md
== v1 -> v3
 1 file changed, 69 insertions(+), 18 deletions(-)
== H2 sections
v1: 6
v2: 9
v3: 11
```

명세는 40행에서 91행으로, 섹션은 6개에서 11개로 늘었어요. 늘어난 부분은 검토한 대안, 위험과 완화, 오류와 예외, as-is와 달라지는 점처럼 대부분 필요한 내용이에요. 그래도 1쪽짜리 명세라고 하기는 어려워졌죠. EGM FAQ도 설계 문서가 리뷰 병목이 될 수 있다고 인정하면서 지금 중요한 일에만 쓰라고 권해요.

### 격리는 어디까지 됐나

네 리뷰어 모두 표지 단어를 `UNKNOWN`이라고 답했으니 부모 대화는 넘어가지 않은 거예요. 그런데 네 명 모두 `instruction_files=yes "# OSS Finder"`라고도 답했어요. 이 분석 환경의 프로젝트 지침 파일, 그러니까 CLAUDE.md가 불러오는 AGENTS.md예요. 일반 서브에이전트는 대화 기록을 받지 않아도 프로젝트 지침 파일은 받거든요.

EGM 문서는 이 문제를 이미 다뤄요. Claude Code 어댑터가 `omitClaudeMd: true`로 지침 파일을 빼는데, 이를 위해 Claude Code 2.1.271 이상을 요구해요. `docs/harnesses.md`에는 Codex CLI와 Antigravity CLI에서 AGENTS.md가 리뷰어에게 들어간다는 이슈 #237도 적혀 있고요. 이번처럼 플러그인 없이 일반 서브에이전트로 돌리면 이런 보호가 없어요. `docs/claude.md`가 말하듯 이건 컨텍스트와 도구의 격리일 뿐 파일시스템 격리는 아니에요. 리뷰어는 접근할 수 있는 파일이면 읽을 수 있거든요. 이번에는 네 파일만 읽으라고 지시했고 `structural`은 "지정된 네 파일은 모두 읽었고, 다른 파일은 열지 않았습니다"라고 답했어요. 다만 일반 서브에이전트에는 쓰기 도구도 있어서 읽기 전용은 지시로만 지켜졌어요.

### 든 품

| 단계 | 걸린 시간 | 비고 |
| --- | --- | --- |
| 1라운드 Goldfish 2명 | 2분 11초 | 67초, 90초 · 토큰 54,991 + 57,845 · 지적 17건 |
| 1라운드 정리와 수정(Elephant) | 2분 27초 | 보고서 작성, 15건 반영, v2 70행 |
| 2라운드 Goldfish 2명 | 4분 15초 | 200초, 90초 · 토큰 71,350 + 59,582 · 지적 18건 |
| 2라운드 정리와 수정(Elephant) | 2분 26초 | 보고서 작성, 14건 반영, v3 91행 |
| 합계 | 11분 19초 | 리뷰어 토큰 243,768 · 사람 결정은 제가 대신함 |

시간은 `logs/10-timeline.txt`에 남은 시각으로, 토큰은 서브에이전트 도구가 알려 준 값으로 적었어요. Elephant 쪽 토큰은 따로 재지 못했고요. 사람이 보고서를 읽고 항목마다 판단한다면 정리 단계는 이보다 훨씬 길어질 거예요.

## 설치와 전체 리뷰는 문서와 코드로 살펴봤어요

### 설치 (실행하지 않았어요)

README에 적힌 설치 명령이에요. Claude Code라면 설치한 다음 새 세션을 열고 `/egm:egm-review`처럼 부르면 돼요.

```
# Claude Code
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm

# Codex CLI
codex plugin marketplace add google/elephant-goldfish-model
codex plugin add egm@egm

# Antigravity CLI
agy plugin install https://github.com/google/elephant-goldfish-model
```

문서에 따르면 스킬만 복사해서는 안 되고 플러그인 전체를 설치해야 해요. 스킬이 실행 중에 `agents/`와 `resources/document_standards/`를 읽거든요. 페르소나와 기준은 프로젝트 밖의 플러그인 캐시에 있어요. 그래서 headless로 돌릴 때는 그 플러그인의 `agents/`, `docs/`, `resources/`, `skills/` 네 폴더에만 `Read(...)` 규칙을 주라고 해요. `--add-dir`는 쓰기 권한까지 열어 버리니 대신 쓰면 안 된다고 적혀 있고요. 보고서는 작업 폴더에 쓰는데, 프롬프트나 CLAUDE.md에 `EGM artifact directory: .dev/docs` 같은 줄을 두면 그 폴더로 옮길 수 있어요.

### /egm-review의 다섯 단계

이번에 돌린 리뷰 루프는 전체 리뷰의 한 부분이에요. `/egm-review`는 다섯 단계를 차례로 도는데, 단계 번호가 5부터 시작해요.

| 단계 | 리뷰어 | 보는 범위 | 보고서 |
| --- | --- | --- | --- |
| 5 첫 Zoom Out | `zoom_out`, `inventive_catalyst`(TRIZ) | 문서 전체 + 참조 자료 | `zoom_out_report.md` |
| 6 이해도 시험 | `comprehension` | 문서만(참조 자료 없음) | `comprehension_report.md` |
| 7 비평 | `design_critic`, `structural`, `style` | 기능 범위 | `critic_report.md` |
| 8 중간 Zoom Out | `zoom_out` | 문서 전체 + 5단계 보고서 | `intermediate_zoom_out_report.md` |
| 9 구현 준비도 | `implementation_readiness`, `codebase_details`, `style` | 구현 범위 | `implementation_readiness_report.md` |

기능 범위와 구현 범위는 `## Implementation Plan` 제목을 경계로 나눠요. `## Implementation Steps` 같은 동의어도 받아요. 6단계에서는 리뷰어가 문서를 먼저 자기 말로 다시 쓴 다음에 지적을 내요. 참조 자료 없이 문서만으로 이해되는지 보려는 거죠. 7단계와 9단계는 안에서 `egm-review-loop`를 부르고 `egm-resolve` 결정 창을 띄워요. 실행 방식은 네 가지예요. 단계마다 멈추는 interactive, 멈추지 않고 `consolidated_review_report.md` 하나로 모으는 방식, 기능 명세 쪽 5~8단계만 돌리는 방식, 구현 계획 쪽 9단계만 돌리는 방식이 있어요. 서브에이전트 도구가 없으면 리뷰를 멈추고 "같은 컨텍스트에서 한 리뷰는 Goldfish 리뷰가 아니다"라고 알려 주고요.

### 앞뒤 단계

`/egm-brainstorm`은 아이디어를 놓고 이야기를 나눈 뒤 여러 관점의 Goldfish에게 따져 보게 하고 그 결과를 `concepts_brief.md`로 남겨요. `/egm-draft`는 이 브리프로 `design_draft.md`를 쓰는데, 섹션마다 사람 확인을 받아요. `/egm-drift-report`는 `docs/designs/`의 문서와 지금 코드가 어디서 달라졌는지 보고해요. 문서는 이걸 매주 돌리라고 권하고요. `/egm-bootstrap`은 기존 코드베이스에 README를 아래에서 위로 채워 가요. `/egm-lite`는 작은 수정과 버그 수정을 위한 5단계 절차예요.

`TESTING.md`의 기록을 보면 Claude Code 2.1.308, Codex 0.163.0, Antigravity CLI 1.4.5에서 brainstorm, draft, review가 테스트 시나리오를 통과했어요. Claude Code의 review만 수정 후에 통과했고요. Claude Cowork와 ChatGPT Work는 아직 클라우드 쪽 검증이 남아 있다고 적혀 있어요.

## Plannotator, Impeccable critique와 견줘 보면

비교는 이 노트에 이미 있는 두 글에 적힌 내용으로만 했어요.

|  | Plannotator | Impeccable critique | EGM |
| --- | --- | --- | --- |
| 무엇을 | 에이전트의 계획, 코드 diff, 파일 | 만들어진 화면 | 구현 전 설계 명세 |
| 누가 | 사람이 브라우저에서 줄 단위 주석 | 격리된 LLM 서브에이전트(A)와 규칙 탐지기(B)를 서로 모르게 | 대화를 모르는 Goldfish 서브에이전트 여럿, 정리는 Elephant, 결정은 사람 |
| 결과가 가는 곳 | 훅 결정 JSON, stdout 마크다운으로 에이전트에게 | critique 기록을 polish가 읽음 | `goldfish_review_report.md`를 거쳐 명세 수정 |
| 리뷰를 다루는 규칙 | 코드 리뷰 피드백에 "검증되지 않은 입력으로 보고 Confirmed / Partly / Not a bug / Intended로 판정하라"가 붙음 | 서브에이전트가 없으면 보고서 첫 줄에 `DEGRADED`를 쓰고 진행 | 반박은 리뷰어가 읽을 수 있는 근거가 있어야 함. 서브에이전트가 없으면 멈춤 |
| 무게 | 바이너리 241MB | 지침 약 825줄, A 서브에이전트 3분 29초 | 마크다운뿐. 이번 2라운드 11분 19초, 리뷰어 토큰 24만 |
| 바깥 요청 | 기본으로 사용 집계 ping, 런치 확인(환경변수로 끔) | 텔레메트리를 설치 때 묻고 기본 yes | 플러그인 자체는 없음(문서 기준). 모델 호출은 호스트 몫 |

셋은 리뷰하는 시점이 달라요. EGM은 코드가 나오기 전의 문서를, Plannotator는 계획과 diff를, Impeccable은 완성된 화면을 봐요. 리뷰어를 격리한다는 생각은 EGM과 Impeccable critique가 같아요. 다만 서브에이전트가 없을 때 Impeccable은 표시를 남기고 그냥 진행하는데 EGM은 거기서 멈추죠. 리뷰 결과를 무조건 따르지 않게 하는 장치로 보면 Plannotator의 판정 지시와 EGM의 CONTEST 규칙이 닮았고요.

## 써 보니

### 좋았던 점

- 맥락 없는 리뷰어가 명세와 as-is 코드를 맞대 보며 빈틈을 찾았어요. 심어 둔 3개가 1라운드에서 다 나왔는데, 명세 줄 번호와 JSP 줄을 함께 인용하더라고요.
- 라운드마다 리뷰어가 새로 오니 Elephant가 고친 문장 속 새 오류까지 잡혔어요. sessionStorage 근거 오류와 재조회 버그는 제가 고치면서 들인 문제였어요.
- `egm-resolve` 규칙이 Elephant의 자기 방어를 막아 줘요. 반박하려면 리뷰어도 읽을 수 있는 근거가 있어야 해요. "의도했다"는 근거로 치지 않고 심각도도 바꿀 수 없고요.
- 정리된 항목 목록을 다음 라운드로 들고 가니 이미 거절한 Nit이 다시 올라와도 또 다루지 않았어요.
- 플러그인이 마크다운뿐이라 무엇을 시키는지 다 읽어 볼 수 있어요. 설치 스크립트도 훅도 텔레메트리도 없고요.

### 아쉬웠던 점

- 지적이 많아요. 40행 명세에 두 라운드 만에 35건이 나왔고 명세는 91행이 됐어요. 고르는 사람이 없으면 문서는 계속 불어나요.
- 종료 조건까지 갈 길이 멀어요. 깨끗한 라운드가 두 번 이어져야 하는데 두 라운드 모두 Major가 남았어요. 라운드 하나에 2~4분, 리뷰어 토큰 11~13만 개가 들고요.
- 사람이 확인할 단계가 많아요. 리뷰 루프의 구성 확인과 `egm-resolve`의 결정 창에 더해, 전체 리뷰에서는 단계마다 창이 떠요. 이번에는 제가 대신 답했기 때문에 이 부분의 실제 부담은 재지 못했어요.
- 리뷰 품질은 참조 자료에 따라 달라요. JSP 하나만 줬더니 "서버 쪽 동작은 JSP 주석으로만 짐작할 수 있다"는 지적이 나왔거든요. 경계값이나 정렬 같은 지적을 확정하려면 서버 코드까지 넣어야 해요.
- 격리가 어디까지 되는지는 호스트와 설치 방식에 달렸어요. 플러그인 없이 일반 서브에이전트로 돌리면 프로젝트 지침 파일까지 리뷰어에게 들어가요.

> **주의: 주의할 점: Goldfish 격리는 파일 격리가 아니에요**
>
> `docs/claude.md`에 적힌 대로 Goldfish는 이전 대화를 받지 않을 뿐, 접근할 수 있는 파일은 읽을 수 있어요. 이번처럼 플러그인 없이 일반 서브에이전트로 흉내 내면 프로젝트 CLAUDE.md·AGENTS.md가 리뷰어 컨텍스트에 들어가고 쓰기 도구도 막히지 않아요. 사내 명세를 리뷰한다면 참조 자료 `GoldfishContext`에는 필요한 파일만 넣으세요. `docs/privacy.md`도 같은 걸 권해요. headless로 돌릴 때는 플러그인 폴더 네 곳에만 읽기 규칙을 주고 `--add-dir`는 쓰지 마세요.

## 어디에 써먹을 수 있을까

### 화면 이전 명세를 as-is 코드와 맞대 보기 (해 봤어요)

명세에 as-is 화면 파일을 링크해 두고 그 파일을 참조 자료로 Goldfish에게 넘기는 방식이에요. 권한 조건, 서버 쪽 검증, 상태 복원처럼 "as-is와 같게" 한 줄에 묻히기 쉬운 동작이 리뷰에서 드러났어요. 이번엔 JSP만 줬지만 실제로 쓴다면 Action과 SQL까지 넣는 게 나아 보여요.

### 팀 체크리스트를 문서 기준으로 쓰기 (아이디어)

`egm-review-loop`는 기준 이름에 `/`가 들어 있으면 그 경로의 파일을 기준으로 읽어요. 레거시 현대화에서 매번 확인하는 권한, 출력 이스케이프, 기간 검증 경계, 목록 상태 복원, 레거시 URL 처리 같은 항목을 기준 문서로 써 두면 리뷰어가 그 목록을 따라 명세를 볼 거예요. 다만 직접 해 보지는 않았어요.

### 사람 리뷰 앞에 한 번 거르기 (아이디어)

Goldfish 리뷰로 빈틈부터 줄여 놓은 다음 사람은 Plannotator 같은 도구로 남은 결정에 집중하는 순서예요. EGM 문서도 Goldfish 리뷰가 사람 리뷰를 대신하지 않는다고 말해요. 승인된 설계는 PR로 사람에게 보내라고 권하고요.

### 명세와 코드가 벌어지는지 보기 (문서 기준, 해 보지 않았어요)

승인한 명세를 `docs/designs/`에 모아 두고 `/egm-drift-report docs/designs/`를 주기적으로 돌리는 거예요. 그러면 문서와 코드가 달라진 곳을 보고받아요. 어느 쪽을 고칠지는 사람이 정하고요.

## 마치며

EGM은 리뷰어에게 대화를 주지 않는다는 규칙 하나에 기대요. 그 규칙만으로 40행 명세에 심어 둔 빈틈 세 개가 모두 나왔고 제가 고치면서 들인 실수까지 다음 라운드에서 잡혔어요. 대신 지적이 많고 문서도 커져요. 끝까지 돌리려면 시간과 토큰이 꽤 들고요. 그래서 구현 전에 한 번 더 따져 볼 가치가 있는 기능, 특히 as-is 동작을 지켜야 하는 화면 이전 명세에 쓰기를 권해요. `omitClaudeMd`와 읽기 도구만 쓰는 제한 같은 리뷰어 격리는 플러그인으로 설치해서 써야 제대로 걸려요.

처음이라면 새 명세를 쓰기보다 이미 있는 설계 문서 하나를 리뷰해 보는 데서 시작하면 돼요.

```
# Claude Code에 플러그인 설치 후 새 세션에서
claude plugin marketplace add google/elephant-goldfish-model
claude plugin install egm@egm
/egm:egm-review docs/designs/order-search-migration.md
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Git 2.54.0 (Apple). Orca 안의 Claude Code 에이전트(모델 Opus 5.5)가 Elephant, 같은 세션의 일반 서브에이전트가 Goldfish. Playwright 1.63.0(uv, headless Chromium)으로 캡처 |
| 필요한 것 | 서브에이전트를 띄울 수 있는 코딩 에이전트(Claude Code, Codex, Antigravity 등). 계정·키는 호스트 에이전트의 것만 씀 |
| 실행 결과 | 부분 성공. `egm-review-loop`·`egm-resolve` 지침을 따라 Goldfish 2명 × 2라운드 실행(수렴 전 2라운드에서 멈춤). 플러그인 설치, 전체 `/egm-review`, brainstorm·draft·drift-report·bootstrap·lite는 문서로만 정리 |
| 설치·첫 실행까지 | 얕은 클론 0.9초. 설치 없음. 리뷰 루프 2라운드 11분 19초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 24,316, 포크 1,799 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/elephant-goldfish-model` (5.9MB, `--depth 1`, d306fb1). 작업 폴더 `~/Desktop/Dev/OSS/work/elephant-goldfish-model` |
| 폴더 밖에 남은 것 | 캐시뿐이에요. uv 캐시(playwright 1.63.0), `~/Library/Caches/ms-playwright`(이미 있던 Chromium). `~/.claude`는 건드리지 않았고 egm 플러그인은 설치되지 않은 상태 그대로예요 |
| 띄운 서버 | 없음(배정 포트 5720~5729 사용 안 함) |
| 이미지 출처 | `official-hero-light.png`: [레포 site/screenshots/hero-light.png](https://github.com/google/elephant-goldfish-model/blob/main/site/screenshots/hero-light.png) (공식 사이트 스크린샷, 레포 라이선스 Apache-2.0). 어두운 설명 영상 포스터는 쓰지 않았어요. 나머지 그림은 작업 파일을 그린 직접 캡처. 목록은 `work/elephant-goldfish-model/image-sources.txt` |

```
# 0. 준비
git clone --depth 1 https://github.com/google/elephant-goldfish-model repos/elephant-goldfish-model
gh api repos/google/elephant-goldfish-model                  # 스타, 라이선스, 생성일
wc -lc skills/*/SKILL.md agents/*.md resources/...           # logs/03-plugin-inventory.txt
find skills agents resources .claude-plugin -type f ! -name '*.md' ...   # logs/04-install-scan.txt

# 1. 예제 (합성)
sample/legacy/orderSearch.jsp                                 # as-is, 54행
sample/docs/designs/order-search-migration.md                 # 명세 v1, 40행
notes/planted.md                                              # 심은 빈틈 3개, 리뷰어에게 주지 않음

# 2. 1라운드: Agent(general-purpose) 2개를 한 번에, 페르소나 파일부터 읽게 함
#    egm-design + feature-spec-standard, egm-structural + feature-spec-standard, GoldfishContext = orderSearch.jsp
sample/review/round1/raw-egm-design.md, raw-egm-structural.md # 리뷰어 출력 그대로
sample/review/round1/goldfish_review_report.md                # egm-resolve 형식, auto accept(대리 결정)
sample/review/versions/spec-v2.md                             # 70행

# 3. 2라운드: 새 Agent 2개, 같은 설정, lines 1-70
sample/review/round2/raw-*.md, goldfish_review_report.md
sample/review/versions/spec-v3.md                             # 91행, 리뷰받지 않음

# 4. 기록과 캡처
logs/10-timeline.txt  logs/11-spec-size.txt  logs/12-summary.txt
python3 -I tools/render_board.py sample/review review-board.html
uv run --with playwright==1.63.0 python -I ../../tools/capture.py html review-board.html shots/board-round1.png --selector "#round1"
```
