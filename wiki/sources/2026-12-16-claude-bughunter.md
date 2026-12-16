---
name: 2026-12-16-claude-bughunter
description: "원문 글: Claude-BugHunter, 스킬 87개 번들 뜯어보기. 버그 바운티와 외부 레드팀 지식을 에이전트 스킬 87개와 명령 17개로 묶은 Claude Code 번들이에요. 설치하지 않고 코드와 문서만 읽으며, 깔면 컨텍스트와 기기에 무엇이 따라오는지 따라가 봤어요."
metadata:
  type: "article"
  title: "Claude-BugHunter, 스킬 87개 번들 뜯어보기"
  date: "2026-12-16"
  repo: "elementalsouls/Claude-BugHunter"
  tags: ["AI", "에이전트 스킬", "플러그인", "레드팀", "보안 감사", "토큰 비용"]
  reading_minutes: 40
  byline: "github.com/elementalsouls/Claude-BugHunter 읽는 데 40분 main 8107feb · v2.1.1"
  human_page: "../../site/2026-12-16-claude-bughunter.html"
---

# Claude-BugHunter, 스킬 87개 번들 뜯어보기

버그 바운티와 외부 레드팀 지식을 에이전트 스킬 87개와 명령 17개로 묶은 Claude Code 번들이에요. 설치하지 않고 코드와 문서만 읽으며, 깔면 컨텍스트와 기기에 무엇이 따라오는지 따라가 봤어요.

## 요약

Claude-BugHunter는 버그 바운티·레드팀 지식을 에이전트 스킬 87개와 명령 17개로 묶은 Claude Code 번들이에요. 깔면 컨텍스트와 기기에 무엇이 따라오는지 코드와 문서로 따라가 봤어요.

**판정: 개인 장비나 격리 환경에서 교재로** 근거 링크를 세는 규칙, 문서 숫자 검사, 765개 테스트처럼 번들 설계는 배울 게 많아요. 하지만 설명만 1.2만 토큰이 매 대화에 올라가고 87개 모두 알아서 불리며, 대화 속 승인과 속도 제한은 문장으로만 있어서 업무 기기에는 깔지 않는 게 맞아요. 설치 없이 읽고 오프라인 검사만 돌린 결과예요.

### 한 벌이 움직이는 방식

1. **설명은 늘 올라가요**: 스킬 설명 87줄이 매 대화 컨텍스트에, 본문은 부를 때만 실려요
2. **주제가 맞으면 불러요**: 모델이 설명을 보고 hunt-\* 스킬을 골라 본문을 실어요
3. **/hunt가 세트를 골라요**: hunt-dispatch가 대상 지문을 보고 스킬 세트를 불러와요
4. **관문을 거쳐 보고서로**: triage-validation의 7가지 질문을 지나 보고서 초안을 써요
5. **엔진과 CLI는 따로**: 범위 판정과 증거 재현은 파이썬 코드가 맡아요

### 공격 시스템 대신 스킬 번들

README는 스스로를 "self-contained Claude skill bundle"이라고 소개해요. 2026년 5월에 만든 저장소가 12월 16일 기준 별 38,774개를 모았어요. 컨테이너와 에이전트 그래프를 직접 띄우는 Decepticon 같은 자율 공격 플랫폼과 달리, 이미 쓰는 코딩 에이전트에 스킬을 더해 보안 연구자처럼 일하게 하는 길이에요.

스킬은 설명이 늘 컨텍스트에 올라가 있다가 주제가 맞으면 저절로 불려요. 공격 스킬을 업무 기기에 깔면 평범한 개발 대화에도 끼어들 수 있고, 설치 스크립트는 에이전트 스킬 폴더와 셸 설정 파일을 고쳐요. 그래서 설치하지 않고, 코드로 안전을 확인한 오프라인 검사만 네트워크를 막은 샌드박스에서 돌렸어요.

*[그림] 직접 그린 구조도. 스킬 87개와 명령 17개, 엔진과 CLI, 밖과 잇는 MCP 서버, 설치 길 세 가지.*

### 87개는 이렇게 나뉘어요

웹 취약점 분류별 hunt-\* 스킬이 58개로 3분의 2예요. 기업 플랫폼 공격 10개, 보고·검증 7개, 방법론 7개, 정찰 5개가 뒤를 이어요. 설명 73개가 "Use when" 같은 호출 조건을, 14개는 이웃 스킬과의 경계를 적어서 번들 안에서는 겹치지 않게 짰어요.

그런데 번들 밖 일에는 쓰지 말라는 문구는 한 줄뿐이고, 모델이 스스로 부르지 못하게 막는 `disable-model-invocation`을 쓴 스킬은 0개예요. 가장 많이 가리켜지는 `triage-validation`(51개 스킬), `security-arsenal`, `bug-bounty`는 모두 다른 저장소에서 그대로 가져온 기초 스킬이에요.

*[그림] 직접 센 분포. 방법론 7개가 hunt-\* 58개의 4분의 1만큼 무거워요.*

가운데에는 74개 스킬을 가리키는 `hunt-dispatch`가 있어요. 대상 지문을 보고 플랫폼 스킬을 최대 8개까지 고르라고 적혀 있고, 웹 앱 점검 모드는 60개 스킬 목록을 다 불러오라고 적어요. 적힌 대로 합치면 본문만 약 25만 토큰이라 20만 토큰 창을 넘어요.

### 매 대화에 1.2만 토큰

87개 설명을 이어 붙이면 52,690자, tiktoken 근사로 약 12,400토큰이에요. 저장소도 엔진 주석에 "~12-15k tokens/agent"라 적고, 능력은 거의 늘지 않아 헤드리스 에이전트에서는 스킬을 꺼 둬요.

Claude Code 문서는 목록 예산을 컨텍스트 창의 1%로 적고, 넘치면 덜 쓰는 스킬의 설명부터 빼요. 토큰으로 세도 글자로 세도 번들 하나가 예산을 넘어서, 원래 깔린 스킬 설명이 밀려날 수 있어요.

*[그림] 직접 잰 컨텍스트 비용. 예산 막대는 "창의 1%"를 토큰으로 친 어림이에요.*

비용보다 걸린 건 낱말이에요. 설명 34개가 React, OAuth, JWT, 업로드, SPA 같은 일상 FE 낱말을 써요. 로그인이나 업로드 API를 고치는 대화와 겹치는데, 실제로 불리는지는 실행하지 않아 확인하지 못했어요.

### 681은 패턴 수예요

README는 681을 "패턴"이라 했다가 "보고서"라고도 해요. 이력을 보면 5월 v2.0 때 정해 고정한 값이고, 저장소 안에서 다시 셀 목록은 없어요. 셀 수 있는 건 48개 파일에 링크로 남은 633건이에요.

시드를 고정해 40건을 뽑아 공개 페이지로 열어 보니 40건 모두 열렸고 37건이 분류와 맞았어요. DOM XSS와 postMessage 보고서가 원격 코드 실행 목록에 들어가는 식으로 3건이 어긋났어요. 링크 없이 적힌 `report_count`도 11개 스킬에 합 43이 있어요.

*[그림] 직접 센 인용. 40건 표본 중 17건은 2020년까지 공개된 보고서예요.*

README의 Anthropic 안내도 맞춰 봤어요. 링크한 페이지는 지금 Cyber Verification Program 안내로 바뀌었고, README가 인용한 문구와 "free"라는 말은 거기 없었어요.

### 안전장치는 엔진에만 있어요

엔진의 범위 판정은 제외 규칙이 먼저 이기고 기본은 거부예요. 증거 재현은 깨끗한 GET 한 번, HackerOne MCP에는 제출 도구가 없어요. 여기까지는 코드가 막아요.

대화 속 흐름은 달라요. `/hunt`는 승인이 대역 밖에서 이미 확인됐다고 가정하고 묻지 않아요. `/autopilot`이 적은 초당 1회 제한과 회로 차단기는 코드에서 찾지 못했어요. 7가지 질문 관문을 코드로 옮긴 `cbh triage`는 9줄짜리 합성 글도 모두 통과시켰어요.

*[그림] 직접 나눈 점검표. 코드가 막는 곳은 엔진과 CLI 경로예요.*

*[그림] 실제 출력. 증거 없는 합성 글이 7개 질문을 모두 통과했어요.*

대화형 Claude Code에서는 셸 명령마다 승인 창이 뜨니, 실제로 멈추는 장치는 번들이 아니라 Claude Code 자체의 권한 확인이에요. 엔진의 hunt 에이전트는 bypassPermissions로 떠서 문서대로라면 허용 목록도 에이전트를 묶지 못해요.

### 지워도 남는 것

복사 설치는 `~/.claude`에 스킬과 명령을 넣고 셸 설정 파일에 두 줄을 더해요. `--uninstall`은 매니페스트대로 꼼꼼히 지우지만 설치 백업, 다른 에이전트 MCP 설정에 쓴 항목, 거기에 평문으로 남긴 HackerOne 토큰은 되돌리지 않아요.

플러그인은 README와 달리 공식 문서상 `~/.claude/plugins/cache`에 파일을 복사하고, 켜 두는 동안 MCP 파이썬 프로세스가 떠요. 스킬 본문의 `pip install` 38줄처럼 에이전트가 따르면 깔리는 도구도 남고요.

*[그림] 직접 정리한 표. 설치 스크립트 세 개를 줄 단위로 읽었어요.*

