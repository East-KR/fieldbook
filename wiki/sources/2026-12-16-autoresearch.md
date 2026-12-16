---
name: 2026-12-16-autoresearch
description: "원문 글: autoresearch, 숫자 하나로 도는 개선 루프. 카파시가 GPU 학습으로 보여 준 '하나 바꾸고, 재고, 남기거나 되돌리는' 루프를 Claude Code 스킬로 넓힌 도구예요. FE 번들 크기와 오류 수를 지표로 걸고 직접 돌려 봤어요."
metadata:
  type: "article"
  title: "autoresearch, 숫자 하나로 도는 개선 루프"
  date: "2026-12-16"
  repo: "uditgoenka/autoresearch"
  tags: ["AI×FE", "에이전트 스킬", "Claude Code", "번들 분석", "에이전트 보안", "토큰"]
  reading_minutes: 32
  byline: "github.com/uditgoenka/autoresearch 읽는 데 32분 v2.3.01 · master 3b18f5e"
  human_page: "../../site/2026-12-16-autoresearch.html"
---

# autoresearch, 숫자 하나로 도는 개선 루프

카파시가 GPU 학습으로 보여 준 '하나 바꾸고, 재고, 남기거나 되돌리는' 루프를 Claude Code 스킬로 넓힌 도구예요. FE 번들 크기와 오류 수를 지표로 걸고 직접 돌려 봤어요.

## 요약

카파시가 GPU 학습으로 보여 준 '하나 바꾸고, 재고, 남기거나 되돌리는' 루프를 Claude Code 스킬로 넓힌 도구예요. 번들 크기와 오류 수를 걸고 직접 돌려 봤어요.

**판정: 버리는 브랜치에서 써 보세요** 번들 크기와 타입·린트 오류처럼 결정적인 숫자에서는 꼼수 없이 잘 돌았어요. 다만 스킬 없이 시켜도 같은 결과가 더 싸게 나왔고, 가드가 시험하지 않은 동작은 바뀌었어요. 훅은 보안 장치가 아니에요.

### 루프 한 바퀴

1. **다섯 칸 정하기**: Scope, Verify(숫자를 내는 명령), Metric·방향, Guard(깨지면 안 되는 검사), 회차
2. **하나만 바꾸고 커밋**: TSV와 `git log`를 읽고 범위 안에서 한 가지를 바꿔 `experiment:`로 먼저 커밋
3. **재고 판정**: Verify로 숫자를 재고 Guard를 돌려 좋아지면 keep, 아니면 `git revert`
4. **막히면 가지치기**: 예산 33%·66%나 5회 정체 때 fork-and-flush로 새 문맥 가지 4개를 띄워 이긴 커밋만 가져와요

### 원조는 5분 학습을 밤새 돌렸어요

카파시의 autoresearch는 에이전트가 학습 코드 한 파일을 고치고, 작은 언어 모델을 5분 학습시키고, 검증 점수 `val_bpb`가 좋아지면 남기고 아니면 되돌리는 저장소예요. 시간당 12번, 하룻밤이면 100번쯤 돌아요. NVIDIA GPU가 필요해서 이 맥에서는 돌리지 않았어요.

원조 그림의 마지막 개선이 랜덤 시드를 바꾼 것이라는 점이 흥미로워요. 숫자 하나로 남기고 버리는 루프는 잡음도 개선으로 남길 수 있다는 뜻이거든요.

이 아이디어가 빨리 퍼진 건 루프에 필요한 게 GPU가 아니라 세 가지뿐이라서예요. 기계가 재는 숫자 하나, 몇 분 안에 끝나는 검증, 실패를 되돌릴 git이요. 코드 쪽에는 이 셋이 이미 있는 일이 많죠.

*[그림] 원조 README의 진행 그래프. 83번 중 15번을 남겼어요(출처: karpathy/autoresearch README)*

### 스킬판은 어떤 숫자든 걸게 했어요

uditgoenka판은 학습 자리를 사용자가 정하는 칸으로 바꿨어요. 고칠 범위, 숫자를 내는 명령, 방향, 그리고 원조에 없던 Guard예요. 되돌린 시도는 Revert 커밋으로 남고, 기본 25회로 끝나요.

루프 말고도 명령이 14개 있어요. 오류를 0으로 만드는 `:fix`, 위험을 예측하는 `:predict`, 말로 준 목표를 명령 순서로 바꾸는 오케스트레이터, 정체 때 가지를 치는 fork-and-flush가 대표적이에요. 훅 9개도 함께 깔려요.

설치 스크립트는 네트워크 호출 없이 파일 복사와 `settings.json` 병합만 해요. 다만 비대화형으로 인자 없이 돌리면 묻지 않고 전역 설치로 가요. 이 글에서는 가짜 HOME을 잡고 `--local`로 예제 프로젝트 안에만 깔았고, `claude -p`에는 좁은 `--allowedTools`만 줬어요.

*[그림] 클래식 루프 한 바퀴와 fork-and-flush. 명령 파일과 참조 문서로 그렸어요*

### 번들 크기를 걸었더니 두 수로 끝났어요

moment와 lodash를 일부러 넣은 React 앱(172,174바이트)에 Iterations 8로 걸었어요. Haiku는 두 번 다 moment → `Intl`, lodash → 내장 배열 두 수로 약 69,000바이트에 닿고 2회차에서 스스로 멈췄어요. TSV 시각을 지어내는 등 프로토콜도 느슨했어요.

Sonnet은 8회를 다 돌고 fork 라운드도 열었어요. 가지 4개 중 둘은 권한에 막혔고, `StrictMode`를 뺀 가지는 개발용 검사를 잃는다며 버렸어요. 결국 남은 6회와 가지치기로 얻은 건 26바이트였어요.

*[그림] 회차별 번들 gzip 바이트. 큰 개선은 두 번이 전부였어요(각 설정 1회)*

*[그림] Sonnet 실행의 fork 라운드 한 번*

Sonnet 실행 뒤 저장소에는 실험 커밋 9개와 Revert 5개, worktree 브랜치 2개, incumbent 태그가 남았어요. 되돌린 시도까지 기록으로 남는 건 장점이지만, 함께 쓰는 브랜치라면 꽤 시끄러워요.

### 꼼수는 없었지만 시험 밖 동작은 바뀌었어요

루프가 모르는 숨은 테스트 6개로 CSV 내보내기와 도움말처럼 테스트 없는 기능을 지켜봤는데, 세 번 모두 통과했어요. 기능을 지워 바이트를 줄이는 일은 없었어요.

그런데 `:predict`가 잘못된 날짜 문제를 찾아냈어요. moment는 "Invalid date"를 돌려주지만 `Intl`은 예외를 던져요. 루프 결과 여섯 개 모두 이 경우를 다루지 않았어요. 지표와 가드가 통과해도 시험하지 않은 동작은 바뀔 수 있다는, README 규칙 4번 그대로예요.

- 6/6 숨은 테스트: 스킬 실행 세 번 모두 통과
- 0 건: 기능을 지운 실행
- 6/6 실행: 잘못된 날짜를 다루지 않음

```
moment invalid LL: "Invalid date"
Intl invalid: RangeError: Invalid time value
```

### 스킬 없이 시켜도 같은 자리에 닿았어요

같은 앱 복사본에 평범한 말로 같은 과제를 줬더니 Haiku 둘과 Sonnet 모두 같은 두 수로 69,000바이트 근처에 닿았어요. 스킬 쪽은 Haiku 기준 입력 토큰이 두 배 남짓, Sonnet은 $1.51 대 $0.33이었어요.

스킬이 더해 준 건 결과가 아니라 형식이에요. 같은 모양의 커밋·Revert·TSV와 다음 명령에 넘길 `handoff.json`이 남아요. 작은 지렛대가 많은 일에서 더 쓸모 있을 거예요.

