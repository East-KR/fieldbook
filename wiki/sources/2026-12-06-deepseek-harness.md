---
name: 2026-12-06-deepseek-harness
description: "원문 글: deepseek-harness 플러그인의 실행 경계. 설정 덤프와 두 파일 정리로 살펴본 플러그인의 성공·실패 조건"
metadata:
  type: "article"
  title: "deepseek-harness 플러그인의 실행 경계"
  date: "2026-12-06"
  repo: "deepseek-ai/deepseek-harness"
  tags: ["AI", "에이전트", "플러그인"]
  reading_minutes: 10
  byline: "github.com/deepseek-ai/deepseek-harness 읽는 데 10분 dsh 0.2.3-alpha.4 · Cordis 4.2.0-alpha.3"
  human_page: "../../site/2026-12-06-deepseek-harness.html"
---

# deepseek-harness 플러그인의 실행 경계

설정 덤프와 두 파일 정리로 살펴본 플러그인의 성공·실패 조건

## 요약

실제 dsh 설정 CLI와 Cordis 자작 플러그인을 실행했어요. JSON·문서 정리는 고정 코드였고 모델 호출은 0회예요.

**판정: 상태와 산출물도 함께 확인해요** 설정·플러그인 실험에는 쓸 만했어요. 자율 개발·제공자 연결·격리·장기 운영을 검증한 판정은 아니에요.

### 어떻게 동작하나요

1. **설정 출력**: dsh CLI
2. **자작 플러그인**: Cordis 실행기
3. **고정 두 파일**: 검사·쓰기·반복
4. **성공 판정**: 상태·오류·해시

### 모델 없이 플러그인의 계약을 봤어요

deepseek-harness는 에이전트를 플러그인으로 조합하는 개발자 미리보기예요. 아래의 Cordis는 플러그인 활성화와 서비스 연결을 맡아요. 이번에는 완성된 에이전트 대신 dsh의 설정 출력과 같은 설치의 Cordis 최소 실행기를 따로 돌렸어요. 모델이 무슨 도구를 고르는지보다 설정과 시작 조건이 실제로 어떤 효과를 내는지 확인하고 싶었어요.

과제는 새로 쓴 JSON 한 개와 짧은 문서 한 개예요. JSON 키 정렬과 줄 끝 공백 정리는 바이트 단위로 정답을 정할 수 있어 모델 응답의 변동 없이 실행기만 관찰하기 좋았어요. 정리 알고리즘과 세 플러그인은 직접 작성했어요. 모델이 코드를 생성하거나 수정에 성공했다는 사례로 읽으면 범위를 벗어나요.

기존 계정·세션·설정은 읽지 않았어요. 가짜 HOME·DSH\_HOME·TMPDIR를 두고 자격 증명 변수도 넘기지 않았어요. 이 조건은 개인 자료와 분리하기 위한 선택이며 OS 격리를 뜻하지는 않아요. 일반 JavaScript 플러그인에 허용된 파일 접근 자체를 막는 샌드박스 실험은 아니에요.

1. **합성 JSON**: 키 순서를 바꿔요
2. **합성 문서**: 줄 끝을 정리해요
3. **직접 쓴 코드**: 정답을 고정해요
4. **실제 실행기**: 상태를 관찰해요

### 버전과 설치 경로를 먼저 분리했어요

Node 요구는 ^24.22.3 또는 >=26.13.1이에요. 기존 Node 22.23.3과 24.18.0을 바꾸는 대신 작업 폴더에 공식 24.22.3 바이너리를 준비했어요. 같은 배포의 SHA-256 목록과도 대조했어요. 운영체제와 아키텍처가 달라지면 바이너리와 의존성 설치를 다시 확인해야 해요. 다른 환경의 성공까지 이번 실행으로 보장하지는 않아요.

소스 루트 postinstall은 lefthook을 설정하므로 실행하지 않았어요. npm 배포를 작업 폴더에 ignore-scripts로 설치했으며 654개 패키지에 약 1분이 걸렸어요. 읽은 소스와 npm 버전은 별도로 기록했어요. npm 메타데이터에 gitHead가 없어 같은 버전 표기만으로 동일한 소스 바이트라고 단정할 수 없었거든요.

