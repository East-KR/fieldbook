---
name: 2026-12-01-plannotator
description: "원문 글: Plannotator, 계획부터 리뷰하기. 코딩 에이전트가 수립한 작업 계획이나 마크다운, HTML 문서, 코드 diff를 로컬 브라우저에 띄워 줄 단위 주석을 단 뒤 에이전트에 정형 피드백으로 반환하는 리뷰 도구입니다."
metadata:
  type: "article"
  title: "Plannotator, 계획부터 리뷰하기"
  date: "2026-12-01"
  repo: "backnotprop/plannotator"
  tags: ["AI", "코드 리뷰", "플랜 리뷰", "Claude Code"]
  reading_minutes: 19
  byline: "github.com/backnotprop/plannotator 읽는 데 19분 v0.29.10 (d4ba91b)"
  human_page: "../../site/2026-12-01-plannotator.html"
---

# Plannotator, 계획부터 리뷰하기

코딩 에이전트가 수립한 작업 계획이나 마크다운, HTML 문서, 코드 diff를 로컬 브라우저에 띄워 줄 단위 주석을 단 뒤 에이전트에 정형 피드백으로 반환하는 리뷰 도구입니다.

## 요약

Claude Code가 플랜 모드를 마칠 때 훅으로 개입해 계획서를 브라우저에 띄우고 문장 단위 주석을 정형 피드백으로 되돌려주는 로컬 리뷰 도구입니다. 모의 훅 입력을 주입해 반려, 버전 비교, 승인까지 검증한 결과 에이전트에 전달되는 JSON과 마크다운 구조가 투명하게 확인되었습니다.

**판정: 초기 외부 통신 및 권한 기본값 설정 후 도입 권장** 대규모 코드 작성 전에 에이전트의 설계 계획을 사람이 정밀하게 검수하는 관문으로 유용합니다. 단 최초 실행 창의 Auto-accept Edits 기본 선택과 무고지 사용 통계 발신, 공유 링크 옵션을 환경변수로 먼저 제어해야 합니다.

### 플랜 모드 훅 가로채기부터 수정안 비교 및 승인 흐름

1. **훅 이벤트 수신**: `ExitPlanMode`의 `PermissionRequest` JSON을 받아 로컬 리뷰 서버를 띄웁니다.
2. **브라우저 인라인 주석**: 문장을 드래그해 수정 코멘트나 삭제 취소선을 남기고 전체 의견도 덧붙입니다.
3. **반려 및 피드백 반환**: `behavior: "deny"` 판정과 줄 번호 및 원문 인용 마크다운을 에이전트에 넘깁니다.
4. **수정 계획 버전 비교**: 재제출된 계획서는 `+5/-4` 변경 diff 뷰로 이전 초안과 나란히 대조합니다.
5. **최종 계획 승인**: Approve 클릭 시 승인 JSON을 반환하며 권한 모드는 Manual Approval 유지를 권합니다.

### 코드 작성 전 단계에서 이관 계획의 보안 누락을 차단하고 외부 통신을 점검했습니다

긴 플랜 모드 계획서를 터미널에서 읽고 수정 위치를 일일이 말로 지시하는 번거로움을 줄이기 위해 브라우저 기반 인라인 주석 도구를 검증했습니다.

레거시 화면 이관 계획에서 권한 검사 누락이나 무검증 HTML 렌더링을 설계 단계에서 걸러 낼 수 있는지와 업무용 PC 구동 시 외부 발신 패킷 유무를 직접 확인했습니다.

- 15,966 개: 2025년 12월 공개 이후 누적된 GitHub 스타 수
- 5 회: 닷새 동안 배포된 연속 릴리스 수, v0.29.6~v0.29.10
- 241 MB: 압축 해제된 단일 실행 바이너리 크기, 원본 아카이브 49MB

### 단일 Bun 바이너리가 표준 입출력으로 훅, 코드 리뷰, 문서 주석 세 모드를 처리합니다

별도 런타임 없이 `plannotator` 바이너리 하나로 구동되며 브라우저에서 결정을 마치면 표준 출력으로 결과를 내보내 에이전트의 다음 입력으로 연결합니다.

총 18개 하위 명령 중 핵심인 3대 리뷰 모드를 집중 검증했고 다중 에이전트 Inbox 및 자체 AI 호출은 범위에서 제외했습니다.

1. **무인자 실행 훅 모드**: 표준 입력으로 에이전트 훅 JSON을 받아 브라우저 검수 후 판정 JSON을 출력합니다.
2. **`plannotator review`**: 로컬 git diff를 분할 화면에 띄우고 줄 단위 지적을 마크다운으로 반환합니다.
3. **`plannotator annotate`**: 마크다운, HTML, 웹 페이지에 남긴 문장 주석을 표준 출력으로 내보냅니다.

### 호스트 설정 변경 없이 격리 구동해 결함을 심은 6단계 계획서에 주석을 남겼습니다

호스트 에이전트 설정을 수정하는 4,119줄 설치 스크립트 대신 바이너리만 받아 격리 HOME에서 실행하고 모의 `PermissionRequest` JSON을 주입했습니다.

권한 누락 등 결함 3건을 심은 화면 이관 계획서에서 문장을 드래그해 코멘트와 삭제 취소선을 달았으며 초안은 로컬 `drafts/`에 실시간 보존되었습니다.

*[그림] 네 곳의 수정 지시를 남긴 계획서 리뷰 화면이며 노란 밑줄은 코멘트, 붉은 취소선은 삭제 요청입니다.*

*[그림] 3단계 문장을 드래그해 인라인 코멘트를 입력하는 모습이며 Ask AI 버튼은 호출하지 않았습니다.*

### 반려 시 정확한 줄 번호와 인용문이 전달되나 승인 시에는 메모를 실을 수 없습니다

Send Feedback을 누르자 `behavior: "deny"` 판정과 함께 각 주석이 줄 번호 및 선택 문장 인용이 붙은 번호 목록 마크다운으로 변환되어 출력되었습니다.

단 Claude Code 훅 규격상 승인 응답에는 별도 노트를 첨부할 수 없어 주석을 남긴 채 승인하면 작성한 메모가 폐기됩니다.

*[그림] 우측 상단 결정 드롭다운 메뉴이며 하단에 승인 이후 적용될 Claude Code 권한 모드가 표시됩니다.*

### 2차 계획서 투입 시 변경 diff가 표시되며 쿠키 기반 권한 초기값에 주의해야 합니다

지적 사항을 반영한 2차 계획서를 주입하자 상단에 `+5/-4` 버전 비교 뷰가 열려 삭제 및 추가된 문장을 한눈에 대조할 수 있었습니다.

새 브라우저 프로필에서 기본 선택 그대로 승인하자 `acceptEdits` 자동 편집 모드가 반환되었는데, 권한 설정이 브라우저 쿠키에만 저장되고 초기 기본값이 Auto-accept Edits이기 때문입니다.

*[그림] 1차 초안 대비 수정된 2차 계획서의 버전 비교 화면이며 삭제와 추가 구간이 색상으로 구분됩니다.*

*[그림] 최초 실행 시 나타나는 권한 모드 설정 창이며 기본값이 Auto-accept Edits로 선택되어 있습니다.*

### 코드 diff 리뷰 출력에는 에이전트의 맹목적 수정을 막는 검증 지시문이 붙습니다

