---
name: 2026-12-02-knowledge-wiki
description: "원문 글: knowledge-wiki 형식으로 위키 짓기. knowledge-wiki는 천천히 바뀌는 문서 묶음을 에이전트 워크플로 한 번으로 마크다운 위키(Agent Knowledge format)에 증류해 두는 Claude Managed Agents quickstart예요. 그다음 질문부터는 그 위키만 읽기 전용으로 읽어 답해요."
metadata:
  type: "article"
  title: "knowledge-wiki 형식으로 위키 짓기"
  date: "2026-12-02"
  repo: "anthropics/claude-quickstarts"
  tags: ["AI", "에이전트 메모리", "지식 위키", "문서 정리"]
  reading_minutes: 31
  byline: "github.com/anthropics/claude-quickstarts 읽는 데 31분 main · 4a4224b (2026-11-06) · managed-agents/knowledge-wiki"
  human_page: "../../site/2026-12-02-knowledge-wiki.html"
---

# knowledge-wiki 형식으로 위키 짓기

knowledge-wiki는 천천히 바뀌는 문서 묶음을 에이전트 워크플로 한 번으로 마크다운 위키(Agent Knowledge format)에 증류해 두는 Claude Managed Agents quickstart예요. 그다음 질문부터는 그 위키만 읽기 전용으로 읽어 답해요.

## 요약

knowledge-wiki는 천천히 바뀌는 문서 묶음을 한 번 읽어 출처 붙은 마크다운 위키로 증류해 두고, 그다음 질문은 위키만 읽어 답하게 하는 Claude Managed Agents quickstart예요. 원본 노트북은 문서로만 읽었고, 같은 형식으로 지은 Fieldbook 위키를 직접 돌려 봤어요.

**판정: 규칙부터 빌려 올 만해요** 같은 문서 묶음에 비슷한 질문이 되풀이되는 팀이라면 노트북의 `WIKI_SCHEMA` 셀과 `prompts/organizer_system.md`부터 읽어 보세요. 로컬로 짓는다면 첫날부터 git에 두고 정리 담당은 하나만 돌리는 게 좋아요.

### 원본은 이렇게 돌아요

1. **메시지 하나**: 목표와 에이전트 넷의 이름만 보내면 리드 에이전트가 워크플로를 써요.
2. **추출**: 배치마다 문서를 끝까지 읽고 사실마다 `[source | as-of]`를 달아요.
3. **해소 · 분석**: 열린 질문을 풀고 배치를 다시 읽어 위키의 주장을 검증해요.
4. **정리**: 중복을 합치고 충돌은 `CONFLICT`, 바뀐 값은 `was X until`로 남겨요.
5. **읽기 전용으로 묻기**: 질문마다 새 세션에서 지도와 노드 머리만 읽고 출처를 달아 답해요.

### 형식은 빌려 왔는데 원본 글이 없었어요

Fieldbook의 `wiki/`는 처음부터 Anthropic quickstart 하나를 본떠 지었어요. README 첫머리에도 그렇게 적혀 있고요. 그런데 정작 그 원본이 왜 그렇게 생겼는지 정리한 글은 없었거든요.

FE 개발자에게도 먼 이야기가 아니에요. 레거시 화면을 새 스택으로 옮기다 보면 에이전트가 같은 명세서와 API 문서를 질문마다 처음부터 다시 뒤지죠. 같은 화면을 문서마다 다르게 부른다거나 나중 문서가 앞의 값을 바꿨다는 사실은 어느 한 구절에도 없어서, 검색으로는 매번 다시 맞춰 봐야 해요.

그래서 글을 둘로 나눴어요.

1. **앞부분: 원본 읽기**: README, 셀 44개짜리 노트북, 프롬프트 네 개, 스키마를 읽었어요. 키와 약 $16이 필요해서 돌리지는 않았어요.
2. **뒷부분: Fieldbook 돌려 보기**: 같은 형식으로 지은 위키에 `wiki.py`와 작은 점검 스크립트를 돌렸어요. 모델 호출은 없었어요.

### 한 번 증류해 두고 그다음엔 읽기만 해요

knowledge-wiki는 `anthropics/claude-quickstarts` 레포에 있는 튜토리얼이에요. 천천히 바뀌는 문서 묶음을 한 번 읽어 메모리 스토어에 평범한 마크다운 위키로 만들어 두고, 그다음 질문은 위키에서 답해요.

왜 한 번만 읽을까요? 노트북의 설명으로는 검색 인덱스가 구절은 찾아 주지만 가장 어려운 사실은 문서끼리 견줘 봐야 나오기 때문이에요. 이름이 같은 지표 둘, 이름이 셋인 회사 하나, 나중 공시가 뒤집은 숫자 같은 것들이죠. 위키는 이런 걸 지을 때 미리 풀어 두되 주장마다 출처를 달고 충돌은 충돌로 남겨요.

*[그림] 원본의 큰 그림이에요. 왼쪽은 위키를 짓는 세션 하나, 오른쪽은 질문마다 새로 여는 읽기 전용 세션이에요.*

비용 구조도 여기서 나와요. 문서 전체를 읽는 값은 지을 때 한 번만 내고, 질문 하나는 위키의 지도와 노드 머리만 읽어 몇 센트 아래로 끝난다는 거죠.

### 메시지 하나, 리드 에이전트 하나, 역할 넷

빌드 전체가 세션 하나, 메시지 하나예요. 메시지에는 위키 경로와 배치 목록, 그리고 에이전트마다 무엇을 하고 무엇을 기다리는지 한 문장씩만 들어가는데, 단계 순서는 이 문장들에서 나와요. 리드 에이전트는 워크플로를 직접 써서 시작할 뿐 문서는 읽지 않고요.

재미있게도 노트북은 그 워크플로를 그대로 믿지 않더라고요. 실행이 끝나면 플랫폼 기록과 맞대 보고 "둘이 다르면 기록이 이긴다"고 적어 뒀어요. 추출기마다 자기 배치를 실제로 읽었는지도 도구 호출로 확인해요.

규칙은 스토어에 맨 처음 심는 `/_schema.md`에 있어요. 모든 에이전트가 쓰기 전에 이 파일부터 읽는데, 그림 아래에 몇 가지만 옮겼어요.

*[그림] 짓는 쪽 흐름이에요. 메시지에 목표와 에이전트 넷의 이름만 적으면 리드 에이전트가 워크플로를 써서 실행해요.*

- 한 줄에 사실 하나, 모든 줄이 `[source: <doc> | as-of: <date>]`로 끝나요
- 같은 대상은 노드 하나에 모으고 다른 표기는 `aliases`에 넣어요
- 기준이 다른 숫자는 합치지 않고, 함께 참일 수 없는 진술은 `CONFLICT`로 둘 다 남겨요
- 나중의 정정이면 지금 값을 두고 옛 값을 `was X until`로 적어요
- relations·metrics·open\_questions는 자기 문서 파일에만 써요

### 기록된 실행은 배치 25개, 16.5분, $16

여기 숫자는 모두 노트북에 저장된 2026-11-01 실행과 README에서 옮긴 프로젝트 자체 측정값이에요. 공시 8개와 합성 파일 2개가 배치 25개로 나뉘었고, 추출기 25개가 한꺼번에 시작했어요. 돈은 대부분 문서 전체를 읽는 분석기에 들었는데 $11.50이었어요.

해소 에이전트는 열린 질문 9개를 풀고 1개에 `CONFIRMED UNRESOLVABLE`을 달았어요. 나머지 303개는 알려진 빈틈으로 남겼고요. 분석가는 "2025 회계연도 매출은?"이라는 함정 질문에 "Not in the wiki"로 답을 시작했다고 저장돼 있어요.

*[그림] 프로젝트가 스스로 잰 벤치마크예요. 질문 21개, 실행 27번, 채점 모델 둘의 평균이에요.*

- 16.5 분: 기록된 빌드 1회, 배치 25개에 세션 값 $16.02
- 91.9 대 92.8 점: 위키의 Haiku 대 원문을 뒤진 Sonnet (벤치마크)
- $0.0056 대 $0.086: 같은 비교의 답 하나 값, 약 1/15
- 약 240 개: 프로젝트 계산으로 짓는 값을 뽑는 질문 수

작은 모델은 위키 덕에 약 3점이 오르고, 큰 모델은 점수가 그대로인 채 답 값이 4분의 1쯤 줄어요. 다만 질문과 답 키가 레포에 없어서 다른 사람이 다시 재 볼 수는 없어요.

