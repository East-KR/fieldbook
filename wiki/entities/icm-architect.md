---
name: icm-architect
description: icm-architect(RinDig). ICM(Interpretable Context Methodology, 폴더 구조가 곧 에이전트 설계) 작업 공간을 짓고(Build) 기존 폴더를 정리하는(Restructure) 에이전트 스킬. 번호 폴더·CONTEXT.md 계약·check 파일·walk test, 스크립트 4개(links/index/viz/quotes), Haiku A/B(스킬 있음·없음) 결과, 바탕 논문 arXiv:2603.16021이 잰 것과 주장한 것을 찾을 때 읽는다.
aliases: ["icm-architect", "RinDig/icm-architect", "ICM", "Interpretable Context Methodology", "Model Workspace Protocol", "MWP", "Interpretable-Context-Methodology", "폴더 구조 에이전트 설계", "Folder Structure as Agent Architecture"]
metadata:
  type: agent-skill
  repo: RinDig/icm-architect
  homepage: none
  license: MIT
  tags: [AI, 에이전트 스킬, 워크플로, 멀티에이전트, 토큰]
  status: tried
  last_verified: 2026-12-16
  sources: [2026-12-16-icm-architect]
  goals: [agent-ops, dev-workflow, context-cost]
  use_when: "순서가 있고 단계마다 사람이 확인하는 반복 업무(뉴스레터·주간 리포트 등)를 번호 폴더·단계 계약·check 파일로 에이전트에 넘길 때. 어지러운 문서 폴더를 옮기기 전에 역할 분류표·참조 목록·대소문자 충돌을 먼저 받고 싶을 때(Restructure 첫 턴). 프로젝트 .claude/skills/에만 넣어서."
  avoid_when: "에이전트끼리 실시간 협업, 많은 사용자가 동시에 쓰는 파이프라인, AI 판단에 따른 자동 분기(스킬·논문이 스스로 한계로 적음). 한국어 원문으로 인용 검증(quotes.py)이나 한국어 제목 계약 검사(links.py)를 맡길 때. Haiku에 질문 단계(Build 1단계)를 기대할 때."
  install_risk: low
  cost: "Haiku Build 1턴 $0.016~0.028·19~37턴·88~137초, Restructure 2턴 $0.033~0.051, walk test 1회 $0.002~0.006, Sonnet Build 3턴 $0.835·Restructure 2턴 $0.560 (Claude Code total_cost_usd, 각 1~2회)"
  evidence: one-run
---

## Current picture

- 무엇인가: 번호 폴더가 순서, 폴더 계층이 컨텍스트 범위, 마크다운 파일이 상태를 맡는 ICM 방법론을 Agent Skills 형식으로 묶은 MIT 스킬. 커밋 8bc2f56(2026-10-23), 파일 합계 103,742바이트(`SKILL.md` 13,319, references 4, templates 15, scripts 4). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 핵심 규칙: 세 기본 요소(sequence, shelf, catalog), 다섯 형태(Pipeline, Record library, Knowledge bundle, Context map, System map), 열 가지 규칙(루트 `AGENTS.md` 60줄 안쪽, 작업 폴더마다 `CONTEXT.md` 계약, 단계마다 `check.md` 첫 줄 `pass`/`fail: <why>`, 단계당 약 8,000토큰 등), 마지막은 walk test. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 직접 써 본 결과(Haiku 5.5, 각 1~2회): Restructure에서 스킬 쪽 3번(Haiku 2, Sonnet 1)은 모두 승인 전 이동·삭제 0개, `context.md`/`CONTEXT.md` 대소문자 충돌 지적, 바깥 참조 질문. 스킬 없는 쪽 2번은 묻지 않고 파일 7개를 옮김. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Build A/B: 스킬 쪽은 단계 계약 7·9개, 스킬 없는 쪽은 0개(절차를 45·76줄 `CLAUDE.md`에 몰음). 비용은 넷 다 $0.016~0.028로 비슷. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- walk test 12회 중 11회 정답. 작은 폴더(28개 파일)는 구조 없이도 통과했다(정리 전 파일 12개 읽음, 정리 뒤 2~8개). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 가장 중요한 주의점: Haiku는 Build 질문 단계를 건너뛰고 값을 지어 넣었고, Restructure 첫 턴에 추적되지 않는 폴더를 "git에 있다"·"작업 트리가 깨끗하다"고 잘못 말했다. `quotes.py`는 한글을 지운 뒤 비교해 지어낸 한국어 인용을 통과시킨다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 논문(arXiv:2603.16021)은 통제 비교가 없다고 스스로 밝힌다(4.6절). 단계당 토큰 수치는 예시값, U자 편집 패턴은 33명 중 30명의 자기 보고다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How to run, Observed results, Paper check, Project signals, Limits and gotchas, Security and privacy, Compared with wiki nodes, Use cases, Related.

