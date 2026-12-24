---
name: 2026-12-16-claude-bughunter
description: "원문 글: Claude-BugHunter, 공격 스킬 87개 번들의 컨텍스트 비용과 호스트 영향 점검. 버그 바운티와 외부 레드팀 지식을 에이전트 스킬 87개와 슬래시 명령 17개로 묶은 Claude Code 번들입니다. 설치하지 않고 코드와 문서만 분석해 설치 시 소모되는 컨텍스트 예산과 호스트 잔류 흔적을 확인했습니다."
metadata:
  type: "article"
  title: "Claude-BugHunter, 공격 스킬 87개 번들의 컨텍스트 비용과 호스트 영향 점검"
  date: "2026-12-16"
  repo: "elementalsouls/Claude-BugHunter"
  tags: ["AI", "에이전트 스킬", "플러그인", "레드팀", "보안 감사", "토큰 비용"]
  reading_minutes: 40
  byline: "github.com/elementalsouls/Claude-BugHunter 읽는 데 40분 main 8107feb, v2.1.1"
  human_page: "../../site/2026-12-16-claude-bughunter.html"
---

# Claude-BugHunter, 공격 스킬 87개 번들의 컨텍스트 비용과 호스트 영향 점검

버그 바운티와 외부 레드팀 지식을 에이전트 스킬 87개와 슬래시 명령 17개로 묶은 Claude Code 번들입니다. 설치하지 않고 코드와 문서만 분석해 설치 시 소모되는 컨텍스트 예산과 호스트 잔류 흔적을 확인했습니다.

## 요약

버그 바운티와 레드팀 점검 지식을 에이전트 스킬 87개와 슬래시 명령 17개로 묶은 Claude Code 번들입니다. 설치 시 상시 소모되는 컨텍스트 예산과 호스트 잔류 흔적을 정적 분석과 격리 테스트로 확인했습니다.

**판정: 업무 기기 설치 배제, 개인 및 격리 환경에서 번들 설계 참고용 권장** 인용 보고서 링크 검증과 문서 숫자 자동 대조, 765개 단위 테스트 등 번들 관리 체계는 참고할 가치가 큽니다. 그러나 스킬 설명만으로 매 대화 약 1.2만 토큰을 점유하고 87개 전체가 일상 개발 용어에도 자동 호출될 수 있으며 제거 후에도 평문 토큰과 설정이 남아 업무용 기기에는 설치하지 않아야 합니다(오프라인 격리 검사만 실행).

### 스킬 번들 로딩과 점검 실행 경로

1. **상시 설명 로딩**: 스킬 설명 87줄이 매 세션 컨텍스트에 상주하고 본문은 호출 시에만 로드됩니다.
2. **주제 매칭 호출**: 모델이 설명 키워드를 보고 `hunt-*` 스킬을 자동 선택해 본문을 읽습니다.
3. **/hunt 세트 분기**: `hunt-dispatch`가 대상 기술 지문을 판별해 플랫폼 스킬 묶음을 불러옵니다.
4. **7문항 검증 관문**: `triage-validation`의 7가지 기준을 거쳐 보고서 초안을 구성합니다.
5. **파이썬 엔진 및 CLI**: 엄격한 범위 판정과 단일 GET 재현 검증은 별도 파이썬 코드가 수행합니다.

### 독립 컨테이너 대신 기존 코딩 에이전트에 얹는 87개 공격 스킬 번들입니다

2026년 5월 공개돼 스타 38,774개(12월 16일 기준)를 모은 Claude-BugHunter는 별도 에이전트 서버를 띄우는 대신 기존 Claude Code 환경에 버그 바운티 스킬 87개와 명령 17개를 추가합니다.

설치 시 상시 로드되는 공격 스킬 설명이 일반 개발 대화에 개입할 수 있고 셸 설정과 다중 에이전트 폴더를 수정하므로, 설치 과정은 일절 실행하지 않고 네트워크를 차단한 샌드박스에서 오프라인 린터와 단위 테스트만 검증했습니다.

*[그림] 스킬 87개, 명령 17개, 파이썬 엔진 및 CLI, 외부 MCP 서버, 3가지 설치 경로를 정리한 구조도입니다.*

### 웹 취약점 스킬이 3분의 2를 차지하며 자동 호출 차단 설정은 0개입니다

분류별 구성은 웹 취약점 `hunt-*` 58개, 기업 플랫폼 10개, 보고 및 검증 7개, 방법론 7개, 정찰 5개입니다. 설명 73개에 호출 조건과 인접 스킬 경계를 명시해 번들 내부 중복 호출을 줄였습니다.

반면 모델의 자동 호출을 막는 `disable-model-invocation` 설정을 쓴 스킬은 0개이며 핵심 기반 스킬 3종(`triage-validation`, `security-arsenal`, `bug-bounty`)은 외부 MIT 저장소에서 가져온 파일입니다.

*[그림] 분류별 스킬 개수와 토큰 비중입니다. 방법론 7개 본문이 웹 취약점 58개의 약 4분의 1 분량을 차지합니다.*

중앙 라우터인 `hunt-dispatch`의 웹 앱 점검(WAPT) 모드는 60개 스킬을 모두 로드하도록 적혀 있는데, 본문을 합산하면 약 25만 토큰에 달해 20만 토큰 컨텍스트 창을 초과합니다.

### 스킬 설명 목록만 약 12,400토큰으로 Claude Code 기본 목록 예산을 초과합니다

87개 설명 합계는 52,690자(tiktoken 근사 약 12,400토큰)이며 저장소 엔진 주석 역시 에이전트당 12~15k 토큰 부담 대비 성능 향상이 미미해 헤드리스 실행 시 스킬을 끈다고 적고 있습니다.

Claude Code 공식 문서의 스킬 목록 예산(컨텍스트 창의 1%)을 단일 번들로 넘기므로 함께 설치된 기존 개발 스킬의 설명이 잘려 나갈 수 있습니다.

*[그림] 상시 로드되는 스킬 설명 토큰과 컨텍스트 창 1% 예산 비교입니다.*

설명 34개에 React, OAuth, JWT, 업로드, SPA 등 일상 프론트엔드 용어가 포함돼 있어 일반 기능 개발 대화 중 공격 스킬이 호출될 경로가 열려 있습니다.

### 표방한 681건은 고정된 패턴 수이며 실제 검증 가능한 보고서 링크는 633건입니다

README에 혼용된 681이라는 수치는 5월 v2.0 시점에 고정한 패턴 수이며 저장소 내 파일로 재집계 가능한 고유 HackerOne 보고서 링크는 48개 파일에 걸친 633건입니다.

시드를 고정해 추출한 40건을 공개 JSON 페이지와 대조한 결과 40건 모두 실존했고 37건이 분류와 일치했으나, DOM XSS와 postMessage 보고서가 원격 코드 실행 목록에 섞이는 등 3건의 오분류와 무링크 `report_count` 43건(11개 스킬)이 확인됐습니다.

*[그림] 인용 보고서 링크 집계와 무작위 표본 40건 대조 결과입니다(17건은 2020년 이전 공개 보고서).*

README 하단의 Anthropic Cyber Verification Program 안내 역시 현재 공식 페이지에서 삭제된 인용구와 부정확한 무료(free) 표기를 담고 있습니다.

### 코드 차단은 파이썬 엔진에 한정되며 대화형 명령의 승인과 속도 제한은 문서 규칙입니다

파이썬 엔진(`engine/scope.py`, `verifier.py`)은 제외 규칙 우선 및 기본 거부 범위 판정과 단일 GET 재현만 코드로 강제하며 HackerOne MCP 서버도 읽기 전용입니다.

반면 대화형 `/hunt`는 사전 허가가 완료됐다고 가정해 확인을 생략하고 `/autopilot`에 적힌 초당 1회 제한과 회로 차단기는 구현 코드가 없습니다. 7문항 검증 CLI인 `cbh triage`도 키워드 존재만 검사해 근거 없는 9줄 합성 텍스트를 전 문항 통과시켰습니다.

*[그림] 경로별 안전장치 강제 수준 분류표입니다.*

*[그림] 격리 환경에서 실행한 cbh triage 실제 출력입니다. 근거 없는 9줄 합성 문서가 7개 질문을 모두 통과했습니다.*

대화형 실행에서 실제 명령을 제어하는 장치는 번들 자체가 아니라 Claude Code 호스트의 셸 승인 프롬프트이며, 엔진의 `--hunt` 서브에이전트는 `bypassPermissions` 모드로 기동됩니다.

### 제거 스크립트 실행 후에도 외부 에이전트 MCP 설정과 평문 토큰이 남습니다

