---
name: 2026-12-08-supermemory
description: "원문 글: supermemory, 셀프 호스팅 메모리 서버의 오프라인 범위와 모델 의존성 검증. 문서와 대화를 입력하면 LLM 에이전트가 단문 기억으로 분해하고 버전과 갱신 관계까지 연결하는 메모리 API입니다. 단일 바이너리로 동일한 API를 로컬 맥에 띄워 검증했습니다."
metadata:
  type: "article"
  title: "supermemory, 셀프 호스팅 메모리 서버의 오프라인 범위와 모델 의존성 검증"
  date: "2026-12-08"
  repo: "supermemoryai/supermemory"
  tags: ["AI", "에이전트 메모리", "셀프호스팅", "로컬 LLM", "개인정보"]
  reading_minutes: 20
  byline: "github.com/supermemoryai/supermemory 읽는 데 20분 supermemory-server 0.0.9, 클론 f808c98"
  human_page: "../../site/2026-12-08-supermemory.html"
---

# supermemory, 셀프 호스팅 메모리 서버의 오프라인 범위와 모델 의존성 검증

문서와 대화를 입력하면 LLM 에이전트가 단문 기억으로 분해하고 버전과 갱신 관계까지 연결하는 메모리 API입니다. 단일 바이너리로 동일한 API를 로컬 맥에 띄워 검증했습니다.

## 요약

문서와 대화를 입력하면 LLM 에이전트가 단문 기억으로 분해하고 버전과 갱신 관계까지 연결하는 메모리 API입니다. 단일 바이너리로 동일한 v5 API를 로컬 맥에 셀프 호스팅할 수 있습니다.

**판정: 상위 LLM과 다국어 임베딩 구성을 전제로 조건부 권장** 외부 네트워크를 차단한 상태에서도 Ollama만으로 텍스트 기억 저장과 검색이 빠르게 동작했습니다. 다만 버전 갱신과 관계 연결, 중복 제거 품질이 연결한 LLM 성능에 좌우되어 8B 로컬 모델에서는 제대로 작동하지 않았고 서버 소스는 비공개입니다. 로컬 바이너리는 직접 구동해 검증했고 클라우드와 MCP는 문서 및 코드로만 확인했습니다.

### 문서 적재부터 기억 추출 및 검색까지의 흐름

1. **문서 적재**: `POST /ns/{ns}/document` 호출 시 12~40ms 만에 `queued` 상태를 반환합니다
2. **원문 조각 색인**: 약 1초 뒤 `done`으로 바뀌며 이 시점부터 원문 청크 검색이 가능합니다
3. **백그라운드 기억 추출**: 1분 주기 크론이 LLM에 도구 7종을 부여해 기억을 생성하고 관계를 연결합니다
4. **하이브리드 조회**: hybrid 검색은 기억과 청크를 결합해 반환하고 프로필은 LLM 호출 없이 즉시 집계합니다

### 단일 비공개 바이너리로 구동되는 로컬 셀프 호스팅 서버

이전 기억 벤치마크 비교에서 supermemory는 자체 발표한 3개 벤치마크 1위 성적과 외부 측정치가 엇갈렸던 도구입니다. 전체 벤치마크 재측정 대신 단일 바이너리와 Ollama만으로 완전 오프라인 구동이 가능하다는 설명을 검증하기 위해 클라우드 가입 없이 로컬 서버 0.0.9를 띄우고 mem0 검증 때 쓴 대화와 질의 세트를 그대로 대조했습니다.

먼저 확인할 제약은 라이선스 범위입니다. GitHub 저장소는 MIT 라이선스이나 웹 앱, MCP 워커, SDK 래퍼, 스킬, 문서만 담고 있으며 실제 기억 추출 및 검색 서버는 릴리스의 270MB 단일 바이너리로만 배포되고 매니페스트에 소스 비공개 및 무료 한도 문서 1만 건이 명시되어 있습니다.

*[그림] 0.0.9 바이너리 실행 로그와 저장소 코드를 대조해 정리한 내부 아키텍처입니다. 주황 테두리는 외부 통신이 발생할 수 있는 경로입니다.*

### 청크 색인은 1초 이내, 기억 생성은 1분 주기 크론에서 비동기 처리

초기 기동은 3.0초, 재기동은 1.8초 만에 완료되었습니다. 데이터 폴더 내부에 Rivet 워크플로 엔진과 WASM 기반 Postgres인 PGlite가 풀리며 전체 DB는 단일 암호화 스냅숏 파일로 유지됩니다. 문서를 입력하면 약 1초 만에 `done` 상태가 되지만 이는 원문 청크 색인 완료일 뿐이며 실제 기억 문장은 1분마다 도는 크론 작업이 문서를 가져간 뒤에야 생성됩니다.

프록시로 확인한 기억 에이전트 프롬프트는 기억을 최대한 많이 추출하라는 지시로 시작하며 API 입력 문서에 기준 날짜가 없는데도 예시 문장 3개가 모두 2023년으로 적혀 있었습니다. 로컬 `qwen3:8b` 연결 시 문서당 3~7회 호출이 발생해 대화 8건 처리에 약 10분(총 26회 호출, 입력 약 7.8만 토큰)이 걸렸으며 단일 호출로 끝나는 mem0와 총 토큰은 비슷하나 소요 시간은 훨씬 길었습니다.

*[그림] 로컬 맥에서 측정한 0.0.9 단계별 응답 및 처리 시간입니다. 기억 추출 시간은 qwen3:8b 기준입니다.*

*[그림] 127.0.0.1 로컬 서버가 제공하는 웹 콘솔의 Memory 탭 화면입니다.*

### 로컬 qwen3:8b 모델의 한계: 요일 오기재, 중복 생성, 버전 갱신 실패

`qwen3:8b` 구성에서는 수치와 에러 코드 문자열은 정확히 보존되었으나 매주 화요일 코드 리뷰가 월요일로 바뀌고 연도 없는 마감일에 프롬프트 예시인 2023년이 붙었습니다. 동일 대화를 재입력하자 중복 기억 11개가 새로 쌓였고 단순 인사 대화에서도 기억 10개가 추출되었습니다.

