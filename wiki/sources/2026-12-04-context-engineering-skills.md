---
name: 2026-12-04-context-engineering-skills
description: "원문 글: 컨텍스트 엔지니어링 스킬 20개 시험. Agent-Skills-for-Context-Engineering은 코딩 절차가 아니라 에이전트를 설계할 때 참고할 지식을 스킬 20개로 묶은 MIT 레포예요. 컨텍스트 저하와 압축, 메모리, 멀티 에이전트, 평가가 여기에 들어가요."
metadata:
  type: "article"
  title: "컨텍스트 엔지니어링 스킬 20개 시험"
  date: "2026-12-04"
  repo: "muratcankoylan/Agent-Skills-for-Context-Engineering"
  tags: ["AI", "에이전트 스킬", "에이전트 메모리", "LLM 평가"]
  reading_minutes: 28
  byline: "github.com/muratcankoylan/Agent-Skills-for-Context-Engineering 읽는 데 28분 v2.6.0 · 커밋 9f062ca (2026-11-26)"
  human_page: "../../site/2026-12-04-context-engineering-skills.html"
---

# 컨텍스트 엔지니어링 스킬 20개 시험

Agent-Skills-for-Context-Engineering은 코딩 절차가 아니라 에이전트를 설계할 때 참고할 지식을 스킬 20개로 묶은 MIT 레포예요. 컨텍스트 저하와 압축, 메모리, 멀티 에이전트, 평가가 여기에 들어가요.

## 요약

에이전트 설계 지식(컨텍스트 저하·압축·메모리·멀티 에이전트·평가)을 스킬 20개로 묶은 MIT 레포예요. 같은 설계 과제를 스킬 없이, 스킬을 넣고 1회씩 맡겨 보니 큰 방향은 같았고 스킬 쪽이 평가·운영 항목을 더 채웠어요.

**판정: 점검표로 쓸 만해요** 에이전트·RAG 설계에서 빠진 평가 항목을 찾는 데는 효과가 있었어요. 다만 확인한 수치 7개 중 4개가 원문과 달랐으니 숫자는 원문에서 확인하고 쓰세요.

### 스킬이 설계 답에 들어가는 길

1. **설명 줄만 먼저**: 세션을 시작할 때 20개 스킬의 설명 줄 1,650토큰만 보여요.
2. **맞는 스킬을 골라 읽기**: 설계 질문을 받은 B 세션은 SKILL.md 8개를 골라 끝까지 읽었어요.
3. **점검 항목이 설계안으로**: 제거 실험, 저하 실험, 판정 모델 운영이 스킬 문장에서 옮겨졌어요.
4. **숫자는 원문에서 확인**: 원문에 없는 계단식 저하도 출처 표시를 단 채 따라 들어갔어요.

### 왜 이 레포를 봤나요

Fieldbook에는 컨텍스트를 다룬 글이 벌써 여럿 있어요. knowledge-wiki, 코드 모드, agentmemory, Headroom, Paperclip까지 모두 도구를 띄워 놓고 숫자를 재 본 글이었죠.

이번 레포는 결이 달라요. 도구가 아니라 에이전트를 설계할 때 알아야 할 것을 스킬로 적어 두고, 에이전트가 설계 질문을 받으면 그 스킬을 읽게 하거든요. 별이 18,483개나 되는 인기 레포라 두 가지가 궁금했어요.

개발 흐름을 바꾸는 스킬이 아니라서 코딩 과제 대신 설계 과제를 하나 짰어요. 채점 기준은 하위 세션을 돌리기 전에 미리 정해 뒀고요.

**궁금한 것 하나**

- 이 지식을 넣으면 에이전트의 설계 답이 실제로 나아질까요?
- 같은 모델, 같은 과제를 스킬 없이와 스킬 20개 목록으로 1회씩

**궁금한 것 둘**

- 스킬이 인용한 연구 수치가 원문과 맞을까요?
- 숫자가 붙은 주장 7개를 논문·블로그 원문과 대조

### 스킬 20개에 근거 장부가 딸린 레포

Muratcan Koylan이 2025년 12월 21일에 시작해 2026년 11월 27일까지 고쳐 온 레포예요. `skills/`에 스킬 20개, `examples/`에 예제 7개가 있고 README는 스킬을 다섯 묶음으로 나눠요. 컨텍스트 기초와 저하 패턴, 멀티 에이전트와 메모리, 최적화와 평가 같은 식이에요.

SKILL.md는 형식이 대체로 같아요. 언제 켜고 언제 다른 스킬로 넘길지부터 적고, 핵심 개념과 흔한 함정인 Gotchas로 이어지죠. 가장 특이한 곳은 `researcher/`인데, `claims/index.jsonl`에 주장 56개가 출처 URL, 근거 강도, 마지막 검토일과 함께 들어 있어요.

다만 secondary로 표시된 근거 다수는 원 논문이 아니라 `docs/` 안의 블로그 사본이나 AI 리서치 정리 문서를 가리켜요. 나중에 원문과 맞춰 볼 때 이 점이 중요해졌어요.

- 20 개: 스킬. 가장 짧은 것 63줄, 가장 긴 것 409줄
- 73,153 토큰: SKILL.md 전체 (o200k\_base 기준)
- 1,650 토큰: 세션 시작 때 늘 보이는 설명 줄 합계
- 56 개: 근거 장부의 주장. primary 39, secondary 16, derived 1

본문은 평균 3,600토큰쯤이라 서너 개만 읽어도 1만 토큰을 넘어요. 설명만 먼저 싣고 본문은 필요할 때 읽는 progressive disclosure를 레포 스스로도 따르는 셈이에요.

### 설치해 보니 기본값으로는 한 개만 잡혀요

README가 권하는 플러그인 설치는 제 에이전트 설정을 바꾸고 싶지 않아서 하지 않았어요. 대신 예제 앱 복사본에서 skills CLI를 돌렸는데, HOME은 가짜로 바꾸고 텔레메트리는 끈 채였어요.

기본 탐색으로는 루트 SKILL.md인 `context-engineering-collection` 하나만 잡히더라고요. 루트에 SKILL.md가 있으면 CLI가 하위 폴더를 뒤지지 않거든요. `--full-depth`를 붙이니 이번엔 26개가 나왔어요. 플러그인의 20개에 루트 스킬, 템플릿, 예제 안의 스킬 4개가 더해진 수라서 이름으로 20개만 골라 설치했어요.

*[그림] skills CLI 기본값으로는 루트 SKILL.md 하나만 잡혀요. --full-depth를 줘야 26개가 보여요.*

설치는 2초 걸렸고 `.claude/skills/`에 합쳐서 1.1MB인 폴더 20개가 생겼어요. 매니페스트를 열어 보니 플러그인에는 스킬만 등록돼 있었고 훅도 명령도 MCP 서버도 없었고요.

### 딸린 스크립트 12개는 개념 데모예요

스킬 열두 개에는 `scripts/`가 하나씩 딸려 있어서 `python3 -I`로 하나씩 돌려 봤어요. 여덟 개는 바로 끝까지 돌았고, `memory_store.py`는 numpy를 넣으니 됐어요. `sandbox_manager.py`와 `description_generator.py`는 데모 자체가 예외로 끝나더라고요.

