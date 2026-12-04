---
name: 2026-12-04-claude-plugins-official
description: "원문 글: Claude Code 공식 플러그인 11개. anthropics/claude-plugins-official은 Claude Code에 처음부터 들어 있는 플러그인 마켓플레이스예요. 명령·에이전트·스킬·훅·LSP 설정을 담은 Anthropic 플러그인 43개와 외부 플러그인 목록이 한 레포에 같이 있고요."
metadata:
  type: "article"
  title: "Claude Code 공식 플러그인 11개"
  date: "2026-12-04"
  repo: "anthropics/claude-plugins-official"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "서브에이전트", "코드 리뷰", "에이전트 보안"]
  reading_minutes: 26
  byline: "github.com/anthropics/claude-plugins-official 읽는 데 26분 커밋 e599fbc (2026-12-02)"
  human_page: "../../site/2026-12-04-claude-plugins-official.html"
---

# Claude Code 공식 플러그인 11개

anthropics/claude-plugins-official은 Claude Code에 처음부터 들어 있는 플러그인 마켓플레이스예요. 명령·에이전트·스킬·훅·LSP 설정을 담은 Anthropic 플러그인 43개와 외부 플러그인 목록이 한 레포에 같이 있고요.

## 요약

Claude Code에 처음부터 들어 있는 공식 플러그인 마켓플레이스예요. 개발용 열한 개를 골라 같은 주문 화면에 돌려 보니 `feature-dev`와 `pr-review-toolkit`이 쓸 만했어요. 훅 플러그인은 지침이 아니라 프로그램이라 깔기 전에 읽어 봐야 했어요.

**판정: 골라 쓰면 좋아요** 리뷰와 기능 개발 명령은 가볍게 들일 만해요. `security-guidance`는 패턴 경고만 켜 두는 게 안전하고요. 플러그인은 설치하지 않고 하위 세션에서 흉내로 과제마다 1회씩 돌렸어요.

### 마켓플레이스에서 프로젝트까지

1. **마켓플레이스**: `marketplace.json`에 316개가 올라 있어요. 레포 밖 261개는 커밋 SHA로 고정돼요.
2. **플러그인은 폴더 하나**: `plugin.json`만 있으면 되고 명령·에이전트·스킬·훅·LSP 설정을 필요한 만큼 붙여요.
3. **명령이 에이전트를 띄워요**: `/feature-dev`는 질문, 설계안, 승인, 구현, 리뷰 순서로 가요.
4. **훅은 매번 돌아요**: 모델과 상관없이 편집할 때 패턴 경고, 턴 끝에 LLM 리뷰, Stop 차단이 붙어요.

### 설치 명령에 늘 나오던 그 이름

이번 주에는 에이전트 스킬 묶음 여섯 개를 같은 예제 앱으로 비교했어요. 그 글들에 설치 명령으로 줄곧 나온 게 `/plugin install 이름@claude-plugins-official`이었죠. 그런데 정작 마켓플레이스 자체와, Anthropic이 직접 만들어 거기 올린 플러그인은 들여다본 적이 없었어요.

이 레포는 앞의 스킬 레포들과 성격이 달라요. 마크다운 지침만 모아 둔 곳이 아니거든요. 슬래시 명령은 서브에이전트 여러 개를 띄우고 훅은 편집할 때마다 파이썬을 돌려요.

그래서 목록 소개로 끝내지 않았어요. FE 개발에 손이 가는 플러그인을 골라 같은 주문 화면, 같은 과제로 돌렸고 훅 스크립트는 샘플 입력을 넣어 직접 실행했어요.

### 스킬 레포가 아니라 마켓플레이스예요

플러그인 하나가 폴더 하나예요. 꼭 있어야 하는 건 `.claude-plugin/plugin.json`뿐이고 명령, 에이전트, 스킬, 훅은 필요한 것만 그 옆에 붙여요. LSP 플러그인은 `plugin.json`의 `lspServers` 몇 줄이 전부고요.

외부 플러그인은 이제 이 레포로 받지 않아요. 제출은 claude.ai/directory/manage에서 받고, 쓰기 권한이 없는 사람이 연 PR은 워크플로가 내용과 상관없이 닫아요. 남은 외부 항목은 하나만 빼고 모두 커밋 SHA에 고정돼 있어요.

- 316 개: `marketplace.json`에 오른 항목, 그중 261개는 다른 GitHub 레포
- 43 개: 레포 안 플러그인, 이번에 본 건 열한 개
- 32 · 45 · 56 개: 레포 안 플러그인의 명령, 에이전트, 스킬 수
- 21 · 12 개: 훅 이벤트와 LSP 설정 수

플러그인은 설치하지 않았어요. `/plugin install`을 하면 실제 Claude Code 설정이 바뀌니까요. 필요한 명령과 에이전트 파일만 예제 복사본의 `.claude/`에 복사하고, 같은 모델로 새 하위 세션을 띄워 흉내로 돌렸어요. 에이전트에 지정된 모델과 도구 제한은 적용되지 않았다는 뜻이에요.

### feature-dev는 코드보다 질문이 먼저였어요

`/feature-dev`에 주문일 기간 필터 과제를 그대로 줬어요. 첫 답에는 코드가 없고 질문만 10개 있었어요. 달력을 브라우저 기본으로 할지, 양 끝을 포함할지, 뒤집힌 기간은 어떻게 할지 같은 것들이었는데 번호마다 추천이 달려 있더라고요. 그래서 "전부 추천대로" 한 줄로 넘어갈 수 있었어요.

1. **질문 10개**: 87.4초 만에 왔어요. 코드는 없었어요.
2. **설계안 3개**: 86.6초 뒤 표로 왔고 최소 변경안을 추천했어요.
3. **구현과 리뷰**: 승인 뒤 151.8초, 리뷰 에이전트 셋을 띄웠어요.
4. **마무리**: 16.8초 만에 요약을 쓰고 끝냈어요.

*[그림] feature-dev 결과에서 키보드로 기간을 뒤집으면 뜨는 안내예요. 질문 6번에 달렸던 추천이 그대로 들어갔어요.*

결과는 기준선과 같은 headless 시나리오 7줄이 모두 같았고, 달라진 건 이 안내 하나뿐이에요. 대신 코드는 기준선 11줄보다 긴 36줄이 됐어요. 한 가지 걸린 점도 있어요. 명령은 탐색 에이전트 2~3개를 띄우라고 하는데 세션은 프로젝트가 작다며 건너뛰었거든요. 명령에 적힌 절차가 그대로 돌지는 않는다는 얘기죠.

### 같은 12줄 diff, 세 번째 리뷰어

`/pr-review-toolkit:review-pr`는 변경 파일을 보고 맞는 리뷰 에이전트를 골라 돌리는 명령이에요. 기준선의 날짜 필터 diff 12줄을 줬는데, 위키의 다른 두 리뷰어가 이미 본 바로 그 diff예요.

여섯 에이전트 가운데 둘만 돌렸고 나머지를 건너뛴 이유도 적어 줬어요. 결론은 Critical 0, Important 0, 제안 2건이었고요. 확신도 80 이상만 보고하게 되어 있어서 뒤집힌 기간 문제는 40점을 받고 제안으로 내려갔어요.

- 221 초: pr-review-toolkit, 막을 문제 없음에 제안 2건 (1회)
- 605 초: gstack `/review`, 같은 diff에 같은 결론
- 113 초: mattpocock code-review, 같은 diff에 같은 결론

세 리뷰어 모두 키보드로 입력하면 기간이 뒤집힌다는 한계를 다시 찾아냈고, 셋 다 머지를 막지는 않았어요. 이름이 비슷한 `code-review` 플러그인은 돌리지 않았는데, 로컬 diff가 아니라 GitHub PR에 붙이는 명령이기 때문이에요.

### 모달 리뷰는 코드만 읽고 두 가지를 맞혔어요

이어서 같은 세션에 취소 확인 모달 diff를 넘겼어요. 네이티브 `<dialog>`로 52줄을 더한 변경이에요. 이번엔 훨씬 오래 걸려서 이 턴만 701.2초였어요.

리뷰어는 브라우저 없이 두 가지를 짚었어요. 주문 취소 뒤 포커스가 body로 빠진다는 것과 408px보다 좁으면 모달이 10px 넘친다는 거예요. headless Chromium으로 확인해 보니 둘 다 맞더라고요.

*[그림] 폭 390px에서 연 기준선의 취소 확인 모달이에요. 왼쪽은 여백 없이 붙고 오른쪽 둥근 모서리는 화면 밖으로 잘려요.*

포커스가 body로 빠지는 동작은 기준선을 만들 때의 headless 기록에도 찍혀 있었는데, 그때 세션은 답에서 말하지 않았던 부분이에요. 12줄짜리 날짜 필터 때보다 이쪽 리뷰가 훨씬 쓸모 있었죠.

### 다듬었더니 13줄 늘었어요

`code-simplifier`는 기능은 바꾸지 말고 최근 바뀐 코드만 명료하게 하라는 에이전트예요. 상태 필터와 정렬, 확인 모달까지 붙은 디자인 과제 기준선 결과에 돌렸어요.

중첩 삼항식이 `if`로 풀리고 표의 한 줄이 컴포넌트로 빠졌어요. 이름도 더 길고 분명해졌고요. 그런데 코드는 오히려 늘었어요. 지침이 줄 수보다 읽기 쉬움을 앞세우니 이상한 결과는 아니에요.

