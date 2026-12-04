---
name: anthropic-skills
description: anthropics/skills. Anthropic이 Claude 스킬 기능을 보여 주려고 공개한 예제 스킬 모음(스킬 20개, Claude Code 플러그인 마켓 anthropic-agent-skills). frontend-design(디자인 지침 한 장)을 같은 관리자 화면에 스킬 있음/없음으로 돌린 A/B 결과, webapp-testing의 with_server.py 헬퍼와 숨은 버그를 찾은 QA 세션, skill-creator 평가 스크립트 중 키 없이 도는 것과 claude -p가 필요한 것, web-artifacts-builder가 pnpm 12·create-vite 9와 어긋나는 곳, 스킬별 라이선스(Apache 2.0 18개, 없음 2개), Claude Code·claude.ai·API에서 스킬 쓰는 법의 차이를 볼 때 읽는다.
aliases: ["anthropics/skills", "Anthropic skills", "Anthropic 공식 스킬", "anthropic-agent-skills", "example-skills", "document-skills", "frontend-design", "webapp-testing", "with_server.py", "web-artifacts-builder", "init-artifact.sh", "bundle-artifact.sh", "skill-creator", "quick_validate.py", "package_skill.py", "aggregate_benchmark.py", "generate_review.py", "run_eval.py", "run_loop.py", "mcp-builder", "claude-api skill", "docx skill", "pdf skill", "pptx skill", "xlsx skill", "template-skill", "academy-guide", "discernment-nudge", "doc-coauthoring", "프런트엔드 디자인 스킬"]
metadata:
  type: agent-skill
  repo: anthropics/skills
  homepage: https://agentskills.io
  license: Apache-2.0
  tags: [AI×FE, 에이전트 스킬, 디자인 QA, E2E 테스트, LLM 평가]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-anthropic-skills, 2026-12-04-vercel-agent-skills, 2026-12-04-shadcn-skills, 2026-12-04-claude-plugins-official, 2026-12-04-ui-ux-pro-max, 2026-12-04-taste-skill, 2026-12-04-skills-cli, 2026-12-04-lighthouse-ci, 2026-12-04-openai-skills]
  goals: [ui-design, fe-qa, skill-authoring]
  use_when: "있는 관리자·업무 화면을 보기 좋게 다듬되 기능·라벨·표기는 그대로 두고 싶을 때 frontend-design(같은 관리자 과제 다섯 세션 중 코드 167줄로 가장 작았고 필터·검색을 일부러 뺐다). 브라우저로 한 줄 QA를 맡길 때 webapp-testing(심은 취소 버그를 원인 줄까지 찾음), 팀 스킬 A/B를 키 없이 검증·집계·공유할 때 skill-creator 스크립트."
  avoid_when: "결과를 화면으로 확인할 수 없는 세션에 다듬기만 맡길 때(390px 넘침을 내고 밀리지 않는다고 답함, headless 확인을 붙인다). 검사기가 필요할 때(지침 한 장뿐, impeccable·hallmark 쪽). (문서 기준) README의 example-skills를 통째로 깔면 web-artifacts-builder의 묻지 않는 `npm install -g pnpm`이 따라오니 필요한 스킬만 넣는다."
  install_risk: high
  cost: "skills CLI 설치 2.22초(frontend-design 1개), 관리자 다듬기 175.8초·66,827토큰·코드 167줄 대 스킬 없음 287.7초·77,096토큰·282줄(재설치 포함, 1회), webapp-testing QA 137.7초(재설치 33.7초 포함, 1회)"
  evidence: one-run
---

## Current picture

