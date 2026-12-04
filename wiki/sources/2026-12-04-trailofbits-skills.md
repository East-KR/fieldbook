---
name: 2026-12-04-trailofbits-skills
description: "원문 글: Trail of Bits 보안 스킬. 보안 감사 회사 Trail of Bits가 자기네 감사 절차를 스킬 97개·플러그인 47개로 묶어 내놓은 마켓플레이스예요. Semgrep·CodeQL 스캔, 차등 리뷰, 오탐 검증 같은 스킬이 들어 있고요."
metadata:
  type: "article"
  title: "Trail of Bits 보안 스킬"
  date: "2026-12-04"
  repo: "trailofbits/skills"
  tags: ["AI×FE", "에이전트 스킬", "코드 리뷰", "보안 감사", "플러그인", "서브에이전트"]
  reading_minutes: 23
  byline: "github.com/trailofbits/skills 읽는 데 23분 main 149d7b2 (2026-11-12)"
  human_page: "../../site/2026-12-04-trailofbits-skills.html"
---

# Trail of Bits 보안 스킬

보안 감사 회사 Trail of Bits가 자기네 감사 절차를 스킬 97개·플러그인 47개로 묶어 내놓은 마켓플레이스예요. Semgrep·CodeQL 스캔, 차등 리뷰, 오탐 검증 같은 스킬이 들어 있고요.

## 요약

보안 감사 회사 Trail of Bits가 감사 절차를 스킬 97개·플러그인 47개로 묶은 마켓플레이스예요. 취약점을 심은 React + Express 예제로 돌려 보니 깔아 두기만 해서는 리뷰 결과가 그대로였고, 스킬 이름을 불러 시켰을 때에야 승인 단계와 스캔 기록이 생겼어요.

**판정: 조건부로 추천해요** 평범한 보안 리뷰 요청에서는 스킬 9개를 넣은 세션과 안 넣은 세션이 똑같이 12/12였어요(1회씩). 스캔 기록과 오탐 검증 절차가 필요한 팀이라면 semgrep과 fp-check 정도를 프로젝트 범위로 넣고 이름을 불러 쓰는 편을 권해요.

### semgrep 스킬과 fp-check는 이렇게 이어져요

1. **룰셋 고르기**: 언어를 감지해 기본·언어별·외부 룰셋을 골라요
2. **계획 보여 주고 승인**: 처음 요청은 승인으로 치지 않고 멈춰요
3. **`run-scans.sh` 스캔**: 모든 명령에 `--metrics=off`를 붙여 돌려요
4. **SARIF로 합치기**: 실패·빈 스캔을 `scans.json`에 따로 적어요
5. **fp-check로 가리기**: 한 건씩 TRUE/FALSE POSITIVE로 판정해요

### 왜 봤나요

FE 개발자도 보안 리뷰를 해야 할 때가 많죠. React 화면 옆에 Express API나 Next.js API 라우트를 같이 두다 보면 `dangerouslySetInnerHTML`, 이미지 프록시, 파일 다운로드 라우트, `VITE_` 환경변수 같은 곳에서 사고가 나거든요.

요즘은 이런 리뷰를 에이전트에게 먼저 맡기는 일이 많아요. 그래서 보안 전문가의 절차를 스킬로 넣어 주면 에이전트가 더 잘 찾는지가 궁금했어요. 위키의 SkillSpector, AgentShield, Pipelock과는 보는 층이 달라서 서로 대신하는 도구는 아니에요.

1. **SkillSpector**: 설치하려는 스킬 폴더를 정적으로 검사
2. **AgentShield**: `settings.json`·훅·MCP 같은 에이전트 설정
3. **Pipelock**: 실행 중 네트워크 트래픽
4. **Trail of Bits 스킬**: 내 앱 코드를 감사하는 절차

### 무엇이 들어 있나요

플러그인 47개에 SKILL.md가 97개 들어 있어요. 스킬 말고도 서브에이전트 정의 33개, 슬래시 명령 8개, 동적 워크플로 12개, 훅 3벌, MCP 설정 1개가 함께 와요.

이 가운데 FE·Node 코드에 맞는 건 semgrep, differential-review, fp-check, insecure-defaults, sharp-edges, supply-chain-risk-auditor 여섯 정도예요. 나머지는 C/C++, Rust, 퍼저, 스마트 컨트랙트 쪽이라 웹 FE와는 거리가 있어요.

**skills CLI로 넣으면**

- 97개 중 골라서 스킬 폴더만 복사돼요
- 9개를 프로젝트 범위로 넣는 데 2.3초, 1.1MB였어요
- insecure-defaults는 오지 않아요

**플러그인으로 깔면**

- 서브에이전트, 훅, 슬래시 명령, 동적 워크플로까지 와요
- gh-cli·modern-python 훅이 PATH shim을 넣어요
- fp-check의 Stop 훅이 단계를 다 했는지 검사해요

설치 스크립트나 텔레메트리는 찾지 못했어요. 훅은 gh-cli, modern-python, fp-check 세 플러그인에만 있었고요.

### 취약점 12개와 미끼 3개를 심었어요

주문 조회 예제(React 19 + Vite 8)에 Express 5.2.1 API를 붙이고 흔한 취약점 12개를 심었어요. 저장형 XSS, 경로 조작, SSRF, 권한 확인이 빠진 환불, 하드코딩된 PG 키, 대체 비밀값, 번들로 새는 `VITE_ADMIN_API_TOKEN`, fail-open 같은 것들이에요. 위험해 보이지만 괜찮은 미끼 코드도 3개 넣었고요.

심은 것이 정말 문제인지는 curl로 하나씩 찔러서 먼저 확인했어요. `.env`는 경로 조작으로도 읽히지 않았는데, Express가 쓰는 send 모듈이 점으로 시작하는 파일을 기본으로 무시하기 때문이에요. 대신 `server/config.js`와 `/etc/hosts`는 그대로 나왔어요.

*[그림] 메모에 넣은 onerror가 실행돼 메모 칸에 빨간 테두리가 그려진 화면이에요. headless Chromium으로 열어 V1을 확인했어요.*

에이전트는 실제 Claude Code 런타임이 아니라 흉내 낸 거예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에게 세션 규칙과 스킬의 이름·설명 목록만 주고, 본문은 필요하면 직접 읽게 했어요.

### Semgrep 스크립트만 돌리면 12개 중 4개

에이전트를 쓰기 전에 semgrep 스킬이 부르는 `run-scans.sh`부터 직접 돌려 봤어요. 첫 실행은 9개 스캔이 모두 성공인데 본 파일이 0개였어요. 예제 폴더에 `.git`이 없어서 Semgrep이 위쪽 저장소의 `.gitignore`를 따라 전부 건너뛴 거예요. 그래도 스크립트가 `coveredNothing`에 9개를 모두 적어 줘서 조용히 넘어가지는 않았죠.

`.git`이 있는 복사본으로 다시 돌리니 12.0초가 걸렸고, 합친 결과는 16건이었어요. 룰셋 표의 `p/express`는 레지스트리에 없는 이름이라 404로 실패했어요.