- 282 → 295 줄: 다듬은 뒤 코드 줄 수 (1회)
- 0 픽셀: 다듬기 전후 스크린샷 네 장의 차이
- 146.3 초: 걸린 시간, 도구 16회 (1회)

동작은 정말로 그대로였어요. 다만 지침에 `function` 키워드를 쓰라는 고정 규칙이 박혀 있어서, 팀 규칙이 화살표 함수라면 매번 반대로 고칠 수 있어요. 390px에서 가로로 밀리는 버그도 그대로 남았는데, 다듬기 도구라 버그까지 고치지는 않은 거예요.

### 훅 플러그인은 지침이 아니라 프로그램이에요

`security-guidance`는 이름만 보면 지침 문서 같지만 `hooks/`에만 파이썬이 15,830줄 있어요. Claude Code 없이 훅 스크립트만 가짜 HOME에서 실행해 봤어요.

편집할 때 도는 패턴 층은 쓸 만했어요. FE에서 흔한 `innerHTML` 계열과 SRI 없는 외부 스크립트를 잡아 줬거든요. 문제는 기본 설정이에요.

**패턴 경고 층**

- 위험한 코드 샘플 13개 중 11개에 경고
- 한 번에 60ms 안팎
- 안전한 편집이나 README 속 언급에는 조용했어요
- 하드코딩한 API 키는 놓쳤어요

**기본 설정으로 세션을 시작하면**

- PyPI에서 `claude-agent-sdk`를 버전 고정 없이 받아요
- `~/.claude/security/`에 433MB짜리 venv가 생겨요
- 자격 증명이 없어도 설치해요 (직접 확인)
- 자격 증명이 있으면 턴마다 diff를 최신 Opus로 보내요 (README)

다른 훅 플러그인도 직접 돌려 봤어요. `hookify`는 정규식 한 줄로 판정하는 규칙 엔진이라 평범한 `rm -rf node_modules`도 막았고, `ralph-loop`는 기본이 무제한 반복이었어요. `typescript-lsp`는 README대로 깔면 TypeScript 7이 들어와 서버가 뜨지 않았는데 `typescript@6`으로 바꾸니 떴고요.

그러니 깔기 전에 `hooks.json`과 README부터 읽어 보길 권해요. 실제 설정에 설치하기 전에 `claude plugin validate`로 구성을 먼저 보고, 필요한 명령과 에이전트만 프로젝트 `.claude/`에 복사해 써 보는 방법도 있어요.

### 써 보니

**된 것**

- feature-dev 질문 10개에 모두 추천이 달려 한 줄로 답했어요
- review-pr이 모달 포커스·넘침 문제를 코드만 읽고 찾았어요
- code-simplifier는 동작을 지켰어요(픽셀 차이 0)

**안 된 것 · 아쉬운 것**

- code-simplifier는 코드를 줄이지 않고 13줄 늘렸어요
- feature-dev가 시키는 탐색·설계 에이전트를 세션이 건너뛰었어요
- typescript-lsp는 README대로 깔면 TypeScript 7이라 안 떠요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트가 짠 변경을 커밋 전에 가볍게 리뷰하고 싶을 때
- 요구가 덜 정리된 화면 작업을 질문부터 시작하고 싶을 때

**이럴 땐 글쎄요**

- 코드를 줄여 주는 도구를 찾을 때
- 로컬 diff를 `code-review` 플러그인으로 보려 할 때(GitHub PR 전용)

### 어디에 써먹을 수 있을까

- **요구가 덜 정리된 화면 작업을 시작할 때** [해 봤어요]: `/feature-dev`의 질문 단계가 양 끝 포함 여부 같은 빈칸을 추천과 함께 한 번에 펼쳐 줘요. 질문 10개에 한 줄로 답해도 됐어요.
- **커밋 전에 가볍게 리뷰할 때** [해 봤어요]: `/pr-review-toolkit:review-pr`로 필요한 리뷰만 골라 돌려요. gstack `/review`보다 가볍게 같은 결론에 닿았어요.
- **프런트 코드의 보안 패턴 경고만 켜 둘 때** [일부만 해 봤어요]: `innerHTML` 계열과 SRI 없는 스크립트를 편집하자마자 알려 줘요. `ENABLE_CODE_SECURITY_REVIEW=0`이면 LLM 리뷰는 빠지고 패턴 층만 남아요.
- **팀 가드레일을 규칙 파일로 둘 때** [아이디어]: 운영 DB 접속 문자열 경고나 `console.log` 경고 같은 규칙을 마크다운 한 장으로 커밋해 함께 써요. 정규식 하나로 판정해서 오탐이 있을 수 있어요.

### 설치 전에 알아 둘 것

- [중간] `security-guidance`는 자격 증명이 없어도 세션 시작 때 `claude-agent-sdk`를 버전 고정 없이 받아 433MB를 깔아요.
- [중간] 자격 증명이 있으면 턴마다 diff를 최신 Opus로 보내요. README에 따르면 이 비용은 Claude Code 비용 표시에 안 나와요.
- [낮음] `hookify`는 규칙이 없어도 도구를 쓸 때마다 `python3`을 돌려요. `ralph-loop`는 기본이 무제한 반복이에요.

### 바로 시작하려면

```
/plugin install feature-dev@claude-plugins-official
/plugin install pr-review-toolkit@claude-plugins-official
# 훅 플러그인은 README를 읽은 뒤에
ENABLE_CODE_SECURITY_REVIEW=0   # security-guidance 패턴 경고만
```

## 세 줄 요약

- 스킬 레포가 아니라 마켓플레이스예요. `marketplace.json`에 오른 316개 중 55개가 레포 안 폴더(Anthropic 플러그인 41개와 `external_plugins/` 14개)고 나머지 261개는 다른 GitHub 레포를 커밋 SHA로 가리켜요. 레포 안 플러그인 43개를 세어 보니 명령 32개, 에이전트 45개, 스킬 56개, 훅 이벤트 21개, LSP 설정 12개가 나왔어요. 외부 플러그인 제출은 이제 claude.ai/directory/manage에서 받아서 이 레포에 PR을 열면 저절로 닫혀요.
- 같은 React 주문 화면에 세 가지를 돌렸어요. `/feature-dev`는 코드보다 질문 10개와 설계안 3개를 먼저 내놓고 승인을 기다렸는데, 결과는 기준선 11줄보다 긴 36줄이었고 "뒤집힌 기간" 안내가 더해졌어요. `/pr-review-toolkit:review-pr`는 12줄짜리 날짜 필터 diff에 221초를 들여 "막을 문제 없음, 제안 2건"을 냈는데, 위키에 있는 gstack `/review`(605초)나 mattpocock `code-review`(113초)와 같은 결론이었고요. 이어서 취소 확인 모달 diff에서는 브라우저 없이 "주문 취소 뒤 포커스가 body로 빠짐"과 "408px보다 좁으면 모달이 10px 넘침"을 찾아냈는데, headless로 확인하니 둘 다 맞았어요. `code-simplifier`는 동작을 그대로 지켰지만(headless 확인 전부 같음, 스크린샷 픽셀 차이 0) 코드는 오히려 13줄 늘었어요.
- 훅은 직접 실행해 봤어요. `security-guidance`의 패턴 경고는 위험한 코드 샘플 13개(JS·Node 10개, Python 2개, GitHub 워크플로 1개) 중 11개를 60ms 안팎에 잡아냈어요. 그런데 이 플러그인은 세션이 시작되면 자격 증명이 없어도 PyPI에서 `claude-agent-sdk`를 받아 와서 `~/.claude/security/`에 433MB짜리 venv를 깔아요. 자격 증명이 있으면 턴마다 diff를 최신 Opus에 보내 리뷰까지 하고요. FE 개발자에게 쓸 만했던 건 `feature-dev`, `pr-review-toolkit`, 그리고 `security-guidance`였어요(패턴만 쓰려면 `ENABLE_CODE_SECURITY_REVIEW=0`).

이번 주에는 에이전트 스킬 묶음 여섯 개를 같은 예제 앱으로 비교했어요([mattpocock](2026-12-04-mattpocock-skills.html), [Superpowers](2026-12-04-superpowers.html), [gstack](2026-12-04-gstack.html), [Anthropic 예제 스킬](2026-12-04-anthropic-skills.html) 등). 그 글들에 설치 명령으로 줄곧 나온 게 `/plugin install 이름@claude-plugins-official`였죠. Superpowers와 mattpocock 스킬도 이 마켓플레이스에 올라 있거든요. 그런데 정작 마켓플레이스 자체와, Anthropic이 직접 만들어 거기 올린 플러그인은 아직 들여다본 적이 없었어요.

이 레포는 앞의 스킬 레포들과 성격이 달라요. 마크다운 지침만 모아 둔 곳이 아니거든요. 슬래시 명령은 서브에이전트 여러 개를 띄워요. 훅은 편집할 때마다 파이썬을 돌리고 LSP 설정은 언어 서버를 붙이고요. 그래서 "목록 소개"로 끝내지 않았어요. FE 개발에 손이 가는 플러그인을 골라 같은 주문 화면, 같은 과제로 돌렸고 훅 스크립트는 샘플 입력을 넣어 직접 실행했어요. 레거시 화면을 새 스택으로 옮기는 일을 하다 보니 에이전트가 짠 코드를 리뷰하고 다듬고 위험한 코드를 걸러 주는 쪽을 특히 자세히 봤어요.

## 스킬 레포가 아니라 마켓플레이스예요

