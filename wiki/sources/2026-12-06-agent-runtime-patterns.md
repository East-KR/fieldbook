---
name: 2026-12-06-agent-runtime-patterns
description: "원문 글: 에이전트 런타임 패턴 6선, LLM과 시스템의 경계(SDB)를 설계하는 법. arXiv:2605.20173 논문의 핵심인 확률-결정 경계(SDB)·3개 관심사·6개 런타임 패턴·5단계 선택 방법론을 그림으로 쉽게 풀고, 공식 동반 코드와 Temporal·Restate·DBOS·PydanticAI·LangGraph·OPA 등 같은 사상의 오픈소스를 직접 돌려 비교했어요."
metadata:
  type: "article"
  title: "에이전트 런타임 패턴 6선, LLM과 시스템의 경계(SDB)를 설계하는 법"
  date: "2026-12-06"
  repo: "vasundras/agent-runtime-patterns"
  tags: ["AI", "에이전트", "오케스트레이션", "워크플로", "에이전트 프레임워크"]
  reading_minutes: 19
  byline: "arxiv.org/abs/2605.20173 github.com/vasundras/agent-runtime-patterns 읽는 데 19분 v2 (2026-08-11) · commit 2719f07 · 2026-12-06"
  human_page: "../../site/2026-12-06-agent-runtime-patterns.html"
---

# 에이전트 런타임 패턴 6선, LLM과 시스템의 경계(SDB)를 설계하는 법

arXiv:2605.20173 논문의 핵심인 확률-결정 경계(SDB)·3개 관심사·6개 런타임 패턴·5단계 선택 방법론을 그림으로 쉽게 풀고, 공식 동반 코드와 Temporal·Restate·DBOS·PydanticAI·LangGraph·OPA 등 같은 사상의 오픈소스를 직접 돌려 비교했어요.

## 요약

arXiv:2605.20173(Vasundra Srinivasan, 2026-08-11 v2)의 핵심인 확률-결정 경계(SDB)·3개 관심사·6개 런타임 패턴(P1~P6)·5단계 선택 방법론을 10장의 그림과 실행 캡처로 쉽게 풀었어요. MIT 공식 동반 레포(6개 패턴·90일 계약 갱신·Telco 7,043건 투영·모의 평가)와 같은 사상의 오픈소스인 PydanticAI 2.79.0·DBOS 3.7.0까지 직접 로컬에서 돌려 검증하고, Temporal·Restate·Inngest·LangGraph·OPA 등 12개 도구를 한눈에 비교했어요.

**판정: 설계 지침으로 강력 추천해요** 프로덕션 에이전트 장애를 프롬프트가 아니라 아키텍처 경계(SDB)와 척추(State) 문제로 재정의하는 프레임워크예요. 라이브 τ-bench 정량 수치는 없지만, 5단계 선택 술어와 12가지 실패 시그니처, 그리고 Temporal·DBOS·PydanticAI·LangGraph·OPA 조합 가이드는 오늘 당장 설계 리뷰에 바로 쓸 수 있어요.

### 논문이 제안하는 5단계 런타임 설계 절차

1. **1. 런타임 분류**: 대화형(초)·자율형(분)·장기 실행(시간~개월) 중 지배 클래스를 확정해요.
2. **2. 척추(Spine) 확정**: 1시간 초과 대기·입력 복원 불가·대기 중 세계 변화 3술어 모두 참이면 P5(CAS), 아니면 P3(로그)나 무상태를 골라요.
3. **3. 조율(Coord) 감싸기**: 단일 소유·결정 병합이면 P1(계층 위임), 외부 쓰기·부분 실패 허용이면 P2(Scatter-Gather + Saga)를 얹어요.
4. **4. 통제(Control) 경계**: 외부 부작용엔 P4(감독자+고속 규칙 게이트), 법·금전 책임엔 P6(Kill Switch·Escalation·Approval·Throttling)를 둘러요.
5. **5. 콘솔 우선 구축**: 에이전트보다 상태 스키마·관측 3뷰·P4 게이트·감사 로그를 먼저 세워요(The trace is the contract).

### 확률-결정 경계(SDB) — 프로덕션 에이전트의 하중을 견디는 4단 계약

논문의 핵심 주장은 단순해요. LLM 출력은 확률 분포에서 뽑힌 제안일 뿐이고, 그 제안이 현실 세계의 상태(DB·결제·CRM)가 되는 이음매를 `Proposer(LLM) → Verifier(결정론적 검사) → Commit(내구 쓰기) / Reject Signal(타입 명시 거부)` 4단 계약으로 명시해야 한다는 거예요.

저자가 5개 오픈소스 프레임워크(`openai/swarm`, AutoGPT, LangChain, CrewAI, AutoGen)의 호출 지점 21곳을 감사하자 19곳에 이미 암묵적 검증-커밋이 있었고, 공개 에이전트 장애 사후분석 21건 중 15건(71.4%)이 경계 약점에서 터졌으며 수정안 17건(81.0%)이 4요소 중 하나를 보강했어요.

*[그림] 프롬프트 직결형 에이전트와 SDB 4단 계약의 구조 차이, 그리고 논문의 실증 감사 수치예요 (직접 제작).*

*[그림] 3가지 런타임 클래스와 Coordination·State·Control 3×6 패턴 카탈로그, 미래 후보 P7~P9예요 (직접 제작).*

Promptfoo의 GPT-4o→4.1 인젝션 방어율 94%→71% 급락(Verifier 강화로 해결)과 `openai-agents-js` #1104 거부 상태 `completed` 오표기 버그(Reject Signal 수정)가 SDB의 중요성을 단적으로 보여 줘요.

### 아키텍처 모멘텀(μ)과 Replay Divergence — 모델이 좋아져도 장애가 나는 이유

논문은 장기 신뢰성을 `y(t) = μ·t + σ·ξ(t)` 메타포로 풀어요. 새 모델이 나올수록 호출당 분산(`σ`)은 줄지만 유계 노이즈일 뿐이고, 운영 시간 `t`가 길어질수록 패턴과 SDB 강도가 정하는 기울기(`μ`, 아키텍처 모멘텀)가 신뢰성을 지배해요.

특히 추가 전용 이벤트 로그(P3)에서는 로그 자체가 결정론적이어도 로그를 읽는 LLM 소비자가 모델 업그레이드 뒤 다른 이벤트를 내뱉는 `Replay Divergence`가 발생해요. 논문은 이를 P3에서 버전 행 기반 `P5 Shared State Machine`(CAS + 버전 바인딩 타이머)으로 옮겨야 하는 마이그레이션 신호로 정의해요.

*[그림] 신뢰성 분해 y(t) = μt + σξ(t) 그래프와 P3 Replay Divergence 대 P5 CAS 차단 구조예요 (직접 제작).*

*[그림] 5단계 선택 방법론과 5개 워크로드 적용 비교표예요. 같은 Long-Horizon인 번호 이동(P5)과 리드 육성(P3)이 갈라져요 (직접 제작).*

- 19/21 호출 지점: 5개 프레임워크에서 암묵적 SDB 확인
- 71.4 %: 공개 장애 21건 중 SDB 경계 약점 비중
- 81.0 %: 문서화된 수정안 중 SDB 4요소 보강
- -33 %: 모의 평가 P5(80콜) 대 P3(120콜) 호출 수

Step 2의 3가지 척추 술어(1시간 초과 대기·입력만으로 복원 불가·대기 중 세계 변화)가 모두 참인 번호 이동·계약 갱신은 P5, 로그로 복원되는 리드 육성은 P3, 대화형 청구 보조는 무상태로 정확히 갈라져요.

### 90일 계약 갱신 레퍼런스, 12가지 진단 시그니처, 공식 레포 직접 실행