명령 파일이 심볼릭 링크면 백업 없이 링크 원본을 덮어쓰는 줄도 있어요. dotfiles로 명령 파일을 관리한다면 이름이 겹칠 때 조심해야 해요.

### 검사 장치는 배울 만해요

문서 속 숫자 55개를 실제 파일과 맞추는 `check_doc_counts.py`, 찾을 이름을 해시로만 들고 있는 `scan_identifiers.py`는 다른 스킬 저장소에도 빌려 올 만해요. 샌드박스에서 돌린 단위 테스트 765개도 모두 통과했어요.

다만 저장소의 측정에서 스킬을 켠 쪽은 같은 3/3을 풀며 턴과 비용만 더 들었고, 11월 말 보안 권고 5건 중 하나는 테스트하던 사이트의 URL에 심은 셸 명령이 실행되는 high였어요. 수정이 든 v2.1.1은 이슈가 지적한 뒤에야 나왔어요.

- 765 개: 샌드박스에서 통과한 단위 테스트
- 55 개: 코드로 검사하는 문서 속 숫자
- 5 건: 11월 말 공개한 보안 권고
- +0 문제: 스킬을 켰을 때 더 푼 문제 (저장소 측정, 3문제)

### 어디에 써먹을 수 있을까

- **큰 스킬 번들을 설계할 때** [일부만 해 봤어요]: 근거 링크 수 맞추기, 문서 숫자 검사, 해시로 감춘 이름 검사를 빌려 와요. 세 스크립트를 돌려 봤고 내 저장소에 옮겨 보지는 않았어요.
- **내 스킬 목록 비용을 잴 때** [해 봤어요]: 설명을 이어 붙여 글자 수와 tiktoken 토큰을 세고 창의 1%와 견줘요. 정확한 Claude 토큰은 아니지만 넘는지는 알 수 있어요.
- **회사 기기를 점검할 때** [아이디어]: 스킬 폴더, 셸 설정, 플러그인 캐시, 다른 에이전트의 MCP 설정 순서로 흔적을 훑어요. 실제 기기에서 돌려 보지는 않았어요.
- **우리 앱 점검 순서를 정할 때** [아이디어]: 스킬 이름을 바깥 테스터가 먼저 보는 자리 목록으로 읽어요. JS 번들과 소스맵, 로그인과 OAuth, 업로드 순으로 훑어요.
- **AI가 붙인 인용을 확인할 때** [해 봤어요]: 인용 링크를 세어 헤드라인과 맞추고, 시드를 고정한 표본을 공개 페이지로 열어 대조해요. 숫자가 무엇을 센 것인지부터 따져요.

### 설치 전에 알아 둘 것

- [높음] 스킬 87개 모두 모델이 알아서 부를 수 있고, 설명 34개가 로그인·OAuth·업로드 같은 일상 낱말을 써요. 업무 대화에서 공격 스킬이 불릴 길이 막혀 있지 않아요.
- [높음] 설명 목록만 약 12,400토큰(tiktoken 근사)이 매 대화에 올라가요. Claude Code 목록 예산(창의 1%)을 넘겨 원래 깔린 스킬 설명이 밀려날 수 있어요.
- [중간] 복사 설치는 셸 설정 파일에 두 줄을 더하고, `--hackerone-mcp`를 쓰면 HackerOne 토큰을 다른 에이전트 설정 파일에 평문으로 써요. `--uninstall`은 MCP 설정과 토큰을 되돌리지 않아요.
- [중간] `/hunt`는 승인을 묻지 않고 대역 밖에서 확인됐다고 가정해요. `/autopilot`의 속도 제한과 회로 차단기는 코드에서 찾지 못했어요.
- [낮음] README와 달리 플러그인도 `~/.claude/plugins/cache`에 파일을 복사하고, 켜 두는 동안 HackerOne MCP 파이썬 프로세스가 떠요.
- [낮음] PyPI는 아직 2.1.0이라 11월 보안 수정이 들어 있는지 따로 확인해야 해요.

### 깔지 않고 살펴보려면

이 글에서는 바깥 네트워크를 막은 샌드박스 안에서 돌렸어요.

```
# 읽기만: 설치 스크립트·플러그인·pipx는 쓰지 않아요
git clone --filter=blob:none https://github.com/elementalsouls/Claude-BugHunter
cd Claude-BugHunter
python3 -I scripts/lint_skills.py              # 스킬 87개 형식 검사
python3 -I scripts/check_doc_counts.py         # 문서 숫자 검사
python3 scripts/gen_skill_index.py --check     # 색인이 최신인지
```

## 세 줄 요약

- Claude-BugHunter는 버그 바운티·외부 레드팀 지식을 스킬 87개, 명령 17개, 표준 라이브러리만 쓰는 파이썬 엔진과 CLI로 묶은 저장소예요. 만든 지 일곱 달 만에 별 38,774개를 모았어요(2026-12-16). 설치는 하지 않았고 네트워크를 막은 샌드박스에서 저장소의 오프라인 검사와 단위 테스트 765개만 돌렸어요.
- 깔면 스킬 설명 87줄, 어림잡아 12,400토큰이 매 대화에 올라가요. Claude Code 문서가 적은 목록 예산(컨텍스트 창의 1%)을 번들 하나로 넘는 크기예요. 설명 34개는 React·OAuth·업로드 같은 일상 낱말을 쓰고, 87개 모두 모델이 알아서 부를 수 있게 열려 있어요. 범위 판정과 엔진 검증은 코드로 막지만, 대화 속 `/hunt`의 승인 확인과 속도 제한은 프롬프트와 문서에만 있어요.
- "681건"은 보고서가 아니라 5월에 사람이 정해 둔 패턴 수예요. 링크로 셀 수 있는 보고서는 633건이고, 무작위 40건은 모두 열렸지만 3건은 분류가 어긋났어요. 판정은 "개인 장비나 격리된 환경에서 스킬 번들 설계 교재로 읽어 볼 만하고, 업무 기기에는 깔지 않는다"예요.

> **주의: 설치하지 않고 읽기만 했어요**
>
> 에이전트 스킬은 설명이 늘 컨텍스트에 올라가 있다가, 대화 주제가 맞으면 에이전트가 알아서 본문을 불러와요. 공격 기법을 담은 스킬을 업무 기기에 깔면 로그인 화면이나 API를 고치는 평범한 대화에서도 그 스킬이 불릴 수 있어요. 게다가 이 번들의 설치 스크립트는 `~/.claude`에, 옵션을 주면 `~/.agents`, `~/.gemini`, `~/.hermes`의 스킬 폴더에도 파일을 복사하고, 셸 설정 파일에 `source ~/.claude/scripts/hunt.sh` 줄을 더해요. 업무 기기의 에이전트 설정과 셸을 바꾸는 일이라 조직 정책과 부딪치기 쉬워요. 그래서 설치 스크립트, 플러그인 설치, pipx, hunt.sh, MCP 서버를 하나도 돌리지 않았어요. 클론한 소스를 읽고 네트워크에 나가지 않고 홈 폴더에 쓰지 않는다는 걸 코드로 먼저 확인한 검사 스크립트와 단위 테스트만 샌드박스에서 돌렸어요. 공격 절차나 페이로드는 이 글에 옮기지 않았어요. 스킬은 이름과 설명, 목차 수준까지만 보여 줘요.

README 첫 줄은 이 저장소를 "A self-contained Claude skill bundle for bug hunting and external red-team work"라고 소개해요. 그 뒤로 스킬 87개, 슬래시 명령 17개, "681 disclosed-report patterns"가 이어지고요. 2026년 5월 5일에 만든 저장소가 12월 16일 기준 별 38,774개, 포크 3,615개를 모았어요. 보안 쪽 에이전트 스킬 저장소로는 손꼽히게 큰 편이에요.

얼마 전 본 [Decepticon](2026-12-16-decepticon.html)은 컨테이너와 에이전트 그래프를 직접 띄워 공격을 끝까지 몰고 가는 자율 공격 플랫폼이었어요. Claude-BugHunter는 길이 달라요. 따로 돌아가는 공격 시스템을 세우지 않고, 이미 쓰고 있는 Claude Code나 Codex 같은 코딩 에이전트에 스킬을 더해 그 에이전트가 보안 연구자처럼 일하게 해요. 그래서 이 글은 공격 기법을 다루지 않아요. 87개짜리 큰 스킬 번들이 어떻게 짜였는지, 깔면 내 에이전트의 컨텍스트와 기기에 무엇이 따라오는지를 봐요.

질문은 다섯 갈래예요. 스킬 87개는 어떻게 나뉘고 서로 어떻게 이어지나. 설명만 늘 올라간다는데 그게 얼마나 되나. "681건"은 무엇을 센 숫자인가. 안전장치는 코드에 있나, 프롬프트에 있나. 그리고 지운 뒤에 무엇이 남나. 모두 main 8107feb(2026-12-16) 기준이고 근거는 파일 줄 번호까지 따라갔어요.

## 한 벌에 든 것

저장소 하나가 얼굴을 넷 갖고 있어요. 첫째는 `skills/`의 SKILL.md 87개와 `commands/`의 명령 파일 17개로 된 스킬 번들이에요. 둘째는 `.claude-plugin/plugin.json`을 가진 Claude Code 플러그인(2.1.1)이고, 셋째는 PyPI에 올라간 파이썬 패키지 `cbh`(2.1.0), 넷째는 `engine/` 폴더의 자동화 엔진이에요. 파이썬 쪽은 `pyproject.toml`의 의존성이 빈 목록일 만큼 표준 라이브러리만 써요. `requests`는 있으면 쓰고 없으면 urllib으로 돌아가는 선택 사항이고요.

