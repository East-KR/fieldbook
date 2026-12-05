---
name: deepseek-harness
description: deepseek-harness의 실제 설정 덤프와 Cordis 자작 플러그인 실행. config 교체·상태·오류·산출물 경계와 모델 미검증 범위를 볼 때 읽는다.
aliases: [DeepSeek Harness, dsh, "@deepseek-ai/dsh"]
metadata:
  type: tool
  repo: deepseek-ai/deepseek-harness
  homepage: https://deepseek.com/harness
  license: MIT
  tags: [AI, 에이전트, 플러그인]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-deepseek-harness]
  goals: [dev-workflow, agent-ops]
  use_when: "모델 없이 설정 조합과 작은 자작 플러그인의 의존성·시작 오류를 시험할 때."
  avoid_when: "이 최소 실행기 실험으로 모델 자율 개발·제공자 호환성·OS 격리·장기 운영을 보장해야 할 때."
  install_risk: medium
  cost: "npm 654 packages 약 1분(1회), runtime741880KiB·Node204220KiB, 모델/유료API0회"
  evidence: one-run
---

## Current picture

- dsh `0.2.3-alpha.4` 설정 CLI와 같은 설치의 Cordis 최소 실행기를 실행했다. 자작 JSON·문서 정리이며 모델 도구 선택·자동 수정 성과가 아니다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 읽은 SHA `da0d9842537f4ce472691d53ad9467eaa5a0b0a8`와 npm release는 별도로 식별했다. npm metadata에 gitHead가 없어 바이트 동일성을 확정하지 않았다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- check는 2파일 변경 예정·실제0, write는 실제2, repeat는 예정0·실제0이었다. 소비자를 먼저 등록해도 inject 의존성이 준비되면 완료했다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 서비스 누락·잘못된 config·깨진 JSON은 보고 파일 없음·입력 해시 유지·exit0이었다. PENDING/FAILED 상태와 fiber.await() 오류를 함께 읽었다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## Verdict

- (판정) 조건부: 설정·작은 플러그인 계약 실험에는 쓸 만하다. 모델 자율성·제공자 연결·승인·격리·HMR·장기 세션은 미검증이다. 설치·권한 경계는 [[cautions-medium-2]] 498번을 본다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## How to run

- `site/examples/deepseek-harness-replay/README.md`의 공개 npm lock으로 작업 runtime에 `npm ci --ignore-scripts --no-audit --no-fund`를 실행한다. 기존 사용자 설정은 사용하지 않는다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- Node24.22.3/macOS arm64를 실행했다. engines는 `^24.22.3 || >=26.13.1`이며 기존 Node22.23.3/24.18.0은 사용하지 않았다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- `python3 -I site/examples/deepseek-harness-replay/replay.py --node "$NODE_BIN/node" --runtime "$RUNTIME" --out "$NEW_RUN"`은 새 빈 output·가짜 HOME/DSH_HOME/TMPDIR와 credential 없는 환경을 사용한다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- `verify.py`만 실행하면 보존 관측을 검사하고 `--run "$NEW_RUN"`은 새 출력의 해시·상태·설정·오류를 검사한다. 모델 품질 검증기는 아니다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## Observed results

- `--dump-config-schema`만 주면 profile 필요 exit1이다. headless를 붙이면 유효 JSON을 출력하지만 `x-cordis.complete=false`와 transform callback warning 때문에 exit1이다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- agent-instructions의 기본 maxBytes65536은 patch one128·two256으로 바뀌었다. 두 번째 config 전체 교체로 앞서 명시한 instructionFileCandidates FIXTURE.md가 덤프에서 사라졌다. 모델 입력 적용은 미검증이다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- write=false 기본 검사에서 두 입력 hash가 유지됐다. write=true는 JSON a/z 정렬·indent2·끝 newline과 문서 CRLF→LF·줄 끝 공백 제거를 실행했다. 반복은 같은 두 입력에서 변경0이었다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 서비스 제공자 누락은 consumer PENDING, `indent: wide`는 formatter FAILED/consumer PENDING, `{oops`는 consumer FAILED였다. 최소 실행기의 exit0을 전체 dsh headless 정책으로 일반화하지 않는다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 공개 `fiber.await()`에서 `$.indent expected number but got wide`와 `Expected property name or ... in JSON` 시작 오류를 읽었다. 상태0=PENDING/2=ACTIVE/3=FAILED를 구현과 대조했다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## Limits and gotchas

- 두 파일의 변환 계획을 모두 계산한 뒤 쓰는 원본 유지 동작은 자작 formatter 구현이다. Cordis transaction·rollback이나 쓰기 도중 I/O 오류의 원자성을 보장하지 않는다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- Markdown 줄 끝 두 칸의 줄바꿈 의미가 있는 문서에는 샘플 규칙을 그대로 적용하면 안 된다. 고정 두 입력 결과를 모든 문서·JSON 품질로 일반화하지 않는다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 같은 정리 과제만 필요하면 독립 스크립트가 더 적은 구성으로 끝난다. 이번 비교는 서비스 주입·설정 조합이며 다른 코딩 에이전트 성능 순위가 아니다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## Security and privacy

- 개발자 미리보기다. 공식 SAFETY는 OS 자원 접근과 격리 한계를 설명한다. 자작 플러그인도 OS 사용자 권한이며 fake HOME·고정 파일 목록은 sandbox가 아니다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- 소스 root postinstall의 lefthook은 실행하지 않았다. npm ignore-scripts를 사용했다. native-addon loader는 패키지 모듈을 fake TMPDIR에 추출했다. 서버·계정·키 검색·기존 세션 접근은 하지 않았다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
- (문서) 기본 DeepSeek 제공자는 DEEPSEEK_API_KEY를 참조하고 호환 API 제공자 설정도 있다. 실제 제공자 연결·키·모델 호출은 하지 않았고 로컬 모델 지원 불가라는 판정도 내리지 않았다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]

## Related

- [[agent-skills]]와 혼동하지 않는다. 이 글의 Cordis 플러그인은 JavaScript 실행·서비스 주입을 하는 구성 요소다. 기존 에이전트의 스킬·설정을 설치하거나 변경하지 않았다. [source: 2026-12-06-deepseek-harness | as-of: 2026-12-06]
