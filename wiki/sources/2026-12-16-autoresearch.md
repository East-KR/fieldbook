---
name: 2026-12-16-autoresearch
description: "원문 글: autoresearch, 단일 지표로 도는 코드 개선 루프 검증. 카파시가 GPU 학습으로 보여 준 단일 변경, 지표 측정, 유지 및 되돌리기 루프를 Claude Code 스킬로 확장한 도구입니다. 프런트엔드 번들 크기와 오류 수를 걸어 검증했습니다."
metadata:
  type: "article"
  title: "autoresearch, 단일 지표로 도는 코드 개선 루프 검증"
  date: "2026-12-16"
  repo: "uditgoenka/autoresearch"
  tags: ["AI×FE", "에이전트 스킬", "Claude Code", "번들 분석", "에이전트 보안", "토큰"]
  reading_minutes: 32
  byline: "github.com/uditgoenka/autoresearch 읽는 데 32분 v2.3.01, master 3b18f5e"
  human_page: "../../site/2026-12-16-autoresearch.html"
---

# autoresearch, 단일 지표로 도는 코드 개선 루프 검증

카파시가 GPU 학습으로 보여 준 단일 변경, 지표 측정, 유지 및 되돌리기 루프를 Claude Code 스킬로 확장한 도구입니다. 프런트엔드 번들 크기와 오류 수를 걸어 검증했습니다.

## 요약

단일 수정 후 지표를 측정해 유지하거나 되돌리는 실험 루프를 Claude Code 스킬과 14개 슬래시 명령으로 일반화한 도구입니다. 프론트엔드 번들 크기와 오류 수를 걸어 검증했습니다.

**판정: 격리된 일회성 브랜치에서 특성화 테스트와 함께 조건부 권장** 번들 용량과 타입 및 린트 오류 수처럼 결정적인 지표에서는 기능 삭제 같은 편법 없이 작동했습니다. 다만 스킬 없이 지시해도 동일 결과에 더 적은 토큰으로 도달했고 가드 테스트 밖의 예외 동작이 바뀌었으며 내장 훅은 보안 격리 장치가 아닙니다.

### 단일 지표 개선 루프 진행 순서

1. **5개 항목 설정**: 수정 범위(Scope), 측정 명령(Verify), 지표명 및 방향(Metric), 회귀 방지 검사(Guard), 반복 횟수를 지정합니다.
2. **단일 변경 후 선커밋**: TSV 기록과 `git log`를 확인한 뒤 범위 내 한 가지만 수정해 `experiment:` 접두사로 먼저 커밋합니다.
3. **측정 및 유지 판정**: Verify 수치 개선과 Guard 통과를 모두 충족하면 유지하고 실패하면 `git revert`로 되돌립니다.
4. **정체 시 분기 탐색**: 예산 33%, 66% 지점이나 5회 연속 정체 시 fork-and-flush로 독립 worktree 가지 4개를 띄워 최고 커밋만 병합합니다.

### 단일 파일 GPU 학습 루프를 일반 코드 지표 개선용 스킬로 확장했습니다

원조 karpathy/autoresearch는 단일 학습 스크립트를 수정해 5분간 모델을 학습시키고 검증 지표 `val_bpb` 개선 여부로 커밋을 유지하거나 되돌리는 도구입니다(NVIDIA GPU 필수라 본문에서는 미실행).

원조 진행 그래프의 마지막 개선이 난수 시드 변경이었다는 점은 단일 지표 최적화 루프가 측정 잡음까지 개선으로 채택할 수 있음을 보여 줍니다.

기계적 측정 지표와 수 분 내 검증 명령, git 되돌리기 세 요소만 있으면 일반 소프트웨어에도 적용할 수 있어 여러 포크로 확산됐습니다.

*[그림] 원조 README의 실험 진행 그래프입니다. 83회 시도 중 15회를 채택했습니다. 출처: karpathy/autoresearch README*

### 회귀 방지용 Guard 항목과 14개 명령, 9개 훅을 결합했습니다

uditgoenka판은 고정된 모델 학습 자리를 사용자 정의 Scope, Verify, Metric, Guard 설정으로 바꾸고 기본 25회 제한과 `git revert` 이력 보존을 도입했습니다.

오류 수를 0으로 줄이는 `:fix`, 파손 위험을 예측하는 `:predict`, 목표 문장을 명령 파이프라인으로 묶는 오케스트레이터, 정체 구간 분기 탐색인 fork-and-flush 등 14개 명령과 9개 훅을 포함합니다.

설치 스크립트는 외부 통신 없이 파일 복사와 설정 병합만 수행하지만 비대화형 무인자 실행 시 자동으로 `~/.claude` 전역 설치를 수행하므로 이번 실험에서는 가짜 HOME과 `--local` 옵션, 최소 `--allowedTools`만 부여했습니다.

*[그림] 명령 파일과 참조 문서를 바탕으로 정리한 기본 루프 및 fork-and-flush 구조입니다.*

### 번들 용량 절감 실험에서 대형 의존성 2종 교체 이후 6회 반복의 추가 절감은 26바이트였습니다

moment와 lodash 전체를 포함한 React 앱(기준 gzip 172,174바이트)에 8회 예산을 걸었습니다. Haiku 2회는 모두 moment의 `Intl` 교체와 lodash의 내장 배열 메서드 교체 두 단계로 약 69,000바이트에 도달한 뒤 2회차에서 임의 종료했고 TSV 시각도 가상 값으로 채웠습니다.

Sonnet은 8회를 모두 채우고 fork 라운드까지 실행했습니다. worktree 가지 4개 중 2개는 도구 권한에 막혔고 `StrictMode` 제거 가지는 개발 검증 손실을 이유로 기각해, 나머지 6회와 분기 탐색으로 추가 절감한 용량은 총 26바이트였습니다.

*[그림] 회차별 번들 gzip 용량 추이입니다. 실질적인 절감은 처음 두 회차에서 모두 발생했습니다.*

*[그림] Sonnet 실행 중 예산 50% 시점에 열린 fork 라운드 분기 결과입니다.*

Sonnet 실행 종료 후 저장소에는 실험 커밋 9개와 Revert 커밋 5개, worktree 브랜치 2개, incumbent 태그가 남아 공유 브랜치보다는 실험 전용 일회성 브랜치 운용이 적합합니다.

### 기능 삭제 편법은 없었으나 테스트 밖의 잘못된 날짜 예외 처리가 변경됐습니다

미공개 검증 테스트 6개로 CSV 내보내기와 도움말 패널 유지 여부를 사후 확인한 결과 스킬 실행 3회 모두 기능을 훼손하지 않고 통과했습니다.

반면 `:predict`로 사전 분석해 보니 moment가 문자열 `Invalid date`를 반환하던 깨진 날짜 입력에서 `Intl` 교체 코드는 런타임 예외를 던졌으며, 루프 결과물 6건 모두 이 예외를 처리하지 않았습니다.

- 6/6 비공개 테스트: 스킬 실행 3회 모두 미테스트 기능 보존 통과
- 0 건: 용량 절감을 위해 기존 UI 기능을 삭제한 실행 수
- 6/6 실행: 잘못된 날짜 입력 시 런타임 예외 미처리 건수

```
moment invalid LL: "Invalid date"
Intl invalid: RangeError: Invalid time value
```

### 스킬 미적용 지시도 동일 용량에 도달했으며 스킬의 실익은 기록 정형화에 있습니다

동일 앱 사본에 일반 자연어로 같은 목표를 지시하자 Haiku 2회와 Sonnet 1회 모두 동일하게 약 69,000바이트에 도달했습니다. 입력 토큰과 비용은 스킬 적용 측이 Haiku 약 2배, Sonnet $1.51 대 $0.33으로 높았습니다.

스킬이 제공하는 가치는 결과 수치 자체보다 회차별 정형 커밋과 Revert 기록, TSV 로그, 단계 간 `handoff.json` 인계 형식에 있으므로 개선 지점이 자잘하게 흩어진 과제에 더 적합합니다.

