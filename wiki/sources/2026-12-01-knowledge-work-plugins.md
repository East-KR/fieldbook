---
name: 2026-12-01-knowledge-work-plugins
description: "원문 글: knowledge-work-plugins, 역할별 플러그인 22개. Anthropic이 Claude Cowork와 Claude Code용으로 공개한 직무별 플러그인 모음입니다. 단일 플러그인 폴더 안에 스킬, 슬래시 명령, MCP 커넥터 설정이 마크다운과 JSON 파일만으로 묶여 있습니다."
metadata:
  type: "article"
  title: "knowledge-work-plugins, 역할별 플러그인 22개"
  date: "2026-12-01"
  repo: "anthropics/knowledge-work-plugins"
  tags: ["AI×FE", "플러그인", "에이전트 스킬", "MCP", "접근성", "문서 정리"]
  reading_minutes: 25
  byline: "github.com/anthropics/knowledge-work-plugins 읽는 데 25분 릴리스 없음, 커밋 0f94653 (2026-11-30)"
  human_page: "../../site/2026-12-01-knowledge-work-plugins.html"
---

# knowledge-work-plugins, 역할별 플러그인 22개

Anthropic이 Claude Cowork와 Claude Code용으로 공개한 직무별 플러그인 모음입니다. 단일 플러그인 폴더 안에 스킬, 슬래시 명령, MCP 커넥터 설정이 마크다운과 JSON 파일만으로 묶여 있습니다.

## 요약

Anthropic이 Claude Cowork와 Claude Code용으로 공개한 22개 직무별 플러그인 모음입니다. 외부 커넥터 없이 단독 실행한 개발 및 디자인 스킬이 합성 코드 결함을 정확히 잡아냈으며 간결한 패키지 규격은 사내 팀 스킬 배포 틀로 차용하기 적합했습니다.

**판정: 개발 및 디자인 스킬 선별 개조와 사내 플러그인 규격 차용에 권장** 대부분 비개발 직무용이므로 프런트엔드 실무에는 engineering과 design 두 플러그인만 참고하면 충분합니다. 코드 리뷰와 접근성 감사 지침을 팀 기준에 맞게 다듬어 쓰고 마크다운 기반 패키지 형식을 사내 표준 틀로 활용하기 좋습니다.

### 저장소 분석 및 자체 플러그인 검증 5단계

1. **매니페스트 집계**: 내부 22개 플러그인의 스킬, 커넥터, `plugin.json` 구성을 전수 스캔해 도식화했습니다.
2. **무설치 토큰 계측**: 격리 HOME에서 `validate`와 `details`로 문법 적합성과 세션 상시 소비 토큰을 측정했습니다.
3. **코드 리뷰 실행**: 커넥터 없이 격리 하위 세션에 8개 결함을 심은 합성 React diff 리뷰를 수행시켰습니다.
4. **접근성 교차 대조**: `accessibility-review` 정적 추론 결과를 axe-core 및 headless 브라우저 실측과 비교했습니다.
5. **팀 플러그인 제작**: 동일한 규격으로 스킬 2개짜리 FE 팀 플러그인과 사내 마켓플레이스를 꾸려 검증을 통과시켰습니다.

### 제각각이던 팀 스킬 배포 방식을 통일할 공식 레퍼런스를 분석했습니다

오픈소스마다 스킬과 에이전트 배포 구조가 달라 사내 공통 표준으로 삼을 공식 규격이 필요했습니다. knowledge-work-plugins는 Anthropic이 직무 단위로 스킬, 슬래시 명령, MCP 커넥터를 묶어 공개한 공식 표본입니다.

외부 서비스 OAuth 계정이 필요한 186개 커넥터 연결과 전역 설치는 생략하고, 격리 환경의 CLI 정적 계측과 무연결 단독 실행이 가능한 개발 및 디자인 스킬 검증에 집중했습니다.

*[그림] Cowork 입력창에서 Sales 플러그인 명령과 스킬을 고르는 화면이며 Claude 공식 블로그 이미지를 인용했습니다.*

### 빌드 코드 없이 마크다운 스킬과 범주형 커넥터 매핑만으로 구성됩니다

`package.json`이나 빌드 단계 없이 작게는 네 개 키만 적은 `plugin.json`과 `skills/<이름>/SKILL.md` 폴더로 완성됩니다. `argument-hint`가 있으면 사용자 호출 명령으로, `user-invocable: false`이면 배경 규칙으로 동작합니다.

스킬 본문에서는 특정 제품명 대신 `~~source control` 같은 범주 자리표시자를 쓰고 실제 서버 주소는 `.mcp.json`과 `CONNECTORS.md`에 분리해 도구가 다른 팀 간에도 본문을 그대로 공유할 수 있습니다.

*[그림] 저장소를 분석해 직접 그린 구조도이며 마켓플레이스 카탈로그부터 세션 로드까지의 흐름을 담았습니다.*

### 실제 수록 플러그인은 22개이며 상시 소비 토큰은 최대 8,847개까지 벌어집니다

루트 README 표에는 11개만 적혀 있으나 실제 저장소에는 engineering과 design을 포함해 22개가 들어 있고, `marketplace.json`에는 커밋 SHA를 고정한 외부 저장소 101개까지 합쳐 총 123개가 등재되어 있습니다.

무설치 플래그인 `--plugin-dir`로 22개를 전수 검사한 결과 모두 통과했으나, 세션 시작마다 자동 주입되는 스킬 요약(Always-on) 토큰은 플러그인 규모에 따라 편차가 컸습니다.

*[그림] 내부 플러그인 22개 전수 집계표이며 분홍색 강조 행이 프런트엔드 직무와 맞닿은 engineering 및 design입니다.*

- 225 / 186 개: 내부 22개 플러그인의 총 스킬 수 및 원격 포함 MCP 서버 수
- 약 133~8,847 토큰: 세션 시작 시 상시 소모되는 Always-on 토큰 범위, `details` 추정
- 0.09~0.18 초: `claude plugin validate` 단일 검증 실행 시간

### 커넥터 없이 실행한 code-review가 합성 React diff의 결함 8건을 모두 잡았습니다

레거시 회원관리 화면 이관을 모사한 67줄 합성 diff에 XSS, 순차 `await` N+1 호출, 경쟁 상태, 레이블 누락 등 8개 결함을 심어 새 하위 세션에 `SKILL.md`만 주고 리뷰를 맡겼습니다.

지침서 양식 그대로 Request Changes 판정과 함께 8건 전수를 찾아냈으나, 기본 분류 축이 4개뿐이어서 접근성 결함들이 Maintainability로 묶인 점은 FE 팀 맞춤형 보완이 필요합니다.

- 8 / 8 건: 사전 주입한 핵심 결함 검출 수, 단독 1회 실행
- 12 건: 한글 IME 중복 요청 등 추가로 찾아낸 개선 제안 수, 1회
- 162.9 초: 도구 호출 4회 및 보고된 소비 토큰 63,025개, 1회

### 접근성 감사 스킬은 axe-core가 놓치는 키보드 및 색상 단독 구분 결함까지 짚어냈습니다

동일 화면의 정적 HTML에 `accessibility-review` 스킬을 코드 독해만으로 수행시킨 뒤 실제 브라우저에서 돌린 axe-core 4.14.0 결과와 나란히 대조했습니다.

axe가 검출한 위반 3건을 모두 포함하면서 자동 규칙이 잡지 못하는 의미 없는 `div` 행 클릭과 포커스 링 제거, 320px 가로 넘침까지 정확히 추론해 냈습니다(단 내장 요약표가 AAA 기준인 2.5.5를 AA로 잘못 적은 문구 오류 1건 확인).

*[그림] 감사에 사용한 합성 화면 캡처이며 우측으로 삐져나온 입력란 너비 역시 감사에서 지적되었습니다.*

**accessibility-review 정적 독해, 1회**