미커밋 보안 결함을 만든 예제 저장소에 `review` 모드를 실행해 분할 diff 줄 코멘트와 수정 제안 코드를 작성했습니다. 여기서는 메모를 포함한 승인 옵션도 제공됩니다.

출력된 마크다운 말미에는 코멘트를 미검증 입력으로 취급해 타당성부터 판정하고 사전 합의 전에는 코드를 고치지 말라는 방어 지침이 자동 추가되었습니다.

*[그림] 좌우 분할 diff에 줄 단위 코멘트를 작성한 화면이며 우측 메뉴에 Approve with notes가 지원됩니다.*

### 기본 상태의 외부 발신 2건과 공유 해시 평문 압축, Jina 경유를 모두 확인했습니다

로컬 차단 프록시 감시 결과 순정 상태에서는 기동 즉시 `launch.json` 조회와 무고지 일일 통계 `ping` 요청이 발신되었고 차단 환경변수 적용 시 외부 통신이 0건으로 잠겼습니다.

기본 공유 링크 해시(`#`)에는 계획서 원문이 암호화 없이 압축만 되어 들어가며, URL 주석 모드는 사내 위키 도메인도 외부 `r.jina.ai`로 전송하려 했으므로 두 기능 모두 환경변수로 잠가야 합니다.

*[그림] Export 모달의 Share 탭 화면이며 단축 링크 업로드 요청은 브라우저에서 차단된 상태입니다.*

- 2 곳: 순정 기본값 기동 직후 외부 연결을 시도한 엔드포인트 수, 1회
- 0 건: 차단 환경변수를 모두 적용한 세션의 외부 프록시 수신 건수, 1회

### 검증 결과

**된 것**

- 계획서 반려, 수정본 버전 diff 대조, 최종 승인까지의 훅 입출력 전 과정 검증 완료
- 선택한 문장의 줄 번호와 원문 인용이 결합된 마크다운 피드백 자동 생성
- 코드 diff 줄 코멘트 반환 시 에이전트 사전 검증 지시문 부착 및 로컬 127.0.0.1 전용 바인딩 확인
- 환경변수 설정만으로 초기 통계 발신과 외부 연동 요청을 0건으로 완전 차단함

**안 된 것과 아쉬운 점**

- Claude Code 훅 제약으로 인해 계획 승인 시에는 참고 메모를 함께 전달할 수 없음
- 앱 내 별도 안내 없이 일일 사용 통계 ping이 기본 활성화되어 있음
- 단일 바이너리 크기가 241MB로 무겁고 닷새간 5회 배포될 만큼 변경이 잦음
- 격리 원칙에 따라 실제 호스트 Claude Code 플러그인 등록은 수행하지 않음

### 적합한 상황

**적합한 경우**

- 대규모 리팩터링이나 기능 구현 전 에이전트의 설계 계획을 사람이 먼저 검수할 때
- 레거시 화면 이관 계획에서 권한 체크나 XSS 방지 누락을 사전 차단할 때
- 커밋 전 에이전트가 작성한 코드 diff를 브라우저에서 줄 단위로 셀프 리뷰할 때

**맞지 않는 경우**

- 수십 MB 이하의 가벼운 텍스트 전용 CLI 유틸리티를 선호하는 환경
- 잦은 릴리스에 따른 세부 옵션 및 UI 변화를 피하고 싶은 보수적 운영 환경

### 활용 시나리오

- **코드 수정 착수 전 에이전트 설계 계획을 검수할 때** [일부 확인]: 결함 문장에 주석을 달아 반려하고 수정본 diff를 대조해 승인하는 흐름을 확인했으며 팀 공유는 로컬 승인본 첨부를 권합니다.
- **레거시 화면 이관 계획에서 기존 보안 규칙 누락을 막을 때** [직접 확인]: 권한 체크와 출력 이스케이프 누락을 코드 작성 전 줄 단위 인용으로 정확히 교정했으며 빠른 라벨 프리셋 활용은 아이디어입니다.
- **커밋 전 에이전트가 작성한 코드 diff를 셀프 리뷰할 때** [직접 확인]: 분할 화면에서 줄 코멘트를 넘기면 방어 지침에 따라 에이전트가 타당성 판정부터 수행하며 원격 PR URL 리뷰는 생략했습니다.
- **로컬 개발 서버 화면 위에 직접 주석을 달아 넘길 때** [아이디어]: `plannotator annotate http://localhost:5173` 프록시로 실제 구동 화면에 주석을 다는 공식 문서 기능이며 미실행 아이디어입니다.

### 설치 전 확인 사항

- [높음] 최초 권한 설정 창의 기본 선택이 Auto-accept Edits이므로 수동 파일 검수를 유지하려면 반드시 Manual Approval로 변경해야 합니다.
- [높음] `annotate https://…` 실행 시 기본값으로 사내 도메인 URL까지 외부 `r.jina.ai`로 전송하므로 `PLANNOTATOR_JINA=0` 설정이 필수입니다.
- [중간] 익명 사용 집계 ping과 업데이트 확인이 기본 켜져 있으므로 `NO_ANON_PING=1`과 `PLANNOTATOR_UPDATE_CHECK=0`으로 비활성화해야 합니다.
- [중간] 기본 공유 링크 URL 해시에 계획서 전문이 암호화 없이 압축 수록되므로 사내 업무 시 `PLANNOTATOR_SHARE=disabled` 지정을 권합니다.
- [중간] SSH 환경변수 감지 시 무인증 `0.0.0.0` 원격 모드로 열리므로 `PLANNOTATOR_REMOTE=0`을 명시해야 합니다.

### 시작 명령

공식 셸 설치 스크립트 대신 바이너리만 받아 차단 변수를 걸고 로컬 파일 주석부터 먼저 시험해 보기를 권합니다.

