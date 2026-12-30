---
name: 2026-12-30-datasette-video-advent-ffmpeg
description: "원문 글: Datasette 비디오 어드벤트 캘린더 회고, 코딩 에이전트와 FFmpeg 영상 편집 파이프라인 해부. Simon Willison의 Datasette 비디오 어드벤트 캘린더 회고를 바탕으로, 코딩 에이전트에 MP4와 SRT를 넘겨 ffmpeg로 말실수·무음을 자동 컷편집하고 주석 트랜스크립트까지 발행하는 워크플로를 직접 재현·비교했습니다."
metadata:
  type: "article"
  title: "Datasette 비디오 어드벤트 캘린더 회고, 코딩 에이전트와 FFmpeg 영상 편집 파이프라인 해부"
  date: "2026-12-30"
  repo: "simonw/skills"
  tags: ["영상", "에이전트", "워크플로", "에이전트 스킬", "AI", "성능"]
  reading_minutes: 25
  byline: "simonwillison.net github.com/simonw/skills 읽는 데 25분 2026-12-29 원문 기준"
  human_page: "../../site/2026-12-30-datasette-video-advent-ffmpeg.html"
---

# Datasette 비디오 어드벤트 캘린더 회고, 코딩 에이전트와 FFmpeg 영상 편집 파이프라인 해부

Simon Willison의 Datasette 비디오 어드벤트 캘린더 회고를 바탕으로, 코딩 에이전트에 MP4와 SRT를 넘겨 ffmpeg로 말실수·무음을 자동 컷편집하고 주석 트랜스크립트까지 발행하는 워크플로를 직접 재현·비교했습니다.

## 요약

Simon Willison의 Datasette 비디오 어드벤트 캘린더 회고를 바탕으로, 코딩 에이전트에 MP4와 SRT를 넘겨 ffmpeg로 말실수·무음을 자동 컷편집하고 주석 트랜스크립트까지 발행하는 워크플로를 직접 재현·비교했습니다.

**판정: 기술 스크린캐스트 대량 편집·문서화 팀에 도입 권장** 원테이크 녹화 + MacWhisper SRT + 컨택트 시트·파형 우회 + `ffmpeg filter_complex` 재인코딩 + `video-transcript-page` 스킬 조합만으로 5분짜리 데모 영상과 읽을 수 있는 주석 페이지까지 30분 안에 반복 생산합니다. 단, `-c copy` 키프레임 누출과 `silencedetect` 단독의 말실수 잔존을 피하려면 반드시 SRT 기반 재인코딩과 15ms `afade`, `-shortest`를 기본값으로 고정해야 합니다.

### 1차 원문 해부 · 5대 FFmpeg 파이프라인 실측 · 6종 생태계 비교 흐름

1. **25일 회고 해부**: Simon Willison 원문, `advent.yaml` 25편, 10대 기능 출시와 3대 실전 프롬프트를 분석했습니다.
2. **원테이크 합성**: 말실수·데스크톱 전환·무음·GOP 3초 키프레임이 담긴 67.57초 테스트 MP4와 SRT를 제작했습니다.
3. **5대 FFmpeg 실측**: `-c copy`·`silencedetect`·`filter_complex`·2-Pass `loudnorm`·Smart-Cut의 속도·누출·싱크를 계측했습니다.
4. **스킬 실전 재현**: `contact_sheets.py`·`showwavespic`·`video-transcript-page` 정적 HTML 페이지를 직접 렌더링했습니다.
5. **6종 생태계 비교**: Descript·LosslessCut·HyperFrames·AI Motion Studio·Nanolize와 워크플로·비용·재현성을 대조했습니다.

### 25편 2시간 16분 제작 과정에서 5분 데모를 30분 만에 끝내는 원테이크·에이전트 흐름을 확립했습니다

Simon Willison은 12월 1~25일 25편(본인 22편 + Alex Garcia 3편, 누적 20,164회 조회·평균 807·중앙값 647)의 Datasette 데모를 발행하며 '조립보다 삭제가 빠르다'는 10~20분 원테이크 녹화 원칙을 세웠습니다.

초반에는 Descript 수동 편집을 썼으나 후반부에는 Studio Sound 정제 MP4와 MacWhisper SRT를 Codex(GPT-6.3 Astra)·Claude Code(Claude Opus 5.6)에 넘겨 `ffmpeg`로 편집했고, 한 달 영속 대화 덕분에 나중에는 `edit day 23` 한 줄로 일관된 컷을 얻었습니다.

*[그림] 원테이크 녹화 → MacWhisper SRT → 코딩 에이전트 분석 → FFmpeg 컷·마스터링 → 주석 페이지 발행 4단계 파이프라인입니다.*

*[그림] 25일 운영 실적(1,000뷰 돌파 상위 7편)과 어드벤트 마감으로 12월 출시한 10대 기능 목록입니다.*

### 오디오 입력이 없는 Claude Opus 5.6도 파형 PNG·컨택트 시트·캐시 포렌식으로 편집을 완주했습니다

GPT-6.3 Astra가 네이티브 오디오와 영상 프레임 스킬로 접근한 반면, 오디오 입력이 없는 Claude Opus 5.6은 `showwavespic` 파형 이미지, Python 오디오 분석, `tile=3x5` 빨간 격자 컨택트 시트로 시각·수치 우회 인지를 수행했습니다.

마지막 날 Descript 크래시로 화면 녹화가 검은 화면으로 유실됐을 때도 Claude Code가 로컬 캐시에서 원시 영상을 복구하고 `Timmy6942025/reusemac`(NVIDIA RE-USE)로 음질을 정제해 최종 MP4를 완성했습니다.

*[그림] GPT-6.3 Astra 대 Claude Opus 5.6 인지 전략과 원문에 공개된 3대 실전 프롬프트 해부입니다.*

*[그림] 실제 contact\_sheets.py(3×5 빨간 격자)와 showwavespic 파형, silencedetect 출력 로그 실물입니다.*

### `-c copy`는 삭제 화면 89프레임을 누출했고, `silencedetect` 단독은 말실수·창 전환 37.2%를 놓쳤습니다

GOP 3.0초(23개 키프레임)로 제작한 67.57초 원테이크(목표 유지 33.33초)에서 `-c copy`는 0.06초로 가장 빨랐지만 키프레임 스냅으로 프리롤 침묵 84F + 말실수 5F(총 89/1,084F, +2.72초)가 누출됐습니다.

SRT 없이 `silencedetect`만 실행하면 말실수 2건(426F)과 키보드 타건이 섞인 데스크톱 전환(133F)까지 총 592/1,590F(37.2%)가 잔존했고, MPEG-TS 수제 Smart-Cut 역시 3.04초 소요에 667 ms A/V 드리프트가 발생했습니다.

*[그림] 67.57초 결정론적 원테이크 테스트 영상의 13구간 타임라인, 실제 오디오 파형, 4유형 프레임 및 원본 SRT입니다.*

*[그림] 동일 컷 지점에서 -c copy의 실제 삭제 화면 누출(89F) 대 filter\_complex의 0프레임 오차 절단 비교입니다.*

### SRT 기반 `filter_complex` + 15ms `afade` + 2-Pass `loudnorm`이 정확도·싱크·음량의 파레토 최적점이었습니다

Pipeline C(`filter_complex` + `setpts=PTS-STARTPTS` + 15ms `afade`)는 1.01초 만에 길이 33.333초(오차 0.000초), 누출 0/1,000F, A/V 편차 0.01 ms, 파일 크기 -53.1%(2.99→1.40 MB), 컷 경계 스플라이스 팝 -68.6~-79.6% 억제를 달성했습니다.

2-Pass EBU R128 `loudnorm`을 더한 Pipeline D(2.26초)는 음량을 `-20.92 → -14.14 LUFS`(TP `-1.35 dBTP`)로 정규화하고 `edited.srt` 고유명사까지 교정했습니다. 단, `loudnorm` 192 kHz 패딩(+67 ms)은 `-shortest`로 8 ms까지 보정해야 합니다.

