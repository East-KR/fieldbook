---
name: formal-verification
description: 형식 검증(formal verification). 코드나 수학 명제가 적어 둔 명세·계약을 모든 입력에 대해 지킨다는 것을 테스트 대신 기계가 검사하는 증명으로 보이는 방식. Lean 4(명제가 타입이고 증명이 값, tactic은 증명을 찾고 작은 커널이 다시 확인, `sorry`·공리는 `#print axioms`로 드러남), AI가 증명을 찾고 커널이 확인하는 분업, 에이전트가 쓴 코드를 계약·증명으로 믿는 Fieldbook 도구들(Truss, Anneal)을 비교할 때 읽는다.
aliases: ["형식 검증", "formal verification", "formal methods", "정형 검증", "증명 보조기", "proof assistant", "theorem prover", "Lean", "Lean 4", "lean4", "elan", "Mathlib", "propositions-as-types", "커리-하워드 대응", "Curry-Howard", "tactic", "kernel", "#print axioms", "sorryAx"]
metadata:
  type: concept
  repo: none
  homepage: https://lean-lang.org/
  license: none
  tags: [형식 검증, Lean, Rust, 프로그래밍 언어]
  status: partly-tried
  last_verified: 2026-12-09
  sources: [2026-12-09-anneal, 2026-12-01-truss]
---

## Current picture

- 형식 검증은 "이 코드는 명세를 지킨다"를 몇몇 테스트 입력이 아니라 모든 입력에 대한 증명으로 보이고, 그 증명을 기계가 검사하게 하는 방식이다. 사람이 볼 곳이 구현에서 명세·계약으로 옮겨 가고, 명세가 약하면 틀린 구현도 통과한다. [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-09-anneal | as-of: 2026-12-09]
- Fieldbook에서 써 본 두 갈래: [[truss]]는 새 언어의 컴파일러가 함수 계약(`requires`·`ensures`·`effects`·`terminates`)을 빌드 때 증명하고, [[anneal]]은 기존 Rust 함수의 MIR을 Lean 4로 옮겨 사람이 쓴 명세를 Lean 커널이 확인하게 한다. 둘 다 "에이전트가 쓴 코드를 무엇으로 믿나"에 답하려는 도구다. [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-09-anneal | as-of: 2026-12-09]
- Lean 4는 함수형 프로그래밍 언어이면서 증명 보조기다. 정리는 타입이고 증명은 그 타입의 값이며, tactic이 만든 증명 항을 마지막에 작은 커널이 처음부터 다시 확인한다. 그래서 tactic·증명 라이브러리·AI가 쓴 증명 스크립트는 믿지 않아도 된다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 직접 해 본 것: elan을 작업 폴더에만 깔아(`ELAN_HOME`·`HOME`을 작업 폴더로) Lean 4.35.0으로 바른 정리 넷과 틀린 증명 다섯 가지를 돌렸고, Claude(Haiku·Sonnet)에게 증명을 맡겨 커널로 검사했다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 가장 중요한 주의점: `sorry`는 경고 한 줄, 새 공리는 경고도 없이 통과한다. 증명을 받는 쪽은 `#print axioms`(또는 Anneal의 공리 감사)로 공리 목록을 꼭 본다. [source: 2026-12-09-anneal | as-of: 2026-12-09]

다른 섹션: Lean basics, Tactics and the kernel, Observed in Lean, AI and proofs, Tools in Fieldbook, For FE developers, Related.

## Lean basics

