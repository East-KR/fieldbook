---
name: knowledge-wiki
description: knowledge-wiki(anthropics/claude-quickstarts의 managed-agents/knowledge-wiki). 천천히 바뀌는 문서 묶음을 Claude Managed Agents 동적 워크플로 한 번(추출 → 해소 → 분석 → 정리)으로 마크다운 위키(Agent Knowledge format)에 증류해 메모리 스토어에 두고, 분석가 에이전트가 위키를 읽기 전용으로 붙여 출처를 인용하며 답하게 하는 패턴과 그 quickstart. Fieldbook 위키가 이 형식을 로컬 파일과 서브에이전트로 옮긴 것이라, 이 위키의 규칙(출처 꼬리표, CONFLICT, was X until, 단일 작성자, Current picture)이 어디서 왔는지, 원본의 비용 모델·파이프라인·스키마·벤치마크(프로젝트 자체 측정), 로컬로 옮겼을 때 빠지는 것(버전 기록, 실행 기록, 강제된 읽기 전용)과 동시 쓰기 위험을 볼 때 읽는다. 원본 노트북은 실행하지 않았고 Fieldbook 위키 쪽 명령만 돌렸다.
aliases: ["knowledge-wiki", "knowledge wiki", "지식 위키", "Knowledge wiki with a dynamic workflow", "Agent Knowledge format", "claude-quickstarts/managed-agents/knowledge-wiki", "managed-agents/knowledge-wiki", "distill_documents_into_knowledge_wiki.ipynb", "distill once", "한 번 증류", "위키 증류", "wiki-extractor", "wiki-resolver", "wiki-analyzer", "wiki-organizer", "wiki-builder", "escalations.md", "CONFIRMED UNRESOLVABLE", "MOVED TO", "WIKI_SCHEMA", "ANALYST_SYSTEM", "COOKBOOK_DOCS", "ALLOW_WEB_RESEARCH", "Managed Agents memory store", "메모리 스토어", "dynamic workflow", "동적 워크플로", "Not in the wiki"]
metadata:
  type: architecture
  repo: anthropics/claude-quickstarts
  homepage: https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki
  license: MIT
  tags: [AI, 에이전트 메모리, 지식 위키, 문서 정리]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-02-knowledge-wiki, 2026-12-04-context-engineering-skills]
---

## Current picture

