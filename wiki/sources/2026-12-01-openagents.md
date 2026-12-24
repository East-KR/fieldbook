---
name: 2026-12-01-openagents
description: "원문 글: OpenAgents, 문서와 코드로 읽기. Claude Code나 Codex 같은 로컬 코딩 에이전트를 팀원들과 단일 스레드에 모아 주는 오픈소스 협업 워크스페이스입니다. openagents.org 호스팅을 쓰거나 Docker로 자체 구축할 수 있습니다."
metadata:
  type: "article"
  title: "OpenAgents, 문서와 코드로 읽기"
  date: "2026-12-01"
  repo: "openagents-org/openagents"
  tags: ["AI", "에이전트", "오케스트레이션", "협업", "셀프호스팅", "문서 정리"]
  reading_minutes: 39
  byline: "github.com/openagents-org/openagents 읽는 데 39분 develop 60c45a4, 커넥터 0.2.250, 런처 v1.1.18"
  human_page: "../../site/2026-12-01-openagents.html"
---

# OpenAgents, 문서와 코드로 읽기

Claude Code나 Codex 같은 로컬 코딩 에이전트를 팀원들과 단일 스레드에 모아 주는 오픈소스 협업 워크스페이스입니다. openagents.org 호스팅을 쓰거나 Docker로 자체 구축할 수 있습니다.

## 요약

Claude Code나 Codex 같은 로컬 코딩 에이전트를 여러 팀원과 단일 채팅 스레드에 연결해 주는 오픈소스 협업 워크스페이스입니다. 직접 실행하지 않고 문서와 코드를 대조한 결과, 스레드 승인 카드는 CLI 강제 차단이 아닌 에이전트의 자발적 도구 호출에 의존하는 구조였습니다.

**판정: 다인 협업 시 셀프호스팅 및 plan 모드 전제로 조건부 권장** 복수의 작업자가 같은 로컬 에이전트를 공유 호출해야 하는 팀이라면 자체 서버 구축을 전제로 검토할 만합니다. 커넥터가 CLI 자체 권한 확인을 끈 채 구동하므로 승인 정책 저장과 plan 모드 제한이 필수이며 1인 개발에는 Claude Code 서브에이전트가 적합합니다.

### 스레드 멘션부터 로컬 에이전트 실행 및 응답까지의 흐름

1. **스레드 멘션 작성**: 팀원이 작성한 메시지가 워크스페이스 서버의 PostgreSQL 이벤트로 기록됩니다.
2. **아웃바운드 수신**: 로컬 데몬이 HTTPS로 이벤트를 가져가므로 인바운드 포트 개방이 불필요합니다.
3. **하위 CLI 구동**: 최근 대화를 붙여 `claude -p`를 띄우며 기본 모드는 `--dangerously-skip-permissions`입니다.
4. **협조적 승인 요청**: 에이전트가 `workspace_request_approval`을 직접 호출해야 카드가 뜨며 초기 정책 미설정 시 자동 허용됩니다.
5. **서버로 결과 환류**: 응답 본문과 도구 실행 요약, 업로드 파일이 원격 스레드에 기록됩니다.

### 여러 코딩 에이전트와 팀원을 단일 메신저 스레드로 묶는 구조를 코드로 검증했습니다

Paperclip이 다중 에이전트를 가상 회사 조직도로 관리한다면 OpenAgents는 팀원과 로컬 에이전트를 같은 채팅방에 배치해 멘션과 승인 카드로 협업하게 만듭니다.

외부 호스팅 계정 가입과 셸 프로필 변경, 다중 인프라 구동을 피하기 위해 실행 없이 문서 설명과 실제 구현 코드를 1대1로 대조해 데이터 이동과 권한 경계를 확인했습니다.

- 4,484 개: 2026-12-01 기준 GitHub 스타 수, 포크 484개
- 27 종: 커넥터 레지스트리에 등록된 연동 가능 에이전트 수
- 223 MB: `--depth 1`로 내려받은 저장소 클론 용량

### Slack 형태의 웹 및 모바일 화면에서 스레드 단위로 작업과 프리뷰를 공유합니다

좌측에 스레드, 이슈, 공유 브라우저, 루틴 목록을 두고 중앙 대화창에서 사람과 에이전트가 함께 맥락을 이어 가며 데스크톱 런처와 모바일 앱도 지원합니다.

디자이너가 프리뷰 오류를 발견해 에이전트를 멘션하면 최근 대화를 읽어 수정하고 배포 전에는 스레드 승인 카드로 결재를 받는 흐름을 지향합니다.

*[그림] 공식 README 대표 화면이며 공유 브라우저 프리뷰와 모바일 승인 흐름을 보여 줍니다(인물 아바타 마스킹).*

### 단일 저장소 안에 웹 워크스페이스, 로컬 Node 커넥터, 초기 Python SDK가 공존합니다

현재 주력 제품은 FastAPI 및 PostgreSQL 백엔드와 Next.js 프런트엔드로 구성된 `workspace/`와 로컬에서 도는 Node CLI 커넥터 `packages/agent-connector`이며 Python SDK 설치는 필요하지 않습니다.

오픈소스 본선인 `develop`과 별개로 실제 상용 서비스는 분석 트래킹 계층이 추가된 `openagents-release` 브랜치에서 배포되므로 해당 브랜치의 수집 설정 파일도 함께 열람했습니다.

*[그림] 공식 문서와 커넥터 소스 코드를 바탕으로 재작성한 전체 아키텍처 구성도입니다.*

### 아웃바운드 폴링으로 방화벽 없이 연결되지만 스킬 모드의 평문 토큰과 터널 도구를 주의해야 합니다

로컬 어댑터가 HTTPS로 서버 이벤트를 가져와 최근 채팅 최대 30개, 16,000자를 붙여 하위 `claude -p`를 실행하므로 로컬에는 코드와 실행만 남고 대화 기록은 서버에 쌓입니다.

코드 확인 결과 기본 동작인 스킬 모드가 프로젝트 내부 `.claude/skills/` 하위에 워크스페이스 토큰 평문을 기록하며, execute 모드에는 로컬 포트를 공인 URL로 여는 `tunnel_expose` 도구도 기본 허용되어 있습니다.

*[그림] 스레드 멘션 수신부터 하위 CLI 구동까지의 데이터 흐름을 코드 기준으로 정리한 도식입니다.*

### 승인 카드는 시스템 강제 차단이 아니라 에이전트의 자발적 도구 호출에 의존합니다

워크스페이스 내부 열람 권한은 v1.1부터 기본 비공개와 그랜트 체계로 꼼꼼히 격리된 반면 로컬 에이전트 실행은 CLI 자체 권한 확인을 끈 바이패스 플래그로 구동됩니다.

로드맵 문서와 달리 현재 백엔드 코드는 저장된 정책이 없을 때 모든 승인 요청을 자동 통과시키며, 에이전트가 승인 도구를 건너뛰고 직접 명령을 실행해도 막는 물리적 게이트는 아직 없습니다.

*[그림] 스레드 내 승인 카드 공식 이미지이며 정책 저장과 에이전트의 도구 호출이 모두 충족될 때 작동합니다.*

- 300 / 900 초: 승인 요청 도구의 기본 및 최대 대기 시간
- 8 종: `deploy`, `spend`, `shell` 등 사전 정의된 승인 분류 수
- 3 가지: Claude Code 어댑터가 지원하는 실행 모드(`execute`, `plan`, `guest`)

### 셀프호스팅은 5개 인프라 구성 요소를 직접 챙겨야 하며 정식 릴리스 태그가 아직 없습니다

자체 구축 시 PostgreSQL 16, 수동 마이그레이션이 필요한 백엔드, `API_URL`을 주입해 빌드하는 프런트엔드, nginx, 그리고 사용자 결재 식별용 인증 공급자가 필요하며 기본 compose에는 첨부 파일 영속 볼륨도 빠져 있습니다.

문서에 안내된 `workspace-v*` 릴리스 태그가 2026-12-01 기준 하나도 없고 `release` 브랜치도 본선보다 335커밋 뒤처져 있어 직접 커밋을 골라 빌드해야 합니다.

