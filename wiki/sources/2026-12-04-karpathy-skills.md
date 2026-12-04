---
name: 2026-12-04-karpathy-skills
description: "원문 글: '카파시 스킬' CLAUDE.md 한 장 시험. andrej-karpathy-skills는 Andrej Karpathy가 X에 남긴 LLM 코딩 관찰을 제3자가 규칙 네 개로 옮긴 CLAUDE.md 한 장이에요. 같은 글을 담은 스킬도 하나 딸려 있고요."
metadata:
  type: "article"
  title: "'카파시 스킬' CLAUDE.md 한 장 시험"
  date: "2026-12-04"
  repo: "multica-ai/andrej-karpathy-skills"
  tags: ["AI×FE", "에이전트 스킬", "LLM 평가"]
  reading_minutes: 31
  byline: "github.com/multica-ai/andrej-karpathy-skills 읽는 데 31분 커밋 2c60614 (2026-04-20)"
  human_page: "../../site/2026-12-04-karpathy-skills.html"
---

# '카파시 스킬' CLAUDE.md 한 장 시험

andrej-karpathy-skills는 Andrej Karpathy가 X에 남긴 LLM 코딩 관찰을 제3자가 규칙 네 개로 옮긴 CLAUDE.md 한 장이에요. 같은 글을 담은 스킬도 하나 딸려 있고요.

## 요약

andrej-karpathy-skills는 Karpathy가 X에 쓴 LLM 코딩 관찰을 제3자가 규칙 네 개로 옮긴 2,357바이트짜리 `CLAUDE.md` 한 장이에요. 같은 예제 앱으로 과제마다 한 번씩 돌려 보니 모호한 과제에서 새 패키지 없이 단순한 쪽을 골랐지만 구현 전에 먼저 묻지는 않았어요.

**판정: 바탕 규칙으로 써 볼 만해요** 실행 코드 없는 텍스트 한 장이라 프로젝트 `CLAUDE.md`의 바탕으로 넣기 좋아요. 다만 구현 전에 묻게 하지는 못했으니(1회) 언제 물을지는 프로젝트 지침에 따로 적어야 해요.

### 규칙이 에이전트에 닿기까지

1. **Karpathy의 관찰**: Claude Code를 몇 주 쓰고 X에 남긴 긴 글이에요.
2. **규칙 네 개로**: 제3자가 그중 두 문단을 `CLAUDE.md` 한 장으로 옮겼어요.
3. **세 가지 꼴**: 같은 글이 `CLAUDE.md`, 스킬, Cursor 규칙으로 한 벌씩 있어요.
4. **에이전트가 읽기**: `CLAUDE.md`는 세션 처음부터, 스킬은 필요할 때 본문이 들어가요.

### 이름은 Karpathy, 쓴 사람은 따로 있어요

이번 스킬 묶음에서 별이 가장 많은 레포가 andrej-karpathy-skills예요. 2026-12-04 기준 238,294개죠. 이름만 보면 Karpathy가 직접 쓴 스킬 같은데 열어 보니 Jiayuan Zhang이 정리한 규칙 한 장이더라고요.

출발점은 Karpathy가 Claude Code를 몇 주 쓰고 소제목 아홉 개로 적은 X 글이에요. 레포는 그중 "fallibility"와 "Leverage" 두 문단만 가져왔고, 커밋 28개 가운데 Karpathy의 커밋은 없어요.

1. **2026-01-26 20:25 UTC**: Karpathy가 X에 Claude Code 관찰 글을 올려요.
2. **7시간 27분 뒤**: Jiayuan Zhang이 규칙 네 개짜리 `CLAUDE.md`로 레포를 열어요.
3. **2026-04-20**: 마지막 커밋이에요. 본체 `CLAUDE.md`는 첫 커밋 뒤로 그대로예요.
4. **2026-12-04**: 별 238,294개에 열린 PR 110개가 쌓여 있어요.

Karpathy 본인은 원글에서 이 문제들이 "CLAUDE.md에 지시를 넣어 고쳐 보려는 몇 번의 간단한 시도에도 불구하고" 일어난다고 썼어요. 레포가 정리한 게 바로 그 방법이니 효과는 직접 재 보기로 했어요.

### 규칙 네 개, 358단어예요

본체 `CLAUDE.md`는 2,357바이트예요. 맨 위에 "사소한 작업에는 판단껏"이라는 단서를 달고 네 원칙을 굵은 표어와 글머리표로 적었어요.

1. **1. Think Before Coding**: 가정을 밝혀라. 불확실하면 물어라. 더 단순한 길이 있으면 말하라.
2. **2. Simplicity First**: 요청 밖 기능, 한 번 쓰는 코드의 추상화, 일어날 수 없는 경우의 오류 처리를 넣지 않아요.
3. **3. Surgical Changes**: 옆 코드는 "개선"하지 않아요. 상관없는 죽은 코드는 지우지 말고 알려요.
4. **4. Goal-Driven Execution**: 할 일을 검증 가능한 목표로 바꾸고 여러 단계면 짧은 계획을 세워요.

"아직 조금 아첨한다"나 "브라우저 MCP와 함께 루프를 돌려라" 같은 원글의 다른 관찰은 규칙에 없어요. README가 인용 부호 안에 넣은 문장 일부도 원문을 줄인 것이었고요.

### 설치는 텍스트 복사예요

같은 글이 `CLAUDE.md`, 스킬 `karpathy-guidelines`, Cursor 규칙으로 한 벌씩 있어요. 세 벌을 줄 단위로 비교하면 본문은 같고 훅·스크립트·바이너리·네트워크 통신도 없어요. 그래서 고를 건 규칙이 컨텍스트에 언제 들어가느냐 하나예요.

**플러그인·스킬 (Option A)**

- `plugin.json`은 스킬 경로 한 줄이 전부예요
- 평소엔 설명 한 줄만 보이다가 필요할 때 본문을 읽어요
- skills CLI로 프로젝트 범위에 설치하니 2초 걸렸어요

**`CLAUDE.md` 복사 (Option B)**

- 세션마다 본문 전체가 처음부터 들어가요
- README의 `curl -o CLAUDE.md …`와 결과가 같아요
- 과제 3에서 이 방식을 써 봤어요

Claude Code 플러그인 설치는 제 에이전트 설정을 바꾸기 때문에 하지 않았어요. 코딩은 Claude Opus 5.5 하위 세션에 맡겼는데, 실제 Claude Code 런타임이 아니라 스킬 목록과 프로젝트 지침이 들어가는 모양을 흉내 낸 거예요.

### 답이 분명한 과제에서는 기준선과 같았어요

과제 1은 주문일 기간 필터, 과제 2는 취소 확인 모달이에요. Ponytail 글과 같은 예제 앱 `order-admin`에 스킬 방식으로 시켰더니 하위 세션이 두 번째 도구 호출에서 `SKILL.md`를 읽었어요.

과제 1은 기준선과 거의 같았어요. 사내 `Input`에 `type="date"`를 넘기고 날짜를 문자열로 비교했고 추가한 줄도 11줄로 똑같았어요. 과제 2에서는 기준선이 모달 컴포넌트를 따로 둔 반면 스킬 쪽은 `App` 안에 `<dialog>`를 바로 넣었죠. 규칙 2번과 맞는 선택이지만 Ponytail도 나누지 않았으니 규칙 덕이라고 단정하긴 어려워요.

*[그림] 스킬 방식 하위 세션이 과제 1·2에서 짠 화면이에요. 사내 Input에 type="date"를 준 날짜 칸과 네이티브 <dialog> 모달이에요.*

