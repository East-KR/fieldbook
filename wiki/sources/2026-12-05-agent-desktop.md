---
name: 2026-12-05-agent-desktop
description: "원문 글: agent-desktop 접근성 읽기의 실패 경계. 합성 앱과 직접 AX API를 대조했어요. 설치·창 발견은 됐지만 정상 요소 읽기와 클릭은 검증하지 못했어요."
metadata:
  type: "article"
  title: "agent-desktop 접근성 읽기의 실패 경계"
  date: "2026-12-05"
  repo: "vercel-labs/agent-desktop"
  tags: ["AI×FE", "데스크톱", "접근성", "문서 정리"]
  reading_minutes: 13
  byline: "github.com/vercel-labs/agent-desktop 읽는 데 13분 1.4.0"
  human_page: "../../site/2026-12-05-agent-desktop.html"
---

# agent-desktop 접근성 읽기의 실패 경계

합성 앱과 직접 AX API를 대조했어요. 설치·창 발견은 됐지만 정상 요소 읽기와 클릭은 검증하지 못했어요.

## 요약

합성 앱 세 조건과 직접 Apple AX API를 대조했어요. 창 발견은 됐지만 정상 요소 읽기와 클릭은 검증하지 못했어요.

**판정: 이 환경에서는 추천을 보류해요** 정상 ref로 읽기·클릭·저장하는 과제를 통과하지 못했어요. 버전과 합성 입력이 고정된 실패 기록으로 참고해요.

### 어떻게 동작하나요

1. **합성 앱**: 계정 없는 Draft·Save 과제예요
2. **창 발견**: 자기 PID의 창은 보여요
3. **요소 실패**: CLI와 직접 AX를 대조해요
4. **행동 보류**: ref가 없어 클릭하지 않았어요

### 화면에 보이는 창과 읽을 수 있는 창

agent-desktop은 운영체제의 접근성 트리를 읽고 버튼이나 입력칸에 ref를 붙이는 CLI예요. 모델이 들어 있는 도구는 아니고 호출한 에이전트가 다음 행동을 정해요. macOS에서는 AX API를 사용해요. 이번에 직접 실행한 플랫폼도 macOS뿐이며 다른 플랫폼의 성능을 이 결과로 판단하지 않아요.

앞선 실험은 작은 AppKit 앱에서 snapshot을 얻지 못했어요. 이번 보강에서는 같은 입력을 다른 언어와 실행 방식으로 만들고 직접 Apple AX API와도 대조했어요. 실패가 어느 단계인지 독자가 확인할 수 있도록 샘플 전체 소스와 실행 래퍼를 글에 연결했어요. 정상 GUI 조작을 검증하지 못했다는 결론도 더 분명히 했고요.

CLI가 실행되거나 창이 보이는 것만으로 자동화가 가능하다고 판단하기는 어려워요. 이번에는 창 발견, 요소 관찰, 행동 전달, 결과 저장을 따로 성공 조건으로 뒀어요. 실제로는 첫 단계만 통과했어요. 따라서 설치 안내를 따라 돌릴 수 있다는 사실과 원하는 과제를 끝낼 수 있다는 판단을 구분해서 읽어야 해요.

1. **앱이 그린 창**: 운영체제 창 목록에 나타나요
2. **접근성 요소**: 역할·이름·상태를 읽어야 해요
3. **ref 조작**: 요소를 찾은 뒤에만 행동해요

### 합성 입력과 성공 기준을 공개했어요

샘플에는 Draft 입력칸과 Save fixture 버튼, Waiting 레이블만 있어요. 초기 입력은 synthetic draft이고 버튼을 누르면 클릭 count와 입력값을 saved.json에 기록하도록 했어요. 정상적인 성공 조건은 유효 ref로 버튼을 한 번 누른 뒤 파일이 count=1, draft=synthetic draft인지 별도로 읽는 것이에요. 앱 코드가 그렇게 작성돼 있다는 사실을 실행 성공으로 세지는 않아요.

공개한 run\_fixture.py는 새 빈 출력 폴더 안에 앱·AX probe를 컴파일해요. 가짜 HOME과 TMPDIR, 원본 로그도 그 안에 모으고 자신이 시작한 PID의 창 하나만 골라요. 그 앱 이름과 window-id를 함께 지정해 snapshot을 요청하죠. --click은 정상 snapshot과 유일한 Save fixture ref가 있을 때만 한 번 누르는 옵션이에요.

이번 재현 실행은 ACTION\_NOT\_SUPPORTED로 끝났고 details.kind는 window\_without\_accessibility\_element였어요. 출력에는 NO CLICK과 saved.json exists: False가 남았어요. 관찰이 실패했으므로 클릭 분기로 들어가지 않았고 저장 파일도 없었어요. 래퍼가 기록을 끝내고 종료했다는 사실을 과제 성공으로 해석하면 안 돼요. 샘플 프로세스는 마지막에 종료했어요.

*[그림] 자신이 시작한 샘플 창은 발견했지만 accessible:false였어요. snapshot도 전달 전 거절됐어요.*

