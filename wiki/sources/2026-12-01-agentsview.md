---
name: 2026-12-01-agentsview
description: "원문 글: agentsview, 에이전트 세션과 비용을 한 화면에. 코딩 에이전트가 남긴 세션 파일을 로컬 SQLite에 모아 대화 기록, 검색, 토큰 비용, 세션 품질을 웹 화면과 CLI로 보여 주는 Go 단일 바이너리입니다."
metadata:
  type: "article"
  title: "agentsview, 에이전트 세션과 비용을 한 화면에"
  date: "2026-12-01"
  repo: "kenn-io/agentsview"
  tags: ["AI", "세션 분석", "토큰 비용", "Claude Code", "Codex"]
  reading_minutes: 28
  byline: "github.com/kenn-io/agentsview 읽는 데 28분 v0.49.1 (71c4134)"
  human_page: "../../site/2026-12-01-agentsview.html"
---

# agentsview, 에이전트 세션과 비용을 한 화면에

코딩 에이전트가 남긴 세션 파일을 로컬 SQLite에 모아 대화 기록, 검색, 토큰 비용, 세션 품질을 웹 화면과 CLI로 보여 주는 Go 단일 바이너리입니다.

## 요약

Claude Code, Codex 등 코딩 에이전트의 세션 로그를 로컬 SQLite에 모아 대화, 검색, 토큰 비용, 세션 헬스를 보여 주는 Go 단일 바이너리입니다.

**판정: 다중 에이전트 세션 및 비용 점검에 도입 권장** 단일 바이너리로 빠르게 기동하며 여러 에이전트의 작업 기록과 캐시 반영 토큰 비용을 정확히 합산합니다. 다만 웹 한국어 검색은 조사 결합어를 놓치고 활동 인사이트 버튼이 로컬 `claude` CLI로 세션 요약을 넘기므로 주의점을 확인하고 써야 합니다.

### 로컬 세션 수집과 조회 아키텍처

1. **세션 로그 탐색**: `~/.claude`와 `~/.codex` 등 HOME 하위 에이전트 JSONL 파일을 읽어 들입니다.
2. **SQLite 색인 적재**: 파싱한 메시지와 토큰 수치를 `~/.agentsview` 아래 `sessions.db`에 저장합니다.
3. **루프백 웹 대시보드**: `127.0.0.1`에 웹 UI와 API를 띄우고 파일 변경을 실시간 반영합니다.
4. **CLI 및 MCP 연동**: `report usage`, `session search`, 읽기 전용 MCP 서버가 동일 데몬을 조회합니다.

### 여러 에이전트에 흩어진 JSONL 세션과 월간 비용을 한 화면에 모읍니다

Claude Code와 Codex를 함께 쓰면 과거 버그 수정 세션을 찾거나 누적 토큰 비용을 합산할 때 `~/.claude/projects`와 `~/.codex/sessions` 아래 날짜별 JSONL을 일일이 뒤져야 합니다.

agentsview는 50종 이상의 에이전트 로그를 단일 웹 화면과 CLI로 묶어 주는 MIT 라이선스 도구입니다. Go 백엔드와 Svelte 5 화면을 단일 바이너리에 담았고 한국어를 포함한 8개 언어를 기본 지원합니다.

*[그림] 합성 세션 7개를 적재한 첫 화면입니다. 왼쪽에 세션 목록, 오른쪽에 요약 지표와 활동 히트맵이 표시됩니다.*

### 가짜 HOME 격리 환경에서 147개 탐색 경로를 먼저 검증한 뒤 기동했습니다

실제 개인 세션 노출을 막기 위해 가짜 HOME 안에만 합성 FE 세션 7개(Claude Code 4개, Codex 3개)를 생성했습니다.

`agentsview doctor sync`로 확인한 147개 탐색 경로가 전부 가짜 HOME 내부로 한정된 것을 검증한 뒤 루프백 서버를 띄웠습니다.

1. **릴리스 바이너리 수신**: Node나 npm 없이 실행되는 단일 바이너리를 작업 폴더에 내려받았습니다.
2. **환경 변수 격리**: `env -i`와 가짜 HOME 래퍼로 실제 홈 접근을 차단했습니다.
3. **합성 세션 생성**: 그리드 이관과 쿠키 장애 등 7개 세션 로그를 작성했습니다.
4. **사전 경로 검증**: `doctor sync`로 실제 `~/.claude` 미접근을 확인했습니다.
5. **루프백 기동 및 캡처**: `127.0.0.1` 서버를 띄워 headless 브라우저로 점검했습니다.

- 28 ms: 합성 세션 파일 7개 초기 동기화 시간, 1회
- 147 줄: `doctor sync` 탐색 경로 수, 전부 가짜 HOME 하위
- 148 MB: 웹 에셋이 내장된 단일 바이너리 크기, 압축 55.8MB

기본 머신 라벨은 시스템 호스트 이름을 그대로 표시하므로 화면 공유 시 계정명이 드러나지 않도록 `config.toml`에 `local_machine_name = "demo-mac"`을 지정했습니다.

### Read 파일 본문은 제외하지만 Bash 출력 속 비밀값은 대화창에 그대로 노출됩니다

기본 설정에서 에이전트가 Read나 Glob으로 읽은 파일 본문은 저장되지 않고 글자 수만 남습니다. 반면 Bash, Grep, Edit 실행 결과는 원문이 그대로 DB에 기록됩니다.

탐지 시험용으로 `git grep` 출력에 심어 둔 가짜 AWS 키는 시크릿 목록과 `session export`에서는 마스킹되었으나 웹 대화 상세 화면에서는 펼치는 즉시 평문으로 표시되었습니다.

*[그림] 로그인 쿠키 장애 세션 상세 화면입니다. 펼친 Bash 출력 안에 시험용 가짜 AWS 키가 마스킹 없이 표시됩니다.*

화면을 띄워 두고 동료와 함께 볼 때는 대화창 내부에 민감값이 그대로 보인다는 점을 유의해야 합니다.

### 웹 전체 텍스트 검색은 한국어 조사에서 막히고 CLI 부분 검색으로 보완됩니다

`SameSite`나 `OrderGrid` 같은 영문 식별자는 정확히 검색되었으나, 공백 단위 SQLite FTS5를 쓰는 웹 검색창에서는 스크롤로 조회했을 때 스크롤이 끊긴다처럼 조사가 붙은 세션이 누락되었습니다.

*[그림] 웹 검색창에서 스크롤을 조회한 결과입니다. 조사가 붙은 스크롤이, 스크롤도 세션이 결과에서 빠졌습니다.*

CLI `session search`는 기본이 부분 문자열 검색이라 조사 결합어도 찾아냅니다. 다만 CLI는 메시지 1개짜리 one-shot 세션을 기본 제외하므로 단발 Codex 작업까지 포함하려면 `--include-one-shot` 플래그를 붙여야 합니다.

### 캐시 읽기와 쓰기를 분리한 모델별 비용 계산이 수계산과 일치했습니다

사용량 탭에서 7개 세션 합계 비용은 US$0.68, 캐시 적중률은 95.4%로 집계되었습니다.

