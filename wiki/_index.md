---
name: _index
description: Fieldbook 위키의 첫 화면. 질문 종류별로 열 파일을 알려 주는 Where to start 지도와, 파일마다 한 줄 설명을 영역별로 묶은 목록. 위키에서 무엇을 어디서 찾을지 모를 때 가장 먼저 읽는다.
---

## Where to start

- 처음이면 → `SKILL.md`(읽는 법), 그다음 아래 목록. 실행 여부부터 본다: 원문 태그 `문서 정리`나 노드 `status: reference-only`는 문서·코드로만 본 것이다. 다섯째 묶음 일곱 글(distilly, gpui, legacy-modernization-agents, git-ai, thinkrail, open-design, openagents)은 전혀 실행하지 않았고, paperclip·ecc·knowledge-work-plugins·elephant-goldfish-model·nvdriver(Rust 코어 호스트 테스트만)·knowledge-wiki(Fieldbook 위키 명령만)·skills-over-mcp(프로토콜만)·orca-herdr(Herdr만 가짜 에이전트로, Orca는 CLI 도움말과 문서로만, [[orca]]는 reference-only)는 일부만 실행했다(partly-tried). "문서에 따르면", "코드로만", "실행 안 함", `(추정)` 줄은 실행 결과가 아니다. 잰 숫자·확인 못 한 것은 `metrics/<원문>.md`, `open_questions/<원문>.md`(`RESOLVED`는 뒤 원문이 답한 것), 근거 원문은 `sources/`
- 보안·주의점 → [[cautions]](등급 정의, high, 반복 패턴), [[cautions-medium]], [[cautions-low]]. 바깥 요청(비밀값 유출, 사내 주소·클라우드 메타데이터)을 한 길목에서 막거나 MCP 서버를 감싸 검사 → [[pipelock]], 프록시를 건너뛰는 클라이언트·TLS·격리와 바깥 연결 재는 법 → [[agent-egress]], 숨은 지시·도구 설명 오염·서버가 보낸 스킬 → [[prompt-injection]]. 설치 전 점검(dry-run 먼저, 스킬 단위로 고르기, 정적 검사기 등급만 믿지 않기) → [[cautions]]의 큰 하네스 판단 패턴, [[ecc]], [[agentshield]]. 승인 우회 플래그로 띄우는 도구, 동의 전에 켜진 분석, 셸 설정을 고치는 설치, 격리·검증이라는 이름과 실제 경계, 승인 단위가 바뀌는 코드 모드·서버 스킬 → [[cautions]]의 반복 패턴
- MCP와 그 위의 새 방식: MCP 서버 비교·등록, 도구 정의 토큰 크기, 2026-07-28 `server/discover` → [[mcp]](서버 비교표). MCP 서버가 도구와 함께 스킬을 보내는 Skills over MCP(SEP-2640, Claude Code 공개 베타, 버전 승인·무시되는 머리말 필드) → [[skills-over-mcp]]. 모델이 도구를 하나씩 부르는 대신 코드를 쓰게 하는 코드 모드(Cloudflare, Claude API, Claude Code·Codex 실험 기능)와 그 격리 → [[code-mode]]
- 스킬·플러그인·호스트 에이전트: 스킬·플러그인·훅 설치 → [[agent-skills]], 팀 스킬을 플러그인으로 묶기·설치 없이 재기(`claude plugin validate`·`details`) → [[plugin-format]], [[knowledge-work-plugins]], Cowork 앱 → [[cowork]]. 호스트 에이전트·지침 파일 → [[claude-code]], [[codex]], [[agents-md]], 서브에이전트 역할 파일 → [[agency-agents]], 실존 인물을 스킬로 만드는 도구와 동의·사칭 문제 → [[distilly]](문서 정리)
- 레거시 현대화(as-is → to-be) → [[legacy-modernization]](단계별 지도): 소스 없는 as-is 번들 [[rea]], 너비별 기록·to-be 픽셀 비교 [[craft-anything]], 계획 리뷰 [[plannotator]], 현대화 기간 화면 도우미 [[page-agent]], 명세를 as-is 코드와 맞대 맥락 없는 리뷰어에게 [[elephant-goldfish-model]], 이관 전 "지금 하는 일" 정리 [[floorplan]], estate 단위 이관 순서·근거 게이트·이름 보존 점수 [[legacy-modernization-agents]](문서 정리). 낯선 코드베이스 이해·온보딩, 코드 지도 → [[code-understanding]](두 도구 비교), [[understand-anything]](지식 그래프·코드 해설), [[floorplan]](쉬운 말 지도)
- 화면·배포물·성능: 콘솔·네트워크·성능 진단 [[chrome-devtools-mcp]], 너비별 스크린샷·디자인 토큰·픽셀 비교 [[craft-anything]], 에이전트에게 보이는 화면 텍스트와 페이지 내장 자연어 에이전트 [[page-agent]], 배포 번들이 소스맵 원본이나 키를 흘리는지·소스 없는 번들·Electron ASAR에서 라우트·API·IPC 뽑기 [[rea]], [[source-maps]], Node 스크립트의 느린 함수 찾기·Rust로 옮기기 [[fast-anything]]
- 로컬 LLM용 GPU 드라이버·리눅스 커널 모듈: NVIDIA 독점 커널 드라이버를 Rust로 바꾸는 도구의 구조(C shim + Rust 코어, GSP-RM), 자체 측정 벤치마크와 검증, README와 코드의 어긋남, 커널·오버클럭·라이선스·공급망 위험, VFIO VM 평가 → [[nvdriver]](문서 정리, 호스트 테스트만), 하드웨어를 만지는 에이전트용 `AGENTS.md` 예 → [[agents-md]]
- 디자인과 그림: 새 마케팅·소개 페이지에서 'AI 티'를 막고 렌더 린트 → [[hallmark]], 있는 페이지의 'AI 티' 검사·다듬기 → [[impeccable]], 세 정의 비교 → [[ai-slop]], 팀 디자인 규칙 → [[design-systems]], 브리프로 HTML 시안을 만드는 디자인 앱과 `DESIGN.md` + `tokens.css` 패키지 → [[open-design]](문서 정리). 다이어그램: 정적 브랜드 그림 → [[diagram-design]], 눌러 보는 코드 기반 구조도·구조 비교 → [[archify]], 자주 고치는 문서 그림 → [[mermaid]]
- 리뷰와 스펙: 코드 변경 전 에이전트 계획을 사람이 리뷰 → [[plannotator]], [[claude-code]](훅 결정 JSON), 설계 결정을 코드 옆 스펙으로 → [[thinkrail]](문서 정리), 게이트 위치 비교 → [[spec-driven-development]]. AI 코드 리뷰 → [[code-review]], [[open-code-review]](LLM이 지적), [[ponytail]](군더더기·의존성), [[promptfoo]](프롬프트 회귀 테스트를 PR 게이트로), [[elephant-goldfish-model]](구현 전 명세를 대화 없는 서브에이전트가), [[knowledge-work-plugins]](역할 플러그인의 code-review 스킬). 에이전트가 쓴 코드를 무엇으로 믿을지: 계약을 빌드 때 증명 → [[truss]], 녹화한 실제 호출로 대조 → [[fast-anything]], 계약부터 리뷰 → [[code-review]]
- 여러 코딩 에이전트를 한곳에서 → [[agent-orchestration]](비교). 에이전트가 실제로 도는 작업 공간·터미널 층: 작업마다 워크트리·에이전트 터미널·브라우저 탭과 diff 리뷰·모바일을 주는 데스크톱 ADE [[orca]](문서 정리, 기본 전권 실행 플래그 주의), pane마다 working·blocked·idle을 알려 주고 떼었다 붙이는 터미널 런타임 [[herdr]], Orca 터미널 안에서 Herdr를 돌리는 방법·이점·대가(이슈 근거, 환경변수 상속) → [[herdr]]의 Herdr inside Orca. 오케스트레이터: 조직도·작업판·예산 [[paperclip]](생성 즉시 검증, 배정 즉시 깨우기, 구독 사용량 $0 주의), 여러 사람이 스레드에서 부르고 승인하는 협업 공간 [[openagents]](문서 정리, 승인 우회 실행 주의), 큰 레포 한 브랜치에 동시 착륙 [[git-ai]](문서 정리). 에이전트가 덜 짜고 플랫폼 기능을 쓰게 → [[ponytail]](무엇을), [[modern-web-guidance]]·[[baseline]](어떻게, 브라우저 지원 기준). 에이전트 프레임워크·UI: TypeScript 에이전트·워크플로·MCP 내놓기 [[mastra]], 에이전트가 화면을 그리게 [[a2ui]], [[ag-ui]], [[a2a]], Rust 네이티브 데스크톱 UI(Electron 대안) [[gpui]], [[gpui-kit]], [[gpui-ce]](문서 정리)
- 검색·기억·지식 위키: 문서·한국어 검색 → [[hybrid-search]], [[korean-search]], [[embeddings]], [[qmd]], 세션 기록 검색의 조사 문제 → [[agentsview]], [[agentmemory]]. 세션 사이에 결정 잇기 → [[agent-memory]](방식 비교), [[agentmemory]](훅 자동 기록 서버), 지난 세션·토큰 비용·세션 헬스 → [[agentsview]], 결정을 레포의 스펙 문서로 → [[thinkrail]], 세션 파일 위치 → [[claude-code]]·[[codex]]. 문서 묶음을 출처 붙은 에이전트용 위키로 한 번 증류하는 패턴, 이 위키 형식(`[source | as-of]`, CONFLICT, `was X until`, 단일 작성자, Current picture, `_inbox`)의 원본과 비용 모델, 로컬로 옮길 때 빠지는 것 → [[knowledge-wiki]]
- LLM 호출과 컨텍스트: 여러 모델과 키를 한곳으로(게이트웨이, 가상 키·예산·폴백) → [[llm-gateway]], [[bifrost]]. 에이전트에 넘길 로그·JSON 토큰 줄이기 → [[context-compression]], [[headroom]](무엇이 빠지는지 먼저), 도구 정의·중간 결과 토큰 줄이기 → [[mcp]], [[code-mode]]. 프롬프트 회귀 테스트·CI 게이트·레드팀, 채점 모델로 위키 대 원문 비교 → [[llm-evals]], [[promptfoo]]. 모델 가격표 → [[litellm]]

