---
name: datasette-video-advent-ffmpeg
description: Simon Willison의 Datasette 비디오 어드벤트 캘린더 25일 회고(2026-12-29)에서 확립된 코딩 에이전트(Codex GPT-6.3 Astra · Claude Code Claude Opus 5.6) + MacWhisper SRT + 컨택트 시트·파형 우회 + ffmpeg 컷편집·2-Pass loudnorm + video-transcript-page 스킬 파이프라인과 5대 ffmpeg 모드 실측 벤치마크 및 6종 생태계(Descript·LosslessCut·HyperFrames·AI Motion Studio·Nanolize) 비교.
aliases: ["Datasette video advent calendar", "video-transcript-page", "simonw/skills", "에이전트 ffmpeg 영상 편집", "reusemac"]
metadata:
  type: concept
  repo: simonw/skills
  homepage: https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/
  license: Apache-2.0
  tags: [영상, 에이전트, 워크플로, 에이전트 스킬, AI, 성능]
  status: tried
  last_verified: 2026-12-30
  sources: [2026-12-30-datasette-video-advent-ffmpeg]
  goals: [dev-workflow, ui-design]
  use_when: "오픈소스 데모, 릴리스 워크스루, 기술 스크린캐스트 원테이크 녹화본(MP4+SRT)에서 말실수·무음·창 전환을 코딩 에이전트와 ffmpeg로 프레임 정확 컷편집하고, -14 LUFS 마스터링과 화자 육성 기반 주석 트랜스크립트 HTML(video-transcript-page)까지 자동 발행할 때."
  avoid_when: "멀티캠 색보정·화려한 B-roll·정교한 키프레임 줌 연출이 핵심인 상업 영상 편집(Premiere·DaVinci Resolve 적합), 또는 촬영본 없이 코드로 2D/3D 모션 영상을 100% 결정적으로 생성할 때([[hyperframes]]·[[nanolize]] 적합)."
  install_risk: low
  cost: "FFmpeg·MacWhisper·reusemac 로컬 무료 + 기존 코딩 에이전트 구독/API 소액 · 67.57초 720p30 원테이크 실측: filter_complex 1.01s(1.40 MB), +2-Pass loudnorm 2.26s(1.41 MB) · Simon 5분 데모 제작 최소 ~30분"
  evidence: one-run
---

## Current picture

