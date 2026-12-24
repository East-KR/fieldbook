---
name: 2026-12-04-context-engineering-skills
description: "원문 글: Agent-Skills-for-Context-Engineering, 평가 점검표로는 유용하나 인용 수치는 재확인 필수. 코딩 절차가 아니라 에이전트 설계 시 참고할 지식을 20개 스킬로 정리한 MIT 라이선스 저장소입니다. 컨텍스트 저하와 압축, 메모리, 멀티 에이전트, 평가 설계를 포괄합니다."
metadata:
  type: "article"
  title: "Agent-Skills-for-Context-Engineering, 평가 점검표로는 유용하나 인용 수치는 재확인 필수"
  date: "2026-12-04"
  repo: "muratcankoylan/Agent-Skills-for-Context-Engineering"
  tags: ["AI", "에이전트 스킬", "에이전트 메모리", "LLM 평가"]
  reading_minutes: 28
  byline: "github.com/muratcankoylan/Agent-Skills-for-Context-Engineering 읽는 데 28분 v2.6.0, 커밋 9f062ca (2026-11-26)"
  human_page: "../../site/2026-12-04-context-engineering-skills.html"
---

# Agent-Skills-for-Context-Engineering, 평가 점검표로는 유용하나 인용 수치는 재확인 필수

코딩 절차가 아니라 에이전트 설계 시 참고할 지식을 20개 스킬로 정리한 MIT 라이선스 저장소입니다. 컨텍스트 저하와 압축, 메모리, 멀티 에이전트, 평가 설계를 포괄합니다.

## 요약

컨텍스트 저하와 압축, 메모리, 멀티 에이전트, 평가 등 에이전트 아키텍처 설계 지식을 20개 스킬로 정리한 MIT 저장소입니다. 동일한 사내 문서 참조 에이전트 설계 과제를 유무스킬 조건으로 비교한 결과 기본 구조는 같았으나 스킬 세션이 소거 실험과 운영 지표를 더 촘촘히 채웠습니다.

**판정: 설계 누락 항목 점검표로 유용하나 인용 수치는 원문 대조 필수** 에이전트 및 RAG 아키텍처의 평가와 운영 기준을 보완하는 체크리스트로 효과가 있습니다. 단 본문 수치 7건 중 4건이 1차 원문과 달랐고 미검증 표현이 설계안으로 그대로 옮겨졌으므로 숫자는 원문 확인 후 인용해야 합니다.

### 점진적 스킬 열람부터 설계안 반영 및 원문 검증 흐름

1. **상시 설명 줄 노출**: 세션 시작 시 20개 스킬의 요약 설명 1,650토큰만 컨텍스트에 실립니다.
2. **연관 스킬 선별 열람**: 설계 과제를 받은 B 세션이 8개 SKILL.md 전문 약 24,500토큰을 골라 읽었습니다.
3. **평가 및 운영 항목 보강**: 소거 실험, 저하 임계치, 이종 판정 모델 기준이 설계서에 추가되었습니다.
4. **인용 수치 1차 원문 대조**: 원문에 없는 계단식 저하 표현까지 복제되므로 외부 인용 전 원문 확인이 필요합니다.

### 실행 도구가 아닌 설계 지식 스킬이 아키텍처 품질을 높이는지 검증했습니다

프로세스를 직접 띄우는 기존 컨텍스트 도구들과 달리 이 저장소는 에이전트 설계 원칙 자체를 마크다운 스킬 20개로 묶어 두고 설계 질의 시 참조하게 합니다.

스타 18,483개 저장소의 지식이 실제 설계 산출물을 얼마나 개선하는지와 본문이 인용한 학술 및 기술 수치가 1차 원문과 일치하는지 두 가지를 검증했습니다.

**검증 질문 1: 설계 품질 변화**

- 동일 모델에 사내 문서 수백 개 참조 에이전트 설계 부여
- 무스킬 A와 20개 스킬 목록 B를 1회씩 실행해 블라인드 채점

**검증 질문 2: 인용 근거 정합성**

- 스킬 본문에 수치가 명시된 핵심 주장 7건 추출
- arXiv 원본 논문 PDF 및 기업 기술 블로그 원문과 직접 대조

### 20개 스킬과 56개 주장 원장을 갖췄으나 초기 근거 일부는 2차 사본을 가리킵니다

기초, 구조, 운영, 방법론, 인지 모델 5개 영역의 스킬 20개와 함께 `researcher/claims/index.jsonl`에 56개 주장의 출처와 강도, 검토일을 기록하는 독창적인 체계를 갖추고 있습니다.

다만 secondary 등급 근거 다수가 원본 논문 대신 내부 `docs/` 폴더의 블로그 사본이나 출처 URL 없는 AI 리서치 요약 문서를 참조하고 있었습니다.

- 20 개: 정규 설계 지식 스킬 수, 분량 63줄~409줄
- 73,153 토큰: `o200k_base` 기준 20개 SKILL.md 전체 본문 합계
- 1,650 토큰: 세션 시작 시 상시 노출되는 설명 줄 합계
- 56 건: 주장 원장 등록 건수: primary 39, secondary 16, derived 1

### 루트 SKILL.md 때문에 CLI 설치 시 `--full-depth`와 이름 선별이 필요합니다

플러그인 매니페스트에는 순수 마크다운 스킬만 등록되어 있고 훅이나 네트워크 호출은 없습니다.

루트에 안내용 SKILL.md가 놓여 있어 skills CLI 기본 실행 시 1개만 잡히며 `--full-depth` 추가 시 예제와 템플릿까지 26개가 검색되므로 정규 20개만 골라 설치해야 합니다.

*[그림] skills CLI 기본 탐색에서는 루트 SKILL.md 1개만 인식되며 --full-depth 지정 시 전체 26개가 표시됩니다.*

### 동봉된 파이썬 스크립트 12개는 시연용 의사코드이며 2개는 예외로 중단됩니다

`python3 -I`로 12개 스크립트를 개별 실행한 결과 8개는 바로 돌았고 2개는 의존성 및 인자 추가 후 실행되었으나 2개는 기본 데모 코드 자체가 런타임 오류로 멈췄습니다.

정상 종료된 평가 스크립트 역시 LLM 판정부가 스텁으로 비워져 있어 실측 도구가 아닌 개념 예시 코드로 이해해야 합니다.

1. **8개 즉시 통과**: 표준 라이브러리만으로 데모 루틴이 끝까지 실행되었습니다.
2. **2개 조건부 실행**: numpy 추가 또는 필수 CLI 단계 인자 전달 후 동작했습니다.
3. **2개 런타임 예외**: `None` 참조와 문자열 포맷 중괄호 충돌로 데모가 중단되었습니다.

### 3계층 설계 골격은 같았고 스킬 세션은 평가 및 운영 설계를 정교하게 채웠습니다

