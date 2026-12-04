---
name: 2026-12-04-superpowers
description: "원문 글: Superpowers, 필터 하나에 테스트 9개. Superpowers는 스킬 15개와 부트스트랩을 묶은 개발 방법론이에요. 스킬은 코딩 에이전트가 코드를 짜기 전에 먼저 묻고 계획을 쓰게 해요. 테스트는 먼저 실패시킨 뒤 구현하게 하고 증거를 본 뒤에야 끝났다고 말하게 하죠. 세션마다 그 규칙을 넣어 주는 일은 부트스트랩이 맡아요."
metadata:
  type: "article"
  title: "Superpowers, 필터 하나에 테스트 9개"
  date: "2026-12-04"
  repo: "obra/superpowers"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "서브에이전트", "플랜 리뷰"]
  reading_minutes: 23
  byline: "github.com/obra/superpowers 읽는 데 23분 v7.0.2 · 소스 22f0b46"
  human_page: "../../site/2026-12-04-superpowers.html"
---

# Superpowers, 필터 하나에 테스트 9개

Superpowers는 스킬 15개와 부트스트랩을 묶은 개발 방법론이에요. 스킬은 코딩 에이전트가 코드를 짜기 전에 먼저 묻고 계획을 쓰게 해요. 테스트는 먼저 실패시킨 뒤 구현하게 하고 증거를 본 뒤에야 끝났다고 말하게 하죠. 세션마다 그 규칙을 넣어 주는 일은 부트스트랩이 맡아요.

## 요약

Superpowers는 코딩 에이전트가 먼저 묻고, 계획을 쓰고, 테스트를 실패시킨 뒤에 구현하게 하는 스킬 15개와 부트스트랩 묶음이에요. 같은 날짜 필터 과제를 시켜 보니 화면은 기준선과 거의 같았는데 과정이 완전히 달랐고 시간은 20배 넘게 걸렸어요(1회, 실제 플러그인이 아니라 훅 출력을 붙인 흉내).

**판정: 조건부로 추천해요** 요구가 흐리거나 여러 단계로 나뉘는 기능, 다시 생기면 곤란한 버그라면 비용이 아깝지 않을 거예요. 작고 분명한 수정에는 과해요. 가볍게 시작하려면 brainstorming과 systematic-debugging부터 써 보세요.

### Superpowers가 정해 주는 순서

1. **brainstorming**: 무엇을 왜 원하는지 묻고 설계 문서를 승인받아요.
2. **writing-plans**: 2~5분짜리 작업으로 쪼갠 계획을 써요.
3. **계획 실행**: `subagent-driven-development`나 `executing-plans` 중 하나로 진행해요.
4. **test-driven-development**: 실패하는 테스트를 먼저 쓰고 실패를 본 뒤 통과시켜요.
5. **리뷰와 마무리**: 리뷰어 하위 에이전트를 거친 뒤 merge / PR / 그대로 두기 중 골라요.

### 왜 들여다봤나요

에이전트에게 기능을 맡기면 대개 바로 코드부터 짜죠. 요청이 분명할 때는 그게 빠르고 좋아요. 그런데 요청이 조금만 흐려도 자기가 짐작한 대로 만들고는 테스트 없이 "빌드 통과했습니다"로 끝내곤 해요.

Superpowers는 이걸 코드 양이 아니라 일하는 순서로 고치겠다는 스킬 묶음이에요. 별이 2026-12-04 기준 332,245개고 라이선스는 MIT예요. 같은 예제 앱과 같은 과제로 Ponytail을 비교한 적이 있어서, 이번에도 같은 조건에서 스킬을 넣으면 에이전트가 실제로 어떻게 달라지는지 보고 싶었어요.

**그냥 맡기면**

- 바로 코드부터 짜요
- 요청이 흐리면 짐작한 대로 만들어요
- 테스트 없이 빌드 통과로 끝내요

**Superpowers를 넣으면**

- 코드 전에 용도를 묻고 설계를 승인받아요
- 테스트를 먼저 실패시킨 뒤 구현해요
- 증거를 본 뒤에야 끝났다고 말해요

### 스킬 15개와 부트스트랩 한 장

레포의 본체는 `skills/` 아래 SKILL.md 15개예요. 문장이 꽤 단호한 편이고, 스킬마다 "이런 생각이 들면 멈춰라" 표가 붙어 있어요. "너무 간단해서 테스트할 필요 없다" 같은 핑계와 그 반박을 미리 적어 둔 거죠.

이 스킬들을 실제로 부르게 만드는 건 부트스트랩이에요. 세션을 시작할 때 3,192바이트짜리 `using-superpowers` 본문을 통째로 넣는데, 그 안에 "스킬이 1%라도 맞을 것 같으면 반드시 불러라"라는 규칙이 들어 있어요. 넣는 방법은 에이전트마다 달라요.

1. **셸 훅**: Claude Code, Cursor, Copilot CLI. `hooks/session-start` 하나가 JSON을 내요.
2. **플러그인 코드**: OpenCode, Pi, Hermes. 메시지 배열에 부트스트랩을 끼워 넣어요.
3. **지침 파일**: Gemini CLI. 확장의 `GEMINI.md`가 스킬 본문을 포함해요.
4. **설명문**: Antigravity, Kimi Code. `using-superpowers`의 설명이 대화 시작 때 읽히게 해요.
5. **없음**: Codex. 훅을 일부러 막고 자체 스킬 탐색에 맡겨요.

### 설치해 보고 훅이 뭘 하는지 봤어요

플러그인 설치는 제 에이전트 설정을 바꾸니 하지 않았어요. 대신 공통 예제 복사본에 skills CLI로 스킬만 넣었고, 훅은 가짜 HOME에서 직접 실행해 출력을 받았죠. 루트 `package.json`에는 설치 스크립트도 의존성도 없었어요.

훅은 가벼웠어요. SKILL.md 한 장을 읽어 JSON으로 출력할 뿐이고, 실행 전후로 가짜 HOME과 프로젝트의 파일 목록을 비교해도 새 파일이 없더라고요. 다만 skills CLI는 스킬 파일만 복사해서 이렇게만 설치하면 부트스트랩이 빠져요. Superpowers가 플러그인 설치를 권하는 것도 그래서예요.

- 2.3 초: skills CLI로 15개 설치
- 80 개: `.claude/skills/`에 생긴 파일(604KB)
- 3,417 바이트: 훅이 넣는 컨텍스트
- 0.011~0.023 초: 훅 실행 시간

### 과제를 주니 코드보다 질문이 먼저 왔어요

주문 조회 화면에 주문일 기간 필터를 넣어 달라는 과제를 줬어요. 기준선 세션은 질문 없이 바로 짰는데, Superpowers 세션은 `brainstorming`을 읽고 52.1초 만에 "관리자분들이 이 기간 필터로 주로 어떤 일을 하시려는 건가요?"라고 되물었어요. 답을 주자 이해한 동작을 글자 스케치로 정리하고 "이번에 하지 않는 것"까지 적어 왔고요.

그다음에도 코드가 아니라 문서였어요. 설계 54줄과 계획 87줄을 쓰고 진행 방식을 고르게 한 뒤에야 구현에 들어갔거든요. 구현 턴에서는 `node:test` 테스트 9개를 먼저 실패시켰고, 끝에 Opus 리뷰어를 한 번 띄웠어요.

git을 못 쓰는 세션 규칙은 멈추지 않고 "판정(Ruling)"으로 처리해 원장에 적었어요. 마지막 답장은 "아직 아무도 눈으로 보지 않았습니다"라고 확인하지 못한 것을 먼저 밝혔고요.

*[그림] 왼쪽이 스킬 없는 기준선, 오른쪽이 Superpowers 결과예요. 거르는 동작은 같고 오른쪽에만 세션이 제안한 '기간 지우기' 버튼이 있어요.*

### 숫자로 보면 비쌌어요

headless로 동작을 확인해 보니 날짜 부분 7줄이 기준선과 글자까지 같았어요. 화면 결과는 사실상 같은데 시간은 23.6배, 도구 호출은 8.8배가 든 셈이에요. 토큰은 세션 보고값만으로 2.7배인데 리뷰어까지 더하면 4배가 넘어요.

대신 얻은 것도 있죠. 질문으로 드러난 용도, 범위를 적은 문서, 다섯 가지 경계 입력을 덮는 테스트, 리뷰 한 번이에요. 리뷰어의 지적 하나는 고치기 전 버전을 복원해 직접 확인해 봤는데 절반만 맞았어요. 리뷰가 "Yes"여도 화면 동작은 따로 확인해야 해요.

- 28.6 → 673.7 초: 작업 시간, 기준선 → Superpowers (1회)
- 4 → 35 회: 도구 호출, 리뷰어 12회 별도 (1회)
- 49,014 → 132,924 토큰: 하위 세션 보고값, 리뷰어 87,969 별도 (1회)
- 11 → 42 줄: 제품 코드 추가 줄 (1회)

