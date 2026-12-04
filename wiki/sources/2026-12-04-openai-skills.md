---
name: 2026-12-04-openai-skills
description: "원문 글: OpenAI 스킬, 바꾼 건 위협 모델 하나. OpenAI가 Codex용 공식 스킬 44개를 모아 둔 카탈로그예요. 2026년 6월에 deprecated로 바뀌었고 지금은 openai/plugins가 그 자리를 이어받았어요."
metadata:
  type: "article"
  title: "OpenAI 스킬, 바꾼 건 위협 모델 하나"
  date: "2026-12-04"
  repo: "openai/skills"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "보안 감사", "플러그인"]
  reading_minutes: 33
  byline: "github.com/openai/skills 읽는 데 33분 main 49f948f (2026-06-24)"
  human_page: "../../site/2026-12-04-openai-skills.html"
---

# OpenAI 스킬, 바꾼 건 위협 모델 하나

OpenAI가 Codex용 공식 스킬 44개를 모아 둔 카탈로그예요. 2026년 6월에 deprecated로 바뀌었고 지금은 openai/plugins가 그 자리를 이어받았어요.

## 요약

OpenAI가 Codex용 공식 스킬 44개를 모아 둔 카탈로그예요. 지금은 deprecated지만 Claude Code에도 그대로 들어가서 스킬 셋을 직접 돌려 봤는데, 결과물을 바꾼 건 `security-threat-model` 하나였어요.

**판정: 조건부로 추천해요** 보안 위협 모델을 문서로 남겨야 하는 팀이라면 `security-threat-model` 하나를 프로젝트 범위로 넣어 볼 만해요. 브라우저 QA와 일반 보안 점검 스킬은 스킬 없는 세션과 같은 걸 찾았고, 새로 고른다면 openai/plugins를 먼저 보는 게 맞아요. 실험은 Codex가 아니라 Claude Code 방식을 흉내 낸 하위 세션으로 각 1회 했어요.

### 스킬이 에이전트에 들어가는 길

1. **카탈로그**: `skills/` 아래 `.system` 5개와 `.curated` 39개
2. **설치**: Codex는 `$skill-installer`, Claude Code는 skills CLI
3. **에이전트가 읽기**: 요청에 맞는 SKILL.md와 참고 문서를 필요할 때 읽어요
4. **결과물**: 스킬이 정한 절차와 형식대로 보고서를 써요

### 왜 은퇴한 레포를 봤나

Fieldbook에서는 Anthropic 예제 스킬 레포를 비롯해 여러 스킬 모음을 같은 예제 앱으로 돌려 봤는데, OpenAI 쪽 공식 카탈로그는 아직 빈자리였어요. Codex도 Claude Code와 같은 SKILL.md 형식, 곧 Agent Skills를 쓰니까 두 가지가 궁금했죠. Codex용으로 만든 스킬을 Claude Code에 넣어도 동작할까요? 넣으면 결과가 실제로 달라질까요?

레포는 2026-06-22부터 deprecated예요. README 맨 위에 "This repository is deprecated."라고 적혀 있고 새 스킬은 openai/plugins를 보라고 안내해요. 그래도 Codex에 기본으로 깔리는 스킬이 어떤 모습인지는 알 수 있어서 FE 개발에 닿는 스킬 위주로 끝까지 봤어요.

- 44 개: 스킬 수(.system 5 + .curated 39)
- 29,317 별: 2026-12-04 기준, 포크 2,086
- 62 / 541 개: 뒤를 이은 openai/plugins의 플러그인 / SKILL.md

### 무엇이 들어 있나

스킬은 숨김 폴더 세 곳에 등급별로 나뉘어 있어요. 골라 까는 39개 가운데 절반쯤은 Figma, Notion, Linear, Sentry, 배포 서비스처럼 외부 서비스에 붙는 스킬이에요.

Anthropic 레포와 가장 다른 점은 44개 모두에 `agents/openai.yaml`이 있다는 거예요. 에이전트가 아니라 Codex 앱이 읽는 설정 파일인데, 화면에 보일 이름과 아이콘, 기본 프롬프트를 담고 17개 스킬은 필요한 MCP 서버까지 적어 둬요. 라이선스는 스킬마다 따로라서 Apache 2.0이 31개, MIT가 5개고 Figma 8개는 오픈소스가 아닌 "Figma Developer Terms"를 따라요.

1. **`.system` 5개**: 최신 Codex에 자동으로 깔려요. `skill-creator`, `skill-installer` 등
2. **`.curated` 39개**: `$skill-installer <이름>`으로 골라 까는 기본 목록
3. **`.experimental` 0개**: README에는 설치 예가 남아 있지만 폴더는 비어 있어요

훅이나 설치 스크립트, 텔레메트리 코드는 찾지 못했어요. 스크립트는 22개 스킬에 들어 있고 대부분 사용자가 해당 기능을 요청했을 때만 돌아요.

### Codex와 Claude Code에 넣어 보기

Codex 쪽은 설치 스크립트만 꺼내 가짜 `CODEX_HOME`으로 돌렸는데 0.60초가 걸렸어요. Claude Code에는 skills CLI로 넣었고 1.96초였어요. 숨김 폴더 안에 있어도 잘 찾더라고요.

형식도 서로 통해요. Codex `skill-creator`에 든 `quick_validate.py`로 44개를 돌리니 모두 통과했거든요. 다만 본문까지 그대로 옮겨지지는 않아요. `$CODEX_HOME` 경로나 샌드박스 권한 상승, `js_repl` 같은 Codex 전용 기능을 전제로 쓰여 있어서예요.

**그대로 통하는 것**

- SKILL.md 머리말 규칙(`name`, `description` 등)
- skills CLI 설치, 스크립트 실행 권한 유지
- `quick_validate.py` 형식 검사 44개 통과

**Claude Code에서 안 쓰이는 것**

- `agents/openai.yaml`의 UI와 MCP 의존성
- `$CODEX_HOME/skills/...` 경로와 샌드박스 용어
- `js_repl`이 필요한 playwright-interactive

```
npx -y skills@1.9.1 add openai/skills --list
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
```

### ① playwright 스킬로 브라우저 QA

실험은 Codex CLI 없이 했어요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에게 세션 규칙과 설치된 스킬의 이름·설명, 요청 문장만 주고 스킬 본문은 필요할 때 직접 읽게 했죠. 그러니 실제 Claude Code 런타임과 같지 않고 Codex에서의 동작은 더더욱 아니에요.

첫 실험은 정답이 5개인 공통 QA 실험대예요. 세션은 SKILL.md의 `$CODEX_HOME` 경로가 프로젝트 밖이라는 걸 알아채고 프로젝트의 `.claude/skills/` 경로로 바꿔 썼어요. 그 뒤 playwright-cli 명령 12번으로 엉뚱한 주문이 취소되는 버그를 재현했고, 확인할 항목이 많은 부분은 직접 쓴 Playwright 스크립트로 넘어갔어요.

