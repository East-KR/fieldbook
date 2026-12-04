---
name: legacy-modernization-agents
description: Project Starforge(레포 Azure-Samples/Legacy-Modernization-Agents). Microsoft Azure-Samples의 COBOL → Java(Quarkus·Spring)·C# 이관 프레임워크. 파서(cobol-rekt)와 정규식 스캐너로 만든 의존성 그래프(Neo4j, estate 그래프), 해시로 묶인 strict gate, 역할별 에이전트, 컴파일 게이트와 parity 점수, 포털(Estate Mission Control, AST Explorer, AI Loop)을 볼 때 읽는다. 실행하지 않고 문서·코드로만 정리했다. FE 화면 이관에 빌려 올 구조(그래프, 단계별 에이전트, 리뷰 게이트, 테스트 기대값)를 찾을 때도 읽는다.
aliases: ["Project Starforge", "Starforge", "Legacy-Modernization-Agents", "Legacy Modernization Agents", "Azure-Samples/Legacy-Modernization-Agents", "COBOL 이관 에이전트", "COBOL 현대화", "COBOL to Java", "COBOL to C#", "doctor.sh", "rekt-full", "cobol-rekt", "REKT", "Estate Mission Control", "AST Explorer", "AI Loop", "conversion parity", "parity score", "strict gate", "dependency-evidence.json", "carve score", "McpChatWeb", "Bank-of-Z", "CardDemo"]
metadata:
  type: tool
  repo: Azure-Samples/Legacy-Modernization-Agents
  homepage: none
  license: MIT
  tags: [AI, 레거시 현대화, 오케스트레이션, 코드 이해, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-legacy-modernization-agents]
  goals: [legacy-modernization]
  use_when: "(문서 기준) COBOL·copybook·JCL 자산을 Java·C#으로 옮기는 파이프라인을 짤 때, 또는 FE 이관에 빌려 올 구조(파서가 `file:line` 근거로 만든 의존성 그래프, 모델 호출 전 해시 게이트, 컴파일 게이트, 이름 보존 parity 점수)를 찾을 때."
  avoid_when: "(문서 기준) JSP·jQuery 화면을 바로 옮기려 할 때(FE 파서가 없고 BMS 필드 → DTO에서 멈춤), 테스트 생성이나 동작 동등성 증명을 기대할 때(테스트 생성 에이전트 구현 없음, 동등성은 검증 안 됨), 가볍게 써 보려 할 때(.NET 10, Docker, Neo4j, 모델 키 필요)."
  install_risk: high
  cost: "미측정(실행 안 함)"
  evidence: docs-only
---

## Current picture

