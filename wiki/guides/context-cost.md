---
name: context-cost
description: 코딩 에이전트의 컨텍스트·토큰 비용을 줄이거나 세션을 넘는 기억을 붙일 때 읽는다. 호스트의 기본 기능(압축, 캐싱, 서브에이전트, MCP 서버 줄이기, 지침 파일)을 먼저 두고, Fieldbook에서 써 본 압축·기억·세션 분석 도구의 결과와 주의점을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-bifrost, 2026-12-01-chrome-devtools-mcp, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-headroom, 2026-12-01-knowledge-work-plugins, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-paperclip, 2026-12-01-pipelock, 2026-12-01-ponytail, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-02-code-mode, 2026-12-02-orca-herdr, 2026-12-04-addyosmani-agent-skills, 2026-12-04-claude-plugins-official, 2026-12-04-gstack, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-vue-skills, 2026-12-04-angular-skills, 2026-12-04-tanstack-intent, 2026-12-04-antfu-skills, 2026-12-04-playwright-cli, 2026-12-04-dev-browser, 2026-12-04-caveman, 2026-12-04-i-have-adhd, 2026-12-04-planning-with-files, 2026-12-04-context-engineering-skills]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 첫 선택은 호스트 에이전트가 이미 가진 기능이다(압축, 작업 사이 대화 비우기, 프롬프트 캐싱, 서브에이전트, 안 쓰는 MCP 서버·플러그인 끄기, 짧은 프로젝트 지침 파일). Fieldbook은 Claude Code·Codex 자체의 토큰·비용을 잰 원문이 없어 이 판단은 아래 주류 기본값(일반 지식)에 기댄다. [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- MCP 도구 정의 토큰은 시점이 붙은 값이다: 2026-12-02에 모델용 JSON을 rea 82,922, Astryx 21,200, Mastra 내장 17,558, chrome-devtools-mcp 6,892, qmd 2,745토큰(`o200k_base`)으로 쟀다. 이것이 세션마다 다 실리는지는 호스트 동작에 달렸고, 2026-12-04에 읽은 Claude Code 공식 문서는 도구 정의를 기본으로 필요할 때 불러온다(시작 때는 도구 이름과 서버 instructions만). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- Fieldbook이 보태는 것은 좁은 자리의 실측이다: 구조가 뚜렷한 큰 JSON 결과 줄이기(headroom), 지난 세션의 토큰·비용 사후 집계(agentsview), 문서로 남지 않은 작업 흔적을 정확한 문자열로 다시 찾기(agentmemory), 이미 쓴 문서의 로컬 검색(qmd). 모두 1회 실험이고 실제 에이전트 세션에 붙여 전후를 재지는 않았다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 무손실 압축은 없었다: headroom 기본값에서 줄어든 샘플 넷은 모두 내용을 버렸고(Vite 원인 줄, tsc 에러 8개를 hash 없이), 무손실 모드는 여섯 샘플 모두 0% 절감이었다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 스킬·플러그인도 컨텍스트를 쓴다: 역할 플러그인의 Always-on 토큰은 ~133에서 ~8,847까지 갈렸고, 같은 실험대에서 절차를 늘리는 스킬은 토큰을 늘렸다(superpowers 132,924 + 리뷰어 87,969 대 기준선 49,014, 1회). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 가장 큰 주의점: 기억·세션·압축 도구는 프롬프트·도구 출력·절대 경로를 디스크에 남기고, agentmemory 뷰어 포트는 같은 맥의 프로세스에 토큰 없이 세션 전체를 내줬다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 가장 큰 빈칸: 호스트의 자동 압축·캐싱·도구 지연 로딩이 실제 세션 토큰을 얼마나 줄이는지와, Fieldbook 도구를 실제 에이전트에 붙였을 때의 절감은 잰 적이 없다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 답을 짧게 하는 말투 스킬은 출력은 줄여도 비용은 거의 그대로였다: [[caveman]] 설명 답 −52%·세션 출력 −44%인데 규칙과 스킬 목록이 호출마다 입력 +3,589토큰을 더해 정가 세션 비용은 −3%였다(1회). 프록시를 따로 띄워도 Claude Code 요청은 줄지 않았다(구독 사용자 에이전트는 그대로 통과). [[i-have-adhd]]는 길이보다 끝맺음(다음 행동·남은 일)을 바꿨다. [source: 2026-12-04-caveman | as-of: 2026-12-04] [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 호스트의 컨텍스트 관리 — 긴 작업은 자동 압축에 맡기되 작업이 바뀌면 대화를 비우거나 직접 압축을 부르고, 호스트의 컨텍스트 사용량 보기로 무엇이 자리를 차지하는지 먼저 본다(명령 이름은 공식 문서 확인). (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 프롬프트 캐싱 — 앱에서 API를 직접 부르면 바뀌지 않는 시스템 프롬프트·도구 정의를 앞에 두고 캐시를 켠다. 코딩 에이전트 호스트는 대개 알아서 쓰니 지침 파일·도구 목록을 세션 중에 자주 바꾸지 않는 편이 낫다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 서브에이전트로 맥락 나누기 — 넓은 탐색, 긴 로그 읽기, 리뷰는 서브에이전트에 맡기고 요약만 받는다. [[claude-code]] 서브에이전트가 그 예이고, Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- MCP 서버 줄이기와 도구 지연 로딩 — 쓰지 않는 서버·플러그인을 끄고 서버의 도구 묶음 옵션으로 좁힌다. Claude Code는 2026-12-04 공식 문서 기준 MCP 도구 정의를 기본으로 늦게 불러오지만, 끄는 설정·일부 배포·게이트웨이 구성에서는 처음부터 다 싣는다. 쓰는 호스트·버전의 문서로 확인한다. [[mcp]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 큰 도구 출력 줄이기 — 출력이 큰 작업은 CLI의 `--json`과 필터, 페이지 나누기, 결과를 파일로 저장하게 하는 호스트 설정(MCP 출력 상한 등, 공식 문서 확인)을 압축 도구보다 먼저 쓴다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 프로젝트 지침 파일을 기억으로 — `CLAUDE.md`·`AGENTS.md`에 정한 규칙(날짜 형식, 금지 명령, 답장 언어)을 짧게 적고 커밋한다. 세션을 넘는 기억의 가장 싼 기본값이다. [[agents-md]] [일반 지식 | as-of: 2026-12-04]
- 스킬로 긴 지침 나누기 — 가끔 쓰는 긴 절차는 늘 싣는 지침 대신 스킬로 둬서 설명만 늘 싣고 본문은 필요할 때 읽게 한다. [[agent-skills]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- MCP 서버가 컨텍스트를 얼마나 쓸지 가늠할 때 → [[mcp]] 측정값을 as-of와 함께 "다 실렸을 때의 크기"로만 쓴다: 이름+첫 문장 목록은 모델용 JSON의 4.2~9.0%였고 TypeScript로 바꾸는 것만으로는 줄지 않았다. 서버 쪽 좁히기는 [[rea]] `REA_MCP_TOOL_FAMILIES`(274 → 35개), [[agentmemory]] `AGENTMEMORY_TOOLS=core`(README), [[chrome-devtools-mcp]] `--slim`(문서). 비용 없음, 근거 one-run(1회). [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-01-rea | as-of: 2026-12-01]
- 큰 JSON API 응답을 모델에 넘기기 전에 줄일 때만 → [[headroom]]: 주문 JSON 83,636 → 5,762토큰(93.1%)이고 이상 행 31개가 원본과 바이트 단위로 같았다. 빌드·타입 에러 로그는 원인 줄을 버리니 빼고, retrieve는 원본 전체를 다시 실어 그 턴이 9,425 → 11,076토큰으로 커졌다. 비용 설치 3.7초·610MB, install_risk medium, 근거 one-run(합성 데이터, 1회). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 이미 쓴 세션의 토큰·비용·캐시 절감을 사후에 볼 때 → [[agentsview]]: Claude·Codex 하루 비용이 손 계산과 맞았고(`$0.26`, `$0.07`), `session diagnose`가 Peak ctx와 큰 도구 결과 목록으로 무엇이 컨텍스트를 채웠는지 보여 줬다. 금액은 공개 단가라 구독 청구액과 다를 수 있다. 비용 148MB·시작 114ms, install_risk medium, 근거 one-run(가짜 세션 7개, 1회). [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 문서로 남지 않은 작업 흔적을 여러 에이전트가 다음 세션에 정확한 문자열로 찾아야 할 때만(지침 파일로 충분하면 쓰지 않음) → [[agentmemory]]: 키 없는 모드에서 `SameSite`·「날짜 표기」 검색이 1~39ms에 고친 파일과 저장한 규칙을 찾았다. 바꿔 말한 한국어 질의는 0건, 지식 그래프 엣지 0개였다. 비용 975MB·상주 서버, install_risk medium, 근거 one-run(합성 세션, 1회). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 이미 글로 남긴 명세·회의록에서 필요한 조각만 키 없이 찾아 줄 때 → [[qmd]]: 코드 심볼·에러 문구는 `search`(0.2초), 기억나는 대로 묻는 질문은 하이브리드 `query`(3초 안팎)가 맞혔다. 한국어는 `lex:`·`vec:`로 나눠 묻는다([[korean-search]]). 비용 설치 59초·모델 2.1GB(843.5초), install_risk medium, 근거 one-run(1회). [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 결과가 큰 MCP 호출을 여러 번 엮을 때 → [[code-mode]]: 가짜 DevTools 서버에서 같은 호출 18번의 마지막 컨텍스트가 12,800 → 1,845토큰이었지만(모델 호출 없음) 도구 정의 고정 비용은 458 → 732토큰으로 커졌다. Claude Code Code Mode는 실험 기능이라 자기 버전 문서를 본다. 근거 one-run(데모 1회, 구현은 문서 기준). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 서브에이전트에 맥락을 나눌 때 → [[claude-code]]: general-purpose 서브에이전트는 부모 대화를 받지 않았고(4/4 `UNKNOWN`) 프로젝트 지침 파일은 받았다. 지침 파일이 길면 서브에이전트마다 다시 실린다(추정). 근거 one-run. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 플러그인을 켜기 전에 늘 드는 토큰을 볼 때 → [[plugin-format]] `claude --plugin-dir <폴더> plugin details <이름>`: 설치 없이 0.09~0.18초에 Always-on 추정치를 보여 줬다(MCP 도구 스키마는 빠진 값). 근거 one-run. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 코드를 덜 쓰게 하고 싶을 때(컨텍스트 도구는 아님) → [[ponytail]]: 같은 과제 1+2에서 추가 줄 33 대 기준선 63이었지만 토큰은 이 비교에서 재지 않았고, SessionStart 훅이 세션마다 규칙과 코드베이스 지도(예제 3,477바이트)를 넣는다. install_risk medium, 근거 one-run(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 프레임워크 공식 스킬의 토큰을 가늠할 때 → [[agent-skills]](셋째 묶음): 매번 필수 참조를 읽게 하는 [[vue-skills]]는 같은 4개 요청에서 출력 토큰 2.35배(71,510 대 30,384)·마지막 턴 컨텍스트 198,870 대 82,576토큰이었고, 흔한 Vitest 작업의 [[antfu-skills]]는 토큰 +21%였다. 반대로 모델이 모르는 새 API에서는 스킬이 탐색을 줄였다([[angular-skills]] 119,001 대 146,404토큰, [[tanstack-intent]] 첫 편집 때 맥락 87k~96k 대 107k). 필요한 스킬 하나만 프로젝트 범위로 넣는다. 근거 one-run(각 1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 브라우저 확인의 토큰을 줄일 때 → 스크립트 한 번 또는 CLI([[playwright-cli]]): 같은 모달 확인을 CLI 10번(명령 99 + 출력 3,296토큰), Playwright MCP 10번(정의 4,589 + 인자 219 + 출력 3,262), 스크립트 1번(231 + 73)으로 쟀다. 단 스크립트는 요소 이름을 안다는 전제이고, 실제 QA 세션에서는 스크립트 기준선 103,420토큰과 CLI 106,670토큰이 비슷했다. 안내 스킬이 긴 CLI는 읽기 자체가 비용이다([[dev-browser]] 세션 도구 출력 41,019자 중 `--help` 19,162자). 근거 one-run(1회). [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 답을 짧게 받는 말투 규칙만 원할 때 → [[caveman]] `caveman` 스킬 하나(프로젝트 범위): 설명 답 961 → 465 o200k(−52%), 미리 정한 사실 9/9 유지(스킬 없음 8/9), 빠진 것은 표·그림·개선 제안. 비용 절감은 작다: 세션 출력 −44%인데 첫 호출 입력 +3,589토큰이라 정가 세션 비용 $0.1955 → $0.1897(−3.0%). 한국어 과제의 답이 영어로 바뀌었다. install_risk medium(플러그인·CLI 경로), 근거 one-run(1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 빌드 로그·큰 JSON 같은 도구 결과를 API 키로 부르는 자체 에이전트 앱 앞에서 줄일 때 → [[caveman]] 프록시 또는 [[headroom]]: caveman은 합성 Vite 실패 로그에서 원인 줄을 남겼고(6,892 → 775 o200k, −88.8%) 주문 JSON에서 필요한 23행을 모두 남겼다(−72.5%). Claude Code 요청(`claude-cli/` 사용자 에이전트)은 바이트 그대로 통과시켜 줄이지 않으니 Claude Code에는 `caveman claude` 래핑(MCP 복구, 실행 안 함)이 필요하다. 되찾은 턴은 원본 요청보다 컸다(7,642 → 8,726). 비용 바이너리 52MB, install_risk medium, 근거 one-run(합성 데이터, 1회). [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 답의 내용은 두고 끝맺음(다음 행동 하나·남은 일·시간 추정)을 원할 때 → [[i-have-adhd]](`/i-have-adhd`로 필요할 때만): 같은 질문 5개의 꼭 들어갈 정보 22점 중 스킬 없음 20.5·i-have-adhd 20([[caveman]] 19), 최종 답 글자 수 −17%(caveman −21%, 경고 하나를 잃음). 기준선(Claude Opus 5.5)이 이미 첫 줄에 답을 두고 인사·맺음말이 없어 짧게 하는 효과는 작다. 항상 켜기 훅은 첫 요청 입력 +2,478토큰. install_risk low, 근거 one-run(질문당 1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 압축·`/clear`·에이전트 교대 뒤 지금 작업의 상태를 되살릴 때 → [[planning-with-files]](지난 세션 검색은 [[agentmemory]]·[[agentsview]]): 훅이 프롬프트마다 계획 머리말과 progress 끝부분 약 3.6KB(3,714바이트)를 넣는다. 이어 하기 A/B에서 보탠 것은 앞 세션의 결정이었고 시간은 194.8초 대 계획 없음 113.5초였다(guides/dev-workflow.md). install_risk medium, 근거 one-run(1회). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 에이전트·RAG의 컨텍스트 설계를 점검표로 검토할 때 → [[context-engineering-skills]](실측 도구가 아니라 설계 지식 스킬): 설계 과제에서 측정 방법(구성 요소 제거 실험, 저하 실험, 판정 모델 운영)을 채웠다(채점 분석자 10 대 11, 눈가림 8 대 11). 20개를 다 넣으면 설명 줄만 1,650 o200k, 세션 토큰 1.58배라 필요한 스킬 몇 개만 복사한다. 스킬 속 수치 7개 중 4개가 원문과 달랐으니 원문을 확인한 뒤 쓴다. install_risk low, 근거 one-run(1회). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[bifrost]] — 앱의 LLM 호출을 모으는 게이트웨이다(goals llm-app, mcp-integration). 캐시·예산은 앱 호출용이고, MCP를 허용한 가상 키는 질문과 상관없이 모든 요청에 도구 정의와 서버 `instructions`를 붙였다(240/240). guides/llm-app.md. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[superpowers]], [[gstack]], [[ecc]] — 개발 절차·QA·리뷰 묶음이다. 같은 실험대에서 토큰을 늘렸고(gstack `/review` 12줄 diff에 188,612토큰), ECC 프로필 설치는 `~/.claude`에 파일 435개부터 쓴다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[taste-skill]] — 마케팅 페이지용 디자인 스킬이다(ui-design). 카페 과제에서 토큰이 스킬 없음의 6.0배였다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[orca]], [[openagents]], [[paperclip]] — 여러 에이전트 운영 도구다(agent-ops). Paperclip 예산은 구독 사용량을 $0으로 세서 토큰 상한이 되지 않는다. guides/agent-ops.md. [source: 2026-12-01-paperclip | as-of: 2026-12-01] [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- [[pipelock]], [[agentshield]] — 에이전트 보안 도구다(agent-safety). guides/agent-safety.md. [source: 2026-12-01-pipelock | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[page-agent]] — 페이지 안 자연어 도우미다(llm-app). 단계당 prompt가 4,283~10,404토큰이었고 줄이는 도구가 아니다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[rea]], [[astryx]] — 도구 정의가 큰 서버의 측정 예로만 나온다. 레거시 분석·UI 디자인 시스템 도구다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- [[trailofbits-skills]], [[skills-cli]] — 앱 코드 보안 감사(code-review)와 스킬 설치 CLI(skill-authoring)다. guides/code-review.md, guides/skill-authoring.md. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Avoid or be careful

- 도구 정의 토큰을 지금 세션 비용으로 옮기지 않는다: Fieldbook 노드의 "도구 정의가 매 세션 컨텍스트에 올라간다"(chrome-devtools-mcp 33개, [[mcp]])는 2026-12-01~02 기준 문장이고, 2026-12-04 Fieldbook 평가에서 도구 정의를 늦게 불러오는 지금 호스트 동작과 어긋난다고 지적됐다. 수치는 as-of와 함께 쓰고 지금 동작은 공식 문서로 확인한다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 압축은 조용히 버린다: 원인 줄 누락과 hash 없는 손실은 [[cautions-low]] 178번, 버린 원본이 `~/.headroom`에 평문 SQLite로 남는 것은 [[cautions-medium]] 82번, 기본 켜진 익명 비콘은 93번, `HEADROOM_OFFLINE=1`만으로 오프라인이 아닌 것은 [[cautions-low]] 209번. 끄는 법: `HEADROOM_OFFLINE=1`, `HF_HUB_OFFLINE=1`, `TIKTOKEN_CACHE_DIR`, `HEADROOM_SKIP_UPSTREAM_CHECK=1`을 함께 준다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 기억·세션 도구의 노출: agentmemory 뷰어 포트가 토큰 없이 세션 전체를 내준 것은 [[cautions-medium]] 70번, agentsview 대화 화면이 비밀값을 가리지 않는 것은 72번, 인사이트 버튼이 세션 요약을 `claude -p`로 보내는 것은 35번. 공용 맥·화면 공유 때 조심한다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 한국어 검색의 0건을 "기록 없음"으로 읽지 않는다: [[cautions]]의 "한국어 검색이 조사 붙은 낱말을 놓치는 것" 패턴. 부분 문자열, 조사 뺀 명사, 영어 식별자로 다시 찾는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 비용 도구가 시작할 때 가격표를 받는다: headroom의 LiteLLM 가격표는 [[cautions-medium]] 93번, agentsview는 [[cautions-low]] 210번. 사내망에서는 막히면 동작이 갈린다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 코드 모드는 승인 단위를 스크립트 한 덩어리로 바꾼다: 직접 만든 Node `vm`은 격리가 아니고([[cautions-medium]] 46번), Claude Code Code Mode의 샌드박스는 셸 명령에만 걸리며(47번), 실패한 스크립트 앞의 호출은 이미 끝나 있다([[cautions-low]] 184번). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 설치 크기: agentmemory 975MB([[cautions-medium]] 121번), qmd 모델 2.1GB([[cautions-low]] 251번), headroom `[proxy]` 610MB(265번). [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 말투·형식 스킬은 출력보다 입력이 커질 수 있다: [[caveman]] 훅·스킬 목록·매 턴 알림이 호출마다 +3,589토큰이었다. 스킬 A/B의 비용은 출력 토큰이 아니라 전사의 호출별 usage(캐시 쓰기·읽기 포함)를 정가로 환산해 잰다([[llm-evals]]). caveman CLI 통계 opt-out은 [[cautions-medium-2]] 164번, setup의 `ANTHROPIC_BASE_URL` 변경은 161번, 프록시의 평문 원본 저장소 `~/.caveman/ccr.db`는 163번, Claude Code를 줄이지 않는 프록시는 [[cautions-low-2]] 349번, 캐시 데우기 재전송은 347번. [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 작업 상태 파일을 넣는 훅은 받은 레포의 `task_plan.md`도 매 턴 넣는다([[cautions-medium-2]] 160번, `PLANNING_DISABLED=1`로 끔). 훅 캐시는 `~/.cache/pwf-*`([[cautions-low-2]] 350번). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04]
- 지식 스킬 속 숫자를 출처처럼 옮기지 않는다: [[context-engineering-skills]]를 읽은 세션이 원문에 없는 "step function"을 스킬 이름을 달아 설계 문서에 옮겼다([[cautions-low-2]] 357번, [[cautions]]의 인용 수치 패턴). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Compared on the same bench

- MCP 도구 정의(같은 방법, `tools/list` → 모델용 JSON → `o200k_base`): rea 82,922, Astryx 21,200, Mastra 내장 17,558, chrome-devtools-mcp 6,892, qmd 2,745토큰. TypeScript로 바꾸면 rea −12%, 나머지 +22~42%였다. 2026-12-02 값이다. [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- 같은 앱(`order-admin`) 과제 1의 세션 토큰(각 1회, 하위 세션 흉내): 기준선 49,014, mattpocock-skills 52,099, `/feature-dev` 96,239, addyosmani `/spec` 121,551, superpowers 132,924 + 리뷰어 87,969. 절차를 늘리는 스킬일수록 토큰이 컸다. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- 같은 12줄 diff 리뷰: mattpocock `code-review` 59,088, review-pr 65,451, gstack `/review` 188,612토큰으로 결론이 같았다(각 1회). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 기억·압축 도구(headroom, agentmemory, agentsview, qmd)끼리 같은 과제로 나란히 잰 기록은 없다. 원문들은 아이디어로만 전후 비교를 제안한다. [source: 2026-12-01-headroom | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- 같은 질문 5개의 답 형식(질문당 1회, 꼭 들어갈 정보 22점 만점): 스킬 없음 20.5점·7,011자, [[i-have-adhd]] 20점·5,797자, [[caveman]] 19점·5,527자. 설명 질문 하나의 정가 세션 비용(Opus 5.5 정가 환산): 스킬 없음 $0.1955, caveman $0.1897. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04] [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Not covered

- Claude Code·Codex 자체의 자동 압축, 프롬프트 캐싱, 도구 지연 로딩이 실제 세션 토큰을 얼마나 줄이는지 잰 적이 없다. 일반 지식·웹 검색으로 보완한다.
- headroom·agentmemory·qmd를 실제 에이전트에 등록해 같은 작업의 전후 토큰·품질을 잰 적이 없다. 일반 지식·웹 검색으로 보완한다.
- 호스트의 자체 기억 기능이나 상용 장기 기억 서비스와의 비교가 없다. 일반 지식·웹 검색으로 보완한다.
- 토큰은 `o200k_base`로만 셌다. 모델별 토크나이저 차이, 특히 한국어 토큰 수는 공급자의 토큰 세기 API로 다시 잰다. 일반 지식·웹 검색으로 보완한다.
