---
name: pixelcore
description: xikhar/pixelcore(0.2.0, commit d6ed15e, MIT). 에이전트가 픽셀 아트 게임·루프·정지 화면·캐릭터 시트·UI를 스프라이트 시트 없이 코드(도형·형태·재질)로 짓고 빛을 계산해 팔레트로 스냅하게 하는 Agent Skill. SKILL.md + 참고서 16개 + 자체 WebGL2 엔진(ES 모듈 146개) + Node 스크립트 30개(시간 예산 시계·검토 라운드·녹화·이음매 검사). 직접 만든 강변 마을 플랫포머(60분)·풍차 6초 루프(40분)와 스킬 없는 캔버스 2D 기준선 비교, 라운드가 에이전트를 거절하는 방식, 설치가 남기는 파일을 볼 때 읽는다.
aliases: ["pixelcore", "xikhar/pixelcore", "픽셀코어", "pixel art skill", "round.mjs", "refkit", "pixelcore engine"]
metadata:
  type: agent-skill
  repo: xikhar/pixelcore
  homepage: https://github.com/xikhar/pixelcore
  license: MIT
  tags: [AI×FE, 스킬, 픽셀아트, 게임, WebGL]
  status: tried
  last_verified: 2026-12-07
  sources: [2026-12-07-pixelcore]
  goals: [skill-authoring, ui-design]
  use_when: "빛·깊이가 맞는 픽셀 아트 장면이나 무한 루프를 에이전트에게 시간 예산 안에서 코드로 재현 가능하게 만들게 할 때, 그리고 에이전트를 수치·거절로 감독하는 스킬 설계를 참고할 때."
  avoid_when: "스프라이트·타일 에셋을 뽑아 Phaser·Unity 같은 다른 엔진에 넣을 때(결과물이 pixelcore 엔진 전용), 컨텍스트가 작은 모델로 짧게 끝낼 작업일 때."
  install_risk: low
  cost: "스킬 폴더 16 MB(갤러리 10 MB), 프로젝트마다 엔진 사본 3.6 MB, 결과물 종류별 읽기 61~66 KB(참고서 879 KB 중), 게임 60분·루프 40분 예산으로 한 판씩(1회)"
  evidence: one-run
---

## Current picture

- `xikhar/pixelcore`(0.2.0, commit `d6ed15e`, MIT, ★ 983, 포크 95, 2026-12-04 공개)는 SKILL.md 한 장에 참고서 16개(879,637 B, 10,458줄), 자체 WebGL2 + Web Audio 엔진(ES 모듈 146개, 55,832줄, 의존성 0), Node 스크립트 30개(17,666줄), 갤러리(10 MB)를 묶은 16 MB짜리 Agent Skill이다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 에이전트는 스프라이트를 그리지 않고 PLANE·SHAPE·FORM·MATERIAL·LIGHT OPERATOR·MOTION OPERATOR 여섯 가족으로 장면을 코드로 짓고, 엔진이 albedo·normal·depth·occluder로 빛을 계산한 뒤 팔레트(256색 이하)로 스냅한다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 직접 해 본 것: 수동 복사 설치와 `selftest.mjs`(15개 통과), 480×270 강변 수상 마을 플랫포머(60분 예산, 라운드 16회), 320×180 풍차 6초 루프(40분 예산, 라운드 11회), 캐릭터 첫 페이지 시트, `refkit plan <그림>`, 같은 요청의 스킬 없는 캔버스 2D 기준선. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 게임은 자동 조종(`--params "demo=1"`)으로 최종판 기준 600틱(게임 시간 10.00초)에 끝 랜턴에 닿았고(계산 82 ms, 라운드 3 직후 첫 실행은 시작 위치가 달라 720틱 12.00초), 루프는 `record.mjs --check`에서 t=6초 프레임이 t=0초와 바이트까지 같았다(`SEAM OK`). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- `round.mjs`는 메모 없는 라운드, 1분 안의 연속 라운드, 수치가 움직이지 않은 `--done`, 캡처 시각 전의 `--handover`를 거절한다. 에이전트의 "이 정도면 됐다"를 스크립트가 막는 설계다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 가장 중요한 주의점: 설치가 갤러리 10 MB를 포함해 16 MB를 복사하고 `new-project`마다 엔진 3.6 MB가 프로젝트에 들어가며, 스크립트는 Chrome 프로필·녹화 임시 폴더·시계 위치를 `os.tmpdir()`에 쓴다. [[cautions-low-2]] 505번. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 빛과 깊이가 맞는 픽셀 아트 장면·루프를 에이전트에게 재현 가능하게 만들게 할 때 써 볼 만하다(1회: 게임 자동 조종 완주 10.00초, 루프 이음매 바이트 일치, 기준선 대비 팔레트 709·1,035색 → 105·71색). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- (판정) 스프라이트·타일 에셋을 뽑아 다른 엔진에 쓰려면 Aseprite를 조작하는 MCP 서버나 PixelLab 같은 이미지 모델 쪽이 맞다(문서 기준 비교). pixelcore 결과물은 pixelcore 엔진 위에서만 돈다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- (판정) 스킬 설계 관점에서는 시간 예산 시계, 라운드마다 차이 세 줄 강제, 근거 없는 완료 거절을 [[agent-skills]]의 검증 방식 사례로 참고할 만하다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- (판정) install_risk low: npm 의존성·원격 스크립트·외부 네트워크 없음, 서버는 127.0.0.1. 다만 16 MB 복사와 프로젝트마다 엔진 사본, `os.tmpdir()` 쓰기가 있다. [[cautions-low-2]] 505번. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## What it is

