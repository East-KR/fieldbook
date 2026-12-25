---
name: 2026-12-25-ai-motion-studio
description: "원문 글: AI Motion Studio, 38종 영상·3D 도구를 묶는 에이전트 컨트롤 플레인. 코딩 에이전트가 모션그래픽, 3D·CAD, 영상 편집, 자막, 오디오 분야의 오픈소스 도구 38종을 번들링 없이 작업별 라우팅 규칙과 모듈형 스킬로 지휘하는 컨트롤 플레인입니다."
metadata:
  type: "article"
  title: "AI Motion Studio, 38종 영상·3D 도구를 묶는 에이전트 컨트롤 플레인"
  date: "2026-12-25"
  repo: "gmidave/ai-motion-studio"
  tags: ["AI×FE", "영상", "애니메이션", "에이전트 스킬", "워크플로"]
  reading_minutes: 22
  byline: "github.com/gmidave/ai-motion-studio 읽는 데 22분 커밋 749a2ed (2026-12-17)"
  human_page: "../../site/2026-12-25-ai-motion-studio.html"
---

# AI Motion Studio, 38종 영상·3D 도구를 묶는 에이전트 컨트롤 플레인

코딩 에이전트가 모션그래픽, 3D·CAD, 영상 편집, 자막, 오디오 분야의 오픈소스 도구 38종을 번들링 없이 작업별 라우팅 규칙과 모듈형 스킬로 지휘하는 컨트롤 플레인입니다.

## 요약

코딩 에이전트가 모션그래픽, 3D·CAD, 영상 편집, 자막, 오디오 분야의 오픈소스 도구 38종을 번들링 없이 작업별 라우팅 규칙과 모듈형 스킬로 지휘하는 컨트롤 플레인입니다.

**판정: 라우팅 구조와 라이선스 가드레일 중심 참고 권장** 외부 저장소 38종을 벤더링하지 않고 64KB 컨트롤 플레인과 상용 라이선스 가드레일로 엮은 설계는 실용적입니다. 다만 커밋 3개 초기 상태라 HyperFrames·Motion Canvas 스타터 템플릿 결함과 macOS 의존성 누락이 확인되었으므로, 저장소를 그대로 쓰기보다 라우팅 규칙과 FFmpeg 마스터링 파이프라인을 팀 환경에 맞게 골라 다듬어 쓰는 편이 낫습니다.

### 로컬 CPU 환경의 컨트롤 플레인 및 템플릿 7종 검증 흐름 (1회)

1. **구조·설치기 점검**: 33개 파일(64KB)과 스킬 6종(앞머리 1,242자)을 분석하고 `install.sh --check`의 버전·라이브러리 미검사 지점을 확인했습니다.
2. **HyperFrames 보정**: 원본 템플릿의 크기 속성 누락으로 1080×1920 잘림이 발생해 4개 속성을 보정하자 lint 0오류, 1080p60 4.0초에 통과했습니다.
3. **Remotion·마스터링**: Remotion은 수정 없이 34.48초에 렌더되었고, `render-and-master.sh`가 0.61초 만에 음량을 -20.40에서 -14.02 LUFS로 맞췄습니다.
4. **3D·CAD·모션 캔버스**: Three.js와 trimesh GLB 생성은 즉시 성공했고, Motion Canvas는 Vite 5·설정·UI 패키지 3곳을 보완해 에디터를 띄웠습니다.
5. **Manim·자막 제약 확인**: MoviePy 2.1.2와 Tone.js는 동작했으나 Manim의 `pycairo` 빌드와 macOS 기본 FFmpeg의 `libass` 부재를 확인했습니다.

### 38개 도구를 끌어넣는 대신 64KB 에이전트 컨트롤 플레인으로 묶었습니다

`gmidave/ai-motion-studio`는 Node, Python, C++, CUDA, GPL과 비상업 라이선스가 뒤섞인 오픈소스 38종을 벤더링하지 않고 에이전트 지침(`AGENTS.md`, `CLAUDE.md`)과 모듈형 스킬 6종, 7개 프로필 설치기(`setup/install.sh`)로 지휘합니다.

6개 스킬의 상시 노출 앞머리 합계는 1,242자로 가볍고, `renders/`와 `media/`를 git 밖으로 분리합니다. 다만 호스트 전용 플러그인 매니페스트는 없으며, `install.sh --check`는 Python 최소 버전이나 Manim용 `cairo`·FFmpeg `libass` 지원 여부까지는 검사하지 않습니다.

*[그림] 33개 파일(64KB)이 라우팅 규칙, 도메인 스킬 6종, 스타터 템플릿 7종, 파이프라인 4종으로 나뉘는 전체 구조입니다.*

*[그림] 격리된 HOME에서 실행한 install.sh --check 결과와 7개 설치 프로필의 실제 동작 및 누락된 점검 항목입니다.*

### HyperFrames 템플릿은 크기 속성 누락으로 세로 잘림이 발생했고, 보정 후 4.0초에 통과했습니다

`templates/hyperframes/index.html` 원본에는 `data-width`와 `data-height`가 빠져 있어 `hyperframes 0.10.70`으로 그대로 렌더링하자 기본값인 1080×1920 세로 영상(7.4초)으로 출력되며 가로 제목 우측이 절단되었습니다.

루트 요소에 `data-start="0"`, `data-width="1920"`, `data-height="1080"`, `data-no-timeline`을 추가하자 `lint` 오류가 0건으로 사라졌고, 1920×1080 60fps MP4(1.1MB)가 4.0초 만에 깔끔하게 렌더링되었습니다.

*[그림] 원본 HTML의 1080×1920 절단 출력과 속성 4개 보정 후 1920×1080 정상 출력 비교입니다.*

*[그림] 속성 보정 후 4.0초 만에 렌더링된 60fps 타임라인 키프레임 4장입니다.*

### Remotion은 수정 없이 통과했고, FFmpeg 마스터링은 -14 LUFS를 맞췄지만 9:16 크롭은 제목을 자릅니다

`templates/remotion`은 별도 수정 없이 34.48초 만에 1080p60 MP4(338.5KB)를 렌더링했습니다. `node_modules` 용량은 266MB로 HyperFrames(113MB)의 2.4배였으며 출력 픽셀 포맷은 `yuvj420p`였습니다.

`pipelines/render-and-master.sh`는 합성 4화음 오디오의 음량을 0.61초 만에 `-20.40 LUFS`에서 `-14.02 LUFS`로 정확히 정규화했습니다. 반면 가로형 타이틀 카드에 `9:16` 옵션을 쓰면 중앙 크롭으로 제목 좌우가 잘리므로 세로 영상은 제작 단계부터 1080×1920으로 만들어야 합니다.

*[그림] 수정 없이 1회에 통과한 Remotion StudioIntro.tsx의 60fps 스프링 키프레임입니다.*

*[그림] FFmpeg 마스터링의 음량 정규화 실측 수치와 9:16 중앙 크롭 시 실제 텍스트 절단 화면입니다.*

### Three.js와 CAD/trimesh는 즉시 동작했고, Motion Canvas는 결함 3곳을 고친 뒤 에디터가 열렸습니다

`templates/threejs/index.html`은 설치 없이 `importmap`으로 Three.js 0.172.0을 불러와 오류 0건으로 3점 조명 토러스 매듭을 렌더링했습니다. `templates/cad-trimesh`는 `trimesh` 폴백으로 5.94초 만에 3,328면 GLB를 만들었으나, `pipelines/glb-preview.py`가 GLB의 `Scene` 분기에서 `watertight` 필드를 생략하는 한계가 확인되었습니다.

