---
name: 2026-12-06-unlimited-svg
description: "원문 글: Unlimited-SVG 검증과 HTML 화면의 실시간 SVG 편집 비교. 이미지를 구조화된 SVG 코드로 변환하는 바이두의 오픈소스 Image-to-SVG 모델입니다."
metadata:
  type: "article"
  title: "Unlimited-SVG 검증과 HTML 화면의 실시간 SVG 편집 비교"
  date: "2026-12-06"
  repo: "baidu/Unlimited-SVG"
  tags: ["AI×FE", "다이어그램", "로컬 LLM", "SVG", "HTML"]
  reading_minutes: 22
  byline: "github.com/baidu/Unlimited-SVG huggingface.co/baidu/Unlimited-SVG 읽는 데 22분 commit 7dca319, HF b639846 (2026-12-01)"
  human_page: "../../site/2026-12-06-unlimited-svg.html"
---

# Unlimited-SVG 검증과 HTML 화면의 실시간 SVG 편집 비교

이미지를 구조화된 SVG 코드로 변환하는 바이두의 오픈소스 Image-to-SVG 모델입니다.

## 요약

Unlimited-SVG는 DeepSeek-OCR 기반 멀티모달 모델로, 그림 한 장을 받아 `<g>`, `<rect>`, `<text>`, `<path>` 계층이 살아 있는 SVG를 생성합니다. Text-to-SVG나 SVG 부분 편집 기능은 없습니다.

**판정: 원본 유무에 따라 AI 벡터화와 DOM 변환을 구분해 씁니다** 원본 벡터가 없는 사진, 일러스트, 도표를 의미 계층 SVG로 복원할 때는 MIT 라이선스 6.67GB, 0.5B 활성 MoE 구조인 Unlimited-SVG가 유용합니다. 반대로 HTML 소스가 있는 UI를 꼭짓점 리사이즈와 드래그로 실시간 편집할 때는 3ms 만에 0.1px 정밀도를 내는 브라우저 DOM→네이티브 SVG 변환이 정확합니다.

### HTML을 SVG로 옮기는 세 가지 경로

1. **경로 1: foreignObject 래핑**: 1ms 미만으로 화면을 그대로 복제하지만 SVG 안에 단일 래퍼 노드 1개만 남아 개별 요소 이동과 리사이즈가 불가능합니다.
2. **경로 2: DOM에서 네이티브 SVG 생성**: 약 3ms 소요. getComputedStyle과 좌표로 `<g>`, `<rect>`, `<text>`, `<path>`를 1대1 생성해 드래그와 꼭짓점 리사이즈가 바로 동작합니다.
3. **경로 3: PNG에서 Unlimited-SVG 추론**: M4 Pro 로컬 MPS 실측 기준 1,729토큰에 215.71초가 걸립니다. 글자 24개 OCR은 모두 맞혔으나 차트 막대 평탄화와 그룹 분리가 생깁니다.
4. **실무 결합: 하이브리드 캔버스**: UI 뼈대는 DOM→SVG가, 원본 없는 삽화와 도면만 Unlimited-SVG가 맡아 한 SVG 편집기에서 조합하는 구성이 적합합니다.

### baidu/Unlimited-SVG: 0.5B 활성 MoE로 의미 계층 SVG를 생성하는 모델

2026년 12월 1일 바이두가 MIT 라이선스로 공개한 Unlimited-SVG는 DeepSeek-OCR 기반의 Image-to-SVG 전용 모델입니다. Text-to-SVG나 SVG 부분 편집 프롬프트는 없으며 항상 `<image> SVG:` 프롬프트로 2048×2048 패딩 이미지를 받아 `viewBox="0 0 1024 1024"` SVG를 생성합니다.

SAM ViT-B 12층과 CLIP-L-14 24층을 결합한 DeepEncoder가 2048² 이미지를 공간 토큰 1,024개와 줄바꿈 32개, 구분자 1개를 합친 1,057개 슬롯으로 압축합니다. 이어서 전체 3.34B 중 64+2 전문가에서 Top-6 약 0.5B만 활성화하는 12층 DeepSeek-V2 MoE가 최대 30,000토큰까지 디코딩합니다. 공식 갤러리 샘플 1건을 파싱해 보니 14,629토큰 38.6KB 안에 353개 `<path>`가 74.5%를 차지하면서도 `#sky`, `#central-glass-tower`, `#left-buildings` 의미 계층과 `<linearGradient>` 8개가 포함돼 있었습니다.

*[그림] config.json과 modeling\_unlimitedsvg.py 코드에서 확인한 5단계 추론 파이프라인과 macOS MPS 제약 4가지입니다.*

*[그림] 공식 MIT 갤러리 샘플 파싱 결과입니다. 474노드, 14,629토큰 안에 의미 계층 ID와 그라디언트가 살아 있습니다. 출처: baidu/Unlimited-SVG.*

공식 스크립트는 NVIDIA BF16 Linux 전용이라 Apple M4 Pro에서 `infer_hf.py`를 그대로 실행하면 41번째 줄 `.eval().cuda()`에서 `AssertionError`가 발생합니다.

### Apple M4 Pro 24GB 환경에서 MPS 패치로 실제 추론 완료

`modeling_unlimitedsvg.py`와 `deepencoder.py` 원격 코드를 분석해 Mac 실행을 막는 원인 네 가지를 찾았습니다. 하드코딩된 `.cuda()` 10곳, 2048² SAM 전역 어텐션의 6.44GB 상대 위치 바이어스 텐서, PyTorch 2.6 MPS의 `masked_scatter_` 손상과 `bicubic+antialias` 미지원, `autocast("mps")`가 `MoEGate`의 FP32 라우팅을 깨뜨리는 문제입니다.

쿼리 512 청크 분할과 불리언 인덱싱, `PYTORCH_ENABLE_MPS_FALLBACK=1`, `autocast` 제거를 런타임 패치로 적용해 1280×802 크기로 캡처한 640×400 HTML 대시보드 카드 PNG를 입력했습니다. 모델은 6.6초 만에 RSS 6,542MB BF16 상태로 적재됐고, 프리필 14.32초와 8.59 tok/s 디코드 201.4초를 합쳐 총 215.71초 만에 XML 검증을 통과하는 1,729토큰 5,558B SVG를 생성했습니다.

*[그림] 공식 infer\_hf.py를 Mac에서 원본 그대로 실행했을 때 출력된 CUDA 오류 터미널 화면입니다.*

*[그림] 동일한 640×400 HTML 카드를 원본, 3ms DOM→네이티브 SVG, 215.71초 Unlimited-SVG 로컬 MPS 결과로 나란히 비교한 화면입니다.*

- 215.71 초: 1,729토큰, 8.59 tok/s 기준 M4 Pro MPS 추론 시간
- 24 / 24 건: Unlimited-SVG 대시보드 카드 글자 OCR 적중 수
- ~3 ms: 브라우저 DOM에서 네이티브 SVG로 변환하는 시간
- 6.67 GB: 단일 BF16 safetensors 모델 가중치 파일 크기

Unlimited-SVG는 카드 글자 24개를 오타 없이 `data-ocr` 텍스트로 복원했지만, 차트 막대 6단계 높이가 2단계로 평탄화되고 KPI 글자가 배경 박스와 별도 그룹으로 분리됐으며 오른쪽 버튼이 30px 밖으로 밀렸습니다.

### HTML에서 SVG로 가는 3가지 경로 중 DOM 변환이 편집에 유리한 이유

동일한 640×400 Flexbox 카드를 세 경로로 변환해 비교했습니다. `<foreignObject>`를 쓰는 경로 1은 1ms 미만으로 화면을 복제하지만 SVG 레이어 안에 단일 `<foreignObject>`만 남아 카드나 막대를 개별 선택하거나 드래그할 수 없고 `<img>`나 디자인 도구에서 보안 및 글꼴 제약으로 깨집니다.

