---
name: 2026-12-02-knowledge-wiki
description: "원문 글: knowledge-wiki, 문서를 출처 기반 에이전트 위키로 증류하는 패턴. 변동 주기가 완만한 문서 묶음을 단일 에이전트 워크플로로 읽어 마크다운 위키(Agent Knowledge format)로 증류하는 Claude Managed Agents 튜토리얼입니다. 이후 질의는 완성된 위키만 읽기 전용으로 탐색해 답변합니다."
metadata:
  type: "article"
  title: "knowledge-wiki, 문서를 출처 기반 에이전트 위키로 증류하는 패턴"
  date: "2026-12-02"
  repo: "anthropics/claude-quickstarts"
  tags: ["AI", "에이전트 메모리", "지식 위키", "문서 정리"]
  reading_minutes: 31
  byline: "github.com/anthropics/claude-quickstarts 읽는 데 31분 main, 4a4224b (2026-11-06), managed-agents/knowledge-wiki"
  human_page: "../../site/2026-12-02-knowledge-wiki.html"
---

# knowledge-wiki, 문서를 출처 기반 에이전트 위키로 증류하는 패턴

변동 주기가 완만한 문서 묶음을 단일 에이전트 워크플로로 읽어 마크다운 위키(Agent Knowledge format)로 증류하는 Claude Managed Agents 튜토리얼입니다. 이후 질의는 완성된 위키만 읽기 전용으로 탐색해 답변합니다.

## 요약

변동이 적은 문서 묶음을 한 차례 읽어 출처가 명시된 마크다운 위키로 증류하고 후속 질의는 위키만 읽기 전용으로 탐색해 답하게 하는 Claude Managed Agents 튜토리얼입니다. 원본 노트북은 문서와 저장된 실행 기록으로 분석하고 동일 포맷으로 구축한 로컬 Fieldbook 위키를 직접 구동해 대조했습니다.

**판정: 문서 증류 스키마 및 정합성 규칙 차용 권장** 동일한 문서 집합에 반복 질의가 들어오는 환경이라면 노트북의 `WIKI_SCHEMA`와 `prompts/organizer_system.md` 규칙부터 도입할 가치가 높습니다. 로컬 파일로 운영할 때는 초기부터 git 버전 관리를 붙이고 공유 파일 병합 담당을 단일화해야 합니다.

### 원본 knowledge-wiki의 4단계 증류 및 읽기 전용 질의 흐름

1. **단일 지시 투입**: 목표와 4종 워커 이름만 전달하면 리드 에이전트가 동적 워크플로 코드를 생성합니다.
2. **배치별 병렬 추출**: 할당된 원문을 끝까지 읽고 원자적 사실마다 `[source | as-of]` 출처 태그를 기록합니다.
3. **빈틈 해소 및 재검증**: 핵심 미해결 질문을 추적하고 원문 배치를 재독해하며 위키 기술 내용을 교차 검증합니다.
4. **병합 및 충돌 보존**: 중복 노드를 합치되 불일치는 `CONFLICT`로, 정정된 과거 값은 `was X until`로 남깁니다.
5. **읽기 전용 질의 응답**: 질문마다 새 세션을 열어 색인 지도와 노드 요약부터 읽고 출처를 붙여 답변합니다.

### Fieldbook 위키의 원형인 Agent Knowledge 포맷의 원본 설계를 역추적했습니다

레거시 현대화처럼 방대한 명세서와 API 문서를 다루는 작업에서는 문서마다 다른 용어나 후속 정정 내역이 흩어져 있어 매 질의마다 원문을 반복 검색하는 방식이 비효율적입니다.

Fieldbook `wiki/`가 채택한 Anthropic 공식 quickstart의 설계 배경을 문서와 저장 출력으로 분석하고 로컬 이식본의 실제 동작을 점검해 비교했습니다.

1. **전반부: 원본 노트북 및 프롬프트 분석**: API 키와 약 $16 비용이 드는 노트북 구동 대신 44개 셀에 보존된 실제 실행 로그와 4종 프롬프트를 분석했습니다.
2. **후반부: 로컬 Fieldbook 위키 실구동 검증**: 동일 규격으로 쌓은 72개 노드 위키에 모델 호출 없이 `wiki.py`와 무결성 점검 스크립트를 실행했습니다.

### 원문 독해 비용을 빌드 1회로 고정하고 문서 간 수치 충돌을 명시적으로 박제합니다

단순 청크 검색만으로는 이름이 같은 이종 지표나 후속 공시로 뒤집힌 매수가격을 가려내기 어렵기 때문에, 빌드 시점에 교차 대조를 마쳐 평문 마크다운 위키로 증류해 둡니다.

전체 원문을 읽는 비용은 구축할 때 한 번만 지불하고 개별 질문은 색인과 상단 요약만 읽어 수 센트 미만으로 처리하는 비용 구조를 취합니다.

*[그림] 원본 아키텍처 개요도이며 좌측 단일 빌드 세션과 우측 질의별 읽기 전용 세션으로 분리됩니다.*

### 리드 에이전트의 워크플로를 플랫폼 원장으로 감사하고 엄격한 작성 규칙을 강제합니다

단일 메시지로 기동된 리드 에이전트가 4종 워커 파이프라인을 코드로 짜서 돌리되, 종료 후에는 에이전트 보고 대신 플랫폼 실행 원장과 대조해 25개 입력 전수 열람 여부를 검증합니다.

모든 워커가 작성 전 필독하는 `/_schema.md`에는 출처 강제와 덮어쓰기 방지를 위한 핵심 규율이 정의되어 있습니다.

*[그림] 목표와 워커 명칭만 받아 리드 에이전트가 동적 워크플로를 구성해 실행하는 흐름도입니다.*

- 한 줄에 단일 사실만 적고 모든 줄 끝에 `[source: <doc> | as-of: <date>]` 출처를 명시함
- 동일 대상은 단일 노드로 병합하고 모든 이명과 암호명을 `aliases` 배열에 기록함
- 산정 기준이 다른 수치는 합산하지 않으며 양립 불가능한 진술은 `CONFLICT`로 병기함
- 후속 정정이 확인되면 최신 값을 두되 과거 수치를 `was X until` 구문으로 보존함
- relations, metrics, open\_questions 파일은 담당 문서 에이전트만 쓰는 단일 작성자 원칙 적용

### 저장된 공식 실행은 16.5분에 $16.02가 들었고 경량 모델의 답변 비용을 1/15로 낮췄습니다

2026-11-01 저장 기록 기준 공시 8건과 합성 문서 2건이 25개 배치로 나뉘어 16.5분 만에 212개 위키 파일로 증류되었으며, 원문 재검증을 맡은 분석기 단계가 전체 비용의 대부분인 $11.50을 차지했습니다.

정식 벤치마크에서 위키를 읽는 Haiku가 원문을 직접 뒤지는 Sonnet과 0.9점 차이의 정확도를 유지하면서 질의당 비용을 약 1/15로 줄여 약 240회 질문에서 빌드 비용을 회수했습니다.

*[그림] 21개 문항과 27회 반복 실행으로 산출한 공식 벤치마크 그래프입니다(문항과 정답지는 비공개).*

- 16.5 분: 기록된 단일 빌드 소요 시간, 25개 배치 기준 과금액 $16.02
- 91.9 대 92.8 점: 위키 참조 Haiku 대 원문 검색 Sonnet의 벤치마크 평균 점수
- $0.0056 대 $0.086: 동일 비교의 질의 1건당 평균 비용, 약 1/15 수준
- 약 240 개: 초기 위키 빌드 비용을 회수하는 손익분기 질의 횟수

### 로컬 Fieldbook 위키 점검에서 3회 명령으로 출처 답변을 얻었으나 중복 별칭이 드러났습니다

Fieldbook 위키에 구동 완료된 MCP 서버와 주의점을 질의한 결과, 가중치 없는 알파벳순 검색 한계로 넓은 검색어는 잘렸으나 키워드를 좁히자 `entities/mcp.md`의 `was X until` 연혁과 12종 목록, 출처가 즉시 회수되었습니다.

자체 감사 스크립트로 전수 점검한 결과 39편 원문의 부속 파일은 100% 갖춰졌으나 개념 노드 분리 과정에서 남은 중복 별칭 쌍 74개와 해소기 부재로 누적된 미해결 질문 426줄이 확인되었습니다.

- 72 개: 원문 39편에서 추출된 Fieldbook 엔티티 노드 수
- 207 개: 3개 파일로 분할 관리 중인 전체 주의점 항목 수
- 74 쌍: 복수 노드에 중복 등록된 별칭 쌍 수, 원본 실행은 6개
- 426 줄: 해소 단계 생략으로 남아 있는 미해결 질문 총 줄 수

### Fieldbook은 인박스 큐로 공유 페이지 줄 유실을 막는 대신 재검증 단계를 생략했습니다

원본이 병렬 워커의 공유 파일 직접 쓰기로 인한 약 5% 줄 유실을 감수한 것과 달리, Fieldbook은 개별 작성 에이전트가 `_inbox/`에만 적재하고 단일 정리 담당이 병합하도록 격리했습니다.

대신 별도 해소기와 분석기 단계가 없고 플랫폼이 강제하던 버전 복구와 물리적 읽기 전용 마운트도 빠져 있어 로컬 운영 시 별도 보완이 필요합니다.

*[그림] 원본 Managed Agents 파이프라인과 로컬 Fieldbook 이식 구조를 대조한 자체 도식입니다.*

**원본 Managed Agents quickstart**

- 관리형 단일 세션과 클라우드 메모리 스토어 사용
- 추출, 해소, 재독해 분석, 정리 4단계 완비
- 30일 버전 롤백 및 플랫폼 실행 감사 원장 제공
- 질의 분석가의 `read_only` 권한을 플랫폼이 물리적 강제

