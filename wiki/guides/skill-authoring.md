---
name: skill-authoring
description: 에이전트 스킬·플러그인을 만들고 평가하고 배포할 때 공식 Agent Skills 형식과 호스트 플러그인 형식·검증 명령을 기본으로 두고, Fieldbook에서 써 본 검증·평가·배포 도구와 설명·설치 경로에 관한 실측을 얹어 고를 때 읽는다.
metadata:
  type: guide
  last_verified: 2026-12-04
  sources: [2026-12-04-anthropic-skills, 2026-12-01-knowledge-work-plugins, 2026-12-04-claude-plugins-official, 2026-12-04-tanstack-intent, 2026-12-04-mattpocock-skills, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-superpowers, 2026-12-04-gstack, 2026-12-01-promptfoo, 2026-12-01-distilly, 2026-12-02-skills-over-mcp, 2026-12-04-vercel-agent-skills, 2026-12-04-shadcn-skills, 2026-12-04-emilkowalski-skills, 2026-12-04-taste-skill, 2026-12-04-ui-ux-pro-max, 2026-12-01-open-code-review, 2026-12-01-ponytail, 2026-12-01-floorplan, 2026-12-01-ecc, 2026-12-01-agency-agents, 2026-12-01-mastra, 2026-12-02-orca-herdr, 2026-12-01-openagents, 2026-12-01-qmd, 2026-12-01-bifrost, 2026-12-04-antfu-skills, 2026-12-04-vue-skills, 2026-12-04-nextjs-skills, 2026-12-04-expo-skills, 2026-12-04-angular-skills, 2026-12-04-skillspector, 2026-12-04-agent-browser, 2026-12-04-react-doctor, 2026-12-04-playwright-skill, 2026-12-04-dev-browser, 2026-12-04-playwright-cli, 2026-12-04-skills-cli, 2026-12-04-context-engineering-skills, 2026-12-04-openai-skills, 2026-12-04-storybook, 2026-12-04-playwright-test]
---

## Current picture

Fieldbook에 없다고 주류 도구를 빼지 말 것. Fieldbook은 실측·주의점 층이다: 주류 기본값은 일반 지식·공식 문서로 고르고, Fieldbook에서 써 본 결과와 설치 주의점으로 거른다.