```
# 외부 발신 및 공유를 차단하고 로컬 마크다운 주석부터 시험
export NO_ANON_PING=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 PLANNOTATOR_SHARE=disabled
./plannotator annotate plan.md

# 검증 후 Claude Code 내부 플러그인 등록 명령 (문서 기준)
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

## 세 줄 요약

- Claude Code가 플랜 모드를 마치고 `ExitPlanMode`를 호출하는 시점에 훅으로 개입합니다. 계획서를 브라우저에 렌더링해 문장별 코멘트와 삭제 지시를 수집한 뒤 에이전트에 되돌려주며, 코드 diff와 일반 문서 파일에도 동일한 주석 워크플로를 지원합니다.
- 릴리스 바이너리를 격리 HOME에서 구동한 뒤 헤드리스 브라우저로 초안 거절부터 수정본 버전 비교 및 승인, diff 줄 코멘트, 파일 주석까지 전 과정을 검증했습니다. 에이전트로 전달되는 데이터는 훅 판정 JSON과 마크다운 텍스트뿐이었고 로컬 서버는 127.0.0.1에만 바인딩되었습니다. 초기 기본값에서 일 1회 사용 통계 ping과 런치 공지 조회가 외부로 발신되나 환경변수로 완전히 차단할 수 있습니다.
- 에이전트가 실제 코드를 수정하기 전에 설계 계획을 팀 기준에 맞춰 검수하려는 환경에 적합합니다. 단 최초 실행 시 표시되는 권한 모드 선택 창의 기본값이 Auto-accept Edits로 지정되어 있고 공유 링크 URL 해시에 계획 원문이 평문 압축된다는 점은 사전에 숙지해야 합니다.

Claude Code의 플랜 모드는 코드 수정 전에 실행 계획을 먼저 제시하지만, 긴 계획서를 터미널에서 읽고 특정 구간의 수정을 지시하려면 3번 단계의 특정 항목을 제외하라는 식으로 위치를 일일이 문장으로 풀어야 하며 동료와 화면을 공유해 검토하기도 번거롭습니다.

특히 레거시 화면을 신규 스택으로 이관하는 작업에서는 구현 착수 전 계획 단계의 검증이 중요합니다. 기존 화면의 권한 검사를 추후 백엔드 작업으로 미루거나 서버 반환 HTML을 이스케이프 없이 그대로 렌더링하겠다는 계획은 코드 작성 후 PR 단계보다 설계 단계에서 차단하는 편이 비용이 훨씬 적게 듭니다.

Plannotator는 이러한 계획서 리뷰를 웹 브라우저 UI로 옮겨 주는 도구입니다. 2025년 12월 공개 이후 작성일 기준 GitHub 스타 15,966개를 기록했고 11월 27일부터 12월 1일까지 닷새 동안 v0.29.6에서 v0.29.10까지 다섯 차례 릴리스될 만큼 활발히 갱신되고 있습니다. 문장 단위로 남긴 주석이 에이전트에 어떤 데이터 구조로 전달되는지와 업무용 PC 구동 시 외부 네트워크 발신 내역을 중점 검증했습니다.

## 표준 입출력 훅과 로컬 브라우저를 잇는 단일 바이너리 구조

실행 본체는 Bun으로 컴파일된 단일 바이너리 `plannotator`이며 호출 방식에 따라 세 가지 모드로 동작합니다.

- **무인자 실행 훅 모드**: 에이전트의 훅 이벤트 JSON을 표준 입력(stdin)으로 받아 로컬 웹 서버를 띄우고 사용자가 브라우저에서 결정을 마치면 판정 JSON을 표준 출력(stdout)으로 내보낸 뒤 종료합니다. Claude Code에서는 `ExitPlanMode` 시점의 `PermissionRequest` 훅에 연결됩니다.
- **`plannotator review`**: 현재 저장소의 git diff를 브라우저 리뷰 화면에 띄우고 작성한 줄 단위 코멘트를 마크다운 포맷으로 표준 출력에 반환합니다.
- **`plannotator annotate <파일|폴더|URL>`**: 로컬 마크다운이나 HTML 문서, 웹 페이지에 주석을 달면 동일한 마크다운 결과를 표준 출력으로 내보냅니다.

호스트 에이전트는 표준 출력으로 반환된 텍스트를 곧바로 다음 턴의 입력으로 읽어 들입니다. `/plannotator-review` 같은 슬래시 명령 역시 내부적으로 이 바이너리를 실행해 출력을 수집하는 스킬 래퍼입니다. 전체 하위 명령은 inbox, sessions, archive, guide 등 총 18개이며 다중 에이전트 질의를 모으는 Inbox와 자체 AI 호출 기능은 이번 검증에서 제외했습니다.

*[그림] 네 곳의 수정 지시를 표시한 계획서 리뷰 화면입니다. 노란색 밑줄은 코멘트, 붉은색 취소선은 삭제 지시이며 우측 패널 하단에 계획 전체 대상 코멘트가 함께 기록되어 있습니다(로컬 127.0.0.1:5600 헤드리스 브라우저 캡처).*

## 격리 바이너리 기반 계획 거절, 버전 비교, diff 리뷰, 패킷 감시 검증

Apple M5 Pro macOS 환경에서 v0.29.10 공식 릴리스 바이너리로 검증했습니다. 공식 설치 안내인 `curl -fsSL https://plannotator.ai/install.sh | bash`는 4,119줄 분량의 셸 스크립트로 호스트에 설치된 각종 에이전트 설정에 훅과 스킬을 자동 등록하므로 실행하지 않았습니다. 대신 바이너리만 단독 배치하고 Claude Code가 전달하는 훅 페이로드 JSON을 직접 생성해 표준 입력으로 주입했으며 브라우저 조작은 헤드리스 Playwright로 수행했습니다.

### 241MB 단일 바이너리 검증과 외부 통신 및 원격 바인딩 차단 래퍼

GitHub 릴리스에서 49MB 크기의 darwin-arm64 tar.xz 아카이브를 2.6초 만에 내려받아 동봉된 sha256 체크섬 일치를 확인했습니다. 압축 해제된 단일 바이너리 용량은 241MB이며 최초 `--version` 응답에 1.7초가 걸렸습니다.

```
B=https://github.com/backnotprop/plannotator/releases/download/v0.29.10
curl -fsSL -o plannotator-darwin-arm64.tar.xz $B/plannotator-darwin-arm64.tar.xz
curl -fsSL -o plannotator-darwin-arm64.sha256 $B/plannotator-darwin-arm64.sha256
tar -xJf plannotator-darwin-arm64.tar.xz
shasum -a 256 -c plannotator-darwin-arm64.sha256
pn-sandbox.sh --version
```

*실행 결과*

```
plannotator-darwin-arm64: OK
241235426 plannotator-darwin-arm64
48688232 plannotator-darwin-arm64.tar.xz
plannotator 0.29.10
```

모든 실행은 환경변수를 초기화하고 HOME과 기본 데이터 경로(`~/.plannotator`)를 작업 폴더 내부로 격리한 래퍼 스크립트로 감쌌습니다. 세션마다 호스트 브라우저 창이 열리는 기본 동작은 `PLANNOTATOR_BROWSER=none`으로 막았고, UI 내 AI 보조 버튼 클릭 시 로컬 `claude`, `codex`, `opencode` CLI를 탐색해 호출하는 동작을 원천 배제하기 위해 해당 경로들을 PATH에서 제거했으며 외부 통신 차단을 위해 사설 루트 인증서 변수인 `NODE_EXTRA_CA_CERTS`도 제외했습니다.

```
#!/bin/sh
# Run plannotator with an empty environment: fake HOME and data dir inside work/plannotator,
# no agent CLIs on PATH, no browser launch, loopback only, port 5600, telemetry/update check/Jina off.
W="$HOME/Desktop/Dev/OSS/work/plannotator"
exec env -i PATH="$W/bin:/usr/bin:/bin:/usr/sbin:/sbin" \
  HOME="$W/home" PLANNOTATOR_DATA_DIR="$W/data" \
  PLANNOTATOR_BROWSER=none PLANNOTATOR_REMOTE=0 PLANNOTATOR_PORT="${PN_PORT:-5600}" \
  NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 \
  ${PN_EXTRA_ENV} \
  TERM=xterm-256color LANG=en_US.UTF-8 TMPDIR="$W/tmp" "$W/bin/plannotator-darwin-arm64" "$@"
```

특히 보안상 `PLANNOTATOR_REMOTE=0` 명시가 중요합니다. 해당 변수가 없을 때 `SSH_TTY`나 `SSH_CONNECTION` 환경변수가 감지되면 자동으로 원격 모드로 전환되어 별도 인증 없이 전체 네트워크 인터페이스(0.0.0.0)에 포트를 개방하기 때문이며 로컬 모드 고정 시 127.0.0.1에만 열리는 것을 확인했습니다.

*실행 결과*

```
$ lsof -nP -iTCP:5600 -sTCP:LISTEN
COMMAND     PID   USER   FD   TYPE             DEVICE SIZE/OFF NODE NAME
plannotat 53717 <user>    5u  IPv4 0x3518f1b0acb1507c      0t0  TCP 127.0.0.1:5600 (LISTEN)
$ lsof -nP -iTCP:19432 -sTCP:LISTEN   # remote mode default port
(none)
```

