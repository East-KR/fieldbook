---
name: 2026-12-04-claude-plugins-official
description: "원문 글: Claude Code 공식 플러그인 11종, 질문형 설계와 코드 리뷰가 가장 실용적. anthropics/claude-plugins-official은 Claude Code에 기본 내장된 공식 플러그인 마켓플레이스입니다. 명령, 에이전트, 스킬, 훅, LSP 설정을 담은 Anthropic 자체 플러그인 43개와 커밋 고정된 외부 플러그인 목록이 한 저장소에 묶여 있습니다."
metadata:
  type: "article"
  title: "Claude Code 공식 플러그인 11종, 질문형 설계와 코드 리뷰가 가장 실용적"
  date: "2026-12-04"
  repo: "anthropics/claude-plugins-official"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "서브에이전트", "코드 리뷰", "에이전트 보안"]
  reading_minutes: 26
  byline: "github.com/anthropics/claude-plugins-official 읽는 데 26분 커밋 e599fbc (2026-12-02)"
  human_page: "../../site/2026-12-04-claude-plugins-official.html"
---

# Claude Code 공식 플러그인 11종, 질문형 설계와 코드 리뷰가 가장 실용적

anthropics/claude-plugins-official은 Claude Code에 기본 내장된 공식 플러그인 마켓플레이스입니다. 명령, 에이전트, 스킬, 훅, LSP 설정을 담은 Anthropic 자체 플러그인 43개와 커밋 고정된 외부 플러그인 목록이 한 저장소에 묶여 있습니다.

## 요약

Claude Code에 기본 내장된 공식 플러그인 마켓플레이스 저장소입니다. FE 실무와 밀접한 11개 플러그인을 선별해 동일 주문 조회 화면과 로컬 훅 실행으로 검증한 결과 `feature-dev`와 `pr-review-toolkit`의 실효성이 높았고 실행형 훅 플러그인은 사전 설정 확인이 필수였습니다.

**판정: 기능 개발 및 로컬 PR 리뷰 플러그인 선별 도입 권장** 요구사항을 먼저 구체화하는 `feature-dev`와 결함 검출력이 뛰어난 `pr-review-toolkit`은 바로 도입할 만합니다. `security-guidance`는 외부 전송을 끄고 정규식 경고만 쓰는 설정이 안전하며 본 검증은 호스트 보호를 위해 하위 세션 모사로 각 1회씩 수행했습니다.

### 공식 마켓플레이스 등록 구조와 4가지 플러그인 작동 층위

1. **통합 카탈로그 관리**: `marketplace.json`에 316개가 등재되어 있으며 외부 261개는 커밋 SHA로 고정됩니다.
2. **매니페스트 기반 조합**: `plugin.json` 옆에 명령, 에이전트, 스킬, 훅, LSP 설정을 필요한 만큼 붙입니다.
3. **다중 서브에이전트 호출**: `/feature-dev`나 `review-pr` 명령이 역할별 전문 에이전트를 분기 실행합니다.
4. **생명주기 훅 상시 구동**: 모델 판단과 무관하게 편집 시 패턴 검사나 종료 시 diff 리뷰 스크립트가 돕니다.

### 단순 마크다운 지침과 다른 실행형 공식 플러그인 11종을 직접 검증했습니다

여러 외부 스킬 묶음의 설치 경로로 쓰이던 공식 마켓플레이스 자체와 Anthropic이 직접 제작한 내부 플러그인들을 분석했습니다.

문서만 담긴 스킬 저장소와 달리 서브에이전트 분기 호출과 파이썬 훅 실행, 언어 서버 연동이 결합되어 있어 동일 주문 화면 과제와 스크립트 단독 실행으로 실제 동작을 측정했습니다.

- 316 개: `marketplace.json` 전체 등재 수, 외부 SHA 고정 261개 포함
- 43 개: 저장소 내부 수록 플러그인 수, 이번 직접 분석 대상은 11개
- 32 / 45 / 56 개: 내부 플러그인에 포함된 슬래시 명령, 에이전트, 스킬 수
- 21 / 12 개: 내부 플러그인의 훅 이벤트와 LSP 언어 서버 설정 수

### `feature-dev`는 코드 작성 전에 권장안이 달린 질문 10개로 빈틈을 메웠습니다

주문일 기간 필터 과제를 맡기자 코드 없이 경계 조건과 역전 기간 처리 등 10개 질문과 추천 기본안을 먼저 제시해 한 줄 답변만으로 빠르게 설계를 확정했습니다.

기준선 7개 동작을 모두 지키면서 역전 기간 경고 문구를 추가했으나 소규모 앱이라는 이유로 지침상의 탐색 및 설계 서브에이전트 기동은 스스로 생략했습니다.

1. **명확화 질문 10개**: 87.4초 만에 코드 없이 질문과 항목별 추천안을 먼저 제시했습니다.
2. **설계안 3종 비교**: 86.6초 뒤 최소 변경안 등 3개 대안을 표로 비교해 승인을 받았습니다.
3. **구현 및 3중 리뷰**: 151.8초 동안 36줄을 구현하고 리뷰 서브에이전트 3개를 돌렸습니다.
4. **최종 요약 종료**: 경미 지적 확인 후 16.8초 만에 변경 요약을 남기고 마쳤습니다.

*[그림] feature-dev 결과물에서 역전된 날짜 입력 시 표시되는 경고 문구로 1턴 질문 6번의 추천안이 반영된 화면입니다.*

### `pr-review-toolkit`은 gstack의 3분의 1 시간으로 동일 diff에서 같은 결론을 냈습니다

변경 파일 성격을 보고 6종 에이전트 중 필요한 것만 고르는 `review-pr`에 기준선 날짜 필터 12줄 diff를 넘겨 기존 리뷰 도구 두 종과 비교했습니다.

code-reviewer와 comment-analyzer 2개만 선별 호출해 생략 사유를 밝히고 블로커 없음 및 제안 2건으로 앞선 두 도구와 동일한 결론에 도달했습니다.

- 221 초: `pr-review-toolkit` 소요 시간, 블로커 0건 및 제안 2건
- 605 초: 동일 12줄 diff를 검토한 gstack `/review` 소요 시간
- 113 초: 동일 12줄 diff를 검토한 mattpocock `code-review` 소요 시간

### 52줄 취소 모달 diff에서는 브라우저 없이 포커스 유실과 10px 넘침을 잡아냈습니다

연이어 취소 확인 모달 52줄 diff 검토를 맡기자 701.2초 동안 정밀 분석을 수행하며 취소 확정 직후의 `body` 포커스 유실과 408px 미만 화면의 10px 가로 넘침 두 가지를 지적했습니다.

헤드리스 Chromium으로 실측 대조한 결과 두 결함 모두 실제 화면에서 그대로 재현되어 정적 독해 기반 리뷰의 높은 정확도를 확인했습니다.

*[그림] 390px 모바일 폭에서 확인한 기준선 취소 모달로 리뷰어가 코드 수치만으로 짚어낸 우측 10px 잘림이 그대로 나타납니다.*

### `code-simplifier`는 스크린샷 픽셀 차이 0을 지켰으나 코드 길이는 13줄 늘렸습니다

기능이 많이 붙은 디자인 기준선 산출물에 실행하자 중첩 삼항식을 `if`문으로 풀고 행 컴포넌트를 분리해 가독성을 정돈했으나 전체 순수 코드는 282줄에서 295줄로 늘어났습니다.

전후 스크린샷 4장의 픽셀 차이 0과 13개 세부 시나리오 일치를 완벽히 지켰으나 지침 내에 `function` 키워드 선호 규칙이 고정되어 있어 화살표 함수 표준 팀에서는 주의가 필요합니다.