## 도구

- [[a2ui]] — 에이전트가 JSON으로 보낸 컴포넌트 목록을 앱이 등록한 카탈로그로만 그리는 프로토콜·렌더러로, 키 없이 React·Lit 렌더와 A2A 3턴을 돌려 봤다.
- [[agency-agents]] — 18개 분야 역할 283개를 Claude Code 서브에이전트 형식 마크다운으로 모은 페르소나 모음과 17개 도구용 변환·설치 bash 스크립트로, Frontend Developer를 붙인 세션과 안 붙인 세션에 같은 React 표 과제를 줘 핵심은 같고 코드만 45% 늘어난 것을 봤다.
- [[agentmemory]] — 코딩 에이전트의 세션을 훅으로 모아 로컬 서버에서 BM25·그래프로 찾고 MCP 도구 48개·뷰어·리플레이로 꺼내는 메모리 서버로, 키 없는 모드에서 합성 세션 저장·검색·리플레이를 해 봤고 뷰어 포트가 토큰 없이 세션 전체를 내주는 것을 확인했다.
- [[agentshield]] — Claude Code 설정(CLAUDE.md, settings.json, .mcp.json, 훅, 에이전트 파일)을 정적으로 검사해 A~F 등급을 매기는 검사기(npm `ecc-agentshield`)로, 위험 샘플에서 `bypassPermissions`·`curl | bash` 훅·하드코딩 토큰은 잡고 한국어 위험 지시와 stdin 외부 전송 훅은 놓쳤으며, 빈 폴더가 A인 평균 점수와 `--path` 없이 `~/.claude`를 읽는 기본값을 확인했다(partly-tried).
- [[agentsview]] — Claude Code·Codex 세션 파일을 로컬 SQLite에 모아 127.0.0.1 웹·CLI·MCP로 대화, 검색, 토큰·비용, 세션 헬스를 보여 주는 Go 바이너리로, 가짜 세션 7개로 비용 계산·헬스·비밀값 탐지와 바깥 연결을 확인했다.
- [[archify]] — 에이전트가 타입이 정해진 JSON으로 다이어그램 10종을 쓰면 렌더러가 배치하고 실제 Chrome 검사를 거쳐 인터랙티브 HTML 한 파일로 내주는 스킬로, 코드 근거를 검증한 Fieldbook 구조도와 캐시 미스 시퀀스를 그리고 진단·구조 비교를 써 봤다.
- [[astryx]] — Meta의 React 19 디자인 시스템과 에이전트용 CLI·MCP로, 회원 관리 화면을 266줄에 만들고 테마를 말로 바꿔 봤다.
- [[bifrost]] — 여러 LLM 공급자를 OpenAI 호환 API 하나로 묶고 가상 키·예산·폴백·캐시·로그와 MCP 게이트웨이를 얹은 Go AI 게이트웨이로, 가짜 업스트림 두 개 앞에 세워 키 없이 분산(67:33)·폴백·예산 402·캐시·MCP 도구 실행을 확인했고 localhost CORS와 기본 로그 보관을 조심해야 했다.
- [[chrome-devtools-mcp]] — 에이전트가 Chrome의 콘솔·네트워크·성능 트레이스를 텍스트로 읽는 MCP 서버로, 망가뜨린 데모 진단과 as-is/to-be 비교에 써 봤다.
- [[claude-code]] — 위키 도구들이 MCP·플러그인·스킬·훅·서브에이전트로 붙는 호스트 코딩 에이전트의 참고 노드로, 등록 명령, 훅 결정 JSON(`PermissionRequest`), 다른 도구가 `claude`를 띄우는 플래그, 세션 파일(`~/.claude/projects`)을 읽는 도구, 기본 서브에이전트를 모았다. 설치 없이 플러그인 재기(`claude plugin validate`·`details`), 서브에이전트에 들어가는 프로젝트 지침 파일, Claude Code를 어댑터로 붙이는 Paperclip, 승인 우회 플래그로 띄우는 OpenAgents·Open Design, 에이전트 팀 공식 문서 사실도 있다. 실험 기능 Code Mode(v2.1.323, `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1`, `REPL`, `-p` 지원은 문서 대 CHANGELOG 2.1.332 CONFLICT)와 MCP 서버 스킬(공개 베타, 버전 승인, `disableDirectMcpSkills`, v2.1.331 대 2.1.332 CONFLICT)을 문서로 정리했다.
- [[codex]] — 위키 도구들이 Claude Code와 함께 지원하는 호스트 에이전트 `codex`의 참고 노드로, 어떤 도구가 Codex를 찾거나 승인 없이 띄우고 `~/.codex` 설정을 쓰는지, 세션 파일(`~/.codex/sessions`)을 누가 읽는지 모았다. OpenAgents 커넥터의 `--dangerously-bypass-approvals-and-sandbox`, Open Design의 `~/.codex/auth.json` 키 차용도 있다. 개발 중인 코드 모드 `code_mode`(codex-cli 0.172.0에서 under development·기본 꺼짐, `features.code_mode.enabled`, V8 isolate `exec`)도 있다.
- [[cowork]] — 역할별 플러그인을 claude.com/plugins에서 설치해 쓰는 Claude 데스크톱 앱 작업 모드의 참고 노드로, 실행하지 않고 문서·공식 이미지·다른 도구 설정에 나온 사실만 모았다.
- [[craft-anything]] — 웹사이트·앱·게임을 조사하고 코딩 에이전트에게 다시 만들게 한 뒤 세 너비에서 픽셀 비교하는 Rust 앱 겸 도구 332개짜리 CLI·MCP 서버로, Fieldbook 목록 화면을 MCP로 캡처하고 한 조각을 직접 다시 만들어 비교해 봤다.
- [[diagram-design]] — 에이전트가 52가지 다이어그램을 브랜드에 맞춘 HTML 파일 하나(인라인 SVG)로 그리게 하는 스킬로, 검사 스크립트와 stdio MCP 검사 서버까지 써서 Fieldbook 구조도 등 세 장을 그려 봤다.
- [[distilly]] — 실존 인물의 메시지·문서·공개 자료로 Work + Persona "Person Profile" 스킬을 만드는 메타 스킬(옛 colleague-skill)로, 동의·개인정보 문제로 실행하지 않고 문서·코드로만 수집 범위, 1인칭 사칭 위험, owner·Work·팀 기준 같은 대안을 정리했다(reference-only).
- [[ecc]] — Claude Code 중심 에이전트 하네스 묶음(에이전트 72, 스킬 328, 명령 99, 훅 28)으로, 설치 계획을 dry-run으로 세어 core 프로필이 `~/.claude`에 파일 734개와 훅 28개를 넣는 것을 봤고 FE 스킬 세 개(inherit-legacy-style, browser-qa, click-path-audit)를 읽었다(partly-tried).
- [[elephant-goldfish-model]] — 맥락을 가진 Elephant가 명세를 쓰고 대화 없는 Goldfish 서브에이전트가 문서와 참조 자료만 읽고 리뷰하는 마크다운 전용 플러그인(Google 레포)으로, review-loop를 Goldfish 2명 × 2라운드 돌려 심은 빈틈 3/3과 수정 중 생긴 오류를 찾았다(partly-tried).
- [[fast-anything]] — 앱을 프로파일링해 느린 순수 함수만 코딩 에이전트가 Rust로 옮기게 하고 녹화 호출로 검증해 바꿔 끼우는 CLI·MCP 서버로, Node diff 함수 하나를 옮겨 8.1배(JS로 고쳐도 6배)를 봤다.
- [[floorplan]] — 의존성 없는 Node 스크립트와 에이전트가 나눠 코드베이스를 쉬운 말 대화형 지도(floorplan/index.html)로 만드는 Claude Code·Codex 스킬로, Understand-Anything과 같은 jQuery·JSP 레거시 샘플에 SKILL.md 절차를 따라 돌리고 비교했다(partly-tried).
- [[git-ai]] — feder-cr/git-ai(gitai, 내부 이름 Graft): Anthropic Scion 글을 따라 Gitaly를 포크한 서버 중심 버전 관리 서버와 `.git` 없는 sparse 작업 공간 CLI `graft`로, 에이전트 여럿이 한 브랜치에 착륙하는 구조(`UserLand`, 배치), storage core, worktree·얕은 sparse 클론과의 차이, NOASSERTION 라이선스를 문서로만 정리했다(reference-only). AI 코드 추적 확장 git-ai-project/git-ai와 다른 도구다.
- [[gpui]] — Zed 편집기의 Rust UI 프레임워크(GPU 가속, Tailwind식 스타일 API)로, 세 갈래(`gpui-pre`, GPUI Fast, GPUI-CE), 요소 모델, 캔버스 한 장인 웹 플랫폼을 문서·코드로만 정리했다(reference-only).
- [[gpui-ce]] — GPUI의 커뮤니티 포크로, 선언형 전환, backdrop blur, 부드러운 모서리, ring, RTL, 실험적 핫 패칭과 0.3.0의 깨지는 변경을 문서·코드로만 정리했다(reference-only).
- [[gpui-kit]] — GPUI 위의 Rust 데스크톱 컴포넌트 라이브러리(75개 이상, JSON 테마, DataTable·Editor·Dock, WASM 갤러리는 시연용)로, React·Tailwind 대응, 층 구조, 웹 한계를 문서·코드로만 정리했다(reference-only).
- [[hallmark]] — 새 페이지를 지을 때 'AI 티'를 막는 디자인 스킬(바닥 규칙 16개, 테마 50개 뽑기, 골격 21개, 렌더 린트 `sloplint` 게이트 105개, 서브에이전트 리뷰 두 번)로, Fieldbook 소개 페이지를 3 FAIL에서 0 FAIL·0 REFLEX까지 지어 봤다.
- [[herdr]] — 코딩 에이전트를 터미널 pane에 살려 두고 pane마다 working·blocked·idle을 알려 주는 Rust 터미널 런타임으로, 0.9.5 릴리스 바이너리를 가짜 HOME에서 가짜 에이전트 셋으로 돌려 상태 구분(`agent wait --until blocked` 1.08초), 떼었다 붙이기(뗀 8초 동안 계속 실행), herdr.dev 업데이트·감지 규칙 확인 2건, pane이 서버를 처음 띄운 터미널의 `ORCA_*` 변수를 물려받는 것을 확인했다(partly-tried).
- [[headroom]] — 도구 결과를 LLM 앞에서 로컬 압축하고 원본은 hash로 되찾게 하는 라이브러리·프록시·MCP 서버로, FE 샘플에서 API JSON 93% 절감·행 보존, 빌드 로그는 원인 줄 누락, 기본 비콘 켜짐을 확인했다.
- [[impeccable]] — 에이전트용 디자인 명령 24개 스킬과 LLM 없는 'AI 슬롭' 탐지기(규칙 62개)로, 뻔한 랜딩 페이지를 검사하고 critique·polish로 렌더링 지적을 34건에서 1건으로 줄여 봤다.
- [[knowledge-work-plugins]] — Anthropic의 역할별 Claude 플러그인 모음(레포 안 22개, 스킬 225, MCP 186)으로, 플러그인 형식을 세고 `claude plugin validate`·`details`로 설치 없이 쟀으며 커넥터 없이 도는 code-review(심은 문제 8/8)·accessibility-review를 합성 입력으로 돌렸다(partly-tried, 문서 정리).
- [[legacy-modernization-agents]] — Project Starforge(Azure-Samples/Legacy-Modernization-Agents): COBOL → Java·C# 이관 프레임워크로, 파서·정규식 스캐너가 만든 의존성 그래프(간선마다 `file:line`), 해시로 묶인 strict gate, 역할별 에이전트, 컴파일 게이트·parity 점수, 인증 없는 포털을 문서·코드로만 읽고 FE 화면 이관에 빌려 올 구조로 정리했다(reference-only).
- [[litellm]] — 직접 쓰지 않은 참고 노드로, Headroom의 핵심 의존성(`import litellm`만으로 GitHub raw의 모델 가격표 요청)이자 agentsview 비용 계산의 가격표 출처, 그리고 가격표를 시작할 때 받는 도구들(Bifrost 포함)의 비교다.
- [[mastra]] — 에이전트·워크플로·도구·MCP를 TypeScript로 정의하고 Studio에서 실행·추적하는 프레임워크로, 키 없이 가입 폼 워크플로와 내장 MCP 서버를 돌려 봤다. `MCPServer`의 `skills` 옵션(Skills over MCP 서버 쪽, 문서)과 내장 도구 정의 17,558토큰(2026-12-02)도 있다.
- [[mermaid]] — 텍스트로 쓰고 자동 배치하는 다이어그램 도구로, diagram-design과 같은 시퀀스를 그려 크기·모양을 비교했고 자주 고치는 문서 그림에 쓰자는 결론이 두 글에서 나왔다.
- [[modern-web-guidance]] — Chrome 팀의 에이전트용 웹 가이드 213개와 `legacy-scan` CLI로, 2015년식 샘플과 React 샘플에 돌려 봤다.
- [[nvdriver]] — NVIDIA 독점 리눅스 커널 드라이버 자리에 들어가는 `#![no_std]` Rust 커널 모듈(`nvidia_rs.ko`)로, 구조·제한 해제·자체 측정 벤치마크(8× V100)·설치 스크립트·위험을 문서·코드로 정리하고 Rust 코어 호스트 테스트만 돌려 984개 통과를 봤다. README의 V100 메모리 1107 MHz 기본값은 코드에서 순정으로 바뀌어 있었다(partly-tried).
- [[open-code-review]] — 파일 선별은 CLI가, 지적은 LLM이 하는 알리바바의 코드 리뷰 CLI `ocr`로, 키 없이 위임 모드를 써 봤다.
- [[open-design]] — 브리프를 받아 로컬 코딩 에이전트(Claude Code 등)로 HTML 프로토타입·덱을 만드는 디자인 작업 공간으로, `DESIGN.md` + `tokens.css`(TOKEN_SCHEMA 56개) 디자인 시스템, 'AI 티' 린트 16개, `bypassPermissions` 실행과 `od mcp install claude`(도구 22개, README의 "Read-only by default"와 다른 쓰기 도구 10개)를 문서·코드로만 정리했다(reference-only).
- [[openagents]] — Claude Code·Codex 등 로컬 코딩 에이전트와 사람을 한 스레드에 모으는 협업 워크스페이스(FastAPI·Next.js 서버, 커넥터 `agn`)로, 승인 우회 플래그로 띄우는 커넥터, 협조적 승인, 작업 폴더 SKILL.md의 토큰, 호스팅 대 로컬 데이터, 셀프호스팅 구성을 문서·코드로만 정리했다(reference-only).
- [[orca]] — 작업마다 git worktree·에이전트 터미널·브라우저 탭을 주고 diff 리뷰·`orca` CLI·SSH·모바일 앱·봇·자동화를 넣은 데스크톱 ADE로, 작성자가 쓰는 앱이라 CLI 도움말과 공식 문서로만 세션 유지 범위, 기본 전권 실행 플래그(`--dangerously-skip-permissions`), 텔레메트리, 모바일 페어링 권한, Herdr와의 비교와 겹쳐 쓰기를 정리했다(reference-only).
- [[page-agent]] — 스크립트 한 줄로 웹 페이지 안에 넣는 알리바바의 자연어 GUI 에이전트로, 레거시 스타일 관리 화면에서 검색·등록은 해냈고 캔버스 차트 앞에서는 삭제 버튼을 눌렀다.
- [[paperclip]] — AI 에이전트를 조직도·목표·예산·결재로 묶어 관리하는 오픈소스 서버·React 대시보드(npm `paperclipai`)로, 로컬 모드에 가짜 회사를 만들어 에이전트 생성 즉시 검증, 스케줄러를 꺼도 배정 즉시 깨우기, 기본 텔레메트리, 구독 사용량이 예산에 $0인 점을 확인했다(에이전트는 실행 안 함, partly-tried).
- [[pi-coding-agent]] — ThinkRail이 엔진으로 품은 pi 코딩 에이전트(`@earendil-works/pi-coding-agent`)의 참고 노드로, `~/.pi/agent` 구성과 pi를 지원 대상으로 적은 도구들(Distilly, Paperclip, OpenAgents, Open Design)을 모았다(reference-only).
- [[pipelock]] — 에이전트의 HTTP·MCP 트래픽에서 비밀값·SSRF·프롬프트 인젝션·도구 설명 오염을 검사하고 판정마다 서명 영수증을 남기는 Go AI 에이전트 방화벽으로, 로컬 가짜 서버로 키·메타데이터·영어 도구 오염·rug pull 차단과 영수증 변조 탐지를 확인했고 프록시를 건너뛴 요청, TLS를 풀지 않은 HTTPS, 돌려 쓴 지시, 한국어 도구 설명은 못 막았다.
- [[plannotator]] — 에이전트의 계획·파일·diff를 브라우저에서 줄 단위로 주석 달아 훅 결정 JSON이나 마크다운으로 돌려주는 로컬 리뷰 도구로, 계획 거절·버전 비교·승인과 diff 리뷰를 해 봤다.
- [[ponytail]] — 에이전트가 새 코드 대신 기존 컴포넌트·표준·브라우저 기본 기능부터 쓰게 하는 규칙 한 장과 `/ponytail-review`·`/ponytail-audit` 스킬로, 같은 FE 과제를 두 세션에 시켜 코드 양(63 대 33줄)만 달랐다.
- [[promptfoo]] — 프롬프트 × 프로바이더 × 테스트를 YAML과 어서션으로 채점하고 로컬 웹 뷰어로 비교하는 LLM 평가·레드팀 CLI로, 키 없이 aria-label 프롬프트 회귀 테스트(30케이스)·CI·echo 로그 검사를 돌리고 밖으로 나가는 요청을 기록했다.
- [[qmd]] — 마크다운을 SQLite에 색인해 키워드·벡터·하이브리드로 찾는 로컬 검색 CLI·MCP 서버로, 영어 README와 한국어 회의록에 써 봤다.
- [[rea]] — 앱·번들·바이너리를 에이전트가 역공학하게 하는 CLI(명령 217개)·MCP 서버(도구 274개)로, 직접 만든 Vite 번들에서 라우트는 다 찾았고 API 주소는 vendor 청크를 나눠야 보였으며 배포물 노출 점검이 가장 실용적이었다. `tools/list`는 UTF-8 412,649바이트(412,622는 도구 배열 문자열 길이), 도구 정의 82,922토큰이다(2026-12-02 code-mode 글).
- [[thinkrail]] — pi를 프로세스 안에서 돌리는 JetBrains 인큐베이터 에이전트 IDE로, 코드 옆 SPEC.md 스펙 그래프(`spec_*` 도구 8개)와 brainstorming 워크플로, git worktree 워크스페이스, 확인 없는 설치형 확장, 끌 수 없는 기본 분석을 문서·코드로만 정리했다(reference-only).
- [[truss]] — 에이전트가 쓰는 코드를 전제로 함수 계약(requires·ensures·effects·terminates)을 빌드 때 증명하는 프로토타입 언어로, cargo 23.5초 빌드 후 일부러 넣은 버그 5개를 모두 빌드 전에 막았고 자체 호스팅 C2=C3을 확인했다(partly-tried).
- [[understand-anything]] — 코드베이스를 tree-sitter 스크립트와 LLM 서브에이전트로 지식 그래프·투어·대시보드로 만드는 Claude Code 플러그인으로, jQuery·JSP 레거시 샘플에 /understand 절차를 손으로 돌려 봤다.