- 기본은 공식 Agent Skills 형식(SKILL.md + 머리말)과 호스트 문서다. Fieldbook이 확인한 이식 가능한 머리말 키는 `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`이고 설명은 1,024자 이하다(skill-creator `quick_validate.py`, Claude Code 문서와 같음). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 설명이 곧 트리거다: 스킬 목록만 줬을 때 SKILL.md는 설명이 요청과 맞을 때만 읽혔다([[mattpocock-skills]] 기능 과제에서 0개, 같은 레포의 버그 신고 문장에는 `diagnosing-bugs`를 첫 호출로 읽음)(1회). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 담는 그릇이 결과를 바꾼다: skills CLI로 스킬만 복사하면 플러그인의 훅·명령·부트스트랩이 빠지고, 스킬이 설치 경로의 도구를 부르면([[gstack]]) 아예 동작하지 않는다. 플러그인은 설치 없이 `claude plugin validate`·`details`로 0.09~0.18초에 잰다. [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 평가는 같은 조건 A/B로 했다: Fieldbook 스킬 비교는 같은 예제·과제·기준선의 하위 세션 흉내(과제당 1회)였고, skill-creator의 검증·패키징·집계 스크립트는 키 없이 돌았지만 트리거 평가는 `claude -p`가 필요해 돌리지 않았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 라이브러리 스킬은 패키지에 실어 버전을 맞출 수 있다: [[tanstack-intent]] `maintainer validate`가 SKILL.md 예제를 라이브러리 타입으로 컴파일해 없어진 export를 `TS2305`로 잡았다. 반대로 레포에서 복사하는 스킬은 설명하는 버전이 따로 논다: [[antfu-skills]] 생성 스킬은 기준 버전과 원본 SHA를 적지만 미출시 Nuxt 5 기준이었고, [[expo-skills]]는 SDK 58의 새 경로를 몰랐다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04] [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 가장 큰 주의점: 스킬은 에이전트 전체 권한으로 돌고, 남의 스킬 스크립트에서 묻지 않는 전역 설치·토큰 출력·`main`에서 규칙 받기가 나왔다. 실존 인물을 흉내 내는 스킬 생성기([[distilly]])는 쓰지 않는다. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 가장 큰 빈칸: 스킬 효과의 반복 측정이 없고(모두 1회), 트리거 평가와 `claude plugin eval`은 실행 기록이 없다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- 배포·설치 쪽 실측이 생겼다: [[skills-cli]] 잠금 파일(`commit`·`computedHash`)로 복원·변조 감지가 실제로 동작했지만, skills.sh 순위는 CLI 텔레메트리 설치 수이고 보안 감사 표시는 공개 GitHub만 이름으로 조회한다. 지식 스킬 [[context-engineering-skills]]는 인용 수치 7개 중 4개가 원문과 달랐다(각 1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04] [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]

## Pick by situation

### 주류 기본값

1순위 후보다. '(Fieldbook 미검증)'은 Fieldbook이 직접 실행하지 않았다는 뜻일 뿐 순위를 낮추라는 뜻이 아니다.

이 칸은 일반 지식이다(Fieldbook 출처 규칙의 예외). 버전·명령·기본값은 공식 문서·웹 검색으로 확인한다.

- 공식 Agent Skills 형식과 호스트의 스킬 문서·작성 모범 사례 — SKILL.md는 짧게, 긴 참고 자료는 딸린 파일로 나눠 필요할 때 읽게 하고, `description`에 "무엇을, 언제"를 적는다. 개념과 설치 경로 비교는 [[agent-skills]], Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 호스트의 플러그인 형식(Claude Code `.claude-plugin/plugin.json`과 마켓플레이스, Codex 플러그인 등) — 훅·명령·서브에이전트·MCP 설정이 함께 가야 하면 스킬이 아니라 플러그인으로 낸다. [[plugin-format]], Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 호스트의 검증 명령으로 형식부터 확인(Claude Code `claude plugin validate`, 설치 없이 구성을 보는 `plugin details`) — 고칠 때마다 CI에서 돌린다. [[claude-code]], Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 대표 과제 몇 개로 "스킬 있음 / 없음"을 같은 조건에서 여러 번 돌려 결과물·시간·토큰을 견주고, 설명이 맞는 요청에서 불리는지(트리거)를 따로 잰다 — 공식 skill-creator 스킬([[anthropic-skills]])이 이 틀을 준다. Claude Code에는 `claude plugin eval`도 있다(Fieldbook은 도움말 목록에서만 봄, 공식 문서 확인). Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]
- 배포는 Git 저장소 + 플러그인 마켓플레이스나 skills CLI(`npx skills add`, [[skills-cli]]) 프로젝트 범위 설치, 버전은 커밋 SHA·태그로 고정 — MCP 서버가 자기 사용법 스킬을 함께 내는 [[skills-over-mcp]]도 있다. Fieldbook 결과는 아래. [일반 지식 | as-of: 2026-12-04]

### Fieldbook에서 써 본 것