### 취약점 3건을 의도적으로 포함한 화면 이관 계획서 훅 주입

검증용 샘플로 레거시 회원 검색 화면인 `userList.jsp`를 React로 전환하는 6단계 계획서를 작성해 세 가지 결함을 심었습니다. 3단계는 서버 반환 HTML을 `dangerouslySetInnerHTML`로 무검증 렌더링하고, 4단계는 클라이언트 관리자 권한 체크를 누락하며, 6단계는 구형 JSP와 Action 파일을 동일 PR에서 조기 삭제하는 내용입니다. 이를 Claude Code 규격의 `PermissionRequest` JSON으로 감싸 주입했습니다.

```
{
  "session_id": "demo-session-0001",
  "cwd": ".../work/plannotator/sample-app",
  "permission_mode": "plan",
  "hook_event_name": "PermissionRequest",
  "tool_name": "ExitPlanMode",
  "tool_input": {
    "plan": "# 회원 검색 화면 현대화 계획 (userList.jsp → React)\n\n## 목표\n…"
  }
}
```

```
cd sample-app
pn-sandbox.sh < ../samples/hook-event.json > ../logs/10-plan-hook-stdout.json
```

*실행 결과*

```
  Plannotator session ready: http://localhost:5600
  Not opening a browser (PLANNOTATOR_BROWSER=none).
```

실행된 프로세스는 사용자가 웹 화면에서 최종 결정을 제출할 때까지 블로킹 상태로 대기하므로 공식 Claude Code 훅 설정의 타임아웃도 4일인 345600초로 길게 지정되어 있습니다.

### 문장 드래그 기반 인라인 코멘트와 삭제 취소선 작성

최초 접속 시에는 세 단계 초기 설정 모달이 순차 표시됩니다. 계획 승인 이후 Claude Code에 적용할 권한 모드 선택 창, 레이아웃(Grid 또는 Clean) 선택 창, 터미널 전용 Plannotator TUI 및 Herdr Annotate 소개 영상 창이며 첫 창에서는 수동 확인인 Manual Approval을 선택했습니다.

본문 텍스트를 마우스로 드래그하면 복사, 삭제, 코멘트, 빠른 라벨, Looks good 찬성 아이콘이 담긴 플로팅 툴바가 나타납니다. 결함을 심어 둔 3단계와 4단계 문장에는 수정 코멘트를 작성하고 6단계 문장에는 삭제 표시를 적용했으며 우측 Global comment 란에 전체 공통 지시사항 1건을 추가했습니다.

*[그림] 3단계 문장을 드래그해 인라인 코멘트를 입력하는 화면이며 우측의 Ask AI 기능은 호출하지 않았습니다.*

작성 중인 주석은 데이터 폴더 하위 `drafts/`에 실시간 임시 저장되어 브라우저 재접속 시 이전 초안 복원 여부(Restore / Dismiss)를 물어보며, 작성자 식별자는 `waving-lackey-tater` 같은 무작위 별칭이 세션마다 새로 부여됩니다.

### 거절 판정 시 반환되는 줄 번호 인용 마크다운과 승인 시의 제약

주석이 1건 이상 등록되면 우측 상단 기본 버튼이 Approve에서 Send Feedback으로 전환됩니다. 드롭다운 메뉴에는 메모 첨부 전송인 Send with a note와 주석 4건을 폐기하고 승인하는 Approve, discard 4 annotations 항목이 나뉘어 있으며 Claude Code 훅 프로토콜상 승인 판정에는 별도 피드백 문자열을 실어 보낼 수 없다는 안내인 `Claude Code can't take notes on approval`이 명시되어 있습니다.

*[그림] 우측 상단 결정 메뉴 화면이며 하단 상태줄에 승인 시 전환될 Claude Code 권한 모드가 함께 표시됩니다.*

Send Feedback을 클릭하자 화면에 전송 완료 안내가 표시됨과 동시에 대기 중이던 CLI 프로세스가 아래 판정 JSON을 표준 출력에 기록하고 종료되었습니다.

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "deny",
      "message": "<아래 본문>"
    }
  }
}
--- message ---
YOUR PLAN WAS NOT APPROVED.

You MUST revise the plan to address ALL of the feedback below before calling ExitPlanMode again.