Opus 세션 0.2566달러 표기 $0.26과 Codex 세션 0.0687달러 표기 $0.07 모두 캐시 차등 단가 수계산과 정확히 일치했으며, 외부 단가표 수신을 막은 상태에서도 내장 LiteLLM 스냅숏으로 정상 계산되었습니다.

*[그림] 최근 30일 비용 대시보드입니다. 프로젝트별 추이 그래프와 비중 트리맵이 표시됩니다.*

*[그림] 하단의 캐시 절감액(US$1.94 절감)과 Sonnet 대 Opus 직접 비교 표입니다.*

### LLM 호출 없이 실패 복구 시퀀스와 세션 헬스 점수를 계산합니다

Bash가 2회 실패한 세션은 94점으로 감점되었고 Edit 수정을 거쳐 복구된 도구 시퀀스가 메시지 번호와 함께 시각화되었습니다.

품질 탭도 모델 비용 없이 반복 실패 세션을 짚어 주었으나, CLI `session health` 표의 FAILS 열이 0으로 나오는 표시 불일치와 비밀값 노출 미감점 특성이 확인되었습니다.

*[그림] 세션 헬스 진단 패널입니다. 실패 호출(빨간 점) 이후 복구 완료까지의 시퀀스를 보여 줍니다.*

*[그림] 품질 탭 화면입니다. 7개 중 2개 세션에서 반복 실패 패턴이 발생했다는 권고를 표시합니다.*

*[그림] 최근 편집 탭입니다. 절대 경로와 상대 경로 표기 차이로 동일한 OrderGrid.tsx가 두 줄로 나뉘었습니다.*

### 기본 외부 요청에 세션 원문은 없으나 인사이트 버튼은 로컬 CLI를 실행합니다

차단 프록시 기록 기준 기본 설정의 외부 요청은 기동 시 공개 단가표 조회 2건과 화면 열람 시 GitHub 업데이트 확인뿐이었고 PostHog 텔레메트리는 비활성 상태였습니다.

반면 활동 탭의 인사이트 생성 버튼은 별도 endpoint 설정이 없으면 PATH의 `claude` CLI에 전체 환경 변수를 넘겨 실행하고 stdin으로 각 세션의 첫 메시지와 통계를 전달합니다.

*[그림] 활동 탭 하단 인사이트 영역입니다. 가짜 claude shim이 종료 코드 1을 반환해 오류 배너가 표시되었습니다.*

- 1,456 → 0 건: 웹 UI 요청 중 외부 도메인으로 향한 건수, 1회
- 0 건: 프록시를 우회한 직접 외부 소켓 연결, 1회
- 11 → 0 번: `--no-update-check` 적용 전후 업데이트 확인 요청 수, 1회

`agentsview mcp`로 읽기 전용 MCP 도구 23개 목록 조회와 검색 호출까지 확인했으며, 전역 설정을 건드리는 `agentsview agent setup`은 실행하지 않았습니다.

### 검증 결과

**된 것**

- Claude Code와 Codex 세션을 단일 목록과 비용 대시보드에서 통합 조회함
- 캐시 읽기 및 쓰기를 구분한 모델별 비용 집계가 수계산과 일치함
- 모든 경로가 HOME 환경 변수를 따라 가짜 HOME 격리가 깔끔하게 동작함
- 세션 헬스 점수와 복구 흐름을 추가 모델 비용 없이 산출함

**안 된 것과 아쉬운 점**

- 웹 화면 SQLite FTS5 검색이 조사가 붙은 한국어 단어를 놓침
- CLI 명령이 단일 메시지 세션을 기본 제외해 플래그 지정이 필요함
- CLI `session health` 목록의 FAILS 열이 상세 화면 수치와 다름
- 최상위 명령 31개와 설정 문서 2,926줄로 설정 항목이 방대함

### 활용 시나리오

- **팀 회고에서 반복 실패한 에이전트 작업 패턴을 점검할 때** [일부 확인]: 합성 세션으로 품질 권고와 실패 복구 흐름을 확인했습니다. `report stats`로 원문 없이 통계 JSON만 모아 비교하는 방식은 아이디어 단계입니다.
- **모델별 토큰 사용량과 캐시 절감 비용을 추적할 때** [직접 확인]: `report usage daily --breakdown`으로 일별 및 모델별 비용을 검증했습니다. 공개 단가 추정치이므로 구독 요금제 실청구액과는 차이가 있습니다.
- **도구 출력에 섞여 남은 비밀값을 정기 점검할 때** [일부 확인]: 동기화 단계에서 가짜 AWS 키 검출과 내보내기 마스킹을 확인했습니다. `secrets list --json` 주기 실행 자동화는 아이디어 단계입니다.
- **특정 컴포넌트를 수정한 과거 이관 세션을 역추적할 때** [일부 확인]: `OrderGrid` 검색과 최근 편집 탭으로 관련 세션을 즉시 찾았습니다. 코드 줄 기준 역추적인 `why` 명령은 별도 확인이 필요합니다.
- **코딩 에이전트에 과거 세션 읽기 전용 검색을 연결할 때** [일부 확인]: 내장 MCP 도구 23개 조회와 `search_content` 호출을 확인했으며 에이전트 전역 설정을 바꾸는 자동 등록 명령은 생략했습니다.

### 설치 전 확인 사항

- [중간] 활동 인사이트 생성 버튼은 PATH의 `claude` CLI에 전체 환경 변수를 물려주어 실행하고 세션 요약을 stdin으로 전달합니다.
- [중간] 웹 대화 상세 화면은 탐지된 비밀값을 마스킹하지 않으며 머신 라벨 기본값도 호스트 이름을 그대로 표시합니다.
- [낮음] 기본 설정에서는 기동 시 공개 단가표 수신과 화면 열람 시 업데이트 확인 요청이 발생하며 세션 내용은 실리지 않습니다.

### 시작 명령

전용 데이터 폴더를 지정하고 업데이트 확인을 끈 상태로 대시보드를 먼저 띄워 확인합니다.

```
# README 기본 명령은 curl -fsSL https://agentsview.io/install.sh | bash (이번 검증은 릴리스 파일 직접 수신)
gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p SHA256SUMS
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz
AGENTSVIEW_DATA_DIR=~/agentsview-data DO_NOT_TRACK=1 ./agentsview serve --no-update-check   # http://127.0.0.1:8080
./agentsview report usage daily --breakdown                    # 일별 및 모델별 비용 조회
./agentsview session search '로그인' --include-one-shot         # 한국어는 CLI 부분 문자열 검색 권장
```

## 세 줄 요약

- `~/.claude`, `~/.codex` 등 에이전트 세션 폴더를 읽어 로컬 SQLite에 색인하고 127.0.0.1 웹 화면과 CLI, MCP 서버로 대화, 검색, 토큰 비용, 세션 헬스를 제공합니다.
- 개인 실제 세션은 차단하고 가짜 HOME 안에 합성 FE 프로젝트 세션 7개(Claude Code 4개, Codex 3개)만 생성해 검증했습니다. 동기화는 28ms에 끝났고 비용 집계는 수계산과 일치했으며, 웹 화면 한국어 FTS 검색이 놓친 조사 결합어는 CLI 부분 문자열 검색으로 조회되었습니다.
- 기본 설정에서 외부로 시도된 요청은 단가표 수신과 업데이트 확인뿐이었고 세션 원문은 포함되지 않았습니다. 다만 활동 인사이트 생성 버튼을 누르면 PATH의 `claude` CLI로 세션 요약이 전달되므로 주의가 필요하며, 여러 에이전트의 비용과 작업 품질을 한곳에서 점검할 팀에 적합합니다.