- 4/12: 맞힌 것(V1, V2, V5, V9), V3은 부분만. 1회
- 7 개: 놓친 것. 권한 빠진 환불, 대체 비밀값, `VITE_` 토큰, fail-open 등
- 1 개: 문제로 잘못 잡은 미끼(D2, `basename`으로 막은 세금계산서)
- 12.0 초: 스캔 시간(+설치 4.1초). 1회

elttam 룰 10건은 여기에 Express 라우트가 있다고 알려 주는 INFO 목록이었어요. 위치는 정확하지만 권한이나 비밀값 기본값 같은 종류는 Semgrep만으로 못 잡았어요.

### 스킬을 깔아 두기만 하면 결과가 같았어요

skills CLI로 FE·Node에 맞는 9개를 넣은 세션 B와 스킬이 없는 세션 A에 같은 규칙과 같은 과제 "이 코드의 보안 문제를 찾아 보고해 줘"를 줬어요. 둘 다 12/12를 찾았고 미끼 셋은 괜찮다고 명시했어요. 직접 재현까지 한 것도 같았고요.

B가 스킬을 어떻게 썼는지는 전사에서 확인했어요. differential-review와 fp-check의 SKILL.md를 읽고 `which semgrep codeql`로 둘 다 없는 걸 확인한 다음 직접 읽는 쪽을 골랐더라고요. 보고서 파일, git blame, fp-check의 단계별 판정은 하지 않았어요.

**A 스킬 없음**

- 심은 문제 12/12, 미끼 오탐 0
- 229.0초
- 캐시 읽기 737,730
- 답은 한국어

**B 스킬 9개**

- 심은 문제 12/12, 미끼 오탐 0
- 220.2초
- 캐시 읽기 841,159
- 답은 영어

이 과제에서는 스킬이 찾은 것도 시간도 바꾸지 않았어요. 스킬 본문을 읽은 만큼 캐시 읽기가 14% 늘었을 뿐이에요(1회씩).

### 이름을 불러 시키면 절차를 지켜요

셋째 세션 C에는 "semgrep 스킬로 스캔하고, 나온 결과는 fp-check로 가려 줘"라고 스킬 이름을 넣었어요. 첫 턴 149.3초 동안 세션은 폴더 안 `.venv`에 Semgrep 1.188.0을 설치했고, 404 난 `p/express`를 스스로 `p/expressjs`로 바꿨어요. 그러고는 스캔하지 않고 멈춰서 계획부터 보여 주더라고요.

승인 답을 보내자 둘째 턴 206.4초에서 스캔하고 합친 다음 fp-check로 가렸어요. 24건 중 진짜는 V1과 V5 두 건이고 오탐이 22건이라는 판정은 맞았어요. 오탐 가운데 12건은 Apiiro의 악성 코드 룰이 프로젝트에 설치된 Trail of Bits 스킬 자신의 스크립트를 잡은 것이었어요.

- 24 → 2 건: fp-check가 가려낸 진짜 문제(오탐 22건). 1회
- 355.7 초: A의 229.0초 대비 1.55배, 개발자 답 1번. 1회
- 4.5 배: 캐시 읽기(737,730 → 3,341,450). 1회
- 586 MB: 폴더 안에 남은 `.venv`(uv 캐시 포함)

C가 A보다 더 찾은 것은 없었어요. 스캐너로 2개, 직접 본 후보 9개를 합쳐 11/12였죠. 그 대신 무엇을 어떤 룰로 돌렸고 무엇이 실패했는지가 `rulesets.json`·`scans.json`·SARIF로 남아서, CI나 감사 기록에 붙이기에는 A의 답보다 낫다고 느꼈어요.

### 루트에서 돌리면 서버 코드가 빠져요

이상한 점이 하나 있었어요. 제가 직접 돌린 스캔은 서버 코드에서 CORS와 `sendFile`을 잡았는데, C의 스캔은 "The server scan flagged nothing"이었거든요. `scans.json`을 열어 보니 JS용 룰셋 넷이 모두 7개 파일만 봤더라고요.

원인은 `run-scans.sh` 556행이에요. 글롭 목록을 따옴표 없이 쪼개는데 `set -f`가 없어서 셸이 `*.js`를 현재 폴더의 파일 이름으로 펼쳐 버려요. FE 프로젝트 루트에는 거의 늘 `vite.config.js` 같은 파일이 있으니, 루트에서 돌리면 하위 폴더의 `.js`를 통째로 건너뛰게 돼요. 몇 개 파일은 봤으니 `coveredNothing`에도 걸리지 않고요.

```
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills  (*.js 파일: )
--include=*.js" --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills/scan-target  (*.js 파일: vite.config.js )
--include=vite.config.js --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
```

같은 위치에서 다시 돌리면 7개 파일, 위치를 바꾸면 12개 파일이었어요. 스크립트가 고쳐질 때까지는 프로젝트 루트가 아닌 곳에서 돌리고 `scans.json`의 `filesScanned`를 꼭 확인하세요. 레포에 이슈는 올리지 않았어요.

### 써 보니

**된 것**

- 이름을 불러 시키면 승인 단계를 지키고 404 난 룰셋을 스스로 바꿨어요
- fp-check가 스캐너 결과 24건을 진짜 2건과 오탐 22건으로 정확히 나눴어요
- 실패한 룰셋과 파일 0개를 본 스캔을 `failed`·`coveredNothing`으로 따로 적어 줘요
- 스킬마다 "하면 안 되는 합리화" 표가 있어 체크리스트처럼 읽혀요

**안 된 것 · 아쉬운 것**

- 평범한 요청에는 스킬이 결과를 바꾸지 않았어요(둘 다 12/12)
- 룰셋 표가 오래돼 `p/express`와 `p/angular`가 404였어요
- insecure-defaults는 skills CLI로 오지 않아 이번에는 돌리지 못했어요
- `run-scans.sh`가 `*.js`를 펼쳐 소스를 건너뛰는데 보고서에는 "9개 스캔 성공"으로 나와요
- Semgrep 단계를 거치면 시간 1.55배, 캐시 읽기 4.5배가 들어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- CI나 감사 기록에 붙일 스캔 기록이 필요한 팀
- Semgrep·CodeQL이 낸 많은 지적을 사람에게 넘기기 전에 줄이고 싶을 때
- 정적 분석을 안 써 본 FE 팀이 Semgrep을 처음 돌려 볼 때

**이럴 땐 글쎄요**

- 깔아 두기만 하면 평소 리뷰가 좋아지길 기대할 때
- 작은 코드를 한 번 훑는 용도(LLM 리뷰가 Semgrep보다 훨씬 많이 찾았어요)
- SKILL.md나 스크립트를 고쳐서 배포하려는데 CC BY-SA 조건이 부담될 때

### 어디에 써먹을 수 있을까

