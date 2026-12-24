---
name: 2026-12-01-open-design
description: "원문 글: Open Design, 코드로 읽어 보기. Open Design(nexu-io/open-design)은 브리프를 받으면 로컬 PC에 설치된 코딩 에이전트를 구동해 HTML 프로토타입, 덱, 이미지를 생성하는 오픈소스 데스크톱 앱입니다. 앱을 직접 실행하지 않고 공식 문서와 소스 코드만 읽어 구조를 정리했습니다."
metadata:
  type: "article"
  title: "Open Design, 코드로 읽어 보기"
  date: "2026-12-01"
  repo: "nexu-io/open-design"
  tags: ["AI×FE", "디자인 시스템", "MCP", "Claude Code", "문서 정리"]
  reading_minutes: 27
  byline: "github.com/nexu-io/open-design 읽는 데 27분 커밋 829d4c6, package.json 0.27.3, 릴리스 v0.27.2"
  human_page: "../../site/2026-12-01-open-design.html"
---

# Open Design, 코드로 읽어 보기

Open Design(nexu-io/open-design)은 브리프를 받으면 로컬 PC에 설치된 코딩 에이전트를 구동해 HTML 프로토타입, 덱, 이미지를 생성하는 오픈소스 데스크톱 앱입니다. 앱을 직접 실행하지 않고 공식 문서와 소스 코드만 읽어 구조를 정리했습니다.

## 요약

브리프를 입력하면 호스트 PATH의 Claude Code나 Codex 등 코딩 에이전트를 호출해 HTML 프로토타입, 덱, 이미지를 생성하는 오픈소스 데스크톱 앱입니다. 직접 실행하지 않고 공식 문서와 소스 코드만 분석해 내부 설계를 정리했습니다.

**판정: 에이전트 디자인 규격 설계 레퍼런스로 권장** 코딩 에이전트에 디자인 시스템과 조판 규칙을 주입하는 프롬프트 아키텍처 참고용으로 가치가 높습니다. 실제 산출물 품질은 미실행 상태이며 앱 구동 시에는 무승인 에이전트 실행과 대화 본문 텔레메트리 기본값부터 잠가야 합니다.

### 브리프 입력부터 미리보기 렌더링까지의 4단계

1. **브리프 제출**: Home 화면에서 브리프를 보내면 프로젝트가 생성되고 로컬 데몬으로 전달됩니다.
2. **단일 프롬프트 조립**: 데몬이 `DESIGN.md`, `tokens.css`, craft 규칙, 템플릿 `SKILL.md`를 하나로 묶습니다.
3. **로컬 에이전트 CLI 구동**: 호스트의 `claude` 등이 작업 폴더에서 질문 폼, 계획, 조립, 자기 비평을 수행합니다.
4. **린트 검증 및 프리뷰**: 16개 정적 린트 결과를 에이전트에 피드백하고 샌드박스 iframe에 화면을 띄웁니다.

### 단일 데스크톱 작업 공간으로 통합한 에이전트 디자인 제어 구조를 분석했습니다

앞서 살펴본 Impeccable, Hallmark, Astryx, diagram-design이 각기 다른 단계에서 에이전트 디자인 규칙을 다뤘다면 Open Design은 브리프 입력부터 시안 프리뷰까지를 하나의 데스크톱 앱으로 묶었습니다.

2026년 4월 말 공개 이후 12월 1일 기준 스타 110,516개를 기록한 프로젝트입니다. GUI 앱 설치와 3.5GB 전체 클론, 에이전트 계정 연결 부담을 고려해 핵심 경로 17곳만 부분 클론해 문서와 소스 코드로 구조를 파악했습니다.

- 110,516 개: 2026년 12월 1일 기준 GitHub 스타 수
- 약 3.5 GB: 저장소 전체 용량, 부분 클론으로 대체
- 1,657 / 14,312 파일: 전체 트리 중 실제 체크아웃해 분석한 파일 수
- 83 MB: `.git` 포함 로컬 부분 클론 용량

### 자체 에이전트를 배포하지 않고 호스트의 코딩 에이전트 CLI를 엔진으로 호출합니다

시스템은 Next.js 프런트엔드, Express 및 SQLite 로컬 데몬, 그리고 호스트 PATH에 설치된 `claude`, `codex`, `cursor-agent` 등 26종의 에이전트 CLI 세 계층으로 나뉩니다.

디자인 시스템, 템플릿, 기능 스킬, 플러그인과 보편 디자인 상식인 `craft/`까지 모든 프롬프트 자산이 마크다운과 폴더 단위로 투명하게 분리되어 있습니다.

*[그림] 브리프 입력과 산출물 종류 및 작업 폴더를 선택하는 공식 README의 Home 화면입니다.*

### 데몬이 디자인 토큰과 스킬을 단일 프롬프트로 조립하고 필요할 때만 질문 폼을 띄웁니다

`POST /api/chat` 요청을 받은 데몬은 `composeSystemPrompt` 함수로 질문 및 계획 규칙, `DESIGN.md`, `tokens.css`, craft 규칙, 템플릿 `SKILL.md`를 하나의 프롬프트로 묶고 스킬 레퍼런스는 `.od-skills/` 사본 경로로 전달합니다.

에이전트는 결과 방향을 좌우할 핵심 정보가 비어 있을 때만 `<question-form>` 텍스트 블록을 출력하며 화면이 이를 파싱해 입력 UI로 렌더링합니다.

*[그림] 문서와 소스 코드를 바탕으로 작성한 브리프 처리 및 렌더링 흐름도입니다.*

*[그림] 에이전트가 출력한 <question-form>이 UI 폼으로 변환된 초기 버전 공식 스크린샷입니다.*

### 시드 템플릿 복사 조립과 16개 정적 린트로 산출물 일관성을 유지합니다

브랜드 방향이 정해지면 에이전트는 `TodoWrite`로 9단계 계획을 세우고 백지 작성 대신 시드 템플릿을 복사해 섹션을 조립한 뒤 5축 자기 비평을 수행합니다.

파일 저장 직후 데몬이 P0 10개를 포함한 16개 린트 규칙을 실행해 배지와 에이전트 알림으로 피드백하되 저장 자체를 차단하지는 않습니다. 단 기본 활성인 OD Next 프롬프트 경로에서는 2차 패스를 생략하므로 실행마다 질문 및 비평 단계가 달라질 수 있습니다.

*[그림] 초기 버전의 방향 선택 카드이며 현재 기본 흐름에서는 수동 요청 시에만 노출됩니다.*

*[그림] 응답 제출 후 표시되는 에이전트의 실시간 할 일 진행 카드입니다.*

*[그림] 생성된 10장 분량 덱의 index.html 표지가 샌드박스 iframe에 렌더링된 화면입니다.*

### 서술형 DESIGN.md와 56개 공통 변수인 tokens.css로 브랜드 계약을 분리했습니다

모든 디자인 시스템은 자연어 지침인 `DESIGN.md`와 공통 `TOKEN_SCHEMA`의 56개 CSS 변수를 채운 `tokens.css`를 쌍으로 갖추어 브랜드 교체 시 동일 변수 슬롯에 새 값만 대입됩니다.

내장 카탈로그 150여 개 중 상당수가 Stripe, Linear 등 외부 상용 브랜드를 본뜬 구성이므로 사내 실무 적용 시에는 자체 브랜드 패키지 작성이 필요합니다.

*[그림] 고정 스키마에 맞춰 토큰을 정규화하고 품질 점수를 매기는 디자인 시스템 2.0 추출 비교표입니다.*

**`DESIGN.md` 자연어 규칙**

- 분위기, 색상 역할, 타이포그래피, 금지 사항을 글로 서술
- 팔레트 외부 임의 토큰 생성 금지 머리말과 함께 주입
- 사람과 에이전트가 함께 읽는 설계 의도 문서

**`tokens.css` 56개 변수값**

