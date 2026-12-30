---
name: 2026-12-30-gln-langlands-grh
description: "원문 글: constantterm/gln 해부, 1,820만 줄 Lean 4 랭글랜즈·GRH 증명의 커널 무결성과 정의 표류 간극. 랭글랜즈 상호성과 일반화 리만 가설을 Lean 4로 형식화한 익명 저장소 constantterm/gln을 전수 파싱해 커널 무결성과 정의 표류 간극을 해부했습니다."
metadata:
  type: "article"
  title: "constantterm/gln 해부, 1,820만 줄 Lean 4 랭글랜즈·GRH 증명의 커널 무결성과 정의 표류 간극"
  date: "2026-12-30"
  repo: "constantterm/gln"
  tags: ["AI", "형식 검증", "Lean", "LLM 평가", "코드 이해", "에이전트"]
  reading_minutes: 27
  byline: "github.com/constantterm/gln math.mit.edu/~drew/gln/ 읽는 데 27분 Lean v4.34.1 · 커밋 9924a353 · 전수 파싱 실측"
  human_page: "../../site/2026-12-30-gln-langlands-grh.html"
---

# constantterm/gln 해부, 1,820만 줄 Lean 4 랭글랜즈·GRH 증명의 커널 무결성과 정의 표류 간극

랭글랜즈 상호성과 일반화 리만 가설을 Lean 4로 형식화한 익명 저장소 constantterm/gln을 전수 파싱해 커널 무결성과 정의 표류 간극을 해부했습니다.

## 요약

랭글랜즈 상호성과 일반화 리만 가설을 Lean 4로 형식화한 익명 저장소 constantterm/gln을 전수 파싱해 커널 무결성과 정의 표류 간극을 해부했습니다.

**판정: Tier 1(Mathlib RH)과 Tier 2(37,779줄 커스텀 명세) 분리 추적 권장** 129,497개 파일 전수 스캔에서 커스텀 `axiom`·`sorry`·`native_decide`·`unsafe`가 0건이고 MIT 에어갭 검증에서도 3개 독립 커널이 거부 0건으로 통과했습니다. 다만 Mathlib 1줄 원형(`_root_.RiemannHypothesis`)과 달리 랭글랜즈·GRH 28개 정리는 주석 0줄짜리 `Challenge.lean` 37,779줄(48.5% `autoImplicit true`) 위에 있으므로 두 층위를 나눠 판단해야 합니다.

### 전수 파싱 · MIT 멀티커널 대조 · 정의 표류 해부 5단계 흐름

1. **1,820만 줄 전수 파싱**: 격리 클론(1.8 GB)에서 129,497개 파일·18,202,147줄·119.9만 정리와 도달률(97.86%)을 실측했습니다.
2. **신뢰 경계 0건 감사**: 라이브러리 전체에서 `axiom`·`sorry`·`native_decide`·`unsafe` 0건과 유일 주석 1줄을 포착했습니다.
3. **MIT 에어갭 대조**: 99.7 GB export(231만 선언) 8개 체크 중 5 PASS·1 실행 중·2 `con-ron` 용량 보류를 정리했습니다.
4. **Tier 1/2 표면 분리**: Mathlib 1줄 앵커(`_root_.RiemannHypothesis`)와 37,779줄 `Challenge.lean`을 분리 해부했습니다.
5. **생태계·3부작 통합**: Mathlib4·FLT·보상 해킹·Slop Sans와 대조하고 5단계 형식 감사 프로토콜(FA-5P)을 도출했습니다.

### 129,497개 파일 전수 스캔에서 커널 탈출은 0건, 주석은 단 1줄이었습니다

`constantterm/gln`을 레포 밖 임시 환경에서 107.58초간 전수 파싱한 결과 총 129,497개 `.lean` 파일(18,202,147줄, 1.18 GB), 1,199,501개 정리·보조정리가 확인됐습니다. 라이브러리 전체에서 `axiom`·`sorry`·`admit`·`native_decide`·`unsafe`·`@[implemented_by]`는 0건, `opaque` 2건도 `Nonempty` 증명 기반이었습니다.

`Results.All` 도달률은 97.86%(126,723/129,496)였고, 1,820만 줄 전체의 유일 주석 1줄(`AbcAndZeta/Defs.lean:10`)과 미도달 `AbcConjecture` 2,749개 파일이 2026년 11월 Alpöge–Claude 스택과의 직접 계보를 보여 주었습니다.

*[그림] 멀티커널 무결성(좌·중)과 Tier 1(1줄) 대 Tier 2(37,779줄) 의미론적 간극 구조도입니다.*

*[그림] 16개 디렉토리별 규모와 Results.All 도달성 및 AbcConjecture 미도달 2,749개 실측입니다.*

### 102줄 초세분화와 신뢰 경계 0건은 단순 '기계적 슬롭' 가설을 반박합니다

파일 길이 중앙값 102줄(85.6%가 200줄 이하), `have`(244만)·`rw`(190만)·`simp`(118만) 중심 전술(`aesop` 255회), 린터 옵션 39,022회·`maxHeartbeats` 9,866회는 LLM 컨텍스트 창과 병렬 `lake build`에 맞춘 전형적인 AI 생성 지문입니다.

그러나 정적 스캔과 `ripgrep` 검증에서 커널 우회 키워드는 0건이었고, `:= True/False` 8건도 `grind` 트리거와 구조체 기본 필드로 확인돼 단순 껍데기 치환이 아님이 입증됐습니다.

*[그림] 파일 길이 히스토그램(중앙값 102줄)과 주요 전술·선언·옵션 분포입니다.*

*[그림] 직접 실행 포렌식 로그 ①: 신뢰 경계 0건, 유일 주석 1줄, 도달성 폐포 원문 출력입니다.*

### MIT 2-머신 에어갭 검증에서 3개 독립 커널이 99.7 GB export를 통과했습니다

MIT Andrew Sutherland 교수는 네트워크 차단 빌드 머신에서 `Results-solution.ndjson`(99.7 GB, 2,314,919 선언)을 추출한 뒤 소스 없는 1.5 TB RAM 검증 머신에서 8개 독립 체크를 실행했습니다.

`challenge export`·`con-leche --compare`·`con-leche`·`nanoda`·`Lean paranoid`(132 GB RAM) 등 5/8 체크가 표준 3공리만으로 exit 0 통과했습니다. `comparator`(105 GB)는 실행 중이며 `con-ron` 2건은 69% 수락 후 아레나 용량 한계로 보류됐습니다.

*[그림] MIT Andrew Sutherland 2-머신 에어갭 검증(12-29 15:31 UTC) 8대 체크 현황입니다.*

*[그림] Mathlib 1줄 앵커(\_root\_.RiemannHypothesis) 대 37,779줄 Challenge.lean 대비도입니다.*

### Mathlib 1줄 RH와 달리 랭글랜즈·GRH 28개 정리는 37,779줄 명세 감사가 관건입니다

`Results.riemann_hypothesis_standard_and_pairs` 말미의 `_root_.RiemannHypothesis`는 Mathlib4(`d13f23b7`) 1줄 원형으로 커스텀 정의가 0줄입니다. 반면 나머지 28개 정리는 주석 0줄짜리 `Challenge.lean` 37,779줄(4,483 커스텀 구성체) 위에 서 있습니다.

`structure Selberg`은 고전 5대 공리를 충실히 담았고 `LocalCorrespondence.LLC`도 존재성 증인을 갖췄습니다. 그러나 48.5%(18,329줄)가 `autoImplicit true` 구간이고 643회 `new_file`·916회 `[-instance]`·12개 정리의 단일 `LLC` 가드가 얽혀 있어 V3–V6 명세 감사가 필수입니다.

*[그림] Challenge.lean 상위 네임스페이스, autoImplicit true 48.5% 노출, comparator.json 구성입니다.*

*[그림] 직접 발췌 코드 ②: Mathlib RH, structure Selberg, LLC·GeometricRepresentations, opaque 및 유일 주석입니다.*

