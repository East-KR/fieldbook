---
name: legacy-modernization
description: 레거시 화면 현대화. 옛 웹 화면(JSP, jQuery, 2015년식 HTML/CSS)을 새 스택으로 옮기고 as-is와 to-be를 비교하는 일. 위키의 도구를 어느 단계(코드 온보딩, 소스 없는 as-is 번들 조사, 이전 전 스캔, as-is 너비별 기록, 계획 리뷰, 다시 만들기, 화면·픽셀·구조 비교, 비교 스크립트 가속, 현대화 기간 자연어 도우미, PR·디자인 검토, 설명 그림, 기록 찾기, 세션 사이 이관 규칙 잇기, 에이전트 입력 줄이기, 변환 프롬프트 회귀 테스트)에 썼고 무엇이 확인되지 않았는지 볼 때 읽는다. estate 단위 이관 순서·근거 게이트·이름 보존 점수를 갖춘 COBOL 이관 파이프라인(Starforge)을 FE 화면 이관에 빌려 올 구조로 볼 때도 읽는다.
aliases: ["레거시 현대화", "화면 현대화", "현대화", "legacy modernization", "as-is/to-be", "as-is to-be 비교", "화면 이관", "레거시 화면 이전", "JSP 현대화", "IME Enter", "isComposing", "한글 입력 Enter", "ime-composition", "Playwright 비교", "as-is 기록", "픽셀 비교", "레거시 온보딩", "자연어 E2E", "소스 없는 번들", "as-is 번들 역공학", "이관 규칙", "이관 규칙 기억", "as-is HTML 압축", "GRADE_RANK", "COBOL 이관", "estate 그래프", "parity 점수", "화면 스펙", "인수인계"]
metadata:
  type: concept
  repo: none
  homepage: none
  license: none
  tags: [레거시 현대화, AI×FE]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-modern-web-guidance-src, 2026-12-01-astryx, 2026-12-01-chrome-devtools-mcp, 2026-12-01-a2ui, 2026-12-01-open-code-review, 2026-12-01-qmd, 2026-12-01-understand-anything, 2026-12-01-craft-anything, 2026-12-01-page-agent, 2026-12-01-impeccable, 2026-12-01-diagram-design, 2026-12-01-mastra, 2026-12-01-fast-anything, 2026-12-01-ponytail, 2026-12-01-archify, 2026-12-01-rea, 2026-12-01-hallmark, 2026-12-01-plannotator, 2026-12-01-agency-agents, 2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-headroom, 2026-12-01-promptfoo, 2026-12-01-truss, 2026-12-01-knowledge-work-plugins, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-paperclip, 2026-12-01-elephant-goldfish-model, 2026-12-01-legacy-modernization-agents, 2026-12-01-thinkrail, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-git-ai, 2026-12-01-distilly, 2026-12-01-gpui, 2026-12-02-nvdriver, 2026-12-02-knowledge-wiki, 2026-12-02-skills-over-mcp, 2026-12-02-code-mode, 2026-12-02-orca-herdr, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-karpathy-skills, 2026-12-04-claude-plugins-official, 2026-12-04-emilkowalski-skills, 2026-12-04-shadcn-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-vue-skills, 2026-12-04-angular-skills, 2026-12-04-tanstack-intent, 2026-12-04-antfu-skills, 2026-12-04-playwright-skill, 2026-12-04-msw, 2026-12-04-storybook, 2026-12-04-playwright-test]
---

## Current picture

- 코드 온보딩: [[understand-anything]] `/understand`가 7파일 레거시 화면(JSP 포함)을 레이어 3·투어 6단계 그래프로 만들었고 정적 HTML과 JSP 뷰의 중복을 짚었다. 관계 엣지는 전부 LLM 판단이라 사람이 검토해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- "지금 하는 일" 정리: [[floorplan]] 설명 규칙("코드가 지금 하는 일을 쓰라")을 따르자 같은 레거시 화면의 빈 껍데기(저장 코드 없는 배송지 폼, 40% 고정 업로드 막대, 처리 코드 없는 로그인 창, 쓰지 않는 헬퍼·라이브러리, 듣는 곳 없는 커스텀 이벤트)가 지도 설명에 남았다. 이관 범위("옮길 기능 / 버릴 껍데기") 초안으로 쓸 수 있다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 소스 없는 as-is 번들: [[rea]] `analyze-javascript-application`이 직접 만든 Vite 8 번들(소스맵 없음)에서 메뉴에 없는 `/admin/audit-log`까지 라우트 7개를 복원했다. 단일 번들에서는 `fetch`·WebSocket 주소가 빠졌고 vendor 청크를 나눈 빌드에서만 나왔다. 소스맵이 남아 있으면 원본 파일 39개를 얻는다([[source-maps]]). [source: 2026-12-01-rea | as-of: 2026-12-01]
- 이전 전: [[modern-web-guidance]] `legacy-scan --json`이 as-is HTML·JS·CSS에서 네이티브로 바꿀 후보를 파일·줄 단위로 뽑았다(직접 만든 2015년식 샘플에서 27건). 규칙이 좁아 0건이 안전하다는 뜻은 아니다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- as-is 기록: [[craft-anything]] `web_site_capture`가 목록 화면을 1440·768·390px 스크린샷, 디자인 토큰, 너비별 레이아웃으로 4.5초에 남겼다. Deep은 브레이크포인트와 실패 요청까지 더한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 계획 리뷰: [[plannotator]]로 `userList.jsp` → React 계획에 심은 as-is 동작 누락 3곳(`dangerouslySetInnerHTML`, 권한 체크 제거, 같은 작업에서 레거시 JSP 삭제)에 줄 단위 주석을 달아 거절하고, 고친 계획을 버전 비교 뒤 승인했다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 명세 리뷰: [[elephant-goldfish-model]]로 as-is JSP를 `GoldfishContext`로 넘기자 맥락 없는 리뷰어가 "as-is와 같게"에 묻힌 엑셀 권한(MANAGER), 서버 기간 검증(400), 세션 상태 복원 빈틈 3/3을 1라운드에서 짚었다(합성 명세 40행). 서버 코드(Action·SQL)까지 넣어야 경계·정렬 지적을 확정할 수 있다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 다시 만들기: [[astryx]] 컴포넌트만으로 "조회 조건 → 그리드 → 수정 팝업" 화면을 `App.tsx` 266줄에 만들었다. [[craft-anything]] `rebuild`(에이전트 재구현)는 로그인이 필요해 돌리지 못했다. [source: 2026-12-01-astryx | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- to-be 화면 생성 지침: 규칙 없는 Claude Opus 5.5 세션도 정렬 표를 네이티브 `<table>` + `<th scope="col">` 안 `<button>` + `aria-sort` + `role="status"`로 짜 axe 위반 0건이었고, [[agency-agents]] Frontend Developer 페르소나는 핵심을 바꾸지 않고 추가 줄만 +45% 늘렸다(1회). 두 세션 모두 등급 열 순서(`GRADE_RANK`)를 짐작해 넣고 확인을 요청했다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 비교: [[chrome-devtools-mcp]]로 데모 두 화면의 빠진 버튼·컬럼, 행 수, 콘솔 에러, 실패 요청을 9초에 뽑았고, [[craft-anything]] `web_pixels_compare`로 직접 다시 만든 헤더·필터 바를 섹션만 잘라 평균 98.0점으로 쟀다. 정해진 시나리오 반복 비교는 Playwright 스크립트가 낫다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 에이전트에게 as-is HTML을 넘길 때: [[headroom]]으로 250행 그리드 HTML(49,678토큰)을 44.2% 줄였지만 행마다 가운데를 생략해 주문일자·주문자·결제금액이 모두 빠졌다. 구조 질문에는 충분하고 셀 값 비교에는 쓸 수 없다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 비교 스크립트 가속: as-is/to-be 스냅숏(화면 160개) 줄 diff 함수를 [[fast-anything]]으로 Rust 포트해 1.78s → 222ms(8.1배), 같은 요령을 JS에만 적용해도 0.30s(6배)였다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- to-be 군더더기: 사내 Button·Input이 있는 작은 React 화면에서 [[ponytail]] 규칙이 없는 세션도 `<Input type="date">`와 네이티브 `<dialog>`를 골라(새 의존성 0) 규칙을 붙인 쪽과 코드 양만 달랐다. 구조 비교는 [[archify]] `compare architecture`(스킬 예제로만)가 있다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-01-archify | as-of: 2026-12-01]
- 현대화 기간 도우미: [[page-agent]]를 스크립트 한 줄로 레거시 스타일 관리 화면에 붙여 검색·행 열기·8칸 등록을 화면 코드 수정 없이 했다. 폼 제출로 페이지가 새로 그려지는 JSP식 화면에서는 끊겼고, 캔버스 차트 질문에서는 삭제 버튼을 9번 눌렀다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- to-be 점검: [[page-agent]] `getBrowserState()`는 LLM 없이 화면이 에이전트에게 어떻게 보이는지(번호 없는 메뉴, 숫자가 사라지는 캔버스) 보여 준다. (아이디어) [[impeccable]] `detect --viewport`로 대비·넘침 회귀를 숫자로 남긴다. [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 비교 테스트 구조: [[a2ui]] e2e는 같은 YAML 시나리오를 두 구현에 재생하고 Playwright가 화면 트리와 나가는 액션을 비교한다. 현대화 비교 도구의 참고 패턴이고 적용은 아이디어다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- JSP: [[modern-web-guidance]] `legacy-scan`과 [[understand-anything]] 구조 추출은 JSP를 읽지 않고, [[open-code-review]]는 기본 제외지만 `include`로 리뷰 대상에 넣을 수 있다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-understand-anything | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 한글 입력: `e.key === 'Enter'`만 보고 `isComposing`을 확인하지 않는 전송 코드는 CJK 입력을 깨뜨린다. `legacy-scan`이 React 샘플에서 이를 잡았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 기록 찾기: [[qmd]]로 예시 회의록에서 "날짜 표기가 예전 화면과 다름"을 물어 화면 이관 리뷰 메모를 1위로 찾았다. 문서로 남지 않은 세션 결정은 [[agentmemory]]에 "날짜 표기"를 물어 `memory_save`로 저장한 이관 규칙(yyyy.MM.dd)과 그 세션 프롬프트를 같이 찾았고(합성 세션), [[agentsview]]로 `OrderGrid`를 검색해 최근 편집에서 그 파일을 고친 세션으로 갔다(가짜 세션). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-agentsview | as-of: 2026-12-01]
- 확인하지 못한 것: 로그인이 필요한 실제 업무 화면(비교, `web_site_sign_in`, page-agent), 실제 레거시 코드에서의 `legacy-scan` 건수와 오탐 비율, JSP 서버 렌더링 화면 캡처, Craft Anything의 공식 Build·Check 루프. 모든 시험은 직접 만든 데모·샘플 화면에서 했다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 문서·아이디어 단계로 더한 것: [[ecc]] 스킬 셋(`inherit-legacy-style`, `click-path-audit`, `browser-qa`, 파일만 읽음), [[knowledge-work-plugins]] 형식의 팀 플러그인(`screen-compare`·`component-rules`, validate까지), [[truss]] 계산 로직 계약(`window_end`로만), [[paperclip]] 이관 작업 트리(구조만, 에이전트 실행 안 함). [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-01-truss | as-of: 2026-12-01] [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- COBOL 이관 파이프라인 참고(문서·코드로만, 실행 안 함): [[legacy-modernization-agents]](Project Starforge)는 의존성 간선을 LLM이 아니라 파서·정규식 스캐너가 `file:line` 근거와 함께 만들고, 모델 호출 전 해시로 묶인 strict gate, 호출 뒤 컴파일 게이트와 이름 보존 parity 점수를 둔다. 테스트 생성 에이전트는 없고 문서는 "같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니다"라고 한다. JSP·jQuery 파서는 없어 FE에는 구조만 빌려 온다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 다섯째 묶음(문서 정리 일곱 글)에서 더한 아이디어(모두 해 보지 않음): 화면마다 결정을 남기는 스펙 규칙([[thinkrail]], [[spec-driven-development]]), to-be 디자인 규칙을 `DESIGN.md` + `tokens.css` 패키지로([[open-design]]), 화면 묶음별 스레드에 비교·이관 에이전트([[openagents]], 셀프호스팅 전제), 여러 에이전트의 결과를 서버가 착륙시키는 규칙([[git-ai]]), 떠나는 담당자가 직접 참여하는 Work 인수인계 스킬([[distilly]]). 캔버스 한 장으로 그리는 [[gpui-kit]]·[[gpui-ce]] 웹 빌드는 DOM 비교가 안 보여 이관 대상 스택으로 맞지 않는다는 판단. [source: 2026-12-01-thinkrail | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-git-ai | as-of: 2026-12-01] [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-gpui | as-of: 2026-12-01]
- 2026-12-02 개념 글 셋에서 더한 것: 레거시 화면 비교 체크리스트(스킬)와 DOM 요약 비교(도구)를 한 MCP 서버에 넣어 목록·읽기·도구 호출이 한 연결로 도는 것을 프로토콜 수준에서 확인했다([[skills-over-mcp]], Claude Code 등록은 안 함). (아이디어) as-is/to-be 요청 목록을 코드 모드 스크립트 안에서 맞대고 다른 줄만 받기([[code-mode]]), as-is 화면 설명서·화면 정의서·API 명세를 [[knowledge-wiki]] 형식으로 증류하기. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02] [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]
- 2026-12-04 스킬 묶음에서 더한 것: 스펙 단계 질문이 as-is 동작을 끌어냈다([[addyosmani-agent-skills]] `/spec`이 레거시 [조회] 버튼 방식과 기본 기간을 물음, 해 봄). (아이디어) [[gstack]] `/qa-only`로 to-be 화면에 as-is와 같은 조작을 하고 증거를 남기기, [[karpathy-skills]] Surgical Changes로 옛 코드를 함부로 지우지 않게 하기. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 2026-12-04 둘째 묶음에서 더한 것: 공식 마켓의 [[claude-plugins-official]] `code-modernization` 플러그인(평가 → 지도 → 업무 규칙 추출 → … → "옛 코드처럼 동작한다는 증명", 실행 안 함), to-be 화면을 shadcn으로 옮길 때 지금 레지스트리를 받게 하는 [[shadcn-skills]](해 봄)와 Radix → Base UI 점진 이전, to-be 화면의 레이아웃 밀림·최악 데이터 시험([[emilkowalski-skills]] `fix-layout-shift`·`break-ui`, 해 봄), to-be 화면 UI 리뷰를 코드만 읽고 맡기면 렌더링 문제를 놓친다는 것([[vercel-agent-skills]]). 세부는 Rebuilding screens, Comparing as-is and to-be. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]

