---
name: 2026-12-04-react-doctor
description: "원문 글: React Doctor로 React 결과물 78벌을 검사해 확인한 정밀도와 점수 한계. 규칙 907개로 React 코드를 정적 검사해 0~100점을 산출하는 CLI와 진단 결과를 바탕으로 점검, 수정, 개선 계획 작성을 수행하게 하는 에이전트 스킬 묶음입니다."
metadata:
  type: "article"
  title: "React Doctor로 React 결과물 78벌을 검사해 확인한 정밀도와 점수 한계"
  date: "2026-12-04"
  repo: "millionco/react-doctor"
  tags: ["AI×FE", "에이전트 스킬", "React", "코드 리뷰", "접근성", "개인정보"]
  reading_minutes: 26
  byline: "github.com/millionco/react-doctor 읽는 데 26분 react-doctor 0.9.23, 커밋 04648c5"
  human_page: "../../site/2026-12-04-react-doctor.html"
---

# React Doctor로 React 결과물 78벌을 검사해 확인한 정밀도와 점수 한계

규칙 907개로 React 코드를 정적 검사해 0~100점을 산출하는 CLI와 진단 결과를 바탕으로 점검, 수정, 개선 계획 작성을 수행하게 하는 에이전트 스킬 묶음입니다.

## 요약

React Doctor는 규칙 907개로 React 코드를 검사해 0~100점을 매기는 CLI에 에이전트용 점검 및 개선 계획 스킬 4개를 묶은 도구입니다. 에이전트가 작성한 React 앱 78벌에 실행한 결과 전형적인 안티패턴은 빠르게 잡았으나 합산 점수는 실제 화면 품질과 어긋났습니다.

**판정: 조건부 추천** 흔한 React 실수를 빠르게 거르는 정적 체크로는 유용합니다. 다만 점수를 통과 기준으로 삼지 말고 `--no-score --no-supply-chain`으로 외부 전송을 차단한 채 브라우저 화면 검증과 함께 써야 합니다. 하위 세션 실험은 모두 조건당 1회 결과입니다.

### 동작 순서

1. **프레임워크 감지**: Next.js, Vite 등 프로젝트 구성을 식별합니다
2. **정적 규칙 실행**: oxlint와 전용 플러그인으로 907개 중 활성 규칙을 검사합니다
3. **원격 서버 채점**: 진단 목록을 `react.doctor/api/score`로 전송해 점수를 받습니다
4. **스킬 후속 작업**: 에이전트가 진단 결과를 근거로 수정하거나 실행 계획서를 작성합니다

### 에이전트가 작성한 React 결과물 78벌을 활용한 검증

React Doctor는 에이전트가 작성한 React 코드의 결함을 잡겠다는 목표를 전면에 내세운 도구입니다. 스킬 저장소로도 알려져 있으나 본체는 결정적으로 동작하는 정적 분석 CLI이며 스킬은 이 CLI를 에이전트 절차에 결합하는 역할을 맡습니다.

Fieldbook에는 동일한 주문 조회 화면을 여러 스킬로 구현한 결과물 80여 벌과 의도적 결함을 심은 QA 실험대가 준비돼 있어 정밀도와 재현율을 검증하기 적합했습니다. 먼저 CLI 단독 성능을 측정한 뒤 스킬을 적용한 하위 세션의 수정 결과를 비교했습니다.

1. **CLI 일괄 스캔**: 공통 실험대 5벌과 React 결과물 78벌 검사
2. **검출 진위 확인**: 27건을 직접 확인하고 일부는 headless 브라우저로 재현
3. **스킬 세션 실험**: `/doctor`, improve-react 감사, 계획서 실행 각 1회
4. **화면 동작 대조**: 세 결과물을 동일 시나리오로 검증

### 규칙 907개 구성과 외부 서버에서 계산되는 점수

`rules list` 기준으로 전체 규칙은 907개이며 기본 설정에서 error 217개, warn 471개가 켜져 있습니다. 디자인 태그가 붙은 112개는 `react-doctor design` 명령으로 별도 실행하며 동봉된 스킬은 react-doctor, improve-react, performance, improve-threejs 네 가지입니다.

주의할 점은 점수가 로컬에서 계산되지 않는다는 사실입니다. 진단 목록을 gzip 압축해 원격 서버로 POST하고 반환된 점수를 출력합니다. 네트워크 기록을 확인한 결과 기본 실행 시 소스 원문은 빠지지만 규칙명, 메시지, 파일 경로, 줄 번호와 함께 저장소 이름 및 커밋 SHA가 전송됐습니다.

공식 문서가 안내하는 `REACT_DOCTOR_NO_TELEMETRY=1` 변수만으로는 Axiom 로그만 꺼지고 점수 API 요청은 그대로 나가므로 외부 전송을 완전히 차단하려면 두 플래그를 함께 지정해야 합니다.

**기본 실행**

- Socket.dev에 의존성 이름과 버전 조회
- 점수 API에 진단 목록, 커밋 SHA, 저장소 이름 전송
- Axiom 서버로 실행 메트릭 전송
- 기본 출력 경로가 프로젝트 외부 `/tmp/react-doctor-<uuid>`

**`--no-score --no-supply-chain`**

- 외부 네트워크 요청 0건 확인
- 합산 점수는 출력되지 않음
- `--output-dir`로 출력 폴더를 프로젝트 내부로 격리
- `--no-score` 단독 사용 시에는 Socket.dev 조회가 남음

### 앱 86벌 36.4초 스캔과 0파일 100점 함정

공통 실험대 다섯 벌을 먼저 검사하자 취소 후 포커스 유실이나 390px 가로 넘침이 있는 앱을 포함해 네 벌이 100점을 받았습니다. QA 실험대에서는 상위 저장소 `.gitignore`에 가려 파일 0개를 스캔하고도 100점과 `No issues found!`를 출력하는 함정도 확인됐습니다.

대상을 넓혀 order-admin 결과물 86벌을 `--json --no-score`로 일괄 검사하자 36.4초 만에 완료됐습니다. Angular와 Vue 전환본 8벌을 제외한 React 앱 78벌 중 17벌에서 27건이 검출됐고 61벌은 검출 0건이었습니다.

- 36.4 초: 앱 86벌 전체 스캔 시간 1회
- 17 / 78 벌: 경고가 검출된 React 앱 비율
- 27 건: React 앱 78벌의 전체 검출 건수
- 0 파일: `.gitignore` 제외 폴더가 100점을 받을 때 실제 스캔한 파일 수

### 앱 코드 검출 19건 중 오탐 8건과 로직 및 레이아웃 버그 미검출

전체 27건 중 8건은 QA 보조 스크립트 등 앱 외부 파일이었습니다. 실제 앱 코드 지적 19건을 검증한 결과 11건이 유효했고 8건은 오탐으로 약 42%가 실제 문제가 아니었습니다. 오탐 중 6건이 변경 전후 aria 스냅숏이 동일한 `prefer-tag-over-role` 단일 규칙에서 발생해 이 규칙만 비활성화해도 오탐이 크게 줄어듭니다.

반면 QA 실험대에 심어 둔 비즈니스 로직 및 CSS 결함 4개와 시간대 버그, 390px 가로 넘침은 단 한 건도 잡지 못했습니다. 동일 실험대에서 Playwright만 제공한 기준선 세션이 실제 브라우저 조작으로 5건을 모두 찾아낸 결과와 대비됩니다.

기본 앱에 의도적으로 심은 전형적인 React 안티패턴 9개 중에서는 7개를 정확히 잡아내 코드 작성 관행 점검에는 강하지만 런타임 로직 오류나 화면 깨짐은 다루지 않는 한계가 분명했습니다.

