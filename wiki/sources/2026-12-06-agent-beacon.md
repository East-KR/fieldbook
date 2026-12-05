---
name: 2026-12-06-agent-beacon
description: "원문 글: agent-beacon 공유 메모리의 범위. 합성 세션의 기록·승인·조회와 프로젝트 범위, 수정·삭제의 경계를 실제 로컬 명령으로 확인했어요."
metadata:
  type: "article"
  title: "agent-beacon 공유 메모리의 범위"
  date: "2026-12-06"
  repo: "Asymptote-Labs/agent-beacon"
  tags: ["AI", "에이전트 메모리"]
  reading_minutes: 11
  byline: "github.com/Asymptote-Labs/agent-beacon 읽는 데 11분 1.3.68"
  human_page: "../../site/2026-12-06-agent-beacon.html"
---

# agent-beacon 공유 메모리의 범위

합성 세션의 기록·승인·조회와 프로젝트 범위, 수정·삭제의 경계를 실제 로컬 명령으로 확인했어요.

## 요약

합성 Claude·Codex hook 입력을 실제 Beacon에 기록하고 승인 메모리를 두 테스트 MCP 클라이언트에서 읽었어요. 프로젝트 범위와 대체·삭제의 경계도 확인했어요.

**판정: 기록·검토·범위를 나눠 보세요** 로컬 공유 경로는 확인했어요. 실제 앱의 자동 회상·학습 품질·프로젝트 권한 격리·물리 삭제는 입증하지 않았어요.

### 어떻게 동작하나요

1. **합성 세션**: 두 하네스 형식
2. **공통 로그**: 실제 hook7이벤트
3. **검토·승인**: 사람이 쓴 교훈
4. **조회·대체**: 실제 CLI·MCP

### 기록과 승인된 기억을 나눠 봤어요

agent-beacon은 여러 하네스의 활동을 공통 로그로 기록하고 검토한 교훈을 프로젝트 메모리로 남기는 도구예요. 세션 기록이 생기는 것과 다음 작업에서 쓸 기억으로 승인되는 것은 다른 단계예요. 이번에는 실제 대화 대신 합성 UI 작업 세션을 만들어 그 연결과 경계를 확인했어요.

실제 Beacon hooks·CLI·로컬 MCP 서버는 실행했어요. 입력은 Claude·Codex 형식의 테스트 payload이고 조회 클라이언트도 직접 쓴 JSON-RPC 코드예요. 실제 Claude Code·Codex 모델 앱을 실행하거나 기존 하네스에 MCP를 등록하지 않았어요. 자동 수집·자동 회상·학습 성과를 입증한 실험으로 읽으면 범위가 달라져요.

실행 버전은 릴리스1.3.68·bb827b99로 고정했어요. checksum을 비교하고 두 실행 파일만 작업 폴더에 풀었어요. 기본 installer·스킬 설치·Cloud 연결은 사용하지 않았어요. 가짜 HOME과 빈 config, 명시한 log 경로를 쓰고 기존 API 키도 환경에 넘기지 않았어요. 실제 모델과 evaluator 호출은0회예요.

1. **hook 입력**: 합성 세션을 재생해요
2. **공통 trace**: 하네스 표식을 남겨요
3. **후보·승인**: 사람이 교훈을 검토해요
4. **MCP 조회**: 같은 저장소에서 읽어요

### 두 하네스 형식이 같은 로그에 남았어요

A에는 Claude 형식 offline snapshot 세션과 Codex 형식 aria-label 세션을 넣었어요. 다른 B에는 garden fixture 세션을 넣었어요. Claude의 prompt-submit·stop, Codex의 직접 prompt 입력과 codex-assistant-response를 실행했어요. generic prompt adapter의 직접 호출을 실제 Codex 설치의 자동 동작으로 일반화하지 않았어요.

정규화된 하네스 이름은 claude\_code와 codex\_cli였어요. Claude trace에는 prompt·reply·완료3개, 두 Codex trace에는 각각 prompt·reply2개씩 모두7개 이벤트가 생겼어요. 같은 구조로 읽을 수 있으면서 원래 하네스와 세션 표식은 남았어요. 짧은 claude로 trace를 찾으면 not found였고 정규화된 ID를 써야 했어요.

