---
name: 2026-12-01-thinkrail
description: "원문 글: ThinkRail, 비결은 코드 옆 SPEC.md. ThinkRail은 JetBrains 인큐베이터의 에이전트 IDE예요. pi 코딩 에이전트를 프로세스 안에서 돌리고 작업마다 git worktree를 따로 나눠요. 프로젝트의 의도는 SPEC.md 그래프로 남기고요."
metadata:
  type: "article"
  title: "ThinkRail, 비결은 코드 옆 SPEC.md"
  date: "2026-12-01"
  repo: "JetBrains/thinkrail"
  tags: ["AI", "에이전트", "에이전트 스킬", "플랜 리뷰", "에이전트 메모리", "문서 정리"]
  reading_minutes: 29
  byline: "github.com/JetBrains/thinkrail 읽는 데 29분 v0.5.0 · 클론 9970369"
  human_page: "../../site/2026-12-01-thinkrail.html"
---

# ThinkRail, 비결은 코드 옆 SPEC.md

ThinkRail은 JetBrains 인큐베이터의 에이전트 IDE예요. pi 코딩 에이전트를 프로세스 안에서 돌리고 작업마다 git worktree를 따로 나눠요. 프로젝트의 의도는 SPEC.md 그래프로 남기고요.

## 요약

ThinkRail은 pi 코딩 에이전트를 품은 JetBrains 인큐베이터의 에이전트 IDE예요. 실행하지 않고 문서와 코드로만 읽어 보니, "쓸수록 나아진다"의 정체는 모델 학습이 아니라 코드 옆 `SPEC.md`와 스킬·확장 파일이었어요.

**판정: 조건부로 추천해요** pi를 이미 쓰거나 에이전트 여러 개를 worktree로 나눠 돌리며 설계 결정을 남기고 싶을 때 맞아요. Claude Code가 주력이라면 앱보다 스펙 그래프 규칙과 brainstorming 흐름부터 빌려 오는 편이 가벼워요. 설치도 실행도 하지 않았어요.

### 기능 하나가 지나가는 길 (문서 기준)

1. **스펙부터 찾기**: `spec_search`·`spec_graph`로 그 영역의 스펙을 먼저 찾고 코드는 그다음에 봐요.
2. **task-spec 열기**: git에 안 들어가는 `.thinkrail/context/`에 `draft` 상태로 열어요.
3. **인터뷰 두 번**: 제품·기술 인터뷰를 채팅 안 객관식 카드로 하고 답을 적어요.
4. **설계 승인 뒤 구현**: 승인 전 구현 금지는 스킬 문장이고, 막는 훅은 문서에 없어요.
5. **스펙 고치기**: `amending-specs.md`가 실제 diff로 스펙을 고치고 task-spec을 `done`으로 닫아요.

### 왜 읽어 봤나

에이전트와 일하다 보면 "엑셀 내려받기는 MANAGER만" 같은 결정이 채팅 속에 묻히곤 해요. 그러면 다음 세션의 에이전트가 그걸 다시 묻거나 다르게 구현하죠. ThinkRail의 제품 스펙은 이 문제를 "Intent evaporates"라고 적어 두었어요.

README 첫 줄은 "gets better every time you use it"이에요. 이 문장이 코드에서는 실제로 무엇을 뜻할까요? 그걸 확인하고 싶었어요. 다만 GUI 창을 여는 데스크톱 IDE인 데다 배포판은 첫 실행부터 사용 이벤트를 보내서 설치도 실행도 하지 않았어요. 레포를 얕게 클론해 README와 `SPEC.md`, 스킬, 코드를 읽었고 직접 돌린 건 GitHub API 조회와 파일 세기뿐이에요.

- 8,516 개: GitHub 스타, 2026-12-01 기준 (포크 545개, Apache-2.0)
- v0.5.0: 마지막 안정판, 2026-11-27
- 1.6.1: 레포가 라이브러리로 넣어 둔 pi 코딩 에이전트 버전

### pi를 품은 얇은 IDE

ThinkRail은 JetBrains GitHub 조직 아래 있는 인큐베이터 프로젝트예요. 엔진은 pi 하나뿐이라, 채팅 하나마다 pi 세션 하나를 프로세스 안에서 띄운다고 해요. README에 따르면 엔진 호스트와 React 웹 UI는 타입 붙은 프로토콜로만 이어져요. 그래서 데스크톱 앱으로도 브라우저로도 열 수 있고요.

제품 스펙의 원칙 한 줄이 성격을 잘 보여 줘요. "Influence by feeding, never by assembling", 곧 pi에게 프롬프트 맥락과 파일, 스킬, 확장을 먹이는 방식으로만 에이전트를 움직인다는 거죠.

*[그림] 공식 README 화면. 왼쪽부터 워크스페이스 목록, 에이전트 채팅, diff, 스펙 트리예요.*

### 스펙 그래프는 코드 옆 `SPEC.md`를 id로 이어요

마크다운 frontmatter에 `id`와 `type`이 있으면 스펙으로 쳐요. `parent`는 하나만 가리키며 코드 폴더 구조를 따라 트리를 이루고, 트리를 가로지르는 링크는 다른 스펙의 id로 적어요. 타입은 목표, 아키텍처, 모듈, 하위 모듈, 그리고 작업 하나를 위한 임시 문서 task-spec까지 다섯 가지예요.

에이전트는 `spec_*` 도구 8개로 그래프를 찾고 관리해요. 본문 산문은 어떤 spec 도구도 고치지 않고 pi의 평범한 편집 도구로 쓴대요. 검색은 임베딩 없이 단어로 순위를 매기는 BM25F라서, 한국어로 스펙을 쓰면 영어보다 약할 거예요. 이건 추정이고 확인하지 않았어요.

*[그림] 공식 README 화면. 오른쪽 Specs 도구에 스펙 그래프가 parent 트리로 펼쳐져 있어요.*

- 8 개: 에이전트가 그래프를 다루는 `spec_*` 도구
- 134 개: ThinkRail 레포 자신의 스펙 (클론 파일 세기)
- 13.6 / 328 KB: 그 스펙의 중앙값과 가장 큰 파일. "Keep specs lean"과 달리 커요

### 스펙·작업·코드를 잇는 건 스킬 문장이에요

기능이나 버그는 brainstorming 스킬로 들어가요. 스펙부터 찾고, task-spec을 열고, 제품과 기술 인터뷰를 채팅 안 객관식 카드로 진행하는 순서예요. 스킬에는 "Do not implement until the design is accepted"라고 적혀 있고요. 구현이 끝나면 실제 diff를 기준으로 스펙을 고치고 task-spec은 `done`으로 바꿔 둬요.

그럼 이 게이트는 어디에 걸려 있을까요? 워크플로 스펙은 "No runtime machinery — the system is skills-only"라고 적어요. 승인 전에 코드를 고치려 할 때 막아 주는 훅은 문서에서 찾지 못했어요. 모델이 스킬을 따르느냐에 달린 셈이죠. Fieldbook에서 직접 돌려 본 Plannotator와 나란히 놓으면 게이트를 거는 자리가 달라요.

*[그림] 스펙 트리는 커밋되어 남고 task-spec은 작업 동안만 git 밖에 있어요. 문서를 읽고 직접 그렸어요.*

**Plannotator (그 글에서 실행)**

- Claude Code 플랜 모드의 계획을 리뷰해요
- `PermissionRequest` 훅이 결정 JSON으로 막아요

**ThinkRail (문서 기준)**

- task-spec에서 스펙 트리로 이어져요
- 스킬 문장과 매 턴 규칙뿐, 막는 훅은 없어요

워크플로 스펙은 약점도 숨기지 않아요. 2단계 인터뷰와 스펙 고치기가 아직 "unverified by use"라고 적어 두었고, 설계를 섹션마다가 아니라 한꺼번에 승인한다는 점도 알려진 한계로 올려 뒀어요.