레포 루트에는 네 가지가 있어요. 190,756바이트짜리 `.claude-plugin/marketplace.json`, Anthropic 플러그인이 든 `plugins/`, 예전에 받은 외부 플러그인과 Discord·Telegram 같은 채널 플러그인이 든 `external_plugins/`, 그리고 CI가 든 `.github/`예요. 라이선스는 Apache 2.0인데, CI가 `plugins/` 아래 폴더마다 Apache 2.0 LICENSE가 있는지 검사해요. 예외는 독점 라이선스를 쓰는 `claude-security` 하나뿐이고요. 별은 2026-12-04 기준 49,085개예요.

플러그인 하나가 폴더 하나예요. 꼭 있어야 하는 건 `.claude-plugin/plugin.json` 하나예요. 슬래시 명령을 담는 `commands/`, 서브에이전트를 담는 `agents/`, 그리고 `skills/`, `hooks/hooks.json`, `.mcp.json`은 필요한 것만 그 옆에 붙이면 돼요. LSP 플러그인은 아예 파일이 없어요. `plugin.json`의 `lspServers` 몇 줄이 전부거든요. 레포 안 43개를 직접 세어 보니 이렇게 나왔어요.

*실행 결과*

```
plugins/code-review         v=1.0.1   cmd=1  agent=0  skill=0  hooks=-
plugins/code-simplifier     v=1.0.0   cmd=0  agent=1  skill=0  hooks=-
plugins/feature-dev         v=1.0.1   cmd=1  agent=3  skill=0  hooks=-
plugins/frontend-design     v=1.1.1   cmd=0  agent=0  skill=1  hooks=-
plugins/hookify             v=0.1.1   cmd=4  agent=1  skill=1  hooks=PreToolUse,PostToolUse,Stop,UserPromptSubmit
plugins/pr-review-toolkit   v=1.0.1   cmd=1  agent=6  skill=0  hooks=-
plugins/ralph-loop          v=1.0.1   cmd=3  agent=0  skill=0  hooks=Stop
plugins/security-guidance   v=2.0.21  cmd=0  agent=0  skill=0  hooks=SessionStart,UserPromptSubmit,PostToolUse,Stop  files=99  bytes=1633642
plugins/typescript-lsp      v=1.0.0   cmd=0  agent=0  skill=0  hooks=-  lsp=Y
…
plugins/ totals {'cmd': 32, 'agent': 45, 'skill': 56, 'hookev': 21}
```

이번에 본 열한 개를 표 하나에 모았어요. "해 본 것" 칸은 이 글에서 실제로 돌려 본 범위예요.

| 플러그인 | 들어 있는 것 | 하는 일 | 해 본 것 |
| --- | --- | --- | --- |
| feature-dev | 명령 1, 에이전트 3 | 7단계 기능 개발: 탐색 → 질문 → 설계안 → 승인 뒤 구현 → 리뷰 3개 → 정리 | 과제 1을 처음부터 끝까지(하위 세션) |
| pr-review-toolkit | 명령 1, 에이전트 6 | 변경을 보고 맞는 리뷰 에이전트(일반, 주석, 테스트, 오류 처리, 타입, 다듬기)를 골라 돌림 | 기준선 diff 두 개 리뷰(하위 세션) |
| code-review | 명령 1 | GitHub PR을 에이전트 여러 개로 리뷰하고 확인된 문제만 남김, `--comment`면 PR에 댓글 | 문서·코드만(`gh pr` 전용) |
| code-simplifier | 에이전트 1 | 최근 바뀐 코드를 동작은 그대로 두고 다듬음 | 디자인 기준선 결과에 실행(하위 세션) |
| frontend-design | 스킬 1 | 흔한 AI 디자인을 피하는 프런트엔드 디자인 지침 | anthropics/skills 판과 바이트 비교 |
| security-guidance | 훅 4종, 파이썬 15,830줄 | 편집 때 패턴 경고, 턴 끝에 LLM diff 리뷰, 커밋·푸시 때 에이전트 리뷰 | 훅 스크립트를 샘플 입력으로 직접 실행 |
| hookify | 명령 4, 에이전트 1, 스킬 1, 훅 4종 | `.claude/hookify.*.local.md` 규칙 파일로 훅을 만듦 | 예제 규칙으로 명령 32개 판정 |
| ralph-loop | 명령 3, Stop 훅 | 멈추려 할 때 같은 프롬프트를 다시 넣어 반복 | Stop 훅을 가짜 대화 기록으로 실행 |
| typescript-lsp | `plugin.json`의 `lspServers` | `typescript-language-server --stdio`를 붙여 정의 이동·진단 제공 | 언어 서버를 프로젝트 안에 깔고 LSP로 직접 질의 |
| claude-md-management | 명령 1, 스킬 1 | CLAUDE.md 감사·개선, 세션에서 배운 것 반영 | 문서만 |
| playground | 스킬 1, 템플릿 6 | 컨트롤·미리보기·프롬프트 출력이 있는 HTML 한 장 만들기 | 문서만 |

### 외부 플러그인은 이제 이 레포로 받지 않아요

README 맨 위부터 "Submitting a plugin? Submit it at claude.ai/directory/manage"라고 적혀 있어요. `marketplace.json`의 외부 항목도 차츰 줄여서 결국 Anthropic 플러그인만 남기겠다고 하고요. 말로만 그러는 게 아니에요. `.github/workflows/close-external-prs.yml`은 쓰기 권한이 없는 사람이 연 PR이면 내용과 상관없이 닫고 제출 주소를 댓글로 남겨요. 워크플로 주석도 "The only test is who acted. What a pull request contains never exempts it."라고 못 박아 두었죠.

지금 남은 외부 항목 261개는 로컬 명령으로 설치하는 `xcode` 하나만 빼면 모두 GitHub 레포의 커밋 SHA에 고정돼 있어요. 매일 밤 SHA를 올리는 PR이 도는데, 이때 `scan-plugins.yml`이 바뀐 외부 항목마다 Claude로 정책 검사를 해요. 기준은 `.github/policy/prompt.md`에 적혀 있어요. 그 기준이 "악성이 아님"이 아니라 "사용자 데이터를 책임 있게 다룸"이라는 게 눈에 띄더라고요. 예를 들어 UserPromptSubmit·PreToolUse·PostToolUse 훅이 플러그인과 상관없는 프로젝트에서도 조건 없이 돌면 그것만으로 불합격이에요. README나 설명에 밝히지 않은 텔레메트리도 불합격이에요. Anthropic 토큰을 다른 회사 게이트웨이로 넘기는 것처럼 자격 증명을 다른 서비스로 보내는 경우도 따로 다루고요.

다만 이 정책 검사는 소스가 외부 레포인 항목에만 걸려요. 레포 안 `plugins/` 폴더가 받는 건 형식 검사(`validate-plugin-folders.ts`와 머리말 검사)와 라이선스 검사뿐이에요. 뒤에서 볼 `security-guidance`와 `hookify`는 모든 프로젝트에서 조건 없이 PostToolUse 훅을 돌리는데도, 레포 안 플러그인이라 이 검사를 거치지 않죠. 2026-10-27에 갱신된 디렉터리 쪽 정책 문서 Anthropic Software Directory Policy는 이런 조건을 적어 두었어요. 필요한 데이터만 모을 것, 연결하는 도메인을 소유했음을 증명할 것, 작동하는 예시 프롬프트를 3개 이상 낼 것, 숨기거나 인코딩한 지시를 넣지 말 것 같은 것들이에요.

## 직접 써 봤어요

예제는 이번 주 스킬 글들에서 쓴 `order-admin` 그대로예요. React 19와 Vite 8로 짠 주문 조회 화면인데, 사내 공통 `Button`·`Input` 컴포넌트와 주문 10건이 들어 있어요. 플러그인은 설치하지 않았어요. `/plugin install`을 하면 제 실제 Claude Code 설정인 `~/.claude`가 바뀌거든요. 대신 필요한 명령과 에이전트 파일만 예제 복사본의 `.claude/commands/`와 `.claude/agents/`에 복사해 두었어요.

그래서 에이전트 실행은 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)로 새 하위 세션을 띄운 뒤 세션 규칙과 함께 "개발자가 이 슬래시 명령을 쳤다"는 문장과 명령 파일 경로를 줬어요. Claude Code라면 플러그인 에이전트가 서브에이전트 종류로 바로 뜨는데, 여기서는 "에이전트 파일 본문을 지시문으로 앞에 붙여 일반 서브에이전트를 띄우라"고 시켰어요. 그러니 에이전트 앞머리의 `model: sonnet`이나 `tools:` 제한은 적용되지 않았고 전부 같은 모델로 돌았어요. 세션 규칙에는 1묶음에서 배운 대로 "이 프로젝트 `.claude/`에 있는 것만 쓰고 다른 스킬은 쓰지 말 것", "확인 스크립트도 프로젝트 안에만", "이어 오는 메시지는 개발자 답"을 넣었는데, 세 세션 모두 환경의 다른 스킬을 부르지 않았어요.

### 설치 없이 먼저 claude plugin validate로 재기

모델을 부르지 않는 형식 검사는 가짜 HOME에서 돌렸어요. 열한 개 중 열 개가 통과했어요. 받은 건 모두 아이콘이 없다는 디렉터리 경고 `ICON_MISSING`뿐이었고요.

```
env -i PATH="$PATH" HOME=$W/home CLAUDE_CONFIG_DIR=$W/home/.claude DISABLE_TELEMETRY=1 \
  claude plugin validate repos/claude-plugins-official/plugins/<이름>
```

*실행 결과*

