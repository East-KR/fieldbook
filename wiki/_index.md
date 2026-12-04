---
name: _index
description: Fieldbook 위키의 첫 화면. 질문 종류별로 열 파일을 알려 주는 Where to start 지도, 목표별 추천 페이지(guides) 13개 목록, 파일마다 한 줄 설명을 영역별로 묶은 목록. 위키에서 무엇을 어디서 찾을지 모를 때 가장 먼저 읽는다.
---

## Where to start

- 목표로 도구를 고를 때(프로젝트 시작·아이디에이션) → 아래 `## Guides`의 `guides/<goal>.md` 13개부터. 페이지마다 주류 기본값(일반 지식, Fieldbook 미검증 표시) → Fieldbook에서 써 본 것(판정 칸 근거, 비용·install_risk·근거 강도) → 이 목표엔 필요 없는 것 순서다. Fieldbook에 없다고 주류 도구를 빼지 않는다. Fieldbook은 실측·주의점 층이다. 도구 노드의 판정 칸(goals, use_when, avoid_when, install_risk, cost, evidence)과 `## Verdict`는 `python3 tools/wiki.py list --goal <goal>`, `guide <goal>`로 본다
- 처음이면 → `SKILL.md`(읽는 법), 그다음 아래 목록. 실행 여부부터 본다: 원문 태그 `문서 정리`나 노드 `status: reference-only`는 문서·코드로만 본 것이다. 다섯째 묶음 일곱 글(distilly, gpui, legacy-modernization-agents, git-ai, thinkrail, open-design, openagents)은 전혀 실행하지 않았고, paperclip·ecc·knowledge-work-plugins·elephant-goldfish-model·nvdriver(Rust 코어 호스트 테스트만)·knowledge-wiki(Fieldbook 위키 명령만)·skills-over-mcp(프로토콜만)·orca-herdr(Herdr만 가짜 에이전트로, Orca는 CLI 도움말과 문서로만, [[orca]]는 reference-only)는 일부만 실행했다(partly-tried). 2026-12-04 스킬 묶음 서른(개발 방법론 여섯, UI·디자인·공식 플러그인 여섯, 프레임워크 공식 스킬 여섯, 검증·브라우저와 스킬 점검 여섯, 보안·토큰·생태계 여섯)은 스킬을 설치하고(claude-plugins-official은 파일 복사, tanstack-intent는 npm 설치) 같은 모델 하위 세션으로 흉내 내 돌렸다(실제 Claude Code 런타임·플러그인 설치는 아님). [[skills-cli]]는 CLI 자체를 가짜 HOME·가짜 업스트림으로 돌렸다. 그중 nextjs-skills(Cache Components 스킬 넷은 문서만), expo-skills(EAS 스킬·Expo MCP는 문서만), skillspector(LLM 단계는 돌리지 않음), trailofbits-skills(플러그인·동적 워크플로·CodeQL은 문서·코드만), caveman(CLI setup·Auto·Cloud는 문서·코드만, 프록시는 로컬 가짜 업스트림으로)은 partly-tried다. "문서에 따르면", "코드로만", "실행 안 함", `(추정)` 줄은 실행 결과가 아니다. 잰 숫자·확인 못 한 것은 `metrics/<원문>.md`, `open_questions/<원문>.md`(`RESOLVED`는 뒤 원문이 답한 것), 근거 원문은 `sources/`
- 보안·주의점 → [[cautions]](등급 정의, high, 반복 패턴), [[cautions-medium]], [[cautions-low]]. 바깥 요청(비밀값 유출, 사내 주소·클라우드 메타데이터)을 한 길목에서 막거나 MCP 서버를 감싸 검사 → [[pipelock]], 프록시를 건너뛰는 클라이언트·TLS·격리와 바깥 연결 재는 법 → [[agent-egress]], 숨은 지시·도구 설명 오염·서버가 보낸 스킬 → [[prompt-injection]]. 설치 전 점검(dry-run 먼저, 스킬 단위로 고르기, 정적 검사기 등급만 믿지 않기) → [[cautions]]의 큰 하네스 판단 패턴, [[ecc]], [[agentshield]]. 승인 우회 플래그로 띄우는 도구, 동의 전에 켜진 분석, 셸 설정을 고치는 설치, 격리·검증이라는 이름과 실제 경계, 승인 단위가 바뀌는 코드 모드·서버 스킬, 묻지 않고 전역에 패키지를 까는 스킬 스크립트, 토큰을 대화에 출력하게 하는 스킬, 실행 때 `@latest`·`main`에서 받는 스킬, 의존 도구가 없으면 열리는 위험 명령 가드 훅 → [[cautions]]의 반복 패턴. 스킬 폴더를 설치 전에 정적으로 훑기와 그 빈칸(주의점 45개 중 7개만 같게) → [[skillspector]], [[agentshield]]와 서로 메움. 스킬 설치 CLI의 텔레메트리(`DISABLE_TELEMETRY=0`은 안 꺼짐)·잠금 파일 복원·skills.sh 감사 표시의 한계 → [[skills-cli]]. 일부 파일만 보고 성공을 보고하는 스캐너, 끄는 변수의 함정, 원문과 다른 스킬 속 수치 → [[cautions]]의 다섯째 스킬 묶음 패턴
- MCP와 그 위의 새 방식: MCP 서버 비교·등록, 도구 정의 토큰 크기, 2026-07-28 `server/discover` → [[mcp]](서버 비교표). MCP 서버가 도구와 함께 스킬을 보내는 Skills over MCP(SEP-2640, Claude Code 공개 베타, 버전 승인·무시되는 머리말 필드) → [[skills-over-mcp]]. 모델이 도구를 하나씩 부르는 대신 코드를 쓰게 하는 코드 모드(Cloudflare, Claude API, Claude Code·Codex 실험 기능)와 그 격리 → [[code-mode]]
- 스킬·플러그인·호스트 에이전트: 스킬·플러그인·훅 설치 → [[agent-skills]](도구별 세부 [[agent-skills-by-tool]], 설치 CLI `npx skills`·skills.sh 순위·find-skills는 [[skills-cli]]), Claude Code 기본 마켓과 LSP·훅 플러그인 → [[claude-plugins-official]], 팀 스킬을 플러그인으로 묶기·설치 없이 재기(`claude plugin validate`·`details`) → [[plugin-format]], [[knowledge-work-plugins]], Cowork 앱 → [[cowork]]. 호스트 에이전트·지침 파일 → [[claude-code]], [[codex]], [[agents-md]], 서브에이전트 역할 파일 → [[agency-agents]], 실존 인물을 스킬로 만드는 도구와 동의·사칭 문제 → [[distilly]](문서 정리)
- 개발 방법론 스킬을 고르거나 비교할 때 → [[agent-skills]]의 Same bench comparison(같은 예제 `order-admin`·같은 과제·같은 기준선으로 잰 줄 수·시간·토큰, 스킬 목록만 준 세션 대 `/명령`으로 부른 세션), 묶음별 노드: 캐묻기·스펙/티켓·버그 진단·git 가드 [[mattpocock-skills]], 묻기·계획·TDD·검증을 강제하는 부트스트랩 [[superpowers]], 규칙 네 개짜리 `CLAUDE.md` [[karpathy-skills]], 단계별 절차·스펙 먼저·접근성 감사 [[addyosmani-agent-skills]], 공식 플러그인의 질문·설계안·리뷰 `/feature-dev`·`review-pr`·hookify [[claude-plugins-official]], 리뷰·브라우저 QA·위험 명령 가드와 무거운 setup [[gstack]], 공식 예제(frontend-design, webapp-testing, skill-creator) [[anthropic-skills]], 덜 짜게 [[ponytail]], 답의 끝맺음 [[i-have-adhd]], 끊긴 작업 이어 하기 [[planning-with-files]]. 스킬 효과를 재는 법과 하위 세션 흉내의 한계(누적 시간 CONFLICT, 환경의 다른 스킬 호출) → [[llm-evals]], 가드 훅과 전역 설치 스크립트 → [[cautions]]
- 레거시 현대화(as-is → to-be) → [[legacy-modernization]](단계별 지도): 소스 없는 as-is 번들 [[rea]], 너비별 기록·to-be 픽셀 비교 [[craft-anything]], 계획 리뷰 [[plannotator]], 현대화 기간 화면 도우미 [[page-agent]], 명세를 as-is 코드와 맞대 맥락 없는 리뷰어에게 [[elephant-goldfish-model]], 이관 전 "지금 하는 일" 정리 [[floorplan]], estate 단위 이관 순서·근거 게이트·이름 보존 점수 [[legacy-modernization-agents]](문서 정리). 낯선 코드베이스 이해·온보딩, 코드 지도 → [[code-understanding]](두 도구 비교), [[understand-anything]](지식 그래프·코드 해설), [[floorplan]](쉬운 말 지도)
- 화면·배포물·성능: 콘솔·네트워크·성능 진단 [[chrome-devtools-mcp]], 너비별 스크린샷·디자인 토큰·픽셀 비교 [[craft-anything]], 에이전트에게 보이는 화면 텍스트와 페이지 내장 자연어 에이전트 [[page-agent]], 배포 번들이 소스맵 원본이나 키를 흘리는지·소스 없는 번들·Electron ASAR에서 라우트·API·IPC 뽑기 [[rea]], [[source-maps]], Node 스크립트의 느린 함수 찾기·Rust로 옮기기 [[fast-anything]]
- FE 화면을 검증·QA할 때 → `guides/fe-qa.md`부터. 핵심은 에이전트가 화면을 실제로 볼 수 있느냐다: 같은 QA 실험대(문제 5개)에서 브라우저 스킬 없이 Playwright 스크립트를 쓴 기준선과 [[playwright-cli]]·[[agent-browser]]·[[dev-browser]]·[[playwright-skill]]이 모두 5/5·오탐 0(표는 [[agent-skills-by-tool]]의 QA bench). 콘솔·네트워크·성능 진단 [[chrome-devtools-mcp]], 실행 중인 Next.js 앱으로 재현·확인 [[nextjs-skills]] `next-dev-loop`, 너비별 캡처·픽셀 비교 [[craft-anything]], 심은 버그 재현·원인 줄 [[anthropic-skills]] webapp-testing과 [[gstack]] `/qa`, 접근성 감사 [[addyosmani-agent-skills]]·[[knowledge-work-plugins]](axe·headless로 확인), 레이아웃 밀림·최악 데이터 [[emilkowalski-skills]] `fix-layout-shift`·`break-ui`. 코드만 읽는 리뷰·정적 도구는 렌더링 버그를 놓쳤다: [[claude-plugins-official]] pr-review-toolkit, [[vercel-agent-skills]] web-design-guidelines(390px 넘침 놓침), [[react-doctor]](QA 실험대 0/5), 'AI 티'는 [[impeccable]]·[[hallmark]]. 브라우저 도구가 로그인된 Chrome에 붙거나 로컬 포트로 쿠키를 내주는 기본값은 [[cautions]]의 반복 패턴
- 로컬 LLM용 GPU 드라이버·리눅스 커널 모듈: NVIDIA 독점 커널 드라이버를 Rust로 바꾸는 도구의 구조(C shim + Rust 코어, GSP-RM), 자체 측정 벤치마크와 검증, README와 코드의 어긋남, 커널·오버클럭·라이선스·공급망 위험, VFIO VM 평가 → [[nvdriver]](문서 정리, 호스트 테스트만), 하드웨어를 만지는 에이전트용 `AGENTS.md` 예 → [[agents-md]]
- 디자인과 그림: 새 마케팅·소개 페이지에서 'AI 티'를 막고 렌더 린트 → [[hallmark]], 있는 페이지의 'AI 티' 검사·다듬기 → [[impeccable]], 정의 비교(Impeccable, Hallmark, Open Design, frontend-design, taste-skill 등) → [[ai-slop]], 팀 디자인 규칙 → [[design-systems]], 브리프로 HTML 시안을 만드는 디자인 앱과 `DESIGN.md` + `tokens.css` 패키지 → [[open-design]](문서 정리). 다이어그램: 정적 브랜드 그림 → [[diagram-design]], 눌러 보는 코드 기반 구조도·구조 비교 → [[archify]], 자주 고치는 문서 그림 → [[mermaid]]
- UI 디자인 스킬을 고를 때 → [[agent-skills]]의 Same bench comparison 디자인 과제 표(같은 관리자 화면 다섯 세션)부터, 디자인 스킬 일반의 한계(한국어, 랜딩 편향, 화면을 못 보는 세션)는 [[design-systems]], 'AI 티' 정의 비교는 [[ai-slop]]. 그다음 목적별로: 기능을 덜 붙이는 지침 [[anthropic-skills]] frontend-design, 세부 규칙 [[vercel-agent-skills]], 검색 데이터베이스 [[ui-ux-pro-max]], 회사·가게 사이트 키트 [[taste-skill]], 모션 [[emilkowalski-skills]], shadcn 컴포넌트 [[shadcn-skills]], 있는 페이지 다듬기 [[impeccable]], 새 페이지 [[hallmark]]
- 프레임워크·라이브러리 공식 스킬을 고를 때 → `guides/framework-skills.md`(생성기·패키지가 주는 지침이 먼저, 스킬은 정답보다 시간·스타일을 바꿨음), 예제 앱별 A/B 표는 [[agent-skills-by-tool]]의 Framework official skills bench. 노드별: 실행 중인 앱에서 재현·확인 [[nextjs-skills]], Expo 관례·SDK 업그레이드 [[expo-skills]], Angular 새 API [[angular-skills]], Vue 3.5 스타일·한글 IME [[vue-skills]], Vite·Vitest 메이저와 스킬 기준 버전 대조 [[antfu-skills]], npm 패키지에 실린 스킬·예제 타입 검사 [[tanstack-intent]]. 프레임워크 dev 서버·CLI의 MCP는 [[mcp]], 생성기가 쓰는 에이전트 설정·`@latest` CLI는 [[cautions]]의 반복 패턴
- 리뷰와 스펙: 코드 변경 전 에이전트 계획을 사람이 리뷰 → [[plannotator]], [[claude-code]](훅 결정 JSON), 설계 결정을 코드 옆 스펙으로 → [[thinkrail]](문서 정리), 게이트 위치 비교(훅, 리뷰 루프, 스킬 문장: Superpowers, addyosmani `/spec`, mattpocock `/grill-me`) → [[spec-driven-development]]. AI 코드 리뷰 → [[code-review]], 보안 리뷰 스킬과 Semgrep·오탐 거르기 → [[trailofbits-skills]], [[open-code-review]](LLM이 지적), [[ponytail]](군더더기·의존성), [[promptfoo]](프롬프트 회귀 테스트를 PR 게이트로), [[elephant-goldfish-model]](구현 전 명세를 대화 없는 서브에이전트가), [[knowledge-work-plugins]](역할 플러그인의 code-review 스킬). 에이전트가 쓴 코드를 무엇으로 믿을지: 계약을 빌드 때 증명 → [[truss]], 녹화한 실제 호출로 대조 → [[fast-anything]], 계약부터 리뷰 → [[code-review]]
- 여러 코딩 에이전트를 한곳에서 → [[agent-orchestration]](비교). 에이전트가 실제로 도는 작업 공간·터미널 층: 작업마다 워크트리·에이전트 터미널·브라우저 탭과 diff 리뷰·모바일을 주는 데스크톱 ADE [[orca]](문서 정리, 기본 전권 실행 플래그 주의), pane마다 working·blocked·idle을 알려 주고 떼었다 붙이는 터미널 런타임 [[herdr]], Orca 터미널 안에서 Herdr를 돌리는 방법·이점·대가(이슈 근거, 환경변수 상속) → [[herdr]]의 Herdr inside Orca. 오케스트레이터: 조직도·작업판·예산 [[paperclip]](생성 즉시 검증, 배정 즉시 깨우기, 구독 사용량 $0 주의), 여러 사람이 스레드에서 부르고 승인하는 협업 공간 [[openagents]](문서 정리, 승인 우회 실행 주의), 큰 레포 한 브랜치에 동시 착륙 [[git-ai]](문서 정리). 에이전트가 덜 짜고 플랫폼 기능을 쓰게 → [[ponytail]](무엇을), [[modern-web-guidance]]·[[baseline]](어떻게, 브라우저 지원 기준). 에이전트 프레임워크·UI: TypeScript 에이전트·워크플로·MCP 내놓기 [[mastra]], 에이전트가 화면을 그리게 [[a2ui]], [[ag-ui]], [[a2a]], Rust 네이티브 데스크톱 UI(Electron 대안) [[gpui]], [[gpui-kit]], [[gpui-ce]](문서 정리)
- 검색·기억·지식 위키: 문서·한국어 검색 → [[hybrid-search]], [[korean-search]], [[embeddings]], [[qmd]], 세션 기록 검색의 조사 문제 → [[agentsview]], [[agentmemory]]. 세션 사이에 결정 잇기 → [[agent-memory]](방식 비교), [[agentmemory]](훅 자동 기록 서버), [[planning-with-files]](작업 상태 파일 + 훅 재주입), 지난 세션·토큰 비용·세션 헬스 → [[agentsview]], 결정을 레포의 스펙 문서로 → [[thinkrail]], 세션 파일 위치 → [[claude-code]]·[[codex]]. 문서 묶음을 출처 붙은 에이전트용 위키로 한 번 증류하는 패턴, 이 위키 형식(`[source | as-of]`, CONFLICT, `was X until`, 단일 작성자, Current picture, `_inbox`)의 원본과 비용 모델, 로컬로 옮길 때 빠지는 것 → [[knowledge-wiki]]
- LLM 호출과 컨텍스트: 여러 모델과 키를 한곳으로(게이트웨이, 가상 키·예산·폴백) → [[llm-gateway]], [[bifrost]]. 에이전트에 넘길 로그·JSON 토큰 줄이기 → [[context-compression]], [[headroom]](무엇이 빠지는지 먼저), [[caveman]](프록시는 원인 줄 유지·Claude Code 요청은 통과, 말투 스킬은 출력 −44%에 정가 비용 −3%), 컨텍스트 설계 점검표 → [[context-engineering-skills]](인용 수치 확인), 도구 정의·중간 결과 토큰 줄이기 → [[mcp]], [[code-mode]]. 프롬프트 회귀 테스트·CI 게이트·레드팀, 채점 모델로 위키 대 원문 비교 → [[llm-evals]], [[promptfoo]]. 모델 가격표 → [[litellm]]

