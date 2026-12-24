---
name: 2026-12-01-thinkrail
description: "원문 글: ThinkRail, 설계 의도를 코드 옆 SPEC.md로 관리하는 IDE. JetBrains 인큐베이터의 에이전트 IDE입니다. pi 코딩 에이전트를 프로세스 내부에서 구동하고 작업마다 독립된 git worktree를 배정하며 프로젝트 설계 의도를 SPEC.md 그래프로 기록합니다."
metadata:
  type: "article"
  title: "ThinkRail, 설계 의도를 코드 옆 SPEC.md로 관리하는 IDE"
  date: "2026-12-01"
  repo: "JetBrains/thinkrail"
  tags: ["AI", "에이전트", "에이전트 스킬", "플랜 리뷰", "에이전트 메모리", "문서 정리"]
  reading_minutes: 29
  byline: "github.com/JetBrains/thinkrail 읽는 데 29분 v0.5.0, 클론 9970369"
  human_page: "../../site/2026-12-01-thinkrail.html"
---

# ThinkRail, 설계 의도를 코드 옆 SPEC.md로 관리하는 IDE

JetBrains 인큐베이터의 에이전트 IDE입니다. pi 코딩 에이전트를 프로세스 내부에서 구동하고 작업마다 독립된 git worktree를 배정하며 프로젝트 설계 의도를 SPEC.md 그래프로 기록합니다.

## 요약

pi 코딩 에이전트를 내장한 JetBrains 인큐베이터의 에이전트 IDE입니다. 설치 없이 문서와 소스 코드를 분석한 결과 사용할수록 개선된다는 설명의 실체는 모델 학습이 아니라 코드 옆에 누적되는 `SPEC.md` 그래프와 스킬 및 확장 파일이었습니다.

**판정: pi 사용자 또는 규칙 차용 시 권장** pi를 주력으로 쓰거나 여러 에이전트를 git worktree로 분리해 돌리며 설계 결정을 문서로 남기려는 환경에 맞습니다. Claude Code 중심이라면 IDE 설치보다 스펙 그래프 규칙과 인터뷰 절차만 먼저 가져오는 편이 가볍습니다(문서 및 코드 분석 기준, 미실행).

### 신규 기능 작업 시 스펙 조회부터 갱신까지의 흐름, 문서 기준

1. **상위 스펙 탐색**: 코드를 열기 전에 `spec_search`와 `spec_graph`로 대상 모듈의 스펙을 먼저 확인합니다.
2. **task-spec 생성**: git 추적에서 제외된 `.thinkrail/context/` 경로에 `draft` 상태 임시 스펙을 만듭니다.
3. **2단계 설계 인터뷰**: 제품 요구사항과 기술 결정을 채팅창 객관식 카드로 묻고 응답을 스펙에 기록합니다.
4. **설계 승인 후 구현**: 승인 전 구현 금지는 스킬 문장으로만 지시되며 런타임 차단 훅은 없습니다.
5. **영구 스펙 갱신**: `amending-specs.md` 절차로 실제 diff를 상위 스펙에 반영하고 task-spec을 `done`으로 닫습니다.

### 세션 간 증발하는 설계 의도를 코드 옆 문서로 붙잡는 구조를 분석했습니다

에이전트와 협업할 때 엑셀 다운로드는 관리자만 허용한다는 식의 정책 결정이 채팅창에만 남으면 다음 세션에서 질문이 반복되거나 다른 코드로 덮어써지기 쉽습니다. ThinkRail 제품 스펙은 이를 설계 의도 증발(Intent evaporates)로 정의합니다.

GUI 창을 띄우고 첫 실행부터 통계를 전송하는 데스크톱 IDE 특성상 직접 설치와 구동은 생략하고, 저장소를 얕게 클론해 README와 모듈별 `SPEC.md`, 스킬 문서, 소스 코드를 교차 확인했습니다.

- 8,516 개: 2026-12-01 기준 GitHub 스타 수, 포크 545개, Apache-2.0
- v0.5.0: 2026-11-27 배포된 최신 안정판 버전
- 1.6.1: 내부 라이브러리로 내장된 pi 코딩 에이전트 버전

### 단일 pi 엔진 호스트와 React 웹 UI가 타입 프로토콜로 연결됩니다

채팅 세션마다 내장된 pi 인스턴스를 동일 프로세스 안에서 띄우며 `Bun.serve` 호스트 서버와 React 19 웹 UI가 타입 프로토콜로 통신해 데스크톱 앱과 브라우저 양쪽에서 동일하게 동작합니다.

별도 에이전트 SDK를 조합하는 대신 프롬프트 맥락, 파일, 스킬, 확장을 주입해 에이전트를 유도한다는 feeding 원칙을 따르며 `~/.pi/agent` 설정 폴더도 pi CLI와 공유합니다.

*[그림] 공식 README 화면이며 좌측부터 격리 워크스페이스 목록, 에이전트 채팅, 변경 diff, 우측 스펙 트리가 배치되어 있습니다.*

### 코드 폴더 옆 `SPEC.md` 파일을 id 링크로 엮어 스펙 그래프를 구성합니다

마크다운 머리말에 `id`, `type`, `title`을 적으면 스펙 노드로 인식되며 `parent` 단일 트리와 교차 참조 링크로 목표부터 하위 모듈, 임시 task-spec까지 5종 문서를 연결합니다.

에이전트는 `spec_*` 도구 8개로 그래프를 조회 및 검증하고 본문은 일반 파일 도구로 편집합니다. 검색은 임베딩 없는 BM25F 단어 매칭 방식이라 한국어 스펙 작성 시에는 영어보다 검색 정확도가 낮아질 것으로 추정됩니다.

*[그림] 공식 README 화면이며 우측 Specs 패널에 스펙 트리가 펼쳐지고 중앙에 제품 스펙이 열려 있습니다.*

- 8 개: 에이전트가 스펙 그래프를 조회하고 관리하는 `spec_*` 도구 수
- 134 개: ThinkRail 자체 저장소 내부에 작성된 스펙 문서 수
- 13.6 / 328 KB: 자체 스펙 파일의 중앙값과 최대 파일 크기

### 설계 승인 게이트와 스펙 사후 갱신은 런타임 훅 없이 스킬 문장으로만 지시됩니다

기능 추가나 버그 수정 시 brainstorming 스킬이 상위 스펙 확인, task-spec 생성, 2단계 객관식 인터뷰를 거친 뒤 설계 승인 후 구현하도록 안내하고 완료 시 실제 diff로 상위 스펙을 갱신합니다.

그러나 워크플로 스펙 문서에 런타임 장치가 없다고 명시되어 있어 승인 전 코드 수정을 강제로 막는 훅은 없으며, 2단계 인터뷰와 자동 스펙 갱신 역시 문서상 실사용 미검증 상태로 기재되어 있습니다.

*[그림] 커밋되는 영구 스펙 트리와 git 외부에 머무는 task-spec의 관계 도식입니다.*

**Plannotator, 이전 글 실증**

- Claude Code 플랜 모드 종료 시점의 계획서를 검토합니다
- `PermissionRequest` 훅이 판정 JSON으로 실행을 직접 차단합니다

**ThinkRail, 문서 기준**

- 임시 task-spec에서 영구 스펙 트리로 결정 사항이 승격됩니다
- 스킬 문장과 매 턴 프롬프트 규칙만 있으며 차단 훅은 없습니다

### 작업마다 git worktree를 분리하지만 OS 수준 명령 샌드박스는 없습니다

