---
name: 2026-12-06-agent-runtime-patterns
description: "원문 글: 에이전트 런타임 패턴 6선, 확률-결정 경계(SDB)로 시스템 상태 보호. 프로덕션 LLM 에이전트의 장애를 모델 결함이 아니라 런타임 경계 설계 문제로 정의하고 런타임 패턴 6가지를 제시한 논문(arXiv:2605.20173) 분석입니다."
metadata:
  type: "article"
  title: "에이전트 런타임 패턴 6선, 확률-결정 경계(SDB)로 시스템 상태 보호"
  date: "2026-12-06"
  repo: "vasundras/agent-runtime-patterns"
  tags: ["AI", "에이전트", "오케스트레이션", "워크플로", "에이전트 프레임워크"]
  reading_minutes: 19
  byline: "arxiv.org/abs/2605.20173 github.com/vasundras/agent-runtime-patterns 읽는 데 19분 v2 (2026-08-11), commit 2719f07, 2026-12-06"
  human_page: "../../site/2026-12-06-agent-runtime-patterns.html"
---

# 에이전트 런타임 패턴 6선, 확률-결정 경계(SDB)로 시스템 상태 보호

프로덕션 LLM 에이전트의 장애를 모델 결함이 아니라 런타임 경계 설계 문제로 정의하고 런타임 패턴 6가지를 제시한 논문(arXiv:2605.20173) 분석입니다.

## 요약

이 논문은 확률적인 모델 출력이 DB나 결제 같은 실제 상태로 확정되는 지점을 확률-결정 경계(SDB)로 정의하고, 이를 설계하는 3개 관심사와 6개 런타임 패턴, 5단계 선택 절차를 제시합니다.

**판정: 설계 지침으로 참고할 만합니다** 프로덕션 에이전트 장애를 프롬프트가 아니라 아키텍처 경계(SDB)와 상태 척추(Spine) 문제로 재정의하는 프레임워크입니다. 라이브 τ-bench 정량 수치는 없지만 5단계 선택 술어와 12가지 실패 시그니처, Temporal, DBOS, PydanticAI, LangGraph, OPA 조합 기준은 설계 리뷰에 바로 적용할 수 있습니다.

### 논문이 제안하는 5단계 런타임 설계 절차

1. **1. 런타임 분류**: 초 단위 대화형, 분 단위 자율형, 시간에서 개월 단위의 장기 실행 중 지배 클래스를 확정합니다.
2. **2. 척추 Spine 확정**: 1시간 초과 대기, 입력 복원 불가, 대기 중 외부 상태 변화 3개 조건이 모두 참이면 P5 CAS를, 아니면 P3 로그나 무상태를 고릅니다.
3. **3. 조율 Coord 결합**: 단일 소유와 결정 병합이면 P1 계층 위임을, 외부 쓰기와 부분 실패 허용이면 P2 Scatter-Gather와 Saga를 얹습니다.
4. **4. 통제 Control 경계**: 외부 부작용에는 P4 감독자와 고속 규칙 게이트를, 법적 및 금전 책임에는 P6 Kill Switch, Escalation, Approval, Throttling을 둡니다.
5. **5. 콘솔 우선 구축**: 에이전트보다 상태 스키마, 관측 3뷰, P4 게이트, 감사 로그를 먼저 구축합니다.

### 확률-결정 경계(SDB), 에이전트 출력을 검증해 커밋하는 4단 계약

논문의 핵심은 명확합니다. LLM 출력은 확률 분포에서 뽑힌 제안일 뿐이므로, 그 제안이 DB, 결제, CRM 같은 실제 상태로 반영되는 경계를 `Proposer(LLM) → Verifier(결정론적 검사) → Commit(내구 쓰기) / Reject Signal(타입 명시 거부)` 4단 계약으로 분리해야 합니다.

저자가 `openai/swarm`, AutoGPT, LangChain, CrewAI, AutoGen 등 5개 오픈소스 프레임워크의 호출 지점 21곳을 감사한 결과 19곳에 암묵적 검증 및 커밋 로직이 있었습니다. 공개 에이전트 장애 사후분석 21건 중 15건인 71.4%가 경계 약점에서 발생했고 수정안 17건인 81.0%가 4요소 중 하나를 보강했습니다.

*[그림] 프롬프트 직결형 에이전트와 SDB 4단 계약의 구조 차이 및 논문의 실증 감사 수치입니다.*

*[그림] 3가지 런타임 클래스와 Coordination, State, Control 3x6 패턴 카탈로그 및 후속 후보 P7부터 P9까지 정리한 도표입니다.*

Promptfoo가 보고한 GPT-4o에서 4.1 전환 시 인젝션 방어율 하락(94%에서 71%, Verifier 강화로 해결)과 `openai-agents-js` #1104 거부 상태 `completed` 오표기 버그가 SDB 설계의 필요성을 보여 줍니다.

### 아키텍처 모멘텀과 Replay Divergence로 본 장기 실행 장애 원인

논문은 장기 신뢰성을 `y(t) = μ·t + σ·ξ(t)` 관계로 설명합니다. 새 모델이 나올수록 호출당 분산 `σ`는 줄지만 일정 범위 안의 노이즈에 그치고, 운영 시간 `t`가 길어질수록 패턴과 SDB 강도가 결정하는 기울기 `μ`인 아키텍처 모멘텀이 신뢰성을 좌우합니다.

추가 전용 이벤트 로그(P3)에서는 로그 자체가 결정론적이어도 로그를 읽는 LLM 소비자가 모델 업그레이드 뒤 다른 이벤트를 발행하는 `Replay Divergence`가 생깁니다. 논문은 이를 P3에서 CAS와 버전 바인딩 타이머를 쓰는 `P5 Shared State Machine`으로 전환해야 하는 신호로 정의합니다.

*[그림] 신뢰성 분해 그래프와 P3 Replay Divergence 대 P5 CAS 차단 구조입니다.*

*[그림] 5단계 선택 방법론과 5개 워크로드 적용 비교표입니다. 같은 Long-Horizon인 번호 이동 P5와 리드 육성 P3이 갈립니다.*

- 19/21 호출 지점: 5개 프레임워크에서 암묵적 SDB 확인
- 71.4 %: 공개 장애 21건 중 SDB 경계 약점 비중
- 81.0 %: 문서화된 수정안 중 SDB 4요소 보강
- -33 %: 모의 평가 P5 80콜 대 P3 120콜 호출 수

Step 2의 세 조건인 1시간 초과 대기, 입력만으로 복원 불가, 대기 중 외부 상태 변화가 모두 참인 번호 이동과 계약 갱신은 P5로, 로그로 복원되는 리드 육성은 P3으로, 대화형 청구 보조는 무상태로 나뉩니다.

### 90일 계약 갱신 레퍼런스, 12가지 진단 시그니처, 공식 레포 실행 결과

공식 저장소 `vasundras/agent-runtime-patterns`(MIT, commit `2719f07`)를 Python 3.12 가상환경에 설치해 6개 패턴, 90일 계약 갱신 통합 예제, IBM Telco 7,043건 투영, τ-bench 모의 평가(N=10, k=4)를 API 키 없이 모두 실행했습니다.