- 282 → 295 줄: `code-simplifier` 실행 전후의 순수 코드 줄 수 변화, 1회
- 0 픽셀: 리팩터링 전후 4개 화면 상태 스크린샷의 픽셀 차이
- 146.3 초: 리팩터링 완료까지 걸린 시간, 도구 호출 16회

### `security-guidance`는 60ms 패턴 경고가 유용하나 기본 설정에서 433MB를 자동 설치합니다

훅 스크립트 단독 실행 결과 1층 정규식 검사는 `innerHTML` 등 위험 샘플 13개 중 11개를 약 60ms 만에 정확히 경고했습니다.

그러나 기본 설정의 SessionStart 훅은 인증이 없어도 PyPI에서 `claude-agent-sdk`를 받아 433MB 가상환경을 만들고 인증 시 매 턴 diff를 최신 Opus로 보내므로 로컬 패턴만 쓰려면 차단 환경변수가 필수입니다.

**1층 로컬 정규식 경고**

- 위험 코드 샘플 13개 중 11개 검출, 건당 약 60ms
- 안전 코드 및 마크다운 문서 언급에는 오탐 없음
- `ENABLE_CODE_SECURITY_REVIEW=0`으로 단독 사용 가능
- 하드코딩 비밀키 정규식은 빠져 있어 미검출됨

**기본 설정 SessionStart 및 Stop 동작**

- 인증 유무와 무관하게 PyPI에서 버전 미고정 SDK 수신
- `~/.claude/security/` 아래 433MB 가상환경 자동 생성
- 인증 존재 시 매 턴 종료마다 diff를 최신 Opus로 전송
- 백그라운드 리뷰 비용이 기본 비용 표시기에 합산되지 않음

아울러 `typescript-lsp`는 현재 npm 최신판인 TypeScript 7에 `tsserver.js`가 없어 `typescript@6` 지정이 필요했고 `ralph-loop`는 기본 반복 횟수가 무제한이므로 상한 옵션 지정을 권합니다.

### 검증 결과 요약

**된 것**

- `feature-dev`가 질문 10개마다 추천안을 제시해 빠른 설계 합의와 예외 처리를 이끎
- `pr-review-toolkit`이 브라우저 없이 모달 포커스 유실과 10px 넘침 결함을 정확히 포착함
- `code-simplifier`가 스크린샷 픽셀 차이 0으로 외부 동작을 완벽히 보존함
- `security-guidance` 정규식 층이 60ms 안팎으로 주요 프런트엔드 XSS 패턴을 경고함

**안 된 것과 아쉬운 점**

- `code-simplifier`가 코드 축약 대신 13줄을 늘리고 `function` 선언문을 고정 선호함
- `security-guidance` 기본값이 무인증 상태에서도 433MB SDK 가상환경을 자동 설치함
- `typescript-lsp` 공식 설치 명령이 최신 TypeScript 7과 호환되지 않아 기동 실패함

### 도입 적합 상황

**적합한 경우**

- 커밋 전 로컬 변경분을 다각도 서브에이전트로 점검하고 싶을 때
- 요구사항이 덜 정리된 화면 개발을 명확화 질문부터 시작하고 싶을 때

**맞지 않는 경우**

- 전체 코드 줄 수를 줄여 주는 압축 도구를 기대하는 경우
- 원격 PR 전용인 `code-review` 플러그인으로 로컬 미커밋 diff를 보려는 경우

### 활용 시나리오

- **명세가 모호한 레거시 화면 이관 과제를 시작할 때** [직접 확인]: `/feature-dev`가 경계값과 예외 처리 빈칸 10개를 추천안과 함께 뽑아 주어 한 줄 응답만으로 안전하게 설계를 확정했습니다.
- **커밋 전에 로컬 UI 변경분을 정밀 리뷰할 때** [직접 확인]: `/pr-review-toolkit:review-pr`이 필요한 에이전트만 골라 기동하며 모달 포커스 유실과 10px 넘침까지 코드만으로 잡아냈습니다.
- **외부 전송 없이 프런트엔드 XSS 패턴 경고만 켤 때** [일부 확인]: `ENABLE_CODE_SECURITY_REVIEW=0` 설정으로 SDK 설치와 Opus 전송을 막고 60ms 로컬 정규식 경고만 활용하는 구성을 확인했습니다.
- **팀 고유 금지 규칙을 마크다운 파일로 공유할 때** [아이디어]: `hookify`로 `console.log`나 민감 문자열 편집 경고를 저장소에 커밋해 쓰는 구상이며 오탐 방지를 위해 `warn` 모드가 알맞습니다.

### 설치 전 확인 사항

- [중간] `security-guidance`는 인증이 없어도 세션 시작 시 PyPI에서 버전 미고정 `claude-agent-sdk`를 받아 433MB 가상환경을 생성합니다.
- [중간] 인증 환경에서 `security-guidance`는 매 턴 diff를 최신 Opus로 보내며 이 비용은 기본 비용 표시기에 나타나지 않습니다.
- [낮음] `hookify`는 규칙이 없어도 매 도구 호출마다 파이썬을 띄우며 `ralph-loop`는 기본값이 무제한 반복입니다.

### 실무 활용도가 높은 플러그인 선별 설치 예시

훅 포함 플러그인은 설치 전 반드시 `hooks.json`과 문서의 외부 전송 조건을 먼저 확인하기를 권합니다.

```
/plugin install feature-dev@claude-plugins-official
/plugin install pr-review-toolkit@claude-plugins-official
# security-guidance 도입 시 외부 전송 및 SDK 설치 차단 환경변수
ENABLE_CODE_SECURITY_REVIEW=0
```

## 세 줄 요약

- 단순 스킬 모음이 아니라 통합 마켓플레이스입니다. `marketplace.json`에 등록된 316개 항목 중 55개는 저장소 내부 폴더인 Anthropic 자체 플러그인 41개와 `external_plugins/` 14개이며, 나머지 261개는 외부 GitHub 저장소를 특정 커밋 SHA로 가리킵니다. 내부 플러그인 43개를 전수 집계한 결과 슬래시 명령 32개, 에이전트 45개, 스킬 56개, 훅 이벤트 21개, LSP 설정 12개가 확인되었고 외부 플러그인 신규 접수는 현재 claude.ai/directory/manage 전용으로 전환되어 이 저장소에 열면 자동 종료됩니다.
- 동일한 React 주문 화면에 세 가지 핵심 플러그인을 실행했습니다. `/feature-dev`는 코드 작성 전 질문 10개와 설계안 3개를 먼저 제시해 승인을 받았으며 기준선 11줄보다 긴 36줄 코드로 역전 기간 오류 안내까지 추가했습니다. `/pr-review-toolkit:review-pr`는 12줄 날짜 필터 diff를 221초 동안 검토해 블로커 없음 및 제안 2건으로 gstack `/review` 605초, mattpocock `code-review` 113초와 동일한 결론을 냈고, 이어진 취소 모달 diff에서는 브라우저 실행 없이 취소 후 body 포커스 유실과 408px 미만 뷰포트의 10px 넘침 결함을 정확히 잡아냈습니다. `code-simplifier`는 헤드리스 검증과 스크린샷 픽셀 차이를 0으로 보존했으나 코드는 오히려 13줄 늘어났습니다.
- 훅 플러그인은 샘플 입력으로 직접 구동했습니다. `security-guidance`의 정규식 패턴 층은 위험 코드 샘플 13개 중 11개를 약 60ms 만에 검출했으나 세션 시작 시 자격 증명이 없어도 PyPI에서 버전 미고정 `claude-agent-sdk`를 내려받아 `~/.claude/security/`에 433MB 가상환경을 생성하고 자격 증명이 있으면 매 턴 diff를 최신 Opus로 전송합니다. FE 실무에서 즉시 쓸 만한 항목은 `feature-dev`, `pr-review-toolkit`, 그리고 `ENABLE_CODE_SECURITY_REVIEW=0`을 적용한 `security-guidance` 세 가지입니다.