브라우저 `getComputedStyle`, `getBoundingClientRect`, `Range.getClientRects`로 직접 요소를 만드는 경로 2는 약 3ms 만에 카드와 배지, 막대, 버튼을 20개 `<g>`, 16개 `<rect>`, 24개 `<text>`로 이루어진 2,741토큰 8,815B SVG로 분리했습니다.

*[그림] HTML을 SVG로 바꾸는 3가지 경로의 시각 재현, 개별 편집, 속도 비교표입니다.*

*[그림] <foreignObject> 래핑 모드 화면입니다. 640×400 전체 외곽 상자 하나만 잡혀 내부 요소를 따로 편집할 수 없습니다.*

HTML 소스가 이미 브라우저에 있는 UI라면 이미지로 찍어 AI 모델에 다시 넣는 것보다 DOM의 계산된 스타일을 직접 SVG 요소로 변환하는 편이 약 7만 배 빠르고 좌표 오차도 0.1px 이내입니다.

### 실시간 드래그와 꼭짓점 리사이즈 프로토타입 Playwright 실측

자체 제작한 실시간 SVG 편집기 `editor.html`에서 Playwright Chromium으로 마우스 클릭, 드래그, 핸들 리사이즈를 실행해 전후 좌표와 DOM 변화를 측정했습니다. `kpi-latency` 카드를 선택하면 8개 꼭짓점 및 변 핸들이 표시되고, 본체를 가로 36px, 세로 28px 드래그하면 `transform="translate(36, 28)"`이 붙으며 좌표가 `25, 78.5`에서 `61, 106.5`로 갱신됩니다.

남동쪽 `se` 핸들을 가로 74px, 세로 34px 당길 때는 구현 방식에 따라 결과가 달랐습니다. 배경 `<rect>`의 `width`와 `height`만 갱신하는 스마트 박스 리사이즈는 `188.7×94.9`에서 `262.7×128.9`로 커지면서도 글자 비율과 12px 둥근 모서리를 유지했고, `bar-thu` 막대 위쪽 핸들 `-22px` 조절도 정확히 동작했습니다. 반면 `btn-export-cta`에 단순 `transform="scale(1.479, 1)"`을 적용하면 버튼 글자가 가로로 1.48배 늘어났습니다.

*[그림] DOM→네이티브 SVG 변환 직후 kpi-latency를 선택해 8개 핸들과 실시간 SVG DOM이 표시된 화면입니다.*

*[그림] 가로 36, 세로 28 드래그 이동 뒤 남동쪽 핸들로 262.7×128.9까지 스마트 박스 리사이즈한 캡처입니다.*

이동 실험에서 SVG 고유 특성도 확인됐습니다. Flexbox처럼 형제 카드가 자리를 비켜 주지 않고 DOM 순서대로 겹치며, 카드 폭을 줄여도 `<text>`는 자동 줄바꿈되지 않습니다.

### 박스 리사이즈 대 Path 제어점 편집, 실무용 하이브리드 구성

M4 Pro에서 생성한 Unlimited-SVG 결과를 같은 편집기 4번 탭에 올려 `#request-volume-chart`를 가로 38.3px, 세로 -28.9px 드래그 이동하고 Path 꼭짓점 오버레이를 켰습니다. 차트 막대가 `<rect>`가 아닌 베지어 곡선 `<path>`로 생성돼 모서리마다 주황색 제어점이 8개씩 표시됐고, 원본 HTML 셀렉터가 없어 CSS 역반영은 불가능했습니다.

실무에서는 대상에 따라 경로를 나누어야 합니다. 대시보드나 리포트 UI를 Figma나 슬라이드용 벡터로 꺼내 다듬을 때는 DOM→네이티브 SVG 변환을 쓰고, 원본 소스가 없는 PNG 도표나 일러스트, CAD 스케치를 복원할 때는 Unlimited-SVG를 씁니다. 두 출력을 한 SVG 캔버스에 합치는 하이브리드 구성이 실용적입니다.

*[그림] Unlimited-SVG 출력을 같은 편집기에 올려 드래그 이동과 막대 <path> 베지어 제어점을 확인한 화면입니다.*

*[그림] DOM→SVG 기반 UI 구조 편집과 Unlimited-SVG 비정형 그래픽 벡터화를 결합한 하이브리드 워크플로입니다.*

프로덕션 반응형 웹 코드를 양방향으로 수정하려는 목적이라면 SVG 변환을 거치지 않고 라이브 DOM에서 CSS 토큰과 클래스를 직접 고치는 편이 맞습니다.

### 직접 실험하고 정리한 장단점

**좋았던 점**

- Unlimited-SVG 품질: 6.67GB MIT 모델로 풍경에서는 `#sky`, `#tower` 의미 계층과 그라디언트를, UI에서는 글자 24/24 `data-ocr` 복원을 확인했습니다.
- Apple Silicon 실행 확인: 공식 스크립트는 CUDA 전용이나 4곳의 MPS 패치로 24GB M4 Pro에서 실제 추론을 끝까지 마쳤습니다.
- DOM→네이티브 SVG 편집기: 순수 브라우저 JS로 3ms 만에 편집 가능한 `<g>`, `<rect>`, `<text>`를 생성하고 Playwright 드래그와 8핸들 리사이즈를 오류 0건으로 검증했습니다.
- 스마트 박스 리사이즈: `<rect>`의 너비와 높이를 직접 갱신해 글자 왜곡 없이 카드와 막대 크기를 실시간 조정했습니다.

**아쉬운 점**

- Unlimited-SVG 환경 제약: `infer_hf.py`와 `modeling_unlimitedsvg.py` 10곳에 `.cuda()`가 고정돼 있고 M4 Pro MPS 디코딩은 8.59 tok/s로 1,729토큰에 215.71초가 걸립니다.
- AI 벡터화의 수치와 그룹 오차: 차트 막대 6단계 높이가 2단계로 평탄화되고 KPI 카드와 글자가 별도 그룹으로 분리되며 오른쪽 버튼이 30px 밀렸습니다.
- SVG 레이아웃의 구조적 한계: Flexbox와 Grid 자동 재배치, 텍스트 줄바꿈, 복합 CSS 블러와 그림자, 반응형 HTML 역변환은 지원되지 않습니다.
- 단순 Scale과 Path 편집 차이: `<g>`에 `scale()`을 쓰면 글자가 찌그러지고, `<path>` 곡선 수정에는 별도 베지어 제어점 엔진이 필요합니다.

### 활용 시나리오

- **HTML 대시보드와 리포트 카드를 벡터로 추출해 다듬을 때** [직접 확인]: 경로 2인 DOM→네이티브 SVG로 3ms 만에 `<g>`, `<rect>`, `<text>`를 뽑고 스마트 박스 리사이즈와 드래그로 조정한 뒤 Figma나 슬라이드에 붙여 넣습니다.
- **원본 소스가 없는 PNG 다이어그램과 일러스트를 레이어 SVG로 바꿀 때** [직접 확인]: baidu/Unlimited-SVG로 24/24 OCR 텍스트와 의미 계층 `<g>`, `<linearGradient>` 복원을 M4 Pro MPS에서 확인했으며 대량 처리는 NVIDIA BF16과 vLLM이 적합합니다.
- **레거시 화면의 UI 프레임과 내부 그래픽을 함께 리디자인할 때** [아이디어]: 버튼과 카드 뼈대는 DOM→SVG로 0.1px 정밀도로 옮기고, 캔버스 차트와 삽화 영역만 잘라 Unlimited-SVG로 벡터화해 한 SVG 편집기에 합칠 수 있습니다.
- **실제 서비스 반응형 HTML과 CSS 코드를 시각적으로 수정할 때** [일부 확인]: SVG로 변환하면 Flexbox, 텍스트 줄바꿈, 미디어쿼리가 끊겨 역반영이 어려우므로 라이브 DOM 위에서 CSS를 직접 수정하는 편이 맞습니다.

