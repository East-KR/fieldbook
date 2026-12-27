---
name: nanolize
description: 픽셀 생성 대신 Blender(bpy)·Three.js·ModernGL·C++·Python 2D 코드로 편집 가능하고 결정적인 3D 영상과 프로시저럴 오디오를 만드는 NVIDIA Research Apache-2.0 에이전트 스킬(nano-skill, nano-code2video), Slurm 멀티에이전트 Blender 하네스, 그리고 동결 검증 기반 코드 슬리밍 엔진(CLI 77개·MCP 52종·product=video). 코드 기반 3D·셰이더 영상 제작, 에이전트 토큰 절감, 기존 저장소 다이어트를 검토할 때 읽는다.
aliases: ["NVlabs/nanolize", "nano-code2video", "nano-skill", "nano-coding", "code2video-nano"]
metadata:
  type: tool
  repo: NVlabs/nanolize
  homepage: https://nvlabs.github.io/nanolize/
  license: Apache-2.0
  tags: [AI, 영상, 에이전트 스킬, 멀티에이전트, 토큰 비용, MCP]
  status: tried
  last_verified: 2026-12-27
  sources: [2026-12-27-nanolize]
  goals: [ui-design, context-cost, dev-workflow]
  use_when: "코딩 에이전트로 Three.js·ModernGL·Blender·Python 2D 프로시저럴 영상을 최소 토큰과 100% 결정성으로 제작하거나, 일반 코딩 에이전트의 불필요한 스캐폴딩을 `nano-coding` 35줄 스킬로 줄이려 할 때."
  avoid_when: "실사 인물·유기체 클립이 필요하거나(Wan2.2·Veo·Sora 적합), Slurm GPU 클러스터와 수백 달러 이상 예산 없이 멀티에이전트 Blender 하네스를 돌리려 할 때, 또는 macOS에서 `product=video` 자동 검증을 네이티브 실행하려 할 때."
  install_risk: low
  cost: "단독 스킬 374줄 복사 $0; `uv pip install -e .` 40패키지 77ms; Apple M4 Pro 12초 720p24 로컬 렌더 8.76~68.36초; Slurm 하네스 공식 쇼케이스 7편 모델 API $358~$14,660 + 22.8~731.3 GPU-h"
  evidence: one-run
---

## Current picture

