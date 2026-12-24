---
name: 2026-12-01-floorplan
description: "원문 글: Floorplan, 레거시 화면을 쉬운 말 지도로. Claude Code나 Codex가 코드베이스를 분석해 파트, 파일, 요청마다 비개발자도 읽을 수 있는 이름과 설명을 붙여 대화형 지도로 생성하는 에이전트 스킬입니다."
metadata:
  type: "article"
  title: "Floorplan, 레거시 화면을 쉬운 말 지도로"
  date: "2026-12-01"
  repo: "haydenschmitty/floorplan"
  tags: ["AI×FE", "코드 이해", "에이전트 스킬", "레거시 현대화"]
  reading_minutes: 30
  byline: "github.com/haydenschmitty/floorplan 읽는 데 30분 v0.11.0 (94f81b4)"
  human_page: "../../site/2026-12-01-floorplan.html"
---

# Floorplan, 레거시 화면을 쉬운 말 지도로

Claude Code나 Codex가 코드베이스를 분석해 파트, 파일, 요청마다 비개발자도 읽을 수 있는 이름과 설명을 붙여 대화형 지도로 생성하는 에이전트 스킬입니다.

## 요약

코딩 에이전트가 코드베이스를 읽고 파트와 파일마다 비개발자도 이해할 수 있는 설명을 붙여 대화형 지도를 생성하는 스킬입니다. import 없는 jQuery 주문 관리 샘플에서는 자동 검출 연결이 0개였으나 실제 동작만 기술하라는 규칙 덕분에 저장 코드가 빠진 입력 폼 같은 빈 껍데기가 지도에 드러났습니다.

**판정: 전체 구조 조감도와 이관 기능 목록 초안 작성에 조건부 권장** 외부 의존성 없는 가벼운 절차로 코드의 실제 동작을 쉬운 말 지도로 남겨 현대화 전 기능 발라내기에 유용합니다. 다만 구형 정적 화면에서는 연결선을 에이전트가 수동 기입해야 하며 함수 단위 상세 독해는 Understand-Anything이 더 적합합니다.

### Floorplan 지도 생성 5단계

1. **scan**: Node 스크립트가 파일, import, API 요청을 스캔해 `scan.json`에 기록합니다.
2. **`architecture.json`**: 에이전트가 기능 파트와 수동 연결선, 주요 흐름, 안내 투어를 작성합니다.
3. **build**: 스크립트가 파트를 배치하고 연결, Health 점검, Screens 경로를 계산합니다.
4. **describe**: 에이전트가 개별 파일마다 쉬운 말 이름과 실제 동작 한 줄 설명을 채웁니다.
5. **open**: 127.0.0.1 루프백 전용 로컬 서버를 띄워 브라우저에 지도를 표시합니다.

### Understand-Anything과 동일한 479줄 레거시 샘플로 두 도구를 맞대어 비교했습니다

기존 Understand-Anything 검증에서는 import가 없는 jQuery 주문 관리 화면을 지식 그래프로 변환했습니다. Floorplan 공식 문서는 Understand-Anything을 대규모 코드의 함수 단위 학습 도구로, Floorplan을 앱 전체 연결 구조와 위험 점검 도구로 구분합니다.

동일한 7개 파일, 479줄 샘플에 Floorplan을 적용해 기능 지도가 더 잘 포착하는 정보와 한계를 기존 기록과 대조했습니다. 전역 설치 대신 스킬 폴더만 작업 디렉터리에 복사해 격리 실행했습니다.

- 0 대 512 패키지: 설치 의존성 수, Floorplan 대 Understand-Anything
- 2.9MB: 복사한 스킬 크기, Understand-Anything 클론은 621MB
- 7개 / 479줄: 두 도구가 동일하게 분석한 주문 관리 샘플 규모

### 비개발자 눈높이의 용어 검사와 실제 동작 기술 원칙을 강제합니다

27KB 분량의 `SKILL.md` 지침과 무의존성 Node 스크립트 8개로 구성되며 레이아웃 엔진과 폰트를 내장해 오프라인에서도 열립니다.

기본 독자를 비개발자로 설정해 파트 요약에 `CDN` 같은 전문 용어가 들어가면 빌드 경고를 띄우고, 이름이 암시하는 예정 기능이 아니라 현재 코드가 실제로 수행하는 동작만 적도록 요구합니다.

*[그림] 생성한 로컬 지도의 첫 화면입니다. 외부 라이브러리 1개를 포함한 파트 6개가 연결선으로 이어지고 우측에 프로젝트 요약이 표시됩니다.*

### 정적 스캔은 0.1초에 끝났으나 모듈 import가 없어 연결 12개를 수동 기입했습니다

`<script src>` 로드와 전역 `Util` 객체만 쓰는 샘플 특성상 스캐너가 찾은 연결은 0개였고 JSP는 기본 제외, 비export 함수는 집계에서 빠졌습니다.

소스 7개를 모두 읽고 `architecture.json`에 파트 6개와 수동 연결, 흐름 2개, 투어 6단계를 직접 작성했으며 읽은 지침 분량은 Understand-Anything의 3분의 1 수준이었습니다.

- 0 개: 스캐너 자동 검출 연결 수, 지도 연결 12개는 에이전트가 작성, 1회
- 58,551 대 184,472 바이트: 읽은 지침 크기, Floorplan 대 Understand-Anything, 1회
- 약 2분 34초: 스캔 시작부터 로컬 지도 서버 구동까지 소요 시간, 1회

### 현재 동작만 적으라는 지침 덕분에 저장 안 되는 폼과 죽은 코드가 드러났습니다

파일별 한 줄 설명을 채우는 단계에서 소스를 다시 대조하자 이름만 보고 지나쳤을 미구현 껍데기들이 설명에 그대로 기록되었습니다. 정적 파서가 아닌 서술 규칙이 이끌어 낸 결과입니다.

*[그림] 파트 내부로 들어가 JSP 사본을 선택한 모습입니다. 우측 노란 상자에 파일별 주의 메모가 표시됩니다.*

- 배송지 입력란과 기본 배송지 저장 체크박스에 실제 저장 코드가 없음
- 엑셀 업로드 진행률 막대는 40%로 고정된 정적 요소임
- `util.js` 헬퍼 10개 중 2개는 호출하는 곳이 없음
- `package.json` 패키지 6개 중 실제 화면은 3개만 외부에서 로드함
- 재로그인 모달은 열기와 닫기만 수행하고 인증 처리를 하지 않음

현대화 착수 전 이관할 기능과 폐기할 껍데기를 가르는 초안으로 유용하며 수동 연결 구간은 원본 대조가 필요합니다.

### 투어와 신호 흐름 애니메이션이 제공되며 로컬 서버 보안도 점검했습니다

127.0.0.1 서버에 접속하면 7단계 안내 투어가 자동 시작되고 Flows 메뉴에서 단계별 신호 이동을 볼 수 있습니다. 누락했던 단계 간 연결선은 빌드 경고가 없어 캡처 중 수동 보완했습니다.

`/api/` 요청의 토큰 검증과 타 Host 차단, 상위 경로 접근 거부를 확인했으며 Ask 창은 호스트 CLI 탐색을 막아 비활성화 상태로 두었습니다.

*[그림] 초기 열람 시 뜨는 투어 1단계 화면이며 대상 파트만 강조 표시됩니다.*

*[그림] 주문 목록 표시 흐름의 3단계 화면이며 관련 파트 두 개만 남고 나머지는 흐려집니다.*

### 정적 화면에서 비활성화된 Health와 Screens는 공식 멀티레포 데모로 확인했습니다