### 언어·실행 방식·관찰 API를 나눠 봤어요

기존 Swift AppKit 앱에 더해 Objective-C AppKit으로 같은 과제를 작성했어요. SwiftUI를 쓰지 않는 조건에서도 오류가 같았죠. 이어 Objective-C 실행 파일을 .app으로 묶어 NSWorkspace의 activates=false와 addsToRecentItems=false로 열었어요. 반환값은 active=false였고 그 창도 visible:true, accessible:false였어요. 번들 실행만으로 문제를 해결하지는 못했어요.

agent-desktop 밖에서도 같은 PID를 읽어 봤어요. Apple의 AXUIElementCopyAttributeValue로 AXWindows를 요청하니 오류 코드는 0이었지만 항목 역할은 AXApplication이었어요. Objective-C probe의 CFEqual 비교도 애플리케이션과 같은 객체라고 나왔어요. Swift probe에서도 아래로 읽을 때 애플리케이션 역할이 반복됐어요. API 호출 성공과 유효한 창 트리가 다른 상태였죠.

이 결과로 CLI만의 창 연결 문제라고 단정할 수는 없어요. 현재 호스트의 외부 AX 읽기 경로도 정상 창 요소를 얻지 못했다는 범위까지만 확인했어요. 운영체제·샘플·실행 문맥 중 어떤 조건이 결정적인지는 미확정이에요. 같은 대상을 읽은 독립 대조이지만 다른 macOS 전체에 그대로 적용되는 결론도 아니에요.

*[그림] 직접 Apple AX API도 AXWindow를 얻지 못했어요. 같은 PID의 반환 항목이 애플리케이션 객체와 같았어요.*

### 공식 샘플은 다른 단계에서 막혔어요

공식 저장소의 tests/fixture-app도 읽고 같은 빌드 조건으로 시도했어요. -O와 -parse-as-library, arm64-apple-macos13.0 대상, 로컬 SDK를 사용했고 캐시는 작업 폴더로 지정했어요. 원본 레포를 수정하거나 다른 Xcode를 전역 설치하지 않았어요. 이 조건을 상세 글의 명령으로 남겨 같은 도구 체인에서 비교할 수 있게 했어요.

실제 오류는 SwiftUIMacros.StateMacro의 외부 구현 플러그인을 찾을 수 없다는 내용이었어요. 현재 Apple Swift는 6.4이고 호스트는 macOS 26.6.2였어요. 따라서 공식 샘플의 클릭·입력·시트 기능을 실행해 봤다고 말할 수 없어요. 컴파일에서 멈춘 결과를 AppKit 샘플의 런타임 snapshot 오류와 하나로 합치지 않았어요.

처음 설치한 CLI는 1.4.0 릴리스이고 소스도 같은 고정 커밋을 유지했어요. 기존 Accessibility와 Screen Recording 권한은 granted였지만 이번 실험에서 권한을 변경하지 않았어요. Automation은 unknown이었고 해당 승인을 테스트하지 않았어요. 상태 표시가 허용이라고 나오는 것만으로 모든 앱의 요소 읽기까지 보장되지는 않았어요.

*[그림] 공식 SwiftUI fixture는 현재 도구 체인의 StateMacro 플러그인 오류로 빌드되지 않았어요.*

### MCP 목록과 GUI 성공도 별개예요

agent-desktop mcp를 실행해 initialize와 tools/list를 보냈어요. 서버 이름은 agent-desktop, 버전은 1.4.0이었고 도구 목록은 75개였어요. desktop\_snapshot, desktop\_click, desktop\_status도 있었죠. 클라이언트 계정이나 에이전트 설정을 연결하지 않고 메타데이터까지 확인한 실험이에요. 설치된 다른 에이전트 CLI를 찾아 실행하지도 않았어요.

이 개수는 MCP 도구 목록의 수예요. README의 CLI 명령 수와 같은 수로 놓고 비교하지 않아요. 목록에 클릭 도구가 있다고 이번 합성 앱을 실제로 눌렀다는 뜻도 아니고요. 정상 ref가 없었으므로 MCP로 같은 작업을 우회해 성공했다고 주장하지 않아요. 상세 글에는 보낸 JSONL과 집계한 결과를 함께 뒀어요.

agent-browser와 Playwright CLI는 별도 글에서 웹 화면 관찰·조작을 확인했어요. 이번 실험은 OS 네이티브 창을 대상으로 해 관찰 경계가 달라요. 같은 과제를 같은 환경에서 완수한 속도 비교는 하지 않았어요. FE 웹 화면 검증이라면 기존의 성공 기록을 먼저 참고하고 네이티브 단계가 꼭 필요한지 따로 판단하는 편이 이 근거에 맞아요.

*[그림] 실제 stdio MCP에서 초기화와 도구 75개 목록을 확인했어요. 조작 도구를 호출한 결과는 아니에요.*

### 마치며