90% 환각 할인이 P4 게이트(`max 30%`)에 막혀 버전 3인 P5 `human_required` 상태와 P6 에스컬레이션으로 멈추고, P2 피어 B 타임아웃 시 C에서 A 순의 역순 Saga 롤백과 P5 수동 개입 후 구 타이머(`scheduled_at_v=2` 대 `now_v=3`) 자동 건너뛰기가 정상 동작했습니다.

*[그림] 90일 계약 갱신 타임라인에서 P1부터 P6까지 맞물리는 흐름과 renewal\_id로 연결된 3개 관측 렌즈입니다.*

*[그림] 직전 모델 리플레이 5단계 분기 진단과 트레이스 증상별 12가지 실패 시그니처 요약표입니다.*

저장소 내 라이브 LLM 벤치마크 점수는 비어 있으며, `contract-renewal/run.py`는 가독성을 위해 P1과 P2를 순차 시뮬레이션하고 게이트 거부 시 CRM 레코드를 자동 롤백하지 않고 사람 검토 상태로 보류합니다.

### 유사 사상 오픈소스 12종 비교와 PydanticAI 및 DBOS 로컬 검증

확률 코어와 결정 런타임을 분리하는 설계는 세 부류의 오픈소스로 구현돼 있습니다. 내구 실행 엔진(`Temporal`, `Restate`, `DBOS`, `Inngest`), 에이전트 그래프 및 타입 안전 런타임(`LangGraph`, `PydanticAI`, `OpenAI Agents SDK`, `Google ADK`, `Mastra`), 결정론적 정책 게이트(`OPA`, `Cedar`, `NeMo Guardrails`, `Pipelock`)입니다.

대표 도구 두 종을 오프라인으로 실행해 확인한 결과, `PydanticAI 2.79.0`은 90% 할인 제안을 `@output_validator`의 `ModelRetry`로 막아 `ToolReturnPart` 거부 신호로 교정한 뒤 커밋했고, SQLite 모드의 `DBOS 3.7.0`은 모델 업그레이드 후 `fork_workflow(start_step=2)` 복구에서 Step #1 체크포인트를 재사용해 LLM 재호출 0회로 Replay Divergence를 차단했습니다.

*[그림] 공식 동반 저장소 6개 패턴, 90일 갱신, 모의 평가 P3 120콜 대 P5 80콜 로컬 실행 로그입니다.*

*[그림] Temporal, Restate, DBOS, Inngest, LangGraph, PydanticAI, OPA 등 12개 오픈소스의 패턴 매핑 지형도입니다.*

Temporal, Restate, DBOS 같은 내구 실행 엔진은 이벤트 로그를 쓰면서도 LLM 호출을 Activity나 Step에 격리하고 결과를 기록해 리플레이 분기 문제를 구조적으로 막습니다.

### 프로젝트 시나리오별 오픈소스 조합과 콘솔 우선 구축 순서

실시간 대화형 어시스턴트는 무거운 P5나 P6 대신 `PydanticAI` 또는 TypeScript `Mastra`와 Zod 검증기에 코드 및 OPA 게이트를 붙여 SDB를 구성하고, 수일에서 수개월 동안 이어지는 장기 워크플로는 기존 Postgres를 쓰는 `DBOS`나 `Restate`, `Temporal`을 상태 척추로 결합합니다.

어떤 스택을 선택하든 논문 4.5절의 v1 구축 순서를 따릅니다. 1) 상태 스키마와 관측 3뷰, 2) P4 게이트와 감사 로그, 3) 오케스트레이터와 워커 1개, 4) 나머지 워커, 5) Kill Switch, Escalation, Approval, Throttling 순의 P6 4평면입니다.

*[그림] PydanticAI 2.79.0 SDB 거부 루프와 DBOS 3.7.0 SQLite 체크포인트 복구 실행 캡처입니다.*

*[그림] 4가지 프로덕션 시나리오별 오픈소스 조합 기준과 콘솔 우선 v1 5단계 구축 순서입니다.*

보안과 규제 준수가 중요한 환경에서는 코드 내부 `OPA`/`Cedar`, 네트워크 및 MCP 경계 `Pipelock`, 배포 전 모델 회귀 검사 `Promptfoo`로 3중 방어선을 구성할 수 있습니다.

### 논문 분석과 공식 저장소 및 유사 오픈소스 직접 검증 요약

**확인된 강점**

- SDB 4단 계약과 3관심사 및 6패턴 구조로 에이전트 운영 패턴과 과잉 설계 방지 기준을 일관된 용어로 정리했습니다.
- MIT 라이선스 공식 저장소의 P1부터 P6까지 예제, 90일 갱신, Telco 7,043건 투영, 모의 평가 P3 120콜 대 P5 80콜이 API 키 없이 동작함을 확인했습니다.
- PydanticAI 2.79.0의 `ModelRetry` 거부 루프와 DBOS 3.7.0의 `fork_workflow` 재호출 0회 복구로 핵심 주장을 로컬 코드로 검증했습니다.
- 직전 모델 리플레이로 기능 버그, 드리프트, 분산을 가르는 5단계 진단과 12가지 실패 시그니처 표가 장애 분석에 실용적입니다.

**한계와 주의사항**

- τ-bench 어댑터와 하네스만 포함되어 있고 실제 라이브 LLM 비교 점수는 논문과 저장소 모두 수록되지 않았습니다.
- 5개 워크로드는 비배포 가상 적용 사례이며 21건 장애 사후분석 분류도 저자 1인 판정입니다.
- 호스팅 모델 제공자가 이전 모델 체크포인트를 종료하면 5단계 진단 중 직전 모델 리플레이 단계를 실행할 수 없습니다.
- arXiv 메타데이터의 CC BY-NC-ND 4.0과 논문 본문의 CC-BY 4.0 표기가 다르며, 유사 도구 중 Restate는 BSL-1.1, Inngest는 SSPL-1.0 소스 공개 라이선스입니다.

### 활용 시나리오

- **실시간 상담이나 사내 어시스턴트에 SDB 정책 게이트를 세울 때** [직접 확인]: PydanticAI(`@output_validator`와 `ModelRetry`) 및 결정론적 코드 게이트 조합으로 90% 할인 같은 환각 제안을 커밋 전에 차단하는 흐름을 직접 실행해 확인했습니다.
- **수일에서 수개월 동안 멈췄다 재개되는 계약, 결제, 승인 워크플로를 설계할 때** [직접 확인]: 공식 저장소의 P5 CAS 상태 머신 및 버전 타이머와 DBOS 3.7.0 SQLite `fork_workflow`로 모델 업그레이드 시 Replay Divergence가 0건임을 확인했습니다.
- **팀 아키텍처 리뷰에서 에이전트 런타임 스택 범위를 정할 때** [일부 확인]: Step 1~5 결정 술어로 6줄 ADR을 작성해 대화형 무상태, 리드 육성 P3, 계약 갱신 P5처럼 워크로드에 맞춰 과잉 설계를 줄일 수 있습니다.
- **규제 환경이나 멀티테넌트 서비스에 다중 방어선과 CI 회귀 검사를 둘 때** [아이디어]: 내부 정책 엔진 OPA/Cedar, 외부 MCP 프록시 Pipelock, 모델 업그레이드 회귀 검사 Promptfoo 조합을 아키텍처에 적용할 수 있습니다.

### 설치 전 확인 사항