샘플에는 백엔드 엔드포인트와 라우팅 프레임워크가 없어 Health 인증 점검이 `not checked`로 남고 Screens 탭은 생성되지 않았습니다.

네 개 저장소로 구성된 공식 커피 구독 앱 데모 Brewline을 캡처해 하드코딩 시크릿 및 미인증 엔드포인트 검출과 화면부터 외부 결제 서비스까지 14개 카드가 이어지는 Screens 추적을 확인했습니다.

*[그림] 샘플의 Health 패널이며 엔드포인트 인증 점검이 not checked로 표시됩니다.*

*[그림] 공식 데모의 Health 화면이며 비밀 키 노출과 미인증 엔드포인트를 짚어냅니다. 출처: Floorplan 공식 데모*

*[그림] 공식 데모의 Screens 화면이며 선물 페이지부터 결제 및 메일 서비스까지 14개 카드가 이어집니다. 출처: Floorplan 공식 데모*

### 증분 갱신은 export 변경에만 반응하지만 Recent work 보드는 리뷰에 유용합니다

`refresh.mjs`는 파일 해시와 export 기반 서명을 비교하므로 일반 JS 파일 수정은 `edited`로 세지만 설명 재검토 표시는 `export function`을 추가했을 때만 켜졌습니다. JSP와 데이터 파일 수정은 감지하지 못합니다.

반면 커밋별 변경 이유를 적는 `Recent work`는 수정된 카드에 녹색 `Changed` 배지를 띄우고 한 보드에 모아 주어 AI가 수정한 작업 범위를 검토할 때 실용적입니다.

*[그림] 시험 커밋 두 건을 Recent work로 표시한 모습이며 캡처 후 저장소와 지도는 원상 복구했습니다.*

### 검증 결과

**된 것**

- 외부 패키지 설치가 전혀 없고 정적 스캔이 0.1초에 완료됨
- 저장 안 되는 폼과 미처리 로그인 창 등 빈 껍데기가 설명 단계에서 드러남
- 전문 용어 경고와 Health 미점검 항목 표기 등 빌드 피드백이 구체적임

**안 된 것과 아쉬운 점**

- `<script src>` 연결과 JSP 파일은 자동 스캔에서 잡히지 않음
- 증분 갱신의 재검토 표시가 `export` 심벌 변경 시에만 작동함
- 흐름 단계 사이의 실제 연결선 누락을 빌드 시점에 경고하지 않음

### 동일 레거시 샘플 기준 Understand-Anything 대조

**Understand-Anything, 기존 기록**

- 함수 노드 및 줄 범위 상세 해설 29구간 제공
- 개발자 대상 설명, `--language ko` 옵션 지원
- pnpm 패키지 512개 설치, 클론 621MB
- `Util.x = function` 추가 시 증분 갱신 SKIP

**Floorplan, 이번 검증**

- 파트 6개, 연결 12개, 흐름 2개, 투어 6단계
- 비개발자용 쉬운 말 설명, 뷰어 기본 UI는 영어
- 외부 의존성 0개, 스킬 폴더 2.9MB
- `edited`로 집계하나 재검토 표시는 붙지 않음

### 활용 시나리오

- **화면 이관 전에 현재 실제로 동작하는 기능 목록을 뽑을 때** [일부 확인]: 샘플에서 저장 코드가 없는 폼과 미사용 헬퍼가 지도 설명에 걸러졌습니다. 수동 기입한 연결선은 원본 코드와 대조해야 합니다.
- **현대화된 to-be 웹 앱의 화면과 API 연결을 점검할 때** [아이디어]: Next.js나 React Router 앱에서는 화면과 요청, 백엔드 라우트를 자동 연결해 누락된 API를 찾는 데 쓸 수 있으며 직접 실행하지는 않았습니다.
- **기획자나 QA 담당자와 앱 구조도를 공유할 때** [일부 확인]: 로컬 경로와 Ask 창이 제거된 2.1MB 단일 HTML로 내보내져 코드를 읽지 않는 직군에 전달하기 좋으며 실제 배포 공유는 생략했습니다.
- **에이전트가 코드 전체 검색 전에 아키텍처부터 조회하게 할 때** [일부 확인]: `query.mjs`의 `find`와 `path` 동작을 확인했으며 `CLAUDE.local.md`에 사전 조회 메모를 넣는 단계는 실행하지 않았습니다.
- **Understand-Anything과 역할을 나누어 함께 운영할 때** [아이디어]: 상위 기능 조감도는 Floorplan에, 함수 단위 줄별 해설은 Understand-Anything에 맡기는 구성이며 두 폴더가 분리되어 공존 가능할 것으로 추정됩니다.

### 설치 전 확인 사항

- [낮음] 서버 시작 시 `claude`와 `codex`의 `--version`을 실행하며 Ask 사용 시 해당 CLI가 사용자 계정으로 로컬 코드를 읽습니다, 읽기 전용.
- [낮음] 스킬 매니페스트의 `allowed-tools`가 내장 스크립트 8개의 확인 없는 실행을 사전 허용합니다.
- [낮음] 문서상 2분 이상 열람 시 대기자 명단 카드가 1회 표시되나 클릭 전에는 외부 전송이 없고 `FLOORPLAN_NO_PROMPTS=1`로 끌 수 있습니다.
- [낮음] `/graph.json`은 토큰 없이 열람되며 프로젝트 절대 경로를 포함하지만 127.0.0.1 루프백에서만 접근됩니다.

### 시작 명령

현대화된 to-be 저장소나 소규모 화면 폴더 하나를 대상으로 먼저 실행해 보기를 권합니다.

```
# Claude Code 내부 명령 (이번 검증에서는 미실행)
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
# 새 세션에서 지도 생성
Make me a floorplan of this app.
# 코드 수정 후 증분 갱신
Update the floorplan.
```

## 세 줄 요약

- Floorplan은 Claude Code 및 Codex용 플러그인입니다. 정적 스캔과 빌드, 레이아웃 계산은 무의존성 Node 스크립트가 맡고, 앱을 기능 파트로 묶어 이름과 설명을 작성하는 작업은 에이전트가 수행합니다. 결과물은 단일 `floorplan/index.html` 파일이며 127.0.0.1 전용 로컬 서버로 열람합니다.
- Understand-Anything 검증 때 사용한 7개 파일, 479줄 규모 주문 관리 화면에 SKILL.md 절차를 그대로 적용했습니다. 정적 스캐너가 찾은 파일 간 연결이 0개여서 지도의 연결선 12개는 에이전트가 직접 기입했습니다. 읽어야 하는 지침 분량은 Understand-Anything의 약 3분의 1인 58,551바이트였고, 코드가 현재 실제로 수행하는 동작만 적으라는 규칙 덕분에 저장 로직이 없는 배송지 입력란이나 처리 핸들러가 빠진 재로그인 모달 같은 미구현 껍데기가 지도 설명에 명확히 드러났습니다.
- 백엔드 API와 프런트엔드 라우팅 프레임워크를 갖춘 현대적인 웹 앱에서 진가를 발휘합니다. 정적 레거시 화면에서는 Health 점검, Screens 추적, 요청 자동 매칭이 작동하지 않으므로 현대화 프로젝트에서는 to-be 앱 구조도 생성이나 기획 및 QA 공유용 문서로 활용하는 편이 적합합니다.

