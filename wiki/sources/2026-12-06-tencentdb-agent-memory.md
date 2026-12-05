---
name: 2026-12-06-tencentdb-agent-memory
description: "원문 글: TencentDB Agent Memory 로컬 경계. 실제 SQLite·FTS의 저장· 조회· 삭제와 프로젝트 필터의 현재 경계를 확인했어요."
metadata:
  type: "article"
  title: "TencentDB Agent Memory 로컬 경계"
  date: "2026-12-06"
  repo: "TencentCloud/TencentDB-Agent-Memory"
  tags: ["AI", "에이전트 메모리"]
  reading_minutes: 9
  byline: "github.com/TencentCloud/TencentDB-Agent-Memory 읽는 데 9분 Core1.0.2-beta.1"
  human_page: "../../site/2026-12-06-tencentdb-agent-memory.html"
---

# TencentDB Agent Memory 로컬 경계

실제 SQLite·FTS의 저장· 조회· 삭제와 프로젝트 필터의 현재 경계를 확인했어요.

## 요약

실제 Core SQLite·FTS에서 합성 대화와 수동 사실을 저장· 조회· 삭제했어요. 모델 추출·Hub 권한· 서비스 운영은 검증하지 않았어요.

**판정: 저장층과 팀 운영을 나눠 보세요** 로컬 저장 계약은 확인했어요. 작은 limit·recordIds·default isolation의 경계를 남겼고 자동 추출· 인증· 물리 소거는 미검증이에요.

### 어떻게 동작하나요

1. **자작 입력**: L0 대화· 문서· 코드
2. **실제 저장**: L1은 수동 작성
3. **범위 조회**: SQLite·FTS
4. **삭제 확인**: 재 열기· 남는 층

### 팀 기억 허브에서 저장층만 떼어 봤어요

TencentDB Agent Memory는 대화· 문서· 코드를 팀이 다시 쓰는 기억 자산으로 정리하는 도구예요. Chat Memory 외에 Skill·LLM-Wiki·CodeGraph도 소개해요. 이번에는 그 모든 기능을 실행한 사용기 대신 아래의 실제 MemoryCore SQLite·FTS 저장소를 확인했어요. 모델 없이 가능한 저장 계약을 먼저 알아 보는 실험이에요.

개인 대화와 기존 하네스 설정은 읽지 않았어요. 별도 테스트 프로젝트를 A와 B라는 teamId 값으로 표현하고 대화 3개를 직접 썼어요. 도서관 문서와 BOOK\_ 접두사를 붙이는 코드도 새로 작성했어요. 여기서 L1에 넣은 내용은 직접 쓴 사실이며 LLM이 추출하거나 Wiki·CodeGraph를 생성한 성과는 아니에요.

고정 소스의 MemoryCore 패키지는1.0.2-beta.1, 환경은 Node22.23.3·tsx4.23.15예요. MIT 라이선스이고 실제로 고른 dimensions0/provider none 모드는 metadata와 FTS만 써요. Tencent 계정· 유료 DB·LLM 키가 필요하지 않았어요. 서비스형의 Tencent VectorDB·COS·Redis·LLM 설정은 별도 경로이며 이번에는 배포하지 않았어요.

1. **합성 입력**: 대화· 문서· 코드
2. **실제 SQLite**: 원본과 수동 사실
3. **FTS· 범위**: 프로젝트·agent
4. **삭제· 재 열기**: 남는 층을 확인

### 실제 저장과 범위 조회는 동작했어요

L0 합성 대화 3개와 수동 L1 사실 4개의 저장은 모두 true였어요. A의 librarygreen 키워드는 L0에서 a-user,L1에서 a-doc을 찾았고 codebook은 a-code를 찾았어요. 원본 메시지와 구조화된 기억을 따로 저장하는 경로는 확인했어요. 수동 사실의 내용을 모델이 검증했다거나 좋은 교훈을 자동으로 골랐다는 뜻은 아니에요.

A의 L1은 3개,B는 1개였어요. A의 writer와 reader로 좁히면 2개와 1개였고 B에서 A의 library 키워드를 찾으면 0개였어요. 필터를 주지 않으면 전체 4개를 읽었어요. 이 로컬 저장소 API는 신뢰된 호출 자가 범위를 선택하는 경로예요. 필터 값을 전달했다는 사실이 인증된 팀 사용자의 권한을 증명하지는 않아요.