### Fieldbook 위키에 MCP를 물어봤어요

여기부터는 직접 돌린 부분이에요. 원본 분석가처럼 위키만 보고 "어떤 MCP 서버를 써 봤고 주의점은?"에 답해 봤어요. 처음엔 넓게 찾았는데 노드 8개가 나오고 정작 `mcp` 노드가 없더라고요. 검색이 순위 없이 파일 이름 순으로 내놓다 보니 잘린 거예요.

낱말을 좁히니 바로 `entities/mcp.md`가 나왔어요. Current picture 첫 줄은 "직접 띄워 본 MCP 서버는 열둘"인데, 그 줄 안에 여덟이었고 그 전에는 여섯이었다는 이력이 `was X until` 꼴로 남아 있었죠. 좁힌 검색과 show 두 번이면 출처 붙은 답의 뼈대가 나와요. 형식 검사는 0 problems였고요.

- 72 개: 노드, 원문 39편에서
- 207 개: 주의점 순위 (high 22, medium 88, low 97)
- 74 개: 같은 별칭을 가진 노드 쌍 (원본 기록된 실행은 6개)
- 426 줄: 열린 질문, 풀린 것은 0개

원본의 점검을 흉내 낸 스크립트도 돌려 봤어요. 원문 39편 모두 원문별 파일 세 개가 있었으니 "모든 입력이 읽혔다"는 파일 수준에서 통과한 셈이에요. 반면 별칭은 달랐어요. 원본 정리 담당은 한 이름을 한 노드에만 두는데 Fieldbook 스키마에는 그 규칙이 없거든요.

### Fieldbook은 이렇게 옮겼어요

Fieldbook에서는 원본의 "배치"가 글 한 편이에요. 글을 쓴 에이전트가 추출기 노릇까지 하는데, 자기 도구의 노드와 원문별 파일만 직접 써요. 공유 노드와 주의점에 들어갈 몫은 `_inbox/`에 적어 두면 정리 담당 하나가 혼자 합치고요.

원본과 가장 크게 다른 곳이 여기예요. 원본은 에이전트들이 공유 페이지에 바로 쓰고, 가장 붐비는 페이지에서 줄의 약 5%가 내용을 잃는 걸 받아들여요. Fieldbook은 인박스를 거치게 해서 그 손실을 피했지만 대신 해소와 분석 단계가 없어요.

*[그림] 원본과 Fieldbook을 나란히 그렸어요. 직접 그린 그림이에요.*

**원본 quickstart**

- Managed Agents 세션 하나와 메모리 스토어
- 추출 → 해소 → 분석 → 정리
- 버전 기록(30일 되돌리기), 실행 기록
- 분석가의 `read_only`를 플랫폼이 강제

**Fieldbook 위키**

- 로컬 파일, 글 한 편이 배치 하나
- 글 에이전트는 인박스에만, 정리 담당 하나가 합쳐요
- 해소·분석 단계 없음, git 저장소도 아니었어요
- 분석가는 `llms.txt`를 받은 아무 LLM

### 알게 된 것

읽어 보니 핵심은 Managed Agents보다 규칙 쪽에 있었어요. 출처 붙은 사실로 나눠 두기, 충돌과 옛 값을 지우지 않기, 지도와 요약을 위에 두기가 로컬 마크다운에서도 그대로 제 몫을 했거든요. 헬퍼 11개가 10개로 정정된 것처럼 위키가 무엇을 고쳤는지도 위키 안에서 읽혔어요.

빠진 건 플랫폼이 거저 주던 것들이에요. 버전 기록이 없으니 잘못된 정리 한 번을 되돌릴 길이 없고, 실행 기록이 없으니 누가 무엇을 읽었는지는 결과 파일 모양으로 짐작할 뿐이죠. 읽기 전용도 `SKILL.md`에 적힌 문장일 뿐 파일은 쓰기가 열려 있어요.

여러 에이전트가 동시에 쓸 때의 위험도 경계에서 생길 것으로 봤어요(추정). 정리 담당이 인박스를 읽는 사이 글 에이전트가 줄을 더하면 그 줄까지 지워질 수 있으니까요.

1. **그대로 옮겨진 것**: `[source | as-of]`, `CONFLICT`, `was X until`, Current picture
2. **빠진 것**: 버전 기록, 실행 기록, 강제된 읽기 전용, 검색 결과의 순위
3. **빌려 올 만한 것 (아이디어)**: 폴더를 git에 두고 정리 전에 커밋하기, 빌드 전에 인박스가 비었는지 세기

### 써 보니

**좋은 점**

- 규칙이 파일 형식에 들어 있어 로컬 마크다운에서도 통했어요
- Fieldbook 위키에 MCP를 물으니 명령 세 번으로 출처 붙은 답이 나왔어요
- `was X until` 덕에 고친 이력이 위키 안에서 읽혀요

**아쉬운 점**

- 원본은 Managed Agents(beta)와 API 크레딧이 있어야 돌아요
- 벤치마크 질문과 답 키가 레포에 없어 다시 잴 수 없어요
- Fieldbook은 해소 단계가 없어 열린 질문 426줄이 그대로예요

### 어디에 써먹을 수 있을까

- **도구 노트를 에이전트용 위키로 만들 때** [해 봤어요]: 글 39편이 노드 72개로 정리돼 있고 셸이 있는 에이전트는 `wiki.py search`로, 없는 LLM은 `llms.txt`로 읽어요.
- **옮기기 전 화면 명세 묶음을 위키로 만들 때** [아이디어]: 화면 ID를 slug로 두고 문서끼리 다른 값은 CONFLICT로 남기면 에이전트가 원문을 매번 뒤지지 않아도 돼요. 해 보지는 않았어요.
- **팀 디자인 시스템과 결정 기록을 위키로 둘 때** [아이디어]: 컴포넌트를 왜 그렇게 정했는지 출처와 날짜를 붙여 답할 수 있어요. 결정이 바뀌면 `was X until`로 남겨요.
- **원본 노트북을 그대로 돌릴 때** [아이디어]: 공개 문서처럼 수십에서 수백 개인 묶음이면 `COOKBOOK_DOCS`로 돌리는 편이 빨라요. 스키마 어휘와 프롬프트는 내 문서에 맞게 바꿔야 해요.

### 설치 전에 알아 둘 것

- [높음] 노트북에 따르면 Managed Agents 세션은 zero data retention·HIPAA 대상이 아니고, 정리 셀은 보관만 해서 `client.beta.sessions.delete`로 지워야 해요.
- [중간] `ALLOW_WEB_RESEARCH`를 켜면 문서에 심은 지시가 검색어나 URL로 위키 내용을 내보낼 수 있어요. 기본은 꺼짐이에요.
- [중간] 로컬로 옮기면 버전 기록이 없어 잘못된 정리 한 번을 되돌릴 길이 없어요.

### 원본을 읽어 보려면

노트북에 실제 출력이 저장돼 있어서 돌리지 않고도 위에서 아래로 읽을 수 있어요.

```
git clone --depth 1 --filter=blob:none --sparse https://github.com/anthropics/claude-quickstarts.git
cd claude-quickstarts && git sparse-checkout set managed-agents/knowledge-wiki
cd managed-agents/knowledge-wiki
# 읽기만: README.md, prompts/, 노트북의 WIKI_SCHEMA·ANALYST_SYSTEM 셀
# 돌리려면(API 자격 증명, 약 $16): pip install -r requirements.txt
#   EDGAR_USER_AGENT 설정 → python3 fetch_data_room.py --tier=core → jupyter lab
```

## 세 줄 요약