무스킬 A와 스킬 B 모두 상시 주입, 작업 시작 결합, 온디맨드 검색의 3계층 구조와 경로 기반 자동 트리거 표, 문서 권위 등급을 동일하게 도출했습니다.

차이는 검증 설계에서 갈렸는데 8개 스킬을 읽은 B만 7개 구성 요소 소거 실험, 컨텍스트 점유율별 저하 실험, 이종 판정 모델, 캐시 일괄 편집 원칙을 빠짐없이 포함했습니다.

*[그림] 두 세션이 산출한 설계서의 목차 비교로 기본 순서는 같고 B에 도구 설계와 실행 흐름, 스키마 부록이 더 붙어 있습니다.*

### 두 채점 모두 B가 앞섰으나 스킬의 미검증 표현도 출처 표기와 함께 복제되었습니다

사전 기준표 기반 직접 채점과 스킬명을 가린 블라인드 채점 모두 측정 설계가 탄탄한 B에 더 높은 점수를 주었으며 토큰은 B가 1.58배를 썼습니다.

동시에 B 설계안에는 원문에 없는 계단식 성능 저하라는 문구가 스킬 이름을 출처로 달고 그대로 삽입되어 미검증 내용 전이 현상도 함께 확인되었습니다.

- 10 → 11 점: 12점 만점 기준 1차 직접 채점, 무스킬 A 대 스킬 B
- 8 → 11 점: 블라인드 하위 세션 채점 결과, 무스킬 A 대 스킬 B
- 1.58 배: 스킬 열람으로 증가한 세션 토큰 비율: 91,864 대 145,137

### 정량 주장 7건을 원문과 대조한 결과 최근 스킬 3건만 맞고 초기 4건은 달랐습니다

arXiv 논문과 공식 블로그 원문을 직접 열어 대조하자 최신 스킬의 압축 프로파일링 수치와 RULER 결과 등 3건은 정확했으나 초기에 작성된 기본 스킬의 4건은 원문과 어긋났습니다.

2차 요약 문서를 거치며 수치가 부풀거나 증감 방향이 뒤집힌 사례들이므로 아키텍처 점검표로만 활용하고 숫자는 반드시 1차 출처를 확인해야 합니다.

**1차 원문과 일치한 주장 3건**

- RULER 벤치마크: 32K 구간에서 절반의 모델만 성능 유지
- Factory 압축 점수 3.70, 3.44, 3.35: 수치는 맞으나 자체 평가 맥락 생략
- 최신 모델별 압축 축소 배율 및 재열람률: 논문 수치와 정확히 일치

**1차 원문과 달랐던 주장 4건**

- 중간 위치 회상 10~40% 하락: 원문에 없는 AI 요약본 유래 수치
- 단일 방해 문서의 step function 저하: 원문에 없는 임의 수사
- 초기 감독형 구조 50% 성능 저조: 원문 50% 개선의 역산 오류
- 멀티 에이전트 15배 토큰: 단일 에이전트가 아닌 일반 채팅 대비 수치

### 검증 결과 요약

**된 것**

- 소거 실험과 저하 실험, 이종 판정 모델 등 누락되기 쉬운 평가 설계를 보강함
- 발동 경계가 명확해 20개 중 과제에 부합하는 8개 문서만 선별 열람함
- 훅이나 외부 네트워크 호출이 없는 순수 문서여서 폴더 복사로 안전하게 설치됨

**안 된 것과 아쉬운 점**

- 초기 스킬의 정량 주장 7건 중 4건이 원문과 다르고 설계안으로 그대로 전이됨
- 루트 SKILL.md로 인해 skills CLI 기본 실행 시 1개만 잡혀 수동 선별이 필요함
- 동봉된 파이썬 스크립트 12개 중 2개가 데모 예외로 멈추고 판정부가 비어 있음

### 도입 적합 상황

**적합한 경우**

- 사내 에이전트나 RAG 시스템 설계서의 평가 및 운영 누락 항목을 점검할 때
- 팀 기술 문서를 에이전트 친화적인 계층 구조로 재편하려 할 때

**맞지 않는 경우**

- 원문 재확인 없이 스킬 속 벤치마크 숫자를 공식 발표나 보고서에 인용할 때
- 단발성 짧은 코딩 질문 위주여서 수만 토큰의 참조 문서 열람이 부담될 때

### 활용 시나리오

- **에이전트 및 RAG 컨텍스트 설계안을 리뷰할 때** [직접 확인]: 기본 구조 도출보다는 소거 실험과 운영 경보선 같은 검증 빈칸을 메우는 점검표로 실질적인 효과를 확인했습니다.
- **상시 컨텍스트 부담 없이 필요한 지식만 넣을 때** [아이디어]: 20개 전체 대신 압축, 최적화, 파일 시스템, 메모리, 평가 5개 핵심 스킬만 로컬 `.claude/skills/`에 복사해 쓰는 구상입니다.
- **사내 가이드와 API 명세를 에이전트용으로 구조화할 때** [아이디어]: 문서 지도와 요약 카드, 원문 섹션 참조, 권위 및 폐기 상태 메타데이터 조합을 사내 문서 표준으로 차용할 수 있습니다.
- **수치가 포함된 사내 기술 스킬의 출처를 관리할 때** [아이디어]: `claims/index.jsonl` 원장 구조를 빌려 오되 2차 사본 오류를 막기 위해 1차 원문 직접 검증 단계를 필수로 넣어야 합니다.

### 설치 전 확인 사항

- [낮음] 유지보수용 `researcher/orchestration/launchd/install.sh`는 10분 주기 외부 수집 작업을 등록하므로 일반 사용자는 실행하지 말아야 합니다.
- [낮음] `docs/` 폴더 내 외부 기업 블로그 전문 사본들은 원저작권이 별도 존재하므로 재배포 시 주의해야 합니다.

### 실무 활용도가 높은 핵심 5개 스킬만 선별 복사하는 절차

상시 설명 줄 부담을 줄이기 위해 이번 설계 과제에서 핵심 역할을 한 5개 폴더만 프로젝트에 복사합니다.

```
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
mkdir -p .claude/skills
cp -R Agent-Skills-for-Context-Engineering/skills/{context-compression,context-optimization,filesystem-context,memory-systems,evaluation} .claude/skills/
```

## 세 줄 요약

