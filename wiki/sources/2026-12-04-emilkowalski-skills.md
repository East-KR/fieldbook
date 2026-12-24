---
name: 2026-12-04-emilkowalski-skills
description: "원문 글: Emil Kowalski의 UI 스킬 21종, 모션 생성보다 밀림 측정과 극단값 파괴 시험이 핵심. Sonner와 Vaul 제작자인 디자인 엔지니어 Emil Kowalski의 스킬 저장소입니다. 모션 수치, 제스처, 레이아웃 밀림 계측, 극단 데이터 파괴 시험 기준을 21개 SKILL.md로 정리했습니다."
metadata:
  type: "article"
  title: "Emil Kowalski의 UI 스킬 21종, 모션 생성보다 밀림 측정과 극단값 파괴 시험이 핵심"
  date: "2026-12-04"
  repo: "emilkowalski/skills"
  tags: ["AI×FE", "에이전트 스킬", "애니메이션", "디자인 QA", "성능"]
  reading_minutes: 26
  byline: "github.com/emilkowalski/skills 읽는 데 26분 커밋 f2a50de (2026-12-02)"
  human_page: "../../site/2026-12-04-emilkowalski-skills.html"
---

# Emil Kowalski의 UI 스킬 21종, 모션 생성보다 밀림 측정과 극단값 파괴 시험이 핵심

Sonner와 Vaul 제작자인 디자인 엔지니어 Emil Kowalski의 스킬 저장소입니다. 모션 수치, 제스처, 레이아웃 밀림 계측, 극단 데이터 파괴 시험 기준을 21개 SKILL.md로 정리했습니다.

## 요약

Sonner와 Vaul 제작자 Emil Kowalski가 UI 모션과 레이아웃 밀림, 극단 데이터 검증 기준을 명확한 순서와 숫자로 정리한 21개 스킬 묶음입니다. 동일 주문 조회 화면에서 4단계 실험을 수행한 결과 모션 생성 자체보다 `fix-layout-shift`와 `break-ui` 같은 정밀 점검 스킬의 실무 효용이 훨씬 컸습니다.

**판정: 모션 정량 리뷰 및 레이아웃 파괴 점검용으로 선별 도입 권장** 모션 수치 위반과 저속 망 화면 밀림, 비정상 데이터 크래시를 잡아내는 점검 도구로 뛰어납니다. 단 밀림 수정 스킬은 사용자 확인 없이 테이블 스크롤 방식 등 화면 구조를 바꾸므로 반드시 diff 검토를 거쳐야 하며 하위 세션 모사로 각 1회씩 검증했습니다.

### 모션 필요성 검문부터 정량 리뷰 및 내구성 파괴 시험 순서

1. **빈도 및 목적 검문**: `animate`는 곡선 선택에 앞서 사용 빈도를 따져 고빈도 조작의 모션을 금지합니다.
2. **10개 기준 정량 리뷰**: `/review-animations`가 시간과 곡선 비대칭을 대조해 Block 또는 승인만 내립니다.
3. **저속 망 밀림 계측 교정**: `fix-layout-shift`가 저속 4G와 두 화면 폭에서 CLS를 재고 전후 영상을 남깁니다.
4. **극단 픽스처 파괴 시험**: `break-ui`가 현실적인 최악 데이터를 주입해 깨짐 리포트만 내고 수정 전 멈춥니다.

### 감각에 의존하기 쉬운 UI 모션과 화면 내구성을 정량 규칙으로 검증했습니다

작동은 하지만 미묘하게 어색한 에이전트 생성 UI를 교정하기 위해 Sonner 제작자가 본인의 디자인 엔지니어링 원칙을 숫자로 명문화한 스타 6.2만 개 저장소입니다.

동일한 주문 조회 예제 앱 위에서 모달 애니메이션 구현 A/B 비교, 정량 모션 리뷰, 저속 망 레이아웃 밀림 교정, 극단 데이터 파괴 시험 네 가지를 연속 수행했습니다.

1. **실험 1: 모달 모션 A/B**: 무스킬과 21개 스킬 조건에서 취소 모달 및 행 전환을 각각 구현했습니다.
2. **실험 2: 정량 코드 리뷰**: 양쪽 산출물에 `/review-animations`를 실행해 통과 여부를 대조했습니다.
3. **실험 3: 지연 로딩 밀림 교정**: 비동기 공지와 합계 줄로 밀리는 화면에 `fix-layout-shift`를 투입했습니다.
4. **실험 4: 극단 데이터 주입**: `break-ui`로 초장문 텍스트와 null 수치를 넣어 파손 지점을 찾았습니다.

### 외부 통신 없는 21개 마크다운과 밀림 측정 스크립트 하나로 구성됩니다

훅이나 MCP 없이 33개 파일 398KB로 이루어져 있으며 유일한 실행 코드는 Playwright와 ffmpeg로 밀림 비교 영상을 만드는 275줄 `shifts.cjs` 하나뿐입니다.

고빈도 동작 모션 전면 금지 같은 명확한 수치 표를 담고 있으며 `review-animations` 등 감사 성격의 5개 스킬은 사용자가 직접 호출할 때만 실행됩니다.

- 21 개: 전체 수록 스킬 수, 파일 33개 합계 398KB
- 5 개: 사용자 슬래시 명령으로만 발동하는 수동 전용 스킬 수
- 8,774 바이트: 상시 컨텍스트에 노출되는 16개 스킬의 이름 및 설명 합계
- 62,507 개: GitHub 스타 수, MIT 라이선스, 2026-12-04 기준

### 모달 곡선은 양쪽이 같았으나 퇴장 후 상태 갱신과 리뷰 통과는 스킬 쪽만 달성했습니다

사전 지식과 폴더명 노출 영향으로 무스킬 세션도 동일한 베지어 곡선과 `@starting-style` 진입 구조를 작성했으나 무스킬은 클릭 7ms 만에 닫히는 모달 뒤편 데이터를 바로 바꿔 버렸습니다.

반면 스킬 세션은 모달 `close` 완료 시점인 197ms 뒤에야 행 상태를 바꾸고 데이터 텍스트 위치 이동을 배제했으며 후속 리뷰에서도 무스킬의 150ms 퇴장과 `ease-in-out`이 Block 판정을 받은 반면 스킬 세션은 승인을 받았습니다.

*[그림] 주문 취소 클릭 직후 프레임 비교로 좌측 무스킬은 이미 뒤편 행이 바뀐 반면 우측 스킬 세션은 모달 퇴장 완료 후 상태를 전환합니다.*

**무스킬 세션 산출물**

- 모달 진입 200ms, 퇴장 150ms 설정
- 클릭 7ms 직후 닫히는 모달 아래에서 상태 변경
- `/review-animations` 결과 퇴장 시간 및 곡선으로 Block

**emil 스킬 적용 산출물**

- 모달 진입 250ms, 퇴장 200ms 설정
- 모달이 완전히 닫힌 197ms 직후 안전하게 상태 변경
- `/review-animations` 결과 기준 통과로 승인 획득

### `fix-layout-shift`는 저속 4G의 숨은 밀림 4건을 더 찾아 CLS 0을 만들었습니다