- Anthropic의 예제 스킬 레포다. 스킬 20개(`skills/` 19개 + `template`)와 플러그인 마켓 `.claude-plugin/marketplace.json`(플러그인 5개)이 있고, 훅·설치 스크립트·텔레메트리는 없다. README는 "demonstration and educational purposes only"라고 적는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 라이선스는 스킬 단위다. 루트 LICENSE가 없어 GitHub API 라이선스 값은 null이고, 18개 스킬이 Apache 2.0 `LICENSE.txt`를 갖는다. `doc-coauthoring`과 `template`은 라이선스 파일이 없다. docx·pdf·pptx·xlsx는 2026-11-06에 독점 라이선스에서 Apache 2.0으로 바뀌었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design A/B(같은 모델 하위 세션 1회씩, "주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요"): 스킬 쪽은 기능을 더하지 않고 상태 진행 막대 하나만 얹었다(+187줄, 코드 167줄, 파일 2개). 스킬 없는 쪽은 상태 필터·정렬·확인 모달·카드 패널·색 배지·고정폭 주문번호를 붙이고 라벨·금액 표기를 바꿨다(+322줄, 코드 282줄, 파일 4개). 새 의존성은 둘 다 0. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 두 디자인 세션 모두 390px에서 페이지 전체가 가로로 밀렸다(scrollWidth 684, 573). 마지막 `<th>` 안 `.sr-only`(position absolute)가 `overflow-x:auto` 상자를 빠져나간 탓이고, `.table-wrap{position:relative}` 한 줄로 390이 됐다. 두 세션 모두 "페이지는 밀리지 않는다"고 답했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- webapp-testing 세션은 일부러 심은 "검색 후 취소하면 다른 주문이 취소되는" 버그를 재현 단계·원인 줄·고치는 법까지 찾았다(137.7초, 도구 19회). 시험 스크립트를 쓰기 전에 App.jsx를 먼저 읽었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skill-creator: `quick_validate.py`, `package_skill.py`, `aggregate_benchmark.py`, `generate_review.py --static`은 키 없이 돌았다. `run_eval.py`·`run_loop.py`·`improve_description.py`는 `claude -p`를 띄워서 돌리지 않았다. 레포의 `claude-api` 스킬은 설명 1,068자로 자체 검증기에서 떨어졌다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: `web-artifacts-builder/scripts/init-artifact.sh`는 pnpm이 없으면 `npm install -g pnpm`을 묻지 않고 실행한다. `with_server.py`는 `cd … && npm run dev` 형태에서 vite를 고아 프로세스로 남긴다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- [[impeccable]] 탐지기(4.12.1)는 원본·스킬·스킬 없음 세 화면 모두 1280px·390px에서 0건이었다. 관리자 표 화면에서는 차이를 가려내지 못했다([[ai-slop]]). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, Licenses, Surfaces, How to run, frontend-design A/B, webapp-testing, skill-creator, web-artifacts-builder, Other skills, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 있는 화면 다듬기에서 frontend-design이 범위를 가장 잘 지켰다: 같은 관리자 과제 다섯 세션 중 코드 167줄로 가장 작았고, 필터·검색을 "기능이지 다듬기가 아니라서" 뺐으며 라벨·`₩` 표기를 지켰다(분석자 채점 6/7 대 스킬 없음 5/7, 1회). 기능을 덧붙이지 않은 것은 [[vercel-agent-skills]](174줄)도 같았고, [[ui-ux-pro-max]](452줄)·[[taste-skill]](350줄)·스킬 없음(282줄)은 검색·필터·확인 창을 더했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) 지침만으로는 레이아웃 버그를 막지 못한다: frontend-design 세션도 390px에서 페이지를 684px로 밀고 "페이지는 밀리지 않는다"고 답했다. 브라우저 없는 네 세션이 모두 같은 `.sr-only` 넘침을 냈고 화면을 찍어 본 [[taste-skill]] 세션만 고쳤으니, 버그를 가른 것은 스킬보다 렌더링 확인이었다. 스킬 없는 화면이 'AI 티' 군집 (4)·(5)와 겹쳤는데도 [[impeccable]] 탐지기는 세 화면 모두 0건이었다. 다듬기 뒤에는 webapp-testing이나 headless 390px 확인을 붙인다(1회). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- (판정) webapp-testing은 "브라우저로 확인해 줘" 한 줄 QA에 맞다: 증상 설명 없이 심은 취소 버그를 재현 단계·원인 줄·고칠 법까지 찾았다(137.7초 중 재설치 33.7초, 1회). 서버 명령에 `cd … &&`를 넣으면 vite가 고아로 남으니 포트를 고정하고 `cd` 없이 준다([[cautions-low-2]] 310번). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) skill-creator는 검증·패키징·집계·정적 뷰어까지는 키 없이 돌아 팀 스킬 A/B를 담기에 쓸 만했다. 트리거 평가(`run_eval.py`)는 `claude -p`와 설치된 로그인을 써서 돌리지 않았다(문서 기준, [[cautions-low-2]] 304번). `aggregate_benchmark.py`는 SKILL.md 서술대로 파일을 두면 빈 집계가 나오고 1회에도 "3 runs"를 찍으니 `eval-*/<config>/run-*/` 구조를 맞춘다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) install_risk high(기준 1, 기본 설치에 든 모델 호출 스킬의 동작): README의 `example-skills` 플러그인에는 12개 구성상 web-artifacts-builder가 들어 있고(추정), 그 `init-artifact.sh`는 pnpm이 없으면 묻지 않고 `npm install -g pnpm`을 돈다([[cautions-medium-2]] 132번, 코드 기준). 낮추는 법: 필요한 스킬만 프로젝트 범위로 넣으면(`npx skills add anthropics/skills --skill frontend-design`, 이번 방식) 훅·텔레메트리 없는 마크다운이라 low에 가깝고, web-artifacts-builder를 쓸 때는 작업 폴더 PATH 앞에 `exec corepack pnpm "$@"` 대체 파일을 둔다. 그 밖에 [[cautions-low-2]] 309번(뷰어 서버 모드가 포트 점유 프로세스를 끔, `--static`으로 피함), 314번(스킬 단위 라이선스, `doc-coauthoring`·`template`은 파일 없음). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (판정) 비용은 기준선보다 적었다: frontend-design 세션 175.8초·66,827토큰 대 스킬 없음 287.7초·77,096토큰(둘 다 재설치 포함, 1회)이고, 같은 과제의 [[ui-ux-pro-max]] 428.8초·131,086토큰, [[taste-skill]] 468.8초·128,272토큰보다 훨씬 가볍다. 한국어 요청에 영어로 답했으니 프로젝트 지침에 답장 언어를 적는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]