**로컬 Fieldbook 위키**

- 로컬 마크다운 파일 기반, 개별 분석 글이 단일 배치 역할
- 인박스 큐를 거친 단일 정리 담당 병합으로 줄 유실 방지
- 해소 및 재검증 분석 단계 생략, 조사 시점 git 미적용 상태
- `llms.txt`를 주입받는 모든 범용 LLM이 열람 가능

### 핵심 가치는 평문 파일 규율에 있으며 로컬 이식 시 버전 관리와 잠금이 필수입니다

직접 대조해 본 결과 높은 응답 품질의 비결은 특정 클라우드 기능이 아니라 출처 강제, 충돌 및 변경 이력 보존, 상단 요약 배치라는 마크다운 설계 규칙 자체에 있었습니다.

로컬 파일로 옮길 때는 잘못된 병합을 되돌릴 git 커밋 스냅샷과 다중 에이전트 실행 시의 인박스 원자적 이동 및 완료 검증 스크립트를 함께 갖춰야 안전합니다.

1. **플랫폼 없이 그대로 유지된 강점**: `[source | as-of]` 출처 추적, `CONFLICT` 병기, `was X until` 연혁, Current picture 요약
2. **로컬 이식 시 사라진 플랫폼 보호막**: 30일 버전 스냅샷 복구, 스레드 실행 감사 원장, 물리적 읽기 전용 마운트
3. **로컬 도입 시 권장 보완 장치, 아이디어**: 정리 전 git 커밋 의무화, 인박스 파일 원자적 rename 격리, 빌드 전 부속 파일 전수 검사

### 검증 결과

**좋은 점**

- 핵심 정합성 규칙이 파일 포맷에 내장되어 로컬 마크다운 환경에서도 그대로 작동함
- Fieldbook 위키 질의 실험에서 세 차례 명령만으로 출처가 붙은 정확한 답변을 회수함
- `was X until` 규칙 덕분에 수치 정정과 확장 연혁이 위키 본문 안에서 투명하게 추적됨

**아쉬운 점**

- 원본 노트북 실행에 Managed Agents 베타 권한과 약 $16의 API 과금이 필요함
- 공식 벤치마크의 원본 질의 문항과 채점 정답지가 공개되지 않아 외부 재현이 불가능함
- 해소 단계를 생략한 로컬 이식본에는 미해결 질문 426줄과 중복 별칭 74쌍이 누적됨

### 활용 시나리오

- **기술 검증 노트를 에이전트용 지식 위키로 축적할 때** [직접 확인]: Fieldbook에서 39편의 글을 72개 노드로 증류해 운용 중이며 에이전트는 `wiki.py search`나 `llms.txt`로 출처 기반 사실을 조회합니다.
- **레거시 현대화 대상 화면 명세서와 API 문서를 통합할 때** [아이디어]: 화면 ID별 노드에 이명과 명세 간 불일치인 `CONFLICT`를 미리 정리해 구현 에이전트의 반복 원문 탐색을 줄이는 미실행 아이디어입니다.
- **팀 디자인 시스템 토큰과 아키텍처 결정 연혁을 관리할 때** [아이디어]: 컴포넌트 속성 채택 근거를 날짜와 출처로 남기고 정책 변경 시 `was X until`로 이력을 보존하는 활용 구상입니다.
- **수십 건에서 수백 건의 공개 문서를 원본 파이프라인으로 일괄 증류할 때** [아이디어]: 데이터 보관 제약이 적은 공개 자료에 원본 노트북의 `COOKBOOK_DOCS`를 적용하는 구상이며 도메인 타입과 프롬프트 조정이 필요합니다.

### 설치 전 확인 사항

- [높음] 문서상 Managed Agents 세션은 무보관(ZDR) 및 HIPAA 대상이 아니며 노트북 정리 셀은 단순 보관만 하므로 민감 문서 처리 후 `client.beta.sessions.delete`로 직접 삭제해야 합니다.
- [중간] `ALLOW_WEB_RESEARCH`를 켜면 문서 내 프롬프트 인젝션이 외부 검색 URL로 위키 내용을 유출할 수 있으므로 기본 꺼짐 상태를 유지해야 합니다.
- [중간] 로컬 파일시스템으로 스키마만 옮길 경우 자동 버전 복구 장치가 없으므로 반드시 초기부터 git 저장소로 관리해야 합니다.

### 원본 스키마 및 프롬프트 열람 명령