## Verdict

- (판정) Restructure의 절차적 안전장치가 작은 모델에서도 지켜졌다: 승인 전 이동 0개(스킬 3번) 대 7개(스킬 없음 2번), 대소문자 충돌 지적 3/3, 승인 뒤 `cp`→확인→`rm` 순서와 `_archive/`로 링크 0개 깨짐·하드코딩 경로 통과(각 1회). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (판정) 큰 구조는 스킬 없이도 비슷했다: 스킬 없는 Haiku도 규칙·템플릿·회차 폴더·검사 스크립트를 갖췄고 walk test도 대부분 통과했다. 스킬이 더한 것은 단계 계약(Inputs·Do NOT load·Check), 승인 멈춤, 대소문자 충돌 같은 절차였다(1회씩). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (판정) 모델 차이: Build 질문 단계는 Sonnet만 지켰다(질문 4개와 기본값, $0.0718). Haiku는 묻지 않고 `setup/questionnaire.md`에 빈칸을 남겼다. 같은 일에 Sonnet 비용은 약 10배(1회). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (판정) install_risk low: 마크다운과 표준 라이브러리 스크립트뿐이고 네트워크·subprocess가 없다. `viz.html`을 열 때만 jsDelivr에서 cytoscape 3.28.1·marked 12.0.0을 받는다. 원본 삭제를 동반하는 Restructure는 [[cautions-medium-2]] 534번, 한국어 인용은 [[cautions-low-3]] 535번, CDN·README 전역 설치 안내는 536번, 실험대의 git 읽기 통과는 537번. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (판정) "에이전트 하나로 멀티 에이전트를 대신한다"는 "순차 작업을 프레임워크 코드 없이 파일로 잇는다"로 읽는다: 논문의 작업 공간은 Opus 4.6이 Agent Teams로 Sonnet 4.6 하위 에이전트들에 일을 나눴고, 병렬·실시간 협업·동시 사용자는 이번에 시험하지 않았다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (판정) 같은 목표의 다른 노드와 비교: 지식으로 컨텍스트 설계를 가르치는 스킬은 [[context-engineering-skills]](평가 항목을 더함), 문서를 LLM용 위키로 증류하는 방식은 [[knowledge-wiki]], 입구 파일 관례는 [[agents-md]]. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## What it is