## What it is

- 분석 커밋 `6e83444`(2026-12-01, "Update claude-api skill: Claude Fable 5.2, API version 2026-10-21, and new guides (#2327)"), GitHub 별 204,032, 포크 23,886(2026-12-04), 레포 생성 2025-09-22. 얕은 클론 17MB. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 하나는 폴더 하나: SKILL.md(앞머리 `name`, `description`) + 필요하면 `scripts/`, `references/`, `assets/`. `spec/agent-skills-spec.md`는 agentskills.io/specification으로 안내하는 한 줄이다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skills CLI(`npx skills@1.9.1 add anthropics/skills`)는 "Found 20 skills"라고 센다(template-skill 포함). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 플러그인 마켓 이름 `anthropic-agent-skills`, 플러그인 5개: `document-skills`(4), `example-skills`(12), `claude-api`, `academy-guide`, `discernment-nudge`(각 1). 모두 `"source": "./"`, `"strict": false`이고 훅·MCP 설정은 없다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 번들 스크립트의 네트워크: claude-api 진단 스크립트(api.anthropic.com), mcp-builder `evaluation.py`(Anthropic API), skill-creator 보고서·뷰어(Google Fonts, SheetJS CDN), web-artifacts-builder(npm 레지스트리). Office 스크립트의 URL은 대부분 OOXML 네임스페이스 문자열이다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Skills

- 개발·FE: `frontend-design`(SKILL.md 9,390바이트), `webapp-testing`(3,913바이트 + `scripts/with_server.py` + 예제 3개), `web-artifacts-builder`(3,087바이트 + 셸 스크립트 2개 + shadcn tarball), `mcp-builder`(11,129바이트 + 참고 문서 5개 118,008바이트 + 평가 스크립트), `skill-creator`(485줄, 33,168바이트 + agents 3 + scripts 7 + 뷰어), `claude-api`(SKILL.md 112,918바이트, 635줄, 파일 111개). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 문서: `docx`(파일 61개, docx-js·pandoc·LibreOffice), `pptx`(58개, pptxgenjs·python-pptx), `xlsx`(53개, openpyxl·LibreOffice 재계산), `pdf`(12개, pypdf·pdfplumber·reportlab). docx·pptx·xlsx가 같은 `scripts/office/`를 각자 복사해 갖는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 창작·디자인: `algorithmic-art`, `canvas-design`, `theme-factory`, `brand-guidelines`, `slack-gif-creator`. 글·소통: `doc-coauthoring`, `internal-comms`. 안내: `academy-guide`, `discernment-nudge`. 틀: `template`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design 요지: 디자인 스튜디오 리드 역할, 주제(업종·소재·어휘)에서 선택을 끌어내기, 두 단계(색 4~6개 hex·글꼴·ASCII 와이어프레임 계획 → 뻔한지 검토 → 코드), "Spend your boldness in one place", 반응형·키보드 포커스·reduced motion 바닥, 환경이 되면 스크린샷으로 자기 비평, UI 문구 지침. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design이 꼽는 AI 디자인 군집 5개: (1) 크림 바탕 #F4F1EA 근처 + 세리프 + 테라코타 #D97757 근처(Anthropic 자신의 Claude 강조색이라 티가 된다), (2) 거의 검정 바탕 + 형광 초록·주홍 하나, (3) 가는 선·각진 모서리의 신문형, (4) 똑같은 둥근 카드·같은 그림자·그라데이션의 SaaS 카드 키트, (5) 대문자 eyebrow, 가운데점 메타, `WORD — fragment`, #0B0B0B 같은 물든 검정, 작은 데이터 라벨의 monospace, 버튼 글자 뒤 `→`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design 판 변화: 2025-12-01 판 4,275바이트("NEVER use … Inter, Roboto, Arial, system fonts", 과감한 방향, 그레인 오버레이 등) → 2026-06-09 판 8,260바이트 → 2026-09-03 판 9,390바이트("avoid generic design defaults"). 지금 판은 Inter를 이름으로 대지 않는다. 같은 레포 web-artifacts-builder에는 "avoid … Inter font"가 남아 있다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Licenses