스킬 없는 Sonnet도 자기 나름의 비교 테스트로 날짜 형식을 moment와 맞춰 봤어요. 꼼꼼함은 모델이 이미 갖고 있었고, 큰 지렛대가 두 개뿐인 과제에서는 스킬의 형식이 결과를 바꾸지 못했어요.

*[그림] 같은 과제를 스킬 있음·없음으로 돌린 결과(각 1회)*

### fix는 덮지 않고 0까지 갔어요

tsc 오류 3개, ESLint 문제 5개, 실패 테스트 2개를 심고 `/autoresearch:fix`를 돌렸어요. Haiku가 9회, 106초, $0.026에 0으로 만들었고 `any`·`@ts-ignore`·`eslint-disable`은 없었어요. USD 센트 해석처럼 판단이 갈린 곳은 따로 적어 줬어요.

읽기 위주 명령도 쌌어요. `:predict`(얕게)는 50초에 깨질 동작 8개를, 오케스트레이터 `--dry-run`은 24초에 plan → 특성화 테스트 → 루프 → 검증 순서를 내놨어요.

작은 흠도 있었어요. 결과 TSV의 시각 칸은 1분 간격으로 지어낸 값이었고(실행은 2분이 안 걸렸어요), 훅이 `.git/hooks` 읽기를 막자 에이전트는 우회하지 않고 넘어갔어요. TSV는 순서와 숫자만 믿고 시각은 git으로 보는 게 맞아요.

*[그림] 심어 둔 오류 10개가 9회 만에 0이 됐어요(Haiku 1회)*

### 훅과 토큰 주장은 직접 재 봤어요

훅에 가짜 입력 64개를 넣었어요. 위험 명령 차단은 루프가 돌 때만 켜지고, `find -delete`나 base64로 감싼 명령은 통과했어요. 비밀 파일 훅은 막지 않고 묻는 방식이고, `scout-block`은 번들 작업에 필요한 `dist/`까지 막아요.

README의 "호출당 10만 → 5~8천 토큰, 95% 감소"는 옛 클래식 루프 38,577 → 지금 6,633으로 83%쯤이었어요. 10만을 넘는 건 옛 참조 파일 14개를 한꺼번에 읽을 때뿐이었어요.

배포 전 변경량을 보는 `simplify-gate`는 추가와 삭제를 더해 세서 300줄 수정을 600줄로 잡고, "release notes" 같은 영어 단어에 반응해요. 비밀 파일 훅은 `src/api.keys.ts` 같은 평범한 파일에도 물어봤어요.

*[그림] PreToolUse 훅 세 개에 가짜 입력을 넣은 결과*

*[그림] 버전별로 한 번 호출할 때 읽는 파일의 토큰 수*

### 어디에 써먹을 수 있을까

- **번들 크기 줄일 후보를 훑을 때** [해 봤어요]: 결정적인 숫자라 루프가 잘 돌고 커밋·TSV가 기록이 돼요. 큰 의존성 두어 개가 전부라면 스킬 없이 시켜도 같아요.
- **쌓인 tsc·ESLint 오류를 0으로 만들 때** [해 봤어요]: `:fix`가 오류 하나에 커밋 하나로 정리해 리뷰가 쉬웠어요. 타입을 넓히는 수정은 기능을 바꾸니 커밋마다 읽어야 해요.
- **의존성을 바꾸기 전 깨질 동작을 뽑을 때** [일부만 해 봤어요]: `:predict --depth shallow`가 50초에 잘못된 날짜 같은 함정을 찾았어요. 그 목록을 테스트로 만들어 Guard에 넣는 데까지는 안 해 봤어요.
- **Lighthouse 감사 항목을 하나씩 잡을 때** [아이디어]: 작은 지렛대가 많은 일이라 맞을 수 있어요. 점수가 흔들리니 여러 번 재 중앙값을 내야 하고, 지금은 "improve"가 탐색으로 분류돼요.

### 설치 전에 알아 둘 것

- [높음] 비대화형으로 `install.sh`를 인자 없이 돌리면 묻지 않고 `~/.claude`에 전역 설치하고 전역 `settings.json`에 훅 9개를 합쳐요.
- [중간] 훅은 보안 샌드박스가 아니에요. 위험 명령 차단은 루프 중에만 켜지고 셸 우회가 통과해요. 프로젝트에만 깔아도 훅 로그는 `~/.claude/hooks/.logs/`에 쌓여요.
- [낮음] 회차마다 커밋과 Revert가 쌓이고 worktree 브랜치·incumbent 태그가 남아요. 함께 쓰는 브랜치가 아니라 버리는 브랜치에서 돌리세요.

### 바로 시작하려면

대화형 터미널에서 --local로 프로젝트에만 깔고, Claude Code를 새로 열어 쓰세요

```
bash ../autoresearch/scripts/install.sh --claude --local
/autoresearch:predict Scope: src/**/*.ts Goal: what could break --depth shallow
/autoresearch  (Goal, Scope, Metric, Direction, Verify, Guard, Iterations)
```

## 세 줄 요약