### 설치 전 확인 사항

- [중간] `baidu/Unlimited-SVG`는 `trust_remote_code=True`로 Hugging Face의 커스텀 Python 코드 3종을 실행하고 단일 가중치 6.67GB를 캐시에 내려받습니다. 리비전 커밋 `b639846`을 고정하고 `HF_HOME`을 격리 폴더로 지정해야 합니다.
- [중간] 공식 온라인 데모나 Hugging Face Space에 비공개 UI 캡처를 올리면 이미지가 외부 서버로 전송됩니다. 내부 화면은 로컬 추론이나 브라우저 로컬 DOM→SVG 변환만 사용해야 합니다.
- [낮음] 공식 `infer_hf.py`는 Apple Silicon에서 `.cuda()` 오류로 멈추며, `safetensors` 메타데이터 누락으로 일부 환경에서 VRAM을 2배 쓰는 FP32 업캐스트가 보고돼 `.to(torch.bfloat16)` 명시가 안전합니다.

### 시작 명령

MIT 라이선스 오픈소스입니다. Apple Silicon Mac에서는 PR #5 계열 MPS 패치나 커뮤니티 MLX 포트가 필요하며, HTML UI 실시간 편집은 브라우저 DOM→SVG 변환으로 바로 구현할 수 있습니다.

```
git clone https://github.com/baidu/Unlimited-SVG.git
cd Unlimited-SVG && uv venv .venv-svg-hf --python 3.12
uv pip install --python .venv-svg-hf/bin/python torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 easydict==1.14 accelerate==1.16.0 requests==2.34.2 huggingface_hub==0.36.0
CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python infer_hf.py input.png
```

## 세 줄 요약

- MIT 라이선스로 공개된 baidu/Unlimited-SVG는 DeepSeek-OCR 기반 Image-to-SVG 전용 멀티모달 모델입니다. 2048×2048 이미지를 시각 토큰 1,024개와 줄바꿈 32개, 구분자 1개를 합친 1,057개 슬롯으로 압축하고, 전체 3.34B 중 토큰당 약 0.5B만 활성화하는 MoE 디코더로 `<g>`, `<rect>`, `<text data-ocr>`, `<path>`, `<linearGradient>` 계층이 살아 있는 SVG를 생성합니다.
- 공식 `infer_hf.py`는 CUDA가 하드코딩돼 Mac에서 바로 오류가 나지만, 4곳의 MPS 패치를 적용하자 24GB Apple M4 Pro에서 추론이 끝까지 실행됐습니다. 640×400 HTML 카드 캡처를 넣자 프리필 14.32초와 8.59 tok/s 디코드를 합쳐 215.71초 만에 1,729토큰 5,558B SVG를 생성했고 카드 안 글자 24개를 모두 정확히 OCR했습니다. 반면 차트 막대 6단계가 2단계로 평탄화되고 KPI 글자가 별도 그룹으로 분리되는 오차도 확인됐습니다.
- HTML 화면을 SVG로 바꿔 꼭짓점을 잡고 크기를 조절하거나 드래그해 옮기는 프로토타입을 직접 구현해 Playwright Chromium에서 검증한 결과, UI 편집에는 AI 벡터화보다 약 3ms가 걸리는 DOM→네이티브 SVG 변환이 적합했습니다. 다만 Flexbox 재배치, 텍스트 자동 줄바꿈, HTML 역반영 한계가 분명하므로 UI 뼈대는 DOM→SVG가 맡고 원본 없는 일러스트와 차트만 Unlimited-SVG가 맡는 하이브리드 구성이 실용적입니다.

2026년 12월 1일 바이두 ERNIE 멀티모달 팀이 공개한 **Unlimited-SVG**는 공개 닷새 만에 GitHub 스타 3,021개, Hugging Face 추천 2,213개와 다운로드 24,016회를 기록했습니다. Potrace나 VTracer 같은 기존 비트맵 트레이서처럼 색 덩어리 `<path>` 수천 개를 만드는 대신, `<defs>` 그라디언트와 `<g id="sky">` 같은 의미 계층을 갖춘 SVG 코드를 0.5B 활성 파라미터 모델로 직접 작성합니다.

이 모델과 함께 웹의 HTML 화면도 SVG로 변환한 뒤 Figma처럼 개별 요소의 꼭짓점을 잡아 너비와 높이를 조정하거나 각 요소를 드래그해 실시간으로 위치를 옮길 수 있는지 검증했습니다. 가능하다면 HTML로 만든 대시보드, 리포트, 프레젠테이션 카드를 곧바로 벡터 캔버스에 올려 미세하게 다듬을 수 있기 때문입니다.

두 가지 질문을 모두 동일한 24GB Apple M4 Pro 환경에서 직접 실행해 확인했습니다. 먼저 `baidu/Unlimited-SVG`의 저장소와 모델 가중치, 커스텀 Python 코드를 분석해 공식 스크립트가 Mac에서 실패하는 원인을 찾고 MPS 패치로 실제 추론을 마쳤습니다. 이어서 동일한 640×400 HTML/CSS 대시보드 카드를 **1) `<foreignObject>` 래핑, 2) DOM→네이티브 SVG 변환, 3) Unlimited-SVG 로컬 추론** 세 경로로 변환하고, 직접 만든 실시간 SVG 편집기에서 Playwright 마우스 드래그와 꼭짓점 리사이즈를 실행해 좌푯값과 DOM 변화를 측정했습니다.

## baidu/Unlimited-SVG의 구조와 지원 범위

MIT 라이선스인 `baidu/Unlimited-SVG` GitHub 저장소는 단출합니다. 커밋 `7dca319` 기준 `README.md`, `LICENSE`, 71줄 `infer_hf.py`, 49줄 `infer_vllm.py`, 로고와 데모 GIF만 들어 있습니다. 실제 모델 구조와 추론 코드인 1,037줄 `modeling_unlimitedsvg.py`, 1,057줄 `deepencoder.py`, `modeling_deepseekv2.py`, `config.json`은 리비전 `b639846`인 Hugging Face 저장소 `baidu/Unlimited-SVG`에 `trust_remote_code=True` 방식으로 올라가 있습니다. 단일 가중치 파일 `model-00001-of-000001.safetensors` 크기는 BF16 기준 약 3.34B 파라미터인 **6,672,547,088바이트, 6.67 GB**입니다.

먼저 짚어야 할 점은 **Unlimited-SVG가 Text-to-SVG나 SVG 부분 수정 모델이 아닌 Image-to-SVG 전용 모델**이라는 사실입니다. 공식 `infer_hf.py`와 `infer_vllm.py`, Hugging Face Space인 `akhaliq/Unlimited-SVG-ZeroGPU` 모두 프롬프트가 `<image> SVG:`로 고정돼 있고 모델 카드의 `pipeline_tag`도 `image-text-to-text`입니다. 텍스트 설명만으로 SVG를 생성하거나 기존 SVG 코드를 넣어 특정 버튼 위치만 고치는 프롬프트 경로는 공식 코드에 없습니다.

*[그림] config.json과 modeling\_unlimitedsvg.py, deepencoder.py를 읽어 정리한 추론 파이프라인과 Apple Silicon 실행 제약입니다.*

### DeepEncoder 압축과 0.5B 활성 MoE 디코딩 구조

