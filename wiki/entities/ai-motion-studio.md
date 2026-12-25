---
name: ai-motion-studio
description: 코딩 에이전트(Codex, Claude Code, Cursor)가 모션그래픽·3D/CAD·AI 영상·편집·자막·오디오 분야 오픈소스 도구 38종을 벤더링 없이 작업별 라우팅 규칙과 모듈형 스킬 6종, 프로필 설치기, 스타터 템플릿 7종, 파이프라인 4종으로 지휘하는 경량 컨트롤 플레인. 멀티미디어 에이전트 워크플로나 상용 라이선스 가드레일을 참고할 때 읽는다.
aliases: ["AI Motion Studio", "ai-motion-studio", "gmidave/ai-motion-studio", "GMIDave"]
metadata:
  type: agent-skill
  repo: gmidave/ai-motion-studio
  homepage: none
  license: MIT
  tags: [AI×FE, 영상, 애니메이션, 에이전트 스킬, 워크플로]
  status: partly-tried
  last_verified: 2026-12-25
  sources: [2026-12-25-ai-motion-studio]
  goals: [ui-design, dev-workflow, skill-authoring]
  use_when: "코딩 에이전트에게 영상·3D·오디오 도구 선택 기준(`AGENTS.md`·`CLAUDE.md`)과 상용 라이선스 가드레일(`Hunyuan3D-2` 한국 제외, `gaussian-splatting` 비상업, `AudioCraft` 가중치 등)을 이식할 때. HyperFrames·Remotion 출력에 `pipelines/render-and-master.sh`(`-14 LUFS`, 60fps, `faststart`)를 연결하거나 `uv`로 `cad-trimesh` GLB를 생성할 때."
  avoid_when: "클론 즉시 모든 템플릿이 오류 없이 돌아가는 완성형 모션 스튜디오를 기대할 때(`templates/hyperframes` 세로 잘림과 `templates/motion-canvas` 3중 결함 존재). 단일 HTML 영상만 필요할 때([[hyperframes]]나 Remotion 단독 사용)."
  install_risk: medium
  cost: "저장소 64KB(33개 파일, 스킬 앞머리 1,242자), HyperFrames 0.10.70 113MB·보정 렌더 4.0초, Remotion 4 266MB·초기 렌더 34.48초, FFmpeg 마스터링 0.45~0.72초, cad-trimesh GLB 생성 5.94초(모두 1회)"
  evidence: one-run
---

## Current picture

- `gmidave/ai-motion-studio`(커밋 `749a2ed`, 2026-12-17, 전체 커밋 3개, 33개 파일 1,355줄 64KB, 스타 569·포크 74)는 Node·Python·C++·CUDA·GPL·비상업 라이선스가 뒤섞인 오픈소스 38종을 벤더링하지 않고 `AGENTS.md`(33줄)·`CLAUDE.md`(13줄) 라우팅 규칙, 6개 `skills/*/SKILL.md`(앞머리 합계 1,242자), 7개 프로필 설치기(`setup/install.sh`), 스타터 템플릿 7종, 파이프라인 4종, `mcp/mcp-config.example.json`으로 지휘하는 컨트롤 플레인입니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- 로컬 macOS Apple Silicon CPU 격리 환경에서 직접 실행한 결과 `templates/remotion`(34.48초, 338.5KB), `templates/threejs`(WebGL 0오류), `templates/tonejs`(Tone.js 15.0.4, 0오류), `templates/cad-trimesh`(`trimesh` 폴백 5.94초, 3,328면 GLB), `pipelines/render-and-master.sh`(0.61초, `-20.40 → -14.02 LUFS`), `MoviePy 2.1.2`(2.80초)는 동작했습니다(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- 반면 초기 커밋 3개 상태의 미검증 템플릿 결함이 여럿 확인되었습니다. `templates/hyperframes/index.html`은 `data-width`·`data-height` 누락으로 기본값 `1080×1920` 세로 영상(7.4초)으로 잘려 출력되었고(4속성 보정 후 `lint` 0오류, `1920×1080` 4.0초), `templates/motion-canvas`는 `vite@^6` peer 충돌(`ERESOLVE`), `vite.config.ts`·`tsconfig.json` 부재, `@motion-canvas/ui` 누락 세 곳을 모두 보완해야 에디터가 열렸습니다([[cautions-low-3]] 566번). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `docs/TOOLS.md`와 `THIRD_PARTY_NOTICES.md`의 38종 라이선스·유지보수 가드레일(상용 허용 25종, 외부 격리 카피레프트 7종, 제한·비상업·지역 배제 6종)은 `Hunyuan3D-2`의 한국·EU·영국 제외, `gaussian-splatting` 대 `gsplat`, `AudioCraft` CC-BY-NC-4.0 가중치, `Chatterbox` 은퇴(2026년 8월), `adefossez/demucs` 포크 전환을 정확히 짚습니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- 주의: `./setup/install.sh core`는 `HYPERFRAMES_NO_TELEMETRY=1` 없이 `npx --yes hyperframes skills update`를 바로 실행합니다([[cautions-medium-3]] 565번). 또한 `setup/install.sh --check`는 Python 최소 버전, Manim용 `cairo`·`pkg-config`, macOS 기본 Homebrew FFmpeg의 `libass`(`subtitles`) 지원 여부를 검사하지 않습니다([[cautions-low-3]] 567번). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]

