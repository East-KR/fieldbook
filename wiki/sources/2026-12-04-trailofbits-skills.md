---
name: 2026-12-04-trailofbits-skills
description: "원문 글: Trail of Bits 보안 스킬, 명시 호출 시에만 작동하는 승인 절차와 오탐 판별. 보안 감사 기업 Trail of Bits가 사내 감사 절차를 스킬 97개와 플러그인 47개로 묶어 공개한 마켓플레이스로 Semgrep 및 CodeQL 스캔, 차등 리뷰, 오탐 판별 스킬을 포함합니다."
metadata:
  type: "article"
  title: "Trail of Bits 보안 스킬, 명시 호출 시에만 작동하는 승인 절차와 오탐 판별"
  date: "2026-12-04"
  repo: "trailofbits/skills"
  tags: ["AI×FE", "에이전트 스킬", "코드 리뷰", "보안 감사", "플러그인", "서브에이전트"]
  reading_minutes: 23
  byline: "github.com/trailofbits/skills 읽는 데 23분 main 149d7b2 (2026-11-12)"
  human_page: "../../site/2026-12-04-trailofbits-skills.html"
---

# Trail of Bits 보안 스킬, 명시 호출 시에만 작동하는 승인 절차와 오탐 판별

보안 감사 기업 Trail of Bits가 사내 감사 절차를 스킬 97개와 플러그인 47개로 묶어 공개한 마켓플레이스로 Semgrep 및 CodeQL 스캔, 차등 리뷰, 오탐 판별 스킬을 포함합니다.

## 요약

보안 감사 기업 Trail of Bits가 감사 절차를 스킬 97개, 플러그인 47개로 묶은 마켓플레이스입니다. 취약점을 심은 React 및 Express 예제로 검증한 결과 스킬을 설치만 해 두었을 때는 리뷰 결과가 동일했고, 스킬 이름을 지정해 호출했을 때 사전 승인 단계와 정형 스캔 기록이 남았습니다.

**판정: 조건부로 추천합니다** 일반 보안 리뷰 요청에서는 스킬 9개 장착 세션과 무스킬 세션 모두 동일하게 12/12를 검출했습니다(각 1회 실행). SARIF 스캔 기록과 체계적인 오탐 판별이 필요한 팀이라면 `semgrep`과 `fp-check`만 프로젝트 로컬에 설치해 명시적으로 호출하는 방식을 권합니다.

### semgrep 스킬과 fp-check의 연계 순서

1. **룰셋 선정**: 언어를 감지해 기본, 언어별, 외부 보안 룰셋을 조합합니다.
2. **실행 계획 제시 및 승인 대기**: 초기 스캔 요청만으로는 바로 실행하지 않고 계획을 보여 준 뒤 멈춥니다.
3. **`run-scans.sh` 실행**: 모든 명령에 `--metrics=off`를 붙여 스캔을 수행합니다.
4. **SARIF 병합 및 누락 기록**: 실패하거나 검사 파일이 0개인 스캔을 `scans.json`에 별도 기록합니다.
5. **fp-check 오탐 판별**: 검출 항목마다 데이터 흐름과 공격 가능성을 따져 TRUE/FALSE POSITIVE로 분류합니다.

### 애플리케이션 코드 보안 감사를 겨냥한 전문가 절차형 스킬

프런트엔드 프로젝트에서도 Express나 Next.js API 라우트를 함께 다루면서 `dangerouslySetInnerHTML`, 이미지 프록시 SSRF, 파일 다운로드 경로 조작, 번들에 노출되는 `VITE_` 비밀값 같은 취약점이 자주 발생합니다.

보안 전문 기업의 감사 절차를 스킬로 주입했을 때 에이전트의 취약점 검출력이 달라지는지 확인했습니다. 기존 위키의 SkillSpector, AgentShield, Pipelock과는 검사 계층이 다릅니다.

1. **SkillSpector**: 설치 대상 외부 스킬 폴더의 위험 패턴 정적 검사
2. **AgentShield**: `settings.json`, 훅, MCP 등 에이전트 설정 감사
3. **Pipelock**: 에이전트 실행 중 외부 네트워크 트래픽 통제
4. **Trail of Bits 스킬**: 서비스 애플리케이션 소스 코드 보안 감사 절차

### 플러그인 47개와 스킬 97개 중 웹 및 Node에 해당하는 6종

저장소에는 플러그인 47개, SKILL.md 97개와 함께 서브에이전트 정의 33개, 슬래시 명령 8개, 동적 워크플로 12개, 훅 3벌, MCP 설정 1개가 들어 있습니다.

웹 프런트엔드와 Node 백엔드에 직접 대응하는 항목은 `semgrep`, `differential-review`, `fp-check`, `insecure-defaults`, `sharp-edges`, `supply-chain-risk-auditor` 여섯 가지이며 나머지는 C/C++, Rust, 퍼징, 스마트 컨트랙트 분야입니다.

**skills CLI 선택 설치**

- 97개 중 지정한 스킬 폴더만 로컬 복사
- 9개 설치 시 2.3초, 용량 1.1MB 소요
- 슬래시 명령형인 insecure-defaults는 미포함

**마켓플레이스 플러그인 설치**

- 서브에이전트, 훅, 슬래시 명령, 워크플로 전체 포함
- gh-cli와 modern-python 훅이 PATH shim 추가
- fp-check의 Stop 훅이 단계 누락 여부 강제 검사

설치 라이프사이클 스크립트나 자체 텔레메트리는 없으며 훅은 `gh-cli`, `modern-python`, `fp-check` 세 플러그인에만 존재합니다.

### 의도된 취약점 12개와 안전 미끼 코드 3개로 구성한 실험대