핵심 차별점인 버전 관리도 작동하지 않았습니다. 패키지 매니저를 pnpm에서 bun으로 바꿨다는 후속 대화 뒤에도 기존 pnpm 사용 기억이 최신 상태로 남았고 `updates` 관계는 단 한 건도 생성되지 않았으며 대화 속 가짜 API 키가 그대로 사용자 프로필에 노출되었습니다.

*[그림] qwen3:8b로 추출된 기억 목록입니다. 전 항목이 V1 CURRENT에 머물고 마감 연도가 2023년으로 잘못 기록되었습니다.*

### 추출 모델만 Haiku로 교체하자 정상 작동한 중복 제거와 버전 갱신

원인을 분리하기 위해 서버는 그대로 두고 추출 LLM만 Haiku로 교체하자 요일이 정확히 기록되었고 동일 대화 재입력 시 중복 생성이 0건으로 줄었습니다. bun 전환 기억에 `updates` 관계가 연결되면서 기존 pnpm 기억이 `isLatest: false`로 강등되었고 API 키 원문 대신 `.env.local` 보관 위치만 요약해 남겼습니다.

4개 병렬 프록시 처리로 전체 추출 시간도 3분(28회 호출)으로 단축되었습니다. 다만 한국어 대화가 영문 기억 문장으로 번역 저장되는 현상은 Haiku에서도 동일했습니다.

*[그림] 동일 대화 8건을 구성별로 1회씩 입력한 품질 비교입니다. mem0 열은 이전 분석 기록입니다.*

### 한국어 검색 정확도를 보완하는 원문 청크 결합과 bge-m3 임베딩

mem0 검증과 동일한 한영 질의 14건을 실행한 결과, 추출된 기억이 영문이어서 한국어 질의와 직접 매칭이 약한 대신 hybrid 검색이 한국어 원문 청크를 상위에 함께 올려 정답을 보완했습니다. 내장 기본 임베딩은 영문 전용이어서 한국어 1위 적중이 7건 중 2건에 그쳤으나 다국어 모델인 `bge-m3`로 교체하자 5~6건이 1위, 7건 전부가 3위 안에 들어왔습니다.

조회 지연 시간은 내장 임베딩 기준 11~31ms, Ollama 임베딩 경유 시 108~177ms였고 LLM을 거치지 않는 프로필 조회는 7~17ms였습니다(기억 40~50개 소규모 기준).

*[그림] 동일 질의 14건의 구성별 검색 적중률 비교입니다.*

### 네트워크 차단 샌드박스 검증과 오프라인 구동의 전제 조건

macOS `sandbox-exec`로 로컬호스트 외 모든 외부 통신을 차단한 상태에서도 문서 저장, 청크 색인, 기억 추출, 검색, 프로필 조회 전 과정이 Ollama만으로 정상 작동했습니다. 단, 내장 기본 임베딩 모델을 사전 다운로드 없이 처음 오프라인 기동하면 모델 수신 실패로 문서가 대기열에 멈추고 검색이 500 오류를 냅니다.

기본 설정에서 PostHog 텔레메트리가 켜져 있어 기동 직후 외부 전송을 시도하며, URL 수집은 Firecrawl 키, PDF 처리는 Gemini 키가 필수이고 MCP 서버와 외부 커넥터는 로컬 바이너리에 포함되어 있지 않습니다.

*[그림] 로컬 서버 초기 안내 화면입니다. 외부 API 의존 기능들이 화면에 명시되어 있습니다.*

### SDK의 baseUrl 대소문자 함정과 클라우드 전용 MCP 구조

Haiku에 로컬 서버 연동 코드 작성을 스킬 유무로 나눠 지시한 결과 스킬 미적용 시 폐기 예정인 구형 `containerTag` API를 썼고 스킬 적용 시 최신 v5 메서드를 정확히 사용했습니다. 그러나 두 경우 모두 서버 주소 옵션명을 `baseUrl` 대신 대문자 `baseURL`로 잘못 적어 오류 메시지 없이 기본 클라우드 주소로 요청이 전송되었습니다.

Claude Code 플러그인의 민감 정보 마스킹 함수를 별도 검증한 결과 정형화된 `sk-` 키와 Bearer 토큰은 가렸으나 자연어 문장으로 적힌 비밀번호는 그대로 통과시켰습니다.

저장소 내 MCP 서버 코드는 클라우드 API 전용 Cloudflare Worker여서 로컬 서버 `/mcp` 경로 호출 시 404가 반환되며 로컬 서버 연동은 REST API나 SDK를 직접 호출해야 합니다.

```
"baseURL" -> https://api.supermemory.ai/ns/user_1/profile
"baseUrl" -> http://localhost:6767/ns/user_1/profile
```

### 검증 결과

**된 것**

- 단일 바이너리로 클라우드와 동일한 v5 API 서버가 2~3초 만에 기동됩니다
- 외부 인터넷을 완전히 차단하고 Ollama만으로 텍스트 기억 생성과 검색이 동작합니다
- 적재와 기억 추출이 분리되어 원문 청크는 입력 후 약 1초 만에 검색됩니다
- Haiku급 LLM을 연결하면 중복 기억을 걸러내고 변경된 사실에 `updates` 이력을 남깁니다

**안 된 것과 아쉬운 점**

- 코어 서버 소스가 비공개이며 무료 라이선스 한도가 문서 1만 개로 제한됩니다
- `qwen3:8b` 연결 시 중복 기억 누적, 요일 및 연도 오류, 관계 연결 누락이 발생했습니다
- 기본 내장 임베딩이 영문 전용이어서 한국어 처리 시 별도 다국어 모델을 연결해야 합니다
- PostHog 텔레메트리가 기본 켜짐이며 URL 및 PDF 파싱은 외부 상용 API 키를 요구합니다

### 적합한 상황

**적합한 경우**

- 외부로 텍스트를 내보내지 않고 사용자별 기억과 변경 이력을 관리해야 하며 충분한 성능의 LLM을 연결할 수 있는 환경
- 즉각적인 원문 청크 검색과 비동기 기억 정제를 한 API로 묶어 쓰려는 애플리케이션

**맞지 않는 경우**

- 메모리 서버 내부 코드까지 직접 감사하고 수정해야 하는 팀, 오픈소스인 mem0나 Hindsight가 적합
- 코딩 에이전트 전용 로컬 세션 기억이 필요한 경우, agentmemory 같은 경량 도구가 적합

### 활용 시나리오