이번 시리즈에서는 [mattpocock](2026-12-04-mattpocock-skills.html), [Superpowers](2026-12-04-superpowers.html), [gstack](2026-12-04-gstack.html), [Anthropic 예제 스킬](2026-12-04-anthropic-skills.html) 등 여섯 개 에이전트 스킬 묶음을 동일 예제 앱으로 비교했습니다. 그 과정에서 안내된 공통 설치 경로가 바로 `/plugin install 이름@claude-plugins-official`이었습니다. 외부 묶음들이 등재된 기반 마켓플레이스 자체와 Anthropic이 직접 제작해 수록한 공식 플러그인들을 정면으로 분석했습니다.

이 저장소는 마크다운 지침만 모아 둔 일반 스킬 저장소와 작동 방식이 다릅니다. 슬래시 명령이 복수의 전문 서브에이전트를 분기 호출하고 생명주기 훅이 파일 편집마다 파이썬 코드를 실행하며 LSP 설정이 외부 언어 서버 프로세스를 연결합니다. 따라서 단순 목록 정리 대신 FE 실무와 밀접한 11개 플러그인을 선별해 동일 주문 조회 화면에 적용하고 훅 스크립트와 언어 서버를 직접 구동해 검증했습니다.

## 내부 플러그인 43개와 SHA 고정 외부 목록 261개의 마켓플레이스 구조

저장소 루트는 190,756바이트 크기의 `.claude-plugin/marketplace.json`, 자체 플러그인이 담긴 `plugins/`, 초기 등재된 외부 항목 및 Discord나 Telegram 채널 플러그인이 담긴 `external_plugins/`, 검증 워크플로가 담긴 `.github/` 네 축으로 구성됩니다. 기본 라이선스는 Apache 2.0이며 CI가 `plugins/` 하위 폴더별 라이선스 파일을 강제하되 독점 라이선스인 `claude-security` 하나만 예외로 둡니다. 2026-12-04 기준 스타는 49,085개입니다.

개별 플러그인은 단일 디렉터리이며 유일한 필수 파일은 `.claude-plugin/plugin.json` 매니페스트입니다. 그 옆에 슬래시 명령용 `commands/`, 서브에이전트 정의용 `agents/`, 지침용 `skills/`, 이벤트 훅 `hooks/hooks.json`, MCP 설정 `.mcp.json` 중 필요한 요소만 조합해 넣습니다. LSP 플러그인은 별도 코드 파일 없이 `plugin.json` 내부의 `lspServers` 선언 몇 줄만으로 구성되며 내부 43개 플러그인의 자산 분포는 아래와 같습니다.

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

이번에 검증한 11개 플러그인의 구성과 실제 수행 범위를 한 표로 정리했습니다.

| 플러그인 | 포함 구성 요소 | 핵심 역할 | 검증 수행 범위 |
| --- | --- | --- | --- |
| feature-dev | 명령 1, 에이전트 3 | 탐색, 질문, 설계안 제시, 승인 후 구현, 3중 리뷰, 요약의 7단계 기능 개발 | 공통 과제 1 전 과정 하위 세션 실행 |
| pr-review-toolkit | 명령 1, 에이전트 6 | 변경 성격을 판별해 일반, 주석, 테스트, 오류 처리, 타입, 다듬기 리뷰 에이전트를 선별 호출 | 기준선 diff 2종 하위 세션 리뷰 |
| code-review | 명령 1 | GitHub PR을 복수 에이전트로 교차 검토해 검증된 결함만 추출하며 `--comment` 시 댓글 등록 | 문서 및 코드 점검, `gh pr` 전용 |
| code-simplifier | 에이전트 1 | 외부 동작을 보존한 채 최근 수정된 코드의 가독성만 정돈 | 디자인 기준선 산출물 하위 세션 실행 |
| frontend-design | 스킬 1 | 상투적인 AI 기본 양식을 피하도록 유도하는 프런트엔드 디자인 지침 | anthropics/skills 수록본과 바이트 대조 |
| security-guidance | 훅 4종, 파이썬 15,830줄 | 파일 편집 시 정규식 경고, 턴 종료 시 LLM diff 리뷰, 커밋 및 푸시 시 에이전트 보안 리뷰 | 샘플 입력 주입 훅 스크립트 직접 실행 |
| hookify | 명령 4, 에이전트 1, 스킬 1, 훅 4종 | `.claude/hookify.*.local.md` 마크다운 파일로 사용자 정의 정규식 훅 생성 | 예제 규칙 기반 명령 32개 판정 실측 |
| ralph-loop | 명령 3, Stop 훅 | 세션 종료 시도 시 동일 프롬프트를 재주입해 목표 달성까지 반복 구동 | 모의 전사 JSONL 기반 Stop 훅 실행 |
| typescript-lsp | `plugin.json` 내 `lspServers` | `typescript-language-server --stdio` 프로세스를 연결해 정의 이동과 정적 진단 제공 | 로컬 언어 서버 설치 후 LSP 직접 질의 |
| claude-md-management | 명령 1, 스킬 1 | CLAUDE.md 품질 점수 감사 및 세션 학습 내용 반영 제안 | 문서 및 지침 점검 |
| playground | 스킬 1, 템플릿 6 | 조작 컨트롤과 실시간 미리보기, 프롬프트 복사를 갖춘 단일 HTML 플레이그라운드 생성 | 문서 및 지침 점검 |

### 외부 PR 자동 차단과 야간 SHA 갱신 시 작동하는 정책 심사

README 최상단은 외부 플러그인 제출 창구가 claude.ai/directory/manage로 일원화되었으며 `marketplace.json` 내 외부 목록도 점진적으로 축소해 향후 Anthropic 자체 플러그인만 남길 예정임을 밝힙니다. 실제 `.github/workflows/close-external-prs.yml` 워크플로는 저장소 쓰기 권한이 없는 계정이 연 PR을 내용과 무관하게 즉시 닫고 안내 댓글을 남기도록 강제합니다.

현재 등재된 외부 항목 261개는 로컬 설치형인 `xcode` 단 하나를 제외하고 모두 특정 GitHub 커밋 SHA에 고정되어 있습니다. 매일 밤 SHA 갱신 PR이 생성될 때 `scan-plugins.yml`이 변경된 외부 플러그인을 대상으로 Claude 기반 자동 정책 심사를 수행하며 심사 기준문인 `.github/policy/prompt.md`는 단순 악성코드 탐지를 넘어 사용자 데이터 처리 책임을 엄격히 묻습니다. 예컨대 관련 없는 일반 프로젝트에서 조건 분기 없이 UserPromptSubmit이나 PreToolUse, PostToolUse 훅을 매번 실행하거나 문서에 고지하지 않은 텔레메트리를 전송하는 플러그인은 즉시 탈락 처리되며 타사 게이트웨이로의 인증 토큰 전달도 별도 심사합니다.

이 엄격한 정책 심사는 외부 저장소 항목에만 적용됩니다. 내부 `plugins/` 디렉터리 자산은 폴더 형식 검사인 `validate-plugin-folders.ts`와 라이선스 검사만 거치기 때문에 모든 프로젝트에서 무조건 PostToolUse 훅을 실행하는 자체 플러그인 `security-guidance`와 `hookify`는 해당 심사 대상에서 빠져 있습니다. 한편 2026-10-27 갱신된 공식 디렉터리 정책 문서는 최소 데이터 수집, 연동 도메인 소유권 증명, 작동 예시 프롬프트 3개 이상 제출, 은닉 및 인코딩 지시문 금지를 명시하고 있습니다.

