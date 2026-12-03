---
name: 2026-12-01-legacy-modernization-agents
description: "원문 글: COBOL 이관 에이전트 Project Starforge를 코드로 읽어 보니, 모델보다 게이트가 많았어요. Project Starforge(레포 이름 Legacy-Modernization-Agents)는 Microsoft Azure-Samples의 COBOL → Java(Quarkus·Spring)·C# 이관 프레임워크예요. 파서로 만든 의존성 그래프 위에서 역할별 에이전트가 코드를 옮기고, 빌드와 이름 보존 점수로 결과를 걸러요."
metadata:
  type: "article"
  title: "COBOL 이관 에이전트 Project Starforge를 코드로 읽어 보니, 모델보다 게이트가 많았어요"
  date: "2026-12-01"
  repo: "Azure-Samples/Legacy-Modernization-Agents"
  tags: ["AI", "레거시 현대화", "오케스트레이션", "코드 이해", "문서 정리"]
  reading_minutes: 34
  byline: "2026년 12월 1일 읽는 데 34분 github.com/Azure-Samples/Legacy-Modernization-Agents 커밋 8a876dd (2026-11-19) · CHANGELOG 3.0.0 이후 Unreleased"
  human_page: "../../site/2026-12-01-legacy-modernization-agents.html"
---

# COBOL 이관 에이전트 Project Starforge를 코드로 읽어 보니, 모델보다 게이트가 많았어요

Project Starforge(레포 이름 Legacy-Modernization-Agents)는 Microsoft Azure-Samples의 COBOL → Java(Quarkus·Spring)·C# 이관 프레임워크예요. 파서로 만든 의존성 그래프 위에서 역할별 에이전트가 코드를 옮기고, 빌드와 이름 보존 점수로 결과를 걸러요.

## 세 줄 요약

- Starforge는 .NET 10 CLI(`doctor.sh`), 웹 포털(`localhost:5028`), Docker 컨테이너 두 개(COBOL 파서 `cobol-rekt`, Neo4j 5.15.0)로 돌아가요. COBOL·copybook·BMS·JCL을 `source/`에 넣으면 모델 없이 파싱하고 그래프를 만든 뒤(`rekt-full`), 고른 프로그램만 에이전트가 Java나 C#으로 옮겨요. MIT, 별 237개예요.
- README 기준 모델을 부르는 에이전트는 일곱인데, 그 사이의 의존성 그래프, 준비 판정, 출력 검사, 빌드, parity 점수는 모두 결정적 코드예요. 의존성 간선은 파서가 만들고, 이름이 DependencyMapperAgent인 에이전트도 모델에게는 해설만 받아요. 반면 테스트를 만드는 에이전트는 없고(인터페이스만 있어요), 문서 스스로 "컴파일된다고 동작이 같은 건 아니다"라고 적어 둬요.
- 대상은 메인프레임 COBOL 백엔드라 FE 화면을 옮겨 주지는 않아요. JSP·jQuery 화면을 옮기는 FE 팀이라면 그래프를 파서로 만들고 모델 호출을 게이트 사이에 두는 구조, `file:line`과 해시로 근거를 남기는 방식, parity 점수 설계를 빌려 올 만해요. 포털은 코드상 인증 없이 모든 네트워크 인터페이스에 열리는 것으로 보여 주의가 필요해요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> Starforge를 돌리려면 .NET 10 SDK, Docker(Neo4j와 파서 이미지. 파서 이미지는 빌드할 때 GitHub에서 cobol-rekt를 받아 Maven으로 빌드해요), 그리고 Azure OpenAI 키나 `az login`, 또는 GitHub Copilot 로그인이 필요해요. 역공학과 변환은 첫 단계부터 모델을 불러 토큰을 쓰고, 레포의 `source/`는 비어 있어 예제 COBOL도 따로 받아야 해요. 무겁고 키가 필요한 레포는 문서로 정리한다는 이 노트의 방침에 따라, 모델이 필요 없는 `rekt-full`·`estate`도 돌리지 않았어요. 레포를 얕게 클론해 README, `docs/` 29개 문서, 설정과 코드를 읽었어요. 숫자는 클론에서 직접 센 것과 문서에 적힌 것을 나눠 적었어요. 화면 이미지는 레포의 공식 그림과 데모 GIF의 한 프레임이고, FE 대응 그림 하나는 직접 그렸어요.

Fieldbook에서는 레거시 화면 현대화에 여러 도구를 붙여 봤어요. understand-anything으로 JSP가 섞인 화면을 그래프로 만들어 보고, modern-web-guidance의 `legacy-scan`으로 바꿀 자리를 뽑고, as-is와 to-be를 Playwright와 chrome-devtools-mcp로 비교했어요. 그런데 대부분 화면 하나나 파일 몇 개 단위였어요. 화면 수백 개를 어떤 순서로, 무엇을 근거로 옮길지는 여전히 사람이 정했어요.

Project Starforge는 Microsoft의 Global Black Belt 팀과 Bankdata가 함께 만든 COBOL 이관 프레임워크예요(README의 Acknowledgements). 대상은 메인프레임 COBOL이라 FE와 직접 닿지는 않아요. 그래도 "estate(옮길 코드 전체)를 그래프로 그리고, 함께 옮길 묶음과 순서를 정하고, 에이전트에게 맡긴 뒤 결과를 기계로 거른다"는 구조는 JSP·jQuery 화면을 무더기로 옮기는 일과 모양이 같아요. 그래서 실행 대신 코드와 문서를 읽고, FE 팀이 빌려 올 부분을 골라 봤어요.

