---
name: gln-langlands-grh
description: 랭글랜즈 상호성(GL_n)·일반화 리만 가설(GRH)·라마누잔–셀베르그·단면 추측 등을 Lean 4로 형식화한 익명 저장소 `constantterm/gln`(129,497개 파일·18,202,147줄)의 전수 파싱 실측, MIT Andrew Sutherland 2-머신 에어갭 멀티커널 검증 대조, Tier 1(`_root_.RiemannHypothesis` 1줄) 대 Tier 2(`Challenge.lean` 37,779줄) 정의 표류 감사, Mathlib4·FLT·Fieldbook 보상 해킹/Slop Sans 비교를 정리한 도구·사례 노드. 대규모 AI 생성 형식 증명의 신뢰 경계와 명세 감사를 다룰 때 읽는다.
aliases: ["constantterm/gln", "gln", "랭글랜즈 Lean 4", "Langlands reciprocity Lean 4", "GRH Lean 4", "Challenge.lean 정의 표류", "Definition Drift", "FA-5P"]
metadata:
  type: repo
  repo: https://github.com/constantterm/gln
  homepage: https://math.mit.edu/~drew/gln/
  license: Apache-2.0
  tags: [AI, 형식 검증, Lean, LLM 평가, 코드 이해, 에이전트]
  status: tried
  last_verified: 2026-12-30
  sources: [2026-12-30-gln-langlands-grh]
---

## Current picture

- 2026-12-29 익명 계정 `constantterm/gln`(커밋 `9924a353`, Apache-2.0, 스타 2,015·포크 372, `leanprover/lean4:v4.34.1`, `mathlib4` rev `d13f23b7`)을 레포 밖 임시 환경(`/tmp/gln-audit`, 1.8 GB)에서 Python·`ripgrep`으로 전수 파싱(107.58초)해 실측한 노드다. 총 `129,497`개 `.lean` 파일(`129,496` 라이브러리 + `Challenge.lean`), `18,202,147`줄(`1,180.4 MiB`), `1,199,501`개 정리·보조정리(`theorem` 1,151,328 + `lemma` 48,173), `def` 282,353개, `structure` 33,353개 규모이며 `Results.All` 추이 도달률은 `97.86%(126,723/129,496)`다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- 신뢰 경계 전수 스캔 결과 `Challenge.lean`(비교기용 `sorry` 516줄)을 제외한 129,496개 라이브러리 파일 전체에서 커스텀 `axiom` `0`건, `sorry` `0`건, `admit` `0`건, `native_decide` `0`건, `unsafe`·`@[implemented_by]`·`@[extern]`·`@[csimp]` `0`건이었다. `opaque` 2건(`OrderedField.lean:141`, `LocalReductions.lean:257`)도 `Nonempty` 인스턴스 증명 뒤 `Classical.choice`로 합법 해소되며, 검출된 `:= True/False` 8건 역시 `grind` 트리거와 구조체 기본 필드값이었다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- 1,820만 줄 전체에서 주석은 단 `1줄`(`0.0000055%`)뿐이며, `GaussianModel/AbcAndZeta/Model/Adelic/Defs.lean:10`의 `-- Alpöge–Anonymous–Claude's cheekily-named Nov. 2026 "Number Theory of Everything"`와 미도달 `AbcConjecture` 2,749개 파일(53.0%)이 2026년 11월 Alpöge–Claude 연작 스택과의 직접 계보를 입증한다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- MIT Andrew V. Sutherland 교수의 2-머신 에어갭 검증(`math.mit.edu/~drew/gln/`, 2026-12-29 15:31 UTC, 1.5 TB RAM `check-gln`)에서 99.7 GB 비압축(`12.2 GB` `.zst`, `2,314,919` 선언, `1,714,615,667`줄) `Results-solution.ndjson`에 대해 `challenge export`·`con-leche --compare`·`con-leche`·`nanoda`·`Lean paranoid`(132 GB RAM) `5/8` 체크가 표준 3공리(`propext`·`Classical.choice`·`Quot.sound`)만으로 exit 0 통과했다(거부 0건; `comparator` 105 GB RAM 실행 중, `con-ron` 2건은 69%·1,598,150선언 수락 후 아레나 용량 한계로 exit 2 보류). [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- 신뢰 표면은 동일 저장소 안에서 두 등급으로 갈린다. **Tier 1**인 `Results.riemann_hypothesis_standard_and_pairs` 말미의 `_root_.RiemannHypothesis`는 Mathlib4(`RiemannZeta.lean:185–186`) 1줄 원형이라 정의 표류 표면이 사실상 0인 반면, **Tier 2**인 랭글랜즈 상호성·GRH·라마누잔–셀베르그·단면 추측 등 나머지 28개 정리는 주석 0줄짜리 `Challenge.lean` `37,779`줄(`4,483` 커스텀 구성체, `851` 네임스페이스, `643` `new_file`, `916` `attribute [-instance]`, `48.5%`인 `18,329`줄 `autoImplicit true`, 12/29개 정리의 `IsLocalLanglandsData` 단일 가드) 위에 서 있어 전문가 명세 동치 감사가 필수다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]

