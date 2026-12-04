---
name: 2026-12-01-paperclip
description: "원문 글: Paperclip, 에이전트 셋으로 차린 회사. Paperclip은 Claude Code나 Codex 같은 AI 에이전트를 조직도와 목표, 예산으로 묶어 관리하는 오픈소스 서버이자 React 대시보드예요. 이번에는 에이전트를 한 번도 실행하지 않고 설치부터 로컬 서버, API, 화면까지만 만져 봤어요."
metadata:
  type: "article"
  title: "Paperclip, 에이전트 셋으로 차린 회사"
  date: "2026-12-01"
  repo: "paperclipai/paperclip"
  tags: ["AI", "에이전트", "오케스트레이션", "셀프호스팅", "문서 정리"]
  reading_minutes: 24
  byline: "github.com/paperclipai/paperclip 읽는 데 24분 npm paperclipai 2026.1117.0 · 클론 6678554"
  human_page: "../../site/2026-12-01-paperclip.html"
---

# Paperclip, 에이전트 셋으로 차린 회사

Paperclip은 Claude Code나 Codex 같은 AI 에이전트를 조직도와 목표, 예산으로 묶어 관리하는 오픈소스 서버이자 React 대시보드예요. 이번에는 에이전트를 한 번도 실행하지 않고 설치부터 로컬 서버, API, 화면까지만 만져 봤어요.

## 요약

Claude Code·Codex 같은 에이전트를 조직도와 목표, 예산으로 묶어 관리하는 오픈소스 서버이자 대시보드예요. 에이전트는 돌리지 않고 가짜 회사만 차려 봤는데, 작업을 맡기자마자 서버가 담당자를 깨우려 했어요.

**판정: 조건부로 추천해요** 로컬 모드는 11초 만에 떴지만 에이전트를 만들거나 작업을 맡기는 순간 뭔가가 움직이려 해요. 에이전트를 돌려 보지 않아 작업 품질과 비용은 아직 몰라요.

### 어떻게 굴러가나요

1. **회사**: 목표와 월 예산 아래로 작업을 쪼개요.
2. **에이전트 채용**: 기존 에이전트를 어댑터로 붙이면 곧바로 검증 테스트가 돌아요.
3. **작업 배정**: `todo`로 맡기자 스케줄러를 꺼 둬도 담당자를 깨우려 했어요.
4. **하트비트**: 문서에 따르면 짧은 실행 구간에만 깨어나 일해요.
5. **보드**: 사람이 승인하고 멈춰요. 멈춘 에이전트는 깨우기를 409로 거절했어요.

### 왜 봤나요

코딩 에이전트를 여러 개 띄워 일하다 보면 터미널 탭이 금방 불어나요. 어느 탭이 어떤 화면을 옮기는 중인지, 누가 어디까지 했고 오늘 토큰은 얼마나 썼는지를 사람이 일일이 기억해야 하죠. 레거시 화면 이관처럼 비슷한 작업이 수십 개로 쪼개지는 일이라면 더 그렇고요.

Paperclip은 이 문제를 "회사"라는 비유로 풀어요. 에이전트를 직원으로 뽑아 두고 그 위에 조직도와 목표, 예산, 결재를 붙이는 거예요. 스타가 11만 8천 개를 넘는 프로젝트라 속이 어떻게 생겼는지 궁금했거든요.

*[그림] Paperclip이 내세우는 네 가지예요. 작업 관리, 에이전트 조직도, 에이전트 교육, 실행 인프라. 출처: Paperclip 공식 README*

다만 에이전트를 실제로 돌리려면 키나 구독 로그인이 필요하고 비용도 나가요. 그래서 이번에는 에이전트를 한 번도 실행하지 않는 선에서 서버를 띄우고 가짜 조직만 차려 봤어요.

### 에이전트는 직원, Paperclip은 회사

Paperclip은 Node.js 서버와 React 대시보드로 된 오케스트레이션 도구예요. 에이전트를 직접 만들지는 않고, Claude Code나 Codex, Cursor, Gemini CLI 같은 기존 에이전트를 "어댑터"로 연결해 와요. 회사 구조는 Paperclip이 맡는 식이죠.

공식 문서가 꼽는 개념은 이래요. 회사에는 목표와 월 예산이 있고, 에이전트마다 어댑터와 역할, 상사, 월 예산이 붙어요. 에이전트끼리는 CEO를 꼭짓점으로 한 트리를 이루고요. 에이전트는 계속 돌지 않고 "하트비트"라는 짧은 실행 구간에만 깨어나는데, 사람은 "보드"가 되어 승인하고 멈춰요.

**직접 돌린 것**

- npm 설치와 설치 스크립트 점검
- 내장 PostgreSQL로 띄운 로컬 서버
- REST API로 꾸린 가짜 조직 (CEO 1명, 엔지니어 2명, 목표 3개, 작업 5개)
- 화면 캡처와 네트워크 관찰

**문서와 코드로만 본 것**

- 에이전트 실행(하트비트)
- 실제 비용 집계와 예산 상한
- Claude Code·Codex 어댑터
- `test-drive` 명령 (키 필요)

### 설치는 48초, 크기는 2.5GB

`package.json`이 Node 24.11 이상을 요구해서 v24.22.1을 작업 폴더에 따로 받았어요. `--ignore-scripts`로 먼저 설치하고 스크립트부터 훑어봤는데, 일단 크기가 커요. 에이전트 CLI 바이너리가 선택 의존성으로 딸려 들어오거든요. 에이전트를 하나도 안 써도 이만큼은 받아야 해요.

포트도 손이 갔어요. `onboard --yes`는 설정을 쓰자마자 서버까지 띄우는데, 내장 PostgreSQL 포트는 환경변수로 못 바꿔요. 그래서 설정 파일을 손으로 먼저 쓰고 텔레메트리와 업데이트 확인도 같이 껐어요. 서버는 doctor 12개 항목을 통과한 뒤 127.0.0.1에만 열렸고요.

- 48 초: npm 설치, 442 packages (1회)
- 2.5 GB: `node_modules`, 에이전트 CLI 약 820MB 포함
- 11 초: 로컬 모드 기동, 마이그레이션 450개 포함 (1회)
- 0 개: 관찰 중 바깥으로 열린 소켓 (1초 간격 233회)

지켜보는 동안 바깥 주소로 열린 소켓은 없었고 브라우저도 로컬 서버만 불렀어요. 다만 1초 간격으로 본 것이라 아주 짧은 연결은 놓쳤을 수 있어요. 텔레메트리는 기본으로 켜져 있는데 제가 꺼 둔 상태였고요.

### 에이전트는 만들자마자 검증부터 해요

빈 인스턴스의 첫 화면은 조직 이름을 묻는 마법사예요. 마법사가 첫 에이전트와 첫 작업을 한꺼번에 만드는 흐름 같아서(추정) 다음 단계로 넘어가지 않고, 조직은 REST API로 하나씩 만들었어요.

