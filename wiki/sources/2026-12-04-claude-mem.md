---
name: 2026-12-04-claude-mem
description: "원문 글: claude-mem, 도입 전 반드시 바꿔야 할 분석 및 비밀값 기본 설정. 생명주기 훅이 수집한 도구 호출을 별도 관찰자 모델로 요약해 저장했다가 차기 세션 시작 시 색인으로 주입하는 코딩 에이전트 메모리 플러그인입니다."
metadata:
  type: "article"
  title: "claude-mem, 도입 전 반드시 바꿔야 할 분석 및 비밀값 기본 설정"
  date: "2026-12-04"
  repo: "thedotmack/claude-mem"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "개인정보"]
  reading_minutes: 16
  byline: "github.com/thedotmack/claude-mem 읽는 데 16분 v17.2.2 (1b4532d)"
  human_page: "../../site/2026-12-04-claude-mem.html"
---

# claude-mem, 도입 전 반드시 바꿔야 할 분석 및 비밀값 기본 설정

생명주기 훅이 수집한 도구 호출을 별도 관찰자 모델로 요약해 저장했다가 차기 세션 시작 시 색인으로 주입하는 코딩 에이전트 메모리 플러그인입니다.

## 요약

생명주기 훅이 수집한 도구 호출을 보조 관찰자 모델로 요약해 적재하고 차기 세션 시작 시 압축 색인을 주입하는 메모리 플러그인입니다. 통합 설치기 대신 가짜 HOME에서 워커와 합성 훅 이벤트로 검증한 결과 핵심 파이프라인은 정확히 작동했으나 분석과 자동 업데이트, 비밀값 비마스킹 등 초기 기본값의 주의점이 뚜렷했습니다.

**판정: 개인 비민감 환경에서 기본 설정 변경 후 조건부 권장** 개인 프로젝트에서 계정 없이 설치한 뒤 익명 분석과 자동 업데이트를 끄고 비밀값 마스킹을 켠 상태에서만 사용을 권합니다. 호스트 보호를 위해 실제 에이전트 및 실모델 연결 대신 합성 이벤트와 로컬 모의 관찰자로 1회 검증했습니다.

### 훅 수집부터 관찰자 요약 적재 및 차기 세션 색인 주입 흐름

1. **9종 훅 이벤트 전달**: Claude Code 생명주기 훅이 프롬프트와 도구 입출력을 로컬 워커로 넘깁니다.
2. **보조 관찰자 모델 요약**: 워커가 매 도구 호출마다 두 번째 모델을 호출해 짧은 관찰 XML을 생성합니다.
3. **SQLite 및 Chroma 적재**: 관찰과 요약 본문은 FTS5 색인에, 의미 검색용 벡터는 Chroma에 저장합니다.
4. **차기 세션 색인 주입**: SessionStart 훅이 번호와 제목 중심의 가벼운 색인만 컨텍스트에 넣습니다.
5. **MCP 3단계 상세 역조회**: `search`, `timeline`, `get_observations` 순서로 필요한 번호만 펼쳐 읽습니다.

### 스타 12만 개 요약형 메모리 플러그인의 구조와 초기 기본값을 함께 점검했습니다

원문을 그대로 저장하던 기존 메모리 도구들과 달리 claude-mem은 보조 LLM이 도구 호출을 실시간 요약해 적재하는 방식을 취합니다.

핵심 색인 주입 동작과 더불어 사전 문서 검토에서 포착한 익명 분석 기본 활성, 유료 체험 유도 설치기, README 말미 암호화폐 소개 절의 실제 코드 동작을 전수 확인했습니다.

- 121,691 개: GitHub 스타 수, Apache-2.0 라이선스, 2026-12-04 기준
- 9 개: Claude Code에 등록되는 생명주기 훅 이벤트 수
- 21 개: 실제 노출되는 MCP 도구 총수, 스키마 길이 16,808자

### 호스트를 고치는 설치기 대신 워커와 로컬 모의 관찰자로 파이프라인을 실증했습니다

코드상 `curl | bash` 런타임 설치와 셸 설정 변경을 수행하는 설치기는 건너뛰고 빌드된 워커 스크립트를 가짜 HOME과 루프백 포트에서 직접 기동했습니다.

관찰자 모델이 없으면 원본 로그만 남고 관찰이 0건으로 그치는 구조를 확인한 뒤 로컬 OpenAI 호환 모의 서버를 붙여 합성 3개 세션을 흘려 보냈습니다.

1. **격리 워커 기동**: `env -i`와 가짜 HOME, `127.0.0.1:37877`에서 분석과 업데이트를 끄고 띄웁니다.
2. **무관찰자 동작 확인**: 로그인 세션 부재 시 훅은 exit 0으로 끝나나 요약 관찰은 0건입니다.
3. **모의 관찰자 연결**: 로컬 서버로 전송 페이로드를 전수 기록하고 사전 작성 관찰을 반환합니다.
4. **합성 3세션 주입**: 422 오류 수정, 재시도 추가, 시작 색인 확인 세션을 순차 실행합니다.

### 세 번째 세션 시작 시 801자 압축 색인과 함께 유료 체험 배너가 노출되었습니다

두 세션 적재 후 호출한 세 번째 SessionStart 훅은 관찰 번호와 제목 한 줄씩, 그리고 최신 요약 1건만 펼쳐 총 801자 분량의 깔끔한 색인을 반환했습니다.

다만 참조 지침 문서가 내장 할 일 도구 대신 자체 `work_state_write` 사용을 지시하고 사용자 시작 메시지와 웹 뷰어에 유료 플랜 홍보 배너가 반복 부착되는 점은 유의해야 합니다.

*[그림] 합성 3세션 적재 직후의 내장 뷰어 화면으로 관찰 목록 상단에 Cloud Sync 안내 배너가 기본 표시됩니다.*

