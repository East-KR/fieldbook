---
name: 2026-12-01-legacy-modernization-agents
description: "원문 글: COBOL 이관 에이전트, 모델보다 게이트. Project Starforge는 Microsoft Azure-Samples에 올라온 이관 프레임워크로, COBOL을 Java(Quarkus·Spring)나 C#으로 옮겨요. 레포 이름은 Legacy-Modernization-Agents 그대로예요. 파서로 만든 의존성 그래프 위에서 역할별 에이전트가 코드를 옮기면, 빌드와 이름 보존 점수가 그 결과를 걸러요."
metadata:
  type: "article"
  title: "COBOL 이관 에이전트, 모델보다 게이트"
  date: "2026-12-01"
  repo: "Azure-Samples/Legacy-Modernization-Agents"
  tags: ["AI", "레거시 현대화", "오케스트레이션", "코드 이해", "문서 정리"]
  reading_minutes: 34
  byline: "github.com/Azure-Samples/Legacy-Modernization-Agents 읽는 데 34분 커밋 8a876dd (2026-11-19) · CHANGELOG 3.0.0 이후 Unreleased"
  human_page: "../../site/2026-12-01-legacy-modernization-agents.html"
---

# COBOL 이관 에이전트, 모델보다 게이트

Project Starforge는 Microsoft Azure-Samples에 올라온 이관 프레임워크로, COBOL을 Java(Quarkus·Spring)나 C#으로 옮겨요. 레포 이름은 Legacy-Modernization-Agents 그대로예요. 파서로 만든 의존성 그래프 위에서 역할별 에이전트가 코드를 옮기면, 빌드와 이름 보존 점수가 그 결과를 걸러요.

## 요약

Project Starforge는 COBOL을 Java나 C#으로 옮기는 Microsoft Azure-Samples의 이관 프레임워크예요. 실행하지 않고 문서와 코드로 읽어 보니, 그래프는 파서가 만들고 모델은 게이트 사이에서만 부르는 구조가 눈에 띄었어요.

**판정: 설계 참고로 권해요** FE 팀이 그대로 쓸 도구는 아니에요. 화면 수백 개를 에이전트로 옮길 계획이라면 그래프는 파서가, 판정은 게이트가 맡는 구조를 빌려 올 만해요.

### 문서로 본 흐름

1. **모델 없이 파싱**: `rekt-full`이 COBOL을 파싱해 Neo4j에 그래프를 넣어요.
2. **묶음과 순서**: estate 그래프로 클러스터와 웨이브를 나누고 `convert-only` 명령을 줘요.
3. **strict gate**: 해시와 의존성 증거가 다 맞아야 모델을 불러요.
4. **에이전트 변환**: 역할별 에이전트가 Java나 C#으로 옮기고, 출력 가드가 빈 답을 걸러요.
5. **기계 검증**: 컴파일과 parity 점수로 재고 정해진 횟수만큼 수리한 뒤 리포트를 써요.

### 왜 읽어 봤나

Fieldbook에서는 레거시 화면 현대화에 여러 도구를 붙여 봤어요. understand-anything으로 JSP가 섞인 화면을 그래프로 그렸고, modern-web-guidance의 legacy-scan으로는 바꿀 자리를 뽑았죠. 다만 대부분 화면 하나나 파일 몇 개 단위였어요. 화면 수백 개를 어떤 순서로, 무엇을 근거로 옮길지는 여전히 사람이 정했고요.

Starforge는 메인프레임 COBOL이 대상이라 FE와 직접 닿지는 않아요. 그런데 구조만 보면 JSP·jQuery 화면을 무더기로 옮기는 일과 모양이 같더라고요. 옮길 코드 전체인 estate를 그래프로 그리고, 함께 옮길 묶음과 순서를 정한 다음, 에이전트에게 맡긴 결과를 기계로 거르거든요. 그래서 실행하는 대신 문서와 코드를 읽으며 FE 팀이 빌려 올 부분을 골랐어요.

**understand-anything**

- 관계 엣지를 LLM이 판단해요
- 사람이 엣지를 하나씩 검토해야 했어요

**Starforge**

- 간선은 파서·정규식 스캐너가 `file:line`과 함께 만들어요
- DependencyMapperAgent도 간선을 만들지 않고 해설만 받아요

### 어떤 도구인가

레포 이름은 Legacy-Modernization-Agents인데 최근 Project Starforge로 이름을 바꿨어요. README의 Acknowledgements를 보면 Microsoft의 Global Black Belt 팀과 Bankdata가 함께 만든 프레임워크예요. COBOL을 Java나 C#으로 옮기고, Java는 기본값인 Quarkus와 Spring Boot 가운데 고를 수 있어요.

구성은 호스트에서 도는 .NET 10 CLI와 포털, 그리고 Docker 컨테이너 둘이에요. 모든 명령은 `doctor.sh`로 들어가는데, 사전 점검과 컨테이너 기동이 다 그 스크립트에 들어 있거든요. 실행 기록과 생성 코드는 SQLite에, 파스 트리와 제어 흐름과 의존성은 Neo4j에 저장돼요. 모델은 어느 컨테이너에도 들어 있지 않고요.

*[그림] 공식 문서의 전체 그림. 4에서 5로 넘어가는 자리에 strict gate가, 6에서 5로는 제한된 수리 루프가 있어요. 그림 속 Bank-of-Z 32/32, CardDemo 41/44는 직접 확인하지 않은 숫자예요.*

이번에 돌려 보지 않은 이유는 무게예요. .NET 10 SDK와 Docker, 모델 키가 다 필요하고 레포의 `source/`가 비어 있어 예제 COBOL도 따로 받아야 해요. 대신 얕게 클론해 README와 `docs/` 문서 29개, 설정과 코드를 읽었어요.

### 모델을 부르는 자리는 일곱 곳

README는 "모델을 부르는 에이전트는 일곱이고, 그 사이는 모두 결정적 코드"라고 해요. 코드를 보면 이 에이전트들은 도구를 스스로 골라 쓰는 자율 에이전트라기보다, 역할마다 프롬프트 파일이 따로 있는 모델 호출에 가까워요. 결정적 코드가 그 호출을 차례로 부르는 구조죠.

순서는 이래요. 먼저 고른 프로그램의 파서 결과와 copybook, 호출 시그니처를 모델 없이 모아요. 그다음이 선택 사항인 역공학, 의존성, 변환이에요. 변환이 끝나면 출력 가드가 비었거나 잘렸거나 자리표시자뿐인 답을 파일로 쓰기 전에 걸러 내요. 이어서 컴파일 게이트가 오류를 기본 3회까지 수리하고, parity 점수가 빈칸을 재서 기본 2회까지 수리한 뒤 리포트를 써요.

*[그림] 공식 그림 "The AI loop". 왼쪽은 모델 없이 사실을 모아 거르는 단계, 가운데는 일을 하나씩 맡은 에이전트, 오른쪽은 컴파일·parity 검증과 수리예요.*

문서에서 눈에 띈 교훈이 하나 있어요. 역공학 결과를 변환에 넣는 옵션이 기본으로 꺼져 있는데, IBM Bank-of-Z 예제에서 업무 규칙 요약을 받은 변환기가 요약을 따라가다 오류와 abend 처리를 빠뜨렸대요. 그래서 요약이 원문과 다르면 COBOL 원문이 먼저예요. 화면 변환에도 그대로 통할 얘기죠.

### 그래프는 파서가 만들어요

그래프는 두 겹이에요. estate 그래프는 정규식 스캐너가 CALL, COPY, EXEC SQL 테이블, EXEC CICS, JCL 같은 것을 읽어 만들어요. 모델도 Docker도 필요 없고, 간선마다 근거가 된 파일과 줄이 붙어요. 이 위에서 Louvain 커뮤니티 탐지로 클러스터를 나누는데, 방문 순서를 고정해 둬서 소스가 같으면 결과도 늘 같게 나와요.

또 한 겹인 REKT 그래프는 cobol-rekt 컨테이너가 AST와 제어 흐름, 데이터 구조를 내보내 Neo4j에 넣은 거예요. 이 그래프가 쓰이는 곳이 변환 직전의 strict gate예요. 프로그램마다 의존성 증거 파일이 있어야 하고, 원본의 SHA-256과 다섯 종류의 커버리지가 다 맞아야 하죠. 하나라도 어긋나면 모델을 부르기 전에 이유를 남기고 실패해요.

*[그림] Bank-of-Z의 DELCUS가 변수로 EXEC CICS LINK하는 예. 파서가 그 값이 INQCUST로 고정돼 있음을 확인하고 경로와 SHA-256까지 기록해야 eligible이 돼요.*

