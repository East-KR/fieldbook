---
name: tencentdb-agent-memory
description: TencentDB Agent Memory의 로컬 Core SQLite·FTS 저장 계약. 실제 저장·범위·삭제와 작은limit·recordIds·isolation 경계, 팀 Hub/LLM/서비스 미검증 범위를 볼 때 읽는다.
aliases: [TencentDB Agent Memory, TencentCloud/TencentDB-Agent-Memory, MemoryCore, memory-tencentdb]
metadata:
  type: tool
  repo: TencentCloud/TencentDB-Agent-Memory
  homepage: https://tencentdb-agent-memory.com
  license: MIT
  tags: [AI, 에이전트 메모리]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-tencentdb-agent-memory]
  goals: [context-cost, agent-ops]
  use_when: "모델 없이 로컬 원본대화·수동기억을 저장·조회·삭제하고 호출자 범위와 실패 계약부터 검증할 때."
  avoid_when: "이 직접 저장층 실험만으로 자동추출·의미검색·Hub 권한·Wiki/CodeGraph·팀서비스·물리소거를 보장해야 할 때."
  install_risk: medium
  cost: "deps768MB·clone853MB, 실제모델/embedding0회·유료API0, 서버·서비스없음"
  evidence: one-run
---

## Current picture

- source b388ad7da4080b0edf1ea26276b0b3727b0ead49, 관측기본브랜치feat/server_team, Core1.0.2-beta.1/Node22.23.3/tsx4.23.15, MIT다. ignore-scripts 설치·공개된생성lock으로재현한다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- 실제 VectorStore dimensions0/provider none의SQLite·FTS를직접실행했다. 합성L0 3개와수동L1 4개를저장했다. 문서·코드파일사실은직접작성했으며모델추출·Wiki/CodeGraph생성이아니다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- A team3/B1, A writer2/reader1, B의library검색0이었다. unfiltered는전체4행을읽는다. caller filter는Hub인증·ACL의증거가아니다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- A의L1을B필터로삭제하면false/A필터는true였다. 해당SQL행·FTS는0, L0는3으로남았다. 재열기뒤선택clear A/writer/user는L0 2+L1 1을지우고A reader와B를남겼다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- queryL1Records recordIds만주면전체4행, assertIsolation 누락값은default였다. 별도9행Core FTS에서A limit1은0/limit2는1인데A행은존재했다. 후보limit×5후범위필터구현의고정입력관측이다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

다른 섹션: Verdict, How to run, Observed boundaries, Dependencies and privacy, Limits, Related.

## Verdict

- (판정) 조건부: 실제로컬저장·FTS·persist·삭제계약은확인했다. 자동기억품질·Hub팀인증·권한·서비스운영은미검증이다. 설치·데이터경계는 [[cautions-medium-2]] 497번을본다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

## How to run

- `site/examples/tencentdb-memory-replay/README.md`의고정소스에공개package-lock을복사하고 npm ci --ignore-scripts --legacy-peer-deps를실행한다. Node+로컬tsx로replay.mts를깨끗한환경·fake HOME·새빈output에서실행한다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- 원본DB는work에만있고입력·코드·실제result/logger·lock·검사기대값은공개했다. verify.py는저장관측과자작format_id표본을검사한다. DB600은드라이버umask077의선택이지제품기본보장이아니다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

## Observed boundaries

- librarygreen은L0 a-user/L1 a-doc,codebook은a-code를찾았다. none모드vector search는빈배열이며데이터부재·의미검색품질판정이아니다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- raw invalid FTS는[]+unterminated string warning,없는단어도[]지만warning은없었다. 정상buildFtsQuery와logger의역할을구분한다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- queryL1Records의타입상recordIds는이구체메서드에서적용되지않아1ID요청에4행이었다. 삭제증거는정확한ID의SQL SELECT count0으로별도확인했다. 다른메서드·서비스전체에일반화하지않는다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- assertIsolation({teamId})는누락user/agent/session을default로채웠다. throw주석과구현이달랐으며Gateway권한을검사한결과는아니다. clear의누락agent는오류였다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- 별도stress DB에서상위B8행뒤A1행, A limit1=0/limit2=1이었다. Core FTS의5배후보선택후범위필터로false-empty가발생했다. 상위hybrid경로·재현율은미검증이다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- 단일L1삭제뒤L0유지,선택clear뒤다른agent/team유지를확인했다. 실제행삭제와WAL/백업/디스크의물리소거는다르다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

## Dependencies and privacy

- 선택한Core저장층은SQLite/local path로Tencent계정·유료서비스가필요없었다. (문서) 서비스형TCVDB/COS/Redis와자동추출LLM설정은별도의존이다. 가격·가용성·서비스운영을실행하지않았다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- postinstall의OpenClaw패치명령은ignore-scripts로건너뛰었다. 기존대화·키·하네스설정·서버·Proxy·팀계정은사용하지않았다. fetch guard호출0은패킷감사가아니다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

## Limits

- Gateway/Hub/Proxy·실제하네스연결·인증·권한·LLM L0→L1/L2/L3·semantic embedding·Wiki/CodeGraph/Skill자동자산화·유료서비스·물리소거는미검증이다. 저수준필터관측을제품전체의권한결론으로쓰지않는다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

## Related

- [[agent-beacon]] — 기존합성hook/MCP와이번Core직접호출은다른층이다. 저장·필터·supersede행잔존과deleteL1행제거/L0유지의겹치는범위만비교했다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
- [[agent-memory]] — 기억·원본·범위·인증·소거를구분하는실험이다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]