```
1 7:23p ○ Login POST rejected with 422 because body is parsed as text/plain
2 " ● Added Content-Type application/json header to login fetch
S1 Fix the 422 returned when the login form is submitted
3 7:24p ◆ Added retryWithBackoff helper for flaky todo list fetch
```

### 도구 입출력 원문이 관찰자로 전송되며 비밀값 마스킹은 기본 꺼짐 상태입니다

모의 서버에 기록된 요청을 보면 매 도구 호출마다 열람한 파일 본문과 절대 경로가 이전 대화에 누적되어 전송됩니다.

합성 `.env.local`의 모의 결제 키는 기본 설정에서 평문 그대로 전송 및 DB 저장되었으며 `CLAUDE_MEM_REDACT_ENABLED=true`로 켠 뒤에야 가려졌고 `<private>` 태그는 기본 상태에서도 완전히 배제되었습니다.

- 6 회: 도구 5건 및 요약 1건 단일 세션에서 발생한 관찰자 API 호출 수
- 9,403 → 19,640 자: 단일 세션 내 대화 누적으로 불어난 회당 요청 본문 크기
- 84,636 자: 첫 세션 1회의 관찰자 전송 본문 총합, 시스템 프롬프트 7,612자 포함

### 영문 관찰의 한국어 의미 검색은 약 1GB 캐시가 드는 Chroma에서 작동했습니다

MCP 서버의 3단계 조회 응답은 2~75ms로 빨랐으나 관찰이 영문으로 적재된 상태에서 FTS5 단독으로는 한국어 풀어쓰기 질의가 0건에 그쳤습니다.

Chroma 벡터 검색을 켜면 관련 관찰이 상위에 오르나 초기 기동 16초 동안 uv와 모델 및 Python 캐시 약 1GB가 추가 설치됩니다.

**Chroma 비활성, FTS5 단독**

- `422 login` 영문 키워드 질의: 관찰 2건 검출
- `요청이 실패할 때 다시 시도` 한국어 질의: 0건
- 추가 런타임 및 모델 디스크 점유 없음

**Chroma 활성, 벡터 병행**

- `422 login` 질의: 3건 반환 및 로그인 관찰 최상단
- `요청이 실패할 때 다시 시도` 질의: 재시도 관찰 최상단
- 가짜 HOME 내 uv 825MB, Chroma 167MB, Python 70MB 생성

### 분석 전송과 설치기 유료 기본 선택, 토큰 소개 절을 모두 소스 코드로 확인했습니다

로컬 우회 수신으로 확인한 `worker_started` 텔레메트리는 UUID와 버전, 건수 위주였고 프롬프트는 없었습니다. 설치기 코드는 유료 CMEM Pro를 기본 선택해 결제 체험으로 이어지며 `--provider claude` 지정 시에만 무계정으로 통과합니다.

README 말미의 제3자 암호화폐 소개와 비활성 밈코인 모드 파일도 실제로 존재하나 기본 `code` 모드 동작에는 개입하지 않습니다.

1. **익명 분석 기본 활성**: `DO_NOT_TRACK=1` 또는 `CLAUDE_MEM_TELEMETRY=0`으로 끌 수 있습니다.
2. **설치기 유료 기본값**: 대화형 기본 선택이 CMEM Pro이므로 `--provider claude` 명시가 필요합니다.
3. **자동 업데이트 기본 활성**: `settings.json`에서 `CLAUDE_MEM_AUTO_UPDATE`를 꺼야 고정됩니다.

### 검증 결과 요약

**된 것**

- 합성 훅 이벤트 기반 요약 적재와 801자 시작 색인 주입, MCP 3단계 조회 확인
- `<private>` 태그 감싸기 구간의 DB 및 외부 전송 완전 배제 확인
- `127.0.0.1` 루프백 전용 바인딩과 교차 출처 요청 403 차단 동작
- 단일 훅 처리 114~428ms 및 관찰자 미준비 시에도 블로킹 없는 exit 0 반환

**안 된 것과 아쉬운 점**

- 보조 관찰자 LLM 호출 없이는 요약 메모리가 생성되지 않고 매 도구마다 과금 발생
- 비밀값 마스킹 기본 꺼짐, 분석 및 자동 업데이트 기본 켜짐 등 주의 필요한 기본값
- MCP 도구가 21개로 많아 16.8KB 스키마 컨텍스트를 상시 점유함
- 호스트 변경 설치기와 실모델 요약 품질은 격리 원칙에 따라 미실행

### 도입 적합 상황

**적합한 경우**

- 민감 코드가 없는 개인 프로젝트에서 압축된 세션 간 요약 주입을 원할 때
- 관찰자 전송 경로를 점검하고 초기 보안 및 업데이트 설정을 직접 고쳐 쓸 수 있을 때

**맞지 않는 경우**

- 사내 코드와 도구 출력이 외부 요약 모델로 전송되면 안 되는 업무 장비
- 자동 요약 없이 과거 세션 검색만 필요한 경우, agentsview 등 경량 도구가 적합
- 일일 백그라운드 자동 업데이트가 허용되지 않는 통제 환경

### 활용 시나리오

- **비민감 개인 프로젝트의 세션 간 진행 맥락을 이을 때** [아이디어]: 합성 이벤트 실험에서 801자 시작 색인 주입을 확인했으며 실사용 시 분석과 자동 업데이트를 끄고 써야 하는 구상입니다.
- **레거시 화면 전환 중 발견한 도메인 예외를 누적할 때** [아이디어]: discovery와 decision 유형 구조는 알맞으나 코드가 관찰자로 전송되므로 사내 허용 모델 지정이 선행되어야 합니다.
- **도입 전 플러그인이 외부 모델로 보내는 원문을 감사할 때** [직접 확인]: 로컬 OpenAI 호환 로깅 서버를 붙여 전송되는 시스템 프롬프트와 파일 본문 전체를 눈으로 확인하는 절차를 실증했습니다.
- **LLM 호출 없이 가볍게 지난 작업 이력만 검색하려 할 때** [아이디어]: 단순 사후 검색 목적이라면 상주 워커와 보조 모델 비용이 없는 agentsview나 agentmemory 선택이 더 합리적입니다.