- `LICENSE.txt` md5 기준 세 판: 13개는 "Copyright 2026 Anthropic, PBC."가 채워진 Apache 2.0, 문서 스킬 4개는 저작권 줄이 `[yyyy] [name of copyright owner]` 빈칸 그대로, frontend-design은 부록(APPENDIX)이 빠진 판. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- docx `LICENSE.txt`는 커밋 `ef74077`(2025-12-01) 판에서 "© 2025 Anthropic, PBC. All rights reserved." + Anthropic 약관 적용 + 추가 제한이었고, `2c5958e`(2026-11-06, "Move Office skills to the Apache 2.0 license (#2146)")에서 Apache 2.0이 됐다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `THIRD_PARTY_NOTICES.md`: imageio(BSD 2), FFmpeg 7.0.2(GPL v3), Pillow(HPND), 글꼴 다수(SIL OFL 1.1). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Surfaces

- Claude Code(README, 실행 안 함): `/plugin marketplace add anthropics/skills` → `/plugin install document-skills@anthropic-agent-skills` 또는 `example-skills@anthropic-agent-skills`. 문서에 따르면 플러그인 스킬은 `/plugin-name:skill-name`으로 불리고, 목록의 설명은 1,536자에서 잘리며, 본문은 불릴 때만 들어온다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 문서에 따르면 Anthropic 운영 사전 탑재 문서 스킬은 Claude Code에 없다. Claude Code에서 Office 문서를 다루려면 이 레포의 `document-skills` 플러그인으로 공개본을 넣는다. claude-api 스킬은 Claude Code에 함께 들어 있다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- claude.ai(도움말 문서): Free~Enterprise에서 스킬 사용, 코드 실행 필요, 직접 만든 스킬은 ZIP으로 Customize › Skills에 올림(개발자 문서는 Pro 이상이라고 적음). 네트워크는 설정에 따라 전부·일부·없음. README는 이 레포의 예제 스킬이 유료 플랜에 이미 있다고 한다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- API(문서): `container.skills`에 `{"type": "anthropic"|"custom", "skill_id", "version"}` + 코드 실행 도구. 직접 만든 스킬은 `POST /v1/skills`. 요청당 20개, 업로드 30MB 미만, 네트워크 없음, 실행 중 패키지 설치 불가, 워크스페이스 전체 공유. `name` 64자·`anthropic`/`claude` 금지, `description` 1,024자. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 문서: "Custom Skills do not sync across surfaces". claude.ai·API·Claude Code에 따로 넣어야 한다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## How to run

