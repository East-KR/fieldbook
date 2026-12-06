---
name: 2026-12-06-unlimited-svg
description: "원문 글: Unlimited-SVG, HTML도 SVG로 실시간 편집할 수 있을까. 바이두의 MIT 오픈소스 Image-to-SVG 모델 Unlimited-SVG를 Apple Silicon에서 직접 돌려 분석하고, HTML을 SVG로 바꿔 꼭지점 리사이즈와 드래그 이동을 실시간으로 다루는 프로토타입까지 검증했어요."
metadata:
  type: "article"
  title: "Unlimited-SVG, HTML도 SVG로 실시간 편집할 수 있을까"
  date: "2026-12-06"
  repo: "baidu/Unlimited-SVG"
  tags: ["AI×FE", "다이어그램", "로컬 LLM", "SVG", "HTML"]
  reading_minutes: 22
  byline: "github.com/baidu/Unlimited-SVG huggingface.co/baidu/Unlimited-SVG 읽는 데 22분 commit 7dca319 · HF b639846 (2026-12-01)"
  human_page: "../../site/2026-12-06-unlimited-svg.html"
---

# Unlimited-SVG, HTML도 SVG로 실시간 편집할 수 있을까

바이두의 MIT 오픈소스 Image-to-SVG 모델 Unlimited-SVG를 Apple Silicon에서 직접 돌려 분석하고, HTML을 SVG로 바꿔 꼭지점 리사이즈와 드래그 이동을 실시간으로 다루는 프로토타입까지 검증했어요.

## 요약

바이두의 MIT 오픈소스 Image-to-SVG 모델 baidu/Unlimited-SVG를 Apple M4 Pro에서 직접 돌려 해부하고, 'HTML도 SVG로 바꿔 꼭지점 리사이즈와 드래그 이동을 실시간으로 할 수 있을까?'라는 아이디어를 프로토타입으로 검증했어요. UI 편집의 정답은 AI 벡터화가 아니라 3ms짜리 DOM→네이티브 SVG 변환이고, 원본 없는 일러스트·차트만 Unlimited-SVG에 맡겨 합치는 하이브리드 구성이 가장 현실적이에요.

**판정: 목적에 따라 나눠 써요** 원본 벡터가 없는 사진·일러스트·도표를 의미 계층 SVG로 되살릴 때는 Unlimited-SVG(MIT, 6.67GB, 0.5B 활성 MoE)가 탁월해요. 반대로 HTML 소스가 있는 UI를 꼭지점 리사이즈·드래그로 실시간 편집하려면 3ms에 0.1px 정밀도를 내는 브라우저 DOM→네이티브 SVG 변환이 훨씬 정확해요.

### HTML을 SVG로 옮기는 세 가지 경로

1. **경로 1: <foreignObject> 래핑**: 1ms 미만, 시각 재현 100%. 하지만 SVG 안에 단일 래퍼 노드 1개만 남아 개별 요소 이동·리사이즈가 불가능해요.
2. **경로 2: DOM → 네이티브 SVG**: 약 3ms. getComputedStyle과 좌표로 <g>·<rect>·<text>·<path>를 1:1 생성해 드래그·꼭지점 리사이즈가 즉시 동작해요.
3. **경로 3: PNG → Unlimited-SVG**: M4 Pro 로컬 MPS 실측 215.71초(1,729토큰). 글자 24개 OCR은 100% 맞췄지만 차트 막대 평탄화와 그룹 분리가 생겨요.
4. **현실적 결합: 하이브리드 캔버스**: UI 뼈대는 DOM→SVG가, 원본 없는 삽화·도면만 Unlimited-SVG가 맡아 한 SVG 편집기에서 조합하는 전략이 깔끔해요.

### baidu/Unlimited-SVG: 0.5B 활성 MoE로 의미 계층 SVG를 짜는 모델

2026년 12월 1일 바이두가 MIT 라이선스로 공개한 Unlimited-SVG는 DeepSeek-OCR 기반의 Image-to-SVG 전용 모델이에요. Text-to-SVG나 SVG 부분 편집 프롬프트는 없고, 항상 `<image> SVG:` 프롬프트로 2048×2048 패딩 이미지를 받아 `viewBox="0 0 1024 1024"` SVG를 생성해요.

DeepEncoder(SAM ViT-B 12층 + CLIP-L-14 24층)가 2048² 이미지를 1,024개 공간 토큰(+줄바꿈 32+구분자 1 = 1,057 슬롯)으로 압축하고, 12층 DeepSeek-V2 MoE(전체 3.34B, 64+2 전문가 중 Top-6 활성 ~0.5B)가 최대 30,000토큰까지 디코딩해요. 공식 갤러리 샘플 1건을 실제 파싱해 보니 38.6KB(14,629토큰) 안에 `<path>`가 74.5%(353개)였지만 `#sky`, `#central-glass-tower`, `#left-buildings` 같은 의미 계층과 `<linearGradient>` 8개가 살아 있었어요.

*[그림] config.json과 modeling\_unlimitedsvg.py 코드에서 확인한 5단계 추론 파이프라인과 macOS MPS 4대 장벽이에요 (직접 그린 그림).*

*[그림] 공식 갤러리 샘플(MIT)을 파싱한 결과예요. 474노드·14,629토큰에 의미론적 ID와 그라디언트가 살아 있어요 (출처: baidu/Unlimited-SVG + 자체 파싱).*

공식 스크립트는 NVIDIA BF16 Linux 전용이라 Apple M4 Pro에서 `infer_hf.py`를 그대로 돌리면 41번째 줄 `.eval().cuda()`에서 곧바로 `AssertionError`가 떠요.

### Apple M4 Pro(24GB)에서 MPS 패치로 실제 추론까지 완주했어요

원격 코드(`modeling_unlimitedsvg.py`·`deepencoder.py`)를 뜯어 보니 Mac 실행을 막는 원인이 네 가지였어요. 하드코딩 `.cuda()` 10곳, 2048² SAM 전역 어텐션의 6.44GB 상대 위치 바이어스 텐서, PyTorch 2.6 MPS의 `masked_scatter_` 손상·`bicubic+antialias` 미지원, 그리고 `autocast("mps")`가 `MoEGate`의 FP32 라우팅을 망가뜨리는 문제예요.

쿼리 512 청크 분할과 불리언 인덱싱, `PYTORCH_ENABLE_MPS_FALLBACK=1`, `autocast` 제거를 런타임 패치로 얹어 직접 만든 640×400 HTML 대시보드 카드 PNG(1280×802)를 입력했어요. 모델은 6.6초 만에 BF16(RSS 6,542MB)으로 올라왔고, 프리필 14.32초 + 디코드 201.4초(8.59 tok/s) = 총 215.71초 만에 XML 검증을 통과하는 5,558B(1,729토큰) 완전한 SVG를 뽑았어요.

*[그림] 공식 infer\_hf.py를 Mac에서 원본 그대로 실행했을 때의 실제 CUDA 에러 터미널 출력이에요 (직접 실행).*

*[그림] 같은 640×400 HTML 카드를 원본·DOM→네이티브 SVG(3ms)·Unlimited-SVG 로컬 MPS(215.71초)로 나란히 비교한 화면이에요 (직접 실행·캡처).*

- 215.71 초: M4 Pro MPS 추론(1,729토큰, 8.59 tok/s)
- 24 / 24 건: Unlimited-SVG 카드 텍스트 OCR 적중률
- ~3 ms: 브라우저 DOM → 네이티브 SVG 변환 시간
- 6.67 GB: 단일 BF16 safetensors 가중치 크기