복잡한 이미지를 SVG 코드로 옮기면 출력 길이가 10,000토큰을 쉽게 넘습니다. 일반 대형 VLM은 입력 이미지 자체에 수천 토큰을 쓰고 디코딩 토큰마다 전체 파라미터를 연산해 속도와 메모리 비용이 크게 늘어납니다. Unlimited-SVG는 DeepSeek-OCR의 두 가지 구조를 가져와 양쪽 부담을 줄였습니다.

- **DeepEncoder 입력 압축:** `flatten_alpha`로 투명 채널을 흰 배경에 합성한 뒤 긴 변을 2048px로 맞추고 `crop_mode=False` 설정으로 회색 `(127, 127, 127)` 2048×2048 캔버스 중앙에 패딩합니다. 내부에서 12층 패치 16 구조로 128×128 총 16,384토큰을 만드는 SAM ViT-B가 4배 다운샘플을 거쳐 32×32인 **1,024개 공간 토큰**으로 줄이고, 24층 CLIP-L-14 특징과 결합해 2048에서 1280으로 차원을 줄이는 선형 프로젝터를 통과시킵니다. `modeling_unlimitedsvg.py:866-869`를 확인하면 행마다 `image_newline` 32개와 `view_seperator` 1개가 추가돼 실제 입력 시퀀스에는 **1,057개 시각 슬롯**이 들어갑니다.
- **DeepSeek-V2 MoE 희소 디코딩:** 언어 디코더는 `hidden_size=1280`, 어텐션 헤드 10개, `max_position_embeddings=32768`인 12층 구조입니다. 첫 1층만 Dense이고 나머지 11층은 **라우팅 전문가 64개와 공유 전문가 2개 중 토큰당 6개만 활성화하는 Top-6 MoE**입니다. 전체 파라미터는 3.34B지만 토큰당 실제 연산에 참여하는 파라미터는 약 0.5B입니다. 공식 스크립트는 `max_new_tokens=30000`과 `do_sample=False` 및 `temperature=0` 그리디 디코딩으로 최대 3만 토큰까지 SVG를 생성합니다.

| 항목 | 실측 및 코드 확인 값 | 출처 |
| --- | --- | --- |
| 라이선스와 인기도 | MIT, 2026-12-06 기준 GitHub 스타 3,021 / 포크 232, HF 다운로드 24,016 | GitHub와 HF API |
| 지원 작업 | `<image> SVG:` 고정 Image-to-SVG 전용, Text-to-SVG 및 편집 미지원 | `infer_hf.py`, `infer_vllm.py` |
| 입력 해상도와 시각 토큰 | `crop_mode=False` 2048×2048 단일 패딩 → 32×32 1,024개 + NL 32 + sep 1 = 1,057 슬롯 | `modeling_unlimitedsvg.py:866` |
| 출력 좌표계와 최대 길이 | `viewBox="0 0 1024 1024"` 고정, 컨텍스트 32,768 / 생성 상한 30,000토큰 | `config.json`, `infer_hf.py:46` |
| 가중치 크기와 구조 | 단일 safetensors 6.67 GB, BF16 약 3.34B 중 토큰당 약 0.5B 활성 12L MoE 64+2 Top-6 | `model.safetensors.index.json` |
| 공식 요구 환경 | x86-64 Linux, NVIDIA BF16 GPU, Transformers 4.46.3 또는 vLLM 0.33.0 | `README.md:52-57` |

### 공식 출력 SVG 파싱 결과: 74.5%가 <path>이나 의미 계층과 그라디언트 보존

생성된 SVG가 실제 편집 가능한 계층을 갖추고 있는지 확인하기 위해 공식 갤러리의 출력 파일 `28b862fa92e58333cd00b64a.svg`를 내려받아 XML 파서와 `baidu/Unlimited-SVG` 토크나이저로 분석했습니다.

*[그림] 공식 MIT 갤러리 샘플을 ElementTree와 실제 모델 토크나이저로 분석한 결과입니다. 522줄 38.6 KB 코드가 14,629토큰에 달하며 #sky, #central-glass-tower, #left-buildings 같은 의미 계층 ID가 붙어 있습니다. 출처: baidu/Unlimited-SVG.*

522줄 38,590바이트, Unlimited-SVG 토크나이저 기준 **14,629토큰** 크기 SVG 안에 총 474개 요소가 들어 있었습니다. 요소 비중은 `<path>`가 353개로 74.5%를 차지하지만, 윤곽선 트레이서와 달리 `#sky`, `#glass`, `#tower`, `#road` 등 `<linearGradient>` 8개와 `#lamp`, `#blueGlow` 등 `<radialGradient>` 2개, `#smallWindows`와 `#towerWindows` 등 `<pattern>` 5개, `<use>` 23개, 그리고 `#background`, `#distant-skyline`, `#central-glass-tower`, `#left-buildings` 등 `<g>` 19개가 앞뒤 레이어 순서대로 묶여 있었습니다. 픽셀 색상을 단순 추적하는 대신 하늘, 먼 스카이라인, 중앙 유리 타워, 왼쪽 건물, 가로등과 차량 순서로 장면을 분해해 작성한 구조입니다.

## Apple M4 Pro 로컬 환경에서 MPS 패치로 추론 실행

공식 README는 x86-64 Linux와 NVIDIA BF16 GPU를 전제로 합니다. 통합 메모리 24 GB인 Apple M4 Pro에서 실행 가능 여부를 확인하기 위해 가중치 6.69 GB를 격리 캐시 폴더 `work/unlimited-svg/hf-cache`에 내려받아 공식 스크립트 원본과 MPS 패치 버전을 차례로 실행했습니다.

### 1단계: 공식 infer\_hf.py 원본 실행 시 .cuda() 오류 발생

README에 적힌 `torch==2.6.0`, `transformers==4.46.3`, `tokenizers==0.20.3` 버전 그대로 5.10초 만에 Python 3.12 가상환경을 구성하고 공식 `repos/Unlimited-SVG/infer_hf.py`를 실행했습니다. 모델 가중치는 20초 만에 적재됐으나 41번째 줄 `.eval().cuda()`에서 곧바로 중단됐습니다.

```
HF_HOME="$PWD/work/unlimited-svg/hf-cache" \
  work/unlimited-svg/.venv-svg/bin/python repos/Unlimited-SVG/infer_hf.py \
  work/unlimited-svg/proto/html-card-input.png
```

*[그림] 공식 infer\_hf.py를 macOS에서 원본 그대로 실행한 터미널 출력이며 홈 경로만 축약했습니다. .eval().cuda() 호출에서 바로 중단됩니다.*

원격 모델 코드인 `modeling_unlimitedsvg.py`와 `deepencoder.py`를 열어 보니 Apple Silicon MPS 실행을 막는 지점은 단순 `.cuda()` 한 줄이 아닌 네 곳이었습니다. GitHub PR #5와 이슈에도 같은 원인이 보고돼 있습니다.

