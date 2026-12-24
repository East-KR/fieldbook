---
name: 2026-12-04-mempalace
description: "원문 글: MemPalace, 요약 없이 원문으로 기억하기. 에이전트와 나눈 대화를 요약하지 않고 원문 그대로 저장해 두고, 로컬 임베딩으로 다시 찾아 주는 메모리 도구입니다."
metadata:
  type: "article"
  title: "MemPalace, 요약 없이 원문으로 기억하기"
  date: "2026-12-04"
  repo: "MemPalace/mempalace"
  tags: ["AI", "에이전트 메모리", "MCP", "Claude Code", "로컬 검색"]
  reading_minutes: 15
  byline: "github.com/MemPalace/mempalace 읽는 데 15분 PyPI v3.12.0, 클론 b55134e"
  human_page: "../../site/2026-12-04-mempalace.html"
---

# MemPalace, 요약 없이 원문으로 기억하기

에이전트와 나눈 대화를 요약하지 않고 원문 그대로 저장해 두고, 로컬 임베딩으로 다시 찾아 주는 메모리 도구입니다.

## 요약

에이전트와 나눈 대화를 요약 없이 원문 그대로 저장하고 로컬 임베딩으로 다시 찾는 메모리 도구입니다. 합성 세션 7개로 검증한 결과 다국어 모델에서 표현을 바꾼 한국어 질의가 적중했고, README의 LongMemEval 96.6%는 재현됐으나 제품 코드가 아닌 기준선을 측정한 수치였습니다.

**판정: 조건부 권장** API 키 없이 로컬 맥에서 지난 대화를 의미 기반으로 찾고 싶을 때 적합합니다. 한국어 세션은 처음부터 `embeddinggemma` 모델로 색인해야 하며, 비밀값 원문 노출과 onnxruntime 기본 텔레메트리 비활성화를 먼저 챙겨야 합니다.

### 동작 흐름

1. **세션 로그 읽기**: Claude Code와 Codex 기록에서 사용자 발화와 응답을 추출하며 LLM은 호출하지 않습니다.
2. **800자 서랍으로 분할**: 조각마다 로컬 모델로 임베딩을 계산해 ChromaDB에 원문 그대로 저장합니다.
3. **wing과 room 분류**: 프로젝트는 wing, 주제는 room 메타데이터로 묶어 검색 범위를 좁힙니다.
4. **벡터와 BM25 결합 검색**: `mempalace search`와 MCP 도구가 코사인 유사도와 BM25 점수를 함께 계산합니다.

### 요약 손실과 토큰 비용 없는 원문 검색 검증

대부분의 에이전트 메모리 도구는 저장 단계에서 LLM을 호출해 세션을 요약하거나 사실만 추려 냅니다. 저장 용량은 줄어들지만 요약에서 누락된 문장은 다시 찾을 수 없고 매번 토큰 비용이 듭니다.

MemPalace는 원문을 줄이지 않고 그대로 넣은 뒤 로컬 임베딩 모델로 검색합니다. 앞서 확인한 agentmemory와 agentsview는 API 키 없이 실행하면 단어 일치로만 동작해 한국어로 바꿔 말한 질의를 찾지 못했습니다. 이번에는 LLM 없는 로컬 벡터 검색이 한국어 세션에서 통하는지, README 첫 줄의 96.6%가 무엇을 측정한 값인지 확인했습니다.

**요약 저장 방식 도구**

- 저장 시점마다 LLM 호출 필요
- 저장 용량이 작음
- 요약에서 빠진 세부 문장은 검색 불가

**MemPalace**

- LLM 없이 원문을 800자 단위로 분할
- 로컬 임베딩 모델을 최초 1회 다운로드
- 벡터 유사도와 BM25 점수로 검색

### 본체는 1.1MB지만 하위 의존성 포함 시 가상환경 346MB

패키지 휠은 1.1MB 순수 Python이며 설치 스크립트도 없습니다. 대신 chromadb와 onnxruntime 등 하위 패키지 85개가 함께 설치되어 가상환경 크기는 346MB가 됐습니다. 실제 세션 폴더를 건드리지 않도록 가짜 HOME에서 실행했고, agentsview 검증 때 만든 한국어 합성 세션 7개를 그대로 사용했습니다.

Claude Code 세션 4개는 서랍 9개로 색인됐습니다. 도구 호출은 `[Bash] 명령`, 출력은 `→` 줄로 기록됩니다. Codex 세션은 첫 시도에서 0건이었는데 합성 파일에 `agent_message` 줄이 없었기 때문이며, 형식을 맞추자 3개 모두 정상 색인됐습니다. 깨진 로그를 JSON 원문째 넣지 않고 건너뛰는 동작을 확인했습니다.

- 7.4 초: 패키지 85개 설치 시간, 1회
- 346 MB: 설치 직후 가상환경 크기
- 17.7 초: 첫 mine, 모델 79.3MB 수신 포함, 1회
- 0.45 초: 기본 모델 CLI 단일 검색, 1회

### 한국어 세션은 다국어 모델 embeddinggemma 지정 필수

기본 모델 `minilm`은 영어 전용입니다. 로그아웃 반복을 질의하자 쿠키 수정 세션 대신 가상 스크롤 세션이 1위로 나왔습니다. 환경 변수로 다국어 모델 `embeddinggemma`를 지정해 저장소를 다시 만들자 같은 질의가 1위로 적중했습니다.

동일한 질의 18개를 두 저장소에 실행해 비교했습니다. 표현을 바꾼 한국어 질의 6개 기준 3위 이내 적중 수는 `minilm`이 3개, `embeddinggemma`가 6개였습니다. 서랍 12개 규모의 소규모 저장소에서 1회씩 측정한 수치입니다.

*[그림] 기대한 정답 세션의 노출 순위를 모델별로 비교한 표입니다.*

BM25 점수는 한국어 조사 결합에 약했습니다. 2글자 분리가 한자와 가나에만 적용되어 픽스처로 검색하면 원문의 픽스처가와 매칭되지 않아 BM25가 0.0으로 계산됐고, 벡터 유사도가 단독으로 순위를 결정했습니다.