- [낮음] 논문 본문 끝에는 `CC-BY 4.0`으로 적혀 있지만 arXiv 초록 페이지 메타데이터는 `CC BY-NC-ND 4.0`으로 등록돼 있습니다. 동반 코드 `vasundras/agent-runtime-patterns`는 MIT 라이선스이며 논문 원문 재배포 시에는 라이선스 기준을 먼저 확인해야 합니다.
- [낮음] 유사 오픈소스 중 Temporal, DBOS, LangGraph, PydanticAI, OpenAI Agents SDK는 MIT이고 OPA, Cedar, Google ADK, NeMo, Mastra는 Apache-2.0이지만, Restate(BSL-1.1)와 Inngest(SSPL-1.0)는 소스 공개 라이선스입니다.

### 시작 명령

동반 코드는 MIT 라이선스이며 StubLLM이 내장돼 API 키 없이 6개 패턴과 90일 갱신 예제를 바로 실행할 수 있습니다.

```
git clone --depth 1 https://github.com/vasundras/agent-runtime-patterns
cd agent-runtime-patterns && uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pydantic langgraph langchain-core anyio tenacity
.venv/bin/python examples/contract-renewal/run.py
uv pip install pydantic-ai-slim dbos
```

## 세 줄 요약

- **논문 핵심:** `arXiv:2605.20173`은 프로덕션 LLM 에이전트 장애의 원인을 모델 결함이 아닌 **확률-결정 경계(SDB: Proposer, Verifier, Commit, Reject)** 설계 부재로 보고 Coordination, State, Control 3개 관심사와 P1부터 P6까지 6개 런타임 패턴, 5단계 선택 절차를 제시합니다.
- **검증 결과:** MIT 공식 동반 저장소의 6개 패턴, 90일 계약 갱신, Telco 7,043건 투영, 모의 평가와 같은 설계 사상을 구현한 **PydanticAI 2.79.0**(`ModelRetry` 거부 루프) 및 **DBOS 3.7.0** SQLite 체크포인트 복구를 로컬에서 API 키 없이 실행해 확인했습니다. 논문 본문과 저장소에 라이브 τ-bench 실측 점수는 없으며 5개 워크로드는 저자 구성 사례입니다.
- **적합한 독자:** 프롬프트 수정만으로 프로덕션 에이전트 사고를 막기 어려운 백엔드 및 AI 엔지니어가 Temporal, Restate, DBOS, LangGraph, PydanticAI, OPA 중 어떤 도구를 조합할지 판단하는 기준으로 삼기 좋습니다.

프로덕션 LLM 에이전트를 운영하다 보면 고객에게 90% 할인 쿠폰이 그대로 발송되거나, 며칠 대기했다가 재개된 워크플로가 이미 단종된 요금제를 권하고, 새 모델로 업그레이드한 직후 이벤트 파이프라인이 이전과 다른 결과를 내는 사고가 발생합니다.

