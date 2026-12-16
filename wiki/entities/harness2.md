---
name: harness2
description: Google Research의 2단계 재귀 에이전트 하네스 최적화 프레임워크(google-research/harness2, v0.1.0, commit 6868817, Apache-2.0, arXiv:2610.14224). 모델 가중치를 고정하고 정답·루브릭 없이 행동 대조(Propose–Probe–Compose)로 OpenCode·Codex의 8종 하네스 트리(프롬프트·가드레일·메모리·도구 안내·스킬·서브에이전트·스크립트·플러그인/훅)를 다듬고 도메인 라이브러리에 누적한다. Answer-Free 하네스 최적화, SurfaceSpec·SCRUB_ENV·Anti-Leak 검증, DSPy·GEPA·OpenEvolve·TextGrad·DGM/Meta-Harness 비교가 필요할 때 읽는다.
aliases: ["google-research/harness2", "Harness²", "Harness2", "harness2-demo", "harness2-bridge", "Recursive Agent Harnessing"]
metadata:
  type: tool
  repo: google-research/harness2
  homepage: https://harness2.github.io
  license: Apache-2.0
  tags: [에이전트, 오케스트레이션, 에이전트 프레임워크, LLM 평가, 워크플로]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-harness2]
  goals: [agent-ops, llm-app, dev-workflow]
  use_when: "법무·재무·복합 오피스처럼 실행 시점에 자동 테스트나 정답이 없는 오픈월드 전문 업무에서 OpenCode·Codex 8종 하네스 트리 전체를 행동 대조로 연마하고 도메인 라이브러리로 누적하거나, `tree.validate()`·`autotrigger()`·`scrub_env()`·Anti-Leak 패턴을 사내 하네스 린터로 차용할 때."
  avoid_when: "학습/검증 데이터셋과 정량 평가 지표가 있고 프로덕션에서 1× 저지연 추론이 필요할 때(DSPy·GEPA), 결정적 벤치마크 점수가 있는 알고리즘 코드 진화(OpenEvolve), 또는 태스크당 4k 롤아웃+3k 개선 세션의 테스트 타임 API 비용·지연을 감당하기 어려울 때."
  install_risk: medium
  cost: "클론 15 MB · `uv venv` 0.01초 + `uv pip install -e '.[render]' pytest ruff` 0.68초(`.venv` 65 MB, 코어 의존성 0) · `pytest` 70/70(73 서브테스트) 27.17초 · `harness2-demo --k 2` 1.28초(28실행·32호출) · 모델 기반 실실행은 태스크당 R=4k 롤아웃 + P=3k 세션(+선택·회고)(1회)"
  evidence: one-run
---

## Current picture

