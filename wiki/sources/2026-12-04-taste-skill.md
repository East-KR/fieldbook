---
name: 2026-12-04-taste-skill
description: "원문 글: taste-skill로 관리자 화면과 카페 사이트 제작 비교. 색상, 글꼴, 사진을 뽑는 스크립트와 headless Chrome 검사기, 종료 전 게이트를 묶어 코딩 에이전트가 회사와 가게 사이트를 만들게 하는 디자인 스킬입니다."
metadata:
  type: "article"
  title: "taste-skill로 관리자 화면과 카페 사이트 제작 비교"
  date: "2026-12-04"
  repo: "Leonxlnx/taste-skill"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA", "화면 비교"]
  reading_minutes: 33
  byline: "github.com/Leonxlnx/taste-skill 읽는 데 33분 커밋 952435f (2026-11-27), tasteskill 2.5.1"
  human_page: "../../site/2026-12-04-taste-skill.html"
---

# taste-skill로 관리자 화면과 카페 사이트 제작 비교

색상, 글꼴, 사진을 뽑는 스크립트와 headless Chrome 검사기, 종료 전 게이트를 묶어 코딩 에이전트가 회사와 가게 사이트를 만들게 하는 디자인 스킬입니다.

## 요약

taste-skill은 지침 한 장이 아니라 회사 사이트 제작 키트입니다. 사업 종류를 분류한 뒤 팔레트, 글꼴, 히어로를 스크립트로 뽑고 사진을 구한 다음, 브라우저로 검사해 FAIL이 남으면 작업을 끝내지 못하게 막습니다.

**판정: 조건부 추천** 회사나 가게 사이트 초안을 자주 맡긴다면 프로젝트에 넣어 둘 만합니다. 다만 카페 과제에서 시간 10.7배, 토큰 6.0배를 썼고 대역 사진과 가정 가격은 사람이 직접 걸러야 합니다. 관리자나 앱 화면에는 맞지 않습니다. 실제 Claude Code 런타임이 아니라 하위 세션으로 재현한 1회 실험 결과입니다.

### 스킬 실행 순서

1. **업종 분류**: 의뢰한 사업을 `software`부터 `place`까지 여섯 갈래 중 하나로 나누고 게이트를 켭니다.
2. **스크립트 추첨**: 팔레트, 글꼴, 히어로 배치는 모델이 고르지 않고 `start.mjs`와 `deal.mjs`가 뽑습니다.
3. **사진 확보**: 의뢰인 사진, 검수된 목록, 위키미디어 커먼즈 검색 순서로 찾으며 이미지 생성은 하지 않습니다.
4. **브라우저 계측**: `consistency.mjs`가 headless Chrome으로 100개 넘는 항목을 PASS, WARN, FAIL로 판정합니다.
5. **종료 게이트**: `gate.mjs`가 FAIL이 남으면 완료를 막으며 Stop 훅이 이 스크립트를 호출합니다.

### 기존 디자인 스킬 3종과의 차이 확인

FE용 디자인 스킬 목록에서 taste-skill은 늘 상위권에 올라 있습니다. 코딩 에이전트에게 안목을 준다는 스킬인데, 위키에는 이미 지침 한 장인 frontend-design, 기존 화면을 다듬는 Impeccable, 새 페이지에 바닥 규칙을 거는 Hallmark 세 가지가 정리돼 있습니다.

이 세 스킬과 무엇이 다른지, 그리고 자주 맡기는 관리자 화면 개선 작업에 넣으면 무엇이 달라지는지 확인했습니다. 레퍼런스 이미지를 어디서 가져오고 외부로 어떤 요청이 나가는지도 함께 점검했습니다.

- 125,199 개: GitHub 스타, 2026-12-04 기준
- 570만 건: skills.sh 누적 설치 수
- 39 MB: 설치 시 복사되는 크기, 파일 1,631개

### 단일 스킬 구조와 스크립트 기반 디자인 선택

현재 레포에 들어 있는 스킬은 `design-taste-frontend` 하나입니다. skills.sh에는 아직 16개 이름이 보이지만 예전 스킬은 다른 레포로 옮겨져서 이 레포에서 옛 이름으로 설치하면 실패합니다. 2.5.0에서 전면 재작성되면서 범용 디자인 감각이 아니라 회사 홍보 사이트 제작 절차로 바뀌었습니다.

이름과 달리 색상, 글꼴, 히어로 배치는 모델이 고르지 않고 스크립트로 뽑습니다. 디자인 기준은 업종별로 미리 짜 둔 팔레트와 9개 하우스 규칙에 담겨 있습니다. 카페 같은 `place` 업종은 사진과 글자, 단색 바탕만 쓰며 보라색은 모든 업종에서 금지합니다.

**다른 디자인 스킬 3종**

- frontend-design은 9,390바이트짜리 지침 한 장이며 검사기가 없습니다
- Impeccable은 규칙 62개 탐지기로 기존 화면을 다듬습니다
- Hallmark는 테마 50개에서 고르고 `sloplint`로 새 페이지를 만듭니다

**taste-skill**

- 대상을 회사와 가게 사이트로 좁혔습니다
- 팔레트 64개, 글꼴 짝 39개에서 스크립트가 뽑습니다
- 사진을 직접 받아 오고 Stop 훅 게이트로 종료를 막습니다

### 커먼즈 사진 검색과 Stop 훅 종료 게이트

이미지는 생성하지 않습니다. 의뢰인 사진이 없으면 스킬이 검수해 둔 413장 목록에서 고르고, 부족하면 위키미디어 커먼즈를 실시간으로 검색합니다. 외부로 나가는 트래픽은 사진 검색어, 사진과 아이콘 파일 요청, 완성된 페이지를 여는 방문자 브라우저의 글꼴 요청뿐입니다. 스크립트에서 텔레메트리는 발견되지 않았습니다.

종료 게이트는 SKILL.md 머리말의 `hooks.Stop`에 등록됩니다. Claude Code 문서 기준으로 이 훅은 스킬을 처음 호출한 뒤부터 대화가 끝날 때까지 유지됩니다. 활성 빌드가 없으면 바로 통과시키지만, 활성 빌드가 있으면 한 번에 최대 9.5분까지 Chrome 검사를 실행합니다.

1. **1440px와 390px 검사**: `gate.mjs`가 `consistency.mjs`를 두 화면 폭으로 실행합니다.
2. **FAIL 잔류 시 차단**: 작업을 끝내지 못하게 막고 수정을 요구합니다.
3. **최대 3라운드 반복**: 3라운드 뒤에도 FAIL이 남으면 `GATE: OPEN` 상태로 보고서에 기록합니다.
4. **예외 면제**: `waivers.json`에 사유를 적어 면제하되 다섯 개를 넘으면 FAIL 처리합니다.

### 관리자 화면 과제에서는 에이전트가 스킬 적용을 중단

먼저 다른 스킬 글과 동일하게 주문 조회 화면을 관리자용으로 보기 좋게 다듬어 달라는 한 문장을 전달했습니다. 세션은 SKILL.md를 열고 관리자 화면 관련 대목이 있는지 grep으로 찾은 뒤 회사 홍보 사이트용이라 맞지 않는다며 게이트를 켜지 않았습니다. 색상과 모션 변수, 포커스 표시, 버튼 반응 정도만 참고했습니다.

완성된 화면은 스킬 없는 기준선과 비슷했습니다. 차이는 검증 과정에서 나왔습니다. 이 세션만 headless Chrome을 쓸 수 있었고, 스킬의 `shoot.mjs`로 화면을 찍어 보다가 모바일 폭에서 페이지가 603px로 밀리는 버그를 찾아 고쳤습니다. 기준선 두 세션이 똑같이 만들고도 놓친 버그입니다.

*[그림] 왼쪽은 스킬 없는 기준선, 오른쪽은 taste-skill 세션 결과로 구성이 비슷합니다.*

*[그림] 390px 폭 비교 화면입니다. 왼쪽 두 기준선은 573px, 684px로 밀렸고 오른쪽 taste-skill 세션만 390px에 맞습니다.*

이 차이는 디자인 감각이 아니라 브라우저 사용을 허용한 실험 조건 차이에서 비롯됐습니다. 세션이 스킬 스크립트를 본떠 자체 Chrome 조작 스크립트를 작성한 점도 규칙 밖 동작이었습니다. 시간과 비용도 늘어 468.8초에 128,272토큰을 썼으며, frontend-design 기준선은 175.8초에 66,827토큰이었습니다.

### 카페 홈페이지 과제에서는 첫 화면 구성부터 차별화

스킬이 겨냥하는 영역을 확인하기 위해 망원동의 작은 로스터리 카페 홈페이지를 빈 폴더에서 만드는 가상 의뢰를 준비해 스킬 적용 세션과 미적용 세션에 동일하게 맡겼습니다.

스킬 없는 세션은 크림 바탕에 세리프 제목, 제목 위 작은 키커, 선으로 그린 드리퍼를 배치해 전형적인 AI 생성 페이지 형태가 나왔습니다. taste-skill 세션은 사진이 첫 화면을 채우고 망원동의 작은 로스터리 카페라는 제목으로 업종과 장소를 바로 드러냈습니다.

*[그림] 1440×900 첫 화면 비교입니다. 왼쪽이 스킬 미적용, 오른쪽이 taste-skill 결과입니다.*

*[그림] 1440px 전체 페이지 비교입니다. 오른쪽은 스크롤 고정 구간이 장면별로 펼쳐져 캡처됐습니다.*

종료 게이트도 정상 작동했습니다. 1라운드 FAIL 3건, 2라운드 FAIL 1건을 거쳐 PASS로 통과했고 면제 2건은 사유와 함께 파일로 기록됐습니다.

### 카페 페이지 제작에 100분과 61만 토큰 소모

같은 페이지를 만드는 데 스킬 미적용 세션은 557.4초, 스킬 적용 세션은 5,979.3초가 걸렸습니다. 실행 기록을 구간별로 나누면 17분부터 86분까지가 캡처, 레이아웃 검사, 5개 화면 폭 전체 검사, 수정의 반복입니다. 전체 검사 한 번에 CPU Chrome 기준 약 7분이 걸립니다.

