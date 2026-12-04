---
name: 2026-12-01-impeccable
description: "원문 글: Impeccable로 AI 티 나는 랜딩 고치기. 코딩 에이전트가 polish, bolder, critique 같은 디자인 명령을 알아듣게 해 주는 스킬이에요. LLM 없이 규칙만으로 'AI 슬롭'을 찾아내는 탐지기도 같이 들어 있고요."
metadata:
  type: "article"
  title: "Impeccable로 AI 티 나는 랜딩 고치기"
  date: "2026-12-01"
  repo: "pbakaus/impeccable"
  tags: ["AI×FE", "에이전트 스킬", "디자인 QA"]
  reading_minutes: 30
  byline: "github.com/pbakaus/impeccable 읽는 데 30분 커밋 d0a9235 · npm 4.12.1 · 엔진 0.1.33"
  human_page: "../../site/2026-12-01-impeccable.html"
---

# Impeccable로 AI 티 나는 랜딩 고치기

코딩 에이전트가 polish, bolder, critique 같은 디자인 명령을 알아듣게 해 주는 스킬이에요. LLM 없이 규칙만으로 'AI 슬롭'을 찾아내는 탐지기도 같이 들어 있고요.

## 요약

Impeccable은 코딩 에이전트용 디자인 스킬(명령 24개)에, LLM 없이 규칙 62개로 'AI가 만든 티'를 찾는 탐지기를 묶은 도구예요. 일부러 뻔하게 만든 랜딩 페이지에 critique와 polish를 한 번씩 돌렸더니 렌더링 검사 34건이 1건으로 줄었어요.

**판정: 탐지기부터 써 볼 만해요** 탐지기는 빠르고 결과가 일정해서 CI나 PR 검사에 떼어 넣기 좋아요. 스킬은 지침이 무거운 데다 훅과 live 모드, 텔레메트리 기본값을 먼저 확인해야 하니 탐지기를 개발 서버에 한 번 돌려 본 뒤에 들이세요.

### 이번에 돌려 본 순서 (1회)

1. **정적 검사**: 브라우저 없이 HTML과 CSS 파일만 읽어 0.27초 만에 45건을 찾았어요.
2. **렌더링 검사**: URL을 넘기면 headless Chromium으로 계산된 스타일을 읽어 1280px에서 34건, 390px에서 36건이 나왔어요.
3. **critique**: LLM 리뷰와 탐지기 증거를 서로 모르게 돌려 합쳤고 15/32점, 우선순위 이슈 다섯 개가 나왔어요.
4. **polish**: 브랜드 색과 문구, 섹션 순서는 두고 결함만 고쳤어요.
5. **다시 검사**: 렌더링 검사에는 일부러 둔 Inter 글꼴 1건만 남았어요.

### "AI가 만든 티"를 어떻게 짚을까요?

코딩 에이전트에게 랜딩 페이지를 만들어 달라고만 하면 어디서 본 듯한 화면이 나와요. Inter 글꼴에 보라에서 파랑으로 넘어가는 그라데이션, 제목 위의 작은 대문자 라벨, 이모지를 넣은 기능 카드 여섯 개까지요. 티가 난다고 말하기는 쉬운데 무엇이 왜 문제인지 집어 설명하기는 어렵죠.

Impeccable은 이 문제를 두 갈래로 풀겠다는 도구예요. 한쪽은 "더 과감하게", "마무리 손질" 같은 요청을 에이전트가 알아듣는 명령으로 바꿔 둔 스킬이고, 다른 쪽은 그런 티를 규칙으로 찾아내는 탐지기예요. 그래서 가상의 AI 분석 SaaS "Nexora" 랜딩 페이지를 일부러 뻔하게 짜서 넣어 봤어요.

*[그림] 일부러 뻔하게 만든 페이지에 탐지기 오버레이 detect.js를 주입한 모습. 찾은 문제마다 노란 라벨이 붙어요.*

### 스킬, 엔진, 훅 세 부분이에요

Impeccable은 크게 세 부분으로 나뉘어요. 에이전트가 `/impeccable polish`처럼 명령과 대상을 받으면 해당 지침 파일을 읽고 그대로 따라 일하는 식이죠. 레포 루트에는 Claude Code, Cursor, Codex, Copilot 등 20개 도구용 설치본이 폴더별로 들어 있어요.

1. **에이전트 스킬**: 89줄짜리 `SKILL.md`와 명령마다 따로 쓴 지침 파일 46개예요.
2. **Rust 엔진 바이너리**: 탐지기, 에디트 훅, live 모드 서버, 크리틱 기록 저장을 하나가 맡아요.
3. **훅**: 에이전트가 파일을 고칠 때마다 탐지기를 돌려 결과를 대화에 넣어 줘요.

설치 전에 스크립트부터 봤는데 npm 패키지 4.12.1에는 설치 때 도는 스크립트가 없었어요. 받은 엔진의 SHA-256도 레포의 `engine-checksums.txt` 값과 같았고요. 홈 폴더에 아무것도 쓰고 싶지 않아서 `IMPECCABLE_HOME`과 `HOME`을 작업 폴더 안으로 돌린 래퍼로만 돌렸어요.

### 탐지기는 파일로 한 번, 화면으로 한 번

먼저 HTML과 CSS 파일을 그대로 넣어 봤어요. 브라우저 없이 파일만 읽는데도 심어 둔 함정은 거의 다 잡혔고, 연결된 CSS까지 읽어 "보라 배경 위 회색 글자 2.2:1"도 찾아내더라고요. 오탐도 하나 있었어요. `tight-leading`이 상속된 줄 높이 1.6배를 1.28배로 잘못 봤거든요.

이번에는 로컬 서버 URL을 넘겼어요. 엔진이 headless Chromium을 띄워 계산된 스타일과 픽셀을 읽는 방식이라 히어로 뒤 방사형 빛처럼 렌더링해야 보이는 문제가 더해졌어요. 폰 크기에서는 "h1이 상자를 101px 넘친다"는 지적이 새로 나왔고요. 검사 방식과 화면 폭에 따라 결과가 달라지니 둘 다 돌려야 놓치는 게 적어요.

- 45 건: 정적 검사, 0.27초 (1회)
- 34 건: 1280px 렌더링 검사, 5.0초 (1회)
- 36 건: 390×844 렌더링 검사 (1회)
- 62 개: 규칙 수, slop 31 · quality 31

### 지침대로 critique를 해 봤어요

스킬은 예제 프로젝트에만 설치하고 제가 코딩 에이전트 역할을 맡았어요. 329줄짜리 `critique.md`는 무엇보다 두 평가를 서로 모르게 돌리라고 해요. A는 닐슨 휴리스틱 점수를 매기는 LLM 디자인 리뷰이고 B는 탐지기와 브라우저 증거예요.