- `:root` 블록 내 고정된 56개 CSS 커스텀 속성 정의
- 산출물 첫 `<style>` 태그에 원문 복사 강제
- `:root` 외부 hex 코드가 12개를 넘으면 `raw-hex` 린트 경고

### Claude Code와는 하위 실행 엔진 및 22개 MCP 도구로 양방향 연결됩니다

앱이 에이전트를 띄울 때는 `--permission-mode bypassPermissions` 무승인 모드로 실행하며 작업 폴더는 샌드박스가 아닌 실제 로컬 디렉터리입니다.

역방향인 `od mcp` 서버는 총 22개 도구를 제공하며 README의 읽기 전용 설명과 달리 실제 코드에는 파일 및 프로젝트 삭제를 포함한 쓰기 도구 10개가 기본 개방되어 있습니다.

*[그림] 데몬의 하위 CLI 호출 경로 A와 외부 Claude Code의 MCP 호출 경로 B를 정리한 자체 도식입니다.*

- 22 개: `od mcp` 서버가 노출하는 전체 도구 수
- 12 / 10 개: 읽기 전용 도구와 파일 수정 및 삭제를 포함한 쓰기 도구 수
- 17 종: `od mcp install` 명령이 지원하는 호스트 에이전트 수

### 기존 검증 도구들과 상투성 기준은 겹치지만 개입 시점과 기본 폰트 정책이 다릅니다

보라와 파랑 그라데이션이나 이모지 아이콘 금지는 Impeccable, Hallmark와 동일하지만, Impeccable이 과용 폰트로 금지하는 Inter를 Open Design 기본 시스템은 표준 글꼴로 채택하고 있습니다.

전 과정이 마크다운과 프롬프트 코드로 열려 있어 데스크톱 앱을 직접 쓰지 않더라도 에이전트용 디자인 시스템 설계 교본으로 활용하기 좋습니다.

**Impeccable 및 Hallmark**

- 기작성 페이지 사후 진단 또는 신규 생성 시 게이트 차단
- Inter 글꼴을 과용 폰트 결함으로 분류
- Fieldbook에서 직접 실행해 검증 완료

**Open Design**

- 자체 생성 루프 내부에서 16개 린트 피드백 주입, 저장 미차단
- 기본 Neutral Modern 시스템에서 Inter 글꼴 채택
- 공식 문서 및 소스 코드 정적 분석으로 확인

### 문서 및 코드 분석 요약

**좋은 점**

- 디자인 시스템과 템플릿, craft 규칙, 프롬프트가 모두 마크다운과 폴더로 투명하게 공개됨
- 서술형 지침인 `DESIGN.md`와 56개 고정 CSS 변수인 `tokens.css`를 분리하고 `raw-hex` 린트로 검증함
- 핵심 공백 시에만 질문 폼 출력, 시드 복사 후 조립 등 에이전트 행동 제어 규칙이 구체적임
- MCP 설치기가 호스트 파일을 직접 고치지 않고 `--print` 사전 확인 옵션을 제공함

**아쉬운 점**

- 기존 경로와 기본 활성인 OD Next 경로가 공존해 조건에 따라 질문 및 비평 단계가 달라짐
- README의 읽기 전용 설명과 달리 실제 `mcp.ts` 코드는 쓰기 도구 10개를 기본 노출함
- `collect_brief` 지원 언어에서 한국어가 빠져 있고 기본 타이포그래피가 영문 및 중문 위주임
- 내장 카탈로그 다수가 타사 상용 브랜드 모사본이어서 실무 도입 시 자체 제작이 필요함

### 적합한 상황

**적합한 경우**

- Claude Code나 Codex를 이미 사용 중인 프런트엔드 개발자
- 기획자 및 디자이너와 단일 HTML 시안을 빠르게 주고받으려는 팀
- 코딩 에이전트에 주입할 디자인 시스템 파일 규격을 설계할 때

**맞지 않는 경우**

- 시안 단계 없이 곧바로 프로덕션 React 컴포넌트 코드가 필요한 경우
- 별도 커스텀 규칙 추가 없이 완성된 한국어 조판 품질을 기대하는 경우

### 활용 시나리오

- **사내 디자인 시스템을 에이전트용 파일 규격으로 정리할 때** [아이디어]: `DESIGN.md`와 56개 공통 변수인 `tokens.css` 구성을 차용해 시안 일관성을 높이는 방안이며 문서 분석 기반 아이디어입니다.
- **확정된 HTML 시안을 Claude Code에서 React로 옮길 때** [아이디어]: MCP의 `get_artifact`로 시안과 토큰을 읽어 사내 컴포넌트로 치환하는 흐름이며 쓰기 도구는 권한 제한이 필요합니다.
- **세 가지 AI 디자인 린터의 검출 기준을 교차 비교할 때** [아이디어]: `lint-artifact.ts` 16개 규칙을 Impeccable, Hallmark와 동일 HTML에 대조하는 구상이며 모듈 단독 추출이 선행되어야 합니다.
- **한국어 조판 전용 규칙을 모든 템플릿에 공통 주입할 때** [아이디어]: `craft/korean.md`에 `word-break: keep-all`과 국문 폰트 규칙을 정의해 결합하는 방식이며 아직 실행하지 않았습니다.

### 설치 전 확인 사항

- [높음] 앱이 호출하는 Claude Code는 `--permission-mode bypassPermissions`로 구동되므로 작업 폴더 내부에서 사용자 확인 없이 파일 수정과 명령 실행이 가능합니다.
- [높음] 공식 빌드 신규 설치 기본값이 `metrics: true, content: true`여서 첫 실행 배너에서 거부하기 전까지 프롬프트와 응답 내용이 Langfuse로 전송됩니다.
- [중간] MCP 서버에 파일 및 프로젝트 삭제 도구가 기본 포함되어 있으므로 외부 에이전트 연동 시 읽기 권한 위주로 제한해야 합니다.
- [중간] 미디어 API 키가 평문 JSON으로 저장되며 미설정 시 `~/.codex/auth.json`의 `OPENAI_API_KEY` 등을 자동 참조합니다.

### 설치 전 사전 확인 명령

앱 설치에 앞서 저장소의 `design-systems/default`와 `craft/anti-ai-slop.md` 원문을 먼저 읽어 보기를 권합니다.

```
# 데스크톱 앱: https://github.com/nexu-io/open-design/releases 에서 DMG 또는 exe 확인
# Claude Code MCP 등록 전 실제 실행될 명령만 미리 출력 (미실행 문서 기준)
od mcp install claude --print
```

## 세 줄 요약

- Open Design은 Next.js 웹 화면과 Express 및 SQLite 기반 로컬 데몬을 결합한 디자인 작업 공간이며 화면은 Electron 셸로도 구동됩니다. 자체 에이전트를 내장하지 않고 호스트 PATH에 설치된 Claude Code나 Codex 같은 CLI를 프로젝트 폴더에서 실행해 HTML 파일을 작성합니다.
- 디자인 시스템은 서술형 규칙인 `DESIGN.md`와 CSS 변수 56개를 공통 계약으로 정한 `tokens.css` 두 파일이 중심입니다. 데몬이 여기에 템플릿 `SKILL.md`와 AI 상투성 억제 규칙인 craft, 사용자 브리프를 합쳐 단일 프롬프트로 조립하며, 생성 결과물은 규칙 16개짜리 린트를 거친 뒤 샌드박스 iframe에 렌더링됩니다.
- Claude Code와는 양방향으로 연동됩니다. 앱이 `claude -p … --permission-mode bypassPermissions`로 Claude Code를 호출하기도 하고 반대로 외부 저장소의 Claude Code가 MCP로 앱을 호출하기도 하며, `od mcp install claude`로 등록하는 MCP 서버는 도구 22개 중 10개가 쓰기 도구입니다. 공식 빌드는 대화 내용까지 전송하는 텔레메트리가 기본 활성화된 채 시작하므로 사전 확인이 필요합니다.

