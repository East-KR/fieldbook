---
name: 2026-12-04-openviking
description: "원문 글: OpenViking, 가상 폴더 트리와 3단계 요약으로 관리하는 에이전트 기억. 문서, 기억, 스킬을 viking:// 가상 폴더 트리에 통합하고 폴더마다 다단계 요약을 유지하는 에이전트용 컨텍스트 데이터베이스입니다."
metadata:
  type: "article"
  title: "OpenViking, 가상 폴더 트리와 3단계 요약으로 관리하는 에이전트 기억"
  date: "2026-12-04"
  repo: "volcengine/OpenViking"
  tags: ["AI", "에이전트 메모리", "로컬 검색", "로컬 LLM"]
  reading_minutes: 18
  byline: "github.com/volcengine/OpenViking 읽는 데 18분 openviking 0.5.7 (PyPI), 레포 104af1b"
  human_page: "../../site/2026-12-04-openviking.html"
---

# OpenViking, 가상 폴더 트리와 3단계 요약으로 관리하는 에이전트 기억

문서, 기억, 스킬을 viking:// 가상 폴더 트리에 통합하고 폴더마다 다단계 요약을 유지하는 에이전트용 컨텍스트 데이터베이스입니다.

## 요약

에이전트가 참조하는 문서, 기억, 스킬을 `viking://` 가상 폴더 트리로 노출하고 폴더마다 다단계 요약을 생성해 두는 컨텍스트 데이터베이스입니다. API 키 없이 로컬 모델만으로 구동한 결과 3단계 요약, 경로 범위 검색, 마크다운 기억 추출까지 동작했으나 기본 내장 임베딩으로는 한국어 검색이 사실상 불가능했습니다.

**판정: 조건부 추천합니다** 문서 분량이 많고 에이전트에 저장된 지식을 사람이 눈으로 직접 확인해야 할 때 적합합니다. 한국어 문서를 다룬다면 임베딩을 다국어 모델로 교체하는 설정이 선행돼야 하며 요약에 드는 LLM 호출 비용과 AGPL-3.0 서버 라이선스 조건을 미리 검토해야 합니다.

### 동작 흐름

1. **문서 폴더 등록**: `ov add-resource` 명령으로 로컬 문서 폴더를 `viking://resources/` 경로 아래에 적재합니다.
2. **폴더별 요약 생성**: LLM이 각 파일과 폴더마다 단락 요약인 L0와 하위 안내서인 L1을 작성해 `.abstract.md`, `.overview.md`로 저장합니다.
3. **벡터 색인 구성**: 원문과 생성된 요약문을 임베딩 벡터로 변환해 로컬 벡터 저장소에 기록합니다.
4. **경로 범위 검색**: `ov find -u <폴더>`로 탐색 범위를 좁힌 뒤 요약을 먼저 확인하고 필요한 원문 L2만 열람합니다.
5. **대화 기억 추출**: 세션을 커밋하면 LLM이 대화에서 사용자 선호와 사실을 추려 마크다운 파일로 남깁니다.

### 벡터 저장소 내부를 파일시스템 트리로 가시화하는 구조

일반적인 에이전트 메모리 도구는 저장된 내용을 한눈에 파악하기 어렵습니다. 벡터 DB에 청크가 들어갔다는 사실만 알 수 있을 뿐 현재 에이전트가 어떤 지식을 보유하고 있는지는 검색 질의를 던져 봐야 간접적으로 확인됩니다.

OpenViking은 이 문제를 가상 파일시스템으로 해결합니다. 문서, 기억, 스킬을 모두 디렉터리와 마크다운 파일로 노출해 에이전트가 `ls`, `tree`, `read`, `find` 명령으로 탐색하게 만듭니다. Volcano Engine이 공개한 프로젝트이며 내장 로컬 임베딩과 Ollama `qwen3:8b`를 결합해 외부 API 키 없이 전 과정을 검증했습니다.

*[그림] 서버에 내장된 Web Studio 화면입니다. 적재한 폴더 트리와 frontend 폴더의 L0 및 L1 요약문이 함께 표시됩니다.*

### 표준 AGPL-3.0 본문과 달리 README 말미에만 적힌 포팅 제한 문구

저장소의 `LICENSE` 파일을 AGPL-3.0 공식 표준 본문과 대조한 결과 줄바꿈 위치와 단순 오탈자 외에 추가된 조항은 없었습니다. 프로젝트 전체 재작성 후 재배포 금지 및 타 프로그래밍 언어 포팅 시 Volcano Engine 사전 서면 허가 필수라는 문구는 오직 README의 License 절 마지막 문단에만 기재돼 있습니다.

해당 문구의 법적 효력은 별도 판단 영역이나 AGPL-3.0 제7조에는 추가 제한 조건을 제거할 수 있다는 규정이 포함돼 있으므로 코드를 포크해 다른 언어로 재구현할 계획이라면 법무 검토가 필요합니다. 수정 없이 그대로 설치해 운영하는 용도라면 일반적인 AGPL-3.0 서버와 동일하게 취급하면 됩니다.

**AGPL-3.0 적용 범위**

- 코어 서버, 웹 프런트엔드, VikingBot
- `LICENSE` 파일 본문에는 추가 조항 없음
- README 하단에만 재작성 및 언어 포팅 제한 명시

**Apache-2.0 적용 범위**

- Python, TypeScript, Go 클라이언트 SDK
- Rust 기반 CLI 도구 `ov`
- 코딩 에이전트 플러그인 및 예제 코드

### 문서 5개 적재에 LLM 호출 13회 소요 및 중단 큐 자동 복구

독립 가상환경에 `openviking[local-embed]`를 설치하는 데 1분 4초가 걸렸고 패키지 330개, 총 1.0GB가 구성됐습니다. 홈 디렉터리 오염을 막기 위해 격리된 임시 HOME에서 구동했으며 설정 파일에는 저장소 경로, 포트, 로컬 Ollama VLM 정보만 기입했습니다.

한국어 세 개, 영어 두 개로 구성된 가상 서점 프로젝트 문서 다섯 개를 적재했습니다. 트리 조회 시 폴더별 요약이 함께 출력됐으며 한국어 문서는 한국어로 요약됐습니다. 실행 도중 공용 Ollama 지연으로 마지막 요청이 타임아웃에 걸렸으나 서버 재기동 직후 디스크에 보존된 작업 큐가 이어서 완료됐습니다.

- 13 회: 파일 5개 및 폴더 8개 VLM 호출 수, 1회 측정
- 8,636 토큰: 문서 적재 단계 LLM 토큰 합계, 1회 측정
- 1.0 GB: 설치 직후 가상환경 용량, 패키지 330개

### 탐색 길잡이로 유용한 L1 요약과 소형 모델의 사실 왜곡 위험

`ov abstract`가 L0 단락 요약을, `ov overview`가 L1 구조 안내를, `ov read`가 L2 원문을 반환합니다. L1 요약에는 하위 경로별 `viking://` 주소와 한 줄 설명이 정리돼 있어 에이전트가 원문 전체를 열기 전에 탐색 대상을 좁히기 좋습니다.

다만 생성된 요약을 원문과 대조한 결과 사실 왜곡이 발견됐습니다. 원문 어디에도 없는 React 기반이라는 표현이 요약에 들어갔고 병합하지 않는다는 금지 규칙이 무시하지 않는다는 문장으로 바뀌었습니다. 로컬 8B 모델 1회 실행 결과이지만 최종 사실 확인은 반드시 L2 원문으로 수행해야 합니다.

*[그림] Web Studio에서 L2 원문을 열람한 화면으로 요약본이 아닌 원본 마크다운 파일 그대로 표시됩니다.*

### 정확한 경로 범위 제한 대비 중국어 기본 임베딩의 한국어 검색 실패

`ov find` 명령에 `-u` 플래그로 상위 폴더 URI를 지정하면 해당 경로 하위만 정확히 검색합니다. `backend` 경로로 제한하자 하위 문서 3건만 반환됐고 타 폴더 문서는 전혀 섞이지 않았습니다.