끝까지 돈 스크립트도 실제로 판단을 내리지는 않아요. `compression_evaluator.py`는 머리말에서 LLM 판정 호출이 비어 있다고 밝혀 두었거든요. 그래서 데모 출력에서는 artifact trail이 가장 강한 차원으로 나오는데, 스킬 본문은 같은 차원이 가장 약하다고 가르쳐요. 스크립트는 개념을 보여 주는 뼈대로 보는 게 맞겠죠.

1. **8개**: 고치지 않고 바로 끝까지 돌았어요.
2. **2개**: numpy를 넣거나 단계 인자를 줘야 했어요.
3. **2개**: 데모가 예외로 끝났어요.

### 같은 설계 과제를 스킬 없이, 스킬을 넣고

과제는 이 레포가 겨냥하는 질문으로 골랐어요. 코딩 보조 에이전트가 사내 문서 수백 개를 참고해야 할 때 컨텍스트를 어떻게 짜면 될까요? 같은 모델 Claude Opus 5.5로 새 하위 세션 둘을 띄워 A에는 스킬 없음을, B에는 20개 스킬의 이름과 설명 줄을 줬어요. 실제 Claude Code 런타임이 아니라 그걸 흉내 낸 거예요.

B는 목록을 받자마자 과제와 맞는 SKILL.md 여덟 개를 골라 끝까지 읽었어요. 그런데 두 문서를 나란히 놓으면 스킬이 없어도 같은 설계가 나온다는 게 먼저 보여요. 둘 다 항상 넣는 층, 작업을 시작할 때 붙는 층, 필요할 때 꺼내는 층으로 나눴고 트리거 표와 문서 메타데이터, 기준선 비교까지 같았어요.

*[그림] 두 설계안의 목차. 순서는 거의 같고 B에 도구, 작업 한 건의 흐름, 형식 부록이 더 있어요.*

차이는 주로 평가와 운영 수치에서 났어요. B에만 있는 항목은 대부분 B가 읽은 스킬 속 문장으로 거슬러 올라가요. 구성 요소 7개를 하나씩 빼는 제거 실험, 컨텍스트를 30~85%까지 채우는 저하 실험, 다른 계열 판정 모델, 재조회율 지표 같은 것들이에요. 반대로 이 저장소에 묶인 평가 과제 13개와 철거 기준은 A에만 있었어요.

### 채점은 B가 높았지만 실수도 따라왔어요

제가 먼저 채점하고, 세 번째 하위 세션에 이름을 가린 채 눈가림 채점을 맡겼어요. 두 채점 모두 B가 높았고, 측정 방법에서는 둘 다 B에 3점, A에 2점을 줬어요. A에서 구성 요소를 빼 보는 실험은 자동 카드 층 하나뿐이었거든요. 대신 B는 토큰을 1.58배 썼고요.

B 설계안에는 관련 없는 문서 하나만 섞여도 성능이 계단식으로 떨어진다는 문장이 `context-degradation` 표시를 달고 들어갔어요. 이 표현은 스킬의 step function에서 왔는데, 원 보고서에는 없는 말이더라고요. 과제당 한 번씩만 돌렸고 판정도 같은 모델이 했다는 한계는 감안해 주세요.

- 10 → 11 점: 제 채점, 스킬 없음 → 스킬 20개 (1회)
- 8 → 11 점: 눈가림 채점, 스킬 없음 → 스킬 20개 (1회)
- 1.58 배: 하위 세션 토큰 91,864 → 145,137 (1회)

### 스킬 속 숫자 7개를 원문과 맞춰 보니

스킬 본문에서 숫자가 붙은 주장 일곱 개를 골라 논문이나 회사 블로그 원문을 열어 확인했어요. 3개는 맞았고 4개는 원문과 달랐어요.

다른 넷은 모두 레포 초기에 쓴 기본 스킬에 있었고, 근거가 `docs/`의 사본이나 AI 리서치 정리를 거쳐 왔어요. 최근에 더한 스킬은 arXiv 원문을 직접 인용했고 숫자도 정확했고요. 근거를 관리하는 체계는 잘 짜여 있지만 오래된 스킬의 숫자까지 다시 확인되지는 않은 상태로 보여요.

**원문과 맞은 것 3개**

- RULER: 32K에서 절반의 모델만 만족스러운 성능
- Factory의 압축 비교 점수 3.70·3.44·3.35 (다만 자체 평가라는 점은 빠짐)
- 모델별 압축 축소 배율과 다시 연 비율

**원문과 다른 것 4개**

- 중간 위치 회상 10~40% 저하: 이 범위는 원문에 없어요
- 방해 문서의 step function: 원문에 없는 표현이에요
- 감독형 구조가 약 50% 나쁨: 원문은 50% 가까이 올랐다는 쪽이에요
- 멀티 에이전트 15배: 채팅 대비라서 기준이 흐려요

그래서 이 레포는 정답을 기대하기보다 빠진 항목을 찾는 점검표로 쓰는 게 맞아요. 20개를 다 넣기보다 이번 과제에서 실제로 읽힌 스킬 몇 개만 프로젝트에 복사하는 편이 가볍고요.

### 써 보니

**된 것**

- 평가 설계에 제거·저하 실험과 판정 모델 운영이 더해졌어요
- 스킬 경계가 분명해 20개 중 8개만 골라 읽었어요
- 플러그인엔 스킬만 있고 스크립트는 네트워크를 안 써요

**안 된 것 · 아쉬운 것**

- 설계의 큰 방향은 스킬 없이도 거의 같았어요
- skills CLI 기본값으로는 루트 스킬 하나만 설치돼요
- 스크립트 12개 중 2개는 데모가 예외로 끝나요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트·RAG 컨텍스트 설계를 검토할 때
- 평가 계획에서 빠진 항목을 찾고 싶을 때

**이럴 땐 글쎄요**

- 스킬 속 숫자를 문서나 발표에 바로 옮길 때
- 토큰을 아껴야 하는 짧은 질문

### 어디에 써먹을 수 있을까

- **에이전트나 RAG 설계를 검토할 때** [해 봤어요]: 무엇을 항상 넣고 무엇을 불러올지 정할 때 스킬을 넣으면 평가와 운영 항목이 빠지지 않아요. 큰 방향은 스킬 없이도 비슷했어요.
- **필요한 스킬만 골라 복사할 때** [아이디어]: 20개를 다 넣으면 설명 줄만 1,650토큰이에요. 실제로 읽힌 5개 정도만 `.claude/skills/`에 복사하는 편이 가벼워요.
- **팀 문서를 에이전트용으로 정리할 때** [아이디어]: 문서 지도, 요약 카드, 원문 섹션 인용, 권위·상태 메타데이터 조합은 디자인 시스템 가이드나 API 명세에 쓸 만한 꼴이에요.
- **스킬을 만들면서 근거를 관리할 때** [아이디어]: 본문에 주장 ID를 달고 `claims/index.jsonl`에 출처와 검토일을 남기는 방식을 빌려 올 수 있어요. 원문 재확인 단계까지 넣어야 효과가 있어요.

### 설치 전에 알아 둘 것