- COBOL·copybook·BMS·JCL을 `source/`에 넣으면 모델 없이 파싱·그래프를 만들고(`./doctor.sh rekt-full`), 고른 프로그램만 역할별 에이전트가 Java(Quarkus 기본, Spring Boot 선택)나 C#으로 옮기는 .NET 10 프레임워크다. 최근 Project Starforge로 이름을 바꿨고 레포 이름·URL은 그대로다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- reference-only: .NET 10 SDK, Docker(Neo4j 5.15.0, 빌드 때 GitHub에서 cobol-rekt를 받아 Maven으로 빌드하는 파서 이미지), Azure OpenAI 키·`az login` 또는 GitHub Copilot 로그인이 필요해 실행하지 않았다. 얕은 클론(커밋 8a876dd, 2026-11-19)의 문서·설정·코드만 읽었다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- MIT, 별 237, 포크 104, GitHub 릴리스 없음, CHANGELOG 최신 번호 3.0.0(2026-03-17) + Unreleased. 테스트 뺀 C# 73,302줄, 테스트 C# 30,077줄(138파일), 포털 프런트엔드 22,705줄, 프롬프트 12개 파일. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- README: 모델을 부르는 에이전트는 일곱이고 그 사이는 결정적 코드다. 의존성 그래프, strict gate, 출력 가드, 컴파일 게이트, parity 점수는 모델 없이 돈다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 의존성 간선은 파서·스캐너가 만든다. `DependencyMapperAgent`는 간선을 만들지 않고 모델에게 "advisory commentary"만 받는다(프롬프트 `AnalysisSystem`: "Do not discover, add, remove or infer dependency edges"). estate 간선마다 `file:line` 근거가 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 변환 전 strict gate: 프로그램마다 `output/rekt/<relativePath>.report/dependency-evidence.json`의 SHA-256·해시·커버리지(COPY, CALL, EXEC_SQL, EXEC_CICS, FILE_IO 모두 `complete`)가 맞아야 모델을 부른다. 빠진 copybook을 스텁으로 메우지 않고 이유와 함께 막는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 변환 뒤: 출력 가드 → 컴파일 게이트(`CompileGate.MaxRepairRounds` 기본 3, 오류가 늘면 되돌림) → parity 점수(이름 보존 4축, `MIN_PROGRAM_SCORE` 0.75, `PARITY_REPAIR_MAX_ROUNDS` 2). 문서는 COBOL과의 동작 동등성을 "검증 안 됨"으로 둔다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 테스트 생성 에이전트는 없다. `IUnitTestAgent` 인터페이스와 `UnitTestModelId` 설정만 있고 구현을 찾지 못했다. 문서는 "같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니다"라고 한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 가장 중요한 주의(코드로만 확인): 포털 `McpChatWeb/Program.cs`가 `ListenAnyIP(portalPort)`로 열리고 인증 미들웨어가 없으며 `/api/runs/start`, `/api/models/save-config`, `/api/prompts/update`, `/api/source/upload` 같은 쓰기 엔드포인트가 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- FE와의 관계: 대상은 메인프레임 COBOL 백엔드이고 JSP·jQuery 파서는 없다. 화면 쪽은 BMS 맵 필드 → DTO에서 멈춘다. FE 팀에는 구조를 빌려 오는 참고 자료다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- README 대 코드: README는 `DependencyMapperAgent`가 관계를 Neo4j에 기록한다고 하지만 코드에서는 간선을 만들지 않는다(Parsing and graphs의 CONFLICT). 주의점은 [[cautions-medium]] 32·118번, [[cautions-low]] 209번(코드·문서로만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Agent pipeline, Parsing and graphs, Portal, Human review, Parity score, Test generation, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 실행해 볼 도구라기보다 이관 파이프라인의 설계 참고다(문서·코드 기준): 의존성 간선을 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고 모델은 해설만 하며(`DependencyMapperAgent`도 간선을 만들지 않음), 근거 커버리지가 다 차야 모델을 부르는 strict gate와 컴파일 게이트·parity 점수가 결정적 코드로 돈다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (판정) 관계 엣지를 LLM이 적어 사람이 검토해야 했던 [[understand-anything]]·[[floorplan]]과 반대 설계다([[code-understanding]]). FE에는 JSP include·`<script src>`·`$.ajax` 간선을 스캐너로 만들고 화면 parity(input `name`, 버튼, API 경로)를 매기는 구조만 빌려 올 수 있다(아이디어, [[legacy-modernization]] 단계 지도). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (판정) 한계(문서 기준): 대상이 메인프레임 COBOL 백엔드이고, 테스트 생성 에이전트는 인터페이스만 있으며, 문서 스스로 COBOL과의 동작 동등성을 "검증 안 됨"으로 둔다. README와 코드가 어긋난 곳(간선 기록 주체, Java 컴파일 게이트 유무)이 있어 문서를 그대로 믿지 않는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (판정) install_risk high(코드 기준): 기준 1의 묻지 않는 전역 설치. README가 늘 쓰라는 `./doctor.sh setup`이 Copilot CLI가 0.0.394보다 낮으면 묻지 않고 `npm install -g @github/copilot@latest`를 돈다([[cautions-medium]] 118번). 포털은 `ListenAnyIP`(5028)에 인증 없이 열리고 쓰기 엔드포인트(`/api/runs/start`, `/api/source/upload` 등)가 있다(32번, 실제 바인딩은 추정). `Logs/`·채팅 내보내기에 프롬프트·소스가 남는다([[cautions-low]] 209번). 낮추는 법: setup 전에 스크립트를 읽고 Copilot CLI 버전을 직접 맞추며, 포털 바인딩을 localhost로 바꾸거나 방화벽으로 막는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다. .NET 10 SDK, Docker(Neo4j, GitHub 클론 + Maven으로 빌드하는 파서 이미지), 모델 키, 따로 받는 예제 자산이 필요해 시작 비용이 크다(문서 기준). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## What it is