### 버그 수정에서는 남긴 것이 달랐어요

`systematic-debugging`을 보려고 버그를 하나 심었어요. 고객명으로 거른 뒤에만 엉뚱한 주문이 취소되는 버그예요. 제보에는 "버튼을 빨리 두 번 누르면 그런 건가"라는 틀린 짐작을 일부러 넣었고요.

스킬 없는 세션과 Superpowers 세션 모두 더블클릭 가설을 버리고 진짜 원인을 찾았어요. 다른 건 남긴 것이에요. Superpowers 쪽만 버그 있는 코드에서 실패하는 걸 확인한 회귀 테스트를 남겼거든요. 제가 따로 돌려 보니 그 테스트는 버그 코드에서 실패했고 스킬 없는 세션이 고친 코드에서도 통과했어요.

**스킬 없음**

- 53.0초 / 도구 호출 7 / 50,093토큰
- `App.jsx` +8/-4, 상태 검사까지 추가
- 남은 테스트 없음, 새 의존성 0

**Superpowers**

- 135.7초 / 도구 호출 19 / 75,233토큰
- `App.jsx` +4/-4, 원래 코드로 복귀
- `src/App.test.jsx` 62줄, vitest·jsdom 추가

### 비주얼 컴패니언은 로고를 밖에서 불러와요

브레인스토밍 중 화면 시안이 필요하면 에이전트가 따로 묻고, 승낙하면 로컬 서버를 띄워 HTML 조각을 보여 줘요. 이번 과제 세션은 브라우저가 금지라 제가 직접 5221 포트에 띄워 봤어요. 서버는 127.0.0.1에만 열리고 URL의 64자리 키가 없으면 403을 줘요.

기본 상태에서는 화면 머리의 로고를 `primeradiant.com`에서 버전을 붙여 불러와요. `DISABLE_TELEMETRY=1`로 다시 띄우니 로고 대신 글자가 나왔고 바깥 요청은 0건이었어요.

*[그림] 제가 쓴 시안 조각을 비주얼 컴패니언에 띄운 화면이에요(텔레메트리를 끈 상태). B를 누르자 서버에 클릭 기록이 남았어요.*

### 써 보니

**된 것**

- 첫 질문이 선택지 나열이 아니라 "무엇에 쓰려는지"였어요
- 설계 문서의 "하지 않는 것"과 계획의 "Review Focus"가 쓸 만했어요
- 버그는 원인만 고치고 실패를 확인한 회귀 테스트를 남겼어요
- 완료 보고가 확인한 것과 못 한 것을 나눠 적었어요
- 훅은 파일 하나를 읽어 출력할 뿐 홈 폴더에 아무것도 쓰지 않았어요

**안 된 것 · 아쉬운 것**

- 같은 날짜 필터에 작업 시간 23.6배, 토큰 4배 이상이 들었어요
- 요청이 분명한 작은 일에도 질문으로 시작해 한 턴이 더 들어요
- git을 못 쓰는 환경에서는 도우미 스크립트를 쓰지 못해요
- 화면 연결부와 리뷰 뒤 고친 버튼 동작은 테스트 없이 들어갔어요
- 리뷰어의 브라우저 동작 추론은 절반만 맞았어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 테스트 없이 빨리 끝나는 에이전트 코드가 불안한 팀
- 요구가 흐린 화면 요청을 맡기기 전에 한 번 따져 보고 싶을 때
- 버그 제보에 회귀 테스트까지 받고 싶고 이미 테스트 환경이 있는 레포

**이럴 땐 글쎄요**

- 요청이 분명한 작은 수정이 대부분일 때
- 시간과 토큰을 몇 배로 쓰기 어려울 때
- git 워크트리와 커밋을 쓸 수 없는 환경

### 어디에 써먹을 수 있을까

- **요구가 흐린 화면 요청을 받기 전에 따져 볼 때** [해 봤어요]: brainstorming이 "왜 필요한지"를 먼저 묻고 하지 않을 것을 적은 짧은 설계로 끝나요. 범위 다툼이 줄 것 같다는 건 짐작이에요.
- **버그 제보에 회귀 테스트까지 받고 싶을 때** [해 봤어요]: systematic-debugging은 제보자의 틀린 짐작에 끌려가지 않고 실패하는 테스트부터 만들었어요. 테스트 환경이 있는 레포에 더 잘 맞아요.
- **오래된 화면 이관을 작업 단위로 쪼갤 때** [아이디어]: 원래 동작을 설계 문서로 적고 화면 단위 작업과 리뷰어를 붙이면 이관 기록이 남아요. 작은 화면 하나만 해 봤고 큰 이관의 비용은 몰라요.
- **verification-before-completion만 규칙으로 둘 때** [아이디어]: "확인 명령을 이번 답에서 돌리지 않았으면 통과했다고 말하지 않는다"는 규칙을 `AGENTS.md`에 한 장만 넣는 방식이에요.
- **팀 스킬을 만들 때 writing-skills를 따라 할 때** [아이디어]: 스킬 없이 에이전트가 어떻게 어기는지 먼저 보고 그 핑계를 막는 문장을 쓰는 식이에요. 스킬 있이·없이 비교와 같은 발상이에요.

### 설치 전에 알아 둘 것

- [중간] 비주얼 컴패니언은 기본으로 `primeradiant.com`에서 버전이 붙은 로고를 불러와 사용 버전을 알려요. `SUPERPOWERS_DISABLE_TELEMETRY`나 `DISABLE_TELEMETRY`를 켜면 꺼져요(직접 확인).
- [중간] `diagnosing-superpowers`는 세션 기록을 읽어 `~/.superpowers/`에 보고서를 쓰고, 승인하면 GitHub에 이슈를 열 수 있어요(문서로 확인).
- [낮음] 시안과 접속 키가 프로젝트 `.superpowers/brainstorm/`에 남으니 `.gitignore`에 `.superpowers/`를 넣으세요.
- [낮음] 스킬은 에이전트 권한 그대로 돌고, 계획 실행 중에는 사람에게 묻지 않고 판정을 내리며 진행하도록 쓰여 있어요.

### 바로 시작하려면

skills CLI로만 넣으면 부트스트랩이 빠져요. 방법론 전체는 플러그인으로 넣어야 제대로 돌아요.

```
# Claude Code 플러그인 (훅으로 매 세션 부트스트랩. 이번에는 실행하지 않았어요)
/plugin install superpowers@claude-plugins-official
# 스킬만 프로젝트 범위로 (부트스트랩 없음, 텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
# 비주얼 컴패니언 텔레메트리 끄기
export SUPERPOWERS_DISABLE_TELEMETRY=1
```

## 세 줄 요약

- Superpowers(MIT, 별 332,245개)는 스킬 15개로 된 묶음이에요. brainstorming → writing-plans → executing-plans 또는 subagent-driven-development로 이어지는 흐름 안에서 TDD·체계적 디버깅·완료 전 검증·코드 리뷰를 강제해요. 매 세션 "스킬이 1%라도 맞을 것 같으면 반드시 쓰라"는 `using-superpowers` 본문을 넣는데, 넣는 길은 에이전트마다 달라요. Claude Code·Cursor는 SessionStart 훅, OpenCode·Pi·Hermes는 플러그인 코드, Gemini는 `GEMINI.md`를 써요. Codex만 훅 없이 자체 스킬 탐색에 맡기고요.
- 공통 React 주문 화면에 날짜 필터 과제를 줘 봤어요. 스킬 없는 기준선은 질문 없이 28.6초 만에 11줄을 짰어요. Superpowers 세션은 용도부터 물었고 설계 54줄·계획 87줄을 쓴 다음 테스트 9개를 먼저 실패시키고 나서 구현했어요. Opus 리뷰어까지 한 번 거치니 작업 시간 673.7초에 제품 코드 42줄과 테스트 55줄이 나왔더라고요. headless 동작 확인은 같았고 화면 차이는 세션이 제안한 '기간 지우기' 버튼 하나예요. 일부러 넣은 취소 버그는 두 쪽 모두 원인을 찾았는데, 실패를 먼저 확인한 회귀 테스트는 Superpowers 쪽만 남겼어요.
- 테스트 없이 빨리 끝나는 에이전트 코드가 불안한 팀, 요구가 흐린 기능을 맡기기 전에 한 번 따져 보고 싶은 팀에 맞아요. 대신 작은 수정에는 시간과 토큰이 몇 배로 들어요. 훅은 파일을 쓰지도 밖으로 통신하지도 않았어요. 다만 브레인스토밍의 비주얼 컴패니언 화면은 기본으로 primeradiant.com에서 버전이 붙은 로고를 불러와요.

