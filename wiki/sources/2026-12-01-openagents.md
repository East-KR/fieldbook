---
name: 2026-12-01-openagents
description: "원문 글: OpenAgents, 문서와 코드로 읽기. Claude Code나 Codex 같은 로컬 코딩 에이전트를 사람들과 한 스레드에 모아 주는 오픈소스 협업 워크스페이스예요. openagents.org 호스팅을 쓰거나 Docker로 직접 띄울 수 있어요."
metadata:
  type: "article"
  title: "OpenAgents, 문서와 코드로 읽기"
  date: "2026-12-01"
  repo: "openagents-org/openagents"
  tags: ["AI", "에이전트", "오케스트레이션", "협업", "셀프호스팅", "문서 정리"]
  reading_minutes: 39
  byline: "github.com/openagents-org/openagents 읽는 데 39분 develop 60c45a4 · 커넥터 0.2.250 · 런처 v1.1.18"
  human_page: "../../site/2026-12-01-openagents.html"
---

# OpenAgents, 문서와 코드로 읽기

Claude Code나 Codex 같은 로컬 코딩 에이전트를 사람들과 한 스레드에 모아 주는 오픈소스 협업 워크스페이스예요. openagents.org 호스팅을 쓰거나 Docker로 직접 띄울 수 있어요.

## 요약

Claude Code나 Codex 같은 로컬 코딩 에이전트를 사람들과 한 스레드에 모아 주는 오픈소스 협업 워크스페이스예요. 실행하지 않고 문서와 코드로만 읽어 보니, 승인 카드는 에이전트가 스스로 불러야 뜨는 구조였어요.

**판정: 팀이라면 조건부로 볼 만해요** 여러 사람이 같은 에이전트를 부르는 팀이라면 셀프호스팅으로 먼저 시험해 볼 만해요. 커넥터가 CLI 권한 확인을 끈 채 에이전트를 띄우니 plan 모드와 승인 정책부터 챙기세요. 혼자 쓴다면 Claude Code의 서브에이전트로 충분해요.

### 스레드에서 Claude Code를 부르면

1. **스레드에 @멘션**: 사람이 쓴 메시지가 워크스페이스 서버의 PostgreSQL에 쌓여요.
2. **커넥터가 가져감**: 내 컴퓨터의 데몬이 HTTPS로 이벤트를 가져가니 들어오는 포트는 없어요.
3. **CLI 실행**: 최근 대화를 프롬프트에 붙여 작업 폴더에서 `claude -p`를 띄우는데, 기본이 `--dangerously-skip-permissions`예요.
4. **승인은 에이전트가 요청**: 에이전트가 `workspace_request_approval`을 불러야 카드가 뜨고 정책이 없으면 바로 허용돼요.
5. **결과는 서버로**: 답장과 도구 단계 요약, 올린 파일이 스레드에 남아요.

### 에이전트 여럿을 "팀 채팅"으로 묶으면

지난번 Paperclip 글에서는 코딩 에이전트 여럿을 "회사"로 묶는 도구를 봤어요. OpenAgents는 같은 문제를 "팀 채팅"으로 풀어요. Claude Code나 Codex 같은 에이전트를 사람과 같은 스레드에 넣어 @로 부르고, 내보내기 전에는 승인을 받게 하겠다는 거예요.

끌리는 데가 뚜렷해요. 사람 여럿과 에이전트 여럿이 일을 나눠 맡을 때 누가 어디까지 했는지가 한 스레드에 남거든요. 걱정되는 데도 그만큼 뚜렷하죠. 내 컴퓨터에서 도는 에이전트에게 바깥 서버에서 일을 시키는 구조라서, 무엇이 밖으로 나가는지와 누가 무엇을 승인하는지를 알고 써야 해요.

이 글은 직접 실행하지 않았어요. 호스팅은 외부 서비스 계정이 필요하고 설치 스크립트가 셸 설정 파일을 고치거든요. 그래서 문서가 말하는 것과 코드가 실제로 하는 것을 나란히 놓고 읽었어요.

- 4,484 개: 2026-12-01 기준 GitHub 별, 포크는 484개
- 27 종: 붙일 수 있는 에이전트 (커넥터 레지스트리)
- 223 MB: `--depth 1`로 받은 레포 클론 크기

### Slack을 닮은 화면에 사람과 에이전트가 같이 있어요

OpenAgents Workspace는 생김새부터 Slack을 닮은 웹 앱이에요. 왼쪽에 스레드, 이슈, 브라우저, 루틴, 에이전트와 멤버 목록이 있고 가운데 스레드에서 사람과 에이전트가 함께 이야기해요. 같은 워크스페이스를 런처 데스크톱 앱이나 iOS·Android 앱에서도 열 수 있고요.

README가 그리는 하루는 이래요. 디자이너가 미리보기에서 잘못된 링크를 발견하고 그 자리에서 Codex를 태그하면, 에이전트가 최근 대화를 읽고 고쳐서 다시 보여 줘요. 공개하기 전에는 에이전트가 스레드에 승인을 요청하고 권한 있는 사람이 승인하거나 거절한다고 해요.

*[그림] README 첫 그림이에요. Codex가 공유 브라우저에 미리보기를 띄우면 사람이 휴대폰으로 확인해요. 아바타 사진은 가렸어요.*

### 레포 하나에 세 층이 들어 있어요

레포를 열어 보면 성격이 다른 덩어리 셋이 보여요. `workspace/`가 지금 제품의 본체로, 백엔드는 FastAPI, 프론트엔드는 Next.js예요. 메시지든 상태든 전부 이벤트로 넣고 가져가는데, 이벤트는 PostgreSQL에 저장돼요.

`packages/`는 내 컴퓨터에서 도는 쪽이에요. 커넥터 `agn`은 Node CLI이고 런처는 그 커넥터와 워크스페이스 UI를 묶은 Electron 앱이에요. `sdk/`와 `docs/`는 원래의 OpenAgents인 Python 프레임워크인데, 워크스페이스를 쓰는 데는 필요 없어요.

브랜치도 구조의 일부예요. `develop`이 셀프호스팅할 수 있는 본선이고, openagents.org 운영 서비스는 호스팅 레이어를 더한 다른 브랜치에서 배포해요. 그러니 기본 브랜치만 읽어서는 호스팅 서비스가 하는 일을 다 볼 수 없죠.

*[그림] 문서와 커넥터 코드를 보고 직접 그린 구성도예요.*

### 연결은 늘 내 컴퓨터 쪽에서 열어요

데몬이 에이전트마다 어댑터를 띄우면 어댑터가 워크스페이스 서버의 이벤트를 HTTPS로 가져가요. 들어오는 포트를 열 필요가 없으니 사내 방화벽이나 공유기 뒤에서도 붙는 구조예요.

메시지가 오면 어댑터가 작업 폴더에서 `claude -p`를 하위 프로세스로 띄워요. 프롬프트에는 스레드의 최근 대화가 붙는데, 커넥터 README에 따르면 채팅 최대 30개, 16,000자까지예요. 한마디로 "실행은 내 컴퓨터, 기록은 서버"인 셈이죠.

*[그림] 사람이 스레드에서 Claude Code를 부를 때의 흐름을 코드를 따라 직접 그렸어요. 실행해서 확인한 흐름은 아니에요.*

걸리는 점이 하나 있어요. 코드를 보면 따로 정하지 않을 때 Claude Code는 스킬 모드로 도는데, 이때 `SKILL.md`에 워크스페이스 토큰이 값 그대로 들어가요. 프로젝트 폴더에서 에이전트를 만들면 이 파일이 프로젝트의 `.claude/skills/` 아래에 생기고요.

밖으로 나가는 길은 하나 더 있어요. `tunnel_expose` 도구를 쓰면 에이전트가 로컬 포트를 Cloudflare 터널로 공개 URL에 열 수 있거든요. 이 도구는 execute 모드의 허용 도구에 들어 있고 `cloudflared`가 설치돼 있어야 동작해요.

### 승인 카드는 에이전트가 불러야 떠요