> **주의: 부분 실행 및 문서 분석 안내**
>
> 격리 폴더 `work/floorplan` 안에서 직접 실행한 범위는 스킬 전체 절차(scan, architecture.json 작성, build, describe, recent, open), 로컬 지도 캡처, 커밋 후 증분 갱신(refresh) 실험, 단일 HTML 내보내기와 CLI 조회입니다. 홈 디렉터리(`~/.claude`)를 변경하는`claude plugin install`, 호스트 CLI 및 계정이 필요한 지도 내 Ask 질의, PRD 기반 blueprint 작성, Codex 실행 경로는 공식 문서와 코드로 정리했습니다. Health와 Screens 기능이 실제 이슈를 검출하는 화면은 공식 호스팅 데모 Brewline을 headless 브라우저로 캡처해 수록했습니다.

앞서 [Understand-Anything 글](2026-12-01-understand-anything.html)에서는 import 문이 전혀 없는 jQuery 주문 관리 화면을 지식 그래프로 변환했습니다. 당시 유사 도구로 짧게 언급했던 Floorplan의 공식 README에는 Floorplan, Archify or Understand Anything? 비교표가 별도로 수록되어 있습니다. 해당 표는 Understand-Anything을 대규모 코드베이스의 함수 단위 학습 도구로, Floorplan을 AI와 함께 만든 앱의 전체 연결 구조와 잠재 위험 점검 도구로 구분합니다.

이에 동일한 레거시 샘플을 대상으로 Floorplan을 실행해 지식 그래프 대신 기능 지도가 더 잘 드러내는 정보와 놓치는 지점, 그리고 분석에 드는 비용을 비교했습니다. Understand-Anything은 재실행하지 않고 기존 검증 기록을 비교 기준으로 삼았습니다.

## 무의존성 Node 스크립트 8개와 에이전트 설명 작성의 분담 구조

Floorplan은 단일 스킬 `skills/floorplan`을 담은 Claude Code 및 Codex 플러그인입니다. 27KB 분량의 SKILL.md가 실행 절차를 안내하고 기계적인 처리는 `scripts/` 아래 Node 스크립트 8개(status, scan, plan, build, describe, refresh, recent, open)가 수행합니다. 외부 npm 의존성이 0개라 별도 패키지 설치가 불필요하며 `package.json`은 `node --test` 실행에만 쓰입니다. 레이아웃 엔진 elkjs와 웹폰트까지 `assets/vendor/`에 내장되어 오프라인에서도 지도가 정상 렌더링됩니다.

| 단계 | 수행 작업 | 담당 주체 |
| --- | --- | --- |
| 1 scan | 저장소 파일, import, 엔드포인트, 웹 요청을 탐색해 `.cache/scan.json`과 요약 생성 | 스크립트 |
| 2~4 | 스캔 요약과 README, 진입점을 읽고 파트, 외부 서비스, 수동 연결, 흐름, 투어를 담은 `architecture.json` 작성 | 에이전트 |
| 5 build | 파일별 파트 배정 및 연결, Health, Screens를 계산해 `graph.json`과 `index.html` 생성 | 스크립트 |
| 6 describe | 파트별 워크시트를 출력하면 에이전트가 개별 파일과 엔드포인트의 이름 및 한 줄 설명 작성 | 스크립트 + 에이전트 |
| 7 recent | 최근 커밋과 변경 내역을 카드에 매핑하면 에이전트가 변경 이유를 `recent-work.json`에 기록 | 스크립트 + 에이전트 |
| 8 open | 127.0.0.1 로컬 서버를 구동하고 브라우저에서 지도 열람 | 스크립트 |

Understand-Anything과의 가장 큰 차이는 목표 독자입니다. 기본 설정인 `audience: "everyone"`은 코드를 직접 읽지 않는 서비스 기획자나 앱 주인을 겨냥합니다. 작성 지침인 `writing-descriptions.md`는 endpoint를 앱이 받을 수 있는 요청으로, middleware를 모든 요청이 거치는 확인으로 풀어 쓰는 용어 치환표를 제공하며, 빌드 스크립트도 파트 이름과 요약에 개발 전문 용어가 포함되면 경고를 출력합니다. 아울러 함수나 UI 이름이 암시하는 예정 기능이 아니라 현재 코드가 실제로 수행하는 동작만 적으라는 원칙을 강제하는데, 이번 레거시 샘플에서 이 규칙이 핵심적인 역할을 했습니다.

검증 버전은 0.11.0(커밋 94f81b4, 2026-11-16), 라이선스는 MIT이며 2026년 10월 27일 공개 이후 GitHub 스타 7,392개를 기록했습니다.

*[그림] 생성된 로컬 지도의 첫 화면입니다. 외부 라이브러리 1개를 포함한 6개 파트가 연결선으로 이어지고 우측 패널에 프로젝트 요약과 파트 목록이 표시됩니다. 로컬 서버 화면을 headless Chromium 라이트 테마로 캡처했습니다.*

## 동일한 7개 파일 레거시 주문 관리 화면 대상 실행 검증

macOS 26.6.2, Apple M5 Pro, Node 22.23.3 환경에서 검증했습니다. 전역 `~/.claude` 오염을 피하기 위해 클론 내부 `skills/floorplan` 폴더를 프로젝트 경로인 `work/floorplan/.claude/skills/floorplan`으로 복사해 배치하고 코딩 에이전트로서 SKILL.md 지침을 순서대로 수행했습니다. 모든 스크립트는 `env -i`와 격리 HOME, 프롬프트 비활성화 변수 `FLOORPLAN_NO_PROMPTS=1`을 적용해 실행했습니다.

분석 대상은 Understand-Anything 검증과 동일한 `index.html`, `js/app.js`, `js/util.js`, `css/style.css`, `data/orders.json`, `package.json` 및 JSP 뷰 `WEB-INF/views/order.jsp` 총 7개 파일(479줄)입니다. 원본 복제 후 `diff -r`로 바이트 일치를 확인한 뒤 git 저장소를 초기화해 기준 커밋(e0d0903)을 생성했습니다.

### 외부 패키지 설치 0개와 공급망 자체 테스트 통과

사전 코드 점검 결과 `package.json`의 scripts 항목은 `test` 하나뿐이며 런타임 의존성이나 훅, MCP 서버 선언이 전혀 없습니다. 공식 README가 안내하는 보안 검증 테스트와 릴리스 체크섬 대조를 클론 폴더에서 직접 실행해 모두 통과했습니다.

```
node --test tests/supply-chain.test.mjs
node tools/checksums.mjs --check .
```

*실행 결과*

```
ok 8 - vendored files are unchanged: the layout engine matches elkjs 0.9.3 on npm byte for byte
ok 9 - checksums tell an exact copy of a release from a changed one
1..9
# tests 9
# pass 9
# fail 0
✓ . matches Floorplan 0.11.0: all 61 files are identical.
```

pnpm 패키지 512개 설치로 621MB를 차지했던 Understand-Anything과 달리 Floorplan은 저장소 클론 16MB와 복사한 스킬 폴더 2.9MB가 전부입니다.

### 0.1초 만에 끝난 정적 스캔과 자동 검출 연결 0건

```
node $SKILL/scripts/scan.mjs legacy-order-admin
```

*실행 결과*

```
Floorplan scan of legacy-order-admin  (0.1s) -> floorplan/.cache/scan.json

REPOS (1)
  .                                             7 files  main@e0d0903a

FILES  code 4 · other 1 · data 1 · config 1
NOT MAPPED  1 config · 1 data · 1 other (the map shows code files; to add a kind, list it in "include" in architecture.json, e.g. "include": ["code", "config"])
CODE   javascript 2 files/183 loc · html 1 files/81 loc · css 1 files/54 loc
…
ENTRYPOINT / DEPLOY CANDIDATES (1)
  js/app.js

IMPORT EDGES  0 file->file resolved, 0 unresolved. Heaviest directory->directory:

HTTP  0 route definitions, 0 call->route matches (cross-file links not visible to imports)
```