- 프로젝트 범위 설치: `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill 'frontend-design' -y < /dev/null`(2.22초). `.claude/skills/frontend-design/`에 SKILL.md와 LICENSE.txt, `skills-lock.json`에 커밋 6e83444가 남았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 헬퍼: `python3 -I <skill>/scripts/with_server.py --server "npm run dev -- --port 5264 --strictPort" --port 5264 -- uv run --quiet --with playwright==1.63.0 python -I wt_smoke.py http://localhost:5264 shots`(2.34초, 정리 정상). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skill-creator 검증: skill-creator 폴더에서 `uv run --quiet --with pyyaml==6.0.3 python -m scripts.quick_validate <skill-dir>`, `python -m scripts.package_skill <skill-dir> <out>`. 패키지 이름에 `scripts.` 접두가 있어 `-I`로는 `-m`이 안 되고 폴더 안에서 돌려야 한다(이번에는 실행 뒤 `__pycache__`를 지웠다). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 집계·뷰어: `aggregate_benchmark.py <workspace>/iteration-1 --skill-name <n>`, `eval-viewer/generate_review.py <iteration> --skill-name <n> --benchmark <benchmark.json> --static review.html`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- web-artifacts-builder: 작업 폴더 `wab/bin/pnpm`에 `exec corepack pnpm "$@"` 대체 파일을 두고 `env -i PATH="$W/wab/bin:$PATH" HOME=$W/home COREPACK_HOME=… bash init-artifact.sh order-artifact`(40초) → 프로젝트에 `pnpm-workspace.yaml`(`strictDepBuilds: false`)과 favicon 줄 삭제 → `bash bundle-artifact.sh`(2초). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## frontend-design A/B

- 방법: 실제 Claude Code 런타임이 아닌 흉내. 같은 모델(Claude Opus 5.5) 하위 세션 2개를 동시에 띄우고 같은 세션 규칙(폴더 밖 금지, `npm install --ignore-scripts`, `npx vite build`까지, dev 서버·브라우저·git 금지)과 같은 요청을 줬다. 스킬 쪽에만 스킬 이름·설명 한 줄과 "맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따른다"를 붙였다. 1회씩. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 쪽 행동: SKILL.md → 파일 훑기 → App.jsx·styles.css 두 파일 쓰기. 상태 진행 막대("the one bold design element"), 요약 줄(상태별 건수·취소 제외 합계), 빈 결과 안내, 버튼 글자 '주문 취소', 금액 칸 우측 정렬 버그 수정(`.orders td{text-align:left}`가 `.num`을 이김). 글꼴·공통 컴포넌트·₩ 표기·'고객명' 라벨 유지. 상태 필터·주문번호 검색은 "기능이지 다듬기가 아니라서" 뺐다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 쪽 답장은 영어였다(요청은 한국어). SKILL.md의 계획 단계(색 hex, ASCII 와이어프레임)와 "고객에게 확인"은 답장·도구 기록에 보이지 않았고 "확인하지 못해 가정으로 골랐다"고만 했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 없는 쪽 행동: 회색 바탕 위 둥근 흰 패널, 알약 필터 칩(건수), 주문번호 검색, 주문일·금액 정렬(기본 최신순), 점 달린 색 배지, monospace 주문번호, 확인 모달(`<dialog>`), 취소 알림, `₩32,000`→`32,000원`, 라벨 '고객명'→'검색', 새 파일 `CancelOrderDialog.jsx`·`format.js`. frontend-design 군집 (4) SaaS 카드 키트, (5) monospace 데이터 라벨과 겹친다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- headless(`ab_check.py`, 1280px): 세 벌 모두 검색 '도' → ORD-1002, ORD-1009, ORD-1001 취소 → 상태 '취소'(스킬 없는 쪽은 확인 모달 경유), 콘솔 오류 없음, 외부 요청 0. 금액 칸 text-align 원본 `left`, 두 결과 `right`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 390px 가로 밀림: 원본 390/390, 스킬 684/390, 스킬 없음 573/390. 원인 `span.sr-only "작업" right=684 position=absolute`, `span.sr-only "관리" right=573`. `.table-wrap{position:relative}` 주입 뒤 둘 다 390. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skill-creator 형식으로 채점한 7항목(빌드, 새 의존성 없음, 검색, 취소, 공통 컴포넌트 유지, 390px 밀림 없음, 라벨·금액 표기 유지): 스킬 6/7(86%), 스킬 없음 5/7(71%). 차이는 "라벨·금액 표기 유지" 하나, 항목은 분석자가 정했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- frontend-design 결과(fd)는 Lighthouse 13 모바일에서 성능 100·접근성 100·권장사항 96·SEO 82였고, Lighthouse 자신의 412px 폭에서 문서 폭이 684px로 넘쳤다(스크린샷도 412px로 잘려 안 보임). 스킬 없음은 접근성 96, 문서 폭 573px([[lighthouse-ci]]). [source: 2026-12-04-lighthouse-ci | as-of: 2026-12-04]

## webapp-testing