화면 이관처럼 Claude Code와 Codex를 병행해 쓰는 작업에서는 지난주 쿠키 버그를 고친 세션이나 월간 누적 토큰 비용을 확인하기가 번거롭습니다. 원본 기록이 `~/.claude/projects`와 `~/.codex/sessions` 아래 날짜별 JSONL로 흩어져 있어 직접 열람하기 어렵기 때문입니다.

agentsview는 이 세션 파일들을 모아 단일 화면으로 보여 주는 로컬 분석 도구입니다. Claude Code, Codex 등 50종 이상의 에이전트 세션을 지원하며 2026년 2월 공개 이후 2026-12-01 기준 스타 6,577개, 포크 688개를 기록했고 검증 당일에도 v0.49.1이 배포될 만큼 활발히 갱신됩니다.

세션 로그에는 소스 코드와 경로, 민감한 키가 포함될 수 있으므로 개인 실제 세션은 일절 읽히지 않았습니다. 가짜 HOME 내부에만 합성 FE 세션을 만들고 실제 홈 폴더 접근이 없는지 먼저 검증한 뒤 세션 열람, 검색, 비용 대시보드, 인사이트 기능과 외부 네트워크 요청을 차례로 확인했습니다.

## 단일 Go 바이너리와 SQLite로 동작하는 로컬 아카이브 구조

`agentsview` 바이너리 하나가 에이전트별 세션 폴더를 파싱해 기본 경로 `~/.agentsview` 아래 `sessions.db`에 적재합니다. 같은 프로세스가 `127.0.0.1:8080`에 웹 UI와 API를 띄우고 파일 변경을 감시해 실시간 반영하며, `session list`나 `report usage` 같은 CLI 명령도 실행 중인 데몬을 조회합니다.

Claude Code, Codex, Copilot CLI, Gemini CLI, Cursor, OpenCode 등을 지원하며 README 지원 표만 74줄 분량입니다. 주요 제공 기능은 다음과 같습니다.

- **세션**: 목록 조회, 대화 원문, 메시지별 컨텍스트 및 출력 토큰, 도구 호출 내역, 세션별 비용
- **검색**: `Cmd+K` 전체 텍스트 검색 및 선택형 시맨틱 검색
- **사용량**: 일별 비용과 토큰, 프로젝트와 모델 및 에이전트별 비중, 캐시 효율, 모델 간 비교
- **품질**: 세션 헬스 점수, 도구 실패 및 복구 시퀀스, 규칙 기반 개선 권고
- **최근 편집**: 에이전트가 수정한 파일별 변경 이력
- **부가 기능**: 비밀값 탐지, LLM 기반 활동 인사이트 요약, 읽기 전용 MCP 서버

라이선스는 MIT이며 백엔드는 Go, 프런트엔드는 Svelte 5로 작성되었습니다. 한국어를 포함한 8개 언어를 내장해 브라우저 로케일에 맞춰 즉시 한국어 UI로 열립니다.

*[그림] 합성 세션 7개를 적재한 초기 대시보드입니다. 왼쪽에 세션 목록이, 오른쪽에 요약 지표와 활동 히트맵, 상위 비용 세션이 배치됩니다. 머신 라벨 demo-mac은 config.toml로 직접 지정한 값이며 127.0.0.1:5650 서버를 headless 브라우저로 캡처했습니다.*

## 격리 환경 구성과 기능별 실행 검증

Apple M5 Pro(48GB), macOS 26.6.2 환경에서 릴리스 바이너리를 작업 폴더에 내려받고 `env -i`와 가짜 HOME 래퍼로 격리했습니다. 외부 HTTP 및 HTTPS 요청은 모두 기록 후 403으로 차단하는 로컬 프록시로 돌렸고 0.5초 주기로 `lsof` 소켓 연결도 감시했습니다. 출력 로그의 생략 구간은 …로, 사용자 경로는 `~`로 표기했습니다.

### 설치 스크립트 사전 검토와 148MB 단일 바이너리 구성

README는 `curl -fsSL https://agentsview.io/install.sh | bash`, `brew install --cask agentsview`, Docker 세 가지 설치 경로를 안내합니다. 214줄 분량의 설치 스크립트를 확인한 결과 `/usr/local/bin` 또는 `~/.local/bin`에 바이너리를 복사하고 `SHA256SUMS` 검증과 `codesign -s -` 서명만 수행하며 셸 설정은 건드리지 않았으나, 전역 설치 대신 동일 릴리스 압축본을 작업 폴더에 직접 내려받았습니다.

```
gh release download v0.49.1 --repo kenn-io/agentsview \
  -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p 'SHA256SUMS'
shasum -a 256 -c sum.txt
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz -C bin
bin/av-sandbox.sh version
```

*실행 결과*

```
download seconds: 5
agentsview_0.49.1_darwin_arm64.tar.gz: OK
…
agentsview v0.49.1 (commit 71c41346a11463b840633220b7c9de82db81f335, built 2026-12-01T00:38:55Z)
```

압축본은 55.8MB이고 압축 해제 시 웹 UI 에셋까지 내장된 148MB 단일 바이너리 하나가 나오므로 Node나 npm이 필요 없습니다. 릴리스에 Apple 공증 통과 JSON(`"status": "accepted"`)이 함께 첨부되어 있으며, main 브랜치를 따르는 README 본문에는 직전 버전인 v0.48.0이 표기되어 있었습니다.

### 가짜 HOME 격리와 외부 CLI 호출 감지용 shim 배치

데이터 폴더와 에이전트 로그 경로가 모두 HOME 기준이므로 환경 변수를 비우고 HOME을 작업 폴더로 고정한 `av-sandbox.sh` 래퍼로만 실행했습니다. Claude Code와 Codex 경로 환경 변수도 명시적으로 지정했습니다.

```
# bin/av-sandbox.sh (요약)
W=~/Desktop/Dev/OSS/work/agentsview
exec env -i PATH="$W/shim:$W/bin:/usr/bin:/bin:/usr/sbin:/sbin" \
  HOME="$W/home" TMPDIR="$W/tmp" \
  AGENTSVIEW_DATA_DIR="$W/home/.agentsview" \
  CLAUDE_PROJECTS_DIR="$W/home/.claude/projects" \
  CODEX_SESSIONS_DIR="$W/home/.codex/sessions" \
  NODE_EXTRA_CA_CERTS="…" DO_NOT_TRACK=1 AGENTSVIEW_TELEMETRY_ENABLED=0 \
  HTTPS_PROXY=http://127.0.0.1:5651 HTTP_PROXY=http://127.0.0.1:5651 \
  "$W/bin/agentsview" "$@"
```