## 프로토콜·개념

- [[mcp]] — 직접 띄운 MCP 서버 열셋(Skills over MCP 실험 서버 포함)의 전송, 프로토콜 버전, 도구 수와 줄이는 법, 응답 모양, 등록 명령, 노출 범위와 Bifrost MCP 게이트웨이, 서버를 감싸 검사하는 Pipelock MCP 프록시를 비교한다. 문서·코드로만 본 Open Design `od mcp`(README "Read-only by default" 대 쓰기 도구 10개, CONFLICT)와 OpenAgents 워크스페이스 서버도 있다. 플러그인이 한꺼번에 등록하는 원격 서버(knowledge-work-plugins 186개)와 MCP 설정 정적 검사(AgentShield)도 있다. 2026-12-02에 도구 정의 토큰(rea 82,922 등, TS 변환은 rea만 줄어듦, `outputSchema`는 412개 중 1개)과 rea `tools/list` 바이트 정정, 서버가 스킬을 같이 보내는 확장(SEP-2640)과 2026-07-28 `server/discover` 실험 서버를 더했다.
- [[a2a]] — A2UI e2e에서 실제로 오간 A2A `message/stream` 메시지 모양과 3턴 흐름, OpenAgents 네트워크 모델 문서의 A2A 비교다.
- [[ag-ui]] — 돌려 보지 않은 AG-UI가 A2UI의 전송 바인딩으로 어떻게 소개되는지 모은 참고 노드다.
- [[agent-egress]] — 에이전트의 바깥 요청을 한 길목에서 검사·기록하는 계층(Pipelock)의 쟁점(프록시를 건너뛰는 클라이언트, TLS 가로채기와 CA 키, Linux 격리, 키 모양이 아닌 내용의 목적지 차단)과, 위키 글들이 도구의 바깥 연결을 잰 방법(기록·거절 프록시, egress-guard, 감사 훅, lsof)을 정리한다. 정적 검사기(AgentShield)가 stdin을 바깥으로 보내는 훅을 못 잡은 결과, 문서·코드로만 정리한 OpenAgents·Open Design·ThinkRail·gitai의 바깥 길도 있다.
- [[agent-memory]] — 코딩 에이전트의 세션 기록·결정을 세션과 에이전트를 넘어 꺼내 쓰는 방식(agentmemory 훅 기록, agentsview 세션 파일 색인, qmd 문서 검색, headroom `learn` 지침 파일, ThinkRail 스펙 문서)을 비교하고 세션 기록의 민감한 내용을 정리한다. 문서 묶음을 한 번 증류한 읽기 전용 위키(knowledge-wiki, 문서로만)를 여섯째 방식으로 더했다.
- [[agent-orchestration]] — 코딩 에이전트 여럿을 묶는 방식(Paperclip 조직도·예산, OpenAgents 스레드, Claude Code 서브에이전트·에이전트 팀)을 무엇으로 묶는지, 어디서 도는지, 승인이 실제로 막는지, 기록·비용이 어디 남는지로 비교하고, 결과를 착륙시키는 gitai와 결정적 게이트로 묶은 Starforge를 곁에 둔다. 리드 에이전트가 JavaScript 워크플로를 써서 미리 정한 에이전트 넷을 돌리는 Managed Agents 동적 워크플로(knowledge-wiki, 문서로만)와 Fieldbook 인박스 방식의 위험 경계도 있다.
- [[agent-skills]] — 스물일곱 도구가 스킬·플러그인·훅·보조 에이전트를 어디에 어떻게 설치하는지, `npx skills add`의 권한 경고·텔레메트리·well-known 출처, 컨텍스트를 아끼고 결과를 검증하는 방식, 같은 역할 파일이 서브에이전트도 스킬도 되는 경우, 스킬·페르소나 효과 비교를 정리한다. 스킬 머리말(`argument-hint`, `user-invocable`, `allowed-tools`, `disable-model-invocation`)과 가장 큰 묶음(ECC 328개), 결과물이 스킬인 메타 스킬(Distilly), 스킬 목록 예산(ThinkRail)도 있다. MCP 서버가 스킬을 나르는 Skills over MCP 경로(로컬 파일 없음, Claude Code가 권한·훅 머리말 필드를 무시)와 표준 공개 시점도 있다.
- [[agents-md]] — Astryx `init`, Next.js `next dev`, Mastra 템플릿이 AGENTS.md·CLAUDE.md를 쓰고 고치는 방식과, Ponytail 축약판·archify 전역 규칙 줄이다. 서브에이전트 리뷰어에게도 지침 파일이 들어가는 점(EGM)과 에이전트 작성을 전제한 레포(Truss), `~/.claude/CLAUDE.md`에 owner 요약을 넣는 Distilly, `AGENTS.md`의 SDD 섹션(ThinkRail)도 있다.
- [[ai-slop]] — 'AI가 만든 티'를 Impeccable(있는 페이지 탐지)과 Hallmark(새 페이지 예방), 문서·코드로만 본 Open Design(생성 루프 안 린트 16개)이 각각 어떻게 규칙으로 정의하고 검사하는지 비교한다.
- [[baseline]] — modern-web-guidance의 `set-baseline`과 가이드의 브라우저 지원 데이터(web-features, MDN)다.
- [[code-mode]] — 모델이 MCP·내장 도구를 하나씩 부르는 대신 도구 API를 부르는 코드를 쓰게 하는 코드 모드를 Cloudflare Code Mode, Claude API 프로그래매틱 도구 호출, Claude Code Code Mode(v2.1.323 실험), Codex `code_mode`(개발 중)로 비교하고, 띄워 본 MCP 서버 다섯의 도구 정의 토큰(TS 변환은 rea만 줄어듦)과 가짜 DevTools 데모의 컨텍스트 12,800 → 1,845토큰, Node `vm` 탈출을 실측했다(partly-tried).
- [[code-review]] — open-code-review 위임 리뷰, Ponytail 리뷰, Impeccable critique, Hallmark 렌더 린트에서 얻은 AI 리뷰 교훈과, 사람 리뷰를 에이전트에게 넘기는 Plannotator다. 역할 플러그인의 code-review 스킬(심은 문제 8/8), 구현 전 명세 리뷰(Elephant-Goldfish Model), 계약부터 리뷰하자는 아이디어(Truss), ThinkRail `reviewing-a-pr` 단계 스킬(문서)도 있다.
- [[code-understanding]] — 코드베이스 이해·온보딩 도구 묶음으로, Understand-Anything과 Floorplan을 같은 레거시 샘플에 돌린 비교(스크립트가 찾은 연결 0개, 지침·출력 크기), 결정적 추출·LLM 판단의 경계, 비용을 정리한다. 간선을 파서·스캐너가 만드는 COBOL estate 그래프(Starforge, 코드로만)도 있다.
- [[context-compression]] — 도구 결과·로그·HTML을 모델 앞에서 줄이는 방식과 위험(원인 줄 누락, hash 없는 손실, 되찾을 때 원본보다 커지는 턴, 토크나이저에 따라 바뀌는 절감률)을 Headroom 결과로 정리한다. 압축 대신 중간 결과를 샌드박스에 두는 코드 모드(데모 컨텍스트 12,800 → 1,845토큰)와 비교한다.
- [[design-systems]] — 에이전트가 디자인 시스템을 지키게 하는 장치(Astryx CLI·doctor, A2UI 카탈로그), 팀 디자인 규칙 검사(Impeccable DESIGN.md), 브랜드·as-is 토큰(diagram-design, craft-anything), 재료만 정하는 테마(Hallmark), 문서·코드로만 본 `DESIGN.md` + `tokens.css` 패키지(Open Design)와 Rust 데스크톱 JSON 테마(GPUI Kit)다.
- [[embeddings]] — qmd의 기본·한국어 임베딩 모델과 chunk 설정, modern-web-guidance의 미리 계산한 벡터다.
- [[hybrid-search]] — BM25와 벡터를 RRF로 합치는 검색을 qmd와 modern-web-guidance에서 보고 모드 고르는 법을 정리한다.
- [[knowledge-wiki]] — 문서 묶음을 Managed Agents 동적 워크플로 한 번(추출 → 해소 → 분석 → 정리)으로 출처 붙은 마크다운 위키에 증류하고 분석가가 읽기 전용으로 답하게 하는 Anthropic quickstart이자 이 위키 형식(Agent Knowledge format)의 원본이다. 원본의 파이프라인·스키마·자체 벤치마크를 문서로 정리하고, Fieldbook 위키에 `wiki.py`를 돌려 옮긴 방식과 빠진 것(버전 기록, 실행 기록, 강제된 읽기 전용)을 비교했다(partly-tried, 문서 정리).
- [[korean-search]] — 한국어 질의가 키워드(FTS5 낱말 단위, 띄어쓰기 토큰 + 앞부분 일치)·벡터·질의 확장에서 어떻게 빗나가고 어떻게 우회하는지를 qmd, modern-web-guidance, agentmemory, agentsview로 본다. ThinkRail `spec_search`는 문서로만 봤다(한국어는 추정).
- [[legacy-modernization]] — 레거시 화면 현대화의 단계(온보딩, "지금 하는 일" 정리, 명세 리뷰, 소스 없는 번들 조사, 스캔, as-is 기록, 계획 리뷰, 다시 만들기, 비교, 도우미, 검토, 설명 그림, 작업 나누기, 인수인계)마다 어떤 도구를 써 봤고 무엇이 미확인인지 보여 주는 지도다. COBOL 이관 파이프라인(Starforge)과 다섯째 묶음의 문서 정리 아이디어도 있다. 2026-12-02에는 비교 체크리스트 스킬과 DOM 비교 도구를 한 MCP 서버에 싣기(프로토콜 수준에서 해 봄), 요청 목록 비교를 코드 모드 스크립트로, as-is 명세를 knowledge-wiki 형식으로 증류하기(아이디어)를 더했다.
- [[llm-evals]] — 출력이 지켜야 할 조건을 어서션으로 걸어 채점하는 LLM 평가(promptfoo 회귀 테스트·CI·레드팀), 같은 과제 두 세션으로 스킬·페르소나 효과 재기, LLM 리뷰 결과 검증 스크립트, 모델이 추론한 기대값은 독립된 증거가 아니라는 Starforge의 입장과 parity 점수를 정리한다. 채점 모델 둘로 위키 대 원문 분석가를 비교한 knowledge-wiki 벤치마크(문서로만, 재현 불가)와 부재 주장을 가설로 다루는 규칙도 있다.
- [[llm-gateway]] — 앱과 여러 모델 공급자 사이의 게이트웨이(가상 키, 예산, 폴백, 캐시, 로그)를 Bifrost로 시험한 결과와, 브라우저에 키가 드러나는 page-agent의 대안, 기본값이 저장·노출하는 것을 정리한다. 에이전트 작업판(Paperclip)의 예산이 구독 사용량을 $0으로 세는 점과 비교한다.
- [[plugin-format]] — Claude Code·Cowork·Codex 플러그인 형식(plugin.json, marketplace.json, skills/, .mcp.json, .codex-plugin/)과 스킬 머리말, 설치 없이 `claude plugin validate`·`details`로 재는 법, 플러그인이 들여오는 원격 MCP 서버·훅을 knowledge-work-plugins, floorplan, ECC, EGM으로 정리한다. 플러그인과 Skills over MCP의 경계(서버 스킬에는 훅·권한 필드가 오지 않음)와 `<name>@skills-dir`도 있다.
- [[prompt-injection]] — 웹 페이지·README·MCP 도구 설명과 결과에 숨긴 지시, 훅·MCP `instructions`로 들어가는 지시를 위키 사례로 모으고, Pipelock 탐지 결과(잡은 것·놓친 것)와 taint, promptfoo 레드팀을 정리한다. 설정 파일 정적 검사(AgentShield)가 영어 지시만 잡고 한국어를 놓친 결과도 있다. MCP 서버가 보낸 스킬 본문이라는 새 통로(digest 검증 통과 실험)와 knowledge-wiki 증류 프롬프트의 데이터 규칙도 있다.
- [[skills-over-mcp]] — MCP 서버가 도구와 함께 Agent Skills를 보내는 MCP 공식 확장(SEP-2640, `skill://`, `skills/list`·`skills/get`)과 Claude Code 공개 베타(v2.1.331/2.1.332 CONFLICT)를 정리하고, SDK 2.4.0 실험 서버로 2026-07-28 프로토콜 페이로드와 digest 검증(목록과 같이 바꾸면 통과)을 실측했다. 버전 승인, 무시되는 머리말 필드, `disableDirectMcpSkills`도 있다(partly-tried, 문서 정리).
- [[source-maps]] — 배포물에 남은 소스맵(`sourcesContent`)이 원본 소스를 얼마나 드러내는지 rea로 잰 결과, 노출 점검의 한도, 원본 위치 매핑이다.
- [[spec-driven-development]] — 코드 전에 설계를 문서로 쓰고 확인하는 방식을 Plannotator(훅으로 막음, 해 봄), Elephant-Goldfish Model(맥락 없는 리뷰어, 부분 실행), ThinkRail(스킬 문장과 SPEC.md 그래프, 문서로만)의 게이트 위치로 비교한다.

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

