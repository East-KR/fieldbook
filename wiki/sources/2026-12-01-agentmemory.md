---
name: 2026-12-01-agentmemory
description: "원문 글: agentmemory, 세션이 끝나도 남는 기억. Claude Code, Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 로컬 서버에 모아 두는 메모리 서버입니다. API 키 없이도 BM25로 검색되며 MCP, 웹 뷰어, 리플레이로 다시 조회합니다."
metadata:
  type: "article"
  title: "agentmemory, 세션이 끝나도 남는 기억"
  date: "2026-12-01"
  repo: "rohitg00/agentmemory"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "로컬 검색"]
  reading_minutes: 26
  byline: "github.com/rohitg00/agentmemory 읽는 데 26분 v0.9.34 (da093fa)"
  human_page: "../../site/2026-12-01-agentmemory.html"
---

# agentmemory, 세션이 끝나도 남는 기억

Claude Code, Cursor 같은 코딩 에이전트의 세션을 훅으로 기록해 로컬 서버에 모아 두는 메모리 서버입니다. API 키 없이도 BM25로 검색되며 MCP, 웹 뷰어, 리플레이로 다시 조회합니다.

## 요약

코딩 에이전트의 세션 프롬프트와 도구 실행을 훅으로 기록해 로컬 서버에 저장하고 BM25 검색, MCP, 리플레이로 다시 꺼내는 메모리 서버입니다.

**판정: 반복 맥락 공유 환경에 조건부 권장** 여러 세션과 에이전트 사이에서 같은 규칙을 반복 설명하는 팀이라면 정확한 키워드 기반 이력 조회에 유용합니다. 다만 API 키 없이는 요약과 지식 그래프 관계 추출이 비활성화되고 975MB 의존성과 상주 서버 부담이 따릅니다.

### 세션 훅 수집과 검색 흐름

1. **훅 이벤트 전송**: 세션 시작, 프롬프트, 도구 호출, 응답 완료마다 훅이 `/agentmemory/observe`로 보냅니다.
2. **마스킹 후 적재**: `<private>` 구간과 토큰 및 API 키 패턴을 가린 뒤 관찰로 저장하고 BM25에 색인합니다.
3. **핵심 규칙 별도 저장**: 오래 유지할 프로젝트 결정은 `memory_save`로 명시적 기억에 등록합니다.
4. **MCP와 뷰어 조회**: 에이전트는 MCP 도구 48개로 조회하고 사용자는 웹 뷰어와 리플레이로 확인합니다.

### 문서로 남기지 않은 에이전트 세션 결정을 로컬에 보존합니다

화면 현대화 중 합의한 날짜 표기 형식이나 쿠키 버그 원인 같은 세부 결정은 새 세션을 열거나 Claude Code에서 Codex, Cursor로 도구를 바꾸면 다시 설명해야 합니다.

agentmemory는 이 작업 맥락을 로컬 서버에 자동 수집하는 도구입니다. 개인 실제 세션은 넣지 않고 내장 데모와 직접 구성한 합성 세션만으로 무키 동작 범위와 마스킹, 외부 통신 유무를 검증했습니다.

- API 키 없는 기본 모드의 검색 및 그래프 동작 범위 확인
- 플러그인 훅의 수집 항목과 저장 전 비밀값 마스킹 검증
- 기동 및 상주 중 로컬 외부로 나가는 네트워크 연결 추적

### Rust 엔진 iii가 워커 프로세스 세 개를 루프백 포트로 묶어 구동합니다

수집된 기록은 관찰 단위로 BM25 인덱스에 들어가고 언급된 파일은 그래프 노드가 됩니다. 단일 Node 서버가 아니라 Rust 기반 iii 엔진이 세 워커 프로세스를 관리하는 아키텍처입니다.

LLM 제공자를 지정하지 않은 키 없는 모드에서는 관찰 요약과 기억 통합, 개념 추출을 생략하고 BM25 검색만 수행합니다.

1. **http 워커, 포트 5670**: REST API, MCP, 뷰어 SSE 이벤트를 처리하며 기본 포트는 3111입니다.
2. **iii 엔진, 포트 5671**: 워커 간 내부 웹소켓 브리지이며 기본 포트는 49134입니다.
3. **Node 워커, 포트 5672**: agentmemory 본체 로직과 웹 뷰어를 서빙하며 기본 포트는 3113입니다.

*[그림] 웹 뷰어 개요 탭입니다. 데모 세션 3개와 합성 세션 3개 적재 후 우측 상단 6 FEATURES OFF 배지가 비활성 기능을 알립니다.*

열린 포트 세 개 모두 `127.0.0.1` 루프백 인터페이스에만 바인딩되었습니다.

### 975MB 의존성 확인 후 TLS 프록시 환경에서 워커를 수동 배치해 기동했습니다

설치 스크립트를 사전 점검한 결과 본체에는 스크립트가 없었고 전체 용량의 40%는 기본 비활성 상태인 Claude Agent SDK 맥용 패키지가 차지했습니다.

첫 기동에서 Rust 엔진이 사설 루트 인증서 기반 TLS 검사 프록시를 신뢰하지 못해 `api.workers.iii.dev` 워커 다운로드에서 멈췄습니다.

- 975 MB: 패키지 190개 전체 의존성 크기, 설치 12초 소요, 1회
- 384 MB: 내장된 맥용 Claude Agent SDK 패키지 용량
- 4 초: 워커 수동 배치 후 `/agentmemory/livez` 응답 시간, 1회

안내된 `AGENTMEMORY_WORKER_BIN_DIR` 환경 변수를 사용해 curl로 워커 바이너리와 SHA-256 해시를 검증해 작업 폴더에 넣자 즉시 정상 기동했습니다.

### 훅은 22~81ms 안에 끝나고 저장 전에 비밀값 패턴을 마스킹합니다

합성 세션 3개의 이벤트 JSON을 플러그인 훅 스크립트 stdin에 직접 넣어 검증했습니다. 프롬프트에는 `<private>` 블록을 넣고 도구 출력에는 가짜 Bearer 토큰과 `sk-ant-` 형식 키를 포함했습니다.

모든 훅이 22~81ms 안에 종료 코드 0으로 끝났고, DB에 저장된 관찰에서 `<private>` 구간은 `[REDACTED]`로, 토큰과 키는 `[REDACTED_SECRET]`으로 치환된 것을 확인했습니다.

*[그림] 세션 탭의 합성 세션 상세 화면입니다. 민감값이 마스킹된 상태로 기록되었으며 DIRECTORY 경로의 사용자 이름은 캡처 시 가렸습니다.*

정규식 패턴 매칭 방식이므로 `sid=abc`처럼 짧은 비밀값과 작업 폴더 절대 경로는 그대로 저장되며, 무키 모드라 `concepts`와 `facts`는 비어 있습니다.

### 조사 붙은 한국어는 접두 매칭으로 찾지만 표현을 바꾼 동의어는 놓칩니다

두 검색 API 모두 응답 시간 1~39ms 안에 동일한 순위를 반환했습니다. 한글을 공백으로 나눈 뒤 질의어로 시작하는 토큰에도 부분 점수를 부여해 조사가 붙은 단어를 함께 찾아냅니다.

*[그림] 기억 탭 상세 패널입니다. 개념, 파일, 버전, 출처와 함께 MCP 호출 및 curl 명령 복사 버튼을 지원합니다.*

**검색에 적중한 질의**