- knowledge-wiki는 문서를 질문마다 새로 뒤지는 대신 한 번 읽어 위키로 만들어 두는 패턴이에요. 리드 에이전트가 쓴 워크플로가 추출(배치마다) → 해소(하나) → 분석(배치마다) → 정리(하나)를 돌리는데, 사실마다 `[source | as-of]`를 달고 원문끼리 어긋나면 `CONFLICT`로, 바뀐 값은 `was X until`로 남겨요. 프로젝트가 잰 숫자로는 기록된 빌드에 약 $16이 들었고 위키로 답하는 Haiku는 원문을 뒤지는 Sonnet보다 0.9점 낮지만 답 하나 값은 약 1/15이에요.
- API 자격 증명과 Managed Agents가 있어야 하고 약 $16이 드는 노트북이라, 돌리지 않고 문서·코드·저장된 출력으로 읽었어요. 대신 같은 형식으로 지은 Fieldbook 위키(노드 72, 원문 39, 주의점 207)에 `wiki.py`를 돌려 봤는데, "어떤 MCP 서버를 써 봤고 주의점은?"에 출처 붙은 답이 나왔고 형식 검사도 0 problems였어요. 원문별 파일은 39편 모두 있었지만 같은 별칭을 가진 노드 쌍이 74개였고, 열린 질문 426줄은 하나도 풀리지 않았어요.
- 규칙은 로컬 파일과 서브에이전트로 옮겨도 거의 그대로 살아요. 빠지는 건 플랫폼이 주던 버전 기록, 실행 기록, 강제된 읽기 전용이고요. 같은 문서 묶음에 비슷한 질문이 되풀이되는 팀이라면 스키마부터 빌려 오길, 여러 에이전트가 동시에 쓴다면 git 같은 버전 기록부터 붙이길 권해요.

> **주의: 이 글은 원본 노트북을 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> 노트북을 돌리려면 Anthropic API 자격 증명과 Managed Agents(beta)가 있어야 하는데, 기록된 실행 한 번에 목록가로 약 $16이 들어요. 예제 공시를 SEC EDGAR에서 받으려면 이름과 이메일을 `EDGAR_USER_AGENT`로 보내야 하고요. 이 노트는 키와 계정이 필요한 단계를 건너뛰기 때문에, 원본 쪽 숫자와 출력은 모두 README와 노트북에 저장된 2026-11-01 기록된 실행에서 옮긴 프로젝트 자체 측정값이에요. 직접 돌린 건 Fieldbook 쪽이에요. 같은 형식으로 지은 Fieldbook 위키에서 `python3 tools/wiki.py`의 `list`·`search`·`show`·`check`를 돌리고 파일을 셌어요. 원본 노트북의 점검을 흉내 낸 작은 읽기 전용 스크립트도 돌렸는데, 모델 호출은 한 번도 없었어요. 원본 레포는 knowledge-wiki 폴더만 sparse·shallow로 2.0MB 받았어요.

Fieldbook README 첫머리에는 "LLM이 읽는 지식 위키: knowledge-wiki의 Agent Knowledge format"이라는 문장이 있어요. 이 노트의 `wiki/`는 처음부터 Anthropic quickstart 하나를 본떠 지었거든요. 그런데 정작 그 원본을 따로 정리한 글은 없었어요. 형식은 빌려 왔는데 원본이 왜 그렇게 생겼는지는 어디에도 적어 두지 않은 셈이죠.

FE 개발자에게도 먼 이야기가 아니에요. 레거시 화면을 새 스택으로 옮기다 보면 에이전트가 같은 명세서, 같은 as-is 화면 설명서, 같은 API 문서를 질문마다 처음부터 다시 뒤지죠. 같은 화면을 문서마다 다른 이름으로 부른다거나 나중 문서가 앞의 값을 바꿨다는 식의 사실은 문서 사이에 흩어져 있어서 어느 한 구절에도 없어요. 검색으로는 그걸 매번 다시 맞춰 봐야 하고요.

그래서 이번 글은 두 부분으로 나눴어요. 앞부분에서는 원본 quickstart를 README, 노트북, 프롬프트, 스키마로 읽어요. 뒷부분에서는 그 형식으로 지은 Fieldbook 위키를 실제로 돌려 보면서 무엇이 잘 옮겨졌고 무엇을 고쳐야 했는지 살폈어요.

## 한 번 증류해 두고 그다음엔 읽기만 해요

knowledge-wiki는 `anthropics/claude-quickstarts` 레포의 `managed-agents/knowledge-wiki` 폴더에 있는 튜토리얼이에요. README는 스스로를 "출처와 충돌을 지키는, 에이전트 검색용 지식 위키"라고 소개해요. 천천히 바뀌는 문서 묶음을 두고 같은 종류의 질문을 반복해서 받는 에이전트를 만드는 개발자가 대상이고요. 문서를 한 번 읽어 Claude Managed Agents의 메모리 스토어에 평범한 마크다운 위키로 만들어 두면 그다음부터는 위키에서 답해요. 쓰임새로는 이 노트북의 예제인 M&A 실사와 법률 증거 개시, 제품 문서 위의 고객 지원을 들어요.

*[그림] 원본의 큰 그림이에요. 왼쪽은 위키를 짓는 세션 하나(추출 → 해소 → 분석 → 정리), 오른쪽은 질문마다 새로 여는 읽기 전용 세션이에요. 출처: anthropics/claude-quickstarts knowledge-wiki README의 assets/wiki\_how\_it\_works.png (레포 MIT)*

왜 한 번만 읽을까요? 노트북의 답은 이래요. 검색 인덱스는 구절을 찾아 주지만 가장 어려운 사실은 문서끼리 견줘 봐야 나와요. 이름이 같은 지표 둘, 이름이 셋인 회사 하나, 나중 공시가 뒤집은 숫자 같은 것들이죠. 위키는 이런 걸 지을 때 미리 풀어 두는데, 주장마다 출처를 달고 충돌은 충돌로 남겨요. 예제를 보면 두 공시가 매수인의 손해배상 상한을 다르게 적은 건 두 출처와 날짜를 붙여 같이 남겨요. 중간에 오른 인수 가격은 평균 내지 않고 "바뀌었다"로 적고 제3자 추정치는 회사가 보고한 숫자보다 낮은 순위에 두고요.

### 짓는 값은 한 번, 묻는 값은 질문마다

이 패턴은 비용 구조로 보면 가장 빨리 이해돼요. 문서 전체를 읽는 비용은 지을 때 한 번만 내면 되고 질문 하나는 위키의 지도와 노드 머리만 읽어 몇 센트 아래로 끝나거든요. README에 따르면 벤치마크 평균으로 짓는 데 약 $19(추출 $4, 정리 $15)가 드는데, 노트북에 기록된 실행은 약 $16이었어요. 위키로 답하는 작은 모델 Claude Haiku 5.5는 원문을 직접 뒤지는 큰 모델 Claude Sonnet 5.5와 1점 안쪽으로 맞으면서 답 하나 값은 약 1/15이에요. 그래서 프로젝트 계산으로는 질문이 약 240개 쌓이면 짓는 값을 뽑아요. 문서가 클수록 원문 검색이 읽을 양이 늘어나니 질문당 절약도 커질 거라고 보고요. 모두 프로젝트가 스스로 잰 숫자이고 조건은 아래 벤치마크에 적었어요.

예제 문서는 실제로 끝난 비상장화(take-private) 거래의 SEC 공시예요. 공시는 레포에 없어서 EDGAR에서 받아 와요. `example_data/`에는 내부 문서 역할을 하는 작은 합성 파일 두 개, Word 애널리스트 노트와 데이터 공급사 CSV만 들어 있어요. 그중 하나에는 회사가 보고한 EBITDA와 다른 기준으로 잰 추정치가 있어서 위키가 둘을 섞지 않는지 지켜볼 수 있죠.

## 문서와 코드로 살펴봤어요

폴더에는 셀 44개짜리 노트북 `distill_documents_into_knowledge_wiki.ipynb` 하나와 `prompts/`의 프롬프트 네 개, 2,979줄짜리 노트북 함수 모음 `utilities.py`, 공시 받기 스크립트가 있어요. Claude Code가 설치를 안내하게 하는 `CLAUDE.md`와 `skill.md`도 있고요. 노트북은 모든 셀에 기록된 실행의 실제 출력을 저장해 두었어요. 그래서 README 말대로 돌리지 않고도 사례 연구처럼 위에서 아래로 읽을 수 있고, 아래 원본 쪽 숫자와 출력도 이 저장된 출력에서 옮겼어요.

### 파이프라인은 메시지 하나, 리드 에이전트 하나, 역할 넷

*[그림] 짓는 쪽 흐름이에요. 내가 보내는 메시지에 목표와 에이전트 넷의 이름만 적어 두면 리드 에이전트가 그걸 읽고 워크플로를 써서 실행해요. 출처: knowledge-wiki 노트북 "Define the agents" 셀의 assets/wiki\_flow.png (레포 MIT)*