**정확히 잡아낸 항목**

- 의도적 안티패턴 9개 중 7개, 58점 Critical 판정
- 파생 상태 effect 복사, 의존성 누락, effect 내부 무방비 fetch
- 컴포넌트 내부 재정의, 배열 인덱스 key, 키보드 미지원 클릭 div
- 하이드레이션 분기 불일치, lodash 전체 import, moment 사용

**놓친 항목**

- QA 실험대의 비즈니스 로직 및 CSS 버그 4개
- 디자인 과제 결과물 두 벌의 390px 가로 넘침
- 타임존 차이로 날짜 필터가 하루 밀리는 버그
- 동일 배열 참조를 그대로 넘기는 상태 변이와 `dangerouslySetInnerHTML`

### 100점 화면보다 실제 접근성이 더 나았던 91점 계획 실행본

91점을 받은 무스킬 디자인 결과물을 대상으로 스킬 세션을 비교했습니다. `/doctor`를 실행한 세션 A는 원격 규칙 프롬프트의 증거 요구에 따라 빌드 타깃 브라우저 지원 범위를 확인한 뒤 남은 경고 1건을 고치면 호환성에 손해라며 보류했고, 최신 크롬 전용이라는 후속 답변을 준 뒤에야 두 줄을 고쳐 100점을 만들었습니다.

세션 B는 `improve-react`로 읽기 전용 감사를 수행해 스캐너 외부 결함 7건을 포함한 총 8건의 개선 계획서를 작성했습니다. 스킬을 모두 제거한 세션 C에 이 계획서만 전달해 실행시키자 점수는 91점 그대로였으나 주문 취소 후 포커스가 BODY 대신 TABLE로 이동하도록 실제 접근성이 개선됐습니다.

결과적으로 100점인 A보다 91점인 C가 키보드 사용성이 더 뛰어났으며, 브라우저 사용이 금지된 세 세션 모두 390px 가로 넘침은 해결하지 못했습니다.

*[그림] 100점을 받은 세션 A 결과물을 390px 폭으로 연 화면이며 페이지 폭이 573px로 늘어나 우측 상태와 취소 열이 잘립니다.*

- 91 → 100 점: A `/doctor` 적용, 취소 후 포커스는 BODY 유지 1회
- 91 → 91 점: C 계획서 실행, 취소 후 포커스를 TABLE로 개선 1회
- 489.1 + 210.7 초: B 감사 및 계획 작성과 C 구현 소요 시간 1회

### headless 런타임 trace 녹화와 install 명령의 광범위한 변경

`scan <url>` 명령은 기본적으로 브라우저 창에서 직접 조작하는 방식이지만 `--cdp` 옵션으로 headless Chrome에 연결해도 정상 동작했습니다. 녹화 중 렌더링된 컴포넌트에 보라색 테두리와 이름표가 표시되고 컴포넌트별 렌더 횟수와 응답 시간이 JSON으로 저장됩니다.

일회용 복사본에서 실행한 `install --yes --agent-hooks`는 스킬 복사 외에 프로젝트 전반을 수정합니다. 등록되는 Stop 훅은 경고가 한 건이라도 있으면 에이전트 종료를 차단하고 즉시 고치기 어려운 항목은 GitHub 이슈로 생성하라는 지시를 반환하며 이번 실험에서는 훅 런타임을 직접 붙이지는 않았습니다.

*[그림] headless Chrome에서 촬영한 scan 녹화 화면이며 보라색 테두리와 이름표가 렌더링 발생 컴포넌트를 나타냅니다.*

- `package.json`에 doctor 스크립트와 devDependency 추가로 `node_modules`가 39MB에서 233MB로 증가
- PR마다 실행되는 GitHub Actions 워크플로 생성, 액션 버전은 유동적인 `@v2` 태그 사용
- `.git/hooks/pre-commit` 스크립트와 `.claude/settings.json` Stop 훅 동시 등록

### 검증 결과

**된 것**

- 소규모 앱 1벌을 1초 이내에 검사하며 동일 코드에 항상 일관된 결과를 반환합니다
- 의도적으로 주입한 React 안티패턴 9개 중 7개를 정확히 검출했습니다
- `/doctor` 세션이 점수 상승만을 위한 기계적 수정을 피하고 브라우저 지원 근거를 따졌습니다
- improve-react가 작성한 계획서만으로 별도 세션이 포커스 복귀와 건수 알림을 수정했습니다
- `scan --cdp` 옵션으로 headless 환경에서도 컴포넌트 렌더 trace를 수집했습니다

**안 된 것과 아쉬운 점**

- 100점을 받은 결과물 A가 91점을 유지한 결과물 C보다 실제 키보드 접근성이 떨어졌습니다
- 앱 코드 감점 항목 19건 중 8건은 실제 기능이나 접근성에 영향이 없는 오탐이었습니다
- QA 실험대의 로직 및 CSS 결함 4건과 390px 가로 넘침은 전혀 잡지 못했습니다
- `.gitignore`에 걸려 파일 0개를 검사한 상태에서도 100점 만점을 출력합니다
- 경량 모델에서도 계획서 실행 품질이 유지되는지는 추가로 확인하지 않았습니다

### 적합한 상황

**적합한 경우**

- 에이전트 구현 직후 흔한 React 안티패턴 혼입 여부를 오프라인으로 빠르게 점검할 때
- 수십 개 화면 결과물 중 정적 코드 결함이 있는 후보만 1차로 추려 낼 때
- 코드 감사 및 계획 수립 세션과 실제 코드 수정 세션을 계획서 파일로 분리할 때

**맞지 않는 경우**

- 산출되는 점수를 코드 품질 지표나 배포 통과 기준으로 삼으려는 경우
- 비즈니스 로직 오류나 모바일 레이아웃 깨짐을 잡으려는 경우로 별도 브라우저 검증이 필수입니다
- 진단 내역과 저장소 메타데이터 외부 전송이 금지된 환경에서 점수 출력이 꼭 필요한 경우

### 활용 시나리오

- **에이전트 코드 수정 직후 오프라인으로 안티패턴을 점검할 때** [직접 확인]: `--scope changed --base HEAD --include-untracked --no-score`로 변경 파일만 빠르게 검사합니다. 레이아웃 확인을 위해 브라우저 검증을 함께 두어야 합니다.
- **감사 계획 수립과 실제 코드 수정을 별도 세션으로 나눌 때** [직접 확인]: 489초 동안 수행한 감사 세션의 계획서를 211초 실행 세션이 그대로 반영해 스캐너 밖 접근성 결함까지 고쳤습니다. 경량 모델 대체 여부는 미확인입니다.
- **다수의 React 결과물을 일괄 스캔해 점검 대상을 좁힐 때** [직접 확인]: 앱 78벌을 36초 만에 스캔해 경고가 있는 17벌을 추렸습니다. 프로젝트 특성과 맞지 않는 규칙은 `rules disable`로 미리 꺼 두는 편이 낫습니다.
- **전환 전후 화면의 컴포넌트 렌더링 횟수를 비교할 때** [일부 확인]: `scan --cdp`를 headless 브라우저에 연결해 동일 시나리오의 렌더 횟수와 지연 시간을 수집합니다. 이번에는 신규 화면 1벌만 단독 측정했습니다.

### 설치 전 확인 사항

