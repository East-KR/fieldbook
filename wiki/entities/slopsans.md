---
name: slopsans
description: OpenType GSUB calt 문맥 치환과 COLR v0/CPAL만으로 JavaScript 없이 AI 상투어에 빨간 물결 밑줄을 긋고, GPOS ss01/ss02/ss03 글자폭 가중치로 DualDet-v3-9B 증류 문단 AI 점수를 계산하는 오픈소스 폰트. 무서버·오프라인 영문 초고 퇴고, 웹 에디터 문체 경고, OpenType 규칙 기반 분류기를 검토할 때 읽는다.
aliases: ["Slop Sans", "slopsans", "context-dot-dev/slopsans", "SlopSans", "slop-sans-extension", "slop-sans-ko"]
metadata:
  type: tool
  repo: context-dot-dev/slopsans
  homepage: https://slopsans.vercel.app/
  license: OFL-1.1 + EcoGPT-Attribution-1.0 (root code license unspecified)
  tags: [AI×FE, AI, 성능, LLM 평가, 디자인 QA]
  status: tried
  last_verified: 2026-12-25
  sources: [2026-12-25-slopsans]
  goals: []
  use_when: "외부 서버 전송이나 JavaScript 없이 폰트 교체만으로 영문 초고·이메일·웹 에디터에서 AI 상투어를 실시간 경고하고, 709 KiB WOFF2와 `2048px` 숨김 `ss03` 폭 차분으로 오프라인 문단 AI 문체 점수를 표시할 때."
  avoid_when: "학생 과제나 채용 지원서의 저자 판별·징계 근거로 쓰려 할 때, Git PR CI에서 팀 문체 규칙 위반을 결정적으로 차단해야 할 때(Vale 적합), 한국어 원문을 그대로 검사하거나 인라인 서식이 잦은 리치 텍스트에서 누락 없는 탐지가 필요할 때."
  install_risk: low
  cost: "SlopSans.woff2 709.2 KiB / SlopSans.ttf 5.00 MiB (선택 MiniLM neural.js 43.9 MiB), python build.py 17.51초(Apple M4 Pro CPU, 바이트 동일), 500단어 uharfbuzz calt 1.87 ms / ss03 34.78 ms(1회)"
  evidence: one-run
---

## Current picture

- Context.dev의 Michael Ryaboy가 공개한 단일 OpenType 폰트(`v3.100`, 커밋 `af4222c`, 스타 603, 포크 15)로, `GSUB calt`(295개 룩업, 2,242 서브테이블)와 `COLR v0 / CPAL(#FA2B40)`만으로 JavaScript 없이 8,920개 영어 상투어와 17개 큐·17개 가변 대조 패턴에 빨간 물결 밑줄을 긋는다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `GPOS ss01`(30,000)·`ss02`(15,999)·`ss03`(47,533) 총 93,532개 체인 위치 규칙에 EcoGPT `DualDet-v3-9B`에서 증류한 문자 1~6gram 정수 가중치를 심었다. `unitsPerEm = 2048` 덕분에 `2048px` 숨김 요소의 `ss03` 온·오프 폭 차분이 Python 내적, `uharfbuzz`, Chrome DOM 간 오차 0으로 일치했다(1회). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `SlopSans.ttf`(5.00 MiB)는 `GSUB`(52.5%)와 `GPOS`(41.8%)가 94.3%를 차지하고 WOFF2에서 709.2 KiB(86.2% 압축)로 줄며, `python build.py`가 17.51초 만에 바이트 단위 동일한 TTF를 재현했다. PR #11 접두사 색인으로 산문 셰이핑이 5.14배 가속되어 500단어 `calt`가 1.87 ms에 끝났다(1회). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `eval/ranking.json` 기준 1% 인간 오탐 재현율은 6종 합산(1,850쌍) `ss03` 62.8% 대 EcoGPT 61.0%, 필터링 HAPE 예약셋(485쌍) 91.3% 대 33.8%이지만, 개별 6개 도메인 단독(PubMed 26.0% vs 96.0%, 과학 53.2% vs 97.8%)에서는 9B 교사 모델이 앞선다. 독립 상투어 셋 `extra.json` 완전 일치율은 55%(63% 겹침)다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 주의: 저장소 최상위 코드 `LICENSE`가 누락(GitHub API `None`)되어 있고 폰트 재배포 시 `EcoGPT-LICENSE.txt` 가시 크레딧·링크 의무가 적용된다([[cautions-low-3]] 570번). 또한 `ss01`·`combined`·`MiniLM` 고정 임계값은 인간 오탐이 44.9~53.7%로 높고 인라인 서식 분할 시 밑줄이 끊긴다([[cautions-low-3]] 571번). [source: 2026-12-25-slopsans | as-of: 2026-12-25]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 영문 초고·이메일·웹 에디터에서 외부 서버 전송 없이 AI 상투어를 즉시 경고하는 로컬 퇴고 도구로 도입 가치가 높다: JavaScript 0줄, 709.2 KiB WOFF2, 500단어 1.87 ms, Inter 커닝 0-오차 보존, `ss03` 0-오차 글자폭 분류까지 단일 폰트에서 동작한다(1회). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- (판정) 저자 진위 판별기나 결정적 CI 린터 대체재로는 부적합하다: 독립 상투어 평가셋 `extra.json` 완전 일치율이 55%에 그치고, `<em>` 같은 인라인 서식 분할이나 줄바꿈 재셰이핑에서 밑줄이 끊기며, 원본은 영어 전용이다(한국어는 `ColdTbrew/slop-sans-ko`, CI 린팅은 `Vale` 검토). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- (판정) install_risk low: 외부 텔레메트리나 네트워크 전송이 없는 완전 로컬 폰트·오프라인 HTML이지만, 루트 코드 `LICENSE` 미명시와 `EcoGPT Attribution License v1.0`의 눈에 띄는 크레딧·링크 표기 의무([[cautions-low-3]] 570번)를 재배포 전 확인해야 한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## What it is