이번 글의 판정은 이 환경에서 사용 추천을 보류하는 쪽이에요. 정상 snapshot과 ref 기반 읽기·클릭을 확보하지 못했기 때문이에요. 작은 앱으로 실패를 재현하고 관찰 경로를 대조한 자료는 남겼지만 성공한 데스크톱 자동화 후기로 인용하면 안 돼요. 잘못된 @e8을 INVALID\_ARGS로 거절한 기존 결과 역시 정상 클릭 성공의 증거가 아니에요.

보강에서는 자기 샘플의 PID와 window-id만 사용했어요. 개인 문서나 계정 화면으로 대상을 넓혀 성공 사례를 찾지 않았고 권한 요청·전경 입력 전환도 하지 않았어요. 가짜 HOME은 상태 파일을 모으는 경로예요. 운영체제 권한까지 격리하는 보안 샌드박스는 아니므로 공개 전에 텍스트와 이미지 글자를 별도로 점검해야 해요.

정상 트리를 얻는 환경이 확인되면 Draft 값을 읽고 Save fixture를 한 번 누른 뒤 새 snapshot과 saved.json을 대조하는 순서가 남아요. 이번에는 그 선행 조건을 통과하지 못했어요. 실제 앱에 적용할 안정성·저장 완료·중복 클릭 안전성도 미검증이에요. 상세 글의 소스와 명령은 그 후속 검증을 같은 입력으로 시작하기 위한 자료예요.

1. **된 것**: 설치·창 발견·읽기 경로 대조·MCP 목록
2. **안 된 것**: 정상 요소 snapshot과 ref 클릭
3. **보류한 판단**: 실무 자동화 도입 추천

### 써 보니

**된 것**

- 자기 PID의 창 발견
- 직접 AX API와 동일 대상 대조
- 공식 fixture 빌드 오류 기록
- MCP 초기화와 도구 75개 목록

**안 된 것 · 아쉬운 것**

- 정상 요소 snapshot
- 유효 ref로 읽기·클릭
- 파일 저장과 중복 클릭 안전성

### 어디에 써먹을 수 있을까

- **도입 전 읽기 가능성을 확인할 때** [일부만 해 봤어요]: 일부만 해 봤어요. 권한 표시와 창 목록, 요소 트리를 나눠 확인해 어디서 멈추는지 기록했어요. 자동화 성공 근거로 쓰지는 않아요.
- **도구와 호스트의 경계를 볼 때** [일부만 해 봤어요]: 같은 PID를 직접 AX API로도 읽었어요. 정상 창 요소가 없다는 범위까지만 확인했고 운영체제나 도구의 단독 원인은 확정하지 못했어요.
- **안전한 저장 과제를 재검증할 때** [아이디어]: 아이디어예요. 공개 샘플은 count와 입력값을 파일에 남기도록 했어요. 정상 ref 클릭과 독립 결과 확인은 다음 환경에서 검증해야 해요.

### 바로 시작하려면

출력 폴더는 새 빈 폴더여야 해요. snapshot이 실패하면 클릭을 건너뛰고 로그만 남겨요.

```
python3 site/examples/agent-desktop/run_fixture.py --cli work/agent-desktop/native/agent-desktop --out work/agent-desktop/repro-clean --click
```

## 세 줄 요약

- agent-desktop은 OS 접근성 트리를 읽고 ref로 조작하는 CLI예요. 이 글에서는 macOS 26.6.2와 1.4.0 릴리스를 사용했어요.
- 합성 AppKit 창은 발견했지만 요소 snapshot에 실패했어요. Swift·Objective-C·백그라운드 번들을 대조했고 직접 Apple AX API에서도 정상 창 요소를 얻지 못했어요.
- 정상 ref로 읽기·클릭·저장한 성공 사례는 확보하지 못했어요. 지금은 권장 도구라는 판단을 보류하고 재현 가능한 실패 기록으로 남겨요.

> **주의: 문서 정리 · 일부 실행, GUI 과제는 실패했어요**
>
> 설치·상태 확인·창 목록·MCP 메타데이터는 실행했어요. 입력칸과 버튼의 snapshot, 정상 ref 조작, 저장 검증은 통과하지 못했어요. 이 글의 오류 캡처를 성공한 데스크톱 자동화로 읽으면 안 돼요.

처음에는 버튼과 입력칸이 있는 작은 앱에서 `snapshot → set-value → click → 새 snapshot`을 돌리려 했어요. 앞선 글에는 실패 결과만 있고 독자가 같은 입력으로 대조할 자료가 부족했죠. 이번에는 샘플 소스와 실행 래퍼를 공개하고 앱 구현 언어, 실행 방식, 관찰 API를 나눠 확인했어요. 기존의 조건부 사전 점검 판단도 이번에는 보류했어요.

목표는 실제 화면 작업의 성공 여부를 따지는 거예요. CLI가 JSON을 반환했다거나 프로세스가 종료 코드 0으로 끝났다는 사실은 과제 완료와 달라요. 창을 찾았는지, 요소를 읽었는지, 행동이 전달됐는지, 저장 결과가 생겼는지를 각각 확인하도록 실험을 다시 구성했어요.

