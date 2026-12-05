---
name: pocket-tts
description: 공식 프리셋으로 CPU 음성을 합성하는 Kyutai 모델. 실제 첫 PCM·총 시간·길이·구두점·언어와 반복 재현의 경계를 볼 때 읽는다.
aliases: [Pocket TTS, pocket-tts, kyutai-labs/pocket-tts, alba]
metadata:
  type: tool
  repo: kyutai-labs/pocket-tts
  homepage: https://kyutai.org/pocket-tts
  license: MIT
  tags: [AI, 음성 합성]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-pocket-tts]
  goals: [llm-app]
  use_when: "공식 프리셋과 자작 문장으로 로컬 영어 안내 음성을 만들고 실제 파일·준비·생성 시간을 나누어 검토할 때."
  avoid_when: "한국어 정확도·비트 동일성·무제한 길이·동시 요청·실제 청취 지연을 이 결과만으로 보장해야 할 때."
  install_risk: medium
  cost: "clone3.8MB·venv823MB·격리HF231MB·WAV2.9MB, 초기load7.273s/preset2.205s(1회), 유료API0"
  evidence: one-run
---

## Current picture

- 고정소스a228e828a41fc919ebc7db15fbb367ea7fc3c35e·패키지4.0.1, Python3.12.13·torch2.15.0, Apple M5 Pro·48GiB·CPU intra-op2/inter-op1에서 실행했다. GPU/MPS·양자화는 안 썼다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 공식alba·english 기본모델의 공개 no-cloning fallback을 읽었고 has_voice_cloning=false, parameters109,501,826이었다. 개인녹음·실제사용자음성·custom clone은 없었다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 자작문장7사례의 실제PCM16 mono24kHz WAV와원문·청크·시간·hash를 공개했다. 한국어입력의WAV생성은한국어지원판정이아니다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 짧은첫문장 firstPCM43.72ms/총0.165s/오디오2.00s, 반복20.65ms/0.138s였다. 626자긴글은4텍스트청크·31.60s오디오/2.045s생성이었다. 각조건1회이며 준비·실제청취지연을제외했다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 같은seed42의두짧은WAV는48,000샘플이지만70개샘플이최대1 PCM단위달랐다. 빈문장ValueError, korean모델FileNotFoundError를 확인했다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]

다른 섹션: Verdict, How to run, Observed boundaries, Security and licenses, Limits.

## Verdict

- (판정) 조건부: 로컬영어안내의CPU스트리밍·WAV·offline CLI는확인했다. 언어정확도·청취지연·무제한길이·동시서비스는별도검증한다. 라이선스·다운로드범위는 [[cautions-medium-2]] 495번을 본다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]

## How to run

- `site/examples/pocket-tts-replay/README.md`의고정SHA·requirements로작업가상환경을준비한다. `replay.py --out <new-empty-dir>`는가짜HOME/HF_HOME/TMP·제한PATH·no implicit token·telemetry opt-out과공식alba만쓴다. `verify.py`는공개저장관측WAV를다시열어검사한다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 실제weights revision a7056f505a4a8ca72d8b5fb1440071d6f1a35739, preset0fc18535ef60b43603130f82832a2b6dbbe6b04b, tokenizer00eac05ed3d16bdc3f6b5d598874019c34a89214. blobhash와전체의존성을공개했다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]

## Observed boundaries

- 첫model load7.273s/preset2.205s는빈HF캐시1회이며Python import는제외했다. 첫PCM은첫generator yield로스피커음절·브라우저/네트워크지연이아니다. RTF=생성시간/오디오길이다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 구두점없는입력은첫대문자·끝마침표로바뀌었고Dr./3.14는한텍스트청크였다. 구두점pair는대소문자도달라구두점만의효과를분리하지않았다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 긴626자는기본50토큰분할목표로4텍스트청크·312 PCM청크였다. text/PCM청크단위는다르며이입력으로무제한을입증하지않았다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 영어모델한국어33자는16.08s WAV를만들었지만지원목록에한국어없음·korean모델config오류였다. 다른공식언어는문서로만확인했다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 공개7WAV의유한값·RMS>0·clipping0·sample/hash검사PASS, 30sdeadline미도달이다. ASR/WER·내용정확도·자연스러움평가는아니다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 별도offline캐시CLI exit0·wall1.868s, 내부로그1.920s오디오/144ms생성이다. CLI는seed42를설정하지않아Python출력과동일파일비교가아니다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]

## Security and licenses

- 코드MIT/weights CC BY4.0/alba음성Alba MacKenna CC BY4.0출처를구분했다. 공식프리셋을쓴AI합성으로표시하며타인녹음복제·실제발화제시는하지않았다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 첫모델·토크나이저·프리셋다운로드는HF를사용한다. 키·로그인·계정·권한변경없음, 준비후offline CLI성공이다. loader의원래요청예외는기록되지않아HTTP상태를추정하지않았다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
- 서버·오디오재생장치·GPU는띄우지않았다. 소스의stream메서드는thread-safe하지않으며동시서비스는미검증이다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]

## Limits

- 실제청취지연·ASR/WER·청취자품질·다른언어/모델·무제한길이·동시사용·실제음성복제는미검증이다. 파형·속도·파일존재를정확한발음판정으로쓰지않는다. [source: 2026-12-06-pocket-tts | as-of: 2026-12-06]