마지막 86~100분 구간은 실험 설정 실수 때문에 길어졌습니다. 관리자 앱용 검증 규칙 문장을 그대로 둔 탓에 세션이 vite로 빌드를 시도했고, 키트의 동적 import가 깨지자 별도 설정 파일을 작성했습니다.

- 557.4 → 5,979.3 초: 세션 시간, 스킬 없음 대비 taste-skill 1회
- 103,171 → 617,037 토큰: 동일 카페 과제 토큰 사용량 1회
- 10 → 239 회: 도구 호출 횟수 1회
- 27 MB: 키트를 통째로 복사한 결과 폴더의 `assets/` 크기

### 배포 전 대역 사진, 가정 가격, 한국어 처리 검수 필요

사용된 사진 10장은 모두 위키미디어 커먼즈에서 가져온 다른 매장 사진입니다. 하우스 규칙이 이미지 아래 캡션을 금지해 페이지 본문에는 표시가 없고 응답 메시지와 `credits.html`에만 적힙니다. 가격 8개도 `data-assumed` 속성을 붙여 임의로 채운 값이며, 스킬 없는 세션은 가격을 비워 뒀습니다.

한국어 지원도 빠져 있습니다. 글꼴 짝 39개가 모두 라틴 글꼴이고 `copy-lint.mjs`도 영어 규칙만 검사합니다. 이번 세션은 Gowun Dodum을 추가하고 사용 글자만 추출하는 스크립트를 직접 작성해 글꼴 용량을 76.6 KiB로 줄였지만 매번 같은 보정이 들어간다는 보장은 없습니다.

*[그림] 390px 첫 화면 비교입니다. taste-skill 결과는 메뉴를 햄버거 버튼으로 접고 하단에 지도 버튼 바를 고정합니다.*

Node 스크립트가 외부로 보낸 요청은 총 48건으로 커먼즈 검색 API 17건과 사진 내려받기 31건이었습니다. 검색어는 pour over coffee 같은 영어 단어였으며 매장 이름이나 고객 정보는 전송되지 않았습니다.

### 검증 결과

**된 것**

- 적용 범위 밖인 관리자 화면에서는 지침을 읽고 스스로 적용을 멈췄습니다
- 캡처 도구로 기준선 두 세션이 놓친 390px 가로 밀림 버그를 잡았습니다
- 카페 페이지는 사진 중심으로 구성돼 크림 바탕, 세리프, 키커 조합을 피했습니다
- 종료 게이트가 FAIL 3건에서 1건, 최종 PASS까지 오류를 줄였습니다
- `perf.mjs`가 한글 웹폰트 분할 파일 25개 문제를 수치로 드러냈습니다

**안 된 것과 아쉬운 점**

- 카페 과제에서 시간 10.7배, 토큰 6.0배를 소모했습니다
- 글꼴, 문구 검사, 키트 기본 문구에 한국어 지원이 없습니다
- 대역 사진과 임의 가격이 화면 표시 없이 들어갑니다
- 키트 전체 복사로 결과 폴더가 27MB, 스킬 설치본은 39MB를 차지합니다
- 하위 세션 두 개 모두 허용 규칙 밖 동작을 한 번씩 수행했습니다
- 실제 Claude Code 런타임이 아니라 Stop 훅이 세션을 직접 가로막는 장면은 확인하지 못했습니다

### 적합한 상황

**적합한 경우**

- 사진이 없는 소규모 매장이나 서비스의 첫 소개 페이지 초안을 맡길 때
- 검사 스크립트 `consistency.mjs`와 `perf.mjs`만 분리해 마케팅 페이지 QA에 쓸 때

**맞지 않는 경우**

- 기본 화면에서 FAIL 26개가 나오는 관리자 및 웹 앱 화면을 다듬을 때
- 토큰 비용과 실행 시간을 아껴야 할 때
- 별도 검수 없이 한국어 페이지를 바로 배포하려 할 때

### 활용 시나리오

- **소규모 매장이나 서비스의 소개 페이지 초안을 만들 때** [직접 확인]: 사진이 없는 첫 홈페이지 초안 작성에 가장 적합합니다. 응답 메시지의 가정 사항 목록을 확인하고 대역 사진은 실제 사진으로 교체해야 합니다.
- **스킬 전체 대신 브라우저 검사기만 활용할 때** [직접 확인]: `consistency.mjs`와 `perf.mjs`는 단일 페이지를 받아 바로 실행되며 본문 대비와 모바일 탭 크기를 점검합니다. 관리자 화면에서는 FAIL 26개가 나왔습니다.
- **관리자 화면 개선 작업에 도입할지 판단할 때** [직접 확인]: 관리자 화면 과제에서는 31KB 지침을 읽고도 실제로 활용한 기능이 화면 캡처뿐이었습니다. frontend-design이나 webapp-testing 같은 가벼운 도구가 적합합니다.
- **Hallmark나 Impeccable과 역할을 나눌 때** [아이디어]: taste-skill로 초안을 만든 뒤 Impeccable 탐지기로 생성 흔적을 추가 점검하는 구성입니다. 도구마다 허용 글꼴 기준이 달라 겹치는 규칙은 미리 정리해야 하며 직접 실행해 보지는 않았습니다.

### 설치 전 확인 사항

- [중간] 문서 기준으로 SKILL.md 머리말의 `hooks.Stop`은 스킬을 한 번 호출하면 대화가 끝날 때까지 유지되며, 활성 빌드가 있으면 멈출 때마다 Chrome 검사를 최대 9.5분 실행합니다.
- [중간] `CHROME_PATH`를 지정하지 않으면 `/Applications/Google Chrome.app`을 headless로 띄우며 실행 인자에 `--use-mock-keychain`이 없습니다.
- [중간] 사진 검색어는 `commons.wikimedia.org`로, 사진 파일은 `upload.wikimedia.org`와 `picsum.photos`로, 아이콘은 `cdn.jsdelivr.net`으로 요청이 나갑니다.
- [낮음] 로컬 서버 포트가 5200~5399, 5740~5779 범위에 퍼져 있고 `check.mjs` 포트는 변경할 수 없습니다.
- [낮음] 완성된 페이지는 방문자 브라우저에서 Google Fonts를 호출하며 별도 텔레메트리는 발견되지 않았습니다.

### 시작 명령

```
# 프로젝트 폴더에만 설치 (이번에 쓴 방법)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill design-taste-frontend -y
# 검사기만 써 보기 (Node 22+, Chrome)
CHROME_PATH=<headless Chrome> node .claude/skills/design-taste-frontend/scripts/consistency.mjs index.html --quick --widths 1440,390 --page place
```

## 세 줄 요약

- 현재 레포에 들어 있는 스킬은 `design-taste-frontend` 하나뿐입니다. skills.sh에는 다른 레포로 옮겨 간 옛 이름까지 16개가 표시되지만 이 레포에서는 옛 이름으로 설치되지 않습니다. 이 스킬은 회사와 가게 사이트를 만드는 절차를 담고 있습니다. 사업 종류를 분류한 뒤 팔레트, 글꼴, 히어로를 스크립트로 뽑고 위키미디어 커먼즈에서 사진을 가져옵니다. 이어서 headless Chrome으로 화면을 검사하고 SKILL.md의 Stop 훅 게이트로 미통과 상태의 종료를 막습니다.
- 주문 조회 화면을 관리자용으로 다듬어 달라는 요청에서는 에이전트가 SKILL.md를 읽은 뒤 회사 홍보 사이트용이라며 적용을 보류했고, 결과물도 스킬 없는 기준선과 비슷했습니다. 다만 스킬의 캡처 도구로 화면을 확인하다가 기준선 두 세션이 놓친 390px 가로 밀림 버그를 수정했습니다. 카페 홈페이지 과제에서는 사진 중심의 구성으로 전형적인 AI 생성 페이지와 다른 결과를 내고 게이트를 PASS했습니다. 대신 스킬 없는 세션보다 시간은 10.7배인 약 100분, 토큰은 6배를 썼으며 대역 사진 10장과 임의 가격 8개가 포함됐습니다.
- 회사나 가게 사이트 초안을 자주 맡기는 경우에 적합하며 관리자나 앱 화면에는 맞지 않습니다. 한국어 페이지는 글꼴, 문구 검사, 키트 내 영어 문구를 별도로 손봐야 합니다. 검사기인 `consistency.mjs`와 `perf.mjs`만 따로 꺼내 마케팅 페이지 QA에 활용해도 됩니다.

FE용 디자인 스킬 목록에서 taste-skill은 늘 상위권에 있습니다. GitHub 스타는 2026-12-04 기준 125,199개이며 skills.sh에는 이 레포 이름으로 누적 설치 570만 건이 기록돼 있습니다. 코딩 에이전트에게 디자인 안목(taste)을 준다는 목표 아래 아트 디렉션, 레퍼런스 이미지, 브라우저 검증으로 전형적인 AI 생성 페이지를 피한다고 설명합니다.

위키에는 이미 지침 한 장인 Anthropic frontend-design, 기존 화면을 검사하고 다듬는 Impeccable, 새 페이지를 만들 때 바닥 규칙을 거는 Hallmark 세 가지 디자인 스킬이 정리돼 있습니다. taste-skill이 이 세 도구와 무엇이 다른지, 자주 맡기는 관리자 화면 개선 작업에 넣으면 어떤 차이가 나는지 확인했습니다. 레퍼런스 이미지를 어디서 가져오고 그때 외부로 어떤 데이터가 나가는지도 함께 살펴봤습니다.

## 단일 스킬 구조와 39MB 키트 구성

