---
name: agent-runtime-patterns
description: arXiv:2605.20173v2(Vasundra Srinivasan, 2026-08-11) 및 MIT 동반 레포 vasundras/agent-runtime-patterns(commit 2719f07). 프로덕션 LLM 에이전트의 확률-결정 경계(SDB: Proposer·Verifier·Commit·Reject), 3개 관심사(Coordination·State·Control), 6개 런타임 패턴(P1~P6), 5단계 선택 방법론, Replay Divergence와 아키텍처 모멘텀, 그리고 Temporal·Restate·DBOS·Inngest·LangGraph·PydanticAI·OPA 등 같은 사상의 오픈소스 비교·실측이 필요할 때 읽는다.
aliases: ["arXiv:2605.20173", "2605.20173", "SDB", "Stochastic-Deterministic Boundary", "확률-결정 경계", "vasundras/agent-runtime-patterns", "Replay Divergence", "재실행 분기", "Architectural Momentum", "아키텍처 모멘텀"]
metadata:
  type: architecture
  repo: vasundras/agent-runtime-patterns
  homepage: https://arxiv.org/abs/2605.20173
  license: MIT
  tags: [AI, 에이전트, 오케스트레이션, 워크플로, 에이전트 프레임워크]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-agent-runtime-patterns]
---

## Current picture