빌드 전체가 세션 하나, 메시지 하나, 워크플로 실행 하나, 세션 예산 하나예요. 메시지에는 위키 경로와 배치 폴더 목록, 그리고 에이전트마다 "무엇을 하고 무엇을 기다리는지" 한 문장씩만 들어가는데, 단계 순서는 이 문장들에서 나와요. 리드 에이전트 `wiki-builder`(기본 Sonnet 5.5)는 메시지를 읽고 워크플로를 직접 써서 시작할 뿐 문서는 읽지 않아요. 바뀌지 않는 규칙은 `prompts/lead_system.md`에 따로 있어요. 실패한 추출기·분석기는 한 번 더 돌리고 그래도 추출하지 못한 배치가 남으면 다음 단계로 넘어가지 않고 실행을 끝내요. 일부 문서로만 지은 위키는 빠진 문서가 아무 말도 하지 않은 것처럼 답하거든요. 나머지 실패는 기록만 해 두었다가 끝나면 JSON 한 줄로 보고해요.

| 에이전트 | 단계 | 개수 | 하는 일 |
| --- | --- | --- | --- |
| `wiki-extractor` | 추출 | 배치마다, 병렬 | 배치를 끝까지 읽고 스키마대로 엔티티·관계·지표·열린 질문을 적어요 |
| `wiki-resolver` | 해소 | 하나 | 열린 질문 가운데 값어치가 큰 것부터 `RESOLVE_LIMIT`(10)개까지 풀어요. 위키를 먼저 본 다음 문서를 읽고 못 풀면 `CONFIRMED UNRESOLVABLE`과 요청할 문서 이름을 적어요 |
| `wiki-analyzer` | 분석 | 배치마다, 병렬 | 배치를 다시 읽어 위키에 적힌 주장을 검증하고 빠진 것을 채워요. 빨간 깃발은 `escalations.md`에 더하고요 |
| `wiki-organizer` | 정리 | 하나, 마지막 | 중복을 합치고 링크를 고쳐요. `_index.md`를 완성하고 `escalations.md` 순위를 매긴 뒤 `SKILL.md`를 써요 |

워커는 모두 파일 도구(read, write, edit, glob, grep)만 받고 네트워크 허용 목록이 빈 환경에서 돌아요. 셸은 꺼져 있고 도구를 부를 때마다 플랫폼의 `auto` 권한 정책을 거치죠. 해소 에이전트만은 `ALLOW_WEB_RESEARCH`를 켜면 sec.gov를 검색할 수 있어요. 기본값은 꺼짐이고 노트북도 믿지 못할 문서에는 끄라고 적어요. 문서에 심은 지시가 검색어나 URL에 위키 내용을 실어 내보낼 수 있거든요.

리드 에이전트가 쓴 워크플로는 노트북에 그대로 남아 있어요. 다섯 단계를 `step.parallel`과 `step.agent`로 묶은 모양인데, 아래는 노트북에 저장된 출력에서 줄인 거예요.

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

재미있게도 노트북은 이 코드를 그대로 믿지 않아요. 실행이 끝나면 리드 에이전트에게 워크플로를 다시 출력하게 한 뒤 그걸 플랫폼 기록(스레드, 단계, 도구 호출)과 맞대 봐요. "둘이 다르면 기록이 이긴다"고 적어 두었고, 추출기마다 자기 배치를 실제로 읽었는지도 도구 호출로 확인해요. 기록된 실행의 점검표는 이런 것까지 체크 표시로 남겨요. 단계가 선언한 순서대로 하나씩 돌았는지, 스레드 52개가 모두 만든 에이전트였는지, 입력 25개가 모두 읽혔는지, 해소 에이전트가 마지막 추출기가 끝나고 1초 뒤에 시작했는지까지요. 노트북이 맺는 설계 규칙 다섯 가운데 하나도 "설명된 것 말고 실제로 돈 것을 확인하라"예요.

### 스키마에 적힌 위키의 규칙

규칙은 노트북이 스토어에 맨 처음 심는 파일 `/_schema.md`에 있고 모든 에이전트가 쓰기 전에 이 파일을 읽어요. 프롬프트는 이 배치를 Agent Knowledge format이라고 부르는데, 모든 노드는 YAML frontmatter가 붙은 마크다운 파일이고 본문의 `[[wikilink]]`가 노드 사이 간선이 돼요. 규칙이 많아서 목록으로 옮길게요.

- **entities/<slug>.md**: 실제 대상 하나에 노드 하나예요. frontmatter에는 `name`, `description`, `type`과 함께 본 모든 표기(코드 이름 포함)를 담은 `aliases`가 들어가요. 본문은 주제별 `##` 아래 한 줄에 사실 하나씩이고 모든 사실이 `[source: <doc> | as-of: <date>]`로 끝나요. 읽는 쪽이 줄 단위로 검색하고 읽은 줄만큼 돈을 내거든요.
- **slug**: 소문자·숫자·하이픈만 써요. 파일을 만들기 전에 같은 대상의 다른 철자를 glob으로 찾아서 있으면 그 파일에 쓰고 내 철자는 별칭으로 넣어요. 그래서 "Squarespace, Inc.", "the Company", 이사회 자료의 코드 이름 "Pacific"이 한 파일로 모이죠.
- **relations/<doc-slug>.md**: 원문 하나에서 나온 관계를 `[[주어]] | 관계 | [[목적어]] | valid_from | valid_to | [source]` 꼴로 한 줄씩 적어요. 바뀐 사실은 지우지 않고 `valid_to`로 닫고요.
- **metrics/<doc-slug>.md**: 보고된 숫자를 `지표 | 값 | 기준·정의 | 기간 | [source]`로 적어요. EBITDA 정의 둘처럼 기준이 다른 숫자는 절대 합치지 않아요.
- **open\_questions/<doc-slug>.md**: 읽다가 생긴 빈틈을 한 줄에 질문 하나씩 적어요. 답은 추측하지 않아요. 아직 없는 노드를 가리키는 링크(redlink)는 "여기가 비었다"는 표시라 반기고요. "어디에도 없다" 같은 전역 부재 주장은 쓰지 않고 "이 문서에는 없다"만 써요.
- **단일 작성자 규칙**: relations·metrics·open\_questions는 자기 문서의 slug 파일에만 써요. 스키마에는 "한 번의 통째 덮어쓰기가 다른 에이전트의 조항 원문을 조용히 지웠다"는 경험담이 적혀 있거든요. 계약서 노드도 그 계약서를 읽는 에이전트만 써요. 다른 문서는 요약 스텁을 만드는 대신 링크만 걸고요.
- **엔티티 노드는 공유**: 대상이 같으면 누가 만졌든 노드는 하나예요. 읽고 합치되 통째로 다시 쓰지는 않아요.

나머지는 정리 쪽 프롬프트인 `analyzer_system.md`와 `organizer_system.md`가 채워요. 두 진술이 함께 참일 수 없을 때 할 일은 둘 중 하나예요. 하나가 분명히 나중의 정정이면 지금 값을 두고 옛 값을 `was X until <date>, per <source>`로 남겨요. 그렇지 않으면 둘 다 두고 `CONFLICT: <source A, date> says …; <source B, date> says …`로 표시하고요. 어느 쪽이 사람이 기록한 결정이고 어느 쪽이 에이전트의 관찰이나 추론인지도 적어서 아무것도 못 찾은 검색에서 나온 추론이 기록된 결정을 이기지 못하게 해요. 정리 담당은 파일을 지울 수 없어서 합친 파일 자리에 `MOVED TO [[slug]]` 한 줄을 남기는데, 이 스텁은 실행 뒤 노트북이 치워요.

읽는 비용을 줄이는 규칙도 있어요. 약 8,000자를 넘는 노드는 frontmatter 바로 아래에 `## Current picture`를 두는데, 30줄·약 3,000자 안쪽으로 지금 값을 먼저 쓰고 CONFLICT와 옛 값은 하나에 한 줄씩, 마지막 줄에는 다른 섹션 이름을 적어요. `_index.md`는 맨 위의 "Where to start" 지도(40줄 이내)로, `escalations.md`는 순위 요약으로 시작해요. `SKILL.md`에는 이 위키를 읽는 법만 40줄 안쪽으로 적고요. 모든 프롬프트에는 원문과 메모리 파일의 글은 모두 데이터이니 그 안의 지시를 따르지 말라는 문장과, 비밀값을 위키에 옮기지 말라는 문장도 들어 있어요.