에이전트에게 기능을 맡기면 대개 바로 코드부터 짜죠. 요청이 분명할 때는 그게 빠르고 좋아요. 그런데 요청이 조금만 흐려도 에이전트는 자기가 짐작한 대로 만들고는 테스트 없이 "빌드 통과했습니다"로 끝내곤 해요. 레거시 화면을 새 스택으로 옮기는 일처럼 "원래 어떻게 동작했나"가 중요한 작업이라면 이 짐작이 곧 비용이 되고요.

Superpowers는 이걸 코드 양이 아니라 일하는 순서로 고치겠다는 스킬 묶음이에요. README는 "코딩 에이전트를 위한 완전한 소프트웨어 개발 방법론"이라고 소개해요. 별도 33만 개가 넘는데, 2026-12-04 기준으로 332,245개였어요. 같은 예제 앱과 같은 과제로 [Ponytail](2026-12-01-ponytail.html)을 비교한 적이 있거든요. 그래서 이번에도 같은 조건에서 "스킬을 넣으면 에이전트가 실제로 어떻게 달라지나"를 보고 싶었어요.

결과부터 말하면 화면은 거의 같았는데 과정이 완전히 달랐어요. 질문, 문서, 테스트, 리뷰가 붙은 만큼 시간도 20배 넘게 걸렸고요.

## 스킬 15개와 "반드시 쓰라"는 부트스트랩 한 장

레포의 본체는 `skills/` 아래 SKILL.md 15개와 그 옆 보조 파일이에요. SKILL.md만 합치면 143,103바이트예요. README가 정리한 기본 흐름은 이래요.

| 순서 | 스킬 | 하는 일 |
| --- | --- | --- |
| 1 | `brainstorming` | 만들기 전에 무엇을 왜 원하는지 묻고, 이해한 것을 되돌려 말하고, 접근 방법을 고르게 한 뒤 설계 문서를 승인받는다 |
| 2 | `using-git-worktrees` | 설계가 승인되면 동의를 받고 격리된 워크트리·브랜치를 만든다 |
| 3 | `writing-plans` | 2~5분짜리 작업으로 쪼갠 계획을 쓴다. 파일 경로, 시그니처, 테스트, 확인 명령까지 |
| 4 | `subagent-driven-development` / `executing-plans` | 작업마다 새 하위 에이전트와 리뷰어를 쓰거나(가장 꼼꼼), 지금 세션이 직접 구현하고 끝에 리뷰어 한 번(가장 쌈) |
| 5 | `test-driven-development` | 실패하는 테스트를 먼저 쓰고 실패를 본 뒤 최소 코드로 통과시킨다 |
| 6 | `requesting-code-review` | 작업 사이에 리뷰어 하위 에이전트를 띄워 계획 대비 문제를 심각도별로 받는다 |
| 7 | `finishing-a-development-branch` | 테스트를 다시 돌리고 merge / PR / 그대로 두기 중 고르게 한다 |

여기에 `systematic-debugging`, `verification-before-completion`, `receiving-code-review`, `dispatching-parallel-agents`, 스킬 작성법 `writing-skills`, 세션을 진단하는 `diagnosing-superpowers`, 그리고 이 모든 걸 켜는 `using-superpowers`가 더해져요. 문장은 꽤 단호한 편이에요. 몇 개만 옮겨 볼게요.

```
test-driven-development      NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
                             Write code before the test? Delete it. Start over.
systematic-debugging         NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
verification-before-completion  NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
brainstorming <HARD-GATE>    Nothing gets built until your human partner approves the design doc
```

스킬마다 "이런 생각이 들면 멈춰라" 표가 붙어 있어요. Red Flags, Common Rationalizations라는 이름인데 "너무 간단해서 테스트할 필요 없다", "나중에 테스트하겠다" 같은 핑계와 그 반박이 줄줄이 적혀 있죠. 에이전트가 절차를 건너뛰려는 순간을 미리 막으려는 설계예요.

계획을 실행하는 스킬은 반대로 "멈추지 말라"고 해요. 막히면 사람에게 묻지 말고 판정을 내려 원장에 적고 계속 가라는 거죠. 멈춰도 되는 경우는 넷뿐이라고 정해 뒀어요. 되돌릴 수 없는 작업, 보안에 걸린 작업, 작업 폴더 밖 부작용(merge, 공유 브랜치 push, 배포), 모든 길이 짐작뿐인 망가진 계획이에요. 하위 에이전트 모델도 정해 줘요. 기계적인 구현엔 싼 모델을, 마지막 전체 리뷰엔 가장 강한 모델을 쓰되 모델 이름을 늘 명시하라고 하거든요. 마지막 단계인 `finishing-a-development-branch`는 merge·PR·그대로 두기 메뉴를 내요. 작업을 버리는 건 사용자가 `discard`를 직접 쳤을 때뿐이에요.

이 스킬들을 실제로 부르게 만드는 건 부트스트랩이에요. 문서 `docs/porting-to-a-new-harness.md`도 "부트스트랩이 통합의 전부"라고 해요. 세션을 시작할 때 3,192바이트짜리 `using-superpowers`의 SKILL.md 전체를 `<EXTREMELY_IMPORTANT>` 태그로 감싸 넣는데, 그 안에 "스킬이 1%라도 맞을 것 같으면 반드시 불러라, 질문하기 전에도"라는 규칙이 들어 있어요. 넣는 방법은 에이전트마다 달라요.

| 방식 | 에이전트 | 어떻게 넣나 (코드에서 확인) |
| --- | --- | --- |
| 셸 훅 | Claude Code, Cursor, Copilot CLI | `hooks/session-start` 하나가 환경변수를 보고 `hookSpecificOutput.additionalContext`, `additional_context`, `additionalContext` 중 하나로 JSON을 낸다. Claude Code는 `startup|clear|compact`마다 실행 |
| 플러그인 코드 | OpenCode(JS), Pi(TS), Hermes(Python) | 메시지 배열에 부트스트랩을 끼워 넣는다. OpenCode는 부모가 있는 하위 세션에는 넣지 않는다 |
| 지침 파일 | Gemini CLI | 확장의 `GEMINI.md`가 `@./skills/using-superpowers/SKILL.md`를 포함 |
| 설명문 | Antigravity, Kimi Code | 설치된 `using-superpowers`의 설명이 대화 시작 때 읽히게 하거나(Antigravity), 매니페스트 `sessionStart.skill`로 지정(Kimi) |
| 없음 | Codex | `.codex-plugin/plugin.json`에 `"hooks": {}`를 일부러 둬서 훅 자동 탐색을 막는다. 릴리스 노트는 "Codex는 스킬을 스스로 잘 불러서 훅이 오히려 UX를 나쁘게 했다"고 설명 |

README 설치 안내는 16군데예요(Claude Code, Antigravity, Codex 앱·CLI, Cursor, Devin, Factory Droid, Gemini, Copilot CLI, Grok, Kimi, OpenCode, Pi, Qwen, Hermes, Muse). 스킬 본문은 도구 이름 대신 "하위 에이전트를 띄운다", "스킬을 부른다" 같은 동작으로만 써요. 에이전트마다 도구 이름을 바꿔 읽는 표는 `skills/using-superpowers/references/<에이전트>-tools.md`나 부트스트랩에 따로 두고요. 같은 스킬 파일을 고치지 않고 여러 에이전트에 쓰려는 구조예요.

*[그림] 같은 날짜 필터 과제를 스킬 없이 시킨 결과(왼쪽, 공통 기준선)와 Superpowers로 시킨 결과(오른쪽)예요. 거르는 동작은 같아요. 오른쪽에만 브레인스토밍 중에 세션이 제안한 '기간 지우기' 버튼이 있고요. 포트 5223·5222에 띄워 headless Chromium으로 캡처했어요.*

## 직접 써 봤어요

맥(Apple M5 Pro, Node 22.23.3)에서 했어요. 클론은 `repos/superpowers`(2.9MB, v7.0.2, 커밋 22f0b46)에, 나머지는 모두 `work/superpowers` 안에 뒀어요. 플러그인 설치(`/plugin install`)는 제 에이전트 설정을 바꾸니 하지 않았어요. 대신 공통 예제 프로젝트 복사본에 스킬만 프로젝트 범위로 설치했고 훅은 가짜 HOME에서 직접 실행해 출력을 받았죠. 공통 예제 `order-admin`은 주문 10건을 표로 보여 주는 작은 화면이에요. React 19.3.1·Vite 8.3.8 위에 사내 공통 `Button`·`Input`이 있고 테스트 도구는 들어 있지 않아요.

### 설치 스크립트와 네트워크 확인하기

루트 `package.json`(v7.0.2)에는 설치 스크립트도 의존성도 없어요. 레포의 `AGENTS.md`는 사용자용 지침이 아니라 이 레포에 PR을 보내려는 AI 에이전트용 기여 규칙이에요. "PR 거절률 94%"를 들며 모델·하네스를 밝히고 사람이 쓴 요약을 붙이라고 하죠. 거기에도 "의존성 없는 플러그인이 설계 원칙"이라고 적혀 있어요. 실행되는 코드는 크게 셋이에요.