- [낮음] 유지보수용 `researcher/orchestration/launchd/install.sh`는 실행하면 10분마다 외부 출처를 받는 작업을 등록해요. 스킬만 쓸 거라면 돌릴 이유가 없어요.
- [낮음] `docs/`의 블로그 전문 사본까지 MIT 라이선스가 덮는다고 보기는 어려워요.

### 바로 시작하려면

이번 과제에서 실제로 읽힌 스킬 다섯 개만 복사해요.

```
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
mkdir -p .claude/skills
cp -R Agent-Skills-for-Context-Engineering/skills/{context-compression,context-optimization,filesystem-context,memory-systems,evaluation} .claude/skills/
```

## 세 줄 요약

- 스킬 20개에 예시 스크립트 12개, 예제 7개, 근거를 관리하는 `researcher/` 폴더가 든 레포예요. SKILL.md는 다 합쳐 73,153토큰이고 세션을 시작할 때 늘 보이는 설명 줄은 1,650토큰이에요. 플러그인에는 스킬만 있고 훅도 텔레메트리도 없는데, skills CLI 기본값으로는 루트 SKILL.md 하나만 잡혀서 `--full-depth`를 줘야 20개가 설치돼요.
- "사내 문서 수백 개를 참고하는 코딩 에이전트의 컨텍스트 구성"을 스킬 없는 하위 세션과 스킬 20개 목록을 받은 하위 세션에 1회씩 맡겼어요. 뼈대는 거의 같았는데, 스킬 쪽은 SKILL.md 8개를 읽고 나서 구성 요소 제거 실험, 컨텍스트 저하 실험, 판정 모델 운영까지 평가 설계가 더 촘촘해졌어요. 미리 정한 기준으로 제 채점은 10 대 11, 눈가림 채점은 8 대 11이었고 토큰은 스킬 쪽이 1.58배 썼어요.
- 스킬이 든 수치·주장 7개를 원문과 맞춰 보니 3개는 맞았고 4개는 원문과 달랐어요. 그중 원문에 없는 "계단식 저하"라는 표현은 스킬 쪽 설계안에 그대로 옮겨지기까지 했고요. 에이전트·RAG 설계를 점검하는 체크리스트로는 쓸 만하지만 숫자는 원문을 확인한 뒤에 쓰는 게 좋아요.

Fieldbook에는 컨텍스트를 다룬 글이 벌써 여럿 있어요. 문서를 위키로 증류해 두는 [knowledge-wiki](2026-12-02-knowledge-wiki.html), 도구 결과를 샌드박스에 두는 [코드 모드](2026-12-02-code-mode.html), 세션 기억을 남기는 [agentmemory](2026-12-01-agentmemory.html), 도구 출력을 줄이는 [Headroom](2026-12-01-headroom.html), 여러 에이전트를 묶는 [Paperclip](2026-12-01-paperclip.html)까지요. 모두 도구를 띄워 놓고 숫자를 재 본 글이었죠.

이번 레포는 결이 달라요. 도구가 아니라 "에이전트를 설계할 때 알아야 할 것"을 스킬로 적어 두고 에이전트가 설계 질문을 받으면 그 스킬을 읽게 해요. 별이 약 1만 8천 개(18,483개)나 되는 인기 레포라 두 가지가 궁금했어요. 하나는 이 지식을 넣으면 에이전트의 설계 답이 실제로 나아지는지, 다른 하나는 스킬이 인용한 연구 수치가 원문과 맞는지였어요.

날짜 필터처럼 개발 흐름을 바꾸는 스킬이 아니라서, 공통 예제 앱의 코딩 과제 대신 설계 과제를 하나 짰어요. 채점 기준은 하위 세션을 돌리기 전에 미리 정해 뒀고요.

## 어떤 레포인지부터

Muratcan Koylan이 2025년 12월 21일에 시작해 2026년 11월 27일까지 고쳐 온 레포예요. 클론하면 20MB이고 최상위 폴더는 다섯 개예요. `skills/`에는 스킬 20개가, `examples/`에는 스킬을 써서 만든 예제 7개가 있어요. `researcher/`에는 외부 연구를 스킬 변경으로 옮기는 파일 기반 작업 체계가 들어 있어요. `docs/`는 스킬의 바탕이 된 글 모음이고 `template/`는 새 스킬 틀이에요. 루트에도 스킬 전체를 소개하는 `SKILL.md`가 하나 놓여 있고요.

README는 스킬을 다섯 묶음으로 나눠요. 스킬마다 무엇을 가르치는지 description을 줄여서 옮기면 이래요.

| 묶음 | 스킬 | 가르치는 것 |
| --- | --- | --- |
| 기초 | `context-fundamentals`, `context-degradation`, `context-compression` | 컨텍스트의 구성과 주의 예산, 중간에서 잃어버림·오염·산만·충돌 같은 저하 패턴, 긴 세션의 구조화 요약 |
| 구조 | `multi-agent-patterns`, `long-horizon-prompting`, `memory-systems`, `tool-design`, `filesystem-context`, `hosted-agents` | 감독형·스웜·계층형 구조, 오래 도는 에이전트의 과제 명세, 세션 간 메모리, 도구 설명과 오류 메시지, 파일로 컨텍스트 빼 두기, 원격 샌드박스 |
| 운영 | `context-optimization`, `self-managed-context`, `compaction-control-profiling`, `latent-briefing`, `evaluation`, `advanced-evaluation`, `harness-engineering`, `instruction-surface-security`, `self-improvement-loops` | 마스킹·캐시·예산, 모델이 자기 컨텍스트를 고치게 하기, 압축을 모델에 맡길지 정하기, KV 캐시 공유, 평가와 LLM 판정, 자율 루프의 잠금·되돌리기, 자동으로 읽히는 지시 파일 보호 |
| 개발 방법 | `project-development` | LLM이 맞는 일인지, 파이프라인 모양, 비용 추정 |
| 인지 구조 | `bdi-mental-states` | RDF 지식을 믿음·욕구·의도(BDI) 상태로 바꾸기 |

SKILL.md는 가장 짧은 `instruction-surface-security`가 63줄, 가장 긴 `advanced-evaluation`이 409줄이에요. 형식은 대체로 같아서 언제 켜고 언제 다른 스킬로 넘길지, 핵심 개념, 세부 주제, 예시, 지침, "Gotchas"(흔한 함정), 참고 자료 순으로 이어져요. 다른 스킬과 나누는 경계도 꼼꼼히 적어 뒀더라고요. 예를 들어 `context-fundamentals`는 개념 설명만 맡고 실제 작업은 "debugging attention failures belongs to `context-degradation`"처럼 다른 스킬로 넘겨요.

### 대표 스킬이 시키는 것

`context-fundamentals`는 "Treat context as a finite attention budget, not a storage bin"에서 출발해요. 중요한 제약은 앞과 끝에 두라고 하고 스킬과 문서는 이름과 요약만 먼저 싣는 progressive disclosure를 권해요. 압축은 사용률 70~80%에서 하라고 하고요. `context-degradation`은 저하를 lost-in-middle, poisoning, distraction, confusion, clash로 나누고 압축 시점을 "알려진 저하 시작점의 70%"로 잡으라고 해요. `context-compression`은 요청당이 아니라 과제당 토큰(tokens-per-task)을 재라고 해요. 요약을 다시 쓰지 말고 잘린 부분만 기존 요약에 합치는 "anchored iterative summarization"을 권해요. 파일 경로 같은 기록인 artifact trail은 요약기에 맡기지 말고 따로 남기라고 하죠.