`templates/motion-canvas`는 `vite@^6` peer 충돌(`ERESOLVE`), `vite.config.ts`·`tsconfig.json` 부재, `@motion-canvas/ui` 누락 세 곳을 모두 보완한 뒤에야 Motion Canvas 3.17.2 에디터가 정상 구동되었습니다.

*[그림] 단일 HTML로 오류 없이 렌더링된 Three.js 0.172.0 스튜디오 샷의 두 회전 위상입니다.*

*[그림] cad-trimesh가 생성한 hero\_token.glb의 솔리드·와이어프레임과 glb-preview.py 실측 JSON입니다.*

### Motion Canvas 복구 결과와 Tone.js, Manim, 자동 자막 파이프라인의 로컬 제약입니다

결함 세 곳을 보완한 Motion Canvas 3.17.2 에디터는 `intro.tsx` 장면을 오류 0건으로 재생했습니다. `templates/tonejs/index.html`(Tone.js 15.0.4)과 `MoviePy 2.1.2`(2.80초 설치)도 로컬에서 정상 동작했습니다.

반면 `manim 0.22.1`은 macOS에서 `pkg-config`와 시스템 `cairo` 부재로 `pycairo` 빌드가 실패했고, `auto-captions.sh`는 `whisper-cli`뿐 아니라 기본 Homebrew FFmpeg에 `libass`(`subtitles`) 필터가 빠진 점까지 사전 확인이 필요했습니다.

*[그림] 결함 3곳을 복구한 뒤 구동된 Motion Canvas 3.17.2 라이브 에디터와 오류 추적 기록입니다.*

*[그림] Tone.js 15.0.4, Manim 대 MoviePy 2.1.2, auto-captions.sh의 로컬 제약 검증 결과입니다.*

### 가장 값진 자산은 38종 라이선스 가드레일과 단독 엔진 대비 명확한 역할 경계입니다

38개 도구를 상용 허용 25종, 외부 격리 카피레프트 7종, 상용 제한·비상업·지역 배제 6종으로 나누고 `AGENTS.md`와 `CLAUDE.md`에 직접 심어 둔 점이 핵심 강점입니다. `Hunyuan3D-2`의 한국·EU·영국 제외 조항과 `gaussian-splatting` 대 `gsplat`, `AudioCraft` 비상업 가중치, `Chatterbox` 은퇴까지 정확히 경고합니다.

단일 HTML 영상만 필요하다면 HyperFrames나 Remotion 단독 사용이 더 안정적이지만, 여러 영상·3D 도구를 오가는 에이전트 워크플로의 설계 기준서와 법적 가드레일로는 참고 가치가 충분합니다.

*[그림] 38개 도구의 라이선스 가드레일 분류와 6개 도메인별 CPU·NVIDIA GPU 요구 분포입니다.*

*[그림] AI Motion Studio 컨트롤 플레인과 HyperFrames·Remotion·Manim/Motion Canvas·ComfyUI/Blender MCP의 포지션 비교입니다.*

### 직접 측정한 주요 수치, 1회 실험 기준

- 64 KB / 1,242 자: 저장소 전체 33개 파일 크기와 6개 스킬 상시 노출 앞머리 합계
- 4.0 vs 34.5 초: 1080p60 5초 렌더 실측: HyperFrames(보정 후) 대 Remotion(초기 번들 포함), 1회
- -20.4 → -14.0 LUFS: `render-and-master.sh` 음량 정규화 실측 결과(0.61초), 1회
- 25 / 7 / 6 종: 38개 도구의 라이선스 분류: 상용 허용 / 카피레프트 / 제한·비상업·지역 배제

### 검증 결과 요약

**직접 확인한 강점**

- 38개 외부 저장소를 벤더링하지 않고 64KB 라우팅 규칙과 1,242자 앞머리 스킬 6종으로 제어합니다.
- `Hunyuan3D-2` 한국 제외, `gaussian-splatting` 비상업, `AudioCraft` 가중치, `Chatterbox` 은퇴 등 상용 라이선스 가드레일이 촘촘합니다.
- `templates/remotion`, `threejs`, `tonejs`, `cad-trimesh`, `pipelines/render-and-master.sh`가 로컬 CPU 환경에서 정상 동작했습니다.

**결함과 한계**

- 커밋 3개 초기 단계라 `templates/hyperframes`의 1080×1920 세로 잘림과 `templates/motion-canvas`의 설치·설정·UI 패키지 3중 누락이 남아 있습니다.
- `setup/install.sh --check`가 Python 최소 버전, Manim용 `cairo`·`pkg-config`, FFmpeg `libass` 지원 여부를 검사하지 못합니다.
- `glb-preview.py`가 GLB `Scene` 분기에서 `watertight`를 생략하고, `render-and-master.sh`의 `9:16` 옵션은 가로형 제목을 잘라냅니다.

### 컨트롤 플레인 대 단독 영상·3D 엔진 선택 기준

**AI Motion Studio (컨트롤 플레인)**

- 모션·3D·CAD·편집·자막·오디오 38종 중 작업별 엔진 분기와 상용 라이선스 가드레일을 제공합니다.
- 64KB 텍스트 기반이라 저장소가 가볍고 필요한 프로필만 온디맨드로 설치합니다.
- 초기 저장소이므로 스타터 템플릿 결함과 로컬 의존성은 직접 보완해야 합니다.

**HyperFrames·Remotion·ComfyUI 단독**

- HyperFrames(113MB, 4.0초)와 Remotion(266MB, 34.5초)은 웹 기반 모션그래픽 단독 작업에서 즉시 안정적으로 돌아갑니다.
- Manim·Motion Canvas는 수식·절차적 도식에, ComfyUI·Blender MCP는 고품질 VFX·오프라인 3D에 특화되어 있습니다.
- 여러 도구를 넘나드는 라우팅 규칙과 통합 라이선스 방어선은 팀이 직접 작성해야 합니다.

### 활용 시나리오

- **사내 영상·데모 자동화용 에이전트 라우팅과 라이선스 가드레일을 구축할 때** [직접 확인]: `AGENTS.md`, `CLAUDE.md`, `THIRD_PARTY_NOTICES.md`의 작업 분기표와 상용 제한 목록을 팀 저장소에 이식해 에이전트의 도구 오용을 막습니다.
- **HyperFrames·Remotion 출력물을 60fps 및 -14 LUFS로 자동 마스터링할 때** [직접 확인]: 보정된 HyperFrames나 Remotion MP4를 `pipelines/render-and-master.sh`에 연결해 0.6초 만에 소셜 호환 음량과 `faststart`를 적용합니다.
- **파라메트릭 GLB를 생성하고 렌더링 전에 메시 품질을 자동 검증할 때** [직접 확인]: `uv` 격리 환경에서 `trimesh`로 GLB를 생성하고 `glb-preview.py`의 `Scene` 분기에 `watertight`·`body_count` 검사를 보태 품질 게이트로 씁니다.
- **CUDA GPU 워크스테이션에서 Blender MCP·TRELLIS·gsplat 3D 파이프라인을 결합할 때** [아이디어]: 로컬 CPU 환경에서는 GPU 도구와 Blender 포트 9876 연동을 실행하지 못해 문서와 설정 파일 구조만 확인했습니다.