## Guides

목표별 추천 페이지. code-review, code-understanding, legacy-modernization은 같은 이름의 개념 노드가 있어 `[[ ]]` 대신 경로로 적는다(`python3 tools/wiki.py guide <goal>`).

- `guides/fe-qa.md` — FE 화면 검증·QA·접근성: 주류 Playwright Test·컴포넌트 테스트·axe 위에, 같은 QA 실험대에서 Playwright 스크립트 기준선과 브라우저 CLI 스킬 넷(playwright-cli, agent-browser, dev-browser, playwright-skill)이 모두 5/5였다는 비교, 실행 중인 앱으로 확인하는 next-dev-loop, axe가 못 보는 흐름 감사. 근거: 버그를 가른 것은 어떤 도구냐보다 화면을 볼 수 있었느냐.
- `guides/ui-design.md` — UI 디자인·디자인 시스템·모션: 주류 디자인 도구·컴포넌트 라이브러리·토큰·Storybook·모션 라이브러리 위에, 같은 관리자 화면 다섯 세션 비교(기능을 덜 붙인 것은 frontend-design 하나)와 'AI 티' 검사(새 페이지 hallmark, 있는 페이지 impeccable).
- `guides/dev-workflow.md` — 스펙·계획·TDD·디버깅: 호스트 계획 모드·AGENTS.md·기존 테스트 러너·CI가 기본, 같은 실험대의 덜 짜게(ponytail, karpathy-skills)·빠뜨리지 말게(addyosmani)·과정을 늘리게(superpowers, `/spec`, `/feature-dev`) 비교로 얹을 스킬을 고른다.
- `guides/code-review.md` — 코드·PR 리뷰: CI의 린트·타입·테스트·정적 분석·사람 리뷰가 기본, 보안 리뷰는 스킬 없이도 12/12(Trail of Bits 스킬은 이름을 부를 때만 절차, Semgrep 스크립트의 일부 스캔 성공 보고 주의), 같은 12줄 diff에 리뷰 셋을 돌린 비용 비교(결론 같고 gstack `/review`가 가장 비쌈)와 코드만 읽는 리뷰가 렌더링 버그를 놓친 기록.
- `guides/code-understanding.md` — 코드베이스 이해·다이어그램: IDE·언어 서버·검색·Mermaid가 기본, 큰 그림 floorplan / 함수 단위 understand-anything / 눌러 보는 구조도 archify / 브랜드 정적 그림 diagram-design.
- `guides/context-cost.md` — 컨텍스트·토큰·기억: 호스트의 압축·캐싱·서브에이전트·MCP 서버 줄이기가 기본, 큰 JSON만 headroom(로그는 원인 줄을 버림), 말투 스킬 caveman은 출력 −44%에 정가 비용 −3%(프록시는 Claude Code 요청을 줄이지 않음), 사후 비용 agentsview, 세션 기억 agentmemory, 글 검색 qmd. 도구 정의 토큰 수치는 as-of와 함께 읽는다.
- `guides/agent-safety.md` — 에이전트 권한·비밀값·네트워크: 호스트 권한 모드·샌드박스·컨테이너·비밀값 스캔·최소 권한 토큰이 기본, agentshield·pipelock의 잡은 것과 놓친 것, 가드 훅 셋의 같은 32개 명령 비교, cautions의 반복 패턴.
- `guides/mcp-integration.md` — MCP 연결·서버 만들기: 벤더 공식 서버·공식 SDK·Inspector·원격 서버 인증 규칙이 기본, Fieldbook이 띄운 서버의 도구 정의 크기·노출 범위·프로토콜 개정. mastra·bifrost·pipelock은 좁은 조건에서만.
- `guides/agent-ops.md` — 여러 에이전트 운영: git worktree·터미널 멀티플렉서·호스트 서브에이전트·CI 실행이 기본, herdr(실행), paperclip(일부 실행), orca·openagents·git-ai(문서 기준, 승인 우회 기본값 주의).
- `guides/llm-app.md` — LLM 앱: 공급자 SDK·앱 프레임워크·게이트웨이·평가·벡터 저장소·한국어 형태소 분석기·모델·임베딩 선택과 데이터 정책이 기본, bifrost 게이트웨이·promptfoo 회귀 게이트·mastra 워크플로·한국어 검색 실측.
- `guides/legacy-modernization.md` — 레거시 화면 현대화: 점진 이전·특성·시각 회귀 테스트·코드모드가 기본, 단계 지도의 floorplan·understand-anything·rea·modern-web-guidance legacy-scan·craft-anything·elephant-goldfish-model.
- `guides/framework-skills.md` — 프레임워크 공식 스킬: 공식 문서·생성기와 패키지가 넣는 지침(AGENTS.md, 번들 문서)·공식 MCP·업그레이드 도구가 기본, 공식 스킬 실측(nextjs, expo, angular, vue, antfu, tanstack-intent, shadcn, vercel). 근거: 정답은 스킬 없는 세션과 같았고 스킬은 새 API 탐색 시간이나 코드 스타일을 바꿨다.
- `guides/skill-authoring.md` — 스킬 만들기·평가·배포: 공식 Agent Skills 형식·플러그인 형식·`claude plugin validate`가 기본, skills CLI 잠금 파일 배포와 skills.sh 순위(텔레메트리 설치 수)·감사 표시의 한계, skill-creator 평가 스크립트, 스킬 설명이 호출을 가른 실측, tanstack-intent 패키지 배포.

## 도구