*[그림] 원본 · silencedetect 단독 · filter\_complex · 2-Pass loudnorm 4단 비례 파형 및 음량 실측 비교입니다.*

*[그림] 5개 ffmpeg 파이프라인의 처리 시간·최종 길이·누출 프레임·A/V 싱크 오차·파일 크기 종합 대시보드입니다.*

### `video-transcript-page` 스킬과 6종 영상 생태계 비교로 역할 분담이 선명해집니다

Simon의 `video-transcript-page` 스킬(5개 Python 스크립트)은 작업 폴더(수백 MB)와 배포 폴더(~1 MB)를 분리하고, 화자 육성을 가볍게 다듬은 글과 결과 완성 시점 프레임 12~18장을 엮어 AI 슬롭 없는 문서 페이지를 자동 생성합니다.

Descript는 녹화·초기 음질 정제에, LosslessCut은 장시간 무손실 고속 트리밍에, HyperFrames·Nanolize는 코드 기반 결정적 모션·3D 생성에, AI Motion Studio는 38종 라우팅·라이선스 가드레일에, 그리고 Agent+FFmpeg는 촬영본 대량 컷편집·주석 문서화에 각각 최적화돼 있습니다.

*[그림] 본 실험 출력물로 직접 재현한 video-transcript-page 정적 HTML의 Playwright Chromium 캡처와 5스크립트 해부입니다.*

*[그림] Agent+FFmpeg 대 Descript · LosslessCut · HyperFrames · AI Motion Studio · Nanolize 6축 비교표입니다.*

### 원문 25일 운영 실적 및 5대 FFmpeg 파이프라인 핵심 실측 수치

- 25편 · 2h 16m 20,164 views: Datasette Advent 2026 누적 실적 (평균 807 · 중앙값 647 · 5분 제작 최소 ~30분)
- 89F vs 0F 누출 프레임: `-c copy`(0.06s, +2.72s 오차) 대 SRT `filter_complex`(1.01s, 오차 0.000s, A/V 0.01 ms)
- 592F (37.2%) 무음제거 누락: SRT 없는 `silencedetect` 단독 시 말실수 426F + 키보드 타건 창 전환 133F 잔존
- -20.9 → -14.1 LUFS: 2-Pass `loudnorm`(2.26s, TP -1.35 dBTP · 15ms `afade` 팝 -69~80% · `-shortest` 8 ms)

### 코딩 에이전트 FFmpeg 영상 편집 검증 요약

**직접 확인한 핵심 강점**

- SRT 기반 `filter_complex` + 15ms `afade` + 2-Pass `loudnorm`이 67.57초 원본을 2.26초 만에 누출 0F·-14.14 LUFS·-53% 용량으로 정확히 편집했습니다.
- 4개 스플라이스 경계에서 15ms 마이크로 페이드가 불연속 샘플 점프를 68.6~79.6% 억제했고, `edited.srt` 시각 시프트와 고유명사 교정까지 단일 파이프라인에 통합됐습니다.
- 오디오 미지원 모델도 `showwavespic` 파형 + `tile=3x5` 컨택트 시트 + Python 분석으로 화면 전환과 침묵을 정밀 특정하며 `drawtext` 없는 Homebrew `ffmpeg`에서도 동작했습니다.
- `video-transcript-page` 스킬 패턴으로 화자 육성 기반 정적 주석 HTML 페이지를 자동 생성하고 Playwright로 0오류 렌더링을 확인했습니다.

**확인된 함정과 한계**

- `-c copy` concat은 0.06초로 빠르지만 3초 GOP에서 89프레임(2.97초)의 삭제 화면이 누출되고 A/V가 64 ms 어긋났습니다.
- SRT 없이 `silencedetect`만 쓰면 말실수 426F와 키보드 클릭 중 창 전환 133F(총 37.2%)가 그대로 남습니다.
- 2-Pass `loudnorm`은 내부 192 kHz 패딩으로 오디오가 +67 ms 늘어나므로 `-shortest` 보정이 필요하며, 수제 MPEG-TS Smart-Cut은 3.04초 소요·667 ms A/V 드리프트를 보였습니다.
- macOS 기본 Homebrew `ffmpeg 8.1.1`에 `drawtext`·`libass`가 없어 자막 하드 번인이나 프레임 내 타임스탬프 오버레이는 별도 빌드나 사이드카 SRT가 필요합니다.

### 코딩 에이전트 + FFmpeg 대 GUI 편집기·코드 모션 엔진 선택 축

**Agent + FFmpeg + SRT (Simon 방식)**

- 실제 원테이크 스크린캐스트의 말실수·무음·창 전환을 의미 기반으로 정확히 컷편집합니다.
- 셸 명령·SRT·`spec.txt`를 Git으로 관리하며 2-Pass `-14 LUFS`와 주석 HTML까지 한 번에 자동화합니다.
- 로컬 무료 도구(FFmpeg·MacWhisper·`reusemac`)와 기존 코딩 에이전트 구독만으로 추가 SaaS 비용이 낮습니다.

**Descript · LosslessCut · HyperFrames · Nanolize**

- Descript는 초기 화면+웹캠 녹화와 Studio Sound에 강하지만 미디어 시간 과금과 캐시 크래시 리스크가 있습니다.
- LosslessCut은 수 GB 장시간 영상의 무손실 키프레임 고속 절단에 최적이나 말실수 자동 선별은 못 합니다.
- HyperFrames(2D 웹 모션)·Nanolize(3D/GLSL)·AI Motion Studio(38종 라우팅)는 촬영본 편집이 아니라 코드 기반 생성 계층입니다.

### 도입 적합성 판단

**적합한 경우**

- 오픈소스 데모, 제품 릴리스 워크스루, 사내 기술 교육 스크린캐스트를 주간·월간 단위로 꾸준히 발행할 때
- 영상 업로드와 동시에 AI 슬롭 없는 화자 육성 기반 주석 트랜스크립트 웹 페이지를 자동 문서화하고 싶을 때
- Descript 구독·미디어 시간 한도나 GUI 타임라인 수작업을 줄이고 Git으로 재현 가능한 CLI 파이프라인을 구축할 때

**맞지 않는 경우**

- 화려한 B-roll, 멀티캠 색보정, 복잡한 키프레임 모션 줌 연출이 핵심인 상업 유튜브·광고 편집(Premiere·DaVinci Resolve 적합)
- 실제 촬영본 없이 데이터 차트·UI 컴포넌트·3D 셰이더만으로 100% 결정적 영상을 생성하려 할 때(HyperFrames·Nanolize 적합)

### 활용 시나리오

- **원테이크 기술 데모 MP4와 MacWhisper SRT에서 말실수·무음·창 전환을 자동 컷편집할 때** [직접 확인]: SRT와 3×5 컨택트 시트로 유지 구간을 확정하고 `filter_complex` + 15ms `afade` + 2-Pass `loudnorm` + `-shortest`로 0프레임 누출 마스터를 뽑습니다.
- **편집된 데모 영상을 읽을 수 있는 정적 문서 페이지로 변환해 사이트에 게시할 때** [직접 확인]: `simonw/skills/video-transcript-page` 규칙으로 작업 폴더와 배포 폴더(~1 MB)를 분리해 `index.html` + 1600px 프레임 묶음을 자동 생성합니다.
- **Descript 크래시나 구독 없이 완전 로컬에서 오디오 잡음 정제까지 끝내고 싶을 때** [일부 확인]: OBS로 로컬 녹화한 뒤 Apple Silicon에서 `Timmy6942025/reusemac`(NVIDIA RE-USE)로 음성 잡음을 제거하고 FFmpeg 2-Pass `loudnorm`으로 마감합니다.
- **스크린캐스트 촬영본에 코드 기반 인트로·차트 카드를 결합한 출시 영상을 만들 때** [아이디어]: HyperFrames로 1080p60 타이틀·차트 컷을 결정적으로 뽑고, Agent+FFmpeg로 편집한 실제 데모 본편과 하나의 타임라인으로 합칩니다.

### 설치 전 확인 사항

