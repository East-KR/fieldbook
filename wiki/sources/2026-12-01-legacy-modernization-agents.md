---
name: 2026-12-01-legacy-modernization-agents
description: "원문 글: COBOL 이관 에이전트, 모델보다 게이트. Microsoft Azure-Samples에 공개된 Project Starforge(저장소명 Legacy-Modernization-Agents)는 COBOL을 Quarkus 또는 Spring 기반 Java와 C#으로 이관하는 프레임워크입니다. 정적 파서로 구축한 의존성 그래프 위에서 역할별 에이전트가 코드를 변환하고 컴파일 및 식별자 보존 점수가 결과를 검증합니다."
metadata:
  type: "article"
  title: "COBOL 이관 에이전트, 모델보다 게이트"
  date: "2026-12-01"
  repo: "Azure-Samples/Legacy-Modernization-Agents"
  tags: ["AI", "레거시 현대화", "오케스트레이션", "코드 이해", "문서 정리"]
  reading_minutes: 34
  byline: "github.com/Azure-Samples/Legacy-Modernization-Agents 읽는 데 34분 커밋 8a876dd (2026-11-19), CHANGELOG 3.0.0 이후 Unreleased"
  human_page: "../../site/2026-12-01-legacy-modernization-agents.html"
---

# COBOL 이관 에이전트, 모델보다 게이트

Microsoft Azure-Samples에 공개된 Project Starforge(저장소명 Legacy-Modernization-Agents)는 COBOL을 Quarkus 또는 Spring 기반 Java와 C#으로 이관하는 프레임워크입니다. 정적 파서로 구축한 의존성 그래프 위에서 역할별 에이전트가 코드를 변환하고 컴파일 및 식별자 보존 점수가 결과를 검증합니다.

## 요약

COBOL 자산을 Java나 C#으로 이관하는 Microsoft Azure-Samples의 Project Starforge를 문서와 코드로 분석했습니다. 의존성 그래프 생성과 전후 검증은 결정론적 파서와 게이트가 전담하고 모델 호출은 일곱 지점에만 제한한 파이프라인 설계가 핵심입니다.

**판정: 대규모 레거시 화면 이관 파이프라인 설계 참고용으로 권장** COBOL 백엔드 전용이라 프런트엔드 팀이 직접 실행할 도구는 아닙니다. 다만 수백 개 레거시 화면을 에이전트로 이관할 때 파서로 그래프를 고정하고 전후 게이트로 모델 출력을 통제하는 아키텍처 패턴을 차용할 가치가 높습니다.

### 문서와 코드로 확인한 5단계 이관 파이프라인

1. **무모델 정적 파싱**: `rekt-full`이 모델 없이 COBOL 구문과 제어 흐름을 파싱해 Neo4j 그래프에 적재합니다.
2. **클러스터 및 웨이브 계획**: 정규식 estate 그래프로 결합도를 계산해 이관 묶음과 순서를 정하고 명령어를 생성합니다.
3. **사전 strict gate**: 원본 SHA-256 해시와 5대 의존성 커버리지 완비 여부를 대조해 미달 시 모델 호출을 차단합니다.
4. **역할별 에이전트 변환**: 고정 프롬프트 기반 변환기가 타깃 코드를 생성하고 출력 가드가 절단 및 빈 응답을 걸러 냅니다.
5. **컴파일 및 parity 수리**: 실제 빌드와 4축 식별자 보존율을 측정해 상한 횟수 내에서만 수리하고 리포트를 작성합니다.

### 수백 개 레거시 자산의 이관 순서와 검증 근거를 기계적으로 고정합니다

단일 화면 변환 도구는 많지만 수백 개 화면의 선후 관계 파악과 누락 검증은 여전히 사람의 수작업에 의존하기 쉽습니다.

메인프레임 COBOL 이관 프레임워크인 Starforge는 대상 언어는 다르지만 전체 코드 자산을 그래프로 묶고 결정론적 게이트로 에이전트 출력을 통제하는 구조가 대규모 JSP 및 jQuery 화면 현대화와 맞닿아 있어 내부 설계를 분석했습니다.

**understand-anything, 기존 검증**

- 파일 간 관계 간선을 LLM이 직접 추론함
- 추론된 모든 간선을 사람이 사후 검토해야 함

**Project Starforge**

- 파서와 정규식 스캐너가 `file:line` 근거와 함께 간선 확정
- `DependencyMapperAgent`조차 간선 수정 없이 해설만 작성

### 호스트 .NET 10 CLI와 격리된 파서 및 Neo4j 컨테이너로 구동됩니다

Microsoft Global Black Belt 팀과 Bankdata가 제작했으며 COBOL을 Quarkus 또는 Spring 기반 Java나 C#으로 변환합니다.

`doctor.sh` 래퍼가 컨테이너 기동과 환경 점검을 전담하며 실행 기록은 SQLite에, 구문 트리와 의존성은 Neo4j에 분리 저장합니다. .NET 10 SDK와 Docker, 상용 모델 인증 및 외부 COBOL 샘플이 필요해 실행 대신 문서 29편과 C# 코드를 정밀 독해했습니다.

*[그림] 공식 전체 아키텍처 도식입니다. 4단계와 5단계 사이의 strict gate와 우측의 횟수 제한 수리 루프를 보여 줍니다(도식 내 Bank-of-Z 등 수치는 자체 미검증).*

### 모델 호출은 7개 고정 역할로 제한하고 역공학 요약보다 원문을 우선합니다

자율 도구 호출 루프 대신 고정 프롬프트 기반 클래스 7개를 절차적 코드가 순차 호출하며, 변환 직후 출력 가드와 최대 3회 컴파일 수리, 최대 2회 parity 수리 게이트가 차례로 작동합니다.

특히 IBM Bank-of-Z 실험에서 업무 규칙 요약문만 믿고 예외 처리를 누락했던 실패를 반영해 역공학 요약 주입을 기본 비활성화하고 충돌 시 반드시 원문 소스를 따르도록 강제했습니다.

*[그림] 공식 도식 The AI loop입니다. 무모델 사실 수집과 에이전트 호출, 컴파일 및 parity 수리 루프의 경계를 나타냅니다.*

### 이원화된 정적 그래프와 해시 기반 strict gate로 미검증 변환을 원천 차단합니다

Docker 없이 빠르게 클러스터와 웨이브 순서를 짜는 정규식 기반 estate 그래프와, 컨테이너 파서가 AST 및 제어 흐름을 추출해 Neo4j에 넣는 REKT 그래프 두 층을 운영합니다.

변환 직전 strict gate는 파일별 의존성 증거 JSON과 SHA-256 해시, 5대 영역 완전 파싱 여부를 검사해 하나라도 빠지면 모델 호출 전에 즉시 중단시키며 임의 스텁 생성을 금지합니다.

*[그림] 변수 기반 동적 호출에서 상수값과 대상 파일 해시까지 확인되어야 변환 적격 판정을 내리는 게이트 예시입니다.*

### 아홉 개 탭의 웹 포털이 준비 상태와 웨이브별 분할 계획을 시각화합니다

중심 화면인 Estate Mission Control은 노드 테두리 색상으로 의존성 증거 확보 상태를 표시하며 녹색이 동작 동치성을 뜻하지 않는다고 명확히 선을 긋습니다.

Carve-out plan 모드에서는 공용 허브를 0번 웨이브로 빼고 소유 데이터와 공유 데이터를 구분해 주며 정책을 통과한 묶음에만 실행 가능한 `convert-only` 명령어를 발급합니다.