후보 본문은 직접 작성했어요. 후보 생성 직후 approved list는 빈 배열이었고 approve에서 본문을 고치자 수정된 교훈이 memory에 들어갔어요. evidence에는 trace·event IDs가 붙었어요. 가짜 HOME이어도 원본에는 OS 사용자·호스트·절대 경로가 포함돼 공개본만 합성 표식으로 치환했어요. 개인 대화를 읽었다는 뜻은 아니에요.

*[그림] 실제 hook이 만든7개 이벤트와 승인 전후 결과예요. 입력과 MCP 클라이언트는 합성이에요.*

### 공유 조회는 됐고 권한 격리는 아니었어요

A의 승인 목록은2개, 다른 B는1개였어요. 두 테스트 MCP 클라이언트가 A에서 offline을 검색하면 양쪽 모두1개를 받았어요. 상대 하네스 형식의 trace에서 만든 교훈도 ID나 context로 읽을 수 있었어요. 같은 로컬 저장소를 하네스별 전용 기억으로 가르지 않는 경로는 확인했어요.

B에서 기본 offline 검색은0개였지만 project=A를 명시하면1개를 받았어요. A의 memory ID를 직접 넣은 get도 성공했어요. 프로젝트 scope는 작업 관련성을 줄이는 필터였고 접근 통제 장치가 아니었어요. 서로 다른 신뢰 수준의 데이터를 분리해야 한다면 메모리 저장소·프로세스 권한을 별도로 나눠야 해요.

C는 A와 같은 remote를 가진 다른 테스트 checkout이에요. CLI C는A와 같은2개를 읽었지만 MCP에 아직 기록되지 않은C 경로를 명시하면0개였어요. CLI는 Git metadata를 읽고 remote로 ID를 만들며, MCP 요청 경로는 저장된 알려진 경로로만 해석해요. A/src는A를 찾았어요. 경로 옵션이 모든 호출에서 같은 의미라고 가정하면 헷갈릴 수 있는 차이였어요.

*[그림] 실제 CLI·MCP의 범위 조회 결과예요. 명시 경로와ID 조회는 다른 프로젝트에서도 가능했어요.*

### 검토 수정과 승인 후 대체는 달랐어요

approve 시점의 본문 수정은 작동했어요. 하지만 이미 approved인 후보에 다시 approve --body를 넣으면 exit1과 is approved, not candidate 오류였어요. rejected 후보도 재승인되지 않았어요. 새 교훈을 만든 뒤 기존 기억을 대체하는 것과 같은 항목을 덮어쓰는 것을 구분해야 했어요.

memory delete는 지원되지 않는 명령인데 도움말과 exit0을 반환했어요. 바로 show를 다시 하니 항목은 그대로였어요. MCP delete\_memory는 unknown tool과 JSON-RPC -32000 오류였어요. 프로세스가 성공 코드로 끝났다는 사실만으로 삭제를 완료 처리하면 안 되는 실제 입력이었어요.

seed42를 넣은 새 교훈을 승인한 뒤 기존 후보를 supersede했어요. 검색에는 새 항목1개만 나오고 기존 ID의 get은 not found였어요. 다만 SQLite에는 memory 행4개·superseded1개가 남았고 원본 trace도 지워지지 않았어요. 파일 모드0600은 확인했지만 논리적으로 숨긴 것과 물리 소거·프로젝트별 권한 격리는 별개예요.

*[그림] 재승인 오류와 삭제 시도, supersede 뒤 남은 행을 실제로 확인했어요.*

### 자동 학습 비용과 로컬 시험을 섞지 않아요

평가 dry-run은 trace1개·예상 호출1회·기본 추정$0.00035를 표시했어요. 실제 결제나 이번 실행 비용은 아니에요. Jev·SubQ의 실제 평가와 자동 교훈 추출은 하지 않았어요. 수동 후보가 잘 조회됐다고 모델이 좋은 지식을 학습했다고 바꾸어 말하지 않아요.

로컬 서버는 도구11개를 알렸어요. 메모리 조회3종 외에 활동과 Intel 도구가 있어요. 이번에는 선택한 로컬 memory 경로만 실행했고 Intel 외부 조회·collector·Cloud forwarding은 사용하지 않았어요. 로컬 기억을 읽었다는 관측을 제품 전체의 모든 기능이 네트워크를 쓰지 않는다는 보장으로 넓히지 않았어요.