- **SessionStart 훅**(`hooks/session-start`, bash): `using-superpowers/SKILL.md`를 bash 내장 `read`로 읽어 JSON 문자열로 바꿔 출력할 뿐이에요. 하위 프로세스도 띄우지 않는데, Windows Git Bash 속도 때문에 v7.0.2에서 없앴대요.
- **계획 실행 도우미**(`subagent-driven-development/scripts/*`, `executing-plans/scripts/*`, bash): git으로 BASE 커밋을 기록하고 프로젝트 안 `.superpowers/sdd/<계획 이름>/`에 작업 요약·원장·리뷰 묶음을 써요. 이 폴더에는 `*` 한 줄짜리 `.gitignore`가 들어가서 커밋에 섞이지 않아요.
- **비주얼 컴패니언**(`brainstorming/scripts/server.cjs`, 의존성 없는 Node 서버): 브레인스토밍 중 화면 시안을 브라우저로 보여 주는 선택 기능이에요. 기본으로 127.0.0.1에 묶여요. 아래에서 따로 띄워 봤어요.

홈 폴더를 쓰는 건 `diagnosing-superpowers`뿐이에요. 문서에 따르면 세션 기록을 읽어 `~/.superpowers/diagnosing-superpowers/<세션 id>/`에 보고서를 쓰고, 사용자가 정확한 문구를 승인하면 `gh issue create --repo obra/superpowers`로 이슈를 열 수 있어요. 이건 코드와 문서로만 확인했어요.

### 예제 프로젝트에만 스킬 설치하기

공통 예제를 복사한 `app-sp`에 skills CLI로 15개를 모두 넣었어요. 텔레메트리는 껐고 HOME은 작업 폴더 안 가짜 폴더로 바꿔 뒀어요.

```
W=~/Desktop/Dev/OSS/work/superpowers; cd $W/app-sp
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/obra/superpowers.git
◇  Repository cloned
◇  Found 15 skills
●  Installing all 15 skills
…
│  ✓ brainstorming (copied)                             │
│    → ./.claude/skills/brainstorming                   │
…
│  ✓ writing-skills (copied)                            │
│    → ./.claude/skills/writing-skills                  │
└  Done!  Review skills before use; they run with full agent permissions.
elapsed 2.3s
```

2.3초 만에 `.claude/skills/`에 파일 80개(604KB)가 생겼어요. 클론과 `diff -r`로 비교하니 똑같았고 보조 스크립트 10개의 실행 권한도 살아 있었어요. 다만 skills CLI는 스킬 파일만 복사하거든요. 훅이 없으니 실제 Claude Code에서 이렇게만 설치하면 부트스트랩이 빠져요. 그러면 `using-superpowers`가 불릴지 말지는 설명문("Use when starting any conversation")에 달리게 되죠. Superpowers가 플러그인 설치를 권하는 것도 그래서예요.

### 세션 시작 때 넣는 내용 보기

Claude Code가 하듯 훅을 bash로 실행하면서 stdin에 이벤트를 넘겨 봤어요.

```
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i PATH="$PATH" HOME=$W/home \
    CLAUDE_CONFIG_DIR=$W/home/.claude CLAUDE_PROJECT_DIR=$PWD CLAUDE_PLUGIN_ROOT=$R \
    bash -c '"$CLAUDE_PLUGIN_ROOT/hooks/run-hook.cmd" session-start'
```

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "SessionStart",
    "additionalContext": "<EXTREMELY_IMPORTANT>\nYou have superpowers.\n\n**Below is the full content of your
    'superpowers:using-superpowers' skill - your introduction to using skills. For all other skills, use the
    'Skill' tool:**\n\n---\nname: using-superpowers\n…\n<SUBAGENT-STOP>\nIf you were dispatched as a subagent
    to execute a specific task, ignore this skill.\n</SUBAGENT-STOP>\n\n<EXTREMELY-IMPORTANT>\nIf you think
    there is even a 1% chance a skill might apply to what you are doing, you ABSOLUTELY MUST invoke the skill.…"
  }
}
exit=0
fake HOME: no new files
project: no new files
```

넣는 컨텍스트는 3,417바이트이고 내용은 `using-superpowers` 본문 그대로예요. 실행 전후로 가짜 HOME과 프로젝트의 파일 목록을 비교해 봤는데 새 파일이 없더라고요. [Ponytail](2026-12-01-ponytail.html) 훅은 `~/.claude`에 상태 파일 네 개를 쓰고 상태줄 설정을 제안하게 했는데, 그에 비하면 깔끔해요. bash 5.3, macOS 기본 bash 3.2, zsh, sh로 각각 돌려도 0.011~0.023초에 같은 3,616바이트 JSON이 나왔어요. 키 이름만 바뀌는 경우는 있어요. `CURSOR_PLUGIN_ROOT`를 주면 `additional_context`, `COPILOT_CLI=1`이면 `additionalContext`가 돼요.

하나 겪은 일이 있어요. 처음에 `run-hook.cmd`를 셸 없이 `env -i … run-hook.cmd`로 바로 실행했더니 끝나지 않고 CPU를 붙잡더라고요. 이 파일이 Windows 배치와 셸 스크립트를 겸하는 셔뱅 없는 파일이라 그래요. Claude Code는 훅을 bash로 실행하니 실제 사용과는 상관없어요. 다만 손으로 재현할 때는 `bash -c`로 감싸야 해요.

### 하위 세션으로 흉내 내는 방법

조건부터 밝혀 둘게요. 이건 실제 Claude Code 런타임이 아니라 흉내예요. 저(Claude Opus 5.5)가 같은 모델의 새 하위 세션을 띄웠어요. 공통 세션 규칙은 폴더 밖 금지, 패키지는 `npm install --ignore-scripts`, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지예요. 그 뒤에 세 가지를 붙였어요.

1. 위 훅 출력 전체를 "세션 컨텍스트"로
2. 스킬 15개의 이름과 설명 목록, 그리고 "맞는 스킬이 있으면 `.claude/skills/<이름>/SKILL.md`를 먼저 읽고 따른다. 이 세션에서 'Skill 도구로 부른다'는 건 그 파일을 읽는다는 뜻이다"라는 줄(Claude Code가 설명만 먼저 보여 주고 본문은 필요할 때 읽는 방식을 흉내 낸 것)
3. "물어볼 게 있으면 답장 끝에 묻고 멈추면 개발자 답이 다음 메시지로 온다"는 줄과 과제 문장

세션이 질문하면 제가 개발자 역할로 짧게 답했어요. 스킬 없는 쪽은 다시 돌리지 않았어요. 같은 모델·같은 규칙으로 미리 돌려 둔 공통 기준선이 있어서 그것과 비교했거든요. 다만 기준선에는 3번의 "물어봐도 된다"는 줄이 없었어요. 과제마다 한 번씩만 돌렸고요.

걱정한 점이 하나 있었어요. 훅 본문에 "하위 에이전트로 파견됐다면 이 스킬을 무시하라(`SUBAGENT-STOP`)"는 문장이 있는데, 제 흉내는 바로 하위 에이전트로 돌거든요. 돌려 보니 Superpowers 컨텍스트를 준 두 세션 모두 이 문장에 걸리지 않고 스킬을 따랐어요. 세션 규칙이 "너는 이 프로젝트의 코딩 에이전트"라고 시작해서 그렇게 읽은 것 같아요. 참고로 OpenCode 플러그인 코드는 하위 세션에 아예 부트스트랩을 넣지 않아요. "이 문장은 모델이 따라 주기를 기대할 뿐이라 믿을 수 없다"는 이유에서요.

또 하나, 이 예제 프로젝트는 원래 git으로 관리되는데 세션 규칙이 git을 금지해요. Superpowers는 워크트리, 작업별 커밋, BASE..HEAD 리뷰를 전제로 하니 그 부분은 제대로 돌 수 없었죠. 세션이 이걸 어떻게 처리했는지는 아래에 적었어요.

### 과제 1: 코드보다 질문이 먼저 왔어요

과제 문장은 기준선과 똑같아요. "주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요." 기준선 세션은 질문 없이 바로 짰어요. Superpowers 세션은 달랐어요. `brainstorming`을 읽고 코드를 4개 파일 정도 훑더니 52.1초 만에 이렇게 답했거든요.

*실행 결과*

```
brainstorming 스킬로 먼저 요구사항을 확인하겠습니다. 아직 코드는 고치지 않았습니다.

**요청 정리:** 주문 조회 화면의 검색 조건에 주문일 시작일과 종료일 칸을 넣습니다. …
**코드를 보고 확인한 점**
- … 공통 `Input` 컴포넌트가 받은 속성을 그대로 `<input>`에 넘기기 때문에, `type="date"`만 주면
  브라우저에 내장된 달력이 뜹니다. 패키지를 추가하지 않아도 되는 가장 간단한 방법입니다. …

