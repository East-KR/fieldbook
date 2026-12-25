---
name: gnm
description: Google이 Apache 2.0 라이선스로 공개한 파라메트릭 3D 인체 모델(GNM Head v4, GNM Body v4 Preview)과 단안 RGB 이미지·영상 3D 두상 복원 및 68채널 OpenXR 블렌드셰이프 변환 스택. 상업용 디지털 휴먼, 구강 포함 3D 두상 복원, 멀티 백엔드 인체 기하 모델을 고를 때 읽는다.
aliases: ["Google GNM", "GNM", "google/GNM", "google-gnm", "GNM Head", "GNM Body", "GNM Head Prediction", "GLR", "GMR", "OpenXRConversion"]
metadata:
  type: tool
  repo: google/GNM
  homepage: https://google.github.io/GNM/
  license: Apache-2.0
  tags: [AI, 3D, 애니메이션, 영상, 성능]
  status: tried
  last_verified: 2026-12-25
  sources: [2026-12-25-gnm]
  goals: []
  use_when: "Apache 2.0 상업 허용 라이선스로 안구·치아·혀까지 통합된 3D 두상 모델(`GNM Head v4`)과 단안 RGB 이미지·영상 3D 복원 및 68채널 OpenXR 변환 파이프라인을 구축할 때. NumPy, JAX, PyTorch, TensorFlow 4종 백엔드에서 동일 정점을 내는 인체 기하 백본이 필요할 때."
  avoid_when: "당장 학습된 포즈 보정기와 다중 LOD, 공식 전신 추론 스택이 완비된 전신 디지털 휴먼이 필요할 때(`GNM Body`는 프리뷰 단계로 포즈 보정기와 전신 추론기 미포함). 피부 알베도·모발·의복이 포함된 완제품 아바타 에셋이 필요할 때."
  install_risk: low
  cost: "uv pip install 15.46초(167패키지, 2.7 GB), Homebrew LLVM 1.7 GB, Shape 모델 3종 166.1 MB, Prediction TFLite 4종 3.33 GiB, 단일 이미지 2,000스텝 CPU 피팅 약 50초, 60프레임 영상 400스텝 피팅 52.2초(모두 1회)"
  evidence: one-run
---

## Current picture