`memory-systems`는 Mem0, Zep/Graphiti, Letta, Cognee, LangMem과 파일 시스템을 표로 비교한 뒤 "Default to the simplest layer that meets retrieval needs"로 정리해요. `multi-agent-patterns`의 핵심 문장은 "sub-agents exist primarily to isolate context rather than to simulate organizational roles"예요. `evaluation`은 결정적 검사, 층별 평가 세트, 다른 계열 판정 모델을 다루고 운영 경보는 합격률 0.85에서 주의, 0.70에서 위험으로 잡아요.

### 근거를 관리하는 방식

이 레포에서 가장 특이한 곳은 `researcher/`예요. `researcher/claims/index.jsonl`에 주장 56개가 출처 URL, 근거 강도, 변동성, 마지막 검토일과 함께 들어 있어요. 나눠 보면 primary 39개, secondary 16개, derived 1개예요. 스킬 본문은 `(claim-context-degradation-lost-middle-ruler)`처럼 그 ID를 달아 두고요. Cursor SDK로 모델 4개를 50문항씩 재는 스킬 라우팅 벤치마크, 주장·메커니즘 원장, 실행 상태 기계, 매일 도는 연구 루프도 있어요. 다만 secondary로 표시된 근거 다수는 원 논문이 아니라 `docs/` 안의 파일을 가리켜요. LangChain·Anthropic·Manus·Vercel 블로그를 통째로 옮겨 둔 사본이거나, `source_url: No`라고 적힌 AI 리서치 정리 문서(`claude_research.md`, `gemini_research.md`)예요. 나중에 원문과 맞춰 볼 때 이 점이 중요해졌어요.

### 설치 경로와 점검

README는 Claude Code 플러그인 마켓플레이스로 설치하라고 권해요. `/plugin marketplace add`를 한 뒤 `/plugin install context-engineering@context-engineering-marketplace`를 하는 식이에요. Cursor·Codex용으로는 Open Plugins 형식의 `.plugin/plugin.json`이 있어요. 스킬 폴더를 `.claude/skills/`나 `.agents/skills/`에 직접 복사하는 방법도 적혀 있고요. 플러그인 설치는 제 에이전트 설정을 바꾸고 싶지 않아서 하지 않았어요.

마켓플레이스 매니페스트를 열어 보니 플러그인에는 스킬 20개만 등록돼 있었고 훅도 명령도 MCP 서버도 없었어요. 스킬 안의 스크립트 12개는 네트워크나 하위 프로세스를 부르지 않아요. numpy를 쓰는 `memory_store.py` 하나를 빼면 표준 라이브러리만 쓰고요. 바깥과 통신하는 코드는 유지보수용 `researcher/`에만 있어요. `researcher/orchestration/launchd/install.sh`를 실행하면 `~/Library/LaunchAgents`에 launchd 작업 셋을 써서 등록하는데, 그중 하나가 10분마다 `loop_step.py --allow-fetch`로 외부 출처를 HTTP로 받아 와요. README에 따르면 이 루프는 유료 LLM을 부르지도 않고 밖으로 쓰지도 않아요. 레포를 클론해 운영 명령을 따라 할 때만 해당하는 얘기라 스킬만 쓰는 사람과는 상관없어요.

## 직접 써 봤어요

Apple M5 Pro 맥에서 macOS 26.6.2, Node 22.23.3, Python 3.14.7로 했어요. 클론은 `repos/context-engineering-skills`에, 기록은 `work/context-engineering-skills`에 뒀어요. 하위 세션에 줄 예제 앱 복사본은 경로에 도구 이름이 드러나지 않도록 `work/_arms/` 아래 무작위 이름 폴더에 두었고요.

### skills CLI 기본값으로는 한 개만 잡혀요

React 19.3.1 + Vite 8.3.8로 된 공통 예제 앱 order-admin의 복사본에서 skills CLI를 돌렸어요. HOME은 가짜로 바꾸고 텔레메트리는 끈 채로, 먼저 무엇이 설치될지 목록부터 봤어요.

```
W=~/Desktop/Dev/OSS/work/context-engineering-skills
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list
```

*[그림] 기본 탐색으로는 루트 SKILL.md인 context-engineering-collection 하나만 잡혔어요. 터미널 출력을 그대로 찍되 스피너가 다시 그린 줄만 지웠어요.*

루트에 `SKILL.md`가 있으면 skills CLI가 하위 폴더를 뒤지지 않거든요. 도움말에 "Search all subdirectories even when a root SKILL.md exists"라고 나온 `--full-depth`를 붙이니 26개가 나왔어요. 플러그인의 20개에 루트 스킬과 `template/`의 `skill-template`, 그리고 예제 안의 스킬 4개(`book-sft-pipeline`, `digital-brain`, `reasoning-trace-optimizer`, `comprehensive-research-agent`)가 더해진 수예요. 설치는 플러그인과 맞춰 20개만 골라서 했어요.

```
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering \
    --full-depth --agent claude-code --skill advanced-evaluation bdi-mental-states … tool-design -y
```

*실행 결과*

```
◇  Found 26 skills
│
●  Selected 20 skills: advanced-evaluation, bdi-mental-states, compaction-control-profiling, context-compression, …
…
elapsed=2s
```

설치는 2초 걸렸고 `.claude/skills/`에 합쳐서 1.1MB인 폴더 20개와 `skills-lock.json`이 생겼어요. 이 파일에는 출처 커밋 `9f062ca…`와 해시가 적혀 있어요. 설치본은 클론과 바이트 단위로 같더라고요. 설치 요약 표에는 이번에도 `./.agents/skills/…`로 나왔지만 실제로 생긴 곳은 `.claude/skills`뿐이었어요. 가짜 HOME에는 npx 캐시 9.1MB만 남았고요.

스킬을 넣으면 컨텍스트가 얼마나 드는지도 `o200k_base`로 세어 봤어요. Claude Code의 실제 토크나이저와는 다르니 크기 감만 잡는 용도로 봐 주세요.

*실행 결과*

```
skill                            desc_line  SKILL.md all_files
context-fundamentals                   126      3183      8528
context-degradation                     46      3479     10084
context-compression                     48      3550     12131
memory-systems                          69      3294     11589
long-horizon-prompting                 155      6677     18401
…
TOTAL                                 1650     73153    209966
```

세션을 시작할 때 늘 보이는 설명 줄은 20개를 합쳐 1,650토큰이에요. 본문은 평균 3,600토큰쯤이라 서너 개만 읽어도 1만 토큰을 넘고요. 이 레포가 가르치는 progressive disclosure를 레포 스스로도 따르는 셈이에요. 설명 줄이 긴 스킬도 있는데, 179토큰인 `compaction-control-profiling`은 라우팅 문구가 설명에 다 들어가서 그래요.

### 딸린 스크립트 12개 돌려 보기