- `div` 행 키보드 접근 불가 Critical 판정
- 색상 점 단독 등급 구분 Major 판정, 대비 1.06:1 계산
- 입력란 `outline: none` 포커스 제거 지적
- 320px 폭 리플로 시 426px 필요로 가로 넘침 예측

**axe-core 4.14.0 및 브라우저 실측, 1회**

- `div` 행 키보드 진입 불가는 자동 규칙 미검출
- 색상 단독 의미 전달 항목 자동 규칙 미검출
- 포커스 스타일 제거 항목 자동 규칙 미검출
- 320px 창에서 `scrollWidth=402` 가로 스크롤 발생 실측

### 동일한 틀로 제작한 FE 팀 샘플 플러그인이 상시 93토큰으로 검증을 통과했습니다

실무 이관 작업을 가정해 명령형 비교 스킬과 상시 참조용 컴포넌트 규칙 스킬 두 개를 묶은 자체 플러그인 및 마켓플레이스 목록을 작성해 무설치 검증을 통과시켰습니다.

1. **`screen-compare`**: as-is와 to-be URL을 인자로 받아 체크리스트 순서로 대조하는 호출형 스킬입니다.
2. **`component-rules`**: `user-invocable: false`로 설정해 금지 마크업 패턴을 상시 주입하는 규칙입니다.
3. **`.mcp.json`**: 격리 플래그를 부여한 브라우저 점검용 로컬 stdio 서버 선언입니다.
4. **`marketplace.json`**: 팀 플러그인 배포 단위를 묶는 사내 카탈로그 파일입니다.

### 외부 PR 자동 종료 정책과 SHA 고정 보안 스캔 워크플로를 참고할 만합니다

공식 설치 명령은 전역 설정을 변경하므로 문서로만 확인했으며, README 안내와 달리 실제 저장소는 외부인의 포크 PR을 자동 종료하고 별도 접수 양식으로만 등록을 받습니다.

대신 외부 플러그인 101개의 커밋 SHA를 고정하고 버전 갱신마다 정적 검증과 Claude 보안 심사를 강제하는 GitHub Actions 구성은 사내 마켓플레이스 거버넌스에 그대로 차용하기 좋습니다.

*[그림] Cowork 앱의 플러그인 상세 관리 화면이며 Claude 공식 블로그 이미지를 인용했습니다.*

### 검증 결과

**확인한 강점**

- `validate`로 22개 전수 검증 통과, 건당 0.09~0.18초로 고속 동작함
- 외부 커넥터 없이 텍스트 diff와 HTML 입력만으로 두 핵심 스킬이 작동함
- 접근성 감사가 axe-core 사각지대인 키보드 및 색상 단독 구분 결함까지 잡아냄, 1회
- `~~category` 자리표시자와 `CONNECTORS.md` 분리로 조직별 도구 교체가 쉬움

**한계와 주의점**

- 루트 README 표기 11개와 실제 수록 수 22개 및 명령어 폴더명이 불일치함
- `code-review`에 접근성 분류 축이 없어 관련 결함이 Maintainability로 묶임
- `accessibility-review` 요약표가 WCAG AAA 항목인 2.5.5를 AA로 오기함
- 186개 원격 MCP 커넥터의 실제 인증과 연동 동작은 계정 제약으로 미검증함

### 적합한 상황

**적합한 경우**

- 사내 프런트엔드 공통 절차와 규칙을 단일 플러그인으로 묶어 배포할 때
- 검증된 코드 리뷰 및 접근성 감사 마크다운을 팀 기준에 맞게 고쳐 쓸 때
- CI 파이프라인에서 팀 플러그인 문법과 상시 토큰 예산을 통제할 때, 아이디어

**맞지 않는 경우**

- 수십 개 스킬이 든 대형 직무 플러그인을 선별 없이 여러 개 상시 켜 둘 때

### 활용 시나리오

- **팀 공통 스킬과 규칙을 단일 플러그인으로 묶어 배포할 때** [일부 확인]: `plugin.json`과 `marketplace.json`으로 샘플 플러그인을 구성해 상시 93토큰 수준으로 `validate`와 `details` 검증을 마쳤으며 실제 전역 설치는 생략했습니다.
- **신규 이관 화면 PR에 코드 및 접근성 리뷰를 적용할 때** [직접 확인]: 커넥터 없이 diff와 HTML만으로 결함 검출을 확인했습니다. 실무에서는 접근성 축 추가와 WCAG 등급 표기 교정을 거친 팀 수정본 사용을 권합니다.
- **LLM 정적 접근성 감사와 axe-core 실측을 교차 검증할 때** [직접 확인]: 의도를 추론하는 마크업 감사와 실제 픽셀을 재는 axe 및 headless 스크립트를 병행해 상호 사각지대를 메우는 효과를 확인했습니다.
- **사내 스킬 저장소 CI에서 매니페스트와 토큰 예산을 관리할 때** [아이디어]: `validate --strict`와 `details`의 Always-on 수치를 PR 검사에 넣어 스킬 설명문 비대화를 막는 구상이며 CLI 실행 속도까지만 확인했습니다.
- **이슈 트래커가 다른 여러 부서가 공용 스킬을 함께 쓸 때** [아이디어]: 스킬 본문에는 `~~project tracker` 범주만 적고 부서별로 `CONNECTORS.md` 매핑만 바꾸는 구조이며 문서 설계 기준으로 확인했습니다.

### 설치 전 확인 사항

- [중간] 단일 플러그인에 수십 개의 원격 MCP 서버(sales 23개, small-business 35개)가 등록되어 있으므로 활성화 전 `validate`의 `Hosts:` 목록을 확인해야 합니다.
- [중간] 영업 계열 스킬은 메일 발송과 CRM 수정을 자체 차단하지 않고 호스트 커넥터 권한에 위임하므로 쓰기 도구는 반드시 `ask` 모드로 두어야 합니다, 문서 기준.
- [낮음] 정식 설치 명령은 홈 폴더의 Claude 설정을 수정하므로 먼저 저장소를 클론해 `--plugin-dir`로 계측해 보는 편이 안전합니다.

### 시작 명령

전역 설치 전에 클론 상태에서 구조와 상시 토큰 비용부터 확인하며 자체 제작한 팀 플러그인도 동일한 두 명령으로 검증합니다.

```
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins
cd knowledge-work-plugins
claude plugin validate .                                          # 마켓플레이스 및 전체 플러그인 규격 검사
claude --plugin-dir ./engineering plugin details engineering      # 설치 없이 구성 요소와 상시 소비 토큰 확인
```

## 세 줄 요약

- 영업, 고객 지원, PM, 법무 등 직무 단위로 스킬과 MCP 커넥터 설정을 묶은 공식 플러그인 저장소입니다. README 안내 표에는 11개만 기재되어 있으나 실제 저장소에는 22개 플러그인(스킬 225개, MCP 서버 186개)이 수록되어 있으며, 루트 `marketplace.json`에는 외부 저장소 커밋 SHA를 고정한 101개 항목까지 합쳐 총 123개가 등록되어 있습니다. 별도 런타임 코드나 빌드 단계 없이 마크다운과 JSON으로만 구성됩니다.
- 외부 서비스 OAuth 로그인이 필요한 MCP 커넥터 연결은 생략하고 격리 HOME에서 `claude plugin validate`와 `details`로 전체 구조를 계측했습니다. 22개 전수 검증을 통과했고 세션 상시 소비 토큰은 플러그인에 따라 약 133개부터 8,847개까지 차이가 났습니다. 커넥터 없이 하위 세션에서 단독 실행한 engineering의 code-review는 합성 React diff에 심어 둔 결함 8건을 전량 검출했고, design의 accessibility-review 역시 axe-core 검출 항목 전체에 더해 키보드 및 색상 단독 구분 문제까지 찾아냈습니다.
- 수록된 플러그인 대다수가 영업, 재무, 법무 등 비개발 직무용이므로 프런트엔드 개발자가 직접 참고할 대상은 engineering과 design 두 가지입니다. 실무적으로는 개별 콘텐츠보다 패키지 규격 자체의 활용도가 높으며, `plugin.json` 파일 하나와 `skills/` 폴더만으로 자체 팀 플러그인을 구성해 검증한 결과 상시 소비 토큰 약 93개로 통과했습니다.

