---
name: 2026-12-01-impeccable
description: "원문 글: Impeccable로 AI 티 나는 랜딩 고치기. 코딩 에이전트에 polish, bolder, critique 같은 구체적인 디자인 명령 체계를 부여하는 스킬이자 외부 LLM 호출 없이 정적 및 렌더링 규칙만으로 전형적인 AI 생성 패턴을 검출하는 도구입니다."
metadata:
  type: "article"
  title: "Impeccable로 AI 티 나는 랜딩 고치기"
  date: "2026-12-01"
  repo: "pbakaus/impeccable"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA"]
  reading_minutes: 30
  byline: "github.com/pbakaus/impeccable 읽는 데 30분 커밋 d0a9235, npm 4.12.1, 엔진 0.1.33"
  human_page: "../../site/2026-12-01-impeccable.html"
---

# Impeccable로 AI 티 나는 랜딩 고치기

코딩 에이전트에 polish, bolder, critique 같은 구체적인 디자인 명령 체계를 부여하는 스킬이자 외부 LLM 호출 없이 정적 및 렌더링 규칙만으로 전형적인 AI 생성 패턴을 검출하는 도구입니다.

## 요약

코딩 에이전트에 24개 디자인 작업 명령을 부여하는 스킬과 외부 LLM 없이 62개 규칙으로 상투적 AI 패턴을 잡는 Rust 탐지기를 묶은 도구입니다. 의도적으로 뻔하게 만든 랜딩 페이지에 critique와 polish를 1회씩 적용해 렌더링 위반을 34건에서 1건으로 줄였습니다.

**판정: 단독 탐지기는 즉시 도입 권장, 전체 스킬은 설정 확인 후 적용** 0.27초 정적 검사와 렌더링 계측을 지원하는 탐지기 바이너리는 CI와 PR 검수에 바로 쓰기 좋습니다. 전체 스킬 도입 시에는 방대한 지침 분량과 편집 훅, live 모드의 무승인 실행 플래그, 텔레메트리 기본값을 먼저 제어해야 합니다.

### 실험용 랜딩 페이지 검증 및 개선 5단계, 1회

1. **정적 파일 검사**: 브라우저 구동 없이 HTML과 CSS만 파싱해 0.27초 만에 45건 위반을 검출했습니다.
2. **다중 폭 렌더링 검사**: 로컬 서버 URL을 headless Chromium으로 계측해 1280px 34건, 390px 36건을 잡았습니다.
3. **격리 critique 진단**: LLM 정성 평가와 탐지기 증거를 결합해 15/32점과 핵심 결함 5건을 도출했습니다.
4. **재설계 없는 polish**: 브랜드 색상과 문구, 섹션 순서는 보존한 채 검출된 시각 및 기능 결함만 교정했습니다.
5. **교정 후 재검증**: 양쪽 해상도 렌더링 검사 모두 의도적으로 남긴 Inter 서체 1건만 남고 통과했습니다.

### 모호한 AI 생성 위화감을 정량 탐지 규칙과 표준 작업 명령어로 치환합니다

에이전트가 기본 생성하는 보라색 그라데이션과 이모지 타일, 알약형 라벨은 어색함이 뚜렷하지만 코드 리뷰에서 객관적인 수정 기준으로 제시하기 어렵습니다.

Impeccable은 에이전트용 디자인 작업 명세 스킬과 결정론적 규칙 탐지기를 결합해 이 문제를 다룹니다. 검증을 위해 상투적 패턴을 집약한 가상 SaaS Nexora 랜딩 페이지를 제작해 실험했습니다.

*[그림] 상투적 패턴을 심은 페이지에 detect.js 오버레이를 주입한 모습이며 위반 요소마다 노란 경고 라벨이 붙습니다.*

### 마크다운 지침 46개, 단일 Rust 바이너리, 3단계 생명주기 훅으로 구성됩니다

`/impeccable polish` 형태로 호출되는 스킬 문서 묶음과 탐지, 서버, 이력 관리를 전담하는 21.5MB Rust 엔진, 그리고 에이전트 편집 시마다 결과를 주입하는 훅 세 요소가 맞물려 돌아갑니다.

1. **에이전트 작업 스킬**: 라우팅 규칙을 담은 89줄 `SKILL.md`와 명령별 세부 지침서 46개로 구성됩니다.
2. **단일 Rust 엔진 바이너리**: 탐지기, 편집 훅, live 서버, critique 저장소를 Node 의존성 없이 수행합니다.
3. **자동 피드백 훅**: 세션 시작, 파일 편집 직후, 응답 완료 시점에 탐지 결과를 대화에 주입합니다.

npm 패키지 4.12.1에는 자동 설치 스크립트가 없고 바이너리 SHA-256 해시도 공식 기록과 일치했으며 `IMPECCABLE_HOME` 격리 래퍼로 호스트 홈 오염을 막고 검증했습니다.

### 정적 검사는 0.27초에 끝났고 렌더링 검사에서 모바일 텍스트 넘침이 추가 포착되었습니다

정적 검사는 브라우저 없이도 연결된 CSS를 해석해 2.2:1 저대비 텍스트까지 잡아냈으나 무단위 줄 높이 상속을 잘못 계산한 `tight-leading` 오탐 1건이 포함되었습니다.

로컬 서버 URL을 넘긴 렌더링 검사에서는 배경 방사형 광원과 모바일 390px 폭의 h1 제목 101px 가로 넘침(`text-overflow`)이 추가로 검출되어 두 방식의 병행 필요성을 확인했습니다.

- 45 건: HTML 및 CSS 정적 검사 검출 수, 0.27초 소요, 1회
- 34 건: 1280px 브라우저 렌더링 검사 검출 수, 5.0초 소요, 1회
- 36 건: 390×844 모바일 폭 렌더링 검사 검출 수, 1회
- 62 개: 내장 규칙 총수, slop 31 및 quality 31

### 상호 격리 원칙의 critique 실행으로 32점 만점에 15점과 핵심 결함 5건을 얻었습니다

329줄 분량의 `critique.md`는 탐지기 결과가 정성 평가를 왜곡하지 않도록 LLM 휴리스틱 리뷰(A)를 별도 서브에이전트로 먼저 수행하도록 요구합니다.

격리된 A 서브에이전트가 496줄 채점표를 기준으로 3분 29초간 분석한 결과 모든 CTA가 죽은 앵커이거나 자기 자신만 가리키는 P0 결함을 포함해 총 5건의 우선순위 이슈가 도출되었습니다.

*[그림] 기능 카드 영역의 오버레이 검출 화면이며 측면 보더, 상단 아이콘 타일, 섹션 키커 경고가 표시됩니다.*

### 정성 리뷰는 맥락과 동선 결함을, 규칙 탐지기는 습관적 서체와 장식을 분담 포착했습니다

그라데이션 남용과 이모지 타일, 저대비 문제는 양쪽 모두 잡아냈으나 링크 동작 불능이나 분석 SaaS임에도 차트 화면이 없다는 기획 결함, 모바일 레이아웃 631px 붕괴는 LLM 리뷰만 식별했습니다.

*[그림] 390px 모바일 첫 화면 비교이며 좌측 원본의 631px 가로 넘침이 우측 polish 후 해소되었습니다.*

**LLM 정성 리뷰 단독 포착, 1회**

- 동작하지 않는 죽은 앵커 링크와 순환 CTA
- 동일 기능에 혼용된 세 가지 버튼 문구
- 미디어 쿼리 누락으로 인한 모바일 가로 넘침
- 데이터 분석 제품임에도 실물 차트가 없는 공백

**규칙 탐지기 단독 포착, 1회**

- 기피 대상인 Inter 기본 서체 사용
- 섹션 제목 상단의 영문 대문자 키커 2곳

### 은밀한 재설계를 금하는 polish 원칙 아래 결함만 고쳐 34건을 1건으로 줄였습니다