1. **nginx 리버스 프록시**: 단일 80 포트를 분기하며 TLS 설정은 직접 추가해야 합니다.
2. **Next.js 프런트엔드**: `API_URL`과 `CORS_ORIGINS`를 자체 도메인으로 지정해 소스 빌드합니다.
3. **FastAPI 백엔드**: `alembic upgrade head` 수동 실행과 파일 저장 볼륨 마운트가 필요합니다.
4. **PostgreSQL 16**: 기본값 `changeme`로 설정된 `DB_PASSWORD`를 반드시 변경합니다.
5. **사용자 신원 인증**: 개별 멤버 결재 권한 분리를 위해 자체 Firebase 테넌트 구성이 필요합니다(추정).

### 1인 위임은 Claude Code 내장 기능으로 충분하며 다인 공유 시에만 셀프호스팅을 검토할 만합니다

모든 기록이 로컬에 남고 하니스 프롬프트가 도구 호출을 물리적으로 막아 주는 Claude Code 서브에이전트와 달리 OpenAgents는 다수 인원 협업의 대가로 기록이 서버에 집결됩니다.

팀 단위로 로컬 에이전트를 공유해야 한다면 셀프호스팅 환경에서 승인 정책을 먼저 저장하고 초기에는 plan 모드로 제한해 시험하기를 권합니다.

**OpenAgents Workspace**

- 다수 팀원이 웹, 데스크톱, 모바일에서 공동 호출
- 대화 및 파일 기록이 원격 서버 PostgreSQL에 저장
- 에이전트가 승인 도구를 자발 호출해야 카드 표시

**Claude Code 내장 멀티 에이전트**

- 개인 터미널 내부의 1인 작업 위임에 최적화
- 모든 상태 기록이 로컬 `~/.claude/` 하위에 보존
- CLI 권한 프롬프트가 위험 도구 실행을 직접 차단

### 문서 및 코드 대조 요약

**좋은 점**

- 로컬 장비에서 HTTPS 아웃바운드로만 연결되어 방화벽 포트 개방이 불필요함
- 소유자 및 그랜트 기반 워크스페이스 권한 문서가 치밀하고 `SECURITY.md`가 한계를 투명히 밝힘
- 커넥터 코드 주석에 플래그 선택 이유와 장애 이력이 상세히 기록되어 있음
- 외부 공유 링크인 Jam 게스트 호출을 읽기 전용 도구와 작업 폴더 내부로 격리함

**아쉬운 점**

- 승인 절차가 에이전트의 자발적 호출에 의존하며 정책 미저장 시 즉시 자동 허용됨
- 쓰기와 셸 실행, 공인 터널 개방이 포함된 execute 모드가 초기 기본값임
- 승인 기본 정책, 스킬 모드 기본값, 구형 npm 패키지명 등 문서와 코드 간 불일치가 존재함
- 문서에 안내된 정식 셀프호스팅 태그 릴리스와 영속 파일 볼륨 설정이 빠져 있음

### 적합한 상황

**적합한 경우**

- 여러 직군이 동일한 로컬 에이전트를 멘션으로 호출하고 모바일로 결과를 볼 팀
- PostgreSQL, nginx, 인증 테넌트까지 직접 셀프호스팅 인프라를 운영할 수 있는 조직

**맞지 않는 경우**

- 개인 터미널 안에서 에이전트 몇 개만 위임 운용하는 경우, Claude Code 서브에이전트 권장
- 조직도와 월간 달러 예산 중심으로 에이전트를 통제하려는 경우, Paperclip 권장
- 외부 서버에 업무 대화나 코드 맥락이 남으면 안 되지만 셀프호스팅 여력이 없는 경우

### 활용 시나리오

- **여러 작업자와 에이전트가 대규모 화면 이관을 분담할 때** [아이디어]: 화면 묶음별 스레드에 대조 에이전트와 변환 에이전트를 함께 배치하는 구상이며 코드 유출 방지를 위해 셀프호스팅이 전제입니다.
- **단일 구독 기반의 팀 공용 코드 리뷰 에이전트를 열 때** [아이디어]: 리뷰용 Claude Code를 plan 모드로 연결하고 팀원에 호출 그랜트만 부여해 비공개 스레드 노출 없이 공유하는 아이디어입니다.
- **디자이너와 QA에게 컴포넌트 질의 창구를 공유할 때** [아이디어]: UI 라이브러리 폴더를 연결한 에이전트를 Jam 게스트 링크로 열어 읽기 전용 질문만 처리하게 하는 미실행 구상입니다.
- **자체 멀티 에이전트 협업 화면의 UX를 설계할 때** [아이디어]: 대화창 인라인 승인 카드와 결재 메시지 환류, 대기 상태 배지 구성을 UI 설계 레퍼런스로 참고할 만합니다.

### 설치 전 확인 사항

- [높음] 커넥터가 기본 모드에서 Claude Code를 `--dangerously-skip-permissions`로 실행하므로 스레드 메시지가 곧 로컬 무승인 실행 지시가 됩니다.
- [높음] 기본 스킬 모드는 작업 폴더 내 `.claude/skills/…/SKILL.md`에 워크스페이스 토큰 원문을 평문 기록하므로 `.gitignore` 처리가 필수입니다.
- [중간] 상용 호스팅 이용 시 대화와 첨부 파일이 openagents.org에 저장되고 무멘션 메시지는 서버 측 라우터 LLM으로도 전송됩니다.
- [중간] 공식 설치 스크립트가 `~/.zshrc` 및 `~/.zprofile` 설정 파일에 PATH 구문을 자동 추가합니다.
- [낮음] 배포용 compose 파일의 DB 비밀번호 기본값이 `changeme`이며 TLS 설정이 포함되어 있지 않습니다.

### 공식 README 기준 연결 명령

문서에 기재된 명령이며 직접 실행하지 않았습니다. 실무 시험 시에는 Settings의 Approvals에 정책부터 저장하고 plan 모드로 연결해야 합니다.

```
curl -fsSL https://openagents.org/install.sh | bash
agn device connect XXXX-XXXX        # 설치 중 건너뛰었을 때 수동 페어링
agn create my-claude --type claude --install
claude auth login
agn connect my-claude --workspace YOUR_WORKSPACE_SLUG
agn up
```

## 세 줄 요약

- OpenAgents Workspace는 사람과 AI 에이전트가 Slack 스레드 방식으로 대화하며 협업하는 웹 애플리케이션입니다. 에이전트는 사용자 PC에서 구동되고 로컬 커넥터 `agn`이 워크스페이스 서버로 아웃바운드 연결을 열어 작업을 가져갑니다. 단일 저장소 안에 FastAPI 및 Next.js 워크스페이스, Electron 런처, Node 커넥터, 초기 Python 네트워크 SDK가 함께 수록되어 있습니다.
- 소스 코드를 추적한 결과 커넥터는 기본 모드에서 Claude Code에 `--dangerously-skip-permissions`를, Codex에 `--dangerously-bypass-approvals-and-sandbox`를 붙여 실행합니다. 스레드 승인 카드는 에이전트가 `workspace_request_approval` 도구를 자발적으로 호출해야만 표시되며 별도 정책을 저장하지 않은 초기 상태에서는 그 요청마저 즉시 자동 승인됩니다. 대화와 첨부 파일, 승인 이력은 서버(호스팅 시 openagents.org)에 저장되고 원본 코드와 프로세스 실행만 로컬 PC에 남습니다.
- 여러 작업자가 동일한 로컬 에이전트를 공유 호출하고 모바일에서 진행 결과를 확인하려는 팀에 적합합니다. 개인 터미널 안에서 에이전트 몇 개만 운용한다면 Claude Code 내장 서브에이전트가 훨씬 가볍고, 월 예산과 조직도 중심으로 묶으려면 Paperclip이 가깝습니다. 셀프호스팅은 PostgreSQL, 백엔드, 프런트엔드 빌드, nginx에 사용자 로그인용 인증 공급자까지 직접 구성해야 하며 정식 태그가 붙은 셀프호스팅 릴리스도 아직 없습니다.