- [중간] 화면 녹화(GOP 2~5초) 말실수 컷편집에 `-c copy`를 쓰면 직전 키프레임 스냅으로 삭제 구간이 그대로 노출되고(실측 89F/2.97초), 수제 MPEG-TS Smart-Cut도 A/V 드리프트(실측 667 ms)가 생기므로 5~20분 데모는 `filter_complex` 재인코딩을 기본으로 고정해야 합니다.
- [낮음] 2-Pass `loudnorm`은 내부 192 kHz 업샘플링 패딩(+67 ms)을 남기므로 `-shortest`를 함께 써야 하며, macOS 기본 Homebrew `ffmpeg`에는 `drawtext`·`libass`가 빠져 있으므로 사이드카 SRT와 무라벨 컨택트 시트 방식을 사용해야 합니다.

### 파형·컨택트 시트 진단 및 SRT 기반 FFmpeg 프레임 정확 컷·마스터링 명령

저장소 밖 임시 디렉터리에서 원본을 읽기 전용으로 두고 파형·시트를 확인한 뒤 `filter_complex` + 2-Pass `loudnorm` + `-shortest`로 최종본을 생성합니다.

```
ffmpeg -i raw.mp4 -filter_complex "aformat=channel_layouts=mono,showwavespic=s=1600x200:scale=sqrt" -frames:v 1 wave.png
ffmpeg -i raw.mp4 -af silencedetect=noise=-35dB:d=1.2 -f null -
python3 contact_sheets.py raw.mp4 ./sheets --step 5 --cols 3 --rows 5
# SRT·시트로 KEEP 구간 확정 후 filter_complex + 15ms afade + 2-Pass loudnorm + -shortest 실행
```

## 세 줄 요약

- **Simon Willison**은 2026년 12월 29일 공개한 **Datasette 비디오 어드벤트 캘린더 회고**에서 25일간 총 2시간 16분(20,164회 조회)의 데모 영상을 제작하며 확립한 파이프라인을 공개했습니다. 원테이크(10~20분)로 녹화한 뒤 Descript Studio Sound로 잡음을 걷어 내고 **MacWhisper SRT와 MP4를 Codex(GPT-6.3 Astra)나 Claude Code(Claude Opus 5.6)에 넘겨 `ffmpeg` 컷편집과 주석 트랜스크립트(`video-transcript-page` 스킬)까지 자동화**함으로써, 5분 분량 완성 시간을 최소 30분 수준까지 끌어내렸습니다.
- 저장소 밖 격리 환경에서 말실수·데스크톱 전환·긴 무음이 섞인 결정론적 테스트 영상(`raw_take.mp4`, 67.57초 · GOP 3.0초 · -20.92 LUFS)으로 **5개 `ffmpeg` 편집 파이프라인을 직접 재현·계측**한 결과, 스트림 복사(`-c copy`, 0.06초)는 키프레임 스냅으로 **삭제 화면 89프레임(2.97초)이 누출**됐고, `silencedetect` 단독(1.43초)은 **말실수 426프레임과 키보드 타건 중 창 전환 133프레임(총 37.2%)**을 놓쳤습니다. 반면 **SRT 기반 `filter_complex` + 15ms `afade` + 2-Pass `loudnorm`**(2.26초)은 **누출 0프레임, 길이 오차 0.000초, 스플라이스 팝 -68.6~-79.6% 억제, -14.14 LUFS 정규화**를 달성했습니다(`loudnorm` 패딩 67ms는 `-shortest`로 8ms 보정).
- **Descript·LosslessCut·Fieldbook 기존 영상 도구 3종([HyperFrames](2026-12-11-hyperframes.html)·[AI Motion Studio](2026-12-25-ai-motion-studio.html)·[Nanolize](2026-12-27-nanolize.html))**과 대조하면 역할 경계가 선명합니다. 코드 생성 모션은 HyperFrames·Nanolize가, 녹화·초기 음질 정제는 Descript(또는 로컬 NVIDIA RE-USE `reusemac`)가, **실제 스크린캐스트 촬영본의 대량 컷편집·재현 가능한 자막 교정·주석 HTML 발행은 코딩 에이전트 + `ffmpeg` 파이프라인**이 가장 강력한 가성비와 자동화 밀도를 보여 줍니다.

> **주의: 1차 출처 검증과 격리 실행 원칙**
>
> 이 글은 2026년 12월 29일 게시된 Simon Willison 원문([Datasette video advent calendar retrospective](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/))과 연결된 1차 저장소(`simonw/datasette.io/advent.yaml` 25편 목록, `simonw/skills/video-transcript-page` 5개 Python 스크립트, `Timmy6942025/reusemac`, `mifi/lossless-cut` v3.70.2)를 원문 그대로 확보해 교차 검증했습니다. 모든 합성 MP4·SRT 생성, `ffmpeg 8.1.1` 5대 파이프라인 벤치마크, 프레임 누출 전수 감사, `contact_sheets.py`·`showwavespic`·주석 HTML 페이지 렌더링은 Fieldbook 저장소 밖 임시 작업 공간에서 실행한 뒤 검증·캡처 완료 후 중간 영상·WAV·캐시를 전부 삭제했습니다.

개발자가 자신이 만든 소프트웨어를 설명하는 데모 영상을 꾸준히 올리지 못하는 이유는 촬영 자체가 아니라 **편집 마찰** 때문입니다. 타임라인에서 파형을 확대해 말실수 지점을 가위로 자르고, 어색한 침묵을 줄이고, 자막 파일의 고유명사 오타를 고친 뒤, 영상의 핵심 장면을 다시 캡처해 블로그 글로 옮기는 과정이 5분짜리 영상 하나에도 반나절을 잡아먹습니다. 이 때문에 대부분의 오픈소스 프로젝트가 README와 릴리스 노트만 남긴 채 시각적 데모를 건너뜁니다.

2026년 12월 29일 **Simon Willison**이 공개한 [Datasette 비디오 어드벤트 캘린더 회고](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/)는 바로 이 마찰을 코딩 에이전트로 정면 돌파한 실전 기록입니다. 12월 1일부터 25일까지 매일 한 편씩(본인 22편, Alex Garcia 3편) 총 25편의 기술 데모를 발행하는 강행군 도중, 그는 중반부터 Descript 수동 타임라인 편집을 내려놓고 **로컬 MP4와 MacWhisper SRT를 Codex(GPT-6.3 Astra)와 Claude Code(Claude Opus 5.6)에 그대로 넘겨 `ffmpeg`로 컷편집을 위임**했습니다. 심지어 마지막 녹화 날 Descript가 크래시해 화면 녹화가 검은 사각형으로 날아갔을 때도 Claude Code가 로컬 캐시에서 원시 영상을 찾아 복구하고, 로컬 음성 정제 모델(NVIDIA RE-USE, `reusemac`)까지 돌려 완성을 마쳤습니다.

이번 글에서는 먼저 Simon Willison의 25일 운영 데이터, 10대 기능 출시의 교훈, 그리고 원문에 공개된 3대 실전 프롬프트와 `simonw/skills/video-transcript-page` 코드를 정밀 해부합니다. 이어서 저장소 밖 격리 환경에 결정론적 원테이크 스크린캐스트와 SRT를 직접 생성해 **5가지 `ffmpeg` 편집 파이프라인(`-c copy` · `silencedetect` 단독 · SRT `filter_complex` · 2-Pass `loudnorm` · Hybrid Smart-Cut)의 처리 시간, 키프레임 누출 프레임 수, A/V 싱크 오차, 스플라이스 팝, 음량 정규화**를 실측·캡처했습니다. 마지막으로 Descript, LosslessCut, 그리고 Fieldbook 기존 영상 도구 3종([HyperFrames](2026-12-11-hyperframes.html), [AI Motion Studio](2026-12-25-ai-motion-studio.html), [Nanolize](2026-12-27-nanolize.html))과 워크플로·정밀도·비용·재현성 관점에서 구체적으로 비교합니다.

## Datasette 어드벤트 캘린더 25일 회고 해부: 성과, 분산 노이즈, 원테이크 원칙