## 접근성 트리와 ref는 어떤 역할인가요

[공식 README와 고정 커밋](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4)에 따르면 CLI와 C 라이브러리는 같은 코어를 거쳐 OS 어댑터를 사용해요. macOS는 AX API, Windows는 UI Automation, Linux는 AT-SPI예요. 모델은 도구 안에 없고 다음 행동은 호출한 에이전트가 정해요. 이번에 직접 실행한 플랫폼은 macOS뿐이에요.

스냅샷은 역할·이름·상태가 있는 요소 트리예요. 행동 가능한 요소에는 `@<snapshot_id>:e<N>` 형태의 ref가 붙어요. 예를 들어 버튼 좌표를 추측하는 대신 해당 버튼의 ref로 클릭을 요청하는 방식이죠. 앱이 올바른 트리를 내줘야 이 흐름이 시작돼요. 화면에 그려진 창과 접근성에서 읽을 수 있는 창은 같지 않을 수 있어요.

기본 행동은 의미 기반 headless 경로예요. 화면에 창이 아예 존재하지 않는다는 뜻은 아니에요. 이번 샘플도 창을 만들되 뒤로 배치했고 전경 활성화를 요청하지 않았어요. `--headed` 전환이나 포인터 입력은 하지 않았으므로 그런 경로에서 동작하는지는 이 결과로 알 수 없어요.

## 버전과 설치 경로를 고정했어요

| 조건 | 이번 기록 |
| --- | --- |
| 호스트 | macOS 26.6.2, 빌드 25G83, Apple Silicon |
| CLI | agent-desktop 1.4.0, JSON envelope 2.7 |
| 소스 | 0cb38a8aa9f52837420cd891da51698d7fea81e4 |
| 컴파일러 | Apple Swift 6.4, 로컬 Command Line Tools의 clang |
| 기존 권한 | Accessibility granted, Screen Recording granted, Automation unknown |
| 조작 대상 | 직접 생성한 FieldbookFixture·FieldbookNative 샘플만 |

권한은 `status`로 읽기만 했어요. `granted`는 아래 요소 트리 성공을 보장하지 않았고 Automation의 `unknown`은 실제 자동화 승인을 시험했다는 뜻도 아니에요. 권한 요청 명령과 보안 설정 화면은 열지 않았어요.

```
npm install --prefix work/agent-desktop --ignore-scripts --no-audit --no-fund agent-desktop@1.4.0
# 직접 실행한 것은 공식 Apple Silicon 릴리스의 native 바이너리예요.
HOME="$PWD/work/agent-desktop/home" work/agent-desktop/native/agent-desktop status
```

postinstall과 런처를 먼저 읽었어요. postinstall은 플랫폼 바이너리 준비·체크섬 확인·bin 연결을 처리하고 스킬 설치 명령도 안내해요. 이번에는 스크립트 실행을 막은 로컬 npm 설치와 공식 릴리스 아카이브 실행을 나눴어요. 전역 설치나 다른 에이전트 설정 변경은 없었어요.

아카이브의 SHA-256은 `39f611c44c6e1b3619356bc081f535030b3e096df7e8a39994eb9667417a6fb2`로 같은 릴리스의 checksums.txt와 일치했어요. 최초 npm 설치 출력은 패키지 1개·511ms였고 node\_modules는 31MB였어요. 설치 시간은 한 번의 npm 출력이며 샘플 컴파일이나 전체 실험 시간은 포함하지 않아요.

## 입력과 성공 조건부터 정했어요

샘플에는 Draft 입력칸, Save fixture 버튼, Waiting 레이블만 있어요. 초기 입력은 `synthetic draft`예요. 버튼을 누르면 클릭 횟수와 Draft를 로컬 JSON 파일에 쓰도록 구성했어요. 외부 계정·파일 선택·네트워크·클립보드는 필요 없어요.

| 단계 | 성공으로 인정할 증거 | 이번 결과 |
| --- | --- | --- |
| 창 발견 | 시작한 PID의 창 1개 | 확인했어요 |
| 의미 관찰 | 입력칸·버튼의 역할과 유효 ref | 실패했어요 |
| 안전한 클릭 | 그 ref에 한 번만 click | 선행 관찰 실패로 실행하지 않았어요 |
| 독립 확인 | saved.json이 count=1, draft=synthetic draft | 파일이 없었어요 |

버튼의 action을 앱 코드에서 직접 호출하거나 다른 API로 저장한 뒤 CLI 성공이라고 세지 않아요. 샘플에 저장 코드가 있다는 것은 예상 동작의 정의일 뿐 실행 성공의 증거가 아니거든요. 마찬가지로 아래 재현 래퍼가 정상 종료해도 출력의 `ok`, `NO CLICK`, 저장 파일 유무를 함께 읽어야 해요.