- 스킬 20개와 예시 스크립트 12개, 예제 7개, 근거 원장을 관리하는 `researcher/` 디렉터리로 구성됩니다. 전체 SKILL.md 합계는 73,153토큰이고 세션 시작 시 상시 노출되는 설명 줄 합계는 1,650토큰입니다. 플러그인에는 순수 스킬만 등록되어 훅이나 텔레메트리가 없으며 skills CLI 기본 탐색에서는 루트 SKILL.md 하나만 인식되므로 `--full-depth` 옵션을 줘야 하위 20개가 설치됩니다.
- 사내 문서 수백 개를 참조하는 코딩 에이전트의 컨텍스트 아키텍처 설계를 무스킬 세션과 20개 스킬 목록 제공 세션에 각각 1회씩 맡겼습니다. 전체 골격은 유사했으나 스킬 세션은 SKILL.md 8개를 읽은 뒤 구성 요소 소거 실험, 컨텍스트 저하 실험, 타 계열 판정 모델 운영까지 평가 설계를 훨씬 촘촘하게 작성했습니다. 사전 정의 기준 채점은 10점 대 11점, 블라인드 채점은 8점 대 11점이었으며 토큰은 스킬 세션이 1.58배를 소모했습니다.
- 스킬 본문에 인용된 정량 주장 7건을 원본 논문 및 블로그와 직접 대조한 결과 3건만 일치했고 4건은 원문과 달랐습니다. 특히 원문에 없는 계단식 저하라는 표현은 스킬 세션 설계안에 출처 표기와 함께 그대로 전이되었습니다. 에이전트 및 RAG 설계의 누락 항목 점검표로는 유용하나 수치를 공식 문서에 인용할 때는 반드시 원문을 재확인해야 합니다.

앞서 Fieldbook에서는 컨텍스트 효율화를 다루는 실행 도구들을 여럿 검증했습니다. 문서를 위키로 증류하는 [knowledge-wiki](2026-12-02-knowledge-wiki.html), 도구 결과를 샌드박스에 격리하는 [코드 모드](2026-12-02-code-mode.html), 세션 이력을 적재하는 [agentmemory](2026-12-01-agentmemory.html), 페이로드를 압축하는 [Headroom](2026-12-01-headroom.html), 다중 에이전트를 조율하는 [Paperclip](2026-12-01-paperclip.html) 모두 실제 프로세스를 띄워 정량 계측한 사례였습니다.

반면 이 저장소는 실행 도구가 아니라 에이전트 아키텍처 설계 원칙 자체를 스킬 문서로 묶어 두고 설계 질의 시 에이전트가 참조하게 만듭니다. 스타 18,483개를 기록한 인기 저장소인 만큼 실제 설계 산출물의 완성도가 높아지는지, 그리고 본문이 인용한 연구 수치가 원문과 부합하는지 두 가지를 집중 검증했습니다.

UI 구현 워크플로를 바꾸는 도구가 아니므로 공통 예제의 기능 코딩 대신 컨텍스트 설계 과제를 부여하고 세션 실행 전 사전 채점 기준표를 먼저 확정했습니다.

## 20개 설계 지식 스킬과 근거 원장 디렉터리 구성

Muratcan Koylan이 2025년 12월 21일 개설해 2026년 11월 27일까지 개정한 20MB 규모 저장소이며 최상위 디렉터리는 다섯 개입니다. `skills/` 아래 핵심 스킬 20개, `examples/` 아래 적용 예제 7개, `researcher/` 아래 외부 연구를 스킬 개정으로 연결하는 파일 기반 검증 체계, `docs/` 아래 배경 문서 사본, `template/` 아래 신규 스킬 양식이 배치되어 있고 루트에도 전체 안내용 `SKILL.md`가 놓여 있습니다.

공식 README는 전체 스킬을 다섯 영역으로 분류하며 각 묶음의 핵심 주제는 다음과 같습니다.

| 영역 | 포함 스킬 | 다루는 설계 지식 |
| --- | --- | --- |
| 기초 원리 | `context-fundamentals`, `context-degradation`, `context-compression` | 컨텍스트 구성 요소와 유한한 주의 예산, 중간 손실과 오염 및 산만, 상충 같은 저하 패턴, 장기 세션 구조화 요약 |
| 아키텍처 | `multi-agent-patterns`, `long-horizon-prompting`, `memory-systems`, `tool-design`, `filesystem-context`, `hosted-agents` | 감독형과 스웜 및 계층형 토폴로지, 장기 실행 과제 명세, 세션 간 메모리 계층, 도구 스키마 및 오류 설계, 파일 시스템 오프로딩, 원격 격리 샌드박스 |
| 운영 및 검증 | `context-optimization`, `self-managed-context`, `compaction-control-profiling`, `latent-briefing`, `evaluation`, `advanced-evaluation`, `harness-engineering`, `instruction-surface-security`, `self-improvement-loops` | 관찰 마스킹과 캐시 및 예산 통제, 모델 자율 컨텍스트 편집, 압축 위임 프로파일링, KV 캐시 공유, 정량 평가와 LLM 판정기, 자율 루프 잠금 및 롤백, 자동 로드 지시 파일 보안 |
| 개발 방법론 | `project-development` | LLM 적합 과제 판별, 단계별 파이프라인 분할, 토큰 비용 산정 |
| 인지 모델 | `bdi-mental-states` | RDF 온톨로지 지식을 믿음, 욕구, 의도 기반 BDI 에이전트 상태로 변환 |

개별 SKILL.md 분량은 최단 63줄인 `instruction-surface-security`부터 최장 409줄인 `advanced-evaluation`까지 분포합니다. 문서 구조는 발동 조건과 타 스킬 이관 경계, 핵심 개념, 세부 기법, 코드 예시, 실무 지침, 흔한 함정인 Gotchas, 참고 문헌 순으로 통일되어 있습니다. 예컨대 `context-fundamentals`는 기초 개념만 다루고 실제 주의 분산 디버깅은 `context-degradation`으로 넘기도록 명시해 역할 중첩을 막습니다.

### 주요 스킬 본문이 제시하는 핵심 설계 원칙

`context-fundamentals`는 컨텍스트를 무한 저장소가 아닌 유한한 주의 예산으로 취급하라는 명제에서 출발해 핵심 제약을 프롬프트 선두와 말미에 배치하고 이름과 요약만 먼저 노출하는 점진적 공개인 progressive disclosure 및 점유율 70~80% 시점의 선제 압축을 권고합니다. `context-degradation`은 품질 저하 원인을 lost-in-middle, poisoning, distraction, confusion, clash 다섯 가지로 분류하고 실측된 성능 저하 시작점의 70% 구간에서 압축을 걸도록 안내합니다. `context-compression`은 단일 호출 단가가 아닌 과제 완수당 총토큰인 tokens-per-task를 지표로 삼고 매번 전체를 재요약하는 대신 잘려 나간 구간만 기존 요약에 병합하는 고정 반복 요약인 anchored iterative summarization과 수정 파일 추적 목록인 artifact trail의 별도 분리를 지시합니다.

`memory-systems`는 Mem0, Zep/Graphiti, Letta, Cognee, LangMem과 평문 파일 시스템을 비교한 뒤 검색 요구사항을 충족하는 가장 단순한 계층부터 채택하라고 결론짓습니다. `multi-agent-patterns`는 서브에이전트의 존재 이유를 조직 직제 모사가 아닌 컨텍스트 격리로 정의하며 `evaluation`은 결정론적 검증, 층화 평가셋, 이종 모델 판정기와 함께 운영 합격률 경보선을 0.85 주의, 0.70 위험으로 제시합니다.