Simon Willison이 12월 한 달 동안 매일 영상을 올린 목적은 두 가지였습니다. 첫째는 2026년 한 해 Datasette 생태계에 추가된 기능을 README와 릴리스 노트 너머의 영상 문서로 채우는 것, 둘째는 영상 제작에 뜸을 들이던 본인 습관을 매일 반복(reps)으로 깨뜨려 제작 마찰을 낮추는 것이었습니다. 결과적으로 두 번째 목표는 기대 이상으로 성공했습니다. 회고 시점에 그는 **5분짜리 편집 영상을 최소 30분 만에 뽑아내는 안정된 흐름**을 손에 넣었습니다.

*[그림] Simon Willison의 Datasette 어드벤트 캘린더에서 진화한 4단계 코딩 에이전트 영상 편집·발행 파이프라인입니다. 초기 수동 Descript 편집에서 후반부 MP4+SRT 에이전트 위임 구조로 수렴했습니다.*

### 25편 2시간 16분, 20,164회 조회와 "12 Days of OpenAI"형 관심 분산

`datasette.io/advent.yaml`과 회고 원문의 지표를 교차 대조하면 흥미로운 제품 마케팅 교훈이 드러납니다. 25편(Simon 22편 + Alex Garcia 3편: Day 17 `Datasette Paper`, Day 22 `OpenTelemetry Traces`, Day 24 `dbshare.town`)의 총 러닝타임은 **2시간 16분**에 달했고, 회고 작성 시점 기준 **누적 20,164회 조회(평균 807회, 중앙값 647회)**를 기록했습니다. 그중 1,000회를 돌파한 상위 7편은 다음과 같습니다.

*[그림] 원문(2026-12-29) 기준 25편 실적과 12월 어드벤트 마감에 맞춰 출시한 10대 신규 기능입니다. 10대 신규 기능 중 1,000뷰를 넘긴 것은 Day 9 datasette-llama-server 한 편뿐이었습니다.*

Simon Willison이 스스로 짚은 가장 큰 전략적 실수는 **2024년 12월 OpenAI의 "12 Days of OpenAI"와 똑같은 관심 분산**을 겪었다는 점입니다. 원래 계획은 2026년 앞선 시기에 개발한 기능을 소개하는 것이었으나, 어드벤트 일정을 인공 마감(artificial deadline) 삼아 `datasette-llama-server`(Day 9), `sqlite-utils migrations --record`(Day 10), `datasette-graphql`+Agent(Day 11), `datasette-auth-atproto`(Day 12), `Extract Columns`(Day 14), `datasette-agent-sandbox-sprites`(Day 15), `Datasette Enrichments` 리디자인(Day 16), `import-from-url`·`open-data-search`(Day 18), `<datasette-lite>` 웹 컴포넌트(Day 20), `Datasette Edit`(Day 23)까지 **10개의 대형 신규 기능을 25개 영상 사이에 흩뿌려 출시**했습니다. 한 달 동안 2시간 16분 분량의 영상을 매일 따라올 독자는 드물고, 실제로 1,000뷰를 넘긴 7편 중 6편이 초반(Day 1~7) 또는 보편적 에이전트 도구(Day 13 `shot-scraper video` 1,625회)에 몰렸습니다. 그는 내년에는 어드벤트 포맷 대신 개별 프로젝트 출시에 맞춰 단발성 데모 영상을 연중 발행하겠다고 정리했습니다.

### 조립보다 삭제가 빠르다: 15~20분 원테이크 녹화 규율

코딩 에이전트가 영상을 잘 편집하도록 만든 진짜 비결은 모델 성능만이 아니라 **녹화 단계의 규율**에 있습니다. Simon Willison은 짧은 클립 여러 개를 찍어 이어 붙이는(pasting together) 대신, Blue Yeti 마이크(외출 시 MacBook Pro 내장 마이크)와 Descript 화면+웹캠 동시 녹화를 켜고 **처음부터 끝까지 10~20분 원테이크(single take)**로 밀어붙였습니다.

- **실수 즉시 무음 간격 + 재발화:** 단어를 잘못 발음하거나 더 나은 표현이 떠오르면 녹화를 멈추지 않고 짧은 침묵을 둔 뒤 같은 동작과 문장을 다시 수행했습니다.
- **창 전환 시 침묵 유지:** 다른 창에서 문서나 명령어를 찾아봐야 할 때도 말을 멈춘 채 조용히 조회해, 나중에 오디오 파형과 화면 시트에서 해당 구간을 손쉽게 도려낼 수 있게 만들었습니다.
- **초기 정제 후 위임:** 녹화가 끝나면 Descript의 "Studio Sound" 필터로 배경 소음과 키보드 클릭음을 줄인 뒤, 후반부에는 수동 편집을 건너뛰고 **오디오만 정제된 미편집 MP4를 로컬로 내보내 MacWhisper로 SRT를 뽑아 에이전트에 투입**했습니다.

## 코딩 에이전트의 영상 편집 해부: GPT-6.3 Astra 대 Claude Opus 5.6과 3대 프롬프트

12월 중반 GPT-6.3 Astra와 Claude Opus 5.6이 연달아 등장하면서 Simon Willison은 마지막 몇 편의 편집을 전적으로 코딩 에이전트(Codex, Claude Code)에 맡겼습니다. 본인이 전문 영상 편집자가 아니다 보니 에이전트가 뽑아낸 컷편집이 손수 Descript로 자른 결과와 동등하거나 오히려 약간 더 깔끔했다고 평가합니다. 특히 주목할 지점은 **두 모델의 감각 입력 차이가 전혀 다른 도구 사용 패턴을 낳았다는 사실**입니다.

*[그림] 두 프론티어 모델의 영상·음성 인지 경로 차이와 회고 원문에 공개된 3대 실전 프롬프트의 설계 패턴입니다.*

### 1. 네이티브 멀티모달(GPT-6.3 Astra) 대 코드·시각 우회(Claude Opus 5.6)

**GPT-6.3 Astra(Codex)**는 오디오 입력을 직접 받아들이고 영상 프레임을 주입하는 전용 영상 이해 스킬을 갖췄습니다. 반면 **Claude Opus 5.6(Claude Code)**은 네이티브 오디오 입력을 받지 못합니다. 그런데도 편집 품질이 떨어지지 않은 이유는 코딩 에이전트가 가진 셸·Python 실행 능력 덕분입니다. Claude Opus 5.6은 `ffmpeg`로 오디오를 **파형 이미지(`showwavespic`)로 그려 비전 입력으로 읽고**, 동시에 Python 오디오 분석 코드와 `silencedetect`를 돌려 무음과 발화 경계를 밀리초 단위로 측정했습니다. 두 모델 모두 공통으로 애용한 무기는 **컨택트 시트(contact sheet, 여러 시각의 프레임을 격자 한 장에 묶은 이미지)**였습니다. 프레임 수십 장을 따로 첨부해 토큰을 태우는 대신 3×5 격자 이미지 한두 장으로 데스크톱 전환과 화면 변화 지점을 한눈에 파악했습니다.

### 2. 원샷 프롬프트가 아닌 "한 달 영속 세션"과 3대 프롬프트 구조

실무자가 가장 눈여겨봐야 할 대목은 Simon Willison이 정교한 원샷 시스템 프롬프트를 깎지 않았다는 점입니다. 대신 **한 달 내내 이어지는 단일 장기 대화(long-running conversation)**를 유지하며 앞선 날의 편집 결과에 피드백을 주었습니다. 덕분에 후반부에는 단순히 `"edit day 23"`이라고만 입력해도 에이전트가 `~/Dropbox/Presentations/2026/advent/day23`에서 `.mp4`와 `.srt`를 스스로 찾아 이전 날의 컷 템포와 피드백 기준을 그대로 적용했습니다.