실제 실행에는 Cordis 4.2.0-alpha.3과 Schemastery 3.20.0-alpha.3이 포함됐어요. loader·include는 1.2.0-alpha.3이에요. lock과 npm integrity를 공개해 설치 쪽의 식별자를 남겼어요. 서버·웹 UI·전체 headless 에이전트는 실행하지 않았고 설정 모드와 자작 플러그인만 관찰했어요.

**읽은 소스**

- SHA da0d9842537f4ce472691d53ad9467eaa5a0b0a8
- MIT · 개발자 미리보기
- 루트 postinstall은 실행하지 않음

**실제로 실행한 배포**

- dsh 0.2.3-alpha.4 · 공개 npm lock
- Node 24.22.3 · macOS arm64
- npm gitHead 없음 · 소스 동일성 미확정

### 설정 교체와 불완전 스키마가 보였어요

처음 dump-config-schema만 주면 profile이 필요해 exit 1이었어요. headless를 붙이면 JSON은 출력됐지만 여전히 exit 1이었어요. x-cordis.complete가 false이고 skillsUrls 항목의 변환 콜백 검증을 스키마로 투영하지 못했다는 경고가 있었어요. 종료 코드가 실패라고 stdout까지 없다고 생각하면 진단에 쓸 결과를 놓칠 수 있어요.

기본 agent-instructions의 maxBytes는 65536이었어요. 첫 patch는 128과 instructionFileCandidates의 FIXTURE.md를 줬고 다음 patch는 256만 줬어요. 최종 덤프에서 앞 후보 목록이 사라졌어요. config 전체를 교체하는 계약이라 작은 변경 파일도 앞에서 넣은 설정을 없앨 수 있었어요. 여러 파일을 겹칠 때 최종 덤프를 남길 이유가 생겼어요.

이 결과는 CLI가 어떤 최종 설정을 출력했는지 확인한 것이에요. 후보 파일을 모델이 읽었는지, 명령문이 실제 요청에 포함됐는지까지 검사한 것은 아니에요. 스키마도 런타임 의존성과 표현식을 모두 보장하지 않아요. 구성 출력과 에이전트 실행을 분리해서 봐야 뒤의 미검증 구간이 남아 있는지 알 수 있어요.

*[그림] 실제 CLI 출력의 설정 교체와 스키마 경고를 정리한 그림이에요. 제품 UI는 아니에요.*

### 검사와 쓰기를 나눠 실제 파일을 봤어요

formatter는 fixtureFormatter 서비스를 등록하고 consumer는 inject로 그 서비스를 받아 실행해요. 기본 write=false에서는 두 파일이 변경 예정이어도 원본 해시가 그대로였어요. write=true를 주면 JSON은 a 다음 z 순서와 들여쓰기 2칸으로 바뀌고 문서는 CRLF가 LF로 바뀌며 줄 끝 공백이 없어졌어요. 완료 보고 파일에도 실제 해시를 기록했어요.

그 결과에 다시 실행하면 변경 예정도 0개이고 해시도 그대로였어요. 소비자를 제공자보다 앞에 등록해도 서비스가 준비된 뒤 동일한 결과가 나왔어요. 배열에 적은 위치가 곧 활성화 순서를 의미하지 않았어요. 이 작은 사례에서는 선언한 의존성이 실제 시작 시점을 정하는 동작을 확인했어요.

정리 품질의 우위나 큰 파일 처리 성능을 잰 실험은 아니에요. Markdown 끝 두 칸은 강제 줄바꿈 의미가 있을 수 있어 모든 문서에 그대로 적용하면 안 돼요. 두 입력에서 합의한 규칙의 변경만 확인했어요. 정리 자체만 필요하면 독립 스크립트로도 충분하고 여기서는 서비스 연결과 설정의 효과를 보는 데 의미가 있었어요.