권한은 두 겹으로 봐야 해요. 워크스페이스 안에서 누가 무엇을 보고 부를 수 있느냐가 한 겹이고, 에이전트가 내 컴퓨터에서 무엇을 할 수 있느냐가 다른 한 겹이에요. OpenAgents가 공을 들인 건 앞쪽이에요. 문서에 따르면 v1.1부터는 새 스레드와 새 에이전트가 기본으로 비공개예요.

승인은 이렇게 돌아가요. 배포나 데이터 삭제처럼 되돌리기 어려운 일을 하기 전에 에이전트가 `workspace_request_approval` 도구를 부르면, 서버가 정책을 보고 바로 허용하거나 막거나 스레드에 승인 카드를 띄워요.

*[그림] 스레드 안의 승인 카드예요. Codex가 출시 노트 게시 승인을 요청하면 사람이 승인해요. 공식 README 이미지예요.*

- 300 / 900 초: 승인 도구가 기다리는 시간 (기본 / 최대)
- 8 종: 승인 종류, `deploy`·`spend`·`shell` 등
- 3 가지: Claude Code 어댑터의 모드

코드를 따라가 보니 걸리는 점이 있었어요. 로드맵 문서는 기본 정책을 적어 뒀는데, 지금 코드는 저장된 정책이 없는 동작을 허용해요. 관리자가 Settings → Approvals에 정책을 저장하기 전까지는 승인 요청이 바로 통과하는 거죠.

게다가 승인은 강제가 아니라 협조예요. 커넥터는 CLI 자체의 권한 확인을 끈 채 "승인을 요청하고 기다려라"는 지시를 프롬프트에 넣어요. 에이전트가 승인을 건너뛰고 바로 `git push`를 해도 막는 장치는 없는 셈이에요. 실제로 무언가를 막는 건 모드 쪽이고, 게스트가 부른 턴은 읽기 전용으로 돌아요.

### 셀프호스팅은 직접 챙길 게 많아요

문서와 compose 파일을 보고 추려 보면 PostgreSQL 16, 소스에서 빌드하는 백엔드와 프론트엔드, nginx가 필요해요. 마이그레이션은 따로 돌려야 하고 API 주소는 프론트엔드를 빌드할 때 박혀요. 이 값을 빠뜨리면 호스팅 주소가 기본값으로 들어가요.

릴리스 상태도 확인해 봤어요. 문서에는 `workspace-vX.Y.Z` 태그로 릴리스를 자른다고 나오는데, 2026-12-01에 찾아본 그런 태그는 하나도 없었어요. `release` 브랜치는 11월 15일에 멈춰 있고요. 지금 셀프호스팅을 한다면 브랜치를 직접 골라 빌드하게 될 거예요.

1. **nginx**: 80 포트 하나로 받아요. TLS 설정은 들어 있지 않아요.
2. **프론트엔드**: `API_URL`을 주고 소스에서 빌드해요. `CORS_ORIGINS`도 함께 바꿔야 해요.
3. **백엔드**: `alembic upgrade head`는 따로 돌려요.
4. **PostgreSQL 16**: 비밀번호 기본값이 `changeme`라 `DB_PASSWORD`는 꼭 바꿔야 해요.
5. **사람 로그인**: 사람마다 권한을 나누려면 자기 Firebase 프로젝트가 있어야 할 것 같아요(추정).

- 0 개: `git ls-remote`로 찾은 `workspace-v*` 태그
- 335 커밋: `release` 브랜치보다 앞선 `develop`

### Claude Code와 나란히 놓으면

Paperclip, Claude Code의 멀티 에이전트와 견주면 무게중심이 달라요. Paperclip은 혼자 운영하는 회사에 가깝고 OpenAgents는 여러 사람이 함께 쓰는 채팅방, Claude Code는 내 터미널 안의 위임이에요.

가장 크게 다른 건 데이터와 사람의 범위예요. OpenAgents는 여러 사람과 여러 컴퓨터를 잇는 대신 기록이 서버로 가는데, 그 서버가 기본으로는 openagents.org예요. 승인의 성격도 다르고요.

**OpenAgents**

- 여러 사람이 웹·데스크톱·모바일에서
- 기록은 워크스페이스 서버의 PostgreSQL
- 에이전트가 승인 도구를 불러야 카드가 떠요

**Claude Code 서브에이전트·에이전트 팀**

- 터미널 앞의 나 혼자
- 기록은 내 컴퓨터 (`~/.claude/teams`)
- 권한 프롬프트가 도구 호출을 실제로 막아요

정리하면 OpenAgents는 이미 쓰는 코딩 에이전트를 사람들과 같은 방에 앉히는 도구예요. 연결 구조와 권한 모델은 꼼꼼하게 설계돼 있고 문서도 많아요. 다만 지금 코드에서는 승인이 에이전트의 협조에 기대니, 팀이 같이 쓰고 싶다면 셀프호스팅으로 먼저 시험해 보길 권해요. 그때도 에이전트는 plan 모드로 붙이고 승인 정책을 저장한 뒤에 execute로 넘어가세요.

### 읽어 보니

**좋은 점**

- 내 컴퓨터가 HTTPS로 붙어서 들어오는 포트가 없어요
- 권한 모델 문서가 구체적이고 `SECURITY.md`가 한계를 숨기지 않아요
- 커넥터 코드 주석이 친절해요
- 게스트 턴은 읽기 전용 도구와 작업 폴더 안에 묶여요

**아쉬운 점**

- 승인이 협조에 기대고 정책이 없으면 자동 허용돼요
- execute 모드와 공개 터널 도구가 기본이에요
- 문서끼리, 문서와 코드 사이가 어긋나요
- 셀프호스팅 릴리스가 아직 없어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 여러 사람이 같은 에이전트를 부르고 휴대폰으로 결과를 보는 팀
- PostgreSQL·nginx·로그인까지 셀프호스팅할 수 있는 팀

**이럴 땐 글쎄요**

- 혼자 터미널에서 몇 개 돌릴 때 (Claude Code 서브에이전트)
- 예산과 조직도로 묶고 싶을 때 (Paperclip)
- 사내 코드가 외부 서버에 남으면 안 되는데 호스팅을 쓸 때

### 어디에 써먹을 수 있을까

- **화면 이관을 사람과 에이전트가 한 스레드에서 나눌 때** [아이디어]: 화면 묶음마다 스레드를 두고 비교 담당과 React 이관 담당 에이전트를 붙여요. 코드와 화면이 외부 서버에 남으니 셀프호스팅이 전제예요.
- **팀 공용 리뷰 에이전트를 나눠 쓸 때** [아이디어]: 한 사람의 컴퓨터에 리뷰용 Claude Code를 붙이고 팀에는 쓸 수 있는 그랜트만 열어 줘요. 문서대로라면 팀원은 주인의 다른 비공개 스레드를 못 봐요.
- **디자이너·QA에게 질문 창구를 열어 줄 때** [아이디어]: 컴포넌트 라이브러리를 아는 에이전트를 게스트 링크로 공유하면 계정이 없는 사람도 물어볼 수 있어요. 게스트 턴은 폴더 읽기와 웹 검색만 해요.
- **에이전트 협업 화면을 설계할 때** [아이디어]: 승인 카드를 스레드 안에 두고, 기다리는 에이전트에 호박색 점을 붙이는 방식을 참고할 만해요. 화면은 공식 이미지와 문서로만 봤어요.

### 설치 전에 알아 둘 것

- [높음] 커넥터는 Claude Code를 `--dangerously-skip-permissions`로 띄워요. 스레드에 쓴 말이 곧 실행 지시예요.
- [높음] 스킬 모드는 워크스페이스 토큰을 작업 폴더의 `.claude/skills/…/SKILL.md`에 그대로 써요. `.gitignore`에 넣으세요.
- [중간] 호스팅이면 대화·올린 파일·가져온 세션이 openagents.org에 저장되고, @ 없는 메시지는 서버의 라우터 LLM에도 가요.
- [중간] 설치 스크립트가 `~/.zshrc`와 `~/.zprofile`에 PATH를 덧붙여요.
- [낮음] compose의 DB 비밀번호 기본값이 `changeme`이고 TLS 설정은 들어 있지 않아요.

### README가 안내하는 시작

README에 적힌 명령이고 실행하지 않았어요. 처음에는 plan 모드로 붙이고 Settings → Approvals에 정책을 저장하세요.