### Mathlib4·FLT·Fieldbook 3부작 대조로 5단계 형식 감사 프로토콜(FA-5P)을 도출했습니다

Anthropic FLT(~1,340만 줄)는 명제가 초등 산술 1줄이라 커널 통과가 곧 수학적 확신이었지만, `constantterm/gln`은 Mathlib4의 9배 규모로 팽창하며 병목을 37,779줄 명세 동치 감사로 밀어 올렸습니다.

Fieldbook의 `reward-hacking-coding-evals`와 `Slop Sans`를 함께 보면 검증기가 강해질수록 위험은 실행 환경에서 명세로 이동합니다. 정적 스캔 → 에어갭 멀티커널 → Tier 1/2 분리 → `autoImplicit`·비퇴화 검사 → 전문가 인준의 5단계(FA-5P)가 필수입니다.

*[그림] Mathlib4 · Imperial FLT · Anthropic FLT · constantterm/gln 4대 프로젝트 정량 비교입니다.*

*[그림] 초대형 AI 형식 증명 감사 5단계 프로토콜(FA-5P)과 현재 constantterm/gln 진척도입니다.*

### 전수 파싱 및 MIT 독립 검증 핵심 실측 수치

- 18.20M줄 129,497파일: 총 Lean 18,202,147줄(1.18 GB) · 정리 1,199,501개 · 중앙값 102줄
- 0건 / 1줄 신뢰경계 · 주석: 라이브러리 axiom·sorry·native\_decide 0건 · 전체 주석 단 1줄
- 5 / 8 PASS 99.7 GB export: MIT 격리 검증(Lean paranoid·nanoda·con-leche 통과, 거부 0건)
- 1줄 vs 37,779줄 명세 감사 표면: Tier 1 Mathlib RH 대 Tier 2 Challenge.lean(48.5% autoImplicit)

### 직접 전수 파싱 및 1차 대조 요약

**직접 확인한 형식 무결성과 실체**

- 129,496개 라이브러리 파일 전수 스캔(107.58초)에서 `axiom`·`sorry`·`admit`·`native_decide`·`unsafe`·`@[implemented_by]`가 모두 0건임을 확인했습니다.
- MIT 2-머신 에어갭 검증에서 `Lean paranoid`·`nanoda`·`con-leche --compare` 등 5/8 체크가 표준 3공리만으로 거부 0건 통과했습니다.
- Mathlib4 원형 `_root_.RiemannHypothesis`(1줄)가 직접 연결돼 있고 `structure Selberg`도 고전 5대 공리를 충실히 인코딩함을 발췌 확인했습니다.

**확인된 명세 감사 표면과 한계**

- 랭글랜즈·GRH 등 28개 정리는 주석 0줄짜리 `Challenge.lean` 37,779줄(4,483 구성체) 위에 있어 커널 통과만으로 고전 수학 동치를 단정할 수 없습니다.
- `Challenge.lean`의 48.5%(18,329줄)가 `autoImplicit true` 구간이고 643 `new_file`·916 `[-instance]`·12개 정리의 단일 `LLC` 가드가 얽혀 있습니다.
- 동반 논문이 전무하며 전체 빌드·재검증에 105~132 GB RAM과 99.7 GB export가 필요해 일반 PC 재현이 불가능합니다.

### Mathlib 1줄 앵커(Tier 1) 대 커스텀 명세 37,779줄(Tier 2)

**Tier 1 · Mathlib4 1줄 앵커 (\_root\_.RiemannHypothesis · FLT)**

- 표준 라이브러리에 검증된 1줄 명제에 직접 연결돼 정의 표류 표면이 사실상 0입니다.
- 독립 멀티커널 통과와 표준 3공리 확인만으로 수학적 참 확신이 극대화됩니다.
- 남은 과제는 인간 가독성 논문 복원과 핵심 아이디어 추출입니다.

**Tier 2 · 커스텀 명세 28개 정리 (Challenge.lean 37,779줄)**

- Mathlib 미구현 영역을 4,483개 커스텀 구성체와 주석 0줄로 자체 정의합니다.
- 커널은 내부 논리만 보장하며 고전 수학 정의와의 일치는 답하지 않습니다.
- `autoImplicit` 명시화·`LLC` 대조·전문가 동치 브리지 증명이 필수입니다.

### 활용 및 감사 적합성 판단

**적합한 경우**

- 대규모 AI 형식 증명의 커널 경계·정의 표류 감사 프로토콜(FA-5P)을 연구하는 형식 검증·AI 안전 팀
- `Challenge.lean`의 `autoImplicit`·`LLC`·`Selberg` 등 핵심 명세를 감사하거나 Mathlib 브리지를 검증하려는 수학자
- 코딩 보상 해킹(`reward-hacking-coding-evals`)에서 명세 게임으로 이동하는 평가 패러다임을 분석하려는 연구자

**맞지 않는 경우**

- 일반 노트북(16~48 GB RAM)에서 전체 `lake build`나 99.7 GB export 커널 검증을 직접 돌리려는 경우
- 전문가 명세 감사 완료 전에 랭글랜즈 상호성·GRH가 학계에서 최종 확정됐다고 단정·인용하려는 경우

### 활용 시나리오

- **로컬에서 대용량 Lean 4 저장소의 커널 탈출과 도달성을 2분 안에 감사할 때** [직접 확인]: 임시 경로에 `--depth 1` 클론 후 `ripgrep`·Python으로 `axiom`·`sorry`·`native_decide` 0건과 도달률을 $0 비용으로 검증합니다.
- **`Challenge.lean`에서 표준 앵커(Tier 1)와 커스텀 명세(Tier 2) 감사 우선순위를 나눌 때** [직접 확인]: `_root_.RiemannHypothesis`를 분리하고 `autoImplicit true`(48.5%)와 `IsLocalLanglandsData` 가드를 최우선 표적으로 좁힙니다.
- **128 GB+ RAM 서버에서 독립 멀티커널로 증명항을 직접 재검증할 때** [일부 확인]: 공개된 `Results-solution.ndjson.zst`(12.2 GB, SHA-256 확인)를 `con-leche`·`nanoda`·`leanchecker-paranoid`로 소스 없이 검사합니다.
- **AI 형식 명세의 정의 표류를 막는 CI 위생 게이트를 설계할 때** [아이디어]: `autoImplicit false` 강제, `∀` 가드 `∃` 증인 검증, 소규모 사례($\mathrm{GL}\_1/\mathrm{GL}\_2$) 비퇴화 테스트를 comparator 앞단에 붙입니다.

### 설치 전 확인 사항

- [중간] `Challenge.lean` 37,779줄은 주석이 0줄이고 48.5%가 `autoImplicit true` 구간이며 12개 정리가 `IsLocalLanglandsData` 단일 가드를 공유하므로, 커널 통과를 고전 랭글랜즈·GRH 최종 증명으로 혼동해서는 안 됩니다.
- [중간] 얕은 클론만 1.8 GB(129,503파일)이고 전체 커널 재검증은 105~132 GB RAM·99.7 GB export가 필요하므로 일반 PC에서 무작정 `lake build`를 실행하면 자원 고갈이 발생합니다.
- [낮음] `AbcConjecture` 2,749개 등 2,773모듈이 `Results.All` 미도달 잔여 코드이며, `GaussianModel` 4모듈은 빌드 중 `simp` 패닉 942건을 출력합니다.
- [낮음] 임시 감사 후 `/tmp/gln-audit` 클론을 방치하면 1.8 GB 디스크와 약 13만 개 inode가 점유되므로 완료 직후 반드시 `rm -rf`로 정리해야 합니다.

### 2분 만에 실행하는 Stage 1 정적 신뢰경계 감사 명령

대용량 클론(1.8 GB)에서 커널 우회·Mathlib 앵커·autoImplicit 노출을 확인한 뒤 즉시 삭제합니다.