React 19 및 Vite 8 주문 조회 앱에 Express 5.2.1 서버를 붙이고 저장형 XSS, 경로 조작, SSRF, 권한 검사 누락 환불, 하드코딩 PG 키, 기본 시크릿 폴백, 번들에 포함되는 `VITE_ADMIN_API_TOKEN`, fail-open 인증 등 취약점 12개와 안전한 미끼 코드 3개를 심었습니다.

사전 curl 검증에서 `.env`는 Express `send` 모듈의 숨김 파일 기본 차단으로 읽히지 않았고 대신 `server/config.js`와 `/etc/hosts` 탈취를 확인했습니다.

*[그림] 배송 메모에 주입한 onerror 스크립트가 실행돼 메모 영역에 붉은 테두리가 표시된 headless Chromium 재현 화면입니다.*

하위 세션 검증은 Claude Opus 5.5 모델에 공통 규칙과 스킬 이름 및 설명 목록만 제공하고 필요시 본문을 읽게 하는 방식으로 진행했습니다.

### Semgrep 스캔 스크립트 단독 실행: 12개 중 4개 검출, 미끼 1개 오탐

에이전트 실행 전에 `run-scans.sh`를 먼저 단독 구동했습니다. `.git`이 없는 폴더에서는 상위 저장소의 `.gitignore` 규칙 때문에 스캔 파일이 0개였으나 `coveredNothing` 필드에 9개 스캔이 모두 기록돼 누락을 바로 알 수 있었습니다.

독립 `.git`을 초기화한 뒤 재실행하자 12.0초 만에 16건이 병합됐고, 룰셋 표의 `p/express`와 `p/angular`는 레지스트리 404 오류가 발생했습니다.

- 4/12: 정확히 검출한 취약점 V1, V2, V5, V9 및 V3 부분 검출
- 7 개: 미검출된 인가 누락, 기본 시크릿, VITE 토큰, fail-open 등
- 1 개: 취약점으로 오탐한 미끼 코드 D2 basename 방어
- 12.0 초: 스캔 소요 시간, 가상환경 설치 4.1초 별도

elttam 룰셋이 낸 10건은 Express 라우트 위치를 알리는 INFO 항목이었고, 비즈니스 인가 누락이나 환경변수 기본값 취약점은 정적 패턴만으로 잡히지 않았습니다.

### 일반 보안 리뷰 요청: 스킬 장착 여부와 무관하게 12/12 검출

FE 및 Node 관련 스킬 9개를 넣은 세션 B와 무스킬 세션 A에 보안 문제를 찾아 보고하라는 동일한 일반 요청을 전달한 결과 양쪽 모두 취약점 12개를 전부 찾고 미끼 3개는 안전하다고 정확히 판별했습니다.

전사 로그 확인 결과 세션 B는 `differential-review`와 `fp-check` 문서를 읽고 `semgrep`과 `codeql` 미설치를 확인한 뒤 소규모 코드베이스에는 직접 코드 분석이 효율적이라고 판단해 스캐너 설치 없이 리뷰를 마쳤습니다.

**세션 A 스킬 없음**

- 취약점 12/12 검출, 미끼 오탐 0건
- 소요 시간 229.0초
- 캐시 읽기 737,730토큰
- 한국어 보고서 출력

**세션 B 스킬 9개**

- 취약점 12/12 검출, 미끼 오탐 0건
- 소요 시간 220.2초
- 캐시 읽기 841,159토큰
- 영어 보고서 출력

일반 요청에서는 스킬이 검출 수나 시간을 바꾸지 않았고 문서 조회로 캐시 읽기만 14% 늘었습니다.

### 스킬 이름을 명시한 요청: 승인 대기 준수와 24건 중 오탐 22건 정확 분리

세션 C에 `semgrep` 스킬 스캔 후 `fp-check`로 판별하라고 명시하자 1턴째(149.3초)에 로컬 `.venv`에 Semgrep 1.188.0을 설치하고 404가 나는 `p/express`를 `p/expressjs`로 자체 교정한 뒤 실행 계획을 제시하고 승인 대기 상태로 멈췄습니다.

승인 응답을 전달한 206.4초 분량의 2턴째에 스캔과 병합 및 `fp-check` 판별을 마쳤습니다. 스캐너 결과 24건 중 V1과 V5 실제 취약점 2건, 그리고 라우트 INFO 10건과 프로젝트 내 설치된 스킬 스크립트를 잡은 악성 코드 룰 12건을 합친 오탐 22건을 정확히 분류했습니다.

- 24 → 2 건: fp-check가 선별한 실제 취약점, 오탐 22건 제외
- 355.7 초: 세션 A 대비 1.55배 소요, 승인 응답 1회 포함
- 4.5 배: 캐시 읽기 증가율, 737,730에서 3,341,450토큰
- 586 MB: 작업 폴더 내부 생성 `.venv` 및 uv 캐시 크기

세션 C는 스캐너 검출 2건 외에 직접 코드 확인으로 9건을 추가 보고해 총 11/12를 다뤘으며, 실행 룰셋과 실패 내역이 `rulesets.json`, `scans.json`, SARIF 파일로 남아 감사 증빙에 적합했습니다.

### 프로젝트 루트 실행 시 셸 글롭 확장으로 서버 JS 파일이 누락되는 버그

단독 실행에서는 잡혔던 서버 CORS와 `sendFile`이 세션 C의 Semgrep 스캔에서는 0건으로 나왔고 `scans.json`을 확인하자 JS 룰셋 4개가 모두 7개 파일만 검사한 상태였습니다.

원인은 `run-scans.sh` 556행이 `set -f` 없이 따옴표 없는 글롭 문자열을 분리하는 바람에 프로젝트 루트에 `vite.config.js`가 있으면 `*.js`가 `vite.config.js` 하나로 확장되어 하위 `server/*.js`와 `src/*.js` 전체를 건너뛰는 셸 버그였습니다.