새 워크스페이스는 `~/.thinkrail/worktrees/` 아래 독립 브랜치의 git worktree로 열리고 임시 산출물은 git 제외 폴더인 `.thinkrail/context/`에 모입니다. 에이전트가 확인 절차나 개수 제한 없이 스스로 워크스페이스를 추가 생성할 수도 있습니다.

격리 수준은 폴더와 브랜치 분리에 한정되며 셸 명령을 가두는 OS 샌드박스는 확인되지 않았습니다. 대신 외부 저장소의 `.pi/` 설정, 스킬, MCP 서버는 프로젝트 신뢰 승인 후에만 읽도록 방어선을 두었습니다.

*[그림] 네 종류의 워크스페이스 형태와 로컬 저장 위치를 정리한 도식입니다.*

### 3계층 확장 구조에서 설치형 확장은 별도 심사나 격리 없이 즉시 실행됩니다

pi 기본 패키지 계층과 내장 번들 확장 10종 위에 0.5.0부터 호스트 server 모듈과 채팅 카드용 web 모듈을 묶은 설치형 확장이 추가되었습니다.

스펙상 설치 행위 자체를 동의로 간주해 권한 팝업이나 격리 없이 호스트 프로세스에서 즉시 로드되며, 앱 내 Browse 카탈로그와 에이전트가 직접 작성해 등록하는 확장 모두 별도 코드 심사를 거치지 않습니다.

*[그림] 세 가지 확장 계층과 로컬 설치 경로를 정리한 도식입니다.*

### 지속 개선의 실체는 평문 파일이며 공식 배포판의 상시 통계 전송에 유의해야 합니다

코드 대조 결과 별도 모델 파인튜닝이나 숨은 기억 저장소는 없었으며, 개선 자산은 저장소의 `SPEC.md`, 스킬, 확장 파일과 로컬 세션 로그에서 미사용 스킬 등을 찾아주는 규칙 기반 Insights뿐입니다.

공식 배포판은 기본 사용 이벤트와 오류 보고를 PostHog로 상시 발신하며 설정으로 끌 수 없습니다. 소스 코드의 키 상수는 비어 있어 직접 빌드할 때만 전송이 발생하지 않습니다.

**로컬 디스크 저장 항목, 문서 기준**

- 저장소 내 `SPEC.md` 그래프는 커밋되어 팀과 공유됩니다
- 임시 task-spec과 목업은 git 외부 `.thinkrail/context/`에 남습니다
- pi 설정과 세션 로그는 `~/.pi/agent`에서 pi CLI와 공유합니다

**외부 네트워크 전송 항목, 문서 기준**

- 프롬프트와 열람 코드는 선택한 모델 제공자로 전송됩니다
- 기본 이벤트와 오류 보고는 공식 배포판에서 상시 PostHog로 나갑니다
- 배포판 자동 업데이트 확인이 6시간 주기로 실행됩니다

### 문서 및 코드 검토 요약

**좋은 점**

- 필수 필드 3개와 타입 5개뿐인 간결한 스펙 규칙이라 일반 pi나 타 환경으로 옮기기 쉬움
- 실사용 미검증 기능과 프롬프트 의존 한계를 스펙 문서에 숨김없이 명시함
- 외부 저장소의 `.pi` 설정과 MCP 서버를 프로젝트 신뢰 승인 전까지 차단함

**아쉬운 점**

- 설계 승인 전 구현 금지와 스펙 갱신을 강제하는 런타임 차단 훅이 없음
- 워크스페이스 격리가 폴더 및 브랜치 수준이며 OS 명령 샌드박스가 없음
- 단어 매칭 기반 검색이라 한국어 스펙 작성 시 검색 품질 저하가 예상됨, 추정

### 활용 시나리오

- **레거시 현대화 저장소에 스펙 그래프 파일 규칙만 도입할 때** [아이디어]: 앱 설치 없이 `AGENTS.md`와 화면별 스펙 문서로 숨은 권한 및 검증 정책을 남기는 구상이며 링크 검사는 별도 스크립트가 필요합니다.
- **여러 화면 이관 작업을 git worktree로 나눠 병렬 진행할 때** [아이디어]: 화면별 브랜치와 폴더를 분리해 에이전트 간 코드 간섭을 막을 수 있으나 공용 디자인 토큰 수정 시 병합 충돌은 감수해야 합니다.
- **팀 내부용 다단계 PR 코드 리뷰 스킬을 설계할 때** [아이디어]: `reviewing-a-pr` 스킬처럼 단계별 문서 분리와 자체 반박 검증을 거쳐 확실한 지적만 남기는 프롬프트 구조를 참고할 수 있습니다.

### 설치 전 확인 사항

- [중간] 공식 배포판은 첫 실행부터 기본 사용 이벤트와 오류 보고를 PostHog EU 서버로 보내며 이를 끄는 설정이 없습니다. `--no-analytics` 옵션은 추가 사용 데이터만 차단합니다.
- [중간] 설치형 확장은 격리나 사전 코드 심사 없이 호스트 프로세스 권한으로 즉시 실행되므로 패키지 출처와 코드를 직접 확인해야 합니다.
- [중간] 최초 실행 시 기존 구독 연결을 안내하기 위해 로컬 Claude Code 및 Codex 등의 인증 설정 파일을 조회하며 문서상 외부 전송은 없습니다.
- [낮음] 공식 설치 스크립트는 셸 설정 파일에 PATH 구문을 추가하므로 먼저 스크립트를 내려받아 확인한 뒤 `--no-modify-path` 플래그를 붙여야 합니다.

### 시작 명령

문서 기준 예시이며 직접 실행하지 않았습니다. 설치 스크립트 내용을 먼저 확인하고 PATH 자동 수정은 끄기를 권합니다.

```
# 공식 문서 기준 명령 (이번 분석에서는 미실행)
curl -fsSL https://raw.githubusercontent.com/JetBrains/thinkrail/main/install.sh -o install.sh
less install.sh                      # 실행 전 ~/.local/bin, ~/.config/thinkrail, 셸 rc 변경 내역 확인
bash install.sh --no-modify-path     # 셸 설정 파일 수정 방지
THINKRAIL_DATA_DIR=~/thinkrail-data ~/.local/bin/thinkrail --no-analytics ~/code/my-repo   # 추가 통계만 비활성
```

## 세 줄 요약

- `pi`를 프로세스 내부에서 구동하는 얇은 호스트 서버와 React 웹 UI로 구성되어 데스크톱 앱과 웹 브라우저 양쪽에서 열립니다. 작업 공간은 `~/.thinkrail/worktrees/…` 하위의 git worktree이며 프로젝트 지식은 코드 옆 `SPEC.md` 그래프와 `spec_*` 도구 8개로 관리합니다. 확장은 pi 패키지나 API 1.0 규격의 ThinkRail 확장으로 연결됩니다.
- 사용할수록 개선된다는 설명은 모델 재학습이나 별도 메모리 DB가 아니라 저장소와 설정 폴더에 축적되는 스펙, 스킬, 확장 파일을 가리킵니다. 작업 전 스펙 조회와 작업 후 갱신 역시 스킬 지시문과 매 턴 주입되는 규칙일 뿐 런타임 호스트가 강제 차단하지는 않으며, 문서 스스로 실사용 미검증(unverified by use)이라고 밝힌 단계도 있습니다.
- 여러 에이전트를 병렬로 돌리면서 설계 결정을 세션 이후까지 문서로 남기려는 환경에 적합합니다. 단 공식 배포판은 기본 사용 이벤트와 오류 보고를 PostHog로 상시 전송하며 이를 끄는 설정이 없고, 설치형 확장도 별도 심사나 격리 없이 로컬에서 코드를 실행하므로 도입 전 확인이 필요합니다.