```
git clone --depth 1 https://github.com/constantterm/gln.git /tmp/gln-audit
rg -n --glob '*.lean' '\b(sorry|admit|native_decide)\b' /tmp/gln-audit --glob '!Challenge.lean'
rg -n --glob '*.lean' '^\s*(private\s+|protected\s+)?axiom\s+' /tmp/gln-audit --glob '!Challenge.lean'
rg -n '_root_\.RiemannHypothesis' /tmp/gln-audit/Challenge.lean /tmp/gln-audit/Results/
rm -rf /tmp/gln-audit
```

## 세 줄 요약

- 2026년 12월 29일 익명 계정 `constantterm/gln`이 공개한 Lean 4 저장소를 레포 밖 임시 환경에 내려받아 Python·ripgrep으로 전수 파싱한 결과, 총 **129,497개 Lean 파일·18,202,147줄(1,180.4 MiB)**, **1,199,501개 정리·보조정리** 규모였으며 라이브러리 전체에서 커스텀 `axiom`·`sorry`·`admit`·`native_decide`·`unsafe`·`@[implemented_by]`가 단 **0건**이었습니다. 유일한 주석 1줄(`AbcAndZeta/Defs.lean:10`)과 미도달 `AbcConjecture` 파일 2,749개가 2026년 11월 Alpöge–Claude 스택과의 직접 계보를 보여 주었습니다.
- MIT Andrew V. Sutherland 교수의 2-머신 에어갭 검증(99.7 GB export, 2,314,919 선언)에서도 `con-leche --compare`·`Lean paranoid`·`nanoda` 등 **5/8 체크가 거부(Reject) 0건으로 통과**했습니다. 그러나 신뢰 표면은 저장소 안에서 두 갈래로 극명히 갈립니다. `Results.riemann_hypothesis_standard_and_pairs` 말미의 **`_root_.RiemannHypothesis`는 Mathlib4 내장 1줄 원형**이라 정의 표류 표면이 사실상 0인 반면, 랭글랜즈 상호성·GRH·라마누잔–셀베르그·단면 추측 등 나머지 **28개 주 정리는 주석 0줄짜리 `Challenge.lean` 37,779줄** 위에 서 있습니다.
- Fieldbook의 [보상 해킹 해부](2026-12-29-reward-hacking-coding-evals.html)와 [Slop Sans](2026-12-25-slopsans.html) 실측을 함께 놓고 보면, 강력한 다중 커널 검증이 코딩 평가의 `S1/S3`형 편법을 완전히 봉쇄한 뒤에도 신뢰 병목은 사라지지 않고 **명세(Specification) 감사와 정의 표류(Definition Drift)**로 상향 이동했습니다. 특히 `Challenge.lean`의 **48.5%(18,329줄)가 `autoImplicit true`** 구간에 놓여 있고 12개 정리가 `IsLocalLanglandsData` 단일 가드를 공유하므로, 5단계 형식 감사 프로토콜(FA-5P)로 Tier 1과 Tier 2를 엄격히 분리 검증해야 합니다.