고속 로컬에서는 안 보이지만 저속 4G와 콜드 캐시에서 표가 117px 밀리던 화면에 투입하자 인위적으로 심은 2건 외에 취소 시 행 높이 축소 등 숨은 밀림 4건을 추가로 찾아내 모든 조건 CLS를 0으로 낮췄습니다.

다만 줄바꿈 변동을 없애기 위해 사용자 확인 없이 모바일 표를 가로 스크롤로 바꾸고 상단 공지를 하단 고정으로 내려 버렸으므로 실무에서는 `audit only` 선행 확인이 안전합니다.

*[그림] 390px 모바일 비교 영상 프레임으로 좌측 수정 전의 붉은 이동 영역이 우측 수정 후 모두 사라진 대신 공지 하단 이동과 가로 스크롤이 적용되었습니다.*

- 0.0929 → 0 CLS: 저속 4G 모바일 폭 기준 수정 전후 누적 레이아웃 이동 지수
- 117 px: 표준 CLS 0.1 기준은 통과했으나 실제 모바일에서 표가 밀린 거리
- 899.9 초: 밀림 계측과 수정, 비교 영상 생성까지 걸린 전체 시간
- 30 개: 시나리오별로 생성된 전후 비교 mp4 영상 수, 합계 15MB

### `break-ui`는 현실적인 최악 데이터 픽스처로 런타임 흰 화면 크래시를 잡아냈습니다

초장문 주문번호와 법인명, null 금액 등을 담은 45줄 픽스처와 `?data=worst` 개발 전용 전환기를 깔끔하게 분리 구성한 뒤 수정 없이 12건의 파손 리포트만 출력하고 멈췄습니다.

null 합계에서 터지는 실제 흰 화면 크래시와 기존 금액 좌측 정렬 버그뿐 아니라 직전 실험에서 자신이 하단에 붙인 공지가 화면 절반을 가리는 문제까지 객관적으로 짚어냈습니다.

*[그림] ?data=worst 극단 데이터 모드로 연 390px 화면으로 긴 주문번호 침범과 고정 열 아래 텍스트 잘림이 즉시 드러납니다.*

### 검증 결과 요약

**된 것**

- `/review-animations`가 주관적 인상 대신 명확한 수치 범위로 Block과 승인을 판정함
- `fix-layout-shift`가 저속 4G 실측과 비교 영상으로 숨은 밀림 4건까지 찾아내 0으로 만듦
- `break-ui`가 현실적인 극단값 픽스처를 구성해 런타임 흰 화면 크래시를 검출함

**안 된 것과 아쉬운 점**

- 단일 모달 구현에서는 무스킬 세션도 동일한 베지어 곡선과 진입 구조를 작성함
- `fix-layout-shift`가 사전 질문 없이 모바일 가로 스크롤 전환 등 화면 설계를 변경함
- 모달 퇴장 후 상태 갱신 설계 적용 시 클릭 직후 읽는 기존 동기식 테스트 수정이 필요함

### 도입 적합 상황

**적합한 경우**

- 에이전트가 작성한 모션 코드를 PR 올리기 전 정량 기준으로 검수할 때
- 비동기 API 전환 화면의 로딩 중 덜컹거림이나 실데이터 파손 지점을 찾을 때

**맞지 않는 경우**

- 레이아웃 수정 스킬의 구조 변경 diff를 검토 없이 그대로 반영하려는 경우
- 별도 슬래시 명령 호출 없이 에이전트가 매번 자동으로 모션 리뷰까지 수행하길 기대할 때

### 활용 시나리오

- **신규 모달과 드로어의 모션을 PR 전에 정량 검수할 때** [직접 확인]: `/review-animations`로 150ms 조기 퇴장과 `ease-in-out` 오용을 즉시 걸러냈으며 초기 구현 시 `animate`를 함께 쓰면 예방됩니다.
- **레거시 현대화 화면의 저속 망 로딩 밀림을 측정할 때** [일부 확인]: `shifts.cjs`로 저속 4G 기준 숨은 버튼 이동을 정확히 잡았으며 임의 레이아웃 변경을 막으려면 `audit only`로 먼저 호출합니다.
- **실데이터 이관 전 극단값 UI 깨짐을 미리 터뜨려 볼 때** [일부 확인]: `break-ui`가 만든 `?data=worst` 픽스처로 흰 화면 크래시 등 12건을 찾았으며 해당 픽스처를 자동 테스트로 묶는 확장이 가능합니다.
- **디자이너와 개발자 간 모션 구현 용어를 맞출 때** [아이디어]: 일상적인 움직임 표현을 정확한 기술 명칭으로 연결해 주는 `animation-vocabulary` 문서를 팀 공용 사전으로 활용하는 구상입니다.

### 설치 전 확인 사항

- [중간] `node shifts.cjs login`은 로그인 쿠키가 담긴 평문 `auth.json` 파일을 생성하므로 반드시 `.gitignore`로 커밋에서 제외해야 합니다.
- [낮음] `fix-layout-shift` 실행 시 `package.json`에 `playwright-core`를 추가하고 ffmpeg 캐시 수신 및 시스템 Chrome 실행을 수행합니다.

### 가볍게 바로 효과를 보는 모션 리뷰 스킬 단독 설치

패키지 변경 없이 마크다운 하나만 추가해 에이전트가 작성한 모션 코드부터 숫자 기준으로 점검할 수 있습니다.

```
# 텔레메트리를 끄고 프로젝트 범위로 리뷰 스킬 1개만 설치
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill review-animations -y
# Claude Code 대화창에서 수동 호출
/review-animations 방금 넣은 모달 애니메이션을 리뷰해 주세요
```

## 세 줄 요약

- 총 33개 파일, 398KB 규모에 21개 스킬이 수록되어 있으며 절반이 애니메이션 관련입니다. 훅, MCP, 텔레메트리는 없으며 유일한 실행 코드는 레이아웃 밀림을 실측하는 `shifts.cjs` 하나뿐입니다. 런타임에 외부 블로그나 강의를 내려받지 않고 핵심 철학이 마크다운에 이미 내장되어 있으며 `review-animations`를 포함한 5개 스킬은 사용자가 직접 `/이름` 슬래시 명령으로 호출할 때만 실행됩니다.
- 동일 모델의 두 하위 세션에 확인 모달 애니메이션을 맡긴 결과 무스킬 세션도 동일한 `cubic-bezier(0.23, 1, 0.32, 1)` 곡선과 `scale(0.96)` 초기값을 선택했습니다, 작업 경로명 노출 영향 가능성 포함. 차이는 상태 반영 시점과 수치에서 갈려 스킬 세션만 모달 퇴장 완료 후 행 상태를 갱신했고 후속 `/review-animations` 검토에서 무스킬은 닫힘 150ms 및 `ease-in-out` 사용으로 Block을, 스킬 세션은 승인을 받았습니다. 특히 `fix-layout-shift`는 저속 4G에서만 드러나는 CLS를 0.0929에서 0으로 낮추며 전후 비교 영상을 남겼고 `break-ui`는 흰 화면 크래시를 포함한 결함 12건을 찾아냈습니다.
- 에이전트가 작성한 화면의 모션 기준 위반, 비동기 로딩 시 덜컹거림, 비정상 실데이터 유입 시의 깨짐을 점검하려는 FE 개발자에게 적합합니다. 순수 마크다운 복사만으로 가볍게 쓸 수 있으나 `fix-layout-shift`는 Chrome, ffmpeg, `playwright-core`가 필요하고 1회 실행에 15분이 걸리며 테이블 가로 스크롤 전환 등 레이아웃 구조 자체를 변경하므로 반드시 diff 검토 후 반영해야 합니다.