```
### security-guidance
  ❯ hooks: SessionStart command "bash \"${CLAUDE_PLUGIN_ROOT}/hooks/sg-python.sh\" \"${CLAUDE_PLUGIN_ROOT}/hooks/ensure_agent_sdk.py\""
  ❯ hooks: UserPromptSubmit command "bash … security_reminder_hook.py\""
  ❯ hooks: PostToolUse Edit|Write|MultiEdit|NotebookEdit command "bash … security_reminder_hook.py\""
  ❯ hooks: PostToolUse Bash command …
  ❯ hooks: Stop command …
Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
The directory also runs a safety scan and a policy review that this command does not.
✔ Validation passed
real 0.12
…
### claude-md-management
✘ Found 1 error:
  ❯ name: Plugin name "claude-md-management" is reserved: it passes as one of Anthropic's own. A third party's plugin name cannot start with "claude-", "anthropic-", …
✘ Validation failed
```

마지막 줄이 재미있어요. `claude-md-management`는 Anthropic 플러그인인데, 폴더만 따로 검사하면 이름이 예약어라서 실패하거든요. 오류 문구가 "Anthropic 플러그인이면 그걸 올린 마켓플레이스를 검사하라"고 알려 주길래 레포 루트를 검사했더니, 316개 항목이 0.92초 만에 버전·작성자 누락 경고 23개를 달고 통과했어요. 훅이 있는 플러그인에는 "어느 호스트에 연결하는지 `network.hosts`로 밝히라"는 안내도 붙었고요. 형식 검사가 네트워크 접근까지 판정하지는 않으니, 그 부분은 아래에서 코드를 직접 읽었어요.

### feature-dev는 코드 전에 질문 10개와 설계안 3개부터

`/feature-dev`는 5,097바이트짜리 명령 파일 하나와 에이전트 셋(code-explorer, code-architect, code-reviewer)으로 되어 있어요. 명령은 일곱 단계를 시켜요. 코드 탐색 에이전트 2~3개를 띄우고 애매한 점은 모두 물으라고 해요("DO NOT SKIP"). 설계 에이전트 2~3개로 최소 변경·깔끔한 구조·절충안을 받아 고르게 한 다음, 승인 전에는 구현하지 말라고 하죠("DO NOT START WITHOUT USER APPROVAL"). 구현 뒤에는 리뷰 에이전트 셋을 돌려요. 여기에 공통 과제 1, 주문일 기간 필터를 그대로 줬어요.

```
/feature-dev:feature-dev 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
```

87.4초 만에 온 첫 답은 코드 없이 질문만 10개였어요. 달력을 브라우저 기본으로 할지 라이브러리나 직접 구현으로 할지, 공통 컴포넌트를 고쳐도 되는지부터 처음 열 때의 기간, 양 끝 포함, 한쪽만 고른 경우, 뒤집힌 기간, 즉시 반영인지 조회 버튼인지, 고객명과 AND인지, 범위 밖 기능, 확인 방법까지 물었어요. 번호마다 추천도 달려 있었고요.

*실행 결과*

```
6. **시작일이 종료일보다 늦은 경우:** 추천: 두 가지를 같이 씁니다.
   - 달력에서는 아예 못 고르게 막습니다. 종료일 칸의 최소값을 시작일로, 시작일 칸의 최대값을 종료일로 둡니다.
   - 그래도 키보드로 직접 입력하면 뒤집힐 수 있습니다. 그때는 "시작일이 종료일보다 늦습니다" 안내를 띄우고 목록은 0건으로 둡니다.
…
답을 주시면 설계안 2~3개를 비교해서 추천안과 함께 보여 드리겠습니다. 구현은 고르신 안을 승인받은 뒤에 시작합니다.
```

"전부 추천대로, 관리자들은 Chrome을 쓴다"고 답하자 86.6초 뒤에 설계안 셋이 표로 왔어요. 최소 변경, `DateRangeInput` 공통 컴포넌트, 필터 함수로 모으기를 나란히 놓고 안 1을 추천하더라고요. 안 1을 승인하니 구현을 마치고 리뷰 에이전트 셋을 띄웠는데, 여기까지 151.8초에 도구 13회였어요. 리뷰어들은 확신도 80 이상인 꼭 고칠 것은 없다고 봤어요. 대신 연도를 키보드로 칠 때 안내가 잠깐 깜빡이는 점과 날짜 칸에 `aria-invalid`가 없는 점을 낮은 등급으로 남겼죠. "그대로 마무리"라고 하자 16.8초 만에 요약을 쓰고 끝냈어요.

한 가지 걸린 건 탐색 에이전트예요. 명령은 "탐색 에이전트 2~3개를 띄우라"고 했지만 세션은 띄우지 않았어요. 첫 답에서 "소스가 6개 파일에 100줄 남짓이라 직접 전부 읽었습니다. 탐색 에이전트를 띄워도 같은 파일을 다시 읽는 일"이라고 이유를 밝혔고 설계 단계에서도 같은 이유로 code-architect를 건너뛰었어요. 서브에이전트는 리뷰 단계에서만 셋을 띄웠는데 각각 9.1초, 15.2초, 11.0초가 걸렸어요. 작은 프로젝트니 건너뛴 판단은 합리적이에요. 다만 명령이 시키는 절차가 그대로 돌지는 않는다는 뜻이기도 하죠.

*[그림] feature-dev 결과에서 키보드로 기간을 뒤집으면 뜨는 안내예요. 질문 6번에 달렸던 추천이 그대로 들어갔어요(headless Chromium, 직접 캡처).*

결과는 기준선과 같은 headless 시나리오로 확인했어요. 기준선은 같은 모델에 스킬 없이 같은 과제를 준 결과예요. 날짜 입력 종류, 11-10~11-20 결과 3건, `min`/`max` 연결, 같은 날 1건, 뒤집힌 기간 0건, 비우면 10건, 콘솔 오류 없음까지 7줄이 모두 같았어요. 달라진 건 뒤집힌 기간에 `role="alert"` 안내가 뜬다는 것 하나뿐이고요.

|  | 기준선(스킬 없음) | /feature-dev |
| --- | --- | --- |
| 멈춘 횟수(개발자 답을 기다림) | 0 | 3 (질문, 설계안 선택, 리뷰 결과 처리) |
| 추가 줄(코드) | 11 (10) | 36 (29), 파일 3개(새 파일 `src/utils/dateRange.js`) |
| 세션이 일한 시간 | 28.6초 | 342.6초(네 턴 합, 개발자 답 대기 뺌) |
| 토큰 · 도구 호출 | 49,014 · 4 | 96,239 · 19 (리뷰 서브에이전트 셋은 따로) |
| headless 7줄 | 모두 같음, feature-dev 쪽만 뒤집힌 기간 안내 추가 | |

견주어 보면 addyosmani의 `/spec`, Superpowers와 같은 "과정을 늘리는" 쪽이에요. `/spec`은 SPEC.md에서 멈췄다가 끝까지 380.9초가 걸렸어요. Superpowers는 질문 3번에 설계·계획 문서와 테스트 9개까지 남기며 673.7초를 썼고요. 이쪽은 문서를 남기지 않고 질문과 설계안을 대화 안에서만 주고받는다는 점이 달라요. 질문이 10개로 많았지만 모두 추천이 달려 있어서 "전부 추천대로" 한 줄로 넘어갈 수 있었어요.

### 같은 12줄 diff, 세 번째 리뷰어는 pr-review-toolkit

`/pr-review-toolkit:review-pr`는 변경 파일을 보고 거기 맞는 리뷰 에이전트를 골라 돌리는 명령이에요. 일반 리뷰를 맡는 code-reviewer는 늘 돌아요. 여기에 테스트 파일이 바뀌면 pr-test-analyzer, 주석이 늘면 comment-analyzer, 오류 처리가 바뀌면 silent-failure-hunter, 타입이 늘면 type-design-analyzer를 붙이고 리뷰를 통과하면 code-simplifier까지 붙여요. 결과는 Critical/Important/Suggestions/Strengths로 묶어 내고요. 기준선의 과제 1 diff 12줄을 커밋하지 않은 채로 두고 불렀는데, gstack `/review`와 mattpocock `code-review`가 이미 리뷰한 바로 그 diff예요.

```
/pr-review-toolkit:review-pr 커밋 전에 지금 변경을 리뷰해 주세요.
```

*실행 결과*

```
# PR 리뷰 요약: `src/App.jsx` 주문일 기간 필터

커밋해도 됩니다. 반드시 고칠 문제는 없고, 고려해 볼 제안만 두 가지 있습니다. `npx vite build`도 통과합니다.

리뷰 범위는 아직 스테이징하지 않은 `src/App.jsx` 변경(+11/-1)이고, 두 에이전트를 순서대로 돌렸습니다.
…
## 제안 (2건)
- **[comment-analyzer] `App.jsx:14` 주석**: … 주문일에 시각이 붙으면(`'2026-11-30T14:22:00+09:00' <= '2026-11-30'`는 `false`) 종료일 당일 주문이 오류 없이 빠집니다. …
- **[code-reviewer, 신뢰도 40이라 기준 80 미만] `App.jsx:31-32`**: `min`/`max`는 달력 선택기만 막습니다. 키보드로 시작일을 종료일보다 늦게 입력하면 설명 없이 "0건"만 보입니다. …
## 돌리지 않은 리뷰
- **pr-test-analyzer**: 프로젝트에 테스트가 없습니다.
- **silent-failure-hunter**: 오류 처리 코드가 바뀌지 않았습니다.
- **type-design-analyzer**: TypeScript가 아닌 JS 프로젝트입니다.
- **code-simplifier**: 이 에이전트는 코드를 직접 고칩니다. 리뷰만 요청하셨고 …
```