## 원문별 관계·수치·미해결

`[[2026-12-01-…]]` 링크는 원문 글을 가리킨다. 같은 이름의 원문별 파일은 경로로 연다.

### relations

- `relations/2026-12-01-a2ui.md` — A2UI의 전송(AG-UI, A2A, MCP), 렌더러, CopilotKit 관계 11줄.
- `relations/2026-12-01-agency-agents.md` — agency-agents의 Claude Code·Codex·Cursor·Antigravity 연동, 서브에이전트 형식, 스킬 변환, 기본 서브에이전트·코드 리뷰·Ponytail·AGENTS.md·현대화 관계 13줄.
- `relations/2026-12-01-agentmemory.md` — agentmemory의 MCP(stdio·HTTP), Claude Code 플러그인, 스킬, iii 엔진·워커, Agent SDK, 하이브리드·한국어 검색, qmd, 에이전트 메모리, 현대화 관계 16줄.
- `relations/2026-12-01-agentsview.md` — agentsview의 Claude Code·Codex 세션 읽기, MCP, 가격표·업데이트 의존, 계획 리뷰·코드 리뷰·현대화·한국어 검색 관계 11줄.
- `relations/2026-12-01-archify.md` — archify의 스킬, diagram-design, Mermaid, Chrome, Pyright, well-known 출처, gh, 현대화 관계 11줄.
- `relations/2026-12-01-astryx.md` — Astryx의 StyleX, MCP, AGENTS.md, 스킬, 디자인 시스템 관계 12줄.
- `relations/2026-12-01-bifrost.md` — Bifrost의 OpenAI 호환 API, MCP 게이트웨이·클라이언트, OpenAI SDK, Prometheus, getbifrost.ai 가격표, 내장 벡터 저장소, page-agent·Claude Code 관계 11줄.
- `relations/2026-12-01-chrome-devtools-mcp.md` — chrome-devtools-mcp의 MCP, Puppeteer, 에이전트, Playwright, CrUX 관계 13줄.
- `relations/2026-12-01-craft-anything.md` — Craft Anything의 MCP, Chrome, Rust, Claude Code·Codex, 현대화, 디자인 시스템 관계 11줄.
- `relations/2026-12-01-diagram-design.md` — diagram-design의 스킬, MCP, Mermaid, Playwright, Google Fonts, 디자인 시스템 관계 11줄.
- `relations/2026-12-01-distilly.md` — 제작자, 에이전트 스킬, Claude Code·Codex 연동, 사용자 지침 파일 쓰기, agency-agents 대비, 코드 리뷰·레거시 현대화 보완, feishu-mcp 의존 9줄.
- `relations/2026-12-01-ecc.md` — ECC의 Claude Code·Codex·Cursor 연동, 스킬, 플러그인, AgentShield 의존, chrome-devtools-mcp, MCP 예시, agency-agents 대안, 현대화·메모리·코드 리뷰, AgentShield의 Claude Code·MCP 검사와 Pipelock·프롬프트 인젝션 관계 20줄.
- `relations/2026-12-01-elephant-goldfish-model.md` — EGM의 제작사, 에이전트 스킬, Claude Code·Codex 연동, 코드 리뷰, Plannotator 보완, Impeccable 대안, 레거시 현대화 관계 8줄.
- `relations/2026-12-01-fast-anything.md` — fast-anything의 MCP, stdio, napi-rs, cargo, V8 프로파일러, Claude Code·Codex, 스킬, 현대화 관계 10줄.
- `relations/2026-12-01-floorplan.md` — Floorplan의 스킬·Claude Code·Codex·Understand-Anything·Archify·현대화·elkjs 관계 12줄.
- `relations/2026-12-01-git-ai.md` — gitai의 제작자, Gitaly 포크, Scion 설계, 번들 Git, worktree·sparse checkout 대안, paperclip·agent-egress·Slack·DB·버킷 관계 10줄.
- `relations/2026-12-01-gpui.md` — GPUI Kit·GPUI-CE의 GPUI 의존·포크, GPUI Fast, 디자인 시스템, GPU 페인트, AccessKit·Taffy, gpui-shell, 스킬·Claude Code, Dioxus·Parley, Electron 대안, 제작자 관계 19줄.
- `relations/2026-12-01-hallmark.md` — Hallmark의 스킬, Impeccable, puppeteer·Chrome, 훅, Together AI, 위키미디어, Google Fonts, 디자인 시스템, 코드 리뷰, 현대화 관계 12줄.
- `relations/2026-12-01-headroom.md` — Headroom의 MCP, OpenAI·Anthropic 호환 프록시, 컨텍스트 압축, tiktoken·LiteLLM·onnxruntime·Kompress 의존, Claude Code·AGENTS.md·현대화 관계 12줄.
- `relations/2026-12-01-impeccable.md` — Impeccable의 스킬, Claude Code 훅, 브라우저, 디자인 시스템, 코드 리뷰, Astryx 관계 10줄.
- `relations/2026-12-01-knowledge-work-plugins.md` — knowledge-work-plugins의 제작사, Claude Code·Cowork 연동, 스킬, MCP, modern-web-guidance 외부 항목, agency-agents 대안, code-review·axe-core·chrome-devtools-mcp·현대화·LLM 평가 관계 12줄.
- `relations/2026-12-01-legacy-modernization-agents.md` — Starforge의 제작자, cobol-rekt·Neo4j·`IChatClient` 의존, 모델 제공자, 포털 렌더러, Mermaid, understand-anything 대안, 현대화·hallmark·plannotator 보완 관계 11줄.
- `relations/2026-12-01-mastra.md` — Mastra의 MCP(내장·`MCPServer`·`MCPClient`), 스킬, AGENTS.md, 저장소, PostHog 관계 13줄.
- `relations/2026-12-01-modern-web-guidance-src.md` — modern-web-guidance의 스킬, Baseline, 하이브리드 검색, 에이전트 관계 12줄.
- `relations/2026-12-01-open-code-review.md` — open-code-review의 스킬, 코드 리뷰, 호스트 에이전트, CI 관계 10줄.
- `relations/2026-12-01-open-design.md` — Open Design의 제작자, Claude Code 두 방향 연동, MCP, Codex, 스킬·디자인 시스템·AI 슬롭 구현, Claude Design 대안, impeccable·hallmark·astryx 보완, refero_skill·awesome-design-md 의존 관계 14줄.
- `relations/2026-12-01-openagents.md` — OpenAgents의 Claude Code·Codex·기타 에이전트 연동, ONM 이벤트 API, `agn`, MCP 서버, 승인 API, 스킬 모드, 전송(A2A·MCP 포함), PostgreSQL·Firebase·cloudflared 의존, paperclip·Claude Code 대안, 현대화 관계 16줄.
- `relations/2026-12-01-page-agent.md` — page-agent의 browser-use, OpenAI 호환 API, 무료 테스트 LLM, Playwright, 현대화 관계 10줄.
- `relations/2026-12-01-paperclip.md` — Paperclip의 Claude Code·Codex·기타 어댑터, HTTP 웹훅, Node·내장 PostgreSQL 의존, REST API·CLI·대시보드, 스킬·MCP·현대화·LLM 게이트웨이·Mastra 관계 15줄.
- `relations/2026-12-01-pipelock.md` — Pipelock의 제작사·라이선스, 프록시 경로, MCP 래퍼, 프록시 협조·로컬 CA 의존, Bifrost·promptfoo 보완, Claude Code·Codex 연동, understand-anything·page-agent·plannotator 주의점과의 관계 10줄.
- `relations/2026-12-01-plannotator.md` — Plannotator의 Claude Code 훅·스킬, 코드 리뷰, open-code-review, 현대화, Jina·공유 서비스 의존, Bun 바이너리 관계 10줄.
- `relations/2026-12-01-ponytail.md` — Ponytail의 스킬, 코드 리뷰, Claude Code·Codex, AGENTS.md, skills CLI, modern-web-guidance, 현대화 관계 11줄.
- `relations/2026-12-01-promptfoo.md` — promptfoo의 LLM 평가, OpenAI 호환 API, JUnit XML, GitHub Actions, 뷰어 API, MCP, 원격 생성 API, SQLite, Codex 채점기, open-code-review·현대화 관계 12줄.
- `relations/2026-12-01-qmd.md` — qmd의 MCP, 하이브리드 검색, 모델, 스킬 관계 15줄.
- `relations/2026-12-01-rea.md` — rea의 MCP(stdio·HTTP), CLI, Node, frida, 네이티브 엔진, Chrome CDP, Claude Code·Cursor·Codex, 소스맵, Electron, craft-anything·chrome-devtools-mcp 관계 20줄.
- `relations/2026-12-01-thinkrail.md` — 제작사, pi 의존, SDD·스킬 구현, Claude Code·Codex·MCP 연동, Plannotator 대안, EGM 보완, 에이전트 메모리 대안, 레거시 현대화 관계 11줄.
- `relations/2026-12-01-truss.md` — Truss의 제작자, 형식 검증, cargo, Lean, 스킬, AGENTS.md, fast-anything·코드 리뷰·현대화 관계 9줄.
- `relations/2026-12-01-understand-anything.md` — Understand-Anything의 스킬, Claude Code, MCP, tree-sitter, 현대화, floorplan 관계 12줄.
- `relations/2026-12-02-code-mode.md` — 코드 모드와 MCP·직접 도구 호출, 구현(Cloudflare `@cloudflare/codemode`, Claude API PTC, Claude Code, Codex), 컨텍스트 압축, 데모가 흉내 낸 chrome-devtools-mcp의 관계 8줄.
- `relations/2026-12-02-knowledge-wiki.md` — knowledge-wiki의 제작자·Managed Agents·SDK 의존, Agent Knowledge format, 원문 검색 기준선·qmd 대안, Dreaming 쿡북, 오케스트레이션·에이전트 메모리, Fieldbook 위키·cautions·Claude Code와의 관계 12줄.
- `relations/2026-12-02-nvdriver.md` — nvdriver의 독점 드라이버 대체, NVIDIA 유저스페이스·uvm·modeset·drm 연동, GSP 펌웨어·원본 바이너리·volta-forever 의존, 오픈 커널 모듈과의 관계, QuixiAI, REA·AGENTS.md·Ghidra·Unicorn, 레거시 현대화 아이디어 15줄.
- `relations/2026-12-02-orca-herdr.md` — Orca·Herdr의 대안·보완 관계, Claude Code·Codex 연동, 오케스트레이션, Herdr의 소켓 API·스킬·curl·launchd 의존, Paperclip·OpenAgents·현대화, 서드파티 orca-link·herdr-orca-mirror·herdr-automations·herdrm 관계 19줄.
- `relations/2026-12-02-skills-over-mcp.md` — Skills over MCP와 MCP·Agent Skills·Claude Code·플러그인 형식, 표준을 따르는 Mastra·Paperclip, 비표준 Open Design, 반대 방향 knowledge-work-plugins, 프롬프트 인젝션의 관계 10줄.