- **서비스 챗봇에 사용자별 장기 기억과 프로필을 붙일 때** [일부 확인]: 사용자별 namespace로 격리하고 응답 전 10ms 내외의 프로필 조회와 검색을 조합할 수 있습니다. 단, 신규 기억 반영에는 수 분의 지연이 발생합니다.
- **외부 반출이 금지된 텍스트 데이터로 메모리 API를 시험할 때** [직접 확인]: 네트워크 차단 샌드박스에서 Ollama만으로 전체 기억 파이프라인이 도는 것을 확인했습니다. 사전에 임베딩 모델을 준비하고 텔레메트리를 꺼야 합니다.
- **LLM 기억 추출 없이 빠른 원문 청크 검색만 필요할 때** [직접 확인]: 문서 입력 시 `taskType: "superrag"`를 지정하면 LLM 호출 없이 청크만 색인해 1초 만에 검색됩니다. 대용량 문서 부하는 별도 검증이 필요합니다.
- **로컬에서 프로토타입 검증 후 호스팅 클라우드로 전환할 때** [아이디어]: 동일한 v5 API 규격이라 SDK의 `baseUrl`만 교체해 이전할 수 있습니다. 요청 주소 전환까지만 확인했으며 실제 클라우드 계정은 연결하지 않았습니다.

### 설치 전 확인 사항

- [높음] 소형 LLM 연결 시 대화에 포함된 API 키 원문이 기억과 사용자 프로필로 추출되어 매 프롬프트에 재주입될 수 있으므로 입력 전 직접 마스킹해야 합니다.
- [중간] JavaScript SDK 초기화 시 옵션명을 `baseURL`로 잘못 적으면 경고 없이 상용 `api.supermemory.ai`로 전송되므로 정확한 소문자 `baseUrl`을 확인해야 합니다.
- [중간] PostHog 텔레메트리가 기본 활성화되어 있으므로 기동 시 `SUPERMEMORY_DISABLE_TELEMETRY=1` 환경 변수를 반드시 지정해야 합니다.
- [중간] 공식 `install.sh` 스크립트는 현재 셸 환경에 존재하는 OpenAI, Anthropic, Gemini API 키를 확인 없이 `~/.supermemory/env` 파일에 평문으로 복사합니다(정적 코드 확인).

### 시작 명령

macOS arm64 기준 실행 예시입니다. 텔레메트리와 업데이트 확인을 끄고 로컬 Ollama의 LLM 및 다국어 임베딩 모델을 연결합니다.

```
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'
chmod +x supermemory-server-darwin-arm64
SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11434/v1 OPENAI_API_KEY=ollama OPENAI_MODEL=qwen3:8b \
SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible SUPERMEMORY_EMBEDDING_BASE_URL=http://127.0.0.1:11434/v1 \
SUPERMEMORY_EMBEDDING_API_KEY=ollama SUPERMEMORY_EMBEDDING_MODEL=bge-m3 SUPERMEMORY_EMBEDDING_DIMENSIONS=1024 \
./supermemory-server-darwin-arm64
```

## 세 줄 요약

- supermemory는 입력된 텍스트를 LLM 에이전트가 단문 기억으로 쪼개 버전과 `updates` 관계를 기록하고 하이브리드 검색과 사용자 프로필로 반환하는 메모리 API입니다. 셀프 호스팅 배포판인 `supermemory-server` 0.0.9는 270MB 단일 바이너리로 클라우드와 동일한 v5 API를 구동하나 서버 소스 코드는 비공개이며 문서 1만 건까지 무료입니다.
- 외부 네트워크를 차단한 샌드박스에서 로컬 Ollama의 `qwen3:8b`와 `bge-m3`를 연결하자 문서 저장, 검색, 기억 생성이 모두 오프라인으로 동작했습니다. 다만 기본 임베딩 초기 다운로드와 URL 및 PDF 처리는 외부 연결이 필수이고 텔레메트리가 기본 활성화되어 있으며 MCP와 커넥터는 로컬 배포판에 없습니다.
- 동일한 대화 8건을 입력해 검증한 결과 `qwen3:8b`는 화요일을 월요일로 잘못 적고 연도를 2023년으로 임의 추정했으며 중복 입력 시 기억 11개를 새로 생성했습니다. 추출 LLM만 Haiku로 교체하자 세 문제가 모두 해결되어 기억 품질이 전적으로 연결 모델 체급에 좌우됨을 확인했고 한국어 검색에는 다국어 임베딩 교체가 필수였습니다.

앞서 대화에서 사실만 추출하는 mem0, 세계와 경험 및 의견을 분리하는 Hindsight, 에이전트 자기 편집 구조인 Letta 등 여러 메모리 도구를 분석했습니다. 벤치마크 비교 당시 supermemory는 자체 발표한 LongMemEval, LoCoMo, ConvoMem 3관왕 수치와 외부 Hindsight 측의 재측정치(LongMemEval 81.6%)가 엇갈렸고 티어 리스트에서도 미검증 후보로 남아 있었습니다.

이번 검증의 초점은 공식 README가 내세운 로컬 오프라인 구동 설명입니다. 단일 바이너리와 로컬 Ollama만으로 인터넷 연결 없이 동작한다는 주장을 확인하기 위해 외부 API 키나 클라우드 가입 없이 바이너리를 직접 구동하고 기존 mem0 실험과 동일한 대화 및 질의 세트를 투입해 비교했습니다.

## 기억의 변경 이력을 버전과 관계 그래프로 남기는 API 구조

문서나 대화를 입력하면 두 갈래의 데이터가 생성됩니다. 첫째는 원문을 분할 임베딩한 청크(chunk)이고, 둘째는 LLM이 원문을 읽고 추출한 한 문장 단위의 기억(memory)입니다. 새로운 사실이 기존 기억을 대체하면 `updates`, 세부 내용을 보강하면 `extends`, 복수 기억에서 새 사실을 추론하면 `derives` 관계로 연결하며 대체된 이전 버전은 `isLatest: false`로 전환해 기존 값을 덮어쓰는 mem0와 달리 변경 이력을 그래프로 보존합니다.