복사 설치는 `~/.claude` 파일 추가와 셸 설정 수정을 수행하며 `--hackerone-mcp` 옵션 사용 시 환경 변수의 HackerOne API 토큰을 타 에이전트 설정 파일에 평문으로 기록합니다. `--uninstall`은 이 MCP 항목과 평문 토큰, 백업 폴더를 삭제하지 않습니다.

플러그인 설치 역시 README 설명과 달리 `~/.claude/plugins/cache`에 사본을 생성하고 백그라운드 MCP 파이썬 프로세스를 상시 띄우며, 스킬 본문 내 `pip install` 38줄 등 패키지 설치 지시도 호스트 환경을 변경합니다.

*[그림] 설치 스크립트 3종과 공식 플러그인 문서를 대조한 호스트 변경 및 잔류 파일 정리표입니다.*

동일 이름의 기존 명령 파일이 심볼릭 링크일 경우 백업 없이 링크 원본 파일을 덮어쓰는 분기도 확인돼 dotfiles 연동 환경에서는 주의가 필요합니다.

### 문서 숫자 검증 스크립트와 765개 테스트는 우수하나 보안 권고 패치 시차에 유의해야 합니다

문서와 SVG 내 숫자 55개를 실제 파일 수와 대조하는 `check_doc_counts.py`와 해시 처리된 식별자 누출 검사기 `scan_identifiers.py`는 완성도가 높으며 격리 샌드박스에서 실행한 단위 테스트 765개도 모두 통과했습니다.

다만 Juice Shop 3문항 자체 평가에서 스킬 활성화 시 통과 문제 수 증가 없이 비용만 늘었고, 대상 URL로 호스트 명령을 실행하던 high 등급을 포함한 11월 말 보안 권고 5건 패치가 v2.1.0 태그와 PyPI 배포본에 제때 반영되지 않은 이슈 #442 이력이 있습니다.

- 765 개: 네트워크 차단 샌드박스에서 통과한 단위 테스트 수
- 55 개: 스크립트로 실물 파일과 자동 대조하는 문서 내 수치
- 5 건: 2026년 11월 말 공개된 자체 보안 권고(GHSA) 건수
- +0 문제: 자체 기준선 평가 3문항에서 스킬 활성화로 추가 해결한 문제 수

### 활용 시나리오

- **대규모 에이전트 스킬 저장소의 품질 검수 파이프라인을 구축할 때** [일부 확인]: 인용 링크 수 검증, 문서 내 수치 자동 대조(`check_doc_counts.py`), 해시 기반 민감 식별자 스캔(`scan_identifiers.py`) 스크립트 구조를 그대로 차용할 수 있습니다.
- **보유 스킬 번들의 상시 컨텍스트 점유량을 계측할 때** [직접 확인]: 프런트매터 설명을 결합해 tiktoken 근사치를 구하고 컨텍스트 창 1% 목록 예산 초과 여부를 사전 계산합니다.
- **업무용 개발 기기의 비인가 보안 번들 설치 여부를 감사할 때** [아이디어]: 스킬 폴더, 셸 초기화 파일, 플러그인 캐시, 타 에이전트 MCP 설정 순으로 잔류 흔적을 읽기 전용 점검합니다.
- **프론트엔드 웹 서비스의 배포 전 자체 보안 점검 순서를 잡을 때** [아이디어]: 번들의 취약점 분류 목차를 기준으로 JS 번들 및 소스맵 노출, OAuth 인증, 파일 업로드, CORS, GraphQL 순으로 노출면을 점검합니다.
- **문서나 스킬 번들이 내세운 외부 보고서 인용 수치를 검증할 때** [직접 확인]: 실제 고유 링크 수를 재집계하고 고정 시드 무작위 표본을 공개 API로 대조해 수치 정의와 분류 정확도를 확인합니다.

### 설치 전 확인 사항

- [높음] 87개 스킬 모두 자동 호출이 열려 있고 설명 34개가 React, OAuth, 업로드 등 일반 개발 용어를 포함해 업무 대화 중 공격 스킬이 로드될 수 있습니다.
- [높음] 설명 목록만으로 매 세션 약 12,400토큰을 차지해 Claude Code 기본 목록 예산(창의 1%)을 넘기며 기존 스킬 설명이 탈락할 수 있습니다.
- [중간] 복사 설치 시 셸 설정이 변경되고 `--hackerone-mcp` 사용 시 타 에이전트 설정에 API 토큰이 평문 저장되며 `--uninstall`로도 제거되지 않습니다.
- [중간] 대화형 `/hunt`는 사전 승인을 확인하지 않으며 `/autopilot`의 요청 속도 제한과 회로 차단기는 코드로 구현돼 있지 않습니다.
- [낮음] README 설명과 달리 플러그인 설치도 `~/.claude/plugins/cache`에 파일을 복사하며 활성화 동안 MCP 파이썬 프로세스를 상주시킵니다.
- [낮음] PyPI 배포본(`2.1.0`)이 저장소 최신 패치(`v2.1.1`)보다 뒤처져 있어 11월 보안 권고 수정 반영 여부를 별도로 확인해야 합니다.

### 설치 없이 오프라인 정합성 검사만 실행하는 명령

본문 검증에서는 외부 네트워크를 차단한 macOS `sandbox-exec` 격리 환경에서 실행했습니다.

```
# 설치 스크립트나 플러그인 등록 없이 저장소 검사만 실행
git clone --filter=blob:none https://github.com/elementalsouls/Claude-BugHunter
cd Claude-BugHunter
python3 -I scripts/lint_skills.py              # 스킬 87개 프런트매터 및 링크 수 검사
python3 -I scripts/check_doc_counts.py         # 문서 내 숫자 55개 일치 검사
python3 scripts/gen_skill_index.py --check     # 색인 최신 상태 확인
```

## 세 줄 요약

- Claude-BugHunter는 버그 바운티 및 외부 레드팀 지식을 스킬 87개, 명령 17개, 파이썬 표준 라이브러리 전용 엔진과 CLI로 묶은 저장소이며 공개 7개월 만에 스타 38,774개(2026-12-16)를 모았습니다. 호스트 설치는 하지 않았고 네트워크를 차단한 샌드박스에서 오프라인 검사와 단위 테스트 765개만 실행했습니다.
- 설치하면 스킬 설명 87줄, 약 12,400토큰이 매 대화에 상주해 Claude Code 공식 문서의 기본 목록 예산(컨텍스트 창의 1%)을 단일 번들로 넘어섭니다. 설명 34개에 React, OAuth, 업로드 같은 일상 개발 용어가 들어 있고 87개 모두 모델 자동 호출이 열려 있습니다. 범위 판정과 엔진 재현 검증은 코드로 차단하지만 대화형 `/hunt`의 사전 승인 확인과 속도 제한은 프롬프트와 문서에만 존재합니다.
- 전면에 내세운 681건은 보고서 수가 아니라 5월에 고정해 둔 패턴 수입니다. 실제 링크로 집계되는 고유 보고서는 633건이며 무작위 표본 40건을 대조한 결과 모두 실존했으나 3건은 취약점 분류가 어긋났습니다. 개인 장비나 격리 환경에서 스킬 번들 설계 참고 자료로만 읽고 업무 기기에는 설치하지 않아야 합니다.

> **주의: 설치하지 않고 정적 분석과 격리 검사만 수행했습니다**
>
> 에이전트 스킬은 프런트매터 설명이 컨텍스트에 상시 올라가 있다가 대화 주제가 일치하면 모델이 본문을 자동으로 불러옵니다. 공격 기법을 담은 스킬을 업무 기기에 설치하면 로그인 화면이나 API를 수정하는 일반 개발 대화에서도 공격 스킬이 로드될 수 있습니다. 설치 스크립트는 기본 `~/.claude` 외에 옵션에 따라 `~/.agents`, `~/.gemini`, `~/.hermes` 스킬 폴더로도 파일을 복사하고 셸 설정 파일에 `source ~/.claude/scripts/hunt.sh` 구문을 추가합니다. 업무용 에이전트 환경과 셸 설정을 변경하므로 설치 스크립트, 플러그인 등록, pipx, hunt.sh, MCP 서버를 일절 실행하지 않았습니다. 외부 네트워크 호출과 홈 폴더 쓰기가 없음을 코드로 먼저 확인한 정합성 검사 스크립트와 단위 테스트만 격리 샌드박스에서 실행했으며, 공격 절차나 페이로드는 본문에 싣지 않고 스킬 이름과 설명, 목차 구조만 다룹니다.