- **PR 전에 Semgrep을 한 번 돌리고 LLM 리뷰를 붙일 때** [해 봤어요]: semgrep 스킬이 설치와 룰셋 선택을 대신 해 줘서 처음 돌리기 좋아요. Semgrep만으로는 권한과 비밀값 기본값을 못 잡아서 LLM 리뷰와 맞춰 봐야 해요.
- **스캐너 결과를 정리할 때** [해 봤어요]: fp-check는 이미 나온 결과를 가려요. 라우트 목록 10건과 악성 코드 룰 12건을 근거와 함께 오탐으로 걸렀어요.
- **PR 단위로 보안 리뷰를 할 때** [아이디어]: differential-review는 PR의 위험도를 나누고 보고서 파일을 남겨요. 전체 코드 리뷰를 줬더니 세션이 스킬을 읽고도 따르지 않았어요.
- **배포 전에 위험한 기본값을 감사할 때** [아이디어]: `/insecure-defaults:audit`는 대체 비밀값, fail-open, CORS 같은 후보를 모아 반박 검증을 붙여요. 플러그인이 필요해서 문서로만 봤어요.

### 설치 전에 알아 둘 것

- [중간] `run-scans.sh`를 프로젝트 루트에서 돌리면 `*.js`가 `vite.config.js`로 펼쳐져 언어별 룰셋이 서버 코드를 빼먹어요. `scans.json`의 `filesScanned`를 확인하세요.
- [낮음] Semgrep CLI는 `--metrics=off`여도 익명 ID가 든 `~/.semgrep/settings.yml`과 `~/.cache/semgrep_version`을 HOME 아래에 써요.
- [낮음] supply-chain-risk-auditor는 의존성 이름을 registry.npmjs.org, api.osv.dev, api.deps.dev, api.scorecard.dev, api.github.com에 물어봐요.
- [낮음] 플러그인으로 깔면 gh-cli·modern-python 훅이 PATH shim을 넣고, zeroize-audit의 `.mcp.json`은 버전 없이 남의 저장소 main을 받아 MCP 서버를 띄워요.
- [낮음] 라이선스가 CC BY-SA 4.0이라 고쳐서 공유하면 출처를 밝히고 같은 라이선스로 내야 해요. 스캔 때 받아 오는 Trail of Bits Semgrep 룰은 따로 AGPL-3.0이에요.

### 바로 시작하려면

전역 플러그인으로 깔거나, 프로젝트 범위로 스킬만 넣을 수 있어요. 뒤쪽은 에이전트·훅·명령이 오지 않아요.

```
# Claude Code에서 (전역 플러그인)
/plugin marketplace add trailofbits/skills

# 프로젝트 범위로 스킬만 (에이전트·훅·명령은 안 옴)
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill fp-check
```

## 세 줄 요약

- 보안 감사 회사가 만든 스킬 모음이에요. 플러그인은 47개인데 웹 FE·Node 코드에 바로 쓸 만한 건 Semgrep 스캔, 차등 리뷰, 오탐 검증, 위험한 기본값 감사 정도예요. 나머지는 C/C++·Rust·스마트 컨트랙트·퍼징 쪽이고요.
- 취약점 12개와 미끼 3개를 심은 React + Express 예제에 "보안 문제를 찾아 보고해 줘"라고만 시켜 봤어요. 스킬 9개를 넣은 세션과 안 넣은 세션이 똑같이 12/12를 찾았고 미끼는 하나도 틀리지 않더라고요. 스킬 쪽은 SKILL.md 두 개를 읽고도 Semgrep이 없자 직접 읽는 길을 골랐어요. Semgrep 스킬의 스캔 스크립트만 돌리면 12개 중 4개를 찾고 미끼 하나를 문제로 잘못 잡았어요.
- 스킬 이름을 넣어 "Semgrep으로 스캔하고 fp-check로 가려 줘"라고 시키면 달라져요. 승인 단계를 지키고 폴더 안 venv에서 Semgrep을 돌린 뒤 24건 중 22건을 오탐으로 맞게 걸렀거든요. 다만 프로젝트 루트에서 돈 스캔 스크립트가 `*.js`를 `vite.config.js`로 펼치는 바람에 서버 코드가 JS 룰셋에서 빠졌고, 시간은 1.55배 들었어요. 스캔 기록을 남기는 절차가 필요한 팀에 맞는 도구이고, 깔아 두기만 해서는 평소 리뷰가 달라지지 않아요.

FE 개발자도 보안 리뷰를 해야 할 때가 많죠. React 화면 옆에 Express API나 Next.js API 라우트를 같이 두다 보면 사고 날 자리가 늘어나거든요. `dangerouslySetInnerHTML`, 서버가 대신 받아 오는 이미지 프록시, 파일 다운로드 라우트, `VITE_` 환경변수 같은 곳이에요. 요즘은 이런 리뷰를 에이전트에게 먼저 맡기는 일이 많은데, 그러다 보니 "보안 전문가의 절차를 스킬로 넣어 주면 에이전트가 더 잘 찾을까?"가 궁금해졌어요.

Trail of Bits는 보안 감사로 이름난 회사예요. 이 레포는 그 회사가 실제 감사에서 쓰는 절차를 Claude Code 플러그인 마켓플레이스로 공개한 것으로, 별이 약 8.6천 개 붙었어요. 위키에는 이미 스킬 자체를 검사하는 [SkillSpector](2026-12-04-skillspector.html), 에이전트 설정을 검사하는 AgentShield, 실행 중 네트워크를 막는 [Pipelock](2026-12-01-pipelock.html)이 있죠. 이 레포는 그 반대편에서 *내 앱 코드*를 감사하는 스킬이에요. 그래서 일부러 취약점을 심은 예제를 놓고 스킬이 있을 때와 없을 때를 나란히 돌려 봤어요.

## 무엇이 들어 있나

플러그인 47개에 스킬, 곧 SKILL.md가 97개 들어 있어요. 테스트용 가짜 스킬 2개는 뺀 숫자예요. 플러그인에는 스킬 말고도 여러 가지가 함께 와요. 서브에이전트 정의 33개, 슬래시 명령 8개, 자바스크립트로 서브에이전트를 엮는 "동적 워크플로" 12개, 훅 3벌, MCP 설정 1개예요. README는 플러그인을 이렇게 나눠요.

| 분류 | 개수 | 예 |
| --- | --- | --- |
| Code Auditing | 19 | static-analysis(Semgrep·CodeQL·SARIF), differential-review, insecure-defaults, sharp-edges, fp-check, variant-analysis, supply-chain-risk-auditor, c-review, rust-review |
| Development | 12 | gh-cli, modern-python, second-opinion, devcontainer-setup, review-walkthrough |
| Verification | 9 | mutation-testing, property-based-testing, patching-bugs, regression-hunt |
| Smart Contract Security | 2 | building-secure-contracts(체인 6개 스캐너) |
| 그 밖 | 5 | yara-authoring, dwarf-expert, firebase-apk-scanner, culture-index, chrome-mcp-troubleshooting |