### 의미 기반 검색 결과와 원문 노출 확인

검색 결과마다 코사인 유사도와 BM25 점수가 나란히 표시되어 매칭 근거를 바로 확인할 수 있습니다. `자꾸 로그인이 풀려요`는 기록에 없는 문장이지만 BM25 0.0, 코사인 유사도 0.695로 쿠키 수정 세션이 조회됐습니다.

같은 검색에서 주의할 점도 함께 드러났습니다. 상위 결과 수를 늘리자 합성 세션에 넣어 둔 테스트용 AWS 키가 마스킹 없이 그대로 출력됐습니다. 원문 저장 구조의 이면입니다.

*[그림] 다국어 모델 저장소에서 표현을 바꾼 한국어 질의를 조회한 화면입니다.*

### wake-up 요약 묶음, MCP 스키마, 백그라운드 훅

`mempalace wake-up`은 새 세션 시작 시 주입할 텍스트를 약 744토큰 분량으로 생성합니다. 서랍 앞부분을 모은 목록이며, 외부 문장이 명령으로 오인되지 않도록 참고 자료 경고문과 태그로 감싸 둡니다.

기본 MCP 서버는 도구 47개, 스키마 크기 37,082바이트이며, 도구 3개짜리 경량 서버는 10,239바이트입니다. 지식 그래프는 자동 생성되지 않고 에이전트가 도구로 직접 넣어야 하며, 수동 입력 후 시점별 조회가 0~2ms 안에 정확히 반환됐습니다.

Stop 훅에 합성 이벤트를 전달해 보니 사용자 메시지 15개 이하에서는 건너뛰고, 16개 시점에 0.108초 만에 반환된 뒤 백그라운드에서 서랍 16개와 일기 한 줄을 기록했습니다.

*[그림] wake-up 실행 출력입니다. L0 정체성은 수동 작성 파일이며 L1은 서랍 앞부분 목록입니다.*

### 도입 전 점검할 보안과 텔레메트리 설정

원문을 가공 없이 넣기 때문에 세션 로그에 찍힌 민감 정보도 그대로 저장됩니다. 테스트용 AWS 키는 서랍, 검색 결과, export 파일 어디에서도 가려지지 않았고 원본 파일 절대 경로도 메타데이터에 남았습니다.

하위 의존성인 onnxruntime 1.32.0은 HOME 아래에 장치 ID와 이벤트 큐 파일을 기본 생성합니다. 검색 1회마다 860바이트 이벤트가 쌓였고 12초 유지 시 큐가 비워졌으며, `ORT_DISABLE_TELEMETRY=1`을 지정하면 생성되지 않았습니다.

공유 서버 `mempalace serve`는 루프백 바인딩 시 토큰 없이 열려 같은 장비의 다른 프로세스가 원문을 읽을 수 있으므로 `--token` 지정이 안전합니다. 변조된 Host나 Origin 헤더 요청은 403으로 차단됐습니다.

**기본 동작**

- 비밀값과 파일 절대 경로 원문 저장
- 검색마다 onnxruntime 이벤트 큐 기록
- 루프백 HTTP 서버 무인증 개방

**권장 설정**

- 민감 정보가 찍힌 세션은 색인 전 필터링
- `ORT_DISABLE_TELEMETRY=1` 환경 변수 설정
- `serve --token` 및 필요 시 `--read-only` 지정

### LongMemEval 96.6% 재현 결과와 코드상의 실제 의미

277MB 데이터셋을 받아 레포 스크립트를 실행하자 500문항 Recall@5 0.966이 3분 5초 만에 그대로 재현됐습니다. `hybrid_v4` 모드의 450문항 0.984도 일치했으며 둘 다 1회 실행 결과입니다.

하지만 벤치마크 코드를 확인해 보니 raw 모드는 MemPalace 코드를 거치지 않습니다. 세션별 사용자 발화를 하나로 합쳐 ChromaDB에 바로 넣고 기본 임베딩으로 조회하며 wing, room, 800자 서랍 분할은 쓰지 않습니다. 문항당 후보 세션이 평균 47.7개라 무작위 5개 추출도 18.9%가 맞고, 정답 세션을 빠짐없이 다 찾은 비율로 집계하면 85.0%입니다.

*[그림] 위 네 줄은 스크립트 출력이며 아래 두 줄은 결과 파일과 데이터셋으로 별도 계산한 값입니다.*

해당 점수는 최종 답변 정확도가 아니라 검색 재현율이며, 제품 CLI의 `mempalace search` 경로로 LongMemEval을 측정한 결과는 아닙니다.

### 검증 결과

**된 것**

- API 키, LLM, 상주 서버 없이 색인, 검색, wake-up, MCP 동작
- `embeddinggemma` 모델에서 한국어 바꿔 말하기 질의 6개 모두 3위 이내 적중, 1회
- LongMemEval raw 0.966 및 hybrid\_v4 450문항 0.984 재현, 1회
- 지식 그래프 시점별 조회 0~2ms 응답과 Stop 훅 0.108초 반환
- HTTP 서버의 Host, Origin 헤더 검증과 토큰 기반 401 차단

**안 된 것과 아쉬운 점**

- 기본 모델 `minilm`은 한국어 바꿔 말하기 6개 중 3개 실패
- 지식 그래프와 room 세분화는 자동 생성되지 않음
- 한국어 BM25 토크나이저가 조사 결합 어절을 매칭하지 못함
- `sweep`으로 넣은 서랍 86개의 wing과 room이 `?`로 기록됨
- LLM 재정렬 99% 이상 모드는 API 키가 필요해 미실행

### 적합한 상황

**적합한 경우**

- 과거 세션을 정확한 키워드 대신 한국어 문장과 의미로 찾고 싶을 때
- 대화 기록 외부 전송을 막고 LLM 호출 비용 없이 운영해야 할 때
- 공개된 벤치마크 수치를 로컬에서 직접 재현해 보고 판단하고 싶을 때