> **주의: 부분 실행 및 문서 분석 안내**
>
> 수록된 MCP 커넥터 186개는 Slack, HubSpot, Figma, GitHub 등 외부 서비스 계정과 OAuth 인증을 요구하며, Cowork는 전용 데스크톱 앱 환경이고 Claude Code 플러그인 설치는 호스트 홈 폴더 설정을 변경하므로 정식 설치와 커넥터 연동은 공식 문서와 코드로 정리했습니다. 직접 수행한 검증은 저장소 전수 구조 집계, 격리 HOME의 무설치 `claude plugin validate` 및 `details` 계측, 커넥터 미연결 상태의 스킬 2종 합성 입력 실행과 axe-core 및 headless Chromium 대조, 그리고 동일 규격의 자체 FE 팀 플러그인 제작 검증입니다. Cowork UI는 공식 블로그 이미지를 인용했습니다.

기존에 분석한 에이전트 확장 도구들은 배포 방식이 제각각이었습니다. [agency-agents](2026-12-01-agency-agents.html)는 마크다운 모음에 셸 설치 스크립트를 덧붙였고, [Ponytail](2026-12-01-ponytail.html)과 [Understand-Anything](2026-12-01-understand-anything.html)은 Claude Code 플러그인 형태였으며 [Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)는 skills CLI를 사용했습니다. 사내 표준 스킬 배포 규격을 정하기 위해 Anthropic이 자사 업무 흐름을 바탕으로 구성한 공식 표본인 knowledge-work-plugins를 분석했습니다(2026-12-01 기준 스타 37,452개, Apache-2.0 라이선스).

프런트엔드 관점의 확인 과제는 두 가지였습니다. 첫째는 README 요약표에 누락된 engineering 및 design 플러그인 내부의 코드 리뷰, 접근성 감사, 디자인 핸드오프 스킬의 실효성이고, 둘째는 레거시 화면 이관용 as-is/to-be 대조 절차나 사내 공통 컴포넌트 규칙을 이 표준 포맷으로 패키징할 수 있는지 여부입니다.

이에 저장소 매니페스트 구조를 먼저 파악한 뒤 Claude Code CLI 내장 검증기로 22개 플러그인의 토큰 비용을 측정하고, 무연결 실행을 지원하는 스킬 2종을 합성 코드에 적용한 다음 동일한 규격으로 소형 FE 팀 플러그인을 직접 제작해 검증했습니다.

## 직무 단위로 스킬과 원격 MCP 커넥터를 묶은 무코드 폴더 규격

공식 문서는 플러그인을 특정 직무에 맞춘 스킬, 커넥터, 슬래시 명령, 서브에이전트의 묶음(`skills, connectors, slash commands, and sub-agents`)으로 정의하며 Cowork와 Claude Code 양쪽 호환을 명시합니다. 2026-01-30 발행된 공식 출시 블로그에 따르면 초기 11개 플러그인 오픈소스 공개 당시 로컬 머신 저장(`saved locally to your machine`) 방식으로 출발했으며 조직 단위 공유 및 사내 마켓플레이스 기능을 예고했습니다.

*[그림] Cowork 입력창에서 Sales 플러그인 하위 명령과 스킬을 호출하는 공식 예시 화면입니다(직접 구동 화면 아님). 출처: Claude 블로그 Customize Cowork with plugins*

코드와 인프라, 빌드 단계 없이 마크다운과 JSON만으로 구성된다는 설명(`markdown and JSON, no code, no infrastructure, no build steps`)대로 루트에 package.json이나 빌드 스크립트가 없습니다. 유일한 예외는 bio-research 25개와 data 1개 등 일부 스킬 하위의 `scripts/` 폴더에 포함된 보조 Python 스크립트 총 26개뿐입니다.

## 격리 환경의 매니페스트 계측과 스킬 2종 실행 검증

Apple M5 Pro, macOS 26.6.2 환경에서 14MB 저장소를 1.06초 만에 `repos/knowledge-work-plugins`에 클론하고 모든 실습 파일은 `work/knowledge-work-plugins` 내부에 격리했습니다. Claude Code CLI 2.1.333은 `env -i`와 가짜 HOME(`work/knowledge-work-plugins/home`), 텔레메트리 및 자동 업데이트 차단 환경변수를 씌워 실행해 실제 호스트의 `~/.claude` 설정은 전혀 건드리지 않았습니다.

### 단일 marketplace.json 카탈로그와 외부 저장소 SHA 고정 운영

전체 카탈로그는 루트의 68KB 파일인 `.claude-plugin/marketplace.json` 하나로 관리됩니다. 최상위 키는 `name`, `owner`, `plugins` 배열 세 개뿐이며 개별 항목 소스는 내부 폴더 문자열, 외부 저장소 전체를 가리키는 `url`, 외부 저장소 하위 경로를 집는 `git-subdir` 세 형식을 지원합니다. 외부 항목 101개 전부에 커밋 `sha`가 고정되어 있으며 기존에 다룬 Modern Web Guidance 역시 여기에 외부 플러그인으로 등재되어 있습니다.

```
cd ~/Desktop/Dev/OSS/repos/knowledge-work-plugins
jq '.plugins[]|select(.name=="engineering" or .name=="modern-web-guidance" or .name=="noibu")|del(.description, .homepage)' .claude-plugin/marketplace.json
```

*실행 결과*

```
{
  "name": "noibu",
  "displayName": "Noibu",
  "category": "monitoring",
  "source": {
    "source": "git-subdir",
    "url": "https://github.com/Noibu/ai-plugin.git",
    "path": "src",
    "ref": "main",
    "sha": "9fa2eddc3a86937b7956dedfaab32fac6cabf868"
  }
}
{
  "name": "engineering",
  "displayName": "Engineering",
  "source": "./engineering"
}
{
  "name": "modern-web-guidance",
  "displayName": "Modern Web Guidance",
  "category": "development",
  "source": {
    "source": "url",
    "url": "https://github.com/GoogleChrome/modern-web-guidance.git",
    "sha": "b31dc0a43ff5d19bcf386a3476a216f3b39a6f55"
  }
}
$ source 종류별 개수
git-subdir 42
local 22
url 59
```

외부 플러그인 101개의 공급망 관리 절차는 `.github/workflows` 코드로 확인됩니다. 야간 배치인 `bump-plugin-shas.yml`이 원격 최신 커밋을 감지해 `claude plugin validate` 통과 시 `bump/<slug>` PR을 자동 생성하면, 병합 전 `scan-plugins.yml`의 `scan` 잡이 Claude를 보안 및 개인정보 리뷰어로 호출해 `.github/policy/prompt.md` 기준에 따라 비로드 영역인 `.claude/`나 `scripts/` 내 자격 증명 탈취 여부까지 전수 심사합니다. 내부 플러그인의 원격 엔드포인트 상태는 `check-mcp-urls.yml`이 일일 점검합니다.

다만 포크 후 PR을 제출하라는 README의 기여 안내는 현재 워크플로와 불일치합니다. 실제 저장소에는 쓰기 권한이 없는 외부인의 PR을 즉시 자동 종료하는 `close-external-prs.yml`이 작동 중이며 신규 등재는 별도 웹 양식(clau.de/plugin-directory-submission)으로만 받습니다.

### 개별 플러그인의 4대 구성 요소와 자리표시자 분리 패턴