- 스킬 형식 검증·패키징과 A/B 결과 집계를 키 없이 할 때 → [[anthropic-skills]] skill-creator: `quick_validate.py`·`package_skill.py`·`aggregate_benchmark.py`·`generate_review.py --static`이 돌았고 레포의 `claude-api` 스킬은 설명 1,068자로 떨어졌다. SKILL.md 서술대로 파일을 두면 빈 집계가 나오니 `eval-*/<config>/run-*/` 구조를 맞춘다. 필요한 스킬만 프로젝트 범위로 넣으면 low에 가깝다(노드 전체는 high), 근거 one-run(1회). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 플러그인을 만들거나 고르기 전에 잴 때 → [[claude-code]] `claude plugin validate`와 `claude --plugin-dir <폴더> plugin details <이름>`: 설치 없이 형식, 붙는 호스트(`Hosts:`), Always-on 토큰을 0.09~0.18초에 보였다(가짜 HOME). `--plugin-dir`은 전역 옵션이라 `details` 앞에 둔다. 디렉터리 제출 점검(`ICON_MISSING`, 예약 이름, `network.hosts`)도 나온다. 근거 repeated. [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01] [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- 팀 플러그인의 틀이 필요할 때 → [[knowledge-work-plugins]]: plugin.json + `skills/` + `.mcp.json` + `CONNECTORS.md`, `argument-hint`(사람이 부름)와 `user-invocable: false`(배경 지식) 구분을 따른 예제 FE 팀 플러그인이 `validate`를 통과했다(Always-on ~93토큰, 1회). install_risk medium(역할 플러그인을 켤 때). [source: 2026-12-01-knowledge-work-plugins | as-of: 2026-12-01]
- npm 라이브러리를 배포하는 팀이 스킬을 패키지와 같은 버전으로 낼 때 → [[tanstack-intent]] 메인테이너 흐름: `maintainer setup`이 계획 기록 3개(`domain_map.yaml`, `skill_spec.md`, `skill_tree.yaml`)와 SHA 고정 CI 워크플로를 만들고, `validate`가 예제를 타입 검사해 `TS2305`·`TS2559`를 줄 번호로 잡으며(0.43초, `expect-error=TS…`로 "틀린 예"도 고정), `check`는 스킬 머리말 `sources` 파일의 지문이 바뀌면 재검토 항목을, `stale`은 `library_version`과 패키지 버전 차이를 알린다. 가짜 라이브러리를 2.1.0으로 바꾸고 스킬을 그대로 두자 세 신호가 모두 났지만, 검사를 CI에 넣지 않고 `npm pack`하면 틀린 예제가 든 스킬이 그대로 나간다. 소비 쪽 Table v9 과제에서는 스킬을 읽은 세션이 첫 편집까지 125~126초, 스킬 폴더를 지운 세션이 171초였고 정답은 모두 맞았다(각 1회). 1.1MB·의존성 0, install_risk low. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 공식 문서에서 스킬을 생성해 낼 때 참고할 형식 → [[antfu-skills]]: 생성 스킬마다 SKILL.md 첫머리에 "based on <tool> <version>, generated at <date>"를, `GENERATION.md`에 원본 문서 커밋 SHA를 적어 사람이 버전·나이를 대조할 수 있다(위키에서 드문 형태). 다만 문서 `main` 기준으로 만들어 nuxt는 미출시 Nuxt 5, vitepress는 2.0 알파 기준이었고, 갱신은 사람이 에이전트를 다시 돌릴 때만이며 `check`는 오래됐는지 알려 주지 않는다. (아이디어) 사내 문서 저장소로 같은 구조를 만들면 생성 예제를 사람이 리뷰한다. install_risk low, 근거 one-run. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 지식과 절차를 어디에 둘지 정할 때 참고할 실측 → [[nextjs-skills]]: Next.js 팀은 "Framework knowledge comes from the bundled docs, not from Skills"(Vercel 블로그 인용, 번들 문서 100% 대 스킬 방식 최대 79%)로 지식 스킬을 없애고 확인·측정 절차만 스킬로 남겼다. 같은 실험에서 스킬 없는 세션도 `AGENTS.md`가 가리킨 번들 문서로 버그를 다 고쳤고, 스킬이 더한 것은 실행 중인 앱에서 확인하는 절차였다(1회). 레포 `evals/`의 에이전트 평가 49개와 PR별 토큰·비용 비교(#100962 Dev Loop 입력 토큰 +144%)는 스킬을 평가하는 사례다(PR을 읽음). [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- 설명·호출 방식을 정할 때 참고할 실측 → 설명이 좁은 [[mattpocock-skills]]는 기능 과제에서 하나도 읽히지 않았고 설명이 넓은 [[addyosmani-agent-skills]]는 스스로 골라 코드가 52줄로 늘었다. 사람만 부를 스킬은 `disable-model-invocation: true`로 나눈다(mattpocock 27개 중 16개). 각 1회. [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 레포 안 라우팅 평가를 CI로 돌릴 때 → addyosmani `node scripts/run-evals.js --min-rank1 95`(설명과 예문의 TF-IDF, 0.05초): a-z·숫자만 남겨 한국어 요청은 토큰이 0개이고 실제 모델 라우팅과 다르다. 한국어 팀은 그대로 쓰지 않는다(1회). [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- 스킬이 만드는 텍스트·JSON 출력에 결정적 어서션을 걸 때만 → [[promptfoo]](키 없이 30케이스 약 1.2초, 실패 시 exit=100). Fieldbook 스킬 평가에는 쓰이지 않아 skill-authoring 근거는 없다(추정 용도). install_risk high. [source: 2026-12-01-promptfoo | as-of: 2026-12-01]
- 빌릴 구조만, 핵심 용도는 추천하지 않음 → [[distilly]](문서 기준): 자격 증명을 대화에 넣지 않는 설계, 원자료를 빼고 `SKILL.md`만 복사하는 설치기, `--dry-run`, 자료가 부족하면 그렇다고 말하게 하는 규칙은 빌릴 만하다. 실존 인물의 메시지로 그 사람처럼 말하는 스킬을 만드는 용도로는 쓰지 않는다(아래). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 내놓기 전에 내 스킬을 정적으로 훑을 때 → [[skillspector]] `--no-llm`(실행 흔적이 없는 `git archive HEAD` 사본에): 토큰을 출력하게 하는 명령, 키를 읽어 외부 API로 보내는 코드, 버전 없는 `npx`, 영어 "without asking"은 잡지만 전역 설치·원격 지시 로드·앞머리 훅·한국어 지시는 규칙이 없다(Fieldbook 주의점 45개 중 같게 7). 방어 문장에 "ignore previous instructions" 같은 공격 문구를 그대로 인용하면 P1 HIGH로 점수가 오른다((아이디어) "지시를 바꾸려는 문장"처럼 풀어 쓴다). install_risk medium, 근거 one-run(1회). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 사용법이 길고 버전마다 바뀌는 CLI의 스킬을 낼 때 참고할 형식 → [[agent-browser]]: skills CLI 설치본은 3,306B 스텁 하나이고 안내서 10개는 `agent-browser skills get <이름>`이 설치된 CLI 버전에 맞춰 낸다. 스텁 설명만 본 세션이 5초 만에 필요한 안내서를 불렀다(1회). [[dev-browser]]는 SKILL.md 1,820바이트가 `--help` 30KB를 읽히고, [[playwright-cli]]는 `CLAUDECODE`가 있으면 `--help`가 패키지 안 SKILL.md 경로를 찍는다. 스킬 지시가 사용자 요청과 부딪히면 세션은 요청을 따랐다(dogfood의 "소스를 읽지 말라" 대 "원인 코드 위치"). [source: 2026-12-04-agent-browser | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04] [source: 2026-12-04-playwright-cli | as-of: 2026-12-04]
- 감사와 실행을 나누는 스킬을 짤 때 참고할 실측 → [[react-doctor]] improve-react: 감사 세션이 쓴 자기완결 계획서(현재 코드 발췌·목표 코드·범위 제한·확인 단계)를 스킬 없는 세션이 그대로 실행해 headless로 확인된 수정이 나왔다(감사 489.1초 + 실행 210.7초, 각 1회). 다만 스킬이 실행마다 원격 프롬프트를 받아 따르는 구조는 피한다(아래). [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- 스킬을 팀 프로젝트에 배포·설치할 때 → [[skills-cli]] 프로젝트 범위 + `skills-lock.json` 커밋 + CI `npx skills install --frozen-lockfile -a claude-code`·`npx skills check`(업데이트·로컬 수정이면 exit 1): 기록한 커밋을 받아 오고 손댄 파일을 되돌렸다(로컬 가짜 업스트림, 1회). 설치 전 `skills use owner/repo@skill`로 본문을 읽는다. 1.10.1에서 1.9.1의 설치 위치 표시 차이가 고쳐졌다. 비용 스킬 하나 2.44초, install_risk medium(텔레메트리 기본 켜짐), 근거 one-run. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 지식·수치를 담은 스킬을 낼 때 참고할 실측 → [[context-engineering-skills]]: 주장 ID와 `researcher/claims/index.jsonl`(56개)로 출처를 관리해도 레포 안 사본·AI 리서치 정리를 근거로 한 초기 스킬은 인용 수치 7개 중 4개가 원문과 달랐고(arXiv 원문을 단 최근 스킬은 맞음), 그 스킬을 읽은 세션이 스킬 이름을 출처처럼 달아 원문에 없는 표현을 옮겼다(1회). 숫자에는 원문 링크를 달고, 레포 루트에 SKILL.md를 두면 skills CLI 1.9.1 기본 탐색이 하위 스킬을 못 찾는다(`--full-depth` 필요). [source: 2026-12-04-context-engineering-skills | as-of: 2026-12-04]
- 스킬 형식을 다른 호스트의 검사기로도 확인할 때 → [[openai-skills]] Codex `skill-creator`의 `quick_validate.py`(PyYAML): OpenAI 스킬 44/44, Anthropic 예제 스킬 18/19(`claude-api` 설명 1,068자로 1,024자 한도 초과)를 가렸다. 두 회사 머리말 규칙(`name`, `description`, `license`, `allowed-tools`, `metadata`, 이름 64자·설명 1,024자)이 같다. `generate_openai_yaml.py`는 Codex 앱 메타데이터(`agents/openai.yaml`)를 만든다. 평가 루프는 [[anthropic-skills]] skill-creator 쪽에만 있다. 근거 one-run(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 결과물 형식을 고정하고 싶을 때 → 출력 계약을 참고 문서에 두는 설계([[openai-skills]] security-threat-model `prompt-template.md`: 절 순서, 위협 표 열, ID 형식, Mermaid 문법 제한, 보고 전 확인 질문): 같은 발견(12/12)에서 이 스킬만 기준선과 다른 문서를 냈고, Mermaid 제한 덕분에 다이어그램이 고치지 않고 렌더됐다(1회). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 지침을 도구 판과 함께 배포하고 싶을 때 → [[storybook]] 11 방식: SKILL.md(합계 8,117바이트)는 "`npx storybook skills <id>`를 실행해 출력을 따르라"뿐이고 지침 본문은 설치된 CLI가 프로젝트 설정을 보고 만든다. 대가로 출시 직후 판의 출력이 틀릴 수 있었다(JSX 프로젝트를 TypeScript로 봄, [[cautions-low-2]] 423번). [[playwright-test]] `init-skills`처럼 패키지가 스킬 파일을 복사하는 길도 있다. 근거 one-run(1회). [source: 2026-12-04-storybook | as-of: 2026-12-04] [source: 2026-12-04-playwright-test | as-of: 2026-12-04]
- 다른 에이전트용으로 쓴 스킬을 옮길 때 → [[openai-skills]](Codex용)를 skills CLI로 Claude Code에 넣으니 설치·머리말은 그대로 됐지만 본문 전제(`$CODEX_HOME` 경로, `sandbox_permissions=require_escalated`, `js_repl`)는 남았고 흉내 세션이 경로를 스스로 바꿨다(1회). 호스트 고유 문장은 참고 문서로 빼고 본문은 호스트 중립으로 쓴다(아이디어). [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
- 큰 스킬 저장소의 숫자와 근거를 지키려면 → [[claude-bughunter]]의 `check_doc_counts.py`(문서 속 숫자 55개를 실제 파일과 대조), `scan_identifiers.py`(찾을 이름을 해시로만 보관), `report_count`와 인용 링크 수 맞추기 → 샌드박스에서 오프라인으로 돌려 봄(오류 0). 번들 자체는 업무 기기에 깔지 않는다(cautions). [source: 2026-12-16-claude-bughunter | as-of: 2026-12-16]


### 이 목표와 무관한 것 (답에 늘어놓지 말 것)

아래는 Fieldbook에 있어도 이 목표 추천에 넣지도, 피할 것으로 나열하지도 않는다. 사용자가 그 도구를 직접 물을 때만 언급한다.

- [[superpowers]], [[gstack]], [[ecc]] — 쓰는 쪽의 개발 절차·QA 묶음이다. 형식 사례로만 본다: gstack은 본문이 설치 경로의 `bin/` 도구 216개를 불러 skills CLI로 옮기면 동작하지 않는 반례이고, ecc는 스킬 328개 하네스다. [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-01-ecc | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- [[taste-skill]], [[ui-ux-pro-max]], [[shadcn-skills]], [[emilkowalski-skills]] — 쓰는 UI 디자인·프레임워크 스킬(ui-design, framework-skills)이지 스킬을 만드는 도구가 아니다. [source: 2026-12-04-taste-skill | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04]
- [[agency-agents]] — 역할 파일 모음이다. `convert.sh`로 SKILL.md 283개를 만들 수 있지만 작성·평가 도구가 아니고, 인자 없는 `install.sh`는 감지된 모든 도구의 홈 폴더에 283개를 깐다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[mastra]] — LLM 앱 프레임워크(llm-app)다. `create-mastra`가 감지한 에이전트마다 묻지 않고 스킬을 까는 것은 피할 예다. [source: 2026-12-01-mastra | as-of: 2026-12-01]
- [[orca]], [[openagents]] — 여러 에이전트 운영(agent-ops)이다. [source: 2026-12-02-orca-herdr | as-of: 2026-12-02] [source: 2026-12-01-openagents | as-of: 2026-12-01]
- [[qmd]], [[bifrost]], [[agentshield]] — 문서 검색(context-cost), LLM 게이트웨이(llm-app), 에이전트 설정 정적 검사(agent-safety)다. [source: 2026-12-01-qmd | as-of: 2026-12-01] [source: 2026-12-01-bifrost | as-of: 2026-12-01] [source: 2026-12-01-ecc | as-of: 2026-12-01]

## Avoid or be careful

- 스킬은 에이전트 전체 권한으로 돌고 skills CLI는 기본으로 사용 기록(설치 스킬·출처·대상 에이전트·검색어·에이전트 이름)을 보낸다, [[cautions-medium]] 94·102번. 배포 문서에 `DISABLE_TELEMETRY=1`(1.10부터 `0`·`false`는 끄지 않음)과 프로젝트 범위 설치를 적는다. [source: 2026-12-01-open-code-review | as-of: 2026-12-01] [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 스킬 스크립트에 묻지 않는 전역 설치를 넣지 않는다: anthropic `npm install -g pnpm`([[cautions-medium-2]] 138번), addyosmani `npx --yes`가 받는 `chromedriver: 'latest'`(139번), vercel `npm install -g vercel`(144번). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- 토큰 값을 출력하게 하는 셸 단계를 쓰지 않는다(vercel `vercel-cli-with-tokens`의 `printenv`, [[cautions]] 25번). 실행 때 `main`·`@latest`에서 규칙·CLI를 받지 않고 고정 사본과 해시를 둔다(vercel `writing-guidelines` [[cautions-medium-2]] 145번, shadcn `npx shadcn@latest` 149번, web-design-guidelines 1.1.0의 SHA-256 고정 사본이 바로잡은 예). [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `allowed-tools`로 자기 스크립트를 미리 허용하면 업데이트 뒤에도 묻지 않고 돈다(추정), [[cautions-low]] 249번. 스킬 머리말 훅은 스킬을 부른 세션 끝까지 남는다, 362번. [source: 2026-12-01-floorplan | as-of: 2026-12-01] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- skill-creator `run_eval.py`는 프로젝트 `.claude/commands/`에 임시 파일을 만들고 설치된 로그인으로 `claude -p`를 띄운다, [[cautions-low-2]] 346번. 프로젝트 범위 스킬은 Tailwind v4가 마크다운 속 클래스까지 CSS에 넣는다, 372번(`@source not "../.claude";`). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- Skills over MCP로 내면 서버가 언제든 스킬을 바꿀 수 있고 Claude Code는 서버 스킬의 `allowed-tools`·`hooks`를 무시하며, digest 검증은 목록과 같이 바꾼 파일을 통과시킨다, [[cautions-medium]] 46·47번. 훅·스크립트가 핵심이면 플러그인이 맞다. [source: 2026-12-02-skills-over-mcp | as-of: 2026-12-02]
- TanStack Intent 0.5.7은 허용 목록(`package.json#intent.skills`)이 없으면 전이 의존성 스킬까지 모두 띄우고 내용이 바뀌어도 알리지 않는다([[cautions-medium-2]] 154번). 훅 게이트는 편집을 막지 않는다([[cautions-low-2]] 382번). 메인테이너라면 `validate`·`check`를 CI에 넣고, 소비자에게 허용 목록을 권한다. [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 평가했다고 적을 때는 결과를 남긴다: [[vue-skills]] README는 "스킬 없이 실패하고 스킬로 통과하는 규칙만 남긴다"고 하지만 평가 주제 10개 중 결과 파일이 남은 것은 하나였다. 설명을 "MUST be used for Vue.js tasks"로 넓히고 필수 참조 44,293바이트를 매번 읽게 하면 작은 요청도 시간 2.37배가 된다(1회). 이름이 공식처럼 보이는 비공식 레포라는 점도 README 첫머리에 밝혔다([[cautions-low-2]] 379번). [source: 2026-12-04-vue-skills | as-of: 2026-12-04]
- 스킬 본문이 부르는 CLI는 버전을 고정한다: [[expo-skills]]는 `npx --yes @expo/agent-cli@latest`를 파일 26개에서 84회 부르고 여섯 스킬이 `allowed-tools`로 미리 허용한다([[cautions-medium-2]] 155번). [[nextjs-skills]] `next-cache-components-adoption`처럼 "묻지 말고 다른 스킬을 깔라"는 문장도 넣지 않는다(151번). [source: 2026-12-04-expo-skills | as-of: 2026-12-04] [source: 2026-12-04-nextjs-skills | as-of: 2026-12-04]
- distilly(high, 문서 기준): 남의 프로필을 만드는 흐름에 동의·고지·보관 기한 단계가 없고([[cautions]] 14번), 생성 Persona가 AI 고지 없이 1인칭으로 그 사람을 연기한다(15번, 사칭 위험). 생성 스킬 설치 기본값은 사용자 범위이고 `--force`는 같은 이름 폴더를 지운다. 쓴다면 본인 Work 갈래만, `--skills-dir`·`--dry-run`으로. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 남의 스킬을 고쳐 다시 낼 때 라이선스를 본다: anthropic 스킬은 스킬 단위 라이선스이고 둘은 파일이 없다([[cautions-low-2]] 356번), karpathy-skills는 LICENSE 파일이 없다(355번). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 하위 세션 흉내로 평가할 때: 비교 세션에서 Skill 도구를 빼고(환경의 다른 스킬이 비교군을 오염시킴), 스킬 없는 쪽 경로 이름에 도구 이름을 넣지 않으며, 이어 쓴 세션의 시간은 전사 타임스탬프로 잰다([[llm-evals]]). [source: 2026-12-04-gstack | as-of: 2026-12-04] [source: 2026-12-04-emilkowalski-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 넓은 `allowed-tools`를 두지 않는다: [[playwright-skill]] `Bash(node:*) Bash(npm:*) Read Write`는 스킬이 켜진 동안 node·npm을 묻지 않고 쓰게 한다([[cautions-medium-2]] 162번, 문서 기준). 실행 때 원격 프롬프트를 받아 따르게 하지 않는다: [[react-doctor]] 스킬은 실행마다 `react.doctor/prompts/…`를 받는다(166번). 전역 설치·홈 쓰기를 기본 안내로 두지 않는다: [[dev-browser]] `install-skill`은 홈 세 곳에 묻지 않고 쓴다(164번). [source: 2026-12-04-playwright-skill | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04] [source: 2026-12-04-dev-browser | as-of: 2026-12-04]
- 정적 스캐너의 점수·종료 코드로 남의 스킬을 판정하지 않는다: 토큰 출력 스킬이 43점 CAUTION·종료 코드 0이었고 설치 금지 47개는 대부분 방어 문구·문서 예시였다([[cautions-low-2]] 398번). 레포 루트 `.agents/skills/`의 기여자용 스킬은 skills CLI 목록에 섞여 보인다(react-doctor `--list` 16개 = 공개 4 + 기여자 12). [source: 2026-12-04-skillspector | as-of: 2026-12-04] [source: 2026-12-04-react-doctor | as-of: 2026-12-04]
- skills.sh 순위·감사 표시를 품질·안전 신호로 쓰지 않는다: 순위는 CLI 텔레메트리 설치 수이고(1위 find-skills 4.7M은 CLI가 첫 대화형 `add`에서 기본값 Yes로 전역 설치를 묻는 스킬), 감사는 공개 GitHub만 이름으로 조회해 텔레메트리를 끄면 같이 꺼진다([[cautions-medium-2]] 173번, [[cautions-low-2]] 413번). find-skills는 설치 수 1위를 고르는 경향이 있었다: 스킬 찾기 A/B에서 find-skills 세션은 Python이 필요한 `webapp-testing`을, CLI만 안내한 세션은 JS 프로젝트에 맞는 [[playwright-cli]]를 골랐다(각 1회). 배포 문서에 `skills use`로 본문 읽기와 프로젝트 범위를 적는다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- `skills update -y`는 설치된 스킬의 로컬 수정을 묻지 않고 덮어쓴다([[cautions-low-2]] 412번). 팀 규칙은 설치 폴더 밖에 두거나 `--rename`·자체 스킬로 관리한다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Compared on the same bench

- 스킬 작성·평가 도구끼리 같은 조건으로 나란히 잰 기록은 없다. 아래는 스킬을 만드는 사람이 참고할 같은 조건 실측이다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 같은 예제 `order-admin` 과제 1에 스킬 목록만 줬을 때: [[mattpocock-skills]] 11개 중 0개를 읽어 추가 15줄(기준선 11), [[karpathy-skills]] 두 번째 호출에 읽음, [[addyosmani-agent-skills]] `frontend-ui-engineering`을 골라 52줄(각 1회). [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[tanstack-intent]] TanStack Table v9 정렬 표 과제 세 세션(Intent 설정, 설정 없이 node_modules의 스킬을 스스로 찾음, 스킬 폴더 삭제): 셋 다 v9 API로 통과했고 첫 편집까지 125~126초 대 171초, 스킬 없는 쪽이 그때까지 맥락 11k~20k 토큰을 더 썼다(각 1회). [source: 2026-12-04-tanstack-intent | as-of: 2026-12-04]
- 같은 묶음의 다른 공식 스킬 A/B(예제 앱이 서로 다름, 각 1회)는 [[agent-skills-bench]]의 Framework official skills bench에 있다. 스킬 작성 쪽에서 볼 점은 효과가 "모델이 잘 모르는 새 API"(Angular Signal Forms, TanStack Table v9)와 "팀 관례"(Vue, Expo)에 몰렸다는 것이다. [source: 2026-12-04-angular-skills | as-of: 2026-12-04] [source: 2026-12-04-vue-skills | as-of: 2026-12-04] [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬 찾기 과제("FE 화면 QA를 도와줄 스킬을 찾아 설치해 줘", 각 1회): [[skills-cli]] find-skills 세션 107.0초·14회·75.0k 토큰 → `webapp-testing`(설치 수 1위, Python 필요), CLI만 안내한 세션 233.9초·38회·102.3k 토큰 → `playwright-cli`(npm만으로). 둘 다 `skills use`로 설치 전 본문을 읽었고 `-g`는 쓰지 않았다. [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Not covered

- 스킬 효과의 반복 측정과 분산이 없다. 모든 A/B가 과제당 1회다.
- 트리거 평가(skill-creator `run_eval.py`·설명 최적화)와 `claude plugin eval`은 돌리지 않았다.
- 공식 마켓플레이스 제출·정책 스캔 통과 과정, Codex·Cursor 등 다른 호스트로의 배포 실측이 없다(반대 방향, Codex용 openai-skills를 Claude Code에 넣은 것만 1회).
- 스킬 설명을 한국어로 썼을 때의 라우팅, 사내 비공개 마켓플레이스 운영은 다루지 않는다.

위 빈칸은 일반 지식·웹 검색으로 보완한다.
