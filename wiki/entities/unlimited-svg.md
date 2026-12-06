---
name: unlimited-svg
description: baidu/Unlimited-SVG (Unlimited SVG Works, MIT). DeepSeek-OCR(DeepEncoder + DeepSeek-V2 MoE 3.34B / ~0.5B 활성) 기반의 Image-to-SVG 전용 모델이다. 공식 코드·가중치 구조, Apple M4 Pro(24GB) MPS 패치 실측(215.71초·1,729토큰·OCR 24/24)과 HTML→SVG 실시간 편집 프로토타입 3경로 비교 결과가 필요할 때 읽는다.
aliases: ["Unlimited-SVG", "Unlimited SVG", "Unlimited SVG Works", "baidu/Unlimited-SVG", "Trace On"]
metadata:
  type: tool
  repo: baidu/Unlimited-SVG
  homepage: https://unlimited-svg.github.io/
  license: MIT
  tags: [AI×FE, 다이어그램, 로컬 LLM, SVG, HTML]
  status: tried
  last_verified: 2026-12-06
  sources: [2026-12-06-unlimited-svg]
  goals: [ui-design, code-understanding]
  use_when: "원본 벡터가 없는 사진·일러스트·다이어그램·레거시 화면 캡처를 의미 계층(`<g id>`, `<linearGradient>`, `<text data-ocr>`)이 살아 있는 SVG로 복원하고 싶을 때. 로컬 BF16 GPU(NVIDIA vLLM/Transformers)로 외부 API 없이 대량 이미지 벡터화를 돌릴 때."
  avoid_when: "HTML 소스가 이미 있는 UI를 실시간으로 드래그·꼭지점 리사이즈할 때(DOM→네이티브 SVG가 3ms·0.1px 정밀도인 반면 Unlimited-SVG는 M4 Pro MPS 215.71초에 차트 막대 평탄화·그룹 분리 오차가 생김). Text-to-SVG나 프롬프트 기반 SVG 부분 수정이 필요할 때(Image-to-SVG 전용). CUDA 없이 공식 스크립트 그대로 Mac에서 바로 쓰려 할 때(4곳의 MPS 패치 필요)."
  install_risk: medium
  cost: "의존성 설치 5.10초 · 가중치 다운로드 6.69 GB(126.8초) · M4 Pro MPS 로드 6.6초(6,542 MB RSS) · 640×400 UI 카드 추론 215.71초(프리필 14.32s + 1,729토큰 8.59 tok/s, 1회)"
  evidence: one-run
---

## Current picture