기본 동작 확인 시에는 텔레메트리 차단 변수를 빼고 실행했으며, PATH 최상단 `shim` 폴더에 인자만 기록하고 종료 코드 1을 반환하는 가짜 `open`, `osascript`, `claude`, `codex`, `gemini`, `copilot`, `kiro-cli` 스크립트를 두었습니다. 소스 분석 결과 브라우저 열기에 `open`을, 인사이트 생성에 에이전트 CLI를, 터미널 세션 재개에 `osascript`를 호출하기 때문입니다.

### 비밀값과 실패 복구 시나리오를 포함한 합성 세션 7개 생성

내장 테스트 빌더 `internal/testjsonl`과 파서 규격에 맞춰 합성 세션을 생성했습니다. 프로젝트 경로는 `/Users/dev/projects/shop-admin-fe`와 `design-tokens`로 두었습니다. Claude Code 세션은 주문 그리드 이관, 로그인 쿠키 장애, dayjs 교체, as-is/to-be 비교 스크립트 4개이고 Codex 세션은 가상 스크롤, eslint 정리, 번역 키 검사 3개이며 도구 실패 및 재시도, 토큰 수치, 탐지 시험용 가짜 AWS 키를 포함했습니다.

```
# Claude Code: ~/.claude/projects/<cwd의 /를 -로 바꾼 이름>/<세션 ID>.jsonl
{"type":"user","sessionId":"…","cwd":"/Users/dev/projects/shop-admin-fe","gitBranch":"fix/login-session",
 "message":{"role":"user","content":"배포 직후부터 사용자가 몇 분마다 다시 로그인해야 한대. …"},…}
{"type":"assistant","message":{"model":"claude-opus-4-8","content":[{"type":"tool_use","name":"Grep",…}],
 "usage":{"input_tokens":8,"cache_creation_input_tokens":6120,"cache_read_input_tokens":14200,"output_tokens":240}},…}
{"type":"ai-title","aiTitle":"배포 후 로그인이 자꾸 풀리는 문제 조사",…}

# Codex: ~/.codex/sessions/YYYY/MM/DD/rollout-<시각>-<ID>.jsonl
{"type":"session_meta","payload":{"id":"…","cwd":"/Users/dev/projects/shop-admin-fe","originator":"codex_cli_rs",…}}
{"type":"turn_context","payload":{"model":"gpt-5.3-codex",…}}
{"type":"response_item","payload":{"type":"function_call","name":"exec_command","arguments":"{\"cmd\": \"rg -n …\"}",…}}
{"type":"response_item","payload":{"type":"custom_tool_call","name":"apply_patch","input":"*** Begin Patch\n*** Update File: src/pages/orders/OrderGrid.tsx …"}}
{"type":"event_msg","payload":{"type":"token_count","info":{"last_token_usage":{"input_tokens":21030,"cached_input_tokens":18304,"output_tokens":1288,…}}}}
```

단가 계산 검증을 위해 내장 가격표에 등재된 `claude-sonnet-4-6`, `claude-opus-4-8`, `gpt-5.3-codex` 모델명을 사용했습니다.

### doctor sync로 검증한 147개 탐색 경로의 완전 격리

소스 코드에서 PostgreSQL 서비스 등록의 `user.Current()` 한 곳을 제외한 모든 기본 경로가 `os.UserHomeDir()`(맥의 HOME 환경 변수)를 따르는 것을 확인한 뒤, 데몬 기동 없이 탐색 경로만 출력하는 `agentsview doctor sync`를 먼저 실행했습니다.

```
AGENTSVIEW_NO_DAEMON=1 bin/av-sandbox.sh doctor sync
```

*실행 결과*

```
Sync Diagnostics
Version: v0.49.1 (commit 71c41346a11463b840633220b7c9de82db81f335, built 2026-12-01T00:38:55Z)
Data directory: ~/Desktop/Dev/OSS/work/agentsview/home/.agentsview
…
Database exists: no
…
Agent roots:
  claude: ~/Desktop/Dev/OSS/work/agentsview/home/.claude/projects (ok, configured)
  openclaude: ~/Desktop/Dev/OSS/work/agentsview/home/.openclaude/projects (missing, default)
  cowork: ~/Desktop/Dev/OSS/work/agentsview/home/Library/Application Support/Claude/local-agent-mode-sessions (missing, default)
  …
  codex: ~/Desktop/Dev/OSS/work/agentsview/home/.codex/sessions (ok, configured)
  …
```

출력된 탐색 경로 147줄 전체가 가짜 HOME 하위였고 실제로 존재해 `ok`로 표시된 폴더는 직접 생성한 두 곳뿐이었으며 실제 `~/.claude`나 `~/.codex` 참조는 0건이었습니다. 전체 검증 종료 후에도 실제 홈에 `~/.agentsview`나 `~/Library/Caches/agentsview`가 생성되지 않은 것을 확인했습니다.

### 28ms 동기화 완료와 호스트 이름 기본 라벨 변경

```
bin/av-sandbox.sh serve --port 5650 --no-browser
```

*실행 결과*

```
  Opening database...
  Opening database completed in 2ms
  …
Watching 3 directories for changes (1 shallow) (2ms)
agentsview v0.49.1 listening at http://127.0.0.1:5650 (started in 114ms)
Database: ~/Desktop/Dev/OSS/work/agentsview/home/.agentsview/sessions.db
```

서버는 `lsof` 기준 `TCP 127.0.0.1:5650 (LISTEN)`에만 열렸고 `debug.log`에 `discovered 7 files (4 claude, 3 codex, …)`와 `file sync: 7 files (7 synced, 0 skipped, 0 failed) in 28ms`가 기록되었습니다. 데이터 폴더에는 `sessions.db`와 자동 생성된 `auth_token` 및 `cursor_secret`을 담은 `config.toml`, `telemetry-install-id`, 사용량 캐시까지 합쳐 2.9MB가 기록되었습니다.

초기 실행에서는 세션별 머신 라벨에 맥의 실제 호스트 이름이 표시되었습니다. 호스트 이름에 계정명이 포함된 환경에서는 화면 캡처 시 노출되므로 `config.toml`에 `local_machine_name = "demo-mac"`을 지정하고 데이터 폴더를 재생성해 촬영했습니다.

### Read 본문 미저장 기본값과 대화 화면의 비밀값 원문 노출

세션 상세 화면은 대화를 메시지 단위로 펼치며 Read 경로, Bash 명령, Edit의 `+2 -2` 호출을 한 줄 요약으로 접어 보여 줍니다. 어시스턴트 응답마다 컨텍스트 크기와 출력 토큰이 표시되고 상단에 모델명, 단계 수, 비용 US$0.26, 헬스 등급 A가 요약됩니다.

*[그림] Opus 모델의 로그인 쿠키 장애 세션 화면입니다. 중앙의 Bash 호출을 펼치자 git grep 출력에 포함된 시험용 가짜 AWS 키가 마스킹 없이 그대로 표시됩니다.*