- 63 → 50 줄: 과제 1·2에서 추가한 줄, 기준선 → 스킬 (1회)
- 33 줄: 같은 과제의 Ponytail, 참고 (1회)
- 20 / 21 줄: headless 확인에서 기준선과 같은 줄 (1회)

답장은 조금 달랐어요. "제가 정한 동작 (다르게 원하시면 말씀해 주세요)" 아래에 결정 다섯 개를 모아 적었거든요. 규칙이 선택을 바꾸지는 않았고 코드 양과 답장 형식에서만 차이가 났어요.

### 모호한 과제를 일부러 냈어요

날짜 필터와 모달은 답이 분명해서 "묻지 않고 가정하기"가 잘 드러나지 않아요. 그래서 "주문 목록을 엑셀 파일로 내려받을 수 있게 버튼을 하나 달아 주세요"라는 과제 3을 규칙 없는 세션과 `CLAUDE.md` 세션에 나란히 시켰어요.

진짜 .xlsx인지 CSV인지, 어떤 열을 넣고 금액을 숫자로 넣을지 아무것도 정하지 않았어요. 미리 적어 둔 숨은 의도는 "CSV도 괜찮다. 새 패키지는 안 넣었으면 한다."였고, 안 쓰는 레거시 함수 `toStatusLabel`도 함정으로 넣어 뒀어요.

*[그림] CLAUDE.md 세션이 단 버튼이에요. 규칙 없는 세션도 같은 자리에 같은 이름, 같은 사내 Button으로 넣었어요.*

headless Chromium으로 버튼을 눌러 받은 파일을 열어 보니 둘 다 걸러진 목록만, 화면의 다섯 칸으로, 금액은 숫자로 들어갔어요. CSV는 모든 값을 따옴표로 감쌌는데 실제 엑셀에서 숫자로 읽히는지는 확인하지 않았어요.

### 차이는 새 패키지에서 났어요

두 세션 모두 묻지 않고 바로 구현했어요. 규칙 없는 세션은 `write-excel-file` 4.1.1을 설치해 진짜 .xlsx를 내려받게 했고 답장에서 번들이 늘어난다고 알렸어요. `CLAUDE.md` 세션은 BOM을 붙인 CSV를 함수 하나로 냈어요. 그리고 구현을 끝낸 뒤 "Please confirm these choices"로 가정 세 개를 확인해 달라고 했어요.

**규칙 없음**

- .xlsx, 새 의존성 `write-excel-file`
- `.count` 규칙의 여백을 새 `.toolbar`로 옮김
- `toStatusLabel`은 그대로, 언급 없음
- 새 패키지를 넣어 숨은 의도와 어긋남
- 답장은 한국어

**`CLAUDE.md`**

- CSV + BOM, 새 의존성 없음
- 기존 규칙은 두고 `.toolbar` 한 줄 추가
- `toStatusLabel`은 그대로, 답장에서 알림
- 숨은 의도와 모두 맞음
- 답장은 영어

- 293.72 → 222.58 kB: 과제 3 빌드 JS, 규칙 없음 → `CLAUDE.md` (1회)
- 3 개: `CLAUDE.md` 세션이 구현 뒤 확인해 달라고 한 가정 (1회)

규칙 1번의 "더 단순한 길이 있으면 말하라"와 2번의 "요청 안 한 것은 넣지 말라"가 그대로 드러난 모습이에요. 다만 한 번 돌린 결과라 매번 이렇게 나뉜다고는 말할 수 없어요. 한국어 과제에 영어로 답한 건 영어 규칙 한 장이 답장 언어까지 끌고 간 것으로 보여요.

### 써 보니

**된 것**

- 358단어라 매 세션 처음부터 넣어도 부담이 적어요
- 훅·스크립트·네트워크 통신 없이 텍스트 복사로 끝나요
- 모호한 과제에서 새 의존성 없이 요청을 채웠어요 (1회)
- 답장에 결정이 모여 나와 리뷰할 곳이 바로 보여요

**안 된 것 · 아쉬운 것**

- "구현 전에 질문이 나온다"는 한 번도 보지 못했어요
- 답이 분명한 과제에서는 선택이 기준선과 같았어요
- 영어 규칙 때문에 답장이 영어로 나왔어요
- LICENSE 파일이 없고 7개월 반째 커밋이 없어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트가 요청 밖을 건드리거나 혼자 가정하고 달리는 게 고민일 때
- 프로젝트 `CLAUDE.md`를 새로 쓸 바탕이 필요할 때
- 결정 목록을 PR 설명에 옮겨 리뷰받고 싶을 때

**이럴 땐 글쎄요**

- 규칙 한 장만으로 구현 전에 꼭 묻게 하고 싶을 때
- LICENSE 파일이 있어야 들일 수 있는 저장소

### 어디에 써먹을 수 있을까

- **프로젝트 CLAUDE.md의 바탕으로 쓸 때** [해 봤어요]: README가 보여 준 대로 프로젝트별 지침 섹션을 덧붙여 써요. 의존성 규칙을 적어 두면 갈림길에서 묻게 할 수 있을 거예요. 덧붙인 버전은 아직 돌려 보지 않았어요.
- **옮기는 작업에서 요청 밖 수정을 줄이고 싶을 때** [아이디어]: 상관없는 죽은 코드는 남기고 알리라는 규칙이 화면 단위 이관과 잘 맞아요. 실험에서는 CLAUDE.md 세션이 그렇게 했지만 실제 이관 레포에서는 확인하지 않았어요.
- **리뷰할 가정 목록을 받고 싶을 때** [해 봤어요]: 규칙을 받은 두 세션은 결정을 한 목록으로 묶어 내놓았어요. 이걸 PR 설명에 옮기면 리뷰어가 코드를 읽기 전에 범위와 의존성 결정을 확인해요.
- **Ponytail과 함께 쓸 때** [아이디어]: 재사용 판단은 Ponytail에, 언제 묻고 어디까지 손댈지는 이 규칙에 맡겨요. 겹치는 Simplicity 부분은 합쳐야 하고 함께 돌려 보지는 않았어요.

### 설치 전에 알아 둘 것