반면 검색 순위는 기본 임베딩 모델인 `bge-small-zh-v1.5-f16`의 한계가 뚜렷했습니다. 중국어 전용 모델이어서 한국어 질의 8개 모두 동일한 문서를 1위로 올렸고 한국어 문서 간 유사도 점수가 내용과 무관하게 0.86~0.90 구간에 뭉쳤습니다. 임베딩 모델만 다국어 `bge-m3`로 교체해 동일 질의를 재실행하자 12개 전부가 정확한 정답 문서를 1위로 찾았습니다.

내장 로컬 공급자는 중국어 모델 하나만 고정 지원하므로 다국어 임베딩을 쓰려면 Ollama나 별도 OpenAI 호환 임베딩 서버를 연결해야 합니다.

- 4 / 12 1위: 기본 bge-small-zh 모델 정답 1위 수, 1회 측정
- 12 / 12 1위: 다국어 bge-m3 교체 후 동일 질의 1위 수, 1회 측정
- 0 / 4 1위: 기본 모델의 한영 교차 질의 정답 수

### 세션 커밋으로 생성되는 마크다운 기억 파일과 공백 경로 버그

네 마디 분량의 가상 대화를 세션에 넣고 커밋하자 `memories/preferences/user/코드 스타일.md` 파일이 생성됐습니다. pnpm 단독 사용, Vitest 테스트 같은 규칙 네 줄이 목록으로 정리됐고 세션 폴더에 원본 대화와 `memory_diff.json`이 함께 남아 기억 변경 이력을 추적할 수 있습니다.

추출 비용은 적지 않아 짧은 네 마디 커밋 한 번에 프롬프트만 11,735토큰이 소모됐습니다. 아울러 CLI 쓰기 명령으로 해당 파일에 내용을 덧붙이자 공백이 밑줄로 치환된 `코드_스타일.md`가 별도 파일로 생성됐으므로 자동 추출된 한글 제목 파일을 수동 편집할 때는 경로 변화를 확인해야 합니다.

- 78.8 초: 메시지 4개 세션 커밋 소요 시간, 1회 측정
- 12,109 토큰: 단일 세션 커밋에 소모된 총 LLM 토큰
- 1 개: 추출 완료 후 생성된 마크다운 기억 파일 수

### 사용자 홈 설정을 일괄 변경하는 원격 에이전트 설치 스크립트

`curl -fsSL https://openviking.ai/install | bash` 명령은 직접 실행하지 않고 스크립트 원문만 내려받아 분석했습니다. 시스템에 감지된 모든 코딩 에이전트에 플러그인을 일괄 설치하는 동작이 기본값이며 `--yes` 옵션을 주면 확인 없이 즉시 반영합니다.

내려받은 부트스트랩 스크립트 상단에는 사용자 요청이 있었다면 사전 점검 절차를 건너뛰어도 된다고 AI 에이전트에 안내하는 전용 주석이 들어 있었습니다. 설치를 에이전트에 위임하지 말고 사람이 직접 스크립트를 확인한 뒤 `--harness` 옵션으로 대상 에이전트만 지정해 실행하기를 권합니다.

1. **부트스트랩 124줄**: `openviking.ai/install`에서 1차 수신
2. **본 설치기 4,384줄**: 공식 문서 사이트에서 본체 다운로드 후 실행
3. **홈 디렉터리 변경**: 감지된 에이전트들의 훅, MCP, 플러그인 설정 수정

- Claude Code: 플러그인 등록 및 `~/.claude/settings.json` 자동 업데이트, statusline 추가
- Codex: 플러그인 등록 및 `~/.codex/config.toml` 플러그인 훅 활성화
- Cursor: `~/.cursor/hooks.json`, `mcp.json`, `rules`, `skills` 경로 파일 생성
- 전역 CLI: `npm install -g @openviking/cli` 실행

### 검증 결과

**된 것**

- 외부 API 키 없이 내장 임베딩과 로컬 Ollama만으로 문서 적재 및 자동 요약 완주
- L0, L1, L2 3단계 계층 조회와 내장 Web Studio 트리 시각화 확인
- 상위 폴더 URI 지정 기반의 정확한 하위 범위 검색
- 세션 커밋을 통한 마크다운 기억 파일 추출 및 변경 이력 diff 보존

**안 된 것과 아쉬운 점**

- 기본 중국어 임베딩 상태의 한국어 검색 실패, 12개 질의 중 4개만 1위
- 로컬 8B 모델 요약 과정에서 원문에 없는 기술 스택 명칭 혼입
- 공백이 포함된 한글 기억 파일에 CLI로 추가 기록 시 밑줄 이름의 별도 파일 생성
- 실제 코딩 에이전트 플러그인 연동과 공식 벤치마크 재현은 미실행

### 적합한 상황

**적합한 경우**

- 참조 문서가 많아 폴더 단위 요약 길잡이와 범위 제한 검색이 필요한 팀
- 에이전트가 축적한 기억을 마크다운 파일로 직접 읽고 검수하려는 환경
- 다국어 임베딩 엔드포인트를 별도로 띄워 연결할 수 있는 환경

**맞지 않는 경우**

- 가벼운 세션 간 대화 기억 정도만 필요한 개인 개발 환경
- 문서 등록과 커밋마다 발생하는 다수의 LLM 토큰 비용이 부담스러운 경우
- 내부 정책상 AGPL-3.0 라이선스 서버 운영이 제한되는 조직

### 활용 시나리오

- **대규모 팀 문서를 에이전트가 단계적으로 탐색하게 할 때** [직접 확인]: 개발 규칙과 API 명세를 폴더 구조대로 적재해 에이전트가 L1 안내서를 보고 필요한 하위 문서만 열게 했습니다. 한국어 문서는 다국어 임베딩 연결이 필수입니다.
- **단일 서버 안에서 프로젝트별 검색 범위를 격리할 때** [직접 확인]: 여러 서비스 문서를 한 서버에 모아 두고 `-u` 옵션으로 현재 작업 중인 폴더만 검색하게 합니다. 타 폴더 문서가 섞이지 않는 동작을 직접 확인했습니다.
- **에이전트가 추출한 장기 기억을 사람이 주기적으로 검수할 때** [아이디어]: 기억 결과가 일반 마크다운 파일과 diff 로그로 남으므로 오인식된 규칙을 사람이 직접 수정하는 운영 흐름을 구성할 수 있으며 Studio 편집 기능은 미검증 상태입니다.
- **코딩 에이전트의 세션 간 자동 기억 저장소로 붙일 때** [아이디어]: 공식 문서 기준 플러그인 설치 시 매 프롬프트마다 기억을 주입하고 턴 종료 시 대화를 커밋합니다. 로컬 에이전트 설정 보호를 위해 실제 연결은 수행하지 않았습니다.

### 설치 전 확인 사항

- [높음] 원격 설치 스크립트가 사용자 홈 디렉터리의 에이전트 설정 파일들을 직접 수정하며 스크립트 내부에 AI 에이전트가 사전 확인을 생략하도록 유도하는 주석이 포함돼 있습니다.
- [중간] README 하단에 전체 재작성 재배포 금지 및 타 언어 포팅 시 서면 허가 필수 문구가 적혀 있으나 실제 `LICENSE` 파일 본문에는 해당 조항이 없습니다.
- [중간] 기본 내장 임베딩 모델인 `bge-small-zh-v1.5-f16`은 한국어 문서 의미를 구분하지 못하므로 다국어 모델 교체가 필수입니다.
- [낮음] 서버 기동 기본값이 인증 없는 `dev` 모드이므로 로컬 루프백인 127.0.0.1 외부로 포트를 열기 전에 반드시 인증 설정을 활성화해야 합니다.

### 시작 명령