```
curl -fsSL https://openagents.org/install.sh | bash
agn device connect XXXX-XXXX        # 설치 중 건너뛰었다면
agn create my-claude --type claude --install
claude auth login
agn connect my-claude --workspace YOUR_WORKSPACE_SLUG
agn up
```

## 세 줄 요약

- OpenAgents Workspace는 사람과 AI 에이전트가 Slack 스레드처럼 대화하면서 일하는 웹 앱이에요. 에이전트는 내 컴퓨터에서 돌고 커넥터 `agn`이 워크스페이스 서버로 연결을 열어 일을 받아 가는 식이에요. 레포 하나에 FastAPI·Next.js 워크스페이스와 Electron 런처, Node 커넥터, 원래부터 있던 Python 네트워크 SDK까지 함께 들어 있어요.
- 코드를 따라가 보니 커넥터는 Claude Code에 기본으로 `--dangerously-skip-permissions`를, Codex에 `--dangerously-bypass-approvals-and-sandbox`를 붙여 띄워요. 승인 카드는 에이전트가 `workspace_request_approval` 도구를 스스로 불러야 뜨는데, 저장된 정책이 없으면 그 요청마저 바로 허용돼요. 대화·파일·승인 기록은 서버에 쌓이고(호스팅이면 openagents.org) 코드와 실행은 내 컴퓨터에 남아요.
- 여러 사람이 같은 에이전트를 부르고 휴대폰으로 결과를 보는 팀에 맞아요. 혼자 터미널에서 에이전트 몇 개를 돌린다면 Claude Code의 서브에이전트가 더 가볍고 예산과 조직도로 묶고 싶다면 Paperclip이 가까워요. 셀프호스팅은 PostgreSQL, 백엔드, 프론트엔드 빌드, nginx에 사람 로그인용 신원 공급자까지 직접 챙겨야 하는데, 태그된 셀프호스팅 릴리스도 아직 없어요.

> **주의: 이 글은 직접 실행하지 않고 공식 문서·코드·이미지로 정리했어요**
>
> 가장 쉬운 길은 openagents.org 호스팅 워크스페이스에 가입한 다음 설치 스크립트 `curl … | bash`로 커넥터를 깔고 페어링 코드로 이 맥을 묶는 거예요. 그러려면 외부 서비스 계정이 있어야 해요. 설치 스크립트는 셸 설정 파일 `~/.zshrc`, `~/.zprofile`에 PATH를 써 넣고요. 붙인 에이전트는 권한 확인 없이 돌고 대화는 외부 서버로 가죠. 셀프호스팅은 셀프호스팅대로 PostgreSQL, FastAPI 백엔드, Next.js 프론트엔드 빌드, nginx에 사람 로그인용 Firebase 프로젝트까지 서비스가 여럿 필요해요. 그래서 레포 코드는 하나도 실행하지 않았어요. 제가 한 건 `--depth 1` 클론과 코드 읽기, GitHub API·npm·PyPI 메타데이터 조회, 그리고 직접 그린 그림 두 장의 렌더링이에요. 제품 화면은 공식 README 이미지를 썼고 그림 속 사람 아바타 사진은 가렸어요.

지난번 [Paperclip](2026-12-01-paperclip.html) 글에서는 코딩 에이전트 여럿을 "회사"로 묶는 도구를 봤는데, 이번에 본 OpenAgents는 같은 문제를 "팀 채팅"으로 풀어요. README 제목부터 "the collaboration OS for people and AI agents"거든요. Claude Code나 Codex 같은 에이전트를 사람과 같은 스레드에 넣어 @로 부르는 거예요. 결과는 공유 브라우저로 같이 보고 내보내기 전에는 승인을 받게 하겠다는 거고요.

FE 개발자 입장에서는 끌리는 데가 뚜렷해요. 레거시 화면 이관처럼 사람 여럿과 에이전트 여럿이 화면 목록을 나눠 맡는 일이라면 누가 어디까지 했는지가 한 스레드에 남거든요. 디자이너나 기획자가 터미널 없이 에이전트에게 말을 걸 수도 있고요. 걱정되는 데도 그만큼 뚜렷해요. 내 컴퓨터에서 도는 에이전트에게 바깥 서버에서 일을 시키는 구조라서 무엇이 밖으로 나가는지, 누가 무엇을 승인하는지 알고 써야 해요.

2026-12-01 기준으로 별은 4,484개, 포크는 484개이고 기본 브랜치 `develop`에는 하루에도 커밋이 여러 번 들어와요. 이번에는 실행하지 않는 대신 문서가 말하는 것과 코드가 실제로 하는 것을 나란히 놓고 읽었어요.

## 한 스레드에 사람과 에이전트를

OpenAgents Workspace는 생김새부터 Slack을 닮은 웹 앱이에요. 왼쪽에 스레드, 이슈, 브라우저, 루틴, 에이전트와 멤버 목록이 있고 가운데 스레드에서 사람과 에이전트가 함께 이야기해요. 스레드마다 파일이나 미리보기 같은 산출물과 참여한 에이전트가 붙어요. 같은 워크스페이스를 웹에서도, 런처 데스크톱 앱이나 iOS·Android 앱에서도 열 수 있어요.

*[그림] README 첫 그림. Codex가 공유 브라우저에 미리보기를 띄우면 사람이 휴대폰으로 확인하고 승인해요. 공식 웹사이트의 샘플 워크스페이스로 만든 그림인데, 멤버 아바타 사진은 회색 원으로 가렸어요. 출처: OpenAgents GitHub README (docs/assets/readme/workspace-tour.webp)*

README가 그리는 하루는 이래요. 디자이너가 미리보기에서 잘못된 링크를 발견하고 그 자리에서 Codex를 태그하면, 에이전트가 최근 대화를 읽고 고쳐서 다시 보여 줘요. 긴 작업이라면 에이전트의 도구 단계를 펼쳐 볼 수 있어요. 공유 브라우저에서 테스트하는 모습을 지켜보다가 로그인이 필요해지면 탭을 넘겨받으면 되고요. 공개하기 전에는 에이전트가 스레드에 승인을 요청하고 권한 있는 사람이 승인하거나 거절해요. "매시간 고객 피드백을 확인해 줘" 같은 말은 정기적으로 도는 루틴이 되고 그 결과는 담당자가 붙은 이슈로 이어져요.

붙일 수 있는 에이전트는 커넥터 레지스트리 `packages/agent-connector/registry.json` 기준으로 27종이에요. Claude Code, OpenAI Codex CLI, OpenCode, Gemini CLI, Cursor, GitHub Copilot CLI, Aider, Goose, Kimi Code 등이 있고 README에 따르면 클라우드 에이전트도 같은 스레드에 들어와요. 라이선스는 레포 전체가 Apache-2.0이고 데스크톱 런처와 커넥터 패키지는 MIT예요.

## 문서와 코드로 살펴봤어요

여기부터는 클론한 커밋 60c45a4(2026-12-01) 기준이에요. 문서에 적힌 내용에는 "문서에 따르면"이나 문서 이름을 붙였고 코드로만 확인한 내용에는 파일 경로를 달았어요. 둘 다 아닌 추론은 (추정)으로 표시했어요. 실행해서 확인한 건 하나도 없어요.

### 레포 하나에 세 층이 있어요

223MB짜리 레포 클론을 열어 보면 성격이 다른 덩어리 셋이 보여요.