DependencyMapperAgent는 이름과 달리 간선을 만들지 않아요. 프롬프트부터 "Do not discover, add, remove or infer dependency edges"로 시작하거든요. README의 설명보다 코드 쪽이 더 보수적인 셈이에요.

### 포털은 estate를 이렇게 보여 줘요

포털 McpChatWeb은 탭 아홉 개로 estate를 보여 주는데, 중심은 Estate Mission Control이에요. Explore 모드는 estate 전체를 그래프 하나로 그리고 업무 기능이나 클러스터 단위로 묶어요. 프로그램을 두른 링 색은 의존성 증거 상태예요. 초록이라고 "변환됨"이나 "동작이 같음"은 아니라는 말을 문서가 여러 번 적어 뒀고요.

Carve-out plan 모드로 바꾸면 웨이브 계획이 나와요. 공통 copybook 같은 허브는 0번 웨이브에 넣고, 클러스터는 자기가 호출하는 클러스터 다음에 와요. Stage slice를 누르면 옮길 프로그램과 빠진 것, 그대로 복사해 쓸 `convert-only` 명령이 함께 떠요. 의존성 정책을 통과하지 못한 선택에는 명령을 아예 주지 않아요.

*[그림] Explore 모드. 문서에 따르면 Bank-of-Z 예제로, 프로그램 43개·31,262줄이 업무 기능별 상자로 묶여 있어요.*

*[그림] 클러스터 하나의 Stage slice. 점수 내역과 변환할 프로그램 14개, 소스에 없는 7개, 복사할 명령이 한 화면에 있어요.*

*[그림] AST Explorer의 Raw AST 보기. README 데모 GIF에서 한 프레임을 잘라 왔어요.*

AST Explorer는 파서가 본 것을 원문 옆에 나란히 보여 줘요. 문서는 이 탭을 "변환 전에 파스 빈틈을 확인하는 곳"이라고 부르는데, AST에 없는 문장은 호출 그래프도 준비 판정도 모르기 때문이에요.

### 검증은 어디까지 해 주나

parity 점수는 COBOL이 선언한 이름이 생성 코드에 남았는지를 네 축으로 재요. 문단·섹션, 데이터 필드, 호출 대상, SQL 테이블이에요. 한 축이 통째로 사라지면 점수와 상관없이 실패로 치는데, 모든 CALL을 잃어도 가중 점수가 0.80이라 기준 0.75를 넘어 버리기 때문이죠.

문서는 이 점수의 한계도 감추지 않아요. "parity 1.00이어도 틀린 변환일 수 있다"며 PIC 정밀도나 제어 흐름 순서처럼 재지 않는 것을 표로 적어 둬요. COBOL과 동작이 같은지는 "검증 안 됨"이고요. 테스트 생성 기능도 없어요. `IUnitTestAgent` 인터페이스는 있는데 구현한 클래스는 클론에서 찾지 못했어요.

*[그림] 검증을 통과한 프로그램이 Java 서비스가 되기까지의 단계와 COBOL → Java 대응표. 빨간 상자에는 깨끗한 컴파일이 같은 동작의 증명은 아니라고 적혀 있어요.*

- 7 개: 모델을 부르는 에이전트, 그 사이는 결정적 코드 (README)
- 3 · 2 회: 컴파일·parity 수리 상한 기본값
- 1.00 → 0.27 점: 보정 표의 충실한 변환과 일부를 뺀 변환 (기준 0.75)
- 73,302 줄: 테스트를 뺀 C#, 클론에서 직접 셈

테스트에 대한 문서의 입장은 분명해요. 변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니라는 거예요. FE 팀이 AI로 테스트를 만들 때도 새겨 둘 만한 문장이죠.

### FE 팀이 빌려 올 만한 것

여기부터는 구조만 빌려 온 아이디어고, 하나도 해 보지 않았어요. 첫째는 화면 의존성 그래프를 파서로 만드는 거예요. JSP의 include, `<script src>`, `$.ajax`·`fetch`의 URL, form action을 간선으로 두고 간선마다 `file:line`을 남기는 식이죠. `util.js` 같은 허브는 0번 웨이브로 먼저 옮기고요.

둘째는 게이트와 화면 parity예요. 공통 JS와 API 계약, 권한 체크가 확인되지 않은 화면은 모델을 부르기 전에 이유를 남기고 보류해요. 변환 뒤에는 input name, 버튼·액션, 호출 API 경로 같은 축으로 이름이 남았는지 재고요. 셋째로 테스트 기대값은 as-is 화면 기록에서 가져와요. Playwright로 as-is 시나리오를 기록해 to-be에 재생하면, 코드와 테스트가 같은 오해를 공유하는 일을 피할 수 있을까요? 해 볼 만한 가설이에요.

*[그림] 직접 그린 그림. 위 줄은 Starforge의 단계, 아래 줄은 FE 화면 이관에 옮겨 본 아이디어예요(해 보지 않음).*

### 읽어 보니

**좋은 점**

- 간선은 파서와 스캐너가 만들고 모델은 해설만 써요
- 간선마다 `file:line`, 입력마다 SHA-256이 붙어요
- 증거가 모자라면 모델을 부르기 전에 멈춰요
- "모름"을 0이나 통과로 바꾸지 않아요

**아쉬운 점**

- 무거워요. .NET 10 SDK, Docker, 모델 키, 예제 COBOL이 필요해요
- 테스트 생성 에이전트는 인터페이스만 있어요
- COBOL과 동작이 같은지는 문서도 "검증 안 됨"으로 둬요
- README와 코드가 어긋나는 곳이 있어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 화면 수백 개를 옮길 순서와 근거를 정하려는 팀
- AI 변환 결과를 거를 게이트를 설계할 때

**이럴 땐 글쎄요**

- JSP·jQuery 화면을 바로 옮겨 줄 도구를 찾을 때
- 키 없이 가볍게 돌려 보고 싶을 때

### 어디에 써먹을 수 있을까

- **화면 의존성 그래프를 파서로 만들 때** [아이디어]: JSP·JS에서 include, `$.ajax` URL, form `action` 같은 관계를 결정적으로 뽑아 `file:line` 근거를 남기는 구상이에요. 하나도 해 보지 않았어요.
- **단계별 에이전트와 프롬프트 파일을 둘 때** [아이디어]: 분석, 규칙 추출, 변환, 수리 네 단계로 나누고 프롬프트는 `prompts/*.md`로 레포에 두는 구조예요. 문서와 코드만 읽고 정리한 아이디어예요.
- **리뷰 게이트와 화면 일치 점수를 둘 때** [아이디어]: 변환 전에 권한 체크가 확인되지 않은 화면은 보류하고, 변환 뒤 입력칸·버튼·API 경로 일치를 점수로 매겨요. 실제로 돌려 보지는 않았어요.
- **테스트 기대값을 옛 화면 기록에서 가져올 때** [아이디어]: Playwright로 옛 화면의 상태와 요청·응답을 기록하고 같은 시나리오를 새 화면에 재생해 비교해요. 이어지는 조각은 다른 글에서 일부만 해 봤어요.

### 설치 전에 알아 둘 것

- [높음] `./doctor.sh setup`은 Copilot CLI가 0.0.394보다 낮으면 묻지 않고 `npm install -g @github/copilot@latest`를 실행해요.
- [높음] 포털은 코드상 `ListenAnyIP(portalPort)`로 인증 없이 열리고 쓰기 엔드포인트도 있는 것으로 보여요(실행 확인 안 함).
- [중간] `./doctor.sh portal`은 5028 포트를 쓰는 프로세스를 먼저 종료해요.
- [낮음] 채팅 내보내기와 `Logs/`에 프롬프트·소스·응답이 남아요. 진단 자료로 공유하지 마세요.

### 돌려 본다면

문서 기준 순서예요. 이번에는 실행하지 않았어요.

```
git clone https://github.com/Azure-Samples/Legacy-Modernization-Agents.git
cd Legacy-Modernization-Agents
./doctor.sh setup                       # 제공자·자격 증명·모델·Neo4j 비밀번호 (Copilot이면 CLI 설치·로그인)
cp -r /path/to/your/cobol/* source/     # source/는 비어 있어요
./doctor.sh rekt-full                   # 모델 없이 파싱과 그래프 적재 (Docker 필요)
./doctor.sh estate                      # 웨이브·클러스터 계획 (모델·Docker 없이)
./doctor.sh convert-only --language Java --program ORDMAIN.cbl --dry-run   # 모델 호출 없이 선택 확인
```

## 세 줄 요약