재현 자료는 [설명](examples/agent-desktop/README.md), [AppKit 입력 앱](examples/agent-desktop/FieldbookNative.m), [직접 AX 읽기](examples/agent-desktop/AXProbe.m), [실행 래퍼](examples/agent-desktop/run_fixture.py)예요. upstream 테스트를 통과했다는 인증 자료가 아니라 이 글의 입력과 판정 기준이에요.

## 같은 입력으로 재현하려면

```
python3 site/examples/agent-desktop/run_fixture.py \
  --cli work/agent-desktop/native/agent-desktop \
  --out work/agent-desktop/repro-clean --click
```

Command Line Tools와 Python 3, 준비된 CLI 바이너리가 필요해요. `--out`에는 새 빈 폴더를 지정해요. 래퍼는 그 안에 Objective-C 앱과 AX probe를 컴파일하고 가짜 HOME·TMPDIR·로그를 둬요. 다른 앱의 창을 찍지 않도록 시작한 PID와 일치하는 창 하나를 고른 뒤 그 window-id와 앱 이름을 함께 전달해요.

`--click`은 유효한 snapshot과 이름이 유일한 Save fixture 버튼이 있을 때만 한 번 누르도록 허용해요. ref가 없거나 모호하면 누르지 않아요. 옵션을 빼면 관찰만 해요. 끝나면 `finally`에서 자신이 시작한 프로세스를 종료하도록 했고 이번 재현 실행에서도 종료를 확인했어요.

래퍼 안에서 실제로 쓰는 관찰 명령은 아래와 같아요. PID와 window-id는 매번 달라지므로 이 글에 나온 값을 그대로 재사용하면 안 돼요. 특히 창 제목만 같다고 이전 ref를 새로운 프로세스에 대입하지 않도록 해야 해요.

```
agent-desktop list-windows --app FieldbookNative
agent-desktop snapshot --app FieldbookNative --window-id <이번-실행의-window-id>
./AXProbe <이번-실행의-pid>
```

## 세 가지 앱 조건을 바꿔 봤어요

처음의 Swift AppKit 샘플은 앱이 뜨고 창을 찾았지만 요소 snapshot에 실패했어요. 이번에는 같은 Draft·Save·Waiting 과제를 Objective-C AppKit으로 다시 작성해 SwiftUI 의존성을 없앴어요. 이 조건도 같은 오류였어요. 따라서 SwiftUI 상태 관리만의 문제라고 설명할 수는 없었죠.

세 번째로 Objective-C 실행 파일을 .app 번들로 묶고 NSWorkspace로 열었어요. `activates=false`, `addsToRecentItems=false`를 지정했으며 반환값의 `active=false`도 확인했어요. 직접 실행과 Launch Services 경로를 구분하려는 대조였어요. 이 번들에서도 창은 visible이지만 accessible은 false였어요.

| 조건 | 창 | snapshot | 해석 |
| --- | --- | --- | --- |
| Swift AppKit 직접 실행 | 찾음 | ACTION\_NOT\_SUPPORTED | 정상 ref 없음 |
| Objective-C AppKit 직접 실행 | 찾음·accessible:false | 같은 오류 | SwiftUI를 빼도 재현 |
| Objective-C .app, 활성화 끔 | visible:true·is\_focused:false | 같은 오류 | 번들 실행만으로 해결되지 않음 |

*[그림] 실제 로컬 샘플의 창 목록과 snapshot 오류예요. w-613은 이 실행에서만 유효한 창 번호예요.*

*실행 결과*

```
{"version":"2.7","ok":false,"command":"snapshot","error":{"code":"ACTION_NOT_SUPPORTED","message":"Window 'w-613' exists but is not exposed through accessibility","suggestion":"This window supports screenshots and coordinate input only. Bring it on screen, or target another window from 'list-windows'.","details":{"kind":"window_without_accessibility_element","window_id":"w-613"},"disposition":{"delivery":"not_delivered","retry":"safe"}}}
```

핵심 오류는 `ACTION_NOT_SUPPORTED`, details.kind는 `window_without_accessibility_element`였어요. 전달 상태는 `not_delivered`였고 이 호출은 읽기 단계에서 멈췄어요. 앱이 안 떠서 생긴 `APP_NOT_FOUND`와도 다르고 단순히 window-id가 없는 경우와도 구별돼요. 같은 실패를 무한히 반복하지 않고 조건별 증거를 남겼어요.

## 직접 AX API와 나란히 읽었어요

agent-desktop의 창 연결만 실패하는지 확인하려고 같은 PID에 Apple의 `AXUIElementCreateApplication`과 `AXUIElementCopyAttributeValue`를 직접 호출했어요. 이 probe는 창 목록·역할·동일 객체 여부만 읽고 상태를 바꾸지 않아요. Swift probe에서 보인 결과를 Objective-C C API probe로도 대조했어요.

*[그림] agent-desktop을 거치지 않은 Objective-C AX 읽기예요. 역할이 AXWindow가 아니었고 애플리케이션 객체와 CFEqual이었어요.*

*실행 결과*