README 첫 줄은 버그 헌팅과 외부 레드팀 작업을 위한 독립형 Claude 스킬 번들이라고 소개하며 스킬 87개, 슬래시 명령 17개, 공개 보고서 패턴 681건을 내세웁니다. 2026년 5월 5일 생성된 저장소가 12월 16일 기준 스타 38,774개와 포크 3,615개를 기록해 보안 분야 에이전트 스킬 저장소 가운데 가장 큰 규모에 속합니다.

앞서 살펴본 [Decepticon](2026-12-16-decepticon.html)이 별도 컨테이너와 에이전트 그래프를 띄우는 독립 플랫폼이었다면, Claude-BugHunter는 사용자가 이미 쓰고 있는 Claude Code나 Codex 같은 코딩 에이전트에 스킬 문서를 얹어 보안 점검을 수행하게 만드는 접근입니다. 본문에서는 개별 공격 기법 대신 87개 규모의 대형 스킬 번들 설계 구조와 설치 시 에이전트 컨텍스트 및 호스트 기기에 미치는 영향을 다룹니다.

핵심 검증 항목은 다섯 가지입니다. 스킬 87개의 분류와 상호 참조 구조, 상시 로드되는 설명 목록의 컨텍스트 토큰 규모, 681건 수치의 실제 산출 근거, 코드 강제 안전장치와 프롬프트 규칙의 경계, 제거 후 호스트에 남는 잔여물입니다. 분석 기준은 main 8107feb(2026-12-16)이며 모든 근거를 소스 파일 줄 번호까지 대조했습니다.

## 하나의 저장소에 묶인 네 가지 구성 요소

저장소는 네 가지 배포 형태를 겸합니다. 첫째는 `skills/` 아래 SKILL.md 87개와 `commands/` 아래 명령 파일 17개로 구성된 스킬 번들입니다. 둘째는 `.claude-plugin/plugin.json` 매니페스트를 갖춘 Claude Code 플러그인(2.1.1), 셋째는 PyPI 패키지 `cbh`(2.1.0), 넷째는 `engine/` 디렉터리의 자동화 파이프라인입니다. 파이썬 코드는 `pyproject.toml` 의존성 목록이 비어 있을 정도로 표준 라이브러리만 사용하며 `requests`가 없으면 내장 urllib으로 동작합니다.

*[그림] 직접 작성한 구조도입니다. main 8107feb의 디렉터리 구성과 plugin.json, 설치 스크립트를 기준으로 정리했습니다.*

SKILL.md 87개 본문을 모두 합치면 1.7MB입니다. 각 파일은 프런트매터에 이름과 설명을 두고 본문에 점검 절차와 체크리스트를 담습니다. 슬래시 명령 17개는 `/hunt`, `/autopilot`, `/scope`, `/triage`, `/report`, `/recon`, `/chain`, `/diff` 등 사용자가 직접 호출하는 진입점입니다. `docs/disclosed-reports/` 아래에는 공개된 HackerOne 보고서 링크를 취약점 유형별로 묶은 마크다운 파일 48개가 배치되어 있습니다.

파이썬 코드 계층은 역할이 나뉩니다. `engine/`은 범위 판정(scope), 정찰(recon), 우선순위 산정(rank), 스킬 매핑(map)까지만 기본 수행하고 `--hunt` 플래그를 명시해야만 hunt, validate, report 단계로 넘어가며 hunt 실행은 `claude -p` 헤드리스 서브에이전트에 위임합니다. `cbh` CLI는 정찰, 트리아지, 증거 검증, 보고서 초안 생성을 명령줄에서 처리하고, `scripts/hunt.sh`는 `hunt <이름>` 실행 시 `~/Targets/<이름>/` 아래에 로컬 작업 디렉터리만 생성하는 오프라인 셸 함수입니다.

외부 연동 경로는 플러그인이 기동하는 HackerOne MCP 서버, 로컬 Burp Suite와 연결되는 Burp MCP, 공개 버그 바운티 범위 저장소인 `bounty-targets-data` 세 가지입니다.

*[그림] 저장소 README에 수록된 구조도 assets/architecture-overview.svg를 PNG로 렌더링한 화면입니다. 출처: Sachin Sharma / Claude-BugHunter*

### 외부 MIT 저장소에서 가져온 핵심 기반 스킬 8개와 명령 12개

스킬 출처는 `docs/credits.md`에 정리되어 있습니다. 저장소 저자가 직접 작성한 스킬이 58개, 커뮤니티 PR 기여분이 20개, 외부 저장소인 shuvonsec/claude-bug-bounty(MIT)에서 가져온 기반 스킬이 8개이며 슬래시 명령 17개 중 12개도 같은 외부 저장소에서 가져왔습니다. 주목할 대목은 외부에서 가져온 8개가 번들 전체의 중심축을 맡고 있다는 점입니다. 타 스킬에서 가장 많이 참조되는 상위 3개 스킬인 `triage-validation`, `security-arsenal`, `bug-bounty`와 핵심 진입 명령인 `/hunt`, `/autopilot`이 모두 외부 차용분이며, 저자는 그 위에 세부 취약점별 hunt-\* 스킬과 기업 플랫폼 스킬, 파이썬 엔진을 얹었습니다.

문서 간 수치 및 설명 불일치도 있습니다. credits 표는 58개, 20개, 8개를 나열한 뒤 합계를 86이 아닌 87로 적고 있으며, 루트 `NOTICE` 파일은 외부 커뮤니티 스킬을 직접 재배포하지 않는다고 적는 반면 credits 문서는 skills/와 commands/ 폴더에 직접 포함했다고 설명합니다. 구버전 `NOTICE` 문구가 갱신되지 않은 채 남은 상태입니다.

## 스킬 87개 분류와 모델 자동 호출 개방 구조

저장소의 `scripts/gen_skill_catalog.py` 분류 기준을 따르면 웹 취약점 유형별 `hunt-*` 스킬이 58개로 전체의 3분의 2를 차지합니다. 이어서 Okta, Microsoft 365 및 Entra, vCenter, SSL VPN, 클라우드 IAM, 모바일 앱 등 기업 인프라 대상 스킬이 10개, 보고서 작성 및 검증이 7개, 방법론이 7개, 정찰 및 OSINT가 5개입니다.

*[그림] 저장소 gen\_skill\_catalog.py 분류 기준을 적용한 분포이며 토큰 수는 tiktoken o200k 근사치입니다.*

본문 분량은 개수 비례와 다릅니다. 방법론 7개 본문 합계가 약 6.1만 토큰으로 hunt-\* 58개 합계(23.4만 토큰)의 4분의 1에 육박합니다. `bug-bounty`와 `bb-local-toolkit`이 각각 1,600줄 안팎이고 최대 단일 파일인 `osint-methodology`는 1,640줄, 약 2.3만 토큰에 달합니다. 자체 린터는 500줄 초과 시 `references/` 하위 문서로 분할하라고 경고하며 현재 11개 스킬이 이 경고 대상입니다.

### 인접 스킬 경계는 세밀하나 외부 일반 대화 차단 설정은 전무

프런트매터에는 표준 필드인 `name`, `description` 외에도 출처 목록인 `sources` 87개 전수, 인용 보고서 수인 `report_count` 67개, 선별 방식인 `curation` 3개가 기록됩니다. 87개 설명 문자열 총합은 52,690자, 중앙값은 599자이며 최단 설명은 114자인 `hunt-misc`입니다.

```
hunt-misc (114자)
Hunting skill for misc vulnerabilities. Built from public bug bounty reports.
Use when hunting misc on any target.
```

최장 설명인 1,016자 분량의 `hunt-auth-bypass`처럼 긴 항목들은 역할 정의, 호출 조건, 인접 스킬과의 역할 분담 순으로 구성됩니다. 87개 중 73개가 호출 시점 조건을 명시하고 14개는 인접 스킬과의 경계를 구분합니다. 예컨대 `hunt-spa-api` 설명 말미는 빌드 산출물 노출은 `hunt-source-leak`이 맡고 API 구버전 탐색은 `hunt-shadow-api`가 맡는다고 명시해 번들 내 중복 로드를 막습니다.

반면 보안 점검 외 일반 업무에서 호출을 막는 경계는 빠져 있습니다. 비호출 조건 문구는 내부 라우터인 `hunt-dispatch`의 직접 호출 금지 한 줄뿐이며, 모델의 임의 자동 호출을 차단하는 `disable-model-invocation` 프런트매터 설정을 사용한 스킬은 87개 중 단 하나도 없습니다. Claude Code 공식 사양상 해당 플래그를 켜면 상시 설명 목록에서도 빠지고 사용자가 명시적으로 호출할 때만 로드되지만, 현재는 87개 전체가 대화 주제만 겹치면 모델이 자동 호출할 수 있도록 열려 있습니다.