공식 레포 `vasundras/agent-runtime-patterns`(MIT, commit `2719f07`)를 Python 3.12 가상환경에 깔아 6개 패턴, 90일 계약 갱신 통합 예제, IBM Telco 7,043건 투영, τ-bench 모의 평가(N=10, k=4)를 API 키 없이 전부 실행해 봤어요.

90% 환각 할인이 P4 게이트(`max 30%`)에 막혀 P5 `human_required`(v=3)와 P6 에스컬레이션으로 멈추고, P2 피어 B 타임아웃 시 C→A 역순 Saga 롤백, P5 수동 개입 후 구 타이머(`scheduled_at_v=2` vs `now_v=3`) 자동 스킵이 깔끔하게 동작했어요.

*[그림] 90일 계약 갱신 타임라인에서 P1~P6가 맞물리는 흐름과 renewal\_id로 연결된 3개 관측 렌즈예요 (직접 제작).*

*[그림] 직전 모델 리플레이 5단계 분기 진단과 트레이스 증상별 12가지 실패 시그니처 치트시트예요 (직접 제작).*

다만 저장소 내 라이브 LLM 벤치마크 점수는 비어 있고, `contract-renewal/run.py`는 가독성을 위해 P1+P2를 순차 시뮬레이션하며 게이트 거부 시 CRM 레코드를 자동 롤백하지 않고 사람 검토 상태로 보류해요.

### 같은 사상의 오픈소스 12종 비교 & PydanticAI·DBOS 로컬 검증

논문과 같은 '확률 코어 + 결정 런타임' 사상은 실무에서 세 진영으로 구현돼 있어요: 내구 실행 엔진(`Temporal`·`Restate`·`DBOS`·`Inngest`), 에이전트 그래프·타입 안전 런타임(`LangGraph`·`PydanticAI`·`OpenAI Agents SDK`·`Google ADK`·`Mastra`), 결정론적 정책 게이트(`OPA`·`Cedar`·`NeMo Guardrails`·`Pipelock`).

대표 두 도구를 직접 오프라인 실행해 보니, `PydanticAI 2.79.0`은 90% 할인 제안을 `@output_validator`의 `ModelRetry`로 막아 `ToolReturnPart` 거부 신호로 교정한 뒤 커밋했고, `DBOS 3.7.0`(SQLite)은 모델 업그레이드 후 `fork_workflow(start_step=2)` 복구에서 Step #1 체크포인트를 재사용해 LLM 재호출 0회로 Replay Divergence를 원천 차단했어요.

*[그림] 공식 동반 저장소 6개 패턴·90일 갱신·모의 평가(P3 120콜 vs P5 80콜) 로컬 원본 실행 로그예요 (직접 실행).*

*[그림] Temporal·Restate·DBOS·Inngest·LangGraph·PydanticAI·OPA 등 12개 오픈소스의 P1~P6 매핑 지형도예요 (직접 제작).*

Temporal·Restate·DBOS 같은 내구 실행 엔진은 이벤트 로그를 쓰면서도 LLM 호출을 Activity/Step에 격리·메모이제이션해 리플레이 분기 문제를 구조적으로 풀어요.

### 오늘 당장 내 프로젝트에 써먹는 오픈소스 조합과 구축 순서

실시간 대화형 어시스턴트라면 무거운 P5/P6 대신 `PydanticAI`(또는 TS `Mastra`+Zod)와 코드/OPA 게이트로 SDB만 촘촘히 세우고, 며칠~수개월 가는 장기 워크플로라면 `DBOS`(기존 Postgres)·`Restate`·`Temporal`을 척추로 붙이세요.

어떤 스택을 고르든 논문 §4.5의 v1 순서를 지키는 게 핵심이에요: ① 상태 스키마+관측 3뷰 → ② P4 게이트+감사 로그 → ③ 오케스트레이터+워커 1개 → ④ 나머지 워커 → ⑤ P6 4평면(Kill Switch → Escalation → Approval → Throttling).

*[그림] PydanticAI 2.79.0 SDB 거부 루프와 DBOS 3.7.0 SQLite 체크포인트 복구 원본 실행 캡처예요 (직접 실행).*

*[그림] 4가지 프로덕션 시나리오별 오픈소스 조합 가이드와 콘솔 우선 v1 5단계 구축 순서예요 (직접 제작).*

보안·컴플라이언스가 까다로운 팀이라면 코드 안쪽 `OPA`/`Cedar`, 바깥 네트워크·MCP 경계 `Pipelock`, 배포 전 모델 회귀 검사 `Promptfoo`로 3중 방어선을 만들 수 있어요.

### 논문 정독 + 공식 레포·유사 OSS 직접 검증 요약

**강점 · 직접 확인된 것**

- SDB 4단 계약과 3관심사 × 6패턴: 흩어진 에이전트 운영 패턴을 공통 어휘와 과잉 설계 방지 술어로 명쾌하게 정리했어요.
- 공식 레포 100% 로컬 실행 확인: MIT 코드로 P1~P6, 90일 갱신, Telco 7,043건 투영, 모의 평가(P3 120콜 vs P5 80콜)가 API 키 없이 동작해요.
- 유사 OSS 2종 실증: PydanticAI 2.79.0(`ModelRetry`→`ToolReturnPart`)과 DBOS 3.7.0(`fork_workflow` 재호출 0회)으로 핵심 주장을 코드로 입증했어요.
- 12가지 실패 시그니처와 5단계 분기 진단: 직전 모델 리플레이로 기능 버그·드리프트·분산을 가르는 실무 치트시트가 유용해요.

**한계 · 주의할 점**

- 라이브 LLM 벤치마크 수치 미수록: τ-bench 어댑터·하네스만 배포하고 실제 모델 비교 점수는 논문·레포 어디에도 없어요.
- 저자 단독 구성 사례·분류: 5개 워크로드는 비배포 가상 적용이고 21건 장애 분류도 저자 1인 판정이에요.
- 구 모델 체크포인트 의존: 호스팅 모델 제공자가 이전 버전을 은퇴시키면 5단계 진단의 4번 단계(리플레이)를 돌릴 수 없어요.
- 라이선스 주의: arXiv 메타데이터(CC BY-NC-ND 4.0)와 논문 본문(CC-BY 4.0) 표기가 다르고, 유사 OSS 중 Restate(BSL-1.1)·Inngest(SSPL-1.0)는 소스 공개형이에요.

### 어디에 써먹을 수 있을까

- **실시간 상담·사내 어시스턴트에 SDB 정책 게이트만 빠르게 세울 때** [해 봤어요]: PydanticAI(`@output_validator` + `ModelRetry`)와 결정론적 코드/OPA 게이트 조합으로 90% 할인 같은 환각 제안을 커밋 전에 차단하는 흐름을 직접 실행해 확인했어요.
- **며칠~수개월 멈췄다 재개되는 계약·결제·승인 워크플로를 설계할 때** [해 봤어요]: 공식 레포의 P5 CAS 상태 머신·버전 타이머와 DBOS 3.7.0 SQLite `fork_workflow`로 모델 업그레이드 시 Replay Divergence가 0건임을 직접 확인했어요.
- **팀 아키텍처 리뷰에서 에이전트 런타임 스택을 결정할 때** [일부만 해 봤어요]: Step 1~5 결정 술어로 6줄짜리 ADR을 작성해 대화형(척추 없음)·리드 육성(P3)·계약 갱신(P5)처럼 과잉 설계를 줄일 수 있어요.
- **고규제·멀티테넌트 환경에서 다중 방어선과 CI 회귀 게이트를 둘 때** [아이디어]: 내부 정책 엔진(OPA/Cedar) + 외부 이그레스/MCP 프록시(Pipelock) + 모델 업그레이드 회귀 검사(Promptfoo) 조합을 설계에 적용할 수 있어요.

### 설치 전에 알아 둘 것