*[그림] Explore 모드 공식 화면이며 43개 프로그램이 업무 기능 상자로 묶여 표시됩니다.*

*[그림] 단일 클러스터의 Stage slice 화면이며 세부 점수와 누락 참조, 실행 명령어를 함께 제시합니다.*

*[그림] 원문과 파서 노드를 대조해 미파싱 구간을 찾는 AST Explorer 화면입니다.*

### 네 축 식별자 보존율(parity)을 측정하되 런타임 동치성과는 엄격히 구분합니다

문단, 데이터 필드, 호출 대상, SQL 테이블 네 축의 이름 보존율을 가중 합산하되 어느 한 축이라도 전멸하면 총점과 무관하게 실패 처리해 통과선 우회를 막습니다.

동시에 이 점수가 정밀도나 제어 흐름까지 보증하지 않으며 런타임 동작 일치는 미검증 상태임을 명시합니다. 단위 테스트 생성기는 인터페이스만 남아 있고 동일 소스에서 모델이 추론한 기대값은 독립 증거로 인정하지 않습니다.

*[그림] Java 서비스 변환 대응표이며 하단 적색 상자에 컴파일 성공이 동작 일치를 증명하지 않는다고 적혀 있습니다.*

- 7 개: 전체 파이프라인 중 모델을 호출하는 에이전트 역할 수
- 3 / 2 회: 컴파일 및 parity 자동 수리 루프의 기본 상한 횟수
- 1.00 → 0.27 점: 보정 표 기준 충실한 변환과 일부 누락 변환의 점수 차이, 기준 0.75
- 73,302 줄: 클론에서 직접 집계한 테스트 제외 프로덕션 C# 코드 규모

### 정적 화면 그래프와 녹화 기반 검증 등 네 가지 패턴을 FE 이관에 차용할 수 있습니다

JSP의 include와 스크립트 로드, API 호출 URL을 정적 스캐너로 뽑아 `util.js` 같은 허브를 0번 웨이브로 분리하고 권한 분기 미확인 화면을 사전 게이트로 보류하는 구상입니다.

변환 후에는 입력란 `name`과 호출 API 보존율을 채점하고, 동등성 테스트 기대값은 모델 추론 대신 실제 as-is 화면의 Playwright 입출력 녹화본에서 가져와 재생 비교하는 전략을 설계에 반영할 만합니다.

*[그림] 상단 Starforge의 실제 단계에 하단 FE 레거시 화면 이관 아이디어를 대응시켜 직접 그린 구조도입니다.*

### 검증 결과

**확인한 강점**

- 의존성 간선은 정적 파서와 스캐너가 확정하고 모델은 해설 작성만 담당함
- 모든 간선에 `file:line` 위치가, 입력 파일에 SHA-256 해시 근거가 부착됨
- 의존성 증거가 불완전하면 모델 호출 전에 strict gate가 변환을 차단함
- 미측정 항목을 통과나 0으로 뭉뚱그리지 않고 미확인 상태로 명확히 분리함

**한계와 주의점**

- .NET 10, Docker, 모델 인증, 외부 COBOL 샘플 등 초기 구동 요건이 무거움
- 단위 테스트 생성 에이전트는 구현체 없이 인터페이스 선언만 남아 있음
- 원본과의 런타임 동작 일치 여부는 프레임워크 범위 밖인 미검증으로 남음
- Java 컴파일 게이트 유무 등 일부 문서 설명과 실제 코드 간 불일치가 있음

### 적합한 상황

**적합한 경우**

- 수백 개 레거시 화면의 이관 순서 산정과 사전 차단 게이트를 설계하는 팀
- 에이전트 변환 결과물의 기계적 품질 검증 지표를 구축하려는 아키텍트

**맞지 않는 경우**

- JSP 및 jQuery 화면 코드를 즉시 변환해 줄 실행형 도구를 찾는 경우
- 외부 API 키나 컨테이너 설치 없이 가볍게 시험해 보려는 환경

### 활용 시나리오

- **대규모 JSP 및 JS 자산의 화면 의존성 그래프를 구축할 때** [아이디어]: LLM 추론 대신 정적 스캐너로 include, 스크립트 로드, API URL을 추출해 `file:line` 근거를 남기고 공용 허브를 0번 웨이브로 분리하는 설계 아이디어입니다.
- **역할별 변환 프롬프트와 수리 루프 상한을 설계할 때** [아이디어]: 분석, 규칙 추출, 변환, 최대 3회 컴파일 수리로 단계를 나누고 요약문과 충돌 시 반드시 원문 소스를 우선하게 하는 파이프라인 구상입니다.
- **에이전트 변환 전후에 기계적 차단 게이트를 둘 때** [아이디어]: 권한 분기 미확인 화면은 호출 전 보류하고 변환 후에는 입력란 `name`과 API 경로 보존율을 채점해 한 축이라도 전멸하면 실패 처리하는 방식입니다.
- **이관 화면의 동등성 검증 테스트 기대값을 확보할 때** [아이디어]: 모델 추론 대신 실제 as-is 화면에 Playwright를 돌려 녹화한 입출력을 to-be 화면에 재생 비교함으로써 동일 오해 공유를 막는 전략입니다.

### 설치 전 확인 사항

- [높음] `./doctor.sh setup` 실행 시 Copilot CLI 버전이 0.0.394 미만이면 확인 없이 전역 `npm install -g @github/copilot@latest`를 수행합니다.
- [높음] 웹 포털이 코드상 `ListenAnyIP`로 모든 인터페이스에 무인증 바인딩되며 설정 변경 및 실행 API가 열려 있으므로 방화벽 주의가 필요합니다, 코드 확인.
- [중간] `./doctor.sh portal` 스크립트는 기동 전 기존 5028번 포트 점유 프로세스를 강제 종료합니다.
- [낮음] `Logs/` 디렉터리와 채팅 내보내기 파일에 원본 소스와 프롬프트 전문이 기록되므로 외부 공유 시 제외해야 합니다.

### 시작 명령

공식 문서 기준의 실행 절차이며 이번 분석에서는 직접 실행하지 않았습니다.

```
git clone https://github.com/Azure-Samples/Legacy-Modernization-Agents.git
cd Legacy-Modernization-Agents
./doctor.sh setup                       # 공급자, 인증, 모델, Neo4j 비밀번호 설정
cp -r /path/to/your/cobol/* source/     # 기본 source/ 폴더는 비어 있음
./doctor.sh rekt-full                   # 모델 호출 없이 파싱 및 Neo4j 그래프 적재 (Docker 필요)
./doctor.sh estate                      # 웨이브 및 클러스터 계획 산출 (모델 및 Docker 불필요)
./doctor.sh convert-only --language Java --program ORDMAIN.cbl --dry-run   # 모델 호출 없이 대상 검증
```

## 세 줄 요약