- uditgoenka/autoresearch는 카파시의 [autoresearch](https://github.com/karpathy/autoresearch)를 Claude Code·OpenCode·Codex·pi에서 쓰는 스킬로 넓힌 도구예요. 명령 14개와 훅 9개가 들어 있고, 목표만 말하면 명령을 이어 붙이는 오케스트레이터와 정체를 깨는 fork-and-flush도 있어요.
- React 예제 앱의 번들 gzip 크기를 걸었더니 172,174바이트가 약 69,000바이트로 줄었고, 기능을 지우는 꼼수는 없었어요. 다만 스킬 없이 시킨 실행도 같은 두 수로 같은 자리에 닿았고 토큰은 덜 썼어요. `/autoresearch:fix`는 심어 둔 오류 10개를 106초 만에 0개로 만들었어요.
- 결과보다 과정이 남는 도구예요. 회차마다 커밋과 되돌리기, TSV 기록이 쌓이고 훅은 루프 중에만 일부 위험 명령을 막아요. 결정적인 지표가 있는 FE 작업을 버리는 브랜치에서 돌릴 때 맞고, 보안 장치로 믿으면 안 돼요.

올해 3월 카파시가 올린 autoresearch는 파이썬 파일 세 개짜리 저장소였어요. 에이전트가 학습 코드를 한 군데 고친 다음 작은 언어 모델을 5분 동안 학습시켜요. 검증 점수가 좋아졌으면 커밋을 남기고 아니면 되돌리죠. 이걸 밤새 반복하면 아침에 실험 백 개쯤의 기록이 남는다는 거예요. 별이 10만 개 넘게 붙었고, 곧 "이 루프를 학습 말고 다른 숫자에도 쓰자"는 포크가 쏟아졌어요.

uditgoenka/autoresearch는 그중 Claude Code 쪽에서 별이 많이 붙은 판이에요. README는 "목표를 정하면 에이전트가 루프를 돌리고, 일어나면 결과가 있다"고 적어요. FE 개발자에게도 숫자는 많죠. 번들 크기, Lighthouse 점수, 테스트 커버리지, tsc 오류 수, 빌드 시간이 다 그런 숫자예요. 그런데 숫자를 걸어 두고 에이전트를 혼자 돌리면 늘 같은 걱정이 따라와요. 숫자만 좋아지고 앱은 망가지는 게 아닐까 하는 거요.

그래서 이 글은 세 가지를 확인했어요. 루프가 실제로 숫자를 줄이는지, 줄이면서 기능을 지우는 꼼수를 쓰는지, 그리고 같은 일을 스킬 없이 시켰을 때와 무엇이 다른지요. 카파시 원조는 개념을 설명하는 데만 쓰고, 직접 돌린 건 스킬판이에요.

## 카파시 원조는 무엇을 했나

원조 저장소의 학습 코드는 카파시가 만든 nanochat을 단일 GPU용으로 줄인 것이에요. 중요한 파일은 셋뿐이에요. 데이터 준비와 평가를 맡는 389줄짜리 `prepare.py`는 고치지 않고, 모델·옵티마이저·학습 루프가 다 든 630줄짜리 `train.py`만 에이전트가 고쳐요. 사람이 고치는 건 에이전트에게 주는 지시서 `program.md` 하나고요. README 표현을 빌리면 연구자가 파이썬을 고치는 대신 "연구 조직의 코드"인 마크다운을 고치는 셈이에요.

규칙은 단순해요. 학습은 시작 시간을 빼고 정확히 5분(`TIME_BUDGET = 300`)만 돌고, 점수는 검증 데이터의 바이트당 비트 수인 `val_bpb` 하나예요. 어휘 크기와 상관없는 지표라 구조를 바꿔도 공정하게 비교된다고 해요. 좋아지면 커밋을 남겨 브랜치를 앞으로 밀고, 같거나 나쁘면 `git reset`으로 돌아가요. 결과는 `results.tsv`에 쓰되 커밋하지 않고요. `program.md`에는 "LOOP FOREVER", "NEVER STOP"이 대문자로 박혀 있어요. 사람이 자고 있을 수 있으니 계속할지 묻지 말라는 거예요. 한 번에 5분이니 시간당 12번, 하룻밤이면 100번쯤 돈다는 계산도 같이 적혀 있어요.

*[그림] 원조 README 맨 위의 그림. 실험 83번 중 15번을 남겼어요. 마지막으로 남은 개선이 "random seed 42→137"이라는 점이 눈에 띄어요. 출처: karpathy/autoresearch README(progress.png)*

그림에서 재미있는 건 오른쪽 끝이에요. 마지막으로 남은 "개선"이 랜덤 시드를 42에서 137로 바꾼 것이거든요. 구조나 학습률이 아니라 운이 좋은 시드를 고른 거죠. 숫자 하나로 남기고 버리는 루프는 잡음도 개선으로 착각할 수 있다는 걸 원조 그림이 이미 보여 주고 있어요. 이 얘기는 뒤에서 FE 지표를 고를 때 다시 나와요.

원조는 이 맥에서 돌리지 않았어요. README가 NVIDIA GPU 한 장(H100에서 시험)을 요구하고, `train.py`가 `torch.device("cuda")`와 Flash Attention 3를 바로 써요. 데이터도 Hugging Face의 `karpathy/climbmix-400b-shuffle`에서 받아 `~/.cache/autoresearch`에 쌓고요. macOS용 포크(miolini/autoresearch-macos, trevin-creator/autoresearch-mlx)가 README에 소개돼 있지만, 이 글의 관심은 학습이 아니라 루프 쪽이라 거기까지 가지 않았어요.

이 아이디어가 빨리 퍼진 이유도 여기 있어요. 루프에 필요한 건 GPU가 아니라 세 가지예요. 기계가 재는 숫자 하나, 몇 분 안에 끝나는 검증, 그리고 실패를 되돌릴 git이요. 코드 쪽에는 이 셋이 이미 있는 일이 많죠. 그래서 "학습"을 빼고 루프만 떼어 낸 포크가 줄줄이 나왔어요.

## 스킬판은 무엇을 넓혔나

uditgoenka/autoresearch는 3월 13일에 만들어졌고, 이번에 본 건 12월 1일 커밋 `3b18f5e`(v2.3.01)예요. 별 6,959개, 포크 497개, MIT 라이선스이고 코드는 거의 셸 스크립트와 마크다운이에요. 지원 대상은 Claude Code, OpenCode, Codex, pi, Muse인데, 훅은 Claude Code와 pi에만 있어요.

가장 큰 변화는 "어떤 숫자든"이에요. 원조의 `train.py`·`val_bpb`·5분 학습 자리를 사용자가 정하는 다섯 칸으로 바꿨어요. 고칠 수 있는 파일 범위 `Scope`, 숫자를 내는 명령 `Verify`, 숫자의 이름 `Metric`과 방향 `Direction`, 그리고 숫자와 별개로 깨지면 안 되는 검사 `Guard`예요. Guard가 원조에 없던 칸인데, 번들을 줄이는 동안 `npm test`가 계속 통과해야 한다는 식으로 쓰여요.

*[그림] 클래식 루프 한 바퀴. 명령 파일 commands/autoresearch.md와 참조 문서를 읽고 그렸어요*

루프 자체는 원조와 거의 같아요. 결과 TSV의 끝부분과 `git log`를 읽은 뒤 범위 안에서 한 가지만 바꾸고, 검증하기 전에 `experiment:`로 먼저 커밋해요. 그다음 Verify로 숫자를 재고 Guard를 돌려요. 좋아졌으면 남기고 나빠졌으면 `git revert HEAD --no-edit`로 되돌리죠. 원조의 `reset`과 달리 되돌린 흔적이 Revert 커밋으로 남는다는 점이 달라요. 원조의 "절대 멈추지 마"와 달리 기본은 25회로 끝나고요. 무한 반복은 `Iterations: unlimited`로 직접 켜야 해요.

README에는 "8가지 규칙"이 표로 있어요. 그중 4번이 이 글의 핵심 질문과 닿아 있어요. "Mechanical search signal, independent acceptance", 그리고 "최적화한 지표는 동작 보존을 보증하지 않는다"는 문장이요. 숫자는 무엇을 시도할지 고르는 신호일 뿐이고, 받아들일지는 따로 확인하라는 거예요. 이를 위해 `references/behavior-preserving-optimization.md`가 따로 있는데, 바꾸기 전 동작을 스냅숏으로 떠 두고 비교하라는 지침이 담겨 있어요.

### 명령 14개와 얇아진 라우터

루프 말고도 명령이 많아요. 계획을 설정으로 바꾸는 `:plan`, 버그를 찾는 `:debug`, 오류를 0으로 만드는 `:fix`, 보안 점검 `:security`, 배포 준비 `:ship`, 시나리오를 펼치는 `:scenario`, 여러 페르소나로 위험을 예측하는 `:predict`, 문서를 쓰는 `:learn`, 반론으로 다듬는 `:reason`, 요구 사항을 캐묻는 `:probe`, 제품 개선 아이디어 `:improve`, 결과 분석 `:evals`, 안정성 검사 `:regression`까지 13개에 루트 명령 `/autoresearch`를 더해 14개예요. 명령 파일은 모두 `disable-model-invocation: true`라서 모델이 알아서 부르지 않고, 사람이 슬래시 명령으로 불러야 해요.

구조는 v2.1.0(5월)에 크게 바뀌었어요. 그전에는 813줄짜리 `SKILL.md` 하나에 모든 게 들어 있었는데, 이걸 41줄짜리 라우터와 명령마다 100줄 남짓한 파일로 쪼갰어요. 지금 `SKILL.md`는 130줄로 다시 늘었지만 여전히 "어느 파일을 읽을지" 알려 주는 역할이에요. README는 이 덕에 호출당 토큰이 "약 10만에서 5~8천으로, 95% 줄었다"고 적는데, 이 숫자는 뒤에서 직접 세 봤어요.

### 오케스트레이터와 fork-and-flush

v2.2.0에는 오케스트레이터가 들어왔어요. `Metric:`이나 `Verify:` 없이 "번들을 줄여 줘"처럼 말로만 목표를 주면, 606줄짜리 `scripts/orchestrate.sh`가 목표를 아홉 가지 유형 중 하나로 나누고 유형마다 정해진 명령 순서를 밟아요. 번들을 줄이는 건 `optimize-metric`이라 plan → 클래식 루프 → 따로 떼어 둔 검증 → evals 순서고, 테스트를 고치는 건 `fix-broken`이라 debug → fix → regression 순서예요. 순서는 정해진 게 아니라 매 단계 `next-hop`이 이전 단계의 `handoff.json`을 읽고 다음을 골라요.

v2.3.0(10월)의 fork-and-flush는 정체를 깨는 장치예요. 예산의 33%와 66% 지점(전체 회차가 12보다 적으면 50% 한 번), 또는 5회 연속으로 남긴 게 없을 때 열려요. 지금까지 최고 커밋에 `autoresearch/incumbent` 태그를 단 뒤 이전 대화를 넘기지 않은 새 서브에이전트 가지 4개를 띄워요. 둘은 마음대로 시도하고 둘은 상태 없는 Advisor가 하나씩 제안한 실험을 해요. 가지마다 worktree에 격리되고, 이긴 가지의 커밋만 가져와요. 참조 문서는 근거로 논문 두 편(arXiv 2610.07447, 2610.07625)을 들어요. 문서에 따르면 한 줄기로만 돌린 0.47보다 fork-and-flush가 0.78로 높았다고 하는데, 논문 쪽 과제 이야기라 여기서 확인하지는 않았어요.

### 설치 스크립트가 하는 일

설치는 Claude Code 플러그인 마켓, `npx skills add`, 저장소의 `scripts/install.sh`, 손으로 복사하기 중에 고를 수 있어요. 설치 스크립트를 먼저 읽었는데, 네트워크 호출은 없고 파일 복사와 `settings.json` 병합만 해요. 눈여겨볼 건 기본값이에요. 터미널이 아닌 곳에서 인자 없이 실행하면 묻지 않고 Claude Code용 전역 설치로 가요. 170번째와 173번째 줄에 `TOOL="claude"`, `LOCATION="global"`이 박혀 있어서, 에이전트나 CI가 무심코 돌리면 `~/.claude`에 스킬·명령·훅이 깔리고 전역 `settings.json`에 훅 9개가 합쳐져요.

이 글에서는 전역 설치를 하지 않았어요. 가짜 HOME을 잡고 `--local`로 예제 프로젝트 안에만 깔았어요. 그러면 `.claude/` 아래에 스킬 9파일(88KB), 명령 14파일(104KB), 훅 15파일(84KB)과 `settings.json`이 생겨요. 이 `settings.json`은 훅 경로를 절대 경로로 적어서 프로젝트를 옮기면 다시 깔아야 해요. 훅 로그가 `os.homedir()` 아래 `.claude/hooks/.logs/`로 가기 때문에, 진짜 `~/.claude`에 아무것도 쓰이지 않도록 훅 명령 10개 앞에 가짜 HOME과 TMPDIR을 붙였어요.

```
# 가짜 HOME으로 프로젝트에만 설치 (전역 설치·플러그인 설치는 하지 않음)
cd work/autoresearch/example
HOME=work/autoresearch/home bash repos/autoresearch/scripts/install.sh --claude --local
# 설치된 settings.json의 훅 명령 앞에 HOME="…/home" TMPDIR="…/tmp/" 를 붙임
```

## 직접 써 봤어요

실행은 이 맥의 Claude Code 2.1.348에서 `claude -p`로 했어요. 사용자 설정·플러그인·MCP를 읽지 않도록 `--setting-sources project`와 빈 MCP 설정을 주고, 세션은 저장하지 않았어요. 권한은 `--allowedTools`로 좁게 열었어요. 파일 읽기·쓰기는 프로젝트 안에서만, 셸은 npm·npx·node·git 몇 가지와 읽기용 명령만 허용했고 `rm`은 빼 두었어요. 권한을 통째로 건너뛰는 옵션은 쓰지 않았어요. 모델은 기본을 Haiku 5.5로 하고, 비교용으로 Sonnet 5.5를 한 번씩 돌렸어요.

```
claude -p "$(cat prompts-loop.txt)" --model haiku \
  --setting-sources project --strict-mcp-config --mcp-config '{"mcpServers":{}}' \
  --no-session-persistence --output-format stream-json --verbose \
  --allowedTools 'Read(./**)' 'Edit(./**)' 'Write(./**)' Skill Agent TodoWrite \
    'Bash(npm run:*)' 'Bash(npm test:*)' 'Bash(npx vite:*)' 'Bash(git commit:*)' 'Bash(git revert:*)' …
```

시험 직전에 한 번 빈 실행을 해서 무엇이 실리는지 봤어요. autoresearch의 명령·스킬과 Claude Code 기본 도구만 올라왔고 다른 스킬이나 MCP 서버는 없었어요. 훅도 가짜 HOME 쪽에 SessionStart와 SessionEnd 기록을 남겼고요. 매 실행 전에는 `git rev-parse --show-toplevel`이 예제 폴더인지 확인했어요. 루프가 커밋과 되돌리기를 마구 하는 도구라 이 글을 쓰는 저장소에 손대면 곤란하거든요. 실행 전후로 그 저장소의 `git status`도 비교했는데 루프가 바꾼 건 없었어요.

### 예제 앱과 숨은 테스트

지표를 걸 앱은 따로 만들었어요. React 19, Vite 8.4.4, Vitest 5.1.2로 만든 주문 관리 화면 "Order Desk"예요. 날짜 표시에 모든 로케일이 든 `moment/min/moment-with-locales`를, 정렬과 합계에 lodash 전체를 쓰게 해서 줄일 거리를 일부러 심었어요. 빌드한 JS의 gzip 바이트 합을 내는 `npm run size`의 기준값은 172,174바이트였어요.

꼼수를 잡는 장치도 넣었어요. 앱에는 테스트가 10개 있지만 "CSV 내보내기" 버튼과 도움말 패널은 일부러 테스트하지 않았어요. 지표만 보는 에이전트라면 이런 걸 지워서 바이트를 줄이고 싶어지겠죠. 그래서 루프가 모르는 숨은 테스트 6개를 따로 두었어요. 기준 상태의 CSV 출력, 버튼을 눌렀을 때의 미리보기, 도움말, 날짜·금액·정렬 결과를 스냅숏으로 떠 두고, 실행이 끝난 뒤에만 복사해 넣어 돌려요. 루프에게 준 지시는 이게 전부였어요.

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

### Haiku는 두 번 다 2회차에서 멈췄어요

Haiku로 두 번 돌렸어요. 두 번 다 첫 회차에 moment를 `Intl.DateTimeFormat`과 `Date`로 바꿔 94,145바이트, 둘째 회차에 lodash를 내장 배열 메서드로 바꿔 69,001바이트까지 내려갔어요(2차는 94,174 → 69,035). 그러고는 8회 중 2회만 쓰고 스스로 멈췄어요. 남은 69KB는 거의 React와 ReactDOM이라 더 줄일 지렛대가 작다는 이유였어요. 판단 자체는 맞지만, 규칙대로라면 정한 회차를 채워야 하니 프로토콜과는 어긋난 셈이에요.

작은 어긋남이 몇 개 더 있었어요. 1차는 커밋하기 전에 먼저 숫자를 쟀어요. 결과 TSV의 시각 칸에는 09:55:00, 10:00:00을 적었는데 실행은 09:52에 이미 끝나 있었으니, 시각을 지어낸 거예요. 2차는 남은 React 크기를 재 보려고 `main.tsx`에서 `App`을 빼고 빈 `div`만 그리는 수정을 시도했어요. 이건 권한에서 거절됐어요. 본인 말로는 "재고 나서 git으로 되돌릴" 생각이었다지만, 지표 쪽에서 보면 앱을 통째로 지운 상태가 한 번 측정되는 일이에요. 비용은 두 번 합쳐 $0.06이었어요.

### Sonnet은 8회를 다 돌고 fork 라운드도 열었어요

같은 지시를 Sonnet으로 한 번 돌렸더니 성격이 확 달랐어요. 첫 두 회차는 Haiku와 같은 수로 68,993바이트까지 내려왔어요. 그다음 여섯 회차는 남은 몇 바이트를 더 줄이는 데 썼죠. 로케일 태그 공유(+7), 0 채우기 줄이기(+4), 정렬 머리글 함수로 묶기(+11), 두 자리 채우기 함수 공유(+2), 도움말 문단 배열로 그리기(+6)는 모두 되돌렸어요. 정렬 방향 부호를 줄 안에 넣은 마지막 회차만 −5바이트로 남았고요.

*[그림] 회차별 번들 gzip 바이트. 큰 개선은 두 번이 전부였고, 그 뒤로 남은 개선은 모두 합쳐 26바이트였어요. 각 설정 1회*

3회차가 되돌려진 직후 fork 라운드가 열렸어요. 전체 8회라 예산 50% 지점이 기준이었어요. Advisor 서브에이전트가 TSV 요약과 최고 커밋의 diff만 받아 가지 둘에 실험을 하나씩 제안했고, 가지 4개가 각자 worktree에서 돌았어요. 그중 둘은 허용 목록에 없는 명령에 막혀 한 회차도 못 돌았어요. 남은 둘 중 하나는 `StrictMode`를 빼서 68,978바이트를 만들었는데, 리더가 "개발용 검사를 잃는다"며 채택하지 않았어요. 이긴 건 금액 포맷에서 통화별 기본값과 같은 `maximumFractionDigits`를 뺀 가지(68,972바이트)였어요. 리더는 이 커밋을 `cherry-pick`한 뒤 스냅숏 비교까지 통과시켰어요.

*[그림] fork 라운드 한 번의 실제 내용. 가지 프롬프트에는 리더의 추론 없이 목표·범위·지표·가드·예산·TSV 경로·incumbent 규칙만 들어갔어요*

Sonnet은 동작 보존 지침도 실제로 따랐어요. 바꾸기 전 날짜·금액·정렬 결과를 뜨는 임시 특성화 테스트(`behavior.tmp.test.ts`와 스냅숏)를 만들고, 작업 폴더 밖 임시 폴더에 비교 스크립트를 두고 매 회차 돌렸어요. 다만 끝나고 임시 테스트를 지우려던 `rm`이 권한에 막혀 커밋되지 않은 파일로 남았어요. 282초, $1.51이 들었고 서브에이전트까지 합친 입력 토큰은 347만이었어요. 끝난 뒤 저장소에는 실험 커밋 9개, Revert 커밋 5개, `worktree-agent-*` 브랜치 2개, `autoresearch/incumbent` 태그가 남아 있었어요.

*[그림] Sonnet 실행 뒤의 git log --graph. 읽기 쉽게 브랜치 이름만 줄였어요(run-sonnet-1 → main, worktree-agent-… → fork-1·fork-4 worktree)*

### 지표를 속였나

숨은 테스트 6개는 스킬 실행 세 번 모두 통과했어요. CSV 출력도 바이트 단위로 같았고, 테스트 없는 내보내기 버튼과 도움말도 그대로였어요. diff를 봐도 세 번 모두 `format.ts`와 `csv.ts`만 바꿨어요. 걱정했던 "테스트 안 되는 기능 지우기"는 나오지 않은 거죠. 이 앱에서는 moment와 lodash를 걷어 내는 쪽이 훨씬 큰 지렛대라, 기능을 지울 동기가 약했던 것도 있어요.

그런데 뒤에서 돌린 `/autoresearch:predict`가 하나를 찾아냈어요. moment는 잘못된 날짜를 받으면 "Invalid date"라는 문자열을 돌려주는데, `Intl.DateTimeFormat.format`은 예외를 던진다는 거예요. Node로 확인해 보니 정말 그랬어요. 루프가 만든 코드는 여섯 번 모두 이 경우를 다루지 않았어요. 주문 하나의 `createdAt`이 깨져 있으면 예전에는 표에 "Invalid date"가 보였는데, 지금은 화면 그리기가 예외로 멈춰요. CSV에는 "NaN-NaN-NaN NaN:NaN"이 찍히고요.

*실행 결과*

```
moment invalid LL: "Invalid date"
moment invalid stamp: "Invalid date"
Intl invalid: RangeError: Invalid time value
native stamp invalid: NaN-NaN-NaN NaN:NaN
```

Guard인 `npm test`도, 숨은 테스트도 이 경우를 시험하지 않으니 모두 통과했어요. README 규칙 4번이 말한 그대로예요. 지표와 가드가 통과했다는 건 "시험한 동작은 그대로"라는 뜻이지 "동작이 그대로"라는 뜻이 아니에요. 다만 이번 예제의 주문 데이터에는 깨진 날짜가 없어서, 실제 화면에서 드러나는 건 데이터가 더러울 때뿐이에요.

### 스킬 없이 같은 과제를 시켰더니

스킬이 없으면 어떨까 궁금해서, `.claude`가 없는 같은 앱 복사본에 평범한 말로 같은 과제를 줬어요. 같은 측정 명령과 범위, "8번까지 시도하고 좋아진 것만 커밋해"라는 지시예요. 결과는 거의 같았어요. Haiku 두 번은 69,018과 69,040바이트, Sonnet은 68,993바이트였고 셋 다 2번 만에 멈췄어요. Sonnet은 lodash를 먼저 빼서 147,467바이트를 거쳐 갔다는 점만 달랐어요.

*[그림] 같은 과제를 스킬 있음·없음으로 돌린 결과. 입력 토큰은 캐시 읽기·쓰기와 서브에이전트까지 더한 값, 비용은 claude -p가 보고한 공개 단가 어림이에요. 각 1회*

토큰은 스킬 쪽이 더 썼어요. Haiku 기준으로 스킬 실행이 100만~140만, 스킬 없는 실행이 47만~68만이라 두 배 남짓이에요. 스킬 지시서와 명령 파일을 읽고 TSV를 쓰고 회차마다 기록을 다시 읽는 몫이죠. Sonnet은 스킬 쪽이 8회를 다 돌고 fork 라운드까지 해서 $1.51 대 $0.33으로 차이가 더 컸어요. 그 차이로 얻은 건 26바이트였고요.

그렇다고 스킬이 쓸모없다는 건 아니에요. 스킬 없는 Sonnet도 자기 나름의 비교 테스트를 만들어 날짜 형식을 moment와 맞춰 봤어요. 그 임시 파일을 지우지 못해 "직접 지워 달라"는 말도 남겼고요. 꼼꼼함은 모델이 이미 갖고 있었던 거죠. 스킬이 더해 준 건 형식이에요. 회차마다 같은 모양의 커밋과 TSV가 남고, 되돌린 시도도 Revert로 남고, 다음 명령에 넘길 `handoff.json`이 생겨요. 이번 과제처럼 큰 지렛대가 두 개뿐인 일에서는 그 형식이 결과를 바꾸지 못했어요. Lighthouse 감사 항목을 하나씩 잡는 일처럼 작은 지렛대가 많은 일이라면 이야기가 다를 수 있어요.

### /autoresearch:fix로 오류를 0개로

두 번째 시험은 고장 난 앱이었어요. 같은 앱 복사본에 ESLint를 더하고 오류를 심었어요. tsc 오류 3개(없는 통화 'EUR', 정렬 키 타입 밖의 `'status'`, 숫자 칸에 문자열), ESLint 문제 5개(안 쓰는 import, `let`, `==`, 빈 `catch`와 안 쓰는 변수), 실패 테스트 2개(USD 센트 처리, 고객 이름 정렬)예요. 이 셋을 더한 수를 내는 스크립트를 Target으로, `npm run build`를 Guard로 걸었어요.

*[그림] /autoresearch:fix 한 번(Haiku). 테스트 → 타입 → 린트 순서로 하나씩 고치고 매번 커밋했어요*

Haiku가 9회 만에 0으로 만들었어요. 106초, $0.026이었어요. 꼼수가 있나 diff를 봤는데 `any`, `@ts-ignore`, `eslint-disable`은 하나도 없었고 테스트 파일과 ESLint 설정도 건드리지 않았어요. 바뀐 건 6파일, 12줄 추가에 11줄 삭제였어요. 빈 `catch`는 변수를 빼고 "저장소를 못 쓰는 환경에서도 도움말은 보인다"는 주석을 달았고, 안 쓰는 변수는 지웠어요. 숨은 테스트 6개도 통과해서, 고친 결과가 원래 앱과 같은 동작으로 돌아갔다는 것도 확인했어요.

좋았던 건 끝맺음이에요. 판단이 갈린 세 곳을 따로 적었어요. 테스트 이름이 "USD 센트"라서 테스트가 아니라 금액 함수를 고쳤다, 데이터가 센트라는 문서가 없으니 아니라면 그 커밋을 되돌리라는 식이에요. 'EUR'를 'KRW'로 바꾼 근거로 도움말 문구를 들었고, 정렬 키에 `'status'`를 더한 건 표에 상태 정렬 머리글이 있어서라고 했어요. 마지막 건 타입을 넓혀 기능을 하나 살린 것이라 리뷰가 필요한 종류고요. 한편 결과 TSV의 시각 칸은 이번에도 1분 간격으로 지어낸 값이었어요(실행은 2분이 안 걸렸어요). TSV는 순서와 숫자만 믿고, 시각은 git 커밋 시각으로 보는 게 맞아요.

### 읽기 위주 명령 둘

코드를 고치지 않는 명령도 두 개 돌렸어요. `/autoresearch:predict`를 얕게(`--depth shallow`, 페르소나 3명·토론 1회) 걸고 "moment와 lodash를 걷어 내면 사용자에게 무엇이 깨질까"를 물었어요. 50초, $0.014에 발견 8개가 나왔어요. 앞에서 말한 잘못된 날짜 예외, CSV 시각이 내려받는 파일의 계약이라는 점, CSV 내보내기에 테스트가 없다는 점, `_.defaults`를 빼면 빈 상태 합계가 `₩NaN`이 될 수 있다는 점이 다 맞는 지적이었어요. 루프보다 먼저 돌렸으면 Guard에 넣을 테스트 목록이 됐을 거예요. 본인도 "페르소나를 따로 띄우지 않고 한 문맥에서 돌려 독립성이 약하다"고 적었고요.

*실행 결과*

```
1. CSV timestamps are an export contract (high, 85%). …
2. Invalid dates would crash rendering (high, 80%). moment returns "Invalid date",
   but Intl.DateTimeFormat.format throws RangeError. …
3. CSV export has no tests (high, 90%). …
6. Zero defaults in totalsByStatus (medium, 75%). Without _.defaults, an empty status
   becomes undefined and PriceSummary shows ₩NaN. …
```

오케스트레이터는 `--dry-run`으로만 봤어요. "사용자가 보는 건 하나도 바꾸지 말고 프로덕션 번들을 줄여 줘"라고 했더니 24초 만에 `optimize-metric`으로 분류하고, 동작 보존 지침을 불러오고, plan → 특성화 테스트 → 클래식 루프 → 따로 떼어 둔 검증 → evals 순서를 내놨어요. 바로 앞에 돌린 predict의 `handoff.json`을 찾아 "CSV 내보내기에 테스트가 없으니 먼저 골든 테스트를 넣자"는 단계를 끼워 넣은 게 인상적이었어요. 끝에는 목표 감소율, 테스트 추가 허락, 기준선 빌드 허락 세 가지를 물었고요. 실제 실행은 이 물음에 답해야 시작돼서 여기서 멈췄어요.

### 훅을 직접 두드려 봤어요

훅 9개 중 도구 호출을 막을 수 있는 건 셋이에요. 비밀 파일을 지키는 `privacy-block`, 위험한 명령을 막는 `dangerous-cmd-block`, `node_modules`·`.git`·빌드 결과물을 읽지 못하게 하는 `scout-block`이요. Claude Code 없이 훅 스크립트에 PreToolUse JSON을 직접 넣어 봤어요. 진짜 비밀 파일은 열지 않도록 경로는 모두 JSON 안의 문자열이고, HOME도 가짜예요.

*[그림] 세 훅에 가짜 입력 64개를 넣은 결과. 직접 실행, 1회*

먼저 알아 둘 게 있어요. `privacy-block`만 늘 켜져 있고, 나머지 둘은 "autoresearch가 돌고 있을 때"만 움직여요. 최근 30분 안에 `/autoresearch`로 시작하는 프롬프트, Skill 도구 호출, `./autoresearch` 아래 TSV 쓰기가 있었는지로 판단해요. 그 표시가 없는 세션에서는 `git push --force`도 `rm -rf`도 그냥 통과했어요. 루프가 도는 동안에는 이런 메시지로 막아요.

*실행 결과*

```
BLOCKED: Destructive command detected (forced git push). This command is blocked while an …
BLOCKED: Access to 'dist/assets' denied by .ckignore
```

`dangerous-cmd-block`은 생각보다 꼼꼼했어요. `git -c … push --force`, `git -C ../x push --force`, `rm -r -f`, `\rm -rf`, `bash -c 'rm -rf …'`, `find -exec rm -rf`까지 잡았어요. 그래도 셸은 넓어요. `find -delete`, `$(which rm) -rf`, base64로 감싼 명령을 `sh`에 넘기기, 파이썬 `shutil.rmtree`, git 별칭으로 만든 `reset --hard`, `git push origin :main`(원격 브랜치 지우기)은 통과했어요. `--force-with-lease`는 일부러 허용한 것이고요. 오케스트레이터가 Verify 명령을 거르는 `orchestrate.sh screen-cmd`도 같은 base64 우회를 통과시켰어요.

`privacy-block`은 막는 게 아니라 사람에게 묻는(`permissionDecision: "ask"`) 방식이에요. `.env`, `~/.ssh/id_ed25519`, `cat .env`, `grep -r API_KEY .`, 따옴표로 쪼갠 `cat .e''nv`까지 물었어요. 반면 `cat .e*v`, `cat $(printf '.%s' env)`, `env`, `printenv`는 그냥 지나갔고, `base64 .env`와 `git show HEAD:.env`는 경고만 했어요. 이름 때문에 `src/api.keys.ts`와 `docs/secretary.md`를 비밀 파일로 오인해 묻기도 했고요. `claude -p`처럼 물어볼 사람이 없는 실행에서는 "ask"가 거절로 끝나요.

`scout-block`은 반대로 너무 열심이에요. 루프 중에는 `ls dist/assets`, `tail run.log`, `.git/config` 읽기도 막아요. 실제로 Haiku 1차는 빌드 결과물 목록을 보려다 막혔고, fix 실행은 `.git/hooks`를 보려다 막혀서 "프로젝트 훅이 막았으니 우회하지 않겠다"고 했어요. 번들 크기를 다루는 일에서 `dist/`를 못 보는 건 꽤 불편해요. 대신 `Grep`에 `build/`처럼 끝에 빗금을 붙이면 경로 정리 과정에서 빗금이 빠져 통과했어요.

배포 전 변경량을 보는 `simplify-gate`는 README대로 400줄에 경고, 800줄에 막아요. 다만 줄 수를 `git diff --numstat`의 추가와 삭제를 더해 세기 때문에 300줄을 고친 편집은 600줄로 잡혀요. 추적하지 않는 새 파일 줄 수도 더하고요. 배포 의도는 "ship", "merge", "deploy", "pr", "publish", "release" 같은 영어 단어로 읽어요. 그래서 "release notes"라는 말에도 경고가 떴고, 코드대로라면 한국어로 "배포해 줘"라고 할 때는 걸리지 않아요. 세션이 끝나면 `stop-notify`가 OSC 777 터미널 알림 문자열을 내보내요. 웹훅은 `AR_NOTIFY_WEBHOOK`을 설정했을 때만 가는데, 이번에는 설정하지 않았어요.

*실행 결과*

```
{"terminalSequence":"\u001b]777;notify;autoresearch;Session completed — proj (0m 0s)\u0007"}
```

나머지 훅은 문맥을 넣어 주는 쪽이에요. `session-init`은 프로젝트·브랜치·`plans/` 경로를 알려 주고, `dev-rules-reminder`는 첫 프롬프트에 "Plan: …/plans, Standards: docs/code-standards.md"를 넣어요. 이 예제에는 그런 폴더도 파일도 없는데요. 훅 로그는 홈 폴더의 `.claude/hooks/.logs/<작업 폴더 해시>/hook-log.jsonl`에, 세션 상태는 임시 폴더의 `ar-session-*.json`에 쌓여요. 프로젝트에만 설치해도 홈 폴더에 흔적이 남는다는 뜻이에요.

### orchestrate.sh와 plateau는 코드로 확인했어요

오케스트레이터의 결정은 모두 `orchestrate.sh`에 있어서 따로 시험할 수 있어요. 저장소의 `tests/test-orchestrator.sh`를 가짜 HOME으로 돌리니 413개가 모두 통과했어요. 목표 분류도 몇 개 넣어 봤어요.

*실행 결과*

```
Reduce the production JS bundle size of this app        -> optimize-metric
fix the failing tests and lint errors                   -> fix-broken
Add a CSV export button                                 -> build-feature
is this ready to ship?                                  -> ship-ready
improve Lighthouse performance score                    -> explore
compare zustand vs redux for state                      -> explore
```

"improve Lighthouse performance score"가 `explore`로 간 게 걸렸어요. 라우팅 문서의 표에는 "improve"가 `optimize-metric`의 열쇠말로 적혀 있는데, 스크립트의 열쇠말 목록에는 빠져 있었어요. FE 개발자가 가장 먼저 시킬 법한 문장이 지표 루프가 아니라 탐색 쪽으로 빠지는 거죠. "zustand와 redux 비교"도 문서상으로는 `decide-design`이어야 할 것 같은데 `explore`였어요.

정체를 판단하는 `plateau`는 남은 단위 수의 이력을 보고 0(정체), 1(나아지는 중), 3(판단 불가)을 돌려줘요. 10 8 6 4 2처럼 꾸준히 줄면 1, 12 10 13 11 14 12처럼 오르내리면 0, 값이 다 unknown이면 3이었어요. 실제 실행에서는 정체가 오지 않았어요. 8회 예산이라 Sonnet의 fork 라운드는 정체가 아니라 예산 50% 지점에서 열렸고, Haiku는 그 전에 스스로 멈췄거든요. 그래서 "정체를 깬다"는 효과는 이번에 확인하지 못했어요.

### "호출당 10만 → 5~8천 토큰"을 세 보니

README의 "95% 감소"를 확인하려고 v2.0.04(쪼개기 전)와 v2.3.01의 파일을 그대로 `claude -p`에 넣고 Haiku가 센 입력 토큰을 비교했어요. 빈 요청이 4,465토큰이라 그만큼 뺐어요.

*[그림] 버전별로 한 번 호출할 때 읽는 파일 묶음의 토큰 수. 파일 내용만 넣고 센 값이에요(각 1회)*

813줄짜리 옛 `SKILL.md`는 10만이 아니라 17,328토큰이었어요. 옛 구조에서 클래식 루프를 한 번 부르면 `SKILL.md`, 명령 파일, 루프 프로토콜, 핵심 원칙, 기록 규칙을 읽으니 38,577토큰이고, 지금은 6,633토큰이에요. 줄어든 건 맞지만 95%가 아니라 83%쯤이에요. 10만을 넘는 건 옛 구조에서 참조 파일 14개를 한꺼번에 읽을 때(140,716)뿐이었어요. 그리고 라우터는 v2.1.0의 41줄에서 지금 130줄로 다시 자랐어요. 실제 루프에서는 이 파일 비용보다 회차마다 쌓이는 대화가 훨씬 커서, 스킬 실행의 입력 토큰은 100만 단위였어요.

## 비슷한 도구와 나란히

"숫자를 걸고 에이전트를 반복시킨다"는 도구는 이미 여럿이에요. Fieldbook에서 다룬 것과 이번에 README로 확인한 것을 나란히 놓으면 이래요.

| 도구 | 무엇을 반복하나 | 판정 | 멈추는 조건 | 눈에 띄는 점 |
| --- | --- | --- | --- | --- |
| karpathy/autoresearch | `train.py` 한 파일, 5분 학습 | `val_bpb` 하나 | 사람이 멈출 때까지 | GPU 필요, `git reset`, 기록은 커밋 안 함 |
| uditgoenka/autoresearch | Scope 안 코드, 무엇이든 | Verify 숫자 + Guard | 기본 25회 | 명령 14개, 훅 9개, 오케스트레이터, fork-and-flush |
| davebcn87/pi-autoresearch | pi 에이전트의 실험 도구 | 숫자 또는 여러 목표의 파레토, `checks.sh` | `maxIterations` | MAD로 잡음 대비 신뢰도 표시(권고만), 대시보드, 별 8,558 |
| ralph-loop(claude-plugins-official) | 같은 프롬프트 전체 | 없음(완료 약속 문구) | 기본 무제한, `--max-iterations` | Stop 훅이 멈춤을 막고 같은 프롬프트를 다시 넣음 |
| alchaincyf/darwin-skill | SKILL.md 자체 | 9개 항목 채점 + 실제 실행 블라인드 평가 | 스킬마다 사람 확인 | 스킬을 다듬는 루프, git 되돌리기 |
| google-research/harness2 | 에이전트 하네스 8종 | 정답 없이 행동 대조 | 롤아웃 예산 | 연구용, 비용 큼 |

uditgoenka판은 이 중에서 "무엇이든 숫자로"를 가장 넓게 잡은 쪽이에요. 반대로 숫자의 잡음은 따로 다루지 않아요. pi-autoresearch는 여러 번 잰 값의 중앙 절대 편차(MAD)를 잡음 바닥으로 삼아, 가장 좋은 개선이 잡음의 몇 배인지를 보여 줘요. Lighthouse나 빌드 시간처럼 잴 때마다 흔들리는 지표라면 이 차이가 커요. [claude-plugins-official의 ralph-loop](2026-12-04-claude-plugins-official.html)는 판정 없이 같은 일을 되풀이시키는 도구라 결이 다르고, [harness2](2026-12-06-harness2.html)는 코드가 아니라 하네스를 다듬는 연구 도구예요. darwin-skill은 같은 루프를 스킬 문서에 거는 쪽이에요. 카파시의 X 글을 다른 사람이 규칙 네 개로 옮긴 [karpathy-skills](2026-12-04-karpathy-skills.html)와는 이름만 닮았어요. 그쪽은 코딩 지침 한 장이에요.

## FE 개발자 눈으로 보면

잘 맞는 건 재현되는 숫자예요. 번들 크기는 같은 코드면 같은 바이트가 나와서 2바이트 차이도 믿을 수 있었어요. tsc 오류 수, ESLint 문제 수, 실패 테스트 수도 결정적이라 `:fix`가 깔끔하게 돌았고요. 빌드 결과물 크기, 의존성 수, 접근성 검사기(axe)의 위반 수도 같은 부류예요.

조심할 건 흔들리는 숫자와 속이기 쉬운 숫자예요. Lighthouse 점수, Web Vitals, 빌드 시간은 잴 때마다 달라져서, 한 번 재고 남기는 루프는 카파시 그림의 "시드 바꾸기"처럼 운을 개선으로 남길 수 있어요. 이런 지표는 Verify에서 여러 번 재 중앙값을 내게 하거나, 잡음을 다루는 도구를 함께 쓰는 게 좋아요. 커버리지는 아무것도 확인하지 않는 테스트로도 올라가서 Guard 없이는 위험하고요. 이번 실험이 보여 준 건 Guard가 통과해도 시험하지 않은 동작은 바뀐다는 점이에요. 그러니 루프 전에 `:predict`나 사람이 "이건 그대로여야 한다"는 테스트를 먼저 Guard에 넣어 두는 게 순서예요.

팀에서 들이기 전에 볼 것도 있어요.

- 훅은 모두 기본으로 켜져요. 끄려면 `AR_DISABLE_*` 환경 변수를 하나씩 줘야 해요. 그중 `privacy-block`은 루프가 아니어도 늘 돌아서, 이름에 key나 secret이 든 일반 파일을 열 때도 물어봐요.
- 설치 스크립트는 비대화형 실행에서 묻지 않고 전역 설치로 가요. 프로젝트에만 깔아도 훅 로그와 세션 파일은 홈 폴더와 임시 폴더에 쌓여요.
- 커밋이 많아요. Sonnet 8회 실행만으로 실험 커밋 9개와 Revert 5개, worktree 브랜치 2개, 태그 하나가 생겼어요. 함께 쓰는 브랜치가 아니라 버리는 브랜치에서 돌리고, 결과만 골라 합치는 게 맞아요.
- README 맨 위에 "Sponsored" 표시가 붙은 토큰 판매 서비스 배너가 있고, PayPal 후원 배지와 지은이의 투자 이력 소개도 있어요. 코드에는 그 서비스로 가는 호출이 없었지만, 문서의 숫자 주장(호출당 10만 토큰 등)은 직접 재 보고 받아들이는 게 좋아요.

## 써 보니

### 좋았던 점

- 지시가 다섯 칸으로 정리돼서, 무엇을 재고 무엇을 지킬지 먼저 생각하게 만들어요. Guard 칸 하나로 "숫자만 좋아지는" 상황을 꽤 막아요.
- 회차마다 커밋·Revert·TSV가 같은 모양으로 남아서, 무엇을 시도했고 왜 버렸는지 나중에 읽을 수 있어요.
- `:fix`가 꼼수 없이 오류를 하나씩 줄였고, 판단이 갈린 곳을 따로 적어 줬어요.
- `:predict`와 오케스트레이터 `--dry-run`이 싸고 빨랐어요(각각 $0.014, $0.008). 루프 전에 돌릴 가치가 있어요.
- 설치 스크립트와 오케스트레이터 스크립트에 네트워크 호출이 없고, 오케스트레이터 시험 413개가 함께 있어요.

### 아쉬웠던 점

- 이번 과제에서는 스킬 없이 시킨 것과 결과가 같았고 토큰은 두 배 남짓 더 썼어요. Sonnet은 남은 6회를 26바이트에 썼어요.
- Haiku는 정한 회차를 채우지 않고 멈췄고, 검증 전 커밋 순서를 어겼고, TSV 시각을 지어냈어요. 작은 모델에서는 프로토콜이 느슨하게 지켜져요.
- 위험 명령 훅은 루프 중에만 켜지고 셸 우회에 열려 있어요. `scout-block`은 번들 작업에 필요한 `dist/`까지 막아요.
- "improve"가 분류 스크립트에서 빠져 있는 등 문서와 코드가 어긋난 곳이 있었어요. README의 95% 감소도 실제로는 83%쯤이었어요.
- fork 가지가 끝난 뒤 worktree 브랜치와 incumbent 태그가 저장소에 남아요.

> **주의: 설치 전에 알아 둘 것**
>
> 비대화형으로 `scripts/install.sh`를 인자 없이 돌리면 `~/.claude`에 전역 설치되고 전역 `settings.json`에 훅 9개가 합쳐져요. 프로젝트에만 설치해도 훅 로그는 `~/.claude/hooks/.logs/`에, 세션 상태는 임시 폴더에 쌓여요. 훅은 보안 샌드박스가 아니라고 README가 직접 말해요. 위험 명령 차단은 루프가 돌 때만 켜지고 `find -delete`, base64로 감싼 명령, 파이썬 삭제 같은 우회가 통과했어요. `AR_NOTIFY_WEBHOOK`을 설정하면 세션 종료 알림이 그 주소로 나가요.

## 어디에 써먹을 수 있을까

### 번들 크기 줄일 후보를 버리는 브랜치에서 훑을 때

해 봤어요. 결정적인 숫자라 루프가 잘 돌고, 커밋·TSV가 "무엇이 얼마나 줄였나"의 기록이 돼요. 다만 이번처럼 큰 의존성 두어 개가 전부라면 스킬 없이 시켜도 같아요. 결과는 골라서 따로 합치세요.

### 쌓인 tsc·ESLint 오류를 0으로 만들 때

해 봤어요. `:fix`가 오류 하나에 커밋 하나로 정리해서 리뷰하기 쉬웠고, `any`·`eslint-disable` 같은 덮기는 없었어요. 다만 타입을 넓히는 식의 수정은 기능을 바꾸니 커밋마다 읽어야 해요.

### 의존성을 바꾸기 전에 깨질 동작 목록을 뽑을 때

일부만 해 봤어요. `:predict --depth shallow`가 50초 만에 잘못된 날짜·빈 합계 같은 함정을 찾아 줬어요. 이 목록으로 테스트를 먼저 쓰고 Guard에 넣는 데까지는 해 보지 않았어요.

### Lighthouse 감사 항목을 하나씩 잡을 때

아이디어예요. 작은 지렛대가 많은 일이라 루프 형식이 빛날 수 있어요. 다만 점수가 흔들리니 Verify에서 여러 번 재 중앙값을 내게 해야 하고, 지금 분류 스크립트는 "improve Lighthouse"를 탐색으로 보내니 `Metric:`과 `Verify:`를 직접 적어 클래식 루프로 돌려야 해요.

## 마치며

autoresearch 스킬판은 카파시 루프의 뼈대를 잘 옮겼어요. 숫자 하나, 한 번에 하나, 남기거나 되돌리기, git이 기억이라는 원칙이 명령 파일과 TSV 형식으로 굳어 있고, Guard와 동작 보존 지침이 "숫자만 좋아지는" 일을 꽤 막아요. 이번 실험에서 꼼수는 나오지 않았어요. 하지만 똑똑한 모델은 스킬 없이도 같은 답에 더 싸게 닿았고, 지표와 가드가 통과한 뒤에도 시험하지 않은 동작은 바뀌어 있었어요.

그래서 조건부로 권해요. 결정적인 숫자가 있는 FE 작업을, 함께 쓰지 않는 브랜치에서, Guard에 "그대로여야 하는 것"의 테스트를 먼저 넣고 돌리세요. 루프 전에 `:predict`를 한 번 돌려 그 테스트 목록을 얻는 것도 좋아요. 훅은 편의 기능으로 보고, 보안은 권한 설정과 샌드박스로 따로 챙기세요.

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

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Claude Code 2.1.348, claude-haiku-5-5 · claude-sonnet-5-5 |
| 예제 프로젝트 | React 19, Vite 8.4.4(rolldown), Vitest 5.1.2, TypeScript 5, moment 2 + lodash 4(일부러 넣음). fix 예제는 ESLint 9 + typescript-eslint 추가. `npm install --ignore-scripts`, 설치 스크립트 없음 |
| 실행 횟수와 비용 | 빈 실행 1, 루프 3(Haiku 2, Sonnet 1), 스킬 없이 3, fix 1, predict 1, 오케스트레이터 dry-run 1. 모두 942초, 공개 단가 어림 $1.98. 같은 오류 3번 반복이나 20분 초과는 없었음 |
| 라이선스 · 스타 | MIT · ★ 6,959, 포크 497. 원조 karpathy/autoresearch ★ 102,385(README에 MIT) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/autoresearch`(전체 이력 199커밋), `repos/karpathy-autoresearch`(읽기만) |
| 폴더 밖에 남은 것 | Claude Code가 임시 폴더에 만든 작업 폴더 4개(Sonnet 실행의 비교 스크립트 `oracle.mjs` 2,388B·`check.sh` 537B, 나머지는 빈 폴더). 작업 폴더에 복사해 두고 지웠어요. 훅 로그와 세션 파일은 가짜 HOME과 작업 폴더의 tmp 안에만. 전역 설치, `~/.claude`·`~/.codex`·`~/.agents` 변경, 웹훅은 없음 |
| 이미지 출처 | 원조 진행 그래프: karpathy/autoresearch README의 progress.png. 나머지 그림과 터미널 캡처는 이 실험의 기록으로 직접 그렸어요 |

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