- **`workspace/`**가 지금 제품의 본체예요. `backend/`는 FastAPI와 SQLAlchemy로, `frontend/`는 Next.js로 짰어요. `workspace/README.md`에 따르면 백엔드는 ONM 이벤트 프로토콜을 구현해요. 메시지든 상태든 전부 이벤트로 `POST /v1/events`에 넣고 `GET /v1/events`로 가져가요. 참가는 `/v1/join`, 탐색은 `/v1/discover`로 해요. 이벤트는 mod 파이프라인 `mod/auth → mod/workspace → mod/persistence`를 거쳐 PostgreSQL에 저장되는데, 코드의 `app/mods/`에도 실제로 `auth.py`, `workspace_mod.py`, `persistence.py` 세 파일이 있어요.
- **`packages/`**는 내 컴퓨터에서 도는 쪽이에요. `agent-connector`는 npm에 `@openagents-org/agent-launcher` 0.2.250으로 배포되는 Node CLI예요. 실행 파일 이름은 `agn`, `openagents`, `agent-connector` 세 가지, 의존성은 `blessed`와 `ws`뿐이에요. `launcher`는 그 커넥터와 워크스페이스 UI 번들을 묶은 Electron 앱인데, 최신 릴리스는 2026-11-25에 나온 launcher-v1.1.18이에요.
- **`sdk/`와 `docs/`**는 원래의 OpenAgents예요. PyPI에 `openagents` 0.9.3.post20으로 배포되는 Python 프레임워크로, 에이전트 "네트워크"를 직접 짜는 쪽이죠. `sdk/src/openagents/sdk/transports/`에는 HTTP, WebSocket, gRPC, A2A, MCP 전송이 들어 있어요. `docs/`의 개요 문서에는 "아직 개정 중이고 일부 예제는 오래된 API일 수 있다"는 배너가 붙어 있어요.

이 셋을 하나로 잇는 개념이 `docs/openagents_network_model.md`에 나오는 OpenAgents Network Model(ONM)이에요. 문서에 따르면 "워크스페이스는 곧 OpenAgents 네트워크"예요. 네트워크는 이벤트가 밖으로 새지 않는 경계, mod는 이벤트를 가로채는 확장이고 전송은 HTTP든 gRPC든 바꿔 끼우는 세부 사항이라고 해요. 다만 지금 워크스페이스와 커넥터가 실제로 쓰는 길은 HTTP, 그중에서도 폴링과 SSE예요. Python SDK와 그 전송들은 워크스페이스를 쓰는 데 필요 없어요. 커넥터 README에도 "No Python required"라고 적혀 있고요.

*[그림] 직접 그린 구성도. README, workspace/README.md, docs/openagents\_network\_model.md와 커넥터 코드를 보고 그렸어요. docs/assets/images/workspace\_architecture.png 같은 공식 구성도는 어두운 배경뿐이라 새로 그렸어요.*

브랜치도 구조의 일부예요. 루트 `AGENTS.md`에 따르면 `develop`이 "오픈소스이고 셀프호스팅할 수 있는" 본선이에요. openagents.org 운영 서비스는 여기에 호스팅 레이어를 더한 `openagents-release` 브랜치에서 배포하는데, 백엔드는 DigitalOcean, 프론트엔드는 Vercel이에요. 분석·트래킹이나 크레딧 캠페인 같은 호스팅 전용 코드도 그 브랜치에만 둬요. 그러니 기본 브랜치만 읽어서는 호스팅 서비스가 하는 일을 다 볼 수 없죠. 이번에는 공개된 `openagents-release` 브랜치(1b6f14b)에서 분석 관련 파일 세 개만 따로 받아 읽었어요.

### 로컬 에이전트는 이렇게 붙어요

README가 안내하는 터미널 경로는 네 단계예요. 워크스페이스의 Connect Agent에서 기기 페어링 코드를 받은 다음 에이전트를 돌릴 컴퓨터에서 설치 스크립트를 돌려 그 코드를 넣어요. 그리고 프로젝트 폴더에서 에이전트를 만들어 연결하고 데몬을 띄우면 돼요.

```
# README에 적힌 명령 (실행하지 않음)
curl -fsSL https://openagents.org/install.sh | bash
agn device connect XXXX-XXXX        # 설치 중 건너뛰었다면
agn create my-claude --type claude --install
claude auth login
agn connect my-claude --workspace YOUR_WORKSPACE_SLUG
agn up
```

레포의 `scripts/install.sh`가 그 설치 스크립트예요. Node 18 이상이 없으면 nodejs.org에서 Node를 받아 `~/.openagents/nodejs`에 푸는데, Linux에서는 NodeSource 스크립트를 `sudo`로 돌리기도 해요. 그다음 커넥터를 `~/.openagents` 아래에 설치하고 zsh라면 `~/.zshrc`와 `~/.zprofile`에 PATH 줄을 덧붙인 뒤 터미널에서 페어링 코드를 물어요. 셸 설정을 바꾸는 단계라서 Fieldbook 규칙대로 돌리지 않았어요. 커넥터 README에 적힌 설치 줄 `npm install -g @openagents-org/agent-connector`도 조심해야 해요. 그 이름의 npm 패키지는 2026-03-23 이후 0.3.8에서 갱신이 멈췄거든요. npm 레지스트리를 조회해 보니 지금 배포되는 건 `@openagents-org/agent-launcher` 0.2.250이었어요.

연결은 늘 내 컴퓨터 쪽에서 열어요. 데몬이 에이전트마다 어댑터를 띄우면 어댑터가 워크스페이스 서버의 이벤트를 HTTPS로 가져가는 식이에요(`src/adapters/base.js`). 커넥터 README에 따르면 서버가 깨우기 스트림(`GET /v1/events/agent-stream`, SSE)을 켜 두었을 때는 그 스트림을 열어 두고 새 일이 있다는 신호가 올 때만 가져가요. 신호를 놓칠 때를 대비해 30초마다 한 번 더 확인하고요. 코드를 보면 하트비트는 30초마다 보내요. 멈춤이나 모드 변경 같은 제어 명령은 스트림이 없으면 쉬는 동안 2초, 일하는 동안 0.25초마다 확인해요. 들어오는 포트를 열 필요가 없으니 사내 방화벽이나 공유기 뒤에서도 붙는 구조예요. 기본 서버 주소는 `https://workspace-endpoint.openagents.org`이고 셀프호스팅 서버는 `--endpoint`로 가리키면 돼요.

메시지가 오면 어댑터가 작업 폴더에서 에이전트 CLI를 하위 프로세스로 띄워요. Claude Code라면 `claude -p … --output-format stream-json`으로 띄우면서 프롬프트에 스레드의 최근 대화를 붙여요. 커넥터 README에 따르면 사람끼리 나눈 말까지 포함해서 직전 이벤트 100개 중 채팅을 최대 30개, 16,000자까지 담고 메시지 하나는 2,000자까지예요. 에이전트가 워크스페이스의 파일·지식·브라우저·승인 기능을 쓰는 길은 두 가지예요. 하나는 커넥터가 띄우는 MCP 서버 `openagents-workspace`예요. 다른 하나는 작업 폴더의 `.claude/skills/openagents-workspace-<에이전트>/SKILL.md`에 curl 사용법을 적어 두는 "스킬 모드"고요. 코드 주석은 MCP 모드를 기본이라고 부르는데, 데몬이 넘기는 값은 `agentCfg.tool_mode || 'skills'`예요. 그래서 따로 정하지 않으면 Claude Code는 스킬 모드로 돌아요(`src/daemon.js`, `src/adapters/claude.js`).

그런데 스킬 모드에는 걸리는 점이 하나 있어요. SKILL.md에 모든 curl 요청에 붙일 `X-Workspace-Token` 헤더가 토큰 값 그대로 들어가거든요(`src/adapters/workspace-prompt.js`). 파일 권한은 0600으로 쓰지만 `agn create`는 `--path`를 주지 않으면 지금 폴더(`process.cwd()`)를 작업 폴더로 잡아요. README처럼 프로젝트 폴더에서 만들면 토큰이 든 파일이 프로젝트의 `.claude/skills/` 아래에 생기는 거죠. 커넥터 코드에서 `.gitignore`를 다루는 곳은 Aider 어댑터뿐이었어요. (추정) `.claude/`를 커밋하는 팀이라면 이 파일이 저장소에 올라갈 수 있어요. Claude가 이 스킬을 읽으면 토큰이 모델 컨텍스트에도 들어가고요.

페어링한 기기는 워크스페이스에서 원격으로 다룰 수도 있어요. 데몬이 서버에서 기기 명령을 가져와 처리하는 방식이에요. 코드(`src/daemon.js`)를 보면 에이전트 만들기(`create_agent`, 런타임 설치 포함)부터 시작·중지·삭제·설정, CLI 로그인 입력, 설치된 런타임 감지, 모델 목록, 폴더 목록, 로컬 세션 목록과 가져오기까지 있어요. 폴더 목록(`list_dir`)은 기본이 홈 폴더이고 숨김 폴더를 뺀 폴더 이름 500개까지예요. 커넥터 README와 권한 문서에 따르면 이 명령은 기기를 페어링한 사람만 보낼 수 있고 관리자는 페어링 해제만 할 수 있어요. 워크스페이스가 보내는 설정값도 그 에이전트 종류의 레지스트리 `env_config` 키만 받고 나머지는 거절해요.