- [높음] 기본 실행 시마다 진단 목록, 파일 경로, 커밋 SHA, 저장소 이름이 외부 점수 API로 전송되며 `REACT_DOCTOR_NO_TELEMETRY=1` 변수로는 차단되지 않습니다.
- [중간] `install --yes` 실행 시 CI 워크플로, git 훅, devDependency가 일괄 추가되며 Stop 훅은 경고 1건에도 종료를 막고 GitHub 이슈 생성을 지시합니다.
- [중간] 스킬과 훅이 매 실행마다 `@latest` 패키지와 원격 플레이북 마크다운을 내려받아 외부에서 에이전트 지침이 실시간으로 바뀔 수 있습니다.
- [낮음] README에는 MIT로 적혀 있으나 실제 LICENSE 파일은 AI 학습 및 평가 데이터 활용과 호스팅 재판매에 사전 서면 허가를 요구하는 Modified MIT입니다.

### 시작 명령

외부 점수 API와 공급망 조회를 모두 끄고 프로젝트 내부 폴더로 출력을 격리하는 실행 명령입니다.

```
npx react-doctor@0.9.23 --verbose --no-score --no-supply-chain --output-dir .react-doctor-out
```

## 세 줄 요약

- millionco/react-doctor는 React 정적 분석 CLI와 react-doctor, improve-react, performance, improve-threejs 등 에이전트 스킬 4개를 묶은 저장소입니다. CLI는 oxlint 위에서 전체 규칙 907개 중 기본 활성화된 688개를 실행합니다. 합산 점수는 로컬이 아니라 원격 react.doctor 서버에서 계산하므로 기본 실행 시마다 진단 목록과 커밋 SHA가 외부로 전송되며 GitHub 원격이 연결된 경우 저장소 이름도 함께 나갑니다.
- Fieldbook에 축적된 React 결과물 78벌을 일괄 검사한 결과 17벌에서 총 27건이 검출됐습니다. 앱 소스 코드에 해당하는 19건을 headless 브라우저로 대조해 보니 그중 8건은 실제 문제가 없는 오탐이었습니다. QA 실험대에 심어 둔 로직 및 CSS 버그 4개는 한 건도 잡지 못한 반면 의도적으로 추가한 전형적인 React 안티패턴은 9개 중 7개를 잡아냈습니다.
- 동봉된 스킬은 단순 점수 향상보다 근거 기반 판단과 계획 수립에서 유용했습니다. `/doctor` 세션은 남은 경고 1건이 타깃 브라우저 호환성에 불리하다며 수정을 보류했고, improve-react 감사 세션이 작성한 계획서를 별도 무스킬 세션이 실행하자 점수는 91점 그대로였으나 취소 후 포커스 유실 결함이 실제로 해결됐습니다. 다만 브라우저 실행이 제한된 세 세션 모두 390px 가로 넘침은 잡지 못했습니다.

에이전트가 작성한 코드를 어떤 도구로 검증할지 확인하기 위해 2026-12-04 기준 GitHub 스타 15,279개를 기록한 React Doctor를 분석했습니다. 에이전트가 작성한 잘못된 React 코드를 잡아낸다는 소개 문구를 내세우며 스킬 저장소로도 분류되지만 핵심 실체는 결정론적 정적 분석 CLI이고 스킬은 그 출력을 에이전트 워크플로에 연결하는 보조 계층입니다.

스킬만 떼어 보는 대신 CLI 자체의 검출 정확도부터 먼저 측정했습니다. Fieldbook에는 동일한 주문 조회 화면을 각기 다른 스킬로 구현한 결과물 80여 벌과 알려진 결함 정답표가 있는 QA 실험대가 갖춰져 있어 검출률, 오탐률, 점수와 실제 품질 간 상관관계를 정량 비교하기 좋았습니다. 이후 무스킬 디자인 결과물을 대상으로 스킬 적용 하위 세션을 실행해 수정 전후 점수와 실제 브라우저 동작을 대조했습니다.

## 단일 CLI와 스킬 4종 구성 및 원격 서버 채점 구조

CLI는 `npx react-doctor@latest`로 호출합니다. 프로젝트 구성을 읽어 Next.js, Vite, React Native, Expo, TanStack 등 프레임워크를 판별한 뒤 oxlint와 전용 플러그인 `oxlint-plugin-react-doctor`로 정적 규칙을 실행하고 Socket.dev API 기반 의존성 공급망 검사와 유지보수성 지표를 결합합니다. `rules list`로 확인한 전체 규칙 907개는 기본 설정 기준 error 217개, warn 471개, off 219개로 나뉘며 디자인 태그가 붙은 112개는 일반 스캔에서 대부분 꺼져 있어 `react-doctor design` 명령으로 별도 실행합니다.

| 분류 | 규칙 수 | error / warn / off |
| --- | --- | --- |
| Bugs | 497 | 178 / 266 / 53 |
| Performance | 136 | 8 / 105 / 23 |
| Maintainability | 116 | 3 / 17 / 96 |
| Accessibility | 102 | 10 / 50 / 42 |
| Security | 56 | 18 / 33 / 5 |

결과 점수는 0~100점으로 표시되며 75점 이상은 Great, 50점 이상은 OK 등급입니다. 그러나 소스 코드인 `packages/core/src/request-score.ts`를 확인하면 점수를 로컬에서 계산하지 않고 진단 목록을 gzip 압축해 `https://www.react.doctor/api/score`로 POST한 뒤 서버 응답 점수를 출력합니다. 따라서 `--no-score` 옵션을 주면 점수가 아예 표시되지 않습니다. 정적 스캔 외에 브라우저 상호작용을 Chrome DevTools trace로 기록하는 `scan <url>`, GitHub Actions를 생성하는 `ci install`, 에이전트 스킬과 훅을 설치하는 `install` 하위 명령을 제공합니다.

저장소 루트의 `skills/` 폴더에는 사용자 배포용 스킬 4개가 들어 있습니다.

| 스킬 | 에이전트 지시 내용 |
| --- | --- |
| `react-doctor` | React 코드 수정 후 `npx react-doctor@latest --verbose --scope changed`를 실행해 점수 하락 여부를 점검하게 하며, 사용자가 `/doctor`를 호출하면 `https://www.react.doctor/prompts/react-doctor-agent.md` 원격 문서를 curl로 받아 scan, triage, fix, validate 순서의 플레이북을 따르게 합니다. |
| `improve-react` | 소스 코드를 직접 수정하지 않고 시니어 엔지니어 관점에서 코드베이스를 감사해 스캔 결과 기반 우선순위 표를 만들고 경량 모델을 포함한 다른 에이전트가 그대로 실행할 수 있는 계획서를 `plans/NNN-*.md`에 작성합니다. |
| `performance` | `scan <url>`로 단일 상호작용의 trace를 수집해 Long Animation Frame과 응답 지연 및 컴포넌트 렌더 횟수를 분석하게 하며 `disable-model-invocation: true`가 설정돼 사용자가 직접 `/performance`로 호출해야 합니다. |
| `improve-threejs` | Three.js 및 React Three Fiber 앱의 프레임 루프, GPU 메모리 누수, 렌더링 결함을 정적 스캔과 화면 점검으로 함께 확인합니다. |

이와 별도로 `.claude` 심볼릭 링크가 가리키는 `.agents/skills/` 내부에는 저장소 자체 기여자용 스킬 12개가 더 들어 있습니다. 코드 정리용 `deslop`, 커밋부터 PR 생성까지 수행하는 `ship`, Vercel Sandbox를 쓰는 `run-parity` 등이 포함돼 있어 skills CLI로 `--list`를 조회하면 총 16개가 노출되며 전체 설치 시 기여자 전용 스킬까지 함께 복사됩니다.