### metrics

- `metrics/2026-12-01-a2ui.md` — A2UI 설치 시간·크기, 번들 크기, A2A 턴 시간 등 32줄.
- `metrics/2026-12-01-agency-agents.md` — 역할 수·파일 크기, `tools` 있는 파일 수, 설치·변환 시간, 페르소나 비교의 줄·시간·토큰·axe 결과 등 26줄.
- `metrics/2026-12-01-agentmemory.md` — 설치 크기·시간, 엔진·워커 크기, 기동 시간, 훅·검색 시간, 질의별 검색 건수, 그래프 수치, MCP 도구 수·왕복 시간 등 55줄.
- `metrics/2026-12-01-agentsview.md` — 바이너리 크기, 시작·동기화 시간, 비용·캐시 수치와 손 계산, 헬스 점수, MCP 도구 수, 바깥 연결 시도 수 등 36줄.
- `metrics/2026-12-01-archify.md` — 레포·설치본 크기, finalize·visual-check·export 시간, 근거 검증·교차 수, Code Analysis 지적, Architecture Delta 등 27줄.
- `metrics/2026-12-01-astryx.md` — Astryx 컴포넌트·템플릿 수, Storybook 기동, 번들 크기, doctor 결과 등 34줄.
- `metrics/2026-12-01-bifrost.md` — 내려받기·시작 시간, 분산 비율, 자체 처리 시간, 폴백 지연, 예산 초과 시점, 캐시 유사도, 시작 시 바깥 연결 크기, 메모리·데이터 크기 등 24줄.
- `metrics/2026-12-01-chrome-devtools-mcp.md` — 도구 호출별 시간, LCP·CLS, as-is/to-be 차이 수 등 40줄.
- `metrics/2026-12-01-craft-anything.md` — 빌드 시간·크기, 도구 수, 조사 도구별 시간, 캡처 크기, 너비별 `web_pixels_compare` 점수 등 33줄.
- `metrics/2026-12-01-diagram-design.md` — 설치본 크기·구성 비율, MCP 응답 시간, Mermaid 대비 크기, 대비·트리맵 검사 결과 등 18줄.
- `metrics/2026-12-01-distilly.md` — 스타, 버전, 클론 크기, 레포 구성, 지침 분량(colleague 51,333바이트 대 owner 14,135바이트), 태그 사전 크기, 수집 기본 상한, 동의 관련 단어 수 등 14줄.
- `metrics/2026-12-01-ecc.md` — 별·버전·클론, 레포 파일, 에이전트·스킬·명령·훅·규칙·MCP 예시 수, 프로필별 dry-run 파일 수·크기, 스킬 3개 선택 설치, FE 스킬 크기, AgentShield 설치·샘플 스캔·분야 점수·변형·`--fix`·빈 폴더·ECC 레포 스캔 결과 등 38줄.
- `metrics/2026-12-01-elephant-goldfish-model.md` — 스타, 런타임 구성, 읽기 분량, 라운드별 지적 수·시간·토큰, 정리 분류, 명세 크기 변화, 격리 표지 결과 등 25줄.
- `metrics/2026-12-01-fast-anything.md` — 설치 시간, scan 비율, 녹화·holdout 크기, verify 케이스와 불일치, 호출당·앱 전체 속도, JS·Rust 3가지 비교, `.fast` 크기 등 30줄.
- `metrics/2026-12-01-floorplan.md` — 버전, 스타, 스캔 0.1초, 지침 58,551바이트, 에이전트 출력 10,229바이트, refresh 시험 결과 등 24줄.
- `metrics/2026-12-01-git-ai.md` — 별·버전·클론 크기·파일 수·문서 분량과 프로젝트가 잰 착륙 벤치마크(classic 대 gitai), 배치·재시도 기본값 17줄.
- `metrics/2026-12-01-gpui.md` — 세 레포의 스타, crates.io 버전, 클론 크기, `Cargo.lock` 패키지·워크스페이스 멤버 수, 컴포넌트 문서·테마 변형 수, CJK 글꼴 서브셋, 업스트림 대비 새 스타일 API, 최소 Rust 버전 등 22줄(빌드·실행 수치 없음).
- `metrics/2026-12-01-hallmark.md` — 설치·puppeteer 시간, 게이트·테마·골격 수, 린트 결과(전·후)와 반복 횟수, 리뷰 시간·지적 수, 훅 결과 등 25줄.
- `metrics/2026-12-01-headroom.md` — 설치 크기, 추정기 대 실제 토큰, 샘플 6종별 절감과 남은 행, retrieve 원본 크기, 프록시 시작·왕복, 비콘 크기, 기본값 바깥 연결 등 24줄.
- `metrics/2026-12-01-impeccable.md` — 탐지기 규칙 수, 정적·렌더링 검사 건수(전·후), critique 점수, DESIGN.md 지적 수 등 27줄.
- `metrics/2026-12-01-knowledge-work-plugins.md` — 별·버전·클론, marketplace 항목, 플러그인·스킬·MCP 수, SKILL.md 머리말 키, plugin.json 키, Always-on 토큰, validate 결과·시간, code-review·accessibility-review 하위 세션 시간·토큰·결과, axe-core 결과, 예제 팀 플러그인 등 24줄.
- `metrics/2026-12-01-legacy-modernization-agents.md` — 별, 커밋, 클론, C#·테스트·포털 줄 수, 프롬프트·문서·패치 수, parity 가중치·기준·보정 표, 컴파일 게이트, estate 가중치·carve score, 청크 기준, 공식 예제 수치(재현 안 함) 등 19줄.
- `metrics/2026-12-01-mastra.md` — 생성·설치·dev 기동 시간, Studio 실행 시간, 내장 MCP 도구 수, 폴더 밖 파일 크기 등 30줄.
- `metrics/2026-12-01-modern-web-guidance-src.md` — 가이드 수, 검색·스캔 시간, `legacy-scan` 건수 등 31줄.
- `metrics/2026-12-01-open-code-review.md` — 바이너리 크기, 리뷰 대상·커버리지·코멘트 수 등 25줄.
- `metrics/2026-12-01-open-design.md` — 별, 버전, 레포·sparse 클론·DMG 크기, 디자인 시스템·템플릿·스킬·craft·플러그인 수, 런타임 정의, TOKEN_SCHEMA 56개, 린트 16개, MCP 도구 22개, 설치 대상 17종, SQLite 테이블, Design Jury 기준 등 19줄.
- `metrics/2026-12-01-openagents.md` — 스타, 클론, 커넥터·런처·SDK 버전, 레지스트리 27종, 마이그레이션 수, 셀프호스팅 태그 0, 스레드·라우터 맥락 상한, 승인 대기, 하트비트·폴링 주기, 업로드 상한, 세션 리플레이 10% 등 17줄.
- `metrics/2026-12-01-page-agent.md` — 설치·번들 크기, 작업별 단계 수와 시간, LLM 요청 크기·지연·토큰 등 23줄.
- `metrics/2026-12-01-paperclip.md` — 스타, npm 버전, 클론, 설치 시간·크기, 동봉 에이전트 CLI 바이너리, 내장 PostgreSQL, npm 캐시, 기동 시간, 마이그레이션, doctor, DB 크기, 스킬 패키지, 바깥 소켓, 배정 깨우기 거절, 텔레메트리 이벤트 종류 등 20줄.
- `metrics/2026-12-01-pipelock.md` — 바이너리·압축 크기, 받기·demo·init·시작 시간, 메모리, DLP 패턴 수, 유출·HTTPS·인젝션·SSRF·MCP 오염 시험 결과, 기록기 켬·끔 지연, 요청 한도, 기록 폴더·보고서 크기, 바깥 연결 등 28줄.
- `metrics/2026-12-01-plannotator.md` — 바이너리 크기, 릴리스 빈도, 훅 timeout, 계획 주석·버전 차이, 공유 링크 길이, 바깥 연결 시도 수 등 28줄.
- `metrics/2026-12-01-ponytail.md` — 스킬·AGENTS.md 크기, 설치 시간, SessionStart 출력, 과제별 추가 줄, 세션 시간·토큰, 리뷰 결과, README 벤치마크 등 24줄.
- `metrics/2026-12-01-promptfoo.md` — 설치 크기, 평가 케이스·시간·결과, 열·어서션별 통과, echo 로그 검사, CI·Node API, 바깥 요청 수, debug 로그 크기, 레드팀 생성 수 등 30줄.
- `metrics/2026-12-01-qmd.md` — 모델 크기·다운로드 시간, 모드별 검색 시간과 점수, MCP 응답 시간 등 71줄.
- `metrics/2026-12-01-rea.md` — 설치 크기, CLI 명령·MCP 도구 수와 계열별 수, 번들별 분석 시간·Evidence 크기, 라우트·엔드포인트 수, audit 한도, ASAR·버전 비교 결과 등 59줄.
- `metrics/2026-12-01-thinkrail.md` — 스타, 릴리스, 클론 크기, SPEC.md 개수·크기, 도구·스킬 수, 바이너리 크기, 스킬 목록 예산 등 16줄.
- `metrics/2026-12-01-truss.md` — cargo 빌드 시간, 코드·라이브러리 규모, 예제 check 시간, C0~C3 빌드 시간, package.proof 크기 등 24줄.
- `metrics/2026-12-01-understand-anything.md` — 설치·빌드 시간, Phase 0~7 시간, 읽은 지침 크기, 그래프 노드·엣지·레이어·투어 수 등 28줄(`util.js` 헬퍼 수는 2026-12-01-floorplan에 따라 10개로 고침).
- `metrics/2026-12-02-code-mode.md` — 서버 다섯의 도구 정의 토큰(모델용 JSON·TS·이름 목록)과 TS 변환 증감, 데모 MCP·모델 호출 수와 컨텍스트·입력 토큰, 도구 정의 고정 비용, 단건 조회, npm 설치, Claude Code CHANGELOG Code Mode 줄 수와 2.1.323 게시 시각 18줄.
- `metrics/2026-12-02-knowledge-wiki.md` — 레포 스타·커밋·클론 크기, 원본의 기록된 실행(코퍼스, 시간, 비용, 토큰, 해소 결과, 스토어, 위키 검사)과 벤치마크·비용 모델(프로젝트 자체 측정), Fieldbook 위키의 노드·주의점·llms·검사·공유 별칭·표시·원문별 파일·`_index.md`·검색 결과 31줄.
- `metrics/2026-12-02-nvdriver.md` — 스타·커밋·기여자·이슈, 클론 크기, Rust·C 줄 수, 호스트 테스트 결과(984/0/124)와 시간, 툴체인·target 크기, 문서별 테스트 수, (자체 측정) 패리티·STREAM·GEMM·llama.cpp·NCCL, 이슈 #76 ECC·재부팅 등 36줄.
- `metrics/2026-12-02-orca-herdr.md` — 스타, Orca 버전·CLI 명령 수·클론 크기, Herdr 바이너리 크기·내려받기·소켓 생성, `agent wait` 시간, 뗀 동안 진행, 서버·클라이언트 RSS, 스크롤백 한도, 바깥 요청·소켓, launchd 작업, 가짜 HOME 크기, 관련 이슈 수 21줄.
- `metrics/2026-12-02-skills-over-mcp.md` — npm 설치 시간·크기, 연결부터 닫기까지(2026-07-28, 2025 방식), 메시지 수, Inspector 검증 시간과 종료 코드, 예제 스킬 크기, Claude Code·SEP-2640 한도, 스타, 구현 목록 수 13줄.