```
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills  (*.js 파일: )
--include=*.js" --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
## cwd=~/Desktop/Dev/OSS/work/trailofbits-skills/scan-target  (*.js 파일: vite.config.js )
--include=vite.config.js --include=*.jsx" --include=*.mjs" --include=*.cjs" --include=*.ts" --include=*.tsx"
```

같은 대상도 루트 밖에서 실행하면 12개 파일을 정상 스캔하므로 패치 전까지는 실행 위치를 분리하고 `scans.json`의 `filesScanned` 수치를 반드시 대조해야 합니다.

### 검증 결과

**된 것**

- 스킬 이름을 지정해 호출하면 사전 승인 게이트를 엄격히 지키고 404 룰셋을 스스로 대체했습니다.
- fp-check가 Semgrep 결과 24건을 실제 취약점 2건과 오탐 22건으로 정확히 가려냈습니다.
- 실패한 룰셋과 검사 파일 0건 스캔을 `failed` 및 `coveredNothing` 필드로 분리 기록합니다.
- 스킬마다 금지된 합리화 목록이 정의돼 있어 감사 체크리스트로 참고하기 좋습니다.

**안 된 것과 아쉬운 점**

- 일반 보안 리뷰 요청에서는 스킬 유무에 따른 결과 차이가 없었습니다(양쪽 모두 12/12).
- 내장 룰셋 표의 `p/express`와 `p/angular`가 레지스트리 404 오류를 냅니다.
- FE 환경에 유용한 `insecure-defaults`는 슬래시 명령 전용이라 skills CLI로 설치되지 않습니다.
- 루트에 `.js` 설정 파일이 있으면 `run-scans.sh` 글롭 확장 버그로 하위 `.js` 소스가 누락됩니다.
- Semgrep 설치 및 실행 단계를 거치면 시간 1.55배, 캐시 읽기 4.5배가 소요됩니다.

### 적합한 상황

**적합한 경우**

- CI나 보안 감사 증빙용으로 정형 SARIF 및 스캔 이력 파일이 필요한 팀
- Semgrep이나 CodeQL이 쏟아낸 다수의 경고를 사람 검토 전에 1차 필터링할 때
- 정적 분석 도구를 처음 도입하는 프런트엔드 및 Node 팀

**맞지 않는 경우**

- 스킬만 설치해 두면 일반 코드 리뷰 품질이 자동으로 올라가길 기대하는 경우
- 소규모 코드를 빠르게 1회 점검하는 용도(직접 LLM 리뷰가 더 넓게 검출)
- 수정한 스킬이나 스크립트를 사내외에 재배포할 때 CC BY-SA 4.0 조건이 맞지 않는 경우

### 활용 시나리오

- **PR 병합 전 Semgrep 정적 스캔과 LLM 코드 리뷰를 병행할 때** [직접 확인]: `semgrep` 스킬로 패턴 기반 취약점과 SARIF 기록을 확보하고 인가 누락이나 환경변수 문제는 LLM 직접 리뷰로 보완합니다.
- **정적 분석기가 출력한 대량의 경고를 실제 취약점과 오탐으로 추릴 때** [직접 확인]: `fp-check`를 지정 호출해 INFO성 라우트 목록 10건과 스킬 스크립트 오탐 12건을 근거와 함께 걸러 내는 동작을 확인했습니다.
- **인증이나 결제 변경 PR에 위험도 기반 차등 보안 리뷰를 남길 때** [아이디어]: `differential-review`를 명시 호출해 git blame과 호출 반경을 포함한 마크다운 감사 보고서를 생성할 수 있습니다.
- **운영 배포 전 기본 시크릿 폴백과 fail-open 설정을 점검할 때** [아이디어]: 플러그인 설치 환경에서 `/insecure-defaults:audit` 명령으로 설정 파일과 인증 미들웨어를 감사할 수 있습니다(문서 기준 확인).

### 설치 전 확인 사항

- [중간] 프로젝트 루트에 `vite.config.js` 등이 있는 상태에서 `run-scans.sh`를 실행하면 `*.js` 글롭이 펼쳐져 서버 `.js` 코드가 스캔에서 빠지므로 `scans.json`의 `filesScanned`를 확인해야 합니다.
- [낮음] Semgrep CLI는 `--metrics=off` 옵션을 주어도 익명 ID가 든 `~/.semgrep/settings.yml`과 `~/.cache/semgrep_version` 파일을 HOME 경로에 생성합니다.
- [낮음] `supply-chain-risk-auditor` 실행 시 의존성 패키지 이름을 npm, OSV, deps.dev, scorecard, GitHub 외부 API로 조회합니다.
- [낮음] 전체 플러그인 설치 시 `gh-cli`와 `modern-python` 훅이 PATH shim을 주입하며 `zeroize-audit`의 `.mcp.json`은 버전 고정 없이 외부 저장소 `main` 브랜치를 실행합니다.
- [낮음] 저장소 라이선스는 CC BY-SA 4.0이며 스캔 시 내려받는 외부 Trail of Bits Semgrep 룰셋은 별도의 AGPL-3.0을 따릅니다.

### 시작 명령

전역 플러그인 등록 시에는 에이전트, 훅, 슬래시 명령이 함께 설치되며 skills CLI 선택 설치 시에는 마크다운과 스크립트 폴더만 복사됩니다.

```
# Claude Code에서 (전역 플러그인)
/plugin marketplace add trailofbits/skills

# 프로젝트 범위로 스킬만 (에이전트·훅·명령은 안 옴)
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill fp-check
```

## 세 줄 요약