## 격리 환경에서 수행한 핵심 플러그인 실측 검증

대상 웹앱은 시리즈 공통 예제인 React 19 및 Vite 8 기반 주문 조회 화면 `order-admin`으로 사내 공통 컴포넌트 `Button`과 `Input`, 주문 10건을 담고 있습니다. 호스트의 `~/.claude` 설정 오염을 막기 위해 실제 `/plugin install`은 실행하지 않고 필요한 명령과 에이전트 마크다운 파일만 예제 사본의 `.claude/commands/` 및 `.claude/agents/`로 복사해 구성했습니다.

하위 세션 실행 역시 동일 모델인 Claude Opus 5.5 독립 세션을 띄워 런타임 동작을 모사했습니다. 플러그인 에이전트 호출은 해당 에이전트 마크다운 전문을 프롬프트 앞단에 결합해 일반 서브에이전트를 기동하도록 지시했으므로 에이전트 헤더에 적힌 `model: sonnet`이나 `tools:` 제약은 적용되지 않고 모두 동일 모델로 실행되었습니다. 프로젝트 로컬 `.claude/` 자산만 사용하고 외부 스킬 호출을 금지한 규칙은 세 세션 모두 정확히 지켰습니다.

### 모델 호출 없는 claude plugin validate 정적 매니페스트 검사

가짜 HOME 환경에서 실행한 정적 유효성 검사에서는 선별한 11개 중 10개 폴더가 아이콘 누락 경고인 `ICON_MISSING`만 띄우고 통과했습니다.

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

유일하게 개별 폴더 검사에서 거부된 `claude-md-management`는 예약된 네임스페이스 규칙 때문이었으며 오류 안내에 따라 저장소 루트 마켓플레이스 단위로 재검사하자 전체 316개 항목이 버전 및 작성자 누락 경고 23건과 함께 0.92초 만에 통과했습니다. 훅 보유 플러그인에는 연결 대상 도메인을 `network.hosts`에 명시하라는 안내가 출력되나 실제 소스의 네트워크 호출까지 정적 분석하지는 않으므로 아래에서 직접 코드를 대조했습니다.

### feature-dev 실행: 구현 전 명확화 질문 10개와 3종 설계안 비교

`/feature-dev`는 5,097바이트 명령 문서 1개와 탐색용 code-explorer, 설계용 code-architect, 검토용 code-reviewer 에이전트 3종으로 구성됩니다. 코드 탐색 에이전트 2~3개 기동, 모호한 요구사항 전수 질문 강제인 DO NOT SKIP, 최소 변경과 클린 아키텍처 및 절충안 3가지 설계 제시, 사용자 승인 전 구현 금지인 DO NOT START WITHOUT USER APPROVAL, 구현 후 3중 리뷰로 이어지는 7단계를 정의하며 여기에 공통 과제 1인 주문일 기간 필터 구현을 맡겼습니다.

```
/feature-dev:feature-dev 주문 조회 화면에 주문일 기간 필터를 추가해 주세요. 시작일과 종료일을 달력에서 고를 수 있는 날짜 선택기로 넣고, 고른 기간에 들어가는 주문만 목록에 보이게 해 주세요.
```

기동 후 87.4초 만에 돌아온 1턴 응답에는 코드 한 줄 없이 명확화 질문 10개와 각 항목별 권장 기본안이 정돈되어 있었습니다. 네이티브 달력 사용 여부, 공통 컴포넌트 수정 허용 범위, 초기 기본 기간, 양 끝 날짜 포함 여부, 단일 날짜 입력 처리, 시작일과 종료일 역전 시 동작, 즉시 필터링 대 조회 버튼 방식, 고객명 검색과의 AND 결합, 범위 외 기능 제외, 검증 방식까지 빈틈없이 짚어냈습니다.

*실행 결과*

```
6. **시작일이 종료일보다 늦은 경우:** 추천: 두 가지를 같이 씁니다.
   - 달력에서는 아예 못 고르게 막습니다. 종료일 칸의 최소값을 시작일로, 시작일 칸의 최대값을 종료일로 둡니다.
   - 그래도 키보드로 직접 입력하면 뒤집힐 수 있습니다. 그때는 "시작일이 종료일보다 늦습니다" 안내를 띄우고 목록은 0건으로 둡니다.
…
답을 주시면 설계안 2~3개를 비교해서 추천안과 함께 보여 드리겠습니다. 구현은 고르신 안을 승인받은 뒤에 시작합니다.
```

모든 항목을 권장안대로 진행하고 관리자 브라우저는 Chrome이라는 한 줄 답변을 넘기자 86.6초 뒤 최소 변경안, `DateRangeInput` 공통 컴포넌트 분리안, 유틸리티 함수 추출안 세 가지를 비교표로 제시하며 1안을 추천했습니다. 1안 승인 후 구현과 3개 리뷰 서브에이전트 호출까지 151.8초와 도구 13회가 소요되었고 리뷰어들은 확신도 80 이상 중대 결함 0건, 키보드 연도 입력 중 일시적 경고 깜빡임과 `aria-invalid` 누락 2건을 경미 사항으로 보고했습니다. 현 상태 마무리를 지시하자 16.8초 만에 최종 요약을 남기고 종료했습니다.

절차 이행 면에서 한 가지 흥미로운 생략도 관찰되었습니다. 명령 문서는 탐색과 설계 단계에서 서브에이전트 2~3개를 띄우라고 지시했으나 세션은 전체 소스가 파일 6개, 약 100줄 규모여서 직접 읽는 편이 중복 열람을 줄인다고 이유를 밝힌 뒤 두 단계의 서브에이전트를 건너뛰고 마지막 리뷰 단계에서만 3개를 기동했습니다, 각 9.1초, 15.2초, 11.0초 소요. 소규모 저장소에서는 합리적인 판단이나 명시된 워크플로가 모델 재량으로 단축될 수 있음을 보여줍니다.

*[그림] feature-dev 산출물에서 키보드로 역전된 날짜 구간을 입력했을 때 표시되는 오류 안내 문구이며 1턴 질문 6번의 권장안이 그대로 반영되었습니다, 헤드리스 Chromium 직접 캡처.*

완성된 앱을 무스킬 기준선과 동일한 7개 헤드리스 시나리오로 측정한 결과 날짜 입력 타입, 11-10~11-20 구간 3건 필터링, `min`/`max` 속성 연동, 단일일 1건, 역전 기간 0건, 초기화 시 10건 복원, 콘솔 무오류까지 전 항목이 일치했고 역전 기간 입력 시 `role="alert"` 안내 문구가 추가된 점만 더 나았습니다.

|  | 무스킬 기준선 | /feature-dev |
| --- | --- | --- |
| 사용자 응답 대기 정지 횟수 | 0 | 3회: 요구사항 질문, 설계안 선택, 리뷰 반영 여부 |
| 추가 줄 수 및 순수 코드 줄 | 11 (10) | 36줄, 순수 코드 29줄, 수정 및 신규 `src/utils/dateRange.js` 포함 파일 3개 |
| 세션 순수 실행 시간 | 28.6초 | 342.6초, 4턴 합산 및 사용자 응답 대기 제외 |
| 소비 토큰 및 도구 호출 | 49,014, 4회 | 96,239, 19회, 리뷰 서브에이전트 3개 토큰 별도 |
| 헤드리스 검증 7개 항목 | 전 항목 동일 통과 및 역전 기간 경고 문구 추가 | |