**맞지 않는 경우**

- 터미널 출력이나 대화에 비밀값이 자주 노출되는 프로젝트
- 경량 서버 10KB 스키마조차 컨텍스트 부담이 큰 환경
- 토큰 사용량 통계와 대화 흐름을 웹 UI로 보려는 경우

### 활용 시나리오

- **지난 세션에서 과거 의사결정 이유를 찾을 때** [직접 확인]: 프로젝트 세션 폴더를 `--wing` 단위로 색인해 두고 한국어 문장으로 질의합니다. 정확한 오류 문자열은 BM25가, 흐릿한 맥락은 벡터 유사도가 찾아 줍니다.
- **레거시 이관 규칙과 교체 이력을 기록할 때** [일부 확인]: `mempalace_add_drawer`로 날짜 표기 규칙을 저장해 재검색했고 라이브러리 교체 이력은 기간과 함께 지식 그래프에 넣었습니다. 에이전트 자율 호출 여부는 미검증입니다.
- **세션 컴팩션 직전에 대화 원문을 자동 백업할 때** [아이디어]: PreCompact와 Stop 훅을 연결하면 긴 세션이 요약 압축되기 전에 원문이 저장됩니다. 합성 이벤트로만 검증했고 실제 에이전트 훅 등록은 하지 않았습니다.
- **agentsview와 역할을 나누어 함께 쓸 때** [아이디어]: 비용 집계와 타임라인 열람은 agentsview로 보고 의미 기반 검색만 MemPalace에 맡깁니다. 둘 다 세션 파일을 읽기만 하므로 충돌하지 않습니다.

### 설치 전 확인 사항

- [높음] 원문 저장 구조여서 세션에 찍힌 비밀값이 가려지지 않고 서랍, 검색 결과, export 파일에 그대로 남으며 원본 파일 절대 경로도 기록됩니다.
- [중간] 함께 설치되는 onnxruntime 1.32.0이 기본값으로 장치 ID와 텔레메트리 이벤트 큐를 HOME 아래에 생성합니다. `ORT_DISABLE_TELEMETRY=1`로 비활성화할 수 있습니다.
- [중간] `mempalace serve`를 루프백으로 띄우면 기본 인증이 없어 같은 맥의 다른 프로세스가 원문을 읽을 수 있으므로 `--token` 옵션을 지정해야 합니다.
- [낮음] `embeddinggemma` 모델은 실행 시마다 Hugging Face에 파일 확인 요청을 보내며 `HF_HUB_OFFLINE=1`로 오프라인 고정할 수 있습니다.

### 시작 명령

에이전트에 연결하는 `claude mcp add` 명령 예시는 전체 글에서 확인할 수 있습니다.

```
uv tool install mempalace
export ORT_DISABLE_TELEMETRY=1 MEMPALACE_EMBEDDING_MODEL=embeddinggemma
mempalace mine ~/.claude/projects/<프로젝트 폴더> --mode convos --wing my_app
mempalace search "자꾸 로그인이 풀려요" --wing my_app
```

## 세 줄 요약

- MemPalace는 Claude Code나 Codex 세션을 LLM 없이 800자 조각으로 잘라 ChromaDB에 원문 그대로 넣는 Python 도구입니다. 조각은 wing, room, drawer 단위로 묶이고, 검색할 때는 벡터 유사도와 BM25를 함께 사용합니다. CLI와 MCP 도구 47개로 조회합니다.
- 합성 세션 7개로 확인한 결과 다국어 모델 `embeddinggemma`에서는 `자꾸 로그인이 풀려요`처럼 표현을 바꾼 한국어 질의도 맞는 세션을 찾았습니다. 기본 모델 `minilm`은 같은 질의 6개 가운데 3개를 놓쳤습니다. README에 적힌 LongMemEval R@5 96.6%는 레포 스크립트 1회 실행에서 0.966으로 재현됐지만, 해당 스크립트의 raw 모드는 MemPalace 코드를 거치지 않습니다.
- API 키 없이 로컬 맥 안에서 지난 대화를 의미 기반으로 찾고 싶을 때 조건부로 권장합니다. 다만 세션에 기록된 비밀값이 마스킹 없이 그대로 들어가고, 함께 설치되는 onnxruntime 1.32.0이 기본값으로 텔레메트리 이벤트를 기록하므로 `ORT_DISABLE_TELEMETRY=1`을 함께 설정해야 합니다.

코딩 에이전트의 기억을 다루는 도구는 대개 저장 단계에서 LLM을 한 번 거칩니다. 세션을 요약하거나 사실만 추려 저장하는 방식입니다. 저장 용량은 줄어들지만 요약에서 빠진 문장은 다시 찾을 수 없고, 저장할 때마다 토큰 비용이 발생합니다.

MemPalace는 반대 방식을 택합니다. 내용을 줄이지 않고 원문을 그대로 넣은 뒤 검색은 로컬 임베딩 모델에 맡깁니다. 4월 공개 이후 스타 6만 개를 넘겼고, README 첫 줄에 LongMemEval R@5 96.6%, API 호출 0회를 내세우며 재현 스크립트도 레포에 포함해 두었습니다.

Fieldbook에서는 앞서 [agentmemory](2026-12-01-agentmemory.html)와 [agentsview](2026-12-01-agentsview.html)를 확인했습니다. 두 도구 모두 API 키 없이 실행하면 단어 일치로만 검색해 한국어로 바꿔 말한 질의는 찾지 못했습니다. 이번에는 LLM 없는 벡터 검색이 한국어 세션에서 얼마나 통하는지, 그리고 96.6%가 무엇을 측정한 수치인지 검증했습니다.

## 대화 원문을 800자 서랍으로 저장하는 구조

구조는 단순합니다. 대화 파일을 읽어 사용자 발화와 에이전트 응답을 한 덩어리로 묶고, 800자 안팎으로 잘라 조각마다 임베딩을 계산해 ChromaDB에 넣습니다. 이 조각 하나가 서랍을 뜻하는 drawer입니다. 서랍은 room에 들어가고 room은 wing에 속하는데, wing은 프로젝트 단위이고 room은 주제 단위입니다. 검색할 때 `--wing`, `--room` 옵션으로 범위를 좁히는 메타데이터 필터 역할을 합니다.