Gateway·Hub·Proxy와 실제 에이전트는 연결하지 않았어요. Git 경로나 remote를 자동으로 찾은 프로젝트 범위도 아니에요. project-a/b 는 직접 넣은 합성 teamId예요. 어느 계층을 실행했는지 밝혀야 단순 저장 조회 결과를 팀 운영과 권한 검증으로 확대하지 않고 읽을 수 있어요.

*[그림] 실제 Core SQLite·FTS 결과예요. 자동 기억 추출이나 Hub 화면을 캡처한 것은 아니에요.*

### 삭제 뒤 무엇이 남는지 다시 읽었어요

B의 filter로 A의 a-doc을 지우는 요청은 false,A의 filter로는 true였어요. L1 행이 4개에서 3개로 줄고 해당 ID의 SQL 행수와 FTS hit가 0이 됐어요. 하지만 원본 L0는 3개로 남았어요. 모델이 쓸 기억 한 개와 그 근거가 된 대화를 없애는 요청은 서로 다른 범위였어요.

DB를 닫고 새 인스턴스로 다시 열어 남은 L0 3개·L1 3개와 codebook 조회가 유지되는 것도 봤어요. 그 뒤 A·writer·fixture-user를 선택해 clear 하면 L0 2개·L1 1개가 삭제됐어요. 최종 L0는 1개,L1은 2개로 A reader와 B의 기억이 남았어요. agentId 없는 clear 는 오류였어요.

논리 행과 검색 결과에서 제거된 것은 확인했지만 WAL· 백업· 디스크 잔여의 물리 소거는 시험하지 않았어요. 원본 대화를 보관할지, 기억만 지울지, 백업도 정리할지는 별도 정책이에요. 같은 삭제라는 단어를 쓰더라도 어느 층의 어떤 범위가 변했는지 남겨야 실제 요구와 맞출 수 있겠어요.

*[그림] 실제 단일 삭제· 재 열기· 선택 clear 결과예요. 물리 소거와는 다른 검사예요.*

### 빈 배열과 작은 limit의 원인을 봤어요

큰따옴표 하나를 raw FTS 식으로 주면 빈 배열과 unterminated string warning이었어요. 없는 단어도 빈 배열이지만 warning은 없었어요. vector search는 none 모드라 빈 배열이었고 FTS 데이터는 그대로 있었어요. 데이터가 없음과 쿼리 오류, 켜지 않은 검색 기능을 구분하지 않으면 같은 결과를 잘못 해석할 수 있어요.

별도 9 행 DB에 A의 긴 문장 1개와 상위에 오는 B의 짧은 문장 8개를 넣었어요. A 범위 limit1은 0개,limit2는 1개였지만 A의 행은 실제로 존재했어요. 소스는 limit×5 후보를 먼저 가져온 뒤 범위를 거르므로 작은 후보 풀을 B가 채웠어요. 범위 필터를 썼다고 반환 개수가 채워지는 것은 아니었어요.

이것은 Core searchL1Fts의 고정 입력 false-empty 사례예요. 전체 서비스의 검색 품질 점수나 권한 취약점으로 일반화하지 않아요. 상위 검색 경로가 후보를 다시 보충하는지, 의미 검색과 합치면 어떤 결과인지도 실행하지 않았어요. 작은 실험이 알려 준 것은 어떤 상황을 다음 계층에서 확인해야하는지예요.

*[그림] 고정 입력의 Core 직접 호출 경계예요. 오류· 미설정 기능· 후보 누락은 같은 빈 배열로 나타날 수 있었어요.*

### 타입과 실행 결과도 대조했어요

queryL1Records의 타입에는 recordIds가 있지만 a-doc 하나만 넣어도 전체 4 행을 반환했어요. 구체 메서드는 이 필드를 적용하지 않았어요. 그래서 삭제 검사에서도 이 옵션으로 존재를 판정하지 않고 정확한 ID의 SQL 행수를 따로 읽었어요. 인터페이스의 옵션을 봤다는 것과 실제 호출 효과를 봤다는 것은 달랐어요.