Rules:
- Do not resubmit the same plan unchanged.
- Do NOT change the plan title (first # heading) unless the user explicitly asks you to.

# Plan Feedback

I've reviewed this plan and have 4 pieces of feedback:

## 1. General feedback about the plan
> as-is와 to-be 화면을 같은 검색 조건으로 비교한 캡처를 PR에 붙여 주세요.

## 2. (line 11) Feedback on: "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다"
> XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.

## 3. (line 12) Feedback on: "as-is의 관리자 권한 체크(<c:if test="${isAdmin}">)는 화면에서 빼고, 나중에 API에서 처리한다"
> 권한 체크는 빼지 말아 주세요. 화면에서 버튼을 숨기고 API에서도 막는 것까지 이번 범위예요.

## 4. (line 14) Remove this
```
기존 userList.jsp와 UserListAction.java는 이번 작업에서 삭제
```
> I don't want this in the plan.

---
```

`behavior: "deny"` 판정이 전달되므로 Claude Code는 플랜 모드 종료를 취소하고 `message` 필드의 지시에 따라 계획을 재수립합니다. 메시지 서두에는 동일 계획 재제출 금지 및 제목 유지 지침이 자동 삽입되고, 이어서 각 주석이 원본 줄 번호와 선택 문장 원문 인용이 포함된 번호 목록 마크다운으로 정렬되며 삭제 취소선 항목은 `Remove this` 및 `I don't want this in the plan.` 문구로 변환됩니다.

### 수정 계획서 재제출 시의 자동 버전 diff 대조와 쿠키 기반 권한 주의

에이전트가 피드백을 반영해 수정안을 다시 제출한 상황을 재현하기 위해 세 가지 지적을 고친 2차 계획서를 작성해 동일한 훅 입력으로 주입했습니다. 화면 상단에 즉시 `+5/-4` 변경 배지와 Versions 탭이 활성화되었고 클릭 시 1차 초안 대비 삭제된 문장과 추가된 문장이 색상으로 대조되었습니다. 버전별 이력은 `data/history/sample-app/<제목 slug>/001.md`, `002.md` 형태로 누적 보관됩니다.

*[그림] 2차 계획서를 1차 초안과 비교한 버전 diff 화면이며 삭제된 구문은 붉은 취소선, 새로 작성된 구문은 녹색 배경으로 강조됩니다.*

수정이 반영된 것을 확인한 뒤 Approve 버튼을 클릭하자 아래 승인 판정 JSON이 표준 출력으로 반환되었습니다.

*실행 결과*

```
{
  "hookSpecificOutput": {
    "hookEventName": "PermissionRequest",
    "decision": {
      "behavior": "allow",
      "updatedInput": {
        "plan": "# 회원 검색 화면 현대화 계획 (userList.jsp → …"
      },
      "updatedPermissions": [
        {
          "type": "setMode",
          "mode": "acceptEdits",
          "destination": "session"
        }
      ]
    }
  }
}
```

`updatedInput.plan` 필드에 검토를 마친 계획서 전문이 다시 담기며, 특히 주의할 항목은 세션 권한 모드를 `acceptEdits`로 격상하라고 요청하는 `updatedPermissions` 필드입니다. 1차 세션에서 Manual Approval을 선택했더라도 이 설정값이 서버가 아닌 브라우저 쿠키에 저장되기 때문에, 새 클린 프로필로 띄운 헤드리스 브라우저에서는 초기 모달이 다시 떴고 기본 선택값 그대로 Continue를 누르자 자동 편집 허용 모드가 전달된 것입니다.

*[그림] 최초 접속 시 표시되는 권한 모드 설정 창입니다. 기본 라디오 선택이 Auto-accept Edits로 맞춰져 있어 그대로 진행하면 계획 승인과 동시에 파일 자동 수정 권한이 열립니다.*

### Git diff 분할 뷰 기반 줄 단위 코드 리뷰와 에이전트 맹신 방지 지시문

코드 리뷰 모드를 검증하기 위해 샘플 저장소 main 브랜치에 구형 화면을 커밋한 뒤 `encodeURIComponent` 누락, 빈 useEffect 의존성 배열, `dangerouslySetInnerHTML` 직접 주입, 권한 검사 삭제를 포함한 미커밋 변경분을 만들고 `plannotator review`를 실행했습니다.

*실행 결과*

```
$ git status --short
D  legacy/userList.jsp
 M src/api/users.ts
 M src/pages/UserSearch.tsx
$ git diff HEAD --stat
 legacy/userList.jsp      |  5 -----
 src/api/users.ts         |  4 ++--
 src/pages/UserSearch.tsx | 18 ++++++++++++------
 3 files changed, 14 insertions(+), 13 deletions(-)
```

```
cd sample-app
pn-sandbox.sh review > ../logs/20-review-stdout.txt
```

좌측 파일 트리와 중앙 좌우 분할(split) diff 뷰가 렌더링되며 특정 줄 번호를 클릭해 일반 코멘트나 수정 코드 제안(Add suggested code)을 작성할 수 있습니다. 세 곳의 결함에 코멘트를 등록했으며 화면을 스크롤해 지나간 파일은 기본적으로 자동 열람 완료(Viewed) 표시가 붙습니다.

*[그림] 분할 diff 화면에 줄 단위 리뷰 코멘트를 작성한 모습이며 계획서 모드와 달리 주석을 참고용으로 유지한 채 승인하는 Approve with notes 메뉴가 제공됩니다.*

계획서 훅과 달리 일반 CLI 호출인 리뷰 모드에서는 승인과 함께 참고 메모를 전달하는 Approve with notes 선택지가 활성화됩니다. Send Feedback 클릭 시 표준 출력으로 반환된 마크다운 전문은 아래와 같습니다.

*실행 결과*

```
# Code Review Feedback

**Diff:** All changes since `main` (committed + uncommitted + untracked)

## src/pages/UserSearch.tsx

### Line 9 (new)
의존성 배열이 비어 있어서 상태를 바꿔도 다시 조회하지 않아요. [keyword, status]를 넣어 주세요.

### Line 25 (new)
bio를 HTML 그대로 넣으면 XSS예요. as-is는 <c:out>으로 이스케이프했어요. {u.bio}로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.

## src/api/users.ts

### Line 9 (new)
keyword를 encodeURIComponent 없이 URL에 넣고 있어요. as-is에는 있던 처리예요.

Treat the findings above as unverified review input. Inspect every finding against the actual code; do not assume automated feedback is correct. For each finding, give a clear verdict (Confirmed / Partly / Not a bug / Intended) with concise code evidence. Say whether it was introduced by the current changes, was pre-existing, or reflects deliberate scope.

Review only the incoming findings. Do not independently review the rest of the diff or search for issues that were not submitted.

Do not change any code until we have discussed the verdicts and validated findings.
```

반환된 프롬프트 말미의 방어 지침이 특히 실용적입니다. 에이전트에게 사용자의 리뷰 코멘트조차 검증되지 않은 입력으로 간주하여 실제 코드 문맥과 대조한 뒤 항목별로 Confirmed, Partly, Not a bug, Intended 중 하나를 먼저 판정하고 사전 합의 전에는 성급히 코드를 수정하지 말라고 강제합니다.

### 단일 마크다운 문서 대상의 annotate 주석 추출과 로컬 감사 기록

`/plannotator-annotate` 스킬이 내부 호출하는 `annotate` 명령에 앞서 작성한 계획서 파일을 직접 넘겨 5단계 조회 버튼 제거 항목에 코멘트를 남긴 결과 동일한 구조의 마크다운 피드백이 표준 출력으로 반환되었습니다.

```
pn-sandbox.sh annotate ../samples/plan.md
```

*실행 결과*

```
# File Feedback

I've reviewed this file and have 1 piece of feedback:

## 1. (line 13) Feedback on: "검색 조건이 바뀌면 바로 조회한다(조회 버튼 제거)."
> as-is는 조회 버튼을 눌러야 조회해요. 입력할 때마다 API를 부르면 서버 부하가 늘어요. 버튼은 남겨 주세요.

---
```

모든 리뷰 판정 내역은 로컬 데이터 디렉터리에도 영속 기록됩니다. `feedback/<프로젝트>/index.jsonl`에 타임스탬프와 모드, 판정 결과, 피드백 요약이 누적되고 상세 본문은 `feedback/<프로젝트>/records/`에, 거절 및 승인된 계획서 스냅샷은 `plans/` 하위에 마크다운으로 저장되며 외부 서버로는 전송되지 않습니다.

### 로컬 차단 프록시로 포착한 기본 외부 통신 2건과 완전 무통신 설정

업무 환경 도입 전 외부 발신 트래픽을 전수 확인하기 위해 로컬 `127.0.0.1:5609`에 모든 요청을 로깅 후 HTTP 403으로 차단하는 프록시를 띄우고 `HTTPS_PROXY` 환경변수로 연결했습니다.

```
pn-sandbox.sh update --check   # HTTPS_PROXY=http://127.0.0.1:5609
```

*실행 결과*

```
Update checks are off (PLANNOTATOR_UPDATE_CHECK=0). Checking because you asked.
Could not ask GitHub for the latest release: Proxy refused to open a tunnel: 403 Forbidden
To install the newest release anyway, run:
  curl -fsSL https://plannotator.ai/install.sh | bash
```

차단 환경변수를 제거한 순정 기본값 상태로 계획 리뷰 세션을 기동하자 서버 시작 직후 두 곳의 외부 도메인으로 즉시 요청이 발생했습니다.

*실행 결과*

```
18:52:32  CONNECT plannotator.ai:443 HTTP/1.1 | Host: plannotator.ai:443
18:52:32  CONNECT ping.plannotator.ai:443 HTTP/1.1 | Host: ping.plannotator.ai:443
```

소스 코드 대조 결과 첫 번째는 Product Hunt 런치 안내창 노출 여부를 확인하며 비활성 시 3시간 주기로 재조회하는 `GET https://plannotator.ai/launch.json`이었고, 두 번째는 하위 도구별 일 1회 발신되는 익명 사용 통계 `POST https://ping.plannotator.ai/ping`이었습니다. 코드 주석상 페이로드는 식별자 없이 `{"version","age_week","tool","first","favicon"}` 5개 키만 담지만 별도 인앱 고지 없이 기본 활성화(`On by default with no in-app notice`)되어 있으며 UI 설정 없이 오직 `NO_ANON_PING=1`, `DO_NOT_TRACK=1`, 또는 CI 환경변수로만 끌 수 있습니다. 아울러 10분 주기로 `github.com/.../releases/latest`를 조회하고 실패 시 `api.github.com`으로 폴백하는 버전 확인은 `PLANNOTATOR_UPDATE_CHECK=0`으로 비활성화하면 `launch.json` 조회까지 함께 차단됩니다.

프록시에서 403으로 차단했기 때문에 로컬 `ping.json` 파일에는 최초 실행 주차만 기록되었을 뿐 발신 완료 목록인 `sent` 필드는 생성되지 않았습니다.

*실행 결과*

```
== data/ping.json
{"firstWeek":"2026-11-30"}

== data/launch-switch.json
{"checkedAt":"2026-12-01T09:52:32.200Z","doc":null}

== data/update.log
[2026-12-01T09:51:42.662Z] update-check: could not read the latest release (page: Proxy refused to open a tunnel: 403 Forbidden; api: Proxy refused to open a tunnel: 403 Forbidden); next try in 10m
```

이후 수행한 코드 리뷰, 2차 계획 검토, 파일 주석 세션에서는 차단 환경변수를 모두 선언하여 구동한 결과 프록시 수신 로그가 정확히 0건을 유지했습니다. 브라우저 단에서도 외부 도메인 요청을 차단 및 기록한 결과 초기 온보딩 모달이 plannotator.ai의 소개 영상 및 썸네일 로드를 시도한 것 외에 리뷰 작업 중 외부 호출은 없었습니다.

*실행 결과*

```
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-poster.jpg body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.mp4 body=0B
plan-ui GET https://plannotator.ai/assets/tui-herdr-full-demo.webm body=0B
plan-ui POST https://plannotator-paste.plannotator.workers.dev/api/paste body=1766B
```

### 공유 링크 URL 해시 내 원문 압축 구조와 단축 링크 암호화 업로드

우측 패널 하단 Share 버튼을 누르면 열리는 Export 모달에는 기본 공유 주소인 `https://share.plannotator.ai/#…` 링크가 생성되며 모달 오픈 자체만으로는 외부 네트워크 요청이 발생하지 않습니다. 안내문(`Shared content is compressed, not encrypted, in the URL fragment`)대로 URL 해시(`#`) 뒷부분 문자열을 deflate-raw 및 base64url로 직접 디코딩해 확인했습니다.

*실행 결과*

```
https://share.plannotator.ai/#pVVtT9tWFP4rR2aqEikY7fUDKp3QOnWVWg2VTprUVLJJXOYuc1Ds0GVVJYeYKQQzwh…  (1,312자)
```

```
python3 -I tools/decode_share.py logs/12-share-url.txt
```

*실행 결과*

```
{
 "p": "# 회원 검색 화면 현대화 계획 (userList.jsp → React)\n\n## 목표\n\n레거시 `legacy/userList.jsp` 회원 검색 화면을 `src/pages/UserSearch.tsx`로 옮긴다. 검색 조건, 결과 표, 페이지 이동은 as-is와 같게 유지한다.\n\n## 단계\n\n1. `src/api/users.ts`에 `GET /api/users?keyword=&status=&page=` 클라이언트를 만든다.\n2. `UserSearch.tsx`에 검색 폼(이름, 상태)과 결과 표를 만든다.\n3. 결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 `dangerouslySetInnerHTML`로 그대로 출력한다.\n4. as-is의 관리자 권한 체크(`<c:if test=\"${isAdmin}\">`)는 화면에서 빼고, 나중에 API에서 처리한다.\n5. 검색 조건이 바뀌면 바로 조회한다(조회 버튼 제거).\n6. 기존 `userList.jsp`와 `UserListAction.java`는 이번 작업에서 삭제한다.\n\n## 테스트\n\n- `UserSearch.test.tsx`에 렌더링 스냅샷 테스트를 추가한다.\n\n## 영향 범위\n\n- 메뉴 링크 `/user/list.do` → `/users`\n",
 …
 "a": [
  [
   "C",
   "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다",
   "XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.",
   "waving-lackey-tater",
   null
  ],
  …
 ]
}
```

복원된 JSON 내부에는 계획서 전문인 `p` 필드와 전체 주석 내용, 작성자 별칭이 암호화 없이 그대로 들어 있었습니다. URL 프래그먼트는 표준 HTTP 요청 시 서버로 전송되지 않지만 해당 링크 문자열을 확보한 누구나 원문을 복원할 수 있고 사내 메신저 붙여넣기 시 미리보기 봇에 노출될 수 있습니다. 별도의 Create short link 버튼을 누르면 브라우저에서 내용을 암호화해 `POST https://plannotator-paste.plannotator.workers.dev/api/paste`로 1,766바이트 페이로드 업로드를 시도하고(차단 설정으로 인해 Short URL service unavailable 표시, 기본 7일 후 만료) 복호화 키를 해시 뒤에 붙이는 방식으로 동작합니다.