- Starforge는 `doctor.sh`로 부르는 .NET 10 CLI, `localhost:5028` 웹 포털, Docker 컨테이너 두 개(COBOL 파서 `cobol-rekt`와 Neo4j 5.15.0)로 돌아가요. COBOL·copybook·BMS·JCL을 `source/`에 넣으면 `rekt-full`이 모델 없이 파싱해 그래프부터 만들고 에이전트는 그중 고른 프로그램만 Java나 C#으로 옮겨요. 라이선스는 MIT, 별은 237개예요.
- README 기준으로 모델을 부르는 에이전트는 일곱인데, 그 사이의 의존성 그래프·준비 판정·출력 검사·빌드·parity 점수는 모두 결정적 코드예요. 간선도 파서가 만들어서 이름이 DependencyMapperAgent인 에이전트조차 모델에게는 해설만 받아요. 테스트를 만드는 에이전트는 없고 인터페이스만 있는데, 문서 스스로 "컴파일된다고 동작이 같은 건 아니다"라고 적어 둬요.
- 대상이 메인프레임 COBOL 백엔드라 FE 화면까지 옮겨 주지는 않아요. 그래도 JSP·jQuery 화면을 옮기는 FE 팀이라면 그래프는 파서로 만들고 모델 호출은 게이트 사이에 두는 구조, `file:line`과 해시로 근거를 남기는 방식, parity 점수 설계를 빌려 올 만해요. 포털은 코드만 보면 인증 없이 모든 네트워크 인터페이스에 열리는 것 같아 주의해야 해요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> Starforge를 돌리려면 .NET 10 SDK와 Docker가 있어야 해요. Docker로는 Neo4j와 파서 이미지를 띄우는데, 파서 이미지는 빌드할 때 GitHub에서 cobol-rekt를 받아 Maven으로 빌드해요. 여기에 Azure OpenAI 키나 `az login`, 또는 GitHub Copilot 로그인도 필요해요. 역공학과 변환은 첫 단계부터 모델을 불러 토큰을 쓰는 데다, 레포의 `source/`가 비어 있어 예제 COBOL도 따로 받아야 하고요. 무겁고 키가 필요한 레포는 문서로 정리한다는 이 노트의 방침대로, 모델이 필요 없는 `rekt-full`·`estate`도 돌리지 않았어요. 대신 레포를 얕게 클론해 README와 `docs/` 문서 29개, 설정과 코드를 읽었어요. 숫자는 클론에서 직접 센 것과 문서에 적힌 것을 나눠 적었어요. 화면 이미지는 레포의 공식 그림과 데모 GIF에서 뽑은 한 프레임이에요. FE 대응 그림 하나만 직접 그렸어요.

Fieldbook에서는 레거시 화면 현대화에 여러 도구를 붙여 봤어요. understand-anything으로 JSP가 섞인 화면을 그래프로 그려 봤고 modern-web-guidance의 `legacy-scan`으로는 바꿀 자리를 뽑았어요. as-is와 to-be는 Playwright와 chrome-devtools-mcp로 비교했고요. 다만 대부분 화면 하나나 파일 몇 개 단위였어요. 화면 수백 개를 어떤 순서로, 무엇을 근거로 옮길지는 여전히 사람이 정했어요.

README의 Acknowledgements를 보면 Project Starforge는 Microsoft의 Global Black Belt 팀과 Bankdata가 함께 만든 COBOL 이관 프레임워크예요. 메인프레임 COBOL이 대상이라 FE와 직접 닿지는 않아요. 그래도 구조만 보면 JSP·jQuery 화면을 무더기로 옮기는 일과 모양이 같아요. estate, 곧 옮길 코드 전체를 그래프로 그리고 함께 옮길 묶음과 순서를 정한 다음, 에이전트에게 맡긴 결과를 기계로 거르거든요. 그래서 실행하는 대신 코드와 문서를 읽으며 FE 팀이 빌려 올 부분을 골라 봤어요.

understand-anything 글에서는 관계 엣지가 모두 LLM 판단이라 사람이 하나하나 검토해야 했죠. Starforge는 거꾸로 그래프를 만드는 자리에 모델을 넣지 않아요. 이 글도 그 차이를 중심에 두고 읽었어요.

## Starforge는 무엇을 하나

레포 이름은 Legacy-Modernization-Agents인데, 최근 Project Starforge로 이름을 바꿨어요. 레포 이름과 URL은 그대로고요. README는 이 프레임워크를 "COBOL 같은 레거시 코드를 Java나 C# .NET으로 옮기는 AI 에이전트의 능력을 보여 주려고 만든" 것이라고 소개해요. Java로 옮길 때는 Quarkus(기본값)와 Spring Boot 가운데 고를 수 있어요. 모델은 Azure OpenAI(Responses API와 Chat Completions), GitHub Copilot SDK, OpenAI를 써요.

구성은 호스트에서 도는 .NET CLI와 포털, 그리고 Docker 컨테이너 둘이에요. 모든 명령은 `doctor.sh`로 들어가는데, 필요한 컨테이너도 이 스크립트가 알아서 띄워요. COBOL 파서인 `cobol-rekt` 컨테이너는 네트워크 포트가 없어요. `cobol-migration-neo4j`도 브라우저용 `127.0.0.1:7474`와 Bolt용 `127.0.0.1:7687`에만 열려요. 모델은 어느 컨테이너에도 들어 있지 않아요. README에는 "소스 코드는 설정한 제공자로 가는 프롬프트 안에서만 기계를 떠난다"고 적혀 있어요. 저장소는 둘이에요. 실행 기록과 분석 결과, 생성 코드는 SQLite `Data/migration.db`에, 파스 트리와 제어 흐름, 의존성은 Neo4j에 들어가요.

*[그림] 공식 문서에 실린 전체 그림이에요. 4에서 5로 넘어가는 자리에는 "증거가 없으면 AI 변환도 없다"는 strict gate가 있어요. 6에서 5로는 컴파일·parity 오류를 되돌려 보내는 제한된 수리 루프가 돌고요. 그림 속 Bank-of-Z 32/32, CardDemo 41/44는 직접 확인하지 않은 숫자예요. 출처: Legacy-Modernization-Agents GitHub (docs/framework-end-to-end-v2.png)*

70MB짜리 depth 1 클론에서 직접 세어 봤어요. 테스트를 뺀 C#이 73,302줄, 파일 138개짜리 테스트 C#이 30,077줄이었고 포털 프런트엔드의 JS·CSS·HTML은 22,705줄이었어요. 에이전트 프롬프트는 12개 파일에 67,355바이트고요. 레포는 2025년 6월에 만들어졌는데 GitHub 릴리스는 없어요. CHANGELOG의 마지막 번호는 3.0.0(2026-03-17)이고 그 뒤 변경은 Unreleased에 쌓여 있어요.

## 문서와 코드로 살펴봤어요

문서를 사용 흐름, 에이전트 역할, 파싱과 그래프, 포털, 사람이 검토하는 곳, 테스트 순으로 읽어 나갔어요. 아래 명령은 전부 문서에 적힌 것이에요. 돌려 본 건 하나도 없어요.

### 파싱은 모델 없이, 변환은 고른 것만

README의 빠른 시작은 `setup` → `source/`에 복사 → `rekt-full` → `portal` → 옮길 프로그램 고르기 → `reverse-eng` → (프롬프트 수정) → `convert-only` 또는 `run` 순서예요. README는 "`dotnet run` 말고 항상 `./doctor.sh`를 쓰라"고 강조하는데, 사전 점검과 컨테이너 기동, 동시 실행 방지가 다 그 스크립트에 들어 있거든요. 명령표에는 "모델을 부르나?"라는 열이 따로 있어요.

| 명령 | 하는 일 | 모델 |
| --- | --- | --- |
| `./doctor.sh setup` | 제공자, 자격 증명, 모델, Neo4j 비밀번호를 `Config/ai-config.local.env`(git 무시)에 써요 | 목록 조회만 |
| `./doctor.sh rekt-full [--parallel N]` | REKT로 COBOL 파싱, JCL 사실 추출, Neo4j 적재. 빠진 copybook은 `output/rekt/missing-copybooks.txt` | 아니요 |
| `./doctor.sh portal` | 포털 `http://localhost:5028` | 채팅만 |
| `./doctor.sh estate [C01]` | 소스만으로 웨이브·클러스터 계획, 클러스터 하나의 `convert-only` 명령 | 아니요(Docker도 불필요) |
| `./doctor.sh reverse-eng [--program …]` | 업무 목적·유스케이스·규칙·용어집을 `output/reverse-engineering-details.md`와 DB에 | 예 |
| `./doctor.sh convert-only` | `--language Java|CSharp`, `--java-framework Spring`, `--program`, `--include-callees`, `--job`, `--dry-run`, `--clean-output` | 예(`--dry-run`은 아니요) |
| `./doctor.sh run` | 역공학 → 변환 → 포털 | 예 |