assertIsolation의 주석은 필수 값 누락 시 throw를 설명해요. 하지만 teamId만 준실행은 userId·agentId·sessionId를 모두 default로 채웠어요. 고정 소스 본문도 그 동작과 맞았어요. 함수 이름과 주석만 믿고 잘못된 사용자 권한이 거부됐다고 판정하지 않았어요. 실제 Hub 인증과 세션 바인 딩은 미검증이에요.

초반 설치도 그대로 재현되지는 않았어요. lock 없는 npm ci 는 EUSAGE였고 postinstall에는하 네스 패치 명령이 있어 ignore-scripts로 건너뛰었어요. 실제 설치의 lock 을 공개 해 의존성을 고정했어요. 기존 계정이나 설정을 건드리지 않은 채 무엇을 설치하고 어떤 낮은 계층을 실행했는지 확인할 수 있도록했어요.

**선언에서 보인 것**

- recordIds 필터가 있어요
- 누락 isolation의 throw 주석
- 벡터·FTS 검색 메서드

**이 스냅샷의 직접 호출**

- recordIds만 주면 전체 4 행
- 누락 필드는 default로 채움
- none 모드 벡터는 빈 배열

### agent-beacon과 겹치는 범위만 비교해요

기존 agent-beacon 글은 합성 hook 과테스트 MCP 클라이언트까지 실행했어요. 이번에는 더 낮은 SQLite·FTS Core예요. Beacon은 수동 후보의 검토· 승인과 supersede 뒤 원본 행 잔존을 봤고 여기서는 L1 행 삭제와 L0 원본 유지를 봤어요. 같은 통합층의 성능이나 권한을 비교한 시험처럼 순위를 매기지 않았어요.

두 실험은 조회 필터와 인증 권한, 원본 대화와 승인/ 구조화 기억, 논리 제거와 물리 소거를 나눠 봐야한다는 공통점을 줬어요. 어떤 데이터를 언제 재사용하고 어느 층까지 지울지는 제품 설명 한 줄보다 실제 입출력으로 확인하는 편이 도움됐어요. 원본을 남기면서 기억을 지운 경우도 그 의미를 명시해야해요.

로컬 저장 계약을 살펴보는 출발점에는 조건부로 쓸 만해요. 모델 추출· 의미 검색·Wiki·CodeGraph·Hub 팀 운영 전체가 검증됐다는 판정은 보류해요. 공개 입력과 실제로 그 로작은 저장 범위부터 재현하고 자신에게 필요한 자동화· 권한· 운영 요구를 그 다음 단계에 연결하는 자료로 읽어 주세요.

1. **저장**: 원본과 기억을 나눠요
2. **조회**: 필터와 권한을 나눠요
3. **제거**: L1과 L0를 나눠요
4. **운영**: 상위 계층은 별도 검증

### 써 보니

**된 것**

- 실제 SQLite·FTS 저장· 재 열기
- team·agent 필터와 선택 삭제
- recordIds· 작은 limit· 오류 경계

**안 된 것 · 아쉬운 것**

- 자동 기억 추출과 의미 검색
- Hub 인증· 권한· 실제 하네스 연결
- Wiki·CodeGraph· 물리 소거

### 어디에 써먹을 수 있을까

- **로컬 기억 저장 경로를 검증할 때** [해 봤어요]: 모델 없이 원본 대화와 수동 사실을 저장· 조회· 재열기했어요. 상위 에이전트의 자동 추출· 활용은 별도 검증해야해요.
- **프로젝트 별 조회를 설계할 때** [일부만 해 봤어요]: team·agent 필터와 작은 limit의 누락을 확인했어요. 실제 사용자 권한과 전체 검색의 재현율은 확인하지 않았어요.
- **기억 삭제 정책을 정할 때** [해 봤어요]: L1 삭제와 선택 clear의 범위가 달랐어요. 원본 L0·WAL· 백업까지 지울 요구는 별도의 소거 검증이 필요해요.
- **팀 기억 자산을 도입할 때** [아이디어]: 로컬 검사 뒤 Hub·Proxy·LLM· 서비스를 단계별로 붙일 아이디어예요. Wiki·CodeGraph·Skill 자동 생성은 미검증이에요.

