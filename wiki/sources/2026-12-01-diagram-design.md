---
name: 2026-12-01-diagram-design
description: "원문 글: diagram-design으로 구조도 그리기. 코딩 에이전트가 52가지 다이어그램을 인라인 SVG 단일 HTML로 직접 작성하게 하는 스킬이며 규칙 문서와 템플릿, 정적 기하 검사 스크립트를 함께 제공합니다."
metadata:
  type: "article"
  title: "diagram-design으로 구조도 그리기"
  date: "2026-12-01"
  repo: "cathrynlavery/diagram-design"
  tags: ["AI×FE", "에이전트 스킬", "다이어그램", "MCP"]
  reading_minutes: 17
  byline: "github.com/cathrynlavery/diagram-design 읽는 데 17분 커밋 c2ca51d, 플러그인 2.6.185"
  human_page: "../../site/2026-12-01-diagram-design.html"
---

# diagram-design으로 구조도 그리기

코딩 에이전트가 52가지 다이어그램을 인라인 SVG 단일 HTML로 직접 작성하게 하는 스킬이며 규칙 문서와 템플릿, 정적 기하 검사 스크립트를 함께 제공합니다.

## 요약

코딩 에이전트가 정량 규칙과 토큰 표를 읽고 직접 SVG 좌표를 계산해 52종의 다이어그램을 단일 HTML로 작성하게 하는 스킬입니다.

**판정: 설계 리뷰 및 발표용 대표 도식 제작에 조건부 권장** 오래 보관할 아키텍처 문서나 발표 자료에 브랜드 색상을 맞춘 도식을 만들 때 유용합니다. 다만 수시로 내용이 바뀌는 문서는 Mermaid가 훨씬 효율적이며 정적 검사 통과 후에도 PNG 렌더링 육안 검수가 필요합니다.

### diagram-design 도식 작성과 검증 4단계

1. **브랜드 토큰 설정**: 첫 작업 전 `style-guide.md`에 배경, 잉크, 강조색과 서체 스택을 채웁니다.
2. **타입 선택과 계획**: 52종 선택표에서 타입 문서 하나만 읽고 노드 수와 범위를 한 줄로 정합니다.
3. **4px 격자 SVG 작성**: `assets/template.html`에 최대 9노드, 12화살표 예산 안에서 좌표를 직접 적습니다.
4. **정적 검사 및 육안 확인**: `self_check.py`와 `verify_geometry.py` 통과 후 PNG로 렌더링해 잘림을 점검합니다.

### 기본 Mermaid 상자에서 벗어나 브랜드에 맞춘 정적 도식을 그립니다

설계 문서에 넣을 구조도를 에이전트에 Mermaid로 시키면 내용은 맞아도 매번 단조로운 기본 보라색 상자로 그려져 발표 자료나 정식 리뷰 문서에 바로 쓰기 어렵습니다.

`No Mermaid slop`을 내건 diagram-design이 실제로 겹침 없는 도식과 커스텀 브랜드 스킨을 만들어 주는지 프로젝트 범위로 설치해 검증했습니다.

*[그림] 저장소 내장 갤러리를 로컬 headless 브라우저로 연 화면입니다. 타입별 라이트, 다크, 편집용 예제를 담고 있습니다.*

### 렌더러 대신 정량 수치 규칙 문서와 파이썬 검사 스크립트 두 개로 통제합니다

설치본은 실행 엔진이 아니라 388줄 분량의 `SKILL.md`와 52종 다이어그램 타입별 가이드를 포함한 참조 문서 71개 묶음이며 에이전트가 직접 SVG 좌표를 적습니다.

자동 배치가 없는 대신 격자와 요소 상한이 숫자로 고정되어 있고 작성 직후 두 검사 스크립트와 PNG 렌더링 검수를 거치도록 강제합니다.

- 4 px: 모든 도형과 선 좌표를 정렬하는 기본 격자 단위
- 9 / 12 개: 한 장에 배치 가능한 노드 및 화살표 최대 상한
- 6~10 px: 화살표 선에서 라벨을 띄우는 필수 이격 거리

완성된 결과물은 CSS와 인라인 SVG가 합쳐진 단일 HTML 파일이며 외부 요청은 Google Fonts 호출 하나뿐입니다.

### 설치 스크립트 없는 문서 구성을 확인하고 프로젝트 내부에만 복사했습니다

저장소에 `package.json`이나 `Makefile`이 없고 파이썬 스크립트 10개도 외부 통신이나 홈 폴더 접근을 하지 않는 것을 전수 확인했습니다.

가짜 HOME과 텔레메트리 비활성 변수를 준 상태로 skills CLI 1.9.1을 실행해 프로젝트 로컬 폴더에만 설치했습니다.

1. **사전 코드 점검**: 설치 훅 부재와 파이썬 스크립트 10개의 네트워크 미호출을 확인했습니다.
2. **프로젝트 로컬 복사**: 327개 파일, 6.3MB가 `./.claude/skills/diagram-design`에 설치되었습니다.
3. **원본 일치 대조**: `diff -rq`로 클론 저장소의 `skills/diagram-design`과 일치를 검증했습니다.
4. **전역 경로 보존 확인**: 실제 `~/.agents`와 `~/.claude/skills` 수정 시각이 그대로임을 확인했습니다.

### 브랜드 CSS 변수를 매핑하자 명도 대비 검사기가 빨간 상자 위 글자색을 잡아냈습니다

첫 도식 작성 전 Fieldbook `tools/template.html`의 `:root` 변수를 읽어 프로젝트 내 `style-guide.md` 토큰 표에 반영했습니다.

