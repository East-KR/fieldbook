---
name: 2026-12-01-understand-anything
description: "원문 글: Understand-Anything, 코드베이스를 지식 그래프와 투어로 변환하는 플러그인. 에이전트가 코드베이스를 분석해 파일과 함수 간 관계를 지식 그래프로 묶는 Claude Code 플러그인입니다. 분석 결과를 레이어 뷰, 검색, 가이드 투어가 결합된 React 대시보드로 제공합니다."
metadata:
  type: "article"
  title: "Understand-Anything, 코드베이스를 지식 그래프와 투어로 변환하는 플러그인"
  date: "2026-12-01"
  repo: "Egonex-AI/Understand-Anything"
  tags: ["AI×FE", "코드 이해", "지식 그래프", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 26
  byline: "github.com/Egonex-AI/Understand-Anything 읽는 데 26분 v2.9.8 (b232f35)"
  human_page: "../../site/2026-12-01-understand-anything.html"
---

# Understand-Anything, 코드베이스를 지식 그래프와 투어로 변환하는 플러그인

에이전트가 코드베이스를 분석해 파일과 함수 간 관계를 지식 그래프로 묶는 Claude Code 플러그인입니다. 분석 결과를 레이어 뷰, 검색, 가이드 투어가 결합된 React 대시보드로 제공합니다.

## 요약

코드베이스를 지식 그래프로 추출해 아키텍처 레이어, 검색, 가이드 투어가 결합된 대시보드로 보여주는 Claude Code 플러그인입니다. 호스트 설치 없이 7개 파일 규모의 구형 jQuery 화면에 `/understand` 전 단계를 수동 재현해 검증했습니다.

**판정: 하위 폴더 단위 온보딩 용도로 권장** 온보딩용 인터랙티브 대시보드와 가이드 투어 구성이 탄탄합니다. 단 모듈 import가 없는 레거시 화면에서는 파일 간 관계를 전량 LLM이 추론하므로 사람의 검토가 필요하며 대형 저장소는 하위 폴더부터 시작해야 합니다.

### `/understand` 파이프라인의 지식 그래프 생성 및 뷰어 구동 흐름

1. **프로젝트 스캔**: 정적 스크립트가 대상 파일 목록, 언어 분포, 모듈 import 맵을 추출합니다.
2. **구조 추출 및 엣지 생성**: tree-sitter가 함수와 클래스를 뽑고 LLM 서브에이전트가 노드 요약과 의존 엣지를 작성합니다.
3. **레이어 및 투어 구성**: LLM이 아키텍처 레이어를 분할하고 학습용 가이드 투어와 줄 단위 코드 해설을 만듭니다.
4. **무결성 검증 및 저장**: 스크립트가 참조 무결성을 검사한 뒤 `.ua/knowledge-graph.json`과 증분 지문을 기록합니다.
5. **로컬 대시보드 열람**: 뷰어 서버가 127.0.0.1 루프백에서 일회용 토큰 인증을 걸고 그래프를 렌더링합니다.

### 모듈 import가 없는 구형 jQuery 및 JSP 화면에서도 유효한 그래프가 나오는지 시험했습니다

레거시 웹 화면은 대개 `import` 구문 없이 `<script src>` 순서와 전역 네임스페이스 객체로 연결되어 IDE의 정적 탐색만으로는 호출 흐름과 중복 화면을 파악하기 어렵습니다.

스타 9만 5천 개를 넘긴 Understand-Anything을 클론해 7개 파일, 479줄 규모의 2015년식 주문 관리 화면에서 그래프 생성 품질과 컨텍스트 비용을 직접 측정했습니다.

*[그림] 완성된 지식 그래프를 라이트 테마 대시보드에 띄운 첫 화면이며 3개 레이어와 우측 6단계 투어가 표시됩니다.*

### 정적 스크립트와 LLM 서브에이전트가 결정적 추출과 의미 해설을 분담합니다

약 70KB 분량의 `/understand` 스킬 지침이 Phase 0부터 7까지의 순서를 통제하며 뼈대 추출 및 검증은 스크립트가, 요약과 투어 작성은 LLM이 나눠 맡습니다.

최종 결과물인 `.ua/knowledge-graph.json`을 저장소에 커밋해 두면 나머지 팀원은 API 키나 LLM 호출 없이 로컬 뷰어만으로 대시보드를 열람할 수 있습니다.

**내장 스크립트, 결정적 처리**

- 파일 목록 수집과 언어 판별
- import 해석 및 함수와 클래스 추출
- 배치 분할, 그래프 병합, 무결성 검증
- 구조 지문 기반 증분 업데이트 판별

**서브에이전트 LLM, 의미 추론**

- 파일별 역할 요약과 태그 부여
- 아키텍처 레이어 그룹 분할
- 온보딩 가이드 투어 순서 설계
- 파일별 줄 범위 코드 해설 작성

### 구형 스크립트에서는 정적 추출이 0건에 그쳐 LLM이 원문을 읽고 엣지를 채웠습니다

`<script src>`와 전역 `Util` 객체로 엮인 화면이라 정적 import 맵이 비었고, JSP와 HTML 및 CSS는 파서가 없어 건너뛰었으며 `Util.ajax = function` 형태의 프로퍼티 함수 10개도 추출기가 0개로 집계했습니다.

결국 LLM 단계에서 원본 소스를 직접 읽어 노드 10개와 엣지 15개를 구성해 검증을 통과했으며, 지침 문서 열람량만 대상 소스의 10배가 넘는 184,472바이트가 소모되었습니다.

- 0 / 0 개: 정적 스크립트가 찾아낸 import 수 및 `util.js` 함수 수, 1회
- 15 개: LLM이 원본 코드를 직접 읽고 연결한 의존성 엣지 수, 1회
- 184,472 바이트: 열람한 플러그인 지침 크기, 대상 소스 17,418바이트의 10배 초과
- 약 4분 46초: 단일 에이전트 순차 실행 기준 Phase 0~7 총 소요 시간, 1회

### 레이어 카드에서 개별 파일 연결 목록으로 이어지는 탐색 화면이 직관적입니다

원격 tarball 자동 실행 대신 로컬에서 9.5초 만에 뷰어를 직접 빌드해 띄웠으며 127.0.0.1 전용 바인딩과 일회용 세션 토큰 보호가 적용되어 있었습니다.

레이어 카드를 열어 `app.js` 노드를 선택하면 이를 참조하는 두 화면 파일과 내부에서 호출하는 공통 헬퍼 함수 목록이 우측 패널에 정리되어 수정 파급 범위를 바로 파악할 수 있습니다.

*[그림] 화면 로직 레이어에서 app.js를 선택한 모습이며 우측 패널에 요약과 인입 및 인출 연결 6개가 표시됩니다.*

### 가이드 투어가 중복 화면을 즉시 짚어 주고 줄 단위 코드 해설로 연결합니다

투어 시작을 누르면 단계마다 대상 레이어를 펼쳐 노드를 강조하며, 특히 2단계에서 정적 `index.html`과 `order.jsp`에 동일 화면이 중복되어 있다는 사실을 바로 알려주어 이관 계획 수립에 유용했습니다.

노드 패널에서 코드 열기를 누르면 하단에 원본 소스와 29개 줄 범위 해설 블록이 나란히 열려 투어에서 코드 독해로 자연스럽게 넘어갑니다.

*[그림] 가이드 투어 2단계 화면이며 중복 관계인 order.jsp와 index.html을 동시에 강조합니다.*

*[그림] app.js 코드 뷰어 화면이며 좌측 소스와 우측 줄 범위별 해설 블록이 나란히 배치됩니다.*

### 시맨틱 검색 탭은 아직 미구현 상태이며 퍼지 검색과 동일하게 동작합니다

검색창 옆의 퍼지와 시맨틱 두 모드에 네 가지 질의를 동일하게 입력한 결과 반환 순위와 점수가 100% 일치했고 결과 수 옆 라벨만 바뀌었습니다.

뷰어 소스 `store.ts` 확인 결과 두 모드 모두 동일한 Fuse.js 퍼지 엔진을 공유하고 있었으며, 긴 문장으로 검색하면 단어 겹침이 많은 데이터 파일이 상위에 오르므로 짧은 키워드 검색에 써야 합니다.

*[그림] 키워드 날짜로 검색한 결과 화면이며 일치 노드가 속한 레이어 카드에 1 match 배지가 표시됩니다.*

### 프로퍼티 대입 방식으로 추가한 신규 함수는 증분 업데이트가 감지하지 못했습니다

재실행 시 변경 파일만 추리는 `prepare-incremental.mjs`의 tree-sitter 구조 지문 판별을 세 가지 커밋으로 시험했습니다.

1. **주석만 수정한 커밋**: 구조 지문이 동일해 LLM 재분석 없이 정상적으로 건너뛰었습니다.
2. **`Util.formatAmount` 프로퍼티 함수를 추가한 커밋**: 추출기가 프로퍼티 함수를 인식하지 못해 서식 변경으로 오판하고 건너뛰었습니다.
3. **대조군: 표준 `function` 선언문으로 추가한 커밋**: 즉시 `PARTIAL_UPDATE`로 분류되어 `js/util.js`가 재분석 대상에 포함되었습니다.

전역 네임스페이스 패턴이 많은 구형 코드에서는 `--auto-update` 자동 갱신만 믿으면 새 함수가 그래프에서 누락될 수 있으므로 주의가 필요합니다.

### 검증 결과

**된 것**

- 완성된 지식 그래프와 투어가 스키마 및 줄 범위 무결성 검증을 통과함
- 아키텍처 레이어에서 파일 연결, 가이드 투어에서 코드 해설로 매끄럽게 이어짐
- 투어 단계에서 정적 HTML과 JSP 뷰의 중복 화면 구조를 정확히 포착함
- 로컬 뷰어의 127.0.0.1 바인딩과 일회용 토큰 인증 등 보안 구성을 확인함

**안 된 것과 아쉬운 점**

- JSP, HTML, CSS 파서가 없고 구형 네임스페이스 함수를 정적 추출기가 놓침
- 시맨틱 검색 모드가 퍼지 검색과 동일한 엔진을 호출해 문장 검색 정확도가 낮음
- `Util.x = function` 형태로 추가한 함수를 증분 업데이트가 건너뜀
- 파일 7개 소형 샘플 분석에도 플러그인 지침만 18만 바이트 이상 소모됨

### 적합한 상황

**적합한 경우**

- 레거시 현대화 착수 전 낯선 코드베이스 구조를 팀원들과 함께 익힐 때
- 생성된 `.ua/` 그래프를 커밋해 팀원들이 API 키 없이 뷰어로 열람할 때

**맞지 않는 경우**

- LLM이 추론한 레거시 파일 간 의존 관계를 사람이 검토할 여유가 없을 때
- 구형 스크립트 저장소에서 `--auto-update` 자동 갱신만으로 최신성을 유지하려 할 때

### 활용 시나리오

- **이관 착수 전 구형 코드베이스 온보딩 교재를 만들 때** [직접 확인]: 샘플에서 투어가 HTML과 JSP 중복을 짚어냈으며 전역 스크립트 간 연결은 LLM 추론 결과이므로 시니어 검토 후 배포해야 합니다.
- **이관 대상 화면과 공통 스크립트 의존 지도를 그릴 때** [아이디어]: 노드별 인입 연결 수로 `util.js` 같은 핵심 공통 JS를 파악해 선행 이관 순서를 정하는 구상이며 표본 원본 대조가 필요합니다.
- **지식 그래프를 커밋해 팀원들이 뷰어로만 열람할 때** [일부 확인]: 로컬 뷰어 구동까지 확인했으며 `.ua/` 폴더를 커밋하면 API 키 없이 대시보드를 공유할 수 있고 10MB 초과 시 git-lfs가 권장됩니다.
- **신규 전환 PR이 영향을 미치는 인접 화면을 확인할 때** [아이디어]: `/understand-diff`로 코드 변경의 파급 노드를 시각화하는 미실행 아이디어이며 레거시 구간의 추론 누락은 감안해야 합니다.

### 설치 전 확인 사항

- [중간] `--auto-update` 활성화 시 `PostToolUse` 훅이 커밋마다 무확인 그래프 재분석 지시를 주입해 토큰이 소모됩니다(기본 꺼짐).
- [중간] `/understand-dashboard` 기본 빠른 경로는 `npx --yes`로 원격 GitHub 릴리스 tarball을 확인 없이 받아 실행합니다.
- [낮음] README 원라인 설치 스크립트는 `curl … | bash`로 `~/.understand-anything` 클론 및 에이전트 폴더 심볼릭 링크를 생성합니다.
- [낮음] 공식 README 하단에 화면에는 보이지 않는 HTML 주석 형태의 AI 에이전트 대상 요청 문구가 포함되어 있습니다.

### 권장 시작 명령

공식 문서 기준 명령이며 전체 저장소 대신 핵심 화면 폴더 하나부터 작게 시험해 보기를 권합니다.

```
# Claude Code 내부 플러그인 설치 및 하위 폴더 지정 실행 (문서 기준, 미실행)
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything
/understand src/frontend --language ko     # 대규모 저장소는 하위 폴더로 좁혀 시작
/understand-dashboard

# 커밋된 .ua/ 그래프를 LLM 없이 뷰어로만 열기
npx https://github.com/Egonex-AI/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/project
```

## 세 줄 요약

- 코드베이스 구조를 `.ua/knowledge-graph.json` 단일 파일로 추출하는 Claude Code 플러그인입니다. tree-sitter 기반 결정적 스크립트와 LLM 서브에이전트가 역할을 분담하며 레이어 탐색, 검색, 가이드 투어, 줄 단위 코드 해설을 대시보드에 렌더링합니다.
- 파일 7개, 479줄 규모의 구형 jQuery 주문 관리 화면에 `/understand` 파이프라인을 수동으로 재현해 검증했습니다. 스크립트 단계가 추출한 import와 `util.js` 함수가 모두 0개여서 파일 간 의존 관계는 전량 LLM이 원문을 읽고 채웠습니다. 대시보드 구성은 정돈되어 있었으나 시맨틱 검색은 퍼지 검색과 동일한 엔진으로 동작했고 `Util.x = function` 형태로 추가한 함수는 증분 업데이트에서 누락되었습니다.
- 레거시 현대화 착수 전에 팀원들이 낯선 코드베이스 구조를 함께 파악하는 온보딩 용도로 유용합니다. 단 모듈 시스템 이전의 레거시 코드일수록 LLM이 추론한 엣지를 사람이 한 차례 검수해야 하며 대규모 저장소는 하위 디렉터리로 범위를 좁혀 실행하기를 권합니다.

레거시 현대화 프로젝트를 시작하면 초기 일정 상당 부분이 코드 파악에 소모됩니다. 화면 하나를 이관하려 해도 진입 JSP 경로와 호출하는 공통 스크립트, 중복된 사본 화면 유무부터 확인해야 하나 구형 웹 화면은 대개 `import` 구문 없이 `<script src>` 로드 순서와 전역 네임스페이스 객체로 얽혀 있어 IDE의 정의 이동 기능도 제대로 동작하지 않습니다.

Understand-Anything은 GitHub 스타 9만 5천 개를 넘긴 코드베이스 분석 플러그인입니다. README 서두에서 200,000줄 규모의 낯선 코드베이스를 어디서부터 읽을 것인가라는 질문을 던지며 출발합니다. 이번 검증에서는 모듈 import가 전혀 없는 구형 화면에서도 실효성 있는 그래프가 생성되는지와 분석 과정에서 소모되는 컨텍스트 비용을 중점 확인했습니다.

## 결정적 파서 스크립트와 LLM 해설 생성을 결합한 8단계 구조

본체는 Claude Code 플러그인이며 내부에 `/understand`, `/understand-dashboard`, `/understand-chat`, `/understand-explain`, `/understand-onboard`, `/understand-diff`, `/understand-domain`, `/understand-knowledge`, `/understand-figma`까지 총 9개 슬래시 스킬이 들어 있습니다. 서브에이전트 정의 12개와 훅 2개, 그래프 코어 및 대시보드 뷰어, MCP 서버 패키지가 함께 묶여 있으며 README 기준 Codex, Cursor, Copilot, Gemini CLI 등 타 에이전트 연동도 지원합니다.

핵심 명령인 `/understand`는 약 70KB 분량의 SKILL.md 지침으로 Phase 0부터 7까지의 파이프라인을 조율하며 작업을 결정적 영역과 추론 영역으로 이원화합니다. 파일 수집, 언어 판별, import 해석, 함수 및 클래스 추출, 배치 분할, 병합, 무결성 검증은 내장 Node 및 Python 스크립트가 매번 동일한 결과로 처리하고, 파일 요약, 태그 부여, 아키텍처 레이어 분류, 투어 순서 구성, 코드 해설 작성만 LLM 서브에이전트가 맡습니다. 이를 바탕으로 동일한 코드는 항상 동일한 엣지를 유지하면서 의미 정보를 결합한다고 설명합니다.

| Phase | 처리 단계 내용 | 담당 주체 |
| --- | --- | --- |
| 0, 0.5 | 프로젝트 루트 및 git 커밋 확인, `.ua/` 초기화, 출력 언어 설정, `.understandignore` 생성 후 사용자 확인 | 스크립트 + 사람 |
| 1 | `scan-project.mjs` 파일 및 줄 수 집계, `extract-import-map.mjs` import 맵 추출, 프로젝트 개요 작성 | 스크립트 + `project-scanner` |
| 1.5, 2 | Louvain 군집 기반 배치 분할, 배치별 tree-sitter 구조 추출 후 노드 및 엣지 생성과 병합 | 스크립트 + 최대 5개 동시 `file-analyzer` |
| 3, 4 | 병합 그래프 검토 및 3~10개 아키텍처 레이어 분할 | `assemble-reviewer`, `architecture-analyzer` |
| 5 | 5~15단계 가이드 투어 구성 및 파일별 줄 단위 코드 해설(code lessons) 작성 | `tour-builder`, `code-lesson-writer` |
| 6, 7 | 최종 스키마 검증, 파일 저장, 증분 업데이트용 구조 지문(fingerprint) 및 메타데이터 기록 | 스크립트 |

최종 산출물은 대상 저장소의 `.ua/knowledge-graph.json`에 기록됩니다. README 권장대로 이 폴더를 git에 커밋해 두면 나머지 팀원은 LLM 호출 없이 로컬 뷰어만으로 동일한 대시보드를 열람할 수 있습니다. 검증 버전은 2026-11-25 커밋 b232f35 기준 v2.9.8(MIT)이며 저장소 소유 조직은 기존 Lum1104에서 Egonex-AI로 이전되었습니다.

*[그림] 생성한 지식 그래프를 로컬 대시보드에 렌더링한 첫 화면입니다. 3개 아키텍처 레이어와 레이어 간 엣지 수, 우측 6단계 가이드 투어가 표시되며 기본 다크 테마 대신 내장 light-minimal 테마를 적용해 캡처했습니다.*

유사한 목적의 도구로 코딩 에이전트가 애플리케이션 연결 구조를 평이한 언어로 시각화해 주는 MIT 프로젝트 [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan)이 있으며 이번 글에서는 별도로 실행하지 않았습니다.

## 격리 환경에서 구형 jQuery 화면을 대상으로 수행한 단계별 검증

Apple M5 Pro 맥과 Node 22.23.3 환경에서 검증했습니다. 호스트 `~/.claude` 설정을 건드리지 않기 위해 플러그인 설치는 생략하고, 클론 내부의 스킬 및 에이전트 정의를 읽은 뒤 단일 에이전트 세션에서 오케스트레이터와 각 서브에이전트 역할을 순차 대행했습니다. 스크립트 단계는 플러그인 내장 스크립트를 그대로 실행했고 LLM 단계는 명세된 입출력 JSON 스키마에 맞춰 결과를 생성했습니다.

분석 대상은 앞서 [modern-web-guidance 글](2026-12-01-modern-web-guidance-src.html)에서 구성한 2015년식 주문 관리 샘플 화면입니다. `index.html`, `js/app.js`, `js/util.js`, `css/style.css`, `data/orders.json`, `package.json`에 동일 화면의 JSP 뷰인 `WEB-INF/views/order.jsp`를 합쳐 총 7개 파일, 479줄 규모로 구성했으며 `git rev-parse HEAD` 커밋 기록 요건을 맞추기 위해 작업 폴더 내 독립 git 저장소로 초기화했습니다.

### 로컬 pnpm 래퍼 구성을 거친 패키지 설치와 코어 빌드

패키지 설치 전 루트 매니페스트의 실행 스크립트를 먼저 점검했습니다. 루트 `prepare` 스크립트는 코어 패키지를 `tsc`로 컴파일하고 tree-sitter 언어 문법 패키지들은 `node-gyp-build`로 사전 빌드 바이너리를 로드해 별도 외부 스크립트 수신이나 네이티브 컴파일 없이 동작합니다. 검증에 불필요한 Astro 마케팅 웹 패키지는 설치 대상에서 제외했습니다.

```
git clone --depth 1 https://github.com/Egonex-AI/Understand-Anything.git repos/understand-anything
cd repos/understand-anything
corepack pnpm install --frozen-lockfile --filter '!homepage'
```

*실행 결과*

```
Scope: 8 of 9 workspace projects
Lockfile is up to date, resolution step is skipped
…
Progress: resolved 512, reused 0, downloaded 506, added 512, done
.../node_modules/tree-sitter-javascript install$ node-gyp-build
…
.../node_modules/tree-sitter-cpp install: Done
. prepare$ pnpm --filter @understand-anything/core build
. prepare: sh: pnpm: command not found
 ELIFECYCLE  Command failed.
corepack pnpm install --frozen-lockfile --filter '!homepage'  … 21.187 total
```

의존 패키지 512개 수신에 21초가 걸렸으나 전역 `pnpm` 미설치 환경에서 `corepack pnpm`으로 호출한 탓에 마지막 `prepare` 내부 호출만 실패했습니다. 작업 폴더 내부에 `corepack pnpm "$@"`를 중계하는 얇은 `pnpm` 래퍼 스크립트를 만들어 PATH 선두에 추가한 뒤 `pnpm --filter @understand-anything/core build`를 재실행하자 3초 만에 빌드가 완료되었고 이후 뷰어 빌드에서도 동일 래퍼를 사용했습니다.

### Phase 0~1 초기 스캔에서 확인한 자기 설정 포함 현상과 빈 import 맵

Phase 0에서 `.ua/` 폴더를 생성하고 한국어 출력을 뜻하는 `--language ko` 설정값 `{"outputLanguage": "ko"}`를 `.ua/config.json`에 기록해 노드 요약, 레이어명, 투어, UI 라벨을 모두 한국어로 맞췄습니다. 이어 Phase 0.5의 `generate-ignore.mjs`가 생성한 `.understandignore` 초안을 확인한 뒤 Phase 1 스캔을 실행했습니다.

```
node skills/understand/scan-project.mjs "$PROJECT_ROOT" "$UA_DIR/tmp/ua-scan-files.json"
node skills/understand/extract-import-map.mjs "$UA_DIR/tmp/ua-import-map-input.json" "$UA_DIR/tmp/ua-import-map-output.json"
```

*실행 결과*

```
scan-project: filesScanned=8 filteredByIgnore=0 complexity=small
…
    {
      "path": ".ua/config.json",
      "language": "json",
      "sizeLines": 1,
      "fileCategory": "config"
    },
…
extract-import-map: filesScanned=8 filesWithImports=0 totalEdges=0
```

스캔 직후 두 가지 특이점이 드러났습니다. 첫째, 스캐너가 `git ls-files -co --exclude-standard` 명령으로 미추적 파일까지 수집하면서 분석 도구의 자체 설정 파일인 `.ua/config.json`까지 분석 대상에 포함시켰습니다. `.ua/` 제외 플래그인 `--exclude-analysis-data`가 증분 갱신 경로에만 연결되어 있고 초기 전체 스캔 경로에는 빠져 있기 때문이며, `.understandignore`에 `.ua/` 규칙을 수동 추가해 재스캔하자 정상적으로 7개 파일만 잡혔습니다.

*실행 결과*

```
scan-project: filesScanned=7 filteredByIgnore=4 complexity=small
  WEB-INF/views/order.jsp jsp 92 code
  css/style.css css 69 markup
  data/orders.json json 7 config
  index.html html 91 markup
  js/app.js javascript 122 code
  js/util.js javascript 84 code
  package.json json 14 config
extract-import-map: filesScanned=7 filesWithImports=0 totalEdges=0
```

둘째, 결정적 import 맵 결과가 빈 상태로 나왔습니다. 샘플 화면이 `index.html`에서 `<script src>` 태그로 `util.js`와 `app.js`를 순차 로드하고 전역 객체 `Util`을 참조하는 구형 구조라 tree-sitter가 추적할 `import`나 `require` 구문이 전혀 없었기 때문입니다. 내장 프레임워크 감지기 역시 React, Express, Spring 등은 식별하지만 jQuery와 Bootstrap 규칙은 없어 빈 배열을 반환했습니다.

### Phase 2 tree-sitter 추출기의 네임스페이스 함수 누락과 LLM 원문 보완

배치 분할기는 7개 파일을 단일 배치로 묶어 `file-analyzer` 단계로 넘겼습니다. 이 단계는 먼저 `extract-structure.mjs`로 함수, 클래스, 호출 목록을 뽑은 뒤 에이전트가 이를 바탕으로 노드와 엣지를 작성하며, 에이전트 지침서에는 스크립트가 건너뛴 파일이 아니면 원본 소스를 다시 읽지 말고 추출 결과를 신뢰하라고 명시되어 있습니다.

*실행 결과*

```
{'scriptCompleted': True, 'filesAnalyzed': 4, 'filesSkipped': ['WEB-INF/views/order.jsp', 'css/style.css', 'index.html'], …}
== js/app.js javascript lines 122 nonEmpty 108
   functions [{"name": "renderTable", "startLine": 87, "endLine": 102, …}, {"name": "findOrder", …}, {"name": "doSearch", …}, {"name": "closeModal", …}]
   callGraph [{"caller": "renderTable", "callee": "Util.formatDate", "lineNumber": 94}, …]
== js/util.js javascript lines 84 nonEmpty 75
   metrics {"importCount": 0, "exportCount": 0, "functionCount": 0, "classCount": 0}
```

실제 추출 결과를 확인하자 JSP, HTML, CSS 파일은 전용 파서 부재로 생략되었고, 무엇보다 10개 헬퍼 함수가 정의된 `util.js`의 함수 수가 0개로 집계되었습니다. `var Util = Util || {}` 선언 뒤 `Util.ajax = function (…) {…}` 형태로 프로퍼티에 함수 표현식을 대입하는 구형 네임스페이스 패턴을 함수 선언문 위주의 추출기가 인식하지 못했기 때문입니다. `app.js` 역시 5~85행의 익명 `$(document).ready` 콜백 내부에 주요 이벤트 핸들러가 들어 있어 기명 함수 4개만 추출되었습니다.

결국 실제 의존 관계는 에이전트가 원본 파일을 직접 읽고 구성했습니다. 파일 5개, 함수 3개, 설정 2개를 합쳐 총 10개 노드와 15개 엣지를 생성했습니다. `index.html`과 `order.jsp`에서 `util.js`, `app.js`, `style.css`로 향하는 `depends_on` 엣지를 연결하고, `app.js`에서 `Util.ajax` 및 `Util.getParam`을 호출하는 `calls` 엣지와 `orders.json` 의존성, 중복된 두 화면 파일 간의 `related` 엣지를 기록했습니다. 함수 노드는 10줄 이상이거나 외부 노출된 항목만 생성한다는 지침에 따라 `renderTable`, `Util.ajax`, `Util.getParam` 3개만 남겼으며 병합 단계 오류는 없었습니다.

*실행 결과*

```
Found 1 batch files (1 logical batches, 0 multi-part):
  batch-1.json: 10 nodes, 15 edges

Input: 10 nodes, 15 edges

Output: 10 nodes, 15 edges

Imports edge recovery:
  Recovered 0 `imports` edges from importMap (7 entries scanned)
```

### Phase 3~5 아키텍처 레이어 분류와 6단계 투어 및 코드 해설 생성

`architecture-analyzer`와 `tour-builder` 에이전트 정의는 모두 분석에 앞서 통계 산출용 Node 스크립트를 직접 작성해 실행하도록 요구합니다. 지침에 맞춰 디렉터리 분포, 엣지 유형 교차표, fan-in/fan-out, 진입점 점수, BFS 탐색 순서를 계산하는 약 4KB 분량의 일회용 스크립트 두 개를 작성해 구동했습니다.

파일 10개 미만 저장소는 3개 레이어가 적절하다는 기준에 따라 `index.html`, `order.jsp`, `style.css`를 UI 레이어로, `app.js`와 `util.js`를 화면 로직 레이어로, `orders.json`과 `package.json`을 데이터 및 설정 레이어로 묶었습니다. 규칙 기반 진입점 점수에서는 파일명 가중치(+3점) 때문에 `app.js`가 1위로 계산되었으나 실제 브라우저 진입점은 `index.html`이므로 투어 1단계를 `index.html`로 바로잡았습니다.

완성한 가이드 투어는 프로젝트 전체 화면 개요, 동일 화면의 JSP 중복 사본, 전역 Util 헬퍼 구조, 화면 컨트롤러 app.js, 주문 목업 데이터, 레거시 스타일시트 순의 6단계로 구성해 `normalize-tour.mjs`로 정규화했습니다. 이어 `code-lesson-writer` 역할로 7개 파일에 걸쳐 총 29개 줄 범위 해설 블록을 작성했으며 정규화 스크립트가 파일 줄 수 초과 여부와 구간 중복 부재를 검증했습니다.

*실행 결과*

```
Tour normalized: 6 step(s) -> tour.normalized.json
normalized steps 6 ['화면 한 장으로 보는 프로젝트', '같은 화면의 JSP 사본', '전역 Util 헬퍼', '화면 컨트롤러 app.js', '주문 데이터', '레거시 스타일시트']
detailed lessons 7 sections 29
```

### Phase 6~7 그래프 무결성 검증과 증분용 지문 저장

SKILL.md 본문에 수록된 검증 스크립트를 추출해 실행한 결과 필수 노드 속성, 끊어진 엣지, 미배정 파일, 투어 참조 무결성 검사를 모두 통과했습니다. 마지막 저장 단계에서 `build-fingerprints.mjs`가 증분 갱신 비교용 구조 지문을 기록했고 임시 작업 파일들은 `.ua/.trash-<시각>/` 경로로 이동되었습니다(7일 경과 후 차기 실행 시 자동 삭제).

*실행 결과*

```
[Phase 6/7] Validating knowledge graph...
exit=0
{
  "issues": [],
  "warnings": [],
  "stats": {
    "totalNodes": 10,
    "totalEdges": 15,
    "totalLayers": 3,
    "tourSteps": 6,
    "nodeTypes": { "file": 5, "function": 3, "config": 2 },
    "edgeTypes": { "contains": 3, "depends_on": 8, "related": 1, "calls": 2, "configures": 1 }
  }
}
[Phase 7/7] Saving knowledge graph...
Fingerprints baseline: 7 files
```

최종 생성된 파일 크기는 `knowledge-graph.json` 13.5KB, `code-lessons.json` 12.3KB, `fingerprints.json` 2.9KB이며 `meta.json`과 `config.json`이 함께 저장되었습니다.

### 소형 저장소 분석에서 확인된 지침 문서의 높은 고정 컨텍스트 비중

파일 7개짜리 샘플 하나를 분석하는 동안 실제로 읽고 생성한 텍스트 용량을 집계했습니다.

| 측정 항목 | 입출력 규모 |
| --- | --- |
| 열람한 플러그인 지침: `/understand` SKILL.md, 에이전트 정의 6개, 로케일 가이드 5개 | 184,472바이트 |
| 열람한 분석 대상 소스: 7개 파일, 총 479줄 | 17,418바이트 |
| LLM 단계 생성물: 개요, 노드와 엣지, 레이어, 투어, 코드 해설, 검토 메모, 임시 스크립트 2개 | 35,192바이트 |
| 내장 스크립트가 생성한 중간 산출물 | 17,941바이트 |
| 전체 파이프라인 소요 시간, Phase 0부터 Phase 7 완료까지 | 약 4분 46초 |
| 셸 실행 및 파일 읽기 도구 호출 횟수 | 약 28회, 재시도 3회 포함 |

읽어 들인 프롬프트 지침 용량이 실제 분석 대상 소스의 10배를 넘었습니다. 소규모 저장소에서는 지침 로드에 드는 고정 비용이 대부분을 차지하며 영문 4글자당 1토큰으로 단순 환산하면 지침만 약 4만 6천 토큰 수준입니다(추정). 실제 Claude Code 환경에서는 6종의 서브에이전트가 독립 컨텍스트로 기동되므로 총 토큰 소모는 더 커지며, 대규모 저장소에서는 파일 수에 비례해 file-analyzer 배치가 늘어납니다. README 역시 대형 프로젝트 최초 분석 시 높은 토큰 비용을 경고하며 SKILL.md 주석에는 기준 규모 미기재 상태로 Phase 1 재실행 비용이 약 157k 토큰, 158초로 적혀 있습니다.

### 로컬 클론에서 빌드한 대시보드 뷰어와 루프백 보안 검증

`/understand-dashboard` 스킬의 기본 빠른 실행 경로는 GitHub 릴리스의 뷰어 tarball URL을 `npx --yes`로 즉시 내려받아 구동합니다. 외부 원격 패키지 자동 실행을 피하기 위해 클론 내부 소스를 직접 빌드했으며 9.5초 만에 2.7MB 번들이 생성되었습니다(ELK 그래프 레이아웃 청크가 1.4MB 차지).

```
pnpm --filter understand-anything-viewer build
BROWSER=none node packages/viewer/bin/viewer.mjs ./legacy-order-admin --port 5540 --no-open
```

*실행 결과*

```
  Serving graph from ~/Desktop/Dev/OSS/work/understand-anything/legacy-order-admin/.ua
  🔑  Dashboard URL: http://127.0.0.1:5540/?token=…
```

구동된 뷰어 서버는 127.0.0.1 루프백 인터페이스에만 바인딩되며 모든 API 요청에 프로세스 기동 시 발급한 일회용 세션 토큰을 요구합니다. 원본 코드 조회 엔드포인트 역시 그래프에 등록된 파일만 최대 1MB 한도로 반환하는 것을 직접 확인했습니다.

*실행 결과*

```
$ curl -s 127.0.0.1:5540/knowledge-graph.json
{"error":"Forbidden: missing or invalid token"}
$ curl -s "127.0.0.1:5540/knowledge-graph.json?token=…" | jq …
{"nodes": 10, "edges": 15, "layers": ["UI 레이어", "화면 로직 레이어", "데이터·설정"], "tour": 6}
$ curl -s "127.0.0.1:5540/file-content.json?token=…&path=../../repos/understand-anything/README.md"
{"error":"Path must stay inside the project"}
$ curl -s "127.0.0.1:5540/file-content.json?token=…&path=.ua/meta.json"
{"error":"File is not in the knowledge graph"}
```

화면 캡처는 헤드리스 Chromium으로 수행했습니다. 기본 다크 테마 대신 내장 라이트 테마인 `light-minimal`을 localStorage의 `ua-theme` 키에 주입하고 초기 안내 오버레이를 닫은 상태로 촬영했으며, Google Fonts 글꼴 3종 수신 외에는 외부 네트워크 호출이 발생하지 않았습니다.

### 레이어 요약에서 개별 파일 의존성으로 파고드는 그래프 탐색

초기 화면은 세 개의 아키텍처 레이어 카드를 보여주며 특정 카드를 클릭하면 내부 파일 노드가 펼쳐지고 나머지 레이어는 연결 수만 적힌 외곽 점선 카드로 축약됩니다. 내부 파일들은 디렉터리 기준 클러스터 상자에 담기는데, 레이어당 파일이 8개 이상일 때만 이름 생성 단계인 Phase 4.5가 동작하므로 이번 샘플에서는 기본명인 Cluster A로 표시되었습니다.

*[그림] 화면 로직 레이어에서 app.js 노드를 선택한 화면입니다. 우측 상세 패널에 역할 요약, 언어 개념 설명, 태그, 내부 함수, 인입 및 인출 연결 6개가 정리되어 표시됩니다.*

개별 노드를 선택하면 우측 패널에 정방향 및 역방향 의존성이 한눈에 정리됩니다. `app.js`를 누르면 이를 불러 쓰는 `index.html` 및 `order.jsp`와, 이 파일이 호출하는 `Util.ajax` 및 `Util.getParam` 관계가 즉시 드러나 신규 투입 인력이 수정 영향 범위를 파악하기에 직관적입니다. 상단 바에서는 개요, 학습, 심층 보기 전환과 노드 간 최단 경로 탐색, 내보내기 기능을 지원합니다.

### 이름만 나뉘어 있고 동일한 Fuse.js 엔진을 쓰는 퍼지 및 시맨틱 검색

상단 검색창 옆에는 퍼지 모드와 시맨틱 모드 토글이 배치되어 있으며 README에는 자연어 질문으로 관련 인증 모듈 등을 의미 기반으로 찾을 수 있다고 소개되어 있습니다. 실제 동작 차이를 확인하기 위해 네 가지 검색어를 두 모드에서 동일하게 실행해 대조했습니다.

*[그림] 검색어 날짜를 입력한 화면이며 일치 노드가 속한 레이어 카드 상단에 1 match 배지가 함께 표시됩니다.*

| 입력 검색어 | 퍼지 모드 결과 | 시맨틱 모드 결과 |
| --- | --- | --- |
| 날짜 | renderTable 29%, util.js 25% | 동일 |
| 검색 Enter | renderTable 68%, app.js 56%, index.html 52%, package.json 27%, util.js 27% | 동일 |
| 서버에서 주문 데이터를 불러오는 곳 | orders.json 31%, renderTable 29%, order.jsp 23%, app.js 23%, index.html 22% | 동일 |
| jsp | order.jsp 100%, util.js 56%, app.js 36%, orders.json 36%, package.json 36% | 동일 |

네 질의 모두 반환 순위와 점수까지 완전히 일치했고 결과 건수 옆 라벨만 fuzzy에서 semantic으로 바뀌었습니다. 대시보드 소스인 `store.ts`를 확인한 결과 현재 두 모드 모두 동일한 퍼지 엔진을 사용한다는 주석이 적혀 있었습니다. 코어 패키지에 임베딩 검색 모듈이 존재하나 UI에는 아직 Fuse.js만 연결된 상태입니다. 띄어쓰기 단위로 이름, 태그, 요약을 OR 매칭하는 방식이라 서버에서 주문 데이터를 불러오는 곳처럼 긴 문장으로 검색하면 실제 호출부인 `app.js` 대신 단어 겹침이 많은 `orders.json`이 1위로 올라오므로 짧은 키워드나 태그 검색 용도로 써야 합니다.

### 중복 레거시 화면을 짚어 주는 가이드 투어와 줄 단위 코드 해설

우측 패널에서 투어 시작을 누르면 단계별로 대상 노드가 속한 레이어를 자동 전개해 하이라이트하고 우측에 아키텍처 설명과 문법 레슨을 띄웁니다. 레거시 현대화 관점에서 특히 유용했던 대목은 2단계였는데, 정적 HTML 프로토타입인 `index.html`과 실제 배포용 JSP 뷰에 동일한 마크업이 중복 존재한다는 사실을 온보딩 첫 단계에서 바로 짚어 주었습니다.

*[그림] 가이드 투어 2단계 화면입니다. UI 레이어 내부의 order.jsp와 index.html 두 노드를 동시에 강조하며 중복 화면 구조를 안내합니다.*

투어 단계를 전환할 때 대상 노드 위치를 계산하는 동안 Locating tour highlight 안내와 함께 화면이 잠시 어두워지며 1.8초 시점 캡처에는 오버레이가 남아 있다가 4초 이내에 해제되었습니다. 상세 패널의 코드 열기 버튼을 누르면 하단에 원본 소스와 줄 단위 해설 창이 나란히 열리고 각 해설 블록에 연결된 투어 단계 배지(예: 투어 4)가 표시되어 학습 흐름이 자연스럽게 이어집니다.

*[그림] app.js의 하단 코드 뷰어 화면입니다. 좌측 원본 코드와 우측 줄 범위별 해설 블록이 대응되며 관련 투어 단계 배지가 함께 부착되어 있습니다.*

### 전역 객체 프로퍼티 함수를 놓치는 tree-sitter 기반 증분 업데이트

최초 분석 이후 `/understand`를 재실행하면 `prepare-incremental.mjs`가 파일별 tree-sitter 구조 지문을 이전 커밋과 대조해 실제 구조가 바뀐 파일만 재분석 대상으로 추립니다. 이 결정적 지문 판별이 구형 코드에서도 정확히 동작하는지 세 가지 가상 커밋을 차례로 만들어 검증했습니다.

```
node skills/understand/prepare-incremental.mjs "$PROJECT_ROOT" "$LAST_COMMIT_HASH"
```

*실행 결과*

```
## 1) 주석만 바꾼 커밋
Incremental plan: SKIP; analyze=0; delete=0; cosmetic=1; ignored=0; generated=0
## 2) 함수를 하나 더한 커밋 (Util.formatAmount = function (n) {…})
Incremental plan: SKIP; analyze=0; delete=0; cosmetic=1; ignored=0; generated=0
## 3) 대조군: 같은 기능을 function 선언으로 더한 커밋 (function formatAmount(n) {…})
Incremental plan: PARTIAL_UPDATE; analyze=1; delete=0; cosmetic=0; ignored=0; generated=0
{'action': 'PARTIAL_UPDATE', 'filesToReanalyze': ['js/util.js'], …}
```

주석만 수정한 첫 커밋을 재분석 없이 건너뛴 동작은 정상입니다. 문제는 두 번째 커밋으로, `util.js`에 신규 헬퍼 함수인 `Util.formatAmount`를 추가했음에도 단순 서식 변경으로 분류되어 재분석 대상에서 누락되었습니다. 증분 지문 생성기가 Phase 2와 동일한 tree-sitter 추출기를 사용하기 때문에 프로퍼티 대입형 함수를 처음부터 0개로 인식했고 함수 하나가 늘어나도 구조 지문이 변하지 않은 것입니다. 대조군으로 동일 로직을 표준 `function` 선언문으로 작성하자 즉시 `PARTIAL_UPDATE` 판정이 내려졌습니다. 따라서 전역 네임스페이스 패턴이 주류인 레거시 저장소에서 `--auto-update`만 믿으면 그래프가 조용히 구버전 상태로 남을 수 있습니다(검증 후 샘플 커밋은 원상 복구함).

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 정적 스크립트와 LLM의 역할 경계가 뚜렷합니다. 파일 목록 수집, 병합, 스키마 검증을 결정적 스크립트가 통제하므로 LLM이 존재하지 않는 파일 경로를 환각하거나 끊어진 엣지를 생성해도 병합 및 검증 단계에서 걸러집니다.
- 파이프라인 방어 장치가 촘촘합니다. 서브에이전트 지침에 대상 소스 코드를 신뢰할 수 없는 외부 데이터로 취급하라고 명시되어 있고, 투어와 코드 해설은 정규화 스크립트를 통과해야만 저장되며 최종 검증 실패 시 대시보드 기동을 차단합니다.
- 대시보드 UI가 신규 인력 온보딩에 최적화되어 있습니다. 상위 레이어에서 개별 파일 의존성으로 들어가는 탐색 구조와 투어 및 줄 단위 해설의 연계가 매끄럽고 한국어 설정 시 그래프 내용부터 인터페이스까지 일관되게 출력됩니다.
- 로컬 뷰어의 루프백 전용 바인딩, 일회용 인증 토큰, 그래프 등록 파일 한정 소스 반환 등 기본 보안 조치가 충실하며 `.ua/` 폴더만 커밋하면 팀원 전체가 API 키 없이 열람할 수 있습니다.

### 아쉬운 점과 한계

- 구형 레거시 웹 코드에서는 결정적 파서가 제 역할을 하지 못합니다. 모듈 import와 프로퍼티 대입형 함수 추출이 모두 0건에 그치고 JSP, HTML, CSS 파서도 없어 핵심 엣지가 전량 LLM 추론에 의존하므로 사람의 사후 검토가 필수입니다.
- 동일한 파서 한계로 인해 `Util.x = function` 패턴으로 추가된 신규 함수를 증분 업데이트가 감지하지 못하고 건너뜁니다.
- 대시보드의 시맨틱 검색 탭이 실제로는 퍼지 검색과 동일한 Fuse.js 엔진을 호출해 서술형 문장으로 질의하면 엉뚱한 파일이 상위에 노출됩니다.
- 분석 대상이 7개 파일뿐이어도 프롬프트 지침 문서만 18만 바이트 이상을 읽어 들여 소형 프로젝트에는 초기 고정 토큰 비용이 과도합니다.
- 초기 전체 스캔 시 자체 설정 파일인 `.ua/config.json`이 분석 대상에 섞여 들어갔으며 한국어 UI 라벨 일부에 이 파일에 정義처럼 한자가 혼입된 오타가 확인되었습니다.

> **주의: 플러그인 설치 전 확인해야 할 훅 동작과 외부 패키지 실행**
>
> 내장 `PostToolUse` 훅은 Bash 명령을 감시하다가 `--auto-update`가 켜진 저장소에서 `git commit`, `merge`, `rebase`가 감지되면 사용자 확인 없이 그래프를 자동 갱신하라는 프롬프트를 주입합니다(기본값은 비활성). 켜 둘 경우 커밋마다 대규모 토큰이 소모될 수 있습니다. 대시보드 빠른 실행 경로는 `npx --yes`로 원격 릴리스 tarball을 즉시 받아 실행하며 원라인 설치 스크립트는 `curl … | bash`로 `~/.understand-anything` 클론 및 에이전트 폴더 심볼릭 링크를 생성합니다. 아울러 README 파일 말미에 일반 렌더링에서는 보이지 않는 HTML 주석 형태의 에이전트 지시문이 포함되어 있으므로 다른 에이전트에 저장소를 읽힐 때 주의해야 합니다.

## 실무 적용 시나리오와 아이디어

### 레거시 현대화 착수 전 신규 투입 인력용 온보딩 교재 생성, 직접 확인

주문 관리 샘플 검증에서 가이드 투어가 정적 HTML과 JSP 뷰의 중복 구조를 즉시 짚어 주었고 `app.js` 연결 패널로 파일 수정 시의 파급 범위를 명확히 보여주었습니다. 실무 대형 저장소에 적용할 때는 `/understand src/main/webapp`처럼 대상 화면 하위 폴더로 범위를 좁히고 `--language ko` 옵션을 준 뒤, LLM이 추론한 전역 스크립트 간 엣지만 시니어 개발자가 한 차례 검수해 팀 온보딩 자료로 배포하는 구상이 현실적입니다.

### 공통 유틸리티 스크립트 참조 빈도 기반 이관 우선순위 산정, 아이디어

생성된 레이어와 노드별 인입 연결 수(fan-in)를 집계하면 가장 많은 화면이 의존하는 핵심 공통 스크립트가 드러납니다(이번 샘플에서는 `util.js`). 화면별 순차 전환 시 공통 모듈을 먼저 선행 이관할지 여부를 결정하는 근거로 쓸 수 있으나, `import` 없는 코드에서는 LLM이 `<script src>`를 읽어 만든 수치이므로 주요 표본은 원본과 대조해야 합니다.

### 지식 그래프 JSON 저장소 커밋 기반 무토큰 팀 공유, 일부 확인

로컬 뷰어 단독 빌드 및 구동까지 직접 검증했습니다. 담당자 한 명이 초기 분석 후 임시 파일을 제외한 `.ua/` 폴더를 저장소에 커밋하면 나머지 기획자나 개발자는 Claude Code나 API 키 없이 뷰어만으로 동일한 대시보드를 탐색할 수 있습니다(문서상 그래프 파일이 10MB를 넘으면 git-lfs 권장).

### 신규 전환 PR 리뷰 시 변경 파급 노드 시각화, 아이디어

이번 검증에서는 실행하지 않았으나 내장 `/understand-diff` 스킬과 대시보드 Diff 토글은 현재 코드 변경이 그래프상 어느 인접 노드까지 영향을 미치는지 표시합니다. 공통 모듈 수정 PR에서 재검증이 필요한 연관 화면을 추리는 용도로 적합하나 레거시 구간은 LLM 추론 누락 가능성을 감안해야 합니다.

## 검토 결론과 권장 시작 방법

Understand-Anything은 대규모 코드베이스의 진입 장벽을 낮추기 위해 정적 파서와 LLM 해설, 인터랙티브 뷰어를 체계적으로 엮어 낸 플러그인입니다. 다만 모듈 시스템 이전의 구형 웹 코드에서는 정적 분석기가 무력화되어 그래프 골격을 LLM이 전담하므로 사람에 의한 관계 검수가 필수이며 증분 갱신 누락에도 유의해야 합니다.

레거시 이관 프로젝트를 앞두고 팀 전체의 코드 이해도를 빠르게 맞춰야 한다면 핵심 화면 하위 디렉터리 하나를 지정해 소규모로 먼저 시험해 보기를 권합니다. 결과 품질이 확인되면 `.ua/` 산출물을 커밋해 팀원들과 로컬 뷰어로 공유하는 방식이 가장 경제적입니다. 아래는 공식 README 기준 설치 및 실행 명령이며 이번 검증에서는 직접 실행하지 않았습니다.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
/plugin marketplace add Egonex-AI/Understand-Anything
/plugin install understand-anything
/understand src/frontend --language ko     # 하위 폴더로 좁혀 시작
/understand-dashboard

# 커밋된 그래프를 LLM 없이 보기
npx https://github.com/Egonex-AI/Understand-Anything/releases/latest/download/understand-anything-viewer.tgz /path/to/project
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, corepack 0.36.0 및 packageManager 고정 pnpm 10.6.2, 헤드리스 캡처용 uv 0.11.32 및 Playwright 1.63.0 |
| 설치 및 단계별 소요 시간 | 512개 패키지 `pnpm install` 21초, 코어 빌드 3초, 단일 에이전트 순차 대행 기준 `/understand` Phase 0~7 약 4분 46초, 대시보드 뷰어 빌드 9.5초 |
| 라이선스 및 스타 | MIT, 스타 95,050개, 포크 8,093개 (2026-12-01), 최신 릴리스 v2.9.8 (2026-11-15) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/understand-anything`, 전체 621MB, node\_modules 556MB, 순수 클론 56MB |
| 데이터 및 작업 위치 | `~/Desktop/Dev/OSS/work/understand-anything`: 샘플 저장소 `legacy-order-admin/` 및 중간 파일 포함 `.ua/` 236KB, `logs/`, `shots/`, `scripts/`, 래퍼 `bin/pnpm` |
| 폴더 밖에 남은 것 | pnpm 10 공용 저장소 `~/Library/pnpm/store/v10` 535MB 신규 생성, `~/.cache/node/corepack/v1/pnpm/10.6.2` 21MB, 기존 캡처용 `~/.cache/uv` 및 `~/Library/Caches/ms-playwright`. 호스트 `~/.claude`, `~/.agents`, `~/.understand-anything*` 경로는 변경 없음 |
| 구동 프로세스 정리 | 잔존 프로세스 없음, 포트 5540 로컬 뷰어 서버는 캡처 직후 PID 종료 후 `lsof -i :5540` 반환 확인 |

```
# 1. 클론과 설치
cd ~/Desktop/Dev/OSS
git clone --depth 1 https://github.com/Egonex-AI/Understand-Anything.git repos/understand-anything
cd repos/understand-anything
corepack pnpm install --frozen-lockfile --filter '!homepage'   # prepare만 실패(pnpm 없음)
printf '#!/bin/sh\nexec corepack pnpm "$@"\n' > ../../work/understand-anything/bin/pnpm
export PATH=~/Desktop/Dev/OSS/work/understand-anything/bin:$PATH
pnpm --filter @understand-anything/core build

# 2. 분석 대상: modern-web-guidance 글의 샘플 + JSP 뷰
cp -R work/modern-web-guidance-src/legacy-order-admin work/understand-anything/
cp work/modern-web-guidance-src/jsp-sample/WEB-INF/views/order.jsp work/understand-anything/legacy-order-admin/WEB-INF/views/
git init && git commit -m "legacy order admin sample"                  # a2c7ffe

# 3. /understand 절차 (SKILL=repos/understand-anything/understand-anything-plugin/skills/understand)
#    Phase 0: .ua/intermediate, .ua/tmp, .ua/config.json {"outputLanguage": "ko"}
node $SKILL/generate-ignore.mjs $PROJECT_ROOT          # Phase 0.5, 이후 .understandignore에 .ua/ 추가
node $SKILL/scan-project.mjs $PROJECT_ROOT .ua/tmp/ua-scan-files.json
node $SKILL/extract-import-map.mjs .ua/tmp/ua-import-map-input.json .ua/tmp/ua-import-map-output.json
#    project-scanner 몫: intermediate/scan-result.json
node $SKILL/compute-batches.mjs $PROJECT_ROOT           # 1 batch
node $SKILL/extract-structure.mjs .ua/tmp/ua-file-analyzer-input-1.json .ua/tmp/ua-file-extract-results-1.json
#    file-analyzer 몫: intermediate/batch-1.json (10 nodes, 15 edges)
python3 $SKILL/merge-batch-graphs.py $PROJECT_ROOT
#    assemble-reviewer 몫: assemble-review.json
node .ua/tmp/ua-arch-analyze.js …                       # architecture-analyzer가 쓴 스크립트 → layers.json
node .ua/tmp/ua-tour-analyze.js …                       # tour-builder가 쓴 스크립트 → tour.json
node $SKILL/normalize-tour.mjs $PROJECT_ROOT
python3 -I scripts/write_lessons.py legacy-order-admin/.ua   # code-lesson-writer 몫 + 정규화
node .ua/tmp/ua-inline-validate.cjs intermediate/assembled-graph.json intermediate/review.json
node $SKILL/build-fingerprints.mjs .ua/intermediate/fingerprint-input.json   # meta.json, .trash-*

# 4. 뷰어
pnpm --filter understand-anything-viewer build
BROWSER=none node understand-anything-plugin/packages/viewer/bin/viewer.mjs ./legacy-order-admin --port 5540 --no-open
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_dashboard.py "http://127.0.0.1:5540/?token=…" work/understand-anything/shots
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_tour.py …
uv run --quiet --with playwright==1.63.0 python -I work/understand-anything/scripts/capture_code.py …
kill <viewer PID>

# 5. 증분 판단 (커밋 3개를 만들어 확인한 뒤 git reset --hard a2c7ffe)
node $SKILL/prepare-incremental.mjs $PROJECT_ROOT a2c7ffe…
```
