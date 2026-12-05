---
name: skillopt
description: SkillOpt의 자연어 스킬 편집 구조와 Sleep mock 채택 흐름과 qwen3:8b 실제 편집 실패·gate 경계를 확인할 때 읽는다.
aliases: ["microsoft/SkillOpt", "SkillOpt-Sleep", "skillopt-sleep"]
metadata:
  type: tool
  repo: microsoft/SkillOpt
  homepage: https://microsoft.github.io/SkillOpt
  license: MIT
  tags: [AI×FE, 에이전트 스킬]
  status: partly-tried
  last_verified: 2026-12-05
  sources: [2026-12-05-skillopt]
  goals: [skill-authoring, agent-safety]
  use_when: "합성 고정 입력으로 스킬 변경·검증 분리·보류 과정을 비용 없이 먼저 살펴볼 때."
  avoid_when: "mock·수동 규칙의 성공을 자동 최적화 성능으로 인용하거나 작은 로컬 실패를 모든 모델로 일반화할 때."
  install_risk: medium
  cost: "qwen3:8b 정상 연결 13회·입출력2664토큰·호출합9833ms(1회); 진단11회·수동대조6회는 별도, 유료API0"
  evidence: one-run
---

## Current picture

- 0.2.0 소스에서 연구 경로는 모델 가중치 대신 자연어 스킬을 편집하며 `best_skill.md`를 배포 산출물로 설명한다. 연구 trainer 전체는 실행하지 않았으며 Sleep mock CLI와 사용자 작성 로컬 Backend 연결을 시험했다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 공식 researcher mock 과제 12개의 점수 출력은 `0.3333 -> 1.0`, 편집 2개, `gate blocks harmful edit: True`, 토큰 출력 0이었다. 고정 규칙의 재현이며 실제 모델 개선은 아니다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 합성 CLI에서 훈련·검증 내용이 겹치면 `reject_unverified`, 분리하면 `accept_new_best`였다. 둘 다 `0.0 -> 1.0` 점수를 출력했다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 보강의 실제 qwen3:8b 편집은 검증0→0으로 reject였고 test2개도 전후0점이었다. 사람의 명시적 규칙 대조6/6은 학습 성과가 아니다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 다른 섹션: Verdict, How to run, Observed results, Limits and gotchas, Security and privacy, Related, Deeper reproduction. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Verdict

- (판정) 검증 과제의 분리와 변경안 검토를 배우는 조건부 후보다. was 실제 LLM 실험 미실행 until 2026-12-05, per 2026-12-05-skillopt; 보강의 qwen3:8b 작은 자동 편집은 val0→0으로 거절됐다. 논문 성능 재현으로 인용하지 않는다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- (판정) real backend는 모델 호출 비용·세션 내용 전송을 수반할 수 있다. 관련 주의는 [[cautions-patterns]]의 mock과 dry-run 비용 경계 항목이다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## How to run

- `PYTHONPATH=repos/skillopt python3 -m skillopt_sleep --help`와 `python3 -m skillopt_sleep.experiments.run_experiment --persona researcher --backend mock --assert-improves`를 가짜 HOME과 정리된 환경에서 실행했다. 최종 실험은 Python 3.14.7이었다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- CLI `run --backend mock --tasks-file <synthetic.json> --target-skill-path SKILL.md`는 작업 폴더 테스트 프로젝트만 사용했다. `adopt`·예약 작업·플러그인 설치는 실행하지 않았다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Observed results

- 훈련 2개·검증 2개에서 ID가 달라도 내용이 같으면 최종 `accepted: false`였다. 질문과 정답을 분리한 mock 입력은 `accepted: true`, 승인 편집 1개였다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 승인된 run은 `proposed_SKILL.md`와 보고서·진단·evidence·manifest를 staging에 남겼다. `adopted: false`였고 live `SKILL.md`에는 새 규칙이 없었다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 연구 gate 함수를 파일에서 직접 로드해 current·best 0.5와 후보 0.7·0.5·0.3을 넣었다. 각각 `accept_new_best`, `reject`, `reject`였다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Limits and gotchas

- MockBackend는 태그의 규칙 문장이 있으면 정답을 출력하는 고정 구현이다. 이 mock 결과는 LLM의 규칙 발견·일반화·실제 작업 성공 근거가 아니다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 시스템 Python 3.9에서 연구 패키지 import는 `dataclass() got an unexpected keyword argument 'slots'`로 실패했다. Python 3.14.7에서 gate 파일을 직접 로드했으며 연구 패키지 전체 설치·훈련은 하지 않았다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Security and privacy

- 공식 mock 예제와 CLI를 네트워크·자식 프로세스 연결을 거절하는 래퍼로 실행했고 시도 0이었다. 가짜 HOME·TMPDIR와 합성 입력만 썼으며 실제 세션 harvest는 하지 않았다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 공식 문서는 real backend의 `dry-run`도 제공자 호출과 비용을 쓴다고 설명한다. 이번 mock의 무료 결과와 분리해 읽는다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Related

- [[agent-skills]]의 자연어 지침을 개선하는 실험 도구로 볼 수 있으나 에이전트 설정에 자동 설치하지 않았다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]

## Deeper reproduction

- 공개 site/examples/skillopt의 mock_flow.py는 train/val/test 각2개와 가짜 HOME으로 중복거절·분리승인·staging·폐기용 프로젝트 adopt·재실행을 재현한다. 채택파일은 proposed_SKILL과 일치했고 backup이 남았으며 재실행은1→1/새편집0이었다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 고정점수 제어에서 val [0,1,0]→[1,0,1]은 평균이1/3→2/3로 개선돼 gate_no_regression=false일 때 승인됐지만 true면 개별회귀로 거절됐다. 실제 모델 성능이 아니다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- learned 표식 밖 replace는 applied0/unmatched1로 수동 문장을 보존했다. 로컬 어댑터의 초기 앵커 진단은 정상 모델 실험 수치와 분리했다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 기존 Ollama0.32.5의 qwen3:8b Q4_K_M을 http://127.0.0.1:11434로만 호출하는 Fieldbook Backend를 작성해 SkillOpt의 consolidate/replay/gate에 연결했다. 내장 Ollama backend 검증이 아니다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 실제 합성 분류6개는 train2/val2/test2로 나눴고 전체 응답의 JSON 파싱과 정확한 kind/risk를 채점했다. 자연어 초기정책의 실제 자동편집은 JSON계약을 못 고쳐 val0→0/reject, 최종선택 스킬의 test도 전후0/2였다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 정상 로컬 연결은13회·입출력2664토큰·호출합9833ms였고 temperature0/seed42/think=false/출력상한256을 사용했다. 최초 앵커진단11회와 수동대조6회는 별도다. 한 번의 워밍 상태 관측이며 일반 속도/비용 수치로 쓰지 않는다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
- 수동으로 작성한 명시적 JSON 정책은 같은6개에서6/6이었다. 학습된 스킬이 아니고 자동편집 실패를 성공으로 바꾸지 않는다; 실제모델 스킬의 운영 채택은 하지 않았다. [source: 2026-12-05-skillopt | as-of: 2026-12-05]