### 설치 전 확인 사항

- [중간] `./setup/install.sh core`는 `HYPERFRAMES_NO_TELEMETRY=1` 없이 `npx --yes hyperframes skills update`를 바로 실행해 텔레메트리와 전역 스킬 경로에 영향을 줄 수 있습니다.
- [낮음] 원본 `templates/hyperframes/index.html`은 `data-width`·`data-height`가 빠져 1080×1920으로 잘려 렌더되고, `templates/motion-canvas`는 Vite 6 충돌과 설정·UI 패키지 누락으로 설치가 실패합니다.
- [낮음] macOS 기본 Homebrew `ffmpeg`에는 `libass`(`subtitles`) 필터가 없고 `pkg-config`·`cairo`가 없으면 Manim 빌드가 실패하며, `LICENSE` 하단 주석으로 GitHub API는 라이선스를 `NOASSERTION`으로 인식합니다.

### 안전한 환경 점검과 핵심 마스터링 시작 명령

전체 설치(`all`) 대신 `--check`로 머신 상태만 먼저 확인하고 HyperFrames는 텔레메트리를 꺼서 프로젝트 로컬에 고정 설치합니다.

```
git clone https://github.com/gmidave/ai-motion-studio.git
cd ai-motion-studio
./setup/install.sh --check
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.70
./pipelines/render-and-master.sh renders/raw.mp4 renders/final.mp4 keep
```

## 세 줄 요약

- `gmidave/ai-motion-studio`는 Node, Python, C++, CUDA, GPL·비상업 라이선스가 뒤섞인 오픈소스 38종을 한 저장소에 끌어넣는 대신, **64KB 분량의 라우팅 규칙(`AGENTS.md`·`CLAUDE.md`)과 6개 스킬, 프로필 설치기, 스타터 템플릿 7종, 파이프라인 4종**으로 묶은 경량 컨트롤 플레인입니다.
- 로컬 macOS 환경에서 직접 실행한 결과 **Remotion, Three.js, Tone.js, CadQuery→trimesh 폴백, FFmpeg `-14 LUFS` 마스터링은 즉시 동작**했으나, `templates/hyperframes`의 크기 속성 누락(1080×1920 세로 잘림), `templates/motion-canvas`의 Vite 6 충돌과 설정·UI 패키지 누락, `glb-preview.py`의 `Scene` 분기 `watertight` 미출력 같은 초기 템플릿 결함도 함께 확인했습니다.
- 전체 커밋이 3건인 초기 공개 저장소이므로 스타터 코드를 그대로 복붙해 쓰기보다, **라이선스 가드레일(한국·EU·영국 제외 조항과 비상업 가중치 경고)과 작업 분기 구조, FFmpeg 마스터링 규칙을 참고해 팀 자체 워크플로로 다듬는 용도**에 가장 잘 맞습니다.

코딩 에이전트로 제품 출시 영상이나 3D 데모 클립을 제작하려 하면 금세 도구 파편화에 부딪힙니다. HTML 기반 모션그래픽에는 HyperFrames나 Remotion이, 수식·도식 해설에는 Manim이나 Motion Canvas가, 웹 3D에는 Three.js가, 오프라인 스튜디오 렌더에는 Blender MCP가, 최종 음량 정규화와 자막 합성에는 FFmpeg와 whisper.cpp가 각기 따로 필요합니다. 이 38개 오픈소스 저장소를 하나의 모노레포에 묶어 두면 용량만 수십 GB로 불어날 뿐 아니라 Node·Python·Rust·CUDA 환경 충돌과 GPL·비상업 라이선스 혼입 문제가 곧바로 터집니다.

`gmidave/ai-motion-studio`는 이 문제를 "도구 번들링 대신 에이전트 컨트롤 플레인 구축"이라는 방향으로 푼 저장소입니다. 공개 8일 만에 GitHub 스타 569개와 포크 74개를 모았지만, 실제 저장소를 열어 보면 총 33개 파일, 1,355줄, 64KB 크기에 커밋도 3개뿐입니다. 겉보기 화려한 38종 목록 뒤에 실제 에이전트 라우팅 구조와 라이선스 통제가 얼마나 치밀한지, 그리고 동봉된 템플릿 7종과 파이프라인 스크립트 4종이 로컬 환경에서 실제로 끝까지 렌더링되는지 직접 실행해 검증했습니다.

## 38개 도구를 번들링하지 않고 지휘하는 컨트롤 플레인 해부

이 저장소의 본체는 영상 렌더러나 3D 엔진이 아닙니다. 에이전트(Codex, Claude Code, Cursor)가 저장소를 열었을 때 어떤 상황에서 어떤 외부 도구를 호출하고 어떤 라이선스 함정을 피해야 하는지 지시하는 **라우팅 계층(64KB)**입니다. 외부 업스트림 저장소는 단 하나도 벤더링하지 않으며, 결과물과 모델 가중치 경로(`renders/`, `media/`)는 `.gitignore`로 분리합니다.

*[그림] AI Motion Studio의 전체 구조입니다. 33개 파일(64KB)이 라우팅 규칙, 모듈형 스킬 6종, 프로필 설치기, 템플릿·파이프라인 4계층으로 나뉩니다.*

### AGENTS.md와 CLAUDE.md, 그리고 앞머리 1,242자의 스킬 6종

컨트롤 플레인의 진입점은 `AGENTS.md`(33줄, 3,219바이트)와 `CLAUDE.md`(13줄, 1,263바이트)입니다. 두 파일은 단순 도구 소개 대신 네 가지 운영 원칙(Golden Rules)과 11개 행으로 된 작업-도구 라우팅 표를 에이전트에 부여합니다. 모션그래픽은 `HyperFrames + Remotion + FFmpeg` 핵심 3종에서 출발하고, 3D가 필요할 때만 `Blender MCP + Three.js + TRELLIS`를 얹으며, 상용 납품 전 라이선스를 먼저 검증하라는 규칙을 최상단에 고정합니다.

세부 실행 지침은 Agent Skills 표준 형식의 `skills/*/SKILL.md` 6개 파일로 쪼개 두었습니다. 각 스킬은 17~25줄, 파일당 0.9~1.5KB로 매우 간결합니다. 호스트 에이전트가 세션 시작 시 상시 노출하는 6개 스킬의 YAML 앞머리(`name`, `description`) 합계는 **1,242자**에 불과해 컨텍스트 창을 거의 잠식하지 않습니다. 앞서 분석한 [DemoLab](2026-12-24-demolab.html)(스킬 4종 앞머리 1,470자)보다도 가벼운 예산으로 6개 제작 도메인을 분기합니다.