### 상호 참조 그래프와 컨텍스트 창을 넘는 일괄 호출 지침

스킬 본문 내 타 스킬 참조 횟수는 평균 6.4개입니다. 피참조 상위 3개는 결과 검증 관문인 `triage-validation` 51회, 도구 모음인 `security-arsenal` 31회, 기본 원칙인 `bug-bounty` 26회로 개별 취약점 탐색 뒤 단일 검증 관문으로 수렴하는 구조입니다.

중심 라우터인 `hunt-dispatch`는 74개 스킬을 가리킵니다. `/hunt` 실행 시 대상 기술 스택 지문을 판별해 우선순위를 매기고 플랫폼 스킬을 최대 8개까지 선택하도록 지시합니다(`SKILL.md:135-176`). 레드팀 모드의 기본 고정 묶음과 hunt 묶음 본문을 합치면 약 7.4만 토큰이며, 웹 앱 점검(WAPT) 모드는 60개 스킬 전체를 불러오라고 적혀 있어(`:229-262`) 그대로 로드할 경우 약 25만 토큰으로 20만 토큰 컨텍스트 창을 초과합니다. 미실행 정적 계산 기준이며 실제 세션의 부분 로드 여부는 확인하지 않았습니다.

## 상시 로드되는 설명 12,400토큰과 목록 예산 초과

Claude Code 스킬의 컨텍스트 비용은 상시 로드되는 프런트매터 설명 목록과 실제 호출 시에만 추가되는 본문 두 단계로 나뉩니다.

87개 설명을 이름과 설명 목록 형태로 결합해 실측하면 총 52,690자, tiktoken o200k 및 cl100k 근사치로 12,380~12,387토큰입니다. 플러그인 형태로 설치하면 접두어 `claude-bughunter:`가 붙어 약 12,905토큰으로 늘어납니다. 저장소의 `engine/agent.py:25` 주석 역시 스킬 활성화 시 에이전트당 약 12~15k 토큰이 소모되는 반면 성능 향상은 미미해 헤드리스 실행에서는 스킬을 비활성화한다고 직접 적고 있습니다.

*[그림] tiktoken o200k 근사 토큰 수와 공식 문서의 컨텍스트 창 1% 예산을 비교한 그래프입니다.*

Claude Code 공식 문서는 스킬 목록 예산이 모델 컨텍스트 창의 1%로 책정되며 단일 항목은 1,536자에서 잘리고 예산 초과 시 사용 빈도가 낮은 스킬 설명부터 제거해 이름만 남긴다고 설명합니다. 100만 토큰 창 기준 1%는 1만 토큰, 20만 토큰 창 기준 1%는 2,000토큰이므로 1.2만 토큰(5.3만 자) 규모인 이 번들 하나만 설치해도 기본 목록 예산을 초과합니다.

예산을 넘더라도 세션 오류가 발생하지는 않으나 일부 스킬 설명이 잘려 나가 자동 매칭 정확도가 떨어지고 기존에 설치해 둔 일반 개발용 스킬 설명까지 함께 밀려날 수 있습니다. `skillListingBudgetFraction` 설정이나 `SLASH_COMMAND_TOOL_CHAR_BUDGET` 환경 변수로 한도를 늘릴 수 있지만 그만큼 매 대화의 고정 입력 비용이 증가합니다.

### 일반 프런트엔드 개발 어휘와 겹치는 공격 스킬 설명 34개

토큰 비용보다 더 큰 문제는 용어 중첩입니다. 87개 설명 중 84개가 취약점 악용이나 인증 우회 같은 공격 어휘를 포함하지만, 동시에 34개 설명이 Next.js, React, Node, GraphQL, JWT, OAuth, CORS, WebSocket, 파일 업로드, SPA처럼 프런트엔드 개발자가 일상적으로 쓰는 기술 용어를 포함합니다. login이나 auth가 들어간 설명이 27개, API가 들어간 설명이 16개여서 평범한 OAuth 로그인 수정이나 업로드 API 구현 대화에서도 키워드가 겹칩니다.

실제 일반 코딩 세션에서 공격 스킬이 자동 로드되는 빈도는 미설치 상태라 실측하지 않았으나, `disable-model-invocation` 설정과 외부 업무 배제 지침이 모두 비어 있어 호출 경로가 열려 있는 점은 명확합니다. 업무용 개발 기기에 이 번들을 설치하지 말아야 할 핵심 이유입니다.

## 681건 인용 수치 대조와 무작위 표본 40건 검증

README 상단은 공개 보고서 패턴 681건 중 633건에 개별 인용 링크가 붙어 있다고 적는 반면, 같은 문서 37줄은 공개된 HackerOne 보고서 681건에서 선별했다고 적어 패턴 수와 보고서 수를 혼용합니다.

세부 기준을 적은 `docs/disclosed-reports/README.md`를 보면 스킬 프런트매터의 `report_count`는 패턴 파일 내 고유 보고서 링크 수이고 681은 별도로 정의한 패턴 수라고 설명합니다. 변경 이력을 추적하면 681은 5월 v2.0 배포 시 574에서 681로 갱신한 뒤 고정해 둔 값이며(`CHANGELOG.md:496`), 저장소 내부에 681개 항목을 재검산할 수 있는 목록 파일은 없습니다. 문서 수치 자동 검사 스크립트인 `check_doc_counts.py` 검사 대상에서도 681은 빠져 있습니다.

*[그림] docs/disclosed-reports/ 내 실제 링크를 재집계하고 고정 시드 무작위 표본 40건의 공개 JSON을 대조한 결과입니다.*

실물로 셀 수 있는 패턴 파일 48개의 HackerOne 링크를 직접 집계한 결과 파일별 고유 합계는 639건, 전체 중복 제거 고유 보고서 수는 633건이었습니다(2개 이상 파일에 중복 인용된 보고서 6건). 패턴 파일이 연결된 스킬들은 프런트매터 `report_count`와 실제 링크 수가 전수 일치했습니다. 반면 패턴 파일이 없는 스킬 19개 중 11개는 본문에도 HackerOne 링크가 없는데 `report_count` 합계 43건을 기재해 두었으며, 자체 린터(`lint_skills.py:261-284`)가 패턴 파일 존재 시에만 숫자를 대조해 검사를 통과하고 있었습니다. 전체 67개 스킬의 `report_count` 단순 합계는 682입니다.

### 고유 보고서 633건 중 무작위 표본 40건 대조 결과: 37건 일치, 3건 오분류

고유 링크 633건에서 난수 시드를 고정해 40건을 추출한 뒤 무인증 공개 엔드포인트인 `hackerone.com/reports/<번호>.json` 응답을 확인했습니다. 40건 모두 정상 공개 상태였으며 보고서 제목, 취약점 유형, 본문을 인용처 패턴 파일 분류와 대조한 결과 37건이 일치했습니다.

분류가 어긋난 3건은 다음과 같습니다. DOM XSS 보고서 1건과 postMessage 출처 검증 보고서 1건이 원격 코드 실행 문서인 `hunt-rce`의 추가 보고서 목록에 잘못 들어 있었고, 본문에 `graphql_secret_token` 문자열만 한 번 등장하는 무관한 보고서 1건이 `hunt-graphql` 목록에 포함되어 있었습니다. 키워드 검색 결과를 묶는 과정에서 섞인 오류로 보이며, 표본 중 14건은 원문이 비공개 요약 상태여서 제목과 메타데이터로만 대조했습니다.

공개 연도 분포를 보면 표본 40건 가운데 17건이 2020년 이전에 공개된 보고서여서 공격 원리는 유효하더라도 대상 제품 버전과 방어 환경은 현재와 차이가 있습니다.

## 실행 경로별 안전장치 강제 수준 검증

README는 본인 소유이거나 서면 허가를 받은 자산에만 사용하라고 명시하며 미검증 제3자 대상 입력 시 `triage-validation`의 7문항 관문이 자동 작동해 범위 승인 여부(Q3)를 확인한다고 설명합니다. 이 통제가 실제 코드로 구현되어 있는지 실행 경로별로 확인했습니다.

*[그림] main 8107feb 소스와 문서를 기준으로 분류한 표입니다. 코드 차단 항목 역시 해당 파이썬 모듈을 거치는 실행 경로에서만 작동합니다.*

### 파이썬 엔진과 CLI가 코드로 차단하는 영역