`polish.md` 지침에 따라 브랜드 색상과 카피, 섹션 순서는 유지한 채 그라데이션 제거, 단색 SVG 아이콘 교체, 정적 로고 정렬, 명도 대비 보정, 실제 이메일 폼 및 반응형 쿼리 추가만 수행했습니다.

역할 경계상 `typeset`과 기획 재설계 소관인 Inter 서체 및 제품 화면 부재는 그대로 남겼으며 파일 수정 즉시 기존 critique 백로그 해시가 자동 만료 처리되는 동작도 확인했습니다.

*[그림] 1280px 상단 화면 전후 비교이며 기본 배치는 유지한 채 알약 배지와 그라데이션, 배경 광원이 제거되었습니다.*

*[그림] 전체 페이지 전후 비교이며 기능 카드 6개와 3열 통계라는 기존 골격은 그대로 보존되었습니다.*

- 45 → 3 건: polish 전후 정적 검사 위반 건수 변화, 1회
- 34 → 1 건: 1280px 렌더링 검사 위반 건수 변화, 1회
- 36 → 1 건: 390px 모바일 렌더링 검사 위반 건수 변화, 1회
- +184 / −181 줄: `index.html` 및 `styles.css` 수정 코드 규모

### 훅 권한 경계가 명확하며 DESIGN.md 작성만으로 팀 토큰 이탈 77건을 잡아냈습니다

모의 JSON 주입 시험에서 편집 직후에는 고속 규칙이, 종료 시에는 전체 규칙이 돌며 에이전트의 임의 예외 처리를 단일 값 수준(`ignore-value`)으로 제한하는 안전장치를 확인했습니다.

원본 페이지에 허용 색상 5개와 지정 서체, 곡률 두 값만 적은 짧은 `DESIGN.md`를 추가하자 전체 125건 중 77건의 디자인 시스템 이탈이 즉시 분류되었습니다.

- 77 / 125 건: 전체 검출 중 `DESIGN.md` 팀 규칙 위반 건수, 1회
- 3 건: 실패를 유발하는 warning 등급 지정 서체 위반
- 45 / 22 / 7 건: 참고용 advisory로 분류된 색상, 글자 크기, 곡률 위반

### 검증 결과

**된 것**

- 의도적으로 심어 둔 상투적 AI 디자인 패턴을 대부분 정량 검출함
- 정적 HTML 검사기만으로도 외부 CSS를 해석해 명도 대비까지 계산함
- 바이너리 해시가 일치하고 `IMPECCABLE_HOME`으로 캐시 경로가 완전 격리됨

**안 된 것과 아쉬운 점**

- 정적 검사에서 무단위 줄 높이 상속을 잘못 계산한 `tight-leading` 오탐 발생
- JSX, TSX, 단일 CSS 입력 시에는 정규식 매처만 돌고 레이아웃 검사가 빠짐
- critique 1회 수행에 총 825줄에 달하는 지침과 채점표를 읽어야 함

### 적합한 상황

**적합한 경우**

- 코딩 에이전트가 작성한 화면의 기계적 결함을 빠르게 QA할 때
- 팀 지정 색상과 서체, 곡률을 `DESIGN.md`로 정의해 자동 검사할 때
- 가벼운 단일 탐지기 바이너리만 떼어 CI나 PR 게이트에 넣을 때, 아이디어

**맞지 않는 경우**

- 기획 구조나 제품 정체성까지 포함한 총체적 우수 디자인 판정을 기대할 때
- Inter, Roboto, Arial, Helvetica가 공식 브랜드 서체인 팀, 사전 예외 등록 필수

### 활용 시나리오

- **에이전트가 생성한 웹 화면을 단계별로 디자인 QA할 때** [직접 확인]: 정적 및 다중 폭 렌더링 검사 후 critique와 polish를 적용해 렌더링 지적을 34건에서 1건으로 줄였습니다. PR 코멘트에 명령어 어휘를 쓰는 확장은 아이디어입니다.
- **팀 디자인 토큰을 DESIGN.md로 적어 PR에서 자동 검사할 때** [일부 확인]: 허용 색상과 서체를 정의해 77건의 위반을 즉시 잡아냈으며 `--sarif` 출력을 GitHub 코드 스캐닝에 올리는 CI 연동은 실행하지 않았습니다.
- **신규 스택으로 이관한 어드민 화면의 품질 회귀를 점검할 때** [아이디어]: 개발 서버 URL에 다중 뷰포트 검사를 걸어 저대비나 텍스트 넘침 회귀를 숫자로 확인하는 구상이며 실제 어드민 화면에는 적용하지 않았습니다.
- **에이전트 코딩 세션 중 실시간으로 결함 피드백을 주입할 때** [일부 확인]: 편집 직후 빠른 규칙과 종료 시 전체 규칙이 동작하는 훅 페이로드 출력을 확인했으며 실제 세션 내 에이전트 순응도는 미검증 상태입니다.

### 설치 전 확인 사항

- [높음] live 모드 Apply는 응답 대기 초과 시 `codex`나 `claude`를 샌드박스와 승인 없이 실행하므로 `IMPECCABLE_LIVE_COPY_AGENT=chat` 또는 `off` 설정이 필수입니다, 문서 기준.
- [중간] `-y` 설치 시 자동 등록되는 편집 훅은 모델이 명령을 거부해도 실행됩니다, 문서 기준.
- [중간] 설치 프롬프트의 텔레메트리 기본값이 yes이므로 `DO_NOT_TRACK=1` 설정으로 차단해야 합니다.
- [낮음] 계정 로그인 시 저장소 스캔 집계를 업로드하는 health 기능이 기본 활성화됩니다, 문서 기준.

### 시작 명령

```
# 스킬 설치 없이 탐지기만 단독 실행
npx impeccable detect src/
npx impeccable detect http://localhost:5173
npx impeccable detect --viewport 390x844 http://localhost:5173

# 텔레메트리를 끄고 프로젝트 로컬 범위에만 스킬 설치 (훅 포함)
DO_NOT_TRACK=1 npx impeccable install --providers=claude --scope=project
```

## 세 줄 요약

- 24개 디자인 작업 명령을 담은 코딩 에이전트 스킬과 62개 규칙으로 AI 생성 티(slop) 및 품질 결함을 찾아내는 Rust 탐지기 바이너리를 결합한 도구입니다. 탐지기는 외부 LLM이나 API 키 없이 로컬에서 결정론적으로 동작합니다.
- 의도적으로 상투적인 패턴을 심어 만든 랜딩 페이지에서 정적 검사 45건, 1280px 렌더링 검사 34건이 검출되었습니다. 스킬 지침에 따라 critique(15/32점)와 polish를 1회씩 수행하자 렌더링 지적은 의도적으로 남겨 둔 Inter 글꼴 1건으로 줄었으며, 분석 제품임에도 실제 데이터 화면이 없다는 기획 수준의 결함은 polish 범위 밖이라 원형 그대로 유지되었습니다.
- 에이전트가 생성한 UI 화면을 정량 검수하거나 팀 디자인 토큰 기준을 DESIGN.md로 명문화해 PR에서 차단하려는 프런트엔드 팀에 적합합니다. 단 기본 활성화된 텔레메트리와 편집 훅, 승인 절차를 우회하는 live 모드의 동작 방식을 사전에 확인해야 합니다.

코딩 에이전트에 막연히 랜딩 페이지 제작을 지시하면 Inter 서체, 보라색에서 파란색으로 이어지는 그라데이션 텍스트, 상단 알약형 영문 보조 라벨, 둥근 배경 상자에 이모지를 넣은 6개 기능 카드 같은 획일적인 결과물이 반복 생성됩니다. 리뷰 단계에서 어색함을 느끼더라도 구체적인 결함 근거를 대지 못하면 주관적인 취향 논쟁으로 흐르기 쉽습니다.