```
./doctor.sh convert-only --language Java --program ORDMAIN.cbl --dry-run    # 모델 호출 없이 선택만 확인
./doctor.sh convert-only --language CSharp --program orders/cbl/ORDMAIN.cbl --include-callees --clean-output
./doctor.sh run --job NITEJ001 --language CSharp                          # JCL 잡 하나와 그 잡이 돌리는 프로그램
```

결과는 날짜가 붙은 실행 폴더 `output/<language>/<run>/`에 쌓여서 이전 결과를 덮어쓰지 않아요. 폴더 안에는 `compile-status.json`과 `conversion-parity.json`, 마이그레이션 리포트가 함께 생기는데, Java일 때는 첫 파일 이름이 `java-compile-status.json`이에요. copybook은 따로 고를 필요가 없어요. 그 copybook을 `COPY`하는 프로그램이 데리고 들어오니까요.

### 에이전트 역할과 파이프라인

README는 "모델을 부르는 에이전트는 일곱이고, 그 사이는 모두 결정적 코드"라고 해요. 코드에서 실제로 모델을 부르는 클래스는 `Agents/` 아래의 `*Agent.cs`들과 큰 파일용 chunk-aware 변환기예요. 이들은 모두 `Agents/Infrastructure/AgentBase.cs`를 상속해 `Microsoft.Extensions.AI`의 `IChatClient`로 모델을 불러요. 그러니 도구를 스스로 골라 쓰는 자율 에이전트라기보다, 역할마다 프롬프트 파일이 따로 있는 모델 호출을 결정적 코드가 차례로 부르는 구조에 가까워요. 다만 README와 `docs/getting-started.md`는 Microsoft Agent Framework(`Microsoft.Agents.AI.*`)를 쓴다고 하는데, 클론의 csproj와 코드에서는 그 패키지 참조를 찾지 못했어요.

| 역할 | 클래스 · 프롬프트 | 받는 것 → 내는 것 |
| --- | --- | --- |
| COBOL 분석 | `CobolAnalyzerAgent` · `CobolAnalyzer.md` | COBOL 원문 → 구조·변수·문단·SQL 분석(`CobolAnalysis`), SQLite에 저장 |
| 업무 규칙 추출 | `BusinessLogicExtractorAgent` · `BusinessLogicExtractor.md` | 분석 결과와 용어집 → 업무 목적, 유스케이스, 규칙. 규칙마다 `Source: 파일:시작-끝` 근거를 요구해요 |
| 의존성 | `DependencyMapperAgent` · `DependencyMapper.md` | 검증된 파서 내보내기 → 의존성 맵. 모델은 "advisory commentary"만 써요(아래에서 다시 봐요) |
| 변환 | `JavaConverterAgent`, `CSharpConverterAgent`, `ChunkAware*Converter` · `JavaConverter.md`, `JavaSpringConverter.md`, `CSharpConverter.md` 등 | 원문, 분석, 파서 사실, (선택) 업무 규칙 → Java/C# 파일 |
| 컴파일 수리 | `CompileRepairAgent` · `CompileRepair.md` | C# `dotnet build` 오류와 해당 파일 → 파일별 수정. 오류가 늘면 그 회차를 되돌려요 |
| parity 수리 | `ParityRepairAgent` · `ParityRepair.md` | 원문, 생성 파일, 측정한 빈칸 → 다시 쟀을 때 나아진 경우만 채택. Java 컴파일 수리도 이 에이전트가 맡아요 |

순서는 README의 에이전트 흐름도와 `Processes/MigrationProcess.cs`의 Step 1~6 주석이 똑같아요. 먼저 고른 프로그램의 파서 결과와 copybook, 호출 시그니처를 모델 없이 모아요. 문서는 이것을 "모든 에이전트가 받는 기준 사실"이라고 불러요. 그다음이 역공학(선택), 의존성, 변환이에요. 변환이 끝나면 `Agents/ConversionOutputGuard.cs`의 출력 가드가 비었거나 잘렸거나 자리표시자뿐인 답을 파일로 쓰기 전에 걸러 내요. 이어서 컴파일 게이트가 `dotnet build`나 `mvn -B -q -DskipTests compile`을 돌리는데, 게이트 코드는 `Helpers/CSharpCompileGate.cs`와 `Helpers/JavaCompileGate.cs`에 있어요. 오류가 나면 `CompileGate.MaxRepairRounds`만큼, 기본값으로는 3회까지 수리해요. 마지막으로 parity 점수가 빈칸을 재서 `PARITY_REPAIR_MAX_ROUNDS`(기본 2)회까지 수리한 뒤 리포트를 써요.

*[그림] 공식 그림 "The AI loop"예요. 왼쪽은 모델 없이 사실을 모아 strict gate로 거르는 단계예요. 가운데에는 일을 하나씩 맡은 에이전트가 있고 오른쪽은 컴파일(최대 3회)·parity(최대 2회) 검증과 수리예요. 출처: Legacy-Modernization-Agents GitHub (docs/ai-loop-v2.png)*

큰 프로그램은 3,000줄이나 150K자를 넘으면 DIVISION → SECTION → 문단 경계에서 잘라요. 설정은 `Config/appsettings.json`의 `ChunkingSettings`에 모여 있어요. 청크당 최대 줄 수 `MaxLinesPerChunk`는 1500, 겹치는 줄 수 `OverlapLines`는 300이에요. 최근 3개 청크를 그대로 두는 `FullDetailChunkWindow`는 3, 오래된 청크를 줄이는 `CompressionRatio`는 0.3이고요. 문서에 따르면 앞 청크에서 정한 메서드 시그니처와 타입 매핑을 이름 레지스트리로 넘기기 때문에 청크끼리 이름이 어긋나지 않는대요.

역공학 결과를 변환에 넣는 옵션은 기본으로 꺼져 있어요. `convert-only`에서 Y를 고르거나 `--reuse-re`를 줘야 켜지는데, 그 이유도 문서에 적혀 있어요. IBM Bank-of-Z 예제에서 업무 규칙 요약을 받은 변환기가 문단을 다 옮기지 않고 요약을 따라가다가 오류와 abend 처리를 빠뜨렸대요. 그래서 요약은 참고로만 써요. 요약이 원문과 다르면 COBOL 원문이 먼저고 파서 사실이 그다음이에요. 화면 변환에도 그대로 통할 교훈이죠.

프롬프트는 `Agents/Prompts/*.md`에 역할마다 하나씩 있어요. 메시지는 `## SECTION: System`/`User`로 나뉘어요. `{{CodebaseProfile}}` 자리에는 실행할 때 estate 요약이 들어가고요. 포털의 Prompt Studio는 파일 끝 `<!-- prompt-studio:begin -->` 블록만 고치고 사람이 쓴 부분은 건드리지 않아요. 마이크로서비스 모드는 따로 없으니, 어느 프로그램이 어느 서비스에 속하는지나 서비스 사이 계약, 트랜잭션 규칙은 사람이 프롬프트에 직접 써 넣어야 해요. 이 내용은 `docs/customizing-agent-prompts.md`에 정리돼 있어요.

### 코드를 어떻게 파싱하고 그래프로 만드나

그래프는 두 겹이에요. 포털의 Estate Mission Control이 쓰는 estate 그래프가 하나, 파서가 만든 REKT 그래프가 또 하나예요.

**estate 그래프**는 `Estate/EstateSourceScanner.cs`의 정규식 스캐너가 만들어요. COBOL에서는 `CALL`, `COPY`, 읽기와 쓰기를 나눈 `EXEC SQL` 테이블, `EXEC CICS LINK/XCTL`과 맵·트랜잭션, `SELECT … ASSIGN`을 읽어요. 여기에 JCL의 `EXEC PGM=`, BMS 맵, CSD, CICS YAML, DDL의 `CREATE TABLE`, z/OS Connect API 정의까지 노드로 올려요. 간선마다 근거가 된 파일과 줄이 붙는데, 간선 하나에 최대 `MaxEvidencePerEdge`인 20줄까지예요. 모델도 Docker도 필요 없이 결과가 `output/estate/estate-graph.json`으로 나와요. 변수로 부르는 `CALL WS-PROGRAM-NAME`은 조금 다르게 다뤄요. 그 변수에 리터럴을 넣는 줄이 없으면 간선으로 치지 않고 따로 모아 두거든요.