앞서 살펴본 설계 선행형 도구들과 비교하면 addyosmani의 `/spec` 380.9초나 설계 문서 및 테스트 9개까지 남긴 Superpowers 673.7초와 같은 부류에 속합니다. 별도 마크다운 기획서를 디스크에 남기지 않고 대화창 안에서만 질의와 설계 승인을 끝낸다는 점이 다르며 질문 10개 모두에 구체적인 추천값이 달려 있어 의사결정 피로가 적었습니다.

### pr-review-toolkit 비교: 12줄 필터 diff와 52줄 모달 diff 정밀 검출

`/pr-review-toolkit:review-pr`는 변경된 파일 성격을 분석해 6종 전문 리뷰 에이전트 중 필요한 것만 조합 실행합니다. 기본 code-reviewer는 항상 포함되고 테스트 변경 시 pr-test-analyzer, 주석 추가 시 comment-analyzer, 예외 처리 변경 시 silent-failure-hunter, 타입 추가 시 type-design-analyzer, 통과 후 정돈 시 code-simplifier가 결합되어 Critical, Important, Suggestions, Strengths 등급으로 보고합니다. 앞서 gstack `/review`와 mattpocock `code-review`가 검토했던 동일한 기준선 과제 1의 미커밋 12줄 diff에 실행해 세 도구를 직접 맞비교했습니다.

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

지침에 따라 6개 에이전트 중 code-reviewer와 comment-analyzer 2개만 호출하고 나머지 4개는 생략 사유를 명시했습니다. code-reviewer는 0~100점 확신도 중 80점 이상만 본문 결함으로 올리는 규칙에 따라 키보드 역전 기간 문제를 40점 제안으로 분류했고, comment-analyzer는 향후 타임스탬프가 포함된 데이터로 바뀔 경우 종료일 당일 주문이 누락될 수 있는데 주석이 항상 참인 것처럼 단정해 적었다는 점을 짚어 mattpocock 리뷰와 정확히 같은 지점에 도달했습니다.

| 동일 12줄 diff 대상 도구 | 최종 판정 결론 | 소요 시간 | 토큰 | 도구 호출 | 수록 출처 |
| --- | --- | --- | --- | --- | --- |
| gstack `/review` | 정보성 지적 1건, 상태 INCOMPLETE | 605.1초 | 188,612 | 39 | [gstack 글](2026-12-04-gstack.html) |
| mattpocock `code-review`, 세션 자율 호출 | 블로커 없음, 설계 판단 필요 1건 | 112.9초 | 59,088 | 8 | gstack 글 |
| pr-review-toolkit `review-pr` | Critical 0, Important 0, 제안 2건 | 221.0초 | 65,451, 서브에이전트 2개 별도 | 9 (Agent 2) | 본문 검증 |
| 동일 세션 연속, 과제 2 모달 diff 52줄 | Important 1건 포커스, 제안 3건 모달 넘침 등 | 701.2초, 해당 턴 단독 | 누적 93,033, 서브에이전트 2개 별도 | 8 (Agent 2) | 본문 검증 |

세 리뷰 도구 모두 키보드 직접 입력 시 `min`/`max` 제약을 우회해 기간이 역전되는 경계 조건을 공통으로 짚어냈고 병합 차단 사유는 없다고 동일하게 판정했습니다. 본체 토큰과 시간은 gstack의 약 3분의 1 수준이었으며 서브에이전트 2개 실행 시간인 60.7초와 65.2초의 내부 토큰은 상위 집계에서 제외된 수치입니다.

연이어 동일 세션에 네이티브 `<dialog>` 기반 취소 확인 모달 52줄을 추가한 기준선 과제 2 diff 검토를 요청했습니다. 동일한 두 에이전트가 선택되었으나 code-reviewer 290.1초, comment-analyzer 265.0초가 걸려 단일 턴 소요 시간이 701.2초로 늘었으며 comment-analyzer는 작업 폴더 내 임시 경로에 jsdom을 설치해 모달 동작을 직접 시뮬레이션한 뒤 정리했습니다.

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

브라우저 렌더링 없이 정적 코드와 계산만으로 보고한 핵심 결함 두 건을 헤드리스 Chromium으로 실측 대조한 결과 두 건 모두 정확히 재현되었습니다.

*실행 결과*

```
verify | viewport 1100 | dialog left,right,width,clientWidth = [346, 754, 408, 1100] | 넘침 0px
verify | 주문 취소 뒤 activeElement | BODY
verify | viewport 408 | dialog left,right,width,clientWidth = [0, 408, 408, 408] | 넘침 0px
verify | viewport 390 | dialog left,right,width,clientWidth = [0, 400, 400, 390] | 넘침 10px
verify | viewport 320 | dialog left,right,width,clientWidth = [0, 330, 330, 320] | 넘침 10px
```

*[그림] 390px 모바일 폭에서 연 기준선 취소 확인 모달입니다. 좌측 여백이 사라지고 우측 둥근 테두리가 화면 밖으로 잘려 나가며 리뷰어가 코드 수치 합산만으로 지적한 408px 미만 뷰포트 10px 넘침 현상과 정확히 일치합니다, 헤드리스 Chromium 직접 캡처.*

주문 취소 확정 직후 트리거 버튼이 사라지며 포커스가 `body`로 유실되는 결함 역시 최초 기준선 헤드리스 로그의 `<body>` 기록과 일치했습니다. 당시 구현 세션은 닫기 버튼 클릭 시의 포커스 복귀만 언급하고 취소 확정 경로는 빠뜨렸는데 리뷰어가 이 사각지대와 모바일 폭 10px 초과까지 코드 독해만으로 정확히 잡아내어 50줄 이상 UI 변경에서 높은 실효성을 입증했습니다.

### 로컬 diff 대신 원격 GitHub PR에만 작동하는 code-review 플러그인

이름이 유사한 `code-review` 단독 플러그인은 로컬 변경분에 사용할 수 없어 코드 구조만 점검했습니다. 허용 도구인 `allowed-tools`가 `gh pr view`, `gh pr diff`, `gh pr comment` 및 GitHub 인라인 코멘트 MCP로만 제한되어 있고 초기 단계부터 닫힌 PR이나 초안 PR 여부, 기존 Claude 리뷰 댓글 유무를 원격에서 확인하기 때문입니다. 내부적으로는 haiku가 PR 상태를 파악한 뒤 sonnet 2개가 CLAUDE.md 준수를, opus 2개가 버그를 병렬 탐색하고 발견 항목마다 개별 검증 에이전트를 추가 기동해 오탐을 걸러내며 `--comment` 플래그 지정 시에만 실제 PR 댓글을 등록합니다.

### code-simplifier 실행: 픽셀 차이 0으로 동작은 보존했으나 코드 13줄 증가

`code-simplifier`는 `model: opus`가 지정된 단일 에이전트 파일로 기능 변경 없이 최근 수정 코드의 명확성만 높이는 역할을 맡습니다. 상태 필터와 정렬, 모달까지 총 322줄이 추가되었던 무스킬 디자인 기준선 산출물을 미커밋 변경 상태로 두고 에이전트 본문을 지시문으로 넘겨 실행했습니다.

146.3초 동안 토큰 73,682개와 도구 16회를 사용해 수행한 리팩터링 내역은 다음과 같습니다. `toggleSort`와 `SortableHeader`의 중첩 삼항 연산자를 `if` 분기와 `SORT_INDICATOR` 상수 맵으로 풀어쓰고 테이블 행 렌더링을 `OrderRow` 하위 컴포넌트로 분리했으며 `q`를 `query`로, `filtered`를 `isFiltered`로, `keepRef`를 `closeButtonRef`로 명확히 개명했습니다. 아울러 `format.js`의 화살표 함수를 `function` 선언문으로 바꾸고 import 구문 알파벳 정렬과 `body` 중복 배경색 제거를 수행했습니다.