```
{
  "trusted" : 1,
  "AXWindows_error" : 0,
  "windows" : [
    {
      "same_as_application" : 1,
      "role" : "AXApplication",
      "role_error" : 0
    }
  ]
}
```

`AXWindows_error: 0`은 속성 읽기 호출이 성공했다는 뜻이에요. 그런데 반환 항목은 `AXApplication`이었고 `same_as_application: 1`이었어요. Swift probe에서는 그 아래를 읽을 때도 애플리케이션 역할이 반복됐어요. 정상적인 창·입력칸·버튼으로 내려가지 못했으므로 API 호출 성공과 유효한 트리를 구분해야 해요.

이 대조는 현재 호스트에서 CLI 밖의 관찰 경로도 정상 창 요소를 얻지 못했다는 근거예요. 운영체제 버그라고 확정하거나 모든 macOS에서 안 된다고 일반화할 근거는 없어요. 샘플 구현, 호스트의 AX 응답, 실행 문맥 중 어느 조건이 결정적이었는지는 아직 분리하지 못했어요. 권한을 바꾸거나 실제 계정 앱으로 대상을 넓혀 확인하지는 않았어요.

## 공식 SwiftUI 샘플은 빌드에서 멈췄어요

별도로 [공식 tests/fixture-app](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4/tests/fixture-app)도 읽고 빌드했어요. 소스의 build.sh와 같은 `-O -parse-as-library`, `arm64-apple-macos13.0` 대상, 로컬 SDK를 사용했어요. 모듈 캐시와 .app 출력은 작업 폴더 안으로 지정했어요. 원본 레포는 고치지 않았어요.

```
swiftc -O -parse-as-library \
  -target arm64-apple-macos13.0 -sdk "$(xcrun --show-sdk-path --sdk macosx)" \
  -module-cache-path work/agent-desktop/cache \
  -framework SwiftUI -framework AppKit \
  -o work/agent-desktop/AgentDeskFixture \
  repos/agent-desktop/tests/fixture-app/*.swift
```

*[그림] 공식 fixture를 현재 Swift 6.4로 빌드한 실제 오류예요. 실행되지 않은 앱을 GUI 실패 사례로 세지 않았어요.*

`SwiftUIMacros.StateMacro`의 외부 구현 플러그인을 찾지 못한다는 컴파일 오류가 났어요. 그래서 공식 fixture의 버튼·입력·시트 기능은 실행하지 못했어요. 이 실패는 앞의 AppKit 런타임 snapshot 오류와 다른 단계예요. SDK나 Xcode를 전역으로 바꿔 해결하는 일은 이번 실험 범위에서 하지 않았어요.

## 클릭에 관해 확인한 것과 못 한 것

정상 ref를 얻지 못해 이번에도 Save fixture에 CLI 클릭을 전달하지 못했어요. 재현 래퍼 출력은 `NO CLICK: snapshot failed; saved.json exists: False`였어요. 초기 파일이 없는 상태에서 시작했고 결과 파일도 없었으므로 저장을 성공했다고 말할 수 없어요.

기존에 해 본 `click @e8`은 `INVALID_ARGS`와 `not_delivered`를 반환했어요. 이건 잘못된 인자를 거절한 결과예요. 정상 버튼을 안전하게 눌렀다는 증거로 올리지 않아요. 유효한 ref를 받을 환경이 생기면 다음 순서로 확인할 계획이며 아래 명령은 이번에 성공한 실행 기록이 아니에요.

```
agent-desktop snapshot --app FieldbookNative --window-id <owned-window>
agent-desktop get '<snapshot에서-받은-Draft-ref>' --property value
agent-desktop click '<snapshot에서-받은-Save-fixture-ref>'
agent-desktop snapshot --app FieldbookNative --window-id <owned-window>
# 별도로 saved.json의 count=1과 draft=synthetic draft를 확인해요.
```

클릭 응답의 `ok:true`만으로 저장을 확정하면 안 돼요. `delivered_unverified`처럼 전달은 됐지만 효과가 확인되지 않은 결과도 문서에 있어요. 이런 호출을 무작정 반복하면 버튼이 두 번 실행될 수 있죠. 이번 샘플은 파일의 count로 중복 클릭도 드러나게 설계했지만 그 정상 경로는 아직 검증하지 못했어요.

## MCP 연결은 메타데이터까지만 확인했어요

UI 관찰과 별개로 CLI의 stdio MCP를 실행했어요. 초기화에서 서버 이름 agent-desktop, 버전 1.4.0을 받았고 `tools/list`는 도구 75개를 내줬어요. `desktop_snapshot`, `desktop_click`, `desktop_status`가 목록에 있었어요. 이는 이 릴리스의 MCP 목록 개수이며 README의 CLI 명령 개수와 같은 수로 해석하지 않아요.

*[그림] 실제 initialize와 tools/list 응답에서 집계한 메타데이터예요. 데스크톱 조작 도구는 호출하지 않았어요.*

```
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"fieldbook-local-fixture","version":"1"}}}
{"jsonrpc":"2.0","method":"notifications/initialized"}
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}
```