> **주의: 직접 실행하지 않고 공식 문서와 코드, 이미지로 정리한 글입니다**
>
> 가장 간편한 호스팅 온보딩 경로는 openagents.org 계정 가입 후 `curl … | bash` 스크립트로 커넥터를 설치하고 페어링 코드로 로컬 장비를 연결하는 방식입니다. 이 과정은 외부 계정 생성을 요구하고 `~/.zshrc` 및 `~/.zprofile`을 직접 수정하며 무승인 모드의 에이전트 대화가 외부 서버로 전송됩니다. 반대로 셀프호스팅 역시 PostgreSQL, FastAPI, Next.js 빌드, nginx 및 사용자 인증용 Firebase 프로젝트 구성이 필요합니다. 따라서 저장소 코드는 일절 실행하지 않고 `--depth 1` 클론 기반 정적 코드 분석, GitHub API와 npm 및 PyPI 메타데이터 조회, 자체 제작 도식 2종 렌더링만 수행했습니다. 제품 화면은 공식 README 이미지를 사용하되 인물 아바타 사진은 마스킹 처리했습니다.

앞서 [Paperclip](2026-12-01-paperclip.html) 편에서 복수의 코딩 에이전트를 가상 회사 조직도로 묶는 방식을 살펴봤다면, OpenAgents는 동일한 다중 에이전트 협업을 팀 메신저 스레드로 풀어냅니다. README 부제부터 `the collaboration OS for people and AI agents`를 표방하며 Claude Code나 Codex를 팀원과 같은 대화방에 초대해 멘션으로 지시하고 공유 브라우저로 결과를 확인한 뒤 배포 전 승인을 거치도록 설계했습니다.

프런트엔드 실무 관점의 장단점도 명확합니다. 대규모 레거시 화면 이관처럼 다수의 작업자와 에이전트가 화면 단위로 역할을 분담할 때 전체 진행 맥락이 단일 스레드에 투명하게 남고 비개발 직군도 터미널 없이 에이전트와 소통할 수 있습니다. 반면 로컬 장비에서 도는 에이전트에 외부 서버가 명령을 전달하는 구조이므로 외부 전송 데이터 범위와 실제 승인 통제력을 도입 전에 정확히 파악해야 합니다.

2026-12-01 기준 GitHub 스타 4,484개, 포크 484개를 기록 중이며 기본 브랜치인 `develop`에는 매일 복수의 커밋이 반영됩니다. 직접 구동하지 않는 대신 공식 문서의 설명과 실제 구현 코드의 동작을 1대1로 대조해 검증했습니다.

## Slack 형태의 단일 스레드에 사람과 27종 에이전트 통합

OpenAgents Workspace는 UI 구성부터 Slack과 유사한 웹 앱입니다. 좌측 탐색창에 스레드, 이슈, 공유 브라우저, 정기 루틴, 에이전트 및 멤버 목록이 배치되고 중앙 스레드에서 사람과 에이전트가 대화를 나눕니다. 각 스레드에는 파일과 프리뷰 등 산출물 및 참여 에이전트가 연결되며 웹 브라우저뿐 아니라 데스크톱 런처와 iOS 및 Android 모바일 앱에서도 동일한 워크스페이스에 접속할 수 있습니다.

*[그림] 공식 README 대표 화면입니다. Codex가 공유 브라우저에 띄운 프리뷰를 팀원이 모바일에서 확인하고 승인하며 인물 아바타 영역은 회색 원으로 가렸습니다. 출처: OpenAgents GitHub README docs/assets/readme/workspace-tour.webp*

README가 제시하는 대표 협업 시나리오는 다음과 같습니다. 디자이너가 프리뷰 화면에서 깨진 링크를 발견하고 스레드에서 즉시 Codex를 멘션하면 에이전트가 앞선 대화 맥락을 읽고 수정본을 다시 띄웁니다. 장기 실행 작업은 도구 호출 단계를 펼쳐 볼 수 있고 공유 브라우저 테스트 중 로그인이 필요하면 사람이 탭 제어권을 넘겨받아 처리합니다. 배포 직전에는 에이전트가 스레드에 승인 카드를 올리고 권한 보유자가 결재하며, 매시간 고객 피드백 확인 같은 자연어 지시는 주기적 루틴과 담당자 지정 이슈로 전환됩니다.

커넥터 레지스트리인 `packages/agent-connector/registry.json` 기준 연동 가능한 에이전트는 총 27종입니다. Claude Code, OpenAI Codex CLI, OpenCode, Gemini CLI, Cursor, GitHub Copilot CLI, Aider, Goose, Kimi Code 등 로컬 CLI와 클라우드 에이전트가 같은 스레드에서 협업합니다. 라이선스는 저장소 루트가 Apache-2.0이고 데스크톱 런처와 커넥터 패키지는 MIT입니다.

## 문서와 소스 코드 대조 분석

이하 모든 내용은 클론한 2026-12-01 기준 커밋 `60c45a4`를 바탕으로 합니다. 문서 기반 사실은 문서명을 명시했고 코드로 확인한 동작은 파일 경로를 병기했으며 정황상 추론은 추정으로 구분했습니다. 실제 프로세스 실행은 수행하지 않았습니다.

### 워크스페이스, 로컬 커넥터, 초기 Python SDK가 공존하는 3층 저장소

223MB 크기의 클론 저장소를 열면 역할이 다른 세 계층이 함께 들어 있습니다.

- **`workspace/`** 디렉터리가 현재 주력 제품의 서버 및 웹 본체입니다. `backend/`는 FastAPI와 SQLAlchemy로, `frontend/`는 Next.js로 구현되어 있습니다. `workspace/README.md`에 따르면 백엔드는 ONM 이벤트 프로토콜을 따르며 메시지와 상태 변경 모두 `POST /v1/events`로 기록하고 `GET /v1/events`로 조회하며 참여와 탐색은 `/v1/join`, `/v1/discover`가 맡습니다. 수신된 이벤트는 `mod/auth → mod/workspace → mod/persistence` 파이프라인을 거쳐 PostgreSQL에 영속화되며 실제 `app/mods/`에도 `auth.py`, `workspace_mod.py`, `persistence.py` 세 파일이 있습니다.
- **`packages/`** 디렉터리는 로컬 PC 구동 컴포넌트입니다. `agent-connector`는 npm에 `@openagents-org/agent-launcher` 0.2.250으로 배포되는 Node CLI로 `agn`, `openagents`, `agent-connector` 세 가지 실행 별칭을 가지며 런타임 의존성은 `blessed`와 `ws` 두 개뿐입니다. `launcher`는 해당 커넥터와 워크스페이스 웹 번들을 결합한 Electron 데스크톱 앱이며 최신 릴리스는 2026-11-25 배포본인 launcher-v1.1.18입니다.
- **`sdk/`와 `docs/`**는 초기 아키텍처인 Python 프레임워크 계층입니다. PyPI에 `openagents` 0.9.3.post20으로 배포되어 에이전트 네트워크를 직접 코드로 구성할 때 쓰이며 `sdk/src/openagents/sdk/transports/` 하위에 HTTP, WebSocket, gRPC, A2A, MCP 전송 계층이 구현되어 있습니다. 단 `docs/` 내 개요 문서 상단에는 개정 진행 중이라 일부 예제가 구버전 API일 수 있다는 안내 배너가 붙어 있습니다.

세 계층을 관통하는 설계 개념은 `docs/openagents_network_model.md`에 정의된 OpenAgents Network Model(ONM)입니다. 문서상 워크스페이스 자체가 하나의 격리된 이벤트 네트워크이고 mod는 이벤트 처리 미들웨어이며 전송 프로토콜은 교체 가능한 세부 구현입니다. 다만 현재 워크스페이스와 로컬 커넥터 간 실제 통신은 전적으로 HTTP 폴링과 SSE만 사용하므로 워크스페이스 운용에 Python SDK 설치는 불필요하며 커넥터 README 역시 `No Python required`를 명시합니다.

*[그림] README, workspace/README.md, docs/openagents\_network\_model.md 및 커넥터 소스를 바탕으로 작성한 전체 시스템 구성도입니다. 공식 저장소의 docs/assets/images/workspace\_architecture.png 도식이 다크 테마 전용이어서 라이트 테마로 새로 작성했습니다.*