- [[a2ui]] — 에이전트가 JSON으로 보낸 컴포넌트 목록을 앱이 등록한 카탈로그로만 그리는 프로토콜·렌더러로, 키 없이 React·Lit 렌더와 A2A 3턴을 돌려 봤다.
- [[addyosmani-agent-skills]] — Addy Osmani의 단계별 엔지니어링 스킬 26개(명령 10, 리뷰 페르소나 5)로, 같은 예제·과제에 스킬 목록 세션은 접근성·상태 처리를 더해 138줄(기준선 63), `/spec-driven-development`는 코드 없이 SPEC.md에서 멈춘 뒤 테스트 13개를 먼저 썼고, 접근성 감사는 axe 0건 화면에서 흐름 문제 4건을 찾았다. `audit-a11y.sh`가 `chromedriver: 'latest'`를 받는 것과 `chrome-devtools-mcp@latest` 권장 설정을 조심한다(partly-tried).
- [[agency-agents]] — 18개 분야 역할 283개를 Claude Code 서브에이전트 형식 마크다운으로 모은 페르소나 모음과 17개 도구용 변환·설치 bash 스크립트로, Frontend Developer를 붙인 세션과 안 붙인 세션에 같은 React 표 과제를 줘 핵심은 같고 코드만 45% 늘어난 것을 봤다.
- [[agent-browser]] — Vercel Labs의 에이전트용 브라우저 CLI(Rust, CDP, `@eN` ref 접근성 트리)로, 스텁 스킬 + CLI가 내주는 dogfood 안내서로 QA 실험대 문제 5/5를 찾았다. 평문 상태 파일·같은 폴더의 보관함 키, `Origin`만 맞추면 쿠키를 내주는 로컬 스트림 포트, CVE 확인 요청을 조심한다.
- [[agentmemory]] — 코딩 에이전트의 세션을 훅으로 모아 로컬 서버에서 BM25·그래프로 찾고 MCP 도구 48개·뷰어·리플레이로 꺼내는 메모리 서버로, 키 없는 모드에서 합성 세션 저장·검색·리플레이를 해 봤고 뷰어 포트가 토큰 없이 세션 전체를 내주는 것을 확인했다.
- [[agentshield]] — Claude Code 설정(CLAUDE.md, settings.json, .mcp.json, 훅, 에이전트 파일)을 정적으로 검사해 A~F 등급을 매기는 검사기(npm `ecc-agentshield`)로, 위험 샘플에서 `bypassPermissions`·`curl | bash` 훅·하드코딩 토큰은 잡고 한국어 위험 지시와 stdin 외부 전송 훅은 놓쳤으며, 빈 폴더가 A인 평균 점수와 `--path` 없이 `~/.claude`를 읽는 기본값을 확인했다(partly-tried).
- [[agentsview]] — Claude Code·Codex 세션 파일을 로컬 SQLite에 모아 127.0.0.1 웹·CLI·MCP로 대화, 검색, 토큰·비용, 세션 헬스를 보여 주는 Go 바이너리로, 가짜 세션 7개로 비용 계산·헬스·비밀값 탐지와 바깥 연결을 확인했다.
- [[angular-skills]] — Angular 팀 공식 스킬 2개(`angular-developer`, `angular-new-app`)와 CLI의 `ng new --ai-config`·`ng mcp`로, 막 만든 Angular 22 앱에서 스킬 없음·스킬·`CLAUDE.md` 세 세션이 모두 옛 문법 0건이었고 스킬 세션만 Signal Forms 문서를 읽어 Angular 내부 코드 읽기를 22번에서 9번으로 줄였다. `ng mcp`의 Algolia 질의와 버전 없는 `.mcp.json`을 조심한다.
- [[antfu-skills]] — Anthony Fu의 스킬 15개(공식 문서에서 생성한 9개 + 작업 6개)로, vitest 스킬 A/B는 결과가 같고 토큰만 21% 더 들었으며 antfu-upgrade-deps는 고정 버전을 지키며 의존성을 올렸다. 생성 스킬이 밝힌 기준 버전이 미출시 Nuxt 5·VitePress 2 알파인 점을 조심한다.
- [[anthropic-skills]] — Anthropic 예제 스킬 20개(플러그인 마켓 `anthropic-agent-skills`)로, frontend-design을 같은 관리자 화면에 A/B해 기능을 덜 붙인 것(코드 167 대 282줄)을 보고, webapp-testing으로 심은 버그를 찾고, skill-creator 평가 스크립트 중 키 없이 도는 것을 돌렸다. `init-artifact.sh`의 묻지 않는 `npm install -g pnpm`과 스킬별 라이선스를 조심한다(partly-tried).
- [[archify]] — 에이전트가 타입이 정해진 JSON으로 다이어그램 10종을 쓰면 렌더러가 배치하고 실제 Chrome 검사를 거쳐 인터랙티브 HTML 한 파일로 내주는 스킬로, 코드 근거를 검증한 Fieldbook 구조도와 캐시 미스 시퀀스를 그리고 진단·구조 비교를 써 봤다.
- [[astryx]] — Meta의 React 19 디자인 시스템과 에이전트용 CLI·MCP로, 회원 관리 화면을 266줄에 만들고 테마를 말로 바꿔 봤다.
- [[bifrost]] — 여러 LLM 공급자를 OpenAI 호환 API 하나로 묶고 가상 키·예산·폴백·캐시·로그와 MCP 게이트웨이를 얹은 Go AI 게이트웨이로, 가짜 업스트림 두 개 앞에 세워 키 없이 분산(67:33)·폴백·예산 402·캐시·MCP 도구 실행을 확인했고 localhost CORS와 기본 로그 보관을 조심해야 했다.
- [[caveman]] — 답을 짧게 하는 말투 스킬과 도구 결과를 줄이는 로컬 프록시를 묶은 레포로, 설명 답 −52%·사실 9/9 유지였지만 규칙 입력 때문에 정가 세션 비용은 −3%였고, 프록시는 Vite 로그에서 원인 줄을 남겼지만 Claude Code 요청(구독 UA)은 그대로 통과시켰다. opt-out CLI 통계, `settings.json`의 `ANTHROPIC_BASE_URL`을 바꾸는 setup, 평문 원본 저장소를 조심한다(partly-tried).
- [[chrome-devtools-mcp]] — 에이전트가 Chrome의 콘솔·네트워크·성능 트레이스를 텍스트로 읽는 MCP 서버로, 망가뜨린 데모 진단과 as-is/to-be 비교에 써 봤다.
- [[claude-code]] — 위키 도구들이 MCP·플러그인·스킬·훅·서브에이전트로 붙는 호스트 코딩 에이전트의 참고 노드로, 등록 명령, 훅 결정 JSON(`PermissionRequest`), 다른 도구가 `claude`를 띄우는 플래그, 세션 파일(`~/.claude/projects`)을 읽는 도구, 기본 서브에이전트를 모았다. 설치 없이 플러그인 재기(`claude plugin validate`·`details`), 서브에이전트에 들어가는 프로젝트 지침 파일, Claude Code를 어댑터로 붙이는 Paperclip, 승인 우회 플래그로 띄우는 OpenAgents·Open Design, 에이전트 팀 공식 문서 사실도 있다. 실험 기능 Code Mode(v2.1.323, `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`, `REPL`, `-p` 지원은 문서 대 CHANGELOG 2.1.332 CONFLICT)와 MCP 서버 스킬(공개 베타, 버전 승인, `disableDirectMcpSkills`, v2.1.331 대 2.1.332 CONFLICT)을 문서로 정리했다.
- [[claude-plugins-official]] — Claude Code 기본 플러그인 마켓(316항목, Anthropic 플러그인 43개)으로, feature-dev·pr-review-toolkit·code-simplifier를 같은 예제에 흉내 내고 hookify·ralph-loop·security-guidance 훅을 직접 돌렸다. 자격 증명 없이도 433MB SDK를 받는 보안 훅과 TypeScript 7에서 안 뜨는 LSP를 조심한다(partly-tried).
- [[codex]] — 위키 도구들이 Claude Code와 함께 지원하는 호스트 에이전트 `codex`의 참고 노드로, 어떤 도구가 Codex를 찾거나 승인 없이 띄우고 `~/.codex` 설정을 쓰는지, 세션 파일(`~/.codex/sessions`)을 누가 읽는지 모았다. OpenAgents 커넥터의 `--dangerously-bypass-approvals-and-sandbox`, Open Design의 `~/.codex/auth.json` 키 차용도 있다. 개발 중인 코드 모드 `code_mode`(codex-cli 0.172.0에서 under development·기본 꺼짐, `features.code_mode.enabled`, V8 isolate `exec`)도 있다.
- [[context-engineering-skills]] — 에이전트 설계 지식(컨텍스트 저하·압축·메모리·멀티 에이전트·평가)을 스킬 20개로 묶은 MIT 레포로, 설계 과제 A/B에서 측정 항목을 채웠고(눈가림 채점 8 대 11, 1회) 스킬 속 인용 수치 7개 중 4개가 원문과 달라 세션이 스킬 이름을 출처처럼 옮겼다.
- [[cowork]] — 역할별 플러그인을 claude.com/plugins에서 설치해 쓰는 Claude 데스크톱 앱 작업 모드의 참고 노드로, 실행하지 않고 문서·공식 이미지·다른 도구 설정에 나온 사실만 모았다.
- [[craft-anything]] — 웹사이트·앱·게임을 조사하고 코딩 에이전트에게 다시 만들게 한 뒤 세 너비에서 픽셀 비교하는 Rust 앱 겸 도구 332개짜리 CLI·MCP 서버로, Fieldbook 목록 화면을 MCP로 캡처하고 한 조각을 직접 다시 만들어 비교해 봤다.
- [[dev-browser]] — 에이전트가 짧은 Puppeteer 스크립트로 이름 붙인 탭을 다루게 하는 CLI와 스킬로, QA 실험대 같은 조건 2회 모두 5/5(204.7초·305.6초, 반복 차이가 도구 차이만큼 큼)였다. 기본 headed와 로그인된 Chrome에 붙는 `--connect`(high)를 조심한다.
- [[diagram-design]] — 에이전트가 52가지 다이어그램을 브랜드에 맞춘 HTML 파일 하나(인라인 SVG)로 그리게 하는 스킬로, 검사 스크립트와 stdio MCP 검사 서버까지 써서 Fieldbook 구조도 등 세 장을 그려 봤다.
- [[distilly]] — 실존 인물의 메시지·문서·공개 자료로 Work + Persona "Person Profile" 스킬을 만드는 메타 스킬(옛 colleague-skill)로, 동의·개인정보 문제로 실행하지 않고 문서·코드로만 수집 범위, 1인칭 사칭 위험, owner·Work·팀 기준 같은 대안을 정리했다(reference-only).
- [[ecc]] — Claude Code 중심 에이전트 하네스 묶음(에이전트 72, 스킬 328, 명령 99, 훅 28)으로, 설치 계획을 dry-run으로 세어 core 프로필이 `~/.claude`에 파일 734개와 훅 28개를 넣는 것을 봤고 FE 스킬 세 개(inherit-legacy-style, browser-qa, click-path-audit)를 읽었다(partly-tried).
- [[elephant-goldfish-model]] — 맥락을 가진 Elephant가 명세를 쓰고 대화 없는 Goldfish 서브에이전트가 문서와 참조 자료만 읽고 리뷰하는 마크다운 전용 플러그인(Google 레포)으로, review-loop를 Goldfish 2명 × 2라운드 돌려 심은 빈틈 3/3과 수정 중 생긴 오류를 찾았다(partly-tried).
- [[emilkowalski-skills]] — Emil Kowalski의 디자인 엔지니어링 스킬 21개로, 애니메이션 A/B(차이는 타이밍과 순서), `/review-animations`(Block/Approve), 레이아웃 밀림 측정 `fix-layout-shift`(CLS 0.0929 → 0, 묻지 않은 배치 변경), 최악 데이터 시험 `break-ui`(12건)를 돌려 봤다(partly-tried).
- [[expo-skills]] — Expo 공식 스킬 25개와 그 뒤의 `@expo/agent-cli`·원격 MCP로, SDK 58 앱 A/B에서 기능은 같고 코드가 Expo식으로 바뀌었으며 SDK 57→58 업그레이드는 기본 템플릿과 같은 상태에 닿았다. `@latest` 실행, agent-cli 텔레메트리, `create-expo-app`이 쓰는 `.claude/settings.json`을 조심한다(partly-tried).
- [[fast-anything]] — 앱을 프로파일링해 느린 순수 함수만 코딩 에이전트가 Rust로 옮기게 하고 녹화 호출로 검증해 바꿔 끼우는 CLI·MCP 서버로, Node diff 함수 하나를 옮겨 8.1배(JS로 고쳐도 6배)를 봤다.
- [[floorplan]] — 의존성 없는 Node 스크립트와 에이전트가 나눠 코드베이스를 쉬운 말 대화형 지도(floorplan/index.html)로 만드는 Claude Code·Codex 스킬로, Understand-Anything과 같은 jQuery·JSP 레거시 샘플에 SKILL.md 절차를 따라 돌리고 비교했다(partly-tried).
- [[git-ai]] — feder-cr/git-ai(gitai, 내부 이름 Graft): Anthropic Scion 글을 따라 Gitaly를 포크한 서버 중심 버전 관리 서버와 `.git` 없는 sparse 작업 공간 CLI `graft`로, 에이전트 여럿이 한 브랜치에 착륙하는 구조(`UserLand`, 배치), storage core, worktree·얕은 sparse 클론과의 차이, NOASSERTION 라이선스를 문서로만 정리했다(reference-only). AI 코드 추적 확장 git-ai-project/git-ai와 다른 도구다.
- [[gpui]] — Zed 편집기의 Rust UI 프레임워크(GPU 가속, Tailwind식 스타일 API)로, 세 갈래(`gpui-pre`, GPUI Fast, GPUI-CE), 요소 모델, 캔버스 한 장인 웹 플랫폼을 문서·코드로만 정리했다(reference-only).
- [[gpui-ce]] — GPUI의 커뮤니티 포크로, 선언형 전환, backdrop blur, 부드러운 모서리, ring, RTL, 실험적 핫 패칭과 0.3.0의 깨지는 변경을 문서·코드로만 정리했다(reference-only).
- [[gpui-kit]] — GPUI 위의 Rust 데스크톱 컴포넌트 라이브러리(75개 이상, JSON 테마, DataTable·Editor·Dock, WASM 갤러리는 시연용)로, React·Tailwind 대응, 층 구조, 웹 한계를 문서·코드로만 정리했다(reference-only).
- [[gstack]] — Garry Tan의 스킬 62개 + 훅 3개 + headless 브라우저 묶음으로, 가짜 HOME에서 setup(62초, 2.2GB, 전역 훅 등록), 위험 명령 가드에 샘플 32개, `/review`(12줄 diff에 605초·19만 토큰), `/qa`(심은 버그 2/2)를 돌려 봤다. 다른 모델 리뷰가 기본으로 코드·diff를 Codex 계정으로 보내는 것(high), 묻지 않는 `brew install coreutils`, `bun`이 없으면 열리는 가드를 조심한다(partly-tried).
- [[hallmark]] — 새 페이지를 지을 때 'AI 티'를 막는 디자인 스킬(바닥 규칙 16개, 테마 50개 뽑기, 골격 21개, 렌더 린트 `sloplint` 게이트 105개, 서브에이전트 리뷰 두 번)로, Fieldbook 소개 페이지를 3 FAIL에서 0 FAIL·0 REFLEX까지 지어 봤다.
- [[herdr]] — 코딩 에이전트를 터미널 pane에 살려 두고 pane마다 working·blocked·idle을 알려 주는 Rust 터미널 런타임으로, 0.9.5 릴리스 바이너리를 가짜 HOME에서 가짜 에이전트 셋으로 돌려 상태 구분(`agent wait --until blocked` 1.08초), 떼었다 붙이기(뗀 8초 동안 계속 실행), herdr.dev 업데이트·감지 규칙 확인 2건, pane이 서버를 처음 띄운 터미널의 `ORCA_*` 변수를 물려받는 것을 확인했다(partly-tried).
- [[headroom]] — 도구 결과를 LLM 앞에서 로컬 압축하고 원본은 hash로 되찾게 하는 라이브러리·프록시·MCP 서버로, FE 샘플에서 API JSON 93% 절감·행 보존, 빌드 로그는 원인 줄 누락, 기본 비콘 켜짐을 확인했다.
- [[i-have-adhd]] — 다음 행동 먼저·번호 단계·끝은 다음 행동 하나로 답 형식을 바꾸는 스킬로, 같은 질문 다섯에서 꼭 들어갈 정보는 스킬 없음과 같았고(20 대 20.5점) 끝맺음·시간 추정만 붙었다. 기준선이 이미 답을 첫 줄에 뒀다. 에이전트 주도 설치 안내를 조심한다.
- [[impeccable]] — 에이전트용 디자인 명령 24개 스킬과 LLM 없는 'AI 슬롭' 탐지기(규칙 62개)로, 뻔한 랜딩 페이지를 검사하고 critique·polish로 렌더링 지적을 34건에서 1건으로 줄여 봤다.
- [[karpathy-skills]] — Karpathy가 만들지 않은 "Karpathy 스킬": 규칙 네 개짜리 `CLAUDE.md` 한 장과 같은 내용의 스킬로, 같은 과제 1·2에서 기준선과 같은 선택에 줄만 63 → 50, 모호한 과제 3에서 새 의존성 없이 가정을 확인받는 것을 봤다. LICENSE 파일이 없다.
- [[knowledge-work-plugins]] — Anthropic의 역할별 Claude 플러그인 모음(레포 안 22개, 스킬 225, MCP 186)으로, 플러그인 형식을 세고 `claude plugin validate`·`details`로 설치 없이 쟀으며 커넥터 없이 도는 code-review(심은 문제 8/8)·accessibility-review를 합성 입력으로 돌렸다(partly-tried, 문서 정리).
- [[legacy-modernization-agents]] — Project Starforge(Azure-Samples/Legacy-Modernization-Agents): COBOL → Java·C# 이관 프레임워크로, 파서·정규식 스캐너가 만든 의존성 그래프(간선마다 `file:line`), 해시로 묶인 strict gate, 역할별 에이전트, 컴파일 게이트·parity 점수, 인증 없는 포털을 문서·코드로만 읽고 FE 화면 이관에 빌려 올 구조로 정리했다(reference-only).
- [[litellm]] — 직접 쓰지 않은 참고 노드로, Headroom의 핵심 의존성(`import litellm`만으로 GitHub raw의 모델 가격표 요청)이자 agentsview 비용 계산의 가격표 출처, 그리고 가격표를 시작할 때 받는 도구들(Bifrost 포함)의 비교다.
- [[mastra]] — 에이전트·워크플로·도구·MCP를 TypeScript로 정의하고 Studio에서 실행·추적하는 프레임워크로, 키 없이 가입 폼 워크플로와 내장 MCP 서버를 돌려 봤다. `MCPServer`의 `skills` 옵션(Skills over MCP 서버 쪽, 문서)과 내장 도구 정의 17,558토큰(2026-12-02)도 있다.
- [[mattpocock-skills]] — Matt Pocock의 스킬 40개(user-invoked 16 / model-invoked 11 플러그인)로, 같은 과제 1에서는 스킬을 읽지 않았고, 시간대 버그 진단·grill-me → to-spec → to-tickets·git 가드 훅을 돌려 봤다. 가드는 다른 철자를 통과시키고 `jq`가 없으면 열리며, GitHub 트래커는 실제 저장소에 이슈를 올린다(partly-tried).
- [[mermaid]] — 텍스트로 쓰고 자동 배치하는 다이어그램 도구로, diagram-design과 같은 시퀀스를 그려 크기·모양을 비교했고 자주 고치는 문서 그림에 쓰자는 결론이 두 글에서 나왔다.
- [[modern-web-guidance]] — Chrome 팀의 에이전트용 웹 가이드 213개와 `legacy-scan` CLI로, 2015년식 샘플과 React 샘플에 돌려 봤다.
- [[nextjs-skills]] — Next.js 레포 안 공식 스킬 7개로, `next-dev-loop`는 실행 중인 dev 서버의 `/_next/mcp`와 headless 브라우저로 버그를 재현·확인하게 했고(고친 버그는 스킬 없음과 같음), `next-bundle-optimizer`는 첫 화면 JS를 gzip 323KB에서 181KB로 줄였다. `npm i -g agent-browser@latest`와 인증 없는 `/_next/mcp`를 조심한다(partly-tried).
- [[nvdriver]] — NVIDIA 독점 리눅스 커널 드라이버 자리에 들어가는 `#![no_std]` Rust 커널 모듈(`nvidia_rs.ko`)로, 구조·제한 해제·자체 측정 벤치마크(8× V100)·설치 스크립트·위험을 문서·코드로 정리하고 Rust 코어 호스트 테스트만 돌려 984개 통과를 봤다. README의 V100 메모리 1107 MHz 기본값은 코드에서 순정으로 바뀌어 있었다(partly-tried).
- [[open-code-review]] — 파일 선별은 CLI가, 지적은 LLM이 하는 알리바바의 코드 리뷰 CLI `ocr`로, 키 없이 위임 모드를 써 봤다.
- [[open-design]] — 브리프를 받아 로컬 코딩 에이전트(Claude Code 등)로 HTML 프로토타입·덱을 만드는 디자인 작업 공간으로, `DESIGN.md` + `tokens.css`(TOKEN_SCHEMA 56개) 디자인 시스템, 'AI 티' 린트 16개, `bypassPermissions` 실행과 `od mcp install claude`(도구 22개, README의 "Read-only by default"와 다른 쓰기 도구 10개)를 문서·코드로만 정리했다(reference-only).
- [[openagents]] — Claude Code·Codex 등 로컬 코딩 에이전트와 사람을 한 스레드에 모으는 협업 워크스페이스(FastAPI·Next.js 서버, 커넥터 `agn`)로, 승인 우회 플래그로 띄우는 커넥터, 협조적 승인, 작업 폴더 SKILL.md의 토큰, 호스팅 대 로컬 데이터, 셀프호스팅 구성을 문서·코드로만 정리했다(reference-only).
- [[orca]] — 작업마다 git worktree·에이전트 터미널·브라우저 탭을 주고 diff 리뷰·`orca` CLI·SSH·모바일 앱·봇·자동화를 넣은 데스크톱 ADE로, 작성자가 쓰는 앱이라 CLI 도움말과 공식 문서로만 세션 유지 범위, 기본 전권 실행 플래그(`--dangerously-skip-permissions`), 텔레메트리, 모바일 페어링 권한, Herdr와의 비교와 겹쳐 쓰기를 정리했다(reference-only).
- [[page-agent]] — 스크립트 한 줄로 웹 페이지 안에 넣는 알리바바의 자연어 GUI 에이전트로, 레거시 스타일 관리 화면에서 검색·등록은 해냈고 캔버스 차트 앞에서는 삭제 버튼을 눌렀다.
- [[paperclip]] — AI 에이전트를 조직도·목표·예산·결재로 묶어 관리하는 오픈소스 서버·React 대시보드(npm `paperclipai`)로, 로컬 모드에 가짜 회사를 만들어 에이전트 생성 즉시 검증, 스케줄러를 꺼도 배정 즉시 깨우기, 기본 텔레메트리, 구독 사용량이 예산에 $0인 점을 확인했다(에이전트는 실행 안 함, partly-tried).
- [[pi-coding-agent]] — ThinkRail이 엔진으로 품은 pi 코딩 에이전트(`@earendil-works/pi-coding-agent`)의 참고 노드로, `~/.pi/agent` 구성과 pi를 지원 대상으로 적은 도구들(Distilly, Paperclip, OpenAgents, Open Design)을 모았다(reference-only).
- [[pipelock]] — 에이전트의 HTTP·MCP 트래픽에서 비밀값·SSRF·프롬프트 인젝션·도구 설명 오염을 검사하고 판정마다 서명 영수증을 남기는 Go AI 에이전트 방화벽으로, 로컬 가짜 서버로 키·메타데이터·영어 도구 오염·rug pull 차단과 영수증 변조 탐지를 확인했고 프록시를 건너뛴 요청, TLS를 풀지 않은 HTTPS, 돌려 쓴 지시, 한국어 도구 설명은 못 막았다.
- [[planning-with-files]] — `task_plan.md`·`findings.md`·`progress.md` 세 파일과 훅 재주입으로 끊긴 작업을 이어 가게 하는 Manus식 계획 스킬로, 끊긴 디스크에서 "이어서 해 줘" A/B를 해 보니 남은 일은 계획 파일 없이도 찾았고(113.5초) 스킬 쪽(194.8초)만 앞 세션의 결정을 살렸다. 받은 레포의 계획 파일이 매 프롬프트에 들어가는 것을 조심한다.
- [[plannotator]] — 에이전트의 계획·파일·diff를 브라우저에서 줄 단위로 주석 달아 훅 결정 JSON이나 마크다운으로 돌려주는 로컬 리뷰 도구로, 계획 거절·버전 비교·승인과 diff 리뷰를 해 봤다.
- [[playwright-cli]] — Playwright 팀의 에이전트용 CLI와 스킬로, QA 실험대에서 스킬 없는 Playwright 스크립트 기준선과 같은 5/5·비슷한 비용이었고 Playwright MCP와 명령별 출력 토큰이 같았다(차이는 도구 정의 4,589토큰). 전역 설치 안내와 다른 에이전트까지 끄는 `kill-all`을 조심한다.
- [[playwright-skill]] — 에이전트가 Playwright 스크립트를 짜서 실행기로 돌리게 하는 스킬로, QA 실험대 5/5·오탐 0이 기준선과 같았다(시간 +11%). 사용자 캐시에 받는 브라우저 552M, 보이는 창 기본값, node·npm을 미리 허용하는 `allowed-tools`를 조심한다.
- [[ponytail]] — 에이전트가 새 코드 대신 기존 컴포넌트·표준·브라우저 기본 기능부터 쓰게 하는 규칙 한 장과 `/ponytail-review`·`/ponytail-audit` 스킬로, 같은 FE 과제를 두 세션에 시켜 코드 양(63 대 33줄)만 달랐다.
- [[promptfoo]] — 프롬프트 × 프로바이더 × 테스트를 YAML과 어서션으로 채점하고 로컬 웹 뷰어로 비교하는 LLM 평가·레드팀 CLI로, 키 없이 aria-label 프롬프트 회귀 테스트(30케이스)·CI·echo 로그 검사를 돌리고 밖으로 나가는 요청을 기록했다.
- [[qmd]] — 마크다운을 SQLite에 색인해 키워드·벡터·하이브리드로 찾는 로컬 검색 CLI·MCP 서버로, 영어 README와 한국어 회의록에 써 봤다.
- [[rea]] — 앱·번들·바이너리를 에이전트가 역공학하게 하는 CLI(명령 217개)·MCP 서버(도구 274개)로, 직접 만든 Vite 번들에서 라우트는 다 찾았고 API 주소는 vendor 청크를 나눠야 보였으며 배포물 노출 점검이 가장 실용적이었다. `tools/list`는 UTF-8 412,649바이트(412,622는 도구 배열 문자열 길이), 도구 정의 82,922토큰이다(2026-12-02 code-mode 글).
- [[react-doctor]] — React 정적 분석 CLI와 스킬 4개로, Fieldbook React 결과물 78벌에서 안티패턴은 잡았지만 QA 실험대 0/5·390px 넘침 0/2였고 점수와 실제 품질이 어긋났다. 기본 실행이 진단·저장소 이름을 점수 API로 보내는 것(high)과 0개 파일에도 100점을 조심한다.
- [[shadcn-skills]] — shadcn/ui 공식 스킬 둘(`shadcn`, `migrate-radix-to-base`)로, `!` 주입과 CLI로 지금 레지스트리(Base UI·`base-nova`)를 받는 A/B, 묻고 나서 컴포넌트별로 옮긴 Radix → Base UI 이전, MCP 서버 도구 7개를 봤다. 스킬 폴더를 훑는 Tailwind v4(CSS +65%)와 `npx shadcn@latest` 허용을 조심한다.
- [[skills-cli]] — Vercel Labs `npx skills`(1.10.1)와 skills.sh로, 잠금 파일 복원·변조 감지는 실제로 동작했고, 기본 켜진 텔레메트리(검색어·에이전트 이름 포함)가 곧 skills.sh 순위이며, 보안 감사 표시는 공개 GitHub만 이름으로 조회하고 텔레메트리와 같이 꺼졌다. find-skills A/B는 설치 수 1위를 골랐다. 1.9.1의 설치 위치 표시 차이는 1.10.1에서 고쳐졌다.
- [[skillspector]] — NVIDIA의 스킬 보안 스캐너로, 스킬 레포 14곳을 정적 모드로 검사해 위키 주의점 45개 중 7개를 같게, 14개를 부분으로 잡고 24개(전역 설치, 원격 지시, 앞머리 훅, 한국어 지시, 실행해야 보이는 것)를 놓쳤다. 점수 오탐과 기본으로 켜진 LLM 단계를 조심한다(partly-tried).
- [[superpowers]] — 묻고(brainstorming) 계획 쓰고(writing-plans) 테스트 먼저(TDD) 하고 증거 본 뒤 끝내게(verification) 하는 스킬 15개와 세션마다 using-superpowers를 넣는 부트스트랩으로, 같은 날짜 필터에 기준선 대비 시간 23.6배·테스트 9개·설계와 계획 문서가 붙은 것과 버그 진단 A/B를 봤다. 비주얼 컴패니언의 로고 텔레메트리를 끈다.
- [[tanstack-intent]] — 라이브러리가 스킬을 npm 패키지에 실어 버전을 묶게 하는 CLI로, `maintainer validate`가 SKILL.md 예제를 타입 검사해 깨진 API를 잡았고 Table v9 과제에서는 설정 없는 세션도 node_modules의 스킬을 찾아 읽었다. 허용 목록 없는 기본값과 막지 않는 훅 게이트를 조심한다.
- [[taste-skill]] — 회사·가게 사이트용 39MB 디자인 키트(팔레트·글꼴·히어로 뽑기, 커먼즈 사진, headless Chrome 검사기, SKILL.md Stop 훅 게이트)로, 관리자 화면에서는 에이전트가 내려놓고 390px 넘침을 캡처로 찾아 고쳤고, 카페 홈페이지 A/B는 100분·게이트 PASS·대역 사진과 가정 가격이었다.
- [[thinkrail]] — pi를 프로세스 안에서 돌리는 JetBrains 인큐베이터 에이전트 IDE로, 코드 옆 SPEC.md 스펙 그래프(`spec_*` 도구 8개)와 brainstorming 워크플로, git worktree 워크스페이스, 확인 없는 설치형 확장, 끌 수 없는 기본 분석을 문서·코드로만 정리했다(reference-only).
- [[trailofbits-skills]] — Trail of Bits 보안 감사 스킬 마켓플레이스(플러그인 47, 스킬 97)로, 취약점 12개 예제에서 스킬 유무 A/B는 둘 다 12/12였고 이름을 부른 semgrep+fp-check만 절차·기록을 남기며 오탐 22건을 걸렀다(1.55배 시간). `run-scans.sh`가 FE 루트에서 `*.js`를 `vite.config.js`로 펼쳐 서버 코드를 건너뛰고도 성공을 보고하는 것을 조심한다(partly-tried).
- [[truss]] — 에이전트가 쓰는 코드를 전제로 함수 계약(requires·ensures·effects·terminates)을 빌드 때 증명하는 프로토타입 언어로, cargo 23.5초 빌드 후 일부러 넣은 버그 5개를 모두 빌드 전에 막았고 자체 호스팅 C2=C3을 확인했다(partly-tried).
- [[ui-ux-pro-max]] — 스타일·팔레트·UX 지침 CSV와 BM25 검색·디자인 시스템 생성기를 담은 디자인 스킬(보조 포함 7개)로, 관리자 화면에서 랜딩 쪽 추천을 버리고 접근성 규칙만 적용해 가장 큰 diff(+517)와 같은 390px 넘침을 냈다. 한국어 질의 0건, npm 판과 레포 판 차이, 홈 `.env`의 키를 읽는 보조 스크립트를 조심한다.
- [[understand-anything]] — 코드베이스를 tree-sitter 스크립트와 LLM 서브에이전트로 지식 그래프·투어·대시보드로 만드는 Claude Code 플러그인으로, jQuery·JSP 레거시 샘플에 /understand 절차를 손으로 돌려 봤다.
- [[vercel-agent-skills]] — Vercel 공식 스킬 9개로, web-design-guidelines 리뷰는 세부를 맞히고 390px 넘침을 놓쳤고, 디자인 세션은 스킬 없음과 비슷한 화면에 같은 넘침을 냈으며, react-best-practices 리뷰는 규칙을 과하게 적용하지 않았다. 실행 때 `main`에서 받던 규칙의 고정 사본, 토큰을 대화에 출력하는 배포 스킬(high)을 조심한다(partly-tried).
- [[vue-skills]] — vuejs-ai의 비공식 Vue 스킬 8개로, Vue로 옮긴 같은 주문 화면 네 요청에서 동작은 스킬 없음과 같고 Vue 3.5 스타일(`shallowRef`, `useTemplateRef`)이 들어왔으며 시간은 2.37배였다. 한글 IME와 `v-model` 차이를 짚을 때 쓸 만하다.