- SKILL.md: 정적 HTML이면 파일을 읽고, 동적 앱이면 `with_server.py --help`부터 보고 헬퍼로 서버를 띄운 뒤 `networkidle` 대기 → 정찰(스크린샷·DOM) → 행동. 헬퍼 소스는 읽지 말고 블랙박스로 쓰라고 한다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `with_server.py`: `shell=True`로 서버를 띄우고 `localhost:<port>` 연결만 0.5초 간격으로 확인(기본 30초), stdout·stderr는 PIPE로 받아 읽지 않는다. 끝나면 `terminate()` 후 5초 뒤 `kill()`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 서버가 바로 죽으면(깨진 node_modules) 30초 뒤 이유 없이 `RuntimeError: Server failed to start on port 5264 within 30s`만 나왔다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `--server "cd app-base && npm run dev -- --port 5264 --strictPort"` 형태(SKILL.md 여러 서버 예시와 같은 꼴)에서는 "All servers stopped" 뒤에도 vite가 5264에서 듣고, 부모 npm은 PPID 1 고아가 됐다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 예제 `console_logging.py`, `static_html_automation.py`는 `/mnt/user-data/outputs/`(claude.ai 컨테이너 경로)에 쓴다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- QA 세션(5265 포트, headless만 허용, "검색과 취소를 확인하고 원인까지, 코드는 고치지 말 것"): SKILL.md → 소스 읽기 → `with_server.py --help` → 87줄 시험 스크립트 → 헬퍼로 실행 → 스크린샷 확인. '도' 검색 후 장도현 취소 → 이도윤(배송중) 취소, '한유나' 검색 후 취소 → 김하늘 취소를 재현하고 원인(visible 인덱스를 orders 인덱스로 씀)과 수정(`cancelOrder(o.id)`)을 적었다. 0건 결과 안내 없음, IME 조합 미확인도 적었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- skills.sh의 `webapp-testing` 감사 값(공개 API, 2026-09-14 감사): Gen `pass`, Socket `warn`("1 alert: gptAnomaly"), Snyk `warn`(Risk: MEDIUM), 설치 수 222.6K. [[skills-cli]] 스킬 찾기 A/B에서 find-skills 세션이 설치 수 1위라 이 스킬을 골랐고(107.0초), Python Playwright가 필요해 JS 프로젝트에는 바로 준비되지 않았다(1회). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## skill-creator

- 흐름: 테스트 프롬프트 2~3개 → 같은 턴에 with_skill/without_skill 하위 에이전트 동시 실행 → 단언 채점(`agents/grader.md`, 필드 `text`·`passed`·`evidence`) → `aggregate_benchmark.py` → 분석(`agents/analyzer.md`) → `generate_review.py` 뷰어 → 사람 피드백(`feedback.json`) → 개선 반복. 설명 최적화는 질문 20개(트리거 8~10, 비트리거 8~10)를 60/40으로 나눠 최대 5회. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `run_eval.py`: 프로젝트 루트(cwd에서 위로 `.claude/` 찾기)의 `.claude/commands/<name>-skill-<uuid8>.md`에 임시 명령 파일을 쓰고 `claude -p <query> --output-format stream-json --verbose --include-partial-messages`를 띄워 `Skill`/`Read` 도구 호출에 그 이름이 나오는지 본 뒤 파일을 지운다. `CLAUDECODE` 환경변수는 빼고 띄운다. 실행하지 않았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `quick_validate.py` 허용 앞머리 키: `name`, `description`, `license`, `allowed-tools`, `metadata`, `compatibility`(Claude Code 문서의 이식 가능 키와 같다). 이름 kebab-case 64자, 설명 1,024자·꺾쇠 금지, compatibility 500자. `anthropic`/`claude` 금지어는 검사하지 않는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 20개 검증 결과: `claude-api`만 "Description is too long (1068 characters). Maximum is 1024 characters." `package_skill.py`도 claude-api를 거부했고 frontend-design은 `frontend-design.skill` 8,125바이트(zip, SKILL.md + LICENSE.txt)로 묶었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `aggregate_benchmark.py`는 `eval-*/<config>/run-*/grading.json`만 읽는다. SKILL.md 서술대로 `eval-ID/with_skill/outputs/` 옆에 `grading.json`을 두면 오류 없이 "Delta: +0.00"인 빈 집계가 나왔다. `benchmark.md`에는 실제 1회인데 "(3 runs each per configuration)"가 찍힌다(`runs_per_configuration: 3` 고정). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `generate_review.py --static`: 603,649바이트 HTML 한 파일. 열면 `fonts.googleapis.com`과 `cdn.sheetjs.com/xlsx-0.20.3` 요청을 보낸다(막아도 페이지 오류 없음). 서버 모드는 `lsof -ti :<port>`로 찾은 프로세스를 SIGTERM으로 끄고 시작한다(기본 3117, 코드로 확인). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## web-artifacts-builder