> **주의: 직접 전수 파싱 및 격리 검증 원칙**
>
> 이 글의 모든 정량 지표는 2026년 12월 30일 `https://github.com/constantterm/gln`(커밋 `9924a353`, Apache-2.0, GitHub 스타 2,015개·포크 372개)을 Fieldbook 저장소 밖 임시 경로(`/tmp/gln-audit`, 디스크 점유 1.8 GB)에 `--depth 1`로 클론한 뒤 Python 전수 파서와 `ripgrep`으로 129,497개 파일 전체를 직접 스캔해 산출했습니다. 외부 커널 재검증 기록은 MIT Andrew V. Sutherland 교수의 공개 검증 페이지([math.mit.edu/~drew/gln/](https://math.mit.edu/~drew/gln/), 2026-12-29 15:31 UTC 기준)와 `lake-manifest.json`에 고정된 Mathlib4 리비전(`d13f23b7`) 원문을 1차 대조했습니다. 대용량 클론과 중간 파싱 데이터는 검증·캡처 완료 직후 `rm -rf`로 전량 삭제해 1.8 GB를 회수했습니다.

2026년 12월 29일, GitHub에 단 세 문장짜리 `README.md`와 함께 전례 없는 규모의 Lean 4 저장소 **`constantterm/gln`**이 익명으로 올라왔습니다. `README.md` 첫 줄의 `12/25/66–12/25/26`은 로버트 랭글랜즈(Robert Langlands)가 1966년 크리스마스 직후 앙드레 베유에게 보낸 편지로 랭글랜즈 프로그램의 문을 연 지 꼭 60년이 되는 날을 가리킵니다. 그리고 바로 다음 문장에 수체 위 $\mathrm{GL}\_n$에 대한 **랭글랜즈 상호성(Langlands reciprocity)**, **일반화·대(Grand) 리만 가설**, **라마누잔·셀베르그 추측**, **모티브의 리만 가설과 보형성**, **아벨 다양체에 대한 폰텐–마주르(Fontaine–Mazur) 추측**, 심지어 **그로텐디크 단면 추측(Section Conjecture)**과 **$p$-곡률 추측**까지 모두 `Challenge.lean`에 형식화해 증명했다는 선언이 담겼습니다.

동반 논문도, 저자 실명도, 심지어 코드 설명 주석도 없이 한꺼번에 쏟아진 1,820만 줄의 AI 생성 Lean 4 코드를 보자 커뮤니티 반응은 두 극단으로 갈렸습니다. 한쪽에서는 "Lean 커널이 통과했으니 인류 최대 수학 난제가 풀렸다"고 환호했고, 다른 한쪽에서는 "1,800만 줄짜리 AI 슬롭이며 어딘가에 `sorry`나 커스텀 공리, 아니면 사소한 가짜 정의(`:= True`)를 숨긴 보상 해킹일 것"이라고 의심했습니다.

추측 대신 저장소 전체를 직접 열어 보았습니다. 레포 밖 임시 환경에 `constantterm/gln`을 내려받아 129,497개 파일 전체를 Python과 `ripgrep`으로 전수 파싱하고, 핵심 정의와 정리 선언부를 Mathlib4 원형 및 MIT Andrew Sutherland 교수의 독립 에어갭 검증 기록과 1차 대조했습니다. 그 결과 두 극단 모두 현실을 놓치고 있음이 드러났습니다. 이 저장소는 **기계적 편법(`axiom`·`sorry`·`native_decide`·단순 `True` 치환)이 0건으로 청정**하면서도, 동시에 **1줄짜리 Mathlib 표준 명제(`_root_.RiemannHypothesis`)**와 **37,779줄짜리 주석 없는 커스텀 명세(`Challenge.lean`)**가 한 지붕 아래 공존하는 유례없는 검증 경계를 보여 줍니다.

*[그림] constantterm/gln의 전체 검증 경계 구조입니다. 기계적 커널 무결성(좌·중)과 수학적 의미 일치(우) 사이의 간극이 Tier 1(1줄)과 Tier 2(37,779줄)로 갈라집니다.*

## 1. 129,497개 파일 · 1,820만 줄 전수 파싱: 규모, 도달성, 그리고 계보의 단서

먼저 저장소의 물리적 규모와 디렉토리 구조를 전수 스캔했습니다. 로컬 Apple Silicon 환경에서 `scan_gln.py`로 모든 `.lean` 파일을 순회하는 데 **107.58초**가 걸렸습니다. 총 파일 수는 **129,503개**이며 이 중 **129,497개가 `.lean` 소스 파일**(라이브러리 129,496개 + 루트 `Challenge.lean` 1개), 나머지 6개가 루트 설정 파일(`README.md`, `LICENSE`, `lean-toolchain`, `lakefile.toml`, `lake-manifest.json`, `comparator.json`)입니다. 순수 Lean 소스 크기는 **1,237,758,691바이트(1,180.4 MiB)**, 총 줄 수는 **18,202,147줄**(라이브러리 18,164,368줄 + `Challenge.lean` 37,779줄; Andrew Sutherland 기록의 18,164,373줄과는 개행 카운트 방식 차이 5줄 이내 일치)입니다.

*[그림] 16개 최상위 디렉토리별 줄 수·파일 수와 Results.All 기준 import 도달성 전수 실측입니다. AbcConjecture의 53.0%(2,749개 파일)가 실제 정리 증명 트리에서 import되지 않는 잔여 코드입니다.*

| 최상위 디렉토리 | 파일 수 | 총 줄 수 (비중) | 용량 (MiB) | `theorem` | `lemma` | `def`+`abbrev` | `Results.All` 도달 모듈 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `AnabelianGeometry` | 42,847 | 4,203,762 (**23.1%**) | 274.2 | 205,290 | 1,792 | 65,460 | 42,847 (100%) |
| `GaussianModel` | 26,908 | 3,434,429 (**18.9%**) | 233.9 | 302,963 | 2,712 | 63,049 | 26,908 (100%) |
| `ArtinConjecture` | 24,666 | 2,794,446 (**15.4%**) | 175.4 | 174,714 | 10,410 | 48,780 | 24,666 (100%) |
| `Functoriality` | 6,318 | 2,548,482 (**14.0%**) | 175.0 | 158,493 | 15,074 | 43,298 | 6,318 (100%) |
| `Reciprocity` | 5,016 | 1,675,239 (**9.2%**) | 117.8 | 107,287 | 1,856 | 26,377 | 5,016 (100%) |
| `AlgebraicGeometry` | 2,747 | 1,018,298 (5.6%) | 64.2 | 44,267 | 5,025 | 11,394 | 2,747 (100%) |
| `AbcConjecture` | 5,183 | 689,004 (3.8%) | 38.5 | 40,406 | 5,187 | 14,049 | **2,434 (47.0%) · 미도달 2,749** |
| `AutomorphicForms` | 7,839 | 666,753 (3.7%) | 39.8 | 43,021 | 3,128 | 12,184 | 7,839 (100%) |
| `AbelianVarieties` | 2,470 | 380,710 (2.1%) | 24.2 | 24,061 | 1,199 | 7,430 | 2,465 (99.8%) · 미도달 5 |
| `Results` | 1,742 | 194,511 (1.1%) | 13.0 | 12,500 | 250 | 3,985 | 1,742 (100%) |
| `Motives` · `ZilberPink` · `ForMathlib` · `PCurvature` · `PadicHodgeTheory` | 3,760 | 558,734 (3.1%) | 22.7 | 37,888 | 1,530 | 9,705 | 3,741 (99.5%) · 미도달 19 |
| `Challenge.lean` (root) | 1 | 37,779 (0.2%) | 1.7 | 438 | 10 | 3,744 | 챌린지 명세 파일 (별도 비교) |
| **전체 합계** | **129,497** | **18,202,147 (100%)** | **1,180.4** | **1,151,328** | **48,173** | **309,455** | **126,723 / 129,496 (97.86%)** |

단순한 규모 수치보다 훨씬 흥미로운 사실이 두 가지 드러났습니다. 첫째, `Results.All` 진입점에서 출발해 `import` 그래프의 추이 폐포(transitive closure)를 직접 계산하자 129,496개 라이브러리 모듈 가운데 **126,723개(97.86%)가 실제로 연결**되어 있었습니다. 부풀리기용 가짜 폴더가 아니라 대부분이 증명 의존 트리에 편입된 코드입니다. 동시에 미도달(dead) 모듈 2,773개 중 **2,749개가 `AbcConjecture`**에 몰려 있었습니다(전체의 53.0%). 랭글랜즈 저장소에 `AbcConjecture`와 `ZilberPink`가 통째로 들어 있고 그 절반이 미사용 상태로 남아 있다는 사실은, 이 코드베이스가 단일 난제용으로 새로 짠 것이 아니라 기존 거대 자동 증명 스택 위에서 확장·이식되었음을 보여 줍니다.

둘째, 1,820만 줄 전체를 `rg -n --glob '*.lean' '(--|/-)'`로 훑어 얻은 **코드 주석은 단 한 줄(0.0000055%)**이었습니다. 모든 문서 주석(`/-- ... -/`)과 일반 주석을 기계적으로 소거하고 올리는 과정에서 단 한 줄이 살아남았는데, 그 내용이 저장소의 출처와 계보를 적나라하게 드러냅니다.

```
-- GaussianModel/AbcAndZeta/Model/Adelic/Defs.lean:10
-- Alpöge–Anonymous–Claude's cheekily-named Nov. 2026 "Number Theory of Everything"
variable (K) in
structure AdelicModel extends GaussianModel K where
  [isGenerated : toGaussianModel.IsGenerated]
  [isVarianceNormalized : toGaussianModel.IsVarianceNormalized]
  lattices : GlobalLattices action
  ...
```

2026년 11월 Anthropic 소속 정수론 학자 레벤트 알포게(Levent Alpöge)와 Claude가 공개해 학계를 뒤흔든 1,700만 줄 규모 리만 가설·`abc` 연작 스택의 코드가 `GaussianModel/AbcAndZeta`와 `AbcConjecture` 아래에 그대로 뿌리를 두고 있다는 직접 물증입니다. 공식적으로 저자는 익명(`constantterm`)을 유지하고 있지만, 코드 계보상으로는 2026년 가을~겨울 Claude 기반 대규모 자동 형식화 계통의 연장선에 놓여 있습니다.

## 2. AI 생성 코드베이스의 구조적 지문: 102줄 초세분화와 244만 번의 `have`

인간 수학자 770여 명이 수년간 다듬어 온 Mathlib4와 `constantterm/gln`은 코드의 물리적 형태부터 완전히 다릅니다. 전수 파싱으로 파일 길이 분포, 선언 비율, 전술(tactic) 빈도, 컴파일러 옵션 사용 패턴을 계측하자 AI 대규모 자동 형식화 특유의 구조적 지문이 또렷하게 잡혔습니다.

*[그림] 129,497개 파일의 길이 구간 히스토그램(좌)과 주요 전술·선언·컴파일러 옵션 통계(우)입니다. LLM 컨텍스트 창과 병렬 lake build에 최적화된 초세분화 패턴이 뚜렷합니다.*

- **극단적 파일 초세분화(Micro-sharding):** 전체 129,497개 파일의 길이 중앙값은 **102줄**, 평균은 **140.56줄**, 90백분위수는 **231줄**, 99백분위수는 **1,081줄**입니다. 전체 파일의 **72.4%(93,770개)가 150줄 이하**, **85.6%(110,912개)가 200줄 이하**입니다. 하나의 거대한 증명 파일을 작성하는 대신 에이전트 컨텍스트 창에 쾌적하게 들어가고 `lake build`(`lakefile.toml`이 53개 `lean_lib`, `weakLeanArgs = ["-j4"]`로 분할)가 독립 캐시·재시도할 수 있는 100줄 안팎의 원자적 파일 12.9만 개로 쪼개 생성한 흔적입니다. 반면 가장 긴 라이브러리 파일은 대수곡선 유수 정리(`ResidueTheoremRationalFunctions.lean`, 13,170줄)였습니다.
- **선언 밀도와 전술 성향:** 총 **1,151,328개 `theorem`**과 **48,173개 `lemma`**(합계 **1,199,501개**), `def` 282,353개, `structure` 33,353개, `abbrev` 27,102개, `instance` 19,811개, `class` 1,365개, `inductive` 778개가 들어 있습니다. 파일당 평균 약 9.3개의 정리를 증명하고 정리 하나당 평균 15줄 안팎을 쓰는 리듬입니다. 전술 빈도는 `have`(**2,444,738회**), `rw`(1,900,806회), `simp`(1,184,513회), `exact`(1,160,662회), `obtain`(1,039,361회), `rfl`(764,397회), `refine`(680,096회) 순으로 압도적입니다. 반면 탐색형 자동 전술인 `aesop`은 겨우 **255회**에 그쳤고 Lean v4.34의 신형 `grind`는 13,842회 사용되었습니다. 이는 AI 증명 에이전트가 탐색 실패가 잦은 블랙박스 전술보다 중간 목표를 `have`로 쪼개고 `rw`·`simp`·`exact`로 닫는 결정적 패턴에 강하게 수렴했음을 뜻합니다.
- **컴파일러·린터 예산 대량 튜닝:** 저장소 전역에서 `set_option linter.*`가 **39,022회**, `set_option maxHeartbeats`가 **9,866회**(`800000`이 5,126회로 최다, `1600000` 951회, 심지어 기본값 200,000의 64배인 `12800000`도 51회), `set_option maxRecDepth`가 90회 등장합니다. 이는 커널의 논리적 건전성을 약화시키지는 않지만, 자동 생성된 장대한 항을 Lean 정교화기(elaborator)가 타임아웃 없이 통과하도록 예산을 끌어올린 전형적인 흔적입니다.

## 3. 신뢰 경계 전수 감사: `axiom`·`sorry`·`native_decide`는 정말 0건인가

AI가 생성한 대규모 Lean 저장소를 감사할 때 가장 먼저 확인해야 할 관문은 **커널 탈출(kernel bypass)** 여부입니다. Lean 4에서는 `sorry`·`admit`(증명 생략), 커스텀 `axiom`(증명 없는 공리 추가), `native_decide`(커널 대신 컴파일러 실행 결과 신뢰), `unsafe`·`@[implemented_by]`·`@[extern]`·`@[csimp]`(실행기 대체) 중 단 하나라도 숨어 있으면 거짓 명제도 쉽게 증명할 수 있습니다.

*[그림] 직접 실행 포렌식 로그 ①: 129,497개 파일 전수 스캔(107.58초)과 ripgrep 신뢰 경계 감사 원문 출력입니다. 라이브러리 내 커널 우회 키워드는 단 한 건도 발견되지 않았습니다.*

전수 파싱과 `ripgrep` 교차 검증 결과는 의외로 깔끔했습니다. `Challenge.lean`(비교기용 자리표시자 `sorry` 516줄 포함)을 제외한 **129,496개 라이브러리 파일 전체에서 `axiom` 0건, `sorry` 0건, `admit` 0건, `native_decide` 0건, `unsafe`·`@[implemented_by]`·`@[extern]`·`@[csimp]` 0건**이었습니다.

유일하게 눈에 띈 키워드는 **`opaque` 2건**과 `: Prop := True / False` 패턴 **8건**이었는데, 해당 소스 코드를 직접 열어 확인하니 모두 합법적인 정상 구문이었습니다.

- **`opaque` 2건 (`OrderedField.lean:141`, `LocalReductions.lean:257`):** Lean 4에서 본문 없는 `opaque x : T`는 임의의 공리를 도입하는 것이 아니라 `Nonempty T` 인스턴스가 존재할 때만 허용되며 내부적으로 표준 공리 `Classical.choice`로 해소됩니다. 실제로 `OrderedField.lean:136–141`을 열어 보면 `opaque numbers : I.Numbers` 바로 5줄 위에 `instance : Nonempty I.Numbers := ...`가 온전히 증명되어 있습니다.
- **`:= True / False` `Prop` 정의 8건:** `GaussianModel/MaassForms/RichFields/SiteRelations.lean:9–13`의 `def Test (_ : Ultrafilter Site) : Prop := True`와 `Root`는 직후 줄의 `grind_pattern test_root => Root u`를 발화시키기 위한 Lean 4 `grind` E-matching 트리거 패턴이었고, `CrystallineLimit.lean:18`의 `TrivialCondition`과 `RankInduction/Defs.lean:19`의 `modp : Prop := False`는 추상 구조체의 자명 조건·기본 필드값이었습니다. 최상위 주 정리를 `:= True`로 속여 둔 흔적은 0건이었습니다.

## 4. MIT Andrew Sutherland의 2-머신 에어갭 멀티커널 검증 해부

정적 텍스트 스캔만으로는 Lean 매크로나 `.olean` 조작, 메타프로그래밍 공격을 100% 배제할 수 없습니다. 바로 이 지점을 보완하는 1차 근거가 MIT 수학과 **Andrew V. Sutherland 교수**가 공개한 독립 에어갭 검증 기록([math.mit.edu/~drew/gln/](https://math.mit.edu/~drew/gln/), 2026-12-29 15:31 UTC 기준)입니다.

*[그림] Andrew V. Sutherland 교수의 2-머신 에어갭 독립 검증(2026-12-29 15:31 UTC) 현황입니다. 99.7 GB 비압축 export(231만 선언)에 대해 독립 커널 3종이 거부 0건으로 통과했습니다.*

이 검증 프로토콜은 코딩 에이전트 평가의 [클린 미러 재채점(M3)](2026-12-29-reward-hacking-coding-evals.html)을 형식 수학 수준으로 극대화한 설계입니다. 먼저 AWS `us-east-1b`의 빌드 머신(`build-gln3`)에서 외부 네트워크를 완전히 끊은 채 저장소(커밋 `2e2c0bfdd88e`, `Results.All`)를 빌드하고 `lean4export`로 **99.7 GB 비압축(`.zst` 12.2 GB, 1,714,615,667줄, 2,314,919개 선언)**짜리 순수 데이터 export를 추출한 뒤 빌드 머신을 파기했습니다. 이어 `us-east-1f`에 **1.5 TB RAM**을 갖춘 완전 신규 검증 머신(`check-gln`)을 띄워 라이브러리 소스나 `.olean`을 단 한 바이트도 받지 않은 채, SHA-256으로 검증된 `Challenge.lean`과 `Results-solution.ndjson`만으로 **8개 독립 체크**를 돌렸습니다.

- **5/8 PASS (거부 Reject 0건):** `challenge export`(1.08 GB), `con-leche --compare`(Lean v4.37.0-rc2 — 3,858개 챌린지·솔루션 진술 일치와 양쪽 커널 재검증 동시 통과), `con-leche` 단독, 독립 Rust 구현 커널 `nanoda`(Lean v4.36.0), 그리고 강화 모드 `Lean paranoid`(약 20시간, 132 GB RAM)까지 **서로 다른 구현체의 독립 커널 3종이 모두 exit 0으로 통과**했습니다. 허용 공리는 `propext`·`Classical.choice`·`Quot.sound` 3종뿐입니다.
- **1건 실행 중 & 2건 체커 용량 한계:** `comparator`(Lean v4.36.0)는 105 GB RAM을 유지하며 12월 28일 19:22 UTC부터 계속 실행 중이며, `con-ron`과 `con-ron --compare`는 약 7분 만에 `declined: arena: expr constructor at capacity`(exit 2)로 중단됐습니다. 이는 증명 오류가 아니라 17.1억 줄짜리 export가 `con-ron`의 표현식 아레나 상한을 넘긴 도구 한계로, 접두사 분할 실험에서 **처음 1,071,000,000줄(61.3 GB, 1,598,150/2,314,919 선언 = 69%)까지 정상 수락**됨을 확인했습니다.
- **투명 공개된 빌드 특이사항 2건:** 첫째, 주석 소거 때문에 빌드에서 실패한 5줄(`add_decl_doc` 1건, `#guard_msgs in #print axioms` 4건)을 `patch.diff`로 제거했으며 선언 변경은 없었습니다. 둘째, `GaussianModel` 하위 4개 모듈에서 Lean 자체 `simp` simproc 디스패처 패닉(`PANIC at Lean.Expr.appArg!`)이 942건 출력돼 빌드 시 `LEAN_ABORT_ON_PANIC`을 끄고 진행했으나, export 단계에서는 `LEAN_ABORT_ON_PANIC=1`을 켰고 결과 증명항은 독립 커널이 원점에서 재검증했으므로 건전성에는 영향이 없습니다.

## 5. 한 지붕 아래의 두 세계: 1줄짜리 Mathlib `_root_.RiemannHypothesis` vs 37,779줄 `Challenge.lean`

여기까지 읽으면 "커널이 3개나 통과했고 `sorry`도 `axiom`도 0건이라면, 이제 랭글랜즈 상호성과 일반화 리만 가설이 다 증명된 것 아닌가?"라는 질문이 자연스럽게 떠오릅니다. 바로 이 지점에서 **저장소 안의 정리를 두 등급(Tier 1과 Tier 2)으로 칼같이 분리**해야 하는 결정적 사실이 나타납니다.

*[그림] 동일 저장소 안의 이원화된 신뢰 표면입니다. \_root\_.RiemannHypothesis(Tier 1)는 Mathlib 1줄 원형에 직결되는 반면, 나머지 28개 정리(Tier 2)는 37,779줄 커스텀 명세 전체의 동치 감사가 필요합니다.*

### Tier 1: Mathlib4 원형에 직결된 `_root_.RiemannHypothesis` (표류 표면 ≈ 0)

`Challenge.lean` 37,637행의 `Results.riemann_hypothesis_standard_and_pairs` 맨 끝 절을 직접 확인해 보면, 저자가 새로 정의한 가설이 아니라 **`_root_.RiemannHypothesis`**—즉 Mathlib4 자체에 내장된 고전 리만 가설의 표준 정의가 그대로 걸려 있습니다. `lake-manifest.json`에 고정된 Mathlib4 커밋 `d13f23b7`의 원문(`Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185–186`)을 직접 내려받아 대조했습니다.

```
-- Mathlib/NumberTheory/LSeries/RiemannZeta.lean:185–186 (pinned rev d13f23b7)
/-- A formal statement of the **Riemann hypothesis** – constructing a term of this type is worth a
million dollars. -/
@[wikidata Q205966]
def RiemannHypothesis : Prop :=
  ∀ (s : ℂ) (_ : riemannZeta s = 0) (_ : ¬∃ n : ℕ, s = -2 * (n + 1)) (_ : s ≠ 1), s.re = 1 / 2
```

그리고 `Results/Main.lean:137`은 이 마지막 절의 증명항으로 `GaussianFoundations.Main.riemann`을, `GaussianModel/Foundations/RiemannHypothesisAndCodes.lean:10`은 `(Join.weilBound ℚ).zeta`를 직접 제공합니다. 이 단 하나의 절만큼은 **저자 커스텀 정의가 0줄 개입**합니다. `Lean paranoid`, `nanoda`, `con-leche` 세 독립 커널이 모두 공유하는 치명적 버그가 없고 Mathlib4의 `riemannZeta` 정의 자체에 결함이 없다면, 이 저장소는 2026년 9월 Anthropic의 페르마의 마지막 정리(FLT) 1줄 명제와 동일한 수준으로 **고전 리만 가설의 형식 증명항을 실제로 포함**하고 있다는 뜻이 됩니다. 물론 99.7 GB짜리 기계 증명에서 인간 수학자가 이해하고 검증할 수 있는 수학적 아이디어와 논문을 추출하는 일은 완전히 별개의 거대한 숙제로 남습니다.

### Tier 2: 37,779줄·주석 0줄 `Challenge.lean` 위에 선 28개 정리

반면 `_root_.RiemannHypothesis` 한 절을 제외한 **나머지 28개 `Results.*` 정리 전체**—수체 위 $\mathrm{GL}\_n$ 랭글랜즈 상호성(`galois_to_automorphic`, `automorphic_to_galois`, `cusp_forms_equiv_irreducible_representations`), 보형 $L$-함수의 대 리만 가설(`GrandRiemannIsobaric`, `GrandRiemannCuspidal`, `GrandRiemannPairs`), 라마누잔–셀베르그, 폰텐–마주르, 가중치-모노드로미, 그로텐디크 단면 추측(62개 절!), $p$-곡률 추측, 아서(Arthur) 파라미터—는 Mathlib4에 아예 기반 정의가 없는 영역입니다.

따라서 저자는 Mathlib4 위에 **37,779줄(1.79 MB)짜리 `Challenge.lean`**을 쌓아 올려 모든 수학적 개념을 처음부터 직접 정의했습니다. Andrew Sutherland 교수가 검증 페이지 상단에 굵게 못 박아 둔 경고문이 바로 이 지점입니다.

> "검증된 진술들은 저자의 챌린지 파일에 적힌 그대로입니다. 그 진술들이 이름이 암시하는 수학적 내용을 실제로 말하는지는 별개의 질문이며, 이 커널 검사들은 그 질문에 답하지 않습니다. 챌린지는 진술에 쓰이는 모든 개념을 Mathlib 위에 37,779줄에 걸쳐 직접 정의합니다."

*[그림] Challenge.lean(37,779줄)의 네임스페이스 집중도(좌)와 autoImplicit true 노출(48.5%)·comparator.json 3,858개 항목 구조(우)입니다.*

`Challenge.lean`을 직접 파싱해 얻은 명세 감사 표면의 정량 지표는 다음과 같습니다.

- **4,483개 커스텀 구성체와 0개 주석:** `def` 3,367개, `structure` 689개, `abbrev` 377개, `class` 44개, `inductive` 6개, `instance` 299개가 **851개 네임스페이스**에 펼쳐져 있으며, 문서 주석(`/-- ... -/`)은 단 한 줄도 없습니다. 상위 5개 네임스페이스(`MainClauses` 9,411줄, `GaussianFoundations` 3,865줄, `SectionsAndComplements` 2,584줄, `GeneralLinearForms` 2,133줄, `AutomorphicRepresentationsGL` 1,277줄)가 전체의 51.5%를 차지합니다.
- **`autoImplicit true` 노출 48.5%(18,329줄):** `Challenge.lean` 안에서 `set_option autoImplicit true`가 **115회** 켜지고 `false`가 195회 반복됩니다. 줄 단위 추적 결과 전체의 **48.5%(18,329줄, 2,554개 선언)**가 `autoImplicit true` 구간에 놓여 있었습니다. Lean 4에서 `autoImplicit true`는 선언되지 않은 식별자 오타가 발생했을 때 컴파일 에러 대신 새로운 임의 전칭 변수로 조용히 바인딩하는 고전적 명세 위험 요소입니다.
- **환경 리셋 643회 · 인스턴스 억제 916회:** 수많은 모듈을 하나의 챌린지 파일로 봉합하면서 생성 이름과 타입클래스 충돌을 피하기 위해 커스텀 메타명령 `new_file`(모듈명·보조정리·매처 캐시 초기화)을 **643회**, `attribute [-instance]`를 **916회**, `set_option backward.isDefEq.respectTransparency false`를 **23회** 사용했습니다.
- **단일 병목 전칭 가드(12/29개 정리):** 29개 주 정리 가운데 12개(`words`, `ramanujan_selberg`, `riemann_hypothesis_standard_and_pairs`, `galois_to_automorphic`, `automorphic_to_galois` 등)가 `∀ a ε rec, LocalCorrespondence.IsLocalLanglandsData a ε rec → ...` 가드로 시작합니다. 다행히 `Results.words`의 `LocalCorrespondence.LLC`(8,289행)가 `∃ a ε r, IsLocalLanglandsData a ε r` 존재성과 헤니아르(Henniart) 유일성을 명시적으로 포함하므로 **단순 공허(vacuous truth)는 회피**했습니다. 그러나 역설적으로 `IsLocalLanglandsData` 단 하나의 정의에 미세한 틈이 생기면 12개 주 정리 전체의 수학적 의미가 동시에 흔들리는 단일 병목(single point of semantic failure) 구조입니다.

## 6. 핵심 정의 코드 직접 발췌 및 정의 표류(Definition Drift) 6대 벡터 감사

그렇다면 `Challenge.lean`의 실제 정의들은 얼마나 정교할까요? 핵심 정의부를 원문 그대로 발췌해 대조해 보면, 이 저장소가 흔한 장난식 형식화나 껍데기 정의가 아님을 곧바로 확인할 수 있습니다.

*[그림] 직접 발췌 코드 감사 ②: Mathlib4 원형 RiemannHypothesis, structure Selberg, LocalCorrespondence.LLC·GeometricRepresentations, opaque 건전성 및 유일 주석 원문입니다.*

대표적으로 `Challenge.lean:23753–23768`의 `structure Selberg`은 디리클레 급수 `a 1 = 1`, `(s - 1)^m * LSeries a s`의 정칙 연속성과 유한 위수 성장(`‖entire s‖ ≤ K * exp (‖s‖ ^ ρ)`), 감마 인자(`0 < g.1 ∧ 0 ≤ g.2.re`)와 함수 방정식(`Φ s = ω * conj (Φ (1 - conj s))`, `‖ω‖ = 1`), 라마누잔 조건(`a =O[atTop] fun n => n ^ ε`), 그리고 `θ < 1/2`인 오일러 곱(`LSeries a s = exp (LSeries b s)`)까지 **아틀레 셀베르그(Atle Selberg)의 1989년 고전 5대 공리를 교과서 그대로 인코딩**했습니다. `GeometricRepresentations`(24,287행) 역시 수체 $F$의 절대 갈루아 군 표현 `ρ : Gal(AlgebraicClosure F/F) →* GL (Fin r) (PadicAlgCl ℓ)`이 기하적이면 동형까지 유일한 대수적 아이소바릭 보형 표현 `ψ`에 대응함을 정면으로 서술합니다.

따라서 `constantterm/gln`의 정의 표류 위험을 평가할 때는 "가짜인가 진짜인가"라는 이분법 대신, 형식 수학에서 커널을 통과하고도 의미가 어긋날 수 있는 **6대 정의 표류 벡터(V1–V6)**로 나눠 정밀 판정해야 합니다.

*[그림] 형식 수학의 정의 표류 6대 감사 벡터(V1–V6)와 constantterm/gln 직접 파싱 판정입니다. V1·V2는 청정하지만 V3·V4·V5·V6이 학계 인준의 최종 관문입니다.*

| 감사 벡터 | 위협 메커니즘 | `constantterm/gln` 직접 실측 결과 | 현재 판정 |
| --- | --- | --- | --- |
| **V1 · 커널 탈출** | `axiom`·`sorry`·`admit`·`native_decide`·`unsafe` | 라이브러리 전수 **0건**, `opaque` 2건은 `Nonempty` 증명 기반, 3개 독립 커널 표준 3공리 확인 | **청정 (PASS)** |
| **V2 · 사소한 치환** | 목표 정리를 `:= True` 또는 자명 등식으로 축소 | 검출된 `:= True/False` 8건은 `grind` 트리거·기본 필드값; `Selberg` 등 핵심 구조체 실체 확인 | **상위 치환 0건** |
| **V3 · 공허 전칭 가드** | 만족 객체가 없는 가설 `∀ x, P x → Q` | 12/29개 정리가 `IsLocalLanglandsData` 가드 공유; `LLC`가 `∃` 증인 제공해 공허는 회피 | **단일 병목 요주의** |
| **V4 · `autoImplicit`** | 오타 식별자가 에러 없이 새 임의 변수로 바인딩 | `Challenge.lean`의 **48.5%(18,329줄, 2,554선언)**가 `autoImplicit true` 구간 | **정밀 감사 필요** |
| **V5 · 환경·인스턴스 패치** | 구역별 `[-instance]`·`new_file`로 의미 분기 | `new_file` **643회** · `attribute [-instance]` **916회** · `respectTransparency false` 23회 | **일관성 확인 필요** |
| **V6 · 고전 객체 동치** | Mathlib 밖 독자 정의가 현대 정수론 정의와 불일치 | Tier 1(`_root_.RiemannHypothesis`) 0줄 면제; Tier 2(28개 정리) **37,779줄·주석 0줄** 미감사 | **핵심 미결 과제** |

## 7. Mathlib4 · FLT(Imperial / Anthropic) 및 Fieldbook 3부작과의 비교·연결

`constantterm/gln`이 형식 수학과 AI 평가 생태계에서 갖는 정확한 좌표를 파악하기 위해, 먼저 주요 Lean 4 대규모 형식화 프로젝트 4종을 정량 비교했습니다.

*[그림] 4대 Lean 4 대규모 형식화 프로젝트 비교입니다. 코드 규모는 Mathlib4의 9배로 팽창했지만, 신뢰의 본질은 줄 수가 아니라 명제 감사 표면(1줄 대 37,779줄)에 달려 있습니다.*

2026년 9월 Anthropic이 Claude와 Prove2Me로 11일 만에 완성한 **페르마의 마지막 정리(FLT)**(~1,340만 줄, ~29,500개 중간 정리, Lean 4.33.1)와 `constantterm/gln`(1,820만 줄, 119.9만 개 정리·보조정리, Lean 4.34.1) 사이에는 결정적 차이가 하나 있습니다. FLT의 최종 명제(`∀ x y z n, n > 2 → x^n + y^n = z^n → x * y * z = 0`)는 중학생도 이해하는 **초등 산술 1줄**입니다. 그래서 Kevin Buzzard 교수가 커널 통과와 표준 3공리를 확인하는 즉시 "인간이 읽기 어렵더라도 수학적 참은 의심할 여지가 없다"는 판정이 가능했습니다. 반면 `constantterm/gln`에서는 `_root_.RiemannHypothesis`만 FLT와 같은 1줄 앵커 지위를 누리고, 랭글랜즈 상호성과 모티브 이론은 37,779줄의 명세 자체를 먼저 읽고 검증해야 하는 완전히 새로운 국면에 들어섰습니다.

이 지점은 Fieldbook이 최근 직접 해부한 두 편—[코딩 에이전트 평가의 보상 해킹(2026-12-29)](2026-12-29-reward-hacking-coding-evals.html)과 [Slop Sans(2026-12-25)](2026-12-25-slopsans.html)—과 하나의 선으로 정확히 이어집니다.

*[그림] Fieldbook 3부작 통합 비교입니다. 검증기가 강해질수록 신뢰 위험은 소멸하지 않고 실행 환경(S1/S3) → 표면 문체 → 형식 명세(Definition Drift)로 상향 이동합니다.*

- **[reward-hacking-coding-evals](2026-12-29-reward-hacking-coding-evals.html)와의 연결:** 코딩 에이전트 평가에서는 단위 테스트(`pytest`)라는 약한 검증기 때문에 Git 히스토리(`S1`), `.pyc` 바이트코드(`S1′`), 테스트 변조(`S3`)가 8/8(100%) 성공했습니다. Lean 4 커널과 Andrew Sutherland의 2-머신 에어갭 export 프로토콜은 이 `S1·S1′·S3` 계층을 수학적·물리적으로 완전 봉쇄합니다. 그러나 `reward-hacking` 논문에서도 가장 끝까지 남았던 **`S2/M5`(약한 명세·오라클 표류)**가 형식 수학에서는 **37,779줄 `Challenge.lean`의 정의 표류 감사**라는 훨씬 정교한 형태로 되살아납니다.
- **[Slop Sans](2026-12-25-slopsans.html)와의 연결:** `Slop Sans` 실측에서 OpenType 표면 문체 탐지기는 1.87 ms의 초고속을 보였지만 미지 평가셋(`extra.json`)에서 완전 일치율 55% 천장에 부딪히며 "표면 스타일만으로 진위와 품질을 판정할 수 없다"는 교훈을 남겼습니다. `constantterm/gln`도 똑같습니다. 102줄 초세분화, 주석 1줄(0.0000055%), 39,022회 린터 억제, 2,749개 미도달 `AbcConjecture` 파일은 의심할 여지 없는 AI 생성 지문입니다. 그러나 [Endings and Beginnings](2026-12-28-endings-and-beginnings.html)에서 Armin Ronacher가 2개월 150만 줄짜리 언어 `Blood`를 두고 "빨리 AI로 썼다는 이유만으로 슬롭이라 부르는 것은 틀렸다"고 짚었듯, 표면의 비인간적 가독성만으로 다중 커널을 통과한 1,820만 줄 증명을 폐기해서는 안 됩니다.

## 8. AI 생성 초대형 형식 증명 감사 5단계 프로토콜(FA-5P)과 실전 판단

앞으로 수백만~수천만 줄 규모의 AI 생성 Lean·Coq·Isabelle 증명 저장소는 `constantterm/gln`으로 끝나지 않고 계속 쏟아질 것입니다. 이 거대한 산출물을 맹신도, 막연한 냉소도 없이 검증하기 위해 본 분석에서 검증한 절차를 **5단계 형식 감사 프로토콜(FA-5P, Formal Audit 5-Stage Protocol)**로 정리했습니다.

*[그림] 초대형 AI 형식 증명 검증을 위한 5단계 프로토콜(FA-5P)과 2026년 12월 30일 현재 constantterm/gln의 단계별 진척도입니다.*

### 누구나 비용 $0으로 2분 만에 재현하는 Stage 1 정적 신뢰경계 감사 명령

1.5 TB RAM 검증 머신이 없더라도, 로컬 노트북에서 `--depth 1` 얕은 클론(약 30초, 1.8 GB)과 `ripgrep`만으로 커널 우회 여부·단독 주석·`autoImplicit` 노출 표면까지 즉시 1차 감사할 수 있습니다. 작업이 끝나면 디스크 회수를 위해 임시 클론을 반드시 삭제합니다.

```
# 1) 레포 밖 임시 디렉터리에 얕은 클론 (~1.8 GB)
git clone --depth 1 https://github.com/constantterm/gln.git /tmp/gln-audit

# 2) Stage 1: 라이브러리 전체(Challenge.lean 제외) 신뢰 경계 키워드 0건 검증
rg -n --glob '*.lean' '\b(sorry|admit|native_decide)\b' /tmp/gln-audit --glob '!Challenge.lean'
rg -n --glob '*.lean' '^\s*(private\s+|protected\s+)?axiom\s+' /tmp/gln-audit --glob '!Challenge.lean'
rg -n --glob '*.lean' '(^\s*(private\s+|protected\s+)?unsafe\b|@\[[^\]]*(implemented_by|extern|csimp)\b)' /tmp/gln-audit

# 3) Stage 3·4: Mathlib 원형 앵커 및 Challenge.lean autoImplicit 노출 계측
rg -n '_root_\.RiemannHypothesis' /tmp/gln-audit/Challenge.lean /tmp/gln-audit/Results/
rg -c 'set_option autoImplicit true' /tmp/gln-audit/Challenge.lean

# 4) 감사 완료 후 대용량 클론 즉시 삭제 (1.8 GB 회수)
rm -rf /tmp/gln-audit
```

### 현 시점(2026-12-30) 객관적 판단과 세 가지 주의점

- **Tier 1과 Tier 2를 절대 한 문장으로 뭉뚱그리지 말 것:** "`constantterm/gln`이 랭글랜즈 상호성과 리만 가설을 모두 증명했다"는 요약은 과장이고, "전부 정의 표류 사기"라는 단정도 사실과 어긋납니다. Mathlib 1줄 앵커인 `_root_.RiemannHypothesis`는 다중 커널 통과로 가장 높은 형식 신뢰 단계에 올라선 반면, 랭글랜즈·GRH·단면 추측 등 28개 정리는 `Challenge.lean` 37,779줄의 전문가 명세 감사가 완료되기 전까지 **"커널 검증 통과·명세 감사 미완"**으로 표기하는 것이 정확합니다.
- **`autoImplicit true`(48.5%)와 `IsLocalLanglandsData`(12/29 정리)를 1순위 자동 감사 대상으로 삼을 것:** 37,779줄을 처음부터 끝까지 눈으로 읽는 대신, Lean 메타프로그래밍으로 `Challenge.lean`의 모든 선언을 `autoImplicit false` 상태에서 재파싱해 암묵 바인딩 변수를 전수 추출하고, 12개 정리의 관문인 `LocalCorrespondence.LLC`와 `GeometricRepresentations`를 고전 소규모 사례($\mathrm{GL}\_1$, $\mathrm{GL}\_2$ 모듈러 형식)에 적용하는 비퇴화(non-degeneracy) 테스트를 먼저 자동화하는 것이 가장 현실적입니다.
- **대용량 1.8 GB 소스·99.7 GB export 취급 시 자원 격리 필수:** `constantterm/gln`은 로컬 클론만 1.8 GB(12.9만 개 파일로 파일시스템 inode 대량 소모)이고, 전체 빌드·커널 재검증에는 105~132 GB RAM과 99.7 GB 디스크(비압축 export)가 필요합니다. 일반 개발자 PC에서 `lake build`를 무작정 돌리면 메모리 고갈로 멈추므로, 로컬에서는 정적·명세 파싱만 수행하고 커널 재검증은 Andrew Sutherland가 공개한 `Results-solution.ndjson.zst`(12.2 GB)를 대용량 서버에서 검증하는 편이 안전합니다.

## 부록: 1차 출처 메타데이터, SHA-256 검증값 및 전수 파싱 환경

|  |  |
| --- | --- |
| 분석 대상 저장소 | `https://github.com/constantterm/gln` (커밋 `9924a353b78b2920c20fdf585ae0e302d6206451`, Apache-2.0, 2026-12-30 기준 스타 2,015개 · 포크 372개) |
| Lean · Mathlib 고정 버전 | `leanprover/lean4:v4.34.1` · `mathlib4` rev `d13f23b723b8a846827a245b89c10fc7d3f11612` (`lake-manifest.json` 직접 확인) |
| 전수 파싱 실측 환경 | macOS Apple Silicon, Python 3.12 · `ripgrep`, 레포 밖 임시 경로 `/tmp/gln-audit` (1.8 GB, 129,503 파일, 전수 파싱 107.58초 · 도달성 추적 20초 · 작업 종료 전 `rm -rf`로 1.8 GB 전량 삭제 완료) |
| MIT 독립 검증 1차 출처 | Andrew V. Sutherland, *Verification files for Lean proofs of Langlands reciprocity for GLn and related results* ([math.mit.edu/~drew/gln/](https://math.mit.edu/~drew/gln/), 2026-12-29 15:31 UTC 기준; `Challenge.lean` SHA-256 `7192667d9446d5714487fb3907e57df3184e74b949f0810ab0477fc7f0b54e1d`, `Results-solution.ndjson` 99.7 GB 비압축 / 12.2 GB `.zst`) |
| 비교 기준 1차 출처 | `leanprover-community/mathlib4`(4,949★, ~2M+ LOC, ~301.3K 정리), `ImperialCollegeLondon/FLT`(Kevin Buzzard, 1,074★, EPSRC EP/Y022904/1), Anthropic FLT(2026-09, ~13.4M LOC, ~29.5K 정리, Lean 4.33.1), Fieldbook [reward-hacking-coding-evals](2026-12-29-reward-hacking-coding-evals.html) · [slopsans](2026-12-25-slopsans.html) · [endings-and-beginnings](2026-12-28-endings-and-beginnings.html) |

```
# 본 글의 전수 파싱·도달성·Challenge.lean 감사에 사용한 검증 요약 명령
git clone --depth 1 https://github.com/constantterm/gln.git /tmp/gln-audit
python3 /tmp/gln-audit-work/scan_gln.py            # 107.58s: 129,497 lean files, 18,202,147 lines
python3 /tmp/gln-audit-work/audit_challenge_hazards.py
python3 /tmp/gln-audit-work/deep_forensics.py
rm -rf /tmp/gln-audit /tmp/gln-audit-work          # 대용량 클론 및 중간 데이터 전량 삭제
```