### open_questions

- `open_questions/2026-12-01-a2ui.md` — 카탈로그 거부 동작, 실제 모델 연동, 모바일 렌더러 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-agency-agents.md` — 반복 비교, 실제 서브에이전트 위임, 이름 식별자, `tools` 상속, 전역 설치 컨텍스트 비용, 리뷰 역할, 데스크톱 앱 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-agentmemory.md` — 벡터·LLM 모드, 실제 Claude Code 연결, 사설 루트 인증서 환경의 엔진 TLS 등 확인 못 한 것 14줄.
- `open_questions/2026-12-01-agentsview.md` — 실제 규모 세션, 가격표 수신, CJK 사이드카, 의미 검색, 진짜 인사이트, PG push, `--profile memory` 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-archify.md` — 업데이트 확인 내용, 실제 에이전트 자율 그리기, 로컬 서버, web 링크 근거, JS/TS 진단 등 확인 못 한 것 9줄.
- `open_questions/2026-12-01-astryx.md` — 실제 에이전트 품질, 호스팅 MCP, 그리드 편집 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-bifrost.md` — 실제 공급자 형식 변환, 죽은 공급자 제외, 자동 주입 끄기, 하위 도메인 쿠키, localhost CORS 끄기, 암호화 전환, page-agent 연결 등 확인 못 한 것 13줄.
- `open_questions/2026-12-01-chrome-devtools-mcp.md` — 소스맵, 느린 API와 메인 스레드 루프, 로그인 화면 비교 등 확인 못 한 것 14줄.
- `open_questions/2026-12-01-craft-anything.md` — 공식 rebuild 루프, 로그인 화면·JSP 캡처, 실제 HOME 키체인 동작 등 확인 못 한 것 13줄.
- `open_questions/2026-12-01-diagram-design.md` — 실제 에이전트 자율 그리기, URL onboarding, 프로필 저장, 오프라인 글꼴 모드 등 확인 못 한 것 9줄.
- `open_questions/2026-12-01-distilly.md` — 실제 생성 품질, 갤러리 운영 조건, 보고서 전문 대조, 수집 범위, WeChat 경로, feishu-mcp, Work 전용 설치 경로 7줄.
- `open_questions/2026-12-01-ecc.md` — 플러그인·setup 실제 설치, 훅 28개 실행, 규칙 하위 폴더 로딩, 스킬 328개 컨텍스트 비용, FE 스킬 실행, AgentShield `--opus`·`--injection`·`--sandbox`, `--fix`의 `-y` 제거 효과, 규칙 수, CI 게이트, 다른 하네스 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-elephant-goldfish-model.md` — 플러그인 실제 설치와 omitClaudeMd, 수렴까지 라운드 수, 전체 /egm-review, 사람 결정 시간, CONTEST·ESCALATE 작동, 비결정성 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-fast-anything.md` — `go --agent` 흐름, 플러그인·MCP 등록, 번들러·SSR에서의 바꿔치기, CI 배포 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-floorplan.md` — Ask, 실제 플러그인 설치, 서버 있는 앱, blueprint, 큰 저장소, 재현성 등 10줄.
- `open_questions/2026-12-01-git-ai.md` — 빌드·퀵스타트 미실행, storage core 미실행, 일반 git 앞단, NOASSERTION 이유, GPL 이슈 결말, 벤치마크 재현, 심볼릭 링크, 다중 머신·클라우드 버킷, Pando 관계 9줄.
- `open_questions/2026-12-01-gpui.md` — 첫 빌드 시간·디스크, 갤러리 실제 성능, WASM 갤러리 크기, 한글 IME·글꼴 대체, 스크린 리더, GPUI-CE 스타일 실제 모습, 업스트림 같은 기능, Kit을 CE 위에서, 핫 패칭, `container_query` 포함 여부, gpui-shell, GPUI Fast 13줄.
- `open_questions/2026-12-01-hallmark.md` — 다른 하네스, 실제 `/hallmark` 세션, 이미지 생성, redesign·`--before`/`--kept`, App screens, Impeccable과 나란히 비교 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-headroom.md` — Kompress ML 압축, 실제 LLM 답 품질, 에이전트 설정을 바꾸는 명령, `[all]` extra, `--protect-tool-results`, TTL, TypeScript SDK 등 확인 못 한 것 8줄.
- `open_questions/2026-12-01-impeccable.md` — 실제 세션의 훅 준수, live 모드 Apply, 로그인 기능, 관리 화면 적용 등 확인 못 한 것 9줄.
- `open_questions/2026-12-01-knowledge-work-plugins.md` — 커넥터 연동, 실제 플러그인 설치, `@$1` 치환, 스킬 없는 세션과 비교, 반복 측정, 스크린리더 확인, Cowork 앱, Always-on 추정 정확도, 외부 101개, FE 예제 실화면, `network.hosts` 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-legacy-modernization-agents.md` — 실제 파싱·변환 미실행, 포털 바인딩, 공식 수치 재현, Agent Framework 참조, LLM repair pass, Java 컴파일 게이트, 3270·웹 UI 데모, FE 아이디어 미시험 8줄.
- `open_questions/2026-12-01-mastra.md` — 키가 필요한 에이전트 호출, 텔레메트리 실제 전송, LAN의 다른 REST 경로, 2026-07-28 클라이언트 호환 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-modern-web-guidance-src.md` — 실제 에이전트 효과, 오프라인 실행, 텔레메트리 옵션 배포 시점 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-open-code-review.md` — 전체 모드 품질, README 벤치마크, CI 연동 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-open-design.md` — 실제 시안 시간·토큰, 프롬프트 경로 선택, Design Jury 기본값, 배너 전 content 전송, localStorage 키, 데스크톱 데이터 폴더, "Read-only by default"의 뜻, 플러그인 고정 포트, 린트 단독 실행 9줄.
- `open_questions/2026-12-01-openagents.md` — 실제 연결 흐름, 정책 없을 때 자동 승인, 협조적 승인 준수율, 라우터 LLM 모델, 세션 리플레이 마스킹, 호스팅 저장 국가, 백엔드 이미지, Firebase 없는 로그인, 업로드 유실, SKILL.md 토큰 커밋, 기기·워크스페이스 토큰 관계 11줄.
- `open_questions/2026-12-01-page-agent.md` — 실제 모델 성공률, 엉뚱한 클릭 재현, 실제 레거시 업무 화면, 크롬 확장 등 확인 못 한 것 13줄.
- `open_questions/2026-12-01-paperclip.md` — 실제 하트비트 실행·비용 집계, hello probe 모델 호출, 예산 상한, UI 온보딩, 기본 텔레메트리 내용, `http` 어댑터 본문, `test-drive`, authenticated 모드, Skill Studio·루틴, 예산 화면 문구, 짧은 바깥 연결 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-pipelock.md` — macOS MCP 샌드박스, Linux `sandbox`·`contain`, 기록기 지연 원인, 한국어 도구 설명 탐지, taint 승인 경로, DNS 재바인딩, TLS 업스트림 신뢰, strict 허용 목록, MCP HTTP·A2A, DLP 패턴 수, `init`의 설정 읽기 범위 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-plannotator.md` — 실제 Claude Code 연결, Plannotator mod, AI 기능, Inbox, 공유 import, 원격 모드 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-ponytail.md` — 반복 비교, README 335줄 재현, 실제 플러그인 컨텍스트, `/ponytail-audit`, 리뷰 재현성, band 등 확인 못 한 것 10줄.
- `open_questions/2026-12-01-promptfoo.md` — 모델 채점, 실제 모델 통과율, `redteam eval`, 원격 생성 품질, Codex 채점기, `.env` 로딩, 로그 끄기 변수, 로그인 시 텔레메트리, GitHub Action, 뷰어 바인드 등 확인 못 한 것 12줄.
- `open_questions/2026-12-01-qmd.md` — 원격 임베딩, 큰 한국어 코퍼스, `--host 0.0.0.0` 동작 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-rea.md` — 단일 번들 엔드포인트 누락 원인, 실제 레거시 번들, Wakaru·.NET·네이티브, 실제 에이전트 등록 등 확인 못 한 것 14줄.
- `open_questions/2026-12-01-thinkrail.md` — 실행 안 해서 모르는 바깥 전송, 모델의 스킬 게이트 준수, OS 샌드박스 유무, 한국어 스펙 검색, 첫 실행 분석 동의 화면 등 9줄.
- `open_questions/2026-12-01-truss.md` — 설치 스크립트, Lean 감사, 릴리스 게이트, Linux, 큰 예제, C0·C2 속도 차이, 기계어 검증 범위, 에이전트 루프 등 확인 못 한 것 11줄.
- `open_questions/2026-12-01-understand-anything.md` — 실제 플러그인 병렬 실행 비용, 엣지 재현성, 큰 레거시 저장소, MCP 서버, 원격 설치 등 확인 못 한 것 11줄(Floorplan 비교는 `RESOLVED (2026-12-01, per 2026-12-01-floorplan)`).
- `open_questions/2026-12-02-code-mode.md` — Claude Code Code Mode 실제 동작과 `-p` 지원, Claude 토크나이저 숫자, Cloudflare 실행, PTC 실측, Codex `code_mode` 출시, 실제 모델 비교, rea만 줄어든 이유 등 9줄.
- `open_questions/2026-12-02-knowledge-wiki.md` — 원본 노트북 재현, 벤치마크 재현, 원본 대 로컬 비교, Fieldbook 빌드 비용, 인박스 유실, 공유 별칭 영향, `llms.txt`만 받은 LLM, 데이터 보관 등 9줄.
- `open_questions/2026-12-02-nvdriver.md` — 모듈 빌드·로드, 실제 GPU 패리티, 성능 재현, Unicorn·GSP 오라클, 건너뛴 테스트, 비 Volta 실물, P2P, 오버클럭 장기 영향, 라이선스·클린룸, REA 동일성, 프로파일링 노출, 되돌리기 절차, README 갱신 등 14줄.
- `open_questions/2026-12-02-orca-herdr.md` — 실제 Orca 탭에서의 상태 표시, Orca 훅의 잘못된 보고, Orca 훅 설치 위치, Herdr 서버 재시작 복원, 진짜 에이전트 감지 정확도, 원격, Orca 자원·텔레메트리, herdr 공식 GUI 앱, Reddit, `agent send-keys` 11줄.
- `open_questions/2026-12-02-skills-over-mcp.md` — Claude Code 세션에서의 실제 표시·승인, 무시되는 필드 확인, v2.1.331 대 2.1.332, auto 분류기 기준, Enterprise 지원, claude.ai 표시, 다른 호스트, Mastra·Paperclip 실행, 표준 공개일 등 10줄.