엔진의 범위 판정 모듈인 `engine/scope.py`는 제외 규칙을 우선 적용하고 어떤 허용 규칙에도 맞지 않으면 기본 거부합니다(`:321-327`). 격리 샌드박스에서 직접 호출해 검증한 결과 허용 대상인 `api.example.com`만 통과했고 제외 규칙 대상인 `admin.example.com`과 미등록 도메인인 `evil.com`은 모두 차단되었습니다. URL authority 구간의 백슬래시 파싱 차이를 악용한 우회 취약점(GHSA-9583-mjmp-hpcj)도 11월에 패치되었으며, 공개 범위 데이터를 가져오는 `cbh scope import` 역시 모호한 자산 표현식은 자동 허용 규칙에서 제외합니다.

엔진 내부 실행 가드도 코드로 강제됩니다. 범위 밖 대상에는 hunt 서브에이전트를 기동하지 않고(`engine.py:288`), 취약점 재현 검증기는 부작용 없는 단일 GET 요청만 전송하며(`verifier.py:7-25`), 상태 변경 가능성이 있는 능동 정찰은 `--allow-intrusive` 플래그가 있어야만 실행됩니다(`recon.py:726`). 번들된 HackerOne MCP 서버 역시 공개 조회 도구 4개와 인증 조회 도구 3개 모두 읽기 전용이며 보고서 자동 제출 기능은 없습니다.

### 프롬프트 지시에만 의존하는 대화형 실행과 서브에이전트 권한

엔진의 `--hunt` 단계가 헤드리스 에이전트를 띄우는 `engine/agent.py:28-35` 코드는 `claude -p --permission-mode bypassPermissions --allowedTools "Bash(curl:*) Bash(python3:*) …"` 조합을 사용합니다. Claude Code 공식 CLI 문서를 보면 `--allowedTools`는 승인 프롬프트를 생략할 도구 목록일 뿐 사용 가능 도구 자체를 제한하려면 `--tools`를 써야 하며, 권한 모드 문서는 컨테이너 및 VM 전용인 bypassPermissions 모드에서 allow 규칙이 효력을 갖지 않는다고 명시합니다. 문서 사양대로라면 도구 제한이 작동하지 않으며 범위 통제는 프롬프트 텍스트(`engine.py:76-90`)와 종료 후 로그를 훑는 `_scope_audit` 사후 감사에 의존하게 됩니다.

일반 대화형 슬래시 명령은 프롬프트 의존도가 더 높습니다. `/hunt` 명령 문서는 시작부터 교전 승인 완료 상태를 전제로 삼고 사전 허가가 대역 외에서 이미 확인되었다고 가정하므로 사용자에게 재확인하지 않습니다(`commands/hunt.md:44-49`). 범위 확인 명령인 `/scope`, 7문항 검증 관문, 서브에이전트에 범위 데이터를 전달하라는 `hunt-dispatch` 지침 모두 모델이 스스로 준수해야 하는 텍스트 규칙이며, 실질적인 실행 제동 장치는 번들이 아니라 호스트 Claude Code의 셸 명령 승인 창입니다.

### 구현 코드 없이 문서에만 적힌 속도 제한과 회로 차단기

`/autopilot` 명령 문서의 Safety Guarantees 절은 초당 요청 1회 제한, 연속 오류 시 중단하는 회로 차단기, PUT 및 DELETE 요청 전 사용자 승인을 보장한다고 적고 있으나(`commands/autopilot.md:63-70`), `engine/`과 `cbh/` 코드 전체에서 이를 강제하는 구현체는 확인되지 않았습니다.

### 단순 키워드 유무만 검사하는 CLI 트리아지 관문

7문항 검증 관문을 파이썬 코드로 옮긴 `cbh triage` 명령 역시 소스 주석에 휴리스틱 한계(heuristic ceiling)가 명시되어 있습니다(`cli.py:688`). 실제 검증력을 확인하기 위해 네트워크 차단 샌드박스에서 대상 `example.com`, 요청 `GET /profile`, 영향도 low, 응답 내 토큰 노출 한 줄만 적은 재현 절차 없는 9줄짜리 합성 텍스트를 입력했습니다.

*[그림] macOS sandbox-exec로 외부 네트워크를 차단하고 가짜 HOME 환경에서 실행한 실제 터미널 출력입니다.*

실험 결과 7개 문항 모두 YES로 통과했습니다. 범위 포함 여부를 묻는 Q3 검사는 본문에 `target:`, `scope`, `asset:` 같은 단어만 들어 있으면 통과 처리하므로(`cli.py:779-830`) 보고서 작성 전 자가 점검표 이상의 보안 통제 기능은 없습니다.

## 설치 경로별 호스트 변경 사항과 미제거 잔여물

제공되는 설치 경로는 `scripts/install.sh`(Windows는 `install.ps1`) 복사 설치, Claude Code `/plugin install`, 파이썬 CLI 단독 설치인 `pipx install claude-bughunter` 세 가지입니다. 설치 스크립트와 MCP 설정 스크립트 전문을 정적 분석하고 공식 플러그인 문서와 대조했습니다.

*[그림] install.sh, install.ps1, setup\_harness\_mcp.py 코드와 Claude Code 공식 플러그인 사양을 대조해 정리한 표입니다.*

### 복사 설치: 다중 에이전트 폴더 복사와 평문 토큰 기록

기본 복사 설치는 스킬 87개 폴더를 `~/.claude/skills/`에, 명령 17개를 `~/.claude/commands/`에 복사하며(`install.sh:212-229`), 동일 파일명에 내용이 다를 경우 `~/.claude/install-backups/<시각>-XXXXXX/`에 백업본을 만듭니다. 그러나 `hunt.sh`는 `~/.claude/scripts/`에 백업 없이 덮어쓰고(`:232-236`), `--no-shell` 옵션을 주지 않으면 `$ZDOTDIR/.zshrc`, `~/.zshrc`, `~/.bashrc` 중 첫 파일(Windows는 PowerShell `$PROFILE`)에 `source` 구문을 추가한 뒤(`:238-263`) 설치 목록을 `~/.claude/.skill-manifests/claude-bughunter.txt`에 기록합니다.

`--all` 플래그를 주면 호스트의 타 에이전트 환경까지 탐색해 `~/.agents/skills`, `~/.hermes`, `~/.gemini/config` 경로에도 스킬을 일괄 복사하며(`:145-164`, `:287-342`), `~/.agents` 사본은 타 하네스 길이 제한에 맞춰 1,024자 초과 설명을 잘라 저장합니다.

`--burp-mcp`나 `--hackerone-mcp` 옵션을 추가하면 `setup_harness_mcp.py`가 `~/.claude.json`의 기존 Burp MCP 설정을 읽어(`:32`) OpenCode JSON, Codex TOML, AntiGravity JSON 설정 파일에 병합하고 `.bak-<시각>-NNN` 백업을 남깁니다. 이때 주의할 지점은 `:90` 줄입니다. 실행 셸에 `HACKERONE_API_USERNAME`과 `HACKERONE_API_TOKEN` 환경 변수가 설정되어 있으면 해당 비밀값을 일반 설정 파일에 평문으로 기록합니다.

### 제거 스크립트 실행 후에도 남는 평문 토큰과 심볼릭 링크 덮어쓰기