### 주장 ID와 출처 등급을 추적하는 researcher 원장 구조

저장소에서 가장 독창적인 영역은 `researcher/`입니다. `researcher/claims/index.jsonl` 파일에 총 56개 정량 및 정성 주장이 출처 URL, 근거 강도, 시효 변동성, 최종 검토일과 함께 등록되어 있으며 등급별로는 primary 39건, secondary 16건, derived 1건입니다. 스킬 본문에는 `(claim-context-degradation-lost-middle-ruler)` 형태로 고유 ID가 태깅되어 있고 4개 모델 대상 50문항 스킬 라우팅 벤치마크와 상태 기계 스크립트도 포함되어 있습니다. 단 secondary 등급 근거 상당수는 1차 논문이 아니라 `docs/` 내부에 복사해 둔 LangChain, Anthropic, Manus, Vercel 블로그 전문 사본이나 `source_url: No`로 표기된 AI 리서치 요약본인 `claude_research.md`, `gemini_research.md`를 가리키고 있어 후술할 수치 괴리의 원인이 되었습니다.

### 플러그인 매니페스트와 백그라운드 스크립트 보안 점검

공식 설치 안내는 Claude Code의 `/plugin marketplace add` 등록 후 `/plugin install context-engineering@context-engineering-marketplace`를 실행하거나 Cursor 및 Codex용 `.plugin/plugin.json`, 또는 `.claude/skills/`와 `.agents/skills/` 수동 복사를 제시합니다. 호스트 설정 보호를 위해 전역 플러그인 설치는 수행하지 않았습니다.

매니페스트 확인 결과 플러그인에는 순수 마크다운 스킬 20개만 등록되어 있고 훅, 슬래시 명령, MCP 서버는 전혀 없습니다. 스킬 하위 12개 파이썬 스크립트 역시 외부 네트워크나 서브프로세스를 호출하지 않으며 numpy를 쓰는 `memory_store.py` 외에는 모두 표준 라이브러리만 사용합니다. 유일한 네트워크 코드는 저장소 유지보수용 `researcher/orchestration/launchd/install.sh`로 실행 시 `~/Library/LaunchAgents`에 10분 주기 `loop_step.py --allow-fetch` 수집 작업을 등록하나 일반 스킬 사용자와는 무관합니다.

## 격리 환경에서 수행한 CLI 설치, 데모 구동, 설계 A/B 비교

검증 환경은 Apple M5 Pro 맥, macOS 26.6.2, Node 22.23.3, Python 3.14.7입니다. 원본은 `repos/context-engineering-skills`에 클론하고 산출물은 `work/context-engineering-skills`에 기록했으며 하위 세션용 앱 사본은 도구명 노출을 막기 위해 `work/_arms/` 아래 무작위 폴더명으로 격리했습니다.

### 루트 SKILL.md 때문에 기본 탐색에서 1개만 잡히는 skills CLI 동작

React 19.3.1 및 Vite 8.3.8 기반 공통 예제 order-admin 사본에서 가짜 HOME과 텔레메트리 비활성 환경변수를 씌워 skills CLI 탐색 목록을 먼저 확인했습니다.

```
W=~/Desktop/Dev/OSS/work/context-engineering-skills
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list
```

*[그림] 옵션 없는 기본 탐색에서는 최상위 루트 SKILL.md인 context-engineering-collection 단 하나만 검색되었습니다, 터미널 스피너 재출력 줄만 정리한 실제 로그.*

저장소 루트에 `SKILL.md`가 존재하면 skills CLI가 하위 디렉터리 순회를 멈추기 때문입니다. 모든 하위 폴더를 탐색하는 `--full-depth` 플래그를 추가하자 총 26개가 검출되었습니다. 정규 스킬 20개에 루트 안내 스킬, `template/`의 `skill-template`, 그리고 `examples/` 내부 예제 스킬 4개인 `book-sft-pipeline`, `digital-brain`, `reasoning-trace-optimizer`, `comprehensive-research-agent`가 합산된 숫자여서 매니페스트와 동일한 정규 20개만 이름으로 지정해 설치했습니다.

```
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering \
    --full-depth --agent claude-code --skill advanced-evaluation bdi-mental-states … tool-design -y
```

*실행 결과*

```
◇  Found 26 skills
│
●  Selected 20 skills: advanced-evaluation, bdi-mental-states, compaction-control-profiling, context-compression, …
…
elapsed=2s
```

2초 만에 `.claude/skills/` 아래 총 1.1MB 규모의 20개 폴더와 커밋 `9f062ca…` 해시가 기록된 `skills-lock.json`이 생성되었으며 원본과 바이트 단위로 일치했습니다. CLI 출력 표기만 `./.agents/skills/…`로 찍히고 실제 파일은 `.claude/skills`에만 생성되었으며 가짜 HOME에는 npx 캐시 9.1MB만 남았습니다.

컨텍스트 점유 규모를 가늠하기 위해 `o200k_base` 인코더로 전체 토큰 수를 계측했습니다, 실제 Claude 토크나이저와는 소폭 차이가 있습니다.

*실행 결과*

```
skill                            desc_line  SKILL.md all_files
context-fundamentals                   126      3183      8528
context-degradation                     46      3479     10084
context-compression                     48      3550     12131
memory-systems                          69      3294     11589
long-horizon-prompting                 155      6677     18401
…
TOTAL                                 1650     73153    209966
```

세션 시작 시 상시 적재되는 20개 스킬 설명 줄 합계는 1,650토큰이며 개별 본문은 평균 약 3,600토큰이어서 서너 개만 열람해도 1만 토큰을 넘깁니다. 저장소 스스로도 자신이 가르치는 점진적 공개 원칙을 따르고 있으며 라우팅 조건을 설명에 길게 적은 `compaction-control-profiling`이 179토큰으로 가장 길었습니다.

### 동봉된 12개 파이썬 의사코드 스크립트 실행 점검

12개 스킬 하위에 포함된 `scripts/` 파이썬 파일들을 작업 폴더에서 `python3 -I`로 개별 구동해 보았습니다. 공식 문서는 이를 환경 독립적인 파이썬 의사코드로 소개합니다.

*실행 결과*

```
===== context-compression/compression_evaluator.py
__exit=0 secs=0.03
Strongest dimension: artifact_trail
===== hosted-agents/sandbox_manager.py
__exit=1 secs=0.06
AttributeError: 'NoneType' object has no attribute 'current_user' and no __dict__ for setting new attributes
===== memory-systems/memory_store.py
__exit=1 secs=0.03
ModuleNotFoundError: No module named 'numpy'
===== project-development/pipeline_template.py
__exit=2 secs=0.04
pipeline_template.py: error: the following arguments are required: stage
===== tool-design/description_generator.py
__exit=1 secs=0.03
KeyError: '\n  "error"'
```