`verify-contrast.py`를 실행하자 빨간 강조 배경 위 기본 검정 글자(`#111111`)가 3.95:1로 기준에 미달함을 짚어 주었고 흰색으로 고쳐 20개 항목을 모두 통과시켰습니다.

*[그림] 왼쪽은 기본 스킨, 오른쪽은 Fieldbook 스킨 적용 결과입니다. 동일 원본에서 색상과 고정폭 글꼴만 교체되었습니다.*

홈 폴더에 백업을 남기는 기본 온보딩 대신 프로젝트 내부 `style-guide.md`만 직접 수정하는 Manual override 경로를 사용했습니다.

### 9노드 예산으로 그린 Fieldbook 구조도는 상단 여백만 육안으로 다듬었습니다

Architecture 타입에서 노드 7개, 화살표 6개, 영역 2개로 Fieldbook 파이프라인을 설계하고 보조 정리 단계는 9노드 상한에 맞춰 생략했습니다.

초안이 두 정적 검사기를 바로 통과한 뒤 1배율 PNG 확인에서 상단 88px 여백과 테두리에 붙은 부제를 발견해 48px 위로 올려 마무리했습니다.

*[그림] Fieldbook 스킨으로 완성한 구조도입니다. 빨간 상자 두 개가 최종 산출물이고 화살표 라벨이 담당 스크립트입니다.*

색상 토큰이 최종 HTML에 hex로 인라인 치환되므로 브랜드 색상이 바뀌면 스크립트로 다시 생성해야 합니다.

### 시퀀스 도식은 기하 검사 0건을 통과했으나 라벨 마스크 가림이 발생했습니다

내장 `mcp_server.py`의 `check` 도구는 결함 사본에서 가려진 라벨과 픽셀 수를 11~27ms 만에 찾아냈으나 단순 y축 이동 제안은 화살표와의 거리를 벌려 수동 판단이 필요했습니다.

이 검증 루프를 그대로 옮긴 4생명선, 12메시지 시퀀스 역시 정적 검사는 0건이었지만 실제 PNG에서 반복 조건 문구 하단이 아래 라벨 배경 마스크에 가려져 8px 간격 보정을 거쳤습니다.

*[그림] 상단은 정적 검사 0건을 통과한 초안, 하단은 8px 간격 보정 후 화면입니다.*

*[그림] 보정을 마친 MCP 검증 루프 시퀀스 다이어그램 완성본입니다.*

- 11~27 ms: 내장 MCP `check` 단건 정적 검사 시간, 1회
- 1.6 초: 내장 MCP `render` PNG 미리보기 생성 시간, 1회

### 설치본의 75%를 차지하는 예제를 트리맵으로 확인하고 Mermaid와 비교했습니다

설치 파일 분포를 squarified 계산과 `verify-treemap.py`(면적 오차 8% 기준)로 그린 결과 전체 6MB 중 75%가 예제 HTML 238개였고 `SKILL.md` 본체는 34KB(0.6%)였습니다.

여기서도 8.5px 영문 기준 범례 상자에서 12px 한글 하단이 잘리는 문제를 PNG 확인으로 잡아 높이를 12px 늘렸습니다.

*[그림] 설치본 327개 파일, 5,945,872바이트의 비중을 면적으로 그린 트리맵입니다.*

*[그림] 동일 시퀀스를 mermaid 11.4.1 기본 테마로 렌더링한 대조 화면입니다.*

**Mermaid 시퀀스**

- 19줄, 617바이트 텍스트
- 자동 배치 및 기본 테마 고정
- 수시로 고치는 Git 문서에 유리

**diagram-design 시퀀스**

- 인라인 SVG HTML 193줄, 15,329바이트
- 선 종류 구분과 단일 강조색 위계 적용
- 항목 수정 시 좌표 재계산 필요

`scripts/mermaid_extract.py`로 기존 Mermaid 파일에서 생명선과 메시지 구조만 표로 뽑아 다시 그리는 전환 경로도 제공됩니다.

### 일상 수정용 도식은 Mermaid에 두고 발표 및 리뷰용 도식에 선별 투입합니다

정량 예산과 대비 검사, 한글 최소 크기(12px) 및 1em 폭 규칙이 잘 갖춰져 있어 여러 타입을 한 문서에 섞어도 시각 언어가 통일됩니다.

반면 마지막 브라우저 렌더링 확인이 필수이고 보조 검사기 일부는 저장소 클론에만 들어 있으므로 자주 바뀌는 문서와 오래 남길 대표 도식을 구분해 쓰는 편이 합리적입니다.

### 검증 결과

**된 것**

- 구조도와 시퀀스 초안이 첫 실행에서 정적 기하 검사기 2종을 통과함
- 토큰 표 수치 교체만으로 동일 원본에서 두 가지 브랜드 스킨을 생성함
- 검사기가 11~27ms 안에 겹친 줄 번호와 라벨명, 픽셀 수를 정확히 반환함

**안 된 것과 아쉬운 점**

- 정적 검사 0건인 도식에서도 반복 조건 문구 가림과 한글 범례 잘림이 발생함
- 기하 검사기의 단순 y축 이동 제안이 화살표와 라벨 간격을 벌리는 경우가 있음
- 명도 대비, 트리맵 면적, CI 일괄 검사기는 전체 저장소를 클론해야 사용 가능함

### 적합한 상황

**적합한 경우**

- 설계 문서와 아키텍처 리뷰에 실을 브랜드 맞춤 구조도, 직접 확인
- 신규 합류자 온보딩 문서의 폴더 및 스크립트 흐름 안내도, 아이디어