- README는 "COBOL 같은 레거시 코드를 Java나 C# .NET으로 옮기는 AI 에이전트의 능력을 보여 주려고 만든" 프레임워크라고 소개한다. Microsoft Global Black Belt 팀과 Bankdata의 협업이다(Acknowledgements). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 모델 제공자: Azure OpenAI(Responses API, Chat Completions), GitHub Copilot SDK, OpenAI. 설정은 `./doctor.sh setup`이 `Config/ai-config.local.env`(git 무시)에 쓴다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 구성: 호스트의 .NET CLI(`doctor.sh`가 입구)와 포털 `McpChatWeb`(5028), Docker의 `cobol-rekt`(파서, 네트워크 포트 없음)와 `cobol-migration-neo4j`(`127.0.0.1:7474`, `127.0.0.1:7687`). 모델은 어떤 컨테이너에도 없다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 저장소: SQLite `Data/migration.db`(실행 기록, 분석 결과, 생성 코드)와 Neo4j(파스 트리, 제어 흐름, 의존성). Neo4j 노드에 실행 ID가 붙어 스캔끼리 덮어쓰지 않는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- README와 `docs/getting-started.md`는 Microsoft Agent Framework(`Microsoft.Agents.AI.*`)를 쓴다고 하지만, 클론의 csproj와 코드에는 그 참조가 없고 에이전트는 `Microsoft.Extensions.AI`의 `IChatClient`를 쓰는 `Agents/Infrastructure/AgentBase.cs`를 상속한다. 자율 에이전트보다 역할별 프롬프트를 가진 모델 호출을 결정적 코드가 순서대로 부르는 구조다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 레포의 `source/`는 비어 있어 Bank-of-Z, CardDemo 같은 예제 estate를 따로 받아야 한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## How to run

실행하지 않았다. 아래는 README와 문서에 적힌 명령이다.

- `./doctor.sh setup` — 제공자·자격 증명·모델·Neo4j 비밀번호를 `Config/ai-config.local.env`에 쓴다(모델 목록 조회만). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `./doctor.sh rekt-full [--parallel N]` — REKT 파싱, JCL 사실 추출, Neo4j 적재. 모델 없음. 빠진 copybook은 `output/rekt/missing-copybooks.txt`. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `./doctor.sh portal` — `http://localhost:5028`. `./doctor.sh estate [C01]` — 웨이브·클러스터와 클러스터 하나의 `convert-only` 명령. 모델·Docker 불필요. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `./doctor.sh reverse-eng [--program …]` — `output/reverse-engineering-details.md`와 DB. 모델 사용. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `./doctor.sh convert-only --language Java|CSharp [--java-framework Spring] [--program …] [--include-callees] [--job NAME] [--dry-run] [--clean-output]`, `./doctor.sh run`(역공학 → 변환 → 포털). `--dry-run`은 모델을 부르지 않는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- README: "`dotnet run` 말고 항상 `./doctor.sh`" — 사전 점검, 컨테이너 기동, 동시 실행 방지가 거기 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 출력: `output/<language>/<run>/`(날짜별, 덮어쓰지 않음)에 `compile-status.json`(Java는 `java-compile-status.json`), `conversion-parity.json`, 마이그레이션 리포트. copybook은 그것을 `COPY`하는 프로그램이 데리고 들어온다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Agent pipeline