다른 섹션: Stage map, Onboarding the codebase, Investigating bundles without source, Scanning the as-is, Recording the as-is, Reviewing the plan, Rebuilding screens, Comparing as-is and to-be, In-page assistants, Reviewing to-be PRs, Explaining with diagrams, Finding past notes, Korean IME Enter, Splitting and assigning work, Handover of as-is knowledge, Related.

## Stage map

| 단계 | 도구 | 해 본 정도 | 원문 |
| --- | --- | --- | --- |
| 코드베이스 온보딩·지도 | [[understand-anything]] /understand + 뷰어 | 해 봄(7파일 샘플) | 2026-12-01-understand-anything |
| 코드베이스 지도·"지금 하는 일" 정리 | [[floorplan]] 스킬 절차 + 지도 | 해 봄(같은 7파일 샘플) | 2026-12-01-floorplan |
| estate 단위 이관 순서·묶음 정하기 | [[legacy-modernization-agents]] Estate Mission Control(결정적 그래프 + Louvain 클러스터 + carve score + 웨이브) | 문서로만(COBOL 대상, 구조 참고) | 2026-12-01-legacy-modernization-agents |
| 화면 의존성 그래프(간선마다 `file:line`) | [[legacy-modernization-agents]] estate 스캐너 방식을 JSP·JS에 | 아이디어 | 2026-12-01-legacy-modernization-agents |
| as-is 코드의 암묵 규칙 뽑기 | [[ecc]] `inherit-legacy-style`(`.ai-style-rules.md`) | 아이디어(파일만 읽음) | 2026-12-01-ecc |
| 소스 없는 as-is 번들·ASAR 조사 | [[rea]] `analyze-javascript-application`, `trace-application-feature` | 해 봄(직접 만든 Vite 번들, ASAR) | 2026-12-01-rea |
| 레거시 프론트엔드 결합도 진단 | [[archify]] `code-analysis prepare` | 아이디어(파이썬 7파일로만 해 봄) | 2026-12-01-archify |
| 이전 전 후보 뽑기 | [[modern-web-guidance]] `legacy-scan --json` | 해 봄(직접 만든 샘플) | 2026-12-01-modern-web-guidance-src |
| as-is 너비별 기록 | [[craft-anything]] `web_site_capture` (Clean room·Deep) | 해 봄(정적 목록 화면) | 2026-12-01-craft-anything |
| 현대화 계획 리뷰 | [[plannotator]] 계획 거절·버전 비교·승인 | 해 봄(예제 계획, 고친 계획은 직접 씀) | 2026-12-01-plannotator |
| 현대화 명세 리뷰(구현 전, 맥락 없는 리뷰어) | [[elephant-goldfish-model]] review-loop + as-is JSP `GoldfishContext` | 해 봄(합성 명세 40행, 2라운드) | 2026-12-01-elephant-goldfish-model |
| 화면별 숨은 결정을 스펙으로 남기기 | [[thinkrail]] 스펙 규칙(`submodule-design` + task-spec) | 아이디어(문서·코드로만) | 2026-12-01-thinkrail |
| 변환 전 근거 게이트·변환 후 이름 보존 점수 | [[legacy-modernization-agents]] strict gate(`dependency-evidence.json`) + parity(`procedures` 0.40·`dataFields` 0.25·`callTargets` 0.20·`sqlTables` 0.15) | 문서로만, FE 적용은 아이디어 | 2026-12-01-legacy-modernization-agents |
| 이관 목표·작업 트리·에이전트 배정 | [[paperclip]] 회사 목표 → 팀 목표 → 화면별 작업 | 구조만 해 봄(에이전트 실행 안 함) | 2026-12-01-paperclip |
| 화면 묶음별 스레드에 비교·이관 에이전트 | [[openagents]] | 아이디어(문서·코드로만, 셀프호스팅 전제) | 2026-12-01-openagents |
| to-be 디자인 규칙 패키지 | [[open-design]] `manifest.json` + `DESIGN.md` + `tokens.css` | 아이디어(문서·코드로만) | 2026-12-01-open-design |
| 화면 다시 만들기 | [[astryx]] | 해 봄(회원 관리 데모 화면) | 2026-12-01-astryx |
| 비교 절차·사내 컴포넌트 규칙을 팀 플러그인으로 | [[knowledge-work-plugins]] 형식(`screen-compare`, `component-rules`) | validate·details까지 해 봄 | 2026-12-01-knowledge-work-plugins |
| 버튼 상태 흐름 추적 | [[ecc]] `click-path-audit` | 아이디어(파일만 읽음) | 2026-12-01-ecc |
| to-be 화면 생성 지침(역할 파일) | [[agency-agents]] Frontend Developer | 1회 비교 해 봄(핵심 같음, 추가 줄 +45%) | 2026-12-01-agency-agents |
| to-be 코드 군더더기·의존성 줄이기 | [[ponytail]] 규칙·`/ponytail-audit` | 규칙은 1회 해 봄, audit은 아이디어 | 2026-12-01-ponytail |
| to-be 픽셀 비교·에이전트 재구현 | [[craft-anything]] `web_pixels_compare` / `rebuild` | 비교는 한 조각 해 봄, rebuild는 로그인 필요로 안 됨 | 2026-12-01-craft-anything |
| as-is/to-be 비교 | [[chrome-devtools-mcp]] `evaluate_script` 외 | 해 봄(데모 두 화면) | 2026-12-01-chrome-devtools-mcp |
| as-is/to-be 브라우저 QA 체크리스트 | [[ecc]] `browser-qa`(스모크·상호작용·3 breakpoint 시각 회귀·axe, SHIP 판정) | 아이디어(파일만 읽음) | 2026-12-01-ecc |
| 계산 로직(반올림·기간) 계약 검증 | [[truss]] 계약 + provider 둘(frame-check 구조) | 아이디어(`window_end`로만 해 봄) | 2026-12-01-truss |
| 에이전트에게 넘길 as-is HTML·빌드 로그 줄이기 | [[headroom]] `compress()`·프록시 | 해 봄(JSON은 행 보존, HTML 셀 값·빌드 원인 줄은 빠짐) | 2026-12-01-headroom |
| 비교 스크립트 가속 | [[fast-anything]] scan → port → verify | 해 봄(합성 스냅숏 160화면) | 2026-12-01-fast-anything |
| as-is/to-be 구조도 비교 | [[archify]] `compare architecture` | 스킬 예제로만 해 봄 | 2026-12-01-archify |
| to-be에서 잃은 링크·입력칸 검사 | [[hallmark]] `sloplint --before`/`--kept` | 아이디어(README) | 2026-12-01-hallmark |
| 앱 버전 비교 | [[rea]] `compare-application-versions` | ASAR로 해 봄, 웹 번들은 아이디어 | 2026-12-01-rea |
| 비교 테스트 구조 | [[a2ui]] e2e(YAML 시나리오 + Playwright) | 구조는 해 봄, 적용은 아이디어 | 2026-12-01-a2ui |
| 자연어 E2E 비슷한 점검 | [[page-agent]] `execute(문장)` + Playwright 판정 | 해 봄(작업 4개 2회) | 2026-12-01-page-agent |
| as-is/to-be API 비교 워크플로 | [[mastra]] `.parallel()` + 트레이스 | 아이디어 | 2026-12-01-mastra |
| 예외 화면 비교(빈 목록·오류·느린 응답을 두 화면에 똑같이 주기) | [[msw]] 같은 핸들러를 as-is·to-be에(서비스 워커는 XHR도 가로챔) | 데모로 해 봄(같은 Vite 서버의 XHR 흉내 as-is와 fetch to-be, 실제 레거시 서버는 미확인) | 2026-12-04-msw |
| as-is 동작을 회귀 테스트로 고정 | [[playwright-test]] 한 줄 요청으로 E2E 테스트 쓰기 | QA 실험대에서 해 봄(버그 4개 4/4, as-is 특성 테스트로는 아님) | 2026-12-04-playwright-test |
| 컴포넌트 기준 이미지 | [[astryx]] Storybook `globals` | 캡처는 해 봄, 비교 적용은 아이디어 | 2026-12-01-astryx |
| 컴포넌트 기준 이미지(로컬) | [[storybook]] 11 + Vitest `toMatchScreenshot`(스토리 `run()`으로 렌더) | 작게 해 봄(모달·버튼 여백 변화 799px 차이 검출), 같은 OS에서 기준 생성 필요 | 2026-12-04-storybook |
| 현대화 기간 자연어 도우미 | [[page-agent]] 스크립트 한 줄 | 해 봄(합성 데이터 데모 화면) | 2026-12-01-page-agent |
| to-be가 에이전트에게 어떻게 보이나 | [[page-agent]] `getBrowserState()` | LLM 없이 해 봄 | 2026-12-01-page-agent |
| to-be 디자인 회귀 검사 | [[impeccable]] `detect --viewport <WxH> <url>` | 아이디어(랜딩 페이지로만 해 봄) | 2026-12-01-impeccable |
| to-be PR 검토 | [[open-code-review]] `include`, 팀 규칙 | JSP include까지 해 봄, 나머지 아이디어 | 2026-12-01-open-code-review |
| 변환 프롬프트 회귀 테스트 | [[promptfoo]] 어서션(`not-contains` `$(` 등) | 아이디어(aria-label 프롬프트로만 해 봄) | 2026-12-01-promptfoo |
| as-is/to-be 설명 그림 | [[diagram-design]] IT current-state, Architecture delta | 아이디어 | 2026-12-01-diagram-design |
| 레거시 화면 흐름 그림 | [[archify]] sequence·workflow + 코드 근거 | 아이디어 | 2026-12-01-archify |
| 지난 결정 찾기 | [[qmd]] | 예시 회의록으로 해 봄 | 2026-12-01-qmd |
| 세션 사이 이관 규칙·결정 잇기 | [[agentmemory]] `memory_save`·`memory_recall` | 합성 세션으로 해 봄 | 2026-12-01-agentmemory |
| 이관 작업 세션 거슬러 찾기 | [[agentsview]] 검색·최근 편집 | 가짜 세션으로 해 봄 | 2026-12-01-agentsview |