| 도메인 스킬 | 분량 | 앞머리 | 기본 권장 도구 | 연결 템플릿·파이프라인 |
| --- | --- | --- | --- | --- |
| `motion-graphics` | 22줄 (1,512B) | 208자 | HyperFrames(기본), Remotion, Manim, Motion Canvas, MoviePy | `templates/hyperframes`, `remotion`, `manim`, `motion-canvas` |
| `3d-and-cad` | 23줄 (1,487B) | 209자 | Three.js, Blender MCP, CadQuery, Manifold, trimesh | `templates/threejs`, `cad-trimesh`, `pipelines/glb-preview.py` |
| `ai-video-and-splatting` | 25줄 (1,544B) | 262자 | gsplat+Nerfstudio(상용 기본), TRELLIS, Wan2.2, ComfyUI, rembg | `pipelines/cutout-and-composite.py` |
| `editing-and-export` | 24줄 (1,139B) | 191자 | FFmpeg(기본), yt-dlp, LosslessCut, OpenCut(classic) | `pipelines/render-and-master.sh` |
| `captions-and-subtitles` | 21줄 (904B) | 162자 | whisper.cpp + FFmpeg 자막 번인 | `pipelines/auto-captions.sh` |
| `voice-and-audio` | 17줄 (1,238B) | 210자 | Tone.js(상용 기본), adefossez/demucs, Fish Speech(주의) | `templates/tonejs/index.html` |

다만 호스트 호환성 측면에서는 한계가 뚜렷합니다. `AGENTS.md`와 `CLAUDE.md`는 저장소 루트에 직접 열어 작업하는 방식을 전제하며, [DemoLab](2026-12-24-demolab.html)처럼 `.claude-plugin/plugin.json`이나 `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json` 매니페스트를 별도로 두지는 않았습니다. 또한 `skills/` 내용이 도구 선택 요약과 명령어 2~3줄 수준이라, 실제 장면 작성 시에는 [HyperFrames](2026-12-11-hyperframes.html)처럼 업스트림 도구가 자체 제공하는 상세 스킬을 추가로 설치해 보완해야 합니다.

### 프로필별 설치기(setup/install.sh)의 설계와 빈틈

`setup/install.sh`(187줄)는 38개 도구를 한꺼번에 깔지 않도록 `--check` 진단 모드와 7개 설치 프로필(`core`, `motion`, `3d`, `ai-3d`, `ai-video`, `editing`, `audio`)을 제공합니다. 무거운 GPU 도구인 `ai-3d`(nerfstudio, gsplat)는 `nvidia-smi`가 없으면 설치를 건너뛰고 명령어만 안내하며, ComfyUI와 Wan2.2도 git 저장소 바깥에 클론하도록 분리했습니다. Python 패키지 설치는 `uv`가 있으면 `uv pip install`을 우선 사용하고 없으면 `pip3 --user`로 내려갑니다.

*[그림] 격리된 가짜 HOME에서 실행한 ./setup/install.sh --check 출력과 7개 프로필의 실제 동작 분석입니다.*

실제로 macOS(Apple Silicon, Node v24.16.0, FFmpeg 8.1.1, 시스템 Python 3.9.6)에서 `./setup/install.sh --check`를 실행해 보니, 환경 진단이 놓치는 실무 제약 세 가지가 드러났습니다.

- **런타임 최소 버전 미검사:** 안내문에는 `Node.js 22.19+`와 `Python 3.10+`를 요구하지만, 실제 `check_bin` 함수는 `command -v`로 바이너리 존재 여부만 확인합니다. macOS 기본 `/usr/bin/python3`(3.9.6)도 초록색 `✓`로 통과했습니다.
- **네이티브 빌드 라이브러리와 FFmpeg 필터 미점검:** `motion` 프로필이 설치하는 Manim은 macOS에서 `pkg-config`와 `cairo` C 라이브러리가 필수이고, `auto-captions.sh`는 FFmpeg의 `libass`(`subtitles` 필터)가 필요하지만 `--check`는 이를 검사하지 않습니다.
- **`core` 프로필의 전역 스킬 부수효과:** `./setup/install.sh core`는 내부에서 `npx --yes hyperframes skills update`를 바로 호출합니다. 이전 [HyperFrames 분석](2026-12-11-hyperframes.html)에서 확인했듯 `HYPERFRAMES_NO_TELEMETRY=1` 없이 실행하면 텔레메트리와 전역 에이전트 경로 변경이 수반되므로, 격리 환경이나 프로젝트 로컬 설치를 원하는 팀은 주의해야 합니다.

## 핵심 모션 스택 실측: HyperFrames, Remotion, FFmpeg 마스터링

문서상 "Rule #1"로 강조하는 핵심 3종(`HyperFrames + Remotion + FFmpeg`)을 저장소 바깥의 격리 작업 공간에서 직접 설치하고, 저장소에 동봉된 템플릿과 마스터링 파이프라인을 그대로 실행해 결과를 비교했습니다. 브라우저는 추가 다운로드 없이 기존 Playwright 캐시의 Chromium과 시스템 Chrome을 연결해 네트워크 변수를 줄였습니다.

### HyperFrames 템플릿: 크기 속성 누락으로 1080×1920 세로 잘림 발생

`templates/hyperframes/index.html`(71줄)은 `1920×1080` 가로형 타이틀 카드를 CSS `@keyframes rise`로 애니메이션하는 단일 HTML 파일입니다. `hyperframes@0.10.70`을 프로젝트 로컬에 설치(78개 패키지, 2.03초, `node_modules` 113MB)한 뒤, 동봉된 `templates/hyperframes/README.md`의 안내 명령대로 `npx hyperframes lint`와 `npx hyperframes render --output`을 원본 그대로 실행했습니다.

```
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_BROWSER_PATH="$CHROME_SHELL" \
  npx hyperframes lint .
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_BROWSER_PATH="$CHROME_SHELL" \
  npx hyperframes render --output ../renders/hyperframes-raw.mp4
```

*실행 결과*

```
✗ [index.html:60:3] root_missing_dimensions: Root composition is missing `data-width` or `data-height`.
✗ missing_timeline_registry: Missing `window.__timelines` registration.
⚠ [index.html:60:3] missing_data_no_timeline: This composition has no `window.__timelines` registration...
◇ 2 error(s), 1 warning(s)

◇ renders/hyperframes-raw.mp4
  1.3 MB · 5.0s video · rendered in 7.4s (wall 9.38s)
# ffprobe 결과: codec=h264, width=1080, height=1920, pix_fmt=yuv420p, fps=60
```

예상 밖의 결함이 바로 드러났습니다. CSS에는 `html, body { width: 1920px; height: 1080px; }`가 적혀 있지만, 60번째 줄의 루트 요소 `<div class="stage" data-composition-id="studio-intro" data-duration="5" data-fps="60">`에 `data-width="1920"`과 `data-height="1080"`이 빠져 있었습니다. HyperFrames 0.10.70은 크기 속성이 없으면 기본값인 `1080×1920`(9:16 세로형)으로 캔버스를 잡기 때문에, 1920px 가로형 제목인 `Studio-Grade Motion Built`의 오른쪽 절반이 그대로 잘려 나가고 하단은 빈 여백으로 남았습니다.

*[그림] 왼쪽이 저장소 원본 HTML을 그대로 렌더링한 1080×1920 출력(제목 우측 절단), 오른쪽이 속성 4개를 보정한 1920×1080 정상 출력입니다.*

루트 태그에 `data-start="0" data-width="1920" data-height="1080" data-no-timeline` 네 속성을 추가해 다시 검증하자 `npx hyperframes lint`가 오류 0건, 경고 0건으로 통과했습니다. 렌더링 시간도 7.4초에서 **4.0초(실시간 4.79초)**로 46% 단축되었고, 1920×1080 60fps H.264(`yuv420p`, 1.1MB) 영상이 깨짐 없이 출력되었습니다. CSS 키프레임만으로 작성한 배지(0.2s), 제목(0.45s), 본문(0.75s) 순차 등장도 가상 시간 캡처로 정확히 기록되었습니다.