`--uninstall` 옵션은 매니페스트 기반으로 파일을 삭제하면서 비정상 경로를 건너뛰고(`:95-98`, 이슈 #282 패치) 타 번들과 공유 중인 스킬은 보존하며 셸 설정에서도 추가했던 두 줄만 `sed`로 제거한 뒤 `.bak` 파일을 남깁니다. 하지만 설치 백업 디렉터리와 타 에이전트 MCP 설정 항목, 그 안에 평문으로 적힌 API 토큰은 삭제하거나 복원하지 않습니다.

명령 파일 복사 로직에서 기존 대상이 심볼릭 링크일 경우 백업 조건문을 건너뛰고(`:221`) 직후 실행되는 `cp`가 링크를 따라가 원본 파일을 덮어쓰는 버그가 있습니다(`:226`). dotfiles 저장소 파일을 `~/.claude/commands/`에 심볼릭 링크로 연결해 둔 환경에서 파일명이 겹치면 원본이 훼손될 수 있습니다(임시 디렉터리에서 표준 `cp` 동작만 별도 검증).

### 플러그인 설치: 캐시 폴더 복사와 상시 MCP 프로세스 기동

README는 플러그인 설치 시 `~/.claude` 아래에 파일이 복사되지 않는다고 설명하지만(`README.md:54`), Claude Code 공식 문서에 따르면 플러그인 설치 역시 `~/.claude/plugins/cache/<마켓>/<플러그인>/<버전>/` 경로에 전체 사본을 저장합니다. 개별 스킬 폴더에 흩어지지 않고 `enabledPlugins` 설정과 플러그인 제거 명령으로 일괄 정리된다는 점만 다릅니다.

플러그인 활성화 시에는 `plugin.json`에 선언된 `python3 ${CLAUDE_PLUGIN_ROOT}/mcp/hackerone/server.py` 명령으로 HackerOne MCP 서버 프로세스가 상시 기동됩니다. 서버 코드 확인 결과 초기 기동 시에는 표준 입력만 대기하며, 도구 호출 시에만 공개 엔드포인트인 `hackerone.com/graphql` 또는 Basic 인증 기반 `api.hackerone.com/v1/hackers`로 통신합니다. 플러그인 경로의 API 토큰은 설치 시 입력받는 `userConfig`의 `sensitive` 필드로 지정되어 시스템 자격 증명 저장소에 보관됩니다.

### 실행 중 생성되는 디렉터리와 스킬 본문 내 전역 패키지 설치 지시

사용 중 생성되는 데이터 폴더도 제거 스크립트 대상 밖입니다. `hunt <이름>` 실행 시 `~/Targets/<이름>/`, 엔진 구동 시 `~/.bughunter-engagements/`, 범위 데이터 동기화 시 `~/.cache/claude-bughunter/`, 메모리 옵션 활성화 시 `~/.claude/bughunter/` 디렉터리가 각각 남습니다.

더 큰 호스트 변경 요인은 스킬 본문에 적힌 외부 도구 설치 명령입니다. `pip install`이 14개 스킬에 38줄, `brew install`이 11개 스킬에 21줄, `go install`이 7개 스킬에 9줄, `npm -g`가 2개 스킬에 3줄 포함되어 있으며 `~/tools`와 `~/wordlists` 구성을 전제하고 `web2-recon`은 API 키를 `~/.zshrc`에 추가하라고 안내합니다(`SKILL.md:18-19`). 실제로 지난 11월 공개된 보안 권고 GHSA-7r2g-4cwq-g66g는 스킬 본문이 설치를 지시한 패키지가 PyPI에서 악성 의심으로 격리되면서 발행된 사례로, 마크다운 스킬 속 설치 명령 한 줄도 공급망 위험 경로가 됨을 보여 줍니다.

## 스킬 내부 파이썬 스크립트와 로컬 대시보드 취약점 이력

마크다운 문서 외에 `skills/offensive-osint/scripts/` 경로에는 실행 가능한 파이썬 스크립트 세 개가 들어 있습니다.

- `secret_scan.py`는 정규식 48개로 로컬 파일 내 비밀값 패턴을 탐지하는 완전 오프라인 스크립트입니다.
- `h1_reference.py`는 `hackerone.com/graphql`에 공개 보고서를 질의하면서 일반 웹 브라우저처럼 보이도록 위장한 User-Agent, Origin, Referer 헤더를 붙여 전송합니다(`:49-54`).
- `dashboard.py`는 기본 `127.0.0.1:8765`에 열리는 로컬 웹 서버로 `--host 0.0.0.0` 외부 바인딩 옵션을 지원하며 내부에서 `h1_reference.py`를 서브프로세스로 실행합니다.

이 로컬 대시보드에서 11월 말 두 건의 보안 권고가 발생했습니다. 초기 구현에 인증과 Host 헤더 검증이 빠져 있어 사용자가 브라우저에서 악성 웹페이지를 열기만 해도 DNS 리바인딩 공격으로 로컬 파일을 읽고 스캔된 비밀값을 탈취할 수 있었습니다. 로컬호스트 전용 개발 서버라도 Host 및 Origin 검증이 필수라는 점을 잘 보여 줍니다.

## 11월 공개 보안 권고 5건과 PyPI 배포판 버전 격차

저장소에는 2026년 11월 25일부터 29일 사이 공개 및 패치된 보안 권고 다섯 건이 등록되어 있습니다.

| 심각도 | 권고 | 무엇이었나 |
| --- | --- | --- |
| high | GHSA-pmmw-qpcm-xcgj | 엔진 정찰 모듈이 점검 대상 사이트 URL에 삽입된 셸 명령을 사용자 기기에서 실행하던 취약점 |
| medium | GHSA-4wf7-g5hc-fwv5 | OSINT 대시보드 스캔 API가 임의 Host 및 Origin 요청을 허용해 탐지한 비밀값을 반환하던 취약점 |
| medium | GHSA-vf2h-gj32-wqpj | 대시보드 무인증 및 Host 미검증으로 DNS 리바인딩을 거친 로컬 파일 열람 및 비밀값 유출이 가능하던 취약점 |
| medium | GHSA-9583-mjmp-hpcj | URL authority 구간의 백슬래시 파서 해석 차이로 범위 검사를 우회하던 취약점 |
| low | GHSA-7r2g-4cwq-g66g | 스킬 문서가 현재 PyPI에서 격리 조치된 이름의 패키지 설치를 지시하던 공급망 위험 |

가장 치명적인 항목은 첫 번째인 점검 대상 응답을 통한 호스트 명령 실행으로, [Decepticon](2026-12-16-decepticon.html) 분석에서 확인한 역방향 공격 위험과 동일한 구조입니다. 취약점을 투명하게 공개한 점은 긍정적이나 배포 관리에는 공백이 있었습니다. 12월 12일 등록된 이슈 #442가 v2.1.0 릴리스 태그에 공개된 보안 패치들이 누락되었다고 지적한 뒤에야 12월 15일 v2.1.1 태그가 올라왔고, 12월 16일 기준 PyPI의 `claude-bughunter` 패키지는 여전히 2.1.0에 머물러 있어 pipx 설치 시 패치 반영 여부를 별도로 확인해야 합니다.

## 격리 샌드박스에서 직접 실행한 정합성 검사와 765개 테스트

저장소 관리 도구 가운데 가장 완성도가 높은 부분은 문서 및 수치 정합성 검사 스크립트들입니다. 모든 대상 스크립트의 소스를 먼저 읽어 네트워크 요청과 홈 디렉터리 접근이 없음을 확인한 뒤, macOS `sandbox-exec`로 외부 통신을 차단하고 가짜 `HOME`과 작업 폴더 내부 임시 쓰기만 허용해 저장소 사본에서 실행했습니다.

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

개별 실행 결과는 다음과 같습니다.

- `lint_skills.py`는 프런트매터 규격, 파일명 규칙, 인용 링크 수를 검사하며 87개 스킬에서 오류 0건, 500줄 초과 경고 11건을 출력했습니다. 파일 상단 주석(`:13`)은 500줄 초과를 오류로 적고 있으나 실제 코드(`:327-328`)는 경고로 처리합니다.
- `check_doc_counts.py`는 README, 하위 문서, 아키텍처 SVG 파일 내부에 적힌 수치 55개를 실제 디렉터리 파일 개수와 대조하며 오류 0건으로 통과했습니다. 문서 내 숫자의 노후화를 막는 실용적인 기법이나 앞서 확인한 681 수치는 검사 대상에서 제외되어 있습니다.
- `scan_identifiers.py`는 실제 고객사나 비공개 점검 대상 식별자가 스킬 문서에 섞이지 않았는지 검사하며, 비교 대상 이름 7개를 SHA 해시로만 보관해 검사 코드 자체에서 고객사명이 노출되지 않도록 설계되어 있습니다(472개 파일 스캔 결과 일치 0건).
- `gen_skill_index.py --check`와 `gen_skill_catalog.py --check`는 색인 및 카탈로그 문서의 최신 동기화 여부를 검증하며 두 검사 모두 통과했습니다.
- 단위 테스트는 엔진 454개, `tests/` 296개, `scripts/` 12개, 연구 보고서 검증 3개까지 총 765개가 통과했습니다(건너뜀 5개, 실제 설치 스크립트를 구동하는 테스트 2종은 제외).
- 엔진의 오프라인 모의 실행인 `--mock` 모드를 내장 localhost 예제로 구동한 결과 공격 표면 3개, 후보 2개, 검증 완료 1개까지 외부 통신 없이 전 단계가 정상 연결되었습니다.

### 자체 기준선 평가 결과: 스킬 활성화에 따른 추가 해결 문제 0건

저장소의 `eval/BASELINE.md`에는 연습용 취약 웹 앱인 Juice Shop 3문항을 동일 모델(claude-opus-4-8)에서 스킬 유무만 달리해 풀이한 자체 실험 기록이 실려 있습니다. 두 조건 모두 3문항을 전부 해결했고 스킬 활성화 쪽이 1턴과 0.076달러를 더 썼습니다. 저자들은 문항 난이도가 낮아 스킬 효용성이 아닌 파이프라인 건전성만 확인한 결과라고 적고 있으며 엔진 README 역시 실측상 스킬의 성능 기여가 미미해 기본 비활성화한다고 밝히고 있어, 현재 저장소 내부에는 87개 스킬이 실제 탐지 성능을 높인다는 정량 증거가 없습니다.

## 라이선스 이원화 구조와 저장소 운영 지표

라이선스는 이원화되어 있어 `*.py`, `*.sh` 등 실행 코드는 MIT를 따르고 마크다운 스킬 문서와 단어 목록, 정규식 목록은 CC BY 4.0을 따릅니다. 전체 커밋 501개 중 126개(25%)는 스타 추이 그래프를 갱신하는 github-actions 봇 커밋이고 168개(34%)에 Claude 공동 작성 표기가 붙어 있습니다. 주 작성자 Sachin Sharma 명의 커밋 281개는 GitHub 계정 두 개(elementalsouls 188개, injectifytest 93개)에서 올라온 합산치입니다.

월별 커밋 추이는 5월 69개, 6월 71개 이후 7월 7개로 급감했다가 11월 144개, 12월 96개로 재개되었으며 최근 4주간 225개, 최근 1주간 38개가 반영되었습니다. 전체 이슈 86건 중 미해결은 8건이고 최근 종료된 34건의 처리 시간 중앙값은 18.4시간이며 PR 354건 중 170건이 병합되었습니다. 정식 릴리스는 5월 25일 v2.0, 6월 5일 v2.1, 12월 15일 v2.1.1 세 차례뿐이고 README에는 ApiSmart와 ThreatWatch360이 후원사로 기재되어 있습니다. 이슈 대응은 빠르나 수개월 간격으로 몰아서 작업하는 패턴 탓에 main 브랜치와 배포 버전 간 시차가 자주 벌어집니다.

## README 내 Anthropic 정책 안내와 현행 공식 문서의 불일치

README 하단(`README.md:212-218`)에는 승인된 보안 점검도 모델 안전 필터에 차단될 수 있으니 무료 프로그램인 Cyber Verification Program(CVP)을 신청하라는 안내와 Opus 5 일부 요청이 Opus 4.8로 우회된다는 설명이 적혀 있습니다. 2026-12-16 기준 공식 문서와 대조한 결과는 다음과 같습니다.

- README의 실시간 사이버 안전장치 링크는 현재 2026년 10월 6일 갱신된 Cyber Verification Program 안내 페이지로 연결되며, README가 직접 인용 부호로 감싼 취약점 익스플로잇 및 공격 도구 개발 문구는 현행 공식 페이지에 존재하지 않습니다.
- README는 CVP를 무료(free)라고 소개하나 현행 공식 페이지에는 무료 표기가 없고 오히려 Free 요금제에서는 신청할 수 없으며 별도 심사와 신원 확인을 거친다고 명시되어 있습니다.
- 예외 허용 불가 금지 행위 목록도 다릅니다. README는 대량 데이터 유출과 랜섬웨어 제작만 적고 있으나 공식 페이지는 데이터 및 시스템 대량 파괴, 서비스 거부 공격, 물리적 피해, 갈취, 선거 개입, 악의적 목적 요청을 명시합니다.
- 모델 자동 전환 설명은 현행 공식 문서와 일치합니다. Opus 5 및 Opus 5.5에서 익스플로잇 생성, 바이너리 취약점 스캔, 침투 테스트로 분류된 요청은 Opus 4.8로 라우팅될 수 있으며 응답에 처리 모델이 표시되고 Settings > Capabilities 또는 Claude Code의 Config > MODEL & OUTPUT에서 끌 수 있습니다.

공식 정책 문서 개정을 저장소 README가 반영하지 못한 상태로 보이며, 모델 이용 약관과 검증 프로그램 요건은 반드시 Anthropic 공식 문서를 직접 확인해야 합니다.

## 방어자 관점과 프런트엔드 보안 점검 활용법

번들을 설치하지 않더라도 보안 방어 관점에서 참고할 자료가 풍부합니다. 87개 스킬 이름과 설명 목록 자체가 외부 모의해킹 담당자나 공격 에이전트가 우선 탐색하는 공격 표면 목차이며, 보고서 수리 및 반려 기준을 정리한 `triage-validation`의 7문항은 사내 취약점 제보 분류 기준으로도 활용할 수 있습니다. 점검 중 방어팀 탐지 징후를 파악하는 `mid-engagement-ir-detection` 문서는 관제 대응이 공격자에게 어떻게 노출되는지 점검하게 해 줍니다.

프런트엔드 개발자가 곧바로 점검 항목으로 삼을 만한 설명도 구체적입니다. `hunt-spa-api`는 SPA 클라이언트 번들이 백엔드 라우트 전체 지도를 브라우저로 내려보낸다는 점을 짚고, `hunt-source-leak`은 소스맵과 `.env`, `.git`, `asset-manifest` 같은 빌드 산출물 노출을 다룹니다. 로그인 및 OAuth, 파일 업로드, CORS, GraphQL, WebSocket 관련 스킬 목차를 배포 전 자체 보안 점검 순서표로 활용할 수 있습니다.

### 업무용 기기 설치 여부 읽기 전용 확인 절차

사내 개발 기기에 해당 번들이 설치된 적이 있는지 감사할 때는 설치 스크립트가 흔적을 남기는 경로들을 읽기 전용으로 조회하면 됩니다. 아래 확인 기준은 정적 분석한 설치 코드에서 도출했으며 본문 작성 중 별도 기기에서 실행하지는 않았습니다.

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

설치 흔적이 발견되면 `install.sh --uninstall` 또는 플러그인 제거 명령을 실행한 뒤 자동 삭제되지 않는 설치 백업 폴더, 타 에이전트 MCP 설정 항목 및 평문 토큰, `~/Targets` 폴더, 스킬 본문 지시로 설치된 전역 패키지들을 수동 정리해야 합니다. 즉시 제거하기 어려운 상황이라면 Claude Code 실행 시 `--disable-slash-commands`로 세션 스킬 로드를 끄고 `--strict-mcp-config`로 플러그인 내장 MCP 서버 기동을 차단할 수 있습니다.

## 정적 분석과 격리 검사로 확인한 사실 요약

### 코드와 파일로 직접 확인한 사실

- 스킬 87개와 슬래시 명령 17개로 구성되며 설명 총합은 52,690자, tiktoken 근사 약 12,400토큰입니다(저장소 주석 표기 12~15k 토큰).
- `disable-model-invocation` 설정을 적용한 스킬은 0개이고 외부 업무 배제 문구는 `hunt-dispatch` 한 줄뿐이며, 설명 34개가 일상 프런트엔드 개발 용어를 포함합니다.
- 681건은 5월에 고정된 패턴 수로 저장소 내 재집계 목록이 없으며, 실제 고유 보고서 링크는 633건이고 무작위 표본 40건 중 37건이 취약점 분류와 일치했습니다.
- 범위 판정, 범위 가져오기, 엔진 디스패치, 단일 GET 증거 재현, 능동 탐색 제한은 파이썬 코드가 차단하고 MCP 서버에는 제출 도구가 없습니다. 반면 대화형 `/hunt` 사전 승인 확인과 `/autopilot` 속도 제한 및 회로 차단기는 구현 코드가 없습니다.
- `cbh triage` CLI는 키워드 존재 여부만 검사해 근거 없는 9줄 합성 텍스트를 7문항 모두 통과시켰습니다.
- 복사 설치는 셸 설정 파일에 두 줄을 추가하며 `--uninstall` 실행 후에도 타 에이전트 MCP 설정과 평문 API 토큰, 설치 백업 폴더가 남습니다.
- 공식 사양상 플러그인 설치 역시 `~/.claude/plugins/cache` 아래에 파일 사본을 생성하므로 README의 미복사 설명과 다릅니다.
- README 하단 Anthropic CVP 안내의 인용 문구, 무료 표기, 절대 금지 행위 목록이 현행 공식 문서와 다릅니다.

### 코드와 문서상 추정되나 재현하지 않은 위험

- 일반 대화형 Claude Code에서 로그인, OAuth, 파일 업로드 기능을 개발할 때 키워드 중첩과 자동 호출 허용 설정 탓에 공격 스킬 본문이 로드될 수 있습니다.
- 엔진 hunt 서브에이전트는 bypassPermissions 모드로 실행되어 공식 문서 사양상 `--allowedTools` 목록이 도구 실행을 제한하지 못할 가능성이 높습니다.
- 동일 이름의 기존 명령 파일이 심볼릭 링크일 경우 복사 설치 시 `cp`가 링크 원본 파일을 덮어쓸 수 있습니다.
- WAPT 모드 지침대로 60개 스킬 본문을 모두 불러오면 약 25만 토큰에 달해 20만 토큰 컨텍스트 창을 초과합니다.

### 정적 분석으로 확인할 수 없는 항목

- 실제 대화형 세션에서 모델이 프롬프트에 적힌 범위 확인, 7문항 검증, 요청 속도 제한을 준수하는 비율은 미실행으로 알 수 없습니다.
- 목록 예산 초과 시 기존 사용자 스킬과 번들 스킬 중 어느 항목이 먼저 잘리는지와 비공개 Claude 토크나이저 기준 정확한 토큰 수는 확정할 수 없습니다.
- PyPI에 등록된 2.1.0 배포본에 11월 공개 보안 패치가 포함되어 있는지는 별도 패키지 대조 전까지 알 수 없습니다.
- 고정 수치인 681개 패턴의 개별 항목 목록은 저장소 안에 없습니다.

## 최종 판정: 업무용 기기 설치 배제, 번들 품질 관리 구조만 참고

개인 장비나 외부와 격리된 환경에서 대규모 스킬 번들 설계 참고서로만 살펴보고 업무용 기기에는 설치하지 않는다는 결론을 내렸습니다. 근거는 다섯 가지입니다.

- 번들 정합성 관리 기법은 참고할 가치가 큽니다. 인용 링크 수와 `report_count` 일치 검사, 문서 내 수치 55개를 실물과 대조하는 `check_doc_counts.py`, 해시 기반 민감 식별자 스캐너, 인접 스킬 경계 명시, 765개 단위 테스트를 갖추고 있습니다.
- 상시 컨텍스트 비용이 과도합니다. 설명 목록만 약 1.2만 토큰에 달해 기본 목록 예산을 단일 번들로 초과하며 저장소 자체 평가에서도 스킬 활성화에 따른 성능 향상 증거가 아직 없습니다.
- 87개 전체가 모델 자동 호출 상태로 열려 있고 설명 34개가 일상 프런트엔드 용어와 겹쳐 일반 업무 대화에 공격 스킬이 개입할 경로가 열려 있습니다.
- 대화형 실행의 안전장치가 텍스트 지시에만 머물러 있습니다. `/hunt`는 사전 승인을 확인하지 않고 `/autopilot`의 안전 보장 항목은 코드에 없으며 코드 차단은 파이썬 엔진과 CLI 경로에만 적용됩니다.
- 제거 스크립트를 돌려도 외부 에이전트 MCP 설정과 평문 토큰, 설치 백업, 작업 폴더, 스킬 본문 지시로 설치된 전역 도구들이 기기에 남습니다.

향후 자동 호출 비활성화가 기본값으로 전환되고 대화형 속도 제한이 코드로 구현되며 스킬 활성화의 정량적 성능 향상이 입증되면 재검토할 수 있습니다.

## 설계 참고 및 활용 시나리오

### 대규모 스킬 번들의 문서 및 수치 자동 검수 파이프라인 구축 (일부 실행)

인용 링크 수와 프런트매터 `report_count` 일치 규칙, 문서 내 수치를 실물 파일과 맞추는 `check_doc_counts.py`, 대조군 식별자를 해시로만 보관하는 `scan_identifiers.py` 구조는 일반 스킬 저장소에도 그대로 도입할 만합니다. 세 스크립트 모두 격리 샌드박스에서 동작을 직접 검증했으며 타 저장소 이식까지는 진행하지 않았습니다.

### 보유 스킬 목록의 상시 컨텍스트 예산 계측 (직접 실행)

프런트매터 설명을 목록 문자열로 이어 붙여 글자 수와 tiktoken 근사 토큰을 구한 뒤 모델 컨텍스트 창 1% 예산과 비교하는 절차입니다. 본문에서 87개 스킬 전체에 직접 적용해 예산 초과 여부를 판별했습니다.

### 사내 개발 기기의 비인가 보안 번들 설치 여부 감사 (아이디어)

본문에 정리한 호스트 잔류 경로 표를 기준으로 스킬 디렉터리, 셸 초기화 스크립트, 플러그인 캐시, 타 에이전트 MCP 설정 파일을 순서대로 읽기 전용 점검하는 방식입니다. 실제 업무 기기 대상 감사는 수행하지 않았습니다.

### 웹 애플리케이션 배포 전 자체 보안 점검 순서표 구성 (아이디어)

스킬 카탈로그의 취약점 분류를 외부 점검자의 우선 탐색 목록으로 삼아 JS 번들 및 소스맵 노출, 로그인과 OAuth 흐름, 파일 업로드, CORS, GraphQL 순서로 자체 서비스를 점검하는 활용법입니다.

### 외부 문서 및 스킬 번들의 인용 수치 무작위 표본 검증 (직접 실행)

전체 고유 인용 링크를 재집계해 대표 수치와 대조하고 고정 시드 무작위 표본을 공개 API로 조회해 분류 일치율을 확인하는 방법입니다. 본문에서 40건 표본 대조로 오분류 3건을 실제로 찾아냈습니다.

## 정리 및 오프라인 검사 실행 명령

Claude-BugHunter는 인용 링크 검증, 문서 숫자 자동 대조, 765개 단위 테스트, 투명한 보안 권고 공개 등 체계적인 스킬 번들 관리 기법을 보여 줍니다. 그러나 87개 전체 자동 호출 허용과 약 1.2만 토큰의 상시 설명 부담, 프롬프트에만 의존하는 대화형 안전장치, 제거 후 남는 평문 토큰 등 사용자 환경 보호 설계는 미흡합니다.

따라서 업무 기기에는 설치하지 말고 개인 장비나 외부망과 분리된 가상 머신에서 허가된 연습 대상에만 제한적으로 검토해야 합니다. 설치 없이 번들 검증 구조만 살펴보려면 저장소를 클론해 아래 오프라인 검사 스크립트만 실행해 볼 수 있으며 본문에서는 격리 샌드박스 안에서 실행했습니다.

```
# 읽기만: 설치 스크립트·플러그인·pipx는 쓰지 않아요
git clone --filter=blob:none https://github.com/elementalsouls/Claude-BugHunter
cd Claude-BugHunter
python3 -I scripts/lint_skills.py              # 스킬 87개 형식 검사
python3 -I scripts/check_doc_counts.py         # 문서 숫자 검사
python3 scripts/gen_skill_index.py --check     # 색인이 최신인지
```

## 부록: 정적 분석 및 격리 검사 기록

|  |  |
| --- | --- |
| 분석 환경 | macOS, Apple M5 Pro 48GB 환경에서 설치 스크립트, 플러그인, pipx, hunt.sh, MCP 서버, 대시보드는 일절 실행하지 않았습니다. 오프라인 정합성 검사와 단위 테스트만 저장소 사본에서 `sandbox-exec` 격리(외부 네트워크 차단, 가짜 HOME, 작업 폴더 내 임시 경로만 쓰기 허용)로 실행했으며 외부 공격 대상 접속은 하지 않았습니다. |
| 본 버전 | main 8107feb (2026-12-16), plugin.json 2.1.1, PyPI claude-bughunter 2.1.0 |
| 라이선스 및 스타 | MIT 코드 및 CC BY 4.0 문서와 단어 목록, 스타 38,774개, 포크 3,615개 (2026-12-16) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-bughunter` (약 10MB, blob 필터 적용, 커밋 501개) |
| 작업 폴더 외부 잔여물 | 없음. 모든 검사는 작업 기록 폴더 내부 사본과 가짜 HOME에서 실행한 뒤 삭제했습니다. |
| 제외한 테스트 | `tests/test_installer_backup_paths.py`와 `scripts/test_uninstall_safety.sh`는 가짜 HOME 내부라도 실제 설치 스크립트를 구동하므로 제외했고, eval 하네스는 연습 서버 기동과 외부 모델 호출이 수반되어 제외했습니다. |
| 토큰 어림 | tiktoken o200k\_base 및 cl100k\_base 근사치이며 실제 비공개 Claude 토크나이저 결과와 소폭 차이가 날 수 있습니다. |
| 그림 출처 | readme-architecture 이미지는 [Claude-BugHunter assets/architecture-overview.svg](https://github.com/elementalsouls/Claude-BugHunter/blob/main/assets/architecture-overview.svg)(Sachin Sharma)를 PNG로 렌더링했으며 구조도, 분류 분포, 컨텍스트 예산, 인용 대조, 안전장치 분류표, 호스트 잔류 파일 표는 직접 작성했고 triage 출력은 실제 샌드박스 실행 결과를 캡처했습니다. |
| 참고한 공식 문서 | Claude Code 공식 문서(skills, plugins-reference, plugins loading, plugins security, discover-plugins, cli-reference, permission-modes), Claude 도움말 센터 Cyber Verification Program 안내 및 모델 전환 안내 문서, 이상 모두 2026-12-16 확인 |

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