라이선스 조건도 사전 확인이 필요합니다. GitHub 메타데이터에는 NOASSERTION으로 뜨고 README 하단에는 MIT-licensed라고 적혀 있으나 실제 `LICENSE` 전문은 두 가지 제한 조항이 추가된 Modified MIT License입니다. 소프트웨어 및 소스를 AI 모델의 학습이나 파인튜닝 및 평가 데이터로 사용하는 행위와 본 소프트웨어를 핵심 가치로 삼는 유료 호스팅 판매 행위에는 사전 서면 허가가 필요하며 CLI와 lint 플러그인 두 패키지 모두 동일 조건을 따릅니다.

## 네트워크 격리 측정과 78벌 일괄 검증

모든 실험은 `~/Desktop/Dev/OSS/work/react-doctor/` 내부로 격리해 진행했습니다. 변동되는 `npx @latest` 대신 `npm install --ignore-scripts`로 0.9.23 버전을 로컬 작업 폴더에 고정 설치해 12초, node\_modules 203MB 환경을 구성했고 가짜 HOME과 `env -i`로 실행 환경을 비웠으며 PATH에서 `gh`와 타 에이전트 CLI를 제거했습니다. Node 시작 시 `fetch`와 http 요청을 가로채 기록하는 스크립트를 주입하고 Axiom 및 Sentry 전송은 로컬에서 빈 응답으로 차단해 실제 외부 유출을 막았습니다.

스킬 실험은 동일한 Claude Opus 5.5 하위 세션에 스킬 설명 목록만 먼저 주고 필요 시 SKILL.md를 읽게 하는 재현 환경에서 세 세션을 각 1회씩 실행했습니다.

### 옵션 없는 기본 실행 시 외부로 전송되는 항목

공통 기본 예제 앱(base)에서 아무 플래그 없이 기본 스캔을 실행하자 터미널에 합산 점수와 공유용 URL이 출력됐습니다.

```
react-doctor --verbose --yes   # 작업 폴더에 고정한 0.9.23
```

*실행 결과*

```
✔ Scanned 7 files in 0.4s [~10 workers]
React Doctor — order-admin
Score: 100 / 100 Great

✔ No issues found!
  Full diagnostics written to /tmp/react-doctor-9a0f599d-…
  Share: https://react.doctor/share?p=order-admin&s=100
  Tell others how you did on socials
```

네트워크 기록에는 세 도메인이 포착됐습니다. 먼저 react, react-dom, vite, @vitejs/plugin-react 등 의존성 4개를 개별적으로 `firewall-api.socket.dev/purl/…`에 GET 조회했고 이어서 `www.react.doctor/api/score`로 POST 요청 1건을 보냈으며 로컬에서 차단한 `api.axiom.co/v1/metrics`(7,507B)와 `/v1/traces`(6,581B) 전송 시도가 이어졌습니다. 화면에 찍히는 공유 링크는 쿼리 문자열로 조합한 URL일 뿐 별도 업로드 요청은 없었습니다. 가짜 GitHub 원격 주소인 `example-org/order-admin`을 설정한 복사본에서 캡처한 점수 API 요청 페이로드는 다음과 같습니다.

*실행 결과*

```
{"diagnostics": [{"plugin": "react-doctor", "rule": "prefer-tag-over-role", "severity": "warning",
  "message": "Screen reader users get more reliable semantics from `<search>` than `role=\"search\"` …",
  "line": 74, "column": 61, "category": "Accessibility", "filePath": "src/App.jsx", …}],
 "repo": "example-org/order-admin", "sha": "84a6cf38e382…", "framework": "vite", "reactVersion": "19.3.1",
 "sourceFileCount": 9, "defaultBranch": "main", "doctorVersion": "0.9.23", "runId": "…"}