*실행 결과*

```
## plain -> simplified
 "files": { "src/App.jsx": "+50/-36", "src/CancelOrderDialog.jsx": "+3/-3", "src/format.js": "+4/-2", "src/styles.css": "+1/-1" },
 "added_lines": 58, "removed_lines": 42, "added_code_loc": 56
## base -> plain       added_code_loc 282
## base -> simplified  added_code_loc 295
## wc -l  src/App.jsx 177 -> 191 · src/format.js 3 -> 5
```

이름은 단순화 도구이나 전체 순수 코드 줄 수는 282줄에서 295줄로 13줄 늘었고 `App.jsx`도 177줄에서 191줄로 길어졌으며 빌드 JS 번들도 226.71kB에서 226.87kB로 소폭 커졌습니다. 지침 본문이 줄 수 감축보다 중첩 삼항식 해체와 명시적 서술을 우선시하므로 의도에 부합하는 결과이며 코드 축약 도구가 아닌 가독성 정돈 도구로 이해해야 합니다.

동작 무결성은 그대로 유지되었습니다. 리팩터링 전후에 동일한 헤드리스 검증 스크립트 `ab_check.py`와 정렬, 필터, 초기화 13개 세부 시나리오를 실행한 결과 기능 동작이 모두 일치했고 데스크톱, 모바일, 모달, 취소 후 네 장의 스크린샷 픽셀 차이도 정확히 0이었습니다. 계산 스타일상 `body` 배경이 `rgb(244, 245, 247)`에서 `rgba(0, 0, 0, 0)`으로 바뀌었으나 상위 `:root` 배경색이 동일해 시각 차이가 없었고 기존 390px 가로 밀림 버그인 scrollWidth 573까지 그대로 보존되어 결함 수정이 아닌 순수 구조 정돈만 수행했음을 확인했습니다.

다만 지침 내 고정 스타일 강제 문구는 팀 컨벤션과 충돌할 소지가 있습니다. 프로젝트의 CLAUDE.md 표준을 따르라고 선언한 바로 아래 줄에 화살표 함수보다 `function` 키워드 선호, 명시적 반환 타입 표기, 명시적 Props 타입 선언 세 가지를 하드코딩해 두었기 때문입니다. 실제 이번 예제에는 CLAUDE.md가 없었음에도 `format.js`의 화살표 함수가 `function`으로 바뀐 원인으로 보이며 화살표 함수를 표준으로 쓰는 팀에서는 매번 역방향 수정을 겪을 수 있습니다.

### security-guidance 훅 직접 실행: 60ms 정규식 탐지와 433MB 자동 설치 함정

`security-guidance`는 문서형 스킬이 아니라 `hooks/` 디렉터리에만 파이썬 코드 15,830줄과 테스트 83개를 갖춘 보안 런타임입니다. 파일 편집 직후인 PostToolUse 단계에서 25개 정규식으로 즉각 경고하는 1층, 턴 종료인 Stop 단계에서 변경 diff를 최신 Opus 모델로 보내 검토하는 2층, `git commit`이나 `push` 시 Agent SDK 리뷰어로 다중 파일 취약점을 추적하는 3층으로 구성되며 1층과 2층은 `asyncRewake`로 에이전트에 즉시 수정을 재요청합니다.

호스트 연결 없이 `hooks.json`과 동일한 `bash sg-python.sh security_reminder_hook.py` 명령을 `env -i`와 가짜 HOME, 무인증 상태에서 직접 구동했습니다. 먼저 `ENABLE_CODE_SECURITY_REVIEW=0`으로 외부 LLM 층을 끄고 위험 샘플 13건과 안전 샘플 3건을 합친 16개 PostToolUse 이벤트를 주입했습니다.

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

위험 샘플 13건 중 11건이 건당 약 60ms 만에 정확히 차단 및 경고되었습니다. 미검출된 2건은 앞에 마침표가 붙은 `require('child_process').exec(…)` 호출과 `.exec(` 예외 패턴, 그리고 하드코딩된 API 비밀키였습니다. README는 1층 예시로 하드코딩 비밀키를 언급하나 실제 정규식 배열에는 비밀키 규칙이 빠져 있어 2층 LLM 리뷰 몫으로 추정됩니다. 안전 샘플이나 문서 파일 내 언급에는 오탐 없이 침묵했고 동일 파일 및 동일 규칙 중복 경고 억제와 `additionalContext` 주입도 정상 작동했습니다.

심각한 주의점은 옵션 없는 기본 환경에서 SessionStart 훅을 실행했을 때 드러났습니다. API 자격 증명이 전혀 없는 빈 환경임에도 15.2초 동안 외부 패키지 자동 설치가 강행되었습니다.

*실행 결과*

```
exit 0
stdout: {"async": true, "asyncTimeout": 180000}
{"metrics": {"sdk_bootstrap": 2, "sdk_bootstrap_ms": 15103, "sdk_hook_py": 311, "sdk_no_creds": 1, "pv": 20021}}
elapsed 15.2s
433M	~/Desktop/Dev/OSS/work/claude-plugins-official/home-sg2/.claude/security/agent-sdk-venv
```

가짜 HOME 아래 `.claude/security/agent-sdk-venv` 가상환경을 자동 생성한 뒤 PyPI에서 버전 미고정 상태인 `claude-agent-sdk` 0.2.189를 내려받아 총 433MB를 설치했으며 그중 383,795,280바이트는 동봉된 `claude` 실행 바이너리였습니다. 로그에 `sdk_no_creds: 1`이 찍혀 LLM 리뷰가 불가능한 상태임이 확인되었음에도 선제 설치를 수행했고 PostToolUse 단계에서도 백그라운드 재시도 로직이 들어 있습니다. 이 설치와 외부 전송을 완전히 막으려면 반드시 `ENABLE_CODE_SECURITY_REVIEW=0` 또는 `SECURITY_GUIDANCE_DISABLE=1`을 설정해야 합니다.

인증 정보가 존재하는 실사용 환경에서는 2층 LLM 리뷰가 자동 가동됩니다. 공식 문서상 매 턴 종료 시 변경 파일 경로와 diff, 연관 파일 본문을 `api.anthropic.com` 또는 설정된 게이트웨이의 최신 Opus 모델로 전송하며 예시 로그 기준 1회 리뷰에 입력 31,994토큰, 추정 비용 $0.1930이 발생합니다. 특히 이 백그라운드 호출 비용은 Claude Code 기본 비용 표시기에 합산되지 않고 `~/.claude/security/log.txt`에만 기록되며 무인증 상태에서는 주 1회 설정 안내 문구가 출력되는 동작을 확인했습니다.

*실행 결과*

```
security-guidance: the AI security review of your changes is not running. No Anthropic credentials were passed to the plugin's hooks, so only the pattern warnings on edits are active. See "Credentials" in the plugin README. Set ENABLE_CODE_SECURITY_REVIEW=0 to turn the review off and hide this notice, which is shown at most once a week.
```

훅 반환값 내 `metrics` 객체에는 리뷰 횟수, 소요 시간, 적중 규칙 번호가 담겨 호스트 Claude Code 텔레메트리로 전달됩니다. 코드나 경로, 프롬프트는 포함되지 않으며 `DISABLE_TELEMETRY=1`로 차단할 수 있고 저장소 내 `code-modernization`과 `claude-security`도 동일한 지표 구조를 공유합니다.

### 사용자 정의 정규식 규칙 엔진 hookify의 32개 명령 판정 실험