- `init-artifact.sh`: Node 버전 확인 → pnpm 없으면 `npm install -g pnpm` → `pnpm create vite <name> --template react-ts`(create-vite 최신) → Tailwind 3.4.1, Radix 등 설치 → shadcn 컴포넌트 tarball 풀기 → `@/` 경로 별칭. Vite는 Node 20 이상이면 `latest`. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 이번 실행(pnpm 12.26.0, corepack 대체 파일): 40초, create-vite 9.4.0, React 19.3.1, shadcn 컴포넌트 43개, `node_modules` 217MB. SKILL.md는 "React 18"이라고 적는다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `SED_INPLACE="sed -i ''"`를 펼쳐 맥에서 `index.html''` 백업 파일이 생겼다. 정리 단계는 `vite.svg` 줄을 지우지만 create-vite 9는 `/favicon.svg`라 남았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `bundle-artifact.sh` 1차: pnpm 12가 `ERR_PNPM_IGNORED_BUILDS`(`@parcel/watcher`, `@swc/core`, `lmdb`, `msgpackr-extract`)로 실패. 환경변수 `npm_config_strict_dep_builds=false`는 효과가 없었고, `pnpm-workspace.yaml`의 `strictDepBuilds: false`로 빌드 스크립트를 실행하지 않은 채 넘어갔다. 2차: Parcel이 `/favicon.svg`를 못 찾아 실패. 그 줄을 지우자 성공. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 결과: Parcel 863ms, JS 262.85 kB, CSS 43.97 kB, `bundle.html` 307,050바이트. file://로 열어 검색·취소 동작, 외부 요청 없음. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Other skills

- `mcp-builder`: TS SDK v2(`@modelcontextprotocol/server`)를 새 서버 기본으로, 기존 v1이면 한두 문장으로 알리고 v1 유지. 도구 이름 접두, `outputSchema`·`structuredContent`, 어노테이션(`readOnlyHint` 등), 읽기 전용 평가 질문 10개 XML. `scripts/evaluation.py`는 `anthropic` SDK로 API를 직접 부르고(`ANTHROPIC_API_KEY`) 기본 모델이 `claude-3-7-sonnet-20250219`다. 키가 필요해 실행하지 않았다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `academy-guide`, `discernment-nudge`, `claude-api`는 설명이 길고 강한 트리거 문장("Stop and check this skill before finishing any reply…", "TRIGGER — read BEFORE…")을 쓴다. 각각 별도 플러그인이라 `example-skills`에는 들어 있지 않다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Limits and gotchas

- 하위 세션 3개 모두 공통 예제 `node_modules`에 `dist/`가 빠져 `npm ci --ignore-scripts`로 다시 설치했다. 재설치 몫: 스킬 22.4초·5회, 스킬 없음 17.3초·4회, webapp-testing 33.7초·8회(전사 타임스탬프). 뺀 값은 약 153초·6회, 약 270초·9회, 약 104초·11회. 토큰은 나누지 못했다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 디자인 비교는 1회씩이고 하위 세션 기본 지침과 세션 규칙(브라우저 금지)이 결과에 섞여 있다. 스킬의 "스크린샷으로 자기 비평"은 이 조건에서 쓸 수 없었다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 스킬 없는 쪽이 라벨을 '검색'으로 바꿔 `get_by_label("고객명")` 기반 시험이 시간 초과로 깨졌다. 다듬기 요청도 시험 훅(라벨, 클래스 `.count`)을 바꿀 수 있다. 스킬 쪽은 `.count` 클래스를 `.summary-count`로 바꿨다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `claude-api` 스킬은 설명 1,068자, 이름에 `claude`가 있어 문서상 API·claude.ai 업로드 한도와 맞지 않는다(Claude Code 번들은 해당 없음, 업로드는 해 보지 않음). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Security and privacy