understand-anything 글에서는 관계 엣지가 모두 LLM 판단이라 사람이 하나씩 검토해야 했어요. Starforge는 반대로 그래프를 만드는 자리에 모델을 넣지 않아요. 이 글은 그 차이를 중심으로 읽었어요.

## Starforge는 무엇을 하나

레포 이름은 Legacy-Modernization-Agents이고, 최근 Project Starforge로 이름을 바꿨어요(레포 이름과 URL은 그대로예요). README는 "COBOL 같은 레거시 코드를 Java나 C# .NET으로 옮기는 AI 에이전트의 능력을 보여 주려고 만든" 프레임워크라고 소개해요. Java는 Quarkus(기본값)나 Spring Boot를 고를 수 있어요. 모델은 Azure OpenAI(Responses API와 Chat Completions), GitHub Copilot SDK, OpenAI를 써요.

구성은 호스트에서 도는 .NET CLI와 포털, Docker의 컨테이너 둘이에요. `doctor.sh`가 모든 명령의 입구이고, 필요한 컨테이너를 알아서 띄워요. `cobol-rekt` 컨테이너는 COBOL 파서이고 네트워크 포트가 없어요. `cobol-migration-neo4j`는 `127.0.0.1:7474`(브라우저)와 `127.0.0.1:7687`(Bolt)에만 열려요. 모델은 어떤 컨테이너에도 없고, README는 "소스 코드는 설정한 제공자로 가는 프롬프트 안에서만 기계를 떠난다"고 적어요. 저장소는 두 개예요. SQLite `Data/migration.db`는 실행 기록, 분석 결과, 생성 코드를 담고, Neo4j는 파스 트리와 제어 흐름, 의존성을 담아요.

*[그림] 공식 문서의 전체 그림이에요. 6단계 사이에 "증거가 없으면 AI 변환도 없다"는 strict gate(4→5)와 컴파일·parity 오류를 되돌려 보내는 제한된 수리 루프(6→5)가 있어요. 그림 속 Bank-of-Z 32/32, CardDemo 41/44는 직접 확인하지 않은 숫자예요. 출처: Legacy-Modernization-Agents GitHub (docs/framework-end-to-end-v2.png)*

클론(depth 1, 70MB)에서 세어 보니 테스트를 뺀 C#이 73,302줄, 테스트 C#이 30,077줄(파일 138개), 포털 프런트엔드의 JS·CSS·HTML이 22,705줄, 에이전트 프롬프트가 12개 파일(67,355바이트)이었어요. 레포는 2025년 6월에 만들어졌고 GitHub 릴리스는 없어요. CHANGELOG의 마지막 번호는 3.0.0(2026-03-17)이고 그 뒤 변경은 Unreleased에 쌓여 있어요.

## 문서와 코드로 살펴봤어요

문서의 사용 흐름, 에이전트 역할, 파싱과 그래프, 포털, 사람이 검토하는 곳, 테스트 순서로 읽었어요. 아래 명령은 모두 문서에 적힌 것이고 돌려 보지 않았어요.

### 사용 흐름: 파싱은 모델 없이, 변환은 고른 것만

README의 빠른 시작은 `setup` → `source/`에 복사 → `rekt-full` → `portal` → 옮길 프로그램 고르기 → `reverse-eng` → (프롬프트 수정) → `convert-only` 또는 `run` 순서예요. "`dotnet run` 말고 항상 `./doctor.sh`를 쓰라"고 강조해요. 사전 점검과 컨테이너 기동, 동시 실행 방지가 거기에 있어서예요. README 명령표에는 "모델을 부르나?" 열이 따로 있어요.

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

결과는 날짜가 붙은 실행 폴더 `output/<language>/<run>/`에 쌓이고 덮어쓰지 않아요. 그 안에 `compile-status.json`(Java는 `java-compile-status.json`), `conversion-parity.json`, 마이그레이션 리포트가 같이 생겨요. copybook은 따로 고르지 않고, 그것을 `COPY`하는 프로그램이 데리고 들어와요.

### 에이전트 역할과 파이프라인

README는 "모델을 부르는 에이전트는 일곱이고, 그 사이는 모두 결정적 코드"라고 해요. 코드에서 모델을 부르는 클래스는 `Agents/` 아래 `*Agent.cs`와 큰 파일용 chunk-aware 변환기예요. 모두 `Agents/Infrastructure/AgentBase.cs`를 상속하고 `Microsoft.Extensions.AI`의 `IChatClient`로 모델을 불러요. 도구를 스스로 골라 쓰는 자율 에이전트보다는, 역할별 프롬프트 파일을 가진 모델 호출을 결정적 코드가 순서대로 부르는 구조에 가까워요. README와 `docs/getting-started.md`는 Microsoft Agent Framework(`Microsoft.Agents.AI.*`)를 쓴다고 하지만, 클론의 csproj와 코드에서는 그 패키지 참조를 찾지 못했어요.