부가 기능도 함께 들어 있습니다. 주어, 관계, 대상에 유효 기간을 기록하는 SQLite 지식 그래프, 에이전트별 일기, 세션 시작 시점에 읽는 요약 묶음인 wake-up을 제공합니다. 에이전트와는 MCP 서버로 연결하고, Claude Code, Codex, Cursor에는 자동 저장 훅을 등록할 수 있습니다.

모든 기본 동작에 LLM은 필수가 아닙니다. `init` 단계의 엔티티 정제나 `rooms`, `kg normalize` 같은 정리 명령만 선택적으로 Ollama나 외부 API를 호출합니다. 이번 검증은 모두 LLM 없이 진행했습니다.

*[그림] 다국어 모델로 구축한 저장소에 자꾸 로그인이 풀려요를 질의한 결과입니다. 원문 기록에 없는 표현이지만 쿠키 문제를 수정한 세션이 조회됐습니다. BM25 점수는 0.0이고 코사인 유사도 0.695로 매칭됐습니다.*

## 설치와 기능 검증

Apple M5 Pro, 메모리 48GB 맥에서 작업 폴더 안에 가상환경을 만들고 PyPI의 3.12.0 버전을 설치했습니다. 실제 세션 폴더에 접근하지 않도록 모든 명령은 `env -i`와 격리된 가짜 HOME 환경에서 실행했습니다. 실험 데이터는 agentsview 검증 때 만든 한국어 합성 세션 7개로, 가상 쇼핑몰 관리자 프론트엔드 프로젝트에서 Claude Code 4회, Codex 3회 작업한 기록입니다.

### 설치와 세션 색인

패키지 본체는 1.1MB 크기의 순수 Python 휠 파일이며 별도 설치 스크립트는 없습니다. 다만 chromadb, onnxruntime, grpcio 등 하위 의존성 85개가 함께 설치되면서 가상환경 크기는 346MB가 됐습니다.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python mempalace==3.12.0
mempalace mine ~/.claude/projects/ --mode convos --wing shop_admin_fe
```

*실행 결과*

```
Installed 85 packages in 170ms
…
  Wing:    shop_admin_fe
  Source:  <work>/home/.claude/projects
  Files:   4
  Palace:  <work>/home/.config/mempalace/palace
-------------------------------------------------------
  + [   1/4] 520c4545-357a-5527-a67b-135ba8da8417.jsonl         +2
  + [   2/4] ee1518bb-a10f-562f-87b4-c0c63b3d7d73.jsonl         +3
  + [   3/4] 3edc21af-8665-5c08-9a0a-e7856bfd6262.jsonl         +3
  + [   4/4] 6104700c-ab42-5c94-8319-c018d7024426.jsonl         +1
…
  Drawers filed: 9
  By room:
    general              2 files
    technical            2 files
```

첫 `mine` 실행은 17.7초 걸렸으며, 대부분 기본 임베딩 모델 all-MiniLM-L6-v2를 내려받는 시간이었습니다. 79.3MB 압축 파일이 `~/.cache/chroma`에 저장되고 압축을 풀면 167MB가 됩니다. Claude Code 세션 4개는 서랍 9개로 나뉘었고, room은 자동으로 `general`과 `technical`로 분류됐습니다.

저장된 서랍 내용은 `mempalace export`로 마크다운 파일을 추출해 확인했습니다. 사용자 발화는 `>`로 시작하고, 도구 호출은 `[Read 경로]`나 `[Bash] 명령`으로, 도구 출력은 `→` 줄로 기록됩니다. 800자 길이에서 기계적으로 자르기 때문에 테스트 출력 한 줄이 두 서랍에 나뉘어 잘린 구간도 있었습니다.

Codex 세션은 첫 실행에서 한 건도 색인되지 않았습니다.

*실행 결과*

```
Skipping …/rollout-2026-11-25T02-00-00-c2917db6-….jsonl: Codex rollout contains no complete supported conversation; refusing raw JSON fallback; source remains eligible for retry
…
  Drawers filed: 0
```

원인은 합성 파일 형식이었습니다. MemPalace는 Codex 로그에서 `event_msg` 안의 `user_message`와 `agent_message`를 대화로 읽는데, 기존 합성 파일에는 `agent_message` 줄이 빠져 있었습니다. 실제 Codex 로그 형식에 맞춰 해당 줄을 보완하자 3개 세션이 모두 정상 색인됐습니다. 인식할 수 없는 파일을 JSON 원문째 밀어 넣지 않고 건너뛰는 동작은 안전했습니다. 다만 코드 주석에 적힌 대로 Codex의 도구 호출과 출력은 저장하지 않으며, 실제 Codex 서랍에도 사용자 발화와 최종 응답만 남았습니다.

### 한국어 검색, 다국어 모델에서 바꿔 말한 질의까지 적중

단일 검색 소요 시간은 CLI 기준 약 0.45초였습니다. 결과마다 코사인 유사도와 BM25 점수가 함께 출력되어 의미로 매칭됐는지 단어로 매칭됐는지 바로 구분됩니다. `SameSite` 같은 영어 키워드는 기본 설정에서도 잘 조회됐지만, 표현을 바꾼 한국어 질의에서는 결과가 달랐습니다.

```
mempalace search "로그아웃 반복" --results 3
```

*실행 결과*

```
  [1] shop_admin_fe / technical
      Source: ee1518bb-a10f-562f-87b4-c0c63b3d7d73.jsonl
      Match:  cosine_sim=0.374  bm25=0.0

      > 좋아. 행이 5천 개 넘으면 스크롤이 끊긴다는 얘기가 있었는데 가상 스크롤도 고려해 줘.
      TanStack Virtual을 붙이면 돼요. …