## Onboarding the codebase

- 이전 전 온보딩: [[understand-anything]] /understand가 7파일 레거시 화면(JSP 포함)을 레이어 3·투어 6단계 그래프로 만들었고, 투어가 정적 index.html과 WEB-INF JSP 뷰의 중복 화면을 짚었다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- <script src>·전역 객체 기반 레거시 코드는 tree-sitter import 맵 0개, util.js 함수 0개(Util.x = function)로 보여 관계 엣지가 전부 LLM 판단이다. 그래프는 사람이 검토해야 한다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- [[understand-anything]] 증분 판단은 Util.formatAmount = function으로 함수를 더한 커밋을 SKIP(cosmetic)으로 분류했다. function 선언이면 PARTIAL_UPDATE. 네임스페이스 패턴 레거시에서는 --auto-update만 믿으면 그래프가 낡는다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- 대상 샘플은 [[modern-web-guidance]] 글의 2015년식 주문 관리 화면에 JSP 뷰를 더한 것이라 두 도구의 결과를 같은 코드로 볼 수 있다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) fan-in이 가장 높은 공통 JS(샘플에서는 `util.js`)로 이관 순서를 정한다. LLM이 만든 숫자라 표본 확인이 필요하다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) [[agency-agents]] Codebase Onboarding Engineer를 레거시 JSP 구조 정리에 쓰되 `tools`를 좁히고 기본 Explore와 먼저 비교한다. 돌려 보지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[floorplan]]으로 같은 7파일 샘플을 지도로 만들었다. 스캐너가 찾은 연결은 0개였고 지도의 연결 12개는 에이전트가 적었다. UA와의 비교는 [[code-understanding]]. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (해 봄) Floorplan의 "코드가 지금 하는 일을 쓰라" 설명 규칙을 따르면 레거시 화면의 빈 껍데기(저장 코드 없는 배송지 폼, 40% 고정 업로드 막대, 처리 코드 없는 로그인 창, 쓰지 않는 헬퍼·라이브러리, 듣는 곳 없는 커스텀 이벤트)가 지도 설명에 남는다. 이관 범위("옮길 기능 / 버릴 껍데기") 초안으로 쓸 수 있다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- 샘플의 다시 로그인 `<dialog>` 폼은 처리 코드가 없어 제출하면 브라우저 기본 GET으로 `index.html?userid=…&password=…`가 된다(headless로 가짜 값 확인). 이관 때 핸들러 없는 폼이 비밀번호를 주소에 싣는지 확인할 항목이다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) to-be 앱(Next.js·React Router + API)은 [[floorplan]]이 화면→요청→서버 라우트를 스스로 잇고 Screens·Health를 보여 주므로, as-is 화면 목록과 나란히 놓고 빠진 요청이나 로그인 없는 엔드포인트를 찾는 데 쓴다. [source: 2026-12-01-floorplan | as-of: 2026-12-01]
- (아이디어) [[ecc]] 스킬 `inherit-legacy-style`로 as-is 코드의 암묵 규칙을 `.ai-style-rules.md`(Golden Files, 이름·상태 규칙, DONTs)로 뽑아 to-be 에이전트가 따르게 한다. 실행 안 함. [source: 2026-12-01-ecc | as-of: 2026-12-01]