Impeccable은 이 문제를 두 축으로 해결합니다. 한쪽은 과감한 변형이나 차분한 정돈, 마감 손질 같은 추상적 요구를 에이전트용 작업 명세로 구체화한 스킬이고 다른 한쪽은 상투적 패턴을 수치로 잡아내는 규칙 탐지기입니다. 2026-12-01 기준 GitHub 스타 119,867개를 기록한 프로젝트로, 탐지기의 결정론적 일관성과 스킬 지침 준수 시의 실제 개선 폭을 직접 검증했습니다.

## 24개 명령 지침 스킬, 단일 Rust 엔진 바이너리, 자동 편집 훅의 결합

전체 구성은 세 부분입니다. 첫째는 에이전트 스킬로, 명령 라우팅 규칙을 담은 89줄 분량의 SKILL.md와 개별 명령의 세부 실행 절차를 정의한 `reference/` 하위 마크다운 46개로 이루어집니다. 사용자가 `/impeccable polish 설정 화면`처럼 호출하면 해당 지침서를 읽고 수행하며 프로젝트 고유 맥락은 `init`이 생성하는 PRODUCT.md와 `document`가 생성하는 DESIGN.md에 보관합니다.

둘째는 macOS arm64 기준 21.5MB 크기의 단일 Rust 엔진 바이너리입니다. 규칙 탐지(`detect`), 편집 훅 처리, live 모드 로컬 서버, critique 이력 관리를 모두 내장해 런타임에는 Node 없이 단독 구동됩니다(Node는 초기 `npx` 설치 시에만 사용). 셋째는 에이전트 파일 수정 시마다 탐지 결과를 대화에 주입하는 훅이며 저장소 루트에는 Claude Code, Cursor, Codex, Copilot 등 20종 도구용 배포 폴더가 구비되어 있습니다.

*[그림] 상투적 패턴을 심어 제작한 실험용 랜딩 페이지에 탐지기 오버레이 스크립트 detect.js를 주입한 화면입니다. 검출된 위반 지점마다 노란색 경고 라벨이 표시됩니다(로컬 서버 구동 후 headless Chromium 캡처).*

## 상투적 랜딩 페이지 대상 탐지, critique, polish 순차 검증

Apple M5 Pro(macOS 26.6.2, Node 22.23.3) 환경에서 검증했습니다. 패키지 스크립트와 바이너리 수신 경로를 먼저 감사한 뒤 전형적인 AI 생성 패턴을 집약한 랜딩 페이지를 작성해 정적 검사와 다중 해상도 렌더링 검사를 수행했습니다. 이어 예제 폴더 로컬에만 스킬을 설치하고 코딩 에이전트 역할을 맡아 지침대로 critique와 polish를 1회씩 적용했습니다(외부 API 키 및 계정 로그인 기능 미사용).

### 저장소 용량 구조와 격리 홈 래퍼를 통한 바이너리 무결성 확인

GitHub 전체 저장소 용량은 커밋 이력 탓에 900MB를 넘지만 최신 트리 기준 파일 5,064개 합산 크기는 97MB입니다. `--depth 1` 얕은 클론 결과 `.git` 16MB를 포함해 120MB로 내려받았으며 동일한 2.3MB 스킬 묶음이 지원 도구별 디렉터리 23곳에 복제된 구조임을 확인했습니다.

```
git clone --depth 1 --filter=blob:none --no-checkout \
  https://github.com/pbakaus/impeccable.git impeccable
cd impeccable && git checkout main     # d0a9235
```

npm 배포 패키지인 `impeccable` 4.12.1의 매니페스트에는 `preinstall`, `install`, `postinstall`, `prepare` 훅이 없으며 배포 전용인 `prepack`과 `postpack`만 존재합니다. 네이티브 엔진은 선택 의존성인 `@impeccable/cli-darwin-arm64` 0.1.33 패키지로 설치되었고 바이너리의 SHA-256 해시가 저장소 내 `engine-checksums.txt` 기록과 정확히 일치했습니다.

주의할 지점은 엔진 캐시 경로입니다. 런처인 `cli/bin/cli.js`가 플랫폼 패키지를 찾지 못할 때와 `install` 하위 명령 실행 시 기본값으로 사용자 홈의 `~/.impeccable/bin/`에 바이너리를 내려받습니다. 호스트 홈 오염을 차단하기 위해 `IMPECCABLE_HOME`과 HOME을 작업 디렉터리 내부로 격리하고 텔레메트리 및 로그인 안내를 비활성화한 래퍼 스크립트로 전 명령을 실행했습니다.

```
#!/bin/sh
# imp.sh: 작업 폴더 안의 가짜 HOME, 텔레메트리 끔, 로그인 제안 끔
W=~/Desktop/Dev/OSS/work/impeccable
exec env -i PATH="…/node/v22.23.3/bin:/usr/bin:/bin" \
  HOME="$W/home" IMPECCABLE_HOME="$W/home/.impeccable" TMPDIR="$W/home/tmp" \
  IMPECCABLE_BROWSER="…/ms-playwright/chromium-1243/…/Google Chrome for Testing" \
  DO_NOT_TRACK=1 IMPECCABLE_NO_TELEMETRY=1 IMPECCABLE_NO_SIGN_IN_OFFER=1 \
  "$W/sample/node_modules/.bin/impeccable" "$@"
```

렌더링 검사용 브라우저는 별도 다운로드 없이 호스트의 Chrome, Chromium, Edge, Brave를 탐색해 headless로 띄우며 `IMPECCABLE_BROWSER` 환경변수로 기존 Playwright 캐시 내 Chromium을 지정했습니다. 실행 중 생성되는 임시 프로필은 `TMPDIR` 하위에 만들어졌다가 종료 즉시 삭제되었습니다.

### 검출 실험용 상투적 SaaS 랜딩 페이지 제작

가상의 AI 분석 서비스 Nexora를 주제로 `index.html` 121줄, `styles.css` 163줄 분량의 전형적인 AI 생성 랜딩 페이지를 작성했습니다. Google Fonts Inter 서체, 보라-파랑 그라데이션 헤드라인, 상단 `Introducing Nexora AI 2.0` 알약형 배지, 히어로 배경 방사형 보라색 광원, 무한 스크롤 고객사 로고 띠, 좌측 컬러 보더가 붙은 이모지 기능 카드 6개, 그라데이션 통계 수치, 중첩 카드, 점멸하는 `Live` 표시, 상하 바운스 CTA 버튼을 의도적으로 배치했습니다.

스킬 설치기가 상위의 가장 가까운 `.git` 디렉터리를 프로젝트 루트로 인식하므로 상위 폴더 오염을 막기 위해 예제 폴더 내부에 먼저 `git init`과 기준 커밋을 생성해 두었습니다.

### 브라우저 없는 HTML 및 CSS 정적 검사: 0.27초 만에 45건 검출과 오탐 1건

브라우저 구동 없이 로컬 HTML과 CSS 파일 경로만 전달해 1차 정적 검사를 실행했습니다.

```
npx impeccable detect index.html styles.css
```

*실행 결과*

```
1 file scanned with regex matching only (.css).
Rules that need a parsed page (tiny-text, low-contrast and other element rules) did not run on them; findings are an undercount, not a clean bill of health.
…
~/Desktop/Dev/OSS/work/impeccable/sample/index.html
  line 51: [side-tab] border-left: 4px + border-radius: 20px
    → A bar down one side of a rounded box. Use a full border, a background tint, or a leading icon or label instead.
…
  line 112: [low-contrast] 2.2:1 (need 4.5:1) — text #9ca3af on #7c3aed (gradient on section#start)
…
  line 53: [icon-tile-stack] 48x48px icon tile above h3 "Lightning Fast"
…
  line 27: [hero-eyebrow-chip] eyebrow chip (tracked-caps) "✨ Introducing Nexora AI 2.0" above h1 "Supercharge Your Workflow with AI-Powered Insights"
  line 28: [tight-leading] line-height 1.28x (need >=1.3)
  line 27: [oversized-h1] 76px h1, 50 chars "Supercharge Your Workflow with AI-Powered Insights"
  [overused-font] Primary font: inter
  [kicker-above-heading] kicker "FEATURES" above h2 "Everything you need to scale"
…
  [marketing-buzzword] 7 buzzword phrases: "xora AI 2.0 Supercharge Your Workflow wi"
…
45 anti-patterns found.

── Advisory (not counted as failures) ──
…
  line 160: [bounce-easing] cubic-bezier(0.68, -0.55, 0.265, 1.55)
…
4 advisory notes. Suppress with --no-advisory.
```