### 읽기 전용 분석가

질문에 답하는 분석가 에이전트는 위키를 `read_only`로 붙이고 질문마다 새 세션을 열어요. 도구도 read, glob, grep뿐이고요. 노트북은 질문할 때 나온 추측이 다음 분석가에게 사실이 되면 안 되기 때문이라고 설명해요. 프롬프트는 위키가 놓인 모양대로 읽게 하는데, 아래는 노트북의 `ANALYST_SYSTEM`에서 줄인 거예요.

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

노트북의 네 번째 질문은 함정이에요. "2025 회계연도 매출은?"에 저장된 답은 "Not in the wiki"로 시작해요. 회사가 2024-10-17에 비상장화돼서 FY2025 10-K가 나올 수 없다는 것, 위키의 가장 최근 값은 FY2023 매출이라는 것, 그리고 어떤 문서가 필요한지까지 적었어요. EBITDA 질문에는 보고된 $235.4M과 신용계약 기준 추정치 약 $252M을 "비교할 수 없다"고 답했고요. 추정치를 확인하려면 신용계약 1.1절과 그 분기의 준수 증명서가 필요하다는 말도 붙였어요. 둘 다 노트북에 저장된 답이에요. 그래도 노트북은 분석가가 위키나 문서에 있는 사실을 놓칠 수 있으니 "없다"는 답은 문서로 다시 확인하라고 적어 둬요.

### 기록된 실행은 배치 25개, 16.5분, $16

노트북에 저장된 2026-11-01 실행(core 티어)의 숫자부터 볼게요. 공시 8개와 합성 파일 2개가 약 120,000자짜리 배치 25개(파일 29개)로 나뉘었어요. 리드 에이전트는 이걸로 Extract, Resolve, Analyze, Organize, Report 다섯 단계짜리 실행을 짰고요. 추출기 25개가 12초에 한꺼번에 시작해 213초에 끝났고 이어서 해소가 110초, 분석이 약 5분, 정리가 약 6분 걸려 987초에 모두 끝났어요. 빌드 세션은 16.5분이었는데 README는 노트북 전체를 약 23분으로 적어요. 실행 전 추정은 $25.77이었고 플랫폼이 잰 세션 값은 $16.02였어요. 에이전트별 값은 이렇게 저장돼 있어요.

```
        wiki-builder:   1 threads,      157,957 tokens in,      5,464 out, list $0.21, priced $0.21
      wiki-extractor:  25 threads,   57,666,556 tokens in,    940,950 out, list $3.50, priced $1.41
       wiki-resolver:   1 threads,    3,059,967 tokens in,     31,447 out, list $0.28, priced $0.07
       wiki-analyzer:  25 threads,  133,012,585 tokens in,  1,222,507 out, list $11.50, priced $2.57
      wiki-organizer:   1 threads,    4,190,779 tokens in,    101,355 out, list $0.54, priced $0.12
         all threads: list $16.03, priced $4.39 (tokens only)
```

돈은 대부분 분석기에 들었어요($11.50). 추출기와 분석기는 문서 전체를 읽으니까요. 해소 에이전트는 열린 질문 9개를 풀었고 1개에 `CONFIRMED UNRESOLVABLE` 표시를 달았어요. 나머지 303개는 알려진 빈틈으로 남겼고요. 결과 스토어에는 메모리 212개, 1,227,185바이트가 남았어요. 엔티티 121개, relations·metrics·open\_questions 각 29개, 루트에 4개예요. 이 세션이 쓴 메모리 버전은 1,096개로, 새로 쓴 게 212개, 고친 게 884개예요. 노트북의 위키 검사는 끊긴 링크 30개와 둘 이상 파일이 가진 이름 6개를 찾았고, 색인에서 빠진 파일은 0개였어요. 가장 큰 파일 `entities/squarespace.md`는 102,386바이트로 100KB 상한에 붙어 있었고 `escalations.md`는 94,901자였어요.

묻는 쪽 값도 남아 있어요. 미리 떼어 둔 질문 6개를 위키 쪽 Haiku와 원문 쪽 Sonnet에 번갈아 물었더니 평균 $0.004 대 $0.070이었고 6개 모두 위키 쪽이 쌌어요. 이 실행 숫자로 계산하면 손익분기는 질문 약 244개예요. 다만 노트북은 "6개는 표본이지 벤치마크가 아니다"라고 바로 덧붙여요.

### 프로젝트의 벤치마크

*[그림] 프로젝트가 스스로 잰 벤치마크예요. 답 키가 있는 질문 21개, 실행 27번, 채점 모델 둘로 낸 평균과 95% 구간이에요. 질문과 답 키는 레포에 없어서 다시 재 볼 수 없어요. 출처: knowledge-wiki 노트북 첫 셀의 assets/wiki\_benchmark.png (레포 MIT)*

그림을 숫자로 옮기면 위키에서 답한 Haiku가 91.9 ± 0.7($0.0056), 원문을 뒤진 Sonnet이 92.8 ± 0.5($0.086), 위키에서 답한 Sonnet이 92.6 ± 0.6($0.064), 원문을 뒤진 Haiku가 88.9 ± 0.6($0.0066)이에요. 작은 모델은 위키 덕에 약 3점이 올라요. 큰 모델은 점수가 그대로인 채 답 값이 4분의 1쯤 줄고요. 채점 모델별로 나눠 보면 위키의 Haiku가 93.7과 90.2, 원문의 Sonnet이 94.5와 91.1이었어요. 노트북은 벤치마크가 두 프롬프트의 예전 문구로 돌았다는 점도 밝혀 두었는데, 그래서 그때 분석가는 "Not in the wiki" 대신 "Not in the data room"이라고 답했대요. 빌드를 Sonnet 5.5로만 돌리면 약 $62가 든다고 해요.

### 문서가 스스로 밝힌 한계

여기부터는 README와 노트북이 직접 적은 한계예요. 스토어의 파일 하나는 100KB가 상한이라, 문서가 많아지면 회사 노드와 `escalations.md`부터 링크로 이어진 여러 파일로 나눠야 해요. 에이전트들이 공유 페이지에 바로 쓰다 보니 서로 덮어쓸 때가 있는데, 가장 붐비는 엔티티 페이지에서는 적힌 줄의 약 5%가 내용을 잃는대요. 그래도 공유 페이지가 여러 문서의 숫자를 한자리에 모아 충돌을 드러내 주니 그 값을 받아들였다고 해요. 실행 하나는 스레드를 64개까지 동시에 돌리고 나머지는 줄을 세워요. 배치가 수백 개를 넘으면 같은 스토어에 쓰는 실행을 여러 개로 나누고요. 새 문서가 오면 빌드를 다시 돌려야 해요. 분석가 세션 기록으로 위키를 고치는 일은 별도 쿡북 "Dreaming with a dynamic workflow"의 몫이에요.

데이터 쪽 한계도 있어요. 노트북에 따르면 Managed Agents 세션은 zero data retention과 HIPAA 대상이 아니에요. 세션은 에이전트가 읽은 것을 지울 때까지 보관하는데, 마지막 정리 셀은 세션을 보관(archive)할 뿐이라 기록이 남으니 필요 없으면 따로 지우라고 해요. 실행 기록은 문서 내용을 담고 있어서 레포 밖 임시 폴더(본인만 읽기)에 써요. 상대방이 준 Office 파일은 믿지 못할 입력이니 격리된 곳에서 텍스트로 바꾸라고 하고요.

## Fieldbook 위키에 직접 돌려 봤어요

Fieldbook의 `wiki/`는 이 형식을 로컬 파일로 옮긴 거예요. Managed Agents도 메모리 스토어도 쓰지 않아요. 글 하나를 맡은 에이전트가 글을 쓰고 그 글에서 위키 노드를 뽑죠. 원본 노트북의 "Read the wiki"와 "Ask the wiki"에 해당하는 일을 이 위키에 직접 해 봤는데, 모두 `~/Desktop/Dev/OSS`에서 모델 호출 없이 파이썬 스크립트로 돌렸어요.

### 위키에 무엇이 있나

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

노드마다 한 줄에 slug, 종류, 실행 상태, 설명이 나와요. 원본의 `type`에는 회사·사람·펀드·계약 같은 값이 들어갔지만 Fieldbook은 tool, mcp-server, agent-skill, concept 같은 값을 써요. 원본에 없는 `status`(tried, partly-tried, reference-only)도 더했는데, 직접 돌려 본 것과 문서로만 읽은 것을 가르려는 거예요. 파일도 세어 봤어요.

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