- [[legacy-modernization-agents]]는 의존성 간선을 LLM이 아니라 파서(cobol-rekt)와 정규식 스캐너가 만들고 간선마다 `file:line`을 남긴다. 이름이 `DependencyMapperAgent`인 에이전트도 모델에게는 "advisory commentary"만 받는다. LLM 판단 엣지를 사람이 검토해야 했던 [[understand-anything]]과 반대 설계다(코드로만 확인). [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) JSP·jQuery 화면 의존성 그래프를 스캐너로 만든다: `<%@ include %>`, `<jsp:include>`, `<script src>`, `$.ajax`·`fetch` URL, form `action`, `location.href`, 공통 함수 호출을 간선으로, 간선마다 `file:line`. 같은 저장 API는 강하게(Starforge `call` 3, `sharedTableWrite` 2처럼), 같은 공통 JS만 쓰면 약하게(`sharedCopybook` 0.25처럼) 묶고 `util.js`·`common.jsp` 허브는 0번 웨이브. 해 보지 않았다. [[legacy-modernization-agents]] [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]

일반 정리는 [[code-understanding]]에 있다.

## Investigating bundles without source

- 소스를 잃은 as-is 번들 조사: [[rea]] `analyze-javascript-application`으로 직접 만든 Vite 8 번들(소스맵 없음)에서 메뉴에 없는 `/admin/audit-log`까지 라우트 7개를 중첩 경로로 복원했다. 소스맵이 남아 있으면 원본 파일 39개(앱 7, node_modules 32)와 해시를 얻는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 단일 번들에서는 `fetch`·WebSocket 주소가 빠졌고 vendor 청크를 나눈 빌드에서만 나왔다. 아는 주소는 `trace-application-feature` 문자열 시드로 따로 찾는다. 실제 레거시 번들(webpack, jQuery)에는 해 보지 않았다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 버전 비교: [[rea]] `compare-application-versions`는 ASAR 0.1.0→0.2.0에서 IPC 채널 추가·삭제, 노출 API 멤버, 패키지 버전 변화를 짚었지만 두 줄 변경에 added 32·removed 32가 나와 채널·멤버 단위로 걸러야 했다. (아이디어) 웹 번들 as-is/to-be 비교로 빠진 라우트·API를 찾는다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- 책임 있는 사용: [[rea]] `DISCLAIMER.md`는 소유했거나 분석 권한이 있는 소프트웨어만 대상으로 하고 DRM·라이선스 우회, 독점 코드·자산 복제를 지원하지 않는다. 현대화에서도 회사 소유이고 분석이 허락된 번들에만 쓴다. [source: 2026-12-01-rea | as-of: 2026-12-01]
- (아이디어) [[archify]] Code Analysis(`code-analysis prepare`, 서버 없음)로 레거시 프론트엔드의 결합도·복잡도를 먼저 본다. README상 JS/TS와 Java를 지원하고, 이번에는 파이썬 7개 파일만 0.8초에 돌렸다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Scanning the as-is

- `legacy-scan --json`은 as-is HTML·JS·CSS에서 "브라우저 기본 기능으로 바꿀 자리"를 파일·줄 단위로 뽑아 to-be의 "네이티브로" 체크리스트로 쓸 수 있다. 직접 만든 2015년식 샘플에서 27건(가이드 19개)이었다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 정적 스캐너 `legacy-scan`은 `XMLHttpRequest`, `var`, jQuery 자체, head 동기 script, float·clearfix, 일반 vendor prefix, div 커스텀 모달을 잡지 않는다(규칙 없음). 0건이 안전하다는 뜻이 아니다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- JSP·ERB·cshtml 같은 서버 템플릿은 스캔 대상이 아니다(`.jsp`로 복사한 같은 마크업이 0건). JSP 화면은 분리된 .js·.css만 검사된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (아이디어) JSP는 렌더링된 HTML을 저장해서 스캔하는 방법이 있다. 직접 해 보지 않았다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `legacy-scan`은 결과가 있어도 종료 코드 0이라, CI에서 막으려면 JSON의 `totalFindings`를 읽는 스크립트가 필요하다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]

## Recording the as-is

- as-is 기록: [[craft-anything]] `web_site_capture`가 Fieldbook 목록 화면을 1440·768·390px 전체 페이지 스크린샷과 `capture.json`(디자인 토큰, 너비별 패딩·배치, 요소 위치 outline 79개)·`README.md`로 4.5초에 남겼다. Deep은 브레이크포인트(700px, 1100px), 실패 요청(favicon 404), `page.html`까지 더했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- Clean room 캡처에는 브레이크포인트와 로드 오류가 없어, as-is 기록이 목적이면 Deep이 더 쓸모 있었다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (아이디어) `capture.json`의 `design` 값을 to-be [[design-systems]] 토큰에 대응시켜 빠지거나 새로 생긴 값을 찾는다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- (추정) JSP 같은 서버 렌더링 화면도 브라우저로 여는 방식이라 같은 도구로 캡처될 것이다. 로그인이 필요한 사내 화면은 보이는 창에서 로그인하는 `web_site_sign_in`이 필요하다. 둘 다 확인하지 않았다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]

## Reviewing the plan

- 계획 단계 점검: [[plannotator]]로 `userList.jsp` → React 계획의 as-is 동작 누락(서버 HTML을 `dangerouslySetInnerHTML`로 출력, 관리자 권한 체크 제거, 같은 작업에서 레거시 JSP·Action 삭제)에 줄 단위 주석을 달아 거절했다. 에이전트에게는 "(line 11) Feedback on: …" 형식으로 위치가 분명하게 간다. 고친 계획은 직접 써서 넣었다(실제 에이전트 수정 아님). [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- (아이디어) [[plannotator]] `annotate http://localhost:<port>`(README: 로컬 프록시로 실제 화면, hot reload 유지)로 to-be 화면에 바로 주석을 달아 as-is와의 차이를 에이전트에게 넘긴다. 해 보지 않았다. [source: 2026-12-01-plannotator | as-of: 2026-12-01]
- 명세 단계 도구로 [[elephant-goldfish-model]]: as-is JSP를 GoldfishContext로 넘기자 "as-is와 같게"에 묻힌 엑셀 권한(MANAGER), 서버 기간 검증(400), 세션 상태 복원 빈틈 3/3을 1라운드에서 짚었다. 2라운드는 1라운드 수정 안의 틀린 근거(sessionStorage)와 재조회 버그, 92/93일 경계, `size` 파라미터로 엑셀 권한 우회를 찾았다. 서버 코드(Action·SQL)까지 넣어야 경계·정렬 지적을 확정할 수 있다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) 명세 빈틈은 Goldfish 리뷰로 먼저 줄이고 사람은 [[plannotator]]로 남은 결정에 집중한다. 팀 현대화 체크리스트(권한, 출력 이스케이프, 기간 검증 경계, 목록 상태 복원, 레거시 URL)를 커스텀 기준 파일로 넘긴다. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- (아이디어) [[thinkrail]]의 스펙 규칙만 들여와 화면마다 `submodule-design` 스펙에 as-is 숨은 결정(권한, 서버 검증, 상태 복원)을 적고 이관 작업마다 task-spec을 열어 `done`으로 닫는다. Claude Code에는 `spec_*` 도구가 없으니 규칙과 파일 모양만 빌리고, 끊긴 링크·중복 id 검사는 작은 스크립트로. 해 보지 않음. [[spec-driven-development]] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- 변환 전 사람 검토 자리: [[legacy-modernization-agents]]는 문서에 따르면 시작 전 실제 프롬프트 템플릿을 보여 주는 확인 창(편집하면 시작 취소)과 `--dry-run`(모델 없이 선택 확인)을 둔다. [[plannotator]]의 계획 리뷰와 같은 자리다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- 스펙 단계 질문: [[addyosmani-agent-skills]] `/spec-driven-development` 세션의 질문 5개 가운데 둘이 예제 README의 "레거시 주문관리 화면을 React로 옮기는 중"을 보고 레거시의 [조회] 버튼 방식과 기본 기간("최근 1개월")을 물었다(하위 세션 흉내 1회). 게이트 비교는 [[spec-driven-development]]. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]

## Rebuilding screens