- Starforge는 `doctor.sh`로 구동하는 .NET 10 CLI, `localhost:5028` 웹 포털, 그리고 두 개의 Docker 컨테이너인 COBOL 파서 `cobol-rekt`와 Neo4j 5.15.0으로 구성됩니다. `source/` 폴더에 COBOL, copybook, BMS, JCL을 넣으면 `rekt-full`이 LLM 없이 파싱해 그래프부터 생성하고 에이전트는 지정한 프로그램만 Java나 C#으로 변환합니다(MIT 라이선스, 스타 237개).
- 공식 README 기준 모델을 호출하는 에이전트는 7개이며, 그 사이의 의존성 그래프 생성, 변환 준비 판정, 출력 가드, 컴파일 빌드, parity 점수 계산은 모두 결정론적 코드가 수행합니다. 그래프 간선 역시 파서가 확정하므로 DependencyMapperAgent조차 모델에는 해설 작성만 맡깁니다. 단위 테스트 생성 에이전트는 인터페이스만 남아 있으며 공식 문서에서도 컴파일 성공이 런타임 동작 일치를 보증하지 않는다고 명시합니다.
- 메인프레임 COBOL 백엔드 전용이라 프런트엔드 화면 자체를 변환해 주지는 않습니다. 다만 다수의 JSP 및 jQuery 화면을 이관하는 FE 팀이라면 정적 파서 기반 그래프 구축과 게이트 중심 모델 호출 구조, `file:line` 및 해시 기반 근거 추적, parity 점수 설계를 아키텍처에 차용할 만합니다. 코드상 웹 포털이 무인증 상태로 전체 네트워크 인터페이스에 바인딩되므로 구동 시 방화벽 주의가 필요합니다.

> **주의: 문서 및 코드 기반 분석 안내**
>
> 실제 구동에는 .NET 10 SDK와 Docker(실행 시 GitHub에서 cobol-rekt를 받아 Maven 빌드하는 파서 이미지 및 Neo4j), Azure OpenAI 키나 `az login` 또는 GitHub Copilot 인증이 요구되며, 역공학과 변환 단계부터 모델 토큰을 소비하고 기본 `source/` 폴더도 비어 있어 별도 예제 소스가 필요합니다. 무거운 외부 키 의존 도구는 정적 분석한다는 원칙에 따라 모델 미사용 명령인 `rekt-full`과 `estate`도 실행하지 않았습니다. 대신 얕은 클론 후 README와 `docs/` 문서 29편, 설정 및 C# 소스를 전수 대조해 클론 실측치와 문서 기재 수치를 구분해 정리했으며, 공식 도식 및 데모 GIF 추출 프레임과 직접 작성한 FE 대응 구조도를 수록했습니다.

기존 Fieldbook의 레거시 현대화 검증에서는 단일 화면이나 소수 파일 단위의 도구들을 다뤘습니다. understand-anything으로 JSP 혼재 화면을 그래프화했고 modern-web-guidance의 `legacy-scan`으로 교체 대상을 식별했으며 Playwright와 chrome-devtools-mcp로 전후 화면을 비교했습니다. 그러나 수백 개 화면의 이관 순서 결정과 의존성 누락 차단은 여전히 사람의 수작업 영역으로 남아 있었습니다.

Microsoft Global Black Belt 팀과 Bankdata가 공동 제작한 Project Starforge는 메인프레임 COBOL 대상이지만 대규모 자산을 이관하는 파이프라인 구조는 다량의 JSP 및 jQuery 화면 현대화와 직결됩니다. 전체 코드 자산(estate)을 그래프로 그려 묶음(cluster)과 순서(wave)를 산출하고 에이전트 산출물을 결정론적 게이트로 걸러 내는 설계에서 프런트엔드 팀이 차용할 요소를 분석했습니다.

앞서 분석한 understand-anything에서는 파일 간 관계 간선을 LLM이 추론해 사람이 일일이 재검토해야 했던 반면, Starforge는 그래프 생성 단계에서 모델을 완전히 배제한다는 차이가 핵심입니다.

## 호스트 .NET CLI와 파서 및 Neo4j 컨테이너의 결합 구조

저장소 경로와 URL은 Legacy-Modernization-Agents를 유지한 채 프로젝트 명칭만 Project Starforge로 개편되었습니다. COBOL 등 레거시 코드를 기본값인 Quarkus 또는 Spring Boot 기반 Java나 C# .NET으로 전환하는 다중 에이전트 레퍼런스이며 모델 공급자로 Responses API 및 Chat Completions를 쓰는 Azure OpenAI와 GitHub Copilot SDK, OpenAI를 지원합니다.

런타임은 호스트의 .NET CLI 및 웹 포털과 Docker 컨테이너 2개로 나뉩니다. 진입 스크립트인 `doctor.sh`가 환경 점검과 컨테이너 자동 기동, 중복 실행 잠금을 일괄 처리합니다. 파서 컨테이너 `cobol-rekt`는 외부 포트를 열지 않고 `cobol-migration-neo4j`는 루프백 `127.0.0.1:7474`와 Bolt용 `127.0.0.1:7687`에만 바인딩됩니다. 컨테이너 내부에는 모델이 없으며 공식 문서는 소스 코드가 설정된 공급자 프롬프트 전송 시에만 외부로 나간다고 밝힙니다. 영속 저장소는 실행 이력과 생성 코드를 담는 SQLite(`Data/migration.db`)와 구문 트리 및 의존성을 담는 Neo4j로 이원화되어 있습니다.

*[그림] 공식 문서의 전체 파이프라인 도식입니다. 4단계와 5단계 사이에 증거 미비 시 AI 변환을 차단하는 strict gate가, 6단계에서 5단계로 컴파일 및 parity 오류를 되돌리는 횟수 제한 수리 루프가 배치되어 있습니다(도식 내 Bank-of-Z 32/32, CardDemo 41/44 수치는 자체 미검증). 출처: Legacy-Modernization-Agents GitHub docs/framework-end-to-end-v2.png*

70MB 크기의 depth 1 클론을 직접 집계한 결과 프로덕션 C# 코드 73,302줄, 테스트 파일 138개 30,077줄, 포털 프런트엔드 JS 및 CSS, HTML 22,705줄, 에이전트 프롬프트 12개 파일 67,355바이트 규모였습니다. 2025년 6월 개설 이후 정식 GitHub 릴리스는 없으며 CHANGELOG 최종 버전은 2026-03-17 자 3.0.0이고 이후 변경분은 Unreleased로 관리됩니다.

## 문서와 소스 코드로 분석한 게이트 중심 이관 파이프라인

CLI 실행 순서, 7개 에이전트 역할, 이원화 그래프 생성, 웹 포털 구성, 수동 검토 지점, 테스트 정책 순으로 코드를 대조했습니다(아래 명령은 모두 공식 문서 기준이며 직접 실행하지 않음).

### 무모델 전체 파싱 선행 후 선별 프로그램만 변환하는 실행 흐름

공식 빠른 시작 절차는 `setup` 실행, `source/` 복사, `rekt-full` 파싱, `portal` 열람 및 대상 선정, `reverse-eng`, 선택적 프롬프트 조정, `convert-only` 또는 `run` 순서입니다. 사전 검증과 컨테이너 제어, 잠금 관리를 위해 직접적인 `dotnet run` 대신 반드시 `./doctor.sh` 래퍼를 쓰도록 안내하며 하위 명령별 모델 호출 여부가 명확히 구분되어 있습니다.