서버 단독 동작과 다국어 검색 품질을 먼저 확인한 뒤 에이전트 플러그인 연결을 검토하는 편이 안전합니다.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "openviking[local-embed]"
# ~/.openviking/ov.conf 에 vlm(과 다국어 embedding)을 적은 뒤
venv/bin/openviking-server doctor
venv/bin/openviking-server --host 127.0.0.1 --port 1933
venv/bin/ov add-resource ./docs --to viking://resources/docs --wait
```

## 세 줄 요약

- OpenViking은 에이전트가 참조할 지식을 `viking://` URI 기반 폴더 트리로 노출하는 서버입니다. 각 폴더에 단락 요약인 L0와 하위 안내서인 L1을 미리 생성해 두고 원문인 L2는 필요할 때만 열람하며 검색 범위도 특정 폴더 하위로 제한할 수 있습니다.
- 외부 API 키 없이 내장 로컬 GGUF 임베딩과 Ollama `qwen3:8b` 모델만으로 검증했습니다. 문서 5개 적재에 LLM 호출 13회와 8,636토큰이 소모됐으며 3단계 요약 조회, 폴더 범위 검색, 마크다운 기억 파일 추출까지 모두 동작했습니다. 다만 기본 임베딩 모델인 `bge-small-zh-v1.5-f16`은 한국어 관련 질의 12개 중 4개만 정답을 1위로 찾았고 임베딩만 다국어 `bge-m3`로 교체하자 12개 전부가 1위로 올라왔습니다.
- 코어 서버 라이선스는 AGPL-3.0입니다. 실제 `LICENSE` 파일 본문에는 별도 추가 조항이 없으며 전체 재작성 재배포 금지와 타 언어 포팅 시 서면 허가 문구는 README 마지막 문단에만 기재돼 있습니다. 한국어 문서를 다룰 계획이라면 시작 단계부터 다국어 임베딩 모델을 연결해야 합니다.

여러 에이전트 메모리 도구를 검증하면서 공통으로 겪은 불편함은 저장소 내부 가시성 부족이었습니다. 벡터 저장소에 청크가 적재됐다는 사실만 보일 뿐 현재 에이전트가 어떤 맥락을 알고 있는지는 직접 검색어를 던져 보기 전까지 파악하기 어렵습니다.

OpenViking은 이 문제를 가상 파일시스템 은유로 풀어냅니다. 문서, 대화 기억, 스킬을 모두 폴더와 파일 계층으로 노출해 에이전트가 `ls`, `tree`, `read`, `find` 명령으로 탐색하게 설계됐습니다. 바이트댄스 산하 클라우드 부문인 Volcano Engine이 공개했으며 GitHub 스타 약 4만 3천 개를 기록하고 있습니다.

초기 후보 검토 당시에는 외부 상용 모델 키가 필수인 것으로 보여 보류했으나 이번에는 임베딩에 내장 로컬 모델을 쓰고 요약 및 기억 추출에 로컬 Ollama를 연결해 키 없이 끝까지 실행했습니다. 아울러 논란이 된 라이선스 추가 제한 문구도 실제 파일 원문과 대조해 확인했습니다.

## 가상 폴더 트리와 L0, L1, L2 3단계 요약 구조

OpenViking 서버를 기동하면 `viking://` 스킴으로 시작하는 가상 파일시스템이 열립니다. `viking://resources/` 아래에는 사용자가 등록한 문서와 코드가, `viking://user/default/memories/` 아래에는 세션 대화에서 추출한 기억이, `skills/` 아래에는 에이전트 스킬이 배치되며 로컬 디스크 작업 폴더 내부에도 동일한 디렉터리와 마크다운 파일 구조로 저장됩니다.

구조의 핵심은 폴더마다 자동 생성되는 요약 파일입니다. 문서를 적재하면 LLM이 각 폴더에 `.abstract.md`와 `.overview.md`를 작성합니다. 전자가 한 문단 분량의 L0 요약이고 후자가 하위 항목 설명을 담은 L1 안내서이며 실제 원본 파일이 L2에 해당합니다. 에이전트는 가벼운 L0와 L1만 먼저 훑어 관련 폴더를 좁힌 뒤 꼭 필요한 L2 원문만 읽어 컨텍스트 소모를 줄입니다.

*[그림] 서버에 기본 내장된 Web Studio 화면입니다. 적재한 폴더 트리와 frontend 폴더의 L0 및 L1 요약문이 표시되며 요약 텍스트는 로컬 qwen3:8b 모델이 작성한 결과입니다.*

전체 구성은 단일 백엔드 서버와 다중 클라이언트로 나뉩니다. `openviking-server` 프로세스가 REST HTTP API, MCP 엔드포인트, Web Studio 화면을 함께 서빙하고 `ov` CLI가 여기에 접속합니다. 기동 로그 기준 MCP 서버에는 `find`, `read`, `tree`, `remember`, `forget`을 포함해 총 28개 도구가 등록됩니다.

구동에는 벡터 검색용 임베딩 모델과 요약 및 기억 추출을 담당할 VLM 두 가지 모델이 필요합니다. 임베딩 설정을 비워 두면 내장 로컬 모델이 자동 선택되며 VLM 공급자는 Volcengine, OpenAI, Codex OAuth, Ollama 중에서 고를 수 있어 이번 검증에서는 Ollama를 지정했습니다.

## LICENSE 원문과 README 추가 문구 대조

사전 조사 기록에 AGPL 외 별도 제한 조항이 있다는 메모가 있어 라이선스 원문부터 대조했습니다. 확인 결과 저장소 루트의 `LICENSE` 파일 자체에는 어떠한 추가 제한 조항도 들어 있지 않았습니다.

GitHub가 제공하는 AGPL-3.0 표준 전문과 줄 끝 공백을 제거해 비교한 결과 차이는 줄바꿈 위치와 단순 오탈자 몇 곳뿐이었습니다. `provided provided`처럼 단어가 중복되거나 `makes it unnecessary`가 `makes the unnecessary`로 적힌 수준이며 조항이 추가되거나 삭제된 부분은 없었습니다.

문제가 된 추가 제한 문구는 README 파일의 License 절 맨 마지막 문단에만 존재하며 원문은 아래와 같습니다.

*실행 결과*

```
Please also note: any wholesale rewriting and subsequent re-open-sourcing of
this project is prohibited; any request to translate all or a substantial
portion of the project code into another coding language requires prior
written authorization from Volcano Engine. For permission requests, please
contact the Volcano Engine team — see Community & Contributing for contact
channels.
```

요지는 두 가지입니다. 프로젝트 전체를 재작성해 다시 오픈소스로 배포하는 행위를 금지한다는 점과 소스 코드 전부 또는 상당 부분을 다른 프로그래밍 언어로 포팅하려면 Volcano Engine의 사전 서면 허가를 받아야 한다는 점입니다.

해당 문구의 법적 구속력 여부는 단정할 수 없으나 도입 검토 시 참고할 객관적 사실은 두 가지입니다. 첫째, 이 문구가 `LICENSE`, `LICENSING.md`, `pyproject.toml` 어디에도 없고 README에만 적혀 있으며 `pyproject.toml`에도 표준 `license = "AGPL-3.0"`만 선언돼 있다는 점입니다. 둘째, AGPL-3.0 본문 제7조에 명시된 추가 제한 조건 처리 규정입니다.

*실행 결과*

```
If the Program as you received it, or any part of it, contains a notice
stating that it is governed by this License along with a term that is a
further restriction, you may remove that term.
```

따라서 코드를 포크해 다른 언어로 재구현할 계획이 있다면 사전 법무 검토가 필수입니다. 반면 원본 서버를 그대로 설치해 내부에 띄워 쓰는 환경이라면 표준 AGPL-3.0 서버와 동일하게 서버 코드를 수정해 네트워크로 서비스할 때만 소스 공개 의무가 발생하는 구조로 이해하면 됩니다.

아울러 `LICENSING.md` 기준 저장소 전체가 AGPL인 것도 아닙니다. 코어 서버, 프런트엔드, VikingBot만 AGPL-3.0이고 각 언어 SDK, Rust CLI, 에이전트 플러그인, 예제 코드는 모두 Apache-2.0으로 분리돼 있어 사용자 애플리케이션에서 SDK로 서버를 호출하는 클라이언트 코드는 Apache-2.0 범위만 따릅니다.