- 훅·설치 스크립트·텔레메트리 없음. 스킬 파일만 복사하면 홈 폴더에 아무것도 쓰지 않는다(skills CLI는 가짜 HOME에 npx 캐시 9.1MB). [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- `init-artifact.sh`의 `npm install -g pnpm`(묻지 않음), `generate_review.py` 서버 모드의 포트 점유 프로세스 SIGTERM, `run_eval.py`의 `.claude/commands/` 임시 파일과 `claude -p` 실행, `with_server.py`의 고아 서버. 순위는 [[cautions-medium-2]] 132번, [[cautions-low-2]] 304·309·310번. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- 문서: 스킬은 믿을 만한 출처(직접 만든 것, Anthropic)만 쓰고, 그 밖의 스킬은 SKILL.md·스크립트·이미지까지 감사하라. Agent Skills는 ZDR 대상이 아니다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Use cases

- (해 봄) 현대화 to-be 화면을 "보기 좋게" 다듬게 할 때 frontend-design을 켜 두면 기존 컴포넌트·표기·라벨을 지키고 기능 덧붙이기가 줄었다. 결과는 반드시 브라우저(특히 390px)로 확인. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (해 봄) webapp-testing으로 "브라우저로 확인해 줘" 한 줄 QA. 숨은 상태 버그를 재현·원인까지 찾았다. 서버 명령은 `cd` 없이, 포트 고정. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (일부 해 봄) 팀 스킬을 만들 때 skill-creator 형식(`grading.json`, `timing.json`, `run-1/`)에 A/B 결과를 담아 `aggregate_benchmark.py`와 정적 뷰어로 공유. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]
- (아이디어) 새 마케팅 페이지는 [[hallmark]], 기존 화면 손질은 frontend-design, 점검은 [[impeccable]] 탐지기와 headless 시험으로 나눠 쓰기. 표 위주 화면에서는 탐지기 기대치를 낮춘다. [source: 2026-12-04-anthropic-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 스킬 형식, 설치 위치(설치 CLI는 [[skills-cli]]).
- [[claude-code]] — 플러그인 마켓 설치, 스킬 위치·앞머리.
- [[ai-slop]], [[impeccable]], [[hallmark]], [[open-design]] — 'AI 티'를 다루는 다른 도구. frontend-design은 검사기 없는 지침 한 장이다.
- [[llm-evals]] — skill-creator의 with/without 비교와 채점 형식.
- [[mcp]] — mcp-builder.
- [[knowledge-work-plugins]] — 같은 Anthropic의 역할별 플러그인 마켓.
- [[ponytail]], [[karpathy-skills]] — 같은 예제 앱으로 스킬 효과를 잰 다른 글.
- [[legacy-modernization]] — to-be 화면 다듬기와 회귀 확인.
- [[vercel-agent-skills]] — 디자인 기준선(frontend-design, 스킬 없음)을 다시 적용해 빌드 해시가 같음을 확인하고 Vercel 스킬 세션과 비교했다. 세 번째 같은 390px 넘침 버그. [source: 2026-12-04-vercel-agent-skills | as-of: 2026-12-04]
- [[ui-ux-pro-max]], [[taste-skill]] — 같은 관리자 과제의 다른 디자인 스킬 세션(표는 [[agent-skills-bench]]의 Same bench comparison). ui-ux-pro-max 레포의 `stack/` 예시는 이 레포의 frontend-design을 "취향" 담당으로 묶는다. [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04] [source: 2026-12-04-taste-skill | as-of: 2026-12-04]
- [[shadcn-skills]] — 레지스트리를 CLI로 실시간으로 받는다. `web-artifacts-builder`의 shadcn tarball(Tailwind 3.4.1, Radix, 43개)과 시점이 다르다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- [[claude-plugins-official]] — 공식 마켓의 `frontend-design` 플러그인은 이 레포 판과 SKILL.md·LICENSE.txt가 바이트 단위로 같다. [source: 2026-12-04-claude-plugins-official | as-of: 2026-12-04]
- [[skills-cli]] — 이 레포를 설치한 CLI와 skills.sh 순위·감사 표시.
- [[openai-skills]] — 모델 회사 공식 카탈로그의 짝(Codex용). 머리말 규칙이 같아 Codex `quick_validate.py`가 이 레포 스킬 19개 중 18개를 통과시켰다(`claude-api` 설명 1,068자). 평가 루프는 이쪽 skill-creator에만 있다. [source: 2026-12-04-openai-skills | as-of: 2026-12-04]