1. **하드코딩된 `.cuda()`와 `autocast("cuda")`:** `infer_hf.py:41` 외에 `modeling_unlimitedsvg.py`의 505, 914, 917~919, 932, 935~937, 950, 960, 971번째 줄에 `.cuda()`가 고정돼 있습니다.
2. **SAM 2048×2048 전역 어텐션의 6.44 GB 바이어스 텐서:** `deepencoder.py`에서 `window_size == 0`인 SAM 전역 어텐션 블록 4개가 `128×128 = 16,384` 토큰 기준으로 `(1, 12, 16384, 16384)` 상대 위치 바이어스를 한 번에 할당하면 BF16에서만 6.44 GB를 점유해 MPS 메모리가 급증하거나 멈춥니다. 쿼리 축을 512개 단위 청크로 나누어 `scaled_dot_product_attention`을 호출하면 연산 결과는 동일하면서 피크 메모리가 32분의 1로 줄어듭니다.
3. **PyTorch 2.6 MPS의 `masked_scatter_` 손상과 `bicubic+antialias` 미지원:** `deepencoder.py`의 위치 임베딩 보간에는 `PYTORCH_ENABLE_MPS_FALLBACK=1` CPU 폴백이 필요하고, `modeling_unlimitedsvg.py:505`의 `masked_scatter_`는 MPS에서 시각 토큰 값을 손상시키므로 네이티브 불리언 인덱싱인 `inputs_embeds[idx, mask] = vision_tokens`로 교체해야 합니다.
4. **`autocast("mps")`로 인한 MoE 라우팅 오류:** `MoEGate`가 의도적으로 FP32로 계산하는 `F.linear`를 `autocast("mps", bfloat16)`가 강제로 BF16으로 낮추면 반복 출력 루프가 발생하므로, 모델을 BF16으로 올린 뒤 `autocast` 없이 `model.generate()`를 직접 호출해야 합니다.

### 2단계: MPS 런타임 패치 적용 후 HTML 대시보드 카드 추론 완료

네 가지 수정을 런타임 패치로 적용한 `work/unlimited-svg/proto/infer_mps.py` 스크립트에 1280×802 해상도로 캡처한 **640×400 HTML 대시보드 카드 PNG**를 입력했습니다. **첫 실행에서 XML 검증을 통과하는 완전한 SVG가 생성**됐습니다.

*실행 결과*

```
[tokenizer] {"official_sample_1": {"bytes": 38590, "tokens": 14629}, "native_initial": {"bytes": 8815, "tokens": 2741}}
[weights] file=model-00001-of-000001.safetensors metadata=None
[load] dtype_after_from_pretrained=torch.bfloat16 rss=6542 MB (6.6s)
[mps] moved to mps (torch.bfloat16) | patched_sam_global_blocks=4 | RSS 206 MB
[infer] input_size=1280x802 prompt_tokens=1060 (vision_slots=1057) max_new_tokens=6000
[progress] first token (vision+prefill): 14.32s | RSS 1514 MB
[progress] 250 tokens | 12.55 tok/s | elapsed 34.2s | RSS 3194 MB
[progress] 500 tokens | 11.98 tok/s | elapsed 56.1s | RSS 4822 MB
[progress] 1000 tokens | 10.33 tok/s | elapsed 111.1s | RSS 2171 MB
[progress] 1500 tokens | 8.94 tok/s | elapsed 182.0s | RSS 1384 MB
[DONE] generated_tokens=1729, prefill_sec=14.32, decode_sec=201.4,
       total_infer_sec=215.71, decode_tok_per_sec=8.59,
       complete_svg=true, valid_xml=true, svg_bytes=5558
```

추론 과정에서 세 가지 수치를 확인했습니다. 첫째, `safetensors` 파일에 `metadata=None` 상태라 폴백 경로로 읽었지만 macOS, PyTorch 2.6.0, Transformers 4.46.3 환경에서는 `torch.bfloat16` 그대로 6.6초, 6,542 MB RSS로 적재됐습니다. 다만 다른 OS에서 FP32로 2배 커지는 이슈 #20이 보고돼 있어 `.to(torch.bfloat16)`를 명시하는 편이 안전합니다. 둘째, 2048×2048 비전 인코딩과 1,060토큰 프리필은 14.32초에 끝났으나 eager 어텐션 기반 MPS 디코딩은 KV 캐시가 길어지면서 속도가 12.55에서 8.59 tok/s로 낮아져 1,729토큰 생성에 총 **215.71초, 3분 36초**가 걸렸습니다. 1만 토큰 규모 일러스트는 이 경로에서 20분 이상 걸리므로 빠른 처리가 필요하면 커뮤니티 MLX 포트나 CUDA 및 vLLM 서버를 써야 합니다.

## HTML 화면을 SVG로 변환해 실시간 편집하는 3가지 경로 비교

원래 확인하려던 질문인 **HTML 화면을 SVG로 변환한 뒤 꼭짓점을 잡아 너비와 높이를 바꾸거나 각 요소를 드래그해 옮기는 실시간 편집 가능 여부**를 검증했습니다.

HTML을 SVG로 옮기는 방식은 세 가지로 나뉘며, 선택한 경로에 따라 개별 요소 편집 가능 여부가 결정됩니다.

*[그림] 동일한 640×400 대시보드 카드를 세 경로로 변환해 비교한 구조표입니다. 외형 복제보다 SVG 안에 편집 가능한 개별 요소 노드가 남는지가 핵심 차이입니다.*

### 실험 기준선: 640×400 Flexbox 대시보드 카드

실무 웹 화면에서 자주 쓰이는 요소를 모은 640×400px 대시보드 카드 `work/unlimited-svg/proto/editor.html`을 기준선으로 작성했습니다. 상단 인라인 SVG 아이콘과 제목, `Healthy · 99.98%`와 `v2.4` 알약 배지 2개, `42 ms`와 `12.4k/s` 및 `0.02%`를 담은 Flexbox 3열 KPI 카드, 36, 48, 42, 62, 54, 30px로 높이가 다른 막대 6개 차트, 하단 구분선과 `Inspect Trace`, `Export Report` 버튼 2개로 구성했습니다.

*[그림] 실험 기준선인 640×400 Flexbox HTML 카드입니다. 상단 탭으로 세 가지 SVG 변환 경로를 바로 전환하며 비교하도록 구성했습니다.*

### 경로 1: <foreignObject> 래핑은 외형만 복제되고 개별 편집 불가

가장 간단한 방법은 HTML DOM과 `<style>`을 그대로 `<svg><foreignObject>...</foreignObject></svg>`로 감싸는 것입니다. 1ms 미만에 Flexbox, 그림자, 웹폰트가 그대로 재현되지만 SVG DOM을 열어 보면 **내부에 단일 `<foreignObject>` 노드 하나만 존재**합니다.

*[그림] 경로 1인 <foreignObject> 결과입니다. 왼쪽 레이어 목록에 foreignObject-root 하나만 잡혀 카드나 막대를 개별 선택해 옮길 수 없습니다.*

외부 호환성 제약도 따릅니다. `<foreignObject>`가 들어간 SVG를 `<img src="card.svg">`로 참조하거나 Figma, Illustrator로 불러오면 외부 폰트와 CORS 차단 정책이나 파서 미지원 때문에 빈 화면이 나오거나 레이아웃이 깨집니다. 정적 스냅샷 저장 외에 **벡터 요소 단위 편집 용도로는 쓸 수 없습니다.**

### 경로 2 DOM 변환과 경로 3 Unlimited-SVG 출력의 정밀도 비교

동일한 HTML 카드를 **브라우저 DOM에서 `getComputedStyle()`, `getBoundingClientRect()`, `Range.getClientRects()`로 직접 `<g>`, `<rect>`, `<text>`, `<path>`를 생성하는 경로 2**와 **PNG 캡처를 M4 Pro의 `baidu/Unlimited-SVG`에 넣은 경로 3**으로 각각 렌더링해 대조했습니다.

*[그림] 왼쪽부터 원본 HTML, 3ms 소요 8,815B DOM→네이티브 SVG, 215.71초 소요 5,558B Unlimited-SVG 로컬 MPS 출력을 같은 비율로 나란히 배치한 화면입니다.*

비교 결과 `Unlimited-SVG`의 OCR 복원력과 UI 수치 변환 시 발생하는 한계가 분명하게 갈렸습니다.