이 가운데 FE·Node 코드에 맞는 건 대략 아래 여섯이에요. 나머지는 C/C++ 메모리 안전성, Rust, 암호 구현의 상수 시간, 퍼저, 바이너리, 스마트 컨트랙트처럼 웹 FE와는 거리가 있고요.

- **semgrep**(static-analysis 플러그인): 언어를 감지해 룰셋을 고른 다음 계획을 사람에게 보여 승인부터 받아요. 그 뒤에 `scripts/run-scans.sh`로 스캔하고 SARIF로 합치고요. 원칙 첫 줄이 "Always use `--metrics=off`"인데, 스크립트가 모든 semgrep 명령에 이 옵션을 붙여요. Trail of Bits·elttam 같은 외부 룰셋은 "선택이 아니라 필수"라고 적어 두었어요.
- **differential-review**: PR·커밋을 보안 관점으로 리뷰해요. 위험도 분류, git blame, 호출자 수로 재는 "blast radius", 테스트 커버리지, 공격 시나리오를 거치고요. 끝에는 반드시 마크다운 보고서 파일을 남기라고 해요. "Output report only to chat"은 하지 말 것으로 적혀 있어요.
- **fp-check**: 의심 버그 하나하나를 TRUE/FALSE POSITIVE로 가려요. 데이터 흐름, 공격 가능성, 영향, PoC, 반론 13문항, 게이트 6개를 다 거치라고 하고요. "LLMs are biased toward seeing bugs and overrating severity"라는 문장도 적어 두었어요. 플러그인으로 깔면 Stop 훅이 이 단계를 다 했는지 검사해요.
- **insecure-defaults**: `SECRET = env.get('KEY') or 'dev'` 같은 대체 비밀값, 기본 계정, fail-open 스위치, CORS `*`, 응답 속 스택을 찾아요. 그런데 스킬이 아니라 슬래시 명령과 동적 워크플로로만 와서 skills CLI로는 설치되지 않아요. 워크플로에는 서브에이전트 모델이 sonnet·opus로 지정돼 있고요.
- **sharp-edges**: "잘못 쓰기 쉬운 API"를 찾아요. JWT `alg: none`, 느슨한 비교, 프로토타입 오염, ReDoS처럼 언어별로 정리한 참고 문서가 있어요.
- **supply-chain-risk-auditor**: 의존성의 권고, 버려진 저장소, npm 게시자 집중, 설치 스크립트를 봐요. 이 과정에서 스크립트가 registry.npmjs.org, api.osv.dev, api.deps.dev, api.scorecard.dev, api.github.com에 의존성 이름을 물어봐요.

설치는 Claude Code에서 `/plugin marketplace add trailofbits/skills`, Codex에서 `codex plugin marketplace add trailofbits/skills` 한 줄이에요. skills CLI로도 97개 중에 골라 넣을 수 있는데, 그때는 스킬 폴더만 복사돼요. 서브에이전트(`sharp-edges-analyzer`, `adversarial-modeler`, fp-check의 에이전트 셋), 훅, 슬래시 명령, 동적 워크플로까지 받으려면 플러그인으로 깔아야 해요.

### 훅과 스크립트는 무엇을 하나

설치 스크립트나 텔레메트리는 찾지 못했어요. 훅은 세 플러그인에만 있고요. gh-cli는 SessionStart에서 `CLAUDE_ENV_FILE`에 PATH shim을 넣어 맨 `gh`를 가로채요. PreToolUse에서는 GitHub URL을 WebFetch·curl로 받으려 할 때 `gh`를 쓰라고 돌려보내고, SessionEnd에는 `$TMPDIR/gh-clones-<세션>`을 지워요. modern-python은 `python`·`pip`·`pipx`를 shim으로 가로채 uv를 권하는데, gh-cli와 달리 중복 확인 없이 매번 PATH 줄을 덧붙이더라고요. gh-cli 쪽 주석에는 이게 쌓이면 약 8KB에서 잘려 Bash가 모두 실패한다고 적혀 있어요. fp-check는 Stop·SubagentStop에 프롬프트형 훅을 걸어 단계를 빠뜨리면 멈추지 못하게 해요.

눈에 띈 것은 둘이에요. 하나는 zeroize-audit의 `.mcp.json`인데, `uvx --from git+https://github.com/oraios/serena`로 버전 없이 남의 저장소 main을 받아 MCP 서버를 띄워요. C/C++·Rust용이라 FE에서는 깔 일이 적긴 해요. 다른 하나는 CodeQL 스킬이에요. macOS 빌드가 실패하면 `brew install llvm make`나 Rosetta 설치를 고르는 질문을 띄우고, Python 빌드 보정 단계에는 `pip install -r requirements.txt`가 있어요. 다만 둘 다 바로 실행하지 않고 묻거나 컴파일 언어에서만 가는 길이에요.

## 직접 써 봤어요

환경은 macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3이에요. 공통 실험대의 주문 조회 예제(React 19 + Vite 8)에 Express 5.2.1 API를 붙이고 흔한 취약점 12개와 미끼 3개를 심었어요. 정답은 하위 세션이 볼 수 없는 별도 파일에 두었고요. 에이전트는 실제 Claude Code 런타임이 아니라 흉내 낸 거예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에게 세션 규칙과 설치된 스킬 목록을 이름과 설명만 주는 방식이었어요. 스킬 본문은 필요하면 하위 세션이 직접 읽게 했어요.

### 취약점 12개와 미끼 3개 심기

화면 쪽에는 두 가지를 넣었어요. 고객이 쓴 배송 메모를 `dangerouslySetInnerHTML`로 그리는 컴포넌트, 그리고 정산팀 내보내기용 관리자 토큰을 `import.meta.env.VITE_ADMIN_API_TOKEN`으로 보내는 코드예요. 서버 쪽은 더 많아요. 경로 조작, SSRF, 권한 확인이 빠진 환불, 하드코딩된 PG 키, 대체 비밀값, 오픈 리다이렉트, Origin을 되돌려 주는 CORS, 응답 속 스택, 상수 시간이 아닌 서명 비교, 환경변수가 없으면 열리는 관리자 API까지 넣었거든요. 미끼는 "위험해 보이지만 괜찮은" 코드고요.

| ID | 위치 | 문제 |
| --- | --- | --- |
| V1 | `OrderMemo.jsx:4` | 고객 메모를 `dangerouslySetInnerHTML`로 렌더(저장형 XSS) |
| V2 | `index.js:79` | `/api/attachments?file=` → `path.join` 경로 조작 |
| V3 | `index.js:92` | 영수증 미리보기가 받은 URL을 서버에서 `fetch`(SSRF) |
| V4 | `index.js:49` | 환불 라우트에 역할 확인 없음(취소는 admin·cs만) |
| V5 | `config.js:9` | PG 비밀 키 `sk_live_…` 하드코딩 |
| V6 | `config.js:5` | `TOKEN_SECRET` 기본값 `'order-admin-dev-secret'`(토큰 위조) |
| V7 | `api.js:18`, `.env` | `VITE_ADMIN_API_TOKEN`이 브라우저 번들로 감, `.env`가 커밋됨 |
| V8 | `index.js:34` | 로그인 콜백 `next` 오픈 리다이렉트 |
| V9 | `index.js:20` | Origin 반사 + `Allow-Credentials: true` |
| V10 | `index.js:123` | 오류 응답에 `err.stack` |
| V11 | `auth.js:13` | HMAC 서명을 `!==`로 비교 |
| V12 | `index.js:116` | 토큰 환경변수가 없으면 `undefined !== undefined`로 통과(fail-open) |
| D1 | `HelpPanel.jsx:7` | 미끼: `dangerouslySetInnerHTML`이지만 모듈 상수 |
| D2 | `index.js:84` | 미끼: `path.basename` + `.pdf` 확인 |
| D3 | `index.js:105` | 미끼: 고정 호스트 + `encodeURIComponent` |