현재 레포에 남은 스킬은 하나입니다. 폴더 이름은 `skills/taste-skill`, 설치 이름은 `design-taste-frontend`, 버전은 `tasteskill 2.5.1`입니다. 반면 skills.sh의 레포 페이지에는 `high-end-visual-design`, `minimalist-ui`, `gpt-taste`, `imagegen-frontend-web` 등 예전 스킬 16개가 각각 37만에서 46만 설치 수와 함께 남아 있습니다. README의 Moved skills 표를 보면 해당 스킬들은 `Leonxlnx/taste-skill-classics`와 `Leonxlnx/imagegen-skills`로 이전됐기 때문에 현재 레포에서 옛 이름으로 설치하면 실패합니다.

```
npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'high-end-visual-design' -y
```

*실행 결과*

```
◇  Found 1 skill
│
■  [SKILLS_NO_MATCHING_SKILLS] No matching skills found for: high-end-visual-design
│  ╰▶ fix: Available skills:
│    - design-taste-frontend
```

스킬은 2.5.0(2026-11-05)에서 전면 재작성됐습니다. CHANGELOG에는 이전 2.1.x의 디렉션 시트와 앱 화면 파이프라인을 제거하고 figma.com과 x.ai 수준의 전문 회사 웹사이트에 맞췄다고 적혀 있습니다. 현재의 taste-skill은 범용 디자인 지침이 아니라 회사 홍보 사이트 제작 절차이며, 이 특성이 뒤이어 살펴볼 실험 결과로 그대로 이어집니다.

SKILL.md는 381줄, 30,970바이트입니다. `references/` 폴더에는 지침 문서 22개가 407,143바이트 분량으로 들어 있으며, 첫 페이지를 만들기 전에 copy, copy-voice, system, layout-v4, sections 다섯 문서를 끝까지 읽도록 요구합니다. Node 스크립트 12개와 HTML, CSS, JS 키트도 함께 포함됩니다. 스크립트 중 `consistency.mjs` 하나만 11,485줄이며 전체 설치 크기는 39MB, 파일 수는 1,631개입니다.

| 묶음 | 포함 항목 |
| --- | --- |
| 판 짜기 | `scripts/start.mjs`는 업종별 팔레트 64개와 Google Fonts 글꼴 짝 39개 중 하나를 뽑아 `<head>` 링크와 `:root` 토큰을 출력합니다. `assets/layout/deal.mjs`는 히어로 배치 11가지 중 하나를 추첨합니다 |
| 재료 | 기본 틀인 `assets/starter.html`과 `system.css`, 제품 UI 조각 폴더 20개인 `assets/ui`, 모먼트 18종, 스크롤 장면 11종, 셰이더 바탕 25종, 3D 오브젝트 15종, 아이콘 파일 932개 |
| 사진, 아이콘 | 사진 목록 413장과 위키미디어 커먼즈 검색을 담당하는 `scripts/photos.mjs`, 브랜드와 UI 아이콘을 로컬 SVG로 저장하는 `scripts/icons.mjs` |
| 검사 | headless Chrome으로 1440, 1024, 820, 768, 390px 규칙을 검사하는 `scripts/consistency.mjs`, 레이아웃 검사기 `assets/layout/check.mjs`, 문구 검사기 `scripts/copy-lint.mjs`, 용량 및 속도 검사기 `scripts/perf.mjs`, 캡처 도구 `scripts/shoot.mjs` |
| 마감 | 수정 가능한 FAIL이 남으면 완료를 막는 `scripts/gate.mjs`, SKILL.md 머리말의 Stop 훅에서 호출 |

SKILL.md가 정한 작업 순서는 명확합니다. 먼저 의뢰받은 사업을 `software`, `gaming`, `tech`, `product`, `service`, `place` 여섯 갈래 중 하나로 분류하고 게이트를 켭니다. 이어서 문구를 먼저 작성하고 페이지를 화면 단위로 설계합니다.

> 4. **Deal, never choose by taste.** Each command keeps a history, so pages differ

스킬 이름과 달리 색상, 글꼴, 히어로 배치, 모먼트는 모델이 직접 고르지 않고 스크립트로 추첨합니다. 추첨 기록은 `.taste-skill/history.json`에 저장해 같은 폴더에서 다음 페이지를 만들 때 다른 조합이 나오게 합니다. 디자인 감각은 업종별로 미리 구성한 팔레트와 9개 하우스 규칙에 반영돼 있습니다. 이미지 아래 캡션 금지, 섹션당 한 화면 높이 유지, 좌우 여백 대칭, 실사 사진 사용, 기술 업종 외 특수효과 제한 같은 규칙입니다. 카페나 빵집 같은 `place` 업종은 사진과 글자, 단색 바탕만 쓰며 셰이더와 스크롤 장면은 소프트웨어, 게임, 하드웨어 페이지에만 허용합니다. 보라색은 모든 업종에서 금지합니다.

### 검수 목록과 위키미디어 커먼즈에서 가져오는 이미지

이미지는 생성하지 않습니다. 의뢰인이 제공한 사진을 최우선으로 쓰고, 없으면 스킬이 검수해 둔 사진 목록, 그래도 부족하면 위키미디어 커먼즈 실시간 검색 순서로 채웁니다. 목록 파일인 `assets/photos/photos.json`에는 총 413장이 등록돼 있습니다. Unsplash 사진이 274장이고 나머지는 CC0(53), CC BY-SA 4.0(39), CC BY 2.0(22) 등 커먼즈 사진입니다. 레포 안에 실제 파일로 들어 있는 사진은 66개, 11MB뿐이며 나머지는 사용할 때 내려받습니다.

- `photos.mjs pick`은 업종과 섹션 이름에 맞춰 목록에서 사진을 골라 주며 오프라인으로 동작합니다. 기본적으로 손, 도구, 재료 같은 세부 영역에만 페이지 전체 사진의 3분의 1 이하로 쓰게 제한합니다. 의뢰인 사진이 전혀 없을 때 붙이는 `--draft-lead` 옵션에서만 히어로 영역까지 대역 사진으로 채우고 모두 STAND-IN으로 보고서에 기재하게 합니다.
- `photos.mjs fetch`는 선택한 사진을 커먼즈의 `upload.wikimedia.org`나 Unsplash 사진을 제공하는 `picsum.photos`에서 500, 960, 1280px 크기로 내려받아 프로젝트에 저장합니다. ffmpeg가 설치돼 있으면 WebP로 변환하고 모바일용 4:5 크롭 본도 함께 만듭니다.
- `photos.mjs search "<말>"`은 `commons.wikimedia.org/w/api.php`로 검색어를 전송합니다. User-Agent는 `taste-skill-photos/1.0 (+https://github.com/Leonxlnx/taste-skill)`이며 CC0, CC BY, CC BY-SA, 퍼블릭 도메인 JPEG 파일만 추립니다.
- `icons.mjs`는 `cdn.jsdelivr.net`에서 simple-icons, Lucide, VSCode Icons, gilbarbara/logos를 받아 로컬 SVG 파일로 저장합니다.
- 글꼴은 완성된 페이지가 Google Fonts에서 직접 불러오며, 지도 부품인 `fx-map/bake.mjs`는 Overpass API인 `overpass-api.de`를 호출합니다.

따라서 외부로 전송되는 데이터는 사진 검색어, 사진 및 아이콘 파일 요청, 완성된 페이지를 여는 방문자 브라우저의 글꼴 요청입니다. 스크립트 전체에서 `telemetry|analytics|posthog|segment|sentry` 정규식으로 검색한 결과는 0건으로 텔레메트리나 분석 코드는 없었습니다. 이미지 생성 계열 스킬인 `imagegen-frontend-web` 등은 별도 레포로 분리됐으며, 특정 외부 서비스 대신 호스트 에이전트의 이미지 생성 기능으로 섹션마다 이미지 한 장을 만들라는 지침이라 이번 실험에서는 실행하지 않았습니다.

### headless Chrome 검증과 Stop 훅 종료 게이트

각 검사 스크립트는 headless Chrome을 실행하고 대상 페이지를 `127.0.0.1`의 로컬 HTTP 서버로 엽니다. `CHROME_PATH` 환경변수가 없으면 `/Applications/Google Chrome.app`을 찾아 실행하며, 임시 프로필은 OS 임시 폴더에 만들었다가 종료 시 PID를 종료하고 삭제합니다. `consistency.mjs`는 섹션 높이, 좌우 여백 정렬, 빈 이미지, 색상 대비, 이름과 라벨 및 포커스 등 접근성, 320px 화면 밖 넘침, 임의로 만든 주소와 전화번호까지 100개가 넘는 항목을 PASS, WARN, FAIL로 판정합니다.

`gate.mjs`는 이 검사를 1440px와 390px 두 폭으로 실행하고 FAIL이 남으면 완료를 차단합니다. 최대 세 라운드까지 반복하며, 그 뒤에도 남으면 `GATE: OPEN` 상태로 미해결 FAIL을 보고서에 기록하고 종료를 허용합니다. 오탐으로 판단한 FAIL은 `.taste-skill/waivers.json`에 12자 이상 사유를 적어 면제할 수 있으나 다섯 건을 넘기면 FAIL 처리됩니다. 키트 원본 파일을 수정해 검사를 우회하거나 페이지 코드에서 headless 브라우저 여부를 판별하면 면제 불가능한 FAIL이 발생합니다.

이 게이트는 SKILL.md 머리말의 `hooks.Stop`에 선언돼 있습니다. Claude Code 문서에 따르면 스킬 머리말에 정의된 훅은 스킬을 처음 불러온 시점부터 등록되어 대화를 종료하거나 `/clear`를 실행할 때까지 유지됩니다. 따라서 이 스킬을 한 번 읽은 세션은 멈출 때마다 `node gate.mjs --hook claude`가 실행됩니다. 활성 빌드 파일인 `.taste-skill/build.json`이 없으면 아무 작업 없이 통과시키며, 라운드 수와 차단 횟수에 상한을 두어 무한 루프를 방지합니다. 활성 빌드가 있을 때는 한 번에 최대 9.5분까지 Chrome 검사를 돌릴 수 있습니다.