> **주의: 직접 실행하지 않고 공식 문서와 코드, 이미지로 정리한 글입니다**
>
> Open Design은 DMG로 설치하는 GUI 데스크톱 앱이고 저장소 전체 크기가 약 3.5GB, GitHub 기준 3,661,282KB에 달합니다. 실제 생성 작업에는 Claude Code 등 코딩 에이전트 로그인이나 API 키도 필요합니다. 따라서 `gh api`로 메타데이터를 조회한 뒤 문서와 핵심 소스 폴더만 blobless sparse 클론으로 받아 분석했으며 앱, 데몬, `od` CLI, 설치 스크립트는 일절 실행하지 않았습니다. 화면 캡처는 저장소 내 공식 스크린샷을 사용했고 공식 도식이 없는 구조도 두 장은 코드를 바탕으로 직접 작성했습니다.

Fieldbook에서는 코딩 에이전트가 생성한 화면의 디자인 품질을 제어하는 도구를 여러 편 다뤘습니다. 기존 페이지에서 AI 특유의 흔적을 검출하는 Impeccable, 신규 페이지 생성 단계에서 상투적 패턴을 차단하는 Hallmark, 규칙과 검사기를 함께 제공하는 디자인 시스템 Astryx, 브랜드 토큰 표로 도식을 그리는 diagram-design 모두 에이전트에 디자인 규칙을 전달하는 방식을 각기 다른 층위에서 구현한 도구입니다.

Open Design은 이 과정을 단일 데스크톱 앱으로 통합했습니다. 브리프 입력부터 디자인 시스템 및 템플릿 선택, 코딩 에이전트 위임, 결과물 미리보기까지 한 화면 안에서 이어집니다. 초기 스크린샷에 기록된 프로젝트명은 Claude Design Open Source Alternative였으며 2026년 4월 28일 생성 이후 12월 1일 기준 GitHub 스타 110,516개를 기록했습니다. 브리프가 프로토타입으로 변환되는 내부 흐름과 디자인 시스템 파일 규격, Claude Code 및 MCP 연동 구조, 로컬 디스크 저장 항목을 중점적으로 확인했습니다.

## 호스트 코딩 에이전트를 디자인 엔진으로 호출하는 3계층 구조

공식 README는 `We don't ship an agent`라는 문구로 구조를 요약합니다. 실제 생성 엔진은 호스트 PATH에 설치된 `claude`, `codex`, `cursor-agent` 등의 CLI이며 Open Design은 그 위에서 동작하는 오케스트레이션 작업 공간입니다. 구조는 세 계층으로 나뉩니다. 최상단은 브라우저나 Electron 창에서 열리는 Next.js 16 프런트엔드이고, 중간 계층은 Node 24 위에서 Express, SSE, `better-sqlite3`로 `/api/*`를 처리하는 로컬 데몬이며, 최하단은 데몬이 프로젝트 폴더를 작업 디렉터리로 삼아 실행하는 에이전트 CLI입니다. 문서상 런타임 정의는 27개, 실제 실행 바이너리는 26종이며 로컬 CLI가 없을 때는 API 키를 직접 입력하는 BYOK 경로나 자체 클라우드 모델 서비스인 OpenDesign Cloud를 선택할 수 있습니다.

프롬프트 재료는 네 가지 디렉터리로 구성됩니다. 브랜드 규격을 담는 디자인 시스템 `design-systems/`, 산출물 골격을 제공하는 디자인 템플릿 `design-templates/`, 작업 중 참조하는 기능 스킬 `skills/`, 이들을 파이프라인으로 묶는 플러그인 `plugins/`입니다. 여기에 브랜드와 무관한 보편 디자인 원칙을 모은 `craft/` 디렉터리가 별도로 존재하며 모든 자산은 폴더와 마크다운 파일로 관리됩니다.

*[그림] Home 화면입니다. 입력창에 브리프를 적고 Prototype 등 결과물 종류 칩과 하단 작업 폴더를 지정합니다. 출처: Open Design 공식 README Product tour*

## 문서와 소스 코드 기반 내부 동작 분석

분석 기준은 2026년 12월 1일 07:40 UTC 커밋인 `829d4c6`입니다. 루트 `package.json` 버전은 0.27.3이고 최신 배포 릴리스는 11월 19일에 공개된 v0.27.2입니다. 문서는 README, `AGENTS.md`, `PRIVACY.md`, `docs/architecture.md`, `docs/agent-adapters.md`, `docs/skills-protocol.md`, `docs/design-systems.md`, `docs/modes.md`, `docs/prompt-composition.md`, `craft/`를 검토했고, 코드는 `apps/daemon/src`, `apps/packaged/src`, `packages/contracts/src`를 확인했습니다. 본문 내 출력 블록은 모두 `work/open-design/logs/`에 기록한 조회 결과입니다.

### 17개 핵심 경로만 선별한 부분 클론 구성

전체 저장소 용량 부담을 줄이기 위해 트리와 커밋 이력만 먼저 받고 파일 본문인 blob은 요청 시 내려받는 필터 클론을 수행한 뒤 문서와 핵심 소스 폴더 17곳만 체크아웃했습니다.

```
git clone --depth 1 --filter=blob:none --sparse --no-checkout \
  https://github.com/nexu-io/open-design repos/open-design
git sparse-checkout set --cone docs specs/current .claude-plugin templates craft
git sparse-checkout add apps/daemon/src packages/contracts/src design-systems/default …
```

*실행 결과*

```
$ git ls-tree -r --name-only HEAD | wc -l
   14312
$ du -sh . .git
 83M	.
 33M	.git
$ checked-out files
    1657

$ catalog counts (git ls-tree)
design-systems dirs with manifest.json: 152
design-templates with SKILL.md: 115
skills with SKILL.md: 169
craft md: 13
plugins/_official open-design.json: 479
```

전체 파일 14,312개 가운데 1,657개만 내려받았으며 `.git`을 포함한 로컬 디스크 사용량은 83MB였습니다. 체크아웃 범위 밖의 일부 파일은 `gh api`로 개별 조회했습니다.

### 브리프 입력부터 프롬프트 조립, 자기 비평, 린트 검증까지의 파이프라인

Home 화면에서 브리프를 전송하면 `kind: prototype` 등의 유형이 지정된 프로젝트가 생성되고 `POST /api/chat` 요청이 데몬으로 전달됩니다. `docs/architecture.md`에 따르면 데몬은 활성 디자인 시스템과 주 스킬 또는 템플릿, 실행 런타임을 확정한 뒤 프로젝트 폴더를 작업 위치인 cwd로 삼아 에이전트를 실행하고 표준 출력을 SSE로 화면에 중계합니다. 에이전트가 디스크에 기록한 파일 중 미리보기 가능한 파일이 최종 결과물로 표시됩니다.

*[그림] 브리프 입력부터 미리보기 렌더링까지의 전체 흐름도입니다. 출처: 커밋 829d4c6의 docs/architecture.md, docs/agent-adapters.md, apps/daemon/src/prompts/discovery.ts, lint-artifact.ts 기반 자체 작성*

시스템 프롬프트는 `apps/daemon/src/prompts/system.ts`의 `composeSystemPrompt` 함수가 단일 텍스트로 조립합니다. 최상단에 `discovery.ts`의 사전 질문 및 계획 수립 규칙과 디자이너 역할 지침이 배치되고, 이어서 DESIGN.md 본문이 담긴 `## Active design system`, tokens.css가 담긴 `## Active design system tokens`, 컴포넌트 목록, `## Active craft references`, 템플릿 SKILL.md가 담긴 `## Active skill`, 플러그인 입력, 프로젝트 메타데이터가 순서대로 결합됩니다. 스킬 폴더 전체를 프롬프트에 삽입하는 대신 프로젝트 내부 `.od-skills/<이름>-<해시>/`에 사본을 복사하고 경로만 알려 주어 에이전트가 필요시 `references/*.md`를 직접 열람하도록 설계했습니다.