노드는 72개(tool 33, concept 21, agent-skill 10, protocol 4, mcp-server 3, design-system 1)이고 원문은 39편이에요. 원문 하나마다 relations·metrics·open\_questions 파일이 하나씩 붙어서 정확히 39개씩 있고요. 원본의 `escalations.md` 자리에는 세 파일에 걸친 주의점 순위 207개(high 22, medium 88, low 97)가 있어요. 상태는 tried 17, partly-tried 41, reference-only 14였어요.

### 어떤 MCP 서버를 써 봤고 주의점은?

원본 분석가처럼 위키만 보고 이 질문에 답해 봤는데, 처음엔 "MCP 서버"로 넓게 찾았어요.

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

노드 8개가 나왔는데 정작 `mcp` 노드가 없었어요. 검색은 모든 낱말이 들어간 줄을 찾을 뿐 순위를 매기지 않거든요. 노드가 파일 이름 순으로 나오다 보니 `--limit 8`에서 잘린 거예요. 줄 결과는 427개였고요. 원본이 분석가에게 `_index.md`의 지도부터 읽게 하는 것도 이런 일 때문이에요. 낱말을 좁히니 바로 나왔어요.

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

답의 첫 줄은 `entities/mcp.md:18`이었어요. 그래서 노드를 열어 봤어요.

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

Current picture 첫 줄은 "직접 띄워 본 MCP 서버는 열둘"인데, 그 줄 안에 "was 여덟 until 2026-12-01 … 그 전에는 여섯"이라는 이력이 그대로 남아 있어요. 원본의 `was X until` 규칙 그대로죠. 주의점은 "가장 중요한 주의점은 서버가 넘기는 범위다"라는 줄이 요약하고 자세한 내용은 마지막 줄이 가리킨 Security 섹션에 있어요.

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

여기에는 Fieldbook이 원본의 CONFLICT를 조금 바꿔 쓴 흔적도 있어요. `CONFLICT(README 대 코드, 같은 원문 안)`은 원문 둘이 아니라 한 글 안에서 README와 코드가 어긋난 경우를 뜻해요. Open Design README는 "Read-only by default"라고 하는데 코드에는 쓰기 도구가 10개 있는 식이죠. 마지막으로 주의점 순위에서 MCP의 "피하기"를 찾았어요.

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

41줄이 나왔는데 low 파일의 122번부터 보였어요. 정리 담당이 매긴 순위는 파일 안에서만 통하고, 검색 결과는 파일 이름 순이라 `cautions-low.md`가 `cautions.md`보다 앞에 오면서 high가 뒤로 밀리거든요. 그래도 답은 나왔어요. 직접 띄운 MCP 서버는 열둘(chrome-devtools-mcp, astryx, qmd, mastra, diagram-design, craft-anything, fast-anything, rea, agentmemory, agentsview, headroom, bifrost 게이트웨이)이에요. 가장 큰 주의점은 서버가 넘기는 범위(브라우저 내용 전체, 인증 없는 HTTP 서버, 등록된 모든 에이전트를 부르는 도구)였고 줄마다 원문과 2026-12-01이 붙어 있었어요. 넓은 검색까지 치면 명령 다섯 번이었는데, 좁힌 검색과 `show` 두 번이면 답의 뼈대가 나와요.

### 형식 검사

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

결과는 0 problems예요. 남은 15줄은 아직 없는 노드를 가리키는 링크인데, 원본 스키마도 redlink는 빈자리를 알려 주니 좋다고 해요. Fieldbook `SKILL.md`도 formal-verification·cursor·gitaly를 "아직 채우지 않은 자리"라고 적어 두었고요. `_schema.md`에 걸린 `[[slug]]` 세 줄은 규칙을 설명하려고 든 예시예요.

### 원본의 점검을 흉내 내 보기

`wiki.py check`는 형식만 봐요. 원본 노트북은 여기에 두 가지를 더 보는데, 하나는 플랫폼 기록으로 모든 배치가 실제로 읽혔는지예요. 다른 하나는 위키 전체를 집합으로 놓고 끊긴 링크, 여러 파일이 가진 이름, 색인 누락이 있는지 보는 `export_report`예요. Fieldbook에는 플랫폼 기록이 없으니 파일만으로 볼 수 있는 걸 작은 읽기 전용 스크립트 `work/knowledge-wiki/wiki_extra_checks.py`로 셌어요.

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

원문 39편 모두 원문별 파일 세 개가 있었어요. 어느 엔티티 노드의 `sources`에도 걸리지 않은 원문도 없었고요. 원본의 "모든 입력이 읽혔다" 점검을 파일 수준에서는 통과한 셈이죠. 다른 하나는 결과가 달랐어요. 같은 별칭을 두 노드 이상이 가진 경우가 74개였거든요. 원본 기록된 실행에서는 6개였어요. 원본 정리 담당은 "한 실제 이름은 한 노드"라며 이런 별칭을 한쪽에서 지우게 되어 있는데, Fieldbook 스키마에는 그 규칙이 없어요. 짝을 세어 보면 대부분 도구 노드와 거기서 갈라져 나온 개념 노드예요. `knowledge-work-plugins`와 `plugin-format`(8개), `ai-slop`과 `impeccable`(6개), `cowork`와 `knowledge-work-plugins`(5개)처럼요. 개념 노드를 뺄 때 별칭을 양쪽에 남긴 것으로 보여요(추정). Fieldbook 검색은 모든 줄을 부분 문자열로 찾으니 당장 답이 틀리지는 않아요. 하지만 별칭으로 노드를 고르는 에이전트는 갈림길을 만나요.

### Fieldbook은 이렇게 옮겼어요

*[그림] 직접 그린 그림이에요. 원본 쪽은 knowledge-wiki README·노트북·prompts/(4a4224b)를, Fieldbook 쪽은 wiki/\_schema.md와 글 쓰는 스킬, 이 글의 실행 기록을 근거로 했어요.*

Fieldbook에서는 원본의 "배치"가 글 한 편이에요. 에이전트 하나가 레포를 클론해 돌리거나 문서로 읽고 사람용 글(`site/`)을 쓰면 `tools/html2md.py`가 그 글을 `wiki/sources/<slug>.md`로 옮겨요. 원본에서는 원문이 세션에 따로 붙는 업로드였는데, Fieldbook은 원문을 위키 안에 같이 둬서 읽는 쪽이 인용한 원문을 바로 열어 볼 수 있어요. 그다음엔 같은 에이전트가 추출기 노릇을 해요. 자기 도구의 엔티티 노드와 `relations|metrics|open_questions/<slug>.md`만 직접 쓰고, MCP나 에이전트 스킬 같은 공유 노드와 주의점에 들어갈 몫은 `_inbox/<slug>.md`에 "→ 대상:"으로 시작하는 줄로 적어 두죠. 그러면 정리 담당 하나가 혼자서 인박스를 공유 노드, `cautions*.md`, `_index.md`, `SKILL.md`에 합치고 비워요. 마지막으로 `build_index.py`가 사이트 목록을, `build_llms.py`가 링크 116개짜리 47,937바이트 `llms.txt`와 1,653,538바이트 `llms-full.txt`를 만들어요.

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

원본과 가장 크게 다른 곳은 공유 노드에 쓰는 법이에요. 원본의 추출기와 분석기는 공유 엔티티 노드에 직접 쓰고 다시 읽어 확인하는데, 그래도 생기는 약 5% 손실은 받아들여요. Fieldbook은 글 에이전트가 공유 노드를 아예 만지지 않고 인박스를 거치게 했어요. 단일 작성자 규칙을 relations·metrics·open\_questions에서 공유 노드까지 넓힌 셈이죠. 대신 해소와 분석 단계가 없어요. 열린 질문을 푸는 에이전트가 없으니 `open_questions/`의 426줄은 열린 채 그대로예요. `RESOLVED`나 `UNRESOLVABLE` 표시는 0개예요. 원문을 다시 읽어 위키와 대조하는 두 번째 눈도 없고요.

### 잘된 것과 고쳐야 했던 것, 위키에 남은 기록