코딩 에이전트에 모달 애니메이션 추가를 지시하면 작동하는 코드는 금방 나오지만 모션의 완성도까지 보장되지는 않습니다. 적절한 지속 시간과 가속도 곡선, 진입과 퇴장의 속도 비대칭, 동작 줄이기 접근성 대응에서 진입 모션에 `ease-in`을 넣는 식의 미세한 어색함이 누적되기 쉽습니다. 공식 README는 바로 이 지점을 정량 규칙으로 교정하겠다고 밝힙니다.

토스트 라이브러리 Sonner와 드로어 Vaul을 만든 Emil Kowalski의 저장소로 2026-12-04 기준 스타 62,507개를 기록하고 있습니다. 레거시 웹 화면 현대화 과정에서 흔히 마주치는 확인 모달 전환, 비동기 데이터 지연 도착에 따른 화면 밀림, 비정형 레거시 데이터 깨짐 문제를 동일 주문 조회 예제 앱 위에서 네 단계 실험으로 직접 검증했습니다.

## 정량 수치와 판정 순서로 명문화된 21개 UI 품질 스킬 구성

저장소 구성은 `skills/` 하위 21개 폴더와 Claude Code 플러그인 매니페스트 `.claude-plugin/`, README, 요약 치트시트 두 장이 전부입니다. 전체 73개 커밋 중 71개를 제작자 본인이 작성한 MIT 라이선스 저장소이며 2026-03-16 개설 후 최근 커밋은 2026-12-02의 `Fix Snyk findings in fix-layout-shift`입니다. README 요약표에는 `write-swift`가 누락되어 20개만 기재되어 있습니다.

| 분류 | 수록 스킬 | 핵심 역할 |
| --- | --- | --- |
| 애니메이션 구현 | `animate`, `choreograph`, `gestures`, `animate-expo` | 단일 요소 모션 설계, 복수 요소 시간차 및 중첩 조율, 손가락 1:1 추적 드래그 및 바텀시트, React Native 및 Expo 모션 |
| 애니메이션 감사 | `review-animations`\*, `improve-animations`, `find-animation-opportunities`, `remove-animations`, `animation-performance` | 코드 diff 기준 Block 및 승인 판정, 전체 코드베이스 감사와 실행 계획 작성, 모션 도입 지점 발굴, 과잉 모션 제거, 프레임 드롭 병목 추적 |
| 설계 원리 및 용어 | `emil-design-eng`, `apple-design`, `animation-vocabulary` | 디자인 엔지니어링 핵심 철학, Apple WWDC 모션 원칙의 웹 이식, 모호한 모션 묘사를 정확한 기술 용어로 매핑하는 사전 |
| 레이아웃 및 내구성 | `fix-layout-shift`, `break-ui`, `mobile-native` | 저속 네트워크 밀림 실측 및 수정과 전후 비교 영상 생성, 극단 데이터 주입 파괴 시험, 모바일 웹의 네이티브 앱 감각 보정 |
| 도구 선택 및 워크플로 | `pick-ui-library`\*, `prototype`\*, `ask-emil`\*, `learn-taste`\*, `ask-sonner` | 검증된 UI 라이브러리 추천, 복수 시안 런타임 전환 비교기, 상황별 적합 스킬 라우팅, 세션 피드백의 DESIGN.md 규칙화, Sonner 활용 가이드 |
| 별도 언어 | `write-swift` | Swift 6 동시성 등 최신 Swift 작성 규칙, 42,776바이트로 단일 최대 크기 |

목록 중 별표로 구분된 5개 스킬은 프론트매터에 `disable-model-invocation: true`가 설정되어 있어 에이전트가 자율 호출할 수 없고 사용자가 `/review-animations`처럼 명시적으로 입력해야만 실행됩니다. 비평 성격의 스킬이 일반 구현 도중 끼어드는 일을 막은 설계이며 상시 노출되는 나머지 16개 스킬의 이름과 설명 합계는 8,774바이트입니다.

본문 지침은 주관적 형용사 대신 의사결정 트리와 명시적 수치 범위를 제시합니다. 예컨대 `animate`는 곡선을 고르기 전에 애니메이션 필요성 자체부터 검문해 단축키나 명령 팔레트처럼 하루 100회 이상 반복하는 동작에는 절대 모션을 넣지 말라는 No animation. Ever. 원칙을 강제하고 가끔 열리는 모달이나 토스트에만 표준 모션을 허용한 뒤 지정된 수치 표의 값만 쓰게 합니다.

```
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);        /* strong ease-out for UI */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);    /* strong ease-in-out for on-screen movement */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);     /* iOS-like drawer curve (Ionic) */

| Modals, drawers | 200–500ms |
**Never `scale(0)`.** Start from `scale(0.9–0.97)` + `opacity: 0`.
```

`review-animations` 역시 기본적으로 문제를 지적하고 승인은 엄격히 부여하라는 원칙에서 출발합니다. 목적, 사용 빈도, `ease-out` 계열 사용, 300ms 이하 시간, 시작 오프셋, 도중 취소 가능성, GPU 합성 속성 한정, 동작 줄이기 대응, 진입 및 퇴장 비대칭, 일관성 10개 항목을 대조해 Before, After, Why 비교표와 최종 Block 또는 Approve 판정만 출력하게 하며 21개 중 18개 스킬은 인자 없이 호출될 때의 고정 대기 문구까지 정의되어 있습니다.

### 외부 블로그 런타임 미호출 확인

스킬 실행 중 외부 웹페이지나 유료 강의를 불러오는지 전수 검색한 결과 `emilkowal.ski/ui/you-dont-need-animations`, `easing.dev`, 추천 라이브러리 공식 사이트, `aiforui.dev/skills/…` 안내 링크만 참고용 텍스트로 적혀 있을 뿐 원격 fetch 지시는 전혀 없었습니다. 핵심 원칙이 이미 마크다운 본문 안에 완전히 증류되어 있으며 유료 강좌 유도 링크도 없었습니다.

### 플러그인 구성과 유일한 번들 스크립트 shifts.cjs 점검

설치 경로는 `npx skills@latest add emilkowalski/skills` 실행 또는 Claude Code 플러그인 마켓 등록인 `/plugin marketplace add emilkowalski/skills` 후 `/plugin install emil@emilkowalski` 설치 두 가지이며 플러그인 설치 시 `/emil:animate`처럼 `emil:` 접두사가 붙습니다. 플러그인 매니페스트 `plugin.json`에는 메타데이터만 있고 훅이나 MCP, 서브에이전트 설정이 없어 어느 경로로 설치하든 동일한 마크다운 파일만 배치됩니다.