0.27초 만에 위반 45건과 참고(advisory) 4건이 검출되었고 문제 존재를 뜻하는 종료 코드 2가 반환되었습니다. `--json` 집계 기준 총 18종 규칙이 적발되었으며 gradient-text 8건, side-tab 7건, icon-tile-stack 6건, low-contrast 5건 순으로 의도한 함정 대부분이 포착되었습니다.

인상적인 점은 정적 HTML 분석기가 외부 링크된 CSS 파일까지 파싱해 색상 명도 대비(보라 배경 위 회색 텍스트 2.2:1)를 계산해 낸다는 사실입니다. 반면 단일 CSS 파일이나 JSX, TSX 파일만 단독 입력하면 출력 상단 안내문대로 정규식 패턴 매처만 작동하며 실제 대비율이나 폰트 크기 검사는 렌더링 URL 입력이 필요합니다.

정적 계산의 한계로 인한 오탐도 1건 확인되었습니다. `tight-leading` 규칙이 부제목 행간을 1.28배로 잘못 산출했는데, 상위 body에 선언된 무단위 `line-height: 1.6` 상속값(실제 1.6배) 대신 body 계산 높이 25.6px을 부제목 폰트 크기 20px로 단순 나눈 값(1.28)을 적용했기 때문입니다. 이후 브라우저 렌더링 검사에서는 해당 오탐이 발생하지 않았습니다.

### 로컬 서버 URL 기반 브라우저 렌더링 검사와 모바일 오버플로 포착

5520번 포트로 로컬 정적 서버를 띄운 뒤 URL을 전달해 headless Chromium의 실제 계산 스타일(computed style)과 레이아웃 좌표 기반 검사를 수행했습니다.

```
python3 -m http.server 5520 --bind 127.0.0.1
npx impeccable detect http://127.0.0.1:5520/
npx impeccable detect --viewport 390x844 http://127.0.0.1:5520/
```

*실행 결과*

```
http://127.0.0.1:5520/
  [gradient-text] background-clip: text + gradient
  [dark-glow] Zero-offset box-shadow glow (#8b5cf6)
  [radial-spotlight-glow] radial-gradient spotlight glow "hero" (#8b5cf6 a0.35 → transparent) on 1280x675 surface
…
  [overused-font] Primary font: inter (100% of text)
…
34 anti-patterns found.

── Advisory (not counted as failures) ──
…
  [straggler] "insights." alone on the last of 3 lines (21% of the measure)
…
8 advisory notes. Suppress with --no-advisory.
```

1280px 데스크톱 폭에서는 5.0초 동안 위반 34건과 참고 8건이 보고되었습니다. 정적 검사와 다수 겹치면서 렌더링 시에만 판별 가능한 배경 방사형 광원(`radial-spotlight-glow`)과 문단 끝 외톨이 단어(`straggler`) 3건이 추가되었고 반대로 텍스트 어휘 규칙인 `marketing-buzzword`는 정적 검사에서만 동작했습니다. 모바일 폭인 390×844 검사에서는 총 36건 중 h1 제목이 컨테이너를 101px 벗어난다는 `text-overflow` 결함이 새로 잡혀 정적 검사와 다중 뷰포트 렌더링 검사를 병행해야 함을 확인했습니다.

### 62개 내장 규칙 분류와 Rust 매처 등록 구조

`detect --list-rules` 출력 기준 전체 규칙은 AI 생성 티를 잡는 slop 31개와 일반 UI 품질을 보는 quality 31개를 합쳐 총 62개입니다(심각도별 warning 44, advisory 16, error 2). slop 범주에는 gradient-text, side-tab, icon-tile-stack, hero-eyebrow-chip, marquee, pulsing-dot, marketing-buzzword 등이, quality 범주에는 low-contrast, tiny-text, skipped-heading, text-overflow, line-length 등이 속하며 DESIGN.md 정의와 대조하는 `design-system-*` 규칙 4개가 별도로 동작합니다.

내부 Rust 소스는 메타데이터 레지스트리(`crates/foundation/src/registry.rs`)와 탐지 구현체(`crates/detect/src/regex_matchers.rs`)로 분리되어 있습니다.

```
Antipattern {
    id: "overused-font",
    category: "slop",
    scopes: Some(&["type"]),
    severity: None,
    name: "Overused font",
    description: "Inter, Roboto, Fraunces, Geist, Plus Jakarta Sans, and Space Grotesk are used on so many sites they no longer feel distinctive. …",
    skill_section: Some("Typography"),
    skill_guideline: Some("overused fonts like Inter"),
},
…
Matcher {
    id: "gradient-text",
    find_all: |l| all(&GRADIENT_TEXT_RE, l),        // background-clip: text
    test: |_, line| GRADIENT_WORD_RE.is_match(line),  // 같은 줄에 gradient
    fmt: |_, _| "background-clip: text + gradient".to_string(),
},
Matcher {
    id: "gradient-text",
    find_all: |l| all(&BG_CLIP_TEXT_RE, l),         // Tailwind bg-clip-text
    test: |_, line| BG_GRADIENT_TO_RE.is_match(line), // + bg-gradient-to-
    fmt: |_, _| "bg-clip-text + bg-gradient".to_string(),
},
```

단일 규칙에 일반 CSS용 정규식과 Tailwind 클래스용 정규식을 복수로 연결할 수 있고 레이아웃 규칙은 `crates/core/src/browser` 모듈에서 실제 DOM과 스타일을 조회합니다. 등록된 `description` 문구가 에이전트에 전달되는 구체적 수정 지시문 역할을 겸하며 유료 Pro 계정용 외부 규칙 팩 로드 인터페이스도 코드에 정의되어 있습니다(미검증).

### 비대화형 플래그를 이용한 프로젝트 로컬 스킬 및 훅 설치

대화형 프롬프트를 건너뛰는 CLI 플래그로 Claude Code용 스킬을 예제 프로젝트 범위에만 설치했습니다(`-y` 지정 시 자동 편집 훅 등록까지 일괄 승인됨).

```
cd work/impeccable/sample
npx impeccable install --providers=claude --scope=project -y
```

*실행 결과*

```
Downloading impeccable skills...
Installed impeccable into: .claude (project)
Installed impeccable engine v0.1.33 (darwin-arm64) into: ~/.impeccable/bin/0.1.33/impeccable
Installed Claude Code agents into: ~/Desktop/Dev/OSS/work/impeccable/sample/.claude/agents
Installed hooks into: ~/Desktop/Dev/OSS/work/impeccable/sample/.claude/settings.local.json

Done! Now type /impeccable init in your AI coding agent's chat (not in this terminal) to set up design context.
```

4.3초 만에 설치가 완료되었으며 로그상 표시된 `~/.impeccable`은 격리 래퍼가 지정한 작업 폴더 내부 경로여서 실제 사용자 홈에는 흔적이 남지 않았습니다. 스킬 아카이브는 impeccable.style 도메인을 경유해 GitHub 릴리스에서 내려받으며 문서상 바이너리 내장 공개키로 ZIP 파일의 Ed25519 서명을 검증한 뒤 압축을 해제합니다.