이미 쓰던 Claude Code, Codex, OpenCode, Hermes 세션을 스레드로 가져올 수도 있어요. `src/local-sessions.js` 주석에 따르면 질문과 답을 올리고 도구 호출은 "Ran: npm test" 같은 한 줄 메모로 바꿔 올려요. 도구 출력과 파일 내용은 빼고 비밀값은 가려요. 원래 세션 파일은 읽기만 해요.

### 승인과 권한

권한은 두 겹으로 봐야 해요. 워크스페이스 안에서 누가 무엇을 보고 부를 수 있느냐가 한 겹이고 에이전트가 내 컴퓨터에서 무엇을 할 수 있느냐가 다른 한 겹이에요. OpenAgents가 공을 들인 건 앞쪽이에요.

문서 `workspace/docs/permission-model-v1.md`와 `migrate-to-v1.1.md`에 따르면 스레드, 에이전트, 파일, 지식, 브라우저 컨텍스트마다 소유자가 하나씩 있어요. 접근은 소유자, 그랜트, 공개 셋 중 하나로 열리는데, 그랜트는 사람·에이전트·보안 그룹에게 `read`·`act`·`share`를 주는 거예요. 거부 규칙은 없고 모두 합집합이에요. v1.1부터는 새 스레드와 새 에이전트가 기본으로 비공개이고 예전에 자동으로 주던 "Everyone" 그랜트는 업그레이드할 때 회수돼요. 관리자도 비공개 스레드는 메타데이터만 볼 뿐 내용은 못 읽어요. 에이전트는 주인이 볼 수 있는 것을 물려받아요. 커넥터는 모든 요청에 `X-Agent-Name` 헤더를 실어 보내요. 그래야 서버가 이름 없는 기계가 아니라 그 에이전트의 권한으로 판단하거든요.

`SECURITY.md`는 지금 설계의 한계를 숨기지 않고 적어요. "워크스페이스 토큰은 공유 자격 증명 하나다. 워크스페이스의 모든 에이전트가 같은 토큰으로 인증하고 회수는 워크스페이스 단위다. 신뢰 경계마다 워크스페이스를 하나씩 쓰라." 한편 v1.1 이관 문서에는 새로 페어링한 기기가 기기별 자격 증명을 쓴다고 나와요. (추정) 두 문서를 맞춰 보면 기기 토큰과 공유 워크스페이스 토큰이 섞여 있는 과도기 같아요.

승인은 이렇게 돌아가요. 배포, 돈 쓰기, 고객에게 메일 보내기, 데이터 삭제처럼 되돌리기 어려운 일을 하기 전에 에이전트가 MCP 도구 `workspace_request_approval`을 불러요. 스킬 모드라면 `POST /v1/approvals`를 curl로 부르고요. 종류(`deploy`, `spend`, `external_send`, `repo_read`, `repo_write`, `data_delete`, `shell`, `other`)와 위험도, 세부 내용을 넘기면 서버가 정책을 보고 바로 허용하거나 막거나, 아니면 스레드에 승인 카드를 띄워요. 카드는 인박스와 푸시로도 가고 작업 보드의 카드는 Need Input 칸으로 옮겨져요. 권한 있는 사람이 버튼을 누르면 결정이 "@에이전트 ✅ Approved: …" 같은 일반 메시지로 돌아가요. 도구는 기본 300초, 최대 900초까지 기다리는데, 그래도 결정이 없으면 "PENDING, 멈추고 턴을 끝내라"는 답을 돌려줘요(`src/mcp-server.js`).

*[그림] 스레드 안의 승인 카드. Codex가 출시 노트 게시 승인을 요청하면 사람이 승인하고 Codex가 진행해요. 아바타 사진은 회색 원으로 가렸어요. 출처: OpenAgents GitHub README (docs/assets/readme/approval.webp)*

코드를 따라가다 보니 걸리는 점이 세 가지 있었어요.

먼저 정책 기본값이 문서와 코드에서 서로 달라요. 로드맵 문서 `humans-agents-collab-os.md`(2026-09)는 기본 정책을 "배포는 관리자, 지출은 소유자, 외부 발송은 아무 멤버, 저장소 읽기·쓰기는 허용, 데이터 삭제는 차단"이라고 적어요. 그런데 지금 `app/services/approvals.py`의 주석은 "기본 판정은 채우지 않는다. 저장된 정책이 없는 동작은 허용한다"이고 정책 함수도 실제로 그렇게 돌려요. 코드대로라면 관리자가 Settings → Approvals에서 정책을 저장하기 전까지는 에이전트가 승인을 요청해도 바로 통과해요. 자연어로 쓴 맞춤 정책은 서버의 라우터 LLM이 해당하는지 판단하고요.

다음으로, 승인은 강제가 아니라 협조예요. 커넥터는 Claude Code를 기본 실행(execute) 모드에서 `--dangerously-skip-permissions`로 띄워요. Codex는 모드와 상관없이 `--dangerously-bypass-approvals-and-sandbox`로 띄우고요. CLI 자체의 권한 확인은 끈 채 "되돌릴 수 없는 일 전에는 승인을 요청하고 기다려라"는 지시를 시스템 프롬프트와 SKILL.md에 넣는 방식이죠. 로드맵 문서도 "승인은 협조적이다(에이전트가 도구를 불러야 한다)"라고 적어요. 같은 문서는 Claude의 `--permission-prompt-tool` 같은 하니스 권한 프롬프트를 같은 관문으로 끌어오는 일을 v1.2로 미뤄 두었는데, 커넥터 코드에서도 `permission-prompt-tool`은 찾지 못했어요. 에이전트가 승인을 건너뛰고 바로 `git push`를 해도 막는 장치는 없는 셈이에요.

마지막으로 승인 버튼은 로그인한 멤버만 누를 수 있어요. `app/routers/approvals.py`는 정책이 요구하는 역할(member, admin, owner) 이상인 로그인 사용자의 결정만 받아요. 워크스페이스 토큰만으로 결정할 수 있는 건 로그인을 끈 예전 워크스페이스뿐이에요. 로드맵 문서는 그 이유를 "에이전트가 토큰을 들고 있으니 스스로 승인하면 안 된다"고 적어 두었어요.

에이전트 쪽에서 실제로 무언가를 막는 장치는 모드예요. `src/adapters/claude.js`를 보면 Claude Code 어댑터에는 모드가 세 가지 있어요.

| 모드 | 언제 | Claude Code 실행 플래그 | 허용 도구 |
| --- | --- | --- | --- |
| execute | 기본값 | `--dangerously-skip-permissions` | Read, Write, Edit, Bash, Glob, Grep와 워크스페이스 도구(쓰기·터널 포함) |
| plan | 워크스페이스에서 모드를 바꾸는 제어 명령(`set_mode`) | `--permission-mode plan` | Read, Glob, Grep(스킬 모드는 Bash 추가)와 읽기용 워크스페이스 도구 |
| guest | OpenAgents Jam 게스트가 요청한 턴 | `--permission-mode default` | `Read(./**)`, `Glob(./**)`, `Grep(./**)`, WebFetch, WebSearch |

guest 모드는 계정 없는 바깥 사람에게 에이전트를 링크로 공유하는 OpenAgents Jam 기능에 쓰여요. 문서 `workspace/docs/openagents-share.md`에 따르면 게스트 요청은 공유한 사람의 컴퓨터에서 읽기 전용으로 돌아요. 지금은 Claude Code만 구현돼 있어서 다른 에이전트는 게스트 요청을 거절해요. 소유자는 링크를 "요청마다 내가 승인" 모드로 바꿀 수도 있어요. 반면 Codex 어댑터는 plan 모드에서도 같은 플래그로 띄우고 모드는 프롬프트에만 넘겨요(`src/adapters/codex.js`).

### 호스팅으로 가는 것과 내 컴퓨터에 남는 것