```

쿠키 오류를 수정한 세션 대신 가상 스크롤 세션이 1위로 올라왔습니다. 기본 모델 `minilm`이 영어 전용이기 때문입니다. README의 안내대로 환경 변수 `MEMPALACE_EMBEDDING_MODEL=embeddinggemma`를 지정해 저장소를 새로 구축했습니다. 모델은 Hugging Face에서 내려받았고 캐시 용량은 315MB였습니다.

두 저장소에 동일한 질의 18개를 실행해 기대한 정답 세션의 순위를 집계했습니다. 질의는 영어 4개와 한국어 14개로 구성했고, 한국어 질의에는 원문 단어를 그대로 쓴 경우와 다른 표현으로 바꿔 쓴 경우를 섞었습니다.

*[그림] 서랍 12개 규모의 소규모 저장소에서 임베딩 모델만 바꿔 1회씩 측정한 결과입니다. 표본이 작으므로 모델 간 경향 비교용으로 참고합니다.*

| 질의 | 종류 | minilm | embeddinggemma |
| --- | --- | --- | --- |
| 로그아웃 반복 | 바꿔 말하기 | 5위 밖 | 1위 |
| `자꾸 로그인이 풀려요` | 바꿔 말하기 | 5위 밖 | 1위 |
| 앱 용량 줄이기 | 바꿔 말하기 | 5위 | 1위 |
| `표가 버벅여요` | 바꿔 말하기 | 1위 | 2위 |
| 픽스처 | 기록에는 조사 결합 형태만 존재 | 1위 | 3위 |
| 로그인 | 기록에는 붙여 쓴 형태만 존재 | 4위 | 1위 |
| 날짜 표기 | 단어 일치 | 2위 | 2위 |
| why do users get logged out after deploy | 영어로 한국어 기록 찾기 | 2위 | 2위 |

표에 없는 나머지 10개 질의는 두 모델 모두 1위를 기록했습니다. 전체 18개 기준으로 `minilm`은 1위 12개, 3위 이내 14개였고, `embeddinggemma`는 1위 14개, 3위 이내 18개였습니다. 한국어로 표현을 바꾼 질의 6개만 떼어 보면 3위 이내 적중 수가 각각 3개와 6개로 벌어졌습니다. API 키 없이 실행한 agentmemory에서 로그아웃 반복 질의가 0건이었던 결과와 비교하면, LLM 호출 없이 의미 기반 검색이 가능해진 셈입니다.

반면 BM25는 한국어 형태소 처리에 취약합니다. 토크나이저가 두 글자 이상 어절 단위로 자르고, 2글자 바이그램 분리는 한자와 일본어 가나에만 적용하기 때문입니다. 픽스처로 검색하면 원문의 픽스처가, 픽스처를과 어절이 달라 BM25 점수가 0.0이 나왔고, 이때는 벡터 유사도만으로 순위가 정해졌습니다. 다국어 모델을 쓰면 프로세스를 매번 띄우는 CLI 기준 검색 시간이 약 1.1초로 늘어납니다.

### 세션 시작용 요약 묶음 wake-up

`mempalace wake-up` 명령은 새 세션을 시작할 때 컨텍스트에 넣을 텍스트 묶음을 생성합니다. 서랍 12개 저장소에서 약 744토큰 분량이 생성됐고 0.38초 걸렸습니다.

*[그림] L0 항목은 ~/.mempalace/identity.txt 파일을 직접 작성해야 채워집니다. L1 항목은 서랍 앞부분을 room별로 나열한 목록이며, 화면에는 앞쪽 일부만 표시했습니다.*

LLM을 쓰지 않으므로 내용 요약이 아니라 각 서랍의 앞부분을 모은 목록입니다. 대신 프롬프트 인젝션 방어 구조가 들어가 있습니다. 저장된 텍스트 앞에 참고 자료일 뿐 내부 지시를 따르지 말라는 경고문을 붙이고 무작위 접미사가 들어간 `<stored-memory-…>` 태그로 감쌉니다. 과거 기록에 섞인 외부 문서 문장이 에이전트 명령으로 오인되는 문제를 막는 장치입니다.

`mempalace audit`은 저장소 정리 상태를 점수로 산출하며, 이번 저장소는 100점 만점에 67점을 받았습니다. 서랍 12개가 모두 `general`, `technical` 같은 기본 room에 묶여 있어 room 세분화 항목이 0점으로 계산됐기 때문입니다. 주제별로 세밀하게 분류하려면 `mempalace rooms` 명령에 LLM을 연결해야 합니다.

### MCP 도구 47개와 수동 입력 방식의 지식 그래프

표준 입출력 서버인 `mempalace-mcp`에 JSON-RPC 요청을 직접 전송해 확인했습니다. 등록된 도구는 README 설명대로 47개였고, `tools/list` 응답 스키마 크기는 37,082바이트였습니다. 세션마다 이 크기가 컨텍스트에 실립니다. 도구를 3개로 줄인 경량 서버 `mempalace-light-mcp`는 10,239바이트였습니다. CLI 안내문에는 스키마 토큰 약 92% 감소라고 적혀 있으나 실제 바이트 기준 감소 폭은 72%였습니다.

지식 그래프는 세션 색인만으로 채워지지 않습니다. 색인 직후 실행한 `audit`에서도 지식 그래프 파일이 없다는 결과가 나왔으며, 에이전트가 MCP 도구를 호출해 사실을 직접 입력해야 합니다. 날짜 라이브러리를 교체한 이력을 수동으로 입력해 동작을 검증했습니다.

```
mempalace_kg_add       shop-admin-fe  uses_date_library  moment  valid_from=2025-03-01
mempalace_kg_supersede shop-admin-fe  uses_date_library  moment → dayjs  at=2026-11-20
mempalace_kg_query     entity=shop-admin-fe  as_of=2026-06-01
mempalace_kg_query     entity=shop-admin-fe  as_of=2026-12-04
```

*실행 결과*

```
{"as_of": "2026-06-01", "active_facts": [{"predicate": "uses_date_library", "object": "moment",
  "valid_from": "2025-03-01", "valid_to": "2026-11-20T00:00:00Z", "current": false}]}
{"as_of": "2026-12-04", "active_facts": [{"predicate": "uses_date_library", "object": "dayjs",
  "valid_from": "2026-11-20T00:00:00Z", "valid_to": null, "current": true}]}