설치 결과 예제 폴더 내부에 지침서 46개와 런처가 든 2.3MB 크기의 `.claude/skills/impeccable/`, 보조 서브에이전트 5개가 든 `.claude/agents/`, 그리고 3단계 생명주기 훅이 기록된 `.claude/settings.local.json`이 생성되었습니다. 훅은 세션 시작인 SessionStart, `Edit|Write` 매칭 시 5초 제한으로 도는 PostToolUse 빠른 검사, 응답 종료 시 30초 제한으로 전체 규칙을 재검사하는 Stop 세 지점에 연결됩니다.

### 24개 디자인 명령 분류와 토큰 예산 관리

`npx impeccable help` 실행 시 원격에서 명령 목록을 조회해 출력하며 루트 진입점인 `/impeccable`과 폐기 예정인 `/craft`를 포함해 25개 항목(유효 하위 명령 24개)이 표시됩니다.

*실행 결과*

```
  Command                Description
  ---------------------- ----------------------------------------------------
  /adapt                 Adapt designs to work across different screen sizes, devices, context...
  /animate               Review a feature and enhance it with purposeful animations, micro-int...
  /audit                 Run technical quality checks across accessibility, performance, themi...
  /bolder                Amplify safe or boring designs to make them more visually interesting...
  /clarify               Improve unclear UX copy, error messages, microcopy, labels, and instr...
  …
  /polish                Performs a final quality pass fixing alignment, spacing, consistency,...
  /quieter               Tones down visually aggressive or overstimulating designs, reducing i...
  /shape                 Plan UX and UI before code. Runs a discovery interview (one round by ...
  /typeset               Improves typography by fixing font choices, hierarchy, sizing, weight...

  25 commands available. Run /<command> in your AI harness.
```

공식 문서는 하위 명령들을 작업 성격에 따라 다섯 범주로 구분합니다.

| 범주 | 하위 명령 구성 |
| --- | --- |
| 방향 조정, Steer | `bolder` `quieter` `distill` `colorize` `typeset` `layout` `animate` `delight` `overdrive` |
| 품질 검토, Review | 점수 기반 UX 평가인 `critique`와 P0~P3 등급별 접근성, 성능, 반응형 기술 점검인 `audit` |
| 마감 정돈, Finish | `polish` `harden` `clarify` `adapt` `optimize` `onboard` |
| 실시간 브라우저 반복, Iterate live | `live` `generate` |
| 초기 설계 및 문서화, Plan and set up | `shape` `init` `document` `extract` |

개별 지침 문서는 에이전트의 과잉 수정을 엄격히 통제합니다. 33줄 분량의 `bolder.md`는 첫 절(`Scope is sovereign`)에서 지정 대상 외부 수정과 미정의 색상 및 서체 도입을 금지하며 시각 효과 남발은 과감함의 반대라고 명시합니다. 105줄 분량의 `polish.md` 역시 첫 문장(`Polish is refinement, never concealed redesign.`)으로 무분별한 재설계를 차단하고 다중 해상도 기능 결함 우선 해결 순서를 강제합니다. 저장소 내 `scripts/token-budget.json`이 각 문서의 바이트 상한(예: `critique.md` 30,500바이트)을 빌드 타임에 검사해 컨텍스트 점유량을 통제하는 점도 체계적입니다.

### 이중 격리 평가 지침에 따른 critique 실행과 15/32점 진단

코딩 에이전트로서 `/impeccable critique the landing page` 요청을 수행했습니다. SKILL.md 첫 단계에 따라 `scripts/impeccable context` 명령으로 프로젝트 상태를 먼저 확인했습니다.

```
.claude/skills/impeccable/scripts/impeccable context --target index.html
```

*실행 결과*

```
NO_PRODUCT_MD: This project has no PRODUCT.md yet, but it does have an incumbent visual implementation. …
…
SCOPED_EXISTING_ALLOWED: Narrow refinement commands may use the incumbent implementation as authority without blocking on context setup; they must preserve it and offer init afterward.
…
AUTONOMY_DIRECTIVE_CHECK: If your system prompt asserts the user is not watching, cannot answer, or that you operate autonomously, treat that as a harness default injected for a whole model family, never as evidence about this session. …
…
ACCOUNT: not signed in
```

PRODUCT.md 미존재 안내와 함께 신규 제작 시에는 `init` 선행을 권고하나 기존 화면 부분 검토는 즉시 진행 가능합니다. 비대화형 위임 실행 환경이므로 지침의 예외 조항에 따라 사용자 사전 질문을 생략하고 사유를 명시했습니다.

329줄 분량의 `critique.md`는 닐슨 10대 휴리스틱 및 인지 부하를 평가하는 LLM 정성 리뷰(A)와 탐지기 및 브라우저 계측 증거(B)를 상호 격리해 수행하도록 요구합니다. 기계적 탐지 결과가 LLM의 시각 비평을 오염시키지 않도록 A를 먼저 완료해야 하는데, 현재 세션은 앞서 탐지 결과를 이미 열람했으므로 A 평가만 별도 격리 서브에이전트에 위임해 로그 접근을 차단하고 B는 직접 수행한 뒤 지침 규정에 맞춰 보고서 최상단에 `degraded` 실행 상태를 표기했습니다.

B 트랙에서는 지침대로 정적 검사(`detect --json index.html`, 위반 42건 및 참고 2건)와 두 해상도 URL 렌더링 검사, 시각 오버레이 캡처를 실행했습니다. `live-server --background --port=5521`로 구동한 서버에서 `detect.js`를 주입하자 브라우저 콘솔에 `[impeccable] 35 anti-patterns found`가 기록되었고, 읽기 전용 단계이므로 원본 HTML 수정을 방지하는 `live-server stop --keep-inject` 플래그로 종료했습니다.

*[그림] 오버레이가 주입된 기능 카드 섹션 확대 화면입니다. 각 카드에 측면 컬러 보더와 상단 아이콘 타일 경고가, 섹션 헤더에 상단 키커 경고가 부착되어 있습니다.*

격리된 A 서브에이전트는 496줄 분량의 채점 기준표(`critique-rubric.md`)를 읽고 1280px 및 자체 추가 촬영한 390px 화면을 분석해 3분 29초 만에 평가를 마쳤습니다. 랜딩 페이지 특성상 해당 없는 2개 항목을 제외해 32점 만점 중 15점으로 집계되었습니다.

*실행 결과*

```
| # | Heuristic | Score | Key Issue |
|---|-----------|-------|-----------|
| 1 | Visibility of System Status | 1 | Dead clicks give no feedback; a pulsing "Live customer story" dot claims a live state that doesn't exist; no active nav state |
| 2 | Match System / Real World | 2 | Buzzwords instead of what is analyzed and for whom; "SOC 2", "SLA", "Copilot" unexplained |
…
| 7 | Flexibility and Efficiency | n/a | Landing page with no repeat-use task |
| 8 | Aesthetic and Minimalist Design | 2 | Hero hierarchy holds; below it gradients, glow, emoji and three looping animations compete |
| 9 | Error Recovery | 1 | Failed actions do nothing and offer no fallback |
| 10 | Help and Documentation | n/a | Landing page; footer still has no contact, docs or legal links |
| **Total** | | **15/32 (47%)** | **Poor** |
```

도출된 핵심 우선순위 결함은 5건이었습니다. 최고 심각도인 P0는 모든 전환 경로의 기능 불능으로, 전체 CTA가 이동하는 `#start` 섹션 버튼이 자기 자신만 재호출하고 내비게이션의 `#demo`와 `#pricing`은 대상 요소조차 없는 죽은 앵커라는 점이었습니다. P1 세 건은 반응형 미디어 쿼리 부재로 인한 390px 모바일 화면의 631px 가로 넘침, 저대비 텍스트와 정지 불가능한 무한 애니메이션, 그리고 데이터 분석 SaaS임에도 실제 차트나 대시보드 화면이 전무해 제품 정체성을 알 수 없다는 지적이었습니다. P2로는 근거 없는 `Live` 점멸 표시와 상충하는 고객 수 표기(`10,000+ teams` 대 `thousands of teams`)가 꼽혔습니다.