- 로그인 질의로 로그인이 자꾸 풀린대 프롬프트 1건 적중
- 날짜 표기 질의로 세션 1 프롬프트 등 2건 적중
- logout loop 질의로 영문 원문이 든 Edit 출력 1건 적중
- 스크롤 끊김 질의로 세션 3 답변과 프롬프트 2건 적중

**누락된 질의와 한계**

- 로그아웃 반복처럼 다른 단어로 바꾼 질의는 0건
- 데모 세션의 database performance optimization은 0건
- 로컬 벡터 임베딩 활성화 시 개선 여부는 미검증

`memory_save`로 이관 규칙 두 건을 저장한 뒤 재검색하자 상위 1위와 3위로 노출되었습니다. 반환 점수는 순위 기반 RRF 값이라 절대 수치 비교에는 적합하지 않습니다.

### 무키 그래프는 파일 노드만 남고 세션 리플레이는 즉시 동작합니다

신규 저장소임에도 수동 그래프 인덱스 마이그레이션 명령을 실행한 뒤에야 통계가 열렸고, 개념 추출이 빠져 파일 노드 8개에 관계 엣지 0개로 생성되었습니다.

연결 형태를 확인하기 위해 관찰 세 건에 개념을 수동 입력해 추출기를 돌리자 관련 파일들이 그리드 개념 노드로 묶였습니다.

*[그림] 그래프 탭 화면입니다. 상단 육각형은 수동 입력한 개념이고 하단 NO RELATIONS YET의 파일 다섯 개가 무키 기본 노드입니다.*

*[그림] Replay 탭에서 세션 1의 세 번째 이벤트인 Write 결과를 단계별로 조회한 화면입니다.*

Replay 탭은 별도 설정 없이 시간순 재생과 방향키 단계 이동을 지원합니다. 실제 `~/.claude/projects` 기록을 읽는 `import-jsonl`은 실행하지 않았습니다.

### 비차단 로컬 스풀링과 외부 전송 0건 확인, 그리고 qmd와의 분담

서버를 끈 상태에서 훅을 실행해도 94ms 만에 종료하고 로컬 spool에 적재한 뒤 재기동 후 `drain`으로 복구되었습니다. 다만 데이터 경로를 바꿨다면 훅 환경 변수도 일치시켜야 합니다.

0.3초 주기 소켓 표본 조사 결과 초기 패키지와 엔진, 워커 다운로드 외에 9분간의 상주 운영 내내 외부 연결은 0건이었습니다.

**qmd, 이전 검증 기준**

- 작성된 마크다운 문서 폴더 색인
- 컬렉션 등록 및 수동 색인 시점 반영
- BM25, 벡터, 하이브리드, 로컬 모델 약 2.1GB
- 단발 CLI와 MCP 도구 5개

**agentmemory**

- 훅이 수집한 세션 기록과 저장한 기억 적재
- 에이전트 작업 중 실시간 자동 적재
- 무키 기본 BM25, 벡터는 선택 설정
- 상주 서버와 웹 뷰어, MCP 도구 48개

확정된 명세서와 회의록은 qmd에 두고 문서화되지 않은 세션 결정은 agentmemory에 맡기는 구성이 자연스럽습니다.

### 검증 결과

**된 것**

- API 키 없이 적재, BM25 검색(1~39ms), 리플레이가 즉시 동작함
- `SameSite`와 `logout loop` 등 정확한 식별자로 수정 이력을 바로 찾음
- 서버 중지 시에도 훅이 94ms 안에 끝나고 로컬 spool로 복구됨
- 상주 운영 중 세션 내용이 로컬 외부로 전송되지 않음

**안 된 것과 아쉬운 점**

- 키 없는 모드에서는 지식 그래프 관계 엣지가 0개로 비어 있음
- 로그아웃 반복처럼 표현을 바꾼 한국어 질의는 0건으로 누락됨
- TLS 검사 프록시 환경에서 워커 바이너리 수동 배치가 필요했음
- 순위 기반 RRF 점수라 절대 기준선을 정하기 어려움

### 활용 시나리오

- **화면 이관 규칙을 세션과 여러 에이전트 사이에 이어 갈 때** [일부 확인]: 날짜 표기 질의로 명시적 기억과 원본 프롬프트가 함께 조회되는 흐름을 확인했습니다. 다중 에이전트 동시 공유는 아이디어 단계입니다.
- **오류 키워드로 과거 버그 수정 내역을 역추적할 때** [일부 확인]: `SameSite`나 `logout loop` 같은 식별자로 수정 파일과 명령 출력을 즉시 찾았으며 합성 세션 기준으로 검증했습니다.
- **에이전트의 수정과 테스트 순서를 리플레이로 검토할 때** [일부 확인]: 파일 읽기와 코드 수정, 테스트 실행 순서를 시간순으로 재생해 확인했습니다. 실무 PR 리뷰 결합은 아이디어 단계입니다.
- **정적 명세서 검색기 qmd와 역할을 분리해 운용할 때** [아이디어]: 확정 문서는 qmd에 두고 일일 세션 기록은 agentmemory에 두어 두 MCP를 함께 참조하는 구상이며 아직 직접 연결하지는 않았습니다.

### 설치 전 확인 사항