**맞지 않는 경우**

- 스프린트마다 수시로 노드를 고치고 PR diff를 봐야 하는 Git 문서
- 색상이 hex로 인라인 고정되어 브랜드 변경이 잦은 화면

### 활용 시나리오

- **설계 문서와 아키텍처 리뷰에 브랜드 맞춤 구조도를 넣을 때** [직접 확인]: 팀 색상 토큰으로 구조도를 작성하고 `check-diagrams.py`로 겹침 없음을 확인했으며 GitHub Action 연결은 아이디어 단계입니다.
- **신규 합류자용 온보딩 자료의 코드 흐름 첫 장을 만들 때** [아이디어]: 폴더 영역과 담당 스크립트 화살표를 묶어 읽기 순서를 안내하며 한글 크기 규칙이 있어 국문 자료에 바로 맞습니다.
- **레거시 이관 전후 아키텍처 차이를 한 문서에서 대조할 때** [아이디어]: 내장된 IT current-state와 Architecture delta 타입을 활용하는 구상이며 이번 검증에서는 해당 두 타입은 작성하지 않았습니다.
- **에이전트의 도식 작성 루프에 기하 검증 MCP를 붙일 때** [일부 확인]: `mcp_server.py`의 `check`와 `render` 호출을 검증했으며 실제 에이전트 전역 설정 등록은 생략했습니다.

### 설치 전 확인 사항

- [중간] 스킬 내 파이썬 스크립트는 에이전트 권한 그대로 실행되므로 텔레메트리 차단 변수를 지정해 프로젝트 로컬 범위로 설치했습니다.
- [낮음] 결과 HTML과 SVG를 열 때마다 `fonts.googleapis.com`으로 폰트를 요청하므로 폐쇄망 문서는 `Font source`를 `system`으로 바꿔야 합니다.
- [낮음] 기본 온보딩은 `~/.diagram-design/profiles/`에 프로필을 저장하며 URL 온보딩 시 대상 사이트에 실제 접속합니다.

### 시작 명령

단일 프로젝트 폴더에 먼저 설치해 상위 구조도 한 장부터 작성하고 PNG로 확인합니다.

```
# 프로젝트 로컬 범위 설치 (.claude/skills 경로에 복사)
npx skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code
# 프롬프트 예시: 이 프로젝트의 아키텍처 다이어그램을 그려 줘
# 작성 후 정적 검사와 기하 검증
python3 .claude/skills/diagram-design/scripts/self_check.py my-diagram.html
python3 .claude/skills/diagram-design/scripts/verify_geometry.py my-diagram.html
```

## 세 줄 요약

- 타입별 레퍼런스 문서와 `style-guide.md` 디자인 토큰 표를 읽고 에이전트가 직접 SVG 좌표를 계산한 뒤 내장 파이썬 검사기로 요소 겹침과 간격을 검증하는 스킬입니다.
- 프로젝트 범위로 설치해 Fieldbook 구조도, MCP 호출 시퀀스, 설치 파일 트리맵 세 장을 제작했습니다. 기하 검사기가 겹침 좌표를 px 단위로 짚어 주었고 명도 대비 검사기가 브랜드 빨간색 배경 위의 글자색 변경 필요 지점을 잡아냈으나, 두 검사기를 통과한 뒤에도 텍스트 잘림 보정을 위해 렌더링 이미지 육안 확인이 필요했습니다.
- 설계 문서, 아키텍처 리뷰, 온보딩 자료에 브랜드 톤을 맞춘 깔끔한 도식이 필요한 FE 팀에 적합하며, Git에서 수시로 텍스트를 고치는 도식은 Mermaid가 훨씬 간편합니다.

글이나 화면 현대화 설계서를 작성할 때 시스템 구조나 as-is 대 to-be 차이를 한 장의 도식으로 정리할 일이 잦습니다. 에이전트에 Mermaid 코드 생성을 맡기면 내용은 맞아도 매번 비슷한 연보라색 기본 상자가 나와 발표 자료나 정식 문서에 바로 싣기 아쉬웠습니다.

Cathryn Lavery(LittleMight)가 공개한 diagram-design은 README 첫 줄에 No Mermaid slop을 내건 에이전트 스킬로 2026-12-01 기준 GitHub 스타 76,615개를 기록했습니다. 지침을 따랐을 때 실제로 겹침 없는 도식이 나오는지, 그리고 자체 브랜드 색상을 어떻게 입히는지 절차를 그대로 따라가며 검증했습니다.

## 4px 격자와 정량 예산, 파이썬 기하 검사기 2종으로 통제하는 규칙 묶음

설치본은 실행 바이너리가 아니라 문서와 검증 스크립트 모음입니다. 388줄 분량의 `SKILL.md` 아래에 참조 문서 71개(아키텍처, 시퀀스, 상태 머신, 트리맵, 간트, 와들리 맵 등 52개 타입별 가이드 포함)가 들어 있으며, 에이전트는 선택표에서 고른 타입 문서 하나만 읽고 `assets/template.html`을 복사해 노드 위치와 화살표 좌표를 직접 작성합니다.

자동 레이아웃 엔진이 없는 대신 수치 규칙이 엄격합니다. 모든 좌표를 4px 격자에 맞추고 한 장당 노드 최대 9개, 화살표 최대 12개, 강조색 1~2곳 제한, 화살표 라벨 이격 6~10px, 대각선 금지 규칙을 적용합니다. 작성 후에는 접근성과 글자 넘침을 보는 `scripts/self_check.py`와 상자 겹침 및 라벨 가림을 계산하는 `scripts/verify_geometry.py`를 통과시키고 마지막에 PNG로 렌더링해 육안 확인합니다. 산출물은 Google Fonts 호출 하나만 있는 단일 HTML 파일입니다.