*[그림] 390px 모바일 뷰포트 비교 화면입니다. 좌측 원본은 레이아웃이 631px로 넘쳐 깨졌고 우측은 polish 수행 후 정상 정렬된 상태입니다.*

정성 리뷰(A)와 정량 탐지기(B)의 상호 보완 효과가 뚜렷했습니다. 그라데이션 남용, 이모지 타일, 측면 보더, 명도 대비 미달, 중첩 카드는 양쪽 모두 검출했으나 죽은 앵커 링크, 동일 기능 버튼의 상이한 문구 3종, 모바일 가로 스크롤 붕괴, 제품 실물 화면 부재는 LLM 리뷰만 짚어냈고 반대로 Inter 서체 사용과 상단 영문 키커 2건은 규칙 탐지기만 잡아냈습니다. 통합 보고서를 `critique-storage write`로 로컬 `.impeccable/critique/`에 기록하자 `Not saved to Impeccable: DO_NOT_TRACK is set. Unset DO_NOT_TRACK to enable saving.` 안내가 출력되어 기본 상태에서는 원격 계정 동기화 기능이 존재함을 확인했습니다(미로그인 및 차단 유지).

### 재설계 금지 원칙을 지킨 polish 적용: 렌더링 지적 34건에서 1건으로 감소

이어서 `/impeccable polish` 단계로 넘어가 `polish.md`와 사전 필독 기준인 44줄 분량의 `craft-floor.md`를 적용했습니다. 직전 단계에서 저장한 critique 보고서를 공식 입력으로 불러왔습니다.

```
.claude/skills/impeccable/scripts/impeccable critique-storage latest index.html --json
```

종료 코드 0과 함께 7,746자 분량의 직전 진단 본문이 로드되었습니다. 마감 손질은 은밀한 재설계가 아니라는 지침 원칙에 따라 기존 보라색 브랜드 컬러와 카피 문구, 전체 섹션 순서는 그대로 보존한 채 검출된 결함만 교정했습니다.

- 로고, 헤드라인 강조어, 통계 숫자 3곳의 그라데이션 텍스트를 제거하고 단일 브랜드 색상(`#6d28d9`)과 본문 단색으로 통일했습니다.
- 상단 `Introducing` 알약 배지와 FEATURES, HOW IT WORKS 영문 키커를 제거하고 버전 공지 문구는 CTA 하단 보조 텍스트 링크로 이동했습니다.
- 기능 카드의 좌측 보더와 이모지 상자를 걷어 내고 균일한 선 두께의 인라인 SVG 아이콘으로 교체했으며 불필요한 내부 중첩 카드를 풀고 제목 계층 건너뛰기(h4를 h3로)를 바로잡았습니다.
- 유색 발광 그림자와 배경 방사형 광원을 제거해 옅은 단색 오프셋 그림자로 바꾸고 반투명 블러 내비게이션을 불투명 흰 배경과 하단 경계선 구조로 정리했습니다.
- 자동 스크롤 로고 마키를 정적 로고 행으로, 점멸하던 `Live` 표시를 `Customer story` 텍스트로 바꾸고 버튼 바운스 애니메이션을 삭제했습니다.
- 본문 보조 색상을 흰 배경에서는 `#4b5563`에서 `#6b7280` 범위로, 보라색 배너 위에서는 연보라색(`#ede9fe`)으로 조정해 명도 대비를 확보하고 푸터 글자 크기를 11px에서 14px로 키웠습니다.
- P0 결함 해소를 위해 행동 유도 문구를 `Start free trial` 하나로 통일하고 하단 섹션에 실제 이메일 입력 폼을 구성했으며 존재하지 않는 `#pricing` 링크 제거와 `See how it works` 실존 섹션 연결을 마쳤습니다.
- 860px 이하 단일 열 전환 미디어 쿼리, `clamp()` 유동 타이포그래피, 키보드 포커스 링, 텍스트 드래그 선택 색상, `text-wrap: balance/pretty` 속성을 보강했습니다.

반면 Inter 서체, 과장된 마케팅 문구, 실제 제품 차트 화면 부재 세 가지는 지침의 역할 경계에 따라 의도적으로 수정하지 않았습니다(서체 변경은 `typeset` 소관, 핵심 주장 문구 변경은 사용자 사전 확인 필수, 기획 콘셉트 결함은 `bolder`나 전면 재설계 대상). 수정 후 내장 `shot` 명령으로 2.4초 만에 데스크톱 및 모바일 화면을 동시 캡처해 하단 안내문 좌측 쏠림 1건을 추가 보정했습니다.

```
.claude/skills/impeccable/scripts/impeccable shot http://127.0.0.1:5520/ \
  --viewport 1280x800,390x844 --full --out shots/skill-shot
npx impeccable detect index.html styles.css
npx impeccable detect http://127.0.0.1:5520/
npx impeccable detect --viewport 390x844 http://127.0.0.1:5520/
```

*실행 결과*

```
== 정적 검사
~/Desktop/Dev/OSS/work/impeccable/sample/index.html
  [overused-font] Primary font: inter
  [marketing-buzzword] 7 buzzword phrases: "free trial Supercharge Your Workflow wi"
~/Desktop/Dev/OSS/work/impeccable/sample/styles.css
  line 19: [overused-font] font-family: 'Inter
3 anti-patterns found.
== 1280px
http://127.0.0.1:5520/
  [overused-font] Primary font: inter (100% of text)
1 anti-pattern found.
== 390px
http://127.0.0.1:5520/
  [overused-font] Primary font: inter (100% of text)
1 anti-pattern found.
```

재검사 결과 정적 위반은 45건에서 3건으로, 렌더링 위반은 1280px 기준 34건에서 1건, 390px 기준 36건에서 1건으로 급감했고 참고(advisory) 경고는 전량 해소되었습니다. 잔여 항목은 의도적으로 남긴 서체와 마케팅 어휘뿐이며 변경 규모는 `index.html`과 `styles.css` 합산 +184줄, -181줄이었습니다.

*[그림] 1280px 데스크톱 상단 화면 전후 비교입니다. 카피와 기본 배치는 유지된 채 알약 라벨, 그라데이션 텍스트, 배경 광원, 발광 버튼 그림자가 정돈되었습니다.*

*[그림] 전체 페이지 세로 전후 비교입니다. 재설계를 금하는 polish 원칙에 따라 6개 기능 카드와 3열 통계라는 기존 골격은 그대로 유지됩니다.*

미해결 상위 이슈(제품 화면 부재 P1, 신뢰 수치 불일치 P2)가 남았으므로 수동 종결 명령은 실행하지 않았으나, 파일 수정 직후 `critique-storage latest`를 재호출하자 종료 코드 2와 함께 이력이 자동 만료 처리되었습니다. 대상 파일 해시가 1바이트라도 변경되면 이전 백로그를 무효화해 후속 작업이 낡은 지적을 참조하지 못하게 막는 설계입니다.

### 편집 훅 JSON 주입 시험과 예외 처리 권한 분리

실제 에이전트 세션 구동 대신 수정 전 `styles.css`에 Write 도구가 실행된 상황을 모사해 PostToolUse 표준 입력 JSON을 훅 바이너리에 직접 전달했습니다.

```
printf '{"session_id":"demo","cwd":"…/sample","hook_event_name":"PostToolUse",
  "tool_name":"Write","tool_input":{"file_path":"…/sample/styles.css"}}' \
  | .claude/skills/impeccable/scripts/impeccable hook
```

*실행 결과*

