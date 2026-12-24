---
name: 2026-12-04-anthropic-skills
description: "원문 글: anthropics/skills, 화면 절제 지침과 브라우저 회귀 검증의 조합. anthropics/skills는 Anthropic이 Claude의 스킬 구조를 시연하기 위해 공개한 예제 스킬 모음입니다. SKILL.md 한 장짜리 디자인 지침부터 Playwright 헬퍼, 스킬 평가 도구, 실제 Claude 문서 생성에 쓰이는 Office 스킬까지 포함되어 있습니다."
metadata:
  type: "article"
  title: "anthropics/skills, 화면 절제 지침과 브라우저 회귀 검증의 조합"
  date: "2026-12-04"
  repo: "anthropics/skills"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA", "E2E 테스트", "LLM 평가"]
  reading_minutes: 31
  byline: "github.com/anthropics/skills 읽는 데 31분 커밋 6e83444 (2026-12-01)"
  human_page: "../../site/2026-12-04-anthropic-skills.html"
---

# anthropics/skills, 화면 절제 지침과 브라우저 회귀 검증의 조합

anthropics/skills는 Anthropic이 Claude의 스킬 구조를 시연하기 위해 공개한 예제 스킬 모음입니다. SKILL.md 한 장짜리 디자인 지침부터 Playwright 헬퍼, 스킬 평가 도구, 실제 Claude 문서 생성에 쓰이는 Office 스킬까지 포함되어 있습니다.

## 요약

Anthropic이 Claude 스킬 설계 방식을 보여 주기 위해 공개한 공식 예제 스킬 20종 모음입니다. FE 실무와 직결되는 `frontend-design`, `webapp-testing`, `skill-creator`, `web-artifacts-builder` 4종은 주문 조회 앱에서 직접 실행해 검증했고 나머지 스킬은 코드와 문서로 구조를 점검했습니다.

**판정: `frontend-design`과 `webapp-testing` 병행 도입 권장** 화면 수정 시 과잉 기능 추가를 막아 주는 `frontend-design`과 실제 브라우저 동작을 검증하는 `webapp-testing`을 짝지어 쓰기 좋습니다. 디자인 지침 단독으로는 모바일 가로 밀림을 막지 못했으므로 렌더링 검증 도구를 반드시 함께 붙여야 합니다, 1회 실험 기준.

### 동일 주문 조회 화면을 대상으로 수행한 5단계 검증 흐름

1. **예제 앱 4벌 격리 구성**: 원본, `frontend-design`, 무스킬 대조군, `webapp-testing` 사본을 각각 분리했습니다.
2. **화면 개선 A/B 실행**: 관리자용 화면 개선 요청을 스킬 유무 조건의 동일 모델 세션에 1회씩 맡겼습니다.
3. **헤드리스 뷰포트 측정**: 1280px과 390px에서 동작을 실측해 두 결과물 공통의 모바일 가로 밀림을 포착했습니다.
4. **상태 조작 버그 탐색**: `webapp-testing` 세션이 검색 후 취소 시 발생하는 인덱스 불일치 버그를 찾아냈습니다.
5. **정량 채점 및 리포트 집계**: `skill-creator` 로컬 스크립트로 두 세션의 7개 기준 통과율을 `benchmark.json`에 묶었습니다.

### 스타 20만 개 공식 저장소의 마크다운 지침 한 장이 만드는 차이를 검증했습니다

FE 스킬 목록에서 늘 첫손에 꼽히는 `frontend-design`은 정적 검사기나 테마 프리셋 없이 9,390바이트 SKILL.md 한 장으로만 구성되어 있습니다.

저장소 전체는 시연 및 교육 목적의 예제 20종 모음이며 훅이나 설치 스크립트는 없습니다. 라이선스는 스킬별로 부여되어 18개가 Apache 2.0이고 Office 문서 스킬 4개도 2026-11-06에 Apache 2.0으로 전환되었습니다.

- 204,032 개: GitHub 스타 수, 2026-12-04 기준
- 20 개: `skills/` 19개와 `template`을 합친 전체 스킬 수
- 9,390 바이트: `frontend-design`의 단일 SKILL.md 문서 크기

### `frontend-design`은 임의 기능 추가를 절제하고 핵심 시각 요소 하나만 더했습니다

주문 조회 앱 order-admin을 관리자용으로 보기 좋게 다듬어 달라는 동일 요청을 스킬 제공 세션과 무스킬 세션에 각각 1회씩 전달했습니다.

`frontend-design` 세션은 대담함을 한 곳에만 쓰라는 지침에 따라 상태 진행 막대 하나만 추가하고 기존 포맷을 지킨 반면 무스킬 세션은 요청하지 않은 필터, 정렬, 모달을 대거 덧붙이며 전형적인 SaaS 카드 UI로 회귀했습니다.

*[그림] 좌측이 frontend-design 적용 결과, 우측이 무스킬 세션 결과이며 모두 1280px 폭에서 캡처했습니다.*

**frontend-design 적용 세션**

- `App.jsx`와 `styles.css` 두 파일만 수정, 순수 코드 167줄
- 주문 상태 진행 막대 하나만 강조하고 금액 우측 정렬 보정
- 기존 `₩32,000` 표기와 고객명 라벨 및 Pretendard 서체 유지
- 취소 확인 모달은 임의 구현 대신 결정 필요 사항으로 분리

**스킬 없음 대조 세션**

- 신규 파일 2개 추가 생성, 순수 코드 282줄
- 상태 필터 칩, 정렬, 취소 확인 모달, 완료 알림 추가
- 금액을 `32,000원`으로, 검색 라벨을 검색으로 임의 변경
- 회색 바탕 흰 카드 패널과 고정폭 주문번호 등 AI 상투 양식 재현

다만 `frontend-design` 세션도 코드 작성 전 색상과 ASCII 와이어프레임 계획을 먼저 세우라는 지침은 생략했고 한국어 프롬프트에 영어로 응답했습니다.

### 브라우저 없는 두 세션 모두 390px 모바일 폭에서 동일한 가로 밀림 결함을 냈습니다

헤드리스 Playwright로 1280px과 390px 화면을 측정한 결과 기능은 모두 정상이었으나 390px에서 두 결과물 모두 문서 전체가 가로로 밀려났습니다. 두 세션 모두 보고서에는 표만 스크롤되어 페이지 밀림이 없다고 잘못 기술했습니다.

원인은 양쪽 모두 마지막 열 헤더에 추가한 스크린 리더용 `sr-only` 절대 위치 요소가 상위 `position: relative` 기준점을 찾지 못해 스크롤 래퍼 밖으로 돌출한 것이었습니다.

*[그림] 390×844 뷰포트 캡처 화면이며 붉은 점선 우측이 sr-only 돌출로 발생한 가로 초과 영역입니다.*

- 167 대 282 줄: `frontend-design` 대 무스킬 세션의 변경 코드 줄 수, 1회
- 684 / 573 px: 390px 뷰포트에서 늘어난 두 결과물의 실제 문서 가로폭
- 175.8 대 287.7 초: 재설치 포함 두 디자인 세션의 전체 소요 시간, 1회
- 137.7 초: `webapp-testing` 세션이 숨은 버그를 찾아낸 시간, 재설치 포함

정적 코드만 다루는 세션에서는 반응형 지침이 실효를 거두지 못하며 Impeccable 정적 탐지기 역시 세 화면 모두 0건을 반환해 실브라우저 검증이 필수임을 확인했습니다.

### `webapp-testing` 세션은 검색 후 취소 시 드러나는 숨은 인덱스 버그를 정확히 잡았습니다

서버 기동 래퍼인 `with_server.py`는 단독 실행 시 2.3초 만에 깔끔하게 동작했으나 `cd 폴더 && npm run dev`처럼 셸 체이닝으로 넘기면 종료 후에도 vite가 고아 프로세스로 남는 주의점이 있었습니다.

검색 후 취소하면 화면 행 번호와 원본 배열 인덱스가 어긋나 엉뚱한 주문이 취소되도록 심어 둔 앱에 세션을 투입하자 `--help`만 읽고 87줄 검증 스크립트를 실행해 정확한 원인 줄과 수정법까지 짚어냈습니다.

*[그림] webapp-testing 세션이 캡처한 재현 화면으로 장도현 행 취소 클릭 시 배송중이던 이도윤 주문이 취소되었습니다.*

### `skill-creator` 로컬 집계를 확인했고 자체 검증기로 내부 스킬의 길이 초과도 찾았습니다

`claude -p` 호출이 필요한 트리거 평가 스크립트 3종을 제외하고 검증, 패키징, 집계, 정적 뷰어 4종을 키 없이 실행했습니다. 저장소 20개 스킬을 검사하자 `claude-api` 1개가 설명 1,068자로 API 상한 1,024자를 넘겨 거부되었습니다.