*[그림] 저장소 내장 갤러리 assets/index.html을 로컬 headless 브라우저로 연 화면입니다. 각 다이어그램 타입별로 라이트, 다크, 편집용 예제를 제공합니다.*

## 프로젝트 격리 설치와 다이어그램 세 장 제작 검증

Apple M5 Pro(macOS 26.6) 환경에서 빈 예제 폴더 `work/diagram-design/fieldbook-diagrams` 내부에만 설치해 `~/.claude`와 `~/.agents` 오염을 막았습니다. API 키 없이 Fieldbook 전체 구조도, MCP 서버 호출 시퀀스, 스킬 파일 용량 트리맵 세 장을 차례로 작성했습니다.

### 설치 스크립트 부재 확인과 327개 파일 로컬 복사

저장소에 `package.json`과 Makefile이 없어 자동 실행 스크립트가 없고, 내장 파이썬 스크립트 10개도 PNG 및 PDF 추출용 Playwright 외에는 표준 라이브러리만 사용하며 외부 네트워크 전송이나 홈 폴더 접근 코드가 없음을 확인했습니다. 가짜 HOME과 `DISABLE_TELEMETRY`, `DO_NOT_TRACK` 환경 변수를 지정해 skills CLI로 설치했습니다.

```
cd work/diagram-design/fieldbook-diagrams
env -i HOME=../.home PATH=... DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills add cathrynlavery/diagram-design \
  --skill diagram-design --agent claude-code --yes
```

*실행 결과*

```
◇  Source: https://github.com/cathrynlavery/diagram-design.git
◇  Found 1 skill
●  Selected 1 skill: diagram-design
◇  Installation Summary ────────────╮
│  ./.agents/skills/diagram-design  │
│    copy → Claude Code             │
…
│  ✓ diagram-design (copied)            │
│    → ./.claude/skills/diagram-design  │
└  Done!  Review skills before use; they run with full agent permissions.
```

skills CLI 1.9.1로 327개 파일(6.3MB)이 `./.claude/skills/diagram-design`에 복사되었고 `diff -rq` 대조 결과 원본 `skills/diagram-design`과 완전히 일치했으며 커밋 SHA가 `skills-lock.json`에 기록되었습니다. 출력 요약의 `./.agents/skills/...`와 달리 실제 생성 폴더는 `.claude/skills` 하나뿐이었고 `~/.agents`와 `~/.claude/skills`의 수정 시각도 변하지 않았습니다.

### 브랜드 토큰 매핑과 명도 대비 검사기가 잡아낸 강조색 글자 대비

`SKILL.md` 0번 절은 첫 작업 전 `style-guide.md`가 기본 스킨(연기색 배경, 검정 잉크, 주황 강조색)이면 웹사이트 URL, 설치된 스킬, 로컬 폴더, 토큰 입력, 기본값 유지, 저장 프로필 여섯 가지 선택지 중 하나를 확인하도록 지시합니다. 로컬 폴더 방식을 택해 Fieldbook의 `tools/template.html` 내 `:root` CSS 변수를 각 토큰 역할에 매핑했습니다.

| 토큰 역할 | Fieldbook 원본 값 | 적용한 값 | 조정 사유 |
| --- | --- | --- | --- |
| `paper` | `--bg #fff` | `#fafaf7` | 스킬 규칙상 순백색 배경은 따뜻한 미색으로 치환하거나 별도 확인 필요 |
| `ink`, `muted` | `#1d1d1f`, `#4a4a4f` | 원본 유지 | 명도 대비 16.09:1 및 8.43:1 충족 |
| `soft` | `--mute #8a8a90` | `#6b6b71` | 원본 대비 3.28:1로 텍스트 기준 4.5:1에 미달해 5.06:1로 보정 |
| `accent` | `#d6002a` | 원본 유지 | 5.16:1 |
| `link` | 원본 링크 색상도 동일 빨간색 사용 | 기본값 `#2e5aa8` 유지 | 강조색 단일화 규칙에 따라 보조 링크용 파란색 별도 유지 |
| 본문 서체 | Pretendard (jsDelivr) | Geist + Noto Sans KR | 외부 폰트는 `fonts.googleapis.com/css2`만 허용되어 시스템 폴백으로 렌더링 |
| 코드 서체 | `"SF Mono", Menlo, …` | 원본 유지 | 시스템 고정폭 글꼴 스택이라 맥 환경에서 원본과 일치 |

토큰 반영 후 저장소의 `scripts/verify-contrast.py --style-guide`를 실행하자 진한 강조색 배경 위의 글자색인 `ink-strong` 한 곳이 탈락했습니다. 기본 검정(`#111111`)이 주황 위에서는 통과하지만 Fieldbook 빨간색 위에서는 3.95:1에 그쳤기 때문이며, 흰색으로 수정하자 20개 대비 항목을 전부 통과했습니다.

```
python3 scripts/verify-contrast.py --style-guide .../references/style-guide.md
```

*실행 결과*

```
ok   light ink         text       16.09:1 (min 4.5:1)
FAIL light ink-strong  text        3.95:1 (min 4.5:1)
…
ok   light soft        text        5.06:1 (min 4.5:1)
ok   light accent      text        5.16:1 (min 4.5:1)
…
FAIL: light: `ink-strong` as text is 3.95:1, below 4.5:1
# after ink-strong #111111 -> #ffffff (light)
OK verify-contrast: 20 role checks clear their thresholds in both skins
```