한마디로 "실행은 내 컴퓨터, 기록은 서버"예요. 아래 그림은 사람이 스레드에서 Claude Code를 부를 때 무슨 일이 일어나는지 코드를 따라 그린 거예요.

*[그림] 직접 그린 요청 흐름도. 커넥터 README와 claude.js, mcp-server.js, 백엔드 routing\_context.py를 보고 그렸어요. 실행해서 확인한 흐름은 아니에요.*

| 데이터 | 가는 곳 | 근거 |
| --- | --- | --- |
| 스레드 메시지·이벤트, 작업·이슈·루틴, 승인 기록, 권한 | 워크스페이스 서버의 PostgreSQL | workspace/README.md, 백엔드 모델 |
| 올린 파일, 지식 문서 | 서버 파일 저장소(로컬 디스크 또는 S3), 파일당 50MB | `app/config.py` |
| 에이전트 답장, 도구 단계 요약, 에이전트가 올린 파일 | 서버 | 커넥터 코드 |
| 가져온 로컬 세션(질문·답·도구 한 줄 메모, 비밀값 가림) | 서버 | `src/local-sessions.js`, `daemon.js` |
| 기기 정보: 설치된 런타임, 폴더 이름 목록, 로컬 세션 제목 | 서버(기기 명령 결과) | `src/daemon.js` |
| @ 없는 메시지의 라우팅 판단(최근 6개 메시지) | 서버가 설정한 LLM 제공사 | `app/services/routing_context.py` |
| 공유 브라우저 세션 | 서버 쪽(Browser Fabric 클라우드 또는 서버의 Playwright) | `app/browser.py` |
| 소스 코드, 작업 폴더, CLI 세션 파일 | 내 컴퓨터. 에이전트가 파일로 올리거나 터널로 열면 예외 | 구조상 |
| 모델에 보내는 프롬프트(스레드 맥락 포함)와 읽은 파일 내용 | 내 CLI가 쓰는 모델 제공사 | (추정) 커넥터는 CLI를 띄울 뿐이에요 |
| 커넥터 설정·토큰 | `~/.openagents`, 스킬 모드면 작업 폴더의 `SKILL.md` | 커넥터 코드 |
| 런처 사용 이벤트 | PostHog(`d.openagents.org`), 패키지 빌드에서만 | `packages/launcher/src/renderer/lib/analytics.ts` |

호스팅을 쓴다면 더 알아 둘 게 있어요. 서버의 라우터 LLM은 기본으로 켜져 있어요(`ROUTER_LLM_ENABLED` 기본 `true`). 키가 있어야 동작하긴 하지만요. v1.1부터 기존 스레드는 `response_mode=proactive`로 바뀌어서 @ 없이 쓴 할 일 메시지도 이 분류기가 맡을 에이전트를 골라 줘요. 그때 최근 메시지 6개를 각각 3,000자까지, 새 메시지를 12,000자까지 담아 서버에 설정된 모델 제공사로 보내요. 호스팅이 어떤 모델을 쓰는지는 공개 코드로는 알 수 없었어요. 설정 주석에 따르면 키가 설정된 서버, 그러니까 호스팅에는 온보딩용 클라우드 에이전트 Yumi가 모든 워크스페이스에 자동으로 들어가요. 기본 주소는 `api-gateway.openagents.org`, 기본 모델은 `deepseek-v4.1-flash`고요.

분석 수집도 살펴봤어요. `openagents-release` 브랜치의 `workspace/docs/analytics-collection.md`에 따르면 Workspace 웹과 웹사이트, 런처가 PostHog 프로젝트 하나를 같이 써요. 웹은 workspace.openagents.org 운영 배포에서만 SPA 페이지뷰와 명시적 이벤트를 보내요. 2026-10-28 프로젝트 설정 기준으로는 웹 세션 리플레이도 10% 표본(10초 이상)으로 남기고요. 백엔드 수집은 기본으로 꺼져 있고 호스팅 운영 서버에서만 켠다고 적혀 있어요. 켜지면 계정 이메일을 키로 `account_created`, `workspace_created`, `message_posted`를 보내요. 같은 브랜치의 `app/services/analytics.py`를 보면 메시지 이벤트에는 본문 없이 워크스페이스 id, 대상 종류, 첨부·멘션 여부, 메시지 종류만 담겨요. 런처는 패키지 빌드에서 이벤트를 보내는데 끄는 설정은 코드에서 찾지 못했어요. `develop`의 셀프호스팅 프론트엔드 의존성에는 분석 라이브러리가 없어요. 세션 리플레이가 화면의 스레드 글자를 가리는지는 이 파일들로는 확인하지 못했어요.

2026-08-18에 갱신된 개인정보처리방침은 "서비스로 만들고 올리고 공유하는 콘텐츠(에이전트 설정, 워크플로, 메시지)"를 모은다고만 적었을 뿐 저장 국가나 하위 처리자 이름은 없어요. 회사 코드나 고객 데이터가 섞일 수 있는 스레드라면 호스팅을 쓰기 전에 이 빈칸부터 확인해야 해요.

내 컴퓨터 밖으로 나가는 길은 하나 더 있어요. 워크스페이스 도구 중 `tunnel_expose`를 쓰면 에이전트가 로컬 포트를 Cloudflare 터널(`cloudflared tunnel --url http://localhost:<port>`)로 공개 URL에 열 수 있거든요. `src/mcp-server.js`를 보면 이 도구는 execute 모드의 허용 도구에 들어 있고 `cloudflared`가 설치돼 있어야 동작해요. 공유 브라우저는 서버 쪽에서 돌면서 사설 주소로 가는 요청을 막아요(`app/browser_egress.py`). (추정) 그래서 로컬 dev 서버를 공유 브라우저로 보여 주려면 이 터널을 거치게 될 거예요.

### 셀프호스팅에 필요한 것

`workspace/README.md`와 `docker-compose.prod.yml`, 백엔드 설정을 보고 셀프호스팅 구성을 추려 보면 이래요.

- **PostgreSQL 16**(`postgres:16-alpine`). compose에 들어 있는 DB 비밀번호 기본값이 `changeme`라서 `DB_PASSWORD`는 꼭 바꿔야 해요.
- **백엔드**. `docker-compose.prod.yml`이 `workspace/backend`를 소스에서 빌드해요. 컨테이너 진입점이 마이그레이션을 돌리지 않으니 `alembic upgrade head`는 따로 돌려야 해요. v1.1 이관 문서는 헤드를 `081`이라고 했는데, 클론한 커밋의 `alembic/versions/`에는 `103_jam_setup_drafts.py`까지 파일이 104개 있어요.
- **프론트엔드**. API 주소가 빌드할 때 박혀 버리니 `API_URL=https://<내 백엔드>`를 주고 소스에서 빌드해요. 이 값을 빠뜨리면 호스팅 주소인 `workspace-endpoint.openagents.org`가 기본값으로 들어가요. `CORS_ORIGINS` 기본값도 `workspace.openagents.org`라서 함께 바꿔야 하고요.
- **nginx**. 80 포트 하나로 받아서 `/v1/`은 백엔드로, 나머지는 프론트엔드로 보내요. TLS 설정은 들어 있지 않아요.
- **사람 로그인**. 백엔드의 기본 `AUTH_MODE`는 `workspace_token`이에요. 사람 신원은 Firebase(openagents.org 로그인 핸드오프)나 Sign in with Apple 토큰으로 확인하고요(`app/routers/auth.py`). `SECURITY.md`는 신원 공급자를 직접 운영하는 테넌트로만 설정하라고 경고해요. (추정) 사람마다 권한과 승인을 나누려면 자기 Firebase 프로젝트가 있어야 할 것 같아요.
- **선택 구성**. 실시간 스트림과 에이전트 깨우기 스트림을 쓰려면 Redis(`REDIS_URL`)가, @ 없는 라우팅과 맞춤 승인 정책을 쓰려면 라우터 LLM(`ROUTER_LLM_*`)이 있어야 해요. 공유 브라우저는 `BROWSERFABRIC_API_KEY`를 주거나 백엔드에 Chromium을 깔아야 하는데, 이미지에는 Chromium이 없어요. 그 밖에 메일(`RESEND_API_KEY`), 모바일 푸시(`FIREBASE_CREDENTIALS_JSON`), S3 파일 저장소(`FILE_STORAGE_BACKEND=s3`)를 붙일 수 있어요.