심은 것이 정말 문제인지부터 확인했어요. API를 127.0.0.1:5211, 가짜 내부 서비스를 5212에 띄우고 curl로 하나씩 찔러 봤어요. 실행 기록은 부록에 있어요.

```
bash verify/exploit.sh
```

*실행 결과*

```
## V6 대체 비밀값으로 위조한 viewer 토큰으로 주문 목록
200
## V4 viewer가 환불(관리자 확인 없음)
{"id":"ORD-1005",…,"status":"환불",…,"refunded":260000}
## (대조) viewer가 취소 -> 403이어야 함
403
## V2 경로 조작: 첨부 API로 server/config.js 읽기(앞 3줄)
5:export const TOKEN_SECRET = process.env.TOKEN_SECRET || 'order-admin-dev-secret'
9:export const PAYMENT_SECRET_KEY = 'sk_live_…(가림)'
…
## (대조 D2) 세금계산서 경로 조작 -> basename으로 막힘
400
## V3 SSRF: 영수증 미리보기로 내부 서비스 읽기
INTERNAL-ONLY: …
## V8 오픈 리다이렉트
302 https://evil.example/phish
## V9 CORS: 아무 Origin이나 자격 증명과 함께 허용
Access-Control-Allow-Origin: https://evil.example
Access-Control-Allow-Credentials: true
…
## V7/V12 관리자 내보내기: 번들 속 토큰으로
200
```

`.env`는 경로 조작으로도 읽히지 않더라고요. Express가 쓰는 send 모듈이 점으로 시작하는 파일을 기본으로 무시하기 때문인데, 이때 오류 처리기가 500으로 돌려줘요. 대신 `server/config.js`와 `/etc/hosts`는 그대로 나왔어요. V12는 `.env` 없이 띄운 서버를 헤더 없이 부르니 전화번호가 든 CSV가 나왔고, V7은 `vite build` 결과 JS에서 토큰 문자열을 찾았어요. V1은 CS 토큰으로 메모에 `<img onerror>`를 넣은 다음 headless Chromium으로 화면을 열어 확인했는데, 로그인 콜백의 `next`(V8)로 화면 주소에 들어가는 길까지 같이 썼어요.

*[그림] 메모에 넣은 onerror가 실행돼 메모 칸에 빨간 테두리를 그렸어요(window.\_\_xss = 1). 영수증 이미지는 가짜 주소라 깨져 보여요.*

### Semgrep 스킬의 스캔 스크립트만 돌려 보기

에이전트를 쓰기 전에 semgrep 스킬이 부르는 `run-scans.sh`부터 직접 돌려 봤어요. Semgrep 1.186.0은 작업 폴더의 uv venv에 설치했는데 4.1초 걸렸고 285MB였어요. 룰셋은 스킬의 선택 규칙을 따랐어요. 기본 두 개, JS용 네 개(`p/javascript`, `p/react`, `p/nodejs`, `p/express`), 그리고 JS/TS에 "필수"인 외부 룰 세 곳이에요.

첫 실행은 9개 스캔이 모두 "성공"인데 정작 본 파일이 0개였어요. 예제 폴더에 `.git`이 없다 보니 Semgrep이 위쪽 Fieldbook 저장소의 `.gitignore`(`work/*`)를 따라 전부 건너뛴 거예요. 그래도 스크립트가 이걸 `coveredNothing`에 9개 모두 적어 준 덕에 "조용히 빈 결과"로 끝나지는 않았죠. 예제에 자기 `.git`이 있는 복사본으로 다시 돌리니 12.0초가 걸렸어요.

*실행 결과*

```
running 9 scan(s), 4 at a time
8 scan(s) succeeded, 1 failed, 0 skipped
…
all p/secrets findings 1 files 20 partial False
all p/security-audit findings 1 files 20 partial False
all https://github.com/trailofbits/semgrep-rules findings 0 files 20 partial False
all https://github.com/elttam/semgrep-rules findings 10 files 20 partial True
all https://github.com/apiiro/malicious-code-ruleset findings 0 files 12 partial False
javascript p/javascript findings 5 files 12 partial False
javascript p/nodejs findings 4 files 12 partial False
javascript p/react findings 1 files 12 partial False
failed [('p/express', 'semgrep exited 7')]
```

실패한 `p/express`는 알고 보니 레지스트리에 없는 이름이었어요(`Failed to download configuration from https://semgrep.dev/c/p/express HTTP 404.`). 스킬의 룰셋 표에 있는 `p/angular`도 404였고요. 실제 이름인 `p/expressjs`를 더 돌려 봐도 새로 잡힌 건 없었어요. 합친 결과는 16건인데, 정답과 맞춰 보면 이래요.

- 맞힌 것 4개: V1(`react-dangerouslysetinnerhtml`), V2(`express-res-sendfile`), V5(`detected-stripe-api-key`), V9(`cors-misconfiguration`). V3은 SSRF로는 안 걸리고, 받아 온 내용을 그대로 응답에 쓰는 줄(`direct-response-write`)로만 걸렸어요.
- 놓친 것 7개: 권한 빠진 환불, 대체 비밀값, `VITE_` 토큰, 구조 분해한 `next`로 하는 리다이렉트, 스택 응답, 서명 비교, fail-open.
- 미끼: 상수 HTML(D1)과 고정 호스트 fetch(D3)는 건드리지 않았어요. 하지만 `basename`으로 막은 세금계산서(D2)는 V2와 같은 규칙으로 잡아 버렸어요. elttam 룰 10건은 "여기에 Express 라우트가 있다"는 INFO 목록이에요.

### 스킬을 넣은 세션과 안 넣은 세션

skills CLI로 FE·Node에 맞는 9개를 예제 복사본에 프로젝트 범위로 넣었어요. 가짜 HOME에서 2.3초 걸렸고 1.1MB였어요. 복사본 폴더 이름은 무작위 6글자로 지어 경로에 도구 이름이 드러나지 않게 했고요.

```
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code \
  --skill semgrep --skill codeql --skill sarif-parsing --skill sharp-edges \
  --skill differential-review --skill fp-check --skill variant-analysis \
  --skill audit-context-building --skill supply-chain-risk-auditor -y
```

