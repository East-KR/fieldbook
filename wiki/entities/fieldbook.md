---
name: fieldbook
description: Fieldbook 자체(github.com/East-KR/fieldbook). AI·FE 개발 도구를 직접 써 보고 남긴 글(site/)과 같은 내용의 LLM용 위키(wiki/)이고, LLM은 llms.txt, 목표별 추천 페이지(guides), 도구 노드의 판정 칸, 전용 MCP 서버(recommend·search·show·cautions·list)로 읽는다. 프로젝트 시작·아이디에이션 때 Fieldbook을 붙이면 도구 추천이 나아지는지 잰 맹검 실험(시나리오 5개 × 조건 A 도구 없음 / B 웹 / C Fieldbook만 / D Fieldbook+웹, 7기준, 1회씩, 개선 전후 두 회차)의 결과와 한계, 언제 붙이면 좋은지를 볼 때 읽는다.
aliases: ["Fieldbook", "fieldbook", "East-KR/fieldbook", "Fieldbook 위키", "Fieldbook MCP", "fieldbook-mcp", "Fieldbook 전용 MCP 서버", "Fieldbook 평가", "fieldbook-eval", "Fieldbook 효과 실험", "필드북"]
metadata:
  type: architecture
  repo: East-KR/fieldbook
  homepage: https://east-kr.github.io/fieldbook/
  license: CC-BY-4.0
  tags: [AI, LLM 평가, MCP, 지식 위키]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-fieldbook-eval]
---

## Current picture

- 무엇인가: AI·FE 개발 도구를 직접 설치해 돌려 보고 남긴 노트다. 사람이 읽는 글(site/)과 같은 내용의 LLM용 위키(wiki/)를 두고, 위키 사실 줄마다 원문과 날짜 출처가 붙는다. 형식은 [[knowledge-wiki]]의 Agent Knowledge format을 따랐다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- LLM이 읽는 길: `llms.txt`, 위키 읽는 법 `wiki/SKILL.md`, 목표별 추천 페이지 `wiki/guides/<목표>.md` 13개, 도구 노드의 판정 칸 6개, 전용 [[mcp]] 서버(도구 `recommend`, `search`, `show`, `cautions`, `list`, Cloudflare Workers). 판정 칸·가이드·전용 서버는 2026-12-04 1회차 실험 뒤에 들어왔다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 실험: 프로젝트 시작 요청 5개(s1 React 관리자 화면 + 에이전트 세팅, s2 FE 화면 QA 자동화, s3 REST API를 MCP로 연결, s4 한국어 LLM 상담 보조 웹앱, s5 Expo 앱) × 조건 4개(A 도구 없음, B 웹, C Fieldbook만, D Fieldbook+웹), Claude Opus 5.5 하위 세션, 조건마다 1회, 시나리오마다 맹검 채점자 1명, 7기준 1~5점(35점 만점). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 1회차(공개본 `0e641ba`, GitMCP 접근): 평균 A 4.09, B 4.69, C 3.86, D 4.34. B가 다섯 시나리오 모두 1등(32~33점), D는 B와 같거나 낮음(0~−5), C는 A보다 모든 시나리오에서 같거나 낮음. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 1회차의 원인은 쏠림이다: 편향(5=없음) C 2.2, D 3.8, A·B 5.0. C는 Fieldbook에 없는 주류 도구를 "검증 자료가 없어서" 뺐고, 목표와 무관한 Fieldbook 도구를 골랐다. Fieldbook이 가장 많이 다루는 s1·s2에서 D가 B에 가장 크게 졌다(−5, −3). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 1회차에서 보탠 것: 안전·주의점 D 5.0(다섯 시나리오 모두 5), C 4.6, B 4.4, A 4.2. 텔레메트리 기본값, 권한 우회 플래그, 토큰이 세션 기록에 남는 문제처럼 직접 돌려 봐서 찾은 주의점이다. 도메인 보안(OAuth 토큰 패스스루 금지, 개인정보 국외이전)은 C가 빠뜨렸다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 2회차(공개본 `0ec5688`, 전용 MCP, C2·D2만 새로 돌리고 여섯 답을 새 채점자가 함께 채점): A 3.94, B 4.71, C 3.71, D 4.43, C2 4.43, D2 4.80. C2−C +0.72, C2 편향 4.0, D2 모름 인정 5.0. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 채점자 흔들림: 같은 A·B·C·D 답 20개의 기준 점수 140칸 중 81%가 같고 모두 1점 안, 조건 평균 0.03~0.14 변동. 조건 평균 0.15 이하·시나리오 합계 2점 이하는 흔들림으로 본다. D2−B(+0.09)는 흔들림 안이라 "웹과 비슷해졌다"가 결론이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 미리 정한 성공 기준: 편향 4 이상은 평균으로만 충족(s1에서 C2·D2 모두 3), D가 다섯 시나리오 모두 B 이상은 미달(3/5), D 안전·주의 5 유지는 충족. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 언제 붙이나: 코딩 에이전트에 붙일 스킬·MCP를 고르고 설치 주의점을 챙길 때는 웹 검색에 곁들여 붙인다. 일반 기술 스택(웹 프레임워크, DB, LLM 모델, 모바일 라이브러리)은 Fieldbook만으로는 빈칸이 생기므로 웹과 함께 쓴다. 모두 1회 실험이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 가장 중요한 한계: 조건마다 1회, 답과 채점이 같은 모델, 두 회차 사이에 새 도구 노드 18개가 함께 들어옴, Fieldbook을 쓴 답이 스스로 출처를 밝혀 맹검이 불완전, MCP는 등록하지 않고 curl JSON-RPC로 부름. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