Vasundra Srinivasan이 2026년 5월 공개하고 8월 개정판(v2)을 낸 논문 [*A Methodology for Selecting and Composing Runtime Architecture Patterns for Production LLM Agents*](https://arxiv.org/abs/2605.20173) arXiv:2605.20173은 이러한 사고를 모델 추론 이전의 아키텍처 설계 실패로 규정합니다.

26쪽 분량의 논문 원문과 공식 동반 저장소([vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns))를 10장의 다이어그램과 실행 캡처로 정리했습니다. 아울러 같은 사상을 구현한 오픈소스인 **Temporal, Restate, DBOS, Inngest, LangGraph, PydanticAI, OpenAI Agents SDK, Google ADK, Mastra, OPA, Cedar, NeMo Guardrails, Pipelock**을 비교하고 대표 도구 두 종을 로컬에서 직접 실행해 검증했습니다.

## 논문 메타데이터와 다루는 범위

논문 원문(v2, LaTeX 소스 기준)과 공식 GitHub 저장소에서 확인한 기본 정보는 다음과 같습니다.

| 항목 | 확인된 사실 |
| --- | --- |
| **제목** | A Methodology for Selecting and Composing Runtime Architecture Patterns for Production LLM Agents |
| **저자 및 소속** | Vasundra Srinivasan, AI Architect 및 Independent Researcher, O'Reilly *Data Engineering for Multimodal AI* 저자, Stanford School of Engineering 출신이며 동반 저장소 README에는 Salesforce AI Architect Director 경력이 병기돼 있고 논문은 독립 연구로 명시 |
| **공개일 및 판본** | v1 2026-05-19, v2 2026-08-11, 26쪽, 그림 2장, 표 6개, cs.AI 및 cs.SE |
| **공식 코드 및 데이터** | [vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns) commit `2719f07`, 스타 20개, 2026-12-06 기준이며 LangGraph + Google ADK 6개 패턴, 90일 계약 갱신 예제, IBM Telco 7,043건 데이터, τ-bench 평가 하네스 포함 |
| **라이선스** | 동반 코드는 **MIT**이며 논문은 본문 끝 Companion artifacts에 `CC-BY 4.0`으로 적었지만 arXiv 초록 페이지 메타데이터는 `CC BY-NC-ND 4.0`으로 등록돼 있어 재배포 시 확인 필요 |
| **제외 범위** | RAG 인덱싱, 모델 선택, 프롬프트 관리, 평가 하네스 자체는 런타임 앞단인 upstream 영역으로 보고 범위에서 분리 |

이 논문은 CoT, Reflexion, Multi-agent Debate처럼 추론 품질을 높이는 기법을 다루지 않습니다. 대신 **확률적으로 흔들리는 모델 출력을 어떻게 안전하게 DB, 결제, CRM, 이메일 같은 시스템 상태로 확정할 것인가**라는 런타임 엔지니어링 문제에 집중합니다.

## 확률-결정 경계(SDB) 4단 계약과 21건 사후분석 근거

논문은 확률적인 모델 출력과 결정론적인 외부 시스템이 만나는 지점을 **확률-결정 경계(Stochastic-Deterministic Boundary, SDB)**로 정의합니다.

SDB는 네 단계로 동작합니다. LLM은 후보 액션을 제안하는 **Proposer** 역할만 맡고, 시스템 반영 전에 결정론적 코드나 규칙 엔진인 **Verifier**가 정책 준수 여부를 검사합니다. 검사를 통과한 액션만 영속 저장소에 **Commit**하며, 탈락한 제안에는 실패 사유와 허용 범위를 담은 타입 명시 **Reject Signal**을 붙여 모델에 되돌려 보냅니다.

*[그림] 그림 1. 경계가 모호한 기존 에이전트와 SDB 4단 계약(Proposer → Verifier → Commit / Reject Signal)의 구조 차이 및 논문 실증 감사 수치*

논문은 두 가지 조사 결과를 SDB의 근거로 제시합니다.

- **5개 오픈소스 프레임워크 코드 감사:** `openai/swarm`, AutoGPT, LangChain Agents, CrewAI, Microsoft AutoGen의 LLM 액션 호출 지점 21곳을 조사한 결과 **19곳(90.5%)**에 이미 검증 및 커밋 로직이 들어 있었습니다. `openai/swarm`의 `core.py`에 있는 스키마 검사 없는 1줄 JSON 파싱부터 MetaGPT `ActionNode`의 Pydantic 검증 및 자동 리뷰 루프까지 강도는 달랐지만 모두 같은 경계를 개별적으로 구현하고 있었습니다.
- **공개 에이전트 장애 사후분석 21건 분류:** 21건 중 **15건(71.4%)**이 모델 지능 부족이 아니라 SDB 경계의 약점에서 발생했고, 문서화된 수정안 중 **17건(81.0%)**이 4요소 중 하나를 보강하는 조치였습니다.

논문이 인용한 대표 사례 두 가지는 이를 구체적으로 보여 줍니다. 첫째는 Fieldbook에서도 다룬 [Promptfoo](2026-12-01-promptfoo.html) 보고 사례입니다. 동일한 평가 하네스에서 모델만 GPT-4o에서 GPT-4.1로 올렸더니 프롬프트 인젝션 방어율이 **94%에서 71%로 23%p 하락**했고, 프롬프트 수정 대신 출력 분류기와 도구 게이팅이라는 **Verifier 보강**으로 해결했습니다.

둘째는 `openai/openai-agents-js` 이슈 #1104입니다. 거부된 도구 호출 결과를 모델에 돌려줄 때 상태 값이 `status: 'completed'`로 기록되는 버그 때문에 모델이 실행 성공으로 오판하고 다음 단계로 진행했습니다. 메인테이너는 거부 신호를 `status: 'incomplete'`로 수정해 해결했으며 이는 **Reject Signal 타입 설계**가 계약의 필수 요소임을 보여 줍니다.

## 3가지 런타임 클래스와 Coordination, State, Control 6개 패턴

논문은 에이전트 워크로드를 실행 기간과 대기 중 외부 상태 변화 여부에 따라 **3가지 런타임 클래스**로 나누고, 모든 런타임이 결정해야 하는 **3개 직교 관심사(Coordination, State, Control)**와 **6개 패턴**을 정의합니다.

*[그림] 그림 2. 3가지 런타임 클래스와 3x6 패턴 카탈로그로 각 패턴의 분산 시스템 기원과 LLM 워커 적용 시 변화 지점 및 후속 후보 패턴 P7부터 P9까지 정리한 도표*

세 관심사의 관계는 다음 문장으로 요약됩니다.

> State가 척추다(State is the spine). Coordination이 그 척추를 감싸고, Control이 전체의 경계를 짓는다. 하나만 고르는 것이 아니라 세 관심사의 교집합 위에 런타임을 세운다.

### 고전 분산 시스템 패턴을 LLM 워커에 적용할 때 달라지는 규칙

P1부터 P6까지 여섯 패턴은 Hewitt Actor, Garcia-Molina Saga, Kreps The Log, Spanner와 Petri Net, Erlang OTP 등 기존 분산 시스템 패턴을 바탕으로 하되, 워커가 결정론적 함수가 아닌 확률적 LLM으로 바뀔 때 깨지는 지점을 보완합니다.

1. **P1. Hierarchical Delegation (계층 위임, Coordination):** 오케스트레이터 1개가 전문 서브에이전트 N개에 작업을 나누고 결과를 합칩니다. 병합(Merge)을 LLM에 맡기면 특정 서브에이전트 편향이 발생하므로 **병합은 결정론적 코드**로 처리해야 하며, 서브에이전트가 자체 재시도 루프를 돌리면 상위 데드라인이 무너지므로 **재시도 예산은 부모만 관리**합니다.
2. **P2. Scatter-Gather + Saga (병렬 분산과 보상, Coordination):** 여러 외부 시스템을 병렬 호출하고 중간에 피어 B가 실패하면 이미 결제나 CRM 쓰기를 마친 피어 C와 A를 **역순 및 멱등 보상 트랜잭션**으로 되돌립니다. 보상 코드가 본래 작업 코드보다 길어지면 Saga를 복잡하게 만들기보다 **원래 액션을 더 작은 단위로 분할**해야 합니다.
3. **P3. Event-Driven Sequencing (이벤트 로그, State):** 추가 전용(append-only) 이벤트 로그를 진실 원천으로 두고 소비자가 구독해 새 이벤트를 발행합니다. 감사 추적과 분기, 시점 복원에 유리하지만 **로그를 읽는 소비자가 LLM이면 모델 버전 변경 시 리플레이 결과가 달라지는 Replay Divergence**가 발생합니다.
4. **P5. Shared State Machine (공유 상태 머신, State):** 버전 번호가 붙은 내구 행(Durable Row)이 진실 원천입니다. 무상태 워커는 현재 상태와 허용 전이 목록(`ALLOWED_TRANSITIONS`)만 보고 다음 상태를 제안하며 저장소는 **Compare-and-Swap(CAS)**으로 구버전 쓰기를 거부합니다. `human_required`를 예외가 아닌 **1급 상태**로 두고 타이머에도 예약 시점 버전을 묶어 수동 개입 뒤 구 타이머가 상태를 덮어쓰지 못하게 막습니다.
5. **P4. Supervisor + Gate (감독자와 정책 게이트, Control):** Erlang OTP의 1:1 감독 방식처럼 실패한 워커는 지수 백오프로 재시작하되 `max_restarts`를 넘기면 무한 루프 대신 사람에게 넘깁니다. 함께 배치되는 정책 게이트는 외부 쓰기 직전에 위반 액션을 차단하며, **게이트 내부에 LLM을 넣으면 본 작업보다 느려지므로 반드시 코드나 고속 규칙 엔진**으로 구현합니다.
6. **P6. Human in the Loop (사람 개입 4평면, Control):** 사람 승인을 4개 평면으로 세분화합니다. 1) 시작점이 아니라 모든 도구 호출 경계마다 검사해 약 1초 안에 취소 토큰을 회수하는 **Kill Switch**, 2) `suspend(reason)`으로 내구 정지 후 큐에 적재하는 **Escalation**, 3) SLA 내 동기 대기 후 만료 시 보수적으로 거부하는 **Approval**, 4) 분당 및 일당 피해 반경을 제한하는 **Throttling**입니다. v1에 네 가지를 모두 넣지 않더라도 **무엇을 왜 v2로 미뤘는지 문서에 기록**해야 합니다.

카탈로그는 6개로 고정돼 있지 않으며 논문 7.1절은 동일한 분류 기준으로 후속 후보 3개를 제시합니다. 세션과 테넌트를 가로지르는 버전 관리 메모리인 **P7. Shared Memory Store**(Fieldbook의 [Letta](2026-12-04-letta.html)와 [Graphiti](2026-12-04-graphiti.html) 영역), 도구 호출과 게이트 및 감사 로그를 테넌트별로 분리하는 **P8. Tenant Isolation**, 장기 실행 프로세스와 실시간 대화형 에이전트 간 상태를 주고받는 **P9. Cross-Runtime Handoff**입니다.

## 모델 성능이 올라가도 장기 실행 장애가 남는 이유: 아키텍처 모멘텀과 Replay Divergence

논문은 모델 업그레이드만으로 해결되지 않는 운영 장애를 **아키텍처 모멘텀(Architectural Momentum, μ)**과 **재실행 분기(Replay Divergence)** 두 개념으로 설명합니다.

*[그림] 그림 3. 운영 시간 t에 따라 호출 분산보다 아키텍처 모멘텀이 신뢰성을 좌우하는 구조와 P3 이벤트 로그의 Replay Divergence를 P5 상태 머신이 차단하는 방식*