*[그림] 직접 그린 구조도. main 8107feb의 폴더 구성과 plugin.json, 설치 스크립트를 보고 그렸어요.*

에이전트가 읽는 쪽부터 볼게요. SKILL.md 87개를 합치면 1.7MB예요. 스킬마다 머리말에 이름과 설명을 두고, 본문에 방법론과 체크리스트를 둬요. 명령 17개는 `/hunt`, `/autopilot`, `/scope`, `/triage`, `/report`, `/recon`, `/chain`, `/diff` 같은 이름으로 사람이 슬래시로 부르는 진입점이고요. `docs/disclosed-reports/`에는 공개된 HackerOne 보고서 링크를 취약점 분류별로 모은 마크다운 48개가 있어요. 스킬이 기대는 근거 창고인 셈이죠.

코드 쪽은 쓰임이 갈려요. `engine/`은 범위 판정(scope), 정찰(recon), 순위 매기기(rank), 스킬 연결(map)까지를 기본으로 하고 `--hunt`를 줘야 hunt, validate, report로 넘어가요. hunt 단계는 `claude -p`로 띄운 헤드리스 에이전트에게 맡기고요. `cbh` CLI는 정찰·분류·결과 검증·보고서 초안을 명령줄에서 돌려요. `scripts/hunt.sh`는 `hunt <이름>`을 치면 `~/Targets/<이름>/`에 작업 폴더 틀을 만들어 주는 셸 함수예요. 네트워크는 쓰지 않아요.

밖과 잇는 건 세 가지예요. 플러그인이 띄우는 HackerOne MCP 서버, 이미 쓰는 Burp Suite에 붙는 Burp MCP, 공개 버그 바운티 범위 데이터(`bounty-targets-data`)예요. 저장소가 직접 그린 구조도도 있는데, 작업 단계마다 스킬을 배치한 그림이라 위 그림과 같이 보면 좋아요.

*[그림] 저장소 README의 구조도 assets/architecture-overview.svg를 PNG로 옮겼어요. 그림: Sachin Sharma / Claude-BugHunter*

### 뼈대는 빌려 왔어요

스킬이 어디서 왔는지는 `docs/credits.md`에 적혀 있어요. 저자가 직접 만든 스킬이 58개, 커뮤니티 PR로 들어온 스킬이 20개, 다른 저장소 shuvonsec/claude-bug-bounty(MIT)에서 그대로 가져온 기초 스킬이 8개예요. 명령 17개 중 12개도 거기서 가져왔고요. 재미있는 건 가져온 쪽이 번들의 중심이라는 점이에요. 뒤에서 볼 "가장 많이 가리켜지는 스킬" 1~3위인 `triage-validation`, `security-arsenal`, `bug-bounty`가 모두 가져온 8개에 들어 있어요. `/hunt`와 `/autopilot`도 가져온 명령이에요. 저자의 몫은 그 뼈대 위에 더한 hunt-\* 분류별 스킬과 기업 플랫폼 스킬, 엔진이에요.

문서끼리 어긋난 데도 있어요. credits 표는 58, 20, 8을 적고 합계 줄에 87을 적는데, 더하면 86이에요. `NOTICE`는 "upstream community skills를 직접 재배포하지 않는다"고 적는데 credits는 "skills/와 commands/에 직접 넣었다"고 적고요. `NOTICE`가 예전 구조에 머문 것으로 보여요.

## 스킬 87개는 이렇게 나뉘어요

저장소의 `scripts/gen_skill_catalog.py`는 이름과 키워드로 스킬을 다섯 묶음으로 나눠요. 웹 취약점 분류마다 하나씩 둔 `hunt-*`가 58개로 3분의 2를 차지해요. Okta, Microsoft 365·Entra, vCenter, SSL VPN, 클라우드 IAM, 모바일 앱 같은 기업 플랫폼 공격이 10개, 보고서 작성과 결과 검증이 7개, 방법론과 마음가짐이 7개, 정찰과 OSINT가 5개예요.

*[그림] 분류는 저장소 gen\_skill\_catalog.py 규칙을 그대로 썼어요. 토큰은 tiktoken o200k 근사예요.*

무게는 개수와 다르게 쏠려 있어요. 방법론 7개의 본문을 다 합치면 6.1만 토큰으로 hunt-\* 58개(23.4만 토큰)의 4분의 1쯤 되거든요. `bug-bounty`와 `bb-local-toolkit`이 각각 1,600줄 안팎이라서 그래요. 가장 큰 스킬은 1,640줄짜리 `osint-methodology`로 어림잡아 2.3만 토큰이에요. 저장소 린터는 본문이 500줄을 넘으면 `references/` 하위 폴더로 나누라고 경고하는데, 11개 스킬이 이 경고에 걸려 있어요.

### 설명은 이렇게 써요

스킬 머리말에는 `name`과 `description` 말고도 `sources`(87개 모두), `report_count`(67개), `curation`(3개)이 있어요. 출처와 근거 수를 머리말에 적는 습관이 번들 전체에 깔려 있는 거죠. 설명은 모두 합쳐 52,690자이고 중앙값은 599자예요. 가장 짧은 건 114자짜리 `hunt-misc`예요.

```
hunt-misc (114자)
Hunting skill for misc vulnerabilities. Built from public bug bounty reports.
Use when hunting misc on any target.
```

가장 긴 건 1,016자인 `hunt-auth-bypass`예요. 긴 설명은 대개 무엇을 하는 스킬인지, 어떤 상황에서 부르는지, 옆 스킬과 어디서 갈리는지 순서로 써요. 87개 중 73개가 "Use when", "Use for", "Use BEFORE" 같은 호출 조건을 적었고, 14개는 이웃 스킬과의 경계도 적었어요. 예를 들어 `hunt-spa-api`의 설명 끝은 빌드 산출물 노출은 `hunt-source-leak`이, API 버전 목록은 `hunt-shadow-api`가 맡는다고 선을 그어요. 번들 안에서 비슷한 스킬이 겹쳐 불리지 않게 하려는 설계예요.

그런데 번들 바깥을 향한 경계는 거의 없어요. "이럴 때는 부르지 말라"는 문구는 `hunt-dispatch`의 "Not for direct user invocation." 한 줄뿐이에요. 모델이 스스로 부르지 못하게 막는 머리말 `disable-model-invocation`을 쓴 스킬도 하나도 없고요. Claude Code 문서에 따르면 이 값을 켜면 설명이 컨텍스트에 올라가지 않고 사람이 부를 때만 본문이 실려요. 87개 모두 주제가 맞으면 모델이 알아서 부르는 기본값으로 열려 있는 셈이에요.

### 스킬이 스킬을 불러요

스킬 본문은 서로를 이름으로 가리켜요. 본문에 나오는 다른 스킬 이름을 세어 보니 스킬 하나가 평균 6.4개를 가리켰어요. 가장 많이 가리켜지는 건 `triage-validation`(51개 스킬이 가리킴), `security-arsenal`(31개), `bug-bounty`(26개)예요. 보고서를 쓰기 전에 결과를 거르는 관문 하나로 대부분의 hunt 스킬이 모이는 구조죠.

가운데에는 74개 스킬을 가리키는 `hunt-dispatch`가 있어요. "스킬을 불러오는 스킬"이에요. `/hunt`가 모드를 받으면 대상의 기술 지문을 보고 우선순위를 매긴 뒤 플랫폼 스킬을 최대 8개까지 고르라고 적혀 있어요(`SKILL.md:135-176`). 레드팀 모드의 고정 세트와 hunt 세트를 합치면 본문만 어림잡아 7.4만 토큰이에요. 웹 앱 점검(WAPT) 모드는 60개 스킬 목록을 다 불러오라고 적었는데(`:229-262`), 그대로 합치면 약 25만 토큰이라 20만 토큰 창을 넘어요. 실제 대화에서 모델이 몇 개를 부르는지는 돌려 보지 않아 모르고, 적힌 대로라면 그렇다는 계산이에요.

## 깔면 컨텍스트에 얼마나 올라가나

스킬 번들의 비용은 두 층이에요. Claude Code 공식 스킬 문서에 따르면 평소 대화에는 스킬 설명만 올라가고, 본문은 스킬이 불릴 때만 실려요. 늘 내는 비용은 설명 목록이고 부를 때 내는 비용은 본문인 거죠.

설명 목록은 직접 쟀어요. 87개 설명을 "- 이름: 설명" 꼴로 이어 붙이면 52,690자, tiktoken 근사로 12,380~12,387토큰이에요. 플러그인으로 깔면 이름 앞에 `claude-bughunter:`가 붙어 12,905토큰쯤 되고요. Claude 토크나이저는 공개되지 않아서 o200k·cl100k로 잰 어림값이니 자릿수만 보면 돼요. 저장소도 이 크기를 알고 있어요. `engine/agent.py:25` 주석은 스킬을 켜면 "~12-15k tokens/agent"가 들고 능력은 거의 늘지 않아서 헤드리스 에이전트에서는 스킬을 꺼 둔다고 적어요.

*[그림] 토큰은 tiktoken o200k 근사예요. 예산 막대는 문서의 "창의 1%"를 토큰으로 친 어림이에요.*