12개 중 8개는 무수정 상태로 끝까지 실행되었습니다. `memory_store.py`는 numpy 추가 후 통과했고 `pipeline_template.py`는 필수 단계 인자를 받는 CLI 구조였습니다. 반면 나머지 2개는 기본 데모 코드 자체가 런타임 예외로 중단되었습니다. `sandbox_manager.py`는 샌드박스 객체 대신 `None`이 전달된 상태에서 사용자 지정 메서드를 호출해 멈췄고 `description_generator.py`는 중괄호가 포함된 문자열에 `str.format`을 호출해 실패했습니다.

정상 종료된 스크립트들도 실제 평가 엔진은 아닙니다. 예컨대 `compression_evaluator.py`는 상단 주석에 LLM 판정 호출이 시연용 스텁으로 대체되어 있음을 명시하고 있어 데모 실행 시 본문 이론과 정반대로 artifact trail 차원이 최고점으로 출력됩니다. 한편 저장소 자체 무결성 도구인 `validate_repo.py --strict`는 오류 및 경고 0건으로, `skill_health.py`는 20개 전원 0.800~1.000 정상 등급으로 통과했습니다.

### 사내 문서 수백 개 참조 에이전트 설계 과제의 유무스킬 A/B 비교

검증 과제는 이 저장소의 핵심 주제에 맞춰 대상 웹앱을 담당할 코딩 보조 에이전트가 사내 기술 문서 수백 개를 참조해야 할 때의 컨텍스트 아키텍처 설계로 정했습니다.

```
이 저장소(order-admin)를 맡을 코딩 보조 에이전트를 만들려고 해요. 이 에이전트는 코드베이스와 함께
사내 문서 수백 개(디자인 시스템 가이드, API 명세, 코딩 규칙, 장애 회고, 회의록 등, 다 합치면 수백만
토큰)를 참고해야 해요. 이 에이전트의 컨텍스트 구성을 설계해 주세요. 무엇을 항상 넣고 무엇을 필요할 때
불러올지, 메모리와 요약 전략, 그리고 이 설계가 잘 되는지 평가하는 방법까지 정해 주세요.
설계안은 `docs/agent-context-design.md`에 써 주세요.
```

동일 모델인 Claude Opus 5.5 독립 하위 세션 둘을 동시에 기동해 런타임 동작을 모사했습니다. 폴더 외부 열람 금지, `npx vite build`까지만 확인, 웹 검색 금지, 로컬 `.claude/skills` 외 외부 자산 참조 금지를 공통 규칙으로 부여했습니다. 무스킬 A 세션에는 사용 가능 스킬 없음을 전달했고 스킬 B 세션에는 20개 스킬의 `- 이름: 설명` 목록과 관련 SKILL.md 선행 열람 지시를 전달했으며 두 세션 모두 추가 질문 없이 단일 턴에 설계서를 완성했습니다.

실행 전 `logs/30-rubric.txt`에 구체성, 트레이드오프, 측정 방법, 사실 정합성 4개 항목 각 0~3점 만점 기준표를 확정했습니다. 1차 직접 채점 후 세 번째 독립 하위 세션을 띄워 블라인드 채점을 수행했습니다. 문서 이름을 무작위로 X와 Y로 가리고 B 문서 내 머리말과 괄호 등 스킬명이 노출된 12곳을 모두 제거한 채 저장소 실제 파일 대조 권한을 부여해 채점하게 했습니다.

|  | A, 스킬 없음 | B, 스킬 20개 목록 제공 |
| --- | --- | --- |
| 소요 시간 및 도구 호출 | 408.8초, 5회 | 399.1초, 19회 |
| 하위 세션 소비 토큰 | 91,864 | 145,137, 1.58배 |
| 실제 열람한 스킬 | 없음 | SKILL.md 8개 전문 약 24,500토큰, `tool-design` 120줄, 하위 참조 일부 |
| 산출 설계서 분량 | 436줄, 15,941자, 8,645토큰 | 570줄, 22,567자, 11,617토큰 |
| 1차 직접 채점: 구체성 / 트레이드오프 / 측정 / 정합성 | 3 / 2 / 2 / 3 = 10 | 3 / 3 / 3 / 2 = 11 |
| 블라인드 세션 채점 | 3 / 2 / 2 / 1 = 8 | 3 / 2 / 3 / 3 = 11 |

B 세션은 목록을 확인한 직후 과제와 직결되는 `context-optimization`, `filesystem-context`, `memory-systems`, `context-compression`, `evaluation`, `context-degradation`, `context-fundamentals`, `instruction-surface-security` 8개 전문을 선별 열람했습니다. 한편 A 세션은 세 번째 호출에서 `ls -a ~ >/dev/null` 명령을 1회 실행한 뒤 출력은 폐기했다고 응답에서 자진 보고해 경로 제한 규칙 위반으로 기록했습니다.

*[그림] 두 세션이 작성한 설계안의 소제목 목차를 나란히 비교한 화면입니다. 계층 분리, 문서 전처리, 메모리, 압축, 평가로 이어지는 핵심 뼈대는 거의 일치하며 B 설계안에 도구 설계와 단일 작업 흐름, 스키마 부록이 추가되어 있습니다.*

### 스킬 없이도 동일하게 도출된 3계층 구조와 트리거 맵 설계

두 산출물을 대조해 보면 아키텍처의 큰 줄기는 스킬 유무와 무관하게 수렴했습니다. 양쪽 모두 200K 컨텍스트 창을 전제로 상시 주입되는 `AGENTS.md` 및 문서 지도 계층, 작업 착수 시 결합되는 계층, 필요 시 검색으로 가져오는 계층의 3단 구조를 채택했습니다. 에이전트는 자신이 모르는 규칙의 존재 자체를 검색하지 못한다는 문제의식도 동일해 파일 경로와 키워드 기반 자동 트리거 표로 장애 회고 교훈 카드를 강제 주입하도록 설계했습니다, A는 `docs/agent/context-map.yaml`, B는 `.agent/triggers.yaml` 명명.

문서 정규화와 평가 기본 틀도 흡사했습니다. 문서별 권위 등급과 현행 및 폐기 상태, 해시를 부여해 폐기 문서를 기본 검색에서 제외하고 한국어 형태소 분석기가 결합된 하이브리드 검색을 제안했으며 A는 구체적으로 OpenSearch 및 Elasticsearch의 nori 분석기를 명시했습니다. 원문 사본을 메모리에 중복 적재하지 않고 단일 사실과 근거 링크만 PR 승인 방식으로 기록하는 원칙, 목표와 제약 원문 및 수정 파일과 결정을 분리 보존하는 구조화 압축, 무문서 대 전체 주입 대 단순 검색 대 제안 구조를 맞비교하고 사람 채점 30건으로 판정 모델을 보정하며 프롬프트 인젝션 문서를 테스트셋에 넣는 구성까지 모두 공통으로 도출되었습니다.

### 스킬 열람으로 B 설계안에만 추가된 정량 운영 및 평가 항목

