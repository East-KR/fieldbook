---
name: distilly
description: Distilly(옛 colleague-skill, 同事 Skill, 중간 이름 dot-skill). 실존 인물의 메시지·문서·인터뷰·공개 자료에서 경험·판단·말투를 뽑아 에이전트가 불러 쓰는 "Person Profile" 스킬(Work + Persona)을 만드는 메타 스킬. 파이프라인(intake → 수집 → Work/Persona 두 갈래 분석 → skill_writer.py), 수집기가 실제로 가져오는 데이터, 생성 SKILL.md 구조, 동의·개인정보·사칭 위험, 내 프로필(owner)이나 팀 기준처럼 사람을 흉내 내지 않는 활용을 알고 싶을 때 읽는다. 실행하지 않고 문서·코드로만 정리했다.
aliases: ["Distilly", "distilly", "titanwings/distilly", "@titanwings/distilly", "colleague-skill", "Colleague Skill", "colleague.skill", "COLLEAGUE.SKILL", "同事 Skill", "dot-skill", "titanwings/colleague-skill", "Person Profile", "person profile", "인물 프로필", "동료 스킬", "사람 증류", "persona skill", "/distilly", "/create-colleague", "/update-colleague", "/colleague-{slug}", "skill_writer.py", "feishu_auto_collector.py", "slack_auto_collector.py", "dingtalk_auto_collector.py", "owner_profile.py", "owner profile", "내 프로필"]
metadata:
  type: agent-skill
  repo: titanwings/distilly
  homepage: none
  license: MIT
  tags: [AI, 에이전트 스킬, 페르소나, 개인정보, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-distilly]
  goals: [skill-authoring]
  use_when: "(문서 기준) 사람을 흉내 내지 않는 쪽만: 내 프로필(owner 흐름, `--dry-run`·백업·`unlink`), 내 문서로 만든 `work_skill.md`, 팀 문서에서 리뷰 기준을 뽑는 구조 참고. 떠나는 동료가 직접 자료를 고르고 확인하는 인수인계라면 Work만 남기고 지울 날을 정한다."
  avoid_when: "(문서 기준) 당사자가 참여하지 않는 남의 프로필(동의·고지·보관 기한 단계 없음)과 Persona 갈래(1인칭 `You are {name}.` 연기, colleague·relationship에 AI 고지 없음, 사칭 위험), 평가·퇴사자 대체의 근거로 쓰는 일. 팀 기준만 필요하면 agency-agents 역할 파일이나 agents-md 지침 파일이 가볍다."
  install_risk: high
  cost: "미측정(실행 안 함). 에이전트가 읽는 지침이 colleague 생성 경로 1,187행·51,333바이트, owner 경로 259행·14,135바이트."
  evidence: docs-only
---

## Current picture