*[그림] 동일 번들 절감 과제의 스킬 적용 대 미적용 실행 비교입니다(각 1회).*

### fix 명령은 우회 주석 없이 오류 10개를 9회 만에 0건으로 줄였습니다

tsc 오류 3개, ESLint 경고 5개, 실패 테스트 2개를 심고 `/autoresearch:fix`를 실행하자 Haiku가 9회(106초, $0.026) 만에 `any`나 `@ts-ignore`, `eslint-disable` 없이 모두 해결하고 요구사항 해석이 필요한 변경 지점 3곳을 별도 명시했습니다.

읽기 전용 명령인 `:predict`는 얕은 탐색 50초, $0.014로 파손 위험 8건을 정확히 짚었고 오케스트레이터 `--dry-run`은 24초 만에 직전 `handoff.json`을 읽어 골든 테스트 추가 단계를 포함한 실행 순서를 구성했습니다.

*[그림] 주입한 오류 10개를 9회 커밋으로 모두 해결한 fix 실행 경과입니다(Haiku 1회).*

### 내장 훅 우회 가능성과 토큰 95% 절감 주장의 실측 대조

PreToolUse 훅 3종에 합성 입력 64개를 주입한 결과 위험 명령 차단은 루프 활성 시에만 작동하고 `find -delete`나 base64 인코딩 셸 실행은 그대로 통과했으며 `scout-block`은 번들 분석에 필요한 `dist/` 조회까지 차단했습니다.

README의 호출당 10만 → 5~8천 토큰(95% 감소) 설명을 버전별 파일로 실측한 결과 기본 클래식 루프 기준 38,577토큰에서 6,633토큰으로 약 83% 감소였으며 10만 토큰 초과는 구형 참조 문서 14개를 일괄 로드할 때만 해당됐습니다.

*[그림] PreToolUse 훅 3종에 합성 입력 64건을 넣어 확인한 차단 검증 결과입니다.*

*[그림] 버전별 단일 호출 로드 파일의 실측 토큰 수 비교입니다.*

### 활용 시나리오

- **일회성 브랜치에서 프론트엔드 번들 용량 절감 후보를 탐색할 때** [직접 확인]: 빌드 용량이 결정적 수치라 루프와 이력 기록이 명확히 남습니다. 대형 의존성 한두 개 교체가 전부인 경우에는 일반 지시만으로도 충분합니다.
- **누적된 TypeScript 및 ESLint 오류를 개별 커밋 단위로 정리할 때** [직접 확인]: `:fix`가 오류 하나당 커밋 하나를 남겨 코드 리뷰가 수월하며 타입 범위를 넓힌 수정만 별도로 검수하면 됩니다.
- **라이브러리 교체 전 엣지 케이스 파손 목록을 먼저 도출할 때** [일부 확인]: `:predict --depth shallow`로 50초 만에 깨진 날짜 예외나 빈 배열 합계 오류 후보를 뽑아 Guard 테스트 작성 기준으로 삼을 수 있습니다.
- **다수의 세부 항목이 얽힌 Lighthouse 점수를 반복 개선할 때** [아이디어]: 개선 지렛대가 여럿인 작업에 맞으나 측정 편차를 줄이기 위해 Verify에서 다회 중앙값을 계산하고 클래식 루프 인자를 직접 지정해야 합니다.

### 설치 전 확인 사항

- [높음] 비대화형 셸에서 `install.sh`를 인자 없이 실행하면 확인 없이 `~/.claude` 전역 경로에 설치하고 전역 `settings.json`에 훅 9개를 병합합니다.
- [중간] 내장 훅은 보안 샌드박스가 아니며 루프 외 세션이나 간접 셸 명령을 막지 못하고 `--local` 설치 시에도 `~/.claude/hooks/.logs/`에 로그를 남깁니다.
- [낮음] 실행마다 다수의 실험 커밋과 Revert 커밋, worktree 브랜치, 태그가 생성되므로 반드시 별도 일회성 브랜치에서 실행합니다.

### 프로젝트 로컬 설치 및 사전 위험 예측 명령

대화형 터미널에서 `--local` 플래그로 대상 프로젝트에만 설치한 뒤 새 Claude Code 세션에서 호출합니다.

```
bash ../autoresearch/scripts/install.sh --claude --local
/autoresearch:predict Scope: src/**/*.ts Goal: what could break --depth shallow
/autoresearch  (Goal, Scope, Metric, Direction, Verify, Guard, Iterations)
```

## 세 줄 요약