저는 이미 탐지기 결과를 본 상태였어요. 그래서 A만 새 서브에이전트에 맡기고 B는 직접 돌렸는데, 이렇게 섞으면 지침상 "degraded" 실행이라 보고서 첫 줄에 그렇게 적었어요. A는 3분 29초 동안 496줄짜리 루브릭을 읽고 캡처를 본 뒤 점수를 냈고요.

*[그림] 오버레이로 본 기능 카드 영역. 카드마다 "옆 막대"와 "제목 위 아이콘 타일" 라벨이 붙어요.*

합친 점수는 32점 만점에 15점이었고 우선순위 이슈는 다섯 개였어요. 가장 급한 P0는 "모든 전환 경로가 막다른 길"이라는 지적이에요. CTA가 전부 `#start`로 가는데 그 섹션의 버튼은 다시 자기 자신을 가리키고 있었거든요.

### 리뷰와 탐지기는 서로 다른 걸 잡았어요

그라데이션 글자, 이모지 타일, 옆 막대, 낮은 대비, 카드 안의 카드는 둘 다 잡았어요. 흥미로운 건 한쪽만 잡은 것들이에요. 탐지기는 링크가 어디로 가는지, 제품이 무엇을 보여 줘야 하는지까지는 판단하지 않거든요.

폰 화면이 깨지는 것도 리뷰가 찾았어요. 미디어 쿼리가 없어서 390px 화면에서 페이지가 631px로 늘어나 가로 스크롤이 생기더라고요.

*[그림] 390px 폰 폭 첫 화면. 왼쪽 원본은 페이지 전체가 631px로 넘치고 오른쪽이 polish 뒤예요.*

**LLM 리뷰만 잡은 것 (1회)**

- 끊긴 링크
- 같은 동작에 붙은 세 가지 버튼 문구
- 폰 가로 스크롤
- 데이터가 안 보이는 분석 제품

**탐지기만 잡은 것 (1회)**

- Inter 글꼴
- 제목 위 키커 두 개

### polish는 결함만 고쳤어요

이어서 `polish.md`를 따랐어요. 첫 줄부터 "Polish is refinement, never concealed redesign."이라고 못 박는 지침이라 보라 브랜드 색과 문구, 섹션 순서는 그대로 뒀어요. 그라데이션 글자는 단색으로 바꾸고 알약 라벨과 키커, 옆 막대, 이모지 타일, 배경 빛은 걷어 냈어요. 버튼 문구를 하나로 맞추고 미디어 쿼리도 넣었고요.

Inter 글꼴과 과장된 문구, "제품 화면이 없다"는 지적은 일부러 남겼어요. 글꼴은 `typeset`이 할 일이고, 콘셉트가 틀렸으면 polish로 숨기지 말라는 게 지침이거든요.

*[그림] 1280px 첫 화면 전후. 문구와 배치는 그대로고 알약 라벨, 그라데이션 글자, 배경 빛이 빠졌어요.*

*[그림] 페이지 전체 전후. 기능 카드 여섯 개와 숫자 세 개라는 뼈대는 남아 있어요.*

- 45 → 3 건: 정적 검사, polish 전 → 후 (1회)
- 34 → 1 건: 1280px 렌더링 검사, polish 전 → 후 (1회)
- 36 → 1 건: 390px 렌더링 검사, polish 전 → 후 (1회)
- +184 / −181 줄: `index.html`과 `styles.css` 두 파일의 diff

### 훅과 DESIGN.md, 그리고 알게 된 것

실제 Claude Code 세션은 띄우지 않고 훅이 받는 JSON을 직접 꾸며 넣어 봤어요. 수정 직후에는 빠른 규칙만 돌아 2건이 나왔고, 일을 마칠 때는 전체 규칙이 돌더라고요. 오탐을 무시 목록에 넣을 때 에이전트가 스스로 하는 건 값 단위까지고 파일이나 규칙 단위는 사람 승인을 받게 선을 그어 둔 점이 마음에 들었어요.

원본 페이지에 팀 규칙을 흉내 낸 짧은 `DESIGN.md`도 넣어 봤어요. 허용 색 다섯 개와 글꼴, 모서리 두 값만 적었는데 탐지기가 바로 그 기준으로 지적을 냈어요.

- 77 / 125 건: 전체 지적 중 `DESIGN.md` 기준 지적 (1회)
- 3 건: 글꼴 위반, warning이라 실패로 잡혀요
- 45 · 22 · 7 건: 색 · 글자 크기 · 모서리, 참고용 advisory

써 보니 탐지기는 '티'까지만 봐요. polish 뒤에도 뻔한 뼈대는 그대로였으니 결과 1건이 좋은 디자인을 뜻하지는 않죠. 그래도 빠르고 결과가 일정해서, 스킬을 깔기 전에 탐지기부터 개발 서버에 한 번 돌려 보기를 권해요.

### 써 보니

**된 것**

- 심어 둔 'AI 티' 함정은 거의 다 잡혔어요
- HTML 정적 검사가 연결된 CSS로 대비까지 계산해요
- 엔진 체크섬이 맞고 `IMPECCABLE_HOME`으로 캐시를 옮겨요

**안 된 것 · 아쉬운 것**

- 정적 검사에서 `tight-leading` 오탐이 나왔어요
- JSX·TSX·CSS만 넣으면 일부 규칙만 돌아요
- critique 한 번에 지침 329줄과 루브릭 496줄을 읽어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 에이전트가 만든 화면을 디자인 QA할 때
- 팀 색·글꼴·모서리를 DESIGN.md로 걸러 볼 때
- 탐지기만 떼어 CI나 PR 검사에 넣을 때 (CI는 아이디어)

**이럴 땐 글쎄요**

- '좋은 디자인'인지 판정까지 바랄 때
- 브랜드 글꼴이 Inter·Roboto·Arial·Helvetica 중 하나일 때 (예외부터 적어야 해요)

### 어디에 써먹을 수 있을까