| 역할 | 클래스 · 프롬프트 | 받는 것 → 내는 것 |
| --- | --- | --- |
| COBOL 분석 | `CobolAnalyzerAgent` · `CobolAnalyzer.md` | COBOL 원문 → 구조·변수·문단·SQL 분석(`CobolAnalysis`), SQLite에 저장 |
| 업무 규칙 추출 | `BusinessLogicExtractorAgent` · `BusinessLogicExtractor.md` | 분석 결과와 용어집 → 업무 목적, 유스케이스, 규칙. 규칙마다 `Source: 파일:시작-끝` 근거를 요구해요 |
| 의존성 | `DependencyMapperAgent` · `DependencyMapper.md` | 검증된 파서 내보내기 → 의존성 맵. 모델은 "advisory commentary"만 써요(아래에서 다시 봐요) |
| 변환 | `JavaConverterAgent`, `CSharpConverterAgent`, `ChunkAware*Converter` · `JavaConverter.md`, `JavaSpringConverter.md`, `CSharpConverter.md` 등 | 원문, 분석, 파서 사실, (선택) 업무 규칙 → Java/C# 파일 |
| 컴파일 수리 | `CompileRepairAgent` · `CompileRepair.md` | C# `dotnet build` 오류와 해당 파일 → 파일별 수정. 오류가 늘면 그 회차를 되돌려요 |
| parity 수리 | `ParityRepairAgent` · `ParityRepair.md` | 원문, 생성 파일, 측정한 빈칸 → 다시 쟀을 때 나아진 경우만 채택. Java 컴파일 수리도 이 에이전트가 맡아요 |

순서는 README의 에이전트 흐름도와 `Processes/MigrationProcess.cs`의 Step 1~6 주석이 같아요. 먼저 고른 프로그램의 파서 결과, copybook, 호출 시그니처를 모델 없이 모아요. 문서는 이것을 "모든 에이전트가 받는 기준 사실"이라고 불러요. 다음이 (선택) 역공학, 의존성, 변환이고, 변환 뒤에는 출력 가드(`Agents/ConversionOutputGuard.cs`)가 비었거나 잘렸거나 자리표시자뿐인 답을 파일로 쓰기 전에 걸러요. 그다음 컴파일 게이트(`Helpers/CSharpCompileGate.cs`, `Helpers/JavaCompileGate.cs`)가 `dotnet build`나 `mvn -B -q -DskipTests compile`을 돌리고, 오류는 `CompileGate.MaxRepairRounds`(기본 3)회까지 수리해요. 마지막으로 parity 점수가 빈칸을 재고 `PARITY_REPAIR_MAX_ROUNDS`(기본 2)회까지 수리한 뒤 리포트를 써요.

*[그림] 공식 그림 "The AI loop"예요. 왼쪽은 모델 없이 사실을 모으고 strict gate로 거르는 단계, 가운데는 일 하나씩 맡은 에이전트, 오른쪽은 컴파일(최대 3회)·parity(최대 2회) 검증과 수리예요. 출처: Legacy-Modernization-Agents GitHub (docs/ai-loop-v2.png)*

큰 프로그램은 3,000줄이나 150K자를 넘으면 DIVISION → SECTION → 문단 경계에서 잘라요. 설정은 `Config/appsettings.json`의 `ChunkingSettings`에 있어요(`MaxLinesPerChunk` 1500, `OverlapLines` 300, 최근 3개 청크는 그대로 두는 `FullDetailChunkWindow` 3, 오래된 청크를 줄이는 `CompressionRatio` 0.3). 문서에 따르면 앞 청크에서 정한 메서드 시그니처와 타입 매핑을 이름 레지스트리로 넘겨서 청크끼리 이름이 어긋나지 않게 해요.

역공학 결과를 변환에 넣는 옵션(`convert-only`에서 Y, `--reuse-re`)은 기본으로 꺼져 있어요. 이유가 문서에 적혀 있어요. IBM Bank-of-Z 예제에서 업무 규칙 요약을 받은 변환기가 문단을 다 옮기지 않고 요약을 따라가다 오류와 abend 처리를 빠뜨렸대요. 그래서 요약은 참고로만 쓰고, 요약이 원문과 다르면 COBOL 원문이 먼저, 파서 사실이 그다음이에요. 화면 변환에서도 그대로 통할 교훈이에요.

프롬프트는 `Agents/Prompts/*.md`에 역할마다 하나씩 있어요. `## SECTION: System`/`User`로 메시지를 나누고, `{{CodebaseProfile}}` 자리에 실행 때 estate 요약이 들어가요. 포털의 Prompt Studio는 파일 끝의 `<!-- prompt-studio:begin -->` 블록만 바꾸고 사람이 쓴 부분은 건드리지 않아요. 마이크로서비스 모드는 따로 없어요. 어느 프로그램이 어느 서비스에 속하는지, 서비스 사이 계약과 트랜잭션 규칙은 사람이 프롬프트에 써 넣어야 해요(`docs/customizing-agent-prompts.md`).

### 코드를 어떻게 파싱하고 그래프로 만드나

그래프는 두 겹이에요. 하나는 포털의 Estate Mission Control이 쓰는 estate 그래프이고, 다른 하나는 파서가 만든 REKT 그래프예요.

**estate 그래프**는 `Estate/EstateSourceScanner.cs`의 정규식 스캐너가 만들어요. COBOL에서 `CALL`, `COPY`, `EXEC SQL` 테이블(읽기와 쓰기를 나눠요), `EXEC CICS LINK/XCTL`과 맵·트랜잭션, `SELECT … ASSIGN`을 읽고, JCL의 `EXEC PGM=`, BMS 맵, CSD, CICS YAML, DDL의 `CREATE TABLE`, z/OS Connect API 정의까지 노드로 만들어요. 모든 간선이 근거가 된 파일과 줄을 들고 있어요(간선당 최대 `MaxEvidencePerEdge` 20줄). 모델도 Docker도 필요 없고 결과는 `output/estate/estate-graph.json`이에요. 변수로 부르는 `CALL WS-PROGRAM-NAME`은 그 변수에 리터럴이 들어가는 줄이 없으면 간선으로 치지 않고 따로 모아요.