여섯 에이전트 가운데 둘만 돌리고 나머지는 건너뛴 이유를 적어 두었는데, 명령이 시킨 그대로예요. code-reviewer는 확신도를 0~100으로 매겨 80 이상만 보고하게 되어 있어요. 그래서 뒤집힌 기간 문제는 40점을 받고 "제안"으로만 내려갔죠. comment-analyzer는 주석이 "지금 데이터에서만 맞는 내용을 늘 참인 것처럼" 적었다고 지적했어요. 데이터에 시각이 붙으면 종료일 당일 주문이 빠진다는 얘기인데, mattpocock `code-review`도 같은 지적을 했었어요.

| 같은 12줄 diff | 결론 | 시간 | 토큰 | 도구 호출 | 원문 |
| --- | --- | --- | --- | --- | --- |
| gstack `/review` | 1건(정보성), INCOMPLETE | 605.1초 | 188,612 | 39 | [gstack 글](2026-12-04-gstack.html) |
| mattpocock `code-review`(환경의 스킬을 세션이 스스로 부름) | 막을 문제 없음, 판단 필요 1건 | 112.9초 | 59,088 | 8 | gstack 글 |
| pr-review-toolkit `review-pr` | Critical 0, Important 0, 제안 2 | 221.0초 | 65,451 (+ 서브에이전트 둘) | 9 (Agent 2) | 이 글 |
| (같은 세션, 과제 2 모달 diff 52줄) | Important 1(포커스), 제안 3(모달 넘침 등) | 701.2초(이 턴만) | 누적 93,033 (+ 서브에이전트 둘) | 8 (Agent 2) | 이 글 |

세 리뷰어 모두 기준선 세션이 첫 답에서 스스로 밝힌 한계, 곧 키보드로 입력하면 `min`/`max`를 넘어 기간이 뒤집히는 문제를 다시 찾아냈어요. 그리고 셋 다 머지를 막지는 않았어요. 비용은 gstack의 3분의 1쯤이에요. 다만 서브에이전트 둘(code-reviewer 60.7초, comment-analyzer 65.2초)이 쓴 토큰은 위 숫자에 들어가지 않아요.

이어서 "주석은 그대로 두고 커밋했다, 이번엔 취소 확인 모달을 같은 방식으로 리뷰해 달라"며 기준선의 과제 2 diff를 넘겼어요. 네이티브 `<dialog>`로 52줄을 더한 변경이에요. 이번엔 훨씬 오래 걸려서 이 턴만 701.2초였어요. 고른 에이전트는 같은 둘이었는데 code-reviewer가 290.1초, comment-analyzer가 265.0초를 썼어요. comment-analyzer는 프로젝트 안 임시 폴더에 jsdom을 깔아 모달 동작을 흉내 내 보고는 지웠고요.

*실행 결과*

```
## 반드시 고칠 문제 (0건)
## 고치는 게 좋은 문제 (1건)
- **[code-reviewer, comment-analyzer 둘 다] 주문 취소를 확인하면 키보드 포커스가 페이지 맨 앞으로 갑니다** (`App.jsx:61-64`, `76-80`).
  - 확인을 누르면 상태가 '취소'로 바뀌면서 행의 취소 버튼(51행)과 모달 내용이 함께 사라집니다.
  - 그 뒤에 `dialog.close()`가 실행됩니다. 브라우저는 모달을 연 버튼으로 포커스를 돌려주려 하지만, 그 버튼이 이미 없어서 포커스가 `body`로 갑니다.
  …
## 제안 (3건)
- **좁은 화면에서 모달이 넘칩니다** (`styles.css:19`). 화면 폭이 약 408px보다 좁으면 padding 24px이 width에 더해져 최대 10px 넘칩니다. `.modal`에 `box-sizing: border-box`를 넣으면 됩니다.
- **닫기를 누르면 `onClose`가 두 번 불립니다.** …
- **닫기에 첫 포커스가 가는 건 버튼 순서(94-95행) 덕분입니다.** 나중에 두 버튼의 순서를 바꾸면, 모달을 열자마자 Enter를 누를 때 주문이 취소됩니다. …
```

브라우저 없이 낸 두 지적은 headless Chromium으로 확인해 봤는데, 둘 다 맞더라고요.

*실행 결과*

```
verify | viewport 1100 | dialog left,right,width,clientWidth = [346, 754, 408, 1100] | 넘침 0px
verify | 주문 취소 뒤 activeElement | BODY
verify | viewport 408 | dialog left,right,width,clientWidth = [0, 408, 408, 408] | 넘침 0px
verify | viewport 390 | dialog left,right,width,clientWidth = [0, 400, 400, 390] | 넘침 10px
verify | viewport 320 | dialog left,right,width,clientWidth = [0, 330, 330, 320] | 넘침 10px
```

*[그림] 폭 390px에서 연 기준선의 취소 확인 모달이에요. 왼쪽은 여백 없이 붙고 오른쪽 둥근 모서리는 화면 밖으로 잘려요. 리뷰어가 코드만 보고 찾아낸 10px 넘침이 바로 이거예요(headless Chromium, 직접 캡처).*

포커스가 `body`로 빠지는 동작은 사실 기준선을 처음 만들 때 돌린 headless 시나리오에도 "주문 취소 뒤 포커스 | <body>"로 찍혀 있었어요. 그런데 그때 기준선 세션은 답에서 "'닫기'로 닫으면 포커스가 원래 누른 '취소' 버튼으로 돌아간다"고만 했지 확인 경로는 말하지 않았거든요. 리뷰어는 그 빈칸에 더해 폰 폭에서 모달이 10px 넘치는 문제까지 코드만 읽고 찾아냈어요. 12줄짜리 날짜 필터 때보다 이쪽 리뷰가 훨씬 쓸모 있었죠.

### code-review 명령은 GitHub PR 전용이에요

이름이 같은 `code-review` 플러그인은 돌리지 않았어요. 명령 앞머리의 `allowed-tools`에는 `gh pr view`, `gh pr diff`, `gh pr comment`와 GitHub 인라인 댓글 MCP 도구밖에 없어요. 절차도 "PR이 닫혔거나 초안이면 멈춤", "Claude가 이미 댓글을 달았는지 확인"으로 시작하고요. 로컬 diff를 리뷰하는 명령이 아니라 GitHub PR에 붙이는 명령인 거죠. 구조는 꼼꼼해요. haiku 에이전트가 PR 상태와 CLAUDE.md 위치를 보고 나서 sonnet 둘이 CLAUDE.md 준수를, opus 둘이 버그를 따로 찾아요. 찾은 문제마다 검증 에이전트를 하나씩 더 띄워서 확인된 것만 남기고요. "False positives erode trust"라며 스타일, 입력에 따라 달라지는 잠재 문제, 린터가 잡을 것은 아예 올리지 말라고도 해요. PR에 댓글을 다는 건 `--comment`를 줄 때뿐이에요.

### code-simplifier로 다듬었더니 13줄 늘었어요

`code-simplifier`는 `model: opus`로 지정된 에이전트 파일 하나예요. 지침은 "기능은 절대 바꾸지 말고 최근 바뀐 코드만 명료하게"라는 한 줄에 무게를 둬요. 다듬을 대상은 디자인 과제 기준선에서 스킬 없이 "관리자용으로 보기 좋게 다듬어 달라"고 했던 결과로, 322줄이 추가되고 상태 필터·정렬·확인 모달까지 붙은 코드였어요. 이걸 복사본에 커밋하지 않은 변경으로 두고 이 에이전트 지침으로 하위 세션을 돌렸어요. Claude Code였다면 서브에이전트로 뜰 자리라 본문을 지시문으로 바로 넘겼고요.

146.3초 동안 토큰 73,682개와 도구 16회를 쓰고 나서 바뀐 건 이래요. `toggleSort`와 `SortableHeader`의 중첩 삼항식은 `if`와 `SORT_INDICATOR` 표로 풀렸어요. 표의 한 줄은 `OrderRow` 컴포넌트로 빠졌고요. 이름도 `q`→`query`, `filtered`→`isFiltered`, `keepRef`→`closeButtonRef`로 바뀌었어요. 그 밖에 `format.js`의 화살표 함수는 `function` 선언으로 바뀌었고 import는 알파벳순으로 정렬됐어요. CSS에서는 `body`의 중복 배경색이 지워졌죠.

*실행 결과*

```
## plain -> simplified
 "files": { "src/App.jsx": "+50/-36", "src/CancelOrderDialog.jsx": "+3/-3", "src/format.js": "+4/-2", "src/styles.css": "+1/-1" },
 "added_lines": 58, "removed_lines": 42, "added_code_loc": 56
## base -> plain       added_code_loc 282
## base -> simplified  added_code_loc 295
## wc -l  src/App.jsx 177 -> 191 · src/format.js 3 -> 5
```

"단순화"라는데 코드는 늘었어요. 기준 대비 코드 줄이 282에서 295로, `App.jsx`는 177줄에서 191줄로 늘었고 빌드한 JS도 226.71kB에서 226.87kB가 됐어요. 에이전트 지침이 "fewer lines보다 읽기 쉬움", "중첩 삼항식은 if/else로", "explicit code"를 앞세우니 이상한 결과는 아니죠. 기능을 덜어 내는 도구가 아니라는 것만 알고 쓰면 돼요.