- `NVlabs/nanolize` v1.2(커밋 `940679f`, Apache-2.0, `arXiv:2612.10354`, 스타 3,701, 포크 273)는 전체 1,986파일 988,148줄 규모의 저장소 안에 ① 단독 에이전트 스킬(`nano-skill` 35줄 1,024 tok + `nano-code2video/skill` 332줄 7,094 tok), ② Linux Slurm 멀티에이전트 Blender 하네스(`nano-code2video/harness` v0.1.0, 259개 모듈 234,602줄), ③ 동결 검증 기반 코드·영상 슬리밍 엔진(`nanolize` 293,761줄, CLI 77개, MCP 52종) 세 트랙을 분리 배치한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 공식 벤치마크 `nanolize/code2video-nano` 23쌍(46개 버전)을 내장 고정 토크나이저(`tiktoken 0.12.0 cl100k_base`)로 전수 계측한 결과 파일 280→81개(-71.1%), 라인 40,558→14,043줄(-65.4%), 가중 토큰 715,263→304,437(-57.4%, 산술 평균 -49.3%; 복사 드라이버 `capture.cjs` 제외 시 공식 보고치 -51.4% 부합, 세션 토큰 -68.7%, 비용 -53.2%)을 확인했다(1회). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- Apple M4 Pro 로컬에서 Three.js 2편(`Cyber Harbor Bridge B` 11.19초, `Golden Pendulum Hall` 68.36초)과 ModernGL 2편(`Abyssal Bloom B` 8.76초, `Three Horizons` 11.53초)을 1280×720@24fps 12초 MP4로 직접 풀 렌더링했고, 2회 연속 실행의 MP4 SHA-256·`framemd5` 100% 비트 동일성과 `scene.js` 4줄 diff 파라메트릭 재편집(프리뷰 7.17초·풀 렌더 8.8초)을 실증했다(1회). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 주의: macOS에서는 `nanolize/product_video.py:155`의 `RLIMIT_AS`(8 GiB) 설정이 `ValueError`로 실패해 `test_product_video.py` 8건과 `product-fingerprint`가 중단되며, `code2video-nano`의 ModernGL 14개 파일은 Linux `backend='egl'`과 `DejaVuSans` 경로를 하드코딩했다([[cautions-low-3]] 576번). 또한 `harness`는 Linux Slurm·CUDA 전용이고 내부 지출 상한이 없으며 `nanolize stop`은 같은 머신의 다른 작업도 종료할 수 있다([[cautions-low-3]] 577번). [source: 2026-12-27-nanolize | as-of: 2026-12-27]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 단독 스킬(`nano-skill` + `nano-code2video/skill`)은 모든 코딩 에이전트 사용자에게 즉시 도입을 권장한다: 데몬·텔레메트리 없이 374줄 복사만으로 23쌍 파일 -71.1%·ModernGL 가중 토큰 -70.2% 절감, 100% 비트 동일 결정성, 4줄 diff 파라메트릭 재편집이 실측됐다(1회). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- (판정) 웹 UI·차트 릴리스 영상은 [[hyperframes]], 38종 멀티모달 라우팅·상용 라이선스 가드레일·-14 LUFS 마스터링은 [[ai-motion-studio]], 외부 Three.js 코드 안전 격리는 [[three-live]](iframe 모드), 3D·GLSL 프로시저럴 영상과 에이전트 토큰 압축은 `nano-code2video`로 역할을 분담하는 조합이 가장 실용적이다(1회). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- (판정) install_risk low: Apache-2.0 라이선스, 오프라인 고정 `cl100k_base` 토크나이저(네트워크 미사용), 격리 워크트리 재작성, 미지 파라미터 거부 52종 MCP 서버, 하네스의 bubblewrap `/home` 은닉 및 OAuth 리프레시 토큰 제거를 갖췄다([[cautions-low-3]] 576, 577번). [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## What it is

- **단독 스킬 2종:** `nano-skill/SKILL.md`(35줄, 1,024 tok)는 평탄 토폴로지(`depth <= 1`)와 단일 호출 래퍼 금지 규칙을 담고, `nano-code2video/skill/`(332줄)은 `SKILL.md`(103줄, 2,223 tok), 6종 스택 레퍼런스(`threejs`, `moderngl`, `blender`, `python2d`, `cpp`, `audio`), 47줄 `assets/capture.cjs`(ping-pong `Blob` POST + 16프레임마다 `gc()`)를 제공한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- **멀티에이전트 하네스(`nano-code2video/harness` v0.1.0):** 259개 프로그램(234,602줄). 결정적 Python 상태 머신(`sched.py`, `drivers/film.py`), 공유 파일시스템 저널, `node/box.sh` bubblewrap 샌드박스, 증거 락(`kit/shotcheck.py`), Codex+Claude 이중 모델 블라인드 심사(영수증 대조·`control_share` 쌍둥이 대조군), Cycles CUDA 렌더팜(`node/pworker.py`)으로 8단계 씬 제작을 지휘한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- **저장소·영상 슬리밍 엔진(`nanolize` v1.2):** 77개 CLI 서브커맨드와 52종 MCP 도구(`nanolize serve`), 3대 플러그인(`.claude-plugin`, `.codex-plugin`, `.antigravity-plugin`)를 포함한다. `product=video` 모드는 `strace`(+`io_uring` 거부)로 Need Set을 추출하고 6줄+ 중복 구절 공통화 후 `accept=visual|exact|tolerance` 3모드로 영상·오디오 동일성을 검증한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## How to run

- 단독 스킬 복사(Claude Code): `mkdir -p ~/.claude/skills/nano-coding ~/.claude/skills/nano-code2video && cp nano-skill/SKILL.md ~/.claude/skills/nano-coding/ && cp -R nano-code2video/skill/. ~/.claude/skills/nano-code2video/` [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 격리 CLI·토큰 계측·MCP 실행: `uv pip install -e /tmp/nanolize-lab && nanolize doctor /tmp/nanolize-lab && nanolize count-tokens /path/to/project && nanolize serve` [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- Node.js 회귀 테스트: `node --test tests/*.test.cjs tests/*.test.mjs` (639/639 PASS, 2.84초) [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## Observed results

- 코드베이스·테스트·MCP(1회): 1,986파일 988,148줄(`tests` 395,363, `nanolize` 293,761, `harness` 234,602, `docs` 64,048, `nano-code2video/skill` 332, `nano-skill` 42). `uv pip install -e .` 40패키지 77ms, `node --test` 639/639 PASS(2.84초), `nanolize serve` 52종 MCP 도구(리소스 0종) 확인. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- `code2video-nano` 23쌍 전수 계측(1회): 파일 280→81(-71.1%), 라인 40,558→14,043(-65.4%), 가중 `cl100k_base` 토큰 715,263→304,437(-57.4%, 산술 평균 -49.3%). 스택별 가중 절감: ModernGL(8쌍) -70.2%, Blender(3쌍) -48.2%, Three.js(10쌍) -44.0%, C++17(2쌍) -36.0%. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 로컬 직접 렌더링(1회, Apple M4 Pro, 1280×720@24fps 12초 288프레임 + 44.1kHz 스테레오): `Cyber Harbor Bridge B` 프리뷰 4.1초·풀 렌더 11.19초(19.13 MB, 2회 SHA-256 `cd0cfbc2…`·`framemd5` 100% 일치), `Golden Pendulum Hall` 프리뷰 4.57초·풀 렌더 68.36초(25.04 MB), `Abyssal Bloom B` 8.76초(8.90 MB, 2회 SHA-256 `6bd999a3…`·`framemd5` 100% 일치), `Three Horizons` 11.53초(19.72 MB). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 파라메트릭 편집 실증(1회): `Cyber Harbor Bridge B` `scene.js` 4줄(FOV 55→38°, 앰버/에메랄드 팔레트, 카메라 좌표, 자막) 수정 후 3컷 프리뷰 7.17초·풀 렌더 8.8초 완료, 3D 교량 기하·빗물 셰이더 100% 보존. [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## Limits and gotchas

- macOS arm64에서 `nanolize/product_video.py:155`의 `RLIMIT_AS`(8 GiB) 설정이 `ValueError: current limit exceeds maximum limit`를 발생시켜 `test_product_video.py` 8건과 `product-fingerprint`가 실패한다([[cautions-low-3]] 576번). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- `code2video-nano`의 ModernGL 14개 파일은 Linux `backend='egl'`과 `/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf`를 하드코딩해 macOS에서 2곳 수정이 필요했고, C++17 예제(`glass-and-gravity`)는 Apple Clang `-fopenmp` 미지원으로 컴파일이 거부됐다([[cautions-low-3]] 576번). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- `nano-code2video/harness`는 Linux Slurm·CUDA·Blender 4.5.17 LTS 전용이며, 공식 쇼케이스 7편의 모델 API 비용이 $358~$14,660(초당 $22.9~$113), 4초 최소 예제도 4-GPU·1.2~1.6억 입력 토큰을 쓴다. 내부 달러/토큰 상한이 없고 `nanolize stop`은 같은 머신의 다른 작업도 종료할 수 있다([[cautions-low-3]] 577번). [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## Security and privacy

- `nanolize/code_size.py`는 `tiktoken==0.12.0`과 패키지 내장 `cl100k_base.tiktoken`(SHA-256 검증)을 오프라인으로만 로드해 외부 네트워크 호출을 차단한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- `nanolize/mcp_server.py`는 미지 파라미터를 즉시 `ToolError`로 거부하고, 내부 크래시 시 로컬 파일 경로가 노출되지 않도록 파일명·줄 번호·예외 타입만 반환한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- `nano-code2video/harness`의 `node/box.sh`는 bubblewrap으로 `/home`과 `box.hide` 경로를 숨기고 세션 로그인 복사본에서 OAuth 리프레시 토큰을 지운다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## Use cases

- Claude Code·Codex·Antigravity에 `nano-code2video/skill`을 복사해 Three.js·ModernGL 3D 프로시저럴 영상을 1~4파일 평탄 구조와 1콜 컨택트 시트 룩데브로 제작한다(직접 실행). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- 완성된 3D 씬의 FOV·카메라·팔레트를 `scene.js` Git diff 몇 줄로 환각 없이 재편집하고 10초 내외로 결정적 재렌더링한다(직접 실행). [source: 2026-12-27-nanolize | as-of: 2026-12-27]
- (아이디어) 웹 UI 컷은 [[hyperframes]], 3D·GLSL 컷은 `nano-code2video/skill`, 외부 Three.js 미리보기는 [[three-live]] iframe, 최종 음량 마스터링은 [[ai-motion-studio]] 스크립트로 분업한다. [source: 2026-12-27-nanolize | as-of: 2026-12-27]

## Related

- [[ai-motion-studio]] — 38종 오픈소스 영상·3D 도구 라우팅과 상용 라이선스 가드레일·-14 LUFS 마스터링 컨트롤 플레인(상호 보완).
- [[hyperframes]] — HTML+CSS+GSAP 단일 파일 웹 모션그래픽·차트 영상 렌더러(2D/UI 특화).
- [[three-live]] — 외부/AI Three.js 코드 안전 격리(iframe/Boa) 및 0.2초 4분할 GLB·USDZ 검수 도구.
- [[demolab]] — 본 분석에서 적용한 1차 코드·실행 검증 및 무키 인라인 SVG·2배율 픽셀 대비 QA 방법론.