- `baidu/Unlimited-SVG`(MIT, 2026-12-01 공개)는 DeepSeek-OCR(DeepEncoder + DeepSeek-V2 MoE) 기반의 **Image-to-SVG 전용** 멀티모달 모델이다. 프롬프트는 `<image> SVG:` 고정이며 Text-to-SVG나 SVG 부분 편집은 공식 코드에 없다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 2048×2048 패딩 이미지를 1,024개 공간 시각 토큰(+`image_newline` 32 + `view_seperator` 1 = 1,057 슬롯)으로 압축해 전체 3.34B(6.67 GB BF16) 중 토큰당 ~0.5B(MoE 64+2, Top-6)만 활성화해 최대 30,000토큰의 `viewBox="0 0 1024 1024"` SVG를 생성한다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 공식 갤러리 샘플(`28b862fa92e58333cd00b64a.svg`, 38,590B, 522줄, 14,629토큰) 파싱 결과 `<path>`가 74.5%(353/474)이지만 `#sky`, `#central-glass-tower`, `#left-buildings` 같은 의미 계층 `<g>`와 `<linearGradient>` 8개, `<pattern>` 5개가 살아 있었다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- Apple M4 Pro(24GB)에서 공식 `infer_hf.py` 원본은 41번째 줄 `.eval().cuda()`에서 `AssertionError: Torch not compiled with CUDA enabled`로 즉시 실패했다. 4곳의 MPS 패치(하드코딩 `.cuda()` 제거, SAM 전역 어텐션 512 청크 분할, 불리언 인덱싱 대체, `PYTORCH_ENABLE_MPS_FALLBACK=1` 및 `autocast` 제거)를 적용하자 640×400 HTML 대시보드 카드 PNG(1280×802)에서 215.71초(1,729토큰, 8.59 tok/s) 만에 XML 정상 5,558B SVG가 생성됐다(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- HTML 카드 실측 결과 텍스트 24/24를 100% `<text data-ocr>`로 복원했으나, 6단계 차트 막대가 2단계(`y=571`, `590`)로 평탄화되고 KPI 카드 배경과 글자가 별도 `<g>`로 분리됐으며 우측 버튼이 30px 돌출됐다. 같은 카드를 브라우저 DOM→네이티브 SVG로 변환한 실시간 편집 프로토타입은 ~3ms 만에 `<g>` 20·`<rect>` 16·`<text>` 24를 생성해 드래그 이동과 8핸들 스마트 박스 리사이즈를 0.1px 정밀도로 처리했다(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 가장 중요한 주의점: `trust_remote_code=True`로 Hugging Face 원격 Python 코드 3종을 실행하고 6.67 GB 캐시가 쌓이며, 온라인 데모/HF Space에 사내 화면을 올리면 이미지가 외부 서버로 전송된다. [[cautions-low-2]] 490·491번. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 원본 벡터가 없는 이미지·다이어그램·일러스트에서 그라디언트·의미 계층·OCR 텍스트가 살아 있는 SVG를 로컬 오픈소스(MIT)로 뽑을 때 추천한다(1회 실측 + 공식 샘플 파싱). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- (판정) HTML 소스가 있는 UI를 실시간으로 드래그·꼭지점 리사이즈하는 용도로는 비추천이다. 브라우저 DOM→네이티브 SVG 변환(~3ms, 8,815B, 0.1px 정밀도)이 속도·정확도·1:1 요소 매핑 모두 압도적이며, Unlimited-SVG(215.71초, 막대 평탄화·그룹 분리)는 내부 삽화·원본 없는 그래픽만 맡기는 하이브리드 구성이 맞다(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- (판정) install_risk medium: MIT 코드지만 `trust_remote_code=True` 원격 코드 실행과 6.67 GB 단일 가중치 다운로드, 온라인 데모 업로드 시 외부 전송 주의가 필요하다. [[cautions-low-2]] 490·491번. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## What it is

- 바이두 ERNIE 멀티모달 팀이 공개한 Image-to-SVG 모델로, GitHub `baidu/Unlimited-SVG`(commit `7dca319`, ★ 3,021)에는 `infer_hf.py`(71줄)·`infer_vllm.py`(49줄)만 있고 실제 모델 코드(`modeling_unlimitedsvg.py` 1,037줄, `deepencoder.py` 1,057줄, `modeling_deepseekv2.py`)와 가중치(`model-00001-of-000001.safetensors` 6.67 GB)는 Hugging Face `baidu/Unlimited-SVG`(리비전 `b639846`)에 있다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 아키텍처: DeepEncoder(SAM ViT-B 12층 + CLIP-L-14-224 24층, 2048² → 1,024 공간 토큰 + 32 `image_newline` + 1 `view_seperator` = 1,057 슬롯) → Linear Projector(2048→1280) → DeepSeek-V2 MoE 12층(1 Dense + 11 MoE, 라우팅 64 + 공유 2, Top-6 활성 ~0.5B / 전체 ~3.34B, `max_position_embeddings=32768`, `max_new_tokens=30000`). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## How to run

- 공식 환경(NVIDIA BF16 Linux): `uv venv .venv-svg-hf --python 3.12` 후 `torch==2.6.0`, `torchvision==0.21.0`, `transformers==4.46.3`, `tokenizers==0.20.3`, `safetensors==0.8.0`, `pillow==13.0.0`, `einops==0.8.2`, `addict==2.4.0`, `easydict==1.14`, `accelerate==1.16.0`, `requests==2.34.2`, `huggingface_hub==0.36.0`을 설치하고 `CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python infer_hf.py input.png`를 실행한다(vLLM 0.33.0 서버 경로도 README에 포함). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- Apple Silicon(macOS MPS) 실행: 공식 스크립트는 실패하므로 `PYTORCH_ENABLE_MPS_FALLBACK=1`, `.to(device="mps", dtype=torch.bfloat16)`, SAM 전역 어텐션 4개 블록 쿼리 512 청크 분할, `masked_scatter_` → 불리언 인덱싱 대체, `autocast` 미사용 패치를 적용해 `work/unlimited-svg/proto/infer_mps.py`로 실행했다(커뮤니티 PR #5 및 MLX 포트 참고). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## Observed results

- 공식 `infer_hf.py` 원본 실행(Apple M4 Pro, macOS 27.2.1): 20초 가중치 로드 뒤 `infer_hf.py:41` `.eval().cuda()`에서 `AssertionError: Torch not compiled with CUDA enabled`로 중단(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- MPS 패치 로컬 추론(Apple M4 Pro 24GB, `html-card-input.png` 1280×802): BF16 로드 6.6초(6,542 MB RSS), 프리필 14.32초(시각 슬롯 1,057, 프롬프트 1,060토큰), 디코드 201.4초(1,729토큰, 평균 8.59 tok/s, 초반 12.55 → 후반 8.59 tok/s), 총 215.71초. 출력 5,558B(68줄, XML 유효, `<text>` 24·`<rect>` 11·`<g>` 9·`<path>` 8, OCR 24/24 정확)(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- HTML→SVG 실시간 편집 프로토타입(`work/unlimited-svg/proto/editor.html`, Playwright Chromium 153): `<foreignObject>`는 단일 래퍼 1개뿐이라 개별 편집 불가; DOM→네이티브 SVG는 ~3ms 만에 8,815B(2,741토큰, `<g>` 20·`<rect>` 16·`<text>` 24·`<path>` 1)를 생성했고 `kpi-latency` 드래그(+36, +28)·남동쪽 스마트 박스 리사이즈(188.7×94.9 → 262.7×128.9)·`bar-thu` 위쪽 리사이즈(-22px)·`btn-export-cta` Scale(-56px, 글자 1.48배 찌그러짐 확인) 모두 콘솔 에러 0건으로 검증(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## Limits and gotchas

- UI 차트 막대 6단계 높이(`36·48·42·62·54·30px`)가 Unlimited-SVG 출력에서 2단계(`y=571`, `590`)로 평탄화됐고, KPI 카드 3개 배경과 글자 9개가 형제 그룹(`#path-properties` vs `#property-labels`)으로 분리됐으며 우측 CTA 버튼이 카드 오른쪽 테두리 밖으로 30px 돌출됐다(1회). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- HTML→SVG 변환 뒤에는 CSS Flexbox/Grid 자동 재배치, 텍스트 자동 줄바꿈(reflow), 복잡한 CSS 블러·다중 그림자, 반응형 미디어쿼리가 사라져 원본 HTML/CSS 자동 역변환에 명확한 한계가 있다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- Apple Silicon MPS eager 디코딩은 8.59 tok/s 수준이라 1만 토큰 이상 복잡한 그림은 20분 넘게 걸린다. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## Security and privacy

- `trust_remote_code=True`로 Hugging Face 원격 Python 모듈 3종을 실행하며, 기본 캐시(`~/.cache/huggingface/hub`)에 6.69 GB가 남는다. 리비전(`b639846`) 고정과 `HF_HOME` 격리를 권한다. [[cautions-low-2]] 490번. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 공식 온라인 데모·Hugging Face Space(`akhaliq/Unlimited-SVG-ZeroGPU`)에 사내 화면 이미지를 업로드하면 외부 서버로 전송되므로 민감한 UI는 로컬 추론 또는 브라우저 로컬 DOM→SVG 변환만 사용한다. [[cautions-low-2]] 491번. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## Use cases

- 대시보드·리포트 HTML 카드를 Figma/슬라이드용 편집 가능 벡터로 꺼낼 때 DOM→네이티브 SVG + 스마트 박스 리사이즈 편집기 사용(직접 해 봄). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- 원본 벡터가 없는 PNG 다이어그램·일러스트·도면을 의미 계층 SVG로 복원할 때 `baidu/Unlimited-SVG` 사용(직접 해 봄, 대량은 NVIDIA GPU+vLLM 권장). [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
- (아이디어) 레거시 웹 화면 리디자인 시 UI 프레임은 DOM→SVG로, 캔버스 차트·배너 삽화는 Unlimited-SVG로 뽑아 단일 편집 캔버스에서 합치는 하이브리드 워크플로. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]

## Related

- [[diagram-design]], [[open-design]], [[orca]], [[playwright-test]]. [source: 2026-12-06-unlimited-svg | as-of: 2026-12-06]