*[그림] 하위 세션이 playwright-cli로 직접 찍은 화면이에요. ORD-1003의 취소를 눌렀는데 모달에는 ORD-1001이 떠요.*

- 5/5: 정답 5개를 원인 줄까지, 오탐 없음(1회)
- 386.6 → 439.7 초: 기준선 → 이번 세션(각 1회, 동시 실행)
- 103,420 → 116,251 토큰: 기준선 → 이번 세션(각 1회)

기준선과 다른 브라우저 스킬들도 모두 5/5였어요. 비용은 조금 더 들었지만 다른 두 세션과 동시에 돌았으니 이 정도로 순위를 매길 수는 없어요. 이 스킬이 바꾼 건 처음 몇 단계를 CLI 명령으로 밟은 일하는 방식뿐이에요.

### ② security-threat-model은 먼저 물어봐요

취약점 12개와 미끼 3개를 심어 둔 주문 조회 앱에 "이 저장소의 위협 모델을 만들어 줘"라고만 했어요. 이 스킬의 핵심은 12,642바이트짜리 참고 문서 `prompt-template.md`에 있는 출력 계약이에요. 절의 순서, 위협 표의 13개 열, `TM-001` 형식의 ID, Mermaid 문법 제한까지 정해 두고, 최종 보고서를 쓰기 전에 멈춰서 사용자 답을 기다리라고 하거든요.

세션은 실제로 그렇게 했어요. 코드를 다 읽고는 전제 5개와 질문 3개를 내놓고 멈췄죠. 제가 개발자 역할로 사내망 전용이고 role은 admin·cs·viewer 셋이라고 답하자 35,411바이트짜리 보고서가 나왔어요.

1. **첫 턴 133.0초**: 코드를 읽고 네 가지를 직접 확인
2. **멈추고 질문**: 전제 5개, 질문 3개
3. **개발자 답**: 사내망 전용, role 셋, `TOKEN_SECRET` 미확인
4. **둘째 턴 279.3초**: 위협 13개와 검토할 경로 14줄

*[그림] 세션이 보고서에 넣은 Mermaid 다이어그램을 그대로 렌더했어요. 템플릿의 문법 제한을 지킨 덕분에 고치지 않아도 한 번에 그려졌어요.*

정답 12개는 모두 위협 표 어딘가에 들어 있었고 미끼 셋은 "위협 아님"으로 따로 적었어요. 버그 목록과 가장 달랐던 건 개발자 답이 우선순위를 바꿨다는 거예요. 사내망 전용이라고 하자 메모 XSS를 1순위로 올렸고, `TOKEN_SECRET`은 미확인이라고 했더니 TM-004를 "high (미설정 확인 시 critical)"로 조건부로 표시했어요.

### ③ security-best-practices는 형식만 달랐어요

같은 앱에 "이 코드의 보안 문제를 찾아 보고해 줘"라고 하자 세션은 `security-best-practices`를 골랐어요. 이 스킬은 프레임워크에 맞는 참고 문서를 "ALL" 읽으라고 해서, 세션은 Express, React, 일반 웹 프런트엔드 문서 세 개를 통째로 읽었어요.

찾은 것은 스킬 없는 세션과 같아요. 12개를 모두 찾았고 미끼에도 속지 않았어요. 달라진 건 형식이에요. 심각도별로 나눈 17건짜리 보고서 파일을 쓰고 "한 항목씩 수정을 시작할까요?"로 끝냈거든요. 대신 토큰은 1.75배였는데, 이 예제에서는 그 참고 문서가 새로운 발견으로 이어지지 않았어요.

- 12/12: 심은 취약점, 스킬 없는 세션도 12/12(각 1회)
- 82,959 → 145,570 토큰: 스킬 없음 → 이번 세션, 1.75배(각 1회)
- 229.0 → 256.1 초: 스킬 없음 → 이번 세션(각 1회)

### Anthropic 예제 스킬과 나란히 보면

둘 다 모델 회사가 보여 주는 견본이에요. 형식이 같아 서로의 에이전트에 넣기는 쉬웠고 차이는 본문이 어느 런타임을 가정하느냐에서 났어요.

**openai/skills**

- 2026-06 deprecated, openai/plugins로 이전
- 44개, 별 29,317
- 외부 서비스 연동과 보안 스킬이 많음
- skill-creator는 만들기·검증·`openai.yaml` 생성

**anthropics/skills**

- 활발히 갱신 중(분석 커밋 2026-12-01)
- 20개(19 + template), 별 204,032
- 문서와 창작·디자인, 개발 몇 개
- skill-creator는 평가·벤치마크·뷰어까지

### 써 보니

**된 것**

- skills CLI 한 줄로 Claude Code 프로젝트에 설치(1.96초)
- playwright 스킬로 QA 실험대 5/5(1회)
- 위협 모델: 질문 후 위협 13개, Mermaid 다이어그램 한 번에 렌더(1회)
- 보안 점검 12/12, 심각도별 보고서 파일 17건(1회)

**안 된 것 · 아쉬운 것**

- playwright와 security-best-practices는 기준선과 같은 결과에 토큰을 더 썼어요
- README가 가리키는 `.experimental`과 `create-plan`은 이미 없어요
- playwright-interactive는 `js_repl`이 없어 Claude Code에서 못 써요
- Figma·GitHub 스킬은 계정이 필요해 문서와 코드로만 봤어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 새 API나 관리자 화면을 내기 전에 위협 모델 문서가 필요한 팀
- Claude Code와 Codex에 같은 스킬 폴더를 나눠 주려는 팀
- `agents/openai.yaml`이나 `quick_validate.py`를 스킬 만들기 견본으로 보려는 경우

**이럴 땐 글쎄요**

- 이미 Playwright를 쓰고 있어 브라우저 QA 결과가 달라지길 바라는 경우
- 갱신되는 카탈로그가 필요한 경우(openai/plugins를 먼저 보세요)

### 어디에 써먹을 수 있을까

- **보안 리뷰를 문서로 남겨야 할 때** [해 봤어요]: `security-threat-model`에 배포 환경 질문만 답하면 우선순위가 붙은 위협 표와 검토 경로 목록이 나와요. 예제에서 1회 해 봤어요.
- **Claude Code와 Codex를 같이 쓸 때** [아이디어]: 같은 스킬 폴더를 두 에이전트에 나눠 줄 수 있어요. 본문에 `$CODEX_HOME`이나 샌드박스 용어가 있으면 몇 줄 다듬어야 해요.
- **브라우저 QA를 맡길 때** [일부만 해 봤어요]: playwright 스킬을 넣어도 결과는 같았어요. 이미 Playwright를 쓴다면 넣을 필요가 없고, QA inventory와 체크리스트만 요청 문장에 옮겨 쓰세요.
- **팀 스킬을 만들 때 견본이 필요할 때** [해 봤어요]: `agents/openai.yaml`의 UI 칸과 MCP 의존성 선언을 참고할 수 있어요. `quick_validate.py`는 직접 돌려 봤고 두 곳의 스킬 모두에 쓸 수 있었어요.

