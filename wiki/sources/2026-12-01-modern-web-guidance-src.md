---
name: 2026-12-01-modern-web-guidance-src
description: "원문 글: Chrome 팀의 에이전트용 웹 가이드. Modern Web Guidance는 표준 웹 플랫폼 가이드 213편과 전용 CLI로 구성됩니다. 코딩 에이전트가 HTML, CSS, JS를 작성하기 전에 최신 가이드를 조회하고 기존 코드에서 구형 패턴을 검출하도록 설계되었습니다."
metadata:
  type: "article"
  title: "Chrome 팀의 에이전트용 웹 가이드"
  date: "2026-12-01"
  repo: "GoogleChrome/modern-web-guidance-src"
  tags: ["AI×FE", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 20
  byline: "github.com/GoogleChrome/modern-web-guidance-src 읽는 데 20분 npm 1.0.3, 소스 48ba143"
  human_page: "../../site/2026-12-01-modern-web-guidance-src.html"
---

# Chrome 팀의 에이전트용 웹 가이드

Modern Web Guidance는 표준 웹 플랫폼 가이드 213편과 전용 CLI로 구성됩니다. 코딩 에이전트가 HTML, CSS, JS를 작성하기 전에 최신 가이드를 조회하고 기존 코드에서 구형 패턴을 검출하도록 설계되었습니다.

## 요약

Google Chrome 팀이 공개한 최신 웹 플랫폼 가이드 213편과 로컬 검색 및 스캔 CLI입니다. 외부 API 키 없이 0.4초 만에 영문 가이드를 조회하고 `legacy-scan`으로 구형 코드의 브라우저 네이티브 기능 대체 지점과 한글 IME 엔터 버그를 찾아냅니다.

**판정: ESLint와 병행하는 보조 스캐너 및 에이전트 레퍼런스로 권장** 화면 현대화 전 네이티브 전환 후보를 추리거나 에이전트가 짠 React 컴포넌트를 검수할 때 유용합니다. 정적 규칙 범위가 전체 가이드의 약 20%이고 JSP 마크업과 한국어 검색을 지원하지 않으므로 기존 린터의 대체재가 아닌 보완재로 써야 합니다.

### 코딩 에이전트의 가이드 조회 및 코드 교정 흐름

1. **로컬 영문 검색**: `search` 명령이 내장 벡터와 BM25 점수를 합쳐 약 0.4초 만에 후보 ID 10개를 반환합니다.
2. **가이드 전문 조회**: `retrieve`로 권장 및 금지 코드, 브라우저 지원 현황, 폴백 전략을 읽어 들입니다.
3. **구형 패턴 스캔**: `legacy-scan`이 52개 정적 규칙으로 브라우저 기본 기능 대체 후보 지점을 찾습니다.
4. **오탐 판별 및 수정**: `--json` 출력의 `keepWhen`과 `dropWhen` 기준으로 오탐을 거른 뒤 코드를 고칩니다.

### 레거시 교체 목록 추출과 신규 에이전트 코드 검수 효용을 시험했습니다

코딩 에이전트가 불필요한 커스텀 구현 대신 최신 브라우저 내장 기능을 쓰도록 유도하는 Chrome 팀의 공식 가이드 겸 CLI입니다.

특히 기존 코드에서 네이티브 전환 지점을 짚어 주는 `legacy-scan`의 실무 적용 범위를 확인하기 위해 세 가지 성격의 샘플 코드를 직접 작성해 검증했습니다.

1. **2015년식 주문관리 화면**: jQuery, XHR, 구형 CSS와 커스텀 모달을 집약한 HTML, JS, CSS 샘플입니다.
2. **최신 문법 React 컴포넌트**: 가이드 없이 에이전트가 흔히 작성하는 채팅 입력 컴포넌트를 재현했습니다.
3. **동일 마크업 JSP 사본**: 레거시 서버 템플릿 확장자(`.jsp`)의 스캔 인식 여부를 확인했습니다.

### 사전 계산된 임베딩 벡터를 내장해 API 키나 통신 없이 로컬에서 검색됩니다

213편의 마크다운 가이드를 2,125개 조각으로 나눠 사전 계산한 벡터와 영문 어휘 표를 패키지 안에 포함해 오프라인에서도 약 30µs 만에 질의 벡터화가 끝납니다.

실제 사용자 배포본인 npm 패키지 `modern-web-guidance` 1.0.3은 외부 런타임 의존성과 설치 스크립트가 모두 0개여서 `npx`만으로 즉시 구동됩니다.

*[그림] retrieve dialog로 조회한 가이드 상단을 HTML로 렌더링한 모습이며 에이전트는 마크다운 원문을 그대로 읽습니다.*

### 영문 기술 검색은 정확하지만 한국어 질의에는 빈 배열이 반환됩니다

대부분의 영문 프런트엔드 주제 검색에서 0.4초 내외로 정확한 상위 후보가 반환되었고 날짜 처리 질의에서는 Temporal API 문서가 최상위에 노출되었습니다.

반면 어휘 테이블이 영어 전용이라 한국어 질의는 빈 배열을 돌려주며, 웹과 무관한 영문 단어에도 무조건 10개를 채워 반환하므로 반드시 `description` 요약문을 읽고 걸러야 합니다.

**정확히 매칭된 검색**

- 짧은 영문 키워드 입력 시 주제와 일치하는 후보 반환
- 날짜 및 타임존 질의에 최신 Temporal API 가이드 2편 우선 노출

**한계가 드러난 검색**

- 한국어 질의 입력 시 빈 배열 반환
- 단독 문서가 없는 `lazy load images`는 미디어 가이드가 1위로 노출
- 웹과 무관한 영문 단어에도 10개 항목을 그대로 반환

### 지원 브라우저 연도를 지정하면 불필요한 폴백 코드를 빼라고 안내합니다

각 가이드 말미의 Fallback strategies 절은 Safari 미지원 기능(`closedby` 등)의 조건부 대체 코드를 구체적으로 제시합니다.

도움말에는 숨겨진 `set-baseline 2023` 명령으로 프로젝트 기준 연도를 설정한 뒤 재조회하자 2023년 말까지 표준화된 기능의 폴백 코드는 생략하라는 지시문이 문서 상단에 자동 부착되었습니다.

*[그림] dialog 가이드 하단의 Fallback strategies 절이며 브라우저별 지원 현황과 대체 코드가 나란히 제시됩니다.*

### 2015년식 샘플에서 네이티브 전환 후보 27건을 찾았으나 일반 구형 문법은 건너뜁니다

파일 5개 스캔이 0.6초에 완료되며 각 항목마다 오탐 판별용 Keep/Drop 기준과 즉시 실행할 `retrieve` 명령어를 출력했습니다.

브라우저 내장 기능으로 대체 가능한 패턴은 잘 잡아낸 반면 XHR이나 `var`, div 모달 같은 일반 구형 코드는 규칙 자체가 없어 통과시켰습니다.

*[그림] 로컬 5430 포트에 띄운 구형 주문관리 샘플이며 input:invalid 규칙 탓에 초기부터 입력란이 붉게 표시됩니다.*

- 검출 성공: `<dialog>` 수동 외부 클릭 닫기, `input:invalid` 즉시 에러, `autocomplete` 누락 3건, 비표준 스크롤바, 다크 모드 토글
- 부분 검출: 무결성 해시가 빠진 외부 CDN 태그 3개 중 1건만 보고됨
- 미검출: div 커스텀 모달과 Esc 핸들러, `XMLHttpRequest`, `var`, jQuery 자체, float 레이아웃

### React 샘플에서 한글 IME 엔터 버그를 잡았고 JSP 파일은 읽지 못했습니다

최신 문법으로 짠 React 채팅 컴포넌트에서는 `e.key === 'Enter'` 처리 시 `isComposing` 확인을 누락해 한국어 조합 입력이 깨지는 실무 빈발 버그 등 9건을 정확히 짚어냈습니다.

반면 27건이 검출됐던 HTML 파일을 `.jsp` 확장자로 복사해 스캔하자 지원 형식 미포함으로 인해 0건이 반환되었습니다.

- 27 건: 2015년식 샘플 파일 5개 검출 수, 0.6초 소요, 1회
- 9 건: 최신 문법 React 채팅 샘플 검출 수, 1회
- 0 건: 동일 마크업을 `.jsp` 확장자로 복사했을 때의 검출 수, 1회
- 38 / 213 편: 전체 가이드 중 정적 스캔 규칙이 연결된 문서 비중, 약 20%

### 이관 전후 보조 점검기로 적합하며 CI 차단에는 별도 래퍼가 필요합니다

일반 코드 품질은 ESLint와 stylelint에 맡기고 네이티브 전환 지점과 한글 입력 버그를 추가로 잡는 역할 분담이 합리적입니다.

프로젝트 로컬 스킬 설치 시 Claude Code 내부에서는 비대화형으로 즉시 복사됨을 확인했으며, 스캔 검출 시에도 종료 코드가 항상 0이므로 CI 게이트 연동 시에는 JSON 출력 파싱이 필요합니다.

1. **화면 이관 착수 전**: 기존 HTML, JS, CSS에 `legacy-scan --json`을 돌려 네이티브 전환 목록을 뽑습니다, 직접 확인.
2. **신규 코드 PR 전**: 에이전트가 작성한 React 컴포넌트의 IME 입력 버그와 구형 습관을 점검합니다, 직접 확인.
3. **CI 파이프라인 연동**: 항상 0인 종료 코드 대신 JSON의 `totalFindings` 수치를 검사하는 스크립트를 둡니다, 아이디어.

### 검증 결과

**된 것**

- 영문 키워드 검색 시 약 0.4초 만에 주제에 부합하는 가이드 후보 반환
- 스캔 항목마다 오탐 필터링용 Keep/Drop 기준과 후속 `retrieve` 명령 제공
- 한국어 입력 시 중복 전송을 유발하는 `isComposing` 누락 버그 정적 포착
- `set-baseline 2023` 설정 시 불필요한 구형 폴백 코드 생략 지시문 자동 추가

**안 된 것과 아쉬운 점**

- 어휘 테이블이 영어 전용이라 한국어 검색 질의에는 빈 배열 반환
- XHR, `var`, jQuery, div 커스텀 모달 등 일반 구형 코드는 규칙 부재로 미검출
- JSP, ERB 등 서버 사이드 템플릿 확장자는 스캔 대상에서 제외되어 0건 처리됨
- 위반 항목이 검출되어도 종료 코드가 0이어서 단독 CI 차단 게이트로 사용 불가

### 적합한 상황

**적합한 경우**

- 레거시 웹 화면 이관 전 브라우저 네이티브 기능으로 대체할 목록을 뽑을 때
- 코딩 에이전트가 생성한 React 및 프런트엔드 코드를 PR 전에 검수할 때
- 최신 웹 API의 브라우저 지원 현황과 표준 폴백 코드를 빠르게 조회할 때

**맞지 않는 경우**

- 분리되지 않은 JSP 서버 템플릿 마크업을 직접 스캔해야 할 때
- 한국어 자연어 질의로 가이드를 검색하려 할 때
- ESLint나 stylelint를 대체할 범용 문법 린터를 찾는 경우

### 활용 시나리오

- **레거시 화면을 옮기기 전에 네이티브 전환 후보를 추릴 때** [직접 확인]: `legacy-scan --json`으로 구형 샘플에서 27건을 파일 및 행 단위로 추출했습니다. 단 JSP 마크업은 읽지 않으므로 분리된 JS와 CSS만 검사됩니다.
- **에이전트가 작성한 신규 컴포넌트를 커밋 전에 점검할 때** [직접 확인]: React 샘플에서 한글 IME Enter 버그와 즉시 에러 표시 문제를 잡아냈습니다. CI 차단에 쓰려면 JSON 건수를 확인하는 래퍼가 필요합니다.
- **에이전트에 스킬로 등록해 코드 작성 전 조회를 유도할 때** [아이디어]: 프로젝트 로컬 스킬 설치 구조까지는 확인했으며 실제 에이전트 세션의 코드 생성 통과율 향상 폭은 직접 측정하지 않았습니다.
- **개발자가 최신 웹 API 지원 현황과 폴백을 직접 찾아볼 때** [직접 확인]: `retrieve` 명령으로 브라우저 호환성과 대체 코드를 한눈에 볼 수 있고 `set-baseline`으로 팀 최소 지원 기준도 반영할 수 있습니다.

### 설치 전 확인 사항

- [중간] 검색어와 가이드 ID, 에이전트명을 Google로 보내는 통계 수집이 기본 켜져 있으며 npm 1.0.3에서는 오직 `DISABLE_TELEMETRY=1` 변수로만 꺼집니다.
- [낮음] `install` 명령은 GitHub에서 배포 저장소를 받아 `./.claude/skills`에 기록하며 Claude Code 세션 안에서는 확인 질문 없이 즉시 설치됩니다.
- [낮음] 9.5KB를 초과하는 가이드를 파이프로 연결해 조회하면 시스템 `$TMPDIR` 아래에 본문 임시 파일을 생성합니다.

### 시작 명령

먼저 텔레메트리 차단 변수를 선언한 뒤 영문 키워드 검색과 로컬 코드 스캔을 순서대로 확인합니다.

```
export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest search "modal dialog popover"
npx -y modern-web-guidance@latest retrieve dialog
npx -y modern-web-guidance@latest legacy-scan .
```

## 세 줄 요약

- Google Chrome 팀이 배포하는 웹 플랫폼 가이드 213편과 무의존성 CLI입니다. 에이전트가 영어 키워드로 관련 가이드를 검색해 읽고 `legacy-scan` 명령으로 기존 코드의 네이티브 대체 대상을 찾으며 외부 API 키 없이 로컬에서 1초 이내로 실행됩니다.
- 영어 검색 정확도는 높았으나 한국어 질의에는 빈 배열이 반환되었습니다. 2015년 방식의 샘플 화면에서 27건을 검출한 반면 XHR, `var`, jQuery 자체, div 커스텀 모달은 규칙 부재로 통과시켰고 JSP 파일은 지원 대상에서 빠져 0건으로 처리되었습니다. 최신 문법의 React 샘플에서는 한글 조합 입력 중 오동작을 일으키는 `isComposing` 누락을 정확히 잡아냈습니다.
- 코딩 에이전트로 UI를 구현하거나 레거시 화면을 현대화하는 프런트엔드 개발자에게 유용한 보조 도구입니다. 단 Google로의 사용 통계 전송이 기본 활성화되어 있고 현재 배포판에서는 `DISABLE_TELEMETRY=1` 환경변수로만 차단된다는 점을 먼저 숙지해야 합니다.

Google Chrome 팀이 공개한 `modern-web-guidance-src` 저장소는 코딩 에이전트에 최신 표준 웹 플랫폼 활용법을 주입하기 위한 가이드 모음과 검색 CLI를 담고 있습니다. 모달이나 폼 검증 UI를 작성하기 전에 관련 지침부터 조회해 불필요한 커스텀 구현 대신 브라우저 내장 기능을 쓰도록 유도하는 목적입니다.

실무 관점에서 특히 확인하고 싶었던 기능은 `legacy-scan` 하위 명령입니다. 기존 코드베이스를 정적 스캔해 브라우저 기본 기능으로 대체 가능한 지점을 추려 주므로, 레거시 화면 현대화 초기 단계의 교체 목록 도출과 에이전트가 작성한 신규 코드의 품질 검수 양쪽에 활용할 수 있는지 검증했습니다.

이를 위해 2015년 무렵의 구형 패턴을 집약한 주문관리 화면과 최신 문법 기반 React 컴포넌트, 그리고 동일 마크업의 JSP 사본 세 가지를 준비해 스캔 범위를 대조했습니다.

## 사전 계산된 로컬 하이브리드 검색과 52개 정적 스캔 규칙 구조

개별 브라우저 기능의 권장 및 금지 패턴을 정리한 마크다운 가이드 묶음과 온디맨드 조회 CLI로 작동합니다. 에이전트는 `search "짧은 영어 질의"`로 상위 후보 ID 10개를 받은 뒤 적합한 항목을 골라 `retrieve <id>`로 전문을 읽으며, 각 문서에는 DO/DON'T 규칙과 예제 코드, Baseline 브라우저 지원 현황, 미지원 환경용 폴백 코드가 수록되어 있습니다.

검색 과정은 외부 네트워크 통신 없이 로컬에서 완결됩니다. 전체 가이드를 제목과 분야, feature ID를 붙인 2,125개 청크로 분할해 Gemini 임베딩 벡터를 패키지에 사전 내장해 두었으며, 사용자 질의는 2만 9천 단어 규모의 어휘 벡터 테이블로 약 30µs 만에 로컬 벡터화한 뒤 BM25 키워드 점수와 RRF 방식으로 결합해 상위 10건을 반환합니다. 코어 구현은 `src/rag/`에 위치하며 어휘 테이블이 영문 전용이라는 제약이 있습니다.

`legacy-scan`은 전체 가이드 중 38편에 연결된 52개 정적 규칙으로 코드 내 구형 패턴을 탐색하고 각 검출 지점마다 참조할 가이드 ID와 유지 및 교체 판단 기준을 함께 제시합니다. 분석한 `-src` 저장소는 원본 문서와 벤치마크 하네스용이며 실제 사용자 배포본은 별도의 `GoogleChrome/modern-web-guidance` 저장소와 npm 패키지 `modern-web-guidance` 1.0.3으로 제공됩니다.

*[그림] retrieve dialog 명령으로 출력된 dialog 가이드 상단을 marked로 렌더링한 화면입니다. 실제 에이전트는 마크다운 원문 텍스트를 그대로 읽습니다.*

## 영문 및 국문 검색 품질과 3종 샘플 코드 스캔 검증

Apple M5 Pro, Node 22.23.3 환경에서 전역 설치 없이 `npx`로 패키지(17MB)를 받아 검증했습니다. 모든 실행에는 외부 기록 전송을 차단하는 `DISABLE_TELEMETRY=1` 환경변수를 고정 적용했으며 검증용 샘플 프로젝트 역시 작업 폴더 내부에 격리 생성했습니다.

원본 `-src` 저장소의 전체 빌드는 생략했습니다. 내부 평가 파이프라인 의존성인 `@anthropic-ai/claude-code`, `@openai/codex`, `onnxruntime` 등에 `postinstall` 스크립트가 포함되어 있어 `pnpm install`을 실행하지 않았으며, 실제 배포되는 npm 패키지는 런타임 의존성과 설치 스크립트가 모두 0개여서 안전하게 전 기능을 검증했습니다. 외부 API 키가 필요한 가이드 작성 및 임베딩 재생성 도구인 `gd dev`는 범위에서 제외했습니다.

### 원본 저장소의 가이드 디렉터리 구조와 빌드 타임 매크로 치환

원본 문서는 `guides/<분야>/<slug>/` 경로마다 한 편씩 배치됩니다. 실제 에이전트에 배포되는 파일은 `guide.md` 하나뿐이며, 동봉된 정답 구현인 `demo.html`, 채점 기준인 `expectations.md`, 평가 과제인 `targets/`는 저장소 내부 벤치마크 전용입니다. 소스 트리에는 초안 8편을 포함해 총 255개의 `guide.md`가 있고 npm 1.0.3 패키지에는 213편이 수록되어 있습니다. 분야별 비중은 ui-behaviors 45개, performance 32개, ui-components 28개, forms 27개, visual-design 27개, css 20개, security 17개 순입니다.

각 문서 상단 프런트매터에는 제목과 요약문, 연관 web-features 식별자, 참조 가이드 목록이 정의되며 검색 결과에 노출되는 `description` 필드가 바로 이 요약문입니다.

```
---
name: dialog
description: Build a modal or non-modal dialog component that is accessible, manages focus appropriately, and can be dismissed the way users expect on each platform.
web-feature-ids:
  - dialog
  - dialog-closedby
  - invoker-commands
  - popover
  - overscroll-behavior
guides:
  - declarative-dialog-popover-control
  - prevent-page-scroll-under-modal-dialog
  - animate-to-from-top-layer
  - drag
  - persistent-top-layer-ui
---
```

본문 내부에는 빌드 시점에 실제 데이터로 치환되는 두 종류의 매크로가 쓰입니다. 전체 322곳에 사용된 `{{ BASELINE_STATUS("…") }}`는 Chrome 134 및 Firefox 141 지원, Safari 미지원 같은 최신 지원 문구로 변환되고, 227곳에 사용된 `{{ GUIDE_REF("…") }}`는 연쇄 실행 가능한 `retrieve` 명령어로 치환됩니다. web-features 및 MDN 호환성 데이터를 빌드에 결합해 수동 문서 갱신 누락을 막는 구조입니다.

### 프런트엔드 주요 주제별 로컬 검색 정확도 확인

제공되는 CLI 인터페이스는 간결하며 `--help` 실행 시 출력되는 하위 명령은 다음과 같습니다.

```
npx -y modern-web-guidance@latest --help
```

*실행 결과*

```
Usage: modern-web-guidance <command> [args]

Commands:
  search <query>            Search use cases by English query
  list                      List all available use cases
  retrieve <ids>            Retrieve use case(s) by ID(s), comma-separated
  legacy-scan [path] [options]  Analyze codebase for legacy web platform patterns
  set-allow-origin-trials   Opt in to experimental Origin Trial guidance
  set-allow-volatile-features Opt in to volatile feature guidance
  install [options]         Install the modern-web-guidance skill
  uninstall                 Uninstall the modern-web-guidance skill
  update                    Update skills
…
```

실무 빈발 주제로 검색을 실행한 결과 건당 약 0.4초 만에 10개 후보가 담긴 `{id, description}` JSON 배열이 반환되었고 `list` 명령으로 전체 213편 목록을 확인했습니다.

```
npx -y modern-web-guidance@latest search "modal dialog popover"
```

*실행 결과*

```
[{"id":"declarative-dialog-popover-control","description":"Toggle the visibility of a dialog or popover from a button without writing JavaScript."},
{"id":"html","description":"Action-oriented guidelines for modern HTML architecture, semantics, native interactive APIs (Dialog, Popover, Details), …"},
{"id":"dialog","description":"Build a modal or non-modal dialog component that is accessible, manages focus appropriately, and can be dismissed the way users expect on each platform."},
{"id":"persistent-top-layer-ui","description":"Keep a modal dialog, fullscreen element, or native popover visibly open …"},
…
{"id":"light-dismiss-a-dialog","description":"Create a modal dialog that can be closed via light dismiss (i.e. clicking or tapping outside of the dialog)"},
{"id":"content-first-noise-reduction","description":"Maximize content and reduce noise by removing blocking popups, …"}]
```

에이전트는 반환된 `description` 요약문을 읽고 실제 열람할 문서를 선택합니다. 대부분의 영문 기술 질의에서 상위 후보가 정확히 일치했으며 특히 날짜 및 타임존 처리 질의에서 최신 표준인 Temporal API 가이드 두 편이 최상위에 배치된 점이 인상적이었습니다.

| 입력 질의 | 반환된 상위 결과 |
| --- | --- |
| page view transitions | cross-document-transitions, same-document-transitions, consistent-cross-document-transitions |
| container queries responsive card | card, css-layout, responsive-design, size-aware-styling |
| form validation error messages | forms, validate-input-after-interaction, accessible-error-announcement |
| format dates timezone | Temporal API를 다루는 calculate-event-differentials 및 coordinate-global-events |

### 단일 가이드 부재 주제와 한국어 및 무관 질의의 한계

`lazy load images`로 검색했을 때는 1위에 비디오 및 오디오 가이드가 올랐습니다. 이미지 지연 로딩 단독 문서가 없고 실제 `loading="lazy"` 설명이 2위 `performance`와 3위 `optimize-image-priority` 본문 일부에 포함되어 있기 때문이며 질의를 `defer offscreen images loading`으로 바꿔도 1위는 동일했습니다.

```
npx -y modern-web-guidance@latest search "lazy load images"
```

*실행 결과*

```
[{"id":"lazy-load-video-and-audio","description":"Defer downloading offscreen video and audio assets, including video poster images …"},
{"id":"performance","description":"Actionable guidelines for optimizing modern web applications. …"},
{"id":"optimize-image-priority","description":"Optimize the loading priority of Largest Contentful Paint (LCP) candidate images and deprioritize non-critical images …"},
…
```

한국어 문장으로 검색하면 안내 메시지 한 줄과 함께 빈 배열이 반환됩니다.

```
npx -y modern-web-guidance@latest search "모달 다이얼로그 만들기"
```

*실행 결과*

```
[]
Note: Search queries must be in English (e.g., search "light dismiss dialog").
```

반대로 웹 개발과 전혀 무관한 영문 단어를 입력해도 강제로 10개 후보를 채워 반환합니다.

```
npx -y modern-web-guidance@latest search "best pizza in new york"
```

*실행 결과*

```
[{"id":"accessibility","description":"Actionable coding guidelines for building accessible web applications, …"},
{"id":"autofill-sign-up-form","description":"Build a sign-up form with correct autocomplete values and autofill support."},
{"id":"html","description":"Action-oriented guidelines for modern HTML architecture, …"},
…
```

따라서 반환된 목록을 무조건 신뢰하지 않고 `description` 문구를 대조해 관련성을 거르는 단계가 필수이며 내장 스킬 지침서에도 이 절차가 명시되어 있습니다.

### 가이드 전문 조회와 대용량 파이프 출력 시의 임시 파일 우회

`retrieve dialog`를 실행하면 13KB, 241줄 분량의 마크다운 전문이 출력됩니다. 커스텀 모달 대신 네이티브 `<dialog>`와 `command="show-modal"`을 쓰고 수동 `role="dialog"` 부여나 포커스 트랩, Esc 키 핸들러 작성을 피하라는 명확한 지침과 함께 연관 주제를 조회할 후속 `retrieve` 명령어가 본문에 삽입되어 있습니다.

```
npx -y modern-web-guidance@latest retrieve dialog > logs/21-retrieve-dialog.md
```

독특한 보호 동작도 확인되었습니다. 출력 분량이 9.5KB를 넘을 때 터미널 직접 출력이 아닌 파이프(`| tee` 등)로 연결되면 에이전트 호스트의 출력 절단을 막기 위해 본문 전체를 시스템 임시 파일에 기록하고 경로 안내 두 줄만 표준 출력으로 내보냅니다. 확인 직후 생성된 임시 파일은 수동 삭제했습니다.

```
npx -y modern-web-guidance@latest retrieve dialog | tee logs/22-retrieve-pipe.txt
```

*실행 결과*

```
Output (13.0 KB, 241 lines) saved to /var/folders/…/T/mwg-guide-92859-1796109163466.md to prevent CLI stdout truncation.
Read /var/folders/…/T/mwg-guide-92859-1796109163466.md in full using your file-reading tool (241 lines total)—do not use cat or head.
```

### 프로젝트 지원 브라우저 기준선(Baseline) 설정에 따른 가이드 동적 변화

문서 하단의 Fallback strategies 절에는 기능별 브라우저 지원 현황과 미지원 환경용 폴백 코드가 나란히 수록되어 있습니다. 예를 들어 `<dialog closedby>` 속성은 Safari 미지원 상태이므로 외부 클릭 닫기 스크립트를 기능 감지 조건문 내부에만 작성하라고 안내합니다.

*[그림] 동일 가이드 하단의 Fallback strategies 렌더링 화면입니다. 브라우저별 지원 버전과 조건부 대체 코드가 함께 제시됩니다.*

이어 예제 폴더에서 `--help` 도움말에는 숨겨진 코드 내장 명령인 `set-baseline`으로 프로젝트 기준을 Baseline 2023으로 고정했습니다.

```
cd agent-project
npx -y modern-web-guidance@latest set-baseline 2023
```

*실행 결과*

```
Set Baseline target to "2023" in …/agent-project/.mwgrc.
```

설정 직후 동일한 가이드를 다시 조회하자 문서 최상단에 2023년 말까지 Baseline에 포함된 기능들은 불필요한 폴백 코드를 작성하지 말라는 지시문이 자동 추가되었습니다. 팀의 최소 지원 브라우저 연도를 한 번 기록해 두면 에이전트의 과잉 방어 코드 작성을 억제할 수 있습니다.

```
npx -y modern-web-guidance@latest retrieve dialog
```

*실행 결과*

```
--- Guide for dialog ---
> [!IMPORTANT]
> **Project Baseline Target (`.mwgrc`):** `Baseline 2023`. Features with a "Baseline since" date of `2023-12-31` or earlier satisfy this project's browser support target — **omit** compatibility fallbacks, `@supports not (...)` blocks, and polyfills for them.

# Dialog
…
```

### 검출력 대조를 위한 2015년 방식 주문관리 샘플 화면 제작

`legacy-scan`의 실제 탐지 범위를 정밀 측정하기 위해 작업 폴더 내부에 2015년식 구형 패턴들을 의도적으로 집약한 주문관리 화면 `legacy-order-admin`을 구성했습니다.

- head 영역 동기 `<script>` 태그, CDN 로드 방식의 jQuery 1.12와 moment.js 및 Bootstrap 3, `data-spy="scroll"` 속성
- `.html()`, `.fadeIn()`, `$.grep` 등 jQuery DOM 조작, `var` 선언, `XMLHttpRequest` 래퍼, 수동 쿼리스트링 파서, `JSON.parse(JSON.stringify())` 깊은 복사, `document.createEvent` 호출
- float 및 clearfix 배치, `-webkit-` 및 `-moz-` 벤더 프리픽스, `::-webkit-scrollbar` 스타일, `max-height` 기반 아코디언, 초기부터 붉게 표시되는 `input:invalid` 선택자
- Esc 핸들러와 `body{overflow:hidden}`을 조합한 div 커스텀 모달, 외부 클릭 닫기를 수동 구현한 과도기적 `<dialog>` 요소
- `role="progressbar"` 부여 div, `role="switch"` 체크박스, localStorage 다크 모드 토글, `scrollHeight` 계산식 자동 높이 textarea, package.json 내 aos와 autosize 및 tippy.js 의존성

*[그림] 로컬 5430번 포트로 띄워 캡처한 샘플 화면입니다. 페이지 진입 직후부터 입력란 테두리가 붉게 강조되는 현상은 input:invalid 규칙 때문입니다.*

### 구형 샘플 스캔 실행: 0.6초 만에 27건 검출과 판단 기준 제시

샘플 파일 5개를 대상으로 스캔을 실행하자 0.6초 만에 19개 가이드와 연결된 교체 후보 27건이 출력되었습니다.

```
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin
```

*실행 결과*

```
Modern Web Guidance legacy-scan — legacy-order-admin
Found 27 modernization opportunities across 19 guides (scanned 38 guides with deterministic rules; ~20% of the guidance corpus):
Note: Static analysis results are provisional — verify against the Keep/Drop criteria below.

* animate-to-intrinsic-sizes (1 finding)
  CSS transition on max-height simulates intrinsic size animation; modernize with interpolate-size: allow-keywords or calc-size().
  Keep when: The CSS rule animates or transitions max-height (or transitions all alongside a max-height declaration) to si…
  Drop when: The container is a scrollable panel with overflow: scroll or overflow: auto where max-height defines a legiti…
  - css/style.css:50
    .faq-a { max-height: 0; overflow: hidden; transition: max-height .3s ease; }

* autofill-address-form (2 findings)
  Postal address form fields (<input> or <textarea>) inside a <form> should specify standard autocomplete attributes (e.g. street-address, postal-code).
  …
  - index.html:54
    <input type="text" name="zipcode" placeholder="우편번호" required />
  - index.html:55
    <input type="text" name="address1" placeholder="주소" required />
…
* validate-input-after-interaction (1 finding)
  …
  - css/style.css:36
    input:invalid { border: 1px solid #d33; background: #fff4f4; }

Retrieve a guide: npx modern-web-guidance retrieve <guide-id>
```

모든 검출 항목에는 유지 조건(Keep when)과 교체 조건(Drop when)이 함께 표시됩니다. 에이전트 연동용 `--json` 출력에는 정확한 파일 경로와 줄 번호, `keepWhen` 및 `dropWhen` 텍스트, 즉시 실행할 `retrieve` 명령어가 담겨 있어 정적 규칙의 문맥 오탐을 에이전트가 스스로 걸러 내도록 유도합니다. 검출 건수가 있어도 프로세스 종료 코드는 항상 0입니다.

```
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json --guide dialog
```

*실행 결과*

```
{
  "targetDir": "legacy-order-admin",
  "totalFindings": 1,
  "guides": [
    {
      "guideId": "dialog",
      "retrieveCommand": "npx modern-web-guidance retrieve dialog",
      "count": 1,
      "rules": [
        {
          "ruleId": "dialog",
          "summary": "Manual backdrop click listeners dismissing <dialog> should be modernized with declarative <dialog closedby=\"any\">.",
          "verifierRubric": {
            "keepWhen": [
              …
            ],
            "dropWhen": [
              "The listener is guarded by \"closedBy\" in HTMLDialogElement.prototype for progressive enhancement.",
              "The click handler is attached to a dedicated close button (.btn-close, [data-dismiss]) rather than the dialog backdrop.",
              …
            ]
          },
          "count": 1,
          "findings": [
            {
              "file": "js/app.js",
              "line": 56,
              "message": "Manual backdrop click listener dismisses dialog; modernize with declarative <dialog closedby=\"any\">.",
              "lineContent": "dialog.addEventListener('click', function (e) {"
            }
          ]
…
  "scannedFileCount": 3
}
```

예컨대 과도기적 `<dialog>` 요소에서 수동 작성한 백드롭 클릭 리스너를 정확히 짚어내 앞서 본 dialog 가이드의 `closedby` 절과 이어지는 선언형 `closedby="any"` 속성으로 전환하라는 가이드를 연결해 주었습니다.

### 주입 패턴 대비 실제 검출 항목과 미검출 사각지대 분류

사전 주입한 구형 패턴들과 스캔 결과를 1대1로 대조한 결과, 브라우저 네이티브 기능으로 직접 대체되는 영역만 선별 포착하고 일반적인 구형 JS 및 CSS 문법은 다루지 않는 경계가 뚜렷했습니다.

**정상 검출된 항목과 연결된 가이드**

- 수동 백드롭 클릭을 구현한 `<dialog>`: dialog 가이드 및 `closedby="any"` 안내
- 즉시 발동되는 `input:invalid` 스타일: validate-input-after-interaction 가이드 및 `:user-invalid` 안내
- 주소 및 비밀번호 필드의 autocomplete 누락 3건: autofill-address-form, autofill-sign-in-form 가이드
- `max-height` 아코디언과 `scrollHeight` 높이 조절 textarea: animate-to-intrinsic-sizes, form-fields-automatically-fit-contents 가이드
- 비표준 `::-webkit-scrollbar` 및 `-webkit-mask-image`: customize-scrollbar-color-and-thickness, complex-shapes, teaser 가이드
- 수동 ARIA 속성인 `role="progressbar"` div와 `role="switch"`: progress, switch 가이드
- 수동 다크 모드 미디어쿼리 및 localStorage 토글: dark-mode, dark-mode-toggle 가이드
- JSON 직렬화 복사, 쿼리스트링 파싱, createEvent, reduce 그룹화, `slice().sort()`, AbortController와 setTimeout 결합 등 JS 구문 6건: js 가이드의 structuredClone, URLSearchParams, Object.groupBy 등 안내
- `moment.duration().humanize()` (calculate-event-differentials: Temporal, Intl.DurationFormat)
- jQuery 포커스 이벤트 내 부모 클래스 토글, `data-spy="scroll"`, aos 패키지 의존성: child-state-based-styling, scrollspy, scroll-entry-exit-effects 가이드

**부분 검출되거나 의도적으로 제외된 항목**

- SRI integrity 해시가 빠진 외부 CDN 태그 3개 중 Bootstrap CSS 단 1건만 검출됨: secure-external-subresources 가이드.
- `moment().format()` 호출과 package.json의 moment 의존성은 미검출: 단순 날짜 포맷팅은 의도적으로 스캔 대상에서 제외했다는 설명이 dropWhen에 기재됨.
- Enter 입력을 판별하는 `keyCode === 13` 구문 미검출: 한글 등 IME 조합 중에는 keyCode가 229로 들어와 오동작하지 않으므로 규칙에서 제외됨.

**규칙 부재 및 매칭 한계로 놓친 항목**

- div 기반 커스텀 모달과 Esc 핸들러, `body{overflow:hidden}` 조합: dialog 가이드 본문에서는 금지 패턴으로 명시하나 정적 스캔 규칙은 구현되어 있지 않음.
- 단순 `showModal()`만 호출하는 클릭 리스너: declarative-dialog-popover-control 규칙이 존재함에도 샘플 코드 패턴에서는 매칭되지 않음.
- `XMLHttpRequest`, `var` 키워드, jQuery 라이브러리 전반, head 내 동기 스크립트: 대응 스캔 규칙 없음.
- float 및 clearfix 레이아웃, `-webkit-border-radius`와 `-moz-box-shadow`, `display:-webkit-box`: 대응 스캔 규칙 없음.

따라서 스캔 출력은 네이티브 전환 후보 목록으로만 활용해야 하며 0건 반환이 코드 품질 무결성을 뜻하지 않으므로 일반 문법 검사는 ESLint 및 stylelint와 병행해야 합니다.

### 최신 문법의 React 컴포넌트 스캔: 한글 IME Enter 버그 포착

신규 작성 코드 검수 효용을 확인하기 위해 `const`, 화살표 함수, `fetch`, React 훅으로 작성하되 에이전트가 흔히 범하는 실수를 섞은 채팅 컴포넌트 `agent-output-sample`을 스캔하자 8개 가이드에 걸친 9건이 검출되었습니다.

```
npx -y modern-web-guidance@latest legacy-scan agent-output-sample
```

*실행 결과*

```
Modern Web Guidance legacy-scan — agent-output-sample
Found 9 modernization opportunities across 8 guides (scanned 38 guides with deterministic rules; ~20% of the guidance corpus):
…
* ime-safe-enter-submit (1 finding)
  Flag keydown event listeners on inputs or textareas intercepting Enter (event.key or event.code "Enter") to submit forms, send messages, or trigger actions without checking event.isComposing or event.keyCode === 229, breaking IME input in CJK languages.
  Keep when: Keydown event listeners on inputs or textareas checking event.key === "Enter" or event.code === "Enter" to tr…
  Drop when: Keyup or keypress event listeners (composition has already ended by keyup); Handlers that check event.isCompo…
  - src/ChatPanel.jsx:34
    if (e.key === 'Enter' && !e.shiftKey) {
…
```

가장 실용적인 수확은 `e.key === 'Enter'` 조건만으로 메시지를 전송하며 `isComposing` 확인을 빠뜨린 핸들러를 정확히 적발해 CJK 조합 입력 깨짐을 경고한 항목입니다. 한국어 입력 중 엔터 시 마지막 음절이 중복 전송되는 빈발 버그를 사전에 차단해 줍니다.

아울러 `::-webkit-scrollbar`와 `:invalid`, dialog 외부 클릭 수동 처리도 함께 잡아냈으나, JSX 표현식(`aria-valuenow={draft.uploadPercent}`)으로 동적 값을 바인딩한 `role="progressbar"` 요소는 정적 매처가 인식하지 못했습니다.

### 서버 템플릿 확장자(.jsp) 미지원 한계 확인

레거시 환경 호환성을 확인하기 위해 앞서 27건이 검출된 `index.html`을 그대로 `WEB-INF/views/order.jsp`로 복사해 스캔하자 검출 건수가 0건으로 나왔습니다.

```
npx -y modern-web-guidance@latest legacy-scan jsp-sample
```

*실행 결과*

```
Modern Web Guidance legacy-scan — jsp-sample
0 findings from 38 qualified guides.
Note: legacy-scan covers legacy patterns for 38 guides (~20% of the guidance corpus). Use 'modern-web-guidance search <topic>' for general UI/platform guidance.
```

현재 스캐너가 읽는 확장자는 .html, .htm, .php와 JS, TS, JSX 계열, CSS, SCSS, Less, Vue, Svelte, Astro 및 package.json뿐입니다. 저장소 내 `format-support.md` 문서상 JSP, ERB, cshtml 등 서버 사이드 템플릿은 향후 지원 후보로만 분류되어 있어 JSP 프로젝트에서는 외부로 분리된 .js 및 .css 파일만 스캔됩니다.

### 격리 HOME을 활용한 프로젝트 로컬 스킬 설치 검증

내장 `install` 명령은 내부적으로 Vercel의 `npx skills add GoogleChrome/modern-web-guidance --skill modern-web-guidance`를 실행해 배포 저장소에서 스킬 파일들을 복사합니다. 호스트 설정 보호를 위해 작업 폴더 내 `agent-project`에서 임시 HOME을 지정하고 `-a claude-code`와 `-y` 플래그로 프로젝트 로컬 설치를 수행했습니다.

```
cd agent-project && H=../sandbox-home
env HOME=$H CLAUDE_CONFIG_DIR=$H/.claude XDG_STATE_HOME=$H/.state XDG_CONFIG_HOME=$H/.config XDG_CACHE_HOME=$H/.cache \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y modern-web-guidance@latest install -a claude-code -y < /dev/null
```

*실행 결과*

```
│
●   claude  Agent detected — installing non-interactively
│
◇  Source: https://github.com/GoogleChrome/modern-web-guidance.git
│
◇  Repository cloned
│
◇  Found 2 skills
│
●  Selected 1 skill: modern-web-guidance
…
◇  Installed 1 skill ────────────────────────╮
│                                            │
│  ✓ modern-web-guidance (copied)            │
│    → ./.claude/skills/modern-web-guidance  │
│                                            │
├────────────────────────────────────────────╯

│
└  Done!  Review skills before use; they run with full agent permissions.
```

설치 완료 후 2.5MB 분량의 SKILL.md 및 가이드 원본이 담긴 `./.claude/skills/modern-web-guidance` 폴더와 `skills-lock.json`이 생성되었습니다. 특히 Claude Code 세션 내부에서 실행하자 에이전트 환경을 자동 감지해(`Agent detected — installing non-interactively`) 프롬프트 없이 즉시 설치되었으며 일반 터미널 직접 실행 시에만 대상 에이전트와 설치 범위를 질문하는 분기를 코드로 확인했습니다.

`install` 단계는 GitHub 원격 클론을 수행하므로 오프라인에서는 동작하지 않는 반면, 한번 캐시된 이후의 `search`, `retrieve`, `legacy-scan`은 `npx --offline`으로 무통신 실행이 가능하다고 안내되어 있습니다(완전 오프라인 실행은 별도 미검증, 실제 호스트 등록 명령은 미실행).

```
DISABLE_TELEMETRY=1 npx modern-web-guidance@latest install   # 대화형 마법사
/plugin marketplace add GoogleChrome/modern-web-guidance       # Claude Code 플러그인
/plugin install modern-web-guidance@googlechrome
codex plugin marketplace add GoogleChrome/modern-web-guidance # Codex
codex plugin add modern-web-guidance@googlechrome
```

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 외부 API 키나 런타임 네트워크 요청 없이 고속으로 동작합니다. 검색 약 0.4초, 샘플 5개 파일 스캔 0.6초에 완료되며 배포 패키지(1.0.3)에 외부 의존성과 설치 스크립트가 전혀 없습니다.
- 개별 가이드 문서의 밀도와 실용성이 높습니다. 권장 및 금지 코드, 브라우저 지원 버전, 조건부 폴백 구현이 한 문서에 정리되어 개발자 직접 열람용 레퍼런스로도 우수합니다.
- `legacy-scan` 결과마다 문맥 판단 기준(Keep/Drop)과 후속 `retrieve` 명령어를 함께 제공해 에이전트의 자율적인 오탐 필터링과 수정을 자연스럽게 연결합니다.
- 한국어 서비스에서 치명적인 `isComposing` 누락 기반 IME 엔터 오동작을 정적 스캔으로 잡아냅니다.
- 비공개 명령인 `set-baseline`으로 팀 최소 지원 기준 연도를 설정하면 불필요한 레거시 폴백 코드 생성을 막도록 가이드 지침이 동적으로 조정됩니다.

### 아쉬운 점과 한계

- `legacy-scan`의 규칙 커버리지가 좁습니다. 전체 213편 중 정적 규칙이 연결된 문서는 약 20%인 38편뿐이어서 XHR, `var`, jQuery 전반, float 레이아웃, 일반 벤더 프리픽스, 동기 스크립트, div 커스텀 모달을 검출하지 못합니다.
- 구현된 규칙 내에서도 부분 누락이 존재합니다. 무결성 해시가 빠진 CDN 태그 3개 중 1개만 적발되었고 단순 `showModal()` 리스너와 JSX 동적 속성이 붙은 `role="progressbar"`를 놓쳤습니다.
- 서버 템플릿 중 .php만 인식하고 .jsp, .erb, .cshtml 파일은 아예 읽지 않아 마크업 내부의 구형 패턴이 0건으로 통과됩니다.
- 로컬 임베딩 어휘가 영어 전용이라 한국어 검색 시 빈 결과를 반환하며 무관한 영문 단어 입력 시에도 무조건 10개 문서를 반환합니다.
- 위반 사항이 검출되어도 종료 코드가 항상 0이어서 CI 차단 게이트로 쓰려면 별도 JSON 파싱 래퍼가 필요하며 유용한 `set-baseline` 명령이 기본 도움말에서 누락되어 있습니다.
- `retrieve` 원문을 일반 마크다운 파서로 HTML 변환할 때 백틱 없이 본문에 노출된 `<dialog closedby>` 태그가 실제 DOM 요소로 해석되어 후속 문단이 숨겨지는 현상이 있어 코드 블록 외부 `<` 이스케이프 전처리가 필요했습니다(에이전트의 텍스트 독해에는 무관).

> **주의: 기본 활성화된 Google 텔레메트리와 버전별 차단 방법 차이 주의**
>
> 기본 상태에서 검색 질의문, 조회한 가이드 ID, 실행 에이전트 식별자를 Google 서버로 전송합니다. 특히 공식 README에 안내된 `--telemetry=false` 플래그와 `.mwgrc` 내 `"telemetry": false` 설정은 최신 소스 트리에만 반영되어 있고 현재 배포된 npm 1.0.3 번들 코드에는 포함되어 있지 않아 오직 `DISABLE_TELEMETRY=1` 환경변수로만 차단됩니다. 사내 코드베이스에 실행할 때는 반드시 환경변수 설정을 선행해야 합니다.

## 실무 적용 시나리오

### 레거시 화면 이관 착수 전 네이티브 대체 후보 추출, 직접 확인

구형 화면의 HTML, JS, CSS에 `legacy-scan --json`을 실행해 autocomplete 보강, `:user-invalid` 전환, 네이티브 dialog 및 다크 모드 등 샘플 기준 27건의 표준 기능 대체 목록을 파일 및 행 단위로 뽑는 용도입니다. JSP 환경에서는 분리된 정적 스크립트와 스타일시트만 스캔 대상이 되며 렌더링 결과 HTML을 저장해 스캔하는 우회법은 아이디어 단계입니다.

### 코딩 에이전트가 작성한 신규 React 컴포넌트의 PR 사전 점검, 직접 확인

에이전트가 습관적으로 생성하는 `:invalid` 즉시 에러 표시, 비표준 스크롤바, 그리고 국내 환경에서 빈발하는 한글 IME Enter 중복 전송 버그를 커밋 전에 걸러 내는 용도로 효과적입니다(CI 차단을 위한 JSON `totalFindings` 검사 스크립트 연동은 아이디어).

### 에이전트 프로젝트 스킬 등록을 통한 사전 가이드 참조 강제, 일부 확인

프로젝트 로컬에 스킬을 설치해 UI 코드 작성 전 에이전트가 스스로 `search`와 `retrieve`를 수행하게 만드는 구성입니다. 로컬 설치 구조까지는 확인했으나 실제 세션의 코드 생성 품질 변화(저장소 자체 벤치마크 기준 통과율 49~56%에서 85~97% 상승 보고)는 직접 재측정하지 않았습니다.

### 브라우저 호환성과 표준 대체 코드를 확인하는 개발자용 로컬 사전, 직접 확인

dialog, popover, `:user-invalid`, view transitions 등 최신 웹 API 도입 시 0.4초 만에 Baseline 지원 현황과 안전한 폴백 패턴을 터미널에서 확인하고 `set-baseline`을 `.mwgrc`에 기록해 팀 기준을 통일하는 용도로 실용적입니다.

## 도입 판단과 권장 시작 순서

Modern Web Guidance는 범용 린터가 아니라 최신 브라우저 네이티브 기능 활용법을 에이전트와 개발자에게 정확히 전달하는 특화 도구입니다. 스캔 규칙 범위는 좁지만 한글 IME 입력 버그나 선언형 UI 전환 지점을 짚어내는 정확도가 높으므로 기존 ESLint 및 stylelint 옆에 보조 점검기로 배치하기를 권합니다(JSP 직접 스캔이나 한국어 검색 용도로는 부적합).

먼저 텔레메트리 차단 환경변수를 설정한 뒤 영문 키워드 조회와 보유 코드 스캔을 한 번씩 실행해 보기를 권합니다.

```
export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest search "modal dialog popover"
npx -y modern-web-guidance@latest retrieve dialog
npx -y modern-web-guidance@latest legacy-scan .
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS Darwin 25.6, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, 화면 캡처용 Playwright 1.63.0 및 가이드 렌더링용 marked 18.0.3 |
| 설치 및 첫 실행 | 수 초 이내, npx가 17MB 무의존성 패키지를 내려받아 즉시 구동 |
| 요구 사항 | Node 22 이상 필수, 외부 API 키 불필요, 최초 실행 시 npm 레지스트리 수신만 발생 |
| 라이선스 및 스타 | 코드 Apache-2.0 및 가이드 문서 CC-BY 4.0, 원본 저장소 스타 12,101개 및 배포 저장소 스타 28,158개 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/modern-web-guidance-src` (177MB, depth 1. src 78MB, guides 23MB) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/modern-web-guidance-src` 총 67MB: 검증 샘플 3종, 로컬 스킬 설치 프로젝트, 격리 임시 HOME 34MB, 번들 코드 검사용 tarball 26MB |
| 폴더 밖에 남은 것 | 공용 npx 캐시인 `~/.npm/_npx/1a089ac50f181916` 17MB(modern-web-guidance 1.0.3)와 `~/.npm/_npx/13100fd7cd531035` 472KB(marked), `~/.npm/_cacache` 및 uv, Playwright 캐시 외 없음. 파이프 출력 시 생성된 임시 파일 1개(`$TMPDIR/mwg-guide-*.md`) 즉시 삭제 완료, 호스트 `~/.mwgrc`, `~/.agents`, `~/.claude/skills` 불변 확인 |

```
W=~/Desktop/Dev/OSS/work/modern-web-guidance-src
git clone --depth 1 https://github.com/GoogleChrome/modern-web-guidance-src ~/Desktop/Dev/OSS/repos/modern-web-guidance-src
npm view modern-web-guidance …            # 1.0.3, 의존성·설치 스크립트 없음 확인
cd $W/pkg && npm pack modern-web-guidance@1.0.3 && tar -xzf …   # 코드 확인(텔레메트리, install 동작)
npm pack skills@1.9.1 && tar -xzf …       # install이 부르는 skills CLI의 쓰기 위치 확인
cd $W && export DISABLE_TELEMETRY=1
npx -y modern-web-guidance@latest --help
npx -y modern-web-guidance@latest search "modal dialog popover"            # 외 7개 질의
npx -y modern-web-guidance@latest list
npx -y modern-web-guidance@latest retrieve dialog > logs/21-retrieve-dialog.md
npx -y modern-web-guidance@latest retrieve dialog | tee logs/22-retrieve-pipe.txt   # 임시 파일 생성 확인 후 삭제
npx -y marked@18.0.3 --gfm -i render/dialog-escaped.md -o render/dialog-body.html
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json
npx -y modern-web-guidance@latest legacy-scan legacy-order-admin --json --guide dialog
npx -y modern-web-guidance@latest legacy-scan agent-output-sample
npx -y modern-web-guidance@latest legacy-scan jsp-sample
cd $W/agent-project && H=../sandbox-home
env HOME=$H CLAUDE_CONFIG_DIR=$H/.claude XDG_STATE_HOME=$H/.state XDG_CONFIG_HOME=$H/.config XDG_CACHE_HOME=$H/.cache \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y modern-web-guidance@latest install -a claude-code -y < /dev/null
npx -y modern-web-guidance@latest set-baseline 2023 && npx -y modern-web-guidance@latest retrieve dialog
python3 -I -m http.server 5430 --bind 127.0.0.1 -d legacy-order-admin   # 캡처 후 kill, lsof로 확인
uv run --quiet --with playwright==1.63.0 python -I capture.py url|html …   # 화면 캡처
# 글 개정 때: render/*.html의 상단 띠만 밝은 색으로 바꾼 사본을 capture.py html로 다시 캡처
```