- 역할과 프롬프트(`Agents/Prompts/*.md`): `CobolAnalyzerAgent`(`CobolAnalyzer.md`), `BusinessLogicExtractorAgent`(`BusinessLogicExtractor.md`), `DependencyMapperAgent`(`DependencyMapper.md`), `JavaConverterAgent`·`CSharpConverterAgent`·`ChunkAware*Converter`(`JavaConverter.md`, `JavaSpringConverter.md`, `CSharpConverter.md` 등), `CompileRepairAgent`(`CompileRepair.md`, C#), `ParityRepairAgent`(`ParityRepair.md`, Java 컴파일 수리도 담당). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 순서: 파서 사실(파스 결과, copybook, 호출 시그니처, 모델 없음) → (선택) 역공학 → 의존성 → 변환(큰 파일은 청크) → 출력 가드(`Agents/ConversionOutputGuard.cs`) → 컴파일 게이트(`Helpers/CSharpCompileGate.cs`, `Helpers/JavaCompileGate.cs`; `dotnet build`, `mvn -B -q -DskipTests compile`) → parity → 리포트. `Processes/MigrationProcess.cs` 주석은 Step 1~6이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `BusinessLogicExtractor.md`는 규칙마다 `Source: 파일:시작-끝` 근거를 요구한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 역공학 결과 재사용(`convert-only`에서 Y, `--reuse-re`)은 기본 꺼짐. 문서에 따르면 Bank-of-Z에서 업무 규칙 요약을 받은 변환기가 문단을 다 옮기지 않고 오류·abend 처리를 빠뜨렸다. 요약과 원문이 다르면 COBOL 원문 → 파서 사실 순으로 이긴다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 청크: 3,000줄 또는 150K자 초과 시 DIVISION → SECTION → 문단 경계. `ChunkingSettings`: `MaxLinesPerChunk` 1500, `OverlapLines` 300, `FullDetailChunkWindow` 3, `CompressionRatio` 0.3. 문서에 따르면 앞 청크의 메서드 시그니처·타입 매핑을 이름 레지스트리로 넘긴다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 프롬프트 형식: `## SECTION: System`/`User`, 실행 때 채우는 `{{CodebaseProfile}}`. Prompt Studio는 `<!-- prompt-studio:begin -->` 블록만 바꾼다. 마이크로서비스 모드는 없고 서비스 경계·계약·트랜잭션 규칙은 사람이 프롬프트에 쓴다(`docs/customizing-agent-prompts.md`). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Parsing and graphs

- estate 그래프: `Estate/EstateSourceScanner.cs` 정규식 스캐너가 `CALL`, `COPY`, `EXEC SQL` 테이블(읽기·쓰기), `EXEC CICS LINK/XCTL`·맵·트랜잭션, `SELECT … ASSIGN`과 JCL `EXEC PGM=`, BMS, CSD, CICS YAML, DDL `CREATE TABLE`, z/OS Connect API 정의를 노드·간선으로 만든다. 간선당 근거 최대 `MaxEvidencePerEdge` 20줄, 출력 `output/estate/estate-graph.json`. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `CALL WS-PROGRAM-NAME` 같은 변수 호출은 리터럴이 들어가는 줄이 없으면 간선으로 치지 않고 따로 모은다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 클러스터링(`Estate/EstateAnalysis.cs`, 설정 `EstateGraph`): 허브 `HubMinDegree` 4·`HubPercentile` 0.9·`HubEdgeFactor` 0.25, 결합 가중치 `call` 3·`sameJob` 2·`datasetFlow` 2·`sharedTableWrite` 2·`sharedTableRead` 0.5·`sharedCopybook` 0.25, 방문 순서를 고정한 Louvain(`LouvainResolution` 1.0). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- carve score = cohesion 0.4 + completeness 0.3 + independence 0.2 + size 0.1. 75 이상 low-risk, 50 이상 moderate, 그 아래 core. 허브는 0번 웨이브(공유 서비스), 클러스터는 자기가 호출하는 클러스터 다음 웨이브, 같은 웨이브에서는 carve score 순. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- REKT 그래프: `tools/cobol-rekt/Dockerfile`이 avishek-sen-gupta/cobol-rekt `v0.1.0-RC6`을 클론해 패치 41개(`tools/cobol-rekt/patches/`)를 얹고 Java 21로 빌드한다. 프로그램마다 JVM 하나로 AST·CFG·데이터 구조 JSON을 낸다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `graph-ingest`(`Cli/GraphIngestCommand.cs`, `Persistence/GraphIngest/`)의 Neo4j 관계: `ASTNode` `CONTAINS`, CFG `FOLLOWED_BY`·`JUMPS_TO`, `DataStructure` `CONTAINS`·`FLOWS_INTO`·`REDEFINES`, JCL `RUNS`·`READS`·`CREATES`·`FEEDS`. `schema.cypher`에 전문 인덱스 `cobol_search`. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 전처리: BMS 맵셋에서 symbolic map copybook(`<map>I`/`<map>O`) 생성(`REKT_NO_BMS_MAPS=true`로 끔), 이름이 같고 내용이 다른 copybook이 있으면 멈춘다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- strict gate 증거(`dependency-evidence.json`): 원본 SHA-256, 파서 내보내기의 해시와 종료 코드, 다섯 종류 커버리지 `complete`, 정의 파일 해시, 해결 안 된 입력 없음, 자리표시자 오염 없음. 하나라도 어긋나면 모델 호출 전에 실패하고 이유를 남긴다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `--dependency-mode draft`는 증거가 완전한 프로그램만 골라 변환하고 `draft-conversion-plan.json`·`DRAFT-NOT-VERIFIED.txt`를 모델 호출 전에 쓴다. 결과는 끝까지 Partial. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- CONFLICT(README 대 코드, 같은 원문 안): README는 "DependencyMapperAgent가 CALL·COPY·파일·SQL 관계를 Neo4j에 기록한다"고 설명하지만, 코드에서 이 에이전트는 간선을 만들지 않는다. 클래스 주석은 "Maps verified REKT disk exports, with optional separate advisory AI commentary", 프롬프트 `AnalysisSystem`은 "Do not discover, add, remove or infer dependency edges"로 시작한다. 원문은 코드가 README보다 보수적이라고 적는다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Portal

- 탭 9개: Dependency Graph, Architecture, Estate Mission Control, AI Loop, Modernization Intelligence, AST Explorer, Convert Programs, Program Explorer, Missing Copybooks. 파서 결과 탭은 `rekt-full`이 먼저 필요하다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- Estate Mission Control: KPI, Explore(업무 기능·클러스터·estate로 묶기, 필터, 검색), 링 색(빨강 증거 없음, 주황 거절, 초록 통과, 회색 모름; 초록 ≠ 변환됨·동작 같음), Carve-out plan, 클러스터 카드(소유 데이터, 공유 데이터, 서비스 API가 될 호출, 빠진 참조), Stage slice(복사할 `convert-only` 명령, 정책 미달이면 명령 없음), Send to AI loop(시작 전 프롬프트 확인 창). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 공식 스크린샷(문서에 따르면 Bank-of-Z): 프로그램 43개, 31,262줄, 노드 74개, 간선 124개. Stage slice 예: 변환할 프로그램 14개, 소스에 없는 것 7개. 직접 확인하지 않았다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 업무 기능 이름은 `EstateGraph.DomainRules` 정규식(예: `"Error handling"` ← `ABND|ABEND|ERRH`)으로 붙고, 기본값은 일반적이라 estate마다 고치라고 한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- AST Explorer: Structure / Raw AST 보기, 문단별 문장 구성. AST에 없는 문장은 파싱되지 않은 것이고, 깨끗함 라벨은 "진단 없음"이지 의존성 준비 완료가 아니다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- AI Loop: 이벤트 `output/.metrics/<runId>.jsonl`(`run_started`, `llm_request_started`, `llm_call`, `llm_retry`, `llm_fallback`, `validation_completed` 등). 문서에 따르면 이벤트에 소스·프롬프트·응답을 넣지 않는다. 모델 루프 게이트는 `AiLoop.MaxFallbacks` 0, `MaxFailedCallRate` 0.1. "Ended" ≠ 통과, "Not recorded" ≠ 건너뜀, 진행률은 퍼센트가 아니다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 포털 프런트엔드는 바닐라 JS 22개 파일(`McpChatWeb/wwwroot/`). Estate Mission Control은 레포에 든 Cytoscape + fCoSE, Dependency Graph는 unpkg `vis-network@9.1.2`, 마크다운은 jsDelivr `marked`(`@11.1.0` 고정 줄과 버전 없는 줄 둘). 다크 테마뿐이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Human review

- 변환 전: `missing-copybooks.txt`·Missing Copybooks 탭, AST Explorer 파스 빈틈, parse fidelity(`Full`/`Partial`/`Deps only`), 링 색과 차단 이유(`GET /api/runs/readiness`), 클러스터의 공유 데이터와 서비스 경계, 역공학 리포트(🔬 RE Results에서 삭제 가능), 시작 전 프롬프트 확인 창, `--dry-run`. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 변환 뒤: AI Loop 게이트 카드, `compile-status.json`, `conversion-parity.json` 빈칸, 마이그레이션 리포트, Java의 `runtime-implementation-requirements.json`(`behaviorVerified: false`, 빌드가 성공해도 유지). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `docs/using-generated-output.md`의 네 질문: 도구 동작(`dotnet test`), 컴파일(게이트), 실행(재지 않음), COBOL과 동등(검증 안 됨, 돌릴 원본이나 기록된 입력·출력 없음). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 문서에 따르면 Bank-of-Z 결과의 프로그램 1개 = Java 클래스 1개, 문단 단위 1:1 대응은 "AI가 COBOL을 이해했음을 보이려는 것이지 권장 목표 설계가 아니다". [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Parity score

- `Agents/ConversionParityValidator.cs`: COBOL이 선언한 이름이 생성 코드에 남았는지 4축으로 잰다. `procedures` 0.40, `dataFields` 0.25, `callTargets` 0.20, `sqlTables` 0.15. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 토큰 매칭: `SEARCH-CUSTOMER`를 쪼개 `searchCustomer`와 맞춘다. 주석·문자열에만 남은 이름은 반점(`PossiblyRenamedOrMerged`). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 한 축이 통째로 사라지면 점수와 상관없이 실패. 모든 CALL을 잃어도 가중 점수가 0.80이라 기준 0.75를 넘기 때문이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 설정: `MIN_PROGRAM_SCORE` 0.75, `ON_LOW_SCORE` `warn`|`stop`(`stop`이면 종료 코드 4), `PARITY_REPAIR_MAX_ROUNDS` 2. 컴파일 게이트 실패는 종료 코드 5. 수리 후보는 다시 쟀을 때 다른 축을 잃지 않고 나아진 경우만 채택. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 문서의 보정 표(손으로 옮긴 코드): 충실한 변환 1.00·0.95, 문단 하나·필드 다섯·유일한 CALL을 뺀 변환 0.27. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 재지 않는 것: PIC 정밀도, 88레벨 값, 호출 파라미터, 제어 흐름 순서 등. 문서는 "parity 1.00이어도 틀린 변환일 수 있다"고 한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Test generation

- 테스트 생성 에이전트 구현을 찾지 못했다. `Agents/Interfaces/IUnitTestAgent.cs`(`GenerateUnitTestsAsync`), 설정 `UnitTestModelId`, 리포트의 "Run unit tests (if UnitTestAgent is configured)" 문장만 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- AI Loop 원형 그림의 Test 단계는 단계 이름에 `test`가 들어가면 묶는 라벨이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- CHANGELOG: JCL 조건 검사 클래스 `JclCondTest`를 `JclCondCheck`로 바꿨다(단위 테스트로 오해받지 않게). 레포 테스트(xUnit 138파일, 포털 JS `node --test`)는 도구 자체용이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 문서: "변환이 읽은 것과 같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니며, 검증으로 내세우면 안 된다." 동등성 확인에는 돌릴 수 있는 원본이나 믿을 수 있는 입력·출력·초기 상태 기록이 필요하다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Limits and gotchas

- 무겁다: .NET 10 SDK, Docker, 파서 이미지 빌드(GitHub 클론 + Maven), 모델 키, 따로 받아야 하는 예제 estate. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- CONFLICT: `docs/architecture.md`는 "Java output has no compile gate yet"; `CompileGate` 설정 설명, `Helpers/JavaCompileGate.cs`, CHANGELOG, `docs/using-generated-output.md`는 Maven 게이트가 있다고 한다(커밋 8a876dd 기준, 2026-12-01-legacy-modernization-agents). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `docs/customizing-agent-prompts.md` 표는 프롬프트 7개만 적지만 `Agents/Prompts/`에는 12개가 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 문서가 길고 "이것은 증명이 아니다"류 단서가 반복돼(특히 AI Loop 절) 처음 읽는 사람이 핵심을 찾기 어렵다는 것이 원문의 평가다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 화면 쪽은 BMS 맵 필드 → DTO·"웹 UI용 화면 계약"까지다. 3270·현대 UI 데모 앱은 레포에 없고 GIF로만 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Security and privacy

- (코드로만 확인, 실행 안 함) 포털이 `ListenAnyIP(portalPort)`로 열린다. `doctor.sh`는 `ASPNETCORE_URLS=http://localhost:5028`을 넘기지만 (추정) Kestrel이 코드에서 정한 주소를 우선하므로 같은 네트워크의 다른 기기가 5028에 닿을 수 있다. 인증 미들웨어를 찾지 못했고 `DisableAntiforgery()`가 있다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 포털 쓰기 엔드포인트 예: `/api/runs/start`(로컬 자격 증명으로 모델 실행), `/api/models/save-config`(설정 파일 쓰기), `/api/prompts/update`, `/api/source/upload`. 사내망에서는 방화벽으로 막거나 바인딩을 localhost로 바꾸라는 것이 원문의 권고다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- `./doctor.sh setup`은 Copilot CLI가 0.0.394보다 낮으면 묻지 않고 `npm install -g @github/copilot@latest`를 실행한다. `./doctor.sh portal`은 5028을 쓰는 프로세스를 먼저 종료한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- README: 소스는 설정한 제공자로 가는 프롬프트 안에서만 기계를 떠난다. 문서는 채팅 내보내기와 `Logs/`에 프롬프트·소스·응답이 남으니 진단 자료로 공유하지 말라고 한다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 포털 페이지가 unpkg·jsDelivr에서 스크립트를 받고, `marked` 한 줄은 버전이 없다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Use cases

모두 아이디어이고 해 보지 않았다.

- (아이디어) JSP·jQuery 화면 의존성 그래프를 스캐너로: `<%@ include %>`, `<jsp:include>`, `<script src>`, `$.ajax`·`fetch` URL, form `action`, `location.href`, 공통 함수 호출을 간선으로, 간선마다 `file:line`. 같은 저장 API는 강하게, 같은 공통 JS만 쓰면 약하게 묶고 `util.js`·`common.jsp` 같은 허브는 0번 웨이브. 그래프는 스캐너가, 모델은 해설만. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) 화면 분석 → 규칙 추출(규칙마다 `userList.jsp:120-134` 같은 근거) → React 변환 → tsc·eslint 수리(최대 3회, 오류가 늘면 되돌림)를 역할별 `prompts/*.md`로 레포에 둔다. 변환 에이전트에 요약만 주지 않고 JSP·JS 원문을 함께 준다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) 모델 호출 전 게이트(공통 JS·API 계약·권한 체크 미확인 화면 보류)와 화면 parity(input `name`, 버튼·액션, 호출 API 경로, 검증 메시지 축, 주석만 남으면 반점, API 축 전체 손실은 실패, 별도 종료 코드로 CI 차단). [[hallmark]] `--before`/`--kept`와 같은 생각이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) 테스트 기대값은 as-is 기록(Playwright 시나리오, 요청·응답)에서 가져오고, AI가 짠 단위 테스트는 to-be 회귀용으로만 쓴다. [[craft-anything]] `web_site_capture`, [[chrome-devtools-mcp]] 비교, [[a2ui]] e2e 구조와 이어진다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