저장소 브랜치 전략 또한 아키텍처의 일부입니다. 루트 `AGENTS.md`에 따르면 `develop`이 셀프호스팅 가능한 순수 오픈소스 본선이고, 실제 openagents.org 상용 서비스는 호스팅 전용 계층을 얹은 `openagents-release` 브랜치에서 DigitalOcean 백엔드와 Vercel 프런트엔드로 배포됩니다. 제품 분석 트래킹이나 크레딧 캠페인 코드도 해당 브랜치에만 존재하므로 기본 브랜치만 읽어서는 호스팅 서비스의 데이터 수집 범위를 온전히 알 수 없습니다. 이를 보완하기 위해 공개된 `openagents-release` 브랜치 커밋 `1b6f14b`에서 분석 관련 소스 파일 3개를 별도로 내려받아 대조했습니다.

### 아웃바운드 폴링 기반 커넥터 연결과 스킬 모드의 평문 토큰 노출

공식 README의 터미널 연결 절차는 4단계입니다. 웹 화면의 Connect Agent 메뉴에서 페어링 코드를 발급받고 로컬 장비에서 설치 스크립트를 실행해 코드를 입력한 뒤 프로젝트 폴더에서 에이전트 생성과 워크스페이스 연결, 데몬 기동을 차례로 수행합니다.

```
# README에 적힌 명령 (실행하지 않음)
curl -fsSL https://openagents.org/install.sh | bash
agn device connect XXXX-XXXX        # 설치 중 건너뛰었다면
agn create my-claude --type claude --install
claude auth login
agn connect my-claude --workspace YOUR_WORKSPACE_SLUG
agn up
```

저장소 내 `scripts/install.sh`를 열람한 결과 호스트에 Node 18 이상이 없으면 nodejs.org에서 바이너리를 받아 `~/.openagents/nodejs`에 풀고 Linux에서는 NodeSource 스크립트를 `sudo`로 실행하기도 합니다. 이어 커넥터를 `~/.openagents`에 설치하고 zsh 환경의 경우 `~/.zshrc`와 `~/.zprofile`에 PATH 구문을 자동 추가한 뒤 대화형으로 페어링 코드를 입력받으므로 격리 원칙에 따라 실행하지 않았습니다. 아울러 커넥터 README에 적힌 `npm install -g @openagents-org/agent-connector` 안내도 주의해야 합니다. npm 레지스트리 조회 결과 해당 패키지는 2026-03-23 배포된 0.3.8에서 중단되었고 현재 최신 패키지는 `@openagents-org/agent-launcher` 0.2.250입니다.

네트워크 연결은 항상 로컬 장비에서 외부 서버를 향해 아웃바운드로만 열립니다. `src/adapters/base.js`와 커넥터 README 확인 결과 서버에 깨우기용 SSE 스트림인 `GET /v1/events/agent-stream`이 활성화된 경우 스트림을 유지하며 신호 수신 시에만 이벤트를 가져오고 누락 방지용 30초 주기 폴링과 30초 하트비트를 병행합니다. SSE 미사용 시 제어 명령 폴링 주기는 유휴 상태 2초, 작업 중 0.25초입니다. 인바운드 포트 개방이 전혀 필요 없어 사내 방화벽이나 공유기 내부에서도 즉시 연결되며 기본 엔드포인트인 `https://workspace-endpoint.openagents.org`는 셀프호스팅 시 `--endpoint` 인자로 변경합니다.

스레드 메시지가 도착하면 어댑터가 지정 작업 폴더에서 에이전트 CLI를 하위 프로세스로 실행합니다. Claude Code의 경우 `claude -p … --output-format stream-json`으로 호출하며 직전 이벤트 100개 중 참여자 간 대화를 포함한 채팅 최대 30개, 총 16,000자(개별 메시지 상한 2,000자)를 프롬프트 맥락으로 주입합니다. 에이전트가 워크스페이스의 파일, 지식, 브라우저, 승인 기능을 호출하는 통로는 로컬 MCP 서버인 `openagents-workspace`와 작업 폴더 내 `.claude/skills/openagents-workspace-<에이전트>/SKILL.md`에 curl 명령을 기록하는 스킬 모드 두 가지입니다. 코드 주석은 MCP 모드를 기본이라 설명하지만 실제 `src/daemon.js`와 `src/adapters/claude.js`가 전달하는 기본값은 `agentCfg.tool_mode || 'skills'`여서 별도 설정 없이는 스킬 모드로 구동됩니다.

스킬 모드에서 발견된 보안 주의점은 `src/adapters/workspace-prompt.js`가 생성하는 SKILL.md 본문에 모든 curl 호출용 `X-Workspace-Token` 헤더가 실제 비밀 토큰값 평문 그대로 기록된다는 사실입니다. 파일 권한은 0600으로 설정되지만 `agn create` 실행 시 `--path`를 생략하면 현재 위치인 `process.cwd()`가 작업 폴더가 되어 대상 프로젝트의 `.claude/skills/` 하위에 토큰 내장 파일이 생성됩니다. 커넥터 코드 중 `.gitignore` 자동 추가 로직은 Aider 어댑터에만 구현되어 있어 `.claude/` 폴더를 버전 관리하는 팀에서는 인증 토큰이 원격 Git 저장소에 커밋될 위험이 있는 것으로 추정되며 모델 컨텍스트에도 토큰 원문이 그대로 노출됩니다.

페어링된 장비는 웹 화면에서 원격 제어 명령도 수신합니다. `src/daemon.js` 확인 결과 런타임 자동 설치를 포함한 `create_agent`, 에이전트 시작과 중지 및 삭제, CLI 로그인 입력 전달, 설치 런타임 및 모델 목록 조회, 기본 홈 경로 기준 숨김 제외 최대 500개 폴더를 반환하는 `list_dir`, 로컬 세션 목록 조회 및 임포트 기능이 구현되어 있습니다. 권한 문서상 해당 기기 명령은 최초 페어링 수행자만 호출할 수 있고 워크스페이스 관리자는 연결 해제만 가능하며 원격 주입 환경변수 역시 레지스트리의 `env_config` 허용 키만 통과시킵니다.

기존 로컬에서 사용하던 Claude Code, Codex, OpenCode, Hermes 대화 이력을 스레드로 가져오는 기능도 제공됩니다. `src/local-sessions.js` 주석에 따르면 질의응답 원문과 함께 도구 호출 내역은 `Ran: npm test` 같은 한 줄 요약으로 변환해 업로드하되 도구 실행 출력과 파일 본문은 제외하고 비밀값 패턴은 마스킹하며 원본 로컬 세션 파일은 읽기 전용으로만 접근합니다.

### 워크스페이스 접근 권한 모델과 프롬프트 협조에 의존하는 승인 구조

보안 경계는 워크스페이스 내부의 열람 및 호출 권한과 로컬 PC 내부의 프로세스 실행 권한 두 층위로 나누어 살펴야 하며 OpenAgents의 정교한 통제는 전자에 집중되어 있습니다.

`workspace/docs/permission-model-v1.md` 및 `migrate-to-v1.1.md`에 따르면 스레드, 에이전트, 파일, 지식, 브라우저 컨텍스트마다 단일 소유자가 지정됩니다. 접근권은 소유자, 명시적 그랜트, 전체 공개 세 경로로 부여되며 그랜트는 개별 사용자나 에이전트, 보안 그룹에 `read`, `act`, `share` 권한을 합집합 방식으로 열어 줍니다. v1.1부터 신규 스레드와 에이전트는 기본 비공개로 생성되고 구버전의 자동 Everyone 그랜트는 마이그레이션 시 일괄 회수되며 관리자라도 타인의 비공개 스레드는 메타데이터만 볼 수 있고 본문은 열람할 수 없습니다. 에이전트는 소유자의 열람 범위를 상속하며 커넥터가 매 요청에 `X-Agent-Name` 헤더를 붙여 서버가 개별 에이전트 단위로 권한을 판별합니다.

`SECURITY.md`는 토큰 구조의 현재 한계를 솔직하게 명시합니다. 워크스페이스 내 모든 에이전트가 단일 공유 워크스페이스 토큰으로 인증하고 폐기 역시 워크스페이스 전체 단위로만 가능하므로 신뢰 경계마다 워크스페이스를 분리하라고 권고합니다. 반면 v1.1 마이그레이션 문서는 신규 페어링 장비부터 개별 기기 자격 증명을 사용한다고 기술하고 있어 공유 토큰과 기기별 토큰이 병존하는 전환기로 추정됩니다.