```

6월 시점을 기준으로 조회하면 moment가 반환되고, 현재 시점으로 조회하면 dayjs가 반환됩니다. 입력한 유효 기간대로 조회되는 시간 축 기반 삼항 저장소이며, 응답 시간은 0~2ms였습니다. 어떤 사실을 추출해 기록할지는 전적으로 호출하는 에이전트에 달려 있습니다.

참고로 `mempalace_status`를 호출하면 서랍 통계와 함께 여섯 줄 분량의 MemPalace Memory Protocol 행동 지침이 응답에 포함됩니다. 사용자에게 답하기 전에 저장소를 먼저 조회하고 세션 종료 전에 일기를 기록하라는 지시문입니다. 도구 응답으로 에이전트 동작을 유도하는 구조이므로 연결하기 전에 문구를 확인해 두는 편이 안전합니다.

### Stop 훅 백그라운드 자동 저장 확인

세션 자동 저장은 `mempalace hook run` 명령이 처리합니다. 실제 에이전트 설정 파일을 수정하지 않기 위해 합성 세션 파일을 하나 더 만든 뒤 Claude Code 훅 형식의 JSON을 표준 입력으로 직접 전달했습니다.

```
echo '{"session_id":"7a1c…","transcript_path":"…/7a1c….jsonl","hook_event_name":"Stop","stop_hook_active":false}' \
  | mempalace hook run --hook stop --harness claude-code
```

*실행 결과*

```
## 사람 메시지 3개일 때
{}
## 사람 메시지 16개일 때
{
  "systemMessage": "✦ checkpoint queued — 16 messages being woven into the palace — 붙이려고, 라이브러리, 쓸지부터"
}
```

사용자 메시지가 15개 쌓이기 전까지는 저장을 건너뜁니다. 메시지 16개 시점에 Stop 훅을 호출하자 0.108초 만에 종료됐고 실제 색인 작업은 백그라운드 프로세스에서 이어서 처리됐습니다. 몇 초 뒤 확인하니 해당 세션이 서랍 16개로 저장됐고 일기 항목도 한 줄 추가돼 있었습니다. 에이전트 응답을 지연시키지 않는 구조는 실용적이지만, 자동 추출된 한국어 주제어는 붙이려고, 쓸지부터처럼 조사가 붙은 어절을 그대로 가져와 활용하기 어려웠습니다.

개별 메시지를 서랍 하나씩으로 일괄 등록하는 `mempalace sweep`도 실행했습니다. 세션 파일 5개에서 1.4초 만에 서랍 86개가 추가됐으나, `status`로 확인해 보니 86개 모두 wing `?`, room `?` 상태로 기록되어 프로젝트 단위 필터링에는 걸리지 않았습니다.

### 팀 공유용 HTTP 서버와 접근 제어

`mempalace serve`는 저장소 하나를 여러 작업자가 공유할 수 있도록 MCP를 HTTP로 노출하는 명령입니다. `127.0.0.1:37881` 주소에 읽기 전용 모드로 실행해 확인했습니다.

```
mempalace serve --host 127.0.0.1 --port 37881 --read-only
```

*실행 결과*

```
  bind     : 127.0.0.1:37881  (loopback)
  tls      : off (plaintext -- terminate TLS at a proxy)
  read-only: yes
  token    : none (loopback bind)
```

루프백 주소에 바인딩하면 기본값으로 인증 토큰 없이 열립니다. 토큰 없이 curl로 `mempalace_search`를 호출하자 서랍 원문이 그대로 반환됐으며, 같은 장비에서 실행 중인 다른 로컬 프로세스도 동일하게 조회할 수 있습니다. 대신 브라우저 경유 공격 방어는 갖춰져 있습니다. Host 헤더를 변조하거나 Origin 헤더를 포함한 요청은 403으로 차단됐고, 읽기 전용 모드에서는 조회 도구 25개만 노출되며 쓰기 호출은 거부됐습니다. `--token` 옵션을 지정하면 무인증 요청을 401로 막습니다. 검증 직후 서버 프로세스는 종료했습니다.

### LongMemEval 96.6%, 재현되지만 제품 코드가 아닌 기준선 측정치

README 전면에 내세운 벤치마크 수치도 직접 재현했습니다. Hugging Face에서 277MB 크기의 `longmemeval_s_cleaned.json` 파일을 17초 만에 내려받아 레포 내 벤치마크 스크립트를 기본 인자로 실행했습니다.

```
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
```

*실행 결과*

```
  RESULTS — MemPal (raw mode, session granularity)
  Time: 184.5s (0.37s per question)

  SESSION-LEVEL METRICS:
    Recall@ 1: 0.806    NDCG@ 1: 0.806
    Recall@ 3: 0.926    NDCG@ 3: 0.831
    Recall@ 5: 0.966    NDCG@ 5: 0.860
    Recall@10: 0.982    NDCG@10: 0.878