조회 경로는 세 가지입니다. 기본 hybrid 검색은 추출된 기억과 원문 청크를 함께 반환하며 `searchMode` 인자로 한쪽만 선택할 수도 있습니다. 사용자 프로필 API는 장기 고정 정보(static)와 최근 동향(dynamic)을 한 번에 묶어 반환하며 README는 약 50ms 응답을 제시합니다. 데이터 격리는 `/ns/{namespace}/...` 경로 단위로 이루어지며 구형 v3 및 v4의 `containerTag` 방식은 문서상 2026년 12월 31일 종료됩니다.

저장소 공개 범위는 명확히 구분해 봐야 합니다. GitHub 저장소(스타 32,130개, 2026-12-08 기준)는 MIT 라이선스이지만 내부에는 프런트엔드 웹 앱, Cloudflare Worker 기반 MCP 서버, AI SDK 및 Mastra 래퍼, 그래프 UI 컴포넌트, 에이전트 스킬, 문서만 들어 있습니다. 정작 핵심인 메모리 서버 코어는 소스가 없으며 GitHub Release에 단일 바이너리로만 올라오고 동봉된 `manifest.json`에도 `"source": {"visibility": "private"}`로 명시되어 있습니다.

*[그림] 0.0.9 바이너리 실행 로그와 언팩된 내부 파일, 저장소 코드를 종합해 정리한 구성도입니다.*

## 격리 환경 구성과 3가지 모델 조합 실측

Apple M5 Pro 48GB macOS에서 데이터 디렉터리를 작업 폴더 내부로 지정하고 `env -i`와 가짜 HOME으로 격리했습니다. 텔레메트리와 자동 업데이트 확인을 끄고 127.0.0.1에만 바인딩했으며 로컬 LLM은 기존 Ollama에 설치된 `qwen3:8b`를 사용했습니다(README 권장 모델인 13GB 규모의 `gpt-oss:20b`는 별도 다운로드 생략). 입력 데이터는 mem0 분석에서 쓴 가상 프런트엔드 개발자 민지의 합성 대화이며 아래 세 가지 구성으로 각 1회씩 대조했습니다.

- 구성 A: `qwen3:8b` + 서버 내장 기본 영문 임베딩 `bge-base-en-v1.5`
- 구성 B: `qwen3:8b` + 로컬 Ollama 다국어 임베딩 `bge-m3`, 외부 인터넷 차단
- 구성 C: Claude Haiku + `bge-m3`, 외부 인터넷 차단(`claude -p`를 OpenAI 호환 API 형태로 감싼 로컬 프록시 경유)

### 설치 스크립트 정적 점검: 환경 변수 API 키의 평문 복사 주의

공식 안내는 `npx supermemory local` 또는 `curl -fsSL https://supermemory.ai/install | bash` 두 가지입니다. 배포 주소에서 내려받은 스크립트는 저장소의 333줄짜리 `install.sh`와 완전히 일치했습니다. GitHub Release의 `manifest.json`으로 sha256 해시를 검증한 뒤 바이너리를 `~/.supermemory/bin`에, 실행 래퍼를 `~/.local/bin`에 배치하며 sudo 권한 요구나 셸 초기화 파일 수정은 하지 않습니다.

주의할 동작은 기존 환경 변수 수집입니다. 설치를 실행한 셸에 `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `GEMINI_API_KEY`가 설정되어 있으면 사용자 확인 없이 0600 권한의 `~/.supermemory/env` 파일에 평문으로 복사해 기록하며, 세 키가 모두 없으면 프롬프트로 키 입력을 요구합니다(로컬 Ollama 선택지는 설치 마법사에 없어 수동 환경 변수 지정 필요).

따라서 설치 스크립트는 실행하지 않고 `gh release download`로 작업 폴더에 바이너리만 직접 받아 매니페스트 체크섬 일치를 검증했습니다.

*실행 결과*

```
supermemory-server-darwin-arm64: Mach-O 64-bit executable arm64
b908080270df6d2eb5712637cb833ebd4fc99a6ee15771d38a555084961332e8  (manifest와 같음)
Signature=adhoc
"source": { "visibility": "private", "commit": "e3abf004…" }
```

270,147,520바이트 바이너리 다운로드에 2분 50초가 소요되었으며 macOS 코드 서명은 Apple 개발자 인증서가 아닌 ad-hoc 서명 상태입니다.

### 3초 기동과 내부 언팩 구조: Rivet 엔진 및 PGlite 스냅숏

바이너리를 실행하면 지정한 데이터 폴더를 초기화하고 로컬호스트 요청에도 필수로 요구되는 전용 API 키를 발급합니다.

```
SUPERMEMORY_DATA_DIR=./data/run1 SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11436/v1 OPENAI_MODEL=qwen3:8b \
./supermemory-server-darwin-arm64
```

*실행 결과*

```
supermemory lite
Lite version is licensed upto 10k documents: read the license at git.new/memory

  + encrypted local storage  ready · 458ms
  + embeddings  local · Xenova/bge-base-en-v1.5 · 768d · 5ms
  + http server  listening on http://localhost:6767 · 2ms

  > supermemory ready
    workflow    rivet
    api key     sm_••••••••(가림)
    boot        3.0s

[ingest] memory limit 1.0 GB above baseline (1.7 GB) · 2 concurrent …
```

최초 기동에 3.0초, 재기동에 1.8초가 걸렸습니다. 초기 기동 중 데이터 디렉터리 내부에 127MB 규모의 Rivet 워크플로 엔진, 83MB ONNX 런타임, 13MB WASM Postgres인 PGlite를 풀어 놓습니다. Rivet 엔진이 127.0.0.1의 30301~30303 내부 포트를 추가로 열고 pgvector가 결합된 PGlite가 저장을 담당합니다. 전체 DB는 단일 암호화 스냅숏 파일로 유지하되 변경 중에는 10초 주기로 파일 전체를 덮어쓰며(4.2MB 기준 약 0.2초 소요), 유휴 상태 메모리 점유량은 약 1.7GB였습니다.

구성 A의 첫 문서 적재 시에는 Hugging Face에서 기본 임베딩 모델(106MB)을 내려받느라 137초가 걸렸고 해당 첫 문서가 약 7분간 `queued` 상태에서 진행되지 않는 현상이 한 차례 발생했습니다(디버그 로그 활성화 후 재기동 시 즉시 해소되어 일시적 교착으로만 기록).

### 문서 적재와 기억 추출의 비동기 분리: 1분 주기 dream 크론

문서 적재 요청 시 `dreaming` 필드로 기억 추출 시점을 지정하며 `instant`로 넘기면 즉시 처리 대기열에 등록됩니다.

```
POST /ns/minji/document
{"id": "c2_ko_work", "dreaming": "instant",
 "content": "user: 저희 팀은 금요일 오후에는 배포를 안 해요. 코드 리뷰는 매주 화요일 오전 10시에 …"}