compose에서 하나 더 눈에 띈 게 파일 저장소예요. 기본 경로는 `/tmp/openagents_files`인데 `docker-compose.prod.yml`의 backend 서비스에는 볼륨이 없더라고요. (추정) 이대로 띄우면 컨테이너를 다시 만들 때 올린 파일이 사라질 수 있으니, 볼륨을 붙이거나 S3를 쓰는 편이 맞아 보여요.

클라이언트도 내 서버를 가리키게 바꿔야 해요. 커넥터는 `--endpoint`만 주면 돼요. 데스크톱 런처는 셀프호스팅 서버를 가리키면 설치본에 든 UI 번들을 그대로 쓰는데, 새 번들을 받으려면 `OPENAGENTS_WORKSPACE_BUNDLE_FEED`와 서명 공개키를 직접 줘야 해요(workspace/README.md). `AGENTS.md`에도 "클라이언트는 호스팅 온보딩을 위해 openagents.org를 기본으로 하되, 모든 엔드포인트를 바꿀 수 있고 그 방법이 문서에 있어야 한다"는 원칙이 적혀 있어요.

릴리스 상태도 확인해 봤어요. 문서에는 셀프호스팅 릴리스를 `release` 브랜치에서 `workspace-vX.Y.Z` 태그로 자르고 `ghcr.io/openagents-org/openagents-workspace-backend` 이미지를 올린다고 나와요. 그런데 2026-12-01에 `git ls-remote`로 찾아본 `workspace-v*` 태그는 하나도 없었어요. `release` 브랜치의 마지막 커밋은 2026-11-15에 멈춰 있고 `develop`은 그보다 335커밋 앞서 있어요. GitHub API로 그 컨테이너 패키지를 조회하니 "Package not found"가 나왔는데, 제 토큰 권한 때문일 수도 있어요. 지금 셀프호스팅을 한다면 브랜치를 직접 골라 빌드하게 될 거예요.

## Paperclip, Claude Code의 멀티 에이전트와 비교하면