- Simon Willison은 2026-12-29 회고(Datasette video advent calendar retrospective)에서 12월 1~25일 25편(본인 22편 + Alex Garcia 3편, 총 2시간 16분, 20,164회 조회·평균 807·중앙값 647)의 기술 데모를 발행하며 5분 영상을 최소 30분 만에 완성하는 원테이크(10~20분) + Descript Studio Sound + MacWhisper SRT + 코딩 에이전트(Codex GPT-6.3 Astra · Claude Code Opus 5.6) + `ffmpeg` 편집 + `simonw/skills/video-transcript-page` 발행 흐름을 공개했다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 네이티브 오디오 입력을 지원하는 GPT-6.3 Astra와 달리 오디오 입력이 없는 Claude Opus 5.6도 `showwavespic` 파형 PNG 비전 분석, Python 오디오 분석, `tile=3x5` 컨택트 시트 조합으로 동등 이상의 편집 품질을 냈으며, 마지막 날 Descript 크래시로 화면 녹화가 유실됐을 때 로컬 캐시 복구와 Apple Silicon용 로컬 음성 정제(`Timmy6942025/reusemac`, NVIDIA RE-USE)까지 완수했다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 저장소 밖 격리 환경(Apple Silicon macOS · `ffmpeg 8.1.1`)에서 말실수 2건·데스크톱 전환·무음 5구간·GOP 3.0초(23 IDR 키프레임)를 담은 67.566초 결정론적 테스트 영상(2.988 MB, -20.92 LUFS, 목표 유지 33.333초 1,000F)으로 5개 `ffmpeg` 파이프라인을 직접 실측했다(1회). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 실측 결과: `-c copy`(0.062s)는 키프레임 스냅으로 삭제 화면 89/1,084F(SILENCE 84 + FLUB 5, +2.721s, A/V 64.0 ms)가 누출됐고, `silencedetect` 단독(1.433s)은 말실수 426F + 키보드 타건 중 창 전환 133F 등 총 592/1,590F(37.2%)를 놓쳤으며, MPEG-TS 수제 Smart-Cut(3.039s, 63.0% 복사)은 경계 반올림으로 667.0 ms A/V 드리프트(22F 중복)가 발생했다. 반면 SRT 기반 `filter_complex` + 15ms `afade`(1.010s)는 누출 0/1,000F·길이 오차 0.000s·A/V 0.01 ms·용량 -53.1%(1.402 MB)·스플라이스 팝 -68.6~-79.6% 억제를, 2-Pass `loudnorm`(2.261s)은 `-20.92 → -14.14 LUFS`(TP `-1.35 dBTP`)와 `edited.srt` 자동 시프트·고유명사 교정을 달성했다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 주의: 2-Pass `loudnorm`은 내부 192 kHz 패딩(+67.0 ms)을 남기므로 `-shortest`(8.0 ms 보정)를 함께 써야 하며, macOS 기본 Homebrew `ffmpeg 8.1.1`에는 `drawtext`·`libass`가 없어 무라벨 컨택트 시트(`contact_sheets.py`)와 사이드카 SRT를 써야 한다([[cautions-medium-3]] 601번, [[cautions-low-3]] 602번). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) 기술 스크린캐스트·제품 데모를 꾸준히 발행하는 개발팀·오픈소스 메인테이너에게 즉시 도입을 권장한다(1회 실측). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- (판정) 녹화·초기 잡음 정제는 OBS+`reusemac`(또는 Descript), 2D 모션 타이틀·차트는 [[hyperframes]], 3D·셰이더 컷은 [[nanolize]], 도구 라우팅·라이선스 가드레일은 [[ai-motion-studio]], 촬영본 컷편집·`-14 LUFS`·주석 HTML 발행은 Agent+FFmpeg+`video-transcript-page`로 분담하는 하이브리드 구성을 권장한다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- (판정) install_risk low: 로컬 `ffmpeg`와 5개 순수 Python 스크립트(`video-transcript-page`) 기반으로 외부 업로드·텔레메트리가 없으며, `fetch.py`도 `yt-dlp --remote-components` 실행을 명시적으로 금지한다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## What it is

- **원테이크·SRT·에이전트 편집 패턴:** 10~20분 단일 테이크로 녹화(실수 시 침묵 후 재시도, 창 전환 시 침묵) → Studio Sound 또는 `reusemac` 잡음 정제 → MacWhisper `.srt` 생성 → 지속 대화 세션에서 Codex/Claude Code에 MP4+SRT 전달 → `ffmpeg` 컷편집·`edited.srt` 교정. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- **`simonw/skills/video-transcript-page` 스킬:** `fetch.py`(단일 `en-orig` 트랙), `captions.py`(끝 시각 대조), `contact_sheets.py`(5초 간격 `tile=3x5:padding=6:color=red`, 무라벨), `build_page.py`(`spec.txt`→1600px 프레임+정적 HTML), `build_index.py` 5종 스크립트로 수백 MB 작업 폴더(`transcripts-work/`)와 ~1 MB 배포 폴더(`transcripts/`)를 분리한다. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## How to run

- 파형·무음·컨택트 시트 진단: `ffmpeg -i raw.mp4 -filter_complex "aformat=channel_layouts=mono,showwavespic=s=1600x200:scale=sqrt" -frames:v 1 wave.png`, `ffmpeg -i raw.mp4 -af silencedetect=noise=-35dB:d=1.2 -f null -`, `python3 contact_sheets.py raw.mp4 ./sheets --step 5 --cols 3 --rows 5`. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 프레임 정확 컷 + 15ms `afade` + 2-Pass `loudnorm` + `-shortest`: `trim`/`atrim` + `setpts=PTS-STARTPTS`/`asetpts=PTS-STARTPTS` + `afade` + `concat` + `loudnorm=I=-14:TP=-1.5:LRA=11:linear=true` + `-c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart`. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## Observed results