온보딩 문서가 안내하는 `~/.diagram-design/profiles/default.md` 백업과 프로필 저장은 홈 폴더 쓰기가 발생하므로 생략하고, README의 Manual override 방식대로 프로젝트 로컬 설치본의 `style-guide.md`만 직접 수정했습니다.

### 9노드 예산에 맞춘 Fieldbook 구조도와 치환 스크립트 기반 스킨 전환

사전 한 줄 계획 규칙에 맞춰 Architecture 타입, 본문 폭 960, 노드 7개, 화살표 6개, 폴더 영역 2개로 범위를 잡았습니다. `tools/`를 별도 상자로 두는 대신 화살표 라벨에 담당 스크립트명을 적었고 9노드 상한을 지키기 위해 `_index.md`, `cautions.md`, `_inbox` 등 보조 단계는 제외했습니다.

템플릿 원문에 `{ink}`, `{accent @ 0.50}` 같은 역할 토큰으로 색상을 적어 두고 43줄 치환 스크립트로 `style-guide.md` 값을 주입해 동일 원본에서 기본 스킨과 Fieldbook 스킨 HTML 두 벌을 모두 생성했습니다. 최종 HTML에는 hex 값이 인라인 기록되므로 브랜드 변경 시에는 재치환이 필요합니다.

```
python3 scripts/self_check.py fieldbook-architecture.html
python3 scripts/verify_geometry.py fieldbook-architecture.html
python3 scripts/export_png.py fieldbook-architecture.html preview/arch-r1.png 1
```

*실행 결과*

```
OK ../../../../diagrams/fieldbook-architecture.html
Summary: 1 file(s) checked, 0 finding(s).
```

첫 초안이 두 검사기를 즉시 통과했으나 PNG 육안 검수에서 상단 88px 빈 여백과 하단 테두리에 바짝 붙은 `llms.txt · llms-full.txt` 부제를 발견해 전체 요소를 48px 위로 올리고 부제를 `llms(-full).txt`로 줄여 재검증했습니다.

*[그림] Fieldbook 브랜드 스킨을 적용한 구조도 완성본입니다. 빨간 강조 상자 두 개가 최종 사람용 및 LLM용 산출물이고 화살표 라벨이 담당 tools/ 스크립트를 나타냅니다.*

동일 원본에서 뽑은 기본 스킨과 Fieldbook 스킨을 나란히 대조하면 좌표 배치는 완전히 같고 배경 미색, 강조색, Geist Mono에서 SF Mono로 바뀐 고정폭 글꼴, 푸른 회색 `#4f5d75`에서 중립 회색 `#4a4a4f`로 바뀐 보조 화살표만 정확히 교체됩니다.

*[그림] 왼쪽은 기본 스킨, 오른쪽은 Fieldbook 스킨 렌더링 비교입니다. 동일 원본에서 생성한 두 HTML의 같은 영역을 캡처했습니다.*

### 11~27ms에 응답하는 내장 MCP 검사 서버와 자동 수정 제안의 한계

내장된 `scripts/mcp_server.py`는 도식 생성 기능 없이 작성된 HTML 검증용 `check`, 미리보기용 `render`, 파일 추출용 `export` 세 도구만 노출합니다. 파이썬 클라이언트로 stdio에 붙어 라벨을 밀고 `aria-labelledby`에서 desc를 뺀 결함 사본과 정상 본을 연속 검사했습니다.

```
uv run --with playwright==1.63.0 python -I bin/mcp_probe.py \
  .claude/skills/diagram-design/scripts/mcp_server.py \
  preview/broken-architecture.html diagrams/fieldbook-architecture.html preview/mcp-render.png
```

*실행 결과*

```
-> initialize  [17 ms]
{
 "protocolVersion": "2025-06-18",
 …
 "serverInfo": {
  "name": "diagram-design",
  "version": "1.0.0"
 },
 "instructions": "diagram-design checks and exports diagrams you write as HTML/SVG with the diagram-design skill. After writing or editing a diagram file, call check with its path and fix every finding as the message says, then call check again until it reports 0 problems. Call render to look at the result. Call export only when the user asks for an SVG, PNG or PDF."
}
-> tools/list  [0 ms]
   tool check: annotations={'readOnlyHint': True, 'openWorldHint': False}
   tool render: annotations={'readOnlyHint': True, 'openWorldHint': True}
   tool export: annotations={'readOnlyHint': False, 'destructiveHint': True, 'openWorldHint': True}
-> tools/call  [27 ms]
   check(broken) isError=False
   2 problem(s) in broken-architecture.html
   - svg 1 aria-labelledby must name title then desc
   - broken-architecture.html:98: the label 'EMBED.PY' is covered by the box at 528,72 (144x64), drawn later at line 126, by 24x12px - move the label and its mask up 28px (mask to 500,56), keeping it on its own arrow
-> tools/call  [11 ms]
   check(fixed) isError=False
   0 problem(s) in fieldbook-architecture.html
-> tools/call  [1581 ms]
   render isError=False parts=['text', 'image']
   Preview of fieldbook-architecture.html at scale 1. Not an export.
   image/png 36727 bytes -> mcp-render.png
-> tools/call  [0 ms]
   export(/etc/hosts) isError=True: /etc/hosts is not an .html file; pass the diagram HTML the skill wrote
```

`check`는 11~27ms 만에 줄 번호, 라벨명, 상자 침범 픽셀 수까지 정확히 반환해 반복 호출에 부담이 없었습니다. 다만 라벨을 28px 위로 올리라는 자동 제안을 그대로 따르면 화살표에서 36px 떨어진 허공에 뜨게 되어 실제 수정은 원래 위치 복원이 맞았습니다. `render`는 1.6초 만에 base64 PNG를 반환했고 비HTML 경로는 차단했습니다.