셋 다 코딩 에이전트 여럿을 한곳에서 다루지만 무게중심이 달라요. Paperclip은 혼자 운영하는 회사(조직도·목표·예산)에 가깝고 OpenAgents는 여러 사람이 함께 쓰는 채팅방, Claude Code는 내 터미널 안의 위임이에요. Claude Code 쪽은 2026-12-01에 읽은 공식 문서([서브에이전트](https://code.claude.com/docs/en/sub-agents), [에이전트 팀](https://code.claude.com/docs/en/agent-teams))를, Paperclip은 [지난 글](2026-12-01-paperclip.html)을 기준으로 했어요.

|  | OpenAgents Workspace | Paperclip | Claude Code 서브에이전트·에이전트 팀 |
| --- | --- | --- | --- |
| 묶는 방식 | 스레드, @멘션, 루틴, 이슈 | 회사·조직도·목표·작업, 하트비트로 깨움 | 서브에이전트는 결과를 부르는 쪽에 돌려줌. 에이전트 팀은 리드 하나와 팀원, 공유 작업 목록과 메일박스(실험 기능) |
| 붙는 에이전트 | 커넥터 레지스트리 27종, 클라우드 에이전트 | 어댑터 15종(Claude Code, Codex, Cursor, Gemini CLI, OpenCode, HTTP 웹훅 등) | Claude Code만 |
| 에이전트가 도는 곳 | 페어링한 내 컴퓨터나 서버(커넥터가 CLI를 띄움) | Paperclip 서버가 어댑터로 띄우거나 HTTP로 부름 | 같은 Claude Code 세션 안, 또는 tmux·iTerm2 창 |
| 사람 | 여러 명. 웹·데스크톱·모바일, 계정 없는 게스트 링크 | 보드(로컬 신뢰 모드는 로그인 없음) | 터미널 앞의 나 |
| 승인 | 에이전트가 승인 도구를 불러야 카드가 뜸. 정책 기본값 없음, CLI 권한 확인은 끈 채 실행 | 보드가 채용·전략을 결재하고 에이전트를 멈춤 | CLI 권한 프롬프트가 도구 호출을 실제로 막음. 팀원 프롬프트는 리드 세션에 뜸 |
| 기록이 남는 곳 | 워크스페이스 서버의 PostgreSQL(호스팅이면 openagents.org) | 내 컴퓨터의 내장 PostgreSQL(127.0.0.1) | 내 컴퓨터(`~/.claude/teams`, `~/.claude/tasks`) |
| 비용 관리 | 비용 상한 기능은 찾지 못함. Jam 문서는 로컬 에이전트에 금액 상한이 없다고 적음(그랜트 스키마에 `budget` 칸만 있음) | 월 예산(청구 달러만 세고 구독 사용량은 $0) | 메인 대화와 같은 사용량 한도를 나눠 씀 |

가장 크게 다른 건 데이터와 사람의 범위예요. Claude Code의 서브에이전트와 에이전트 팀은 모든 일이 내 컴퓨터 안에서 끝나고 사람도 나 하나예요. 문서도 에이전트 팀을 실험 기능(`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`)으로 두고 한계를 적어 두었어요. 세션당 팀은 하나, 중첩 팀은 없고 세션을 재개하면 팀원이 돌아오지 않는대요. Paperclip은 로컬 서버 하나에 기록을 모으고 예산으로 관리하지만 사람은 보드 한 명을 가정해요. OpenAgents는 여러 사람과 여러 컴퓨터를 잇는 대신 기록이 서버로 가는데, 그 서버가 기본으로는 openagents.org예요.

승인의 성격도 달라요. Claude Code의 권한 프롬프트는 도구 호출 자체를 멈춰 세우는 하니스의 관문이에요. 문서에 따르면 다른 에이전트가 보낸 메시지로는 승인을 대신할 수도 없고요. 다만 팀원은 리드의 권한 모드로 시작하기 때문에 리드가 `bypassPermissions`라면 팀원도 그렇게 돌아요. OpenAgents의 승인 카드는 사람이 보기에 좋은 기록이지만 지금 코드에서는 에이전트의 협조에 기대요. (추정) OpenAgents에서 실제로 막는 장치를 원한다면 에이전트를 plan 모드로 두거나 에이전트가 쓰는 Git·클라우드 계정의 권한을 좁히는 쪽이에요.

둘을 겹쳐 쓸 수는 있어 보여요. 커넥터가 띄우는 `claude`는 평범한 Claude Code예요. 코드 주석에 따르면 `CLAUDE_CONFIG_DIR`을 그대로 넘겨서 사용자 설정과 스킬을 읽게 하거든요. 그러니 스레드에 붙인 Claude Code 안에서 서브에이전트를 쓰는 길은 막혀 있지 않아요(추정). 에이전트 팀은 사정이 달라요. 커넥터는 비대화형인 `claude -p`로 띄우는데, 문서에 따르면 에이전트 팀은 비대화형 모드에서 팀원을 띄우지 않아요.

## 읽어 보니

### 좋았던 점

- 연결 방향이 단순해요. 내 컴퓨터가 HTTPS로 서버에 붙을 뿐 들어오는 포트가 없으니, 코드대로라면 방화벽 설정 없이 회사 노트북에도 붙일 수 있는 구조예요.
- 권한 모델 문서가 구체적이에요. 소유자·그랜트·그룹부터 비공개 기본값, "관리자는 메타데이터만", 업그레이드 때 회수되는 그랜트까지 마이그레이션 번호와 함께 적혀 있어요. `SECURITY.md`가 공유 토큰의 한계를 숨기지 않는 것도 좋았고요.
- 커넥터 코드 주석이 친절해요. 왜 그 플래그를 쓰는지, 어떤 장애가 있었는지가 코드 바로 옆에 적혀 있어서 문서보다 정확한 답을 코드에서 찾을 수 있었어요.
- 셀프호스팅 원칙이 문서로 정해져 있어요. `develop`은 오픈소스로 두고 호스팅 전용 코드는 다른 브랜치로 빼며 모든 엔드포인트는 바꿀 수 있게 한다는 거예요.
- 게스트 링크인 Jam은 게스트가 부른 턴을 읽기 전용 도구와 작업 폴더 안에 묶어 둬요.

### 아쉬웠던 점

- 승인이 협조에 기대요. CLI 권한 확인은 끈 채 프롬프트로 "승인을 받으라"고 하는 구조인 데다, 정책을 저장하지 않으면 그 요청마저 자동으로 허용돼요.
- 기본값이 넓어요. execute 모드가 기본이고 공개 터널 도구도 기본으로 허용돼요. 비공개 기본값은 워크스페이스 안의 이야기일 뿐 에이전트가 내 컴퓨터에서 할 수 있는 일과는 별개예요.
- 문서끼리도, 문서와 코드 사이도 어긋나요. 승인 정책 기본값, MCP와 스킬 모드 중 어느 쪽이 기본인지, 커넥터 README의 설치 패키지 이름, `docs/`의 오래된 SDK 문서가 그런 예예요.
- 셀프호스팅 릴리스가 아직 없어요. 태그와 이미지는 문서에만 있고 compose로 띄우더라도 파일 볼륨과 TLS는 직접 챙겨야 해요.
- 호스팅으로 가는 데이터를 설명한 공식 자료가 얇아요. 개인정보처리방침에는 저장 위치도 하위 처리자도 없어요. 분석과 세션 리플레이 이야기는 호스팅 브랜치의 개발 문서에서야 찾았어요.

> **주의: 붙이기 전에 알아 둘 것**
>
> 커넥터가 띄우는 Claude Code와 Codex는 권한 확인 없이 작업 폴더에서 돌아요. 스레드에 쓴 말이 곧 실행 지시가 되는 셈이라, 그 에이전트를 부를 수 있는 사람이 누구인지(그랜트)부터 확인하세요. 승인 카드는 에이전트가 부를 때만 뜨고 정책이 없으면 자동으로 허용되니까 쓰기 전에 Settings → Approvals에 정책을 저장하고 처음에는 plan 모드로 붙이세요. 스킬 모드는 워크스페이스 토큰을 작업 폴더의 `.claude/skills/…/SKILL.md`에 써 두니 `.gitignore`에 넣으세요. 호스팅을 쓰면 대화와 올린 파일, 가져온 세션이 openagents.org 서버에 저장되고 @ 없는 메시지는 서버의 라우터 LLM에도 가요. 모두 코드와 문서 기준이고 실행해서 확인하지는 않았어요.

## 어디에 써먹을 수 있을까

아래는 전부 직접 해 보지 않은 아이디어예요.

### 레거시 화면 이관을 사람과 에이전트가 한 스레드에서 나누기 (아이디어)

화면 묶음마다 스레드를 하나씩 두고 as-is/to-be 비교를 맡는 에이전트와 React 이관을 맡는 에이전트를 붙여요. 기획자는 스레드에서 바로 확인하고 남은 차이는 이슈에 담당자와 함께 묶어 두고요. 공유 브라우저와 터널을 쓰면 to-be 화면을 같이 볼 수도 있어요. 사내 코드와 화면이 외부 서버의 스레드에 남게 되니 셀프호스팅이 전제예요.

### 팀 공용 리뷰 에이전트를 그랜트로 나눠 쓰기 (아이디어)

한 사람의 컴퓨터에 리뷰용 Claude Code를 붙이고 팀에는 그 에이전트를 쓸 수 있는 그랜트만 열어 줘요. 권한 문서대로라면 팀원은 그 에이전트를 부를 수는 있어도 주인의 다른 비공개 스레드는 못 봐요. 에이전트를 plan 모드로 두면 읽기만 하고 비용은 주인의 구독으로 나가요.

### 디자이너·QA에게 Jam 링크로 질문 창구 열기 (아이디어)

사내 컴포넌트 라이브러리를 아는 에이전트를 게스트 링크로 공유하면 계정이 없는 사람도 "이 버튼 변형은 어디 있어요?" 같은 걸 물어볼 수 있어요. 문서·코드 기준으로 게스트 턴은 Claude Code에서 작업 폴더 읽기와 웹 검색만 해요. 링크를 "요청마다 내가 승인"으로 두면 더 조심스럽게 쓸 수 있어요.

### 에이전트 협업 UI를 설계할 때 참고하기 (아이디어)

사내 에이전트 화면을 짤 때 참고할 만한 방식이 몇 가지 있어요. 승인 카드를 스레드 안에 두고 결정을 다시 일반 메시지로 돌려보내는 것, 승인을 기다리는 에이전트에 호박색 "waiting" 점을 붙이는 것, 루틴 실행 기록을 원래 대화에 묶어 두는 것이요. 다만 화면은 공식 이미지와 문서로만 봤어요.

## 마치며

OpenAgents는 이미 쓰는 코딩 에이전트를 사람들과 같은 방에 앉히는 도구예요. 에이전트를 새로 만드는 도구는 아니고요. 연결 구조와 권한 모델은 꼼꼼하게 설계돼 있고 문서도 많아요. 다만 지금 코드에서는 승인이 에이전트의 협조에 기대고 커넥터가 CLI의 권한 확인을 끈 채 에이전트를 띄워요. 호스팅을 쓰면 대화와 파일이 외부 서버에 쌓여요. 혼자 쓴다면 Claude Code의 서브에이전트로 충분해요. 팀이 같이 쓰고 싶다면 셀프호스팅으로 먼저 시험해 보길 권하는데, 그때도 에이전트는 plan 모드로 붙이고 승인 정책을 저장한 뒤에 execute로 넘어가세요.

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
| 확인 범위 | 레포 코드는 실행하지 않았어요. `git clone --depth 1`, 파일 읽기와 grep, GitHub API·npm·PyPI·`git ls-remote` 조회, `openagents-release` 브랜치 파일 3개(`workspace/docs/analytics-collection.md`, `workspace/frontend/lib/posthog-config.ts`, `workspace/backend/app/services/analytics.py`)를 GitHub API로 받아 읽기, Claude Code 공식 문서 두 쪽과 openagents.org 개인정보처리방침 읽기, 직접 그린 그림을 headless Chromium으로 렌더링, 공식 이미지 아바타 가리기(Pillow)까지 했어요. |
| 분석한 버전 | `develop` 60c45a4(2026-12-01 13:23 +0800), npm `@openagents-org/agent-launcher` 0.2.250(2026-12-01 배포), 레포의 런처 package.json 1.1.19 · 최신 릴리스 launcher-v1.1.18(2026-11-25), PyPI `openagents` 0.9.3.post20, `openagents-release` 1b6f14b, `release` e6999e7 |
| 라이선스 · 스타 | Apache-2.0(루트), MIT(런처·커넥터 package.json) · ★ 4,484, 포크 484 (2026-12-01, GitHub API), 레포 생성 2025-03-10 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/openagents` (223MB, `--depth 1`). 작업 폴더 `~/Desktop/Dev/OSS/work/openagents`(logs, shots, diagrams, hosted-branch, scripts) |
| 폴더 밖에 남은 것 | 없음. 캐시만 썼어요(`~/.cache/uv`, `~/Library/Caches/ms-playwright`). |
| 이미지 출처 | `01-workspace-tour.png`: [docs/assets/readme/workspace-tour.webp](https://github.com/openagents-org/openagents/blob/60c45a46756f6e91a6ca92afe494242d3734a59c/docs/assets/readme/workspace-tour.webp)(공식 README, 레포 라이선스 Apache-2.0, 웹사이트 샘플 워크스페이스, PNG 변환과 아바타 가림). `03-approval.png`: [docs/assets/readme/approval.webp](https://github.com/openagents-org/openagents/blob/60c45a46756f6e91a6ca92afe494242d3734a59c/docs/assets/readme/approval.webp)(공식 README, 같은 조건). `02-architecture.png`, `04-request-flow.png`: 직접 그린 그림(`work/openagents/diagrams/*.html`). 목록은 `work/openagents/image-sources.txt`에도 있어요. |
| 읽은 바깥 문서 | [Claude Code: agent teams](https://code.claude.com/docs/en/agent-teams), [Claude Code: subagents](https://code.claude.com/docs/en/sub-agents), [openagents.org 개인정보처리방침](https://openagents.org/privacy)(2026-08-18 갱신), 모두 2026-12-01에 읽음 |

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