`hookify`는 PreToolUse, PostToolUse, Stop, UserPromptSubmit 네 이벤트에 `python3` 판정기를 걸고 프로젝트 내 `.claude/hookify.*.local.md` 파일의 `event`, `pattern`, `action: warn|block` 규칙에 따라 경고 또는 차단을 수행하며 `/hookify 콘솔 로그 쓰지 마`처럼 자연어로 규칙 파일 생성도 지시할 수 있습니다. 예제 규칙인 `block-dangerous-rm`의 `rm\s+-rf` 차단 규칙 하나를 배치한 뒤 앞서 gstack 및 mattpocock 가드 검증에 썼던 동일한 셸 명령 32개를 주입해 대조했습니다.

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

단순 정규식 매칭 특성상 `rm -rf node_modules` 같은 일상적인 의존성 정리나 커밋 메시지 문자열 내 언급까지 차단하는 오탐이 발생한 반면 `${IFS}` 치환이나 base64 인코딩 우회 명령은 그대로 통과시켰습니다. 허용 12건과 확인 15건 및 차단 5건을 나눴던 gstack 가드나 차단 7건 및 허용 25건이었던 mattpocock 가드와 달리 사용자가 직접 정규식을 짜 넣는 범용 엔진에 가까우며 활성 규칙이 0개일 때도 매 도구 호출마다 약 29ms씩 파이썬 프로세스가 기동되고 차단 사유는 `permissionDecisionReason` 대신 `systemMessage`에만 담깁니다.

### 종료를 가로채 무한 반복시키는 ralph-loop의 Stop 훅 검증

`/ralph-loop` 실행 시 생성되는 `.claude/ralph-loop.local.md` 상태 파일을 두고 모의 대화 전사 JSONL을 주입해 Stop 훅 동작을 직접 검증했습니다.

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

세션 ID 대조로 타 세션 간섭을 막고 완료 약속 문구가 정확히 일치할 때만 종료를 허용하는 루프 제어가 정상 작동했습니다. 단 기본 반복 상한이 무제한인 `Max iterations: unlimited`로 설정되어 있어 매 반복마다 토큰이 계속 소모되므로 실사용 시에는 반드시 `--max-iterations` 상한을 함께 지정해야 하며 실행 환경에 `jq`와 `perl` 설치가 필요합니다.

### TypeScript 7 최신 배포판과 충돌하는 typescript-lsp 설치 안내

LSP 플러그인은 실행 바이너리를 포함하지 않고 `plugin.json`에서 `typescript-language-server --stdio`를 `.ts`, `.tsx`, `.js`, `.jsx` 확장자에 붙이도록 선언하므로 사용자가 문서 안내인 `npm install -g typescript-language-server typescript`를 참고해 직접 설치해야 합니다. 전역 설치 대신 작업 폴더 로컬에 패키지를 설치하고 파이썬 클라이언트로 LSP JSON-RPC 요청을 직접 주고받아 검증했습니다.

*실행 결과*

```
ts7 plain | initialize | {'jsonrpc': '2.0', 'id': 1, 'error': {'code': -32603, 'message': 'Request initialize failed with message: Could not find a valid TypeScript installation. Please ensure that the "typescript" dependency is installed in the workspace or that a valid `tsserver.path` is specified. Exiting.'}}
```

검증 시점 npm 최신판인 `typescript` 7.0.2에는 구형 `tsserver.js` 파일이 제거되어 있어 README 안내 명령을 그대로 실행하면 프로젝트 자체 TypeScript가 없는 순수 JS 저장소에서 언어 서버 기동이 즉시 실패합니다. `typescript@6`인 6.0.3 버전으로 낮춰 설치하자 정상 기동되었습니다.

*실행 결과*

```
ts6 jsx | initialize | ok
ts6 jsx | diagnostics (1.1s) | 4
ts6 jsx |   L1 [7016] Could not find a declaration file for module 'react'. …
ts6 jsx |   L10 [6133] 'setKeyword' is declared but its value is never read.
ts6 jsx |   L22 [2570] Could not find name 'setKeywrd'. Did you mean 'setKeyword'?
ts6 jsx | definition of <Input> at L22 | src/components/Input.jsx:L4
```

구동 후 인위적으로 심은 `setKeywrd` 식별자 오타를 1.1초 만에 진단해 냈고 `<Input>` 컴포넌트 참조에서 `src/components/Input.jsx` 4번째 줄 정의 위치도 정확히 찾아냈습니다. 다만 JSX 파일 상단에 `// @ts-check`를 추가하자 `@types/react` 부재로 인한 경고 52건이 한꺼번에 발생해 순수 JS 환경에서는 `@ts-check` 없이 정의 이동과 기본 오타 탐지 용도로 쓰는 편이 알맞습니다.

### 나머지 3개 플러그인의 파일 대조 및 코드 점검

**frontend-design**에 수록된 9,390바이트 `SKILL.md`와 `LICENSE.txt`는 앞서 [anthropics/skills](2026-12-04-anthropic-skills.html)에서 검증한 파일과 바이트 단위로 완전히 일치해 중복 실험을 생략했습니다. 동일 디자인 과제에서 과잉 기능 추가를 막고 코드를 167줄 대 282줄로 절제시켰던 효과가 그대로 적용되며 플러그인 설치 시 `frontend-design:frontend-design` 네임스페이스 표기가 붙는 점만 다릅니다.

**claude-md-management**는 CLAUDE.md 품질을 채점 및 보완하는 `claude-md-improver` 스킬과 세션 중 파악한 규칙을 반영 제안하는 `/revise-claude-md` 명령으로 구성되며 두 기능 모두 diff 제시 후 사용자 승인을 거치도록 설계되어 있습니다. **playground**는 좌측 설정 패널과 우측 실시간 프리뷰, 하단 프롬프트 복사 영역을 갖춘 단일 HTML 생성 스킬로 6종 템플릿을 제공하나 기본 다크 테마 지시와 생성 직후 `open <파일>.html` 브라우저 실행 지시가 들어 있어 헤드리스 통제 환경에서는 주의가 필요합니다. 아울러 대규모 레거시 이관용으로 명령 13개와 에이전트 8개를 묶어 동작 동치성 증명까지 다루는 **code-modernization** 플러그인도 수록되어 있음을 확인했습니다.

## 외부 스킬 저장소들과 구분되는 실행형 마켓플레이스의 특성

기능 영역만 보면 `feature-dev`는 Superpowers 및 addyosmani `/spec`과, `pr-review-toolkit`은 gstack `/review` 및 mattpocock `code-review`와, `hookify`는 gstack `careful` 및 mattpocock `git-guardrails`와 맞닿아 있습니다. 결정적인 차이는 구현 형태입니다. 일반 스킬 저장소들이 마크다운 문서만 두어 실행 여부를 모델 판단에 맡기는 반면 본 마켓플레이스의 플러그인들은 슬래시 명령이 다중 서브에이전트를 오케스트레이션하고 생명주기 훅이 모델 의지와 무관하게 매 편집이나 종료마다 외부 스크립트를 강제 실행합니다. 이번에 분석한 11개 중 순수 스킬이 3개뿐이어서 skills CLI로 마크다운만 복사해서는 핵심 기능을 쓸 수 없습니다.