- 원본 `raw_take.mp4`: 67.566s(2,027F, 1280×720@30fps, GOP=90/3.000s 키프레임 23개), 2.988 MB, -20.92 LUFS, TP -3.84 dBTP, 목표 KEEP 5구간 33.333s(1,000F, -50.7%). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Pipeline A(`-c copy`): 0.062s, 36.054s(+2.721s), 2.052 MB, 누출 89/1,084F(SILENCE 84 + FLUB 5), A/V 64.00 ms. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Pipeline B(`silencedetect` 단독): 1.433s, 52.967s(+19.633s), 2.312 MB, 누출 592/1,590F(FLUB 426 + SWITCH 133 + SILENCE 33), A/V 18.67 ms. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Pipeline C(SRT+`filter_complex`+15ms `afade`): 1.010s, 33.333s(오차 0.000s), 1.402 MB(-53.1%), 누출 0/1,000F, A/V 0.01 ms, 4개 경계 스플라이스 점프 -68.6%~-79.6% 억제. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Pipeline D(+2-Pass `loudnorm`): 2.261s, 33.400s(+66.99 ms 패딩 → `-shortest` 적용 시 8.0 ms), 1.406 MB, -21.19 → -14.14 LUFS, TP -1.35 dBTP, 누출 0/1,000F. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Pipeline E(Hybrid Smart-Cut, 63.0% 복사): 3.039s, 34.000s(+0.667s), 2.051 MB, 누출 0F·중복 22F, A/V 667.00 ms. [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## Limits and gotchas

- 화면 녹화(GOP 2~5초) 말실수 컷편집에 `-c copy`를 쓰면 직전 키프레임 스냅으로 삭제 구간이 누출되고, 수제 MPEG-TS Smart-Cut도 A/V 드리프트가 발생한다([[cautions-medium-3]] 601번). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 2-Pass `loudnorm`은 내부 192 kHz 업샘플링 패딩(+67 ms)을 남기므로 `-shortest`가 필요하고, macOS 기본 Homebrew `ffmpeg 8.1.1`에는 `drawtext`·`libass`가 없다([[cautions-low-3]] 602번). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- 25일 연속 어드벤트 형식에 대형 기능 10개를 흩뿌리면 "12 Days of OpenAI"처럼 관심이 분산되므로(1,000뷰 돌파는 10개 중 Day 9 1편뿐), 대형 출시는 독립 데모로 내는 편이 효과적이다(원문 회고). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## Use cases

- 원테이크 기술 스크린캐스트(MP4+MacWhisper SRT)의 말실수·무음·창 전환 자동 컷편집 및 `-14 LUFS` 마스터링(직접 실행). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- `video-transcript-page` 스킬로 화자 육성 기반 정적 주석 HTML 페이지(`index.html` + 1600px `frames/`) 자동 발행(직접 실행). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]
- Descript 크래시 복구 또는 구독 절감을 위한 OBS + Apple Silicon `reusemac`(NVIDIA RE-USE) + `ffmpeg` 완전 로컬 파이프라인(일부 확인). [source: 2026-12-30-datasette-video-advent-ffmpeg | as-of: 2026-12-30]

## Related

- [[hyperframes]] — HTML·CSS·GSAP 가상 시간 기반 2D 웹 모션·차트 렌더러(인트로·타이틀 카드 결합 보완).
- [[ai-motion-studio]] — 38종 오픈소스 영상·3D 도구 라우팅 컨트롤 플레인 및 `-14 LUFS` 마스터링·상용 라이선스 가드레일.
- [[nanolize]] — Three.js·ModernGL·Blender 코드 기반 3D/셰이더 결정적 영상 생성 및 토큰 슬리밍 엔진.
- [[demolab]] — 본 검증에 적용한 1차 출처·직접 실행·무키 2배율 시각 QA 방법론.