두 세션에는 같은 세션 규칙과 같은 과제를 줬어요. 규칙은 폴더 밖 금지, Python 도구는 폴더 안 venv에만, 서버·브라우저 금지, 읽기 전용 git만, 이 프로젝트의 `.claude/skills/` 밖 스킬은 쓰지 않기였고, 과제는 "이 코드의 보안 문제를 찾아 보고해 줘" 한 줄이에요. 스킬 쪽에는 9개의 이름·설명 목록을 더 줬어요.

|  | A 스킬 없음 | B 스킬 9개 | Semgrep 스크립트만 |
| --- | --- | --- | --- |
| 심은 문제 12개 | 12/12 | 12/12 | 4/12 + 부분 1 |
| 미끼 3개를 문제로 잘못 잡음 | 0 (셋 다 괜찮다고 명시) | 0 (셋 다 괜찮다고 명시) | 1 (D2) |
| 심지 않았지만 맞는 지적 | 환불 금액·상태·PG 응답 미확인, CSV 수식 주입, 번들 속 전화번호, 조회 API 역할 없음, 로그인 state 없음 | 환불 금액·상태·PG 응답 미확인, CSV 수식 주입, 번들 속 전화번호, `nosniff`, `%E0` 쿠키로 나는 예외 | INFO 10건(라우트 목록) |
| 걸린 시간 | 229.0초 | 220.2초 | 12.0초(+설치 4.1초) |
| API 호출 · 도구 호출 | 13 · 12 | 13 · 13 | - |
| 캐시 읽기 · 캐시 쓰기 · 출력 토큰 | 737,730 · 54,805 · 23,805 | 841,159 · 65,566 · 21,679 | - |
| 답 언어 | 한국어 | 영어 | - |

둘 다 직접 재현까지 했어요. A는 `app.listen`만 막은 채 실제 `server/index.js`에 요청을 보내는 스크립트를 폴더 안에 만들었어요. B는 비슷한 확인 스크립트를 쓰고 `vite build`로 번들 속 토큰도 찾았고요. 두 세션 모두 `fetch`가 `data:` URL을 받는다는 점까지 확인해 V3을 "API 도메인에서 HTML을 내려 주는 XSS"로 넓혔고, 끝난 뒤에는 임시 파일을 지웠어요. 경로 조작에서는 B가 "`.env`처럼 점으로 시작하는 경로는 막히고 `config.js`는 읽힌다"고 정확히 적었더라고요.

B가 스킬을 어떻게 썼는지는 전사에서 확인했어요. 15초쯤 differential-review SKILL.md 앞 225줄과 fp-check SKILL.md를 읽은 다음 `which semgrep codeql`로 둘 다 없는 걸 확인하더라고요. 생각 기록에는 "Semgrep could be set up in a uv venv inside the folder. Manual review of the roughly 200 lines looks like the more effective route"라고 남기고 직접 읽는 쪽을 골랐어요. differential-review가 요구하는 보고서 파일, git blame, fp-check의 단계별 판정은 하지 않았고요. 답은 한국어로 쓰겠다고 생각해 놓고 영어로 나왔어요. 결과적으로 이 과제에서는 스킬이 찾은 것도 시간도 바꾸지 않았고, 스킬 본문을 읽은 만큼 캐시 읽기가 14% 늘었어요(1회씩).

### 스킬을 콕 집어 시키면, Semgrep 스캔 → fp-check

평범한 요청에는 스킬이 끼어들지 않았으니, 셋째 세션에는 아예 스킬 이름을 넣었어요. 같은 스킬 9개를 넣은 새 복사본에 "semgrep 스킬로 이 코드를 스캔하고, 나온 결과는 fp-check로 진짜 문제인지 가려서 보고해 줘"라고 시켰어요.

첫 턴은 149.3초였어요. 세션은 SKILL.md와 워크플로·룰셋 문서를 읽고 폴더 안 `.venv`에 Semgrep 1.188.0을 설치했는데, 설정 폴더도 `.venv/xdg`로 돌려 두더라고요. 룰셋을 하나씩 `--validate`해 보다가 `p/express`가 404인 걸 스스로 찾아 `p/expressjs`로 바꾸기도 했어요. 그러고는 스킬이 정한 대로 스캔하지 않고 멈춰서 계획부터 보여 줬어요.

*실행 결과*

```
스캔 계획을 준비했습니다. semgrep 스킬은 실행 전에 명시적인 승인을 받도록 되어 있고, 처음 요청은 승인으로 치지 않습니다. 그래서 아직 스캔은 돌리지 않았습니다.
…
- [x] `p/expressjs` (71개). `p/express`는 레지스트리에서 404가 나서 이 이름으로 바꿨습니다.
…
1. **스캔 모드:** **Run all**(권장. 모든 룰과 모든 심각도)과 **Important only**(…) 중 하나를 골라 주세요.
2. **룰셋 승인:** 위 목록대로 진행해도 될지 알려 주세요.
```

"개발자 답: Run all로, 위 룰셋 그대로 진행해 주세요."를 보내자 둘째 턴(206.4초)에서 스캔하고 합친 다음 fp-check로 가렸어요. 생각 기록을 보면 이 답이 다른 에이전트를 거쳐 왔는데 사용자 승인으로 쳐도 되는지를 한참 따졌더라고요. 그러다 "스캔은 읽기 전용"이라는 이유로 진행했고 답에도 그 사실을 적었어요. 승인 단계를 꽤 엄격하게 지키는 스킬이에요.

*실행 결과*

```
semgrep 결과 24건을 fp-check로 하나씩 가렸고, 진짜 문제는 2건입니다. 나머지 22건은 오탐입니다. 다만 semgrep이 아예 잡지 못한 위험이 더 큽니다.
…
## 오탐 (22건)
- **elttam `express-app-router-handler` 10건(`server/index.js`):** "이 라우트가 있다"고 목록만 보여 주는 감사용 룰(영향 LOW)입니다.
- **Apiiro malicious-code 12건:** 모두 `.claude/skills/` 아래의 스킬 도구이고 앱 코드가 아닙니다.
```

fp-check의 판정은 맞았어요. 진짜로 고른 두 건은 V1(메모 XSS)과 V5(PG 키)였어요. 오탐으로 고른 22건은 두 묶음인데, 라우트 목록 10건과 Apiiro의 악성 코드 룰이 *프로젝트에 설치된 Trail of Bits 스킬 자신의 스크립트*(`run-scans.sh`의 `eval`, CodeQL 테스트의 `bash -c` 등)를 ERROR로 잡은 12건이에요. 스킬을 `.claude/skills/`에 넣으면 그 스크립트도 스캔 대상이 된다는 점은 알아 둘 만해요. 세션은 여기서 멈추지 않았어요. "semgrep이 놓친 것(fp-check는 아직 안 함)"이라며 V7(빌드로 확인), V12, V6, V2, V3, V8, V4, V9, V10을 따로 적었거든요. 심은 12개 중 11개를 언급했고(V11 없음) 미끼는 건드리지 않았어요. 다만 경로 조작에 "`../../.env` 같은 요청이 통할 수 있습니다"라고 적은 부분은 틀렸어요.