```

500문항 전체에서 Recall@5 0.966, Recall@10 0.982가 산출됐습니다. README 수치와 소수 셋째 자리까지 일치하며 소요 시간은 3분 5초였습니다. 1회 실행 결과이며, NDCG@10은 0.878로 벤치마크 안내 문서의 0.889와 소폭 차이가 났습니다.

같은 스크립트의 `--mode hybrid_v4 --held-out` 조건도 1회 실행했습니다. 튜닝에서 제외했다는 450문항에서 Recall@5 0.984가 나와 README의 98.4%와 일치했습니다. 외부 LLM 재정렬을 결합한 99% 이상 모드는 API 키가 필요해 실행하지 않았습니다.

*[그림] 위 네 줄은 벤치마크 스크립트 원본 출력이며, 아래 두 줄은 저장된 결과 파일과 원본 데이터셋으로 별도 집계한 수치입니다.*

수치 자체는 그대로 재현됩니다. 다만 해당 수치가 무엇을 측정한 결과인지는 벤치마크 코드를 직접 확인해야 알 수 있습니다. 코드 분석으로 확인한 사실은 세 가지입니다.

첫째, 기본 raw 모드는 MemPalace 제품 코드를 호출하지 않습니다. 스크립트가 문항마다 각 세션의 사용자 발화만 이어 붙여 단일 문서로 만들고, `chromadb.EphemeralClient()`에 넣은 뒤 질의문으로 바로 검색합니다. wing, room, 800자 서랍 분할, BM25 모두 사용되지 않으며 임베딩은 ChromaDB 기본 모델인 all-MiniLM-L6-v2입니다. 따라서 96.6%는 세션 단위 문서에 ChromaDB 기본 임베딩을 적용한 기준선 점수입니다. 레포의 `docs/HISTORY.md`에도 궁전 계층 구조가 검색 성능을 34% 높인다는 초기 주장을 철회한 기록이 남아 있습니다.

둘째, 문항당 검색 후보 풀이 작습니다. 데이터셋을 집계해 보니 문항 하나당 후보 세션은 평균 47.7개였습니다. 이 가운데 5개를 뽑아 정답 세션이 하나라도 포함되면 성공으로 집계하므로 무작위 추출 기댓값도 18.9%입니다. 정답 세션 수가 문항당 평균 1.9개여서 5위 안에 모든 정답 세션이 다 들어간 비율을 결과 파일에서 다시 계산하면 85.0%로 낮아집니다.

셋째, 측정 지표가 최종 질의응답 정확도가 아니라 검색 재현율입니다. README 역시 이 때문에 Mem0나 Zep 등의 QA 정확도와 직접 비교하지 않는다고 명시해 두었습니다. hybrid\_v4 모드 또한 벤치마크 스크립트 내부 함수로 구현되어 있어 실제 제품의 `mempalace search` 명령과 동일한 점수를 보장하지는 않습니다. 제품 CLI 경로로 LongMemEval을 측정하는 실험은 이번 범위에서 제외했습니다.

## 장단점 정리

### 장점

- API 키, 외부 LLM, 상주 데몬 없이 동작합니다. CLI와 stdio MCP만으로 색인, 검색, wake-up이 모두 실행됐고, 모델 캐시를 받은 뒤에는 네트워크를 차단한 상태에서도 검색이 가능했습니다.
- 다국어 임베딩 모델을 지정하면 표현을 바꾼 한국어 질의도 찾아냅니다. 지금까지 Fieldbook에서 API 키 없이 검증한 에이전트 메모리 도구 가운데 처음 확인한 결과입니다.
- 벤치마크 재현성이 확실합니다. 데이터 파일 하나를 받아 명령 한 줄만 실행하면 3분 안에 동일한 점수와 문항별 결과 파일이 생성됩니다.
- 기본적인 입력 방어 장치가 갖춰져 있습니다. 형식이 맞지 않는 로그는 건너뛰고, 불러온 기억은 지시문이 아닌 참고 자료 태그로 감싸며, HTTP 서버는 Host와 Origin 헤더를 검증합니다.
- 훅 호출이 약 0.1초 만에 반환되고 실제 색인은 백그라운드에서 비동기로 처리됩니다.

### 아쉬운 점

- 기본 임베딩 모델이 영어 전용입니다. 한국어 세션을 다룬다면 처음부터 `embeddinggemma`로 초기화해야 하며, 중간에 모델을 변경하면 전체 색인을 다시 만들어야 합니다.
- 대표 벤치마크 수치가 제품 경로가 아닌 ChromaDB 기준선 측정값입니다. 서랍 분할이나 계층 메타데이터가 검색 품질에 기여하는 정도는 이 벤치마크로 확인할 수 없습니다.
- 지식 그래프와 room 세분화는 자동으로 채워지지 않으며 에이전트의 명시적 도구 호출이나 별도 LLM 연결이 필요합니다.
- 기능 범위가 과도하게 넓습니다. MCP 도구 47개, CLI 하위 명령 31개, 스토리지 백엔드 6종, 팀 서버, 에이전트 간 작업 전달 기능까지 한데 묶여 있어 초기 진입 시 필요한 기능만 고르기 번거롭습니다.
- `init` 실행 시 `--palace` 경로를 지정하면 전역 `config.json`의 기본 저장소 경로가 덮어써집니다. 테스트용 경로를 한 번 지정했다가 이후 명령의 기본 대상이 바뀌는 현상을 확인했습니다.

> **주의: 붙이기 전에 확인할 점**
>
> 원문을 그대로 저장하므로 세션 로그에 찍힌 비밀값도 마스킹 없이 들어갑니다. 합성 세션에 심어 둔 테스트용 AWS 키가 서랍 본문, 검색 결과, export 마크다운 파일에 모두 그대로 노출됐으며, 서랍 메타데이터에는 원본 로그의 절대 경로도 기록됩니다. chromadb 의존성으로 설치되는 onnxruntime 1.32.0은 기본 동작으로 HOME 하위 `Library/Application Support/Microsoft/DeveloperTools/.onnxruntime` 경로에 장치 ID와 이벤트 큐 파일을 생성합니다. 검색 1회마다 860바이트 이벤트가 1건씩 기록됐고 프로세스를 12초 유지하자 큐가 비워졌습니다. 바이너리 내부에는 `mobile.events.data.microsoft.com` 수집 주소가 포함되어 있습니다. 실제 외부 패킷 전송 여부까지는 확인하지 못했으나 `ORT_DISABLE_TELEMETRY=1` 환경 변수를 설정하면 이벤트 파일이 생성되지 않습니다. 기록된 이벤트 페이로드에는 기기 모델명이 들어 있었고 대화 원문은 포함되지 않았습니다.

## 활용 시나리오

### 지난 세션에서 의사결정 맥락 찾기

직접 검증한 방식입니다. 프로젝트별 세션 디렉터리를 `--wing` 옵션으로 묶어 색인해 두고 한국어 문장으로 검색하면 됩니다. 정확한 오류 메시지는 BM25가 잡고, 기억이 흐릿한 맥락 설명은 벡터 유사도가 보완합니다.

### 레거시 이관 규칙과 교체 이력 기록

일부 기능만 검증했습니다. 주문 목록 날짜 형식을 as-is와 동일한 YYYY.MM.DD로 유지한다는 규칙을 `mempalace_add_drawer`로 `decisions` room에 넣어 재검색을 확인했고, 라이브러리 교체 이력은 지식 그래프에 유효 기간과 함께 등록했습니다. 실제 작업 세션에서 에이전트가 이 도구를 스스로 적시에 호출하는지는 연결 실험을 하지 않았습니다.

### 세션 컴팩션 전 원문 자동 백업

구상 단계의 활용법입니다. PreCompact와 Stop 훅을 연결해 두면 긴 대화가 요약 압축되기 전에 원문 조각이 저장소에 백업됩니다. 합성 이벤트 입력으로 훅 동작은 확인했으나 실제 Claude Code 환경에 설치해 운영해 보지는 않았습니다.

### agentsview와 역할 분담

구상 단계의 조합입니다. 토큰 비용 집계와 전체 흐름 탐색은 agentsview 웹 화면에서 보고, 의미 기반의 과거 논의 검색만 MemPalace로 처리하는 방식입니다. 두 도구 모두 원본 세션 파일을 읽기 전용으로만 다루므로 충돌 없이 함께 쓸 수 있습니다.

## 결론

MemPalace의 핵심 동작은 대화 원문을 일정 길이로 잘라 로컬 벡터 저장소에 넣고 다국어 임베딩 모델로 검색하는 것입니다. 궁전 비유와 47개 부가 도구를 걷어 내면 이 단순한 구조가 남으며, 실제 한국어 세션 검색에서도 유효하게 작동했습니다. 로컬에서 한국어 작업 기록을 의미 단위로 다시 찾고 싶다면 도입을 검토할 만합니다. 다만 96.6% 벤치마크 수치만 보고 판단하기보다 본인 세션 로그 몇 개를 색인해 자주 쓰는 한국어 질의를 직접 넣어 보는 편이 정확합니다.

초기 확인은 아래 네 줄이면 충분합니다. 에이전트 설정 파일을 수정하는 등록 명령은 직접 실행하지 않고 예시로만 남깁니다.

```
uv tool install mempalace
export ORT_DISABLE_TELEMETRY=1 MEMPALACE_EMBEDDING_MODEL=embeddinggemma
mempalace mine ~/.claude/projects/<프로젝트 폴더> --mode convos --wing my_app
mempalace search "자꾸 로그인이 풀려요" --wing my_app