그 위에서 묶음을 나눠요(`Estate/EstateAnalysis.cs`, 설정은 `EstateGraph`).

- 허브: 연결이 `HubMinDegree`(4) 이상이고 상위 `HubPercentile`(0.9)에 드는 노드예요. 공통 copybook이나 유틸 프로그램이죠. 허브를 지나는 간선은 `HubEdgeFactor`(0.25)를 곱해 약하게 쳐요.
- 결합도: 두 프로그램 사이 간선을 종류별 가중치로 더해요. `call` 3, `sameJob` 2, `datasetFlow` 2, `sharedTableWrite` 2, `sharedTableRead` 0.5, `sharedCopybook` 0.25.
- 클러스터: Louvain 커뮤니티 탐지(`LouvainResolution` 1.0)인데, 방문 순서를 고정해 같은 소스면 늘 같은 클러스터가 나와요.
- carve score: cohesion 0.4, completeness 0.3, independence 0.2, size 0.1의 가중 평균이에요. 75 이상은 low-risk, 50 이상은 moderate, 그 아래는 core예요.
- 웨이브: 허브는 공유 서비스로 0번 웨이브에 가고, 클러스터는 자기가 호출하는 클러스터 다음 웨이브에 와요. 같은 웨이브 안에서는 carve score가 높은 쪽이 먼저예요.

**REKT 그래프**는 `cobol-rekt` 컨테이너가 만들어요. `tools/cobol-rekt/Dockerfile`을 보면 avishek-sen-gupta/cobol-rekt의 `v0.1.0-RC6` 태그를 빌드할 때 클론하고, 패치 41개(`tools/cobol-rekt/patches/`)를 얹어 Java 21로 빌드해요. 파서는 프로그램마다 JVM 하나로 돌면서 AST, 제어 흐름(CFG), 데이터 구조를 JSON으로 내보내요. 파싱 전에는 BMS 맵셋에서 symbolic map copybook(`<map>I`/`<map>O`)을 만들고(`REKT_NO_BMS_MAPS=true`로 끔), 이름이 같은데 내용이 다른 copybook이 있으면 멈춰요. 그다음 `graph-ingest`(`Cli/GraphIngestCommand.cs`, `Persistence/GraphIngest/`)가 Neo4j에 넣어요. 코드에서 본 관계는 `ASTNode`의 `CONTAINS`, CFG의 `FOLLOWED_BY`·`JUMPS_TO`, `DataStructure`의 `CONTAINS`·`FLOWS_INTO`·`REDEFINES`, JCL의 `RUNS`·`READS`·`CREATES`·`FEEDS` 같은 것들이에요. 모든 노드에 실행 ID가 붙어 스캔끼리 덮어쓰지 않고, `schema.cypher`에는 원문 검색용 전문 인덱스 `cobol_search`가 있어요.

변환 직전의 **strict gate**가 이 그래프의 쓰임새를 보여 줘요. 프로그램마다 `output/rekt/<relativePath>.report/dependency-evidence.json`이 있어야 하고, 원본 파일의 SHA-256, 파서 내보내기의 해시와 종료 코드, `COPY`·`CALL`·`EXEC_SQL`·`EXEC_CICS`·`FILE_IO` 다섯 종류 모두 `complete`인 커버리지, 정의 파일들의 해시, 해결 안 된 입력 없음, 자리표시자 오염 없음이 다 맞아야 해요. 하나라도 어긋나면 모델을 부르기 전에 실패하고 이유를 남겨요. 빠진 copybook을 컴파일되는 스텁으로 메우지 말라는 말이 문서 곳곳에 반복돼요. 일부만 옮기고 싶으면 `--dependency-mode draft`로 증거가 완전한 프로그램만 고를 수 있어요. 대신 모델 호출 전에 `draft-conversion-plan.json`과 `DRAFT-NOT-VERIFIED.txt`를 먼저 쓰고, 결과는 끝까지 Partial로 남아요.

*[그림] Bank-of-Z의 DELCUS가 변수로 EXEC CICS LINK하는 예예요. 파서가 값이 INQCUST로 고정됨을 확인하고, CSD에 정의가 있고 소스도 있음을 보고, 경로와 SHA-256을 기록한 뒤에야 eligible이 돼요. 값이 실행 중 바뀔 수 있으면 이유와 함께 막혀요. 출처: Legacy-Modernization-Agents GitHub (docs/end-2-end-01-v2.png)*

재미있는 건 DependencyMapperAgent예요. 이름은 에이전트지만 간선을 만들지 않아요. 클래스 주석이 "Maps verified REKT disk exports, with optional separate advisory AI commentary"이고, 프롬프트의 `AnalysisSystem` 절은 "Do not discover, add, remove or infer dependency edges"로 시작해요. Mermaid 의존성 그림도 모델 없이 코드로 그려요. README의 "DependencyMapperAgent가 CALL·COPY·파일·SQL 관계를 Neo4j에 기록한다"는 설명보다 코드가 더 보수적이에요. 모델이 그린 그래프를 사람이 검토해야 했던 understand-anything과 가장 크게 갈리는 지점이에요.