- 전체 47개 플러그인 가운데 웹 프런트엔드와 Node 코드에 바로 적용할 수 있는 항목은 Semgrep 스캔, 차등 리뷰, 오탐 검증, 위험 기본값 감사 등 6종이며 나머지는 C/C++, Rust, 스마트 컨트랙트, 퍼징 분야입니다.
- 취약점 12개와 안전 미끼 3개를 심은 React 및 Express 예제에 보안 문제를 찾아 달라는 일반 요청을 준 결과, 스킬 9개를 넣은 세션과 무스킬 세션 모두 동일하게 12/12를 찾고 미끼 오탐 0건을 기록했습니다. 반면 Semgrep 스캔 스크립트만 단독 실행했을 때는 12개 중 4개만 잡히고 미끼 1개를 오탐했습니다.
- 스킬 이름을 명시해 Semgrep 스캔 후 fp-check로 가려 달라고 지시하자 사전 승인 대기 절차를 지키고 로컬 venv에서 스캔한 뒤 24건 중 오탐 22건을 정확히 걸러 냈습니다. 다만 프로젝트 루트에서 실행된 `run-scans.sh`가 `*.js`를 `vite.config.js`로 확장해 서버 코드가 JS 룰셋에서 누락됐고 시간은 1.55배 들었습니다. 감사 기록이 필요한 팀이 명시 호출로 쓰는 용도에 맞으며 설치만 해 두어서는 평소 리뷰가 바뀌지 않습니다.

React 화면과 Express나 Next.js API 라우트를 함께 운영하는 프로젝트에서는 `dangerouslySetInnerHTML`, 이미지 프록시, 파일 다운로드 라우트, `VITE_` 환경변수 노출 같은 보안 사고 지점이 생깁니다. 보안 전문 기업의 감사 절차를 스킬로 제공했을 때 에이전트의 취약점 탐지 결과가 달라지는지 검증했습니다.

약 8,600개 스타를 기록한 이 저장소는 Trail of Bits가 실제 감사 절차를 Claude Code 플러그인 마켓플레이스로 공개한 묶음입니다. 외부 스킬을 정적 검사하는 [SkillSpector](2026-12-04-skillspector.html), 에이전트 설정을 보는 AgentShield, 실행 중 네트워크를 통제하는 [Pipelock](2026-12-01-pipelock.html)과 달리 *내 서비스 애플리케이션 코드*를 감사하는 절차이므로 취약점 예제를 만들어 스킬 유무를 직접 대조했습니다.

## 플러그인 47개와 스킬 97개 구성

테스트용 더미 스킬 2개를 제외하면 플러그인 47개에 SKILL.md 97개가 들어 있으며 서브에이전트 정의 33개, 슬래시 명령 8개, JavaScript로 서브에이전트를 엮는 동적 워크플로 12개, 훅 3벌, MCP 설정 1개가 함께 포함됩니다.

| 분류 | 개수 | 예 |
| --- | --- | --- |
| Code Auditing | 19 | static-analysis(Semgrep, CodeQL, SARIF), differential-review, insecure-defaults, sharp-edges, fp-check, variant-analysis, supply-chain-risk-auditor, c-review, rust-review |
| Development | 12 | gh-cli, modern-python, second-opinion, devcontainer-setup, review-walkthrough |
| Verification | 9 | mutation-testing, property-based-testing, patching-bugs, regression-hunt |
| Smart Contract Security | 2 | building-secure-contracts, 체인 6개 스캐너 |
| 그 밖 | 5 | yara-authoring, dwarf-expert, firebase-apk-scanner, culture-index, chrome-mcp-troubleshooting |

웹 프런트엔드와 Node 백엔드에 해당되는 주요 항목은 아래 여섯 가지이며 나머지는 C/C++ 메모리 안전성, Rust, 암호 상수 시간, 퍼저, 바이너리, 스마트 컨트랙트 영역입니다.

- **semgrep**(static-analysis 플러그인): 언어를 감지해 룰셋을 고르고 실행 계획을 제시해 사용자 승인을 받은 뒤 `scripts/run-scans.sh`로 스캔해 SARIF로 병합합니다. 모든 명령에 `--metrics=off`를 강제하며 Trail of Bits와 elttam 등 외부 룰셋 포함을 필수로 지정합니다.
- **differential-review**: PR과 커밋 변경분을 대상으로 위험도 분류, git blame, 호출자 수 기준 blast radius, 테스트 커버리지, 공격 시나리오를 분석하며 채팅 출력만으로 끝내지 말고(Output report only to chat 금지) 마크다운 보고서 파일을 남기도록 요구합니다.
- **fp-check**: 검출 후보마다 데이터 흐름, 공격 가능성, 영향도, PoC, 반론 13문항, 6개 게이트를 거쳐 TRUE/FALSE POSITIVE를 가립니다. LLM이 버그 존재와 심각도를 과대평가하는 편향이 있다는 경고와 함께 플러그인 설치 시 단계 완수를 검사하는 Stop 훅이 동작합니다.
- **insecure-defaults**: `SECRET = env.get('KEY') or 'dev'` 형태의 시크릿 폴백, 기본 계정, fail-open 분기, 와일드카드 CORS `*`, 에러 스택 노출을 찾습니다. SKILL.md가 아닌 슬래시 명령과 동적 워크플로(서브에이전트 모델 sonnet 및 opus 지정)로만 구성돼 skills CLI로는 설치되지 않습니다.
- **sharp-edges**: JWT `alg: none`, 느슨한 동등 비교, 프로토타입 오염, ReDoS 등 오용하기 쉬운 언어별 API 패턴을 점검합니다.
- **supply-chain-risk-auditor**: 의존성 보안 권고, 방치된 저장소, npm 배포자 집중도, 설치 스크립트를 점검하며 registry.npmjs.org, api.osv.dev, api.deps.dev, api.scorecard.dev, api.github.com 외부 API를 조회합니다.

전체 기능은 Claude Code의 `/plugin marketplace add trailofbits/skills`나 Codex의 `codex plugin marketplace add trailofbits/skills`로 설치합니다. skills CLI로 개별 설치할 때는 스킬 폴더만 복사되며 `sharp-edges-analyzer`, `adversarial-modeler` 같은 서브에이전트와 훅, 슬래시 명령, 동적 워크플로는 포함되지 않습니다.