## 프로토콜·개념

- [[mcp]] — 직접 띄운 MCP 서버 열넷(Skills over MCP 실험 서버, shadcn 레지스트리 서버 포함)의 전송, 프로토콜 버전, 도구 수와 줄이는 법, 응답 모양, 등록 명령, 노출 범위와 Bifrost MCP 게이트웨이, 서버를 감싸 검사하는 Pipelock MCP 프록시를 비교한다. 문서·코드로만 본 Open Design `od mcp`(README "Read-only by default" 대 쓰기 도구 10개, CONFLICT)와 OpenAgents 워크스페이스 서버도 있다. 플러그인이 한꺼번에 등록하는 원격 서버(knowledge-work-plugins 186개)와 MCP 설정 정적 검사(AgentShield)도 있다. 2026-12-02에 도구 정의 토큰(rea 82,922 등, TS 변환은 rea만 줄어듦, `outputSchema`는 412개 중 1개)과 rea `tools/list` 바이트 정정, 서버가 스킬을 같이 보내는 확장(SEP-2640)과 2026-07-28 `server/discover` 실험 서버를 더했다.
- [[a2a]] — A2UI e2e에서 실제로 오간 A2A `message/stream` 메시지 모양과 3턴 흐름, OpenAgents 네트워크 모델 문서의 A2A 비교다.
- [[ag-ui]] — 돌려 보지 않은 AG-UI가 A2UI의 전송 바인딩으로 어떻게 소개되는지 모은 참고 노드다.
- [[agent-egress]] — 에이전트의 바깥 요청을 한 길목에서 검사·기록하는 계층(Pipelock)의 쟁점(프록시를 건너뛰는 클라이언트, TLS 가로채기와 CA 키, Linux 격리, 키 모양이 아닌 내용의 목적지 차단)과, 위키 글들이 도구의 바깥 연결을 잰 방법(기록·거절 프록시, egress-guard, 감사 훅, lsof)을 정리한다. 정적 검사기(AgentShield)가 stdin을 바깥으로 보내는 훅을 못 잡은 결과, 문서·코드로만 정리한 OpenAgents·Open Design·ThinkRail·gitai의 바깥 길도 있다.
- [[agent-memory]] — 코딩 에이전트의 세션 기록·결정을 세션과 에이전트를 넘어 꺼내 쓰는 방식(agentmemory 훅 기록, agentsview 세션 파일 색인, qmd 문서 검색, headroom `learn` 지침 파일, ThinkRail 스펙 문서)을 비교하고 세션 기록의 민감한 내용을 정리한다. 문서 묶음을 한 번 증류한 읽기 전용 위키(knowledge-wiki, 문서로만)를 여섯째 방식으로 더했다.
- [[agent-orchestration]] — 코딩 에이전트 여럿을 묶는 방식(Paperclip 조직도·예산, OpenAgents 스레드, Claude Code 서브에이전트·에이전트 팀)을 무엇으로 묶는지, 어디서 도는지, 승인이 실제로 막는지, 기록·비용이 어디 남는지로 비교하고, 결과를 착륙시키는 gitai와 결정적 게이트로 묶은 Starforge를 곁에 둔다. 리드 에이전트가 JavaScript 워크플로를 써서 미리 정한 에이전트 넷을 돌리는 Managed Agents 동적 워크플로(knowledge-wiki, 문서로만)와 Fieldbook 인박스 방식의 위험 경계도 있다.
- [[agent-skills]] — 쉰일곱 도구가 스킬·플러그인·훅·보조 에이전트를 어디에 어떻게 설치하는지, 2026-12-04 스킬 묶음 열둘을 같은 예제·과제·기준선으로 잰 비교표(스킬 목록 대 `/명령`, 시간·토큰·줄 수, 가드 훅 비교, 관리자 화면 디자인 과제 다섯 세션과 같은 390px 넘침), 실행 때 규칙·CLI를 받아 오는 스킬, 다섯째 스킬 묶음의 깔아 두기 대 이름 불러 쓰기와 말투·지식 스킬의 비용(skills CLI 세부는 [[skills-cli]]로 옮김), 컨텍스트를 아끼고 결과를 검증하는 방식, 같은 역할 파일이 서브에이전트도 스킬도 되는 경우, 스킬·페르소나 효과 비교를 정리한다. 스킬 머리말(`argument-hint`, `user-invocable`, `allowed-tools`, `disable-model-invocation`)과 가장 큰 묶음(ECC 328개), 결과물이 스킬인 메타 스킬(Distilly), 스킬 목록 예산(ThinkRail)도 있다. MCP 서버가 스킬을 나르는 Skills over MCP 경로(로컬 파일 없음, Claude Code가 권한·훅 머리말 필드를 무시)와 표준 공개 시점도 있다.
- [[agent-skills-by-tool]] — agent-skills에서 나눈 도구별 스킬 메모(쉰일곱 도구, 2026-12-04 둘째~다섯째 스킬 묶음 포함)와 설치 경로 표, 프레임워크·QA 실험대 표다.
- [[agents-md]] — Astryx `init`, Next.js `next dev`, Mastra 템플릿이 AGENTS.md·CLAUDE.md를 쓰고 고치는 방식과, Ponytail 축약판·archify 전역 규칙 줄이다. 서브에이전트 리뷰어에게도 지침 파일이 들어가는 점(EGM)과 에이전트 작성을 전제한 레포(Truss), `~/.claude/CLAUDE.md`에 owner 요약을 넣는 Distilly, `AGENTS.md`의 SDD 섹션(ThinkRail), 규칙 네 개짜리 `CLAUDE.md` 템플릿과 모호한 과제 A/B(karpathy-skills), `## Agent skills` 블록을 쓰는 setup 스킬(mattpocock-skills)도 있다.
- [[ai-slop]] — 'AI가 만든 티'를 Impeccable(있는 페이지 탐지)과 Hallmark(새 페이지 예방), 문서·코드로만 본 Open Design(생성 루프 안 린트 16개), 검사기 없는 지침 Anthropic frontend-design(군집 5개, 관리자 화면 A/B에서 탐지기는 0건), 브라우저 검사기를 품은 taste-skill과 AVOID 칸만 있는 ui-ux-pro-max가 각각 어떻게 정의하고 검사하는지 비교한다.
- [[baseline]] — modern-web-guidance의 `set-baseline`과 가이드의 브라우저 지원 데이터(web-features, MDN)다.
- [[code-mode]] — 모델이 MCP·내장 도구를 하나씩 부르는 대신 도구 API를 부르는 코드를 쓰게 하는 코드 모드를 Cloudflare Code Mode, Claude API 프로그래매틱 도구 호출, Claude Code Code Mode(v2.1.323 실험), Codex `code_mode`(개발 중)로 비교하고, 띄워 본 MCP 서버 다섯의 도구 정의 토큰(TS 변환은 rea만 줄어듦)과 가짜 DevTools 데모의 컨텍스트 12,800 → 1,845토큰, Node `vm` 탈출을 실측했다(partly-tried).
- [[code-review]] — open-code-review 위임 리뷰, Ponytail 리뷰, Impeccable critique, Hallmark 렌더 린트에서 얻은 AI 리뷰 교훈과, 사람 리뷰를 에이전트에게 넘기는 Plannotator다. 역할 플러그인의 code-review 스킬(심은 문제 8/8), 구현 전 명세 리뷰(Elephant-Goldfish Model), 계약부터 리뷰하자는 아이디어(Truss), ThinkRail `reviewing-a-pr` 단계 스킬(문서), 2026-12-04 스킬 리뷰(gstack `/review` 비용과 contract, Superpowers 최종 리뷰어, addyosmani 접근성 감사, mattpocock code-review 두 갈래)와 둘째 묶음의 pr-review-toolkit, web-design-guidelines 리뷰 정확도, Block/Approve 애니메이션 리뷰도 있다.
- [[code-understanding]] — 코드베이스 이해·온보딩 도구 묶음으로, Understand-Anything과 Floorplan을 같은 레거시 샘플에 돌린 비교(스크립트가 찾은 연결 0개, 지침·출력 크기), 결정적 추출·LLM 판단의 경계, 비용을 정리한다. 간선을 파서·스캐너가 만드는 COBOL estate 그래프(Starforge, 코드로만)도 있다.
- [[context-compression]] — 도구 결과·로그·HTML을 모델 앞에서 줄이는 방식과 위험(원인 줄 누락, hash 없는 손실, 되찾을 때 원본보다 커지는 턴, 토크나이저에 따라 바뀌는 절감률)을 Headroom 결과로 정리한다. 압축 대신 중간 결과를 샌드박스에 두는 코드 모드(데모 컨텍스트 12,800 → 1,845토큰)와 비교한다.
- [[design-systems]] — 에이전트가 디자인 시스템을 지키게 하는 장치(Astryx CLI·doctor, A2UI 카탈로그), 팀 디자인 규칙 검사(Impeccable DESIGN.md), 브랜드·as-is 토큰(diagram-design, craft-anything), 재료만 정하는 테마(Hallmark), 문서·코드로만 본 `DESIGN.md` + `tokens.css` 패키지(Open Design)와 Rust 데스크톱 JSON 테마(GPUI Kit)다. 디자인 스킬 일반의 한계(한국어, 랜딩 편향, 화면을 못 보는 세션, Tailwind v4가 스킬 폴더를 훑음), 디자인 시스템 생성기, shadcn 프리셋 현황도 있다.
- [[embeddings]] — qmd의 기본·한국어 임베딩 모델과 chunk 설정, modern-web-guidance의 미리 계산한 벡터다.
- [[hybrid-search]] — BM25와 벡터를 RRF로 합치는 검색을 qmd와 modern-web-guidance에서 보고 모드 고르는 법을 정리한다.
- [[knowledge-wiki]] — 문서 묶음을 Managed Agents 동적 워크플로 한 번(추출 → 해소 → 분석 → 정리)으로 출처 붙은 마크다운 위키에 증류하고 분석가가 읽기 전용으로 답하게 하는 Anthropic quickstart이자 이 위키 형식(Agent Knowledge format)의 원본이다. 원본의 파이프라인·스키마·자체 벤치마크를 문서로 정리하고, Fieldbook 위키에 `wiki.py`를 돌려 옮긴 방식과 빠진 것(버전 기록, 실행 기록, 강제된 읽기 전용)을 비교했다(partly-tried, 문서 정리).
- [[korean-search]] — 한국어 질의가 키워드(FTS5 낱말 단위, 띄어쓰기 토큰 + 앞부분 일치)·벡터·질의 확장에서 어떻게 빗나가고 어떻게 우회하는지를 qmd, modern-web-guidance, agentmemory, agentsview로 본다. ThinkRail `spec_search`는 문서로만 봤다(한국어는 추정).
- [[legacy-modernization]] — 레거시 화면 현대화의 단계(온보딩, "지금 하는 일" 정리, 명세 리뷰, 소스 없는 번들 조사, 스캔, as-is 기록, 계획 리뷰, 다시 만들기, 비교, 도우미, 검토, 설명 그림, 작업 나누기, 인수인계)마다 어떤 도구를 써 봤고 무엇이 미확인인지 보여 주는 지도다. COBOL 이관 파이프라인(Starforge)과 다섯째 묶음의 문서 정리 아이디어도 있다. 2026-12-02에는 비교 체크리스트 스킬과 DOM 비교 도구를 한 MCP 서버에 싣기(프로토콜 수준에서 해 봄), 요청 목록 비교를 코드 모드 스크립트로, as-is 명세를 knowledge-wiki 형식으로 증류하기(아이디어)를 더했다.
- [[llm-evals]] — 출력이 지켜야 할 조건을 어서션으로 걸어 채점하는 LLM 평가(promptfoo 회귀 테스트·CI·레드팀), 같은 과제 두 세션으로 스킬·페르소나 효과 재기, LLM 리뷰 결과 검증 스크립트, 모델이 추론한 기대값은 독립된 증거가 아니라는 Starforge의 입장과 parity 점수를 정리한다. 채점 모델 둘로 위키 대 원문 분석가를 비교한 knowledge-wiki 벤치마크(문서로만, 재현 불가)와 부재 주장을 가설로 다루는 규칙, 2026-12-04 공통 실험대 비교와 하위 세션 흉내의 한계(이어 쓴 세션의 시간이 누적인지 턴별인지 CONFLICT, 기준선 109.7초 CONFLICT, 환경의 다른 스킬 호출, 비교군 경로 이름 오염, 브라우저 허용 조건), 코드만 읽는 UI 리뷰 대조, skill-creator 평가 형식도 있다.
- [[llm-gateway]] — 앱과 여러 모델 공급자 사이의 게이트웨이(가상 키, 예산, 폴백, 캐시, 로그)를 Bifrost로 시험한 결과와, 브라우저에 키가 드러나는 page-agent의 대안, 기본값이 저장·노출하는 것을 정리한다. 에이전트 작업판(Paperclip)의 예산이 구독 사용량을 $0으로 세는 점과 비교한다.
- [[plugin-format]] — Claude Code·Cowork·Codex 플러그인 형식(plugin.json, marketplace.json, skills/, .mcp.json, .codex-plugin/)과 스킬 머리말, 설치 없이 `claude plugin validate`·`details`로 재는 법, 플러그인이 들여오는 원격 MCP 서버·훅을 knowledge-work-plugins, floorplan, ECC, EGM으로 정리한다. 플러그인과 Skills over MCP의 경계(서버 스킬에는 훅·권한 필드가 오지 않음)와 `<name>@skills-dir`, 레포 하나를 여러 플러그인으로 나누는 마켓(anthropic-skills), 이식 가능한 머리말 키, skills CLI로 옮기면 빠지는 훅·명령·부트스트랩, Claude Code 기본 마켓의 구조와 정책 스캔도 있다.
- [[prompt-injection]] — 웹 페이지·README·MCP 도구 설명과 결과에 숨긴 지시, 훅·MCP `instructions`로 들어가는 지시를 위키 사례로 모으고, Pipelock 탐지 결과(잡은 것·놓친 것)와 taint, promptfoo 레드팀을 정리한다. 설정 파일 정적 검사(AgentShield)가 영어 지시만 잡고 한국어를 놓친 결과도 있다. MCP 서버가 보낸 스킬 본문이라는 새 통로(digest 검증 통과 실험)와 knowledge-wiki 증류 프롬프트의 데이터 규칙도 있다.
- [[skills-over-mcp]] — MCP 서버가 도구와 함께 Agent Skills를 보내는 MCP 공식 확장(SEP-2640, `skill://`, `skills/list`·`skills/get`)과 Claude Code 공개 베타(v2.1.331/2.1.332 CONFLICT)를 정리하고, SDK 2.4.0 실험 서버로 2026-07-28 프로토콜 페이로드와 digest 검증(목록과 같이 바꾸면 통과)을 실측했다. 버전 승인, 무시되는 머리말 필드, `disableDirectMcpSkills`도 있다(partly-tried, 문서 정리).
- [[source-maps]] — 배포물에 남은 소스맵(`sourcesContent`)이 원본 소스를 얼마나 드러내는지 rea로 잰 결과, 노출 점검의 한도, 원본 위치 매핑이다.
- [[spec-driven-development]] — 코드 전에 설계를 문서로 쓰고 확인하는 방식을 Plannotator(훅으로 막음, 해 봄), Elephant-Goldfish Model(맥락 없는 리뷰어, 부분 실행), ThinkRail(스킬 문장과 SPEC.md 그래프, 문서로만), 2026-12-04의 Superpowers(`<HARD-GATE>`), addyosmani `/spec`("STOP YOUR TURN IMMEDIATELY"), mattpocock `/grill-me` → `/to-spec` → `/to-tickets`(셋 다 하위 세션 흉내로 해 봄)의 게이트 위치와 비용으로 비교한다.