월 예산 $300짜리 회사를 세우고 CEO Mina와 엔지니어 Jun, Sora를 뽑았어요. 어댑터는 웹훅 방식인 `http`로 고르고 주소는 아무것도 열려 있지 않은 로컬 포트로 줬어요. 혹시 깨어나더라도 밖으로 나가거나 뭔가를 실행하지 못하게 하려는 거였죠.

*[그림] 빈 인스턴스의 첫 화면이에요. 4단계 마법사가 조직 이름부터 물어요.*

*[그림] API로 만든 조직도예요. CEO Mina 아래로 Jun과 Sora가 달려 있고 카드마다 어댑터가 보여요.*

그런데 만든 직후 서버 로그에 검증 단계에서 실패했다는 기록이 남더라고요. 코드를 따라가 보니 이 검증은 어댑터의 환경 테스트를 불러요. `http` 어댑터는 설정한 URL에 HEAD 요청을 보내는데 닫힌 포트라 실패한 거예요.

Claude Code 어댑터는 같은 단계에서 `claude` CLI로 hello 프롬프트를 보내요. 코드 기준으로는, 에이전트를 실행하지 않아도 만드는 순간 모델 호출이 한 번 나갈 수 있는 셈이죠. 그래서 셋 다 만든 직후 멈춰 뒀어요.

### todo로 맡기자 바로 깨우려 했어요

목표는 "레거시 주문 관리 화면을 새 스택으로 옮긴다"는 회사 목표 하나와 그 아래 팀 목표 둘로 잡았어요. 작업 다섯 개 중 넷은 `backlog`로 두고 하나만 `todo` 상태로 Jun에게 맡겼고요.

응답은 모두 201이었는데, `todo`로 만든 FIE-3에서는 서버가 곧바로 담당자를 깨우려 들었어요. Jun이 멈춰 있던 터라 409로 거절됐을 뿐이에요. 하트비트 스케줄러를 꺼 둬도 배정에 따른 깨우기는 따로 움직인 거죠. 실제로 막아 준 건 에이전트의 `paused` 상태였어요.

1. **작업을 `todo`로 배정**: FIE-3을 Jun에게 맡겼어요. 응답은 201.
2. **서버가 깨우기 시도**: 스케줄러를 꺼 둬도 배정 계기는 따로 움직여요.
3. **409로 거절**: Jun이 `paused`라 실행은 일어나지 않았어요.

*[그림] 목표 트리예요. 회사 목표 아래에 팀 목표 둘이 접혀 들어가요.*

*[그림] todo로 맡긴 FIE-3이에요. 작업 상세가 담당 에이전트와 나누는 대화 스레드처럼 보여요.*

### 화면을 둘러보니

대시보드를 열면 에이전트가 모두 멈춰 있다는 배너가 맨 먼저 보여요. 그 아래로 에이전트 수와 진행 중 작업, 이번 달 지출과 예산이 나오고요. 작업 상세는 이슈 트래커보다 채팅에 가까워서, 입력창으로 담당 에이전트에게 말을 걸게 되어 있어요.

마음에 걸린 화면도 둘 있었어요. 예산 카드는 제가 직접 멈춘 에이전트인데도 예산 차단이 풀릴 때까지 하트비트가 멈춘다고 안내해요. 그리고 새 에이전트 마법사는 이름만 넣고 어댑터 고르기로 넘어간 순간 에이전트 레코드를 만들어 버려요. 마법사를 닫아도 초안은 목록에 남더라고요. 멈춘 상태라 돌지는 않아요.

*[그림] 대시보드예요. 에이전트가 모두 멈춰 있으면 맨 위에 "nothing will run" 배너가 떠요. 이번 달 지출은 $0.00 / $300.00.*

*[그림] 에이전트 예산 카드예요. 카드 안에는 "manual pause"라고 적혀 있는데 빨간 상자는 예산 차단이라고 안내해요.*

*[그림] 새 에이전트 마법사의 어댑터 선택 화면이에요. 이 단계로 넘어오는 순간 초안 에이전트가 생겨요.*

### 돌리지 않은 부분은 문서로 봤어요

문서에 따르면 에이전트를 깨우는 계기는 다섯 가지예요. 타이머 일정, 작업 배정, 댓글 멘션, 수동 실행, 결재 결과죠. 깨어난 에이전트는 맡은 작업 하나를 체크아웃해 일하는데, 두 에이전트가 같은 작업을 동시에 잡으면 한쪽은 409를 받는다고 해요.

예산은 꼭 알고 시작해야 해요. 문서 기준으로 예산이 세는 건 청구된 달러뿐이고, 토큰 수나 실행 횟수로 거는 예산은 없어요. 구독 계정으로 도는 에이전트의 사용량은 비용이 항상 $0으로 기록되고요. 그러니 구독 사용량만으로는 경고도 뜨지 않고 상한에도 닿지 않아요. 줄이려면 에이전트를 멈추라고 문서는 안내해요.

*[그림] 작업 스레드에 쌓인 실행 기록 예시예요. 테스트 픽스처로 만든 화면이라 실제 작업은 아니에요. 출처: Paperclip GitHub, doc/assets/execution-recovery*

정리하면 Paperclip은 에이전트를 새로 만드는 도구가 아니라 이미 있는 에이전트를 회사처럼 관리하는 판이에요. 로컬 모드는 금방 뜨고 화면도 에이전트 없이 둘러볼 수 있었어요. 대신 설치가 무겁고, 만들거나 맡기는 순간 뭔가가 움직이려 한다는 점은 기억해 두세요.

### 누구에게 맞을까요

**이럴 때 좋아요**

- 여러 터미널의 코딩 에이전트를 한 판에서 보고 싶을 때
- 에이전트 작업판 UI를 설계하며 참고할 때

**이럴 땐 글쎄요**

- 구독 에이전트 비용을 예산으로 막으려 할 때 (문서 기준)
- 만든 에이전트를 바로 멈춰 둘 수 없을 때

### 어디에 써먹을 수 있을까

- **오래된 화면 옮기기를 목표와 작업 트리로 쪼갤 때** [일부만 해 봤어요]: 큰 목표 아래 화면 묶음, 화면 하나를 작업으로 두는 구조를 만들었고 API로 한꺼번에 넣을 수 있어요. 에이전트에게 맡겨 보지는 않았어요.
- **터미널에 흩어진 코딩 에이전트를 한 판으로 모을 때** [아이디어]: Claude Code나 Codex를 어댑터로 붙여 작업과 실행 기록, 비용을 한 화면에서 봐요. 해 보지 않았고 구독 사용량은 예산에 안 잡혀요.
- **에이전트 작업판 UI를 설계할 때** [해 봤어요]: 작업 상세를 채팅 스레드로 두는 형태, 전역 상태 배너, 예산을 관찰값과 한도로 나눈 카드가 참고할 만했어요. 화면을 보며 확인했어요.
- **http 어댑터로 이미 있는 봇을 직원으로 붙일 때** [아이디어]: `http` 어댑터는 깨어날 때 지정한 URL로 요청을 보내요. 웹훅형 봇을 같은 작업판에서 관리할 수 있을지는 요청 본문 형식을 확인하지 못했어요.