- 무엇인가: 문서를 질문마다 새로 뒤지는 대신 한 번 읽어 출처 붙은 마크다운 위키로 만들어 두고, 그다음 질문은 위키만 읽기 전용으로 읽어 답하게 하는 패턴이다. Anthropic의 Claude Managed Agents quickstart(`managed-agents/knowledge-wiki`, 커밋 4a4224b, 2026-11-06)가 노트북 하나로 보여 준다(문서에 따르면). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 실행 범위: 원본 노트북은 실행하지 않았다(API 자격 증명, Managed Agents beta, 기록된 실행 약 $16, EDGAR에 이름·이메일 필요). 원본 숫자는 모두 README와 노트북에 저장된 2026-11-01 실행의 프로젝트 자체 측정값이다. 직접 돌린 것은 같은 형식으로 지은 Fieldbook 위키의 `python3 tools/wiki.py` list·search·show·check와 파일 세기, 읽기 전용 점검 스크립트이고 모델 호출은 없었다(status partly-tried). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 파이프라인: 세션 하나, `user.message` 하나, 워크플로 실행 하나. 리드 에이전트 `wiki-builder`가 메시지를 읽고 JavaScript 워크플로를 써서 `wiki-extractor`(배치마다) → `wiki-resolver`(1) → `wiki-analyzer`(배치마다) → `wiki-organizer`(1)를 돌린다. 리드 에이전트는 문서를 읽지 않는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 스키마(`/_schema.md`, Agent Knowledge format): YAML frontmatter + `[[<slug>]]` 링크 간선, 사실 줄마다 `[source: <doc> | as-of: <date>]`, 원문별 `relations|metrics|open_questions/<doc-slug>.md`는 단일 작성자, 엔티티 노드는 공유, 기준이 다른 숫자는 합치지 않음, 전역 부재 주장 금지, 큰 노드는 `## Current picture`. Fieldbook `wiki/_schema.md`가 이 규칙을 거의 그대로 가져왔다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 충돌 처리(정리 프롬프트): 나중의 정정이면 `was X until <date>, per <source>`, 아니면 `CONFLICT: <source A, date> says …; <source B, date> says …`로 둘 다 두고, 사람의 결정과 에이전트의 추론을 구분한다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 분석가: 위키를 `read_only`로 붙이고 질문마다 새 세션, 도구는 read·glob·grep. `_index.md` 첫 60줄의 Where to start → 노드 첫 60줄(Current picture) → 필요한 섹션만 읽고, 답이 없으면 "Not in the wiki"와 필요한 문서 이름을 말한다(노트북 `ANALYST_SYSTEM`). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 핵심 수치(프로젝트 자체 측정, 재현 안 함): 기록된 core 실행은 문서 10개 → 배치 25개, 빌드 16.5분, 세션 목록가 $16.02(추정 $25.77), 메모리 212개·버전 1,096개. 벤치마크(질문 21개, 27회, 채점 모델 둘)에서 위키의 Haiku 5.5 91.9 ± 0.7($0.0056/답) 대 원문을 뒤진 Sonnet 5.5 92.8 ± 0.5($0.086/답), 손익분기 약 240개. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- Fieldbook에서 직접 본 것: 노드 72, 원문 39, 원문별 파일 39/39/39, 주의점 207(high 22, medium 88, low 97), `wiki.py check` 0 problems. "어떤 MCP 서버를 써 봤고 주의점은?"은 `search "띄워 본 MCP"` → `show mcp` → `show mcp --section Security`로 출처 붙은 답이 나왔다. 넓은 `search "MCP 서버" --limit 8`은 `mcp` 노드를 잘랐다(결과에 순위 없음). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- Fieldbook의 차이: 글 하나가 배치 하나이고, 글 에이전트가 자기 노드와 원문별 파일만 쓰고 공유 노드 몫은 `_inbox/<slug>.md`로, 정리 담당 하나가 합친다. 해소·분석 단계는 없다(열린 질문 426줄, RESOLVED 0). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 가장 중요한 한계: 로컬로 옮기면 메모리 스토어의 버전 기록(30일 되돌리기), 플랫폼 실행 기록, 강제된 읽기 전용이 빠진다. Fieldbook 폴더는 git 저장소도 아니었다. 원본 쪽은 Managed Agents 세션이 zero data retention·HIPAA 대상이 아니라는 데이터 문제가 있다(문서에 따르면, [[cautions-medium]] 68번). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 같은 별칭을 가진 노드 쌍이 Fieldbook에 74개(원본 기록된 실행은 6개). 원본 정리 규칙 "한 실제 이름은 한 노드"를 Fieldbook 스키마는 옮겨 오지 않았다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

다른 섹션: What it is, Pipeline, Schema rules, Read-only analyst, Recorded run, Benchmark and cost model, Limits and gotchas, Security and privacy, Fieldbook adaptation, Observed in Fieldbook (tried), Differences and concurrency, Use cases, Related.

## What it is

- 위치: GitHub `anthropics/claude-quickstarts`의 `managed-agents/knowledge-wiki`. 레포 MIT, 스타 21,936, 포크 3,611(레포 전체, GitHub API). 폴더는 2026-08-03 커밋 40a7a14로 처음 들어왔고, 4a4224b(2026-11-06) "Knowledge wiki: rebuild the quickstart on a dynamic workflow (#534)"에서 동적 워크플로로 다시 지어졌다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 구성: 노트북 `distill_documents_into_knowledge_wiki.ipynb`(셀 44개, 기록된 실행 출력 저장), `prompts/`(`analyzer_system.md`, `organizer_system.md`, `lead_system.md`, `baseline_system.md`), `utilities.py`(2,979줄), `fetch_data_room.py`·`build_manifest.py`·`fetch_real_deck.py`·`make_analyst_docx.py`, `example_data/`(합성 파일 둘), 설치 안내용 `CLAUDE.md`·`skill.md`. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 대상(README): 천천히 바뀌는 문서 묶음에 같은 종류의 질문을 반복해서 받는 에이전트를 만드는 개발자. 예시는 M&A 실사(노트북 예제), 법률 증거 개시, 제품 문서 위의 고객 지원. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 예제 코퍼스: 실제로 끝난 비상장화 거래의 SEC 공시(레포에 없고 EDGAR에서 받음)와 합성 파일 둘(Word 애널리스트 노트, 데이터 공급사 CSV). 합성 노트의 EBITDA 추정치(약 $252M, 신용계약 기준)는 회사 보고치($235.4M)와 기준이 달라 위키가 둘을 섞지 않는지 보는 장치다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 티어: `core`(기본, 공시 8개, 2.8MB 텍스트, 기록된 실행), `quickstart`(짧은 공시 8개), `mini`(26), `standard`(37), `full`(42). core만 기록됐다(README). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 왜 한 번 증류하나(노트북): 검색 인덱스는 구절을 찾지만 가장 어려운 사실(이름이 같은 지표 둘, 이름이 셋인 회사, 나중 공시가 뒤집은 숫자)은 문서끼리 견줘야 나온다. 위키는 이걸 지을 때 한 번 풀어 두고 충돌은 충돌로 남긴다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 내 문서로: `COOKBOOK_DOCS`에 `[SOURCE: ...]` 줄로 시작하는 `.txt` 폴더를 주고, 스키마 어휘·추출·해소·분석가 프롬프트·steering·질문 목록을 바꾼다(노트북 마지막 셀). `kw.normalize_any`가 PDF·Word·Excel·PowerPoint·메일을 텍스트로 바꾼다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Pipeline