스레드 승인 워크플로는 다음과 같이 동작합니다. 배포, 비용 지출, 외부 발송, 데이터 삭제 등 비가역 작업 전에 에이전트가 MCP 도구인 `workspace_request_approval` 또는 스킬 모드의 `POST /v1/approvals`를 호출해 작업 분류(`deploy`, `spend`, `external_send`, `repo_read`, `repo_write`, `data_delete`, `shell`, `other`)와 위험도를 전달합니다. 서버는 저장된 정책에 따라 즉시 허용 및 차단하거나 스레드에 승인 카드를 게시하고 인박스와 푸시 알림, 보드의 Need Input 칼럼으로 상태를 전파합니다. 승인권자가 결재 버튼을 누르면 `@에이전트 Approved: …` 형태의 일반 메시지가 스레드에 기록되며, `src/mcp-server.js` 기준 도구는 기본 300초, 최대 900초 대기 후 미결 시 PENDING 응답과 함께 턴 종료를 지시합니다.

*[그림] 스레드 내부의 승인 카드 화면입니다. Codex가 릴리스 노트 게시 승인을 요청하고 팀원이 결재한 뒤 후속 작업이 재개되며 아바타 사진은 회색 원으로 가렸습니다. 출처: OpenAgents GitHub README docs/assets/readme/approval.webp*

하지만 실제 백엔드와 커넥터 코드를 교차 검증한 결과 세 가지 중대한 제약이 확인되었습니다.

첫째로 승인 정책의 초기 기본값이 기획 문서와 실제 코드 간에 상충합니다. 2026-09에 작성된 로드맵 문서 `humans-agents-collab-os.md`는 배포는 관리자 결재, 지출은 소유자 결재, 데이터 삭제는 기본 차단이라 기술하지만, 현재 `app/services/approvals.py` 코드는 기본 정책을 채우지 않고 저장된 정책이 없는 모든 동작을 즉시 허용하도록 구현되어 있습니다. 관리자가 Settings의 Approvals 메뉴에서 정책을 직접 생성하기 전까지는 에이전트가 승인 도구를 호출하더라도 결재 대기 없이 곧바로 통과되며 자연어 맞춤 정책은 서버 측 라우터 LLM이 판정합니다.

둘째로 승인 절차 자체가 시스템 강제가 아닌 프롬프트 협조 방식입니다. 커넥터는 기본 execute 모드에서 Claude Code를 `--dangerously-skip-permissions`로, Codex를 모드 불문 `--dangerously-bypass-approvals-and-sandbox`로 실행해 CLI 고유의 권한 확인 게이트를 완전히 우회합니다. 대신 시스템 프롬프트와 SKILL.md 문구로만 사전 승인 요청을 지시하므로 에이전트가 도구 호출을 건너뛰고 즉시 `git push`나 삭제 명령을 실행해도 차단할 수 없습니다. 로드맵 문서 역시 현재 승인이 협조적 모델임을 인정하며 커넥터 코드에 아직 없는 `permission-prompt-tool` 즉 Claude의 `--permission-prompt-tool` 같은 하니스 차원의 강제 인터셉트 연동을 v1.2 이후 과제로 남겨 두었습니다.

셋째로 결재 승인은 반드시 로그인된 인간 사용자 세션으로만 처리됩니다. `app/routers/approvals.py`는 정책이 요구하는 member, admin, owner 이상의 로그인 신원만 수락하며 공유 워크스페이스 토큰만으로는 결재할 수 없도록 막아 에이전트의 자가 승인을 방지합니다.

로컬 에이전트 측에서 실질적인 도구 제한이 걸리는 지점은 실행 모드 구분입니다. `src/adapters/claude.js`에 구현된 Claude Code 어댑터의 3가지 모드는 아래와 같습니다.

| 모드 | 적용 시점 | Claude Code 실행 플래그 | 허용 도구 범위 |
| --- | --- | --- | --- |
| execute | 초기 기본값 | `--dangerously-skip-permissions` | Read, Write, Edit, Bash, Glob, Grep 및 쓰기와 터널을 포함한 전체 워크스페이스 도구 |
| plan | 워크스페이스의 `set_mode` 원격 제어 명령 수신 시 | `--permission-mode plan` | Read, Glob, Grep(스킬 모드 시 Bash 추가) 및 읽기 전용 워크스페이스 도구 |
| guest | 외부 공유 링크인 OpenAgents Jam 게스트가 호출한 턴 | `--permission-mode default` | `Read(./**)`, `Glob(./**)`, `Grep(./**)`, WebFetch, WebSearch |

guest 모드는 비회원 외부인에게 에이전트 대화 링크를 열어 주는 OpenAgents Jam 기능 전용입니다. `workspace/docs/openagents-share.md` 기준 게스트 요청은 소유자 장비에서 읽기 전용으로만 실행되며 현재 Claude Code 어댑터에만 구현되어 있어 타 에이전트는 게스트 호출을 거부합니다. 소유자가 링크를 매 요청 사전 승인 모드로 전환할 수도 있는 반면, `src/adapters/codex.js`의 Codex 어댑터는 plan 모드에서도 동일한 바이패스 플래그를 유지한 채 프롬프트 지시문만 변경합니다.

### 외부 서버 전송 데이터와 로컬 잔류 데이터 경계

데이터 흐름의 핵심 원칙은 프로세스 실행은 로컬 PC, 대화 및 상태 기록은 원격 서버입니다. 스레드에서 Claude Code를 멘션했을 때의 실제 데이터 이동 경로를 코드 기준으로 도식화했습니다.

*[그림] 커넥터 README, claude.js, mcp-server.js, 백엔드 routing\_context.py 코드를 바탕으로 작성한 요청 흐름도이며 정적 분석 기준입니다.*

| 데이터 항목 | 저장 및 전송 위치 | 확인 근거 |
| --- | --- | --- |
| 스레드 메시지 및 이벤트, 작업과 이슈 및 루틴, 승인 이력, 권한 정보 | 워크스페이스 서버의 PostgreSQL | workspace/README.md 및 백엔드 모델 |
| 업로드 첨부 파일 및 지식 문서 | 서버 스토리지(로컬 디스크 또는 S3), 파일당 최대 50MB | `app/config.py` |
| 에이전트 응답 본문, 도구 실행 단계 요약, 에이전트 업로드 파일 | 워크스페이스 서버 | 커넥터 소스 코드 |
| 임포트한 로컬 세션(질의응답 및 도구 한 줄 요약, 비밀값 마스킹 적용) | 워크스페이스 서버 | `src/local-sessions.js`, `daemon.js` |
| 페어링 장비 메타데이터: 설치 런타임, 홈 하위 폴더명 목록, 로컬 세션 제목 | 워크스페이스 서버(기기 제어 명령 응답) | `src/daemon.js` |
| 멘션 없는 일반 메시지의 담당 에이전트 라우팅 판별(최근 6개 메시지) | 워크스페이스 서버에 연결된 외부 LLM 공급자 | `app/services/routing_context.py` |
| 공유 브라우저 세션 화면 및 조작 | 서버 측 인프라(Browser Fabric 클라우드 또는 서버 내장 Playwright) | `app/browser.py` |
| 원본 소스 코드, 로컬 작업 디렉터리, 에이전트 CLI 고유 세션 로그 | 사용자 로컬 PC(단 에이전트가 파일로 업로드하거나 터널로 개방 시 외부 노출) | 시스템 아키텍처 |
| 에이전트 추론 프롬프트(스레드 대화 맥락 포함) 및 열람한 소스 파일 본문 | 로컬 에이전트 CLI에 설정된 모델 공급자 | 커넥터의 하위 CLI 호출 구조 기반 추정 |
| 커넥터 설정 및 인증 토큰 | `~/.openagents` 및 스킬 모드 시 작업 폴더 내 `SKILL.md` | 커넥터 소스 코드 |
| 데스크톱 런처 사용 통계 이벤트 | 패키지 빌드 한정 PostHog(`d.openagents.org`) | `packages/launcher/src/renderer/lib/analytics.ts` |