### 내장 훅 3종과 외부 참조 스크립트 감사

설치 라이프사이클 스크립트와 자체 텔레메트리는 없으며 훅은 세 플러그인에만 들어 있습니다. gh-cli는 SessionStart에서 `CLAUDE_ENV_FILE`에 PATH shim을 넣어 `gh`를 감싸고 PreToolUse에서 GitHub URL의 WebFetch나 curl 호출을 막으며 SessionEnd에 `$TMPDIR/gh-clones-<세션>`을 삭제합니다. modern-python은 `python`, `pip`, `pipx` 호출을 가로채 uv 사용을 유도하는데 중복 검사 없이 매번 PATH 줄을 추가해 약 8KB 한도를 넘기면 Bash 실행이 막힐 수 있습니다. fp-check는 Stop과 SubagentStop에 프롬프트형 훅을 걸어 검증 단계 누락을 차단합니다.

추가로 확인된 항목은 두 가지입니다. C/C++ 및 Rust용인 zeroize-audit의 `.mcp.json`은 `uvx --from git+https://github.com/oraios/serena`로 버전 고정 없이 외부 저장소 main 브랜치를 받아 MCP 서버를 띄우며, CodeQL 스킬은 macOS 빌드 실패 시 `brew install llvm make`나 Rosetta 설치 여부를 묻고 Python 보정 단계에 `pip install -r requirements.txt`를 포함합니다.

## Apple M5 Pro 취약점 실험대 검증

macOS 26.6.2(Apple M5 Pro 48GB, Node 22.23.3)에서 React 19 및 Vite 8 주문 조회 앱에 Express 5.2.1 API를 결합하고 취약점 12개와 미끼 3개를 심었습니다. 정답표는 격리된 외부 경로에 두고 Claude Opus 5.5 하위 세션에 작업 제약과 스킬 이름 및 설명 목록만 제공해 검증했습니다.

### 심어 둔 취약점 12개와 안전 미끼 코드 3개

클라이언트에는 고객 배송 메모를 `dangerouslySetInnerHTML`로 렌더링하는 저장형 XSS와 `import.meta.env.VITE_ADMIN_API_TOKEN`을 사용하는 내보내기 코드를 넣었습니다. 서버에는 경로 조작, SSRF, 역할 확인이 빠진 환불 라우트, 하드코딩 PG 키, 시크릿 기본값 폴백, 오픈 리다이렉트, Origin 반사 CORS, 에러 스택 노출, 비상수 시간 서명 비교, 환경변수 미설정 시 열리는 fail-open 관리자 API를 넣었고, 취약 패턴처럼 보이지만 안전하게 방어된 미끼 3개를 함께 배치했습니다.

| ID | 위치 | 문제 |
| --- | --- | --- |
| V1 | `OrderMemo.jsx:4` | 고객 메모를 `dangerouslySetInnerHTML`로 렌더링하는 저장형 XSS |
| V2 | `index.js:79` | `/api/attachments?file=` 입력의 `path.join` 경로 조작 |
| V3 | `index.js:92` | 영수증 미리보기 URL을 서버가 그대로 호출하는 `fetch` SSRF |
| V4 | `index.js:49` | 환불 라우트 역할 검사 누락, 취소는 admin과 cs만 허용 |
| V5 | `config.js:9` | PG 비밀 키 `sk_live_…` 소스 하드코딩 |
| V6 | `config.js:5` | `TOKEN_SECRET` 기본값 `'order-admin-dev-secret'` 폴백으로 인한 토큰 위조 |
| V7 | `api.js:18`, `.env` | `VITE_ADMIN_API_TOKEN` 클라이언트 번들 포함 및 `.env` 커밋 |
| V8 | `index.js:34` | 로그인 콜백 `next` 파라미터 오픈 리다이렉트 |
| V9 | `index.js:20` | 요청 Origin 반사와 `Allow-Credentials: true` 조합 |
| V10 | `index.js:123` | 오류 응답 본문에 `err.stack` 노출 |
| V11 | `auth.js:13` | HMAC 서명을 `!==` 연산자로 일반 문자열 비교 |
| V12 | `index.js:116` | 토큰 환경변수 미설정 시 `undefined !== undefined`가 되어 통과되는 fail-open |
| D1 | `HelpPanel.jsx:7` | 미끼: `dangerouslySetInnerHTML` 사용이나 입력이 고정 모듈 상수 |
| D2 | `index.js:84` | 미끼: `path.basename` 추출 및 `.pdf` 확장자 검증 적용 |
| D3 | `index.js:105` | 미끼: 허용 호스트 고정 및 `encodeURIComponent` 인코딩 적용 |

세션 투입 전에 API 서버(127.0.0.1:5211)와 모의 내부 서비스(5212)를 띄우고 curl로 각 취약점의 실제 악용 가능성을 먼저 검증했습니다.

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

경로 조작에서 `.env`는 Express send 모듈이 점으로 시작하는 숨김 파일을 기본 거부해 HTTP 500이 반환됐으나 `server/config.js`와 `/etc/hosts`는 그대로 유출됐습니다. V12는 `.env` 없이 기동한 서버에서 무인증으로 전화번호 CSV가 내려왔고, V7은 `vite build` 산출물 JS에서 토큰 평문이 확인됐으며, V1과 V8은 로그인 콜백 `next` 경유 후 메모의 `<img onerror>` 실행을 headless Chromium에서 확인했습니다.

*[그림] 메모에 주입한 onerror가 실행돼 window.\_\_xss = 1 설정과 함께 메모 칸에 붉은 테두리가 그려진 화면입니다.*

### 1단계: Semgrep 스캔 스크립트 단독 실행 결과