- 레거시 "조회 조건 → 조회 버튼 → 그리드 → 수정 팝업" 화면을 Astryx 컴포넌트만으로 `App.tsx` 266줄에 옮겼다. 정렬, 페이지 이동, 상태 배지, 다이얼로그를 직접 만들지 않았다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- 엑셀식 그리드 편집(셀 편집, 행 추가·삭제)은 확인하지 못했다. to-be 요구에 있으면 따로 봐야 한다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- (아이디어) to-be 화면의 컴포넌트 단위 기준 이미지를 Storybook `globals`로 고정해 headless로 남기고 as-is/to-be 비교에 쓴다. [source: 2026-12-01-astryx | as-of: 2026-12-01]
- [[craft-anything]] `rebuild`는 코딩 에이전트에게 새 프로젝트를 만들게 하고 세 너비에서 비교하는 루프다. 코딩 에이전트 로그인이 필요해 Study 전에 멈췄다. 공식 Build·Check 루프는 확인하지 못했다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 작은 React to-be 화면(사내 Button·Input 있음)에서 규칙 없는 Claude Opus 5.5 세션도 날짜 선택기를 `<Input type="date">`, 확인 모달을 네이티브 `<dialog>`로 짰다(새 의존성 0). [[ponytail]] 규칙을 붙인 쪽은 같은 선택에 코드만 절반쯤이었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) [[hallmark]] App screens 갈래(`sloplint --scope app`: 컨트롤 32~40px, 표 우선, 로딩·비었음·오류·채움 네 상태)로 to-be 관리 화면을 검사한다. 문서만 읽었다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- 레거시 회원관리 화면을 React로 옮기는 설정의 예제에서, 규칙 없는 Claude Opus 5.5 세션도 정렬 표를 네이티브 `<table>` + `<th scope="col">` 안 `<button>` + `aria-sort` + `role="status"` 정렬 안내로 짰고 axe 위반 0건이었다. [[agency-agents]] Frontend Developer 페르소나는 핵심을 바꾸지 않았고 행 머리글·스크롤 상자·검색어 지우기 버튼을 더했다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- 두 세션 모두 등급 열에 가나다순 대신 `GRADE_RANK`(일반<실버<골드<VIP)를 짐작해 넣고 확인을 요청했다. (아이디어) 페르소나 파일보다 모델이 모르는 사내 사실(컴포넌트 이름, 등급 순서)을 [[agents-md]]에 적는 편이 쓸모 있다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- (아이디어) [[ecc]] `click-path-audit`(스토어 액션 `sets`/`resets` 지도, 여섯 패턴)으로 옮긴 화면의 버튼 상태 흐름을 추적한다. 실행 안 함. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- [[legacy-modernization-agents]] 문서에 따르면 Bank-of-Z에서 업무 규칙 요약을 받은 변환기가 문단을 다 옮기지 않고 오류·abend 처리를 빠뜨려, 요약 주입(`--reuse-re`)을 기본으로 끄고 원문 → 파서 사실 순으로 우선한다. (아이디어) 화면 변환 에이전트에도 규칙 요약만 주지 말고 JSP·JS 원문을 함께 준다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) to-be 디자인 규칙을 [[open-design]] 패키지 모양(`manifest.json`, `DESIGN.md`, `tokens.css`, `USAGE.md`)으로 적어 에이전트가 그 토큰으로만 시안을 만들게 한다. Open Design에는 code-migration용 원자(`code-import`, `design-extract`, `token-map`, `diff-review`)가 있지만 README 로드맵의 "Refresh-existing-codebase plugin"은 미완료다(문서). [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[gpui-kit]]·[[gpui-ce]]의 웹 빌드는 `<canvas>` 한 장이라 headless 브라우저의 DOM 요약 기반 as-is/to-be 비교가 안을 보지 못한다. 레거시 웹 화면 이관 대상 스택으로는 맞지 않는다는 판단(아이디어 수준, 문서로만). [source: 2026-12-01-gpui | as-of: 2026-12-01]
- (아이디어) [[karpathy-skills]]의 Surgical Changes("상관없는 죽은 코드는 지우지 말고 알려라")는 as-is 화면을 옮길 때 옛 코드를 함부로 정리하지 않게 해 as-is/to-be 비교를 쉽게 한다. 과제 3의 안 쓰는 함수 함정에서 `CLAUDE.md` 세션이 지우지 않고 알렸다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 공식 마켓의 [[claude-plugins-official]] `code-modernization`(v1.2.0, 명령 13, 에이전트 8): `/code-modernization:modernize` → preflight → assess → map → extract-rules(Given/When/Then, `file:line` 인용, 두 번째 에이전트가 재확인) → … → verify("새 코드가 옛 코드처럼 동작한다는 증명")를 거쳐 `analysis/<name>/REPORT.html` 한 장을 낸다. README에 따르면 레거시 소스는 고치지 않고 `analysis/`·`modernized/`에만 쓴다. 훅 5종이 `telemetry.sh`로 숫자 사용 통계를 보낸다(끄기 `CODE_MODERNIZATION_TELEMETRY=0` 또는 `DISABLE_TELEMETRY=1`). 열어 보기만 했고 실행하지 않았다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- to-be 화면을 shadcn으로 옮길 때 [[shadcn-skills]]를 프로젝트에 넣어 두면 레지스트리의 현재 컴포넌트(Base UI, `cn`)를 받고, 스킬 없는 세션은 기억 속 `new-york`·Radix를 썼다(1회). Tailwind·별칭은 미리 붙여 두는 편이 낫다. shadcn+Radix 화면은 `migrate-radix-to-base`로 컴포넌트 하나씩 옮기고 커밋·`.migration/` 보고서로 리뷰할 수 있다(작게 해 봄, 팀이 바꾼 폭 448px 보존). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 학습 데이터보다 새 라이브러리 메이저로 옮길 때: [[tanstack-intent]]처럼 이전 스킬(`migrate-v8-to-v9`)을 싣는 패키지면 `intent list`로 어떤 스킬이 들어왔는지 먼저 본다. TanStack Table v9 과제에서는 세 세션 모두 v9 API를 썼고 스킬을 읽은 두 세션이 첫 편집까지 45초쯤 빨랐다(각 1회). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- (아이디어) NgModule 시절 Angular 화면 정리에는 [[angular-skills]] `migrations.md`의 공식 schematic 순서(`ng generate @angular/core:control-flow`, `signal-input-migration`, `inject`, `standalone` 세 단계, 단계마다 빌드 확인)를 에이전트에게 따르게 할 수 있다. 이번에는 새 v22 앱만 돌렸다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 버전을 일부러 묶어 둔 현대화 프로젝트의 의존성 올리기: [[antfu-skills]] `antfu-upgrade-deps`는 고정 버전 규칙(`-l`), changelog 확인, `--ignore-scripts` 설치, dedupe, 빌드 전후 비교, 안 한 단계 밝히기까지 했다(147.8초, 72,744토큰, 1회, 스킬 없는 비교는 없음). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Comparing as-is and to-be