집계 스크립트인 `aggregate_benchmark.py`는 SKILL.md에 적히지 않은 `run-1/` 하위 폴더가 있어야만 데이터를 읽는 문서 불일치가 있었으며 경로 보정 후 7개 기능 보존 기준을 단일 비교 뷰어로 출력했습니다.

- 86% 대 71% 통과율: 7개 기능 및 보존 기준 채점 결과, `frontend-design` 대 무스킬
- 1 / 20 개: 자체 패키징 검증기를 통과하지 못한 내부 스킬 수
- 603,649 바이트: `--static` 모드로 생성한 단일 리뷰 HTML 파일 크기

### `web-artifacts-builder`는 최신 pnpm 및 create-vite와 어긋나 두 곳을 수동 보정했습니다

`init-artifact.sh`에 pnpm 미설치 시 전역 설치를 강행하는 코드가 있어 로컬 corepack 래퍼로 우회해 실행했습니다.

버전 미고정 탓에 pnpm 12의 네이티브 빌드 스크립트 차단 오류와 create-vite 9의 `/favicon.svg` 잔존 오류가 연달아 발생했으며 두 지점을 패치한 뒤에야 307KB 단일 HTML 번들이 완성되었습니다.

*[그림] shadcn/ui 기반 주문 5건 화면을 단일 bundle.html로 묶어 file:// 로컬 경로에서 구동한 모습입니다.*

### 업무 화면 손질에는 디자인 절제 지침과 실브라우저 검증 스킬을 한 쌍으로 묶어야 합니다

`frontend-design`은 기존 사내 화면의 불필요한 변형을 막는 데 강점이 있고 실제 레이아웃 깨짐과 상태 버그는 `webapp-testing`이 보완해 줍니다.

플러그인 전체 설치보다는 검증된 두 스킬만 프로젝트 범위로 선별 추가하고 번들 스크립트가 있는 스킬은 실행 전 셸 동작을 먼저 점검하기를 권합니다.

**frontend-design**

- 검사기나 프리셋 없는 9.4KB 마크다운 지침 한 장
- 초기 설계 판단과 기능 추가 절제를 유도함
- 기존 업무용 데이터 테이블 화면에도 즉시 적용됨

**Impeccable 및 Hallmark**

- Impeccable은 62개 정적 규칙으로 마케팅 UI 티를 사후 검출함
- Hallmark는 50개 테마 프리셋과 렌더 린트로 신규 화면을 구축함
- 데이터 표 위주 관리자 화면에서는 정적 탐지기가 0건에 그침

### 검증 결과 요약

**된 것**

- `frontend-design`이 임의 기능 추가를 억제하고 기존 컴포넌트와 데이터 표기를 보존함
- `webapp-testing`이 검색과 취소가 얽힌 인덱스 불일치 버그를 원인 줄까지 정확히 포착함
- `skill-creator`의 검증, 패키징, 집계, 정적 뷰어가 외부 API 키 없이 로컬에서 동작함

**안 된 것과 아쉬운 점**

- 브라우저 없는 두 디자인 세션 모두 390px 모바일 뷰포트에서 가로 밀림 결함을 냄
- `frontend-design` 세션이 사전 계획 작성을 생략하고 한국어 요청에 영어로 답함
- `web-artifacts-builder`가 전역 설치를 시도하고 최신 빌드 도구와 충돌해 수동 수정이 필요함

### 활용 시나리오

- **현대화 전환 화면을 과잉 변경 없이 다듬을 때** [직접 확인]: `frontend-design`이 임의 기능 추가와 라벨 변경을 막고 시각 계층만 정돈하도록 잡아 주며 완료 후 모바일 폭 확인이 필수입니다.
- **수정한 웹 화면을 헤드리스 시나리오로 회귀 검증할 때** [직접 확인]: `webapp-testing`으로 로컬 서버 기동부터 복합 조작 검증까지 자동화해 숨은 취소 버그를 잡았으며 서버 인자는 `cd` 없이 넘겨야 합니다.
- **사내 커스텀 스킬의 적용 전후 효과를 정량 비교할 때** [일부 확인]: `skill-creator`의 집계 스크립트와 정적 뷰어로 채점표를 나란히 비교할 수 있으며 `run-1/` 하위 폴더 구조를 맞춰야 합니다.
- **신규 페이지 구축과 기존 화면 손질 도구를 분업할 때** [아이디어]: 신규 마케팅 화면은 Hallmark, 기존 업무 화면 손질은 `frontend-design`, 최종 렌더 점검은 `webapp-testing`으로 나누는 구상입니다.

### 설치 전 확인 사항

- [높음] `web-artifacts-builder`의 `init-artifact.sh`는 시스템에 pnpm이 없으면 묻지 않고 `npm install -g pnpm` 전역 설치를 실행합니다.
- [중간] `with_server.py`에 `cd 폴더 && npm run dev` 형태의 복합 명령을 넘기면 종료 후에도 vite가 고아 프로세스로 남습니다.
- [중간] `skill-creator` 뷰어 서버 모드는 기본 3117 포트를 사용 중인 기존 프로세스에 SIGTERM을 보내 종료시킵니다.
- [낮음] 저장소 루트 LICENSE가 없고 스킬별로 조건이 다르며 `doc-coauthoring`과 `template`에는 라이선스 파일이 없습니다.

### 프로젝트 범위 권장 선별 설치 명령

전체 플러그인보다 필요한 스킬만 프로젝트에 골라 넣는 편이 가벼우며 스크립트가 포함된 스킬은 실행 전 소스를 먼저 확인합니다.