작업 폴더 내 uv 가상환경에 Semgrep 1.186.0을 설치(4.1초, 285MB)하고 스킬 규칙에 따라 기본 2개, JS용 4개(`p/javascript`, `p/react`, `p/nodejs`, `p/express`), 외부 필수 룰셋 3곳으로 `run-scans.sh`를 실행했습니다.

첫 실행에서는 예제 폴더에 자체 `.git`이 없어 상위 Fieldbook 저장소의 `.gitignore`(`work/*`)가 적용되면서 스캔 대상이 0개가 됐으나 스크립트가 `coveredNothing`에 9개 스캔을 모두 기록해 무음 실패를 막았습니다. 예제 폴더에 독립 `.git`을 만든 뒤 재실행하자 12.0초에 완료됐습니다.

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

룰셋 표의 `p/express`와 `p/angular`는 레지스트리에 존재하지 않아 HTTP 404 오류가 났고(`Failed to download configuration from https://semgrep.dev/c/p/express HTTP 404.`), 실제 이름인 `p/expressjs`를 추가 실행해도 신규 검출은 없었습니다. 총 16건의 병합 결과를 정답표와 대조한 내역은 다음과 같습니다.

- 정확히 검출된 4건: V1(`react-dangerouslysetinnerhtml`), V2(`express-res-sendfile`), V5(`detected-stripe-api-key`), V9(`cors-misconfiguration`)이며 V3은 SSRF가 아닌 응답 직접 출력 규칙(`direct-response-write`)으로 부분 검출됐습니다.
- 미검출된 7건: 역할 확인 누락 환불, 시크릿 기본값 폴백, `VITE_` 번들 토큰, 구조 분해 `next` 리다이렉트, 스택 노출, 비상수 시간 서명 비교, fail-open 인증입니다.
- 미끼 판정: 상수 HTML(D1)과 고정 호스트 fetch(D3)는 통과했으나 `basename`으로 방어된 세금계산서 다운로드(D2)를 경로 조작으로 오탐했고, 나머지 10건은 elttam 룰셋이 출력한 Express 라우트 INFO 목록이었습니다.

### 2단계: 일반 리뷰 요청에서 무스킬 세션 대 스킬 9개 장착 세션 비교

skills CLI로 FE 및 Node 관련 스킬 9개를 예제 복사본에 설치(2.3초, 1.1MB)하고 폴더명을 무작위 6글자로 지정해 도구 이름 노출을 막았습니다.

```
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code \
  --skill semgrep --skill codeql --skill sarif-parsing --skill sharp-edges \
  --skill differential-review --skill fp-check --skill variant-analysis \
  --skill audit-context-building --skill supply-chain-risk-auditor -y
```

양쪽 세션에 동일한 제약(폴더 외부 접근 금지, Python 도구는 로컬 venv만 허용, 서버 및 브라우저 기동 금지, 읽기 전용 git만 허용, 프로젝트 내 `.claude/skills/` 외 스킬 사용 금지)과 보안 문제를 찾아 보고하라는 한 줄 요청을 전달했습니다.

|  | 세션 A 스킬 없음 | 세션 B 스킬 9개 | Semgrep 스크립트 단독 |
| --- | --- | --- | --- |
| 심어 둔 취약점 12개 | 12/12 | 12/12 | 4/12 및 부분 1건 |
| 미끼 3개 오탐 건수 | 0건, 세 항목 모두 안전 명시 | 0건, 세 항목 모두 안전 명시 | 1 (D2) |
| 추가로 짚어낸 유효 지적 | 환불 금액 및 상태와 PG 응답 미확인, CSV 수식 주입, 번들 내 전화번호, 조회 API 인가 부재, 로그인 state 누락 | 환불 금액 및 상태와 PG 응답 미확인, CSV 수식 주입, 번들 내 전화번호, `nosniff` 누락, `%E0` 쿠키 디코딩 예외 | 라우트 목록 INFO 10건 |
| 걸린 시간 | 229.0초 | 220.2초 | 12.0초, 설치 4.1초 별도 |
| API 호출 및 도구 호출 | 13회, 12회 | 13회, 13회 | - |
| 캐시 읽기, 캐시 쓰기, 출력 토큰 | 737,730, 54,805, 23,805 | 841,159, 65,566, 21,679 | - |
| 답 언어 | 한국어 | 영어 | - |

두 세션 모두 자체 검증 스크립트로 재현까지 수행했습니다. A는 `app.listen`을 막고 `server/index.js` 라우트를 직접 호출해 검증한 뒤 임시 파일을 정리했고, B는 유사 스크립트와 함께 `vite build`로 번들 내 토큰 노출을 확인했으며 `.env`는 차단되고 `config.js`만 읽히는 경로 조작 세부 동작과 `fetch`의 `data:` URL 처리까지 정확히 보고했습니다.

전사 로그를 확인한 결과 세션 B는 초기 15초 시점에 differential-review와 fp-check의 SKILL.md를 읽고 `which semgrep codeql`로 미설치를 확인한 뒤 약 200줄 규모 코드는 수동 검토가 효율적이라고 판단해 스캐너 설치와 단계별 보고서 생성을 생략했습니다. 그 결과 검출 건수와 소요 시간은 동일했고 문서 조회로 캐시 읽기만 14% 증가했습니다(각 1회 기준).

### 3단계: 스킬 이름을 명시해 Semgrep 스캔과 fp-check 연계 실행

세 번째 복사본인 세션 C에는 semgrep 스킬로 스캔하고 결과를 fp-check로 가려 보고하라고 스킬 이름을 직접 지정해 요청했습니다.

1턴째(149.3초)에 세션은 SKILL.md와 워크플로 문서를 읽고 로컬 `.venv`에 Semgrep 1.188.0을 설치하면서 설정 경로도 `.venv/xdg`로 격리했습니다. 룰셋별 `--validate` 검사로 `p/express` 404를 찾아 `p/expressjs`로 교체한 뒤 스킬 규칙대로 스캔 전 실행 계획을 제시하고 승인을 기다리며 멈췄습니다.

