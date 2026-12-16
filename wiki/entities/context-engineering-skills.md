---
name: context-engineering-skills
description: Agent-Skills-for-Context-Engineering(muratcankoylan). 코딩 절차가 아니라 에이전트 설계 지식(컨텍스트 저하·압축·최적화, 메모리, 멀티 에이전트, 도구 설계, 평가, 하네스)을 스킬 20개로 묶은 MIT 레포와 근거 관리용 researcher/ 체계. 이 스킬이 에이전트의 설계 답을 바꾸는지(설계 과제 A/B), 스킬 속 수치가 원문과 맞는지, skills CLI 설치 함정, 위키의 컨텍스트 노드와의 차이를 볼 때 읽는다.
aliases: ["Agent-Skills-for-Context-Engineering", "muratcankoylan/Agent-Skills-for-Context-Engineering", "Agent Skills for Context Engineering", "context-engineering-marketplace", "context-engineering@context-engineering-marketplace", "context-engineering-collection", "컨텍스트 엔지니어링 스킬", "컨텍스트 엔지니어링", "context engineering skills", "Muratcan Koylan", "context-fundamentals", "context-degradation", "context-optimization", "multi-agent-patterns", "memory-systems", "filesystem-context", "tool-design", "compaction-control-profiling", "self-managed-context", "long-horizon-prompting", "instruction-surface-security", "researcher/claims/index.jsonl", "claim provenance"]
metadata:
  type: agent-skill
  repo: muratcankoylan/Agent-Skills-for-Context-Engineering
  homepage: none
  license: MIT
  tags: [AI, 에이전트 스킬, 에이전트 메모리, LLM 평가]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-context-engineering-skills, 2026-12-04-skills-cli]
  goals: [context-cost, llm-app]
  use_when: "에이전트·RAG·코딩 보조 에이전트의 컨텍스트 구성과 평가 계획을 짤 때 빠진 항목(구성 요소 제거 실험, 저하 실험, 판정 모델 운영, 재조회율, 지시 파일과 메모리 분리)을 채우는 점검표로. 필요한 스킬 몇 개만 프로젝트 .claude/skills/에 복사해서."
  avoid_when: "스킬 속 수치를 원문 확인 없이 문서·발표에 옮겨야 할 때(확인한 7개 중 4개가 원문과 달랐음). FE 코딩 절차를 바꾸려는 목적. 토큰을 아껴야 하는 짧은 질문(설계 과제에서 세션 토큰 1.58배, 1회)."
  install_risk: low
  cost: "skills CLI 설치 2초·1.1MB(20개), 시작 컨텍스트의 설명 줄 1,650 o200k, SKILL.md 합계 73,153 o200k, 설계 과제 하위 세션 토큰 91,864 → 145,137(1.58배, 1회)"
  evidence: one-run
---

## Current picture

- 무엇인가: 에이전트 설계 지식을 스킬 20개(기초 3, 구조 6, 운영 9, 개발 방법 1, 인지 구조 1)로 묶은 MIT 레포. 커밋 9f062ca(2026-11-26, v2.6.0), 별 18,483, 클론 20MB. 플러그인에는 스킬만 있고 훅·명령·MCP·텔레메트리가 없다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 크기: SKILL.md 63~409줄, 합계 73,153 o200k, 시작할 때 보이는 설명 줄 20개 합계 1,650 o200k, 딸린 파일 포함 209,966 o200k. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설치 함정: skills CLI 1.9.1 기본 `--list`는 루트 `SKILL.md`(context-engineering-collection) 1개만 찾는다. `--full-depth`를 주면 26개(20 + 루트 + skill-template + 예제 스킬 4개)가 나와 이름으로 골라야 한다. 20개 설치 2초, `.claude/skills` 1.1MB. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설계 과제 A/B(같은 모델 하위 세션 흉내, 1회): "사내 문서 수백 개를 참고하는 코딩 에이전트의 컨텍스트 구성" 과제에서 스킬 쪽은 SKILL.md 8개를 읽었고, 뼈대(계층·트리거·메타데이터·기준선 비교)는 스킬 없는 쪽과 거의 같았다. 미리 정한 기준 채점은 분석자 10 대 11, 눈가림 채점 8 대 11(스킬 쪽 높음). 세션 토큰 91,864 → 145,137(1.58배). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 스킬이 더한 것은 평가·운영 항목이었다: 구성 요소 7개 제거 실험, 30/50/70/85% 저하 실험, 다른 계열 판정 모델, 운영 경보 0.85/0.70, 재조회율, 압축 프로브, 메모리와 지시 파일 분리. 대부분 `evaluation`·`context-compression`·`context-degradation` 문장으로 거슬러 올라간다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 수치 확인: 스킬 수치·주장 7개를 원문과 맞춰 보니 맞음 3(RULER, Factory 압축 숫자, arXiv 2611.34147 압축 행동), 원문과 다름 4(lost-in-middle "10-40%", 방해 문서 "step function", LangGraph 감독형 "50% worse", 멀티 에이전트 "15x baseline"). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: 에이전트가 스킬의 표현을 출처처럼 옮긴다. 원문에 없는 "step function"이 스킬 쪽 설계안에 "관련 없는 문서 하나만 섞여도 성능이 계단식으로 떨어지고 … (`context-degradation`)"로 들어갔다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 스크립트 12개는 표준 라이브러리 개념 데모다(numpy 하나). 8개 바로 실행, 2개는 데모가 예외로 끝남, 평가 스크립트의 판정 호출은 stub. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Claim check, Limits and gotchas, Security and privacy, Compared with wiki nodes, Use cases, Related.