- as-is/to-be 화면 비교에 [[chrome-devtools-mcp]]를 써 봤다. `evaluate_script`로 버튼·컬럼·행 수를 읽고 콘솔 에러와 실패 요청을 모아, to-be에서 빠진 버튼 2개, 빠진 컬럼 1개, 행 수 3 대 0, 에러 4건, 실패 요청 2건을 9초 만에 뽑았다. 비교 로직은 직접 쓴 스크립트였다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 반복 시나리오 비교는 Playwright 스크립트가 더 빠르고 재현하기 쉽다. 에이전트용 DevTools 도구는 차이를 찾은 뒤 원인(콘솔, 응답 본문, CSS)을 파고들 때 맞다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 정해진 시나리오를 반복 비교하는 일은 Playwright 스크립트가 [[chrome-devtools-mcp]]보다 빠르고 재현하기 쉽다. 이 글의 데모 화면 캡처도 Playwright 1.63.0으로 찍었다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- (아이디어) 로그인이 필요한 실제 업무 화면은 `--userDataDir`나 `--browserUrl`로 비교할 수 있을 것이다. 해 보지 않았다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01]
- 해 봄(적용은 아이디어): [[a2ui]] e2e는 같은 YAML 시나리오를 React 셸과 Lit 셸에서 재생하고 Playwright가 `expectViewTree`(화면 트리)와 `expectOutbound`(나가는 액션)로 비교한다. "같은 입력을 두 구현에 넣고 화면과 나가는 요청을 비교하는" 검증 도구의 참고 패턴이다. [source: 2026-12-01-a2ui | as-of: 2026-12-01]
- to-be 비교: [[craft-anything]] `web_pixels_compare`(`common_area: true`, `tolerance: 24`)로 직접 다시 만든 헤더·필터 바를 원본과 비교하니 900px 전체 기준 평균 99.3, 섹션만 잘라 평균 98.0((layout + detail) × 50). 짧은 페이지는 빈 영역이 점수를 올리니 비교 영역을 잘라야 한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 같은 테스트 데이터로 두 화면을 띄우는 준비가 먼저다. (아이디어) 빠진 버튼·컬럼 같은 구조 차이는 두 `capture.json` outline을 비교한다. [source: 2026-12-01-craft-anything | as-of: 2026-12-01]
- 자연어 E2E 비슷한 점검: Playwright가 [[page-agent]]의 `execute(문장)`을 부르고 DOM으로 판정하는 방식으로 작업 4개를 두 번 돌려 단계 수·행동·최종 DOM이 같았다. 느리고(폼 70초) LLM 비용이 들어 확정 시나리오는 Playwright 스크립트가 낫다. as-is/to-be에 같은 문장을 돌려 결과 DOM을 비교하는 건 아이디어. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- to-be 화면 점검: [[page-agent]]의 `pageController.getBrowserState()`는 LLM 없이 화면이 에이전트에게 어떻게 보이는지(번호 없는 메뉴, 숫자가 사라지는 캔버스, 입력값이 안 보이는 폼)를 보여 준다. 현대화 체크 항목 후보. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- (아이디어) [[impeccable]] `detect --viewport <WxH> <url>`로 to-be 화면을 여러 폭에서 검사해 low-contrast, tiny-text, text-overflow 회귀를 as-is/to-be 비교 옆에 숫자로 남긴다. 관리 화면은 Operate 모드라 기준이 다르다. [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- as-is/to-be 화면 텍스트 스냅숏(화면 160개, 행 600~1,200)의 줄 단위 LCS diff 스크립트를 [[fast-anything]]으로 Rust 포트해 1.78s → 222ms(8.1배)로 줄였다. 같은 줄 번호 요령을 JS에만 적용해도 0.30s(6배)였다. 합성 데이터 예제다. [source: 2026-12-01-fast-anything | as-of: 2026-12-01]
- [[archify]]의 `compare architecture <base.json> <head.json>`(Architecture Delta)는 as-is/to-be 구조도의 추가·삭제·변경·이동을 세고 Before / Delta / After 화면을 만든다. 스킬 예제로 0.65초, 컴포넌트 추가 1·변경 1·삭제 1·이동 1, 연결 추가 1·변경 2·삭제 1·경로 변경 1. 런타임 영향이나 위험은 추론하지 않는다고 스스로 밝힌다. 우리 화면으로는 해 보지 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- (아이디어) [[hallmark]] `sloplint --before`가 원래 페이지의 링크·입력칸·핸들러·제목을 `.hallmark/before.json`에 기록하고 `--kept`가 to-be에서 하나라도 빠지면 실패시킨다(README, 실행 안 함). "옮기다 잃은 버튼" 검사로 쓸 만하다. [source: 2026-12-01-hallmark | as-of: 2026-12-01]
- (아이디어) [[mastra]] 워크플로의 `.parallel()`로 같은 입력을 as-is/to-be API에 보내 비교하는 단계를 만들면 실행마다 스팬 단위 입출력이 트레이스로 남는다. 시험하지 않았다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- as-is 주문목록 화면 HTML(250행 그리드, 133KB)을 [[headroom]] `compress()`로 줄이면 49,678 → 27,740토큰(44.2%)이지만 긴 행마다 가운데를 생략해 주문일자·주문자·결제금액이 모두 빠졌다(`2026.11.03` 250번 → 0번). 조회 조건·컬럼 구성 질문에는 충분하고 셀 값 비교에는 쓸 수 없다. (아이디어) 값 비교는 그리드를 JSON 배열로 뽑아 넘긴다([[context-compression]]). [source: 2026-12-01-headroom | as-of: 2026-12-01]
- 에이전트에게 as-is HTML·빌드·E2E 로그를 넘길 때 [[headroom]]은 JSON은 잘 줄이고 이상 행을 남겼지만, Vite 빌드 로그에서는 원인 줄(`"formatKRW" is not exported by …`)이 빠지고 tsc 에러 24개 중 8개가 hash 없이 사라졌다. 무엇이 빠지는지 먼저 본다. [source: 2026-12-01-headroom | as-of: 2026-12-01]
- (아이디어) [[ecc]] `browser-qa`(스모크·상호작용·3 breakpoint 시각 회귀·axe, SHIP 판정) 네 단계를 as-is/to-be 비교 체크리스트로 쓴다. 기준 이미지가 없으면 INCONCLUSIVE라고 적는다. 실행 안 함. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- (아이디어) [[truss]] frame-check에는 같은 계약을 지키는 provider가 둘 있다. as-is 계산 로직(금액 반올림, 기간 계산)의 약속을 계약으로 적고 to-be 구현이 같은 계약을 만족하는지 컴파일러로 확인하는 구조로 쓸 수 있다. 화면은 옮길 수 없고 계산 로직 한정, 실험 수준이다. 직접 해 본 것은 가상 스크롤 행 범위 함수 `window_end`에 계약을 붙이고 버그 5개가 막히는 것까지다. [source: 2026-12-01-truss | as-of: 2026-12-01]
- (아이디어) [[legacy-modernization-agents]] parity 설계를 화면에 옮긴다. 축은 input `name`, 버튼·액션, 호출 API 경로, 검증 메시지. 주석에만 남은 이름은 반점, 한 축 전체 손실은 점수와 무관하게 실패(Starforge: 모든 CALL을 잃어도 가중 0.80이라 0.75를 넘는 문제 때문), 별도 종료 코드로 CI 차단. [[hallmark]] `--before`/`--kept`와 같은 생각이다. [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- [[legacy-modernization-agents]]에는 테스트 생성 에이전트가 없고(`IUnitTestAgent` 인터페이스만), 문서는 "같은 소스에서 모델이 추론한 기대값은 독립된 증거가 아니다"라고 한다. (아이디어) to-be 테스트 기대값은 as-is 기록(Playwright 시나리오, 요청·응답)에서 가져오고 AI가 짠 테스트는 회귀용으로만 쓴다. [[llm-evals]] [source: 2026-12-01-legacy-modernization-agents | as-of: 2026-12-01]
- (아이디어) [[nvdriver]]의 녹화·재생 검증을 화면 비교로 옮긴다. 원래 드라이버의 `ioctl`을 `LD_PRELOAD` shim으로 JSONL에 녹화해 핸들 같은 가변 값을 뺀 황금 기록(`golden`)으로 줄이고, 새 구현에서 같은 작업을 재생해 단계별로 맞대며, 받아들인 차이는 `known-gaps.tsv`·baseline에 적되 새 차이가 생겨도, 고쳐져서 낡은 항목이 남아도 실패해 목록이 줄어들기만 하게 한다(`docs/REPLAY_TESTING.md`, 문서로만). 화면에서는 as-is 네트워크 요청·응답과 DOM 요약을 황금 기록으로, 허용한 차이 목록을 게이트로 쓸 수 있다. 해 보지 않았다. [source: 2026-12-02-nvdriver | as-of: 2026-12-02]

- 같은 서버에 스킬과 도구 싣기(해 봄, 프로토콜 수준): [[skills-over-mcp]] 실험 서버는 as-is/to-be 화면 비교 체크리스트 스킬(파일 2개)과 도구 `compare_dom_summary`를 함께 내고, `server/discover` → `skills/list` → `resources/read` → `tools/call`이 한 연결로 돌았다(193ms). Claude Code에서 부르는 것은 하지 않았다. 사내 서버로 내려면 관리자가 `disableDirectMcpSkills: false`로 켜야 한다(문서). [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- (아이디어) [[code-mode]]: as-is/to-be 화면의 요청 목록을 스크립트 안에서 맞대고 다른 줄만 모델에 받는다. 데모에서 같은 MCP 호출 18번의 마지막 컨텍스트가 12,800 → 1,845토큰이었다(가짜 DevTools 서버). 쓰기 도구를 섞으면 실패한 스크립트 앞의 호출이 남는다([[cautions-low]] 244번). [source: 2026-12-02-code-mode | as-of: 2026-12-02]
- (아이디어) [[gstack]] `/qa-only`("NEVER fix anything")로 to-be 화면에 as-is와 같은 조작을 하고 체크포인트 JSON·스크린샷을 증거로 남긴다. 실제로 돌린 `/qa`는 확인할 계약(C1–C9)을 먼저 적고 프로브마다 새 페이지에서 재현했다(심은 버그 2/2). [source: 2026-12-04-gstack | as-of: 2026-12-04]
- to-be 화면 품질 시험([[emilkowalski-skills]], 해 봄): `fix-layout-shift`는 느린 4G·캐시 끔·390px·1440px로 레이아웃 밀림을 재고 고친다(늦게 오는 공지·건수 줄을 넣은 앱에서 CLS 휴대폰 0.0929 → 0). 다만 확인 없이 배치를 바꾸니 `audit only`로 부르고 diff를 본다([[cautions-low-2]] 368번). `break-ui`는 최악 픽스처와 개발 전용 전환기로 12건을 찾았다(요약 API가 `{}`면 흰 화면). [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- (아이디어) to-be 화면 "UI 한 번 봐 줘"를 코드만 읽는 리뷰 스킬에 맡기면 세부(포커스, 대비, 즉시 취소)는 맞히지만 렌더링해야 보이는 넘침을 놓친다([[vercel-agent-skills]] web-design-guidelines가 390px 넘침 세 건을 모두 놓침). 리뷰 뒤 headless 너비별 확인을 붙인다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- (아이디어) [[playwright-skill]]처럼 결과물이 스크립트인 브라우저 스킬은 as-is/to-be에 같은 시나리오를 돌려 행 수·합계·모달 문구를 뽑는 비교 스크립트를 에이전트에게 짜게 하는 데 맞다. 대화형 도구([[playwright-cli]], [[chrome-devtools-mcp]])보다 다시 돌리기 쉽다. 해 보지 않았다. [source: 2026-12-04-playwright-skill | as-of: 2026-12-04]
- as-is·to-be에 같은 응답을 주는 API 목킹: [[msw]] 같은 핸들러로 XHR 흉내 as-is와 fetch to-be를 열자 행·주문번호는 같고 빈 목록·오류 안내만 달랐다(같은 Vite 서버의 데모, 실제 레거시 서버는 확인 안 함). 서비스 워커는 XHR도 가로채지만 같은 출처 제약이 있다. 브라우저 도구의 네트워크 기록에는 MSW 응답이 서비스 워커 응답(`from_service_worker=True`)으로 남는다. [source: 2026-12-04-msw | as-of: 2026-12-04]
- 컴포넌트 단위 기준 이미지를 로컬에서: [[storybook]] 11 + Vitest `toMatchScreenshot`과 CSF Factories `Story.run()`으로 버튼 여백 변화(799px 차이)를 잡았다(작게 1회). Chromatic 같은 서비스는 계정이 필요해 보지 않았다. [source: 2026-12-04-storybook | as-of: 2026-12-04]
- as-is 동작을 테스트로 고정하는 쪽은 [[playwright-test]]: 에이전트에게 "E2E 테스트를 써 줘" 한 줄을 주자 테스트 21개가 버그 하나씩 넣은 앱 4벌을 모두 잡았다(1회). 테스트가 "해야 하는 동작"을 적어 지금 동작에 맞추지 않았으니, as-is 특성 테스트로 쓰려면 기대값을 as-is 기록에서 준다. 테스트 에이전트 healer의 `test.fixme()` 반영은 사람이 고른다([[cautions-medium-2]] 178번). [source: 2026-12-04-playwright-test | as-of: 2026-12-04]

## In-page assistants

- 현대화 기간 도우미: [[page-agent]]를 스크립트 한 줄로 레거시 스타일 관리 화면(표 레이아웃, `onclick` 버튼, `th` 라벨, `confirm()`)에 붙여 검색(3단계 19.5초), 두 번째 행 열기(2단계 12.5초), 8개 값 등록 폼(10단계 70.7초)을 화면 코드 수정 없이 해냈다. 합성 데이터 데모 화면에서만 했다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 레거시 패턴별 한계: 조회 버튼이 폼을 서버로 제출해 페이지 전체를 다시 그리는 JSP식 화면에서는 [[page-agent]]의 실행 환경이 사라져 작업이 끊겼다(`Execution context was destroyed`, 새 에이전트 history 0). 캔버스 차트는 읽지 못했고, 네이티브 `alert`/`confirm`은 보지 못하며, `onclick`도 pointer 커서도 없는 `div` 메뉴는 번호를 받지 못했다. `label` 없이 `th`에 적은 입력칸 이름은 위치로 대응됐다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 서버가 `value="…"`로 기존 값을 채우는 JSP 수정 화면이라면 그 값(비밀번호 칸 포함)이 [[page-agent]]의 LLM 요청에 실린다. 사람이 입력한 값은 실리지 않는다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- 쓸 조건: 조회·저장이 페이지를 새로 그리지 않을 것, 위험 버튼 숨기기(`data-page-agent-not-interactive`), 자기 LLM 엔드포인트. 주의점은 [[cautions]]에 있다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]

## Reviewing to-be PRs

- [[open-code-review]]는 `.jsp`를 기본으로 `unsupported_ext`로 빼지만, `.opencodereview/rule.json`에 `"include": ["**/*.jsp"]`를 넣자 `Files (0 reviewable / 1 total)`가 `Files (2 reviewable / 2 total)`이 됐다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) 레거시 JSP는 `include`로 넣고 to-be 경로에 "as-is 입력 검증·권한 체크를 빠뜨리지 말 것" 같은 규칙을 붙이고, 요구사항은 `--background-file`로 넘긴다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- (아이디어) diff가 없는 레거시 폴더는 `ocr scan --path`로 파일 전체를 훑는다. 키가 필요해 실행하지 않았다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- [[modern-web-guidance]] `legacy-scan`은 에이전트가 짠 to-be 코드의 PR 전 점검에도 맞다는 것이 원문의 판단이다(IME Enter, `:invalid`, `::-webkit-scrollbar`, dialog 바깥 클릭을 찾음). [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- (아이디어) to-be PR 리뷰에 [[understand-anything]] `/understand-diff`와 대시보드 Diff 토글로 영향 범위를 본다. 실행하지 않았다. [source: 2026-12-01-understand-anything | as-of: 2026-12-01]
- (아이디어) to-be 레포에서 [[ponytail]]의 `/ponytail-audit`로 "플랫폼이 이미 하는 일을 하는 의존성"(날짜·모달 라이브러리 등)을 `Lean: -<N> lines, -<M> dependencies possible.`로 뽑고, [[modern-web-guidance]]의 `legacy-scan` 결과와 나란히 본다. audit은 실행하지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) 레거시 jQuery 코드를 바닐라 JS·React로 옮기는 프롬프트를 [[promptfoo]]로 회귀 테스트한다: `not-contains` `$(`, `contains`/`regex`로 `addEventListener`·`classList`, `javascript` 어서션에서 파서로 문법 확인. 만들어 보지 않았다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- (아이디어) [[agency-agents]] Accessibility Auditor·Section 508 Accessibility Specialist를 `tools: Read, Grep, Glob`로 좁혀 to-be 화면 리뷰어로 두고 headless 확인 + axe와 함께 쓴다. 돌려 보지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- as-is/to-be 화면 비교 절차와 사내 컴포넌트 규칙을 Claude 플러그인(스킬 2개: 명령형 `screen-compare`, `user-invocable: false` `component-rules`)으로 묶는 예제가 `claude plugin validate`를 통과했다(Always-on ~93 토큰). [[knowledge-work-plugins]] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- to-be 화면 PR에 engineering code-review + design accessibility-review를 합성 입력으로 돌려 봤다(8/8, axe 위반 4종 포함). code-review에 접근성 축을 더하고 accessibility-review의 WCAG 수준을 바로잡아 팀 버전으로 쓴다. [[knowledge-work-plugins]] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]

## Explaining with diagrams

- (아이디어) [[diagram-design]]의 IT current-state와 Architecture delta(Before/After 구조와 바뀐 점 목록) 타입으로 as-is/to-be 설명 그림을 만든다. 그려 보지 않았다. [source: 2026-12-01-diagram-design | as-of: 2026-12-01]
- (아이디어) [[archify]] sequence로 레거시 화면의 "저장 버튼 → 화면 스크립트 → 서버 API → DB → 다음 화면" 흐름을 그리고 레거시 코드 줄 범위를 근거로 단다. 화면 이동이 많으면 workflow 타입. 해 보지 않았다. [source: 2026-12-01-archify | as-of: 2026-12-01]
- 무엇으로 그릴지: 자주 고치는 문서 그림은 [[mermaid]]나 diagram-design, 눌러 보며 읽는 코드 기반 구조도는 archify로 나눠 쓰자는 것이 archify 글의 결론이다. [source: 2026-12-01-archify | as-of: 2026-12-01]

## Finding past notes

- 현대화 화면 비교 기록 찾기(예시 회의록만): [[qmd]]에 "날짜 표기가 예전 화면과 다름"으로 물으니 화면 이관 리뷰 메모가 1위였다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- (아이디어) as-is/to-be 비교 결과, 이관 규칙, 화면 명세를 마크다운으로 모아 기억나는 대로 찾는다. 화면 ID나 컴포넌트 이름은 키워드 `search`가 더 정확하다. [source: 2026-12-01-qmd | as-of: 2026-12-01]
- 합성 세션 3개(주문 목록 이관, 로그인 풀림, 그리드 성능)를 넣은 [[agentmemory]]에 "날짜 표기"를 물으니 `memory_save`로 저장한 이관 규칙(yyyy.MM.dd)과 그 세션 프롬프트가 같이 나왔다. [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- (아이디어) Claude Code와 Codex를 같은 agentmemory 서버에 붙여 한쪽에서 정한 이관 규칙(날짜 형식, 조회 버튼 위치, 공통 함수 이름)을 다른 쪽이 `memory_recall`로 꺼내고, 리플레이로 to-be 작업 순서를 검토한다. qmd는 이미 쓴 명세·회의록, agentmemory는 문서로 남지 않은 세션 결정을 맡는다([[agent-memory]]). [source: 2026-12-01-agentmemory | as-of: 2026-12-01]
- [[agentsview]]로 가짜 세션에서 컴포넌트 이름(`OrderGrid`)을 검색하고 최근 편집 탭에서 그 파일을 고친 세션으로 갔다. (아이디어) 화면 이관을 여러 에이전트에 나눠 맡길 때 화면 ID·컴포넌트 이름으로 as-is/to-be 변경 이유를 거슬러 찾는다. [source: 2026-12-01-agentsview | as-of: 2026-12-01]

## Korean IME Enter

- 한글 등 CJK 입력 중 Enter 처리는 `event.isComposing` 또는 `event.keyCode === 229`를 확인해야 한다. `e.key === 'Enter'`만 보는 keydown 핸들러는 메시지 중복 전송이나 마지막 글자 잔류를 낳는다. `legacy-scan`의 `ime-safe-enter-submit` 규칙이 이를 잡는다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 에이전트가 짤 법한 to-be React 코드에서도 한글 입력 Enter 전송 시 `isComposing`/`keyCode === 229` 확인 누락이 나왔다. 국내 화면에서 바로 버그가 되므로 PR 전 점검 항목이 된다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- 위 React 샘플(`agent-output-sample`)은 실제 에이전트 출력이 아니라, 가이드 없이 에이전트가 짤 법한 모양을 흉내 내 직접 만든 코드다. 짚은 줄은 `src/ChatPanel.jsx:34`의 `if (e.key === 'Enter' && !e.shiftKey) {`였다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- `keyCode === 13`으로 Enter를 검사하는 코드는 IME 조합 중 keyCode가 229라 문제없다고 보고 규칙에서 뺐다. [source: 2026-12-01-modern-web-guidance-src | as-of: 2026-12-01]
- React → Vue로 옮길 때 사용자에게 보이는 차이: Vue `v-model`은 한글 IME 조합이 끝나야 값을 넘겨 '김'을 조합하는 동안 검색 목록이 10건 그대로이고, 같은 화면의 React 판은 조합 중에도 1건으로 거른다(Chromium CDP `Input.imeSetComposition`으로 확인). as-is/to-be 비교 항목 후보: "한글 입력 중 실시간 필터". 고치는 방법은 `:value` + `@input`이고, 공통 입력 컴포넌트를 고치면 모든 칸에 퍼진다. [[vue-skills]] 세션은 스킬 문서를 읽고 화면 한 칸만 고쳤고 스킬 없는 세션도 원인을 짚었다(1회). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]

## Splitting and assigning work

- [[paperclip]]으로 이관 목표(회사) → 화면 묶음(팀 목표) → 화면별 작업 트리를 REST API로 만들어 봤다. 에이전트 실행은 해 보지 않았다. `todo`로 배정하면 담당 에이전트를 바로 깨우니 계획 단계에서는 `backlog`로 넣는다([[cautions]] 11번). [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (아이디어) `http` 어댑터로 사내 웹훅형 봇(예: as-is/to-be 화면 비교 스크립트)을 작업 담당으로 붙인다. 요청 본문 형식은 확인하지 않았다. [source: 2026-12-01-paperclip | as-of: 2026-12-01]
- (아이디어) [[openagents]] — 화면 묶음별 스레드에 as-is/to-be 비교 에이전트와 React 이관 에이전트를 붙이고 남은 차이를 이슈로 관리한다. 사내 코드가 서버 스레드에 남으므로 셀프호스팅 전제이고, 커넥터가 에이전트를 권한 확인 없이 띄우니 plan 모드부터([[cautions]] 4번). 해 보지 않음. [source: 2026-12-01-openagents | as-of: 2026-12-01]
- (아이디어) [[git-ai]] — 화면별로 에이전트 여럿이 짧게 고쳐 같은 브랜치에 올리는 구조라면 "착륙은 서버가, 자동 충돌 해결은 검증 명령을 통과한 것만" 규칙을 파이프라인에 차용할 수 있다. 지금 규모(에이전트 몇 개)면 worktree + PR로 충분. 실행 안 함. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (아이디어) [[thinkrail]]처럼 화면 이관을 git worktree 워크스페이스로 나눠 에이전트 여러 개에 맡긴다. 해 보지 않음. 오케스트레이터 비교는 [[agent-orchestration]]. [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) [[orca]] — 화면 묶음마다 워크트리를 만들어 에이전트를 붙이고, 같은 워크트리의 브라우저 탭으로 to-be 화면을 열어 확인하고, diff에 메모를 달아 되돌린다. 시작 전에 기본 전권 실행 플래그부터 바꾼다([[cautions]] 6번). 해 보지 않음(문서 기준). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]
- (아이디어) [[herdr]] — 밤새 도는 비교·수정 작업은 SSH 개발 서버의 Herdr 세션에 두고, 노트북의 Orca는 SSH 워크트리로 리뷰만 하고, 밖에서는 폰 SSH로 blocked pane만 확인한다. 해 보지 않음. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02]