### 기하 검사 0건 통과 후 육안으로 잡아낸 시퀀스 반복 조건 라벨 가림

두 번째 도식은 시퀀스 상한(생명선 5개, 메시지 12개)에 맞춰 에이전트, MCP 서버, 검사 스크립트, 헤드리스 브라우저 4개 생명선과 메시지 12개로 검증 루프를 그렸습니다. check 0건 도달 반복 구간은 LOOP 프레임으로 묶고 요청은 파란 실선, 응답은 회색 점선, 최종 PNG 응답 한 곳에만 강조색을 썼습니다.

초안이 두 정적 검사기를 0건으로 통과했으나 실제 PNG를 열자 반복 조건 문구 `[until check reports 0 problems]` 하단이 직후 메시지 라벨의 배경 마스크 사각형에 가려져 있었습니다. `verify_geometry.py`가 라벨 마스크와 도형 상자 겹침만 계산하고 텍스트와 타 마스크 간 겹침은 보지 않기 때문이며, 내부 메시지들을 8px씩 내려 해결했습니다.

*[그림] 상단은 정적 검사 0건을 통과한 첫 렌더링, 하단은 y 좌표를 8px 내린 수정본 비교입니다.*

*[그림] 보정을 마친 시퀀스 다이어그램 전체 화면입니다.*

### 넓이 오차 8% 검증기를 통과한 설치 용량 트리맵과 한글 범례 높이 보정

세 번째로 설치본 용량 분포를 보여 주는 트리맵을 작성했습니다. 넓이 비례 좌표는 수계산이 어려워 squarified 알고리즘 스크립트로 산출한 뒤 4px 격자와 4px 간격을 맞췄고 저장소의 `verify-treemap.py`로 칸별 면적 상대 오차 8% 이내 기준을 검증했습니다.

```
python3 -I bin/treemap_layout.py
python3 repos/diagram-design/scripts/verify-treemap.py diagrams/skill-anatomy-treemap.html
```

*실행 결과*

```
examples     4447208 B  74.79%  rect x=40 y=40 w=682 h=380  rel err +0.9%
type-refs     513179 B   8.63%  rect x=726 y=40 w=230 h=130  rel err +0.8%
…
templates      57852 B   0.97%  rect x=866 y=362 w=52 h=58  rel err -9.8%
…
templates      57852 B   0.97%  rect x=862 y=362 w=56 h=58  rel err -2.8%
…
skill-anatomy-treemap.html:96: label '공통 규칙 19개' overflows its 102x184 cell by 2.8 right — drop the label or merge the cell into a named Other
…
OK treemap: 1 file(s), area matches labels and every label/marker fits its cell
```

격자 반올림 과정에서 소형 템플릿 칸이 -9.8% 오차로 탈락해 인접 칸에서 4px를 옮겨 -2.8%로 맞췄고 2.8px 라벨 넘침은 줄바꿈으로 해소했습니다. 이어서 PNG를 확인하자 8.5px 영문 기준으로 잡힌 하단 범례 상자에서 12px 한글 하단이 잘려 있어(한글 최소 12px 규칙 적용) 높이를 12px 늘려 마무리했습니다.

*[그림] 설치본 327개 파일(5,945,872바이트)의 구성을 면적으로 나타낸 트리맵입니다. 빨간 강조 영역은 타입별 레퍼런스 문서 묶음입니다.*

집계 결과 전체 용량의 75%는 예제 HTML 238개가 차지했고 상시 진입 문서인 `SKILL.md`는 34KB(0.6%)에 불과했습니다. 파일 200개 초과 업로드를 거절하는 Claude Desktop 환경을 위해 예제를 줄인 경량 ZIP 빌드 스크립트도 별도 제공됩니다.

### 19줄 Mermaid 코드 대 193줄 인라인 SVG의 유지보수성 비교

동일한 12메시지 시퀀스를 mermaid 11.4.1 CDN 렌더링으로 작성하면 단 19줄, 617바이트로 자동 배치되지만 기본 연보라 테마와 상하단 중복 참여자 상자가 고정되고 핵심 강조가 드러나지 않습니다. 반면 diagram-design 산출물은 193줄, 15,329바이트라 시각 위계는 명확하지만 항목 추가 시 좌표를 다시 계산해야 하고 PR 텍스트 diff 검토도 어렵습니다. README 역시 스프린트마다 바뀌는 Git 문서는 Mermaid가 적합하다고 안내합니다.

*[그림] 동일 시퀀스를 mermaid 11.4.1 기본 테마로 렌더링한 비교 화면입니다.*

기존 도식을 옮겨 오는 변환 보조 도구도 있습니다. 위 Mermaid 원본에 `scripts/mermaid_extract.py`를 실행하자 생명선 4개, 메시지 12개, loop 구간과 예산 충족 여부를 표로 추출해 주었으며 기존 좌표는 버리고 구조만 가져옵니다.

*실행 결과*

```
1 diagram(s): [0] sequenceDiagram (4n/12e)
…
- source layout: none (Mermaid is layout-free); direction: LR
…
- edges: 12 (12 labeled, 0 dangling), cycle: True
…
- type candidates: sequence
- budget: nodes ok (max 9), edges ok (max 12)
- fragments: loop(until check reports 0 problems)
```

### 로컬 CI 일괄 검사 스크립트와 Google Fonts 참조 SVG 추출