- Google이 Apache 2.0 라이선스로 공개한 3D 파라메트릭 인체 모델(`GNM Shape`: `GNM Head v4` 17,821정점, `GNM Body v4 Preview` 37,105정점)과 단안 RGB 얼굴 복원 스택(`GNM Head Prediction`: GLR, GMR, JAX `FirstOrderFitter`, `OpenXRConversion`) 통합 저장소다(v3.0.0, 커밋 `69a73d4`, 스타 9,587, 포크 852). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `gnm/shape/gnm_xnp.py` 공통 코어로 NumPy, JAX, PyTorch, TensorFlow 4종 백엔드를 지원하며, Apple M4 Pro CPU 실측 결과 4종 백엔드 간 최대 절대 정점 오차가 0.36 마이크로미터 이하로 일치했다(Batch=16 기준 JAX JIT Head 2.84 ms, Body 5.65 ms, 1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head v4`(53.8 MB)는 피부·좌우 안구·상하 치아와 잇몸·혀를 단일 토폴로지와 7타일 Mari/OpenUSD UDIM(1001~1007)으로 통합했고, `GNM Body v4 Preview`(78.7 MB)는 골격 61차원(`skeletal_pca_mapping`)과 연조직·부위 291차원을 분리하고 88관절 swing-twist 리그로 150도 손목 비틀림의 LBS 붕괴(최대 47.15 mm 차이)를 방지했다(1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head Prediction` 실측 결과 729점 GLR은 `edge_xxs`(31.81 MiB) 14.1 ms 대 `vit_large`(1,514.17 MiB) 902~907 ms(64배 속도 차, 중앙값 오차 2.3 px), Direct GMR 195~342 ms, 2,000스텝 JAX 피팅 약 50초, 60프레임 영상 피팅 52.2초, 68채널 `OpenXRConversion`(2.58 MiB) 0.039 ms를 기록했다(1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- 주의: macOS CPU에서 `OpenXRConversion`(TensorFlow `tf.lite.Interpreter`)과 Mitsuba(`libLLVM.23.1.dylib`)를 같은 Python 프로세스에서 TensorFlow 먼저 실행하면 LLVM 심볼 충돌로 세그폴트(exit 139)가 발생하며([[cautions-low-3]] 568번), `GNM_CACHE_DIR` 미설정 시 `~/.cache/gnm/`에 약 3.5 GB 모델이 쌓인다([[cautions-low-3]] 569번). [source: 2026-12-25-gnm | as-of: 2026-12-25]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) `GNM Head v4`와 `GNM Head Prediction`은 상업용 XR 아바타·디지털 휴먼 파이프라인에 즉시 도입할 가치가 높다: Apache 2.0 전면 허용, 안구·치아·혀 통합 17,821정점 토폴로지, 4종 백엔드 0.36 마이크로미터 수치 일치, 0.039 ms OpenXR 68채널 변환까지 한 저장소에서 동작한다(1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- (판정) `GNM Body v4 Preview`는 골격 61차원 분리와 88관절 swing-twist 리그(150도 비틀림 47.15 mm 보전) 설계가 우수하나 학습된 포즈 보정기와 공식 전신 추론 스택이 빠져 있으므로, 당장 전신 프로덕션 리깅이 필요하면 Apache 2.0의 Meta MHR(7단계 LOD, 127관절, MLP 포즈 보정기)과 비교 평가해야 한다(1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- (판정) install_risk low: 외부 텔레메트리나 전역 설정 변경이 없고 `GNM_CACHE_DIR`로 약 3.5 GB 모델 캐시를 격리할 수 있다. 다만 macOS CPU에서 TensorFlow와 Homebrew LLVM 기반 Mitsuba를 같은 프로세스에 섞을 때 발생하는 세그폴트([[cautions-low-3]] 568번)와 `OpenXRConversion`의 8개 `eyes_look_*` 0.0 마스킹은 피해서 써야 한다(1회). [source: 2026-12-25-gnm | as-of: 2026-12-25]

## What it is

- 라이선스 Apache-2.0, GitHub 스타 9,587, 포크 852(2026-12-25 조회), 분석 버전 v3.0.0(커밋 `69a73d4`), 클론 크기 107 MB, Python 3.12+ 요구. [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head v4`(`gnm_head.npz` 53.8 MB): 17,821정점, 17,662쿼드(35,324삼각형), 4관절(`world_aligned`), Identity 253D(머리 170, 안구 3, 치아 80), Expression 383D(좌안 100, 우안 100, 하안면 150, 혀 32, 동공 1), 선형 포즈 보정기 포함, 46개 정점 그룹, 7 UDIM 타일(1001~1007). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM OpenXR Head v4`(`gnm_openxr_head.npz` 33.6 MB): 17,821정점, 4관절(`world_aligned`), Identity 126D, Expression 68D(`XR_ANDROID_face_tracking`). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Body v4 Preview`(`gnm_body.npz` 78.7 MB): 37,105정점, 37,000쿼드(74,000삼각형), 64 제어 관절 + 24 비틀림 보조 관절(88-joint `deformation_rig`, `bone_aligned`), Identity 352D(61 `skel_*` + 100 `body_*` + 100 `face_*` + 80 `teeth_*` + 8 `hand_*` + 3 `eyes_*`), Expression 383D(Head와 동일), 포즈 보정기 없음, 53개 정점 그룹, 7 UDIM 타일(1002~1007 Head와 동일). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head Prediction`: GLR 729점 랜드마크 모델(`edge_xxs` 31.81 MiB, `vit_large` 1,514.17 MiB), GMR 3D 초기 회귀 모델(`vit_large` 1,785.91 MiB), JAX+Optax `FirstOrderFitter`(4종 시나리오), `OpenXRConversion` MLP(2.58 MiB) 및 3종 시계열 후처리기로 구성. [source: 2026-12-25-gnm | as-of: 2026-12-25]

## How to run

- macOS CPU 선행 도구: `brew install llvm ffmpeg`, 환경 변수 `DRJIT_LIBLLVM_PATH="$(brew --prefix llvm)/lib/libLLVM.dylib"`와 `GNM_CACHE_DIR="$PWD/.gnm-cache"` 설정. [source: 2026-12-25-gnm | as-of: 2026-12-25]
- 격리 설치: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -e "./GNM[all]"` (167개 패키지, 2.7 GB, 15.46초). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- 단일 이미지 3D 복원 예시: `.venv/bin/python GNM/gnm/prediction/examples/fit_gnm_to_image.py --input=single_image/image_01.jpg --output=fit.png`. [source: 2026-12-25-gnm | as-of: 2026-12-25]

## Observed results

- 4종 백엔드 순전파 속도 및 수치 일치도(Apple M4 Pro CPU, 1회): Head(Batch 1/16) JAX JIT 1.31/2.84 ms(컴파일 96.5 ms, 오차 `5.96e-8 m`), NumPy 1.66/5.04 ms, PyTorch 1.86/5.00 ms(`8.94e-8 m`), TensorFlow 7.57/14.29 ms(`5.96e-8 m`); Body(Batch 1/16) JAX JIT 2.37/5.65 ms(컴파일 164.0 ms, `3.58e-7 m`), NumPy 2.78/9.89 ms, PyTorch 3.25/16.10 ms(`2.38e-7 m`), TensorFlow 11.90/40.11 ms(`3.58e-7 m`). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Body` 골격 편집 및 swing-twist 실측(1회): 템플릿 신장 1.7081 m → 양측 허벅지 `+2σ` 편집 시 1.7607 m(+5.27 cm, 지면 접지 유지), 골격 PCA `+2.5σ` 시 1.948 m; 오른손 150도 Z축 비틀림에서 기본 88관절 리그 대 `without_helper_joints()` 64관절 LBS 최대 정점 차이 47.15 mm, 전완 평균 차이 37.69 mm. [source: 2026-12-25-gnm | as-of: 2026-12-25]
- GLR 729점 실측(1회): `image_01.jpg`에서 `edge_xxs` 14.1 ms vs `vit_large` 907.0 ms(64.3배, 중앙값 오차 2.28 px, 평균 3.17 px, p95 8.22 px), `image_03.jpg`에서 `edge_xxs` 14.1 ms vs `vit_large` 902.2 ms(63.8배, 중앙값 오차 2.30 px, 평균 3.60 px, p95 10.99 px). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- 단일 이미지 및 60프레임 영상 3D 복원 실측(1회): `Direct GMR` 342 ms(냉시작) / 195 ms(웜업), 단일 이미지 2,000스텝 `FirstOrderFitter` 50.18초(`image_01`)·49.29초(`image_03`), `video/set_01/clip_01.mp4` 60프레임 2단계 400스텝 피팅 52.20초, ffmpeg MP4 출력 378.6 KB(0.13초). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `OpenXRConversion` 실측(1회): 단일 프레임 중앙값 0.039 ms(Python+XNNPACK), `Sample 03` 상위 채널 `jaw_drop` 0.789·`eyes_closed_r` 0.717·`eyes_closed_l` 0.712, 8개 `eyes_look_*` 시선 채널 전부 `0.0` 마스킹 확인. [source: 2026-12-25-gnm | as-of: 2026-12-25]

## Limits and gotchas

- macOS CPU에서 `OpenXRConversion`(TF `tf.lite.Interpreter`) 호출 후 같은 프로세스에서 Mitsuba(`libLLVM.23.1.dylib`)를 렌더링하면 LLVM 심볼 충돌로 세그폴트(exit 139)가 발생한다([[cautions-low-3]] 568번). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head`(253D Identity, `world_aligned`)와 `GNM Body`(352D Identity, `bone_aligned`)는 정체성 계수가 직접 호환되지 않고 회전축 변환(`bone_aligned_to_world_aligned_rotations`)이 필요하다. [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `quad_uvs`·`triangle_uvs` 레거시 UV는 모든 부위가 `[0, 1]²`에 겹치므로 단일 텍스처 적용 시 오염이 생기며 `quad_uvs_udim`·`triangle_uvs_udim`을 써야 한다. [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `OpenXRConversion`의 8개 `eyes_look_*` 채널은 항상 `0.0`을 반환해 시선은 별도 안구 관절 회전에서 가져와야 한다. [source: 2026-12-25-gnm | as-of: 2026-12-25]

## Security and privacy

- 코드, 가중치, 합성 샘플 미디어 모두 Apache 2.0 라이선스이며 모델 카드에 동의 스캔·합성 데이터만 사용했고 MIA(멤버십 추론 공격) 검증을 통과했다고 명시한다. 외부 텔레메트리 전송은 확인되지 않았고 `GNM_CACHE_DIR`로 캐시 경로를 격리하면 `~/.cache/gnm`에 파일이 남지 않는다. [source: 2026-12-25-gnm | as-of: 2026-12-25]

## Use cases

- 단안 RGB 사진·영상에서 3D 두상과 68채널 OpenXR 표정·혀 애니메이션을 추출해 XR 아바타에 연결한다(직접 실행). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- Apache 2.0 라이선스로 4종 ML 프레임워크(NumPy, JAX, PyTorch, TF)에서 동일한 3D 인체 기하와 합성 학습 데이터를 생성한다(직접 실행). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Head`와 `GNM Body`의 공통 UDIM 타일(1002~1007)과 383D 표정 기저로 클로즈업 디지털 휴먼 텍스처와 리깅을 재사용한다(일부 확인). [source: 2026-12-25-gnm | as-of: 2026-12-25]
- `GNM Body`의 직교 분리된 골격 61D와 연조직 100D 모드로 치수·체형별 인체공학 표본을 생성한다(일부 확인). [source: 2026-12-25-gnm | as-of: 2026-12-25]

## Related

- [[three-live]] — Google 조직 아래 공개된 또 다른 Apache 2.0 3D 도구(Three.js 격리 실행·GLB/USDZ 변환).
- [[demolab]] — Google Gemini 팀의 Apache 2.0 웹 디자인·시각화 스킬 묶음.