- `arXiv:2605.20173v2`(Vasundra Srinivasan, v1 2026-05-19, v2 2026-08-11, 26쪽)는 프로덕션 LLM 에이전트 장애의 원인을 모델 결함이 아니라 **확률-결정 경계(SDB: Proposer·Verifier·Commit·Reject Signal)** 설계 부재로 규정하고, 3가지 런타임 클래스(Conversational·Autonomous·Long-Horizon), 3개 직교 관심사(Coordination·State·Control), 6개 패턴(P1~P6), 5단계 선택 방법론(6줄 ADR), 12가지 실패 시그니처와 5단계 분기 진단 절차를 제시한다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 논문 실증 감사: 5개 오픈소스 프레임워크(`openai/swarm`, AutoGPT, LangChain Agents, CrewAI, Microsoft AutoGen)의 LLM→액션 호출 21곳 중 **19곳(90.5%)**에서 암묵적 검증-커밋 로직을 확인했고, 공개 에이전트 장애 사후분석 21건 중 **15건(71.4%)**이 경계 약점에서 발생했으며 문서화된 수정안 **17건(81.0%)**이 SDB 4요소를 강화했다([[promptfoo]] GPT-4o→4.1 인젝션 방어율 94%→71%, `openai/openai-agents-js` #1104 `status: 'completed'`→`'incomplete'`). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 동반 MIT 레포 `vasundras/agent-runtime-patterns`(commit `2719f07`, ★ 20)를 Python 3.12 가상환경에서 API 키 없이(`StubLLM`) 직접 실행해 6개 패턴(P1~P6), 90일 계약 갱신 통합 예제(`r-8f3a` 90% 할인 P4 거부→P5 `human_required` v=3→P6 중단), IBM Telco 7,043건 투영, 모의 평가(N=10, k=4: P3 120콜 대 P5 80콜로 호출 수 33% 절감)를 검증했다(1회). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 같은 사상의 프로덕션 오픈소스 12종(Temporal·Restate·DBOS·Inngest·LangGraph·PydanticAI·OpenAI Agents SDK·Google ADK·[[mastra]]·OPA·Cedar·NeMo Guardrails·[[pipelock]])을 P1~P6 기준으로 비교하고, `PydanticAI 2.79.0`(`@output_validator` `ModelRetry`→`ToolReturnPart` 거부 루프)과 `DBOS 3.7.0`(SQLite `fork_workflow(start_step=2)`로 모델 업그레이드 후 LLM 재호출 0회·Replay Divergence 차단)을 로컬 오프라인 실행으로 검증했다(1회). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 한계와 주의점: 논문·레포에 라이브 LLM τ-bench 정량 벤치마크 점수는 없고 5개 워크로드는 비배포 저자 구성 사례이며, 논문 본문(`CC-BY 4.0`)과 arXiv 메타데이터(`CC BY-NC-ND 4.0`)의 라이선스 표기가 다르다. 유사 OSS 중 Restate(BSL-1.1)·Inngest(SSPL-1.0)는 소스 공개 라이선스다. [[cautions-low-2]] 494·495번. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

다른 섹션: What it is, Patterns and methodology, Observed results, Similar open-source ecosystem, Limits and gotchas, Related.

## What it is

- **확률-결정 경계(SDB):** 확률적으로 샘플링되는 LLM 출력(Proposer)이 결정론적 검증기(Verifier: 스키마·정책·CAS 전이 규칙·고속 분류기)를 통과한 뒤에만 내구 쓰기(Commit)로 이어지고, 실패 시 타입이 명시된 거부 신호(Reject Signal)를 돌려보내는 4단 계약이다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **아키텍처 모멘텀과 Replay Divergence:** 개념 메타포 `y(t) = μ·t + σ·ξ(t)`에서 모델 업그레이드는 호출당 분산 `σ`를 줄이지만 장기 신뢰성 추세 `μ`는 패턴과 SDB 강도가 결정한다. 추가 전용 이벤트 로그(P3)를 LLM 소비자가 새 모델로 재실행할 때 다른 다운스트림 이벤트를 내는 현상을 **Replay Divergence**로 명명한다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **개방형 카탈로그 후보(§7.1):** 향후 편입 후보로 `P7 Shared Memory Store`(세션·테넌트 간 강일관성 버전 기억), `P8 Tenant Isolation`(도구·게이트·스로틀·감사 로그 테넌트 격리), `P9 Cross-Runtime Handoff`(장기 실행↔대화형 왕복 인계) 3종을 제시한다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

## Patterns and methodology

- **6개 패턴:** 조율(`P1 Hierarchical Delegation` 결정론적 병합·부모 단독 재시도 예산, `P2 Scatter-Gather + Saga` 역순·멱등 보상), 상태/척추(`P3 Event-Driven Sequencing` 추가 전용 로그·워터마크, `P5 Shared State Machine` 버전 행·CAS·버전 바인딩 타이머·1급 `human_required`), 통제(`P4 Supervisor + Gate` Erlang 1:1 재시작·고속 규칙 게이트, `P6 Human in the Loop` Kill Switch·Escalation·Approval·Throttling 4평면). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **5단계 선택 방법론(§4):** Step 1 런타임 분류 → Step 2 척추 확정(1시간 초과 대기·입력 복원 불가·대기 중 세계 변화 3술어 모두 참이면 P5, 시니어 서면 승인) → Step 3 조율(P1/P2) → Step 4 통제(P4/P6) → Step 5 콘솔 우선 구축(① 상태 스키마+관측 3뷰 → ② P4 게이트+감사 → ③ 오케스트레이터+워커 1개 → ④ 나머지 워커 → ⑤ P6 4평면). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **5개 워크로드 대조(§5~6):** 청구 보조(Conversational · 척추 없음 · P1 · P4), 주문 스캐너(Autonomous · P3 · P2 · P4+P6 light), 번호 이동(Long-Horizon · P5 · P1+P2 · P4+P6 full), 리드 육성(Long-Horizon · P3 · P1 · P4+P6 light), 90일 계약 갱신(Long-Horizon · P5 · P1+P2 · P4+P6 full · 실행 코드). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **5단계 분기 진단(§5.4):** 실패 모델 고정 → 직전 모델 리플레이 → 재현 시 기능 결함(12가지 시그니처 대조) / 해결 시 Replay Divergence(P3→P5 전환) / 둘 다 미재현 시 호출 분산(`pass^k`의 k 확대). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

## Observed results

- `vasundras/agent-runtime-patterns`(Python 3.12.13, `langgraph 1.2.25`, `pydantic 2.14.4`) 오프라인 실행: `examples/contract-renewal/run.py`에서 90% 할인 제안이 P4 게이트에 차단돼 `v=3 human_required` 및 P6 `suspend`로 정지, P2 피어 B 타임아웃 시 C→A 역순 롤백(`rolled_back=True`), P5 수동 개입(`v=3`) 후 구 타이머(`scheduled_at_v=2`) 자동 스킵을 확인했다(1회). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- `data/load_telco.py`는 IBM Telco 7,043건(갱신 2,858·제안 갱신 2,053·이탈 1,655·재구성 263·에스컬레이션 214) 및 100건 서브셋(갱신 71·이탈 23·재구성 4·에스컬레이션 2)을 투영했고, `evals/run_eval.py --mock --limit 10 --k 4`에서 P3와 P5 모두 모의 `pass^4 0.700`이었으나 호출 수는 P3 120회($0.04) 대 P5 80회($0.02)로 P5가 33% 적었다(1회). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 유사 OSS 직접 검증(1회): `PydanticAI 2.79.0`은 90% 할인 제안을 `@agent.output_validator`의 `ModelRetry`로 거부해 `ToolReturnPart`로 2턴에 회신·교정 후 커밋했고, `DBOS 3.7.0`(SQLite)은 `claude-sonnet-4-5` Step #1 완료 후 Step #2 크래시·모델 `sonnet-4-6` 업그레이드 뒤 `DBOS.fork_workflow(wf_id, start_step=2)`로 복구해 총 LLM 호출 1회·원래 20% 결과를 유지했다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

## Similar open-source ecosystem

- **내구 실행 엔진:** `temporalio/temporal`(★ 24,899, MIT, Go, Activity 격리로 Replay Divergence 차단), `restatedev/restate`(★ 4,788, BSL-1.1, Rust, Virtual Object≈P5·Awakeable≈P6), `dbos-inc/dbos-transact-py`(★ 1,727, MIT, Postgres/SQLite 스텝 체크포인트), `inngest/inngest`(★ 6,103, SSPL-1.0, Go, 이벤트 스트림 P3·스로틀링). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **에이전트 그래프·타입 런타임:** `langchain-ai/langgraph`(★ 45,895, MIT), `pydantic/pydantic-ai`(★ 21,551, MIT, `ModelRetry` SDB + Temporal/DBOS 어댑터), `openai/openai-agents-python`(★ 31,061, MIT, Handoffs·Guardrails·Temporal 통합), `google/adk-python`(★ 22,565, Apache-2.0), [[mastra]](TypeScript, Apache-2.0, 워크플로+Studio). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- **정책 게이트·선행 연구:** `open-policy-agent/opa`(★ 12,568, Apache-2.0), `cedar-policy/cedar`(★ 1,924, Apache-2.0), `NVIDIA-NeMo/Guardrails`(★ 7,645, Apache-2.0), [[pipelock]](네트워크·MCP 외부 게이트), [[promptfoo]](CI 모델 회귀 게이트), 학술 선행 시스템 `SagaLLM`·`ALAS`(Chang et al., 2025). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

## Limits and gotchas

- 논문과 동반 레포 어디에도 라이브 LLM으로 실행한 τ-bench 정량 실험표가 없다(`evals/README.md`도 하네스 배포 목적임을 명시, `evals/results/`의 `n5_k1`은 5건 스모크 흔적). [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 5개 워크로드 적용 사례는 저자 구성 비배포 사례이고 21건 장애 사후분석 분류도 저자 단독 판정이다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- `examples/contract-renewal/run.py`는 가독성을 위해 P1+P2를 순차 시뮬레이션하며, Phase 4 게이트 거부 시 Phase 2의 CRM 쓰기(`crm-r-8f3a-0`)를 자동 롤백하지 않고 `human_required` 상태로 보류한다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 호스팅 모델 공급자가 직전 체크포인트를 은퇴시키면 5단계 진단의 4단계(직전 모델 리플레이)를 수행할 수 없다. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
- 논문 본문(`CC-BY 4.0`)과 arXiv 초록 메타데이터(`CC BY-NC-ND 4.0`)의 라이선스 표기가 불일치한다. [[cautions-low-2]] 494·495번. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]

## Related

- [[agent-orchestration]], [[mastra]], [[pipelock]], [[promptfoo]], [[letta]], [[graphiti]]. [source: 2026-12-06-agent-runtime-patterns | as-of: 2026-12-06]