## 위키 안내

- [[cautions]] — 실행하며(일부는 문서·코드로만) 찾은 주의점 228개(high 23, medium 97, low 108; was 217개 until 2026-12-02 orca-herdr 글, 그 전에는 207개·203개·172개·147개)의 첫 파일: 등급 정의, high 1~23번, 옛 번호 대응표, 여러 도구에서 반복되는 패턴(큰 하네스를 깔기 전에 판단하는 법, 끈다고 다 꺼지지 않는 전송, 첫 실행 동의 전에 켜진 분석, 문서의 안전 설명과 코드가 다른 것, 격리·검증이라는 이름과 실제 경계가 다른 것, 승인·점검 단위가 바뀌는 코드 모드와 서버 스킬, 에이전트를 승인 우회 플래그로 띄우는 것, 다른 도구의 로그인·키를 빌려 쓰는 것, 셸 설정을 고치는 설치 스크립트, 시스템 전역을 바꾸는 설치·검증 스크립트, 네트워크 방화벽이 덮는 것과 못 덮는 것, 루프백이라도 안전하지 않은 서버, 시작할 때 받는 가격표, 도구를 겹쳐 쓸 때 새는 환경변수와 입력 충돌 등)이다. 다섯째 묶음에서 더한 31개와 nvdriver 글의 4개(지금 23·110·111·200번, 디스크 항목만 호스트 테스트로 잰 값)는 문서·코드로만 확인했다. 2026-12-02 개념 글 셋의 10개(지금 medium 34·35·42·43·64·65번, low 130·138·142·176번) 가운데 35·42·130번은 직접 실행해 봤고 나머지는 문서로만 확인했다. 2026-12-02 orca-herdr 글의 11개(high 6, medium 118~120, low 222~228번) 가운데 223·225·228번과 224번 일부는 실행해서 봤고, 나머지는 문서·공개 이슈로만 확인했다.
- [[cautions-medium]] — medium 24~120번: 같은 네트워크에 열리는 서버, 확인 없이 도는 에이전트·서브에이전트, 지시 주입(MCP 서버가 보낸 스킬 포함), 코드 모드의 실행 범위(Node `vm`, Claude Code Code Mode), 모델 제공자 쪽 세션 보관, 디스크에 남는 민감한 값, 다른 도구의 키·로그인 빌려 쓰기, 기본 텔레메트리, 짝지은 모바일 앱의 원격 조작 권한, 홈·전역 설정과 셸 설정을 바꾸는 설치, GB 단위 디스크.
- [[cautions-low]] — low 121~228번: 엉뚱한 화면 조작, 조용한 실패(코드 모드 스크립트의 부분 반영 포함), PTC 컨테이너 보관, 가벼운 텔레메트리·업데이트 확인, 폴더 밖 캐시·임시 파일, 디스크 크기, 라이선스·이름 충돌, 실행 편의, 도구를 겹쳐 쓸 때의 입력 충돌·환경변수 상속.
- `SKILL.md` — 에이전트가 이 위키를 읽는 법이다.
- `_schema.md` — 위키 구조와 작성 규칙이다. 위키에 쓰기 전에 읽는다.