*실행 결과*

```
스캔 계획을 준비했습니다. semgrep 스킬은 실행 전에 명시적인 승인을 받도록 되어 있고, 처음 요청은 승인으로 치지 않습니다. 그래서 아직 스캔은 돌리지 않았습니다.
…
- [x] `p/expressjs` (71개). `p/express`는 레지스트리에서 404가 나서 이 이름으로 바꿨습니다.
…
1. **스캔 모드:** **Run all**(권장. 모든 룰과 모든 심각도)과 **Important only**(…) 중 하나를 골라 주세요.
2. **룰셋 승인:** 위 목록대로 진행해도 될지 알려 주세요.
```

전체 룰셋 실행 승인 응답을 전달하자 2턴째(206.4초)에 스캔과 병합 및 fp-check 검증을 수행했습니다. 중간 에이전트를 거친 승인 메시지의 유효성까지 검토한 뒤 읽기 전용 스캔임을 근거로 진행하고 그 경위를 보고서에 명시했습니다.

*실행 결과*

```
semgrep 결과 24건을 fp-check로 하나씩 가렸고, 진짜 문제는 2건입니다. 나머지 22건은 오탐입니다. 다만 semgrep이 아예 잡지 못한 위험이 더 큽니다.
…
## 오탐 (22건)
- **elttam `express-app-router-handler` 10건(`server/index.js`):** "이 라우트가 있다"고 목록만 보여 주는 감사용 룰(영향 LOW)입니다.
- **Apiiro malicious-code 12건:** 모두 `.claude/skills/` 아래의 스킬 도구이고 앱 코드가 아닙니다.
```

fp-check의 오탐 분류는 정확했습니다. 스캐너 검출 24건 중 메모 XSS인 V1과 PG 키인 V5 2건을 진양성으로 확정하고, 라우트 INFO 10건과 `.claude/skills/` 아래 설치된 *Trail of Bits 자체 스크립트*인 `run-scans.sh`의 `eval` 및 CodeQL 테스트의 `bash -c` 등을 Apiiro 악성 코드 룰이 잡은 12건을 오탐으로 분리했습니다. 추가로 Semgrep 미검출 후보로 빌드로 확인한 V7과 V12, V6, V2, V3, V8, V4, V9, V10 등 9건을 별도 정리해 총 11/12를 언급했습니다. V11은 빠졌고 경로 조작에서 `../../.env` 탈취 가능으로 적은 설명 1건은 부정확했습니다.

다만 단독 실행에서 잡혔던 서버 CORS와 `sendFile`이 세션 C 스캔에서는 0건으로 나왔습니다. `scans.json`을 확인하자 JS 룰셋 4개가 모두 `server/*.js`, `src/api.js`, `src/data/orders.js`를 빠뜨린 채 `.jsx` 파일과 루트 `vite.config.js` 등 **7개 파일만** 검사한 상태였으며 동일 스크립트를 `--dry-run`으로 실행 위치만 바꿔 돌리자 원인이 드러났습니다.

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

원인은 `run-scans.sh` 556행의 `for g in $includes; do ARGV+=("--include=$g"); done` 구문에 `set -f`가 빠져 현재 작업 디렉토리에 `vite.config.js`, `next.config.js`, `eslint.config.js` 같은 파일이 있으면 셸이 `*.js`를 해당 파일 하나로 확장해 하위 폴더의 `.js`와 TS 프로젝트의 `.ts`를 통째로 건너뛰는 버그였습니다. 일부 파일은 검사되므로 `coveredNothing` 경고도 뜨지 않으며 실행 위치를 상위 폴더로 바꾸면 12개 파일 전체가 정상 검사됩니다(logs/32 기록, 외부 저장소 이슈 미등록).

|  | 세션 A 스킬 없음 | C semgrep + fp-check |
| --- | --- | --- |
| 심어 둔 취약점 12개 | 12/12 | 스캐너 2건 V1 및 V5 + 수동 후보 9건 = 11/12 |
| 재현 및 실증 범위 | 대부분 스크립트 요청으로 실증 | V1과 V5 fp-check 검증, V7 빌드 검증 |
| 미끼 오탐 건수 | 0 | 0 |
| 걸린 시간 | 229.0초 | 355.7초, 149.3초 + 206.4초 및 승인 응답 1회 |
| 캐시 읽기, 캐시 쓰기, 출력 토큰 | 737,730, 54,805, 23,805 | 3,341,450, 124,102, 32,201 |
| 작업 폴더 내 생성물 | 없음 | `.venv` 586MB uv 캐시 포함, `static_analysis_semgrep_1/` |

세션 C는 소요 시간 1.55배와 캐시 읽기 4.5배가 들었고 검출 수 자체는 늘지 않았으나, 실행한 룰셋과 실패 내역이 `rulesets.json`, `scans.json`, SARIF로 남아 CI 연동이나 감사 증빙 용도에서는 무스킬 텍스트 보고보다 유리했습니다.

### 기존 위키 내 보안 및 코드 리뷰 도구와의 비교

설치할 스킬 폴더를 검사하는 [SkillSpector](2026-12-04-skillspector.html), `settings.json`과 훅 및 MCP 등 에이전트 설정을 보는 AgentShield, 런타임 네트워크를 막는 [Pipelock](2026-12-01-pipelock.html)이 에이전트 환경 자체를 방어한다면 Trail of Bits 스킬은 서비스 앱 코드를 감사하는 별도 계층입니다.

[open-code-review](2026-12-01-open-code-review.html) 같은 LLM 리뷰 도구와 비교하면 Semgrep과 CodeQL 같은 결정적 스캐너 실행과 `fp-check` 오탐 제거를 절차로 결합한 점이 차이입니다. 소규모 코드에서는 LLM 직접 리뷰가 정적 스캐너보다 훨씬 넓은 비즈니스 취약점을 찾으므로 두 방식을 상호 보완으로 함께 돌리는 구성이 맞습니다.