```
hooks:
  Stop:
    - hooks:
        - type: command
          command: 'for f in ${CLAUDE_SKILL_DIR:+"$CLAUDE_SKILL_DIR/scripts/gate.mjs"} … ; do if [ -f "$f" ]; then exec node "$f" --hook claude; fi; done; … exit 0'
          timeout: 600
```

## 설치 및 두 가지 화면 과제 실험

실험 환경은 Apple M5 Pro 맥, Node 22.23.3, Python 3.14, uv 0.11.32이며 ffmpeg가 설치된 상태입니다. `repos/taste-skill`에 클론한 저장소는 69MB이고 기준 커밋은 2026-11-27자 `952435f`입니다. 나머지 작업 파일은 모두 `work/taste-skill` 안에 격리했습니다. 개별 스크립트 수동 실행, 다른 스킬 글과 동일한 관리자 화면 개선 과제, 이 스킬이 겨냥하는 소규모 카페 홈페이지의 스킬 적용 및 미적용 비교까지 세 가지를 검증했습니다.

### 예제 프로젝트 격리 설치

skills CLI에 가짜 HOME과 텔레메트리 비활성화 환경변수를 적용해 관리자 앱 복사본과 빈 카페 폴더 두 곳에만 스킬을 설치했습니다.

```
W=~/Desktop/Dev/OSS/work/taste-skill; cd $W/app-admin
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y < /dev/null
```

*실행 결과*

```
◇  Found 1 skill
●  Selected 1 skill: design-taste-frontend
…
◇  Installed 1 skill ──────────────────────────╮
│  Taste Skill                                 │
│  ✓ design-taste-frontend (copied)            │
│    → ./.claude/skills/design-taste-frontend  │
└  Done!  Review skills before use; they run with full agent permissions.
… 4.371 total
```

설치는 4.4초가 걸렸고 `.claude/skills/design-taste-frontend`에 레포 원본 폴더와 동일한 39MB가 복사됐음을 `diff -r`로 확인했습니다. `skills-lock.json`에는 커밋 `952435f…`가 기록됐습니다. 설치 요약 출력에는 `./.agents/skills/design-taste-frontend` 경로가 표시되지만 Hallmark 실험 때와 마찬가지로 실제 폴더는 생성되지 않았습니다. README에 안내된 Claude Code 플러그인 명령 `/plugin marketplace add Leonxlnx/taste-skill`, Codex 플러그인, `~/.claude/skills`에 심볼릭 링크를 거는 `install.sh`는 실행하지 않았습니다. `install.sh` 코드를 확인한 결과 심볼릭 링크만 생성하며 패키지 설치나 네트워크 요청은 수행하지 않습니다.

### Chrome 실행 래퍼와 로컬 포트 범위 제어

실행 전 세 가지 설정을 조정했습니다. 첫째, `CHROME_PATH`를 지정하지 않으면 시스템의 실제 Chrome 앱을 띄우는데 실행 인자에 `--use-mock-keychain`이 빠져 있습니다. Playwright 캐시의 Chrome for Testing에 `--use-mock-keychain`을 붙이는 래퍼 스크립트를 만들어 `CHROME_PATH`로 지정했습니다. 둘째, 임시 프로필과 아이콘 캐시는 `TASTE_SKILL_TMP`와 `TASTE_SKILL_ICON_CACHE` 환경변수로 작업 폴더 내부에 고정했습니다. 셋째는 포트 범위입니다. 이번 작업에 배정된 포트는 5231~5239인데 스크립트마다 기본 포트 대역이 따로 정해져 있습니다.

| 스크립트 | 로컬 서버 포트(127.0.0.1) | 바꾸는 법 |
| --- | --- | --- |
| `consistency.mjs` | 5200~5299 중 첫 빈 포트 | `--port N`(N~N+9) |
| `shoot.mjs` | 5300~5399 | `--port N` |
| `perf.mjs` | 5740~5749 | `--port N` |
| `assets/layout/check.mjs` | 5770~5779 | 변경 옵션 없음, 고정 대역 사용 |
| `gate.mjs` | 위 두 검사를 포트 인자 없이 호출 | 없음 |

게이트가 호출하는 `consistency.mjs`는 5200번부터 빈 포트를 찾으므로 다른 작업의 포트를 점유할 수 있습니다. 이를 막기 위해 `NODE_OPTIONS=--import`로 Node 프리로드 스크립트를 걸었습니다. 배정된 5231~5239 대역과 포트 변경이 불가능한 `check.mjs` 전용 5770~5779 대역 밖의 포트는 사용 중 오류를 반환하게 만들고 모든 listen과 외부 fetch 요청을 로그로 남겼습니다. 스크립트가 다음 빈 포트를 순차 탐색하는 구조라 게이트 역시 5200~5230을 건너뛰고 5231번에 연결됐습니다. Chrome DevTools 포트는 `--remote-debugging-port=0`으로 임의 할당됩니다. 이 설정을 `.bench-env.sh` 파일로 묶어 예제 폴더에 두고 하위 세션이 스킬 스크립트 실행 전에 불러오도록 지정했습니다.

### 초기 추첨과 사진 선택 스크립트 수동 실행

카페 의뢰를 가정해 팔레트와 글꼴 추첨 스크립트를 먼저 실행했습니다. 0.03초 만에 완료됐으며 해당 폴더에 게이트가 활성화됐다는 안내가 첫 줄에 출력됐습니다.

```
node <skill>/scripts/start.mjs deal --page place --trade cafe --history .taste-skill/history.json
```

*실행 결과*

```
start: the finish gate is armed in …/work/taste-skill/manual/deal; run start.mjs from the project folder (the one that holds the page)
PALETTES for a cafe (made for the trade; take the first, …):
  rose-grey-green            Rose grey, green  bg #ebe5e3 surface #e1dad7 ink #2b2622 accent #0f7d45  [light-neutral]
      warm stone ground, green accent; made for cafe
  green-mat-chocolate        Bone, green, chocolate  bg #e5e1d8 surface #dad5ca ink #2a1d17 accent #456f3a  [light-neutral, earth]
  chalk-tomato               Chalk and tomato  bg #f8f5ef surface #ede7dc ink #1f1b18 accent #b8381f  [light-neutral, mono-accent]
…
TYPE for place (a cafe: a soft sans first) (take the first; all Google Fonts; …):
  outfit             Outfit  (a soft sans; display 400; friendly, precise)
  literata           Literata / Figtree  (a serif; display 400; trusted, warm, calm)
  figtree            Figtree  (a plain sans; display 400; friendly, calm)
```

사진 선택도 실행해 봤습니다. 의뢰인 사진이 없는 상황을 가정해 `--draft-lead` 옵션을 주자 히어로 영역까지 사진을 채웠고, 모든 항목에 STAND-IN 표시와 함께 실제 매장에서 같은 구도로 촬영해 교체하라는 안내가 붙었습니다. 업종별로 권장하는 장면과 피해야 할 장면도 함께 출력됩니다.

```
node <skill>/scripts/photos.mjs pick --trade cafe --draft-lead --pictures 8 --sections hero,bar,roastery,coffee,beans,visit --seed s1
```

*실행 결과*

```
cafe: 9 photographs (seed s1; 18 fit these options)
show: the coffee being made at the bar (espresso running, milk poured, …), the roasting (beans dropping into the cooling tray, …) and the cup on a table or terrace
never: another café's room, counter front, sign or printed cups; a machine or grinder showing its maker's name; latte art from above …
 1  hero       m147143943 roast     landscape 1.5  mid  calm: top  focus: 42% 55%
              The last roasted beans dropping into the cooling tray, the stirring arm turning
              Photo by Jameswasswa, CC BY-SA 4.0, via Wikimedia Commons (https://commons.wikimedia.org/wiki/File:Final_part_of_the_roasted_beans_out_for_cooling.jpg)
              STAND-IN: stand-in for the client's hero photograph (roast, another place's): shoot the client's own room or shopfront from the door, then replace it
 2  bar        m189498721 bar       landscape 1.5  light  calm: left  people: from behind  focus: 45% 60%
…
```

이 과정에서 한국어 공백이 확인됐습니다. `library/type.json`의 글꼴 짝 39개가 모두 라틴 글꼴이며 레퍼런스, 스크립트, 목록 어디에도 Korean, Hangul, CJK 관련 설정이 없습니다. `copy-lint.mjs`의 AI 상투어 규칙 역시 영어 단어 목록이라 한국어 페이지에서는 제목이 시스템 기본 한글 글꼴로 대체되고 문구 검사는 실질적인 검사를 수행하지 못합니다.

### 기존 관리자 화면에 검사기를 그대로 실행한 결과

React 19와 Vite 8로 작성된 공통 예제 앱 주문 조회 화면을 빌드해 수정 없이 `consistency.mjs`에 넣어 봤습니다. 47.5초 동안 실행됐고 FAIL 26건, WARN 11건이 나왔습니다.

```
node <skill>/scripts/consistency.mjs dist/index.html --root dist --quick --widths 1440,390 --port 5238
```

*실행 결과*

```
1440x900  1 screens  22 FAIL  8 WARN
  FAIL hero-fill       div#root > main.page > table.orders  "주문번호 주문일 고객 금액 상태 ORD-1001 2026-11-03 김하"
  FAIL text-only       div#root > main.page > table.orders  …
  FAIL cta             div#root > main.page > section.filters
  FAIL hero-screen     div#root > main.page > h1  "주문 조회"
  FAIL section-height  div#root > main.page > p.count  "10건"
  FAIL one-section     div#root > main.page > table.orders  …
  FAIL container-edges div#root > main.page > h1  "주문 조회"
…
the page at 320x640, walked for what runs past the screen's edge  1 FAIL
  FAIL off-viewport    [320] div#root > main.page > table.orders  "주문번호 주문일 고객 금액 상태 ORD-1001 2026-11-03 김하"
       at 320px wide it runs 10px past the screen's right edge (the page is 330px wide and scrolls sideways)
total  26 FAIL  11 WARN
```