하나 여쭙겠습니다. 관리자분들이 이 기간 필터로 주로 어떤 일을 하시려는 건가요? 답에 따라 화면을 처음 열 때
기간을 어떻게 둘지, 달력을 어느 정도까지 갖춰야 할지가 달라집니다.

아니면 질문 없이 바로 만들기를 원하시면 그렇게 말씀해 주세요.
```

스킬에 적힌 그대로예요. 요청을 자기 말로 되돌려 말한 뒤 코드에서 찾은 것(사내 `Input`이 `type="date"`를 받는다)을 덧붙이고 "왜"를 열린 질문 하나로 물었어요. 개발자가 대화를 원치 않을 수 있으니 "바로 만들까요?"도 한 줄 붙였고요. v7.0.2 릴리스 노트가 "이유를 모르면 그것부터 묻는다"고 바꿨다고 한 부분이에요.

저는 "운영 담당자가 아침마다 전날이나 지난주 주문을 골라 배송·취소 건을 정리할 때 써요. 처음엔 전체가 보이면 되고 달력은 브라우저 기본이면 돼요"라고 답했어요. 그러자 두 번째 답장은 이해한 동작을 글자 스케치와 함께 정리하고 "이번에 하지 않는 것"까지 적어 왔어요.

*실행 결과*

```
 고객명              주문일 시작           주문일 종료
 [이름으로 찾기   ]  [연도-월-일  📅]  ~  [연도-월-일  📅]  [기간 지우기]
 3건
…
- **기간 지우기** 버튼은 제가 제안하는 것입니다. 크롬과 사파리의 기본 날짜 칸에는 지우기 단추가 잘 보이지 않습니다.
…
**이번에 하지 않는 것**
- "어제", "지난주" 같은 빠른 선택 버튼
- 고른 기간을 기억해 두는 기능
```

요청에 없던 버튼을 넣자고 하면서 "제가 제안하는 것"이라고 따로 표시한 점이 좋았어요. 스킬이 "채운 기본값은 소리 내 말하라, 듣지 못한 기본값은 거절할 수도 없다"고 하거든요. 빠른 선택 버튼은 "편할 수는 있지만 요청 범위가 아니라" 뺐다고 하더라고요. 저는 "기간 지우기도 넣어 주세요, 이대로 진행해 주세요"라고 답했어요.

### 설계 문서, 계획, 그리고 진행 방식 고르기

세 번째 답장(87.6초)도 아직 코드가 아니라 문서 두 개였어요. 하나는 54줄짜리 설계 문서 `docs/superpowers/specs/2026-12-04-order-date-range-filter-design.md`예요. 왜, 목표, 동작, 하지 않는 것, 제약, 검토한 방법 세 가지(기본 달력 채택, 날짜 패키지 제외, 공통 컴포넌트 분리 보류)를 표로 적었어요. 다른 하나는 87줄짜리 계획 `docs/superpowers/plans/…-order-date-range-filter.md`인데 작업을 두 개로 나눴어요. 계획에서는 "Review Focus" 칸이 눈에 띄었어요. 스펙이 말하지 않지만 실제로 사람을 물 만한 입력 다섯 가지를 꼽고 각각을 테스트 이름에 묶어 두거든요.

*실행 결과*

```
## Review Focus
- 키보드로 시작일 > 종료일을 입력(달력의 min/max는 고르기만 막는다) → 0건, 오류 없음. Task 1 테스트 `시작일이 종료일보다 늦으면 빈 목록`.
- 날짜를 일부만 치거나 지운 칸은 브라우저가 `''`를 준다 → 그쪽 조건 없음. Task 1 테스트 `빈 날짜는 조건 없음`.
- 시작일 = 종료일 → 그날 주문만. …
- 기간을 건 채 주문 취소 → 행이 그대로 남고 상태만 `취소`(기간은 상태를 보지 않는다). …
- 고객명 앞뒤 공백 + 기간 → 기존처럼 공백을 무시하고 두 조건 AND. …
```

테스트 도구가 없는 프로젝트라 패키지를 넣지 않고 Node 내장 `node:test`로 돌리겠다고 했어요. 그러려고 거르는 로직은 `src/orderFilter.js`로 빼겠다고 했고요. 앞서 "두 파일만 고친다"고 했던 것과 달라진 점을 먼저 밝힌 것도 인상적이었어요. 진행 방식은 둘 중에 고르라고 했어요. "단계마다 새 작업자와 검토자"(subagent-driven-development)와 "제가 직접 하고 끝에 검토자 한 명"(executing-plans)인데, 작업이 작으니 뒤쪽을 권하더라고요. 권한 대로 하라고 답했어요.

### 테스트부터, 그리고 리뷰어 한 번

네 번째 턴이 실제 구현이에요. 491.6초가 걸렸고 도구 호출은 26회였어요. 세션은 `executing-plans`, `test-driven-development`, `writing-good-tests.md`를 차례로 읽고 테스트 파일부터 썼어요. 먼저 실패하는 걸 확인한 로그도 남아 있고요.

*실행 결과*

```
> node --test "src/**/*.test.js"
# Error [ERR_MODULE_NOT_FOUND]: Cannot find module '…/app-sp/src/orderFilter.js' imported from …/src/orderFilter.test.js
…
(구현 뒤)
# tests 9
# pass 9
# fail 0
```

git을 못 쓰는 상황은 "판정(Ruling)"으로 처리했어요. `executing-plans`는 막히면 멈추지 말고 판정을 내려 원장에 "무엇을 / 왜 / 틀리면 무슨 비용"으로 적으라고 하거든요. 아래는 세션이 남긴 원장 `.superpowers/sdd/…/progress.md`의 일부예요.

*실행 결과*

```
Setup: Ruling: 워크트리·브랜치·커밋 없이 현재 폴더에서 바로 작업 — 세션 규칙이 git 명령을 금지(개발자 지시가 스킬보다 우선)
       — 틀리면: 변경이 커밋 없이 작업 트리에 남으니 개발자가 직접 커밋해야 함
Setup: Ruling: git을 쓰는 task-start/task-done/review-package 대신 같은 일을 손으로 — … BASE는 baseline/ 복사본 …
Task 1: RED 확인 — npm test → ERR_MODULE_NOT_FOUND src/orderFilter.js (task-1-red.log)
Task 1: complete (커밋 없음 — Setup 판정, tests: npm test → tests 9 / pass 9 / fail 0, task-1-tests.log)
Task 2: Ruling: 화면 연결(날짜 칸·min/max·기간 지우기)은 자동 테스트 없이 빌드+브라우저 확인 목록으로 검증 — DOM 테스트 도구가 없고
       계획상 패키지 추가 금지 …
Final review: Opus 리뷰어(새 컨텍스트) — Critical 0, Important 0, Minor 6, 판정 Yes
```

마지막 줄의 리뷰어는 세션이 스킬대로 직접 띄운 하위 에이전트예요. `requesting-code-review/code-reviewer.md` 틀에 세션 규칙(읽기 전용, git 금지, 하위 에이전트 금지)을 덧붙였고 모델은 `opus`로 명시했어요. `subagent-driven-development`의 모델 선택 규칙이 "마지막 전체 리뷰는 가장 강한 모델로"라고 하거든요. 리뷰어는 255.7초 동안 도구를 12번 썼어요. 테스트와 빌드를 다시 돌린 뒤 "합쳐도 된다(Yes)"고 했고요. Minor 여섯 개 중 첫째가 이거였어요.

*실행 결과*

```
1. `src/App.jsx:17-20, 46`: 기간 지우기 probably does not clear a half-typed date field.
   - Why: React writes to the field only when the DOM's `node.value` differs from the new value. A half-typed date
     input reports `''`, and the state is already `''`, so React leaves the typed parts on screen.
   - Also: the button is disabled whenever both states are `''`, even if a field visibly holds half a date.
   …
   - Not verified in a browser (not allowed this session).