Unlimited-SVG는 카드 글자 24개를 오타 0개로 `data-ocr` 텍스트로 살렸지만, 차트 막대 6단계 높이가 2단계로 평탄화되고 KPI 글자가 배경 박스와 별도 그룹으로 분리됐으며 우측 버튼이 30px 튀어나왔어요.

### HTML → SVG 3가지 경로: 왜 DOM→네이티브 변환이 편집의 정답인가

같은 640×400 Flexbox 카드를 세 경로로 변환해 비교했어요. 경로 1(`<foreignObject>`)은 1ms 미만으로 화면을 100% 복제하지만 SVG 레이어 안에 단 하나의 `<foreignObject>`만 남아 카드나 막대를 개별 선택·드래그할 수 없고 `<img>`나 디자인 툴에서 보안·폰트 제약으로 깨져요.

반면 경로 2(브라우저 `getComputedStyle` + `getBoundingClientRect` + `Range.getClientRects`로 직접 `<g>`·`<rect>`·`<text>`·`<path>` 생성)는 약 3ms 만에 카드·배지·막대·버튼을 20개 `<g>`·16개 `<rect>`·24개 `<text>`(8,815B, 2,741토큰)로 깔끔하게 분리해 줬어요.

*[그림] HTML을 SVG로 바꾸는 3가지 경로의 시각 재현·개별 편집·속도 트레이드오프 비교표예요 (직접 그린 그림).*

*[그림] <foreignObject> 래핑 모드예요. 640×400 전체 외곽 박스 하나만 잡혀 내부 요소를 따로 편집할 수 없어요 (직접 캡처).*

HTML 소스가 이미 브라우저에 있는 UI라면 픽셀로 찍어 AI에 다시 묻는 대신 DOM의 계산된 스타일을 직접 SVG 프리미티브로 옮기는 편이 7만 배 빠르고 좌표도 0.1px 이내로 정확해요.

### 실시간 드래그·꼭지점 리사이즈 프로토타입 Playwright 실측

직접 만든 실시간 SVG 편집기(`editor.html`)에서 Playwright Chromium으로 실제 마우스 클릭·드래그·핸들 리사이즈를 실행해 전후 좌표와 DOM 변화를 기록했어요. `kpi-latency` 카드를 선택하면 8개 꼭지점/변 핸들이 뜨고, 본체를 `(+36px, +28px)` 드래그하면 `transform="translate(36, 28)"`이 붙으며 좌표가 `25, 78.5 → 61, 106.5`로 실시간 갱신돼요.

남동쪽(`se`) 꼭지점을 `(+74px, +34px)` 끌어당길 때는 구현 방식에 따라 결과가 확 갈렸어요. 배경 `<rect>`의 `width/height`만 갱신하는 스마트 박스 리사이즈는 `188.7×94.9 → 262.7×128.9`로 커지면서도 글자 비율과 12px 둥근 모서리가 깨지지 않았고, `bar-thu` 막대 위쪽 핸들 `-22px` 조절도 깔끔했어요. 반면 `btn-export-cta`에 단순 `transform="scale(1.479, 1)"`을 쓰면 버튼 글자가 가로로 1.48배 찌그러졌어요.

*[그림] DOM→네이티브 SVG 변환 직후 kpi-latency를 선택해 8개 핸들과 실시간 SVG DOM이 뜬 화면이에요 (직접 캡처).*

*[그림] 드래그 이동(+36, +28) 뒤 남동쪽 핸들로 262.7×128.9까지 스마트 박스 리사이즈한 실캡처예요 (직접 캡처).*

이동 과정에서 SVG 고유의 한계도 확인했어요. Flexbox처럼 형제 카드가 밀려나지 않고 DOM 순서(화가 알고리즘)대로 겹치며, 카드 폭을 줄여도 `<text>`는 자동 줄바꿈(reflow)이 되지 않아요.

### 박스 리사이즈 vs Path 꼭지점, 그리고 현실적인 하이브리드 워크플로

M4 Pro에서 생성한 Unlimited-SVG 결과를 같은 편집기 4번 탭에 올려 `#request-volume-chart`를 드래그 이동(`Δx +38.3px, Δy -28.9px`)하고 Path 꼭지점 오버레이를 켜 봤어요. 차트 막대가 `<rect>`가 아니라 베지어 곡선 `<path>`라 모서리마다 주황 꼭지점이 8개씩 찍혔고, 원본 HTML 셀렉터가 없어 CSS 역반영은 불가능했어요.

결국 실무에서는 역할을 나눠야 해요. 대시보드·리포트 UI를 Figma나 슬라이드용 벡터로 꺼내 미세 편집할 때는 DOM→네이티브 SVG가, 원본 소스 없는 PNG 도표·일러스트·CAD 스케치를 벡터로 되살릴 때는 Unlimited-SVG가 맞아요. 두 출력을 한 SVG 캔버스에 합쳐 쓰는 하이브리드 파이프라인이 가장 실용적이에요.

*[그림] Unlimited-SVG 출력을 같은 편집기에 올려 드래그 이동과 막대 <path> 베지어 꼭지점(주황 점)을 확인한 화면이에요 (직접 캡처).*

*[그림] UI 구조 편집(DOM→SVG)과 비정형 그래픽 벡터화(Unlimited-SVG)를 결합한 하이브리드 워크플로예요 (직접 그린 그림).*

반대로 실제 프로덕션 반응형 웹 코드를 양방향으로 고치려는 목적이라면 SVG를 거치지 말고 라이브 DOM 위에서 CSS 토큰·클래스를 직접 수정하는 편이 맞아요.

### 직접 실험하고 정리한 장단점

**좋았던 점**

- Unlimited-SVG: 6.67GB MIT 모델로 풍경에서는 #sky·#tower 의미 계층과 그라디언트를, UI에서는 텍스트 24/24 100% `data-ocr` 복원을 확인했어요.
- Apple Silicon 실행 가능성: 공식 스크립트는 CUDA 전용이지만 4곳의 MPS 패치로 M4 Pro(24GB)에서 실제 추론을 끝까지 완주했어요.
- DOM→네이티브 SVG 편집기: 순수 브라우저 JS로 3ms 만에 편집 가능한 `<g>`·`<rect>`·`<text>`를 뽑아 Playwright 드래그·8핸들 리사이즈를 에러 0건으로 검증했어요.
- 스마트 박스 리사이즈: `<rect width/height>` 직접 갱신으로 글자 왜곡 없이 카드·막대 크기를 실시간 조작했어요.

**아쉬웠던 점**

- Unlimited-SVG 공식 환경 제약: `infer_hf.py`·`modeling_unlimitedsvg.py` 10곳에 `.cuda()`가 박혀 있고 M4 Pro MPS 디코딩은 8.59 tok/s(1,729토큰에 215.71초)로 느려요.
- AI 벡터화의 수치·그룹 오차: 차트 막대 6단계 높이가 2단계로 뭉개지고 KPI 카드와 글자가 별도 그룹으로 분리되며 우측 버튼이 30px 밀렸어요.
- SVG 레이아웃의 본질적 한계: Flexbox/Grid 자동 재배치, 텍스트 줄바꿈(reflow), 복잡한 CSS 블러·그림자, 반응형 HTML 역변환은 지원되지 않아요.
- 단순 SVG Scale과 Path 편집 차이: `<g>`에 `scale()`을 쓰면 글자가 찌그러지고, `<path>` 곡선 수정에는 별도 베지어 제어점 엔진이 필요해요.