- **에이전트가 만든 화면을 디자인 QA할 때** [해 봤어요]: 정적 검사와 두 폭 렌더링 검사 뒤 polish로 고쳤더니 렌더링 지적이 34건에서 1건으로 줄었어요. PR 리뷰에 명령 이름을 쓰는 건 아이디어예요.
- **팀 디자인 규칙을 DESIGN.md로 적고 CI에서 거를 때** [일부만 해 봤어요]: 허용 색과 글꼴을 `DESIGN.md`에 적으니 탐지기가 77건을 잡았어요. `--sarif` 업로드로 PR에서 거르는 건 해 보지 않았어요.
- **옮긴 관리 화면을 검수할 때** [아이디어]: URL로 검사하면 low-contrast, tiny-text 같은 규칙을 그대로 쓰고 `--viewport`로 여러 폭도 볼 수 있어요. 관리 화면으로는 해 보지 않았어요.
- **에이전트 작업 중에 자동 검사를 돌릴 때** [일부만 해 봤어요]: 훅을 켜면 파일을 고칠 때는 빠른 규칙이, 일을 마칠 때는 전체 규칙이 돌아요. 실제 세션에서 지시를 잘 따르는지는 확인하지 않았어요.

### 설치 전에 알아 둘 것

- [높음] live 모드 Apply는 `codex`나 `claude`를 승인과 샌드박스를 끈 채 띄워요 (README 기준, 이번엔 안 씀).
- [중간] `-y`로 깔면 훅도 들어가는데, 모델 명령을 거부해도 돌아요 (README 기준).
- [중간] 텔레메트리는 설치 때 묻고 기본 답이 yes예요. `DO_NOT_TRACK=1`로 꺼요.
- [낮음] 로그인하면 저장소 스캔 집계를 올리는 health가 기본으로 켜져요 (문서 기준).

### 바로 시작하려면

```
# 설치 없이 탐지기만
npx impeccable detect src/
npx impeccable detect http://localhost:5173
npx impeccable detect --viewport 390x844 http://localhost:5173

# 스킬은 프로젝트 범위로 (훅 포함, 텔레메트리 끔)
DO_NOT_TRACK=1 npx impeccable install --providers=claude --scope=project
```

## 세 줄 요약

- 명령 24개짜리 코딩 에이전트용 디자인 스킬에, 규칙 62개로 'AI가 만든 티'를 찾는 탐지기를 묶어 주는 도구예요. 탐지기는 LLM도 API 키도 쓰지 않아요.
- 일부러 뻔하게 만든 랜딩 페이지에서 탐지기는 정적 검사로 45건, 1280px 렌더링 검사로 34건을 찾았어요. 스킬 지침대로 critique(15/32점)와 polish를 한 번씩 하고 나니 렌더링 검사에는 Inter 글꼴 1건만 남더라고요. "분석 제품인데 데이터가 하나도 안 보인다" 같은 지적은 polish가 다룰 범위가 아니라 그대로 남았어요.
- 에이전트가 만든 화면을 디자인 QA하거나 팀 디자인 규칙을 DESIGN.md에 적어 걸러 보고 싶은 FE 팀에 맞아요. 다만 텔레메트리 기본값과 에디트 훅, live 모드의 권한 우회 동작은 먼저 확인하세요.

코딩 에이전트에게 "랜딩 페이지 하나 만들어 줘"라고만 하면 어디서 본 듯한 화면이 나와요. Inter 글꼴에 보라에서 파랑으로 넘어가는 그라데이션, 제목 위의 작은 대문자 라벨, 둥근 사각형 안에 이모지를 넣은 기능 카드 여섯 개까지요. 리뷰에서 "AI가 만든 티가 난다"고 말하기는 쉬워요. 그런데 무엇이 왜 문제인지 콕 집어 설명하기는 어렵죠. 자칫 취향 싸움이 되기 쉽거든요.

Impeccable은 이 문제를 두 갈래로 풀겠다고 나선 도구예요. 한쪽은 "더 과감하게", "차분하게", "마무리 손질" 같은 요청을 에이전트가 알아듣는 명령으로 바꿔 둔 스킬이에요. 다른 쪽은 그런 티를 규칙으로 찾아내는 탐지기고요. 2026-12-01 기준 GitHub 스타가 119,867개라 꽤 많이들 쓰는 것 같더라고요. 그래서 탐지기가 정말 결정적으로, 그러니까 같은 입력에 늘 같은 결과를 내는지, 스킬 지침을 그대로 따르면 무엇이 나오는지 직접 확인해 봤어요.

## 디자인 어휘를 주는 스킬과 규칙 탐지기

Impeccable은 크게 세 부분으로 나뉘어요. 하나는 에이전트 스킬이에요. 89줄짜리 SKILL.md에는 명령 표와 라우팅 규칙이 들어 있고 `reference/` 폴더의 파일 46개가 명령마다 따로 쓴 작업 지침이에요. 에이전트가 `/impeccable polish 설정 화면`처럼 명령과 대상을 받으면 해당 지침 파일을 읽고 그대로 따라 일하는 식이죠. 프로젝트 맥락은 `init`이 만드는 PRODUCT.md와 `document`가 만드는 DESIGN.md에 담아 둬요.

또 하나는 Rust로 짠 엔진 바이너리예요. macOS arm64용이 21.5MB인데, 탐지기(`detect`)부터 에디트 훅, live 모드 서버, 크리틱 기록 저장까지 이 바이너리 하나가 다 맡아요. Node는 `npx`로 설치할 때만 있으면 돼요. 나머지 하나는 훅이에요. 에이전트가 파일을 고칠 때마다 탐지기를 돌려서 그 결과를 대화에 넣어 줘요. 레포 루트에는 Claude Code, Cursor, Codex, Copilot 등 20개 도구용 설치본이 폴더별로 들어 있어요.

*[그림] 이번에 일부러 뻔하게 만든 랜딩 페이지에 탐지기 오버레이 detect.js를 주입한 모습이에요. 찾은 문제마다 노란 라벨이 붙어요. 로컬 서버에 띄우고 headless Chromium으로 캡처했어요.*

## 직접 써 봤어요

Apple M5 Pro 맥북(macOS 26.6.2, Node 22.23.3)에서 돌렸어요. 먼저 레포를 받아 설치 스크립트와 엔진 다운로드 경로를 확인한 뒤 일부러 'AI 티'를 잔뜩 넣은 랜딩 페이지를 하나 준비했어요. 이 페이지를 탐지기로 정적 검사와 렌더링 검사에 걸어 보고, 규칙이 어떻게 짜여 있는지도 읽었어요. 그다음 스킬을 이 예제 프로젝트에만 설치하고 제가 코딩 에이전트 역할을 맡아 지침대로 critique와 polish를 한 번씩 했어요. API 키나 로그인이 필요한 기능은 쓰지 않았어요.

### 레포는 얇게 받고 엔진 깔리는 곳부터 확인