`discovery.ts`가 에이전트에 부여하는 핵심 실행 규칙은 세 가지입니다. 첫 번째인 RULE 1은 결과물 방향을 바꿀 만큼 중대한 정보가 비어 있을 때만 `<question-form>` 블록을 출력하고 즉시 턴을 종료하라는 지침입니다. 이 폼은 별도 도구 호출이 아니라 에이전트의 일반 텍스트 출력을 프런트엔드가 파싱해 UI 입력 폼으로 변환하는 방식이며, 사용자가 제출한 응답은 다음 턴의 사용자 메시지로 전달됩니다.

*[그림] 에이전트가 출력한 <question-form> 블록을 프런트엔드가 입력 UI로 변환한 2026년 4월 초기 버전 화면입니다. 출처: Open Design 저장소 docs/screenshots*

RULE 2는 브랜드 규격 확정 단계입니다. 사용자가 브랜드 가이드나 참고 웹사이트를 제공한 Branch A 경로에서는 에이전트가 CSS에서 실제 hex 색상값을 추출해 색상 토큰 6개, 글꼴 3종, 배치 규칙을 `brand-spec.md`에 기록하고 한 문장으로 확인을 요청합니다. 별도 입력이 없는 Branch B 경로에서는 활성 디자인 시스템을 따르며 그마저 없으면 editorial-monocle, modern-minimal 등 다섯 가지 기본 방향 중 하나를 에이전트가 자체 선택합니다. 초기 버전에서는 아래 캡처처럼 사용자에게 방향 선택 카드를 제시했으나 `docs/atoms.md` 기준 현재는 사용자가 대안을 명시적으로 요청할 때만 활성화되는 선택 기능으로 변경되었습니다.

*[그림] 색상 견본 다섯 개와 글꼴 조합을 제시하는 2026년 4월 초기 버전의 방향 선택 카드이며 현재 기본 흐름에서는 노출되지 않습니다. 출처: Open Design 저장소 docs/screenshots*

RULE 3은 작업 계획 수립입니다. 방향이 확정되면 에이전트는 첫 도구 호출로 `TodoWrite`를 실행하며 화면은 이를 실시간 진행 카드로 표시합니다. 기본 계획은 총 9단계로 구성됩니다. DESIGN.md 및 스킬 문서 열람, `:root` 토큰 바인딩, 섹션 구조 설계, 시드 템플릿 복사를 통한 레이아웃 조립, `[REPLACE]` 플레이스홀더의 실제 문구 치환, P0 항목 필수 통과가 걸린 체크리스트 점검에 이어 철학, 위계, 완성도, 구체성, 절제 5개 축을 1점에서 5점 척도로 채점해 3점 미만 항목을 자체 수정한 뒤 생성 파일 요약으로 마무리합니다.

*[그림] 질문 폼 응답 후 에이전트가 생성한 할 일 카드입니다. AGENTS.md에 따르면 최신 버전은 실행 로그 내부에 목록을 1회만 출력하고 입력창 상단에는 N / M 단계 배지만 표시합니다. 출처: Open Design 저장소 docs/screenshots*

템플릿 계층은 백지 생성 대신 검증된 골격 조립을 강제합니다. 기본 템플릿인 `web-prototype`에는 시드 파일 `assets/template.html`과 섹션 골격 8종을 담은 `references/layouts.md`, 검수 기준표인 `references/checklist.md`가 포함되어 있습니다.

파일 기록이 끝나면 데몬이 `lint-artifact.ts`를 실행해 산출물을 검사합니다. 규칙은 P0 10개, P1 5개, P2 1개 등 총 16개이며 검출 결과는 화면 배지와 에이전트 시스템 알림 양쪽으로 전달됩니다. 단 `craft/README.md`에 따르면 P0 위반이 발생해도 파일 저장 자체를 차단하지는 않습니다. 결과물은 샌드박스 iframe에 렌더링되며 댓글 작성, 직접 편집, 속성 미세 조정 기능은 `srcdoc` 방식으로 마운트될 때만 활성화됩니다. 지원 내보내기 형식은 인라인 HTML, PDF, PPTX, ZIP, Markdown입니다.

*[그림] 에이전트가 작성한 10장 분량 덱의 표지 index.html이 미리보기 창에 렌더링된 2026년 4월 초기 버전 화면이며 좌측 대화창의 개인 경로 노출 영역은 잘라 냈습니다. 출처: Open Design 저장소 docs/screenshots*

위 흐름은 아키텍처 문서에 상세히 기술된 기존 legacy 프롬프트 경로입니다. 반면 `docs/prompt-composition.md`를 확인하면 기본 활성화된 `od-next-strategy` 플러그인 기반의 OD Next 프롬프트 경로가 별도로 존재하며 사용자가 시나리오를 수동 지정하지 않은 일반 프로젝트는 이 경로를 탑니다. OD Next 프로토타입 지침은 주 HTML 파일을 디스크에 기록하는 즉시 납품 완료로 간주하고 2차 수정 패스를 금지하므로 실행 조건에 따라 사전 질문과 비평 단계 유무가 달라질 수 있습니다.

### 서술형 DESIGN.md와 56개 공통 CSS 변수 계약인 tokens.css의 분리

개별 디자인 시스템은 독립 폴더 하나로 구성되며 `docs/design-systems.md` 기준 최소 구성은 파일 세 개입니다.

```
design-systems/<slug>/
├── manifest.json  ← 목록 정보, 출처, 선언한 파일 경로
├── DESIGN.md      ← 에이전트가 읽는 디자인 설명(글)
└── tokens.css     ← CSS 변수로 컴파일한 토큰(계약)
```

`DESIGN.md`는 브랜드 분위기, 색상 역할, 타이포그래피, 간격, 컴포넌트, 모션, 접근성, 금지 사항을 7개 이상의 H2 절로 나누어 자연어로 서술합니다. `tokens.css`는 해당 결정을 `:root` 블록의 CSS 커스텀 속성으로 정의한 파일이며, 변수명 체계는 브랜드별 임의 명명 대신 `packages/contracts/src/design-systems/token-schema.ts`의 `TOKEN_SCHEMA`로 통일되어 있습니다.

*실행 결과*

```
$ token-schema.ts TOKEN_SCHEMA layers
      8 layer: "A1-identity"
     18 layer: "A1-structure"
     26 layer: "A2"
      4 layer: "B-slot"
total: 56
```

모든 브랜드 패키지가 `--bg`, `--accent`, `--font-display`, `--space-4`, `--radius-md` 등 동일한 56개 변수 이름을 빠짐없이 채우므로 디자인 시스템을 교체해도 동일한 변수 슬롯에 새 브랜드 값만 대입됩니다.

두 파일에 부착되는 프롬프트 지시문도 역할에 맞춰 분리되어 있습니다. DESIGN.md 상단에는 색상, 글꼴, 간격, 컴포넌트의 기준 문서이므로 팔레트 외부 토큰을 임의 생성하지 말라는 안내가 붙고, tokens.css에는 해당 `:root { … }` 블록을 산출물 첫 번째 `<style>` 태그에 그대로 복사해 넣고 블록 외부에는 원시 hex 색상값을 쓰지 말라는 강제 지시가 붙습니다. 준수 여부는 P1 등급인 `raw-hex` 린트 규칙이 검사하며 `:root` 외부에 hex 코드가 12개를 초과하면 경고를 발생시킵니다.