정적 스캔 소요 시간은 0.1초였으나 자동 검출된 파일 간 연결은 Understand-Anything 때와 마찬가지로 0건이었습니다. `index.html`이 `<script src>` 태그로 `util.js`와 `app.js`를 순차 로드하고 `app.js`가 전역 객체 `Util`을 참조하는 방식이라 ES 모듈이나 CommonJS import가 없기 때문입니다. `Util.ajax('data/orders.json', …)` 호출 문자열이 존재하지만 대응하는 백엔드 라우트 코드가 없어 API 요청 매칭도 0건으로 집계되었습니다.

세부 집계 방식에는 차이가 있었습니다. `.jsp` 확장자는 지원 언어 목록에 없어 `other`로 분류되며 기본 설정에서는 지도 대상에서 제외(NOT MAPPED)되고 JSON 데이터 파일 역시 제외됩니다. `scan.json` 내 모든 파일의 심벌 정의 수도 0개였는데, tree-sitter로 내부 함수 4개를 추출했던 Understand-Anything과 달리 Floorplan은 모듈 외부로 export된 심벌만 집계해 `app.js`의 일반 함수 4개를 세지 않기 때문입니다.

### 수동 연결 11개를 보완한 architecture.json 작성과 쉬운 말 검사

SKILL.md 지시에 따라 총 16.5KB 분량의 `schema.md`와 `choosing-boundaries.md`, 대상 소스 7개를 모두 읽고 한국어 레이블과 기본 독자층(everyone) 기준으로 `architecture.json`을 작성했습니다. 파트는 주문 관리 화면(`index.html`, JSP, `style.css`), 화면 동작(`app.js`), 공통 도우미(`util.js`), 주문 목록 파일, 프로젝트 정보(`package.json`), 외부 화면 라이브러리 총 6개로 나누고 JSP와 데이터 파일 누락을 막기 위해 `include` 배열에 `config`, `data`, `other`를 명시했습니다. 정적 스캔이 놓친 연결은 `edges`에 11건(`<script src>` 로드 6건, `app.js`의 `Util` 호출 1건, 주문 파일 조회 1건, 외부 라이브러리 3건)을 수동 기입하고 흐름 2개, 투어 6단계, 파일 메모 2건을 추가했습니다.

```
node $SKILL/scripts/build.mjs legacy-order-admin
```

*실행 결과*

```
! 3 warning(s):
  - node "cdn" packages match nothing imported. Known: …
  - node "cdn" hosts match no host called from code
  - plain language: node "cdn" uses developer words: "CDN" in its summary (a fast delivery network for images and files). This map is for everyone, so reword them ("Jargon → plain" in references/writing-descriptions.md).

ASSIGNMENT  7 files (code+config+data+other), 0 unassigned (0.0%)
```

초기 빌드에서는 세 건의 경고가 발생했습니다. 외부 라이브러리 파트에 지정한 `packages`와 `hosts` 필드는 HTML의 `<script src>` URL을 스캔하지 않아 매칭에 실패했고, 요약문에 적은 영문 약어 `CDN`은 비개발자용 쉬운 말 검사기에 걸렸습니다. 미매칭 필드 두 개를 제거하고 요약문을 인터넷 주소에서 그때그때 불러와 사용한다는 표현으로 고치자 경고 없이 빌드가 완료되었습니다.

### 실제 동작만 기술하는 규칙으로 찾아낸 미구현 UI와 죽은 코드

`describe.mjs`를 실행하면 파트별 워크시트와 설명 입력용 JSON 템플릿이 생성되며 이번 샘플에서는 5개 파일, 합산 7,542바이트가 만들어졌습니다. 워크시트에는 파일 상단 주석과 참조 관계가 요약되며 기준 길이를 넘는 파일은 본문 코드 인용이 생략됩니다.

*실행 결과*

```
## index.html  (81 loc, html)
uses: 공통 도우미, 화면 동작, 주문 관리 화면
imported by: nothing (no file imports it, sends it web requests or names it)

## WEB-INF/views/order.jsp  (0 loc, other)
uses: 공통 도우미, 화면 동작, 주문 관리 화면
imported by: nothing (no file imports it, sends it web requests or names it)
```

워크시트의 참조 목록은 에이전트가 수동 기입한 edges에서 파생되었고 기본 생성된 표시 이름도 `"Js app"`, index.html을 가리키는 `"."`, `"Order"`처럼 파일명을 단순 변환한 형태여서 모두 한국어 역할명으로 다시 작성했습니다.

이 단계에서 코드가 현재 실제로 하는 일만 적으라는 지침이 효과를 발휘했습니다. 지침에 맞춰 소스를 재대조하며 설명을 작성하는 과정에서 명칭만 보고 넘어갔을 미구현 요소들이 전부 드러났습니다. 배송지 입력란과 기본 배송지 저장 체크박스에는 저장 이벤트 코드가 없고 엑셀 업로드 진행률 바는 40%로 고정된 정적 마크업입니다. `util.js`에 선언된 `Util.x = function` 형태 헬퍼 10개 중 타임아웃 조회와 에러 래퍼 2개는 호출부가 없으며, `package.json`에 적힌 의존성 6개 중 실제 화면은 3개만 외부 주소에서 직접 불러옵니다. 검색 시 발행하는 `orders:filtered` 커스텀 이벤트 역시 수신 리스너가 없습니다. 정적 분석기가 자동 검출한 결과는 아니지만 작성 규칙이 에이전트의 전수 대조를 유도한 덕분입니다. 재로그인 모달의 동작도 직접 검증했습니다.

```
uv run --with playwright==1.63.0 python -I scripts/check_login_form.py legacy-order-admin/index.html
# 외부 요청은 막고, 대화 상자를 열어 가짜 값을 넣고 로그인 버튼을 누름
```

*실행 결과*

```
before: index.html
after:  index.html?userid=demo&password=dummy-pass
```

폼 제출 핸들러가 연결되어 있지 않아 브라우저 기본 GET 제출이 작동하며 입력한 아이디와 비밀번호가 URL 쿼리스트링에 평문 노출된 채 동일 페이지가 새로고침됩니다. 지도 설명에 재로그인 창은 열기와 닫기만 동작하고 인증 처리는 수행하지 않는다고 명시한 뒤 재빌드하자 `DESCRIPTIONS files 7/7` 완료 상태가 출력되었습니다.

### 최근 작업 기록 생성과 로컬 서버 보안 경계 점검

`recent.mjs`는 초기 커밋 1건을 출력했으며 세션 중 코드 수정이 없었으므로 지침대로 `{ "tasks": [] }`를 기록했습니다. 이어 배정 포트에서 `open.mjs`에 `--no-open` 플래그를 붙여 macOS `open` 브라우저 실행을 막고 서버만 구동했습니다. 서버 시작 시 호스트의 PATH와 `~/.local/bin`에서 `claude`를, `/Applications/Codex.app`에서 `codex`를 찾아 `--version`을 호출하는 동작이 있어 빈 경로를 주입해 외부 CLI 탐색을 차단했습니다.

```
node $SKILL/scripts/open.mjs legacy-order-admin --no-open --port 5700 --engine claude --claude /nonexistent/claude
```

*실행 결과*

```
FLOORPLAN  http://127.0.0.1:5700  (not opened in a browser (--no-open): open the URL yourself)
ASK  needs the Claude Code CLI, which was not found; the map itself works (https://docs.claude.com/en/docs/claude-code)
SERVER  runs in the background, updates open tabs when the map is rebuilt, and stops 2 hours after the last tab closes. Stop it now: node legacy-order-admin/floorplan/serve.mjs --stop
```