# 에이전트에 붙일 때 (이번에는 실행하지 않았어요)
claude mcp add mempalace-light -- mempalace-light-mcp
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Python 3.12.13(uv), mempalace 3.12.0, chromadb 1.5.9, onnxruntime 1.32.0 |
| 설치와 첫 실행 시간 | 설치 7.4초, 패키지 85개 및 가상환경 346MB, 첫 `mine` 실행 17.7초, 모델 79.3MB 다운로드 포함 |
| 라이선스와 스타 | MIT, 스타 60,811개, 포크 7,686개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/mempalace`, 87MB, develop 브랜치 b55134e |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/mempalace` 1.1GB: 가상환경 361MB, minilm 캐시 167MB, embeddinggemma 캐시 315MB, LongMemEval 데이터 272MB |
| 폴더 밖에 남은 파일 | 없음. 실제 HOME 아래에 `~/.mempalace`, `~/.config/mempalace`, `~/.cache/chroma`는 생성되지 않았고 uv 캐시만 증가했습니다. |
| 외부 네트워크 연결 | PyPI 패키지 설치, ChromaDB 기본 모델 저장소 minilm 다운로드, Hugging Face의 embeddinggemma 모델과 벤치마크 데이터 다운로드에 연결됐습니다. embeddinggemma는 실행할 때마다 Hugging Face에 메타데이터 확인 요청을 보내며 `HF_HUB_OFFLINE=1`을 설정하면 차단됩니다. onnxruntime 텔레메트리 동작은 본문 주의사항을 참고합니다. |
| 실행하지 않은 항목 | 외부 API 키가 필요한 LLM 재정렬 벤치마크, LoCoMo와 ConvoMem 및 MemBench, Ollama가 필요한 `init` 엔티티 정제와 `rooms` 및 `kg normalize`, 에이전트 설정을 변경하는 Claude Code 플러그인과 훅 설치, Docker 이미지, 나머지 스토리지 백엔드 5종 |

```
uv venv --python 3.12 venv && uv pip install --python venv/bin/python mempalace==3.12.0
# 아래는 모두 env -i HOME=<work>/home … 래퍼(scripts/mp.sh)로 실행
mempalace mine ~/.claude/projects/ --mode convos --wing shop_admin_fe
mempalace mine ~/.codex/sessions/ --mode convos --wing shop_admin_fe
mempalace status · export · search · wake-up · audit
MEMPALACE_EMBEDDING_MODEL=embeddinggemma mempalace --palace palace-gemma mine …
python scripts/eval.py            # 질의 18개 × 모델 2개
mempalace-mcp / mempalace-light-mcp   # stdio JSON-RPC: tools/list, search, kg_*, add_drawer, diary_*
mempalace hook run --hook stop|precompact|session-start|session-end --harness claude-code
mempalace sweep ~/.claude/projects/
mempalace serve --host 127.0.0.1 --port 37881 --read-only [--token …]
mempalace --palace palace-proj init sample-proj --no-llm --yes --auto-mine
curl -fsSL -o longmemeval_s_cleaned.json https://huggingface.co/datasets/xiaowu0162/longmemeval-cleaned/resolve/main/longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json
python benchmarks/longmemeval_bench.py longmemeval_s_cleaned.json --mode hybrid_v4 --held-out --split-file benchmarks/lme_split_50_450.json
```