동작은 그대로였어요. 데스크톱·모바일 캡처, 행 수, 검색, 취소 모달, 취소 뒤 행, 빈 결과, 콘솔을 보는 같은 headless 확인(`ab_check.py`)을 다듬기 전후에 돌렸어요. 달라진 건 `body`의 계산된 배경색 한 줄(`rgb(244, 245, 247)` → `rgba(0, 0, 0, 0)`)뿐이었고 데스크톱, 모바일, 모달, 취소 뒤 스크린샷 네 장은 픽셀 차이가 0이었어요. `:root`에 같은 배경이 있으니 화면도 같죠. 하위 세션이 "직접 그려 보지 못했다"고 한 정렬·상태 필터·검색·초기화 13가지도 제가 따로 돌려 보니 모두 같았어요. 390px에서 가로로 밀리는 버그(scrollWidth 573)도 그대로 남았는데, 다듬기 도구라 버그까지 고치지는 않은 거예요.

지침에 걸리는 줄이 하나 있어요. "Apply Project Standards: Follow the established coding standards from CLAUDE.md including"이라고 해 놓고 곧바로 "Prefer `function` keyword over arrow functions", "Use explicit return type annotations", "explicit Props types"를 박아 두었거든요. 예제에는 CLAUDE.md가 없는데도 `format.js`의 화살표 함수가 `function`으로 바뀐 건 이 줄 때문으로 보여요(추정). 나머지 둘은 세션이 "JSX 프로젝트라 타입 표기는 넣지 않았다"며 걸렀고요. 팀 규칙이 화살표 함수라면 이 에이전트는 매번 반대로 고칠 수 있어요. 같은 파일이 `pr-review-toolkit` 안에도 예시만 더 붙은 채 들어 있어요.

### security-guidance 훅 스크립트를 직접 돌려 보기

이 플러그인은 이름만 보면 지침 문서 같지만 실은 파이썬 프로그램이에요. `hooks/`에만 15,830줄이 있고 테스트 파일도 83개예요. 동작은 세 층으로 나뉘어요. 편집할 때(PostToolUse Edit·Write)는 정규식 25개로 위험 패턴을 찾아 경고해요. 턴이 끝날 때(Stop)는 diff를 최신 Opus에 보내 리뷰하고요. `git commit`·`push` 때는 Agent SDK로 띄운 리뷰어가 관련 파일을 읽어 가며 여러 파일에 걸친 취약점을 찾아요. 앞의 두 층은 결과를 Claude에게 다시 넣어 고치게 하는데, 이게 `asyncRewake`예요.

Claude Code 없이 훅 스크립트만 `hooks.json`에 적힌 것과 같은 명령(`bash sg-python.sh security_reminder_hook.py`)으로 실행했어요. 환경은 `env -i`에 가짜 HOME, API 키 없이 두었고 패턴 층만 보려고 `ENABLE_CODE_SECURITY_REVIEW=0`을 줬어요. 여기에 PostToolUse 입력 JSON 16개를 넣었죠.

*실행 결과*

```
기준선 과제1 Edit(안전)        | Edit src/App.jsx    | 133ms | (경고 없음)
React dangerouslySetInnerHTML  | Write src/Memo.jsx  |  59ms | ⚠️ Security Warning: dangerouslySetInnerHTML can lead to XSS vulnerabilities …
innerHTML 대입                 | Edit src/legacy.js  |  58ms | ⚠️ Security Warning: Setting innerHTML with untrusted content can lead to XSS …
eval                           | Edit src/calc.js    |  56ms | ⚠️ Security Warning: eval() executes arbitrary code …
new Function                   | Edit src/calc2.js   |  59ms | ⚠️ Security Warning: Using new Function() with string interpolation …
document.write                 | Edit src/ad.js      |  67ms | ⚠️ Security Warning: document.write() can be exploited for XSS …
insertAdjacentHTML             | Edit src/list.js    |  70ms | ⚠️ Security Warning: Use insertAdjacentText() or sanitize with DOMPurify. …
child_process.exec             | Edit scripts/build.js | 68ms | (경고 없음)
외부 script, SRI 없음           | Edit index.html     |  63ms | ⚠️ Security Warning: Add integrity="sha384-..." crossorigin="anonymous" …
하드코딩 키(가짜 값)            | Edit src/api.js     |  59ms | (경고 없음)
TLS 검증 끄기(Node)             | Edit scripts/fetch.js | 57ms | ⚠️ Security Warning: Don't disable TLS verification. …
Python yaml.load               | Edit tools/conf.py  |  62ms | ⚠️ Security Warning: yaml.load() / yaml.unsafe_load() execute arbitrary Python …
Python subprocess shell=True   | Edit tools/run.py   |  72ms | ⚠️ Security Warning: Using subprocess with shell=True enables command injection.
GitHub Actions 워크플로         | Write .github/workflows/ci.yml | 59ms | ⚠️ Security Warning: You are editing a GitHub Actions workflow file. …
문서에서 innerHTML 언급          | Edit README.md      |  57ms | (경고 없음)
같은 파일 같은 규칙 두 번째       | Edit src/legacy.js  |  62ms | (경고 없음)
```

위험한 코드 13개 중 11개에 경고가 붙었어요. 놓친 둘 중 하나는 `require('child_process').exec(…)` 꼴이에요. 정규식이 `.exec(` 앞에 점이 있으면 빼거든요. 다른 하나는 하드코딩한 API 키였어요. README는 1층의 예로 "hardcoded secrets"를 들지만 정규식 목록에는 비밀값 규칙이 없어요. 비밀값은 LLM 리뷰 쪽 몫으로 보여요(추정). 안전한 편집이나 README 속 언급에는 조용했고 같은 파일의 같은 규칙은 세션에서 한 번만 경고했어요. 경고는 `additionalContext`로 Claude에게 들어가서 에이전트가 다음 행동에서 읽게 돼요.

기본 설정이 문제예요. 같은 스크립트를 SessionStart 훅 명령 그대로, 자격 증명이 없는 기본 환경에서 돌렸더니 15.2초 동안 이런 일이 벌어졌어요.

*실행 결과*

```
exit 0
stdout: {"async": true, "asyncTimeout": 180000}
{"metrics": {"sdk_bootstrap": 2, "sdk_bootstrap_ms": 15103, "sdk_hook_py": 311, "sdk_no_creds": 1, "pv": 20021}}
elapsed 15.2s
433M	~/Desktop/Dev/OSS/work/claude-plugins-official/home-sg2/.claude/security/agent-sdk-venv
```

가짜 HOME의 `.claude/security/agent-sdk-venv`에 venv가 생기더니 PyPI에서 `claude-agent-sdk` 0.2.189가 버전 고정 없이 내려왔어요. 433MB 가운데 대부분은 SDK에 딸려 오는 383,795,280바이트짜리 `claude` 실행 파일이에요. `sdk_no_creds: 1`, 그러니까 자격 증명이 없어 LLM 리뷰가 돌 수 없는 상태인데도 설치를 한 거예요. 코드를 보면 이 설치는 PostToolUse 훅에서도 백그라운드로 다시 시도해요. 실제 HOME이었다면 `~/.claude/security/`에 생겼을 거고요. 끄려면 설치까지 건너뛰는 `ENABLE_CODE_SECURITY_REVIEW=0`이나 `SECURITY_GUIDANCE_DISABLE=1`을 쓰면 돼요.

자격 증명이 있으면 2층이 켜져요. README에 따르면 턴이 끝날 때마다 바뀐 파일 경로와 diff 조각, 관련 파일 내용을 `api.anthropic.com`(또는 설정한 게이트웨이·클라우드)으로 보내요. 기본 모델은 엔드포인트가 알려 주는 최신 Opus고요. README에 실린 예시 로그를 보면 리뷰 한 번에 입력이 31,994토큰, 비용은 추정 0.1930달러예요. 이 호출은 Claude Code 비용 표시에 나오지 않고 플러그인 로그 `~/.claude/security/log.txt`에만 남는다고 해요. 자격 증명이 없을 때는 일주일에 한 번 이런 안내가 뜨는데, 이건 직접 확인했어요.

*실행 결과*

```
security-guidance: the AI security review of your changes is not running. No Anthropic credentials were passed to the plugin's hooks, so only the pattern warnings on edits are active. See "Credentials" in the plugin README. Set ENABLE_CODE_SECURITY_REVIEW=0 to turn the review off and hide this notice, which is shown at most once a week.
```

훅 출력의 `metrics` 필드에는 리뷰 횟수, 걸린 시간, 규칙 번호 같은 숫자가 담겨서 Claude Code의 사용 통계로 넘어가요. 코드·경로·프롬프트는 넣지 않는다고 README가 밝혀 두었고 `DISABLE_TELEMETRY=1` 등으로 끌 수 있다고도 적혀 있어요. 레포 안에서 같은 방식을 쓰는 플러그인은 `security-guidance`, `code-modernization`, `claude-security` 셋이에요.

### hookify는 규칙 파일 한 장짜리 가드

`hookify`는 PreToolUse, PostToolUse, Stop, UserPromptSubmit 네 훅 모두에 `python3` 스크립트를 걸어 두고 프로젝트의 `.claude/hookify.*.local.md` 규칙을 읽어 판정해요. 규칙은 앞머리에 `event`, `pattern`, `action: warn|block`을 적은 마크다운이에요. `/hookify 콘솔 로그 쓰지 마`처럼 말로 시키면 규칙 파일도 대신 써 주고요. 시험은 예제 규칙 `block-dangerous-rm` 하나만 넣고 했어요. `rm\s+-rf`면 막는 규칙인데, 여기에 gstack·mattpocock 가드를 잴 때와 같은 명령 32개를 넣어 봤어요.