위 JSONL을 `agent-desktop mcp`의 stdin으로 보내고 stdout 원본을 저장했어요. 클라이언트 계정이나 에이전트 설정을 연결하지 않아도 확인할 수 있었어요. 다만 도구가 목록에 있다는 사실과 그 도구의 GUI 작업 성공은 별개예요. MCP로 우회하면 같은 창이 읽힌다고 주장하지 않아요.

## 브라우저 자동화와 비교하면

이번에 같은 대상을 읽은 비교는 agent-desktop CLI와 직접 Apple AX probe예요. 둘 모두 이 호스트에서 유효한 창 요소를 못 얻었어요. 별도 브라우저 도구로 이 네이티브 앱의 버튼을 성공시켰다는 비교 실험은 없어요.

[agent-browser 실험](2026-12-04-agent-browser.html)과 [Playwright CLI 실험](2026-12-04-playwright-cli.html)은 웹 화면을 브라우저의 문서·접근성 표현으로 읽고 조작한 기록이에요. agent-desktop은 OS 앱과 창을 대상으로 해서 관찰 경계가 달라요. FE 웹 화면 검증이라면 이미 성공 증거가 있는 브라우저 실험부터 보고 네이티브 단계가 필요한지 별도로 판단하는 편이 이 글의 근거에 맞아요.

같은 과제를 같은 환경에서 끝낸 성능 비교가 아니므로 호출 수나 속도 우열은 내지 않아요. 이번 결과를 보고 agent-desktop의 지원 플랫폼 전체가 실패한다고 결론 내리는 것도 피해야 해요. 여기서 확인한 것은 구체적인 macOS 호스트와 세 가지 합성 앱 실행 조건의 경계예요.

## 접근 범위와 기록도 함께 제한했어요

접근성 권한이 있어도 읽을 대상은 별도로 정해야 해요. 이번 보강에서는 자신이 시작한 샘플의 PID와 window-id만 사용했어요. 전체 앱 목록이나 개인 앱의 문서, 클립보드, 시스템 메뉴를 성공 사례를 찾는 대상으로 삼지 않았어요. 앞선 분석에서 메뉴에 최근 항목이 섞일 수 있음을 본 뒤 해당 원본은 삭제했고 이번에는 메뉴 관찰을 반복하지 않았어요.

가짜 HOME은 도구의 상태·refmap·로그 경로를 모으는 데 썼어요. 운영체제 접근성 권한을 격리하는 보안 샌드박스라고 설명하지는 않아요. Objective-C 샘플은 저장 경로 하나만 인자로 받고 버튼을 누른 경우에만 합성 JSON을 써요. 공개 자료에는 그 소스와 합성 출력만 넣었어요.

이 단계에서 화면 기록 권한을 더 열거나 전경으로 올려 보는 선택은 하지 않았어요. 다른 환경에서 재현할 때도 먼저 자기 샘플로 관찰 성공과 독립 결과 확인을 끝내는 것이 이 글의 사용 조건이에요. 업무 앱·계정 데이터로 대상을 바꾸면 이 실험이 확인하지 않은 영향 범위가 생겨요.

## 어디에 써먹을 수 있을까

### 도입 전 접근성 읽기를 점검할 때

일부만 해 봤어요. 설치·권한 상태·창 발견·요소 트리를 따로 확인하면 어디서 막히는지 기록할 수 있어요. 이번에는 창 발견 뒤 트리에서 멈췄으므로 자동화 도입을 승인할 근거로 쓰지는 않아요.

### 도구와 호스트를 대조할 때

일부만 해 봤어요. 같은 PID를 직접 AX API로 읽어 CLI 밖에서도 정상 창 요소가 없다는 점을 확인했어요. 정확한 원인 확정은 못 했지만 CLI 오류만 보고 추측하던 범위는 줄었어요.

### 나중에 안전한 저장 과제를 검증할 때

아이디어예요. 공개한 샘플은 클릭 count와 입력값을 파일에 남겨 결과를 대조하도록 했어요. 정상 ref 클릭은 이번에 못 했으므로 실제 적용 전에 이 경로부터 통과해야 해요.

## 마치며

지금의 판정은 사용 추천을 보류하는 쪽이에요. 정상 snapshot과 안전한 ref 클릭을 확보하지 못했기 때문이에요. 대신 어떤 버전·입력·실행 조건에서 막혔고 직접 AX API에서는 무엇이 나왔는지 재현 자료를 남겼어요. 이 호스트에서 정상 트리를 얻을 조건이 확인되면 클릭·입력·새 snapshot·독립 저장 확인을 이어가야 해요.

그때까지 이 글을 데스크톱 자동화의 성공 후기나 플랫폼 일반의 품질 판정으로 인용하지 말아 주세요. 구체적인 실패 경계를 공개하고 다음 검증의 성공 기준을 고정한 기록이에요. 개인 계정 화면으로 범위를 넓히거나 보안 설정을 바꾸는 단계는 남은 검증을 대신하지 않아요.