### 포털은 estate를 어떻게 보여 주나

포털(`McpChatWeb`)은 탭 아홉 개로 estate를 보여 줘요. 파서 결과를 읽는 탭은 `rekt-full`을 먼저 돌려야 채워져요.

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

중심은 Estate Mission Control이에요. 맨 위 KPI는 프로그램 수와 줄 수, 진입점(트랜잭션, API, 배치 잡), 데이터 저장소, 파싱 비율, 변환된 프로그램, 클러스터, 주의가 필요한 것을 보여 줘요. Explore 모드는 estate를 그래프 하나로 그리고 업무 기능, 클러스터, estate로 묶어요. 프로그램 둘레의 링 색은 의존성 증거 상태예요. 빨강은 증거 없음, 주황은 거절됨, 초록은 검사 통과, 회색은 모름이에요. 문서는 초록이 "변환됨"이나 "동작이 같음"을 뜻하지 않는다고 여러 번 적어요. 노드를 누르면 호출·읽기·쓰기가 `file:line` 근거와 함께 나와요.

*[그림] Estate Mission Control의 Explore 모드예요(문서에 따르면 IBM Bank-of-Z 예제). 프로그램 43개·31,262줄, 노드 74개·간선 124개를 업무 기능별 상자로 묶었어요. 오른쪽 패널은 "모든 노드와 간선이 결정적 빌더에서 file:line 근거와 함께 나왔다"고 밝혀요. 포털은 다크 테마뿐이라 원본 그대로 실었어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/estate-mission-control-overview.png)*

Carve-out plan 모드로 바꾸면 웨이브 계획이 나와요. 클러스터 카드는 이 묶음이 왜 만들어졌는지, 진입점, 함께 옮길 **소유 데이터**, 다른 클러스터와 같이 쓰는 **공유 데이터**(데이터 접근 API나 동기화가 필요해요), 서비스 API가 될 들어오는 호출, 소스에 없는 참조를 보여 줘요. Stage slice를 누르면 옮길 프로그램, 클러스터 밖에서 부르는 것, 빠진 것, 그리고 그대로 복사할 `convert-only` 명령이 나와요. 의존성 정책을 통과하지 못한 선택에는 명령을 아예 주지 않아요.

*[그림] 클러스터 하나의 Stage slice예요. 점수 내역(cohesion 35%, completeness 57%, independence 67%, size 100%), 변환할 14개 프로그램, 소스에 없는 7개(빨강), 복사할 명령이 한 화면에 있어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/estate-mission-control-slice.png)*

Send to AI loop로 포털에서 바로 변환을 시작할 수도 있는데, 그 전에 실제 프롬프트 템플릿을 보여 주는 확인 창이 떠요. 거기서 고르면 편집하고, 편집하면 시작이 취소돼요. 업무 기능 이름은 `EstateGraph.DomainRules`의 정규식(예: `"Error handling"` ← `ABND|ABEND|ERRH`)으로 붙이는데, 기본값은 일반적이라 estate마다 고치라고 해요.

AST Explorer는 파서가 본 것을 원문 옆에 보여 줘요. Structure 보기는 섹션과 문단, Raw AST 보기는 파서 노드 그대로예요. 문서는 이 탭을 "변환 전에 파스 빈틈을 확인하는 곳"이라고 불러요. AST에 없는 문장은 파싱되지 않은 것이라 호출 그래프나 준비 판정이 그 줄을 모르기 때문이에요. 프롬프트에는 원문이 같이 들어가니 "모델이 그 줄을 못 봤다"는 증거는 아니고 검증 위험이라고 선을 그어요. 깨끗하다는 라벨도 "진단이 기록되지 않음"이지 "의존성 준비 완료"가 아니에요.

*[그림] AST Explorer의 Raw AST 보기예요. 왼쪽은 파서 노드 그래프, 오른쪽 Inspector는 고른 문단의 문장 구성(MOVE, IF, PERFORM…)이에요. README 데모 GIF(279프레임)에서 162번째 프레임을 잘라 왔어요. 출처: Legacy-Modernization-Agents GitHub (docs/images/ast-explorer-raw-ast.gif)*

AI Loop는 실행마다 Discover, Analyze, Convert, Test, Compile, Parity, Report 단계를 원형으로 그리고, 모델 루프·컴파일·parity·JCL 잡 게이트를 카드로 보여 줘요. 데이터는 `output/.metrics/<runId>.jsonl`의 이벤트(`run_started`, `llm_request_started`, `llm_call`, `llm_retry`, `llm_fallback`, `validation_completed` 등)이고, 이벤트에는 소스·프롬프트·응답을 넣지 않는대요. 표시 규칙이 꼼꼼해요. "Ended"는 통과가 아니라 구간이 끝났다는 뜻이고, "Not recorded"는 건너뛴 게 아니라 기록이 없다는 뜻이며, 진행률은 퍼센트가 아니라 관찰한 단계 수예요. 모델 루프 게이트는 폴백이 `AiLoop.MaxFallbacks`(0)를 넘거나 실패 비율이 `MaxFailedCallRate`(0.1)를 넘으면 경고해요.