*[그림] 저장소 전수 스캔 수치와 claude plugin details의 토큰 추정치를 결합해 직접 작성한 구조도입니다(HTML 렌더링 후 headless Chromium 캡처).*

메타데이터 파일인 `plugin.json`은 간결합니다. 내부 플러그인 22개 중 16개가 engineering과 동일하게 `name`, `version`, `description`, `author` 네 개 키만 기재하며 제작 가이드 스킬(`create-cowork-plugin`) 문서상 필수 키는 `name` 하나뿐입니다.

핵심 자산은 `skills/<이름>/SKILL.md` 파일들입니다. 전체 225개 스킬 모두 프런트매터에 `name`과 `description`을 갖추고 있습니다. 그중 74개는 engineering code-review의 `"<PR URL, diff, or file path>"` 및 호출명 `/engineering:code-review`처럼 사용자 직접 호출용 인자 안내인 `argument-hint`를 포함하고, 27개는 data의 `sql-queries`나 productivity의 `memory-management`처럼 에이전트 자동 참조 전용인 `user-invocable: false`로 설정되어 있습니다.

루트 README는 수동 호출용 `commands/`와 자동 참조용 `skills/`를 이원화해 설명하지만 실제 코드베이스에서 `commands/` 폴더가 남아 있는 플러그인은 product-management, pdf-viewer 및 파트너사 3종 등 총 5개(파일 15개)뿐입니다. 공식 제작 가이드 스킬에서도 `commands/`를 레거시로 규정하고 신규 작성 시 모두 `skills/*/SKILL.md`로 통합하도록 안내합니다.

외부 도구 연결 정의인 `.mcp.json`에는 전체 186개 서버 중 185개가 원격 `"type": "http"` 방식으로 등록되어 있고 로컬 프로세스 구동은 pdf-viewer의 `npx -y @modelcontextprotocol/server-pdf --stdio` 단 하나뿐입니다. engineering 플러그인의 설정 예시는 다음과 같습니다.

*실행 결과*

```
$ jq -c ".mcpServers|to_entries[]|{(.key): .value}" engineering/.mcp.json
{"slack":{"type":"http","url":"https://mcp.slack.com/mcp","oauth":{"clientId":"1601185624273.8899143856786","callbackPort":3118}}}
{"linear":{"type":"http","url":"https://mcp.linear.app/mcp"}}
{"asana":{"type":"http","url":"https://mcp.asana.com/v2/mcp"}}
{"atlassian":{"type":"http","url":"https://mcp.atlassian.com/v1/mcp"}}
{"notion":{"type":"http","url":"https://mcp.notion.com/mcp"}}
{"github":{"type":"http","url":"https://api.githubcopilot.com/mcp/"}}
{"pagerduty":{"type":"http","url":"https://mcp.pagerduty.com/mcp"}}
{"datadog":{"type":"http","url":"https://mcp.datadoghq.com/api/unstable/mcp-server/mcp"}}
{"google calendar":{"type":"http","url":""}}
{"gmail":{"type":"http","url":""}}
```

설정 내 `google calendar`와 `gmail` 항목은 URL이 빈 문자열로 비어 있는데, 내장 커넥터 디렉터리와 이름이 일치하면 호스트 설정에서 매핑된다는 설계입니다. 유일하게 Slack 항목만 `oauth` 블록에 공개 클라이언트 ID와 로컬 콜백 포트 `3118`을 명시하고 있습니다.

재사용성을 높이는 핵심 장치는 `CONNECTORS.md`와 `~~` 범주 자리표시자입니다. 스킬 본문에서는 특정 제품명 대신 `~~source control`이나 `~~project tracker`처럼 역할 범주로만 지칭하고 실제 연동 서버와 대체 도구 목록은 `CONNECTORS.md` 매핑표로 분리해 두어 GitHub 대신 GitLab을 쓰는 조직도 본문 수정 없이 재사용할 수 있습니다. code-review 스킬처럼 무연결 기본 동작(`STANDALONE`)과 도구 연결 시 확장 동작(`SUPERCHARGED`, `If Connectors Available` 절)도 명확히 구분해 작성되어 있습니다.

### 수록된 22개 플러그인 전수 집계와 문서 불일치 내역

읽기 전용 집계 스크립트(`scripts/structure.py`)로 추출한 전체 현황입니다.

```
python3 -I work/knowledge-work-plugins/scripts/structure.py repos/knowledge-work-plugins work/knowledge-work-plugins/logs/structure.json
```

*실행 결과*

```
marketplace entries: 123  local: 22  external: 101
plugin                       R11 ver     skill hint cmd agt hook mcp empty   ~~  descB xtra files     KB
productivity                 y   1.3.1       4    1   0   0    0   9     2    2   1025    0    10    134
…
sales                        y   2.1.0      36    3   0   0    0  23     3    0  12893    0    41    382
…
engineering                  -   1.2.0      10    6   0   0    0  10     2   17   2657    0    14     35
…
design                       -   1.2.0       7    6   0   0    0   9     2   13   1925    0    11     32
…
small-business               -   1.35.3     44    0   0   0    0  35     0    0   9522  152   214   1288
…
zoom-plugin                  -   1.1.0      30    4   0   0    0   3     0    0   6698  637   702   4089
…
README 11: skills=101 commands=1 mcp=108 agents=0 hooks=0
all local: skills=225 commands=15 mcp=186 agents=5 hooks=0
SKILL.md frontmatter keys: {'name': 225, 'description': 225, 'argument-hint': 74, 'allowed-tools': 44, 'user-invocable': 30, 'triggers': 19, 'compatibility': 4, 'version': 2}
commands frontmatter keys: {'description': 15, 'argument-hint': 10}
mcp types: {'http': 185, 'stdio': 1}
```

*[그림] 실행 로그를 scripts/render\_table.py로 표로 렌더링한 결과입니다. 상시 소비 토큰은 small-business 약 8,847개와 sales 약 3,286개가 두드러지게 높으며 분홍색 강조 행이 프런트엔드와 직결되는 engineering 및 design입니다.*

초기 발표된 11개 외에 Anthropic 자체 플러그인 6종인 engineering, human-resources, design, operations, small-business, pdf-viewer와 외부 파트너 플러그인 5종이 추가되어 총 22개를 이룹니다. 서브에이전트 정의는 brand-voice 5개 한 곳에만 존재하고 훅(hooks)을 사용하는 플러그인은 0개여서 전체 구조가 스킬과 MCP 커넥터 두 축에 집중되어 있습니다. 최대 규모인 small-business는 v1.35.3 기준 스킬 44개, MCP 서버 35개를 포함합니다.

개별 문서의 갱신 지연도 확인되었습니다. design 플러그인 README는 호출 명령을 `/critique`, `/handoff`, `/accessibility`로 안내하지만 실제 구현된 스킬 디렉터리명은 `design-critique`, `design-handoff`, `accessibility-review`입니다.

### 무설치 CLI 검증과 세션 상시 로드 토큰 편차 측정

Claude Code CLI는 호스트 설치 없이 로컬 폴더를 검사하는 두 가지 명령을 제공합니다. 매니페스트 규격을 검사하는 `claude plugin validate <path>`와 구성 요소별 예상 토큰을 산출하는 `claude plugin details <name>`입니다. 이때 `--plugin-dir` 플래그는 하위 명령 뒤가 아니라 최상위 `claude` 바로 뒤에 배치해야 정상 인식됩니다(하위 배치 시 `error: unknown option '--plugin-dir'` 발생).

```
W=~/Desktop/Dev/OSS/work/knowledge-work-plugins; R=~/Desktop/Dev/OSS/repos/knowledge-work-plugins
$W/scripts/cc.sh --plugin-dir $R/engineering plugin details engineering   # cc.sh = env -i + 가짜 HOME으로 claude 실행
```

*실행 결과*