GitHub 기준으로 레포는 900MB가 넘는데 대부분이 히스토리예요. GitHub 트리 API로 현재 트리만 재 보니 파일 5,064개에 97MB였거든요. 그래서 `--depth 1`로 받았더니 체크아웃까지 해도 120MB, 그중 .git은 16MB였어요. 같은 스킬이 도구별 폴더와 플러그인 폴더 23곳에 2.3MB씩 복사돼 있는 것도 눈에 띄더라고요.

```
git clone --depth 1 --filter=blob:none --no-checkout \
  https://github.com/pbakaus/impeccable.git impeccable
cd impeccable && git checkout main     # d0a9235
```

설치하기 전에 스크립트부터 봤어요. npm 패키지 `impeccable` 4.12.1에는 `preinstall`, `install`, `postinstall`, `prepare`가 없어요. `prepack`과 `postpack`은 있지만 배포할 때만 돌아요. 실제 엔진은 플랫폼별 선택 의존성인 `@impeccable/cli-darwin-arm64` 0.1.33에 들어 있어요. 받은 바이너리의 SHA-256도 레포의 `engine-checksums.txt` 값과 같았고요.

엔진 캐시 위치가 좀 신경 쓰였어요. npm 실행 파일 `cli/bin/cli.js`는 플랫폼 패키지를 못 찾으면 `~/.impeccable/bin/`에 엔진을 받는데, 스킬 설치 명령 `install`도 엔진을 같은 곳에 둬요. 저는 홈 폴더에 아무것도 쓰고 싶지 않았어요. 그래서 `IMPECCABLE_HOME`과 HOME을 작업 폴더 안으로 돌리고 텔레메트리와 로그인 제안까지 끈 래퍼를 짜서 impeccable 명령은 전부 이걸로 돌렸어요.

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

래퍼에 있는 `IMPECCABLE_BROWSER`는 렌더링 검사에 쓸 브라우저를 정해요. 엔진은 브라우저를 따로 받지 않아요. 이미 설치된 Chrome, Chromium, Edge, Brave를 찾아 headless로 띄우거든요. 저는 제 Chrome 대신 Playwright 캐시에 있는 Chromium을 가리키게 했어요. 브라우저 프로필은 `TMPDIR` 아래 임시 폴더에 생겼다가 끝나면 지워졌어요.

### 일부러 뻔한 랜딩 페이지 만들기

검사 대상으로는 가상의 AI 분석 SaaS "Nexora"의 랜딩 페이지를 짰어요. 에이전트가 흔히 내놓는 모양을 그대로 흉내 낸 페이지로, `index.html` 121줄에 `styles.css` 163줄이에요. Google Fonts의 Inter, 보라-파랑 그라데이션 제목, "✨ Introducing Nexora AI 2.0" 알약 라벨, 히어로 뒤의 방사형 보라 빛부터 넣었어요. 흘러가는 고객사 로고 띠와 왼쪽에 보라 막대가 붙은 이모지 기능 카드 여섯 개, 그라데이션 숫자 통계, 카드 안의 카드도 들어갔고 깜빡이는 "Live" 점과 통통 튀는 CTA 버튼까지 달았어요. 위의 대표 그림이 바로 이 페이지예요.

예제 폴더에는 `git init`을 미리 해 뒀어요. 스킬 설치기는 "가장 가까운 `.git`이 있는 상위 폴더"를 프로젝트 루트로 잡거든요. 이렇게 해 두면 엉뚱하게 위쪽 폴더에 설치되는 일을 막을 수 있어요. 시작 상태도 커밋해 두었고요.

### 탐지기로 정적 검사하기

먼저 HTML과 CSS 파일을 그대로 넣어 봤어요. 브라우저를 띄우지 않고 파일만 읽는 방식이에요.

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

0.27초 만에 45건에 참고 4건이 나왔어요. 종료 코드는 '문제 있음'을 뜻하는 2였고요. 걸린 규칙은 18종이었는데 `--json`으로 세어 보니 gradient-text 8건, side-tab 7건, icon-tile-stack 6건, low-contrast 5건 순이더라고요. 심어 둔 함정은 거의 다 잡혔어요.

HTML 정적 검사가 연결된 CSS까지 읽어서 대비를 계산하는 건 좀 놀라웠어요. 브라우저를 띄우지도 않았는데 "보라 배경 위 회색 글자 2.2:1"을 잡아냈거든요. 반대로 CSS 파일만 따로 넣으면 정규식 규칙만 돈다고 출력 첫 줄에서 분명히 알려 줘요. JSX와 TSX도 패턴 규칙만 돌아요. 대비나 작은 글씨 같은 규칙은 렌더링된 페이지가 있어야 하니까요.

오탐도 하나 있었어요. `tight-leading`은 부제목 줄 높이를 1.28배로 봤어요. 실제로는 부제목이 body의 단위 없는 `line-height: 1.6`을 물려받아 1.6배인데 말이죠. 1.28은 body의 25.6px을 부제목 글자 크기 20px로 나눈 값과 같아요. 렌더링 검사에서는 이 지적이 나오지 않았어요.

### 렌더링해서 다시 검사하기

이번에는 페이지를 5520번 포트의 로컬 서버로 띄우고 URL을 넘겨 검사했어요. 그러면 엔진이 headless Chromium을 띄워서 실제로 계산된 스타일과 픽셀을 읽어요.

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

1280px에서는 5.0초가 걸렸고 34건에 참고 8건이 나왔어요. 대부분은 정적 검사와 겹쳤어요. 렌더링해야 보이는 히어로 뒤 방사형 빛 `radial-spotlight-glow`와 마지막 줄에 한 단어만 남는 문단 `straggler` 3건이 더해졌고요. 거꾸로 문구 규칙 `marketing-buzzword`는 정적 검사에서만 나왔어요. 폰 크기인 390×844에서는 36건이었는데, "h1이 상자를 101px 넘친다"는 `text-overflow`가 새로 보였어요. 같은 페이지라도 검사 방식과 화면 폭에 따라 결과가 달라지니 정적 검사와 렌더링 검사를 둘 다 돌려야 놓치는 게 적어요.

### 규칙은 이렇게 생겼어요

`detect --list-rules`로 전체 목록을 뽑아 봤어요. 규칙은 62개로, 'AI 티'를 보는 slop이 31개, 일반 품질을 보는 quality가 31개예요. 심각도로 나누면 warning 44개, 참고용 advisory 16개, error 2개고요. slop 쪽에는 gradient-text, side-tab, icon-tile-stack, hero-eyebrow-chip, marquee, pulsing-dot, marketing-buzzword 같은 규칙이 있어요. quality 쪽은 low-contrast, tiny-text, skipped-heading, text-overflow, line-length 같은 것들이에요. 여기에 DESIGN.md를 기준 삼아 글꼴, 색, 모서리, 글자 크기를 검사하는 `design-system-*` 규칙 4개가 더 있어요.