- 공식 사이트 소개: "an open-source programming language and proof assistant". 교재 Theorem Proving in Lean 4: "Lean can be viewed equally well as a programming language". [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 2013년 마이크로소프트 리서치의 Leonardo de Moura가 시작했고, Lean 4는 Lean 자신으로 다시 짠 버전이다(Lean 4 논문, CADE 2021). [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 증명 보조기는 자동 정리 증명기처럼 알아서 다 푸는 도구가 아니라 사람이 방향을 잡고 기계가 검사하는 대화형 도구다(교재가 "verification" 쪽에 무게를 둔다고 설명). [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 명제-타입 대응(propositions-as-types, 커리-하워드 대응): 교재 "A proof of `p` is then simply an object `t : p` of the right type". [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 조건을 타입에 담는 예: `def divExact (a b : Nat) (_h : b ≠ 0) : Nat := a / b`는 호출하는 쪽이 `b ≠ 0`의 증명을 넘겨야 하고 `divExact 10 0 (by decide)`는 컴파일되지 않는다. TS의 `function divExact(a: number, b: number): number`는 `b`가 0이어도 통과한다. [source: 2026-12-09-anneal | as-of: 2026-12-09]

## Tactics and the kernel

- tactic(`simp`, `omega`, `induction` 등)은 교재 표현으로 "instructions that tell Lean how to construct a proof term"이다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- tactic이 만든 증명 항은 커널이라는 작은 타입 검사기가 다시 확인한다. tactic에 버그가 있거나 누가 엉터리 증명을 만들어도 커널을 통과하지 못하면 정리가 아니다. lean-lang.org는 "minimal trusted kernel"을 내세운다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 빈틈: `sorry`(증명은 나중에)와 사용자가 선언한 공리(`axiom`)는 컴파일을 통과한다. `#print axioms <정리>`가 `sorryAx`나 직접 만든 공리를 드러낸다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 이 분업("찾는 쪽은 믿지 않고 확인하는 쪽만 믿는다")이 [[anneal]] 신뢰 모델의 바탕이다. Anneal은 여기에 `native_decide`, `@[implemented_by]` 같은 우회로 금지와 TCB를 더한다. [source: 2026-12-09-anneal | as-of: 2026-12-09]

## Observed in Lean

- 설치: elan을 작업 폴더에만, Lean 4.35.0 받는 데 2분 24초·2.8GB. Mathlib은 받지 않았다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- `Good.lean`(`add_zero'` by `simp`, `two_plus_two` by `rfl`, `and_swap` 항 증명, `avg_le_max` by `omega`): 오류 없이 0.16초. `#print and_swap` → `fun p q h => ⟨h.right, h.left⟩`, `#print axioms` → `add_zero'`는 `[propext]`, `avg_le_max`는 `[propext, Quot.sound]`. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- `Bad.lean`: `n + 1 = n`을 `simp`로 → `unsolved goals ⊢ False`, `2 + 2 = 5` → `Not a definitional equality`, `divExact 10 0` → `0 ≠ 0`이 거짓이라 컴파일 실패, `sorry` → 경고 한 줄, `axiom oops : 1 = 2` → 경고 없이 통과. `#print axioms`에 `[sorryAx]`, `[oops]`가 드러났다. [source: 2026-12-09-anneal | as-of: 2026-12-09]

## AI and proofs

- Mathlib: 2017년 Lean 3로 시작한 커뮤니티 수학 라이브러리. 공식 사이트 "over a million lines of formalized mathematics", 통계 페이지 정의 142,910개·정리 298,351개·기여자 772명(2026-12-09에 읽음). [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 딥마인드 AlphaProof(2024-07): "trains itself to prove mathematical statements in the formal language Lean". AlphaGeometry 2와 함께 IMO 2024에서 6문제 중 4문제, 28점이라고 발표했다. 모델이 아무리 많이 시도해도 정답 판정은 커널이 한다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- Fieldbook 실험(1회): Haiku·Sonnet이 순수 Lean 문제 넷을 첫 시도에 증명했고, 일부러 틀린 정리에는 억지 증명 대신 반례(`lo = hi = 0`)와 `sorry`를 남겼다. Sonnet은 [[anneal]]의 `max_u8` 증명(281줄)을 두 번째 시도에 커널 재검사까지 통과시켰다. [source: 2026-12-09-anneal | as-of: 2026-12-09]

## Tools in Fieldbook

| 도구 | 무엇을 증명하나 | 명세를 적는 곳 | 믿는 곳 | 실행 |
| --- | --- | --- | --- | --- |
| [[truss]] | 새 언어 함수가 계약을 지킴, 패키지 provider가 계약을 지킴 | 소스의 `requires`·`ensures`·`effects`·`terminates`, `package.proof` | 컴파일러 증명 재확인(replay), C0·C2 | 맥 ARM64에서 직접 빌드·실행 |
| [[anneal]] | 기존 Rust 함수(MIR)가 UB 없이 명세를 지킴 | 별도 Lean 모듈 `Spec.lean`(`safety`·`property`) | Lean 커널 + `trusted/` TCB 네 부분 | x86-64 리눅스 전용, 맥에서는 amd64 에뮬레이션으로 TAINTED까지 |

- 공통 결론: 사람이 리뷰할 곳은 구현이 아니라 계약·명세와 그 전제(Truss의 `premises`, Anneal의 가정 넷과 `Deferred`)다. [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 증명이 실제로 막은 것: Truss는 `window_end`에 넣은 버그 5개를 빌드 전에, Anneal은 틀린 코드·틀린 명세·`sorry`를 검증 단계에서 막았다(각 1회). [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-09-anneal | as-of: 2026-12-09]
- 증명이 아닌 대안: [[fast-anything]]은 녹화한 실제 호출과 대조해 포트를 믿는다. 형식 검증은 모든 입력, 대조는 녹화한 입력만 본다. [source: 2026-12-01-truss | as-of: 2026-12-01]

## For FE developers

- FE 코드에 형식 검증 도구를 바로 쓸 일은 드물다. 가져갈 것은 "찾는 쪽(에이전트)과 확인하는 쪽(에이전트가 손댈 수 없는 결정적 검사기)을 나눈다"는 구조다. 타입 검사, 스키마 검증, 별도 환경 E2E가 확인하는 쪽이 될 수 있다. [source: 2026-12-09-anneal | as-of: 2026-12-09]
- (아이디어) 구현 전에 조건을 타입·테스트·계약 주석으로 먼저 적고 얼리기([[spec-driven-development]]), 에이전트가 테스트를 약하게 고치려면 사람의 허락을 받게 하기(Anneal `spec-authoring` 규칙을 빌림). [source: 2026-12-09-anneal | as-of: 2026-12-09]
- (아이디어) AI PR 리뷰를 "무엇을 약속했나"와 "무엇을 가정했나"부터 보는 체크리스트로([[code-review]], [[superpowers]]의 verification-before-completion). [source: 2026-12-09-anneal | as-of: 2026-12-09]

## Related

- [[anneal]], [[truss]], [[fast-anything]], [[spec-driven-development]], [[code-review]], [[superpowers]]