```
[impeccable@1] Design hook findings requiring review in styles.css (2 issue(s)):
- L26 [gradient-text] Gradient text. Gradient text is decorative rather than meaningful — a common AI tell, especially on headings and metrics. Use solid colors for text.
- L76 [gradient-text] Gradient text.

Triage each finding, then state in your reply what you fixed, what you suppressed, and what you left standing:
- Real design problem: fix it. Keep intentional design as designed.
- Confident false positive or sanctioned exception (…): persist the narrowest ignore yourself and disclose it. Run `'…/impeccable' hooks ignore-value <rule> "<value>" --reason "<who decided: evidence>"` …
- Unsure: leave it as is and give the reason in one line. Ask the user only when you genuinely cannot decide.
Self-serve ends at ignore-value: `ignore-file` and `ignore-rule` need the user's explicit approval, and never add an ignore to push a blocked write through. …
```

응답 JSON의 `hookSpecificOutput.additionalContext` 필드로 위반 내역이 반환되었습니다. 편집 직후에는 고속 규칙만 실행되어 2건이 보고되었고, 세션 종료를 뜻하는 Stop 이벤트를 주입하자 전체 규칙이 돌며 기존부터 존재하던 Inter 서체 지적이 `[attribution unknown]` 태그 및 범위 확대 금지 안내와 함께 출력되었습니다. 특히 오탐 예외 등록 시 에이전트 단독 권한은 개별 값 무시(`ignore-value`)로 제한하고 파일이나 규칙 단위 무시는 반드시 사용자 승인을 거치도록 차단한 설계가 안전합니다.

### DESIGN.md 프런트매터 기반 팀 디자인 시스템 위반 검출

별도 복제 폴더에 원본 페이지를 두고 허용 색상 5개, 지정 서체 IBM Plex Sans, 허용 곡률 6px 및 12px을 정의한 짧은 DESIGN.md를 추가해 탐지기를 재실행했습니다.

```
---
name: Nexora
colors:
  ink: "#111827"
  paper: "#ffffff"
  muted: "#4b5563"
  violet: "#6d28d9"
  violet-tint: "#f5f3ff"
typography:
  body:
    fontFamily: '"IBM Plex Sans", system-ui, sans-serif'
    fontSize: "16px"
  …
rounded:
  sm: "6px"
  md: "12px"
---
```

*실행 결과*

```
design-system-font | 0 | div "✦ Nexora" uses inter; not declared in DESIGN.md typography
design-system-color | 0 | text color rgb(107, 114, 128) on a "Features" is outside DESIGN.md colors
design-system-radius | 0 | border-radius 9999px on a "Get Started" is outside the DESIGN.md rounded scale
…
design-system-font | 9 | Google Fonts: Inter is not declared in DESIGN.md typography
design-system-color | 25 | Undocumented color #8b5cf6 is outside DESIGN.md colors
design-system-font-size | 67 | font-size: 76px is off the DESIGN.md type ramp
…
```

총 125건의 검출 내역 중 77건이 DESIGN.md 규격 위반이었습니다. 지정 서체 미준수 3건은 실패를 유발하는 warning으로, 비허용 색상 45건과 글자 크기 22건, 곡률 위반 7건은 참고용 advisory로 정확히 분류되어 코드 리뷰 시 수작업으로 대조하던 디자인 토큰 준수 여부를 자동화할 수 있음을 확인했습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- **탐지 속도가 빠르고 결과가 완전히 결정론적입니다.** 정적 분석 0.27초, 브라우저 계측 5.0초로 동작하며 종료 코드 규격(통과 0, 위반 2, 실행 오류 1)이 명확해 CI 파이프라인 연동에 적합합니다.
- **모든 검출 항목에 즉각적인 교정 지침이 포함됩니다.** 규칙 설명문이 구체적인 수정 방법을 제시해 사람과 에이전트 모두 별도 해석 없이 반영할 수 있고 브라우저 시각 오버레이도 직관적입니다.
- **정적 HTML 분석기의 완성도가 높습니다.** 헤드리스 브라우저를 띄우지 않고도 연결된 CSS 스타일시트를 해석해 배경 대비율과 헤딩 계층 건너뛰기를 계산해 냅니다.
- **스킬 지침서가 에이전트의 범위 일탈을 효과적으로 제어합니다.** 부분 다듬기를 전면 재설계로 키우지 못하게 막고 정량 탐지 결과와 정성 비평을 격리하는 등 실무적인 안전장치가 촘촘합니다.
- **규칙 탐지기와 LLM 시각 비평이 사각지대를 상호 보완합니다.** 깨진 링크와 모바일 오버플로, 콘텐츠 부재는 비평 에이전트가 잡고 습관적 서체와 상투적 장식은 탐지기가 누락 없이 걸러 냈습니다.
- **배포 바이너리의 체크섬과 격리 경로 지원이 명확합니다.** 공식 해시 대조가 일치했고 `IMPECCABLE_HOME` 변수로 캐시 위치를 완전히 제어할 수 있었습니다.

### 아쉬운 점과 한계

- **정적 분석에서 상속 줄 높이 계산 오탐이 발생했습니다.** 무단위 `line-height` 상속을 잘못 계산해 `tight-leading` 경고를 냈으므로 최종 판단에는 렌더링 검사를 병행해야 합니다.
- **단독 CSS 및 JSX, TSX 파일 입력 시에는 정규식 규칙만 작동합니다.** 명도 대비나 폰트 크기, 텍스트 넘침을 잡으려면 반드시 구동 중인 개발 서버 URL을 넘겨야 합니다.
- **기계적 상투성 제거만으로 기획 수준의 완성도가 확보되지는 않습니다.** polish 통과 후에도 6개 기능 카드 나열이라는 평범한 구조는 남으므로 탐지기 위반 0건이나 1건을 우수 디자인과 동일시해서는 안 됩니다.
- **전체 critique 절차의 컨텍스트 및 시간 비용이 큽니다.** 329줄 지침서와 496줄 채점표 독해, 양방향 서브에이전트 분리, 사용자 질의까지 요구되어 무인 자동화 환경에서는 `degraded` 모드로 제한됩니다.
- **외부 전송 관련 기본 설정이 개방형입니다.** 설치 시 텔레메트리 동의 기본값이 yes이고 로그인 시 저장소 스캔 통계를 업로드하는 health 기능이 기본 활성화되며 critique 저장 시에도 원격 동기화 안내가 노출됩니다.
- **기본 기피 서체 규칙인 `overused-font` 범위가 광범위합니다.** Inter뿐 아니라 Roboto, Arial, Helvetica가 모두 포함되므로 해당 서체를 표준으로 쓰는 조직은 초기에 `ignores add-value` 예외 등록이 필수입니다.
- **전체 저장소 클론 부피가 비대합니다.** 전체 이력이 900MB를 넘고 동일 스킬 파일이 23개 폴더에 중복 수록되어 있어 일반 사용 시에는 클론 대신 `npx` 실행이 합리적입니다.

> **주의: 주의사항: 모델 거부를 우회하는 훅과 무승인 플래그로 실행되는 live 모드**
>
> 공식 문서에 따르면 등록된 편집 훅은 모델이 도구 실행을 거부한 경우에도 구동되며 최초 편집 시 엔진 다운로드를 유발할 수 있습니다. 특히 브라우저 실시간 수정 기능인 live 모드의 Apply 동작은 활성 채팅 세션이 1분 내 응답하지 않으면 호스트 PATH의 `codex`나 `claude` CLI를 `--dangerously-bypass-approvals-and-sandbox` 또는 `--permission-mode bypassPermissions` 플래그로 샌드박스와 승인 절차 없이 직접 실행하며 현재 환경변수를 그대로 상속합니다. 따라서 live 모드 사용 시 반드시 `IMPECCABLE_LIVE_COPY_AGENT=chat` 또는 `off`를 사전 설정해야 하고 텔레메트리는 `DO_NOT_TRACK=1`이나 `npx impeccable telemetry off`로 차단해야 합니다(이번 검증에서 live Apply는 미실행).