```
engineering 1.2.0
…
Component inventory
  Skills (10)  architecture, code-review, debug, deploy-checklist, documentation, incident-response, standup, …
  Agents (0)
  Hooks (0)
  MCP servers (10)  slack, linear, asana, atlassian, notion, github, pagerduty, datadog, google calendar, gmai …
…
Projected token cost
  Always-on:   ~695 tok   added to every session

Per-component (rounded)
  component          always-on  on-invoke
  documentation            ~70       ~300
  incident-response        ~70      ~1.2k
  code-review              ~70       ~840
…
  debug                    ~70       ~800

  On-invoke cost is paid each time a skill or agent fires.
  Token counts are estimates and may differ from actual usage.
```

출력되는 상시 비용(Always-on)은 세션 시작 시 컨텍스트에 자동 주입되는 모든 스킬의 `name` 및 `description` 합산량이고, 호출 비용은 특정 스킬 실행 시 로드되는 본문 분량입니다. engineering 플러그인은 10개 스킬 요약에 매 세션 약 695토큰을 쓰고 code-review 호출 시 약 840토큰이 추가되며 런타임 연결 시 결정되는 MCP 도구 스키마 토큰은 포함되지 않습니다. 22개 전체 측정 결과 최소인 apollo 약 133토큰부터 최대인 small-business 약 8,847토큰까지 편차가 커서 불필요한 대형 직무 플러그인을 상시 활성화하면 매 세션 약 9천 토큰이 고정 소모됩니다.

`validate` 실행 결과 루트 마켓플레이스와 22개 플러그인 전수가 건당 0.09~0.18초 만에 오류 없이 통과했습니다. 비차단 경고는 마켓플레이스 최상위 `description` 누락, Slack 플러그인 루트 `CLAUDE.md`의 미로드 안내(`not loaded as project context`), 마켓플레이스 1.0.0과 `plugin.json` 1.1.0이 다른 brand-voice의 버전 불일치 세 건뿐이었고 공개 디렉터리 등재용 참고 항목에서 아이콘 미포함 22개와 `privacyPolicyUrl` 누락 20개가 안내되었습니다.

### 커넥터 없는 단독 스킬 검증 1: engineering의 code-review

외부 도구 연결 없이 텍스트 diff 입력만으로도 작동한다는 설명을 검증하기 위해 레거시 회원관리 화면의 React 이관을 가정한 67줄 분량의 합성 diff(`src/api/members.js` 14줄, `src/components/MemberSearch.jsx` 43줄 신설)를 작성하고 실무 빈발 결함 8건을 심었습니다.

```
+export async function searchMembers(keyword) {
+  const res = await fetch('/api/members?name=' + keyword);
+  return res.json();
+}
…
+export function highlight(text, keyword) {
+  return text.replace(keyword, `<mark>${keyword}</mark>`);
+}
…
+  useEffect(() => {
+    if (keyword.length < 1) return;
+    searchMembers(keyword).then(async (list) => {
+      for (const m of list) {
+        m.grade = (await getGrade(m.id)).grade;
+      }
+      setMembers(list);
+    });
+  }, [keyword]);
…
+          <div
+            key={i}
+            className="row"
+            onClick={() => onSelect(m)}
+          >
+            <span dangerouslySetInnerHTML={{ __html: highlight(m.name, keyword) }} />
+            <span style={{ color: m.grade === 'VIP' ? '#f5a623' : '#bbbbbb' }}>
+              ●
+            </span>
```

작성자의 사전 인지 편향을 배제하기 위해 동일 모델(Claude Opus 5.5)의 격리된 새 하위 세션을 띄워 `SKILL.md`와 `CONNECTORS.md`, diff 경로만 전달하고 사용자가 `/engineering:code-review <diff 경로>`를 입력한 무연결 조건으로 수행시켰습니다. 정식 플러그인 로더 대신 파일 직접 독해로 구동한 점은 실험상 제약입니다.

*실행 결과*

```
## Code Review: member-search.diff (`src/api/members.js`, `src/component …