| 하위 명령 | 수행 작업 | 모델 호출 |
| --- | --- | --- |
| `./doctor.sh setup` | 공급자, 인증 키, 모델명, Neo4j 비밀번호를 git 제외 파일인 `Config/ai-config.local.env`에 기록 | 모델 목록 조회만 |
| `./doctor.sh rekt-full [--parallel N]` | REKT로 COBOL 파싱 및 JCL 사실 추출 후 Neo4j 적재, 누락 copybook은 `output/rekt/missing-copybooks.txt` 기록 | 안 함 |
| `./doctor.sh portal` | 로컬 웹 포털 `http://localhost:5028` 구동 | 채팅 시에만 |
| `./doctor.sh estate [C01]` | 원본 소스만으로 웨이브 및 클러스터 계획 산출, 단일 클러스터용 `convert-only` 명령 생성 | 안 함, Docker도 불필요 |
| `./doctor.sh reverse-eng [--program …]` | 업무 목적, 유스케이스, 규칙, 용어집을 추출해 `output/reverse-engineering-details.md`와 DB에 저장 | 호출함 |
| `./doctor.sh convert-only` | `--language Java|CSharp`, `--java-framework Spring`, `--program`, `--include-callees`, `--job`, `--dry-run`, `--clean-output` | 호출함, `--dry-run` 시 생략 |
| `./doctor.sh run` | 역공학부터 코드 변환, 포털 기동까지 일괄 실행 | 호출함 |

```
./doctor.sh convert-only --language Java --program ORDMAIN.cbl --dry-run    # 모델 호출 없이 선택만 확인
./doctor.sh convert-only --language CSharp --program orders/cbl/ORDMAIN.cbl --include-callees --clean-output
./doctor.sh run --job NITEJ001 --language CSharp                          # JCL 잡 하나와 그 잡이 돌리는 프로그램
```

실행 산출물은 타임스탬프가 붙은 `output/<language>/<run>/` 하위에 분리 저장되어 이전 이력을 덮어쓰지 않습니다. 내부에는 `compile-status.json`(Java 타깃은 `java-compile-status.json`)과 `conversion-parity.json`, 종합 리포트가 생성되며 참조되는 copybook은 호출 프로그램의 `COPY` 관계를 따라 자동 포함됩니다.

### 7개 역할별 모델 호출 클래스와 결정론적 검증 게이트의 배치

공식 문서는 모델을 호출하는 에이전트가 7개뿐이고 그 사이는 모두 결정론적 코드라고 강조합니다. 실제 C# 구현에서도 `Agents/` 하위 `*Agent.cs` 클래스들과 대용량 분할 변환기는 모두 `Agents/Infrastructure/AgentBase.cs`를 상속해 `Microsoft.Extensions.AI`의 `IChatClient`만 호출합니다. 자율적으로 도구를 선택하는 루프형 에이전트가 아니라 역할별 고정 프롬프트 호출을 절차적 코드가 감싸는 구조이며, README와 `docs/getting-started.md`에 언급된 `Microsoft.Agents.AI.*` 패키지 참조는 실제 csproj 및 코드에서 발견되지 않았습니다.

| 담당 역할 | 구현 클래스 및 프롬프트 | 입력 및 산출물 |
| --- | --- | --- |
| COBOL 구조 분석 | `CobolAnalyzerAgent` 및 `CobolAnalyzer.md` | COBOL 원문을 받아 변수, 문단, SQL 구조(`CobolAnalysis`)를 추출해 SQLite에 저장 |
| 업무 규칙 추출 | `BusinessLogicExtractorAgent` 및 `BusinessLogicExtractor.md` | 분석 결과와 용어집으로 업무 목적 및 규칙 도출, 규칙마다 `Source: 파일:시작-끝` 근거 강제 |
| 의존성 해설 | `DependencyMapperAgent` 및 `DependencyMapper.md` | 검증된 파서 출력에서 의존성 맵 구성, 모델은 참고용 해설(`advisory commentary`)만 작성 |
| 타깃 코드 변환 | `JavaConverterAgent`, `CSharpConverterAgent`, `ChunkAware*Converter` 및 `JavaConverter.md`, `JavaSpringConverter.md`, `CSharpConverter.md` 등 | 원문, 분석 정보, 파서 사실과 선택적 업무 규칙을 입력받아 Java 또는 C# 소스 파일 생성 |
| 컴파일 오류 수리 | `CompileRepairAgent` 및 `CompileRepair.md` | C# `dotnet build` 오류 메시지와 대상 파일을 받아 수정하되 오류 수가 늘면 해당 회차 롤백 |
| parity 결손 수리 | `ParityRepairAgent` 및 `ParityRepair.md` | 원문, 생성 파일, 누락 식별자 목록을 받아 재측정 점수가 개선된 경우에만 채택하며 Java 컴파일 수리도 겸함 |

`Processes/MigrationProcess.cs`의 Step 1~6 구현은 문서 흐름도와 정확히 일치합니다. 먼저 모델 없이 대상 프로그램의 파서 결과와 copybook, 호출 시그니처를 기준 사실로 수집한 뒤 선택적 역공학과 의존성 정리, 코드 변환을 거칩니다. 변환 직후 `Agents/ConversionOutputGuard.cs`가 빈 응답이나 절단된 코드, 자리표시자만 남은 출력을 디스크 기록 전에 차단합니다. 이어 `Helpers/CSharpCompileGate.cs`와 `Helpers/JavaCompileGate.cs`가 `dotnet build` 또는 `mvn -B -q -DskipTests compile`을 실행해 실패 시 기본 최대 3회(`CompileGate.MaxRepairRounds`) 수리하고, 마지막으로 parity 검증기가 기본 최대 2회(`PARITY_REPAIR_MAX_ROUNDS`) 보완 수리를 수행한 뒤 리포트를 마감합니다.

*[그림] 공식 아키텍처 도식인 The AI loop입니다. 좌측이 무모델 사실 수집 및 strict gate, 중앙이 단일 책임 에이전트 호출, 우측이 컴파일 최대 3회 및 parity 최대 2회 제한 수리 루프입니다. 출처: Legacy-Modernization-Agents GitHub docs/ai-loop-v2.png*

3,000줄 또는 150K 글자를 초과하는 대형 소스는 DIVISION, SECTION, 문단 경계에 맞춰 분할 처리합니다. `Config/appsettings.json`의 `ChunkingSettings` 기준 청크당 최대 줄 수(`MaxLinesPerChunk`)는 1500, 중첩 줄 수(`OverlapLines`)는 300, 원문 유지 구간(`FullDetailChunkWindow`)은 최근 3개 청크, 이전 청크 압축률(`CompressionRatio`)은 0.3이며 선행 청크가 확정한 메서드 시그니처와 타입 매핑을 이름 레지스트리로 공유해 일관성을 유지합니다.

주목할 설계는 역공학 요약문의 변환 프롬프트 주입이 기본 비활성(`--reuse-re` 또는 대화형 Y 선택 시에만 활성)이라는 점입니다. 공식 문서에 따르면 IBM Bank-of-Z 실험 당시 업무 규칙 요약본을 함께 넘기자 변환기가 원문 문단을 빠짐없이 옮기는 대신 요약문을 따라가며 예외 및 abend 처리 로직을 누락했다고 합니다. 이에 요약문은 보조 참고로만 격하하고 충돌 시 반드시 COBOL 원문과 파서 사실을 우선하도록 못 박았는데, 이는 레거시 화면 이관에서도 그대로 유효한 원칙입니다.

역할별 프롬프트 마크다운(`Agents/Prompts/*.md`)은 `## SECTION: System`과 `User` 구획으로 나뉘며 실행 시 `{{CodebaseProfile}}` 치환자에 전체 자산 요약이 주입됩니다. 포털 내 Prompt Studio 편집기는 파일 하단의 `<!-- prompt-studio:begin -->` 블록만 수정해 수동 작성 영역을 보호하며, 마이크로서비스 분할 규칙이나 트랜잭션 경계는 자동 모드 없이 사람이 직접 프롬프트에 정의하도록 안내합니다(`docs/customizing-agent-prompts.md`).