### 바로 시작하려면

고정 소스· 공개 lock으로 설치하고 README처럼 깨끗한 환경· 가짜 HOME에서 실행해요. 서버· 키· 기존 하네스 설정은 쓰지 않아요.

```
node --import /absolute/path/to/MemoryCore/node_modules/tsx/dist/loader.mjs site/examples/tencentdb-memory-replay/replay.mts repos/tencentdb-agent-memory/MemoryCore work/tencentdb-agent-memory/repro-new
```

## 세 줄 요약

- TencentDB Agent Memory는 대화· 문서· 코드를 팀의 기억 자산으로 다루는 도구예요. 이번에는 실제 MemoryCore의 SQLite·FTS 저장층을 키 없이 실행했어요.
- 합성 대화 3개와 직접 작성한 사실 4개를 저장하고 프로젝트·agent 필터, 재 열기, 단일 삭제와 선택 clear를 확인했어요. 문서· 코드의 자동 추출 성공은 아니에요.
- 작은 FTS limit의 범위 누락, 적용되지 않은 recordIds, default로 채워지는 isolation 값을 관측했어요. 저장층 필터와 Hub 인증· 권한은 구분해야해요.

> **주의: 실행한 계층을 먼저 밝혀요**
>
> 실제 Core VectorStore·SQLite·FTS를 직접 호출했어요. Gateway·Hub·Proxy· 실제 에이전트 연결은 실행하지 않았어요. L1은 직접 쓴 문서· 코드 사실이며 LLM 추출·LLM-Wiki·CodeGraph 생성은 미검증이에요. 팀 ID에 project-a/b라는 합성 값을 썼고 실제 계정과 하네스 설정은 사용하지 않았어요.

여러 에이전트가 같은 프로젝트에서 배운 내용을 이어받으려면 기억을 저장하는 것만으로는 부족해요. 누가 어떤 범위로 찾는지, 기억 하나를 지우면 원본 대화도 사라지는지까지 봐야하죠. TencentDB Agent Memory는 팀 단위 자산 관리까지 소개해서, 그 아래 저장층부터 작은 합성 입력으로 확인했어요.

공개 [재현 안내](examples/tencentdb-memory-replay/README.md)와 [전체 입력· 호출 코드](examples/tencentdb-memory-replay/replay.mts), [실제 결과와 로그](examples/tencentdb-memory-replay/result.json)를 남겼어요. 원본 DB는 공개하지 않지만 새 폴더에서 같은 합성 DB를 만들 수 있어요. 이 글의 범위는 실제 저장소 통합 실험이에요. 제품 전체를 설치해 팀이 협업한 사 용기로 읽으면 확인한 범위와 달라져요.

## 네 종류 자산과 로컬 저장층