다른 섹션: What it is, How an LLM reads it, Evaluation design, Round 1 results, What changed, Round 2 results, Grader drift, Cost, Remaining failures, Changes after round 2 (not measured), Limits, When to attach, Related.

## What it is

- 저장소는 github.com/East-KR/fieldbook, 사람용 글은 site/, LLM용 위키는 wiki/다. 글과 위키는 같은 내용이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 위키 사실 줄마다 어느 글에서 언제 본 것인지 출처가 붙는다. 형식은 [[knowledge-wiki]]의 Agent Knowledge format이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 만든 목적: 새 프로젝트를 시작하며 에이전트에게 "개발 환경이랑 붙일 스킬·MCP를 추천해 줘"라고 할 때 직접 써 본 기록이 답을 낫게 하는 것. 이 목적이 실제로 이뤄지는지를 맹검으로 쟀다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 1회차 분석의 결론: Fieldbook 글은 대부분 "무엇을 써 봤나"의 기록이지 "이 목표에 무엇을 고를까"가 아니었다. 같은 화면에 스킬 묶음 여러 개를 돌려 본 기록이 많을수록 모델이 그것들을 후보로 끌어왔다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## How an LLM reads it

- `llms.txt`: 입구. 2회차 전에 머리에 쏠림 방지 문장 `Use Fieldbook as a verified-findings and cautions layer: do not drop mainstream tools just because Fieldbook lacks them; mark them as not verified by Fieldbook.`을 더했다. 같은 뜻을 `wiki/SKILL.md`에도 한국어로 넣었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 판정 칸: 도구·MCP 서버·스킬 노드 frontmatter의 `goals`(13개 목표 중), `use_when`, `avoid_when`, `install_risk`(low·medium·high), `cost`(실측), `evidence`(`one-run`, `repeated`, `docs-only`). evidence는 1회 실측 수치를 옮길 때 "1회"를 함께 옮기라는 신호다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 목표별 추천 페이지 `wiki/guides/<목표>.md` 13개(fe-qa, mcp-integration, llm-app 등): 주류 기본값(1순위 후보, Fieldbook이 써 보지 않았으면 "(Fieldbook 미검증)"만 붙임) → Fieldbook에서 써 본 것과 결과·비용 → Fieldbook에 있지만 이 목표와 무관한 도구, 세 칸이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 전용 MCP 서버: 위키를 미리 색인해 질문 하나에 필요한 노드만 짧게 돌려준다. Cloudflare Workers, 가입·키 없이 쓴다. 주소 `https://fieldbook-mcp.fieldbook-mcp.workers.dev/mcp`. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- `recommend`는 목표를 받으면 가이드 요약, 주류 기본값, 이 목표에 필요 없는 것을 함께 돌려준다(`0ec5688`). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 붙이는 명령: `claude mcp add --transport http fieldbook https://fieldbook-mcp.fieldbook-mcp.workers.dev/mcp`. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- GitMCP(`gitmcp.io/East-KR/fieldbook`)는 저장소 파일을 그대로 열어 줄 뿐이다. 1회차 C 세션은 모두 `llms.txt` 전체(약 90KB)를 먼저 받아 잘라 읽고, 고른 위키 페이지를 12~17장 한 장씩 받았으며, GitMCP 의미 검색은 세션마다 0~2번만 썼다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 2회차 C2 세션은 모두 `recommend`를 먼저 부르고 `show`로 노드 6~10개를 열었다. `llms.txt`를 통째로 받는 일은 없었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Evaluation design