### 설치 전 확인 사항

- [높음] 도구 입출력 원문이 관찰자 모델로 전송되고 로컬 DB에 남으며 `CLAUDE_MEM_REDACT_ENABLED` 기본값은 `false`입니다.
- [높음] 코드상 설치기는 Bun과 uv를 `curl | bash`로 받고 셸 설정과 전체 에이전트 훅을 고치며 유료 관찰자를 기본 선택합니다.
- [중간] 익명 분석과 일일 자동 업데이트가 기본 켜짐이며 자동 업데이트는 `settings.json`에서만 끌 수 있습니다.
- [중간] 시작 메시지와 뷰어에 유료 체험 안내가 붙고 지침 파일이 에이전트 기본 할 일 도구 변경을 유도합니다.
- [낮음] Chroma 벡터 검색 활성화 시 약 1GB 캐시가 생성되며 README 끝에 암호화폐 토큰 안내가 있습니다.

### 계정 유도 및 분석을 끄는 비실행 코드 확인 설치 예시

코드와 문서에서 확인한 명령이며 직접 실행하지 않았습니다. 설치 직후 `settings.json`에서 자동 업데이트 비활성과 비밀값 마스킹 활성화를 권합니다.

```
DO_NOT_TRACK=1 CLAUDE_MEM_ONLINE_OPTIN=false npx claude-mem install --provider claude
npx claude-mem telemetry disable
```

## 세 줄 요약

- Claude Code 훅이 넘긴 도구 호출을 로컬 워커가 받아 관찰자 모델에 요약을 맡기고 결과를 SQLite에 적재합니다. 새 세션이 열리면 과거 관찰의 압축 색인만 먼저 주입하며 상세 본문은 MCP 도구인 `search`, `timeline`, `get_observations` 순서로 선택 조회합니다.
- 호스트를 수정하는 통합 설치기는 실행하지 않았습니다. 대신 가짜 HOME에서 워커만 직접 기동해 합성 훅 이벤트 3개 세션을 주입한 결과 적재와 시작 주입, 검색이 모두 정상 작동했습니다. 세 번째 세션에는 801자 분량의 색인이 주입되었고 `<private>` 태그로 감싼 문구는 로컬 DB와 관찰자 요청 양쪽에서 완전히 배제되었습니다. 관찰자 모델은 실계정 로그인 없이 쓸 수 없어 사전 작성 응답을 반환하는 로컬 모의 서버로 대체했습니다.
- 가장 주의할 지점은 초기 기본값입니다. 익명 분석 전송, 백그라운드 자동 업데이트, 세션 시작 메시지의 유료 체험 홍보 문구가 기본 활성화되어 있는 반면 비밀값 마스킹은 비활성화되어 있습니다. 설치기는 유료 호스팅 관찰자를 기본 선택지로 두고 README 말미에는 제3자 암호화폐 토큰 안내까지 실려 있으므로 해당 설정을 직접 제어할 사용자에게만 적합합니다.

코딩 에이전트는 세션이 닫히면 직전 작업 맥락을 잃어버려 전날 해결한 422 오류 원인을 다시 설명하거나 동일 파일을 반복 열람하게 됩니다. 이 영역 오픈소스 중 가장 많은 스타인 2026-12-04 기준 121,691개를 기록한 프로젝트가 claude-mem입니다.

앞서 Fieldbook에서 검증한 동종 도구인 훅 수집 서버 [agentmemory](2026-12-01-agentmemory.html), 기존 세션 로그 사후 색인기 [agentsview](2026-12-01-agentsview.html), 마크다운 문서 검색기 [qmd](2026-12-01-qmd.html) 세 가지는 모두 별도 LLM 호출 없이 원문을 그대로 적재합니다. 반면 claude-mem은 보조 모델을 앞세워 요약본을 쌓는 설계여서 그로 인한 이득과 비용을 함께 점검했습니다.

사전 문서 검토 단계에서 눈에 띈 세 가지 항목도 코드와 실행으로 직접 대조했습니다. 익명 분석 기본 활성화 고지, 브라우저 로그인과 결제 수단 등록 체험으로 유도하는 설치기 흐름, 그리고 README 최하단의 암호화폐 토큰 소개 절입니다.

## 보조 관찰자 모델을 거치는 3단계 요약 적재 구조

전체 파이프라인은 세 단계로 나뉩니다. Claude Code에 등록된 생명주기 훅이 매 도구 호출 이벤트를 로컬 Bun 기반 HTTP 워커로 전달하면 워커가 이를 관찰자인 observer 모델로 전송해 짧은 관찰 레코드로 요약시키고 세션 종료 시에는 전체 요약본도 생성합니다. 이후 같은 프로젝트에서 새 세션이 열릴 때 누적된 관찰 색인을 시작 컨텍스트로 주입합니다.

Claude Code 플러그인 설정인 `plugin/hooks/hooks.json`에는 Setup, SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, PostToolUseFailure, Stop, SubagentStop, SessionEnd 총 9개 이벤트가 연결되어 있습니다. 개별 훅은 `claude-mem hook claude-code observation` 형태의 경량 전달 명령이며 실질적인 처리는 백그라운드 워커가 전담합니다.

