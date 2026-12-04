# Fieldbook 백로그

2026-12-01에 모은 장바구니 목록(URL 69개, 중복 제외 60개)을 정리한 결과예요. 판정 기준: 3개월(2026-09-01 이전) 넘게 커밋 없음, 이 맥에서 너무 무거움(GPU, 5GB 넘는 모델, 여러 서비스, 긴 빌드, 하드웨어), 기본 데모만으로 토큰이 과하게 듦, 키 없이는 보여 줄 게 없음, Fieldbook 범위(AI 에이전트·MCP·스킬·개발 도구·FE) 밖.

## 진행 순서 (분석 19개, 6개씩) — 2026-12-01 19개 모두 글로 씀 (site/, wiki/)

| 묶음 | 레포 | 분류 | 메모 |
| --- | --- | --- | --- |
| 1 | alibaba/page-agent | AI×FE | 웹페이지에 자연어 GUI 에이전트를 넣는 JS 라이브러리. 공식 무료 테스트 LLM으로 시연 |
| 1 | pbakaus/impeccable | AI×FE | 에이전트에 디자인 어휘를 주는 스킬, 규칙 기반 AI 슬롭 탐지기 |
| 1 | mastra-ai/mastra | AI×FE | TypeScript AI 앱 프레임워크, Studio와 LLM 없는 워크플로 |
| 1 | Egonex-AI/Understand-Anything | AI×FE | 코드베이스를 지식 그래프 대시보드로 만드는 플러그인, 작은 레포로 |
| 1 | storytold/craft-anything | AI×FE | 웹사이트·앱 검사 도구(CLI/MCP), 재구현 비교 |
| 1 | cathrynlavery/diagram-design | AI×FE | 다이어그램을 HTML+SVG로 그리는 스킬 |
| 2 | Nutlope/hallmark | AI×FE | AI 티 안 나는 페이지용 테마·린트 디자인 스킬 |
| 2 | tt-a1i/archify | AI×FE | 아이디어·코드베이스를 인터랙티브 다이어그램으로 만드는 스킬 |
| 2 | DietrichGebert/ponytail | AI×FE | 코드를 최소로 쓰게 하는 스킬, FE 작업 전후 비교 |
| 2 | backnotprop/plannotator | AI×FE | 에이전트 산출물·diff에 브라우저에서 주석 다는 리뷰 도구 |
| 2 | EL4CTEO/fast-anything | AI | 느린 함수만 Rust로 포팅하고 동등성 검증 |
| 2 | morluto/rea | AI | 앱·번들을 에이전트가 역공학하는 MCP/CLI, 직접 만든 번들로만 |
| 3 | msitarzewski/agency-agents | AI×FE | 분야별 에이전트 페르소나 모음 |
| 3 | maximhq/bifrost | AI | LLM 게이트웨이와 웹 UI, 실제 호출은 키 필요 |
| 3 | kenn-io/agentsview | AI | 코딩 에이전트 세션 탐색·비용 앱, 예제 세션으로만 |
| 3 | promptfoo/promptfoo | AI | 프롬프트·모델 평가와 레드팀, 키 없는 프로바이더로 |
| 3 | rohitg00/agentmemory | AI | 에이전트 공유 메모리, keyless 모드와 demo |
| 3 | headroomlabs-ai/headroom | AI | LLM 입력 컨텍스트 압축, 오프라인 전후 토큰 측정 |
| 4 | pipelab-org/pipelock | AI | 에이전트 방화벽·MCP 보안 프록시 |

## 조건부 — 2026-12-01 13개 모두 글로 씀 (가벼운 것은 일부 실행, 나머지는 '문서 정리' 태그로 문서·코드·공식 이미지 기준)

| 레포 | 조건 |
| --- | --- |
| Azure-Samples/Legacy-Modernization-Agents | COBOL→Java 변환은 키 필요. 파서·포털 데모만(.NET 10, Neo4j Docker). 레거시 현대화 주제라 참고 가치 있음 |
| nexu-io/open-design | 데스크톱 앱(DMG)이라 화면에 창이 뜸, 레포 3.5GB. 웹/개발 모드가 있으면 진행 |
| longbridge/gpui-kit / gpui-ce/gpui-ce | Rust GPUI 첫 빌드 10~20분. 둘 중 하나만 |
| affaan-m/ECC | 범위가 방대. AgentShield 스캔과 구조 소개로 좁힘 |
| google/elephant-goldfish-model | 리뷰어 수와 범위를 작게 제한 |
| JetBrains/thinkrail | 에이전트는 키 필요, IDE UI 위주 |
| haydenschmitty/floorplan | Understand-Anything와 같은 종류, 비교로 묶기 |
| paperclipai/paperclip | Node 24 필요, 대시보드 UI 위주 |
| finiteloop/truss | Rust 툴체인 빌드, FE 무관 |
| feder-cr/git-ai | 서버·DB·스토리지 구성 불확실 |
| titanwings/distilly (구 colleague-skill) | 인물 말투 복제 성격, 공개 자료로만 |
| anthropics/knowledge-work-plugins | 비개발 직무용, 외부 커넥터 계정 필요 |
| openagents-org/openagents | 호스티드 서비스 가입 필요 |