저장 정책에는 중요한 차이가 있습니다. `result_content_blocked_categories` 기본값이 `["Read", "Glob"]`으로 설정되어 에이전트가 Read로 읽은 `.env.local`과 `session.ts`는 글자 수(166, 90)만 남고 본문은 저장되지 않았습니다. 반면 Bash, Grep, Edit 출력은 원문이 저장되므로 동일한 키라도 `git grep`으로 조회하면 DB에 남습니다.

*실행 결과*

```
$ sqlite3 'file:sessions.db?immutable=1' "select tool_name, file_path, result_content_length, … from tool_calls …"
Grep|/Users/dev/projects/shop-admin-fe/src|130|0
Read|/Users/dev/projects/shop-admin-fe/.env.local|166|0
…
tool_result_events (message ordinal | content_length | stored chars):
1|130|130
3|166|0
5|110|108
7|90|0
…
```

시크릿 목록과 내보내기와 달리 웹 대화 화면에서는 탐지된 비밀값도 마스킹하지 않고 원문 그대로 보여 줍니다.

### 영문 식별자에 강한 웹 FTS5 검색과 한국어 조사 보완용 CLI 검색

`Cmd+K` 검색창은 전체 텍스트, 시맨틱, 하이브리드 모드를 제공합니다. 시맨틱 검색은 기본 비활성이며 활성화 시 295MB 공용 모델을 1회 내려받는 안내가 표시되어 이번에는 켜지 않았습니다.

`SameSite`나 `OrderGrid` 같은 영문 식별자는 본문과 도구 입출력 전체에서 정확히 검색되었습니다. 반면 웹 전체 텍스트 검색은 공백 단위 SQLite FTS5를 사용하므로 스크롤로 검색했을 때 띄어 쓴 Codex 세션만 나오고 스크롤이 끊긴다나 가상 스크롤도처럼 조사가 붙은 Claude 세션은 누락되었습니다.

*[그림] 웹 검색창에서 스크롤을 조회한 화면입니다. 조사가 붙은 스크롤이, 스크롤도가 포함된 Claude 세션은 결과에서 빠졌습니다.*

반면 CLI의 `session search`는 기본이 부분 문자열 매칭이라 조사 결합어도 모두 찾아내며, 웹과 동일한 FTS5 동작은 `--fts` 플래그로 전환합니다.

```
bin/av-sandbox.sh session search '로그인' --fts --include-one-shot
bin/av-sandbox.sh session search '로그인' --include-one-shot
```

*실행 결과*

```
$ agentsview session search '로그인' --fts --include-one-shot
(no matches)

$ agentsview session search '로그인' --include-one-shot
ID                                    MATCH  AGE  PROJECT        LOCATION  SNIPPET
3edc21af-8665-5c08-9a0a-e7856bfd6262  #0     5d   shop_admin_fe  message   배포 직후부터 사용자가 몇 분마다 다시 로그인해야 한대. …
3edc21af-8665-5c08-9a0a-e7856bfd6262  #15    5d   shop_admin_fe  message   O 리디렉션 뒤 세션 쿠키가 빠져 몇 분마다 재로그인이 필요했다. …
```

웹 FTS에서 한중일 문자 단위 검색을 쓰려면 cppjieba 기반 사이드카를 `make install-cjk-fts`로 직접 빌드해 배치해야 합니다. 릴리스 바이너리에는 포함되어 있지 않으며 CMake 3.19 이상이 필요해 이번 환경에서는 빌드를 생략했습니다.

CLI 사용 시 `--include-one-shot` 플래그도 기억해야 합니다. 사용자 메시지가 1개뿐인 세션을 기본적으로 제외하기 때문에 초기 `session list` 실행 시 `Excluded 4 sessions by default: 4 one-shot.` 안내와 함께 3개만 표시되었고, 웹 UI에서는 7개 모두 표시되었습니다.

### 수계산과 일치한 모델별 토큰 비용과 캐시 절감액 집계

사용량 탭에서는 기간, 프로젝트, 에이전트, 모델별 필터링과 비용 및 토큰 보기를 전환할 수 있습니다.

*[그림] 최근 30일 비용 대시보드입니다. 합성 세션 7개 합계는 US$0.68, 캐시 적중률은 95.4%이며 프로젝트별 그래프와 트리맵을 함께 제공합니다.*

CLI 명령으로도 동일한 일별 및 모델별 비용 표를 출력합니다.

```
bin/av-sandbox.sh report usage daily --since 2026-11-20 --breakdown
```

*실행 결과*

```
DATE                 INPUT  OUTPUT  CACHE_CR  CACHE_RD  COST   MODELS
----                 -----  ------  --------  --------  ----   ------
2026-11-24           33     1855    12860     152610    $0.12  claude-sonnet-4-6
  claude-sonnet-4-6  33     1855    12860     152610    $0.12
2026-11-25           14312  2240    0         70528     $0.07  gpt-5.3-codex
  gpt-5.3-codex      14312  2240    0         70528     $0.07
2026-11-26           39     2385    16680     185150    $0.26  claude-opus-4-8
  claude-opus-4-8    39     2385    16680     185150    $0.26
…
2026-12-01           9868   1320    0         36352     $0.04  gpt-5.3-codex
  gpt-5.3-codex      9868   1320    0         36352     $0.04
----                 -----  ------  --------  --------  ----   ------
TOTAL                32258  11390   45670     669706    $0.68
```

단가 정확도를 수계산으로 대조했습니다. 11월 26일 Opus 세션을 100만 토큰당 입력 $5, 출력 $25, 캐시 쓰기 $6.25, 캐시 읽기 $0.50으로 계산하면 0.2566달러가 나와 반올림 표기 $0.26과 일치합니다. 11월 25일 Codex 세션도 비캐시 입력 $1.75, 캐시 읽기 $0.175, 출력 $14 기준으로 0.0687달러가 나와 $0.07과 맞았으며, Codex의 `input_tokens`에서 캐시 토큰을 차감해 계산하는 로직도 정확했습니다. 외부 단가표 수신을 프록시로 차단한 상태에서도 내장 LiteLLM 스냅숏만으로 계산이 완료되었습니다.

*[그림] 대시보드 하단의 상위 비용 세션, 캐시 절감액(미적용 대비 US$1.94 절감), 모델 간 직접 비교 표입니다.*

모델 비교 표에서는 Sonnet 3개 세션 합계 US$0.27과 Opus 1개 세션 US$0.26이 나란히 비교되어 세션당 비용이 Opus에서 180.2% 높게 산출되었습니다.

### 모델 호출 없이 계산하는 세션 헬스 점수와 복구 흐름 추적

세션 상단 등급 배지를 누르면 100점 만점 차감 방식의 진단 패널이 열립니다. 레거시 서버 미기동으로 Bash가 2회 실패한 화면 비교 세션은 도구 실패 -6점이 반영되어 94점을 받았고, 실패한 Bash 뒤 Edit 수정과 재실행으로 복구된 흐름이 메시지 번호와 함께 표시되었습니다.

*[그림] 세션 헬스 상세 패널입니다. 빨간 점은 실패한 도구 호출, 초록 점은 정상 결과이며 두 실패 구간 모두 복구됨 상태로 기록되었습니다.*