논문은 시간에 따른 에이전트 신뢰성을 `y(t) = μ·t + σ·ξ(t)` 관계식으로 표현하며, 엄밀히 유도된 물리 공식이 아니라 구조적 직관을 설명하기 위한 개념적 틀(stylized framing)임을 명시합니다.

- **σ (호출당 분산):** 동일한 입력과 프롬프트에서 발생하는 LLM의 확률적 변동입니다. 모델 세대가 올라가고 temperature를 낮추며 프롬프트 캐싱을 적용하면 줄어들며 노이즈 `σ·ξ(t)`는 일정 범위 안에 머뭅니다.
- **μ (아키텍처 모멘텀):** 런타임 패턴 선택과 SDB 강도가 결정하는 장기 기울기입니다. 운영 시간 `t`에 비례해 누적되므로 수일에서 수개월 동안 실행되는 장기 워크플로에서는 σ가 줄어들더라도 **μ가 음수면 전체 신뢰성이 하락**합니다.

모델 세대 교체 시점에 발생하는 대표 장애가 **Replay Divergence**입니다. 이벤트 소싱(P3)에서 이벤트 로그 자체는 결정론적이지만 로그를 읽어 다음 이벤트를 발행하는 소비자가 LLM이면 결과가 달라집니다. 예를 들어 `usage_drop → plan_eol`이라는 동일한 로그를 `Sonnet 4.5`로 리플레이하면 20% 할인을 제안하던 흐름이 `Sonnet 4.6`에서는 35% 할인을 제안해 정책 위반을 일으킵니다. **로그 자체가 아니라 LLM 소비자가 만든 투영(projection)이 사실상의 상태 원천이 되면 시스템이 모델 버전에 종속**됩니다.

## 과잉 설계를 막는 5단계 패턴 선택 절차와 5개 워크로드 대조

단순 대화형 챗봇에 무거운 상태 머신과 승인 큐를 붙이면 지연 시간만 늘어납니다. 논문 4절은 결정 술어(Predicate)를 순서대로 확인해 **6줄 분량의 아키텍처 결정 기록(ADR)**을 도출하는 5단계 절차를 제시합니다.

*[그림] 그림 4. 5단계 선택 방법론의 게이트 조건과 5개 워크로드 적용 결과로 같은 Long-Horizon인 번호 이동(P5)과 리드 육성(P3)이 Step 2의 두 번째 조건에서 갈립니다.*

다섯 단계 중 변경 비용이 가장 큰 결정은 상태 척추를 정하는 **Step 2**이며 논문은 시니어 엔지니어의 서면 승인을 권고합니다. 아래 세 질문이 **모두 참일 때만 P5 공유 상태 머신**을 선택합니다.

1. 워크플로가 1시간 이상 멈추거나 외부 응답을 기다리는가?
2. 멈춘 시점의 상태를 최초 입력만으로는 완전히 복원할 수 없는가?
3. 멈춰 있는 동안 가격, 정책, 상품 상태, 규제 같은 외부 환경이 바뀔 수 있는가?

그림 4 하단 표는 같은 `Long-Horizon` 워크로드라도 척추 선택이 달라지는 이유를 보여 줍니다. **번호 이동(Number Port-in)**과 **영업 리드 육성(Lead Warming)**은 모두 수일에서 수주 동안 이어지지만, 번호 이동은 통신사 응답, 번호 풀 예약, 규제 타이머가 얽혀 원본 요청만으로 복원할 수 없으므로 **P5, P2 Saga, P6 Full**을 씁니다. 반면 리드 육성은 이메일 및 SMS 발송 로그와 최신 리드 점수만으로 상태를 복원할 수 있고 발송 실패도 보상 대상이 아닌 새 이벤트로 기록하면 되므로 **P3, P1, P6 Light**로 충분합니다.

Step 5는 구축 순서를 다룹니다. 논문은 **에이전트보다 운영 콘솔을 먼저 구축하라(Build the dashboard before the agent. The trace is the contract)**는 원칙을 제시하며, 1단계 상태 스키마와 관측 렌즈 및 2단계 P4 정책 게이트와 감사 로그를 뒤로 미루면 추후 척추 마이그레이션 시 감사 이력 공백으로 가장 큰 비용을 치른다고 지적합니다.

## 90일 계약 갱신 레퍼런스와 직전 모델 리플레이 기반 5단계 진단

논문 5~6절은 6개 패턴이 결합되는 대표 사례로 **통신사 90일 계약 갱신**을 다룹니다. 만료 90일 전에 갱신 창구가 열리고 도중에 요금제 단종(`product_eol`), 고객사 합병, 규제 변경 같은 외부 사건이 발생하며 최종적으로 갱신, 재구성, 이탈 중 하나로 종료되는 흐름입니다.

*[그림] 그림 5. 공식 레퍼런스 examples/contract-renewal/run.py의 90일 갱신 타임라인으로 90% 환각 할인이 P4 게이트에 차단돼 P5 human\_required 상태와 P6 에스컬레이션으로 전환되며 Operational, Business, Compliance 3개 관측 렌즈가 renewal\_id로 연결됩니다.*

운영 중 종단 성공률이 하락했을 때 원인을 분리하기 위해 논문 5.4절은 **분기별 실패 배치 진단 5단계**와 **패턴별 12가지 실패 시그니처**를 제시합니다. 실패한 입력 배치를 **직전 모델 버전에서 리플레이**해 세 갈래로 원인을 나눕니다.

*[그림] 그림 6. 직전 모델 리플레이로 기능 버그, Replay Divergence, 호출 분산을 분리하고 트레이스 증상별 12가지 구조 처방을 연결한 진단 요약표*

- **직전 모델에서도 동일하게 실패하는 경우:** 모델 문제가 아니라 **기능 결함(Functional)**입니다. P1 자식 재시도 초과, P2 비멱등 보상, P4 게이트 지연, P5 p99 CAS 3회 초과, P6 도구 경계 취소 토큰 미검사 등 12가지 실패 시그니처와 트레이스를 대조해 코드를 수정합니다.
- **직전 모델에서는 정상 통과하는 경우:** **Replay Divergence**에 해당합니다. 상태 척추가 모델 버전에 종속된 상태이므로 P3에서 P5로 전환해야 합니다.
- **두 모델 모두에서 실패가 재현되지 않는 경우:** 호출당 확률 **분산(Variance)**입니다. `pass^k`의 시행 횟수 `k`를 늘려 일관성을 다시 측정하고 temperature, 프롬프트, 검증기를 조정합니다.

## 공식 동반 저장소 로컬 실행 결과: P5가 P3 대비 호출 수 33% 절감

공식 동반 저장소 [vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns)(MIT, commit `2719f07`)를 클론해 Python 3.12 가상환경에서 **6개 패턴 예제 전체, 90일 계약 갱신 통합 예제, IBM Telco 데이터 투영 스크립트, τ-bench 모의 평가 하네스**를 실행했습니다. 오프라인 `StubLLM`이 내장돼 있어 API 키 없이 3초 만에 의존성을 설치하고 전체 스크립트를 구동했습니다.

