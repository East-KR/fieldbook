---
name: orama
description: 브라우저·서버·엣지에서 메모리 안 색인으로 BM25 전문 검색, 벡터 검색, 하이브리드 검색을 하는 TypeScript 검색 엔진. 정적 사이트에 검색을 붙이거나, 한국어 토크나이저·오타 허용·패싯·임베딩 플러그인의 실제 동작과 번들·색인 크기를 볼 때 읽는다.
aliases: ["orama", "Orama", "오라마", "@orama/orama", "oramasearch/orama", "@orama/plugin-embeddings", "@orama/tokenizers", "브라우저 검색", "클라이언트 검색", "client-side search"]
metadata:
  type: tool
  repo: oramasearch/orama
  homepage: https://docs.orama.com
  license: Apache-2.0
  tags: [FE, 로컬 검색, TypeScript]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-orama]
  goals: []
  use_when: "정적 블로그·문서 사이트나 이미 브라우저에 내려받은 목록에 순위(BM25)·패싯·태그 필터·오타 허용이 붙은 검색을 서버 없이 넣을 때. 한국어는 토크나이저를 직접 정해야 한다(1회)."
  avoid_when: "글이 100편 안쪽이고 순위가 필요 없을 때(부분 문자열 검색과 속도·건수가 같았다), 한국어 글을 뜻으로 찾으려 할 때(임베딩 플러그인의 모델이 영어 전용이고 npm 배포본은 그대로는 오류)."
  install_risk: low
  cost: "npm install 7초(node_modules 328MB, tfjs 포함), 번들 gzip 21.56KB(코어), 임베딩 조각 gzip 265.17KB + 모델 28,369,009바이트, 93편 색인 2.4~15.3ms, 93편 임베딩 179.1초(1회)"
  evidence: one-run
---

## Current picture

