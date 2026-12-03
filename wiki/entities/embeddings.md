---
name: embeddings
description: 임베딩. 문장을 벡터로 바꿔 뜻으로 검색하게 하는 모델과 그 결과 벡터. qmd의 기본·한국어 임베딩 모델과 크기, chunk 설정, 모델 교체 때 재임베딩, modern-web-guidance의 미리 계산한 벡터를 볼 때 읽는다.
aliases: ["임베딩", "embedding", "embeddings", "벡터", "임베딩 모델", "embeddinggemma-300M", "Qwen3-Embedding-0.6B", "chunk", "Gemini 임베딩", "qmd embed"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [로컬 검색, AI]
  status: partly-tried
  last_verified: 2026-12-01
  sources: [2026-12-01-qmd, 2026-12-01-modern-web-guidance-src]
---

## Current picture

- [[qmd]] 기본 임베딩 모델은 embeddinggemma-300M-Q8_0(318MB)이고 영어 위주다. 한국어·중국어·일본어에는 README가 Qwen3-Embedding-0.6B(610MB)를 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[qmd]]는 문서를 900토큰, 15% 겹침으로 나눠 임베딩한다. 영어 문서 22개가 351 chunk가 됐고 Metal GPU에서 7초였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 임베딩 모델을 바꾸면 기존 벡터와 호환되지 않아 전부 다시 만들어야 한다(`qmd embed -f`). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- Qwen3-Embedding으로 바꾼 별도 인덱스는 질문 3개 중 하나에서만 1위가 바뀌었다(정답이 1위로). 다른 한 질문은 2위만 달랐다. 문서 4개짜리 참고용 시험이다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- [[modern-web-guidance]]는 가이드 조각 2,125개의 Gemini 임베딩을 패키지에 미리 넣어 두어 실행 때 API 키가 필요 없다. 벡터 갱신 파이프라인은 API 키가 필요해 다루지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

다른 섹션: qmd, modern-web-guidance, Related.

## qmd

- qmd 기본 임베딩 모델은 embeddinggemma-300M-Q8_0(318MB)이고 영어 위주다. 한국어·중국어·일본어에는 Qwen3-Embedding-0.6B(610MB)를 README가 권한다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd에서 임베딩 모델을 바꾸면 기존 벡터와 호환되지 않아 `qmd embed -f`로 전부 다시 만들어야 한다. 별도 인덱스는 `qmd --index ko ...`와 설정 `models.embed`로 둔다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- qmd는 문서를 900토큰, 15% 겹침의 chunk로 나눈다. 22개 문서가 351 chunk가 됐고 Metal GPU에서 7초 걸렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 설정 예(`xdg-config/qmd/ko.yml`): `models:` 아래 `embed: hf:Qwen/Qwen3-Embedding-0.6B-GGUF/Qwen3-Embedding-0.6B-Q8_0.gguf`. 실행은 `qmd --index ko update && qmd --index ko embed`였고 모델 다운로드를 포함해 244초 걸렸다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 두 모델 비교는 `vec:` 한 줄과 `--no-rerank`로 확장·재정렬을 빼고 했다. 점수는 늘 1위 1.00, 2위 0.50이라 순위만 의미가 있다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 인덱스 크기는 영어 코퍼스 `index.sqlite` 8.3MB, Qwen3 인덱스 `ko.sqlite` 4.4MB였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 원격 임베딩(OpenAI 호환 서버)은 서버와 키가 필요해 해 보지 않았다. [source: 2026-12-01-qmd | as-of: 2026-12-01]

## modern-web-guidance

- 가이드를 2,125개 조각으로 나누고 각 조각 앞에 가이드 제목·분야·feature ID를 붙여 Gemini 임베딩으로 미리 벡터를 만들어 패키지에 넣어 뒀다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 질의는 2만 9천 단어짜리 단어 벡터 표로 그 자리에서 벡터로 바꾼다(약 30µs). 단어 표가 영어 기준이다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 가이드 작성·평가 파이프라인(`gd dev`, Gemini 임베딩 갱신)은 API 키가 필요해 다루지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Related

- [[qmd]] — 로컬 GGUF 임베딩 모델을 받아 쓰는 검색 CLI.
- [[modern-web-guidance]] — 미리 계산한 벡터를 패키지에 싣는 가이드 검색.
- [[hybrid-search]] — 벡터 점수를 키워드 점수와 합치는 방식.
- [[korean-search]] — 한국어용 임베딩 교체 결과.