- SKILL.md(24,499 B)는 여섯 가족과 법칙 10개(아트 1 px = 내부 1 px, 스프라이트 시트 없음, 빛은 계산하고 칠하지 않음, 모든 표면은 도형+형태+재질, 깊이는 평면과 화면 비율, 램프·팔레트 256색 이하, 외톨이 픽셀 1% 미만, 발광체는 몇 개만, 움직임은 정수 픽셀·1/60초 틱, 어떤 크기든 시드 결정적)를 둔다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 결과물 종류는 still, loop, film, game, character, ui이고, `ref.mjs --route <kind>`가 읽을 절만 고른다: game 65.8 KB 6단계, loop 61.0 KB 5단계, still 48.9 KB, character 39.1 KB. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 스크립트: `new-project`, `ref`, `serve`(127.0.0.1, 경로 해시로 8100~8899 포트), `refkit`(그림·글에서 계획, 블록아웃, 영역 검사), `round`(예산 시계·검토·NEXT·`--handover`), `shot`(디버그 뷰), `record`(MP4/GIF, `--check` 이음매, `--motion`, `--twice`), `look`(스타일 수치), `rigid`, `node-run`(브라우저 없이 틱 실행), `build-single`, `harness`(헤드리스 Chrome), `selftest`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 엔진 키트 예: `createPlatformer`, `createHero`, `createWaterSurface`(거울 반사), `createBlades`(풀·갈대), `createCritters`, `createCloudDrift`, `createHanger`(근접 점등 랜턴), `createPart`(구운 회전 각도), `createSprite`, `paintSurface`, `formBevel`, `formRidged`, `patternOf`, `rampFrom`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 갤러리 `assets/gallery/generated/` 12장은 이미지 모델(`google/nano-banana-2.1/edit`)로 만든 그림이고 엔진 출력이 아니다(README가 밝힘). 엔진 출력은 `source/`와 `made-with-engine/`(루프 2편)이다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## How to run

- 설치(실행하지 않고 글에만 적음): `npx skills add xikhar/pixelcore`(프로젝트), `-g`(사용자 전체), `-a claude-code`, 또는 `skills/pixelcore/`를 `~/.claude/skills/pixelcore/`나 `.agents/skills/pixelcore/`로 수동 복사. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 요구 사항: WebGL2 브라우저, Node 22 이상과 Chrome/Chromium(`CHROME=` 지정 가능), 선택으로 ffmpeg. 머신 점검은 `node skills/pixelcore/scripts/selftest.mjs`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 흐름: `new-project.mjs <dir> --kind game --size 480x270` → `round.mjs --start --budget 60 --kind game` → DECISIONS.md → `refkit.mjs plan --brief brief.json --out plan.json --sheet shots/plan.png` → main.js → `shot.mjs` → `round.mjs`(라운드마다 `--note "…" "…" "…"`) → `round.mjs --complete` → 캡처(`record.mjs`) → `round.mjs --handover`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 게임 완주 확인: `node-run.mjs main.js --params "demo=1" --ticks 1800 --trace 60 --fields x,vx,state,done,stuck --until "s.done"`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 루프 이음매 확인: `record.mjs index.html --out shots/chk.mp4 --seconds 6 --check`. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## Observed results