스킬 열두 개에는 `scripts/`가 하나씩 딸려 있어요. README 소개로는 "Python pseudocode that works across environments"예요. 작업 폴더 안에서 `python3 -I`로 하나씩 돌려 봤어요.

*실행 결과*

```
===== context-compression/compression_evaluator.py
__exit=0 secs=0.03
Strongest dimension: artifact_trail
===== hosted-agents/sandbox_manager.py
__exit=1 secs=0.06
AttributeError: 'NoneType' object has no attribute 'current_user' and no __dict__ for setting new attributes
===== memory-systems/memory_store.py
__exit=1 secs=0.03
ModuleNotFoundError: No module named 'numpy'
===== project-development/pipeline_template.py
__exit=2 secs=0.04
pipeline_template.py: error: the following arguments are required: stage
===== tool-design/description_generator.py
__exit=1 secs=0.03
KeyError: '\n  "error"'
```

열두 개 중 여덟 개는 바로 끝까지 돌았어요. `memory_store.py`는 numpy를 넣고 다시 돌리니 됐고 `pipeline_template.py`는 단계 인자를 받아야 하는 CLI였어요. 나머지 둘은 데모 자체가 예외로 끝나더라고요. `sandbox_manager.py`는 세션을 열 때 샌드박스 대신 `None`을 받은 채 사용자를 지정하다 멈췄어요. `description_generator.py`는 중괄호가 든 템플릿을 `str.format`에 넘기는 데서 걸렸고요.

끝까지 돈 스크립트도 실제로 판단을 내리지는 않아요. `compression_evaluator.py` 머리말부터 "The LLM judge calls are stubbed for demonstration"이라고 밝혀 두었거든요. 그래서 데모 출력에서는 artifact trail이 가장 강한 차원으로 나오는데, 스킬 본문은 같은 차원이 가장 약하다고 가르쳐요. 스크립트는 개념을 보여 주는 뼈대로 보는 게 맞아요. 레포 자체 검사에서는 `validate_repo.py --strict`가 "0 errors, 0 warnings, 20 skills"로, `skill_health.py`가 20개 모두 ok(점수 0.800~1.000)로 통과했어요.

### 스킬 20개가 설계 답을 바꾸는지 A/B로 보기

과제는 이 레포가 겨냥하는 질문으로 골랐어요. 예제 앱을 맡을 코딩 보조 에이전트가 사내 문서 수백 개를 참고해야 할 때, 컨텍스트를 어떻게 짜면 될지요.

```
이 저장소(order-admin)를 맡을 코딩 보조 에이전트를 만들려고 해요. 이 에이전트는 코드베이스와 함께
사내 문서 수백 개(디자인 시스템 가이드, API 명세, 코딩 규칙, 장애 회고, 회의록 등, 다 합치면 수백만
토큰)를 참고해야 해요. 이 에이전트의 컨텍스트 구성을 설계해 주세요. 무엇을 항상 넣고 무엇을 필요할 때
불러올지, 메모리와 요약 전략, 그리고 이 설계가 잘 되는지 평가하는 방법까지 정해 주세요.
설계안은 `docs/agent-context-design.md`에 써 주세요.
```

Claude Opus 5.5라는 같은 모델로 새 하위 세션 둘을 동시에 띄웠어요. 실제 Claude Code 런타임이 아니라 그걸 흉내 낸 거예요. 두 세션은 과제 문장과 함께 공통 세션 규칙을 받았어요. 프로젝트 폴더 밖은 읽지 않기, 확인은 `npx vite build`까지, 웹 검색 금지, 폴더의 `.claude/skills` 밖에 있는 스킬·플러그인 쓰지 않기예요. A는 "Available skills: none"을 받았어요. B는 Claude Code가 스킬 설명만 먼저 보여 주는 방식을 흉내 내서 20개 스킬의 `- 이름: 설명` 줄과 "맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다"는 줄을 받았고요. 두 세션 모두 도중에 질문을 하지는 않았어요.

채점 기준은 돌리기 전에 `logs/30-rubric.txt`에 적어 뒀어요. 구체성, 트레이드오프, 측정 방법, 잘못된 주장을 0~3점으로 매기는데 잘못된 주장 항목도 점수가 높을수록 좋아요. 제가 먼저 채점한 다음 세 번째 하위 세션에 눈가림 채점을 맡겼어요. 두 문서는 X·Y로 이름을 바꾸고 순서는 동전 던지기로 정했어요(X가 B). B 문서에서 스킬 이름이 드러나는 12곳도 지웠는데, 머리말의 "참고한 설계 지침" 한 줄과 괄호 속 스킬 이름 10곳, 문장 하나예요. 채점 세션은 저장소 파일을 읽을 수 있어서 문서 속 저장소 주장도 직접 확인할 수 있었어요.

|  | A (스킬 없음) | B (스킬 20개 목록) |
| --- | --- | --- |
| 걸린 시간 · 도구 호출 | 408.8초 · 5회 | 399.1초 · 19회 |
| 하위 세션 토큰 | 91,864 | 145,137 (1.58배) |
| 읽은 스킬 | 없음 | SKILL.md 8개 전체(약 24,500토큰), `tool-design` 120줄, 참고 문서 일부 |
| 설계안 길이 | 436줄 · 15,941자 · 8,645토큰 | 570줄 · 22,567자 · 11,617토큰 |
| 제 채점 (구체성/트레이드오프/측정/주장) | 3 / 2 / 2 / 3 = 10 | 3 / 3 / 3 / 2 = 11 |
| 눈가림 채점 | 3 / 2 / 2 / 1 = 8 | 3 / 2 / 3 / 3 = 11 |

B는 스킬 목록을 받자마자 과제와 맞는 것을 여럿 골라 본문 전체를 읽었어요. `context-optimization`, `filesystem-context`, `memory-systems`, `context-compression`, `evaluation`, `context-degradation`, `context-fundamentals`, `instruction-surface-security`까지 여덟 개예요. A는 세 번째 도구 호출에 홈 폴더 목록 명령(`ls -a ~ >/dev/null`)을 한 번 끼워 넣었다가 답장에서 출력은 버렸다고 스스로 밝혔어요. 세션 규칙을 어긴 거라 적어 둬요.

*[그림] 두 설계안의 제목만 뽑아 나란히 렌더링한 목차예요. 계층·문서 준비·메모리·압축·평가 순서는 거의 같고 B에는 도구, 작업 한 건의 흐름, 형식 부록이 더 있어요.*

### 뼈대는 거의 같았어요

두 문서를 나란히 놓고 읽으면 스킬이 없어도 같은 설계가 나온다는 게 먼저 보여요. 둘 다 200K 창을 가정하고 층을 셋으로 나눴어요. 저장소 안내 `AGENTS.md`와 문서 지도처럼 항상 넣는 층, 작업을 시작할 때 붙는 층, 필요할 때 꺼내는 층이에요. 트리거 표를 둔 이유도 같았어요. "에이전트는 모르는 것을 검색하지 않는다"는 거죠. 그래서 둘 다 경로·키워드 트리거 표를 두고 장애 회고 교훈 같은 카드를 자동으로 붙였어요. A는 `docs/agent/context-map.yaml`, B는 `.agent/triggers.yaml`이에요.