- [중간] 뷰어 포트(5672)가 루프백 요청에 비밀값을 자동 주입하므로 같은 맥 내부 프로세스는 토큰 없이 전체 세션과 프롬프트를 읽을 수 있습니다.
- [중간] 기본 설치 의존성이 975MB이며 최초 기동 시 GitHub와 iii 레지스트리에서 엔진과 워커 바이너리를 내려받습니다.
- [낮음] `connect` 명령은 `~/.claude.json`과 `~/.claude/settings.json` 전역 파일을 수정하므로 이번 검증에서는 실행하지 않았습니다.
- [낮음] `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜면 Claude 구독 계정으로 요약 세션을 실행하므로 기본 비활성 상태를 확인해야 합니다.

### 시작 명령

내장 demo 명령으로 저장과 검색 동작을 먼저 확인한 뒤 에이전트 플러그인을 연결합니다.

```
npx -y @agentmemory/agentmemory            # 서버 기동, 첫 실행 시 iii 엔진과 워커 수신
npx -y @agentmemory/agentmemory demo       # 샘플 세션 3개로 저장과 검색 확인
# 뷰어: http://localhost:3113
# TLS 프록시 환경 우회: AGENTMEMORY_WORKER_BIN_DIR=<state와 http 바이너리 폴더>
# Claude Code 플러그인: /plugin marketplace add rohitg00/agentmemory 후 /plugin install agentmemory
```

## 세 줄 요약

- 코딩 에이전트 훅이 보내는 프롬프트, 도구 호출, 답변을 로컬 서버에 저장하는 메모리 서버이며, 모은 기록은 MCP 도구 48개와 웹 뷰어로 여러 에이전트가 함께 조회합니다.
- API 키 없는 모드에서도 저장, 세션 리플레이, 비밀값 마스킹이 정상 동작했고 BM25 검색은 1~39ms에 끝났습니다. 지식 그래프에는 파일 노드만 생성되는데 노드 간 관계 추출에는 LLM이 필요하기 때문이며, 사설 루트 인증서로 HTTPS를 재서명하는 네트워크에서는 엔진이 워커 레지스트리에 접속하지 못해 워커 바이너리를 수동 배치해야 했습니다.
- 에이전트마다 같은 결정을 반복 설명하는 환경에 적합합니다. 정돈된 마크다운 문서는 qmd에 두고 문서화되지 않은 세션 작업 기록은 agentmemory에 두는 역할 분담이 명확합니다.

앞서 다룬 qmd가 이미 작성된 마크다운 문서를 검색하는 도구라면 이번에는 문서로 남기지 않은 작업 결정을 다룹니다. 화면 현대화 작업을 진행하면 주문 목록 날짜를 yyyy.MM.dd 형식으로 맞춘다거나 로그인 풀림 원인이 SameSite 쿠키였다는 식의 결정이 수시로 나오지만, 다음 날 새 세션을 열거나 Claude Code에서 Codex, Cursor로 도구를 바꾸면 맥락이 끊깁니다.

agentmemory는 이 단절을 해결하려는 도구로 GitHub 스타가 3만 개를 넘고 README 기준 연동 대상 에이전트도 스무 종 이상입니다. 직접 실행하며 확인한 항목은 API 키 없는 모드의 동작 범위, 훅의 기록 및 마스킹 범위, 로컬 머신 외부로의 네트워크 전송 유무 세 가지입니다. 실제 개인 세션은 일절 넣지 않고 내장 데모 명령과 직접 만든 합성 세션만 사용했습니다.

## Rust 엔진과 워커 3개로 구성된 로컬 기억 서버 구조

세션 시작, 프롬프트 수신, 도구 실행, 응답 완료 시점마다 에이전트 훅이 로컬 서버의 `/agentmemory/observe`로 이벤트를 보냅니다. 서버는 이를 관찰 단위로 저장해 BM25 인덱스에 넣고 언급된 파일과 개념으로 지식 그래프 노드를 만듭니다. 이후 에이전트는 MCP 도구로 검색하거나 영구 기억을 저장하고 사용자는 웹 뷰어로 확인합니다.

서버는 단일 Node 프로세스가 아니라 iii라는 Rust 엔진이 워커 프로세스 세 개(파일 키-값 저장용 state 워커, REST 수신용 http 워커, 본체 로직용 Node 워커)를 묶어 구동합니다. 이번 검증에서 지정한 포트는 아래 표와 같으며 세 포트 모두 127.0.0.1에만 바인딩되었습니다.

| 포트 | 프로세스 | 역할 | 기본 포트 |
| --- | --- | --- | --- |
| 5670 | http 워커 | REST API, MCP(Streamable HTTP), 뷰어 실시간 이벤트(SSE) | 3111 |
| 5671 | iii 엔진 | 워커 간 내부 웹소켓 통신 | 49134 |
| 5672 | Node 워커 | 웹 뷰어 서빙 | 3113 |

키 없는 모드는 LLM 제공자를 지정하지 않은 상태입니다. 이 모드에서는 관찰 요약, 기억 통합(consolidation), 그래프용 개념 추출을 건너뛰고 BM25 키워드 검색만 수행합니다. README에 따르면 `EMBEDDING_PROVIDER=local`로 로컬 임베딩 모델을 켜 의미 검색을 쓸 수도 있으나 이번에는 키 없는 기본값만 검증했습니다.

*[그림] 웹 뷰어의 개요 탭입니다. 데모 세션 3개와 합성 세션 3개를 적재한 상태이며 우측 상단의 6 FEATURES OFF 배지가 비활성화된 LLM 기능 수를 표시합니다.*

검증 버전은 2026-11-28 배포된 npm 0.9.34이며 소스 확인용 클론 커밋은 da093fa입니다. 라이선스는 Apache-2.0, 스타는 30,706개이고 README(100KB, 32개 언어 번역본)와 CHANGELOG(251KB)가 함께 제공됩니다.

## 격리 설치와 합성 세션 실행 검증

Apple M5 Pro(48GB) 맥과 Node 22.23.3 환경에서 모든 명령을 `env -i`와 작업 폴더 내 가짜 HOME 래퍼로 감싸 실행했습니다. 의존성 스크립트를 먼저 확인한 뒤 서버를 기동해 데모 및 합성 세션으로 저장, 검색, 그래프, 리플레이, MCP 도구 목록, 서버 중지 시 훅 스풀링, 외부 네트워크 연결을 차례로 점검했습니다. 출력 로그는 핵심만 남기고 생략 구간은 …로 표기했습니다.

### 975MB 의존성 구성과 384MB 내장 Claude 실행 파일 확인

README의 기본 명령인 `npx -y @agentmemory/agentmemory@latest`는 설치 스크립트를 즉시 실행하므로, 작업 폴더에 동일 버전을 스크립트 비활성 모드로 먼저 내려받아 점검했습니다. 패키지 190개 다운로드에 12초가 걸렸고 `node_modules` 용량은 975MB였습니다.

```
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34
npm query ':attr(scripts, [postinstall])'
du -sh node_modules/*
```

*실행 결과*

```
added 190 packages in 12s
…
onnxruntime-node@1.30.0 {"postinstall":"node ./script/install", …}
protobufjs@7.6.6 {"postinstall":"node scripts/postinstall"}
…
975M	node_modules
384M	node_modules/@anthropic-ai/claude-agent-sdk-darwin-arm64
287M	node_modules/onnxruntime-node
140M	node_modules/onnxruntime-web
```

agentmemory 본체에는 설치 스크립트가 없습니다. 하위 의존성 중 스크립트가 있는 두 패키지를 확인한 결과 onnxruntime-node는 리눅스 x64(CUDA) 환경에서만 추가 바이너리를 받고 맥 arm64에서는 아무 동작도 하지 않았으며, protobufjs도 버전 안내만 출력해 안전을 확인한 뒤 npx로 진행했습니다.

전체 용량의 40%인 384MB는 맥용 Claude Agent SDK 패키지가 차지하며 내부에 `claude` 실행 파일이 들어 있습니다. README 기준 `AGENTMEMORY_ALLOW_AGENT_SDK=true` 설정 시 Claude 구독 계정으로 요약을 돌리는 대체 경로에 쓰이며 기본값은 비활성이고 이번 검증에서도 켜지 않았습니다. onnxruntime 패키지 두 개는 로컬 임베딩용 선택 의존성입니다.

### 가짜 HOME 격리와 포트 오프셋 고정 래퍼 구성

agentmemory는 기본적으로 홈 폴더의 `~/.agentmemory/.env`, `~/.agentmemory/secret`, `~/.agentmemory/bin`과 맥 전용 데이터 경로인 `~/Library/Application Support/agentmemory`에 파일을 씁니다. 이를 전부 작업 폴더 안으로 격리하기 위해 아래 래퍼를 구성했고 npm 통신에 필요한 `NODE_EXTRA_CA_CERTS`만 전달했습니다.

```
# scripts/am.sh (경로는 줄여 적었어요)
W=~/Desktop/Dev/OSS/work/agentmemory
exec env -i HOME="$W/home" PATH="<node bin>:/usr/bin:/bin:/usr/sbin:/sbin" \
  NODE_EXTRA_CA_CERTS="<사설 루트 인증서 경로>" \
  III_TELEMETRY_ENABLED=false DO_NOT_TRACK=1 \
  III_REST_PORT=5670 III_ENGINE_PORT=5671 III_VIEWER_PORT=5672 AGENTMEMORY_METRICS_PORT=5673 \
  AGENTMEMORY_URL=http://localhost:5670 AGENTMEMORY_DATA_DIR="$W/data" \
  AGENTMEMORY_WORKER_BIN_DIR="$W/workers" \
  npx -y @agentmemory/agentmemory@0.9.34 "$@"
```

포트도 개별 환경 변수로 모두 고정했습니다. `--port 5670`만 넘기면 뷰어는 5672로 맞춰지지만 엔진 포트가 5670+46023=51693, 메트릭 포트가 5670+6353=12023으로 계산되어 지정 범위를 벗어나기 때문입니다. 마지막 줄의 `AGENTMEMORY_WORKER_BIN_DIR`은 첫 기동 TLS 오류를 확인한 뒤 추가했습니다.

비대화형 셸에서 실행하면 초기 에이전트 및 LLM 제공자 선택 마법사와 전역 설치 안내를 자동으로 건너뛰고 무설정 상태로 기동합니다. 생성된 `preferences.json`에서도 `"lastAgents": []`와 `"lastProvider": null` 값을 확인했습니다.

### TLS 검사 프록시 환경의 워커 레지스트리 접속 실패와 우회 기동

```
./scripts/am.sh --verbose
```

*실행 결과*

```
●  Non-interactive environment detected — auto-installing iii-engine.
◇  Installing iii-engine v0.25.1 (pinned) ✓
◇  Compose daemon started (pid 88799)
…
│  ✓ Engine Ready · iii 0.25.1 (2.1s)
│  → Downloads Checking (0ms)
│  ✗ Downloads Failed (2.0s)
│  error[REGISTRY_UNREACHABLE]: container 'state': cannot reach the registry
│  at https://api.workers.iii.dev: error sending request for url
│  (https://api.workers.iii.dev/resolve)
…
■  Worker registry unavailable while resolving state/http; retry later or set AGENTMEMORY_WORKER_BIN_DIR.
```

엔진 바이너리 설치는 정상 완료되었습니다. CLI가 GitHub 릴리스에서 iii 엔진 tar.gz를 curl로 내려받아 코드에 고정된 SHA-256 해시를 검증한 뒤 가짜 HOME 내부 `.agentmemory/bin/iii`(27MB)에 풀었습니다. 소스 코드에 적힌 `install.iii.dev` 주소는 수동 안내 문자열일 뿐 자동 실행되지 않습니다.

문제는 다음 단계에서 발생했습니다. Rust로 작성된 iii 엔진이 워커 레지스트리 `api.workers.iii.dev`에서 state와 http 워커를 받을 때 사설 루트 인증서로 재서명하는 TLS 검사 프록시 인증서를 신뢰하지 못했습니다. Node용 `NODE_EXTRA_CA_CERTS`는 Rust 바이너리에 적용되지 않으며, CLI가 데몬 기동 시 환경 변수를 정리해 버려 `SSL_CERT_FILE` 주입 래퍼로도 동일한 오류가 반복되었습니다.

오류 메시지에 안내된 `AGENTMEMORY_WORKER_BIN_DIR` 설정으로 해결했습니다. 레지스트리 `/resolve` API를 curl로 조회해 맥 arm64용 바이너리 URL과 SHA-256 해시를 확인한 뒤 파일을 내려받아 해시를 대조하고 작업 폴더에 배치했습니다.

```
curl -sS -X POST https://api.workers.iii.dev/resolve -H 'content-type: application/json' \
  -d '{"worker":"state","version":"0.22.22"}'     # http는 0.22.8, 버전은 CLI 소스에 고정돼 있어요
curl -sSL -o dl/state.bin https://api.workers.iii.dev/download/state/0.22.22/aarch64-apple-darwin
echo "284a31ea…  dl/state.bin" | shasum -a 256 -c -
tar -xzf dl/state.bin -C workers
```

*실행 결과*

```
state 200 4430660B https://cdn.iii.cloud/workers/state/0.22.22/state-aarch64-apple-darwin.tar.gz
state.bin: OK
http 200 4319296B https://cdn.iii.cloud/workers/http/0.22.8/http-aarch64-apple-darwin.tar.gz
http.bin: OK
```

해당 경로를 지정해 재기동하자 4초 만에 `/agentmemory/livez`가 응답했습니다. CLI 명령은 즉시 종료되고 엔진과 워커가 백그라운드 데몬으로 상주하며, 열린 포트는 모두 127.0.0.1이었고 메트릭 포트 5673은 열리지 않았습니다.

*실행 결과*

```
◇  agentmemory v0.9.34 ───────────────╮
│  REST API     http://localhost:5670  │
│  Viewer       http://localhost:5672  │
│  Engine       ws://localhost:5671    │
…
$ lsof -nP -iTCP -sTCP:LISTEN (해당 프로세스만)
iii     97667  TCP 127.0.0.1:5671 (LISTEN)
http    97831  TCP 127.0.0.1:5670 (LISTEN)
node    97885  TCP 127.0.0.1:5672 (LISTEN)
```

### 내장 demo 명령으로 키워드 검색과 무키 한계 확인

README 권장 첫 확인 명령인 `demo`를 실행해 JWT 인증, N+1 쿼리 수정, 요청 제한 주제의 샘플 세션 3개를 적재하고 검색 3건을 1초 안에 마쳤습니다.

```
./scripts/am.sh demo
```

*실행 결과*

```
◇  Seeded 6 observations across 3 sessions
◇  Demo observations are searchable (0.0 s)
…
│  Search results:
│    "jwt auth middleware"
│      → 3 hit(s), top: Write
│    "database performance optimization"
│      → 0 hit(s), top: (no results)
│    "rate limiting"
│      → 1 hit(s), top: Write
│  Note: "database performance optimization" found nothing —
│  set EMBEDDING_PROVIDER=local for on-device semantic recall, …
```

단어가 직접 겹치는 두 질의는 적중했으나 의미만 통하는 database performance optimization 질의는 0건이 반환되었습니다. README에 키 없는 설치에서는 0건일 수 있다고 명시된 동작 그대로이며 벡터 검색 활성화 필요성을 안내합니다.

### 합성 세션 3개로 검증한 훅 적재 속도와 저장 전 비밀값 마스킹

실제 에이전트 연결 대신 Claude Code 훅 호출 형식의 이벤트 JSON을 플러그인 스크립트(`plugin/scripts/*.mjs`)의 stdin에 직접 주입했습니다. 주문 목록 화면 이관, 배포 후 로그인 풀림, 목록 그리드 스크롤 성능 세 가지 세션을 구성했고 두 번째 세션에는 `<private>` 태그와 가짜 Bearer 토큰, 가짜 API 키를 심었습니다. 실제 대화 파일을 읽는 `transcript_path`는 비워 두었습니다.

```
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>
```

*실행 결과*

```
# session 2: 로그인 세션 끊김
SessionStart            exit=0 60ms
UserPromptSubmit        exit=0 66ms
PreToolUse       Grep   exit=0 22ms
PostToolUse      Grep   exit=0 63ms
PreToolUse       Edit   exit=0 22ms
PostToolUse      Edit   exit=0 61ms
PostToolUse      Bash   exit=0 61ms
Stop                    exit=0 81ms
SessionEnd              exit=0 32ms
```

개별 훅 실행은 22~81ms 안에 모두 종료 코드 0으로 끝났습니다. 저장된 관찰을 REST API로 조회해 DB 기록 전에 마스킹이 수행된 것을 확인했습니다.

```
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
```

*실행 결과*

```
prompt_submit  "narrative": "배포 후에 로그인이 자꾸 풀린대. 원인 찾아줘. [REDACTED]"
…
Bash           "narrative": "{\"command\":\"curl -I https://api.example.test/login\"} | HTTP/2 200\n
               set-cookie: sid=abc; SameSite=None; Secure\nAuthorization: [REDACTED_SECRET]\n
               ANTHROPIC_[REDACTED_SECRET]"
…
"concepts": [], "facts": [], "confidence": 0.3
```

*[그림] 세션 탭에서 조회한 동일 관찰 화면입니다. DIRECTORY 열의 절대 경로에 포함된 사용자 이름은 캡처 시 회색 상자로 가렸습니다.*

`<private>` 내부 문자열은 `[REDACTED]`로, Bearer 토큰과 `sk-ant-` 접두사 키는 `[REDACTED_SECRET]`으로 치환되었습니다. 다만 정규식 패턴 기반이라 `sid=abc` 같은 짧은 값은 원문 그대로 남고 작업 폴더 절대 경로도 함께 기록되며, 키 없는 모드이므로 `concepts`와 `facts` 배열은 비어 있습니다. git 저장소가 아닌 폴더에서는 디렉터리명인 `sample-fe-app`이 프로젝트 이름으로 등록되었습니다.

### 한국어 접두 매칭을 지원하는 BM25 검색과 동의어 누락 한계

검색 API는 본문 전체를 반환하는 `/agentmemory/search`(MCP `memory_recall`)와 제목 및 ID만 먼저 준 뒤 `expandIds`로 펼치는 `/agentmemory/smart-search`(MCP `memory_smart_search`) 두 가지입니다. 동일 질의 비교 결과 모든 질의에서 건수와 순위가 일치했고 응답 시간은 1~39ms였습니다.

```
python3 -I scripts/search_compare.py <secret 파일> "날짜 표기" "날짜 표기가" "로그인" …
```

| 질의 | 결과 | 1위 반환 관찰 |
| --- | --- | --- |
| 날짜 표기 | 2건 | 세션 1 프롬프트 (as-is와 날짜 표기 일치 조건) |
| 날짜 표기가 | 2건 | 세션 1 프롬프트와 동일 |
| 로그인 | 1건 | 세션 2 프롬프트 (로그인 풀림 현상) |
| 로그인이 자꾸 풀리는 문제 | 1건 | 세션 2 프롬프트와 동일 |
| 로그아웃 반복 | 0건 |  |
| logout loop | 1건 | 세션 2 Edit 출력 (Fixes the logout loop after deploy) |
| 스크롤 끊김 | 2건 | 세션 3 답변 및 프롬프트 |
| 가상화 / virtualization | 1건 / 1건 | 세션 3 답변 / 세션 3 Edit 출력 |
| database performance optimization | 1건 | 세션 3 Bash (`npm run perf:grid`) |

로그인으로 로그인이를, 스크롤로 스크롤이를 찾은 이유는 토크나이저 구현 덕분입니다. 한글을 공백 기준으로 나눈 뒤 질의어로 시작하는 색인 토큰에도 절반 수준의 가중치를 주며 질의어 중 하나만 맞아도 결과에 포함합니다. 덕분에 조사가 붙은 한국어는 검색되지만 표현을 바꾼 로그아웃 반복은 0건이었고, 영문 logout loop는 도구 출력 원문에 포함되어 검색되었습니다. 내장 동의어 사전에 `perf`와 `performance`가 묶여 있어 합성 세션에서는 database performance optimization 질의가 1건 적중했습니다.

반환 점수는 1.00, 0.98, 0.97 같은 순위 기반 RRF 변환값이므로 절대 수치만으로 관련도를 가늠하기는 어렵습니다. smart-search 응답 구조는 아래와 같습니다.

*실행 결과*

```
{"lessons":[],"mode":"compact","results":[{"layer":"observation","obsId":"obs_mx4k2bn1_57bce9581a04",
"score":1,"sessionId":"synthetic-s2-login-cookie","timestamp":"…","title":"stop","type":"other"}, …]}
```

### 명시적 규칙 저장용 memory\_save 동작과 similarTo 미반환

세션 자동 기록인 관찰과 별개로 오래 유지할 규칙은 MCP `memory_save`와 동일한 REST 경로로 저장합니다. 화면 이관 규칙 두 건을 일부러 유사한 문구로 저장해 동작을 확인했습니다.

```
scripts/api.sh POST /agentmemory/remember '{"content":"주문 목록처럼 이관하는 목록 화면은 as-is와 같은
  yyyy.MM.dd 날짜 표기를 쓴다. …","type":"pattern","concepts":["date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx"],"project":"sample-fe-app"}'
```

*실행 결과*

```
{"memory":{"concepts":["date-format","legacy-migration"], … ,"id":"mem_mx4k3ibv_920604203ad0",
"isLatest":true,"origin":{"capturedAt":"…","channel":"agent"},"project":"sample-fe-app", …
"strength":7,"supersedes":[], … ,"version":1},"success":true}
```

저장 후 날짜 표기로 재검색하자 방금 넣은 기억 두 건이 세션 프롬프트와 함께 1위와 3위에 노출되었습니다. 다만 유사 기억 저장 시 `similarTo` 힌트를 준다는 README 설명과 달리 키 없는 모드 응답에는 해당 필드가 포함되지 않았습니다.

*[그림] 기억 탭 상세 패널입니다. 연결된 개념, 파일, 버전, 출처와 함께 MCP 호출 및 curl 명령 복사 버튼을 제공합니다.*

### 키 없는 모드의 그래프 관계 0개 한계와 수동 인덱스 마이그레이션

세션 종료 시 서버 로그에 요약 생략과 노드 2개, 엣지 0개 추출 완료 메시지가 찍혔으나 초기 그래프 통계 API는 빈 값을 반환했습니다. 신규 생성 저장소임에도 그래프 인덱스가 마이그레이션 필요 상태로 남아 있었고 안내된 CLI 명령을 실행한 뒤에야 통계가 조회되었습니다.

```
./scripts/am.sh graph-index status
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh GET /agentmemory/graph/stats
```

*실행 결과*

```
Graph index: needs-migration
…
Graph index: ready
Job: eb65e1b2-…, processed 8 of 8
{"available":true,"coverage":"complete","edgesByType":{},"fromIndex":true,"nodesByType":{"file":8},
"totalEdges":0,"totalNodes":8, …}
```

조회된 노드 8개는 전부 파일이고 관계 엣지는 0개였습니다. 무키 추출기는 단일 관찰 안에 함께 등장한 파일과 개념 사이만 연결하는데, 키 없는 모드에서는 개념 배열이 비어 있고 훅 관찰당 파일도 하나씩만 기록되기 때문입니다.

개념이 채워졌을 때의 그래프 구조를 확인하기 위해 관찰 ID 세 개에 개념 목록을 수동 입력해 그래프 추출 API를 호출했습니다. 아래 그림의 개념 노드는 LLM 추출이 아니라 수동 주입한 값입니다.

```
scripts/api.sh POST /agentmemory/graph/extract '{"observations":[{"id":"obs_mx4k2b6k_…",
  "concepts":["AG Grid","date-format","legacy-migration"],
  "files":["src/pages/OrderList.tsx","src/legacy/orderList.jsp"], …}, …]}'
```

*실행 결과*

```
{"edgesAdded":17,"nodesAdded":10,"success":true}
{"available":true,"coverage":"complete","edgesByType":{"related_to":17},"fromIndex":true,
"nodesByType":{"concept":6,"file":9},"totalEdges":17,"totalNodes":15, …}
```

*[그림] 그래프 탭 화면입니다. 육각형 개념 노드는 수동 입력값이며 하단 NO RELATIONS YET 영역의 파일 다섯 개가 키 없는 모드에서 생성된 기본 노드입니다.*

AG Grid 노드에서 1단계를 펼치면 `OrderList.tsx`, `orderList.jsp`, `date-format`, `row virtualization`이 연결되어 이관 작업과 성능 개선 기록이 함께 묶입니다. 그래프 생성 후 AG Grid 검색 점수가 1.02로 올라가 그래프 가산점이 반영되는 동작도 확인했습니다.

### 시간순 이벤트 재생을 지원하는 세션 리플레이

저장된 세션은 API로 이벤트 배열을 받거나 웹 뷰어 Replay 탭에서 재생, 일시정지, 배속 조절, 방향키 단계 이동으로 다시 볼 수 있습니다.

```
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"
```

*실행 결과*

```
5 events
  0   prompt       주문 목록 화면(orderList.jsp)을 React로 옮겨줘. as-is와 날짜 표기가 같아야 해.
  91  tool_result  Read
  179 tool_result  Write
  244 tool_result  Bash
  310 response     주문 목록 화면을 옮겼어요. 날짜는 as-is처럼 yyyy.MM.dd로 맞췄고, 그리드는 AG Grid로 바꿨어요.
```

*[그림] Replay 탭에서 세션 1의 세 번째 이벤트인 Write 결과를 조회한 화면입니다.*

README에 소개된 `import-jsonl` 명령은 `~/.claude/projects` 아래의 기존 대화 기록을 일괄 적재하는 기능이나 실제 개인 세션을 읽게 되므로 실행하지 않았습니다.

### 48개 기본 도구와 9개 핵심 모드를 제공하는 MCP 서버

stdio 방식의 `agentmemory mcp`를 띄워 initialize와 tools/list 조회부터 `memory_recall` 호출까지 검증했습니다. README에 따르면 서버 실행 중에는 전체 도구를 노출하고 미실행 시에는 7개 로컬 대체 도구를 노출합니다.

```
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret 파일>
```

*실행 결과*

```
(stdio, 0.4s)
server: agentmemory 0.9.34 | protocol 2025-06-18
tools (48):
  memory_recall, memory_compress_file, memory_save, memory_file_history
  memory_patterns, memory_sessions, memory_smart_search, memory_vision_search
  memory_timeline, memory_profile, memory_export, memory_relations
  memory_commit_lookup, memory_commits, memory_claude_bridge_sync, memory_graph_query
  …
  memory_facet_query, memory_verify, memory_lesson_save, memory_lesson_recall
  memory_lesson_delete, memory_obsidian_export, memory_reflect, memory_insight_list
memory_recall(SameSite) -> {   "excluded_by_budget": 0, … "matched_count": 2, …
```

조회된 도구는 총 48개였으며 README의 54개 중 나머지 슬롯 도구 6개는 `AGENTMEMORY_SLOTS=true` 설정 시 활성화됩니다. HTTP 엔드포인트도 동일한 48개를 제공하며 인증 토큰 없이 호출하면 `401 Unauthorized`를 반환합니다. 도구 수로 인한 컨텍스트 부담을 줄이려면 `AGENTMEMORY_TOOLS=core`로 핵심 9개만 노출할 수 있습니다.

### 전역 설정을 수정하는 Claude Code 플러그인과 훅 구조 (문서 및 코드 확인)

권장 연동 방식은 별도 서버 기동 후 훅 12개, 스킬 17개, MCP 서버를 한 번에 등록하는 Claude Code 플러그인 설치입니다. 플러그인 대신 `connect` 명령을 쓰면 `~/.claude.json`과 `~/.claude/settings.json`에 절대 경로 설정을 병합하며, 두 방식 모두 전역 설정을 변경하므로 직접 실행하지 않고 코드만 분석했습니다.

```
# 이번에는 실행하지 않았어요
npx -y @agentmemory/agentmemory                    # 서버(별도 터미널)
/plugin marketplace add rohitg00/agentmemory       # Claude Code 안에서
/plugin install agentmemory
agentmemory connect claude-code --with-hooks       # 플러그인 없이 붙일 때
```

`plugin/hooks/hooks.json`에 정의된 훅 역할은 다음과 같습니다.

*실행 결과*

```
SessionStart        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-start.mjs
UserPromptSubmit    matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/prompt-submit.mjs
PreToolUse          matcher=Edit|Write|Read|Glob|Grep  node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-tool-use.mjs
PostToolUse         matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-use.mjs
PostToolUseFailure  matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/post-tool-failure.mjs
PreCompact          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/pre-compact.mjs
SubagentStart       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-start.mjs
SubagentStop        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/subagent-stop.mjs
Notification        matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/notification.mjs
TaskCompleted       matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/task-completed.mjs
Stop                matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/stop.mjs
SessionEnd          matcher=*                          node ${CLAUDE_PLUGIN_ROOT}/scripts/session-end.mjs  timeout=10

# plugin/.mcp.json
"agentmemory": { "command": "node", "args": ["${CLAUDE_PLUGIN_ROOT}/scripts/plugin-bridge.mjs"],
  "env": { "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_URL": "${user_config.agentmemory_url}",
           "CLAUDE_PLUGIN_OPTION_AGENTMEMORY_SECRET": "${user_config.agentmemory_secret}" } }
```

일반 도구 호출은 PostToolUse가 기록하되 자체 `memory_*` 도구는 제외하며 PreToolUse는 파일 조작 도구에만 걸립니다. 서버 주소 미지정 시 `AGENTMEMORY_URL` 또는 기본값 `http://localhost:3111`을 쓰고 로컬 서버 비밀값은 루프백 주소로만 전송합니다. 세션 시작 시 이전 기억을 대화에 자동 주입하는 SessionStart `additionalContext`는 `AGENTMEMORY_INJECT_CONTEXT=true`일 때만 켜지며 기본값은 기록 전용입니다.

### 서버 중지 시 94ms 내 종료되는 비차단 스풀링과 데이터 경로 주의점

서버를 종료한 상태에서 PostToolUse 훅에 합성 이벤트를 주입하자 94ms 만에 종료 코드 0으로 끝났습니다. 서버 장애 시에도 에이전트 작업을 막지 않고 로컬 spool 파일에 이벤트를 임시 적재합니다.

*실행 결과*

```
$ (서버를 끈 상태) PostToolUse 훅에 합성 이벤트 하나
exit=0 94ms

$ ./scripts/am.sh capture
Local spool: 0 waiting, 0 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/data/capture-spool/local-5670.jsonl
…
$ (데이터 폴더 지정 없이, 훅과 같은 기본 위치를 보게) agentmemory capture
Local spool: 1 waiting, 556 bytes
  file: ~/Desktop/Dev/OSS/work/agentmemory/home/Library/Application Support/agentmemory/capture-spool/local-5670.jsonl
…
$ (서버 재시작 뒤) agentmemory capture --drain
Drain skipped: nothing to send
Local spool: 0 waiting, 0 bytes
  totals: 1 spooled, 1 delivered, 0 duplicates, 0 dropped, 0 expired
s4 observations: 1 ['{"file_path":"src/pages/OrderList.tsx"} | Moved the search button back to the ri']
```

다만 훅 프로세스에 커스텀 데이터 경로 환경 변수를 넘기지 않으면 기본 경로인 `~/Library/Application Support/agentmemory`에 spool을 기록해 서버 경로와 어긋납니다. 경로를 맞춘 뒤 서버를 재기동하고 drain을 실행하자 1건이 정상 반영되었고, 3초 걸린 재기동 후에도 세션 7개, 관찰 21개, 기억 2개, 그래프 노드 15개가 그대로 유지되었습니다.

### 0.3초 주기 소켓 표본 조사로 확인한 외부 네트워크 연결 내역

작업 폴더 관련 프로세스와 엔진 하위 워커들의 외부 TCP 연결을 0.3초 간격으로 기록했습니다. 폴링 표본 방식이므로 극단적으로 짧은 연결은 누락될 가능성이 있습니다.

| 시점 | 프로세스 | 목적지 | 전송 내용 |
| --- | --- | --- | --- |
| npx 실행 시 | node(npx) | registry.npmjs.org | 패키지 메타데이터와 tarball 수신 |
| 최초 기동 시 | curl | github.com, release-assets.githubusercontent.com | iii 엔진 v0.25.1 tar.gz 수신 (SHA-256 검증) |
| 기본 기동 시 | iii | api.workers.iii.dev | state 및 http 워커 수신 시도 (이번엔 TLS 실패, 실제 배포처는 cdn.iii.cloud) |
| 서버 상주 중 | iii, state, http, Node 워커 | 없음 | 저장, 검색, 그래프, MCP, 리플레이 실행 내내 외부 연결 0건 |

세션 본문 데이터는 외부로 전송되지 않았으며 워커 로그에도 로컬 외부로 세션 내용을 보내지 않는다는 문구가 기록됩니다. 외부 통신 경로는 모두 명시적 설정(`AGENTMEMORY_LLM_PROVIDER`, 원격 `EMBEDDING_PROVIDER`, 로컬 임베딩 최초 모델 다운로드, Agent SDK 대체 경로)을 켜야 열리고 531KB 단일 뷰어 HTML도 외부 리소스를 호출하지 않습니다. iii 엔진의 `--no-update-check` 플래그가 빠져 있으나 9분간의 상주 측정 동안 업데이트 확인 연결은 발생하지 않았습니다.

### 정적 마크다운 검색기 qmd와의 역할 비교

두 도구 모두 로컬 검색을 MCP로 노출하지만 적재 대상과 시점이 다릅니다. qmd 수치는 이전 검증 결과를 기준으로 대조했습니다.

|  | qmd | agentmemory |
| --- | --- | --- |
| 적재 대상 | 작성된 마크다운 폴더 (회의록, 설계서, README) | 에이전트 훅이 보낸 세션 기록과 명시적으로 저장한 기억 |
| 적재 시점 | 컬렉션 등록 및 수동 색인 실행 시 | 에이전트 작업 중 훅을 거쳐 실시간 자동 적재 |
| 검색 방식 | BM25, 벡터, 하이브리드 (로컬 모델 3종 약 2.1GB) | 무키 기본 BM25와 그래프 가산점, 벡터는 선택 설정 |
| 실행 형태 | 단발 CLI 및 MCP stdio, HTTP | 상주 서버(엔진 + 워커 3개), REST, MCP, 웹 뷰어 |
| MCP 도구 수 | 5개 | 48개 |
| 초기 외부 연결 | 최초 1회 HuggingFace 모델 다운로드 | npm, GitHub 엔진 릴리스, iii 워커 레지스트리 |

화면 명세서나 회의록처럼 문서화된 지식에는 qmd가 가볍고 적합하며, 문서로 남기지 않은 세션 작업 이력과 에이전트 간 결정 공유에는 agentmemory가 맞습니다. 다만 975MB 의존성과 백그라운드 상주 서버 부담을 감수해야 합니다.

## 검증 결과로 본 장단점

### 확인한 강점

- API 키 없이도 적재, BM25 검색(1~39ms), 세션 리플레이가 즉시 동작합니다.
- 훅 실행 시간이 100ms 미만으로 짧고 서버 중지 시에도 로컬 spool에 적재해 에이전트를 차단하지 않습니다.
- `<private>` 블록과 Bearer 토큰, API 키 형식 문자열을 DB 저장 전에 마스킹합니다.
- 모든 포트가 127.0.0.1에만 열리며 REST와 MCP 엔드포인트는 인증 토큰 미지정 시 401로 차단합니다.
- 웹 뷰어에서 세션 관찰, 기억 버전 및 출처, MCP와 curl 명령 복사, 단계별 리플레이를 한곳에서 제공합니다.

### 아쉬운 점과 한계

- 의존성 용량이 975MB(384MB Claude Agent SDK 포함)로 크고 엔진과 워커를 별도 다운로드하며, TLS 검사 프록시 환경에서는 워커 수동 배치가 필요했습니다.
- 키 없는 모드에서는 지식 그래프 관계 엣지가 0개이며 신규 저장소에서도 수동 그래프 인덱스 마이그레이션이 필요했습니다.
- BM25 단독 모드에서는 로그아웃 반복처럼 표현을 바꾼 한국어 동의어 질의가 0건으로 누락됩니다.
- 검색 점수가 순위 기반 RRF 값이라 절대 임계값 기준을 세우기 어렵습니다.
- 서버 데이터 폴더를 기본 경로 밖으로 옮기면 훅 프로세스에도 동일 환경 변수를 지정해야 spool 경로가 일치합니다.

> **주의: 설치 전 주의할 점: 뷰어 루프백 무인증 프록시와 Agent SDK 옵션**
>
> REST 포트는 토큰을 요구하지만 뷰어 서버(5672)는 루프백 요청에 서버 비밀값을 자동 주입해 프록시하므로 동일 맥 내부 프로세스는 `curl http://localhost:5672/agentmemory/sessions`만으로 전체 세션을 조회할 수 있습니다. 다른 Host 헤더나 외부 출처 POST는 403으로 차단되지만, 저장 데이터에 작업 절대 경로와 프롬프트, 짧은 민감값이 남을 수 있다는 점을 감안해야 합니다. 포트를 변경해도 `Access-Control-Allow-Origin` 헤더가 `http://localhost:3111`로 고정 반환되었고, `AGENTMEMORY_ALLOW_AGENT_SDK=true`를 켜면 Claude 구독 세션을 호출하므로 활성화 전 문서를 확인해야 합니다.

## 실무 활용 시나리오

### 화면 현대화 규칙을 세션과 이기종 에이전트 간에 공유

일부 검증한 경로입니다. 합성 세션에서 날짜 표기로 검색해 명시적으로 저장한 이관 규칙과 원본 프롬프트를 함께 조회했습니다. Claude Code와 Codex를 같은 로컬 서버에 연결해 날짜 형식이나 공통 컴포넌트 규칙을 `memory_save`로 남기고 `memory_recall`로 참조하는 협업 구성으로 확장할 수 있습니다.

### 오류 메시지와 설정 키 기반의 과거 버그 수정 이력 추적

일부 검증한 경로입니다. 합성 세션에서 `SameSite`나 logout loop처럼 코드와 로그에 등장한 정확한 식별자로 검색하자 수정 파일과 실행 출력이 즉시 반환되었습니다. 키 없는 BM25 모드의 강점인 정확한 문자열 매칭에 잘 맞습니다.

### 에이전트의 파일 수정과 테스트 순서를 리플레이로 코드 리뷰

일부 검증한 경로입니다. Replay 화면 동작까지 확인했으며, 화면 이관 PR을 검토할 때 최종 diff만 보는 대신 에이전트가 어떤 순서로 파일을 읽고 수정하며 테스트를 통과시켰는지 역추적하는 용도로 쓸 수 있습니다.

### 정적 명세서는 qmd에 두고 작업 기억은 agentmemory에 분리 운용

아이디어 단계의 활용법입니다. 확정된 화면 명세와 회의록은 qmd 컬렉션으로 색인하고 일일 세션 기록은 agentmemory에 자동 적재해 두 MCP를 함께 연결하면 문서 기준과 직전 작업 내역을 동시에 조회할 수 있습니다.

## 도입 판단과 제약

agentmemory는 직전 세션에서 에이전트와 합의한 세부 규칙과 수정 맥락을 로컬에서 다시 꺼내는 용도에 충실한 서버입니다. API 키 없이도 훅 적재, 키워드 검색, 리플레이, MCP 조회가 로컬 외부 전송 없이 동작했으나 요약과 지식 그래프 연결에는 LLM 연동이 필수이며 TLS 검사 프록시 환경에서는 초기 워커 수동 배치가 필요합니다.

여러 코딩 에이전트를 오가며 같은 배경 설명을 반복하고 있다면 먼저 내장 데모 명령으로 저장과 검색을 확인한 뒤 플러그인 연결을 검토할 만합니다.

```
npx -y @agentmemory/agentmemory            # 서버 시작. 첫 실행 때 iii 엔진과 워커를 받아요
npx -y @agentmemory/agentmemory demo       # 샘플 세션 3개로 저장·검색 확인
# 뷰어: http://localhost:3113
# TLS 검사 프록시 때문에 워커 레지스트리에 못 붙으면: AGENTMEMORY_WORKER_BIN_DIR=<state·http 바이너리 폴더>
# Claude Code에 붙일 때: /plugin marketplace add rohitg00/agentmemory → /plugin install agentmemory
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, 캡처용 uv 및 Playwright 1.63.0(headless Chromium) |
| 설치와 첫 실행 | 의존성 점검 설치 12초(패키지 190개, 975MB), 캐시 재사용 npx `--help` 4.4초, 워커 수동 배치 후 기동 4초, 재기동 3초, 종료 1.4초 |
| 라이선스와 GitHub 스타 | Apache-2.0, 스타 30,706개 (2026-12-01 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agentmemory` (78MB, da093fa) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/agentmemory` 총 1.4GB (가짜 HOME npm 캐시 1.4GB 중 npx 설치본 975MB 포함, 엔진 `home/.agentmemory/bin/iii` 27MB, 워커 `workers/` 31MB, 서버 데이터 `data/` 2.8MB 중 `state_store.db` 580KB, 훅 spool `home/Library/Application Support/agentmemory/capture-spool`) |
| 폴더 밖에 남은 것 | 기존 `~/.cache/uv`와 `~/Library/Caches/ms-playwright` 외 없음. 설정, 비밀값, 엔진, 데이터 모두 작업 폴더 내부에 격리되어 실제 `~/.agentmemory`, `~/Library/Application Support/agentmemory`, `~/.claude` 변경 없음 |
| 떠 있는 프로세스 | 없음. `agentmemory stop`으로 엔진과 워커 종료 후 `lsof -iTCP:5670-5679` 해제 확인 및 소켓 기록 프로세스 종료 완료 |

```
# 0. 클론과 메타데이터
git clone --depth 1 https://github.com/rohitg00/agentmemory.git ~/Desktop/Dev/OSS/repos/agentmemory   # da093fa
gh api repos/rohitg00/agentmemory                     # ★ 30706, Apache-2.0
npm view @agentmemory/agentmemory dist-tags scripts   # latest 0.9.34, install 스크립트 없음

# 1. 의존성 확인 (작업 폴더 inspect/, 확인 뒤 지움)
npm install --ignore-scripts --no-audit --no-fund @agentmemory/agentmemory@0.9.34   # 12초, 190 packages
npm query ':attr(scripts, [postinstall])'             # onnxruntime-node, protobufjs

# 2. 실행 (모두 scripts/am.sh: env -i, 가짜 HOME, 데이터·포트 고정)
./scripts/am.sh --help
./scripts/am.sh --verbose                             # 엔진 설치 OK, REGISTRY_UNREACHABLE
curl -X POST https://api.workers.iii.dev/resolve …    # state 0.22.22, http 0.22.8 URL과 SHA-256
curl -L -o dl/state.bin …; shasum -a 256 -c; tar -xzf …   # http도 같게
./scripts/am.sh --verbose                             # AGENTMEMORY_WORKER_BIN_DIR, 4초 만에 livez
./scripts/am.sh status
./scripts/am.sh demo

# 3. 합성 세션과 검색
python3 -I scripts/fake_sessions.py <plugin/scripts> sample-fe-app <가짜 HOME>   # 세션 3개, 훅 27번
scripts/api.sh GET "/agentmemory/observations?sessionId=synthetic-s2-login-cookie"
python3 -I scripts/search_compare.py <secret> "날짜 표기" "날짜 표기가" "로그인" "로그인이 자꾸 풀리는 문제" \
  "로그아웃 반복" "logout loop" "스크롤 끊김" "스크롤이" "가상화" "virtualization" "database performance optimization"
scripts/api.sh POST /agentmemory/remember '{…}'       # 기억 2개
python3 -I scripts/search_compare.py <secret> "날짜 표기" "yyyy.MM.dd"

# 4. 그래프·리플레이
scripts/api.sh GET /agentmemory/graph/stats           # available:false (needs-migration)
./scripts/am.sh graph-index migrate --allow-legacy-scan
scripts/api.sh POST /agentmemory/graph/extract '{…}'  # 개념을 손으로 채운 관찰 3개
scripts/api.sh POST /agentmemory/graph/query '{"startNodeId":"<AG Grid>","maxDepth":1}'
scripts/api.sh GET "/agentmemory/replay/load?sessionId=synthetic-s1-order-list"

# 5. MCP와 접근 확인
python3 -I scripts/mcp_list.py stdio ./scripts/am.sh mcp
python3 -I scripts/mcp_list.py http http://localhost:5670/agentmemory/mcp <secret>
curl -i -X POST http://localhost:5670/agentmemory/mcp …      # 401
curl http://localhost:5672/agentmemory/sessions              # 200 (토큰 없이)
curl -H 'Host: evil.example:5672' http://127.0.0.1:5672/…    # 403 forbidden host
curl -X POST -H 'Origin: https://evil.example' …/remember    # 403 origin not allowed

# 6. 캡처 (headless, 라이트 테마, 사용자 경로는 가림)
uv run --quiet --with playwright==1.63.0 python -I scripts/shots.py shots

# 7. 서버를 끈 상태의 훅과 spool
./scripts/am.sh stop
echo '{…PostToolUse…}' | node plugin/scripts/post-tool-use.mjs   # exit 0, 94ms
./scripts/am.sh capture; ./scripts/am-nodatadir.sh capture
./scripts/am.sh; ./scripts/am-nodatadir.sh capture --drain       # 1 delivered
./scripts/am.sh status; ./scripts/am.sh stop
# 연결 기록: scripts/netwatch.sh (lsof 0.3초 표본) → logs/35-net-summary.txt
# 로그 원본: ~/Desktop/Dev/OSS/work/agentmemory/logs/*.txt
```