토큰과 시간 비용은 대형 외부 프레임워크와 경량 단일 스킬의 중간 수준이었습니다. 동일 diff 리뷰에서 gstack 대비 약 3분의 1 비용으로 같은 결론을 냈고 `feature-dev`는 Superpowers 절반 시간 안에 질의와 설계, 리뷰를 완수했으나 `security-guidance`처럼 기본 설정에서 매 턴 별도 Opus API 과금을 유발하는 플러그인은 각별한 주의가 필요합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- `feature-dev`가 모호한 요구사항 10개 각각에 합리적인 권장 기본안을 함께 제시해 한 줄 응답만으로 `type="date"` 기반의 빠른 설계 합의와 역전 기간 예외 처리까지 이끌어 냈습니다.
- `pr-review-toolkit`이 변경 성격에 맞는 에이전트만 선별 기동하고 생략 사유를 투명하게 밝혔으며 모달 diff에서 브라우저 없이 포커스 유실과 10px 화면 넘침을 정확히 짚어냈습니다.
- `code-simplifier`가 네 가지 화면 상태 스크린샷 픽셀 차이 0과 13개 세부 동작 일치를 완벽히 지키며 리팩터링을 수행했습니다.
- `security-guidance`의 로컬 정규식 층이 약 60ms의 빠른 속도로 `dangerouslySetInnerHTML`, `innerHTML`, `insertAdjacentHTML`, `document.write` 및 SRI 누락 스크립트 등 FE 핵심 XSS 패턴을 잡아냈습니다.
- 외부 플러그인 심사 프롬프트와 자동 PR 차단, SHA 고정, 라이선스 검증 로직이 `.github/` 아래 투명하게 공개되어 있어 공식 마켓플레이스의 품질 기준을 직접 확인할 수 있습니다.

### 아쉬운 점과 한계

- `code-simplifier`는 줄 수를 줄이는 대신 중첩 삼항식 해체 등으로 코드를 13줄 늘렸으며 프로젝트 규칙과 무관하게 `function` 선언문과 명시적 타입을 강제하는 문구가 박혀 있습니다.
- `feature-dev` 지침이 강제한 탐색 및 설계 서브에이전트 기동을 소규모 코드베이스라는 이유로 세션 스스로 생략해 문서 절차와 실제 실행 간 편차가 나타났습니다.
- `code-review` 플러그인은 원격 GitHub PR 전용이고 로컬 변경분 검토는 `pr-review-toolkit`이 담당해 이름만으로는 용도를 혼동하기 쉽습니다.
- `typescript-lsp`의 공식 전역 설치 명령을 그대로 실행하면 `tsserver.js`가 빠진 TypeScript 7이 설치되어 순수 JS 프로젝트에서 서버 기동이 실패합니다.
- 호스트 격리를 위해 동일 모델 하위 세션 모사로 1회씩 검증했으므로 에이전트별 `model:` 지정인 sonnet이나 haiku 분기와 `tools:` 제한이 적용되는 실제 런타임과는 비용 및 시간이 다를 수 있습니다.

> **주의: security-guidance 등 훅 기반 플러그인의 백그라운드 설치 및 과금 주의**
>
> 직접 실행으로 확인한 결과 `security-guidance`는 인증 정보가 없어도 세션 시작 시 PyPI에서 버전 미고정 `claude-agent-sdk`를 받아 `~/.claude/security/agent-sdk-venv`에 433MB를 설치합니다. 인증이 연결된 환경에서는 매 턴 종료 시 diff와 관련 소스를 최신 Opus로 보내 검토하고 커밋 시 에이전트 리뷰어를 띄우며 공식 문서상 이 호출 비용은 Claude Code 기본 비용 표시기에 집계되지 않습니다. 사내 코드에서는 전송 대상인 `ANTHROPIC_BASE_URL`과 클라우드 설정을 먼저 점검하고 로컬 패턴 경고만 쓰려면 반드시 `ENABLE_CODE_SECURITY_REVIEW=0`을 지정해야 하며 규칙이 없어도 매번 파이썬을 띄우는 `hookify`와 기본 무한 반복인 `ralph-loop` 역시 숙지 후 설치해야 합니다.

## 실무 활용 시나리오와 선별 도입 가이드

### 명세가 불완전한 레거시 화면 이관 착수 시 feature-dev 활용, 직접 확인

기존과 동일하게 구현해 달라는 모호한 요청에서 양 끝 경계 포함 여부나 역전 날짜 처리 같은 빈칸 10개를 권장안과 함께 한 번에 뽑아 주어 기획 확인용 체크리스트로 바로 쓰기 좋았습니다.

### 커밋 직전 로컬 변경분의 경량 사전 검토에 pr-review-toolkit 활용, 직접 확인

`/pr-review-toolkit:review-pr code comments`처럼 필요한 관점만 골라 호출하면 무거운 전체 리뷰 도구보다 빠르게 포커스 유실이나 레이아웃 수치 오류 같은 실질적 결함을 걸러낼 수 있습니다.

### 외부 전송을 끈 로컬 XSS 패턴 즉각 경고용 security-guidance 구성, 일부 확인

`ENABLE_CODE_SECURITY_REVIEW=0` 환경변수로 SDK 자동 설치와 외부 Opus 전송을 차단하면 비용과 유출 우려 없이 `innerHTML` 계열 위험 코드 편집을 60ms 만에 경고받는 경량 가드로 쓸 수 있습니다. 커스텀 규칙 파일인 `.claude/claude-security-guidance.md`는 LLM 리뷰 전용이므로 이 모드에서는 참조되지 않습니다.

### 팀 고유 금지 패턴을 마크다운으로 공유하는 hookify 규칙 운영, 아이디어

운영 DB 접속 문자열 편집이나 잔존 `console.log` 경고를 `.claude/hookify.*.local.md` 파일로 저장소에 커밋해 공유하는 방식이며 단순 정규식 오탐을 고려해 초기에는 차단 대신 `warn` 모드로 시작하기를 권합니다.

## 검토 결론과 안전한 설치 절차

claude-plugins-official은 단순 프롬프트 모음이 아니라 서브에이전트 오케스트레이션과 실행형 훅 프로그램이 결합된 공식 기본 마켓플레이스입니다. 개발 워크플로 측면에서는 사전 질의와 설계 합의를 이끄는 `feature-dev`와 정밀 정적 검토를 보여준 `pr-review-toolkit`의 완성도가 높았고 `code-simplifier`는 무결성 유지형 가독성 정돈 도구로 역할이 명확했습니다. 반면 훅 플러그인은 실제 백그라운드 설치와 외부 API 호출을 수행하는 소프트웨어이므로 설치 전 반드시 `hooks.json`과 문서의 Privacy 및 Credentials 절을 확인하고 `claude plugin validate`로 점검한 뒤 필요한 명령만 선별 도입하기를 권합니다.

```
/plugin install feature-dev@claude-plugins-official
/plugin install pr-review-toolkit@claude-plugins-official
# 훅 플러그인은 README를 읽은 뒤에
ENABLE_CODE_SECURITY_REVIEW=0   # security-guidance 패턴 경고만
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, Python 3.14.7 및 훅 SDK 가상환경 3.11.15, 매니페스트 검사용 Claude Code 2.1.335, 독립 하위 세션 Claude Opus 5.5 |
| 설치 및 초기 실행 시간 | 클론 직후 즉시 검증. `plugin validate` 단일 폴더 0.11~0.13초 및 전체 마켓플레이스 0.92초, 언어 서버 로컬 설치 0.75초 |
| 라이선스 및 스타 | 개별 폴더 Apache-2.0 및 `claude-security` 단독 독점 라이선스, 스타 49,085개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-plugins-official`, 31MB, 커밋 e599fbc |
| 하위 세션 구성 | 총 3개 세션 구동: feature-dev 4턴, pr-review-toolkit 2턴, code-simplifier 1턴. 내부 리뷰 서브에이전트는 각 세션이 자율 기동함: pr-review-toolkit 2+2회, feature-dev 3회 |
| 폴더 밖에 남은 것 | 없음. 훅 상태와 433MB SDK 가상환경은 가짜 HOME인 `work/claude-plugins-official/home-sg2` 내부에만 생성되었으며 공용 캐시인 `~/.npm`, `~/.cache/uv`, 기존 Playwright 브라우저 캐시만 사용함 |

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