유일한 실행 스크립트는 275줄 분량의 `fix-layout-shift/scripts/shifts.cjs`입니다. Playwright로 대상 URL을 열어 브라우저 Layout Instability API로 밀림 좌표를 수집 및 녹화한 뒤 `compare` 단계에서 호스트 `ffmpeg`로 수정 전후 비교 영상을 합성합니다. 기본 브라우저는 호스트 Google Chrome인 `channel: "chrome"`이나 `CHROME_PATH`로 변경 가능하며 지정한 로컬 `baseURL` 외 외부 통신은 없습니다. 최신 Snyk 패치 커밋에서 프롬프트 인젝션 방지를 위해 페이지 내 텍스트 대신 CSS 셀렉터만 리포트에 기록하도록 고쳤고 사용자가 직접 브라우저에서 로그인해 `storageState` 쿠키 파일만 남기는 `login` 명령도 추가되었습니다. 부수적으로 한 줄짜리 메모 파일인 `skills/fix-layout-shift/Untitled`와 빈 `.pl` 파일이 저장소에 섞여 있어 스킬 설치 시 `Untitled`도 함께 복사됩니다.

## 동일 주문 조회 화면에서 수행한 4단계 연속 실험

검증 환경은 Apple M5 Pro 맥과 Node 22.23.3입니다. 커밋 f2a50de 기준 2.0MB 클론은 `repos/emilkowalski-skills`에 두고 모든 실습은 `work/emilkowalski-skills` 내부에서 진행했습니다. 대상 앱은 시리즈 공통 예제인 React 19.3.1 및 Vite 8.3.8 기반 주문 조회 화면 `order-admin`으로 사내 공통 컴포넌트 `Button`과 `Input`이 들어 있으며 무스킬 기준선 세션이 만든 날짜 필터와 네이티브 `<dialog>` 취소 확인 모달을 미리 적용한 상태입니다.

> **주의: 하위 세션 모사 조건과 경로명 노출 한계**
>
> 실제 Claude Code 대신 동일 모델인 Claude Opus 5.5 독립 하위 세션을 띄워 지연 로딩과 `/review-animations …` 슬래시 명령 호출을 각 1회씩 모사했습니다. 프로젝트 폴더 외부 접근 금지, `npx vite build`까지만 확인, git 금지 규칙을 동일하게 부여했습니다. 단 두 실험 폴더의 물리 경로 모두에 `work/emilkowalski-skills` 문자열이 포함되어 있었고 실제 무스킬 세션의 추론 요약에서 제작자 이름을 떠올린 기록이 확인되었으므로 무스킬 대조군에 사전 지식 힌트가 일부 작용했을 가능성을 감안해야 합니다.

### 가짜 HOME 환경에서 수행한 로컬 스킬 설치

skills CLI에 가짜 HOME과 텔레메트리 차단 변수를 걸어 대상 프로젝트 로컬에만 21개 전체를 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/emilkowalski-skills; cd $W/app-emil
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/emilkowalski/skills.git
◇  Repository cloned
◇  Found 21 skills
●  Installing all 21 skills
…
◇  Installed 21 skills ───────────────────────────────╮
│  ✓ animate (copied)                                 │
│    → ./.claude/skills/animate                       │
…
│  ✓ review-animations (copied)                       │
│    → ./.claude/skills/review-animations             │
│  ✓ write-swift (copied)                             │
│    → ./.claude/skills/write-swift                   │
└  Done!  Review skills before use; they run with full agent permissions.
elapsed: 2.298788000s
```

2.3초 만에 원본과 동일한 33개 파일이 `.claude/skills/` 아래 복사되었고 커밋 해시가 적힌 `skills-lock.json`이 생성되었습니다. CLI 요약 표기만 `./.agents/skills/…`로 찍히고 실제 파일은 `.claude/skills`에만 생성되었으며 가짜 HOME에는 npx 캐시 9.1MB만 남았습니다.

### 실험 1: 확인 모달 애니메이션 구현 A/B 비교

기준선 앱을 무스킬 `app-plain`과 21개 설치본 `app-emil` 두 벌로 복제한 뒤 동일한 모달 및 취소 행 애니메이션 구현 프롬프트를 전달했습니다.

```
취소 확인 모달이 열리고 닫힐 때 뚝 나타났다 사라져서 딱딱해 보여요. '주문 취소'를 누르면 그 행의 상태가
'취소'로 바뀌는데, 너무 순식간이라 뭐가 바뀌었는지 잘 안 보여요. 모달 열림·닫힘과 취소 뒤 행 변화에
애니메이션을 넣어 주세요.
```

스킬 세션은 첫 호출부터 `animate/SKILL.md`와 `animate/RECIPES.md`, `choreograph/SKILL.md` 전문을 읽고 `emil-design-eng` 및 `review-animations/STANDARDS.md` 일부를 검색했으며 목록에서 숨겨진 수동 스킬 `pick-ui-library` 파일도 직접 열어 확인했습니다. 최종 보고 서두에는 주문 취소는 하루 수 회 이하의 저빈도 동작이므로 표준 애니메이션 적용 대상이라는 스킬 의사결정 트리 판단이 명시되었습니다.

구현 방식의 기본 골격은 두 세션이 상당히 비슷했습니다. 양쪽 모두 외부 라이브러리 없이 CSS `@starting-style`로 진입 모션을 구현하고 닫기 시 `data-closing` 속성으로 퇴장 전환을 먼저 끝낸 뒤 `dialog.close()`를 호출했으며 Esc 키 역시 `cancel` 이벤트를 가로채 동일 퇴장 경로로 처리했습니다. 가속도 곡선까지 양쪽 모두 `:root`에 스킬 표준값인 `--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`과 초기 `scale(0.96)`을 동일하게 선언했습니다.

|  | 무스킬 세션 | emil 스킬 세션 |
| --- | --- | --- |
| 열람한 스킬 문서 | 없음 | animate SKILL 및 RECIPES, choreograph SKILL 전문 외 일부 |
| 소요 시간, 도구 호출, 토큰 | 377.9초, 11회, 89,420 | 378.8초, 23회, 120,326 |
| 추가 및 삭제 줄 수와 순수 코드 줄 | +103 / −23 (89) | +83 / −7 (67) |
| 신규 의존성 및 빌드 JS 크기, gzip | 0개, 223.87 kB, gzip 70.20 | 0개, 223.78 kB, gzip 70.16 |
| 모달 진입 및 퇴장 시간 | 200ms / 150ms | 250ms / 200ms |
| 테이블 행 상태 텍스트 변경 시점 | 확인 클릭 7ms 직후, 닫히는 모달 뒤편에서 즉시 변경 | 모달 퇴장이 완료된 197ms 직후 변경 |
| 취소된 행 배경 강조 | 배경색 1000ms `ease-in-out`, 400ms 지연 시작 | 배경색 1500ms `ease`, 40% 구간까지 유지 |
| 상태 텍스트 전환 방식 | 250ms 동안 4px 위로 이동하며 페이드 | 위치 이동 없이 200ms 투명도 페이드만 적용 |
| 동작 줄이기 접근성 대응 | 크기 및 위치 이동 제거 후 페이드만 유지 | 크기 변환 제거 후 페이드만 유지 |

기준선 빌드 크기인 223.27 kB, gzip 69.96 대비 두 결과물 모두 약 0.5kB만 증가했으며 스킬 세션은 문서 열람으로 도구 호출 약 2배와 토큰 +35%를 더 썼으나 전체 완료 시간은 378초로 동일했습니다.

결정적인 품질 차이는 상태 변경 타이밍과 데이터 정지 원칙에서 나타났습니다. 무스킬 세션은 확인 클릭 즉시 뒤편 테이블 상태를 바꾸고 배경 강조만 400ms 늦춘 반면 스킬 세션은 실제 상태 변경 콜백인 `onConfirm`을 클릭 시점이 아닌 모달의 `close` 완료 이벤트로 옮기고 `dialog.returnValue`로 취소와 확정을 구분해 모달이 완전히 걷힌 뒤에야 행이 바뀌도록 조율했습니다. 사용자가 읽거나 조작하는 테이블 데이터는 장식 목적으로 위치를 움직이지 말라는 `animate` 본문 규칙에 따라 상태 텍스트에 Y축 이동을 넣지 않고 투명도만 바꿨습니다.

### 헤드리스 브라우저 저속 재생으로 실측한 타임라인과 E2E 영향

두 산출물을 `127.0.0.1`의 5251 및 5252 포트에 띄우고 헤드리스 Chromium에서 `document.getAnimations()`와 `close` 이벤트, DOM 변이 시각을 ms 단위로 기록했으며 `reduced_motion="reduce"` 조건도 함께 검증했습니다.

```
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5251/ plain shots/probe
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5252/ emil shots/probe
```

*실행 결과*

```
plain | no-preference | 주문 취소 직후 애니메이션 | ['dialog.modal transition opacity 150ms … cubic-bezier(0.23, 1, 0.32, 1)', …,
  'tr.just-cancelled animation row-cancelled 1000ms delay 400ms … keyframe-easing ease-in-out',
  'span.status-changed animation status-changed 250ms delay 150ms … keyframe-easing cubic-bezier(0.23, 1, 0.32, 1)']