FE 개발자로서 포털 코드도 잠깐 봤어요. 프레임워크 없는 바닐라 JS 22개 파일이고(`McpChatWeb/wwwroot/`), Estate Mission Control은 레포에 들어 있는 Cytoscape와 fCoSE 레이아웃, Dependency Graph는 unpkg에서 받는 `vis-network@9.1.2`, 마크다운은 jsDelivr의 `marked`를 써요. `marked`는 `@11.1.0`으로 고정한 줄과 버전 없는 줄이 둘 다 있어요. 문서에 따르면 다크 테마만 있고, OS가 라이트 모드여도 다크로 보여요.

### 사람이 검토하는 곳

Starforge는 사람이 볼 자리를 꽤 분명하게 정해 둬요. 변환 전에는 이런 것들이에요.

- `output/rekt/missing-copybooks.txt`와 Missing Copybooks 탭. 빠진 copybook을 `source/`에 넣고 `rekt-full`을 다시 돌리라고 해요.
- AST Explorer의 파스 빈틈과 Convert Programs의 parse fidelity(`Full`, `Partial`, `Deps only`). `Deps only`는 옮길 재료가 훨씬 적다는 뜻이에요.
- 링 색과 차단 이유. `GET /api/runs/readiness`가 읽기 전용으로 같은 판정을 돌려줘요.
- 클러스터 카드의 공유 데이터와 서비스 경계. 도메인 맵과 서비스 사이 계약은 사람이 프롬프트에 써요.
- 역공학 리포트. 규칙마다 `파일:줄` 근거가 있고, 포털의 🔬 RE Results에서 마음에 안 드는 결과를 지울 수 있어요.
- 변환 시작 전 프롬프트 확인 창과 `--dry-run`.

변환 뒤에는 AI Loop의 게이트 카드, `compile-status.json`, `conversion-parity.json`의 빈칸 목록, 마이그레이션 리포트를 봐요. Java 쪽은 `runtime-implementation-requirements.json`에 CICS·SQL 구현 요구를 `behaviorVerified: false`로 남기고, 빌드가 성공해도 이 값은 바뀌지 않아요.

parity 점수(`Agents/ConversionParityValidator.cs`, `docs/conversion-parity-validation.md`)는 따로 볼 만해요. COBOL이 선언한 이름이 생성 코드에 남았는지를 네 축으로 재요. 문단·섹션·PERFORM 대상(`procedures`, 0.40), 데이터 필드(`dataFields`, 0.25), 호출 대상(`callTargets`, 0.20), SQL 테이블(`sqlTables`, 0.15)이에요. `SEARCH-CUSTOMER`는 토큰으로 쪼개 `searchCustomer`와 맞추고, 주석이나 문자열에만 남은 이름은 반점(`PossiblyRenamedOrMerged`)이에요. 한 축이 통째로 사라지면 점수와 상관없이 실패해요. 모든 CALL을 잃어도 가중 점수는 0.80이라 기준 0.75를 넘기 때문이에요. 기준은 `MIN_PROGRAM_SCORE`(0.75), 낮을 때 동작은 `ON_LOW_SCORE`(`warn` 또는 `stop`, `stop`이면 종료 코드 4)예요. 컴파일 게이트 실패는 종료 코드 5라 CI에 붙이기 좋아요. 문서에는 직접 손으로 옮긴 코드로 보정한 표가 있어요. 충실한 변환은 1.00과 0.95, 문단 하나와 필드 다섯, 유일한 CALL을 뺀 변환은 0.27이었대요. 그리고 "parity 1.00이어도 틀린 변환일 수 있다"며 재지 않는 것(PIC 정밀도, 88레벨 값, 호출 파라미터, 제어 흐름 순서)을 표로 적어 둬요.

`docs/using-generated-output.md`는 흔히 섞이는 질문 네 개를 나눠요.

| 질문 | 지금 어떻게 답하나 |
| --- | --- |
| 1. 변환 도구가 동작하나? | 도구와 포털의 `dotnet test` |
| 2. 생성 코드가 컴파일되나? | 컴파일 게이트(`dotnet build`, Maven) |
| 3. 생성 애플리케이션이 실행되나? | 재지 않음 |
| 4. COBOL과 동작이 같나? | **검증 안 됨.** 돌릴 수 있는 원본이나 기록된 입력·출력이 레포에 없음 |

*[그림] 검증을 통과한 프로그램이 Java 서비스가 되는 단계와 COBOL → Java 대응표예요. BMS map fields가 "웹 UI용 화면 계약"이 된다는 줄이 FE와 가장 가까운 부분이에요. 빨간 상자는 "깨끗한 컴파일은 같은 동작의 증명이 아니고, CICS 런타임은 에뮬레이트하지 않는다"고 적어요. 그림의 3270 화면·현대 UI 데모 앱은 레포에 없고 GIF로만 볼 수 있어요. 출처: Legacy-Modernization-Agents GitHub (docs/end-2-end-02-v2.png)*

포털 문서는 Bank-of-Z 변환 결과를 COBOL 프로그램 하나가 Java 클래스 하나가 되도록 문단 단위로 1:1 대응시킨 것이 "AI가 COBOL을 이해했음을 보여 주려는 것이지 권장하는 목표 설계가 아니다"라고 밝혀요. 실제 현대화라면 더 다듬어야 한다는 뜻이에요.

### 테스트는 누가 만드나