*[그림] 속성 보정 후 4.0초 만에 렌더링된 1920×1080 60fps MP4의 구간별 키프레임입니다(8워커 병렬 캡처).*

### Remotion 템플릿: 수정 없이 1회 통과, 설치 크기와 초기 번들링 시간은 더 큼

`templates/remotion/`은 React 19와 Remotion 4.0 조합의 `StudioIntro.tsx`(33줄, 300프레임 60fps)를 담고 있습니다. 별도 수정 없이 `npm install`과 `npx remotion render StudioIntro`를 실행한 결과 오류 없이 한 번에 1920×1080 60fps MP4가 생성되었습니다. `spring({ damping: 16, stiffness: 110 })` 물리 곡선으로 제목과 부제가 아래에서 위로 부드럽게 안착하는 동작도 프레임 단위로 깔끔했습니다.

*[그림] templates/remotion은 수정 없이 1회에 1920×1080 60fps(338.5KB) 렌더링을 완료했습니다.*

같은 5초 1080p60 타이틀 카드를 두 엔진으로 실측한 차이는 명확합니다. HyperFrames는 `node_modules`가 **113MB(78개 패키지, 설치 2.03초)**, 보정 후 렌더링이 **4.0초**인 반면, Remotion은 `node_modules`가 **266MB(241개 패키지, 설치 13.42초)**, Webpack 초기 번들링을 포함한 첫 렌더링에 **34.48초**가 들었습니다. 대신 출력 파일 크기는 Remotion이 338.5KB(541kbps)로 HyperFrames 기본 CRF 16 출력(1.1MB, 1.89Mbps)보다 작았습니다. 한 가지 눈에 띈 점은 Remotion 출력의 픽셀 포맷이 `yuvj420p`(Full-range)였다는 사실입니다.

### FFmpeg 마스터링 파이프라인: -14 LUFS 음량 정규화와 9:16 크롭의 함정

AI Motion Studio의 모든 모션 스킬은 최종 산출물을 `pipelines/render-and-master.sh`(39줄)에 통과시키도록 규정합니다. 이 스크립트는 `ffprobe`로 오디오 스트림 존재 여부를 확인해 오디오가 있으면 `loudnorm=I=-14:TP=-1.5:LRA=11`과 AAC 192k(48kHz)를, 무음이면 `-an`을 자동 적용하고, H.264 CRF 18과 `-movflags +faststart`로 소셜 플랫폼(X, YouTube, Reels) 호환 MP4를 만듭니다.

검증을 위해 보정된 HyperFrames 영상에 `templates/tonejs`와 같은 4화음(C3-G3-D4-E4) 합성 오디오 트랙(`-20.40 LUFS`)을 입혀 마스터링한 결과, **0.61초** 만에 통합 음량이 **`-14.02 LUFS`**(True Peak `-4.02 dBTP`)로 정확히 정규화되었습니다. Remotion 출력(338.5KB)을 `keep` 모드로 통과시키자 **0.45초** 만에 `faststart`가 적용된 314.7KB 파일로 재인코딩되었습니다.

*[그림] pipelines/render-and-master.sh의 음량 정규화 실측 결과와, 가로형 영상에 9:16 중앙 크롭 옵션을 적용했을 때의 실제 절단 화면입니다.*

다만 실측 과정에서 실무상 주의할 세 지점이 드러났습니다.

1. **`9:16` 옵션의 맹목적 중앙 크롭:** `scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920` 필터는 16:9 영상의 정중앙만 오려냅니다. 위 오른쪽 실제 출력처럼 가로형 타이틀 카드에 적용하면 `Studio-Grade Motion Built`가 `ade Motion B`로 좌우가 모두 잘립니다. 세로형 쇼츠는 마스터링 크롭에 의존하지 말고 애초에 컴포지션 해상도를 `1080×1920`으로 설계해야 합니다.
2. **단일 패스 `loudnorm`과 `yuvj420p` 유지:** 스크립트는 속도를 위해 단일 패스(dynamic) `loudnorm`을 쓰므로 짧은 효과음 구간에서 미세한 펌핑이 생길 수 있으며, Remotion의 `yuvj420p` 입력은 `-color_range tv` 옵션이 없어 FFmpeg 8.1.1 기준 출력에도 `yuvj420p` 플래그가 그대로 남았습니다.

## 3D, CAD, Motion Canvas, Manim, 오디오 템플릿 확장 검증

핵심 3종 외에 저장소가 제공하는 나머지 템플릿 5종과 파이프라인 3종도 로컬 CPU(macOS Apple Silicon) 환경에서 가능한 범위까지 전부 실행해 동작 여부와 결함을 가렸습니다.

### Three.js 스튜디오 샷: 무설치 단일 HTML로 오류 0건 렌더링

`templates/threejs/index.html`(93줄)은 별도 번들러 없이 브라우저 표준 `importmap`으로 `unpkg.com/three@0.172.0`과 `OrbitControls`를 불러옵니다. 키 라이트(`#7dd3fc`), 림 라이트(`#a855f7`), 반구 필 라이트의 3점 조명과 `ACESFilmicToneMapping` 아래 금속성 `TorusKnotGeometry`가 회전하는 구성입니다. 로컬 정적 서버로 띄워 헤드리스 Chromium(SwiftShader WebGL, 2× Retina)에서 촬영하자 콘솔 오류 0건으로 매끄럽게 렌더링되었습니다. 다만 외부 CDN(`unpkg.com`)에 의존하므로 오프라인 환경이나 폐쇄망 렌더링에서는 로컬 모듈 번들로 바꿔야 합니다.

*[그림] templates/threejs/index.html의 실제 WebGL 렌더링 캡처입니다. 별도 설치 없이 1.2초·3.0초 회전 위상이 오류 0건으로 출력되었습니다.*

### CAD/trimesh 생성과 glb-preview.py: 깔끔한 폴백, 그러나 Scene 분기의 watertight 누락

`templates/cad-trimesh/generate_asset.py`(61줄)는 CadQuery가 설치돼 있으면 파라메트릭 STL을, 없으면 `trimesh`로 자동 폴백해 반지름 24mm 원기둥 위에 토러스 링을 얹은 GLB 에셋을 생성합니다. `uv run --with trimesh --with numpy --with scipy`로 격리 실행하자 5.94초(패키지 3개 설치 44ms 포함) 만에 `renders/hero_token.glb`(3,328 faces)가 생성되었고, 이어서 `pipelines/glb-preview.py`를 돌리자 0.31초 만에 정점·면 수와 바운딩 박스 JSON 리포트를 출력했습니다.

*[그림] generate\_asset.py가 생성한 hero\_token.glb의 솔리드·와이어프레임 렌더링과 glb-preview.py 실측 JSON 출력입니다.*

생성된 GLB를 `Three.js GLTFLoader`와 `trimesh` 내부 API로 한 꺼풀 더 들여다보니 두 가지 실무상 주의점이 잡혔습니다. 첫째, `glb-preview.py`의 문서 주석은 `watertightness`를 출력한다고 적혀 있지만, GLB 포맷은 `trimesh.load()` 시 단일 메시가 아니라 `trimesh.Scene` 객체를 반환합니다. 그런데 스크립트의 `if isinstance(loaded, trimesh.Scene):` 분기에는 `watertight` 필드가 빠져 있어 정작 GLB 파일에서는 수밀(watertight) 여부를 확인할 수 없었습니다. 둘째, 하위 `geometry_0`를 직접 검사해 보니 `watertight: true`이긴 하나 `trimesh.util.concatenate([outer, inner])`가 불리언 합집합 대신 두 형상을 겹쳐 붙인 상태(`body_count: 2`)였습니다. 3D 프린팅이나 정밀 CAD 납품 용도라면 스킬 문서가 언급하는 `Manifold` 불리언 연산을 거쳐 단일 쉘로 합쳐야 합니다.