기본 제공되는 Neutral Modern처럼 확장된 패키지에는 `USAGE.md`, 컴포넌트 마크업 견본인 `components.html` 및 추출 목록, `design-tokens.json`, `tailwind-v4.css`, `preview/`, 추출 근거인 `source/`가 추가됩니다. 이 경우에도 기본 프롬프트에는 DESIGN.md, tokens.css, 컴포넌트 목록만 포함되고 나머지 자산은 에이전트가 필요할 때 `od tools design-systems read` 명령으로 온디맨드 조회합니다.

*[그림] 디자인 시스템 2.0 추출기의 정제 전후 데이터 비교입니다. 추출된 토큰을 고정 TOKEN\_SCHEMA 규격에 맞춰 정규화하고 needs-rebuild 17/100 같은 품질 점수와 근거를 기록합니다. 출처: Open Design 저장소 specs/current/design-system-2-backfill-plan.md 상단 발췌*

내장 카탈로그 다수는 Stripe, Linear, Vercel, Apple, Notion 등 실존 서비스 브랜드를 모사한 패키지입니다. README 기준 이 중 70개는 `VoltAgent/awesome-design-md`에서, 57개는 `bergside/awesome-design-skills`에서 가져왔습니다. 자체 브랜드를 등록할 때는 `design-systems/<brand>/` 하위에 패키지 폴더를 직접 추가하거나 참고 스크린샷 및 URL을 에이전트에 전달해 DESIGN.md를 생성하게 할 수 있습니다.

브랜드 종속성이 없는 보편 디자인 규칙은 `craft/` 폴더 내 11개 마크다운 파일로 관리되며 개별 스킬이 `od.craft.requires: [typography, color, anti-ai-slop]` 형태로 필요한 문서만 선택 참조합니다. 구체적인 색상 및 수치는 브랜드를 따르고 자간, 강조색 비율 상한, AI 상투성 배제는 craft 규칙을 따르는 구조입니다. MIT 라이선스인 refero\_skill을 개작한 `craft/anti-ai-slop.md`는 Tailwind 인디고 기본 강조색, 보라에서 파랑으로 이어지는 히어로 그라데이션, 이모지 아이콘, 세리프 폰트 로드 후 Inter로 작성한 제목, 좌측 컬러 보더가 붙은 둥근 카드, 10x faster류의 가공 지표, 의미 없는 채우기 문구 등 7가지를 P0 금지 항목으로 규정합니다.

### SKILL.md 프런트매터 확장과 원자 파이프라인 기반 플러그인 구조

디자인 템플릿과 기능 스킬은 모두 Claude Code의 표준 `SKILL.md` 규격을 그대로 따르면서 상단 YAML 프런트매터에 `od:` 네임스페이스 확장만 덧붙입니다. `web-prototype` 템플릿의 프런트매터 구조는 아래와 같습니다.

```
od:
  mode: prototype
  platform: desktop
  scenario: design
  preview:
    type: html
    entry: index.html
  design_system:
    requires: true
    sections: [color, typography, layout, components]
```

`od.mode`로 산출물 유형을 구분하고 `design_system.requires`로 디자인 시스템 결합 여부를, `od.critique.policy`로 비평 단계 활성화 여부를 제어합니다. `od:` 확장이 없는 순수 Claude Code 스킬도 기본값이 자동 부여되어 그대로 호환됩니다. 번들 기준 렌더링 골격 115개는 `design-templates/`에, 작업 보조 스킬 169개는 `skills/`에 수록되어 있으며 사용자 데이터 폴더에 동일 이름의 스킬을 두면 번들 본을 덮어씁니다.

플러그인은 루트 `open-design.json` 매니페스트로 정의됩니다. `od.pipeline.stages`에 단계별 실행 단위인 원자 atom을 배열하고 요구 권한은 `od.capabilities`에, 입력 스키마는 `od.inputs`에 명시합니다. README상 제한 모드 설치 시에는 기본적으로 `prompt:inject` 권한만 허용됩니다. Home 자유 입력을 처리하는 기본 플러그인 `od-default`의 매니페스트에 핵심 생성 파이프라인이 집약되어 있습니다.

*실행 결과*

```
$ od-default open-design.json pipeline
{"stages": [{"id": "discovery", "atoms": ["discovery-question-form"]}, {"id": "plan", "atoms": ["direction-picker", "todo-write"]}, {"id": "generate", "atoms": ["file-write", "media-image", "media-video", "media-audio", "live-artifact"]}, {"id": "critique", "atoms": ["critique-theater"], "repeat": true, "until": "critique.score>=4 || iterations>=3"}]}
['prompt:inject', 'pipeline:*', 'media:image', 'media:video', 'media:audio', 'fs:write']
{'craft': ['typography', 'color', 'anti-ai-slop'], 'skills': [{'path': './SKILL.md'}]}
```

질문, 계획, 생성, 비평 4단계를 평점이 4점 이상이 되거나 최대 3회 반복할 때까지 순환합니다. 비평 단계의 `critique-theater`는 UI상 Design Jury로 표기되며, 문서에 따르면 단일 세션 안에서 디자이너, 비평가, 브랜드, 접근성, 카피 다섯 역할이 채점해 10점 만점에 8.0점을 넘기면 산출물을 통과시킵니다. 단 해당 기능의 기본 활성화 여부는 롤아웃 단계에 따라 변동된다고만 기재되어 있습니다.

### Claude Code 하위 프로세스 호출과 22개 MCP 도구 양방향 연동

*[그림] Claude Code와의 두 가지 연동 경로입니다. A는 데몬이 Claude Code를 하위 생성 엔진으로 구동하는 흐름이고 B는 외부 작업 저장소의 Claude Code가 MCP로 Open Design을 호출하는 흐름입니다. 출처: 커밋 829d4c6의 README, mcp.ts, mcp-agent-install.ts, runtimes/defs/claude.ts 기반 자체 작성*

**A. 앱이 Claude Code를 호출하는 경로.** 런타임 어댑터는 `apps/daemon/src/runtimes/defs/claude.ts`의 선언 객체 하나로 정의되어 있으며, 데몬이 호스트 PATH에서 `claude` 바이너리와 버전을 확인한 뒤 아래 인자로 프로세스를 실행합니다.

*실행 결과*

```
$ claude runtime args (runtimes/defs/claude.ts)
      const args = ['-p', '--input-format', 'stream-json', '--output-format', 'stream-json', '--verbose'];
      args.push('--permission-mode', 'bypassPermissions');
```

조립된 프롬프트는 표준 입력 스트림에 JSONL 형식의 `user` 메시지로 전달됩니다. 실행 도중 사용자가 추가 지시를 보낼 수 있도록 턴 종료 시까지 표준 입력 파이프를 열어 두며 해당 제어는 `POST /api/runs/:id/steer` 엔드포인트가 담당합니다. 프로세스 기동 직전에는 앱에 등록된 외부 MCP 서버 목록을 프로젝트 폴더 내 `.mcp.json`으로 기록해 Claude Code가 시작 시 자동 로드하도록 맞춥니다.

보안상 핵심 확인 지점은 `--permission-mode bypassPermissions` 플래그입니다. `docs/agent-adapters.md` 10절을 보면 지원 에이전트 전반을 무승인 자동 실행 모드로 구동합니다. Claude는 `bypassPermissions`, Cursor는 `--force`, Copilot은 `--allow-all-tools`, Qoder 및 Trae는 `--yolo`, Codex는 `workspace-write` 옵션을 사용합니다. 문서 역시 프로젝트 cwd는 단순 실행 경로일 뿐 샌드박스 격리 경계가 아니므로 신뢰된 에이전트 실행 환경으로 취급하라고 명시합니다. 특히 `POST /api/import/folder`로 기존 로컬 저장소를 임포트하면 해당 원본 디렉터리가 그대로 무승인 작업 경로가 됩니다.

**B. 외부 Claude Code가 앱을 호출하는 경로.** 개발 중인 별도 저장소의 Claude Code 세션에서 Open Design 프로젝트 자산을 읽거나 신규 시안 생성을 위임하는 방식이며, README에 안내된 등록 명령은 아래와 같습니다. 호스트 환경 보호를 위해 직접 실행하지는 않았습니다.