### 어디에 써먹을 수 있을까

- **HTML 대시보드·리포트 카드를 벡터로 뽑아 손으로 다듬을 때** [해 봤어요]: 경로 2(DOM→네이티브 SVG)로 3ms 만에 `<g>`·`<rect>`·`<text>`를 뽑고 스마트 박스 리사이즈와 드래그로 미세 조정한 뒤 Figma나 슬라이드에 바로 붙여 넣을 수 있어요.
- **원본 소스 없는 PNG 다이어그램·일러스트를 레이어 SVG로 바꿀 때** [해 봤어요]: baidu/Unlimited-SVG로 24/24 OCR 텍스트와 의미론적 `<g>`·`<linearGradient>`를 복원하는 동작을 M4 Pro MPS에서 직접 확인했어요. 대량 처리는 NVIDIA BF16 + vLLM을 권해요.
- **레거시 화면의 UI 프레임과 복잡한 내부 그래픽을 함께 리디자인할 때** [아이디어]: 버튼·카드 뼈대는 DOM→SVG로 0.1px 정밀도로 옮기고, 캔버스 차트·삽화 영역만 잘라 Unlimited-SVG로 벡터화해 한 SVG 편집기에 합치는 하이브리드 구성을 쓸 수 있어요.
- **실제 서비스 반응형 HTML/CSS 코드를 시각적으로 고칠 때** [일부만 해 봤어요]: SVG로 바꾸면 Flexbox·텍스트 줄바꿈·미디어쿼리가 끊겨 역반영이 어렵기 때문에 SVG 편집보다 라이브 DOM 위에서 CSS를 직접 고치는 편이 맞아요.

### 설치 전에 알아 둘 것

- [중간] `baidu/Unlimited-SVG`는 `trust_remote_code=True`로 Hugging Face의 커스텀 Python 코드 3종을 실행하고 단일 가중치 6.67GB를 캐시에 내려받아요. 리비전 커밋(`b639846`)을 고정하고 `HF_HOME`을 격리 폴더로 지정하세요.
- [중간] 공식 온라인 데모나 Hugging Face Space에 사내 UI 캡처를 올리면 이미지가 외부 서버로 전송돼요. 사내 화면은 로컬 추론이나 브라우저 로컬 DOM→SVG 변환만 쓰세요.
- [낮음] 공식 `infer_hf.py`는 Apple Silicon에서 `.cuda()` 에러로 즉시 멈추며, `safetensors` 메타데이터 누락으로 일부 환경에서 FP32 업캐스트(VRAM 2배)가 보고돼 `.to(torch.bfloat16)` 명시가 안전해요.

### 바로 시작하려면

MIT 라이선스 무료 오픈소스예요. Apple Silicon Mac에서는 PR #5 계열 MPS 패치나 커뮤니티 MLX 포트가 필요하고, HTML UI 실시간 편집은 브라우저 DOM→SVG 변환으로 바로 구현할 수 있어요.

```
git clone https://github.com/baidu/Unlimited-SVG.git
cd Unlimited-SVG && uv venv .venv-svg-hf --python 3.12
uv pip install --python .venv-svg-hf/bin/python torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 easydict==1.14 accelerate==1.16.0 requests==2.34.2 huggingface_hub==0.36.0
CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python infer_hf.py input.png
```

## 세 줄 요약

- baidu/Unlimited-SVG(MIT)는 DeepSeek-OCR 기반의 Image-to-SVG 전용 멀티모달 모델이에요. 2048×2048 이미지를 1,024개 시각 토큰(+줄바꿈 32+구분자 1 = 1,057 슬롯)으로 압축해 전체 3.34B 중 토큰당 ~0.5B 활성 MoE로 `<g>`·`<rect>`·`<text data-ocr>`·`<path>`·`<linearGradient>`가 살아 있는 구조화 SVG를 생성해요.
- 공식 `infer_hf.py`는 CUDA가 하드코딩돼 Mac에서 바로 에러가 나지만, 4곳의 MPS 패치를 적용하자 Apple M4 Pro(24GB)에서 실제 추론이 끝까지 돌았어요. 640×400 HTML 카드 캡처를 입력했더니 215.71초(프리필 14.32초 + 8.59 tok/s) 만에 5,558B(1,729토큰) 완전한 SVG를 뽑았고, 카드 안 글자 24개를 100% 정확하게 OCR해 냈어요. 다만 차트 막대 6단계가 2단계로 평탄화되고 KPI 글자가 별도 그룹으로 떨어지는 한계도 뚜렷했어요.
- "HTML을 SVG로 바꿔 꼭지점을 잡아 크기 조절하고 드래그해 옮기는 아이디어"를 직접 프로토타입으로 구현해 Playwright Chromium에서 검증해 보니, UI 편집의 정답은 AI 벡터화가 아니라 DOM → 네이티브 SVG 변환(약 3ms)이에요. 대신 Flexbox 재배치·텍스트 자동 줄바꿈·HTML 역반영 한계가 분명해, UI 뼈대는 DOM→SVG가 맡고 원본 없는 일러스트·차트만 Unlimited-SVG가 맡는 하이브리드 구성이 가장 현실적이에요.

2026년 12월 1일 바이두 ERNIE 멀티모달 팀이 공개한 **Unlimited-SVG**("Unlimited SVG Works: Trace On")는 닷새 만에 GitHub 스타 3,021개, Hugging Face 좋아요 2,213개와 다운로드 24,016회를 기록하며 빠르게 주목받았어요. 기존 비트맵 트레이서(Potrace·VTracer)처럼 색 덩어리 `<path>` 수천 개를 토해 내는 대신, 사람 디자이너가 짠 것처럼 `<defs>` 그라디언트와 `<g id="sky">` 같은 의미 계층이 살아 있는 SVG 코드를 0.5B 활성 파라미터 모델로 직접 작성한다는 점이 핵심이에요.

이 프로젝트를 보고 자연스럽게 한 가지 실무 아이디어가 떠올랐어요. **"그렇다면 웹의 HTML 화면도 SVG로 만들고, 피그마처럼 개별 요소의 꼭지점을 잡아 너비·높이를 고치거나 각 element를 드래그해서 위치를 실시간으로 옮길 수 있을까?"** 만약 된다면 HTML로 만든 대시보드·리포트·프레젠테이션 카드를 곧바로 벡터 캔버스에 올려 손으로 미세 조정할 수 있으니까요.

이번 글은 두 질문에 말로만 답하지 않고 **둘 다 같은 Apple M4 Pro(24GB) Mac에서 직접 실행하고 코드로 증명**해 봤어요. 먼저 `baidu/Unlimited-SVG`의 저장소·모델 가중치·커스텀 Python 코드를 해부해 공식 스크립트가 Mac에서 왜 깨지는지 확인하고, MPS 패치로 실제 추론까지 완주했어요. 그다음 똑같은 640×400 HTML/CSS 대시보드 카드를 **① `<foreignObject>` 래핑 ② DOM→네이티브 SVG 변환 ③ Unlimited-SVG 로컬 추론** 세 경로로 변환해, 직접 만든 실시간 SVG 편집기에서 Playwright 마우스 드래그와 꼭지점 리사이즈를 실행하며 좌푯값과 DOM 변화를 실측했어요.

## baidu/Unlimited-SVG는 어떤 모델인가