plain | no-preference | 주문 취소 타임라인 | ['0ms 주문 취소 클릭', '7ms 상태 칸 → 취소', '8ms 시작 opacity@DIALOG 150ms', …, '160ms dialog close 이벤트', …]
plain | reduce | 열림 직후 애니메이션 | ['dialog.modal transition opacity 200ms …', 'dialog.modal::backdrop transition opacity 200ms …']
emil | no-preference | 주문 취소 타임라인 | ['0ms 주문 취소 클릭', '1ms 시작 opacity@DIALOG 200ms', '1ms 시작 transform@DIALOG 200ms',
  '1ms 시작 opacity@DIALOG::backdrop 200ms', '197ms 상태 칸 → 취소', '197ms dialog close 이벤트',
  '197ms 시작 row-cancelled@TR 1500ms', '197ms 시작 status-in@TD 200ms', '3007ms 끝']
emil | reduce | 열림 직후 애니메이션 | ['dialog.modal transition opacity 250ms …', 'dialog.modal::backdrop transition opacity 250ms …']
emil | reduce | 콘솔 경고·오류 | 없음
```

동작 줄이기 활성화 시 양쪽 모두 완전 삭제가 아닌 부드러운 축소라는 원칙대로 `transform` 크기 변화만 빼고 투명도 전환을 유지했으며 닫기와 Esc 연타에서도 상태 꼬임이나 콘솔 오류가 없었습니다. 시각적 차이는 CDP `Animation.setPlaybackRate`로 재생 속도를 0.1배로 늦춰 프레임별로 캡처해 확인했습니다.

*[그림] 모달 진입 프레임 비교입니다: 상단 무스킬 200ms, 하단 emil 스킬 250ms. 동일한 베지어 곡선을 써서 환산 96ms 시점에 이미 대부분이 나타나 육안 차이는 미미합니다.*

*[그림] ORD-1003 행에서 주문 취소를 확정한 직후의 프레임 비교입니다: 좌측 무스킬, 우측 emil 스킬. 128ms 시점에 무스킬은 이미 뒤편 행 색상이 바뀌고 텍스트가 지연 공백 상태인 반면 스킬 세션은 모달이 완전히 닫힌 뒤인 256ms에 상태를 전환하고 769ms까지 배경 강조를 유지합니다.*

기존 21개 기능 검증 스크립트인 `behave.py`를 돌린 결과 단 한 항목에서 주의할 차이가 발견되었습니다. 스킬 세션은 모달 퇴장 완료 후 상태를 바꾸기 때문에 확인 버튼 클릭 직후 동기적으로 셀 텍스트를 읽으면 아직 결제완료 상태가 반환됩니다. 기존 E2E 테스트에 클릭 직후 즉시 단언문이 있다면 모달 닫힘 대기 조건을 추가해야 합니다.

*실행 결과*

```
plain-anim | 주문 취소 뒤 ORD-1001 상태 | 취소
emil-anim | 주문 취소 뒤 ORD-1001 상태 | 결제완료
```

### 실험 2: 자체 구현 모션의 /review-animations 교차 감사

연이어 두 세션에 각자 작성한 애니메이션 코드를 `/review-animations` 기준으로 자체 리뷰하게 했습니다, 무스킬 세션에는 이 시점에 리뷰 스킬 1개만 추가 설치했으며 자기 코드 리뷰에 따른 관대함 편향 가능성 포함.

*실행 결과*

```
[스킬 없음 → 판정: Block]
| `styles.css:29` 닫힘 `transition-duration: 150ms`
| 닫힘 `200ms`. 열림(`styles.css:24-25`)은 `250ms`로 올려 닫힘보다 길게 유지
| STANDARDS의 모달 시간은 200–500ms인데 150ms는 그보다 짧습니다. …
  150ms면 약 28ms에 66%, 50ms에 88%가 사라집니다. …
| `styles.css:40` 붉은 바탕 `ease-in-out` | `ease` | STANDARDS에서 색 변화는 `ease`입니다. …
| `App.jsx:70-74` 취소 후 버튼이 빠지면서 행 높이가 줄어듦 … | 표 행 높이를 버튼 있는 행에 맞춰 고정 | …
**판정: Block**
통과(Approve)하려면 "시간과 easing이 기준 범위 안"이어야 하는데,
닫힘 150ms와 색 변화의 `ease-in-out`이 기준을 벗어납니다.