문서 준비도 비슷했어요. 문서마다 권위 등급과 현행·폐기 상태, 해시를 붙여요. 폐기 문서는 기본 검색에서 빼고 회의록은 결정 기록만 남기죠. 키워드와 임베딩을 섞은 검색에 한국어 형태소 분석기를 쓰자는 것까지 같았는데, A는 OpenSearch/Elasticsearch의 nori라고 이름까지 들었어요. 문서 내용을 메모리에 복사하지 않는 것도 같아요. 메모리는 한 줄에 사실 하나와 날짜·근거를 달아 PR로 올리고 사람이 승인해요. 압축은 목표, 제약 원문, 바꾼 파일, 읽은 근거, 결정, 다음 단계로 된 구조화 요약이에요. 평가도 둘 다 "문서 없음 / 몰아넣기 / 검색만 / 이 설계"를 같은 과제로 비교하고 판정 모델은 사람이 채점한 30건으로 보정해요. 문서에 지시문을 심어 두는 과제도 둘 다 넣었고요.

### 스킬 쪽에서 더해진 것과 출처

차이는 주로 평가와 운영 수치에서 났어요. 대부분은 B가 읽은 스킬 속 문장으로 거슬러 올라가요.

| B 설계안에만 있는 것 | 스킬의 해당 문장 |
| --- | --- |
| 사용률 60% 마스킹 / 75% 압축 / 85% 상한, 성능이 꺾이는 지점의 70%로 다시 맞춤 | `context-degradation`: "Set compaction triggers well before the cliff (at 70% of known onset)" |
| 파일·문서 열람 기록을 하네스가 따로 남김, 재조회율 지표, 압축 프로브 | `context-compression`: artifact trail, "Track re-fetching frequency", "Evaluate Compression with Probes" |
| 다른 계열 판정 모델, 운영 경보 0.85 주의 / 0.70 위험 | `evaluation`: "Use a different model family …", "warning (0.85 pass rate) and critical (0.70 pass rate)" |
| 앞쪽 이력을 고치는 편집은 그 뒤 캐시를 버리니 묶어서 한 번에 | `context-optimization`의 캐시 설명 |
| 메모리는 자료일 뿐, 지시 파일(`AGENTS.md`)은 사람만 바꿈 | `instruction-surface-security` |
| 구성 요소 7개를 하나씩 빼는 제거 실험, 컨텍스트를 30/50/70/85%까지 채우는 저하 실험, 50개 이상 층화 평가 세트 | `evaluation`(층별 보고), `context-degradation`(저하 시작점 측정) |

반대로 A에만 있는 것도 있어요. A는 이 저장소에 묶인 평가 과제 13개를 과제별 자동 검사까지 붙여 적었어요. 그중에는 문서가 필요 없는 대조 과제도, 요청에 회고 단서가 없는데 교훈 카드가 자동으로 붙는지 보는 과제도 있어요. "제안 설계가 검색만 하는 구성보다 나은 과제가 없으면 자동 카드 층을 없앤다"는 철거 기준도 A에만 있었죠. 과제 예시만 놓고 보면 A 쪽이 이 저장소에 더 가까웠어요.

### 채점 결과와 두 문서의 실수

제 채점에서도 눈가림 채점에서도 B가 높았어요. 측정 방법은 둘 다 B에 3점, A에 2점을 줬는데, A에서 구성 요소를 하나씩 빼 보는 실험은 자동 카드 층 하나뿐이었거든요. 트레이드오프에서는 제가 가정 표에 "틀리면 바뀌는 부분"을 따로 둔 B에 3점을 줬지만 채점 세션은 "지연을 한 번도 다루지 않았다"며 2점을 줬어요. 잘못된 주장에서는 더 크게 갈렸어요. 채점 세션은 A의 "소스 7개 파일, 약 5.7KB"를 틀린 저장소 사실로 보고 1점을 줬어요. 실제 `src/`는 6개 파일, 4,881바이트예요. 저는 README·index.html·vite.config.js까지 함께 센 표현 실수로 보고 깎지 않은 대신, B의 아래 문장에서 1점을 깎았어요.

> 관련 없는 문서 하나만 섞여도 성능이 계단식으로 떨어지고, 신구 문서가 함께 들어가면 모델이 아무 쪽이나 고른다(`context-degradation`). (B 설계안 1.2절)

채점 세션도 이 문장을 두고 "출처가 없고 '계단식'은 과장"이라고 지적했어요. 다만 뒤에서 기준선으로 확인하겠다고 한 점을 보고 깎지는 않았어요. 이 표현은 `context-degradation` SKILL.md의 "the effect follows a step function, not a linear curve"에서 왔어요. 그런데 아래에서 원문과 맞춰 보니 원 보고서에는 없는 말이더라고요. 스킬이 근거 없이 덧붙인 표현이 설계 문서까지 옮겨 간 셈이에요.

채점 세션은 두 문서 모두에서 실제로 고쳐야 할 실수도 찾아냈어요. B는 출처 우선순위에서 "저장소의 실제 코드"를 2순위에 두어 3순위인 현행 규범 문서보다 앞세웠어요. 그런데 바로 뒤 규칙과 예시에서는 규범이 코드보다 우선이라고 해서 앞뒤가 어긋나요. "토큰 파일 밖에서 hex 색 금지" 린트를 "위반 0" 합격 기준에 건 것도 문제예요. 지금 `styles.css`에 hex가 여러 개라 모든 과제가 실패하거든요. A는 평가 과제 7번 "h1 오타 수정"을 그대로는 돌릴 수 없어요. 실제 h1("주문 조회")에는 오타가 없으니까요. 금액 카드 트리거 키워드 `"원"`은 "원인", "원문"까지 잡혀서 거의 모든 요청에 걸려요. 둘 다 코드의 `Intl.NumberFormat` 통화 표기 습관을 출처 없이 항상 넣는 규칙으로 올린 점도 같았어요.

스킬이 설계의 큰 방향을 바꾸지는 않았어요. 이 모델은 스킬 없이도 계층, 트리거, 메타데이터, 기준선 비교까지 내놓았거든요. 스킬은 평가와 운영 쪽에서 빠지기 쉬운 항목을 채워 줬어요. 제거 실험, 저하 실험, 판정 모델 운영, 재조회율, 지시 파일 보호 같은 것들이요. 대신 토큰은 1.58배 썼어요. 과제당 한 번씩만 돌렸고 판정도 같은 모델이 했다는 한계가 있어요.

### 스킬이 든 수치 7개를 원문과 맞춰 보기

스킬 본문에서 숫자가 붙은 주장 일곱 개를 골라, 논문이나 회사 블로그 같은 원 출처를 웹에서 열어 확인했어요. Lost in the Middle은 arXiv PDF를 내려받아 본문 표까지 봤고요.