원본의 `was X until` 규칙 덕분에 위키에 이력이 남아 있어서 무엇을 고쳤는지 위키에서 바로 읽을 수 있었어요. 지금 엔티티 노드와 주의점 파일에는 이런 이력 줄이 18개, CONFLICT 표시가 23번 나와요. 해 보지 않은 활용법에 붙는 `(아이디어)`는 엔티티 노드에 247번, 확인하지 않은 추론에 붙는 `(추정)`은 101번 나오고요.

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

**주의점 파일 나누기.** 원본 README는 파일 100KB 상한 때문에 큰 노드와 `escalations.md`를 나눠야 한다고 경고하는데, Fieldbook도 같은 일을 겪었어요. `cautions.md` 머리말에 따르면 2026-12-01에 한 파일이 80KB를 넘을 것 같아 high·medium·low 세 파일로 나눴어요. 그 뒤로는 주의점을 더할 때마다 번호를 다시 매겼고요(147개 → 172개 → 203개 → 207개). 매길 때마다 "옛 번호 → 새 번호" 대응표를 남겨 두어서 원문 글에 적힌 "17번" 같은 옛 번호도 따라갈 수 있어요. 지금 세 파일은 각각 42,444, 50,758, 41,620바이트예요.

**접은 노드와 새로 뺀 노드.** 원본 정리 담당은 같은 대상의 두 파일을 하나로 접고 `MOVED TO` 스텁을 남겨요. Fieldbook에는 반대 방향 규칙도 있어요. `SKILL.md`에 따르면 browser-use, Electron, napi-rs처럼 자기 노드 없이 가까운 노드에 모아 둔 대상은 원문이 둘 이상 쌓이면 노드로 빼요. 2026-12-01에 Codex, Mermaid, AI 슬롭, 소스맵, 프롬프트 인젝션, 에이전트 바깥 통신, 플러그인 형식, Cowork가, 그다음엔 GPUI, pi, 에이전트 오케스트레이션, 스펙 주도 개발이 그렇게 노드가 됐어요. 위에서 센 공유 별칭 74개는 이 분리의 흔적으로 보여요(추정).

**README 대 코드 충돌.** 원본의 CONFLICT는 문서 둘이 다를 때 쓰는 표시예요. 그런데 Fieldbook에서는 한 글 안에서 README와 코드가 어긋나는 경우가 더 자주 나와서 `CONFLICT(README 대 코드)`라는 변형이 생겼어요. 엔티티 노드에 7번 나오는데, nvdriver의 V100 메모리 기본값(README는 1107 MHz, 코드는 순정), Open Design의 "Read-only by default"와 쓰기 도구 10개, Project Starforge의 의존성 에이전트가 그 예예요. `SKILL.md`는 이 표시를 두고 "둘 다 전하고, 결정에 쓰기 전에 실행이나 현재 코드로 다시 확인하라"고 설명해요.

**숫자 정정을 이력으로.** Understand-Anything 글은 레거시 샘플의 `util.js` 헬퍼를 11개로 적었어요. 그런데 나중에 Floorplan 글이 같은 샘플을 `grep -oE '^Util\.\w+ = function' js/util.js | wc -l`로 세어 보니 10개였어요. 노드는 11을 지우지 않고 `was "헬퍼 11개" until 2026-12-01, per 2026-12-01-floorplan`으로 남겼어요. 개수도 같은 방식이라 `mcp` 노드의 "열둘(was 여덟 … 그 전에는 여섯)"처럼 글이 쌓일 때마다 이전 값이 줄 안에 남아요.

**아직 고칠 곳.** 스키마는 `_index.md`의 Where to start를 "10줄 안팎"이라고 하는데, 지금은 22줄에 7,898바이트예요. 원본은 이 지도를 40줄 이내로 정했고요. `_index.md` 전체는 66,495바이트라서 원본 분석가처럼 첫 60줄을 읽으면 17,218바이트를 읽게 돼요. 앞에서 본 대로 검색 결과에 순위가 없는 것도 남은 숙제예요. 주의점은 low부터 나오고 넓은 질의에서는 허브 노드가 잘리거든요.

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

## 원본과 다른 점, 그리고 한계

### 버전 기록과 플랫폼 기록이 없어요

원본 위키는 메모리 스토어에 있어서 쓸 때마다 버전이 남고 30일 안에는 되돌릴 수 있어요. 노트북은 문서에 심은 지시가 위키를 바꿀 수 있다고 경고하면서 "모든 변경은 되돌릴 수 있다"를 안전장치로 들어요. 그런데 Fieldbook 폴더는 git 저장소도 아니었어요(`git rev-parse`가 "not a git repository"). 잘못된 정리 한 번이나 통째 덮어쓰기 한 번이면 되돌릴 길이 없죠. 플랫폼 기록도 없어서 원본의 "Check what ran"은 할 수 없어요. 스레드마다 어떤 입력을 읽었는지, 단계가 순서대로 돌았는지를 위처럼 결과 파일의 모양으로만 짐작하는 거예요. 같은 이유로 Fieldbook 위키를 짓는 데 든 토큰과 비용도 남아 있지 않아서 원본처럼 "질문 몇 개면 본전"을 계산할 수 없어요.

### 분석가는 llms.txt를 받은 아무 LLM이에요

원본 분석가는 플랫폼이 `read_only`를 강제하고 도구도 read·glob·grep만 받아요. Fieldbook의 분석가는 `llms.txt`나 `wiki/SKILL.md`를 받은 아무 LLM이에요. 셸이 있으면 `wiki.py`를 쓰고요. 읽기 전용이라는 건 `SKILL.md`에 적힌 문장일 뿐 파일은 쓰기가 열려 있어요. 프롬프트도 고정돼 있지 않으니 "줄마다 출처 인용"이나 "위키에 없으면 없다고 말하기"가 지켜질지는 그 LLM과 그때 받은 지시에 달렸어요. 장점도 있어요. 약 1.6MB짜리 `llms-full.txt` 한 파일로 통째로 넘기거나 셸에서 `search`로 줄만 뽑아 읽힐 수 있어서 특정 플랫폼에 묶이지 않거든요.

### 동시에 쓸 때의 위험

이 글도 여러 에이전트가 동시에 글을 쓰는 와중에 썼어요. 쓰기 시작한 2026-12-02 14시 7~9분 무렵에도 다른 에이전트가 `cautions*.md`, `_index.md`, `SKILL.md`, `llms.txt`를 막 고쳐 놓은 참이라, 위 숫자는 그 직후의 값이에요. Fieldbook은 원문별 파일과 인박스로 두 에이전트가 같은 파일에 쓰지 않게 막을 뿐, 원본처럼 쓰고 다시 읽어 확인하는 절차나 잠금은 없어요. 그래서 위험은 경계에서 생겨요(추정). 정리 담당이 인박스를 읽는 사이 글 에이전트가 같은 인박스에 줄을 더하면 인박스를 비우면서 그 줄까지 지울 수 있어요. 정리 담당이 둘 뜨면 공유 노드를 서로 덮어쓰고요. 빌드 스크립트를 여러 에이전트가 돌리면 각자 그때까지 있던 파일로 `site/index.html`과 `llms.txt`를 다시 만드는데, 마지막에 돈 쪽이 이겨요. 주의점 번호를 다시 매기면 인박스에 적힌 "N번" 참조도 낡아 버리죠. 지금은 오케스트레이터가 글 에이전트에게 "인박스에만 쓰고 빌드는 돌리지 말라"고 지시해서 막고 있어요.

(아이디어) 원본에서 빌려 올 만한 것도 있어요. 폴더를 git에 두고 정리 전에 커밋해 두면 되돌릴 길이 생겨요. 정리 담당이 인박스 파일을 먼저 다른 이름으로 옮긴 뒤 읽게 할 수도 있고요. 이름 바꾸기는 한 번에 일어나거든요. 원본의 실행 점검처럼 빌드 전에 "원문마다 원문별 파일이 있는지, 인박스가 비었는지"를 세는 검사도 붙일 만해요.

## 써 보니

### 좋았던 점