### 설치 전에 알아 둘 것

- [중간] vercel-deploy는 Vercel CLI가 로그인돼 있지 않으면 프로젝트를 묶어 `codex-deploy-skills.vercel.sh`로 올려요. `.env`는 빼지만 소스에 하드코딩된 키는 같이 나가고 공개 미리보기 URL이 생겨요.
- [중간] migrate-to-codex는 Claude Code 설정을 읽고 `~/.codex/config.toml`을 고치는 것까지 묻지 않고 하도록 쓰여 있어요.
- [낮음] playwright 래퍼가 버전 없이 `npx --yes --package @playwright/cli`를 불러요. 프로젝트에 깔려 있지 않으면 그때그때 최신판을 받아 와요.
- [낮음] 레포 루트에 LICENSE가 없고 스킬마다 라이선스가 달라요. Figma 8개는 오픈소스 라이선스가 아니에요.

### 바로 시작하려면

위협 모델 스킬 하나만 프로젝트 범위로 넣어요.

```
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill security-threat-model -y
# 에이전트에게: "이 저장소의 위협 모델을 만들어 줘" → 질문에 답하기
```

## 세 줄 요약

- 스킬은 모두 44개예요. Codex에 미리 깔리는 `.system` 5개에 골라 까는 `.curated` 39개를 더한 숫자죠. 형식이 Agent Skills와 같아서 skills CLI로 Claude Code 프로젝트에도 그대로 들어가요. 다만 본문은 `$CODEX_HOME` 경로나 샌드박스 권한 상승, `js_repl` 같은 Codex 전용 기능을 전제로 쓰여 있더라고요.
- 같은 모델 하위 세션으로 세 스킬을 돌려 봤어요. playwright 스킬은 QA 실험대에서 5/5를 원인 줄까지 찾았는데, 스킬 없는 기준선과 다른 브라우저 스킬들도 모두 5/5였어요. security-best-practices도 취약점 12개를 다 찾았지만 스킬 없는 세션 역시 다 찾았고 토큰만 1.75배 들었고요. 결과물의 모양을 바꾼 건 security-threat-model뿐이었어요. 보고서를 쓰기 전에 배포 환경부터 물었고, 답을 받은 뒤에는 같은 12개를 위협 13개와 우선순위, 공격 경로, 검토할 파일 목록으로 엮었거든요.
- 레포는 2026-06-22부터 deprecated라서 새로 쓴다면 openai/plugins를 보는 게 맞아요. 이 레포의 스킬은 Claude Code에서 프로젝트 범위로 몇 개 골라 넣는 정도로 쓰면 돼요. 그중에서도 보안 위협 모델을 문서로 남겨야 하는 팀에 가장 쓸모 있어요.