- [낮음] 논문 본문 끝에는 `CC-BY 4.0`이라 적혔지만 arXiv 초록 페이지 메타데이터는 `CC BY-NC-ND 4.0`으로 등록돼 있어요(동반 코드 `vasundras/agent-runtime-patterns`는 MIT). 논문 원문 재배포 시 확인이 필요해요.
- [낮음] 유사 사상 오픈소스 중 Temporal·DBOS·LangGraph·PydanticAI·OpenAI Agents SDK는 MIT, OPA·Cedar·Google ADK·NeMo·Mastra는 Apache-2.0이지만, Restate(BSL-1.1)와 Inngest(SSPL-1.0)는 소스 공개 라이선스예요.

### 바로 시작하려면

동반 코드는 MIT 라이선스이며 StubLLM 내장으로 API 키 없이 6개 패턴과 90일 갱신 예제를 바로 실행할 수 있어요.

```
git clone --depth 1 https://github.com/vasundras/agent-runtime-patterns
cd agent-runtime-patterns && uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pydantic langgraph langchain-core anyio tenacity
.venv/bin/python examples/contract-renewal/run.py
uv pip install pydantic-ai-slim dbos
```

## 세 줄 요약

- **무엇을 말하는 논문인가요:** `arXiv:2605.20173`은 프로덕션 LLM 에이전트 장애의 본질을 모델 결함이 아닌 **확률-결정 경계(SDB: Proposer·Verifier·Commit·Reject)**의 설계 부재로 보고, 3개 관심사(Coordination·State·Control)와 6개 런타임 패턴(P1~P6), 5단계 선택 방법론을 제시해요.
- **직접 돌려 보니 어땠나요:** MIT 공식 동반 레포(6개 패턴·90일 계약 갱신·Telco 7,043건 투영·모의 평가)와 같은 사상의 오픈소스인 **PydanticAI 2.79.0**(`ModelRetry` 거부 루프)·**DBOS 3.7.0**(SQLite 체크포인트로 모델 업그레이드 시 Replay Divergence 차단)을 로컬에서 모두 키 없이 실행·검증했어요. 단, 논문 자체에 라이브 τ-bench 실측 점수는 없고 5개 워크로드도 저자 구성 사례예요.
- **누구에게 맞나요:** 프롬프트 튜닝만으로 프로덕션 에이전트 사고를 막는 데 한계를 느낀 백엔드·AI 엔지니어에게, 오늘 당장 Temporal·Restate·DBOS·LangGraph·PydanticAI·OPA 중 무엇을 조합해야 할지 가르는 설계 지침으로 딱 맞아요.

프로덕션 LLM 에이전트를 운영하다 보면 “모델이 또 이상한 소리를 했네” 싶은 순간이 와요. 고객에게 90% 할인 쿠폰이 그대로 발송되거나, 며칠 쉬었다가 재개된 워크플로가 이미 단종된 요금제를 권하거나, 새 모델로 업그레이드했더니 어제까지 잘 돌던 이벤트 파이프라인이 전혀 다른 결과를 뱉어 내는 식이에요.