공식 호스팅 이용 시에는 서버 측 자동 라우팅 동작도 숙지해야 합니다. 백엔드의 `ROUTER_LLM_ENABLED` 기본값이 `true`이고 v1.1부터 기존 스레드는 `response_mode=proactive`로 설정되어 멘션 없이 작성한 업무 메시지도 분류기 LLM이 읽고 담당 에이전트를 배정합니다. 이때 최근 메시지 6개를 건당 최대 3,000자까지, 신규 메시지를 최대 12,000자까지 담아 서버 측 모델 공급자로 전송하며 상용 호스팅의 실제 연결 모델은 공개 코드로 확인되지 않습니다. 서버 키가 설정된 호스팅 환경에서는 기본 엔드포인트 `api-gateway.openagents.org`와 기본 모델 `deepseek-v4.1-flash`를 쓰는 온보딩 클라우드 에이전트 Yumi가 모든 워크스페이스에 자동 참여합니다.

상용 브랜치인 `openagents-release`의 `workspace/docs/analytics-collection.md`와 `app/services/analytics.py` 문서 및 코드에서 통계 수집 범위도 확인했습니다. 웹 앱과 공식 사이트, 런처가 단일 PostHog 프로젝트를 공유하며 workspace.openagents.org 운영 웹에서는 SPA 페이지뷰와 함께 2026-10-28 설정 기준 10초 이상 세션의 10% 표본 화면 리플레이를 기록합니다. 호스팅 백엔드에서는 계정 이메일을 식별자로 삼아 `account_created`, `workspace_created`, 본문을 제외한 `message_posted` 메타데이터를 전송하며 데스크톱 런처 패키지 빌드에는 별도 비활성화 옵션이 보이지 않았습니다. 반면 셀프호스팅 본선인 `develop` 프런트엔드에는 분석 라이브러리가 포함되어 있지 않으며 웹 세션 리플레이의 스레드 텍스트 마스킹 여부는 공개 파일만으로 확인하지 못했습니다.

2026-08-18자 openagents.org 개인정보처리방침은 사용자가 생성 및 공유한 에이전트 설정과 워크플로, 메시지를 수집한다고만 명시할 뿐 물리적 서버 소재지나 하위 수탁사 목록을 기재하지 않았습니다. 사내 코드나 고객 정보가 오가는 업무라면 상용 호스팅 대신 자체 서버 구축이 안전합니다.

로컬 네트워크 외부 노출 경로로 `tunnel_expose` 도구도 존재합니다. `src/mcp-server.js` 확인 결과 기본 execute 모드 허용 목록에 포함되어 있어 호스트에 `cloudflared`가 설치된 경우 에이전트가 로컬 포트를 `cloudflared tunnel --url http://localhost:<port>` 명령으로 공인 URL에 즉시 개방할 수 있습니다. 서버 측 공유 브라우저가 `app/browser_egress.py`로 사설 IP 접근을 차단하므로 로컬 개발 서버 화면을 공유 브라우저에 띄울 때 이 터널이 활용되는 것으로 추정됩니다.

### 셀프호스팅 구축용 필수 인프라 구성과 릴리스 공백

`workspace/README.md`와 `docker-compose.prod.yml`, 백엔드 환경 설정을 종합한 셀프호스팅 요구 구성은 다음과 같습니다.

- **PostgreSQL 16**(`postgres:16-alpine`): 배포용 compose 파일의 기본 비밀번호가 `changeme`로 하드코딩되어 있으므로 `DB_PASSWORD` 변경이 필수입니다.
- **FastAPI 백엔드**: `docker-compose.prod.yml`이 `workspace/backend` 소스를 직접 빌드하며 컨테이너 기동 시 자동 마이그레이션을 수행하지 않으므로 `alembic upgrade head`를 별도 실행해야 합니다. v1.1 문서는 최신 리비전을 `081`로 안내하나 실제 클론된 `alembic/versions/`에는 `103_jam_setup_drafts.py`까지 총 104개 마이그레이션 파일이 존재합니다.
- **Next.js 프런트엔드**: 빌드 타임에 API 주소가 정적으로 주입되므로 반드시 `API_URL=https://<내 백엔드>`를 지정해 소스 빌드해야 합니다. 누락 시 상용 `workspace-endpoint.openagents.org`로 요청이 향하며 백엔드의 `CORS_ORIGINS` 기본값 역시 `workspace.openagents.org`여서 함께 수정해야 합니다.
- **nginx 리버스 프록시**: 단일 80 포트로 수신해 `/v1/` 경로는 백엔드로, 나머지는 프런트엔드로 분기하며 TLS 인증서 설정은 별도로 구성해야 합니다.
- **사용자 신원 인증**: 백엔드 기본 `AUTH_MODE`는 `workspace_token`이지만 개별 멤버 식별과 결재 권한 분리는 `app/routers/auth.py` 내 Firebase 인증 또는 Apple 로그인 토큰에 의존합니다. `SECURITY.md` 권고대로 자체 테넌트를 격리 운용하려면 별도 Firebase 프로젝트 구축이 필요한 것으로 추정됩니다.
- **선택 연동 서비스**: 실시간 이벤트 및 에이전트 깨우기 SSE에는 Redis(`REDIS_URL`)가, 무멘션 자동 라우팅과 자연어 승인 정책에는 라우터 LLM(`ROUTER_LLM_*`)이 필요합니다. 공유 브라우저는 `BROWSERFABRIC_API_KEY`를 연동하거나 기본 이미지에 없는 Chromium을 백엔드에 추가 설치해야 하며 이메일(`RESEND_API_KEY`), 푸시 알림(`FIREBASE_CREDENTIALS_JSON`), S3 스토리지(`FILE_STORAGE_BACKEND=s3`)를 선택 결합할 수 있습니다.

추가로 확인된 운영상 허점은 파일 저장 볼륨 누락입니다. 로컬 디스크 저장소의 기본 경로는 `/tmp/openagents_files`인데 `docker-compose.prod.yml`의 backend 서비스에 영속 볼륨 마운트가 정의되어 있지 않아 컨테이너 재생성 시 첨부 파일이 유실될 것으로 추정되므로 볼륨 추가나 S3 전환이 필수입니다.

클라이언트 접속 대상도 자체 서버로 전환해야 합니다. CLI 커넥터는 `--endpoint` 플래그 하나로 충분하며 데스크톱 런처는 셀프호스팅 연결 시 내장된 기본 UI 번들로 동작하되 원격 번들 자동 갱신을 쓰려면 `OPENAGENTS_WORKSPACE_BUNDLE_FEED`와 서명 공개키를 직접 배포해야 합니다. `AGENTS.md` 원칙에 따라 모든 클라이언트의 엔드포인트 재정의 경로는 열려 있습니다.

정식 릴리스 배포 현황을 점검한 결과 문서에 안내된 `workspace-vX.Y.Z` 형식의 `workspace-v*` 태그는 2026-12-01 기준 `git ls-remote` 조회에서 단 한 개도 존재하지 않았습니다. `release` 브랜치 역시 2026-11-15 커밋에 머물러 있어 `develop` 본선 대비 335커밋 뒤처져 있으며 `ghcr.io/openagents-org/openagents-workspace-backend` 컨테이너 이미지 조회에서도 패키지를 찾을 수 없었습니다(토큰 권한 영향 가능성 존재). 현시점의 셀프호스팅은 특정 커밋을 직접 지정해 소스 빌드해야 합니다.

## Paperclip 및 Claude Code 내장 멀티 에이전트와의 구조 비교