- Orama는 `create`/`insert`/`search` 세 함수로 메모리 안에 색인을 만들고 찾는 의존성 없는 TypeScript 검색 엔진이다. 서버가 필요 없어 정적 사이트에 붙는다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 써 본 버전은 npm `@orama/orama` 3.1.18이고 레포 main(b030e1b)의 package.json은 3.2.0이다. Apache-2.0, 별 10,632개. [source: 2026-12-04-orama | as-of: 2026-12-04]
- Fieldbook 글 93편(제목·요약·세 줄 요약·태그·레포 이름, JSON 156,412바이트)을 headless Chromium 153에서 색인하고 사이트의 부분 문자열 검색과 나란히 비교했다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 기본 토크나이저(`english`)는 한글을 구분자로 버려서 한국어 질의 16개가 모두 0건이었다. 오류나 경고는 없다([[korean-search]]). [source: 2026-12-04-orama | as-of: 2026-12-04]
- 레포에만 있는 실험용 `korean` 토크나이저(`Intl.Segmenter('ko')`)는 npm `@orama/tokenizers` 3.1.18에 없고, 소문자로 바꾸지 않아 `mcp` 4건·`MCP` 36건으로 갈렸다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 한글을 겹치는 두 글자로 자르는 토크나이저 20줄쯤을 `components.tokenizer`에 넣고 `threshold: 0`을 주면 한국어 질의 16개 중 14개가 부분 문자열 검색과 건수까지 같았고 BM25 순위와 패싯이 붙었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 번들은 코어만 63.89kB, gzip 21.56kB였다. README의 "less than 2kb"와 다르다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 색인 만들기는 93편 2.4~15.3ms, 질의는 0.03ms 안쪽으로 부분 문자열 검색과 차이가 없었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- `@orama/plugin-embeddings` 3.1.18은 그대로는 벡터 검색이 `TypeError`로 끝났다. 훅을 `async` 함수로 감싸고 `@tensorflow/tfjs@3.21.0`으로 맞추면 돈다([[hybrid-search]]). [source: 2026-12-04-orama | as-of: 2026-12-04]
- 임베딩 모델(Universal Sentence Encoder)은 영어 전용이라 한글만 든 질의 둘의 벡터가 코사인 1로 같았다. 한국어 글에는 쓸 수 없다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 가장 중요한 주의점: 임베딩 플러그인을 켜면 방문자 브라우저가 `storage.googleapis.com`에서 모델 28,369,009바이트를 받는다. 전문 검색만 쓰면 외부 요청이 0건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 답변 엔진 `AnswerSession`은 `@orama/plugin-secure-proxy`와 Orama Cloud API 키, 채팅 모델(예: `openai/gpt-4o-mini`)이 필요해 실행하지 않았다(키 필요). [source: 2026-12-04-orama | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Korean, Typo tolerance and facets, Embeddings plugin, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 한국어 사이트에는 조건부 추천: 전문 검색·순위·패싯은 gzip 21.56KB에 잘 돌았지만 기본 설정으로는 한글이 색인되지 않아 토크나이저를 직접 정해야 한다(1회). [source: 2026-12-04-orama | as-of: 2026-12-04]
- (판정) 글 93편에서는 속도가 고를 이유가 못 된다: 질의 중앙값이 Orama 0.004~0.016ms, 부분 문자열 0.004~0.026ms였다. 얻는 것은 순위·패싯·오타 허용이다(1회). [source: 2026-12-04-orama | as-of: 2026-12-04]
- (판정) 임베딩 플러그인은 한국어 글이면 건너뛴다: npm 배포본이 그대로는 오류이고, 모델이 영어 전용이라 한글 질의가 모두 같은 벡터가 됐다. [[qmd]]와 메모리 도구 묶음에서 본 "영어 중심 임베딩은 한국어에서 잡음" 결과와 같다([[korean-search]])(1회). [source: 2026-12-04-orama | as-of: 2026-12-04]
- (판정) install_risk low: 설치 스크립트가 없고(`--ignore-scripts`로 설치), 전문 검색 실행 중 외부 요청이 0건이었다. 임베딩 플러그인만 모델을 외부에서 받는다. 주의점은 [[cautions-medium-2]] 234번, [[cautions-low-2]] 479~481번. [source: 2026-12-04-orama | as-of: 2026-12-04]
- (판정) 비용: npm install 7초, 코어 번들 gzip 21.56KB, 2글자 토크나이저 색인 JSON 1,711,619바이트(gzip 386,766), 임베딩은 조각 gzip 265.17KB + 모델 27MB + 글 하나 중앙값 2,278ms(1회). [source: 2026-12-04-orama | as-of: 2026-12-04]

## What it is

- 스키마 타입은 `string`, `number`, `boolean`, `enum`, `geopoint`, 각 배열형, `vector[<size>]` 10가지다(README). [source: 2026-12-04-orama | as-of: 2026-12-04]
- 전문 검색은 BM25, `mode: 'vector'`와 `mode: 'hybrid'`가 있고 패싯(`facets`), 필터(`where`), 오타 허용(`tolerance`), 필드 가중치(`boost`)가 한 번의 `search` 호출에 들어간다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- Orama는 색인된 낱말의 앞부분이 질의와 같으면 찾는다(앞부분 일치). `exact: true`로 끌 수 있다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- `threshold` 기본값은 1이라 질의 낱말 하나만 맞아도 결과에 든다. 0이면 모든 낱말이 맞는 문서만 남는다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## How to run

- 설치: `npm install --ignore-scripts @orama/orama@3.1.18 @orama/tokenizers@3.1.18 @orama/plugin-embeddings@3.1.18 @tensorflow/tfjs@3.21.0 vite@8.4.1` [source: 2026-12-04-orama | as-of: 2026-12-04]
- 토크나이저 교체: `create({ schema, components: { tokenizer: { language: 'english', normalizationCache: new Map(), tokenize: fn } } })` [source: 2026-12-04-orama | as-of: 2026-12-04]
- 부분 문자열 검색처럼 쓰기: `search(db, { term, threshold: 0, boost: { title: 3, tags: 2 }, facets: { tags: {} } })` [source: 2026-12-04-orama | as-of: 2026-12-04]
- 태그 필터: 같은 태그를 `'string[]'`(검색·패싯용)과 `'enum[]'`(필터용) 두 칸에 넣고 `where: { tag: { containsAll: ['접근성', 'MCP'] } }` [source: 2026-12-04-orama | as-of: 2026-12-04]
- 임베딩 플러그인 우회: `const plugin = { ...raw, beforeInsert: async (...a) => raw.beforeInsert(...a), beforeSearch: async (...a) => raw.beforeSearch(...a) }` [source: 2026-12-04-orama | as-of: 2026-12-04]
- 데모와 측정 스크립트는 `~/Desktop/Dev/OSS/work/orama/demo`(Vite), `run_bench.py`에 있고 서버는 `127.0.0.1:37929`에 띄웠다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Korean

- 기본 토크나이저는 "브라우저에서 MCP 서버를 검색했어요. Next.js 16"을 `mcp, next, js, 16`으로만 자른다. 한글이 색인에 들어가지 않는다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- `korean` 토크나이저는 같은 문장을 `브라우저에서, MCP, 서버를, 검색했어요, Next, js, 16`으로 자른다. 형태소 분석이 아니다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- `korean`에서 '스킬' 51건, '브라우' 23건으로 부분 문자열 검색과 같았고(앞부분 일치), 낱말 뒷부분 '라우저'는 0건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 조사를 붙인 질의 '스킬을'은 세 방식(부분 문자열, korean, 2글자) 모두 '스킬을'이라고 적힌 10편만 찾았다. 조사는 어느 쪽도 풀지 못한다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- `korean`은 소문자화가 없어 `claude code`가 부분 문자열 34건 중 5건, `playwright`가 10건 중 7건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 2글자 토크나이저는 '라우저' 23건, '한글 입력' 2건으로 부분 문자열과 같았고 '접근성 검사'는 3건(부분 문자열 4건), '써 봤'은 6건(9건)으로 달랐다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 2글자 토크나이저에서 `claude code`는 23건(부분 문자열 34건)이었다. `vscode`, `claude-code` 안의 `code`는 낱말 앞부분이 아니라 빠진다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 기본 토크나이저는 `vue 3.5`를 '3'과 '5'로 쪼개 부분 문자열 1건이 12건이 됐다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Typo tolerance and facets

- `tolerance: 1`에서 `storybok`은 Storybook 글 1건을 찾았다. `playwrite`는 tolerance 2에서도 0건이었다. `vitset`은 tolerance 2에서 6~9건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 한글은 음절 하나가 한 글자로 계산된다. `korean` 토크나이저 tolerance 1에서 '스토리붘' 1건(Storybook 글), '브라우져' 15건, '텔레메트리가'는 2건에서 25건이 됐다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 2글자 토크나이저에 tolerance 1을 걸면 잡음이 컸다: '에이젼트' 56건, '스토리붘' 33건. tolerance 2에서는 1건으로 줄었다(이유는 확인하지 않음). [source: 2026-12-04-orama | as-of: 2026-12-04]
- tolerance 1의 질의 시간은 한글 질의·2글자 토크나이저에서 1~3ms였다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- '스킬' 51건에 패싯을 켜면 태그 43종의 건수가 왔고, 접근성 필터 11건, 접근성+MCP 필터 3건이었다. 패싯을 켜면 질의가 0.016ms에서 0.028ms가 됐다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Embeddings plugin

- `@orama/plugin-embeddings`는 `@tensorflow-models/universal-sentence-encoder`로 512차원 임베딩을 브라우저에서 만든다. 키가 필요 없다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- npm 배포본은 tsconfig target ES5로 컴파일돼 훅이 네이티브 async 함수가 아니다. Orama의 `isAsyncFunction`은 `func?.constructor?.name === 'AsyncFunction'`으로 판단해서 훅을 기다리지 않고, `TypeError: Cannot read properties of undefined (reading 'property')`가 난다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 레포에 "Vector example with @orama/plugin-embeddings not working" 이슈 #925가 2025-04-17부터 열려 있다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 인코더 패키지의 peerDependencies가 `@tensorflow/tfjs-core ^3.6.0`이라 `@tensorflow/tfjs@4.22.0`을 깔면 코어가 두 벌이 되고 WebGL 단계에서 `Cannot read properties of undefined (reading '0')`로 죽었다. 3.21.0으로 맞추면 돈다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 모델은 `tfhub.dev` → `www.kaggle.com` 리다이렉트를 거쳐 `storage.googleapis.com`에서 9건 28,369,009바이트를 받는다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- README의 영어 헤드폰 예제는 "Kids Wired Headphones for School Students K-12"가 0.799로 1위였다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- '브라우저 자동화'와 '토큰 아끼기'의 질의 벡터 코사인 유사도는 1이었다. 벡터 검색 1~3위가 점수(0.686)까지 같았다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 영어 질의: "browser automation"은 dev-browser 글이 0.364로 2위, "agent remembers previous sessions"는 planning-with-files 글이 1위, "accessibility audit" 1위는 무관한 글이었다. 기본 유사도 문턱 0.8에서는 영어 질의 5개가 모두 0건이었다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 플러그인은 검색마다 `console.log({ vector })`를 찍고 질의 객체에 `vector`를 써넣는다. 같은 객체의 `term`만 바꿔 다시 검색하면 앞 질의의 벡터가 쓰인다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Observed results

- 번들: 코어만 63.89kB(gzip 21.56kB), 임베딩 조각 1,052.79kB(gzip 265.17kB, tfjs 3.21.0). [source: 2026-12-04-orama | as-of: 2026-12-04]
- 색인 만들기 중앙값(93편): 기본 2.4ms, korean 15.3ms, 2글자 11.1ms. 930편: 23.5ms, 176.5ms, 106.3ms. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 색인 JSON(`save()`)/gzip: 기본 581,416/167,778바이트, korean 1,545,444/369,025, 2글자 1,711,619/386,766, 벡터 포함 3,706,102/1,289,913. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 임베딩: 모델 올리기 5.3초, 93편 179.1초(글 하나 중앙값 2,278ms), 짧은 질의 39~67ms. headless Chromium WebGL 백엔드 1회. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Limits and gotchas

- README와 패키지 설명의 "less than 2kb"는 실제 번들(gzip 21.56kB)과 맞지 않는다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 색인 JSON이 원본의 열 배쯤이라(2글자 기준) 이 크기에서는 미리 만든 색인을 내려받기보다 브라우저에서 색인하는 편이 낫다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 측정은 한 대(Apple M5 Pro)에서 한 번씩이고 코퍼스는 93편뿐이다. 브라우저 시계 해상도 때문에 0.01ms대 숫자는 대략값이다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Security and privacy

- 설치 스크립트 없음. `@scarf/scarf`는 `@orama/orama`의 devDependencies에만 있고 README에 scarf 추적 픽셀 이미지가 있다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- 전문 검색 측정 중 외부 요청은 0건이었다(요청 7건 모두 127.0.0.1). [source: 2026-12-04-orama | as-of: 2026-12-04]
- Vite dev·preview 서버는 `--host 127.0.0.1`로 묶어 띄웠다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Use cases

- 정적 블로그·문서 사이트의 검색창을 순위와 태그 건수가 붙은 검색으로 바꾸기(해 봄). [source: 2026-12-04-orama | as-of: 2026-12-04]
- (아이디어) 이미 브라우저에 내려받은 수천 행 목록에 서버 API 없이 여러 칸 검색과 조건별 건수 붙이기. [source: 2026-12-04-orama | as-of: 2026-12-04]
- (아이디어) 영어 문서의 키 없는 의미 검색. 우회 두 가지와 사전 임베딩이 필요하다. [source: 2026-12-04-orama | as-of: 2026-12-04]

## Related

- [[qmd]]: 로컬 마크다운 하이브리드 검색 CLI. Orama는 브라우저 안 라이브러리라는 점이 다르다. [source: 2026-12-04-orama | as-of: 2026-12-04]
- [[korean-search]], [[hybrid-search]]: 한국어·하이브리드 검색 공유 노드. [source: 2026-12-04-orama | as-of: 2026-12-04]