Rust 코드에서 규칙 하나는 두 조각으로 이뤄져요. 레지스트리에는 이름과 분류, 설명을 적고 매처에는 찾는 방법을 적어요. 아래는 `crates/foundation/src/registry.rs`와 `crates/detect/src/regex_matchers.rs`에서 그대로 옮겨 온 코드예요.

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

규칙 하나에 매처가 여러 개 붙을 수 있어요. 같은 "그라데이션 글자"라도 일반 CSS와 Tailwind 클래스를 따로 찾는 식이에요. 렌더링이 필요한 규칙은 `crates/core/src/browser`에서 DOM과 계산된 스타일을 읽고요. 설명문 `description`이 그대로 에이전트에게 가는 수정 지시가 되는 것도 재미있었어요. 레지스트리에는 외부 규칙 팩이 자기 규칙을 등록하는 확장 지점도 있어요. 문서에는 로그인한 Pro 계정용 규칙 팩이 이걸 쓴다고 적혀 있는데, 그쪽은 확인하지 않았어요.

### 예제 프로젝트에만 스킬 설치하기

README의 설치 명령은 어떤 도구에 깔지, 프로젝트와 전역 중 어느 범위로 깔지를 묻는 대화형이에요. 저는 스크립트용 플래그를 써서 Claude Code용을 프로젝트 범위에만 깔았어요. 이때 `-y`를 주면 훅 설치에도 동의한 것으로 처리돼요.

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

설치는 4.3초 걸렸어요. 출력에 보이는 `~/.impeccable`은 래퍼가 돌려 둔 가짜 HOME이에요. 실제 홈에는 `~/.impeccable`이 끝까지 생기지 않았고요. 스킬 묶음은 impeccable.style을 거쳐 GitHub 릴리스에서 받아요. 문서에 따르면 받은 ZIP의 Ed25519 서명을 바이너리에 박힌 공개 키로 확인한 다음에 푼다고 해요.

예제 폴더에 생긴 건 지침 파일 46개와 실행기가 든 2.3MB짜리 `.claude/skills/impeccable/`, `.claude/agents/`의 보조 에이전트 5개, 그리고 훅을 적어 둔 `.claude/settings.local.json`이에요. 훅은 세 시점에 걸려요. 세션 시작(SessionStart)과 파일을 쓰거나 고친 직후(PostToolUse, `Edit|Write`, 5초 제한)예요. 에이전트가 일을 마칠 때(Stop, 30초 제한)에도 걸리는데, 이때는 전체 규칙을 한 번 더 돌려요.

### 명령 어휘와 지침 파일 읽기

`npx impeccable help`를 치면 impeccable.style에서 명령 목록을 받아 보여 줘요. 모두 25개라 `/impeccable` 자신을 빼면 README가 말하는 명령 24개와 맞아요. 그중 `/craft`는 폐기 예정이고요.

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

README는 이 명령들을 다섯 묶음으로 나눠요.

| 묶음 | 명령 |
| --- | --- |
| 방향 잡기(Steer) | `bolder` `quieter` `distill` `colorize` `typeset` `layout` `animate` `delight` `overdrive` |
| 검토(Review) | `critique`(점수 매긴 UX 리뷰) `audit`(접근성·성능·반응형 기술 점검, P0~P3) |
| 마무리(Finish) | `polish` `harden` `clarify` `adapt` `optimize` `onboard` |
| 브라우저에서 반복(Iterate live) | `live` `generate` |
| 계획과 준비(Plan and set up) | `shape` `init` `document` `extract` |

지침 파일은 생각보다 구체적이에요. 33줄짜리 `bolder.md`는 "Scope is sovereign"이라는 절로 시작해요. 이름 붙은 대상 밖은 손대지 말고 시스템에 없는 색이나 글꼴, 모서리도 새로 들이지 말라는 내용이에요. "효과를 더 넣는 반사적인 답은 과감함의 반대"라는 문장도 있고요. 105줄짜리 `polish.md`는 첫 줄부터 "Polish is refinement, never concealed redesign."이에요. 고치기 전에 화면 크기별로 직접 써 보고 기능 결함부터 고치라는 순서까지 정해 뒀어요. 레포의 `scripts/token-budget.json`은 이런 파일마다 바이트 상한을 두고 빌드 때 검사해요. 예를 들어 `critique.md`는 30,500바이트예요. 에이전트 컨텍스트를 얼마나 쓰는지 관리하려는 장치죠.

### 스킬 지침대로 critique 하기

이제 제가 코딩 에이전트가 되어 `/impeccable critique the landing page`를 받았다고 치고 지침을 따라가 봤어요. SKILL.md가 시키는 첫 단계는 `scripts/impeccable context`를 한 번 돌리는 거예요.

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

PRODUCT.md가 없으니 새 화면을 만들 거면 `init`부터 하라고 해요. 지금처럼 있는 화면을 좁게 손보는 일은 그대로 진행해도 되고요. "사용자가 안 보고 있다"는 시스템 프롬프트를 핑계로 질문을 건너뛰지 말라는 지시도 들어 있더라고요. 다만 저는 질문 도구가 없는 위임 실행이었어요. 그래서 지침이 허락하는 대로 질문은 건너뛰고 그 사실을 기록해 뒀어요.

329줄짜리 `critique.md`는 무엇보다 두 평가를 서로 모르게 돌리라고 해요. A는 닐슨 휴리스틱 10개 점수와 인지 부하, 페르소나를 보는 LLM의 디자인 리뷰이고 B는 탐지기와 브라우저 증거예요. 서브에이전트 도구가 있으면 A와 B를 각각 격리된 서브에이전트로 돌려야 해요. 탐지기 결과가 A의 판단을 끌고 가지 않도록 A가 먼저 끝나야 하고요. 저는 이미 탐지기 결과를 본 상태였거든요. 그래서 A만 새 서브에이전트에 맡기면서 탐지기 결과와 로그는 읽지 말라고 막아 뒀어요. B는 제가 직접 돌렸어요. 이렇게 섞으면 지침상 "degraded" 실행이 되기 때문에 보고서 첫 줄에 그렇게 적었어요.

B는 지침에 적힌 대로 했어요. 42건에 참고 2건이 나온 `detect --json index.html`, 두 폭의 URL 검사, 그리고 오버레이예요. 오버레이는 `live-server --background --port=5521`로 띄운 서버에서 `detect.js`를 받아 새 headless 페이지에 주입하는 방식인데, 콘솔에 `[impeccable] 35 anti-patterns found`가 찍혔어요. 끝나면 `live-server stop --keep-inject`로 멈춰요. 이 플래그를 빼면 프로젝트 HTML에서 스크립트 태그를 지우는 편집까지 해요. 읽기만 하는 critique이니 그 편집은 건너뛰라는 뜻이죠.