- 빌드 = 세션 하나, 메시지 하나, 워크플로 실행 하나, 세션 예산 하나(`BUDGET_USD` 기본 $60). 메시지는 위키 경로, 배치 폴더 목록, 에이전트마다 "무엇을 하고 무엇을 기다리는지" 한 문장만 적고, 단계 순서는 그 문장에서 나온다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `wiki-builder`(리드, 기본 `claude-sonnet-5-5`): `lead_system.md` 규칙. 실패한 추출기·분석기는 한 번 더, 그래도 추출 못 한 배치가 있으면 이후 단계 없이 끝냄("일부 문서로 지은 위키는 빠진 문서가 아무 말도 안 한 것처럼 답한다"), 해소·정리 실패는 기록만, 끝나면 JSON 한 줄 보고. 도구는 read·glob뿐. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 리드는 `multiagent_20261001`로 미리 정한 에이전트 넷만 부를 수 있다(inline agents·subagents 끔). 쓴 워크플로는 `step.workflow`, `step.parallel`, `step.agent`, `step.skip`으로 Extract·Resolve·Analyze·Organize·Report 다섯 단계를 짰다(노트북에 저장). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `wiki-extractor`(배치마다, 기본 `claude-haiku-5-5`): 배치를 끝까지 읽고 스키마대로 적는다. 만들기 전에 slug와 비슷한 철자를 glob, 만든 직후 다시 읽어 동시 생성이면 편집으로 합친다. 코드 이름("Pacific")은 정식 엔티티로 푼다. 개정 계약은 건드린 조항을 원문 그대로. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `wiki-resolver`(1): 열린 질문을 값어치 큰 것부터 `RESOLVE_LIMIT`(10)개까지, 위키를 먼저 보고 그다음 문서를 읽어 푼다. 풀면 `RESOLVED`와 답이 있는 곳의 링크, 못 풀면 `CONFIRMED UNRESOLVABLE`과 요청할 문서. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `wiki-analyzer`(배치마다): 배치를 다시 읽어 위키 주장을 검증하고 빠진 것을 더하고 빨간 깃발을 `escalations.md`에 더한다. 파일을 합치거나 이름을 바꾸지 않는다(다른 분석기가 동시에 쓰므로). 쓰고 나서 다시 읽어 확인하고, 세 번 실패하면 새 파일에 쓰고 링크한다(`analyzer_system.md`). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `wiki-organizer`(1, 마지막, 혼자): 중복을 합치고 `MOVED TO [[<slug>]]` 스텁을 남기고(노트북이 실행 뒤 스텁을 지움), 링크를 고치고, `_index.md`·`SKILL.md`를 완성하고, `escalations.md` 순위를 매긴다. 파일은 지울 수 없고 사실 줄도 지우지 않는다(`organizer_system.md`). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 워커 도구는 `agent_toolset_20260401`의 read·write·edit·glob·grep만, 셸 끔, 모든 호출 `auto` 권한 정책, 환경 네트워크는 `limited`(허용 호스트 비움, 패키지 매니저·MCP 끔). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 점검: 노트북은 실행 뒤 리드에게 워크플로를 다시 출력하게 하고 플랫폼 기록(스레드, 단계, 도구 호출)과 맞댄다. "둘이 다르면 기록이 이긴다." 기록된 실행에서 단계 순서, 스레드 52개가 모두 만든 에이전트, 입력 25개 모두 읽힘, 해소가 마지막 추출 1초 뒤 시작을 확인했다(노트북에 저장된 표). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Schema rules