```

적재 호출 자체는 12~40ms 만에 `queued`로 응답하고 약 1초 뒤 문서 상태가 `done`으로 바뀝니다. 그러나 이 `done` 상태는 원문 청크 색인 완료만 뜻할 뿐 추출된 기억 수는 아직 0개이며, 실제로는 1분마다 실행되는 내부 dream 크론이 대기 문서를 수거한 뒤에야 기억 에이전트가 가동됩니다.

*[그림] 로컬 맥 0.0.9 실측 지연 시간입니다(대화 8건 기준 1~3회 측정, 기억 추출 시간은 qwen3:8b 기준).*

기억 추출기는 총 7개의 도구를 가진 LLM 에이전트입니다. `searchMemories`로 기존 유사 기억을 조회하고 `CreateMemory`로 신규 기억을 생성하며 `linkMemories`와 `forgetMemory`로 관계를 잇거나 폐기합니다. 로컬 프록시로 캡처한 시스템 프롬프트 첫 줄은 기억할 가치가 있는 모든 원자적 사실을 뽑되 적은 것보다 많은 편이 낫다는 과잉 추출 성향의 지시였고, 날짜 추측을 금지하면서도 API 입력 문서 자체에 타임스탬프가 빠진 채 예시 문장 3개가 모두 2023년으로 적혀 있었습니다.

구성 A에서 문서 1건당 LLM이 3~7회 호출되어 건당 85~317초가 걸렸고, 대화 8건 전체 처리에 약 10분, 입력 77,927토큰 및 출력 22,531토큰 규모의 총 26회 호출이 소요되었습니다. `add` 1회당 약 9,000토큰 단일 호출로 끝나는 mem0와 비교하면 총 토큰 소모는 비슷하나 다회전 에이전트 구조 탓에 호출 횟수와 처리 시간은 훨씬 깁니다. 대신 적재 API 응답 자체는 비동기로 분리되어 클라이언트 블로킹이 없습니다.

*[그림] 127.0.0.1 내장 웹 콘솔의 Memory 탭입니다. 구성 A 대화 8건에 시험 문서 2건을 더한 총 10건 상태입니다.*

### 동일 대화 8건 투입 비교: qwen3:8b에서 멈춘 버전 갱신과 중복 제어

mem0 검증과 동일한 영문 대화 2건, 한국어 대화 4건에 더해 중복 처리 확인용 재입력 대화 1건, 기억 추출 없이 청크만 색인하는 `taskType: "superrag"` 단문 1건까지 총 8건을 넣었습니다. `250 kB`, `Chrome 120+`, `ERR_PNPM_OUTDATED_LOCKFILE`, 포트 번호 등 정형 식별자는 글자 그대로 정확히 추출되었습니다.

*실행 결과*

```
== c2_ko_work: memories=4
   - Code reviews occur every Monday at 10 AM.          ← 대화에는 "매주 화요일 오전 10시"
== c3_ko_decision: memories=5
   - Task deadline is 2023-12-18 with user and Joonho assigned as responsible parties.
== c4_ko_change: memories=8
   - user switched package manager from pnpm to bun
   - user prefers bun over pnpm for faster installation
   - (같은 두 문장이 세 번 더)
== c7_dup_of_c1: memories=11                             ← 같은 대화를 다시 넣은 것
```

반면 추론과 도구 조작 영역에서는 결함이 집중되었습니다. 화요일 정기 리뷰가 월요일로 둔갑했고 연도가 없는 12월 18일 마감일에는 시스템 프롬프트 예시 연도인 2023년이 붙었습니다(요일 오류는 mem0의 `qwen3:8b` 실험에서도 동일하게 발생). 더 치명적인 문제는 중복과 이력 갱신이었습니다. 동일 대화를 다른 ID로 재입력하자 중복 기억 11개가 그대로 추가되었고 잡담에서도 10개가 생성되었으며, pnpm에서 bun으로 전환했다는 대화 이후에도 pnpm 사용 기억이 최신으로 남은 채 `updates`, `extends`, `derives` 관계가 단 한 건도 연결되지 않았습니다.

*[그림] 구성 A의 추출 결과 화면입니다. 모든 항목이 V1 CURRENT에 머물러 있고 마감일 연도가 2023년으로 기록되어 있습니다.*

대화에 심어 둔 가짜 테스트 키 `sk-test-FAKE…` 원문이 그대로 기억 문장으로 만들어져 사용자 프로필에 편입되었습니다. 프로필 전체를 매 턴 시스템 프롬프트에 주입하는 챗봇 구조에서는 민감 키가 외부 모델로 반복 노출되는 셈이며, 임베딩만 `bge-m3`로 바꾼 구성 B에서도 잡담 추출 수(4건) 외에 월요일 오기재, 2023년 부착, 중복 9건, 키 원문 저장이 그대로 재현되었습니다.

### 추출 LLM만 Haiku로 교체한 구성 C: 관계 연결과 중복 제거 정상 작동

원인이 서버 엔진인지 소형 모델인지 분리하기 위해 구성 C에서 추출 LLM만 Claude Haiku로 교체해 동일 대화 8건을 넣었습니다.

*[그림] 구성별 각 1회 실행 품질 대조표입니다(mem0 수치는 이전 검증 기록 인용).*

교체 직후 동작이 완전히 달라졌습니다. 화요일이 정확히 유지되었고 동일 대화 재입력 시 기억 에이전트가 먼저 `searchMemories`로 기존 기억을 확인한 뒤 신규 생성을 건너뛰어 중복 추가가 0건이었습니다. 패키지 매니저 변경 대화에서도 설계 의도대로 버전 갱신이 이루어졌습니다.

*실행 결과*

```
GET /ns/minji/memories/<id>?include=related
"memory": "User switched their package manager from pnpm to bun.", "version": 2,
"parents": [{ "relation": "updates", "version": 1,
              "memory": "User uses pnpm as their package manager." }]