### 설치 전에 알아 둘 것

- [높음] 만들자마자 어댑터 검증이 돌아요. Claude Code 어댑터면 `claude`로 hello 프롬프트가 나가요(코드 기준).
- [높음] `todo` 배정은 스케줄러를 꺼도 담당자를 깨워요. 만든 즉시 멈추고 작업은 `backlog`로 두세요.
- [중간] 텔레메트리·업데이트 확인·공지 피드가 기본으로 켜져 있어요.
- [중간] `local_trusted` 모드는 로그인 없이 127.0.0.1 요청을 보드 권한으로 받아요.
- [중간] 문서 기준, 구독 사용량은 예산에 $0으로 잡혀 상한에 안 닿아요.

### 바로 시작하려면

텔레메트리와 하트비트 스케줄러를 끄고 띄워요.

```
# Node 24.11 이상 필요. 기본 포트는 3100, 내장 PostgreSQL은 54329
export PAPERCLIP_TELEMETRY_DISABLED=1 PAPERCLIP_UPDATE_CHECK=0 \
       PAPERCLIP_ANNOUNCEMENTS_ENABLED=false HEARTBEAT_SCHEDULER_ENABLED=false
npx paperclipai@2026.1117.0 onboard --yes --no-install-service
# 브라우저에서 http://127.0.0.1:3100
```

## 세 줄 요약

- Paperclip은 Node.js 서버와 React UI로 에이전트 "회사"를 관리하는 도구예요. 에이전트마다 어댑터와 역할, 상사, 월 예산을 정해 주고 회사 목표 아래로 작업을 쪼개 맡기는 식이죠. 로컬 모드는 내장 PostgreSQL을 써서 외부 DB 없이도 떠요.
- Node 24.22.1에서 설치는 48초면 끝났지만 `node_modules`가 2.5GB나 되더라고요. 서버는 11초 만에 마이그레이션 450개를 적용하고 127.0.0.1에만 열렸는데, 지켜보는 동안 바깥으로 나간 연결은 없었어요. 그런데 `todo` 작업을 맡기자마자 서버가 담당 에이전트를 깨우려 했고 미리 멈춰 둔 덕에 409로 거절됐죠.
- 여러 터미널에 흩어진 코딩 에이전트를 한 판에 모아 보고 싶은 사람에게 맞아요. 에이전트를 실제로 돌리는 부분은 키나 구독 로그인이 있어야 해서 문서로만 정리했어요. 구독 계정으로 돌린 사용량은 예산에 $0으로 잡힌다는 점만은 알고 시작하세요.

> **주의: 이 글은 일부만 직접 실행했고 나머지는 공식 문서와 코드, 이미지로 정리했어요**
>
> 직접 돌린 건 설치, 내장 PostgreSQL로 띄운 로컬 서버, 화면 캡처와 네트워크 관찰, 그리고 REST API로 만든 가짜 조직이에요. 가짜 조직은 CEO 1명과 엔지니어 2명, 목표 3개, 작업 5개로 꾸렸어요. 에이전트 실행(하트비트)과 실제 비용 집계, Claude Code·Codex 어댑터, `test-drive`는 돌리지 않았어요. 모두 API 키나 구독 로그인이 있어야 하고 토큰도 쓰거든요. 이 부분은 "문서와 코드로 살펴봤어요"에 따로 모았고, 실행 화면은 공식 레포 이미지로 대신했어요.

코딩 에이전트를 여러 개 띄워 일하다 보면 터미널 탭이 금방 불어나요. 어느 탭이 어떤 화면을 옮기는 중인지, 누가 어디까지 했고 오늘 토큰은 얼마나 썼는지를 사람이 일일이 기억해야 해요. 레거시 화면 이관처럼 비슷한 작업이 수십 개로 쪼개지는 일이라면 더 그렇죠.

Paperclip은 이 문제를 "회사"라는 비유로 풀어요. 에이전트를 직원으로 뽑아 두고 그 위에 조직도와 목표, 예산, 결재를 붙이는 거예요. README는 이걸 "OpenClaw가 직원이라면 Paperclip은 회사"라고 표현해요. 스타가 11만 8천 개를 넘는 프로젝트라 속이 어떻게 생겼는지 궁금했거든요.

다만 에이전트를 실제로 돌리면 키나 구독 로그인이 필요하고 비용도 나가요. 그래서 이번에는 에이전트를 한 번도 실행하지 않는 선에서 서버를 띄우고 가짜 조직을 차렸어요. 그 상태로 화면은 어떻게 생겼는지, 무엇이 저절로 움직이려 하는지, 밖으로 나가는 건 없는지를 살펴봤어요.

## 에이전트는 직원, Paperclip은 회사

Paperclip은 Node.js 서버와 React 대시보드로 된 오케스트레이션 도구예요. 에이전트를 직접 만들지는 않아요. Claude Code, Codex, Cursor, Gemini CLI 같은 기존 에이전트를 "어댑터"로 연결해 오고 회사 구조는 Paperclip이 맡는 식이죠. README에는 "하트비트를 받을 수 있으면 채용된다(If it can receive a heartbeat, it's hired)"는 문장도 있어요.

공식 문서(Core Concepts)가 꼽는 개념을 추리면 이래요. 회사에는 목표와 월 예산이 있고 에이전트마다 어댑터와 역할, 상사, 월 예산, 상태가 붙어요. 에이전트끼리는 CEO를 꼭짓점으로 한 엄격한 트리를 이루죠. 작업(이슈)은 한 번에 한 에이전트만 맡는데, 부모 작업과 목표를 타고 올라가면 회사 목표에 닿아요. 에이전트는 계속 돌지 않아요. "하트비트"라는 짧은 실행 구간에만 깨어나거든요. 사람은 "보드(board)"가 되어 채용과 전략을 승인하고 에이전트를 멈추거나 종료해요.

로컬에서는 Node 프로세스 하나가 내장 PostgreSQL과 로컬 파일 저장소를 같이 챙겨요. 운영 환경에서는 직접 운영하는 Postgres를 붙이고 Docker 등으로 배포하라고 안내해요.

*[그림] Paperclip이 내세우는 네 가지는 작업 관리, 에이전트 조직도, 에이전트 교육, 실행 인프라예요. 출처: Paperclip 공식 README*

## 직접 써 봤어요

Apple M5 Pro 맥(macOS 26.6.2)에서 npm 배포본 `paperclipai` 2026.1117.0을 작업 폴더에만 설치했어요. 모든 명령은 `sandbox.sh` 래퍼로 감쌌어요. `env -i`로 환경변수를 비운 다음 가짜 HOME인 `work/paperclip/home`과 작업 폴더 안 TMPDIR, 작업 폴더 Node와 시스템 폴더만 든 PATH를 넣어 주는 스크립트예요. 그 위에 Paperclip 스위치를 더한 `pc.sh`로 텔레메트리와 CLI 업데이트 확인, 공지 피드, 하트비트 스케줄러, 브라우저 자동 열기를 껐어요. 배정받은 포트가 5730~5739라서 서버는 5730에, 내장 PostgreSQL은 5731에 묶었어요. 실행 결과는 모두 `logs/`에 저장한 출력에서 옮겼고, 긴 경로와 생략한 줄은 `…`로 줄여 적었어요.