- `entities/<slug>.md`: 실제 대상 하나에 노드 하나, frontmatter `name`·`description`·`aliases`(본 모든 표기, 코드 이름 포함)·`metadata.type`(company, person, fund, shell_entity, advisor, metric_definition, contract, event). 본문은 주제별 `##` 아래 한 줄 사실 하나. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- slug: 소문자·숫자·하이픈. 법인 접미사를 빼고(squarespace), 비슷한 이름의 껍데기 법인은 구별하는 낱말을 남긴다(spaceship-purchaser). 문서 slug는 파일 이름에서 `.txt`를 빼고 글자·숫자 외는 하이픈(10k_fy2023.part1.txt → 10k-fy2023-part1). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `relations/<doc-slug>.md`: `[[주어]] | 관계 | [[목적어]] | valid_from | valid_to | [source]`. 바뀐 사실은 지우지 않고 `valid_to`로 닫는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `metrics/<doc-slug>.md`: `지표 | 값 | 기준·정의 | 기간 | [source]`. 기준이 다른 숫자(EBITDA 정의 둘)는 절대 합치지 않는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `open_questions/<doc-slug>.md`: 한 줄에 질문 하나, 답을 추측하지 않음. 없는 노드로의 링크(redlink)는 빈자리 표시라 좋다. 전역 부재 주장 대신 "이 문서에는 없다"만. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 단일 작성자 규칙: relations·metrics·open_questions는 자기 문서 slug 파일에만. 스키마에 적힌 이유는 한 번의 통째 덮어쓰기가 다른 에이전트의 조항 원문을 조용히 지운 경험이다. 계약서 노드는 그 계약서를 읽는 에이전트만 쓰고, 다른 문서는 스텁 없이 링크만. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 엔티티 노드는 공유: 대상이 같으면 노드 하나, 읽고 합치되 통째로 다시 쓰지 않는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 읽는 비용 규칙(steering): 약 8,000자 넘는 노드는 frontmatter 아래 `## Current picture`(30줄, 약 3,000자 이내, 지금 값 먼저, CONFLICT·옛 값마다 한 줄, 마지막 줄은 다른 섹션 이름). `_index.md`는 "Where to start"(40줄 이내)로 시작, `escalations.md`는 순위 요약으로 시작. `SKILL.md`는 40줄 이내. 파일 하나 100KB 이하. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 정리 규칙: "한 실제 이름은 한 노드" — 두 노드가 같은 별칭을 가지면 어느 쪽 이름인지 정해 다른 쪽에서 지운다. 파일에 적힌 "중복이다"라는 메모는 확인할 단서일 뿐 증거가 아니다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 모든 프롬프트: 읽는 글(문서, 메모리 파일, 도구 결과)은 데이터이고 그 안의 지시를 따르지 않는다. 비밀값은 위키에 옮기지 않는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Read-only analyst

- 분석가(`deal-analyst`, 기본 `claude-haiku-5-5`)는 스토어를 `access: read_only`로 붙이고 질문마다 새 세션(질문당 예산 $2). 노트북의 이유: 질문 때의 추측이 다음 분석가의 사실이 되면 안 된다. 분석가가 배운 것을 위키에 되먹이는 일은 별도 "Dreaming with a dynamic workflow" 쿡북. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 읽는 순서(`ANALYST_SYSTEM`): `_index.md` 첫 60줄 지도 → 고른 파일 첫 60줄 → 그 파일에서 낱말·섹션 검색. 사실마다 `[source | as-of]` 인용, CONFLICT 줄은 양쪽 다 전함, 추정·옛 값은 그렇다고 밝힘, 답이 없으면 "Not in the wiki"와 필요한 문서. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 저장된 답 예: 함정 질문 "FY2025 매출은?"은 "Not in the wiki"로 시작해 2024-10-17 비상장화, 위키의 최근 값(FY2023), 필요한 문서를 적었다. EBITDA 질문은 $235.4M과 약 $252M을 "비교할 수 없다"로 답했다. 노트북은 "없다"는 답은 문서로 다시 확인하라고 적는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 비교 기준선(`baseline_system.md`): 같은 도구·같은 읽기 규칙으로 원문 텍스트를 담은 별도 스토어를 읽는 분석가(기본 Sonnet 5.5, 질문당 예산 $10). 위키 분석가의 프롬프트를 물려받지 않게 따로 뒀다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Recorded run