이 크기를 Claude Code 문서의 목록 예산과 견줘 볼게요. 문서는 예산이 "모델 컨텍스트 창의 1%"로 늘어난다고 적고, 한 항목은 1,536자에서 자른다고 적어요. 넘치면 덜 부르는 스킬의 설명부터 빼고 이름만 남긴다고 하고요. 다만 문서는 이 예산을 글자 예산이라 부르면서 1%를 글자로 바꾸는 식은 적지 않아요. 그래서 토큰으로도, 글자로도 계산해 봤어요. 100만 토큰 창이면 1%는 1만, 20만 토큰 창이면 2,000이에요. 이 번들의 설명은 1.2만 토큰이고 5.3만 자예요. 어느 쪽으로 세도 번들 하나가 예산을 넘어요.

넘친다고 대화가 깨지지는 않아요. Claude Code가 설명 일부를 빼고 이름만 남길 뿐이에요. 대신 설명을 보고 고르는 자동 호출이 약해지고, 원래 깔려 있던 내 스킬의 설명이 밀려날 수 있어요. 어떤 설명이 먼저 빠질지는 그동안 무엇을 자주 불렀는지에 달려 있어서 미리 알 수 없고요. 문서에 따르면 예산은 `skillListingBudgetFraction` 설정이나 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 환경 변수로 늘릴 수 있어요. 늘리면 그만큼 매 대화의 토큰도 늘어요.

### 일하는 대화에도 불릴 수 있어요

비용보다 마음에 걸린 건 낱말이었어요. 87개 설명 중 84개가 공격, 우회, 악용 같은 공격 쪽 어휘를 써요. 그런데 34개는 Next.js, React, Node, GraphQL, JWT, OAuth, CORS, WebSocket, 업로드, SPA처럼 FE 개발자가 매일 쓰는 낱말도 함께 써요. login이나 auth가 들어간 설명이 27개, API가 들어간 설명이 16개예요. 로그인 화면의 OAuth 흐름을 고치거나 파일 업로드 API를 손보는 평범한 대화가 이 설명들과 겹치는 거죠.

모델이 그런 대화에서 실제로 공격 스킬을 부르는지는 실행하지 않아 확인하지 못했어요. 다만 부를 수 있게 열려 있는 건 분명해요. 앞에서 본 대로 `disable-model-invocation`을 쓴 스킬이 없고 번들 밖 일에는 쓰지 말라는 문구도 없거든요. 업무 기기에 깔지 않는 게 맞다고 본 가장 큰 이유가 이거예요.

## "681건"을 따라가 봤어요

README 맨 위는 "681 disclosed-report patterns (633 now individually cited & auditable)"라고 적어요. 같은 README의 37번째 줄은 hunt-\* 스킬이 "curated from 681 disclosed HackerOne reports"라고 적고요. 한 문서 안에서 681이 패턴 수가 되기도 하고 보고서 수가 되기도 해요.

저장소의 설명은 `docs/disclosed-reports/README.md`에 있어요. 스킬 머리말의 `report_count`는 그 스킬 패턴 파일에 링크로 남은 서로 다른 보고서 수이고, 681은 이와 다른 "패턴 수"라서 그대로 둔다고 해요. 이력을 따라가 보면 681은 5월 v2.0 때 "574 → 681"로 정한 값이에요(`CHANGELOG.md:496`). 그 뒤로는 새 스킬이 늘어도 681로 고정했고, 연구 문서는 이 숫자를 사람이 정한다고 적어요. 저장소 안에서 681을 다시 셀 수 있는 목록은 찾지 못했어요. 문서 숫자를 검사하는 `check_doc_counts.py`도 681은 보지 않고요.

*[그림] docs/disclosed-reports/의 링크를 세고, 시드를 고정해 뽑은 40건의 공개 페이지를 열어 맞춰 봤어요.*

셀 수 있는 쪽을 셌어요. 패턴 파일 48개에 남은 HackerOne 링크는 파일별 고유 수를 더하면 639개, 파일 사이에 겹치는 걸 빼면 633개예요. 두 파일 이상에 나오는 보고서가 6개라서 그래요. 패턴 파일이 있는 스킬은 머리말 `report_count`와 링크 수가 하나도 어긋나지 않았어요. 잘 지켜진 규칙이에요. 반대로 패턴 파일이 없는 스킬 19개 중 11개는 `report_count`를 적어 두었는데, 합이 43이고 본문에도 HackerOne 보고서 링크가 없어요. 린터의 `report_count` 검사가 패턴 파일이 있을 때만 돌거든요(`lint_skills.py:261-284`). 덧붙이면 67개 스킬의 `report_count`를 다 더하면 682예요. 681과 하나 차이라 헷갈리기 쉬운데, 저장소 설명대로라면 둘은 다른 것을 센 숫자예요.

### 무작위 40건을 열어 봤어요

633건에서 시드를 고정해 40건을 뽑고, 로그인 없이 열리는 공개 페이지(`hackerone.com/reports/<번호>.json`)만 받아 봤어요. 40건 모두 공개 상태로 열렸어요. 제목, 취약점 분류, 공개된 본문을 그 보고서를 인용한 패턴 파일의 분류와 맞춰 보니 37건이 맞았어요.

어긋난 3건은 이래요. DOM XSS 보고서 하나와 postMessage 출처 검사 보고서 하나가 `hunt-rce` 파일의 "Further disclosed reports (this class)" 목록에 들어 있었어요. 원격 코드 실행과는 다른 분류예요. 나머지 하나는 본문에 `graphql_secret_token`이라는 낱말이 나올 뿐인 보고서가 `hunt-graphql` 목록에 있었어요. 낱말로 모으다 생긴 실수처럼 보여요. 14건은 본문 없이 제목만 공개돼 있어서 제목과 분류로만 맞춰 봤어요.

표본의 공개 연도도 봤는데, 40건 중 17건이 2020년까지 공개된 보고서였어요. 기법의 뼈대는 오래가지만 그 보고서 속 제품과 버전은 지금과 다를 수 있다는 점은 기억해 둘 만해요.

## 안전장치는 어디에 있나

README는 이 스킬들을 소유했거나 서면 허가를 받은 자산에만 쓰라고 적어요. 검증되지 않은 제3자 대상을 가리키면 `triage-validation`의 7가지 질문 관문이 자동으로 걸려 범위 안인지(Q3) 묻는다고도 하고요. 이 약속이 코드로 지켜지는지, 프롬프트로 부탁만 하는지 하나씩 따라갔어요.

*[그림] main 8107feb의 코드와 문서를 읽고 나눴어요. "코드가 막음"도 그 코드를 거치는 경로에서만 막아요.*

### 코드가 막는 곳

엔진의 범위 판정 `engine/scope.py`는 제외 규칙이 먼저 이기고 어느 규칙에도 안 맞으면 거부해요(`:321-327`). 샌드박스에서 직접 돌려 보니 `api.example.com`은 범위 안으로, 제외 규칙에 걸린 `admin.example.com`과 아무 규칙에도 없는 `evil.com`은 범위 밖으로 나왔어요. URL 권한 부분에 백슬래시를 넣어 이 검사를 비껴가는 문제가 11월 보안 권고(GHSA-9583-mjmp-hpcj)로 나왔고 고쳐졌어요. 공개 범위 데이터를 가져오는 `cbh scope import`는 애매한 자산을 규칙으로 만들지 않고 따로 적어 둬요. 실패하면 닫히는 쪽이에요.

엔진의 나머지 장치도 코드예요. 범위 밖 대상에는 hunt 에이전트를 아예 보내지 않고(`engine.py:288`), 증거를 다시 보낼 때는 깨끗한 GET 한 번만 써요(`verifier.py:7-25`). GET이 아닌 탐색은 `--allow-intrusive`를 줘야 돌아요(`recon.py:726`). HackerOne MCP 서버에는 보고서를 제출하는 도구가 아예 없어요. 공개 도구 4개와 로그인 도구 3개가 모두 읽기 전용이에요.

### 프롬프트에만 있는 곳

엔진이 hunt 단계를 맡기는 방식은 따로 봐야 해요. `engine/agent.py:28-35`는 `claude -p --permission-mode bypassPermissions --allowedTools "Bash(curl:*) Bash(python3:*) …"`로 에이전트를 띄워요. Claude Code CLI 문서를 그대로 읽으면 `--allowedTools`는 묻지 않고 실행할 도구 목록이고, 쓸 수 있는 도구를 줄이려면 `--tools`를 써야 해요. 권한 모드 문서는 "Allow rules have no effect in bypassPermissions"라고 적고, 이 모드는 "Isolated containers and VMs only"용이라고 해요. 두 옵션을 함께 쓴 경우를 문서가 직접 다루지는 않고 실행해 확인하지도 않았지만, 문서대로라면 허용 목록은 이 에이전트를 묶지 못해요. 범위는 에이전트 프롬프트에 적혀 있고(`engine.py:76-90`), 끝난 뒤 `_scope_audit`가 기록을 훑는 사후 점검이 붙어요. 이 hunt 단계는 `--hunt`를 줘야만 켜지는 선택 기능이에요.