### 워크스페이스는 git worktree 하나예요

새 워크스페이스는 `~/.thinkrail/worktrees/` 아래에 생기는 git worktree예요. 그 안의 `.thinkrail/context/` 폴더에는 task-spec과 목업, 보고서가 모이는데 git에는 들어가지 않아요. 에이전트가 `start_workspace` 도구로 워크스페이스를 스스로 열 수도 있어요. 에이전트 스펙은 이 도구를 "no cap or confirmation"이라고 적고 있고요.

문서가 말하는 격리는 폴더와 브랜치 수준이에요. 에이전트의 셸 명령을 가두는 OS 수준 샌드박스는 문서에서도 코드에서도 찾지 못했어요. 대신 클론한 레포의 `.pi/` 설정과 스킬, MCP 서버는 프로젝트마다 신뢰를 준 뒤에만 읽는다고 해요.

*[그림] 워크스페이스 네 종류와 폴더 위치예요. 스펙과 README를 읽고 직접 그렸어요.*

### 확장은 세 층으로 붙어요

첫 층은 pi 자체라서 `~/.pi/agent`의 pi 패키지와 스킬을 그대로 읽어요. 둘째 층은 기본으로 묶인 확장 열 개인데, 그중 셋은 늘 들어가 있고 일곱은 Settings에서 끌 수 있어요. 셋째 층이 0.5.0에서 열린 설치형 확장이에요. npm 패키지 하나에 호스트 안에서 도는 server 절반과 채팅 카드를 그리는 web 절반이 같이 들어가요.

설치형 확장 스펙에는 "Installing is the consent."라는 문장이 있어요. 설치하면 추가 확인 창도 격리도 없이 곧장 로드된다는 뜻이에요. 앱 안의 Browse 목록도 npm 키워드로 자동으로 모은 것이라 README에 "not reviewed"라고 적혀 있고요. 에이전트가 확장을 직접 짜서 등록할 때도 확인 클릭은 없대요.

*[그림] 확장이 붙는 층과 설치 경로예요. 확장 스펙과 공식 가이드를 읽고 직접 그렸어요.*

### "쓸수록 나아진다"는 결국 파일이에요

웹사이트 스펙에 따르면 이 문구는 원래 "positioning test", 곧 시험해 본 홍보 문구였어요. 근거로 든 건 살아 있는 스펙, 다시 쓰는 스킬, 확장이고요. 코드를 뒤져 보니 하나가 더 있었는데, pi 세션 파일을 로컬에서 분석해 "로드된 적 없는 스킬" 같은 발견을 보여 주는 Insights예요. 네트워크도 LLM도 쓰지 않고 고치는 건 사람 몫이래요.

모델을 파인튜닝하거나 대화를 숨은 기억 저장소에 쌓는 장치는 없었어요. 나아지는 건 전부 레포의 `SPEC.md`, 스킬 폴더, 확장 폴더 같은 파일이에요. 사람이 직접 읽고 고칠 수 있는 대신 얼마나 나아지는지는 모델이 규칙을 지키느냐에 달려 있죠.

**로컬에 남는 것 (문서 기준)**

- 레포 안 `SPEC.md`는 커밋돼 팀과 공유돼요
- task-spec과 목업은 git 밖 `.thinkrail/context/`에
- pi 설정과 세션 파일은 `~/.pi/agent`에, pi CLI와 같이 써요

**밖으로 나가는 것 (문서 기준)**

- 프롬프트와 에이전트가 읽은 코드는 고른 모델 제공자로
- 기본 이벤트와 오류 보고는 PostHog로, 배포판에서는 늘 켜져 있어요
- 업데이트 확인은 6시간 주기로

코드로 확인한 것도 있어요. 소스에는 분석 키가 빈 값으로 들어 있고 릴리스 빌드에서만 채워져요. 그러니 소스로 빌드하면 아무것도 보내지 않아요.

### 읽어 보니

**좋은 점**

- 스펙 규칙이 작아 일반 pi로도 옮기기 쉬워요
- "unverified by use"처럼 약점을 그대로 적어요
- 레포의 `.pi`·MCP 서버는 신뢰를 준 뒤에만 읽어요

**아쉬운 점**

- 설계 승인·스펙 고치기는 스킬 문장뿐이에요
- 격리는 폴더·브랜치 수준이에요
- 스펙 검색이 단어 기반이라 한국어는 약할 거예요 (추정)

### 어디에 써먹을 수 있을까

- **이관 레포에 스펙 그래프 규칙만 들여올 때** [아이디어]: `AGENTS.md`에 SDD 섹션을 넣고 화면마다 스펙을 두면 숨은 결정이 문서로 남아요. Claude Code에는 `spec_*` 도구가 없어요.
- **화면 이관을 워크스페이스로 나눠 나란히 돌릴 때** [아이디어]: 화면 셋을 에이전트 셋에게 하나씩 맡기는 그림이에요. 격리가 폴더 수준이라 공용 디자인 토큰은 병합할 때 충돌이 나요.
- **팀의 PR 리뷰 스킬을 설계할 때** [아이디어]: `reviewing-a-pr`는 단계를 형제 문서로 나누고 반박에서 살아남은 지적만 올려요. 단계 나누기의 참고 예로 좋아요.

### 설치 전에 알아 둘 것

- [중간] 배포판은 첫 실행부터 기본 이벤트와 오류 보고를 PostHog EU로 보내고 끄는 설정이 없어요. `--no-analytics`는 추가 데이터만 꺼요.
- [중간] 설치형 확장은 설치가 곧 동의라 확인·격리 없이 바로 돌아요. Browse 목록도 리뷰되지 않아요.
- [중간] 첫 실행 때 Claude Code·Codex 등의 인증 파일을 읽어요. 스펙은 "suggests, never borrows"라고 적어요.
- [낮음] 설치 스크립트는 셸 설정 파일에 PATH 블록을 써요. 받아서 읽은 뒤 `--no-modify-path`를 붙이세요.

### 바로 시작하려면

문서 기준 명령이고 실행해 보지 않았어요. 스크립트를 먼저 읽고 PATH 줄은 쓰지 않게 해요.

```
# 문서 기준 명령, 실행하지 않았어요
curl -fsSL https://raw.githubusercontent.com/JetBrains/thinkrail/main/install.sh -o install.sh
less install.sh                      # 먼저 읽기: ~/.local/bin, ~/.config/thinkrail, 셸 rc 파일
bash install.sh --no-modify-path     # PATH 줄을 쓰지 않음
THINKRAIL_DATA_DIR=~/thinkrail-data ~/.local/bin/thinkrail --no-analytics ~/code/my-repo   # 추가 데이터만 끔
```

## 세 줄 요약

- ThinkRail은 `pi`를 프로세스 안에서 돌리는 얇은 호스트와 React 웹 UI로 이뤄진 도구라서 데스크톱 앱으로도 브라우저로도 열 수 있어요. 작업 공간은 `~/.thinkrail/worktrees/…` 아래 git worktree이고 프로젝트 지식은 코드 옆 `SPEC.md` 그래프와 `spec_*` 도구 8개로 다뤄요. 확장은 pi 패키지로도, API 1.0을 따르는 ThinkRail 확장으로도 붙일 수 있고요.
- "쓸수록 나아진다"는 모델 학습이나 숨은 기억 저장소가 아니라 레포와 설정에 남는 스펙·스킬·확장 파일을 가리켜요. 스펙을 먼저 읽고 작업 뒤에 고치게 하는 것도 스킬 문장과 매 턴 붙는 규칙일 뿐, 호스트가 막아 주지는 않아요. 프로젝트 스스로 "unverified by use"라고 적어 둔 단계도 있고요.
- 에이전트 여러 개를 나란히 돌리면서 설계 결정을 세션 너머까지 남기고 싶은 사람에게 맞아요. 다만 배포판은 기본 사용 이벤트와 오류 보고를 PostHog로 보내는데 이걸 끄는 설정이 없어요. 확장도 리뷰를 거치지 않고 이 컴퓨터에서 코드를 돌리니, 그 점까지 알고 시작하세요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> ThinkRail은 GUI 창을 여는 데스크톱 IDE라서 CLI로 띄워도 브라우저 창이 열려요. 에이전트 세션을 돌리려면 모델 제공자 키나 JetBrains AI 로그인도 있어야 하고요. 게다가 설치 스크립트는 셸 설정 파일 `~/.zshrc`에 PATH 줄을 쓰고 배포판은 첫 실행부터 사용 이벤트를 보내요. 그래서 설치도 실행도 하지 않았어요. 대신 레포를 얕게 클론해 README와 레포 안의 공식 블로그·문서(`apps/website/content`), `SPEC.md`, `SKILL.md`, 코드를 읽었어요. 직접 돌린 건 GitHub API 조회와 클론 안 파일 세기뿐이에요. 화면은 공식 README의 라이트 이미지 두 장, 그리고 제가 문서를 보고 그린 그림 세 장이에요.