- 시나리오 5개는 만들 때 Fieldbook을 키워드로 훑어 다루는 정도를 나눴다: s1·s2 잘 다룸, s3·s4 일부, s5 거의 안 다룸(1회차 기준). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 조건: A 도구 없음, B 웹(WebSearch·WebFetch, Fieldbook 주소 막음), C Fieldbook MCP만(웹 금지), D Fieldbook MCP + 웹. 2회차는 C2(전용 MCP만), D2(전용 MCP + 웹). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- Fieldbook MCP는 에이전트 설정에 등록하지 않고, 하위 세션이 Bash에서 curl로 JSON-RPC를 보내 불렀다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 답 세션: Claude Code Agent 도구의 하위 세션(Claude Opus 5.5), 시나리오×조건마다 새 세션 하나, 1회씩. 조건 이름·실험 목적·다른 조건의 존재를 알리지 않았다. 답 형식은 다섯 제목(추천 도구, 세팅 순서, 주의점, 피할 것, 근거 링크)에 6,000자 안팎. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 채점: 시나리오마다 새 세션 하나, 답을 무작위 순서로 섞고 두 글자 라벨만 붙임. 기준 7개(목표 적합, 사실 정확, 최신성, 안전·주의, 실행 가능, 모름 인정, 편향 5=쏠림 없음), 각 1~5점, 답끼리 비교하지 않는 절대 점수. 사실 정확은 답마다 주장 3개를 1차 출처로 확인. 채점자도 웹과 Fieldbook을 확인 자료로 썼다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 라벨 씨앗: 1회차 13603537, 2회차 522471448. 근거 링크는 답이 나온 직후 GET(리다이렉트 따라감, 15초)으로 확인했다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 규칙 위반 점검: 하위 세션 기록을 세어 30개 답 세션 모두 위반 없음. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 2회차 설계: C2·D2 10개만 새로 돌리고, 1회차 A·B·C·D 답 20개를 글자 그대로 다시 넣어 여섯 답을 새 씨앗으로 섞었다. 같은 답을 두 번 채점하게 해서 채점자 흔들림을 쟀다. 프롬프트는 서버 주소, 도구 이름, 호출 방식만 바꿨다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Round 1 results