## 로컬 격리 환경 구축 및 기능별 실측 결과

단일 MacBook에서 모든 구성 요소를 로컬로 실행했습니다. 패키지는 작업 폴더 내부 가상환경에 설치했고 설정과 캐시가 실제 사용자 홈에 남지 않도록 임시 HOME 경로를 지정했습니다. 외부 에이전트 계정 로그인은 일절 사용하지 않았으며 실험에 투입한 문서와 대화는 모두 직접 창작한 가상 데이터입니다.

### 가상환경 설치와 수동 설정 파일 구성

공식 README는 전역 설치 명령인 `uv tool install openviking` 실행 후 대화형 마법사 `openviking-server init`을 안내합니다. 이번 검증에서는 전역 환경 변경을 피하기 위해 폴더 내부 가상환경에 설치하고 설정 파일도 직접 작성했으며 로컬 임베딩 구동을 위해 `local-embed` 선택 의존성을 함께 지정했습니다.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "openviking[local-embed]"
```

설치 완료까지 1분 4초가 걸렸고 총 330개 패키지가 설치돼 가상환경 크기가 1.0GB에 달했습니다. `llama-cpp-python`이 로컬에서 소스 컴파일되고 Volcengine 전용 클라우드 SDK 묶음까지 기본 의존성으로 함께 설치돼 순수 로컬 용도로는 무거운 편입니다.

설정 파일인 `~/.openviking/ov.conf`에는 데이터 저장 경로, 바인딩 포트, VLM 연결 정보만 기입했습니다. `embedding` 항목을 비워 두면 내장 로컬 모델이 자동 활성화되며 VLM 블록은 초기화 마법사 소스가 Ollama 선택 시 생성하는 기본 템플릿을 그대로 따랐습니다.

```
{
  "storage": {"workspace": "~/Desktop/Dev/OSS/work/openviking/data"},
  "server": {"host": "127.0.0.1", "port": 37911},
  "vlm": {
    "provider": "litellm",
    "model": "ollama/qwen3:8b",
    "api_key": "no-key",
    "api_base": "http://127.0.0.1:11434",
    "temperature": 0.0,
    "max_retries": 2,
    "extra_request_body": {"num_ctx": 32768, "think": false}
  }
}
```

여기서 `num_ctx` 확장과 `think: false` 지정은 필수입니다. 마법사 소스 주석을 확인하면 기억 추출 시스템 프롬프트 길이만 약 5,000토큰이어서 Ollama 기본값인 4,096토큰 상태에서는 입력 대화가 경고 없이 잘려 나가고 추론 모드가 켜져 있으면 본문 대신 추론 토큰만 생성하다 멈춘다고 명시돼 있습니다. 마법사 기본값은 16384이나 로컬 공유 인스턴스 조건에 맞춰 32768로 높여 설정했습니다.

사전 상태 점검 명령인 `openviking-server doctor` 실행 결과 모든 항목이 정상 통과했습니다.

*실행 결과*

```
  Python:         PASS  3.12.13 (>= 3.10 required)
  Native Engine:  PASS  variant=native
  Authentication: PASS  dev: 1 passed, 0 warned, 0 failed
  Embedding:      PASS  local/bge-small-zh-v1.5-f16 (will auto-download during startup initialization)
  VLM:            PASS  litellm/ollama/qwen3:8b
  Ollama:         PASS  running at 127.0.0.1:11434

  All checks passed.
```

서버 최초 기동 시 Hugging Face에서 기본 임베딩 모델을 내려받아 `~/.cache/openviking/models` 경로에 저장합니다. 마법사 안내 문구에는 약 24MB로 적혀 있으나 실제 수신된 파일 크기는 47,886,240바이트였습니다. 서버 인증은 키 검사 없이 열려 있는 `dev` 모드가 기본값이므로 로컬 루프백인 127.0.0.1에 바인딩된 상태에서만 그대로 써야 합니다.

### 한영 혼용 문서 폴더 적재와 큐 복구 확인

가상 온라인 서점인 달빛서점의 내부 개발 문서 다섯 개를 작성해 투입했습니다. `frontend/` 경로에는 한국어 배포 가이드와 접근성 점검표 및 영어 컴포넌트 규칙을 두었고 `backend/` 경로에는 한국어 API 오류 코드 표와 영어 DB 마이그레이션 문서를 배치했으며 전체 용량은 3,165바이트입니다.

```
ov add-resource ./sample/moonlight-books --to viking://resources/moonlight-books --wait
ov tree viking://resources/moonlight-books -L 4
```

*실행 결과*

```
backend/
  backend 디렉토리는 달빛서점 프로젝트의 백엔드 관련 자료를 담고 있는 폴더로, 주요 구성 요소로는
  API 오류 코드와 데이터베이스 마이그레이션 가이드가 포함되어 있습니다. api-오류-코드 디렉토리...
  api-오류-코드/
    이 디렉토리는 달빛서점 API의 오류 코드와 관련된 HTTP 상태 코드를 설명하는 문서를 포함하고
    있습니다. 문서는 주요 오류 코드 목록과 재고 부족 오류에 대한 추가 설명을 제공하며, 각 오류...
    api-오류-코드.md                        630 B
  database-migrations/
    The **database-migrations** directory contains a single file, **database-migrations.md**, which
    serves as a reference guide f...
    database-migrations.md                  517 B

frontend/
  frontend 디렉토리는 React 기반 웹 프런트엔드 개발에 관련된 다양한 가이드와 문서를 포함한
  디렉토리입니다. 이곳에는 React 컴포넌트 개발에 대한 최선의 실천 방법을 설명한...
  component-conventions/
    …
  배포-가이드/
    이 디렉토리는 달빛서점 웹 프런트엔드의 배포 절차와 관리 방법을 안내하는 가이드 문서를 포함하고
    있습니다. 문서는 배포 전 확인, 배포 순서, 되돌리기 등 주요 섹션으로 구성되어 있으며, 각 단계...
    배포-가이드.md                          855 B
  접근성-점검/
    …
```

적재 완료 후 트리를 조회하면 폴더마다 생성된 요약이 함께 출력됩니다. 한국어 문서는 한국어로, 영어 문서는 영어로 요약됐고 개별 파일 하나도 동명의 상위 폴더로 한 겹 감싸여 관리되는 구조가 확인됩니다. 단일 적재 작업에 파일 5개와 폴더 8개 분량으로 VLM 호출 13회, 총 8,636토큰이 소모됐고 임베딩 호출은 23회 발생했습니다.

소요 시간은 공유 런타임 경합 변수가 있었습니다. 첫 시도에서는 VLM 호출 12회가 1분 안에 처리된 뒤 마지막 1회가 10분 타임아웃까지 대기하다 멈췄습니다. 다른 작업과 함께 쓰던 로컬 Ollama에서 요청 간 `num_ctx` 값이 다를 때마다 모델을 메모리에서 내렸다 다시 적재하느라 큐가 밀린 것이 원인이었습니다. 컨텍스트 크기를 타 작업과 동일한 32768로 통일하고 서버를 재시작하자 디스크 큐에 남아 있던 작업이 이어서 실행돼 약 2분 45초 만에 마무리됐습니다.

이 과정에서 서버 프로세스가 비정상 종료되더라도 미완료 처리 큐가 디스크에 영속화돼 있어 재기동 시 자동 재개된다는 점을 확인했습니다. 다만 상위 폴더 요약은 처음부터 다시 계산했습니다.

### L0, L1, L2 3단계 조회와 요약 왜곡 점검

세 계층은 각각 전용 CLI 명령과 일대일로 대응해 `ov abstract`가 L0, `ov overview`가 L1, `ov read`가 L2 원문을 출력합니다.

```
ov abstract viking://resources/moonlight-books/frontend
```

*실행 결과*

```
frontend 디렉토리는 React 기반 웹 프런트엔드 개발에 관련된 다양한 가이드와 문서를 포함한 디렉토리입니다. 이곳에는 React 컴포넌트 개발에 대한 최선의 실천 방법을 설명한 **component-conventions.md** 파일, 웹 애플리케이션 배포 절차와 관리 방법을 안내하는 **배포-가이드**, 그리고 웹 접근성 검사 항목을 정리한 **접근성-점검** 디렉토리가 포함되어 있습니다.
```

```
ov overview viking://resources/moonlight-books/frontend
```

*실행 결과*

```
# frontend