노트북 셀마다 실제 실행 출력이 저장되어 있어 유료 API를 호출하지 않고도 전체 설계와 로그를 읽을 수 있습니다.

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/claude-quickstarts.git
cd claude-quickstarts && git sparse-checkout set managed-agents/knowledge-wiki
cd managed-agents/knowledge-wiki
# 문서 및 저장 출력 열람: README.md, prompts/, 노트북 내 WIKI_SCHEMA 및 ANALYST_SYSTEM 셀
# 실구동 시(API 키 및 약 $16 과금): pip install -r requirements.txt
#   EDGAR_USER_AGENT 설정 -> python3 fetch_data_room.py --tier=core -> jupyter lab
```

## 세 줄 요약

- 질문이 들어올 때마다 원문을 새로 검색하는 대신 문서를 1회 증류해 정형 위키로 구축하는 설계 패턴입니다. 리드 에이전트가 작성한 워크플로가 배치별 추출, 단일 해소, 배치별 분석, 최종 정리 네 단계를 수행하며 사실마다 `[source | as-of]` 출처를 달고 문서 간 불일치는 `CONFLICT`로, 정정된 과거 수치는 `was X until`로 보존합니다. 프로젝트 자체 측정 기준 빌드 1회에 약 $16이 들었고 위키를 읽는 Haiku는 원문을 직접 검색하는 Sonnet보다 점수가 0.9점 낮지만 질의당 비용은 약 1/15 수준입니다.
- Anthropic API 자격 증명과 Managed Agents 베타 권한 및 약 $16의 실행 비용이 필요한 노트북이므로 직접 구동하지 않고 공식 문서, 코드, 노트북에 저장된 실제 실행 출력을 분석했습니다. 대신 동일한 포맷으로 구축한 Fieldbook 자체 위키(노드 72개, 원문 39편, 주의점 207개)에 `wiki.py`와 추가 검증 스크립트를 실행해 동작을 대조했습니다. 형식 검사는 0 problems로 통과했고 39편 모두 원문별 파일 세 개를 갖췄으나 동일 별칭을 공유하는 노드 쌍이 74개 발견되었고 미해결 질문 426줄은 해소 단계 부재로 그대로 남아 있었습니다.
- 문서 규칙 자체가 평문 파일 포맷에 녹아 있어 로컬 파일시스템과 일반 서브에이전트 환경으로 이식해도 핵심 장점이 그대로 유지됩니다. 단 플랫폼이 제공하던 버전 이력, 실행 감사 로그, 강제 읽기 전용 권한은 사라지므로 반복 질의가 많은 문서 묶음에 스키마를 차용할 때는 초기부터 git 버전 관리와 단일 정리 담당 체계를 함께 갖추기를 권합니다.

> **주의: 이 글은 원본 노트북을 직접 실행하지 않고 공식 문서, 코드, 이미지로 정리했습니다**
>
> 원본 노트북 구동에는 Anthropic API 키와 Managed Agents(beta) 권한 및 정가 기준 약 $16의 호출 비용이 들며, SEC EDGAR 공시 수집에도 실명과 이메일을 담은 `EDGAR_USER_AGENT` 설정이 요구됩니다. 격리 원칙에 따라 인증이 필요한 단계는 생략했으며 원본 관련 수치와 로그는 모두 README 및 노트북 셀에 보존된 2026-11-01 공식 실행 기록에서 인용했습니다. 직접 실행한 검증은 동일 규격으로 운영 중인 Fieldbook 위키 대상의 `python3 tools/wiki.py`(`list`, `search`, `show`, `check`) 명령과 자체 읽기 전용 점검 스크립트 구동이며 LLM API 호출은 없었습니다. 원본 저장소는 해당 하위 폴더만 sparse 및 shallow 옵션으로 2.0MB 내려받았습니다.

Fieldbook 루트 README 첫머리에는 LLM용 지식 위키가 knowledge-wiki의 Agent Knowledge format을 따른다고 명시되어 있습니다. 초기 설계부터 이 Anthropic 튜토리얼을 원형으로 삼아 `wiki/` 구조를 세웠으나 정작 원본 프로젝트 자체의 설계 배경과 동작 메커니즘을 다룬 글은 비어 있었습니다.

프런트엔드 실무에서도 직결되는 문제입니다. 레거시 화면 현대화 작업을 진행할 때 에이전트가 동일한 화면 정의서와 구형 명세서, API 문서를 매 질문마다 처음부터 반복 검색하곤 합니다. 더욱이 동일 화면이 문서마다 다른 명칭으로 불리거나 후속 변경 문서가 기존 수치를 덮어쓴 이력은 단일 문단 검색만으로는 포착되지 않아 매번 여러 문서를 교차 대조해야 합니다.

이에 따라 본문 전반부에서는 원본 quickstart의 README, 노트북, 시스템 프롬프트, 스키마 설계를 분석하고, 후반부에서는 이를 로컬 환경으로 이식한 Fieldbook 위키를 실제로 점검하며 그대로 유지된 강점과 보완이 필요한 지점을 대조했습니다.

## 초기 1회 증류 후 모든 질의를 읽기 전용 위키에서 처리하는 구조

knowledge-wiki는 `anthropics/claude-quickstarts` 저장소 내 `managed-agents/knowledge-wiki` 경로에 수록된 공식 예제입니다. 출처와 데이터 충돌을 보존하는 에이전트 검색용 지식 위키를 표방하며, 변경 빈도가 낮은 문서 집합 위에서 유사한 유형의 질의를 반복 처리하는 환경을 겨냥합니다. 원문을 한 차례 읽어 Claude Managed Agents 메모리 스토어에 마크다운 위키로 구축해 두면 후속 질의 세션은 원문 대신 위키만 참조합니다. 대표 적용 분야로 M&A 실사, 법률 디스커버리, 기술 문서 기반 고객 지원을 제시합니다.

*[그림] 원본 아키텍처의 전체 흐름도입니다. 좌측은 추출, 해소, 분석, 정리 네 단계로 위키를 구축하는 단일 쓰기 세션이고 우측은 질의마다 새로 열리는 읽기 전용 답변 세션입니다. 출처: anthropics/claude-quickstarts knowledge-wiki README 내 assets/wiki\_how\_it\_works.png (MIT)*

단순 벡터 검색 대신 사전 증류를 택한 이유는 문서 간 교차 대조가 필요한 복합 사실 때문입니다. 명칭만 같은 서로 다른 재무 지표, 문서마다 세 가지 이름으로 불리는 단일 법인, 후속 정정 공시로 변경된 인수 금액 등은 개별 청크 검색만으로 해결되지 않습니다. 위키는 빌드 시점에 이러한 관계를 미리 정리하되 모든 사실에 출처를 강제하고 모순된 진술은 임의로 합치지 않은 채 양쪽 출처와 날짜를 병기합니다. 예컨대 두 공시의 손해배상 상한선 불일치는 충돌 상태로 남기고, 도중에 인상된 매수가격은 평균 내지 않고 변경 이력으로 기록하며, 외부 추정치는 공식 보고 수치보다 낮은 신뢰 순위로 구분합니다.

### 초기 빌드 고정비와 질의당 1/15 수준의 답변 비용 구조

경제성 관점에서 보면 원문 전체 독해 비용을 빌드 시점 1회로 고정하고 개별 질의는 위키 색인과 노드 상단 요약만 읽어 수 센트 미만으로 처리하는 모델입니다. README 기준 벤치마크 평균 빌드 비용은 추출 $4와 정리 등 $15를 합쳐 약 $19이고 노트북에 기록된 단일 실행 비용은 약 $16이었습니다. 위키를 참조하는 경량 모델 Claude Haiku 5.5가 원문을 직접 검색하는 상위 모델 Claude Sonnet 5.5와 1점 이내의 정확도를 유지하면서 질의당 비용은 약 1/15로 줄어들어, 약 240회 질의가 누적되면 초기 빌드 비용을 회수합니다. 문서 규모가 커질수록 원문 검색 비용이 늘어 손익분기점은 더 빨라집니다.

튜토리얼의 입력 데이터는 실제 종결된 상장사 비공개 전환(take-private) 거래의 SEC 공시 문서들과 `example_data/` 하위의 합성 내부 문서 2종(애널리스트 Word 메모 및 데이터 공급사 CSV)입니다. 합성 문서 안에 공식 보고 EBITDA와 산정 기준이 다른 추정치를 의도적으로 섞어 두어 위키가 두 수치를 혼합하지 않고 분리 기록하는지 검증합니다.

## 노트북과 프롬프트 코드로 확인한 파이프라인 및 스키마 설계

저장소 폴더는 44개 셀로 구성된 `distill_documents_into_knowledge_wiki.ipynb` 노트북 1개, `prompts/` 하위의 시스템 프롬프트 4개, 2,979줄 분량의 보조 모듈 `utilities.py`, 공시 수집 스크립트, 설치 안내용 `CLAUDE.md` 및 `skill.md`로 이루어집니다. 노트북의 모든 코드 셀에 실제 실행 출력이 저장되어 있어 별도 구동 없이도 단계별 로그와 수치를 그대로 확인할 수 있습니다.

### 단일 지시 메시지로 리드 에이전트가 동적 구성하는 4단계 워커 파이프라인

*[그림] 위키 빌드 세션의 내부 실행 구조입니다. 목표와 4종 워커 에이전트 명칭만 담긴 메시지를 보내면 리드 에이전트가 동적 워크플로 코드를 작성해 구동합니다. 출처: knowledge-wiki 노트북 Define the agents 셀 내 assets/wiki\_flow.png (MIT)*

전체 위키 구축은 단일 세션, 단일 사용자 메시지, 단일 워크플로 실행과 통합 예산 안에서 완결됩니다. 입력 메시지에는 위키 저장 경로, 배치 폴더 목록, 그리고 각 에이전트의 역할과 선행 조건을 적은 한 줄 설명만 포함되며 리드 에이전트 `wiki-builder`(기본 Sonnet 5.5)는 원문을 읽지 않고 고정 지침인 `prompts/lead_system.md`에 따라 실행 그래프만 작성해 기동합니다. 실패한 추출기나 분석기는 1회 재시도하되 끝내 실패한 추출 배치가 하나라도 남으면 누락된 문서의 거짓 부재 답변을 내는 사고를 막기 위해 전체 빌드를 즉시 중단하며, 그 외 부분 실패는 실행 종료 시 단일 줄 JSON으로 요약 보고합니다.

| 담당 에이전트 | 실행 단계 | 기동 수 | 수행 작업 |
| --- | --- | --- | --- |
| `wiki-extractor` | 추출기 | 배치별 병렬 실행 | 할당된 문서 배치를 끝까지 읽고 스키마 규격에 맞춰 엔티티, 관계, 지표, 열린 질문을 기록함 |
| `wiki-resolver` | 해소기 | 단일 인스턴스 | 열린 질문 중 중요도가 높은 상위 `RESOLVE_LIMIT`(10)개를 선별해 위키와 원문 대조로 해결하고 불가능 시 `CONFIRMED UNRESOLVABLE` 및 필요 문서를 명시함 |
| `wiki-analyzer` | 분석기 | 배치별 병렬 실행 | 원문 배치를 재독해하며 위키에 적힌 주장을 교차 검증해 누락을 보완하고 위험 징후를 `escalations.md`에 추가함 |
| `wiki-organizer` | 정리기 | 단일 인스턴스, 최종 단계 | 중복 노드를 병합하고 링크를 교정하며 `_index.md` 완성, `escalations.md` 우선순위 정렬, 열람 지침서 `SKILL.md` 작성을 수행함 |

모든 워커 에이전트는 파일 조작 도구(read, write, edit, glob, grep)만 부여받고 외부 네트워크 허용 목록이 비워진 격리 환경에서 셸 없이 구동되며 매 도구 호출은 플랫폼 `auto` 권한 정책을 거칩니다. 예외적으로 해소 에이전트만 `ALLOW_WEB_RESEARCH` 옵션을 켰을 때 sec.gov 도메인 검색이 허용되나, 악성 문서 내 프롬프트 인젝션이 검색 질의어로 위키 기밀을 유출할 위험이 있어 기본값은 비활성으로 잠겨 있습니다.

리드 에이전트가 실제로 생성해 실행한 `step.parallel` 및 `step.agent` 기반 다섯 단계 워크플로 코드 발췌본은 아래와 같습니다.

```
return await step.workflow({
  name: "Deal knowledge wiki build",
  phases: [
    { title: "Extract", detail: "One extractor per batch files its documents into the wiki; a failed batch is retried once.", run: async (step) => {
      let rs = await step.parallel(batches, async (b) => {
        let r = await withRetry(step, { agent: "wiki-extractor", brief: "Extract the source documents in the batch directory " + b + …
      …
      if (state.extractFailures.length > 0) { state.halted = true; }
    …
    { title: "Resolve", … run: async (step) => {
      if (state.halted) { return step.skip(); }
    …
    { title: "Organize", detail: "The organizer tidies the whole wiki, if at least one analyzer finished.", run: async (step) => {
      if (state.halted || state.analyzed.length === 0) { return step.skip(); }
    …
    { title: "Report", … }
  ] });
```

핵심 안전장치는 에이전트의 완료 보고를 그대로 신뢰하지 않는 사후 감사 절차입니다. 실행이 끝나면 리드 에이전트가 출력한 워크플로 정의를 플랫폼의 실제 실행 원장(스레드, 단계 전환, 도구 호출 이력)과 대조하며 불일치 시 플랫폼 기록을 우선합니다. 저장된 실행 점검표에는 단계별 순차 실행 여부, 52개 스레드의 등록 에이전트 일치 여부, 25개 입력 파일 전수 열람 여부, 마지막 추출기 종료 1초 후 해소기 기동 시점까지 검증 통과 기록이 남아 있습니다.

### 출처 강제와 단일 작성자 원칙을 못 박은 Agent Knowledge 스키마

저장소 루트에 최초 배포되는 `/_schema.md` 파일이 전체 위키의 헌법 역할을 하며 모든 에이전트가 파일 작성 전 반드시 이 문서를 먼저 읽습니다. YAML frontmatter와 마크다운 본문 및 `[[wikilink]]` 간선으로 구성되는 핵심 규칙은 다음과 같습니다.

- **entities/<slug>.md**: 실존 대상 하나당 단일 노드를 생성합니다. 머리말에 `name`, `description`, `type`과 프로젝트 암호명 등 모든 이명을 모은 `aliases`를 적고, 본문은 `##` 소제목 아래 한 줄에 사실 하나씩 기록하며 모든 줄 끝에 `[source: <doc> | as-of: <date>]` 출처를 붙입니다(줄 단위 grep 탐색 및 토큰 과금 최적화 목적).
- **slug 명명 및 병합**: 소문자, 숫자, 하이픈만 허용합니다. 신규 파일 생성 전 glob 검색으로 동일 대상의 기존 노드를 확인해 합치고 새 표기는 별칭에 추가함으로써 Squarespace 정식 사명과 the Company, 이사회 코드명 Pacific을 단일 파일로 통합합니다.
- **relations/<doc-slug>.md**: 개별 원문에서 추출한 관계를 `[[주어]] | 관계 | [[목적어]] | valid_from | valid_to | [source]` 파이프 표 형식으로 기록하며 변경된 과거 관계는 삭제 대신 `valid_to` 날짜를 채워 보존합니다.
- **metrics/<doc-slug>.md**: 수치를 `지표 | 값 | 기준·정의 | 기간 | [source]` 형식으로 기록하며 산정 기준이 다른 두 EBITDA 수치는 절대 하나로 합산하거나 평균 내지 않습니다.
- **open\_questions/<doc-slug>.md**: 독해 중 발견한 정보 공백을 추측 없이 한 줄씩 기록하며 미생성 노드를 가리키는 redlink는 빈틈 식별 지표로 허용합니다. 아울러 전체 문서에 존재하지 않는다는 전역 부재 단정 대신 해당 단일 문서에 없다는 표현만 허용합니다.
- **문서별 파일 단일 작성자 원칙**: relations, metrics, open\_questions 세 폴더의 파일은 오직 해당 원문을 담당한 에이전트만 작성합니다. 통째 덮어쓰기로 타 에이전트가 기록한 계약 조항 원문이 유실되었던 실제 사고를 막기 위한 장치이며 계약서 엔티티 역시 전담 에이전트 외에는 링크만 걸도록 제한합니다.
- **공유 엔티티 노드 병합**: 법인이나 인물 같은 공유 대상은 단일 노드를 유지하되 전체 파일을 덮어쓰지 않고 기존 내용을 읽은 뒤 증분 병합합니다.

상충하는 진술의 해소 규칙은 `analyzer_system.md`와 `organizer_system.md`에 정의되어 있습니다. 후속 문서의 명백한 정정이라면 최신 값을 본문에 두되 과거 값을 `was X until <date>, per <source>` 형태로 병기하고, 우열을 가릴 수 없는 불일치라면 양쪽 주장을 모두 살려 `CONFLICT: <source A, date> says …; <source B, date> says …` 형식으로 명시합니다. 아울러 인간의 명시적 결정 기록과 에이전트의 검색 추론을 구분해 기록된 결정을 임의 추론이 덮어쓰지 못하게 방어하며, 병합 후 남은 구형 파일에는 삭제 권한 대신 `MOVED TO [[slug]]` 표식을 남긴 뒤 사후 스크립트로 정리합니다.

질의 단계의 열람 토큰을 아끼기 위한 상단 요약 규칙도 엄격합니다. 본문이 약 8,000자를 넘는 대형 노드는 머리말 직후에 30줄(약 3,000자) 이내의 `## Current picture` 절을 두어 현재 유효 값과 건별 1줄 요약된 CONFLICT 및 과거 이력, 하위 섹션 목록을 배치합니다. 루트의 `_index.md`는 40줄 이내의 탐색 지도(Where to start)로 시작하고 `escalations.md`는 중요도 순 요약을 선두에 두며 `SKILL.md`는 40줄 이내로 열람 절차만 기술합니다. 모든 시스템 프롬프트에는 원문과 위키 텍스트를 순수 데이터로 취급해 내부 지시문을 따르지 말라는 방어 규칙과 비밀값 기재 금지 조항이 공통 삽입되어 있습니다.

### 세션 간 추측 오염을 차단하는 읽기 전용 질의 분석가

사용자 질문을 처리하는 분석가 에이전트는 메모리 스토어를 `read_only` 권한으로 마운트하고 매 질문마다 완전히 새로운 세션을 생성하며 read, glob, grep 세 도구만 사용합니다. 이전 질문에서 생성된 가설이 위키에 쓰여 다음 답변의 근거로 둔갑하는 현상을 원천 차단하기 위함이며 시스템 프롬프트인 `ANALYST_SYSTEM`의 핵심 탐색 지침은 아래와 같습니다.

```
1. Read the first 60 lines of _index.md - its "Where to start" map - and pick
   the one or two files the question needs. …
2. Open a file by reading its first 60 lines: a long node begins with a
   "Current picture" section and names its other sections. Stop as soon as
   the question is answered.
3. Otherwise search that file for the term or the section heading you need …
Cite the [source | as-of] provenance the wiki carries on every fact, and report
a line marked CONFLICT as a conflict, with both sides. …
If the wiki does not answer the question,
say plainly "Not in the wiki" first and name what document would be
needed - never guess.
```

노트북에 저장된 네 번째 질의인 2025 회계연도 매출 질문은 의도적인 함정 사례입니다. 저장된 답변은 위키에 해당 정보가 없다는 선언(Not in the wiki)으로 시작해 대상 기업이 2024-10-17 비공개 기업으로 전환되어 FY2025 10-K 공시가 존재할 수 없다는 사실과 위키 내 최신 수치가 FY2023 매출임을 밝히고 확인에 필요한 내부 자료명을 제시합니다. EBITDA 질의에서도 공식 보고치 $235.4M과 신용계약 기준 추정치 약 $252M은 직접 비교가 불가능하다고 선을 그은 뒤 검증에 필요한 신용계약 1.1절과 분기 준수 증명서를 지목합니다(단 노트북은 분석가가 정보를 놓칠 수 있으므로 부재 답변 시 원문 재확인을 권고함).

### 노트북 저장 로그로 확인한 25개 배치, 16.5분, $16.02 빌드 실측치

노트북에 보존된 2026-11-01 core 티어 공식 실행 기록을 보면 SEC 공시 8건과 합성 문서 2건이 약 120,000자 단위의 25개 배치, 총 29개 파일로 분할되었습니다. 추출기 25개가 기동 12초 시점에 동시 착수해 213초에 마쳤고 이어서 해소기 110초, 분석기 약 5분, 정리기 약 6분이 소요되어 총 987초인 16.5분 만에 빌드가 종료되었으며 README는 전체 노트북 소요 시간을 약 23분으로 적고 있습니다. 사전 예상 비용은 $25.77이었으나 실제 플랫폼 과금액은 $16.02로 집계되었습니다.

```
        wiki-builder:   1 threads,      157,957 tokens in,      5,464 out, list $0.21, priced $0.21
      wiki-extractor:  25 threads,   57,666,556 tokens in,    940,950 out, list $3.50, priced $1.41
       wiki-resolver:   1 threads,    3,059,967 tokens in,     31,447 out, list $0.28, priced $0.07
       wiki-analyzer:  25 threads,  133,012,585 tokens in,  1,222,507 out, list $11.50, priced $2.57
      wiki-organizer:   1 threads,    4,190,779 tokens in,    101,355 out, list $0.54, priced $0.12
         all threads: list $16.03, priced $4.39 (tokens only)
```

가장 큰 비용 비중은 원문 전체를 재독해하며 검증하는 분석기 단계인 $11.50에서 발생했습니다. 해소 에이전트는 열린 질문 중 9건을 해결하고 1건을 해결 불가인 `CONFIRMED UNRESOLVABLE`로 확정한 뒤 나머지 303건은 알려진 공백으로 남겼습니다. 완성된 스토어에는 엔티티 121개와 문서별 파일 각 29개씩 총 212개 파일, 1,227,185바이트가 생성되었고 누적 쓰기 버전은 신규 212회와 수정 884회를 합쳐 1,096회였습니다. 사후 무결성 검사에서는 미생성 노드를 가리키는 링크 30개와 중복 명칭 6개가 보고되었고 색인 누락은 0건이었으며 최대 파일인 `entities/squarespace.md`는 102,386바이트로 스토어 상한인 100KB 경계에 근접했고 `escalations.md`는 94,901자였습니다.

별도 분리해 둔 샘플 질문 6개를 위키 기반 Haiku와 원문 직접 검색 Sonnet에 각각 실행한 비교 로그에서는 평균 비용이 $0.004 대 $0.070으로 6문항 모두 위키 방식이 저렴했으며 이 수치 기준 손익분기점은 약 244회 질의입니다(노트북은 6문항이 정식 벤치마크가 아닌 단순 예시임을 명시).

### 21개 문항과 27회 반복 실행으로 측정한 공식 벤치마크

*[그림] 프로젝트 팀이 공개한 정식 벤치마크 결과입니다. 정답지가 있는 21개 질문을 대상으로 27회 실행 및 2종의 채점 모델로 산출한 평균 점수와 95% 신뢰구간이며 원본 문항과 채점 기준표는 저장소에 포함되지 않았습니다. 출처: knowledge-wiki 노트북 첫 셀 내 assets/wiki\_benchmark.png (MIT)*

그래프 수치를 정리하면 위키 기반 Haiku가 91.9 ± 0.7점이고 건당 $0.0056, 원문 검색 Sonnet이 92.8 ± 0.5점이고 건당 $0.086, 위키 기반 Sonnet이 92.6 ± 0.6점이고 건당 $0.064, 원문 검색 Haiku가 88.9 ± 0.6점이고 건당 $0.0066입니다. 경량 모델은 사전 증류된 위키 덕분에 정확도가 약 3점 상승했고 대형 모델은 동일 정확도에서 질의 비용이 약 1/4로 감소했습니다. 채점 모델별 세부 점수는 위키 Haiku가 93.7 및 90.2, 원문 Sonnet이 94.5 및 91.1입니다. 노트북은 해당 벤치마크가 Not in the data room으로 답하던 구버전 프롬프트 문구로 측정되었다는 점과 전체 빌드를 Sonnet 5.5 단독으로 수행할 경우 약 $62가 든다는 참고치도 함께 밝히고 있습니다.

### 공식 문서가 직접 명시한 아키텍처 및 데이터 보존 한계

README와 노트북에 기재된 구조적 제약도 명확합니다. 메모리 스토어의 개별 파일 크기 상한이 100KB이므로 문서 수가 늘어나면 주요 법인 노드와 `escalations.md`를 링크로 분할해야 합니다. 복수의 워커가 공유 엔티티 파일에 동시 기록하는 과정에서 가장 경합이 심한 페이지 기준 약 5%의 줄 유실이 발생하나, 다수 문서의 수치를 한곳에 모아 충돌을 드러내는 이점이 더 커서 감수한 트레이드오프라고 설명합니다. 단일 실행당 동시 활성 스레드는 64개로 제한되어 수백 개 배치 규모에서는 빌드를 분할 실행해야 하며 신규 문서 유입 시 전체 재빌드가 필요합니다(질의 로그 기반 점진 갱신은 별도 Dreaming 쿡북 주제로 분리됨).

보안 및 규정 준수 측면에서 Managed Agents 세션은 무보관(zero data retention) 및 HIPAA 적용 대상이 아닙니다. 세션에 읽힌 원문 데이터는 명시적으로 삭제할 때까지 플랫폼에 남으며 노트북 마지막 셀의 보관(archive) 호출만으로는 데이터가 지워지지 않으므로 불필요 시 직접 삭제 API를 호출해야 합니다. 로컬 실행 감사 로그 역시 원문 발췌를 포함하므로 저장소 외부의 소유자 전용 임시 폴더에 기록하며 외부에서 수령한 Office 문서는 격리 환경에서 평문으로 변환한 뒤 투입하라고 권고합니다.

## 동일 포맷으로 구축한 로컬 Fieldbook 위키 실구동 대조

Fieldbook의 `wiki/` 디렉터리는 위 Agent Knowledge 포맷을 Managed Agents 플랫폼 없이 순수 로컬 파일과 서브에이전트 규칙으로 이식한 사례입니다. 개별 분석 글을 작성한 에이전트가 곧바로 위키 노드를 추출해 기록하며, 원본 노트북의 열람 및 질의 검증 절차를 `~/Desktop/Dev/OSS` 경로에서 LLM 호출 없이 Python 스크립트만으로 직접 수행했습니다.

### 39편 원문에서 추출된 72개 엔티티 노드와 실행 상태 분류

```
python3 tools/wiki.py list
```

*실행 결과*

```
a2a | protocol | partly-tried | A2A(Agent2Agent). 클라이언트와 에이전트, 또는 에이전트끼리 JSON-RPC로 메시지를 주고받는 프로토 …
a2ui | protocol | partly-tried | 에이전트가 코드 대신 컴포넌트 목록과 데이터를 JSON으로 보내면 앱이 카탈로그에 등록된 컴포넌트로만 그리는 프로 …
ag-ui | protocol | reference-only | AG-UI. 에이전트와 프런트엔드 앱 사이에 이벤트를 주고받는 프로토콜. 위키에서는 직접 돌려 보지 않았고 …
agency-agents | tool | partly-tried | 18개 분야 전문가 역할(프론트엔드·디자인·마케팅 등)을 마크다운 파일 283개로 쓴 에이전트 페르소나 …
…
thinkrail | tool | reference-only | ThinkRail(JetBrains/thinkrail). pi 코딩 에이전트를 프로세스 안에서 돌리는 Jet …
truss | tool | partly-tried | Truss. 에이전트가 쓰는 코드를 전제로 만든 프로토타입 프로그래밍 언어(Bret Taylor, 2026-11-30 …
understand-anything | tool | partly-tried | 코드베이스를 tree-sitter 스크립트와 LLM 서브에이전트로 분석해 .ua/knowled …

# articles (sources/)
2026-12-01-a2ui | 에이전트가 보낸 JSON이 화면이 되기까지, A2UI를 모델 키 없이 돌려 봤어요
…
2026-12-02-nvdriver | NVIDIA 드라이버를 Rust로 갈아 끼운다는 nvdriver, 주장과 검증과 위험을 나눠 읽어 봤어요
```

목록 조회 시 각 노드의 slug, 분류 타입, 직접 실행 여부, 한 줄 설명이 출력됩니다. M&A 도메인 어휘 대신 tool, mcp-server, agent-skill, concept 등의 기술 분류를 사용하며 원본 스키마에 없는 `status` 필드(tried, partly-tried, reference-only)를 추가해 실제 구동 확인본과 문서 기반 정리본을 명확히 구분했습니다.

```
ls wiki/entities/*.md | wc -l      # 원문, 원문별 파일, 주의점 줄, llms 파일도 같은 식으로
```

*실행 결과*

```
$ ls wiki/entities/*.md | wc -l
      72
$ ls wiki/sources/*.md | wc -l
      39
$ ls site/2026-*.html | wc -l
      39
$ ls wiki/relations/*.md | wc -l
      39
$ ls wiki/metrics/*.md | wc -l
      39
$ ls wiki/open_questions/*.md | wc -l
      39
$ grep -cE '^[0-9]+\. |^### [0-9]+' wiki/cautions*.md
wiki/cautions-low.md:97
wiki/cautions-medium.md:88
wiki/cautions.md:22
$ wc -c wiki/cautions*.md
   41620 wiki/cautions-low.md
   50758 wiki/cautions-medium.md
   42444 wiki/cautions.md
  134822 total
$ wc -c llms.txt llms-full.txt
   47937 llms.txt
 1653538 llms-full.txt
 1701475 total
```

집계 시점 기준 전체 엔티티 노드는 72개(tool 33, concept 21, agent-skill 10, protocol 4, mcp-server 3, design-system 1)이고 원문 소스는 39편입니다. 원문마다 relations, metrics, open\_questions 파일이 1대1로 생성되어 각각 정확히 39개씩 존재하며, 원본의 `escalations.md` 역할은 중요도별 파일 3개로 나뉜 주의점 목록 207개(high 22, medium 88, low 97)가 맡습니다. 실행 상태별 분포는 tried 17개, partly-tried 41개, reference-only 14개였습니다.

### 검증 완료된 MCP 서버 목록과 핵심 주의점을 위키 검색만으로 도출하기

원본의 읽기 전용 분석가 절차를 그대로 모사해 지금까지 직접 구동해 본 MCP 서버 목록과 핵심 주의점을 위키 검색 명령만으로 추적했습니다.

```
python3 tools/wiki.py search "MCP 서버" --limit 8
```

*실행 결과*

```
# matching nodes
entities/agent-memory.md — 에이전트 메모리(세션 기억). 코딩 에이전트의 세션 기록·결정·교훈을 세션과 에이전트를 넘어 다시 꺼내 쓰게 하는 저 …
entities/agentmemory.md — 코딩 에이전트(Claude Code, Codex, Cursor 등)의 세션을 훅으로 기록해 로컬 서버에 모으고 BM25 …
entities/astryx.md — Meta가 공개한 React 19 디자인 시스템(컴포넌트 174개, 테마, 페이지 템플릿 58개)과 에이전트용 CLI·MCP 서 …
entities/bifrost.md — Maxim의 오픈소스 AI 게이트웨이(Go 단일 바이너리, 웹 UI 포함). 여러 LLM 공급자를 OpenAI 호환 API 하 …
entities/chrome-devtools-mcp.md — Chrome DevTools 팀이 만든 MCP 서버. 에이전트가 Chrome을 띄워 콘솔, 네트워크, 성 …
entities/claude-code.md — Claude Code. 위키의 도구들이 MCP 서버, 플러그인, 스킬, 훅, 서브에이전트, CLAUDE.md로 붙는 호 …
entities/craft-anything.md — 웹사이트·앱·게임을 조사 도구로 살펴보고(Study) 코딩 에이전트에게 다시 만들게 한 뒤(Build) 원본과 세 …
entities/diagram-design.md — 코딩 에이전트가 52가지 다이어그램(아키텍처, 시퀀스, 트리맵 등)을 HTML 파일 하나(인라인 SVG)로 브랜드 …
…
# lines with every term (427)
entities/agent-egress.md:18: - 위키에서 에이전트의 바깥 길목에 세워 본 도구는 [[pipelock]] 하나다. 같은 포트에 fetch(`/f …
…
```

초기에 넓은 키워드인 MCP 서버로 검색했을 때는 결과 상한(`--limit 8`) 안에 정작 핵심 허브인 `mcp` 노드가 포함되지 않았습니다. 내장 검색기가 별도 가중치 순위 없이 파일명 알파벳순으로 결과를 자르기 때문이며(전체 매칭 줄은 427개), 원본 프롬프트가 키워드 검색보다 `_index.md`의 상단 탐색 지도를 먼저 읽도록 강제한 이유가 그대로 재현되었습니다. 검색어를 좁히자 즉시 대상 노드가 특정되었습니다.

```
python3 tools/wiki.py search "띄워 본 MCP" --limit 5
```

*실행 결과*

```
# matching nodes
entities/chrome-devtools-mcp.md — Chrome DevTools 팀이 만든 MCP 서버. 에이전트가 Chrome을 띄워 콘솔, 네트워크, 성능 트레이스를 텍스트로 읽게 한다 …
entities/mcp.md — Model Context Protocol. 에이전트(클라이언트)가 서버의 도구 목록을 받아 호출하는 프로토콜. 위키에서 띄워 본 MCP 서버 열둘(chrome-dev …
…
# lines with every term (8)
…
entities/mcp.md:18: - 직접 띄워 본 MCP 서버는 열둘이다(was 여덟 until 2026-12-01, per 2026-12-01-agentmemory, 2026-12-01-age …
```

첫 매칭 위치인 `entities/mcp.md:18`을 확인하기 위해 해당 노드를 열람했습니다.

```
python3 tools/wiki.py show mcp
```

*실행 결과*

```
---
name: mcp
…
  status: partly-tried
  last_verified: 2026-12-01
…
## Current picture

- 직접 띄워 본 MCP 서버는 열둘이다(was 여덟 until 2026-12-01, per 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01- …
…
- 가장 중요한 주의점은 서버가 넘기는 범위다. [[chrome-devtools-mcp]]는 브라우저 내용 전체를 노출하고, [[qmd]] HTTP 서버와 [[mastra]] dev 내장 서버에는 …
…
다른 섹션: Servers compared, chrome-devtools-mcp server, astryx server, qmd server, mastra servers, diagram-design …
```

상단 Current picture 첫 줄에 직접 띄워 본 MCP 서버가 12개라는 현재 값과 함께 과거 6개에서 8개를 거쳐 갱신되었다는 `was X until 2026-12-01` 이력 문구가 한 줄 안에 그대로 보존되어 있었습니다. 핵심 위험 요소 역시 서버가 외부에 노출하는 접근 범위라는 요약 문장과 하단 Security 섹션 포인터로 즉시 연결되었습니다.

```
python3 tools/wiki.py show mcp --section Security
```

*실행 결과*

```
## Security

- MCP 서버가 클라이언트(에이전트)에 브라우저 내용 전체를 노출하는 유형이라, 서버 README가 민감 정보를 공유하지 말라고 경고한다. [source: 2026-12-01-chrome-devt …
- [[qmd]] HTTP MCP 서버에는 인증이 없다. 기본은 localhost만 열고 Origin/Host 검사로 웹 페이지가 인덱스를 읽지 못하게 막는다. [source: 2026-12-01- …
- [[mastra]] 내장 MCP는 dev에서 인증 없이 열리고 Host 검사로 LAN IP를 막았다. 하지만 같은 dev 서버의 REST API(`/api/tools`)는 기본 바인딩(`*:<p …
…
- CONFLICT(README 대 코드, 같은 원문 안): [[open-design]] README(2026-12-01-open-design, 2026-12-01)는 MCP 보안 모델을 "Read …
…
플래그와 환경변수로 막는 방법은 [[cautions]]에 순위대로 있다.
```

단일 문헌 내부의 모순을 표기하기 위해 Fieldbook이 확장한 `CONFLICT(README 대 코드, 같은 원문 안)` 패턴도 확인됩니다. Open Design의 README는 기본 읽기 전용이라고 설명하지만 실제 코드에는 쓰기 도구가 10개 등록된 사례 등을 기록한 표시이며, 이어서 전체 주의점 파일에서 MCP 관련 회피 수칙을 검색했습니다.

```
python3 tools/wiki.py search "MCP 피하기" --limit 20
```

*실행 결과*

```
# lines with every term (41)
cautions-low.md:21: 122. [[floorplan]] — 지도 서버(`serve.mjs`)는 시작할 때 PATH와 `~/.local/bin`의 `claude`, ` …
cautions-low.md:24: 125. [[rea]] — README FAQ에 따르면 분석은 로컬에서 하지만 에이전트가 받은 도구 결과는 모델 제공자의 데이터 정책을 따른다. …
cautions-low.md:38: 139. [[chrome-devtools-mcp]] — npm 레지스트리로 새 버전을 주기적으로 확인하고 `~/.cache/chrome-devt …
…
cautions-low.md:81: 182. [[knowledge-work-plugins]] — 플러그인마다 세션에 늘 드는(Always-on) 토큰 편차가 크다: small-bu …
cautions-medium.md:10: 23. [[mastra]] — `mastra dev`는 `server.host`나 `MASTRA_HOST`가 없으면 `*:<port>`(모 …
cautions-medium.md:12: 25. [[legacy-modernization-agents]] — 포털 `McpChatWeb/Program.cs`가 `ListenAnyI …
…
```

총 41줄이 매칭되었으나 파일명 정렬 순서 탓에 `cautions-low.md`의 122번 항목이 최상위 위험 파일인 `cautions.md`보다 먼저 출력되는 한계가 드러났습니다. 그럼에도 좁힌 검색과 `show` 두세 번의 호출만으로 직접 구동한 12종 서버(chrome-devtools-mcp, astryx, qmd, mastra, diagram-design, craft-anything, fast-anything, rea, agentmemory, agentsview, headroom, bifrost) 명단과 최대 위험 요인(브라우저 전체 노출, 무인증 HTTP 바인딩, 전체 에이전트 호출 권한) 및 각 사실의 2026-12-01 기준 출처 원문을 정확히 회수할 수 있었습니다.

### 스키마 구문 검사 통과와 의도된 미생성 링크 확인

```
python3 tools/wiki.py check
```

*실행 결과*

```
_schema.md: link to missing node [[slug]] (fine if intentional)
_schema.md: link to missing node [[slug]] (fine if intentional)
_schema.md: link to missing node [[slug]] (fine if intentional)
entities/agentmemory.md: link to missing node [[iii]] (fine if intentional)
entities/truss.md: link to missing node [[formal-verification]] (fine if intentional)
relations/2026-12-01-agency-agents.md: link to missing node [[cursor]] (fine if intentional)
relations/2026-12-01-agency-agents.md: link to missing node [[antigravity]] (fine if intentional)
relations/2026-12-01-agentmemory.md: link to missing node [[iii]] (fine if intentional)
relations/2026-12-01-ecc.md: link to missing node [[cursor]] (fine if intentional)
relations/2026-12-01-git-ai.md: link to missing node [[gitaly]] (fine if intentional)
relations/2026-12-01-git-ai.md: link to missing node [[scion]] (fine if intentional)
relations/2026-12-01-git-ai.md: link to missing node [[git]] (fine if intentional)
relations/2026-12-01-git-ai.md: link to missing node [[git-worktree]] (fine if intentional)
relations/2026-12-01-git-ai.md: link to missing node [[sparse-checkout]] (fine if intentional)
relations/2026-12-01-truss.md: link to missing node [[formal-verification]] (fine if intentional)
0 problems
(exit 0)
```

`wiki.py check` 실행 결과 구문 오류는 0 problems로 통과했습니다. 함께 출력된 15건의 미해결 링크는 아직 본문 노드가 작성되지 않은 예정 주제(formal-verification, cursor, gitaly 등)를 가리키는 redlink와 `_schema.md` 내부의 예시용 `[[slug]]` 3건으로 원본 설계 의도와 부합합니다.

### 원본의 집합 무결성 감사를 재현해 발견한 중복 별칭 74쌍

구문 검사만 수행하는 기본 `check`를 넘어 원본 노트북의 사후 감사 함수(`export_report`)와 유사하게 전수 원문 연결 여부와 별칭 중복을 점검하는 읽기 전용 스크립트 `work/knowledge-wiki/wiki_extra_checks.py`를 작성해 실행했습니다.

```
python3 -I wiki_extra_checks.py wiki
```

*실행 결과*

```
entity nodes: 72, sources: 39
relations: 39 files, sources without one: none
metrics: 39 files, sources without one: none
open_questions: 39 files, sources without one: none
sources listed by no entity node: none
sources listed by the most nodes: [('2026-12-01-thinkrail', 16), ('2026-12-01-open-design', 15), ('2 …
shared aliases (one name, more than one node): 74
  '$hallmark': ['codex', 'hallmark']
  '.claude-plugin': ['knowledge-work-plugins', 'plugin-format']
…
  'ai slop': ['ai-slop', 'impeccable']
  'ai slop detector': ['ai-slop', 'impeccable']
…
```

점검 결과 39편의 원문 모두 3종의 부속 파일을 빠짐없이 갖추고 있었고 최소 하나 이상의 엔티티 노드 `sources`에 출처로 연결되어 파일 수준의 전수 처리 검증을 통과했습니다. 반면 두 개 이상의 노드가 동일한 별칭을 공유하는 중복 쌍이 74개 발견되었는데 원본 공식 실행 기록에서는 6개였습니다. 원본 정리기 프롬프트에는 단일 명칭은 단일 노드에만 귀속시킨다는 중복 별칭 제거 규칙이 있으나 Fieldbook 스키마에는 해당 조항이 빠진 상태에서, 기존 도구 노드로부터 개념 노드를 분리할 때 `knowledge-work-plugins`와 `plugin-format` 간 8개, `ai-slop`과 `impeccable` 간 6개, `cowork`와 `knowledge-work-plugins` 간 5개처럼 양쪽에 별칭이 그대로 남은 결과로 추정됩니다. 부분 문자열 매칭에서는 누락이 없으나 별칭으로 단일 노드를 특정하려는 에이전트에는 모호성을 유발합니다.

### 플랫폼 스토어 대신 로컬 파일과 인박스 큐로 재설계한 Fieldbook 구조

*[그림] 원본 Managed Agents 파이프라인 4a4224b 기준과 wiki/\_schema.md 기반 로컬 Fieldbook 위키 구축 흐름을 나란히 대조한 자체 작성 도식입니다.*

Fieldbook에서는 개별 블로그 글 한 편이 원본의 단일 배치에 대응합니다. 분석 에이전트가 저장소를 검증해 사람용 글인 `site/` 문서를 작성하면 `tools/html2md.py`가 이를 `wiki/sources/<slug>.md`로 변환해 위키 내부에 함께 보관하므로 열람 측이 인용된 원문을 즉시 대조할 수 있습니다. 이어서 동일 에이전트가 추출기 역할을 맡아 담당 도구의 엔티티 노드와 `relations|metrics|open_questions/<slug>.md` 파일만 직접 생성하고, MCP 같은 공유 허브 노드나 전체 주의점 목록에 추가할 항목은 `_inbox/<slug>.md`에 대상 경로를 지정해 적재합니다. 이후 단일 정리 담당이 인박스 항목들을 공유 노드, `cautions*.md`, `_index.md`, `SKILL.md`에 일괄 병합한 뒤 비우며 최종적으로 `build_index.py`와 `build_llms.py`가 116개 링크를 담은 47,937바이트의 `llms.txt` 및 1,653,538바이트 통합본 `llms-full.txt`를 생성합니다.

```
head -c 900 llms.txt
```

*실행 결과*

```
# Fieldbook

> 직접 써 보고 정리한 AI·FE 개발 도구와 개념의 지식 위키. 오픈소스, MCP 서버, 에이전트 스킬, 프로토콜, 개념, 아키텍처를 다룬다. 사람이 읽는 글은 site/, LLM용 위키는 wi …

Start with wiki/SKILL.md, then wiki/_index.md. Every fact line ends with [source: <article> | as-of: <date>]; …

## Wiki

- [How to read this wiki](wiki/SKILL.md): reading order, file layout, provenance and CONFLICT marks
- [Index](wiki/_index.md): where to start, one line per node
- [Cautions](wiki/cautions.md): security, privacy, telemetry and disk issues found while running tools, worst …

## Tools
```

가장 핵심적인 차이는 동시 쓰기 충돌을 막는 방식입니다. 원본은 병렬 워커들이 공유 엔티티 파일에 직접 쓰면서 발생하는 약 5%의 줄 유실을 감수하는 반면, Fieldbook은 단일 작성자 원칙을 공유 노드까지 확장해 일반 에이전트는 인박스에만 쓰도록 격리했습니다. 대신 별도의 해소기 및 재독해 분석기 단계를 생략했기 때문에 `open_questions/` 하위의 426개 질문이 미해결 상태로 누적되어 있으며(`RESOLVED` 및 `UNRESOLVABLE` 표기 0건) 원문과 위키를 재대조하는 2차 검증 계층도 없습니다.

### 위키 이력 줄에서 확인한 운영 중 개선 사례와 남은 과제

`was X until` 이력 보존 규칙 덕분에 위키가 확장되며 겪은 시행착오가 본문 안에 그대로 기록되어 있습니다. 측정 시점 기준 전체 엔티티 및 주의점 파일에 과거 정정 이력 18건과 CONFLICT 표기 23건이 존재하며 미실행 구상을 뜻하는 `(아이디어)` 표기가 247회, 미확인 추론인 `(추정)` 표기가 101회 명시되어 있습니다.

```
grep -o "CONFLICT" wiki/entities/*.md wiki/cautions*.md | wc -l    # 나머지 줄도 같은 식으로 셈
```

*실행 결과*

```
$ grep -c "CONFLICT" (entities, cautions)
      23
$ grep -c "CONFLICT(README 대 코드"
       7
$ grep "was .* until" lines
18
$ (아이디어) lines
     247
$ (추정) lines
     101
$ fact lines with [source:
4549
$ relations/metrics/open_questions lines
relations 480
metrics 1123
open_questions 426
```

**대형 주의점 파일 3분할과 번호 대응표 유지:** 원본이 100KB 파일 상한에 따른 분할 필요성을 경고했듯 Fieldbook 역시 2026-12-01 단일 `cautions.md`가 80KB를 넘기 직전 중요도별 3개 파일(현재 각 42,444, 50,758, 41,620바이트)로 분할했습니다. 이후 항목 수가 147개에서 172개, 203개, 207개로 늘어날 때마다 전체 순번을 재부여하면서 구형 번호와 신규 번호의 매핑 표를 머리말에 남겨 기존 원문의 번호 참조가 끊기지 않게 유지했습니다.

**개념 노드의 점진적 분화:** 중복 노드를 병합해 `MOVED TO` 스텁을 남기는 원본과 반대로 Fieldbook `SKILL.md`는 두 편 이상의 글에서 반복 등장하는 하위 주제(Codex, Mermaid, AI 슬롭, 소스맵, 프롬프트 인젝션, 외부 통신, 플러그인 포맷, Cowork, GPUI, pi, 오케스트레이션, 스펙 주도 개발 등)를 독립 개념 노드로 승격시키는 규칙을 운영 중이며 앞서 발견된 74쌍의 공유 별칭은 이 분리 과정에서 파생된 흔적으로 추정됩니다.

**단일 저장소 내 문서 대 코드 불일치 표기 확장:** 복수 문서 간 충돌을 뜻하던 원본 CONFLICT 규격을 확장해 README 설명과 실제 소스 동작이 어긋나는 사례를 `CONFLICT(README 대 코드)` 형태로 7건 기록했습니다(예: nvdriver의 V100 클럭 기본값 1107 MHz 불일치, Open Design의 기본 읽기 전용 문구 대 쓰기 도구 10개 존재, Project Starforge 의존성 에이전트 등).

**타 도구 교차 검증을 통한 과거 수치 정정:** 초기 Understand-Anything 분석 당시 레거시 샘플 `util.js`의 헬퍼 수를 11개로 기재했으나, 후속 Floorplan 검증에서 `grep -oE '^Util\.\w+ = function' js/util.js | wc -l` 명령으로 정확히 10개임을 확인한 뒤 기존 숫자를 삭제하지 않고 `was "헬퍼 11개" until 2026-12-01, per 2026-12-01-floorplan` 이력으로 남겼습니다.

**남은 개선 과제:** 스키마상 10줄 내외로 권장한 `_index.md` 상단 탐색 지도가 현재 22줄(7,898바이트)로 불어났고 전체 색인 파일도 66,495바이트에 달해 첫 60줄만 읽어도 17,218바이트가 소모됩니다. 검색 결과에 중요도나 제목 가중치 정렬이 없어 주의점 조회 시 low 등급 파일이 먼저 노출되는 문제도 개선이 필요합니다.

```
head -60 wiki/_index.md | wc -c    # 지도 섹션, 색인 줄 수, 전체 크기도
```

*실행 결과*

```
$ head -60 wiki/_index.md | wc -c
   17218
$ awk Where-to-start section | wc -c
    7898
$ grep -c "^- \[\[" wiki/_index.md
114
$ wc -c wiki/_index.md
   66495 wiki/_index.md
```

## 관리형 플랫폼을 걷어낸 로컬 이식의 구조적 한계

### 자동 버전 스냅샷과 실행 감사 원장의 부재

원본 메모리 스토어는 모든 쓰기 작업에 버전을 부여해 30일 내 롤백을 보장하며 이를 프롬프트 인젝션 오염을 막는 최후 방어선으로 삼습니다. 반면 이 글을 작성하던 시점의 로컬 Fieldbook 폴더는 git 초기화 이전 상태(`git rev-parse` 실행 시 not a git repository 반환)여서 잘못된 병합이나 덮어쓰기 발생 시 복구 수단이 없었습니다. 플랫폼 실행 원장도 없으므로 모든 배치가 빠짐없이 독해되었는지를 결과 파일 유무로만 간접 추정해야 하며 누적 빌드 토큰과 손익분기점 산출도 불가능합니다.

### 강제 읽기 전용 마운트 대신 프롬프트 지시에 의존하는 열람자

원본 분석가는 플랫폼 수준에서 `read_only` 마운트와 3개 조회 도구로 물리적 제한을 받지만, 로컬 Fieldbook 위키를 읽는 주체는 `llms.txt`나 `wiki/SKILL.md`를 전달받은 임의의 범용 LLM입니다. 파일 쓰기 차단이 순전히 지침 문장에만 의존하며 출처 인용 엄수나 부재 시 단정 금지 규칙 역시 호출 측 프롬프트 설정에 좌우됩니다. 대신 특정 벤더 API에 종속되지 않고 약 1.6MB 분량의 `llms-full.txt` 단일 파일을 통째로 주입하거나 로컬 `search` 스크립트로 필요한 줄만 발췌해 모든 모델에서 활용할 수 있는 범용성을 얻었습니다.

### 다중 에이전트 동시 작업 시의 파일 경합 위험

실제로 본문 조사를 진행하던 2026-12-02 14시 7분에서 9분 사이에도 병렬 작업 중이던 타 에이전트가 `cautions*.md`, `_index.md`, `SKILL.md`, `llms.txt`를 갱신했습니다. 인박스 분리 구조만으로는 파일 잠금이 보장되지 않아 정리 담당이 인박스를 읽는 도중 새 줄이 추가되면 함께 비워지거나, 복수의 정리 작업이나 빌드 스크립트가 동시 실행될 때 각자 시점의 파일로 `site/index.html`과 `llms.txt`를 재생성해 마지막 쓰기가 앞선 변경을 덮어쓰고 재부여된 주의점 번호 참조가 어긋날 위험이 있습니다(추정). 현재는 상위 오케스트레이터가 일반 작성 에이전트의 직접 빌드를 금지하고 인박스 기록만 허용하는 운영 규칙으로 충돌을 예방하고 있습니다.

로컬 운영 안정성을 높이려면 초기부터 위키 폴더를 git 저장소로 관리해 정리 단계 직전에 커밋 스냅샷을 남기고, 정리 담당이 인박스 파일을 원자적 이름 변경(rename)으로 먼저 격리한 뒤 읽도록 고치며, 빌드 직전에 전수 부속 파일 존재 여부와 빈 인박스 상태를 검증하는 게이트 스크립트를 추가하는 구성이 효과적입니다.

## 검토 결론으로 정리한 강점과 한계

### 확인한 강점

- 핵심 설계가 플랫폼 API가 아닌 평문 파일 규격에 담겨 있어 이식성이 뛰어납니다. `[source | as-of]`, CONFLICT, `was X until`, Current picture 구조가 로컬 마크다운에서도 그대로 작동해 세 차례 명령만으로 출처가 명시된 답변을 얻을 수 있었습니다.
- 수치 정정과 상태 변화가 사실 줄 내부에 누적되므로 헬퍼 수 정정(11에서 10)이나 검증 서버 수 증가 이력을 별도 커밋 로그 없이 위키 본문만으로 추적할 수 있습니다.
- 환각과 추측을 억제하는 프롬프트 방어선(위키 부재 명시, 전역 부재 단정 금지, 실행 원장 대조, 줄 단위 과금 최적화 배치)이 정교하게 설계되어 실무 에이전트 지침에 바로 차용하기 좋습니다.
- 원본 노트북 셀 전체에 실제 실행 출력과 단계별 과금액, 실패 처리 로그가 보존되어 있어 유료 API 구동 없이도 세부 동작을 검증할 수 있었습니다.

### 아쉬운 점과 한계

- 원본 튜토리얼 실행에 Managed Agents 베타 권한과 약 $16의 API 비용이 요구되며 공식 벤치마크의 원본 질의와 정답지가 비공개라 외부 재현이 불가능합니다.
- 원본조차 공유 엔티티 동시 쓰기 시 약 5% 줄 유실을 감수하고 열린 질문 313건 중 10건만 해소했으며, 해소 단계를 생략한 Fieldbook에는 426줄의 미해결 질문이 그대로 쌓여 있습니다.
- 로컬 이식 환경에서는 자동 버전 복구, 실행 감사 기록, 물리적 읽기 전용 강제가 빠지며 내장 검색기에도 중요도 순위 정렬이 없습니다.
- 단일 명칭 단일 노드 귀속 규칙을 빠뜨린 채 개념 노드를 분리하면서 74쌍의 중복 별칭이 발생했습니다.

> **주의: 사내 기밀 문서에 원본 노트북을 적용하기 전 확인할 데이터 정책**
>
> 공식 노트북 안내상 Managed Agents 세션은 무보관(zero data retention) 및 HIPAA 준수 대상이 아닙니다. 에이전트가 열람한 원문은 세션을 명시적으로 삭제하기 전까지 보관되며 노트북 마지막 셀은 단순 보관(archive)만 수행하므로 민감 문서를 다룬 뒤에는 반드시 `client.beta.sessions.delete`를 호출해야 합니다. 로컬 실행 로그 폴더에도 원문 내용이 기록되며 `ALLOW_WEB_RESEARCH` 활성화 시 문서 내 악성 지시문이 외부 검색 URL로 위키 내용을 유출할 수 있습니다(문서 기준 확인).

## 실무 적용 시나리오와 아이디어

### 기술 검증 노트를 에이전트 참조용 지식 위키로 축적하기, 직접 확인

Fieldbook 자체 운영으로 실증한 방식입니다. 39편의 개별 분석 글을 72개 엔티티 노드와 4,549개의 출처 명시 사실 줄(`[source:` 포함 줄)로 증류해 두었으며 셸 도구가 있는 코딩 에이전트는 `wiki.py search`로, 일반 채팅 LLM은 `llms.txt`로 즉시 참조합니다.

### 레거시 현대화 프로젝트의 구형 화면 명세 및 API 문서 증류, 아이디어

거의 변경되지 않으면서 버튼별 호출 API나 날짜 포맷 질의가 반복되는 구형 화면 정의서 묶음에 적합합니다. 화면 ID를 slug로 삼고 문서마다 다른 화면명을 별칭에 모은 뒤 명세 간 불일치를 CONFLICT로 박제해 두면 신규 화면 구현 에이전트가 매번 방대한 원문을 재탐색할 필요가 없습니다.

### 팀 디자인 시스템 토큰 및 아키텍처 의사결정 기록 관리, 아이디어

컴포넌트 설계 근거와 디자인 토큰 변경 내역을 위키로 증류해 두면 특정 속성의 채택 이유를 출처와 날짜 기반으로 정확히 답할 수 있으며 정책 변경 시 `was X until` 규칙으로 연혁을 남길 수 있습니다.

### 공개 문서 수십 건에서 수백 건 대상의 원본 Managed Agents 파이프라인 직행, 아이디어

외부 공개 공시처럼 데이터 보관 제약이 적고 문서 수가 많은 과제라면 버전 복구와 실행 감사가 내장된 원본 노트북의 `COOKBOOK_DOCS` 구성을 그대로 활용하는 편이 빠르며, 도메인 엔티티 타입 어휘와 추출 및 분석 프롬프트만 대상 문서에 맞춰 조정하면 됩니다.

## 검토 결론과 시작 가이드

knowledge-wiki의 핵심 가치는 특정 클라우드 플랫폼이 아니라 원문을 출처가 달린 원자적 사실 줄로 분해하고 데이터 충돌과 변경 연혁을 삭제 없이 보존하며 상단 요약 지도로 열람 비용을 낮추는 문서 규율에 있습니다. 로컬 파일 환경으로 옮기더라도 질의 응답 품질은 그대로 유지되나 플랫폼이 제공하던 버전 스냅샷과 실행 감사 및 쓰기 차단 장치는 별도로 보완해야 합니다.

유사한 에이전트 지식 베이스를 설계하려는 팀이라면 원본 노트북의 `WIKI_SCHEMA` 셀과 `prompts/organizer_system.md` 규칙부터 먼저 읽어 보기를 권하며 로컬 구축 시에는 첫날부터 git 저장소 연결과 단일 정리 담당 원칙을 적용해야 합니다.

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/claude-quickstarts.git
cd claude-quickstarts && git sparse-checkout set managed-agents/knowledge-wiki
cd managed-agents/knowledge-wiki
# 읽기만: README.md, prompts/, 노트북의 WIKI_SCHEMA·ANALYST_SYSTEM 셀
# 돌리려면(API 자격 증명, 약 $16): pip install -r requirements.txt
#   EDGAR_USER_AGENT 설정 → python3 fetch_data_room.py --tier=core → jupyter lab
```

## 부록: 조사 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Python 3.14.7, `git`, `gh`, 자체 도식 캡처용 uv 0.11.32 및 헤드리스 Chromium 기반 Playwright 1.63.0 |
| 직접 실행한 범위 | Fieldbook 로컬 위키 대상 `python3 tools/wiki.py list`, `search` 3회, `show mcp`, `show mcp --section Security`, `check`(0 problems), `ls`와 `grep` 및 `wc` 통계 집계, 읽기 전용 감사 스크립트 `wiki_extra_checks.py` 실행. 외부 LLM 호출 없음, 본 글의 신규 위키 노드 외 기존 위키 파일 수정 없음 |
| 미실행 범위 | 원본 노트북 전 셀, EDGAR 연락처 설정이 필요한 `fetch_data_room.py`, `fetch_real_deck.py`, `make_analyst_docx.py`, `pip install -r requirements.txt`. 원본 측 수치는 모두 노트북 내 2026-11-01 저장 출력 및 README 기록치 인용 |
| 라이선스 및 스타 | MIT, 스타 21,936개, 포크 3,611개 (anthropics/claude-quickstarts 전체 저장소 기준, 2026-12-02 GitHub API) |
| 분석 버전 | main 브랜치 커밋 4a4224b (2026-11-06, PR #534 동적 워크플로 재구축 본). 최초 유입은 2026-08-03 커밋 40a7a14이며 노트북 저장 실행 환경은 `anthropic` SDK 2.3.0 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-quickstarts`, 2.0MB, depth 1 및 blob 필터와 sparse 체크아웃으로 `managed-agents/knowledge-wiki` 하위 파일 26개만 수신 |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/knowledge-wiki`, 총 약 1.3MB: 메타데이터 00번 및 로컬 실행 출력 01~11번과 노트북 추출 텍스트 `notebook_dump.txt`, `notebook_rich_outputs.txt`를 담은 `logs/`, `diagrams/compare.html`, `shots/`, `wiki_extra_checks.py`, `image-sources.txt` |
| 폴더 밖에 남은 것 | 기존 uv 및 Playwright 공용 캐시 외 없음, 기동한 서버나 브라우저 창 없음 |
| 이미지 출처 | `01-official-how-it-works.png`, `02-official-flow.png`, `03-official-benchmark.png`: [knowledge-wiki/assets](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki/assets) 공식 라이트 테마 원본 이미지(`wiki_how_it_works.png`, `wiki_flow.png`, `wiki_benchmark.png`, 저장소 MIT). `10-diagram-compare.png`: `diagrams/compare.html`을 작성해 `tools/capture.py html`로 캡처한 자체 도식. 전체 출처 목록은 `work/knowledge-wiki/image-sources.txt`에 기록함 |

```
R=~/Desktop/Dev/OSS/repos/claude-quickstarts; W=~/Desktop/Dev/OSS/work/knowledge-wiki
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/claude-quickstarts.git $R
git -C $R sparse-checkout set managed-agents/knowledge-wiki
gh api repos/anthropics/claude-quickstarts; gh api "…/commits?path=managed-agents/knowledge-wiki"   # logs/00-repo-meta.txt
python3 -I -c '…json.load(notebook)…'                     # logs/notebook_dump.txt, notebook_rich_outputs.txt
cd ~/Desktop/Dev/OSS
python3 tools/wiki.py list                                # logs/01-list.txt
ls/grep/wc로 노드·원문·주의점·llms 파일 세기               # logs/02-counts.txt, 08-marks.txt, 11-index-size.txt
python3 tools/wiki.py search "MCP 서버" --limit 8         # logs/03a-search-mcp-broad.txt
python3 tools/wiki.py search "띄워 본 MCP" --limit 5      # logs/03-search-mcp.txt
python3 tools/wiki.py show mcp                            # logs/04-show-mcp.txt
python3 tools/wiki.py show mcp --section Security         # logs/05-show-mcp-security.txt
python3 tools/wiki.py search "MCP 피하기" --limit 20      # logs/06-search-mcp-cautions.txt
python3 tools/wiki.py check                               # logs/07-check.txt
python3 -I $W/wiki_extra_checks.py wiki                   # logs/09-extra-checks.txt
head -c 900 llms.txt                                      # logs/10-llms-txt.txt
cp $R/managed-agents/knowledge-wiki/assets/*.png $W/shots/
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/diagrams/compare.html $W/shots/10-diagram-compare.png --width 1200 --selector .wrap --wait 800
```