(첫 대화에서 나온 pnpm 기억)  "isLatest": false
```

가짜 API 키 역시 값 자체를 적지 않고 .env.local 파일의 VITE\_API\_KEY 변수에 보관되어 있다는 위치 사실만 안전하게 남겼으며 사용자 이름, 알레르기, 주력 스택, 거주지 4건이 고정(static) 프로필로 정확히 분류되었습니다. 다만 한국어 대화가 모두 영문 기억으로 번역 저장되는 현상(동료 이름 준호만 한글 유지)과 잡담에서 기억 2건이 생성된 점, 일부 대화에서 동일 문장을 v2로 중복 갱신하는 불필요한 호출은 남았습니다.

마감 연도를 2026년으로 맞힌 점은 래퍼로 쓴 `claude -p` 환경 컨텍스트에 현재 날짜가 포함되어 있었을 가능성이 높아 단순 우위로 비교할 수 없습니다. 전체 처리 시간은 병렬 4개 프록시 처리로 총 28회 호출, 건당 9~19초씩 걸려 마지막 문서 투입 후 3분 만에 끝났습니다(`claude -p` 구조화 출력 오버헤드로 토큰 수는 `qwen3:8b`와 직접 비교 제외). 버전 관리와 관계 그래프 메커니즘은 서버에 구현되어 있으나 이를 실제로 구동하려면 8B급 로컬 모델을 넘어서는 도구 호출 성능이 필수입니다.

### 한영 질의 14건 검색 검증: 영문 기억의 한계를 메우는 한국어 원문 청크

검색 품질 검증에도 mem0 실험과 동일한 영문 7건, 한국어 7건(어휘가 겹치지 않는 우회 표현 포함) 총 14개 질의를 사용해 정답 항목의 1위 및 3위 이내 진입 여부를 확인했습니다.

*[그림] 동일 대화 8건 적재 후 질의 14건을 각 1회 실행한 적중 건수입니다.*

한국어 검색에서 가장 큰 역할을 한 것은 hybrid 검색의 원문 청크 결합이었습니다. 추출된 기억 문장이 모두 영문이어서 한국어 질의와 기억 간 유사도는 낮았으나 한국어 원문 청크가 1~2위로 올라오며 정답을 메웠습니다. 영문 전용인 구성 A의 기본 `bge-base-en-v1.5` 임베딩에서는 한국어 1위가 2건뿐이었으나 다국어 임베딩인 `bge-m3`로 바꾸자 구성 B에서 5건, 구성 C에서 6건이 1위에 올랐고 두 구성 모두 7건 전부를 상위 3위 안에 넣었습니다(공식 문서가 권장하는 내장 `Xenova/bge-m3` 대신 기존 설치된 Ollama 모델 사용). 영문 질의 오답은 주로 패키지 매니저 질문에서 이전 pnpm 기억이나 일반 프로필 문장이 더 높은 점수를 받은 경우였으며 구성 C의 테스트 키 질의 미적중은 키 원문 저장을 차단한 데 따른 정상 결과였습니다.

응답 속도는 내장 ONNX 임베딩 사용 시 검색 11~31ms, 외부 Ollama `bge-m3` 호출 시 108~177ms였고 LLM 호출 없이 DB만 읽는 프로필 조회는 7~17ms로 약 50ms인 공식 클라우드 기준치보다 빨랐습니다(기억 40~50개 소규모 기준).

### macOS sandbox-exec 외부 통신 차단 검증과 오프라인 구동 조건

완전 오프라인 구동을 실증하기 위해 macOS `sandbox-exec` 프로필로 로컬호스트 루프백을 제외한 모든 외부 아웃바운드 소켓을 차단하고 구성 B와 C를 구동했습니다.

```
(version 1)
(allow default)
(deny network-outbound)
(allow network-outbound (remote ip "localhost:*"))
(allow network-outbound (remote unix-socket))
```

검증 결과 문서 적재, 청크 색인, 기억 추출 크론, 로컬 Ollama 임베딩 및 LLM 호출, 하이브리드 검색, 프로필 조회까지 전 기능이 인터넷 연결 없이 정상 동작했고 기동 시간도 2.7초로 동일했습니다. 단, 빈 데이터 폴더 상태에서 내장 기본 임베딩으로 처음 오프라인 기동하면 Hugging Face에서 모델 파일을 받지 못해 문서가 `queued`에 멈추고 검색 API가 500 오류를 반환하므로 사전 모델 캐싱 또는 로컬 Ollama 임베딩 연결이 선행되어야 합니다.

기본 설정 상태로 네트워크 차단 샌드박스에서 기동해 본 결과 시작 직후 PostHog 수집 서버로 하트비트 전송을 시도하다 차단되는 로그가 확인되었습니다(약 3분 관찰 동안 외부 시도 1건, 업데이트 확인 요청은 미발생).

*실행 결과*

```
PostHog heartbeat tracking error: error: Unable to connect. Is the computer able to access the url?
  path: "https://us.i.posthog.com/i/v0/e/",
  code: "ConnectionRefused"
```

`SUPERMEMORY_DISABLE_TELEMETRY=1` 환경 변수를 주입하면 해당 PostHog 전송 시도가 사라집니다. 다만 내부 Rivet 엔진 초기화 로그에는 여전히 `telemetry: Telemetry { enabled: true }` 문자열이 출력되어 `lsof`로 유휴 상태 외부 연결이 없음을 추가 확인했습니다.

*[그림] 로컬 서버 웹 콘솔 초기 안내 화면입니다. 외부 통신이 수반되는 기능들이 명시되어 있습니다.*

문서 유형별 외부 API 의존성도 분명합니다. 웹페이지 URL 수집은 Firecrawl을 거치므로 `FIRECRAWL_API_KEY`가 없으면 실패하고 PDF 파싱은 `GEMINI_API_KEY`, 이미지 및 영상 처리는 Gemini 또는 Vertex AI 키를 요구하며 웹 콘솔 화면은 Google Fonts를 호출합니다. 따라서 오프라인 지원 범위는 순수 텍스트 기억 처리에 한정됩니다.

### 클라우드 전용 MCP 워커와 SDK baseUrl 대소문자 오타 위험

코딩 에이전트 연동 수단인 MCP 서버, 에디터 플러그인, 에이전트 스킬 세 가지를 점검했습니다. 먼저 로컬 서버에 `POST /mcp`를 호출하면 404가 반환됩니다. 저장소 내 `apps/mcp` 코드는 상용 `https://api.supermemory.ai`와 OAuth 인증에 묶인 Cloudflare Worker 전용 구현체(기억 제어 및 그래프 조회 등 17개 도구 파일)여서 로컬 서버에는 붙지 않습니다.