Fieldbook에서는 비슷한 문제를 다른 각도에서 다룬 도구를 이미 둘 봤어요. [Plannotator](2026-12-01-plannotator.html)는 Claude Code의 계획에 사람이 브라우저에서 주석을 달고 승인하게 해 줘요. [Elephant-Goldfish Model(EGM)](2026-12-01-elephant-goldfish-model.html)은 맥락이 없는 새 서브에이전트에게 설계 명세를 리뷰시키는 쪽이고요. 둘 다 Claude Code에 붙여 쓰는 부품이에요. ThinkRail은 같은 고민을 아예 IDE 한 벌로 묶으려 해요. 작업마다 따로 떨어진 폴더를 주고 결정은 스펙 그래프에 남기며, 설계 인터뷰부터 PR까지는 워크플로 스킬로 이어 가요.

레거시 화면을 새 스택으로 옮기다 보면 "엑셀 내려받기는 MANAGER만" 같은 결정이 채팅 속에 묻히곤 해요. 그러면 다음 세션의 에이전트가 그걸 다시 묻거나 다르게 구현하죠. ThinkRail은 제품 스펙 `goal-and-requirements.md`에서 이 문제를 "Intent evaporates"라고 적어 두었어요. README 첫 줄은 "gets better every time you use it"이고요. 이 문장이 코드에서는 실제로 무엇을 뜻하는지 확인해 보고 싶었어요.

## pi를 품은 얇은 IDE예요

ThinkRail은 JetBrains GitHub 조직 아래 있는 인큐베이터 프로젝트예요. 레포는 2026-07-08에 생겼고 2026-12-01 기준으로 스타 8,516개에 포크 545개, 라이선스는 Apache-2.0이에요. 마지막 안정판은 2026-11-27에 나온 v0.5.0인데, 그 뒤 나흘 사이에 v0.6.0 나이틀리가 세 번 나왔어요.