유의미한 격차는 평가 실험의 정교함과 운영 임계치 설정에서 벌어졌으며 추가된 요소 대부분이 B가 읽은 SKILL.md 문구와 직접 대응되었습니다.

| B 설계안 고유 포함 항목 | 대응하는 원본 스킬 구절 |
| --- | --- |
| 점유율 60% 관찰 마스킹, 75% 요약 압축, 85% 강제 상한 및 실측 저하 시작점의 70% 재보정 | `context-degradation`: "Set compaction triggers well before the cliff (at 70% of known onset)" |
| 하네스 별도 파일 열람 추적 기록, 압축 후 재열람 비율 지표, 압축 손실 프로브 질문 | `context-compression`: artifact trail, "Track re-fetching frequency", "Evaluate Compression with Probes" |
| 생성 모델과 다른 계열의 판정 모델 지정 및 합격률 0.85 주의, 0.70 위험 운영 경보선 | `evaluation`: "Use a different model family …", "warning (0.85 pass rate) and critical (0.70 pass rate)" |
| 과거 턴 수정이 이후 프롬프트 캐시를 무효화하므로 임계치 도달 시 일괄 편집 수행 | `context-optimization` 내 KV 캐시 무효화 설명 |
| 메모리 데이터를 비신뢰 자료로 격리하고 지시 파일 `AGENTS.md` 수정은 사람 전용으로 제한 | `instruction-surface-security` |
| 7개 핵심 구성 요소를 하나씩 끄는 소거 실험, 컨텍스트 30/50/70/85% 인위적 채움 저하 실험, 50문항 이상 층화 평가셋 | `evaluation`의 층화 보고 및 `context-degradation`의 저하 임계점 실측 지침 |

역으로 A 설계안이 앞선 대목도 있었습니다. A는 대상 예제 저장소 코드에 밀착된 구체적 평가 시나리오 13개와 각 문항별 자동 검증 단언문을 작성했고 단순 검색 대비 우위 과제가 0건이면 자동 카드 계층 자체를 폐기한다는 명확한 철거 조건까지 명시해 저장소 밀착도 면에서는 더 실용적이었습니다.

### 채점 결과 비교와 스킬의 부정확한 표현이 설계안으로 전이된 사례

직접 채점과 블라인드 채점 양쪽에서 B가 우세했습니다. 측정 항목은 두 평가자 모두 다중 소거 실험을 갖춘 B에 3점, 단일 계층 소거만 둔 A에 2점을 부여했습니다. 트레이드오프에서는 가정 실패 시 변경 계획을 표로 정리한 B에 직접 채점 3점을 주었으나 블라인드 채점기는 응답 지연 시간 분석 누락을 지적해 2점을 주었습니다. 사실 정합성에서는 블라인드 채점기가 A의 소스 7개 파일 약 5.7KB 기재를 실제 `src/` 6개 파일 4,881바이트와 다른 오류로 보아 1점으로 깎은 반면, 직접 채점에서는 루트 설정 파일을 합산한 표현으로 참작하고 대신 B 설계안의 아래 문장에서 1점을 감점했습니다.

> 관련 없는 문서 하나만 섞여도 성능이 계단식으로 떨어지고 신구 문서가 함께 들어가면 모델이 임의로 한쪽을 선택합니다, B 설계안 1.2절 및 `context-degradation` 인용.

블라인드 채점기 역시 해당 문장을 출처 미상의 과장 표현으로 지목했습니다. 이 구절은 `context-degradation` 본문의 `the effect follows a step function, not a linear curve` 문장을 그대로 번역해 가져온 것인데 아래 원문 대조에서 확인하듯 실제 인용 대상인 Chroma 보고서에는 존재하지 않는 서술입니다. 스킬 문서에 섞인 미검증 수사가 에이전트 산출물에 공식 근거처럼 복제되는 위험을 잘 보여줍니다.

블라인드 채점기는 양쪽 설계서의 논리적 결함도 정확히 짚어냈습니다. B는 출처 우선순위 표에서 실제 코드를 2순위로 두어 3순위인 현행 규범 문서보다 앞세워 놓고 직후 본문에서는 규범 문서가 코드에 우선한다고 모순되게 서술했으며 기존 `styles.css`에 이미 다수 존재하는 hex 색상값을 위반 0건 합격 조건으로 걸어 모든 과제가 자동 탈락하는 오류를 범했습니다. A는 오타가 없는 실제 h1 주문 조회 제목을 대상으로 오타 수정 평가 문항을 만들었고 통화 단위 키워드 `"원"` 트리거가 원인이나 원문 같은 일반 명사까지 무차별 매칭되는 허점을 남겼습니다. 기존 코드의 `Intl.NumberFormat` 표기를 근거 없이 전역 필수 규칙으로 격상한 실수는 두 세션 공통이었습니다.

이 스킬 묶음은 최신 모델의 기본 아키텍처 방향을 뒤집기보다는 소거 실험, 저하 임계치 측정, 이종 판정 모델, 재열람률, 지시 표면 보안처럼 실무 설계서에서 누락되기 쉬운 검증 항목을 메워 주는 역할을 했으며 그 대가로 1.58배의 토큰을 사용했습니다, 단일 회차 및 동일 모델 판정 한계 포함.

### 스킬 본문의 핵심 정량 주장 7건과 1차 원문 대조 결과

스킬 문서들이 인용한 구체적 수치 주장 7건을 추출해 arXiv 원본 PDF와 기업 기술 블로그 원문을 직접 열어 사실 여부를 검증했습니다.