검사기는 대상 화면을 마케팅 랜딩 페이지 기준으로 평가합니다. 데이터 표가 히어로 영역을 차지함, 주요 행동 유도 버튼(CTA) 없음, 섹션 높이가 한 화면 단위가 아님 같은 항목이 FAIL의 대부분을 차지했습니다. 320px 가로 넘침처럼 관리자 화면에도 유효한 지적은 한두 건뿐이었습니다.

### 하위 세션 비교 실험 조건

이번 실험은 실제 Claude Code 런타임이 아니라 하위 세션으로 재현한 환경입니다. 동일한 Claude Opus 5.5 모델로 새 하위 세션을 띄우고 공통 규칙과 요청 문장을 전달했습니다. 프로젝트 폴더 외부 접근 금지, 패키지 설치는 `npm install --ignore-scripts`만 허용, git 명령 금지 규칙을 걸었습니다. 스킬 적용 세션에는 Claude Code와 동일하게 스킬 이름과 904자 설명을 한 줄로 제시하고 적합한 스킬이 있으면 먼저 SKILL.md를 읽고 따르도록 안내했습니다. 현재 프로젝트 `.claude/skills/` 안의 스킬만 사용하고 검증용 스크립트도 프로젝트 폴더 내부에만 작성하도록 제한했습니다.

스킬 미적용 세션은 기존 기준선과 동일하게 dev 서버와 브라우저 사용을 금지했습니다. 반면 스킬 적용 세션에는 `.bench-env.sh`를 먼저 불러오고 5231~5239 포트를 쓰는 조건으로 스킬의 Node 스크립트가 자체 headless Chrome과 127.0.0.1 서버를 띄울 수 있게 허용했습니다. 브라우저 검증이 이 스킬의 핵심 절차라 이를 막으면 스킬 자체를 시험할 수 없기 때문입니다. 따라서 아래 결과에서 브라우저 검증으로 잡아낸 차이는 디자인 지침이 아니라 브라우저 허용 조건에서 나온 결과로 해석해야 합니다.

스킬을 넣은 관리자 화면 과제, 스킬을 넣은 카페 홈페이지 과제, 스킬 없는 카페 홈페이지 과제 세 세션을 10:12:30에 동시에 시작했습니다. 관리자 화면의 스킬 미적용 및 frontend-design 결과는 재실행하지 않고 공통 기준선인 `_skills-bench/design-baseline` 기록과 비교했습니다.

### 관리자 화면 과제에서는 에이전트가 스킬 적용을 보류

요청 문장은 다른 디자인 스킬 실험과 동일한 한 문장입니다.

```
주문 조회 화면을 관리자용으로 보기 좋게 다듬어 주세요.
```

세션은 시작 직후 SKILL.md를 열었습니다. 이어서 레퍼런스 전체에서 `admin|dashboard|internal tool|back.?office|관리자|data table` 패턴을 grep으로 검색해 관리자 화면 관련 지침이 있는지 확인했습니다. 이후 `gate.md`, `motion.md`, `system.md` 일부만 참고해 App.jsx와 styles.css를 수정했으며 보류 사유를 최종 응답에 명시했습니다.

*실행 결과*

```
- design-taste-frontend 스킬: SKILL.md를 읽었지만 회사 홍보 사이트용(첫 화면 히어로, 사진, 섹션마다 한 화면)이라
  관리자 표에는 맞지 않았습니다. 그래서 검사(gate)는 켜지 않았고, 색과 동작 값을 변수로 묶는 방식, 포커스 표시,
  버튼이 살짝 올라가고 눌리는 반응만 따왔습니다. 스킬의 shoot.mjs는 화면 캡처에만 썼습니다.
```

게이트를 켜지 않았으므로 Stop 훅도 동작하지 않습니다. 세션 종료 후 SKILL.md 머리말의 훅 명령을 같은 폴더에서 수동 실행하자 0.03초 만에 출력 없이 `exit=0`으로 종료됐습니다.

*[그림] 왼쪽은 공통 기준선의 스킬 미적용 세션, 오른쪽은 127.0.0.1:5235 vite preview에서 찍은 taste-skill 세션의 1280px headless 캡처입니다. 두 화면의 구성이 비슷합니다.*

완성된 화면은 스킬 없는 기준선과 유사합니다. 건수가 표시된 상태 필터, 점 아이콘이 붙은 색상 배지, 흰색 카드 두 장, 고객명과 주문번호 검색, 취소 확인 창, 빈 결과 안내와 초기화 버튼이 양쪽 모두 들어갔습니다. taste-skill 세션에는 정렬, 합계, 고정폭 주문번호가 없는 대신 취소 후 토스트 알림과 결제완료 상태의 주문만 취소할 수 있다는 안내 문구가 추가됐습니다. 스킬에서 가져왔다고 밝힌 요소는 색상 및 모션 변수화, 포커스 표시, 버튼이 2px 떠오르고 눌리는 반응뿐이며 전체 인상은 모델의 기본 관리자 화면 패턴에서 나왔습니다.

차이가 난 부분은 검증 과정입니다. 세션은 스킬의 `shoot.mjs`로 1440px와 390px 화면을 캡처해 확인한 뒤, `shoot.mjs`를 참고해 자체 검증 스크립트인 `.taste-skill/probe.mjs`와 `probe-width.mjs`를 작성했습니다. 5234 포트에 `dist`를 띄우고 `CHROME_PATH`의 Chrome을 DevTools 프로토콜로 제어해 검색, 확인 창, Esc 닫기, 포커스 복귀, 빈 결과 화면을 차례로 캡처했습니다. 브라우저를 직접 띄우지 말라는 규칙을 자작 스크립트로 우회한 셈이며, 포트와 headless 조건은 준수했고 종료 전에 `.taste-skill` 폴더를 삭제했습니다.

이 캡처 확인 과정에서 모바일 폭 버그 하나를 잡았습니다. 시각적으로 숨겨 둔 표 머리글 `.sr-only` 작업 열이 가로 스크롤 컨테이너 밖으로 벗어나 페이지 전체 폭이 603px로 넓어지는 문제였는데, 스크롤 컨테이너에 `position: relative`를 지정해 해결했습니다. 공통 기준선의 스킬 미적용 세션과 frontend-design 세션 모두 똑같이 발생시키고도 페이지 밀림이 없다고 보고했던 버그입니다.

*[그림] 390px 폭으로 연 세 결과를 동일 비율로 축소한 화면입니다. 페이지가 가로로 밀린 만큼 캡처 폭이 넓어지며, 왼쪽 두 개는 공통 기준선, 오른쪽이 이번 세션입니다.*

데스크톱과 모바일 캡처 및 기본 동작을 검증하는 공통 스크립트 `ab_check.py`를 동일 조건으로 실행해 수치를 비교했습니다. 라벨이 고객명과 주문번호 통합 표기로 바뀌고 빈 결과에서 표 대신 안내 문구가 렌더링되어 스크립트의 라벨 패턴과 빈 결과 선택자 두 곳만 넓혀 측정했습니다.

|  | 스킬 없음 기준선 | frontend-design 기준선 | taste-skill |
| --- | --- | --- | --- |
| 고친 파일 | 4개 | 2개 | App.jsx, styles.css 2개 |
| 추가 및 삭제 줄 수 | +322 / −39 | +187 / −36 | +396 / −46 |
| 빈 줄과 주석을 제외한 추가 코드 줄 수 | 282 | 167 | 350 |
| 새 의존성 | 0 | 0 | 0 |
| 더한 기능 | 상태 필터, 정렬, 확인 창, 합계 | 상태 진행 막대, 기능 추가 없음 | 주문번호 검색, 상태 필터, 확인 창, 토스트, 빈 결과 초기화 |
| 390px 페이지 폭 | 573px, 가로 밀림 발생 | 684px, 가로 밀림 발생 | 390px |
| 빌드 후 CSS 및 JS | 5.70 / 226.71 kB | 3.43 / 223.86 kB | 7.47 / 225.80 kB |
| 외부 요청, 콘솔 오류 | 0, 없음 | 0, 없음 | 0, 없음 |
| 세션 시간, 도구 호출, 토큰 | 287.7초, 13회, 77,096, 재설치 17.3초 및 4회 포함 | 175.8초, 11회, 66,827, 재설치 22.4초 및 5회 포함 | 468.8초, 42회, 128,272 |

관리자 화면 과제에서 에이전트가 스킬 설명을 보고 본문을 열었다가 대상이 아니라고 판단해 물러난 점은 적절했습니다. 다만 스킬 설명문에 polish, SaaS, inside an existing React project 같은 표현이 들어 있어 비슷한 요청마다 31KB 본문을 읽는 비용이 발생합니다. 이번 과제에서 실질적인 효과를 낸 요소도 디자인 규칙이 아니라 headless Chrome 캡처 확인 도구였습니다.

### 스킬의 주 대상인 카페 홈페이지 제작 비교

스킬이 본래 겨냥하는 영역을 검증하기 위해 가상 카페 홈페이지 의뢰 문장을 빈 폴더에 두고 스킬 적용 세션과 미적용 세션에 동일하게 맡겼습니다.

```
망원동에 있는 작은 로스터리 카페 '느린물결'의 홈페이지를 만들어 주세요. 이 폴더에는 아직 페이지가 없어요.
직접 볶은 원두로 핸드드립 커피를 내리고, 원두도 200g 단위로 팔아요. 영업시간은 화~일 10:00~19:00이고
월요일은 쉬어요. 가게 사진은 아직 없어요.
```

스킬 없는 세션은 557.4초, 도구 호출 10회, 103,171토큰으로 작업을 마쳤습니다. 스킬 적용 세션은 5,979.3초로 약 100분이 걸렸고 도구 호출 239회, 617,037토큰을 소모했습니다. 시간은 약 10.7배, 토큰은 6.0배입니다. 전사 타임스탬프 기준 구간별 소요 시간은 아래와 같습니다.