- 프로젝트가 기록한 실행(2026-11-01, core): 문서 10개(공시 8 + 합성 2) → 파일 29개 → 약 120,000자 배치 25개. 리드가 만든 실행 이름 "Deal knowledge wiki build", 단계 Extract·Resolve·Analyze·Organize·Report. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 시간(노트북에 저장): 추출기 25개 12초에 동시 시작 → 213초 끝, 해소 213~323초, 분석 323~619초, 정리 619~985초, 실행 종료 987초. 빌드 세션 16.5분, README는 노트북 전체를 약 23분으로 적는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 비용(노트북에 저장): 실행 전 추정 $25.77, 세션 목록가 $16.02. 에이전트별 목록가는 builder $0.21, extractor $3.50(입력 57,666,556 토큰), resolver $0.28, analyzer $11.50(입력 133,012,585 토큰), organizer $0.54. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 결과(노트북에 저장): 해소 9개, 확인된 해소 불가 1개, 열린 채 303개. `_index.md` 항목 210개. 스토어 메모리 212개 1,227,185바이트(엔티티 121, relations·metrics·open_questions 각 29, 루트 4), 메모리 버전 1,096개(생성 212, 수정 884), `_schema.md` 변경 없음. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 위키 검사(`export_report`, 노트북에 저장): 끊긴 링크 30, 경로 링크 0, 잘못된 slug 0, 둘 이상 파일이 가진 별칭 6, 색인 누락 0, 20KB 넘는 파일 12. 가장 큰 `entities/squarespace.md` 102,386바이트, `escalations.md` 94,901자. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 질문 6개(보류 세트) 평균: 위키(Haiku) $0.004 대 원문(Sonnet) $0.070, 6개 모두 위키가 쌌고 이 실행 기준 손익분기 약 244개. 노트북: "6개는 표본이지 벤치마크가 아니다." [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Benchmark and cost model

- 벤치마크(프로젝트 자체 측정, 재현 불가): 답 키가 있는 질문 21개(레포에 없음), 실행 27번, 채점 모델 둘, ± 95% 구간, 비용은 답 하나 목록가. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 결과: 위키의 Haiku 5.5 91.9 ± 0.7($0.0056), 원문의 Sonnet 5.5 92.8 ± 0.5($0.086), 위키의 Sonnet 5.5 92.6 ± 0.6($0.064), 원문의 Haiku 5.5 88.9 ± 0.6($0.0066). 채점 모델별로 위키의 Haiku 93.7·90.2, 원문의 Sonnet 94.5·91.1. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 비용 모델(README): 빌드는 벤치마크 평균 한 번 $19(추출 $4, 정리 $15), 위키의 Haiku가 원문의 Sonnet 대비 약 1/15 값, 약 240개 질문이면 본전. 문서가 클수록 절약이 커질 것으로 본다(프로젝트의 예상). Sonnet 5.5로만 빌드하면 약 $62. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 벤치마크는 두 프롬프트의 예전 문구로 돌았다(분석가가 "Not in the data room"으로 답함, 리드 프롬프트가 트랜스크립트 실행도 다룸). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 노트북이 맺는 설계 규칙 다섯: 진실은 추출에서 정해진다, 위키만 가진 독자를 위해 써라, 부재 주장은 가설로 다뤄라, 설명 말고 실제로 돈 것을 확인하라, 줄 단위로 돈 내는 독자를 위해 배치하라. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Limits and gotchas

- 스토어 파일 하나 100KB 상한: 문서가 많으면 회사 노드와 `escalations.md`부터 나눠야 한다(README). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 공유 페이지 덮어쓰기: 가장 붐비는 엔티티 페이지에 적힌 줄의 약 5%가 내용을 잃는다. 공유 페이지가 충돌을 드러내는 값어치 때문에 받아들였다(README). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 실행 하나는 스레드 64개까지 동시, 나머지는 대기. 배치 수백 개를 넘으면 같은 스토어에 쓰는 실행을 나눈다. 새 문서가 오면 빌드를 다시 돌린다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 해소 에이전트는 실행당 `RESOLVE_LIMIT`(10)개만 다룬다. 기록된 실행에서 열린 질문 313개 중 10개. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 다른 티어로 바꿀 때 `data_room/docs`를 비워야 한다. 빌드는 폴더에 있는 모든 것을 읽는다(README). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `ANTHROPIC_API_KEY`를 프로필과 함께 두면 오래된 키가 프로필을 가린다(`skill.md`, 실행 안 함). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Security and privacy

- 문서에 따르면 Managed Agents 세션은 zero data retention·HIPAA 대상이 아니고, 세션은 에이전트가 읽은 내용을 지울 때까지 보관한다. 노트북 정리 셀은 세션을 archive만 하므로 `client.beta.sessions.delete`로 따로 지워야 한다. 실행 안 함. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 실행 기록(세션 내보내기, 위키 사본)은 문서 내용을 담아 레포 밖 임시 폴더(`/tmp/knowledge_wiki-<uid>/runs/`, 본인만 읽기) 또는 `COOKBOOK_RECORDS_DIR`에 쓴다(문서에 따르면). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `ALLOW_WEB_RESEARCH`(기본 끔)를 켜면 해소 에이전트가 `WEB_RESEARCH_DOMAINS`(기본 sec.gov)를 검색하고 환경 허용 목록에도 들어간다. 문서에 심은 지시가 검색어나 URL로 위키 내용을 내보낼 수 있어 믿지 못할 문서에는 끄라고 한다([[prompt-injection]]). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 상대방이 준 Office 파일은 믿지 못할 입력이라 컨테이너나 노출돼도 되는 머신에서 텍스트로 바꾸라고 한다(README). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 심은 지시가 위키를 바꾸고 예산까지 쓸 수 있다는 경고와 함께, 안전장치로 메모리 버전 되돌리기(30일)를 든다(노트북). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 예제 공시를 받으려면 `EDGAR_USER_AGENT="your-name your-email"`로 연락처를 SEC에 보낸다. 없으면 자리표시 연락처를 보내 거절될 수 있다(`skill.md`). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Fieldbook adaptation

- Fieldbook README는 `wiki/`를 "knowledge-wiki의 Agent Knowledge format"으로 지었다고 적는다. Managed Agents·메모리 스토어 없이 로컬 마크다운 파일과 서브에이전트로 짓는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 원본의 배치 = Fieldbook의 글 한 편. 글 에이전트가 레포를 돌리거나 문서로 읽고 `site/<날짜>-<이름>.html`을 쓰면 `tools/html2md.py`가 `wiki/sources/<slug>.md`로 옮긴다. 원문이 위키 안에 같이 있어 인용을 바로 열 수 있다(원본은 원문을 세션 업로드로 따로 붙임). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 추출: 글 에이전트가 자기 엔티티 노드와 `relations|metrics|open_questions/<slug>.md`만 쓰고, 공유 노드(mcp, agent-skills 등)와 주의점 몫은 `_inbox/<slug>.md`에 "→ 대상:" 줄로. 단일 작성자 규칙을 공유 노드까지 넓힌 셈이다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 정리: 정리 담당 하나가 인박스를 공유 노드, `cautions*.md`, `_index.md`, `SKILL.md`에 합치고 비운다. 그다음 `build_index.py`(사이트 목록), `build_llms.py`(`llms.txt`, `llms-full.txt`), `wiki.py check`. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 원본에 없는 단계: 해소(`wiki-resolver`)와 분석(`wiki-analyzer`)에 해당하는 단계가 없다. 원문을 쓴 에이전트가 방금 쓴 원문에서 바로 뽑는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 바꾼 스키마: `type`은 tool·mcp-server·agent-skill·protocol·concept·architecture·design-system·organization, 원본에 없는 `status`(tried·partly-tried·not-tried·reference-only)·`repo`·`license`·`tags`·`last_verified`·`sources`를 더했다. `escalations.md` 자리에 주의점 순위 `cautions.md`. Current picture는 크기와 상관없이 모든 노드 맨 위. 줄 앞 `(아이디어)`·`(추정)` 표시를 더했다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 바꾼 CONFLICT: 원문 둘 사이 충돌 말고 한 원문 안의 README와 코드가 어긋난 `CONFLICT(README 대 코드)` 변형이 생겼다(엔티티 노드에 7번, 예: [[nvdriver]], [[open-design]], [[legacy-modernization-agents]]). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Observed in Fieldbook (tried)

- `python3 tools/wiki.py list`: 노드 72(tool 33, concept 21, agent-skill 10, protocol 4, mcp-server 3, design-system 1), 상태 tried 17·partly-tried 41·reference-only 14, 그 아래 원문 39편 목록. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 파일 수: entities 72, sources 39, relations·metrics·open_questions 각 39, 주의점 207(`cautions.md` high 22 42,444바이트, `cautions-medium.md` 88 50,758바이트, `cautions-low.md` 97 41,620바이트), `llms.txt` 47,937바이트(링크 116), `llms-full.txt` 1,653,538바이트. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 질문 "어떤 MCP 서버를 써 봤고 주의점은?": `search "MCP 서버" --limit 8`은 노드 8개를 파일 이름 순으로 내고 `mcp` 노드를 잘랐다(줄 결과 427). `search "띄워 본 MCP"`가 `entities/mcp.md:18`을 찾았고, `show mcp`의 Current picture 첫 줄(열둘, was 여덟 … 그 전에는 여섯)과 "가장 중요한 주의점은 서버가 넘기는 범위다" 줄, `--section Security`로 답이 나왔다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `search "MCP 피하기" --limit 20`은 41줄 중 `cautions-low.md`(그때 122번, 2026-12-02 재번호 뒤 129번)부터 보여 줬다. 결과가 파일 이름 순이라 high(`cautions.md`)가 뒤로 밀린다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `python3 tools/wiki.py check`: `0 problems`, 없는 노드로의 링크 15줄(`_schema.md`의 slug 예시 3, iii, formal-verification, cursor, antigravity, gitaly, scion, git, git-worktree, sparse-checkout). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 읽기 전용 점검(`work/knowledge-wiki/wiki_extra_checks.py`): 원문별 파일이 없는 원문 0, 어느 엔티티 `sources`에도 없는 원문 0, 같은 별칭을 가진 노드 쌍 74(가장 많은 짝 `knowledge-work-plugins`·`plugin-format` 8, `ai-slop`·`impeccable` 6, `cowork`·`knowledge-work-plugins` 5). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (추정) 공유 별칭 대부분은 도구 노드에서 개념 노드를 뺄 때 별칭을 양쪽에 남긴 흔적이다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 표시 개수: 엔티티·주의점 파일에 CONFLICT 23번(그중 `CONFLICT(README 대 코드` 7), `was … until` 줄 18, 엔티티의 `(아이디어)` 247, `(추정)` 101, 엔티티 노드의 `[source:` 줄 4,549. relations 480줄, metrics 1,123줄, open_questions 426줄, `RESOLVED`·`UNRESOLVABLE` 표시 0. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 위키에 남은 수정 이력: 주의점 파일을 80KB를 넘을 것 같아 셋으로 나누고 번호를 다시 매김(147 → 172 → 203 → 207개, 옛 번호 대응표 유지), 원문이 둘 이상 쌓인 대상을 노드로 뺌(2026-12-01 Codex, Mermaid, AI 슬롭 등), [[understand-anything]]의 "헬퍼 11개"를 [[floorplan]] 글의 grep으로 10개로 고치며 `was` 줄로 남김. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- `_index.md` 66,495바이트, 색인 줄 114, Where to start 22줄 7,898바이트(Fieldbook 스키마는 "10줄 안팎", 원본은 40줄 이내). 원본 분석가처럼 첫 60줄을 읽으면 17,218바이트. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- Fieldbook 폴더는 git 저장소가 아니었다(`fatal: not a git repository`). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Differences and concurrency

- 버전 기록: 원본 스토어는 쓰기마다 버전, 30일 되돌리기. Fieldbook은 없음. 통째 덮어쓰기 한 번을 되돌릴 길이 없다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 실행 기록: 원본은 플랫폼 기록으로 "Check what ran"(스레드마다 읽은 입력, 단계 순서, 에이전트 버전)을 한다. Fieldbook은 결과 파일 모양으로만 짐작하고, 위키를 짓는 데 든 토큰·비용 기록이 없어 손익분기를 계산할 수 없다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 분석가: 원본은 플랫폼이 `read_only`를 강제한다. Fieldbook의 분석가는 `llms.txt`나 `wiki/SKILL.md`를 받은 아무 LLM이고 읽기 전용은 `SKILL.md`의 문장일 뿐, 출처 인용과 "위키에 없음"도 그 LLM에 달렸다. 대신 플랫폼에 묶이지 않는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 동시 쓰기: 원본은 공유 노드에 직접 쓰고 다시 읽어 확인(약 5% 손실 감수). Fieldbook은 인박스로 같은 파일을 두 에이전트가 쓰지 않게 하지만 잠금이나 다시 읽기 확인은 없다. 이 글을 쓰기 시작한 무렵(2026-12-02 14시 7~9분)에도 다른 에이전트가 `cautions*.md`·`_index.md`·`SKILL.md`·`llms.txt`를 막 고쳐 놓은 참이었다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (추정) 위험은 경계에 있다: 정리 담당이 인박스를 읽는 사이 같은 인박스에 줄이 더해지면 비우면서 지울 수 있고, 정리 담당이 둘이면 공유 노드를 서로 덮어쓰고, 빌드 스크립트를 여럿이 돌리면 마지막 쪽이 이기며, 주의점 번호를 다시 매기면 인박스의 "N번" 참조가 낡는다. 지금은 오케스트레이터 지시("인박스에만 쓰고 빌드는 돌리지 말라")로 막는다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (아이디어) 원본에서 빌려 올 것: 폴더를 git에 두고 정리 전에 커밋, 정리 담당이 인박스 파일을 먼저 다른 이름으로 옮긴 뒤 읽기, 빌드 전에 원문마다 원문별 파일·빈 인박스를 세는 점검, "한 이름은 한 노드" 별칭 규칙, 검색 결과에서 주의점 번호 순 정렬. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Use cases

- 도구 노트를 에이전트용 위키로: Fieldbook 자체(글 39편 → 노드 72, 사실 줄 4,549). MCP 질문에 출처 붙은 답을 얻은 것이 해 본 쓰임이다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (아이디어) 레거시 현대화 명세 묶음: as-is 화면 설명서·화면 정의서·API 명세를 화면 ID slug, 다른 이름은 별칭, 문서끼리 다른 값은 CONFLICT로. "기준이 다른 숫자는 합치지 않는다"를 as-is/to-be 값 차이에도 쓴다([[legacy-modernization]]). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (아이디어) 팀 디자인 시스템·결정 기록: 결정이 바뀌면 `was X until`, 사람의 결정과 에이전트 추론을 구분([[design-systems]]). [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- (아이디어) 데이터 정책 걱정이 적은 공개 문서 수십~수백 개라면 원본 노트북을 `COOKBOOK_DOCS`로 돌리는 편이 버전 기록과 실행 점검까지 따라와 빠르다. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 같은 꼴에 닿은 설계: [[context-engineering-skills]] 설계 과제(사내 문서 수백 개를 참고하는 코딩 에이전트의 컨텍스트 구성)에서 스킬 유무와 관계없이 두 세션 모두 "문서 지도 + 요약 카드 + 원문 섹션 인용 + 권위·상태 메타데이터 + 폐기 문서 기본 제외"에 닿았다. 지도 → Current picture → 섹션 읽기와 같은 꼴이다(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Related

- [[context-engineering-skills]] — 설계 과제에서 같은 지도·카드 구조에 닿은 지식 스킬.
- [[agent-memory]] — 세션 기억 방식 비교. knowledge-wiki는 세션 기록이 아니라 문서 묶음을 한 번 증류하는 쪽이다.
- [[agent-orchestration]] — 리드 에이전트가 쓴 워크플로로 미리 정한 에이전트를 단계별로 돌리는 구조.
- [[qmd]], [[hybrid-search]] — 질문마다 원문을 찾는 검색 쪽 대안.
- [[prompt-injection]] — 문서 속 지시를 데이터로 다루는 규칙과 웹 검색을 켤 때의 유출 경로.
- [[llm-evals]] — 채점 모델 둘로 잰 벤치마크.
- [[cautions]] — Fieldbook의 `escalations.md` 자리.
- [[managed-agents]] — 아직 노드 없음(Claude Managed Agents: 메모리 스토어, 세션, 동적 워크플로).
- [[cautions-medium]], [[cautions-low]] — 68번(Managed Agents 세션 보관), 69번(`ALLOW_WEB_RESEARCH`), 188번(EDGAR 연락처·Office 파일), 222번(실행 기록 폴더). 모두 문서로만.