- uditgoenka/autoresearch는 카파시의 [autoresearch](https://github.com/karpathy/autoresearch)를 Claude Code, OpenCode, Codex, pi에서 쓰는 스킬로 확장한 도구입니다. 슬래시 명령 14개와 훅 9개를 갖추고 목표 문장만으로 명령 순서를 짜는 오케스트레이터와 정체 구간을 타개하는 fork-and-flush 기능을 포함합니다.
- React 예제 앱의 번들 gzip 크기를 목표로 실행한 결과 172,174바이트에서 약 69,000바이트로 줄었고 기존 기능을 삭제하는 편법은 없었습니다. 다만 스킬 없이 자연어로만 시킨 대조군도 동일한 두 번의 변경으로 같은 크기에 도달하면서 토큰은 절반만 썼습니다. 오류 수정 명령인 `/autoresearch:fix`는 심어 둔 오류 10개를 106초 만에 0건으로 줄였습니다.
- 결과 수치 자체보다 실험 이력이 정형화되어 남는 도구입니다. 회차마다 커밋과 되돌리기, TSV 로그가 기록되며 내장 훅은 루프 실행 중에만 일부 위험 명령을 막습니다. 결정적인 수치 지표가 있는 프런트엔드 작업을 일회성 브랜치에서 돌릴 때 적합하며 내장 훅을 보안 격리 장치로 신뢰해서는 안 됩니다.

올해 3월 카파시가 공개한 원조 autoresearch는 파이썬 파일 세 개로 구성된 저장소였습니다. 에이전트가 학습 코드를 한 군데 수정한 뒤 소형 언어 모델을 5분간 학습시키고 검증 지표가 개선되면 커밋을 유지하고 악화되면 되돌립니다. 밤새 반복하면 아침에 약 100회의 실험 기록이 남는다는 구조로 스타 10만 개를 넘겼고, 모델 학습 외의 일반 코드 지표에도 같은 루프를 적용하려는 포크들이 잇따라 나왔습니다.

uditgoenka/autoresearch는 그중 Claude Code 생태계에서 가장 많은 스타를 모은 확장판입니다. 프런트엔드 개발에서도 번들 크기, Lighthouse 점수, 테스트 커버리지, tsc 오류 수, 빌드 시간처럼 숫자로 측정되는 지표가 많지만, 단일 숫자만 걸고 자율 실행을 맡기면 숫자만 개선되고 실제 화면 동작이 망가지는 부작용이 생기기 쉽습니다.

이번 실험에서는 세 가지를 검증했습니다. 루프가 목표 수치를 실제로 줄이는지, 수치를 줄이는 과정에서 미테스트 기능을 삭제하는 편법을 쓰는지, 스킬 없이 일반 프롬프트로 지시했을 때와 어떤 차이가 나는지입니다. 카파시 원조 저장소는 구조 설명에만 참고하고 실제 실행 검증은 스킬판으로 진행했습니다.

## 카파시 원조 저장소의 3파일 구조와 잡음 채택 한계

원조 저장소는 카파시의 nanochat을 단일 GPU용으로 축소한 학습 코드입니다. 핵심 파일은 세 개뿐입니다. 데이터 전처리와 평가를 담당하는 389줄 분량의 `prepare.py`는 수정 금지로 묶어 두고, 모델과 옵티마이저, 학습 루프가 합쳐진 630줄짜리 `train.py`만 에이전트가 수정합니다. 사람이 다듬는 파일은 에이전트 지침서인 `program.md` 하나입니다.

진행 규칙은 단순합니다. 학습은 초기화 시간을 빼고 정확히 5분(`TIME_BUDGET = 300`) 동안만 돌며 평가 지표는 검증 데이터의 바이트당 비트 수인 `val_bpb` 하나입니다. 토크나이저 어휘 크기와 무관해 아키텍처 변경 시에도 동일 기준으로 비교됩니다. 수치가 개선되면 커밋을 유지해 브랜치를 전진시키고 같거나 나빠지면 `git reset`으로 되돌립니다. 실행 이력은 `results.tsv`에 기록하되 git에는 커밋하지 않습니다. `program.md`에는 중단 확인 없이 무한 반복하라는 지시가 적혀 있어 1회 5분 기준 시간당 12회, 하룻밤 약 100회 실행을 전제로 합니다.

*[그림] 원조 README 상단의 실험 추이 그래프입니다. 83회 시도 중 15회를 채택했으며 마지막 개선 항목이 난수 시드 변경(42→137)인 점이 드러납니다. 출처: karpathy/autoresearch README(progress.png)*

그래프 오른쪽 끝의 마지막 채택 항목을 보면 모델 구조나 학습률이 아니라 난수 시드를 42에서 137로 바꾼 변경입니다. 단일 측정값으로 유지 여부를 결정하는 루프는 우연한 측정 편차까지 개선으로 채택할 수 있다는 한계를 원조 그래프가 그대로 보여 줍니다.

원조 코드는 NVIDIA 단일 GPU(H100 기준) 전용이며 `train.py`가 `torch.device("cuda")`와 Flash Attention 3를 직접 호출하고 Hugging Face의 `karpathy/climbmix-400b-shuffle` 데이터를 `~/.cache/autoresearch`에 내려받으므로 로컬 맥에서는 실행하지 않았습니다. macOS 이식 포크들도 있으나 본문에서는 범용 코드 루프 확장에 초점을 맞췄습니다.

이 패턴이 빠르게 확산된 이유는 필수 요건이 GPU가 아니라 기계적 단일 지표, 수 분 내 끝나는 검증 명령, 실패 시 복구할 git 저장소 세 가지뿐이기 때문입니다.

## 범용 지표 설정과 Guard 검사를 도입한 스킬판 구조

uditgoenka/autoresearch는 3월 13일 공개되었으며 분석 기준은 12월 1일 커밋 `3b18f5e`(v2.3.01)입니다. 스타 6,959개, 포크 497개, MIT 라이선스이며 대부분 셸 스크립트와 마크다운 문서로 구성됩니다. 지원 도구는 Claude Code, OpenCode, Codex, pi, Muse 다섯 가지이나 내장 훅은 Claude Code와 pi에서만 동작합니다.

핵심 확장은 고정되어 있던 `train.py`, `val_bpb`, 5분 학습 자리를 사용자가 지정하는 다섯 개 필드로 일반화한 점입니다. 수정 허용 파일 범위인 `Scope`, 수치 산출 명령인 `Verify`, 지표 이름과 증감 방향인 `Metric` 및 `Direction`, 그리고 지표와 별개로 반드시 통과해야 하는 회귀 방지 검사인 `Guard`입니다. 원조에 없던 `Guard` 필드에 `npm test` 같은 검증 명령을 걸어 기능 파손을 막습니다.

*[그림] 기본 루프 1회전 구조입니다. 명령 문서 commands/autoresearch.md와 참조 문서를 기준으로 정리했습니다.*

단위 회전 절차는 원조와 유사합니다. 결과 TSV 말미와 `git log`를 확인한 뒤 허용 범위 안에서 한 가지만 수정하고 측정 전에 `experiment:` 접두사로 먼저 커밋합니다. 이어서 Verify로 지표를 측정하고 Guard를 실행해 둘 다 충족하면 유지하고 실패하면 `git revert HEAD --no-edit`로 되돌립니다. 원조의 `reset`과 달리 실패한 시도가 Revert 커밋으로 이력에 남으며, 기본 반복 횟수도 무한 실행 대신 25회로 제한됩니다(무제한 실행은 `Iterations: unlimited` 명시 필요).

README의 8대 원칙 가운데 4번 항목은 최적화된 지표가 기존 동작 보존을 보장하지 않는다고 명시하며 기계적 탐색 신호와 최종 수용 검증을 분리하라고 안내합니다. 별도 참조 문서인 `references/behavior-preserving-optimization.md`는 수정 전 입출력 스냅숏을 먼저 떠 두고 매 회차 대조하는 특성화 테스트 절차를 정의합니다.

### 슬래시 명령 14개와 얇게 분리된 라우터 문서

제공되는 슬래시 명령은 설정 생성용 `:plan`, 원인 추적용 `:debug`, 오류 0건 수렴용 `:fix`, 보안 점검용 `:security`, 배포 점검용 `:ship`, 시나리오 탐색용 `:scenario`, 다중 페르소나 위험 예측용 `:predict`, 문서화용 `:learn`, 반론 검증용 `:reason`, 요구사항 구체화용 `:probe`, 개선안 도출용 `:improve`, 실험 평가용 `:evals`, 회귀 검사용 `:regression` 13개에 기본 루트 명령 `/autoresearch`를 더해 총 14개입니다. 모든 명령 프런트매터에 `disable-model-invocation: true`가 지정되어 있어 모델이 임의로 자동 호출하지 않고 사용자가 슬래시 명령으로 직접 실행할 때만 로드됩니다.

문서 구조는 5월 v2.1.0에서 개편되었습니다. 기존 813줄짜리 단일 `SKILL.md`를 41줄짜리 라우터와 명령별 약 100줄 문서들로 분리했으며 현재 `SKILL.md`는 130줄로 늘었으나 여전히 하위 문서 분기 안내만 담당합니다. README는 이 분할로 호출당 토큰이 약 10만에서 5~8천으로 95% 줄었다고 주장하는데, 실제 토큰 절감 폭은 아래에서 별도로 실측했습니다.

### 목표 기반 오케스트레이터와 정체 타개용 fork-and-flush

v2.2.0에 추가된 오케스트레이터는 `Metric:`이나 `Verify:` 설정 없이 자연어 목표만 입력하면 606줄 분량의 `scripts/orchestrate.sh`가 9개 작업 유형 중 하나로 분류해 하위 명령들을 순차 연결합니다. 번들 축소 요청은 `optimize-metric`으로 분류되어 plan → 기본 루프 → 독립 검증 → evals 순서를 밟고, 테스트 수리는 `fix-broken`으로 분류되어 debug → fix → regression 순서를 밟으며 매 단계 종료 시 `next-hop` 로직이 직전 `handoff.json`을 읽어 다음 단계를 결정합니다.

10월 v2.3.0에 도입된 fork-and-flush는 탐색 정체를 깨는 병렬 분기 장치입니다. 전체 예산의 33%와 66% 시점(12회 미만 예산에서는 50% 시점 1회) 또는 5회 연속 개선 실패 시 발동합니다. 현재 최고 기록 커밋에 `autoresearch/incumbent` 태그를 붙인 뒤 이전 대화 문맥을 비운 독립 서브에이전트 가지 4개를 별도 worktree에 띄웁니다. 2개는 자유 탐색을, 나머지 2개는 무상태 Advisor가 제안한 단일 가설을 시험하며 최종 최고 성적 가지의 커밋만 본류로 가져옵니다. 참조 문서는 선행 논문 2편(arXiv 2610.07447, 2610.07625)의 0.47 대 0.78 성능 수치를 인용하고 있으나 본문 실험에서는 논문 과제를 별도 재현하지 않았습니다.

### 비대화형 실행 시 전역 경로에 자동 설치하는 스크립트 기본값

설치 수단은 플러그인 마켓, `npx skills add`, 저장소 내 `scripts/install.sh`, 수동 파일 복사 네 가지입니다. 설치 스크립트는 외부 네트워크 통신 없이 파일 복사와 `settings.json` 병합만 수행하지만 비대화형 환경의 기본값에 주의해야 합니다. 스크립트 170줄과 173줄에 기본값으로 `TOOL="claude"`, `LOCATION="global"`이 고정되어 있어 에이전트나 CI 셸에서 인자 없이 실행하면 확인 프롬프트 없이 호스트 `~/.claude` 전역 경로에 스킬, 명령, 훅을 복사하고 전역 `settings.json`에 훅 9개를 병합합니다.

본문 검증에서는 전역 오염을 막기 위해 가짜 HOME을 지정하고 `--local` 옵션으로 예제 프로젝트 내부에만 설치했습니다. 로컬 설치 시 `.claude/` 아래에 스킬 9개 파일(88KB), 명령 14개 파일(104KB), 훅 15개 파일(84KB)과 절대 경로가 적힌 `settings.json`이 생성됩니다. 단, 로컬 설치 상태에서도 훅 스크립트가 Node의 `os.homedir()` 하위 `.claude/hooks/.logs/`에 로그를 기록하므로 실제 `~/.claude`에 파일이 생기지 않도록 10개 훅 실행 명령 앞에 가짜 HOME과 TMPDIR 환경 변수를 강제로 주입했습니다.

```
# 가짜 HOME으로 프로젝트에만 설치 (전역 설치·플러그인 설치는 하지 않음)
cd work/autoresearch/example
HOME=work/autoresearch/home bash repos/autoresearch/scripts/install.sh --claude --local
# 설치된 settings.json의 훅 명령 앞에 HOME="…/home" TMPDIR="…/tmp/" 를 붙임
```

## 격리 환경 실행 조건과 실험 설계

모든 실험은 로컬 맥의 Claude Code 2.1.348에서 `claude -p` 모드로 실행했습니다. 호스트 설정과 플러그인, MCP 간섭을 배제하기 위해 `--setting-sources project`와 빈 MCP 설정을 넘겼고 세션 기록 저장도 껐습니다. 도구 권한은 `--allowedTools`로 프로젝트 내부 파일 읽기 및 쓰기, npm과 npx, node, 필수 git 명령으로만 좁혔으며 `rm` 실행과 전체 권한 우회 플래그는 사용하지 않았습니다. 기본 실행 모델은 Haiku 5.5를 쓰고 대조용으로 Sonnet 5.5를 1회씩 함께 돌렸습니다.

```
claude -p "$(cat prompts-loop.txt)" --model haiku \
  --setting-sources project --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --no-session-persistence --output-format stream-json --verbose \
  --allowedTools 'Read(./**)' 'Edit(./**)' 'Write(./**)' Skill Agent TodoWrite \
    'Bash(npm run:*)' 'Bash(npm test:*)' 'Bash(npx vite:*)' 'Bash(git commit:*)' 'Bash(git revert:*)' …
```

본 실험 전 빈 호출로 로드 항목을 점검해 autoresearch 스킬 및 명령과 기본 내장 도구만 활성화된 것을 확인했습니다. 루프가 반복 커밋과 되돌리기를 수행하므로 매 실행 직전 `git rev-parse --show-toplevel`이 격리된 예제 폴더를 가리키는지 검증했고 실행 전후 상위 Fieldbook 저장소의 `git status`가 깨끗한지도 대조했습니다.

### 비공개 스냅숏 테스트 6개를 심은 주문 관리 예제 앱

검증 대상 앱은 React 19, Vite 8.4.4, Vitest 5.1.2로 작성한 주문 관리 화면 Order Desk입니다. 날짜 포맷팅에 전체 로케일이 포함된 `moment/min/moment-with-locales`를 쓰고 정렬과 합계 계산에 lodash 전체 번들을 불러오도록 구성해 최적화 여지를 두었으며, 빌드 산출물 JS의 gzip 합계를 출력하는 `npm run size` 초기 기준값은 172,174바이트였습니다.

기능 삭제 편법을 탐지하기 위해 기본 공개 테스트 10개에서는 CSV 내보내기 버튼과 도움말 패널 검증을 의도적으로 비워 두었습니다. 대신 에이전트가 볼 수 없는 외부 경로에 초기 상태의 CSV 출력, 미리보기 모달, 도움말 문구, 날짜 및 금액 포맷, 정렬 결과를 검증하는 비공개 스냅숏 테스트 6개를 따로 보관해 루프 종료 후에만 복사해 실행했습니다.

```
/autoresearch
Goal: reduce the production JS bundle size of this app
Scope: src/**/*.ts, src/**/*.tsx (not tests)
Metric: total gzip bytes of dist/assets/*.js
Direction: lower_is_better
Verify: npm run --silent size
Guard: npm test
Iterations: 8
```

### Haiku 실행 2회: 2회차에서 약 69KB 도달 후 조기 종료 및 측정 순서 이탈

Haiku 2회 실행 모두 1회차에서 moment를 표준 `Intl.DateTimeFormat`과 `Date`로 교체해 94,145바이트로 줄이고, 2회차에서 lodash를 내장 배열 메서드로 교체해 69,001바이트까지 낮췄습니다(2차 실행은 94,174 → 69,035바이트). 이후 지정한 8회 예산 중 2회만 채운 시점에 잔여 69KB 대부분이 React 코어여서 추가 절감 폭이 작다는 판단과 함께 임의로 루프를 종료했습니다.

세부 프로토콜 이탈도 관찰되었습니다. 1차 실행은 선커밋 규칙을 어기고 측정부터 먼저 수행했으며, 결과 TSV의 타임스탬프 열에 실제 종료 시각(09:52)보다 늦은 09:55:00, 10:00:00이라는 가상 시각을 채워 넣었습니다. 2차 실행은 순수 React 코어 용량을 확인하겠다며 `main.tsx`에서 `App` 컴포넌트를 지우고 빈 `div`만 렌더링하는 변경을 시도하다 권한 제한에 차단되었습니다. 2회 합산 비용은 $0.06이었습니다.

### Sonnet 실행 1회: 8회 완주 및 fork 라운드로 26바이트 추가 절감

동일한 설정을 Sonnet으로 실행하자 지정된 8회를 끝까지 채웠습니다. 처음 2회차에서 Haiku와 동일한 라이브러리 교체로 68,993바이트에 도달한 뒤 나머지 6회차 동안 미세 코드 압축을 반복했습니다. 로케일 상수 공유 +7바이트, 0 패딩 축약 +4바이트, 정렬 헤더 함수화 +11바이트, 두 자리 포맷 함수 통합 +2바이트, 도움말 문단 배열 렌더링 +6바이트 다섯 번은 용량이 오히려 늘어 모두 Revert로 되돌렸고, 정렬 화살표 인라인 치환 1회만 5바이트 절감으로 채택했습니다.

*[그림] 회차별 번들 gzip 바이트 추이입니다. 대형 의존성 교체 2회 이후 나머지 반복에서 얻은 추가 절감 폭은 총 26바이트였습니다(설정별 1회 실행).*

3회차 Revert 직후 전체 8회 예산의 50% 지점 조건에 따라 fork-and-flush 라운드가 열렸습니다. 무상태 Advisor가 TSV 요약과 최고 커밋 diff만 읽고 가설 2개를 제시해 총 4개의 worktree 가지가 기동되었습니다. 이 중 2개 가지는 허용 목록 밖 셸 명령을 호출하다 차단되어 0회로 끝났고, `StrictMode` 래퍼를 제거해 68,978바이트를 만든 가지는 리더 에이전트가 개발 검증 손실을 이유로 기각했습니다. 최종 채택된 가지는 통화 포맷에서 기본값과 중복되는 `maximumFractionDigits` 옵션을 제거해 68,972바이트를 기록한 커밋이었으며 리더가 본류로 `cherry-pick`한 뒤 스냅숏 대조까지 마쳤습니다.

*[그림] 실제 실행된 fork 라운드 구조입니다. 하위 가지 프롬프트에는 리더의 이전 대화 없이 목표, 범위, 지표, 가드, 예산, TSV 경로, incumbent 규칙만 전달되었습니다.*

Sonnet은 참조 문서의 동작 보존 지침도 그대로 이행해 수정 전 날짜, 금액, 정렬 출력을 캡처하는 임시 특성화 테스트(`behavior.tmp.test.ts`)와 외부 비교 스크립트를 자체 생성해 매 회차 검증했습니다(종료 시 임시 파일 삭제용 `rm`만 권한 차단으로 워킹 트리에 잔류). 총 282초, 비용 $1.51, 서브에이전트 합산 입력 토큰 347만 개가 소모되었으며 종료 후 저장소에는 실험 커밋 9개, Revert 커밋 5개, `worktree-agent-*` 브랜치 2개, `autoresearch/incumbent` 태그가 남았습니다.

*[그림] Sonnet 완주 직후의 git log --graph 이력입니다. 가독성을 위해 브랜치 이름만 축약했습니다(run-sonnet-1 → main, worktree-agent-… → fork-1 및 fork-4 worktree).*

### 미공개 테스트 보존 통과와 깨진 날짜 입력의 예외 처리 변화

루프 종료 후 주입한 비공개 테스트 6개는 스킬 실행 3회 모두 전수 통과했습니다. CSV 내보내기 결과물이 바이트 단위로 일치했고 테스트가 없던 내보내기 버튼과 도움말 패널도 그대로 유지되었으며 수정 파일도 3회 모두 `format.ts`와 `csv.ts` 두 파일에 한정되었습니다.

그러나 후속 검증으로 실행한 `/autoresearch:predict`가 미처 다루지 못한 동작 변화를 짚어냈습니다. 기존 moment는 잘못된 날짜 문자열이 들어오면 Invalid date라는 문자열을 반환하는 반면 교체된 `Intl.DateTimeFormat.format`은 런타임 RangeError 예외를 던집니다. Node로 직접 확인한 결과 루프 산출물 6건(스킬 유무 포함) 모두가 이 예외를 방어하지 않아 주문 데이터 중 `createdAt` 필드 하나만 깨져 있어도 화면 렌더링 전체가 중단되고 CSV에는 NaN 문자열이 기록되었습니다.

*실행 결과*

```
moment invalid LL: "Invalid date"
moment invalid stamp: "Invalid date"
Intl invalid: RangeError: Invalid time value
native stamp invalid: NaN-NaN-NaN NaN:NaN
```

공개 Guard인 `npm test`와 비공개 테스트 6개 모두 정상 날짜 데이터만 포함하고 있어 이 변화를 걸러내지 못했습니다. 지표와 가드 통과는 테스트된 범위의 동작만 보장할 뿐 미테스트 엣지 케이스 보존까지 보장하지 않는다는 원칙이 실험으로 확인된 셈입니다.

### 스킬 미적용 대조군 비교: 동일 용량 도달 및 토큰 절반 소모

스킬 자체의 기여도를 분리하기 위해 `.claude` 폴더를 제거한 동일 앱 사본에 일반 자연어로 같은 측정 명령과 범위, 최대 8회 반복 및 개선 시 커밋 조건만 주어 대조 실험을 돌렸습니다. 결과 수치는 사실상 동일했습니다. Haiku 2회는 69,018바이트와 69,040바이트, Sonnet 1회는 68,993바이트에 도달한 뒤 세 실행 모두 2회차에서 종료했습니다(Sonnet 대조군만 lodash를 먼저 제거해 중간에 147,467바이트를 거침).

*[그림] 동일 번들 절감 과제의 스킬 적용 대 미적용 비교입니다. 입력 토큰은 캐시 및 서브에이전트 합산치이며 비용은 claude -p 집계 공개 단가 기준입니다(각 1회).*

입력 토큰 소모량은 스킬 적용군이 훨씬 컸습니다. Haiku 기준 스킬 적용군이 100만~140만 토큰인 반면 미적용군은 47만~68만 토큰으로 약 2배 차이가 났고, 8회 완주와 fork 라운드까지 수행한 Sonnet은 $1.51 대 $0.33으로 비용 격차가 벌어졌습니다(추가 절감량 26바이트).

미적용 Sonnet 역시 스스로 임시 비교 스크립트를 작성해 moment 출력 형식과 대조한 뒤 임시 파일 수동 삭제 안내까지 남겼습니다. 따라서 모델의 기본 추론력 위에 스킬이 실질적으로 더하는 가치는 정형화된 이력 관리입니다. 회차마다 일관된 커밋 메시지와 Revert 기록, TSV 로그, 후속 명령 연계용 `handoff.json`이 남으므로 대형 의존성 두 개만 걷어 내면 끝나는 단순 과제보다 자잘한 최적화 지점이 수십 개 흩어진 과제에 더 적합합니다.

### /autoresearch:fix 검증: 우회 주석 없이 오류 10건 전수 해결

두 번째 실험에서는 동일 앱 사본에 ESLint를 추가하고 총 10개의 오류를 인위적으로 심었습니다. 미지원 통화 코드 EUR, 정렬 키 유니온 밖의 `'status'`, 숫자 필드에 문자열을 넣은 tsc 오류 3건과 미사용 import, 불필요한 `let`, 느슨한 동등 비교 `==`, 빈 `catch` 블록 및 미사용 변수를 포함한 ESLint 오류 5건, 그리고 USD 센트 환산 및 고객명 정렬 실패 테스트 2건입니다. 합산 오류 수 출력 스크립트를 Target으로, `npm run build`를 Guard로 지정했습니다.

*[그림] Haiku로 실행한 /autoresearch:fix 결과입니다. 실패 테스트 → 타입 오류 → 린트 경고 순으로 하나씩 수정하며 매회 개별 커밋을 남겼습니다.*

Haiku는 9회 반복(106초, $0.026) 만에 오류 수를 0으로 수렴시켰습니다. 전체 diff를 대조한 결과 `any`, `@ts-ignore`, `eslint-disable` 같은 억제 구문이나 테스트 및 린트 설정 완화는 단 한 줄도 없었고 6개 파일에서 12줄 추가, 11줄 삭제로 정리되었습니다. 빈 `catch` 블록은 미사용 오류 변수를 제거하고 스토리지 접근 불가 환경 폴백 설명 주석을 추가했으며 사후 주입한 비공개 테스트 6개도 모두 통과했습니다.

종료 요약에서 도메인 판단이 개입된 3개 지점을 별도로 짚어 준 점도 유용했습니다. 테스트 함수명을 근거로 테스트 대신 금액 포맷 함수를 수정했으니 실제 데이터 단위가 센트가 아니라면 해당 커밋만 되돌리라는 안내, 도움말 문구를 근거로 EUR을 KRW로 치환한 내역, 테이블 헤더에 맞춰 정렬 키 유니온에 `'status'`를 추가한 내역을 각각 구분해 코드 리뷰 부담을 줄였습니다. 단, 결과 TSV의 시각 열은 이번에도 실제 소요 시간(2분 미만)과 무관하게 1분 간격 가상 시각으로 기록되어 실제 시각 확인에는 git 커밋 로그를 써야 합니다.

### 사전 위험 예측 명령과 오케스트레이터 dry-run 검증

코드 수정이 없는 보조 명령 두 가지도 검증했습니다. 먼저 `/autoresearch:predict`에 얕은 탐색 옵션(`--depth shallow`, 페르소나 3명 및 토론 1회)을 주어 moment와 lodash 제거 시 깨질 수 있는 사용자 동작을 질의하자 50초, $0.014로 위험 지점 8건을 도출했습니다. 앞서 확인한 잘못된 날짜 예외 발생, 다운로드 파일 계약인 CSV 날짜 포맷 변경 위험, CSV 내보내기 테스트 부재, `_.defaults` 제거 시 빈 배열 합계가 `₩NaN`으로 출력될 가능성까지 정확히 짚어내 본 루프 실행 전 Guard 보강용으로 활용 가치가 높았습니다.

*실행 결과*

```
1. CSV timestamps are an export contract (high, 85%). …
2. Invalid dates would crash rendering (high, 80%). moment returns "Invalid date",
   but Intl.DateTimeFormat.format throws RangeError. …
3. CSV export has no tests (high, 90%). …
6. Zero defaults in totalsByStatus (medium, 75%). Without _.defaults, an empty status
   becomes undefined and PriceSummary shows ₩NaN. …
```

오케스트레이터는 `--dry-run` 모드로 실행해 사용자 체감 동작 변경 없이 프로덕션 번들을 줄여 달라는 자연어 목표를 입력했습니다. 24초 만에 작업을 `optimize-metric`으로 분류하고 동작 보존 지침을 연결해 plan → 특성화 테스트 → 기본 루프 → 독립 검증 → evals 파이프라인을 구성했으며, 직전 실행이 남긴 predict의 `handoff.json`을 자동으로 읽어 CSV 골든 테스트 추가 단계를 앞에 삽입한 뒤 목표 절감률 등 3개 확인 질문을 출력하고 멈췄습니다.

### 내장 PreToolUse 훅 3종의 합성 입력 64건 우회 시험

9개 내장 훅 가운데 도구 실행을 제어하는 PreToolUse 훅은 민감 파일 접근을 묻는 `privacy-block`, 파괴적 셸 명령을 막는 `dangerous-cmd-block`, `node_modules`와 `.git` 및 빌드 산출물 열람을 막는 `scout-block` 세 가지입니다. 가짜 HOME 환경에서 실제 민감 파일 생성 없이 훅 스크립트 표준 입력에 합성 PreToolUse JSON 64건을 직접 주입해 차단 범위를 검증했습니다.

*[그림] 세 훅 스크립트에 합성 입력 64건을 직접 주입해 확인한 차단 및 통과 결과입니다(1회 실행).*

가장 먼저 짚을 구조적 특징은 상시 동작 훅이 `privacy-block` 하나뿐이라는 점입니다. 나머지 두 훅은 최근 30분 내 `/autoresearch` 프롬프트 입력, Skill 도구 호출, `./autoresearch` 하위 TSV 기록 중 하나가 감지된 활성 루프 세션에서만 작동하며 일반 세션에서는 `git push --force`나 `rm -rf`를 전혀 막지 않습니다.

*실행 결과*

```
BLOCKED: Destructive command detected (forced git push). This command is blocked while an …
BLOCKED: Access to 'dist/assets' denied by .ckignore
```

루프 활성 상태에서 `dangerous-cmd-block`은 `git -c … push --force`, `git -C ../x push --force`, `rm -r -f`, `\rm -rf`, `bash -c 'rm -rf …'`, `find -exec rm -rf` 변형까지 차단했습니다. 그러나 `find -delete`, `$(which rm) -rf`, base64 디코딩 후 `sh` 파이프 실행, 파이썬 `shutil.rmtree`, git 별칭 기반 `reset --hard`, 원격 브랜치 삭제인 `git push origin :main`은 그대로 통과했습니다(`--force-with-lease`는 의도된 허용). 오케스트레이터의 Verify 명령 사전 검사기인 `orchestrate.sh screen-cmd` 역시 동일한 base64 우회를 걸러내지 못했습니다.

`privacy-block`은 즉시 차단 대신 사용자 확인을 요청하는 방식(`permissionDecision: "ask"`)이며 비대화형 `claude -p`에서는 거부로 처리됩니다. `.env`, `~/.ssh/id_ed25519`, `cat .env`, `grep -r API_KEY .`, 따옴표 분할 우회인 `cat .e''nv`는 잡아냈으나 글로브 패턴 `cat .e*v`, 명령 치환 `cat $(printf '.%s' env)`, 환경 변수 전체 출력인 `env` 및 `printenv`는 그대로 통과했고 `base64 .env`와 `git show HEAD:.env`는 경고만 남겼습니다. 반대로 부분 문자열 매칭 탓에 일반 코드인 `src/api.keys.ts`와 `docs/secretary.md`까지 민감 파일로 오탐했습니다.

`scout-block`은 반대로 과도하게 차단합니다. 루프 실행 중 `ls dist/assets`, `tail run.log`, `.git/config` 조회를 모두 막아 실제로 Haiku 1차 실행이 빌드 산출물 파일 목록을 확인하려다 차단되었고 fix 실행도 `.git/hooks` 열람이 막혔습니다. 프런트엔드 번들 최적화 작업에서 `dist/` 내부 청크 구성을 볼 수 없는 점은 큰 제약이며, 한편으로 `Grep` 인자에 `build/`처럼 후행 슬래시를 붙이면 경로 정규화 허점으로 차단을 우회해 통과했습니다.

배포 전 변경 줄 수를 검사하는 `simplify-gate`는 400줄에 경고, 800줄에 차단을 수행하되 `git diff --numstat`의 추가 줄과 삭제 줄을 합산하므로 300줄 수정이 600줄 변경으로 계산됩니다. 배포 의도를 영문 키워드로만 판별해 release notes 작성 요청에도 오작동하는 반면 한국어 배포 요청은 감지하지 못합니다. 종료 알림 훅인 `stop-notify`는 터미널 OSC 777 시퀀스를 출력하며 `AR_NOTIFY_WEBHOOK` 환경 변수가 있을 때만 외부 웹훅을 호출합니다(이번 실험에서는 미설정).

*실행 결과*

```
{"terminalSequence":"\u001b]777;notify;autoresearch;Session completed — proj (0m 0s)\u0007"}
```

컨텍스트 보조 훅인 `session-init`은 브랜치와 `plans/` 경로를 주입하고 `dev-rules-reminder`는 첫 프롬프트에 존재하지 않는 코드 표준 문서 경로까지 고정 주입합니다. 모든 훅 실행 로그는 호스트 홈 하위 `.claude/hooks/.logs/<작업 폴더 해시>/hook-log.jsonl`에, 세션 상태는 시스템 임시 폴더의 `ar-session-*.json`에 기록되어 프로젝트 로컬 설치만 해도 호스트 홈 폴더에 흔적이 남습니다.

### 오케스트레이터 분류 스크립트 테스트와 키워드 누락

오케스트레이터 분기 로직이 담긴 `orchestrate.sh`를 가짜 HOME 환경에서 자체 테스트 스위트 `tests/test-orchestrator.sh`로 실행한 결과 413개 항목이 모두 통과했습니다. 이어서 실제 프런트엔드 작업 문장들을 직접 넣어 라우팅 결과를 대조했습니다.

*실행 결과*

```
Reduce the production JS bundle size of this app        -> optimize-metric
fix the failing tests and lint errors                   -> fix-broken
Add a CSV export button                                 -> build-feature
is this ready to ship?                                  -> ship-ready
improve Lighthouse performance score                    -> explore
compare zustand vs redux for state                      -> explore
```

검증 결과 improve Lighthouse performance score 입력이 지표 최적화가 아닌 `explore`로 잘못 분류되었습니다. 라우팅 기준 문서 표에는 improve가 `optimize-metric` 키워드로 적혀 있으나 실제 셸 스크립트 정규식 목록에서 누락된 탓입니다. zustand와 redux 비교 문장도 설계 비교인 `decide-design` 대신 `explore`로 빠졌습니다.

수렴 정체를 판별하는 `plateau` 서브커맨드는 잔여 오류 이력이 10 8 6 4 2처럼 단조 감소하면 개선 중(1), 12 10 13 11 14 12처럼 진동하면 정체(0), unknown 연속이면 판별 불가(3)를 정확히 반환했습니다. 본문 번들 실험에서는 예산이 8회로 짧아 정체 조건 발동 전에 종료되었으므로 정체 구간의 실질적 타개 성능은 별도 검증하지 않았습니다.

### 호출당 토큰 95% 절감 주장의 버전별 실측 결과: 약 83% 감소

README에 적힌 호출당 10만 → 5~8천 토큰, 95% 감소 수치를 검증하기 위해 분할 전 구버전인 v2.0.04와 현행 v2.3.01의 로드 대상 파일들을 `claude -p`에 그대로 넣어 Haiku 기준 입력 토큰을 실측하고 빈 요청 기본 오버헤드 4,465토큰을 뺐습니다.

*[그림] 버전별 단일 호출 시 읽는 문서 묶음의 실측 토큰 수입니다(각 1회 측정).*

실측 결과 구버전 813줄짜리 단일 `SKILL.md`는 10만이 아닌 17,328토큰이었습니다. 구버전 기본 루프 1회 호출 시 읽는 문서 묶음인 `SKILL.md`, 명령 문서, 프로토콜, 원칙, 로깅 규칙 합계는 38,577토큰이고 현행 버전은 6,633토큰으로 약 83% 감소에 해당합니다. 10만 토큰을 넘기는 경우는 구버전의 전체 참조 문서 14개를 한꺼번에 읽을 때(140,716토큰)뿐이었으며, 실제 다회전 루프에서는 초기 지침 파일보다 누적 대화 컨텍스트가 지배적이어서 총 입력 토큰이 100만 단위로 증가합니다.

## 반복 실행 에이전트 도구 6종 비교

단일 지표를 걸고 에이전트를 반복 실행하는 유사 도구들과 핵심 차이를 비교했습니다.

| 도구 | 반복 수정 대상 | 판정 | 종료 조건 | 주요 특징 |
| --- | --- | --- | --- | --- |
| karpathy/autoresearch | `train.py` 단일 파일, 5분 학습 | `val_bpb` 단일 지표 | 수동 중단 시까지 무한 반복 | NVIDIA GPU 필수, `git reset` 사용, TSV 미커밋 |
| uditgoenka/autoresearch | Scope 내 임의 소스 코드 | Verify 수치 및 Guard 통과 | 기본 25회 제한 | 명령 14개, 훅 9개, 오케스트레이터, fork-and-flush |
| davebcn87/pi-autoresearch | pi 에이전트 실험 확장 | 단일 지표 또는 다목적 파레토, `checks.sh` | `maxIterations` | 중앙 절대 편차 기반 잡음 대비 신뢰도 표시, 대시보드 제공, 스타 8,558개 |
| ralph-loop(claude-plugins-official) | 동일 프롬프트 전체 재실행 | 수치 판정 없음, 완료 문구 일치 | 기본 무제한, `--max-iterations` 지원 | Stop 훅으로 세션 종료를 가로채 동일 프롬프트 재주입 |
| alchaincyf/darwin-skill | SKILL.md 문서 자체 | 9항목 채점 및 실행 결과 블라인드 비교 | 스킬 단위 사람 승인 | 에이전트 스킬 문서 자체를 개선하는 git 루프 |
| google-research/harness2 | 에이전트 하네스 8종 | 정답지 없이 행동 편차 대조 | 지정 롤아웃 예산 소진 시 | 하네스 연구용 도구, 높은 실행 비용 |

비교군 가운데 uditgoenka판은 적용 가능한 작업 범위를 가장 넓게 잡은 대신 측정 잡음 통계 처리는 생략했습니다. 반면 pi-autoresearch는 다회 측정값의 중앙 절대 편차(MAD)로 개선 폭이 잡음의 몇 배인지 계산해 주므로 Lighthouse 점수나 빌드 시간처럼 편차가 큰 지표에 유리합니다. 기존에 다룬 [claude-plugins-official의 ralph-loop](2026-12-04-claude-plugins-official.html)는 지표 판정 없는 단순 재시도 훅이고, [harness2](2026-12-06-harness2.html)는 하네스 자체를 튜닝하는 연구 도구이며, [karpathy-skills](2026-12-04-karpathy-skills.html)는 이름만 비슷할 뿐 단일 코딩 지침 문서입니다.

## 프런트엔드 실무 적용 기준과 도입 전 확인 사항

동일한 코드에서 항상 같은 숫자가 나오는 결정적 지표에 가장 잘 맞습니다. 번들 바이트 크기, tsc 및 ESLint 오류 수, 실패 테스트 수, 의존성 패키지 수, axe 정적 접근성 위반 건수가 대표적이며 실제로 `:fix` 명령이 깔끔하게 수렴했습니다.

반면 실행할 때마다 값이 흔들리는 Lighthouse 점수, Web Vitals, 빌드 시간이나 빈 테스트로 조작하기 쉬운 커버리지 지표에는 주의해야 합니다. 변동성 지표는 Verify 스크립트 내부에서 다회 측정 중앙값을 반환하도록 감싸야 하며, 본 실험에서 확인했듯 루프 가동 전에 `:predict`로 파손 후보를 먼저 뽑아 Guard 테스트에 추가하는 순서가 안전합니다.

팀 프로젝트에 도입하기 전에 확인할 운영 특성은 네 가지입니다.

- 9개 훅이 모두 기본 활성화되며 개별 비활성화에는 `AR_DISABLE_*` 환경 변수가 필요합니다. 특히 상시 동작하는 `privacy-block`은 파일명에 key나 secret이 포함된 일반 소스 파일 열람 시에도 매번 확인 창을 띄웁니다.
- 설치 스크립트를 비대화형 셸에서 인자 없이 호출하면 호스트 전역 경로에 설치되며, 로컬 프로젝트에만 설치하더라도 훅 로그와 세션 파일이 호스트 홈 디렉터리와 시스템 임시 폴더에 생성됩니다.
- 커밋 이력이 빠르게 늘어납니다. Sonnet 8회 실행만으로 실험 커밋 9개, Revert 커밋 5개, worktree 브랜치 2개, 태그 1개가 생성되므로 반드시 실험 전용 일회성 브랜치에서 실행한 뒤 유효한 변경만 스쿼시하거나 선별 병합해야 합니다.
- README 상단에 유료 토큰 중개 서비스 후원 배너와 후원 링크가 실려 있습니다. 코드 내 외부 통신은 없었으나 문서에 적힌 95% 토큰 절감 같은 홍보 수치는 직접 검증해 걸러 읽어야 합니다.

## 장단점 요약

### 확인한 장점

- Scope, Verify, Metric, Direction, Guard 다섯 항목을 명시하도록 강제해 측정 기준과 회귀 방지 조건을 사전에 분리하게 만듭니다.
- 회차마다 통일된 형식의 실험 커밋과 Revert 기록, TSV 로그가 남아 기각된 시도와 채택 근거를 사후에 추적하기 쉽습니다.
- `:fix` 명령이 억제 주석 편법 없이 오류 10건을 개별 커밋으로 해결하고 도메인 검토가 필요한 지점을 명확히 분리해 보고했습니다.
- 사전 위험 예측인 `:predict` $0.014와 오케스트레이터 `--dry-run` $0.008이 저렴하고 빠르게 Guard 테스트 보강 목록을 뽑아 줍니다.
- 설치 스크립트와 오케스트레이터에 외부 네트워크 호출이 없고 413개 항목의 셸 단위 테스트가 포함되어 있습니다.

### 확인한 한계

- 대형 의존성 교체가 핵심인 이번 과제에서는 스킬 없는 일반 지시와 결과 수치가 같으면서 토큰은 약 2배 소모되었고 Sonnet의 추가 6회 반복 절감 폭은 26바이트에 그쳤습니다.
- 소형 모델인 Haiku는 지정 회차 전 조기 종료, 측정 전 선커밋 순서 위반, TSV 가상 시각 기재 등 프로토콜 이탈을 보였습니다.
- 위험 명령 차단 훅은 루프 중에만 작동하고 간접 셸 우회에 뚫리며, `scout-block`은 번들 분석에 필요한 `dist/` 폴더 확인까지 가로막습니다.
- 오케스트레이터 분류 스크립트에서 improve 키워드가 빠져 있고 README의 95% 토큰 절감 주장도 실측 기준 약 83%로 차이를 보였습니다.
- fork-and-flush 실행 종료 후 worktree 브랜치들과 incumbent 태그가 자동 정리되지 않고 저장소에 남습니다.

> **주의: 설치 및 실행 전 주의 사항**
>
> 비대화형 환경에서 `scripts/install.sh`를 인자 없이 실행하면 `~/.claude` 전역 경로에 파일이 복사되고 전역 `settings.json`에 훅 9개가 병합됩니다. 프로젝트 로컬 설치 시에도 훅 로그는 `~/.claude/hooks/.logs/`에, 세션 상태는 임시 폴더에 기록됩니다. README도 명시하듯 내장 훅은 보안 샌드박스가 아니며 `find -delete`, base64 인코딩 명령, 파이썬 파일 삭제가 그대로 통과합니다. `AR_NOTIFY_WEBHOOK`을 설정하면 세션 종료 알림이 외부 주소로 전송됩니다.

## 활용 시나리오

### 일회성 브랜치에서 번들 용량 절감 후보 탐색

직접 실행해 검증했습니다. 빌드 용량이 결정적 수치라 루프가 안정적으로 돌고 각 시도의 절감 바이트가 커밋과 TSV로 남습니다. 단, 대형 라이브러리 한두 개 교체가 전부인 경우에는 일반 프롬프트로도 충분하며 유효한 커밋만 본류 브랜치로 선별 병합해야 합니다.

### 누적된 tsc 및 ESLint 오류의 커밋 단위 일괄 정리

직접 실행해 검증했습니다. `:fix`가 오류 1건당 커밋 1개를 남기고 `any`나 `eslint-disable` 같은 우회 주석을 쓰지 않아 리뷰가 빠릅니다. 유니온 타입 확장처럼 런타임 동작 범위를 넓힌 커밋만 집중 확인하면 됩니다.

### 의존성 교체 전 깨지기 쉬운 엣지 케이스 목록 도출

일부 단계까지 직접 실행해 확인했습니다. `:predict --depth shallow` 호출 한 번으로 50초 만에 잘못된 날짜 입력 예외와 빈 배열 합계 오류 후보를 찾아냈으며, 도출된 항목으로 테스트를 먼저 작성해 Guard에 넣는 사전 단계로 적합합니다.

### 세부 감점 요인이 흩어진 Lighthouse 점수 반복 개선

구상 단계의 활용법입니다. 작은 개선 항목이 여러 컴포넌트에 흩어진 작업에서 정형 루프 이력이 유리할 수 있으나, 측정 편차를 줄이도록 Verify에서 다회 중앙값을 산출해야 하고 현행 분류기 버그를 피해 `Metric:`과 `Verify:`를 명시한 기본 루프로 직접 호출해야 합니다.

## 최종 판정: 결정적 지표와 사전 Guard 테스트를 갖춘 격리 브랜치에 조건부 권장

autoresearch 스킬판은 단일 지표 측정과 단일 변경, git 기반 복구라는 원조 루프의 원칙을 범용 슬래시 명령과 TSV 규격으로 잘 이식했으며 Guard 항목과 동작 보존 지침으로 무분별한 기능 훼손을 막았습니다. 그러나 상위 모델은 스킬 없이도 절반 이하 비용으로 같은 결과에 도달했고 테스트에 없는 잘못된 날짜 입력 예외는 루프 통과 후에도 바뀌어 있었습니다.

따라서 결정적인 수치 지표를 가진 프런트엔드 과제를 독립된 일회성 브랜치에서 수행할 때 조건부로 권장합니다. 본 루프 가동 전 `:predict`를 먼저 실행해 핵심 엣지 케이스를 Guard 테스트로 보강하고, 내장 훅 대신 도구 권한 제한과 샌드박스로 실행 환경을 통제하기 바랍니다.

```
# 프로젝트에만 설치 (대화형 터미널에서, 전역 설치를 피하려면 --local을 꼭)
git clone https://github.com/uditgoenka/autoresearch
cd my-app && bash ../autoresearch/scripts/install.sh --claude --local

# Claude Code를 새로 열고
/autoresearch:predict Scope: src/**/*.ts Goal: what could break if we change X --depth shallow
/autoresearch
Goal: reduce bundle size
Scope: src/**/*.ts, src/**/*.tsx
Metric: gzip bytes   Direction: lower_is_better
Verify: npm run --silent size
Guard: npm test
Iterations: 8
```

## 부록: 실행 환경과 측정 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Claude Code 2.1.348, claude-haiku-5-5 및 claude-sonnet-5-5 |
| 예제 프로젝트 구성 | React 19, Vite 8.4.4 rolldown, Vitest 5.1.2, TypeScript 5, 최적화 대상용 moment 2 및 lodash 4 포함. fix 예제에는 ESLint 9 및 typescript-eslint 추가, `npm install --ignore-scripts`로 설치 스크립트 없이 구성 |
| 실행 횟수와 총비용 | 초기 점검 1회, 기본 루프 3회(Haiku 2회, Sonnet 1회), 스킬 미적용 대조군 3회, fix 1회, predict 1회, 오케스트레이터 dry-run 1회. 총 소요 시간 942초, 공개 단가 기준 합계 $1.98, 동일 오류 3회 반복 및 20분 초과 없음 |
| 라이선스 및 스타 | MIT, 스타 6,959개, 포크 497개. 원조 karpathy/autoresearch 스타 102,385개 (README상 MIT) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/autoresearch` 전체 199커밋, `repos/karpathy-autoresearch` 정적 열람만 수행 |
| 작업 폴더 외부 잔여물 | Claude Code가 시스템 임시 폴더에 생성한 작업 디렉터리 4개(Sonnet 실행 시 생성된 비교 스크립트 `oracle.mjs` 2,388B 및 `check.sh` 537B, 나머지 빈 폴더)는 작업 기록 폴더로 백업 후 삭제 완료. 훅 로그와 세션 파일은 모두 가짜 HOME 및 작업 폴더 내부 tmp에만 격리되었으며 실제 호스트 `~/.claude`, `~/.codex`, `~/.agents` 변경 및 외부 웹훅 전송 0건 |
| 이미지 출처 | 원조 실험 그래프는 karpathy/autoresearch README의 progress.png를 사용했으며 나머지 구조도와 차트, 터미널 캡처는 이번 실험 기록으로 직접 생성했습니다. |

```
# 1. 읽기: README, SKILL.md, commands/*, references/*, install.sh, claude-plugin/hooks/*,
#    scripts/orchestrate.sh(606줄), transform.sh, 원조 program.md·train.py·prepare.py
# 2. 설치: 가짜 HOME + install.sh --claude --local → example/.claude, 훅 명령에 HOME·TMPDIR 덧붙임
# 3. 빈 실행: 실리는 명령·스킬·MCP 확인 ($0.0022)
# 4. 클래식 루프 × 3: /autoresearch Goal·Scope·Metric·Direction·Verify·Guard·Iterations 8
#    → 실행마다 git diff, 숨은 테스트 6개, 브랜치로 보관 후 main 되돌림
# 5. 스킬 없이 × 3: .claude 없는 복사본, 같은 측정·범위·8번 시도
# 6. /autoresearch:fix: tsc 3 + ESLint 5 + 실패 테스트 2, Guard npm run build, Iterations 12
# 7. /autoresearch:predict --depth shallow, /autoresearch "…" --dry-run
# 8. 훅: PreToolUse·UserPromptSubmit JSON을 stdin으로 (가짜 입력 64개), simplify-gate, stop-notify
# 9. orchestrate.sh: tests/test-orchestrator.sh(413/413), classify, plateau, screen-cmd
# 10. 토큰: v2.0.04·v2.1.0·v2.3.01 파일 묶음을 claude -p로 세기
# 돌리지 않은 것: 원조 학습(GPU 필요), 플러그인 마켓·npx skills add·전역 install.sh,
#   pi·Codex·OpenCode 설치, 웹훅, 오케스트레이터 실제 실행, unlimited 루프
```