영구 저장소는 `~/.claude-mem/claude-mem.db` 단일 SQLite 파일입니다. 관찰과 요약 테이블에는 FTS5 전문 검색 색인이 생성되고 의미 기반 벡터 검색은 `uvx`로 기동되는 별도 `chroma-mcp` 프로세스가 담당합니다. 관찰자 모델 기본값은 호스트 Claude Code 인증을 공유하는 `claude` 제공자의 `haiku`이며 Gemini, OpenRouter, OpenAI 호환 엔드포인트, 자체 유료 서비스인 CMEM Pro로 교체할 수 있습니다.

*[그림] 합성 세션 3개를 적재한 직후의 내장 웹 뷰어 /viewer 화면입니다. 프롬프트와 관찰, 세션 요약이 시간순으로 나열되며 관찰 제목은 로컬 모의 서버가 반환한 문자열입니다. 상단 두 번째 카드는 뷰어에 기본 노출되는 Cloud Sync 홍보 배너입니다.*

## 격리 환경에서 수행한 워커 단독 기동 및 합성 훅 검증

통합 설치 명령인 `npx claude-mem install`은 코드 확인 결과 Bun 및 uv 원격 설치, 셸 프로필 PATH 수정, 호스트 내 전체 에이전트 훅 자동 등록을 수행하므로 실행하지 않았습니다. 대신 저장소에 포함된 빌드 산출물 `plugin/scripts/worker-service.cjs`를 작업 폴더로 복사하고 로컬 릴리스 바이너리로 받은 Bun 1.4.5, `env -i` 클린 환경, 가짜 HOME, `127.0.0.1:37877` 고정 바인딩 조합으로 워커만 직접 띄웠습니다.

실제 에이전트 연결 없이 가상 할 일 웹앱 `todo-web`의 로그인 422 오류 수정, 목록 조회 재시도 추가, 단순 상태 확인 세 가지 세션을 JSON 페이로드로 작성해 훅 CLI에 순차 주입했습니다.

### 무관찰자 상태의 초기 기동과 세션 시작 배너 확인

1차 기동에서는 익명 분석, 자동 업데이트, Chroma 연동을 모두 끄고 시작했습니다. 자동 업데이트는 환경변수 제어를 지원하지 않고 `settings.json` 파일로만 비활성화할 수 있어 사전에 설정 파일을 배치했습니다.

```
cat home/.claude-mem/settings.json
{ "CLAUDE_MEM_WORKER_PORT": "37877", "CLAUDE_MEM_WORKER_HOST": "127.0.0.1",
  "CLAUDE_MEM_AUTO_UPDATE": "false", "CLAUDE_MEM_CHROMA_ENABLED": "false" }

env -i HOME=$W/home DO_NOT_TRACK=1 CLAUDE_MEM_TELEMETRY=0 … \
  bun plugin/scripts/worker-service.cjs start
```

*실행 결과*

```
{"continue":true,"status":"ready","suppressOutput":true}

$ curl -s http://127.0.0.1:37877/api/health
{"status":"ok","version":"17.2.2",…,"ai":{"provider":"claude"},"dependencies":{"degraded":true,
 "statuses":[{"dependency":"claude_cli","kind":"setup_required","message":"Claude CLI setup required",…}]}}
```

가짜 HOME 내부에 로그인된 `claude` 세션이 없으므로 워커는 관찰자 미준비 상태로 기동되었습니다. 이 상태에서 첫 합성 세션을 주입하자 모든 훅은 종료 코드 0으로 정상 반환되었고 프롬프트 1건과 원본 도구 호출 5건이 DB에 기록되었으나 관찰과 요약 레코드는 0건이었습니다. 관찰자 모델 응답 없이는 핵심 메모리가 전혀 생성되지 않는 구조입니다.

동시에 SessionStart 훅 반환값에서 홍보 문구 주입이 확인되었습니다. 모델 컨텍스트용 `additionalContext`와 사용자 화면용 `systemMessage` 두 필드 모두에 유료 플랜 무료 체험 안내문이 실려 나왔습니다.

*실행 결과*

```
[hookSpecificOutput.additionalContext]
# claude-mem status

This project has no memory yet. This session will seed it.
…
Live activity: http://localhost:37877
✨ 30 Day Free Trial — memory runs off-plan. Get up to 100% more usage from your plan https://cmem.ai/pro?from=welcome-hint
How it works: `/how-it-works`

This message disappears once the first observation lands.
```

해당 문구는 `src/shared/pro-promo.ts`에 정의되어 있습니다. 무료 플러그인 사용자에게 유료 체험을 알리기 위해 기존 시스템 메시지에 홍보를 결합한다는 코드 주석이 적혀 있으며 노출 지점으로 세션 시작 배너, 메시지 컨텍스트 배너, 첫 세션 안내, 설치기, 웹 뷰어 헤더 다섯 곳을 명시하고 있어 유료 구독이 없는 환경에서는 반복 노출됩니다.

### 로컬 OpenAI 호환 모의 서버 연결로 확인한 전송 페이로드 규모

가짜 HOME에서 `claude auth status`는 `"loggedIn": false` 상태를 반환하며 실제 호스트 HOME을 연결하면 기존 세션 로그가 노출되므로 실모델 연동은 생략했습니다. 따라서 실제 Haiku 모델의 요약 문장 품질은 본 검증 범위에 포함되지 않습니다.

파이프라인 검증을 위해 제공자를 OpenAI 호환 모드로 전환하고 `127.0.0.1:37878`에 요청 전문을 기록한 뒤 사전 정의된 관찰 XML을 응답하는 로컬 모의 서버를 연결했습니다.

```
"CLAUDE_MEM_PROVIDER": "openai-compatible",
"CLAUDE_MEM_OPENAI_COMPAT_BASE_URL": "http://127.0.0.1:37878/v1",
"CLAUDE_MEM_OPENAI_COMPAT_MODEL": "mock-observer"
```