- `google-research/harness2`(v0.1.0, commit `6868817`, Apache-2.0, ★ 27,238, 포크 2,713, 오픈 이슈 205, arXiv:2610.14224)는 모델 가중치를 고정한 채 정답·루브릭 없이 행동 대조(`Propose–Probe–Compose`, Level 1)와 도메인별 경험 라이브러리(Level 2)로 OpenCode·Codex의 8종 하네스 트리를 최적화하는 2단계 재귀 프레임워크다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 파이썬 39개 파일(13,062줄), 코어 런타임 의존성 0개(`dependencies = []`)이며, 병렬(`agg`)·순차(`seq`) 두 모드 모두 `Ledger.assert_identity()`로 태스크당 정확히 `R=4k` 롤아웃과 `P=3k` 개선 세션 항등식을 강제하고, `core/judge.py` 단방향 격리·`BenchPrompts` 5금지어·`leak_globs`·7종 채점기 마커 트립와이어로 평가 오염을 막는다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- Apple M4 Pro(24 GB, macOS 27.2.1, Python 3.12.13)에서 `.[render]`+테스트 설치 0.68초(65 MB), `check_provenance.py` 47/47 체크섬, `ruff check` 0오류, `pytest` 15파일 70/70(73 서브테스트, 27.17초), 무인증 `harness2-demo --k 2` 1.28초(28실행·32호출, 원장 합계 `105.25→85.15`, `35.50→20.25`, 라이브러리 `0→1`)를 직접 검증했다(1회). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 직접 작성한 `verify_engine.py`와 `run_extra_experiments.py`로 `OPENCODE_SURFACE`(24,000자)·`CODEX_SURFACE`(8,000자)·`autotrigger()`·Jinja `StrictUndefined` 4종 차단·`.codex/hooks.json`·`SCRUB_ENV` 21종(3프로필)·Anti-Leak 3중 트립와이어·`k=1..4` 선형 스케일링(`14k` 실행, 0.475s→2.255s)·아티팩트 감사(`Ledger R=8/P=6`, 블라인드 `A→agg1`)·재개 0실행·입력 CSV 변경 선택 무효화(`44ac5f4d3cf91761 != 4a39063f30b30195`→`Total: 160.00`)·1차 문법 오류 재시도(`attempts=2`, `$0.023`, `mean_line_jaccard=0.4444`)·커스텀 `SurfaceSpec`(`dataclasses.replace(CODEX_SURFACE, ...)`)과 `InvoiceAuditAdapter` 사후 격리 채점(`base 0/3→adopted 3/3`, 0.419초)까지 실증했다(1회). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 유료 Vertex AI ADC·클라우드 LLM과 Linux 풀 벤치마크 환경(Docker·Pandoc·Poppler·업스트림 데이터셋)은 실행하지 않아 논문 보고 벤치마크 점수(WorkBuddy-Bench 최대 +11.5점, JobBench +4.5점, LAB 부분 통과율 +11.8%p)와 실제 달러 비용은 미실측이다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 가장 중요한 주의점: Codex 실행기는 `--dangerously-bypass-approvals-and-sandbox`·`--dangerously-bypass-hook-trust`로, `claude_cli` 채널은 `--dangerously-skip-permissions`로 실행되며 네트워크 제한이 기본 OFF라 실제 검증 중 Codex가 Hugging Face에서 `RUBRICS.json`을 내려받은 사례가 문서화돼 있다. WorkBuddy-Bench 업스트림과 파생 러너는 영토 제한 커스텀 Tencent 라이선스를 따른다. [[cautions-medium-2]] 237번, [[cautions-low-2]] 502번. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 정답·자동 검증기가 없는 오픈월드 전문 업무에서 OpenCode·Codex 8종 하네스 트리를 비동기로 연마하거나, `tree.validate()`·`autotrigger()`·`assert_jinja_safe()`·`scrub_env()`·Anti-Leak 방벽을 사내 하네스 린터·평가 프레임워크로 차용할 때 추천한다(1회 실측: 0.68초 설치, 70/70 테스트, `harness2-demo` 및 `verify_engine.py` 전 항목 통과). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- (판정) 학습 데이터와 평가 지표가 있고 프로덕션 1× 저지연 서빙이 중요하면 DSPy 또는 GEPA, 결정적 벤치마크 코드 진화는 OpenEvolve, 샌드박스 기반 에이전트 소스코드 자체 진화 연구는 Darwin Gödel Machine(DGM)·Meta-Harness가 더 적합하다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- (판정) install_risk medium: 코어 패키지는 의존성 0개·Apache-2.0으로 가볍고 `SCRUB_ENV` 21종 비밀값 제거를 기본 제공하지만, Codex 실행기의 샌드박스·승인·훅 신뢰 우회 플래그, `claude_cli`의 `--dangerously-skip-permissions`, 네트워크 무제한(루브릭 다운로드 실사례), `harness2-bridge --host 0.0.0.0` 노출과 WorkBuddy-Bench의 영토 제한 라이선스를 반드시 통제해야 한다. [[cautions-medium-2]] 237번, [[cautions-low-2]] 502번. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## What it is