## Handover of as-is knowledge

- (아이디어) 떠나는 as-is 담당자가 직접 참여해 자료를 고르고(1:1 대화 제외) 요약을 확인하고 Work만 남기는 인수인계 스킬로 [[distilly]] 구조를 빌릴 수 있다. 당사자 없는 수집·Persona는 권하지 않는다([[cautions]] 14·15번). 해 보지 않음. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (아이디어) as-is의 숨은 결정은 사람을 흉내 내는 스킬보다 화면 스펙([[spec-driven-development]])이나 저장소 지침 파일([[agents-md]])에 남기는 편이 팀이 함께 읽고 고치기 쉽다. [source: 2026-12-01-distilly | as-of: 2026-12-01] [source: 2026-12-01-thinkrail | as-of: 2026-12-01]
- (아이디어) as-is 화면 설명서·화면 정의서·API 명세를 [[knowledge-wiki]] 형식으로 증류한다: 화면 ID를 slug, 다른 이름은 별칭, 문서끼리 다른 값은 CONFLICT, 기준이 다른 값(as-is/to-be 값 차이 포함)은 합치지 않기. to-be 구현 에이전트가 질문마다 원문을 다시 뒤지지 않게 한다. 해 보지 않음. [source: 2026-12-02-knowledge-wiki | as-of: 2026-12-02]