다른 섹션: Structural fingerprint, Two-tier specification audit, Six drift vectors, Ecosystem comparison, Related.

## Structural fingerprint

- 파일 길이 분포: 중앙값 `102줄`, 평균 `140.56줄`, P90 `231줄`, P99 `1,081줄`; 전체의 `72.4%(93,770개)`가 150줄 이하, `85.6%(110,912개)`가 200줄 이하로 초세분화(micro-sharding)돼 있다. `lakefile.toml`은 `53`개 `lean_lib`(`s0_L0`…`Top8`, `-j4`)으로 분할돼 있다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- 상위 5개 디렉토리(`AnabelianGeometry` 4.20M줄, `GaussianModel` 3.43M줄, `ArtinConjecture` 2.79M줄, `Functoriality` 2.55M줄, `Reciprocity` 1.68M줄)가 전체의 `80.5%`를 차지한다. 최장 라이브러리 파일은 `ResidueTheoremRationalFunctions.lean`(13,170줄)이다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- 전술 빈도는 `have`(2,444,738), `rw`(1,900,806), `simp`(1,184,513), `exact`(1,160,662), `obtain`(1,039,361), `rfl`(764,397), `refine`(680,096) 순으로 단계형 전술에 집중된 반면 `aesop`은 `255`회에 불과하고 `grind`는 `13,842`회다. `set_option linter.*` `39,022`회, `set_option maxHeartbeats` `9,866`회(최다 `800000`×5,126, 최대 `12800000`×51)가 기록됐다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]

## Two-tier specification audit

- **Tier 1 (`_root_.RiemannHypothesis`):** `Challenge.lean:37637` 말미에 Mathlib4 `RiemannZeta.lean:185–186` 원형이 그대로 포함되고 `Results/Main.lean:137` → `GaussianFoundations.Main.riemann` → `(Join.weilBound ℚ).zeta`로 증명된다. 커스텀 정의 0줄 개입. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- **Tier 2 (`Challenge.lean` 37,779줄):** `comparator.json` 3,858개 검증 의무(29 `Results.*` + 3,337 `._proof_N` + 492 보조정리/인스턴스). `structure Selberg`(23753–23768행)은 고전 5대 공리를 충실히 인코딩했고 `LocalCorrespondence.LLC`(8289행)는 존재성 `∃`와 헤니아르 유일성을 포함해 단순 공허 명제를 회피했으나, 37,779줄 전체에 문서 주석이 0개이고 `48.5%`가 `autoImplicit true` 구간이다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]

## Six drift vectors

- **V1(커널 탈출):** 0건 청정. **V2(사소한 `:= True` 치환):** 상위 치환 0건. **V3(공허 전칭 가드):** 12/29 정리가 `IsLocalLanglandsData` 공유(존재성 증인 있으나 단일 병목). **V4(`autoImplicit true`):** 18,329줄(48.5%, 2,554선언) 노출. **V5(환경·인스턴스 패치):** `new_file` 643회·`attribute [-instance]` 916회·`respectTransparency false` 23회. **V6(고전 수학 동치 미검증):** Tier 2 37,779줄 주석 0줄. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]

## Ecosystem comparison

- `Mathlib4`(~2M+ LOC, ~301.3K 정리, 인간 770+명), `ImperialCollegeLondon/FLT`(Kevin Buzzard, 모듈형 블루프린트), `Anthropic FLT`(2026-09, ~13.4M LOC, ~29.5K 정리, 초등 산술 1줄 명제)와 대비하면, `gln`은 코드 규모가 Mathlib4의 9배로 팽창한 데 더해 명제 감사 표면이 1줄에서 37,779줄로 폭증한 첫 사례다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]
- [[reward-hacking-coding-evals]](2026-12-29)의 `S1/S3`형 평가 우회는 다중 커널·2-머신 격리로 완전 차단됐으나 `S2/M5` 약한 명세 문제가 정의 표류(Definition Drift)로 상향 이동했다. [[slopsans]](2026-12-25)의 교훈(표면 문체 탐지 55% 천장)과 마찬가지로 AI 초세분화·무주석 지문만으로 수학적 진위를 판정해서는 안 되며, 5단계 형식 감사 프로토콜(FA-5P)을 적용해야 한다. [source: 2026-12-30-gln-langlands-grh | as-of: 2026-12-30]

## Related

- [[reward-hacking-coding-evals]] — 코딩 평가의 S1·S1′·S2·S3 보상 해킹과 M3 클린 미러 재채점이 Lean 4 2-머신 에어갭 검증·명세 표류와 대응.
- [[slopsans]] — 표면 AI 문체 지문(1.87 ms, 미지셋 55% 천장)과 형식 코드베이스의 AI 생성 지문(102줄 초세분화·주석 1줄) 대비.
- [[endings-and-beginnings]] — 에이전트 전용 대형 코드베이스(`Blood` 150만 줄)와 5L-VQF L5 인간 책임 서명의 형식 수학 확장.
- [[demolab]] — 본 분석에서 129,497개 파일 직접 전수 파싱·1차 원문 대조·무키 #FFFFFF 2배율 시각 QA 방법론 적용.