## Verdict

- (판정) 설계 점검표로는 효과가 있었다: 같은 설계 과제에서 스킬 쪽 설계안이 측정 방법 기준에서 두 채점 모두 3점(스킬 없음 2점)을 받았고, 그 차이는 스킬 문장에서 옮겨진 제거 실험·저하 실험·판정 모델 운영에서 나왔다(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (판정) 설계의 큰 방향은 바꾸지 않았다: 스킬 없는 세션도 L0/L1/L2 계층, 경로·키워드 카드 트리거, 권위·상태 메타데이터, "문서 없음/몰아넣기/검색만/제안" 기준선 비교를 냈다. 저장소에 묶인 평가 과제 13개는 스킬 없는 쪽에만 있었다(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (판정) 숫자는 원문 확인 뒤에 쓴다: 확인한 7개 중 4개가 원문과 달랐고 모두 초기 기본 스킬(근거가 `docs/` 사본이나 AI 리서치 정리)이었다. 최근 스킬(`compaction-control-profiling`)은 arXiv 원문과 숫자가 맞았다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (판정) install_risk low: 스킬 복사로 끝나고 스크립트에 네트워크가 없다. 유지보수용 `researcher/orchestration/launchd/install.sh`는 실행하면 `~/Library/LaunchAgents`에 작업 셋을 등록하고 10분마다 외부 출처를 받는다(코드 기준, 실행 안 함, [[cautions-low-2]] 416번). 스킬 속 수치는 417번, `docs/`의 외부 글 사본은 418번. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (판정) 비용: 20개를 다 넣으면 설명 줄 1,650토큰이 늘 들어가고 설계 과제에서 세션 토큰이 1.58배였다(1회). 이번에 실제로 읽힌 `context-compression`, `context-optimization`, `filesystem-context`, `memory-systems`, `evaluation` 정도만 복사하는 편이 가볍다(아이디어). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (판정) 같은 목표의 다른 노드와 비교: 이 레포는 지식 스킬이고 실측 도구가 아니다. 문서 증류·읽기 순서는 [[knowledge-wiki]], 도구 결과 압축 실측은 [[headroom]]·[[caveman]]([[context-compression]]), 세션 기억 도구는 [[agentmemory]]([[agent-memory]])를 본다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## What it is

- 폴더: `skills/`(20), `examples/`(7: digital-brain-skill, x-to-book-system, llm-as-judge-skills, book-sft-pipeline, interleaved-thinking, long-horizon-prompt-lab, instruction-surface-smoke-test), `researcher/`(주장·메커니즘 원장, 라우터 벤치마크, 연구 루프), `docs/`(외부 블로그 사본, AI 리서치 정리), `template/`, 루트 `SKILL.md`. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 매니페스트: `.claude-plugin/marketplace.json`(플러그인 `context-engineering`, `"source": "./"`, `"strict": false`, 스킬 20개 목록), `.plugin/plugin.json`(Open Plugins, `"skills": "./skills/"`), 둘 다 v2.6.0. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `context-fundamentals`: "Treat context as a finite attention budget, not a storage bin", 중요한 제약은 앞·끝, progressive disclosure, 압축 트리거 70~80%. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `context-degradation`: lost-in-middle, poisoning, distraction, confusion, clash, "at 70% of known onset"에서 압축. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `context-compression`: tokens-per-task, anchored iterative summarization, artifact trail을 요약기 밖에서 기록, 재조회 빈도를 품질 신호로, 프로브 평가. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `memory-systems`: Mem0·Zep/Graphiti·Letta·Cognee·LangMem·파일 시스템 비교, "Default to the simplest layer that meets retrieval needs". 벤치마크 숫자는 "Published high score" 같은 말로 바뀌어 있다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `multi-agent-patterns`: "sub-agents exist primarily to isolate context rather than to simulate organizational roles", 감독형·스웜·계층형. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `evaluation`: 결정적 검사, 층별 세트, "Use a different model family …", 경보 "warning (0.85 pass rate) and critical (0.70 pass rate)". [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 근거 관리: `researcher/claims/index.jsonl` 주장 56개(primary 39, secondary 16, derived 1), 스킬 본문에 `(claim-…)` ID. secondary 다수는 `docs/` 파일을 가리킨다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## How to run

- 목록: `npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --list`(1개) / `--list --full-depth`(26개), 가짜 HOME과 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설치: `npx -y skills@1.9.1 add muratcankoylan/Agent-Skills-for-Context-Engineering --full-depth --agent claude-code --skill <20개 이름> -y`. 요약 표는 `./.agents/skills/…`로 보이지만 실제로는 `.claude/skills`에만 생겼다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 가벼운 설치(아이디어): 필요한 스킬 폴더만 `cp -R skills/<name> .claude/skills/`. README도 복사 설치를 안내하고 `SKILL.md`만 평평하게 복사하지 말라고 한다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 레포 검사: `validate_repo.py --strict` → "Validation passed: 0 errors, 0 warnings, 20 skills", `skill_health.py --strict --no-history` → 20개 ok(0.800~1.000). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 플러그인 설치(`/plugin marketplace add`, `/plugin install context-engineering@context-engineering-marketplace`)는 에이전트 설정을 바꿔 실행하지 않았다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Observed results

- 스크립트 12개: exit 0이 8개, `memory_store.py`는 numpy 필요(`uv run --with numpy`로 성공), `pipeline_template.py`는 단계 인자 필요, `sandbox_manager.py`는 `AttributeError: 'NoneType' object has no attribute 'current_user'`, `description_generator.py`는 `KeyError: '\n  "error"'`. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `compression_evaluator.py`는 "The LLM judge calls are stubbed for demonstration"이고 데모 출력은 "Strongest dimension: artifact_trail"이다(스킬 본문은 가장 약한 차원이라고 가르침). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설계 과제 A(스킬 없음): 408.8초, 도구 호출 5, 91,864토큰, 436줄 8,645 o200k. B(스킬 20개 목록): 399.1초, 19, 145,137토큰, 570줄 11,617 o200k. 눈가림 채점 세션 250.1초, 7회, 110,569토큰. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- B가 전체를 읽은 스킬: `context-optimization`, `filesystem-context`, `memory-systems`, `context-compression`, `evaluation`, `context-degradation`, `context-fundamentals`, `instruction-surface-security`(합계 약 24,500 o200k). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 채점(구체성/트레이드오프/측정/주장): 분석자 A 3/2/2/3=10, B 3/3/3/2=11. 눈가림 A 3/2/2/1=8, B 3/2/3/3=11. 갈린 곳은 A의 저장소 크기 표현("소스 7개 파일, 약 5.7KB", 실제 src 6개 4,881바이트)과 B의 "계단식" 문장. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 눈가림 채점이 찾은 실수: B는 출처 우선순위(코드 > 규범)와 뒤의 규칙(규범 > 코드)이 어긋나고, hex 금지 린트를 "위반 0" 합격 기준에 걸어 기존 `styles.css` 때문에 모든 과제가 실패한다. A는 오타 없는 h1을 고치는 과제, 거의 모든 요청에 걸리는 키워드 `"원"`. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- A 하위 세션은 프로젝트 밖 홈 폴더 목록 명령(`ls -a ~ >/dev/null`)을 한 번 실행하고 답장에서 스스로 밝혔다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Claim check

- "middle-positioned information suffers 10-40% reduced recall accuracy": 원문(Lost in the Middle)은 GPT-3.5-Turbo "can drop by more than 20%", 문서 20개에서 75.8% → 53.8% → 63.2%, Claude-1.3은 59.9% → 55.9%(최저) → 60.1%. 10~40% 범위는 없고 `docs/claude_research.md`에서 들어왔다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- RULER "only half … at 32K"(17개 모델): 맞음. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 방해 문서 "step function": Chroma Context Rot(2025-07-14)은 "Even a single distractor reduces performance", "adding four distractors compounds this degradation further"이고 step function 표현은 없다. 레포 주장 목록·`docs/`에도 없다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 감독형 "approximately 50% worse": LangChain(2025-06-10)은 개선이 "a nearly 50% increase in performance". 방향이 바뀌었다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- "Multi-agent runs cost approximately 15x baseline": Anthropic(2025-06-13)의 15×는 채팅 대비, 에이전트는 채팅 대비 약 4×. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 압축 표 3.70/3.44/3.35, 98.6/98.7/99.3%: Factory(2025-12-16) 숫자와 같다. 회사 이름이 방식 이름으로 바뀌었고 Factory 자체 평가라는 점이 빠졌다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `compaction-control-profiling`의 3.7×/2.1×/1.8×/1.5×, 19/7/3/14%: arXiv 2611.34147(2026-11-25)과 같다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Limits and gotchas

- 설계 과제·채점 모두 1회이고, 판정 세션도 같은 모델이다. 실제 Claude Code 런타임이 아니라 하위 세션 흉내다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 같은 스킬 안에서 표는 누그러뜨리고 Gotcha에는 옛 숫자가 남은 곳이 있다(`multi-agent-patterns`의 "Much higher than baseline" 표와 "15x baseline" Gotcha). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 코드 모드(도구 결과를 샌드박스에 두기)는 다루지 않는다. SKILL.md 20개에서 "code mode"·"programmatic tool"을 찾지 못했다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 설명 줄이 긴 스킬이 있다(`compaction-control-profiling` 179 o200k, `long-horizon-prompting` 155). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Security and privacy

- 스킬 스크립트는 네트워크·하위 프로세스 호출이 없다. 바깥 통신은 유지보수용 `researcher/`에만 있다(`loop_step.py --allow-fetch`, `skill_health.py --check-urls`는 기본 꺼짐). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `researcher/orchestration/launchd/install.sh`는 `~/Library/LaunchAgents`에 plist 셋을 쓰고 `launchctl bootstrap`한다. loop-step은 `StartInterval` 600초로 `loop_step.py --allow-fetch`를 돈다. README는 유료 LLM 호출·밖으로 쓰기는 없다고 한다(실행 안 함). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- `docs/`에 LangChain·Anthropic·Manus·Vercel 블로그 전문 사본과 Netflix 영상 전사가 있다. 레포 MIT 라이선스가 이 외부 글까지 덮는다고 보기 어렵다(추정). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Compared with wiki nodes

- [[knowledge-wiki]]: "색인을 두고 사본은 두지 않기", "가장 단순한 층부터"가 같은 방향이다. 두 설계안도 "문서 지도 + 카드 + 원문 인용"에 닿았다. `claims/index.jsonl`은 Fieldbook `[source | as-of]`와 비슷하지만 근거가 사본 문서를 가리킬 수 있다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- [[code-mode]]: 다루지 않는다. 마스킹·파일 오프로딩·도구 수 줄이기까지만 있다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- [[agent-memory]]: `memory-systems`는 프레임워크를 문서로 비교하고 실측은 없다. [[agentmemory]] 글의 결론과 부딪히지 않는다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- [[context-compression]]: "tokens-per-task", "재조회 빈도", "artifact trail 따로 기록"은 [[headroom]]에서 잰 조용한 정보 손실과 되찾기 비용을 겨냥한 지침이다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- [[agent-orchestration]]: 하위 에이전트를 조직 역할이 아니라 컨텍스트 분리 수단으로 보라는 관점은 조직도로 묶는 [[paperclip]]과 반대다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Use cases

- 에이전트·RAG 컨텍스트 설계 검토의 점검표(해 봄, 설계 과제 1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (아이디어) 실제로 읽힌 스킬 5개 정도만 프로젝트에 복사해 설명 줄 비용을 줄인다. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (아이디어) 사내 문서를 "문서 지도 + 요약 카드 + 원문 섹션 인용 + 권위·상태 메타데이터"로 정리하고, 레거시 화면 정의서를 화면 단위 카드로 만든다(A 설계안의 제안). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- (아이디어) 숫자가 많은 사내 스킬에 주장 ID + `claims/index.jsonl`식 출처·근거 강도·검토일을 붙인다. secondary 근거를 원문으로 다시 확인하는 단계까지. [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Related

[[agent-skills]] · [[claude-code]] · [[knowledge-wiki]] · [[code-mode]] · [[agent-memory]] · [[context-compression]] · [[agent-orchestration]] · [[headroom]] · [[caveman]] · [[agentmemory]] · [[paperclip]] · [[llm-evals]] · [[karpathy-skills]] · [[icm-architect]]