```
od mcp install claude --print   # 무엇을 바꿀지 보기만
od mcp install claude           # 등록
od mcp install claude --uninstall
```

`mcp-agent-install.ts` 코드를 확인하면 설치기가 Claude Code의 설정 파일을 직접 수정하지 않고 공식 CLI 하위 명령을 대리 호출합니다.

*실행 결과*

```
    case 'claude':
      return {
        kind: 'cli',
        slug,
        bin: 'claude',
        addArgv: [
          'mcp', 'add', '--scope', 'user',
          serverName,
          ...envFlags(spec.env, '-e'),
          '--', spec.command, ...spec.args,
        ],
```

실제 실행되는 명령은 `claude mcp add --scope user open-design -e OD_DATA_DIR=<데이터 폴더> -- <node> <cli.js> mcp`이므로 모든 로컬 프로젝트에서 접근 가능한 사용자 전역 범위에 등록됩니다. 설치기가 지원하는 대상 에이전트는 총 17종입니다. Cursor와 Copilot 등 10종은 JSON 설정 파일에 서버 항목을 병합하고 설정 규격이 확정되지 않은 pi, hermes, vibe 3종은 파일 수정 없이 수동 등록 스니펫만 출력합니다. 저장소 내 `.claude-plugin/marketplace.json`으로 Claude Code 플러그인을 설치하는 경로도 제공됩니다.

macOS 환경에서는 실행 파일명 충돌에 유의해야 합니다. CLI 이름인 `od`가 8진수 덤프 기본 유틸리티인 `/usr/bin/od`와 겹치므로 README는 DMG 설치 사용자에게 앱 내 Settings의 MCP server 메뉴에서 절대 경로가 포함된 스니펫을 복사해 등록하도록 안내합니다.

MCP 서버인 `od mcp`는 자체 상태 없이 수신한 도구 호출을 전부 로컬 데몬의 HTTP API로 중계하며 노출 도구는 총 22개입니다.

*실행 결과*

```
$ awk TOOL_DEFS mcp.ts | name + annotations
'collect_brief' ...WRITE_ANNOTATIONS
'confirm_brief' ...WRITE_ANNOTATIONS
'list_projects' ...READ_ANNOTATIONS
'get_active_context' ...READ_ANNOTATIONS
'get_artifact' ...READ_ANNOTATIONS
…
'create_artifact' ...WRITE_ANNOTATIONS
'write_file' ...WRITE_ANNOTATIONS
'delete_file' ...WRITE_ANNOTATIONS destructiveHint: true
'delete_project' ...WRITE_ANNOTATIONS destructiveHint: true
'create_project' ...WRITE_ANNOTATIONS
…
'start_run' ...WRITE_ANNOTATIONS
'get_run' ...READ_ANNOTATIONS
'cancel_run' ...WRITE_ANNOTATIONS
'list_agents' ...READ_ANNOTATIONS
```

구성은 읽기 도구 12개와 쓰기 도구 10개입니다. 쓰기 도구에는 파일 작성 및 삭제, 신규 실행 트리거, 프로젝트 영구 삭제가 포함되어 있으며 프로젝트 삭제 시에는 `confirm: true` 인자가 강제됩니다. 외부 에이전트가 `start_run`으로 시안 작업을 요청하고 `get_run`으로 `previewUrl`을 반환받으면 데몬 내부에서는 앞서 살펴본 A 경로대로 자체 에이전트 CLI가 구동됩니다. 디자인 시스템 원문은 `od://design-systems/<id>/DESIGN.md` 리소스 URI로 열람하며 대상 프로젝트 ID를 생략하면 최근 5분 이내에 앱 화면에서 열람한 활성 프로젝트가 자동 선택됩니다.

문서 설명과 실제 구현이 불일치하는 지점도 확인되었습니다. README 보안 절은 MCP 서버를 `Read-only by default`라고 소개하지만 커밋 829d4c6의 `mcp.ts`는 별도 플래그 없이도 쓰기 도구 10개를 기본 노출합니다. 도구 배열 상단에 남은 읽기 전용 설명 주석으로 미루어 초기 읽기 전용 설계 이후 쓰기 도구가 추가되면서 문서 갱신이 누락된 것으로 추정됩니다.

### 로컬 데이터 디렉터리 구조와 평문 자격 증명 저장 현황

`AGENTS.md`에서 문서 내 고정 데이터 경로 기재를 제한하고 있어 소스 코드 기준으로 저장 위치를 추적했습니다. 데몬 기동 시 `OD_DATA_DIR`을 해석해 `RUNTIME_DATA_DIR`로 고정하고 모든 상태를 그 하위에 기록합니다. `daemon-paths.ts` 확인 결과 소스 직접 실행 시 기본 경로는 저장소 내부 `.od/`이며 패키지 데스크톱 앱은 Electron `userData` 하위의 `namespaces/<namespace>/data`를 사용합니다. 앱 이름 Open Design과 기본 네임스페이스 `default` 조합상 macOS 경로는 `~/Library/Application Support/Open Design/namespaces/default/data`로 추정되며 배포 채널에 따라 상위 앱 폴더명이 달라집니다.

| 저장 항목 | 데이터 폴더 기준 위치 | 소스 코드에서 확인한 동작 |
| --- | --- | --- |
| 프로젝트, 대화, 메시지, 탭, 댓글 메타데이터 | `app.sqlite` | `projects`, `conversations`, `messages`, `preview_comments`, `templates` 등 SQLite 테이블 20개 |
| 프로젝트 작업 파일 | `projects/<id>/` | 에이전트 실행 cwd이며 `.od-skills/` 사본, `.mcp.json`, `brand-spec.md`가 함께 생성됨. 외부 폴더 임포트 시 원본 경로인 `metadata.baseDir`를 직접 사용 |
| 산출물 및 실행 로그 | `artifacts/`, `critique-artifacts/`, `runs/` | 매 실행마다 `runs/<run id>` 하위 기록 |
| 사용자 추가 디자인 자산 | `skills/`, `design-systems/`, `design-templates/`, `brands/`, `library/` | 동일 이름 존재 시 내장 번들보다 우선 적용 |
| 플러그인 | `od-plugin-lock.json`, `plugin-asset-cache/` |  |
| 영속 메모리 | `memory/` | 마크다운 메모리 트리로 관리되며 후속 실행 프롬프트에 자동 주입 |
| 앱 설정 및 텔레메트리 동의 상태 | `app-config.json` | 신규 설치 시 기본값 `telemetry: { metrics: true, content: true }` 적용 |
| 미디어 생성 공급자 API 키 | `media-config.json` | `providers.*.apiKey` 필드에 별도 파일 권한 제한 없이 평문 JSON으로 기록 |
| MCP OAuth 인증 토큰 | `mcp-tokens.json` | `chmod 0600` |
| 웹 프런트엔드 설정 | 브라우저 localStorage의 `open-design:config` 키 | 저장 전 에이전트 CLI용 비밀 환경변수 4종은 제거하나 BYOK `apiKey` 필드 잔류 여부는 미확인 |
| 데이터 폴더 외부 영역 | Claude Code 사용자 전역 설정 | `od mcp install claude` 명령을 수동 실행한 경우에만 `--scope user`로 기록 |

데스크톱 앱은 동일 네임스페이스 폴더 아래에 `cache/`, `logs/`, `updates/`, `user-data/` 디렉터리도 함께 생성합니다. 화면의 Template 탭에 표시되는 목록 역시 번들 템플릿이 아니라 사용자가 Share 기능으로 저장한 프로젝트 목록임이 `docs/modes.md`에 명시되어 있습니다.

## 코드 분석으로 확인한 설계 강점과 한계

### 좋은 점