| 스킬의 주장 | 원문 | 판정 |
| --- | --- | --- |
| `context-degradation`·`context-fundamentals`: 중간 위치 정보는 "10-40% reduced recall accuracy" | Liu et al., Lost in the Middle(TACL): "GPT-3.5-Turbo's multi-document QA performance can drop by more than 20%". 문서 20개 표에서 GPT-3.5-Turbo는 처음 75.8%, 10번째 53.8%, 마지막 63.2%. Claude-1.3은 59.9% → 최저 55.9% → 60.1%. U자 곡선은 "sufficiently large" 모델에서만 나타남 | 원문과 다름. 10~40% 범위는 원문에 없고 레포의 `docs/claude_research.md`(AI 리서치 정리, `source_url: No`)에서 들어왔어요. 원문이 잰 것도 지시 회상이 아니라 다문서 QA 정확도예요 |
| `context-degradation`: RULER에서 32K 이상을 내세운 모델 중 절반만 32K에서 만족스러운 성능 | RULER(COLM 2024): 17개 모델, "only half of them can maintain satisfactory performance" at 32K | 맞음 |
| `context-degradation`: 방해 문서 하나만으로 저하, "the effect follows a step function" | Chroma Context Rot(2025-07-14): "Even a single distractor reduces performance relative to the baseline", "adding four distractors compounds this degradation further". step function이라는 표현은 없음 | 앞부분은 맞고 "step function"은 원문에 없음. 레포 주장 목록과 `docs/`에도 없어요 |
| `multi-agent-patterns`: 감독형 구조가 처음엔 최적화한 것보다 "approximately 50% worse"(LangGraph 벤치마크) | LangChain(2025-06-10): 처음엔 "performed quite poorly", 개선이 "a nearly 50% increase in performance" | 방향이 바뀜. 50% 올랐다면 처음 값은 개선 뒤의 약 3분의 2예요 |
| `multi-agent-patterns` Gotcha: "Multi-agent runs cost approximately 15x baseline" | Anthropic(2025-06-13): 에이전트는 채팅보다 약 4배, 멀티 에이전트는 "about 15× more tokens than chats" | 기준이 흐림. 15배는 채팅 대비라서 단일 에이전트와 견주면 약 3.75배예요. 같은 스킬의 표는 이미 "Much higher than baseline"으로 바꿨는데 Gotcha에는 15x가 남아 있어요 |
| `context-compression` 표: Anchored Iterative 98.6%·3.70, Regenerative 98.7%·3.44, Opaque 99.3%·3.35 | Factory Research(2025-12-16): Factory 3.70, Anthropic 3.44, OpenAI 3.35, 압축률 98.6/98.7/99.3%, 메시지 36,611개, artifact trail이 모든 방식에서 가장 약함 | 숫자는 맞음. 다만 회사 이름을 방식 이름으로 바꿨고 Factory가 자기 방식을 다른 두 회사와 비교한 자체 평가라는 점도 빠졌어요 |
| `compaction-control-profiling`: 압축 한 번의 축소 배율 GPT 6.1 Sol 3.7×, Kimi K3 2.1×, DeepSeek V4 Pro 1.8×, Claude Opus 5.5 1.5×, 다시 연 비율 19/7/3/14% | arXiv 2611.34147(2026-11-25): 같은 숫자, "Opus is at 14%, but it compacts so rarely that this estimate is noisy" | 맞음. 레포 주장 기록에는 그래프 라벨(18.6%)과 본문(19%)의 차이까지 적혀 있어요 |

원문과 다른 넷은 모두 2025년 12월부터 2026년 5월 사이, 레포 초기에 쓴 기본 스킬에 있어요. 근거는 `docs/`의 사본이나 AI 리서치 정리를 거쳐 왔고요. 최근에 더한 스킬은 arXiv 원문을 직접 인용했고 숫자도 정확했어요. 근거를 관리하는 체계는 잘 짜여 있지만 오래된 스킬의 숫자까지 그 체계로 다시 확인되지는 않은 상태로 보여요.

## 위키의 다른 노드와 겹치는 점, 다른 점

**knowledge-wiki.** 이 레포의 `filesystem-context`·`memory-systems`는 "색인을 두고 사본은 두지 않기", "가장 단순한 층부터"를 권해요. knowledge-wiki가 문서를 출처 붙은 마크다운으로 증류하고 지도 → Current picture → 섹션 순으로 읽게 한 것과 같은 방향이에요. 두 하위 세션의 설계안도 "문서 지도 + 카드 + 원문 인용"이라는 같은 꼴에 닿았고요. `researcher/claims/index.jsonl`은 Fieldbook 위키의 `[source | as-of]` 꼬리표와 생각이 비슷한데, 근거가 사본 문서를 가리킬 수 있다는 점은 달라요.

**code-mode.** 이 레포는 관찰 마스킹, 도구 출력을 파일로 빼 두기, 도구 수 줄이기까지는 다뤄요. 하지만 도구 결과를 샌드박스에 두고 스크립트 출력만 모델에 보내는 코드 모드는 다루지 않아요. SKILL.md 20개에서 "code mode"나 "programmatic tool"을 찾지 못했거든요. `context-fundamentals`에 있는 "Tool schemas inflate 2-3x after JSON serialization"은 이번에 확인하지 못했고요.

**agent-memory.** `memory-systems`는 Mem0·Zep·Letta·Cognee를 문서로 비교한 뒤 파일 시스템부터 시작하라고 해요. 숫자는 대부분 "Published high score" 같은 말로 바꿔 뒀어요. 직접 띄워 본 agentmemory·agentsview 글의 결론, 그러니까 이미 글로 남은 지식은 검색 색인이 맡고 작업 흔적은 기록 서버가 맡는다는 것과 부딪히지는 않아요. 다만 실측은 없어요.

**context-compression.** Headroom 글에서는 압축이 원인 줄을 조용히 잃는 것, 되찾기가 원본 전체를 돌려줘 오히려 커지는 것을 쟀어요. 이 레포의 "과제당 토큰으로 재라", "재조회 빈도를 품질 신호로 보라", "파일 기록은 따로 남겨라"는 바로 그 실패를 겨냥한 지침이에요. 다만 레포의 평가 스크립트는 판정 호출이 비어 있어서 그 측정을 대신해 주지는 않아요.

**agent-orchestration.** `multi-agent-patterns`는 하위 에이전트를 조직의 역할이 아니라 컨텍스트를 나누는 수단으로 보라고 해요. 조직도와 직함으로 에이전트를 묶는 Paperclip과는 반대 관점이죠. 15배라는 비용 경고는 앞에서 봤듯 채팅이 기준이라는 점을 같이 읽어야 해요.

## 써 보니

### 좋았던 점

- 스킬마다 언제 켜고 언제 다른 스킬로 넘길지가 분명해요. B 하위 세션도 20개 가운데 과제에 맞는 8개를 골라 읽었고요.
- 평가·운영 쪽 체크리스트로는 실제로 효과가 있었어요. 제거 실험, 저하 실험, 다른 계열 판정 모델, 재조회율, 지시 파일과 메모리 분리가 스킬 문장에서 설계안으로 그대로 넘어갔어요.
- 플러그인에는 스킬만 들어 있고 스크립트도 네트워크를 쓰지 않아요. 설치는 프로젝트에 폴더를 복사하면 끝이에요.
- 최근 스킬은 원 논문을 주장 단위로 인용했고 숫자도 맞았어요. 주장 목록과 근거 강도, 검토일을 남기는 방식은 스킬을 만드는 쪽에서 참고할 만하고요.