*[그림] 같은 오버레이로 본 기능 카드 영역이에요. 카드마다 "옆 막대"와 "제목 위 아이콘 타일" 라벨이, FEATURES 라벨에는 "제목 위 키커" 라벨이 붙어요. headless 캡처에서 잘라 냈어요.*

A 서브에이전트는 3분 29초 동안 일했어요. 496줄짜리 루브릭 `critique-rubric.md`를 읽고 1280px 캡처를 본 다음 390px 캡처도 직접 찍더라고요. 두 결과를 합친 보고서의 점수표는 아래와 같아요. 랜딩 페이지라서 7번 유연성과 10번 도움말은 지침대로 n/a로 두고 32점 만점으로 환산했어요.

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

우선순위 이슈는 다섯 개였어요. P0는 "모든 전환 경로가 막다른 길"이라는 지적이에요. CTA는 전부 `#start`로 가는데 그 섹션의 버튼은 다시 자기 자신을 가리키고 있었거든요. `#demo`와 `#pricing`은 아예 없는 앵커였고요. P1은 세 개였어요. 먼저 폰에서 레이아웃이 깨져요. 미디어 쿼리가 없어서 390px 화면에서 페이지가 631px로 늘어나 가로 스크롤이 생기거든요. 대비가 낮고 움직임을 멈출 수 없다는 것도 P1이었어요. 마지막은 분석 제품인데 차트나 제품 화면이 하나도 없어서 다른 SaaS와 바꿔 끼워도 모른다는 지적이에요. P2는 가짜 "Live" 점이나 "10,000+ teams"와 "thousands of teams"가 서로 안 맞는 것처럼 꾸민 티가 나는 신뢰 신호였어요.

*[그림] 390px 폰 폭에서 본 첫 화면이에요. 왼쪽은 A 서브에이전트가 찍은 원본인데 페이지 전체가 631px로 넘쳐요. 오른쪽이 polish 뒤 모습이에요. 둘 다 headless로 캡처했어요.*

A와 탐지기가 서로 놓친 걸 잡아 준 게 흥미로웠어요. 그라데이션 글자, 이모지 타일, 옆 막대, 낮은 대비, 카드 안의 카드는 둘 다 잡았어요. 하지만 끊긴 링크와 같은 동작에 붙은 세 가지 버튼 문구, 폰의 가로 스크롤, "데이터가 안 보이는 분석 제품"은 A만 찾아냈어요. 탐지기는 링크가 어디로 가는지, 제품이 무엇을 보여 줘야 하는지까지는 판단하지 않거든요. 거꾸로 Inter 글꼴과 제목 위 키커 두 개는 탐지기만 잡았고요. 합친 보고서는 `critique-storage write`로 `.impeccable/critique/`에 저장했어요. 그런데 출력에 `Not saved to Impeccable: DO_NOT_TRACK is set. Unset DO_NOT_TRACK to enable saving.`이 함께 나왔어요. 크리틱 기록을 Impeccable 쪽에 저장하는 기능이 따로 있다는 얘기죠. 로그인하지 않았고 DO\_NOT\_TRACK도 켜 둔 상태라 무엇이 어디로 올라가는지는 확인하지 않았어요.

### 같은 페이지에 polish 한 번

이어서 `/impeccable polish`를 받았다고 치고 `polish.md`를 따랐어요. UI를 고치기 직전에 읽으라는 44줄짜리 `craft-floor.md`도 함께요. polish는 직전 크리틱 기록을 입력 가운데 하나로 쓰라고 해요.

```
.claude/skills/impeccable/scripts/impeccable critique-storage latest index.html --json
```

종료 코드 0과 함께 방금 저장한 7,746자짜리 보고서 본문이 돌아왔어요. 지침은 "polish는 다듬기이지 몰래 하는 재디자인이 아니다"라고 못 박아요. 그래서 보라 브랜드 색과 문구, 섹션 순서는 그대로 두고 결함만 고쳤어요.

- 로고 기호, 제목 강조, 숫자 세 개에 쓴 그라데이션 글자를 모두 단색으로 바꾸고 강조색은 보라 `#6d28d9` 하나로 맞췄어요.
- "✨ Introducing" 알약과 FEATURES, HOW IT WORKS 키커는 지웠어요. "New in Nexora AI 2.0"은 CTA 아래 안내 줄에 링크로 옮겼고요.
- 카드 왼쪽 막대와 이모지 타일을 빼고, 선 굵기가 한 가지인 SVG 아이콘을 제목 옆에 두었어요. 카드 안의 카드는 풀고 h4는 h3로 고쳤어요.
- 보라 빛 그림자와 방사형 배경 빛은 걷어 내고 오프셋이 있는 옅은 그림자로 바꿨어요. 유리 효과를 낸 내비게이션은 흰 바탕에 아래 선을 두는 모양으로 바꿨고요.
- 흘러가던 로고 띠는 멈춘 목록으로, "Live" 점은 "Customer story" 글자로 바꿨어요. 통통 튀는 애니메이션은 지웠고요.
- 회색 글자는 흰 바탕 위에서는 `#4b5563`~`#6b7280`로, 보라 바탕 위에서는 보라를 옅게 한 `#ede9fe`로 바꿨어요. 푸터는 11px에서 14px로 키웠어요.
- P0를 고치려고 버튼 문구를 "Start free trial" 하나로 맞추고 마지막 섹션에 이메일 입력과 버튼이 있는 폼을 넣었어요. 내비게이션에서는 없는 `#pricing` 링크를 뺐어요. "Watch Demo"는 실제로 있는 섹션으로 가는 "See how it works"로 바꿨고요.
- 860px 아래에서 한 열로 바뀌는 미디어 쿼리와 `clamp()`로 줄인 제목, 포커스 링, 텍스트 선택 색, `text-wrap: balance/pretty`도 넣었어요.

Inter 글꼴과 과장된 문구, "제품 화면이 없다"는 지적은 일부러 두었어요. 글꼴은 브랜드 정체성에 속하니 `typeset`이 할 일이에요. 문구는 polish 지침이 "주장을 바꾸기 전에 물어보라"고 하고요. 제품 증거는 "콘셉트가 틀렸으면 polish로 숨기지 말고 `bolder`나 재디자인을 권하라"는 게 지침이거든요. 검증은 지침대로 스킬의 `shot`으로 데스크톱과 폰을 한 번에 찍었는데 2.4초 걸렸어요. 데스크톱 캡처를 보니 마지막 섹션의 안내 줄이 왼쪽으로 쏠려 있어서 한 줄 고쳤어요.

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