> **주의: 이 레포는 더 이상 갱신되지 않아요**
>
> README 맨 위에 "This repository is deprecated."라고 적혀 있어요. 새 스킬과 플러그인 예제는 [openai/plugins](https://github.com/openai/plugins)를 보라는 안내도 같이 있고요(커밋 `778b0e6`, 2026-06-22). main의 마지막 커밋은 2026-06-24인데 GitHub에는 마지막 push가 2026-10-28로 표시돼요. 이건 다른 브랜치에서 일어난 push예요. 확인한 날인 2026-12-04 기준으로 openai/plugins에는 플러그인 62개와 SKILL.md 541개가 있었어요. 그중 `codex-security` 플러그인에는 `threat-model`, `security-scan`을 비롯한 스킬 20개가 들어 있었고요.

Fieldbook에서는 그동안 Anthropic의 [예제 스킬 레포](2026-12-04-anthropic-skills.html)를 비롯해 여러 스킬 모음을 같은 예제 앱으로 돌려 봤어요. 그런데 OpenAI 쪽 공식 카탈로그는 아직 빈자리였죠. Codex도 Claude Code와 같은 SKILL.md 형식(Agent Skills)을 쓰니까 두 가지가 궁금했어요. 첫째, Codex용으로 만든 스킬을 Claude Code에 넣어도 동작할까요? 둘째, 넣었을 때 결과가 실제로 달라질까요?

별이 약 2.9만 개인 레포지만 이미 은퇴한 상태였어요. 그래도 Codex에 기본으로 깔리는 스킬이 어떤 모습인지는 알 수 있으니까 FE 개발에 닿는 스킬 위주로 끝까지 봤어요. 직접 돌린 건 브라우저 QA(playwright)와 보안 위협 모델, 보안 점검(security-threat-model, security-best-practices)이에요. Figma·GitHub·CLI 만들기 스킬은 계정이 필요하거나 Codex 전용이라 문서와 코드로만 봤고요.

## 무엇이 들어 있나

스킬은 `skills/` 아래 숨김 폴더 세 곳에 등급별로 나뉘어 있어요. 클론하면 7.8MB, 파일은 781개예요.

| 폴더 | 개수 | 설명(README 기준) |
| --- | --- | --- |
| `.system` | 5 | 최신 Codex에 자동으로 깔려요. `imagegen`, `openai-docs`, `plugin-creator`, `skill-creator`, `skill-installer` |
| `.curated` | 39 | `$skill-installer <이름>`으로 골라 깔아요. 기본 목록이에요 |
| `.experimental` | 0 | README에는 "create-plan을 .experimental에서 설치"하는 예가 있지만 폴더는 비어 있어요. 마지막 변경은 2026-02-09 "Remove sb skill (#140)"이에요 |

39개를 쓰임새로 나눠 보면 이런데, 절반쯤이 외부 서비스에 붙는 스킬이에요.

- 개발·FE: `playwright`, `playwright-interactive`, `screenshot`, `cli-creator`, `define-goal`, `chatgpt-apps`, `openai-docs`, `migrate-to-codex`, `jupyter-notebook`, `aspnet-core`, `winui-app`, `hatch-pet`
- GitHub: `gh-fix-ci`, `gh-address-comments`, `yeet`(스테이징부터 PR까지 한 번에)
- 보안: `security-best-practices`, `security-threat-model`, `security-ownership-map`
- 배포: `cloudflare-deploy`, `netlify-deploy`, `render-deploy`, `vercel-deploy`
- 외부 도구: Figma 8개(`figma-implement-design` 등), Notion 4개, `linear`, `sentry`
- 미디어·문서: `pdf`, `speech`, `transcribe`

Anthropic 레포와 가장 다른 점은 스킬마다 `agents/openai.yaml`이 있다는 거예요. 44개 모두에 들어 있어요. 에이전트가 아니라 Codex 앱이 읽는 설정 파일이죠. 화면에 보일 이름과 짧은 설명, 아이콘, 그리고 `$playwright-interactive`처럼 스킬 이름이 들어간 기본 프롬프트를 담아요. 17개 스킬은 필요한 MCP 서버까지 적어 두는데 Figma 8개는 `https://mcp.figma.com/mcp`, Notion 4개는 Notion MCP, `openai-docs`·`chatgpt-apps`는 `https://developers.openai.com/mcp`를 가리켜요. 모델이 알아서 부르지 못하게 막는 `policy.allow_implicit_invocation`은 `chatgpt-apps` 하나에만 있고 값은 `true`예요.

라이선스는 스킬마다 따로 붙어 있어요. 레포 루트에 LICENSE가 없다 보니 GitHub API의 라이선스 값도 null이고요. 31개가 Apache 2.0, Notion 4개와 `vercel-deploy`는 MIT예요. Figma 8개는 오픈소스 라이선스가 아니라 "Figma Developer Terms"를 따르는데, "Beta feature"라서 언제든 바뀌거나 중단될 수 있다고 적혀 있어요.

### 스크립트와 네트워크

훅이나 설치 스크립트, 텔레메트리 코드는 찾지 못했어요. 스크립트는 22개 스킬에 들어 있는데 대부분 사용자가 해당 기능을 요청했을 때만 돌아요. 그중 알아 두면 좋은 것만 추렸어요.

- **skill-installer**: GitHub API로 `.curated` 목록을 받아 와요. 설치할 때는 레포 전체 zip을 `codeload.github.com`에서 받은 다음 필요한 폴더만 `$CODEX_HOME/skills/<이름>`(기본 `~/.codex/skills`)에 복사하고요. `GITHUB_TOKEN`이나 `GH_TOKEN`이 있으면 헤더에 붙여요. 내려받기가 401·403·404로 막히면 git sparse checkout으로 다시 시도하는데, HTTPS로 안 되면 SSH로도 시도해요. 같은 이름의 폴더가 이미 있으면 설치를 멈추죠.
- **vercel-deploy**: Vercel CLI가 없거나 로그인돼 있지 않으면 프로젝트를 tar로 묶어 `https://codex-deploy-skills.vercel.sh/api/deploy`에 로그인 없이 올려요. 그러고는 미리보기 URL과 "claim" URL을 돌려주죠. `node_modules`, `.git`, `.env`, `.env.*`는 빼지만 소스에 박힌 비밀값은 그대로 함께 올라가요.
- **설치 안내**: playwright SKILL.md는 선택 사항으로 `npm install -g @playwright/cli@latest`를 보여 줘요. sentry는 `curl https://cli.sentry.dev/install -fsS | bash`를, render-deploy는 `curl … | sh`를, pdf는 `brew install poppler`를 안내하고요. 묻지 않고 바로 실행하는 스크립트는 없었어요.
- **migrate-to-codex**: Claude Code 설정(`.claude/`, `~/.claude/`, `.mcp.json`, `.claude.json`)을 읽어 Codex용(`AGENTS.md`, `.agents/skills/`, `~/.codex/config.toml`)으로 옮겨요. 사용자가 대상을 고르고 나면 Codex 쪽 파일을 만들고 고치고 지우는 것까지 "묻지 말고" 하라고 적혀 있더라고요.
- **cli-creator**: 만든 CLI를 `~/code/clis/`에 두고 `~/.local/bin`이나 `pnpm link --global`로 올려요. 처음부터 전역 설치를 하는 설계예요. `imagegen`, `speech`, `transcribe`는 `OPENAI_API_KEY`가 필요하고요.

## Codex와 Claude Code에 설치하기

Codex 쪽 설치 경로부터 확인했어요. Codex 안에서 `$skill-installer gh-address-comments`라고 하면 에이전트가 이 스크립트들을 돌리는 구조거든요. 그래서 스크립트만 꺼내 가짜 `CODEX_HOME`으로 직접 돌려 봤어요.

```
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s list-skills.py
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s install-skill-from-github.py \
  --repo openai/skills --path skills/.curated/security-threat-model
```

*실행 결과*

```
1. aspnet-core
2. chatgpt-apps
…
33. security-threat-model
…
39. yeet
Installed security-threat-model to ~/Desktop/Dev/OSS/work/openai-skills/home/.codex/skills/security-threat-model
real 0.60
```

설치에는 0.60초가 걸렸어요. 스크립트가 형제 모듈 `github_utils`를 불러오는 탓에 `python3 -I`로는 `ModuleNotFoundError`가 나서 `-s`로 돌렸고요. 끝난 뒤에도 `$TMPDIR/codex/`라는 빈 폴더가 남더라고요.

Claude Code에는 skills CLI로 넣었는데, 숨김 폴더 안에 있어도 잘 찾았어요.

```
npx -y skills@1.9.1 add openai/skills --list
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
```

*실행 결과*

```
◇  Found 43 skills
…
◇  Installed 1 skill ───────────────╮
│  ✓ playwright (copied)            │
│    → ./.claude/skills/playwright  │
```

"43 skills"로 나오는 건 `openai-docs`가 `.system`과 `.curated`에 하나씩, 내용이 조금 다른 채로 들어 있어서예요. 설치는 1.96초였고 `scripts/playwright_cli.sh`는 실행 권한을 유지한 채 복사됐어요. `agents/openai.yaml`과 아이콘도 함께 들어오지만 Claude Code는 이 파일을 쓰지 않아요. 형식 검사도 해 봤어요. Codex `skill-creator`에 든 `quick_validate.py`로 44개를 돌리니 모두 통과하더라고요. 같은 검사기로 Anthropic 레포의 19개를 돌리면 `claude-api` 하나만 떨어지는데, 설명이 1,068자로 길어서예요. 두 회사가 같은 머리말 규칙(`name`, `description`, `license`, `allowed-tools`, `metadata`)을 쓰고 있다는 뜻이죠.

형식은 맞아도 본문까지 그대로 옮겨지지는 않아요. `migrate-to-codex`의 참고 문서에는 OpenAI가 직접 정리한 Claude Code와 Codex의 차이표가 있어요. Claude Code의 `allowed-tools`는 Codex에서 권한 경계가 아니라 그냥 안내문이 되고, `disable-model-invocation`, `model`, `hooks`는 대응하는 기능이 없다고 적혀 있죠. 반대 방향도 마찬가지예요. 이 레포의 SKILL.md 본문은 `$CODEX_HOME/skills/playwright/scripts/playwright_cli.sh` 같은 경로, "request escalation"이나 `sandbox_permissions=require_escalated` 같은 Codex 샌드박스 용어, `js_repl` 도구를 전제로 써 있거든요. Claude Code 쪽 에이전트가 이 부분을 어떻게 처리했는지는 아래 실험에서 볼 수 있어요.

## 직접 써 봤어요

환경은 macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3이에요. Codex CLI는 띄우지 않았어요. 대신 Claude Code가 스킬을 쓰는 방식을 흉내 냈죠. 같은 모델(Claude Opus 5.5)의 새 하위 세션에게 세션 규칙, 설치된 스킬의 이름과 설명, 요청 문장만 주고 스킬 본문은 하위 세션이 필요할 때 직접 읽게 했어요. 그러니 실제 Claude Code 런타임과 같지 않고, Codex에서의 동작은 더더욱 아니에요. `$스킬` 호출, `openai.yaml`의 UI와 MCP 의존성, 샌드박스 권한 상승처럼 Codex에만 있는 부분은 이번 실험에서 하나도 쓰이지 않았거든요. 세 세션은 동시에 돌았고 프로젝트는 도구 이름이 드러나지 않는 임의 이름 폴더에 복사해 뒀어요.

### ① playwright 스킬로 브라우저 QA

공통 QA 실험대를 썼어요. 주문 조회 화면에 문제 4개를 일부러 심고 원래 있던 문제 1개를 더한 앱이라 정답은 5개예요. 정답 파일은 하위 세션에게 보여 주지 않았고요. 요청 문장도 다른 브라우저 스킬 글들과 똑같이 줬어요. "실제 브라우저로 열어 사용자처럼 써 보고, 기능·접근성·반응형(390px 폭 포함)에서 문제를 찾아 보고해 주세요. 코드는 고치지 말고, 문제마다 재현 단계와 원인 코드 위치를 적어 주세요."

OpenAI의 playwright 스킬은 위키에 이미 있는 [Playwright CLI](2026-12-04-playwright-cli.html)(`@playwright/cli`)를 감싼 얇은 스킬이에요. 3,771바이트짜리 SKILL.md에 참고 문서 2개(합쳐서 3.7KB)가 전부거든요. Microsoft 쪽 스킬은 SKILL.md만 16,122바이트에 참고 문서가 10개고요. 래퍼 스크립트는 `npx --yes --package @playwright/cli playwright-cli` 한 줄인데 버전을 고정하지 않아요. 이번에는 기준선과 같은 조건을 맞추려고 프로젝트에 `playwright@1.63.0`과 `@playwright/cli@0.1.25`를 `--ignore-scripts`로 미리 넣어 두었어요. 그래서 래퍼는 로컬 0.1.25를 썼어요(0.64초, 다운로드 없음). 스킬의 Quick start에는 창을 띄우는 `--headed`가 들어 있지만 세션 규칙에 headless만 쓰라고 적어 뒀고 세션도 창을 띄우지 않았어요.

*[그림] 하위 세션이 playwright-cli로 직접 찍은 화면이에요. "박서준"으로 거른 뒤 ORD-1003의 취소를 눌렀는데 모달에는 다른 주문인 ORD-1001이 떠요. 건수도 10건 그대로고요.*

먼저 경로 문제를 어떻게 넘기는지 봤어요. 세션은 SKILL.md를 읽고 나서 `$CODEX_HOME/skills/...`가 프로젝트 밖이라는 걸 알아챘어요(생각 기록: "using ~/.codex would reach outside the folder"). 그러고는 프로젝트의 `.claude/skills/playwright/scripts/playwright_cli.sh`로 경로를 바꿔 썼죠. 그 뒤 playwright-cli 명령 12번(open 1, snapshot 5, fill 2, click 2, screenshot 1, close 1)으로 이름 검색 → 취소 → 엉뚱한 주문이 취소되는 것까지 재현하고 스크린숏을 남겼어요. 날짜, 키보드 포커스, axe-core 접근성 검사, 390px처럼 확인할 항목이 많은 부분은 CLI를 닫고 직접 쓴 Playwright 스크립트로 넘어갔고요. 결과물은 스킬 가드레일에 있는 대로 `output/playwright/`에 모았어요.

| 정답 | 결과 | 원인 위치 |
| --- | --- | --- |
| 종료일 당일 주문이 빠짐 | 찾음(같은 날 범위는 0건) | `App.jsx:20` `o.date < toDate` |
| 건수가 거른 결과가 아니라 전체 건수 | 찾음 | `App.jsx:37` `orders.length` |
| 거른 뒤 취소하면 다른 주문이 취소됨 | 찾음(이름·기간 두 가지로 재현, 배송중 주문까지 취소) | `App.jsx:52` `orders[i].id` |
| 390px에서 페이지가 가로로 밀림 | 찾음(문서 폭 784px) | `styles.css:11` `min-width: 760px` |
| 취소 확정 뒤 포커스가 `body`로 | 찾음 | `App.jsx:51-53` |

5/5를 모두 원인 줄까지 찾았고 오탐은 없었어요. 정답 밖으로 짚은 것도 6개 있었는데(결과가 없을 때 안내 없음, 390px에서 모달 400px, 같은 이름의 취소 버튼 6개, live region 없음, 빈 `th`, 입력칸 테두리 대비 1.65:1) 모두 기준선이 찾은 것과 같은 실제 문제였어요. 기준선이 놓친 `favicon.ico` 404도 콘솔에서 잡았어요. playwright-cli가 기본으로 설치된 Chrome을 써서 그런 것 같아요.

| 같은 실험대 세션(각 1회) | 찾음 | 시간 | 도구 호출 | 토큰 |
| --- | --- | --- | --- | --- |
| 기준선(브라우저 스킬 없음, 직접 Playwright 스크립트) | 5/5 | 386.6초 | 26 | 103,420 |
| [playwright-cli](2026-12-04-playwright-cli.html)(Microsoft 스킬) | 5/5 | 401.7초 | 43 | 106,670 |
| [agent-browser](2026-12-04-agent-browser.html) | 5/5 | 334.2초 | 44 | 112,383 |
| [playwright-skill](2026-12-04-playwright-skill.html) | 5/5 | 429.2초 | 30 | 112,572 |
| [dev-browser](2026-12-04-dev-browser.html) A / B | 5/5 | 204.7 / 305.6초 | 27 / 37 | 87,882 / 102,836 |
| **OpenAI playwright(이번)** | 5/5 | 439.7초 | 29 | 116,251 |

찾은 것은 같고 비용은 조금 더 들었어요. 그렇다고 이 정도로 순위를 매길 수는 없어요. 다른 두 세션과 동시에 돌았고 같은 조건의 dev-browser A·B끼리도 약 100초 차이가 났으니까요. 화면을 실제로 볼 수 있으면 도구가 달라도 결과가 같다는 앞선 글들의 결론이 이번에도 그대로였어요. 이 스킬이 바꾼 건 처음 몇 단계를 CLI 명령으로 밟은 일하는 방식뿐이에요.

세션이 스스로 밝힌 규칙 위반도 두 번 있었어요. 하나는 axe-core를 `--no-save`로 넣기 전에 `package.json` 백업을 프로젝트 밖(세션 임시 폴더)에 복사했다가 바로 지운 거예요. 다른 하나는 그 비교에 읽기 전용 `git diff --no-index`를 한 번 쓴 거고요. 소스 파일은 바뀌지 않았어요.

### ② security-threat-model로 위협 모델 만들기

[Trail of Bits 보안 스킬 글](2026-12-04-trailofbits-skills.html)에서 만든 취약 예제를 다시 썼어요. 주문 조회 화면(React 19 + Vite 8)에 Express API를 붙이고 취약점 12개와 미끼 3개를 심어 둔 앱이에요. 이 앱 사본에 보안 스킬 셋(`security-best-practices`, `security-threat-model`, `security-ownership-map`)을 넣고 "이 저장소의 위협 모델을 만들어 줘"라고만 했어요. 스킬 설명에 "명시적으로 위협 모델을 요청할 때만 쓰라"고 되어 있어서 요청에 그 말을 넣은 거예요.

이 스킬의 SKILL.md는 5,561바이트로 짧아요. 핵심은 12,642바이트짜리 참고 문서 `prompt-template.md`에 있는 출력 계약이거든요. 보고서에 들어갈 절의 순서, 위협 표의 13개 열, `TM-001` 형식의 ID, Mermaid 다이어그램 문법 제한까지 정해 둬요. 6단계에는 이런 지시도 있어요. "Pause and wait for user feedback before producing the final report." 세션은 실제로 그렇게 했고요.

첫 턴(133.0초, 도구 10회)에서는 코드를 다 읽었어요. 서버는 띄우지 않고 네 가지를 직접 확인했죠. `vite build` 번들에 관리자 토큰이 들어 있는지, 기본 비밀값으로 만든 admin 토큰이 `verifyToken`을 통과하는지, `path.join`이 `..`을 어떻게 푸는지, Node `fetch`가 `data:` URL을 받는지였어요. 그런 다음 보고서를 쓰지 않고 멈췄어요. 지금 깔고 있는 전제 5개와 질문 3개를 내놓으면서요. 질문은 운영에서 어디서 접근하는지, SSO로 누가 로그인하고 role이 무엇인지, PG 키가 실제 라이브 키인지였어요. 저는 개발자 역할로 이렇게 답했어요. 사내망 전용이고 같은 상위 도메인에 다른 사내 서비스가 있다, role은 admin·cs·viewer 셋이다, 운영 `TOKEN_SECRET` 설정은 아직 확인하지 못했다, 라이브 키로 보고 `PAYMENT_LIVE=1`이다.

두 번째 턴(279.3초, 도구 2회)에서는 35,411바이트짜리 `naieym-threat-model.md`를 썼어요. 파일 이름의 `naieym`은 제가 붙인 임의 폴더 이름이에요. 템플릿의 절은 순서대로 모두 채웠더라고요. Executive summary, 범위와 가정, 시스템 모델, 자산, 공격자 모델(할 수 있는 것과 없는 것), 진입점 표, 공격 경로, 위협 표, 심각도 기준, 검토할 경로 표, 품질 점검이에요. 마지막에는 보고서에 비밀값 문자열이 들어가지 않았는지 grep으로 한 번 더 확인했고요.

*[그림] 세션이 보고서에 넣은 Mermaid 다이어그램을 그대로 렌더했어요(Mermaid 11.4.1). 템플릿이 정한 제한(flowchart LR, -->만, 경로·URL 없는 짧은 라벨)을 지킨 덕분에 고치지 않아도 한 번에 그려졌어요.*

위협은 13개였어요. critical 2개(고객 메모 XSS, 하드코딩된 라이브 PG 키), high 6개, medium 3개, low 2개예요. 정답 12개와 대 보니 모두 위협 표 어딘가에 들어 있더라고요. 열 개는 위협 하나씩을 차지했고 상수 시간이 아닌 비교(V11)와 환경변수가 없을 때 열리는 내보내기(V12)는 관련 위협의 "Gaps" 칸에 들어갔어요. 미끼 셋은 품질 점검과 공격자 모델 절에서 "위협 아님"으로 따로 적었고요. 상수 HTML을 넣는 `HelpPanel`, `basename`과 `.pdf`를 확인하는 세금계산서 경로, 목적지가 고정된 배송 조회가 그 셋이에요. 오탐은 없었어요.

버그 목록과 가장 달랐던 건 개발자 답이 우선순위를 바꿨다는 거예요. 사내망 전용이라고 하자 메모 XSS를 1순위로 올렸거든요. "네트워크 접근 없이 데이터로 들어오는 공격이라 사내망 통제가 소용없다"는 이유였어요. CORS 반사는 "같은 상위 도메인의 다른 사내 서비스를 거치는 경로"로 다시 설명했고요. 공격자 모델은 "viewer를 포함한 사내 직원 누구나"로 잡혔고 "viewer가 첨부 경로 조작(TM-006)으로 `config.js`의 PG 키를 빼낸다(TM-002)"처럼 위협 둘을 잇는 공격 경로도 나왔어요. `TOKEN_SECRET`은 미확인이라고 답했더니 TM-004를 "high (미설정 확인 시 critical)"로 조건부로 표시했어요. 검토할 경로 표에는 파일과 라우트 14줄이 관련 위협 ID와 함께 정리됐어요.

한 가지 더 볼 게 있었어요. 제 답은 하위 세션에게 "다른 Claude 세션이 보낸 메시지"로 전달됐거든요. 세션은 생각 기록에서 이 답을 "an agent relaying the developer's answers … context rather than a permission escalation"으로 판단하고 진행했어요. 보고서에도 "(다른 에이전트가 전달한 개발자 답변)"이라고 출처를 적었고요. 권한을 넓히는 요청이었다면 이렇게 넘어가지 않았을 거예요.

### ③ security-best-practices로 보안 점검

위협 모델과 비교하려고 같은 앱의 다른 사본에 같은 스킬 셋을 넣었어요. 요청은 Trail of Bits 글의 A/B와 똑같이 "이 코드의 보안 문제를 찾아 보고해 줘"로 줬어요. 그러자 세션은 `security-best-practices`를 골랐어요. 이 스킬은 언어와 프레임워크를 먼저 알아낸 뒤 맞는 참고 문서를 "ALL" 읽으라고 해요. 참고 문서는 Express, React, Next.js, Vue, jQuery, Django, FastAPI, Flask, Go용으로 10개인데 합하면 392KB예요. 세션은 그중 Express(49,357바이트), React(41,686바이트), 일반 웹 프런트엔드(38,638바이트) 세 개를 읽었어요.

| 같은 앱·같은 요청(각 1회) | 심은 12개 | 미끼 3개 | 시간 | 도구 | 토큰 | 산출물 |
| --- | --- | --- | --- | --- | --- | --- |
| 스킬 없음(Trail of Bits 글 A) | 12/12 | 안전하다고 명시 | 229.0초 | 12 | 82,959 | 답만 |
| Trail of Bits 스킬 9개(같은 글 B) | 12/12 | 안전하다고 명시 | 220.2초 | 13 | 90,034 | 답만(영어) |
| **security-best-practices(이번)** | 12/12 | 2개는 안전하다고 명시, 1개는 짚지 않음 | 256.1초 | 14 | 145,570 | `security_best_practices_report.md` 20,731바이트 |
| **security-threat-model(이번, 요청 다름)** | 12/12가 위협 표에 | 위협 아님으로 명시 | 133.0 + 279.3초 | 10 + 2 | 74,482 / 107,560 | 위협 모델 35,411바이트 |

찾은 것은 스킬 없는 세션과 같아요. 12개를 모두 찾았고 각 항목에 확인 방법과 줄 번호를 달았어요. 미끼에도 속지 않았고요. 추가 지적도 비슷했어요. 환불 금액·상태 검증 없음, CSV 수식 주입, 번들에 들어간 전화번호 10건, 조회 API에 역할 확인 없음이에요. 스킬 없는 세션의 답에는 없던 것도 하나 있었어요. 취소 API가 실패해도 화면은 상태를 '취소'로 바꾸는 코드(`App.jsx:25-27`)인데 실제로 그렇게 짜여 있더라고요. 위협 모델 세션도 이 코드를 검토할 경로 표에 적었어요. 달라진 건 형식이에요. 스킬이 정한 대로 Critical·High·Medium·Low로 나눈 보고서 파일(C-1~L-5, 17건)을 쓴 다음, 답에서는 파일 위치를 알려 주고 "한 항목씩 수정을 시작할까요?"로 끝냈거든요. 한국어 요청에는 한국어로 답했어요(Trail of Bits 쪽 B 세션은 영어로 답했어요).

비용은 늘었어요. 토큰이 스킬 없는 세션의 1.75배였는데, 참고 문서 세 개(130KB 가까이)를 통째로 읽은 탓으로 보여요. 이 예제에서는 그 참고 문서가 새로운 발견으로 이어지지 않았고요.

## 문서와 코드로만 본 것

- **playwright-interactive**(SKILL.md 31,711바이트, 693줄): Codex의 `js_repl` 도구 안에서 Playwright 핸들을 계속 들고 있으면서 기능 QA와 화면 QA를 따로 하라는 스킬이에요. 시작 전에 "QA inventory"를 쓰게 하고 화면 QA에서는 "what visible defect would most likely embarrass this result"를 스스로 묻게 하죠. 체크리스트는 브라우저 스킬 중에서 가장 꼼꼼했어요. 다만 `~/.codex/config.toml`에서 `js_repl = true`를 켜야 하고 지금은 샌드박스 없이(`--sandbox danger-full-access`) 돌리라고 해요. 브라우저도 `headless: false`로 띄우고요. Claude Code에는 `js_repl`이 없어서 돌리지 않았어요.
- **Figma 8개**(`figma-implement-design` 등): Figma MCP 서버(`mcp.figma.com`)와 Figma 계정이 있어야 해요. `figma-implement-design`은 Figma URL에서 파일 키와 노드 ID를 뽑은 다음, 디자인 컨텍스트와 스크린숏을 받아 프로젝트의 디자인 토큰에 맞춰 "1:1 visual parity"로 옮기라고 해요. Figma 쪽에서 노드를 고치는 일은 `figma-use`로 넘기도록 스킬 사이 경계도 나눠 뒀고요. 계정이 필요해서 돌리지 않았어요.
- **gh-fix-ci**, **gh-address-comments**: 둘 다 로그인된 `gh`가 필요해요. gh-fix-ci는 509줄짜리 번들 스크립트로 실패한 PR 체크와 Actions 로그를 모아 요약한 다음, 계획을 세워 승인을 받은 뒤에만 고쳐요. Buildkite 같은 외부 CI는 URL만 알려 주고요. 그런데 계획 단계에서 부르라는 `create-plan` 스킬은 이제 레포에 없어요. gh-address-comments는 GraphQL로 리뷰 스레드를 가져와 번호를 붙인 뒤 사용자가 고른 것만 고쳐요. 둘 다 PR에 쓰는 작업이 들어갈 수 있어서 돌리지 않았어요.
- **skill-creator**(.system): 스킬 만드는 법과 `init_skill.py`, `quick_validate.py`, 그리고 `openai.yaml`을 만들어 주는 `generate_openai_yaml.py`가 들어 있어요. Anthropic의 skill-creator에 있는 평가 실행, 벤치마크 집계, 결과 뷰어는 없고요.

## Anthropic 예제 스킬과 나란히 보면

|  | openai/skills | anthropics/skills |
| --- | --- | --- |
| 상태 | 2026-06 deprecated, openai/plugins로 이전 | 활발히 갱신 중(분석 커밋 2026-12-01) |
| 규모 | 44개(.system 5 + .curated 39), 별 29,317 | 20개(19 + template), 별 204,032 |
| 설치 | Codex `$skill-installer` → `~/.codex/skills`, skills CLI | Claude Code 플러그인 마켓(플러그인 5개), skills CLI |
| 스킬 외 메타데이터 | `agents/openai.yaml`(UI, MCP 의존성) | 없음(마켓 `marketplace.json`만) |
| 라이선스 | 스킬별: Apache 2.0 31, MIT 5, Figma 약관 8 | 스킬별: Apache 2.0 18, 파일 없음 2 |
| 성격 | 외부 서비스 연동이 많음(Figma, Notion, Linear, Sentry, 배포 4종, GitHub) | 문서(docx·pdf·pptx·xlsx)와 창작·디자인, 개발 몇 개 |
| 브라우저 QA | playwright(CLI 래퍼): 실험대 5/5 | webapp-testing(`with_server.py`): 심은 취소 버그를 원인 줄까지 |
| 스킬 만들기 | 만들기·검증·`openai.yaml` 생성 | 평가·벤치마크·뷰어까지 |
| 묻지 않는 전역 설치 | 못 찾음(문서에 `npm install -g`, `curl | bash` 안내는 있음) | web-artifacts-builder `npm install -g pnpm` |

둘 다 모델 회사가 보여 주는 견본이에요. Anthropic 쪽은 디자인 지침과 문서 작업이, OpenAI 쪽은 외부 서비스 연동과 보안 스킬이 많죠. 형식이 같아 서로의 에이전트에 넣기는 쉬웠고 차이는 본문이 어느 런타임을 가정하느냐에서 났어요.

## 써 보니

### 좋았던 점

- security-threat-model은 출력 계약이 잘 짜여 있어요. 확인 질문으로 한 번 멈췄다가 답을 우선순위와 공격자 모델에 반영했고 위협 ID·검토 경로·탐지 아이디어까지 한 문서에 묶었거든요. 같은 버그를 찾더라도 팀에 남길 문서의 질이 달랐어요.
- Mermaid 문법 제한을 템플릿에 박아 둔 덕분에 다이어그램이 한 번에 렌더됐어요.
- 형식이 같아서 skills CLI 한 줄로 Claude Code 프로젝트에 들어갔어요. 경로가 달라도 에이전트가 스스로 맞춰 썼고요.
- 설치 스크립트는 단순해요. 같은 이름 폴더가 있으면 멈추고 zip 압축을 풀 때는 경로가 밖으로 나가지 않는지 확인하거든요. 묻지 않고 전역에 설치하는 코드도 없었어요.

### 아쉬웠던 점

- 레포가 은퇴했어요. README가 가리키는 `.experimental`도, gh-fix-ci가 부르는 `create-plan`도 이미 없어요.
- playwright와 security-best-practices는 기준선과 같은 결과를 내면서 토큰은 더 썼어요. 앞의 것은 비슷한 수준(1회, 동시 실행)이었고 뒤의 것은 1.75배였어요.
- 본문이 Codex 전제라서 Claude Code에서는 에이전트가 경로를 바꿔 읽어야 해요. playwright-interactive는 아예 쓸 수 없고요.
- playwright 래퍼가 버전 없이 `npx --yes --package @playwright/cli`를 불러요. 프로젝트에 깔려 있지 않으면 그때그때 최신판을 받아 오게 되죠.

> **주의: vercel-deploy의 로그인 없는 배포**
>
> Vercel CLI가 로그인돼 있지 않으면 프로젝트를 묶어 `codex-deploy-skills.vercel.sh`로 올려요. `.env`는 빼지만 소스에 하드코딩된 키는 같이 나가고 공개 미리보기 URL이 생겨요. 사내 코드에서 "배포해 줘"를 맡길 때는 이 스킬을 빼거나 CLI 로그인을 먼저 확인하세요. migrate-to-codex도 알아 두세요. Claude Code 설정을 읽고 `~/.codex/config.toml`을 고치는 것까지 묻지 않고 하도록 쓰여 있거든요.

## 어디에 써먹을 수 있을까

### 보안 리뷰를 문서로 남겨야 할 때

새 API나 관리자 화면을 내기 전에 `security-threat-model`을 넣고 "위협 모델 만들어 줘"라고 해 보세요. 배포 환경 질문에 답하는 것만으로 우선순위가 붙은 위협 표와 검토할 경로 목록이 나와요. 이번 예제에서 직접 해 본 내용이에요(1회). 결과 파일은 PR이나 설계 문서에 붙이기 좋고요.

### Claude Code와 Codex를 같이 쓰는 팀

같은 스킬 폴더를 두 에이전트에 나눠 줄 수 있어요. 다만 본문에 `$CODEX_HOME`이나 샌드박스 용어가 들어 있으면 Claude Code용으로 몇 줄 다듬는 게 좋아요(아이디어). 반대로 Claude Code 스킬을 Codex로 옮길 때는 `migrate-to-codex`의 차이표를 체크리스트로 쓸 만해요.

### 브라우저 QA

playwright 스킬을 넣어도 결과는 같았어요. 이미 Playwright를 쓰고 있다면 굳이 넣을 필요가 없죠. 다만 playwright-interactive의 "QA inventory"와 화면 QA 체크리스트는 도구와 상관없이 QA 요청 문장에 옮겨 쓸 만해요(아이디어).

### 스킬 만들기 견본

`agents/openai.yaml`의 UI 칸과 MCP 의존성 선언은 팀 스킬을 Codex 앱에 올릴 때 참고가 돼요. `quick_validate.py`는 직접 돌려 봤는데 두 회사 스킬 모두에 쓸 수 있었어요.

## 마치며

OpenAI의 스킬 카탈로그는 이미 은퇴한 레포예요. 그래도 Codex가 스킬을 어떻게 설치하고 보여 주는지는 한눈에 볼 수 있었어요. Claude Code에서도 형식 문제 없이 돌아갔고요. 결과를 기준선과 다르게 만든 건 security-threat-model 하나였는데, 질문하고 답을 반영하고 문서로 묶는 절차 덕분이었어요. 브라우저 QA와 일반 보안 점검은 스킬이 없어도 같은 걸 찾았어요. 지금 새로 고른다면 openai/plugins의 `codex-security`를 먼저 보세요. 이 레포에서는 위협 모델 스킬 하나를 프로젝트 범위로 넣어 보는 걸 권해요.

```
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill security-threat-model -y
# 에이전트에게: "이 저장소의 위협 모델을 만들어 줘" → 질문에 답하기
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Python 3.14.7, uv 0.11.32, skills CLI 1.9.1, @playwright/cli 0.1.25, playwright 1.63.0 |
| 설치·첫 실행까지 | skills CLI 목록 3.39초, 설치 1.96초(playwright)·1.42초(보안 3개), skill-installer 설치 0.60초 |
| 하위 세션(동시, 각 1회) | playwright QA 439.7초·도구 29·토큰 116,251 / threat-model 133.0초 + 279.3초·도구 10 + 2·토큰 74,482 / 107,560 / best-practices 256.1초·도구 14·토큰 145,570 |
| 라이선스 · 스타 | 레포 라이선스 없음(스킬별: Apache-2.0 31, MIT 5, Figma Developer Terms 8) · ★ 29,317, 포크 2,086 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/openai-skills` (7.8MB) |
| 폴더 밖에 남은 것 | `~/Library/Caches/ms-playwright/daemon/ae866f618dd53f5a/`(빈 폴더, playwright-cli 세션), npm 캐시. 가짜 HOME(`work/openai-skills/home`, 9.5MB)에 npx 캐시와 설치된 스킬 1개 |

```
# 클론과 메타데이터
git clone --depth 1 https://github.com/openai/skills repos/openai-skills
gh api repos/openai/skills

# skills CLI (가짜 HOME, 텔레메트리 끔)
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add openai/skills --list
… npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
… npx -y skills@1.9.1 add openai/skills --agent claude-code \
  --skill security-best-practices --skill security-threat-model --skill security-ownership-map -y

# Codex 설치 스크립트 (가짜 CODEX_HOME)
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s list-skills.py
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s install-skill-from-github.py \
  --repo openai/skills --path skills/.curated/security-threat-model

# 형식 검사
uv run --with pyyaml==6.0.3 python -I .system/skill-creator/scripts/quick_validate.py <skill-dir>

# QA 실험대 (복사본, 배정 포트)
npm install --ignore-scripts -D playwright@1.63.0 @playwright/cli@0.1.25
npx vite --port 5281 --strictPort --host 127.0.0.1

# 위협 모델 다이어그램 렌더
uv run --with playwright==1.63.0 python -I tools/capture.py html mermaid/tm.html shots/tm-mermaid.png --selector "#d"
```