다른 섹션: Verdict, What it is, Observed results, Limits and gotchas, Related.

## Verdict

- (판정) 멀티미디어 38종을 벤더링하지 않고 64KB 컨트롤 플레인(스킬 앞머리 1,242자)과 상용 라이선스 가드레일로 묶은 접근은 실용적입니다. 다만 커밋 3개 초기 단계라 `templates/hyperframes`·`templates/motion-canvas`의 템플릿 결함과 macOS 의존성 누락이 있으므로 그대로 쓰기보다 라우팅 규칙과 마스터링 파이프라인을 팀 저장소에 골라 다듬어 쓰는 편이 낫습니다(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- (판정) install_risk medium: 저장소 자체에는 숨은 설치 훅이 없으나 `./setup/install.sh core`가 `npx --yes hyperframes skills update`를 텔레메트리 비활성화 없이 호출해 전역 스킬 경로에 영향을 줄 수 있습니다([[cautions-medium-3]] 565번). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]

## What it is

- 커밋 `749a2ed`(2026-12-17, 전체 커밋 3개, Cursor Agent와 `@GMIDave` 공동 저자), 33개 파일 1,355줄(64,242바이트), GitHub 스타 569·포크 74(2026-12-25 조회). `LICENSE`는 MIT 전문 하단에 주석이 붙어 GitHub API가 `NOASSERTION`으로 인식합니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- 6개 스킬(`motion-graphics`, `3d-and-cad`, `ai-video-and-splatting`, `editing-and-export`, `captions-and-subtitles`, `voice-and-audio`)은 각 17~25줄이며 상시 노출 앞머리 합계가 1,242자입니다. 호스트 전용 플러그인 매니페스트(`.claude-plugin/`, `.codex-plugin/` 등)는 없습니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]

## Observed results

- `templates/hyperframes/index.html`: `hyperframes@0.10.70`(78개 패키지, 113MB, 2.03초)로 원본 실행 시 `lint` 오류 2건·경고 1건과 함께 `1080×1920` 세로 영상(7.4초, 1.3MB)으로 우측 제목이 잘렸고, `data-start="0" data-width="1920" data-height="1080" data-no-timeline` 추가 후 `lint` 0오류·`1920×1080` 60fps 4.0초(1.1MB)로 통과했습니다(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `templates/remotion/`: 241개 패키지 266MB(13.42초), 무수정 `npx remotion render StudioIntro` 34.48초에 `1920×1080` 60fps(338.5KB, `yuvj420p`) 완료(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `pipelines/render-and-master.sh`: 4화음 합성 오디오 음량을 0.61초 만에 `-20.40 LUFS`에서 `-14.02 LUFS`(`-4.02 dBTP`)로 정규화, Remotion `keep` 모드 0.45초(`338.5 → 314.7KB`, `faststart`), `9:16` 모드 0.72초(가로 제목 좌우 절단 확인)(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `templates/threejs/index.html` 및 `templates/tonejs/index.html`: 각각 Three.js 0.172.0과 Tone.js 15.0.4 CDN 로드로 헤드리스 Chromium에서 `pageerror` 0건 동작(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `templates/cad-trimesh/generate_asset.py` 및 `pipelines/glb-preview.py`: `uv` 격리 실행으로 `trimesh` 폴백 GLB 생성 5.94초(1,666정점·3,328면, `48×48×8.2`), `glb-preview.py` 0.31초. 단 `Scene` 분기에서 `watertight` 미출력 및 하위 메시 `body_count: 2` 확인(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `templates/motion-canvas/`: `vite@^6.0.0` `ERESOLVE` 실패 -> `vite@^5.4.0` + `vite.config.ts` + `tsconfig.json` + `@motion-canvas/ui@^3.17.0` 보완(121MB) 후 Motion Canvas 3.17.2 라이브 에디터 0오류 구동(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `manim` 대 `moviepy` 및 `auto-captions.sh`: `moviepy 2.1.2`는 `uv`에서 2.80초 통과, `manim 0.22.1`은 `pycairo` 빌드 시 `pkg-config`/`cairo` 부재로 4.13초 실패, macOS 기본 Homebrew FFmpeg 8.1.1에 `subtitles`(`libass`) 필터 없음 확인(1회). [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]

## Limits and gotchas

- GPU(CUDA) 전용 도구(`gsplat`, `nerfstudio`, `TRELLIS`, `Wan2.2`, `ComfyUI`), `Blender MCP` 포트 9876, `whisper.cpp`, `rembg`는 로컬 macOS CPU 환경에서 직접 실행하지 않았습니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]
- `templates/tonejs/index.html`은 브라우저 실시간 재생 전용이며 오디오 파일 내보내기 코드가 없습니다. [source: 2026-12-25-ai-motion-studio | as-of: 2026-12-25]

## Related

- [[hyperframes]] — AI Motion Studio 핵심 모션 기본 엔진. 텔레메트리·전역 스킬 설치와 빠른 배포 주기 검증.
- [[three-live]] — AI가 작성한 Three.js 코드를 안전하게 격리 실행·미리보기하는 전용 샌드박스.
- [[demolab]] — 플러그인 매니페스트 6종과 로컬 이미지·픽셀 대비 QA 스크립트를 묶은 대조적 스킬 저장소.