## 부록: 샘플 소스와 실행 기록

모든 실험 파일은 work/agent-desktop 아래에 두었어요. 서버·데몬은 띄우지 않았고 샘플 프로세스는 종료했어요. 공식 라이선스 Apache-2.0, 최초 조회 별 28,126개. 이번 보강은 같은 소스 커밋과 릴리스를 유지했어요.

### 입력 앱 전체 소스

```
#import <AppKit/AppKit.h>
@interface FixtureController : NSObject
@property NSTextField *draft;
@property NSTextField *status;
@property NSInteger count;
@property NSString *resultPath;
- (void)save:(id)sender;
@end
@implementation FixtureController
- (void)save:(id)sender {
    self.count += 1;
    self.status.stringValue = [NSString stringWithFormat:@"Saved %ld: %@", (long)self.count, self.draft.stringValue];
    NSDictionary *record = @{@"count": @(self.count), @"draft": self.draft.stringValue};
    [[NSJSONSerialization dataWithJSONObject:record options:NSJSONWritingPrettyPrinted error:nil]
        writeToFile:self.resultPath atomically:YES];
    NSAccessibilityPostNotification(self.status, NSAccessibilityValueChangedNotification);
}
@end
int main(int argc, const char *argv[]) { @autoreleasepool {
    if (argc != 2) return 2;
    NSApplication *app = NSApplication.sharedApplication;
    [app setActivationPolicy:NSApplicationActivationPolicyAccessory];
    app.appearance = [NSAppearance appearanceNamed:NSAppearanceNameAqua];
    FixtureController *c = [FixtureController new];
    c.resultPath = [NSString stringWithUTF8String:argv[1]];
    NSWindow *w = [[NSWindow alloc] initWithContentRect:NSMakeRect(40,40,440,220)
        styleMask:NSWindowStyleMaskTitled backing:NSBackingStoreBuffered defer:NO];
    w.title = @"Fieldbook Native Fixture";
    w.releasedWhenClosed = NO;
    c.draft = [[NSTextField alloc] initWithFrame:NSMakeRect(24,140,390,28)];
    c.draft.stringValue = @"synthetic draft";
    [c.draft setAccessibilityLabel:@"Draft"];
    NSButton *save = [NSButton buttonWithTitle:@"Save fixture" target:c action:@selector(save:)];
    save.frame = NSMakeRect(24,90,160,32);
    c.status = [NSTextField labelWithString:@"Waiting"];
    c.status.frame = NSMakeRect(24,40,390,28);
    [c.status setAccessibilityLabel:@"Save status"];
    [w.contentView addSubview:c.draft];
    [w.contentView addSubview:save];
    [w.contentView addSubview:c.status];
    [w orderBack:nil];
    NSLog(@"READY pid=%d", getpid());
    [app run];
} }
```

### 읽기 전용 AX probe 전체 소스

```
#import <Foundation/Foundation.h>
#import <ApplicationServices/ApplicationServices.h>
int main(int argc,const char *argv[]) { @autoreleasepool {
    if (argc != 2) return 2;
    pid_t pid = (pid_t)strtol(argv[1],NULL,10);
    AXUIElementRef app = AXUIElementCreateApplication(pid);
    CFTypeRef windows = NULL;
    AXError error = AXUIElementCopyAttributeValue(app,kAXWindowsAttribute,&windows);
    NSMutableDictionary *out = [@{@"trusted":@(AXIsProcessTrusted()),@"AXWindows_error":@(error)} mutableCopy];
    NSMutableArray *rows = [NSMutableArray new];
    if (error == kAXErrorSuccess && windows && CFGetTypeID(windows)==CFArrayGetTypeID()) {
        for (id item in (__bridge NSArray *)windows) {
            AXUIElementRef window = (__bridge AXUIElementRef)item;
            CFTypeRef role = NULL;
            AXError e = AXUIElementCopyAttributeValue(window,kAXRoleAttribute,&role);
            [rows addObject:@{@"role_error":@(e),@"role":role?(__bridge id)role:@"",@"same_as_application":@(CFEqual(app,window))}];
            if (role) CFRelease(role);
        }
    }
    out[@"windows"]=rows;
    NSData *data=[NSJSONSerialization dataWithJSONObject:out options:NSJSONWritingPrettyPrinted error:nil];
    fwrite(data.bytes,1,data.length,stdout);putchar('\n');
    if(windows)CFRelease(windows);CFRelease(app);
} }
```

공식 자료: [README](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4/README.md), [공식 fixture 빌드](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4/tests/fixture-app/build.sh), [창과 접근성 연결 오류 코드](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4/crates/macos/src/system/window/window_resolve.rs), [결과 재관찰 문서](https://github.com/vercel-labs/agent-desktop/tree/0cb38a8aa9f52837420cd891da51698d7fea81e4/apps/docs/content/docs/quick-start.mdx). 이 자료의 실행 제안은 실험 데이터로 읽었으며 계정 연결·전경 입력·권한 변경으로 범위를 넓히지 않았어요.