초기 스캔부터 로컬 서버 기동까지 총 소요 시간은 약 2분 34초였습니다. 기동 직후 로컬 서버의 접근 제어 동작을 검증했습니다.

*실행 결과*

```
$ curl 127.0.0.1:5700/                         → 200
$ curl 127.0.0.1:5700/api/status               → 403 (토큰 없음)
$ curl -H "Host: evil.example:5700" 127.0.0.1:5700/
unknown host
$ curl "127.0.0.1:5700/%2e%2e/js/app.js"
not found [404]
$ curl 127.0.0.1:5700/ | grep Content-Security-Policy
… content="default-src 'none'; script-src 'sha256-…' 'sha256-…' …
```

질의 실행이나 흐름 저장 등 `/api/` 하위 요청에는 세션 토큰 검증이 걸려 있고 허용되지 않은 Host 헤더 요청과 `floorplan/` 디렉터리 상위 경로 접근은 모두 차단되며 응답 HTML에는 스크립트 해시 기반 CSP가 적용되어 있습니다. 다만 프로젝트 루트 절대 경로(`meta.root`)가 담긴 `/graph.json`은 토큰 없이 조회되는데 127.0.0.1 루프백에만 바인딩되므로 외부 노출 위험은 낮습니다.

### 투어, 파트 상세, 흐름 애니메이션과 미지원 화면 감지 확인

지도를 처음 열면 `Start here` 안내 투어가 자동으로 시작되며 직접 작성한 6단계 뒤에 첫 번째 흐름이 자동 결합되어 총 7단계로 표시됩니다. 하단 Ask 입력창은 호스트 CLI를 차단했으므로 `Unavailable` 상태로 비활성화되었습니다.

*[그림] 초기 진입 시 표시되는 투어 1단계 화면입니다. 현재 설명 중인 파트만 강조 표시됩니다.*

파트 카드를 더블클릭하면 내부 파일 목록으로 진입합니다. 주문 관리 화면 파트에서 JSP 파일을 선택하면 우측 패널에 `annotations`로 기입한 메모와 참조 대상 파트가 나타나지만 언어 분류가 `other`여서 코드 줄 수는 0으로 표시됩니다.

*[그림] 파트 내부로 진입해 JSP 파일을 선택한 화면입니다. 우측 노란색 상자에 파일별 주의 메모가 표시됩니다.*

상단 Flows 메뉴에서 흐름을 선택하면 단계별 카드 사이로 신호 이동 애니메이션이 재생됩니다. 초안 작성 시 도우미 파트와 주문 파일 파트 사이의 연결선 하나를 누락했으나 빌드 단계에서는 별도 경고가 없었습니다(`choosing-boundaries.md` 지침서에만 인접 단계 간 연결 확인이 언급됨). 화면 캡처 중 누락을 발견해 연결선을 추가하고 재빌드하자 열려 있던 브라우저 탭이 자동으로 새로고침되었습니다.

*[그림] 주문 목록이 표에 렌더링되기까지의 흐름 3단계 화면입니다. 관련 파트 두 개만 강조되고 나머지 카드는 흐리게 처리됩니다.*

상단 헤더에 Screens 탭은 생성되지 않았습니다. 화면 자동 감지가 Next.js, React Router, Vue Router 등 프레임워크 라우팅 규약을 파싱하는 방식이라 정적 HTML과 JSP 파일은 화면 단위로 인식하지 못하기 때문입니다.

### 엔드포인트 부재로 인해 건너뛴 Health 자동 보안 점검

Health 패널은 하드코딩된 시크릿, 클라이언트 번들 키 노출, Supabase 테이블 권한, Firebase 보안 규칙, Stripe 웹훅 서명 검증, 미인증 상태 변경 엔드포인트, 미사용 고아 파일, 1,000줄 초과 거대 파일 등 AI 생성 앱의 빈발 결함을 자동 점검합니다. 이번 샘플에서는 `No problems found`가 표시되었으나 하단 `What was checked` 내역을 열면 서버 엔드포인트가 0개여서 인증 누락 점검 자체를 수행하지 못했다고 명시되어 있습니다. 앞서 확인한 평문 쿼리스트링 로그인 폼 역시 정적 HTML 결함이라 Health 점검 범위 밖입니다.

*[그림] 샘플 프로젝트의 Health 패널입니다. 엔드포인트 인증 점검 항목이 not checked로 구분 표시됩니다.*

### 커밋 후 증분 갱신 실험: export 심벌 변경 시에만 재검토 표시 부여

기존 지도가 존재할 때 SKILL.md는 전체 재작성 대신 `refresh.mjs` 실행을 지시합니다. 이 스크립트는 파일별 본문 해시와 서명(export 심벌, 엔드포인트, 문서 주석)을 대조해 서명이 달라진 파일 설명에만 재검토 표시를 붙입니다. Understand-Anything 검증과 동일한 커밋 시나리오에 export 추가 및 JSP 수정 두 건을 더해 비교 실험을 수행하고 매 실험 후 저장소를 원상 복구했습니다.

```
node $SKILL/scripts/refresh.mjs .
```

*실행 결과*

```
## 1) 주석만 바꾼 커밋
  files   +0 new · −0 deleted · 0 moved/renamed (descriptions carried over) · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 2) Util.x = function 으로 헬퍼를 더한 커밋
  files   … · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 3) 대조군: function 선언으로 더한 커밋
  files   … · 1 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
## 4) 대조군 2: export 문으로 더한 커밋
  files   … · 1 edited, 1 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 1 flagged for review
## 5) JSP 사본에만 버튼을 더한 커밋
  files   … · 0 edited, 0 with changed exports/routes
  descriptions: 0 carried over, 0 removed, 0 flagged for review
```

| 시험 커밋 내역 | Understand-Anything, 기존 기록 | Floorplan |
| --- | --- | --- |
| 주석만 수정 | SKIP | 1 edited, 검토 표시 0 |
| `Util.formatAmount = function` 추가 | SKIP, 변경 누락 | 1 edited, 검토 표시 0 |
| `function formatAmount` 내부 추가 | PARTIAL\_UPDATE | 1 edited, 검토 표시 0 |
| `export function formatAmount` 추가 | 미실행 | 1 edited, 검토 표시 1 |
| JSP 사본 단독 수정 | 미실행 | 미감지, 0 edited |

Floorplan은 JS 파일 본문 수정을 `edited` 건수로는 포착하므로 Understand-Anything처럼 아예 건너뛰지는 않습니다. 그러나 설명 재검토 플래그는 export 심벌이 바뀔 때만 켜지므로 전역 네임스페이스 객체에 메서드를 덧붙이는 레거시 코드에서는 신규 함수가 추가되어도 기존 설명이 유효한 것으로 남습니다. 공식 문서에도 함수 본문 내부 수정은 서명 변경으로 치지 않는다고 명시되어 있습니다. 지문 계산 대상이 아닌 JSP, 데이터, 설정 파일은 단독 수정 시 edited 건수에도 잡히지 않으며, 다만 git 로그를 직접 읽는 `recent.mjs` 출력에는 나타나므로 에이전트가 커밋 목록을 보고 수동 보완할 수는 있습니다.

*실행 결과*

```
CHANGED SINCE THE PREVIOUS MAP (…)
  edited   js/util.js  → "공통 도우미 모음" in 공통 도우미

REPO legacy-order-admin
  commits since 2026-12-01:
    dd3eaa4 2026-12-01 add Util.formatAmount
        js/util.js  → "공통 도우미 모음" in 공통 도우미
    b434995 2026-12-01 jsp only: excel button
        WEB-INF/views/order.jsp  → "같은 페이지의 JSP 사본" in 주문 관리 화면
```