이 그래프 위에서 묶음을 나누는 코드는 `Estate/EstateAnalysis.cs`, 설정은 `EstateGraph`에 있어요.

- 허브: 연결이 `HubMinDegree`(4) 이상이면서 상위 `HubPercentile`(0.9)에 드는 노드예요. 공통 copybook이나 유틸 프로그램이 이런 허브죠. 허브를 지나는 간선은 `HubEdgeFactor`(0.25)를 곱해 약하게 쳐요.
- 결합도: 두 프로그램 사이 간선을 종류별 가중치로 더해요. `call` 3, `sameJob` 2, `datasetFlow` 2, `sharedTableWrite` 2, `sharedTableRead` 0.5, `sharedCopybook` 0.25.
- 클러스터: Louvain 커뮤니티 탐지(`LouvainResolution` 1.0)로 나눠요. 방문 순서를 고정해 두어서 소스가 같으면 클러스터도 늘 같게 나와요.
- carve score: cohesion 0.4, completeness 0.3, independence 0.2, size 0.1을 가중 평균한 값이에요. 75 이상이면 low-risk, 50 이상이면 moderate, 그보다 낮으면 core로 나눠요.
- 웨이브: 허브는 공유 서비스로 보고 0번 웨이브에 넣어요. 클러스터는 자기가 호출하는 클러스터 다음 웨이브에 와요. 같은 웨이브 안에서는 carve score가 높은 쪽이 먼저예요.

**REKT 그래프**는 `cobol-rekt` 컨테이너가 만들어요. `tools/cobol-rekt/Dockerfile`을 보면 빌드할 때 avishek-sen-gupta/cobol-rekt의 `v0.1.0-RC6` 태그를 클론한 뒤, `tools/cobol-rekt/patches/`에 있는 패치 41개를 적용해 Java 21로 빌드해요. 파서는 프로그램마다 JVM 하나씩 띄워 AST와 제어 흐름(CFG), 데이터 구조를 JSON으로 내보내요. 파싱에 앞서 BMS 맵셋에서 symbolic map copybook(`<map>I`/`<map>O`)을 만드는데, 이 단계는 `REKT_NO_BMS_MAPS=true`로 끌 수 있어요. 이름은 같은데 내용이 다른 copybook이 보이면 거기서 멈추고요. 그다음 `Cli/GraphIngestCommand.cs`와 `Persistence/GraphIngest/`에 있는 `graph-ingest`가 결과를 Neo4j에 넣어요. 코드에서 확인한 관계는 `ASTNode`의 `CONTAINS`, CFG의 `FOLLOWED_BY`·`JUMPS_TO`, `DataStructure`의 `CONTAINS`·`FLOWS_INTO`·`REDEFINES`, JCL의 `RUNS`·`READS`·`CREATES`·`FEEDS` 같은 것들이에요. 노드마다 실행 ID가 붙어서 스캔끼리 서로 덮어쓰지 않아요. `schema.cypher`에는 원문 검색용 전문 인덱스 `cobol_search`도 있어요.

변환 직전의 **strict gate**를 보면 이 그래프를 어디에 쓰는지 알 수 있어요. 우선 프로그램마다 `output/rekt/<relativePath>.report/dependency-evidence.json`이 있어야 해요. 그 밖에 원본 파일의 SHA-256, 파서 내보내기의 해시와 종료 코드, `COPY`·`CALL`·`EXEC_SQL`·`EXEC_CICS`·`FILE_IO` 다섯 종류가 모두 `complete`인 커버리지, 정의 파일들의 해시, 해결 안 된 입력 없음, 자리표시자 오염 없음이 다 맞아야 하죠. 하나라도 어긋나면 모델을 부르기 전에 실패하면서 이유를 남겨요. 빠진 copybook을 컴파일되는 스텁으로 메우지 말라는 말은 문서 곳곳에 되풀이돼요. 일부만 옮기고 싶다면 `--dependency-mode draft`로 증거가 완전한 프로그램만 고를 수 있어요. 이때는 모델을 부르기 전에 `draft-conversion-plan.json`과 `DRAFT-NOT-VERIFIED.txt`부터 쓰고 결과도 끝까지 Partial로 남아요.

*[그림] Bank-of-Z의 DELCUS가 변수로 EXEC CICS LINK하는 예예요. 파서가 그 값이 INQCUST로 고정돼 있음을 확인하고 CSD 정의와 소스가 모두 있는지 본 다음, 경로와 SHA-256까지 기록해야 eligible이 돼요. 값이 실행 중에 바뀔 수 있다면 이유를 달고 막히고요. 출처: Legacy-Modernization-Agents GitHub (docs/end-2-end-01-v2.png)*

DependencyMapperAgent는 좀 재미있어요. 이름은 에이전트인데 간선을 만들지 않거든요. 클래스 주석은 "Maps verified REKT disk exports, with optional separate advisory AI commentary"이고 프롬프트의 `AnalysisSystem` 절은 "Do not discover, add, remove or infer dependency edges"로 시작해요. Mermaid 의존성 그림도 모델 없이 코드로 그려요. 그러니 README의 "DependencyMapperAgent가 CALL·COPY·파일·SQL 관계를 Neo4j에 기록한다"는 설명보다 코드 쪽이 더 보수적이에요. 모델이 그린 그래프를 사람이 검토해야 했던 understand-anything과 가장 크게 다른 점도 여기예요.

### 포털은 estate를 어떻게 보여 주나

포털 `McpChatWeb`은 탭 아홉 개로 estate를 보여 줘요. 파서 결과를 읽는 탭은 `rekt-full`을 먼저 돌려 둬야 내용이 채워져요.

| 탭 | 보여 주는 것 |
| --- | --- |
| 🕸 Dependency Graph | 프로그램과 copybook의 CALL·COPY·파일 의존성 |
| 🏗️ Architecture | REKT 그래프를 레이어, 컴포넌트, 기술 지도, 모듈, 도달성으로 |
| 🛰 Estate Mission Control | estate 전체 그래프와 carve-out 계획 |
| 🔁 AI Loop | 실행별 모델 호출, 재시도, 폴백, 품질 게이트 |
| 🧭 Modernization Intelligence | 파서에서 잰 프로그램별 사실(근거 포함)과 parity 리포트 |
| 🌳 AST Explorer | 프로그램 하나의 파스 트리와 원문 |
| 🎯 Convert Programs | parse fidelity로 프로그램을 고르고 명령 받기 |
| 🔎 Program Explorer | 프로그램 하나가 무엇을 건드리고 변환할 준비가 됐는지 |
| 🧩 Missing Copybooks | 참조되지만 소스에 없는 copybook, 영향받는 프로그램 수 순 |

그중 중심은 Estate Mission Control이에요. 맨 위 KPI 줄에 프로그램 수와 줄 수, 트랜잭션·API·배치 잡 같은 진입점, 데이터 저장소, 파싱 비율, 변환된 프로그램, 클러스터, 주의가 필요한 것이 나와요. Explore 모드에서는 estate 전체를 그래프 하나로 그리고 업무 기능·클러스터·estate 단위로 묶어 보여 줘요. 프로그램을 두른 링 색은 의존성 증거 상태를 뜻해요. 빨강은 증거 없음, 주황은 거절됨, 초록은 검사 통과, 회색은 모름이에요. 초록이라고 "변환됨"이나 "동작이 같음"은 아니라는 말을 문서가 여러 번 적어 두었어요. 노드를 누르면 호출·읽기·쓰기가 `file:line` 근거와 함께 떠요.

*[그림] Estate Mission Control의 Explore 모드로, 문서에 따르면 IBM Bank-of-Z 예제 화면이에요. 프로그램 43개·31,262줄, 노드 74개·간선 124개가 업무 기능별 상자로 묶여 있어요. 오른쪽 패널에는 "모든 노드와 간선이 결정적 빌더에서 file:line 근거와 함께 나왔다"는 문구가 있어요. 포털에 다크 테마밖에 없어서 원본 그대로 실었어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/estate-mission-control-overview.png)*

Carve-out plan 모드로 바꾸면 웨이브 계획이 나와요. 클러스터 카드에는 이 묶음이 왜 생겼는지, 진입점, 함께 옮길 **소유 데이터**, 서비스 API가 될 들어오는 호출, 소스에 없는 참조가 담겨요. 다른 클러스터와 같이 쓰는 **공유 데이터**도 카드에 나오는데, 이건 데이터 접근 API나 동기화가 필요한 부분이에요. Stage slice를 누르면 옮길 프로그램과 클러스터 밖에서 부르는 것, 빠진 것이 나오고 그대로 복사해 쓸 `convert-only` 명령도 같이 떠요. 의존성 정책을 통과하지 못한 선택에는 명령을 아예 주지 않아요.