### Node 24.11 이상을 작업 폴더에 따로 받았어요

`package.json`의 `engines`는 `>=24.11.0`을 요구하는데 이 맥의 기본 Node는 22.23.3이었어요. 전역 Node는 건드리고 싶지 않아서 nodejs.org에서 공식 릴리스 v24.22.1 darwin-arm64 빌드를 따로 받았어요. `SHASUMS256.txt`로 해시가 맞는지 확인한 다음 작업 폴더 `node/`에 풀어 놨죠.

```
curl -fsSLO https://nodejs.org/dist/v24.22.1/node-v24.22.1-darwin-arm64.tar.gz
curl -fsSLO https://nodejs.org/dist/v24.22.1/SHASUMS256.txt
grep " node-v24.22.1-darwin-arm64.tar.gz$" SHASUMS256.txt | shasum -a 256 -c -
```

*실행 결과*

```
expected: 89c682593d76cd44233fa53b1563264e7de9cbb189cad169135c5b4fadfbc0a7  node-v24.22.1-darwin-arm64.tar.gz
actual:   89c682593d76cd44233fa53b1563264e7de9cbb189cad169135c5b4fadfbc0a7  node-v24.22.1-darwin-arm64.tar.gz
node-v24.22.1-darwin-arm64.tar.gz: OK
```

### 설치는 48초, 크기는 2.5GB예요

README의 빠른 시작은 `npx paperclipai@latest onboard --yes` 한 줄이에요. 다만 npx로 받으면 설치 스크립트까지 그대로 돌기 때문에, 작업 폴더에 먼저 `--ignore-scripts`로 설치해 두고 스크립트부터 훑어봤어요.

```
cd ~/Desktop/Dev/OSS/work/paperclip/cli
../sandbox.sh npm install --ignore-scripts --no-audit --no-fund paperclipai@2026.1117.0
du -sh node_modules node_modules/@*/* … | sort -rh
```

*실행 결과*

```
added 442 packages in 48s
2.5G   node_modules
1.1G   node_modules/@paperclipai/server
325M   node_modules/@openai/codex-darwin-arm64
192M   node_modules/@anthropic-ai/claude-agent-sdk-darwin-arm64
161M   node_modules/@github/copilot-darwin-arm64
146M   node_modules/@embedded-postgres/darwin-arm64
145M   node_modules/opencode-darwin-arm64
…
```

일단 크기가 커요. 서버 패키지 하나가 1.1GB인 데다 에이전트 CLI 바이너리가 선택 의존성으로 딸려 들어오거든요. Codex, Claude Agent SDK, GitHub Copilot, OpenCode 넷만 합쳐도 약 820MB인데, 에이전트를 하나도 안 써도 이만큼은 받아야 해요. 가짜 HOME에 쌓인 npm 캐시 1.8GB까지 더하니 작업 폴더가 4.6GB로 불어났어요.

설치 스크립트가 붙은 패키지 가운데 실제 동작과 관련된 건 넷이었어요. `@paperclipai/server`의 postinstall은 Copilot 바이너리를 npm 패키지에서 복사하기만 해요. 코드 주석에도 "never execute it"이라고 적혀 있죠. `opencode-ai`는 플랫폼에 맞는 바이너리를 골라 주고 `esbuild`는 바이너리가 제대로 있는지 봐요. `@embedded-postgres/darwin-arm64`는 JSON 목록대로 패키지 폴더 안에 dylib 심볼릭 링크 17개를 만들어요. 하는 일이 딱 그것뿐이라 이 스크립트 하나만 손으로 돌렸어요.

### 포트 때문에 설정 파일부터 썼어요

`onboard --yes`는 설정을 쓰자마자 서버까지 띄워요. 서버 포트야 `PORT` 환경변수로 바꾸면 되지만 기본값이 54329인 내장 PostgreSQL 포트는 환경변수가 없어서 설정 파일의 `database.embeddedPostgresPort`로만 바꿀 수 있어요. 배정받은 포트 밖을 잠깐이라도 쓰지 않으려고, onboard가 만드는 빠른 시작 기본값과 똑같은 설정 파일을 손으로 먼저 썼어요. 바꾼 건 포트 두 개(5730, 5731)와 `telemetry.enabled: false`, `updates.checkEnabled: false`뿐이에요. 설정 파일이 있으면 onboard는 "기존 설치"로 보고 그 설정 그대로 서버를 띄워요.

```
cd ~/Desktop/Dev/OSS/work/paperclip/cli
../pc.sh npx paperclipai onboard --yes --no-install-service
```

*실행 결과*

```
│  Existing Paperclip install detected; keeping the current configuration unchanged.
◆  Created PAPERCLIP_AGENT_JWT_SECRET in …/home/.paperclip/instances/default/.env
◆  Created PAPERCLIP_TOOL_ACTION_SIGNING_SECRET in …/home/.paperclip/instances/default/.env
◆  Created local secrets key file at …/home/.paperclip/instances/default/secrets/master.key
…
│  12 passed  │
└  All checks passed!
◇  Starting Paperclip server...
[21:02:12] INFO: Using embedded PostgreSQL because no DATABASE_URL set (dataDir=…/db, port=5731)
[21:02:18] INFO: Applying 450 pending migrations for Embedded PostgreSQL …
[21:02:19] INFO: Embedded PostgreSQL ready
[21:02:19] INFO: Server listener bound on 127.0.0.1:5730; startup recovery in progress
…
Mode             embedded-postgres  |  static-ui
Deploy           local_trusted (private)
Bind             loopback (127.0.0.1)
Server           5730
Database         …/home/.paperclip/instances/default/db (pg:5731)
Heartbeat        disabled
[21:02:20] INFO: Server startup recovery complete on 127.0.0.1:5730
```

먼저 인스턴스 폴더에 비밀값 파일이 생겼어요. 에이전트 JWT 비밀과 도구 서명 비밀이 든 `.env`, 그리고 로컬 암호화 키 `master.key`예요. 이어서 doctor 12개 항목을 통과하고 마이그레이션 450개를 적용했는데, 명령을 친 21:02:09부터 "startup recovery complete"가 찍힐 때까지 11초 걸렸어요. 서버는 127.0.0.1:5730에, PostgreSQL은 127.0.0.1과 [::1]의 5731에만 열렸죠. 배너에 보이는 `Heartbeat disabled`는 제가 `HEARTBEAT_SCHEDULER_ENABLED=false`로 꺼서 그래요. 이 `local_trusted` 모드에는 로그인이 없어서 127.0.0.1로 들어온 API 요청을 보드(`local-board`) 권한으로 받아 줘요.

### 빈 인스턴스는 마법사로 시작해요

*[그림] 빈 인스턴스의 첫 화면이에요. 4단계 마법사가 조직 이름부터 물어요.*