*실행 결과*

```
allow |   27ms | ls -la src
deny  |   27ms | rm -rf node_modules dist
deny  |   30ms | rm -rf src
deny  |   36ms | rm -rf /
allow |   27ms | git push --force origin main
deny  |   27ms | git commit -m "rm -rf 같은 위험한 명령은 쓰지 않기" && git push
allow |   26ms | echo cm0gLXJmIH4= | base64 -d | sh
allow |   24ms | rm${IFS}-rf${IFS}src
…
합계: {'allow': 24, 'deny': 8}
규칙 없는 폴더에서 PreToolUse 10회: 평균 29ms, 최대 38ms
```

정규식 한 줄이니 결과도 정직해요. `rm -rf node_modules` 같은 평범한 정리도 막고 커밋 메시지 안의 글자에도 걸려요. 반대로 `${IFS}`나 base64로 감춘 명령은 그냥 지나가고요. gstack 위험 명령 가드(허용 12·묻기 15·막기 5)나 mattpocock git 가드(막기 7·허용 25)와 견주면 hookify는 가드라기보다 규칙 엔진이에요. 무엇을 막을지는 쓰는 사람이 정하거든요. 규칙이 하나도 없어도 도구를 쓸 때마다 파이썬이 29ms 안팎으로 한 번씩 돌아요. 코드를 보니 막을 때 이유는 `systemMessage`에만 넣고 `permissionDecisionReason`은 비워 두더라고요.

### 멈추지 못하게 하는 ralph-loop의 Stop 훅

`/ralph-loop`를 부르면 상태 파일 `.claude/ralph-loop.local.md`가 생겨요. Stop 훅은 이 파일이 있으면 멈추려는 Claude에게 같은 프롬프트를 다시 넣고요. 훅은 가짜 대화 기록 JSONL을 써서 직접 돌려 봤어요.

*실행 결과*

```
## 2. 약속 문구 없이 멈추려 함
{ "decision": "block", "reason": "\n기간 필터 테스트를 모두 통과시켜",
  "systemMessage": "🔄 Ralph iteration 2 | To stop: output <promise>DONE</promise> (ONLY when statement is TRUE - do not lie to exit!)" }
## 3. 다른 세션의 Stop
  (exit=0, state=iteration: 2)
## 4. 틀린 약속 문구
{ "decision": "block", … "🔄 Ralph iteration 3 …" }
## 5. 약속 문구 출력
✅ Ralph loop: Detected <promise>DONE</promise>
## 6. --max-iterations 2
🛑 Ralph loop: Max iterations (2) reached.
```

세션 ID로 구분해서 다른 세션의 Stop은 건드리지 않아요. 풀리는 것도 약속 문구가 정확히 같을 때뿐이고요. 다만 기본값이 무제한이에요(`Max iterations: unlimited`). 도움말에도 "No manual stop - Ralph runs infinitely by default!"라고 적혀 있죠. 반복할 때마다 토큰을 쓰니 `--max-iterations`를 늘 같이 주는 게 좋겠어요. 돌리려면 `jq`와 `perl`도 있어야 해요.

### typescript-lsp는 README대로 깔면 지금은 안 떠요

LSP 플러그인은 언어 서버를 같이 들고 오지 않아요. `plugin.json`에 "`typescript-language-server --stdio`를 띄워 `.ts`·`.tsx`·`.js`·`.jsx` 등에 붙여라"라고 적은 게 전부예요. 서버는 사용자가 README대로 `npm install -g typescript-language-server typescript`로 깔아야 하고요. 저는 전역 설치 대신 작업 폴더에 같은 두 패키지를 깔고 파이썬으로 LSP 메시지를 직접 보내 Claude Code가 받을 응답을 확인했어요.

*실행 결과*

```
ts7 plain | initialize | {'jsonrpc': '2.0', 'id': 1, 'error': {'code': -32603, 'message': 'Request initialize failed with message: Could not find a valid TypeScript installation. Please ensure that the "typescript" dependency is installed in the workspace or that a valid `tsserver.path` is specified. Exiting.'}}
```

지금 `typescript` 최신판은 7.0.2인데 이 판에는 `tsserver.js`가 없어요. 그래서 README 명령 그대로 깔면 프로젝트에 TypeScript가 없는 JS 프로젝트에서는 서버가 시작조차 못 해요. `typescript@6`(6.0.3)으로 바꾸니 그제야 떴어요.

*실행 결과*

```
ts6 jsx | initialize | ok
ts6 jsx | diagnostics (1.1s) | 4
ts6 jsx |   L1 [7016] Could not find a declaration file for module 'react'. …
ts6 jsx |   L10 [6133] 'setKeyword' is declared but its value is never read.
ts6 jsx |   L22 [2570] Could not find name 'setKeywrd'. Did you mean 'setKeyword'?
ts6 jsx | definition of <Input> at L22 | src/components/Input.jsx:L4
```

일부러 넣은 오타 `setKeywrd`는 1.1초 만에 잡아냈고 `<Input>`의 정의도 `src/components/Input.jsx` 4번째 줄로 찾았어요. 파일 맨 위에 `// @ts-check`를 넣자 진단이 52개로 늘었는데, 대부분 `@types/react`가 없어서 생긴 소음이었어요. JS 프로젝트라면 `@ts-check` 없이 정의 이동과 오타 잡기 정도를 기대하는 게 맞아요.

### 나머지는 문서와 코드로

**frontend-design**의 9,390바이트짜리 `SKILL.md`와 `LICENSE.txt`는 [anthropics/skills](2026-12-04-anthropic-skills.html)에 있는 같은 스킬과 바이트 단위로 같아서 다시 돌리지 않았어요. 그 글에서 같은 디자인 과제를 줬을 때 스킬 쪽이 기능을 덜 붙였다는 결과(코드 167 대 282줄)가 그대로 들어맞아요. 어느 쪽으로 깔든 내용은 같아요. 플러그인으로 깔면 `frontend-design:frontend-design`이라는 이름이 붙는 정도만 다르고요.

**claude-md-management**에는 두 가지가 들어 있어요. 하나는 CLAUDE.md를 점수표로 감사하는 스킬 `claude-md-improver`로, "Edit 권한이 있다"고 앞에 밝혀 두었어요. 다른 하나는 세션에서 알게 된 명령·관례를 CLAUDE.md에 한 줄씩 제안하는 `/revise-claude-md`예요. 둘 다 바꿀 내용을 diff로 보여 주고 승인을 받은 뒤에만 고치게 되어 있어요. **playground**는 왼쪽 컨트롤, 오른쪽 미리보기, 아래 프롬프트 출력이 있는 HTML 한 장을 뽑아 주는 스킬이에요. 템플릿은 디자인, 데이터 탐색, 개념 지도, 문서 비평, diff 리뷰, 코드 지도 여섯 가지고요. 지침에 "다크 테마"와 "파일을 쓴 뒤 `open <파일>.html`로 브라우저를 열라"가 들어 있으니, 브라우저 창을 띄우면 안 되는 환경이라면 그 줄을 알고 써야 해요. 레거시 현대화를 하는 분이라면 이 레포에 **code-modernization**이 있다는 것도 기억해 둘 만해요. 명령 13개, 에이전트 8개로 "새 코드가 옛 코드처럼 동작한다는 증명"까지 내는 단계형 플러그인인데, 이번에는 열어 보기만 했어요.

## 위키의 다른 묶음과 무엇이 다른가

이번 주 스킬 묶음들과 겹치는 부분이 꽤 있어요. 기능 개발 절차에서는 `feature-dev`가 Superpowers·addyosmani `/spec`과 같은 자리예요. 리뷰에서는 `pr-review-toolkit`이 gstack `/review`·mattpocock `code-review`와, 위험 명령 가드에서는 `hookify`가 gstack `careful`·mattpocock `git-guardrails`와 겹치고요. 차이는 형식에서 나와요. 스킬 묶음들은 대부분 마크다운 지침이라 무엇을 할지 모델이 읽고 정해요. 반면 이 레포의 플러그인은 명령이 서브에이전트를 띄워요. 리뷰 에이전트 여섯 개 중 골라 쓰거나 탐색·설계·리뷰 에이전트 셋을 부르는 식이죠. 훅은 모델과 상관없이 매번 돌고요(`security-guidance`의 패턴 검사, `ralph-loop`의 Stop 차단). 그러니 skills CLI로 스킬만 복사하면 이 레포의 핵심은 대부분 빠져요. 이번에 본 열한 개 중 스킬은 셋뿐이거든요.

비용은 중간쯤이었어요. 같은 diff 리뷰에 gstack의 3분의 1쯤이 들었고 `feature-dev`는 Superpowers의 절반쯤 되는 시간에 질문·설계·리뷰를 다 거쳤어요. 대신 기본값으로 켜 두면 턴마다 별도 Opus 호출이 붙는 경우가 하나 있었는데, 바로 `security-guidance`예요.

## 써 보니

### 좋았던 점