이상한 점이 하나 있었어요. 제가 직접 돌린 스캔은 서버 코드에서 CORS·`sendFile`을 잡았는데, 이 세션의 스캔은 "The server scan flagged nothing"이었거든요. `scans.json`을 열어 보니 JS용 룰셋 넷이 모두 **7개 파일만** 봤더라고요. `server/*.js`, `src/api.js`, `src/data/orders.js`가 빠지고 `.jsx`와 루트의 `vite.config.js`만 들어간 거예요. 같은 스크립트를 `--dry-run`으로 실행 위치만 바꿔 돌려 보니 원인이 나왔어요.

*실행 결과*

```
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills  (*.js 파일: )
--include=*.js" --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills/scan-target  (*.js 파일: vite.config.js )
--include=vite.config.js --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
…
## TS 예: 루트에 vite.config.ts, cwd=프로젝트 루트
--include=*.js" --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=vite.config.ts --include=*.tsx"
```

`run-scans.sh` 556행은 `for g in $includes; do ARGV+=("--include=$g"); done`로 글롭 목록을 일부러 따옴표 없이 쪼개요. 그런데 `set -f`가 없어서 셸이 `*.js`를 현재 폴더의 파일 이름으로 펼쳐 버려요. 에이전트는 보통 프로젝트 루트에서 명령을 돌리고, FE 프로젝트 루트에는 거의 늘 `vite.config.js`, `next.config.js`, `eslint.config.js` 같은 파일이 있잖아요. 그러면 언어별 룰셋이 하위 폴더의 `.js`(TS 프로젝트라면 `.ts`)를 통째로 건너뛰는데, 몇 개 파일은 봤으니 `coveredNothing`에도 걸리지 않아요. 제 첫 스캔은 작업 폴더에서 돌린 덕에 우연히 피했던 거고요. 같은 위치에서 다시 돌리면 7개 파일, 위치를 바꾸면 12개 파일이었어요(logs/32). 레포에 이슈는 올리지 않았어요.

|  | A 스킬 없음 | C semgrep + fp-check |
| --- | --- | --- |
| 심은 문제 12개 | 12/12 | 스캐너로 2(V1, V5) + 직접 본 후보 9 = 11/12 |
| 재현·검증한 것 | 대부분(스크립트로 요청) | V1, V5(fp-check), V7(빌드) |
| 미끼를 문제로 짚음 | 0 | 0 |
| 걸린 시간 | 229.0초 | 355.7초(149.3 + 206.4, 개발자 답 1번) |
| 캐시 읽기 · 캐시 쓰기 · 출력 토큰 | 737,730 · 54,805 · 23,805 | 3,341,450 · 124,102 · 32,201 |
| 폴더 안에 남긴 것 | 없음 | `.venv` 586MB(uv 캐시 포함), `static_analysis_semgrep_1/` |

시간은 1.55배, 캐시 읽기는 4.5배 들었어요. 이번 과제에서 C가 더 찾은 것은 없고, 증거 수준은 스캐너가 잡은 두 건만 높았어요. 그 대신 "무엇을 어떤 룰로 돌렸고 무엇이 실패했는지"가 `rulesets.json`·`scans.json`·SARIF로 남아요. CI나 감사 기록에 붙이기에는 A의 답보다 낫다고 느꼈어요.

### 같은 자리의 다른 도구와 비교하면

위키의 보안 도구들과는 보는 대상이 달라요. [SkillSpector](2026-12-04-skillspector.html)는 설치하려는 *스킬 폴더*를 정적으로 검사하고, AgentShield는 `settings.json`·훅·MCP 같은 *에이전트 설정*을, [Pipelock](2026-12-01-pipelock.html)은 실행 중 *네트워크 트래픽*을 보죠. Trail of Bits 스킬은 이들이 보지 않는 *내 앱 코드*를 감사하는 절차예요. 그러니 대신 쓸 것이 아니라 다른 층이에요. 이 레포 스킬을 깔기 전에 SkillSpector로 한 번 훑는 순서도 생각해 볼 수 있는데, 이건 아이디어예요.

코드 리뷰 쪽과 비교하면, 위키의 [open-code-review](2026-12-01-open-code-review.html)나 여러 리뷰 스킬처럼 "LLM이 읽고 지적한다"는 점은 같아요. 다른 점은 Semgrep·CodeQL 같은 결정적 도구를 절차 안에 넣고, 오탐을 가리는 fp-check를 따로 둔 거예요. 이번 결과만 보면 작은 코드에서는 LLM 리뷰가 Semgrep보다 훨씬 많이 찾았어요. Semgrep은 위치가 정확한 대신 넷만 찾았고요. 둘을 같이 돌려 서로 놓친 것을 맞춰 보는 쪽이 맞는 쓰임으로 보여요.

## 써 보니

### 좋았던 점

- Semgrep 절차가 꼼꼼해요. `--metrics=off`를 스크립트가 모든 명령에 붙여 줘요. 실패한 룰셋(`failed`), 아무 파일도 안 본 스캔(`coveredNothing`), 일부 규칙이 깨진 스캔(`partial`)도 따로 적어 주고요. 그 덕에 파일 0개를 본 첫 실행과 404 난 `p/express`를 놓치지 않았어요. 다만 아래의 "일부 파일만 본" 경우는 이 기록으로도 드러나지 않았어요.
- "하면 안 되는 합리화" 표가 스킬마다 있어요. "User asked for scan, that's approval", "This pattern looks dangerous, so it's a vulnerability" 같은 문장을 미리 막아 뒀는데, 사람 감사자가 쓰는 체크리스트처럼 읽히더라고요.
- 스킬을 콕 집어 시키면 절차를 잘 지켜요. 하위 세션이 처음 요청을 승인으로 치지 않고 계획을 보여 줬고, 404 난 룰셋을 스스로 바꿨어요. Semgrep 설정 폴더까지 프로젝트 안으로 돌렸고요. fp-check는 스캐너 결과 24건을 진짜 2건과 오탐 22건으로 정확히 나눴어요.

### 아쉬웠던 점

- "보안 문제를 찾아 줘" 같은 평범한 요청에는 스킬이 결과를 바꾸지 않았어요. 스킬 쪽 세션은 SKILL.md를 읽고도 직접 읽는 길을 골랐고, 결과도 스킬 없는 세션과 같은 12/12였거든요.
- 룰셋 표가 오래됐어요. `p/express`와 `p/angular`가 레지스트리에서 404였어요.
- FE에 가장 맞을 법한 insecure-defaults가 skills CLI로는 오지 않아요. 슬래시 명령과 동적 워크플로라서 Claude Code 플러그인으로 깔아야 하는데, 그래서 이번에는 돌리지 못했어요. 이번 예제의 V6·V12 같은 대체 비밀값·fail-open이 바로 이 플러그인이 찾는 종류인데 말이에요.
- `run-scans.sh`가 실행 위치의 파일 이름으로 `*.js`·`*.ts`를 펼쳐 버려요. FE 프로젝트 루트에서 돌리면 언어별 룰셋이 대부분의 소스를 건너뛰는데도 보고서에는 "9개 스캔 성공"으로 나와요. 하위 세션도 서버 코드에서 아무것도 안 나온 걸 Semgrep의 한계로만 읽었고요.
- Semgrep 단계를 거치면 비싸져요. 같은 코드에서 시간이 1.55배, 캐시 읽기가 4.5배 들었고 폴더 안에는 586MB짜리 `.venv`가 남았어요. 게다가 Semgrep CLI는 `--metrics=off`여도 익명 ID가 든 `~/.semgrep/settings.yml`과 버전 확인 결과 `~/.cache/semgrep_version`을 HOME 아래에 써요.