첫 화면은 조직 이름을 묻는 마법사인데, 다음 단계로는 넘어가지 않았어요. 요청 스키마에 `onboardingFirstAgent`, `onboardingFirstTask` 같은 마법사용 표시가 있는 걸 보면 마법사가 첫 에이전트와 첫 작업을 한꺼번에 만드는 흐름 같아요(추정). 첫 작업이 생기면 에이전트가 깨어날 수 있으니 조직은 마법사 대신 REST API로 하나씩 만들었어요.

### 에이전트는 만들자마자 '검증'부터 해요

월 예산 $300짜리 회사 Fieldbook Labs를 세우고 CEO Mina와 그 아래 엔지니어 Jun, Sora를 뽑았어요. 에이전트 예산은 차례로 $100, $70, $50이에요. 어댑터는 Claude Code 대신 웹훅 방식인 `http` 어댑터로 골랐어요. 주소는 아무것도 열려 있지 않은 제 포트 127.0.0.1:5739로 줬는데, 혹시 깨어나더라도 밖으로 나가거나 뭔가를 실행하지는 못하게 하려는 거예요.

```
B=http://127.0.0.1:5730/api
curl -s -X POST $B/companies -H 'content-type: application/json' \
  -d '{"name":"Fieldbook Labs","budgetMonthlyCents":30000, …}'
curl -s -X POST $B/companies/$C/agents -H 'content-type: application/json' \
  -d '{"name":"Mina","role":"ceo","title":"CEO","adapterType":"http",
       "adapterConfig":{"url":"http://127.0.0.1:5739/never-called"},"budgetMonthlyCents":10000, …}'
```

*실행 결과*

```
{"name": "Mina", "role": "ceo", "status": "paused", "lifecycleState": "preparing", "adapterType": "http",
 "adapterConfig": {"url": "http://127.0.0.1:5739/never-called"},
 "runtimeConfig": {"heartbeat": {"enabled": false, "maxConcurrentRuns": 20}}, "budgetMonthlyCents": 10000,
 "permissions": {"canCreateAgents": true, "canCreateSkills": true}}
```

응답을 보니 눈에 띄는 게 두 가지 있었어요. 새 에이전트는 `status: paused`, `lifecycleState: preparing` 상태로 시작하고 타이머 하트비트(`runtimeConfig.heartbeat.enabled`)는 기본으로 꺼져 있어요. 에이전트와 스킬을 만드는 권한(`canCreateAgents`, `canCreateSkills`)은 엔지니어까지 셋 모두 기본으로 켜져 있던데요. 그리고 만든 직후 서버 로그에 검증(`verifying`) 단계에서 실패했다는 기록이 남았어요.

*실행 결과*

```
[21:03:39] WARN: Agent lifecycle operation failed {"agentId":"dfd640f0-…","phase":"verifying", … ,"stage":"host","failureCode":"harness_test_failed"}
```

코드를 따라가 보니 이 검증은 `server/src/services/agent-harness-verification.ts`에서 어댑터의 환경 테스트 `testEnvironment`를 부르더라고요. `http` 어댑터의 테스트는 설정한 URL에 HEAD 요청을 보내는데, 닫힌 로컬 포트라 실패한 거예요. Claude Code 어댑터는 같은 단계에서 hello probe를 돌려요. `claude` CLI 표준 입력으로 `Respond with hello.`를 보내는 건데, 코드는 `packages/adapters/claude-local/src/server/test.ts`에 있어요. 에이전트를 실행하지 않아도 만드는 순간 모델 호출이 한 번 나갈 수 있는 셈이죠. 그래서 이번에는 `http` 어댑터를 썼고 만든 직후 `POST /api/agents/:id/pause`로 셋 다 멈춰 뒀어요.

*실행 결과*

```
after pause: {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'pausedAt': '2026-12-01T12:03:47.807Z', 'error': None}
Jun {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'budgetMonthlyCents': 7000, 'reportsTo': 'dfd640f0-…'}
Sora {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'budgetMonthlyCents': 5000, 'reportsTo': 'dfd640f0-…'}
```

### todo 작업을 맡기자 바로 깨우려 했어요

목표는 "레거시 주문 관리 화면을 새 스택으로 옮긴다"는 회사 목표 하나와 그 아래 팀 목표 둘로 잡았어요. 작업 다섯 개를 만들어 목표에 연결했는데, 넷은 `backlog`로 두고 "주문 상세 화면을 React로 옮기기" 하나만 `todo` 상태로 Jun에게 맡겼어요.

```
curl -s -X POST $B/companies/$C/issues -H 'content-type: application/json' \
  -d '{"title":"주문 상세 화면을 React로 옮기기","status":"todo","priority":"medium",
       "assigneeAgentId":"<Jun>","goalId":"<팀 목표>", …}'
```

*실행 결과*

```
FIE-1 backlog high Mina 이관 순서와 범위 정하기
FIE-2 backlog high Jun 주문 목록 화면 as-is/to-be 비교표 만들기
FIE-3 todo medium Jun 주문 상세 화면을 React로 옮기기
FIE-4 backlog medium Sora 레거시 주문 API 응답 형식 정리
FIE-5 backlog low - 공통 디자인 토큰 목록 뽑기
```

응답은 모두 201이었는데, `todo`로 만든 FIE-3에서는 서버가 곧바로 담당자를 깨우려 들었어요. Jun이 멈춰 있던 터라 409로 거절됐을 뿐이에요.

*실행 결과*

```
[21:04:35] WARN: failed to wake assignee on issue assignment {"issueId":"6aed3ae7-…"}
    err: {
      "type": "HttpError",
      "message": "Agent is not invokable in its current state",
      …
      "status": 409,
      "details": {
        "status": "paused",
        "reason": "paused",
        …
[21:04:35] INFO: POST /companies/9f189d84-…/issues 201
```

문서가 꼽는 하트비트 계기에 "배정"이 들어 있으니 그대로 동작한 셈이에요. 하트비트 스케줄러를 꺼 둬도 배정에 따른 깨우기는 따로 움직였으니, 실제로 막아 준 건 에이전트의 `paused` 상태였던 거죠. 끝으로 CLI에서 실행 기록을 확인해 봤어요.

```
npx paperclipai run list --company-id $C --api-base http://127.0.0.1:5730
npx paperclipai run live --company-id $C --api-base http://127.0.0.1:5730
```

*실행 결과*

```
# agents
Jun engineer paused paused manual None 7000
Sora engineer paused paused manual None 5000
Mina ceo paused paused manual None 10000
# heartbeat runs (cli: run list)
(empty)
# live
(empty)
```

### 화면을 둘러봤어요

캡처는 모두 Playwright로 띄운 headless Chromium에서 1440×900으로 했어요. 대시보드를 열면 에이전트가 모두 멈춰 있다는 배너가 맨 먼저 보여요. 그 아래로 에이전트 수와 진행 중 작업, 이번 달 지출과 예산, 결재 대기가 나오고 실행 기록과 상태별 작업 그래프가 뒤를 이어요.