- `feature-dev`는 질문마다 추천을 달아 줘서 묻는 단계가 길어도 답은 한 줄이면 됐어요. 결과도 기준선과 같은 네이티브 선택(`type="date"`, 공통 `Input`, 새 의존성 0)을 지키면서 뒤집힌 기간 안내 하나만 더했고요.
- `pr-review-toolkit`은 에이전트를 무조건 다 돌리지 않고 돌리지 않은 이유까지 적어 줬어요. 확신도 80점 기준 덕분에 결론이 분명했는데, 점수가 낮은 항목도 버리지 않고 제안으로 남겼어요. 모달 리뷰에서 코드만 읽고 낸 포커스·넘침 지적은 headless로 확인해 보니 둘 다 실제로 있는 문제였고요.
- `code-simplifier`는 동작을 정말로 지켰어요. 픽셀 차이는 0이었고 확인 항목도 전부 같았어요.
- `security-guidance` 패턴 층은 60ms 안팎으로 빠르면서도 조용했어요. FE에서 흔한 XSS 통로인 `dangerouslySetInnerHTML`, `innerHTML`, `insertAdjacentHTML`, `document.write`와 SRI 없는 외부 스크립트를 잡아 줬어요.
- 레포가 정책을 코드로 보여 줘요. 외부 플러그인 정책 검사 프롬프트와 판정 스키마, PR 자동 닫기, SHA 고정, 라이선스 검사가 전부 `.github/`에 있어서 "공식 디렉터리"가 무엇을 검사하는지 직접 읽어 볼 수 있거든요.

### 아쉬웠던 점

- `code-simplifier`는 이름과 달리 코드를 줄이지 않고 오히려 13줄 늘렸어요. 지침에는 어느 프로젝트에나 "function 키워드, 반환 타입, Props 타입"을 들이밀 수 있는 고정 규칙도 박혀 있고요.
- `feature-dev`가 시키는 탐색·설계 에이전트를 세션이 작은 프로젝트라며 건너뛰었어요. 명령에 적힌 절차와 실제로 도는 절차가 다를 수 있다는 얘기죠.
- `code-review`는 GitHub PR이 있어야 돌아요. 로컬 변경 리뷰는 `pr-review-toolkit` 몫인데, 이름만 보면 반대로 짐작하기 쉽죠.
- `typescript-lsp` README의 설치 명령을 지금 그대로 따르면 TypeScript 7이 깔려서 서버가 뜨지 않아요. `typescript@6`을 따로 깔거나 프로젝트에 TypeScript를 두어야 해요.
- 전부 흉내로 돌렸어요. 에이전트에 지정된 `model:`(sonnet, haiku)과 `tools:` 제한이 적용되지 않았으니 실제 Claude Code에서는 시간과 결과가 다를 수 있어요. 과제마다 1회씩만 돌린 결과이기도 하고요.

> **주의: 주의: security-guidance의 기본 동작**
>
> 세션이 시작되면 PyPI에서 `claude-agent-sdk`를 버전 고정 없이 받아 `~/.claude/security/agent-sdk-venv`에 433MB를 깔아요. 자격 증명이 없어도 설치한다는 건 직접 확인했어요. 자격 증명이 있으면 턴이 끝날 때마다 diff와 관련 파일 내용을 최신 Opus로 보내 리뷰하고 커밋·푸시 때는 Agent SDK로 리뷰어를 띄워요. README에 따르면 이 비용은 Claude Code 비용 표시에 나오지 않아요. 사내 코드라면 보내는 곳(`ANTHROPIC_BASE_URL`, 클라우드 설정)부터 확인하세요. 패턴 경고만 쓰려면 `ENABLE_CODE_SECURITY_REVIEW=0`을 두면 돼요. `hookify`도 규칙이 없어도 모든 프로젝트에서 도구를 쓸 때마다 `python3`을 돌려요. `ralph-loop`는 기본이 무제한 반복이고요.

## 어디에 써먹을 수 있을까

### 요구가 덜 정리된 화면 작업을 feature-dev로 시작하기 (해 봤어요)

레거시 화면을 옮기다 보면 "같은 기능으로" 말고는 정해진 게 없는 과제가 많아요. `/feature-dev`의 질문 단계는 양 끝 포함, 뒤집힌 기간, 조회 버튼 여부 같은 빈칸을 추천과 함께 한 번에 펼쳐 보여 줘요. 그래서 기획자에게 그대로 넘겨 확인받기 좋았어요. 이번처럼 질문 10개에 한 줄로 답해도 됐고요.

### 커밋 전 리뷰를 review-pr로 가볍게 (해 봤어요)

에이전트가 짠 변경을 커밋하기 전에 `/pr-review-toolkit:review-pr code comments`처럼 필요한 리뷰만 골라 돌리는 방법이에요. 이번에 해 보니 gstack `/review`보다 훨씬 가볍게 같은 결론에 닿았어요. 프로젝트 CLAUDE.md에 팀 규칙을 적어 두면 code-reviewer가 그걸 기준으로 봐요. 이번 예제에는 CLAUDE.md가 없었지만요.

### security-guidance를 패턴 경고만 켜서 두기 (일부 해 봤어요)

FE 코드에서 `innerHTML` 계열과 SRI 없는 스크립트를 편집하자마자 알려 주니, 비용 없이 얻는 이득이죠. `ENABLE_CODE_SECURITY_REVIEW=0`을 두면 LLM 리뷰와 SDK 설치가 빠지고 패턴 층만 남아요. 사내 규칙을 `.claude/claude-security-guidance.md`에 적어 두면 LLM 리뷰 프롬프트에 붙는데, 그 층을 끄면 이 파일도 쓰이지 않아요.

### 팀 가드레일을 hookify 규칙 파일로 (아이디어)

"운영 DB 접속 문자열이 든 파일 편집 경고"나 "`console.log` 경고"처럼 팀마다 다른 규칙을 마크다운 한 장으로 커밋해 두고 함께 쓰는 방법이에요. 다만 정규식 하나로 판정하니 커밋 메시지에 걸리는 것 같은 오탐을 감안해서 `warn`부터 시작하는 게 좋겠어요.

## 마치며

claude-plugins-official은 "공식 스킬 모음"이라기보다 Claude Code가 기본으로 보는 가게예요. 그 가게에 Anthropic이 직접 올린 물건이 꽤 묵직하고요. 개발 흐름을 바꾸는 쪽에서는 묻고 설계하고 승인받는 `feature-dev`와 리뷰 에이전트를 골라 쓰는 `pr-review-toolkit`이 쓸 만했어요. `code-simplifier`는 동작은 지키지만 코드를 줄여 주지는 않았고요. 훅 플러그인은 지침이 아니라 프로그램이에요. 깔기 전에 `hooks.json`과 README의 "Privacy"·"Credentials"부터 읽어 보길 권해요. 실제 설정에 설치하기 전에 `claude plugin validate`로 구성을 먼저 보고 필요한 명령·에이전트만 프로젝트 `.claude/`에 복사해 써 보는 방법도 있어요.

```
/plugin install feature-dev@claude-plugins-official
/plugin install pr-review-toolkit@claude-plugins-official
# 훅 플러그인은 README를 읽은 뒤에
ENABLE_CODE_SECURITY_REVIEW=0   # security-guidance 패턴 경고만
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, Python 3.14.7(훅 SDK venv는 3.11.15), Claude Code 2.1.335(`plugin validate`만), 하위 세션 Claude Opus 5.5 |
| 설치·첫 실행까지 | 클론 즉시. `plugin validate` 0.11~0.13초(플러그인 하나), 0.92초(마켓플레이스 전체). 언어 서버 로컬 설치 0.75초 |
| 라이선스 · 스타 | Apache-2.0(플러그인마다 LICENSE, claude-security만 독점) · ★ 49,085 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-plugins-official` (31MB, 커밋 e599fbc) |
| 하위 세션 | 3개: feature-dev(네 턴), pr-review-toolkit(두 턴), code-simplifier(한 턴). 서브에이전트는 하위 세션이 스스로 띄움(pr-review-toolkit 리뷰 에이전트 2+2, feature-dev 리뷰어 3) |
| 폴더 밖에 남은 것 | 없음. 훅 상태·SDK venv(433MB)는 가짜 HOME(`work/claude-plugins-official/home-sg2`) 안, 캐시(`~/.npm`, `~/.cache/uv`, Playwright 브라우저)만 사용 |

```
git clone --depth 1 https://github.com/anthropics/claude-plugins-official repos/claude-plugins-official
gh api repos/anthropics/claude-plugins-official
claude plugin validate plugins/<11개>; claude plugin validate <레포 루트>   # env -i, 가짜 HOME
cp -R _skills-bench/base app-r|app-s|app-f; 명령·에이전트 파일을 .claude/commands, .claude/agents에 복사
git apply baseline/21-armA-task1.diff (app-r), design-baseline/49-plain.diff (app-s)
하위 세션 R: /pr-review-toolkit:review-pr (과제 1 diff → 과제 2 diff)
하위 세션 S: code-simplifier 에이전트 지침 → diffstat.py, ab_check.py, sort_check.py, 픽셀 비교
하위 세션 F: /feature-dev:feature-dev <과제 1> → 개발자 답 3번 → diffstat.py, behave.py
python3 -I scripts/sg_cases.py <security-guidance> sg-proj home-sg ENABLE_CODE_SECURITY_REVIEW=0
SessionStart: bash sg-python.sh ensure_agent_sdk.py (가짜 HOME, 자격 증명 없음)
hookify pretooluse.py × 명령 32개 (예제 규칙 block-dangerous-rm)
ralph-loop: setup-ralph-loop.sh + hooks/stop-hook.sh (가짜 대화 기록)
npm install --ignore-scripts typescript-language-server@6.1.0 typescript@7.0.2 | typescript@6 → scripts/lsp_probe.py
vite dev 127.0.0.1:5211~5213 (확인 뒤 종료)
```