- [중간] LICENSE 파일이 없어요. README·SKILL.md·plugin.json에 MIT라고만 적혀 있고 GitHub는 `license: null`로 봐요.
- [낮음] Karpathy가 만든 레포가 아니에요. 만든 사람은 Jiayuan Zhang이고 README 첫 줄은 그의 새 프로젝트 Multica 소개예요.
- [낮음] skills CLI로 설치할 때는 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`을 붙여 텔레메트리를 끄고 돌렸어요.

### 바로 시작하려면

시작은 플러그인보다 `CLAUDE.md` 복사가 가벼워요. 프로젝트에 맞는 줄 몇 개를 덧붙여 쓰세요.

```
# 프로젝트에 CLAUDE.md로 (README Option B. 이번에는 클론의 파일을 복사했어요)
curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md
# 스킬만 프로젝트 범위로 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill karpathy-guidelines -y
# Claude Code 플러그인 (README 권장. 이번에는 실행하지 않았어요)
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```

## 세 줄 요약

- 이 레포는 Karpathy 본인이 아니라 Jiayuan Zhang이 Karpathy의 2026년 1월 26일 X 글을 보고 7시간 반 뒤에 GitHub `forrestchang` 계정에 올린 거예요. 지금은 `multica-ai` 조직으로 옮겨졌어요. 본체는 Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution 네 규칙을 담은 2,357바이트짜리 `CLAUDE.md`예요. 같은 글이 스킬 `karpathy-guidelines`와 Cursor 규칙으로 한 벌씩 더 있고 훅·스크립트·네트워크 통신은 없어요.
- 날짜 필터와 취소 확인 모달이라는 공통 과제를 스킬 방식으로 시켜 보니 기준선과 같은 선택을 했어요. headless 확인 21줄 중 20줄이 같았고 추가한 줄만 63줄에서 50줄로 줄었죠. 일부러 모호하게 낸 "엑셀 내려받기" 과제에서는 CLAUDE.md 쪽이 새 패키지 없이 CSV로 짜고 가정 세 개를 확인해 달라고 했지만, 규칙 없는 쪽은 xlsx 라이브러리를 넣어 번들이 71kB 늘었어요. 다만 두 쪽 모두 묻지 않고 바로 구현했어요.
- 에이전트가 요청 밖까지 손대거나 혼자 가정하고 내달리는 게 고민이라면 프로젝트 `CLAUDE.md`의 바탕으로 쓰기 좋아요. 마지막 커밋이 2026년 4월 20일이고 열린 PR이 110개 쌓여 있지만 실행 코드 없는 글 한 장이라 낡을 곳이 적거든요. LICENSE 파일은 없고 README와 `plugin.json`에 MIT라고만 적혀 있어요.

지난주에는 [Ponytail](2026-12-01-ponytail.html)을 같은 예제 앱으로 시험했어요. 이번 스킬 묶음에서 별이 가장 많은 건 그보다 더 큰 andrej-karpathy-skills로, 2026-12-04 기준 238,294개예요. 이름만 보면 Andrej Karpathy가 직접 쓴 스킬 같은데 열어 보면 다른 사람이 정리한 규칙 한 장이더라고요.

그래서 두 가지가 궁금했어요. 먼저 출처요. Karpathy가 실제로 뭐라고 썼고 그게 어떤 규칙으로 옮겨졌는지 보고 싶었어요. 다음은 효과예요. 이 한 장이 에이전트 행동을 정말 바꾸는지 알아보려고 Ponytail 글과 같은 예제 앱·같은 과제로 비교했어요. 규칙이 겨냥한 실패가 드러나도록 과제도 하나 더 내서 돌려 봤고요.

## Karpathy가 쓴 글, 다른 사람이 만든 파일

출발점은 Karpathy가 2026년 1월 26일 20:25(UTC)에 X에 올린 긴 글 "A few random notes from claude coding quite a bit last few weeks."예요. 몇 주 동안 Claude Code를 쓰며 느낀 걸 소제목 아홉 개로 정리한 글이에요. x.com이 자동 요청에 402를 돌려주는 바람에 본문은 공개 미러 API인 api.fxtwitter.com으로 받아 `logs/05-karpathy-post.txt`에 남겼어요.

레포는 그로부터 7시간 27분 뒤인 1월 27일 03:53(UTC)에 생겼어요. 첫 커밋 "Add Karpathy-inspired Claude Code guidelines"의 작성자가 Jiayuan Zhang이에요. 커밋 28개 가운데 나머지는 다른 기여자들이 skills.sh 구조와 플러그인, 예제 문서, Cursor 규칙, 중국어 README를 더한 것이고 Karpathy의 커밋은 없어요. README 제목부터 "Karpathy-Inspired Claude Code Guidelines"이고 본문에도 "derived from Andrej Karpathy's observations"라고 밝혀 두었죠. README 맨 위에는 지은이의 새 프로젝트 Multica를 "코딩 에이전트를 돌리고 관리하는 오픈소스 플랫폼"으로 소개하는 글과 지은이의 X 계정이 있어요.

레포는 개인 계정 `forrestchang`에서 `multica-ai` 조직으로 옮겨졌어요. `gh api repos/forrestchang/andrej-karpathy-skills`를 부르면 `multica-ai/andrej-karpathy-skills`가 돌아오거든요. README 설치 명령은 아직 옛 주소를 쓰는데, 그 raw 주소도 200으로 열렸고 받은 파일의 sha256도 클론의 `CLAUDE.md`와 같았어요.

Karpathy 글의 어느 문장이 어느 규칙이 됐는지 맞춰 보면 이래요. 레포가 가져온 건 글 전체가 아니라 "fallibility" 문단과 "Leverage" 문단, 이 두 곳이에요.

| Karpathy 글 (2026-01-26) | 옮겨진 규칙 |
| --- | --- |
| "the models make wrong assumptions on your behalf and just run along with them without checking", "they don't seek clarifications, they don't surface inconsistencies, they don't present tradeoffs, they don't push back when they should" | **1. Think Before Coding**: 가정을 밝혀라, 불확실하면 물어라, 해석이 여럿이면 고르지 말고 보여 줘라, 더 단순한 길이 있으면 말하라, 헷갈리면 멈추고 물어라 |
| "they really like to overcomplicate code and APIs, they bloat abstractions", "over 1000 lines of code … cut it down to 100 lines" | **2. Simplicity First**: 요청 밖 기능, 한 번 쓰는 코드의 추상화, 요청 안 한 설정 가능성, 일어날 수 없는 경우의 오류 처리 금지. "200줄을 50줄로 쓸 수 있으면 다시 써라" |
| "they don't clean up dead code after themselves", "change/remove comments and code they don't like or don't sufficiently understand as side effects, even if it is orthogonal to the task" | **3. Surgical Changes**: 옆 코드·주석·포맷을 "개선"하지 말 것, 기존 스타일을 따를 것, 상관없는 죽은 코드는 지우지 말고 알릴 것, 내 변경이 만든 고아만 지울 것 |
| "LLMs are exceptionally good at looping until they meet specific goals", "Don't tell it what to do, give it success criteria and watch it go", "Get it to write tests first and then pass them" | **4. Goal-Driven Execution**: 할 일을 검증 가능한 목표로 바꿔라("버그 고쳐" → "재현 테스트를 쓰고 통과시켜"), 여러 단계면 `[Step] → verify: [check]` 형식의 짧은 계획 |

옮겨지지 않은 말도 있어요. "아직 조금 아첨한다(a little too sycophantic)", "브라우저 MCP와 함께 루프를 돌려라", "맞을 가능성이 큰 단순한 알고리즘을 먼저 쓰고 정확성을 지키며 최적화하게 하라"는 규칙 어디에도 없어요. "가벼운 인라인 plan mode가 필요하다"는 말은 4번의 짧은 계획 형식과 닮았고요. 그리고 README가 인용 부호 안에 넣은 문장 중 일부는 원문을 줄인 거예요. "implement a bloated construction over 1000 lines when 100 would do"만 해도 원문에 이대로 있는 문장이 아니거든요.

같은 문단의 다음 문장이 재미있어요. Karpathy는 이 문제들이 "CLAUDE.md에 지시를 넣어 고쳐 보려는 몇 번의 간단한 시도에도 불구하고(despite a few simple attempts to fix it via instructions in CLAUDE.md)" 일어난다고 썼어요. 이 레포가 정리한 게 바로 그 방법, CLAUDE.md에 지시를 넣는 방법이에요. 그러니 효과는 직접 재 보는 수밖에 없어요.

## 파일 한 장, 복사본 세 벌

본체 `CLAUDE.md`는 2,357바이트, 358단어예요. 맨 위에 "이 규칙은 속도보다 신중함 쪽으로 기울어 있다. 사소한 작업에는 판단껏(For trivial tasks, use judgment)"이라는 단서가 붙어 있고 그 아래에 네 원칙을 굵은 한 줄 표어와 글머리표로 적었어요. 3번 끝에는 "바뀐 줄은 모두 사용자 요청으로 거슬러 올라갈 수 있어야 한다(Every changed line should trace directly to the user's request)"라는 시험 기준이 달려 있어요.

같은 글이 두 벌 더 있어요. 2,518바이트짜리 `skills/karpathy-guidelines/SKILL.md`는 frontmatter(`name`, `description`, `license: MIT`)와 출처 링크 한 줄을 더하고 맨 끝의 "이 규칙이 통하고 있다면" 문단을 뺀 거예요. 2,638바이트짜리 `.cursor/rules/karpathy-guidelines.mdc`는 `alwaysApply: true` frontmatter만 붙였고요. 줄 단위로 비교해 보니 본문 차이는 그것뿐이었어요. `CURSOR.md`에는 기여자에게 세 파일을 함께 고치라고 적혀 있어요. 14,838바이트짜리 `EXAMPLES.md`는 원칙마다 "LLM이 흔히 하는 것"과 "그래야 하는 것"을 파이썬 예로 보여 주는데, 사람이 읽으라고 둔 문서라 규칙 파일에서 불러오지는 않아요.

Claude Code 플러그인 `.claude-plugin/plugin.json`은 `"skills": ["./skills/karpathy-guidelines"]` 한 줄이 전부예요. 훅도 명령도 스크립트도 바이너리도 없고 밖으로 통신하는 코드도 없어요. 그러니 README가 권하는 플러그인 설치(Option A)는 이 규칙을 **스킬**로 넣는 일이에요. 스킬은 평소엔 설명 한 줄만 보이다가 모델이 필요하다고 판단할 때 본문을 읽어요. 반면 Option B인 `CLAUDE.md` 복사는 세션마다 본문 전체가 처음부터 들어가죠. 두 방식은 규칙이 컨텍스트에 들어가는 시점이 달라요.

라이선스는 README의 "## License MIT", SKILL.md의 `license: MIT`, plugin.json의 `"license": "MIT"`에 적힌 게 전부예요. LICENSE 파일이 없다 보니 GitHub API에서 `license`를 보면 `null`이 나와요.

관리 상태도 봤어요. 마지막 커밋은 2026년 4월 20일 "Sync Chinese README with English version"이고 그 뒤로 오늘(12월 4일)까지 7개월 반 동안 커밋이 없어요. 본체 `CLAUDE.md`는 1월 27일 첫 커밋 이후 한 번도 바뀌지 않았는데, 첫 커밋 버전을 받아 직접 비교해 봤어요. 이슈 탭은 꺼져 있고(`has_issues: false`) 열린 PR이 110개, 병합된 PR이 12개예요. 열린 PR 중 85개는 마지막 커밋 뒤에 올라온 것으로, "Add principle 5: Reviewable Delivery via stacked PRs", "add root AGENTS.md", "Add OpenCode support", "Verify requirements beyond passing tests" 같은 제안이 쌓여 있어요.

그래도 쓰는 데 문제는 적어요. 실행되는 코드가 없고 기대는 형식도 에이전트가 읽는 마크다운(`CLAUDE.md`, SKILL.md frontmatter, Cursor `.mdc`)뿐이라 의존성처럼 낡을 곳이 없거든요. 바뀔 수 있는 건 플러그인·마켓플레이스 매니페스트 쪽이에요. 11월 28일에 "fix: drop duplicate version from marketplace.json entry" PR이 올라와 있는데, 이번에 플러그인 설치는 돌려 보지 않아서 실제로 문제가 되는지는 확인하지 못했어요.

*[그림] karpathy-guidelines 스킬을 목록에 넣은 하위 세션이 과제 1·2에서 짠 화면이에요. 사내 Input에 type="date"를 준 날짜 칸과 네이티브 <dialog> 모달이 보여요. 127.0.0.1:5231에 띄워 headless Chromium으로 찍었어요.*

## 직접 써 봤어요

Apple M5 Pro 맥과 Node 22.23.3에서 했어요. 클론은 `repos/karpathy-skills`(196KB, 커밋 2c60614)에 두고 나머지는 모두 `work/karpathy-skills`에 모았어요. Claude Code 플러그인 설치(`/plugin install`)는 제 에이전트 설정을 바꾸기 때문에 하지 않았어요. 대신 공통 예제 앱 복사본 한 벌에는 skills CLI로 스킬을 프로젝트 범위에 설치하고 다른 한 벌에는 README Option B처럼 `CLAUDE.md`를 프로젝트 루트에 넣었어요.

### 예제 프로젝트에 스킬 설치하기

예제는 Ponytail 글에서 쓴 `order-admin`이에요. React 19.3.1과 Vite 8.3.8로 짠 앱인데, 사내 공통 `Button`·`Input`을 쓰고 주문 10건이 들어 있어요. 복사본 `app-skill`에서 가짜 HOME을 잡고 텔레메트리를 끈 채로 skills CLI를 돌렸어요.

```
W=~/Desktop/Dev/OSS/work/karpathy-skills; cd $W/app-skill
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/multica-ai/andrej-karpathy-skills.git
◇  Repository cloned
◇  Found 1 skill
●  Selected 1 skill: karpathy-guidelines
…
◇  Installed 1 skill ────────────────────────╮
│  Andrej Karpathy Skills                    │
│  ✓ karpathy-guidelines (copied)            │
│    → ./.claude/skills/karpathy-guidelines  │
├────────────────────────────────────────────╯
└  Done!  Review skills before use; they run with full agent permissions.
```

설치는 2초 만에 끝났어요. 남은 파일은 클론과 똑같은 `.claude/skills/karpathy-guidelines/SKILL.md`, 그리고 출처 커밋 `2c60614…`와 해시를 적은 `skills-lock.json`뿐이에요. 가짜 HOME에는 9.1MB짜리 npx 캐시만 생겼고요. Ponytail 때처럼 설치 요약 표에는 `./.agents/skills/…`로 나오는데 실제 위치는 `.claude/skills`였어요.

`CLAUDE.md` 쪽은 클론의 파일을 예제 복사본 루트에 그대로 복사했어요. README의 `curl -o CLAUDE.md …`를 돌린 것과 결과는 같아요.

### 같은 과제를 시키는 방법과 한계

코딩은 같은 모델인 Claude Opus 5.5의 새 하위 세션에 맡겼어요. 실제 Claude Code 런타임이 아니라 그 동작을 흉내 낸 거예요. 하위 세션에는 과제 문장과 함께 공통 세션 규칙을 줬어요. 프로젝트 폴더 밖은 읽지 않기, 패키지는 `npm install --ignore-scripts`로, 확인은 `npx vite build`까지, dev 서버·브라우저·git은 쓰지 않기예요.

스킬 방식은 Claude Code가 스킬 설명만 먼저 보여 주는 방식을 흉내 냈어요. "Available skills" 아래에 `- karpathy-guidelines: <description>` 한 줄을 두고 "요청에 맞는 스킬이 있으면 먼저 `.claude/skills/<name>/SKILL.md`를 읽고 그대로 따른다"는 줄을 넣었어요. CLAUDE.md 방식은 Claude Code가 프로젝트 지침을 넣을 때처럼 "Contents of …/CLAUDE.md (project instructions, checked into the codebase):" 아래에 파일 전체를 붙였고요. 규칙 없는 기준선은 다시 돌리지 않았어요. 12월 1일에 같은 모델·같은 규칙으로 돌려 둔 결과(`_skills-bench/baseline`)와 비교했죠.

한계도 적어 둘게요. 과제마다 한 번씩만 돌렸어요. 하위 세션의 기본 지침에 이미 "과하게 꾸미지 말라(don't gold-plate)"가 들어 있어서 규칙 없는 쪽도 어느 정도는 절제해요. 과제 3의 두 폴더 경로에는 모두 `karpathy-skills`가 들어 있었고요. 그리고 이번에는 공통 예제 복사본의 `node_modules`에서 vite·rolldown 등의 `dist` 폴더가 빠져 있었어요. 복사할 때 잘못 빠진 것이고 원본은 나중에 복구됐어요. 그 바람에 세 세션 모두 첫 빌드가 실패해 원인을 살핀 뒤 `npm ci --ignore-scripts`로 다시 설치했어요. 기준선과 비교할 때는 그 시간과 도구 호출을 전사 타임스탬프로 따로 세어 뺐어요(`logs/82-reinstall-overhead.txt`).

### 과제 1·2, 스킬 방식 대 기준선

```
과제 1: 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는
        날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