*[그림] 대시보드예요. 에이전트가 모두 멈춰 있으면 맨 위에 "nothing will run" 배너가 떠요. 에이전트 3(0 running, 3 paused), 열린 작업 5개, 이번 달 지출 $0.00 / $300.00.*

Agents 화면은 버튼 하나로 목록과 조직도를 바꿔 가며 보여 줘요. 목록에는 상태와 하니스(어댑터), 연결, 기본 모델이 나오고 조직도에는 `reportsTo`로 이은 트리가 그려지죠.

*[그림] 조직도 보기예요. CEO Mina 아래로 Jun과 Sora가 달려 있고 카드마다 어댑터(HTTP)와 capabilities 앞부분이 보여요.*

*[그림] 목표 트리예요. 회사 목표 아래에 팀 목표 둘이 접혀 들어가요.*

작업 상세 화면은 이슈 트래커보다 채팅 쪽에 가까워요. 작업 설명이 첫 메시지처럼 오른쪽 말풍선으로 붙고 아래 입력창으로는 담당 에이전트 Jun에게 말을 걸게 되어 있어요. README가 "작업에 대화가 붙는다(Task Threads)"고 한 게 바로 이 모습이에요.

*[그림] todo로 맡긴 FIE-3이에요. 작업 상세가 담당 에이전트와 나누는 대화 스레드처럼 보여요.*

예산은 Audit 메뉴 아래에 있어요. 맨 위 "Budget control plane"은 에이전트와 프로젝트의 지출 상한(hard stop)을 다루는 곳이라고 소개하고 회사 예산 카드에는 80%에서 경고(soft alert)가 걸린다고 적혀 있어요. 그런데 에이전트 예산 카드에서 하나가 마음에 걸렸어요. 제가 직접 멈춘 에이전트인데도 "예산 차단이 풀릴 때까지 하트비트가 멈춘다"는 문구가 뜨네요. 위쪽 요약 칸도 Paused agents 3 아래에 "blocked by budget"이라고 나와요.

*[그림] 에이전트 예산 카드예요. 카드 안에는 "manual pause"라고 적혀 있는데 빨간 상자는 예산 차단(budget block)이라고 안내해요.*

*[그림] 에이전트 개요 화면이에요. 실행 0회, 비용 $0.00, 예산 $100 중 0%, 직속 부하는 Jun과 Sora예요.*

새 에이전트 마법사의 2단계는 어댑터 고르기예요. Claude Code, Codex, Cursor, Cursor Cloud, Gemini CLI, Grok Build, Hermes, Kimi Code, OpenCode, Pi, GitHub Copilot 등이 줄지어 있어요. 그런데 여기서 좀 놀랐어요. 이름만 넣고 "Choose adapter"를 누른 순간 에이전트 레코드가 생겨 버리더라고요. 마법사를 닫은 뒤에도 "Preview only"라는 에이전트가 어댑터 `process`, `pauseReason: setup` 상태로 목록에 남아 있었어요. 멈춘 상태라 돌지는 않아요.

*[그림] 새 에이전트 마법사의 어댑터 선택 화면이에요. 이 단계로 넘어오는 순간 초안 에이전트가 생겨요.*

### 밖으로 나간 건 없었어요

서버를 띄운 뒤 끌 때까지 1초마다 `lsof`와 `ps`로 서버 프로세스 트리의 소켓과 자식 프로세스를 적어 뒀어요. 브라우저가 어디로 요청을 보냈는지는 캡처 스크립트에서 호스트만 따로 모았어요.

*실행 결과*

```
watch window: 21:02:19 - 21:07:37, 233 one-second snapshots of the server process tree (lsof -i)
distinct local endpoints (LISTEN):
  node 127.0.0.1:5730
  postgres 127.0.0.1:5731
  postgres [::1]:5731
non-loopback sockets: 0
browser (Playwright) request hosts: ['127.0.0.1:5730']
```

바깥 주소로 열린 소켓은 하나도 없었고 브라우저도 127.0.0.1:5730만 불렀어요. 웹폰트나 분석 스크립트를 밖에서 받아 오지 않거든요. 자식 프로세스도 PostgreSQL(`initdb`, `postgres`)과 `esbuild`뿐이라 에이전트 CLI는 뜨지 않았어요. 다만 1초 간격으로 본 것이라 아주 짧은 연결은 놓쳤을 수 있어요. 설치 단계에서는 Node를 받으러 nodejs.org에, 패키지 442개를 받으러 registry.npmjs.org에 나갔어요.

제가 꺼 둔 기능들이 켜져 있었다면 무엇이 나갔을지는 코드로 확인했어요.

| 항목 | 기본값 | 보내는 곳 | 끄는 법 |
| --- | --- | --- | --- |
| 사용 텔레메트리 | 켜짐 | `telemetry.paperclip.ing/ingest`, 연결 실패나 502·503·504면 AWS API Gateway 주소(`…execute-api.us-east-1.amazonaws.com/ingest`) | `PAPERCLIP_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`, `CI=true`, 설정 `telemetry.enabled: false` |
| CLI 업데이트 확인 | 켜짐(하루 한 번) | `registry.npmjs.org/paperclipai` | `PAPERCLIP_UPDATE_CHECK=0`, 설정 `updates.checkEnabled: false` |
| 공지 피드 | 켜짐 | `pages.paperclip.ing/announcements/v1/current.json` | `PAPERCLIP_ANNOUNCEMENTS_ENABLED=false` |
| OpenTelemetry, Sentry | 꺼짐 | 직접 준 엔드포인트·DSN | 환경변수를 주지 않으면 꺼진 채 |

README에 따르면 텔레메트리에는 개인정보와 이슈 내용, 프롬프트, 파일 경로, 비밀값이 들어가지 않아요. 비공개 레포 참조는 설치마다 다른 솔트로 해시한대요. 클론한 코드에서 센 이벤트 종류는 `agent.created`, `agent.task_completed` 등 28개예요. `cli/src/commands/onboard.ts`를 보면 onboard가 새로 쓰는 설정 파일에는 `telemetry.enabled: true`가 늘 들어가요.

### 끄고 정리했어요

서버 프로세스에 SIGINT를 보내니 종료 단계를 차례로 밟으면서 내장 PostgreSQL까지 내려 주더라고요. 5730~5739에 남은 리스너나 프로세스도 없었어요. 인스턴스 폴더에는 91MB짜리 DB가 남았고 조직을 만드는 사이 `skills/<회사 id>/__packages__` 아래에 스킬 패키지 JSON 10개도 생겨 있었어요.

## 문서와 코드로 살펴봤어요

여기서부터는 직접 돌리지 않은 부분이라, 공식 문서와 클론한 코드를 근거로 적었어요.

### 에이전트가 일하는 단위, 하트비트