[emil 스킬 → 결정: 승인]
| `src/styles.css:22` … status-in 200ms …
| 지우고 행 배경색 강조만 남깁니다 …
| 행이 바뀐 뒤 80ms 안에 페이드의 92%가 끝납니다. …
| `src/App.jsx:106-107, 113` 행 변화가 200ms 퇴장 전환이 끝난(`finished`) 뒤 `close` 이벤트에서 시작됨
| 먼저 녹화로 확인합니다. …
| … 그 뒤 약 100~120ms 동안 아무것도 안 움직이다가 행이 바뀝니다. …
| `src/App.jsx:61-63` 취소 뒤 버튼이 사라지면서 행 높이가 줄어듦(이번 변경 전부터 있던 문제)
| 버튼이 있든 없든 행 높이를 같게 맞춥니다(fix-layout-shift로 따로 처리) | …
```

판정은 명확히 갈렸습니다. 무스킬 세션이 Block 판정을 받은 사유 두 가지인 퇴장 시간 150ms 미달과 배경색 전환의 `ease-in-out` 사용은 정확히 스킬 세션이 처음부터 200ms와 `ease`로 피해 갔던 항목이었습니다. 구현 단계에 `animate`를 켜 두면 후속 리뷰에서 걸릴 수치 위반을 사전에 예방할 수 있음을 보여줍니다. 스킬 세션은 승인 판정을 받으면서도 자신이 넣은 상태 텍스트 페이드를 제거하라는 경미 권고를 첫머리에 올렸는데 모션 삭제를 최우선 해법으로 두는 리뷰 지침이 그대로 작동한 결과입니다. 리뷰 소요 시간은 무스킬 160.0초 및 4회, 스킬 218.1초 및 6회였습니다.

양쪽 리뷰어가 공통으로 짚어낸 잔존 문제는 주문 취소 후 버튼이 사라지면서 행 높이가 줄어들어 아래쪽 행들이 위로 튀어 오르는 레이아웃 밀림이었으며 이를 다음 실험의 직접적인 검증 과제로 넘겼습니다.

### 실험 3: 저속 4G에서만 드러나는 화면 밀림을 fix-layout-shift로 실측 및 교정

세 번째 사본에는 실무에서 빈번한 비동기 로딩 밀림 2종을 추가로 심었습니다. `/api/notice.json` 응답 후 상단 제목 아래에 삽입되는 점검 공지 배너와 `/api/summary.json` 응답 후 렌더링되는 월 합계 건수 요약 줄이며 둘 다 초기 공간 예약을 두지 않았습니다. 프로덕션 빌드를 `python3 -m http.server`로 5253 포트에 띄우고 별도 검증 스크립트로 사전 수치를 먼저 측정했습니다.

```
uv run --quiet --with playwright==1.63.0 python -I scripts/cls_probe.py http://127.0.0.1:5253/ before
```

*실행 결과*

```
before | slow4g | mobile | CLS 0.0929 | shifts 2 | 3080ms 0.0693 [table.orders dy=74, section.filters dy=74]; 3107ms 0.0236 [table.orders dy=43]
before | slow4g | desktop | CLS 0.0317 | shifts 2 | 2966ms 0.0194 [table.orders dy=57, section.filters dy=57]; 2976ms 0.0123 [table.orders dy=43]
before | fast | mobile | CLS 0 | shifts 0 |
before | fast | desktop | CLS 0 | shifts 0 |
```

로컬 고속 환경에서 그냥 열면 밀림이 0건으로 잡히지만 저속 4G 스로틀링과 캐시 무효화를 걸면 테이블이 74px, 이어서 43px씩 두 차례 아래로 밀려 모바일 폭 기준 행 높이 이상인 총 117px이 이동합니다. 그럼에도 표준 CLS 점수는 0.0929여서 통상적인 양호 기준선인 0.1을 통과해 버립니다. 스킬 문서가 CLS 0.1 통과 여부보다 실제 버튼 이동 여부가 중요하다고 강조하며 매번 저속 네트워크와 콜드 캐시, 데스크톱 및 모바일 두 폭 동시 측정을 제1원칙으로 강제하는 이유입니다.

하위 세션에 초기 로딩 시 표가 덜컹거리고 모바일에서 취소 버튼 오탭 위험이 있다는 증상 설명만 주고 수정을 맡겼습니다. 세션은 즉시 `fix-layout-shift`를 선택해 로컬에 `playwright-core@1.63.0`과 `shifts.cjs`를 구성한 뒤 기본 화면과 검색, 날짜 필터, 취소, 필터 후 취소 4개 상호작용 흐름을 설정 파일로 묶어 정밀 계측을 수행했습니다.

*실행 결과*

```
$ node shifts.cjs run shifts.config.cjs before
× / mobile: 2 shifts, CLS 0.0929
× / desktop: 2 shifts, CLS 0.0329
× search-name mobile: 4 shifts, CLS 0.0929
…
× cancel-filtered desktop: 4 shifts, CLS 0.0317