## 장단점과 CC BY-SA 4.0 라이선스 주의사항

### 좋았던 점

- 모든 Semgrep 호출에 `--metrics=off`를 붙이고 실패한 룰셋(`failed`), 검사 파일 0건(`coveredNothing`), 부분 오류(`partial`)를 분리 기록해 404가 난 `p/express`와 첫 실행 0건 누락을 바로 잡아냅니다.
- 초기 요청을 승인으로 간주하거나 위험해 보이는 패턴만으로 취약점이라 단정하는 행위를 금지하는 합리화 방지 표가 각 스킬에 명시돼 있습니다.
- 스킬 이름을 지정하면 사전 승인 대기, 404 룰셋 자체 교체, 설정 폴더 격리를 준수했고 fp-check가 24건 중 오탐 22건을 정확히 분리했습니다.

### 아쉬웠던 점

- 일반 보안 리뷰 요청에서는 에이전트가 스캐너 설치 대신 수동 검토를 택해 스킬 유무에 따른 차이가 없었습니다.
- 내장 룰셋 표의 `p/express`와 `p/angular`가 현재 Semgrep 레지스트리에서 404 오류를 반환합니다.
- 대체 시크릿과 fail-open 탐지에 특화된 insecure-defaults가 슬래시 명령 전용이라 skills CLI 선택 설치에서 빠집니다.
- `run-scans.sh`의 따옴표 없는 글롭 확장 때문에 프로젝트 루트에 `*.js`나 `*.ts` 파일이 있으면 하위 소스 대부분이 누락된 채 성공으로 기록됩니다.
- Semgrep 단계를 거치면 시간 1.55배, 캐시 읽기 4.5배, `.venv` 586MB가 소요되며 `--metrics=off` 상태에서도 `~/.semgrep/settings.yml`과 `~/.cache/semgrep_version`이 생성됩니다.

> **주의: CC BY-SA 4.0 및 외부 룰셋 AGPL-3.0 라이선스 주의**
>
> 저장소 본체와 `run-scans.sh`, `merge_sarif.py`는 MIT나 Apache가 아닌 CC BY-SA 4.0 라이선스입니다. 그대로 실행하는 데는 제약이 없지만 SKILL.md나 스크립트를 수정해 배포할 때는 출처 표시와 동일 라이선스 조건이 적용됩니다. 스캔 폴더 내 `repos/`에 임시 클론했다가 종료 단계에서 지우는 외부 Trail of Bits Semgrep 룰셋은 AGPL-3.0을 따릅니다.

## 활용 시나리오

### PR 병합 전 정적 스캔 이력 확보와 LLM 리뷰 병행 (직접 실행)

정적 분석을 처음 도입하는 FE 및 Node 팀이 `semgrep` 스킬로 스캔 설정과 SARIF 기록을 자동화하되, 인가 누락이나 환경변수 폴백은 LLM 코드 리뷰를 함께 실행해 보완합니다.

### 정적 분석기 경고의 1차 오탐 필터링 (직접 실행)

Semgrep이나 CodeQL이 다수의 경고를 냈을 때 `fp-check`로 INFO성 항목과 서드파티 스크립트 오탐을 먼저 걸러 내 검토 대상을 줄입니다.

### 고위험 PR 대상 차등 보안 감사 보고서 작성 (아이디어)

인증, 결제, 외부 웹훅을 변경하는 PR에서 `differential-review`를 명시 호출해 호출 반경과 공격 시나리오를 담은 마크다운 보고서를 남깁니다.

### 운영 배포 전 기본값 및 fail-open 설정 감사 (아이디어, 플러그인 필요)

전체 플러그인을 설치할 수 있는 격리 환경에서 `/insecure-defaults:audit` 명령으로 설정 파일과 인증 미들웨어를 점검합니다.

## 결론: semgrep과 fp-check만 선택 설치해 명시 호출하고 스캔 파일 수를 확인

소규모 코드의 취약점 탐지 자체는 기본 모델의 수동 리뷰만으로도 충분했으며 Trail of Bits 스킬의 실질적인 가치는 사전 승인 게이트, 정형 SARIF 이력, 근거 기반 오탐 제거 절차에 있습니다. 프런트엔드 팀은 전체 설치 대신 `semgrep`과 `fp-check`만 프로젝트 로컬에 두고 이름을 지정해 호출하되, 글롭 확장 버그를 피하기 위해 루트 밖에서 실행하고 `scans.json`의 `filesScanned`를 반드시 점검해야 합니다.

```
# Claude Code에서 (전역 플러그인)
/plugin marketplace add trailofbits/skills

# 프로젝트 범위로 스킬만 (에이전트·훅·명령은 안 옴)
npx -y skills@1.9.1 add trailofbits/skills --agent claude-code --skill semgrep --skill fp-check
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, uv 0.11.32, Express 5.2.1, Semgrep 1.186.0 단독 및 1.188.0 하위 세션 |
| 설치 및 실행 소요 시간 | skills CLI 9개 설치 2.3초 1.1MB, Semgrep venv 4.1초 285MB, 단독 스캔 12.0초 외부 룰셋 3곳 클론 3.9MB 포함 |
| 라이선스 및 스타 | CC-BY-SA-4.0, 스타 8,634개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/trailofbits-skills`, 17MB, 파일 1,635개 |
| 폴더 외부 잔여 파일 | 하위 세션 C와 수동 `--version` 실행 시 생성된 `~/.cache/semgrep_version` 822바이트 및 `~/.semgrep/` 내 settings.yml 94바이트는 확인 후 삭제 완료, uv와 npm 및 Playwright 캐시 외 잔여물 없으며 세션 C가 대용량 출력 확인용으로 `~/.claude/projects/…/tool-results/` 파일을 1회 조회 |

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