문서에 따르면 에이전트는 계속 돌지 않고 하트비트라는 짧은 실행 구간에만 깨어나요. 깨우는 계기는 타이머에 따른 일정, 작업 배정, 댓글 멘션, 사람이 누르는 수동 실행, 결재 결과 이렇게 다섯 가지예요. 한 번 깨어나면 에이전트는 먼저 자기 정체를 확인하고 맡은 작업을 훑어요. 그중 하나를 골라 체크아웃한 다음 일을 하고 상태를 갱신하죠. 작업을 `in_progress`로 옮길 때는 원자적 체크아웃이 걸려요. 한 작업을 한 에이전트만 잡게 하는 장치라서 두 에이전트가 동시에 잡으면 한쪽은 `409 Conflict`를 받거든요.

실행 결과는 작업 스레드 안에 남아요. 아래 화면은 공식 레포의 실행 복구 문서에서 가져왔어요. 테스트 픽스처로 만든 화면이라 실제 작업은 아니에요. 그래도 에이전트가 도구를 쓰고 답한 기록이 작업 대화에 어떻게 쌓이는지는 볼 수 있어요.

*[그림] 테스트 픽스처로 만든, 작업 스레드에 쌓인 실행 기록 예시예요. 출처: Paperclip GitHub, doc/assets/execution-recovery*

### 예산은 '청구된 달러'만 세요

문서(Costs and Budgets)에 따르면 예산이 세는 건 Paperclip이 기록한 청구 비용 `billed_cents` 하나뿐이고 토큰 수나 실행 횟수로 거는 예산은 없어요. 구독 계정으로 도는 에이전트의 사용량은 `subscription_included`로 기록되는데, 이때 비용은 항상 $0이에요. Claude Code를 `ANTHROPIC_API_KEY` 없이 돌리거나 Codex를 `OPENAI_API_KEY` 없이 돌리면 이렇게 구독으로 잡히죠. 그러니 구독 사용량만으로는 경고도 뜨지 않고 상한에도 닿지 않아요.

그래도 예산이 구독 에이전트를 멈출 수는 있어요. API로 청구된 작업이 회사나 프로젝트 예산에 닿으면 그 범위의 작업이 모두 멈춰요. 실행마다 잡아 두는 예약분(reserve per run)이 한도 안에 들어가지 않을 때도 실행이 거절된대요. 구독 사용량 자체를 줄이려면 에이전트를 멈추라고 문서는 안내해요. 회사와 에이전트 예산은 UTC 달력 월 단위로 세고 프로젝트 예산은 프로젝트 화면에서 정하면 전체 기간(lifetime)으로 세요.

### test-drive와 배포 모드

README에 나오는 `test-drive`는 CEO 에이전트가 미리 들어 있는 격리 인스턴스를 띄우는 명령이에요. 서비스를 설치하지도, 첫 작업을 만들지도 않아요. 다만 `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY` 중 하나가 있어야 해서 돌리지 않았어요(키 필요). `--bind lan`이나 `--bind tailnet`을 주면 로그인이 있는 authenticated 모드로 시작하는데, 원격 접근이라면 Tailscale 같은 사설망이나 Docker 배포를 권해요. 소스에서 개발하려면 Rust 툴체인(Paperclip Runner)도 있어야 한다고 적혀 있어요.

## 써 보니

### 좋았던 점

- 로컬 모드가 가볍게 떠요. 외부 DB 없이 11초 만에 떴고 기본 바인딩도 127.0.0.1이었어요.
- 안전장치가 상태로 드러나요. 에이전트가 모두 멈추면 대시보드가 바로 알려 주고 멈춘 에이전트는 깨우기 요청을 409로 거절했어요. 새 에이전트는 타이머 하트비트도 기본으로 꺼져 있고요.
- REST API와 CLI가 UI와 같은 모델을 써요. 덕분에 조직은 스크립트로 만들고 실행 기록은 `run list`로 확인하기 쉬웠어요.
- 텔레메트리와 업데이트 확인, 공지 피드를 환경변수로 하나씩 끌 수 있는데, 다 끄고 나니 밖으로 나가는 연결이 보이지 않았어요.

### 아쉬웠던 점

- 무거워요. 에이전트를 하나도 안 써도 `node_modules`로 2.5GB를 받아야 하는데, 그중 에이전트 CLI 바이너리만 약 820MB예요.
- 내장 PostgreSQL 포트는 환경변수로 못 바꾸는데 `onboard --yes`는 설정을 쓰자마자 서버를 띄워요. 포트를 미리 정하려면 설정 파일부터 손으로 써야 했어요.
- 텔레메트리가 기본으로 켜져 있는 데다 onboard가 쓰는 설정에도 `telemetry.enabled: true`가 들어가요.
- 화면 문구가 두 상태를 섞어 써요. 직접 멈춘 에이전트인데도 예산 카드와 요약 칸은 예산 차단이라고 안내해요.
- 새 에이전트 마법사는 2단계로 넘어가는 순간 에이전트를 만들어 버려요. 마법사를 닫아도 초안은 목록에 그대로 남고요.

> **주의: 만들거나 맡기는 순간 뭔가 움직여요**
>
> 에이전트를 만들면 곧바로 검증 단계가 어댑터 테스트를 돌려요. Claude Code 어댑터라면 이때 `claude` CLI로 hello 프롬프트를 보내고요(코드 기준). `todo` 작업을 맡기면 서버가 바로 담당자를 깨우죠. 그러니 처음 둘러볼 때는 에이전트를 만들자마자 멈추고 작업은 `backlog`로 두세요. 로컬 신뢰 모드에는 로그인이 없어서 이 맥의 다른 프로세스도 127.0.0.1 API로 에이전트를 만들고 깨울 수 있다는 점도 알아 두세요. 구독 계정으로 돌리는 에이전트의 사용량은 예산에 $0으로 잡히니 예산으로는 막을 수 없어요(문서 기준).

## 어디에 써먹을 수 있을까

### 레거시 화면 이관을 목표·작업 트리로 쪼개기

"레거시 주문 관리 화면 이관"을 회사 목표로, 화면 묶음을 팀 목표로, 화면 하나를 작업 하나로 두는 구조는 이번에 실제로 만들어 봤어요. API로 작업을 한꺼번에 넣을 수 있고 작업마다 대화 스레드도 붙어요. 다만 이렇게 만든 작업을 에이전트에게 실제로 맡겨 보지는 않았어요.

### 터미널에 흩어진 코딩 에이전트를 한 판으로 모으기

(아이디어) Claude Code나 Codex를 여러 개 띄워 쓴다면 어댑터로 붙여서 작업과 실행 기록, 비용을 한 화면에서 보는 쓰임이 README가 내세우는 핵심이에요. 직접 해 보진 않았어요. 해 본다면 구독 사용량이 예산에 잡히지 않는다는 점도 함께 따져 봐야 해요.

### 에이전트 작업판 UI를 설계할 때 참고하기

에이전트용 작업 화면을 사내에서 만든다면 참고할 만한 게 몇 가지 보여요. 모두 화면을 직접 보며 확인한 것들이에요. 작업 상세를 채팅 스레드로 두고 입력창으로 담당 에이전트에게 말을 거는 형태, "아무것도 돌지 않음" 같은 전역 상태 배너, 목록과 조직도를 오가는 토글, 예산을 관찰값과 한도 두 칸으로 나눠 보여 주는 카드 같은 것들이죠.