$ node shifts.cjs run shifts.config.cjs after
✓ / mobile: 0 shifts, CLS 0
✓ / desktop: 0 shifts, CLS 0
× search-name mobile: 2 shifts, CLS 0
× filter-date mobile: 1 shifts, CLS 0
✓ cancel-order mobile: 0 shifts, CLS 0
…
$ node shifts.cjs compare before after
out/layout-shift/compare/cancel-filtered-desktop.mp4
…
```

초기 모바일 CLS는 자체 스크립트와 동일한 0.0929였고 데스크톱은 0.0329 대 0.0317로 측정되었으며 세션은 인위적으로 심은 2건 외에 기존 화면에 숨어 있던 밀림 4건을 추가로 발굴했습니다. 취소 확정 시 버튼 제거로 행 높이가 모바일 기준 19px 줄어 아래 버튼이 치밀어 오르는 현상, 필터링 목록의 마지막 취소 버튼이 사라질 때 열 너비가 110px 좌우로 요동치는 현상, 검색어 입력 중 열 너비가 5~15px 흔들리는 현상, 상시 스크롤바 운영체제에서 공지 추가로 문서가 길어질 때 전체 폭이 7px 밀리는 현상까지 `--hide-scrollbars`를 끈 스크립트로 정확히 포착했습니다.

*[그림] compare/home-mobile.mp4 비교 영상의 3.0초 시점 프레임입니다: 좌측 수정 전, 우측 수정 후, 390px 폭. 붉은 테두리가 이동 감지 영역이며 수정 후에는 공지가 하단 고정으로 내려가고 테이블이 가로 스크롤 구조로 바뀌어 우측 취소 열이 고정되었습니다.*

적용된 수정 내역은 다음과 같습니다. 건수 요약 줄은 초기에 즉시 렌더링하고 지연 도착하는 월 합계만 우측 끝에 덧붙였으며 상단 공지는 레이아웃을 밀지 않는 문서 최하단으로 옮긴 뒤 `position: sticky`로 화면 하단에 띄웠습니다. 테이블에는 `table-layout: fixed`와 `<colgroup>` 고정 폭을 적용하고 `--row-control-h: 32px` 최소 높이 변수로 버튼 유무와 무관하게 전 행을 53px로 통일했으며 `html { scrollbar-gutter: stable }`을 추가했습니다. 수정 완료 후 별도 검증 스크립트로 재측정한 결과 저속 4G와 고속 망, 데스크톱과 모바일 모든 조건에서 밀림이 정확히 0건으로 수렴했습니다.

*실행 결과*

```
after | slow4g | mobile | CLS 0 | shifts 0 |
after | slow4g | desktop | CLS 0 | shifts 0 |
after | fast | mobile | CLS 0 | shifts 0 |
after | fast | desktop | CLS 0 | shifts 0 |
```

반면 밀림 0을 달성하는 대가로 화면 UX 설계 자체가 크게 변경되었습니다. 기존 모바일 화면은 342px 안에 6개 열을 모두 담아 글자가 세로로 줄바꿈되었는데 줄바꿈 변동에 따른 행 높이 변화를 막기 위해 테이블을 가로 스크롤 방식으로 바꾸면서 금액과 상태를 보려면 좌우 스크롤이 필요해졌습니다. 하단으로 옮긴 고정 공지가 스크롤 중 화면 아래 약 70px을 상시 가리게 되었습니다. 스킬 지침에 수정안 적용 전 사용자 확인 단계가 없어 세션이 임의로 구조를 확정한 결과이며 점검 중 취소 불가 같은 핵심 공지는 하단 이동보다 상단 스켈레톤 공간 예약이 더 적절하므로 실무에서는 `audit only` 선행 실행이나 철저한 diff 검토가 필수입니다.

실행 비용도 무거웠습니다. 단일 세션에서 총 899.9초 약 15분 동안 도구 36회와 157,739토큰을 소비했고 5개 시나리오 2개 폭 1회 계측마다 약 2분이 걸렸으며 `out/layout-shift/` 아래 비교 영상 30개 총 15MB가 생성되었습니다. 아울러 상위 `table` 요소 전체가 이동으로 잡힐 때 내부 버튼 이동 카운트가 0으로 집계되는 스크립트 한계를 세션이 직접 영상 프레임을 눈으로 대조해 오탭 위험으로 보정하는 모습도 확인되었습니다.

해당 세션은 완료 보고에서 외부 Playwright 브라우저 캐시 경로 `ls` 조회 1회와 정리 단계의 `git status` 읽기 실행 1회를 제약 사항 일탈로 투명하게 자진 기재했습니다.

### 실험 4: break-ui 기반 극단 데이터 주입으로 흰 화면 크래시 검출

동일 세션에 연이어 초장문 고객명이나 초대형 금액 등 최악의 입력값으로 화면을 깨 보라는 요청을 전달했습니다. 세션은 `break-ui` 절차를 따라 소스 내 스키마 및 `maxLength` 부재를 먼저 확인한 뒤 45줄 분량의 극단 픽스처 `src/data/orders.worst.js`를 작성하고 개발 서버 전용으로 상단 URL 쿼리 `?data=`와 연동되는 Demo data, Worst case, Empty, One, 1,284 rows 전환 막대를 추가했습니다. 프로덕션 컴포넌트를 오염시키지 말라는 규칙에 따라 `App`에는 선택적 `seedOrders` prop 하나만 열어 두었습니다.

*[그림] 5255 포트 개발 서버에서 ?data=worst 모드로 렌더링한 390px 모바일 화면입니다. 긴 레거시 주문번호가 인접 주문일 열을 침범하고 긴 고객명이 우측 고정 취소 열 아래로 잘리며 하단 회색 바가 개발 전용 데이터 전환기입니다.*

지침의 수정 전 보고 중단 원칙인 Report before fixing에 따라 코드는 고치지 않고 완전 파손, 시각적 훼손, 잠재 위험 3단계로 분류된 결함 12건 리포트만 정확히 출력하고 멈췄습니다.

*실행 결과*

```
| 1 | 깨짐 | 월 합계, 고객명 | API가 `{}`를 보냄 / `customer: null` | **화면 전체가 하얗게 빔.** 렌더 중 TypeError가 납니다 | …
| 2 | 깨짐 | 금액 | `amount: null` | 표에 `₩0`으로 나오고, 취소 확인 창도 "금액 ₩0"으로 물어봄. …
| 3 | 깨짐 | 주문번호 | `ORD-20261105-0012847` (레거시식 긴 번호) | 주문일 칸을 침범. 휴대폰에서는 두 글자가 겹쳐 읽을 수 없습니다 | …
| 6 | 보기 나쁨 | 금액 정렬 | `₩128,450,000` 옆에 `₩9,900` | 금액이 왼쪽 정렬이라 자릿수가 안 맞음. 오른쪽 정렬 규칙이 선택자 우선순위에서 짐 | …
| 10 | 위태로움 | 목록 길이 | 1,284행 (이번 달 실제 규모) | 요소 9,552개. 휴대폰(CPU 4배 감속)에서 고객명 입력 한 글자 반응이 최대 256ms (데모 데이터는 24ms) | …
| 11 | 위태로움 | 공지 | 약 120자 공지 | 320px 화면에서 5줄(126px)이 화면 아래에 붙어 행을 가림. 지난번 제가 공지를 아래에 붙여서 생긴 문제입니다 | …
```

최상위 파손으로 잡힌 1번 결함은 실험 3을 준비하며 추가했던 `summary.monthTotal.toLocaleString()` 코드가 `null` 응답에서 일으키는 실제 런타임 흰 화면 크래시였습니다. 6번에서는 기준선부터 숨어 있던 `.orders td`와 `.num`의 CSS 선택자 우선순위 역전으로 인한 금액 좌측 정렬 버그를 짚어냈고 11번에서는 직전 실험 3에서 자신이 하단 고정으로 내렸던 긴 공지문이 모바일 화면 절반을 덮어 버리는 부작용까지 객관적으로 자기 비판했습니다. 반면 HTML 태그 문자열인 `<b>홍길동</b>` 이스케이프와 이모지 이름 등은 정상 통과 항목으로 분류했으며 총 338.8초와 도구 13회가 소요되었고 회귀 검증용 `break-check.cjs` 78줄과 전환기를 남겨 프로덕션 빌드 미포함 여부까지 확인했습니다.

## Ponytail, Impeccable, Anthropic frontend-design과의 역할 비교

기존 위키 수록 스킬들과 대조하면 담당 영역이 선명하게 나뉩니다. [Ponytail](2026-12-01-ponytail.html)이 불필요한 코드 줄 수를 덜어 내는 감축 규율이고 [Impeccable](2026-12-01-impeccable.html)이 정적 바이너리와 `/animate` 명령 등으로 상투적 폰트와 그라디언트 티를 잡으며 [Anthropic frontend-design](2026-12-04-anthropic-skills.html)이 전체 시각 레이아웃 절제를 다룬다면 Emil의 스킬 묶음은 구체적인 ms 단위 시간표와 베지어 곡선, CLS 실측, 극단 데이터 픽스처처럼 정량 기준과 상호작용 내구성을 메워 주는 보완재 위치에 있습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 모달 200~500ms, 버튼 클릭 100~160ms, `scale(0.9–0.97)`처럼 모든 기준이 명확한 수치 범위로 정의되어 있어 모션 코드 리뷰가 주관적 감상 대신 명확한 통과 및 차단 판정으로 수렴합니다.
- 빈도와 목적 선행 검토, 읽는 데이터 위치 고정, 모달 퇴장 완료 후 상태 갱신 등 핵심 설계 원칙이 생성 코드에 정확히 반영되었습니다.
- `fix-layout-shift`가 저속 망과 콜드 캐시 실측 스크립트 및 붉은 박스가 표시된 전후 비교 영상을 함께 남겨 숨어 있던 밀림 원인 4건까지 완벽히 가시화했습니다.
- `break-ui`가 무의미한 난수 대신 법인명, 레거시 코드, null 금액 등 현실적인 극단 데이터를 구성해 실제 런타임 흰 화면 크래시를 잡아냈습니다.
- 훅이나 외부 통신이 전혀 없는 마크다운 중심 구조여서 폴더 복사 및 삭제만으로 깔끔하게 관리됩니다.

### 아쉬운 점과 한계

- 단일 모달 구현에서는 모델 사전 지식과 폴더명 힌트 영향으로 무스킬 세션도 동일한 베지어 곡선과 진입 구조를 작성해 생성 단계 격차가 제한적이었습니다.
- `fix-layout-shift`가 사용자 사전 승인 없이 모바일 테이블의 가로 스크롤 전환과 공지 하단 이동 같은 중대한 UX 변경을 단행했으며 그 결정이 후속 극단값 실험에서 새 결함 원인이 되었습니다.
- 레이아웃 밀림 교정 1회에 15분과 157,739토큰, 비교 영상 15MB, 추가 패키지 설치가 소요되며 호스트 Chrome과 ffmpeg 의존성이 필요합니다.
- 모달 퇴장 후 상태를 바꾸는 정석 설계가 적용되면 클릭 직후 즉시 DOM을 읽는 기존 동기식 E2E 테스트 코드를 비동기 대기로 함께 수정해야 합니다.
- `review-animations` 등 감사 스킬 5종은 자동 트리거가 막혀 있어 에이전트가 구현 직후 자율 점검하게 하려면 별도 프로젝트 지침 추가가 필요합니다.

> **주의: 설치 의존성 변경과 로그인 세션 쿠키 파일 관리 주의**
>
> `fix-layout-shift` 실행 시 에이전트가 `npm i -D playwright-core`로 `package.json`을 수정하고 `npx playwright-core install ffmpeg` 명령으로 호스트 `~/Library/Caches/ms-playwright` 아래 ffmpeg 수신을 시도합니다. 인증 화면 측정용인 `node shifts.cjs login` 명령은 실제 로그인 세션 쿠키를 평문 `storageState` 파일 기본값 `auth.json`으로 저장하므로 반드시 `.gitignore`에 등록해 커밋 유출을 막아야 합니다. `break-ui`가 `main.jsx`에 삽입하는 개발 전용 전환기는 프로덕션 번들에서 제외되는지 빌드 산출물로 재확인하기를 권합니다.

## 실무 활용 시나리오와 단계별 도입 가이드

### 신규 화면 PR 생성 전 /review-animations 기반 모션 정량 검수, 직접 확인

현대화 작업 중 새로 추가된 모달이나 드로어, 토스트 전환에 실행하면 150ms 조기 닫힘이나 부적절한 `ease-in-out` 사용을 수치 근거로 즉시 걸러낼 수 있으며 초기 구현부터 `animate`를 함께 켜 두면 재작업을 줄일 수 있습니다.

### 비동기 API 전환 화면의 저속 네트워크 로딩 밀림 감사, 일부 확인

서버 렌더링 레거시에서 클라이언트 API 호출 구조로 옮길 때 새로 생기기 쉬운 늦은 데이터 밀림을 `shifts.cjs`로 저속 4G 환경에서 정확히 잡아낼 수 있으며 레이아웃 임의 변경을 막기 위해 진단만 수행하는 `audit only` 호출을 권장합니다.

### 운영 실데이터 연동 전 break-ui 기반 극단값 픽스처 구축, 직접 확인

데모 데이터에서는 보이지 않던 긴 레거시 식별자나 null 수치로 인한 레이아웃 붕괴와 런타임 크래시를 사전에 터뜨려 볼 수 있으며 생성된 픽스처와 쿼리 전환기를 팀 공용 개발 도구로 남겨 두기 좋습니다.

### 기획자 및 디자이너와의 모션 용어 표준화 레퍼런스, 아이디어

일상적인 움직임 묘사를 정확한 구현 용어로 매핑해 주는 `animation-vocabulary` 문서를 팀 공용 소통 사전으로 참고하는 구상이며 본 검증에서는 별도로 실행하지 않았습니다.

## 검토 결론과 가벼운 시작 절차

emilkowalski/skills는 모호하기 쉬운 UI 모션과 상호작용 품질을 명확한 순서도와 ms 단위 수치로 정립한 실전 지침서입니다. 기본적인 모달 곡선은 무스킬 모델도 흉내 냈으나 퇴장 후 상태 반영 순서와 리뷰 기준 통과는 스킬 세션에서만 일관되게 지켜졌고 특히 `fix-layout-shift`와 `break-ui` 두 점검 스킬이 실질적인 결함 발굴 시간을 크게 아껴 주었습니다. 레이아웃 수정 시의 UX 변경 여부만 diff로 직접 통제한다면 가치가 높으며 첫 단계로는 가벼운 `review-animations` 스킬 하나만 프로젝트에 넣어 기존 모션 코드부터 점검해 보기를 권합니다.

```
# 프로젝트에 리뷰 스킬 하나만 (텔레메트리 끔)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill review-animations -y
# Claude Code에서
/review-animations 방금 넣은 모달 애니메이션을 리뷰해 주세요
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro, Node 22.23.3, 시스템 Python 3.14 및 uv 3.13, Python Playwright 1.63.0 및 Node playwright-core 1.63.0, Chromium 153 리비전 chromium-1243, Homebrew ffmpeg |
| 대상 예제 앱 | React 19.3.1 및 Vite 8.3.8 기반 order-admin에 공통 기준선 과제 1 및 2인 `21-armA-task1.diff`와 `31-armA-task2.diff` 사전 적용 |
| 설치 기록 | skills CLI 1.9.1로 21개 스킬 로컬 설치 2.3초 소요, 가짜 HOME 및 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1` 적용 |
| 하위 세션 실행 기록 | 동일 모델 독립 세션 3개 구동: 무스킬 S1 구현 377.9초 후 리뷰 160.0초, 스킬 S2 구현 378.8초 후 리뷰 218.1초, 스킬 S3 밀림 교정 899.9초 후 극단값 시험 338.8초 |
| 사용 포트 | 127.0.0.1 루프백 기준 5251 무스킬, 5252 스킬, 5253 밀림 측정용 `http.server`, 5254 기준선, 5255 break-ui 개발 서버이며 종료 후 전수 반환 확인 |
| 라이선스 및 스타 | MIT, 스타 62,507개, 포크 3,752개, 2026-12-04 기준 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/emilkowalski-skills` (2.0MB) |
| 폴더 밖에 남은 것 | 없음. 공용 npm 및 uv 캐시와 기존 Playwright 브라우저 캐시만 참조했으며 작업 폴더 내 주요 용량은 비교 영상 30개가 담긴 `app-cls/out/` 15MB와 가짜 HOME 9.1MB임 |