사소한 구현 결함도 확인되었습니다. 파일 변경 없이 refresh를 곧바로 실행해도 `(the previous map predates content fingerprints, so edits since then could not be detected; future refreshes will)`라는 오안내가 출력되었는데, `refresh.mjs`가 지문 도입 여부를 `graph.json` 첫 번째 파일 하나로만 판별하는데 이번 샘플의 첫 파일이 지문이 없는 JSP였기 때문입니다.

시험 커밋 두 건을 대상으로 `Recent work` 보드 기능도 검증했습니다. `recent-work.json`에 변경 사유를 기입해 빌드하면 대상 카드에 녹색 `Changed` 배지가 붙고 상단 버튼으로 변경된 카드만 모아 볼 수 있습니다.

*[그림] 시험 커밋 두 건을 Recent work로 표시한 화면입니다. 캡처 완료 후 샘플 저장소와 지도는 초기 상태로 되돌렸습니다.*

### 절대 경로를 제거한 단일 HTML 내보내기와 CLI 그래프 조회

외부 공유용 내보내기 명령을 실행하면 Ask 질의 창과 에디터 열기 링크, 로컬 머신 파일 경로를 모두 제거한 독립 실행형 단일 HTML이 생성됩니다. 에이전트가 코드 탐색 전 지도를 먼저 질의할 때 쓰는 `query.mjs` 명령도 함께 시험했습니다.

```
node floorplan/serve.mjs --export
node floorplan/query.mjs path index.html data/orders.json
```

*실행 결과*

```
Exported the map to ~/Desktop/Dev/OSS/work/floorplan/legacy-order-admin/floorplan/acme-map.html
Includes: the map, flows and the tour, notes. One file that opens in any browser, with no Ask bar.

{
 "found": true,
 "hops": [
  { "from": { "id": "f:index.html", "name": "주문 관리 페이지", … },
    "to": { "id": "f:js/util.js", "name": "공통 도우미 모음", … }, "via": "import" },
  …
```

추출된 단일 HTML 크기는 2.1MB였으며 내부 검색 결과 `/Users/` 로컬 경로 문자열은 0건이었습니다. 응답 CSP에 `connect-src 'none'`이 설정되어 파일 열람 시 외부 네트워크 요청이 원천 차단됩니다.

### 지침 및 입출력 바이트로 측정한 분석 비용 비교

Understand-Anything 검증과 동일한 기준으로 에이전트가 읽고 작성한 바이트 분량과 소요 시간을 집계했습니다.

| 집계 항목 | 측정량 |
| --- | --- |
| 읽은 지침: SKILL.md, schema.md, choosing-boundaries.md, writing-descriptions.md | 58,551바이트 |
| 읽은 대상 소스: 7개 파일, 479줄 | 17,418바이트 |
| 읽은 스크립트 출력: 스캔, 빌드, describe, recent 결과 및 워크시트 5개 | 14,682바이트 |
| 에이전트가 작성한 산출물: architecture.json, descriptions 5개, recent-work.json | 10,229바이트 |
| 총 소요 시간, 스캔 시작부터 지도 서버 구동까지 | 약 2분 34초 |
| 셸 실행 및 파일 읽기 도구 호출 수 | 약 19회, Floorplan 내부 코드 확인 2회 포함 |

읽어야 할 지침(184,472바이트 대비)과 에이전트가 작성한 JSON 분량 모두 Understand-Anything의 약 3분의 1 수준으로 가볍습니다. 단 Understand-Anything은 파일 내부 줄 단위 코드 해설 29개 구간까지 생성하므로 산출물의 상세도가 다르고 별도 세션에서 측정한 시간이므로 단순 참고치로 봐야 합니다. 공식 문서는 파일 150개 초과 저장소의 경우 파트 워크시트 작성을 병렬 서브에이전트에 분할 위임하도록 안내합니다.

## 동일 레거시 샘플 기준 Understand-Anything 대조

|  | Understand-Anything, 기존 기록 | Floorplan, 이번 검증 |
| --- | --- | --- |
| 산출물 구성 | 지식 그래프: 파일 5, 함수 3, 설정 2를 합친 노드 10개, 엣지 15개, 레이어 3개, 투어 6단계, 코드 해설 29구간 | 기능 지도: 외부 1개를 포함한 파트 6개, 파일 7개, 연결 12개, 흐름 2개, 투어 6단계 |
| 스크립트 자동 검출 파일 연결 | 0 | 0 |
| 스크립트 자동 검출 함수 | app.js 4, util.js 0 | 0개, export 심벌만 집계 |
| JSP | 전용 파서 없음, LLM이 노드로 수동 추가 | 기본 제외, `include` 지정 시 0줄 카드로 포함 |
| 설치 규모 | pnpm 패키지 512개, 클론 전체 621MB | 외부 의존성 0개, 스킬 폴더 2.9MB |
| 읽은 지침 및 에이전트 작성량 | 184,472 / 35,192바이트 | 58,551 / 10,229바이트 |
| 설명 문체와 언어 | 개발자 대상 기술 설명, 한국어 출력 옵션 `--language ko` 제공 | 비개발자 대상 쉬운 말, 카드 레이블은 작성 언어 따름, 기본 UI는 영어 |
| 검색 기능 | 퍼지 모드와 시맨틱 모드가 동일한 결과 반환 | 검색창 존재하나 이번 검증에서는 생략 |
| `Util.x = function` 추가 후 증분 갱신 | SKIP | edited 건수로 잡히나 설명 재검토 표시 없음 |
| 로컬 뷰어 보안 | 127.0.0.1 바인딩, 일회성 토큰, 그래프 등록 파일만 서빙 | 127.0.0.1 바인딩, Host 검증, `/api/` 토큰, `floorplan/` 내부 한정, 해시 CSP |

모듈 import가 없는 이 레거시 샘플에서는 두 도구 모두 정적 스캐너가 연결을 하나도 찾지 못해 에이전트가 직접 소스를 읽고 구조를 채웠습니다. 결과물의 정확도는 에이전트의 코드 독해력에 좌우되며 두 도구의 실질적 차이는 에이전트에 요구하는 서술 관점에서 갈립니다.

Understand-Anything은 신규 투입 개발자의 코드 독해를 돕는 데 초점이 맞춰져 있습니다. 개별 함수 노드와 줄 범위별 상세 해설, 투어 단계와 실제 코드 라인의 연동은 Floorplan이 제공하지 않는 깊이입니다. 담당자가 `app.js` 내부 로직을 한 줄씩 파악해야 할 때는 Understand-Anything이 유리합니다.

반면 Floorplan은 현재 시스템이 실제로 수행하는 기능을 발라내는 데 강점이 있습니다. HTML과 JSP 중복 구조는 양쪽 모두 짚어냈으나, 저장되지 않는 배송지 폼, 인증 처리가 빠진 로그인 모달, 호출부 없는 유틸 함수와 미사용 패키지 같은 빈 껍데기는 실제 동작만 기술하라는 Floorplan의 작성 규칙 아래에서 명확히 드러났습니다. 레거시 현대화 착수 시 이관 대상 기능과 폐기 대상을 가르는 초안 작업에 직결되며 지침 분량이 3분의 1로 가볍다는 점도 실용적입니다.

프런트엔드 fetch 호출과 백엔드 라우트의 교차 저장소 자동 매칭, Health 보안 점검, Screens 경로 추적 등 Floorplan 본연의 자동화 기능은 정적 화면 샘플에서는 작동 여지가 없었으므로 공식 멀티레포 데모로 별도 확인했습니다.

## 공식 문서와 호스팅 데모로 확인한 미실행 기능