- `selftest.mjs`: Node 22.23.3, ffmpeg 9.0.1, WebGL2(ANGLE Metal, Apple M5 Pro 하드웨어), rAF 60 fps, `time(t)` 재현성까지 15개 항목 PASS. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 게임 계획: 36 shapes, 21 ramps, 105 colours, 광원 4개, 거울 1개. 오른쪽만 누르면 첫 틈에서 떨어져 재시작, 데모 모드는 최종판에서 600틱 10.00초에 `done=true`(라운드 6에서 시작 위치를 x 0.17로 옮기기 전 첫 실행은 720틱 12.00초). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 루프: 날개 3초 한 바퀴, `CADENCE OK`, `SEAM OK`. 숲 윗선에 `createBlades`를 숲 평면으로 얹자 2초 동안 바뀌는 타일이 38%에서 47%로 올라 LIFE 경고가 사라졌다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- `refkit plan`에 갤러리 엔진 렌더 한 장을 넣으면 평면 5, 도형 28, 광원 6, 22색 계획과 블록아웃이 나왔다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 같은 요청의 스킬 없는 캔버스 2D 기준선(게임 139줄, 루프 83줄)은 `look.mjs` 일반 기준에서 5/10 항목 FAIL(외톨이 픽셀, 평평한 영역, 지역 대비, 가장 큰 단색 영역, 팔레트 709·1,035색). pixelcore 판은 같은 측정에서 게임·루프 모두 3/10 FAIL(평평한 영역 57.0·43.9 %, 지역 대비 0.037·0.043, 가장 큰 단색 영역 8.57·12.39 %), 외톨이 픽셀 1.12·1.37 %, 팔레트 105·71색. 기준선 프레임은 2배 화면을 nearest로 줄인 것이라 색이 섞이지 않았다. 첫눈에는 기준선이 더 단순하고 주인공이 잘 읽혔다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 캡처·넘김: 게임은 라운드 16회 뒤 min 48/60에 `--handover` OK(열린 항목 9: 강물 한 면 0.31 stops, 앞 평면 3.9 %, 외톨이 픽셀 1.1 % 등), 루프는 라운드 11회 뒤 min 32/40에 OK(열린 항목 7). 게임 녹화 390프레임(MP4 943 KB, GIF 2.69 MB)에서 서 있는 주인공 머리가 16개 표본 모두 색 거리 0.01로 묻혔다고 나왔다. `rigid.mjs` PASS, `build-single` 2.57 MB(모듈 148개), 루프 `--twice` 180프레임 바이트 일치. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## Limits and gotchas

- 루프 첫 페이지의 `turn` 동작은 계획 도형 상자를 통째로 들어 돌려서, 날개 상자가 탑과 겹치면 탑·지붕까지 돈다. 날개를 `createSprite` + `createPart`로 따로 만들어 해결했다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 앞 평면(fore)은 주광을 받지 않아 앞에 둔 날개가 회색이 되고, 앞 풀에 패턴을 줘도 "한 톤" 경고가 남았다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 주인공 다리 색을 밝게·어둡게·청록으로 바꿔도 `FIGURE OVER THE SAMPLE` 색 거리가 0.07~0.12에 머물렀고, `--done figures`는 "not moved since r02"로 거절됐다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 라운드가 1분 안에 이어지거나 메모가 없으면 `round: refused`가 나온다(빠른 확인은 `shot.mjs`). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 창문 광원 둘레의 띠는 light.md §14대로 판자 램프와 광원 색을 `mixRamps`로 섞어 팔레트에 넣자 `lamp-ramps` 경고가 사라졌지만, 창문에서 멀어지며 한 칸씩 어두워지는 계단과 바깥쪽 띠는 눈에 보이게 남았다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 라운드 뒤에 `plan.json`이나 `.js`를 고치면 `--handover`가 거절되므로(도움말), 되돌린 경우에도 라운드를 한 번 더 돌려야 한다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- `round.mjs`는 `PX_PORT`가 없으면 8080을 보는데, 다른 폴더를 서빙하는 8080이 있으면 "port 8080 serves another folder"로 멈춘다. 프로젝트 포트를 `PX_PORT`로 준다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- CHANGELOG는 Node 22를 시험하지 않았다고 적지만 Node 22.23.3에서 selftest·녹화·node-run이 모두 돌았다(1회). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## Security and privacy

- npm 의존성·install 스크립트·원격 다운로드가 없고, 엔진이 네트워크로 읽는 것은 프로젝트 안 오디오 목록 하나다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- `harness.mjs`는 `--headless=new`, 임시 프로필(`os.tmpdir()`), `--use-mock-keychain`으로 Chrome을 띄운다. `TMPDIR`을 작업 폴더로 돌리자 홈과 시스템 임시 폴더에 남은 것이 없었다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- `new-project` 안내문은 `open http://localhost:<port>/`를 권하지만 스크립트만으로 끝까지 작업할 수 있다. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## Use cases

- 사이드 프로젝트 게임 프로토타입을 `build-single`로 HTML 한 파일로(해 봄). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 랜딩·로딩·404 화면용 이음매 없는 픽셀 루프 MP4/GIF(해 봄). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 캐릭터 첫 페이지로 회전 뷰·걷기 시트를 뽑아 콘셉트 맞추기(일부만). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- 기존 게임 스크린샷에서 `refkit plan`으로 같은 스타일 장면 계획(계획 단계까지만). [source: 2026-12-07-pixelcore | as-of: 2026-12-07]
- (아이디어) 시간 예산·라운드 메모 강제·근거 없는 완료 거절을 코드 리뷰나 화면 비교 스킬에 옮기기. [source: 2026-12-07-pixelcore | as-of: 2026-12-07]

## Related

- [[agent-skills]] — 스킬 묶음 비교와 설치 경로. pixelcore는 도구가 지침보다 훨씬 큰 스킬의 예다.
- [[skills-cli]] — `npx skills add` 동작.
- [[threert]] — 브라우저 밖 Three.js 런타임(3D). 결정적 실행·재현성 관점에서 함께 볼 만하다.
- [[craft-anything]] — 화면을 다시 만들고 픽셀 유사도로 비교하는 도구. 검수 라운드와 비교된다.