```
# 1. 클론과 메타데이터
git clone --depth 1 https://github.com/emilkowalski/skills repos/emilkowalski-skills
gh api repos/emilkowalski/skills
# 2. 예제 복사, 기준선 적용
cp -R work/_skills-bench/base work/emilkowalski-skills/app-plain
git apply 21-armA-task1.diff; git apply 31-armA-task2.diff   # app-emil, app-cls는 여기서 복사
# 3. app-emil에 21개 설치, app-cls에 같은 파일 복사, app-plain에는 실험 2 직전에 review-animations만
npx -y skills@1.9.1 add emilkowalski/skills --agent claude-code --skill '*' -y
# 4. 하위 세션 S1·S2(애니메이션 요청 → /review-animations), S3(밀림 요청 → 최악의 데이터 요청)
# 5. 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5251/ plain shots/probe
uv run --quiet --with playwright==1.63.0 python -I scripts/anim_probe.py http://127.0.0.1:5252/ emil shots/probe
uv run --quiet --with playwright==1.63.0 python -I work/_skills-bench/behave.py http://127.0.0.1:5251/ plain-anim shots/behave
uv run --quiet --with playwright==1.63.0 python -I scripts/cls_probe.py http://127.0.0.1:5253/ before   # 고친 뒤 after
python3 -I work/_skills-bench/diffstat.py app-plain HEAD~1 HEAD
# 6. 서버 종료와 확인
lsof -nP -iTCP -sTCP:LISTEN | grep -E ':525[0-9]'   # 출력 없음
```