### 플러그인 정식 설치 명령

공식 README 기준 Claude Code는 마켓플레이스 등록 후 플러그인을 설치하며 Codex는 앱 내 Plugins 메뉴나 `codex plugin` 명령을 사용합니다. 호스트의 `~/.claude`와 `~/.codex` 보호를 위해 두 명령 모두 실행하지 않았습니다.

```
# 이 글에서는 실행하지 않았어요
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
codex plugin marketplace add haydenschmitty/floorplan
codex plugin add floorplan@floorplan
```

### 지도 내 Ask 자연어 질의의 읽기 전용 실행 구조

문서에 따르면 지도 서버는 Ask 질문 수신 시마다 로컬 `claude -p` 프로세스를 구동하며 허용 도구를 파일 읽기 및 검색과 `floorplan/query.mjs`로 제한하고 `--strict-mcp-config` 빈 설정으로 외부 MCP 연결을 차단합니다. Codex 환경에서는 읽기 전용 샌드박스의 `codex exec`를 세션 기록 없이 실행해 관련 카드 보드와 답변을 반환합니다(README에는 2개 저장소에 걸친 선물 구독 흐름을 31초에 추적한 사례 수록). 호스트 로그인 계정을 사용하는 기능이라 실행은 생략했습니다.

### 공식 데모 Brewline으로 확인한 Health 결함 검출과 Screens 추적

4개 저장소로 구성된 커피 구독 서비스 Brewline의 공식 호스팅 데모를 headless Chromium 라이트 테마로 열어 Health와 Screens 동작을 캡처했습니다. 열람 중 github.io 외부로의 네트워크 요청은 발생하지 않았습니다.

*[그림] 공식 데모의 Health 패널입니다. 하드코딩된 비밀 키와 인증 없는 데이터 변경 엔드포인트를 검출하고 항목별 Show on map 및 Fix with Claude 버튼을 제공합니다. 출처: Floorplan 공식 데모, headless 라이트 캡처*

문서상 `Fix with Claude` 버튼을 누르면 대상 파일과 줄 번호를 지정한 수정 프롬프트가 생성되며 실제 비밀 키 문자열 대신 위치와 마스킹된 힌트만 저장됩니다.

*[그림] 공식 데모의 Screens 탭에서 선물 페이지 /gift를 선택한 화면입니다. 프런트엔드 폼과 API 요청, 백엔드 라우트, 데이터베이스를 거쳐 외부 Stripe 및 SendGrid 서비스까지 14개 카드가 순서대로 연결됩니다. 출처: Floorplan 공식 데모, headless 라이트 캡처*

프런트엔드 `fetch` 호출이 백엔드 라우트와 자동 매칭되고 프레임워크 라우팅 규약이 인식되는 현대적 웹 스택에서는 이처럼 전체 호출 사슬이 자동으로 그려집니다.

### PRD 기반 사전 청사진(blueprint)과 무인 CI 실행

코드 작성 전 단계에서는 기획서나 PRD를 바탕으로 에이전트가 `plan.json`에 예정 파일과 엔드포인트, 화면을 정의해 점선 카드 형태의 청사진 지도를 그리고 Health 영역에 미결 설계 질문 목록을 띄울 수 있습니다. 이후 구현 코드가 준비되면 `refresh.mjs --from-code`로 실제 코드 지도로 전환하며 무인 CI 파이프라인 연동법은 `workflow.json`과 `docs/unattended.md`에 안내되어 있습니다(모두 미실행).

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 설치 부담이 전혀 없습니다. 외부 패키지 의존성이 0개이고 스캔은 0.1초에 끝나며 지침 문서도 58KB로 간결합니다. 자체 공급망 검증 테스트와 릴리스 체크섬 확인도 제공됩니다.
- 현재 코드가 실제로 하는 일만 기술하라는 규칙이 레거시 분석에 유효했습니다. 저장 코드가 없는 입력 폼, 수신자 없는 이벤트, 미사용 유틸 함수가 지도 설명 단계에서 자연스럽게 걸러졌습니다.
- 빌드 검증 메시지가 명확합니다. 매칭되지 않는 `packages` 설정이나 전문 용어가 섞인 요약문을 정확히 짚어내고 Health 패널도 점검하지 못한 항목을 투명하게 구분합니다.
- 로컬 서버와 내보내기 파일의 보안 경계가 탄탄합니다. 루프백 바인딩, Host 헤더 검사, API 토큰, 상위 경로 차단, 스크립트 해시 CSP와 내보내기 HTML의 `connect-src 'none'` 및 로컬 경로 완전 제거를 직접 확인했습니다.
- 커밋별 변경 사유를 카드 위에 녹색 배지로 띄우는 Recent work 보드는 에이전트가 수정한 작업 범위를 빠르게 리뷰할 때 유용합니다.

### 아쉬운 점과 한계

- 모듈 import가 없는 레거시 정적 화면에서는 자동 스캐너가 제 역할을 하지 못합니다. `<script src>` 연결을 인식하지 못하고 JSP는 기본 제외 및 0줄 처리되며 export되지 않은 일반 함수도 집계에서 빠집니다.
- 증분 갱신의 재검토 표시가 export 심벌 변경에만 반응합니다. 전역 객체 메서드 추가나 JSP, 데이터, 설정 파일 수정은 놓치며 첫 파일에 지문이 없으면 오안내 문구가 출력됩니다.
- Flows에 정의한 연속 단계 사이에 실제 연결선(edge)이 존재하는지 빌드 스크립트가 검증하지 않습니다.
- 카드 제목과 설명은 에이전트 작성 언어로 표시되지만 뷰어의 버튼과 패널 기본 UI 문구는 영어로 고정되어 있습니다.

> **주의: 설치 및 실행 전 주의사항**
>
> 지도 서버 구동 시 PATH와 `~/.local/bin`의 `claude`, `/Applications/Codex.app`의 `codex`에 `--version`을 실행하며 Ask 기능 사용 시 해당 CLI가 로그인된 사용자 계정으로 로컬 코드를 읽습니다(읽기 전용 모드). 문서상 지도를 2분 이상 열어 두면 1회 표시되는 Floorplan Cloud 대기자 카드의 이메일 자동 입력 버튼은 Claude Code 로그인 이메일을 불러오지만 클릭 전에는 외부 전송이 없으며 응답 상태는 `~/.floorplan/settings.json`에 기록됩니다. `FLOORPLAN_NO_PROMPTS=1` 환경변수로 완전히 끌 수 있으며 이번 검증에서도 비활성화해 `~/.floorplan` 폴더가 생성되지 않았습니다. 스킬 매니페스트의 `allowed-tools`는 내장 스크립트 8개의 무확인 실행을 사전 허용하며 첫 지도 생성 후에는 사용자 동의를 거쳐 `CLAUDE.local.md`에 안내 메모를 추가합니다.

## 실무 적용 시나리오

### 레거시 현대화 착수 전 실제 동작 기능 및 미구현 요소 발라내기, 일부 확인

주문 관리 샘플에서 저장 안 되는 폼, 고정 진행률 바, 미처리 로그인 창, 미사용 헬퍼가 지도 설명에 그대로 기록되었습니다. 실무 레거시 화면 폴더를 지도로 먼저 그린 뒤 각 카드 설명을 to-be 이관 대상과 폐기 대상 분류 초안으로 활용할 수 있습니다. 다만 `<script src>` 기반 연결은 에이전트가 수동 기입한 결과이므로 핵심 경로는 원본 코드와 대조해야 합니다.

### 현대화 완료된 to-be 웹 앱의 화면 및 API 연결 검증, 아이디어