### Summary
레거시 회원관리 화면을 React로 옮기면서 회원 검색 API 모듈과 검색 컴포넌트를 새로 추가하는 변경입니다. 코드는 짧고 읽기 …
…
### Critical Issues
| # | File | Line | Issue | Severity |
|---|------|------|-------|----------|
| 1 | `src/components/MemberSearch.jsx` | 32 | **XSS.** `highlight()`(`m …
| 2 | `src/api/members.js` | 3 | `'/api/members?name=' + keyword`로 검색어를 …
| 3 | `src/components/MemberSearch.jsx` | 8-16 | **경쟁 상태.** 키를 입력할 때마다 요 …
| 4 | `src/components/MemberSearch.jsx` | 11-13 | **N+1.** 검색 결과마다 `getG …
| 5 | `src/api/members.js` | 4, 9 | **에러 처리 없음.** `fetch`는 4xx/5xx 응답에서 …
…
### Verdict
**Request Changes**

Critical 1번(XSS)은 병합 전에 반드시 고쳐야 합니다. 2~5번도 이번 변경에서 함께 고치길 권합니다. 연결된 도구가 …
```

하위 세션은 총 162.9초 동안 도구 4회(읽기 3, 쓰기 1)와 63,025토큰을 사용해 지침 템플릿(Summary, Critical Issues, Suggestions, What Looks Good, Verdict) 그대로 보고서를 작성하고 최종 Request Changes 판정을 내렸습니다. 심어 둔 8개 결함별 검출 결과는 아래와 같습니다.

| 주입한 결함 항목 | 스킬 리뷰 검출 결과 |
| --- | --- |
| `dangerouslySetInnerHTML`을 통한 검색어 강조, XSS 위험 | Critical #1 검출. 서버 응답 문자열 결합으로 인한 저장형 XSS 위험 지적 및 React 노드 분리 권고 |
| 개별 회원 행마다 순차 `await`로 `getGrade` 호출, N+1 병목 | Critical #4 검출. 벌크 조회 API 전환 또는 `Promise.all` 병렬화 제안 |
| `useEffect` 내 비동기 취소 및 클린업 누락, 경쟁 상태 발생 | Critical #3 검출. `ignore` 불리언 플래그 또는 `AbortController` 적용 안내 |
| HTTP 응답 `res.ok` 상태 확인 및 `.catch` 예외 처리 누락 | Critical #5, High |
| `key={i}` | Suggestion #5, Correctness |
| 키보드 접근이 불가능한 클릭 이벤트 `div` 행 | Suggestion #8, Maintainability |
| 명시적 레이블 없이 placeholder만 둔 검색 입력란 | Suggestion #8, Maintainability |
| 회원 등급을 텍스트 없이 색상 원형 점으로만 표시 | Suggestion #9, Maintainability |

사전 주입한 8건을 빠짐없이 잡아냈을 뿐 아니라 의도하지 않았던 추가 결함 12건(`encodeURIComponent` 누락, 검색어 삭제 시 기존 목록 잔존, 한글 IME 조합 중 중복 요청, 결과 개수 상한 부재, 단위 테스트 누락 등)을 Suggestions 표에 함께 정리했으며 말미에 외부 커넥터 부재로 팀 코딩 규칙과 CI 상태는 대조하지 못했음을 명시했습니다.

프롬프트 구조상의 특징도 확인되었습니다. 지침 내 `Review the provided code changes: @$1` 치환 구문은 플러그인 런타임 밖이라 세션이 직접 파일 경로를 읽어 처리했고, 템플릿 예시가 `🔴 Critical` 하나뿐이어서 중간 등급인 `🟠 High` 표기는 모델이 자율 보완했습니다. 다만 리뷰 분류 축이 Security, Performance, Correctness, Maintainability 네 가지로 고정되어 있어 검출된 접근성 결함 3건이 모두 Maintainability로 묶였으므로 프런트엔드 팀 도입 시에는 Accessibility 전용 축을 추가하는 편이 명확합니다.

### 커넥터 없는 단독 스킬 검증 2: design의 accessibility-review와 axe-core 대조

동일한 회원 검색 컴포넌트가 검색 결과를 렌더링한 상태의 정적 HTML을 작성한 뒤, 브라우저나 자동 스캐너 없이 코드 독해와 기본 산술 계산용 파이썬 한 줄만 허용한 새 하위 세션에서 design 플러그인의 accessibility-review 스킬을 실행했습니다(행 클릭 이동 동작과 주황 VIP 및 회색 일반 등급 색상 의미만 사용자 설명으로 제공).

*[그림] 감사 대상으로 작성한 합성 회원 검색 화면의 headless Chromium 캡처입니다. 우측으로 삐져나온 검색창 너비 역시 box-sizing 누락으로 인해 실제 감사에서 지적된 항목입니다.*

*실행 결과*

```
## Accessibility Audit: 회원 검색 (member-search.html)
**Standard:** WCAG 2.1 AA | **Date:** 2026-12-01
…
### Summary
**Issues found:** 13 | **Critical:** 2 | **Major:** 5 | **Minor:** 6
…
#### Operable
| # | Issue | WCAG Criterion | Severity | Recommendation |
|---|-------|---------------|----------|----------------|
| 1 | 결과 행이 `div`라서 Tab으로 도달할 수 없고 Enter나 Space로 열 수도 없습니다. 행 클릭이 회원 상세로 …
| 2 | 입력창에 `outline: none`이 있고 `:focus` 대체 스타일이 없어서 키보드 포커스 위치가 보이지 않습니다 …
```

하위 세션은 212.6초 동안 도구 5회와 69,672토큰을 소모해 총 13건(Critical 2, Major 5, Minor 6)을 보고했습니다. 최상위 Critical 2건은 모두 `div` 결과 행의 키보드 탭 이동 불가(WCAG 2.1.1) 및 상호작용 역할과 이름 누락(4.1.2)이었습니다. 이어서 동일 HTML을 headless 브라우저에서 axe-core 4.14.0(WCAG 2.0 및 2.1 A/AA, best-practice 규칙)으로 스캔해 정적 코드 추론 결과와 실측치를 대조했습니다.

```
uv run --quiet --with playwright==1.63.0 python -I work/knowledge-work-plugins/scripts/axe_check.py \
    work/knowledge-work-plugins/sample/member-search.html work/knowledge-work-plugins/pkg/package/axe.min.js
```

*실행 결과*

```
axe-core 4.14.0 | passes=10 violations=4 incomplete=1
- color-contrast [serious] wcag2aa,wcag143 nodes=3
    .row:nth-child(1) > span:nth-child(3): Fix any of the following: |   Element has insufficient color contrast of 2.84 (foreground color: …
…
- landmark-one-main [moderate]  nodes=1
    html: Fix all of the following: |   Document does not have a main landmark
- page-has-heading-one [moderate]  nodes=1
    html: Fix all of the following: |   Page must have a level-one heading
- region [moderate]  nodes=1
    .member-search: Fix any of the following: |   Some page content is not contained by landmarks
? incomplete color-contrast nodes=3
Tab stops: ['INPUT', 'BODY', 'INPUT', 'BODY', 'INPUT', 'BODY']
rows: [{'tabindex': None, 'role': None}, {'tabindex': None, 'role': None}, {'tabindex': None, 'role': None}]
input: {'labels': 0, 'ariaLabel': None, 'placeholder': '이름'}
```

| 검증 항목 | accessibility-review, 코드 정적 독해 | axe-core 4.14.0 및 headless 실측 |
| --- | --- | --- |
| 건수 안내 `#999` 텍스트 명도 대비 미달 | 2.85:1, Major (1.4.3) | 2.84, serious |
| `main`, `h1` 및 페이지 랜드마크 부재 | Minor (1.3.1) | 위반 3건 검출, moderate 등급 |
| 클릭용 `div` 행의 키보드 포커스 이동 불가 | Critical (2.1.1, 4.1.2) | 자동 규칙 미검출. 실제 Tab 키 입력 시 `INPUT`에서 곧바로 `BODY`로 넘어가 행 진입 불가 확인 |
| 레이블 없이 placeholder만 존재하는 입력란 | Major (3.3.2) | `non-empty-placeholder` 조건으로 통과 처리됨 |
| 텍스트 없이 색상만으로 회원 등급 구분 | Major 검출 (1.4.1), 두 색상 간 명도 대비 1.06:1 산출 | 자동 규칙 미검출 |
| 등급 원형 기호의 배경 대비율 미달 | 2.03:1, 1.92:1, Minor (1.4.11) | 기호 단독 요소로 자동 판정 보류 |
| 검색 입력란 `outline: none` 포커스 표시 제거 | Major (2.4.7) | 자동 규칙 미검출. 강제 포커스 후 `outlineStyle: none` 및 `boxShadow: none` 실측 일치 |
| 입력란 테두리 `#ddd` 비텍스트 대비 미달 | 1.36:1, Major (1.4.11) | 자동 규칙 미검출 |
| 320px 모바일 폭 가로 리플로 넘침 | Minor 검출 (1.4.10), 박스 모델 합산 최소 426px 필요 추론 | 320px 뷰포트에서 `scrollWidth=402` 가로 스크롤 발생 실측 확인 |

대조 결과 axe-core가 잡은 위반 항목 전수를 스킬이 포함했을 뿐 아니라, 자동 스캐너 규칙의 사각지대인 의미 없는 `div` 클릭 핸들러, 색상 단독 정보 전달, 포커스 링 제거, 320px 가로 넘침까지 코드 독해만으로 정확히 추론해 냈습니다. 예측 너비 426px과 실측 402px의 미세 오차만 있었으며 보고서 내 키보드 동선과 스크린 리더 낭독 표에도 마크업 기반 추정치임이 명시되어 있고 실제 VoiceOver 청취는 수행하지 않았습니다.

반면 스킬 내장 기준표의 사실 오류도 1건 발견되었습니다. 본문의 WCAG 2.1 AA 요약표에 `2.5.5 Touch target >= 44x44` 항목이 AA 기준으로 기재되어 있으나 실제 WCAG 2.1에서 2.5.5는 AAA 등급 기준입니다(실행 세션이 이를 스스로 인지해 Minor로 하향 보고함). 따라서 외부 스킬을 팀 표준으로 채택할 때는 내장 체크리스트의 규격 번호를 사전 검수해야 합니다.

### 동일 매니페스트 규격으로 자체 제작한 FE 팀 플러그인 검증

분석한 포맷을 실무에 적용해 보기 위해 레거시 화면 이관 팀용 소형 플러그인과 사내 마켓플레이스 샘플을 `work/` 내부에 직접 구성했습니다. 명령형 스킬인 `screen-compare`는 as-is와 to-be URL을 인자로 받아 체크리스트(`references/checklist.md` 분리) 순서대로 대조하도록 작성했고, 상시 참조 규칙인 `component-rules`는 `user-invocable: false`를 부여해 앞서 적발된 placeholder 단독 사용 금지, 클릭 `div` 금지, 색상 단독 표시 금지, `dangerouslySetInnerHTML` 금지 규칙을 담았습니다. `.mcp.json`에는 기존 [Chrome DevTools MCP](2026-12-01-chrome-devtools-mcp.html) 검증에서 확인한 격리 인자 기반 stdio 서버 1개를 선언했습니다.

```
fe-team-marketplace/
├── .claude-plugin/marketplace.json        # plugins: [{ "name": "fe-team", "source": "./plugins/fe-team" }]
└── plugins/fe-team/
    ├── .claude-plugin/plugin.json         # name, version, description, author
    ├── .mcp.json                          # chrome-devtools: npx -y chrome-devtools-mcp@1.14.0 --headless --isolated …
    └── skills/
        ├── screen-compare/SKILL.md        # argument-hint: "<as-is URL> <to-be URL> [screen name]"
        │   └── references/checklist.md
        └── component-rules/SKILL.md       # user-invocable: false
```

```
---
name: screen-compare
description: Compare a legacy (as-is) screen with its rewritten (to-be) screen step by step. Use when the user says "as-is랑 to-be 비교해 줘", "이 화면 이관 검증", "레거시 화면이랑 똑같이 동작해?", or gives two URLs of the same screen.
argument-hint: "<as-is URL> <to-be URL> [screen name]"
---

# /screen-compare

Compare the two screens in $ARGUMENTS with the same steps on both sides.

1. Open both URLs headless with the `chrome-devtools` server. Never open a visible window.
2. For each step in `references/checklist.md`, do the same action on both screens and record: visible fields and buttons, grid columns and row count, messages, and the network request (path, parameters, row count in the response).
3. Report a table: step | as-is | to-be | same? Put differences first. Mark a difference as "기능", "UI", or "성능".
4. Read only. If a step would save, delete, or send data, stop and ask.
```

호스트 설치나 서버 구동 없이 CLI 검증 명령만 실행했습니다.

*실행 결과*

```
$ claude plugin validate fe-team-marketplace
…
✔ Validation passed
…
$ claude plugin validate fe-team-marketplace/plugins/fe-team
…
Provides:

  ❯ mcpServers: chrome-devtools stdio npx ["-y","chrome-devtools-mcp@1.14.0","--headless","--isolated","--no-usage-stati …
  ❯ skills: fe-team:component-rules
  ❯ skills: fe-team:screen-compare

Hosts not read for: mcpServers (1), skills (2)
Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
…
✘ Found 2 problems the plugin directory refuses a submission for:
…
  ❯ README.md: README missing (README_MISSING). This plugin has no README.md. People who install it and the directory's …
…
  ❯ LICENSE: License missing (LICENSE_MISSING). This plugin has no LICENSE file and plugin.json has no `license`. The di …
…
✔ Validation passed
…
$ claude --plugin-dir fe-team-marketplace/plugins/fe-team plugin details fe-team
…
Component inventory
  Skills (2)  component-rules, screen-compare
  Agents (0)
  Hooks (0)
  MCP servers (1)  chrome-devtools  (tool schemas resolved at runtime; not counted)
…
Projected token cost
  Always-on:   ~93 tok   added to every session
…
  component        always-on  on-invoke
  screen-compare         ~60       ~150
  component-rules        ~40        ~80
```

마켓플레이스와 플러그인 모두 오류 없이 통과했으며 세션 상시 소비 토큰은 약 93개로 매우 가벼웠습니다. 참고 항목으로 출력된 README 및 LICENSE 부재는 외부 공개 디렉터리 제출 시에만 요구되는 요건이며, `Hosts not declared` 권고는 외부 통신 도메인을 `plugin.json`의 `network.hosts`에 명시하라는 보안 안내입니다(MCP 도구 스키마는 런타임 해석 대상이라 `tool schemas resolved at runtime; not counted`로 표시됨).

### 공식 문서로 확인한 설치 경로와 Cowork 전용 관리 스킬

문서상 Cowork 앱 사용자는 claude.com/plugins 웹 디렉터리에서, Claude Code 사용자는 마켓플레이스 등록 후 개별 플러그인을 설치해 `/sales:call-prep`처럼 `플러그인:스킬` 이름으로 호출합니다. Claude Code 2.1.275 이상에서는 `/plugin install bio-research --marketplace anthropics/knowledge-work-plugins` 단일 명령도 지원하나 두 경로 모두 전역 사용자 설정을 수정하므로 실행하지 않았습니다.

```
claude plugin marketplace add anthropics/knowledge-work-plugins     # README (실행 안 함)
claude plugin install engineering@knowledge-work-plugins            # README의 sales 예를 engineering으로 바꿈 (실행 안 함)
```

*[그림] Cowork 데스크톱 앱의 플러그인 상세 관리 화면 공식 이미지입니다. 내부의 Commands, Skills, Agents, Connectors 탭과 개별 파일 원문을 열람할 수 있습니다. 출처: Claude 블로그 Customize Cowork with plugins*

저장소 내 cowork-plugin-management 플러그인은 데스크톱 앱 전용 보조 기능을 담고 있습니다. `cowork-plugin-customizer` 스킬은 앱 내부 마운트 경로(`mnt/.local-plugins`)에서 `~~Jira` 같은 범주 자리표시자를 사내 실제 도구명(`Asana` 등)으로 치환하며 해당 경로가 없으면 데스크톱 Cowork 전용 기능임을 알리고 중단합니다. `create-cowork-plugin`은 대화형으로 구조를 설계해 `.plugin` 확장자 압축본을 생성해 줍니다.

외부 시스템 변경 권한 위임 원칙도 주의 깊게 볼 대목입니다. sales 플러그인 문서에 따르면 포함된 스킬들이 CRM 레코드 갱신, 이메일 초안 작성 및 발송, 메신저 게시, 일정 예약을 수행할 수 있는데(`update CRM records, create email drafts or send email, post to chat and book meetings`), 지침상 사용자 요청 동작을 스킬이 자체 차단하지 않고 호스트 커넥터의 allow, ask, block 권한 설정에 위임하도록 규정되어 있어 자동화 실행 시에는 쓰기 도구를 반드시 ask 승인 모드로 설정해야 합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 패키지 규격이 단순하고 검증 도구가 빠릅니다. `plugin.json` 필수 키 몇 개와 마크다운 폴더만으로 완성되며 무설치 `validate`와 `details`가 0.1~0.2초 내에 문법 오류와 상시 토큰 비용을 산출해 CI 연동이 용이합니다.
- 외부 커넥터가 연결되지 않은 오프라인 텍스트 입력만으로도 핵심 개발 및 디자인 스킬이 충실히 작동했습니다. 합성 코드 리뷰에서 주입 결함 8건 전수를, 접근성 감사에서 자동 스캐너 이상의 상호작용 결함을 정확히 짚어냈습니다.
- `~~category` 자리표시자와 `CONNECTORS.md` 매핑표 분리 설계 덕분에 이슈 트래커나 저장소 호스팅 제품이 다른 조직 간에도 동일한 스킬 본문을 수정 없이 공유할 수 있습니다.
- 외부 저장소 플러그인을 커밋 SHA로 고정하고 버전 갱신 PR마다 정적 검증과 LLM 보안 정책 심사를 강제하는 GitHub Actions 파이프라인이 사내 마켓플레이스 운영의 좋은 참고 모델이 됩니다.

### 아쉬운 점과 한계

- 루트 문서와 실제 저장소 상태 간 괴리가 큽니다. README는 11개 플러그인과 구형 `commands/` 구조, 외부 포크 PR 기여를 안내하지만 실제로는 22개 플러그인이 존재하고 외부 PR은 봇이 즉시 닫으며 design README의 명령어 이름도 실제 폴더명과 다릅니다.
- 플러그인별 상시 토큰 점유량 편차가 심합니다. small-business 약 8,847토큰이나 sales 약 3,286토큰 같은 대형 묶음을 통째로 켜 두면 호출하지 않는 수십 개 스킬 요약문이 매 세션 컨텍스트를 잠식합니다.
- 개별 스킬 본문의 세부 기준에 오류가 섞여 있습니다. accessibility-review가 WCAG AAA 항목인 2.5.5를 AA 필수 목록에 잘못 포함했고 code-review에는 프런트엔드 필수인 접근성 분류 축이 빠져 있습니다.
- 플러그인 설계의 다른 한 축인 186개 원격 MCP 커넥터의 실제 OAuth 인증과 데이터 조회 흐름은 외부 계정 제약으로 검증하지 못했습니다.

> **주의: 다수의 원격 MCP 엔드포인트 연결과 쓰기 도구 권한 설정 주의사항**
>
> 단일 직무 플러그인 내부 `.mcp.json`에 수십 개의 외부 원격 서버(sales 23개, small-business 35개)가 등록되어 있으며 영업 계열 스킬은 이메일 발송과 CRM 데이터 수정, 채팅 전송까지 수행합니다. 스킬 지침 자체는 요청된 쓰기 작업을 억제하지 않고 각 커넥터의 allow, ask, block 정책에 전적으로 의존하므로 데이터 변경 도구는 반드시 사용자 확인(ask)으로 묶어 두어야 합니다. 활성화 전 `claude plugin validate`의 `Hosts:` 출력으로 통신 대상 도메인을 확인하고 `details`로 상시 토큰 소모량을 먼저 점검하기를 권합니다.

## 실무 적용 시나리오

### 사내 프런트엔드 표준 절차의 단일 플러그인 패키징, 일부 확인

화면 이관 비교 절차와 사내 컴포넌트 금지 규칙, 리뷰 기준을 마크다운 스킬로 작성해 `plugin.json` 및 `marketplace.json`으로 묶으면 팀원 전원이 `/fe-team:screen-compare` 같은 표준 명령으로 동일한 지침을 공유할 수 있습니다(`argument-hint`와 `user-invocable: false` 역할 분리 검증 완료, 실제 전역 배포는 미실행).

### 신규 화면 PR 대상의 무연결 코드 및 접근성 리뷰 적용, 직접 확인

별도 MCP 연결 없이 PR diff와 렌더링 HTML 파일만 넘겨도 유의미한 결함 보고서를 얻을 수 있습니다. 실무 투입 시에는 약 840토큰 분량인 code-review 본문에 Accessibility 평가 축과 사내 규칙을 추가하고 accessibility-review의 WCAG 등급 표기 오류를 수정한 커스텀 본으로 운영하는 편이 적합합니다.

### 정적 마크업 추론 감사와 axe-core 브라우저 실측의 교차 검증, 직접 확인

코드를 읽고 의도를 추론하는 LLM 감사 스킬과 실제 계산 스타일을 재는 axe-core 및 headless 스크립트를 병행하면 키보드 동선 누락과 실제 픽셀 오버플로를 빠짐없이 상호 보완할 수 있습니다(`work/knowledge-work-plugins/scripts/axe_check.py` 및 `verify_predictions.py`로 실증).

### 팀 플러그인 저장소의 매니페스트 규격 및 상시 토큰 예산 CI 게이트, 아이디어

사내 스킬 저장소 PR 단계에 0.2초 내로 끝나는 `claude plugin validate`의 `validate --strict` 옵션과 `details`의 Always-on 토큰 상한 검사를 등록해 스킬 요약문 비대화를 자동 차단하는 구성입니다.

### 범주 자리표시자를 활용한 다조직 공용 스킬 작성, 아이디어

전사 공통 리뷰 스킬 작성 시 부서마다 다른 이슈 트래커나 위키 제품명 대신 `~~project tracker` 범주 표기를 쓰고 부서별 `CONNECTORS.md`만 교체하는 방식입니다.

## 도입 판단과 시작 방법

knowledge-work-plugins는 대다수 콘텐츠가 비개발 직무용이고 외부 SaaS 계정 연동을 전제하므로 프런트엔드 개발자가 저장소 전체를 그대로 설치할 이유는 적습니다. 대신 engineering과 design의 핵심 스킬 본문을 팀 맞춤형으로 다듬어 가져오고, 간결한 마크다운 플러그인 규격과 SHA 고정 마켓플레이스 검증 체계를 사내 스킬 배포 표준으로 차용할 가치가 높습니다.

전역 설치 대신 저장소를 클론해 `validate`와 `details` 명령으로 구조와 토큰 비용부터 확인해 보기를 권합니다.

```
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins
cd knowledge-work-plugins
claude plugin validate .                                          # 마켓플레이스와 항목 검사
claude --plugin-dir ./engineering plugin details engineering      # 설치 없이 구성과 늘 드는 토큰 보기
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Claude Code 2.1.333, Node 22.23.3, uv 0.11.32, Playwright 1.63.0 headless Chromium, axe-core 4.14.0, 단독 스킬 실행용 Claude Opus 5.5 하위 세션 2개 |
| 단계별 소요 시간 | 얕은 클론 1.06초, 정식 설치 미수행, `validate` 건당 0.13~0.18초, `details` 0.09초, 하위 세션 code-review 162.9초 및 accessibility-review 212.6초 |
| 요구 사항 | 구조 검증 및 토큰 측정은 Claude Code CLI만으로 가능하며 원격 MCP 커넥터 구동 시 각 외부 서비스 계정 및 OAuth 로그인 필요(이번 검증 미수행), Cowork 기능은 전용 데스크톱 앱 요구 |
| 라이선스 및 스타 | Apache-2.0, 스타 37,452개, 포크 4,171개 (2026-12-01 기준, 2026-01-23 저장소 생성, 공식 릴리스 및 태그 없음) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/knowledge-work-plugins` (14MB, depth 1, 0f94653) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/knowledge-work-plugins` 총 5.9MB: axe-core 패키지 4.0MB, 자체 캡처 및 공식 이미지 1.5MB, 실행 로그 228KB, 자체 제작 FE 팀 플러그인 24KB, 격리 HOME 8KB |
| 폴더 밖에 남은 것 | 공용 `~/.npm/_cacache` 내 axe-core 캐시 및 기존 uv, Playwright 캐시 외 없음. 격리 HOME 내부에만 304B 크기의 `.claude.json`과 백업 파일이 생성되었고 실제 호스트 `~/.claude` 불변 확인, 배정 포트 5740~5749 미사용 및 상주 서버 없음 |
| 이미지 출처 | `shots/official/cowork-plugin-menu.png` 원본과 3840px을 1920px로 축소한 `cowork-plugin-browser.png`는 2026-01-30 발행된 [Claude 블로그 Customize Cowork with plugins](https://claude.com/blog/cowork-plugins) 공식 이미지입니다. 나머지 도식과 화면은 직접 작성한 HTML을 headless 브라우저로 캡처했으며 전체 목록은 `work/knowledge-work-plugins/image-sources.txt`에 기록했습니다 |

```
W=~/Desktop/Dev/OSS/work/knowledge-work-plugins; R=~/Desktop/Dev/OSS/repos/knowledge-work-plugins
git clone --depth 1 https://github.com/anthropics/knowledge-work-plugins $R
gh api repos/anthropics/knowledge-work-plugins                     # 스타·라이선스
python3 -I $W/scripts/structure.py $R $W/logs/structure.json       # 22개 구조 스캔
$W/scripts/cc.sh --plugin-dir $R/<dir> plugin details <name>       # 22개 각각. cc.sh = env -i + HOME=$W/home + 텔레메트리 끔
$W/scripts/cc.sh plugin validate $R; $W/scripts/cc.sh plugin validate $R/<dir>
# 하위 세션 2개: SKILL.md + CONNECTORS.md + 입력 경로만 주고 커넥터 없음 → logs/10-*.md, logs/11-*.md
npm pack axe-core@4.14.0 --ignore-scripts && tar -xzf …             # $W/pkg
uv run --quiet --with playwright==1.63.0 python -I $W/scripts/axe_check.py $W/sample/member-search.html $W/pkg/package/axe.min.js
uv run --quiet --with playwright==1.63.0 python -I $W/scripts/verify_predictions.py $W/sample/member-search.html
$W/scripts/cc.sh plugin validate $W/fe-team-marketplace; $W/scripts/cc.sh --plugin-dir $W/fe-team-marketplace/plugins/fe-team plugin details fe-team
curl -sSfL -o … https://assets.claude.com/…png                      # 공식 이미지 2장, sips로 크기 줄임
python3 -I $W/scripts/render_table.py $W
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/render/anatomy.html $W/shots/anatomy.png --width 1184 --selector .wrap
```