공개 replay.py는 새 빈 폴더만 받고 PATH·테스트 HOME·TMPDIR와 telemetry opt-out만 자식에 넘겨요. 입력·명령·응답과 치환된 로그, verify 코드를 함께 공개했어요. 바이너리는 재배포하지 않아요. 원본 DB와 OS 식별 메타데이터가 든 로그는 로컬 work에만 남겨요. 실제 네트워크 패킷 계측은 하지 않았어요.

1. **이번에 실행**: 수동 후보·검토·조회
2. **dry-run**: 평가 호출수·비용 미리보기
3. **실행하지 않음**: Jev·SubQ 실제 평가

### 마치며

조건부로 살펴볼 도구예요. 서로 다른 하네스 형식의 기록에서 사람이 승인한 교훈을 같은 저장소로 공유하는 흐름은 확인했어요. 실제 모델 앱에 붙이고 언제 어떤 기억을 불러오는지, 생산성이 나아지는지는 다음 검증이에요. 이번 입력은 작은 합성 세션3개라 일반 성능·품질로 확장하지 않아요.

실무에서는 무엇을 기록할지 먼저 정하고 검토 전 후보와 승인 기억을 구분해야겠어요. 같은 local store를 읽는 client는 프로젝트를 명시하거나 ID로 다른 기억을 조회할 수 있었어요. 프로젝트별 비밀을 나눠야 하는 요구라면 필터만 믿고 설치할 수 없어요. 기록·원본 보존·백업·소거 정책도 함께 정해야 해요.

검사 PASS는 관측한 실패와 보존이 재현됐다는 뜻이에요. 자동 학습·실제 앱 회상·다중 사용자·물리 삭제를 보장하는 점수가 아니에요. 기존 설정을 건드리지 않는 로컬 시험 자료부터 살펴보고 자신의 데이터 범위와 검토·조회 정책에 맞는지를 판단하는 데 이 글을 쓸 수 있겠어요.

1. **공유 메모리**: 로컬 경로는 확인했어요
2. **검토**: 후보의 근거를 읽어요
3. **범위**: 검색과 권한을 구분해요
4. **수명 주기**: 대체와 소거를 나눠요

### 써 보니

**된 것**

- 합성 hook의 실제 정규화·후보·승인
- 두 테스트 MCP client의 기억 공유
- 프로젝트·재승인·대체·삭제 경계

**안 된 것 · 아쉬운 것**

- 실제 하네스 앱의 자동 회상
- 실제 evaluator·자동 학습 품질
- 프로젝트 ACL·물리 소거 보장

### 어디에 써먹을 수 있을까

- **여러 하네스의 교훈을 공유할 때** [일부만 해 봤어요]: 합성 hook에서 만든 기억을 두 테스트 MCP client가 읽었어요. 실제 앱의 등록·자동 회상과 모델 활용은 미검증이에요.
- **기억의 검토 절차를 만들 때** [해 봤어요]: 후보·승인·본문 검토·거절·대체를 실행했어요. 승인 자체가 참인 지식을 보장하지 않아 근거 trace를 읽는 절차가 필요해요.
- **프로젝트를 오가며 검색할 때** [해 봤어요]: 기본 범위와 하위 경로 검색은 확인했어요. 다른 프로젝트의 명시조회도 가능해 권한 격리의 대체로 쓰면 안 돼요.
- **기억의 보존과 소거를 설계할 때** [아이디어]: 아이디어예요. 활성 기억과 원본 로그의 정책을 나눌 수 있겠어요. supersede는 행을 지우지 않아 별도 삭제 경로 확인이 필요해요.

### 바로 시작하려면

고정1.3.68 바이너리를 작업 폴더에 준비해요. 새 빈 output만 사용하며 기존 세션·하네스 설정은 사용하지 않아요.

```
python3 -I site/examples/agent-beacon-replay/replay.py --binaries work/agent-beacon/replay-bin --out work/agent-beacon/repro-new
```

## 세 줄 요약

- agent-beacon은 여러 하네스의 세션을 공통 로그로 모으고 검토한 교훈을 프로젝트 메모리로 저장해요. 기록·후보·승인·조회는 서로 다른 단계예요.
- 실제 바이너리에 Claude·Codex 형식의 합성 hook 입력을 넣었어요. 수동 승인한 메모리를 두 테스트 MCP 클라이언트에서 조회했지만 실제 모델 앱의 자동 수집·회상은 시험하지 않았어요.
- 프로젝트 범위는 검색 필터였고 권한 경계는 아니었어요. 승인 후 수정은 대체 흐름이 필요했고 supersede는 물리 삭제와 달랐어요.