모의 서버 로그를 분석한 결과 개별 도구 호출마다 관찰자 API 요청이 1회씩 발생하며 동일 세션 내에서는 이전 대화 이력이 누적 전송되었습니다. 도구 호출 5건과 종료 요약 1건으로 구성된 첫 세션에서만 총 6회 호출이 발생해 단일 요청 본문이 9,403자에서 19,640자까지 불어났고 누적 전송량은 7,612자 시스템 프롬프트를 포함해 84,636자에 달했습니다. 세 세션 합계는 11회 호출, 총 147,101자로 실사용 시 이 물량 전체가 사용자 API 요금이나 구독 한도에서 차감됩니다.

전송 본문 안에는 도구의 입력 인자와 실행 출력 원문이 그대로 담깁니다. 실제 캡처된 관찰자 프롬프트 일부는 다음과 같습니다.

*실행 결과*

```
<observed_from_primary_session>
  <what_happened>Read</what_happened>
  <occurred_at>2026-12-04T10:21:03.876Z</occurred_at>
  <working_directory>~/Desktop/Dev/OSS/work/claude-mem/proj/todo-web</working_directory>
  <parameters>"{\"file_path\":\"src/api/client.ts\"}"</parameters>
  <outcome>"{\"type\":\"text\",\"file\":{\"filePath\":\"src/api/client.ts\",\"content\":\"export async function login(…
```

열람한 소스 파일 내용과 로컬 작업 디렉터리 절대 경로가 여과 없이 포함되므로 관찰자 제공자 선택이 곧 사내 코드 외부 반출 경로를 결정합니다.

### 세 번째 세션 시작 시 주입된 801자 압축 색인과 작업 도구 변경 지시

선행 두 세션을 처리해 관찰 3건과 요약 2건을 적재한 뒤 세 번째 세션의 SessionStart 훅을 호출해 반환된 컨텍스트를 확인했습니다.

*실행 결과*

```
Access Claude-Mem Rules + Tools: ~/.claude-mem/RULES-AND-TOOLS.md

### Dec 4, 2026
1 7:23p ○ Login POST rejected with 422 because body is parsed as text/plain
2 " ● Added Content-Type application/json header to login fetch
S1 Fix the 422 returned when the login form is submitted (Dec 4 at 7:23 PM)
3 7:24p ◆ Added retryWithBackoff helper for flaky todo list fetch
S2 Make the todo list fetch survive intermittent 503 responses (Dec 4 at 7:24 PM)
**Investigated**: src/api/todos.ts and the failing network test

**Learned**: Only the idempotent GET is safe to retry; POST must not be repeated

**Completed**: Added src/api/retry.ts with retryWithBackoff and wrapped fetchTodos

**Next Steps**: Add a jitter option if the gateway keeps throttling

**Notes**: Scripted reply from the local mock observer
```

주입된 텍스트 총길이는 801자였습니다. 개별 관찰은 고유 번호와 한 줄 제목만 나열되고 가장 최근 세션 요약 1건만 본문이 펼쳐지며 세부 내역은 번호로 역조회하라는 안내가 붙어 공식 문서의 점진적 공개 설계와 일치했습니다. 다만 관찰 3건 기준 수치이며 기본 상한인 50건까지 누적되었을 때의 실제 길이는 별도로 측정하지 않았습니다.

주입문 첫 줄이 참조하라고 가리키는 `RULES-AND-TOOLS.md`는 워커가 데이터 폴더에 자동 생성하는 지침 문서입니다. 내부에는 메모리 조회법뿐 아니라 에이전트 기본 할 일 도구 대신 자체 `work_state_write` 도구를 쓰라는 작업 방식 강제 문구도 포함되어 있어 기존 에이전트 운용 규칙과 충돌할 수 있습니다.

세 번째 세션에서도 사용자 화면용 `systemMessage` 첫 줄의 30일 체험 홍보는 그대로 유지되었고 모델용 컨텍스트 내 홍보 문구만 첫 관찰 생성 이후 제거되었습니다.

### 21개 MCP 도구 스키마와 Chroma 활성 여부에 따른 한국어 검색 차이

검색 검증은 `plugin/scripts/mcp-server.cjs`를 stdio로 직접 띄워 JSON-RPC 요청을 보내 수행했습니다. 공식 README는 핵심 도구 3개만 강조하지만 실제 `tools/list` 응답에는 코드 탐색용 `smart_search`, 상태 기록용 `work_state_write`, 코퍼스 생성용 `build_corpus` 등 총 21개 도구가 등록되어 있었고 스키마 JSON 길이만 16,808자였습니다.

*실행 결과*

```
$ search({"query": "retry", "type": "feature", "limit": 5})
Found 1 result(s) matching "retry" (1 obs, 0 sessions, 0 prompts)

**src/api/retry.ts**
| ID | Time | T | Title | Read |
| #3 | 7:24 PM | ◆ | Added retryWithBackoff helper for flaky todo list fetch | ~121 |

$ get_observations({"ids": [2]})
#2 — Added Content-Type application/json header to login fetch (todo-web)
bugfix · 2026-12-04 10:21 UTC
…
- login() in src/api/client.ts now sends headers: { "Content-Type": "application/json" }
- After the change npm test -- login reports 4 passed
Files changed: src/api/client.ts
```

1차 `search` 호출은 번호와 제목 및 예상 열람 토큰만 반환하고 `get_observations`가 지정한 번호의 전문을 가져오며 `timeline`이 전후 프롬프트와 관찰 맥락을 시간순으로 묶어 줍니다. `save_memory`를 통한 한국어 수동 메모 저장과 제목 일치 조회도 정상 동작했으며 전체 응답 지연은 2~75ms 수준이었습니다.