Next.js나 React Router 기반의 to-be 저장소에 적용하면 프런트엔드 화면과 API 요청, 백엔드 라우트를 자동으로 연결합니다. 공식 데모의 Screens 화면처럼 특정 라우트 하위의 전체 호출 사슬을 시각화해 as-is 목록 대비 누락된 API나 미인증 엔드포인트를 점검하는 용도로 활용할 수 있습니다.

### 비개발 직군인 기획자 및 QA와의 단일 파일 구조도 공유, 일부 확인

내보내기 명령으로 로컬 경로와 Ask 창이 제거된 2.1MB 단일 HTML을 생성해 확인했습니다. 비개발자 눈높이의 쉬운 말 설명이 기본 적용되어 있어 별도 문서 가공 없이 기획이나 QA 담당자에게 전달하기 좋으며 실제 팀 배포는 거치지 않았습니다.

### 코딩 에이전트의 코드 탐색 전 아키텍처 사전 조회용 인덱스, 일부 확인

`query.mjs`의 `find`와 `path` 조회 동작을 직접 확인했습니다. 사용자 동의 시 `CLAUDE.local.md`에 코드 전체 검색 전 지도를 먼저 질의하라는 지침을 등록해 대규모 저장소의 에이전트 토큰 소모를 줄이는 구성이며 지침 등록 단계는 실행하지 않았습니다.

### 전체 조감도용 Floorplan과 함수 상세 해설용 Understand-Anything 병행, 아이디어

팀 공통의 상위 기능 지도는 가벼운 Floorplan으로 관리하고 신규 개발자의 코드 라인별 학습은 Understand-Anything에 맡기는 역할 분담입니다. 산출물이 각각 `floorplan/`(자체 git 제외 처리)과 `.ua/` 폴더에 분리 저장되므로 단일 저장소 내 공존이 가능할 것으로 추정됩니다.

## 도입 판단과 권장 대상

Floorplan은 외부 의존성 없는 가벼운 구성과 간결한 지침만으로 현재 앱이 실제로 수행하는 역할을 비개발자도 이해할 수 있는 지도로 정리합니다. 모듈 import가 없는 구형 정적 화면에서는 스캐너가 연결을 찾지 못해 에이전트 독해에 의존하고 증분 갱신도 export 외부 변경에 둔감하지만, 실제 동작만 적게 하는 설명 규칙 덕분에 죽은 UI와 미사용 코드를 솎아 내는 효과가 뚜렷했습니다. 백엔드와 라우팅 프레임워크를 갖춘 현대적 웹 앱에서는 자동 요청 매칭과 Health, Screens 기능까지 온전히 활용할 수 있습니다.

도입 시에는 이관 대상인 소규모 화면 폴더 하나나 현대화된 to-be 저장소에서 먼저 첫 지도를 생성해 보고, 이후 에이전트 작업 리뷰에 Recent work 보드를 결합해 보기를 권합니다.

```
# Claude Code 안에서 (이 글에서는 실행하지 않았어요)
claude plugin marketplace add haydenschmitty/floorplan
claude plugin install floorplan@floorplan
# 새 세션에서
Make me a floorplan of this app.
# 작업을 더 한 뒤
Update the floorplan.
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, 캡처용 uv 0.11.32 및 Playwright 1.63.0(headless Chromium, color\_scheme=light) |
| 설치 및 첫 실행 소요 시간 | 별도 패키지 설치 없음, 스킬 폴더 복사만 수행. 정적 스캔 0.1초, 스캔 시작부터 지도 서버 구동까지 단일 에이전트 순차 실행 기준 약 2분 34초 |
| 라이선스 및 스타 | MIT, 스타 7,392개, 포크 685개 (2026-12-01), 최신 릴리스 floorplan--v0.11.0 (2026-11-18), 검증 커밋 94f81b4 (2026-11-16) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/floorplan` (16MB) |
| 데이터 위치 | `~/Desktop/Dev/OSS/work/floorplan` 총 15MB: 프로젝트 범위 스킬 `.claude/skills/floorplan` 2.9MB, 샘플 `legacy-order-admin/` 및 내부 `floorplan/` 4.3MB(내보낸 `acme-map.html` 포함), `logs/`, `shots/`, `scripts/`, 빈 가짜 HOME `home/` |
| 폴더 밖에 남은 것 | 추가 생성 파일 없음. 기존에 있던 캡처용 `~/.cache/uv`와 `~/Library/Caches/ms-playwright`만 사용했으며 `~/.claude`, `~/.codex`, `~/.floorplan` 경로에는 아무것도 기록하지 않음 |
| 상주 프로세스 | 없음. 포트 5700번 지도 서버는 `serve.mjs --stop`으로 종료 후 `lsof -i :5700-5709`로 포트 반환 확인 |
| 외부 네트워크 요청 | GitHub 저장소 클론 및 메타데이터 조회, 공식 호스팅 데모 페이지인 haydenschmitty.github.io 캡처 외 없음. 샘플 로그인 폼 제출 시험 시에는 외부 네트워크 요청을 전면 차단함 |
| 이미지 출처 | 01, 02, 04, 05, 07, 08번 그림은 이번 실행에서 생성한 로컬 지도를 직접 캡처했으며, demo-health와 demo-screen-gift는 MIT 라이선스 공식 호스팅 데모인 <https://haydenschmitty.github.io/floorplan-demo/> 화면을 라이트 테마로 직접 캡처했습니다. 공식 README 내 다크 테마 이미지인 `docs/images/*.png`는 사용하지 않았습니다 |

```
# 1. 클론, 확인
git clone --depth 1 https://github.com/haydenschmitty/floorplan.git repos/floorplan
node --test tests/supply-chain.test.mjs; node tools/checksums.mjs --check .

# 2. 프로젝트 범위 스킬과 샘플
cp -R repos/floorplan/skills/floorplan work/floorplan/.claude/skills/floorplan
cp -R work/modern-web-guidance-src/legacy-order-admin work/floorplan/
cp work/modern-web-guidance-src/jsp-sample/WEB-INF/views/order.jsp work/floorplan/legacy-order-admin/WEB-INF/views/
git init && git commit -m "legacy order admin sample"            # e0d0903

# 3. 스킬 절차 (fp.sh = env -i, 가짜 HOME, FLOORPLAN_NO_PROMPTS=1로 node $SKILL/scripts/<이름>.mjs 실행)
fp.sh status legacy-order-admin
fp.sh scan legacy-order-admin
#    에이전트 몫: floorplan/architecture.json
fp.sh build legacy-order-admin                # 경고 3개 → 고쳐서 다시
fp.sh describe legacy-order-admin
#    에이전트 몫: floorplan/descriptions/*.json
fp.sh build legacy-order-admin
fp.sh recent legacy-order-admin               # → recent-work.json { "tasks": [] }
fp.sh open legacy-order-admin --no-open --port 5700 --engine claude --claude /nonexistent/claude

# 4. 캡처 (headless, 라이트)
uv run --with playwright==1.63.0 python -I scripts/capture_map.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_map2.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_flow.py http://127.0.0.1:5700/ shots
uv run --with playwright==1.63.0 python -I scripts/capture_demo.py https://haydenschmitty.github.io/floorplan-demo/map.html shots

# 5. 갱신 시험 (커밋 → refresh → git reset --hard e0d0903, 지도 백업 복원)
fp.sh refresh .
fp.sh recent .                                # → recent-work.json, build, capture_recent.py

# 6. 내보내기, 조회, 정리
node floorplan/serve.mjs --export
node floorplan/query.mjs find "주문 목록"; node floorplan/query.mjs path index.html data/orders.json
node floorplan/serve.mjs --stop
```