품질 탭은 전체 세션 신호를 집계해 결정론적 권고문을 제시합니다. 이번 데이터에서는 7개 중 2개 세션에서 반복 실패 패턴이 감지되었다는 안내가 표시되었고 평균 점수는 99점(전원 A등급)이었으며 LLM 호출 없이 로컬에서 즉시 계산됩니다.

*[그림] 품질 탭 화면입니다. 권고문 아래로 프롬프트 완성도와 컴팩션 등 컨텍스트 헬스 지표가 이어집니다.*

확인된 불일치는 두 가지입니다. 상세 화면에서 실패 2건과 1건으로 나오는 세션들이 CLI `session health` 요약 표의 FAILS 열에서는 모두 0으로 출력되었고, 비밀값이 탐지된 세션도 `Secret findings: 1` 상태임에도 유출 감점 규칙이 없어 헬스 점수 100점을 받았습니다.

*실행 결과*

```
$ agentsview session health
DATE        AGENT   GRADE  OUTCOME    MSGS  FAILS  PROJECT        ID
2026-11-30  claude  A      completed  9     0      shop_admin_fe  520c4545
2026-11-26  claude  A      completed  10    0      shop_admin_fe  3edc21af
2026-11-24  claude  A      completed  10    0      shop_admin_fe  ee1518bb
…
$ agentsview session health 520c4545-357a-5527-a67b-135ba8da8417
  Grade:   A (score 94)
  Tool failures:        2
$ agentsview session health 3edc21af-8665-5c08-9a0a-e7856bfd6262
  Grade:   A (score 100)
  …
  Secret findings:      1
```

### 도구별 경로 표기 차이로 줄이 나뉜 최근 편집 파일 목록

최근 편집 탭은 Claude Code의 Edit 및 Write와 Codex의 `apply_patch` 대상을 모아 클릭 시 해당 메시지로 이동시킵니다. 다만 Claude는 절대 경로를, Codex 패치는 상대 경로를 기록해 동일한 `OrderGrid.tsx` 파일이 두 줄로 분리 표시되었습니다.

*[그림] 최근 편집 목록 화면입니다. 하단 두 줄과 일곱 번째 줄의 orders/OrderGrid.tsx가 경로 형식 차이로 나뉘어 있습니다.*

### 동기화 시점 비밀값 자동 탐지와 내보내기 마스킹

동기화 중 확정 패턴으로 비밀값을 자동 검출하며 `secrets scan`을 실행하면 고엔트로피 후보 규칙까지 추가 검사합니다. 합성 세션의 `git grep` 출력에 심어 둔 가짜 AWS 키가 정확히 검출되었고 목록에서는 앞뒤 네 글자만 노출됩니다.

```
bin/av-sandbox.sh secrets list
```

*실행 결과*

```
SESSION                                   PROJECT           RULE                    LOCATION            VALUE
3edc21af-8665-5c08-9a0a-e7856bfd6262      shop_admin_fe     aws-access-key          tool_result_event   AKIA…4MVT
```

동일 출력에 함께 넣은 AWS 공식 예시 키 `AKIAIOSFODNN7EXAMPLE`은 내장 `notAWSPlaceholder` 필터가 정상 제외했습니다. 추가 실행한 `secrets scan`에서는 파일 경로 조각 끝부분(`…Grid`, `…date`, `…sion`)이 걸린 `high-entropy-assignment` 오탐 후보 10건이 나왔으며 기본 `secrets list`에는 섞이지 않습니다.

`session export` 실행 시에는 기본적으로 비밀값이 마스킹되며 `--reveal` 플래그를 주어야 원문이 출력됩니다.

*실행 결과*

```
$ agentsview session export 3edc21af-… | grep -o 'AWS_ACCESS_KEY_ID=[^\"]*'
   4 AWS_ACCESS_KEY_ID=AKIA…4MVT
   2 AWS_ACCESS_KEY_ID=…MPLE
```

결과적으로 시크릿 목록과 내보내기 파일은 마스킹되지만 웹 대화 화면만 원문을 그대로 노출하므로 화면 공유 시 주의해야 합니다.

### 전체 환경 변수를 넘겨 로컬 claude CLI를 호출하는 활동 인사이트

활동 탭 하단의 활동 인사이트 생성 버튼은 `[insights]` 설정에 별도 OpenAI 호환 `endpoint`와 `model`을 지정하지 않으면 PATH에서 선택한 에이전트 CLI(기본값 `claude`)를 직접 실행합니다. 소스 주석에 명시된 대로 현재 프로세스의 전체 환경 변수를 그대로 물려준 채 stdin으로 세션 요약을 전달하므로 실제 `claude`가 로그인되어 있다면 세션 요약이 외부 모델로 전송됩니다.

이번 검증에서는 가짜 `claude` shim만 배치되어 있어 버튼을 눌러 실제 전달 인자와 stdin 페이로드를 채집했습니다.

*실행 결과*

```
19:34:44 claude -p --output-format json --no-session-persistence --tools
---- stdin (912바이트) ----
You are summarizing a day of AI agent activity. Provide a concise markdown summary of what was accomplished, key decisions made, and notable patterns. Group by project if multiple projects are present.

## Date: 2026-12-01
…
- Output tokens: 1320
- Cost: $0.04
…
### Session 1
- ID: codex:e32ec895-7013-5478-84ff-30bb08b5302e
- Project: shop_admin_fe
- Agent: codex
…
- First message: ko.json이랑 en.json 사이에 빠진 번역 키를 찾는 스크립트를 scripts/에 만들어 줘.
```

전달된 stdin에는 일별 통계와 각 세션의 프로젝트명 및 첫 사용자 메시지가 포함되었고, 인자로는 도구 비활성화(`--tools ""`)와 세션 미기록(`--no-session-persistence`) 플래그가 붙었습니다. 가짜 CLI가 실패하자 화면에 `claude CLI failed: exit status 1` 메시지와 재시도 버튼이 표시되었습니다.

*[그림] 활동 탭 하단 인사이트 영역입니다. 가짜 claude shim이 실패를 반환해 오류 배너가 표시된 상태입니다.*

### 읽기 전용 도구 23개를 노출하는 내장 MCP 서버

`agentsview mcp`는 로컬 아카이브를 읽기 전용 MCP 도구로 제공해 에이전트가 과거 세션 결정을 근거 메시지와 함께 참조하게 합니다. 파이썬 클라이언트로 stdio에 연결해 도구 목록 조회와 `search_content`, `get_usage_summary` 호출을 검증했습니다.

```
python3 -I tools/mcp_probe.py bin/av-sandbox.sh   # 안에서 agentsview mcp를 띄워 JSON-RPC를 주고받고 종료
```

*실행 결과*

```
server: agentsview v0.49.1 | protocol 2025-06-18
tools (23): agentsview.skills, compare_usage, get_activity_report, get_child_sessions, … search_content, search_docs, search_sessions

--- tools/call search_content {"pattern": "SameSite", "limit": 3}
{"activity_cutoff":"…","coverage":{"lexical":{"status":"ready"},"semantic":{"reason":"not_configured","status":"unavailable"},…},
 "effective_mode":"substring","effective_scope":"all","exclusions":{"automated":true,"children":false,"one_shot":true,"recent_active":true},…}

--- tools/call get_usage_summary {}
{"agentTotals":[{"agent":"claude",…,"cost":{"microdollars":531394},…},{"agent":"codex",…,"cost":{"microdollars":148164},…}],
 "cacheStats":{…,"hitRate":0.9540460764369683,…,"savingsVsUncached":{"microdollars":1937321},…},…}
```