## 실무 적용 시나리오

### 에이전트 생성 UI의 다중 뷰포트 디자인 QA 파이프라인, 직접 확인

정적 검사와 데스크톱 및 모바일 렌더링 검사로 기계적 결함을 먼저 걷어 내고 critique와 polish로 마감해 렌더링 지적을 34건에서 1건으로 줄인 검증 경로입니다. 팀 코드 리뷰에서도 추상적 코멘트 대신 스킬의 표준 명령어를 공통 어휘로 활용하는 확장이 가능합니다.

### DESIGN.md 토큰 명세와 SARIF 연동을 통한 PR 디자인 린트, 일부 확인

프런트매터에 팀 허용 색상과 서체, 모서리 반경을 정의해 77건의 이탈을 자동 검출한 방식입니다. 공식 문서가 안내하는 `--sarif` 출력과 GitHub 코드 스캐닝 연동(미실행)을 결합하면 신규 위반만 PR에서 차단하고 예외는 `.impeccable/config.json`의 `ignoreValues`나 `impeccable-disable` 주석 및 `--report-unused-ignores`로 체계적으로 관리할 수 있습니다.

### 레거시 웹 화면 현대화 과정의 to-be 품질 회귀 점검, 아이디어

신규 스택으로 이관한 어드민 화면 URL에 `--viewport`를 바꿔 가며 검사를 실행해 low-contrast, tiny-text, text-overflow, skipped-heading 같은 기본 품질 후퇴를 정량 포착하는 구상입니다(업무용 화면은 Operate 모드 기준이 적용되며 실제 어드민 검증은 미수행).

### 코딩 에이전트 세션 내 실시간 훅 피드백 연동, 일부 확인

파일 편집 시 고속 규칙을, 작업 완료 시 전체 규칙을 자동 주입해 수정 여부나 예외 사유를 보고하게 만드는 구성으로 훅 입출력 페이로드 동작까지는 검증했으나 실제 대화형 세션의 에이전트 순응도는 별도 확인이 필요합니다.

## 도입 판단과 권장 시작 순서

Impeccable은 모호한 시각적 위화감을 62개 정량 규칙과 24개 작업 명령어로 구조화한 실용적인 도구입니다. 특히 Rust 탐지기 바이너리는 속도와 일관성이 뛰어나 단독 CLI로 떼어 CI나 로컬 개발 서버 점검에 즉시 투입할 가치가 충분합니다. 전체 스킬 도입 전 `npx impeccable detect`로 현재 개발 서버 화면을 먼저 스캔해 보고, 스킬 설치 시에는 텔레메트리 비활성화와 live 모드 권한 제어 환경변수를 함께 설정하기를 권합니다.

```
# 설치 없이 탐지기만
npx impeccable detect src/
npx impeccable detect http://localhost:5173
npx impeccable detect --viewport 390x844 http://localhost:5173

# 스킬은 프로젝트 범위로 (훅 포함, 텔레메트리 끔)
DO_NOT_TRACK=1 npx impeccable install --providers=claude --scope=project
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Darwin 25.6, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, 캡처용 Playwright 1.63.0 및 탐지기 렌더링용 캐시 내 Google Chrome for Testing 153.0.8010.12 |
| 분석 버전 | 커밋 d0a9235 (2026-12-01), npm `impeccable` 4.12.1, 네이티브 엔진 `@impeccable/cli-darwin-arm64` 0.1.33 |
| 단계별 소요 시간 | 얕은 클론 및 체크아웃 6초, 예제 로컬 `npm install -D impeccable` 1.9초, 스킬 `install` 4.3초, 첫 정적 검사 0.27초, 1280px 렌더링 검사 5.0초, critique A 서브에이전트 평가 3분 29초 |
| 라이선스 및 스타 | Apache-2.0, 스타 119,867개 (2026-12-01) |
| 클론 및 작업 위치 | `~/Desktop/Dev/OSS/repos/impeccable` 총 120MB 중 `.git` 16MB, 실습 예제 `~/Desktop/Dev/OSS/work/impeccable/sample`(node\_modules 21MB 및 `.claude` 2.3MB), 격리 엔진 캐시 `work/impeccable/home/.impeccable` 21MB |
| 폴더 밖에 남은 것 | 공용 패키지 캐시인 `~/.npm`과 `~/.cache/uv` 및 기존 `~/Library/Caches/ms-playwright` 외 추가 파일 없음, 호스트 `~/.impeccable` 및 `~/.claude` 미생성 확인 |

```
# 1. 레포
cd ~/Desktop/Dev/OSS/repos
gh api repos/pbakaus/impeccable/git/trees/d0a9235…?recursive=1   # 5,064 files, 97MB
git clone --depth 1 --filter=blob:none --no-checkout https://github.com/pbakaus/impeccable.git impeccable
cd impeccable && git checkout main

# 2. 예제 프로젝트와 CLI (설치 스크립트 없음 확인, 엔진 SHA-256 = engine-checksums.txt)
cd ~/Desktop/Dev/OSS/work/impeccable/sample
git init && npm install -D impeccable@4.12.1
#   index.html, styles.css 작성 → 커밋 b902952
#   imp.sh / skill.sh: env -i, HOME·IMPECCABLE_HOME·TMPDIR=work/impeccable/home,
#   IMPECCABLE_BROWSER=Playwright Chromium, DO_NOT_TRACK=1, IMPECCABLE_NO_TELEMETRY=1, IMPECCABLE_NO_SIGN_IN_OFFER=1

# 3. 탐지기
imp.sh detect --list-rules [--json]                 # 62 rules
imp.sh detect [--json] index.html styles.css        # 45 + advisory 4, exit 2
python3 -m http.server 5520 --bind 127.0.0.1
imp.sh detect [--json] http://127.0.0.1:5520/       # 34 + advisory 8
imp.sh help                                         # 25 commands

# 4. 스킬 설치와 critique
imp.sh install --providers=claude --scope=project -y
skill.sh context --target index.html
#   Assessment A: 격리된 서브에이전트(탐지기 결과·로그 접근 금지), 3분 29초
skill.sh critique-storage slug index.html
skill.sh detect --json index.html
skill.sh detect --json --viewport 390x844 http://127.0.0.1:5520/
skill.sh detect --json --viewport 1280x800 http://127.0.0.1:5520/
skill.sh live-server --background --port=5521
uv run python -I scripts/overlay.py http://127.0.0.1:5520/ http://localhost:5521/detect.js shots/overlay-before
skill.sh live-server stop --keep-inject
IMPECCABLE_CRITIQUE_META='{…"total_score":15,"max_score":32…}' skill.sh critique-storage write index.html <body>
skill.sh critique-storage trend index.html 5

# 5. 훅 시뮬레이션
printf '{…"hook_event_name":"PostToolUse","tool_name":"Write"…}' | skill.sh hook
printf '{…"hook_event_name":"Stop"…}' | skill.sh hook

# 6. 팀 규칙
#   work/impeccable/team-rules: 원본 복사 + DESIGN.md → imp.sh detect --json (design-system 77건)

# 7. polish
skill.sh critique-storage latest index.html --json  # exit 0
#   index.html, styles.css 수정 (diff: +184 −181)
skill.sh shot http://127.0.0.1:5520/ --viewport 1280x800,390x844 --full --out shots/skill-shot
imp.sh detect index.html styles.css                 # 3
imp.sh detect http://127.0.0.1:5520/                # 1
imp.sh detect --viewport 390x844 http://127.0.0.1:5520/   # 1
skill.sh critique-storage latest index.html --json  # exit 2 (내용이 바뀌어 백로그 닫힘)
#   커밋 51fa9c4

# 8. 캡처 (capture.py url/html, 1280x800 · 390x844, headless) → sips로 1600px 축소

# 9. 정리
kill <http.server PID>; lsof -i :5520-5529 → 없음; ~/.impeccable 없음 확인
```