### Motion Canvas 템플릿: 3단계 결함으로 즉시 실패, 보완 후 라이브 에디터 정상 구동

가장 손이 많이 간 템플릿은 `templates/motion-canvas/`였습니다. 저장소에 들어 있는 파일은 `package.json`, `src/project.ts`, `src/scenes/intro.tsx` 세 개뿐인데, 그대로 `npm install`을 실행하자 즉시 `ERESOLVE` 오류로 중단되었습니다.

```
npm install   # templates/motion-canvas 원본 기준
```

*실행 결과*

```
npm error code ERESOLVE
npm error Found: vite@6.4.6 (dev vite@"^6.0.0" from the root project)
npm error Could not resolve dependency:
npm error peer vite@"4.x || 5.x" from @motion-canvas/vite-plugin@3.17.2
```

원인을 차례로 추적해 보니 총 세 가지가 빠져 있었습니다. 첫째, `package.json`이 `vite@^6.0.0`을 적어 `@motion-canvas/vite-plugin@3.17.2`의 peer 범위(`4.x || 5.x`)와 충돌합니다. 둘째, 폴더에 `vite.config.ts`와 `tsconfig.json`이 아예 없어 플러그인 등록과 JSX 변환이 동작하지 않습니다. 셋째, Vite를 `^5.4.0`으로 낮추고 두 설정 파일을 추가해도 `Cannot find module '@motion-canvas/ui'` 오류로 빌드가 멈췄습니다. 마지막으로 `@motion-canvas/ui@^3.17.0`까지 추가(`node_modules` 121MB)한 뒤에야 Motion Canvas 3.17.2 에디터가 로컬에서 열리고 `intro.tsx`의 카드 확장·텍스트 페이드 장면이 `pageerror` 0건으로 재생되었습니다.

*[그림] 세 가지 결함을 보완한 뒤 구동한 Motion Canvas 3.17.2 라이브 에디터(frame 54)입니다. 저장소 원본은 설치 단계에서 바로 실패했습니다.*

### Tone.js, Manim 대 MoviePy, 자동 자막 파이프라인의 로컬 제약

남은 템플릿과 파이프라인 세 경로도 격리 환경에서 점검했습니다.

*[그림] Tone.js 15.0.4 브라우저 캡처, Manim과 MoviePy의 uv 실행 분기, auto-captions.sh의 macOS FFmpeg 필터 점검 결과입니다.*

- **Tone.js(`templates/tonejs/index.html`):** 45줄 단일 HTML로 `unpkg.com/tone@15.0.4`를 불러와 124 BPM 4화음(`Cmaj9→Am9→Fmaj9→G11`) 신스 스팅어를 재생합니다. 브라우저 로드는 오류 0건이지만, Web Audio를 WAV나 MP3 파일로 내보내는 `Tone.Offline` 또는 `MediaRecorder` 코드가 없어 실제 영상 파이프라인과 자동 결합하려면 오프라인 렌더 코드를 덧붙여야 합니다.
- **Manim 대 MoviePy(`motion` 프로필):** `uv run --python 3.12`로 각각 시험한 결과, `moviepy 2.1.2`는 2.80초 만에 설치되어 앞에서 만든 HyperFrames·Remotion 1080p60 MP4를 0.13초에 읽어들였습니다. 반면 `manim 0.22.1`은 의존 패키지 `pycairo==1.29.2`가 macOS arm64용 사전 빌드 휠 없이 소스 컴파일을 시도하다 `pkg-config`와 시스템 `cairo` 부재로 4.13초 만에 실패했습니다.
- **자동 자막(`pipelines/auto-captions.sh`):** `whisper-cli` 미설치 시 안내 문구와 함께 즉시 종료하는 방어 코드는 깔끔합니다. 그러나 macOS 기본 Homebrew `ffmpeg 8.1.1`의 필터 목록을 확인해 보니 `loudnorm`은 포함돼 있지만 `subtitles`(`libass`) 필터가 빠져 있었습니다. macOS에서 이 스크립트로 자막 번인을 실행하려면 `whisper.cpp` 빌드와 함께 `libass`가 포함된 `ffmpeg-full` 계열 바이너리가 별도로 필요합니다.

이 밖에 `pipelines/cutout-and-composite.py`는 의존성(`PIL`, `rembg`) 미설치 시 `./setup/install.sh ai-video` 실행을 안내하며 종료 코드 1로 깔끔하게 빠지는 경로를 확인했고, `mcp/mcp-config.example.json`은 `uvx mcp-for-blender`로 로컬 포트 `9876`의 Blender 애드온에 붙는 표준 MCP 설정 형식을 따릅니다.

## 이 저장소의 진짜 강점: 라이선스 가드레일과 하드웨어 계층 분리

스타터 템플릿 일부에서 미검증 결함이 나왔는데도 AI Motion Studio가 참고할 가치가 뚜렷한 이유는 **`docs/TOOLS.md`와 `THIRD_PARTY_NOTICES.md`, 그리고 `AGENTS.md`·`CLAUDE.md`에 녹아든 라이선스·유지보수 큐레이션 밀도**에 있습니다. 코딩 에이전트는 별도 지침이 없으면 GitHub 스타가 가장 많은 3DGS 원본 저장소나 유명 AI 음성·3D 모델을 무심코 제안하다가 상용 프로젝트에서 법적 사고를 내기 쉽습니다.

*[그림] docs/TOOLS.md와 THIRD\_PARTY\_NOTICES.md 기준 38개 도구의 라이선스 및 하드웨어 계층 분포입니다.*

저장소는 38개 도구를 세 가지 법적 경계로 가르고, 에이전트 지침(`AGENTS.md`·`CLAUDE.md`)에서 위험 도구를 직접 차단하거나 상용 안전 대안으로 자동 우회하도록 설계했습니다.

- **한국 실무자가 특히 주의해야 할 지역·비상업 함정 6종:** `Hunyuan3D-2`의 **한국·EU·영국 사용 제외 조항**, Inria 원본 `gaussian-splatting`의 비상업 연구 전용 라이선스(상용 기본값으로 Apache-2.0 `gsplat` 지정), `AudioCraft`의 CC-BY-NC-4.0 사전학습 가중치, `LYGIA` 셰이더의 30일 상용 체험 후 후원 라이선스 필수 조건, `Fish Speech`의 매출 상한과 호스팅 금지, `Remotion`의 4인 이상 영리 기업 유료 라이선스까지 정확히 짚어냅니다.
- **단종·아카이브 프로젝트 방어:** 2026년 8월 은퇴한 `Chatterbox`와 읽기 전용 아카이브가 된 원본 `facebookresearch/demucs`(유지보수 포크 `adefossez/demucs`로 대체), Rust 재작성 중인 `OpenCut`(`opencut-classic` 안내)처럼 LLM 학습 데이터가 놓치기 쉬운 최신 유지보수 상태 변화를 명시했습니다.
- **카피레프트 외부 격리 원칙:** `ComfyUI`, `mcp-for-blender`(v2.4.0부터 GPL-3.0), `MeshLab`, `OpenSCAD`, `LosslessCut`, `FreeCAD`, `FFmpeg` 7종은 코드 링크나 벤더링을 금지하고 CLI·HTTP API·MCP 프로세스 경계 바깥에서만 호출하도록 구분합니다.