### 정규식 기반 estate 그래프와 컨테이너 파서 기반 REKT 그래프의 이원화

의존성 그래프는 용도에 따라 거시적 계획용 estate 그래프와 정밀 검증용 REKT 그래프 두 층으로 구축됩니다.

**estate 그래프**는 `Estate/EstateSourceScanner.cs`의 정규식 스캐너가 모델이나 Docker 없이 생성해 `output/estate/estate-graph.json`으로 저장합니다. COBOL의 `CALL`, `COPY`, 읽기 및 쓰기를 구분한 `EXEC SQL` 테이블, `EXEC CICS LINK/XCTL` 및 맵과 트랜잭션, `SELECT … ASSIGN`뿐 아니라 JCL의 `EXEC PGM=`, BMS 맵, CSD, CICS YAML, DDL `CREATE TABLE`, z/OS Connect API까지 노드로 추출하며 각 간선에 최대 20줄(`MaxEvidencePerEdge`)의 파일 및 행 번호 근거를 부착합니다. 리터럴 대입이 확인되지 않는 동적 호출(`CALL WS-PROGRAM-NAME`)은 확정 간선에서 제외하고 미해결 목록으로 분리합니다.

생성된 그래프 위에서 이관 단위를 묶는 클러스터링 로직은 `Estate/EstateAnalysis.cs`와 `EstateGraph` 설정으로 정의되어 있습니다.

- 허브 판별: 연결 차수가 `HubMinDegree`(4) 이상이면서 상위 백분위 `HubPercentile`(0.9)에 속하는 공통 copybook 및 유틸리티 노드를 허브로 분류하고 경유 간선에 감쇠 계수 `HubEdgeFactor`(0.25)를 곱합니다.
- 결합도 산출: 두 프로그램 간 간선 유형별 가중치를 합산합니다. `call` 3, `sameJob` 2, `datasetFlow` 2, `sharedTableWrite` 2, `sharedTableRead` 0.5, `sharedCopybook` 0.25입니다.
- 클러스터 분할: 해상도 `LouvainResolution` 1.0의 Louvain 커뮤니티 탐지를 수행하되 탐색 순서를 고정해 동일 입력에서 항상 동일한 묶음을 보장합니다.
- carve 점수: 응집도(cohesion) 0.4, 완결성(completeness) 0.3, 독립성(independence) 0.2, 규모(size) 0.1 가중 평균으로 계산해 75 이상은 low-risk, 50 이상은 moderate, 미만은 core로 분류합니다.
- 웨이브 정렬: 공통 허브를 0번 웨이브에 우선 배치하고 피호출 클러스터보다 호출 클러스터를 후속 웨이브에 두며 동일 웨이브 내에서는 carve 점수 순으로 정렬합니다.

**REKT 그래프**는 격리된 `cobol-rekt` 컨테이너가 생성합니다. `tools/cobol-rekt/Dockerfile` 기준 업스트림 `v0.1.0-RC6` 태그에 자체 패치 41개(`tools/cobol-rekt/patches/`)를 입혀 Java 21로 빌드하며, 프로그램마다 개별 JVM을 띄워 AST, 제어 흐름(CFG), 데이터 구조를 JSON으로 추출합니다. 사전 단계로 BMS 맵셋에서 입출력 copybook(`<map>I`, `<map>O`, `REKT_NO_BMS_MAPS=true`로 생략 가능)을 생성하되 동명 이내용 copybook 충돌 시 즉시 중단합니다. 이후 `Cli/GraphIngestCommand.cs`와 `Persistence/GraphIngest/`의 `graph-ingest`가 실행 ID를 붙여 Neo4j에 적재하며 `ASTNode`의 `CONTAINS`, CFG의 `FOLLOWED_BY` 및 `JUMPS_TO`, `DataStructure`의 `CONTAINS`와 `FLOWS_INTO` 및 `REDEFINES`, JCL의 `RUNS`, `READS`, `CREATES`, `FEEDS` 관계와 전문 검색 인덱스(`cobol_search`, `schema.cypher`)를 구성합니다.

변환 직전의 **strict gate**는 이 정밀 그래프 증거를 강제합니다. 대상마다 `output/rekt/<relativePath>.report/dependency-evidence.json` 파일이 존재해야 하고 원본 SHA-256 해시, 파서 종료 코드, 5대 의존 영역(`COPY`, `CALL`, `EXEC_SQL`, `EXEC_CICS`, `FILE_IO`) 전수 `complete` 판정, 참조 정의 파일 해시, 미해결 입력 0건, 자리표시자 오염 0건을 모두 통과해야만 모델 호출이 허용됩니다. 누락된 copybook을 임의 스텁으로 대체하는 행위를 엄격히 금지하며, 부분 이관이 필요할 때는 `--dependency-mode draft`로 증거 완비 대상만 추려 `draft-conversion-plan.json`과 미검증 경고 파일(`DRAFT-NOT-VERIFIED.txt`)을 남기고 최종 상태도 Partial로 고정합니다.

*[그림] Bank-of-Z 예제의 DELCUS가 변수 기반으로 EXEC CICS LINK를 호출하는 검증 흐름입니다. 파서가 호출 대상인 INQCUST 상수값과 CSD 정의 및 소스 파일 존재 여부를 확인하고 경로와 SHA-256 해시까지 대조해야 변환 적격(eligible) 판정을 내립니다. 출처: Legacy-Modernization-Agents GitHub docs/end-2-end-01-v2.png*

이름과 달리 `DependencyMapperAgent`는 의존성 간선을 생성하지 않습니다. 클래스 주석과 프롬프트의 `AnalysisSystem` 절 첫 문장(`Do not discover, add, remove or infer dependency edges`)이 간선 추론을 명시적으로 금지하고 Mermaid 다이어그램 역시 결정론적 코드가 그립니다. README의 개략적 설명보다 실제 구현이 훨씬 보수적으로 통제되어 있습니다.

### 아홉 개 탭으로 구성된 웹 포털의 이관 상태 시각화

내장 웹 포털 `McpChatWeb`은 아홉 개 탭으로 전체 자산을 조망하며 파서 기반 탭들은 선행 `rekt-full` 실행 데이터를 표시합니다.

| 포털 탭 | 표시 정보 |
| --- | --- |
| Dependency Graph | 프로그램 및 copybook 간 CALL, COPY, 파일 의존성 그래프 |
| Architecture | REKT 그래프 기반 계층, 컴포넌트, 기술 분포, 도달성 뷰 |
| Estate Mission Control | 전체 estate 그래프 탐색과 클러스터 분할(carve-out) 계획 |
| AI Loop | 실행 회차별 모델 호출, 재시도, 폴백, 품질 게이트 통과 현황 |
| Modernization Intelligence | 파서 추출 프로그램별 정량 사실과 근거 및 parity 대조 리포트 |
| AST Explorer | 개별 프로그램의 구문 파스 트리와 COBOL 원문 나란히 보기 |
| Convert Programs | 파싱 충실도(parse fidelity) 기준 대상 선별 및 CLI 명령 생성 |
| Program Explorer | 단일 프로그램의 외부 접점과 변환 준비 상태 상세 진단 |
| Missing Copybooks | 코드에서 참조되나 원본이 누락된 copybook의 파급 범위 순 목록 |