> **주의: 실제 하네스 앱과 합성 재생을 구분해요**
>
> 이 글은 실제 Beacon hooks·CLI·로컬 MCP 서버를 실행했어요. 입력은 직접 만든 세 세션이고 MCP 클라이언트도 테스트 코드예요. Claude Code·Codex 모델 앱을 실행하거나 기존 대화·하네스 설정을 읽고 바꾸지 않았어요. 자동 학습 성과나 실제 앱의 자동 회상을 입증한 실험은 아니에요.

Claude Code에서 얻은 해결 방법을 Codex에서도 쓸 수 있다면 편하겠죠. 그런데 어디까지가 대화 기록이고 무엇이 다음 작업의 기억으로 승인되는지, 프로젝트를 바꾸면 무엇이 보이는지는 별도로 살펴봐야 해요. agent-beacon의 설명을 읽고 실제 대화 대신 합성 UI 작업 세션으로 이 경계를 확인했어요.

공개 [재현 설명](examples/agent-beacon-replay/README.md)과 [전체 실행 코드](examples/agent-beacon-replay/replay.py), [관측 결과](examples/agent-beacon-replay/result.json), [입력·명령·응답 기록](examples/agent-beacon-replay/commands-redacted.json)을 함께 두었어요. 호스트·사용자 메타데이터와 실행 경로는 합성 표식으로 치환했어요. 원본 DB와 원본 런타임 로그는 로컬 작업 폴더에만 남겼어요.

## 기록과 승인된 기억은 달라요