## Related

- [[understand-anything]] — 이전 전 코드베이스 온보딩과 지도.
- [[code-understanding]] — 코드베이스 이해 도구 일반.
- [[modern-web-guidance]] — 이전 전 스캔(`legacy-scan`)과 IME Enter 점검.
- [[craft-anything]] — as-is 너비별 기록과 to-be 픽셀 비교, 에이전트 재구현.
- [[astryx]] — to-be 관리 화면을 디자인 시스템 컴포넌트로 다시 만들기.
- [[chrome-devtools-mcp]] — as-is/to-be 화면 차이와 원인 추적.
- [[page-agent]] — 레거시 화면에 붙이는 자연어 도우미, 자연어 E2E, to-be 화면 텍스트 점검.
- [[a2ui]] — 같은 시나리오로 두 구현을 비교하는 e2e 구조.
- [[impeccable]] — to-be 화면 디자인 회귀 검사 아이디어.
- [[mastra]] — as-is/to-be API 비교 워크플로 아이디어.
- [[diagram-design]] — as-is/to-be 설명 그림 아이디어.
- [[open-code-review]] — JSP 포함 to-be PR 리뷰.
- [[qmd]] — 화면 이관 기록 검색.
- [[code-review]] — PR 리뷰 일반.
- [[design-systems]] — to-be 화면의 일관성을 지키는 기반.
- [[rea]] — 소스 없는 as-is 번들·ASAR에서 라우트·API·IPC 뽑기, 버전 비교.
- [[source-maps]] — 남은 소스맵으로 원본 파일 구조 되찾기.
- [[plannotator]] — 현대화 계획을 코드 변경 전에 줄 단위로 리뷰.
- [[fast-anything]] — as-is/to-be 비교 스크립트를 Rust 포트로 가속.
- [[ponytail]] — to-be 코드 군더더기·의존성 줄이기.
- [[archify]] — 화면 흐름 그림, 구조 비교(Architecture Delta), 결합도 진단.
- [[hallmark]] — `--before`/`--kept`로 잃은 요소 검사, App screens 린트 아이디어.
- [[mermaid]] — 자주 고치는 설명 그림.
- [[agency-agents]] — to-be 화면 생성 페르소나 1회 비교, 온보딩·리뷰 역할 아이디어.
- [[headroom]] — 에이전트에게 넘길 as-is HTML·로그 압축과 그 한계(셀 값, 원인 줄).
- [[promptfoo]] — 변환 프롬프트 회귀 테스트 아이디어.
- [[agentmemory]] — 세션 사이 이관 규칙 잇기.
- [[agentsview]] — 이관 작업 세션 거슬러 찾기.
- [[agent-memory]], [[context-compression]] — 세션 기억과 컨텍스트 압축 개념 노드.
- [[floorplan]] — 이관 전 "지금 하는 일" 정리, 같은 샘플의 쉬운 말 지도.
- [[elephant-goldfish-model]] — 현대화 명세를 as-is 코드와 맞대 맥락 없는 리뷰어에게.
- [[ecc]] — `inherit-legacy-style`, `click-path-audit`, `browser-qa` 아이디어.
- [[knowledge-work-plugins]] — 비교 절차·컴포넌트 규칙을 팀 플러그인으로 묶은 예제.
- [[truss]] — 계산 로직을 계약으로 적고 to-be 구현을 확인하는 아이디어.
- [[paperclip]] — 이관 목표·작업 트리를 에이전트 작업판으로(구조만).
- [[legacy-modernization-agents]] — COBOL estate 이관 프레임워크. 결정적 의존성 그래프, strict gate, 단계별 에이전트, parity 점수 구조의 참고(문서로만).
- [[spec-driven-development]], [[thinkrail]] — 화면마다 결정을 남기는 스펙 규칙(아이디어).
- [[open-design]] — to-be 디자인 규칙을 `DESIGN.md` + `tokens.css` 패키지로(아이디어).
- [[agent-orchestration]], [[openagents]], [[git-ai]] — 이관 작업을 여러 에이전트에 나누고 결과를 모으는 방식(아이디어).
- [[distilly]] — 당사자가 참여하는 Work 인수인계(아이디어).
- [[gpui-kit]], [[gpui-ce]] — 캔버스 웹 빌드라 DOM 비교 대상이 아닌 스택.
- [[skills-over-mcp]] — 비교 체크리스트 스킬과 DOM 비교 도구를 한 MCP 서버에(프로토콜 수준에서 해 봄).
- [[code-mode]] — 요청 목록 비교를 스크립트 하나로(아이디어).
- [[knowledge-wiki]] — as-is 명세 묶음을 출처 붙은 위키로 증류(아이디어).
- [[nvdriver]] — 녹화한 원래 동작을 새 구현에서 재생하고 차이 목록이 줄어들기만 하게 묶는 검증 방식(아이디어, 문서로만).
- [[addyosmani-agent-skills]], [[gstack]], [[karpathy-skills]] — 스펙 질문이 끌어낸 as-is 동작, `/qa-only` 비교 아이디어, 옛 코드를 지우지 않는 규칙.