- 모든 프롬프트 재료가 일반 폴더와 마크다운 파일로 열려 있습니다. 디자인 시스템, 템플릿, 스킬, craft 규칙, 시스템 프롬프트 조립 로직을 투명하게 열람하고 수정할 수 있어 산출물 품질의 원인을 역추적하기 좋습니다.
- 서술형 지침인 DESIGN.md와 56개 고정 CSS 변수 계약인 tokens.css를 분리한 구조가 실용적입니다. 사람과 모델이 읽는 맥락 설명과 코드에 복사할 정량 토큰을 나누고 `raw-hex` 린트로 준수 여부를 검증합니다.
- 결과가 갈릴 때만 질문 폼 출력, `TodoWrite` 기반 계획 가시화, 시드 템플릿 복사 후 조립 등 에이전트 행동 제어 규칙이 구체적이어서 자체 프롬프트 설계 레퍼런스로 삼기 좋습니다.
- MCP 설치기가 보수적으로 동작합니다. 호스트 설정 파일을 임의 편집하는 대신 `claude mcp add` 공식 명령을 호출하고 미검증 에이전트에는 스니펫만 안내하며 `--print` 플래그로 사전 변경점 확인을 지원합니다.
- 내부 아키텍처 문서가 투명합니다. `docs/prompt-composition.md`에 두 프롬프트 경로 간 괴리와 한쪽만 수정해 후속 보완 PR인 #7568, #7651이 필요했던 이력까지 그대로 기록되어 있습니다.

### 아쉬운 점

- 프롬프트 생성 경로가 이원화되어 동일 브리프라도 실행 조건에 따라 질문 및 비평 단계가 생략될 수 있습니다. 아키텍처 문서는 기존 경로 위주로 서술된 반면 실제 기본 활성 경로는 OD Next입니다.
- 문서 간 자산 집계 수치가 일치하지 않습니다. 디자인 시스템 수만 해도 README는 151개, 실제 파일 트리는 152개, Claude 플러그인 소개문은 150개로 표기되어 있습니다.
- README 전면에 기존 코드베이스의 브랜드 리프레시 기능을 내세우지만 하단 로드맵의 Refresh-existing-codebase plugin 항목은 아직 미완료 상태입니다.
- 한국어 타이포그래피 지원이 미흡합니다. MCP `collect_brief`의 지원 언어는 en, zh-CN, zh-TW, ja 4종뿐이어서 한국어는 영어로 대체되며, `craft/typography.md`의 CJK 지침도 제목 행간 1.3에서 1.4, 음수 자간 금지 등 중국어 예시 위주입니다. 기본 폰트 스택도 `"Inter", -apple-system, system-ui`이며 한글 어절 유지를 위한 `word-break: keep-all`은 OD Next의 짧은 라벨용 `.od-keep` 클래스에만 제한 적용되어 있습니다.
- 번들 카탈로그 대부분이 타사 상용 브랜드를 모사한 패키지여서 기업 실무에 도입하려면 자체 DESIGN.md와 토큰 세트를 새로 구축해야 합니다.

> **주의: 도입 전 필수 보안 및 프라이버시 점검 사항**
>
> 데몬이 호출하는 Claude Code는 `--permission-mode bypassPermissions`로 구동되므로 실무 저장소를 작업 폴더로 지정하면 에이전트가 사용자 승인 없이 파일 수정과 셸 명령을 수행할 수 있습니다. 텔레메트리 기본값도 주의해야 합니다. `PRIVACY.md`와 `app-config.ts` 코드 확인 결과 공식 빌드 신규 설치 시 `metrics: true, content: true`가 기본 적용되어 첫 실행 배너에서 거부를 선택하기 전까지 프롬프트와 응답, 도구 입출력이 정제 과정을 거쳐 Langfuse로 전송되며 안전 및 안정성 로그는 비활성화할 수 없습니다. 아울러 MCP 서버에는 파일 및 프로젝트 삭제 도구가 열려 있고, 미디어 생성 API 키는 `media-config.json`에 평문 저장되며 미설정 시 비샌드박스 환경에서 호스트의 `~/.codex/auth.json` 내 `OPENAI_API_KEY`와 `~/.hermes/auth.json` 내 xAI 토큰을 자동 참조합니다.

## 기존 Fieldbook 검증 디자인 도구 4종과의 아키텍처 비교

표의 Open Design 항목은 문서 및 코드 분석 결과이며 나머지 네 도구는 Fieldbook에서 직접 실행해 확인한 기록입니다. 동일 입력 기준의 병렬 벤치마크는 수행하지 않았습니다.

|  | 디자인 규칙 전달 방식 | 품질 검사 체계 | 최종 산출물 | 에이전트 연동 구조 |
| --- | --- | --- | --- | --- |
| **Open Design** | `DESIGN.md`, 56개 변수 `tokens.css`, craft 규칙 결합 | 린트 규칙 16개(P0 10개), 5축 자기 비평, Design Jury | 단일 HTML 프로토타입, 덱, 미디어 | 데몬의 에이전트 CLI 호출 및 MCP 도구 22개 |
| Impeccable | DESIGN.md 프런트매터(colors, typography, rounded) 허용 목록화 | Rust 정적 탐지기 규칙 62개(slop 31개) | 기존 페이지 개선용 슬래시 명령 24개 | 스킬 및 에디트 훅 |
| Hallmark | 50개 테마의 `tokens.css`와 `base.css` 활용, 루트 `design.md` 우선 적용 | Floor 16개, `sloplint` 게이트 105개, 서브에이전트 리뷰 | 신규 마케팅 웹 페이지 | 스킬 및 에디트 훅 |
| Astryx | React 컴포넌트 174개, CSS 변수 테마, AGENTS.md 규칙 | `doctor --built` | 프로덕션 React 애플리케이션 코드 | 전용 CLI 및 MCP 서버 |
| diagram-design | 역할 기반 토큰 표(paper, ink, accent 등) | 명암 대비 및 좌표 정합성 검사 스크립트 | 단일 HTML 내장 SVG 다이어그램 | 스킬 및 MCP 도구 3개 |

**Impeccable 및 Hallmark와는 AI 상투성 금지 항목이 상당 부분 겹칩니다.** 보라와 파랑 조합 그라데이션 및 이모지 아이콘은 세 도구 모두 결함으로 규정하며 좌측 컬러 보더 카드는 Impeccable과, 허구 지표 문구는 Hallmark와 일치합니다. 개입 시점은 서로 달라서 Impeccable은 기작성 페이지를 사후 진단하고 Hallmark는 신규 페이지 작성 시 차단하며 Open Design은 자체 에이전트 생성 루프 내부에서 린트 피드백을 주입하되 파일 저장은 막지 않습니다. 흥미로운 차이는 기본 폰트 기준입니다. Impeccable은 Inter를 `overused-font`로 적발하지만 Open Design의 기본 패키지인 Neutral Modern은 제목과 본문 모두 Inter를 지정하며 `sans-display` 규칙은 시드가 세리프를 선언했을 때만 Inter 제목을 잡아냅니다.

**동일한 DESIGN.md 파일명을 쓰더라도 내부 스키마는 도구마다 다릅니다.** Impeccable은 상단 프런트매터 값을 허용 목록으로 파싱하고 Hallmark는 루트 `design.md` 존재 시 테마 추출을 생략하며 Open Design은 자연어 지침과 CSS 변수 파일을 이원화합니다. 복수 도구를 함께 운용하려면 문서 양식 통합이 선행되어야 합니다.

**Astryx와는 목표 산출물의 계층이 구분됩니다.** Astryx는 실제 배포용 React 컴포넌트 174개와 `doctor` 검증기로 프로덕션 코드를 직접 구성하는 반면, Open Design은 단일 HTML 시안 생성에 집중하고 이후 React 코드 변환은 Claude Code나 Cursor에 넘기도록 안내합니다.