```
git clone --depth 1 https://github.com/vasundras/agent-runtime-patterns
cd agent-runtime-patterns
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pydantic typing-extensions langgraph langchain-core anyio tenacity
.venv/bin/python examples/contract-renewal/run.py
.venv/bin/python patterns/p2-scatter-gather-saga/langgraph_example.py
.venv/bin/python patterns/p5-shared-state-machine/langgraph_example.py
.venv/bin/python patterns/p6-human-in-the-loop/adk_example.py
.venv/bin/python evals/run_eval.py --spine p5 --mock --limit 10 --k 4 --results-dir /tmp/eval_out
.venv/bin/python evals/run_eval.py --spine p3 --mock --limit 10 --k 4 --results-dir /tmp/eval_out
.venv/bin/python evals/analyze.py --results-dir /tmp/eval_out
```

*[그림] 그림 7. 공식 저장소 commit 2719f07 로컬 실행 로그로 90% 할인 게이트 차단, P2 피어 B 타임아웃 후 C→A 역순 롤백, P5 버전 불일치 타이머 건너뛰기, 모의 평가 P3 120콜 대 P5 80콜 결과를 보여 줍니다.*

*실행 결과*

```
$ python patterns/p6-human-in-the-loop/adk_example.py
[           ---] scenario B · approval (SLA elapses → deny)
[        worker] did step  id='wf-B' step=0
[      approval] requested  action={'action': 'publish_offer', 'discount_pct': 50} sla_s=0.2
[      approval] SLA elapsed — falling back to deny (conservative)
[        worker] approval denied, halting  id='wf-B' step=1
…
[           ---] scenario D · kill switch
[        worker] did step  id='wf-D' step=2
[   kill_switch] REVOKED — agent will halt at next checkpoint
[          main] halted by kill switch  err='CancellationToken revoked'
```

소스 코드 분석과 로컬 실행으로 확인한 세부 사항은 네 가지입니다.

- **IBM Telco 데이터 투영 확인:** `data/load_telco.py`는 공개 IBM Telco Customer Churn 7,043건(갱신 2,858건, 제안 후 갱신 2,053건, 이탈 1,655건, 재구성 263건, 에스컬레이션 214건)을 상태 머신 시나리오로 변환하고, 갱신 71건, 이탈 23건, 재구성 4건, 에스컬레이션 2건으로 구성된 100건 고정 서브셋을 τ-bench 형식 JSON으로 출력합니다.
- **모의 평가의 P3 대 P5 호출 횟수 차이:** `evals/run_eval.py --mock`을 N=10, k=4로 각 40트라이얼 실행한 결과 두 방식 모두 모의 `pass^4`는 `0.700`으로 같았으나, 이벤트 제안 방식인 P3는 트라이얼당 3스텝으로 총 **120회 호출**, 모의 추정 $0.04가 걸렸고 상태 전이 방식인 P5는 2스텝으로 총 **80회 호출**, $0.02에 그쳐 호출 수가 **33% 적었습니다**.
- **예제 코드의 단순화 범위:** `examples/contract-renewal/run.py`는 코드 가독성을 위해 P1과 P2 팬아웃을 병렬 대신 순차 실행으로 작성했고, Phase 2에서 `sub:contract`가 생성한 CRM 레코드(`crm-r-8f3a-0`)는 Phase 4에서 90% 할인 게이트 거부 시 자동 롤백하지 않고 `human_required` 보류 상태로 남깁니다. 실서비스에서는 보류 레코드의 만료 및 정리 규칙을 추가해야 합니다.
- **라이브 모델 벤치마크 결과 미포함:** `evals/README.md`는 실측 점수 발표가 아닌 평가 러너 배포가 목적임을 밝히고 있으며, `evals/results/`에 포함된 `p3/p5_claude-sonnet-4-6_n5_k1.jsonl` 역시 5건 규모의 스모크 테스트 기록입니다.

## 동일 사상을 구현한 오픈소스 12종 비교

동반 저장소 README는 이 저장소가 별도 프레임워크가 아니며 동일한 6개 패턴이 Temporal, Restate, Inngest, Durable Objects, BPMN 엔진에서 반복 구현된다고 설명합니다.

실제 프로덕션 에이전트 생태계에서 확률적 LLM 코어와 결정론적 런타임을 분리하는 도구들은 세 부류로 나뉩니다. 2026-12-06 기준 GitHub API와 공식 LICENSE 파일을 확인해 P1부터 P6까지 매핑 표로 정리했습니다.

*[그림] 그림 8. 동일 사상을 구현한 12개 오픈소스 및 소프트웨어의 패턴 매핑 지형도로 2026-12-06 GitHub API와 공식 LICENSE 원문을 기준으로 스타 수와 라이선스를 표기했습니다.*

### A. 내구 실행 엔진: Temporal, Restate, DBOS, Inngest

장기 실행(Long-Horizon) 에이전트에 적합한 엔진들이며 각 도구가 Replay Divergence를 방지하는 메커니즘이 핵심입니다.