> **주의: 이 글은 직접 실행하지 않고 공식 문서, 코드, 이미지로 정리했습니다**
>
> ThinkRail은 GUI 창을 여는 데스크톱 IDE이며 CLI로 실행해도 브라우저 창이 열립니다. 에이전트 세션을 구동하려면 모델 제공자 키나 JetBrains AI 로그인이 필요하고, 설치 스크립트는 셸 설정 파일 `~/.zshrc`에 PATH 구문을 추가하며 공식 배포판은 첫 실행부터 사용 이벤트를 전송합니다. 따라서 설치와 실행은 생략하고 저장소를 얕게 클론해 README, 공식 블로그와 문서(`apps/website/content`), `SPEC.md`, `SKILL.md`, 소스 코드를 분석했습니다. 직접 실행한 명령은 GitHub API 조회와 클론 내부 파일 집계뿐입니다. 화면 자료는 공식 README의 라이트 테마 이미지 2장과 문서를 바탕으로 직접 작성한 도식 3장입니다.

Fieldbook에서는 유사한 문제를 다른 위치에서 푸는 도구 두 가지를 앞서 살펴봤습니다. [Plannotator](2026-12-01-plannotator.html)는 Claude Code의 계획서에 브라우저 주석을 달아 승인 게이트를 걸고, [Elephant-Goldfish Model(EGM)](2026-12-01-elephant-goldfish-model.html)은 이전 대화 맥락이 없는 새 서브에이전트에 설계 명세 리뷰를 맡깁니다. 두 도구 모두 Claude Code에 결합하는 보조 부품인 반면, ThinkRail은 격리된 작업 폴더 배정과 스펙 그래프 기록, 설계 인터뷰부터 PR 생성까지의 워크플로 스킬을 하나의 IDE로 통합합니다.

레거시 화면을 신규 스택으로 이관할 때 엑셀 다운로드는 MANAGER 권한만 허용한다는 식의 의사결정이 채팅 기록 속에 묻히면 다음 세션의 에이전트가 같은 질문을 반복하거나 다른 방식으로 구현하기 쉽습니다. ThinkRail 제품 스펙 `goal-and-requirements.md`는 이 현상을 Intent evaporates라고 정의하며 README 첫 줄에는 gets better every time you use it이라는 문구를 내세웁니다. 이 문구가 실제 코드에서 어떤 메커니즘으로 구현되어 있는지 확인했습니다.

## pi 코딩 에이전트를 내장한 경량 호스트와 웹 UI 구조

ThinkRail은 JetBrains GitHub 조직 산하 인큐베이터 프로젝트입니다. 저장소는 2026-07-08에 생성되었고 2026-12-01 기준 스타 8,516개, 포크 545개이며 라이선스는 Apache-2.0입니다. 최신 안정판은 2026-11-27 배포된 v0.5.0이고 이후 나흘 동안 v0.6.0 나이틀리 빌드가 세 차례 올라왔습니다.

