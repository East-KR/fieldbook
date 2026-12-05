---
name: agent-beacon
description: 하네스 공통 trace와 승인 메모리의 로컬 CLI/MCP. 합성 Claude·Codex hook 재생, 프로젝트 범위와 검토·대체·삭제 경계를 볼 때 읽는다.
aliases: ["agent-beacon", "Beacon", "Asymptote-Labs/agent-beacon", "beacon-hooks"]
metadata:
  type: tool
  repo: Asymptote-Labs/agent-beacon
  homepage: https://beacon.sh
  license: MIT
  tags: [AI, 에이전트 메모리]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-agent-beacon, 2026-12-06-tencentdb-agent-memory]
  goals: [context-cost, agent-ops]
  use_when: "여러 하네스 형식의 trace에서 사람이 검토한 교훈을 같은 로컬 저장소로 공유할 때. 실제 앱 자동 회상은 별도 검증한다."
  avoid_when: "프로젝트 scope를 ACL로 쓰거나 자동 학습 품질·물리 삭제를 보장해야 할 때."
  install_risk: medium
  cost: "클론112MB·실행파일58MB·완성 run272KB, 모델/evaluator0회, 실제 성능 비교 없음"
  evidence: one-run
---

## Current picture

- 실제 릴리스1.3.68·bb827b99, 소스태그bb827b99d0ef6089db2e9d6b5c959ed426cc6dd8. 최초main905fe197와 구분해 태그로 바꿨다. tar checksum 확인 뒤 두 바이너리만 work에 추출했다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 실제 hooks에 Claude·Codex 형식 합성3세션을 재생해 claude_code/codex_cli 이벤트7개를 만들었다. 실제 모델 앱·기존 세션 수집·설정·daemon은 실행하지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 사람이 쓴 후보는 승인 전 approved list0, approve 본문 편집 뒤 두 테스트 MCP client에서 조회됐다. 자동 학습·실제 앱 회상 성공이 아니라 로컬 공유 경로의 실증이다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 프로젝트B 기본 검색은 A의offline0, 명시project=A와 직접 memory ID는 읽었다. scope는 검색 필터이며 ACL이 아니다. CLI의 같은remote C는2개, 미등록 C경로 MCP검색은0이었다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 승인후 재approve는 오류, unsupported memory delete는 help/exit0·미삭제, MCP delete_memory는-32000이다. supersede는 검색/get에서 구항목을 숨겼으나 DB4행·superseded1행과 원본trace는 남았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

다른 섹션: Verdict, How to run, Observed boundaries, Security and privacy, Limits, Related.

## Verdict

- (판정) 조건부: 수동 검토·로컬공유·범위·대체 흐름은 확인했다. 실제 하네스 모델의 자동회상·학습 품질·multi-user ACL·물리 소거는 입증하지 않았다. 설치·개인정보 경계는 [[cautions-medium-2]] 493번을 본다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

## How to run

- `python3 -I site/examples/agent-beacon-replay/replay.py --binaries work/agent-beacon/replay-bin --out work/agent-beacon/repro-new`, 이어 `verify.py <run>`을 Python3.14.7 표준 라이브러리로 실행한다. 신규 빈 출력만 허용한다. 바이너리는 릴리스에서 별도로 준비하며 코드·명령·치환 로그를 공개했다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 자식 환경은 PATH·가짜HOME/TMPDIR·BEACON_TELEMETRY=0·DO_NOT_TRACK=1만 쓴다. endpoint install·mcp connect·skills install·새키·Cloud forwarding은 실행하지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

## Observed boundaries

- trace ID는 `session:claude_code:fb-claude`다. `session:claude:fb-claude`는 trace not found였다. generic prompt adapter를 직접 호출한 것을 일반 Codex가 자동 hook 호출한다는 증거로 쓰지 않는다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- candidate create는 사람이 교훈을 쓰며 trace/event evidence를 붙인다. approve에서 본문을 편집할 수 있지만 approved/rejected 상태의 재approve는 exit1이다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- CLI 프로젝트ID는 remote를 우선 해시한다. MCP의 caller project 경로는 알려진 저장 경로로만 해석하고 Git파일을 다시 읽지 않아 같은remote의 미등록checkout C가0이었다. A/src는A를 찾아1개였다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- approved 교훈을 대체할 때 새후보 승인후 이전후보 supersede를 실행했다. 구 memory get은 not found, 새 offline search1개지만 SQL읽기전용검사에는4행·superseded1행, 파일0600이 남았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- evaluator dry-run은 trace1·예상호출1·기본추정$0.00035였다. 실제 evaluator/model은0회로 유료평가·자동지식추출은 실행하지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 로컬 MCP는11도구를 알렸으며 memory3종 외 activity·Intel도 포함한다. 외부Intel조회는 호출하지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

## Security and privacy

- fake HOME이어도 원본 hook로그에는 OS사용자·호스트·절대프로젝트 경로가 포함됐다. 공개본은 $RUN/$BIN과 합성host/user로 치환한 내보내기이며 원본DB/log는 work에만 있다. 기존 대화·비밀·하네스설정을 읽지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- (문서) 대화형 setup은 Cloud를 미리 선택하고 Local opt-out이 있으며 확인시forwarding·skills/MCP설정 경로가 있다. 이번에는 installer와 서비스설치를 하지 않았다. 표준 MCP stdio 프로세스는 요청후 종료했고 HTTP서버는 없다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- 프로젝트필터·0600 파일권한과 물리소거·multi-user 인증은 다른 경계다. 삭제CLI의exit0만 믿지 않는다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

## Limits

- 실제 앱 설치·자동회상·evaluator·네트워크패킷·Cloud·대량trace·다중사용자·소거 미검증이다. verify PASS는 작은 합성 입력의 보존과 실패 경계이며 성능 점수가 아니다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]

## Related

- [[tencentdb-agent-memory]] — Core SQLite직접실험은L1행삭제·L0유지를확인했다. Beacon의supersede원본행잔존과겹치는범위만비교하며서로다른통합층의성능·권한우열로쓰지않는다. [source: 2026-12-06-tencentdb-agent-memory | as-of: 2026-12-06]

- [[mcp]] — stdio의 로컬메모리 조회와 clientInfo·프로젝트 범위의 한계를 시험했다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- [[agent-skills]] — 승인 기억을 스킬로 승격하는 기능은 문서로만 읽고 설치하지 않았다. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
- [[2026-12-06-agent-beacon]] — 합성 입력·원본근거와 삭제 실패를 담은 원문. [source: 2026-12-06-agent-beacon | as-of: 2026-12-06]