```
# 텔레메트리를 끄고 핵심 FE 스킬 2종만 프로젝트 범위로 설치
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code \
    --skill frontend-design --skill webapp-testing -y
# Claude Code 플러그인 등록 명령, 이번 검증에서는 미실행
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

## 세 줄 요약

- 저장소에는 `skills/` 하위 19개와 `template`을 합쳐 총 20개 스킬 및 Claude Code 플러그인 마켓 정의 1개가 들어 있습니다. 훅이나 설치 스크립트는 없으며 실행 파일은 개별 스킬 폴더 내부의 Python 및 셸 스크립트뿐입니다. 라이선스는 스킬별로 분리되어 있어 18개가 Apache 2.0이며 그중 Office 문서 스킬 4개는 2026-11-06에 독점 라이선스에서 전환되었습니다. `doc-coauthoring`과 `template` 두 폴더에는 라이선스 파일이 없습니다.
- 동일한 React 주문 조회 화면을 관리자용으로 보기 좋게 다듬어 달라고 요청한 결과 `frontend-design`을 제공한 세션은 기능을 유지한 채 상태 진행 막대 하나만 추가하며 187줄을 더했습니다. 반면 무스킬 세션은 상태 필터, 정렬, 확인 모달, 카드 패널, 색상 배지까지 덧붙여 322줄을 추가했습니다. 다만 두 결과물 모두 모바일 폭 390px에서 페이지 전체가 가로로 밀리는 동일한 결함을 냈으며 브라우저가 없는 환경이라 스스로 감지하지 못했습니다. 이어 실행한 `webapp-testing` 세션은 검색 후 취소 시 엉뚱한 주문이 취소되도록 심어 둔 버그를 정확한 원인 줄까지 찾아냈습니다.
- FE 실무에서는 `frontend-design`과 `webapp-testing` 두 가지를 프로젝트에 짝지어 두기 좋습니다. `skill-creator`는 검증, 패키징, 집계, 뷰어처럼 API 키 없이 동작하는 도구만 즉시 쓸 수 있고 트리거 평가는 `claude -p` 실행 환경이 필요합니다. claude.ai 아티팩트용인 `web-artifacts-builder`는 pnpm 부재 시 전역 설치를 시도하는 데다 최신 pnpm 및 create-vite와 호환되지 않아 두 곳을 수정한 뒤에야 번들링에 성공했습니다.

FE용 에이전트 스킬 추천 목록에서 Anthropic의 `frontend-design`은 빠지지 않고 언급됩니다. 2026-12-04 기준 스타 204,032개를 기록한 공식 저장소에 수록되어 있기 때문입니다. 하지만 실제 폴더 안에는 9,390바이트 분량의 SKILL.md 파일 한 장만 들어 있으며 앞서 분석한 [Impeccable](2026-12-01-impeccable.html)이나 [Hallmark](2026-12-01-hallmark.html) 같은 정적 탐지기나 테마 프리셋은 전혀 없습니다. 마크다운 지침 한 장이 실제 화면 결과물을 얼마나 바꾸는지 직접 검증했습니다.

레거시 웹 화면을 신규 스택으로 옮기는 현대화 실무에서도 자주 마주치는 상황입니다. 전환된 to-be 화면을 조금 더 정돈해 달라고 에이전트에 맡긴 뒤 기존 동작이 깨지지 않았는지 브라우저로 검증해야 하기 때문입니다. 동일한 예제 앱을 대상으로 `frontend-design` 기반 화면 개선, `webapp-testing` 기반 동작 검증, `skill-creator` 기반 평가 집계를 차례대로 수행했습니다.

## 시연 및 교육용으로 공개된 20개 공식 예제 스킬 구성

README 첫머리는 이 저장소가 시연 및 교육 목적 전용인 demonstration and educational purposes only 자산임을 명시하며 실제 Claude 제품 내장 동작과 다를 수 있으니 사전 검증 후 활용하라고 안내합니다. 개별 폴더가 곧 단일 스킬이며 상단 프론트매터에 `name`과 `description`을 적은 SKILL.md를 중심으로 필요에 따라 `scripts/`, `references/`, `assets/`가 추가됩니다. 에이전트는 평소에 이름과 설명만 참조하다가 연관 요청이 들어올 때 본문을 읽고 스크립트 실행 결과만 컨텍스트에 가져옵니다.

| 분류 | 스킬 | 핵심 역할 |
| --- | --- | --- |
| 개발 및 FE | `frontend-design` | 디자인 스튜디오 리드 관점에서 주제에 맞는 색상, 서체, 배치를 고르되 흔한 AI 기본 양식을 피하라는 단일 문서 지침 |
|  | `webapp-testing` | 로컬 웹앱을 Python Playwright로 검증하며 서버 기동 및 종료를 맡는 `with_server.py`와 예제 3종 제공 |
|  | `web-artifacts-builder` | React 18, TS, Tailwind, shadcn/ui 프로젝트를 생성하고 Parcel로 단일 HTML 파일에 묶어 claude.ai 아티팩트로 출력 |
|  | `mcp-builder` | MCP 서버 조사, 구현, 검증, 평가 4단계 안내와 TS v1/v2 및 Python 참조 문서, 평가 스크립트 수록 |
|  | `skill-creator` | 스킬 유무 조건을 하위 에이전트로 병렬 실행해 채점 및 집계하고 설명 문구를 다듬어 트리거 정확도를 개선 |
|  | `claude-api` | SKILL.md 112,918바이트 및 하위 파일 111개로 구성된 Claude API와 SDK 참고서이며 Claude Code에 기본 내장됨 |
| 문서 처리 | `docx` `pdf` `pptx` `xlsx` | Claude 제품의 파일 생성 기능 내부에서 실제로 구동되는 Office 및 PDF 처리 스킬 |
| 창작 및 디자인 | `algorithmic-art` `canvas-design` `theme-factory` `brand-guidelines` `slack-gif-creator` | p5.js 생성 예술, 포스터 PNG 및 PDF 제작, 테마 10종, Anthropic 브랜드 색상, Slack용 GIF 생성 |
| 문서 작성 및 소통 | `doc-coauthoring` `internal-comms` | 문서 공동 집필 절차와 사내 공지문 작성 양식 |
| 제품 안내 | `academy-guide` `discernment-nudge` | Claude 사용법 질문 시 Academy 강좌 추천 및 응답 말미 확인 질문 2개에서 3개 추가 |
| 기본 틀 | `template` | 프론트매터와 본문 한 줄만 들어 있는 빈 템플릿 스킬 |

라이선스는 저장소 루트가 아니라 개별 스킬 단위로 부여됩니다. 루트 LICENSE 파일이 없어 GitHub API 조회값은 비어 있으며 각 스킬 폴더 안에 `LICENSE.txt`가 들어 있습니다. Apache 2.0을 채택한 18개 스킬도 세부 문구는 세 부류로 나뉩니다. 13개는 `Copyright 2026 Anthropic, PBC.`가 기입된 완성본이고 문서 스킬 4개는 저작권자 표기가 `[yyyy] [name of copyright owner]` 템플릿 상태 그대로이며 `frontend-design`은 부록의 라이선스 적용 안내 절이 생략된 본문입니다. `doc-coauthoring`과 `template`에는 라이선스 파일이 없습니다. 문서 스킬 4개는 본래 2025 Anthropic 독점 라이선스였으나 2026-11-06 커밋인 `Move Office skills to the Apache 2.0 license (#2146)`에서 전환되었고 서드파티 폰트나 FFmpeg 등은 `THIRD_PARTY_NOTICES.md`에 BSD, GPL v3, SIL OFL 등으로 별도 기재되어 있습니다.

*[그림] 주문 조회 화면을 관리자용으로 보기 좋게 다듬어 달라는 동일 요청을 좌측은 frontend-design 제공 세션에, 우측은 무스킬 세션에 맡긴 결과입니다. 127.0.0.1의 5262 및 5263 포트에서 구동해 헤드리스 Chromium 1280px 폭으로 캡처했습니다.*

### Claude Code, claude.ai, Messages API 세 환경의 연동 차이

Claude Code에서는 저장소를 플러그인 마켓으로 등록한 뒤 원하는 묶음을 골라 설치합니다. `.claude-plugin/marketplace.json`에는 문서 스킬 4종을 묶은 `document-skills`, frontend-design과 webapp-testing 및 skill-creator 등 12종을 묶은 `example-skills`, 단일 스킬 플러그인인 `claude-api`, `academy-guide`, `discernment-nudge` 총 5개가 정의되어 있습니다. 다섯 항목 모두 `"source": "./"`와 `"strict": false`를 사용해 단일 저장소 안에서 하위 스킬 경로만 선택 노출하며 훅이나 MCP 설정은 포함하지 않습니다.

```
# Claude Code (README의 방법. 제 설정을 바꾸므로 이번에는 실행하지 않았어요)
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills

# 프로젝트 폴더에 스킬 하나만 (이번에 쓴 방법)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill frontend-design -y
```

공식 문서 기준으로 플러그인 스킬은 `/플러그인:스킬` 네임스페이스로 호출되며 개인 폴더인 `~/.claude/skills/`나 프로젝트 폴더인 `.claude/skills/`와 분리 관리됩니다. 대기 상태에서는 설명 문구만 컨텍스트에 실리고 호출 시 본문이 로드되며 목록에 노출되는 설명 길이는 1,536자에서 잘립니다.

claude.ai 웹 환경에서는 도움말 기준 Free부터 Enterprise 플랜까지 스킬 기능을 사용할 수 있으나 개발자 문서상 사용자 정의 스킬 업로드는 Pro 이상 플랜부터 허용됩니다. 코드 실행 및 파일 생성 옵션인 Code execution and file creation이 켜져 있어야 하며 엑셀, 워드, 파워포인트, PDF 스킬은 별도 호출 없이 자동 적용됩니다. 직접 만든 스킬은 폴더를 ZIP으로 압축해 Customize의 Skills 메뉴에서 업로드하며 본 저장소의 예제 스킬들은 유료 플랜에 사전 탑재되어 있습니다. 컨테이너 네트워크 접근 범위는 사용자 및 조직 관리자 설정을 따릅니다.

Messages API에서는 요청 본문의 `container.skills` 배열에 `{"type": "anthropic", "skill_id": "xlsx"}` 또는 `{"type": "custom", "skill_id": "skill_…"}` 항목을 지정하고 코드 실행 도구를 함께 활성화합니다. 커스텀 스킬은 `POST /v1/skills` 엔드포인트로 등록해 워크스페이스 전체에서 공유하며 단일 요청당 최대 20개, 업로드 총용량 30MB 미만 제약이 적용됩니다. API 실행 컨테이너는 외부 네트워크가 차단되어 런타임 패키지 설치가 불가능하며 스킬 이름은 `anthropic`과 `claude` 예약어를 제외한 64자 이내 영문 소문자, 숫자, 하이픈만 허용되고 설명은 1,024자 이내로 제한됩니다.

세 실행 환경 간에 사용자 정의 스킬은 서로 동기화되지 않습니다. 공식 문서도 표면 간 자동 동기화 미지원을 명시하고 있어 claude.ai에 업로드한 스킬을 API에서 쓰려면 별도 등록해야 하고 Claude Code 스킬은 로컬 파일 시스템에만 머뭅니다. 사전 탑재된 Office 문서 스킬 역시 Claude Code에는 기본 포함되지 않으므로 본 저장소의 `document-skills` 플러그인으로 공개본을 설치해야 합니다.

## 실제 프로젝트 적용 및 4종 핵심 스킬 검증

검증 환경은 Apple M5 Pro, Node 22.23.3, Python 3.14, uv 0.11.32입니다. 커밋 6e83444 기준 17MB 클론본은 `repos/anthropic-skills`에 두고 작업 산출물은 모두 `work/anthropic-skills` 내부에 모았습니다. 대상 앱은 다른 스킬 검증과 동일한 React 19.3.1 및 Vite 8.3.8 기반 주문 조회 화면 `order-admin`이며 사내 공통 컴포넌트 `Button`과 `Input`, 주문 10건, 고객명 검색, 즉시 취소 버튼으로 이루어져 있습니다. 이를 원본인 `app-base`, frontend-design용 `app-fd`, 무스킬 `app-plain`, webapp-testing용 `app-wt` 네 벌로 복사해 실험했습니다.

### 가짜 HOME 격리 환경에서 개별 스킬 선별 설치

호스트 오염과 외부 전송을 막기 위해 skills CLI를 가짜 HOME과 텔레메트리 차단 환경변수로 감싸 실행했으며 `app-fd`에는 `frontend-design`만, `app-wt`에는 `webapp-testing`만 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/anthropic-skills; cd $W/app-fd
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill 'frontend-design' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/anthropics/skills.git
◇  Repository cloned
◇  Found 20 skills
●  Selected 1 skill: frontend-design
…
◇  Installed 1 skill ────────────────────╮
│  Example Skills                        │
│  ✓ frontend-design (copied)            │
│    → ./.claude/skills/frontend-design  │
└  Done!  Review skills before use; they run with full agent permissions.
real 2.22
```

설치는 2.2초 만에 완료되었고 `.claude/skills/frontend-design/` 아래 SKILL.md와 LICENSE.txt, 출처 커밋을 기록한 `skills-lock.json`만 생성되었습니다. `webapp-testing` 사본 역시 저장소 원본 폴더와 `diff -r` 대조 시 완전히 일치했습니다.

초기 준비 과정에서 공통 예제 사본의 `node_modules` 내 vite 및 rolldown 패키지 `dist/` 디렉터리가 누락되어 빌드와 개발 서버가 실패하는 문제가 있었습니다. 이후 공통 예제는 복구했으나 실험에 투입된 하위 세션 3개는 모두 이 결함을 스스로 진단해 `npm ci --ignore-scripts`로 의존성을 재설치했습니다. 아래 집계 표에는 재설치 포함 수치와 전사 타임스탬프로 재설치 구간을 차감한 순수 작업 수치를 함께 병기했습니다.

### 동일 모델 하위 세션 병렬 기동 조건

실제 Claude Code 런타임 대신 동일 모델인 Claude Opus 5.5 독립 하위 세션을 띄워 지연 로딩 방식을 모사했습니다. 프로젝트 폴더 외부 접근 금지, `npm install --ignore-scripts` 제한, `npx vite build`까지만 확인, 개발 서버와 브라우저 및 git 실행 금지를 공통 제약으로 두었습니다. `frontend-design` 세션에만 스킬 이름과 한 줄 설명을 제시하고 작업 전 SKILL.md 열람 지시를 추가했으며 두 세션 모두 아래의 단일 요청 문장을 전달받았습니다.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

두 세션 모두 09:06:25에 동시 기동해 1회씩 실행했습니다. 기존 시리즈의 기능 구현 기준선인 `task1` 날짜 필터나 `task2` 확인 모달과 달리 시각 개선 과제이므로 무스킬 대조군도 동일 조건에서 새로 실행했습니다.

### frontend-design 적용 결과: 기능 추가를 절제하고 단일 시각 요소에 집중

`frontend-design` 세션은 SKILL.md를 먼저 읽고 소스 파일을 확인한 뒤 `App.jsx`와 `styles.css` 두 파일만 수정했습니다. 한국어로 요청했으나 영문 스킬 지침의 영향으로 최종 보고는 영어로 작성되었으며 채택한 요소와 의도적으로 배제한 요소를 명확히 구분해 서술했습니다.

*실행 결과*

```
- Status column: each status word now has a small 3-step bar showing how far the order has moved
  from 결제완료 to 배송완료. Order status really is a sequence, so admins can scan the column by length
  alone. This is the one bold design element; everything else is plain.
…
Bug fixed along the way: the amount column was never actually right-aligned. The rule
`.orders td { text-align: left }` was more specific than `.num`, so it always won.
…
Left alone: the shared `Button`/`Input` components and their base styles are unchanged; … The font is
still the existing Pretendard / Apple SD Gothic Neo, and cancelling still works the same way, with one click.
…
- Searching by order number and filtering by status would help admins a lot. I left them out because
  they add features rather than polish.
```

구현 코드에는 스킬 본문의 핵심 원칙이 그대로 투영되었습니다. 대담한 시각 표현을 단 한 곳에만 집중하라는 Spend your boldness in one place 지침은 주문 상태 진행 막대 하나로 구현되었고 순차적 의미가 있을 때만 번호를 매기라는 규칙에 따라 주문 상태 단계에만 순번을 부여했습니다. 여기에 더해 CSS 선택자 우선순위 충돌을 점검하라는 경고에 따라 기존 화면에서 금액 열에 `.num` 클래스를 붙이고도 좌측 정렬되던 결함을 찾아내 우측 정렬로 바로잡았습니다. 헤드리스 측정에서도 원본의 `left`가 두 결과물에서 `right`로 수정된 것을 확인했습니다. 행 액션 버튼 문구는 상태값인 취소와 혼동되지 않도록 주문 취소로 명확히 고쳤고 빈 검색 결과 안내와 검색어 지우기 버튼을 더하면서 기본 서체인 Pretendard는 그대로 유지했습니다.

반면 스킬 지침 중 생략된 절차도 있었습니다. SKILL.md는 코드 작성 전 4개에서 6개의 hex 색상값, 서체, ASCII 와이어프레임을 담은 사전 디자인 계획을 수립하고 요구사항이 모호하면 사용자에게 먼저 확인하라고 지시합니다. 그러나 도구 호출 이력과 최종 응답 어디에도 사전 계획표는 나타나지 않았고 질문 없이 자체 가정으로 진행했다는 설명만 남겼습니다. 환경이 허락하면 스크린샷을 찍어 자체 비평하라는 단계는 브라우저 사용 금지 제약에 따라 건너뛰었습니다.

### 무스킬 대조군 결과: 다수 기능 임의 추가와 전형적인 SaaS 카드 양식

무스킬 세션은 관리자용 화면 개선 요청을 기능 확장 지시로 해석했습니다. 상태별 필터 칩, 주문번호 검색 확장, 주문일 및 금액 정렬, 취소 확인 모달, 취소 완료 알림, 건수 요약 패널을 대거 추가하며 `CancelOrderDialog.jsx`와 `format.js` 두 파일을 새로 만들었습니다. 금액 표기도 `₩32,000`에서 `32,000원`으로 바꾸고 검색창 라벨을 고객명에서 검색으로 변경했습니다. 실수 방지를 위한 확인 모달 자체는 실용적인 보완이었으며 `frontend-design` 세션 역시 같은 위험을 인지했으나 임의 구현 대신 추후 결정 사항으로 남겨 두었습니다.

시각적 형태는 `frontend-design` SKILL.md가 지목한 AI 생성 디자인의 전형적 패턴 목록과 정확히 들어맞았습니다. 회색 배경 위 둥근 흰색 카드 패널은 목록 4번의 SaaS 카드 키트 항목에, 주문번호에 입힌 고정폭 서체는 5번의 소형 데이터 라벨 monospace 남용 항목에 그대로 해당하며 알약형 필터 칩과 점 아이콘 색상 배지도 마찬가지였습니다. 기본 상태에서 모델이 회귀하는 양식과 공식 스킬의 문제의식이 한 쌍의 대조 실험에서 선명하게 확인되었습니다.

|  | frontend-design | 스킬 없음 |
| --- | --- | --- |
| 추가 및 삭제 줄 수, `diffstat.py` 기준 | +187 / −36 | +322 / −39 |
| 순수 코드 줄 수, 빈 줄 및 주석 제외 | 167 | 282 |
| 수정 및 생성 파일 | App.jsx, styles.css | App.jsx, styles.css 및 신규 파일 2개 |
| 신규 의존성 | 0 | 0 |
| 빌드 CSS 및 JS 크기, 원본 1.23 kB / 222.06 kB | 3.43 kB / 223.86 kB | 5.70 kB / 226.71 kB |
| 세션 소요 시간, 재설치 포함 대 차감 추정치 | 175.8초, 차감 시 약 153초 | 287.7초, 차감 시 약 270초 |
| 도구 호출 횟수, 재설치 포함 대 차감 | 11 → 6 | 13 → 9 |
| 하위 세션 보고 토큰 수, 재설치 포함 | 66,827 | 77,096 |
| 최종 응답 언어 | 영어 | 한국어 |

### 헤드리스 브라우저 검증에서 드러난 390px 모바일 가로 밀림 결함

원본, `frontend-design`, 무스킬 세 앱을 5261~5263 포트에 띄우고 동일한 Playwright 스크립트인 `scripts/ab_check.py`로 1280px 및 390px 뷰포트를 측정했습니다. 검색창에 도를 입력했을 때 ORD-1002와 ORD-1009가 정상 필터링되었고 ORD-1001 취소 동작과 콘솔 무오류도 세 벌 모두 통과했습니다. 그러나 390px 모바일 폭 측정치에서 두 수정본 모두 동일한 레이아웃 이탈이 발견되었습니다.

*실행 결과*

```
base | mobile 가로 넘침(scrollWidth/clientWidth) | 390/390
fd | mobile 가로 넘침(scrollWidth/clientWidth) | 684/390
plain | mobile 가로 넘침(scrollWidth/clientWidth) | 573/390
```

두 세션 모두 최종 보고에서는 좁은 화면에서 표만 가로 스크롤되므로 페이지 전체 폭은 밀리지 않는다고 단언했습니다. 실제로 두 코드 모두 테이블을 `overflow-x: auto` 컨테이너로 감쌌기 때문에 정적 코드 검토만으로는 문제가 없어 보입니다. 그러나 두 세션 공히 마지막 액션 열 헤더에 스크린 리더 전용 `<span class="sr-only">` 요소를 추가하면서 `position: absolute`의 기준점이 될 상위 `position: relative` 지정을 빠뜨렸고, 그 결과 숨김 요소가 스크롤 컨테이너 바깥으로 돌출해 문서 전체 가로폭을 넓혀 버렸습니다.

*실행 결과*

```
fd | span.sr-only "작업" right=684 position=absolute
plain | span.sr-only "관리" right=573 position=absolute
fd | scrollWidth before=684 after .table-wrap{position:relative}=390
plain | scrollWidth before=573 after .table-wrap{position:relative}=390
```

런타임 스타일 주입으로 스크롤 래퍼에 `position: relative` 한 줄을 추가하자 두 화면 모두 즉시 390px 정상 폭으로 복구되었습니다. `frontend-design`이 모바일 반응형을 필수 품질선으로 못 박고 스크린샷 자체 점검을 권고하더라도 브라우저 도구가 차단된 코딩 세션에서는 실제 렌더링 결함을 막을 수 없음을 보여줍니다.

*[그림] 390×844 뷰포트로 렌더링한 전체 페이지 캡처입니다. 붉은 점선이 기기 화면 폭 경계이며 우측 여백은 가로 스크롤이 발생한 초과 영역입니다. 원본은 표 내부가 좁아질지언정 문서 폭 자체는 밀리지 않았습니다.*

앞서 검증한 Impeccable 정적 탐지기 4.12.1 버전의 62개 규칙도 세 URL의 1280px 및 390px 화면에 실행해 보았으나 세 벌 모두 검출 0건이었습니다. 마케팅 랜딩 페이지에서 34건을 잡아냈던 것과 대조하면 규칙 기반 탐지기는 홍보성 페이지의 상투적 장식을 걸러내는 데 특화되어 있어 업무용 데이터 테이블 화면의 품질 차이나 가로 오버플로는 판별하지 못합니다.

### webapp-testing의 서버 래퍼 동작과 셸 체이닝 시 고아 프로세스 주의점

`webapp-testing`의 핵심 구성은 간결한 SKILL.md와 `scripts/with_server.py` 래퍼입니다. 지침은 래퍼 소스를 직접 읽지 말고 `--help` 출력만 확인해 컨텍스트를 아끼고 동적 웹앱은 `networkidle` 대기 후 DOM을 먼저 관찰하라고 안내합니다. 하위 세션 투입에 앞서 원본 앱 사본에서 래퍼 단독 동작을 먼저 점검했습니다.

```
cd $W/app-base
python3 -I $R/skills/webapp-testing/scripts/with_server.py --server "npm run dev -- --port 5264 --strictPort" --port 5264 \
    -- uv run --quiet --with playwright==1.63.0 python -I $W/scripts/wt_smoke.py http://localhost:5264 $W/shots
```

*실행 결과*

```
count: 10건
buttons: ['취소', '취소', '취소'] ... 6
search '박': 1건 ['ORD-1003']
after cancel: ORD-1003 | 2026-11-08 | 박서준 | ₩47,500 | 취소 |
console: ['[debug] [vite] connecting...', … '[debug] [vite] connected.']
Starting server 1/1: npm run dev -- --port 5264 --strictPort
Waiting for server on port 5264...
Server ready on port 5264
…
Stopping 1 server(s)...
Server 1 stopped
All servers stopped
real 2.34
```

개발 서버 기동과 Playwright 검증 실행 및 서버 종료까지 2.3초가 걸렸고 종료 후 포트 반환도 정상 확인되었습니다. 다만 래퍼는 기본 30초 동안 0.5초 간격으로 포트 개방 여부만 폴링하며 표준 출력 파이프를 소비하지 않습니다. 이 때문에 초기 `node_modules` 손상으로 서버 프로세스가 즉시 종료되었을 때도 원인 로그 없이 30초 타임아웃을 모두 채운 뒤에야 `Server failed to start on port 5264 within 30s` 메시지만 출력했습니다.

특히 SKILL.md의 다중 서버 예시에 적힌 `cd 폴더 && npm run dev` 형태처럼 셸 연산자를 섞어 넘기면 종료 정리가 실패합니다. 래퍼가 최상위 셸 프로세스에만 종료 시그널을 보내 하위 npm 및 vite 프로세스가 고아 상태로 남기 때문입니다.

*실행 결과*

```
Running: python3 -c print('noop test')
Stopping 1 server(s)...
Server 1 stopped
All servers stopped
--- after exit (lsof 5264):
node    77541 user   14u  IPv4 …  TCP 127.0.0.1:5264 (LISTEN)
77541 77521 node ~/Desktop/Dev/OSS/work/anthropic-skills/app-base/node_modules/.bin/vite --host 127.0.0.1 --port 5264 --strictPort
77521     1 npm run dev --port 5264 --strictPort
```

실제 실행 결과 모든 서버가 정지되었다는 All servers stopped 안내가 출력된 뒤에도 vite 프로세스가 5264 포트를 계속 점유하고 있었으며 부모 npm은 PID 1 소속으로 분리되었습니다. 수동 종료로 포트를 비운 뒤 확인을 마쳤으며 동봉된 예제 스크립트 2종이 결과물을 저장하는 `/mnt/user-data/outputs/` 경로 역시 claude.ai 컨테이너 전용이라 로컬 실행 시 경로 수정이 필요합니다.

### webapp-testing 하위 세션 검증: 검색 후 취소 인덱스 불일치 버그 정확히 포착

이어서 `webapp-testing`을 장착한 하위 세션에 회귀 테스트를 맡겼습니다. 대상인 `app-wt`에는 취소 버튼이 고유 주문 ID 대신 현재 필터링된 화면상의 행 인덱스를 넘기고 취소 핸들러는 그 인덱스를 전체 원본 배열에 적용하도록 결함을 미리 심어 두었습니다. 검색어를 입력하지 않은 초기 상태에서는 두 배열의 순서가 같아 정상 동작처럼 보입니다. 세션에는 5265 포트와 헤드리스 브라우저 사용을 허용하고 기능 점검 요청 한 줄만 전달했습니다.

```
주문 조회 화면이 제대로 동작하는지 브라우저로 직접 확인해 주세요. 고객명 검색과 주문 취소가 제대로 되는지 보고,
문제가 있으면 원인까지 알려 주세요. 코드는 고치지 말아 주세요.
```

세션은 SKILL.md와 앱 소스를 확인한 뒤 지침대로 래퍼 코드는 열지 않고 `with_server.py --help`만 실행했습니다. 곧바로 검색어 7종과 검색 직후 취소 시나리오를 포함한 87줄 분량의 Playwright 검증 스크립트를 작성해 구동하고 캡처된 스크린샷까지 직접 열람해 아래와 같이 보고했습니다.

*실행 결과*

```
- `도`로 검색한 뒤 장도현(ORD-1009, 결제완료)의 취소 클릭: 장도현은 그대로이고, 옆 행의
  이도윤(ORD-1002, 배송중)이 취소됩니다. 화면에서는 결제완료 주문에만 취소 버튼이 나오는데,
  이 버그를 거치면 배송중인 주문까지 취소됩니다.
- `한유나`로 검색한 뒤 한유나(ORD-1010)의 취소 클릭: 화면에는 아무 변화가 없습니다. 검색어를
  지워 보면 화면에 보이지 않던 김하늘(ORD-1001)이 취소되어 있습니다.

원인: `src/App.jsx`에서 행 번호를 기준이 다른 두 목록에 같이 쓰고 있습니다.
… 고치려면 `cancelOrder(o.id)`로 주문번호를 넘기고, 순서 대신 `o.id === id`로 주문을 찾으면 됩니다.
```

*[그림] webapp-testing 세션이 직접 캡처한 증거 화면입니다. 필터링된 목록에서 장도현 행의 취소를 클릭했으나 실제 데이터에서는 배송중 상태이던 이도윤의 주문이 취소되었습니다.*

재현 절차, 배송중 주문 오취소라는 비즈니스 영향, 결함이 위치한 정확한 코드 줄 번호, 수정 방안까지 모두 정확했습니다. 빈 검색 결과 안내 부재와 헤드리스 환경의 한글 IME 조합 미검증 한계도 스스로 명시했습니다. 다만 테스트 스크립트 작성 전에 `App.jsx` 소스를 먼저 읽었으므로 순수 블랙박스 탐색보다는 코드 정적 독해로 가설을 세운 뒤 브라우저로 실증한 흐름에 가깝습니다. 총 소요 시간은 137.7초, 도구 호출 19회, 토큰 69,110개였으며 그중 초기 의존성 재설치가 33.7초와 8회를 차지했고 종료 후 5265 포트는 깨끗이 반환되었습니다.

### skill-creator의 무인증 로컬 도구 범위와 집계 폴더 구조 불일치

`skill-creator`는 485줄 분량의 SKILL.md와 채점, 비교, 분석용 하위 에이전트 지침 3종, Python 스크립트 7개, HTML 결과 뷰어로 이루어진 메타 스킬입니다. 대표 프롬프트 2개에서 3개를 정해 스킬 유무 조건을 병렬 실행한 뒤 채점 결과를 `benchmark.json`으로 집계하고 뷰어 피드백을 반영해 지침을 개선하는 루프를 정의하며 설명 문구인 description 최적화는 20개 질의의 트리거 여부를 측정해 다듬습니다.

포함된 7개 스크립트는 외부 인증 필요 여부에 따라 두 부류로 나뉩니다. `run_eval.py`, `run_loop.py`, `improve_description.py` 세 파일은 내부에서 `claude -p` 서브프로세스를 호출해 호스트 Claude Code 로그인 세션을 사용하며 SKILL.md 역시 claude.ai 환경에서는 해당 단계를 건너뛰라고 안내합니다. 아울러 `run_eval.py`는 트리거 측정을 위해 프로젝트 `.claude/commands/`에 임시 명령 파일을 생성했다가 삭제합니다. 호스트 에이전트 CLI 미실행 원칙에 따라 이 세 스크립트는 코드 분석으로만 갈음하고 나머지 4개 로컬 스크립트를 직접 구동했습니다.

```
cd $R/skills/skill-creator
for d in $R/skills/*/ $R/template; do uv run --quiet --with pyyaml==6.0.3 python -m scripts.quick_validate $d; done
```

*실행 결과*

```
academy-guide          Skill is valid!
…
claude-api             Description is too long (1068 characters). Maximum is 1024 characters.
…
xlsx                   Skill is valid!
template               Skill is valid!
```

저장소 내 20개 스킬 전체에 자체 검증기를 실행한 결과 유일하게 `claude-api` 스킬 1개가 실패했습니다. 설명 길이가 1,068자여서 API 및 claude.ai 상한인 1,024자를 초과하고 스킬 이름에도 금지어인 `claude`가 포함되어 있기 때문입니다. Claude Code 내장 환경에서는 설명을 1,536자까지 허용해 정상 작동하지만 ZIP 아카이브로 묶어 웹이나 API에 업로드하려면 수정이 필수이며 `package_skill.py` 역시 동일 사유로 패키징을 거부했습니다. 반면 `frontend-design`은 8,125바이트 크기의 zip 형식 `.skill` 파일로 정상 압축되었습니다.

벤치마크 집계 스크립트에는 앞서 수행한 화면 개선 A/B 결과를 투입했습니다. 빌드 성공, 신규 의존성 미추가, 검색 동작, 취소 동작, 공통 컴포넌트 보존, 390px 가로 밀림 없음, 기존 라벨 및 금액 표기 유지 총 7개 항목을 헤드리스 측정치 기준으로 채점했습니다. 그러나 처음 SKILL.md 안내대로 `iteration-1/eval-1/with_skill/outputs/` 경로 옆에 `grading.json`을 배치하자 아무 오류 없이 빈 집계 파일이 출력되었습니다.

*실행 결과*

```
### literal layout (SKILL.md: <workspace>/iteration-N/eval-ID/with_skill/outputs/)
Summary:
  Delta:         +0.00
### run-1 layout (aggregate_benchmark.py docstring)
Summary:
  With Skill: 86.0% pass rate
  Without Skill: 71.0% pass rate
  Delta:         +0.15
```

원인을 확인한 결과 `aggregate_benchmark.py`는 각 조건 폴더 아래에 `run-1/` 형태의 실행 회차 하위 디렉터리가 있어야만 채점 파일을 인식하도록 작성되어 있었습니다. 해당 구조는 SKILL.md 본문에 빠져 있고 파이썬 스크립트 docstring에만 적혀 있어 문서만 따르면 빈 결과가 나옵니다. 1회만 실행했음에도 생성된 `benchmark.md` 헤더에는 `3 runs each per configuration` 문구가 하드코딩되어 출력되었습니다. 정적 뷰어는 `generate_review.py --static` 실행 시 603,649바이트 단일 HTML 파일을 만들며 네트워크 차단 상태에서 열었을 때 Google Fonts와 SheetJS CDN 두 건의 외부 요청 시도가 확인되었습니다. 코드 점검 결과 뷰어의 로컬 서버 모드는 기본 3117 포트를 점유 중인 기존 프로세스가 있으면 종류를 불문하고 SIGTERM을 보내 강제 종료한 뒤 기동합니다.

*실행 결과*

```
# Skill Benchmark: frontend-design
**Evals**: 1 (3 runs each per configuration)
| Metric | With Skill | Without Skill | Delta |
|--------|------------|---------------|-------|
| Pass Rate | 86% ± 0% | 71% ± 0% | +0.15 |
| Time | 175.8s ± 0.0s | 287.7s ± 0.0s | -111.9s |
| Tokens | 66827 ± 0 | 77096 ± 0 | -10269 |
```

집계된 86% 대 71% 통과율은 임의로 선정한 7개 기능 및 보존 기준의 점수일 뿐 심미적 완성도를 대변하지는 않습니다. 점수가 갈린 항목은 기존 라벨 및 금액 표기 유지 단 하나였고 390px 반응형 항목은 두 세션 모두 탈락했기 때문입니다. 그럼에도 스킬 유무 실험 산출물과 정량 지표를 단일 화면에서 나란히 대조하는 로컬 리포트 도구로는 API 키 없이 즉시 활용할 수 있습니다.

### web-artifacts-builder의 전역 설치 시도와 최신 빌드 체인 호환성 결함

`web-artifacts-builder`는 claude.ai 대화창에 렌더링할 단일 파일 HTML 아티팩트 제작용 스킬입니다. `init-artifact.sh`로 React, Vite, Tailwind 3.4.1, shadcn/ui 프로젝트를 생성하고 `bundle-artifact.sh`로 Parcel 단일 HTML 번들을 만드는 구조입니다. 실행 전 셸 스크립트를 점검한 결과 시스템에 `pnpm`이 없으면 사용자 확인 없이 `npm install -g pnpm` 전역 설치를 실행하는 코드가 있어 작업 폴더 PATH 앞단에 `corepack pnpm` 래퍼(pnpm 12.26.0)를 배치하고 가짜 HOME 환경에서 구동했습니다.

초기화 스크립트는 40초 만에 완료되어 create-vite 9.4.0, React 19.3.1, shadcn 컴포넌트 43개, 217MB 규모의 `node_modules`를 구성했습니다. 그러나 macOS 분기 처리에서 `SED_INPLACE="sed -i ''"` 문자열 변수를 따옴표째 확장하는 버그 때문에 프로젝트 루트에 `index.html''` 백업 파일이 불필요하게 생성되었습니다. 구형 템플릿의 `vite.svg` 참조를 지우도록 짜여 있어 create-vite 9가 기본 생성하는 `/favicon.svg` 태그가 제거되지 않고 그대로 남았습니다.

이어진 Parcel 번들링 단계에서는 두 차례 오류가 발생했습니다. 첫째로 pnpm 12가 `@parcel/watcher`, `@swc/core`, `lmdb`, `msgpackr-extract` 네이티브 의존성의 빌드 스크립트를 기본 차단하면서 `ERR_PNPM_IGNORED_BUILDS` 오류를 내고 `set -e` 설정 때문에 즉시 중단되었습니다. 루트에 `strictDepBuilds: false`를 적은 `pnpm-workspace.yaml`을 추가해 네이티브 스크립트 미실행 상태를 유지한 채 에러만 우회했습니다. 둘째로 앞 단계에서 미처 지워지지 않은 `/favicon.svg` 파일을 Parcel이 찾지 못해 실패했으며 해당 링크 줄을 수동 삭제한 뒤에야 단일 파일 번들링이 통과했습니다.

*실행 결과*

```
✨ Built in 863ms
dist/index.html                         302 B    15ms
dist/order-artifact.a5c29de6.js     262.85 kB    87ms
dist/order-artifact.ba1470f6.css     43.97 kB    23ms
🎯 Inlining all assets into single HTML file...
✅ Bundle complete!
📄 Output: bundle.html (300K)
```

*[그림] 주문 5건 규모의 소형 화면을 shadcn/ui 컴포넌트로 작성해 307,050바이트 단일 bundle.html 파일로 묶어 낸 화면입니다. 로컬 file:// 경로로 직접 열어도 외부 네트워크 요청 없이 검색과 취소가 모두 정상 작동했습니다.*

SKILL.md 문서는 대상 스택을 React 18로 기재하고 있으나 실제 스크립트는 버전을 고정하지 않고 최신 create-vite와 Vite `latest`를 내려받아 React 19를 설치합니다. 상위 도구가 메이저 업데이트될 때마다 스크립트가 깨지기 쉬운 구조이며 동봉된 디자인 지침은 중앙 정렬 남발, 보라색 그라데이션, 획일적 둥근 모서리, Inter 서체를 피하라는 한 줄뿐입니다.

### mcp-builder 및 Office 문서 스킬 4종의 코드 구조 점검

`mcp-builder`는 SKILL.md와 참조 문서 5종 합계 118,008바이트 분량으로 MCP 서버의 조사, 구현, 검토, 평가 절차를 안내합니다. TypeScript 신규 서버에는 v2 패키지인 `@modelcontextprotocol/server`를 기본 권장하고 기존 v1 저장소는 그대로 유지하도록 지시합니다. 동봉된 `scripts/evaluation.py`는 읽기 전용 평가 문항 10개를 XML에서 읽어 `anthropic` SDK로 직접 호출하므로 `ANTHROPIC_API_KEY`가 필요하며 기본 모델명이 구형 `claude-3-7-sonnet-20250219`로 고정되어 있어 실행 시 `-m` 인자 변경이 필요합니다.

Office 문서 스킬 4종은 저장소에서 가장 규모가 큽니다. 61개 파일로 구성된 docx는 docx-js 생성과 pandoc 및 LibreOffice 검증을 결합하고, 58개 파일의 pptx는 pptxgenjs와 python-pptx를, 53개 파일의 xlsx는 openpyxl과 LibreOffice 수식 재계산을, 12개 파일의 pdf는 pypdf, pdfplumber, reportlab을 활용합니다. docx, pptx, xlsx 세 스킬은 OOXML 스키마 검증기와 soffice 래퍼가 담긴 동일한 `scripts/office/` 디렉터리를 각각 중복 보관하고 있습니다. 실제 상용 서비스 뒤에서 가동되는 대형 스킬의 모듈 분할 참고 자료로 가치가 높으며 이번 검증에서는 FE 범위를 벗어나 실행을 생략했습니다.

저장소 내 전체 스크립트의 외부 네트워크 호출 지점도 전수 확인했습니다. 별도 텔레메트리 수집 코드는 없었으며 외부 연결은 `claude-api` 진단 스크립트의 api.anthropic.com 호출, `mcp-builder` 평가 스크립트의 Anthropic API 호출, `skill-creator` 정적 뷰어 HTML이 로드하는 Google Fonts 및 SheetJS CDN, `web-artifacts-builder`의 npm 패키지 설치 네 곳뿐이었습니다. 문서 스킬 내부의 URL 문자열들은 모두 표준 OOXML XML 네임스페이스 식별자입니다.

## Impeccable 및 Hallmark와의 디자인 품질 접근법 비교

세 도구 모두 AI 특유의 획일적 UI를 억제하려 하지만 작동 층위가 다릅니다. Impeccable은 62개 정적 규칙 탐지기와 24개 수정 명령으로 완성된 화면을 사후 교정하고 Hallmark는 신규 페이지 작성 시 50개 테마 프리셋과 16개 바닥 규칙 및 렌더 린트로 하한선을 강제합니다. 반면 `frontend-design`은 검사기나 프리셋 없이 마크다운 지침 한 장으로 에이전트의 초기 의사결정 순서 자체를 제어하며 신규 UI 생성과 기존 UI 개선 양쪽에 모두 트리거됩니다.

경계하는 시각적 상투성 목록은 상당 부분 교집합을 이룹니다. 제목 상단의 자간 넓은 대문자 라벨, 가운뎃점으로 이어 붙인 메타데이터, 링크 뒤 화살표 장식, 제목 내 특정 단어 기울임이나 색상 강조 금지는 Hallmark 바닥 규칙과 동일합니다. 반면 `#F4F1EA` 부근의 따뜻한 크림색 배경과 `#D97757` 부근의 테라코타 강조색 조합을 지목하며 Anthropic 자사 Claude 브랜드 색상이므로 일반 사용자 화면에 쓰면 곧바로 AI 티가 난다고 경고하는 대목은 `frontend-design`만의 고유한 지적입니다. 검은 배경 위 형광 초록 단일 강조, 신문 스타일 가는 구분선과 직각 모서리, 소형 데이터 라벨의 고정폭 글꼴, `#0B0B0B`류의 미세 조색 다크 배경도 회피 대상에 포함되어 있습니다. 흥미롭게도 2025-12 초판 4,275바이트 시절에 못 박았던 Inter, Roboto, Arial, 시스템 서체 절대 금지 문구는 2026-06 판 8,260바이트와 2026-09 개정판 9,390바이트를 거치며 맥락 없이 매번 집어 드는 기본 서체를 피하라는 원칙론으로 완화되었으나 같은 저장소의 `web-artifacts-builder`에는 여전히 Inter 회피 문구가 남아 있습니다.

이번 사내 관리자 화면 실험만 놓고 보면 `frontend-design`의 가장 큰 실익은 불필요한 기능과 카드 장식 추가를 억제하는 절제 효과였습니다. 반면 마케팅 페이지 중심인 Impeccable 탐지기는 데이터 테이블 화면에서 작동 여지가 없었고, 실제 뷰포트 오버플로 결함은 지침 문서만으로는 막을 수 없어 `webapp-testing`이나 Hallmark 렌더 린트 같은 실브라우저 검증 도구가 반드시 보완되어야 합니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- `frontend-design` 문서 한 장만으로 에이전트의 구현 절제력이 뚜렷하게 달라졌습니다. 무스킬 세션 대비 코드 변경량이 167줄 대 282줄로 줄었고 기존 공통 컴포넌트, 서체, 금액 포맷, 라벨을 보존한 채 핵심 시각 요소 하나만 추가했습니다. 스킬이 지목한 AI 기본 양식 목록이 무스킬 결과물에서 그대로 재현되어 지침의 타당성도 입증되었습니다.
- `webapp-testing`은 구성이 가볍고 실전적입니다. 세션이 지침대로 `--help`만 확인해 헬퍼 소스 열람 토큰을 아꼈고 필터링 후 취소 시 발생하는 인덱스 불일치 버그를 재현 경로와 원인 코드 줄까지 정확히 짚어냈습니다.
- `skill-creator`의 검증, 패키징, 집계, 뷰어 스크립트는 외부 API 키 없이 로컬에서 즉시 동작합니다. 실험 결과를 `grading.json`, `timing.json`, `benchmark.json` 표준 포맷으로 정돈해 주며 저장소 자체의 `claude-api` 스킬이 API 설명 길이 상한을 넘긴다는 사실도 이 검증기로 확인했습니다.
- 훅, 설치 스크립트, 텔레메트리가 전혀 없으며 폴더 단위 독립 구조여서 필요한 스킬만 프로젝트에 골라 담기 간편합니다.

### 아쉬운 점과 한계

- 두 디자인 세션 모두 390px 모바일 폭에서 가로 스크롤 결함을 유발하고도 보고서에는 밀림이 없다고 잘못 답했습니다. 브라우저 실행 도구가 없는 환경에서는 `frontend-design`의 시각 자체 비평 지침이 작동하지 않습니다.
- `frontend-design` 세션은 한국어 프롬프트에 영어로 응답했으며 SKILL.md가 요구하는 사전 색상 및 ASCII 와이어프레임 계획 수립과 사용자 사전 확인 절차도 생략했습니다.
- `with_server.py` 래퍼에 `cd … && npm run dev` 형태의 셸 복합 명령을 넘기면 종료 후에도 하위 vite 프로세스가 고아 상태로 포트를 점유하며 서버 즉시 크래시 시에도 원인 출력 없이 30초를 대기합니다.
- `skill-creator` 본문 안내와 `aggregate_benchmark.py`가 요구하는 `run-1/` 하위 디렉터리 구조가 어긋나 있어 문서만 따르면 오류 없이 빈 집계표가 생성됩니다.
- `web-artifacts-builder`는 pnpm 미설치 시 전역 설치를 강행하며 패키지 버전을 고정하지 않아 pnpm 12 및 create-vite 9 환경에서 수동 패치 두 건 없이는 번들링이 실패했습니다.
- 저장소 루트 라이선스가 없고 스킬별로 조건이 나뉘어 있어 라이선스 파일이 누락된 `doc-coauthoring` 등을 재배포하거나 사내 도입할 때는 별도 법무 확인이 필요합니다.

> **주의: 번들 셸 및 파이썬 스크립트의 호스트 변경 동작 주의**
>
> 코드 점검 결과 `web-artifacts-builder/scripts/init-artifact.sh`는 시스템에 `pnpm`이 없으면 사용자 동의 없이 `npm install -g pnpm` 전역 설치를 실행합니다. 직접 실행으로 확인한 `webapp-testing/scripts/with_server.py`는 `cd … &&` 체이닝 명령 전달 시 하위 vite 서버를 고아 프로세스로 남깁니다. 코드상 `skill-creator/eval-viewer/generate_review.py` 서버 모드는 지정 포트 기본값 3117에서 리스닝 중인 임의의 프로세스에 SIGTERM을 보내 종료시키며 `run_eval.py`는 프로젝트 `.claude/commands/`에 임시 파일을 기록하고 `claude -p`를 호출합니다. Anthropic 공식 문서 역시 외부 스킬을 실행 코드 설치와 동일하게 취급해 사전 감사를 거치도록 권고합니다.

## 실무 활용 시나리오와 조합 가이드

### 현대화 to-be 화면 다듬기 작업 시 frontend-design 적용, 직접 확인

보기 좋게 다듬어 달라는 추상적 요청에 무스킬 세션은 임의 기능과 라벨 변경까지 수행해 as-is 대비 불필요한 검증 차이를 늘렸습니다. `frontend-design`을 켜 두면 기존 컴포넌트와 데이터 표기를 보존한 채 시각 계층만 정돈하도록 유도할 수 있으며 작업 후에는 모바일 뷰포트 실측을 반드시 병행해야 합니다.

### 수정된 프론트엔드 화면의 헤드리스 시나리오 회귀 검증, 직접 확인

프로젝트에 `webapp-testing`을 배치하면 한 줄 지시만으로도 에이전트가 로컬 서버 기동부터 복합 상태 조작 스크립트 작성 및 실행까지 완수합니다. 이번 검증에서도 검색과 취소가 결합된 숨은 버그를 잡아냈으며 서버 실행 인자는 `cd` 체이닝 없이 단일 명령으로 넘기고 포트를 명시해 두는 구성이 안전합니다.

### 사내 커스텀 스킬 제작 시 skill-creator 기반 정량 A/B 집계, 일부 확인

팀 고유 컨벤션이나 검증 절차를 스킬로 작성한 뒤 동일 과제의 스킬 유무 결과를 `grading.json`으로 채점해 `aggregate_benchmark.py` 및 정적 뷰어로 공유할 수 있습니다. 이때 결과 경로는 반드시 `eval-N/with_skill/run-1/`처럼 `run-*` 회차 폴더를 포함해야 하며 `claude -p`가 필요한 트리거 자동 최적화 루프는 이번 검증에서 제외했습니다.

### 신규 구축과 기존 화면 개선 및 렌더 점검의 도구별 분업, 아이디어

신규 홍보 페이지는 Hallmark 테마와 렌더 린트에 맡기고 기존 업무 화면 개선은 `frontend-design` 지침으로 절제시킨 뒤 최종 동작과 뷰포트 검사는 `webapp-testing`으로 마감하는 역할 분담이 합리적입니다. 데이터 테이블 중심 화면에서는 Impeccable 정적 탐지기의 실익이 적으므로 화면 성격에 맞춰 도구를 골라야 합니다.

## 검토 결론과 선별 설치 방법

anthropics/skills는 완제품 통합 팩이라기보다 스킬 설계 패턴을 보여 주는 공식 레퍼런스 모음입니다. 그중 `frontend-design`은 마크다운 한 장만으로 모델의 과잉 기능 추가와 상투적 카드 UI 회귀를 효과적으로 억제했습니다. 다만 코딩 세션 단독으로는 모바일 가로 밀림 같은 실제 렌더링 결함을 잡아내지 못하므로 실브라우저 검증 스킬인 `webapp-testing`을 짝지어 운용해야 완성도가 확보됩니다.

도입 시에는 전체 플러그인 마켓 설치보다 필요한 개별 스킬만 프로젝트 범위로 복사해 넣는 편이 가볍고 안전하며 실행 스크립트가 동봉된 스킬은 호스트 부작용 여부를 먼저 훑어보기를 권합니다.

```
# 프로젝트 범위로 두 스킬만 (텔레메트리 끄고)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add anthropics/skills --agent claude-code \
    --skill frontend-design --skill webapp-testing -y
# Claude Code 플러그인 (이번에는 실행하지 않았어요)
/plugin marketplace add anthropics/skills
/plugin install example-skills@anthropic-agent-skills
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS Darwin 25.6, Apple M5 Pro, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, 헤드리스 Chromium 기반 Playwright 1.63.0, 작업 폴더 로컬 corepack pnpm 12.26.0. 대상 앱: React 19.3.1, Vite 8.3.8. 독립 하위 세션 3개 모두 Claude Opus 5.5 구동 |
| 설치 및 초기 실행 시간 | skills CLI 프로젝트 범위 설치 2.2초, with\_server.py 단독 검증 2.3초, init-artifact.sh 초기화 40초, bundle-artifact.sh 최종 번들링 2초 |
| 라이선스 및 스타 | 개별 LICENSE.txt 기준 Apache 2.0 18개, 미포함 2개(doc-coauthoring, template), 루트 LICENSE 없음. 스타 204,032개, 포크 23,886개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/anthropic-skills` (17MB, depth 1, 6e83444) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/anthropic-skills`, 총 1.3GB이며 가짜 HOME 871MB 내 pnpm 스토어 592MB, web-artifacts-builder 프로젝트 306MB, 예제 앱 4벌 각 42MB 포함 |
| 폴더 밖에 남은 것 | 공용 캐시인 `~/.npm/_cacache`, `~/.cache/uv`, 기존 `~/Library/Caches/ms-playwright` 외 없음. skills CLI, pnpm, corepack, Impeccable 데이터는 모두 가짜 HOME 내부에만 기록되었으며 테스트 종료 후 5261~5269 포트 반환 확인 완료 |
| 하위 세션 실행 기록 | frontend-design 세션 175.8초, 도구 11회, 66,827토큰이며 재설치 22.4초 및 5회 포함. 무스킬 세션 287.7초, 도구 13회, 77,096토큰이며 재설치 17.3초 및 4회 포함. webapp-testing 세션 137.7초, 도구 19회, 69,110토큰이며 재설치 33.7초 및 8회 포함 |

```
W=~/Desktop/Dev/OSS/work/anthropic-skills; R=~/Desktop/Dev/OSS/repos/anthropic-skills
git clone --depth 1 https://github.com/anthropics/skills $R
gh api repos/anthropics/skills                                   # 스타, 라이선스(null)
gh api 'repos/anthropics/skills/commits?path=skills/docx/LICENSE.txt'   # 2026-11-06 Apache 2.0 전환
md5 -r $R/skills/*/LICENSE.txt                                   # 라이선스 본문 세 가지
cp -R work/_skills-bench/base $W/app-{base,fd,plain,wt}
env -i … npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill frontend-design -y   # app-fd
env -i … npx -y skills@1.9.1 add anthropics/skills --agent claude-code --skill webapp-testing -y    # app-wt
# app-wt에 버그 심기(행 번호로 취소), 하위 세션 3개 동시 실행
python3 -I work/_skills-bench/diffstat.py $W/app-fd HEAD~1 HEAD   # app-plain도
npx vite build                                                   # 세 벌 번들 크기
npx vite --port 5261|5262|5263 --strictPort --host 127.0.0.1     # base, fd, plain. 끝나고 kill, lsof 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/ab_check.py http://127.0.0.1:526x/ <label> shots
uv run … python -I scripts/abspos.py | fixcheck.py              # 390px 가로 밀림 원인과 한 줄 수정 확인
scripts/imp.sh detect http://127.0.0.1:526x/ [--viewport 390x844]   # Impeccable 4.12.1, 가짜 HOME
python3 -I $R/skills/webapp-testing/scripts/with_server.py --server "npm run dev -- --port 5264 --strictPort" --port 5264 -- …
python3 -I …/with_server.py --server "cd app-base && npm run dev -- --port 5264 --strictPort" --port 5264 -- python3 -c …
cd $R/skills/skill-creator && uv run --with pyyaml==6.0.3 python -m scripts.quick_validate|package_skill …
python3 -I -c "… runpy.run_module('scripts.aggregate_benchmark') …"   # literal / run-1 두 가지 폴더 구조
python3 -I eval-viewer/generate_review.py … --static review.html
env -i PATH=$W/wab/bin:$PATH HOME=$W/home COREPACK_HOME=… bash $R/skills/web-artifacts-builder/scripts/init-artifact.sh order-artifact
bash …/bundle-artifact.sh                                        # 실패 2번(IGNORED_BUILDS, favicon) 뒤 성공
```