저장소(`baidu/Unlimited-SVG`, MIT 라이선스) 자체는 단출해요. 커밋 `7dca319` 기준으로 `README.md`, `LICENSE`, `infer_hf.py`(71줄), `infer_vllm.py`(49줄), 로고와 데모 GIF만 들어 있어요. 실제 모델 아키텍처와 추론 코드(`modeling_unlimitedsvg.py` 1,037줄, `deepencoder.py` 1,057줄, `modeling_deepseekv2.py`, `config.json`)는 Hugging Face 저장소(`baidu/Unlimited-SVG`, 리비전 `b639846`)에 `trust_remote_code=True` 형태로 올라가 있어요. 단일 가중치 파일 `model-00001-of-000001.safetensors` 크기는 **6,672,547,088바이트(6.67 GB, BF16 기준 약 3.34B 파라미터)**예요.

가장 먼저 바로잡아야 할 사실이 하나 있어요. **Unlimited-SVG는 Text-to-SVG나 SVG 부분 수정 모델이 아니라 Image-to-SVG 전용 모델**이에요. 공식 `infer_hf.py`와 `infer_vllm.py`, Hugging Face Space(`akhaliq/Unlimited-SVG-ZeroGPU`) 모두 프롬프트가 `<image> SVG:`로 고정돼 있고, 모델 카드의 `pipeline_tag`도 `image-text-to-text`예요. 즉 텍스트 설명만으로 SVG를 창작하거나 기존 SVG 코드를 넣어 "이 버튼만 오른쪽으로 옮겨 줘"라고 지시하는 경로는 공식 코드에 없어요.

*[그림] config.json과 modeling\_unlimitedsvg.py, deepencoder.py를 직접 읽어 정리한 추론 파이프라인과 Apple Silicon 실행 장벽이에요 (직접 그린 그림).*

### DeepEncoder와 0.5B 활성 MoE가 긴 SVG를 버티는 방식

복잡한 이미지를 SVG로 옮기면 출력 코드가 금세 10,000토큰을 넘어가요. 일반 대형 VLM은 입력 이미지 자체에도 수천 토큰을 쓰고, 디코딩 한 토큰마다 수십~수백억 파라미터를 전부 돌려야 해서 속도와 비용이 급격히 무거워져요. Unlimited-SVG는 DeepSeek-OCR의 두 축을 그대로 가져와 양쪽 병목을 줄였어요.

- **입력 압축(DeepEncoder)**: 투명 채널을 흰 배경에 합성(`flatten_alpha`)한 뒤 긴 변을 2048px로 맞추고 회색 `(127, 127, 127)` 2048×2048 캔버스 중앙에 패딩해요(`crop_mode=False`). 내부에서 SAM ViT-B(12층, 패치 16 → 128×128 = 16,384토큰)가 4배 다운샘플로 32×32 = **1,024개 공간 토큰**으로 압축하고, CLIP-L-14(24층) 특징과 합쳐 선형 프로젝터(2048 → 1280)를 통과시켜요. 코드(`modeling_unlimitedsvg.py:866-869`)를 직접 확인해 보면 여기에 행마다 `image_newline` 32개와 `view_seperator` 1개가 붙어 실제 입력 시퀀스에는 **1,057개 시각 슬롯**이 들어가요.
- **희소 디코딩(DeepSeek-V2 MoE)**: 언어 디코더는 12층(`hidden_size=1280`, 어텐션 헤드 10개, `max_position_embeddings=32768`)이고, 첫 1층만 Dense, 나머지 11층은 **라우팅 전문가 64개 + 공유 전문가 2개 중 토큰당 6개만 활성(Top-6)**하는 MoE 구조예요. 전체 파라미터는 3.34B지만 한 토큰을 생성할 때 실제 연산에 참여하는 파라미터는 약 0.5B에 그쳐요. 공식 스크립트는 `max_new_tokens=30000`, 기본 그리디 디코딩(`do_sample=False` / `temperature=0`)으로 최대 3만 토큰까지 SVG를 뽑아요.

| 항목 | 실측/코드 확인 값 | 출처 |
| --- | --- | --- |
| 라이선스 · 인기도 | MIT · GitHub ★ 3,021 / 포크 232 · HF 다운로드 24,016 (2026-12-06) | GitHub · HF API |
| 지원 태스크 | Image-to-SVG 전용 (`<image> SVG:` 고정, Text-to-SVG·편집 미지원) | `infer_hf.py`, `infer_vllm.py` |
| 입력 해상도 · 시각 토큰 | 2048×2048 단일 패딩(`crop_mode=False`) → 32×32(1,024) + NL 32 + sep 1 = 1,057 슬롯 | `modeling_unlimitedsvg.py:866` |
| 출력 좌표계 · 최대 길이 | `viewBox="0 0 1024 1024"` 고정, 컨텍스트 32,768 / 생성 상한 30,000토큰 | `config.json`, `infer_hf.py:46` |
| 가중치 크기 · 구조 | 6.67 GB (단일 safetensors, BF16 약 3.34B / 토큰당 ~0.5B 활성, 12L MoE 64+2 Top-6) | `model.safetensors.index.json` |
| 공식 요구 환경 | x86-64 Linux, NVIDIA BF16 GPU (Transformers 4.46.3 또는 vLLM 0.33.0) | `README.md:52-57` |

### 공식 출력 SVG를 뜯어보니: 74.5%는 <path>, 대신 의미 계층이 살아 있다

Unlimited-SVG가 만드는 SVG가 실무에서 정말 "편집 가능한" 구조인지 확인하려고, 공식 블로그 갤러리의 실제 출력 파일(`28b862fa92e58333cd00b64a.svg`)을 내려받아 XML 파서와 실제 `baidu/Unlimited-SVG` 토크나이저로 해부했어요.

*[그림] 공식 갤러리 샘플(MIT)을 ElementTree와 실제 모델 토크나이저로 분석한 결과예요. 38.6 KB(522줄)가 14,629토큰에 달하고, #sky·#central-glass-tower·#left-buildings 같은 의미 계층을 스스로 붙여요 (출처: baidu/Unlimited-SVG, MIT + 자체 파싱).*

결과가 꽤 인상적이었어요. 총 38,590바이트(522줄), Unlimited-SVG 토크나이저 기준 **14,629토큰**짜리 SVG 안에 총 474개 요소가 들어 있었어요. 비중으로 보면 `<path>`가 353개(74.5%)로 압도적이지만, 단순 윤곽선 트레이서와 달리 `<linearGradient>` 8개(`#sky`, `#glass`, `#tower`, `#road`), `<radialGradient>` 2개(`#lamp`, `#blueGlow`), `<pattern>` 5개(`#smallWindows`, `#towerWindows`), `<use>` 23개, `<g>` 19개(`#background`, `#distant-skyline`, `#central-glass-tower`, `#left-buildings`)가 앞뒤 레이어 순서대로 깔끔하게 묶여 있었어요. 즉 모델이 픽셀 색을 따라 그리는 게 아니라 "하늘 → 먼 스카이라인 → 중앙 유리 타워 → 왼쪽 건물 → 가로등과 차" 순서로 장면을 분해해 코드로 재구성해요.

## 로컬 Mac에서 Unlimited-SVG 직접 돌려 보기

공식 README는 x86-64 Linux와 NVIDIA BF16 GPU를 전제로 적혀 있어요. 하지만 로컬 개발자가 주로 쓰는 Apple Silicon Mac(Apple M4 Pro, 통합 메모리 24 GB)에서는 어디까지 검증할 수 있을까요? 먼저 가중치 6.69 GB를 격리 캐시 폴더(`work/unlimited-svg/hf-cache`)로 받아 공식 스크립트 그대로 한 번, MPS 패치를 얹어 한 번 직접 돌려 봤어요.