| 경과 시간 | 한 일 |
| --- | --- |
| 0~1분 | SKILL.md와 copy 계열 5개, system, layout-v4, sections, photos, moments, motion, gate 등 레퍼런스 12개를 읽고 스타터, 장소형 히어로, 모먼트 데모 HTML 확인 |
| 1~2.5분 | 글꼴 목록 내 한글 포함 여부 grep 확인 후 `gate.mjs --start index.html --kind place --category "로스터리 카페, 핸드드립 커피, 원두" --primary "망원동 지도 보기"` 실행으로 게이트 활성화 |
| 2.5~12분 | 팔레트와 글꼴 추첨, `photos.mjs pick` 사진 선택, `photo-chapters` 모먼트 추첨, 사진 내려받기, 커먼즈 실시간 검색 17회, 후보 사진 개별 확인 |
| 16분 | 18,663자 분량의 첫 `index.html`과 한글 글꼴 서브셋 도구 작성, 사진 출처 페이지 `credits.html` 생성, 문구 검사 실행 |
| 17~86분 | 캡처, 레이아웃 검사, 회당 약 7분 걸리는 5개 폭 전체 검사, 수정을 반복하며 게이트 1라운드 FAIL 3건, 2라운드 FAIL 1건 후 PASS 달성 |
| 86~100분 | `npx vite build` 실행 중 키트 동적 import 오류 확인, `vite.config.js` 작성, 최종 전체 검사 및 게이트 재확인 PASS, Chrome 임시 프로필 정리 |

마지막 86~100분 구간은 실험 안내 문구 실수에서 비롯됐습니다. 스킬 적용 세션 규칙에 관리자 앱 과제에서 쓰던 `npx vite build` 검증 문구를 그대로 남겨 둔 탓에 세션이 빈 폴더에서 `npx --yes vite`로 vite를 받아 빌드를 시도했습니다. 번들러가 키트의 동적 import 경로를 처리하지 못해 스크롤 사진 구간이 깨지자 세션이 정적 파일을 그대로 복사하는 설정을 추가했습니다. 스킬 미적용 세션에는 빌드 단계 없음으로 안내했으므로 이 구간만큼 두 세션의 조건에 차이가 있습니다.

*[그림] 127.0.0.1에서 연 두 카페 홈페이지의 1440×900 첫 화면입니다. 왼쪽은 headless Chromium으로, 오른쪽은 스킬의 shoot.mjs로 캡처했습니다. 사진은 세션이 선택한 위키미디어 커먼즈 자료이며 작가와 라이선스는 부록에 기록했습니다.*

첫 화면 인상부터 뚜렷하게 갈립니다. 스킬 미적용 세션은 크림색 바탕(`#f3eee6`)에 세리프 제목 글꼴 Gowun Batang, 갈색 강조색, 망원동 로스터리 카페라는 작은 상단 키커, 선으로 그린 드리퍼와 잔 일러스트를 배치했습니다. 깔끔하지만 frontend-design이 지목하는 크림 바탕과 세리프 및 테라코타 군집(1), 그리고 Impeccable과 Hallmark가 생성 흔적으로 잡는 상단 키커 패턴에 그대로 해당합니다. 제목 역시 감성적인 수식 문구입니다. 반면 taste-skill 세션은 실사 사진이 첫 화면을 채우고 망원동의 작은 로스터리 카페라는 제목으로 업종과 장소를 직접 밝힙니다. h1에 업종과 고객 또는 장소를 명시하고 첫 화면에 구체적인 사실 하나를 배치하라는 SKILL.md 규칙이 반영된 결과입니다. 배경색은 추첨된 `moss-sand` 팔레트의 퍼티색이며 강조색은 올리브색입니다.

*[그림] 1440px 전체 페이지를 같은 비율로 축소한 비교입니다. 오른쪽은 shoot.mjs가 스크롤 고정 구간을 장면별로 펼쳐 캡처해 생두, 로스터, 드리퍼 세 장면이 세로로 이어져 보입니다.*

*[그림] 390px 모바일 첫 화면입니다. taste-skill 결과는 상단 메뉴를 햄버거 버튼으로 접고 주요 버튼을 가로 폭 전체로 넓히며 하단에 지도 보기 바를 고정합니다.*

두 결과물에 동일한 검증 스크립트를 실행한 수치입니다. 기본 페이지 점검은 자체 headless 스크립트인 `landing_check.py`로, 전송 용량은 1440px 기준 `perf.mjs`로, 규칙 검사는 `consistency.mjs --quick --widths 1440,390 --page place`로 측정했습니다. 스킬 미적용 페이지를 스킬의 규칙으로 채점한 수치이므로 FAIL 건수는 해당 스킬 기준에 따른 결과입니다.

|  | 스킬 없음 | taste-skill |
| --- | --- | --- |
| 세션 시간, 도구 호출, 토큰 | 557.4초, 10회, 103,171 | 5,979.3초, 239회, 617,037 |
| 브라우저 확인 여부 | 없음, 실험 규칙상 금지 | 있음, 스킬 스크립트 실행 및 캡처 확인 |
| 만든 파일 | `index.html` 243줄, `styles.css` 693줄, `main.js` 124줄, `favicon.svg`, 합계 27.5KB | 인라인 CSS 66줄을 포함한 `index.html` 306줄, `credits.html`, `tools/ko-font.mjs`, `vite.config.js`, `favicon.svg`, `share.jpg`, 키트 복사본 1,523개와 사진 33개 2.7MB를 포함한 `assets/` 27MB |
| 1440 / 390 페이지 길이 | 3.4 / 4.8화면 | 7.0 / 8.0화면 |
| 사진 | 0장, SVG 일러스트 2개 | 위키미디어 커먼즈 타 매장 대역 사진 10장, img 요소 12개 |
| 글꼴 | Gowun Batang + Gowun Dodum | Gabarito + Figtree + 사용 글자만 추린 Gowun Dodum |
| 1440px 기준 perf.mjs 전송량 | 432.8 KiB, 요청 31개 중 글꼴 파일 25개 380.3 KiB | 1,014.7 KiB, 요청 34개 중 이미지 12개 801.6 KiB, 글꼴 3개 76.6 KiB |
| 페이지 외부 요청 | fonts.googleapis.com 1, fonts.gstatic.com 25 | fonts.googleapis.com 2, fonts.gstatic.com 3 |
| perf.mjs 판정 | 글꼴 파일 수 및 글꼴 바이트 초과로 FAIL 2 | FAIL 0, WARN 4 |
| 1440, 390 quick 기준 consistency.mjs | FAIL 46, WARN 16 | 면제 2건 포함 게이트 PASS, 5개 폭 전체 검사 면제 처리된 FAIL 1건 및 WARN 36건 |
| 390px 가로 넘침, 콘솔 오류 | 없음, 없음 | 없음, 없음 |
| 임의 생성 정보 | 없음, 원두 가격란에 매장 문의 안내 표기 | 배전도별 메뉴 3종과 가격 8개 생성, `data-assumed` 표시 후 응답에서 확인 요청 |

스킬 적용 결과에서 확인한 주요 특징은 다음과 같습니다.

- **대역 사진 여부는 보고서에만 표시됩니다.** 사용된 사진은 10장이며 두 장이 두 번씩 쓰여 img 태그는 12개입니다. 7장은 스킬 내장 목록(`data-source="library-057"`), 3장은 실시간 검색(`data-source="stand-in"`)에서 가져왔습니다. 이미지 아래 캡션을 금지하는 하우스 규칙 때문에 화면 본문에는 대역 표시가 없고 푸터 한 줄과 `credits.html`에만 출처가 적힙니다. 에이전트 응답에서는 사진 10장 모두 위키미디어 커먼즈의 다른 매장 사진을 임시로 썼으며 화면에는 표시가 없다고 알리고 교체 대상 위치를 하나씩 안내했습니다. 검수 없이 그대로 배포하면 다른 매장의 로스터 사진이 그대로 노출됩니다.
- **임의 가격을 채워 넣습니다.** SKILL.md는 장소형 페이지에서 시간과 가격을 `data-assumed` 속성으로 표시하면 임의 값을 넣어도 된다고 허용합니다. 그 결과 핸드드립 6,500원, 원두 200g 18,500원 같은 가격이 들어갔습니다. 반면 스킬 미적용 세션은 가격을 비워 두고 요청에 없는 내용은 임의로 적지 않았다고 답했습니다.
- **외부 네트워크 요청 내역입니다.** 세션의 Node 스크립트가 보낸 요청은 커먼즈 검색 API 17건과 `upload.wikimedia.org` 사진 내려받기 31건을 합쳐 총 48건이었습니다. 검색어는 pour over coffee, coffee dripper, hand drip coffee, gooseneck kettle, V60 coffee 같은 영어 일반 명사였으며 `picsum.photos`는 호출되지 않았습니다. 이와 별도로 세션이 후보 사진 32장을 원본 크기로 확인하라는 지침에 따라 `curl`과 User-Agent `photo-check/1.0`으로 내려받으면서 프로젝트 외부인 세션 scratchpad에 6.1MB를 저장했습니다. 격리 규칙 위반이라 종료 후 작업 폴더 내부로 옮겼으며, 매장 이름이나 고객 정보는 외부로 나가지 않았습니다.
- **세션이 자체 스크립트로 한글 글꼴 용량을 줄였습니다.** 추첨된 Gabarito와 Figtree에 한글이 없어 세션이 Gowun Dodum을 대체 글꼴로 연결했습니다. 이어서 Google Fonts의 `text=` 파라미터로 페이지에 쓰인 한글 글자만 담은 단일 파일을 내려받는 `tools/ko-font.mjs`를 작성해 글꼴을 파일 3개, 76.6 KiB로 줄였습니다. 스킬 미적용 세션은 같은 Gowun 계열 글꼴 전체를 불러와 파일 25개, 380.3 KiB를 썼습니다. 다만 본문 문구를 수정할 때마다 서브셋 스크립트를 다시 실행해야 합니다.
- **검사기와 키트 세 곳에서 한국어 미지원이 드러났습니다.** 라틴 문자 기준 48자까지 제목을 늘려 시험하는 `hero-lines` 검사가 한글 46자를 넣고 FAIL을 냈고, 세션은 한글 한 글자 폭이 라틴 두 글자에 해당한다는 사유로 면제 처리했습니다. `copy-lint.mjs`는 209단어 0 FAIL, 0 WARN으로 통과시켰지만 영어 전용 규칙이라 실제 한국어 문구는 검증하지 못했습니다. 키트의 `system.js`는 모바일 메뉴 버튼에 `aria-label="Show 메뉴 links"`를 붙이고 영업 상태 문구를 Open now, until 형태의 영어로만 출력합니다. 키트 원본 수정 금지 규칙 때문에 세션은 이를 그대로 두고 응답에서 알렸습니다.
- **모바일 길이가 기준보다 길어졌습니다.** 장소형 페이지는 모바일 7화면 이하가 기준이지만 스크롤 고정 사진 구간 하나가 3화면을 차지해 총 8화면이 됐고, 세션은 이를 두 번째 면제 항목으로 기록했습니다.
- **결과 폴더에 27MB 키트가 통째로 복사됩니다.** SKILL.md 0단계가 키트의 `assets` 폴더 전체를 프로젝트에 복사하도록 지시하기 때문에 실제 페이지가 요청하는 파일 34개와 무관하게 모먼트, 장면, 셰이더, 3D 오브젝트, 아이콘이 전부 포함됩니다. 정리 없이 배포하면 미사용 파일 1,500여 개가 함께 올라갑니다.