정적 검사는 45건에서 3건으로 줄었어요. 렌더링 검사도 1280px의 34건과 390px의 36건이 각각 1건이 됐고 참고 항목은 모두 사라졌어요. 남은 건 일부러 둔 글꼴과 문구예요. diff로 보면 `index.html`과 `styles.css` 두 파일에서 184줄을 더하고 181줄을 지웠어요.

*[그림] 1280px 첫 화면 비교예요. 문구와 배치는 그대로인데 알약 라벨, 그라데이션 글자, 배경 빛, 빛나는 버튼 그림자가 빠졌어요. headless 캡처 두 장을 나란히 붙였어요.*

*[그림] 페이지 전체를 비교한 모습이에요. polish는 섹션 구성은 그대로 두고 결함만 고쳤어요. 그래서 기능 카드 여섯 개와 숫자 세 개라는 뼈대도 남아 있죠. headless 전체 페이지 캡처 두 장이에요.*

polish 지침은 크리틱의 우선순위 이슈를 모두 해결했을 때만 기록을 닫으라고 해요. 제품 증거(P1)와 신뢰 신호(P2)가 남았으니 닫지 않았죠. 그런데 수정한 뒤 `critique-storage latest`를 다시 불렀더니 종료 코드 2가 나오더라고요. 크리틱은 파일 내용의 지문을 저장해 두는데, 한 바이트라도 바뀌면 그 백로그를 닫힌 것으로 봐요. 다음 polish가 낡은 지적을 들고 오지 않게 하려는 장치예요.

### 훅이 에이전트에게 돌려주는 말

실제 Claude Code 세션은 띄우지 않았어요. 대신 훅이 받는 JSON을 직접 꾸며 넣어 봤어요. 고치기 전의 `styles.css`를 Write로 고쳤다고 가정한 PostToolUse 입력이에요.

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

출력은 `hookSpecificOutput.additionalContext`에 담겨 대화로 들어가요. 수정 직후에는 빠른 규칙만 돌아서 2건이 나왔어요. 같은 방식으로 Stop 이벤트를 넣으면 전체 규칙이 도는데, 이때 Inter 글꼴이 `[attribution unknown]` 표시를 달고 나왔어요. 세션 전부터 있던 문제일 수 있으니 범위를 넓혀 쫓지 말라는 안내도 붙어 있고요. 오탐을 무시 목록에 넣을 때 에이전트가 스스로 하는 건 값 단위(`ignore-value`)까지예요. 파일이나 규칙 단위는 사람 승인을 받으라고 선을 그어 뒀는데, 이 점이 마음에 들었어요.

### 팀 디자인 규칙을 DESIGN.md로 적어 보기

마지막으로 원본 페이지를 다른 폴더에 복사한 뒤 팀 규칙을 흉내 낸 짧은 DESIGN.md를 넣었어요. 앞머리(frontmatter)에는 허용 색 다섯 개와 글꼴 IBM Plex Sans, 모서리 6px과 12px만 적었어요.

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

전체 125건 가운데 77건이 DESIGN.md 기준 지적이었어요. 이 중 글꼴 위반 3건은 warning이라 실패로 잡혀요. 색 45건, 글자 크기 22건, 모서리 7건은 참고용인 advisory고요. 팀이 정한 색과 글꼴을 문서 하나에 적어 두면 사람이 일일이 확인하던 "이 색 우리 팔레트에 있나요?"를 탐지기가 대신 해 주는 셈이에요.

## 써 보니

### 좋았던 점

- **탐지기가 빠르고 결과가 일정해요.** 정적 검사는 0.27초, 렌더링 검사는 5초였어요. 종료 코드도 0은 깨끗함, 2는 문제 있음, 1은 검사 실패로 분명하게 나뉘어 CI에 넣기 좋은 모양이에요.
- **지적마다 고칠 방향이 붙어 있어요.** 규칙 설명이 곧 수정 지시라 사람에게든 에이전트에게든 그대로 넘기면 돼요. 오버레이를 쓰면 화면 위에 라벨까지 붙여 보여 주고요.
- **HTML 정적 검사가 생각보다 깊어요.** 브라우저 없이도 연결된 CSS를 풀어서 대비와 제목 순서까지 보더라고요.
- **지침이 에이전트의 나쁜 버릇을 직접 막아요.** "polish는 재디자인이 아니다", "대상 밖은 손대지 마라", "탐지기 결과가 리뷰를 끌고 가지 않게 A를 격리하라"처럼 규칙이 구체적이에요.
- **LLM 리뷰와 규칙 탐지기가 서로를 메워요.** 끊긴 링크와 폰 가로 스크롤은 리뷰가, Inter 글꼴과 키커는 탐지기가 잡았어요.
- **설치물이 검증돼요.** 엔진 바이너리 체크섬이 맞았어요. `IMPECCABLE_HOME`으로 엔진 캐시 위치를 옮길 수도 있었고요.

### 아쉬웠던 점

- **정적 검사에 오탐이 있었어요.** 상속된 단위 없는 `line-height`를 잘못 계산해서 `tight-leading`을 냈거든요. 렌더링 검사로 한 번 더 확인하는 게 안전해요.
- **JSX, TSX, CSS 파일만 보면 일부 규칙만 돌아요.** 대비나 작은 글씨, 넘침은 개발 서버 URL을 검사해야 나와요.
- **탐지기는 '티'까지만 봐요.** 링크가 끊겼는지, 제품이 무엇을 보여 줘야 하는지는 LLM 리뷰가 있어야 했어요. polish 뒤에도 기능 카드 여섯 개라는 뻔한 뼈대는 그대로예요. 탐지기 결과 1건이 "좋은 디자인"을 뜻하지는 않아요.
- **지침이 무거워요.** critique 한 번에 `critique.md` 329줄과 루브릭 496줄을 읽어야 하고 서브에이전트 둘에 사용자 질문까지 요구해요. 위임 실행이나 CI에서는 스스로 "degraded"라고 표시해야 하고요.
- **기본값이 공유 쪽이에요.** 텔레메트리는 설치할 때 한 번 묻는데 기본 답이 yes예요. 문서에 따르면 로그인한 상태에서는 health 기능이 기본으로 켜져 있어요. 저장소 전체를 스캔한 집계, 곧 해시와 개수를 계정에 올리는 기능이에요. 크리틱 저장도 DO\_NOT\_TRACK을 풀면 저장하겠다는 메시지를 냈어요.
- **`overused-font`가 넓어요.** Inter, Roboto, Arial, Helvetica까지 들어 있거든요. 브랜드 글꼴이 이 중 하나인 팀이라면 `ignores add-value`로 예외부터 적어 둬야 해요.
- **레포가 무거워요.** 히스토리까지 치면 900MB가 넘고 같은 스킬이 도구별 폴더 23곳에 복사돼 있어요. 쓰기만 할 거라면 `npx`면 충분해요.