*[그림] 동일한 두 합성 입력의 검사·쓰기·반복 결과예요. 변경 파일 수와 SHA-256을 함께 확인했어요.*

### 실패를 종료 코드 하나로 판단할 수 없었어요

제공자를 빼면 소비자는 PENDING이고 보고 파일은 없었어요. indent에 wide라는 문자열을 주면 formatter가 FAILED이고 소비자는 기다렸어요. JSON을 {oops로 깨뜨리면 consumer가 FAILED였어요. 세 경우 모두 입력 해시는 유지됐지만 프로세스는 0으로 끝났어요. 완료 여부는 기대 산출물과 상태를 함께 읽어야 했어요.

관찰자는 공개 fiber.await()로 시작 오류를 읽었어요. 잘못된 설정은 expected number but got wide, 깨진 입력은 JSON 위치 오류로 구분됐어요. 상태와 오류를 출력하지 않으면 아무 작업도 하지 않은 실행을 성공으로 셀 수 있겠더라고요. 이 결과는 최소 Cordis 실행기의 관찰이며 전체 dsh headless도 같은 종료 정책이라고 일반화하지 않아요.

잘못된 JSON에서 두 파일이 안 바뀐 것은 자작 코드가 변환 계획을 모두 계산한 뒤 쓰기 때문이에요. Cordis의 트랜잭션이나 롤백 보장을 입증하지 않았어요. 쓰기 도중 디스크 오류가 나는 경우는 여전히 별도예요. 입력 오류를 누가 거부하고 어떤 코드가 원본을 유지했는지 구분해야 보호 범위를 과장하지 않을 수 있어요.

*[그림] 세 실패 조건 모두 최소 실행기는 exit 0이었어요. 플러그인 상태와 기대 보고 파일은 달랐어요.*

### 자율 개발 성능은 다음 검증으로 남겼어요

기본 덤프에는 DeepSeek 제공자와 DEEPSEEK\_API\_KEY 참조가 있어요. 공식 문서는 API 키와 호환 API 설정도 설명해요. 이번에는 유료 API·새 키·계정 연결을 쓰지 않았고 실행 가능한 로컬 모델도 확인하지 않았어요. 그래서 모델 품질·자동 수정 성공률·제공자 호환성을 평가하지 않아요. 로컬 모델을 지원하지 않는다고 판정한 것도 아니에요.

공식 안전 안내는 개발자 미리보기이며 격리를 보장하지 않는다고 밝혀요. 플러그인은 OS 사용자 권한으로 실행돼요. 가짜 HOME이나 고정 파일 목록만으로 외부 코드를 안전하다고 볼 수는 없어요. 기존 자료 없는 환경과 검토한 플러그인부터 시작하고 설정 출력·상태·산출물을 함께 읽는 절차가 필요해요.

조건부로 살펴볼 만한 플러그인 실험 환경이라고 판단했어요. 두 파일 정리와 의존성 활성화는 직접 봤지만 HMR·장기 세션·웹 UI·승인 흐름은 미검증이에요. 공개 재현 자료로 작은 입력을 다시 돌리고 자신에게 필요한 모델·권한·운영 검증을 뒤에 붙일 수 있어요. exit 0 한 줄보다 이 기록이 실무 도입 판단에 도움이 됐어요.

1. **완료된 범위**: 설정·자작 플러그인
2. **출력 확인**: 해시·상태·오류
3. **미검증**: 모델·승인·운영
4. **조건부 판단**: 작은 실험부터

### 써 보니

**된 것**

- 실제 설정 덤프와 전체 config 교체
- 두 파일 검사·쓰기·반복과 의존성
- 누락·설정·입력 오류의 상태 확인

**안 된 것 · 아쉬운 것**

- 모델의 자율 수정과 제공자 연결
- 웹 UI·승인·HMR·장기 운영
- OS 격리·처리량 비교

### 어디에 써먹을 수 있을까

- **설정 변경을 리뷰할 때** [해 봤어요]: 실제로 해 봤어요. 기본값과 여러 patch의 최종 덤프를 비교해 사라진 항목을 찾았어요. 모델에 도착하는 명령문까지 확인한 것은 아니에요.
- **팀 플러그인의 시작 조건을 배울 때** [해 봤어요]: 실제로 해 봤어요. 소비자 순서를 뒤집고 제공자를 빼서 ACTIVE와 PENDING을 구분했어요. 장기 운영과 재시작 안정성은 별도예요.
- **파일 정리를 CI에 붙일 때** [일부만 해 봤어요]: 일부만 해 봤어요. 합성 두 파일의 검사·쓰기·반복 결과와 실패 상태를 읽었어요. CI 실행이나 전체 headless의 종료 정책은 시험하지 않았어요.
- **모델 자동 수정을 도입할 때** [아이디어]: 아이디어예요. 고정 변환과 산출물 검사를 먼저 정한 뒤 모델 연결을 붙이는 순서를 생각해 볼 수 있어요. 모델 품질과 승인 흐름은 미검증이에요.

### 설치 전에 알아 둘 것

- [중간] 개발자 미리보기예요. 가짜 HOME은 OS 샌드박스가 아니에요. 플러그인 코드와 설치 스크립트를 먼저 검토하세요.

### 바로 시작하려면

공개 README의 Node·npm lock 설치를 먼저 따르세요. 빈 출력 폴더와 가짜 HOME에서 자작 플러그인만 실행해요.

```
python3 -I site/examples/deepseek-harness-replay/replay.py --node "$NODE_BIN/node" --runtime "$RUNTIME" --out "$NEW_RUN"
python3 -I site/examples/deepseek-harness-replay/verify.py --run "$NEW_RUN"
```

**세 줄 요약**

- deepseek-harness는 Cordis 플러그인으로 에이전트 구성을 조합하는 개발자 미리보기예요. 실제 dsh CLI의 설정 덤프와 자작 로컬 플러그인을 실행했어요.
- 합성 JSON·문서를 검사하고 실제로 정리했어요. 의존 서비스가 늦게 와도 실행됐지만 서비스 누락·잘못된 설정·잘못된 JSON에서는 exit 0이어도 작업이 끝나지 않았어요.
- 모델 호출은 0회예요. 설정·플러그인 생명주기만 부분 검증했으며 자율 개발 성능, 제공자 연결, 격리와 장기 운영은 판정하지 않아요.

실제로 실행한 범위는 dsh 0.2.3-alpha.4의 설정 출력과 같은 설치에 포함된 Cordis의 최소 플러그인 실행기예요. 정리 코드는 직접 썼어요. 모델이 파일을 고르거나 수정한 실험은 하지 않았고 기존 사용자 설정·세션·계정도 읽지 않았어요.

## 설정이 맞으면 작업도 끝날까요

개발 도구에 작은 확장 기능을 붙일 때는 무엇을 실행할지보다 언제 실행됐는지가 더 어려울 때가 있어요. 플러그인을 등록했는데 필요한 서비스가 아직 없거나 설정이 다른 파일에 덮이면 조용히 아무 일도 안 할 수 있거든요. deepseek-harness의 플러그인 구조를 보고 이 경계를 직접 확인하고 싶었어요.

과제는 두 파일로 좁혔어요. 새로 쓴 JSON의 키를 정렬하고 짧은 문서의 줄 끝 공백을 지워요. 모델 없이도 정답을 바이트 단위로 정할 수 있어 실행기와 설정의 영향을 따로 보기 좋았어요. 정상 실행뿐 아니라 제공 서비스 누락과 입력 오류도 같은 틀에서 비교했죠.

## 작업을 플러그인으로 조합해요

공식 [README](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/README.md)는 도구·모델·실행 흐름을 플러그인으로 조합하는 하네스를 설명해요. 그 아래 Cordis는 플러그인을 활성화하고 필요한 서비스를 연결하는 실행 틀이에요. 플러그인은 `apply(ctx, config)`로 시작하고 `inject`로 필요한 서비스를 선언해요. 서비스가 준비돼야 소비자가 시작되는 구조죠.

이 글에서는 완성된 에이전트를 통째로 띄우지 않았어요. 설정을 읽는 dsh CLI와 Cordis 최소 실행기를 나눠 돌렸어요. 후자는 배포 패키지의 실제 Cordis를 사용하지만 에이전트의 모델 루프·도구 승인·세션 관리까지 실행한 것은 아니에요. 플러그인 구조가 개발 과제에서 어떤 계약을 갖는지 확인한 부분 사용기예요.

## 기존 Node를 바꾸지 않고 준비했어요

소스의 Node 요구는 `^24.22.3 || >=26.13.1`이에요. 있던 Node 22.23.3과 24.18.0은 이 범위 아래라 쓰지 않았어요. 작업 폴더에 공식 Node 24.22.3 darwin-arm64 바이너리를 풀고 같은 배포의 SHA-256 목록과 대조했어요. macOS arm64에서만 실행했으므로 다른 운영체제의 설치 결과는 미검증이에요.

소스 루트의 postinstall은 lefthook 설정을 실행해요. 소스 빌드 대신 npm의 `@deepseek-ai/dsh@0.2.3-alpha.4`를 작업 폴더에 설치했고 lifecycle script는 `--ignore-scripts`로 생략했어요. 실제 설치는 654개 패키지에 약 1분이 걸렸어요. 전역 Node나 에이전트 설정을 바꿀 필요는 없었고요.

읽은 소스 SHA는 `da0d9842537f4ce472691d53ad9467eaa5a0b0a8`이에요. npm 메타데이터에는 gitHead가 없어서 같은 버전 번호만으로 두 산출물이 동일하다고 보지는 않았어요. 공개 lock과 npm integrity를 실제 실행 쪽 식별자로 남겼어요. 실험은 가짜 HOME·DSH\_HOME·TMPDIR와 자격 증명 변수를 넘기지 않는 환경에서 실행했어요.

## 설정 출력부터 경계가 보였어요

처음 `--dump-config-schema`만 주니 profile이 필요하다는 오류로 exit 1이었어요. `headless`를 붙인 다음에는 JSON 스키마가 나왔지만 여전히 exit 1이었어요. 원인은 출력 실패가 아니라 `x-cordis.complete=false`와 변환 콜백 검증을 투영하지 못했다는 경고였어요. stdout을 버렸다면 유용한 결과도 놓쳤겠죠.

```
node "$CLI" --dump-config-schema
node "$CLI" headless --dump-config-schema
node "$CLI" headless --dump-default-config
node "$CLI" headless --patch one.yml --patch two.yml --dump-config
```

*실행 결과*

```
schema_without_profile: exit 1
schema: exit 1, valid JSON, x-cordis.complete=false
warning: config/skillsUrls/items: transform callback validation and normalization are not executed or projected
```

이어서 같은 `agent-instructions` ID를 두 번 패치했어요. 첫 파일은 maxBytes 128과 FIXTURE.md 후보를 주고 둘째 파일은 maxBytes 256만 줬어요. 기본값 65536이 128·256으로 바뀐 것까지는 예상대로였어요. 두 번째 출력에는 첫 파일의 명시적 후보 목록도 사라졌더라고요.

```
# one.yml
- id: agent-instructions
  config:
    maxBytes: 128
    instructionFileCandidates: [FIXTURE.md]

# two.yml
- id: agent-instructions
  config:
    maxBytes: 256
```

*[그림] 실제 dsh 출력으로 정리한 설정 교체와 스키마 경고예요. 제품 UI 캡처는 아니에요.*

소스 [스키마 출력 코드](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/apps/cli/src/dump-config-schema.ts)는 불완전하면 exitCode를 1로 정해요. 설정 주석과 [구성 문서](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/docs/user/develop/basic/config.md)도 patch config의 전체 교체를 설명해요. 이번에는 덤프에서 그 계약까지 봤어요. 후보 목록이 최종 모델 입력에 어떻게 적용되는지는 별도 실행이 필요해요. 덤프에서 키가 사라졌다는 사실을 명령문이 모델에 도착했다는 결과로 읽으면 안 돼요.

## 두 파일을 검사하고 정리했어요

이제 모델 제공자가 없는 최소 Cordis로 옮겼어요. formatter.mjs가 `fixtureFormatter` 서비스를 등록하고 consumer.mjs가 `inject=["fixtureFormatter"]`로 받아 실행해요. diagnose.mjs는 실행 상태와 시작 오류를 읽는 작은 관찰자예요. 세 파일 모두 공개했고 딱 두 합성 입력만 읽도록 직접 작성했어요.

```
records.json bytes: {"z":2,"a":1}
NOTES.md bytes: # Fixture  \r\n\r\nKeep cards tidy.   \r\n

# cordis.yml
- name: ./formatter.mjs
  config:
    write: true
- name: ./consumer.mjs
- name: ./diagnose.mjs
```

설정 스키마에는 write의 기본값 false, indent의 기본값 2와 허용 범위 1~4를 줬어요. write를 생략한 검사 모드는 두 파일 모두 would\_change=true지만 실제 SHA-256은 그대로였어요. write=true로 바꾸니 JSON은 a·z 순서와 들여쓰기 2칸으로 바뀌고 문서는 CRLF가 LF로 바뀌면서 줄 끝 공백이 없어졌어요.

*실행 결과*

```
{
  "a": 1,
  "z": 2
}

# Fixture

Keep cards tidy.
```

| 사례 | 변경 예정 파일 | 실제 바뀐 파일 | 완료 보고 |
| --- | --- | --- | --- |
| 기본 검사 | 2 | 0 | 있음 |
| write\_enabled | 2 | 2 | 있음 |
| write\_repeat | 0 | 0 | 있음 |
| consumer\_first | 2 | 2 | 있음 |

*[그림] 같은 고정 입력의 실제 파일 해시와 출력이에요. 정리 알고리즘은 자작 코드이고 모델 호출은 0회예요.*

한 번 정리한 파일에 같은 작업을 반복하니 would\_change도 0개이고 해시도 그대로였어요. 이 두 입력에서는 멱등적이었어요. JSON 배열 순서는 보존하는 코드지만 복잡한 데이터 전체를 시험하지는 않았어요. Markdown 줄 끝 두 칸에는 강제 줄바꿈 의미가 있을 수 있으므로 이 규칙을 모든 문서에 그대로 적용하면 안 돼요. 우리 샘플의 정리 규칙을 먼저 합의한 실험이에요.

등록 순서도 뒤집어 봤어요. 소비자를 앞에 놓아도 서비스가 준비된 뒤 실행돼 동일한 정리 결과가 나왔어요. 단순 배열 순서보다 inject 의존성이 활성화 시점을 정한 거예요. 설정 조합에서 파일 순서와 플러그인의 실제 시작 순서를 구분할 근거가 생겼어요.

## exit 0이어도 완료는 아니었어요

서비스 제공자를 빼면 소비자는 PENDING에 남았어요. `indent: wide`를 주면 formatter가 FAILED이고 소비자는 PENDING이었어요. JSON을 `{oops`로 바꾸면 consumer가 FAILED였어요. 세 경우 모두 결과 보고 파일이 없고 입력 해시도 그대로였는데 최소 실행기 프로세스는 exit 0으로 끝났어요.

*실행 결과*

```
missing_provider: consumer=PENDING, report=false, exit=0
invalid_config: formatter=FAILED, consumer=PENDING, exit=0
invalid config: $.indent expected number but got wide
invalid_json: consumer=FAILED, report=false, exit=0
Expected property name or '}' in JSON at position 1 (line 1 column 2)
```

*[그림] 실제 누락·잘못된 설정·깨진 입력 결과예요. 관찰자가 fiber.await()로 읽은 오류도 함께 남겼어요.*

Cordis의 설치된 [Fiber 구현](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/vendor/cordis/src/fiber.ts)과 API를 대조했어요. 상태 0은 PENDING, 2는 ACTIVE, 3은 FAILED예요. 공개 메서드 `fiber.await()`는 시작 오류를 다시 던져 주므로 관찰자가 이 값을 잡아 기록했어요. 플러그인 실행 여부와 기대 산출물을 확인하는 종료 정책이 자동화 쪽에 필요하겠더라고요. 전체 dsh headless의 오류 처리도 이와 같다고 일반화하지는 않아요.

깨진 JSON에서 두 입력이 안 바뀐 것은 우리 정리 코드가 두 파일의 변환 계획을 모두 계산한 뒤 쓰기 때문이에요. Cordis가 파일 트랜잭션이나 자동 롤백을 보장했다는 뜻은 아니에요. 두 번째 파일을 쓰다가 디스크 오류가 나는 경우까지 막는 구현도 아니고요. 오류가 어느 층에서 나고 어떤 층이 보호한 것인지 나눠 읽어야 해요.

## 모델 연결과 실행 권한은 따로 봐야 해요

기본 설정 덤프에는 DeepSeek 제공자와 `DEEPSEEK_API_KEY` 참조가 있어요. [공식 제공자 문서](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/docs/user/guide/providers.md)는 API 키와 호환 API 설정 경로도 설명해요. 이번에는 새 키나 유료 API를 쓰지 않았고 연결 가능한 로컬 모델도 확인하지 않았어요. 그래서 답변 품질·도구 선택·자동 수정 성공률이나 실제 제공자 오류는 미검증이에요. 로컬 모델을 지원하지 않는다는 결론도 내리지 않아요.

공식 [안전 안내](https://github.com/deepseek-ai/deepseek-harness/blob/da0d9842537f4ce472691d53ad9467eaa5a0b0a8/SAFETY.md)는 개발자 미리보기이고 격리를 보장하지 않는다고 밝혀요. 이번 플러그인도 일반 JavaScript로 OS 사용자의 파일 접근 권한을 갖고 실행됐어요. 가짜 HOME과 고정 파일 목록은 기존 자료를 읽지 않기 위한 실험 조건이며 OS 샌드박스가 아니에요. 공개된 플러그인이라도 설치 스크립트와 읽기·쓰기 범위를 검토할 필요가 있어요.

## 써 보니 판단이 달라졌어요

설정 덤프와 작은 서비스 주입 실험은 모델 없이도 개발 환경을 점검하는 데 쓸 만했어요. 잘못된 값이 시작 전에 거부되는 장면과 의존성을 기다리는 장면을 직접 나눠 봤거든요. 반면 설정 전체 교체와 exit 0의 의미를 모르면 자동화에서 성공을 잘못 집계하기 쉬웠어요. 스키마도 불완전 표식을 함께 읽어야 했고요.

같은 두 파일을 정리하는 목적만 있다면 독립 스크립트가 더 적은 구성으로 끝나요. 여기서 얻은 것은 정리 품질의 우위가 아니라 서비스 의존성과 설정 교체를 실험할 수 있다는 점이에요. 기존 agent-beacon은 기억 후보와 조회 범위를 다룬 도구라 이 결과만으로 대체 관계를 매기지 않았어요. 모델 자율성이나 다른 코딩 도구와 속도 순위도 비교하지 않아요.

## 어디에 써먹을 수 있을까요

### 설정 변경을 리뷰할 때

실제로 해 봤어요. 기본값과 여러 patch의 최종 덤프를 비교해 사라진 항목을 찾았어요. 모델에 도착하는 명령문까지 확인한 것은 아니에요.

### 팀 플러그인의 시작 조건을 배울 때

실제로 해 봤어요. 소비자 순서를 뒤집고 제공자를 빼서 ACTIVE와 PENDING을 구분했어요. 장기 운영과 재시작 안정성은 별도예요.

### 파일 정리를 CI에 붙일 때

일부만 해 봤어요. 합성 두 파일의 검사·쓰기·반복 결과와 실패 상태를 읽었어요. CI 실행이나 전체 headless의 종료 정책은 시험하지 않았어요.

### 모델 자동 수정을 도입할 때

아이디어예요. 고정 변환과 산출물 검사를 먼저 정한 뒤 모델 연결을 붙이는 순서를 생각해 볼 수 있어요. 모델 품질과 승인 흐름은 미검증이에요.

## 마치며

조건부로 살펴볼 만한 플러그인 실험 환경이었어요. 두 파일의 정리와 의존성 활성화는 성공했지만 모델 기반 개발 도구의 완성도까지 확인한 사용기는 아니에요. 시작할 때는 설정 덤프를 보존하고 플러그인 상태·오류·산출물 검사를 함께 두는 편을 권해요. exit 0 하나보다 이 기록들이 실제로 무슨 일이 일어났는지 더 잘 설명해 줬어요.

## 부록 실행과 재현 자료

소스는 MIT이고 관찰 시 별 291,264개였어요. 출처 스냅샷과 npm 배포의 연결은 확정하지 않았어요. 실행 환경은 Node 24.22.3, dsh 0.2.3-alpha.4, Cordis 4.2.0-alpha.3, Schemastery 3.20.0-alpha.3, loader·include 1.2.0-alpha.3이에요. 모델 API 호출·새 키·결제는 모두 0이에요. 패키지를 받는 네트워크와 모델 호출은 다른 비용이에요.

공개 [재현 안내](examples/deepseek-harness-replay/README.md)에는 빈 runtime 설치부터 실행·검사까지 있어요. [formatter.mjs](examples/deepseek-harness-replay/formatter.mjs) · [consumer.mjs](examples/deepseek-harness-replay/consumer.mjs) · [diagnose.mjs](examples/deepseek-harness-replay/diagnose.mjs) · [replay.py](examples/deepseek-harness-replay/replay.py) · [verify.py](examples/deepseek-harness-replay/verify.py)를 먼저 읽어 보세요. [result.json](examples/deepseek-harness-replay/result.json) · [commands.json](examples/deepseek-harness-replay/commands.json) · [states.json](examples/deepseek-harness-replay/states.json) · [schema.json](examples/deepseek-harness-replay/schema.json)에는 실제 출력과 오류가 있고 [package-lock.json](examples/deepseek-harness-replay/package-lock.json)으로 설치 의존성을 고정했어요.

```
python3 -I site/examples/deepseek-harness-replay/replay.py \
  --node "$NODE_BIN/node" --runtime "$RUNTIME" --out "$NEW_RUN"
python3 -I site/examples/deepseek-harness-replay/verify.py --run "$NEW_RUN"
```

runner는 비어 있지 않은 출력 폴더를 거부해요. 공개 verify.py만 실행하면 보존된 결과를 검사하고 --run을 주면 새 실행 결과를 검사해요. 로그의 write 사례는 쓰기 직전의 추가 검사이며 실제 쓰기는 write\_enabled예요. write\_repeat는 같은 폴더를 다시 정리하는 의도적인 반복이고 다른 사례는 별도 폴더예요. 시간은 한 로컬 입력의 벽시계 기록으로 처리량 벤치마크가 아니에요.

캐시 밖에 남긴 자료는 Fieldbook 내부 repos/deepseek-harness 305,484KiB, work/deepseek-harness/deeper/node 204,220KiB, runtime 741,880KiB와 실험 로그·입력이에요. 실행 중 native-addon loader가 패키지의 모듈을 가짜 TMPDIR 아래 풀었어요. Node 압축 파일과 checksum도 work에 보관했어요. 추가로 deeper/home의 설치 캐시는 336,328KiB, downloads는 54,404KiB, run-1과 run-2는 각각 1,228KiB와 1,232KiB였어요. 모두 work/deepseek-harness 안에 있어요. 전역 설치·기존 사용자 설정 변경은 없었고 서버는 띄우지 않았어요. 재현 폴더는 보관했으며 실행 프로세스는 종료했어요.