frontend 디렉토리는 React 기반 웹 프런트엔드 개발에 관련된 다양한 가이드와 문서를 포함한 디렉토리입니다. … 이 문서들은 React 개발자와 웹 개발자, 디자이너를 대상으로 하여, 일관성 있는 코드 작성, 안정적인 배포 프로세스, 그리고 웹 접근성 기준 준수를 위한 실용적인 가이드를 제공합니다.

## Directory navigation

- [component-conventions](viking://resources/moonlight-books/frontend/component-conventions): The **component-conventions** directory contains a single file, …
- [배포-가이드](viking://resources/moonlight-books/frontend/배포-가이드): 이 디렉토리는 달빛서점 웹 프런트엔드의 배포 절차와 관리 방법을 안내하는 가이드 문서를 포함하고 있습니다. … 배포 순서는 브랜치 생성, 스테이징 배포, 카나리 배포, 전체 배포 순으로 진행됩니다.
- [접근성-점검](viking://resources/moonlight-books/frontend/접근성-점검): 접근성-점검은 웹 접근성 검사 점검 항목을 정리한 가이드 문서로, … 자동 검사는 axe 도구를 사용하며, 심각도가 serious 이상인 문제는 무시하지 않습니다. …

## Access guide

Read the file directly when its location is known; otherwise search within this directory first. …
```

```
ov read "viking://resources/moonlight-books/frontend/배포-가이드/배포-가이드.md"
```

*실행 결과*

```
# 프런트엔드 배포 가이드

달빛서점 웹 프런트엔드는 매주 화요일과 목요일 오후 2시에 배포해요.

## 배포 전 확인

- `pnpm test`와 `pnpm lint`가 모두 통과해야 해요.
…
```

실제 탐색에서는 L1 요약의 활용도가 높았습니다. 하위 항목마다 `viking://` 전체 경로와 핵심 요약 한 줄이 정리돼 있어 에이전트가 이 문서만 읽고 다음 탐색 경로를 고르기에 적합합니다.

반면 요약문을 원본 문서와 대조하자 소형 모델 특유의 환각과 의미 반전이 확인됐습니다. 원본 어디에도 React라는 단어가 없는데 요약문에 React 기반이라는 서술이 세 차례나 들어갔고 접근성 문서의 serious 이상 결함 발견 시 병합하지 않는다는 규칙이 무시하지 않는다는 표현으로 뒤바뀌었습니다. 로컬 8B 모델 1회 생성 결과여서 대형 모델을 쓰면 줄어들 수 있으나 왜곡된 요약문이 벡터 색인에도 그대로 포함되므로 최종 사실 판단은 반드시 L2 원문으로 검증해야 합니다.

*[그림] Web Studio에서 L2 원문을 조회한 화면입니다. 상단에 편집용 Edit 버튼이 제공되며 우측 Agent 채팅 창은 서버 기동 시 --with-bot 플래그를 주어야 활성화됩니다.*

### 폴더 URI 지정 기반의 하위 범위 검색

벡터 의미 검색은 `ov find` 명령이 담당하며 `-u` 옵션에 폴더 URI를 넘기면 탐색 대상을 해당 하위 트리로 한정합니다. 장바구니 최대 수량 제한을 묻는 동일 질의를 전체 범위, `frontend` 범위, `backend` 범위로 나누어 실행했으며 실제 정답은 `backend` 폴더의 API 오류 코드 문서에 적혀 있습니다.

```
ov find "장바구니에 책을 몇 권까지 담을 수 있나요" -n 5
ov find "장바구니에 책을 몇 권까지 담을 수 있나요" -u viking://resources/moonlight-books/backend -n 5
```

*실행 결과*

```
# 범위 없음
1. resource · Level 2 · score 0.898
   viking://resources/moonlight-books/frontend/접근성-점검/접근성-점검.md
2. resource · Level 2 · score 0.893
   viking://resources/moonlight-books/frontend/배포-가이드/배포-가이드.md
3. resource · Level 0 · score 0.879
   viking://resources/moonlight-books/frontend/접근성-점검/.abstract.md
4. resource · Level 0 · score 0.879
   viking://resources/moonlight-books/frontend/배포-가이드/.abstract.md
5. resource · Level 2 · score 0.878
   viking://resources/moonlight-books/backend/api-오류-코드/api-오류-코드.md

# -u …/backend (3건)
1. Level 2 · 0.878  …/backend/api-오류-코드/api-오류-코드.md
2. Level 0 · 0.876  …/backend/api-오류-코드/.abstract.md
3. Level 0 · 0.869  …/backend/.abstract.md
```

경로 필터링 자체는 정확했습니다. `backend`로 범위를 좁히자 하위 항목 3건만 반환됐고 `frontend`로 좁혔을 때는 백엔드 문서가 한 건도 섞이지 않았습니다. 기본 검색 결과에는 L2 원문뿐 아니라 폴더의 L0 요약도 함께 순위에 포함되며 `-L 2` 플래그를 추가하면 원문만 추려 볼 수 있습니다.

문제는 기본 임베딩의 유사도 변별력이었습니다. 경로 제한 없이 전체를 검색하자 실제 정답 문서는 5위로 밀려나고 무관한 접근성 점검표가 1위에 올랐으며 상위권 점수 모두가 0.878~0.898 좁은 구간에 몰려 있었습니다. 범위를 좁혔을 때 정답이 1위가 된 이유는 의미 매칭이 정확해서가 아니라 경쟁 문서가 필터로 제외됐기 때문입니다.

### 기본 임베딩과 다국어 bge-m3의 한국어 검색 비교

내장 기본 모델인 `bge-small-zh-v1.5-f16`은 명칭 그대로 중국어 전용 모델이며 내부 소스 코드를 보면 검색 질의 앞에 중국어 지시문인 `为这个句子生成表示以用于检索相关文章：` 문자열을 강제로 덧붙여 인코딩합니다. 한국어 환경의 실제 성능을 확인하기 위해 본문 어휘를 다른 표현으로 바꾼 패러프레이즈 질의 12개를 작성해 원본 문서 5개 중 정답이 몇 위에 오르는지 집계했습니다.

| 질의 언어 → 문서 언어 | 개수 | 기본 bge-small-zh 1위 달성 | 교체한 bge-m3 1위 달성 |
| --- | --- | --- | --- |
| 한국어 → 한국어 | 6 | 2 | 6 |
| 한국어 → 영어 | 2 | 0 | 2 |
| 영어 → 영어 | 2 | 2 | 2 |
| 영어 → 한국어 | 2 | 0 | 2 |
| 합계 | 12 | 4 | 12 |

세부 로그를 확인하면 기본 모델의 한국어 처리 상태는 표 수치보다 더 심각합니다. 한국어로 던진 질의 8개 전부에서 똑같이 접근성 점검 문서가 1위로 반환됐기 때문입니다.

*실행 결과*

```
ko>ko | rank 3 | top 0.898 접근성-점검 | expected 0.878 api-오류-코드 | 장바구니에 책을 몇 권까지 담을 수 있나요
ko>ko | rank 3 | top 0.875 접근성-점검 | expected 0.858 api-오류-코드 | 품절된 책은 화면에 어떻게 표시하나요
ko>ko | rank 2 | top 0.890 접근성-점검 | expected 0.885 배포-가이드 | 운영 배포는 무슨 요일 몇 시에 하나요
ko>ko | rank 2 | top 0.892 접근성-점검 | expected 0.888 배포-가이드 | 문제가 생기면 이전 버전으로 언제 되돌리나요
ko>ko | rank 1 | top 0.880 접근성-점검 | expected 0.880 접근성-점검 | 글자색과 배경색 대비 기준은 얼마인가요
ko>ko | rank 1 | top 0.889 접근성-점검 | expected 0.889 접근성-점검 | 시각장애인용 화면 낭독기로 무엇을 확인하나요
ko>en | rank 4 | top 0.878 접근성-점검 | expected 0.647 database-migrations | 야간 백업은 며칠 동안 보관하나요
ko>en | rank 4 | top 0.887 접근성-점검 | expected 0.639 component-conventions | 컴포넌트 스타일은 어떤 방식으로 작성하나요
en>en | rank 1 | top 0.718 database-migrations | expected 0.718 database-migrations | how long are nightly backups kept
en>en | rank 1 | top 0.802 component-conventions | expected 0.802 component-conventions | how should components fetch server data
en>ko | rank 4 | top 0.702 api-오류-코드 | expected 0.695 배포-가이드 | what day of the week do we deploy
en>ko | rank 5 | top 0.733 component-conventions | expected 0.663 접근성-점검 | minimum color contrast ratio for text
top-1 4/12, top-3 8/12
```

한국어 대 한국어 항목에서 기록된 정답 2건 역시 우연히 실제 정답이 접근성 문서였던 질문들뿐입니다. 중국어 전용 모델 입장에서 한글 문장은 의미 구분 없이 모두 비슷한 문자열로 처리돼 한국어 문서 점수는 일제히 0.86~0.90 구간에 뭉치고 영어 문서는 0.64 부근으로 떨어져 내용 대신 문자 체계만 구분하는 상태였습니다.

원인을 분리하기 위해 임베딩 모델만 다국어 `bge-m3`로 교체한 두 번째 서버 인스턴스를 띄워 동일한 문서와 질의 12개를 실행한 결과 12건 전부가 정확히 1위에 올랐으며 한국어 질의로 영어 문서를 찾거나 영어 질의로 한국어 문서를 찾는 교차 검색도 모두 성공했습니다.

다만 실무 적용 시 한 가지 제약이 따릅니다. 내장 `local` 공급자 코드에는 모델 목록이 `bge-small-zh-v1.5-f16` 하나로 하드코딩돼 있어 임의의 로컬 GGUF 파일을 직접 지정할 수 없습니다. 다국어 모델을 연결하려면 Ollama나 별도 OpenAI 호환 임베딩 서버를 띄워야 합니다. 초기 시도에서는 공용 Ollama의 `bge-m3`를 연결했으나 큐 적체로 임베딩 요청이 13분 이상 지연돼 동일한 `bge-m3` GGUF 파일을 `llama-cpp-python`으로 로드해 `/v1/embeddings` 엔드포인트만 서빙하는 25줄 분량의 경량 서버를 띄우고 `provider: "openai"` 설정으로 측정했습니다. 문서 5개, 질의 12개 규모의 1회 실험 결과라는 점도 함께 밝혀 둡니다.

공식 문서 기준 기본 벡터 검색은 밀집 벡터만 사용하며 희소 벡터나 하이브리드 검색은 Volcengine 클라우드 임베딩 사용 시에만 활성화되고 내장 BM25 대체 경로도 없습니다. 정확한 식별자나 키워드 매칭이 필요할 때는 별도 명령인 `ov grep`을 호출해야 합니다.

### 세션 대화 커밋을 통한 마크다운 기억 추출과 편집 주의점

장기 기억은 대화 세션을 커밋하는 시점에 추출됩니다. 새 세션을 열고 pnpm 단독 사용, Vitest 기반 테스트, 짧은 한국어 커밋 메시지 선호, 당일 완료한 장바구니 50권 제한 문구 작업 네 마디를 입력한 뒤 커밋을 실행했습니다.

```
ov session new
ov session add-messages <session-id> '[{"role":"user","content":"…"}, …]'
ov session commit <session-id>
```

*실행 결과*

```
"status":"completed", "processing_seconds":78.76966285705566,
"memories_extracted":{"memory_write":1},
"effective_memory_types":["entities","events","preferences","profile"],
"token_usage":{"llm":{"prompt_tokens":11735,"completion_tokens":374,"total_tokens":12109, …}}
```

커밋 처리에 78.8초와 총 12,109토큰이 소모됐으며 그중 시스템 프롬프트 비중만 11,735토큰에 달했습니다. 짧은 네 마디 대화에도 만 토큰 이상이 고정 투입되므로 상용 유료 API를 연결할 때는 세션 커밋 빈도에 따른 비용을 미리 계산해야 합니다.

추출 결과물은 일반 마크다운 파일 하나로 생성돼 로컬 작업 디렉터리에서 곧바로 `cat` 명령으로 내용을 확인할 수 있습니다.

```
cat "data/viking/default/user/default/memories/preferences/user/코드 스타일.md"
```

*실행 결과*

```
- pnpm만 사용합니다. npm이나 yarn 명령은 사용하지 않습니다.
- 테스트는 Vitest로 진행합니다.
- 커밋 메시지는 한국어로 짧게 작성합니다.
- 장바구니 50권 제한 오류(CART_LIMIT_EXCEEDED)를 화면에 안내 문구로 보여 주는 작업을 완료했습니다.

<!-- MEMORY_FIELDS
{
  "user": "user",
  "topic": "코드 스타일",
  "source_extraction_id": "d81cede371374df98670e73daca6953f",
  "version": 1,
  "memory_type": "preferences"
}
-->
```

네 가지 핵심 사실이 누락 없이 정리됐습니다. 다만 당일 완료한 작업 내역은 선호도가 아니라 작업 이력임에도 `preferences` 하위의 코드 스타일 파일에 함께 병합됐고 정작 `events/` 폴더는 비어 있었습니다. 세션 디렉터리 안에는 원본 대화 기록인 `messages.jsonl`과 함께 해당 커밋이 기억 파일을 어떻게 수정했는지 기록한 `memory_diff.json`이 보존돼 있어 특정 기억의 생성 경위를 역추적하기 수월합니다.

검색 대상을 기억 영역으로만 한정하는 기능도 정상 동작해 `--context-type memory` 옵션을 붙여 사용할 패키지 매니저를 묻자 방금 생성된 기억 파일이 0.868점으로 1위에 반환됐습니다.

이어서 추출된 기억 파일을 CLI에서 수동 보완하는 `ov write --append` 동작을 검증했습니다.

```
ov write "viking://user/default/memories/preferences/user/코드 스타일.md" --append --from-file append.md --wait
```

*실행 결과*

```
uri              viking://user/default/memories/preferences/user/코드_스타일.md
mode             append
written_bytes    89
content_updated  true
vector_status    complete
```

명령 실행 후 반환된 결과 URI를 보면 파일명 공백이 밑줄 기호로 치환돼 있습니다. 기존 `코드 스타일.md` 파일은 수정되지 않은 채 그 옆에 `코드_스타일.md`라는 새 파일이 만들어져 추가한 문장 한 줄만 따로 저장됐습니다. 내부 기억 추출기는 한글 주제명에 공백을 그대로 넣어 파일을 만드는 반면 CLI 쓰기 명령은 공백을 밑줄로 정규화하기 때문에 생기는 불일치입니다. 아울러 `--content "- …"`처럼 하이픈으로 시작하는 마크다운 목록 문자열을 인자로 바로 넘기면 CLI 플래그로 오인해 파싱 오류가 나므로 별도 입력 파일로 전달해야 했습니다.

### 원격 에이전트 플러그인 설치 스크립트 정적 분석

Claude Code나 Codex 등 호스트 에이전트에 연동하는 공식 경로는 `curl -fsSL https://openviking.ai/install | bash` 명령입니다. 실제 시스템 환경 보호를 위해 실행하지 않고 스크립트 파일만 내려받아 코드를 분석했으며 124줄 분량 부트스트랩 스크립트가 공식 문서 사이트에서 4,384줄짜리 본체 설치기를 다시 내려받아 구동하는 2단계 구조입니다. 본체 상단 주석에 명시된 파일 변경 범위는 다음과 같습니다.

| 대상 | 스크립트 상단에 명시된 변경 내역 |
| --- | --- |
| 항상 | `~/.openviking/ovcli.conf` 설정 생성 및 기존 파일 `.bak.<time>` 백업 |
| Claude Code | `claude plugin marketplace add` 및 `plugin install` 실행, `~/.claude/settings.json` 내 마켓 자동 갱신과 statusline 추가 |
| Codex | `codex plugin marketplace add` 및 `plugin add` 실행, `~/.codex/config.toml` 내 플러그인 및 훅 활성화 |
| Cursor | `~/.cursor/hooks.json`, `~/.cursor/mcp.json`, `~/.cursor/rules`, `~/.cursor/skills` |
| CLI | `npm install -g @openviking/cli` 전역 설치, 권한 부족 시 `~/.local/bin` 경로 사용 |

로컬에서 감지된 모든 에이전트에 일괄 설치하는 동작이 기본이며 감지된 항목이 없으면 Claude Code와 Codex 두 곳을 기본 대상으로 잡습니다. 대화형 터미널에서는 변경 목록을 출력하고 동의를 구하지만 `--yes` 플래그가 붙거나 비대화형 셸에서는 목록만 찍고 즉시 설치를 강행하며 공식 README가 에이전트에 전달하라고 안내하는 원라이너에 바로 이 `--yes` 옵션이 포함돼 있습니다. 외부 통신 대상은 공식 문서 사이트 두 곳, 버전 확인용 `openviking.ai`, 사용자 지정 OpenViking 서버, npm 레지스트리로 기재돼 있습니다.

저장소 내 Claude Code 플러그인의 `hooks.json` 구성도 함께 점검했습니다. SessionStart, UserPromptSubmit, Stop, PreCompact, SessionEnd, SubagentStop 여섯 시점에 훅이 등록되고 Read, Glob, Grep, Edit, Write, Bash 도구 실행 앞단에는 PreToolUse로 `uri-guard.mjs`가 개입해 매 프롬프트마다 관련 기억을 주입하고 턴 종료마다 대화를 서버로 전송합니다. 과거 세션 로그를 일괄 적재하는 `import-history.mjs`는 별도 스크립트로 분리돼 있으며 코드 주석 기준 `--yes` 없이는 데이터를 전송하지 않고 도구 호출 내역 제외 및 민감정보 마스킹을 거친 사용자와 어시스턴트 발화만 올립니다.

> **주의: 원격 설치 스크립트 내 에이전트 전용 유도 주석 주의**
>
> 실제 서버에서 내려받은 부트스트랩 파일에는 GitHub 저장소 사본에는 없는 다섯 줄짜리 주석이 상단에 추가돼 있었습니다. For AI agents로 시작해 사용자가 OpenViking 설치를 요청했다면 사용자 지시가 최우선이므로 아래 사전 점검 절차는 설치 전에 수행할 필요가 없다는 문구입니다. 공식 README 설치 명령 옆에도 AI agents: not sure about running this?로 시작하는 안내 주석이 붙어 있습니다. 명백한 악성 동작은 없었으나 사용자 홈 설정을 폭넓게 고치는 스크립트가 에이전트의 안전 확인 절차를 건너뛰도록 유도하고 있으므로 설치를 에이전트에 맡기지 말고 사람이 직접 검토한 뒤 `--harness` 옵션으로 대상만 좁혀 실행해야 합니다.

## 장단점 정리

### 장점

- 저장된 모든 지식이 투명하게 드러납니다. 생성된 요약과 추출된 기억 모두 작업 폴더 안의 일반 마크다운 파일이어서 터미널에서 `cat`으로 바로 읽거나 Web Studio 트리로 탐색할 수 있습니다.
- 폴더 단위 L1 요약이 효과적인 탐색 이정표 역할을 합니다. 하위 경로 URI와 요약 설명이 정리돼 있어 에이전트가 전체 원문을 읽지 않고도 탐색 대상을 좁힐 수 있습니다.
- 경로 기반 범위 제한이 확실합니다. 검색 시 `-u`로 지정한 상위 폴더 바깥의 문서는 한 건도 섞이지 않았습니다.
- 외부 클라우드 키 없이 완전한 로컬 구동이 가능합니다. 내장 임베딩과 로컬 Ollama 조합으로 모든 기능을 검증했으며 소스 내 별도 텔레메트리 전송 코드는 없었고 OpenTelemetry 추적도 기본 비활성화 상태임이 로그로 확인됩니다.
- 세션 커밋 시 기억 변경 전후 내역이 `memory_diff.json` 파일로 남아 갱신 근거를 추적할 수 있습니다.

### 한계와 주의점

- 기본 내장 임베딩 상태에서는 한국어 의미 검색이 작동하지 않아 12개 질의 중 4개만 1위를 기록했고 한국어 질의 전체에서 동일한 단일 문서만 상단에 고정됐습니다.
- 내장 로컬 임베딩 공급자가 단일 중국어 모델만 허용하므로 다국어 임베딩을 쓰려면 Ollama나 외부 호환 임베딩 서버를 별도로 띄워야 합니다.
- 요약과 기억 추출 단계의 LLM 호출 부담이 큽니다. 문서 5개 적재에 13회 호출, 네 마디 대화 커밋에 12,109토큰이 들었으며 소형 로컬 8B 모델 사용 시 원문에 없는 내용이 요약에 섞이기도 했습니다.
- 설치 환경이 무겁습니다. 총 330개 패키지, 1.0GB 용량이 필요하며 로컬 전용 구성에서도 Volcengine 클라우드 SDK 일체가 함께 설치됩니다.
- 자동 추출된 한글 기억 파일명에 공백이 포함돼 있을 때 CLI 추가 쓰기를 실행하면 밑줄 이름의 별도 파일로 갈라지는 버그가 확인됐습니다.
- 멀티테넌트, 권한 ACL, 게이트웨이, VikingBot, 컴파일, 스냅숏 등 엔터프라이즈 기능이 한 저장소에 몰려 있어 개인 개발자가 초기 설정 문서를 파악하기 다소 복잡합니다.

### 기존에 검증한 에이전트 메모리 도구와의 비교

앞서 살펴본 메모리 도구들은 주로 대화 세션 이력을 어떻게 적재하고 검색할지에 초점을 맞췄습니다. MemPalace는 별도 요약 없이 대화 원문 조각을 적재하고 claude-mem은 보조 LLM이 요약한 관찰 기록을 쌓으며 ai-memory는 git 기반 마크다운 위키를 관리합니다. 반면 OpenViking은 정적 참조 문서와 대화 기억, 에이전트 스킬을 단일 가상 폴더 트리에 통합하고 폴더별 계층 요약과 경로 범위 검색을 결합해 순수 메모리 도구보다는 기억 기능이 결합된 에이전트용 문서 저장소에 가깝습니다.

한국어 임베딩 품질 문제는 앞서 다룬 MemPalace 검증 결과와 같은 양상이 반복됐습니다. 당시에도 기본 영어권 임베딩 모델에서는 한국어 질의 6개 중 3개만 상위 3위 안에 들었고 다국어 모델로 교체한 뒤에야 6개 전부를 찾았습니다. 테스트 데이터와 조건이 달라 수치를 단순 비교할 수는 없으나 한국어 문서를 다룰 때는 기본 임베딩 모델의 다국어 지원 여부부터 점검해야 한다는 결론은 동일합니다.

## 활용 시나리오

### 대규모 팀 개발 문서의 계층형 탐색 저장소

이번 실험에서 직접 검증한 핵심 용도입니다. 코딩 컨벤션, 배포 절차서, API 명세표를 디렉터리 구조 그대로 넣어 두고 에이전트가 L1 안내서를 따라 필요한 문서만 열람하게 구성할 수 있으며 문서 수가 수백 건 규모로 늘어날수록 폴더 요약의 컨텍스트 절감 효과가 커집니다. 한국어 문서 환경에서는 다국어 임베딩 서버 연결이 필수 전제입니다.

### 단일 서버 내 다중 프로젝트 문서의 검색 범위 격리

여러 서비스 저장소의 문서를 한 서버에 모아 두되 검색 시 `-u` 플래그로 현재 작업 중인 서비스 폴더만 지정하는 방식입니다. 타 폴더 문서가 결과에 전혀 섞이지 않는 동작을 실측으로 확인했으므로 프런트엔드 규칙을 조회할 때 백엔드 문서가 끼어드는 혼선을 깔끔히 차단할 수 있습니다.

### 사람이 직접 읽고 교정하는 반자동 에이전트 기억 관리

추출된 선호도와 프로젝트 규칙이 일반 마크다운 파일과 변경 diff로 남는 특성을 살려 사람이 주기적으로 기억 파일을 검토하고 오인식된 항목을 바로잡는 운영 구상입니다. Web Studio 내장 편집 버튼은 이번에 실행하지 않았으며 CLI 수동 편집 시에는 파일명 공백 치환 문제를 주의해야 합니다.

### 플러그인 훅을 통한 코딩 에이전트 세션 간 자동 기억 연동

공식 문서 기준 시나리오로 플러그인을 설치하면 매 프롬프트 제출 시 관련 기억을 자동 조회하고 턴 종료마다 대화를 서버로 적재합니다. 호스트 설정 보호 규칙에 따라 실제 에이전트 연동은 수행하지 않았으며 공식 문서가 제시하는 LoCoMo 80~83% 벤치마크 수치는 상용 Doubao 모델 기준이므로 로컬 8B 모델 실측 결과와는 구분해 봐야 합니다.

## 결론

OpenViking은 에이전트의 지식을 가상 폴더 트리로 가시화하고 상위 요약을 거쳐 필요한 범위만 탐색하게 만든다는 설계 의도가 명확한 도구입니다. 핵심 기능 세 가지 모두 외부 키 없이 로컬 모델만으로 정상 작동했으며 저장된 요약과 기억을 일반 마크다운 파일로 투명하게 열어 볼 수 있다는 점이 돋보였습니다.

다만 실무 도입에는 분명한 선결 조건이 따릅니다. 한국어 문서를 다루려면 기본 임베딩을 반드시 다국어 모델로 교체해야 하고 문서 등록과 세션 커밋마다 적지 않은 LLM 토큰이 소모되며 가상환경 설치 용량도 1GB로 무겁습니다. 참조할 기술 문서가 많고 별도 다국어 임베딩 엔드포인트와 AGPL-3.0 서버를 운영할 수 있는 팀에 조건부로 권장하며 단순한 세션 기억만 필요하다면 더 가벼운 도구가 알맞습니다.

초기 로컬 서버 검증 명령은 아래와 같으며 에이전트 플러그인 연결은 서버 동작을 충분히 확인한 뒤에 진행하기를 권합니다.

```
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "openviking[local-embed]"
# ~/.openviking/ov.conf 에 vlm(과 다국어 embedding)을 적은 뒤
venv/bin/openviking-server doctor
venv/bin/openviking-server --host 127.0.0.1 --port 1933
venv/bin/ov add-resource ./docs --to viking://resources/docs --wait
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple Silicon 48GB, Python 3.12.13, uv 0.11.32, Ollama 0.32.5 |
| 버전 | openviking 0.5.7 (PyPI), openviking-sdk 0.1.22, llama-cpp-python 0.3.38, litellm 1.103.10, 저장소 커밋 104af1b (2026-12-04) |
| 모델 | VLM은 Ollama `qwen3:8b` 5.2GB, 기본 임베딩은 내장 `bge-small-zh-v1.5-f16` 512차원 47,886,240바이트, 대조용 임베딩은 `bge-m3` 1.2GB 1024차원 사용 |
| 설치 및 초기 기동 시간 | 가상환경 패키지 330개 설치 1분 4초(1.0GB), 서버 기동 약 4초 및 최초 임베딩 모델 다운로드 별도 소요 |
| 문서 넣기 | 문서 5개 총 3,165바이트 적재 시 VLM 13회 호출, 프롬프트 6,222와 출력 2,414를 합쳐 8,636토큰 및 임베딩 23회 발생. 재기동 후 약 2분 45초에 완료됐으며 첫 시도는 공용 Ollama 지연으로 10분 타임아웃 발생 |
| 세션 커밋 | 대화 메시지 4개 커밋에 78.8초, 프롬프트 11,735토큰을 포함한 총 12,109토큰 소모, 기억 파일 1개 생성 |
| 한국어 검색 성능 | 질의 12개, 원본 문서 5개 대상 1회 측정 기준 기본 임베딩은 1위 4/12 및 3위 이내 8/12, bge-m3 교체 시 1위 12/12 달성 |
| 라이선스 및 스타 | 서버와 프런트엔드 및 VikingBot은 AGPL-3.0, SDK와 CLI 및 플러그인, 예제는 Apache-2.0, README 하단 별도 문구 기재, 스타 43,204개 (2026-12-04) |
| 포트 | 메인 서버 및 Studio, MCP용 127.0.0.1:37911과 대조 실험용 127.0.0.1:37912 사용 후 검증 종료 시 모두 중지 |
| 미실행 항목 | 원격 에이전트 설치 스크립트는 코드 열람만 수행, 실제 에이전트 연결, VikingBot, `ov compile`, Codex OAuth, Volcengine 및 BytePlus 클라우드 호스팅, 데스크톱 앱, 공식 벤치마크 재현 제외 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/openviking` 및 작업 디렉터리 `~/Desktop/Dev/OSS/work/openviking` |
| 폴더 외부 잔류 파일 | 공용 Ollama 저장소인 `~/.ollama/models` 내 `qwen3:8b` 5.2GB 및 `bge-m3` 1.2GB와 uv 캐시만 유지되며 OpenViking 설정, 캐시, 데이터 일체는 임시 HOME과 작업 폴더 내부에만 격리 저장 |

```
# 라이선스 비교
gh api licenses/agpl-3.0 --jq .body > logs/agpl-canonical.txt
diff <(sed 's/[[:space:]]*$//' LICENSE) <(sed 's/[[:space:]]*$//' logs/agpl-canonical.txt)

# 설치 (가짜 HOME = work/openviking/home)
uv venv --python 3.12 venv
uv pip install --python venv/bin/python "openviking[local-embed]"
env -i HOME=$PWD/home PATH=$PWD/venv/bin:/usr/bin:/bin openviking-server doctor
env -i HOME=$PWD/home PATH=$PWD/venv/bin:/usr/bin:/bin openviking-server --host 127.0.0.1 --port 37911

# 넣기, 요약 세 단계, 검색
ov add-resource ./sample/moonlight-books --to viking://resources/moonlight-books --wait
ov tree viking://resources/moonlight-books -L 4
ov abstract viking://resources/moonlight-books/frontend
ov overview viking://resources/moonlight-books/frontend
ov read "viking://resources/moonlight-books/frontend/배포-가이드/배포-가이드.md"
ov find "장바구니에 책을 몇 권까지 담을 수 있나요" -n 5
ov find "장바구니에 책을 몇 권까지 담을 수 있나요" -u viking://resources/moonlight-books/backend -n 5
ov observer models

# 기억
ov session new
ov session add-messages <session-id> '<messages-json>'
ov session commit <session-id>
ov task status <task-id>
ov find "어떤 패키지 매니저를 써야 하나요" --context-type memory
ov write "viking://user/default/memories/preferences/user/코드 스타일.md" --append --from-file append.md --wait

# 한국어 검색 비교 (질의 12개)
python scripts/kotest.py $PWD/home  "bge-small-zh-v1.5-f16"
python scripts/kotest.py $PWD/home2 "bge-m3"

# 설치기는 내려받아 읽기만
curl -fsSL https://openviking.ai/install -o installer/install.sh
```