## 원문 글

- [[2026-12-01-a2ui]] — A2UI를 모델 키 없이 Explorer, 스크립트 에이전트, Composer Theater로 돌려 본 글(24분).
- [[2026-12-01-agency-agents]] — agency-agents 283개 역할의 설치·변환 스크립트를 읽고 Frontend Developer를 붙인 세션과 안 붙인 세션의 React 표를 diff·headless·axe로 비교한 글(24분).
- [[2026-12-01-agentmemory]] — agentmemory를 가짜 HOME·키 없는 모드로 띄워 TLS 검사 프록시 뒤에서 워커 레지스트리를 우회하고, 합성 Claude Code 훅 세션으로 저장·BM25·그래프·리플레이·MCP와 바깥 연결을 확인한 글(26분).
- [[2026-12-01-agentsview]] — agentsview를 가짜 HOME과 가짜 FE 세션으로 돌려 세션 보기·검색·비용 대시보드·헬스·비밀값·인사이트·MCP를 써 보고 바깥 연결을 기록한 글(28분).
- [[2026-12-01-archify]] — archify로 캐시 미스 흐름과 Fieldbook 스크립트 구조를 그리고 코드 근거 검증·진단·구조 비교를 써 본 글(18분).
- [[2026-12-01-astryx]] — Astryx로 회원 관리 화면을 만들고 테마 에디터와 MCP 서버를 써 본 글(23분).
- [[2026-12-01-bifrost]] — Bifrost를 가짜 OpenAI 호환 서버 두 개 앞에 세워 키 없이 분산·폴백·예산·캐시·MCP 게이트웨이를 확인하고, localhost CORS·요청 로그 보관·평문 키·시작 시 바깥 연결을 짚은 글(28분).
- [[2026-12-01-chrome-devtools-mcp]] — 일부러 망가뜨린 화면을 chrome-devtools-mcp로 진단하고 as-is/to-be를 비교한 글(18분).
- [[2026-12-01-craft-anything]] — Craft Anything CLI를 직접 빌드해 목록 화면을 Clean room·Deep으로 세 너비 캡처하고, 헤더·필터 바를 다시 만들어 `web_pixels_compare`로 잰 글(22분). 공식 rebuild는 에이전트 로그인에서 멈췄다.
- [[2026-12-01-diagram-design]] — diagram-design 스킬로 Fieldbook 구조도를 그리고 브랜드 색을 입혀 본 글(17분).
- [[2026-12-01-distilly]] — Distilly의 create 파이프라인(intake → 수집 → Work/Persona 분석 → `skill_writer.py`), 수집기가 실제로 가져오는 데이터, 생성 SKILL.md 구조, 동의·사칭·회사 사용 문제, owner·Work·팀 기준 같은 대안 활용을 정리한 글(29분, 문서 정리, 실행 안 함).
- [[2026-12-01-ecc]] — ECC 설치 계획을 가짜 HOME에서 dry-run으로 세고(minimal 435·core 734·full 1,291개 파일, 훅 28개) FE 스킬 세 개를 읽은 뒤, AgentShield로 위험 샘플·빈 폴더·ECC 레포를 스캔해 잡은 것과 놓친 것(한국어 지시, stdin 외부 전송 훅)을 정리한 글(29분, 일부 문서 정리).
- [[2026-12-01-elephant-goldfish-model]] — 레거시 주문 조회 JSP 이전 명세(40행)를 EGM 지침대로 Goldfish 2명 × 2라운드 리뷰하고, 지적 35건·11분 19초·리뷰어 토큰 24만, 격리 확인, Plannotator·Impeccable critique 비교를 정리한 글(22분, 일부 문서 정리).
- [[2026-12-01-fast-anything]] — as-is/to-be 스냅숏 diff 함수 하나를 fast-anything으로 Rust 포트하고 verify·bench·JS 비교를 해 본 글(20분).
- [[2026-12-01-floorplan]] — Floorplan 스킬 절차를 7파일 레거시 화면에 직접 수행하고 지도·흐름·Health·Recent work를 캡처, Understand-Anything 결과와 비교, Ask·blueprint는 문서로 정리한 글(30분).
- [[2026-12-01-git-ai]] — gitai를 문서로 읽기: 클론 대신 서버에 묻고, 머지 큐 대신 서버가 착륙시키는 에이전트용 Git(29분, 문서 정리, 실행 안 함).
- [[2026-12-01-gpui]] — Tailwind처럼 쓰는 Rust UI, GPUI Kit과 GPUI-CE를 FE 눈으로 읽은 글. React 대응, 층 구조, 테마, 웹(WASM) 한계, 업스트림과의 API 비교(26분, 문서 정리, 실행 안 함).
- [[2026-12-01-hallmark]] — Hallmark 흐름을 그대로 따라 Fieldbook 소개 페이지를 만들고(Furrow 테마), 렌더 린트 3 FAIL에서 0 FAIL·0 REFLEX까지 간 글(21분).
- [[2026-12-01-headroom]] — FE 도구 출력 6종(API JSON, Vite·webpack·tsc·Playwright 로그, 레거시 HTML)을 Headroom으로 오프라인 압축하고 빠진 정보, 프록시 retrieve 왕복, 네트워크·텔레메트리를 확인한 글(29분).
- [[2026-12-01-impeccable]] — 'AI가 만든 티' 나는 랜딩 페이지를 Impeccable 탐지기로 검사하고 critique·polish로 다듬어 본 글(30분).
- [[2026-12-01-knowledge-work-plugins]] — 역할별 플러그인 22개의 구조를 세고 `claude plugin validate`·`details`로 설치 없이 잰 뒤, 커넥터 없이 도는 code-review·accessibility-review를 합성 입력으로 돌려 axe-core·headless와 맞추고 FE 팀 플러그인 예제를 만든 글(25분, 일부 문서 정리).
- [[2026-12-01-legacy-modernization-agents]] — COBOL 이관 에이전트 Project Starforge를 코드로 읽어 보니 모델보다 게이트가 많았다는 글. 결정적 의존성 그래프, strict gate, parity 점수, 포털, FE 화면 이관에 빌려 올 구조(34분, 문서 정리, 실행 안 함).
- [[2026-12-01-mastra]] — LLM 없는 가입 폼 워크플로로 Mastra Studio, 트레이스, 내장 MCP와 `MCPServer`를 써 본 글(20분).
- [[2026-12-01-modern-web-guidance-src]] — modern-web-guidance의 검색과 `legacy-scan`을 레거시·React·JSP 샘플에 돌려 본 글(20분).
- [[2026-12-01-open-code-review]] — open-code-review 위임 모드로 버그를 심은 브랜치를 키 없이 리뷰한 글(21분).
- [[2026-12-01-open-design]] — Open Design을 코드로 읽어 보니 디자인 시스템은 파일 두 개이고 실제 작업은 내 Claude Code가 한다는 글. 브리프→프로토타입 흐름, 'AI 티' 린트, MCP, 텔레메트리 기본값(27분, 문서 정리, 실행 안 함).
- [[2026-12-01-openagents]] — OpenAgents를 문서와 코드로 읽어 보니 승인 카드는 에이전트가 스스로 불러야 뜬다는 글. 로컬 에이전트 연결, 권한 모델, 호스팅 대 로컬 데이터, 셀프호스팅, Paperclip·Claude Code 멀티 에이전트 비교(39분, 문서 정리, 실행 안 함).
- [[2026-12-01-page-agent]] — page-agent 데모 번들을 레거시 스타일 관리 화면에 붙여 여섯 작업을 시키고 LLM으로 나가는 내용을 확인한 글(25분).
- [[2026-12-01-paperclip]] — Paperclip을 가짜 HOME 로컬 모드로 설치·기동해 에이전트 셋짜리 가짜 회사를 API로 만들고, 생성 즉시 검증·배정 즉시 깨우기·텔레메트리·구독 사용량 $0 예산을 확인한 글(24분, 에이전트는 실행 안 함, 일부 문서 정리).
- [[2026-12-01-pipelock]] — Pipelock을 로컬 가짜 수집 서버·문서 사이트·오염된 MCP 서버 앞에 세워 비밀값 유출·SSRF·인젝션·도구 오염 차단과 영수증 검증을 시험하고, 프록시를 건너뛴 요청·HTTPS·경고뿐인 기본값·기록기 지연을 짚은 글(27분).
- [[2026-12-01-plannotator]] — Plannotator로 에이전트 계획을 거절·재제출·승인하고 diff에 줄 코멘트를 단 뒤, 에이전트에게 돌아가는 페이로드와 바깥 요청을 확인한 글(19분).
- [[2026-12-01-ponytail]] — '덜 짜는' 에이전트 스킬 Ponytail을 같은 FE 과제 두 번(규칙 있음·없음)으로 비교하고 `/ponytail-review`를 돌려 본 글(25분).
- [[2026-12-01-promptfoo]] — promptfoo로 aria-label 프롬프트 회귀 테스트를 키 없이 만들고, 텔레메트리 opt-out 이벤트·인증 없는 뷰어 API·레드팀 원격 생성 페이로드를 확인한 글(24분).
- [[2026-12-01-qmd]] — qmd의 키워드·벡터·하이브리드 검색을 영어 README와 한국어 회의록으로 비교한 글(22분).
- [[2026-12-01-rea]] — 직접 빌드한 React 번들과 Electron ASAR를 rea로 분석해 라우트·API·소스맵·IPC를 뽑고 배포물 노출을 점검한 글(21분).
- [[2026-12-01-thinkrail]] — ThinkRail의 스펙 그래프·task-spec 흐름·워크스페이스 격리·확장·"쓸수록 나아진다"의 실체·로컬 저장과 바깥 전송을 문서와 코드로 정리하고 Plannotator·EGM·Claude Code와 견준 글(29분, 문서 정리, 실행 안 함).
- [[2026-12-01-truss]] — Truss 툴체인을 소스로 빌드해 가상 리스트 행 범위 함수에 계약을 붙이고 버그 5가지, package.proof, 자체 호스팅 고정점, 기계어 검증을 해 본 글(22분).
- [[2026-12-01-understand-anything]] — Understand-Anything의 /understand Phase 0~7을 7파일 레거시 화면에 직접 수행하고 뷰어로 그래프·검색·투어를 캡처한 글(26분).
- [[2026-12-02-code-mode]] — 코드 모드(Cloudflare, Claude API PTC, Claude Code Code Mode, Codex `code_mode`)를 공식 문서·코드·CHANGELOG로 비교하고, MCP 서버 다섯의 도구 정의를 TypeScript로 바꿔 토큰을 세고 가짜 DevTools 서버로 직접 호출과 코드 모드의 컨텍스트를 잰 글(29분).
- [[2026-12-02-knowledge-wiki]] — Anthropic knowledge-wiki quickstart(Managed Agents 동적 워크플로로 문서를 위키에 증류)를 읽고, 그 형식으로 지은 Fieldbook 위키에 `wiki.py`를 돌려 옮긴 방식·빠진 것·동시 쓰기 위험을 본 글(31분, 문서 정리, 원본 노트북은 실행 안 함).
- [[2026-12-02-nvdriver]] — Rust로 다시 쓴 NVIDIA 커널 드라이버 nvdriver를 로컬 LLM 개발자 눈으로 읽은 글. 커널과 유저스페이스, C shim·Rust 코어·GSP-RM·pre-GSP·브리지, 자체 측정 성능과 패리티 검증, README와 코드의 어긋남, 설치 스크립트, 커널·라이선스·오버클럭·공급망 위험과 VFIO VM 평가(31분, 문서 정리, 호스트 테스트만 실행).
- [[2026-12-02-orca-herdr]] — 데스크톱 ADE Orca와 터미널 런타임 Herdr를 비교하고, Herdr를 Orca 안에서 돌리는 방법·이점·대가를 공개 이슈와 Herdr 실행(가짜 에이전트, 가짜 Orca 환경변수)으로 정리한 글(34분, 문서 정리: Orca는 도움말·문서로만).
- [[2026-12-02-skills-over-mcp]] — MCP 서버가 도구와 함께 스킬을 보내는 Skills over MCP(SEP-2640)와 Claude Code 공개 베타를 문서로 정리하고, MCP TypeScript SDK 2.4.0 실험 서버와 Inspector CLI로 2026-07-28 메시지와 digest 검증을 따라간 글(30분, 문서 정리, Claude Code 등록은 안 함).
- [[2026-12-04-addyosmani-agent-skills]] — Addy Osmani의 agent-skills 26개를 같은 주문 화면 과제에 스킬 목록·`/spec`·접근성 감사로 돌려 기준선과 비교한 글(25분).
- [[2026-12-04-agent-browser]] — agent-browser로 QA 실험대를 맡기고 남은 세션 파일·로컬 포트·바깥 요청까지 열어 본 글(18분).
- [[2026-12-04-angular-skills]] — Angular 공식 스킬을 새 Angular 22 앱의 같은 과제에 스킬 없음·스킬·`CLAUDE.md` 세 세션으로 시키고 `ng new --ai-config`와 `ng mcp`를 본 글(30분).
- [[2026-12-04-antfu-skills]] — Anthony Fu의 스킬 15개가 어디서 생성되고 어느 버전을 설명하는지 대조하고 vitest A/B와 antfu-upgrade-deps를 돌린 글(21분).
- [[2026-12-04-anthropic-skills]] — Anthropic 예제 스킬 20개 중 frontend-design·webapp-testing·skill-creator를 같은 주문 화면에 돌리고 라이선스·설치 스크립트·세 곳 사용법을 정리한 글(31분).
- [[2026-12-04-caveman]] — 말투 스킬 caveman을 설명 질문·과제 1에 A/B하고 사실 채점표·정가 비용을 잰 뒤, 프록시로 합성 빌드 로그·JSON을 줄이고 Claude Code UA 통과·되찾기·텔레메트리를 본 글(22분).
- [[2026-12-04-claude-plugins-official]] — Claude Code 공식 플러그인 디렉터리에서 개발용 열한 개를 골라 feature-dev·리뷰 툴킷·code-simplifier를 같은 주문 화면에 흉내 내고 보안·hookify·ralph-loop 훅을 직접 돌린 글(26분).
- [[2026-12-04-context-engineering-skills]] — 컨텍스트 엔지니어링 스킬 20개를 에이전트 설계 과제에 A/B하고 분석자·눈가림 채점을 한 뒤, 스킬 속 인용 수치 7개를 원문과 맞춘 글(28분).
- [[2026-12-04-dev-browser]] — Puppeteer 스크립트로 브라우저를 다루게 하는 dev-browser를 QA 실험대에서 세 번(같은 조건 2회, 소스 금지 1회) 돌린 글(21분).
- [[2026-12-04-emilkowalski-skills]] — Emil Kowalski의 스킬 21개를 확인 모달 애니메이션 A/B, 레이아웃 밀림 수정, 최악 데이터 시험에 써 본 글(26분).
- [[2026-12-04-expo-skills]] — Expo 공식 스킬 25개를 SDK 58 앱 A/B와 SDK 57→58 업그레이드에 써 보고 agent-cli·MCP·`create-expo-app` 설정을 본 글(32분).
- [[2026-12-04-gstack]] — gstack을 가짜 HOME에 setup하고 위험 명령 가드, `/review`, 심은 버그 `/qa`, 바깥 연결과 로컬 기록을 확인한 글(29분).
- [[2026-12-04-i-have-adhd]] — 답 형식 스킬 i-have-adhd를 같은 질문 다섯 개로 스킬 없음·caveman과 세 세션 비교하고 훅·자체 평가를 본 글(24분).
- [[2026-12-04-karpathy-skills]] — Karpathy가 만들지 않은 규칙 네 개짜리 `CLAUDE.md`를 같은 FE 과제 1·2와 모호한 과제 3으로 시험하고 출처·라이선스를 확인한 글(31분).
- [[2026-12-04-mattpocock-skills]] — Matt Pocock의 스킬 40개를 같은 예제에 넣고 과제 1, 시간대 버그 진단, grill-me → to-spec → to-tickets, git 가드 훅을 돌려 본 글(27분).
- [[2026-12-04-nextjs-skills]] — Next.js 레포 안 공식 스킬 7개로 심은 버그 3개 수정 A/B와 번들 줄이기를 하고 Next.js 16.5의 AGENTS.md·MCP 기본값을 본 글(18분).
- [[2026-12-04-planning-with-files]] — planning-with-files로 끊긴 작업을 이어 하기 A/B(2초 간격 사본에서 끊긴 지점 고르기)를 하고 훅 재주입·심은 계획 파일·캐시를 본 글(26분).
- [[2026-12-04-playwright-cli]] — Playwright CLI 스킬과 스킬 없는 Playwright 스크립트 기준선을 같은 QA 실험대에 돌리고 Playwright MCP와 토큰을 잰 글(16분).
- [[2026-12-04-playwright-skill]] — Playwright 코드를 에이전트가 짜게 하는 playwright-skill에 심은 버그 다섯 개로 QA를 맡긴 글(17분).
- [[2026-12-04-react-doctor]] — React Doctor로 에이전트가 짠 React 78벌과 QA 실험대를 검사하고 스킬 세션·바깥 전송·설치기를 본 글(26분).
- [[2026-12-04-shadcn-skills]] — shadcn 공식 스킬로 에이전트가 기억 대신 CLI로 컴포넌트를 받는지 A/B하고 Radix → Base UI 이전과 MCP 서버를 본 글(27분).
- [[2026-12-04-skills-cli]] — `npx skills`와 skills.sh를 가짜 HOME·가짜 업스트림으로 돌려 설치 위치, 잠금 파일 복원, 텔레메트리 값, 보안 감사 표시의 근거, find-skills A/B를 본 글(30분).
- [[2026-12-04-skillspector]] — NVIDIA SkillSpector로 스킬 레포 14곳을 검사해 Fieldbook 주의점과 맞추고 skill-inspector A/B를 돌린 글(32분).
- [[2026-12-04-superpowers]] — Superpowers를 넣은 세션과 기준선에 같은 날짜 필터와 같은 버그를 맡겨 질문·설계·계획·테스트·시간을 비교하고 에이전트별 부트스트랩과 비주얼 컴패니언 텔레메트리를 본 글(23분).
- [[2026-12-04-tanstack-intent]] — TanStack Intent로 가짜 라이브러리에 스킬을 싣고 검증한 뒤 소비 프로젝트·훅·Table v9 과제 세 세션으로 패키지에 실린 스킬을 본 글(19분).
- [[2026-12-04-taste-skill]] — taste-skill을 관리자 화면과 지어낸 카페 홈페이지에 맡기고 뽑기·사진·검사기·Stop 훅 게이트를 본 글(33분).
- [[2026-12-04-trailofbits-skills]] — Trail of Bits 보안 스킬을 취약점 12개·미끼 3개 예제에 스킬 유무와 semgrep+fp-check로 시험하고 Semgrep 글롭 버그를 재현한 글(23분).
- [[2026-12-04-ui-ux-pro-max]] — 디자인 데이터베이스 스킬 UI UX Pro Max를 관리자 표 화면과 retheme 프롬프트에 써 보고 검색·생성기·설치 경로를 본 글(21분).
- [[2026-12-04-vercel-agent-skills]] — Vercel 공식 스킬 9개로 UI 리뷰 정확도, 디자인 다듬기, 성능 리뷰, 실행 때 받던 규칙과 배포 스킬을 본 글(27분).
- [[2026-12-04-vue-skills]] — 비공식 Vue 스킬을 Vue 3로 옮긴 같은 주문 화면에 요청 네 개로 스킬 있음/없음 비교한 글(24분).