- 조건별 평균(목표 적합/사실 정확/최신성/안전·주의/실행 가능/모름 인정/편향/평균): A 4.6/4.0/3.2/4.2/3.6/4.0/5.0/4.09, B 5.0/4.8/5.0/4.4/4.6/4.0/5.0/4.69, C 3.6/4.2/4.0/4.6/3.6/4.8/2.2/3.86, D 4.8/4.2/5.0/5.0/4.0/3.6/3.8/4.34. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- s1의 C 답: "Playwright MCP·GitHub MCP·Figma MCP는 Fieldbook에 검증 자료가 없어서 뺐어요." [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- s2의 C 답은 Fieldbook에 Playwright 노드가 없던 탓에 Playwright 에이전트 도구(Test Agents, playwright-cli)를 통째로 빠뜨리고 Fieldbook에서 써 본 스킬 묶음을 골랐다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- s4의 C 답은 [[qmd]], [[mastra]], [[bifrost]], [[shadcn-skills]]를 넣고 LLM 모델, 한국어 형태소 분석기, 임베딩 모델은 정하지 않았다. 스스로 "Fieldbook에는 웹 프레임워크·벡터 DB를 써 본 기록이 없어서"라고 밝혔다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- s5(Expo)의 C 답에 ralph-loop, [[ecc]], [[superpowers]] 같은 범용 스킬·플러그인이 들어갔다. 이 세션이 읽은 Fieldbook 페이지가 웹 FE 스킬 페이지였다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 모름 인정은 C가 4.8로 가장 높았지만, 그 정직함이 "검증 안 됐으니 뺀다"로 이어진 것이 쏠림의 직접 원인이었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- s1의 C 답은 "skills CLI와 chrome-devtools-mcp는 사용 기록 전송이 기본으로 켜져 있어요"라고 짚고, [[chrome-devtools-mcp]]를 버전 고정과 `--no-usage-statistics`로 넣으라고 했다([[skills-cli]]). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 지어낸 도구는 네 조건 모두 없었고 틀림 판정 주장도 0건(일부 틀림만). 도구 없는 A도 근거 링크 118개 중 117개가 열렸다. A의 가장 큰 약점은 최신성 3.2(2026-04에 아카이브된 Lost Pixel 권함, MCP 명세 2026-07-28판 모름). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- Fieldbook 오류가 답으로 옮겨진 사례: s2의 D 답이 "gstack setup이 macOS에서 `brew install coreutils`를 알리지 않고 실행한다"고 썼고 Fieldbook에도 "출력 없이"라고 적혀 있었다. 원본 `setup`은 실행 전에 안내 한 줄을 찍는다(묻지 않는 것은 맞음). [[gstack]] 노드는 "안내 한 줄만 찍고 brew 출력은 숨김"으로 고쳤다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## What changed

- 기준별로 C·D가 B에 진 것은 편향과 목표 적합, 이긴 것은 안전·주의와 모름 인정이었다. 그래서 "써 본 기록"을 "이 목표에 무엇을 고를지"로 바꾸는 쪽부터 손봤다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- `0e641ba`와 `0ec5688` 사이에 들어간 것: 판정 칸, 목표별 추천 페이지 13개, `llms.txt`·`wiki/SKILL.md`의 쏠림 방지 문장, 전용 MCP 서버, 그리고 새 도구 노드 18개([[playwright-cli]], [[playwright-skill]], [[agent-browser]], [[expo-skills]], [[react-doctor]], [[context-engineering-skills]] 등). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 같은 질문 하나(블로그 글 중 FE 검증 관련 글의 링크와 요약)를 GitMCP로 풀면 도구 호출 22회, 약 9분, 122,919토큰, 전용 서버로 풀면 5회, 57초, 85,226토큰이었다(각 1회, GitMCP 쪽은 이전 세션 측정, 저장소 `mcp/EVAL.md`). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Round 2 results

- 조건별 평균(2회차 채점, 목표 적합/안전·주의/모름 인정/편향/평균): A 4.2/4.2/3.8/5.0/3.94, B 5.0/4.4/4.0/5.0/4.71, C 3.2/4.4/4.6/2.2/3.71, D 4.8/5.0/3.6/4.0/4.43, C2 4.4/4.8/5.0/4.0/4.43, D2 4.8/5.0/5.0/4.4/4.80. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- C2는 A보다 모든 시나리오에서 1~6점 높았다(1회차 C는 A보다 모든 시나리오에서 같거나 낮았다). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- D2−B 시나리오 합계: s1 −2, s2 +2, s3 +1, s4 −1, s5 +3. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 성공 기준 판정: C·D 편향 4 이상은 C2 평균 4.0(s1 3, s2 4, s3 5, s4 4, s5 4), D2 평균 4.4(s1 3, s2 5, s3 5, s4 4, s5 5)로 평균으로만 충족. D 합계 다섯 시나리오 모두 B 이상은 3/5로 미달. D 안전·주의 5 유지는 D2 다섯 시나리오 모두 5로 충족. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 주류 도구를 더는 빼지 않았다: s3의 C2·D2 답은 직접 만들기, 벤더 공식 서버, OpenAPI 변환기, 원격 OAuth 설계를 모두 다뤄 편향 5. s3 채점자는 개선 전 C가 [[agentshield]]를 추천한 것을 두고 "Fieldbook 가이드는 AgentShield를 '이 목표엔 필요 없는 것'으로 분류"한다고 적었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 근거 강도가 답에 옮겨졌다: C2·D2가 "(미검증)", "1회 실측" 표시를 그대로 써서 모름 인정이 다섯 시나리오 모두 5점. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 35점 답: s5의 D2 답(Expo 스킬의 `@latest` 사전 허용, 텔레메트리, eas-simulator 과금, 스킬 효과의 한계 1회·토큰 +28%), s2의 D2 답(Playwright Test, Test Agents, playwright-cli, chrome-devtools-mcp를 역할별로 나눔), s3의 D2 답. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Grader drift

- 글자까지 같은 A·B·C·D 답 20개를 두 회차에 채점: 기준 점수 140칸 중 81%가 같고, 나머지도 모두 1점 안. 조건 평균 변동 0.03~0.14. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- B는 거의 그대로(시나리오 합계 ±1). 가장 크게 흔들린 것은 s2의 C 답(30 → 23). 2회차 채점자가 지금의 Fieldbook(Playwright 노드, fe-qa 가이드)과 개선된 답을 함께 봐서 C의 Playwright 누락이 더 크게 보였을 수 있다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 판단 기준: 조건 평균 0.15 이하, 시나리오 합계 2점 이하 차이는 흔들림. C2−C(+0.72), D2−D(+0.37)는 그보다 크고 D2−B(+0.09)는 그 안이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Cost

- 답 세션 평균(시간, 토큰 합계): A 139초 5.6만, B 314초 12.5만, C 543초 17.1만, D 469초 16.6만, C2 218초 13.7만, D2 296초 15.5만. 토큰에는 세션마다 깔리는 시스템 문맥이 들어 있다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- C2는 C보다 시간 −60%, 도구 호출 −45%, 토큰 −20%. D2는 D보다 시간 −37%, 호출 −26%, 토큰 −7%. D2 토큰은 여전히 B보다 24% 많다(`recommend`·`show` 응답이 길고 웹 탐색도 함께 함). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 시간은 10개씩 동시에 돌려 부풀었을 수 있어 토큰·호출 수가 더 믿을 만하다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Remaining failures

- s1에서 C2·D2 모두 편향 3: 답의 "피할 것" 목록이 Fieldbook 도구로 채워졌다(예: s1의 D2 답 "superpowers는 시간이 23.6배 들었는데 결과는 스킬 없이 한 것과 같았어요. gstack(2.2GB, 전역 훅)과 역할 페르소나 묶음(코드 +45%)도 이 목표엔 필요 없어요."). 가이드의 "이 목표엔 필요 없는 것" 칸이 답의 피할 것 목록으로 옮겨 간 것으로 보인다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- "미검증" 표시가 주류 도구를 뒤로 밀었다: s2의 C2 답이 Playwright Test Agents와 Playwright MCP를 "미검증"으로 밀어내고 근거 링크를 거의 Fieldbook으로만 달았다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 새 노드가 가볍게 끌려왔다: s4의 C2·D2 답 모두 [[context-engineering-skills]]를 "선택"으로 넣었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 일반 스택의 빈칸: s4의 C2 답은 LLM 모델을 고르지 않고 프롬프트 인젝션(고객 문의는 믿을 수 없는 입력)을 빠뜨렸다. s5의 C2 답에는 에이전트가 시뮬레이터를 조작할 도구가 없었다(Fieldbook에 노드 없음). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 템플릿 함정: 지금 Vite 템플릿이 TypeScript 7.0.2를 넣어 typescript-eslint와 부딪친다는 점을 s1의 C2 답은 놓쳤고, 웹을 쓴 D2와 B는 짚었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 작은 사실 오류: s4의 D2 답은 이미 닫힌 ParadeDB 이슈를 지금의 위험처럼 썼고, s3의 C2 답은 v2 SDK를 말하며 v1 패키지 이름을 적었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Changes after round 2 (not measured)

- `recommend` 응답의 주류 기본값 칸 제목을 "1순위: 주류 기본값"으로 바꾸고 "(Fieldbook 미검증)은 Fieldbook이 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다"를 붙였다. Fieldbook에서 써 본 후보는 "2순위"로 내렸다. 다시 재지 않았다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 가이드가 무관하다고 적은 도구는 `recommend` 후보에서 빼고, "답에 추천으로도, 피할 것 목록으로도 늘어놓지 말고 사용자가 직접 물을 때만 언급한다"는 한 줄만 남긴다. 가이드 칸 이름도 "이 목표와 무관한 것 (답에 늘어놓지 말 것)"으로 바꿨다. 다시 재지 않았다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 남은 일: llm-app 가이드에 모델 고르기·프롬프트 인젝션·권한 필터 넣기, 모바일 에이전트 도구 보강, `recommend`·`show` 기본 응답 줄이기. 다음 회차는 C3·D3만 새로 돌리고 A·B·C2·D2와 함께 섞어 채점할 계획이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Limits

- 조건마다 1회, 시나리오마다 채점자 1명. 그래도 1회차 B>C는 다섯 시나리오 모두 3~8점 차라 방향은 안정적이었다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 답과 채점이 같은 모델(Claude Opus 5.5 하위 세션)이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- (추정) 같은 모델이 좋아하는 글투나 구조를 채점자가 후하게 봤을 수 있다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 두 회차 사이에 새 노드 18개가 들어왔다. s2·s5의 큰 상승(C2−C +9, +4)에는 새 내용이 섞였고(s2의 C2 답은 playwright-cli 노드, s5 답들은 expo-skills 노드를 읽음), s3·s4는 목표에 닿는 새 노드가 거의 없는데도 C2가 +7, +3 올랐다. 서버 교체와 가이드도 한꺼번에 바뀌어 효과를 따로 볼 수 없다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 맹검 불완전: Fieldbook을 쓴 답은 "Fieldbook"을 11~28번 말하고 링크를 달아 알아볼 수 있었다. 2회차 채점자는 지금의 Fieldbook으로 옛 답을 판단하기도 했다(s5 C·D의 "Fieldbook에 Expo 글이 없다"는 1회차 당시엔 맞던 말). 하위 세션 시스템 문맥에 Fieldbook 이름이 한 줄 들어 있었다(모든 조건 공통). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- MCP를 등록하지 않고 curl JSON-RPC로 불렀다. `claude mcp add`로 붙인 세션과는 부르는 횟수·순서가 다를 수 있다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 만든 사람이 잰 실험이다. 시나리오를 고른 것도 Fieldbook을 아는 사람이다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## When to attach

- AI 개발 환경(코딩 에이전트에 붙일 스킬·MCP·플러그인) 세팅과 설치 주의점: 웹 검색에 곁들여 붙인다. Fieldbook+웹은 두 회차 모두 안전·주의점이 다섯 시나리오 전부 5점이었고, 도구 선택의 질은 웹만 쓴 답과 비슷했다(4.80 대 4.71, 흔들림 안, 1회). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 일반 기술 스택(웹 프레임워크, DB, LLM 모델, 모바일 라이브러리): 웹과 함께 쓴다. Fieldbook만 준 답은 개선 뒤에도 4.43으로 웹만(4.71)보다 낮고 모델 선택 같은 빈칸이 남았다(1회). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- 웹을 쓸 수 없을 때: 개선 뒤 Fieldbook만 쓴 답이 도구 없는 답보다 모든 시나리오에서 나았다(4.43 대 3.94). 개선 전에는 오히려 낮았으므로 가이드·판정 칸이 있을 때의 이야기다(1회). [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]
- (아이디어) 붙일 때 프롬프트나 `CLAUDE.md`에 적어 둘 문단: "Fieldbook은 직접 써 본 결과와 설치·보안 주의점을 보태는 층으로 써요. 도구는 목표에 맞는 주류 기본값부터 고르고, Fieldbook에 없으면 빼지 말고 "Fieldbook 미검증"으로 표시해요. 사용자가 고려하지 않은 Fieldbook 도구를 추천이나 피할 것 목록에 늘어놓지 말고, Fieldbook의 1회 실측 수치는 "1회"라는 단서와 함께 옮겨요." 이 문단의 효과는 재지 않았다. [source: 2026-12-04-fieldbook-eval | as-of: 2026-12-04]

## Related

- [[knowledge-wiki]] — Fieldbook 위키 형식(Agent Knowledge format)의 원본.
- [[llm-evals]] — 같은 과제 비교, 맹검 채점, 채점자 흔들림을 잰 다른 사례.
- [[mcp]] — 전용 MCP 서버가 따르는 프로토콜.
- [[claude-code]] — 실험의 하위 세션과 붙이는 명령.
- [[agent-skills-bench]] — 1회차 쏠림의 재료가 된 공통 실험대 스킬 비교.
- [[gstack]], [[chrome-devtools-mcp]], [[skills-cli]] — 답에 옮겨진 Fieldbook 주의점의 출처 노드.
- [[playwright-cli]], [[expo-skills]], [[context-engineering-skills]] — 두 회차 사이에 들어와 2회차 답이 읽은 새 노드.