세 도구 모두 다중 코딩 에이전트 조율을 다루지만 지향점이 뚜렷이 갈립니다. Paperclip은 단일 운영자가 조직도와 목표, 예산으로 통제하는 가상 회사, OpenAgents는 다수 팀원이 참여하는 공용 채팅방, Claude Code 내장 기능은 개인 터미널 내부의 작업 위임에 초점을 둡니다. Claude Code 항목은 2026-12-01 열람한 공식 문서인 [서브에이전트](https://code.claude.com/docs/en/sub-agents)와 [에이전트 팀](https://code.claude.com/docs/en/agent-teams)을, Paperclip은 [이전 검증 글](2026-12-01-paperclip.html)을 기준으로 대조했습니다.

|  | OpenAgents Workspace | Paperclip | Claude Code 서브에이전트 및 에이전트 팀 |
| --- | --- | --- | --- |
| 조율 단위 | 채팅 스레드, 멘션, 정기 루틴, 이슈 | 회사, 조직도, 목표, 작업 티켓 및 주기적 하트비트 | 서브에이전트는 호출 측에 결과 반환, 실험 기능인 에이전트 팀은 리드와 팀원 간 공유 작업 목록 및 메일박스 사용 |
| 지원 에이전트 | 커넥터 레지스트리 27종 및 클라우드 에이전트 | 어댑터 15종(Claude Code, Codex, Cursor, Gemini CLI, OpenCode, HTTP 웹훅 등) | Claude Code 단독 |
| 프로세스 실행 위치 | 페어링된 사용자 PC 또는 개별 서버에서 커넥터가 CLI 구동 | Paperclip 로컬 서버가 어댑터 프로세스 구동 또는 HTTP 호출 | 동일 Claude Code 세션 내부 또는 로컬 tmux 및 iTerm2 분할 창 |
| 참여 사용자 범위 | 다수 팀원 협업, 웹과 데스크톱 및 모바일 앱, 무계정 게스트 링크 지원 | 단일 보드 관리자(로컬 신뢰 모드 시 별도 로그인 없음) | 터미널을 실행한 개발자 1인 |
| 권한 승인 통제 | CLI 자체 권한 확인을 끄고 에이전트의 승인 도구 자발 호출에 의존하며 초기 기본 정책은 전체 허용 | 보드가 에이전트 채용 및 전략을 결재하고 실행 일시 정지 가능 | CLI 하니스 프롬프트가 실제 도구 실행을 물리적으로 차단하며 팀원 요청은 리드 세션으로 전달 |
| 데이터 저장 위치 | 원격 워크스페이스 서버 PostgreSQL(기본 호스팅은 openagents.org) | 사용자 PC 내부 내장 PostgreSQL(127.0.0.1) | 사용자 PC 로컬 파일(`~/.claude/teams`, `~/.claude/tasks`) |
| 비용 한도 제어 | 별도 금액 차단 기능 미확인, Jam 문서상 로컬 에이전트 비용 상한이 없으며 그랜트 스키마에 `budget` 필드만 존재 | 월간 달러 예산 설정 지원, API 과금만 집계하고 정액 구독은 $0 처리 | 호스트 계정의 구독 또는 API 한도를 공유 소비 |

핵심 선택 기준은 협업 인원과 데이터 경계입니다. Claude Code 내장 서브에이전트와 실험 기능인 에이전트 팀(`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, 세션당 단일 팀 및 중첩 불가, 재개 시 팀원 미복구 제약 존재)은 모든 데이터가 로컬 PC 안에 머무는 1인 개발 환경에 최적화되어 있습니다. Paperclip은 로컬 DB에 이력을 모으고 예산 통제를 제공하되 1인 운영자를 전제하며, OpenAgents는 다수 인원과 복수 장비를 실시간 연결하는 대신 모든 대화 기록이 중앙 서버로 집결됩니다.

승인 게이트의 강제력 차이도 중요합니다. Claude Code의 기본 권한 프롬프트는 도구 실행 직전에 프로세스를 멈춰 세우는 물리적 차단기인 반면(단 리드가 `bypassPermissions`면 팀원도 동일 권한 상속), 현재 OpenAgents의 승인 카드는 프롬프트 지시에 기댄 협조적 기록 장치에 가깝습니다. 따라서 OpenAgents에서 실질적인 사고 방지를 원한다면 에이전트를 plan 모드로 제한하거나 로컬 Git 및 클라우드 자격 증명의 권한 자체를 최소화해야 할 것으로 추정됩니다.

두 계층의 결합 운용은 구조상 가능합니다. 커넥터가 실행하는 `claude` 프로세스에 호스트의 `CLAUDE_CONFIG_DIR`이 그대로 전달되어 기존 스킬과 설정을 읽으므로 스레드에 연결된 Claude Code가 내부적으로 서브에이전트를 호출하는 구성도 막혀 있지 않은 것으로 추정됩니다. 반면 에이전트 팀 기능은 커넥터가 사용하는 비대화형 `claude -p` 모드에서 팀원 생성을 지원하지 않는다는 공식 문서 제약이 있습니다.

## 코드 대조로 확인한 강점과 한계

### 좋은 점

- 아웃바운드 전용 네트워크 구조가 간결합니다. 로컬 장비가 HTTPS로 서버에 연결만 열면 되므로 인바운드 포트 개방이나 방화벽 예외 설정 없이 사내 장비에서도 연결 가능한 설계입니다.
- 워크스페이스 내부 권한 모델 문서가 치밀합니다. 소유자, 그랜트, 보안 그룹 체계와 v1.1 비공개 기본값, 관리자의 본문 열람 제한, 구버전 권한 회수 절차가 마이그레이션 번호 단위로 명시되어 있고 `SECURITY.md`도 공유 토큰의 한계를 투명하게 밝힙니다.
- 커넥터 소스 코드의 주석 품질이 높습니다. 특정 CLI 플래그 채택 사유와 과거 발생했던 장애 맥락이 코드 옆에 상세히 기록되어 있어 문서의 빈틈을 코드 독해로 정확히 보완할 수 있었습니다.
- 오픈소스 본선과 상용 호스팅 분리 원칙이 명확합니다. `develop` 브랜치에 분석 트래킹 코드를 섞지 않고 모든 클라이언트 엔드포인트를 재정의할 수 있도록 열어 두었습니다.
- 외부 공유 기능인 Jam이 게스트 호출 턴을 읽기 전용 도구와 지정 작업 폴더 내부로 엄격히 격리합니다.

### 아쉬운 점

- 승인 통제가 에이전트의 프롬프트 순응에 의존합니다. CLI 자체 권한 확인을 끈 상태로 구동될 뿐 아니라 관리자가 정책을 별도 저장하기 전까지는 승인 도구 요청조차 자동 통과됩니다.
- 초기 실행 모드의 허용 범위가 과도하게 넓습니다. 파일 수정과 셸 실행, 공인 Cloudflare 터널 개방까지 가능한 execute 모드가 기본값이어서 워크스페이스 열람 비공개 설정만으로는 로컬 장비 보안을 담보할 수 없습니다.
- 문서 간 설명 및 문서와 실제 코드 간 불일치가 여럿 존재합니다. 초기 승인 정책 기본값, MCP와 스킬 모드 중 실제 기본값, 중단된 구형 npm 패키지명 안내, 갱신이 지연된 Python SDK 문서 등이 대표적입니다.
- 정식 셀프호스팅 릴리스가 부재합니다. 문서상 안내된 버전 태그와 컨테이너 이미지가 아직 배포되지 않았고 프로덕션 compose 파일에도 첨부 파일 영속 볼륨과 TLS 설정이 빠져 있습니다.
- 상용 호스팅의 데이터 처리 투명성이 부족합니다. 개인정보처리방침에 저장 리전과 하위 수탁사 정보가 없고 웹 세션 리플레이 등의 수집 명세는 별도 배포 브랜치의 개발 문서를 직접 뒤져야만 확인할 수 있습니다.

> **주의: 도입 및 연결 전 필수 보안 점검 사항**
>
> 커넥터가 구동하는 Claude Code와 Codex는 로컬 권한 확인 없이 작업 폴더에서 실행되므로 스레드 메시지가 곧 원격 명령 실행 통로가 됩니다. 연결 전 해당 에이전트의 호출 그랜트 범위를 먼저 점검하고, Settings의 Approvals 메뉴에 명시적 차단 및 결재 정책을 저장한 뒤 초기에는 반드시 plan 모드로 연결하기를 권합니다. 기본 스킬 모드는 작업 폴더 내 `.claude/skills/…/SKILL.md`에 평문 워크스페이스 토큰을 기록하므로 `.gitignore` 등록이 필수이며, 상용 호스팅 이용 시 대화 본문과 업로드 파일, 무멘션 라우팅 컨텍스트가 외부 서버 및 모델 공급자로 전송된다는 점을 감안해야 합니다(모두 정적 코드 및 문서 분석 기준).

## 실무 활용 아이디어

아래 네 가지는 문서와 코드 분석을 바탕으로 도출한 미실행 아이디어입니다.

### 다수 작업자와 에이전트의 레거시 화면 이관 공용 상황실, 아이디어

이관 대상 화면 묶음별로 스레드를 개설하고 기존 화면 대조용 에이전트와 신규 React 변환용 에이전트를 함께 배치해 기획자 검수와 잔여 이슈 추적을 한곳에서 처리하는 구상입니다. 사내 코드와 화면 캡처가 스레드에 기록되므로 자체 서버 셀프호스팅 구축이 필수 전제입니다.

### 단일 구독 기반의 팀 공용 읽기 전용 리뷰 에이전트 공유, 아이디어

한 대의 장비에 코드 리뷰용 Claude Code를 plan 모드로 연결하고 팀원들에게 호출 그랜트만 부여하는 방식입니다. 문서 설계상 팀원은 소유자의 다른 비공개 스레드를 볼 수 없고 에이전트는 읽기 전용으로만 동작하며 토큰 비용은 장비 소유자의 정액 구독으로 일원화됩니다.

### 비개발 직군을 위한 사내 디자인 시스템 질의용 Jam 게스트 창구, 아이디어

사내 UI 컴포넌트 저장소를 바라보는 Claude Code를 Jam 게스트 링크로 공유해 디자이너나 QA가 별도 계정 없이 컴포넌트 속성이나 변형 위치를 질문하게 하는 용도입니다. 게스트 턴은 로컬 파일 읽기와 웹 검색으로 제한되며 요청별 사전 승인 옵션을 켜면 한층 안전하게 운용할 수 있습니다.

### 사내 멀티 에이전트 협업 UI 구축을 위한 상호작용 패턴 참고, 아이디어

승인 요청 카드를 대화 흐름 안에 인라인 배치하고 결재 결과를 다시 일반 메시지로 환류하는 구조, 승인 대기 중인 에이전트의 호박색 상태 배지, 정기 루틴 실행 로그의 원본 스레드 연결 방식 등은 자체 에이전트 관리 화면 설계 시 좋은 참고 자료가 됩니다.

## 검토 결론

OpenAgents는 새로운 에이전트 엔진을 만드는 대신 기존 로컬 코딩 에이전트들을 다수 팀원이 공유하는 협업 공간으로 끌어올리는 데 집중한 프로젝트입니다. 아웃바운드 연결 구조와 워크스페이스 내부 권한 설계가 탄탄하고 코드 주석도 투명하지만, 현재 구현상 실행 권한 통제가 프롬프트 협조에 머물러 있고 상용 호스팅 시 대화 기록이 외부에 저장됩니다. 1인 개발 환경이라면 Claude Code 내장 서브에이전트로 충분하며, 다인 협업 도입을 검토하는 팀이라면 자체 인프라에 셀프호스팅으로 구축한 뒤 승인 정책 설정과 plan 모드 연결부터 단계적으로 검증하기를 권합니다.

```
# 셀프호스팅 (workspace/README.md 기준, 실행하지 않음)
cd workspace
DB_PASSWORD=<바꾼 값> API_URL=https://<내 백엔드> CORS_ORIGINS=https://<내 프론트> \
  docker compose -f docker-compose.prod.yml up -d --build
# 마이그레이션은 따로 (workspace/backend에서)
alembic upgrade head

# 워크스페이스를 만들고 에이전트를 연결 (README 예시)
curl -X POST https://<내 백엔드>/v1/workspaces -H "Content-Type: application/json" -d '{"name": "my-workspace"}'
openagents create claude --name my-agent --join-workspace <TOKEN> --endpoint https://<내 백엔드> --no-browser
```

## 부록: 확인 범위와 기록

|  |  |
| --- | --- |
| 확인 범위 | 저장소 코드 미실행. `git clone --depth 1` 정적 코드 독해 및 grep 검색, GitHub API와 npm 및 PyPI 메타데이터 조회, `git ls-remote` 태그 확인, `openagents-release` 브랜치 파일 3개(`workspace/docs/analytics-collection.md`, `workspace/frontend/lib/posthog-config.ts`, `workspace/backend/app/services/analytics.py`) 개별 조회, Claude Code 공식 문서 2편 및 openagents.org 개인정보처리방침 열람, 헤드리스 Chromium 기반 자체 도식 렌더링 및 Pillow 아바타 마스킹 수행 |
| 분석 버전 | `develop` 브랜치 60c45a4 기준 2026-12-01 13:23 +0800, npm `@openagents-org/agent-launcher` 0.2.250 2026-12-01 배포본, 저장소 런처 package.json 1.1.19 및 2026-11-25 최신 릴리스 launcher-v1.1.18, PyPI `openagents` 0.9.3.post20, `openagents-release` 1b6f14b, `release` e6999e7 |
| 라이선스 및 스타 | 루트 Apache-2.0, 런처 및 커넥터 package.json MIT, 스타 4,484개, 포크 484개 (2026-12-01 GitHub API 기준, 2025-03-10 저장소 생성) |
| 클론 및 작업 위치 | 클론 `~/Desktop/Dev/OSS/repos/openagents` (223MB, `--depth 1`), 작업 폴더 `~/Desktop/Dev/OSS/work/openagents` (logs, shots, diagrams, hosted-branch, scripts) |
| 폴더 밖에 남은 것 | 없음. 공용 캐시인 `~/.cache/uv`와 `~/Library/Caches/ms-playwright`만 사용 |
| 이미지 출처 | `01-workspace-tour.png`는 공식 README Apache-2.0 라이선스인 [docs/assets/readme/workspace-tour.webp](https://github.com/openagents-org/openagents/blob/60c45a46756f6e91a6ca92afe494242d3734a59c/docs/assets/readme/workspace-tour.webp) 샘플 워크스페이스 화면에서 인물 아바타를 마스킹해 변환했습니다. `03-approval.png`는 동일 조건의 [docs/assets/readme/approval.webp](https://github.com/openagents-org/openagents/blob/60c45a46756f6e91a6ca92afe494242d3734a59c/docs/assets/readme/approval.webp)입니다. `02-architecture.png`와 `04-request-flow.png`는 `work/openagents/diagrams/*.html`에서 직접 작성한 도식이며 상세 내역은 `work/openagents/image-sources.txt`에 기록했습니다. |
| 참조 외부 문서 | [Claude Code: agent teams](https://code.claude.com/docs/en/agent-teams), [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents), [openagents.org 개인정보처리방침](https://openagents.org/privacy) (2026-08-18 개정본, 모두 2026-12-01 열람) |

```
# 클론과 메타데이터 (logs/01~04)
git clone --depth 1 https://github.com/openagents-org/openagents repos/openagents
gh api repos/openagents-org/openagents
gh api repos/openagents-org/openagents/releases
git ls-remote --tags https://github.com/openagents-org/openagents 'workspace-v*'     # 없음
git ls-remote https://github.com/openagents-org/openagents refs/heads/release refs/heads/openagents-release refs/heads/develop
gh api repos/openagents-org/openagents/compare/release...develop                     # ahead_by 335
gh api /orgs/openagents-org/packages/container/openagents-workspace-backend          # 404 Package not found
curl https://registry.npmjs.org/@openagents-org%2Fagent-launcher                     # latest 0.2.250
curl https://registry.npmjs.org/@openagents-org%2Fagent-connector                    # latest 0.3.8, modified 2026-03-23
curl https://pypi.org/pypi/openagents/json                                           # 0.9.3.post20
gh api "repos/openagents-org/openagents/git/trees/<sha>?recursive=1"               # 분석 파일 비교
gh api "repos/openagents-org/openagents/contents/<path>?ref=1b6f14b…"              # 호스팅 브랜치 파일 3개

# 코드 근거 (logs/10-code-evidence.txt): 권한 플래그, 기본 tool_mode, 승인 기본값, 설정 기본값, compose 서비스 등 grep 결과

# 그림 (직접 그린 것, 공식 이미지 가공)
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html work/openagents/diagrams/architecture.html work/openagents/shots/02-architecture.png --width 1200 --selector '#fig'
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py html work/openagents/diagrams/request-flow.html work/openagents/shots/04-request-flow.png --width 1200 --selector '#fig'
uv run --quiet --with pillow python -I work/openagents/scripts/mask_avatars.py <webp> <png> cx,cy,r …
```