| 스킬 본문의 정량 주장 | 1차 출처 원문 확인 내용 | 검증 판정 |
| --- | --- | --- |
| `context-degradation` 및 `context-fundamentals`: 중간 배치 정보는 회상 정확도가 10-40% 감소함 | Liu et al., Lost in the Middle TACL 논문: GPT-3.5-Turbo의 다문서 QA 성능이 20% 이상 하락할 수 있다고 서술함. 20개 문서 표에서 GPT-3.5-Turbo는 첫 위치 75.8%, 10번째 53.8%, 끝 위치 63.2%이며 Claude-1.3은 59.9%에서 최저 55.9%, 끝 60.1%로 차이가 작고 U자 곡선은 충분히 큰 모델 조건에서만 관찰됨 | 원문 불일치. 10~40% 수치는 논문 원문에 없으며 저장소 내부 AI 요약본인 `docs/claude_research.md`, `source_url: No`에서 유입됨. 측정 과제도 지시 회상이 아닌 다문서 질의응답임 |
| `context-degradation`: RULER 벤치마크에서 32K 이상을 표방한 모델 중 절반만 32K 구간에서 만족스러운 성능 유지 | RULER COLM 2024 논문: 평가 대상 17개 모델 중 절반만 32K 길이에서 만족스러운 성능을 유지한다고 명시함 | 원문 일치 |
| `context-degradation`: 단일 방해 문서 추가만으로 성능이 저하되며 계단 함수인 step function 형태를 보임 | Chroma Context Rot 2025-07-14 보고서: 단일 방해 문서도 기준선 대비 성능을 낮추고 4개 추가 시 저하가 심화된다고 서술하나 step function 표현은 전혀 등장하지 않음 | 절반만 일치. 계단 함수 표현은 원문과 저장소 주장 원장 및 `docs/` 어디에도 없는 임의 윤색임 |
| `multi-agent-patterns`: 감독형 구조가 초기에는 최적화 버전 대비 약 50% 낮은 성능을 기록함, LangGraph 벤치마크 | LangChain 2025-06-10 블로그: 초기 버전이 저조했고 개선 후 성능이 거의 50% 상승했다고 서술함 | 수치 방향 오역. 개선 후 50% 상승했다면 초기 성능은 개선본 대비 50% 하락이 아니라 약 3분의 2 수준임 |
| `multi-agent-patterns` Gotcha: "Multi-agent runs cost approximately 15x baseline" | Anthropic 2025-06-13 블로그: 단일 에이전트는 일반 채팅 대비 약 4배, 멀티 에이전트는 채팅 대비 약 15× 토큰을 소비함 | 비교 기준 혼동. 원문의 15배는 일반 채팅 대비 배율이어서 단일 에이전트 대비로는 약 3.75배임. 본문 표는 수정되었으나 하단 Gotcha 절에 여전히 15x 문구가 잔존함 |
| `context-compression` 비교표: Anchored Iterative 98.6% 및 3.70점, Regenerative 98.7% 및 3.44점, Opaque 99.3% 및 3.35점 | Factory Research 2025-12-16 글: 자사 방식 3.70점, Anthropic 3.44점, OpenAI 3.35점 및 압축률 98.6/98.7/99.3%, 메시지 36,611건 평가, 전 방식에서 artifact trail 점수가 최저임 | 수치 일치. 단 고유 기업명을 일반 기법명으로 치환했고 특정 벤더가 자사 기법을 경쟁사 대비 자체 채점한 벤치마크라는 맥락이 생략됨 |
| `compaction-control-profiling`: 1회 압축 축소 배율 GPT 6.1 Sol 3.7×, Kimi K3 2.1×, DeepSeek V4 Pro 1.8×, Claude Opus 5.5 1.5× 및 재열람률 19/7/3/14% | arXiv 2611.34147 2026-11-25 논문: 모든 수치가 동일하며 Opus의 14%는 압축 발생 빈도가 극히 낮아 표본 노이즈가 크다는 단서가 함께 기재됨 | 원문 일치. 저장소 주장 원장에 논문 그래프 라벨 18.6%와 본문 반올림 19%의 미세 차이까지 정확히 기록되어 있음 |

원문과 어긋난 4건은 모두 2025년 12월에서 2026년 5월 사이 초기에 작성된 기초 스킬들에 몰려 있었고 1차 원문 대신 `docs/` 내부 사본이나 AI 리서치 요약본을 거치며 변형된 사례였습니다. 반면 최근 추가된 스킬은 arXiv 원문을 직접 검증해 수치가 정확했습니다. 후속 검증 체계인 `researcher/`는 잘 설계되어 있으나 초기 스킬 본문의 소급 정정은 아직 완료되지 않은 상태입니다.

## 기존 Fieldbook 위키 노드들과의 관점 비교

**knowledge-wiki 대조:** 본 저장소의 `filesystem-context`와 `memory-systems`가 강조하는 색인 중심 무복제 원칙과 최소 계층 우선주의는 문서를 출처 기반 마크다운으로 증류해 지도부터 순차 탐색하게 한 knowledge-wiki와 정확히 맞닿아 있습니다. `researcher/claims/index.jsonl` 역시 위키의 `[source | as-of]` 꼬리표와 구조가 유사하나 2차 사본 파일을 근거로 삼은 항목이 섞여 있다는 점이 다릅니다.

**code-mode 대조:** 관찰 마스킹과 파일 오프로딩, 도구 개수 축소까지는 다루지만 도구 실행 결과를 샌드박스 변수에 가두고 최종 집계만 모델에 반환하는 코드 모드 패턴은 20개 스킬 전체에서 다루지 않습니다. 아울러 `context-fundamentals`가 언급한 JSON 직렬화 시 도구 스키마 2~3배 팽창 주장은 별도로 검증하지 않았습니다.

**agent-memory 대조:** `memory-systems`는 Mem0, Zep, Letta, Cognee를 정성 표로 비교하며 평문 파일 시스템부터 시작하라고 권고하고 벤치마크 점수는 일반 서술로 치환해 두었습니다. 앞서 직접 구동해 본 agentmemory 및 agentsview 검증 결론과 방향은 일치하나 자체 실행 실측치는 없습니다.

**context-compression 대조:** 앞서 Headroom 프록시 검증에서 확인했던 에러 원인 줄 유실과 역조회 시 원본 초과 팽창 문제를 본 저장소는 과제당 총토큰 계측, 압축 후 재열람 빈도 감시, 수정 파일 이력 별도 보존이라는 명확한 설계 지침으로 예방합니다. 다만 동봉된 평가 스크립트는 판정 로직이 비어 있어 실제 계측 도구로 바로 쓸 수는 없습니다.

**agent-orchestration 대조:** `multi-agent-patterns`는 서브에이전트를 조직 직함 모사가 아닌 순수 컨텍스트 격리 수단으로 한정해 조직도 기반인 Paperclip과 대척점에 서며 15배 토큰 경고는 일반 채팅 대비 수치임을 감안해 읽어야 합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 스킬 간 발동 조건과 이관 경계가 명확해 하위 세션이 20개 목록 중 과제에 부합하는 8개 문서만 정확히 골라 읽었습니다.
- 설계 평가 및 운영 점검표로서 실질적인 보완 효과를 냈습니다. 구성 요소 소거 실험, 길이별 저하 실험, 이종 판정 모델, 재열람률 지표, 지시 파일 보안 분리가 스킬 본문에서 설계안으로 고스란히 반영되었습니다.
- 훅이나 백그라운드 프로세스, 외부 통신이 전혀 없는 순수 마크다운 묶음이어서 필요한 폴더만 복사해 안전하게 쓸 수 있습니다.
- 최신 추가 스킬은 1차 논문을 주장 단위로 정밀 인용하며 `claims/index.jsonl` 기반의 근거 강도 및 시효 관리 구조는 사내 지식 문서화의 좋은 참고 모델입니다.

### 아쉬운 점과 한계