- **강점, 카드 텍스트 24/24 OCR 정확도:** Unlimited-SVG는 이미지 픽셀만 보고 카드 안 글자 24개를 **오타 0건으로 모두 `<text data-ocr="...">`로 복원**했습니다. `Seoul Edge · Production Cluster`, `Healthy · 99.98%`, `-8.4% vs 7d`, `Updated 2026-12-06 14:40 KST`까지 모두 편집 가능한 SVG 텍스트로 남았고 전체 크기도 68줄 5,558B로 8,815B인 DOM 변환본보다 작았습니다.
- **한계 1, 차트 막대 높이 평탄화:** 원래 막대 6개 높이는 `36·48·42·62·54·30px` 6단계였는데 `ai-output.svg:43-48`을 확인해 보니 **막대 상단 Y좌표가 Tue, Thu, Fri는 `571`, Mon, Wed, Sat는 `590`인 두 단계로 평탄화**됐습니다. 최고치인 62px 목요일 막대와 화요일, 금요일 막대가 같은 높이로 바뀐 것입니다.
- **한계 2, 배경과 글자 그룹 분리 및 버튼 밀림:** Unlimited-SVG는 KPI 카드 배경 `<rect>` 3개를 `#path-properties`에 모으고 내부 글자 9개는 가운데 정렬인 `text-anchor="middle"` 상태로 형제 그룹 `#property-labels`에 분리했습니다. 첫 번째 KPI 카드 상자만 드래그하면 글자는 제자리에 남습니다. 하단 파란색 `Export Report` 버튼도 `x="797" width="217"`로 생성돼 오른쪽 카드 경계인 `x=984` 밖으로 30px 벗어났습니다.
- **변환 속도와 원본 셀렉터 연결:** DOM→네이티브 SVG는 **약 3ms** 만에 0.1px 이내 오차로 `data-edit-id="kpi-latency"` 같은 1대1 매핑을 유지했으나, Unlimited-SVG는 **215.71초**가 걸렸고 `#path-properties`처럼 임의 생성된 ID를 써서 원본 HTML 셀렉터와 연결되지 않습니다.

| 비교 항목 | 경로 1: <foreignObject> | 경로 2: DOM → 네이티브 SVG | 경로 3: Unlimited-SVG (MPS) |
| --- | --- | --- | --- |
| 변환 및 생성 시간 | < 1 ms | ~3 ms | 215.71초, 프리필 14.32s + 8.59 tok/s |
| 출력 크기와 토큰 | HTML+CSS 전체 인라인 | 8,815 B (2,741 tok) | 5,558 B, 1,729 tok, 68줄 |
| SVG 노드 구성 | `<foreignObject>` 1개 | `<g>` 20, `<rect>` 16, `<text>` 24, `<path>` 1, `<circle>` 1, `<line>` 1 | `<g>` 9, `<rect>` 11, `<text>` 24, `<path>` 8 |
| 텍스트 복원 정확도 | 100%, HTML 그대로 유지 | 100%, 24/24 기준선 좌표 유지 | 100% OCR, 24/24 `data-ocr` 복원 및 정렬 근사 |
| 차트 막대 높이 정확도 | 100% | 0.1px 이내 일치, 6단계 유지 | 6단계가 2단계로 평탄화됨 |
| 개별 요소 드래그와 리사이즈 | 불가, 전체 래퍼만 존재 | 모든 카드, 막대, 배지, 버튼 즉시 가능 | 상위 `<g>` 단위만 가능하며 KPI 상자와 글자 분리 |
| 원본 HTML/CSS 역매핑 | 동일 DOM | `data-svg-id` 1대1 매핑, 절대 좌표 보정 | 불가, 임의 생성 ID |

## 실시간 드래그와 꼭짓점 리사이즈 프로토타입 실측

경로 2인 DOM→네이티브 SVG와 경로 3인 Unlimited-SVG 출력을 자체 구현한 브라우저 실시간 SVG 편집기 `work/unlimited-svg/proto/editor.html`에 올리고, 클릭과 드래그, 꼭짓점 조절 동작을 Playwright Chromium으로 측정했습니다.

*[그림] 실시간 SVG 편집기의 포인터 이벤트, viewBox 좌표 투영, DOM 갱신 순서와 꼭짓점 리사이즈 구현 방식 3가지 차이입니다.*

### 1) 요소 클릭 선택 시 8개 핸들과 실시간 좌표 표시

DOM→네이티브 SVG 모드에서 `kpi-latency` 카드를 클릭하면 `getBoundingClientRect()` 값을 SVG `viewBox` 좌표계로 환산해 별도 오버레이 `#overlay-svg`에 점선 선택 상자와 `nw, n, ne, e, se, s, sw, w` 8개 핸들, 실시간 치수 배지를 그립니다. 초기 좌표는 `x=25, y=78.5, w=188.7, h=94.9`였습니다.

*[그림] DOM→네이티브 SVG 변환 직후 kpi-latency를 클릭한 캡처입니다. 20개 <g>, 16개 <rect>, 24개 <text>가 분리돼 있고 오른쪽에 실시간 SVG DOM과 CSS 패치가 표시됩니다.*

### 2) 본체 마우스 드래그로 가로 36px, 세로 28px 실시간 이동

Playwright에서 `page.mouse.move → down → move(+36, +28, steps=12) → up` 순서로 마우스 드래그를 실행했습니다. 포인터 이동량이 `viewBox` 비율로 환산돼 `<g data-edit-id="kpi-latency">`에 `transform="translate(36, 28)"`이 반영됐고, 이동 후 실측 좌표는 가로 +36.0px, 세로 +28.0px이 더해진 `x=61.0, y=106.5`가 됐습니다.

*[그림] 마우스 드래그 이동 직후 화면입니다. 카드와 내부 글자 3줄이 함께 움직였으나 SVG는 Flexbox 자동 재배치 없이 DOM 순서대로 그려져 오른쪽 및 아래 형제 요소와 겹칩니다.*

이 과정에서 HTML과 SVG의 레이아웃 차이가 드러납니다. HTML Flexbox에서는 요소가 이동하면 형제 요소가 재배치되거나 `z-index`로 앞뒤 순서를 바꾸지만, **SVG는 DOM에 먼저 선언된 요소가 뒤에 깔리는 화가 알고리즘만 따르고 자동 레이아웃 흐름이 없습니다.** `kpi-latency`를 오른쪽 아래로 옮기자 뒤에 선언된 `kpi-throughput`과 `chart-panel` 아래로 겹쳤습니다. 편집기를 제품 수준으로 만들려면 선택 시 `svg.appendChild(el)`로 맨 앞으로 가져오거나 별도 레이어 순서 조정 기능을 넣어야 합니다.

### 3) 남동쪽 핸들 드래그: 글자 왜곡 없는 스마트 박스 리사이즈

남동쪽 `se` 꼭짓점 핸들을 마우스로 잡아 `(+74px, +34px)` 당겼습니다. 만약 카드 `<g>` 전체에 `transform="scale(1.39, 1.36)"`을 걸면 배경 상자뿐 아니라 안의 `42 ms` 글자까지 비율이 깨지고 `rx="12"` 둥근 모서리도 타원으로 변합니다. 반면 **스마트 박스 리사이즈 모드**는 그룹 안 배경인 `<rect data-box-bg="1">`의 `width`와 `height` 속성만 `188.7 → 262.7`, `94.9 → 128.9`로 직접 수정합니다.

*[그림] 스마트 박스 리사이즈로 kpi-latency를 188.7×94.9에서 262.7×128.9로 키운 캡처입니다. 배경 <rect>만 커져 글자 비율과 12px 둥근 모서리가 그대로 유지됩니다.*