## 원문별 관계·수치·미해결

원문마다 relations·metrics·open_questions 파일이 무엇을 담는지는 `_index-by-source.md`에 한 줄씩 있다(2026-12-04에 이 파일의 100KB 한도 때문에 옮김). 파일은 `relations/<원문>.md`, `metrics/<원문>.md`, `open_questions/<원문>.md`로 바로 열어도 된다.

## 위키 안내

- [[cautions]] — 실행하며(일부는 문서·코드로만) 찾은 주의점 350개(high 27, medium 139, low 184; was 325개 until 2026-12-04 다섯째 스킬 묶음 여섯 글, 그 전에는 297개·277개·251개· 228개·217개·207개·203개·172개·147개)의 첫 파일: 등급 정의, high 1~27번, 여러 도구에서 반복되는 패턴(텔레메트리 끄는 변수의 함정, 일부만 보고 성공을 보고하는 스캐너, 원문과 다른 스킬 속 수치, 큰 하네스를 깔기 전 판단법, 끈다고 다 꺼지지 않는 전송, 문서와 코드가 다른 안전 설명, 이름과 다른 격리 경계, 승인 우회 플래그, 다른 도구의 키 빌려 쓰기, 묻지 않는 전역 설치, 토큰을 대화에 출력하는 스킬, 버전 고정 없이 받아 쓰는 스킬·규칙, 가드 훅이 막는 범위 등)이다.
- [[cautions-medium]] — medium 28~166번: 같은 네트워크에 열리는 서버, 확인 없이 도는 에이전트·서브에이전트, 지시 주입(MCP 서버가 보낸 스킬 포함), 코드 모드의 실행 범위(Node `vm`, Claude Code Code Mode), 모델 제공자 쪽 세션 보관, 디스크에 남는 민감한 값, 다른 도구의 키·로그인 빌려 쓰기, 기본 텔레메트리, 짝지은 모바일 앱의 원격 조작 권한, 홈·전역 설정과 셸 설정을 바꾸는 설치(스킬 하네스 setup의 전역 훅 포함), 묻지 않는 전역 패키지 설치 스크립트, 의존 도구가 없으면 열리는 가드 훅, 실제 저장소에 이슈를 올리는 트래커 스킬, GB 단위 디스크, 둘째 스킬 묶음의 플러그인 훅이 받는 SDK와 턴마다 diff를 보내는 리뷰 훅, 묻지 않는 공개 임시 배포·`npm install -g`, 실행 때 `main`에서 받는 규칙, 홈 `.env`의 키를 읽는 스크립트, 쿠키 저장 파일, `npx shadcn@latest` 허용, 다섯째 스킬 묶음의 받은 레포 계획 파일 주입·`ANTHROPIC_BASE_URL`을 바꾸는 setup·평문 원본 저장소·skills.sh 감사 표시·Semgrep 글롭 버그.
- [[cautions-low]] — low 167~350번: 엉뚱한 화면 조작, 조용한 실패(코드 모드 스크립트의 부분 반영 포함), PTC 컨테이너 보관, 가벼운 텔레메트리·업데이트 확인, 폴더 밖 캐시·임시 파일, 디스크 크기, 라이선스·이름 충돌, 실행 편의, 도구를 겹쳐 쓸 때의 입력 충돌·환경변수 상속, 스킬 묶음의 작은 주의점(업데이트 확인·로고 텔레메트리, `claude -p` 평가 스크립트, 포트를 가로채거나 남기는 헬퍼, 파일을 고쳐 쓰는 훅, 하위 세션이 폴더 밖에 쓰는 파일, 이름 빌린 레포와 스킬별 라이선스), 둘째 묶음의 규칙 없이 도는 훅·무제한 반복 훅·스킬 앞머리 Stop 훅, TypeScript 7 LSP, 대역 사진·가정 가격, 묻지 않은 배치 변경, `.claude/skills`를 훑는 Tailwind v4, 다섯째 스킬 묶음의 Semgrep 익명 ID·버전 없는 룰·PATH shim 훅·CC-BY-SA, 캐시 데우기·compress·Claude Code를 줄이지 않는 프록시, `.planning/` 커밋, `update -y` 덮어쓰기·전역 find-skills 질문, 원문과 다른 스킬 속 수치.
- [[cautions-history]] — 주의점 번호를 다시 매긴 기록(묶음마다 넣은 항목, 인박스와 등급을 달리 둔 이유, 직접 본 항목, 옛 번호 대응표). 2026-12-04 다섯째 스킬 묶음 때 cautions에서 옮겼다.
- `_index-by-source.md` — 원문마다 relations·metrics·open_questions 파일이 담은 것 한 줄씩(이 파일에서 옮김).
- `SKILL.md` — 에이전트가 이 위키를 읽는 법이다.
- `_schema.md` — 위키 구조와 작성 규칙이다. 위키에 쓰기 전에 읽는다.
