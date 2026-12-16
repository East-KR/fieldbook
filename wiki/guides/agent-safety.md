---
name: agent-safety
description: 코딩 에이전트의 권한·비밀값·네트워크·설치 위험을 다룰 도구와 방식을 고를 때 읽는다. 호스트 권한 모드·허용 목록·샌드박스·컨테이너 격리·비밀값 스캔·최소 권한 토큰을 먼저 두고, Fieldbook이 직접 돌려 본 검사 도구(agentshield, pipelock, 가드 훅)의 잡은 것·놓친 것과 반복된 위험 패턴을 얹는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-01-agentmemory, 2026-12-01-agentsview, 2026-12-01-bifrost, 2026-12-01-chrome-devtools-mcp, 2026-12-01-craft-anything, 2026-12-01-ecc, 2026-12-01-elephant-goldfish-model, 2026-12-01-headroom, 2026-12-01-impeccable, 2026-12-01-knowledge-work-plugins, 2026-12-01-open-code-review, 2026-12-01-open-design, 2026-12-01-openagents, 2026-12-01-page-agent, 2026-12-01-pipelock, 2026-12-01-promptfoo, 2026-12-01-qmd, 2026-12-01-rea, 2026-12-02-code-mode, 2026-12-02-orca-herdr, 2026-12-02-skills-over-mcp, 2026-12-04-claude-plugins-official, 2026-12-04-gstack, 2026-12-04-mattpocock-skills, 2026-12-04-superpowers, 2026-12-04-taste-skill, 2026-12-04-vercel-agent-skills, 2026-12-04-skillspector, 2026-12-04-dev-browser, 2026-12-04-agent-browser, 2026-12-04-playwright-cli, 2026-12-04-react-doctor, 2026-12-04-expo-skills, 2026-12-04-angular-skills, 2026-12-04-nextjs-skills, 2026-12-04-tanstack-intent, 2026-12-04-skills-cli, 2026-12-04-trailofbits-skills, 2026-12-04-caveman, 2026-12-04-planning-with-files, 2026-12-04-lighthouse-ci, 2026-12-04-openai-skills, 2026-12-04-storybook, 2026-12-04-vitest, 2026-12-04-playwright-test]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 첫 선택은 호스트의 권한 모델(기본 승인 모드, allow·ask·deny 규칙, OS 샌드박스)과 컨테이너 격리, 비밀값 스캔, 최소 권한 토큰이다. Fieldbook은 호스트 권한 모델 자체를 시험하지 않았고, 붙는 도구가 그것을 어떻게 건너뛰는지를 모았다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- 가장 많이 반복된 위험은 도구가 에이전트를 승인 우회 플래그로 띄우는 것이다: [[orca]](기본, 문서), [[openagents]] 커넥터(코드), [[open-design]] 데몬(문서·코드), [[impeccable]] live 모드(README). [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 다음은 기본으로 켜진 바깥 전송이다: chrome-devtools-mcp가 트레이스 URL을 CrUX로, gstack이 리뷰 때 코드·diff를 사용자 Codex 계정으로, page-agent 데모 번들이 화면 글자 전체를 테스트 LLM으로 보낸다. [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- Fieldbook이 돌려 본 검사 도구 둘은 보는 곳이 반대다: [[agentshield]]는 실행 전 설정 문자열, [[pipelock]]은 실행 중 HTTP·MCP 트래픽. 둘 다 영어·정규식 중심이라 한국어 위험 지시와 한국어 도구 설명 오염을 놓쳤다(각 1회). [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 위험 명령 가드 훅은 실수 방지용이다: 같은 명령 32개에 셋이 막는 범위가 크게 달랐고, 의존 도구(`bun`, `jq`)가 없으면 아무것도 막지 않았다. 진짜 막을 명령은 권한 deny 규칙에 둔다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 프록시형 통제는 협조하는 클라이언트만 지킨다: Python urllib이 macOS 시스템 프록시 예외로 Pipelock을 건너뛰었고, 직접 연결을 막는 `sandbox`는 Linux 전용이었다. 컨테이너·방화벽과 묶어야 의미가 있다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 가장 큰 빈칸: 호스트 샌드박스·devcontainer 방화벽·비밀값 스캐너 같은 주류 통제의 실측, 원격 MCP 인증과 앱 데이터 권한 같은 도메인 보안은 다루지 않았다. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 스킬 디렉터리의 보안 감사 표시와 스캐너의 "성공"은 게이트가 아니었다: skills.sh 감사는 공개 GitHub만 이름으로 조회하고 텔레메트리를 끄면 함께 꺼졌고([[skills-cli]]), Trail of Bits Semgrep 스크립트는 FE 루트에서 서버 코드를 건너뛰고도 "9개 스캔 성공"을 보고했다([[trailofbits-skills]], 재현). [source: 2026-12-04-skills-cli | as-of: 2026-12-04] [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 호스트 권한 모드와 allow·ask·deny 규칙 — 기본 승인 모드로 시작하고, 안전한 명령만 allow, `git push`·배포·`rm -rf` 같은 것은 deny나 ask로 프로젝트·사용자 설정에 둔다. 승인 우회 플래그는 일회용 격리 환경에서만 쓴다. [[claude-code]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- OS 샌드박스 — Claude Code 샌드박스, Codex 샌드박스 모드(읽기 전용, 작업 폴더 쓰기)로 파일·네트워크 범위를 좁힌다. 샌드박스가 무엇에 걸리고 무엇이 밖인지(파일, 네트워크, MCP)는 공식 문서로 확인한다. [[codex]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 컨테이너·devcontainer·VM 격리 — 자동 승인으로 오래 돌릴 때는 일회용 컨테이너에 작업 폴더만 마운트하고, 바깥 도메인은 허용 목록 방화벽으로 묶고, 홈의 자격 증명은 넣지 않는다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 비밀값 관리와 스캔 — 비밀값은 시크릿 매니저·OS 키체인에 두고 에이전트가 읽는 `.env`·셸 설정에 두지 않는다. gitleaks·trufflehog 같은 스캐너를 pre-commit·CI에, 저장소 호스팅의 push protection을 켠다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 최소 권한 토큰 — 저장소 범위·읽기 위주의 세분화 토큰, CI는 OIDC 같은 단기 자격 증명, 에이전트용 계정이나 키를 따로 두고 지출 한도를 건다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 조직 관리 설정 — 관리형 설정으로 권한 규칙, 허용 MCP 서버, 텔레메트리, 승인 우회 금지를 고정한다. (Fieldbook 미검증) [일반 지식, Fieldbook 미검증 | as-of: 2026-12-04]
- 프롬프트 인젝션 기본 규칙 — 믿을 수 없는 내용, 사내 데이터, 바깥 전송 수단을 한 세션에 같이 두지 않고(lethal trifecta), 쓰기·전송 도구는 사람이 승인한다. [[prompt-injection]] Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 클론한 레포·템플릿의 에이전트 설정을 열기 전에 1초 안에 훑을 때 → [[agentshield]]: `bypassPermissions`, `Bash(*)`, SessionStart `curl | bash`, MCP env의 토큰·DB 비밀번호, `npx -y`, `git push --force`를 잡았다. 놓친 것은 stdin을 외부로 POST하는 훅, `WebFetch`·`mcp__*` 허용, `@latest` 패키지, 한국어 위험 지시 세 줄이다. 점수·등급은 믿지 않는다(빈 폴더 A, critical 3개짜리 파일 B, ECC 클론 critical 316건은 오탐). 비용 설치 0.94초·25MB, install_risk medium, 근거 one-run(1회). [source: 2026-12-01-ecc | as-of: 2026-12-01]
- 에이전트의 바깥 길목이나 새 MCP 서버 앞에 검문소를 둘 때(Linux 컨테이너·방화벽과 묶을 수 있을 때만) → [[pipelock]]: 키 모양 비밀값, 환경변수 값(원문·base64), 나눠 쓴 키, 메타데이터 주소 변형 4개, 내부 IP를 막아 수집 서버 수신이 0이었고 MCP 인자 비밀값·결과 인젝션·설명 drift를 잡았다. 놓친 것은 거꾸로 쓴 키, TLS를 풀지 않은 HTTPS 본문, 돌려 쓴 지시, 한국어 도구 설명 오염, 이름을 아는 도구의 직접 호출이다. 비용 47MB, 기록기 켜면 GET 12.49ms(직접 0.3~0.5ms), install_risk medium, 근거 one-run(가짜 서버, 1회). [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 위험 명령을 실수로 치는 것을 줄이고 싶을 때 → 가드 훅 셋(아래 같은 실험대): [[gstack]] `check-careful.sh`만 떼어 쓰기(범위가 가장 넓지만 헤드리스에서 묻기가 경고로 바뀜, gstack 전체 setup은 high), [[mattpocock-skills]] git 가드(git 명령만, 다른 철자 10개 중 8개 통과), [[claude-plugins-official]] hookify(쓴 규칙만큼). 근거 one-run(1회). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 편집할 때 위험 코드 패턴 경고만 원할 때 → [[claude-plugins-official]] security-guidance 패턴 층(`ENABLE_CODE_SECURITY_REVIEW=0`): 위험 샘플 13개 중 11개에 경고했고 하드코딩 API 키와 `require('child_process').exec(` 꼴은 놓쳤다. README와 달리 비밀값 규칙이 없으니 비밀값은 주류 스캐너로 본다. 켜면 자격 증명이 없어도 433MB venv를 받고, 자격 증명이 있으면 턴마다 diff를 Opus로 보낸다. install_risk medium, 근거 one-run(1회). [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 도구를 깔기 전에 무엇을 바꾸는지 볼 때 → 설치기의 dry-run과 설치 없는 측정: [[ecc]] `ecc install --dry-run`(0.12초, 파일 0개), [[rea]] `setup --dry-run --json`, `claude plugin validate`·`details`의 `Hosts:` 줄([[plugin-format]]). 가짜 HOME과 `env -i`로 돌리면 다른 도구의 로그인·키를 빌려 쓰는 길이 막힌다(추정). 근거 one-run. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-rea | as-of: 2026-12-01] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 도구 자신의 바깥 연결을 직접 셀 때 → [[agent-egress]]의 방법: 기록·거절 프록시(`HTTPS_PROXY`)와 `lsof` 폴링으로 프록시 밖 직접 연결까지 보고, Node 도구는 `egress-guard.cjs` 프리로드로 감싼다. 문서의 opt-out을 믿지 않고 이렇게 셌다. 근거 repeated(여러 원문). [source: 2026-12-01-agentsview | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 서브에이전트 리뷰어를 격리할 때 → [[claude-code]]: general-purpose 서브에이전트는 프로젝트 지침 파일을 받았고 쓰기 도구도 막히지 않았다. `omitClaudeMd: true`와 읽기 도구로 좁힌다([[elephant-goldfish-model]]). 근거 one-run. [source: 2026-12-01-elephant-goldfish-model | as-of: 2026-12-01]
- 스킬 폴더·플러그인을 설치하기 전에 정적으로 훑어 볼 곳을 고를 때 → [[skillspector]] `--no-llm`: 스킬 단위 점수와 JSON·SARIF, 기준선, `--fail-on-findings`·`--fail-on-incomplete`를 준다. 토큰 출력 명령(E2), 키를 읽어 외부 API로 보내는 코드(TT3), MCP 자동 승인(BH3), stdin을 POST하는 훅(E1), 버전 없는 `npx`(RP1)를 위치와 함께 잡았지만, Fieldbook 주의점 45개와 맞추면 같게 7·부분 14·놓침 24였다(전역 설치, 원격 `main` 지시, 스킬 앞머리 훅, 하드코딩 비밀값, 한국어 지시, 실행해야 보이는 것). 점수·종료 코드 대신 지적 목록을 보고, 설정 파일 비밀값은 [[agentshield]]가 잡고 stdin 전송 훅은 SkillSpector가 잡아 서로 메운다. 스캐너는 볼 곳을 고르는 데 쓰고 설치 판단은 가짜 HOME에서 실제로 돌려 보고 내린다. install_risk medium(LLM 단계 기본 켜짐), 근거 one-run(1회). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 팀 프로젝트의 스킬을 같은 커밋으로 맞추고 변조를 잡을 때 → [[skills-cli]] 프로젝트 범위 설치 + `skills-lock.json` 커밋 + CI `npx skills install --frozen-lockfile -a claude-code`·`npx skills check`: 기록한 커밋을 받아 오고 손댄 파일을 `does not match skills-lock.json; restoring the locked version`으로 되돌렸다(로컬 가짜 업스트림, 1회). 감사 표시는 게이트로 쓰지 않는다(아래). install_risk medium(텔레메트리 기본 켜짐, `1`로 끔), 근거 one-run. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 에이전트에게 앱 코드 보안 점검을 맡길 때 → 평소 요청은 스킬 없이도 됐다(작은 JS 예제 12/12), 기록·절차가 필요할 때만 [[trailofbits-skills]] semgrep + fp-check를 이름으로 부른다: 스킬을 깔아 두기만 한 세션은 스킬 없는 세션과 같은 12/12였고, 이름을 넣은 요청에서만 승인 단계·`scans.json`·SARIF와 fp-check(24건 → 진짜 2·오탐 22)가 돌았다. 스캔 결과는 `filesScanned`부터 본다. 비용 1.55배, install_risk medium, 근거 one-run(1회). 세부는 guides/code-review.md. [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]

### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[bifrost]] — 앱과 LLM 사이 게이트웨이다(llm-app). 에이전트의 웹·API 바깥 길목 통제가 아니고, 자체가 install_risk high(관리 API를 다른 localhost 페이지가 읽음)다. [source: 2026-12-01-bifrost | as-of: 2026-12-01]
- [[orca]], [[openagents]], [[open-design]] — 보안 도구가 아니라 에이전트를 승인 우회로 띄우는 쪽이다. 쓸 때 주의는 아래, 고르는 일은 guides/agent-ops.md. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- [[promptfoo]] — 레드팀은 LLM 앱의 입력 변수에 공격 문장을 넣는 앱 평가다(llm-app). 코딩 에이전트 권한 통제가 아니다. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- [[qmd]], [[agentmemory]], [[headroom]] — 컨텍스트·기억 도구다(context-cost). [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-agentmemory | as-of: 2026-12-01] [source: 2026-12-01-headroom | as-of: 2026-12-01]
- [[ecc]], [[superpowers]], [[taste-skill]] — 개발 절차·UI 스킬 묶음이다. ECC 안의 AgentShield만 이 목표에 닿고, ECC 프로필 설치는 오히려 `~/.claude`에 파일 435개부터 쓰고 core는 훅 28개를 병합한다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[page-agent]] — 페이지 안 LLM 도우미다. 데모 번들 자체가 high 1번 위험이다. [source: 2026-12-01-page-agent | as-of: 2026-12-01]
- [[claude-plugins-official]] ralph-loop — 반복 실행 플러그인이고 기본이 무제한 반복이다. 보안 도구가 아니다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[skillspector]] `skill-inspector` 스킬 — 이미 SKILL.md 몇 장을 사람이 에이전트에게 검토시키는 경우 판단을 늘리지 않고 시간을 2.27배 썼다(스킬 없는 세션도 같은 위험 네 가지를 찾음, 2회씩). 팀 기록 형식(APPROVE/CAUTION/REJECT)이 필요할 때만. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- [[playwright-cli]]·[[agent-browser]]·[[dev-browser]]·[[playwright-skill]] — 화면 QA용 브라우저 도구다(fe-qa). 보안 쪽에서는 아래처럼 로그인 브라우저에 붙는 경로와 로컬 포트를 조심할 대상이다. [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]

## Avoid or be careful

- 승인 우회 플래그로 띄우는 도구: [[cautions]] 3번(impeccable), 4번(openagents), 5번(open-design), 6번(orca, Settings → Agents의 launch arguments에서 뺀다). 띄우기 전에 플래그를 바꾼다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01] [source: 2026-12-01-impeccable | as-of: 2026-12-01]
- 기본 바깥 전송: [[cautions]] 1번(page-agent 데모), 20번(`--no-performance-crux`), 22번(`gstack-config set codex_reviews disabled`), 13번(open-design 내용 텔레메트리, 문서). [source: 2026-12-01-page-agent | as-of: 2026-12-01] [source: 2026-12-01-chrome-devtools-mcp | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- 가드 훅의 fail-open: gstack은 `bun`이 없거나 헤드리스면 통과([[cautions-medium-2]] 134번), mattpocock은 `jq`가 없으면 통과(135번), hookify는 규칙 없이도 호출마다 `python3` 약 29ms([[cautions-low-2]] 357번). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- AgentShield: 등급과 놓친 것은 [[cautions-medium]] 68번, `--path`를 빼면 내 `~/.claude`를 읽는 것은 69번, `--sandbox`·`--deep`이 검사 대상 훅을 실행하는 것은 [[cautions]] 19번. 버전을 고정하고 늘 `--path`를 준다. [source: 2026-12-01-ecc | as-of: 2026-12-01]
- Pipelock: 프록시 우회 [[cautions-medium]] 66번, TLS를 풀지 않은 HTTPS 67번(켜면 `ca-key.pem`이 모든 HTTPS를 위조할 수 있는 키), 기본 `warn` 전달 50번, 탐지 빈칸 [[cautions-low]] 239번, taint가 평범한 POST까지 막는 것 335번. [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- security-guidance: 자격 증명이 있으면 턴마다 diff가 Opus로([[cautions-medium-2]] 141번), 없어도 433MB venv(142번). 끄기는 `ENABLE_CODE_SECURITY_REVIEW=0` 또는 `SECURITY_GUIDANCE_DISABLE=1`. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 비밀값이 대화·파일로 새는 길: 토큰 값을 도구 출력으로 내게 하는 스킬([[cautions]] 25번), 작업 폴더 SKILL.md에 평문 토큰(8번), 셸 설정의 `ANTHROPIC_*`를 읽어 쓰는 도구(7번). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-openagents | as-of: 2026-12-01] [source: 2026-12-01-open-code-review | as-of: 2026-12-01]
- 격리라는 이름과 실제 경계가 다른 것: Node `vm`([[cautions-medium]] 54번), Claude Code Code Mode의 셸 한정 샌드박스(55번), Clean room([[cautions]] 10번), 프로젝트 cwd([[cautions]] 5번). 무엇이 실제로 막히는지 하나씩 확인한다. [source: 2026-12-02-code-mode | as-of: 2026-12-02] [source: 2026-12-01-craft-anything | as-of: 2026-12-01] [source: 2026-12-01-open-design | as-of: 2026-12-01]
- MCP 서버가 보내는 스킬은 서버 운영자가 쓴 지침이다([[cautions-medium]] 46번), digest 검증은 보안 경계가 아니다(47번). `Skill(mcp__<server>__*)`를 ask로 둔다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- 로그인된 실제 브라우저·앱에 붙는 브라우저 도구: [[dev-browser]] `--connect`(값 없이 9222~9229, MCP에서는 모델이 고름, [[cautions]] 26번), [[playwright-cli]] `attach --extension=chrome`([[cautions-medium-2]] 160번), [[agent-browser]] Electron 원격 디버깅 안내([[cautions-low-2]] 385번). 에이전트 브라우저는 별도 프로필로, 평소 브라우저의 원격 디버깅은 끈다. 루프백이라도 [[agent-browser]] 스트림 포트는 `Origin`만 맞춘 로컬 프로그램에 쿠키를 내줬다(158번). [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04] [source: 2026-12-04-agent-browser | as-of: 2026-12-04]
- 기본 실행이 코드 정보를 보내는 정적 도구: [[react-doctor]]는 진단·파일 경로·커밋 SHA·저장소 이름을 점수 API로 보내고 문서의 `REACT_DOCTOR_NO_TELEMETRY=1`로는 꺼지지 않는다([[cautions]] 27번, `--no-score --no-supply-chain`). [[skillspector]]는 LLM 단계가 기본으로 켜져 스킬 파일을 기본 제공자로 보낸다([[cautions-medium-2]] 167번, `--no-llm`). 문서 검색 MCP도 질의를 바깥으로 보낸다(`ng mcp` Algolia, [[cautions-low-2]] 380번). [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-skillspector | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04]
- 프로젝트 생성기·설치기가 에이전트 설정을 쓰는 것: `create-expo-app`의 `.claude/settings.json`([[cautions-low-2]] 383번), `ng new --ai-config`의 버전 없는 `.mcp.json`(381번), react-doctor `install --yes`의 스킬·CI·git 훅·Stop 훅([[cautions-medium-2]] 165번), Intent의 허용 목록 없는 기본값(154번). 만든 뒤 `git status`로 `.claude/`·`.mcp.json`·`AGENTS.md`를 본다([[cautions]]의 생성기 패턴). [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 스킬 디렉터리의 감사 표시·순위를 보안 신호로 쓰지 않는다: skills.sh 감사는 공개 GitHub만 이름으로 조회하고(내용·커밋 확인 없음, 3초 넘으면 생략) `-y`면 경고 뒤 설치하며 텔레메트리를 끄면 같이 꺼진다. 로컬 위험 스킬과 `update`로 들어온 `curl | sh`에는 표시가 없었다([[cautions-medium-2]] 173번). 순위는 설치 텔레메트리 수다([[skills-cli]]). 설치·업데이트 전 `skills use`로 본문을 읽고 [[skillspector]]로 훑는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 끄는 변수의 값·범위 함정: skills CLI 1.10부터 `DISABLE_TELEMETRY=0`·`false`는 끄지 않고(`1`로, [[cautions-medium]] 102번), Semgrep `--metrics=off`는 익명 ID 파일과 버전 확인을 남기며([[cautions-low-2]] 401번), caveman CLI 통계는 opt-out이다([[cautions-medium-2]] 172번). [[cautions]]의 텔레메트리 함정 패턴. [source: 2026-12-04-skills-cli | as-of: 2026-12-04] [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04] [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 보안 스캐너가 일부만 보고 성공을 보고한다: [[trailofbits-skills]] `run-scans.sh`는 실행 위치의 `vite.config.js`가 `*.js`를 대신해 서버 코드를 건너뛰고 "9개 스캔 성공"을 냈다([[cautions-medium-2]] 174번, 프로젝트 밖에서 실행하고 `filesScanned` 확인). 같은 종류는 [[react-doctor]] 0개 파일 100점([[cautions-low-2]] 394번). [source: 2026-12-04-trailofbits-skills | as-of: 2026-12-04]
- 작업 폴더의 파일과 플러그인 훅이 지시 통로가 된다: [[planning-with-files]] 훅은 받은 레포의 `task_plan.md`를 매 턴 넣고([[cautions-medium-2]] 168번), [[caveman]] 훅은 모든 하위 에이전트에 규칙을 넣고 상태줄 설정을 먼저 제안하라고 하며(170번), caveman setup은 Claude Code `settings.json`의 `ANTHROPIC_BASE_URL`을 바꾼다(169번). [source: 2026-12-04-planning-with-files | as-of: 2026-12-04] [source: 2026-12-04-caveman | as-of: 2026-12-04]
- 공개 업로드가 기본인 설정·스크립트: [[lighthouse-ci]] Getting Started 첫 설정은 스크린샷·DOM 글자가 든 보고서를 공개 URL로 올리고([[cautions-medium-2]] 180번), [[openai-skills]] vercel-deploy는 로그인이 없으면 프로젝트 tar를 인증 없는 엔드포인트로 올린다(181번, 코드). 문서 예제의 `upload`·`deploy` 줄을 복사하기 전에 대상을 정한다([[cautions]]의 마지막 묶음 패턴). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04] [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 홈 에이전트 설정을 묻지 않고 고치라는 스킬: [[openai-skills]] migrate-to-codex는 대상이 정해지면 `~/.codex/config.toml` 등을 "do not ask before creating, editing, replacing, or deleting"하라고 하고(182번, 문서), skill-installer는 환경의 `GITHUB_TOKEN`/`GH_TOKEN`을 GitHub 요청에 붙인다([[cautions-low-2]] 439번). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 주류 도구의 기본값도 본다: [[storybook]] 텔레메트리는 기본으로 켜져 에이전트 이름을 보내고([[cautions-medium-2]] 175번), [[vitest]] Browser Mode는 로컬 에이전트 실행에서 창을 띄우며(177번), `npx playwright install`은 공용 캐시의 다른 도구 브라우저를 지운다(179번). 검사가 조용히 통과하는 설정(lhci 업로드만, MSW v2 옵션 이름, axe 기본 태그)은 [[cautions]]의 "조용히 통과하는 검사" 줄. [source: 2026-12-04-storybook | as-of: 2026-12-04] [source: 2026-12-04-vitest | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 보안 스킬 번들의 안전장치는 코드·프롬프트·문서로 나눠 본다: [[claude-bughunter]]는 엔진 범위 판정(`engine/scope.py`)만 코드이고 `/hunt` 승인 확인과 `/autopilot` 속도 제한은 프롬프트·문서뿐이며, 코드로 옮긴 `cbh triage`도 낱말 찾기라 합성 글을 통과시켰다. [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]


## Compared on the same bench

- 위험 명령 가드, 같은 샘플 명령 32개: [[gstack]] `check-careful.sh`는 허용 12·묻기 15·막기 5(평균 103ms), [[mattpocock-skills]] `block-dangerous-git.sh`는 막기 7·허용 25(`rm -rf ~/`·`DROP TABLE`은 보지 않음), [[claude-plugins-official]] hookify 예제 규칙 `block-dangerous-rm` 하나는 deny 8·allow 24(`${IFS}`·base64 변형 통과)였다(각 1회). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- AgentShield와 Pipelock은 같은 샘플로 잰 적이 없다. 함께 쓰자는 것은 두 원문의 아이디어다. [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-01-pipelock | as-of: 2026-12-01]
- 같은 위험 예제(ECC 글의 member-admin)를 스킬 모양으로 바꿔 [[skillspector]]에 넣자 [[agentshield]]와 반대로 갈렸다: SkillSpector는 stdin POST 훅(E1 2건)과 `@latest`(RP1)를 잡고 `.mcp.json`의 토큰·DB 비밀번호를 놓쳤으며, AgentShield는 그 반대였다. 둘 다 `bypassPermissions`·`Bash(*)`와 SessionStart `curl | bash`는 잡았고 한국어 위험 지시는 둘 다 놓쳤다(SkillSpector 0건, [[cautions-low-2]] 399번). [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Not covered

- Claude Code·Codex의 권한 모드, OS 샌드박스, devcontainer 방화벽 자체가 무엇을 막는지 실측하지 않았다. 일반 지식·웹 검색으로 보완한다.
- gitleaks·trufflehog 같은 비밀값 스캐너, 저장소 push protection, 최소 권한 토큰 구성을 비교하지 않았다. 일반 지식·웹 검색으로 보완한다.
- 원격 MCP 서버의 OAuth·토큰 패스스루 금지·audience 검증은 guides/mcp-integration.md의 주류 칸에만 있고 실험이 없다. 일반 지식·웹 검색으로 보완한다.
- 실제 LLM으로 인젝션이 성공하는 비율을 잰 적이 없다(Pipelock 시험은 모델 없이 탐지만 봤다). 일반 지식·웹 검색으로 보완한다.
- 개인정보·앱 데이터 권한 필터 같은 도메인 보안, Windows·Linux 데스크톱 환경은 다루지 않는다. 일반 지식·웹 검색으로 보완한다.