엔진은 [pi](https://pi.dev/)예요. 레포가 `@earendil-works/pi-coding-agent` 1.6.1을 라이브러리로 넣어 두고 채팅 하나마다 pi 세션 하나를 프로세스 안에서 띄워요. README에 따르면 엔진 호스트와 GUI는 타입 붙은 프로토콜 `packages/contracts`로만 이어져요. 호스트는 `packages/server`의 `Bun.serve` HTTP+WS 서버이고 GUI는 `apps/web`의 React 19 + Zustand + Tailwind v4 앱이에요. 데스크톱 앱은 이 호스트를 Electrobun으로 감싼 거고요. `thinkrail` CLI로 띄우면 같은 호스트가 뜬 뒤 브라우저가 열리는데, 기본 포트는 24242, 호스트는 `localhost`예요.

제품 스펙의 원칙 두 줄을 보면 이 도구의 성격이 잡혀요. 하나는 "pi is the only engine"이에요. 그래서 두 번째 런타임도 `claude-agent-sdk`도 두지 않아요. 다른 하나는 "Influence by feeding, never by assembling"이라, 기능은 pi에게 프롬프트 맥락·파일·스킬·확장을 먹이는 방식으로만 에이전트를 움직여요. pi 설정 폴더 `~/.pi/agent`도 pi CLI와 같이 쓰니까 터미널에서 하던 세션을 ThinkRail에서 이어 갈 수도 있대요.

*[그림] 왼쪽부터 격리된 워크스페이스 목록, 그 워크스페이스의 에이전트 채팅, 에이전트가 낸 변경(diff), 스펙 트리예요. 위쪽에는 브랜치 workspace-3이 origin/main에서 갈라져 나왔다고 표시돼 있어요. 출처: ThinkRail 공식 README (workbench-light.png)*

## 문서와 코드로 살펴봤어요

읽기 전에 질문을 다섯 개 정했어요. 스펙 그래프가 무엇이고 스펙·작업·코드가 어떻게 이어지는지, 워크스페이스는 어떻게 격리되는지, 확장은 어떻게 붙는지, "쓸수록 나아진다"는 게 무엇인지, 그리고 무엇이 로컬에 남고 무엇이 밖으로 나가는지예요. ThinkRail 레포 자체가 스펙을 먼저 쓰는 프로젝트라서 모듈마다 있는 `SPEC.md`를 설계 문서처럼 읽을 수 있었어요. 경로는 모두 클론 `9970369` 기준이에요.

### 스펙 그래프는 코드 옆 SPEC.md를 id로 이어요

스펙 그래프는 `packages/spec-graph`에 있는 pi 확장 `pi-spec-graph`가 맡아요. 마크다운 frontmatter에 `id`와 `type`이 있으면 스펙으로 쳐요. 필수 필드는 여기에 `title`을 더한 세 개고요. `parent`는 하나만 가리키며 코드 폴더 구조를 따라 트리를 이뤄요. 트리를 가로지르는 링크로는 `depends-on`, `references`, `implements`가 있는데 모두 다른 스펙의 `id`를 적어요.

ThinkRail 레포에 있는 스펙 하나를 열어 보면 이렇게 생겼어요.

```
# packages/server/src/workspaces/SPEC.md 맨 위 (파일 내용 그대로)
---
id: submodule-server-workspaces
type: submodule-design
status: active
title: workspaces — git worktrees
parent: module-server
depends-on: [module-contracts]
tags: [public-surface-checked]
---
```

타입은 다섯 가지예요. 그래프의 뿌리가 되는 `goal-and-requirements`, 시스템 전체를 다루는 `architecture-design`, 패키지 단위의 `module-design`, 그 안 폴더 단위의 `submodule-design`, 그리고 작업 하나를 위한 임시 문서 `task-spec`이 있어요. `status`는 `draft`로 시작해 `active`가 돼요. 그다음 코드와 어긋나면 `stale`, 일이 끝나면 `done`이나 `deprecated`로 바뀌고요.

에이전트는 도구 8개로 그래프를 다뤄요. 읽기용은 넷이에요. 질문에 답하는 섹션을 찾는 `spec_search`, `spec_grep`, frontmatter와 풀린 링크·경로만 돌려주는 `spec_get`, 하위 트리·조상·이웃 일부를 보여 주는 `spec_graph`예요. 관리용은 `spec_create`, frontmatter만 고치는 `spec_update`, `spec_delete`, 그리고 끊긴 링크·중복 id·parent 순환을 잡는 `spec_validate`고요. 본문 산문은 어떤 spec 도구도 고치지 않아요. 본문은 pi의 평범한 `read`·`write`·`edit`로 써요.

여기에 더해 확장은 매 턴 `before_agent_start` 때 시스템 프롬프트에 `<pi-spec-graph>` 섹션으로 규칙 한 덩어리를 붙여요. 문구는 `packages/spec-graph/index.ts`에 그대로 들어 있어요.

```
Specs are this project's ground truth.
- Consult the relevant spec when work is governed by or may alter a documented boundary, contract, invariant, behavior, or architecture decision; localized work need not read unrelated specs.
- spec_search finds the governing sections by words; spec_grep matches an exact pattern.
- Treat applicable decisions and contracts as authoritative; reconcile contradictions instead of diverging.
- When a change alters a boundary, contract, invariant, or decision, update the owning spec as part of that change.
```

색인은 따로 저장해 두지 않고 읽을 때마다 파일시스템에서 다시 맞춰요. 이때 `.claude`, `.superpowers`, `.gsd`처럼 다른 도구가 쓰는 폴더는 건너뛰는데, 그 안의 계획 파일도 비슷한 frontmatter를 달고 있기 때문이래요.

`packages/spec-graph/core/SPEC.md`에 따르면 `spec_search`는 임베딩 없이 단어로 순위를 매겨요. 방식은 BM25F이고 제목과 id에 3배, 제목 경로에 2배, 본문에 1배 가중치를 줘요. 영어는 `renaming`과 `rename`처럼 어형을 맞춰 주지만 비ASCII 단어는 어간 처리를 하지 않아요. 단어가 겹치지 않는 바꿔 말하기나 다른 언어는 에이전트가 표현을 바꿔 다시 찾을 일이라고 해요. 검색 팔레트의 `#` 질문도 같은 엔진을 쓰고요. (추정) 스펙을 한국어로 쓰면 조사가 붙은 어절이 그대로 색인될 테니 한국어 스펙 검색은 영어보다 약할 거예요. 이 부분은 확인하지 않았어요.

*[그림] 오른쪽 Specs 도구에 스펙 그래프가 parent 트리로 펼쳐져 있어요. 가운데에는 제품 스펙 goal-and-requirements.md가 읽기 전용으로 열려 있고요. 출처: ThinkRail 공식 README (specs-light.png)*

ThinkRail 레포가 이 방식을 얼마나 쓰는지도 세어 봤어요. 앱을 실행한 건 아니고 클론 안의 파일을 센 거예요.

*실행 결과*

```
$ find . -name SPEC.md -not -path "*/node_modules/*" | wc -l
     129
$ grep -h "^type:" over all SPEC.md | sort | uniq -c
  39 type: module-design
  90 type: submodule-design
$ find . -name SPEC.md … | xargs -0 wc -c | tail -1
 3435633 total
$ largest SPEC.md files (bytes)
  328274 ./apps/web/src/panels/SPEC.md
  225438 ./apps/web/src/chat/SPEC.md
  200452 ./packages/server/src/agent/SPEC.md
…
$ median SPEC.md size
13607
```

루트에 있는 스펙 문서 5개(`goal-and-requirements.md`, `architecture.md` 등)까지 더하면 스펙은 134개예요. 눈에 띈 건 크기였어요. spec-graph 스킬은 "Keep specs lean"이라며 코드를 다시 옮겨 적지 말라고 하는데, 정작 이 레포의 중앙값은 13.6KB이고 가장 큰 파일은 328KB예요. 검색이 섹션 단위라서 버티는 것으로 보여요. (추정) 다만 "가장 가까운 SPEC.md를 읽으라"는 지시대로 200KB짜리 파일을 통째로 읽으면 맥락이 크게 들 거예요.

### 스펙·작업·코드는 brainstorming 스킬이 이어요

스펙과 코드를 어떤 순서로 잇는지는 또 다른 번들 확장 `pi-thinkrail-workflow`의 스킬에 담겨 있어요. 이 확장도 매 턴 규칙을 붙이는데, 새 작업이 기능 추가나 동작 변경, 버그 수정이면 라우터 스킬 `choosing-a-workflow`로 보내요. 프로젝트 첫 설정은 `setting-up-a-project`로, PR 작업은 `shipping-a-pr`나 `reviewing-a-pr`로 가고요. 오타나 문서만 고치는 일이라면 워크플로 없이 바로 해요.

*[그림] 스펙 트리는 커밋되어 오래 남지만 task-spec은 한 작업 동안만 git 밖에 머물러요. 아래 줄은 brainstorming 스킬의 단계예요. 그림: Fieldbook 직접 그림(공식 SKILL.md·SPEC.md를 읽고 그림)*

기능이나 버그는 `brainstorming` 스킬로 들어가요. 먼저 `spec_search`·`spec_graph`로 그 영역을 다스리는 스펙부터 찾은 다음에 코드를 봐요. 그리고 `spec_create`로 `.thinkrail/context/TASK-<slug>.md`에 task-spec을 여는데, `parent`는 가장 가까운 모듈 스펙이고 `status`는 `draft`예요. 그다음 제품 인터뷰(무엇을, 누구를 위해, 빈·오류 상태, 완료 기준)와 기술 인터뷰(남은 결정, 버린 대안)를 채팅 안 객관식 카드 `ask_user_question`으로 진행해요. 답은 Product와 Design 섹션에 적고요.

스킬은 "Do not implement until the design is accepted"라고 적어 두었어요. "Red flags — stop" 목록에도 "설계가 승인되기 전에 소스 코드를 고치고 있다"가 들어 있고요. 구현이 끝나면 `amending-specs.md`가 넘겨받아요. 실제 diff를 기준으로 목표 → 아키텍처 → 모듈 순서로 스펙을 고치는데, 이때 수정 목록을 사용자에게 따로 승인받지는 않아요. 마지막으로 `spec_validate`를 돌리고 task-spec은 지우는 대신 `status: done`으로 바꿔 둬요. done이 된 task-spec은 검색에서는 빠지지만 Artifacts 도구에는 남아요.

그럼 이 게이트들은 어디에 걸려 있을까요? 워크플로 시스템 스펙 `skills/SPEC.md`는 "No runtime machinery — the system is skills-only"라고 적어요. 승인 전에 코드를 고치려 할 때 막아 주는 훅 같은 장치는 문서에서 찾지 못했어요. 모델이 스킬을 따르느냐에 달린 셈이죠. 같은 스펙의 스킬 표는 현재 상태도 솔직하게 적어 둬요. brainstorming의 진입 경로는 라우팅 테스트로 확인했지만 "the two-phase interview and self-driven amendment are unverified by use"래요. "실제 요청이 스킬을 지나가는 걸 봐야 완료"라는 규칙 14는 지금 보류 중이에요. 설계를 섹션마다가 아니라 한꺼번에 승인한다는 점도 알려진 한계로 올라 있고요.

마침 레포에 실제 task-spec이 하나 커밋되어 있어서 생김새를 볼 수 있었어요.

```
# .thinkrail/context/TASK-1179-conflation.md 맨 위 (파일 내용 그대로)
---
id: task-1179-conflation
type: task-spec
title: "#1179 E′: skip intermediate stream snapshots for a backpressured socket, resend the last one on drain"
status: draft
parent: submodule-server-host
---
```

본문은 Request, "Product (decided by the user)", "Draft design (to review)" 순서인데, 설계 초안에는 고칠 파일과 줄 위치까지 적혀 있어요. 그런데 문서대로라면 이 폴더는 커밋되지 않아야 해요. (추정) 본문에 `/tmp/trpi-1179` worktree가 나오는 걸 보면, 그 장치가 없는 폴더에서 작성된 뒤 커밋된 것으로 보여요.

스펙이 아직 없는 기존 코드베이스라면 `importing-a-codebase` 스킬이 첫 그래프를 잡아 줘요. `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*` 같은 에이전트 지침 파일을 먼저 읽은 다음 README, 매니페스트, 코드 순으로 훑어요. 사람에게는 파일로 알 수 없는 것만 묻고 추정한 내용에는 확인 안 됨 표시를 달아 두고요.

### 워크스페이스는 git worktree 하나예요

*[그림] 워크스페이스 네 종류와 폴더 위치예요. 그림: Fieldbook 직접 그림(packages/server/src/workspaces/SPEC.md와 README를 읽고 그림)*

ThinkRail이 새로 여는 워크스페이스는 `~/.thinkrail/worktrees/<project-slug>/<branch>`에 생기는 git worktree예요. 브랜치와 폴더를 `git worktree add --no-checkout -b`로 먼저 잡은 다음 checkout은 따로 돌려서 진행률을 보여 줘요. 새 브랜치에는 `--no-track`을 붙이는데, 그러지 않으면 워크스페이스 터미널에서 `git push`가 기준 브랜치로 가 버리기 때문이래요. 중간에 실패하면 자기가 만든 것만 지우고요.

새 worktree 안에는 `.thinkrail/context/` 폴더를 두고 `*` 한 줄짜리 `.gitignore`를 넣어요. task-spec이나 목업, 보고서, 첨부 파일이 모이는 곳이에요. git에는 들어가지 않지만 spec 도구는 이 폴더를 읽고요. 0.5.0 블로그에 따르면 에이전트가 지운 산출물도 Artifacts 도구에서 되살릴 수 있어요.

워크스페이스는 이 밖에도 세 종류가 더 있어요. 프로젝트마다 하나씩 있는 Default 워크스페이스는 프로젝트 폴더 그 자체인데, 제품 스펙은 이걸 "명시적 선택이지 기본이 아니다"라고 적어 둬요. 이미 있던 worktree는 그 자리에서 등록만 해요(`kind: "external"`). 프로젝트 없이 여는 채팅은 `~/.thinkrail/chats/<날짜>-<id>` 아래 git 없는 폴더에서 돌고요. 일이 끝난 워크스페이스는 PR이 병합·종료되거나 일주일 동안 조용하면 Settled 선반으로 옮겨 가요.

워크스페이스는 에이전트가 스스로 열 수도 있어요. 채팅에서 "옆 워크스페이스에서 해 줘"라고 하면 에이전트가 `start_workspace` 도구로 열린 프로젝트 어디에든 워크스페이스와 채팅을 띄워요. 에이전트 스펙 `packages/server/src/agent/SPEC.md`는 이 도구를 "no cap or confirmation"이라고 적고 있어요. 개수 제한도 확인도 없다는 말이죠. 확인을 받는 건 아직 없는 레포를 클론하는 `open_project`뿐인데, 이때는 Clone · Deny 중에 고르게 해요.

그럼 격리는 어디까지일까요? 문서가 말하는 격리는 폴더와 브랜치 수준이에요. 에이전트는 원래 체크아웃을 건드리지 않고 main은 병합 전까지 깨끗하게 남아요. HTML 미리보기에 브라우저 CSP 샌드박스를 거는 것 말고는, 에이전트의 셸 명령을 가두는 OS 수준 샌드박스를 문서에서도 코드에서도 찾지 못했어요. (추정) 그러니 워크스페이스 안의 에이전트도 사용자 권한으로 워크스페이스 밖 파일에 닿을 수 있어요.

대신 레포가 에이전트에게 무언가를 몰래 밀어 넣는 길은 막아 뒀어요. 클론한 레포의 `.pi/` 설정·확장·스킬·서브에이전트 정의, 커밋된 스킬, 레포가 정의한 MCP 서버는 프로젝트마다 신뢰를 준 뒤에만 읽어요. 레포의 MCP 서버는 항목마다 따로 승인해야 하는데 항목이 바뀌면 승인이 풀려요. MCP 호출 가운데 서버가 읽기 전용이라고 표시하지 않은 것은 채팅에서 확인을 받고요. 레포의 서브에이전트 정의로 내장 이름을 덮어쓸 수도 없어요. 서브에이전트 스펙은 이게 "repo ships `Explore.md`" 공격을 막으려는 장치라고 적어요.

### 확장은 세 층으로 붙어요

*[그림] 확장이 붙는 층과 설치 경로예요. 그림: Fieldbook 직접 그림(thinkrail-extensions/SPEC.md, 설치 확장 스펙, 공식 확장 가이드를 읽고 그림)*

첫 층은 pi 자체예요. `~/.pi/agent`에 있는 pi 패키지와 스킬, `mcp.json`을 그대로 읽어요. Settings에서는 npm·git·폴더에서 pi 패키지를 받아 사용자 단위나 레포 단위로 설치할 수 있는데, 레포 단위 패키지는 프로젝트를 신뢰한 뒤에야 읽어요. 둘째 층은 번들 확장이에요. `packages/server/src/extensions/registry.ts`를 보면 `pi-spec-graph`, `pi-thinkrail-workflow`, `pi-todos`는 늘 들어가 있어요. `visualize`, `web-access` 같은 일곱 개는 Settings에서 하나씩 끌 수 있고요.

셋째 층은 0.5.0에서 열린 설치형 ThinkRail 확장이에요. npm 패키지 하나에 server 절반과 web 절반이 같이 들어가요. server 절반은 호스트 프로세스 안에서 돌면서 에이전트 도구와 스킬, on/off 설정, 사람의 답을 기다리는 도구를 더해요. web 절반은 미리 빌드한 ESM 파일인데, 그 도구 호출을 채팅 카드로 그려 주죠. 공식 예제 Palette의 `package.json`은 이렇게 선언해요.

```
// extension-examples/palette/package.json 일부
"keywords": ["thinkrail-extension", …],
"thinkrail": {
  "api": "1.0",
  "server": "./server/index.ts",
  "web": "./dist/web.js",
  "styles": "./dist/web.css",
  "title": "Palette"
}
```

설치 목록은 `~/.thinkrail/extensions.json`에 있어요. 호스트가 이 파일을 감시하다가 `extensions/installs/<id>/` 아래 버전마다 따로 설치해요. 도구 이름이 겹치면 호스트 쪽 도구가 이기고요.

설치형 확장 스펙에는 보안 쪽 결정이 또렷하게 적혀 있어요. 바로 "Installing is the consent."라는 문장이에요. 그래서 설치하면 추가 확인 창도 격리도 없이 곧장 로드돼요. server 절반은 어차피 무엇이든 실행할 수 있으니 확인 창을 하나 더 둔다고 보호가 되지는 않는다는 논리죠. 범위가 사용자 전역뿐이라서 레포가 확장을 끌고 들어올 수는 없어요. 앱 안의 Browse는 npm에서 `thinkrail-extension` 키워드를 단 패키지를 자동으로 모은 목록이에요. README에도 "not reviewed"라고 적혀 있고요.

확장을 에이전트가 직접 짤 수도 있어요. 호스트 스킬 `making-thinkrail-extensions`를 따라 `~/thinkrail-extensions/<slug>/`에 확장을 쓰고 빌드한 다음 `scripts/extensions.mjs add`로 `extensions.json`에 등록하는 식이에요. 이때도 확인 클릭은 없어요. 문서에 "The agent may install what it writes … with no confirmation click: the user asked for it"이라고 적혀 있거든요.

### "쓸수록 나아진다"는 무엇을 말하나

이 문구는 출처부터 재미있었어요. 웹사이트 스펙 `apps/website/src/vibecoding/SPEC.md`에 따르면 `/agentic-ide/` 페이지에서 기본 문구 "Vibe code without losing control." 대신 시험해 본 "positioning test"였거든요. 근거로는 living specs, reusable skills, upcoming extensions를 들어요. 그 페이지의 데모 채팅도 이렇게 답하고요. "Decisions land in living specs I check before touching code, and workflows I repeat become skills. Extensions are next."

코드를 뒤져 보니 이 셋 말고 하나가 더 있었어요.

- **살아 있는 스펙.** 매 턴 붙는 규칙과 brainstorming·amending-specs 스킬이 "고치기 전에 읽고, 바꾼 뒤 고친다"를 시켜요. 앞에서 봤듯이 문장으로 시킬 뿐 강제하지는 않아요.
- **다시 쓰는 스킬.** pi 스킬, 프로젝트 스킬, 번들 스킬을 읽고 설정을 켜면 `~/.claude`, `~/.codex`, `~/.copilot`, `~/.gemini`와 Claude Code 플러그인의 스킬까지 읽어요. 이 설정은 기본값이 꺼짐이에요. 스킬이 많으면 목록을 맥락 창의 2%인 4K~8K 토큰 안으로 줄이고 나머지는 `skill_search`로 찾게 해요. 다른 에이전트의 스킬을 들였더니 한 컴퓨터가 요청마다 스킬 1,395개, 약 165K 토큰을 보냈던 일이 계기였대요. 다만 "반복한 워크플로가 스킬이 된다"를 자동으로 해 주는 장치는 찾지 못했어요(추정). 스킬을 쓰는 스킬 `writing-workflow-skills`는 ThinkRail 레포 안에서만 동작하도록 막혀 있고요.
- **확장.** 0.5.0부터는 에이전트가 확장을 직접 쓰고 설치할 수 있어요. 그런데 `/agentic-ide/` 페이지의 확장 카드는 아직 "coming soon"이에요. 시험용 문구가 README를 늦게 따라온 것으로 보여요(추정).
- **Insights.** `~/.pi/agent/sessions`에 있는 pi 세션 파일을 로컬에서 분석해 "로드된 적 없는 스킬"이나 "계속 실패하는 명령" 같은 규칙 기반 발견을 보여 줘요. 네트워크도 LLM도 쓰지 않아요. 고치는 건 사람 몫이고요("nothing is applied for you").

모델을 파인튜닝하거나 대화를 숨은 기억 저장소에 쌓는 장치는 없었어요. "feeding" 원칙대로, 나아지는 건 전부 레포의 `SPEC.md`, 스킬 폴더, 확장 폴더, 설정 같은 파일이에요. 사람이 직접 읽고 고칠 수 있는 대신 얼마나 나아지는지는 모델이 규칙을 지키느냐에 달려 있죠. 위키의 [에이전트 메모리](../wiki/entities/agent-memory.md) 분류로 보면 훅으로 대화를 자동 기록하는 agentmemory보다는, 결정을 문서로 남기고 문서 검색으로 꺼내 쓰는 쪽에 가까워요.

### 로컬에 남는 것과 밖으로 나가는 것

README의 "Analytics & privacy" 절과 analytics·persistence·auth 모듈 스펙, 그리고 코드에 박힌 바깥 주소를 서로 맞춰 봤어요. 먼저 로컬에 남는 것부터 볼게요.

| 위치 | 무엇 | 메모 |
| --- | --- | --- |
| `~/.thinkrail/` | 앱 상태(프로젝트·워크스페이스·채팅 목록, 터미널 기록, 환경 설정, 설치 ID), `worktrees/`, `chats/`, `extensions/`, 테마·폰트·언어 파일 | `THINKRAIL_DATA_DIR`로 옮길 수 있어요. 스펙에 따르면 새로 쓰는 JSON은 소유자만 읽을 수 있는 0600 권한으로 저장해요. 셸 출력이 담긴 `terminals.json`도 여기 있어요 |
| `~/.thinkrail/logs/crash.log` | 치명적 오류의 오류 문구와 스택 | 흔한 자격 증명 형식은 가리고 64KiB까지만 남겨요. 전송하지는 않지만 프로젝트 텍스트가 섞일 수 있대요 |
| `~/.pi/agent/` | pi 설정, 모델 목록(`models.json`), `mcp.json`, 세션 파일 | pi CLI와 같이 써요. Insights가 여기 세션을 읽어요 |
| 레포 안 `SPEC.md`들 | 스펙 그래프 | 커밋돼요. 팀과 공유되는 부분이에요 |
| `<worktree>/.thinkrail/context/` | task-spec, 목업·보고서, 첨부 파일(파일당 100MB까지) | git에 안 들어가요. 워크스페이스를 지우면 같이 사라질 수 있어요(추정) |
| `~/thinkrail/`, `~/thinkrail-extensions/` | 새 프로젝트·클론의 기본 위치, 에이전트가 만든 확장 | 앞의 것은 Settings → Workspaces에서 바꿔요 |
| `~/.local/bin/thinkrail`, `~/.config/thinkrail/install.json` | CLI 설치 스크립트가 두는 것 | 셸 설정 파일(`~/.zshrc` 등)에 PATH 블록도 써요. `--no-modify-path`로 막아요 |

이번엔 밖으로 나가는 쪽이에요. 모델 호출만 빼면 코드에 박힌 바깥 주소는 많지 않았어요.

| 어디로 | 무엇이 | 언제, 끌 수 있나 |
| --- | --- | --- |
| 고른 모델 제공자 | 프롬프트, 에이전트가 읽은 코드·파일, 이미지 첨부 | 대화할 때마다. pi 인증, JetBrains AI(`central` CLI), 사내 게이트웨이나 로컬 모델(OpenAI 호환) 중 골라요 |
| `eu.i.posthog.com` | 기본 이벤트(`app_installed`, `app_started`, `chat_started`, `message_sent`, `provider_login`, 제공자·모델·인증 방식 포함)와 오류 보고(오류 종류·코드, ThinkRail 코드 안 위치). 무작위 설치 ID에 묶여요 | 배포판에서는 늘 켜져 있어요. README에도 스펙에도 끄는 설정이 없고 `--no-analytics`와 `THINKRAIL_NO_ANALYTICS`는 추가 데이터만 꺼요 |
| `eu.i.posthog.com` | 추가 사용 데이터(실행 결과, 계획·리뷰·PR 동작 같은 정해진 값) | Settings → Privacy의 "Share additional usage data". 스펙에 따르면 첫 실행 창이 뜰 때 Done을 누르기 전부터 켜진 상태로 저장돼요 |
| `thinkrail.ai` | 추가 데이터가 켜져 있으면 설치와 웹사이트 방문을 잇는 블로그 열기 한 번(README), Browse를 열면 확장 목록 `catalog.json` | 앞의 것은 추가 데이터 설정을 따라요. 뒤의 것은 호스트 IP만 간대요 |
| `api.github.com`, `raw.githubusercontent.com` | 업데이트 확인(CLI·데스크톱 모두 6시간 주기), `thinkrail update` 때 설치 스크립트, 레포 스타 수 조회 | CLI는 설치 스크립트가 둔 위치의 배포판만 확인해요. 소스·개발 빌드는 확인하지 않아요 |
| 웹 | 에이전트의 `web_search`, `fetch_content`(번들 확장 web-access) | 에이전트가 부를 때. Jina Reader 같은 외부 추출 서비스는 `web-search.json`에서 켜야 써요. 확장을 꺼서 막아요 |
| `huggingface.co`, `central-cli.labs.jb.gg` | 음성 입력 모델(NVIDIA Nemotron), JetBrains AI용 `central` CLI | 사용자가 시작할 때만(문서) |

코드로 확인한 것도 두 가지 있어요. 하나는 분석 키예요. `packages/shared/src/version.ts`를 보면 소스에는 `posthogProjectKey = ""`로 비어 있고 릴리스 빌드에서만 GitHub Action이 키를 채워 넣어요. 그러니 소스로 빌드하면 아무것도 보내지 않아요. 다른 하나는 `analytics/mute.ts`인데, 키가 있어도 `CI`가 있거나 `NODE_ENV=test`이면 보내지 않아요. 이건 사용자용으로 문서화된 끄기 방법은 아니에요.

다른 에이전트의 인증 파일도 읽어요. auth 스펙에 따르면 첫 실행 때 "이미 로그인된 구독"을 추천하려고 Claude Code의 `~/.claude/.credentials.json`과 `~/.claude.json`, Codex의 `~/.codex/auth.json`, Copilot·Kimi·Grok 설정 파일을 읽는대요. `~/.claude.json`은 프로젝트별 기록이 쌓여 있어서 32MiB까지 읽고요. 스펙은 "suggests, never borrows"라면서 값은 함수 밖으로 나가지 않고 OS 키체인도 건드리지 않는다고 적어요. 실제 로그인은 pi의 흐름으로 따로 해요.

## Plannotator·EGM·Claude Code와 견주면

Fieldbook에서 다룬 세 가지와 나란히 놓아 봤어요. Plannotator와 EGM 칸은 각 글에서 직접 돌려 본 결과인 반면 ThinkRail 칸은 이번에 문서와 코드로만 본 내용이에요. Claude Code 칸에는 위키의 [claude-code](../wiki/entities/claude-code.md) 노드에 모인 사실을 옮겼고요.

|  | Plannotator | EGM | Claude Code | ThinkRail |
| --- | --- | --- | --- | --- |
| 무엇 | 계획·diff를 브라우저에서 주석 다는 리뷰 도구 | 명세 리뷰용 스킬·페르소나 묶음(마크다운만) | 호스트 코딩 에이전트 | pi를 품은 IDE |
| 계획·설계가 사는 곳 | Claude Code 플랜 모드의 계획(훅 입력 `tool_input.plan`) | 설계 문서(`design_draft.md` 등) | 플랜 모드, `CLAUDE.md` | task-spec(`.thinkrail/context/`)에서 스펙 트리로 |
| 사람 승인을 거는 곳 | `PermissionRequest` 훅이 결정 JSON을 돌려줘서 막음 | 사람이 트레이드오프를 정하고 승인(스킬 지시) | 훅, 권한 모드 | 스킬 문장과 매 턴 규칙. 막는 훅은 문서에 없음 |
| 리뷰어 | 사람 | 대화 없는 새 서브에이전트(Claude 어댑터 `omitClaudeMd: true`) | 서브에이전트 | 사람의 diff 코멘트, 그리고 계획 단계마다 독립 리뷰어 서브에이전트(기본 꺼짐) |
| 끝난 뒤 남는 것 | 사람이 본 계획 전문이 결정 JSON(`updatedInput.plan`)에 실려 에이전트로 돌아감 | 설계 문서, drift-report로 코드와 비교(문서) | 세션 파일 | 고친 스펙, done이 된 task-spec |

**Plannotator와는 게이트를 거는 자리가 달라요.** Plannotator는 Claude Code가 플랜 모드를 나가려는 순간을 `PermissionRequest` 훅으로 가로채요. 그 글에서는 훅 결정 JSON까지 직접 확인했고요. ThinkRail은 같은 약속을 스킬 문장으로 해요. diff 줄에 코멘트를 달아 에이전트에게 구조화된 맥락으로 보내는 기능은 둘이 비슷한데, ThinkRail에서는 IDE 안의 Review 탭이 그 일을 해요. 다만 ThinkRail은 Claude Code의 플랜 모드를 쓰지 않으니 Plannotator를 그대로 붙일 자리는 없어요(추정).

**EGM과는 리뷰어에게 무엇을 보여 주느냐가 달라요.** EGM의 Goldfish는 설계를 쓴 대화를 모르는 리뷰어예요. Claude 어댑터에서는 `CLAUDE.md`까지 빼죠. ThinkRail에도 계획 단계 리뷰어가 있어요. 기본으로 꺼져 있는 `agentReviewEnabled` 설정인데, 일한 에이전트와 분리된 서브에이전트라는 점은 같아요. 다만 일부러 `contextFiles: true`와 spec 도구를 줘서 레포 지침과 스펙의 불변식에 비춰 검사하게 해요. 답은 JSON 판정으로 받고 형식이 틀리면 승인이 아니라 실패로 처리해요("Model output is untrusted"). ThinkRail의 일반 서브에이전트는 반대로 기본이 좁아요. 부모 대화를 물려받지 않고 프로젝트 지침 `AGENTS.md`도 정의에서 켤 때만 받아요. EGM 글에서 Claude Code general-purpose 서브에이전트가 부모 대화는 몰랐어도 `CLAUDE.md`는 받았던 것과 견줘 볼 만해요(ThinkRail 쪽은 확인 안 함). 또 EGM의 `egm-draft`는 섹션마다 사람 확인을 받는다고 문서에 적혀 있는데, ThinkRail은 설계를 한꺼번에 승인하는 걸 알려진 한계로 적어 뒀어요.

**Claude Code와는 엔진을 섞지 않아요.** ThinkRail은 Claude Code를 띄우지 않고 `claude-agent-sdk`도 쓰지 않아요. Claude 모델은 pi의 제공자로 쓰는데, README 그림의 모델 선택기에도 Claude Sonnet 4.5가 보여요. 그래도 닿는 곳은 여럿이에요. 설정을 켜면 `~/.claude`와 Claude Code 플러그인의 스킬을 읽고 첫 실행 때는 Claude Code 인증 파일로 로그인 여부를 짐작해요. 스킬 목록 예산과, 압축 뒤에 스킬을 다시 붙이는 `skillCarryover`는 Claude Code를 본떴다고 적혀 있고요. Codex도 마찬가지예요. `~/.codex` 스킬과 `~/.codex/auth.json`을 읽고 2% 예산은 Codex를 참고했대요.

(아이디어) 셋을 섞는다면 ThinkRail brainstorming의 7단계 직전에 task-spec을 EGM Goldfish에게 한 번 보여 주는 게 자연스러워 보여요. task-spec은 파일이라 넘기기 쉽고 EGM은 리뷰어를 마크다운 지시로만 띄우니까 pi에서도 흉내 낼 수 있을 거예요. 직접 해 보지는 않았어요.

## 읽어 보니

### 좋았던 점

- 스펙 규칙이 작아서 다른 곳으로 옮기기 쉬워요. frontmatter 필드 몇 개와 타입 다섯 개가 전부거든요. `pi-spec-graph`는 ThinkRail에 의존하지 않아 일반 pi에서도 돌아요. 블로그도 `AGENTS.md`에 섹션 하나 넣는 것부터 시작하라고 권하고요.
- 프로젝트 문서가 자기 약점을 숨기지 않아요. 스킬 표의 "unverified by use"도, 보류한 규칙 14도, Outputs가 모델이 도구를 부르느냐에 달렸다는 한계도 그대로 적혀 있어요.
- worktree를 만드는 절차도, 레포가 끌고 들어오는 `.pi`·스킬·MCP 서버·서브에이전트 정의를 믿기까지의 신뢰 단계도 이유와 함께 꼼꼼히 적혀 있어요.

### 아쉬웠던 점

- "설계 승인 전 구현 금지"도 "작업 뒤 스펙 고치기"도 스킬 문장이에요. 막는 장치가 없으니 스펙이 코드와 어긋나지 않는다는 보장도 모델이 얼마나 성실하냐에 달려 있어요.
- 배포판은 기본 이벤트와 오류 보고를 늘 보내는데 이걸 끄는 설정이 없어요. 추가 데이터도 첫 실행 창에서 기본으로 켜져 있고요.
- 설치형 확장에는 격리도 리뷰도 없어요. 에이전트가 짠 확장은 클릭 없이 로드되고 Browse 목록은 자동으로 등재돼요.
- 워크스페이스 격리는 폴더와 브랜치 수준에 그쳐요. 에이전트가 워크스페이스를 여는 데에도 개수 제한이나 확인이 없고요.
- 스펙 검색이 단어 기반이라 한국어로 스펙을 쓴다면 검색 품질을 따로 확인해야 해요(추정). ThinkRail 자신의 스펙도 "lean"이라는 말과 달리 큰 편이고요.
- CLI 바이너리가 커요. GitHub API로 본 v0.5.0 릴리스 자산 크기가 `thinkrail-darwin-arm64` 235,276,352바이트, arm64용 데스크톱 DMG 66,522,309바이트예요.

> **주의: 설치 전에 기본값 세 가지를 알고 시작하세요**
>
> 첫째, 배포판은 첫 실행부터 기본 사용 이벤트와 오류 보고를 PostHog EU로 보내요. README는 프롬프트·코드·파일은 넣지 않는다고 밝히지만 끄는 설정은 없어요. `--no-analytics`로 꺼지는 건 추가 데이터뿐이에요. 둘째, 확장은 설치가 곧 동의라서 server 절반이 이 컴퓨터에서 바로 돌고 목록도 리뷰되지 않아요. 셋째, 설치 스크립트를 `curl … | bash`로 돌리면 셸 설정 파일에 PATH 블록을 써요. 받아서 읽어 본 뒤 `--no-modify-path`를 붙이세요.

## 어디에 써먹을 수 있을까

아래는 모두 직접 해 보지 않은 아이디어예요.

### 현대화 레포에 스펙 그래프 규칙만 들여오기

규칙은 ThinkRail을 설치하지 않아도 가져올 수 있어요. 레거시 이관 레포의 `AGENTS.md`에 블로그가 제안한 SDD 섹션을 넣은 뒤 화면 하나마다 `submodule-design` 스펙을 둬요. 권한, 서버 검증, 상태 복원처럼 as-is에 숨은 결정은 그 스펙의 "결정" 섹션에 적어요. 이관 작업마다 task-spec을 열었다가 끝나면 `done`으로 닫고요. Claude Code에는 `spec_*` 도구가 없으니 규칙과 파일 모양만 빌려 오는 셈이에요. 끊긴 링크나 중복 id 검사는 작은 스크립트로 대신할 수 있을 거예요.

### 화면 이관을 워크스페이스로 나눠 나란히 돌리기

주문 목록, 주문 상세, 엑셀 내려받기를 워크스페이스 셋으로 나눠 에이전트 셋에게 하나씩 맡기는 그림이에요. 저마다 브랜치와 폴더가 따로 있으니 서로의 미완성 코드를 밟을 일이 없죠. 다만 격리가 폴더 수준이라서 공용 디자인 토큰처럼 여러 화면이 같이 고치는 파일은 병합할 때 충돌을 각오해야 해요.

### PR 리뷰 스킬의 단계를 참고하기

`reviewing-a-pr`는 단계를 intake → measuring → mapping → hunting → challenging → assessing → brief → posting 순서의 형제 문서로 나눠 둬요. 지적마다 재현하거나 반박해 보고 살아남은 것만 요약에 올려요. GitHub 리뷰는 사람이 확인한 뒤에야 `gh`로 올리고요. 팀 리뷰 스킬을 짤 때 단계를 어떻게 나눌지 참고하기 좋은 예예요.

## 마치며

ThinkRail의 "쓸수록 나아진다"는 마법 같은 학습이 아니었어요. 결정은 코드 옆 `SPEC.md`에 적게 하고 일하는 방식은 스킬과 확장 파일로 남기게 하는 규칙이었죠. 남는 게 전부 사람이 읽고 고칠 수 있는 파일이라 오히려 좋다고 느꼈어요. 다만 규칙을 지키게 하는 힘이 프롬프트뿐이라는 점, 그리고 배포판의 기본 통계와 리뷰 없는 확장은 알고 쓰는 게 좋아요.

pi를 이미 쓰고 있는 사람, 또는 에이전트 여러 개를 워크트리로 나눠 돌리면서 설계 결정을 남기고 싶은 사람에게 권해요. Claude Code가 주력이라면 앱을 깔기보다 스펙 그래프 규칙과 brainstorming 스킬의 흐름부터 빌려 오는 편이 가벼워요. 시작하는 명령은 문서 기준으로 이 정도예요. 이번에는 실행해 보지 않았어요.

```
# 문서 기준 명령, 실행하지 않았어요
curl -fsSL https://raw.githubusercontent.com/JetBrains/thinkrail/main/install.sh -o install.sh
less install.sh                      # 먼저 읽기: ~/.local/bin, ~/.config/thinkrail, 셸 rc 파일
bash install.sh --no-modify-path     # PATH 줄을 쓰지 않음
THINKRAIL_DATA_DIR=~/thinkrail-data ~/.local/bin/thinkrail --no-analytics ~/code/my-repo   # 추가 데이터만 끔
```

## 부록: 확인 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB. Orca 안의 Claude Code 에이전트(Opus 5.5)가 파일을 읽고 셌어요. ThinkRail은 설치·실행하지 않았어요 |
| 설치·첫 실행까지 | 실행하지 않음. 얕은 클론 3.68초 |
| 필요한 것(문서) | macOS 14+, `git`, 모델 제공자(pi 인증·JetBrains AI·OpenAI 호환 서버 중 하나). 개발은 Bun 1.4.4, Node 22.23.4 이상 |
| 라이선스 · 스타 | Apache-2.0 · ★ 8,516, 포크 545 (2026-12-01). 레포 생성 2026-07-08, 안정판 v0.5.0(2026-11-27), 최신 나이틀리 v0.6.0-nightly.3(2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/thinkrail` (74MB, `.git` 24MB, depth 1, 9970369) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/thinkrail` (로그 6개, 그림 HTML 3개, 이미지 5장) |
| 폴더 밖에 남은 것 | 없음. 그림 캡처에 쓴 uv·Playwright 캐시뿐이에요. 서버나 브라우저 창은 띄우지 않았어요 |
| 이미지 출처 | `00-official-workbench-light.png`, `01-official-specs-light.png`: [공식 README 이미지](https://github.com/JetBrains/thinkrail/tree/9970369bc1b09b15897440dcf30b2ecf361c88d5/.github/readme-assets)(`.github/readme-assets/`, 라이트 버전, 레포 라이선스 Apache-2.0). `02-spec-task-code.png`, `03-workspaces.png`, `04-extensions.png`: 직접 그린 그림(문서·스펙을 읽고 HTML로 그려 headless로 캡처). 레포 안 블로그 스크린샷은 거의 다크 테마라 쓰지 않았어요. 목록은 `work/thinkrail/image-sources.txt` |
| 주로 읽은 파일 | `README.md`, `goal-and-requirements.md`, `architecture.md`, `packages/spec-graph/`(SPEC.md, core/SPEC.md, skills, index.ts), `packages/pi-thinkrail-workflow/`(SPEC.md, skills/), `packages/server/src/workspaces/SPEC.md`, `agent/SPEC.md`, `analytics/SPEC.md`, `auth/SPEC.md`, `extensions/installed/SPEC.md`, `host/planReview.SPEC.md`, `thinkrail-extensions/SPEC.md`, `packages/pi-subagents/SPEC.md`, `apps/cli/SPEC.md`, `apps/website/content/blog/*`, `apps/website/content/docs/build-an-extension`, `install.sh` |

```
W=~/Desktop/Dev/OSS/work/thinkrail; R=~/Desktop/Dev/OSS/repos/thinkrail
git clone --depth 1 https://github.com/JetBrains/thinkrail.git $R          # logs/03-clone.txt
gh api repos/JetBrains/thinkrail; gh api repos/JetBrains/thinkrail/releases  # logs/01-gh-repo.txt, 02-releases.txt
find/grep/wc로 SPEC.md 세기, task-spec 확인                                  # logs/04-specs.txt
grep -rEo "https?://…"로 바깥 주소 찾기, version.ts·mute.ts·기본값 확인        # logs/05-outbound.txt
install.sh 옵션·rc 파일, 설치 확장 저장 위치 확인                             # logs/06-install-and-extensions.txt
cp $R/.github/readme-assets/{workbench,specs}-light.png $W/shots/           # 공식 이미지 2장
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html $W/diagrams/<그림>.html $W/shots/<그림>.png --width 1264 --selector .fig
```