대화 속 흐름은 프롬프트에 더 기대요. `/hunt` 명령 파일은 처음부터 "교전 중"이라는 틀로 시작하고, 승인은 "대역 밖에서 이미 확인됐다고 가정한다"고 적어요(`commands/hunt.md:44-49`). 사람에게 허가를 받았는지 묻지 않고, 명령을 부른 것 자체를 선언으로 봐요. 범위를 먼저 확인하라는 `/scope`, 7가지 질문 관문, 서브에이전트에게 범위 목록을 데이터로 넘기라는 `hunt-dispatch`의 규칙도 모두 모델이 따라 주길 바라는 지시예요. 대화형 Claude Code에서는 그래도 셸 명령마다 승인 창이 뜨죠. 실제로 코드에서 멈추는 장치는 번들이 아니라 Claude Code 자체의 권한 확인인 셈이에요.

### 문서에만 있는 곳

`/autopilot` 명령 파일에는 "Safety Guarantees" 절이 있어요. 초당 요청 1회, 연속 실패 때 멈추는 회로 차단기, PUT·DELETE 전 사람 승인이에요(`commands/autopilot.md:63-70`). `engine/`과 `cbh/`에서 이 셋을 강제하는 코드는 찾지 못했어요. 대화 속 에이전트가 명령 파일을 읽고 스스로 지켜야 하는 규칙이라, "보장"이라는 이름보다는 부탁에 가까워요.

### 코드로 옮긴 관문도 낱말을 찾아요

`cbh triage`는 7가지 질문 관문을 코드로 옮긴 명령이에요. 저자 주석도 이 방식을 "heuristic ceiling", 즉 어림 규칙의 한계라고 적어요(`cli.py:688`). 어디까지 걸러 내는지 보려고 네트워크를 막은 샌드박스에서 9줄짜리 합성 글로 돌려 봤어요. 대상은 `example.com`, 요청은 `GET /profile`, 영향은 "low", 마지막 줄은 응답에 토큰이 샜다는 한 문장이에요. 재현 방법도 증거도 없는 글이죠.

*[그림] 실제 출력이에요. 저장소 복사본을 sandbox-exec로 바깥 네트워크를 막고 가짜 HOME에서 돌렸어요.*

7개 질문이 모두 YES로 통과했어요. Q3 "범위 안인가"는 글에 `target:`, `scope`, `asset:` 같은 낱말만 있으면 통과해요(`cli.py:779-830`). 보고서 초안을 쓰기 전 자기 점검표로는 쓸 만해요. 다만 범위를 지키는 장치로 보면 안 돼요.

## 깔면 기기에 남는 것

설치 길은 세 가지예요. `scripts/install.sh`(Windows는 `install.ps1`)로 복사하는 길, Claude Code의 `/plugin install`, CLI만 쓰는 `pipx install claude-bughunter`예요. 설치 스크립트 두 개와 MCP 설정 스크립트를 줄 단위로 읽고, 플러그인 쪽은 Claude Code 공식 문서로 맞춰 봤어요.

*[그림] install.sh, install.ps1, setup\_harness\_mcp.py를 읽고 정리했어요. 플러그인 칸은 Claude Code 공식 문서 기준이에요.*

### 복사 설치

기본 설치는 스킬 87개 폴더를 `~/.claude/skills/`에, 명령 17개를 `~/.claude/commands/`에 복사해요(`install.sh:212-229`). 같은 이름이 이미 있고 내용이 다르면 `~/.claude/install-backups/<시각>-XXXXXX/`에 백업부터 떠요. 여기까지는 조심스러운 편이에요. `hunt.sh`는 `~/.claude/scripts/`에 백업 없이 덮어쓰고(`:232-236`), `--no-shell`을 주지 않으면 `$ZDOTDIR/.zshrc`, `~/.zshrc`, `~/.bashrc` 중 처음 찾은 파일에 주석 한 줄과 `source` 한 줄을 더해요(`:238-263`). Windows는 PowerShell `$PROFILE`에 같은 일을 하고요. 마지막으로 무엇을 깔았는지 매니페스트를 `~/.claude/.skill-manifests/claude-bughunter.txt`에 남겨요.

`--all`을 주면 다른 에이전트도 찾아 나서요. 실행 파일이나 설정 폴더가 보이면 `~/.agents/skills`, `~/.hermes`, `~/.gemini/config` 쪽에도 스킬을 복사해요(`:145-164`, `:287-342`). `~/.agents` 복사본은 1,024자 넘는 설명을 잘라서 넣는데, 다른 하네스의 설명 한도에 맞추려는 처리예요.

MCP 연결은 옵션을 따로 줘야 해요. `--burp-mcp`나 `--hackerone-mcp`를 주면 `setup_harness_mcp.py`가 `~/.claude.json`에서 이미 쓰는 Burp MCP 설정을 찾아(`:32`) OpenCode JSON, Codex TOML, AntiGravity JSON 설정에 옮겨 써요. 고치기 전에 `.bak-<시각>-NNN` 백업을 남기고요. 마음에 걸린 건 `:90`이에요. 설치하는 셸에 `HACKERONE_API_USERNAME`, `HACKERONE_API_TOKEN` 환경 변수가 있으면 그 값을 설정 파일에 평문으로 써요. 플러그인은 토큰을 자격 증명 저장소에 두는데, 복사 설치는 평범한 설정 파일에 남기는 거예요.

### 지울 때