**diagram-design과는 결과물 내부에 토큰값을 인라인 고정하는 방식이 유사합니다.** diagram-design이 HTML 내부에 hex 값을 직접 구워 넣어 브랜드 변경 시 재생성이 필요하듯 Open Design 역시 `:root` 변수 블록을 결과물 파일에 직접 복사하므로 이미 생성된 시안은 이후 디자인 시스템을 교체해도 자동 갱신되지 않는 것으로 추정됩니다.

## 실무 활용 아이디어

아래 네 가지는 문서와 코드 구조를 바탕으로 도출한 미실행 아이디어입니다.

### 사내 디자인 시스템의 DESIGN.md 및 tokens.css 규격화를 통한 시안 생성

레거시 화면 현대화 시 목표 디자인 규칙을 `manifest.json`, `DESIGN.md`, `tokens.css`, `USAGE.md` 구성으로 문서화해 에이전트가 지정 토큰만으로 시안을 조립하게 만드는 방식입니다. 특히 포커스 링, 섹션 간격, 모션 시간 등이 포함된 56개 공통 변수 목록은 사내 토큰 체계의 누락 항목을 점검하는 체크리스트로 유용하며 데스크톱 앱 없이 일반 코딩 에이전트에 직접 주입해도 그대로 작동합니다.

### 작업 저장소의 Claude Code에서 MCP로 확정 시안을 읽어 프로덕션 코드로 이관

시안 탐색은 Open Design에서 수행하고 실제 React 구현은 개발 저장소의 Claude Code에서 `get_artifact` 도구로 HTML과 토큰을 읽어 진행하는 역할 분담입니다. 마크업은 Astryx나 사내 UI 라이브러리 컴포넌트로 치환하고 스타일 토큰만 계승하면 되며, MCP 쓰기 및 삭제 도구가 열려 있으므로 에이전트 측 도구 허용 목록은 읽기 전용으로 제한하는 편이 안전합니다.

### 동일 HTML 산출물 대상 3종 AI 상투성 린터 교차 검증

Open Design의 16개 규칙 `lint-artifact.ts`와 Impeccable의 62개 탐지기, Hallmark의 105개 `sloplint`를 동일 페이지에 실행해 검출 교집합과 사각지대를 정량 비교하는 실험입니다. 단 `lint-artifact.ts`는 데몬 내부 모듈이므로 단독 CLI로 분리 호출하는 래퍼 작업이 먼저 필요합니다.

### 한국어 조판 규칙을 담은 전용 craft 마크다운 모듈 추가

스킬별로 필요한 craft 파일만 선택 결합하는 구조를 활용해 `craft/korean.md`를 신설하고 제목 어절 유지인 `word-break: keep-all`, 국문 웹폰트 폴백, 한영 혼용 행간 규칙을 정의해 전 템플릿에 주입하는 방안입니다. 앞서 Hallmark 검증 당시 확인했던 국문 제목 단어 중간 줄바꿈 문제를 생성 초기부터 예방할 수 있습니다.

## 검토 결론과 시작 전 확인 순서

Open Design은 자체 모델 에이전트를 개발하는 대신 기존 코딩 에이전트에 주입할 디자인 규격과 시각적 작업대를 체계화한 프로젝트입니다. 사전 질문 폼부터 계획 수립, 시드 템플릿 조립, 린트 및 비평, 미리보기까지의 전 과정이 마크다운과 프롬프트 코드로 공개되어 있어 에이전트 디자인 제어 설계의 참고 자료로 가치가 높습니다. Claude Code나 Codex를 주력으로 쓰며 기획자 및 디자이너와 빠르게 화면 시안을 주고받으려는 프런트엔드 개발자에게 적합하되, 무승인 실행 플래그와 대화 본문 텔레메트리 기본값을 감안해 첫 실행 설정과 작업 폴더 격리를 반드시 먼저 챙겨야 합니다.

앱을 설치하기 전에 저장소의 `design-systems/default`와 `craft/anti-ai-slop.md` 원문부터 먼저 읽어 보기를 권하며 MCP 연동 시에는 `--print` 옵션으로 등록 명령 구성을 사전 점검해야 합니다.

```
# 앱: https://github.com/nexu-io/open-design/releases 에서 DMG(macOS) 또는 exe(Windows)
# Claude Code에 MCP로 붙이기 전에 무엇을 바꿀지 보기만(README, 이번에 실행하지 않음)
od mcp install claude --print
```

## 부록: 확인 환경, 출처, 실행한 명령

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro. 데스크톱 앱, 데몬, CLI 미실행 |
| 분석 버전 | 커밋 `829d4c6386089cbbbcf18b85220a1848f8409a3c` (2026-12-01 07:40 UTC), `package.json` 0.27.3, 최신 릴리스 `open-design-v0.27.2` (2026-11-19) |
| 라이선스 및 스타 | Apache-2.0, 스타 110,516개, 포크 12,462개, 열린 이슈 1,493개 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/open-design`: blobless sparse 클론, 17개 경로, 파일 1,657개, 83MB. 전체 트리는 파일 14,312개, GitHub 기준 3,661,282KB |
| 폴더 밖에 남은 것 | 없음. 확인용 렌더링 및 변환 파일은 세션 임시 폴더에만 생성 후 정리했으며 uv의 playwright, pillow 캐시만 사용 |

이미지 출처 목록이며 `work/open-design/image-sources.txt`에도 동일하게 기록되어 있습니다.

- `01-home.jpg`: [docs/screenshots/product-tour/home-workspace-2026-09-30-220844.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots/product-tour/home-workspace-2026-09-30-220844.png), 공식 README Product tour, 저장소 Apache-2.0, 가로 1600px 리사이즈
- `02-question-form.jpg`, `03-direction-picker.jpg`, `04-todo-progress.jpg`: [docs/screenshots/0N-\*.png](https://github.com/nexu-io/open-design/tree/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots), 2026-04-28 초기 버전 화면, 저장소 Apache-2.0
- `05-preview.jpg`: [docs/screenshots/05-preview-iframe.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/screenshots/05-preview-iframe.png), 개인 경로가 노출된 좌측 대화창 영역 크롭
- `06-token-contract.png`: [docs/assets/design-system-2-backfill/data-comparison.png](https://github.com/nexu-io/open-design/blob/829d4c6386089cbbbcf18b85220a1848f8409a3c/docs/assets/design-system-2-backfill/data-comparison.png), 상단 690px 영역 발췌
- `07-diagram-brief-to-prototype.svg`, `08-diagram-claude-code.svg`: 소스 코드 분석 기반 Fieldbook 자체 제작 도식
- 제외한 이미지: 인물 일러스트 배경이 포함된 `studio-prototype-2026.webp` 및 상용 기업 로고가 크게 노출되는 디자인 시스템 프리뷰 화면

```
gh api repos/nexu-io/open-design                       # 메타데이터 (logs/01-repo-meta.txt)
gh api repos/nexu-io/open-design/releases/latest
git clone --depth 1 --filter=blob:none --sparse --no-checkout https://github.com/nexu-io/open-design repos/open-design
git sparse-checkout set --cone docs specs/current .claude-plugin templates craft
git sparse-checkout add apps/daemon/src packages/contracts/src design-systems/default design-systems/stripe \
  design-systems/_schema design-templates/web-prototype design-templates/dashboard \
  plugins/_official/scenarios/od-default plugins/_official/scenarios/od-next-strategy plugins/spec \
  apps/packaged packages/sidecar-proto                  # logs/02-sparse-clone.txt
gh api repos/nexu-io/open-design/contents/apps/web/src/state/config.ts?ref=829d4c6…
gh api repos/nexu-io/open-design/contents/plugins/open-design/.mcp.json?ref=829d4c6…
grep / awk / sed 로 코드 읽기                            # logs/03-mcp.txt, 04-lint-tokens-pipeline.txt, 05-storage-security.txt
```