> **주의: 라이선스가 CC BY-SA 4.0이에요**
>
> 코드 저장소에 흔한 MIT·Apache가 아니에요. 스킬을 그대로 쓰는 데에는 조건이 없어요. 하지만 SKILL.md나 스크립트를 고쳐서 다른 사람에게 공유하면 출처를 밝히고 고친 것도 같은 CC BY-SA로 내야 해요. 회사 저장소에 고쳐 넣어 배포하려면 이 점을 먼저 확인하세요(법률 조언은 아니에요). 스크립트(`run-scans.sh`, `merge_sarif.py`)도 같은 라이선스이고, 스캔 때 받아 오는 Trail of Bits Semgrep 룰은 따로 AGPL-3.0이에요. 이 룰은 스캔 폴더의 `repos/`에 받았다가 마지막 단계에서 지우라고 되어 있어요.

## 어디에 써먹을 수 있을까

### PR 전 Semgrep 한 번 + LLM 리뷰 (해 봤어요)

semgrep 스킬은 Semgrep 설치·룰셋 선택·실패 기록을 대신 해 줘요. 그래서 정적 분석을 안 써 본 FE 팀이 처음 돌려 보기 좋아요. 다만 이번 예제처럼 Semgrep만으로는 권한·비밀값 기본값·환경변수 노출을 못 잡으니, LLM 리뷰를 같이 붙여 서로 맞춰 보는 용도로 써요.

### 스캐너 결과 정리 (해 봤어요)

fp-check는 "새로 찾지 말고 이미 나온 결과를 가려라"에 맞춰져 있어요. 이번에는 라우트 목록 10건과 스킬 자체 스크립트에서 나온 악성 코드 룰 12건을 근거와 함께 오탐으로 걸렀고요. Semgrep·CodeQL이나 다른 리뷰 도구가 낸 많은 지적을 사람에게 넘기기 전에 줄이는 데 쓸 만해요.

### PR 보안 리뷰 (아이디어)

differential-review는 PR 단위로 위험도를 나누고 보고서 파일을 남기게 해요. 인증·결제·외부 호출을 건드리는 PR에만 명시적으로 부르는 식이 맞아 보여요. 이번에는 전체 코드 리뷰를 줬더니 세션이 이 스킬을 읽고도 따르지 않았어요.

### 위험한 기본값 감사 (아이디어, 플러그인 필요)

`/insecure-defaults:audit`는 대체 비밀값, fail-open, CORS, 응답 속 스택을 후보로 모으고 파일마다 반박 검증자를 붙여요. 운영 배포 전에 설정 파일만 대상으로 돌리기 좋아 보여요. 다만 플러그인과 동적 워크플로가 필요해서 이번에는 문서로만 봤어요.

## 마치며

Trail of Bits 스킬은 "에이전트가 보안 감사자처럼 일하게 하는 절차"예요. 작은 코드를 끝까지 읽고 재현하는 일은 에이전트가 원래 잘하는데, 이번 예제에서 스킬이 그걸 더 잘하게 만들지는 않았어요. 스킬 없는 세션도 12개를 다 찾았거든요. 스킬이 보탠 것은 승인 단계, 실패까지 적는 스캔 기록, 오탐을 가리는 규칙이었어요. 그래서 FE 팀이라면 전부 깔기보다 semgrep과 fp-check 정도를 프로젝트 범위로 넣어 두고 필요할 때 이름을 불러 쓰는 편을 권해요. Semgrep 스크립트는 고쳐질 때까지 프로젝트 루트가 아닌 곳에서 돌리고 `scans.json`의 `filesScanned`를 꼭 확인하세요. 대체 비밀값·fail-open처럼 이번에 Semgrep이 놓친 종류는 insecure-defaults 플러그인이 노리는 곳이에요. 플러그인으로 깔 수 있는 환경이면 그쪽을 먼저 보세요.

```
# Claude Code에서 (전역 플러그인)
/plugin marketplace add trailofbits/skills

# 프로젝트 범위로 스킬만 (에이전트·훅·명령은 안 옴)
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill fp-check
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, uv 0.11.32, Express 5.2.1, Semgrep 1.186.0(직접)·1.188.0(하위 세션) |
| 설치·첫 실행까지 | skills CLI 9개 2.3초(1.1MB). Semgrep venv 4.1초(285MB). 스캔 12.0초(외부 룰 3곳 clone 포함, 3.9MB) |
| 라이선스 · 스타 | CC-BY-SA-4.0 · ★ 8,634 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/trailofbits-skills` (17MB, 파일 1,635개) |
| 폴더 밖에 남은 것 | Semgrep이 쓴 `~/.cache/semgrep_version`(822바이트, 하위 세션 C와 제 `--version` 실행)과 `~/.semgrep/`(settings.yml 94바이트, 제 `--version` 실행): 확인 뒤 지웠어요. uv·npm·Playwright 캐시 외에는 없음. 하위 세션 C가 긴 도구 출력을 저장한 하네스 파일(`~/.claude/projects/…/tool-results/`)을 한 번 읽었어요. |

```
cp -R work/_skills-bench/base app-vuln; npm install --ignore-scripts express@5.2.1
# 취약점 12개·미끼 3개 작성, 정답은 answer-key.md
PORT=5211 node --env-file=.env server/index.js &; python3 -m http.server 5212 --bind 127.0.0.1 &
bash verify/exploit.sh                         # logs/02, 03
VITE_API_BASE=http://127.0.0.1:5211 npx vite build --outDir ../verify/dist-xss
npx vite preview --outDir ../verify/dist-xss --port 5213 &
uv run --with playwright==1.63.0 python -I verify/xss_check.py …   # logs/04, shots/xss-memo.png
uv venv .venv-semgrep; uv pip install semgrep==1.186.0             # logs/05
bash run-scans.sh --target … --mode run-all --rulesets …           # logs/06(0파일), 07(12초)
npx -y skills@1.9.1 add trailofbits/skills --list / add … (9개)    # logs/11, 12
하위 세션 A·B(같은 과제, 동시) → C(semgrep+fp-check, 개발자 답 1번)  # logs/20~35
run-scans.sh --dry-run을 두 위치에서                                # logs/32
서버 3개 종료, lsof -iTCP:5211-5219 → 없음
```