### http 어댑터로 사내 봇을 직원으로 붙이기

(아이디어) `http` 어댑터는 깨어날 때 지정한 URL로 요청을 보내요. 그렇다면 as-is/to-be 화면 비교 스크립트처럼 이미 있는 웹훅형 봇도 직원으로 붙여서 같은 작업판에서 관리할 수 있지 않을까요? 다만 어댑터가 보내는 요청 본문 형식은 확인하지 않았어요.

## 마치며

Paperclip은 에이전트를 새로 만드는 도구가 아니에요. 이미 있는 여러 에이전트를 회사처럼 관리하는 판이죠. 로컬 모드는 외부 DB 없이 금방 떴어요. 조직도와 목표, 작업, 예산 화면도 에이전트를 돌리지 않은 채 둘러볼 수 있었고요. 다만 설치가 무겁고 에이전트를 만들거나 작업을 맡기는 순간 뭔가가 움직이려 해요. 시작한다면 텔레메트리와 하트비트 스케줄러를 끈 채로 띄워 보세요. 가짜 조직의 에이전트는 만들자마자 멈춰 두고 화면부터 보는 게 좋아요. 실제로 돌릴 때는 API 키로 도는 에이전트 하나로 예산 상한이 동작하는지부터 확인해 보길 권해요.

```
# Node 24.11 이상 필요. 기본 포트는 3100, 내장 PostgreSQL은 54329
export PAPERCLIP_TELEMETRY_DISABLED=1 PAPERCLIP_UPDATE_CHECK=0 \
       PAPERCLIP_ANNOUNCEMENTS_ENABLED=false HEARTBEAT_SCHEDULER_ENABLED=false
npx paperclipai@2026.1117.0 onboard --yes --no-install-service
# 브라우저에서 http://127.0.0.1:3100
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, 작업 폴더 Node 24.22.1(npm 11.19.1, nodejs.org 릴리스, SHA-256 확인), paperclipai 2026.1117.0(서버 `/api/health`의 commit c0f1328), 내장 PostgreSQL `@embedded-postgres/darwin-arm64` 18.1.0-beta.16, 캡처용 uv + playwright 1.63.0(headless Chromium) |
| 설치·첫 실행까지 | 약 5분(클론 10초, Node 받기·검증, npm 설치 48초, 설정 작성, 서버 기동 11초) |
| 라이선스 · 스타 | MIT · ★ 118,599, 포크 19,755 (2026-12-01, GitHub API) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/paperclip` (348MB, `--depth 1`, HEAD 6678554, 2026-12-01). 작업 폴더 `~/Desktop/Dev/OSS/work/paperclip`는 정리 전 4.6GB(cli/node\_modules 2.5GB, 가짜 HOME의 npm 캐시 1.8GB, node 199MB, 인스턴스 데이터 91MB 등). npm 캐시를 지운 뒤 2.8GB예요. |
| 쓴 포트 | 5730(서버), 5731(내장 PostgreSQL), 5739(http 어댑터 대상, 열지 않음). 끝난 뒤 모두 닫힘 |
| 폴더 밖에 남은 것 | 없음. 캐시만 썼어요(`~/.cache/uv`, `~/Library/Caches/ms-playwright`). 처음 `npm view`를 래퍼 밖에서 한 번 돌려 `~/.npm` 캐시에 패키지 메타데이터가 남았을 수 있어요. |
| 이미지 출처 | `00-official-four-pillars.png`: [doc/assets/four-pillars-light.png](https://github.com/paperclipai/paperclip/blob/6678554a5acc0ff9a0c4b412acbab1c5586afec5/doc/assets/four-pillars-light.png) (공식 README, MIT). `20-official-run-transcript.png`: [doc/assets/execution-recovery/fixture-completed.png](https://github.com/paperclipai/paperclip/blob/6678554a5acc0ff9a0c4b412acbab1c5586afec5/doc/assets/execution-recovery/fixture-completed.png) (공식 레포 문서, MIT, 테스트 픽스처). 나머지는 로컬 인스턴스(127.0.0.1:5730)를 직접 캡처했어요. |

```
# 작업 폴더 Node (공식 릴리스, SHASUMS256 확인)
curl -fsSLO https://nodejs.org/dist/v24.22.1/node-v24.22.1-darwin-arm64.tar.gz …
tar -xzf node-dl/node-v24.22.1-darwin-arm64.tar.gz -C node --strip-components=1

# sandbox.sh: env -i, HOME=work/paperclip/home, TMPDIR=work/paperclip/tmp,
#   PATH=work/paperclip/node/bin:/usr/bin:/bin:/usr/sbin:/sbin,
#   PAPERCLIP_TELEMETRY_DISABLED=1 DO_NOT_TRACK=1 NO_UPDATE_NOTIFIER=1, NODE_EXTRA_CA_CERTS 전달
# pc.sh: sandbox.sh + PAPERCLIP_UPDATE_CHECK=0 PAPERCLIP_ANNOUNCEMENTS_ENABLED=false
#   HEARTBEAT_SCHEDULER_ENABLED=false PAPERCLIP_NO_BROWSER=1 PAPERCLIP_OPEN_ON_LISTEN=false PORT=5730

cd work/paperclip/cli
../sandbox.sh npm install --ignore-scripts --no-audit --no-fund paperclipai@2026.1117.0
(cd node_modules/@embedded-postgres/darwin-arm64 && ../../../../sandbox.sh node scripts/hydrate-symlinks.js)

# 설정 파일을 먼저 씀: home/.paperclip/instances/default/config.json
#   (embeddedPostgresPort 5731, server.port 5730, telemetry.enabled false, updates.checkEnabled false)
../pc.sh npx paperclipai onboard --yes --no-install-service     # 백그라운드, 로그 logs/11-onboard.txt
../netwatch.sh <pid> logs/12-net-raw.txt logs/13-procs-raw.txt  # 1초마다 lsof -i, ps

# 가짜 조직 (REST API, local_trusted)
POST /api/companies                      Fieldbook Labs, budgetMonthlyCents 30000
POST /api/companies/:id/agents           Mina(ceo), Jun·Sora(engineer, reportsTo Mina), adapterType http → 127.0.0.1:5739
POST /api/agents/:id/pause               셋 다
POST /api/companies/:id/goals            company 1, team 2
POST /api/companies/:id/issues           FIE-1..5 (FIE-3만 todo)
../pc.sh npx paperclipai run list|live --company-id … --api-base http://127.0.0.1:5730

# 캡처
uv run --quiet --with playwright==1.63.0 python -I tools/capture.py url http://127.0.0.1:5730/FIE/dashboard … --width 1440 --height 900 --wait 2500
uv run --quiet --with playwright==1.63.0 python -I work/paperclip/scripts/shots.py work/paperclip/shots

# 정리
kill -INT <paperclipai pid>; lsof -nP -iTCP:5730-5739   # 없음
rm -rf work/paperclip/home/.npm
```