## 제외

| 레포 | 이유 |
| --- | --- |
| farol-team/gnap | 마지막 커밋 2026-03-17 (미관리) |
| nikmcfly/MiroFish-Offline | 마지막 커밋 2026-03-24 (미관리) |
| andrewyng/context-hub | 마지막 커밋 2026-05-31 (미관리) |
| vercel-labs/open-agents | 마지막 커밋 2026-06-04 (미관리) |
| meta/astryx, alibaba/open-code-review, GoogleChrome/modern-web-guidance | 이미 글로 씀 |
| anthropics/claude-quickstarts knowledge-wiki | Managed Agents와 API 키 필요, 빌드 1회 약 $16 (구조는 Fieldbook에 반영) |
| volcengine/OpenViking | 서버 초기화부터 임베딩·VLM 키 필요 |
| vectorize-io/hindsight | 메모리 정제에 LLM 키 필수 |
| tinyhumansai/openhuman | 계정·모델 필요, 베타 |
| Skyvern-AI/skyvern | 모든 동작이 비전 LLM 키 의존 |
| ruvnet/ruflo | 스웜 자율 실행이 핵심, 토큰 과다 |
| OpenBMB/ChatDev | 멀티에이전트 장기 대화, 키 필수 |
| nesquena/hermes-webui | Hermes Agent와 모델 키 없이는 빈 UI |
| microsoft/litebox | AI·FE 무관 시스템 소프트웨어 |
| google-research/harness2 | 자기 개선 루프, 키 필수, 토큰 과다 |
| EvoMap/evolver | 자기 진화 루프, 토큰 과다, 라이선스 전환 중 |
| coreyhaines31/marketingskills | 마케팅 스킬, 범위 밖 |
| Armur-Ai/Pentest-Swarm-AI | 자율 침투 테스트 스웜, 토큰 과다 |
| makecindy/cindy | 모델 공급자 없이 보여 줄 기능 없음 |
| debpalash/VoiceStudio | 음성 앱, 로컬 모델 무거움, 범위 밖 |
| pollen-robotics/microduck | 로봇 하드웨어 필요 |
| cloudflare/security-audit-skill | 다단계 멀티에이전트 감사, 토큰 과다 |
| ai-job-search-dev/ai-job-search | 구직용, 범위 밖 |
| google/ax | Kubernetes 클러스터 필요 |
| PrimeIntellect-ai/prime-agent | 장시간 자기 개선 루프, 키 필수 |

## 확인 못 함

- news.hada.io topic 34621: GeekNews가 자동 접근을 막아 어떤 레포인지 확인하지 못함

## 스킬 묶음 (2026-12-04 정리, 31개 중 이미 쓴 글 없음) — 2026-12-04 31편 모두 글로 씀·공개

개발·FE·검증에 쓰는 유명 에이전트 스킬. 공통 예제 앱과 기준선은 work/_skills-bench (ponytail 글과 같은 order-admin 앱, task1·task2).

| 묶음 | 레포 |
| --- | --- |
| 1 | mattpocock/skills, obra/superpowers, multica-ai/andrej-karpathy-skills, addyosmani/agent-skills, garrytan/gstack, anthropics/skills |
| 2 | anthropics/claude-plugins-official, vercel-labs/agent-skills, Leonxlnx/taste-skill, nextlevelbuilder/ui-ux-pro-max-skill, emilkowalski/skills, shadcn-ui/ui 스킬 |
| 3 | vercel/next.js skills, antfu/skills, vuejs-ai/skills, angular/skills, TanStack/intent, expo/skills |
| 4 | microsoft/playwright-cli, vercel-labs/agent-browser, SawyerHood/dev-browser, lackeyjb/playwright-skill, millionco/react-doctor, NVIDIA/SkillSpector |
| 5 | trailofbits/skills, JuliusBrussee/caveman, OthmanAdi/planning-with-files, ayghri/i-have-adhd, muratcankoylan/Agent-Skills-for-Context-Engineering, vercel-labs/skills |
| 6 | openai/skills |

## 기준 도구 묶음 (2026-12-04 추가, 트렌딩 편향 줄이기) — 2026-12-04 6편 모두 글로 씀·공개(openai/skills와 함께). Fieldbook 효과 측정 글(fieldbook-eval)도 공개

스킬·MCP 글이 비교 대상으로 삼는 주류 FE 검증 도구. 스킬 4묶음(검증·브라우저) 뒤에 진행한다. 후보: Playwright Test, Vitest, Storybook(테스트·MCP 포함), axe-core, Lighthouse CI, MSW.

제외: addyosmani/web-quality-skills(2026-08-24), greensock/gsap-skills(2026-07-29), vercel-labs/next-skills(2026-09-16, next.js 레포로 옮김), ComposioHQ/awesome-claude-skills(2026-09-18) — 3개월 넘게 업데이트 없음. 마케팅·과학·영상·글쓰기·리서치·Google Cloud 전용 스킬은 범위 밖. awesome 목록은 출처로만.