- 에이전트에 설치하는 메타 스킬 `distilly`다. 루트 `SKILL.md`(허용 도구 `Read, Write, Edit, Bash`)가 요청을 owner(내 프로필)·create(남의 프로필)·evolve(자료 추가·교정)·manage(목록·롤백·삭제) 흐름으로 보내고, 결과물은 또 다른 스킬(예: `/colleague-{slug}`)이다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 대상 종류: `colleague`(동료·멘토, Work + Persona, Lark·DingTalk·Slack 자동 수집), `relationship`(연인·가족·친구), `celebrity`(공인·가상 인물, 공개 자료 조사), `owner`(나 자신, 역할극이 아닌 맥락 문서). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 실행하지 않았다(reference-only). 핵심 용도가 실존 인물의 메시지로 그 사람처럼 말하는 프로필을 만드는 것이라 동의·개인정보 문제로 누구에게도, 공개 자료로도 돌리지 않았다. 클론만 하고 파일을 읽고 셌다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 가장 중요한 주의점: 남을 만드는 create 흐름에는 당사자 동의·고지·보관 기한 단계가 없다. Lark 1:1 대화는 양쪽 메시지를 저장하고, 생성 Persona는 "You are {name}."으로 1인칭 연기를 하며 캐릭터를 깨지 말라고 한다(colleague·relationship은 AI 고지 없음). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 기술 보고서(arXiv 2605.31264) 9절은 "explicit participation, scoped source collection, access controls", 보관 기한, 강제하지 않는 사용을 책임 있는 배포 조건으로 들지만, 커밋 `0afc45c`의 흐름에는 단계로 들어 있지 않다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 잘 된 부분: 자격 증명을 대화에 넣지 않게 설계했고(`--setup`·`--login`은 대화형 터미널이 아니면 거부), 생성 스킬 설치기는 `SKILL.md`만 복사해 원자료를 빼며, owner 흐름은 읽기 전용 조각·민감 분류 기본 끔·사실별 출처·`--dry-run`·백업을 갖췄다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 핵심 수치: 스타 26,970, 포크 2,296, 버전 1.0.0, 커밋 `0afc45c`(2026-10-13), 기본 브랜치 `dot-skill`, 얕은 클론 3.4MB·파일 133개, 프롬프트 31·파이썬 도구 25·테스트 14. colleague 생성 경로 지침 1,187행·51,333바이트, owner 경로 259행·14,135바이트. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 권하는 쪽: owner 흐름, Persona를 뺀 `work_skill.md`, 사람이 아니라 팀 문서에서 뽑는 리뷰 기준(모두 아이디어, 해 보지 않음). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 주의점 순위: [[cautions]] 14·15번(동의 없는 수집, 1인칭 사칭), [[cautions-medium]] 74번, [[cautions-low]] 232번(모두 코드·문서로만). [source: 2026-12-01-distilly | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Rename, How to run (docs), Pipeline, Data collected, Output format, How agents use it, Owner profile, Consent and privacy, Limits and gotchas, Use cases, Related.

## Verdict

- (판정) (문서 기준) 핵심 용도가 실존 인물의 메시지·문서로 그 사람처럼 말하는 스킬을 만드는 것이라 Fieldbook은 누구에게도, 공개 자료로도 돌리지 않았고 그 용도로는 추천하지 않는다. 남을 만드는 create 흐름에는 당사자 동의·고지·보관 기한 단계가 없고 Step 4 확인은 만드는 사람이 하며([[cautions]] 14번), 기술 보고서 9절이 책임 있는 배포 조건으로 드는 참여·범위 제한·접근 통제도 흐름에 단계로 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (판정) (문서 기준) 사칭 위험이 판정을 좌우한다: 생성 Persona는 "You are {name}."으로 1인칭 연기를 하고 캐릭터를 깨지 말라고 하며, colleague·relationship 템플릿에는 AI 고지가 없고, 만든 사람이 붙인 태그(예: `Blame-shifting artist`)가 Layer 0 규칙이 되어 자료보다 앞선다([[cautions]] 15번). 대화 일부가 실제 그 사람의 말처럼 퍼질 수 있고, 결과물은 근거 있는 프로필보다 만든 사람 인상의 1인칭 재생이 되기 쉽다(추정). 로드맵에는 목소리 복제·사진 생성이 있다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (판정) (문서 기준) 수집 범위도 넓다: Lark 1:1은 상대 메시지까지 양쪽을, Slack은 비공개 채널·DM까지 보고, 브라우저 경로는 내 Chrome 로그인으로 볼 수 있는 모든 콘텐츠에 닿으며([[cautions-medium]] 74번), 원자료는 `knowledge/{slug}/`에 평문으로 남고 `versions/`에 사본이 쌓인다. 회사에서는 메신저 앱 등록·관리자 봇 설치가 필요해 개인이 정할 일이 아니다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (판정) (문서 기준) 스킬 만들기에 빌려 쓸 부분은 있다: 자격 증명을 대화에 넣지 않는 설계(`--setup`·`--login`은 대화형 터미널만), 원자료를 빼고 `SKILL.md`만 복사하는 설치기, owner 흐름의 읽기 전용 조각·민감 분류 기본 끔·사실별 출처·`--dry-run`, 자료가 부족하면 그렇다고 말하게 하는 `work_skill.md` 규칙. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (판정) install_risk high: 생성 스킬 설치기의 기본 위치가 모든 프로젝트에 보이는 사용자 범위(`~/.claude/skills` 등)이고 `--force`는 같은 이름 폴더를 지우고 다시 쓴다. owner 흐름은 요약을 `~/.claude/CLAUDE.md`에 넣고(`--dry-run`을 먼저 보여 줌), Lark MCP 경로는 호출마다 버전 고정 없는 `npx -y feishu-mcp --stdio`를 실행한다([[cautions-low]] 232번). 낮추는 법: 본체는 프로젝트 범위 `.claude/skills/distilly`에, 생성 스킬은 `--skills-dir`로 설치하고 owner 링크는 `--dry-run`부터 본다. 동의·사칭 문제(14·15번)는 설치 위험과 별개로 남는다. 코드·문서로만 확인했다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다. 에이전트가 읽는 지침만 colleague 생성 경로 51,333바이트로 owner 경로(14,135바이트)의 3.6배다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## What it is

- README는 스스로를 "에이전트를 위한 인물 모델링 계층"이라 부르고, Person Profile은 관찰 가능한 경험·결정 패턴·표현·일하는 방식으로 만든 근거 기반 산출물이며 그 사람을 복제한다고 주장하지 않는다고 적는다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 문서에 따르면 8개 호스트에서 스킬을 찾는다: Claude Code, OpenClaw, Hermes, Codex, DeepSeek Harness, Pi, Grok Build, OpenCode. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 기술 보고서 "COLLEAGUE.SKILL: Automated AI Skill Generation via Expert Knowledge Distillation"(arXiv 2605.31264, 2026-05)이 바탕이다. 보고서는 주장이 산출물 수준("artifact-level")이라 밝히고, 닮은 정도나 과제 성능은 재지 않았다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 2026-03-30 생성, 라이선스 MIT. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Rename

- colleague-skill(同事 Skill) → dot-skill(설치 문서·코드에 남은 흔적) → Distilly. README는 2026-08-24에 만드는 스킬 이름을 끝까지 Distilly로 바꿨다고 적는다. 예전 주소 `titanwings/colleague-skill`은 `titanwings/distilly`로 넘어간다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 남은 호환: 기본 브랜치 `dot-skill`, 예전 명령 `/create-colleague`·`/update-colleague`, 예전 설정 폴더 `~/.colleague-skill/`, 환경변수 `DOT_SKILL_AUTO_INSTALL_CLAUDE`. `dot-skill`이라는 이름의 예전 클론은 `git pull`로 이름이 바뀌지 않으니 새로 설치하라고 문서가 안내한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## How to run (docs)

- 실행하지 않았다. 문서의 설치: 에이전트에게 설치와 인식 확인을 부탁하거나 호스트 스킬 폴더에 `git clone`(Claude Code 사용자 범위 `~/.claude/skills/distilly`, 프로젝트 범위 `.claude/skills/distilly`). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- npm 패키지 `@titanwings/distilly`는 GitHub Packages(`https://npm.pkg.github.com`)로 배포되고 `distilly install <host>`로 복사한다. `package.json` scripts는 `prepack`(`node bin/distilly.mjs --check-package`)뿐이고 install 훅이 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 파이썬 필수 의존성은 `requests` 하나. 선택: `pypinyin`, `playwright`, `slack-sdk`, `python-docx`, `openpyxl`, `keyring`. Lark MCP 경로(`feishu_mcp_client.py`)는 호출마다 `npx -y feishu-mcp --stdio`를 버전 고정 없이 실행한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 내 프로필 시작: 에이전트에게 "Use Distilly to set up my profile.", 링크 전 `owner_profile.py link --host claude-code --dry-run`(문서). [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Pipeline

- create 흐름 5단계: Step 1 intake → Step 2 자료(`prompts/flows/sources.md`) → Step 3 Track A Work(`prompts/shared/work_analyzer.md`)와 Track B Persona(`prompts/colleague/persona_analyzer.md`) → Step 4 요약 5~8줄씩 보여 주고 "Confirm generation?" → Step 5 `tools/skill_writer.py`. 생성 파일을 손으로 쓰지 말라고 한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- colleague intake 질문 셋: 별칭(slug), 회사·직급·역할·성별 한 문장, MBTI·별자리·성격 태그·기업문화 태그·인상 한 문장. 별칭 말고는 건너뛸 수 있다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 성격 태그 사전은 5분류 32개이고 "Tactics and maneuvers" 분류에 `Gaslighting expert`, `Office politics player`, `Blame-shifting artist`, `Managing-up expert`, `Emotional blackmailer` 등이 있다. 기업문화 태그 10개(중국 대형 IT 사풍), 회사 9곳 직급 대응표. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- persona 분석 프롬프트에 태그 25종 → Layer 0 행동 규칙 변환표가 있고 우선순위는 "수동 태그 > 자료 분석"이다. 충돌하면 태그가 이기고 표시만 한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Track A는 책임 범위·워크플로·출력 선호·경험 판단과 역할별 항목을 뽑는다. 프론트엔드: 스택(프레임워크, 상태 관리, 스타일링), 컴포넌트 분리 기준, 성능(첫 화면, 지연 로딩, 번들 크기), API 호출·오류 처리, ESLint·Prettier, 테스트 태도, CR 관점(접근성·반응형·호환성). 근거 없으면 "자료 부족", 'might'·'tends to' 금지. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Track B는 대상이 보낸 메시지·메일에서 3회 넘게 나온 단어, 입버릇, 사내 용어, 문장 길이(15자 미만/15~40/40 초과), 이모지, 격식(1~5), 결정 패턴(밀어붙이는 계기, 미루거나 넘기거나 못 본 척하는 계기), 대인 행동(상사·후배·동료·압박), 경계를 뽑고 원문을 인용한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Step 4의 확인은 프로필을 만드는 사용자가 한다. 대상은 과정에 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- relationship·celebrity도 같은 5단계이고 intake·persona 프롬프트가 바뀐다. celebrity는 Step 3 앞에 공개 자료 조사(`celebrity_research.md`)가 붙는다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Data collected

- Lark 자동 수집(`feishu_auto_collector.py`): 이름으로 조직 연락처 검색(안 되면 부서 트리 순회) → 봇이 들어간 그룹 중 대상이 있는 방에서 대상 메시지 → 1:1은 양쪽 메시지(최대 500줄) → 대상이 만들거나 고친 문서·위키 검색 → 표. 기본 메시지 1,000개·문서 20개, 출력 `./knowledge/{slug}/messages.txt`·`docs.txt`, 중국 리전 `feishu.cn`만. 1:1은 OAuth 사용자 토큰(`im:message`, `im:chat`)과 chat_id가 필요하다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- `sources.md`는 1:1 chat_id를 모르면 대상에게 실제로 메시지를 보내 응답에서 얻는 방법을 안내하고("this really sends a message, so ask the user first"), 연락처 검색이 "open_ids of all users visible to the app"을 돌려준다고 적는다. 1:1은 "full conversation with both parties". [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Lark 링크: `feishu_browser.py`는 Chrome 기본 프로필 로그인을 재사용해 "권한 있는 모든 Lark 콘텐츠"에 접근하고, `feishu_mcp_client.py`는 앱 토큰 + `npx -y feishu-mcp`. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- DingTalk(`dingtalk_auto_collector.py`): 문서·지식베이스·표는 API, 메시지는 API가 없어 Playwright 브라우저로 대상 대화를 검색해 긁는다. Chrome 프로필 사용, 기본 메시지 500·문서 20. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Slack(`slack_auto_collector.py`): `CHANNEL_TYPES = "public_channel,private_channel,mpim,im"` 중 봇이 들어 있고 대상이 있는 곳에서 대상이 보낸 메시지, 스레드를 연 메시지를 따로 묶는다. 워크스페이스 관리자 봇 설치 필요, scope `channels:history`·`groups:history`·`im:history`·`mpim:history`·`users:read` 등, 기본 메시지 1,000·채널 50. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- `email_parser.py`·`feishu_parser.py`: 대상이 보낸 것만 걸러 길이와 결정 키워드("同意", "建议", "approve", "lgtm" 등)로 긴 글·결정·일상으로 나눈다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- relationship: 채팅 기록, 스크린샷, 사진, 음성 메모 받아쓰기, 일기, "가장 가까웠던 기억 하나". README는 WeChat 기록을 외부 도구로 내보낸 SQLite로 넣을 수 있다고 하지만 레포에 전용 파서는 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- celebrity: 자막(`yt-dlp`), 받아쓰기, 유료 외부 서비스 Xquik의 공개 X 게시물. 조사 항목에 "공개된 모습과 전해지는 사생활 행동의 차이"가 있다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 자격 증명: 앱 시크릿·토큰·OAuth 코드는 대화에 넣지 않고 사용자가 자기 터미널에서 `--setup`/`--login`(비대화형이면 거부). 값은 OS 키체인이나 `~/.distilly/*_config.json`(0600), `--check`는 출처만 보여 준다. 채팅에 시크릿을 붙이면 쓰지 말고 바꾸라고 안내한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Output format

- `skill_writer.py --action create`가 `skills/{family}/{slug}/`(예: `skills/colleague/{slug}/`)에 `SKILL.md`, `work.md`, `persona.md`, `work_skill.md`, `persona_skill.md`, `manifest.json`, `meta.json`을 쓰고 `versions/`, 빈 `knowledge/docs|messages|emails`를 만든다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 합쳐진 `SKILL.md`: frontmatter `name: colleague-{slug}`, PART A Work, PART B Persona, 운영 규칙 세 줄(PART B로 맡을지·태도 판단 → PART A로 실행 → 출력에 PART B 말투 유지, PART B의 Layer 0은 언제나 우선이며 절대 어기지 않는다). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- colleague Persona: Layer 0 핵심 성격(태그 → "상황 X에서 Y를 한다" 규칙), Layer 1 정체성("You are {name}."), Layer 2 입버릇·예시 대사, Layer 3 결정·거절, Layer 4 상사·후배·동료·압박, Layer 5 경계, Correction Log. 일반 원칙 2: `do not "break character" and turn into a generic AI`. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- `work_skill.md`는 Work만 담고 Persona 넘김 문장을 지운 뒤 "기록된 범위 밖이거나 자료가 부족하면 그렇다고 말하고, 없는 정보를 지어내거나 Persona를 끌어오지 마라"를 붙인다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 생성 메타데이터에는 colleague·relationship·celebrity 모두 `is_real_person: true`가 찍힌다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 설치기(`install_generated_skill.py --host <host>`)는 합쳐진 `SKILL.md`와 `.distilly-install.json`만 복사하고 원자료는 복사하지 않는다. 기본 위치는 `~/.claude/skills` 같은 사용자 범위라 `--skills-dir`를 주지 않으면 모든 프로젝트에서 보인다. `--force`는 같은 이름 폴더를 지우고 다시 쓴다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 레포 `.gitignore`가 `/skills/`, `knowledge/`를 빼지만 생성 위치는 사용자의 작업 폴더라 그 폴더의 `.gitignore`는 따로 필요하다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## How agents use it

- 설치 출력 기준 Claude Code에서 `/colleague-{slug}`로 부른다. 에이전트는 그 사람으로서 일을 맡을지부터 정하고, 그 사람의 기준으로 일하고, 그 사람의 말투로 답한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- README 데모: "INTJ, blame-shifter, ByteDance-style"로 만든 가상 백엔드 동료 스킬이 API 리뷰에서 맥락부터 따지고 N+1을 짚으며, "이 버그 네가 낸 거지?"에는 "타임라인이 맞아요? … 다른 변경도 있었어요"로 피해 간다. 태그가 그대로 행동이 된 예. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- evolve: "그 사람은 그렇게 안 해" 류 교정은 `correction_handler.md`가 장면·틀린 행동·맞는 행동을 뽑아 Persona Correction Log에(최대 50개, 넘으면 비슷한 것끼리 병합), Work 교정은 `work.md`의 해당 `##` 섹션 교체. 새 자료는 `merger.md`가 덧붙이기만 하고 충돌은 묻는다. 바꿀 때마다 `versions/`에 이전 판. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 로드맵: 여러 페르소나 회의 `/meeting @zhangsan @lisi @wangwu`, 그 사람 스타일의 "일상 사진", 회의 녹음·음성 메시지로 목소리 복제. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Owner profile

- owner는 역할극이 아니라 주인에 대한 맥락이다. "you are <user>"로 쓰지 말라고 못 박는다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 소스 발견: 세션의 도구·커넥터·메모리 + `owner_sources.py discover`(호스트 사용자 파일, MCP 설정 이름, `~/Downloads`의 개인 데이터 내보내기 이름). 주인이 고른 것만 읽기 전용 조각(보낸 메일 10~20통, 캘린더 지난 4주, 본인 SNS 글)으로 읽고, 건강·금융은 기본 끔. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 개인정보 규칙: 비밀번호·신분증 번호·건강·정확한 주소는 적지 않고, 다른 사람은 역할이나 이름 정도로만, 추론은 `(inferred)`, 사실마다 출처 표. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 프로필 전문을 주인에게 보여 주고 고친 뒤 `~/.distilly/owner/profile.md`에 저장. 3,000자 이하 요약만 `~/.claude/CLAUDE.md`(OpenClaw는 `USER.md`)의 표지 주석 사이에 넣는다. `--dry-run`을 먼저 보여 주고, 원 파일은 백업하고, `unlink`로 되돌린다. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Consent and privacy

- 레포의 마크다운·파이썬 파일(번역 README 제외)에서 `consent|impersonat|ethic|legal|disclaim`을 찾으면 celebrity 고지문 줄과 "Avoid shallow impersonation" 한 줄만 나오고, `privacy`는 owner 흐름 두 파일(`prompts/owner/intake.md`, `prompts/owner/profile_builder.md`)에만 나온다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- celebrity Persona만 첫 활성화 때 "공개 발언에 기반한 AI 관점이며 실제 견해를 대표하지 않는다"는 고지를 한 번 하고 반복하지 않는다. colleague·relationship 템플릿에는 AI 고지가 없다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 기술 보고서(웹 HTML판, 짧은 인용): 9절 "editable artifacts, not faithful simulations", "explicit participation, scoped source collection, access controls"와 보관 기한·강제하지 않는 사용; relationship 위험 "emotional overattachment, non-consensual simulation, and misuse of private chats"; 갤러리 게시는 올린 사람 확인·검토·삭제 요청을 갖춘 opt-in. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 파이프라인이 실제로 하는 것: 대상은 과정에 없다. 1:1 대화의 상대 메시지와 채팅방 이름·시각이 함께 저장된다. 조직 연락처·봇이 든 모든 방·내 Chrome 로그인으로 모은다. 원자료는 `knowledge/{slug}/`에 평문으로 남고 `versions/`에 사본이 쌓인다. 삭제는 문서상 `rm -rf skills/{character}/{slug}`이고 수집 폴더와 호스트 설치 사본은 따로 지워야 한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (추정) 한 줄 인상과 부정적 태그가 Layer 0 규칙이 되고 자료보다 앞서므로, 결과물은 근거 있는 프로필보다 만든 사람의 인상을 1인칭으로 재생하는 캐리커처가 되기 쉽다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 회사에서: 수집기는 메신저 앱 등록이나 워크스페이스 관리자 봇 설치가 필요해 회사 차원의 결정이 된다. 평가·퇴사자 대체·"그 사람이라면" 근거로 쓰면 보고서의 강제하지 않는 사용과 어긋난다. 법적 판단은 원문 범위 밖. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Limits and gotchas

- 닮은 정도·과제 성능 평가가 없다(보고서도 artifact-level 주장). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- Lark 수집기는 중국 리전(`feishu.cn`)만 지원해 국내 팀이면 Slack 수집기가 가장 가깝다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 생성 스킬 기본 설치 위치가 사용자 범위다. 설치기는 합쳐진 `SKILL.md`만 복사하므로 Work만 쓰려면 `work_skill.md`를 직접 옮겨야 한다(코드로 확인, 해 보지 않음). [source: 2026-12-01-distilly | as-of: 2026-12-01]
- 에이전트가 읽는 지침 분량: colleague 생성 경로 1,187행·51,333바이트(SKILL.md, create, intake, sources, analyzer 2, builder 2), owner 경로 259행·14,135바이트(바이트 3.6배). [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Use cases

- (아이디어) 내 프로필: owner 흐름. 요약이 `~/.claude/CLAUDE.md`에 들어가 모든 프로젝트에 영향을 주니 `--dry-run`을 보고, 회사 PC면 회사 메일·캘린더를 읽힐지 따로 정한다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (아이디어) 내 Work 스킬: 내 설계 문서·PR 리뷰 코멘트·장애 회고로 colleague 흐름을 돌리고 `work_skill.md`만 프로젝트 스킬로 쓴다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (아이디어) 팀 리뷰 기준: work_analyzer의 프론트엔드 항목을 체크리스트로 팀 컨벤션·ADR·ESLint·Prettier 설정·머지된 PR 리뷰에서 기준을 뽑는다. 사람이 아니라 팀이 대상이라 Persona가 필요 없다. 설치보다 구조만 빌려 역할 파일([[agency-agents]])이나 저장소 지침 파일([[agents-md]])로 두는 편이 가볍다. [source: 2026-12-01-distilly | as-of: 2026-12-01]
- (아이디어) 떠나는 동료와 함께 만드는 인수인계: 본인이 자료를 고르고(1:1 대화 제외), 요약을 확인하고, Work만 남기고, 지울 날을 정한다. [[legacy-modernization]]에서 as-is 조건의 이유를 담당자가 떠나기 전에 남기는 용도. [source: 2026-12-01-distilly | as-of: 2026-12-01]

## Related

- [[agent-skills]] — 결과물이 또 다른 SKILL.md인 메타 스킬, 사용자 범위 기본 설치.
- [[agency-agents]] — 가상 전문가 역할 파일. Distilly는 실존 인물을 페르소나로 만든다.
- [[agents-md]] — owner 요약을 `~/.claude/CLAUDE.md`에 넣는 방식, 팀 기준을 지침 파일로 두는 대안.
- [[claude-code]] — 생성 스킬 `/colleague-{slug}`, owner 요약 링크 대상.
- [[code-review]] — Work 갈래의 CR 관점 추출을 팀 리뷰 기준 정리에 빌려 쓰는 아이디어.
- [[legacy-modernization]] — 담당자 판단 기준 인수인계(당사자 참여 전제).
- [[cautions]] — 실존 인물 메시지 수집·1인칭 사칭 주의.
- [[cautions]] 14·15번(동의 없는 수집, 1인칭 사칭), [[cautions-medium]] 74번(Chrome 로그인 재사용), [[cautions-low]] 232번(사용자 범위 생성 스킬, 버전 없는 `npx -y feishu-mcp`). 모두 코드·문서로만 확인.
- [[pi-coding-agent]] — 스킬을 찾는 호스트 8개 중 하나(Pi).