테스트 생성은 없어요. `Agents/Interfaces/IUnitTestAgent.cs`에 `GenerateUnitTestsAsync` 인터페이스가 있고, 설정에 `UnitTestModelId`, 마이그레이션 리포트 끝에 "Run unit tests (if UnitTestAgent is configured)"라는 문장이 남아 있지만, 이 인터페이스를 구현한 클래스는 클론에서 찾지 못했어요. AI Loop 원형 그림의 Test 단계도 단계 이름에 `test`가 들어가면 묶는 라벨일 뿐이에요. 레포의 테스트(xUnit 파일 138개, 포털 JS는 `node --test`)는 도구 자체를 위한 것이에요. JCL에서 만드는 조건 검사 클래스는 `JclCondTest`에서 `JclCondCheck`로 이름을 바꿨는데, CHANGELOG에 따르면 단위 테스트로 오해받지 않게 하려는 것이었어요.

대신 문서가 입장을 분명히 해요. "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며, 검증으로 내세우면 안 된다." 동등성을 확인하려면 돌릴 수 있는 원본이나 믿을 수 있는 입력·출력·초기 상태 기록이 있어야 한다고 해요. FE 팀이 AI로 테스트를 만들 때도 새겨 둘 문장이에요.

## 읽어 보니

### 좋았던 점

- 모델이 들어가는 곳과 아닌 곳이 표로 나뉘어 있어요. 명령표의 "Calls a model?" 열, "Seven agents call the model; everything between them is deterministic code" 같은 문장 덕에 어디서 비용과 불확실성이 생기는지 바로 보여요.
- 근거의 단위가 분명해요. 간선마다 `file:line`, 입력마다 원래 경로와 SHA-256, 규칙마다 `파일:줄` 범위가 붙어요. 그래프를 믿을지 말지를 사람이 줄 단위로 확인할 수 있어요.
- "모름"을 0이나 통과로 바꾸지 않아요. 문서와 화면 모두 `NotEvaluated`, "Not recorded", "unknown"을 따로 표시하고, 측정값과 추정값을 다른 모양으로 그려요.
- 수리 루프에 상한이 있고, 나빠지면 되돌려요. parity 수리는 다시 쟀을 때 다른 축을 잃지 않고 나아진 경우에만 채택해요.
- parity 문서가 자기 한계를 숨기지 않아요. 이름 보존 검사일 뿐이라는 점, 보정 표, 재지 않는 것 목록이 다 있어요.

### 아쉬웠던 점

- 무거워요. .NET 10 SDK, Docker, 파서 이미지 빌드(GitHub 클론과 Maven), 모델 키가 모두 있어야 하고, `source/`가 비어 있어 Bank-of-Z나 CardDemo 같은 예제를 직접 받아 넣어야 해요.
- 문서끼리 어긋나는 곳이 있어요. `docs/architecture.md`는 "Java output has no compile gate yet"라고 하지만 `CompileGate` 설정 설명, `Helpers/JavaCompileGate.cs`, CHANGELOG, `docs/using-generated-output.md`는 Maven 게이트가 있다고 해요. Agent Framework 패키지는 코드에 없고, 프롬프트 맞춤 문서의 표는 7개 파일만 적지만 폴더에는 12개가 있어요.
- 문서가 길고 방어적이에요. AI Loop 절처럼 "이것은 증명이 아니다"류 단서가 문단마다 반복돼 처음 읽는 사람이 핵심을 찾기 어려워요.
- 테스트 생성과 화면 쪽 산출물은 없어요. BMS 화면은 DTO와 화면 계약까지만 가고, 3270·현대 UI 데모 앱은 GIF로만 있어요.
- 포털이 다크 테마뿐이에요.

> **주의: 포털은 코드상 모든 인터페이스에 인증 없이 열리는 것으로 보여요**
>
> `McpChatWeb/Program.cs`는 Kestrel을 `ListenAnyIP(portalPort)`로 설정해요. `doctor.sh`가 `ASPNETCORE_URLS=http://localhost:5028`을 넘기지만 Kestrel은 코드에서 정한 주소를 우선하므로, 같은 네트워크의 다른 기기도 5028에 닿을 것으로 보여요(실행해서 확인하지는 않았어요). 인증 미들웨어는 찾지 못했고, `/api/runs/start`(내 자격 증명으로 모델 실행), `/api/models/save-config`(설정 파일 쓰기), `/api/prompts/update`, `/api/source/upload` 같은 쓰기 엔드포인트가 있으며 `DisableAntiforgery()`도 보여요. 사내망에서 띄운다면 방화벽으로 막거나 바인딩을 localhost로 바꾸세요. 그 밖에 `./doctor.sh setup`은 Copilot CLI가 0.0.394보다 낮으면 묻지 않고 `npm install -g @github/copilot@latest`를 실행하고, `./doctor.sh portal`은 5028 포트를 쓰는 프로세스를 먼저 종료해요. 문서는 채팅 내보내기와 `Logs/`에 프롬프트·소스·응답이 남으니 진단 자료로 공유하지 말라고 경고해요.

## FE 팀이 빌려 올 만한 것

먼저 분명히 해 둘 것이 있어요. Starforge는 COBOL 백엔드용이에요. JSP나 jQuery를 읽는 파서는 없고, 화면 쪽은 BMS 맵 필드를 DTO로 옮기는 데서 멈춰요. 아래는 구조를 빌려 오는 아이디어이고 하나도 해 보지 않았어요. 위키의 레거시 현대화 정리와 이어지는 지점을 함께 적었어요.

*[그림] 직접 그린 그림이에요. 위 줄은 레포 문서와 코드에서 확인한 Starforge의 단계, 아래 줄은 같은 자리에 FE 화면 이관을 넣어 본 Fieldbook의 아이디어예요(해 보지 않음).*