## Related

- [[legacy-modernization]] — 위키의 화면 현대화 단계 지도. 이 노드는 estate 단위 계획·게이트 구조의 참고 자료.
- [[understand-anything]] — 관계 엣지를 LLM이 판단하는 코드 그래프. Starforge는 파서·스캐너가 간선을 만든다.
- [[code-understanding]] — 코드베이스 이해 도구 일반.
- [[modern-web-guidance]] — `legacy-scan`(JSP는 읽지 않음).
- [[plannotator]] — 계획 단계 사람 검토. Starforge의 프롬프트 확인 창·`--dry-run`과 같은 자리.
- [[agency-agents]] — 모델이 모르는 사내 사실(`GRADE_RANK`)은 프롬프트 파일에.
- [[hallmark]] — 잃은 요소 검사 아이디어, parity와 비슷한 생각.
- [[craft-anything]], [[chrome-devtools-mcp]], [[a2ui]] — as-is 기록과 비교, 같은 시나리오 재생 구조.
- [[llm-evals]] — 모델이 만든 기대값은 증거가 아니라는 입장.
- [[agent-orchestration]] — 모델 호출 일곱 곳을 결정적 코드로 잇는 파이프라인과 다른 오케스트레이터 비교.
- [[mermaid]] — 의존성 Mermaid 그림을 모델 없이 코드로 렌더링.
- [[cautions-medium]] 32·118번(포털 `ListenAnyIP`·쓰기 엔드포인트, 묻지 않는 전역 npm 설치), [[cautions-low]] 209번(프롬프트·로그로 나가는 소스, CDN 스크립트). 모두 코드·문서로만 확인.