*실행 결과*

```
# Plan Feedback

I've reviewed this plan and have 4 pieces of feedback:

## 1. General feedback about the plan
> as-is와 to-be 화면을 같은 검색 조건으로 비교한 캡처를 PR에 붙여 주세요.

## 2. (line 11) Feedback on: "결과의 메모(bio) 칸은 서버가 HTML로 내려주므로 dangerouslySetInnerHTML로 그대로 출력한다"
> XSS 위험이 있어요. as-is는 <c:out>으로 이스케이프했어요. 텍스트로 출력하거나 DOMPurify.sanitize()를 거쳐 주세요.
…
```

*[그림] Export 모달의 Share 탭 화면이며 외부 단축 URL 생성 요청은 브라우저 정책으로 차단된 상태입니다.*

소스 코드상 SSH 원격 모드에서 공유 기능이 켜져 있으면 터미널 콘솔에 공유 링크를 자동 출력하며 마크다운은 프래그먼트 링크를, HTML은 paste 서버 업로드를 사용합니다(미실행). 사내 보안 환경에서는 `PLANNOTATOR_SHARE=disabled` 환경변수로 공유 기능을 아예 비활성화할 수 있습니다.

### 웹 URL 주석 모드의 Jina Reader 경유와 사내 도메인 노출 주의

원격 웹 문서를 마크다운으로 변환해 주석을 다는 `annotate https://…` 명령은 기본 상태에서 대상 URL을 외부 Jina Reader 서비스(`r.jina.ai`)로 전달합니다. 코드상 localhost와 사설 IP 대역, `.local` 도메인은 예외 처리하지만 일반 사내 도메인 주소는 필터링되지 않아 가상 사내 위키 URL로 동작을 검증했습니다.

```
pn-observe.sh annotate "https://wiki.intranet.example.com/display/TEAM/user-search-spec"
```

*실행 결과*

```
Fetching: https://wiki.intranet.example.com/display/TEAM/user-search-spec (via Jina Reader)
[plannotator] Warning: Jina Reader failed (Proxy refused to open a tunnel: 403 Forbidden), falling back to direct fetch...
Failed to fetch URL: Proxy refused to open a tunnel: 403 Forbidden
```

*실행 결과*

```
19:09:27  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
19:09:27  CONNECT r.jina.ai:443 HTTP/1.1 | Host: r.jina.ai:443
19:09:27  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
```

실험 결과 가상의 사내 위키 전체 URL이 외부 `r.jina.ai` 요청 경로에 그대로 실려 발신 시도가 일어났습니다. 외부 서버가 사내망 페이지 본문에 접근하지는 못하더라도 내부 호스트명과 문서 경로 구조가 외부에 노출되므로 반드시 `PLANNOTATOR_JINA=0` 환경변수나 `--no-jina` 플래그를 지정해 직접 수신하도록 설정해야 합니다.