저장소의 GitHub Action이 호출하는 `scripts/check-diagrams.py`를 로컬 실행한 결과 완성본 4개는 통과하고 결함 사본은 MCP `check`와 동일하게 종료 코드 1로 차단되었습니다. 표준 라이브러리만으로 동작하는 `scripts/export_svg.py`는 13,955바이트 단독 SVG를 추출하며 내부 스타일에 Google Fonts `@import`가 포함됩니다.

*실행 결과*

```
OK diagrams/fieldbook-architecture-default.html
OK diagrams/fieldbook-architecture.html
OK diagrams/mcp-sequence.html
OK diagrams/skill-anatomy-treemap.html
Summary: 4 file(s) checked, 0 with problems, 0 pattern(s) matched nothing.
```

## 검증 결과로 본 장단점

### 확인한 강점

- **모호한 조언 대신 정량 규칙을 제시합니다.** 최대 9노드, 강조 2곳, 라벨 간격 6~10px 등 수치 기준이 명확해 에이전트 생성과 사람 리뷰 모두 일관된 잣대를 씁니다.
- **기하 검사기가 11~27ms 안에 겹침 위치와 픽셀을 짚어 줍니다.** 줄 번호와 침범 크기가 바로 출력되어 빠른 수정 반복이 가능합니다.
- **단일 토큰 표로 브랜드 스킨과 명도 대비를 함께 관리합니다.** 빨간 강조색 위 검정 글자의 대비 미달(3.95:1)까지 전용 스크립트가 사전에 잡아냈습니다.
- **한국어 타이포그래피 규칙이 별도로 정의되어 있습니다.** Noto Sans KR 및 Noto Serif KR 폴백, 한글 1em 폭 계산, 12px 미만 축소 금지 규칙을 명시합니다.
- **서로 다른 다이어그램 타입 간 시각 톤이 통일됩니다.** 구조도, 시퀀스, 트리맵을 한 보고서에 나란히 실어도 배색과 위계가 어긋나지 않습니다.

### 아쉬운 점과 한계

- **정적 검사 통과 후에도 브라우저 렌더링 육안 확인이 필수입니다.** 시퀀스 가드 문구 가림과 트리맵 한글 범례 잘림은 PNG 확인 단계에서 잡혔으며 이를 위해 Playwright 등이 필요합니다.
- **스킬 설치본에 일부 보조 검사기가 빠져 있습니다.** 로컬 설치본에는 `self_check.py`와 `verify_geometry.py`만 복사되므로 대비, 트리맵, CI 일괄 검사기는 전체 저장소를 클론해야 쓸 수 있습니다.
- **파일이 길고 수동 좌표 수정 비용이 큽니다.** 19줄 Mermaid가 193줄 HTML이 되며 동일 프롬프트라도 매번 배치가 달라질 수 있습니다.
- **색상이 생성 시점에 hex 값으로 고정됩니다.** CSS 변수가 아닌 인라인 값이라 브랜드 변경 시 재생성이 필요하고 Google Fonts에 없는 Pretendard 서체는 직접 불러오지 못합니다(순백 배경도 `#fafaf7` 치환 권장).
- **기본 온보딩 절차가 홈 폴더에 프로필을 기록합니다.** `~/.diagram-design/profiles/` 경로와 프로젝트 마커 `.diagram-design`을 기본 사용하므로 격리가 필요하면 프로젝트 내 `style-guide.md`를 직접 수정해야 합니다.
- **세부 실행 흔적과 제안 오차가 있습니다.** MCP 실행 후 설치 폴더 내 `scripts/__pycache__`(148KB)가 생성되었고 기하 검사기의 단순 이동 제안이 화살표와의 거리를 벌리는 경우가 있었습니다.

> **주의: 설치 전 주의할 점: 열람 시 Google Fonts 호출과 URL 온보딩 접속**
>
> 생성된 HTML과 추출 SVG는 열람할 때마다 `fonts.googleapis.com`에 접속해 열람자 IP와 브라우저 정보가 Google로 전달됩니다(도식 본문은 미전송). 폐쇄망이나 사내 문서에서는 스타일 가이드의 `Font source`를 `system`으로 바꾸고 `self_check.py --offline`으로 검증해야 합니다. 웹사이트 URL 기반 브랜드 온보딩은 대상 주소에 실제 접속하며, 스킬 스크립트는 에이전트 권한 그대로 실행됩니다.

## 실무 활용 시나리오

### 아키텍처 리뷰와 기술 설계서용 브랜드 맞춤 대표 구조도

직접 검증한 경로입니다. 9노드 예산에 맞춰 상위 개요와 하위 상세를 분리해 브랜드 색상으로 작성하고 저장소 커밋 시 `check-diagrams.py`로 겹침 회귀를 막는 구성입니다(GitHub Action 자동화 연결은 아이디어 단계).

### 신규 합류자 온보딩 문서의 디렉터리 및 스크립트 실행 흐름도

아이디어 단계의 활용법입니다. 폴더 경계 상자와 화살표 위 스크립트 이름을 결합해 코드 읽기 순서를 한 장으로 안내하며 한국어 폭과 최소 크기 규칙 덕분에 국문 온보딩 문서에 바로 적용할 수 있습니다.

### 레거시 현대화 전후 시스템 비교용 Architecture delta 도식

아이디어 단계의 활용법입니다. 52개 내장 타입 중 현행 지형용 IT current-state와 전후 변경 목록을 나란히 배치하는 Architecture delta 가이드를 활용하는 방식이며 이번 검증에서는 두 타입을 직접 작성하지 않았습니다.

### 에이전트의 SVG 작성 루프에 내장 기하 검사 MCP 연결