- 기반 폰트 `source/inter-regular.ttf`(317.2 KiB, 2,871글리프, SIL OFL 1.1)에 542글리프(72 `.line`, 72 `.flag`, 398 `.start*`)를 추가해 3,413글리프, `unitsPerEm = 2048`, `SlopSans.ttf` 5,245,476 B / `SlopSans.woff2` 726,188 B로 컴파일한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `GSUB`(2,756,282 B, 295 룩업, 2,242 서브테이블): `calt` 최상위 7단계 체인 `[288..294]`가 17큐 + 17개 대조 패턴(1,796 서브테이블)과 사전 8,920구(`phrases.txt` 7,395 + `cues.txt` 1,322 + `training.txt` Naive Bayes 389 + `mined.txt` 213 중복·큐 제외, 17,840 규칙)를 2글자 접두사 색인으로 처리한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `COLR v0`(28,728 B, 2,843 레이어) + `CPAL`(18 B, `#FA2B40`): 일반 글자도 `0xFFFF` 전경 레이어로 감싸 Chrome 두께 일관성을 유지하고 `.flag` 복합 글리프로 단색 폴백을 지원한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `GPOS`(2,191,862 B, 890 룩업): `ss01`(30,000, 컷오프 `-180`), `ss02`(15,999, 컷오프 `2389`), `ss03`(47,533, 컷오프 `1292`) 3종 선형 분류기를 `XAdvance` 가중치로 탑재한다. 오프라인 에디터 `dist/index.html`(10.3 KiB)은 `combined.js`(13.5 KiB, 결정트리 55개)와 선택 로드 `neural.js`(43.9 MiB, int8 `all-MiniLM-L6-v2` + ONNX Runtime Web)를 함께 제공한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 주요 파생판: `NousResearch/slop-sans-extension`(v1.0.2, 스타 96, Chrome/Firefox 전역 CSS + Google Docs `CanvasRenderingContext2D` 줄 버퍼링 후킹), `ColdTbrew/slop-sans-ko`(Pretendard v1.3.9 기반 한영 438규칙, 커닝 오차 0u, KatFish `GPOS ss17` 검증 AUROC 0.965, WOFF2 1.15 MB). [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## How to run

- 웹 CSS 최소 적용: `@font-face`로 `SlopSans.woff2`를 로드하고 `.draft { font-family: "Slop Sans", sans-serif; font-feature-settings: "calt" 1; letter-spacing: normal; }` 지정. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 오프라인 에디터: 클론 후 `dist/index.html`을 로컬 HTTP나 Chrome으로 열고 45단어 이상 텍스트를 붙여 기본 `Font (ss03)` 모드로 확인한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 로컬 재빌드 및 검증: `uv venv --python 3.12 .venv && uv pip install -r requirements.txt && python build.py && python eval/check.py dist/SlopSans.ttf --extra` (Apple M4 Pro CPU 17.51초, GPU 불필요). [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## Observed results

- 바이너리·빌드(1회): `SlopSans.ttf` 5,245,476 B (`GSUB` 52.5% + `GPOS` 41.8% = 94.3%), `SlopSans.woff2` 726,188 B(86.2% 압축), `python build.py` 17.51초(`cmp -s` 바이트 100% 동일), `eval/typography.py` TTF·WOFF2 모두 Inter 14쌍 커닝 일치. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 단어 경계·셰이핑 성능(1회): `Let that sink in` 16/16 치환(`adv_delta=0`), `Let that sink into the sand` 0/27 해제, 직선 `'`·굽은 `’` 동일 일치. PR #11 접두사 색인으로 `eval/phrase_perf.py` 55,607 글리프 동일 유지하며 short 4.60배(15.34→3.33 ms), prose 5.14배(136.66→26.61 ms), matches 2.69배(346.34→128.85 ms) 가속. 50/500/5,000단어 `uharfbuzz` 지연은 `calt=1` 0.20/1.87/18.65 ms, `ss03=1` 3.29/34.78/348.66 ms. [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 공식 상투어 평가 6종(`eval/check.py`, 모든 세트 Exact misses 0): `blind` 59/60(FP 2), `validation` 57/60(FP 0), `final` 96/100(FP 0), `release` 95/100(FP 0), `unseen` 115/120(FP 0), 독립 `extra` 55/100(겹침 63, FP 2, 75% 목표 미달). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- GPOS 3자 일치 및 에디터 실측(1회): Tech 51w(+1,564), AI Slop 65w(+3,327), Human Note 65w(-832) 모두 Python 내적 = HarfBuzz = Chrome `2048px` DOM 폭 차분(오차 0). MiniLM(`neural.js`) 콜드 로드 658 ms, 웜 33.7~45.9 ms(Tech 0.9878, AI Slop 0.9902, Human Note 0.4598). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 문단 벤치마크(`eval/ranking.json`, 1% 인간 FPR 기준): 6종 합산(1,850쌍) `ss03` 62.8%(AUC 0.9590) vs EcoGPT 61.0%(AUC 0.9683), HAPE 예약셋(485쌍) `ss03` 91.3%(AUC 0.9951) vs EcoGPT 33.8%(AUC 0.9782). 개별 도메인은 HC3 88.0 vs 99.8%, IMDb 81.3 vs 99.5%, DialogSum 59.9 vs 66.7%, CNN 59.0 vs 86.5%, 과학 53.2 vs 97.8%, PubMed 26.0 vs 96.0%. [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## Limits and gotchas

- 저장소 루트에 코드 `LICENSE` 파일이 없어 GitHub API가 `None`을 반환하며, 폰트·스코어러 배포 시 `dist/OFL.txt`와 함께 `dist/EcoGPT-LICENSE.txt`의 눈에 띄는 EcoGPT 크레딧 및 링크 표기 의무가 적용된다([[cautions-low-3]] 570번). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 구문 중간에 `<em>`·`<strong>` 등 인라인 서식이 끼면 셰이핑 런이 단절되어 밑줄이 완전히 사라지고, 소프트 줄바꿈 경계 재셰이핑에서도 `effortlessly / streamline`처럼 뒷단어 밑줄이 떨어질 수 있다([[cautions-low-3]] 571번). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `ss01`·`ss02`·`ss03`를 보이는 본문에 켜면 글자폭이 깨지고 5,000단어 셰이핑에 348.66 ms가 걸리므로 반드시 숨긴 `2048px` 요소에서 160단어 이내만 측정해야 한다. 또한 에디터의 `ss01`(45.7%), `combined`(44.9%), `MiniLM`(53.7%) 고정 임계값은 인간 오탐률이 매우 높다([[cautions-low-3]] 571번). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 원본은 영어 전용이며, 한국어는 Pretendard 기반 `ColdTbrew/slop-sans-ko` 같은 별도 포팅이 필요하다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## Security and privacy

- 폰트 밑줄과 `ss01/ss02/ss03`·`combined.js`·`neural.js` 문단 스코어러 전부 100% 로컬 오프라인으로 실행되어 원문이 외부 서버로 전송되지 않는다. `dist/index.html`은 외부 CDN 요청 없이 로컬 파일만으로 동작한다. [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## Use cases

- 영문 기술 블로그·이메일 초고에서 외부 API 전송 없이 AI 상투어를 실시간 퇴고한다(직접 실행). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- 웹 에디터·CMS에 709.2 KiB WOFF2와 `calt` 토글만으로 무서버 AI 문체 경고 기능을 얹는다(직접 실행). [source: 2026-12-25-slopsans | as-of: 2026-12-25]
- `NousResearch/slop-sans-extension`으로 일반 웹과 Google Docs 캔버스에 실시간 밑줄을 띄우거나 `ColdTbrew/slop-sans-ko`로 한국어 초고를 퇴고한다(코드·문서 확인). [source: 2026-12-25-slopsans | as-of: 2026-12-25]

## Related

- [[demolab]] — AI가 생성하는 상투적 웹 UI를 정량 디자인 규칙과 로컬 픽셀 QA로 걸러내는 도구(시각 영역 대응).
- [[hallmark]] — AI 생성 웹 화면의 상투적 패턴을 `sloplint` 105개 게이트로 검사하는 도구.