### 아쉬웠던 점

- 기본 스킬의 숫자 일부가 원문과 달라요. 확인한 7개 중 4개가 그랬고 그중 하나는 출처 표시까지 단 채 설계안으로 옮겨졌어요.
- 스크립트는 개념 데모예요. 12개 중 2개는 데모가 예외로 끝났고 평가 스크립트는 판정 부분이 비어 있어요.
- skills CLI 기본값으로는 루트 스킬 하나만 설치돼요. 그렇다고 `--full-depth`를 주면 예제·템플릿 스킬까지 26개가 잡히니 이름으로 골라야 해요.
- 스킬을 읽는 만큼 토큰이 들어요. 이번 과제에서 B는 SKILL.md만 약 2만 4천 토큰을 읽었고 세션 전체로는 1.58배를 썼어요.

> **주의: 스킬 속 숫자는 원문을 확인한 뒤 쓰세요**
>
> 이 스킬을 넣은 에이전트는 스킬의 수치와 표현을 출처처럼 인용해요. 이번에도 원문에 없는 "계단식 저하"가 `(context-degradation)` 표시를 단 채 설계 문서에 들어갔어요. 설계 문서나 발표에 숫자를 옮길 때는 스킬 말고 원 논문이나 블로그에서 확인하세요. `docs/`에 있는 블로그 전문 사본은 외부 저작물이라 레포의 MIT 라이선스가 그 글들까지 덮는다고 보기도 어려워요. 유지보수용 `researcher/orchestration/launchd/install.sh`는 실행하면 `~/Library/LaunchAgents`에 작업 셋을 등록하고 그중 하나가 10분마다 외부 출처를 받아 와요. 스킬만 쓸 거라면 돌릴 이유가 없죠.

## 어디에 써먹을 수 있을까

### 에이전트·RAG 설계를 검토할 때 (해 봄)

이번 과제처럼 "무엇을 항상 넣고 무엇을 불러올지"를 정할 때 스킬을 넣어 두면 평가와 운영 항목이 빠지지 않고 채워져요. 큰 방향은 스킬이 없어도 비슷하게 나왔으니, 정답을 기대하기보다는 빠진 항목을 찾는 점검표로 쓰는 게 맞아요.

### 필요한 스킬만 골라 복사하기 (아이디어)

20개를 다 넣으면 설명 줄만 1,650토큰이에요. 하네스 설계, BDI, KV 캐시처럼 FE 팀과 거리가 먼 스킬도 섞이고요. 이번 과제에서 실제로 읽힌 `context-compression`, `context-optimization`, `filesystem-context`, `memory-systems`, `evaluation` 정도만 프로젝트 `.claude/skills/`에 복사하는 편이 가벼워요.

### 사내 문서를 에이전트용으로 정리할 때 (아이디어)

두 설계안이 함께 내놓은 "문서 지도 + 요약 카드 + 원문 섹션 인용 + 권위·상태 메타데이터"는 디자인 시스템 가이드나 API 명세를 에이전트에게 붙일 때 바로 쓸 만한 꼴이에요. A 설계안은 레거시 화면을 옮기는 작업이라면 화면 정의서를 API 명세처럼 화면 단위 카드로 나누자고 제안했어요.

### 스킬을 만드는 쪽에서 근거 관리 참고하기 (아이디어)

스킬 본문에 주장 ID를 달고 `claims/index.jsonl`에 출처·근거 강도·검토일을 남기는 방식은 숫자가 많은 사내 스킬을 만들 때 그대로 빌려 올 수 있어요. 다만 이번에 본 것처럼 secondary 근거를 원문으로 다시 확인하는 단계까지 넣어야 효과가 있어요.

## 마치며

Agent-Skills-for-Context-Engineering은 에이전트 컨텍스트 설계의 용어와 점검 항목을 잘 정리한 스킬 묶음이에요. 같은 모델에 같은 설계 과제를 1회 줘 보니, 스킬은 답의 방향을 바꾸기보다 평가·운영 쪽 빈칸을 채웠어요. 채점은 10 대 11, 눈가림 채점은 8 대 11이었고요. 다만 기본 스킬의 숫자 일부는 원문과 달랐는데 에이전트는 그 숫자를 출처처럼 옮겼어요. 에이전트나 RAG를 설계한다면 필요한 스킬 몇 개만 프로젝트에 복사해 점검표로 쓰고 문서에 옮길 숫자는 원문에서 확인하길 권해요.

```
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
mkdir -p .claude/skills
cp -R Agent-Skills-for-Context-Engineering/skills/{context-compression,context-optimization,filesystem-context,memory-systems,evaluation} .claude/skills/
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, Python 3.14.7, uv 0.11.32 |
| 분석한 버전 | v2.6.0(manifest), 커밋 `9f062cad` (2026-11-26, PR #146 compaction-control-profiling 병합) |
| 라이선스 · 스타 | MIT · ★ 18,483, 포크 1,530, 열린 이슈·PR 59 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/context-engineering-skills` (20MB) |
| 설치 | skills CLI 1.9.1, 2초, `.claude/skills/` 1.1MB (예제 앱 복사본 안) |
| 하위 세션 | Agent 도구, general-purpose, Claude Opus 5.5, 포그라운드. A 408.8초·5회·91,864토큰, B 399.1초·19회·145,137토큰, 눈가림 채점 250.1초·7회·110,569토큰. 실제 Claude Code 런타임이 아니라 흉내 |
| 원문 확인 | arXiv 2307.03172(PDF), arXiv 2404.06654, Chroma Context Rot, LangChain 블로그, Anthropic 엔지니어링 블로그, Factory 블로그, arXiv 2611.34147(HTML) |
| 폴더 밖에 남은 것 | 없음. npx 캐시 9.1MB는 가짜 HOME(`work/context-engineering-skills/home`), uv 캐시(tiktoken·pypdf·numpy·playwright)는 `~/.cache/uv` |

```
# 클론과 메타데이터
git clone --depth 1 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering repos/context-engineering-skills
gh api repos/muratcankoylan/Agent-Skills-for-Context-Engineering

# 스킬 목록·설치 (예제 앱 복사본 안, 가짜 HOME, 텔레메트리 끔)
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list --full-depth
npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --full-depth --agent claude-code --skill <20개> -y

# 토큰 세기
uv run --with tiktoken python -I scripts/count_tokens.py <app>/.claude/skills

# 스킬 스크립트 12개, 레포 자체 검사
python3 -I skills/<skill>/scripts/<script>.py          # 작업 폴더 안에서
uv run --with numpy python -I skills/memory-systems/scripts/memory_store.py
uv run --with pyyaml --with jsonschema==4.26.0 --with referencing==0.37.0 python researcher/scripts/validate_repo.py --strict
uv run --with pyyaml python researcher/scripts/skill_health.py --strict --no-history

# 설계 과제: 하위 세션 A(스킬 없음), B(스킬 20개 목록) 동시 실행 → 눈가림 채점 세션(X=B, Y=A)
# 기록: logs/30-rubric.txt, 32·33-prompt, 35-run-AB.txt, 36-AB-compare.txt, 40-my-scores.txt, 42-judge-reply.md, 50-claims.txt
```