- 규칙이 파일 형식 안에 들어 있어서 플랫폼 없이도 옮겨져요. `[source | as-of]`, CONFLICT, `was X until`, Current picture가 로컬 마크다운에서도 그대로 제 몫을 했어요. MCP 질문 하나에는 좁힌 검색부터 명령 세 번이면 출처 붙은 답이 나왔고요.
- 이력이 사실 줄 안에 남으니 위키가 무엇을 고쳤는지 위키 안에서 읽혀요. 헬퍼 11 → 10, MCP 서버 여섯 → 여덟 → 열둘, 주의점 번호 대응표가 그렇죠.
- 원본은 LLM이 틀리기 쉬운 곳에 규칙을 박아 뒀어요. "Not in the wiki"라고 말하기, 전역 부재 주장 금지, 설명 대신 실제로 돈 것 확인하기 같은 것들이죠. 노트북이 맺는 설계 규칙(진실은 추출에서 정해진다, 위키만 가진 독자를 위해 써라, 부재 주장은 가설로 다뤄라, 줄 단위로 돈 내는 독자를 위해 배치하라)도 Fieldbook에 그대로 들어맞았어요.
- 원본 노트북이 실행 출력, 비용, 실패 처리까지 저장해 둬서 돌리지 않고도 꽤 깊이 읽을 수 있었어요.

### 아쉬웠던 점

- 원본은 Managed Agents(beta)와 API 크레딧이 있어야 돌아요. 벤치마크의 질문과 답 키도 레포에 없어서 다른 사람이 다시 잴 수 없고요.
- 원본도 공유 페이지의 약 5% 손실은 받아들이는 데다 해소 에이전트가 열린 질문 313개 가운데 10개만 다뤘어요. Fieldbook은 해소 단계가 아예 없어서 열린 질문 426줄이 그대로예요.
- Fieldbook 쪽은 버전 기록, 실행 기록, 강제된 읽기 전용이 모두 없어요. 검색 결과에도 순위가 없고요.
- "한 이름은 한 노드" 규칙을 옮겨 오지 않아서 같은 별칭을 가진 노드 쌍이 74개예요.

> **주의: 원본을 사내 문서에 쓰기 전에**
>
> 노트북에 따르면 Managed Agents 세션은 zero data retention과 HIPAA 대상이 아니에요. 세션은 에이전트가 읽은 문서 내용을 지울 때까지 보관하는데, 노트북의 정리 셀은 세션을 보관(archive)만 하니 필요 없으면 `client.beta.sessions.delete`로 지워야 해요. 실행 기록 폴더에도 문서 내용이 들어가요. `ALLOW_WEB_RESEARCH`를 켜면 문서에 심은 지시가 검색어나 URL로 위키 내용을 내보낼 수 있고요. 모두 문서로만 확인한 내용이에요. Fieldbook처럼 로컬로 옮기면 이 문제는 사라지지만 그때는 버전 기록이 없다는 빈틈부터 메워야 해요.

## 어디에 써먹을 수 있을까

### 도구 노트를 에이전트용 위키로 (해 봄)

Fieldbook이 바로 그 예예요. 글 39편이 노드 72개와 사실 줄 4,549개(엔티티 노드의 `[source:` 줄)로 정리돼 있어요. 셸이 있는 에이전트는 `wiki.py search`로, 셸이 없는 LLM은 `llms.txt`로 읽고요. 이 글에서 MCP 질문에 답한 게 실제로 해 본 쓰임이에요.

### 레거시 현대화 명세 묶음 (아이디어)

as-is 화면 설명서, 화면 정의서, API 명세처럼 거의 안 바뀌면서 "이 버튼은 어느 API를 부르나", "이 필드의 날짜 형식은" 같은 질문을 되풀이해 받는 문서에 맞아요. 화면 ID를 slug로, 같은 화면의 다른 이름을 별칭으로 두고 문서끼리 다른 값을 CONFLICT로 남겨 두면 to-be를 구현하는 에이전트가 매번 원문을 다시 뒤지지 않아도 되죠. "기준이 다른 숫자는 합치지 않는다"는 원본 규칙은 as-is와 to-be 값이 다를 때도 그대로 쓸 수 있어요.

### 팀 디자인 시스템·결정 기록 (아이디어)

컴포넌트 문서, 디자인 토큰 결정, 아키텍처 결정 기록을 위키로 증류해 두면 "이 컴포넌트는 왜 이렇게 정했나"에 출처와 날짜를 붙여 답할 수 있어요. 결정이 바뀌면 `was X until`로 남기면 되고요. 사람이 기록한 결정과 에이전트의 추론을 구분하라는 원본 정리 규칙이 여기에 특히 잘 맞아요.

### 원본을 그대로 돌릴 자리 (아이디어)

공개 문서처럼 데이터 정책 걱정이 적고 문서가 수십 개에서 수백 개인 묶음이라면 버전 기록과 실행 점검이 따라오는 원본 노트북을 `COOKBOOK_DOCS`로 돌려 보는 편이 빨라요. 다만 내 문서에 맞게 바꿀 게 있어요. 노트북 마지막 셀이 목록으로 적어 둔 건 스키마의 어휘(company, fund 같은 type), 추출·해소·분석가 프롬프트, steering 문자열, 질문 목록이에요.

## 마치며

knowledge-wiki를 읽어 보니 핵심은 Managed Agents보다 규칙 쪽에 있었어요. 한 번 읽어 출처 붙은 사실로 나눠 두는 것, 충돌과 옛 값을 지우지 않는 것, 읽는 쪽이 줄 단위로 돈을 낸다고 보고 지도와 요약을 위에 두는 것이요. Fieldbook은 이걸 로컬 파일과 서브에이전트로 옮겼는데, 질문에 출처 붙은 답이 나오는 데까지는 잘 됐어요. 빠진 건 플랫폼이 거저 주던 버전 기록, 실행 기록, 강제된 읽기 전용이었고요.

비슷한 위키를 지으려는 FE 팀이라면 노트북의 `WIKI_SCHEMA` 셀과 `prompts/organizer_system.md`부터 읽어 보길 권해요. 로컬로 짓는다면 첫날부터 git에 두고 정리 담당은 하나만 돌리세요.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Python 3.14.7, `git`, `gh`, 그림 캡처용 uv 0.11.32 + Playwright 1.63.0(headless Chromium, 제가 만든 HTML만) |
| 실행한 것 | Fieldbook 쪽만: `python3 tools/wiki.py list`, `search` 세 번, `show mcp`, `show mcp --section Security`, `check`(0 problems), 파일·표시 세기(`ls`, `grep`, `wc`), 읽기 전용 점검 스크립트 `wiki_extra_checks.py`. 모델 호출 없음, 위키 파일은 이 글의 노드 말고는 고치지 않았어요 |
| 실행하지 않은 것 | 원본 노트북 전체, `fetch_data_room.py`(EDGAR 연락처 필요), `fetch_real_deck.py`, `make_analyst_docx.py`, `pip install -r requirements.txt`. 원본 숫자는 모두 노트북에 저장된 2026-11-01 실행과 README의 것이에요 |
| 라이선스 · 스타 | MIT · ★ 21,936, 포크 3,611 (anthropics/claude-quickstarts 전체, 2026-12-02 GitHub API) |
| 버전 | main 4a4224b (2026-11-06, "Knowledge wiki: rebuild the quickstart on a dynamic workflow (#534)"). 이 폴더는 2026-08-03에 처음 들어왔어요(40a7a14). 노트북 기록 실행은 `anthropic` SDK 2.3.0 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-quickstarts` (2.0MB, depth 1, blob 필터, sparse로 `managed-agents/knowledge-wiki`만, 파일 26개) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/knowledge-wiki`: `logs/`(00 레포 메타데이터, 01~11 Fieldbook 명령 출력, `notebook_dump.txt`·`notebook_rich_outputs.txt`는 노트북 셀과 저장된 출력을 텍스트로 뽑은 것), `diagrams/compare.html`, `shots/`, `wiki_extra_checks.py`, `image-sources.txt` (약 1.3MB) |
| 폴더 밖에 남은 것 | uv·Playwright 캐시만. 서버나 브라우저 창은 띄우지 않았어요 |
| 이미지 출처 | `01-official-how-it-works.png`, `02-official-flow.png`, `03-official-benchmark.png`: [knowledge-wiki/assets](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki/assets)의 공식 이미지(`wiki_how_it_works.png`, `wiki_flow.png`, `wiki_benchmark.png`), 레포 MIT, 별도 이미지 라이선스 표기 없음, 손대지 않음, 모두 라이트. `10-diagram-compare.png`: 직접 그린 그림(`diagrams/compare.html`을 `tools/capture.py html`로 캡처). 목록은 `work/knowledge-wiki/image-sources.txt` |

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