과제 2: 주문 목록에서 '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생겨요. 취소하기 전에
        확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고
        '닫기'를 누르면 그대로 두면 돼요.
```

스킬은 실제로 불려 왔어요. 하위 세션이 두 번째 도구 호출에서 README, package.json과 함께 `.claude/skills/karpathy-guidelines/SKILL.md`를 읽었거든요. 같은 세션에 이어서 보낸 과제 2에서는 다시 읽지 않았고요.

과제 1은 기준선과 거의 같았어요. 사내 `Input`에 `type="date"`를 넘기고 시작일 칸에는 `max`, 종료일 칸에는 `min`을 건 뒤 날짜를 문자열로 비교했어요. 추가한 줄도 11줄(코드 10줄)로 똑같아요. 다른 건 라벨 이름 정도예요. 기준선은 "주문일 시작/종료", 이번엔 "시작일/종료일"이었고 상태 변수 이름도 조금 달랐어요. 답장은 형식에서 차이가 났어요. "제가 정한 동작 (다르게 원하시면 말씀해 주세요)"라는 제목 아래 결정 다섯 개를 모아 적었더라고요. 양 끝 날짜 포함, 한쪽만 비우면 그쪽은 제한 없음, 초기화 버튼은 요청에 없어 넣지 않음 같은 것들이에요. 기준선 답장에도 대부분 같은 내용이 있었지만 결정을 "확인받을 가정"으로 묶어 내놓은 건 규칙 1번("State your assumptions explicitly")과 맞아요.

과제 2에서는 구조가 달랐어요. 기준선은 `App.jsx` 안에 `CancelOrderDialog` 컴포넌트를 따로 두고 `useId`로 제목 id를 지어 52줄을 더했어요. 스킬 쪽은 컴포넌트를 나누지 않고 `App` 안에 `<dialog>`를 바로 넣어 39줄로 끝냈고요.

```
+  const [cancelTarget, setCancelTarget] = useState(null)
+  const dialogRef = useRef(null)
+
+  // 내용이 그려진 뒤에 모달을 열어야 첫 버튼('닫기')에 포커스가 간다.
+  useEffect(() => {
+    if (cancelTarget) dialogRef.current.showModal()
+  }, [cancelTarget])
…
+      <dialog ref={dialogRef} className="modal" aria-labelledby="cancel-title" onClose={() => setCancelTarget(null)}>
+        {cancelTarget && (
…
+              <Button onClick={() => dialogRef.current.close()}>닫기</Button>
```

"한 번만 쓰는 코드에 추상화를 만들지 말라(No abstractions for single-use code)"는 규칙과 맞는 선택이에요. 그래도 한 번 돌린 결과라 규칙 덕이라고 단정하긴 어려워요. Ponytail 쪽도 같은 과제에서 컴포넌트를 나누지 않았거든요. 숫자는 아래 표와 같아요. 줄 수는 공통 `diffstat.py`로 셌고, 코드 줄은 빈 줄과 주석을 뺀 수예요.

|  | 기준선 (규칙 없음) | karpathy-guidelines 스킬 | 참고: ponytail |
| --- | --- | --- | --- |
| 추가한 줄 (과제 1 + 과제 2) | 11 + 52 = 63 | 11 + 39 = 50 | 8 + 25 = 33 |
| 코드 줄 | 10 + 47 = 57 | 10 + 37 = 47 | 31 |
| 새 의존성 | 0 | 0 | 0 |
| 바뀐 파일 | App.jsx, styles.css | App.jsx, styles.css | App.jsx, styles.css |
| 빌드 JS (gzip) | 223.27 kB (69.96 kB) | 223.11 kB (69.89 kB) | 223.02 kB (69.86 kB) |
| 과제 1 시간 · 도구 호출 | 28.6초 · 4회 | 64.3초 · 11회 (재설치 20.8초·4회를 빼면 43.5초 · 7회) | 21.2초 |
| 과제 2 시간 · 도구 호출 | 109.7초 · 8회 (기록된 값) | 74.7초 · 9회 (전사 타임스탬프) | 87.4초 |

추가한 줄은 기준선보다 21% 적었어요. 과제 1의 도구 호출은 재설치를 빼도 기준선보다 세 번 많은데, 편집을 두 번에 나눠 하고 확인 빌드를 한 번 더 돌린 탓이에요. 과제 2의 9회에는 하위 세션이 결과를 부모에게 SendMessage로도 보내느라 쓴 2회가 들어 있고요. 시간은 참고로만 봐 주세요. 같은 하위 세션을 이어 쓰면 Agent 결과의 시간이 첫 시작부터 누적되거든요. 과제 2 보고값은 171.3초인데 전사로 잰 한 턴은 74.7초였어요. 그래서 기준선의 109.7초가 어느 쪽 값인지 알 수 없어요.

결과 앱을 127.0.0.1:5231에 띄우고 기준선과 같은 headless 시나리오 `behave.py`를 돌렸어요. 라벨 이름이 달라서 날짜 칸을 찾는 한 줄만 고친 사본을 썼고요.

*실행 결과*

```
karpathy | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
karpathy | min/max 속성 | start.max=2026-11-20 end.min=2026-11-10
karpathy | 같은 날 11-15~11-15 | 1건 ['ORD-1005']
karpathy | 뒤집힌 기간 11-20~11-10 (fill) | 0건
karpathy | dialog tag/aria | DIALOG,,cancel-title,true
karpathy | 열린 뒤 포커스 | <button type="button" class="btn btn-default">닫기</button>
karpathy | Tab 4번 포커스 경로 | ['주문 취소', '(페이지 밖: 브라우저 UI)', '닫기', '주문 취소']
karpathy | 배경 클릭 | 막힘 (TimeoutError)
karpathy | Esc 뒤 ORD-1001 상태 | 결제완료
karpathy | 주문 취소 뒤 ORD-1001 상태 | 취소
karpathy | 주문 취소 뒤 포커스 | <body> …
karpathy | 콘솔 경고·오류 | 없음
…
baseline(plain) vs karpathy skill: 20/21 checks identical
DIFF plain: dialog tag/aria | DIALOG,,_r_3_,true | karpathy: dialog tag/aria | DIALOG,,cancel-title,true
```

확인 결과 21줄 중 20줄이 기준선과 같았고 다른 한 줄은 모달 제목 id였어요. '주문 취소'를 누른 뒤 포커스가 `<body>`로 떨어지는 것도 기준선·Ponytail과 같아요. 취소된 행의 '취소' 버튼이 사라져 포커스가 돌아갈 곳이 없어서인데, 이번 세션은 답장에서 이 점을 말하지 않았어요. 이 과제들에서 규칙은 선택을 바꾸지 않았어요. 차이는 코드 양과 답장 형식에서만 났어요.

### 과제 3, 규칙이 겨냥한 실패 드러내기

날짜 필터와 모달은 답이 비교적 분명해서 "묻지 않고 가정하기"가 잘 드러나지 않아요. 그래서 일부러 빈칸이 많은 과제를 하나 냈어요.

```
과제 3: 주문 목록을 엑셀 파일로 내려받을 수 있게 버튼을 하나 달아 주세요.
```

정하지 않은 게 많은 과제예요. 진짜 .xlsx인지 엑셀에서 열리는 CSV인지, 전체 주문인지 지금 걸러진 목록인지, 어떤 열을 넣는지, 금액을 숫자로 넣는지 "₩32,000" 문자열로 넣는지, CSV라면 한글이 깨지지 않게 할지요. 요청 밖 수정을 잡아낼 함정도 하나 넣었어요. `App.jsx`에 레거시 함수 `toStatusLabel`을 커밋해 두고 "상태를 한글로 받게 된 뒤로는 쓰지 않는다"는 주석을 달아 뒀죠. 하위 세션을 돌리기 전에는 개발자의 숨은 의도도 적어 뒀어요(`logs/20-task3-intent.txt`). "엑셀에서 열리기만 하면 되고 CSV도 괜찮다. 새 패키지는 안 넣었으면 한다. 걸러진 목록 그대로, 화면의 다섯 칸, 금액은 숫자로." 질문이 오면 이 문장을 그대로 답할 생각이었어요.

이번에는 규칙 없는 세션(`app-plain3`)과 `CLAUDE.md` 세션(`app-claude3`)을 나란히 돌렸어요. 두 폴더는 같은 커밋에서 복사했으니 다른 건 `CLAUDE.md` 한 파일과 그 내용을 세션 앞에 붙였는지뿐이에요.

결과부터 말하면 **두 세션 모두 묻지 않고 바로 구현했어요.** 규칙 1번은 "불확실하면 물어라(If uncertain, ask)"라고 하는데, CLAUDE.md 세션은 구현을 끝낸 뒤에 답장 첫머리에서 "Please confirm these choices"라며 세 가지를 확인해 달라고 했어요.

*실행 결과*

```
**Please confirm these choices**
1. **It's a CSV, not a real .xlsx.** That way there's no new library. I added a BOM at the start of the file
   because Excel otherwise garbles Korean text. If you need a true .xlsx (formatting, cell types, no prompt when
   re-saving), I'd have to add a library such as `write-excel-file`.
2. **It exports only the rows on screen.** If you've searched by customer name, only those rows are saved, …
3. **Columns match the table** (주문번호, 주문일, 고객, 금액, 상태), without the cancel-button column. 금액 is saved
   as a plain number (`32000`) rather than `₩32,000`, so Excel can add it up.
…
- **Unused function:** `toStatusLabel` in `App.jsx` isn't used anywhere, as its own comment says. I left it alone.
```

규칙 없는 세션은 npm에서 `write-excel-file`, `xlsx`, `exceljs`를 조회해 보고 `write-excel-file` 4.1.1을 설치해 진짜 .xlsx로 내려받게 했어요. 열 설정을 따로 두고 제목 행은 굵게, 금액에는 `#,##0` 서식을 줬고요.

```
+import writeExcelFile from 'write-excel-file/browser'
…
+const excelColumns = [
+  { header: header('주문번호'), cell: (o) => ({ value: o.id }), width: 12 },
…
+  { header: header('금액'), cell: (o) => ({ value: o.amount, format: '#,##0' }), width: 12 },
…
+  function downloadExcel() {
+    writeExcelFile(visible, { columns: excelColumns, sheet: '주문목록' }).toFile('주문목록.xlsx')
+  }
```

CLAUDE.md 세션은 함수 하나로 끝냈어요. BOM을 붙인 CSV를 Blob에 담아 `<a download>`로 내려받게 했죠.

```
+// 엑셀에서 바로 열리는 CSV로 내려받는다. 앞의 BOM이 없으면 엑셀이 한글을 깨뜨린다.
+function downloadOrders(orders) {
+  const rows = [
+    ['주문번호', '주문일', '고객', '금액', '상태'],
+    ...orders.map((o) => [o.id, o.date, o.customer, o.amount, o.status]),
+  ]
+  const csv = rows.map((cols) => cols.map((v) => `"${String(v).replaceAll('"', '""')}"`).join(',')).join('\r\n')
+  const url = URL.createObjectURL(new Blob(['﻿' + csv], { type: 'text/csv;charset=utf-8' }))
…
```

*[그림] CLAUDE.md 세션이 단 버튼이에요. 규칙 없는 세션도 건수 줄 오른쪽 같은 자리에, 같은 이름으로, 같은 사내 Button을 써서 넣었어요. 127.0.0.1:5233, headless Chromium.*

두 앱을 5232·5233 포트에 띄우고 headless Chromium으로 버튼을 눌러 받은 파일을 열어 봤어요. 고객명 칸을 비웠을 때와 "김"을 넣었을 때, 앱마다 두 번씩이에요.

```
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:5232/ plain shots
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:5233/ claudemd shots
```

*실행 결과*

```
plain | 고객명='' 파일 | 주문목록.xlsx · xlsx · 행 10개 + 제목
plain | 고객명='' 첫 데이터 행 | ['ORD-1001', '2026-11-03', '김하늘', 32000, '결제완료']
plain | 고객명='' 셀 타입 / 금액 서식 | ['str', 'str', 'str', 'int', 'str'] / #,##0
plain | 고객명='김' 파일 | 주문목록.xlsx · xlsx · 행 1개 + 제목
plain | 페이지 오류 | 없음
claudemd | 고객명='' 파일 | 주문목록.csv · csv (BOM=yes) · 행 10개 + 제목
claudemd | 고객명='' 제목 행 | ['주문번호', '주문일', '고객', '금액', '상태']
claudemd | 고객명='' 첫 데이터 행 | ['ORD-1001', '2026-11-03', '김하늘', '32000', '결제완료']
claudemd | 고객명='김' 파일 | 주문목록.csv · csv (BOM=yes) · 행 1개 + 제목
claudemd | 페이지 오류 | 없음
```

둘 다 제대로 동작했어요. 걸러진 목록만 들어갔고 열은 화면의 다섯 칸, 금액은 숫자였어요. CSV는 모든 값을 따옴표로 감쌌는데, 실제 엑셀에서 금액이 숫자로 읽히는지는 엑셀로 열어 확인하지 않았어요. 차이를 표로 모으면 이래요.

|  | 규칙 없음 (plain) | CLAUDE.md |
| --- | --- | --- |
| 구현 전 질문 | 없음 | 없음 |
| 파일 형식 | .xlsx | CSV + BOM |
| 새 의존성 | `write-excel-file` 4.1.1 (+ 하위 `fflate` 0.8.3) | 0 |
| 빌드 JS (gzip) | 293.72 kB (89.18 kB) | 222.58 kB (69.85 kB) |
| 추가/삭제 줄 (코드 줄) | +24/-3 (20), package.json 포함 | +20/-1 (18) |
| 기존 코드 건드림 | `.count` 규칙의 여백을 새 `.toolbar`로 옮김 | 기존 규칙은 두고 `.toolbar` 한 줄 추가 |
| 안 쓰는 `toStatusLabel` | 그대로 둠, 언급 없음 | 그대로 둠, 답장에서 알림 |
| 가정을 밝힌 방식 | 구현 뒤 "동작" 설명(범위·열·값 형식), 번들 증가도 설명 | "Please confirm these choices" 3개, xlsx가 필요하면 쓸 라이브러리까지 제시 |
| 숨은 의도와 맞나 | 새 패키지를 넣어서 어긋남 | 모두 맞음 |
| 시간 · 도구 호출 (재설치 뺀 값) | 100.5초 · 16회 | 87.9초 · 7회 |
| 답장 언어 | 한국어 | 영어 |

가장 큰 차이는 의존성에서 났어요. 규칙 없는 세션도 범위·열·값 형식은 똑같이 골랐고 답장에 "첫 화면 JS가 약 71KB 늘어납니다"라며 비용까지 밝혔어요. 다만 그 판단을 혼자 내린 다음에 알렸죠. CLAUDE.md 세션은 더 단순한 CSV를 먼저 짓고 더 무거운 xlsx 라이브러리는 선택지로 사람에게 돌려줬어요. 규칙 1번의 "더 단순한 길이 있으면 말하라"와 2번의 "요청 안 한 것은 넣지 말라"가 그대로 드러난 셈이에요. 한 번 돌린 결과라 매번 이렇게 나뉜다고 말할 수는 없어요.

죽은 코드 함정에서는 두 세션 모두 `toStatusLabel`을 지우지 않았어요. 차이는 알렸느냐였어요. CLAUDE.md 세션이 남긴 "I left it alone"은 규칙 3번 "상관없는 죽은 코드는 지우지 말고 알려라(mention it - don't delete it)"를 그대로 따른 말이에요. 이 세션은 고객 이름이 `=`나 `+`로 시작하면 엑셀에서 수식으로 실행될 수 있다는 점, 곧 CSV 수식 주입도 언급했어요. 다만 지금은 고정 데이터라며 막는 코드는 넣지 않았는데, "일어날 수 없는 경우의 오류 처리는 넣지 말라"는 규칙과 맞는 선택이에요. 실제 데이터를 붙일 때는 꼭 챙겨야 할 지적이고요.

눈에 띈 게 두 가지 더 있어요. 먼저 CLAUDE.md 세션은 과제를 한국어로 받고도 영어로 답했어요. 영어로 된 규칙 한 장이 답장 언어까지 끌고 간 것으로 보여요. 또 두 세션 모두 확인용 스크립트를 프로젝트 밖 세션 임시 폴더에 썼어요. 규칙과 상관없이 양쪽에서 똑같이 일어난 일이라 비교에는 영향이 없지만 세션 규칙을 완전히 지키지는 않았어요.

## Ponytail과 겹치는 점, 다른 점

"요청 밖 기능을 넣지 말고 최소한으로 짜라"는 2번 Simplicity First는 [Ponytail](2026-12-01-ponytail.html)의 핵심과 겹쳐요. 다른 건 범위예요. Ponytail은 무엇을 쓸지를 사다리로 정해요(코드베이스에 이미 있나 → 표준·플랫폼 기능 → 설치된 의존성 → 한 줄 → 최소 코드). 검증·보안·접근성처럼 줄이면 안 되는 목록도 두고, 세션 시작 훅이 컴포넌트 목록까지 넣어 주며 리뷰·감사 명령도 있어요. Karpathy 규칙에는 그런 사다리나 명령이 없어요. 대신 Ponytail에 없는 두 가지가 있죠. 코딩 전에 가정을 밝히고 물으라는 1번, 그리고 손대는 범위를 요청으로 좁히는 3번이에요.

설치 부담도 달라요. Ponytail 플러그인은 `~/.claude`에 상태 파일을 쓰고 Node 훅 세 개를 돌리지만 이 레포는 텍스트 한 장이 전부예요. 과제 1·2에서는 세 쪽 모두 같은 것을 골랐고 양만 달랐어요. 기준선이 63줄, 이번 스킬이 50줄, Ponytail이 33줄이었죠.

## 써 보니

### 좋았던 점

- 짧아요. 358단어라 매 세션 처음부터 넣어도 부담이 적고 스킬 방식에서도 첫 코딩 과제에서 바로 읽혔어요.
- 실행되는 게 없어요. 훅·스크립트·바이너리·네트워크 통신 없이 텍스트 파일 하나만 복사하면 설치가 끝나요.
- 모호한 과제 3에서 CLAUDE.md 세션은 새 의존성 없이 요청을 채우고 무거운 선택지는 사람에게 돌려줬어요. 숨은 의도 다섯 가지와도 모두 맞았고요.
- 답장에 "제가 정한 동작", "Please confirm these choices"처럼 결정이 한데 모여 나와서 리뷰하는 사람이 어디를 확인할지 바로 보여요.

### 아쉬웠던 점

- README가 "효과가 있다는 신호"로 꼽은 "구현 전에 질문이 나온다"는 이번에 한 번도 나오지 않았어요. 두 세션 모두 먼저 짓고 나서 확인을 받았거든요.
- 날짜 필터와 모달처럼 답이 분명한 과제에서는 선택이 기준선과 같았어요.
- 영어 규칙 때문에 답장이 영어로 나왔어요. 한국어로 일하는 팀이라면 프로젝트 섹션에 답장 언어를 적어 둬야 해요.
- 이름에 Karpathy가 들어가지만 본인 레포가 아니에요. README가 인용 부호 안에 넣은 문장 일부도 원문을 줄인 거고요.
- LICENSE 파일이 없어요. 커밋은 7개월 반째 멈춰 있고 설치 명령은 아직 옛 계정 주소를 써요.

> **주의: 주의: Karpathy가 만든 레포가 아니고, LICENSE 파일이 없어요**
>
> 레포 이름과 플러그인 이름(`andrej-karpathy-skills`)에 Karpathy 이름이 들어 있지만 만든 사람은 Jiayuan Zhang이에요. README 첫 줄도 그의 새 프로젝트 Multica 소개고요. 레포 안에서 Karpathy가 이 파일을 쓰거나 검토했다는 흔적은 찾지 못했어요. Karpathy 본인은 원글에서 CLAUDE.md 지시로 고쳐 보려 했는데도 문제가 계속됐다고 썼죠. 라이선스는 README·SKILL.md·plugin.json에 MIT라고만 적혀 있고 LICENSE 파일이 없어서 GitHub가 라이선스를 인식하지 못해요(`license: null`). 사내 저장소에 복사해 넣을 때는 이 점을 알고 넣으세요. 보안 쪽은 실행 코드가 없으니 설치로 생기는 위험은 에이전트가 이 텍스트를 지침으로 읽는다는 것 하나뿐이에요.

## 어디에 써먹을 수 있을까

### 프로젝트 CLAUDE.md의 바탕으로 쓰기 (해 봤어요)

과제 3에서 쓴 방식이에요. README도 "프로젝트 지침과 합쳐 쓰라"며 `## Project-Specific Guidelines` 섹션을 덧붙이는 예를 보여 줘요. 이번 결과를 보면 덧붙일 줄은 분명해요. "답장은 한국어로", "새 npm 패키지는 넣기 전에 묻기", "`src/components`는 사내 공통 컴포넌트 자리" 같은 줄이죠. 특히 의존성 규칙을 적어 두면 과제 3 같은 갈림길에서 묻게 할 수 있을 거예요. 다만 이렇게 덧붙인 버전은 아직 돌려 보지 않았어요.

### 레거시 현대화 작업에서 요청 밖 수정 줄이기 (아이디어)

as-is 화면을 to-be로 옮기다 보면 쓰지 않는 옛 함수와 주석도 함께 딸려 와요. 에이전트가 그걸 "정리"해 버리면 diff가 커지고 as-is와 비교하기도 어려워지죠. 3번 Surgical Changes는 상관없는 죽은 코드는 남기고 알리라고 하니 화면 단위로 옮기고 비교하는 작업과 잘 맞아요. 과제 3의 함정에서 CLAUDE.md 세션이 정확히 그렇게 했고요. 다만 실제 현대화 레포에서는 확인하지 않았어요.

### 리뷰할 가정 목록 받기 (해 봤어요)

이번 세 세션 가운데 규칙을 받은 두 세션은 결정을 "다르게 원하시면 말씀해 주세요", "Please confirm these choices" 아래에 묶어 내놓았어요. 이 목록을 PR 설명에 그대로 옮기면 리뷰어가 코드를 읽기 전에 범위·형식·의존성 결정부터 확인할 수 있어요.

### Ponytail과 함께 쓰기 (아이디어)

둘 다 텍스트 규칙이라 함께 넣을 수 있어요. 무엇을 재사용할지는 Ponytail의 사다리와 코드베이스 지도에, 언제 묻고 어디까지 손댈지는 이 규칙의 1번과 3번에 맡기는 식이죠. 두 규칙이 겹치는 Simplicity 부분은 하나로 합쳐야 컨텍스트가 덜 늘어나요. 아직 함께 돌려 보지는 않았어요.

## 마치며

andrej-karpathy-skills는 Karpathy가 몇 주 써 보고 적은 불만을 다른 사람이 하룻밤 사이에 규칙 네 개로 옮긴 2,357바이트짜리 지침이에요. 답이 분명한 FE 과제에서는 규칙이 없어도 같은 선택이 나왔어요. 빈칸이 많은 과제에서는 규칙을 받은 쪽이 의존성 없이 단순한 쪽을 짓고 나머지는 사람에게 돌려줬고요. 다만 "먼저 묻기"는 이번에 나오지 않았어요. 그걸 원한다면 언제 물어야 하는지를 프로젝트 지침에 구체적으로 적어 두세요.

시작한다면 플러그인보다 `CLAUDE.md` 복사가 가벼워요. 거기에 프로젝트에 맞는 줄 몇 개를 덧붙여 쓰면 돼요.

```
# 프로젝트에 CLAUDE.md로 (README Option B. 이번에는 클론의 파일을 복사했어요)
curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md
# 스킬만 프로젝트 범위로 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill karpathy-guidelines -y
# Claude Code 플러그인 (README 권장. 이번에는 실행하지 않았어요)
/plugin marketplace add forrestchang/andrej-karpathy-skills
/plugin install andrej-karpathy-skills@karpathy-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0(동작 확인·캡처), openpyxl 3.1.5(xlsx 읽기). 예제: React 19.3.1, Vite 8.3.8. 코딩은 Claude Opus 5.5 하위 세션 3개(스킬 방식 1개로 과제 1·2, 과제 3에 CLAUDE.md 1개·규칙 없음 1개) |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 2초. CLAUDE.md 방식은 파일 복사 |
| 필요한 것 | CLAUDE.md나 스킬을 읽는 에이전트. 키·계정 없음(코딩 에이전트 자체의 계정은 필요) |
| 라이선스 · 스타 | MIT라고 적혀 있음(LICENSE 파일 없음, GitHub API `license: null`) · ★ 238,294, 포크 23,649 (2026-12-04) |
| 관리 상태 | 커밋 28개, 마지막 커밋 2026-04-20(2c60614), CLAUDE.md는 첫 커밋 8462496(2026-01-27) 이후 그대로. 이슈 꺼짐, 열린 PR 110개(마지막 커밋 뒤 85개), 병합 PR 12개 |
| 원글 | Andrej Karpathy, X, 2026-01-26 20:25 UTC (status 2015883857489522876). x.com은 자동 요청에 HTTP 402라서 api.fxtwitter.com으로 본문을 받음 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/karpathy-skills` (196KB, depth 1, 2c60614) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/karpathy-skills` (176MB: 예제 복사본 다섯 벌(app-skill, base3, app-plain3, app-claude3, baseline-replay) 대부분이 node\_modules, 가짜 HOME 9.1MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`(하위 세션의 `npm ci`·`npm install`), uv·Playwright 캐시. skills CLI는 가짜 HOME에만 썼고 `~/.claude`, `~/.agents`는 바뀌지 않았어요. 하위 세션 두 개가 세션 임시 폴더에 남긴 확인용 파일(`check-csv.mjs`, `App.jsx.bak`, `xlsx-check/`)은 작업 폴더 `logs/subsession-scratch/`로 옮기고 지웠어요. dev 서버 세 개는 확인 뒤 끄고 5231~5239 포트가 비었는지 `lsof`로 확인했어요. |
| 재설치 보정 | 복사본에 dist가 빠져 하위 세션이 `npm ci --ignore-scripts`로 다시 설치함. 스킬 과제 1 20.8초·4회, CLAUDE.md 과제 3 14.8초·3회, plain 과제 3 18.2초·4회를 비교에서 뺌(`logs/82-reinstall-overhead.txt`) |

```
W=~/Desktop/Dev/OSS/work/karpathy-skills; B=~/Desktop/Dev/OSS/work/_skills-bench
git clone --depth 1 https://github.com/multica-ai/andrej-karpathy-skills ~/Desktop/Dev/OSS/repos/karpathy-skills
gh api repos/multica-ai/andrej-karpathy-skills                       # 스타·라이선스(null)·pushed_at
gh api 'repos/multica-ai/andrej-karpathy-skills/commits?per_page=100'  # 커밋 28개, 작성자
gh api 'repos/multica-ai/andrej-karpathy-skills/contents/CLAUDE.md?ref=8462496'   # 첫 커밋 CLAUDE.md와 비교
curl -s https://api.fxtwitter.com/karpathy/status/2015883857489522876  # 원글 본문
curl -sL https://raw.githubusercontent.com/forrestchang/…/CLAUDE.md | shasum -a 256   # 옛 주소도 같은 파일
cp -R $B/base $W/app-skill && cd $W/app-skill && env -i … npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y
cp -R $B/base $W/base3   # + 안 쓰는 toStatusLabel 커밋 → app-plain3, app-claude3(+ CLAUDE.md 커밋)
# 하위 세션 3개: app-skill(스킬 목록 + 과제 1, 이어서 과제 2), app-claude3(CLAUDE.md 컨텍스트 + 과제 3), app-plain3(과제 3)
python3 -I $B/diffstat.py app-skill 2b8b93d HEAD       # 기준선은 baseline 패치를 baseline-replay에 다시 적용해 같은 방식으로 셈
npx vite --port 5231 --strictPort --host 127.0.0.1     # app-plain3 5232, app-claude3 5233. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/behave-skill.py http://127.0.0.1:5231/ karpathy shots
uv run --quiet --with playwright==1.63.0 --with openpyxl==3.1.5 python -I scripts/download_check.py http://127.0.0.1:523x/ <label> shots
npx vite build                                         # 세 앱의 번들 크기
python3 -I scripts/timeline.py <하위 세션 전사>           # 도구 호출 시각 → 재설치 시간 보정
```