표현을 바꾼 한국어 질의 검색은 Chroma 벡터 엔진 활성화 여부에 따라 결과가 갈렸습니다.

| 검색 질의 | Chroma 비활성, FTS5 단독 | Chroma 활성 |
| --- | --- | --- |
| 422 login | 관찰 2건 반환 | 관찰 3건 전체 반환, 로그인 항목 최상단 |
| 요청이 실패할 때 다시 시도 | 0건 | 관찰 3건 전체 반환, 재시도 항목 최상단 |
| 서버가 본문 형식을 잘못 읽는 문제 | 미측정 | 관찰 3건 전체 반환, 로그인 항목 최상단 |

관찰 본문이 영문으로 적재된 상태에서는 단어 일치 기반인 FTS5만으로 한국어 자연어 질의를 찾을 수 없습니다. Chroma 활성화 시에는 의미상 부합하는 관찰이 1순위로 정렬되었으나 전체 모집단이 3건뿐이어서 대규모 적재 시의 정밀도까지는 단정할 수 없습니다. 문서에 안내된 한국어 관찰 작성 모드인 `code--ko`는 별도로 시험하지 않았습니다.

대신 Chroma를 켜면 디스크 점유량이 크게 늘어납니다. 최초 기동 16초 동안 가짜 HOME 내부에 uv 패키지 캐시 825MB, 임베딩 모델이 포함된 Chroma 캐시 167MB, Python 3.13 런타임 70MB가 새로 생성되었습니다.

### 기본 비활성 상태인 비밀값 마스킹과 기본 활성 상태인 private 태그

비밀값 노출 여부를 확인하기 위해 첫 합성 세션에 가짜 결제 비밀키 `sk-live-FAKE…`가 출력되는 `cat .env.local` 도구 호출을 포함시켰습니다. 초기 기본 설정에서는 해당 키 문자열이 관찰자 전송 페이로드와 로컬 SQLite의 `tool_uses` 테이블 양쪽에 평문 그대로 기록되었고 MCP 조회로도 그대로 재출력되었습니다.

*실행 결과*

```
$ get_tool_uses({"ids": [3]})
Tool #3 — Bash
Input:
command: cat .env.local
Response:
stdout: VITE_API_BASE=/api
PAYMENT_API_KEY=sk-live-FAKE1234567890abcdefSYNTHETIC
```

원인은 민감정보 마스킹 옵션인 `CLAUDE_MEM_REDACT_ENABLED`의 기본값이 `false`이기 때문입니다. 이를 `true`로 변경해 재주입하자 결제 키는 전송 본문과 DB 모두에서 `<redacted type='openai_key'/>`로 치환되었습니다. 다만 함께 넣은 임의 형식의 모의 GitHub 토큰 `ghp_FAKE…`는 마스킹되지 않고 남았는데 정규식 길이 및 패턴 규격 차이 때문으로 보이며 패턴 매칭 특성상 모든 비밀값 차단을 보장하지는 못합니다.

반면 사용자 프롬프트 일부를 `<private>` 태그로 감싸는 부분 제외 기능은 기본 설정에서도 정확히 작동해 태그 내부 문자열은 로컬 DB와 관찰자 전송 기록 어디에도 남지 않았습니다.

### 사전 검토에서 포착한 세 가지 쟁점의 소스 코드 대조

**익명 분석 수집은 코드상으로도 기본 켜짐입니다.** `src/services/telemetry/consent.ts`의 우선순위는 `DO_NOT_TRACK`, `CLAUDE_MEM_TELEMETRY` 환경변수, `telemetry.json` 설정값 순이며 모두 없을 때 기본 on으로 결정됩니다. 전송 대상은 PostHog 서버인 `us.i.posthog.com`이고 대략적 접속 지역 파악을 위해 `disableGeoip: false`가 지정되어 있으며 마스킹된 에러 스택 전송은 `CLAUDE_MEM_TELEMETRY_ERRORS=0`으로 별도 분리되어 있습니다.

수집 엔드포인트를 로컬 수신 서버로 우회시켜 실제 송신 페이로드를 확인한 결과 워커 기동 직후 `worker_started` 이벤트 1건이 포착되었습니다.

*실행 결과*

```
"event": "worker_started",
"properties": { "version": "17.2.2", "os": "darwin", "os_version": "25.6.0", "arch": "arm64",
  "runtime": "bun", "locale": "en-US", "provider": "openai-compatible", "mode": "code", "ide": "claude",
  "db_observation_count": 4, "db_summary_count": 2, "db_session_count": 4, "db_project_count": 1,
  "obs_count_7d": 4, "db_size_mb": 0.8, "process_rss_mb": 70, … },
"distinct_id": "<설치마다 만드는 UUID>"
```

해당 이벤트에는 설치 고유 UUID, 플러그인 버전, OS, 관찰자 제공자 종류, 누적 관찰 건수만 담겼고 프롬프트나 파일 경로, 프로젝트명은 포함되지 않았습니다. 단 코드 내 정의된 나머지 이벤트 유형들의 세부 필드까지는 전수 캡처하지 않았으며 비활성화는 `DO_NOT_TRACK=1`, `CLAUDE_MEM_TELEMETRY=0`, `npx claude-mem telemetry disable` 세 가지 방법을 지원합니다.

**통합 설치기의 계정 및 결제 유도 흐름은 `src/npx-cli/commands/install.ts`에서 확인했습니다.** 직접 실행 대신 코드를 분석한 결과 옵션 없이 대화형 터미널에서 실행하면 가장 먼저 업무용 이메일 입력을 요청하며 입력 시 `cmem.ai/api/waitlist`로 전송하고 Enter로 건너뛸 수 있습니다. 이어 표시되는 관찰자 선택 프롬프트에는 유료 호스팅인 CMEM Pro와 사용자 Anthropic 구독 두 가지가 제시되는데 `initialValues: ['cmem']`으로 CMEM Pro가 기본 선택되어 있어 그대로 진행하면 브라우저 로그인 및 결제 수단 등록 기반 30일 체험 페이지로 연결됩니다.