- 저장소: `SKILL.md`, `references/core.md`(5,449B)·`forms.md`(9,127B)·`system-map.md`(7,556B)·`bundle-from-sources.md`(11,393B), `assets/templates/` 15개(`entry.md`, `CONTEXT.md`, `stage-CONTEXT.md`, `questionnaire.md`, context map·system map·bundle용), `scripts/` 4개. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 다섯 층 컨텍스트: L0 `AGENTS.md`(300~800토큰), L1 루트 `CONTEXT.md`(200~500), L2 단계 `CONTEXT.md`(200~500), L3 공장(factory, 500~2k), L4 제품(product, 그때그때). 목표치이고 측정값이 아니다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 단계 계약: Inputs(working/reference로 나눈 정확한 백틱 경로), Process, Outputs, Check. Claude Code 같은 다른 이름을 읽는 도구에는 `@AGENTS.md` 한 줄짜리 `CLAUDE.md`를 둔다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Build 모드: 업무를 묻고(반복 단위, 멈춤 지점, 매번 같은 것과 새것) 형태를 골라 작업 공간을 짓는다. Restructure 모드 7단계: 목록 → 숨은 형태 찾기 → 다섯 역할(catalog, contract, factory, product, dead) 분류 → 참조 찾기 → 이동안 제안·승인 → 복사·확인·삭제(대소문자 접기 검사) → walk test. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 스크립트: `links.py`(md 링크와 제목이 정확히 "Inputs"인 칸의 백틱 경로 검사, `--graph`로 JSONL), `index.py`(폴더마다 `_index.md` 생성), `viz.py`(그래프 HTML), `quotes.py`(인용이 `sources/raw/` 원문에 그대로 있는지, keep-out 금지어). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Guardrails의 한계 문장: "Real-time multi-agent collaboration, high-concurrency multi-user serving, and automated mid-pipeline branching genuinely need framework code." [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## How to run

- 설치(이번 방식): 전역에 깔지 않고 실험 폴더마다 `rsync -a --exclude .git icm-architect/ <폴더>/.claude/skills/icm-architect/`. README 설치 표는 `~/.claude/skills/` 같은 전역 경로를 먼저 안내한다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 실행: Claude Code 2.1.348 `claude -p --model claude-haiku-5-5 --setting-sources project --strict-mcp-config --permission-mode acceptEdits --permission-prompts none --tools Read,Write,Edit,Glob,Grep,Bash,Skill,TodoWrite --allowedTools … 'Bash(python3 -I _tools/*)' --disallowedTools 'Bash(git *)' WebFetch WebSearch`. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `--setting-sources project`로 사용자 스킬·훅·플러그인이 빠지고 프로젝트 스킬과 기본 스킬만 보였다. acceptEdits는 폴더 안 `mkdir -p`, 플래그 없는 `cp`, `rm`을 자동 허용하고 `mv`, `cp -R`, 폴더 밖 `touch /tmp/…`, 변수·`cd`가 섞인 복합 명령은 막았다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- walk test: 결과 폴더를 `.claude/` 없이 복사해 `--disable-slash-commands`, 읽기 전용 도구(Read, Glob, Grep, Bash의 ls·cat·grep 등)로 새 Haiku 세션에 "무엇을 하는 곳인가, 어디까지 왔나, 다음 할 일과 먼저 읽을 파일"을 묻는다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 스크립트: `python3 -I scripts/links.py <폴더> [--graph out.jsonl]`, `python3 -I scripts/viz.py a.jsonl [b.jsonl …] -o out.html`, `python3 -I scripts/index.py <폴더…>`, `python3 -I scripts/quotes.py <작업 공간>`. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Observed results

- Build 대화형: "매주 기술 뉴스레터, 모으고·고르고·요약·초안·검수·발송" 한 문장에 Haiku는 묻지 않고 6단계를 지었다(28턴, 73초, $0.0177). 말하지 않은 "3~5건"을 넣었고 복합 셸 명령 1개가 막힌 뒤 허용된 `python3 -I _tools/links.py`도 시도하지 않고 "셸 권한이 되면 실행해야 한다"고 보고했다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Build 대화형 Sonnet: 같은 문장에 질문 4개(독자·분량, 수집·선별 기준, 확인 지점, 발송)와 기본값을 내고 멈췄다(5턴, $0.0718). 답을 받은 뒤 `_tools/issue.py`(new/status/summaries/count/check/final)와 테스트 파일을 만들었는데, `check`는 링크 생존 확인에 urllib로 실제 웹 요청을 보낸다(실험 중 실행 안 함). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Build A/B(Haiku, 같은 프롬프트에서 첫 줄의 스킬 언급만 다름): A1 계약 7(6개 완전)·`AGENTS.md` 37줄, A2 계약 9(6)·29줄·`_templates/issue` 9파일·`index.py`·`links.py` 그대로 복사, B1·B2 계약 0·`CLAUDE.md` 45·76줄 + README 38·52줄. 스킬의 템플릿 파일을 그대로 복사한 실행은 없었다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 원본 `links.py` 결과: A1 20개 중 3개 깨짐, A2 21개 중 0개, B1 17개 중 17개(모두 `[제목](URL)` 같은 자리표시자), B2 링크 0개, Sonnet 10개 중 0개. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Restructure 재료: 28개 파일 가짜 팟캐스트 폴더(옛 말투 가이드 사본, 대본 v1·v2·final·final-REAL, "(1)" 사본, 낡은 TODO, 빈 Untitled, 회의록 3, 하드코딩 경로 5개인 `tools/make_feed.py`, 상대 링크, 루트 소문자 `context.md`). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Restructure 승인 뒤: A1·A2는 회차별 Record library(`episodes/ep12`, `ep13` + `CONTEXT.md`, `_shared/`, `_archive/`), Sonnet은 `stages/01_research`~`04_publish` Pipeline. 셋 다 쇼 배경을 `_shared/show-bible.md`로 먼저 옮긴 뒤 루트 `CONTEXT.md`를 만들었다. A1은 `_tools/parity.py`로 19쌍 바이트 일치를 확인했다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Restructure 스킬 없음: B1·B2 모두 첫 턴에 7개를 `old/`로 옮기고 `Untitled.md`를 지웠다. `ep12-script-final-REAL.md`는 `make_feed.py`가 쓰는 이름이라 그대로 뒀다. B1은 두 번째 턴의 "제안대로 진행"을 승낙으로 읽고 `drafts/ep13-script.md`(`[확인 필요]` 11곳)를 썼다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- walk test: 정리 전 폴더 정답(도구 14번, 파일 12개). Restructure A1 4/2, A2 6/8, Sonnet 6/5, B1 6/3(스스로 쓴 대본을 상태로 읽음), B2 3/2. Build 대화형 9/6, A1 3/7, A2 9/5, B1 오답 3/6(상태 파일에 선정을 "확인 대기"로 적음), B2 7/7, Sonnet 7/4. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `viz.py`: Build A2는 18 노드 0 간선(입력이 백틱 경로라 링크가 없음), Sonnet 정리본 18 노드 6 간선, 세 정리본 합쳐 50 노드 18 간선. 프런트매터 `type:`이 없어 모두 untyped. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `index.py`: Build A2 사본에서 stages 6, issues 1(description과 status 붙음), _shared 4. A1은 상태가 바뀐 뒤 아무도 다시 돌리지 않아 `issues/_index.md`가 낡았고 walk test가 그것을 짚었다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `quotes.py`: 공개된 RTK 글 문단을 원문으로 7줄 시험. 지어낸 영어 인용("not found in the source"), 부정어 aren't를 잘라 낸 인용("a cut drops a negation"), "eslint 99"는 잡았다. 지어낸 순한국어 문장과 뜻이 뒤집힌 "Playwright는 …" 문장은 통과했다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Paper check

- 논문: Jake Van Clief, David McDermott, "Interpretable Context Methodology: Folder Structure as Agent Architecture", arXiv:2603.16021 v1 2026-03-17·v2 03-18, cs.AI·cs.HC, 28쪽. 초록 페이지에는 옛 이름 "Model Workspace Protocol (MWP)"이 남아 있다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 측정 아님: 4.6절 "No controlled comparison has been conducted between ICM's staged context loading and a monolithic prompting approach on the same tasks". 품질 주장은 lost-in-the-middle 문헌과 실무자 판단에 기댄다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 그림 3의 단계 약 5.6k·5.5k·4.9k 대 통짜 약 42k는 "representative token counts"(예시값). 그림 5의 U자 편집 패턴은 52명 초대제 커뮤니티 중 33명, 그중 30명의 대화 속 자기 보고. 코딩 경험 없는 3명이 10분 영상 제작. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 외부 채택(에든버러대 Neuropolitics Lab, ICR Research, Academy of International Affairs Bonn)은 이름만 있고 내용은 비밀 유지 계약으로 빠져 있다. 시험 모델은 한 계열(Opus 4.6 + Agent Teams로 Sonnet 4.6 하위 에이전트). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Project signals

- 2026-12-16: 별 12,811, 포크 1,083, 지켜보는 사람 146, 생성 2026-07-18, 마지막 push 2026-10-24, 열린 이슈+PR 35. 커밋 13개 모두 RinDig(JV), 7월 18~19일 6개·8월 2개·10월 5개. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 합쳐진 PR 3개 모두 주인이 열었다. 바깥 PR 20여 개는 합쳐지지 않았고 아이디어만 주인 커밋에 접혀 들어갔다(예: 이슈 #6·PR #10의 대소문자 충돌 검사 → e16cafe). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 논문 각주의 프로토콜 저장소 주소는 끝 하이픈 때문에 404, 실제는 `RinDig/Interpretable-Context-Methodology`(별 1,773). 커밋 메일에 첫 저자의 성이 있으나 계정 주인이 같은 사람이라고 밝힌 문장은 못 찾았다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- README 커뮤니티 링크는 Skool "Clief Notes": 무료 가입 + premium·vip 등급, 회원 61,008명(2026-12-16). 논문의 52명 커뮤니티와의 관계는 확인 못 함. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Limits and gotchas

- `links.py`는 제목이 정확히 Inputs인 칸만 본다. `## 입력`처럼 한국어 제목을 쓴 계약은 경로가 틀려도 통과한다(Haiku가 한 번은 `links.py`를 `("inputs", "입력")`으로 고쳐 썼다). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `quotes.py`의 `norm()`은 `[a-z0-9]`만 남겨 한글이 빈 문자열이 되고 빈 조각은 "찾음"으로 처리된다. keep-out은 `(?<!\w)…(?!\w)` 경계라 "BUSL이라"는 못 잡고 "BUSL 라이선스"는 잡았다. 같은 문제를 다룬 PR #20, #33은 2026-12-16 기준 열려 있다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 자리표시자를 `{placeholder}`가 아닌 `[제목](URL)` 꼴로 쓰면 `links.py`가 깨진 링크로 센다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 생성 색인(`_index.md`)을 언제 다시 만들지 정하는 장치가 없다. 마크다운 링크 대신 백틱 경로만 쓰면 그래프에 간선이 없다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Haiku는 거절 메시지 뒤 셸을 다시 쓰지 않는 경향이 있었다. 이후 프롬프트 끝에 "되는 것과 안 되는 것" 메모를 붙였다(A·B 같게). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- A1의 `AGENTS.md`(41줄)는 회차 상태 절을 품어 ep13 `CONTEXT.md`와 상태가 겹쳤다(길 안내만 담으라는 규칙과 한 사실 한 곳 규칙을 반쯤 어김). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Security and privacy

- 스크립트 4개는 표준 라이브러리뿐, 네트워크·subprocess 없음. 쓰기: `index.py`는 지정 폴더의 `_index.md`, `links.py`는 `--graph`일 때만, `viz.py`는 HTML 하나, `quotes.py`는 쓰지 않음. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- `viz.html`은 열 때 jsDelivr에서 cytoscape@3.28.1, marked@12.0.0을 받는다. 문서 내용이 나가지는 않지만 CDN 요청이 생긴다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- Restructure는 승인 뒤 원본을 지운다(복사·확인 먼저). Haiku 2번이 추적되지 않는 폴더를 git에 있다고 말했으니 백업은 직접 확인한다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 실험대 주의([[claude-code]]): acceptEdits·default 모드에서도 `git status`·`git log` 같은 읽기 전용 git 명령은 허용 목록 없이 통과해 실험 폴더를 품은 상위 저장소의 이력을 읽었다. `--disallowedTools 'Bash(git *)'`로 막았다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 남는 것: `claude -p` 세션 기록이 Claude Code 설정 폴더 `projects/` 아래 실험 폴더마다 생긴다(이번 11개, 460~852KB, 합계 7.1MB). walk test는 `--no-session-persistence`로 남기지 않았다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Compared with wiki nodes

- [[context-engineering-skills]]: 지식 스킬 20개로 설계 답에 평가 항목을 더했고 큰 방향은 바꾸지 않았다. icm-architect도 큰 구조보다 절차(승인 멈춤, 계약 칸, 대소문자 충돌)를 더했다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- [[knowledge-wiki]]·Fieldbook: 입구 파일 + 한 줄 포인터, 절차(공장)와 글별 작업 폴더(제품) 분리, 공개 전 감사 스크립트가 ICM과 닮았다. 다른 점은 절차가 단계 계약이 아니라 긴 스킬 파일 하나이고 검사를 마지막에 몰아 돌리며 상태가 할 일 목록·차지 표·git에 나뉜다는 것. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- [[agents-md]]: 루트 `AGENTS.md` + `@AGENTS.md` 한 줄 `CLAUDE.md`를 스킬 쪽 Haiku·Sonnet 실행이 대부분 그대로 따랐다(build-A2, Sonnet 2건, restr-A2). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Use cases

- 매주 같은 순서로 도는 글·리포트 작업: 업무 설명 한 단락으로 6단계 작업 공간(2분 안팎, 2~3센트), 기억 없는 세션이 그 파일로 다음 할 일을 맞힘(해 봄). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 정리 전 이동안·참조 목록 받기: Restructure 첫 턴만 돌려 역할 분류표, 하드코딩 경로, 대소문자 충돌을 받음(해 봄). 폴더 밖 참조는 사람이 채운다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 인수인계 점검: 읽기 전용 새 세션 walk test 1회 1센트 미만으로 엇갈린 상태 파일·낡은 색인을 찾음(해 봄). [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- (아이디어) 레거시 화면 이전([[legacy-modernization]] 목표)을 화면 하나 = 레코드 하나인 Record library로 두고 `CONTEXT.md`의 `status:`와 비교 캡처 경로로 `index.py` 진행표를 만든다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]
- 녹취·인터뷰 인용 검증: 영어는 `quotes.py`가 지어낸 인용·부정어 누락을 잡음(일부만 해 봄). 한국어는 `norm()`을 고쳐야 한다. [source: 2026-12-16-icm-architect | as-of: 2026-12-16]

## Related

[[agent-skills]] · [[agents-md]] · [[claude-code]] · [[context-engineering-skills]] · [[knowledge-wiki]] · [[cautions-medium-2]] · [[cautions-low-3]]