[고정한 릴리스 소스](https://github.com/Asymptote-Labs/agent-beacon/tree/bb827b99d0ef6089db2e9d6b5c959ed426cc6dd8)에서 Beacon은 여러 하네스의 prompt·reply·도구 활동을 공통 이벤트로 기록해요. 학습 경로는 그 기록을 평가하거나 사람이 읽고 후보를 작성한 뒤 검토·승인하는 흐름이에요. 승인된 프로젝트 메모리는 로컬 MCP의 search\_memory·get\_memory·get\_memory\_context에서 읽을 수 있어요.

세션이 기록됐다고 곧바로 기억 목록에 들어가는 것은 아니었어요. candidate는 아직 검토할 초안이고 memory list는 승인된 항목을 보여 줘요. 또 자동 평가기 호출과 사람이 교훈을 작성하는 경로도 달라요. 이번에는 후보 본문을 직접 작성했어요. 모델이 세션에서 좋은 교훈을 추출했다고 말하지 않아요.

## 설치 대신 바이너리와 테스트 폴더를 썼어요

| 항목 | 실제 실행 |
| --- | --- |
| Beacon / hooks | 1.3.68, bb827b99 |
| 고정 소스 | bb827b99d0ef6089db2e9d6b5c959ed426cc6dd8 |
| 바이너리 | darwin arm64 릴리스 tar |
| Python / MCP | 3.14.7 표준 라이브러리 / stdio JSON-RPC |
| 입력 | 합성 세션3개·프로젝트 메타데이터 A/B/C |
| 모델 / evaluator 호출 | 0회 / 0회 |

처음 읽은 main은 905fe197이었지만 실행 바이너리는 1.3.68이었어요. 버전이 섞이지 않게 클론도 v1.3.68 태그로 바꿨어요. 공식 릴리스 tar의 SHA-256을 checksums.txt와 비교한 뒤 beacon과 beacon-hooks 두 실행 파일만 work 안에 풀었어요. 압축 안 설치 프로그램이나 Homebrew·시스템 패키지는 실행하지 않았어요. 같은 다운로드 출처의 checksum은 파일 무결성 확인이며 독립적인 배포자 증명과는 구분해요.

이 구분은 기본 설치 흐름이 맡는 일이 넓어서 필요했어요. README에 따르면 대화형 설정은 Beacon Cloud를 미리 선택하고 Local 선택지도 제공해요. 확인하면 forwarding이 시작되며 스킬과 하네스 MCP 설정을 추가하는 경로도 있어요. 이번에는 endpoint install·mcp connect·skills install을 사용하지 않았어요. 기존 계정과 전역 설정을 건드리는 대신 가짜 HOME·빈 config·명시한 log 경로만 넘겼어요.

```
mkdir -p work/agent-beacon/replay-bin
tar -xzf work/agent-beacon/deeper/downloads/beacon.tar.gz \
  -C work/agent-beacon/replay-bin beacon beacon-hooks
python3 -I site/examples/agent-beacon-replay/replay.py \
  --binaries work/agent-beacon/replay-bin --out work/agent-beacon/repro-new
python3 -I site/examples/agent-beacon-replay/verify.py work/agent-beacon/repro-new
```

다운로드 URL과 고정 해시는 공개 README에 있어요. 실행 드라이버는 비어 있지 않은 출력 폴더를 거부해요. 각 자식 프로세스에는 PATH·테스트 HOME·TMPDIR, BEACON\_TELEMETRY=0·DO\_NOT\_TRACK=1만 넘겨 기존 API 키나 하네스 환경이 섞이지 않게 했어요. 그 외의 대화·세션 수집 경로를 자동 탐색하는 데몬은 시작하지 않았어요.

## 합성 hook 입력을 실제 공통 로그로 바꿨어요

A에는 Claude 형식의 offline snapshot 작업과 Codex 형식의 icon button 접근성 작업을 넣었어요. B는 다른 garden fixture 작업이에요. Claude에는 prompt-submit·stop을, Codex에는 직접 만든 prompt 입력과 codex-assistant-response를 호출했어요. 후자는 릴리스의 실제 Codex 응답 어댑터예요. 일반 prompt adapter를 직접 호출한 부분을 Codex가 평소 자동으로 그 hook을 호출한다는 증거로 넓히지 않았어요.

```
beacon-hooks --platform claude --log <run>/endpoint/logs/runtime.jsonl \
  --config <run>/config.json prompt-submit
# stdin 예시
{"session_id":"fb-claude","cwd":"<run>/project-a",
 "prompt":"Run offline fixtures for UI snapshots."}

beacon-hooks --platform codex --log <같은-log> \
  --config <같은-config> codex-assistant-response
# stdin에는 session_id·cwd·last_assistant_message를 넣어요.
```

*[그림] 실제 hook 바이너리가 만든 공통 이벤트와 승인 전후 결과예요. 입력과 MCP 클라이언트는 합성이며 모델 앱을 실행한 화면은 아니에요.*

로그에는 claude\_code 세션의 prompt.submitted·agent.message·tool.completed 세 개, codex\_cli 두 세션의 prompt.submitted·agent.message 두 개씩 모두 7개 이벤트가 생겼어요. 같은 형식으로 정규화됐지만 하네스 표식과 trace ID는 달랐어요. Claude trace는 `session:claude_code:fb-claude`예요. 처음에 짧은 claude 이름으로 찾자 trace not found가 났어요. 화면 이름과 정규화된 ID를 구분해야 했죠.

가짜 HOME이 기록 내용 전체를 익명으로 바꾸지는 않았어요. 원본 로그에는 OS의 사용자·호스트 메타데이터와 절대 프로젝트 경로가 포함됐어요. 실제 대화를 읽지는 않았지만 이 메타데이터도 공개 자료에 그대로 넣을 이유는 없어요. 그래서 공개 로그는 $RUN·synthetic-host·synthetic-user로 치환했고 원본을 수정한 내보내기임을 표시했어요. 개인 경로가 없다는 검사도 별도로 했어요.

## 후보를 검토할 때 본문을 고쳤어요

```
beacon memory candidates create --log-path <log> \
  --trace session:claude_code:fb-claude --kind workflow \
  --title "Offline snapshot workflow" --body "Draft: use offline fixtures." --json
beacon memory list --log-path <log> --json
# 관측: []
beacon memory candidates approve <candidate-id> --log-path <log> \
  --body "Run npm run check -- --offline for synthetic UI snapshots." --json
```

후보를 만든 직후 승인된 목록은 빈 배열이었어요. approve 시점에 본문을 더 구체적인 합성 명령으로 바꾸자 memory에는 수정된 본문이 들어갔어요. trace ID와 event IDs도 evidence에 붙었어요. 여기서 저장한 npm 명령은 테스트 교훈의 문자열이에요. 실제 UI 프로젝트에서 그 명령의 유효성을 검증했다는 뜻은 아니에요.

Codex 형식 trace에서도 별도 후보를 작성해 aria-label 교훈을 승인했어요. A의 승인 메모리는 두 개가 됐어요. 두 테스트 MCP 클라이언트는 서로 다른 clientInfo 이름으로 initialize한 뒤 같은 로컬 stdio 서버에 search\_memory를 호출했어요. 양쪽 모두 offline 메모리 한 개를 받았고 상대 trace에서 나온 교훈도 get\_memory나 context로 읽을 수 있었어요. 하네스 전용 저장소로 분리되지 않는 로컬 공유 경로는 확인한 셈이에요.

```
{"jsonrpc":"2.0","id":2,"method":"tools/call",
 "params":{"name":"search_memory","arguments":{"q":"offline"}}}
# 각 테스트 클라이언트의 관측: returned=1
# 실제 Claude Code/Codex 앱의 MCP 등록·자동 호출은 실행하지 않았어요.
```

## 프로젝트 범위는 어떤 경계일까요

*[그림] 실제 CLI와 MCP의 프로젝트 조회 결과예요. 같은 저장소를 읽는 신뢰된 로컬 클라이언트 사이의 필터이며 권한 격리는 아니었어요.*

A·B의 테스트 Git remote는 달라요. A의 CLI 목록은 2개, B는 1개였고 B에서 offline을 기본 검색하면 0개였어요. A/src라는 하위 경로를 명시하면 A에 속한 메모리 한 개를 찾았어요. 경로 범위를 지정해 현재 작업에 맞는 기억을 줄이는 동작은 작동했어요.

하지만 B 클라이언트에서 project=A를 명시하면 offline 한 개를 받았어요. A의 memory ID로 get\_memory를 직접 호출해도 성공했어요. 이 기능은 같은 로컬 저장소를 읽는 클라이언트의 검색 조건이었어요. 프로젝트마다 비밀을 분리하는 접근 통제 장치로 쓰면 안 돼요. 서로 다른 신뢰 수준을 격리해야 한다면 저장소·실행 권한의 분리가 별도로 필요해요.

C는 A와 경로는 다르지만 동일한 remote 문자열을 가진 테스트 checkout이에요. CLI C의 목록은 A와 같은 2개였어요. [프로젝트 ID 코드](https://github.com/Asymptote-Labs/agent-beacon/tree/bb827b99d0ef6089db2e9d6b5c959ed426cc6dd8/cli/beacon/internal/learning/store.go)는 remote가 있으면 그 값을 우선 해시해요. 반면 MCP에 아직 기록되지 않은 C 경로를 넘기면 0개였어요. 요청에서 온 경로는 저장된 프로젝트 경로로만 해석하고 파일시스템의 Git 설정을 다시 읽지 않기 때문이에요. CLI의 경로 해석과 MCP 경로 검색이 항상 같다고 가정하면 헷갈릴 수 있어요.

## 승인 후 수정과 삭제를 구분했어요

*[그림] 실제 재승인 오류·지원되지 않는 삭제 호출·대체 뒤 SQLite 행 수예요. 검색에서 사라짐과 물리 삭제는 달랐어요.*

이미 approved인 후보에 approve --body로 수정안을 넣자 exit 1과 `is approved, not candidate` 오류가 났어요. rejected인 후보도 다시 승인되지 않았어요. 검토 중 본문 수정은 가능했지만 승인한 항목을 같은 방식으로 덮어쓰는 기능은 아니었어요.

이번 버전의 memory delete는 더 주의할 결과였어요. 지원되는 명령이 아닌데도 도움말을 출력하고 exit 0으로 끝났어요. 바로 memory show를 다시 호출하니 항목이 남아 있었어요. 로컬 MCP의 delete\_memory는 unknown tool과 JSON-RPC -32000 오류였어요. exit code 하나만 보고 삭제가 끝났다고 처리하면 안 되는 입력이었어요.

```
beacon memory delete <memory-id>
# 관측: help 출력, exit 0, 실제 항목은 그대로

beacon memory candidates approve <새-후보> --log-path <log> --json
beacon memory candidates supersede <기존-후보> --replacement <새-memory-id> \
  --log-path <log> --reason "Synthetic replacement" --json
```

대체 흐름은 실제로 실행됐어요. seed 42를 추가한 새 교훈을 승인한 뒤 기존 후보를 supersede했어요. 이후 offline 검색은 새 항목 한 개만 주고 기존 ID의 get은 memory not found였어요. 다만 읽기 전용 SQLite 검사에서는 memory 행 4개와 superseded 행 1개가 남았어요. DB 권한은 0600이었어요. 논리적으로 활성 기억에서 빼는 것과 원본 흔적을 지우는 것은 달랐어요. trace JSONL도 이 작업으로 삭제되지 않았어요.

## 자동 평가를 돌렸다고 말하지 않아요

evaluations run --dry-run으로 Claude trace 하나를 미리 봤어요. 결과는 trace\_count=1·estimated\_calls=1·estimated\_cost\_usd=0.00035였어요. 설정의 기본 추정치이며 실제 청구나 실험 비용이 아니에요. 실제 evaluator와 모델 호출은 0회였어요. Jev·SubQ 제공자를 통한 실제 평가나 자동 후보 추출은 실행하지 않았어요.

로컬 MCP는 이번 버전에서 도구 11개를 알렸어요. 메모리 조회 세 종류 외에 활동 조회와 Intel 도구도 있었어요. 이번에는 선택한 로컬 memory 조회만 시험했고 Intel 외부 조회·daemon 수집·Cloud forwarding은 사용하지 않았어요. 로컬 메모리를 읽었다는 사실을 전체 제품의 모든 기능이 네트워크를 쓰지 않는다는 보장으로 넓히지 않았어요.

## 어디에 써먹을 수 있을까

### 여러 하네스의 교훈을 한곳에서 읽을 때

일부 해 봤어요. 두 하네스 형식의 합성 hook 이벤트에서 만든 승인 메모리를 두 테스트 클라이언트가 읽었어요. 실제 앱에 MCP를 붙이고 모델이 적절한 순간에 회상하는 동작은 다음 검증 범위예요. 설정을 설치하기 전에 이 로컬 경로부터 확인할 수 있어요.

### 잘못된 기억의 검토 절차를 만들 때

해 봤어요. 후보가 승인 전에는 목록에 없고 승인할 때 본문을 고치고 거절하거나 대체하는 흐름을 실행했어요. 승인은 내용이 참이라는 자동 판정이 아니에요. 근거 trace를 사람이 다시 확인하는 절차가 필요해요.

### 프로젝트를 오가며 기억을 줄일 때

해 봤어요. 기본 범위와 하위 경로 필터를 확인했고 같은 remote의 checkout·MCP 경로 해석 차이도 봤어요. 권한 격리 대신 작업 관련성을 줄이는 용도로 이해해야 해요. 저장소를 함께 읽을 수 있는 클라이언트는 명시 조회로 다른 프로젝트를 볼 수 있었어요.

### 학습 메모리의 수명 주기를 설계할 때

아이디어예요. 활성 검색과 원본 증거의 보존·삭제 정책을 나눠 운영할 수 있겠어요. 이번 supersede는 행을 지우지 않았어요. 프로젝트 삭제 요청이나 민감 정보 소거까지 필요하다면 제품의 실제 삭제 경로와 백업·로그 정책을 별도로 확인해야 해요.

## 마치며

조건부로 살펴볼 도구예요. 여러 형식의 기록을 공통 trace로 읽고 사람이 승인한 기억을 공유하는 로컬 흐름은 확인했어요. 실제 모델이 좋은 기억을 골라 생산성을 높인다는 주장은 이번 실험으로 뒷받침하지 않아요. 프로젝트 필터·권한·논리 대체·물리 삭제를 나눠 보면 어떤 범위부터 검증해야 하는지가 더 분명해져요.

## 부록 실행 범위와 남긴 파일

클론은 repos/agent-beacon 약112MB, 실행 파일 두 개는 work/agent-beacon/deeper/bin 약58MB, 완성한 테스트 run은 약272KB였어요. 원본 대화 대신 합성 prompt·reply를 썼고 기존 하네스 설정과 기존 세션은 열지 않았어요. 서비스·collector·HTTP 서버는 띄우지 않았고 stdio MCP 자식 프로세스는 요청 뒤 종료했어요. 허용 캐시 외에 폴더 밖으로 설치한 도구나 설정은 없어요.

재현 코드는 Python 표준 라이브러리만 쓰고 실행 바이너리는 재배포하지 않아요. 공개 로그는 메타데이터를 치환한 내보내기예요. 실제 앱 연결·자동 학습·대량 trace·다중 사용자·네트워크 패킷 계측·물리 소거는 미검증이에요. [검사 PASS](examples/agent-beacon-replay/verify.txt)는 이 합성 입력의 보존과 실패 경계를 재현했다는 뜻이며 범용 정확도 점수가 아니에요.