- Level 1(Task-Level Recursion, `harness2/core/recursion.py`): 기본 하네스 `k`회 실행 뒤 전체 궤적·산출물을 `context/` 파일로 제공하고, `INV`(절차·도구·스크립트) `k`개와 `DOM`(실무 지식·스킬) `k`개 후보를 프로브(`2k`)해 행동 대조로 최종본 `k`개(`agg1..aggk` 병렬 또는 `c1..ck` 순차)를 합성한다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- Level 2(Harnessing-Level Recursion, `harness2/core/library.py`·`selection.py`): 채택 후 `reflect_adoption()`이 `<experience>`(`cue`·`lesson`·`evidence`·`confidence`)와 `edits.md`를 추출해 채택 하네스 전체 파일 트리와 함께 도메인 `INDEX.md`에 저장하며, `schedule.run_domain()`이 `lib.retain(task_ids[:i-1])`로 과거 태스크만 노출한다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- `SurfaceSpec`(`harness2/core/tree.py`): OpenCode(`OPENCODE_SURFACE`, 상시 4파일 24,000자, `skills/`·`sub_agents/`·`scripts/`·`plugin/*.ts`, 3종 설치 모드 `workspace_agents_md`·`home_dir_jinja`·`workspace_config`)와 Codex(`CODEX_SURFACE`, 단일 `AGENTS.md` 8,000자·빈 파일 금지, `.agents/skills/`·`.codex/hooks.json`, `codex_root`)를 데이터 명세 하나로 추상화했다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 컨텍스트 비용 사다리(`harness2/core/prompts.py`): 상시 텍스트로 인한 출력 토큰 고갈을 막기 위해 `Skill(온디맨드) → Script(.py) → Subagent → Plugin/Hook → Always-on(최후 수단)` 순의 우선순위를 강제하고, 검증 실패 시 1차 시도의 표면 내 편집을 유지한 채 피드백 포함 1회 재시도를 수행한다(커밋 `aa02dbc`). [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## How to run

- 로컬 무인증 데모(모델 키·Docker 불필요): `git clone https://github.com/google-research/harness2.git && cd harness2 && uv venv --python 3.12 .venv && source .venv/bin/activate && uv pip install -e '.[render]' && harness2-demo --output runs/demo --k 2`. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 무결성·린트·단위 테스트: `.venv/bin/python scripts/check_provenance.py && .venv/bin/ruff check harness2 tests scripts && .venv/bin/pytest -v`. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 모델 기반 벤치마크(Linux, Python 3.12, Node 20+, Vertex AI `gcloud` ADC, LAB은 Pandoc/Poppler, WB는 Docker 필요): `harness2-setup lab --dry-run` 확인 후 `harness2-setup lab && harness2-check --bench lab && harness2 --bench lab --k 1 --mode parallel --only-domains antitrust-competition --max-tasks 1 && harness2-judge --bench lab --k 1 --mode parallel && harness2-report --bench lab --k 1 --mode parallel`. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## Observed results

- 설치·정적·단위 테스트(Apple M4 Pro 24 GB, macOS 27.2.1, Python 3.12.13, `uv 0.11.26`): 클론 15 MB, `uv venv` 0.01초, `uv pip install -e '.[render]' pytest ruff` 0.68초(`.venv` 65 MB), `check_provenance.py` 47/47 체크섬 통과, `ruff check` 0오류, `pytest` 15파일 70/70(73 서브테스트, 27.17초) 통과(1회). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- `harness2-demo --k 2`(1.28초, 2태스크 `ledger-1`·`ledger-2`, 병렬+순차 동시): 28실행·32에디터 호출, `scripts/summarize.py`의 `if amount > 0` 버그를 자동 제거해 `ledger-1` `105.25→85.15`, `ledger-2` `35.50→20.25` 교정, 도메인 라이브러리 항목 `0→1` 축적(`INDEX.md`, `EXPERIENCE.md` 생성 확인)(1회). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 엔진 심층 검증(`verify_engine.py`, 1회): `OPENCODE_SURFACE`(24,000자) 및 `CODEX_SURFACE`(8,000자) 상한 거부, 미트리거 스킬 거부→`autotrigger()` `guardrails.md` 자동 보강, Jinja `StrictUndefined` 4종 위반 차단, Python 문법 오류·누락 스크립트 거부, Codex `.codex/hooks.json` 스키마 검증, 대문자 스킬명(`variant_A`) 오프-서피스 거부, `SCRUB_ENV` 21종 제거(모델 제공자 키만 보존), `BenchPrompts` 5금지어 차단, `RUBRICS.json` 글롭 차단, `"pass_rate"`·`deterministic_eval_summary` 채점기 마커 트립와이어 작동 확인. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 예산 스케일링·아티팩트 감사·커스텀 어댑터(`verify_engine.py`, `run_extra_experiments.py`, 1회): `k=1..4` 실행 수 `14k`(14→28→42→56회), 편집기 호출 `16→32→44→56회`, 실측 시간 `0.475s→0.971s→1.591s→2.255s`로 선형 증가; 아티팩트 감사에서 `always_on_chars=62`(델타 0)·`Ledger R=8/P=6`·블라인드 선택 `id_map={'A': 'agg1', 'B': 'agg2'}` 확인; `k=2` 재실행 시 0실행 `skipped`, CSV 변조(`44ac5f4d3cf91761 != 4a39063f30b30195`) 시 `ledger-1`만 14회 재실행(`Total: 160.00`); `inv1.a1` 문법 오류→`inv1.a2` 피드백+편집 보존 재시도(`attempts=2`, `$0.023`, `mean_line_jaccard=0.4444`); 커스텀 `InvoiceAuditAdapter` + `dataclasses.replace(CODEX_SURFACE, always_on_max=6000, hooks_file='.audit/hooks.json')` 실실행 0.419초(16실행·16호출, `autotrigger` 자동 삽입, `core.judge.judge_selections` 격리 채점 `inv-q1`/`inv-q2` `0/3→3/3`, `validate_tree` 누락 스크립트 차단). [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## Limits and gotchas

- 테스트 타임 비용이 크다: 최소 `k=1`도 태스크당 4롤아웃+3개선+1회고(8세션), `k=2`는 8롤아웃+6개선+1선택+1회고(16세션)가 돌아 실시간 요청보다 비동기 고가치 업무나 오프라인 하네스 발굴에 적합하다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 컴포넌트 이름은 `tree.py:37`의 `[a-z0-9][a-z0-9_\-]*` 소문자 규칙을 따라야 하며 대문자가 섞인 스킬(`variant_A`)은 표면 밖 파일로 거부된다. 또한 `SurfaceSpec.name`은 `core/prompts.py`가 `'codex'`·`'opencode'` 두 값만 허용해 임의 이름(`custom_audit`)은 `ValueError`가 나므로 `dataclasses.replace(CODEX_SURFACE, ...)`로 파생해야 한다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 공식 벤치마크 실행 경로(`harness2-setup`, `harness2-check`, WorkBuddy 라우팅)는 Linux·Python 3.12·`gcloud` Vertex AI ADC·벤치마크별 Pandoc/Poppler/Docker에 결합돼 있고, 내장 웹 UI 없이 `runs/` 파일 트리와 CLI 리포트만 제공한다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 유료 Vertex AI 실호출 및 WorkBuddy·JobBench·LAB 풀 벤치마크 점수는 이번 검증에서 직접 재지 않았다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## Security and privacy

- 방어 장치: `SCRUB_ENV`(21개 비밀 환경변수)로 `GITHUB_TOKEN`, `AWS_*`, `SLACK_BOT_TOKEN`, `JIRA_API_TOKEN`, 채점기·타사 API 키를 서브프로세스에서 제거하고 해당 모델 제공자 키만 통과시키며, `OPENCODE_PERMISSION`으로 작업 디렉토리 밖 접근을 거부하고, 4중 Answer-Free 방벽으로 채점기 유출을 차단한다. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 주의점(medium): Codex 실행기는 `--dangerously-bypass-approvals-and-sandbox`·`--dangerously-bypass-hook-trust`로, `claude_cli` 채널은 `--dangerously-skip-permissions`로 동작하며, 네트워크 제한이 기본 OFF여서 검증 중 Codex가 Hugging Face에서 `RUBRICS.json`을 내려받은 사례가 `docs/EXPERIMENTS.md`에 기록돼 있다. `harness2-bridge --host 0.0.0.0`은 모든 인터페이스에 LiteLLM 프록시를 연다. [[cautions-medium-2]] 237번. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 주의점(low): `SCRUB_ENV` 때문에 외부 토큰이 필요한 커스텀 하네스 스크립트가 실패할 수 있고, WorkBuddy-Bench 업스트림(`Tencent/workbuddy-bench`) 및 파생 러너·패치는 영토 제한 포함 커스텀 Tencent 라이선스를 따른다. [[cautions-low-2]] 502번. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## Use cases

- OpenCode·Codex 사내 하네스 CI 린터(`tree.validate()`·`autotrigger()`·`assert_jinja_safe()`·`scrub_env()`)로 독립 차용(`verify_engine.py` 실증). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- 자체 에이전트 평가·개선 루프에 채점기 유출 트립와이어(`GRADER_VERDICT_MARKERS`)와 `runmark.inputs_fingerprint()` 선택적 캐시 무효화 패턴 적용(`verify_engine.py` 실증). [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- `dataclasses.replace(CODEX_SURFACE, ...)`와 `BenchmarkAdapter`·`validate_tree()`·`core.judge` 격리 채점으로 사내 전용 업무(재무 인보이스 감사 등)에 2단계 재귀를 연동(`InvoiceAuditAdapter` 로컬 실증, `0/3→3/3`)하고, 대표 태스크에서 수확한 하네스만 프로덕션에 1× 비용으로 배포. [source: 2026-12-06-harness2 | as-of: 2026-12-06]

## Related

- [[codex]], [[claude-code]], [[agents-md]], [[agent-skills]], [[llm-evals]], [[litellm]]. [source: 2026-12-06-harness2 | as-of: 2026-12-06]
- [[autoresearch]] — 대상이 다르다: harness2는 에이전트 하네스를, autoresearch는 지표 하나를 걸고 코드를 반복해 다듬는다(카파시 autoresearch 루프의 스킬판). [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