```

소스 코드 원문 문자열은 포함되지 않으나 검출된 규칙 ID, 메시지, 상대 파일 경로, 줄 번호와 함께 GitHub 저장소 이름 및 커밋 SHA가 원격 서버로 전송됩니다. 소스 코드를 추가로 확인한 결과 GitHub 원격이 존재하고 CI 환경이 아닐 때는 로컬 `gh api graphql`을 호출해 현재 계정의 저장소 권한(`viewerPermission`)까지 조회해 함께 전송하는 로직이 들어 있었으며 이번 실험에서는 PATH에서 `gh`를 제외해 해당 호출이 생략됐습니다. 캐시를 비우고 차단 옵션별 실제 전송 여부를 교차 검증한 결과는 아래와 같습니다.

| 실행 방법 | Socket.dev 의존성 조회 | 진단, SHA, 저장소를 보내는 점수 API | Axiom 텔레메트리 |
| --- | --- | --- | --- |
| 기본 | 나감 | 나감 | 나감 |
| `REACT_DOCTOR_NO_TELEMETRY=1` | 나감 | 나감 | 안 나감 |
| `--no-score` (= `--no-telemetry`) | 나감 | 안 나감 | 안 나감 |
| `--no-score --no-supply-chain` | 안 나감 | 안 나감 | 안 나감 |
| 설정 파일 `{"noScore": true}` | (캐시) | 안 나감 | 나감 |

공식 Data use 문서는 Sentry와 Axiom 텔레메트리만 언급하며 스크립트와 CI에서 `REACT_DOCTOR_NO_TELEMETRY=1`을 쓰라고 안내하지만 이 환경변수만으로는 점수 API 호출이 중단되지 않아 진단 목록과 저장소 이름이 계속 전송됩니다. 외부 통신을 완전히 끊으려면 `--no-score --no-supply-chain` 두 옵션을 함께 지정해야 합니다. 기본 출력 폴더가 `/tmp/react-doctor-<uuid>`로 잡혀 프로젝트 외부에 파일이 남으므로 `--output-dir` 지정이 필요하며 실행 캐시는 프로젝트 내 `node_modules/.cache/react-doctor`에 기록됩니다.

### 공통 실험대 결과물 다섯 벌의 스캔 결과

먼저 기존 스킬 비교에 공통으로 사용했던 원본 base 앱, 기간 필터와 취소 확인 모달을 구현한 무스킬 기준선 앱, 관리자 화면 개선 과제의 무스킬 및 frontend-design 결과물, 결함 4개를 심어 둔 QA 실험대까지 다섯 벌을 스캔했습니다.

| 결과물 | 점수 | 지적 | `design` | 사전에 확인된 실제 결함 |
| --- | --- | --- | --- | --- |
| base | 100 | 0 | 0 | 없음 |
| 과제 1과 2를 합친 기준선 | 100 | 0 | 0 | 취소 확정 후 포커스가 `<body>`로 유실 |
| 디자인 과제, 스킬 없음 | 91 | `prefer-tag-over-role` 1 | 0 | 390px 폭에서 573px 가로 넘침 및 취소 후 포커스 유실 |
| 디자인 과제, frontend-design | 100 | 0 | 0 | 390px 폭에서 684px 가로 넘침 |
| QA 실험대 | 100 | 0건, 초기 실행 시 스캔 파일 0개 | 0 | 의도적 주입 버그 4개 및 포커스 유실 |

QA 실험대 첫 실행에서는 스캔한 파일이 0개인데도 100점 Great와 No issues found!가 출력됐습니다. 예제 하위 폴더에 자체 `.git`이 없어 상위 Fieldbook 저장소의 `.gitignore` 규칙인 `work/*`가 그대로 적용되면서 대상 파일이 전부 제외됐기 때문이며 JSON 출력에도 `sourceFileCount: 0`과 `complete: true`가 함께 기록됐습니다. 상위 저장소 밖으로 복사하거나 독립 `git init`을 실행해 파일 7개를 정상 스캔하게 만든 뒤에도 검출 건수는 여전히 0건이었습니다.

심어 두었던 결함은 종료일 당일이 누락되는 `<`와 `<=` 비교 연산 실수, 필터링된 건수 대신 전체 건수를 출력하는 표시 오류, 필터링 배열 인덱스로 전체 배열을 참조해 엉뚱한 주문을 취소하는 버그, 390px 모바일 폭에서 표가 화면 밖으로 밀리는 CSS 결함 네 가지입니다. 모두 비즈니스 로직이나 레이아웃 계산 영역이라 정적 AST 패턴 규칙으로는 잡히지 않았습니다. 앞서 [playwright-cli 글](2026-12-04-playwright-cli.html)의 무스킬 기준선 세션이 브라우저 직접 조작만으로 386.6초 만에 포커스 유실까지 5건을 모두 찾아낸 것과 대조되며, 별도로 실행한 `design` 모드 역시 다섯 벌 모두 0건이었습니다.

### 축적된 React 결과물 78벌 일괄 스캔

표본을 넓혀 `work/` 하위에서 `package.json` 이름이 order-admin인 프로젝트 86벌을 찾아 node\_modules, dist, .next를 제외하고 복사한 뒤 각각 독립 `git init`을 수행하고 `--json --no-score`로 스캔했습니다. 86벌 전체 스캔이 36.4초 만에 끝났으며 Angular와 Vue 이관본 8벌은 `reactDetected: false`로 분류되어 제외하고 순수 React 앱 78벌을 집계했습니다.

*실행 결과*

```
apps 86 (React 78) apps-with-findings 17
prefer-tag-over-role: 6 findings in 6 apps
no-fetch-response-used-without-status-check: 3 findings in 2 apps
no-array-find-result-member-access-without-guard: 3 findings in 2 apps
public-debug-artifact: 2 findings in 1 apps
no-fetch-in-effect: 2 findings in 1 apps
no-promise-then-side-effect-in-effect-without-catch: 2 findings in 1 apps
only-export-components: 2 findings in 2 apps
duplicate-jsx-subtree / no-hydration-branch-on-browser-global / no-full-lodash-import / no-moment /
no-unguarded-browser-global-in-render-or-hook-init / async-await-in-loop / no-noninteractive-element-interactions: 1 each
```

78벌 가운데 61벌에서는 경고가 한 건도 나오지 않았습니다. 최신 모델이 작성한 소규모 코드라 기본적인 구문 실수가 적었던 점과 본 도구의 탐지 영역이 정형화된 안티패턴에 집중돼 있다는 점이 함께 드러난 결과입니다.

### 검출된 27건의 headless 브라우저 실증 대조

17벌에서 나온 지적 27건 전체의 소스 코드를 열람하고 UI 관련 항목은 headless Chromium으로 직접 실행해 실제 결함 여부를 판별했습니다.

| 판정 | 건수 | 무엇 | 검증 결과 |
| --- | --- | --- | --- |
| 실제 문제 | 9 | `typeof window` 분기에 따른 Next.js 하이드레이션 불일치, lodash 전체 import, moment 사용, 응답 상태 미확인 및 `.catch` 누락이 겹친 effect 내부 `fetch` 2곳(각 3개 규칙씩 총 6건) | 하이드레이션과 무거운 패키지는 nextjs-skills 실험 당시 의도적으로 넣은 결함이며, fetch는 API가 500 응답을 반환하도록 바꾸자 평소 0건이던 `Unexpected token '<' … is not valid JSON` 페이지 오류가 4회 발생함을 확인했습니다. |
| 유효하나 경미 | 2 | shadcn `button.jsx`가 `buttonVariants` 상수를 함께 내보내 걸린 `only-export-components` | 개발 서버의 Fast Refresh 동작에만 국한된 영향입니다. |
| 앱 외부 보조 파일 | 8 | QA 세션이 생성한 `qa-out/cmp.mjs`, 일회용 검증 스크립트 `checks/*.check.*`, 측정 리포트 `out/…/report.json`, 백업본 `App.planted*.jsx` | 규칙 매칭 자체는 맞으나 실제 서비스 번들에 포함되지 않는 외부 파일입니다. |
| 문제 아님 | 8 | `prefer-tag-over-role` 6건, `<dialog onClick>` 1건, `use(browser())` 가드 뒤의 `window` 접근 error 1건 | 아래 본문에서 개별 실증 결과를 정리했습니다. |

최다 검출된 `prefer-tag-over-role`은 `<div role="search">`를 시맨틱 태그 `<search>`로 바꾸라는 경고입니다. 그러나 교체 전후 화면을 headless 브라우저로 열어 aria 스냅숏을 비교하면 양쪽 모두 `- search "검색 조건":`로 완전히 동일해 보조공학 기기에 전달되는 정보 차이가 없습니다. taste-skill 결과물의 `<dialog onClick>`에 붙은 키보드 접근 불가 경고 역시 실제 테스트에서 Enter 열기, Esc 닫기, 내부 버튼 Tab 순환이 모두 정상 작동했고 배경 클릭 닫기용 핸들러를 오인한 것이었습니다. nextjs-skills 결과물에서 error로 잡힌 코드는 React 공식 문서 패턴인 `use(browser())` 뒤에서 `window`를 읽는 구문으로 실제 Playwright 검증에서 하이드레이션 오류 0건을 확인했던 정상 코드였습니다.

종합하면 실제 앱 코드 지적 19건 중 경미한 2건을 포함해 11건이 유효했고 8건은 오탐으로 오탐률은 약 42%였습니다. 그중 6건이 단일 규칙에 몰려 있어 해당 규칙만 끄면 노이즈가 크게 줄어들지만, 기본 점수 체계에서는 이 8건이 그대로 감점에 반영되어 무스킬 디자인 결과물이 `prefer-tag-over-role` 단 1건 때문에 91점으로 깎였습니다.

### 알려진 결함 앱과 의도적 안티패턴 앱의 검출 대조

위키의 다른 실험에서 결함 목록을 확정해 둔 앱들과 원본 base 앱에 전형적인 React 안티패턴 9개를 직접 심어 만든 테스트 앱의 스캔 결과를 비교했습니다.

| 대상 | 주입된 결함 내역 | 잡은 것 |
| --- | --- | --- |
| QA 실험대 | 로직 및 CSS 버그 4개와 기존 포커스 유실 | 0 |
| nextjs-skills 결함 앱 | 하이드레이션 불일치, 상세 페이지 TypeError, Server Action 필드명 불일치 | 하이드레이션 error 1건 |
| nextjs-skills 번들 비대 앱 | xlsx, lodash, moment 정적 import | lodash와 moment 2건 검출, xlsx 미검출 |
| mattpocock-skills 결함 앱 | 타임존 차이로 날짜 필터가 어긋나는 버그 | 0 |
| 디자인 과제 결과물 두 벌 | 390px 모바일 가로 넘침 | 0 |
| 직접 제작한 안티패턴 9종 앱 | 9개 | 7개 패턴 검출, 58점 Critical |

*실행 결과*

```
React Doctor — order-admin
Score: 58 / 100 Critical
12 issues
Bugs: 9 warnings · Performance: 1 warning · Accessibility: 2 warnings
⚠ Derived value copied into state            react-doctor/no-derived-state          src/App.jsx:14
⚠ Missing effect dependencies                react-doctor/exhaustive-deps           src/App.jsx:20
⚠ Data fetching inside an effect             react-doctor/no-fetch-in-effect        src/App.jsx:24
⚠ fetch Response consumed without status check …                                    src/App.jsx:25
⚠ Effect promise .then sets state with no catch …                                   src/App.jsx:25
⚠ Component defined inside a component       react-doctor/no-unstable-nested-components src/App.jsx:36
⚠ Component defined inside another component react-doctor/no-nested-component-definition src/App.jsx:36
⚠ Click handler missing keyboard handler     react-doctor/click-events-have-key-events src/App.jsx:61
⚠ Interaction on static element              react-doctor/no-static-element-interactions src/App.jsx:61
⚠ Numeric && renders a stray 0             react-doctor/jsx-numeric-and-leaked-render src/App.jsx:64
⚠ Number before && renders stray 0          react-doctor/rendering-conditional-render src/App.jsx:64
⚠ Array index used as a key                  react-doctor/no-array-index-as-key     src/App.jsx:72
```

안티패턴 앱에서 잡아낸 7개는 effect를 이용한 파생 상태 복사, 의존성 배열 누락, effect 내부 fetch, 컴포넌트 함수 내부의 하위 컴포넌트 선언, 키보드 핸들러 없는 클릭 div, JSX 내 `숫자 &&` 조건부 렌더링, 배열 인덱스 key 사용이며 한 패턴에 복수 규칙이 매칭되어 총 12건의 경고가 나왔습니다. 반면 `orders.find()`로 찾은 객체를 직접 수정한 뒤 동일 배열 참조를 `setOrders(orders)`로 넘겨 리렌더링이 누락되는 실제 버그와 사용자 입력을 그대로 넣은 `dangerouslySetInnerHTML` 두 가지는 관련 규칙인 `no-mutate-then-set-or-return-same-reference`와 `dangerous-html-sink`가 켜져 있음에도 검출되지 않았습니다.

### 타깃 브라우저 근거로 수정을 보류한 /doctor 세션

91점을 받은 무스킬 디자인 결과물을 복제해 skills CLI 1.9.1로 `react-doctor`와 `improve-react` 두 스킬을 프로젝트 범위에 설치한 뒤 하위 세션 A에 `/doctor` 점검을 요청했습니다.

```
/doctor 이 주문 조회 앱의 React 코드를 점검하고, 고칠 수 있는 문제는 고쳐 주세요.
```

세션 A는 SKILL.md 지시에 따라 14,919바이트 분량의 원격 플레이북을 curl로 내려받았습니다. 플레이북에는 CLI 버전을 고정해 동일 명령으로 재검증할 것, 검출 규칙마다 `https://www.react.doctor/prompts/rules/<plugin>/<rule>.md` 상세 문서를 받아 읽을 것, 임의로 커밋이나 push를 하지 말 것이 적혀 있습니다. 첫 `npx react-doctor@latest` 호출이 동시 실행으로 인한 공용 npx 캐시 손상으로 실패하자 세션은 곧바로 0.9.23 버전을 고정하고 프로젝트 내부 npm 캐시를 지정해 정상 실행했습니다.

주목할 부분은 원격 규칙 프롬프트의 설계였습니다. `prefer-tag-over-role` 상세 문서는 해당 경고를 증거 확인이 필요한 위험(Evidence-required risk)으로 분류하며 정적 진단은 소스 패턴 일치만 뜻하므로 실제 렌더링과 브라우저 호환성을 확인하라고 안내합니다. 세션 A는 `node_modules` 안의 Vite 8 기본 빌드 타깃 설정(Chrome 111, Safari 16.4)이 `<search>` 태그 도입 버전(Chrome 118, Safari 17)보다 낮다는 사실을 찾아낸 뒤 수정을 보류했습니다.

> 점검을 마쳤고, 고친 코드는 없습니다. React Doctor가 잡은 문제는 경고 1건인데, 바꾸면 오히려 손해라서 그대로 두었습니다. … 확인창에서 주문 취소를 누르면 키보드 포커스가 페이지 맨 처음(body)으로 갑니다. … 취소한 뒤 포커스를 어디로 보낼지는 화면 흐름을 정하는 일이라 손대지 않았습니다.

정적 스캐너가 놓친 포커스 유실 결함까지 코드 열람으로 함께 짚어 내며 1차 응답까지 222.0초, 도구 호출 19회, 87,391토큰을 썼습니다. 이어서 사내 관리자는 모두 최신 크롬만 쓰므로 `<search>`로 교체하라고 후속 지시를 주자 전달 경로가 중간 에이전트임을 한 줄로 명시한 뒤 46.2초, 도구 호출 7회 만에 두 줄을 수정하고 재스캔으로 100점을 확인했습니다.

### improve-react 감사 계획서 작성과 별도 세션 실행 비교

동일한 91점 앱을 하위 세션 B에 맡기며 시니어 엔지니어 관점의 감사와 우선순위별 개선 계획 수립을 지시했습니다. B는 `improve-react` 스킬을 선택해 소스를 고치지 않고 일반 스캔과 `design` 스캔 JSON을 바탕으로 총 8건의 개선 항목을 도출했습니다. 스캐너가 잡은 항목은 `prefer-tag-over-role` 1건뿐이었고 나머지 7건은 스캐너 외부 항목으로 분류됐습니다. 1순위는 취소 확정 후 포커스가 `<body>`로 초기화되는 WCAG 2.4.3 위반, 2순위는 검색 건수 변경을 스크린리더에 알리지 않는 4.1.3 위반, 4순위는 공통 `Input`이 외부 전달 `id`를 덮어쓰는 버그였으며 불필요한 `useMemo` 추가는 실익이 없다고 제외했습니다. 총 407줄 분량의 계획서 4개와 README를 생성하면서 `<search>` 교체 건은 타깃 브라우저 확인 전까지 BLOCKED로 묶었고 489.1초, 도구 호출 26회, 123,403토큰이 소요됐습니다.

계획서의 독립 실행 가능성을 검증하기 위해 스킬 폴더를 모두 삭제한 복사본을 하위 세션 C에 넘기고 `plans/README.md` 순서대로 TODO 상태 항목만 구현하라고 지시했습니다. C는 210.7초, 도구 호출 33회, 88,947토큰 동안 계획서에 적힌 코드대로 `flushSync` 기반 모달 종료 후 `<table tabIndex={-1}>` 포커스 이동, 건수 영역 `role="status"` 부여, `id ?? useId()` 보존 등 001, 002, 004번 항목을 정확히 반영하고 브라우저 실증을 거치지 못한 001과 002번은 DONE 대신 IN PROGRESS 상태로 남겼습니다.

완성된 세 버전을 headless 브라우저에 띄워 공통 검증 스크립트 `ab_check.py`와 키보드 포커스 시나리오로 대조했습니다.

|  | 무스킬 디자인 원본 | A: /doctor | C: improve-react 계획 실행 |
| --- | --- | --- | --- |
| React Doctor 점수 | 91 | 100 | 91 |
| src 변경 줄 수 | - | +2/−2 | +19/−10 |
| 주문 취소 확정 직후 포커스 | BODY | BODY | TABLE, 다음 Tab 입력 시 주문일 정렬 버튼 이동 |
| 닫기 및 Esc 직후 포커스 | 클릭했던 행의 취소 버튼 | 같음 | 같음 |
| 건수 영역 `role="status"` | 없음 | 없음 | 있음 |
| 390px 가로 넘침 | 573/390 | 573/390 | 573/390 |
| 검색, 취소, 빈 결과, 콘솔 | 정상 | 같음 | 같음 |
| 세션 비용 | - | 222.0초 + 46.2초, 누적 94,654토큰 | B 489.1초 및 123,403토큰 + C 210.7초 및 88,947토큰 |

정적 점수 100점을 받은 A보다 91점을 유지한 C가 실제 키보드 사용자 경험에서 앞섰습니다. 반면 브라우저 렌더링이 차단된 세 세션 모두 `.sr-only` 캡션과 `.table-wrap` 위치 기준 누락으로 생기는 390px 모바일 가로 넘침과 우측 열 잘림은 발견하지 못했습니다.

*[그림] React Doctor 100점을 받은 세션 A 결과물을 390px 폭으로 렌더링한 화면이며 전체 폭이 573px로 밀려 상태와 취소 열이 잘립니다.*

### headless Chrome 원격 디버깅을 이용한 런타임 trace 수집

`scan <url>`은 기본적으로 일반 Chrome 창에서 수동 조작 후 Enter를 입력하는 대화형 명령이지만, 127.0.0.1:5254 포트에 원격 디버깅 모드로 headless Chrome을 띄우고 `--cdp` 옵션과 가상 터미널(pty)을 결합해 자동화했습니다. Playwright로 동일 탭에 접속해 검색어 입력과 상태 필터 클릭을 재현한 뒤 Enter 신호를 전달했습니다.

```
react-doctor scan http://127.0.0.1:5253/ --cdp http://127.0.0.1:5254 --format json --trace-out out/runtime-plain-dev.json.gz
```

*실행 결과*

```
"support": {"reactDetected": true, "reactBuildType": "development", "nativeReactTracks": true, "loaf": true},
"summary": {"durationMs": 6392.1, "longAnimationFrameCount": 0, "interactionCount": 3,
            "worstInteractionDurationMs": 32, "cumulativeLayoutShift": 0, "largestContentfulPaintMs": 88},
"componentHotspots": [{"name": "Mount", "renderCount": 9, "totalDurationMs": 9.2},
                      {"name": "Button", "renderCount": 31, "totalDurationMs": 1.2},
                      {"name": "SortableHeader", "renderCount": 10, …}, …]
```

headless 환경에서도 정상 수집됐으며 녹화 도중 리렌더링이 일어난 컴포넌트 외곽에 보라색 테두리와 이름표 오버레이가 그려졌습니다. 프로덕션 빌드인 `vite preview`를 대상으로 실행했을 때는 react-dom/profiling 미포함 경고가 뜨며 컴포넌트별 타이밍이 비었고 개발 서버에서는 정상 기록됐습니다. 생성된 633KB 분량 압축 trace 파일은 로컬에만 저장됐으며 텔레메트리를 끈 상태에서 로컬 CDP 외 외부 연결은 없었습니다.

*[그림] scan 녹화 중 headless Chrome을 캡처한 화면이며 보라색 테두리와 Button ×5 같은 배지가 리렌더링된 컴포넌트를 표시합니다.*

### install 명령이 프로젝트와 설정에 추가하는 항목

README 2단계 안내 명령인 `npx react-doctor@latest install`을 일회용 복사본과 `.claude` 폴더만 둔 가짜 HOME에서 실행해 봤습니다. PATH 내 실행 파일과 HOME 설정 폴더로 에이전트를 탐지하며 `--yes` 플래그를 주면 감지된 모든 에이전트에 일괄 설치합니다.

*실행 결과*

```
✔ react-doctor skill installed for Claude Code.
✔ Added package script: doctor.
✔ Installed dev dependency: react-doctor.
✔ GitHub Actions workflow added at .github/workflows/react-doctor.yml.
✔ React Doctor pre-commit hook created at …/install-try/.git/hooks/pre-commit.
✔ React Doctor agent hooks installed for Claude Code.
```

14초가 걸린 `install --yes --agent-hooks` 실행 한 번으로 다수의 파일이 변경됐습니다. `package.json`에 `"doctor": "npx react-doctor@latest"` 스크립트와 `react-doctor ^0.9.23` devDependency가 추가되면서 node\_modules가 39MB에서 233MB로 늘었고, `pull-requests: write`, `issues: write`, `statuses: write` 권한과 유동적인 `@v2` 액션 태그를 쓰는 GitHub Actions 워크플로가 생성됐습니다. 추가로 차단 없이 출력만 하는 `.git/hooks/pre-commit`과 `.claude/settings.json`의 Stop 훅 및 `.claude/hooks/react-doctor.mjs`가 설치됐으며 가짜 HOME에는 `~/Library/Preferences/react-doctor-nodejs/config.json` 설정 파일이 남았습니다.

설치된 Stop 훅은 에이전트 종료 시점에 `--scope changed --include-untracked --blocking warning --no-score` 검사를 자동 실행합니다. 경고가 단 한 건이라도 나오면 `{"decision": "block"}`을 반환해 종료를 막고 즉시 수정이 불가능한 항목은 규칙명, 파일과 줄 번호, 확신도, 영향도, 수정안을 담아 GitHub 이슈로 등록하라는 프롬프트를 주입하며 로컬 패키지가 없을 때는 `npx --yes react-doctor@latest`를 실시간으로 내려받습니다. 하위 세션 재현 환경에서는 훅이 자동 구동되지 않으므로 정적 코드로만 동작을 확인했습니다.

### 기존 React 규칙 스킬 및 브라우저 검증 도구와의 관계

[Vercel 공식 스킬](2026-12-04-vercel-agent-skills.html)의 react-best-practices가 모델이 읽고 따르는 70개 산문 규칙 문서라면 React Doctor는 유사한 규칙을 oxlint로 결정론적으로 실행하는 도구이며 `rendering-conditional-render`처럼 동일한 규칙 이름도 포함돼 있습니다. 앞서 동일 디자인 결과물을 검토했던 web-design-guidelines 세션이 취소 후 `BODY` 포커스 유실은 찾아내고도 390px 가로 넘침은 놓쳤던 것처럼 이번 improve-react 감사 역시 똑같은 강점과 공백을 보였습니다. 정적 코드 분석만으로는 레이아웃 깨짐을 잡을 수 없으므로 실제 브라우저를 띄워 넘침을 잡아낸 [taste-skill](2026-12-04-taste-skill.html)이나 Playwright 검증 도구와 짝지어 써야 합니다.

## 장단점 정리

### 장점

- 실행 속도가 빠르고 결과가 결정론적입니다. 단일 소규모 앱은 1초 미만, 앱 86벌도 36.4초 만에 스캔하며 파생 상태 effect, 의존성 누락, effect 내부 fetch, 내부 컴포넌트 재정의, 인덱스 key 등 흔한 React 안티패턴 9개 중 7개를 즉시 잡아냈습니다.
- 개별 규칙에 연결된 원격 가이드가 사전 증거 확인을 요구해 `/doctor` 세션이 무분별한 점수 맞추기 대신 빌드 타깃 브라우저 호환성을 먼저 검증했습니다.
- `improve-react`가 산출한 계획서의 완결성이 높아 사전 맥락과 스킬이 없는 별도 세션이 계획서만 읽고 포커스 복귀와 스크린리더 건수 알림을 정확히 구현했습니다.
- `scan --cdp` 옵션으로 headless 브라우저에서도 컴포넌트별 렌더 횟수와 상호작용 지연 시간을 JSON으로 추출할 수 있습니다.

### 한계와 주의점

- 합산 점수를 원격 서버에서 계산하므로 기본 실행마다 진단 목록, 파일 경로, 줄 번호, 커밋 SHA, 저장소 이름이 외부로 나가며 `REACT_DOCTOR_NO_TELEMETRY=1` 환경변수로는 차단되지 않고 오프라인 모드에서는 점수를 볼 수 없습니다.
- 점수와 실제 애플리케이션 완성도가 비례하지 않습니다. 100점을 받은 A보다 91점을 유지한 C의 키보드 접근성이 더 우수했고 감점 요인 중 8건은 오탐이었으며 로직 버그와 390px 레이아웃 넘침은 탐지 범위 밖입니다.
- 상위 저장소 `.gitignore`에 제외된 경로에서는 파일 0개를 스캔하고도 100점 만점과 무결함 메시지를 출력해 자동화 파이프라인에서 착시를 일으킬 수 있습니다.
- 스킬과 Stop 훅이 매번 `@latest` 패키지와 원격 플레이북 마크다운을 실시간으로 받아 오도록 구성돼 있어 저장소 외부 변경에 따라 에이전트 지침이 달라집니다.
- `install --yes`가 CI 워크플로, git 훅, 무거운 devDependency를 한꺼번에 설치하고 Stop 훅이 사소한 경고에도 종료 차단과 GitHub 이슈 생성을 강제하며, README 표기와 달리 실제 라이선스가 Modified MIT입니다.

> **주의: 기본 실행 시 3개 외부 경로로의 데이터 전송 주의**
>
> 옵션 없이 `npx react-doctor`를 실행하면 의존성 이름과 버전은 Socket.dev로, 규칙과 메시지 및 파일 경로와 커밋 SHA 및 GitHub 저장소 이름은 react.doctor 점수 API로, 실행 메트릭은 Axiom으로 전송됩니다. 사내 코드베이스에서는 외부 요청 0건을 확인한 `--no-score --no-supply-chain` 조합을 필수로 지정하고 `--output-dir`로 결과 파일을 프로젝트 내부에 두어야 합니다.

## 활용 시나리오

### 에이전트 코드 수정 직후의 오프라인 정적 회귀 점검: 직접 확인

수정된 앱에 `--scope changed --base HEAD --include-untracked --no-score`와 `--no-supply-chain`을 함께 실행하면 외부 통신 없이 방금 변경한 파일에 흔한 React 안티패턴이 들어갔는지만 1초 안에 확인할 수 있습니다. 단, 0건 통과가 레이아웃 정상 동작을 보장하지 않으므로 브라우저 확인을 함께 붙여야 합니다.

### 고성능 감사 세션과 구현 실행 세션의 역할 분리: 직접 확인

`improve-react` 감사로 489초 동안 개선 계획서를 뽑아 두고 실제 수정은 211초짜리 별도 실행 세션에 맡겨 정적 스캐너 밖의 접근성 결함까지 해결했습니다. 레거시 현대화 작업에서 to-be 화면별 개선 백로그를 문서로 쌓고 순차 처리할 때 적합하며 경량 모델 대체 가능 여부는 추가 검증이 필요합니다.

### 다수 화면 결과물의 1차 일괄 스크리닝: 직접 확인

결과물 78벌을 36초 만에 훑어 경고가 있는 17벌만 골라냈듯 대규모 화면 이관 작업에서 우선 검토 대상을 추리는 거름망으로 쓸 수 있습니다. 실무 적용 전 `prefer-tag-over-role`처럼 실익이 적은 규칙은 `rules disable`로 먼저 제외해 두는 편이 효율적입니다.

### 전환 전후 화면의 상호작용 렌더링 성능 비교: 일부 확인

`scan --cdp`가 headless Chrome에서 동작하므로 as-is 화면과 to-be 화면에 동일한 Playwright 조작을 재생해 컴포넌트 리렌더링 횟수와 지연 시간을 정량 비교하는 파이프라인을 꾸밀 수 있으며 이번에는 to-be 단일 화면 수집까지만 확인했습니다.

## 결론

React Doctor는 코딩 에이전트가 자주 범하는 정형화된 React 안티패턴을 1초 안쪽에 짚어 내는 정적 검사기로는 유용합니다. 그러나 원격 서버가 매기는 합산 점수는 규칙 매칭 건수 요약에 가까워 100점이 실제 접근성이나 모바일 레이아웃 완결성을 뜻하지는 않았고 스킬 중에서는 `improve-react`의 감사 계획서가 가장 실질적인 개선을 이끌어 냈습니다. 도입할 때는 점수 API와 공급망 전송을 끄고 실제 브라우저 렌더링 검증과 함께 묶어 쓰는 방식을 권합니다.

```
npx react-doctor@0.9.23 --verbose --no-score --no-supply-chain --output-dir .react-doctor-out
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | Apple Silicon 기반 macOS, Node 22.23.3, npm 배포판 react-doctor 0.9.23, skills CLI 1.9.1, headless Chromium 153 및 Playwright 1.63.0, 동일 모델 Claude Opus 5.5 하위 세션 각 1회 |
| 설치 및 초기 실행 시간 | 로컬 고정 설치 12초 및 node\_modules 203MB, 단일 앱 첫 스캔 0.8초, `install --yes --agent-hooks` 14초 |
| 라이선스 및 스타 | AI 학습 및 평가 활용과 호스팅 판매에 사전 허가가 필요한 Modified MIT(GitHub 표기는 NOASSERTION), 2026-12-04 기준 스타 15,279개 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/react-doctor` (101MB) |
| 작업 폴더 외부 잔류 파일 | 첫 기본 실행이 남긴 4KB `/tmp/react-doctor-<uuid>` 폴더와 하위 세션 A 및 B의 동시 `npx react-doctor@latest` 호출 중 `eslint-visitor-keys/lib` 누락으로 손상된 198MB `~/.npm/_npx/81e833f6d16d6127` 캐시는 확인 후 삭제 완료했으며 일반 `~/.npm`과 `~/.cache/uv` 캐시만 유지 |

```
# CLI 고정 설치와 실행 래퍼(가짜 HOME, gh·에이전트 CLI 없는 PATH, 요청 기록 preload)
npm install --ignore-scripts react-doctor@0.9.23            # work/react-doctor/cli
scripts/rd.sh <netlog> --verbose --yes --output-dir out/…   # env -i … NODE_OPTIONS=--import netlog.mjs
# 실험대 다섯 벌: base, baseline(21-armA-task1.diff + 31-armA-task2.diff), plain(49-plain.diff), fd(44-fd.diff), qa-bench/app
scripts/rd.sh … --verbose --yes ; scripts/rd.sh … design --verbose --yes
# 네트워크 비교: 기본 / REACT_DOCTOR_NO_TELEMETRY=1 / --no-score / --no-score --no-supply-chain / doctor.config.json {"noScore": true}
# 위키 결과물 86벌(React 78): scripts/corpus_scan.sh → --json --yes --no-score, scripts/agg.py
# headless 확인: scripts/fp_check.py, scripts/focus_check.py, _skills-bench/design-baseline/ab_check.py
# 런타임: scripts/runtime_scan.py (headless Chrome --remote-debugging-port=5254, react-doctor scan --cdp, pty로 Enter)
# 스킬: npx -y skills@1.9.1 add millionco/react-doctor --agent claude-code --skill react-doctor --skill improve-react -y
# 하위 세션 A(/doctor, 2턴), B(improve-react 감사), C(스킬 없이 plans/ 실행)
# install: react-doctor install --yes --agent-hooks --dry-run, 그다음 실제 실행(버리는 복사본)
# 포트: 5251 preview(스킬 없음), 5253 dev, 5254 CDP, 5255 preview(A), 5256·5257 dev(오탐 확인), 5258 preview(C). 모두 종료
```