일부 검증한 경로입니다. `mcp_server.py`의 `check`와 `render`를 stdio로 검증했으며 에이전트에 연결해 좌표 겹침을 스스로 보정하게 할 수 있습니다. 아래 공식 등록 명령은 로컬 설정 보호를 위해 직접 실행하지 않고 문서 원문만 옮겼습니다.

```
# README의 Claude Code 등록 명령 (실행하지 않음)
claude mcp add diagram-design -- python3 ~/diagram-design/skills/diagram-design/scripts/mcp_server.py
```

## 도입 판단과 제약

diagram-design은 정량 레이아웃 예산과 토큰 표, 빠른 기하 검사기를 묶어 에이전트가 정돈된 인라인 SVG 도식을 그리게 만드는 스킬입니다. 마지막 PNG 육안 검수는 여전히 필요하고 수정 비용도 크므로, 수시로 고치는 일상 문서는 Mermaid로 유지하고 대외 공유나 설계 리뷰에 오래 남길 대표 도식만 이 스킬로 제작하는 역할 분담을 권합니다.

```
# 프로젝트 범위 설치 (에이전트 설정 폴더 대신 프로젝트의 .claude/skills에 복사)
npx skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code
# 에이전트에게: "이 프로젝트의 아키텍처 다이어그램을 그려 줘"
# 다 그린 뒤 검사와 미리보기
python3 .claude/skills/diagram-design/scripts/self_check.py my-diagram.html
python3 .claude/skills/diagram-design/scripts/verify_geometry.py my-diagram.html
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6 (Darwin 25.6), Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1(npx), 검사 실행용 Python 3.14.7, 렌더링 및 캡처용 uv 0.11.32(Python 3.13.14, Playwright 1.63.0), 비교용 mermaid 11.4.1 CDN |
| 분석한 버전 | 커밋 c2ca51d (2026-12-01), 플러그인 매니페스트 2.6.185, SKILL.md metadata version 2.6 |
| 설치와 첫 실행 | skills CLI 단일 명령으로 즉시 복사 완료, MCP check 11~27ms, PNG 추출(export\_png.py) 1.8초, MCP render 1.58초 |
| 라이선스와 GitHub 스타 | MIT, 스타 76,615개 (2026-12-01 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/diagram-design` 58MB(.git 24MB 포함), 로컬 설치본 `~/Desktop/Dev/OSS/work/diagram-design/fieldbook-diagrams/.claude/skills/diagram-design` 파일 327개, 6.3MB 및 실행 후 `__pycache__` 148KB |
| 폴더 밖에 남은 것 | 기존 `~/.cache/uv`의 Playwright 1.63.0과 브라우저 캐시 외 없음. npx 캐시는 가짜 HOME(`work/diagram-design/.home`, 15MB)에 격리되었고 실제 `~/.claude`, `~/.agents`, `~/.diagram-design` 수정 시각 불변 확인 |

```
# 0. 클론과 점검
cd ~/Desktop/Dev/OSS
git clone --depth 1 https://github.com/cathrynlavery/diagram-design.git repos/diagram-design   # c2ca51d
gh api repos/cathrynlavery/diagram-design          # ★ 76,615 · MIT
grep -nE 'urllib.request|urlopen|requests.|socket|subprocess|expanduser' skills/diagram-design/scripts/*.py

# 1. 프로젝트 범위 설치 (가짜 HOME, 텔레메트리 끔)
cd work/diagram-design/fieldbook-diagrams
../bin/iso.sh npx -y skills add cathrynlavery/diagram-design --list
../bin/iso.sh npx -y skills add cathrynlavery/diagram-design --skill diagram-design --agent claude-code --yes
diff -rq ../../../repos/diagram-design/skills/diagram-design .claude/skills/diagram-design   # 같음

# 2. 브랜드 (onboarding § Folder, tools/template.html의 :root)
#    .claude/skills/diagram-design/references/style-guide.md 의 Semantic roles·Typography 표 수정
python3 repos/diagram-design/scripts/verify-contrast.py --style-guide .../style-guide.md   # ink-strong FAIL → #ffffff → OK

# 3. 그림 세 장 (원본은 역할 자리표시자, bin/resolve.py로 스킨별 HTML 생성)
python3 -I bin/resolve.py diagrams/src/<name>.src.html <style-guide.md> diagrams/<name>.html
python3 scripts/self_check.py <file>; python3 scripts/verify_geometry.py <file>
uv run --with playwright==1.63.0 python -I scripts/export_png.py <file> preview/<name>.png 1
python3 repos/diagram-design/scripts/verify-treemap.py diagrams/skill-anatomy-treemap.html
python3 repos/diagram-design/scripts/verify-skin-polarity.py diagrams/skill-anatomy-treemap.html
python3 -I bin/treemap_layout.py                   # squarified 배치와 상대 오차

# 4. MCP 서버, Mermaid, CI, SVG
uv run --with playwright==1.63.0 python -I bin/mcp_probe.py <mcp_server.py> <broken> <fixed> <png>
python3 scripts/mermaid_extract.py mermaid/mcp-sequence.mmd
python3 repos/diagram-design/scripts/check-diagrams.py 'diagrams/*.html'
python3 scripts/export_svg.py diagrams/fieldbook-architecture.html preview/fieldbook-architecture.svg

# 5. 캡처와 정리
uv run --with playwright==1.63.0 python -I tools/capture.py html <file> shots/<n>.png --width 1100 --height 300 --full --wait 1500
lsof -nP -iTCP:5560-5569 -sTCP:LISTEN               # 없음 (서버를 띄우지 않았음)
```