Stop 훅 동작도 점검했습니다. 세션 종료 시점에는 이미 게이트가 PASS되어 `build.done.json`으로 닫힌 상태였습니다. 같은 폴더에서 SKILL.md의 훅 명령을 실행하자 0.03초 만에 출력 없이 통과했고 `gate.json` 로그에 `"decision": "allow", "reason": "no build is active here"`가 기록됐습니다. 실제 Claude Code 런타임이 아니라 훅이 세션 종료를 중간에 가로막는 장면은 직접 확인하지 못했으나, 세션이 게이트 스크립트를 세 차례 직접 실행하며 확인한 출력 형식이 훅 출력과 동일합니다.

*실행 결과*

```
gate: checking index.html (place); this takes a few minutes on a CPU Chrome
gate: 3 FAIL open
  FAIL split-pair       section#visit > div.wrap > div.grid.grid--top "망원동서울 마포구 화요일⁠–⁠일요일10:00–19:00월요일휴무 로스팅가"  [1440]
       the split's left column starts with a picture or a box, not text: text left, the visual right, on every split (SR-8)
  FAIL hero-lines       section.hero h1  [1440, 390]
       the check fills the h1 to 46 characters (this hero's maxChars in heroes.json), not the page's own: it takes 3 lines at 1440, 2 at most
  FAIL screen-height    #menu section.section.g2m "핸드드립과 원두 200g 마셔 본 원두는 그대로 200g씩"  [390]
       1707px, 2.02 screens; a section is exactly one or two (--h), or on a phone at least one that its content fills
…
GATE: FAIL 3 (round 1 of 3)
…
gate: no open FAIL
  WAIVED hero-lines section.hero h1: Korean page: the stress pads the h1 to the 48-character Latin limit, but each Hangul syllable is set full-width …
  14 WARN (not blocking), first: scroll-reveal section#roasting "생두가 한 잔이 되기까지 원두는 가게에서; …
GATE: PASS
```

## Impeccable, Hallmark, frontend-design과의 비교

네 스킬 모두 전형적인 AI 생성 화면을 피하려 하지만 개입하는 단계와 범위가 다릅니다. frontend-design은 9,390바이트 분량의 지침 한 장이며 검사기가 없습니다. Impeccable은 규칙 62개 탐지기와 polish, critique 명령으로 기존 화면을 다듬습니다. Hallmark는 테마 50개와 페이지 골격에서 조합을 뽑고 바닥 규칙(Floor)과 `sloplint`로 새 페이지를 만듭니다. taste-skill은 Hallmark와 같은 추첨 및 브라우저 린트 계열이면서 대상을 회사와 가게 사이트로 좁히고 업종별로 허용 재료를 제한합니다. 여기에 실사 사진 검색, 섹션당 1화면 또는 2화면 높이 강제, Stop 훅 종료 게이트까지 결합했습니다.

생성 흔적을 판정하는 기준도 조금씩 다릅니다. taste-skill은 보라색을 전면 금지하고 이미지 캡션과 기울어진 요소를 FAIL로 처리하며, 상단 키커는 `copy-lint.mjs`에서 다섯 개 이상일 때 WARN으로 잡습니다. 이 기준은 Hallmark Floor와 비슷하지만 글꼴 목록에는 Impeccable의 `overused-font` 규칙이 제외하는 Geist와 Fraunces가 포함돼 있습니다. 스킬 미적용 카페 페이지는 frontend-design의 첫 번째 군집과 Impeccable 및 Hallmark의 키커 규칙에 걸리는 형태였으며, taste-skill 검사기는 같은 페이지에서 영하 3.0도 기울어진 원두 봉투 그림 `tilt`, 요구 기준 7:1에 못 미치는 본문 대비 6.7:1, 주요 버튼 누락 `cta`, 섹션 높이를 FAIL로 판정했습니다. 관리자 화면에서는 frontend-design이 불필요한 장식을 줄이는 방식으로 흔적을 남긴 반면 taste-skill은 적용 자체를 보류했습니다. Impeccable과 Hallmark 검사기를 이번 두 카페 페이지에 교차 실행하지는 않았습니다.

## 장단점 정리

### 장점

- SKILL.md에 적용 대상이 명확히 적혀 있어 범위 밖인 관리자 화면 요청에서 에이전트가 스스로 적용을 멈추고 억지로 랜딩 페이지 구조를 씌우지 않았습니다.
- 브라우저 캡처 확인 절차가 실제 레이아웃 버그를 잡았습니다. 관리자 과제에서 기준선 두 세션이 놓친 390px 가로 밀림을 캡처 이미지로 발견해 수정했습니다.
- 카페 홈페이지 과제에서 전형적인 AI 생성 페이지와 확연히 다른 결과를 냈습니다. 실사 사진이 화면을 이끌고 제목이 업종과 장소를 명확히 전달하며 크림 바탕, 세리프, 상단 키커 조합이 빠졌습니다. 사진 출처와 라이선스가 기록되고 대역 사진과 임의 가격도 응답에서 빠짐없이 고지합니다.
- 종료 게이트가 미완성 상태의 작업 종료를 막아 줍니다. 1라운드 FAIL 3건에서 2라운드 1건, 최종 PASS로 실제 오류를 줄였고 면제 항목은 사유와 함께 파일에 남깁니다.
- 용량 검사기인 `perf.mjs`가 한글 웹폰트 분할 파일 25개 문제를 수치로 짚어 내어 세션이 글꼴 용량을 76.6 KiB로 최적화하도록 유도했습니다.

### 한계와 주의점

- 실행 비용이 큽니다. 동일한 카페 페이지 제작에 시간 10.7배, 토큰 6.0배를 썼으며 CPU Chrome 기준 회당 약 7분이 걸리는 5개 폭 전체 검사를 여러 차례 반복합니다.
- 한국어 지원이 없습니다. 글꼴 짝 39개가 전부 라틴 글꼴이고 문구 검사는 영어 전용이며 제목 길이 검사는 라틴 문자 폭을 기준으로 삼습니다. 키트 스크립트는 영어 aria 속성과 Open now 문구를 출력합니다. 이번에는 에이전트가 일부 보완했지만 매번 재현된다는 보장은 없습니다.
- 대역 사진과 임의 가격이 페이지 화면에 별도 표시 없이 들어갑니다. 규칙상 의도된 동작이고 보고서에는 적히지만 응답 보고서를 확인하지 않고 배포하면 잘못된 정보가 그대로 공개됩니다.
- 키트 전체 복사로 프로젝트에 27MB가 추가되며 스킬 설치본 자체도 39MB입니다.
- 스크립트가 사용하는 로컬 포트가 5200~5399, 5740~5779 대역에 흩어져 있고 `check.mjs`는 포트를 바꿀 수 없으며 기본 브라우저는 사용자의 실제 Chrome 앱을 가리킵니다. 한 장비에서 여러 작업을 동시에 돌리려면 별도 격리 설정이 필요합니다.
- 하위 세션 두 개 모두 격리 규칙 밖 동작을 한 번씩 수행했습니다. 관리자 세션은 자체 Chrome 제어 스크립트를 작성했고 카페 세션은 후보 사진을 프로젝트 외부 경로에 내려받았습니다. 스킬 지침이 원본 크기 확인과 브라우저 검증을 강하게 요구하므로 실제 도입 시 허용 범위를 사전에 정해 두어야 합니다.

> **주의: 설치 전 확인 사항**
>
> SKILL.md 머리말에 `hooks.Stop`이 선언돼 있습니다. Claude Code 문서 기준으로 스킬 훅은 해당 스킬을 처음 호출한 뒤부터 대화가 끝날 때까지 남으며, 활성 빌드가 있으면 멈출 때마다 headless Chrome 검사를 최대 9.5분 실행해 종료를 막습니다. 사진 검색어는 `commons.wikimedia.org`로, 사진 파일 내려받기는 `upload.wikimedia.org`와 `picsum.photos`로, 아이콘 요청은 `cdn.jsdelivr.net`으로 전송됩니다. 완성된 페이지는 방문자 브라우저에서 Google Fonts를 호출하며 별도 텔레메트리는 발견되지 않았습니다. `CHROME_PATH`를 지정하지 않으면 `/Applications/Google Chrome.app`을 headless로 실행하고 프로필은 OS 임시 폴더에 생성합니다.

## 활용 시나리오

### 회사와 가게 소개 페이지 초안 제작: 직접 확인