```
# 1) Day 15 최초 Codex 영상 편집 지시 (실패 구간 힌트 제공)
In ~/Dropbox/Presentations/2026/advent/day15 edit Day 15 Fly Sprites.mp4
- use the .srt to help start the process
This is going to be a tricky edit because I messed up at one point and had to
re-do a lengthy segment - there are a bunch of false starts, and there's even
a bit where I switch desktop and switch back again

# 2) 마지막 날 Descript 크래시 복구 지시 (검은 화면 스크린샷 첨부)
Descript just appeared to lose my screen recording - that black should be what
I saw on screen
I need you to dig around in the Descript cache and see if you can recover the
lost data
```

두 번째 프롬프트는 GUI 영상 편집 도구의 치명적인 운영 리스크와 코딩 에이전트의 복원력을 극명하게 보여 줍니다. 마지막 녹화 날 Descript 처리 속도가 느려져 앱을 재시작하자 화면 녹화 트랙 전체가 검은 사각형으로 증발했습니다. Claude Code는 Descript 로컬 캐시 디렉터리를 탐색해 원시 화면 녹화 파일을 복원해 냈고, 심지어 Descript Studio Sound를 쓸 수 없는 상황에서 **Apple Silicon MLX/MPS용 오픈소스 음성 정제 도구인 [Timmy6942025/reusemac](https://github.com/Timmy6942025/reusemac)(NVIDIA NemotronLabs RE-USE 모델, 8GB 메모리 친화 스트리밍)**까지 실행해 Descript 없이 최종 MP4를 조립해 냈습니다.

## 격리 환경 직접 재현: 결정론적 MP4·SRT 합성과 에이전트 시각·파형 우회

회고 원문의 워크플로가 실제 `ffmpeg` 수준에서 어떤 수치와 기술적 함정을 동반하는지 검증하기 위해, 저장소 밖 임시 환경에서 Simon Willison의 Day 15(Fly Sprites) 상황을 본뜬 **결정론적 원테이크 스크린캐스트(`raw_take.mp4`)와 MacWhisper형 자막(`raw_take.srt`)**을 직접 제작했습니다.

- **영상 규격:** 1280×720 · 30fps · H.264(`libx264`, CRF 18, `yuv420p`) · **GOP=90(`-g 90 -keyint_min 90 -sc_threshold 0`)으로 정확히 3.000초마다 IDR 키프레임 23개 배치**. 모든 프레임 상단에 구간 종류 색상 바(KEEP 초록 · FLUB 빨강 · SWITCH 주황 · SILENCE 회색)와 실시간 원시 타임코드를 그려 넣어, 컷편집 뒤 누출 프레임을 1프레임 오차 없이 자동·시각 감사할 수 있게 설계했습니다.
- **음성·타임라인 규격:** macOS `say -v Daniel -r 188`(영국식 영어 화자)으로 7개 발화(정상 5개 + 말실수 2개)를 합성하고, `-46 dB` 실내 바닥 소음과 데스크톱 전환·프리롤 구간의 키보드 클릭음을 섞어 **총 67.566초(2,027프레임 · 2.988 MB · 통합 음량 -20.92 LUFS · True Peak -3.84 dBTP)**의 13구간 원테이크를 구성했습니다. 실제 유지해야 할 5개 정상 구간(`S02`·`S05`·`S07`·`S10`·`S12`)의 합계는 **정확히 33.333초(1,000프레임, 원본 대비 -50.7%)**입니다.
- **SRT 오표기 주입:** MacWhisper나 자동 자막이 기술 고유명사를 잘못 받아적는 현상을 재현하기 위해 `raw_take.srt`에 `"Data set"`과 `"Fly spritz"` 오표기를 포함시켰습니다.

*[그림] 직접 생성한 67.57초 원테이크 테스트 영상(raw\_take.mp4)의 13구간 타임라인, 실제 오디오 파형, 4가지 유형별 프레임, 그리고 말실수·고유명사 오표기가 포함된 raw\_take.srt입니다.*

### Simon Willison의 `contact_sheets.py`와 Homebrew `ffmpeg` 필터 제약 확인

실제로 `simonw/skills/video-transcript-page/scripts/contact_sheets.py`의 핵심 명령을 그대로 실행해 원본 영상의 3×5 빨간 격자 컨택트 시트와 Claude Opus 5.6 방식의 `showwavespic` 파형, 그리고 `silencedetect` 로그를 뽑아 보았습니다. 이 과정에서 로컬 Homebrew `ffmpeg 8.1.1`의 필터 목록을 조회하자 `afade`·`loudnorm`·`silencedetect`·`tile`·`showwavespic`은 모두 내장돼 있었지만, **`drawtext`와 `subtitles`(`libass`) 필터가 빠져 있음을 직접 확인**했습니다. 실제로 Simon Willison의 `contact_sheets.py` 주석에도 *"많은 ffmpeg 빌드에 drawtext 필터가 없으므로 프레임에 라벨을 찍지 않고 시트의 시간 범위만 표준출력으로 알린다(`start + (r*cols + c)*step`)"*라고 명시돼 있습니다. 이전 [AI Motion Studio 검증](2026-12-25-ai-motion-studio.html)에서도 macOS 기본 Homebrew FFmpeg의 `libass` 부재로 자막 번인이 실패했는데, 코딩 에이전트용 영상 스킬을 짤 때 `drawtext`·`libass`에 의존하지 않는 설계가 얼마나 실전적인지 다시 확인한 셈입니다.

*[그림] 좌측: Simon Willison의 contact\_sheets.py 규칙(tile=3x5:padding=6:color=red)으로 뽑은 15프레임 컨택트 시트 실물입니다. 우측: Claude Opus 5.6이 오디오 대신 읽는 showwavespic 파형과 실제 silencedetect 로그입니다.*

## FFmpeg 5대 편집 파이프라인 실측 벤치마크: 키프레임, A/V 싱크, 음량 정규화

이제 동일한 `raw_take.mp4`(67.566초)와 `raw_take.srt`를 입력으로, 실무에서 에이전트나 개발자가 선택할 수 있는 **5가지 `ffmpeg 8.1.1` 편집 파이프라인**을 Apple Silicon 환경에서 연속 실행해 처리 시간, 최종 길이, 파일 크기, A/V 스트림 길이 편차, EBU R128 음량, 그리고 출력 영상 모든 프레임의 상단 색상 바를 전수 스캔한 **삭제 구간 누출 프레임 수**를 측정했습니다.

| 파이프라인 | 처리 시간 | 최종 길이 (오차) | 파일 크기 | 누출 프레임 | A/V 편차 | 통합 음량 / TP |
| --- | --- | --- | --- | --- | --- | --- |
| **RAW 원본** (`raw_take.mp4`) | — | 67.566s (기준) | 2.988 MB | 1,027 / 2,027F | 0.02 ms | -20.92 LUFS / -3.84 dBTP |
| **A. `-c copy`** (concat demuxer) | **0.062s** | 36.054s (+2.721s) | 2.052 MB | **89 / 1,084F** (8.2%) | 64.00 ms | -21.28 LUFS / -4.37 dBTP |
| **B. `silencedetect` 단독** (SRT 없음) | 1.433s | 52.967s (+19.633s) | 2.312 MB | **592 / 1,590F** (37.2%) | 18.67 ms | -20.88 LUFS / -3.85 dBTP |
| **C. SRT + `filter_complex`** (+15ms `afade`) | **1.010s** | **33.333s (0.000s)** | **1.402 MB** | **0 / 1,000F** (0%) | **0.01 ms** | -21.21 LUFS / -4.36 dBTP |
| **D. + 2-Pass `loudnorm`** (-14 LUFS) | 2.261s | 33.400s (+0.067s\*) | 1.406 MB | **0 / 1,000F** (0%) | 66.99 ms\* | **-14.14 LUFS / -1.35 dBTP** |
| **E. Hybrid Smart-Cut** (MPEG-TS 부분 복사) | 3.039s | 34.000s (+0.667s) | 2.051 MB | 0 / 1,022F (22F 중복) | **667.00 ms** | -21.21 LUFS / -4.36 dBTP |

*\*Pipeline D의 오디오 +66.99 ms 연장은 `loudnorm` 192 kHz 업샘플링 필터 패딩 때문이며, 출력에 `-shortest`를 추가해 검증하자 비디오 33.333초 / 오디오 33.325초(A/V 편차 **8.0 ms**)로 즉시 보정됐습니다.*

### 1. 스트림 복사(`-c copy`)의 키프레임 스냅 함정: 0.06초의 대가 = 삭제 화면 89프레임 누출

코딩 에이전트에 "빠르게 잘라 달라"고 주문하면 종종 `ffmpeg -f concat -safe 0 -i cuts.txt -c copy`를 제안합니다. 실제로 Pipeline A는 **0.062초**로 Pipeline C(1.010초)보다 **16.3배** 빨랐습니다. 그러나 출력 영상을 프레임 단위로 해부한 결과는 치명적이었습니다. H.264 압축은 IDR 키프레임(I)을 기준으로 이후 P/B 차분 프레임을 복원하므로, 키프레임이 없는 `2.600초`를 재인코딩 없이 자르면 디코더가 직전 키프레임(`0.000초`)으로 되감아 복사합니다.

*[그림] 상단: Pipeline A(-c copy) 출력에서 실제 포착된 누출 프레임입니다. 0.00초에 프리롤 침묵(78F)이, 10.10초에 말실수(FLUB 5F)가 그대로 남아 총 89프레임(2.97초)이 오염됐습니다. 하단: Pipeline C(filter\_complex)는 1프레임 오차 없이 정확히 절단합니다.*

더 나아가 LosslessCut의 핵심 기법인 **Hybrid Smart-Cut(Pipeline E)**—컷 경계 앞뒤 불완전 GOP만 재인코딩하고 내부 완전 GOP 63.0%(21.0초)는 `-c copy`로 이어 붙이는 방식—도 직접 구현해 계측했습니다. 누출 프레임은 0건이었지만, 67초짜리 5구간 영상에서 15개 서브프로세스를 띄우고 MPEG-TS(`h264_mp4toannexb`)로 병합하는 오버헤드 때문에 오히려 처리 시간이 **3.039초**로 단일 `filter_complex`(1.010초)보다 **3.0배 느렸고**, MPEG-TS 경계 타임스탬프 반올림으로 중복 프레임 22장이 끼어들어 **667.0 ms의 심각한 A/V 싱크 드리프트**가 발생했습니다. LosslessCut 공식 문서조차 Smart Cut을 "실험적(experimental)" 기능으로 경고하는 이유가 수치로 입증된 셈입니다. 5~20분 내외의 기술 데모 스크린캐스트에서는 애매한 스트림 복사나 수제 Smart-Cut보다 **단일 패스 `filter_complex` 재인코딩이 더 정확하고, 용량도 31.6% 더 작으며(1.40 MB vs 2.05 MB), 실행 시간마저 빠릅니다.**

### 2. `silencedetect` 단독 대 SRT 의미론적 컷: 왜 MP4와 SRT를 함께 넘겨야 하는가

무음 자동 제거 도구(`auto-editor`류 또는 `ffmpeg silencedetect`)만으로 충분하지 않으냐는 질문에 대한 답이 Pipeline B 실측에서 명확하게 나옵니다. `silencedetect=noise=-35dB:d=1.2`는 6개 침묵 구간을 잡아내 길이를 67.57초에서 52.97초(-21.6%)로 줄였지만, **전체 출력의 37.2%에 해당하는 592프레임(19.7초)이 그대로 살아남았습니다.**

- **말실수 2건 완전 생존(426프레임 · 14.2초):** 화자가 정상 음량으로 말한 실수 문장(`S03`, `S08`)은 음향 에너지상 정상 발화와 구분할 수 없어 단 1프레임도 잘리지 않았습니다.
- **키보드 타건 창 전환 생존(133프레임 · 4.4초):** 브라우저 문서를 찾던 데스크톱 전환 구간(`S06`, 5.8초) 중 미세한 키보드 클릭음이 `-35 dB` 임계치를 건드려 뒷부분 4.43초가 무음으로 인식되지 않았습니다.

*[그림] 동일한 시간 축 비례로 나란히 배치한 전/후 오디오 파형 실측입니다. Pipeline B는 침묵만 줄어든 반면, SRT 기반 Pipeline C·D는 길이를 50.7% 압축하고 최종 음량을 유튜브 권장 대역(-14.14 LUFS)까지 끌어올립니다.*

*[그림] 5개 ffmpeg 파이프라인의 4축 실측 대시보드입니다. 정확도(누출 0F), 싱크(0.01~8.0 ms), 용량(1.40 MB), 속도(1.01~2.26초)의 파레토 최적점은 Pipeline C·D에 있습니다.*

### 3. 실전 마감 디테일: 15ms 마이크로 `afade`, 2-Pass `loudnorm`, 그리고 SRT 재정렬

단순 `atrim` + `concat`만으로 오디오를 붙이면 파형의 위상과 진폭이 0이 아닌 지점에서 급격히 꺾여 귀에 거슬리는 **스플라이스 팝(click/pop)**이 발생합니다. 이를 검증하기 위해 Pipeline C의 4개 컷 경계(`7.467s`, `14.067s`, `21.100s`, `27.233s`) 전후 ±5ms 구간의 샘플 간 최대 진폭 차분(`max |Δx|`)을 무페이드 대 **15ms 마이크로 `afade`(`t=in` / `t=out`)**로 비교 실측했습니다. 그 결과 4개 경계 모두에서 불연속 점프가 **0.00137~0.00211 → 0.00040~0.00052로 68.6%~79.6% 억제**됐습니다.

음량 정규화(Pipeline D)에서는 단일 패스 동적 `loudnorm` 대신 **2-Pass EBU R128 선형 정규화**를 적용했습니다. Pass 1에서 컷편집 오디오의 실제 통합 음량(`-21.19 LUFS`, True Peak `-4.37 dBTP`, LRA `4.70 LU`, Offset `+0.31`)을 측정해 Pass 2에 주입(`linear=true`)하자, 총 2.261초 만에 **`-14.14 LUFS` / `-1.35 dBTP`**의 방송·유튜브 표준 마스터가 완성됐습니다. 아울러 5개 유지 구간의 누적 오프셋으로 타임스탬프를 재계산하고 `"Data set"` → `"Datasette"`, `"Fly spritz"` → `"Fly Sprites"`를 자동 교정한 `edited.srt`(7큐→5큐)까지 단일 파이프라인에서 생성했습니다.

*[그림] 좌측: 15ms 마이크로 afade가 4개 스플라이스 경계의 불연속 점프를 68.6~79.6% 낮추는 실측과 2-Pass loudnorm 수치입니다. 우측: 컷 구간을 자동 반영하고 도메인 고유명사를 교정한 edited.srt diff입니다.*

## 주석 트랜스크립트 자동화: `video-transcript-page` 스킬 해부와 실전 재현

Simon Willison은 2007년부터 자신의 발표 영상이나 슬라이드를 단독으로 던져 두는 대신, 읽을 수 있는 글과 핵심 스크린샷을 엮은 **주석 트랜스크립트(annotated talks)**를 만들어 왔습니다. 문제는 수작업으로 5분짜리 데모를 글로 옮기고 프레임을 따는 데도 몇 시간이 든다는 점이었습니다. 이번 어드벤트 프로젝트에서 그는 Claude Code와 반복 협업한 결과를 [`simonw/skills/video-transcript-page`](https://github.com/simonw/skills/tree/main/video-transcript-page) 에이전트 스킬로 결정화했습니다.

실제 저장소의 `SKILL.md`와 Python 스크립트 5종(`fetch.py`, `captions.py`, `contact_sheets.py`, `build_page.py`, `build_index.py`)을 직접 해부해 보니, 에이전트 문서화 워크플로에 그대로 이식할 만한 정교한 설계 규칙이 담겨 있었습니다.

- **작업 폴더와 배포 폴더의 철저한 분리:** 수백 MB짜리 원본 MP4·자막·컨택트 시트는 `transcripts-work/dayN/`에 격리하고, 실제 배포·동기화되는 `transcripts/dayN/`에는 `index.html`과 1600px 프레임 묶음(약 1 MB)만 남깁니다. 원본 녹화 폴더(`advent/dayN/`)는 읽기 전용으로 취급합니다.
- **YouTube 자막 함정 회피(`fetch.py` · `captions.py`):** `yt-dlp`에 여러 언어를 한꺼번에 요청하면 조용히 빈 응답이 오거나 `en` 트랙에서 HTTP 429가 뜨므로 `en-orig` 단일 트랙만 요청하며, `--remote-components`(원격 코드 실행 위험)는 명시적으로 금지합니다. 로컬에 `* - edited.srt`가 있으면 마지막 큐 종료 시각과 영상 길이를 대조해 정확한 최종 테이크를 찾습니다.
- **AI 슬롭을 원천 차단하는 "화자 육성" 원칙:** 에이전트가 내용을 새로 작문하지 않고 화자가 실제로 소리 내어 말한 대본을 가볍게 문단화(lightly edited)합니다. 프레임은 20~30초당 1장(5분 기준 약 12장, 최대 15~18장)으로 제한하되, 반쯤 타이핑한 화면이나 로딩 스피너가 아니라 **명령 출력과 결과가 완성된 시점**만 고릅니다.
- **브라우저 검증 게이트:** `build_page.py`는 `@TIME 캡션` + `alt:` 블록의 시간 역전·중복을 에러로 차단하고, 최종 결과물은 브라우저에서 `broken === 0` 이미지 로딩 검사와 Tailscale 프리뷰를 거쳐 발행합니다.

*[그림] 좌측: 본 실험의 out\_d\_mastered.mp4와 edited.srt로 생성한 주석 트랜스크립트 HTML을 Playwright Chromium으로 렌더링한 실물입니다. 우측: simonw/skills/video-transcript-page의 5개 스크립트 구조입니다.*

## 6종 영상 생태계 비교: Descript · LosslessCut · Fieldbook 기존 3종

코딩 에이전트 + `ffmpeg` 워크플로의 자리를 정확히 파악하려면, 기존 GUI 편집기 2종(**Descript**, **LosslessCut v3.70.2**)과 Fieldbook에서 앞서 직접 검증한 코드 기반 영상 스택 3종([HyperFrames](2026-12-11-hyperframes.html), [AI Motion Studio](2026-12-25-ai-motion-studio.html), [Nanolize](2026-12-27-nanolize.html))을 같은 6개 축으로 나란히 비교해야 합니다.

*[그림] 촬영본 편집 3종(Agent+FFmpeg · Descript · LosslessCut)과 코드 기반 영상 생성 3종(HyperFrames · AI Motion Studio · Nanolize)의 6축 정밀 비교표입니다.*

### 1. 촬영본 편집 대안: Descript · LosslessCut과의 비교

- **대 Descript(2026 요금제 기준):** Descript는 화면+웹캠 동시 녹화, 텍스트 기반 단어 삭제, 그리고 강력한 Studio Sound 잡음 제거를 한 앱에 묶은 독보적인 촬영·초기 정제 도구입니다. 그러나 **비용과 안정성·자동화 경계**가 뚜렷합니다. Free 플랜은 월 1 미디어 시간·720p 워터마크로 제한되고, 1080p 무워터마크는 Hobbyist(월 $24, 연 결제 시 $16/월 · 10시간 · 400 AI 크레딧), 4K·팀 기능은 Creator(월 $35, 연 $24/월 · 30시간)가 필요합니다. 특히 업로드하거나 녹화한 **원본 전체 길이**가 미디어 시간에서 차감되므로 20분 원테이크를 매일 찍으면 금세 한도에 닿습니다. 또한 Simon이 겪은 줌 애니메이션 조작의 번거로움과 마지막 날 캐시 크래시처럼, 클라우드 기반 GUI 프로젝트는 Git 버전 관리나 배치 재실행이 불가능합니다. 가장 실용적인 조합은 **Descript(또는 OBS + 로컬 `reusemac`)를 녹화·음질 정제 앞단으로만 쓰고, 컷편집·자막 교정·주석 페이지 발행은 코딩 에이전트 + `ffmpeg`로 넘기는 분업**입니다.
- **대 LosslessCut(`mifi/lossless-cut` v3.70.2, GPL-2.0, GitHub 스타 47,786개):** LosslessCut은 `ffmpeg` 위에 얹은 초고속 무손실 GUI 트리머입니다. 무료 오픈소스이며 수 기가바이트짜리 장시간 강연 녹화를 화질 손실 없이 초 단위로 자를 때 타의 추종을 불허합니다. 다만 본 실험의 Pipeline A·E가 증명했듯, 기본 키프레임 컷은 3초 GOP 기준 최대 수 초의 불필요 화면 누출이 불가피하고 실험적 Smart Cut 역시 코덱·컨테이너 경계 드리프트 위험이 따릅니다. 또한 발화 내용을 이해해 말실수와 재시작을 골라내거나 SRT 오표기를 교정하고 주석 HTML까지 뽑는 의미론적 자동화는 코딩 에이전트만의 영역입니다.

### 2. Fieldbook 기존 영상 스택 3종(HyperFrames · AI Motion Studio · Nanolize)과의 비교

- **대 [HyperFrames](2026-12-11-hyperframes.html)(2026-12-11 실측):** HyperFrames는 촬영본 편집기가 아니라 HTML·CSS·GSAP 컴포지션을 가상 시간(`window.__hf.seek`)으로 1프레임씩 찍어내는 **코드→2D 모션 렌더러**입니다. 동일 워커에서 MP4 MD5 바이트 완전 일치(1080p30 6초 3.7~4.6초, Haiku 초안 ~$0.02/편)를 보여 주지만, 실제 사람 목소리와 터미널 라이브 데모 촬영본을 자르는 용도가 아닙니다. 대신 **Agent+FFmpeg로 편집한 스크린캐스트의 인트로·챕터 타이틀 카드나 데이터 차트 인서트를 HyperFrames로 생성해 `ffmpeg`로 합치는 결합**이 완벽히 맞물립니다.
- **대 [AI Motion Studio](2026-12-25-ai-motion-studio.html)(2026-12-25 실측):** AI Motion Studio는 38종 오픈소스 영상·3D 도구를 64KB 라우팅 규칙과 6개 스킬(앞머리 1,242자), 상용 라이선스 가드레일(25/7/6종)로 묶은 **메타 컨트롤 플레인**입니다. 실제로 그 안의 `pipelines/render-and-master.sh`(0.61초 만에 `-20.40 → -14.02 LUFS` 정규화)는 본 실험의 Pipeline D(`-20.92 → -14.14 LUFS`)와 같은 계보입니다. 차이점은 AI Motion Studio가 "어떤 도구를 고르고 어떤 라이선스를 피할지"를 다루는 상위 라우터라면, Simon의 어드벤트 파이프라인은 **단일 촬영본(MP4+SRT)을 끝까지 컷편집·자막 교정·주석 HTML 발행까지 완주하는 실전 실행 레시피**라는 점입니다.
- **대 [Nanolize](2026-12-27-nanolize.html)(2026-12-27 실측):** NVIDIA Research의 Nanolize(`nano-code2video`)는 Three.js·ModernGL·Blender 코드로 3D·셰이더 영상을 100% SHA-256 결정성(로컬 12초 720p24 8.76~68.36초, 4줄 diff 재편집 8.8초)으로 뽑고 코드 토큰을 -57.4% 줄이는 데 특화돼 있습니다. 반면 실제 개발자의 화면 데모와 육성 설명을 빠르게 편집해 문서화하는 일에는 `ffmpeg` + SRT 파이프라인이 훨씬 적은 토큰과 시간(수 초 렌더링, API 소액)으로 즉각적인 효용을 냅니다.

## 실전 도입 전 짚어야 할 4가지 기술 함정과 선택 가이드

코딩 에이전트에 `ffmpeg` 영상 편집을 맡기는 흐름은 매력적이지만, 이번 직접 재현과 원문 해부를 통해 실무 도입 전에 반드시 차단해야 할 4가지 함정이 확인됐습니다.

*[그림] 좌측: 촬영본 편집과 코드 기반 생성의 상호 보완 포지셔닝입니다. 우측: 본 실측에서 확인한 4대 기술 함정과 표준 회피 규칙입니다.*

1. **`-c copy` 키프레임 스냅과 수제 Smart-Cut의 싱크 붕괴:** 화면 녹화(GOP 2~5초)에서 말실수를 잘라낼 때 `-c copy`는 삭제 구간을 그대로 노출(본 실측 89F/2.97초)하고, MPEG-TS 수제 Smart-Cut은 경계 반올림으로 667 ms 싱크 이탈을 일으킵니다. 5~20분 데모는 처음부터 에이전트 지침에 **"`filter_complex`(`trim`/`atrim` + `setpts=PTS-STARTPTS` + 15ms `afade` + `concat`) 재인코딩 고정"**을 못 박아 두어야 합니다.
2. **`silencedetect` 단독 의존 금지:** 무음 감지만으로는 말실수(426F)와 키보드 타건이 섞인 창 전환(133F)을 걸러내지 못합니다. 반드시 **MacWhisper SRT(의미) + `tile=3x5` 컨택트 시트(화면) + 파형/무음 로그(경계 정밀화)** 3종 신호를 함께 투입해야 합니다.
3. **`loudnorm` 패딩(+67 ms)과 Homebrew `ffmpeg` 필터 부재:** 2-Pass `loudnorm`은 내부 192 kHz 업샘플링 과정에서 오디오 꼬리에 ~67 ms를 덧붙이므로 출력 옵션에 **`-shortest`**(또는 명시적 `atrim`)를 붙여 A/V 길이를 일치시켜야 합니다. 또한 macOS 기본 Homebrew `ffmpeg`에는 `drawtext`와 `libass`(`subtitles`)가 빠져 있으므로, 자막은 번인 대신 YouTube/플레이어 사이드카 `edited.srt`로 제공하고 컨택트 시트는 `contact_sheets.py`처럼 무라벨 시간 출력 방식을 따르는 편이 이식성이 높습니다.
4. **GUI 편집기 캐시 장애와 클라우드 폴더 오염 방지:** Descript 같은 GUI 앱의 캐시 파손에 대비해 원본 화면 녹화 파일은 읽기 전용으로 보관하고, `Timmy6942025/reusemac`(로컬 NVIDIA RE-USE) 같은 오프라인 음성 정제 백업 경로를 확보해 두면 좋습니다. 또한 `video-transcript-page` 스킬처럼 수백 MB 작업 폴더(`transcripts-work/`)와 1 MB 배포 폴더(`transcripts/`)를 분리해야 Dropbox·Git 저장소 오염을 막을 수 있습니다.

## 총평: 누구에게 맞고, 어떻게 조합해야 하는가

Simon Willison의 Datasette 비디오 어드벤트 캘린더 회고가 던지는 가장 큰 메시지는 "프론티어 코딩 에이전트가 이미 실용적인 비선형 영상 편집기(NLE) 역할을 대체하기 시작했다"는 사실입니다. 핵심은 거창한 영상 생성 AI가 아닙니다. **원테이크 녹화 규율 + MacWhisper SRT + 컨택트 시트·파형 우회 인지 + 결정적 `ffmpeg filter_complex` + `video-transcript-page` 스킬**이라는 단순하고 투명한 조합만으로, 5분짜리 기술 데모와 읽을 수 있는 주석 문서까지 30분 안에 반복 생산할 수 있습니다.

- **즉시 도입을 권장하는 경우:** 오픈소스 메인테이너, DevRel, 사내 플랫폼 팀처럼 제품·CLI·대시보드 스크린캐스트를 꾸준히 만들어 유튜브와 문서 사이트에 동시 발행해야 하는 팀에 가장 강력합니다.
- **권장 하이브리드 조합:** 라이브 화면 녹화·초기 음질 정제는 **OBS + 로컬 `reusemac`**(또는 Descript)으로, 인트로·차트 모션 카드는 **[HyperFrames](2026-12-11-hyperframes.html)**로, 컷편집·`-14 LUFS` 마스터링·SRT 교정·주석 HTML 발행은 **코딩 에이전트 + `ffmpeg` + `video-transcript-page` 스킬**로 분업하는 구성이 비용·품질·Git 재현성 모두에서 가장 균형이 뛰어납니다.

## 검증 환경 · 실측 요약 · 재현 명령어

|  |  |
| --- | --- |
| 1차 출처 | Simon Willison 「[Datasette video advent calendar retrospective](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/)」(2026-12-29) · `simonw/datasette.io/advent.yaml`(25편) · `simonw/skills/video-transcript-page`(5스크립트) · `Timmy6942025/reusemac` · `mifi/lossless-cut` v3.70.2 |
| 검증 환경 | Apple Silicon macOS · `ffmpeg 8.1.1` (Homebrew, `afade`/`loudnorm`/`silencedetect`/`tile`/`showwavespic` 내장 · `drawtext`/`libass` 미내장) · macOS `say -v Daniel` · Python 3.12 · Pillow 13.0.0 · NumPy 2.5.5 · Playwright Chromium 1255 |
| 합성 원본 실측 | `raw_take.mp4`: 1280×720@30fps H.264(CRF 18, GOP=90/3.000s, IDR 키프레임 23개), AAC 48kHz 128k, 67.566초(2,027F), 2.988 MB, -20.92 LUFS, TP -3.84 dBTP, LRA 10.1 LU. 정상 KEEP 5구간 목표 합계 33.333초(1,000F, -50.7%) |
| 5대 파이프라인 | A(`-c copy`): 0.062s · 36.054s(+2.721s) · 2.052 MB · 누출 89/1,084F(SILENCE 84 + FLUB 5) · A/V 64.0ms | B(`silencedetect` 단독): 1.433s · 52.967s(+19.633s) · 2.312 MB · 누출 592/1,590F(FLUB 426 + SWITCH 133 + SILENCE 33) | C(SRT+`filter_complex`+15ms `afade`): 1.010s · 33.333s(0.000s) · 1.402 MB · 누출 0/1,000F · A/V 0.01ms · 스플라이스 점프 -68.6~-79.6% | D(+2-Pass `loudnorm`): 2.261s · -21.19→-14.14 LUFS · TP -1.35 dBTP · 1.406 MB · 패딩 67.0ms(`-shortest` 적용 시 8.0ms) | E(Hybrid Smart-Cut, 63.0% 복사): 3.039s · 34.000s(+0.667s) · 2.051 MB · A/V 667.0ms(22F 중복) |
| 임시 파일 정리 | 모든 합성 MP4·WAV·중간 렌더링·컨택트 시트·캐시는 검증·캡처 종료 후 저장소 밖 임시 디렉터리 전체를 `rm -rf`로 완전 삭제했습니다. |

```
# 1) 오디오 미지원 에이전트용 파형 이미지 + 무음 구간 + 컨택트 시트 생성
ffmpeg -i raw_take.mp4 -filter_complex \
  "aformat=channel_layouts=mono,showwavespic=s=1600x200:colors=#334155:scale=sqrt" \
  -frames:v 1 wave_raw.png
ffmpeg -i raw_take.mp4 -af silencedetect=noise=-35dB:d=1.2 -f null -
python3 contact_sheets.py raw_take.mp4 ./sheets --step 5 --cols 3 --rows 5

# 2) SRT 기반 프레임 정확 컷 + 15ms 마이크로 페이드 + 2-Pass loudnorm(-14 LUFS) + -shortest
ffmpeg -i raw_take.mp4 -filter_complex "
  [0:v]trim=start=2.600:end=10.067,setpts=PTS-STARTPTS[v0];
  [0:a]atrim=start=2.600:end=10.067,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.015,afade=t=out:st=7.452:d=0.015[a0];
  ...
  [v0][a0]...[v4][a4]concat=n=5:v=1:a=1[vout][acat];
  [acat]loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=-21.19:measured_LRA=4.70:measured_TP=-4.37:measured_thresh=-31.35:offset=0.31:linear=true[aout]
" -map "[vout]" -map "[aout]" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart out_mastered.mp4
```