*[그림] 클러스터 하나의 Stage slice예요. cohesion 35%, completeness 57%, independence 67%, size 100%라는 점수 내역과 변환할 프로그램 14개, 빨갛게 표시된 소스에 없는 7개, 복사할 명령이 한 화면에 모여 있어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/estate-mission-control-slice.png)*

포털에서 Send to AI loop로 바로 변환을 시작할 수도 있어요. 시작하기 전에 실제 프롬프트 템플릿을 보여 주는 확인 창이 뜨는데, 거기서 편집을 고르면 시작이 취소돼요. 업무 기능 이름은 `EstateGraph.DomainRules`의 정규식으로 붙여요. 예를 들어 `ABND|ABEND|ERRH`에 걸리면 `"Error handling"`이 되는 식이에요. 기본값은 일반적인 규칙이라 estate마다 고치라고 하고요.

AST Explorer는 파서가 본 것을 원문 옆에 나란히 보여 줘요. Structure 보기는 섹션과 문단을, Raw AST 보기는 파서 노드를 그대로 보여 주고요. 문서는 이 탭을 "변환 전에 파스 빈틈을 확인하는 곳"이라고 불러요. AST에 없는 문장은 파싱되지 않은 것이라서 호출 그래프도 준비 판정도 그 줄을 모르거든요. 다만 프롬프트에는 원문이 같이 들어가니, 이것이 "모델이 그 줄을 못 봤다"는 증거는 아니고 검증 위험이라고 선을 그어요. 깨끗하다는 라벨도 "진단이 기록되지 않음"이라는 뜻이지 "의존성 준비 완료"는 아니에요.

*[그림] AST Explorer의 Raw AST 보기예요. 왼쪽에 파서 노드 그래프가 있고 오른쪽 Inspector에는 고른 문단이 어떤 문장(MOVE, IF, PERFORM…)으로 이뤄졌는지 나와요. 279프레임짜리 README 데모 GIF에서 162번째 프레임을 잘라 왔어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/ast-explorer-raw-ast.gif)*

AI Loop는 실행마다 Discover, Analyze, Convert, Test, Compile, Parity, Report 단계를 원형으로 그려요. 모델 루프·컴파일·parity·JCL 잡 게이트는 카드로 보여 주고요. 데이터는 `output/.metrics/<runId>.jsonl`에 쌓이는 이벤트예요. `run_started`, `llm_request_started`, `llm_call`, `llm_retry`, `llm_fallback`, `validation_completed` 같은 것들인데, 이벤트에 소스·프롬프트·응답은 넣지 않는대요. 표시 규칙도 꼼꼼해요. "Ended"는 통과가 아니라 구간이 끝났다는 뜻이에요. "Not recorded"는 기록이 없다는 뜻일 뿐 건너뛰었다는 말이 아니에요. 진행률 역시 퍼센트가 아닌 관찰한 단계 수로 보여 줘요. 모델 루프 게이트는 폴백이 `AiLoop.MaxFallbacks`(0)를 넘거나 실패 비율이 `MaxFailedCallRate`(0.1)를 넘으면 경고해요.

FE 개발자라 포털 코드도 잠깐 들여다봤어요. `McpChatWeb/wwwroot/` 아래에 프레임워크 없는 바닐라 JS 파일 22개가 있어요. Estate Mission Control은 레포에 들어 있는 Cytoscape와 fCoSE 레이아웃으로, Dependency Graph는 unpkg에서 받는 `vis-network@9.1.2`로 그려요. 마크다운은 jsDelivr의 `marked`를 쓰는데, `@11.1.0`으로 고정한 줄과 버전 없는 줄이 둘 다 섞여 있더라고요. 문서에 따르면 테마는 다크 하나뿐이라 OS가 라이트 모드여도 다크로 보여요.

### 사람이 검토하는 곳

Starforge는 사람이 들여다볼 자리를 꽤 분명하게 정해 뒀어요. 변환 전에는 이런 곳을 봐요.

- `output/rekt/missing-copybooks.txt`와 Missing Copybooks 탭. 빠진 copybook을 `source/`에 넣고 `rekt-full`을 다시 돌리라고 해요.
- AST Explorer의 파스 빈틈과 Convert Programs의 parse fidelity(`Full`, `Partial`, `Deps only`). `Deps only`는 옮길 재료가 훨씬 적다는 뜻이에요.
- 링 색과 차단 이유. `GET /api/runs/readiness`가 읽기 전용으로 같은 판정을 돌려줘요.
- 클러스터 카드의 공유 데이터와 서비스 경계. 도메인 맵과 서비스 사이 계약은 사람이 프롬프트에 써요.
- 역공학 리포트. 규칙마다 `파일:줄` 근거가 붙어요. 마음에 안 드는 결과는 포털의 🔬 RE Results에서 지울 수 있고요.
- 변환 시작 전 프롬프트 확인 창과 `--dry-run`.

변환이 끝나면 AI Loop의 게이트 카드와 `compile-status.json`, `conversion-parity.json`의 빈칸 목록, 마이그레이션 리포트를 봐요. Java 쪽은 CICS·SQL 구현 요구를 `runtime-implementation-requirements.json`에 `behaviorVerified: false`로 남겨 두는데, 빌드가 성공해도 이 값은 그대로예요.

parity 점수는 따로 볼 만해요. 코드는 `Agents/ConversionParityValidator.cs`, 설명은 `docs/conversion-parity-validation.md`에 있어요. COBOL이 선언한 이름이 생성 코드에 남았는지를 네 축으로 재는데, 문단·섹션·PERFORM 대상(`procedures`, 0.40), 데이터 필드(`dataFields`, 0.25), 호출 대상(`callTargets`, 0.20), SQL 테이블(`sqlTables`, 0.15)이에요. `SEARCH-CUSTOMER` 같은 이름은 토큰으로 쪼개 `searchCustomer`와 맞춰 봐요. 주석이나 문자열에만 남은 이름은 반점(`PossiblyRenamedOrMerged`)만 받고요. 한 축이 통째로 사라지면 점수와 상관없이 실패로 쳐요. 모든 CALL을 잃어도 가중 점수가 0.80이라 기준 0.75를 넘어 버리거든요. 기준값은 `MIN_PROGRAM_SCORE`(0.75)이고 점수가 낮을 때 동작은 `ON_LOW_SCORE`로 정해요. `warn`이나 `stop` 중에 고르는데, `stop`이면 종료 코드 4로 끝나요. 컴파일 게이트 실패는 종료 코드 5라 CI에 붙이기 좋아요. 문서에는 손으로 직접 옮긴 코드로 보정한 표도 있어요. 충실한 변환이 1.00과 0.95를 받은 데 비해 문단 하나와 필드 다섯, 하나뿐인 CALL을 뺀 변환은 0.27이었대요. 그러면서도 "parity 1.00이어도 틀린 변환일 수 있다"며 PIC 정밀도, 88레벨 값, 호출 파라미터, 제어 흐름 순서처럼 재지 않는 것을 표로 적어 둬요.

`docs/using-generated-output.md`는 흔히 한데 섞이는 질문 네 개를 따로 떼어 놓아요.

| 질문 | 지금 어떻게 답하나 |
| --- | --- |
| 1. 변환 도구가 동작하나? | 도구와 포털의 `dotnet test` |
| 2. 생성 코드가 컴파일되나? | 컴파일 게이트(`dotnet build`, Maven) |
| 3. 생성 애플리케이션이 실행되나? | 재지 않음 |
| 4. COBOL과 동작이 같나? | **검증 안 됨.** 돌릴 수 있는 원본이나 기록된 입력·출력이 레포에 없음 |

*[그림] 검증을 통과한 프로그램이 Java 서비스가 되기까지의 단계와 COBOL → Java 대응표예요. FE와 가장 가까운 부분은 BMS map fields가 "웹 UI용 화면 계약"이 된다는 줄이에요. 빨간 상자에는 "깨끗한 컴파일은 같은 동작의 증명이 아니고, CICS 런타임은 에뮬레이트하지 않는다"고 적혀 있어요. 그림 속 3270 화면과 현대 UI 데모 앱은 레포에 없어서 GIF로만 볼 수 있어요. 출처: Legacy-Modernization-Agents GitHub (docs/end-2-end-02-v2.png)*

Bank-of-Z 변환 결과는 COBOL 프로그램 하나가 Java 클래스 하나가 되도록 문단 단위로 1:1 대응시켜 놓았어요. 포털 문서는 이것이 "AI가 COBOL을 이해했음을 보여 주려는 것이지 권장하는 목표 설계가 아니다"라고 밝혀요. 실제로 현대화한다면 더 다듬어야 한다는 얘기죠.