내부 엔진은 [pi](https://pi.dev/) 단일 체계입니다. 저장소가 `@earendil-works/pi-coding-agent` 1.6.1을 라이브러리로 내장해 채팅 세션마다 pi 인스턴스 하나를 동일 프로세스 안에서 띄웁니다. README에 따르면 엔진 호스트와 GUI는 타입이 정의된 프로토콜 패키지 `packages/contracts`로만 통신합니다. 호스트는 `packages/server`의 `Bun.serve` 기반 HTTP 및 WebSocket 서버이고 GUI는 `apps/web`의 React 19, Zustand, Tailwind v4 웹 앱이며 데스크톱 앱은 이를 Electrobun으로 감싼 형태입니다. `thinkrail` CLI로 기동하면 동일한 호스트 서버가 기본 주소 `localhost`의 24242 포트에 열리고 브라우저가 연결됩니다.

제품 스펙의 두 가지 설계 원칙이 도구의 성격을 요약합니다. 첫째는 pi is the only engine 원칙으로 별도 보조 런타임이나 `claude-agent-sdk`를 두지 않습니다. 둘째는 Influence by feeding, never by assembling 원칙으로 프롬프트 맥락과 파일, 스킬, 확장을 주입하는 방식으로만 에이전트 동작을 유도합니다. 설정 경로 `~/.pi/agent`도 pi CLI와 공유하므로 터미널에서 진행하던 세션을 ThinkRail에서 그대로 이어받을 수 있다고 문서에 설명되어 있습니다.

*[그림] 좌측부터 격리된 워크스페이스 목록, 해당 워크스페이스의 에이전트 채팅, 변경 diff, 우측 스펙 트리입니다. 상단에 브랜치 workspace-3이 origin/main에서 분기된 상태가 표시됩니다. 출처: ThinkRail 공식 README (workbench-light.png)*

## 문서와 소스 코드로 확인한 다섯 가지 핵심 구조

분석에 앞서 다섯 가지 확인 항목을 정했습니다. 스펙 그래프의 구조와 스펙, 작업, 코드 간 연결 방식, 워크스페이스 격리 수준, 확장 결합 구조, 사용할수록 개선된다는 문구의 실체, 로컬 저장 데이터와 외부 전송 내역입니다. ThinkRail 저장소 자체가 스펙 우선 방식으로 관리되어 모듈별 `SPEC.md`를 설계 문서로 대조할 수 있었으며 모든 파일 경로는 클론 `9970369` 기준입니다.

### 코드 폴더 옆 SPEC.md를 id 링크로 엮는 스펙 그래프

스펙 그래프는 `packages/spec-graph` 내장 pi 확장인 `pi-spec-graph`가 담당합니다. 마크다운 frontmatter에 `id`, `type`, `title` 세 필수 필드가 있으면 스펙 문서로 인식됩니다. `parent` 필드는 단일 상위 노드만 가리켜 코드 디렉터리 구조를 따르는 트리를 만들고, 트리를 가로지르는 참조 관계는 `depends-on`, `references`, `implements` 필드에 대상 스펙의 `id`를 적어 연결합니다.

ThinkRail 저장소에 포함된 실제 스펙 파일의 머리말 구조는 아래와 같습니다.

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

문서 타입은 다섯 가지입니다. 최상위 루트인 `goal-and-requirements`, 전체 구조를 다루는 `architecture-design`, 패키지 단위의 `module-design`, 하위 폴더 단위의 `submodule-design`, 단일 작업용 임시 문서인 `task-spec`으로 나뉩니다. 상태값 `status`는 `draft`에서 시작해 `active`로 전환되고 코드와 어긋나면 `stale`, 작업 완료나 폐기 시 `done` 또는 `deprecated`로 변경됩니다.

에이전트는 8개 전용 도구로 그래프를 다룹니다. 조회 도구는 관련 섹션을 검색하는 `spec_search`, 정규식 검색인 `spec_grep`, frontmatter와 해석된 링크 및 경로만 반환하는 `spec_get`, 하위 트리와 상위 조상 및 인접 노드를 보여주는 `spec_graph` 4종입니다. 관리 도구는 `spec_create`, frontmatter만 수정하는 `spec_update`, `spec_delete`, 끊어진 링크와 중복 id 및 parent 순환 참조를 검사하는 `spec_validate` 4종입니다. 본문 서술은 spec 도구가 건드리지 않고 pi의 기본 `read`, `write`, `edit` 도구로 편집합니다.

확장은 매 턴 `before_agent_start` 시점마다 시스템 프롬프트에 `<pi-spec-graph>` 블록으로 행동 규칙을 주입합니다. 해당 프롬프트 원문은 `packages/spec-graph/index.ts`에 정의되어 있습니다.

```
Specs are this project's ground truth.
- Consult the relevant spec when work is governed by or may alter a documented boundary, contract, invariant, behavior, or architecture decision; localized work need not read unrelated specs.
- spec_search finds the governing sections by words; spec_grep matches an exact pattern.
- Treat applicable decisions and contracts as authoritative; reconcile contradictions instead of diverging.
- When a change alters a boundary, contract, invariant, or decision, update the owning spec as part of that change.
```

별도 색인 파일을 디스크에 두지 않고 조회할 때마다 파일시스템을 다시 스캔해 그래프를 구성합니다. 스캔 시 `.claude`, `.superpowers`, `.gsd`처럼 타 도구가 유사한 frontmatter 계획서를 저장하는 폴더는 탐색에서 제외합니다.

`packages/spec-graph/core/SPEC.md`에 따르면 `spec_search`는 벡터 임베딩 없이 BM25F 단어 가중치 방식으로 순위를 매깁니다. 제목과 id에 3배, 제목 경로에 2배, 본문에 1배 가중치를 부여하며 영어는 `renaming`과 `rename` 같은 어간 추출을 지원하지만 비ASCII 문자는 어간 처리를 하지 않습니다. 단어가 겹치지 않는 유의어나 타 언어 질의는 에이전트가 검색어를 바꿔 재호출해야 하며 검색 팔레트의 `#` 질의도 동일한 엔진을 공유합니다. 한국어로 스펙을 작성할 경우 조사가 결합된 어절 단위로 색인되어 영어 대비 검색 재현율이 낮아질 것으로 추정되며 실제 실행 검증은 하지 않았습니다.

*[그림] 우측 Specs 패널에 스펙 그래프가 parent 트리로 펼쳐져 있고 중앙에 제품 스펙 goal-and-requirements.md가 읽기 전용으로 열린 화면입니다. 출처: ThinkRail 공식 README (specs-light.png)*

ThinkRail 저장소 자체가 이 체계를 얼마나 활용하는지 클론된 파일 기준으로 집계했습니다.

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

루트 경로의 스펙 문서 5개(`goal-and-requirements.md`, `architecture.md` 등)를 합치면 전체 스펙은 134개입니다. 눈에 띄는 대목은 문서 크기입니다. spec-graph 스킬은 Keep specs lean 원칙을 내세워 코드를 그대로 옮겨 적지 말라고 지시하지만, 실제 저장소 내 스펙 파일의 중앙값은 13.6KB이고 최대 파일은 328KB에 달합니다. 검색 도구가 섹션 단위로 결과를 잘라 반환해 동작하는 구조이나, 가장 가까운 SPEC.md를 읽으라는 지시에 따라 200KB 규모 문서를 통째로 읽으면 컨텍스트 소모가 커질 것으로 추정됩니다.

### 설계 인터뷰부터 스펙 갱신까지 스킬 문장으로 이어지는 워크플로

스펙과 코드 작업의 연결 순서는 또 다른 번들 확장인 `pi-thinkrail-workflow` 내부 스킬들이 정의합니다. 매 턴 주입되는 규칙이 신규 기능 추가, 동작 변경, 버그 수정을 라우터 스킬 `choosing-a-workflow`로 보내고, 초기 프로젝트 구성은 `setting-up-a-project`로, PR 생성과 검토는 `shipping-a-pr` 및 `reviewing-a-pr`로 분기합니다. 단순 오타나 문서 수정은 별도 워크플로 없이 즉시 처리합니다.

*[그림] 영구 스펙 트리는 저장소에 커밋되지만 task-spec은 단일 작업 동안만 git 외부 폴더에 머뭅니다. 하단은 brainstorming 스킬의 진행 단계입니다. 공식 SKILL.md와 SPEC.md를 바탕으로 작성한 도식입니다.*

기능 구현이나 버그 수정은 `brainstorming` 스킬로 진입합니다. 에이전트는 코드보다 먼저 `spec_search`와 `spec_graph`로 대상 영역의 상위 스펙을 찾고, `spec_create`를 호출해 `.thinkrail/context/TASK-<slug>.md` 경로에 가장 가까운 모듈 스펙을 `parent`로 삼는 `draft` 상태의 task-spec을 생성합니다. 이어서 채팅 내 객관식 카드 도구인 `ask_user_question`으로 목적, 대상 사용자, 빈 화면 및 오류 상태, 완료 기준을 묻는 제품 인터뷰와 미결 사항, 기각한 대안을 묻는 기술 인터뷰를 차례로 진행해 응답을 Product 및 Design 섹션에 기록합니다.

스킬 문서에는 설계가 승인되기 전까지 구현하지 말라는 지시와 함께 승인 전 소스 코드 수정을 중단 신호로 규정하는 문구가 적혀 있습니다. 구현이 끝나면 `amending-specs.md` 절차가 이어져 실제 diff를 바탕으로 목표, 아키텍처, 모듈 순서로 상위 스펙을 갱신하며 이때 수정 목록의 별도 사용자 승인은 거치지 않습니다. 끝으로 `spec_validate`로 링크 무결성을 확인한 뒤 task-spec을 삭제하는 대신 `status: done`으로 전환합니다. 완료된 task-spec은 일반 검색에서는 제외되지만 Artifacts 패널에는 남습니다.

다만 이러한 승인 게이트를 강제하는 런타임 장치는 없습니다. 워크플로 스펙 `skills/SPEC.md`는 런타임 기계 장치 없이 오직 스킬로만 동작한다(No runtime machinery, the system is skills-only)고 명시하며, 승인 전 파일 편집을 차단하는 훅도 문서에서 확인되지 않습니다. 같은 스펙의 상태 표에는 brainstorming 진입 라우팅만 테스트되었을 뿐 2단계 인터뷰와 자동 스펙 갱신은 실사용 미검증(unverified by use) 상태라고 적혀 있고, 실제 요청 통과 확인을 요구하는 규칙 14도 보류 중입니다. 설계를 섹션별이 아닌 일괄 단위로만 승인받는 구조 역시 알려진 한계로 기재되어 있습니다.

저장소 안에 실제 task-spec 파일 하나가 커밋되어 있어 구체적인 양식을 확인할 수 있었습니다.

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

문서 본문은 Request, 사용자 결정 사항인 Product, 검토 대상인 Draft design 순서로 구성되며 초안 섹션에 수정 대상 파일과 줄 번호까지 적혀 있습니다. 원래 규격상 커밋 제외 경로여야 하나 본문에 `/tmp/trpi-1179` worktree 경로가 등장하는 점으로 미루어 제외 설정이 없는 임시 환경에서 작성된 뒤 커밋된 파일로 추정됩니다.

기존 코드베이스에 스펙을 처음 도입할 때는 `importing-a-codebase` 스킬이 초기 그래프를 생성합니다. `AGENTS.md`, `CLAUDE.md`, `.cursor/rules/*` 같은 기존 에이전트 지침을 먼저 읽고 README, 매니페스트, 소스 코드 순으로 훑은 뒤 코드만으로 알 수 없는 항목만 사용자에게 질문하며 추정 항목에는 미확인 표기를 남깁니다.

### 작업별 git worktree 배정과 폴더 수준 격리 한계

*[그림] 네 가지 워크스페이스 유형과 실제 디렉터리 위치입니다. packages/server/src/workspaces/SPEC.md와 README를 바탕으로 작성한 도식입니다.*

ThinkRail에서 새 워크스페이스를 열면 `~/.thinkrail/worktrees/<project-slug>/<branch>` 경로에 git worktree가 생성됩니다. `git worktree add --no-checkout -b`로 브랜치와 폴더를 먼저 확보한 뒤 체크아웃을 별도 실행해 진행률을 표시하며, 워크스페이스 터미널에서 실행한 `git push`가 원본 기준 브랜치로 직행하는 사고를 막기 위해 새 브랜치에 `--no-track` 옵션을 붙입니다. 생성 도중 오류가 나면 방금 만든 리소스만 정리합니다.

각 신규 worktree 내부에는 `.thinkrail/context/` 폴더와 `*` 한 줄만 적은 `.gitignore`가 생성됩니다. 이곳에 task-spec, 목업, 보고서, 첨부 파일이 모이며 git 추적에서는 빠지지만 spec 도구의 탐색 대상에는 포함됩니다. 0.5.0 릴리스 노트에 따르면 에이전트가 삭제한 산출물도 Artifacts 도구에서 복구할 수 있습니다.

기본 worktree 외에도 세 가지 워크스페이스 형태가 더 있습니다. 프로젝트 원본 폴더를 직접 여는 Default 워크스페이스는 제품 스펙상 기본값이 아닌 명시적 선택 항목으로 분류되며, 외부에서 미리 만든 worktree는 제자리에서 등록만 수행합니다(`kind: "external"`). 프로젝트 없이 여는 단독 채팅은 `~/.thinkrail/chats/<날짜>-<id>` 하위의 일반 폴더에서 동작합니다. PR이 병합 또는 종료되거나 7일간 활동이 없는 워크스페이스는 Settled 보관함으로 이동합니다.

에이전트가 직접 새 워크스페이스를 띄울 수도 있습니다. 대화 중 별도 워크스페이스에서 처리하라고 지시하면 에이전트가 `start_workspace` 도구를 호출해 열려 있는 아무 프로젝트에나 새 워크스페이스와 채팅 세션을 생성합니다. 에이전트 스펙 `packages/server/src/agent/SPEC.md`에는 이 도구에 개수 상한이나 사용자 확인 절차가 없다(no cap or confirmation)고 명시되어 있습니다. 사전 확인 창(Clone 또는 Deny)이 뜨는 도구는 로컬에 없는 저장소를 새로 받는 `open_project`뿐입니다.

격리 범위는 파일 폴더와 git 브랜치 수준에 머뭅니다. 원본 체크아웃과 main 브랜치를 병합 전까지 보호하고 HTML 미리보기에 브라우저 CSP 샌드박스를 적용할 뿐, 에이전트의 셸 명령을 제한하는 OS 수준 샌드박스는 문서와 코드 어디에서도 확인되지 않았습니다. 따라서 워크스페이스 내부 에이전트도 실행 사용자 권한으로 외부 경로 파일에 접근할 수 있는 구조로 추정됩니다.

반면 외부 저장소가 악성 설정을 주입하는 경로에는 방어선을 두었습니다. 클론한 저장소 내부의 `.pi/` 설정과 확장, 커밋된 스킬, 서브에이전트 정의, 저장소 정의 MCP 서버는 사용자가 해당 프로젝트에 신뢰를 부여한 뒤에만 로드됩니다. 저장소가 선언한 MCP 서버는 개별 항목 단위로 승인해야 하며 설정 내용이 바뀌면 승인이 초기화되고, 읽기 전용 표시가 없는 MCP 도구 호출은 채팅창에서 실행 확인을 거칩니다. 아울러 저장소의 서브에이전트 정의가 내장 에이전트 이름을 덮어쓰지 못하게 막아 악성 `Explore.md` 배포 공격을 차단합니다.

### pi 패키지, 번들 확장, 무심사 설치형 확장으로 나뉘는 3계층 확장 구조

*[그림] 세 가지 확장 계층과 설치 경로 구조입니다. thinkrail-extensions/SPEC.md와 공식 확장 가이드를 바탕으로 작성한 도식입니다.*

1계층은 pi 기본 생태계로 `~/.pi/agent` 경로의 pi 패키지, 스킬, `mcp.json`을 그대로 읽어 들입니다. Settings 화면에서 npm, git, 로컬 폴더의 pi 패키지를 사용자 전역이나 저장소 단위로 설치할 수 있으며 저장소 단위 패키지는 프로젝트 신뢰 승인 후 활성화됩니다. 2계층은 내장 번들 확장입니다. `packages/server/src/extensions/registry.ts` 기준 `pi-spec-graph`, `pi-thinkrail-workflow`, `pi-todos` 3종은 상시 켜져 있고 `visualize`, `web-access` 등 7종은 Settings에서 개별 비활성화가 가능합니다.

3계층은 0.5.0에서 도입된 설치형 ThinkRail 확장입니다. 단일 npm 패키지 안에 호스트 프로세스에서 도는 server 모듈과 사전 빌드된 ESM인 web 모듈이 함께 담깁니다. server 모듈이 에이전트 도구, 스킬, 설정 토글, 사용자 응답 대기 도구를 등록하면 web 모듈이 해당 도구 호출을 채팅창의 커스텀 카드로 렌더링합니다. 공식 예제 Palette의 `package.json` 선언 구조는 아래와 같습니다.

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

설치된 확장 목록은 `~/.thinkrail/extensions.json`에서 관리하며 호스트가 이 파일을 감시해 `extensions/installs/<id>/` 하위에 버전별 폴더로 설치합니다. 도구 이름이 충돌할 때는 호스트 내장 도구가 우선합니다.

설치형 확장 스펙에는 설치 행위 자체를 동의로 간주한다(Installing is the consent)는 보안 방침이 명시되어 있습니다. server 모듈이 호스트 프로세스 권한으로 임의 코드를 실행하므로 추가 권한 팝업이나 샌드박스를 두지 않고 즉시 로드한다는 설계입니다. 설치 범위가 사용자 전역으로만 고정되어 외부 저장소가 확장을 자동 반입할 수는 없으나, 앱 내 Browse 카탈로그는 npm에서 `thinkrail-extension` 키워드 패키지를 자동 수집한 목록이며 README에도 별도 코드 심사가 없다(not reviewed)고 적혀 있습니다.

에이전트가 스스로 확장을 작성해 설치하는 흐름도 열려 있습니다. 내장 호스트 스킬 `making-thinkrail-extensions`에 따라 `~/thinkrail-extensions/<slug>/` 경로에 코드를 작성 및 빌드한 뒤 `scripts/extensions.mjs add` 명령으로 `extensions.json`에 등록하면 사용자 요청에 따른 작업으로 간주해 별도 확인 클릭 없이 즉시 로드됩니다.

### 사용할수록 개선된다는 문구의 실체는 저장소와 로컬에 쌓이는 파일

README 첫머리의 문구는 웹사이트 스펙 `apps/website/src/vibecoding/SPEC.md`에 기록된 포지셔닝 테스트에서 유래했습니다. 기존 문구인 Vibe code without losing control 대신 `/agentic-ide/` 소개 페이지에서 시험한 표현이며 근거로 살아 있는 스펙(living specs), 재사용 스킬(reusable skills), 확장(extensions) 세 가지를 제시합니다. 페이지 내 데모 대화 역시 결정을 스펙에 남기고 반복 워크플로를 스킬로 만든다고 설명합니다.

실제 소스 코드를 대조해 보면 위 세 가지에 로컬 세션 분석 기능 하나가 더 있습니다.

- **살아 있는 스펙:** 매 턴 주입되는 시스템 규칙과 brainstorming 및 amending-specs 스킬이 수정 전 스펙 조회와 수정 후 스펙 갱신을 지시합니다. 단 런타임 강제 장치는 없으며 모델의 지시 준수 여부에 의존합니다.
- **재사용 스킬:** pi 스킬, 프로젝트 스킬, 번들 스킬에 더해 기본 비활성인 옵션을 켜면 `~/.claude`, `~/.codex`, `~/.copilot`, `~/.gemini` 및 Claude Code 플러그인 스킬까지 불러옵니다. 외부 스킬 유입 시 한 PC에서 턴마다 스킬 1,395개, 약 165K 토큰이 주입되던 문제를 막기 위해 전체 목록 예산을 컨텍스트 창의 2%인 4K~8K 토큰으로 제한하고 나머지는 `skill_search`로 조회하게 했습니다. 다만 반복 작업을 자동으로 스킬로 추출하는 장치는 코드에서 확인되지 않았으며 추정 단계이고, 워크플로 작성 스킬인 `writing-workflow-skills`는 ThinkRail 자체 저장소 내부에서만 동작하도록 제한되어 있습니다.
- **설치형 확장:** 0.5.0부터 에이전트가 직접 확장을 작성해 등록할 수 있으나 `/agentic-ide/` 웹페이지의 확장 카드는 아직 coming soon 표기로 남아 있어 문서 간 시차가 있는 것으로 추정됩니다.
- **로컬 Insights:** `~/.pi/agent/sessions`에 쌓인 pi 세션 로그를 외부 네트워크나 LLM 호출 없이 로컬 규칙만으로 분석해 한 번도 호출되지 않은 스킬이나 반복 실패하는 셸 명령을 찾아주며 실제 반영은 사용자가 직접 수행합니다.

결국 모델 가중치를 미세조정하거나 대화를 숨겨진 벡터 저장소에 누적하는 장치는 없습니다. feeding 원칙 그대로 개선의 실체는 저장소의 `SPEC.md`와 스킬 폴더, 확장 폴더, 설정 파일뿐입니다. 사람이 모든 내용을 직접 읽고 편집할 수 있다는 장점이 있는 반면 품질 유지는 전적으로 모델의 규칙 이행률에 좌우됩니다. 위키의 [에이전트 메모리](../wiki/entities/agent-memory.md) 기준으로는 훅으로 대화를 자동 축적하는 agentmemory보다 설계 결정을 마크다운 문서로 남기고 검색해 참조하는 방식에 가깝습니다.

### 로컬 저장 경로와 외부 네트워크 전송 항목 대조

README의 Analytics 및 프라이버시 절과 analytics, persistence, auth 모듈 스펙, 그리고 코드 내 외부 엔드포인트 상수를 교차 대조했습니다. 먼저 로컬 디스크에 기록되는 항목입니다.

| 위치 | 저장 내용 | 비고 |
| --- | --- | --- |
| `~/.thinkrail/` | 프로젝트, 워크스페이스, 채팅 목록, 터미널 기록, 환경 설정, 설치 ID를 포함한 앱 상태와 `worktrees/`, `chats/`, `extensions/`, 테마와 폰트 및 언어 파일 | `THINKRAIL_DATA_DIR` 환경변수로 경로 변경 가능. 스펙상 신규 JSON은 소유자 전용 0600 권한으로 생성되며 셸 출력이 담긴 `terminals.json`도 포함됨 |
| `~/.thinkrail/logs/crash.log` | 치명적 오류 메시지와 스택 트레이스 | 일반적인 자격 증명 패턴은 마스킹 후 최대 64KiB까지 기록함. 외부 전송은 없으나 프로젝트 문자열이 일부 섞일 수 있음 |
| `~/.pi/agent/` | pi 설정, 모델 목록 `models.json`, `mcp.json`, 세션 로그 파일 | pi CLI와 경로를 공유하며 Insights 기능이 이곳의 세션 파일을 분석함 |
| 저장소 내부 `SPEC.md` 파일군 | 스펙 그래프 본체 | 저장소에 커밋되어 팀원 전체와 공유됨 |
| `<worktree>/.thinkrail/context/` | task-spec, 목업과 보고서, 첨부 파일, 개별 파일 최대 100MB | git 추적에서 제외되며 워크스페이스 삭제 시 함께 지워질 수 있음, 추정 |
| `~/thinkrail/`, `~/thinkrail-extensions/` | 신규 프로젝트 클론 기본 경로 및 에이전트가 작성한 확장 패키지 | 클론 기본 경로는 Settings 내 Workspaces 메뉴에서 변경 가능 |
| `~/.local/bin/thinkrail`, `~/.config/thinkrail/install.json` | CLI 설치 스크립트가 배치하는 바이너리와 설정 | `~/.zshrc` 등 셸 설정 파일에 PATH 블록을 추가하며 `--no-modify-path` 플래그로 방지 가능 |

다음은 외부 네트워크로 나가는 항목입니다. 모델 API 호출을 제외하면 코드에 고정된 외부 주소는 제한적입니다.

| 전송 대상 | 전송 데이터 | 발생 시점 및 차단 방법 |
| --- | --- | --- |
| 선택한 모델 제공자 | 프롬프트, 에이전트가 읽은 코드와 파일, 첨부 이미지 | 대화 시 상시 전송. pi 인증, JetBrains AI `central` CLI, 사내 게이트웨이 및 로컬 OpenAI 호환 서버 중 선택 |
| `eu.i.posthog.com` | `app_installed`, `app_started`, `chat_started`, `message_sent`, `provider_login` 및 제공자, 모델, 인증 방식을 담는 기본 이벤트와 오류 종류, 코드, 내부 코드 위치를 담는 오류 보고. 무작위 설치 ID 기준 | 공식 배포판에서 상시 활성. README와 스펙 모두 비활성 설정이 없으며 `--no-analytics`와 `THINKRAIL_NO_ANALYTICS`는 추가 데이터만 차단함 |
| `eu.i.posthog.com` | 추가 사용 데이터, 실행 결과 및 계획과 리뷰와 PR 동작 같은 정형 값 | Settings 내 Privacy의 Share additional usage data 항목. 스펙상 최초 실행 모달에서 Done을 누르기 전부터 활성 상태로 저장됨 |
| `thinkrail.ai` | 추가 데이터 활성 시 설치와 웹 방문을 연결하는 최초 블로그 열기 1회, Browse 탭 진입 시 확장 목록 `catalog.json` 조회 | 전자는 추가 데이터 설정을 따르며 후자는 호스트 IP만 노출됨 |
| `api.github.com`, `raw.githubusercontent.com` | 6시간 주기 자동 업데이트 확인, `thinkrail update` 실행 시 설치 스크립트 수신, 저장소 스타 수 조회 | CLI는 공식 설치 경로의 배포판만 확인하며 소스 빌드 및 개발 실행은 제외함 |
| 외부 웹 사이트 | 번들 확장 web-access가 제공하는 `web_search`와 `fetch_content` 호출 | 에이전트 호출 시 발생. Jina Reader 등 외부 추출기는 `web-search.json`에 직접 설정해야 동작하며 확장 비활성화로 차단 가능 |
| `huggingface.co`, `central-cli.labs.jb.gg` | NVIDIA Nemotron 음성 입력 모델 및 JetBrains AI용 `central` CLI 내려받기 | 사용자가 해당 기능을 직접 시작할 때만 수신함, 문서 기준 |

소스 코드에서 직접 확인한 세부 동작도 두 가지 있습니다. 첫째, `packages/shared/src/version.ts`의 `posthogProjectKey = ""` 값은 소스에서 빈 문자열로 비워져 있고 공식 릴리스 빌드 시점에만 GitHub Actions가 키를 주입하므로 소스에서 직접 빌드하면 통계 전송이 발생하지 않습니다. 둘째, `analytics/mute.ts` 로직상 키가 존재하더라도 `CI` 환경변수가 있거나 `NODE_ENV=test` 상태면 전송을 건너뛰나 이는 사용자용 공식 옵션은 아닙니다.

타 에이전트의 로컬 인증 파일 조회 동작도 있습니다. auth 스펙에 따르면 최초 실행 시 기존 구독 연결을 안내하기 위해 Claude Code의 `~/.claude/.credentials.json`과 최대 32MiB까지의 `~/.claude.json`, Codex의 `~/.codex/auth.json`, Copilot, Kimi, Grok 설정 파일을 읽습니다. 스펙은 토큰 값을 외부로 넘기거나 차용하지 않고 제안만 한다(suggests, never borrows)며 OS 키체인에는 접근하지 않고 실제 인증은 pi 자체 로그인 흐름으로 별도 수행한다고 밝히고 있습니다.

## Plannotator, EGM, Claude Code와의 설계 위치 비교

Fieldbook에서 다룬 세 도구와 핵심 항목을 나란히 대조했습니다. Plannotator와 EGM 열은 이전 글의 실제 실행 검증 결과이고 ThinkRail 열은 이번 문서 및 코드 분석 결과이며 Claude Code 열은 위키 [claude-code](../wiki/entities/claude-code.md) 노드의 확인된 사실입니다.

|  | Plannotator | EGM | Claude Code | ThinkRail |
| --- | --- | --- | --- | --- |
| 구분 | 계획서 및 diff 브라우저 주석 리뷰 도구 | 마크다운 기반 명세 리뷰 스킬 및 페르소나 묶음 | 호스트 코딩 에이전트 | pi 엔진을 내장한 에이전트 IDE |
| 계획 및 설계 저장 위치 | Claude Code 플랜 모드 계획, 훅 입력 `tool_input.plan` | 설계 초안 문서, `design_draft.md` 등 | 플랜 모드 및 `CLAUDE.md` | `.thinkrail/context/` 내 task-spec에서 영구 스펙 트리로 승격 |
| 사용자 승인 강제 방식 | `PermissionRequest` 훅이 판정 JSON을 반환해 런타임 차단 | 스킬 지시문으로 트레이드오프 결정 및 승인 유도 | 훅 시스템 및 권한 모드 | 스킬 문장과 매 턴 프롬프트 규칙만 존재, 차단 훅 없음 |
| 리뷰 수행 주체 | 사람 | 이전 대화가 없는 새 서브에이전트, Claude 어댑터 `omitClaudeMd: true` | 서브에이전트 | 사람의 diff 코멘트 및 기본 비활성인 계획 단계 독립 리뷰 서브에이전트 |
| 작업 종료 후 남는 산출물 | 검토된 계획 전문이 판정 JSON `updatedInput.plan`으로 에이전트에 반환됨 | 설계 문서 및 코드 정합성을 대조하는 drift-report, 문서 기준 | 로컬 세션 로그 파일 | 갱신된 영구 스펙과 done 상태의 task-spec |

**Plannotator와는 승인 게이트의 강제 위치가 다릅니다.** Plannotator는 Claude Code가 플랜 모드를 종료하려는 시점을 `PermissionRequest` 훅으로 가로채 프로세스 수준에서 막습니다. 반면 ThinkRail은 동일한 절차를 스킬 프롬프트로 지시합니다. diff 줄 단위 코멘트를 구조화해 에이전트에 넘기는 기능은 ThinkRail 내부 Review 탭과 유사하나, ThinkRail은 Claude Code 플랜 모드를 쓰지 않으므로 Plannotator를 그대로 연결할 지점은 없는 구조입니다(추정).

**EGM과는 독립 리뷰어에게 제공하는 맥락 범위가 반대입니다.** EGM의 Goldfish는 작성자의 선입견을 배제하기 위해 이전 대화뿐 아니라 Claude 어댑터에서 `CLAUDE.md`까지 제외합니다. ThinkRail 역시 기본 꺼짐 옵션인 `agentReviewEnabled`를 켜면 작업 에이전트와 분리된 계획 리뷰 서브에이전트를 띄우지만, 의도적으로 `contextFiles: true`와 spec 도구를 부여해 저장소 지침 및 기존 스펙의 불변식 위반을 검사하게 합니다. 모델 출력은 신뢰하지 않는다(Model output is untrusted)는 원칙에 따라 정해진 JSON 판정 형식이 아니면 실패로 처리합니다. 반대로 ThinkRail의 일반 서브에이전트는 부모 대화를 물려받지 않고 `AGENTS.md`도 정의 파일에서 명시할 때만 주입받는데, 이는 EGM 검증 당시 Claude Code 기본 서브에이전트가 `CLAUDE.md`를 자동 상속하던 동작과 대비됩니다(ThinkRail 미실행). 아울러 EGM의 `egm-draft`는 섹션별 사용자 확인을 거치는 반면 ThinkRail은 설계 일괄 승인만 지원합니다.

**Claude Code와는 런타임을 섞지 않되 자산 포맷은 일부 공유합니다.** ThinkRail은 Claude Code 프로세스나 `claude-agent-sdk`를 호출하지 않고 pi 제공자를 거쳐 Claude Sonnet 4.5 같은 모델을 직접 호출합니다. 대신 호환 옵션을 켜면 `~/.claude`와 Claude Code 플러그인의 스킬을 읽어 들이고 최초 실행 시 인증 파일 유무로 구독 상태를 추론하며, 스킬 목록 토큰 예산과 컨텍스트 압축 후 스킬을 재주입하는 `skillCarryover` 설계는 Claude Code와 Codex의 2% 예산 방식을 참고해 구현했다고 문서에 밝혀 두었습니다(`~/.codex` 스킬과 `~/.codex/auth.json` 조회 포함).

세 도구의 장점을 결합한다면 ThinkRail의 brainstorming 7단계 직전에 생성된 task-spec 파일을 EGM Goldfish 방식의 무맥락 리뷰 서브에이전트에 한 차례 검증시키는 구성이 자연스럽습니다. task-spec이 독립 마크다운 파일이고 EGM 리뷰어는 프롬프트 지시만으로 동작하므로 pi 환경에서도 재현 가능한 구상이나 직접 실행해 보지는 않았습니다.

## 문서와 코드로 확인한 강점과 한계

### 확인한 강점

- 스펙 그래프 규칙이 단출해 타 환경으로 이식하기 쉽습니다. 필수 frontmatter 필드 3개와 타입 5개가 전부이며 `pi-spec-graph` 확장은 ThinkRail 종속성 없이 일반 pi에서도 동작합니다. 공식 블로그 역시 기존 저장소의 `AGENTS.md`에 섹션 하나를 추가하는 단계부터 시작하라고 안내합니다.
- 설계 문서가 미완성 지점과 한계를 투명하게 공개합니다. 스킬 상태 표의 실사용 미검증 표기, 보류된 규칙 14, 모델의 도구 호출 여부에 의존하는 산출물 한계가 스펙 문서에 그대로 기록되어 있습니다.
- worktree 생성 시의 오동작 방지 옵션과 외부 저장소의 `.pi`, 스킬, MCP 서버, 서브에이전트 정의를 단계별로 검증하는 신뢰 모델이 구체적인 공격 시나리오와 함께 설계되어 있습니다.

### 아쉬운 점과 한계

- 설계 승인 전 구현 금지와 작업 후 스펙 갱신이 모두 스킬 문장에만 의존합니다. 런타임 차단 훅이 없어 스펙과 실제 코드의 정합성이 모델의 지시 이행 성실도에 좌우됩니다.
- 공식 배포판은 기본 사용 이벤트와 오류 보고를 상시 전송하며 이를 끄는 설정이 없습니다. 추가 사용 데이터 역시 최초 실행 모달에서 기본 활성 상태입니다.
- 설치형 확장에 샌드박스 격리와 사전 코드 심사가 없습니다. 에이전트가 작성한 확장은 확인 클릭 없이 즉시 로드되고 Browse 목록도 npm 키워드 기반으로 자동 수집됩니다.
- 워크스페이스 격리가 폴더와 브랜치 분리에 그치며 에이전트의 신규 워크스페이스 생성 도구에도 개수 상한이나 사용자 확인 절차가 없습니다.
- 스펙 검색이 형태소 분석 없는 단어 매칭 기반이라 한국어 스펙 작성 시 검색 품질 저하가 예상되며(추정), 자체 저장소의 스펙 파일들도 간결함을 강조한 지침과 달리 용량이 큰 편입니다.
- 배포 바이너리 크기가 큽니다. GitHub API로 확인한 v0.5.0 릴리스 자산 용량은 `thinkrail-darwin-arm64`가 235,276,352바이트, arm64 데스크톱 DMG가 66,522,309바이트입니다.

> **주의: 설치 전 반드시 확인해야 할 세 가지 기본 동작**
>
> 첫째, 공식 배포판은 첫 실행부터 기본 사용 이벤트와 오류 보고를 PostHog EU 서버로 보내며 비활성 옵션이 없습니다. 프롬프트와 코드는 제외된다고 명시되어 있으나 `--no-analytics` 플래그도 추가 데이터만 차단합니다. 둘째, 설치형 확장은 설치 즉시 호스트 프로세스 권한으로 실행되며 카탈로그 심사도 거치지 않습니다. 셋째, 공식 설치 스크립트를 `curl … | bash` 형태로 바로 실행하면 셸 설정 파일에 PATH 블록을 추가하므로 스크립트를 먼저 내려받아 확인한 뒤 `--no-modify-path` 옵션을 붙여야 합니다.

## 실무 활용 아이디어

아래 세 가지는 실제 구동 없이 문서 분석을 바탕으로 정리한 활용 구상입니다.

### 레거시 현대화 저장소에 스펙 그래프 파일 규칙만 이식하기

ThinkRail 앱을 설치하지 않아도 문서 구조는 그대로 가져올 수 있습니다. 이관 대상 저장소의 `AGENTS.md`에 스펙 관리 규칙을 적고 화면 단위로 `submodule-design` 문서를 배치해 권한 분기, 서버 검증, 상태 복원처럼 기존 코드에 숨은 정책을 기록합니다. 개별 이관 작업마다 task-spec을 열었다가 완료 시 `done`으로 닫으면 되며, Claude Code에는 `spec_*` 전용 도구가 없으므로 링크 무결성과 중복 id 검사는 간단한 검증 스크립트로 대체할 수 있습니다.

### 다중 화면 이관 작업을 git worktree 단위로 병렬 분리하기

주문 목록, 주문 상세, 엑셀 다운로드 세 화면을 각기 다른 워크스페이스와 브랜치로 나눠 에이전트 세 개에 병렬 배정하는 방식입니다. 작업 폴더가 분리되어 미완성 코드가 섞이지 않으나, 격리가 폴더 수준에 머물기 때문에 공용 디자인 토큰처럼 여러 화면이 동시에 수정하는 파일은 병합 시 충돌 조율이 필요합니다.

### 다단계 반박 검증을 거치는 PR 리뷰 스킬 구조 참고하기

번들 스킬인 `reviewing-a-pr`는 리뷰 절차를 intake, measuring, mapping, hunting, challenging, assessing, brief, posting 여덟 단계의 하위 문서로 분리합니다. 발견한 지적 사항마다 재현 또는 반박 검증을 거쳐 살아남은 항목만 요약본에 올리고 최종 GitHub 등록은 사용자 확인 후 `gh` CLI로 수행하므로 사내 코드 리뷰 스킬을 설계할 때 좋은 참고 사례가 됩니다.

## 검토 결론과 도입 판단 기준

ThinkRail이 내세우는 지속 개선의 실체는 별도 모델 학습이 아니라 설계 결정을 코드 옆 `SPEC.md`에 기록하고 반복 절차를 스킬과 확장 파일로 남기는 문서 규율입니다. 모든 산출물이 사람이 직접 읽고 수정할 수 있는 평문 파일로 남는다는 점은 명확한 장점이나, 규율 강제력이 프롬프트 지시에만 있고 공식 배포판의 상시 텔레메트리와 무심사 확장 구조를 감수해야 합니다.

이미 pi 에이전트를 주력으로 쓰거나 여러 에이전트를 worktree 단위로 병렬 운용하며 설계 근거를 저장소에 남기려는 팀에 적합합니다. Claude Code 중심 환경이라면 무거운 전체 IDE를 설치하기보다 스펙 그래프의 frontmatter 규칙과 brainstorming 인터뷰 흐름만 먼저 차용하는 편이 실용적입니다. 아래는 공식 문서 기준의 설치 및 실행 명령이며 이번 분석에서는 실행하지 않았습니다.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB. Orca 내부 Claude Code 에이전트 Opus 5.5로 문서와 코드를 열람하고 파일 통계를 집계함, ThinkRail 미설치 및 미실행 |
| 설치 및 첫 실행 | 미실행, 얕은 클론 소요 시간 3.68초 |
| 요구 사항, 문서 기준 | macOS 14+, `git`, 모델 제공자(pi 인증, JetBrains AI, OpenAI 호환 서버 중 택일). 소스 개발 시 Bun 1.4.4 및 Node 22.23.4 이상 |
| 라이선스 및 스타 | Apache-2.0, 스타 8,516개, 포크 545개 (2026-12-01). 저장소 생성 2026-07-08, 안정판 v0.5.0 (2026-11-27), 최신 나이틀리 v0.6.0-nightly.3 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/thinkrail` (74MB, `.git` 24MB, depth 1, 9970369) |
| 작업 폴더 | `~/Desktop/Dev/OSS/work/thinkrail`, 로그 6개, 도식 HTML 3개, 이미지 5장 |
| 폴더 밖에 남은 것 | 없음, 도식 캡처에 사용한 기존 uv 및 Playwright 캐시 외에 기동한 서버나 브라우저 창 없음 |
| 이미지 출처 | `00-official-workbench-light.png`, `01-official-specs-light.png`: [공식 README 이미지](https://github.com/JetBrains/thinkrail/tree/9970369bc1b09b15897440dcf30b2ecf361c88d5/.github/readme-assets), `.github/readme-assets/` 라이트 테마 본, Apache-2.0. `02-spec-task-code.png`, `03-workspaces.png`, `04-extensions.png`: 공식 문서와 스펙을 바탕으로 작성해 헤드리스로 캡처한 자체 도식. 블로그 내 다크 테마 스크린샷은 제외했으며 전체 목록은 `work/thinkrail/image-sources.txt`에 기록함 |
| 주요 열람 파일 | `README.md`, `goal-and-requirements.md`, `architecture.md`, `packages/spec-graph/`(SPEC.md, core/SPEC.md, skills, index.ts), `packages/pi-thinkrail-workflow/`(SPEC.md, skills/), `packages/server/src/workspaces/SPEC.md`, `agent/SPEC.md`, `analytics/SPEC.md`, `auth/SPEC.md`, `extensions/installed/SPEC.md`, `host/planReview.SPEC.md`, `thinkrail-extensions/SPEC.md`, `packages/pi-subagents/SPEC.md`, `apps/cli/SPEC.md`, `apps/website/content/blog/*`, `apps/website/content/docs/build-an-extension`, `install.sh` |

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