MCP 검색도 기본은 부분 문자열 방식이며 one-shot 세션과 진행 중 세션을 기본 제외하고 비용을 마이크로달러 정수로 반환합니다. 에이전트 전역 설정을 수정하는 `agentsview agent setup`과 `skills install` 명령은 실행하지 않았습니다.

### 차단 프록시와 소켓 감시로 확인한 외부 연결 시도 내역

로컬 프록시에서 모든 외부 요청을 기록 후 403으로 거절하고 `lsof`로 우회 직접 연결이 0건임을 확인했습니다. 웹 UI가 로드 중 보낸 요청 1,456건도 외부 글꼴이나 CDN 없이 전부 로컬 서버로만 향했습니다.

| 실행 모드 | 설정 조건 | 감지된 외부 연결 시도 |
| --- | --- | --- |
| 기본 설정 | 텔레메트리 변수 미지정, 업데이트 확인 활성, 화면 11회 열람 | 기동 시 `raw.githubusercontent.com:443` 2회, 화면 열람마다 `github.com:443` 총 11회 |
| 정숙 설정 | `--no-update-check` 및 `DO_NOT_TRACK=1` 지정, 화면 15회 열람과 CLI 및 MCP 실행 | 기동 시 `raw.githubusercontent.com:443` 2회 |

`raw.githubusercontent.com` 요청은 `debug.log` 기준 `BerriAI/litellm`의 `model_prices_and_context_window.json`과 `pydantic/genai-prices`의 `data.json`을 받으려다 `Forbidden`으로 차단된 단순 GET이며 세션 데이터는 포함되지 않습니다. `--offline` 플래그가 사용량 명령에만 있어 서버 모드에서 이를 끄는 설정은 없으나 차단 상태에서도 내장 스냅숏으로 정상 계산되었습니다. `github.com` 요청은 버전 확인용이며 실패 응답은 캐시되지 않아 화면 열람마다 재시도되었고 `--no-update-check` 지정 시 사라졌습니다.

`app_opened`, `search_run`, `session_viewed` 이벤트를 다루는 PostHog 기반 텔레메트리는 기본 비활성 상태여서 관련 환경 변수 없이 실행해도 외부 전송 시도가 전혀 발생하지 않았습니다.

## 검증 결과로 본 장단점

### 확인한 강점

- 외부 런타임 없이 단일 바이너리 다운로드 5초, 서버 기동 0.1초, 7개 세션 동기화 28ms로 즉시 실행됩니다.
- Claude Code와 Codex 세션을 단일 목록과 비용 화면에서 통합 비교하며 캐시 읽기 및 쓰기 차등 단가 계산도 수계산과 일치합니다.
- `doctor sync`로 사전 경로 점검이 가능하고 모든 경로가 HOME 환경 변수를 따라 격리 테스트가 깔끔합니다.
- 루프백 바인딩, 텔레메트리 기본 비활성, Read 도구 파일 본문 미저장 등 기본 보안 설정이 보수적입니다.
- 세션 헬스 점수와 복구 시퀀스, 품질 권고를 LLM 호출 비용 없이 로컬 규칙만으로 산출합니다.
- 한국어 UI 번역을 기본 내장하고 있습니다.

### 아쉬운 점과 한계

- 웹 화면의 SQLite FTS5 검색이 조사가 붙은 한국어 단어를 놓치므로 CLI 부분 문자열 검색을 병행하거나 CJK 사이드카를 직접 빌드해야 합니다.
- CLI 명령이 단일 메시지(one-shot) 세션을 기본 제외하므로 단발성 Codex 작업을 조회할 때 `--include-one-shot` 지정이 필요합니다.
- 웹 대화 상세 화면에서는 비밀값이 마스킹되지 않으며 머신 라벨 기본값도 실제 호스트 이름을 노출합니다.
- 업데이트 확인 실패 시 화면을 열 때마다 재요청이 발생하며 서버 모드에서 외부 단가표 수신을 끄는 옵션이 없습니다.
- CLI `session health` 요약 표의 FAILS 열 수치가 상세 패널의 실제 실패 건수와 일치하지 않았습니다.
- 최상위 명령 31개와 설정 문서 `configuration.md` 2,926줄로 옵션이 방대해 초기 파악에 시간이 걸립니다.

> **주의: 설치 전 주의할 점: 인사이트 CLI 실행과 외부 전송 기능**
>
> 활동 인사이트 생성과 도구 효과 분석 버튼은 `[insights]`에 별도 로컬 endpoint를 설정하지 않으면 PATH의 `claude` 또는 선택된 에이전트 CLI에 전체 환경 변수를 넘겨 실행하고 stdin으로 세션 요약을 보냅니다. 민감한 작업 로그가 있다면 로컬 모델 endpoint를 지정하거나 해당 버튼을 쓰지 않아야 합니다. Gist 게시와 PostgreSQL 및 ClickHouse 원격 push 기능도 세션 원문을 외부로 내보내며, 루프백 외부 바인딩 시에는 반드시 `--require-auth`를 설정해야 합니다.

## 실무 활용 시나리오

### 반복 도구 실패 세션을 찾아 팀 에이전트 활용 방식 회고

일부 검증한 경로입니다. 합성 세션에서 품질 탭 권고와 헬스 점수, 실패 복구 시퀀스로 레거시 서버 미기동에 따른 반복 실패 세션을 즉시 식별했습니다. 각 개발자 맥에서 `report stats --format json`으로 원문 없이 통계만 추출해 비교할 수 있으며, PostgreSQL 원격 push는 원문이 함께 전송되므로 `projects`와 `exclude_projects` 필터 설정이 선행되어야 합니다.

### 모델별 단가와 캐시 절감액을 기준으로 월간 에이전트 비용 추적

직접 검증한 경로입니다. `report usage daily --breakdown`과 대시보드 비교 표로 Opus 세션당 비용이 Sonnet 대비 180% 높고 캐시로 US$1.94를 절감한 수치를 확인했습니다. 주간 `report usage daily --json` 리포트 자동화나 `report usage statusline` 상태 표시줄 연동, 대화 원문을 빼고 사용량만 남기는 `archive_content = "usage"` 설정도 문서상 지원되며 공개 단가 추정치이므로 정액 구독제 실청구액과는 차이가 납니다.

### Bash나 Grep 출력에 섞여 남은 세션 내 비밀값 정기 점검

일부 검증한 경로입니다. 동기화 단계에서 `git grep` 출력 속 가짜 AWS 키를 자동 검출하고 내보내기 시 마스킹하는 동작을 확인했습니다. 에이전트가 `cat`이나 `grep`으로 `.env`를 읽은 흔적을 `secrets list --json`으로 주기 점검해 노출된 키를 교체하는 절차에 활용할 수 있습니다.

### 컴포넌트 이름과 편집 이력으로 화면 이관 근거 세션 역추적