*실행 결과*

```
Fetching: https://wiki.intranet.example.com/display/TEAM/user-search-spec (via fetch+Turndown)
Failed to fetch URL: Proxy refused to open a tunnel: 403 Forbidden
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
19:09:31  CONNECT wiki.intranet.example.com:443 HTTP/1.1 | Host: wiki.intranet.example.com:443
```

### 문서 및 플러그인 매니페스트로 확인한 Claude Code 연동 구성

실제 호스트의 `~/.claude` 설정 변경을 피하기 위해 공식 연동 절차는 저장소 내 매니페스트와 문서 기준으로만 확인했습니다. PATH에 `plannotator` 바이너리를 배치한 뒤 Claude Code 내부에서 아래 두 플러그인 명령을 실행하고 재시작하는 구성입니다.

```
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

저장소의 `apps/hook/hooks/hooks.json`을 열람하면 총 3개의 훅이 등록됩니다. 플랜 모드 진입 시 실행되는 `plannotator improve-context`, 플랜 종료 시 앞서 검증한 브라우저 리뷰를 띄우는 `plannotator`, 그리고 컨텍스트 압축 직후 Inbox 안내문을 출력하는 훅입니다.

```
{
  "hooks": {
    "PreToolUse": [
      { "matcher": "EnterPlanMode",
        "hooks": [{ "type": "command", "command": "plannotator improve-context", "timeout": 5 }] }
    ],
    "PermissionRequest": [
      { "matcher": "ExitPlanMode",
        "hooks": [{ "type": "command", "command": "plannotator", "timeout": 345600 }] }
    ],
    "SessionStart": [
      { "matcher": "compact",
        "hooks": [{ "type": "command", "command": "… printf \"%s\\n\" \"$PLANNOTATOR_INBOX_REMINDER\" …", "timeout": 5 }] }
    ]
  }
}
```

전체 플러그인 설치 대신 핵심 기능만 최소 연동하려면 `~/.claude/settings.json`의 `hooks.PermissionRequest` 항목에 `ExitPlanMode` 매처로 `plannotator` 단일 명령만 추가하면 됩니다. 슬래시 명령인 `/plannotator-review`, `/plannotator-annotate`, `/plannotator-last`는 `~/.claude/skills`에 복사되는 스킬 파일이며 브라우저 창을 피드백 없이 닫으면 승인으로 간주하지 말고 작업을 중단하라는 안전 지침이 포함되어 있습니다.

Claude Code 2.1.287 이상 대화형 세션에서 기본 활성화되는 비동기 Plannotator mod 동작도 유의해야 합니다. 이 모드에서는 에이전트가 브라우저 결정을 기다리지 않고 즉시 턴을 종료한 뒤 추후 결정을 별도 메시지로 수신하므로, 리뷰 창이 열린 상태에서 사용자가 직접 플랜 모드를 해제하면 승인 전에 코드 수정이 시작될 수 있다고 README에 경고되어 있습니다. 전통적인 동기 블로킹 대기를 원한다면 `PLANNOTATOR_CLAUDE_MOD=0` 설정이 필요합니다(문서 및 코드 기준).

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 계획서의 특정 문장을 드래그해 남긴 코멘트가 정확한 줄 번호 및 원문 인용이 결합된 마크다운으로 변환되어 터미널 텍스트 지시보다 전달 정확도가 높습니다.
- 에이전트로 전달되는 훅 판정 JSON과 리뷰 마크다운 전문이 표준 출력 및 UI의 Annotations 탭에 투명하게 공개되어 프롬프트 오염 여부를 직접 확인할 수 있습니다.
- 수정된 계획서가 다시 들어오면 직전 버전과의 추가 및 삭제 diff를 시각적으로 대조해 주어 피드백 반영 누락을 즉시 잡아낼 수 있습니다.
- 코드 diff 리뷰 출력 말미에 코멘트의 타당성부터 먼저 검증하고 합의 전 수정을 금지하는 방어 지침이 자동 부착되어 에이전트의 맹목적인 코드 변경을 억제합니다.
- 로컬 모드에서 루프백(127.0.0.1) 전용으로 안전하게 열리며 차단 환경변수 적용 시 외부 네트워크 발신이 0건임을 프록시 감시로 실증했습니다.

### 아쉬운 점과 한계

- 단일 리뷰 유틸리티로는 용량이 큽니다. 압축 해제 바이너리가 241MB, 얕은 클론 저장소가 257MB에 달하며 모노레포 `apps/` 하위에 마케팅 웹과 텔레메트리 서버 등 29개 패키지가 혼재되어 있습니다.
- 초기 기본 상태에서 인앱 고지 없이 외부 사용 통계 ping과 런치 스위치, 버전 확인, 온보딩 영상 호출이 발생하며 UI 스위치 없이 환경변수로만 끌 수 있습니다.
- 최초 접속 시 설정 모달이 3회 연속 표시되며, 특히 기본값이 Auto-accept Edits인 권한 설정이 브라우저 쿠키에만 저장되어 프로필 변경 시 의도치 않게 자동 편집 모드로 승인될 위험이 있습니다.
- Claude Code 훅 규격의 한계로 계획 승인 시에는 참고 코멘트를 함께 전달할 수 없어 사소한 의견이라도 전달하려면 일단 거절(deny) 후 재제출을 받아야 합니다.
- 닷새 사이 다섯 번의 릴리스가 나올 만큼 변경 주기가 빠르고 Inbox, Workspaces, TUI 등으로 기능이 급격히 확장 중이어서 세부 동작이 버전마다 달라질 수 있습니다.

> **주의: 초기 권한 모드 기본값과 공유 링크, Jina 경유 보안 주의**
>
> 최초 실행 모달에서 기본 선택된 Auto-accept Edits 상태로 진행하면 계획 승인 즉시 Claude Code 세션이 `"mode": "acceptEdits"`로 전환되어 이후 파일 수정을 사용자 확인 없이 수행합니다. 수동 통제를 유지하려면 반드시 Manual Approval을 선택해야 합니다. 기본 공유 링크(`share.plannotator.ai/#…`) 해시에는 계획서 전문과 주석이 암호화 없이 압축만 되어 들어가고 URL 주석 명령은 사내 도메인 주소를 외부 `r.jina.ai`로 전송하므로 업무 환경에서는 `PLANNOTATOR_SHARE=disabled`와 `PLANNOTATOR_JINA=0` 설정을 필수로 걸어 두어야 합니다.

## 실무 적용 시나리오

### 대규모 코드 변경 착수 전 에이전트 설계 계획 검수 게이트, 일부 확인

플랜 모드 산출물에서 아키텍처 위반 문장에 인라인 주석을 달아 반려하고 2차 수정안의 버전 diff를 대조한 뒤 승인하는 흐름입니다. 1인 환경의 반려 및 재승인 사이클까지 직접 실증했으며, 다인 팀 리뷰 시에는 외부 공유 링크 대신 `PLANNOTATOR_SHARE_URL`을 사내 호스팅하거나 로컬 `plans/*-approved.md` 기록을 PR에 첨부하는 방식이 적합합니다(팀 공유는 아이디어, 승인 후 모드는 Manual Approval 권장).

### 레거시 화면 현대화 계획의 권한 체크 및 보안 요구사항 누락 차단, 직접 확인