핵심 화면인 Estate Mission Control 상단에는 총 프로그램 및 코드 줄 수, 트랜잭션과 배치 진입점, 데이터 저장소, 파싱률, 변환 완료 수, 클러스터 현황 KPI가 배치됩니다. Explore 모드에서 각 노드를 감싼 원형 테두리 색상은 의존성 증거 상태(적색 미확보, 주황 거부, 녹색 통과, 회색 미상)만 나타낼 뿐 변환 완료나 동작 동치성을 뜻하지 않는다고 문서에 반복 경고되어 있으며 노드 클릭 시 호출과 입출력 지점이 `file:line` 근거와 함께 표시됩니다.

*[그림] Estate Mission Control의 Explore 모드 공식 캡처로 IBM Bank-of-Z 예제의 프로그램 43개 31,262줄, 노드 74개 및 간선 124개를 보여 줍니다. 우측 패널에 모든 노드와 간선이 결정론적 빌더에서 file:line 근거와 함께 생성되었음이 명시되어 있으며 다크 테마 전용 UI라 원본 그대로 수록했습니다. 출처: Legacy-Modernization-Agents GitHub docs/images/estate-mission-control-overview.png*

Carve-out plan 모드는 웨이브 단위 실행 계획을 제시합니다. 클러스터 카드마다 분할 사유, 진입점, 함께 이전할 **소유 데이터**, 외부 노출 API 후보인 인바운드 호출, 미해결 참조 및 타 클러스터와 겹치는 **공유 데이터**(별도 데이터 API나 동기화 필요)가 구분 표시됩니다. Stage slice 선택 시 대상 목록과 복사 가능한 `convert-only` 명령어가 출력되며 의존성 정책 미달 항목에는 실행 명령 자체를 생성하지 않습니다.

*[그림] 단일 클러스터의 Stage slice 공식 화면입니다. 세부 점수(cohesion 35%, completeness 57%, independence 67%, size 100%)와 대상 프로그램 14개, 누락 참조 7개, 실행 명령어가 한곳에 표시됩니다. 출처: Legacy-Modernization-Agents GitHub docs/images/estate-mission-control-slice.png*

포털 내 Send to AI loop 버튼으로 변환을 시작할 때는 실제 전송될 프롬프트 템플릿 확인 창이 먼저 뜨며, 업무 도메인 명칭은 `EstateGraph.DomainRules` 정규식(예: `ABND|ABEND|ERRH` 매칭 시 `"Error handling"` 부여)으로 자동 분류됩니다.

AST Explorer 탭은 파싱 누락 구간을 사전 점검하는 용도입니다. AST에 잡히지 않은 구문은 호출 그래프와 준비 상태 판정에서 빠지기 때문이며, 원문 전체가 프롬프트에는 전달되므로 모델 미열람이 아니라 기계적 검증 사각지대라는 의미로 구분합니다.

*[그림] 공식 데모 GIF 총 279프레임 중 162번째를 추출한 AST Explorer의 Raw AST 뷰 프레임입니다. 좌측 파서 노드 그래프와 우측 문단별 MOVE, IF, PERFORM 등 구문 인스펙터가 연동됩니다. 출처: Legacy-Modernization-Agents GitHub docs/images/ast-explorer-raw-ast.gif*

AI Loop 탭은 원문과 응답 본문을 제외한 `output/.metrics/<runId>.jsonl`의 `run_started`, `llm_request_started`, `llm_call`, `llm_retry`, `llm_fallback`, `validation_completed` 이벤트를 읽어 7단계 진행 상태를 그립니다. 상태 라벨도 통과 여부가 아닌 단순 구간 종료인 `Ended`와 기록 부재인 `Not recorded`로 엄밀히 적고 기본값 0인 `AiLoop.MaxFallbacks` 초과나 기본값 0.1인 `MaxFailedCallRate` 초과 시 경고를 띄웁니다.

포털 프런트엔드인 `McpChatWeb/wwwroot/`는 별도 프레임워크 없는 순수 JS 파일 22개로 구현되어 있으며 로컬 번들된 Cytoscape 및 fCoSE 레이아웃과 unpkg CDN의 `vis-network@9.1.2`, 그리고 `@11.1.0` 고정 줄과 미고정 줄이 혼재된 jsDelivr의 `marked`를 사용하고 라이트 모드 없이 다크 테마로 고정되어 있습니다.

### 사람이 개입해 검토해야 할 지점과 네 축 parity 점수 산식

자동 게이트 외에 담당자가 직접 확인해야 할 사전 점검 지점은 여섯 곳입니다.

- `output/rekt/missing-copybooks.txt` 및 Missing Copybooks 탭을 확인해 누락 파일을 `source/`에 보충한 뒤 `rekt-full`을 재실행합니다.
- AST Explorer의 미파싱 구간과 Convert Programs 탭의 파싱 충실도(`Full`, `Partial`, `Deps only`) 등급을 대조합니다.
- 노드 테두리 색상과 차단 사유(`GET /api/runs/readiness` API 동일 반환)를 점검합니다.
- 클러스터 카드의 공유 데이터와 서비스 경계를 검토해 도메인 매핑 및 계약 규칙을 프롬프트에 기입합니다.
- `파일:줄` 근거가 달린 역공학 리포트를 검토하고 부정확한 항목은 포털 RE Results 탭에서 삭제합니다.
- 실행 직전 프롬프트 미리보기 창과 `--dry-run` 계획으로 최종 대상을 확정합니다.

변환 완료 후에는 게이트 카드와 `compile-status.json`, `conversion-parity.json`의 누락 식별자 목록을 확인합니다. 특히 Java 출력의 경우 빌드가 성공하더라도 CICS 및 SQL 런타임 구현 요구사항 파일(`runtime-implementation-requirements.json`)의 `behaviorVerified: false` 표지가 그대로 유지됩니다.

식별자 보존율을 재는 parity 점수(`Agents/ConversionParityValidator.cs`, `docs/conversion-parity-validation.md`)는 네 축의 가중 합산으로 계산됩니다. 문단 및 PERFORM 대상(`procedures`, 0.40), 데이터 필드(`dataFields`, 0.25), 외부 호출 대상(`callTargets`, 0.20), SQL 테이블(`sqlTables`, 0.15)이며 `SEARCH-CUSTOMER`와 `searchCustomer`처럼 네이밍 변환 토큰을 매칭하되 주석이나 문자열 리터럴에만 남은 이름은 절반 점수(`PossiblyRenamedOrMerged`)만 부여합니다. 특히 호출 대상 전체 누락 시 가중 합산이 0.80이 되어 기본 통과선인 `MIN_PROGRAM_SCORE`(0.75)를 우회하는 문제를 막기 위해 어느 한 축이라도 0점이면 즉시 실패 처리하며, 미달 시 동작(`ON_LOW_SCORE`)을 `stop`으로 두면 종료 코드 4(컴파일 실패는 종료 코드 5, 경고 모드는 `warn`)를 반환해 CI 차단에 쓸 수 있습니다. 수작업 이관본 보정 표에서는 충실한 변환이 1.00과 0.95를, 핵심 요소 일부를 뺀 변환이 0.27을 기록했으며 PIC 숫자 정밀도나 88레벨 조건값, 파라미터 순서, 제어 흐름은 측정 범위 밖이므로 1.00점도 정확성 보증이 아님을 명시합니다.

`docs/using-generated-output.md`는 검증 수준에 관한 네 가지 질문을 엄격히 분리해 답합니다.