바순드라 스리니바산(Vasundra Srinivasan)이 2026년 5월 공개하고 8월 개정판(v2)을 낸 논문 [*A Methodology for Selecting and Composing Runtime Architecture Patterns for Production LLM Agents* (arXiv:2605.20173)](https://arxiv.org/abs/2605.20173)는 이 사고들을 한 문장으로 뒤집어 놓아요. **“겉으로는 모델 실패처럼 보이지만, 실제로는 모델이 추론을 시작하기도 전에 팀이 내린 아키텍처 결정의 실패”**라는 거예요.

이 글에서는 26쪽 분량의 논문 원문과 공식 동반 저장소([vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns))를 10장의 다이어그램과 실행 캡처로 쉽게 풀어 드릴게요. 여기서 그치지 않고 논문의 사상을 실제 프로덕션에서 구현한 오픈소스들(**Temporal·Restate·DBOS·Inngest·LangGraph·PydanticAI·OpenAI Agents SDK·Google ADK·Mastra·OPA·Cedar·NeMo Guardrails·Pipelock**)을 한눈에 비교하고, 대표 도구 두 가지를 직접 로컬에서 실행해 논문의 핵심 주장이 코드 레벨에서 어떻게 작동하는지까지 확인해 봤어요.

## 한눈에 보는 논문 메타데이터와 문제의식

먼저 논문 원문(v2, LaTeX 소스 기준)과 공식 GitHub 저장소에서 확인한 사실부터 깔끔하게 정리할게요.

| 항목 | 확인된 사실 |
| --- | --- |
| **제목** | A Methodology for Selecting and Composing Runtime Architecture Patterns for Production LLM Agents |
| **저자 · 소속** | Vasundra Srinivasan (AI Architect, Independent Researcher; O'Reilly *Data Engineering for Multimodal AI* 저자; Stanford School of Engineering. 동반 레포 README에는 AI Architect Director, Salesforce 경력이 병기돼 있고 논문은 독립 연구로 명시) |
| **공개일 · 판본** | v1 2026-05-19 · v2 2026-08-11 · 26쪽, 그림 2장, 표 6개 (cs.AI, cs.SE) |
| **공식 코드 · 데이터** | [vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns) (commit `2719f07`, ★ 20, 2026-12-06 기준) · LangGraph + Google ADK 6개 패턴, 90일 계약 갱신 예제, IBM Telco 7,043건 데이터, τ-bench 평가 하네스 |
| **라이선스** | 동반 코드 **MIT** · 논문은 본문 끝(Companion artifacts)에 `CC-BY 4.0`이라 적었지만 arXiv 초록 페이지 메타데이터는 `CC BY-NC-ND 4.0`으로 등록돼 있어 재배포 시 확인 필요 |
| **다루지 않는 범위** | RAG 인덱싱, 모델 선택, 프롬프트 관리, 평가 하네스 자체는 런타임 앞단(upstream)으로 보고 범위 밖으로 분리 |

이 논문이 다른 에이전트 논문들과 갈라지는 지점은 명확해요. “에이전트를 어떻게 더 똑똑하게 생각하게 만들까(CoT, Reflexion, Multi-agent Debate)”를 묻지 않아요. 대신 **“확률적으로 흔들리는 모델 출력이 어떻게 안전하게 현실 세계의 상태(DB, 결제, CRM, 이메일)가 되게 만들 것인가”**라는 순수 런타임 엔지니어링 질문에 집중해요.

## 핵심 원시 개념 — 확률-결정 경계(SDB) 4단 계약

논문의 가장 큰 기여는 그동안 다들 얼렁뚱땅 구현하면서도 이름이 없던 한 이음매에 이름을 붙인 거예요. 바로 **확률-결정 경계(Stochastic-Deterministic Boundary, SDB)**예요.

식당 주방에 비유하면 바로 와닿아요. LLM은 창의적인 **셰프(Proposer)**예요. 매일 약간씩 다른 요리를 제안할 수 있어요. 만약 셰프가 만든 접시가 아무 검수 없이 손님 식탁으로 직행하면, 어느 날 원가 90% 손실 메뉴나 알레르기 재료가 들어간 접시가 그대로 나가요. 그래서 주방과 홀 사이에 **검수관(Verifier)**을 세우고, 검수를 통과한 접시만 **서빙(Commit)**하며, 탈락한 접시는 “소금 과다, 30% 이하로 재조리”처럼 이유가 적힌 **반려 전표(Reject Signal)**를 붙여 주방으로 돌려보내는 거예요.

*[그림] 그림 1. 경계가 흐릿한 기존 에이전트와 SDB 4단 계약(Proposer → Verifier → Commit / Reject Signal)의 구조 차이, 그리고 논문이 제시한 실증 감사 수치예요 (논문 §1, §2.3 기반 직접 제작).*

논문은 SDB를 단순한 아이디어로만 주장하지 않고 두 가지 실증 조사를 근거로 깔아요.

- **5개 오픈소스 프레임워크 코드 감사:** `openai/swarm`, AutoGPT, LangChain Agents, CrewAI, Microsoft AutoGen의 LLM→액션 호출 지점 21곳을 훑어보니 **19곳(90.5%)**에 이미 어떤 형태로든 검증·커밋 로직이 들어 있었어요. `openai/swarm`의 `core.py`처럼 스키마 검사 없는 1줄 JSON 파싱부터, MetaGPT `ActionNode`의 Pydantic+자동 리뷰 루프까지 강도만 천차만별이었을 뿐 모두가 같은 경계를 암묵적으로 재발명하고 있었다는 거예요.
- **공개 에이전트 장애 사후분석(Post-mortem) 21건 분류:** 21건 중 **15건(71.4%)**이 모델 지능 자체가 아니라 SDB 경계의 약점에서 발생했고, 문서화된 수정안의 **17건(81.0%)**이 4요소 중 하나를 보강하는 방향이었어요.

논문이 꼽은 두 대표 사례가 특히 뼈아파요. 첫째는 Fieldbook에서도 따로 다룬 [Promptfoo](2026-12-01-promptfoo.html)의 보고예요. 한 고객사가 똑같은 평가 하네스에서 모델만 GPT-4o에서 GPT-4.1로 올렸더니 프롬프트 인젝션 방어율이 **94%에서 71%로 23%p 급락**했어요. 해결책은 프롬프트 재작성이 아니라 출력 분류기와 엄격한 도구 게이팅, 즉 **Verifier 강화**였어요.

둘째는 `openai/openai-agents-js` 이슈 #1104예요. 거부된 도구 호출 결과를 모델에 돌려줄 때 상태 값이 `status: 'completed'`로 찍히는 버그 때문에, 모델이 “실행이 성공했구나”라고 환각하며 다음 단계로 넘어가 버렸어요. 메인테이너의 수정안은 거부 신호를 `status: 'incomplete'`로 바꾸는 것이었어요. **Reject Signal의 타입 설계**가 주변부가 아니라 계약의 핵심이라는 증거예요.

## 3가지 런타임 클래스, 3개 관심사, 6개 패턴(P1~P6)

SDB라는 벽돌 하나를 손에 쥐었다면, 이제 그 벽돌로 집을 짓는 설계도가 필요해요. 논문은 에이전트 워크로드를 실행 기간과 ‘비행 중 세계 변화 여부’에 따라 **3가지 런타임 클래스**로 나누고, 그 위에서 모든 런타임이 답해야 하는 **3개 직교 관심사(Coordination·State·Control)**와 **6개 패턴(P1~P6)**을 정리해요.

*[그림] 그림 2. 3가지 런타임 클래스와 3×6 패턴 카탈로그예요. 각 패턴이 물려받은 분산 시스템 원리와 LLM 워커에서 바뀌는 결정적 지점, 그리고 다음 후보 패턴(P7~P9)까지 한눈에 묶었어요 (논문 §2, §3, §7.1 기반 직접 제작).*

논문의 기하학적 요약 한 줄이 전체를 꿰뚫어요.

> State가 척추다(State is the spine). Coordination이 그 척추를 감싸고, Control이 전체의 경계를 짓는다. 하나만 고르는 게 아니라 세 관심사의 교집합 위에 런타임을 세운다.

### 6개 패턴이 고전 분산 시스템에서 달라지는 지점

P1~P6은 사실 수십 년 된 분산 시스템 고전(Hewitt Actor, Garcia-Molina Saga, Kreps The Log, Spanner·Petri Net, Erlang OTP)의 직계 후손이에요. 재미있는 점은 **“워커가 결정론적 함수가 아니라 확률적 LLM으로 바뀔 때 무엇이 깨지는가”**를 패턴마다 정확히 짚어 준다는 거예요.

1. **P1. Hierarchical Delegation (계층 위임 · Coordination):** 오케스트레이터 1개가 전문 서브에이전트 N개에 일을 나누고 합쳐요. 함정은 두 가지예요. 병합(Merge)을 LLM에게 맡기면 특정 서브에이전트 편향이 생기니 **병합은 반드시 결정론적 코드**로 해야 하고, 서브에이전트가 자체 재시도 루프를 돌리면 부모 데드라인이 깨지니 **재시도 예산은 부모만 쥐어야 해요**.
2. **P2. Scatter-Gather + Saga (병렬 분산+보상 · Coordination):** 여러 외부 시스템에 병렬로 호출하고, 중간에 피어 B가 실패하면 이미 결제·CRM에 쓰기를 마친 피어 C·A를 **역순·멱등 보상 트랜잭션**으로 되돌려요. 보상 코드가 본래 작업 코드보다 길어지기 시작하면 Saga를 키울 게 아니라 **원래 액션을 더 잘게 쪼개야 해요**.
3. **P3. Event-Driven Sequencing (이벤트 로그 · State):** 추가 전용(append-only) 이벤트 로그를 진실 원천으로 두고 소비자가 구독해 새 이벤트를 발행해요. 감사·분기·시간 여행 디버깅에 강하지만, **로그를 읽는 소비자가 LLM이면 모델 버전이 바뀔 때 리플레이 결과가 달라지는 치명적 결함(Replay Divergence)**이 생겨요.
4. **P5. Shared State Machine (공유 상태 머신 · State):** 버전 번호가 붙은 내구 행(Durable Row)이 진실 원천이에요. 무상태 워커는 현재 상태와 허용 전이 목록(`ALLOWED_TRANSITIONS`)만 보고 다음 상태를 제안하고, 저장소는 **CAS(Compare-and-Swap)**로 구버전 쓰기를 거부해요. `human_required`를 “누락된 이벤트”가 아니라 **1급 상태**로 두고, 타이머에도 예약 시점 버전을 묶어 수동 개입 뒤 구 타이머가 덮어쓰는 사고를 막아요.
5. **P4. Supervisor + Gate (감독자+정책 게이트 · Control):** Erlang OTP의 1:1 감독처럼 죽은 워커는 지수 백오프로 독립 재시작하되 `max_restarts`를 넘기면 무한 루프 대신 사람에게 올려요. 나란히 서는 정책 게이트는 외부 쓰기 직전에 위반 액션을 차단하는데, **게이트 안에 LLM을 넣으면 본 작업보다 느려지므로 반드시 코드나 고속 규칙 엔진**이어야 해요.
6. **P6. Human in the Loop (사람 개입 4평면 · Control):** 막연히 “사람이 승인한다”가 아니라 4개 평면으로 쪼개요. ① **Kill Switch**(약 1초 내 취소 토큰 회수 — 시작점이 아니라 모든 도구 호출 경계마다 검사), ② **Escalation**(`suspend(reason)`으로 내구 정지 후 큐 적재), ③ **Approval**(SLA 내 동기 대기, 만료 시 보수적 거부), ④ **Throttling**(분당·일당 폭발 반경 상한). v1에 네 개를 다 못 넣어도 되지만, **무엇을 왜 v2로 미뤘는지 문서로 남겨야 해요**.

패턴 번호가 P1~P6으로 깔끔한 이유는 카탈로그가 닫혀 있지 않기 때문이에요. 논문 §7.1은 같은 발견 절차(어느 관심사인가 · 기존 패턴이 못 막는 실패 모드는 무엇인가 · 타입 계약은 무엇인가)를 통해 다음에 편입될 후보 3개를 예고해요: **P7. Shared Memory Store**(세션·테넌트를 가로지르는 버전 관리 기억 — Fieldbook의 [Letta](2026-12-04-letta.html)·[Graphiti](2026-12-04-graphiti.html)가 씨름하는 영역), **P8. Tenant Isolation**(도구 호출·게이트·스로틀·감사 로그의 테넌트 완전 격리), **P9. Cross-Runtime Handoff**(장기 실행 프로세스와 실시간 대화형 에이전트 간 왕복 인계).

## 왜 좋은 모델로 바꿔도 실패할까 — 아키텍처 모멘텀과 Replay Divergence

이 논문에서 개발자들이 가장 많이 인용할 개념 두 가지가 바로 **아키텍처 모멘텀(Architectural Momentum, μ)**과 **재실행 분기(Replay Divergence)**예요.

*[그림] 그림 3. 왼쪽은 운영 시간 t에 따라 호출 분산(σ)보다 아키텍처 모멘텀(μ)이 신뢰성을 지배하는 구조이고, 오른쪽은 P3 이벤트 로그에서 발생하는 Replay Divergence를 P5 상태 머신이 어떻게 차단하는지 보여 줘요 (논문 §1, §5.1 기반 직접 제작).*

논문은 프로덕션 에이전트의 시간에 따른 신뢰성을 아주 단순한 식 `y(t) = μ·t + σ·ξ(t)`로 분해해요. 여기서 저자 스스로 **“엄밀히 유도된 물리 공식이 아니라 구조적 직관을 위한 개념적 메타포(stylized framing)”**라고 분명히 선을 그어요. 의미는 명쾌해요.

- **σ (호출당 분산):** 같은 입력·프롬프트에서도 LLM이 뱉는 확률적 흔들림이에요. 모델 세대가 올라가고 temperature를 낮추고 프롬프트 캐싱을 쓰면 점점 작아져요. 하지만 노이즈 `σ·ξ(t)`는 아무리 커도 일정 범위 안에 갇혀(bounded) 있어요.
- **μ (아키텍처 모멘텀):** 런타임 패턴 선택과 SDB 강도가 만드는 장기 기울기예요. 운영 시간 `t`에 곱해져 복리로 쌓이기 때문에, 특히 며칠~수개월 도는 장기 실행 에이전트에서는 모델이 아무리 좋아져 σ가 줄어도 **μ가 음수면 신뢰성은 계속 미끄러져요**.

여기에 모델 세대교체 순간에 불쑥 튀어나오는 이산적 장애가 바로 **Replay Divergence**예요. P3(이벤트 소싱)에서는 이벤트 로그 자체는 100% 결정론적이에요. 문제는 그 로그를 구독해 다음 이벤트를 뱉는 소비자가 LLM이라는 점이에요. `usage_drop → plan_eol`이라는 똑같은 로그를 `Sonnet 4.5`로 리플레이하면 20% 할인을 제안하는데, `Sonnet 4.6`으로 리플레이하면 35% 할인을 제안해 정책 위반을 일으키는 식이에요. **로그가 아니라 ‘LLM 소비자가 만든 투영(projection)’이 실질적인 진실 원천이 되어 버린 순간, 시스템은 모델 버전에 종속**돼요.

## 5단계 패턴 선택 방법론과 5개 워크로드 적용

패턴 6개를 알았다고 끝이 아니에요. 실무에서 제일 흔한 실수는 “멋져 보이니까 다 붙이자”며 대화형 챗봇에 무거운 상태 머신과 승인 큐를 얹어 지연 시간만 망치는 거예요. 논문 §4는 감 대신 결정 술어(Predicate)를 순서대로 통과시켜 **6줄짜리 아키텍처 결정 기록(ADR)**을 만드는 5단계 절차를 제안해요.

*[그림] 그림 4. 5단계 선택 방법론의 게이트 조건과 5개 워크로드 적용 결과예요. 둘 다 Long-Horizon인 번호 이동(P5)과 리드 육성(P3)이 Step 2의 2번 술어 하나로 갈라지는 대조가 핵심이에요 (논문 §4, §6 기반 직접 제작).*

다섯 단계 중 가장 비싸고 되돌리기 어려운 결정은 **Step 2(척추 확정)**예요. 논문은 시니어 엔지니어의 서면 승인 없이는 다음 단계로 넘어가지 말라고 못 박아요. 세 가지 질문을 던져서 **모두 ‘예’일 때만 P5(공유 상태 머신)**를 골라요.

1. 워크플로가 1시간 이상 멈추거나 외부 응답을 기다리는가?
2. 멈춘 시점의 상태를 최초 입력만으로는 완전히 복원할 수 없는가?
3. 멈춰 있는 동안 외부 세계(가격, 정책, 상품 상태, 규제)가 바뀔 수 있는가?

그림 4 아래 표가 이 방법론이 단순 체크리스트가 아니라는 증거를 보여 줘요. **번호 이동(Number Port-in)**과 **영업 리드 육성(Lead Warming)**은 둘 다 며칠~몇 주 걸리는 `Long-Horizon` 워크로드예요. 하지만 번호 이동은 통신사 응답·번호 풀 예약·규제 타이머가 얽혀 원본 요청만으로는 복원이 불가능하므로 **P5 + P2(Saga) + P6 Full**을 고르는 반면, 리드 육성은 이메일·SMS 접촉 로그와 최신 리드 점수만으로 상태를 복원할 수 있고 실패한 문자 발송은 보상할 트랜잭션이 아니라 또 하나의 이벤트일 뿐이므로 **P3 + P1 + P6 Light**로 가볍게 끝나요.

그리고 Step 5는 이 논문이 가장 강하게 미는 실무 원칙이에요: **“에이전트보다 운영 콘솔을 먼저 만들어라(Build the dashboard before the agent. The trace is the contract).”** 상태 스키마와 관측 렌즈(1단계), P4 정책 게이트와 감사 로그(2단계)를 v1 뒤로 미루는 것이 나중에 척추를 마이그레이션할 때 감사 이력이 비어 생기는 가장 비싼 기술 부채라는 거예요.

## 90일 계약 갱신 레퍼런스와 운영 진단 5단계

논문 §5~6은 6개 패턴이 한 워크플로에서 어떻게 맞물리는지 보여 주기 위해 **통신사 90일 계약 갱신**을 대표 레퍼런스로 삼았어요. 계약 만료 90일 전에 윈도우가 열리고, 중간에 요금제 단종(`product_eol`)·고객사 합병·규제 변경 같은 사건이 터지며, 최종적으로 갱신·재구성·이탈 중 하나로 닫히는 프로세스예요.

*[그림] 그림 5. 공식 레퍼런스(examples/contract-renewal/run.py)의 90일 갱신 타임라인이에요. 90% 환각 할인이 P4 게이트에 막혀 P5 human\_required 1급 상태와 P6 에스컬레이션으로 멈추고, Operational·Business·Compliance 3개 관측 렌즈가 renewal\_id 하나로 관통해요 (직접 제작).*

이렇게 만들어 운영에 올렸는데 어느 날 종단 성공률이 떨어졌다면 어디부터 뒤져야 할까요? 논문 §5.4는 **분기별 실패 배치 진단 5단계**와 **패턴별 12가지 실패 시그니처**를 짝지어 줘요. 핵심 아이디어는 간단해요. 실패한 입력 배치를 **직전 모델 버전에서 리플레이**해 보는 거예요.

*[그림] 그림 6. 직전 모델 리플레이 한 번으로 ‘기능 버그 vs Replay Divergence vs 호출 분산’을 갈라내고, 트레이스 증상에 따라 12가지 구조적 처방을 적용하는 진단 치트시트예요 (논문 §5.2, §5.4 기반 직접 제작).*

- **직전 모델에서도 똑같이 실패하면:** 모델 탓이 아니라 **기능 결함(Functional)**이에요. 그림 6 아래의 12가지 실패 시그니처(예: P1 자식 재시도 초과, P2 비멱등 보상, P4 게이트 지연, P5 p99 CAS 3회 초과, P6 도구 경계 취소 토큰 미검사)에 트레이스를 대조해 구조를 고쳐요.
- **직전 모델에서는 멀쩡히 통과하면:** 전형적인 **Replay Divergence**예요. 척추가 모델 버전에 노출됐다는 신호이므로 P3에서 P5로 전환할 타이밍이에요.
- **두 모델 모두에서 재현이 안 되면:** 호출당 확률 **분산(Variance)**이에요. `pass^k`의 시행 횟수 `k`를 늘려 일관성을 다시 재고 온도·프롬프트·검증기를 조여요.

## 공식 동반 저장소 직접 실행해 보니 (코드 감사와 실측)

눈으로만 읽으면 추상적일 수 있어서 공식 동반 레포 [vasundras/agent-runtime-patterns](https://github.com/vasundras/agent-runtime-patterns)(MIT, commit `2719f07`)를 클론해 Python 3.12 가상환경에서 **6개 패턴 전부, 90일 계약 갱신 통합 예제, IBM Telco 데이터 투영 스크립트, τ-bench 모의 평가 하네스**를 직접 돌려 봤어요. 모든 예제에 오프라인 `StubLLM`이 들어 있어 API 키 없이 3초 만에 의존성을 깔고 전부 실행할 수 있었어요.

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

*[그림] 그림 7. 공식 저장소(commit 2719f07)를 로컬에서 직접 실행한 원본 로그예요. 90% 할인 게이트 차단(왼쪽 위), P2 피어 B 타임아웃 후 C→A 역순 롤백(오른쪽 위), P5 버전 불일치 타이머 스킵(오른쪽 중간), 모의 평가 P3 120콜 대 P5 80콜(왼쪽 아래)이 선명하게 확인돼요 (직접 실행).*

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

코드를 뜯고 직접 실행하면서 논문 본문만 읽을 때는 보이지 않던 실무 디테일 네 가지를 확인했어요.

- **IBM Telco 실제 데이터 투영 확인:** `data/load_telco.py`는 공개 IBM Telco Customer Churn 7,043건(갱신 2,858 · 제안 후 갱신 2,053 · 이탈 1,655 · 재구성 263 · 에스컬레이션 214)을 그대로 상태 머신 시나리오로 투영하고, 100건 고정 서브셋(갱신 71 · 이탈 23 · 재구성 4 · 에스컬레이션 2)을 τ-bench 형식 JSON으로 뽑아내요.
- **모의 평가에서 드러난 P3 대 P5 호출 구조 차이:** `evals/run_eval.py --mock`을 N=10, k=4(각 40트라이얼)로 돌려 보니 둘 다 모의 `pass^4`는 `0.700`으로 같았지만, 넓은 이벤트 제안 방식인 P3는 트라이얼당 3스텝(총 **120회 호출**, 모의 추정 $0.04)이 필요했던 반면 좁은 상태 전이 방식인 P5는 2스텝(총 **80회 호출**, $0.02)으로 호출 수가 **33% 적었어요**.
- **교육용 예제와 프로덕션 구현의 간극:** `examples/contract-renewal/run.py`는 코드를 위에서 아래로 읽기 쉽게 하려고 P1+P2 팬아웃을 병렬이 아닌 순차 실행으로 흉내 냈고, Phase 2에서 `sub:contract`가 CRM에 쓴 레코드(`crm-r-8f3a-0`)는 Phase 4에서 90% 할인 게이트가 거부될 때 자동 롤백하지 않고 사람 검토 상태(`human_required`)에 그대로 둔 채 멈춰요. 실서비스라면 보류된 CRM 초안의 만료·정리 정책까지 챙겨야 해요.
- **라이브 모델 벤치마크 수치는 비어 있음:** `evals/README.md`에도 적혀 있듯 이 저장소는 “단위 테스트 러너(하네스)를 배포하는 것이지 실측 점수를 발표하는 게 아니다”라는 입장이고, 저장소 안 `evals/results/`에 커밋된 `p3/p5_claude-sonnet-4-6_n5_k1.jsonl`도 5건짜리 소규모 스모크 테스트 흔적뿐이에요.

## 비슷한 사상을 구현한 오픈소스·소프트웨어 비교

동반 레포 README 끝부분에 아주 정직한 한 줄이 있어요. *“이 저장소는 프레임워크가 아니다. LangGraph와 ADK는 도구일 뿐이고, 똑같은 6개 패턴은 Temporal, Restate, Inngest, Durable Objects, BPMN 엔진에서 계속 다시 나타난다.”*

실제로 2026년 현재 프로덕션 에이전트 생태계를 들여다보면, “확률적 LLM 코어 + 결정론적 런타임 외피”라는 논문의 사상은 크게 **세 진영의 오픈소스·소프트웨어**로 이미 구현돼 있어요. 2026-12-06 기준 GitHub API와 공식 LICENSE 파일까지 확인해 P1~P6 매핑 표로 정리했어요.

*[그림] 그림 8. 논문과 같은 사상을 구현한 12개 오픈소스·소프트웨어의 P1~P6 매핑 지형도예요. 스타 수와 라이선스(MIT·Apache-2.0 vs BSL-1.1·SSPL-1.0)는 2026-12-06 GitHub API와 공식 LICENSE 원문을 직접 확인했어요 (직접 제작).*

### A. 내구 실행 엔진 — Temporal · Restate · DBOS · Inngest

장기 실행(Long-Horizon) 에이전트를 다룰 때 가장 강력한 해법을 쥐고 있는 진영이에요. 특히 흥미로운 지점은 **이 엔진들이 논문이 경고한 Replay Divergence를 어떻게 풀어내는가**예요.

- **[Temporal](https://github.com/temporalio/temporal) (★ 24,899 · MIT · Go):** 내구 실행(Durable Execution)의 사실상 표준이에요. 겉으로는 이벤트 히스토리 리플레이(P3) 방식이지만, **모든 비결정적 LLM 호출을 Activity 안에 격리하고 그 반환값을 이벤트 히스토리에 영구 기록**해요. 워커가 죽었다가 새 모델 배포 뒤 재시작돼도 워크플로 리플레이는 LLM을 다시 부르지 않고 기록된 결과를 그대로 재생해요. Saga 보상(P2), Signal/Update 기반 사람 승인(P6), 수개월짜리 내구 타이머까지 1급 기능이고, OpenAI Agents SDK·PydanticAI와 공식 통합도 제공해요. 단, 별도 Temporal 서버 클러스터 운영 부담이 있어요.
- **[Restate](https://github.com/restatedev/restate) (★ 4,788 · BSL-1.1 · Rust):** Rust 단일 바이너리로 뜨는 경량 내구 실행 엔진이에요. 키 단위로 단일 쓰기 직렬화와 내구 상태를 보장하는 **Virtual Object**가 논문의 **P5(공유 상태 머신)**에 가장 가깝고, `ctx.run()`으로 LLM 출력을 저널링하며, **Awakeable** 프리미티브로 사람 승인(P6) 대기를 깔끔하게 짜요. 다만 라이선스가 Apache/MIT가 아니라 소스 공개형 **BSL 1.1**이에요.
- **[DBOS](https://github.com/dbos-inc/dbos-transact-py) (★ 1,727 · MIT · Python/TS):** 별도 오케스트레이션 서버 없이 **기존 PostgreSQL(개발은 SQLite) 테이블에 워크플로와 `@DBOS.step()` 체크포인트를 바로 저장**해요. 인프라를 하나도 늘리기 싫은 팀이 P5급 내구성과 스텝 메모이제이션을 얻는 가장 가벼운 경로예요.
- **[Inngest](https://github.com/inngest/inngest) (★ 6,103 · SSPL-1.0 · Go):** 이벤트 스트림 기반(**P3**) 내구 함수 플랫폼이에요. `step.run`·`step.waitForEvent`·테넌트별 동시성/속도 제한(**P6 Throttling + P8**)이 탁월해서 논문의 ‘주문 누락 스캐너’나 ‘리드 육성’ 같은 이벤트 중심 워크플로에 꼭 맞아요. 자체 호스팅 시 라이선스(**SSPL 1.0**) 확인이 필요해요.

### B. 에이전트 그래프·타입 안전 런타임 — LangGraph · PydanticAI · OpenAI Agents SDK · Google ADK · Mastra

LLM 호출 경계(SDB)와 멀티 에이전트 조율(P1), 사람 인터럽트(P6)를 코드로 가장 손쉽게 짜게 해 주는 프레임워크들이에요.

- **[LangGraph](https://github.com/langchain-ai/langgraph) (★ 45,895 · MIT · Python/TS):** 논문 동반 레포의 주력 스택이에요. 타입이 정해진 상태 객체(`TypedDict`)와 조건부 엣지로 상태 머신(P5)을 표현하고, Postgres/SQLite Checkpointer와 `interrupt()` / `Command(resume=...)`로 사람 승인(P6)과 시간 여행 디버깅을 지원해요.
- **[PydanticAI](https://github.com/pydantic/pydantic-ai) (★ 21,551 · MIT · Python):** 논문의 **SDB 4단 계약을 가장 교과서적으로 구현한 라이브러리**예요. 출력 스키마와 `@agent.output_validator`가 결정론적 Verifier 역할을 하고, 위반 시 `ModelRetry` 예외를 던지면 타입이 명시된 거부 신호로 모델에게 자동 회신돼요. 게다가 자체 내구 엔진을 발명하는 대신 Temporal·DBOS·Prefect와 공식 어댑터로 결합해요.
- **[OpenAI Agents SDK](https://github.com/openai/openai-agents-python) (★ 31,061 · MIT · Python/TS):** 논문이 직접 인용한 `openai/swarm`의 후속작이자 이슈 #1104의 당사자예요. `Handoffs`(P1), 병렬/동기 `Input/Output Guardrails`(P4), 도구 승인(P6), 그리고 Temporal 공식 통합을 갖췄어요.
- **[Google ADK](https://github.com/google/adk-python) (★ 22,565 · Apache-2.0 · Python):** 논문 레포의 P1/P6 레퍼런스예요. `ParallelAgent`·`SequentialAgent`·`LoopAgent`로 조율을 결정론적으로 고정하고, `before_tool_callback`으로 P4 게이트를 꽂아요.
- **[Mastra](2026-12-01-mastra.html) (Fieldbook 분석 완료 · TypeScript · Apache-2.0):** TypeScript 팀이라면 가장 눈여겨볼 선택지예요. `.then()`·`.parallel()`·`.suspend()`·`.resume()`으로 상태 기반 워크플로와 사람 대기를 짜고, 논문이 강조한 ‘운영 콘솔(Studio)’이 기본 딸려와요.

### C. 결정론적 정책 게이트 & 학술 선행 시스템

- **[OPA](https://github.com/open-policy-agent/opa) (★ 12,568 · Apache-2.0 · Go) & [Cedar](https://github.com/cedar-policy/cedar) (★ 1,924 · Apache-2.0 · Rust):** 논문 P4가 “게이트 안에 LLM을 넣지 말고 고속 규칙 엔진을 써라”고 할 때의 정석이에요. Rego(OPA)나 Cedar 정책으로 도구 호출 권한·할인 상한·테넌트 격리를 LLM 호출 0회, 마이크로초~서브밀리초 단위로 판정해요.
- **[NVIDIA NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails) (★ 7,645 · Apache-2.0 · Python):** 논문 P4의 직접 인용 대상이에요. Colang 언어로 입출력·실행 레일을 선언하지만, 내부에 LLM 기반 레일을 섞으면 P4 실패 시그니처(“게이트가 본 작업보다 느림”)에 걸릴 수 있어 결정론적 레일과 구분해 써야 해요.
- **[Pipelock](2026-12-01-pipelock.html) & [Promptfoo](2026-12-01-promptfoo.html) (Fieldbook 분석 완료):** Pipelock은 에이전트 코드 바깥의 네트워크·MCP 길목에서 비밀값 유출과 금지 도구를 결정론적으로 막는 외부 P4 게이트예요. Promptfoo는 모델 업그레이드 때 94%→71% 식의 정책 회귀를 배포 전 CI에서 잡아내는 회귀 게이트로 맞물려요.
- **학술 선행 연구 — SagaLLM & ALAS:** 논문 §7은 Chang 등(2025)의 **SagaLLM**(독립 검증 에이전트 + 체크포인트 + 자동 Saga 보상)과 **ALAS**(실행 이력 추적 + 국소 보상 재계획)을 가장 가까운 선행 연구로 명시해요. 단, SagaLLM의 검증기는 여전히 LLM 기반이라 결정론적 Verifier와 다르고, 두 연구 모두 Replay Divergence나 아키텍처 모멘텀 분해는 다루지 않는다는 점이 차이예요.

### 유사 오픈소스 2종 직접 검증 — PydanticAI SDB + DBOS 재실행 분기 차단

표로만 비교하면 실감이 덜 나니까, 논문의 두 핵심 주장을 실제 프로덕션 오픈소스 두 가지(**PydanticAI 2.79.0**, **DBOS 3.7.0**)로 로컬에서 직접 돌려 검증해 봤어요. 둘 다 API 키나 Docker 없이 오프라인으로 실행돼요.

*[그림] 그림 9. 왼쪽은 PydanticAI 2.79.0에서 90% 할인 제안이 @output\_validator(ModelRetry)에 차단돼 ToolReturnPart 거부 신호로 교정된 뒤 커밋되는 과정, 오른쪽은 DBOS 3.7.0에서 모델 업그레이드 후 fork\_workflow(start\_step=2)로 복구해도 LLM 재호출 0회로 Replay Divergence를 막는 원본 실행 로그예요 (직접 실행).*

직접 실행해 보며 두 가지가 아주 또렷하게 확인됐어요.

1. **PydanticAI의 SDB 거부 루프:** 1턴째에 `FunctionModel` 제안기가 `discount_pct=90, route='auto_send'`를 내놓자 `@agent.output_validator`가 결정론적 정책 검사(`> 30%`)로 즉시 `ModelRetry`를 발생시켰어요. PydanticAI는 이 메시지를 `ToolReturnPart`로 감싸 2턴째 모델 입력에 정확히 전달했고, 모델이 `discount_pct=25, route='human_required'`로 수정해 검증을 통과한 뒤에야 `[commit]`이 실행됐어요.
2. **DBOS의 Replay Divergence 차단:** 1차 실행에서 `claude-sonnet-4-5`로 Step #1(20% 할인 제안)을 마치고 Step #2 커밋 직전 OOM 크래시를 냈어요. 복구 직전에 전역 모델을 `claude-sonnet-4-6`(재실행하면 35% 정책 위반을 내도록 설정)으로 업그레이드한 뒤 `DBOS.fork_workflow(wf_id, start_step=2)`로 복구했더니, SQLite `operation_outputs` 테이블에 저장된 Step #1 결과를 그대로 재사용해 **총 LLM 호출 1회, 원래 20% 결과 유지**로 깔끔하게 커밋됐어요. *(참고: DBOS에서 스텝 예외를 그대로 던지면 예외 자체도 체크포인트되므로, 프로세스 크래시 재개는 `retries_allowed=True` 또는 `fork_workflow`로 다루는 점도 실측하며 확인했어요.)*

## 논문의 강점과 솔직한 한계·주의할 점

### 좋았던 점

- **흩어진 암묵지를 하나의 언어로 고정:** “가드레일”, “체크포인트”, “사람 승인”, “보상 트랜잭션”처럼 제각각 떠돌던 개념을 **SDB 4단 계약**과 **3관심사 × 6패턴**이라는 작은 격자에 빈틈없이 끼워 맞췄어요. 팀 내 아키텍처 리뷰에서 공통 언어로 쓰기 좋아요.
- **과잉 설계를 막는 결정 술어:** 모든 프로젝트에 P5나 P6를 넣으라고 하지 않아요. 번호 이동(P5)과 리드 육성(P3), 청구 보조(척추 없음)의 대조를 통해 *“조건이 안 맞으면 패턴을 빼라”*는 원칙을 명쾌하게 보여 줘요.
- **바로 실행 가능한 MIT 코드와 12개 진단 시그니처:** 추상 논문으로 끝나지 않고 3초 만에 로컬에서 도는 LangGraph·ADK 예제와 운영 트레이스 기반 12가지 증상→처방표를 함께 내놨어요.

### 아쉬웠던 점과 한계

- **라이브 모델 벤치마크 수치 부재:** 논문과 레포 모두 핵심 가설(“P5가 모델 업그레이드 시 P3보다 `Δpass^k` 드리프트가 작다”)을 검증할 τ-bench 하네스 코드는 실었지만, **실제 라이브 LLM으로 돌린 정량 실험표는 발표하지 않았어요**. 현시점에서는 실증 실험 논문이라기보다 아키텍처 방법론·포지션 페이퍼로 읽어야 정확해요.
- **5개 워크로드가 모두 비배포 저자 구성 사례:** 논문 §7.2 위협 요인에서도 인정하듯 5개 적용 사례는 독립된 제3자 팀이 실제 운영에 적용해 검증한 기록이 아니라 저자가 방법론 대조를 위해 구성한 사례예요. 21건 장애 사후분석 분류 역시 저자 단독 분류예요.
- **진단 절차의 전제 조건:** 5단계 진단의 핵심인 “직전 모델 버전 리플레이”는 호스팅 LLM 제공자가 이전 체크포인트를 계속 열어 줄 때만 가능해요. 공급자가 구 모델을 은퇴시키면 4단계 자체가 막혀요.
- **아키텍처 모멘텀 수식의 성격:** `y(t) = μt + σξ(t)`는 방향성을 설명하는 좋은 비유지만, 실제로 μ를 어떻게 측정·추정할지에 대한 조작적 정의나 통계 추정법은 제공하지 않아요.

> **주의: 도입·재배포 전에 꼭 확인할 두 가지 주의점**
>
> ① 논문 원문 끝(Companion artifacts)에는 `CC-BY 4.0`이라 적혀 있지만 arXiv 초록 페이지 라이선스는 `CC BY-NC-ND 4.0`으로 등록돼 있어요(동반 코드는 `MIT`). 논문 원문을 2차 가공·배포할 때는 arXiv 메타데이터 기준을 먼저 확인하세요.  
> ② 비슷한 사상의 오픈소스를 고를 때 **Temporal·DBOS·LangGraph·PydanticAI·OpenAI Agents SDK**는 MIT, **OPA·Cedar·Google ADK·NeMo·Mastra**는 Apache-2.0이지만, **Restate(BSL-1.1)**와 **Inngest(SSPL-1.0)**는 소스 공개(Source-available) 라이선스이므로 사내 매니지드 서비스 제공 시 법무 검토가 필요해요.

## 오늘 당장 내 프로젝트에 써먹으려면

논문을 다 읽고 나면 가장 궁금한 질문은 하나예요. **“그래서 우리 팀 서비스에 오늘 당장 어떤 오픈소스 조합을 깔면 되나요?”** 런타임 클래스와 팀 기술 스택별로 4가지 실전 레시피와 논문이 권하는 v1 구축 순서(콘솔 우선 5단계)를 한 장에 묶었어요.

*[그림] 그림 10. 4가지 프로덕션 시나리오별 실전 오픈소스 스택 조합과, 논문 §4.5가 강조하는 ‘운영 콘솔 우선’ v1 5단계 구축 순서예요 (직접 제작).*

처음부터 Temporal 클러스터와 OPA, LangGraph를 한꺼번에 얹을 필요는 없어요. 먼저 내 워크로드로 **6줄짜리 ADR 표**를 채워 보고, 아래 두 가지 중 내 언어에 맞는 최소 조합으로 시작하는 게 가장 현실적이에요.

- **Python 팀 최소 출발선:** 단기·실시간이면 `PydanticAI`(`@output_validator` + `ModelRetry`) + 코드 정책 게이트로 SDB만 단단히 세우고, 1시간 이상 멈추거나 외부 쓰기가 생기면 `DBOS`(기존 Postgres/SQLite)나 `LangGraph` Checkpointer를 얹으세요. 규모가 커지면 그때 `Temporal`로 올리면 돼요.
- **TypeScript 팀 최소 출발선:** [Mastra](2026-12-01-mastra.html)(워크플로 + 내장 Studio 콘솔) + Zod 검증기로 시작하고, 이벤트 스트림·스로틀링이 중심이면 `Inngest`, 키 단위 상태 머신(P5)이 필요하면 `Restate`나 `DBOS TS`를 붙이세요.
- **보안·컴플라이언스가 최우선이라면:** 코드 안쪽은 `OPA`/`Cedar`로, 코드 바깥쪽 네트워크·MCP 경계는 [Pipelock](2026-12-01-pipelock.html)으로 이중 게이트를 세우고, 모델 업그레이드 PR마다 [Promptfoo](2026-12-01-promptfoo.html) 회귀 스위트를 돌리세요.

```
# 1) 논문 공식 6개 패턴 + 90일 갱신 예제 바로 체험 (API 키 불필요)
git clone --depth 1 https://github.com/vasundras/agent-runtime-patterns
cd agent-runtime-patterns && uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python pydantic langgraph langchain-core anyio tenacity
.venv/bin/python examples/contract-renewal/run.py

# 2) 프로덕션 SDB + 경량 내구 실행 최소 조합 설치 (Python)
uv pip install pydantic-ai-slim dbos
```

## 마치며

`arXiv:2605.20173`이 던지는 메시지는 모델 경쟁이 치열할수록 더 오래 살아남는 종류의 통찰이에요. 다음 분기에 더 똑똑한 모델이 나와 호출당 분산(σ)을 절반으로 줄여 줘도, **제안(Proposer)과 실행(Commit) 사이에 결정론적 검증(Verifier)과 타입이 명시된 거부 신호(Reject Signal)를 세우지 않은 시스템**은 여전히 같은 사고를 반복해요.

지금 운영 중이거나 설계 중인 에이전트가 있다면, 프롬프트를 한 줄 더 고치기 전에 화이트보드에 **Step 1~5의 6줄짜리 ADR**부터 적어 보세요. “우리 에이전트의 척추는 무엇인가, 거부 신호는 어떤 타입으로 돌아오는가, 모델 버전이 바뀌어도 이 상태가 흔들리지 않는가”에 답할 수 있다면 이미 프로덕션 신뢰성의 절반은 손에 쥔 셈이에요.

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Apple Silicon), Python 3.12.13 (uv 0.11.26), Node v24.16.0 |
| 논문 원문 | [arXiv:2605.20173v2](https://arxiv.org/abs/2605.20173) (2026-08-11, TeX 소스 `main.tex` 783줄 정독) |
| 동반 저장소 | `vasundras/agent-runtime-patterns` (commit `2719f07`, MIT, ★ 20, 2026-12-06) |
| 실행 검증 버전 | `langgraph 1.2.25`, `pydantic 2.14.4`, `pydantic-ai-slim 2.79.0`, `dbos 3.7.0` (SQLite 로컬 모드) |
| 외부 API·네트워크 | 모든 예제 및 검증 스크립트는 API 키·Docker 없이 100% 오프라인 실행 (GitHub 메타데이터·라이선스 확인만 API 조회) |
| 이미지 출처 | 그림 1~6, 8, 10은 논문 원문과 GitHub API 실측 기반으로 직접 제작한 다이어그램(CC BY 4.0); 그림 7, 9는 로컬 실행 원본 stdout을 캡처해 제작 |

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