### 4) 막대 높이 직접 수정과 단순 SVG Scale의 글자 왜곡 비교

같은 방식으로 목요일 차트 막대 `bar-thu`의 위쪽 변 `n` 핸들을 위로 `-22px` 끌어올리자 `y: 231.3 → 209.3`, `height: 54.5 → 76.5`로 막대 높이만 즉시 바뀌었습니다. 반대로 하단 `Export Report` 버튼인 `btn-export-cta`를 **SVG Scale 변환 모드**로 두고 왼쪽 `w` 핸들을 `-56px` 당기자 `scale(1.479, 1)`이 적용돼 `width: 116.9 → 172.9`로 넓어진 대신 내부 글자가 가로로 1.48배 늘어났습니다.

*[그림] 같은 꼭짓점 드래그에서 글자가 유지되는 bar-thu 스마트 박스 리사이즈와 글자가 1.48배 늘어난 btn-export-cta 단순 SVG scale() 변환의 비교 화면입니다.*

*실행 결과*

```
{
  "kpi_latency": {
    "before":       { "x": 25.0,  "y": 78.5,  "w": 188.7, "h": 94.9 },
    "after_move":   { "x": 61.0,  "y": 106.5, "w": 188.7, "h": 94.9 },
    "after_resize": { "x": 61.0,  "y": 106.5, "w": 262.7, "h": 128.9 }
  },
  "bar_thu": {
    "before":           { "x": 327.0, "y": 231.3, "w": 81.0, "h": 54.5 },
    "after_top_resize": { "x": 327.0, "y": 209.3, "w": 81.0, "h": 76.5 }
  },
  "btn_export_cta_scale": {
    "before":      { "x": 498.1, "y": 342.3, "w": 116.9, "h": 34.8 },
    "after_scale": { "x": 442.1, "y": 342.3, "w": 172.9, "h": 34.8 }
  },
  "native_svg_bytes_before": 8815,
  "native_svg_bytes_after": 9076,
  "console_errors": []
}
```

### 5) Unlimited-SVG 추론 결과를 편집기에 올렸을 때의 제어점 구조

Apple M4 Pro MPS로 생성한 Unlimited-SVG 출력 파일 `ai-output-cropped.svg`를 같은 편집기의 4번 탭에 올렸습니다. `#request-volume-chart` 그룹을 클릭해 1024 좌표계 기준 `Δx +38.3px, Δy -28.9px` 드래그 이동한 뒤 **Path 꼭짓점 표시**를 켜자, 차트 막대 6개가 `<rect>`가 아닌 `Q` 베지어 곡선이 섞인 `<path>`라 모서리마다 주황색 제어점이 8개씩 나타났습니다.

*[그림] M4 Pro에서 생성한 Unlimited-SVG 출력을 같은 편집기에 올린 캡처입니다. #request-volume-chart 드래그 이동은 동작하지만 막대가 <path> 베지어 곡선이라 모서리마다 제어점이 잡히고 원본 HTML CSS로 역반영할 수 없습니다.*

이 결과는 **바운딩 박스 리사이즈와 `<path>` 베지어 제어점 편집의 차이**를 보여 줍니다. UI 카드나 막대의 너비와 높이를 바꾸는 작업은 상자 8개 핸들로 충분하지만, Unlimited-SVG가 일러스트나 로고, 도면에서 생성하는 수백 개 `<path d="M... Q... C...">`의 모양을 다듬으려면 각 곡선의 앵커와 제어 핸들을 다루는 별도 벡터 펜 엔진이 필요합니다.

## 실측으로 확인한 장점, 한계, 보안 주의 사항

### 확인된 장점

- **Unlimited-SVG의 의미 계층 분리와 OCR 정확도:** 6.67 GB MIT 오픈소스 모델이 풍경 이미지에서는 `#sky`, `#central-glass-tower` 같은 의미 계층과 그라디언트를 구성하고, UI 화면에서는 글자 24개를 오타 없이 `<text data-ocr>`로 복원했습니다.
- **DOM→네이티브 SVG 변환과 실시간 편집 속도:** 외부 의존성 없는 브라우저 JS만으로 3ms 만에 HTML을 편집 가능한 `<g>/<rect>/<text>`로 바꾸고, 8개 핸들 리사이즈와 드래그 이동, 실시간 SVG 코드 내보내기가 콘솔 오류 0건으로 동작했습니다.
- **기존 변환 도구와의 역할 분담:** 직접 DOM 순회기를 작성하는 방식 외에 JSX와 CSS를 Yoga 레이아웃으로 계산해 글자를 글리프 `<path>`로 굽는 `satori`나 브라우저 `getComputedStyle` 변환기를 용도에 맞춰 선택할 수 있습니다.

### 구조적 한계와 주의점

- **텍스트 자동 줄바꿈과 Flexbox 및 Grid 부재:** SVG에는 CSS 레이아웃 엔진이 없습니다. 카드 너비를 줄여도 `<text>`가 다음 줄로 넘어가지 않아 상자 밖으로 나가며, 카드 하나를 키워도 옆 카드가 자동으로 밀려나지 않습니다.
- **반응형 HTML/CSS 역변환 한계:** SVG에서 드래그한 결과는 640×400 단일 뷰포트의 절대 좌표 변화인 `Δx, Δy, width, height`입니다. 이를 원래 Flexbox, Grid, 미디어쿼리 코드로 자동 역반영하면 반응형 레이아웃이 깨지기 쉽습니다.
- **복합 CSS 시각 효과 손실:** `backdrop-filter: blur()`, 다중 `box-shadow`, `conic-gradient`, `clip-path`, `mix-blend-mode`, 웹폰트 서브셋은 DOM→SVG 변환 시 `<filter>` 근사나 누락이 발생합니다.
- **Unlimited-SVG의 로컬 속도와 UI 수치 오차:** 공식 스크립트가 CUDA 전용이라 Mac에서는 패치가 필요하며 M4 Pro MPS 기준 1,729토큰 생성에 215.71초가 걸렸습니다. 차트 막대 높이 6단계가 2단계로 줄고 버튼이 오른쪽으로 30px 밀리는 오차 때문에 정밀 수치 UI에는 바로 쓰기 어렵습니다.

> **주의: 설치와 보안 확인 사항**
>
> `baidu/Unlimited-SVG`는 Hugging Face에서 `trust_remote_code=True`로 원격 Python 코드인 `modeling_unlimitedsvg.py`, `deepencoder.py`, `modeling_deepseekv2.py`를 내려받아 실행하며, 단일 가중치 6.67 GB가 기본 `~/.cache/huggingface/hub`에 저장됩니다. 업무 장비에서는 리비전 커밋 `b639846`을 고정하고 `HF_HOME`을 프로젝트 내부 격리 폴더로 지정해야 합니다. 공식 온라인 데모나 Hugging Face Space에 내부 화면 캡처를 올리면 이미지가 외부 서버로 전송되므로 비공개 UI는 로컬 추론이나 브라우저 로컬 DOM→SVG 변환으로만 처리해야 합니다.

## 실무 활용 시나리오와 하이브리드 구성

두 방식은 대체 관계가 아니라 역할이 다릅니다. **HTML UI 전체를 AI 모델로 벡터화하면 느리고 수치 오차가 생기지만, UI 뼈대는 DOM→네이티브 SVG 변환이 맡고 원본이 없는 일러스트나 차트, 레거시 이미지만 Unlimited-SVG가 맡아 같은 SVG 편집 캔버스에 합치면** 각 방식의 장점을 살릴 수 있습니다.

*[그림] 실험 결과를 바탕으로 정리한 하이브리드 워크플로와 상황별 선택 기준입니다.*