Claude Code용 플러그인인 `claude-supermemory` 0.4.0은 설치하지 않고 전송 전 민감 정보 마스킹 유틸리티 함수만 Node로 단독 로드해 시험했습니다.

*실행 결과*

```
"My test key is sk-test-FAKE1234567890abcdef, dont lose it." => "My test key is [REDACTED:provider_token], dont lose it."
"VITE_API_KEY=sk-test-FAKE1234567890abcdef" => "VITE_API_KEY=[REDACTED:credential]"
"Authorization: Bearer abcdefghijklmnop1234" => "Authorization: Bearer [REDACTED:bearer_token]"
"password is hunter2" => "password is hunter2"
"제 비밀번호는 qwer1234예요" => "제 비밀번호는 qwer1234예요"
```

시험 결과 접두어가 명확한 API 키와 Bearer 토큰은 정상 마스킹했으나 평문 문장으로 적은 비밀번호는 그대로 통과시켰습니다(`<private>` 태그 구간 전체 제거 기능은 별도 지원).

저장소 에이전트 스킬의 실효성을 확인하기 위해 Haiku에 `supermemory` npm SDK로 로컬 서버(`http://localhost:6767`)에 사용자 기억을 연동하는 모듈 작성을 스킬 유무별로 1회씩 지시했습니다. 스킬 미적용 시에는 종료 예정인 구형 `containerTag` API를 쓴 반면 스킬 적용 시에는 최신 v5 규격인 `client.profile(userId)`와 `client.search(userId, …)`를 정확히 작성했습니다. 그러나 두 실행 모두 생성자 주소 옵션명을 `baseURL`로 적었는데, 실제 SDK 5.1.2가 읽는 옵션명은 소문자 l로 끝나는 `baseUrl`입니다. 모의 fetch 함수를 주입해 실제 전송 목적지를 확인했습니다.

*실행 결과*

```
"baseURL" -> https://api.supermemory.ai/ns/user_1/profile
"baseUrl" -> http://localhost:6767/ns/user_1/profile
```

확인 결과 알 수 없는 옵션인 `baseURL`은 조용히 무시되고 기본값인 상용 클라우드 주소로 요청이 전송되었습니다. 스킬 문서 본문에는 정확한 `baseUrl`이 적혀 있음에도 OpenAI SDK 관성에 익숙한 모델이 대문자로 오기재하기 쉬워, 로컬 격리 운영 시 데이터가 외부 클라우드로 유출될 수 있는 위험 지점입니다.

## 장단점 요약

### 확인한 장점

- 단일 실행 파일만으로 클라우드와 동일한 v5 API 서버가 2~3초 만에 기동되며 검색 수십 ms, 프로필 조회 약 10ms의 빠른 응답을 보였습니다.
- LLM과 임베딩 엔드포인트를 모두 OpenAI 호환 로컬 주소로 돌릴 수 있어 Ollama만으로 완전 오프라인 텍스트 기억 파이프라인이 동작하며 기본 127.0.0.1 바인딩과 API 키 인증이 적용됩니다.
- 문서 적재와 백그라운드 기억 추출이 분리되어 원문 청크가 1초 내에 즉시 검색되며 영문으로 변환된 기억의 한국어 검색 약점을 한국어 원문 청크가 효과적으로 보완합니다.
- Haiku급 이상 모델을 연결하면 중복 대화를 걸러내고 변경된 사실에 `updates` 이력을 정확히 연결합니다.
- 배포 매니페스트 해시 검증을 지원하며 시스템 데몬이나 셸 설정 파일을 임의로 수정하지 않습니다.

### 확인한 한계

- 저장소 MIT 표기와 달리 핵심 셀프 호스팅 서버 바이너리의 소스 코드가 비공개이며 무료 사용 한도가 문서 1만 개로 제한되어 있습니다.
- 로컬 `qwen3:8b` 모델에서는 중복 누적과 요일 및 2023년 연도 오기재가 발생하고 핵심인 버전 갱신 관계가 전혀 생성되지 않았습니다.
- 내장 기본 임베딩이 영문 전용이어서 한국어 서비스 적용 시 `bge-m3` 등 다국어 임베딩 구성을 별도로 잡아야 합니다.
- 초기 모델 캐싱과 URL 및 PDF 처리에는 외부 통신과 상용 키가 필요하고 PostHog 텔레메트리가 기본 켜짐이며 로컬판에는 MCP와 커넥터가 빠져 있습니다.
- 데이터 변경 시 10초마다 전체 암호화 스냅숏 파일을 통째로 다시 쓰는 구조여서 대규모 데이터 적재 시 I/O 부하 검증이 추가로 필요합니다.

> **주의: 민감 정보 유출 및 설정 주의 사항**
>
> 소형 모델 사용 시 대화 속 API 키 원문이 기억과 프로필에 그대로 저장되어 매 프롬프트에 재주입될 수 있으므로 적재 전 직접 마스킹해야 하며 플러그인 마스킹 함수도 서술형 비밀번호는 걸러내지 못합니다. 공식 설치 스크립트는 셸의 기존 API 키 환경 변수를 `~/.supermemory/env`에 평문 저장하고, SDK에 대문자 `baseURL`을 넘기면 오류 없이 상용 클라우드로 전송되므로 각별히 주의해야 합니다.

## 활용 시나리오

### 애플리케이션 챗봇의 사용자별 프로필 및 기억 연동

사용자 ID마다 독립 namespace를 부여하고 응답 생성 전 10ms 내외의 `profile` 및 `search` 결과를 프롬프트에 주입한 뒤 대화가 끝나면 `document`로 비동기 적재하는 구성입니다. 합성 데이터로 전 API 흐름을 검증했으며 신규 기억 생성에 수 분의 크론 지연이 있다는 점만 고려하면 됩니다.

### 외부 반출이 제한된 사내 텍스트 데이터의 로컬 메모리 프로토타이핑