| 검증 질문 | 현재 프레임워크의 보장 수준 |
| --- | --- |
| 1. 변환 도구 자체가 정상 작동하는가 | 프레임워크 및 포털 자체 `dotnet test`로 검증 |
| 2. 생성된 타깃 코드가 컴파일되는가 | 컴파일 게이트(`dotnet build` 및 Maven)로 검증 |
| 3. 생성된 애플리케이션이 기동되는가 | 검증하지 않음 |
| 4. 원본 COBOL과 런타임 동작이 동일한가 | **미검증.** 실행 가능한 원본 환경이나 입출력 녹화 데이터가 저장소에 없음 |

*[그림] 검증을 통과한 프로그램이 Java 서비스로 구성되는 단계와 COBOL 대 Java 요소 대응표입니다. 프런트엔드 접점으로는 BMS map fields가 웹 UI 화면 계약으로 매핑되며, 하단 적색 경고 상자에 컴파일 통과가 동작 동치성의 증명이 아니고 CICS 런타임은 에뮬레이트하지 않는다고 명시되어 있습니다. 출처: Legacy-Modernization-Agents GitHub docs/end-2-end-02-v2.png*

예제인 Bank-of-Z 변환본은 COBOL 프로그램 1개를 단일 Java 클래스에 문단별 1대1 메서드로 옮긴 형태인데, 공식 문서는 이를 이해도 입증용 중간 산출물로 규정하며 실제 운영 아키텍처로는 추가 리팩터링이 필요하다고 안내합니다.

### 구현체 없이 인터페이스만 남은 테스트 생성기와 독립 증거 원칙

자동 단위 테스트 생성 에이전트는 구현되어 있지 않습니다. `Agents/Interfaces/IUnitTestAgent.cs`의 `GenerateUnitTestsAsync` 시그니처와 `UnitTestModelId` 설정 키, 리포트 말미의 조건부 안내 문구(`Run unit tests (if UnitTestAgent is configured)`)만 흔적으로 남아 있고 실제 구현 클래스는 0개입니다. AI Loop 원형도의 Test 단계 역시 명칭에 `test`가 포함된 스텝을 묶는 UI 라벨일 뿐이며 저장소 내 xUnit 138개와 `node --test`는 모두 프레임워크 자체 테스트입니다(JCL 조건 검사 헬퍼도 오해를 막기 위해 `JclCondTest`에서 `JclCondCheck`로 개명됨).

대신 공식 문서는 중요한 검증 원칙을 제시합니다. 코드 변환기가 읽은 동일한 원본 소스에서 LLM이 추론해 만든 테스트 기대값은 변환 코드와 같은 오해를 공유하므로 독립된 검증 증거로 삼을 수 없으며, 동등성 입증에는 반드시 실가동 원본이나 검증된 입출력 기록이 필요하다는 지적입니다.

## 분석으로 확인한 강점과 한계

### 확인한 강점

- 결정론적 코드와 확률적 모델 호출의 경계가 명확합니다. 명령어 표의 모델 호출 여부 열과 7개 에이전트 한정 구조 덕분에 토큰 비용과 비결정성이 발생하는 지점을 정확히 통제할 수 있습니다.
- 모든 정적 분석 결과에 추적 가능한 원문 근거가 남습니다. 그래프 간선의 `file:line`, 입력 파일의 SHA-256 해시, 역공학 규칙의 `파일:줄` 범위가 강제되어 담당자의 원본 대조 비용을 줄여 줍니다.
- 미확인 상태를 통과나 0으로 뭉뚱그리지 않습니다. 백엔드 코드와 UI 모두 `NotEvaluated`, `Not recorded`, `unknown` 상태를 명시적으로 분리 표기합니다.
- 자동 수리 루프에 횟수 상한과 회귀 방지 조건이 걸려 있습니다. 컴파일 오류 수가 증가하거나 타 parity 축 점수가 깎이면 해당 수리 회차를 폐기하고 롤백합니다.
- 검증 지표의 한계를 문서 스스로 투명하게 밝힙니다. parity 점수가 단순 식별자 보존율일 뿐임을 명시하고 수작업 보정 수치와 미측정 항목표를 함께 공개합니다.

### 아쉬운 점과 한계

- 초기 환경 구성 부담이 큽니다. .NET 10 SDK, Docker, 외부 클론 및 Maven 빌드가 수반되는 파서 컨테이너, 상용 모델 인증과 별도 COBOL 샘플 소스 확보가 모두 선행되어야 합니다.
- 일부 문서와 실제 코드 간 동기화가 어긋나 있습니다. `docs/architecture.md`는 Java 컴파일 게이트 미구현으로 적고 있으나 실제로는 `CompileGate` 설정과 `Helpers/JavaCompileGate.cs`, CHANGELOG, `docs/using-generated-output.md` 모두 Maven 게이트가 구현되어 있으며, Agent Framework 패키지 미사용과 프롬프트 파일 개수 표기(문서 7개 대 실제 12개) 차이도 존재합니다.
- 문서 전반에 면책성 주의 문구가 과도하게 반복되어 핵심 아키텍처 파악 시 가독성이 떨어집니다.
- 단위 테스트 자동 생성기가 비어 있고 UI 이관 산출물도 BMS 필드의 백엔드 DTO 변환에서 멈춥니다(3270 및 웹 UI 데모 코드는 저장소 미포함).
- 내장 웹 포털이 다크 테마 전용으로 고정되어 있습니다.

> **주의: 포털의 전체 인터페이스 무인증 바인딩과 전역 패키지 자동 설치 주의**
>
> 미실행 정적 코드 분석 결과 `McpChatWeb/Program.cs`가 Kestrel 서버를 `ListenAnyIP(portalPort)`로 설정해 `doctor.sh`의 `ASPNETCORE_URLS=http://localhost:5028` 환경변수보다 우선 적용되므로 동일 네트워크 내 외부 기기에서 5028 포트로 접근될 위험이 있습니다. 별도 인증 미들웨어나 CSRF 방어 없이 `DisableAntiforgery()`가 적용된 상태로 호스트 자격 증명으로 모델을 호출하는 `/api/runs/start`, 설정 변경용 `/api/models/save-config`, 프롬프트 및 소스 수정 API인 `/api/prompts/update`와 `/api/source/upload`가 열려 있으므로 구동 시 로컬 바인딩 수정이나 방화벽 차단이 필수입니다. 그 밖에도 `./doctor.sh setup`은 Copilot CLI 버전이 0.0.394 미만일 때 사용자 확인 없이 전역 `npm install -g @github/copilot@latest`를 실행하고 `./doctor.sh portal`은 기존 5028 포트 점유 프로세스를 강제 종료하며, `Logs/`와 채팅 내보내기 파일에 원문 소스와 프롬프트가 평문 기록됩니다.

## 프런트엔드 화면 현대화 파이프라인에 차용할 4가지 설계 패턴

Starforge 자체에는 JSP나 jQuery 파서가 없으므로 아래 항목들은 아키텍처 구조만 프런트엔드 대규모 화면 이관에 대입해 본 설계 아이디어입니다(전수 미실행).

*[그림] 상단은 문서와 코드로 확인한 Starforge의 실제 단계이고, 하단은 동일한 게이트 구조를 FE 레거시 화면 이관에 대응시켜 직접 작성한 구상도입니다.*

### 정적 파서 기반의 화면 의존성 그래프 구축과 0번 웨이브 분리, 아이디어