### 테스트는 누가 만드나

테스트 생성 기능은 없어요. 흔적은 남아 있어요. `Agents/Interfaces/IUnitTestAgent.cs`에 `GenerateUnitTestsAsync` 인터페이스가 있고 설정에는 `UnitTestModelId`가, 마이그레이션 리포트 끝에는 "Run unit tests (if UnitTestAgent is configured)"라는 문장이 있어요. 그런데 이 인터페이스를 구현한 클래스는 클론에서 찾지 못했어요. AI Loop 원형 그림의 Test 단계도 이름에 `test`가 들어간 단계를 묶어 주는 라벨일 뿐이고요. 레포에 있는 테스트는 xUnit 파일 138개와 포털 JS용 `node --test`인데, 모두 도구 자체를 위한 거예요. JCL에서 만드는 조건 검사 클래스는 이름이 `JclCondTest`에서 `JclCondCheck`로 바뀌었어요. CHANGELOG에 따르면 단위 테스트로 오해받지 않게 하려고 바꾼 거래요.

그 대신 문서는 입장을 분명히 밝혀요. "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며, 검증으로 내세우면 안 된다." 동등성을 확인하려면 돌릴 수 있는 원본이나 믿을 수 있는 입력·출력·초기 상태 기록이 있어야 한다고 해요. FE 팀이 AI로 테스트를 만들 때도 새겨 둘 만한 문장이죠.

## 읽어 보니

### 좋았던 점

- 모델이 들어가는 곳과 아닌 곳이 표로 나뉘어 있어요. 명령표의 "Calls a model?" 열이나 "Seven agents call the model; everything between them is deterministic code" 같은 문장 덕에 비용과 불확실성이 어디서 생기는지 한눈에 들어와요.
- 근거를 남기는 단위가 분명해요. 간선에는 `file:line`, 입력에는 원래 경로와 SHA-256, 규칙에는 `파일:줄` 범위가 붙어요. 덕분에 그래프를 믿을지 말지 사람이 줄 단위로 확인할 수 있죠.
- "모름"을 0이나 통과로 바꾸지 않아요. 문서도 화면도 `NotEvaluated`, "Not recorded", "unknown"을 따로 표시해요. 측정값과 추정값은 모양을 달리해 그리고요.
- 수리 루프에는 상한이 있고 결과가 나빠지면 되돌려요. parity 수리는 다시 쟀을 때 다른 축을 잃지 않으면서 나아진 경우만 받아들여요.
- parity 문서는 자기 한계를 감추지 않아요. 이름 보존 검사일 뿐이라는 점부터 보정 표, 재지 않는 것 목록까지 다 적혀 있어요.

### 아쉬웠던 점

- 무거워요. .NET 10 SDK와 Docker, GitHub 클론과 Maven을 거치는 파서 이미지 빌드, 모델 키가 다 있어야 해요. `source/`도 비어 있어서 Bank-of-Z나 CardDemo 같은 예제를 직접 받아 넣어야 하고요.
- 문서끼리 어긋나는 곳이 있어요. `docs/architecture.md`는 "Java output has no compile gate yet"라고 하는데, `CompileGate` 설정 설명과 `Helpers/JavaCompileGate.cs`, CHANGELOG, `docs/using-generated-output.md`는 Maven 게이트가 있다고 해요. Agent Framework 패키지는 코드에 없어요. 프롬프트 맞춤 문서의 표도 파일을 7개만 적었는데 폴더에는 12개가 있고요.
- 문서가 길고 방어적이에요. AI Loop 절처럼 "이것은 증명이 아니다" 같은 단서가 문단마다 되풀이돼서, 처음 읽는 사람은 핵심을 찾기 어려워요.
- 테스트 생성도, 화면 쪽 산출물도 없어요. BMS 화면은 DTO와 화면 계약까지만 옮겨지고 3270·현대 UI 데모 앱은 GIF로만 볼 수 있어요.
- 포털에 다크 테마밖에 없어요.

> **주의: 포털은 코드상 모든 인터페이스에 인증 없이 열리는 것으로 보여요**
>
> `McpChatWeb/Program.cs`는 Kestrel을 `ListenAnyIP(portalPort)`로 설정해요. `doctor.sh`가 `ASPNETCORE_URLS=http://localhost:5028`을 넘기긴 하지만 Kestrel은 코드에서 정한 주소를 먼저 따르니, 같은 네트워크의 다른 기기도 5028에 닿을 것으로 보여요. 실행해서 확인하지는 않았어요. 인증 미들웨어는 찾지 못했는데 쓰기 엔드포인트는 여럿 있어요. 내 자격 증명으로 모델을 돌리는 `/api/runs/start`, 설정 파일을 쓰는 `/api/models/save-config`, 그리고 `/api/prompts/update`, `/api/source/upload` 같은 것들이고 `DisableAntiforgery()`도 보여요. 사내망에서 띄운다면 방화벽으로 막거나 바인딩을 localhost로 바꾸세요. 이 밖에도 `./doctor.sh setup`은 Copilot CLI가 0.0.394보다 낮으면 묻지 않고 `npm install -g @github/copilot@latest`를 실행해요. `./doctor.sh portal`은 5028 포트를 쓰는 프로세스를 먼저 종료하고요. 문서는 채팅 내보내기와 `Logs/`에 프롬프트·소스·응답이 남으니 진단 자료로 공유하지 말라고 경고해요.

## FE 팀이 빌려 올 만한 것

먼저 분명히 해 둘 게 있어요. Starforge는 COBOL 백엔드용이에요. JSP나 jQuery를 읽는 파서는 없고 화면 쪽은 BMS 맵 필드를 DTO로 옮기는 데서 멈춰요. 그러니 아래는 구조만 빌려 온 아이디어예요. 하나도 해 보지 않았어요. 위키의 레거시 현대화 정리와 이어지는 지점도 함께 적어 뒀어요.

*[그림] 직접 그린 그림이에요. 위 줄은 레포 문서와 코드에서 확인한 Starforge의 단계예요. 아래 줄은 같은 자리에 FE 화면 이관을 넣어 본 Fieldbook의 아이디어로, 실제로 해 보지는 않았어요.*

### 화면 의존성 그래프를 파서로 만들기 (아이디어)

Starforge의 estate 스캐너처럼 JSP·JS에서도 관계를 결정적으로 뽑아요. `<%@ include %>`와 `<jsp:include>`, `<script src>`, `$.ajax`·`fetch`의 URL, form `action`, `location.href`, `Util.formatAmount` 같은 공통 함수 호출을 간선으로 두고 간선마다 `file:line`을 남기는 식이에요. 결합도 가중치도 빌려 올 수 있어요. 같은 저장 API를 부르는 화면끼리는 `call`이나 `sharedTableWrite`처럼 강하게 묶고 같은 공통 JS만 쓰는 화면끼리는 `sharedCopybook` 0.25처럼 약하게 묶어요. `util.js`·`common.jsp` 같은 허브는 0번 웨이브로 먼저 옮기고요. 위키의 understand-anything 실험에서도 `util.js`의 fan-in이 가장 높았는데, 그 간선은 LLM이 판단한 것이었고 `legacy-scan`은 JSP를 읽지 않았어요. Starforge처럼 그래프는 스캐너가 만들고 모델은 해설만 맡게 나누면 사람이 검토할 양이 줄어요.

### 단계별 에이전트와 레포 안 프롬프트 파일 (아이디어)

단계는 넷으로 나눠요. 화면 분석에서 필드·버튼·입력 검증·호출 API를 살피고 규칙 추출에서는 규칙마다 `userList.jsp:120-134` 같은 근거를 달아요. 변환은 React 컴포넌트로 하고, 수리 단계에서는 tsc·eslint 오류를 파일별로 최대 3회까지 고치되 오류가 늘면 되돌려요. 역할마다 프롬프트는 `prompts/*.md`로 레포에 둬요. 여기에 `{{CodebaseProfile}}`처럼 자동으로 채우는 자리를 두면 사람이 쓴 부분과 생성된 부분이 섞이지 않아요. 사내 컴포넌트 목록이나 날짜 형식 같은 이관 규칙이 그 자리에 들어가겠죠. Bank-of-Z 교훈대로 변환 에이전트에게는 규칙 요약만 주지 말고 JSP·JS 원문도 같이 줘서, 둘이 다르면 원문을 따르게 해요. agency-agents 글에서 두 세션이 등급 순서(`GRADE_RANK`)를 짐작했던 것을 생각하면, 모델이 모르는 사내 사실은 프롬프트 파일에 적어 두는 게 낫다는 점과도 맞아요.