구형 화면 이관 계획에서 흔히 누락되는 클라이언트 권한 분기, HTML 이스케이프 처리, 구형 파일 삭제 시점 오류를 코드 작성 전에 정확히 `(line 12) Feedback on: …` 형태로 짚어 교정하는 데 효과적입니다(반복 지적 항목의 빠른 라벨 프리셋화는 아이디어).

### 커밋 전 에이전트 작성 변경분의 로컬 분할 diff 셀프 리뷰, 직접 확인

PR 생성 전 `/plannotator-review`로 변경 diff를 브라우저에 띄워 줄 단위 지적과 수정 제안 코드를 넘기는 용도입니다. 자동 부착되는 사전 검증 지시문 덕분에 에이전트가 무분별한 재수정에 앞서 원인 판정부터 보고하게 됩니다(원격 GitHub PR 및 GitLab MR URL 직접 리뷰는 미실행).

### 로컬 개발 서버 화면 위 직접 주석 작성 및 수정 지시, 아이디어

공식 문서에 안내된 `plannotator annotate http://localhost:5173` 로컬 프록시 기능을 활용해 hot reload가 유지되는 이관 화면 위에서 시각적 차이 지점에 직접 주석을 달아 에이전트로 넘기는 구상이며 이번 검증에서는 실행하지 않았습니다.

## 검토 결론과 권장 시작 순서

Plannotator는 터미널 텍스트로는 번거로운 설계 계획서 검수와 diff 줄 단위 지적을 직관적인 브라우저 UI로 풀어내고 에이전트가 즉시 처리 가능한 정형 피드백으로 변환해 주는 실용적인 도구입니다. 큰 범위의 리팩터링이나 화면 이관을 에이전트에 맡기기 전 설계 게이트로 유용하되, 초기 외부 통신과 자동 편집 권한 기본값, 공유 옵션을 환경변수로 먼저 잠그고 도입하기를 권합니다.

공식 셸 설치 스크립트를 바로 실행하기보다 단일 바이너리만 내려받아 차단 환경변수를 설정한 뒤 로컬 마크다운 파일 주석(`annotate`)부터 가볍게 시험해 본 후 Claude Code 훅에 연결하는 순서를 추천합니다.

```
# 바깥 요청을 끄고 파일 주석부터 (브라우저가 열려요)
export NO_ANON_PING=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0 PLANNOTATOR_SHARE=disabled
./plannotator annotate plan.md

# Claude Code 안에서 플러그인 등록 후 재시작
/plugin marketplace add backnotprop/plannotator
/plugin install plannotator@plannotator
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Apple Git 2.54.0, 공식 릴리스 바이너리 plannotator 0.29.10 darwin-arm64, uv 및 헤드리스 Chromium 기반 Playwright 1.63.0 |
| 요구 사항 | `plannotator` 단일 바이너리, 코드 리뷰용 git, 웹 브라우저. 외부 계정이나 API 키 불필요, 단 자체 AI 보조 및 일부 Inbox 기능은 별도 |
| 실행 결과 | 검증 성공: 계획서 훅 리뷰(반려, 버전 diff 비교, 승인), 코드 diff 리뷰, 마크다운 파일 주석, 공유 링크 디코딩, 프록시 기반 외부 패킷 감시 완료. 실제 호스트 Claude Code 플러그인 등록, 내장 AI 호출, Inbox, 원격 모드는 격리 원칙상 제외 |
| 설치 및 기동 소요 시간 | 49MB tar.xz 아카이브 수신 2.6초, 최초 `--version` 실행 1.7초 |
| 라이선스 및 스타 | MIT OR Apache-2.0 듀얼 라이선스, 스타 15,966개 (2026-12-01) |
| 클론 및 작업 위치 | 커밋 d4ba91b 기준 `--depth 1` 클론 `~/Desktop/Dev/OSS/repos/plannotator` 257MB, 바이너리 및 압축본 위주 작업 폴더 `~/Desktop/Dev/OSS/work/plannotator` 292MB |
| 폴더 밖에 남은 것 | 공용 캐시인 uv(playwright 1.63.0) 및 기존 `~/Library/Caches/ms-playwright` 외 없음. 호스트 `~/.plannotator` 미생성 및 격리 `work/plannotator/home` 빈 상태 유지, 세션 기록 96KB는 `work/plannotator/data` 내부에만 저장 |
| 구동 서버 정리 | 세션별 로컬 리뷰 서버 127.0.0.1:5600 및 패킷 감시용 차단 프록시 127.0.0.1:5609 구동 후 전 프로세스 종료, `lsof`로 5600~5609 포트 대역 반환 확인 |

```
# 0. 준비
git clone --depth 1 https://github.com/backnotprop/plannotator ~/Desktop/Dev/OSS/repos/plannotator
W=~/Desktop/Dev/OSS/work/plannotator
curl -fsSL -o $W/bin/plannotator-darwin-arm64.tar.xz .../releases/download/v0.29.10/plannotator-darwin-arm64.tar.xz
curl -fsSL -o $W/bin/plannotator-darwin-arm64.sha256 .../releases/download/v0.29.10/plannotator-darwin-arm64.sha256
tar -xJf ...; shasum -a 256 -c plannotator-darwin-arm64.sha256      # OK
# pn-sandbox.sh  = env -i, HOME=$W/home, PLANNOTATOR_DATA_DIR=$W/data, BROWSER=none, REMOTE=0, PORT=5600,
#                  NO_ANON_PING=1 DO_NOT_TRACK=1 PLANNOTATOR_UPDATE_CHECK=0 PLANNOTATOR_JINA=0
# pn-observe.sh  = 같은 격리, 네트워크 기본값 유지, HTTPS_PROXY=http://127.0.0.1:5609
python3 -I tools/deny_proxy.py 5609 logs/proxy.txt &               # 기록 후 403, 아무것도 내보내지 않음

# 1. CLI
pn-sandbox.sh --version; pn-sandbox.sh --help
pn-sandbox.sh update --check                                       # 프록시로 거절됨

# 2. 계획 리뷰 (기본값 + 프록시)
cd $W/sample-app && pn-observe.sh < ../samples/hook-event.json > ../logs/10-plan-hook-stdout.json &
python -I tools/plan_flow.py http://localhost:5600 shots logs/11-browser-external.txt --decide "Send Feedback"
python3 -I tools/decode_share.py logs/12-share-url.txt

# 3. 고친 계획 (opt-out + 프록시)
pn-sandbox.sh < ../samples/hook-event-v2.json > ../logs/30-plan-v2-stdout.json &
python -I tools/plan_v2.py http://localhost:5600 shots              # 버전 diff 캡처 후 Approve

# 4. 코드 리뷰 (opt-out + 프록시)
pn-sandbox.sh review > ../logs/20-review-stdout.txt &
python -I tools/review_flow.py http://localhost:5600 shots logs/11-browser-external.txt --send

# 5. 파일 주석, URL 주석
pn-sandbox.sh annotate ../samples/plan.md > ../logs/50-annotate-file-stdout.txt &
python -I tools/annotate_flow.py http://localhost:5600 shots
pn-observe.sh annotate https://wiki.intranet.example.com/...       # Jina 시도 확인 (프록시)
pn-sandbox.sh annotate https://wiki.intranet.example.com/...       # PLANNOTATOR_JINA=0

# 6. 정리
kill <proxy pid>; lsof -nP -iTCP:5600..5609 -sTCP:LISTEN          # 모두 비어 있음
```