LLM 추론 대신 정적 스캐너로 JSP의 `<%@ include %>`, `<jsp:include>`, HTML `<script src>`, `$.ajax` 및 `fetch` 호출 URL, 폼 `action`, `location.href` 이동, `Util.formatAmount` 같은 공용 함수 참조를 `file:line` 근거와 함께 추출하는 방식입니다. 동일 저장 API를 호출하는 화면들은 `call`이나 `sharedTableWrite`처럼 높은 결합도로 묶고 단순 유틸 공유는 `sharedCopybook`(0.25)처럼 낮게 준 뒤, 기존 understand-anything 및 `legacy-scan` 분석에서 확인된 `util.js`나 `common.jsp` 같은 핵심 허브를 0번 웨이브로 먼저 이관하면 수동 그래프 검수 부담을 크게 줄일 수 있습니다.

### 4단계 역할 분리 프롬프트와 요약문보다 원문을 우선하는 규칙, 아이디어

단일 거대 프롬프트 대신 화면 요소 분석, `userList.jsp:120-134` 형태의 근거를 강제하는 업무 규칙 추출, React 컴포넌트 변환, tsc 및 eslint 오류를 최대 3회까지만 고치고 악화 시 롤백하는 수리 단계로 분리합니다. 프롬프트 파일(`prompts/*.md`) 내 `{{CodebaseProfile}}` 영역에 사내 디자인 시스템 컴포넌트와 날짜 포맷, 기존 agency-agents 실험에서 모호했던 도메인 상수(`GRADE_RANK` 등)를 주입하되, Bank-of-Z 실패 사례를 교훈 삼아 변환 단계에는 규칙 요약본과 JSP 및 JS 원문을 함께 넘기고 충돌 시 원문을 따르도록 강제합니다.

### 사전 차단 게이트와 4축 화면 parity 점수 도입, 아이디어

모델 호출 전 공용 스크립트와 백엔드 API 스키마, 기존 plannotator 실험의 권한 체크 누락 사례 같은 권한 분기 코드가 확보되지 않은 화면은 사유를 기록하고 변환을 보류합니다. 변환 직후에는 빈 컴포넌트와 `TODO` 자리표시자를 가드로 걸러 내고, 빌드 통과 후 폼 input `name`, 버튼 액션, 호출 API 경로, 유효성 메시지 네 축의 보존율을 계산해 API 축 전멸 시 가중 총점과 무관하게 실패 처리하는 구조입니다. 이는 hallmark의 `sloplint --before` 및 `--kept` 개념과 맞닿아 있으며 실행 메트릭은 JSONL로 기록합니다.

### LLM 추론 대신 실제 as-is 화면 녹화본에서 테스트 기대값 추출, 아이디어

동일한 JSP 원문을 읽은 모델이 컴포넌트와 단위 테스트를 함께 작성하면 잘못된 해석까지 그대로 통과시키는 한계가 있습니다. 대신 craft-anything의 `web_site_capture`나 chrome-devtools-mcp, a2ui의 YAML 시나리오 재생 방식처럼 실제 구동 중인 as-is 화면에 Playwright 시나리오를 실행해 DOM 상태와 네트워크 입출력을 정답지로 녹화한 뒤 to-be 화면에 그대로 재생해 동등성을 검증하고, AI 생성 단위 테스트는 순수 회귀 방지용으로만 한정하는 전략입니다.

## 종합 판단과 핵심 참고 문서

Starforge는 메인프레임 COBOL 전용 도구라 프런트엔드 실무에 직접 설치해 쓸 대상은 아니지만, 대규모 레거시 자산을 에이전트로 이관할 때 비결정성을 가두는 아키텍처 교본으로 가치가 높습니다. 해시로 고정된 파서 증거가 갖춰져야만 모델을 부르고 산출물을 컴파일과 보존율 게이트로 재검증하며 미확인 영역을 정직하게 남겨 두는 설계를 참고하려면 저장소 내 `docs/architecture.md`, `docs/conversion-parity-validation.md`, `docs/estate-mission-control.md`, `docs/dependency-health-and-flow-explorer.md` 네 문서를 우선 일독하기를 권합니다.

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
| 환경 | 빌드 및 구동 미수행. macOS 26.6.2, Darwin 25.6 환경에서 저장소 클론과 문서 및 코드 정적 분석, 이미지 추출만 수행. GIF 프레임 추출은 `uv run --with pillow`, 자체 대응 도식 캡처는 Playwright 1.63.0(`tools/capture.py html`) 사용 |
| 미실행 사유 | .NET 10 SDK 및 Docker(Neo4j 5.15.0과 빌드 시 GitHub에서 cobol-rekt v0.1.0-RC6을 내려받는 파서 컨테이너), Azure OpenAI 키나 `az login` 또는 GitHub Copilot 인증 요구, 모델 토큰 소비 및 빈 `source/` 폴더를 채울 외부 COBOL 예제 필요 |
| 라이선스 및 스타 | MIT, 스타 237개, 포크 104개 (2026-12-01 기준, 정식 릴리스 없음, `pre-dotnet-tooling` 단일 태그 존재, CHANGELOG 최신 2026-03-17 자 3.0.0 및 Unreleased) |
| 분석 커밋 | `8a876dd` (2026-11-19, "Ship source/ empty with its own .gitignore (#233)") |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/legacy-modernization-agents`: 70MB, depth 1, 3.2초 소요 |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/legacy-modernization-agents` 총 2.9MB: 캡처 및 공식 이미지 8개가 든 `shots/`, 메타데이터 및 코드 줄 수 집계 파일 2개가 든 `logs/`, 도식 원본 `diagram/fe-mapping.html`, 추출 스크립트 `scripts/gif_frames.py`, 출처 기록 `image-sources.txt` |
| 폴더 밖에 남은 것 | 공용 `~/.cache/uv` 내 Pillow 및 Playwright 1.63.0 캐시와 세션 임시 폴더의 GIF 프레임 외 없음, 설치 패키지나 컨테이너 및 상주 프로세스 없음 |
| 이미지 출처 | 커밋 8a876dd 기준 MIT 라이선스 공식 자료 인용: 라이트 인포그래픽 4종인 `official-big-picture.png`([docs/framework-end-to-end-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/framework-end-to-end-v2.png)), `official-ai-loop.png`([docs/ai-loop-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/ai-loop-v2.png)), `official-parse-gate.png`([docs/end-2-end-01-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/end-2-end-01-v2.png)), `official-proven-to-java.png`([docs/end-2-end-02-v2.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/end-2-end-02-v2.png)) 및 다크 전용 포털 캡처 3종인 `official-emc-overview.png`([docs/images/estate-mission-control-overview.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/estate-mission-control-overview.png)), `official-emc-slice.png`([docs/images/estate-mission-control-slice.png](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/estate-mission-control-slice.png)), `official-ast-explorer-frame.png`([docs/images/ast-explorer-raw-ast.gif](https://github.com/Azure-Samples/Legacy-Modernization-Agents/blob/8a876dd0b07606080cae22bf1db4e8a58926a976/docs/images/ast-explorer-raw-ast.gif) 162번 프레임). `own-fe-mapping.png`는 직접 제작했으며 전체 목록은 `work/legacy-modernization-agents/image-sources.txt`에 기록함 |
| 미확인 항목 | 실제 파싱 및 변환 소요 시간과 산출물 품질, 포털 런타임 구동 및 실제 네트워크 바인딩 동작, 공식 도식 내 Bank-of-Z 32/32 및 CardDemo 41/44 수치 재현, 저장소 미포함 3270 데모 앱, 문서상 `Microsoft.Agents.AI` 표기와 실제 csproj 불일치 배경, 구형 문서의 Not ported 표기와 현행 `ParityRepairAgent` 간 이력 |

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