### 리뷰 게이트와 화면 parity 점수 (아이디어)

모델을 부르기 전에 게이트부터 둬요. as-is 화면이 쓰는 공통 JS와 API 계약, 권한 체크가 확인되지 않은 화면은 이유를 남기고 보류해요. plannotator 실험에서 계획에 심어 둔 "권한 체크 제거"가 딱 이런 게이트가 잡아야 할 종류예요. 변환 뒤에는 출력 가드가 빈 컴포넌트와 `TODO`만 있는 파일, 자리표시자를 걸러 내요. 그다음 빌드 게이트와 화면 parity를 돌리는데, 축은 input `name`, 버튼·액션, 호출 API 경로, 검증 메시지 정도가 될 것 같아요. 주석에만 남은 이름은 반점으로 치고 API 축이 통째로 사라지면 점수와 상관없이 실패로 봐요. 종료 코드도 따로 줘서 CI에서 막고요. hallmark의 `sloplint --before`/`--kept`가 옮기다 잃은 링크·입력칸을 검사하는 것과 같은 생각이에요. 일부 화면만 옮길 때는 draft처럼 "검증 안 됨" 표시를 결과 폴더에 먼저 남겨요. AI Loop처럼 화면별 모델 호출·재시도·게이트 결과를 JSONL로 남기면 어느 화면이 몇 번 수리됐는지도 거슬러 볼 수 있어요.

### 테스트 기대값은 as-is 기록에서 가져오기 (아이디어)

Starforge에는 테스트 생성기가 없을뿐더러, 같은 소스에서 모델이 추론한 기대값은 증거가 아니라고 해요. 이걸 FE에 옮기면 이렇게 돼요. 에이전트가 JSP를 읽고 React 코드와 테스트를 함께 쓰면 둘이 같은 오해를 공유할 수 있어요. 그래서 기대값은 as-is 화면에서 가져와요. Playwright로 as-is 시나리오를 돌려 화면 상태와 요청·응답을 기록한 다음, 같은 시나리오를 to-be에 재생해 비교하는 거예요. 위키에는 이미 조각이 모여 있어요. craft-anything `web_site_capture`로 as-is를 기록했고 chrome-devtools-mcp로는 빠진 버튼·컬럼을 뽑았어요. a2ui의 e2e도 같은 YAML 시나리오를 두 구현에 재생해 비교하는 구조였고요. AI가 짠 단위 테스트는 to-be의 회귀 방지용으로 두고 동등성 판정에는 쓰지 않아요.

## 마치며

Starforge는 메인프레임 팀을 위한 도구라 FE 팀이 그대로 쓸 일은 없어요. 그래도 구조는 읽어 볼 가치가 있었어요. 모델을 부르는 자리는 일곱 곳뿐이에요. 그 앞에는 해시로 묶인 증거와 엄격한 게이트가, 뒤에는 빌드와 parity 점수와 "검증 안 됨" 표시가 있어요. 화면 수백 개를 에이전트로 옮기려는 팀이라면 `docs/architecture.md`, `docs/conversion-parity-validation.md`, `docs/estate-mission-control.md`, `docs/dependency-health-and-flow-explorer.md` 네 문서부터 읽어 보세요. 직접 돌려 보고 싶다면 문서 기준으로는 이런 순서예요. 이번에는 실행하지 않았어요.

```
git clone https://github.com/Azure-Samples/Legacy-Modernization-Agents.git
cd Legacy-Modernization-Agents
./doctor.sh setup                       # 제공자·자격 증명·모델·Neo4j 비밀번호 (Copilot이면 CLI 설치·로그인)
cp -r /path/to/your/cobol/* source/     # source/는 비어 있어요
./doctor.sh rekt-full                   # 모델 없이 파싱과 그래프 적재 (Docker 필요)
./doctor.sh estate                      # 웨이브·클러스터 계획 (모델·Docker 없이)
./doctor.sh convert-only --language Java --program ORDMAIN.cbl --dry-run   # 모델 호출 없이 선택 확인
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | 실행하지 않음. macOS 26.6.2(Darwin 25.6)에서 클론, 문서·코드 읽기, 이미지 처리만 했어요. GIF 프레임 추출은 `uv run --with pillow`, 직접 그린 그림 렌더링은 Playwright 1.63.0(`tools/capture.py html`) |
| 실행하지 않은 이유 | .NET 10 SDK, Docker(Neo4j 5.15.0, 빌드 때 GitHub에서 cobol-rekt v0.1.0-RC6을 받는 파서 이미지), Azure OpenAI 키나 `az login` 또는 GitHub Copilot 로그인 필요. 역공학·변환은 모델 토큰을 씀. `source/`가 비어 있어 예제 estate를 따로 받아야 함 |
| 라이선스 · 스타 | MIT · ★ 237, 포크 104 (2026-12-01). GitHub 릴리스 없음, 태그는 `pre-dotnet-tooling` 하나. CHANGELOG 최신 번호 3.0.0 (2026-03-17) + Unreleased |
| 분석한 커밋 | `8a876dd` (2026-11-19, "Ship source/ empty with its own .gitignore (#233)") |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/legacy-modernization-agents` (70MB, depth 1, 3.2초) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/legacy-modernization-agents` (2.9MB: `shots/` 이미지 8개, `logs/` 메타데이터·코드 집계 2개, `diagram/fe-mapping.html`, `scripts/gif_frames.py`, `image-sources.txt`, 글 초안) |
| 폴더 밖에 남은 것 | uv 캐시(Pillow, Playwright 1.63.0, `~/.cache/uv`)와 세션 임시 폴더의 GIF 프레임 12장. 설치·서버·컨테이너는 없고 떠 있는 프로세스도 없어요 |
| 이미지 출처 | 모두 레포 커밋 8a876dd의 공식 자료(MIT)예요. `official-big-picture.png` ← [docs/framework-end-to-end-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/framework-end-to-end-v2.png), `official-ai-loop.png` ← [docs/ai-loop-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/ai-loop-v2.png), `official-parse-gate.png` ← [docs/end-2-end-01-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/end-2-end-01-v2.png), `official-proven-to-java.png` ← [docs/end-2-end-02-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/end-2-end-02-v2.png) (라이트 인포그래픽 넷), `official-emc-overview.png` ← [docs/images/estate-mission-control-overview.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/estate-mission-control-overview.png), `official-emc-slice.png` ← [docs/images/estate-mission-control-slice.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/estate-mission-control-slice.png), `official-ast-explorer-frame.png` ← [docs/images/ast-explorer-raw-ast.gif](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/ast-explorer-raw-ast.gif)의 162번째 프레임 (포털 화면 셋은 다크 테마뿐이라 원본 그대로). `own-fe-mapping.png`는 직접 그림. 목록은 `work/legacy-modernization-agents/image-sources.txt`에도 있어요 |
| 확인하지 못한 것 | 실제 파싱·변환 결과와 시간, 포털 화면 동작, 포털의 실제 바인딩 주소(코드로만 봄), Bank-of-Z 32/32·CardDemo 41/44 수치, 3270 데모 앱(레포에 없음), `Microsoft.Agents.AI`를 쓴다는 문서 설명과 csproj의 차이, parity 문서의 "Not ported" 절과 현재 `ParityRepairAgent`의 관계 |

```
R=~/Desktop/Dev/OSS/repos/legacy-modernization-agents; W=~/Desktop/Dev/OSS/work/legacy-modernization-agents
gh api repos/Azure-Samples/Legacy-Modernization-Agents            # 별·포크·라이선스 (logs/01-repo-meta.txt)
gh api repos/Azure-Samples/Legacy-Modernization-Agents/releases/latest   # 404, 릴리스 없음
git clone --depth 1 https://github.com/Azure-Samples/Legacy-Modernization-Agents $R
# README, docs/*.md, Config/appsettings.json, Agents/, Processes/, Estate/, Persistence/GraphIngest/,
# McpChatWeb/Program.cs, McpChatWeb/wwwroot/, tools/cobol-rekt/Dockerfile, doctor.sh 읽기
find/grep/wc 로 줄 수·패치 수·UnitTest 참조·ListenAnyIP 확인              # logs/02-code-counts.txt
cp $R/docs/*-v2.png, $R/docs/images/estate-mission-control-{overview,slice}.png → $W/shots/
uv run --quiet --with pillow python -I $W/scripts/gif_frames.py $R/docs/images/ast-explorer-raw-ast.gif <임시 폴더>
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/diagram/fe-mapping.html $W/shots/own-fe-mapping.png --width 1300 --height 700 --selector '#fig'
```