반면 `--provider claude`나 `--provider host` 플래그를 명시하거나 비대화형 셸에서 실행하면 외부 계정 생성 없이 넘어갑니다. 특이하게도 자체 API 키를 쓰는 `--provider gemini`, `openrouter`, `codex` 선택 시에는 `providerNeedsAccount` 조건이 참이 되어 계정 로그인을 요구하며 로그인 개시 요청에는 호스트 기기명과 최근 28일간의 일별 관찰 수 및 토큰 합계가 함께 전송됩니다.

설치기 내부의 시스템 변경 동작도 적지 않습니다. 호스트에 Bun이나 uv가 없으면 `curl -fsSL https://bun.sh/install | bash`와 `curl -LsSf https://astral.sh/uv/install.sh | sh` 원격 스크립트를 즉시 실행하고 `~/.local/bin` 경로를 `.zshrc`나 `.bashrc`에 자동 추가합니다. README 최상단 Quick Start 절에는 AI 에이전트가 읽고 스스로 설치를 수행하도록 유도하는 안내 문단이 들어 있어 에이전트에 저장소 열람을 시킬 때 임의 실행되지 않도록 주의해야 합니다.

**제3자 암호화폐 토큰 소개 절 역시 영문 및 한국어 README 말미에 실제로 수록되어 있습니다.** What About CMEM 절에서 커뮤니티가 발행한 토큰을 제작자가 공식 채택했다는 배경과 Base 체인 컨트랙트 주소를 안내하며 `docs/i18n/README.ko.md`에도 동일하게 번역되어 있습니다. 플러그인 내부에는 솔라나 밈코인 모니터링 및 매매 신호 분석용인 `plugin/modes/meme-tokens.json` 모드 파일도 들어 있으나 기본 모드가 `code`여서 별도 활성화 전에는 작동하지 않으며 현재 버전의 컨텍스트 주입문에는 과거 CHANGELOG에 기록되었던 `$CMEM` 문구가 제거된 상태입니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 새 세션 시작 시 번호와 제목 위주의 가벼운 색인만 먼저 넣고 필요한 항목만 MCP로 상세 조회하는 점진적 공개 구조가 801자 실측치로 깔끔하게 확인되었습니다.
- 개별 훅 호출이 합성 이벤트 기준 114~428ms 안에 가볍게 끝났고 관찰자 모델 미연결 상태에서도 종료 코드 0을 반환해 호스트 세션을 블로킹하지 않았습니다.
- 프롬프트 내 `<private>` 태그 배제가 기본 동작하며 워커 서버가 `127.0.0.1` 루프백 전용 바인딩과 교차 출처 403 차단, `/api/settings` 비밀키 `****` 마스킹을 갖추고 있습니다.
- 관찰자 제공자를 임의의 OpenAI 호환 엔드포인트로 지정할 수 있어 사내나 로컬 추론 서버로 전환할 여지가 열려 있습니다, 실모델 연결은 미수행.

### 아쉬운 점과 한계

- 관찰자 모델 호출 없이는 요약 메모리가 전혀 생성되지 않으며 매 도구 실행마다 누적 컨텍스트를 포함한 LLM 호출 비용이 추가로 발생합니다.
- 익명 분석 on, 자동 업데이트 on, 체험 홍보 배너 on, 비밀값 마스킹 off 등 초기 기본값이 사용자 보안과 통제권보다 서비스 확산에 맞춰져 있습니다.
- 노출되는 MCP 도구가 README 설명인 3개와 달리 총 21개, 스키마 길이 16,808자에 달해 기본 컨텍스트 점유량이 적지 않습니다.
- 한국어 의미 검색을 위해 Chroma를 켜면 약 1GB 규모의 Python 및 모델 캐시가 추가로 설치됩니다.
- 단순 메모리를 넘어 작업 관리, 리뷰, 클라우드 동기화, 스킬 30종, README 기준 지원 에이전트 15종, 설정 키 271개까지 비대하게 결합되어 있어 파악과 통제 부담이 큽니다.

> **주의: 설치 전 반드시 점검할 자동 업데이트와 비밀값 평문 전송 기본값**
>
> 소스 코드로 확인한 초기 설정 기준입니다. 익명 분석과 함께 `CLAUDE_MEM_AUTO_UPDATE`가 기본 `true`로 켜져 있어 워커가 매일 GitHub의 `releases/promoted-release.json`을 조회해 자체 업데이트를 수행하며 이 과정에서 Claude Code 기본 마켓플레이스 업데이트를 비활성화합니다. `CLAUDE_MEM_REDACT_ENABLED`는 기본 `false`여서 도구 출력에 찍힌 비밀키가 관찰자 모델과 로컬 DB로 그대로 넘어갑니다. 미디어 캡처 보관 `CLAUDE_MEM_MEDIA_CAPTURE_ENABLED`, 산출물 복사 `CLAUDE_MEM_DELIVERABLES_ENABLED`, 32KB 초과 파일 통열람을 차단할 수 있는 `CLAUDE_MEM_FILE_READ_GATE_ENABLED` 역시 모두 기본 켜짐이며 첫 기동 시 고유 기기 ID가 `settings.json`에 기록됩니다.

## 실무 활용 시나리오와 대안 비교

### 민감 정보가 없는 개인 토이 프로젝트의 세션 간 맥락 유지, 아이디어