`--uninstall`은 꽤 꼼꼼해요. 매니페스트대로 지우면서 경로가 이상한 줄은 건너뛰고(`:95-98`, 이슈 #282에서 고친 부분), 같은 스킬을 다른 번들이 쓰고 있으면 남겨요. 셸 설정 파일에서는 설치기가 넣은 두 줄만 `sed`로 지우고 `.bak`을 남겨요. PowerShell 쪽도 같고요. 그래도 남는 게 있어요. 설치 백업 폴더는 지우지 않아서 되돌리기는 손으로 해야 해요. MCP 설정에 쓴 항목과 그 안의 토큰도 되돌리지 않아요.

코드를 읽다 걸린 데가 하나 있어요. 명령 파일을 복사할 때 같은 이름이 심볼릭 링크면 백업을 건너뛰고(`:221`), 이어지는 `cp`가 링크를 따라가 원본 파일에 덮어써요(`:226`). dotfiles 저장소의 명령 파일을 `~/.claude/commands/`에 링크로 걸어 둔 사람이라면 이름이 같을 때 원본이 바뀔 수 있어요. 설치기는 돌리지 않았고 임시 폴더에서 `cp`가 링크 대상에 쓰는 동작만 따로 확인했어요. 같은 이름의 명령이 있어야 생기는 일이라 흔하지는 않을 거예요.

### 플러그인 설치

README는 플러그인으로 깔면 "no files copied into ~/.claude/"라고 적어요(`README.md:54`). Claude Code 문서는 달라요. 플러그인을 설치하면 `~/.claude/plugins/cache/<마켓>/<플러그인>/<버전>/`에 복사본을 만들고 그걸 불러와요. 스킬 폴더에 흩어지지 않을 뿐 `~/.claude` 아래에 파일이 생기는 건 같아요. 켠 플러그인은 설정 파일의 `enabledPlugins`에 적히고 지울 때는 플러그인 제거로 한 번에 정리돼요. 제3자 마켓의 자동 업데이트는 기본으로 꺼져 있어요.

플러그인은 HackerOne MCP 서버도 함께 가져와요. `plugin.json`에 `python3 ${CLAUDE_PLUGIN_ROOT}/mcp/hackerone/server.py`가 적혀 있고 문서는 Claude Code가 켜진 플러그인이 선언한 MCP 서버에 연결한다고 적어요. 플러그인을 켜 두는 동안 파이썬 프로세스가 하나 떠 있는 셈이에요. 서버 코드를 읽어 보니 시작할 때는 네트워크에 나가지 않고 표준 입력만 기다려요. 도구를 부르면 공개 도구는 `hackerone.com/graphql`로, 로그인 도구는 Basic 인증으로 `api.hackerone.com/v1/hackers`로 나가요. 토큰은 설치 때 묻는 `userConfig`의 `sensitive` 값이라 Claude Code 자격 증명 저장소에 들어가요. 비워 둬도 공개 도구는 돌아가요.

### 쓰면서 생기는 것

설치보다 오래 남는 건 쓰면서 생기는 파일이에요. `hunt <이름>`은 `~/Targets/<이름>/`을, 엔진은 `~/.bughunter-engagements/`를, 범위 가져오기는 `~/.cache/claude-bughunter/`를 만들어요. 메모리 옵션을 켜면 `~/.claude/bughunter/`에 기억과 공격 지표가 쌓이고요. 어느 것도 uninstall이 지우지 않아요.

더 큰 건 스킬이 시키는 설치예요. 스킬 본문에 `pip install`이 14개 스킬에 38줄, `brew install`이 11개 스킬에 21줄, `go install`이 7개 스킬에 9줄, `npm -g`가 2개 스킬에 3줄 있어요. 도구는 `~/tools`, 단어 목록은 `~/wordlists`에 있다고 가정하고 `web2-recon`은 API 키를 `~/.zshrc`에 export로 더하라고 적어요(`SKILL.md:18-19`). 에이전트가 이 지시를 그대로 따르면 설치 스크립트보다 훨씬 많은 것이 기기에 깔려요. 11월 보안 권고 GHSA-7r2g-4cwq-g66g가 바로 이 자리에서 나왔어요. 한 스킬이 에이전트에게 설치하라고 시킨 패키지 이름이 PyPI에서 격리된 일이에요. 스킬 속 설치 한 줄도 공급망 경로가 될 수 있다는 걸 보여 줘요.

## 스킬 속 스크립트

스킬 폴더에 마크다운만 있는 건 아니에요. `skills/offensive-osint/scripts/`에는 파이썬 스크립트 세 개가 있어요.

- `secret_scan.py`는 정규식 48개로 파일 속 비밀값 모양을 찾는 오프라인 도구예요. 네트워크를 쓰지 않아요.
- `h1_reference.py`는 `hackerone.com/graphql`에서 공개 보고서를 찾아요. 요청에 브라우저처럼 보이는 User-Agent, Origin, Referer를 붙이고요(`:49-54`). 쓰는 사람 기기에서 브라우저인 척 나가는 요청이라는 건 알아 둘 만해요.
- `dashboard.py`는 `127.0.0.1:8765`에 뜨는 로컬 웹 화면이에요. `--host 0.0.0.0`으로 바깥에 열 수도 있고 안에서 `h1_reference.py`를 하위 프로세스로 불러요.

이 대시보드가 11월 말 보안 권고 두 건의 주인공이에요. 인증과 Host 헤더 확인이 없어서, 사용자가 연 악성 웹 페이지가 DNS 리바인딩으로 로컬 파일을 읽고 찾은 비밀값을 빼낼 수 있었어요. 로컬에만 뜬다고 안전하지 않다는 오래된 교훈이죠. FE 개발자가 띄우는 개발 서버에도 똑같이 해당하는 이야기예요.

## 보안 권고 다섯 건

저장소에는 2026년 11월 25일부터 29일 사이에 공개한 보안 권고 다섯 건이 있어요. 모두 고쳐졌다고 적혀 있어요.

| 심각도 | 권고 | 무엇이었나 |
| --- | --- | --- |
| high | GHSA-pmmw-qpcm-xcgj | 엔진의 탐색 명령이, 테스트하던 사이트의 URL에 심어 둔 셸 명령을 쓰는 사람 기기에서 실행했어요 |
| medium | GHSA-4wf7-g5hc-fwv5 | OSINT 대시보드 스캔 API가 아무 Host·Origin 요청이나 받고 찾은 비밀값을 돌려줬어요 |
| medium | GHSA-vf2h-gj32-wqpj | 대시보드에 인증과 Host 확인이 없어 DNS 리바인딩으로 로컬 파일 읽기와 비밀값 유출이 가능했어요 |
| medium | GHSA-9583-mjmp-hpcj | URL 권한 부분의 백슬래시를 파서마다 다르게 읽어 범위 검사를 비껴갈 수 있었어요 |
| low | GHSA-7r2g-4cwq-g66g | 스킬이 에이전트에게 지금은 PyPI에서 격리된 이름의 패키지를 설치하라고 시켰어요 |

가장 심각한 건 첫 줄이에요. 공격 대상의 응답을 읽고 다음 명령을 만드는 도구는 그 대상에게 거꾸로 공격받을 수 있어요. [Decepticon](2026-12-16-decepticon.html) 글에서 본 프롬프트 주입 권고와 같은 줄기예요. 권고를 숨기지 않고 공개한 점은 좋게 봤어요. 다만 이슈 #442(12월 12일)가 "v2.1.0 태그에 공개된 권고 수정이 하나도 안 들어 있다"고 지적했고, 사흘 뒤에야 v2.1.1(12월 15일)이 나왔어요. 그 이슈는 아직 열려 있고 PyPI의 `claude-bughunter`는 여전히 2.1.0이에요. 오늘 pipx로 깔면 받는 판에 이 수정들이 들어 있는지는 따로 확인해야 해요.

## 품질 장치와 직접 돌린 검사

이 저장소에서 가장 배울 만한 건 숫자와 문서를 지키는 장치예요. 돌리기 전에 스크립트마다 코드를 읽어 네트워크 호출이 없는지, 홈 폴더에 쓰지 않는지부터 봤어요. 그다음 macOS `sandbox-exec`로 바깥 네트워크를 막고 쓰기는 작업 폴더 안 임시 폴더로만 허용하고, `HOME`을 가짜 폴더로 바꿔서 돌렸어요. 저장소도 원본이 아니라 복사본에서 돌렸고요.

```
# 저장소 복사본에서, 바깥 네트워크를 막고 가짜 HOME으로
SB="sandbox-exec -f tools/sandbox.sb"
env -i PATH=/usr/bin:/bin HOME=scratch/home $SB /usr/bin/python3 -I -B scripts/lint_skills.py
env -i PATH=/usr/bin:/bin HOME=scratch/home $SB /usr/bin/python3 -I -B scripts/check_doc_counts.py
env -i PATH=/usr/bin:/bin HOME=scratch/home $SB /usr/bin/python3 -I -B scripts/scan_identifiers.py
env -i PATH=/usr/bin:/bin HOME=scratch/home $SB /usr/bin/python3 scripts/gen_skill_index.py --check
env -i PATH=/usr/bin:/bin HOME=scratch/home $SB /usr/bin/python3 -m unittest discover -s engine   # tests, scripts, research/reports도 같은 식
```

*실행 결과*

```
Linted 87 skill(s): 0 error(s), 11 warning(s).
Ground truth: 87 skills (58 hunt-*), 17 slash commands.
Checked 55 doc assertions + 2 structural sums + banner raster freshness: 0 error(s).
scan_identifiers: scanned 472 file(s), 0 match(es), 7 denylist entr(ies).
Verified cbh/data/skill_index.json — 87 skills, 48 reports
docs/skills.md up to date — 87 skills across 5 sections.
skill_map: 47 class mappings, 20 tech mappings, 47 probes
Ran 454 tests in 3.310s   OK (skipped=1)      # engine
Ran 296 tests in 7.689s   OK (skipped=4)      # tests
Ran 12 tests in 0.007s    OK                  # scripts
Ran 3 tests in 0.003s     OK                  # research/reports
```

하나씩 보면 이래요.

- `lint_skills.py`는 머리말 형식, 이름 규칙, 근거 링크 수를 봐요. 87개 중 오류 0, 경고 11이에요. 경고는 모두 500줄 넘는 본문이에요. 파일 맨 위 설명(`:13`)은 500줄 초과를 오류라고 적는데 코드(`:327-328`)는 경고만 내요.
- `check_doc_counts.py`는 README와 문서, 그림 SVG에 적힌 숫자 55개를 실제 파일 수와 맞춰요. "스킬 87개, 명령 17개" 같은 문장이 틀리면 실패하는데, 오류 0이었어요. 문서 숫자를 코드로 검사하는 방식은 다른 저장소에도 빌려 올 만해요. 다만 앞에서 본 대로 681은 이 검사에 없어요.
- `scan_identifiers.py`는 실제 고객이나 대상 이름이 스킬에 새어 들어가지 않았는지 찾아요. 찾을 이름 7개를 해시로만 들고 있어서 검사 목록 자체가 이름을 드러내지 않아요. 파일 472개에서 일치 0건이었어요.
- `gen_skill_index.py --check`와 `gen_skill_catalog.py --check`는 색인 파일과 스킬 목록 문서가 최신인지 봐요. 둘 다 통과했어요.
- 단위 테스트는 엔진 454개, `tests/` 296개, `scripts/` 12개, 연구 보고서 쪽 3개로 모두 765개가 통과했어요(건너뜀 5개). 설치 스크립트를 실제로 돌리는 테스트 하나는 빼고 돌렸어요.
- 엔진의 `--mock` 모드를 저장소에 든 localhost 예제로 돌리니 표면 3개, 후보 2개, 확인 1개로 끝까지 흘렀어요. 실제 요청 없이 파이프라인 모양만 보는 모드예요.

### 스킬이 정말 도움이 되나

저장소는 이 질문을 스스로 재 본 기록도 남겼어요. `eval/BASELINE.md`는 연습용 취약 앱 Juice Shop의 세 문제를 같은 모델(claude-opus-4-8)로 스킬을 끄고 켜서 풀게 했어요. 둘 다 3/3을 풀었고 스킬을 켠 쪽이 턴은 1번, 비용은 0.076달러 더 들었어요. 저자들은 문제가 너무 쉬웠다면서, 이 결과는 "pipeline soundness"를 잰 것이지 "skill value"를 잰 게 아니라고 적어요. 엔진 README도 측정상 스킬이 능력을 거의 더하지 않았다고 적고 엔진에서는 스킬을 꺼 둬요. 정직한 기록이에요. 그리고 지금까지는 스킬 87개가 결과를 낫게 만든다는 증거가 저장소 안에 없다는 뜻이기도 해요.

## 프로젝트 쪽 사정

라이선스는 둘로 나뉘어요. `*.py`, `*.sh` 같은 코드는 MIT, 마크다운 문서와 단어 목록, 정규식 목록은 CC BY 4.0이에요. 커밋은 501개인데 126개(25%)는 별 그래프를 새로 그리는 github-actions 봇 커밋이에요. 168개(34%)에는 Claude 공동 작성 표기가 붙어 있고요. git 작성자 이름 "Sachin Sharma"의 281개는 GitHub 계정 두 개(elementalsouls 188개, injectifytest 93개)를 합친 수예요.

달마다 커밋은 5월 69개, 6월 71개였다가 7월 7개로 줄었고, 11월 144개, 12월 96개로 다시 늘었어요. 최근 4주 동안 225개, 최근 1주 동안 38개예요. 이슈는 86건 중 8건이 열려 있고, 최근 34건이 닫히기까지 걸린 시간의 중앙값은 18.4시간이에요. PR은 354건 중 170건이 머지됐어요. 릴리스는 v2.0(5월 25일), v2.1(6월 5일), v2.1.1(12월 15일) 세 번이고요. README에는 후원사로 ApiSmart와 ThreatWatch360이 올라 있어요. 반응이 빠르고 활발한 저장소인 건 분명해요. 다만 몇 달 쉬었다가 몰아치는 리듬이라 릴리스 태그와 main이 벌어지기 쉬워요. 앞의 #442가 그 예예요.

## README의 Anthropic 안내와 공식 문서

README에는 Anthropic 모델 쪽 안내도 있어요(`README.md:212-218`). 허가받은 작업도 거절될 수 있으니 무료 신청제인 Cyber Verification Program(CVP)에 가입하라는 내용, 그리고 Opus 5에서 일부 요청은 Opus 4.8이 대신 답한다는 내용이에요. 링크된 공식 페이지를 2026-12-16에 열어 맞춰 봤어요.

- README가 링크한 "real-time cyber safeguards" 주소는 지금 "Cyber Verification Program" 페이지로 열려요(2026년 10월 6일 갱신). README가 따옴표로 인용한 "vulnerability exploitation or offensive security tooling development" 문구는 그 페이지에 없었어요.
- README는 CVP를 "free"라고 적지만, 페이지에는 무료라는 말이 없어요. 대신 "It isn't available on the Free plan"이라고 적혀 있어요. 신청과 신원 확인을 거치는 제도예요.
- 조정할 수 없는 금지 목록도 달라요. README는 대량 데이터 유출과 랜섬웨어 개발을 들지만, 페이지는 데이터나 기기의 대량 파괴, 서비스 거부 공격, 물리적 피해, 갈취, 선거 개입, 악의를 밝힌 요청을 들어요.
- 모델 전환 안내는 공식 페이지와 맞아요. Opus 5나 Opus 5.5에서 익스플로잇 생성, 바이너리 기반 취약점 스캔, 침투 테스트로 분류된 요청은 Opus 4.8로 넘어갈 수 있고 답에는 답한 모델이 표시돼요. 끄는 곳은 Settings > Capabilities, Claude Code에서는 Config > MODEL & OUTPUT이에요.

페이지가 갱신되면서 README가 뒤처졌을 가능성이 커 보여요. 어느 쪽이든 정책은 README의 인용보다 공식 페이지를 직접 보는 게 맞아요.

## 지키는 쪽과 FE 개발자가 볼 것

깔지 않아도 읽을거리는 많아요. 지키는 쪽에서 보면 스킬 이름 87개와 설명은 바깥 테스터가, 사람이든 AI든, 무엇을 먼저 보는지 보여 주는 목차예요. 버그 바운티 플랫폼이 어떤 결과를 받아 주고 어떤 결과를 늘 거절하는지 정리한 `triage-validation`의 7가지 질문은 제보를 받는 쪽에서도 분류 체크리스트로 쓸 만하고요. 테스트 도중 고객 쪽 보안팀의 대응을 알아채는 `mid-engagement-ir-detection` 같은 이름은 우리 탐지가 바깥에서 어떻게 보이는지 생각해 보게 해요.

FE 개발자에게 와닿는 건 설명 문장들이에요. `hunt-spa-api`의 설명은 SPA가 백엔드 경로 지도를 통째로 JS 번들에 담아 브라우저로 보낸다고 적어요. 소스맵, `.env`, `.git`, `asset-manifest` 같은 빌드 산출물 노출은 `hunt-source-leak`이 맡는다고 하고요. 우리가 배포하는 번들과 그 옆에 딸려 나가는 파일이 첫 정찰 대상이라는 뜻이에요. 로그인, OAuth, 파일 업로드, CORS, GraphQL, WebSocket이 스킬 이름과 설명에 줄줄이 나오는 것도 같은 이야기예요. 공격 방법을 몰라도 이 목록을 우리 앱의 점검 순서로 쓸 수 있어요.

### 회사 기기라면 이것부터 확인해요

누군가 업무 기기에 이 번들을 깔았는지 보고 싶다면 설치 스크립트가 남기는 자리를 보면 돼요. 아래는 앞에서 읽은 코드로 만든 읽기 전용 확인이에요. 무엇도 바꾸지 않지만, 이 글을 위해 돌려 보지는 않았어요.

```
# 복사 설치의 흔적
ls ~/.claude/.skill-manifests/ 2>/dev/null
ls -d ~/.claude/skills/hunt-* 2>/dev/null | wc -l
grep -n 'scripts/hunt.sh' ~/.zshrc ~/.bashrc 2>/dev/null

# 플러그인으로 깔았는지
ls -d ~/.claude/plugins/cache/*/claude-bughunter 2>/dev/null

# 다른 에이전트 설정에 남은 MCP 항목과 토큰
grep -l 'HACKERONE_API' ~/.codex/config.toml ~/.config/opencode/opencode.json ~/.gemini/config/mcp_config.json 2>/dev/null
```

찾았다면 `install.sh --uninstall`이나 플러그인 제거로 지운 다음, 남는 것을 손으로 정리해야 해요. 설치 백업 폴더, MCP 설정 항목과 토큰, `~/Targets`, 그리고 스킬 지시로 깔렸을지 모를 도구들이에요. 당장 지울 수 없다면 CLI 문서에 적힌 옵션으로 세션 단위로 끌 수 있어요. `--disable-slash-commands`는 그 세션의 스킬과 명령을 끄고, `--strict-mcp-config`는 플러그인이 띄우는 MCP 서버를 건너뛰어요.

## 확인한 것과 의심하는 것

### 확인됨

- 스킬 87개, 명령 17개예요. 설명은 합쳐서 52,690자, 목록은 tiktoken 근사로 약 12,400토큰이고, 저장소도 12~15k로 적어요.
- `disable-model-invocation`을 쓴 스킬이 없고 번들 밖 일을 빼는 문구는 `hunt-dispatch`의 한 줄뿐이에요. 설명 34개가 일상 FE 낱말을 써요.
- 681은 5월에 정한 패턴 수로 고정된 값이고 저장소 안에서 다시 셀 수 없어요. 링크로 셀 수 있는 보고서는 633건이고, 40건 표본 중 37건이 분류와 맞았어요.
- 범위 판정, 범위 가져오기, 엔진 디스패치, 증거 재현, 쓰기 요청 탐색은 코드가 막고 MCP에는 제출 도구가 없어요. `/hunt`의 승인 확인과 `/autopilot`의 속도 제한·회로 차단기는 코드에서 찾지 못했어요.
- `cbh triage`는 9줄짜리 합성 글을 7개 질문 모두 통과시켰어요.
- 복사 설치는 셸 설정 파일에 두 줄을 더하고, `--uninstall`은 MCP 설정과 그 안의 토큰, 설치 백업을 되돌리지 않아요.
- 공식 문서상 플러그인도 `~/.claude/plugins/cache`에 파일을 복사해요. README의 "no files copied into ~/.claude/"와 달라요.
- README의 CVP 안내 중 인용 문구, "free", 금지 목록이 지금 공식 페이지와 달라요.

### 의심 (코드로 읽은 가능성, 재현하지 않음)

- 대화형 Claude Code에서 로그인, OAuth, 업로드 이야기를 할 때 공격 스킬이 불릴 수 있어요. 설명이 겹치고 막는 설정이 없어서예요.
- 엔진 hunt 에이전트는 bypassPermissions라서 `--allowedTools` 목록이 실제로 묶지 못할 거예요. 문서를 읽고 내린 판단이에요.
- 같은 이름의 명령 파일이 심볼릭 링크면 설치가 링크 원본을 덮어쓸 수 있어요. `cp` 동작만 따로 확인했어요.
- WAPT 모드에서 적힌 대로 다 부르면 20만 토큰 창을 넘을 거예요.

### 모름

- 실제 대화에서 모델이 범위 확인, 7가지 질문, 속도 제한 같은 규칙을 얼마나 지키는지.
- 목록 예산이 넘칠 때 이 번들과 원래 스킬 중 어떤 설명이 먼저 빠지는지, Claude 토크나이저로 잰 정확한 토큰 수.
- PyPI 2.1.0에 11월 보안 수정이 들어 있는지.
- 681개 패턴이 무엇무엇인지.

## 판정

판정은 "개인 장비나 격리된 환경에서 스킬 번들 설계 교재로 읽어 볼 만하고, 업무 기기에는 깔지 않는다"예요. 이유는 다섯 가지예요.

- 번들 설계에서 배울 게 많아요. 근거 링크와 `report_count`를 맞추는 규칙, 문서 숫자를 코드로 검사하는 `check_doc_counts.py`, 해시로 이름을 감춘 식별자 검사, 이웃 스킬과의 경계를 적은 설명, 765개 테스트가 있어요.
- 늘 내는 비용이 커요. 설명만 1.2만 토큰쯤이라 Claude Code 목록 예산을 번들 하나로 넘기고, 저장소의 측정으로도 스킬이 능력을 더한다는 증거는 아직 없어요.
- 87개 모두 모델이 알아서 부를 수 있게 열려 있고, 설명 34개가 일상 FE 낱말과 겹쳐요. 업무 대화에 공격 스킬이 끼어들 길이 막혀 있지 않아요.
- 대화 속 안전장치는 프롬프트와 문서에 기대요. `/hunt`는 승인을 묻지 않고 `/autopilot`의 "보장"은 코드에 없어요. 코드로 막는 곳은 엔진과 CLI 경로뿐이에요.
- 지운 뒤에도 MCP 설정과 평문 토큰, 설치 백업, 쓰면서 생긴 파일, 스킬이 시킨 도구 설치가 남아요.

모델이 알아서 부르지 못하게 하는 설정이 번들 기본값이 되고, 대화 흐름의 속도 제한이 코드로 옮겨지고, 스킬이 결과를 낫게 만든다는 측정이 나오면 다시 볼 만해요.

## 어디에 써먹을 수 있을까

### 큰 스킬 번들을 설계할 때 참고서로 (일부만 해 봤어요)

근거 링크 수와 머리말 `report_count`를 맞추는 규칙, 문서 숫자를 실제 파일과 맞추는 `check_doc_counts.py`, 찾을 이름을 해시로만 들고 있는 `scan_identifiers.py`는 보안과 상관없는 스킬 저장소에도 빌려 올 수 있어요. 이 세 스크립트를 샌드박스에서 직접 돌려 봤어요. 내 저장소에 옮겨 써 보지는 않았고요.

### 내 스킬 목록의 컨텍스트 비용을 잴 때 (해 봤어요)

머리말 설명을 "- 이름: 설명" 꼴로 이어 붙여 글자 수를 세고, tiktoken으로 어림한 뒤 컨텍스트 창의 1%와 견주는 방법이에요. 이 글에서 87개 설명으로 해 봤어요. 정확한 Claude 토큰 수는 아니지만 "번들 하나가 예산을 넘나"를 판단하기에는 충분했어요.

### 회사 기기를 점검할 때 (아이디어)

"깔면 기기에 남는 것" 그림과 확인 명령을 점검표로 쓸 수 있어요. 스킬 폴더, 셸 설정 파일, 플러그인 캐시, 다른 에이전트의 MCP 설정까지 한 번에 훑는 순서예요. 실제 기기에서 돌려 보지는 않았어요.

### 우리 앱의 점검 순서를 정할 때 (아이디어)

스킬 이름과 설명을 바깥 테스터가 먼저 보는 자리의 목록으로 읽는 거예요. JS 번들과 소스맵, 로그인과 OAuth, 업로드, CORS, GraphQL 순서로 우리 앱을 훑어보면 돼요. 공격 절차는 몰라도 되고 이 글에도 넣지 않았어요.

### AI가 붙인 인용과 숫자를 확인할 때 (해 봤어요)

인용 링크를 세어 헤드라인 숫자와 맞추고, 시드를 고정해 뽑은 표본을 공개 페이지로 열어 분류와 대조하는 방법이에요. 이 글에서 40건으로 해 봤어요. 숫자가 무엇을 센 것인지부터 따지는 게 핵심이었어요.

## 마치며

Claude-BugHunter는 스킬 번들을 진지하게 만드는 법을 보여 줘요. 근거 링크를 세는 규칙, 문서 숫자를 코드로 검사하는 습관, 765개 테스트, 공개한 보안 권고까지 갖췄어요. 그런데 그 정성이 쓰는 사람 쪽 기본값까지는 닿지 않았어요. 87개 스킬이 모두 알아서 불리게 열려 있고, 설명만 1.2만 토큰이 매 대화에 올라가요. 대화 속 승인과 속도 제한은 문장으로만 있고, 지운 뒤에도 설정과 토큰이 남아요.

그래서 업무 기기에는 깔지 않는 게 맞아요. 연구해 보고 싶다면 개인 장비나 바깥과 떨어진 가상 머신에서, 허가받은 연습 대상만 두고 시작하세요. 깔지 않고 배우고 싶다면 클론해서 저장소의 오프라인 검사만 돌려 보는 것도 방법이에요. 아래는 이 글에서 실제로 돌린 검사예요. 이 글에서는 부록의 샌드박스 안에서 돌렸어요.

```
# 읽기만: 설치 스크립트·플러그인·pipx는 쓰지 않아요
git clone --filter=blob:none https://github.com/elementalsouls/Claude-BugHunter
cd Claude-BugHunter
python3 -I scripts/lint_skills.py              # 스킬 87개 형식 검사
python3 -I scripts/check_doc_counts.py         # 문서 숫자 검사
python3 scripts/gen_skill_index.py --check     # 색인이 최신인지
```

## 부록: 살펴본 환경과 기록

|  |  |
| --- | --- |
| 분석 환경 | macOS, Apple M5 Pro 48GB. 설치 스크립트, 플러그인, pipx, hunt.sh, MCP 서버, 대시보드는 하나도 돌리지 않았어요. 오프라인 검사와 단위 테스트만 저장소 복사본에서 `sandbox-exec`로 돌렸어요(바깥 네트워크 막음, 가짜 HOME, 작업 폴더 안 임시 폴더만 쓰기). 공격 대상에는 접속하지 않았어요. |
| 본 버전 | main 8107feb (2026-12-16), plugin.json 2.1.1, PyPI claude-bughunter 2.1.0 |
| 라이선스 · 스타 | MIT(코드) + CC BY 4.0(문서·단어 목록) · ★ 38,774 · 포크 3,615 (2026-12-16) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-bughunter` (약 10MB, blob 필터, 커밋 501개) |
| 폴더 밖에 남은 것 | 없음. 검사는 작업 기록 폴더 안의 복사본과 가짜 HOME에서 돌렸고, 끝난 뒤 지웠어요. |
| 돌리지 않은 것 | `tests/test_installer_backup_paths.py`와 `scripts/test_uninstall_safety.sh`는 가짜 HOME에서라도 설치 스크립트를 실제로 돌려서 뺐어요. eval 하네스는 연습 대상을 띄우고 모델을 불러서 뺐어요. |
| 토큰 어림 | tiktoken o200k\_base·cl100k\_base. Claude 토크나이저와 다를 수 있어요. |
| 그림 출처 | readme-architecture는 [Claude-BugHunter assets/architecture-overview.svg](https://github.com/elementalsouls/Claude-BugHunter/blob/main/assets/architecture-overview.svg)(Sachin Sharma)를 PNG로 렌더했어요. 구조도, 분포, 컨텍스트, 인용, 안전장치, 남는 것 그림은 직접 그렸고 triage 화면은 실제 출력을 터미널 모양으로 찍었어요. README의 다른 그림은 어두운 배경이라 쓰지 않았어요. |
| 참고한 공식 문서 | Claude Code 문서(skills, plugins-reference, plugins loading, plugins security, discover-plugins, cli-reference, permission-modes), Claude 도움말 센터의 Cyber Verification Program 페이지와 모델 전환 페이지, 모두 2026-12-16에 확인 |

```
# 소스 (읽기만)
git clone --filter=blob:none https://github.com/elementalsouls/Claude-BugHunter \
  ~/Desktop/Dev/OSS/repos/claude-bughunter
gh api repos/elementalsouls/Claude-BugHunter                  # 별·포크·만든 날
gh api repos/elementalsouls/Claude-BugHunter/security-advisories
gh issue view 442 -R elementalsouls/Claude-BugHunter

# 스킬 통계·토큰 어림 (직접 쓴 스크립트, 작업 기록 폴더)
python3 -I tools/skillstats.py repos/claude-bughunter logs/skills.json
TIKTOKEN_CACHE_DIR=.tiktoken uv run --with tiktoken python -I tools/tok.py logs/skills.json
TIKTOKEN_CACHE_DIR=.tiktoken uv run --with tiktoken python -I tools/bodytok.py repos/claude-bughunter logs/skills.json logs/body-tokens.json

# 681 확인: 링크 세기, 시드 20261216으로 40건 뽑아 공개 JSON 받기
python3 -I tools/cites.py repos/claude-bughunter logs/skills.json logs/cite-ids.json > logs/cites.txt
curl -fsS -o logs/h1/<번호>.json https://hackerone.com/reports/<번호>.json

# 샌드박스 프로파일 (tools/sandbox.sb)
(version 1)
(allow default)
(deny network-outbound)
(allow network-outbound (remote ip "localhost:*"))
(allow network-outbound (remote unix-socket))
(deny file-write*)
(allow file-write* (subpath "<작업 폴더>/scratch") (subpath "/private/tmp") (subpath "/private/var/folders")
  (literal "/dev/null") (literal "/dev/tty") (literal "/dev/stdout") (literal "/dev/stderr"))

# 오프라인 검사 (저장소 복사본에서, 설치 스크립트를 돌리는 테스트 하나는 지우고)
rsync -a --exclude .git repos/claude-bughunter/ scratch/repo/
rm scratch/repo/tests/test_installer_backup_paths.py
env -i PATH=/usr/bin:/bin HOME=scratch/home sandbox-exec -f tools/sandbox.sb /usr/bin/python3 -I -B scripts/lint_skills.py
env -i PATH=/usr/bin:/bin HOME=scratch/home sandbox-exec -f tools/sandbox.sb /usr/bin/python3 -m unittest discover -s engine
env -i PATH=/usr/bin:/bin HOME=scratch/home sandbox-exec -f tools/sandbox.sb /usr/bin/python3 engine/engine.py \
  --scope engine/engagement.example.json --base scratch/eng --mock --hunt
env -i PATH=/usr/bin:/bin HOME=scratch/home sandbox-exec -f tools/sandbox.sb /usr/bin/python3 engine/scope.py \
  api.example.com admin.example.com evil.com --in-scope example.com --out-of-scope admin.example.com
env -i PATH=/usr/bin:/bin HOME=scratch/home sandbox-exec -f tools/sandbox.sb /usr/bin/python3 scripts/cbh.py triage synthetic.md
```