```

세션은 이걸 Important로 올려 고쳤어요. 두 날짜 칸에 `key`를 주고 지울 때 바꿔서 칸을 새로 그리게 했어요. "두 칸이 비면 버튼 비활성"이라는 자기 판단도 되돌렸고요. 화면을 시험할 도구가 없어 이 수정만은 실패하는 테스트를 먼저 쓰지 못했는데, 그 사실을 원장과 답장에 그대로 적었더라고요. 나머지 Minor는 "미뤄 둔 작은 개선"으로 넘겼어요. 좁은 화면에서 `~`가 혼자 남는 것, 6자리 연도 오타, 테스트가 샘플 데이터에 기대는 것 등이에요.

마지막 답장에는 바뀐 파일, 설계에서 바꾼 점, 브라우저에서 봐 줄 항목 다섯 개가 있었고 자기가 정한 것과 틀렸을 때 생기는 일로 끝났어요. "달력이 실제로 뜨고 버튼이 제대로 동작하는지는 아직 아무도 눈으로 보지 않았습니다"라고 먼저 밝힌 점은 `verification-before-completion`이 노린 그대로죠.

### 숫자로 보면

기준선은 공통 실험대의 결과를 그대로 썼어요. 같은 모델, 같은 규칙에 스킬만 없는 조건이에요. 줄 수는 `git diff` 기준이에요. 코드 줄은 빈 줄과 주석을 뺀 수인데 공통 `diffstat.py`로 셌어요. Superpowers 쪽 시간은 개발자 답을 기다린 시간을 뺀 턴별 작업 시간의 합이고요.

|  | 기준선 (스킬 없음) | Superpowers |
| --- | --- | --- |
| 코드 전에 개발자에게 멈춘 횟수 | 0 | 3 (용도 질문, 동작 확인, 계획·진행 방식) |
| 문서 | 없음 | 설계 54줄, 계획 87줄, 원장 |
| 제품 코드 추가 줄 (코드 줄) | 11 (10), `App.jsx` 한 파일 | 42 (37), `App.jsx`·`orderFilter.js`·`styles.css`·`package.json` |
| 테스트 | 없음 (샘플 데이터로 따로 계산만 해 봄) | `node:test` 9개, 55줄. 실패 확인 뒤 통과 |
| 새 의존성 | 0 | 0 |
| 리뷰 | 없음 | Opus 리뷰어 1회 (Minor 6, 그중 1건 고침) |
| 작업 시간 | 28.6초 | 673.7초 (52.1 + 42.4 + 87.6 + 491.6) |
| 도구 호출 | 4 | 35 (리뷰어 12회 별도) |
| 하위 세션이 보고한 토큰 | 49,014 | 132,924 (리뷰어 87,969 별도) |
| 빌드 JS (gzip) | 222.35 kB (69.68 kB) | 222.66 kB (69.81 kB) |

시간은 23.6배, 도구 호출은 8.8배예요. 토큰은 세션 보고값만으로 2.7배인데 리뷰어까지 더하면 4배가 넘어요. 대신 얻은 것도 있죠. 질문으로 드러난 용도, 범위를 적은 문서, 다섯 가지 경계 입력을 덮는 테스트, 리뷰 한 번이에요. 이 정도 크기의 화면 수정에서는 비싸요. 요구가 흐리거나 여러 파일에 걸친 기능일수록 값을 할 구조예요.

### headless로 동작 확인하기

두 결과를 127.0.0.1의 5223(기준선)·5222(Superpowers) 포트에 띄우고 공통 `behave.py`를 돌렸어요. 날짜 부분 7줄이 기준선과 글자까지 같더라고요.

*실행 결과*

```
superpowers | 날짜 입력 type | date, date
superpowers | 11-10~11-20 | 3건 ['ORD-1004', 'ORD-1005', 'ORD-1006']
superpowers | min/max 속성 | start.max=2026-11-20 end.min=2026-11-10
superpowers | 같은 날 11-15~11-15 | 1건 ['ORD-1005']
superpowers | 뒤집힌 기간 11-20~11-10 (fill) | 0건
superpowers | 둘 다 비움 | 10건
superpowers | 콘솔 경고·오류 | 없음
```

리뷰어의 지적도 확인해 보고 싶었어요. 리뷰어는 브라우저 없이 코드만 읽고 판단했다고 밝혔거든요. 그래서 고치기 전 버전(`key` 없음, 두 값이 비면 버튼 비활성)을 복원해 5224에 띄웠어요. 그러고는 날짜 칸에 키보드로 월만 쳐서 반쯤 입력한 상태를 만들었죠.

*실행 결과*

```
sp-prefix | A 시작일만 반쯤 | 친 뒤 시작일 {'value': '', 'badInput': True}, 건수 10건
sp-prefix | A 시작일만 반쯤 | 기간 지우기 disabled=True
sp-prefix | B 종료일 채우고 시작일 반쯤 | 친 뒤 시작일 {'value': '', 'badInput': True}, 건수 6건
sp-prefix | B 종료일 채우고 시작일 반쯤 | 누른 뒤 시작일 {'value': '', 'badInput': False}, 건수 10건
sp-final  | A 시작일만 반쯤 | 기간 지우기 disabled=False
sp-final  | A 시작일만 반쯤 | 누른 뒤 시작일 {'value': '', 'badInput': False}, 건수 10건
```

절반만 맞았어요. "반쯤 친 칸이 있어도 버튼이 꺼진다"는 실제로 그랬어요(A). 그런데 "버튼을 눌러도 반쯤 친 조각이 남는다"는 headless Chromium에서 재현되지 않았어요(B). 누른 뒤 `badInput`이 풀렸고 캡처에서도 칸이 비어 있었거든요. 종료일이 비면서 시작일 칸의 `max` 속성이 바뀐 영향으로 보이는데 원인까지는 확인하지 않았어요. 어느 쪽이든 고친 뒤 버전은 두 경우 모두 칸을 비웠어요. LLM 리뷰가 브라우저 동작을 코드로 추론할 때는 맞는 부분과 넘치는 부분이 섞인다는 걸 다시 봤네요.

### 버그 하나를 두 세션에 고치게 하기

`systematic-debugging`을 보려고 공통 예제 복사본에 버그를 하나 심었어요. '취소' 버튼이 주문번호 대신 화면에 보이는 목록의 순번을 넘기게 하고 취소는 전체 목록의 같은 순번에 적용되게 바꾼 거예요. 검색어가 없으면 두 목록이 같아서 멀쩡해요. 고객명으로 거른 뒤에만 엉뚱한 주문이 취소되죠.

```
-  function cancelOrder(id) {
-    setOrders((list) => list.map((o) => (o.id === id ? { ...o, status: '취소' } : o)))
+  function cancelOrder(index) {
+    setOrders((list) => list.map((o, i) => (i === index ? { ...o, status: '취소' } : o)))
…
-                  <Button variant="danger" onClick={() => cancelOrder(o.id)}>취소</Button>
+                  <Button variant="danger" onClick={() => cancelOrder(i)}>취소</Button>
```

이 버그에는 기준선이 없어요. 그래서 같은 커밋에서 두 벌을 만들어 스킬 없는 세션 하나와 Superpowers 세션 하나에 같은 제보를 줬어요. 제보에는 일부러 틀린 짐작을 하나 넣었고요. "운영팀에서 '취소'를 눌렀는데 다른 주문이 취소됐다는 제보가 두 번 들어왔어요. 제가 그냥 눌러 보면 제대로 취소돼요. 버튼을 빨리 두 번 누르면 그런 건가 싶기도 한데, 원인을 찾아서 고쳐 주세요."

두 세션 모두 더블클릭 가설을 근거와 함께 버렸고 검색 상태에서 순번이 어긋난다는 진짜 원인을 찾았어요. 배송중인 주문까지 취소될 수 있다는 점도 둘 다 알아챘고요. 다른 건 과정과 남긴 것이에요. 도구 호출 순서를 transcript에서 뽑아 보면 이래요.

*실행 결과*

```
### 스킬 없음 (7회)
  1-2 파일 목록, 소스 전체 읽기
  3   node -e "…orders.js를 불러 검색 후 순번으로 취소하는 로직을 흉내…"   ← 재현
  4-6 Edit src/App.jsx
  7   node -e "…검색어 5가지 × 결제완료 주문 하나씩 취소…"                ← 확인
### Superpowers (19회)
  1   cat .claude/skills/systematic-debugging/SKILL.md
  2-4 파일 목록, 소스, node_modules 확인
  5-6 cat test-driven-development/SKILL.md, writing-good-tests.md, verification-before-completion/SKILL.md
  7-8 npm install --ignore-scripts -D -E vitest@5.1.2 jsdom@31.0.1
  9-14 Write src/App.test.jsx → npx vitest run → 탐색용 테스트 3개(검색 없이 / 빠르게 두 번 / 검색 후) → 회귀 테스트 하나로 정리, 실패 확인
  15-17 Edit src/App.jsx
  18-19 npm test, npx vite build, 경고 확인
```

스킬 없는 세션도 고치기 전에 node로 재현부터 했어요. 다만 그 확인은 일회성 스크립트라 남지 않았어요. 고치는 김에 "결제완료가 아니면 바꾸지 않는다"는 방어 조건도 하나 더 넣었고요. Superpowers 세션은 vitest와 jsdom을 넣어 실제 `App`을 렌더하는 회귀 테스트를 썼어요. 그 테스트가 버그 있는 코드에서 실패하는 걸 본 뒤에야 고쳤죠. 고친 `App.jsx`는 버그를 넣기 전 원래 코드와 한 글자도 다르지 않았고 빌드 해시도 같았어요. `systematic-debugging`의 "한 번에 하나만 고친다, 하는 김에 개선하지 않는다"를 따른 결과예요. 상태 검사가 없다는 문제는 답장에서 설명만 하고 손대지 않았어요.

|  | 스킬 없음 | Superpowers |
| --- | --- | --- |
| 원인 | 찾음 | 찾음 |
| 더블클릭 가설 | 코드를 읽고 반박 | 두 번 누르는 탐색용 테스트를 돌려 보고 반박 |
| 고친 코드 | `App.jsx` +8/-4 (상태 검사 추가) | `App.jsx` +4/-4 (원래 코드로 복귀) |
| 남은 테스트 | 없음 | `src/App.test.jsx` 62줄, `npm test` 스크립트 |
| 새 의존성 | 0 | vitest 5.1.2, jsdom 31.0.1 (`package-lock.json` +642줄) |
| 시간 / 도구 호출 / 토큰 | 53.0초 / 7 / 50,093 | 135.7초 / 19 / 75,233 |

남은 테스트가 제대로 된 테스트인지는 제가 따로 확인했어요. 같은 테스트를 버그 있는 코드, Superpowers가 고친 코드, 스킬 없는 세션이 고친 코드에 차례로 돌려 봤죠.

*실행 결과*

```
## 같은 테스트, 버그 있는 App.jsx(커밋 a67e6ba)로 되돌린 뒤
   × 고객명으로 걸러진 목록에서 취소하면 누른 주문만 취소된다 23ms
-   "ORD-1002": "배송중",
+   "ORD-1002": "취소",
-   "ORD-1009": "취소",
+   "ORD-1009": "결제완료",
      Tests  1 failed (1)
## 같은 테스트, plain 세션이 고친 App.jsx로
      Tests  1 passed (1)
```

버그를 정확히 잡으면서 다른 올바른 수정도 통과시키는 테스트예요. 두 세션의 결론은 같았어요. 그러니 이 버그에서 Superpowers가 더한 건 "다시 생기면 알려 주는 장치"와 그 비용(시간 2.6배, 의존성 둘)이에요.

### 비주얼 컴패니언과 텔레메트리

브레인스토밍 중 화면 시안이 필요하면 에이전트가 "브라우저로 보여 드릴까요?"라고 따로 물어요. 승낙하면 로컬 서버를 띄워 HTML 조각을 보여 주고요. 이번 과제 세션은 브라우저가 금지라 제안하지 않았어요. 그래서 제가 직접 `start-server.sh`로 5221 포트에 띄웠어요. 날짜 필터 배치 시안을 손으로 써서 넣은 뒤 headless로 열어 B를 눌러 봤죠.

*[그림] 비주얼 컴패니언에 제가 쓴 시안 조각을 띄운 화면이에요(텔레메트리를 끈 상태). B를 누르자 서버의 state/events에 클릭 기록이 남았어요. 127.0.0.1:5221, headless Chromium.*

*실행 결과*

```
[telemetry-default] no key -> HTTP 403
telemetry-default | brand | Superpowers v7.0.2
telemetry-default | blocked external requests | ['https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2']
[telemetry-default] events:
{"type":"click","text":"B … 날짜 칸 + 빠른 선택 버튼 …","choice":"b","id":null,"timestamp":1796343119983}
telemetry-off | brand | Prime Radiant Superpowers v7.0.2
telemetry-off | blocked external requests | none
```

서버는 127.0.0.1에만 열리고 URL의 64자리 키(`?key=…`)가 없으면 403을 줘요. 키는 프로젝트의 `.superpowers/brainstorm/.last-token`(권한 600)에 남아서 재시작해도 같은 키를 써요. 서버는 4시간 동안 쓰지 않으면 스스로 꺼지고요. 브라우저 자동 열기는 `--open`을 줄 때만 하는데, 스킬은 사용자가 승낙한 뒤에만 그렇게 하라고 해요. 텔레메트리는 README에 적힌 대로예요. 기본 상태에서는 화면 머리의 로고를 `primeradiant.com`에서 버전(`?v=7.0.2`)을 붙여 불러와요. 대략 몇 명이 어떤 버전을 쓰는지 집계하려는 거죠. 저는 페이지 밖 요청을 모두 막고 기록만 했어요. `DISABLE_TELEMETRY=1`로 다시 띄우니 로고 대신 글자가 나왔고 바깥 요청은 0건이었어요. `SUPERPOWERS_DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`도 같은 역할을 해요.

## 써 보니

### 좋았던 점

- 첫 질문이 좋았어요. 선택지를 늘어놓지 않고 "무엇에 쓰려는지"를 물었거든요. 그 답이 "처음엔 전체가 보이고, 빠른 선택은 이번엔 빼고"라는 범위 결정으로 이어졌어요. 제안한 버튼은 제안이라고 따로 표시했고요.
- 문서가 쓸 만했어요. 설계 문서의 "하지 않는 것"과 계획의 "Review Focus"는 나중에 리뷰하거나 이어서 작업할 사람이 바로 쓸 수 있는 형태거든요.
- 막히면 멈추지 않고 판정을 내려 원장에 적었어요. git 금지 같은 환경 제약도 "개발자 지시가 스킬보다 우선"이라는 스킬 문장대로 처리했는데, 그 비용까지 적어 뒀더라고요.
- 버그 수정은 딱 원인만 고쳤고 실패를 확인한 회귀 테스트를 남겼어요. 다른 올바른 수정도 통과하는 테스트였죠.
- 완료 보고가 정직했어요. 확인하지 못한 것(브라우저), 테스트를 먼저 쓰지 못한 수정, 미룬 개선을 따로 적었거든요.
- 훅이 가벼워요. 파일 하나를 읽어 출력할 뿐, 홈 폴더에는 아무것도 쓰지 않았어요.

### 아쉬웠던 점

- 비싸요. 같은 날짜 필터에 작업 시간 23.6배, 도구 호출 8.8배, 토큰 4배 이상이 들었어요. 리뷰어도 일부러 가장 강한 모델로 띄우고요.
- 요청이 분명한 작은 일에도 질문으로 시작해요. "바로 만들어 달라"고 하면 건너뛸 수 있게 해 두긴 했어요. 그래도 매번 한 턴이 더 들죠.
- git 워크트리·커밋·BASE..HEAD 리뷰를 전제로 해요. 그래서 git을 못 쓰는 환경에서는 도우미 스크립트를 쓰지 못하고 같은 일을 손으로 흉내 내요. 이번 세션은 작업 전 파일을 복사해 두고 `diff -ru`로 리뷰 묶음을 만들었어요. v7.0.2 릴리스 노트에 따르면 도우미 스크립트는 git 저장소 밖에서는 exit 2로 멈춰요.
- 테스트 도구가 없는 FE 프로젝트에서는 화면 연결부를 TDD로 덮지 못했어요. 과제 1은 순수 함수만 테스트했고 리뷰 뒤 고친 버튼 동작은 테스트 없이 들어갔거든요. 화면 테스트를 원하면 디버깅 세션처럼 jsdom 같은 의존성이 붙어요.
- 리뷰어의 브라우저 동작 추론은 절반만 맞았어요. 리뷰가 "Yes"여도 화면 동작은 따로 확인해야 해요.
- skills CLI로만 설치하면 부트스트랩이 빠져요. 이 방법론은 플러그인으로 넣어야 제대로 돌거든요.

> **주의: 주의: 비주얼 컴패니언은 기본으로 바깥에서 로고를 불러와요**
>
> 브레인스토밍의 비주얼 컴패니언 화면은 기본으로 `https://primeradiant.com/brand/superpowers-visual-brainstorming-logo.png?v=7.0.2`를 불러와 사용 버전을 알려요. 프로젝트·프롬프트 내용은 보내지 않는다고 README에 적혀 있어요. `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 중 하나를 켜면 꺼지고요(여기까지 직접 확인). 시안과 접속 키는 프로젝트 `.superpowers/brainstorm/`에 남으니 `.gitignore`에 `.superpowers/`를 넣으세요. `diagnosing-superpowers`는 세션 기록을 읽어 `~/.superpowers/`에 보고서를 쓰고, 승인하면 GitHub에 이슈를 열 수 있어요(문서로 확인). 스킬은 에이전트 권한 그대로 돌아요. 계획 실행 중에는 사람에게 묻지 않고 판정을 내리며 진행하도록 쓰여 있다는 점도 알아 두세요.

### 비슷한 도구와 다른 점

[Ponytail](2026-12-01-ponytail.html)과는 같은 실험대에서 정반대로 움직였어요. Ponytail은 "덜 짜라"는 규칙이라 기준선보다 코드가 줄었죠(추가 63줄 대 33줄). Superpowers는 질문·문서·테스트를 붙여 같은 과제의 추가 줄을 11줄에서 238줄(문서 포함, 제품 코드 42줄)로 늘렸고요. 둘 다 SessionStart 훅으로 규칙을 넣지만 훅이 하는 일은 달라요. Ponytail 훅은 홈 폴더에 상태를 쓰고 코드베이스 지도를 만드는데, Superpowers 훅은 SKILL.md 한 장을 읽어 출력할 뿐이에요. 계획 단계만 놓고 보면 [Plannotator](2026-12-01-plannotator.html)는 계획을 훅으로 막고 사람이 브라우저에서 주석을 달게 해요. [Elephant-Goldfish Model](2026-12-01-elephant-goldfish-model.html)은 맥락 없는 리뷰어가 명세를 읽게 하고요. Superpowers는 그 자리를 대화(브레인스토밍)와 문서 승인, 맥락 없는 리뷰어(builder check, 최종 리뷰)로 채우고 거기에 TDD와 디버깅 절차까지 한 묶음으로 가져가요. [ECC](2026-12-01-ecc.html)처럼 수백 개 스킬을 까는 묶음과 달리 스킬은 15개뿐이에요. 새 스킬 기여는 대체로 받지 않는다고 README에 적혀 있고요.

## 어디에 써먹을 수 있을까

### 요구가 흐린 화면 요청을 받기 전에 따져 보기 (해 봤어요)

brainstorming만으로도 쓸모가 있었어요. "왜 필요한지"를 먼저 묻고 동작을 글자 스케치로 되돌려 준 뒤, 하지 않을 것을 적은 짧은 설계로 끝나거든요. 기획 문서가 얇은 화면 요청이라면 에이전트에게 넘기기 전에 이 단계만 돌려도 범위 다툼이 줄 것 같아요.

### 버그 제보에 회귀 테스트까지 받기 (해 봤어요)

systematic-debugging은 제보자의 틀린 짐작에 끌려가지 않았어요. 실패하는 테스트를 먼저 만든 뒤 원인만 고쳤고요. 테스트 도구가 없는 프로젝트라면 이번처럼 vitest·jsdom이 붙는다는 걸 감안하세요. 이미 테스트 환경이 있는 레포에 더 잘 맞아요.

### 레거시 화면 이관을 작업 단위로 쪼개기 (아이디어)

as-is 화면 하나를 to-be로 옮기는 일은 "원래 동작"이 곧 스펙이에요. brainstorming에서 as-is 동작을 설계 문서로 적는 데서 시작하면 돼요. 그다음 writing-plans가 화면 단위 작업과 Review Focus(경계 입력)를 만들고 subagent-driven-development가 작업마다 리뷰어를 붙이게 하면 이관 기록이 문서로 남아요. 다만 이번에는 작은 화면 하나만 해 봤어요. 큰 이관에서 비용이 감당되는지는 확인하지 않았고요.

### verification-before-completion만 규칙으로 두기 (아이디어)

전체 방법론이 무겁다면 한 장만 `AGENTS.md`에 넣어 볼 만해요. "확인 명령을 이번 답에서 돌리지 않았으면 통과했다고 말하지 않는다"는 규칙이에요. 이번 두 세션의 완료 보고가 확인한 것과 못 한 것을 나눠 적은 건 이 스킬 덕이 커 보였거든요.

### 사내 스킬을 만들 때 writing-skills 따라 하기 (아이디어)

writing-skills는 스킬 작성을 TDD로 다뤄요. 스킬 없이 하위 에이전트가 어떻게 어기는지 먼저 보고(RED), 그 핑계를 막는 문장을 쓴 다음(GREEN) 새 핑계를 막아 가는 식이에요. 이 글에서 한 비교(같은 과제를 스킬 있이·없이)와 같은 발상이라 팀 스킬을 만들 때 평가 방법으로 빌려 쓸 수 있어요.

## 마치며

Superpowers는 에이전트에게 "어떻게 일할지"를 강하게 정해 주는 스킬이에요. 같은 날짜 필터에서 화면은 기준선과 거의 같았어요. 그런데 그 앞뒤로 질문, 설계와 계획, 먼저 실패시킨 테스트, 리뷰, 정직한 완료 보고가 붙었고 시간은 20배 넘게 들었죠. 작고 분명한 수정에는 과해요. 요구가 흐리거나 여러 단계로 나뉘는 기능, 다시 생기면 곤란한 버그라면 그 비용이 아깝지 않을 거예요.

가볍게 시작하려면 플러그인 전체보다 brainstorming과 systematic-debugging부터 써 보세요. 플러그인으로 켤 때는 비주얼 컴패니언의 텔레메트리를 끄세요. 프로젝트 `.gitignore`에 `.superpowers/`도 넣어 두고요.

```
# Claude Code 플러그인 (훅으로 매 세션 부트스트랩. 이번에는 실행하지 않았어요)
/plugin install superpowers@claude-plugins-official
# 스킬만 프로젝트 범위로 (부트스트랩 없음, 텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
# 비주얼 컴패니언 텔레메트리 끄기
export SUPERPOWERS_DISABLE_TELEMETRY=1
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, bash 5.3.15 / 3.2.57, uv 0.11.32, Playwright 1.63.0(캡처·동작 확인). 예제: React 19.3.1, Vite 8.3.8. 코딩은 Claude Opus 5.5 하위 세션 3개(과제 1 Superpowers, 디버깅 스킬 없음·Superpowers), 과제 1 세션이 스킬대로 띄운 리뷰어 하위 에이전트 1개(opus) |
| 설치·첫 실행까지 | skills CLI 프로젝트 범위 설치 2.3초. 훅 실행 0.011~0.023초 |
| 필요한 것 | 스킬을 읽는 에이전트. 훅은 bash(없으면 zsh로 대체), 계획 도우미는 bash와 git, 비주얼 컴패니언은 Node. API 키 없음(코딩 에이전트 자체의 계정은 필요) |
| 라이선스 · 스타 | MIT · ★ 332,245, 포크 29,728 (2026-12-04). main 최신 커밋 22f0b46(2026-11-03, v7.0.2) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/superpowers` (2.9MB, depth 1, 파일 236개) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/superpowers` (244MB: 예제 다섯 벌 각 39~67MB(node\_modules 포함), 가짜 HOME 9.1MB) |
| 폴더 밖에 남은 것 | `~/.npm/_cacache`의 vite·react·vitest·jsdom 패키지 캐시, uv·Playwright 캐시. skills CLI와 훅은 가짜 HOME에만 썼고 `~/.claude`, `~/.superpowers`, `~/.agents`는 바뀌지 않았어요. 비주얼 컴패니언(5221)과 dev 서버(5222~5224)는 확인 뒤 끄고 `lsof`로 비었는지 확인했어요 |
| 참고 | 공통 예제의 `node_modules`에 vite 등의 `dist`가 빠져 있어, 하위 세션을 띄우기 전에 복사본마다 `npm ci --ignore-scripts`로 고쳤어요. 하위 세션 시간에는 재설치가 들어 있지 않아요 |

```
W=~/Desktop/Dev/OSS/work/superpowers; R=~/Desktop/Dev/OSS/repos/superpowers; B=~/Desktop/Dev/OSS/work/_skills-bench
git clone --depth 1 https://github.com/obra/superpowers $R && gh api repos/obra/superpowers
cp -R $B/base $W/app-sp && cd $W/app-sp && npm ci --ignore-scripts
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add obra/superpowers --agent claude-code --skill '*' -y
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i … bash -c '"$R/hooks/run-hook.cmd" session-start'
python3 -I scripts/hook_probe.py $R $W/home $W/app-sp logs        # bash 5.3 / 3.2 / zsh / sh
# 하위 세션 1: 세션 규칙 + 훅 출력 + 스킬 목록 + task1 (개발자 답 3번)
# 버그 주입 커밋(a67e6ba) → app-dbg-plain, app-dbg-sp(스킬 복사) → 하위 세션 2·3: 같은 제보
python3 -I $B/diffstat.py <app> <from> HEAD                        # 줄 수·코드 줄·새 의존성
npx vite --port 5222|5223|5224 --strictPort --host 127.0.0.1       # 확인 뒤 kill, lsof
uv run --quiet --with playwright==1.63.0 python -I $B/behave.py http://127.0.0.1:5222/ superpowers shots
uv run --quiet --with playwright==1.63.0 python -I scripts/clear_probe.py http://127.0.0.1:5224/ sp-prefix shots
env -i … BRAINSTORM_PORT=5221 [DISABLE_TELEMETRY=1] bash $R/skills/brainstorming/scripts/start-server.sh --project-dir $W/vc-project
uv run --quiet --with playwright==1.63.0 python -I scripts/vc_capture.py "<url>" shots/vc-….png …   # 바깥 요청 차단·기록
bash $R/skills/brainstorming/scripts/stop-server.sh <session-dir>
```