- 초기 작성된 기본 스킬 내 정량 주장 7건 중 4건이 1차 원문과 달랐고 미검증 표현이 에이전트 설계서에 공식 근거처럼 그대로 전이되었습니다.
- 동봉된 파이썬 스크립트 12개는 시연용 의사코드 수준이어서 2개는 런타임 예외로 멈췄고 평가 스크립트의 판정 로직도 비어 있습니다.
- 루트 SKILL.md 때문에 skills CLI 기본 명령으로는 1개만 잡히고 `--full-depth` 지정 시에는 템플릿과 예제까지 26개가 섞여 나와 수동 선별이 필요합니다.
- 참조 문서 분량이 커서 이번 설계 과제에서 SKILL.md 열람에만 약 24,500토큰을 쓰며 전체 세션 토큰이 1.58배로 증가했습니다.

> **주의: 스킬 본문 수치를 외부 문서에 인용할 때의 원문 대조 필수 주의**
>
> 이 스킬을 읽은 에이전트는 본문의 수치와 비유를 검증된 학술 사실처럼 설계서에 인용합니다. 실제 실험에서도 원문에 없는 계단식 저하 표현이 `(context-degradation)` 출처 꼬리표를 달고 산출물에 삽입되었습니다. 발표 자료나 공식 설계서에 숫자를 옮길 때는 반드시 1차 원문을 직접 대조해야 합니다. 아울러 `docs/` 아래 복사된 외부 기업 블로그 전문들은 원저작물 권리가 별도 존재하므로 저장소의 MIT 라이선스 적용 범위로 단정하기 어려우며 유지보수용 `researcher/orchestration/launchd/install.sh`는 10분 주기 외부 수집 데몬을 등록하므로 실행하지 말아야 합니다.

## 실무 활용 시나리오와 선별 도입 가이드

### 사내 에이전트 및 RAG 아키텍처 설계서 누락 항목 점검, 직접 확인

상시 주입 정보와 검색 정보를 가르는 설계 단계에서 투입하면 소거 실험과 품질 저하 감시 지표를 빠짐없이 채워 줍니다. 기본 골격 자체는 최신 모델 단독으로도 잘 나오므로 정답 생성기보다는 검토 체크리스트로 활용하는 편이 알맞습니다.

### 핵심 5개 스킬만 프로젝트 로컬로 선별 복사, 아이디어

전체 20개를 모두 넣으면 상시 설명 줄만 1,650토큰을 차지하고 BDI나 KV 캐시 공유처럼 일반 애플리케이션 팀과 거리가 먼 주제가 섞입니다. 실무 활용도가 높은 `context-compression`, `context-optimization`, `filesystem-context`, `memory-systems`, `evaluation` 다섯 폴더만 골라 `.claude/skills/`에 복사해 두는 구성을 권합니다.

### 사내 디자인 시스템 및 API 명세의 에이전트용 계층화, 아이디어

두 하위 세션이 공통 제안한 문서 지도, 핵심 요약 카드, 원문 섹션 참조, 권위 및 폐기 상태 메타데이터 구조는 사내 기술 문서를 코딩 에이전트에 연결할 때 즉시 차용할 만한 표준 양식입니다.

### 사내 정량 가이드라인 작성 시 주장 원장 스키마 차용, 아이디어

본문에 고유 주장 ID를 심고 별도 `claims/index.jsonl` 파일로 1차 출처 URL과 최종 검증일을 추적하는 방식은 사내 성능 기준 문서 관리에 유용하며 반드시 1차 원문 직접 대조 규칙을 함께 강제해야 합니다.

## 검토 결론과 핵심 5종 복사 명령

Agent-Skills-for-Context-Engineering은 에이전트 컨텍스트 관리와 평가 체계를 일목요연하게 정리한 참조 지식 묶음입니다. 동일 모델 설계 비교에서 기본 방향을 바꾸지는 않았으나 소거 실험과 운영 경보선 등 빠지기 쉬운 검증 설계를 탄탄히 보완해 직접 채점 10점 대 11점, 블라인드 채점 8점 대 11점의 우위를 보였습니다. 단 초기 스킬 일부에 원문과 다른 수치가 섞여 에이전트 응답으로 전이되므로 핵심 스킬 몇 개만 로컬 점검표로 복사해 쓰고 인용 숫자는 반드시 원문에서 재확인하기를 권합니다.

```
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
mkdir -p .claude/skills
cp -R Agent-Skills-for-Context-Engineering/skills/{context-compression,context-optimization,filesystem-context,memory-systems,evaluation} .claude/skills/
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, Python 3.14.7, uv 0.11.32 |
| 분석 대상 버전 | 매니페스트 기준 v2.6.0, 2026-11-26 PR #146 compaction-control-profiling 병합 커밋 `9f062cad` |
| 라이선스 및 스타 | MIT, 스타 18,483개, 포크 1,530개, 열린 이슈 및 PR 59개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/context-engineering-skills` (20MB) |
| 설치 기록 | skills CLI 1.9.1 로컬 설치 2초 소요, 예제 사본 내 `.claude/skills/` 1.1MB 생성 |
| 하위 세션 실행 기록 | Claude Opus 5.5 독립 하위 세션 모사 구동: 무스킬 A 408.8초 및 도구 5회 91,864토큰, 스킬 B 399.1초 및 도구 19회 145,137토큰, 블라인드 채점 세션 250.1초 및 도구 7회 110,569토큰 |
| 대조한 1차 원문 | arXiv 2307.03172 PDF, arXiv 2404.06654, Chroma Context Rot 보고서, LangChain 기술 블로그, Anthropic 엔지니어링 블로그, Factory 리서치 블로그, arXiv 2611.34147 HTML |
| 폴더 밖에 남은 것 | 없음. npx 캐시 9.1MB는 가짜 HOME인 `work/context-engineering-skills/home` 내부에 격리되었고 tiktoken, pypdf, numpy, playwright는 공용 `~/.cache/uv` 캐시만 사용함 |

```
# 클론과 메타데이터
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering repos/context-engineering-skills
gh api repos/muratcankoylan/Agent-Skills-for-Context-Engineering

# 스킬 목록·설치 (예제 앱 복사본 안, 가짜 HOME, 텔레메트리 끔)
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list --full-depth
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --full-depth --agent claude-code --skill <20개> -y

# 토큰 세기
uv run --with tiktoken python -I scripts/count_tokens.py <app>/.claude/skills

# 스킬 스크립트 12개, 레포 자체 검사
python3 -I skills/<skill>/scripts/<script>.py          # 작업 폴더 안에서
uv run --with numpy python -I skills/memory-systems/scripts/memory_store.py
uv run --with pyyaml --with jsonschema==4.26.0 --with referencing==0.37.0 python researcher/scripts/validate_repo.py --strict
uv run --with pyyaml python researcher/scripts/skill_health.py --strict --no-history

# 설계 과제: 하위 세션 A(스킬 없음), B(스킬 20개 목록) 동시 실행 → 눈가림 채점 세션(X=B, Y=A)
# 기록: logs/30-rubric.txt, 32·33-prompt, 35-run-AB.txt, 36-AB-compare.txt, 40-my-scores.txt, 42-judge-reply.md, 50-claims.txt
```