일부 검증한 경로입니다. `OrderGrid` 검색과 최근 편집 탭에서 그리드 이관 세션과 가상 스크롤 세션을 즉시 찾아 이동했습니다. 다수 에이전트에 화면 이관을 분담할 때 변경 이유를 역추적하기 좋으며, 특정 코드 줄이나 커밋에서 세션을 찾는 `why` 명령은 별도 확인이 필요합니다.

### 읽기 전용 MCP 서버를 연결해 에이전트에 과거 세션 검색 제공

일부 검증한 경로입니다. 내장 MCP 도구 23개 목록 조회와 검색 호출을 확인했습니다. `agentsview mcp --profile memory`를 에이전트에 연결해 과거 결정 메시지를 인용하게 할 수 있으며 전역 설정을 고치는 `agent setup` 대신 프로젝트 설정에 수동 등록하는 편이 안전합니다.

## 도입 판단과 제약

agentsview는 여러 코딩 에이전트에 분산된 작업 기록과 토큰 비용을 단일 바이너리로 모아 점검하기 좋은 로컬 도구입니다. 빠른 동기화와 정확한 캐시 반영 단가 계산, 보수적인 기본 격리 설정을 갖췄으나 웹 한국어 FTS의 조사 누락과 대화 화면 비밀값 원문 노출, 인사이트 버튼의 로컬 CLI 실행 동작은 숙지하고 써야 합니다.

처음 도입할 때는 전용 데이터 폴더를 분리하고 `--no-update-check` 플래그를 붙여 웹 대시보드와 CLI 비용 리포트부터 확인하는 구성을 권합니다.

```
# README 방식은 curl -fsSL https://agentsview.io/install.sh | bash (이 글에서는 릴리스 파일을 직접 받았어요)
gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p SHA256SUMS
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz
AGENTSVIEW_DATA_DIR=~/agentsview-data DO_NOT_TRACK=1 ./agentsview serve --no-update-check   # http://127.0.0.1:8080
./agentsview report usage daily --breakdown                    # 날짜·모델별 비용
./agentsview session search '로그인' --include-one-shot         # 한국어는 CLI 부분 문자열 검색이 잘 찾아요
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, agentsview v0.49.1 darwin\_arm64 릴리스 바이너리, 캡처용 uv 0.11.32 및 Playwright 1.63.0(Chromium headless, 1440×900, ko-KR) |
| 설치와 첫 실행 | 릴리스 다운로드 5초(gh release download), 첫 `version` 실행 1.3초, `serve` 기동 114ms, 세션 7개 동기화 28ms |
| 라이선스와 GitHub 스타 | MIT, 스타 6,577개, 포크 688개 (2026-12-01 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agentsview` (97MB, 커밋 1bdff82, 문서 및 소스 확인용이며 별도 빌드 미실행) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/agentsview` (총 205MB: 바이너리 148MB, 압축본 56MB, 가짜 HOME 3.1MB) |
| 폴더 밖에 남은 것 | 캡처용 기존 `~/.cache/uv`와 Playwright 브라우저 캐시 외 없음. 가짜 HOME 내부에만 `.agentsview`(2.9MB)와 `Library/Caches/agentsview`(40KB, `sqlite-trends`)가 생성되었고 실제 홈의 `~/.agentsview`, `~/Library/Caches/agentsview`, `~/.local/bin/agentsview`, `/usr/local/bin/agentsview` 생성 없음 |
| 떠 있는 프로세스 | 없음. `serve`와 차단 프록시(5651), `lsof` 감시 루프 종료 후 5650 및 5651 포트 해제 확인 완료 |

```
# 1. 클론(읽기용)과 릴리스 받기
git clone --depth 1 https://github.com/kenn-io/agentsview.git ~/Desktop/Dev/OSS/repos/agentsview
gh api repos/kenn-io/agentsview                       # ★ 6,577, MIT, 2026-02-19 생성
cd ~/Desktop/Dev/OSS/work/agentsview/dl
gh release download v0.49.1 --repo kenn-io/agentsview -p 'agentsview_0.49.1_darwin_arm64.tar.gz' -p SHA256SUMS \
  -p 'agentsview_0.49.1_darwin_arm64.tar.gz.macos-notarization.json'
shasum -a 256 -c sum.txt                              # OK
tar -xzf agentsview_0.49.1_darwin_arm64.tar.gz -C ../bin

# 2. 격리 래퍼 bin/av-sandbox.sh (env -i, 가짜 HOME, shim PATH, 프록시) + shim/ 7개 + tools/deny_proxy.py
bin/av-sandbox.sh version; bin/av-sandbox.sh --help; bin/av-sandbox.sh serve --help

# 3. 가짜 세션 7개
python3 -I tools/gen_sessions.py home                 # Claude 4개, Codex 3개
AGENTSVIEW_NO_DAEMON=1 bin/av-sandbox.sh doctor sync  # 147줄 모두 가짜 HOME 아래

# 4. 관찰 장치
python3 -I tools/deny_proxy.py 5651 logs/proxy.txt &  # 기록 후 403
tools/net_watch.sh logs/lsof-net.txt &                # 0.5초마다 lsof -a -nP -i -c agentsview

# 5. 실행 1·2 (기본값): AV_DEFAULTS=1 AV_PROXY=1 bin/av-sandbox.sh serve --port 5650 --no-browser
bin/av-sandbox.sh session list [--include-one-shot]; report usage daily --since 2026-11-20 --breakdown
bin/av-sandbox.sh session diagnose 520c4545-…; session health; secrets list; secrets scan; secrets list --confidence all
uv run --quiet --with playwright==1.63.0 python -I tools/explore.py http://127.0.0.1:5650 tmp/explore / /usage … /data
#   세션 파일 한 개를 중간부터 고쳐 다시 쓰자 증분 파서가 이전 오프셋부터 읽어서(실제 에이전트는 덧붙이기만 함),
#   데이터 폴더를 지우고 처음부터 다시 동기화했어요.

# 6. 실행 3 (조용히): config.toml에 local_machine_name = "demo-mac", 데이터 폴더 새로 만들기
AV_PROXY=1 bin/av-sandbox.sh serve --port 5650 --no-browser --no-update-check
uv run --quiet --with playwright==1.63.0 python -I tools/capture_ui.py http://127.0.0.1:5650 shots logs \
  sessions detail health search search2 usage cache quality edits activity insight
bin/av-sandbox.sh session search '로그인' [--fts] --include-one-shot     # 한국어 FTS 대 부분 문자열
bin/av-sandbox.sh report usage daily --since 2026-11-20 --breakdown; session health; report stats --include-one-shot
bin/av-sandbox.sh secrets list; session export 3edc21af-… | grep -o 'AWS_ACCESS_KEY_ID=…'
python3 -I tools/mcp_probe.py bin/av-sandbox.sh       # initialize → tools/list → search_content, get_usage_summary

# 7. 정리
kill <serve, proxy, lsof 감시 PID>; lsof -nP -iTCP:5650; lsof -nP -iTCP:5651   # 비어 있음
# 로그 원본: work/agentsview/logs/*.txt (60-network-summary.txt에 바깥 연결 시도 정리)
```