> **주의: 주의: 훅과 live 모드는 승인 밖에서 돌아요**
>
> README에 따르면 Claude Code에 설치된 명령 훅은 모델의 명령을 거부해도 실행돼요. 첫 편집 때 엔진을 내려받을 수도 있고요. live 모드의 Apply는 채팅 세션이 1분 안에 폴링하지 않으면 PATH에 있는 `codex`를, 없으면 `claude`를 승인과 샌드박스를 끈 채로 실행해요. 이때 쓰는 플래그가 `--dangerously-bypass-approvals-and-sandbox` 또는 `--permission-mode bypassPermissions`이고 환경 변수도 그대로 물려받아요. live 모드를 쓸 거라면 `IMPECCABLE_LIVE_COPY_AGENT=chat` 또는 `off`를 먼저 정해 두세요. 텔레메트리는 `DO_NOT_TRACK=1`이나 `npx impeccable telemetry off`로 끌 수 있어요. 이번에 live 모드의 Apply는 쓰지 않았어요.

## 어디에 써먹을 수 있을까

### 에이전트가 만든 화면의 디자인 QA (해 봤어요)

에이전트가 만든 페이지 하나를 정적 검사와 두 폭의 렌더링 검사로 먼저 거르고 critique로 우선순위를 정한 다음 polish로 결함만 고치는 흐름을 한 번 돌려 봤어요. 렌더링 검사 34건이 1건으로 줄었고 리뷰는 탐지기가 못 보는 끊긴 링크와 폰 깨짐을 잡았어요. 여기서 더 나가 PR에 "이 화면은 quieter가 필요해요"처럼 명령 이름으로 리뷰를 남기면 어떨까요? 리뷰어와 에이전트가 같은 말을 쓰게 되는 효과도 기대할 수 있을 거예요. 이건 아직 아이디어예요.

### 팀 디자인 규칙을 DESIGN.md로 적고 CI에서 거르기 (DESIGN.md 검사는 해 봤고 CI는 아이디어)

허용 색과 글꼴, 모서리를 DESIGN.md 앞머리에 적었더니 탐지기가 바로 그 기준으로 77건을 잡아냈어요. 여기에 `--sarif` 출력을 GitHub 코드 스캐닝에 올리면 README 설명대로 PR에서 새로 생긴 지적만 실패로 볼 수 있어요. 예외는 `.impeccable/config.json`의 `ignoreValues`나 `impeccable-disable` 주석으로 남겨요. 낡은 예외는 `--report-unused-ignores`로 찾게 돼 있고요. SARIF 업로드는 이번에 해 보지 않았어요.

### 레거시 화면 현대화의 to-be 화면 검수 (아이디어)

관리 화면을 새 스택으로 옮길 때 to-be 화면을 URL로 검사하면 low-contrast, tiny-text, text-overflow, skipped-heading 같은 quality 규칙을 그대로 쓸 수 있어요. 이번처럼 `--viewport`를 바꿔 같은 화면을 여러 폭으로 검사하고 as-is/to-be 비교 결과 옆에 붙여 두면 "옮기면서 대비가 나빠졌다" 같은 회귀를 숫자로 볼 수 있을 거예요. 다만 관리 화면은 지침상 Operate 모드라서 랜딩 페이지와 판단 기준이 달라요. 관리 화면으로는 해 보지 않았어요.

### 에이전트 작업 중 자동 검사 (훅 출력은 확인했고 실제 세션은 아이디어)

훅을 켜 두면 에이전트가 파일을 고칠 때는 빠른 규칙이, 일을 마칠 때는 전체 규칙이 돌아 그 결과가 대화로 들어가요. 직접 넣어 본 입력에는 "고쳤는지, 예외로 뺐는지, 남겼는지 답하라"는 지시까지 붙어 나왔어요. 다만 실제 Claude Code 세션에서 에이전트가 이 지시를 얼마나 잘 따르는지는 확인하지 않았어요.

## 마치며

써 보니 Impeccable은 "AI가 만든 티"를 말로 지적하는 대신 규칙과 명령 이름으로 바꿔 주는 도구였어요. 탐지기는 빠르고 결과가 일정해서 그것만 떼어 CI나 PR 검사에 넣기 좋아요. 스킬 쪽은 지침이 길고 무겁긴 해도 에이전트가 "다듬어 달라"는 말을 재디자인으로 키우지 못하게 막는 규칙이 구체적이었고요. 에이전트가 만든 화면을 리뷰하느라 지친 FE 팀이라면 스킬을 깔기 전에 탐지기부터 개발 서버에 한 번 돌려 보세요. 훅과 live 모드는 기본값을 확인한 다음에 켜는 게 좋아요.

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
| 환경 | macOS 26.6.2 (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Python 3.14.7, uv 0.11.32, Playwright 1.63.0(uv, 캡처용), Chromium = Google Chrome for Testing 153.0.8010.12(Playwright 캐시, 탐지기 렌더링 검사용) |
| 분석한 버전 | 커밋 d0a9235 (2026-12-01) · npm `impeccable` 4.12.1 · 엔진 `@impeccable/cli-darwin-arm64` 0.1.33 |
| 설치·첫 실행까지 | 얕은 클론 후 체크아웃 6초 · 예제에 `npm install -D impeccable` 1.9초 · `install` 4.3초 · 첫 정적 검사 0.27초 · 렌더링 검사 5.0초 · critique A 서브에이전트 3분 29초 |
| 라이선스 · 스타 | Apache-2.0 · ★ 119,867 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/impeccable` (120MB, .git 16MB). 예제는 `~/Desktop/Dev/OSS/work/impeccable/sample`(node\_modules 21MB, `.claude` 2.3MB), 엔진 캐시는 `work/impeccable/home/.impeccable`(21MB) |
| 폴더 밖에 남은 것 | 캐시 밖에는 없어요. `~/.npm`에 npm 패키지 캐시, `~/.cache/uv`에 Playwright가 남았고, 원래 있던 `~/Library/Caches/ms-playwright`의 Chromium을 썼어요. `~/.impeccable`과 `~/.claude`에는 아무것도 쓰지 않았어요. |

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