합성 이벤트 검증 범위에서는 직전 수정 내역과 후속 할 일이 차기 세션 서두에 간결히 주입되었습니다. 외부 유출 우려가 없는 개인 프로젝트에서 분석과 자동 업데이트를 끄고 자체 구독 범위 내로 운용한다면 활용 가치가 있으며 실에이전트 장기 연결은 시험하지 않았습니다.

### 레거시 화면 현대화 과정의 도메인 규칙 및 예외 발견 축적, 아이디어

구형 화면과 신규 화면을 대조하며 찾아낸 공백 처리 예외 같은 지식을 discovery 및 decision 관찰 유형으로 자동 분류해 쌓는 구상입니다. 단 업무 소스와 데이터가 관찰자 모델로 전송되므로 사내 허용 엔드포인트 지정과 마스킹 활성화가 반드시 선행되어야 합니다.

### 로컬 모의 서버를 활용한 에이전트 외부 전송 페이로드 사전 감사, 직접 확인

OpenAI 호환 엔드포인트를 로컬 로깅 서버로 돌리면 플러그인이 외부 모델에 넘기는 시스템 프롬프트와 코드 원문 범위를 전수 확인할 수 있습니다. 조직 도입 검토 시 샘플 세션 하나를 흘려 보내 유출 범위를 실측하는 절차로 유용합니다.

### 단순 과거 세션 검색만 필요할 때의 경량 대안 선택, 아이디어

요약 자동 주입 없이 과거 작업 내역만 사후 조회하려면 상주 서버와 LLM 호출이 전혀 없는 agentsview나 원문 적재형 agentmemory가 훨씬 단순하고 투명합니다.

## 검토 결론과 최소 통제 설치 절차

기술적 파이프라인만 놓고 보면 801자 압축 색인 주입과 경량 비동기 훅 처리 등 설계 의도대로 매끄럽게 작동하는 도구입니다. 그러나 기본 켜짐 상태인 분석과 자동 업데이트, 반복 노출되는 유료 플랜 홍보, 유료 옵션을 기본 선택한 설치기, 암호화폐 소개 절까지 상업적 유도 장치가 과도하게 얽혀 있습니다.

따라서 개인 장비의 비민감 프로젝트에서 계정 연동 없이 설치하고 핵심 기본값 세 가지를 즉시 변경해 쓰는 조건부 용도로만 권하며 업무용 장비 도입 시에는 관찰자 전송 경로와 자동 업데이트 차단을 조직 보안 기준과 먼저 맞춰야 합니다. 아래 명령은 코드 및 문서 대조로 확인한 비계정 설치 예시이며 직접 실행하지는 않았습니다.

```
# 계정 없이, 내 Anthropic 요금제로 (설치기는 Bun·uv 설치, 셸 설정 수정, 훅 등록을 해요)
DO_NOT_TRACK=1 CLAUDE_MEM_ONLINE_OPTIN=false npx claude-mem install --provider claude
npx claude-mem telemetry disable

# ~/.claude-mem/settings.json 에서 바꿀 것
"CLAUDE_MEM_AUTO_UPDATE": "false",
"CLAUDE_MEM_REDACT_ENABLED": "true"
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS Darwin 25.6.0 arm64, Node 22.23.3, 작업 폴더 로컬 Bun 1.4.5 릴리스 바이너리, uv 0.11.32 |
| 설치 및 초기 실행 시간 | 통합 설치기 미실행. 저장소 내 `plugin/` 빌드본을 복사해 워커 수동 기동, Chroma 최초 준비 소요 시간 16초 1회 기준 |
| 라이선스 및 스타 | Apache-2.0, 스타 121,691개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-mem` (123MB) |
| 폴더 밖에 남은 것 | 없음. 가짜 HOME인 `work/claude-mem/home` 내부에만 총 1.1GB 생성: uv 캐시 825MB, Chroma 캐시 167MB, Python 70MB, DB 데이터 2.2MB 및 별도 Bun 바이너리 123MB |
| 사용 포트 | 127.0.0.1 루프백 전용 37877 워커 및 37878 모의 관찰자 겸 분석 수신 서버이며 검증 종료 후 프로세스 정리 완료 |
| 미실행 범위 | `npx claude-mem install` 통합 설치기, 실제 에이전트 직접 연결, 로그인 기반 실관찰자 모델 호출, 계정 필수 기능인 CMEM Pro와 Cloud Sync 및 TeamBrain, `/learn-codebase`, 한국어 출력 모드 |

```
git clone --depth 1 https://github.com/thedotmack/claude-mem repos/claude-mem   # 1b4532d, 2026-12-03
cp -R repos/claude-mem/plugin work/claude-mem/plugin
env -i HOME=$W/home PATH=… CLAUDE_MEM_DATA_DIR=$W/home/.claude-mem CLAUDE_MEM_WORKER_PORT=37877 \
  CLAUDE_MEM_WORKER_HOST=127.0.0.1 DO_NOT_TRACK=1 CLAUDE_MEM_TELEMETRY=0 \
  bun plugin/scripts/worker-service.cjs start
python3 scripts/mock_llm.py 37878 logs/mock-llm-requests.jsonl      # 대역 관찰자
python3 scripts/feed.py scripts/session-a.json <session-id>         # 합성 훅 이벤트 (a, b, c, d)
python3 scripts/mcp_call.py scripts/calls1.json                     # MCP stdio 호출
bun plugin/scripts/worker-service.cjs stop
```

텔레메트리 페이로드 검증은 `CLAUDE_MEM_TELEMETRY=1 CLAUDE_MEM_TELEMETRY_HOST=http://127.0.0.1:37878` 환경변수로 수신 주소를 로컬 모의 서버로 우회해 수행했으며 외부 PostHog 서버로는 단 한 건도 전송하지 않았습니다.