### 1) 대시보드와 리포트 카드를 Figma 및 슬라이드용 벡터로 추출할 때 (직접 확인)

프런트엔드에 구현된 HTML 카드, 표, KPI 위젯을 발표 자료나 디자인 시안으로 옮길 때 경로 2인 DOM→네이티브 SVG로 3ms 만에 추출하고 막대 높이, 배지 위치, 여백을 편집기에서 드래그로 조정한 뒤 `.svg`로 복사하면 Figma에서 레이어 단위로 바로 편집됩니다.

### 2) 원본 벡터가 없는 다이어그램, 일러스트, CAD 도면을 복원할 때 (일부 확인)

문서 속 PNG 다이어그램이나 예전 삽화처럼 HTML 소스도 원본 Figma 파일도 없는 이미지가 `baidu/Unlimited-SVG`의 적합한 대상입니다. 474요소와 `#sky`, `#tower` 계층을 확인한 공식 풍경 샘플과 24/24 OCR을 기록한 대시보드 카드 실험처럼 그라디언트와 텍스트가 살아 있는 의미 계층 SVG를 뽑아 불필요한 `<g>`만 정리해 쓸 수 있습니다.

### 3) 레거시 웹 화면 리디자인 시안 구성 (아이디어)

오래된 내부 웹 화면을 개편할 때 버튼과 카드 프레임은 브라우저에서 DOM→SVG로 정확히 추출하고, 화면 안의 캔버스 차트나 배너 이미지 영역만 잘라 Unlimited-SVG로 벡터화해 한 캔버스에서 조합하는 파이프라인을 구성할 수 있습니다.

### 4) 권장하지 않는 용도: 프로덕션 반응형 웹 코드 양방향 편집

실제 서비스 중인 React나 CSS 코드를 고치는 작업에 HTML→SVG→편집→HTML 역변환을 쓰는 것은 비효율적입니다. SVG로 바꾸는 순간 Flexbox, Grid, 텍스트 줄바꿈, 미디어쿼리가 사라지므로 실제 코드 수정은 브라우저 개발자 도구나 라이브 DOM 편집기에서 CSS 토큰과 클래스를 직접 수정하는 편이 정확합니다.

## 결론: UI 구조는 DOM 변환으로, 비정형 이미지는 Unlimited-SVG로 분담

`baidu/Unlimited-SVG`는 비트맵 이미지를 계층화된 SVG 코드로 변환하는 작업을 전체 3.34B, 활성 0.5B 규모 MIT 오픈소스 모델로 구현했습니다. 공식 스크립트는 CUDA 전용이지만 네 가지 MPS 패치를 적용하면 24GB Apple Silicon Mac에서도 6.67 GB 가중치 추론을 끝까지 실행할 수 있음을 확인했습니다.

HTML 화면을 SVG로 만들어 꼭짓점을 잡고 드래그로 실시간 편집하는 구성 역시 가능합니다. **단 HTML 소스가 있는 UI는 AI 모델 대신 브라우저 DOM→네이티브 SVG 변환과 스마트 박스 리사이즈 엔진을 써야 3ms 만에 0.1px 정밀도로 편집되며, 수정된 결과는 벡터 내보내기나 디자인 치수 참고용으로 쓰고 반응형 CSS 자동 역변환은 분리하는 편이 맞습니다.** 원본이 없는 이미지와 일러스트만 Unlimited-SVG에 맡겨 한 캔버스에서 합치는 구성이 가장 실용적입니다.

```
# 1. Unlimited-SVG 저장소 확인 (NVIDIA BF16 Linux 기준)
git clone https://github.com/baidu/Unlimited-SVG.git
cd Unlimited-SVG
uv venv .venv-svg-hf --python 3.12
uv pip install --python .venv-svg-hf/bin/python \
  torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 \
  safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 \
  easydict==1.14 accelerate==1.16.0 requests==2.34.2 huggingface_hub==0.36.0
CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python infer_hf.py input.png

# 2. Apple Silicon Mac이라면 공식 PR #5 계열 MPS 패치(청크 SAM 어텐션·불리언 마스킹·
#    PYTORCH_ENABLE_MPS_FALLBACK=1·autocast 제거)나 커뮤니티 MLX 포트를 사용하세요.
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 27.2.1 arm64, Apple M4 Pro, 통합 메모리 24 GB, Node v24.16.0, uv 기반 Python 3.12.13, Chromium 153.0.8010.12 기반 Playwright 1.63.0 |
| 설치와 가중치 다운로드 | Python 의존성 32개 설치 5.10초, 격리 캐시 `HF_HOME=work/unlimited-svg/hf-cache` 기준 HF 가중치 6.69 GB 다운로드 126.8초 |
| 모델, 라이선스, 스타 | `baidu/Unlimited-SVG` 커밋 `7dca319` 및 HF `b639846`, MIT 라이선스, 2026-12-06 기준 GitHub 스타 3,021개 / 포크 232개, HF 추천 2,213개 / 다운로드 24,016회 |
| 로컬 MPS 추론 실측 | 1280×802 PNG 입력 후 시각 슬롯 1,057개와 프롬프트 1,060토큰인 2048² 패딩을 거쳐 XML 정상 1,729토큰 5,558B 생성 / 프리필 14.32초 + 8.59 tok/s 디코드 201.4초 = 총 215.71초 / 적재 직후 RSS 6,542 MB |
| 프로토타입 실측 | `work/unlimited-svg/proto/editor.html` 기준 <g> 20개, <rect> 16개, <text> 24개로 구성된 2,741토큰 8,815B DOM→SVG 변환 / `kpi-latency` 드래그 +36, +28 및 SE 리사이즈 +74, +34 / `bar-thu` N 리사이즈 -22 / `btn-export-cta` Scale -56 / 콘솔 오류 0건 |
| 클론 위치와 크기 | gitignore 대상 11 MB `repos/Unlimited-SVG` 및 6.69 GB `work/unlimited-svg/hf-cache` |
| 폴더 밖에 남은 것 | 없음. 가상환경과 Hugging Face 캐시를 모두 프로젝트 안 `work/unlimited-svg/`에 격리했으며 Playwright Chromium 1243은 기존 `~/Library/Caches/ms-playwright` 재사용 |
| 이미지 출처 | 그림 2의 원본 사진과 공식 SVG 렌더링은 MIT 라이선스 `baidu/Unlimited-SVG` 공식 갤러리 샘플이며, 나머지 13장은 직접 제작한 도표와 로컬 프로토타입 및 터미널 캡처입니다. |

```
git clone --depth 1 https://github.com/baidu/Unlimited-SVG.git repos/Unlimited-SVG
uv venv work/unlimited-svg/.venv-svg --python 3.12
uv pip install --python work/unlimited-svg/.venv-svg/bin/python \
  torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 \
  safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 \
  easydict==1.14 accelerate==1.16.0 requests==2.34.2 huggingface_hub==0.36.0
HF_HOME="$PWD/work/unlimited-svg/hf-cache" work/unlimited-svg/.venv-svg/bin/python \
  repos/Unlimited-SVG/infer_hf.py work/unlimited-svg/proto/html-card-input.png   # -> AssertionError (CUDA)
HF_HOME="$PWD/work/unlimited-svg/hf-cache" work/unlimited-svg/.venv-svg/bin/python \
  work/unlimited-svg/proto/infer_mps.py work/unlimited-svg/proto/html-card-input.png \
  work/unlimited-svg/proto/ai-out 6000                                          # -> 1,729 tok, 215.71s, 5,558 B
uv run --quiet --with playwright==1.63.0 python work/unlimited-svg/proto/run_proto_test.py
uv run --quiet --with playwright==1.63.0 python work/unlimited-svg/proto/capture_ai_compare.py
```