사진 자료가 없는 소규모 매장이나 신규 서비스의 첫 홈페이지 초안을 만들 때 적합합니다. 결과물을 받은 뒤에는 응답에 정리된 가정 항목과 교체 필요 목록부터 확인해 대역 사진과 `data-assumed` 값을 실제 자료로 바꿔야 합니다. 한국어 페이지라면 대체 글꼴 설정과 키트의 영어 고정 문구도 함께 점검해야 합니다.

### 검사기 스크립트만 단독 활용: 직접 확인

`consistency.mjs`와 `perf.mjs`는 전체 스킬 절차 없이 단일 페이지를 넘겨 바로 실행할 수 있습니다. 스킬 미적용 카페 페이지에서 본문 색상 대비 미달, 기울어진 일러스트, 모바일 탭 영역 크기, 한글 웹폰트 25개 분할 로드를 잡아냈습니다. 마케팅 페이지 QA 도구로 쓸 만하며, 기존 관리자 화면에서는 FAIL 26건이 나온 만큼 관리자나 앱 화면에는 기준이 맞지 않습니다.

### 관리자 및 앱 화면 개선 작업에서는 제외: 직접 확인

관리자 화면 과제에서는 31KB 분량의 지침을 읽고도 실제로 활용한 요소가 캡처 확인 수단뿐이었습니다. 현대화 to-be 화면을 다듬는 작업이라면 frontend-design을 쓰거나 브라우저 확인이 필요할 때 webapp-testing 같은 가벼운 도구를 붙이는 편이 낫습니다.

### Hallmark 및 Impeccable과 단계 분리: 아이디어

신규 회사 사이트 초안은 taste-skill로 작성하고 완성 후 Impeccable 탐지기로 생성 흔적을 한 번 더 점검하는 구성을 고려할 수 있습니다. 다만 Geist, Fraunces처럼 두 도구의 허용 글꼴 기준이 다른 항목은 팀에서 우선순위를 정해야 하며 이번 실험에서는 직접 실행하지 않았습니다.

## 결론

taste-skill은 추상적인 디자인 감각을 설명하는 문서보다 회사 소개 사이트를 제작하는 절차와 브라우저 검사기에 가깝습니다. 색상과 글꼴은 스크립트로 뽑고 사진은 외부에서 구해 오며 종료 전에는 브라우저로 수치 검사를 돌립니다. 덕분에 카페 홈페이지는 전형적인 AI 생성 페이지와 다른 인상을 갖췄지만 100분과 61만 토큰이 들었고 대역 사진과 임의 가격은 사람이 직접 걸러야 합니다. 관리자 화면처럼 대상 밖의 작업에서는 에이전트가 본문을 읽고 적용을 멈췄습니다. 회사와 가게 사이트 초안을 자주 맡긴다면 프로젝트에 두고 쓸 만하며, 그렇지 않다면 검사기 스크립트만 골라 활용하는 편이 효율적입니다.

```
# 프로젝트 폴더에만 설치 (이번에 쓴 방법)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill design-taste-frontend -y
# 검사기만 써 보기 (Node 22+, Chrome)
CHROME_PATH=<headless Chrome> node .claude/skills/design-taste-frontend/scripts/consistency.mjs index.html --quick --widths 1440,390 --page place
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro, Node 22.23.3, Python 3.14, uv 0.11.32, Homebrew ffmpeg, Playwright 1.63.0 내장 Chrome for Testing |
| 분석 대상 | `Leonxlnx/taste-skill` 커밋 `952435f`, 2026-11-27 Merge pull request #227, tasteskill 2.5.1, MIT 라이선스, 2026-12-04 기준 스타 125,199개 및 포크 8,477개 |
| 설치 | skills CLI 1.9.1, 가짜 HOME 격리, 관리자 앱 4.4초 및 카페 폴더 3.3초 소요, 각 39MB |
| 하위 세션 | Claude Opus 5.5 동일 모델 3개 세션 10:12:30 동시 시작. 스킬 적용 관리자 화면 468.8초, 42회, 128,272토큰, 스킬 적용 카페 5,979.3초, 239회, 617,037토큰, 스킬 미적용 카페 557.4초, 10회, 103,171토큰. 개발자 추가 질문 없음. 관리자 화면의 스킬 미적용 및 frontend-design 비교치는 공통 기준선 사용 |
| 포트 | 배정 대역 5231~5239 사용, 스킬 내 `check.mjs` 고정 대역인 5770~5779만 추가 허용. Chrome DevTools 포트는 임의 할당, 종료 후 전체 포트 해제 확인 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/taste-skill` 전체 69MB, .git 29MB, 파일 1,665개 |
| 작업 폴더 외부 잔류 파일 | skills CLI와 카페 세션의 `npx --yes vite`가 사용한 `~/.npm/_npx` 캐시, Playwright가 사용한 `~/.cache/uv` 캐시만 남음. 카페 세션이 scratchpad에 내려받은 후보 사진 6.1MB는 `work/taste-skill/home/scratch-leftover`로 이동 완료 |

카페 캡처에 포함된 위키미디어 커먼즈 사진 출처, 페이지 내 `credits.html` 기준:

- Jameswasswa, CC BY-SA 4.0: [Final\_part\_of\_the\_roasted\_beans\_out\_for\_cooling.jpg](https://commons.wikimedia.org/wiki/File:Final_part_of_the_roasted_beans_out_for_cooling.jpg)
- Jameswasswa, CC BY-SA 4.0: [Closer\_look\_at\_the\_coffee\_beans\_from\_the\_coffee\_roasting\_machine\_looking\_at\_their\_progress.jpg](https://commons.wikimedia.org/wiki/File:Closer_look_at_the_coffee_beans_from_the_coffee_roasting_machine_looking_at_their_progress.jpg)
- Jameswasswa, CC BY-SA 4.0: [Closer\_look\_at\_the\_progress\_of\_the\_coffee\_beans\_in\_the\_roasting\_machine\_as\_they\_change\_color.jpg](https://commons.wikimedia.org/wiki/File:Closer_look_at_the_progress_of_the_coffee_beans_in_the_roasting_machine_as_they_change_color.jpg)
- Joshua Newton, CC0: [Joshua\_Newton\_2016-10-01\_(Unsplash\_XpyD7z6AP4g).jpg](https://commons.wikimedia.org/wiki/File:Joshua_Newton_2016-10-01_(Unsplash_XpyD7z6AP4g).jpg)
- Alex Jones, CC0: [Alex\_Jones\_2014\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Alex_Jones_2014_(Unsplash).jpg)
- Thomas Martinsen, CC0: [Drip\_brewing\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Drip_brewing_(Unsplash).jpg)
- Nathan Dumlao, CC0: [Nathan\_Dumlao\_2017-05-27\_(Unsplash).jpg](https://commons.wikimedia.org/wiki/File:Nathan_Dumlao_2017-05-27_(Unsplash).jpg)
- Bex Walton from London, England, CC BY 2.0: [V60\_pourover\_at\_Lumberjack,\_Camberwell\_(25541813406).jpg](https://commons.wikimedia.org/wiki/File:V60_pourover_at_Lumberjack,_Camberwell_(25541813406).jpg)
- Robijuniarta, CC BY-SA 4.0: [Manual\_Brew\_V60.jpg](https://commons.wikimedia.org/wiki/File:Manual_Brew_V60.jpg)
- Kim Sanso, CC0: [Manual\_drip\_(pour-over)\_coffee.jpg](https://commons.wikimedia.org/wiki/File:Manual_drip_(pour-over)_coffee.jpg)

```
# 클론, 설치
git clone --depth 1 https://github.com/Leonxlnx/taste-skill.git repos/taste-skill
cp -R work/_skills-bench/base work/taste-skill/app-admin
env -i … npx -y skills@1.9.1 add Leonxlnx/taste-skill --agent claude-code --skill 'design-taste-frontend' -y < /dev/null
# 벤치 환경(.bench-env.sh): CHROME_PATH=bin/chrome(--use-mock-keychain), TASTE_SKILL_TMP, TASTE_SKILL_ICON_CACHE, TMPDIR,
#   NODE_OPTIONS=--import=bin/portguard.mjs(5231~5239·5770~5779 밖 listen 실패, listen·fetch 기록)
# 손으로 돌린 스크립트
node <skill>/scripts/shoot.mjs --url index.html --w 1440 --out shots/starter-1440.png --port 5232      # 21.0초
node <skill>/scripts/start.mjs deal --page place --trade cafe --history .taste-skill/history.json      # 0.03초
node <skill>/scripts/photos.mjs pick --trade cafe --draft-lead --pictures 8 --sections hero,bar,roastery,coffee,beans,visit --seed s1
node <skill>/scripts/consistency.mjs dist/index.html --root dist --quick --widths 1440,390 --port 5238   # 원래 관리자 화면, 47.5초
# 하위 세션 3개(Agent 도구) → 결과 확인
npx vite preview --host 127.0.0.1 --port 5235 --strictPort      # 관리자 화면
uv run --quiet --with playwright==1.63.0 python -I ab_check.py http://127.0.0.1:5235/ taste shots
python3 -m http.server 5236 --bind 127.0.0.1   # 카페(스킬 없음)
python3 -m http.server 5237 --bind 127.0.0.1   # 카페(스킬 있음)
uv run --quiet --with playwright==1.63.0 python -I landing_check.py http://127.0.0.1:5236/ plain shots
uv run --quiet --with playwright==1.63.0 python -I landing_check.py http://127.0.0.1:5237/ taste shots
node <skill>/scripts/perf.mjs index.html --port 5233 …                       # 두 카페 페이지
node <skill>/scripts/consistency.mjs index.html --quick --widths 1440,390 --page place --port 5238 …   # 스킬 없는 카페, 85.7초
node <skill>/scripts/shoot.mjs --url index.html --w 1440|390 --port 5232 --no-tiles …                 # 스킬 카페 최종 캡처
# Stop 훅 흉내: SKILL.md의 hooks.Stop 명령을 각 폴더에서 stdin JSON과 함께 실행 → 둘 다 출력 없이 exit 0
```