- **[Temporal](https://github.com/temporalio/temporal) (스타 24,899개, MIT, Go):** 내구 실행(Durable Execution) 표준 엔진입니다. 이벤트 히스토리 리플레이(P3) 구조를 쓰지만 **비결정적 LLM 호출을 모두 Activity 안에 격리하고 반환값을 히스토리에 영구 기록**하므로 워커 재시작이나 모델 업그레이드 뒤 리플레이 시에도 LLM을 재호출하지 않고 기록된 값을 재생합니다. Saga 보상 P2, Signal/Update 기반 승인 P6, 장기 내구 타이머와 OpenAI Agents SDK 및 PydanticAI 공식 통합을 지원하며 별도 서버 클러스터 운영이 필요합니다.
- **[Restate](https://github.com/restatedev/restate) (스타 4,788개, BSL-1.1, Rust):** Rust 단일 바이너리로 구동되는 내구 실행 엔진입니다. 키 단위 단일 쓰기 직렬화와 내구 상태를 보장하는 **Virtual Object**가 논문의 **P5 공유 상태 머신**과 대응하며, `ctx.run()`으로 LLM 출력을 저널링하고 **Awakeable**로 사람 승인 P6 대기를 처리합니다. 라이선스는 소스 공개형인 **BSL 1.1**입니다.
- **[DBOS](https://github.com/dbos-inc/dbos-transact-py) (스타 1,727개, MIT, Python/TS):** 별도 오케스트레이션 서버 없이 **기존 PostgreSQL이나 개발용 SQLite 테이블에 워크플로와 `@DBOS.step()` 체크포인트를 직접 저장**합니다. 추가 인프라 없이 P5 수준의 내구성과 스텝 메모이제이션을 도입할 수 있습니다.
- **[Inngest](https://github.com/inngest/inngest) (스타 6,103개, SSPL-1.0, Go):** 이벤트 스트림 기반 **P3** 내구 함수 플랫폼입니다. `step.run`, `step.waitForEvent`, 테넌트별 동시성 및 속도 제한인 **P6 Throttling과 P8**을 내장해 주문 누락 스캐너나 리드 육성 같은 이벤트 중심 워크플로에 맞습니다. 자체 호스팅 시 **SSPL 1.0** 라이선스 조건을 확인해야 합니다.

### B. 에이전트 그래프 및 타입 안전 런타임: LangGraph, PydanticAI, OpenAI Agents SDK, Google ADK, Mastra

LLM 호출 경계(SDB)와 멀티 에이전트 조율 P1, 사람 개입 P6을 애플리케이션 코드 안에서 구성하는 프레임워크입니다.

- **[LangGraph](https://github.com/langchain-ai/langgraph) (스타 45,895개, MIT, Python/TS):** 논문 동반 저장소의 주력 스택입니다. 타입이 지정된 상태 객체(`TypedDict`)와 조건부 엣지로 상태 머신 P5를 구성하고, Postgres/SQLite Checkpointer와 `interrupt()` / `Command(resume=...)`로 사람 승인 P6과 시점 복원 디버깅을 지원합니다.
- **[PydanticAI](https://github.com/pydantic/pydantic-ai) (스타 21,551개, MIT, Python):** **SDB 4단 계약과 직접 맞닿아 있는 라이브러리**입니다. 출력 스키마와 `@agent.output_validator`가 결정론적 Verifier 역할을 맡고, 위반 시 `ModelRetry` 예외를 발생시키면 타입이 명시된 거부 신호로 모델에 자동 전달합니다. 자체 내구 엔진 대신 Temporal, DBOS, Prefect 공식 어댑터와 결합합니다.
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python) (스타 31,061개, MIT, Python/TS):** 논문이 감사한 `openai/swarm`의 후속 프로젝트입니다. `Handoffs` P1, 병렬 및 동기 `Input/Output Guardrails` P4, 도구 승인 P6, Temporal 공식 통합을 제공합니다.
- **[Google ADK](https://github.com/google/adk-python) (스타 22,565개, Apache-2.0, Python):** 동반 저장소의 P1 및 P6 구현에 사용됐습니다. `ParallelAgent`, `SequentialAgent`, `LoopAgent`로 조율 순서를 코드로 고정하고 `before_tool_callback`으로 P4 게이트를 연결합니다.
- **[Mastra](2026-12-01-mastra.html) (Fieldbook 분석 완료, TypeScript, Apache-2.0):** TypeScript 환경에서 `.then()`, `.parallel()`, `.suspend()`, `.resume()`으로 상태 기반 워크플로와 사람 대기를 구성하며 내장 운영 콘솔 Studio를 함께 제공합니다.

### C. 결정론적 정책 게이트와 선행 학술 연구

- **[OPA](https://github.com/open-policy-agent/opa)와 [Cedar](https://github.com/cedar-policy/cedar):** 각각 스타 12,568개 Apache-2.0 Go, 스타 1,924개 Apache-2.0 Rust 프로젝트로 논문 P4가 권장하는 고속 규칙 엔진입니다. Rego(OPA)나 Cedar 정책으로 도구 호출 권한, 할인율 상한, 테넌트 격리를 LLM 호출 없이 마이크로초에서 서브밀리초 단위로 판정합니다.
- **[NVIDIA NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) (스타 7,645개, Apache-2.0, Python):** 논문 P4가 직접 인용한 도구입니다. Colang 언어로 입출력 및 실행 레일을 선언하며, 내부에 LLM 기반 레일을 섞으면 게이트가 본 작업보다 느려질 수 있어 결정론적 레일과 구분해 사용해야 합니다.
- **[Pipelock](2026-12-01-pipelock.html) 및 [Promptfoo](2026-12-01-promptfoo.html) (Fieldbook 분석 완료):** Pipelock은 에이전트 코드 바깥의 네트워크 및 MCP 경계에서 비밀값 유출과 금지 도구를 차단하는 외부 P4 게이트이고, Promptfoo는 모델 업그레이드 시 정책 회귀를 배포 전 CI에서 검출합니다.
- **선행 학술 연구 SagaLLM과 ALAS:** 논문 7절은 Chang 등(2025)의 독립 검증 에이전트와 체크포인트 및 자동 보상을 결합한 **SagaLLM**과 실행 이력 추적 및 국소 보상 재계획을 다루는 **ALAS**를 선행 연구로 비교합니다. SagaLLM의 검증기는 LLM 기반이라 결정론적 Verifier와 다르며 두 연구 모두 Replay Divergence나 아키텍처 모멘텀 분해는 다루지 않습니다.

### PydanticAI SDB 거부 루프와 DBOS 체크포인트 복구 로컬 검증

논문의 두 핵심 메커니즘을 실제 오픈소스인 **PydanticAI 2.79.0**과 **DBOS 3.7.0**으로 구현해 API 키와 Docker 없이 로컬에서 검증했습니다.

*[그림] 그림 9. PydanticAI 2.79.0에서 90% 할인 제안이 @output\_validator의 ModelRetry에 차단돼 ToolReturnPart 거부 신호로 교정된 뒤 커밋되는 로그와 DBOS 3.7.0에서 모델 업그레이드 후 fork\_workflow(start\_step=2) 복구 시 LLM 재호출 0회로 Replay Divergence를 막는 실행 로그*

실행 결과 두 동작이 모두 재현됐습니다.

1. **PydanticAI의 SDB 거부 루프:** 1턴째에 `FunctionModel` 제안기가 `discount_pct=90, route='auto_send'`를 반환하자 `@agent.output_validator`가 결정론적 상한 검사(`> 30%`)로 즉시 `ModelRetry`를 발생시켰습니다. PydanticAI가 이 오류를 `ToolReturnPart`로 감싸 2턴째 모델 입력에 전달하자 모델이 `discount_pct=25, route='human_required'`로 수정했고 검증 통과 후에만 `[commit]`이 실행됐습니다.
2. **DBOS의 Replay Divergence 차단:** 1차 실행에서 `claude-sonnet-4-5`로 20% 할인을 제안하는 Step #1을 마치고 Step #2 커밋 직전 강제 중단을 발생시켰습니다. 복구 전 전역 모델을 재실행 시 35% 정책 위반을 내는 `claude-sonnet-4-6`으로 바꾼 뒤 `DBOS.fork_workflow(wf_id, start_step=2)`로 복구하자, SQLite `operation_outputs` 테이블에 저장된 Step #1 결과를 그대로 재사용해 **총 LLM 호출 1회, 기존 20% 결과 유지**로 커밋을 마쳤습니다. 참고로 DBOS에서 스텝 내부 예외를 그대로 던지면 예외 자체도 체크포인트되므로 프로세스 비정상 종료 복구는 `retries_allowed=True`나 `fork_workflow`로 처리해야 합니다.

## 논문의 강점과 한계 및 라이선스 주의사항

### 좋았던 점

- **분산된 운영 개념의 체계화:** 가드레일, 체크포인트, 사람 승인, 보상 트랜잭션처럼 개별적으로 다루던 요소를 **SDB 4단 계약**과 **3관심사 x 6패턴** 구조로 묶어 아키텍처 리뷰의 공통 용어로 쓸 수 있습니다.
- **과잉 설계를 줄이는 선택 술어:** 모든 시스템에 P5나 P6를 요구하지 않고 번호 이동 P5, 리드 육성 P3, 청구 보조 무상태 대조로 조건에 맞지 않는 패턴을 덜어 내는 기준을 제시합니다.
- **실행 가능한 MIT 예제와 12개 진단 시그니처:** 3초 안에 설치해 실행할 수 있는 LangGraph 및 ADK 코드와 트레이스 증상별 12가지 처방표를 함께 제공합니다.

### 아쉬웠던 점과 한계

- **라이브 모델 정량 벤치마크 부재:** 모델 업그레이드 시 P5가 P3보다 `Δpass^k` 드리프트가 작다는 가설을 시험할 τ-bench 하네스 코드는 있으나 **실제 클라우드 LLM 실험 수치표는 수록되지 않았습니다**. 실험 입증 논문보다는 아키텍처 방법론 논문으로 읽어야 합니다.
- **비배포 저자 구성 사례:** 논문 7.2절에서도 밝히듯 5개 적용 워크로드는 외부 운영 배포 기록이 아니라 저자가 방법론 비교를 위해 구성한 사례이며 21건 사후분석 분류 역시 저자 단독 판정입니다.
- **이전 모델 체크포인트 의존성:** 5단계 진단의 핵심인 직전 모델 버전 리플레이는 모델 제공자가 구버전 엔드포인트를 유지할 때만 실행할 수 있습니다.
- **아키텍처 모멘텀의 정량 측정법 부재:** `y(t) = μt + σξ(t)`는 개념 설명에는 유용하지만 실제 운영 지표에서 μ를 추정하는 통계 공식은 제시하지 않습니다.

> **주의: 도입 및 재배포 전 확인할 주의점 두 가지**
>
> 1) 논문 본문 끝 Companion artifacts에는 `CC-BY 4.0`이라 적혀 있지만 arXiv 초록 페이지 라이선스는 `CC BY-NC-ND 4.0`으로 등록돼 있습니다(동반 코드는 `MIT`). 논문 원문을 2차 가공하거나 배포할 때는 arXiv 메타데이터 기준을 먼저 확인해야 합니다.  
> 2) 유사 오픈소스 중 **Temporal, DBOS, LangGraph, PydanticAI, OpenAI Agents SDK**는 MIT이고 **OPA, Cedar, Google ADK, NeMo, Mastra**는 Apache-2.0이지만, **Restate(BSL-1.1)**와 **Inngest(SSPL-1.0)**는 소스 공개 라이선스이므로 매니지드 서비스 제공 시 라이선스 검토가 필요합니다.

## 팀 기술 스택별 최소 도입 조합

워크로드 특성과 사용 언어에 맞춘 4가지 오픈소스 조합과 논문 4.5절의 콘솔 우선 v1 5단계 구축 순서를 정리했습니다.

*[그림] 그림 10. 4가지 프로덕션 시나리오별 오픈소스 스택 조합과 논문 4.5절의 운영 콘솔 우선 v1 5단계 구축 순서*

처음부터 Temporal 클러스터와 OPA, LangGraph를 모두 도입하기보다 워크로드별 **6줄 ADR 표**를 먼저 작성한 뒤 언어별 최소 조합으로 시작하는 편이 현실적입니다.

- **Python 환경 최소 구성:** 단기 대화형 작업은 `PydanticAI`(`@output_validator`와 `ModelRetry`) 및 코드 정책 게이트로 SDB만 구성하고, 1시간 이상 대기하거나 외부 쓰기가 발생하면 기존 Postgres/SQLite를 쓰는 `DBOS`나 `LangGraph` Checkpointer를 추가한 뒤 규모 확대 시 `Temporal`로 전환합니다.
- **TypeScript 환경 최소 구성:** 워크플로와 내장 Studio 콘솔을 갖춘 [Mastra](2026-12-01-mastra.html)와 Zod 검증기로 시작하고, 이벤트 스트림과 스로틀링이 중심이면 `Inngest`를, 키 단위 상태 머신(P5)이 필요하면 `Restate`나 `DBOS TS`를 결합합니다.
- **보안 및 규제 준수 우선 환경:** 코드 내부에는 `OPA`/`Cedar`를, 네트워크 및 MCP 경계에는 [Pipelock](2026-12-01-pipelock.html)을 두어 이중 게이트를 세우고 모델 업그레이드 PR마다 [Promptfoo](2026-12-01-promptfoo.html) 회귀 검사를 실행합니다.

```
# 1) 논문 공식 6개 패턴 + 90일 갱신 예제 바로 체험 (API 키 불필요)
git clone --depth 1 https://github.com/vasundras/agent-runtime-patterns
cd agent-runtime-patterns && uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pydantic langgraph langchain-core anyio tenacity
.venv/bin/python examples/contract-renewal/run.py

# 2) 프로덕션 SDB + 경량 내구 실행 최소 조합 설치 (Python)
uv pip install pydantic-ai-slim dbos
```

## 결론: 프롬프트 수정에 앞서 상태 척추와 SDB 계약부터 정의

`arXiv:2605.20173`이 짚듯 더 성능 좋은 모델이 나와 호출당 분산(σ)이 줄어들더라도 **제안(Proposer)과 실행(Commit) 사이에 결정론적 검증(Verifier)과 타입이 명시된 거부 신호(Reject Signal)가 없는 시스템**은 동일한 운영 사고를 반복합니다.

에이전트를 설계하거나 운영 중이라면 프롬프트를 고치기 전에 **Step 1~5 기준의 6줄 ADR**로 상태 척추의 종류, 거부 신호의 타입, 모델 버전 변경 시 상태 일관성 유지 방식을 먼저 점검할 필요가 있습니다.

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Apple Silicon), Python 3.12.13 (uv 0.11.26), Node v24.16.0 |
| 논문 원문 | [arXiv:2605.20173v2](https://arxiv.org/abs/2605.20173), 2026-08-11, TeX 소스 `main.tex` 783줄 확인 |
| 동반 저장소 | `vasundras/agent-runtime-patterns`, commit `2719f07`, MIT, 스타 20개, 2026-12-06 |
| 실행 검증 버전 | `langgraph 1.2.25`, `pydantic 2.14.4`, `pydantic-ai-slim 2.79.0`, `dbos 3.7.0` SQLite 로컬 모드 |
| 외부 API 및 네트워크 | 모든 예제 및 검증 스크립트는 API 키와 Docker 없이 100% 오프라인 실행, GitHub 메타데이터와 라이선스 확인만 API 조회 |
| 이미지 출처 | 그림 1~6, 8, 10은 논문 원문과 GitHub API 실측 기반으로 직접 제작한 다이어그램 CC BY 4.0, 그림 7과 9는 로컬 실행 원본 stdout 캡처 제작 |

```
# 실행한 검증 명령 요약
uv pip install pydantic typing-extensions langgraph langchain-core anyio tenacity
python patterns/p1-hierarchical-delegation/langgraph_example.py
python patterns/p2-scatter-gather-saga/langgraph_example.py
python patterns/p3-event-driven-sequencing/langgraph_example.py
python patterns/p4-supervisor-gate/langgraph_example.py
python patterns/p5-shared-state-machine/langgraph_example.py
python patterns/p6-human-in-the-loop/langgraph_example.py
python patterns/p6-human-in-the-loop/adk_example.py
python examples/contract-renewal/run.py
python data/load_telco.py && python evals/scenarios_telco.py
python evals/run_eval.py --spine p5 --mock --limit 10 --k 4 --results-dir scratch/eval_out
python evals/run_eval.py --spine p3 --mock --limit 10 --k 4 --results-dir scratch/eval_out
python evals/analyze.py --results-dir scratch/eval_out
# 유사 오픈소스 2종 검증 (PydanticAI 2.79.0 + DBOS 3.7.0)
PYDANTIC_AI_NO_BANNER=1 python demo_pydantic_sdb.py
python demo_dbos_durable.py
```