다만 정작 저장소 자신의 `LICENSE` 파일에는 표준 MIT 전문 하단에 안내 문구(`--- Note: This MIT license applies only to...`)가 덧붙어 있어 GitHub API가 라이선스를 `MIT` 대신 `NOASSERTION`으로 인식합니다. 자동화된 사내 OSS 라이선스 스캐너를 쓰는 팀이라면 이 점을 감안해야 합니다.

## 단독 엔진 및 유사 워크플로우와의 비교

AI Motion Studio는 단일 렌더링 도구와 경쟁하는 제품이 아니라, 여러 전문 엔진 위에 얹는 **에이전트 오케스트레이션 청사진**입니다. 실무에서 자주 비교되는 단독 스택 네 가지와 역할을 나란히 대조하면 도입 경계가 또렷해집니다.

*[그림] 단일 엔진·MCP 도구들과 AI Motion Studio 컨트롤 플레인의 포지션 비교입니다.*

| 도구·워크플로우 | 주 사용 영역 | 설치·실행 실측 특성 | 장점 | 한계 및 주의점 |
| --- | --- | --- | --- | --- |
| **AI Motion Studio** | 모션·3D·AI영상·편집·음성 통합 라우팅 | 저장소 64KB, 스킬 앞머리 1,242자, 프로필별 온디맨드 설치 | 도구 벤더링 없이 38종 작업 분기와 상용 라이선스 가드레일을 한 번에 제공 | 커밋 3개 초기 단계, HyperFrames·Motion Canvas 템플릿 실행 검증 부족 |
| **[HyperFrames](2026-12-11-hyperframes.html) 단독** | HTML/CSS/GSAP 기반 릴리스·제품 모션 | 로컬 113MB, 5초 1080p60 렌더 4.0초, `lint`·`check` 내장 | Apache-2.0 상용 자유, 결정적 캡처, 빠른 렌더 속도와 자사 스킬 생태계 | 기본 텔레메트리와 전역 스킬 설치, 잦은 배포로 버전 고정 필수 |
| **Remotion 단독** | React 데이터 기반 대량 영상 자동화 | 로컬 266MB, 초기 번들+렌더 34.48초, 338.5KB 출력 | 가장 성숙한 컴포넌트·람다·배치 생태계, 템플릿 무수정 즉시 통과 | 4인 이상 영리 기업 유료 라이선스, 초기 번들링 시간과 용량 부담 |
| **Manim / Motion Canvas** | 수학 그래프, 아키텍처·절차적 도식 해설 | Motion Canvas 복구 후 121MB, Manim은 네이티브 Cairo 필수 | 수식 변환과 보이스오버 동기화 벡터 도식에서 HTML 기반 대비 표현력 우위 | Manim의 OS별 C 라이브러리 설치 장벽, Motion Canvas의 Vite 5 종속성 |
| **ComfyUI / Blender MCP** | AI 디퓨전 VFX, 사실적 3D 씬·카메라 연출 | Blender 3.0+ 포트 9876 소켓 또는 NVIDIA 12~24GB+ VRAM | 코드만으로 만들기 어려운 포토리얼리즘 조명·물리·생성 영상 구현 | GPL-3.0 외부 프로세스 관리, 대용량 체크포인트·GUI 앱 상시 구동 부담 |

웹 브라우저 안의 3D 코드 샌드박스 실행을 찾고 있다면 앞서 검증한 [three-live](2026-12-16-three-live.html)가 AI가 작성한 Three.js 코드를 안전하게 격리 미리보기하는 데 특화되어 있습니다. 반면 단일 HTML 영상 제작만 필요하다면 AI Motion Studio 전체를 클론하기보다 [HyperFrames](2026-12-11-hyperframes.html)나 Remotion 공식 스타터로 바로 시작하는 편이 훨씬 빠르고 안정적입니다.

## 객관적 평가: 초기 성숙도의 한계와 접근 방식의 실용적 의의

저장소 이력을 보면 `gmidave/ai-motion-studio`는 2026년 12월 17일 하루 동안 커밋 3개(`09f89b1`, `55ec90f`, `749a2ed`)로 초판이 올라왔고, 세 커밋 모두 `Cursor Agent`와 `@GMIDave` 공동 저자로 기록되어 있습니다. 자동 테스트 스위트나 CI 워크플로가 없기 때문에, 문서와 아키텍처 설계의 완성도에 비해 스타터 템플릿의 끝단 실행 검증이 덜 된 흔적이 뚜렷하게 남았습니다. `templates/hyperframes/index.html`의 크기 속성 누락과 `templates/motion-canvas`의 Vite 6·`@motion-canvas/ui` 누락이 대표적인 사례입니다.

### 확인한 강점

- **컨트롤 플레인 패턴의 설득력이 높습니다.** 서로 충돌하는 38개 런타임과 라이선스를 한 저장소에 구겨 넣지 않고, 64KB 텍스트 지침과 프로필 설치기·파이프라인 4개로 엮은 설계는 멀티툴 에이전트 저장소의 좋은 본보기입니다.
- **라이선스·단종 가드레일이 실전 수준입니다.** `Hunyuan3D-2`의 한국·EU·영국 제외, `gaussian-splatting` 대 `gsplat`, `AudioCraft` 비상업 가중치, `Chatterbox` 은퇴, `demucs` 포크 전환까지 실제 상용 프로젝트에서 문제가 되는 지점을 정확히 짚습니다.
- **즉시 재사용 가능한 조각들이 분명합니다.** `templates/remotion`, `templates/threejs`, `templates/cad-trimesh`, `pipelines/render-and-master.sh`는 격리 환경에서 곧바로 동작했고 `-14 LUFS` 음량 정규화도 목표치(`-14.02 LUFS`)에 정확히 도달했습니다.

### 아쉬운 점과 한계

- **초기 커밋 3개 상태의 미검증 템플릿 결함:** `templates/hyperframes`는 원본 그대로 돌리면 1080×1920 세로 영상으로 잘리고, `templates/motion-canvas`는 설정 파일·UI 패키지·Vite 버전 충돌 세 곳을 고쳐야 비로소 뜹니다.
- **macOS·환경별 숨은 의존성 안내 부족:** `setup/install.sh --check`가 Python 최소 버전, Manim용 `cairo`·`pkg-config`, FFmpeg `libass` 지원 여부를 검사하지 못합니다.
- **세부 파이프라인 경계 조건:** `glb-preview.py`는 GLB의 `Scene` 분기에서 `watertight`를 누락하고, `render-and-master.sh`의 `9:16` 옵션은 가로형 텍스트를 중앙 크롭으로 절단하며, `Tone.js` 템플릿은 오디오 파일 내보내기 경로가 빠져 있습니다.
- **호스트 플러그인 매니페스트 부재와 `LICENSE` 인식:** Claude Code·Codex·Cursor용 플러그인 매니페스트가 없어 저장소 내부 작업에 의존하며, `LICENSE` 파일 하단 주석 때문에 GitHub API가 `NOASSERTION`으로 분류합니다.