### 1단계: 공식 infer\_hf.py 원본 실행 → 즉시 CUDA 에러

README의 의존성 버전(`torch==2.6.0`, `transformers==4.46.3`, `tokenizers==0.20.3` 등) 그대로 Python 3.12 가상환경을 만들어(설치 5.10초) 공식 `repos/Unlimited-SVG/infer_hf.py`를 실행했어요. 모델 가중치는 20초 만에 올라왔지만 곧바로 41번째 줄 `.eval().cuda()`에서 멈췄어요.

```
HF_HOME="$PWD/work/unlimited-svg/hf-cache" \
  work/unlimited-svg/.venv-svg/bin/python repos/Unlimited-SVG/infer_hf.py \
  work/unlimited-svg/proto/html-card-input.png
```

*[그림] 공식 infer\_hf.py를 macOS에서 그대로 실행한 실제 터미널 출력이에요(홈 경로만 ~로 치환). .eval().cuda()에서 바로 중단돼요 (직접 실행).*

원격 모델 코드(`modeling_unlimitedsvg.py`와 `deepencoder.py`)까지 열어 보니, Apple Silicon MPS에서 가로막히는 지점은 단순 `.cuda()` 한 줄이 아니라 네 군데였어요(GitHub PR #5와 이슈에서도 동일한 원인이 보고돼 있어요).

1. **하드코딩된 `.cuda()`와 `autocast("cuda")`**: `infer_hf.py:41`뿐 아니라 `modeling_unlimitedsvg.py`의 505·914·917~919·932·935~937·950·960·971줄에 `.cuda()`가 박혀 있어요.
2. **SAM 2048×2048 전역 어텐션의 6.44 GB 바이어스 텐서**: `deepencoder.py`의 SAM 전역 어텐션 4개 블록(`window_size == 0`)이 `128×128 = 16,384` 토큰에 대해 `(1, 12, 16384, 16384)` 상대 위치 바이어스를 통째로 할당하면 BF16만 6.44 GB를 한 번에 먹어 MPS 메모리가 치솟거나 멈춰요. 쿼리 축을 512개씩 청크로 나누어 `scaled_dot_product_attention`을 호출하면 수학적으로 완전히 같으면서 피크 메모리를 32분의 1로 줄일 수 있어요.
3. **PyTorch 2.6 MPS의 `masked_scatter_` 손상과 `bicubic+antialias` 미지원**: `deepencoder.py`의 위치 임베딩 보간은 `PYTORCH_ENABLE_MPS_FALLBACK=1`로 CPU 폴백을 켜야 하고, `modeling_unlimitedsvg.py:505`의 `masked_scatter_`는 MPS에서 시각 토큰을 망가뜨려 네이티브 불리언 인덱싱(`inputs_embeds[idx, mask] = vision_tokens`)으로 바꿔야 해요.
4. **`autocast("mps")`의 MoE 라우팅 붕괴**: `MoEGate`가 의도적으로 FP32로 계산하는 `F.linear`를 `autocast("mps", bfloat16)`가 강제로 BF16으로 낮춰 반복 루프가 나므로, 모델 자체를 BF16으로 두고 `autocast` 없이 직접 `model.generate()`를 호출해야 해요.

### 2단계: Apple M4 Pro(24GB) MPS 패치로 실제 HTML 카드 추론 완주

위 네 가지를 런타임에 깔끔하게 패치한 로컬 스크립트(`work/unlimited-svg/proto/infer_mps.py`)로, 뒤에서 쓸 **640×400 HTML 대시보드 카드의 PNG 캡처(1280×802)**를 직접 입력해 봤어요. 결과는 놀랍게도 **단 한 번에 XML 검증까지 통과하는 완전한 SVG가 생성**됐어요.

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

실측으로 확인된 점이 세 가지 있어요. 첫째, `safetensors` 파일에 메타데이터가 없어(`metadata=None`) fallback 경로로 읽었지만 이 환경(macOS, PyTorch 2.6.0, Transformers 4.46.3)에서는 다행히 `torch.bfloat16` 그대로 6.6초·6,542 MB RSS에 로드됐어요(다만 Windows/다른 환경에서는 FP32로 2배 커지는 이슈 #20이 보고돼 있어 명시적 `.to(torch.bfloat16)`를 붙이는 편이 안전해요). 둘째, 2048×2048 비전 인코딩 + 1,060토큰 프리필은 14.32초로 쓸 만했지만, eager 어텐션 기반 MPS 디코딩은 KV 캐시가 길어지며 12.55 → 8.59 tok/s로 떨어져 1,729토큰에 총 **215.71초(3분 36초)**가 걸렸어요. 1만 토큰짜리 복잡한 일러스트라면 이 경로로는 20분 이상 걸리니, 로컬 Mac에서 빠르게 쓰려면 커뮤니티 MLX/Metal 포트나 CUDA+vLLM 서버를 쓰는 게 현실적이에요.

## 핵심 실험: HTML을 SVG로 만들고 실시간 편집할 수 있을까

이제 소유자의 원래 질문으로 돌아와 직접 검증해 봐요. **"HTML 화면도 SVG로 만들어 놓고, 꼭지점을 잡아 너비·높이를 바꾸거나 각 요소를 드래그해 옮기는 실시간 편집이 가능할까?"**

실제로 HTML을 SVG로 옮기는 길은 크게 세 가지가 있고, 어느 길을 타느냐에 따라 "실시간 편집이 되느냐 마느냐"가 완전히 갈려요.

*[그림] 같은 640×400 대시보드 카드를 세 경로로 변환해 비교한 구조표예요. 시각 재현보다 SVG 안에 편집 가능한 프리미티브 노드가 살아남는지가 핵심 분기점이에요 (직접 그린 그림).*

### 실험 대상: 640×400 Flexbox 대시보드 카드

실무 HTML의 흔한 요소를 한 장에 담은 640×400px 대시보드 카드(`work/unlimited-svg/proto/editor.html`)를 기준선으로 만들었어요. 상단 인라인 SVG 아이콘과 제목, 알약 배지 2개(`Healthy · 99.98%`, `v2.4`), Flexbox 3열 KPI 카드(`42 ms`, `12.4k/s`, `0.02%`), 높이가 각기 다른 6개 막대 차트(36·48·42·62·54·30px), 하단 구분선과 버튼 2개(`Inspect Trace`, `Export Report`)로 구성했어요.

*[그림] 실험 기준선인 640×400 Flexbox HTML 카드예요. 상단 탭으로 세 가지 SVG 변환 경로를 즉시 전환하며 비교할 수 있게 만들었어요 (직접 제작 프로토타입 캡처).*

### 경로 1: <foreignObject> 래핑 — 화면은 100%, 개별 편집은 0%

가장 손쉬운 방법은 HTML DOM과 `<style>`을 그대로 `<svg><foreignObject>...</foreignObject></svg>`로 감싸는 거예요. 1ms도 안 걸리고 Flexbox·그림자·웹폰트가 100% 그대로 나오지만, 편집기 입장에서 SVG DOM을 열어 보면 **내부에 단 하나의 `<foreignObject>` 노드만 존재**해요.

*[그림] 경로 1(<foreignObject>) 결과예요. 왼쪽 레이어 목록에 foreignObject-root 단 하나만 잡혀 카드나 막대를 따로 잡아 옮길 수 없어요 (직접 캡처).*

여기에 실무 제약도 겹쳐요. `<foreignObject>`가 든 SVG를 `<img src="card.svg">`로 넣거나 Figma·Illustrator로 가져가면 보안 정책(외부 폰트·CORS 차단)이나 벡터 파서 미지원 때문에 빈 화면이 나오거나 통째로 깨져요. 즉 캡처 저장용으로는 편해도, **벡터 요소 단위 편집의 재료로는 쓸 수 없어요.**

### 경로 2 vs 경로 3: 같은 HTML 카드를 나란히 놓고 본 충격적 차이

이제 진짜 승부처예요. 같은 HTML 카드를 **경로 2(브라우저 DOM에서 `getComputedStyle()` + `getBoundingClientRect()` + `Range.getClientRects()`로 직접 `<g>`·`<rect>`·`<text>`·`<path>`를 생성)**와 **경로 3(PNG 캡처 → 방금 M4 Pro에서 돌린 `baidu/Unlimited-SVG` 출력)**으로 나란히 렌더링해 봤어요.

*[그림] 왼쪽부터 원본 HTML, DOM→네이티브 SVG(3ms, 8,815B), Unlimited-SVG 로컬 MPS 출력(215.71초, 5,558B)을 같은 비율로 나란히 세웠어요 (직접 실행·캡처).*

나란히 놓고 보니 `Unlimited-SVG`의 대단한 점과 UI 변환에서의 한계가 한눈에 드러났어요.

- **놀라웠던 점 (OCR 24/24 완벽 적중)**: Unlimited-SVG는 이미지 픽셀만 보고도 카드 안 텍스트 24개를 **단 한 글자 오타 없이 100% `<text data-ocr="...">`로 복원**했어요. `Seoul Edge · Production Cluster`, `Healthy · 99.98%`, `-8.4% vs 7d`, `Updated 2026-12-06 14:40 KST`까지 전부 살아 있는 SVG 텍스트였고, 68줄 5,558B로 오히려 DOM 변환(8,815B)보다 짧았어요.
- **치명적인 점 1 (데이터·수치 왜곡)**: 차트 막대 6개의 원래 높이는 `36·48·42·62·54·30px`로 6단계였는데, Unlimited-SVG 출력(`ai-output.svg:43-48`)을 열어 보니 **막대 상단 Y좌표가 `571`(Tue·Thu·Fri)과 `590`(Mon·Wed·Sat) 딱 두 단계로 평탄화**돼 있었어요. 대시보드 차트에서 최고치(Thu 62px)와 화·금 막대가 같은 높이가 되어 버린 거예요.
- **치명적인 점 2 (편집을 방해하는 그룹 분리와 좌표 밀림)**: Unlimited-SVG는 KPI 카드 배경 `<rect>` 3개를 `#path-properties`에 몰아넣고, 안의 글자 9개는 형제 그룹 `#property-labels`로 따로 뺐어요(게다가 전부 가운데 정렬 `text-anchor="middle"`). 그래서 첫 번째 KPI 카드 박스만 드래그하면 글자가 제자리에 남아요. 하단 파란 `Export Report` 버튼도 `x="797" width="217"`로 계산돼 오른쪽 카드 테두리(`x=984`) 밖으로 30px 튀어나왔어요.
- **속도와 DOM 연결성**: DOM→네이티브 SVG는 **약 3ms** 만에 0.1px 이내 정확도로 `data-edit-id="kpi-latency"` 같은 1:1 매핑을 유지했지만, Unlimited-SVG는 **215.71초**가 걸렸고 `#path-properties`처럼 모델이 임의로 붙인 ID라 원본 HTML 셀렉터와 연결이 끊겼어요.

| 비교 항목 | 경로 1: <foreignObject> | 경로 2: DOM → 네이티브 SVG | 경로 3: Unlimited-SVG (MPS) |
| --- | --- | --- | --- |
| 변환/생성 시간 | < 1 ms | ~3 ms | 215.71초 (프리필 14.32s + 8.59 tok/s) |
| 출력 크기 · 토큰 | HTML+CSS 전체 인라인 | 8,815 B (2,741 tok) | 5,558 B (1,729 tok, 68줄) |
| SVG 노드 구성 | `<foreignObject>` 1개 | `<g>` 20, `<rect>` 16, `<text>` 24, `<path>` 1, `<circle>` 1, `<line>` 1 | `<g>` 9, `<rect>` 11, `<text>` 24, `<path>` 8 |
| 텍스트 복원 정확도 | 100% (HTML 그대로) | 100% (24/24, 기준선 좌표 유지) | 100% OCR (24/24 `data-ocr`, 정렬은 근사) |
| 차트 막대 높이 정확도 | 100% | 0.1px 이내 일치 (6단계 유지) | 6단계 → 2단계로 평탄화 오차 발생 |
| 개별 요소 드래그·리사이즈 | 불가 (통째 래퍼만) | 모든 카드·막대·배지·버튼 즉시 가능 | 상위 `<g>` 단위만 가능(KPI 카드·글자 분리) |
| 원본 HTML/CSS 역매핑 | 동일 DOM | `data-svg-id` 1:1 매핑(절대 보정) | 불가 (임의 생성 ID) |

## 실시간 드래그·꼭지점 리사이즈 프로토타입 실측

이제 경로 2(DOM→네이티브 SVG)와 경로 3(Unlimited-SVG 출력)을 직접 만든 브라우저 실시간 SVG 편집기(`work/unlimited-svg/proto/editor.html`)에 올려, 실제로 클릭하고 드래그하고 꼭지점을 잡아당길 때 내부에서 무슨 일이 일어나는지 Playwright Chromium으로 검증했어요.

*[그림] 실시간 SVG 편집기의 포인터 이벤트→viewBox 좌표 투영→DOM 갱신 흐름과, 같은 "꼭지점 리사이즈"라도 구현 방식 3가지가 어떻게 다른지 정리했어요 (직접 그린 그림).*

### 1) 요소 클릭 선택 → 8개 꼭지점/변 핸들과 실시간 스니펫

DOM→네이티브 SVG 모드에서 `kpi-latency` 카드를 클릭하면 `getBoundingClientRect()`를 SVG `viewBox` 좌표계로 환산해 별도 오버레이(`#overlay-svg`)에 점선 선택 박스와 8개 핸들(`nw, n, ne, e, se, s, sw, w`), 실시간 치수 배지를 그려요. 초기 측정 좌표는 `x=25, y=78.5, w=188.7, h=94.9`였어요.

*[그림] DOM→네이티브 SVG 변환 직후 kpi-latency를 클릭한 실캡처예요. 20개 <g>·16개 <rect>·24개 <text>가 분리돼 있고 오른쪽에 실시간 SVG DOM과 CSS 패치가 떠요 (직접 캡처).*

### 2) 본체 마우스 드래그로 실시간 위치 이동 (+36px, +28px)

Playwright에서 `page.mouse.move → down → move(+36, +28, steps=12) → up`으로 실제 마우스 드래그를 실행했어요. 포인터 이동량이 `viewBox` 스케일로 환산돼 `<g data-edit-id="kpi-latency">`에 `transform="translate(36, 28)"`이 실시간으로 붙었고, 이동 후 실측 좌표는 정확히 `x=61.0, y=106.5`(Δx +36.0px, Δy +28.0px)가 됐어요.

*[그림] 실제 마우스 드래그 후 화면이에요. 카드와 내부 텍스트 3줄이 한 덩어리로 움직였지만, SVG는 Flexbox 자동 재배치가 없고 DOM 순서대로 그려져 오른쪽·아래 형제 요소와 그대로 겹쳐요 (직접 캡처).*

여기서 첫 번째 중요한 실무 현상이 눈앞에 드러났어요. HTML Flexbox에서는 카드가 움직이면 형제가 자리를 비켜 주거나 `z-index`로 앞뒤를 정하지만, **SVG는 DOM에 먼저 적힌 요소가 뒤에 깔리는 화가 알고리즘(Painter's Algorithm)만 따르고 자동 레이아웃 흐름이 없어요.** 그래서 `kpi-latency`를 오른쪽 아래로 끌자 뒤에 적힌 `kpi-throughput`과 `chart-panel` 아래로 살짝 파고들었어요. 실사용 편집기라면 선택 시 맨 앞으로 가져오기(`svg.appendChild(el)`)나 별도 레이어 순서(z-order) 패널이 꼭 따라와야 해요.

### 3) 남동쪽(se) 꼭지점 핸들 드래그: 스마트 박스 리사이즈 (+74px, +34px)

이어서 남동쪽(`se`) 꼭지점 핸들을 마우스로 잡아 `(+74px, +34px)` 끌어당겼어요. 이때 핵심 설계 선택이 갈려요. 만약 카드 `<g>` 전체에 `transform="scale(1.39, 1.36)"`을 걸면 배경 박스뿐 아니라 안의 `42 ms` 글자까지 가로세로 비율이 틀어지고 `rx="12"` 둥근 모서리도 타원으로 찌그러져요. 반대로 **스마트 박스 리사이즈 모드**에서는 그룹 안 배경 `<rect data-box-bg="1">`의 `width`와 `height` 속성만 `188.7 → 262.7`, `94.9 → 128.9`로 직접 고쳐요.

*[그림] 스마트 박스 리사이즈로 kpi-latency를 188.7×94.9 → 262.7×128.9(+74px, +34px)로 키운 실캡처예요. 배경 <rect>만 늘어나 글자 비율과 12px 둥근 모서리가 깨끗하게 유지돼요 (직접 캡처).*

### 4) 막대 높이 직접 수정 vs SVG Scale 모드의 글자 찌그러짐 비교

같은 원리로 목요일 차트 막대(`bar-thu`)의 위쪽 변(`n`) 핸들을 위로 `-22px` 끌어올렸더니 `y: 231.3 → 209.3`, `height: 54.5 → 76.5`로 막대 값만 즉시 바뀌었어요. 반대로 하단 `Export Report` 버튼(`btn-export-cta`)은 일부러 **SVG Scale 변환 모드**로 바꿔 왼쪽(`w`) 핸들을 `-56px` 당겨 봤어요. 결과는 `width: 116.9 → 172.9`(`scale(1.479, 1)`)로 늘어났지만, 버튼 안의 `Export Report` 글자가 옆으로 1.48배 납작하게 찌그러졌어요.

*[그림] 같은 꼭지점 드래그라도 스마트 박스 리사이즈(bar-thu, 깔끔)와 단순 SVG scale() 변환(btn-export-cta, 글자 1.48배 찌그러짐)의 차이가 확연히 보여요 (직접 캡처).*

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

### 5) Unlimited-SVG AI 출력을 같은 편집기에 올려 보니

마지막으로 Apple M4 Pro MPS로 직접 뽑은 `ai-output-cropped.svg`(Unlimited-SVG 출력)를 같은 편집기의 4번 탭에 올렸어요. `#request-volume-chart` 그룹을 클릭해 드래그 이동(`Δx +38.3px, Δy -28.9px`, 1024 좌표계 기준)하고, **Path 꼭지점 표시**를 켜 보니 차트 막대 6개가 `<rect>`가 아니라 `Q` 베지어 곡선이 섞인 `<path>`라 모서리마다 실제 앵커 꼭지점(주황 점)이 8개씩 찍혔어요.

*[그림] M4 Pro에서 직접 생성한 Unlimited-SVG 출력을 같은 편집기에 올린 실캡처예요. #request-volume-chart 드래그 이동은 잘 되지만, 막대가 <path> 베지어 곡선이라 모서리마다 주황 꼭지점이 잡히고 원본 HTML CSS로는 역반영할 수 없어요 (직접 캡처).*

이 화면이 **"바운딩 박스 리사이즈"와 "`<path>` 꼭지점(베지어 제어점) 편집"의 결정적 차이**를 그대로 보여 줘요. UI 카드나 막대의 너비·높이를 바꾸는 일은 박스 8개 핸들로 충분하지만, Unlimited-SVG가 일러스트·로고·도면에서 쏟아 내는 수백 개 `<path d="M... Q... C...">`의 형태를 고치려면 각 곡선의 앵커와 베지어 핸들을 따로 편집하는 벡터 펜 엔진(Illustrator·Figma 벡터 편집 모드 수준)이 필요해요.

## 써 보니: 실무적 한계와 주의할 점

### 좋았던 점

- **Unlimited-SVG의 구조화·OCR 능력**: 6.67 GB MIT 오픈소스 모델이 풍경 사진에서는 `#sky`·`#central-glass-tower` 같은 의미 계층과 그라디언트를 짜고, UI 화면에서는 24개 글자를 오타 0개로 `<text data-ocr>` 복원했어요. 단순 윤곽선 트레이서와는 차원이 달라요.
- **DOM → 네이티브 SVG + 실시간 편집의 즉각성**: 의존성 없는 순수 브라우저 JS만으로도 3ms 만에 HTML을 편집 가능한 `<g>/<rect>/<text>`로 바꾸고, 8개 핸들 리사이즈·드래그 이동·실시간 SVG 코드 내보내기까지 콘솔 에러 0건으로 매끈하게 동작했어요.
- **Satori 등 생태계와의 연결성**: 실제 제품에 붙일 때는 직접 DOM 워커를 다 짜지 않더라도, JSX/CSS를 Yoga 레이아웃 엔진으로 계산해 SVG로 굽는 `satori`(단, 텍스트를 글리프 `<path>`로 바꿈)나 브라우저 `getComputedStyle` 변환기를 목적에 맞게 골라 쓸 수 있어요.

### 아쉬웠던 점과 구조적 한계

- **텍스트 자동 줄바꿈(Reflow)과 Flexbox/Grid 상실**: SVG 1.1/2에는 CSS 레이아웃 엔진이 없어요. 카드 너비를 좁혀도 `<text>`는 자동으로 다음 줄로 넘어가지 않아 상자 밖으로 삐져나가고, 카드 하나를 키워도 옆 카드가 밀려나지 않아요.
- **HTML/CSS 역변환(Round-trip)의 벽**: SVG에서 드래그한 결과는 특정 뷰포트(640×400)의 절대 좌표 변화(`Δx, Δy, width, height`)일 뿐이에요. 이걸 원래 Flexbox·Grid·반응형 미디어쿼리 코드로 자동 역반영하면 레이아웃 체계가 망가지기 쉬워요.
- **복잡한 CSS 시각 효과**: `backdrop-filter: blur()`, 다중 `box-shadow`, `conic-gradient`, `clip-path`, `mix-blend-mode`, 웹폰트 서브셋은 DOM→SVG 변환 시 `<filter>` 근사나 누락이 생겨요.
- **Unlimited-SVG의 속도와 수치 정밀도**: 공식 스크립트가 CUDA 전용이라 Mac에서는 패치가 필요하고, M4 Pro MPS 기준 1,729토큰에 215.71초가 걸렸어요. 또 차트 막대 높이 6단계가 2단계로 뭉개지고 버튼이 오른쪽으로 30px 밀리는 등 정밀 수치 UI에는 그대로 쓰기 어려워요.

> **주의: 보안·로컬 설치 전 알아 둘 것**
>
> `baidu/Unlimited-SVG`는 Hugging Face에서 `trust_remote_code=True`로 원격 Python 코드(`modeling_unlimitedsvg.py`, `deepencoder.py`, `modeling_deepseekv2.py`)를 내려받아 실행하고, 단일 가중치 6.67 GB가 기본 `~/.cache/huggingface/hub`에 쌓여요. 사내 PC에서는 리비전 커밋(`b639846`)을 고정하고 `HF_HOME`을 프로젝트 안 격리 폴더로 지정해 쓰세요. 또 공식 온라인 데모나 Hugging Face Space에 사내 화면 캡처를 올리면 이미지가 외부 서버로 전송되니 민감한 UI는 반드시 로컬 추론이나 경로 2(브라우저 로컬 DOM→SVG)로 처리하세요.

## 어디에 써먹을 수 있을까: 현실적인 결합 시나리오

결론은 둘 중 하나를 고르는 싸움이 아니에요. **HTML UI 전체를 AI 모델로 벡터화하는 건 느리고 부정확하지만, UI 뼈대는 DOM→네이티브 SVG가 맡고 원본이 없는 일러스트·차트·레거시 이미지만 Unlimited-SVG가 맡아 같은 SVG 편집 캔버스에 합치면** 두 세계의 강점이 깔끔하게 맞물려요.

*[그림] 실험 결과를 바탕으로 정리한 하이브리드 워크플로와 상황별 추천 기준이에요 (직접 그린 그림).*

### 1) 대시보드·리포트 카드를 Figma/슬라이드용 벡터로 꺼내 손볼 때 (직접 해 봤어요)

프런트엔드에서 이미 만들어 둔 HTML 카드·표·KPI 위젯을 발표 자료나 디자인 시안으로 옮길 때, 경로 2(DOM→네이티브 SVG)로 3ms 만에 뽑아 막대 높이·배지 위치·카드 여백을 실시간 편집기에서 드래그로 다듬은 뒤 `.svg`로 복사하면 Figma에 붙여 넣자마자 레이어가 살아 있어요.

### 2) 원본 벡터가 없는 다이어그램·일러스트·CAD 도면을 되살릴 때 (일부만 해 봤어요)

문서 속 PNG 다이어그램이나 오래된 삽화처럼 HTML 소스도 원본 Figma도 없을 때가 `baidu/Unlimited-SVG`의 진짜 무대예요. 공식 풍경 샘플(474요소, `#sky`·`#tower`)과 우리 대시보드 카드 OCR(24/24)에서 확인했듯, 그라디언트와 텍스트가 살아 있는 의미 계층 SVG를 뽑아 편집기에서 불필요한 `<g>`를 덜어 내고 다듬을 수 있어요.

### 3) 레거시 화면 리디자인 시안 만들기 (아이디어)

오래된 사내 웹 화면을 리디자인할 때 버튼·카드 프레임은 브라우저에서 DOM→SVG로 정확히 떠 오고, 화면 안의 캔버스 차트나 레거시 배너 이미지 영역만 잘라 Unlimited-SVG로 벡터화해 같은 캔버스에 얹는 하이브리드 파이프라인을 꾸밀 수 있어요.

### 4) 반대로 쓰지 말아야 할 곳: 반응형 웹 코드 양방향 편집

실제 프로덕션 React/CSS 코드를 고치려는 목적이라면 HTML→SVG→편집→HTML 역변환은 우회로가 너무 멀어요. SVG로 바꾸는 순간 Flexbox·Grid·텍스트 줄바꿈·미디어쿼리가 사라지므로, 실제 코드 수정은 브라우저 개발자 도구·Orca Design Mode처럼 라이브 DOM 위에서 CSS 토큰과 클래스를 직접 고치는 편이 훨씬 정확해요.

## 마치며

`baidu/Unlimited-SVG`는 "이미지를 구조화된 코드로 이해한다"는 아이디어를 3.34B(0.5B 활성) MIT 오픈소스 모델로 현실화한 인상적인 프로젝트예요. 공식 스크립트가 CUDA 전용이긴 하지만, 네 가지 패치만 얹으면 Apple Silicon Mac에서도 6.67 GB 통합 메모리 안에서 실제 추론을 완주할 수 있다는 점까지 직접 확인했어요.

동시에 "HTML도 SVG로 만들어 꼭지점을 잡고 드래그하며 실시간 수정할 수 있을까?"라는 질문의 답도 또렷해졌어요. **가능해요. 단, HTML 소스가 있는 UI라면 AI 모델이 아니라 브라우저 DOM→네이티브 SVG 변환 + 스마트 박스 리사이즈 엔진을 써야 3ms 만에 0.1px 정밀도로 편집할 수 있고, SVG에서 바꾼 결과는 최종 벡터 내보내기나 디자인 수치 참고로 쓰되 반응형 CSS 자동 역변환은 기대하지 않는 게 맞아요.** 원본 이미지·일러스트만 Unlimited-SVG에 맡겨 같은 캔버스에 합치는 쪽이 가장 실속 있는 조합이에요.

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
| 환경 | macOS 27.2.1 (arm64), Apple M4 Pro, 통합 메모리 24 GB, Node v24.16.0, Python 3.12.13 (uv), Playwright 1.63.0 (Chromium 153.0.8010.12) |
| 설치·가중치 다운로드 | Python 의존성 32개 설치 5.10초 · HF 가중치 6.69 GB 다운로드 126.8초 (격리 캐시 `HF_HOME=work/unlimited-svg/hf-cache`) |
| 모델·라이선스·스타 | `baidu/Unlimited-SVG` (commit `7dca319`, HF `b639846`) · MIT · GitHub ★ 3,021 / 포크 232 · HF 좋아요 2,213 / 다운로드 24,016 (2026-12-06) |
| 로컬 MPS 추론 실측 | 입력 1280×802 PNG → 2048² 패딩(시각 슬롯 1,057, 프롬프트 1,060토큰) → 생성 1,729토큰(5,558B, XML 정상) · 프리필 14.32초 + 디코드 201.4초(8.59 tok/s) = 총 215.71초 · 로드 직후 RSS 6,542 MB |
| 프로토타입 실측 | `work/unlimited-svg/proto/editor.html` · DOM→SVG 변환 8,815B(2,741tok, <g> 20·<rect> 16·<text> 24) · `kpi-latency` 드래그(+36, +28) 및 SE 리사이즈(+74, +34) · `bar-thu` N 리사이즈(-22) · `btn-export-cta` Scale(-56) · 콘솔 에러 0건 |
| 클론 위치 · 크기 | `repos/Unlimited-SVG` (11 MB, gitignore) · `work/unlimited-svg/hf-cache` (6.69 GB, gitignore) |
| 폴더 밖에 남은 것 | 없음 (가상환경과 Hugging Face 캐시를 모두 프로젝트 안 `work/unlimited-svg/`에 격리. Playwright Chromium 1243은 기존 `~/Library/Caches/ms-playwright` 재사용) |
| 이미지 출처 | 그림 2의 원본 사진·공식 SVG 렌더링은 `baidu/Unlimited-SVG`(MIT) 공식 갤러리 샘플, 나머지 13장은 직접 제작한 다이어그램과 로컬 프로토타입·터미널 실캡처예요. |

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