### 화면 의존성 그래프를 파서로 만들기 (아이디어)

Starforge의 estate 스캐너처럼 JSP·JS에서 관계를 결정적으로 뽑아요. `<%@ include %>`와 `<jsp:include>`, `<script src>`, `$.ajax`·`fetch`의 URL, form `action`, `location.href`, 공통 함수(`Util.formatAmount` 같은) 호출을 간선으로 두고 간선마다 `file:line`을 남겨요. 결합도 가중치도 빌려 올 수 있어요. 같은 저장 API를 부르는 화면은 `call`이나 `sharedTableWrite`처럼 강하게, 같은 공통 JS만 쓰는 화면은 `sharedCopybook` 0.25처럼 약하게 묶고, `util.js`·`common.jsp` 같은 허브는 0번 웨이브로 먼저 옮겨요. 위키의 understand-anything 실험에서도 `util.js`의 fan-in이 가장 높았지만 간선이 LLM 판단이었고, `legacy-scan`은 JSP를 읽지 않았어요. Starforge식으로 그래프는 스캐너가 만들고 모델은 해설만 하게 나누면 검토할 양이 줄어요.

### 단계별 에이전트와 레포 안 프롬프트 파일 (아이디어)

화면 분석(필드, 버튼, 입력 검증, 호출 API) → 규칙 추출(규칙마다 `userList.jsp:120-134` 같은 근거) → 변환(React 컴포넌트) → 수리(tsc·eslint 오류를 파일별로, 최대 3회, 오류가 늘면 되돌림)로 나누고, 역할마다 프롬프트를 `prompts/*.md`로 레포에 둬요. `{{CodebaseProfile}}`처럼 자동으로 채우는 자리(사내 컴포넌트 목록, 날짜 형식 같은 이관 규칙)를 두면 사람이 쓴 부분과 생성된 부분이 섞이지 않아요. Bank-of-Z 교훈대로 변환 에이전트에게 규칙 요약만 주지 말고 JSP·JS 원문을 같이 주고, 둘이 다르면 원문을 따르게 해요. agency-agents 글에서 두 세션이 등급 순서(`GRADE_RANK`)를 짐작했던 것처럼, 모델이 모르는 사내 사실은 프롬프트 파일에 적어 두는 편이 낫다는 점과도 맞아요.

### 리뷰 게이트와 화면 parity 점수 (아이디어)

모델을 부르기 전 게이트를 둬요. as-is 화면이 쓰는 공통 JS, API 계약, 권한 체크가 확인되지 않은 화면은 이유와 함께 보류해요. plannotator 실험에서 계획에 심어 둔 "권한 체크 제거"가 바로 이런 게이트가 잡아야 할 종류예요. 변환 뒤에는 출력 가드로 빈 컴포넌트, `TODO`만 있는 파일, 자리표시자를 거르고, 빌드 게이트와 화면 parity를 돌려요. 축은 input `name`, 버튼·액션, 호출 API 경로, 검증 메시지 정도가 될 것 같아요. 주석에만 남은 이름은 반점, API 축이 통째로 사라지면 점수와 상관없이 실패, 종료 코드를 따로 줘서 CI에서 막아요. hallmark의 `sloplint --before`/`--kept`(옮기다 잃은 링크·입력칸 검사)와 같은 생각이고, 일부 화면만 옮길 때는 draft처럼 "검증 안 됨" 표시를 결과 폴더에 먼저 남겨요. AI Loop처럼 화면별 모델 호출·재시도·게이트 결과를 JSONL로 남기면 어느 화면이 몇 번 수리됐는지도 거슬러 볼 수 있어요.

### 테스트 기대값은 as-is 기록에서 가져오기 (아이디어)

Starforge에는 테스트 생성기가 없고, 같은 소스에서 모델이 추론한 기대값은 증거가 아니라고 해요. FE에 옮기면 이래요. 에이전트가 JSP를 읽고 React 코드와 테스트를 함께 쓰면 둘이 같은 오해를 공유할 수 있어요. 그래서 기대값은 as-is 화면에서 가져와요. Playwright로 as-is 시나리오를 돌려 화면 상태와 요청·응답을 기록하고, 같은 시나리오를 to-be에 재생해 비교해요. 위키에는 이미 조각이 있어요. craft-anything `web_site_capture`로 as-is를 기록했고, chrome-devtools-mcp로 빠진 버튼·컬럼을 뽑았고, a2ui의 e2e는 같은 YAML 시나리오를 두 구현에 재생해 비교하는 구조였어요. AI가 짠 단위 테스트는 to-be의 회귀 방지용으로 두고, 동등성 판정에는 쓰지 않아요.

## 마치며

Starforge는 메인프레임 팀을 위한 도구라 FE 팀이 그대로 쓸 일은 없어요. 읽을 가치는 구조에 있었어요. 모델을 부르는 자리는 일곱 곳뿐이고, 그 앞에는 해시로 묶인 증거와 엄격한 게이트가, 뒤에는 빌드와 parity 점수와 "검증 안 됨" 표시가 있어요. 화면 수백 개를 에이전트로 옮기려는 팀이라면 `docs/architecture.md`, `docs/conversion-parity-validation.md`, `docs/estate-mission-control.md`, `docs/dependency-health-and-flow-explorer.md` 네 문서부터 읽어 보세요. 직접 돌려 본다면 문서 기준으로 다음 순서예요(이번에는 실행하지 않았어요).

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