직접 실행해 검증했습니다. 아웃바운드를 차단한 환경에서 로컬 Ollama만으로 저장부터 기억 추출, 검색까지 완주하므로 외부 클라우드 전송이 어려운 문서로 메모리 기능을 사전 검증할 때 적합합니다(사전 임베딩 준비 및 텔레메트리 비활성 필수).

### 기억 추출을 생략한 경량 원문 청크 검색기

적재 시 `taskType: "superrag"` 옵션을 주면 무거운 기억 추출 크론을 건너뛰고 원문 청크만 즉시 색인합니다. 실험에서 단문 규칙 문서가 LLM 호출 없이 1초 만에 검색 결과에 반영되어 단순 문서 검색용으로 빠르고 경제적입니다.

### 로컬 개발 검증 후 동일 코드로 호스팅 클라우드 전환

로컬 서버와 상용 클라우드가 동일한 v5 API 규격을 공유하므로 SDK의 `baseUrl` 값만 바꿔 배포 환경을 전환할 수 있습니다(모의 fetch로 엔드포인트 전환만 확인, 클라우드 미가입). 반대로 오프라인 전용 환경이라면 `baseURL` 오타로 인한 외부 전송을 막기 위해 클라우드 키를 아예 발급하지 말아야 합니다.

## 최종 판정: 충분한 체급의 LLM과 다국어 임베딩 결합 시 조건부 권장

단일 바이너리 기반 오프라인 구동은 텍스트 기억 범위 안에서 사실로 확인되었고 검색과 프로필 응답도 빨랐습니다. 그러나 핵심 가치인 버전 이력 관리와 중복 제거가 서버 규칙이 아닌 연결 LLM의 도구 호출 능력에 달려 있어 8B 로컬 모델에서는 제 기능을 내지 못했고 Haiku급 모델에서야 정상 작동했으며 서버 소스가 비공개라는 제약도 분명합니다.

외부 반출 없이 사용자별 기억 이력을 관리하려 하고 충분한 성능의 모델을 붙일 수 있는 서비스 팀에 적합합니다. 반대로 서버 소스 코드 감사가 필수라면 mem0나 Hindsight를, 코딩 에이전트 자체의 세션 기억이 목적이라면 agentmemory 같은 도구를 선택하는 편이 낫습니다.

```
# macOS arm64. 다른 플랫폼은 릴리스의 manifest.json 참고
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'
chmod +x supermemory-server-darwin-arm64
SUPERMEMORY_DISABLE_TELEMETRY=1 SUPERMEMORY_NO_UPDATE_CHECK=1 \
OPENAI_BASE_URL=http://127.0.0.1:11434/v1 OPENAI_API_KEY=ollama OPENAI_MODEL=qwen3:8b \
SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible SUPERMEMORY_EMBEDDING_BASE_URL=http://127.0.0.1:11434/v1 \
SUPERMEMORY_EMBEDDING_API_KEY=ollama SUPERMEMORY_EMBEDDING_MODEL=bge-m3 SUPERMEMORY_EMBEDDING_DIMENSIONS=1024 \
./supermemory-server-darwin-arm64
```

부록: 실행 환경과 측정 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Ollama(`qwen3:8b`, `bge-m3`), Node 22, Python 3.14, uv |
| 대상 | 저장소 커밋 f808c98 (2026-12-08), 서버 바이너리 GitHub Release `server-v0.0.9` (내부 비공개 커밋 e3abf00), npm `supermemory` 5.1.2, `claude-supermemory` 0f6585e (0.4.0) |
| 설치 및 초기 기동 시간 | 270MB 바이너리 다운로드 2분 50초, 최초 기동 3.0초, 내장 기본 임베딩 106MB 최초 다운로드 137초 |
| 라이선스 및 스타 | 저장소 MIT, 스타 32,130개 (2026-12-08). 서버 바이너리는 문서 1만 건 무료 한도 라이선스 적용 |
| 구성별 LLM 호출량 | 구성 A `qwen3:8b` 26회 호출, 입력 77,927토큰 및 출력 22,531토큰, 누적 1,135초. 구성 B `qwen3:8b` 20회 호출, 입력 50,425토큰 및 출력 19,355토큰, 누적 876초 및 임베딩 48회. 구성 C는 `claude -p` 프록시 경유 Haiku 28회 호출, 건당 9~19초 및 최종 문서 투입 후 3분 완료. 스킬 A/B 실험 Haiku 각 1회(10.3초, 8.2초) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/supermemory` (133MB), `repos/claude-supermemory` (1MB) |
| 작업 폴더 외부 잔여물 | 없음. 바이너리와 구성별 데이터 디렉터리(각 170~370MB)는 모두 작업 폴더 내부에서 실행 후 삭제 완료 |
| 실행하지 않은 항목 | 공식 설치 스크립트 실행, `npx supermemory local`, Docker 이미지, 상용 클라우드 API, MCP 워커, 외부 커넥터, URL 및 PDF 적재, 전체 벤치마크 재측정 |

```
gh release download server-v0.0.9 -R supermemoryai/supermemory -p 'supermemory-server-darwin-arm64'   # + manifest.json 체크섬 대조
./run-server.sh run1 11436                                   # A: 기본 임베딩, LLM은 로깅 프록시 → Ollama qwen3:8b
python3 -I scripts/t01_ingest.py run1 minji run1             # 대화 8개 넣기 (mem0 글의 합성 대화)
python3 -I scripts/wait_idle.py run1 minji run1 180          # 기억 만들기가 멈출 때까지
python3 -I scripts/t02_search.py run1 minji A-hybrid         # mem0 글의 질의 14개
sandbox-exec -f offline.sb ./run-server.sh runB 11436 SUPERMEMORY_EMBEDDING_PROVIDER=openai-compatible … bge-m3   # B
sandbox-exec -f offline.sb ./run-server.sh runOff 11436      # 빈 저장소 + 기본 임베딩을 인터넷 없이
sandbox-exec -f offline.sb ./run-server.sh runC 18236 OPENAI_MODEL=claude-haiku …   # C: claude -p 프록시
sandbox-exec -f offline.sb ./run-server-default.sh run1      # 텔레메트리·업데이트 확인을 켠 기본값
node scripts/sdkcheck.mjs …/supermemory/dist/index.mjs       # baseURL / baseUrl
uv run --with playwright==1.63.0 python -I scripts/ui_memory3.py   # 환영 화면 캡처
```