[고정한 소스](https://github.com/TencentCloud/TencentDB-Agent-Memory/tree/b388ad7da4080b0edf1ea26276b0b3727b0ead49)는 Chat Memory·Skill·LLM-Wiki·CodeGraph를 팀에 공유하는 구조예요. 대화는 원본 L0에서 원자 기억 L1, 상황 L2, 사용자 프로필 L3로 정리하는 흐름을 설명해요. 이번에는 L0와 L1의 저장· 키워드 조회· 삭제만 실행했어요. 상위 계층이 좋은 기억을 추출하고 다음 모델이 활용하는 성과는 확인하지 않았어요.

저장 방식도 나뉘어요. 배포 문서는 standalone의 SQLite· 로컬 파일과 서비스형의 TCVDB·COS·Redis, LLM 설정을 설명해요. 이름에 TencentDB가 있지만 선택한 Core의 로컬 저장 경로를 실행하는 데 Tencent 계정이나 유료 DB 는 필요하지 않았어요. 반대로 이 관측으로 서비스형 운영· 요금· 가용성· 팀 권한까지 확인됐다고 말하지 않아요.

## 설치 초반부터 실행 범위를 줄였어요

| 항목 | 실제 조건 |
| --- | --- |
| 소스 SHA | b388ad7da4080b0edf1ea26276b0b3727b0ead49 |
| 관측 기본 브랜치 | feat/server\_team |
| MemoryCore 패키지 | 1.0.2-beta.1 |
| 환경 | Node22.23.3 · npm10.9.9 · tsx4.23.15 |
| 라이선스 / GitHub | MIT / 31,357 stars |
| 실행 모드 | dimensions0 · provider none · SQLite/FTS |
| 모델 / embedding | 호출0회 /0회 |

처음 npm ci는 사용할 lockfile이 없어 EUSAGE로 끝났어요. 패키지에는 OpenClaw 패치 스크립트를 부르는 postinstall도 있었어요. 기존 하네스를 건드리지 않도록 ignore-scripts·legacy-peer-deps로 설치했고 생성된 lockfile을 공개했어요. 재현할 때는 이 lockfile을 고정 소스의 MemoryCore에 복사해 npm ci를 실행하면 돼요. 플러그인 설치와 전역 설정 명령은 사용하지 않았어요.

```
npm ci --ignore-scripts --legacy-peer-deps --no-audit --no-fund
# Fieldbook 루트에서 가짜 HOME과 실제 Node 절대 경로를 지정해요
env -i PATH=/usr/bin:/bin HOME=/path/to/test-home DO_NOT_TRACK=1 \
  /path/to/node --import /absolute/path/to/MemoryCore/node_modules/tsx/dist/loader.mjs \
  site/examples/tencentdb-memory-replay/replay.mts \
  repos/tencentdb-agent-memory/MemoryCore work/tencentdb-agent-memory/repro-new
```

실제 코드가 지원하는 dimensions0 모드를 골랐어요. 이 모드는 vector table을 만들지 않고 metadata·FTS만 사용해요. 임베딩 서비스를 흉내 낸 가짜 벡터를 넣지 않았어요. HTTP 서버도 열지 않았고 자식에는 기존 키와 하네스 환경을 넘기지 않았어요. fetch는 드라이버에서 거부하고 호출 목록을 기록했어요. 다만 이것은 전체 네트워크 패킷 감사와는 달라요.

## 대화와 직접 쓴 사실을 나누어 저장했어요

L0에는 A의 사용자·assistant 메시지와 B의 사용자 메시지, 모두 3개를 저장했어요. A는 도서관의 offline 확인, B는 정원의 fern 안내예요. 별도 파일 library.md에는 아홉 시 개장과 offline 검사를 적었고 format\_id.py에는 BOOK\_ 접두사와 zfill(3)을 썼어요. L1에는 그 문서· 코드의 사실 2개와 A reader의 별도 지침, B의 지침으로 4개를 직접 작성했어요.

```
const store = new VectorStore("memory.db", 0, logger);
store.init({provider:"none", model:"none", dimensions:0});
store.upsertL0(syntheticMessage, undefined);
store.upsertL1(manuallyAuthoredFact, undefined);
store.searchL1Fts(buildFtsQuery("librarygreen"), 20, scope);
```

저장은 L0 3회·L1 4회 모두 true였어요. L0의 librarygreen 검색은 a-user, L1은 a-doc을 찾았고 codebook 검색은 a-code를 찾았어요. 자동 모델 추출 없이도 원본과 구조화된 기록을 따로 저장하는 실제 경로는 확인했어요. 그렇다고 수동 사실이 사실상 참인지, 모델이 좋은 지식을 골랐는지를 검증한 결과는 아니에요.

*[그림] 실제 Core SQLite·FTS의 결과를 내보낸 화면이에요. L1은 수동 입력이며 Hub UI나 자동 학습 화면이 아니에요.*

## 프로젝트와 agent 범위를 좁혀 봤어요

teamId를 project-a/b로 정해 두 테스트 프로젝트를 표현했어요. A의 L1은 3개, B는 1개였어요. A 안에서 writer는 2개, reader는 1개로 나뉘었고 B의 library 검색은 0개였어요. 같은 파일을 닫고 다시 열어도 L0 3개·L1 3개와 남은 codebook 조회가 유지됐어요. 단일 삭제 뒤의 재열기 수치라는 점을 함께 기록했어요.

필터를 아예 주지 않은 Core 호출은 4개를 모두 읽었어요. 이것은 직접 신뢰된 로컬 저장소를 부르는 API예요. 호출자가 준 filter가 인증된 사용자 권한을 증명하지는 않아요. 상위 Hub의 인증· 세션 바인딩· 권한 검사는 실행하지 않았어요. 로컬 Git remote로 범위를 정했던 agent-beacon과 teamId/agentId를 직접 주는 이 경로의 단위도 다르죠.

*실행 결과*

```
queryL1Records({teamId:"project-a"}) → 3
queryL1Records({teamId:"project-a",agentId:"writer"}) → 2
queryL1Records({teamId:"project-a",agentId:"reader"}) → 1
searchL1Fts("librarygreen",20,projectB) → []
queryL1Records() → 4
```

## 삭제는 원본 대화까지 지우지 않았어요

B의 filter로 A의 a-doc을 지우면 false였고 A의 filter로는 true였어요. 뒤이어 FTS hit는 0, 실제 L1 행 수는 4에서 3으로 줄었어요. 정확한 a-doc ID의 SQL 행 수도 0으로 확인했어요. L0는 여전히 3개였어요. 구조화된 기억 하나를 지우는 것과 그 근거가 된 원본 대화를 지우는 것은 다른 요청이었어요.

그 다음 A·writer·fixture-user를 대상으로 clearMemoryContent를 실행했어요. L0 2개와 L1 1개를 지웠고 A reader와 B의 기억은 남았어요. 최종 L0는 1개, L1은 2개였죠. agentId 없는 clear 는 변경 전에 오류가 났어요. 이 실험은 논리 행과 FTS에서 없어졌다는 확인이며 WAL· 백업· 디스크 잔여의 물리 소거 검사는 아니에요.

*[그림] 단일 삭제· 재 열기· 선택 clear의 실제 결과예요. L1 삭제 후에도 원본 L0는 남았어요.*

## 빈 검색 결과의 원인도 확인했어요

잘못된 raw FTS 식인 큰따옴표 하나를 직접 주면 빈 배열과 unterminated string warning이었어요. 없는 단어를 조회해도 빈 배열이지만 이 warning은 없었어요. 오류를 잡아 빈 배열로 바꾸는 저장층의 계약이므로 결과만 보면 두 상태를 구별하기 어려워요. 정상 경로의 buildFtsQuery와 logger를 함께 써야 무엇이 실패했는지 볼 수 있었어요.

vector search도 none 모드에서는 빈 배열이었어요. 앞에서 FTS로 찾은 데이터가 사라졌다는 뜻은 아니에요. 이번에는임베딩과 vector table이 없었기 때문이에요. 의미 검색 정확도· 임베딩 품질· 하이브리드 검색 우열을 평가하지 않았어요. 무엇을 켜고 어떤 메서드를 호출했는지 같이 남겨야하는 이유였어요.

저장된 A 기억을 작은 limit이 놓치는 사례도 만들었어요. 별도 DB에 A의 긴 scopeprobe 문장 1개와 B의 짧고 같은 단어가 반복된 문장 8개를 넣었어요. 전체 순위는 B8개 뒤에 A였어요. A 범위에 limit1을 주면 0개, limit2 면 1개였고 A 행은 실제로 저장돼 있었어요. 소스는 limit×5개의 후보를 먼저 받은 뒤 범위를 거르므로 작은 후보 풀을 B가 채운 거예요.

이것은 고정된 9 행과 Core searchL1Fts 직접 호출의 false-empty 사례예요. 서비스 전체의 검색 실패율이나 권한 취약점으로 확대하지 않아요. 상위 검색 경로가 후보를 다시 보충하는지까지 실행하지 않았어요. 필터 조건을 썼다는 사실만으로 반환 개수가 요청 limit만큼 채워진다고 가정하지 않는 편이 맞겠어요.

*[그림] 실제 작은 limit·recordIds·isolation· 빈 배열의 관측이에요. 제품 전체 인증· 권한을 검사한 결과는 아니에요.*

## 타입과 주석만으로 가정하면 틀리는 부분

queryL1Records의 filter 타입에는 recordIds가 있어요. 그런데 이번 구현에{recordIds:["a-doc"]}를 주면 그 행 하나가 아닌 전체 4 행을 돌려 줬어요. 구체 메서드는 이 필드를 적용하지 않았어요. 그래서 삭제 검사에서도 이 필터로 존재를 판정하지 않고 정확한 ID의 SQL 행수를 별도로 읽었어요. 타입에 보이는 옵션과 실행 효과를 대조한 사례예요.

assertIsolation의 주석은 필수 값 누락 시 throw를 설명하지만 실행은 다 랐어요. teamId만 주자 userId·agentId·sessionId를 모두 default로 채워 돌려 줬어요. 이번 고정 소스의 본문도 그 동작과 맞았어요. 이 함수 하나를 호출했다고 잘못된 권한이 거부됐다는 보증으로 쓸 수는 없어요. Hub의 실제 권한 검사는 여전히 미검증이에요.

## agent-beacon과 겹치는 범위만 비교했어요

| 범위 | 이번 TencentDB Core | 기존 agent-beacon 실험 |
| --- | --- | --- |
| 입력 | 합성 L0와 수동 L1 직접 저장 | 합성 hook· 후보 작성· 검토 승인 |
| 조회단위 | team/user/agent/task/session filter | 프로젝트·remote와 MCP 경로 |
| 제거 | deleteL1에 서행과 FTS 제거·L0 유지 | supersede로 활성 기억 숨김· 원본 행 유지 |
| 미검증 | Hub 인증· 자동 추출· 모델 활용 | 실제하네 스자 동회상· 자동 학습 |

[agent-beacon 글](2026-12-06-agent-beacon.html)은실제 hook 과테스트 MCP 클라이언트까지 실행했고 이번 글은 더 낮은 Core 저장 층이에요. 같은 성능· 권한 시험처럼 순위를 매기지 않았어요. 공통 교훈은 조회 필터· 모델 학습· 논리 제거· 물리 소거를 나누어 봐야한다는 점이에요. 어떤 데이터가 어느 층에 남는 지를 알아야 운영 정책을 세울 수 있겠어요.

## 어디에 써먹을 수 있을까

### 로컬 기억 저장 경로를 검증할 때

해 봤어요. 모델 없이 원본 대화와 수동 사실을 저장· 조회· 재열기했어요. 상위 에이전트의 자동 추출과 활용은 별도로 검증해야해요.

### 프로젝트 별 조회를 설계할 때

일부만 해 봤어요. team·agent 필터와 작은 limit 누락을 확인했어요. 실제 사용자 권한이나 전체 검색의 재현율은 확인하지 않았어요.

### 기억 삭제 정책을 정할 때

해 봤어요. L1 삭제와 선택 clear의 범위가 달랐어요. 원본 L0·WAL· 백업까지 지울 요구라면 별도의 소거 검증이 필요해요.

### 팀 기억 자산을 도입할 때

아이디어예요. 로컬 저장 검사 뒤 Hub·Proxy·LLM· 서비스 의존을 단계별로 붙일 수 있겠어요. Wiki·CodeGraph·Skill 자 동생성은 이번 범위 밖이에요.

## 마치며

로컬 Core의 저장 계약을 확인하는 출발점으로는 조건부로 살펴볼 만해요. 실제 SQLite·FTS· 재 열기· 삭제를 돌렸고 입력과 실패 조건을 남길 수 있었어요. 반면 팀 기억 허브의 전체 운영이나 모델이 기억을 잘 만든다는 판정은 보류해요. 문서· 코드의 자동 자산화와 사용자 권한은 다음 계층의 별도 검증이에요.

## 부록 실행 범위와 파일

의존성은 약 768MB, 클론 전체는 약 853MB였어요. 모델· 클라우드·Tencent계 정· 유료 API· 기존 에이전트 설정은 사용하지 않았어요. 새 DB와 가짜 HOME은 work 안에 있고 공개로 그의 경로는 치환했어요. DB의 600 모드는 드라이버의 umask077 때문이며 제품 기본 보장이 아니에요. 서버· 모델 프로세스를 남기지 않았어요. [공개 검사](examples/tencentdb-memory-replay/verify.py)는 저장 관측과 자작 코드 표본을 검사하며 새 실행이나 전체 제품의 정확도 점수가 아니에요.