> **주의: 설치 전 주의할 점: core 프로필의 전역 스킬 실행과 macOS 기본 도구 제약**
>
> `./setup/install.sh core`를 그대로 실행하면 내부에서 `npx --yes hyperframes skills update`가 호출되어 텔레메트리 기본 활성화 상태와 전역 에이전트 스킬 경로에 영향을 줄 수 있습니다. 먼저 `./setup/install.sh --check`로 현재 머신 상태만 확인한 뒤, HyperFrames는 프로젝트 로컬에 `HYPERFRAMES_NO_TELEMETRY=1`과 함께 설치하는 편이 안전합니다. 또한 macOS에서 Manim이나 `auto-captions.sh` 자막 번인을 쓸 계획이라면 `cairo`·`pkg-config`와 `libass` 지원 FFmpeg가 별도로 필요합니다.

## 실무 활용 시나리오와 도입 판단

### 사내 영상·데모 자동화 팀의 에이전트 라우팅 템플릿으로 포크해 쓰기

문서와 구조 분석 및 핵심 스택 실행으로 확인한 가장 실용적인 활용법입니다. `AGENTS.md`, `CLAUDE.md`, `THIRD_PARTY_NOTICES.md`의 라우팅표와 상용 라이선스 가드레일을 팀 저장소로 가져온 뒤, 팀이 실제로 쓰는 2~3개 엔진(예: HyperFrames + Three.js + FFmpeg)에 맞춰 템플릿 결함을 고치고 고정 버전으로 운영합니다.

### 로컬 1080p60 모션 렌더링과 -14 LUFS 소셜 마스터링 파이프라인 결합

직접 실행해 검증한 경로입니다. HyperFrames(속성 보정 후 4.0초)나 Remotion(34.48초)으로 60fps 영상을 뽑은 뒤 `pipelines/render-and-master.sh`를 붙이면 0.6초 만에 `-14 LUFS` 음량 정규화와 `faststart` 스트리밍 최적화가 끝납니다. 세로형 9:16 쇼츠는 마스터링 크롭 대신 컴포지션 자체를 `1080×1920`으로 작성해 통과시킵니다.

### 프로토타입 3D 메시 생성 및 자동 검증 게이트

직접 실행해 검증한 경로입니다. `uv`로 `trimesh`를 격리 실행해 파라메트릭 GLB를 만들고 `pipelines/glb-preview.py`를 확장해 `Scene` 하위 메시의 `is_watertight`와 `body_count`까지 확인하도록 고치면, Three.js 웹 임베딩이나 Blender MCP 렌더링 전 자동 품질 게이트로 쓸 수 있습니다.

종합하면 AI Motion Studio는 지금 당장 "클론해서 한 번에 다 돌아가는 완성형 스튜디오 제품"으로 기대하기보다, **코딩 에이전트에게 멀티미디어 도구 선택권과 상용 라이선스 경계를 가르치는 경량 컨트롤 플레인 레퍼런스**로 받아들일 때 가치가 큽니다. 시작할 때는 전체 프로필 설치(`all`)를 피하고 환경 점검과 핵심 도구 개별 검증부터 단계적으로 밟는 편이 안전합니다.

```
git clone https://github.com/gmidave/ai-motion-studio.git
cd ai-motion-studio

# 1. 호스트를 건드리지 않고 현재 설치된 런타임만 확인
./setup/install.sh --check

# 2. HyperFrames를 쓰려면 텔레메트리를 끄고 프로젝트 로컬에 고정 설치
export HYPERFRAMES_NO_TELEMETRY=1
npm i -D hyperframes@0.10.70

# 3. 렌더링한 MP4를 60fps · -14 LUFS · faststart로 마스터링
./pipelines/render-and-master.sh renders/raw.mp4 renders/final.mp4 keep
```

이번 검증은 NVIDIA CUDA GPU와 Blender 데스크톱 앱이 없는 로컬 macOS Apple Silicon CPU 환경에서 진행했으므로, CUDA 전용 도구(`gsplat`, `nerfstudio`, `TRELLIS`, `Wan2.2`, `ComfyUI`), `Blender MCP` 포트 9876 실시간 씬 제어, `whisper.cpp` 로컬 빌드 및 한국어 음성 인식 정확도, `rembg` 컷아웃 품질은 직접 실행하지 않고 코드·스크립트·라이선스 정적 분석 범위로 한정했습니다.

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS (Apple Silicon arm64), Node v24.16.0, npm 11.17.0, FFmpeg 8.1.1 (Homebrew, libass 미포함), uv 0.11.26, 시스템 Python 3.9.6 (격리 실행 Python 3.12), 캐시된 Playwright Chromium rev 1255 및 Google Chrome |
| 설치와 실측 시간 | HyperFrames 0.10.70 설치 2.03초(78개, 113MB)·보정 렌더 4.0초(원본 7.4초), Remotion 4 설치 13.42초(241개, 266MB)·초기 렌더 34.48초, FFmpeg 마스터링 0.45~0.72초, cad-trimesh GLB 생성 5.94초·검사 0.31초, Motion Canvas 복구 설치 121MB, MoviePy 2.1.2 2.80초 |
| 저장소와 라이선스 | `gmidave/ai-motion-studio` 커밋 `749a2ed` (2026-12-17, 전체 커밋 3개, 33개 파일 1,355줄 64KB), 스타 569개, 포크 74개 (2026-12-25 조회), MIT (하단 주석으로 GitHub API 표기는 `NOASSERTION`) |
| 작업 위치 | 저장소 밖 격리 스크래치 작업 폴더(`ai-motion-studio-lab/`), 가짜 `HOME` 사용 |
| 폴더 밖에 남은 것 | 없음 (기존 Playwright 브라우저 캐시 및 시스템 Chrome 읽기 전용 재사용, `uv` 패키지 캐시만 표준 경로 사용) |

```
git clone https://github.com/gmidave/ai-motion-studio.git repo
env HOME="$LAB/home" bash repo/setup/install.sh --check
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_BROWSER_PATH="$CHROME_SHELL" npx hyperframes lint .
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_BROWSER_PATH="$CHROME_SHELL" npx hyperframes render --output renders/hyperframes-raw.mp4
HYPERFRAMES_NO_TELEMETRY=1 HYPERFRAMES_BROWSER_PATH="$CHROME_SHELL" npx hyperframes render exp-hyperframes-fixed --output renders/hyperframes-fixed.mp4
npx remotion render StudioIntro renders/remotion-intro.mp4 --browser-executable="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
bash repo/pipelines/render-and-master.sh renders/hf-with-loud-audio.mp4 renders/hf-master-audio.mp4 16:9
bash repo/pipelines/render-and-master.sh renders/hyperframes-fixed.mp4 renders/hf-master-9x16.mp4 9:16
bash repo/pipelines/render-and-master.sh renders/remotion-intro.mp4 renders/remotion-master.mp4 keep
uv run --with trimesh --with numpy --with scipy python repo/templates/cad-trimesh/generate_asset.py renders/hero_token.glb
uv run --with trimesh --with numpy --with scipy python repo/pipelines/glb-preview.py renders/hero_token.glb
uv run --python 3.12 --with manim manim --version
uv run --python 3.12 --with moviepy python -c "import moviepy; print(moviepy.__version__)"
node exp-pw/capture_templates.mjs
```
