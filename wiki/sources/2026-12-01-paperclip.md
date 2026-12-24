---
name: 2026-12-01-paperclip
description: "원문 글: Paperclip, 에이전트 셋으로 차린 회사. Paperclip은 Claude Code나 Codex 같은 AI 에이전트를 조직도, 목표, 예산 체계로 묶어 관리하는 오픈소스 서버 겸 React 대시보드입니다. 실제 에이전트 추론은 실행하지 않고 설치부터 로컬 서버 기동, REST API, 웹 화면까지만 직접 검증했습니다."
metadata:
  type: "article"
  title: "Paperclip, 에이전트 셋으로 차린 회사"
  date: "2026-12-01"
  repo: "paperclipai/paperclip"
  tags: ["AI", "에이전트", "오케스트레이션", "셀프호스팅", "문서 정리"]
  reading_minutes: 24
  byline: "github.com/paperclipai/paperclip 읽는 데 24분 npm paperclipai 2026.1117.0, 클론 6678554"
  human_page: "../../site/2026-12-01-paperclip.html"
---

# Paperclip, 에이전트 셋으로 차린 회사

Paperclip은 Claude Code나 Codex 같은 AI 에이전트를 조직도, 목표, 예산 체계로 묶어 관리하는 오픈소스 서버 겸 React 대시보드입니다. 실제 에이전트 추론은 실행하지 않고 설치부터 로컬 서버 기동, REST API, 웹 화면까지만 직접 검증했습니다.

## 요약

Claude Code나 Codex 같은 기존 AI 에이전트를 가상 회사 조직도와 목표, 예산 체계로 묶어 관제하는 오픈소스 서버 겸 대시보드입니다. 에이전트 추론 없이 가상 조직만 편성해 검증한 결과, 작업을 todo로 배정하는 즉시 서버가 담당 에이전트 깨우기를 시도함을 확인했습니다.

**판정: 다중 에이전트 관제용으로 조건부 권장** 외부 DB 없이 11초 만에 로컬 모드가 기동되지만 2.5GB 설치 용량과 에이전트 생성 및 작업 배정 시점의 자동 실행 트리거를 먼저 숙지해야 합니다. 실제 에이전트 구동 품질과 과금 효율은 키 미사용으로 이번 범위에서 제외했습니다.

### 가상 회사 설립부터 하트비트 실행 및 보드 통제 흐름

1. **전사 목표 수립**: 회사를 생성하고 월 예산과 최상위 목표 아래로 세부 작업을 쪼갭니다.
2. **에이전트 채용**: 어댑터로 기존 에이전트를 등록하면 즉시 환경 검증 프로브가 실행됩니다.
3. **작업 담당 배정**: `todo` 상태로 배정하면 스케줄러가 꺼져 있어도 즉시 깨우기를 시도합니다.
4. **하트비트 실행**: 문서상 짧은 실행 주기에만 깨어나 작업을 원자적으로 체크아웃해 처리합니다.
5. **보드 결재 및 정지**: 사람이 전략을 승인하고 에이전트를 멈추며 정지 시 깨우기는 409로 차단됩니다.

### 분산된 코딩 에이전트들을 회사 조직도와 예산으로 묶는 관제 구조를 확인했습니다

수십 개 화면을 병렬로 이관할 때 터미널마다 흩어진 에이전트의 진행 상황과 비용을 한눈에 파악하기 위한 회사형 오케스트레이션 플랫폼입니다.

스타 11만 8천 개를 넘긴 프로젝트이며 과금과 외부 인증을 배제하기 위해 에이전트를 실제 실행하지 않는 선에서 로컬 서버와 가상 조직 UI, 자동 트리거 조건을 검증했습니다.

*[그림] 작업 관리, 조직도, 교육, 실행 인프라로 구성된 Paperclip 공식 README의 4대 핵심 구조도입니다.*

### 자체 모델 대신 기존 CLI를 어댑터로 채용하며 검증 범위를 이원화했습니다

Claude Code, Codex, Cursor 등을 어댑터로 연결해 CEO 산하 트리 조직도와 월 예산을 부여하고 에이전트는 짧은 하트비트 구간에만 깨어나 일합니다.

설치와 내장 DB 기동, REST API 기반 조직 편성, 소켓 감시는 직접 실행했고 키가 필요한 하트비트 런타임과 예산 정산 규칙은 공식 문서와 소스 코드로 분석했습니다.

**직접 실행해 검증한 범위**

- npm 패키지 설치 및 postinstall 스크립트 감사
- 내장 PostgreSQL 기반 루프백 로컬 서버 기동
- REST API를 통한 가상 조직 편성, CEO 1명 및 엔지니어 2명
- 헤드리스 브라우저 화면 캡처 및 외부 소켓 감시

**문서와 코드로 분석한 범위**

- 하트비트 실행 주기와 원자적 작업 체크아웃
- 종량제 및 정액 구독별 비용 집계와 예산 차단 규칙
- Claude Code 및 Codex 로컬 어댑터 실제 구동
- API 키가 필수인 `test-drive` 격리 체험 명령

### 내장 DB 포함 11초 만에 기동되지만 에이전트 바이너리 동봉으로 2.5GB를 차지합니다

Node 24.11 이상을 요구해 v24.22.1을 로컬 배치했고 선택 의존성으로 각사 에이전트 CLI 바이너리(약 820MB)가 함께 내려받아져 `node_modules`가 2.5GB에 달했습니다.

환경변수로 바꿀 수 없는 내장 PostgreSQL 포트를 설정 파일로 먼저 고정하고 텔레메트리를 끈 결과, 마이그레이션 450개를 거쳐 11초 만에 기동되었고 외부 연결은 0건이었습니다.

- 48 초: 패키지 442개 npm 로컬 설치 시간, 1회
- 2.5 GB: 에이전트 CLI 약 820MB가 포함된 `node_modules` 용량
- 11 초: 마이그레이션 450개 적용을 포함한 최초 기동 시간, 1회
- 0 개: 233초간 매초 감시한 외부 공인 네트워크 연결 수

### 에이전트 레코드를 생성하는 즉시 어댑터 환경 검증 프로브가 자동 실행됩니다

초기 마법사의 자동 실행을 피해 REST API로 월 예산 $300 회사와 에이전트 3명을 등록하고 미개방 로컬 포트를 가리키는 `http` 어댑터를 연결했습니다.

생성 직후 서버가 어댑터별 `testEnvironment`를 자동 호출했으며 코드 확인 결과 Claude Code 어댑터는 이때 실제 CLI로 hello 프롬프트를 전송하므로 생성 즉시 일시 정지를 걸어야 합니다.

*[그림] 빈 인스턴스 최초 접속 시 표시되는 4단계 조직 생성 마법사 첫 화면입니다.*

*[그림] REST API로 구성한 3인 체제 조직도이며 상하 보고선과 HTTP 어댑터 배지가 표시됩니다.*

### 스케줄러를 꺼 두어도 todo 상태로 작업을 배정하면 즉시 깨우기를 시도합니다

전사 이관 목표와 팀 목표 아래 작업 5개를 등록하면서 4개는 `backlog`로, FIE-3 하나만 `todo`로 지정해 Jun에게 배정했습니다.

전역 스케줄러를 비활성화했음에도 배정 이벤트가 즉시 깨우기를 호출했고 사전에 걸어 둔 `paused` 상태 덕분에 HTTP 409로 안전하게 차단되었습니다.

1. **`todo` 상태 배정**: API로 FIE-3 작업을 엔지니어 Jun에게 할당해 201 응답을 받았습니다.
2. **즉시 웨이크업 발동**: 타이머 스케줄러 차단과 무관하게 배정 트리거가 작동했습니다.
3. **HTTP 409 차단**: 사전 설정한 `paused` 상태가 실제 프로세스 기동을 막았습니다.

*[그림] 전사 목표 아래 두 개의 팀 목표가 연결된 계층 트리 화면입니다.*

*[그림] 담당 에이전트와의 채팅방 형태로 구성된 FIE-3 작업 상세 스레드 화면입니다.*

### 관제 UI는 직관적이나 수동 정지 오표기와 마법사 조기 생성 결함이 있습니다

대시보드 최상단의 전체 정지 배너와 채팅형 작업 스레드는 직관적이었으나 수동 정지한 에이전트를 예산 초과 차단으로 안내하는 문구 불일치가 확인되었습니다.

에이전트 추가 마법사에서도 이름만 입력하고 2단계 어댑터 선택으로 넘어가는 순간 DB에 초안 레코드가 생성되어 창을 닫아도 목록에 남았습니다.

*[그림] 전원 정지 배너와 당월 지출 $0.00 / $300.00 현황이 표시된 메인 대시보드입니다.*

*[그림] 내부 배지는 수동 정지이나 경고 상자는 예산 차단으로 잘못 표시된 예산 카드 화면입니다.*

*[그림] 진입과 동시에 미완성 초안 에이전트를 DB에 생성해 버리는 마법사 2단계 화면입니다.*

### 문서상 예산 상한은 종량제 청구 달러만 집계하며 정액 구독분은 $0으로 처리됩니다

공식 문서 기준 에이전트는 5가지 트리거로 깨어나 원자적 체크아웃으로 작업을 선점하며 동시 경합 시 409를 반환합니다.

특히 예산 통제는 청구 확정 달러만 합산하므로 정액 구독 로그인으로 도는 Claude Code나 Codex 사용량은 항상 $0으로 기록되어 한도 차단이 작동하지 않습니다.

*[그림] 공식 저장소 문서에 수록된 테스트 픽스처 기반의 작업 스레드 실행 로그 예시입니다.*

### 적합한 상황

**적합한 경우**

- 여러 터미널에 흩어진 코딩 에이전트들의 작업과 비용을 한 화면에서 볼 때
- 사내 멀티 에이전트 관리 대시보드의 조직도 및 스레드 UI를 설계할 때

**맞지 않는 경우**

- 정액 구독 계정의 에이전트 사용량을 달러 예산 상한으로 자동 차단하려 할 때
- 생성 직후 자동 검증이나 배정 즉시 깨우기 동작이 허용되지 않는 환경

### 활용 시나리오

- **대규모 레거시 화면 이관 과제를 목표와 작업 트리로 쪼갤 때** [일부 확인]: 전사 목표 아래 화면 묶음과 개별 화면 작업을 계층화해 API로 일괄 등록하는 흐름을 확인했으며 실제 에이전트 실행은 생략했습니다.
- **여러 터미널의 코딩 에이전트 현황과 비용을 한곳에 모을 때** [아이디어]: 어댑터로 에이전트를 연결해 실행 이력과 예산을 통합 관제하는 구상이며 정액 구독분은 예산에 잡히지 않습니다.
- **사내 멀티 에이전트 작업 관리 대시보드 UI를 설계할 때** [직접 확인]: 채팅형 작업 스레드와 전역 정지 배너, 조직도 토글, 예산 비교 카드 구성을 실제 구동 화면에서 확인했습니다.
- **기존 사내 웹훅 자동화 스크립트를 에이전트 조직에 편입할 때** [아이디어]: `http` 어댑터로 시각 비교 봇 등을 직원으로 등록해 같은 보드에서 배정하는 아이디어이며 요청 본문 규격 확인이 필요합니다.

### 설치 전 확인 사항

- [높음] 에이전트 생성 즉시 어댑터 검증이 돌아가며 코드 기준 Claude Code 어댑터는 실제 CLI로 hello 프롬프트를 전송합니다.
- [높음] `todo` 작업 배정은 스케줄러를 꺼도 즉시 담당자를 깨우므로 초기에는 에이전트를 일시 정지하고 작업을 `backlog`로 두어야 합니다.
- [중간] 익명 사용 텔레메트리와 업데이트 확인, 공지 피드가 기본 활성화되어 있으므로 실행 전 환경변수로 꺼야 합니다.
- [중간] 기본 `local_trusted` 모드는 로그인 없이 로컬 루프백(127.0.0.1) 요청 전체에 최고 보드 권한을 부여합니다.
- [중간] 문서 기준 정액 구독 계정의 사용량은 항상 $0으로 집계되어 예산 경고나 자동 중단이 작동하지 않습니다.

### 외부 발신과 스케줄러를 차단한 로컬 시작 명령

사전에 텔레메트리와 하트비트 스케줄러 비활성 환경변수를 선언하고 기동합니다.

```
# Node 24.11 이상 필수, 기본 웹 포트 3100 및 내장 PostgreSQL 54329
export PAPERCLIP_TELEMETRY_DISABLED=1 PAPERCLIP_UPDATE_CHECK=0 \
       PAPERCLIP_ANNOUNCEMENTS_ENABLED=false HEARTBEAT_SCHEDULER_ENABLED=false
npx paperclipai@2026.1117.0 onboard --yes --no-install-service
# 브라우저 접속: http://127.0.0.1:3100
```

## 세 줄 요약

- Node.js 서버와 React UI로 다중 에이전트를 가상 회사 구조로 운영하는 도구입니다. 개별 에이전트에 어댑터, 직책, 보고 상사, 월간 예산을 부여하고 전사 목표 아래로 세부 작업을 분해해 배정하며, 로컬 모드는 내장 PostgreSQL을 포함해 외부 DB 없이 구동됩니다.
- Node 24.22.1 환경에서 패키지 설치는 48초에 완료되었으나 선택 의존성 바이너리를 포함한 `node_modules` 용량이 2.5GB에 달했습니다. 서버는 11초 만에 DB 마이그레이션 450개를 적용하고 127.0.0.1 루프백에만 바인딩되었으며 구동 중 외부 네트워크 발신은 0건이었습니다. 단 작업을 `todo` 상태로 배정하는 즉시 서버가 담당 에이전트 깨우기를 시도했고 사전 일시 정지 설정 덕분에 409 상태로 차단되었습니다.
- 여러 터미널에 흩어진 코딩 에이전트들의 작업 현황을 단일 대시보드에서 통제하려는 사용자에게 적합합니다. 실제 모델 구동 영역은 API 키와 구독 로그인이 필요해 문서와 코드로 분석했으며, 정액 구독 계정의 사용량은 예산 집계에 항상 $0으로 기록되어 한도 차단이 걸리지 않는다는 점을 먼저 숙지해야 합니다.

> **주의: 설치와 로컬 서버, API, UI만 직접 실행하고 에이전트 구동은 문서와 코드로 정리한 글입니다**
>
> 직접 실행한 범위는 패키지 설치, 내장 PostgreSQL 기반 로컬 서버 기동, 화면 캡처와 소켓 모니터링, 그리고 REST API를 이용한 가상 조직(CEO 1명, 엔지니어 2명, 목표 3개, 작업 5개) 구성까지입니다. API 키나 유료 구독 로그인 및 토큰 소비가 수반되는 에이전트 하트비트 실행, 실비용 집계, Claude Code 및 Codex 어댑터 연동, `test-drive` 명령은 실행하지 않고 공식 문서와 소스 코드 기준으로 별도 절에 정리했으며 실행 로그 예시는 공식 저장소 이미지로 대체했습니다.

다수의 코딩 에이전트를 동시에 띄워 작업하다 보면 터미널 탭이 급격히 늘어나면서 각 세션의 담당 화면과 진행 단계, 당일 토큰 소비량을 사람이 일일이 추적하기 어려워집니다. 수십 개의 단위 화면을 병렬로 옮기는 레거시 현대화 프로젝트일수록 조율 부담이 커집니다.

Paperclip은 이 문제를 회사 조직 운영 모델로 해결합니다. 개별 에이전트를 직원으로 채용하고 그 위에 보고 체계, 상위 목표, 월간 예산, 이사회 결재를 얹는 방식이며 공식 README는 OpenClaw가 개별 직원이라면 Paperclip은 회사 전체라고 비유합니다. GitHub 스타 11만 8천 개를 넘긴 프로젝트의 실제 내부 구성을 확인했습니다.

실제 에이전트 추론 시 발생하는 외부 인증 및 과금을 배제하기 위해 에이전트 프로세스를 한 번도 띄우지 않는 조건에서 서버를 구동하고 가상 조직을 편성해 UI 완성도와 자동 트리거 조건, 외부 네트워크 연결 유무를 중점 점검했습니다.

## 기존 코딩 에이전트를 어댑터로 채용해 통제하는 회사형 오케스트레이션

자체 에이전트 모델을 개발하는 대신 Claude Code, Codex, Cursor, Gemini CLI 등 기존 에이전트 도구를 어댑터로 연결해 상위 조직 거버넌스를 제공하는 Node.js 및 React 애플리케이션입니다. 공식 README는 하트비트 신호를 수신할 수 있는 모든 대상을 직원으로 채용할 수 있다고 정의합니다(If it can receive a heartbeat, it is hired).

공식 Core Concepts 문서의 핵심 도메인 모델은 명확합니다. 회사 엔티티 아래 전사 목표와 월 예산이 존재하고 각 에이전트에는 어댑터 종류, 역할, 직속 상사, 개별 월 예산, 활성 상태가 부여되어 CEO를 정점으로 한 엄격한 트리 구조를 이룹니다. 개별 작업 이슈는 단일 담당자에게만 배정되며 상위 작업과 목표를 거슬러 올라가면 항상 회사 목표와 연결됩니다. 에이전트는 상시 대기 프로세스가 아니라 하트비트라는 짧은 실행 주기에만 깨어나며, 인간 운영자는 보드(board) 자격으로 신규 채용과 전략을 승인하고 에이전트를 일시 정지하거나 해고합니다.

로컬 실행 모드에서는 단일 Node 프로세스가 내장 PostgreSQL 인스턴스와 로컬 파일 스토리지를 통합 관리하며 프로덕션 환경에서는 외부 관리형 PostgreSQL과 Docker 컨테이너 배포를 권장합니다.

*[그림] Paperclip이 제시하는 4대 핵심 축인 작업 관리, 에이전트 조직도, 에이전트 교육, 실행 인프라 개요도입니다. 출처: Paperclip 공식 README*

## 격리 환경 기반 로컬 서버 구동, 가상 조직 편성, 네트워크 감시 검증

macOS 26.6.2, Apple M5 Pro 맥에서 npm 배포판 `paperclipai` 2026.1117.0을 작업 폴더 내부에만 설치해 검증했습니다. 모든 실행 명령은 `env -i`로 호스트 환경변수를 비우고 임시 HOME인 `work/paperclip/home`과 전용 TMPDIR, 로컬 Node 경로만 주입하는 `sandbox.sh` 래퍼로 격리했으며, 그 위에 `pc.sh` 래퍼를 얹어 텔레메트리, CLI 업데이트 조회, 공지 피드, 하트비트 스케줄러, 브라우저 자동 실행을 모두 비활성화했습니다. 배정 포트 범위인 5730~5739 안에서 웹 서버는 5730번, 내장 PostgreSQL은 5731번으로 고정했고 출력 로그는 `logs/` 기록에서 발췌해 긴 경로는 `…`로 줄였습니다.

### 엔진 요구 사항 충족을 위한 Node 24.22.1 로컬 바이너리 배치

`package.json`의 `engines` 필드가 Node 24.11 이상인 `>=24.11.0`을 강제하여 호스트 기본 Node 22.23.3으로는 구동할 수 없었습니다. 전역 환경을 변경하지 않기 위해 nodejs.org 공식 릴리스에서 v24.22.1 darwin-arm64 아카이브를 내려받고 `SHASUMS256.txt` 체크섬 일치를 검증한 뒤 작업 폴더 하위 `node/`에 압축을 풀어 사용했습니다.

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

### 48초 설치 과정의 설치 스크립트 감사와 2.5GB 디스크 점유

공식 빠른 시작 명령인 `npx paperclipai@latest onboard --yes`는 라이프사이클 스크립트를 즉시 실행하므로 먼저 `--ignore-scripts` 옵션으로 패키지만 내려받은 뒤 포함된 설치 스크립트를 전수 감사했습니다.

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

설치 용량 부담이 상당합니다. 코어 서버 패키지만 1.1GB에 달하고 Codex, Claude Agent SDK, GitHub Copilot, OpenCode 등 에이전트 CLI 바이너리들이 선택 의존성으로 일괄 수신되어 네 항목만 합쳐도 약 820MB를 차지합니다. 실제 에이전트를 하나도 연결하지 않아도 총 2.5GB의 `node_modules`가 생성되었고 격리 HOME의 npm 캐시 1.8GB를 합산해 작업 디렉터리가 일시적으로 4.6GB까지 증가했습니다.

설치 스크립트를 보유한 패키지 중 런타임 구동에 관여하는 항목은 4개였습니다. `@paperclipai/server`의 postinstall은 절대 실행하지 않는다는 코드 주석(`never execute it`)과 함께 npm 패키지 내 Copilot 바이너리 파일 복사만 수행하고, `opencode-ai`와 `esbuild`는 플랫폼 바이너리 정합성만 확인합니다. 내장 DB 구동에 필수적인 `@embedded-postgres/darwin-arm64` 스크립트는 JSON 명세에 따라 패키지 폴더 내부에 dylib 심볼릭 링크 17개만 생성함을 확인하고 해당 스크립트만 수동 실행했습니다.

### 내장 PostgreSQL 포트 고정을 위한 사전 설정 파일 작성과 11초 기동

`onboard --yes` 명령은 설정 파일 생성 직후 곧바로 서버를 기동합니다. 웹 서버 포트는 `PORT` 환경변수로 제어되지만 기본값이 54329인 내장 PostgreSQL 포트는 대응 환경변수가 없고 설정 파일의 `database.embeddedPostgresPort` 필드로만 지정할 수 있습니다. 미배정 포트 점유를 원천 차단하기 위해 빠른 시작 기본 템플릿과 동일하되 포트 두 개(5730, 5731)와 `telemetry.enabled: false`, `updates.checkEnabled: false`만 수정한 설정 파일을 먼저 작성한 뒤 onboard를 실행했습니다.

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

기동 시 인스턴스 폴더 내부에 에이전트 JWT 시크릿과 도구 서명 키가 담긴 `.env` 및 로컬 암호화 키 `master.key`가 자동 생성되었습니다. 이어서 doctor 사전 점검 12개 항목 통과와 DB 마이그레이션 450개 적용이 진행되어 21:02:09 명령 입력부터 복구 완료 로그 출력까지 총 11초가 걸렸습니다. 웹 서버는 127.0.0.1:5730, 내장 DB는 루프백 5731 포트에만 정확히 바인딩되었으며 `HEARTBEAT_SCHEDULER_ENABLED=false` 지정에 따라 `Heartbeat disabled` 배너가 표시되었습니다. 기본 `local_trusted` 모드는 별도 로그인 절차 없이 로컬 루프백으로 유입되는 모든 API 요청에 최고 권한인 `local-board` 자격을 부여합니다.

### 초기 온보딩 마법사 화면 확인과 REST API 기반 수동 생성 전환

*[그림] 초기 빈 인스턴스 접속 시 표시되는 첫 화면이며 4단계 온보딩 마법사가 조직 이름 입력을 요청합니다.*

초기 웹 화면의 마법사는 요청 스키마 내 `onboardingFirstAgent`, `onboardingFirstTask` 필드로 미루어 첫 에이전트와 첫 작업을 동시에 생성해 즉시 실행을 유발할 가능성이 있다고 판단되었습니다(추정). 의도치 않은 프로세스 기동을 막기 위해 UI 마법사는 1단계 화면만 확인하고 실제 조직 구성은 REST API로 단계별 제어하며 생성했습니다.

### 신규 에이전트 등록 즉시 자동 실행되는 어댑터 환경 검증 프로브

월 예산 $300 규모의 가상 회사 Fieldbook Labs를 생성한 뒤 CEO Mina와 산하 엔지니어 Jun, Sora 등 총 3명의 에이전트를 각각 월 예산 $100, $70, $50으로 등록했습니다. 외부 호출이나 로컬 CLI 실행을 원천 차단하기 위해 어댑터 유형은 웹훅 방식인 `http`로 지정하고 엔드포인트는 리스너가 없는 닫힌 로컬 포트 `127.0.0.1:5739`로 설정했습니다.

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

생성 응답 JSON에서 확인된 주요 기본값은 두 가지입니다. 초기 상태는 `status: paused`, `lifecycleState: preparing`이며 주기적 타이머인 `runtimeConfig.heartbeat.enabled`는 기본 비활성화되는 반면, 하위 에이전트 및 스킬 생성 권한인 `canCreateAgents`와 `canCreateSkills`는 말단 엔지니어를 포함한 3명 전원에게 기본 활성화되었습니다. 생성 직후 서버 로그에는 `verifying` 단계 실패 기록이 즉시 찍혔습니다.

*실행 결과*

```
[21:03:39] WARN: Agent lifecycle operation failed {"agentId":"dfd640f0-…","phase":"verifying", … ,"stage":"host","failureCode":"harness_test_failed"}
```

`server/src/services/agent-harness-verification.ts` 소스를 추적한 결과 에이전트 생성 직후 어댑터별 `testEnvironment` 검증 함수가 자동 호출되는 구조였습니다. `http` 어댑터는 지정 URL로 HEAD 요청을 전송하므로 닫힌 포트에서 즉시 실패 처리되었으나, 만약 Claude Code 어댑터(`packages/adapters/claude-local/src/server/test.ts`)를 선택했다면 `claude` CLI 표준 입력으로 `Respond with hello.` 프롬프트를 보내는 라이브 프로브가 실행되어 생성 시점에 곧바로 모델 호출과 토큰 소비가 발생합니다. 확인 직후 안전을 위해 `POST /api/agents/:id/pause` 엔드포인트로 세 에이전트 모두 명시적 일시 정지 상태로 전환했습니다.

*실행 결과*

```
after pause: {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'pausedAt': '2026-12-01T12:03:47.807Z', 'error': None}
Jun {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'budgetMonthlyCents': 7000, 'reportsTo': 'dfd640f0-…'}
Sora {'status': 'paused', 'lifecycleState': 'pausing', 'pauseReason': 'manual', 'budgetMonthlyCents': 5000, 'reportsTo': 'dfd640f0-…'}
```

### 스케줄러 비활성 상태에서도 즉시 발동하는 todo 작업 배정 깨우기

레거시 주문 관리 화면의 신규 스택 이관이라는 전사 목표 1개와 하위 팀 목표 2개를 수립한 뒤 총 5개의 작업을 생성해 연결했습니다. 이 중 4개는 `backlog` 상태로 두고 주문 상세 화면 React 이관 작업 1개(FIE-3)만 `todo` 상태로 지정해 엔지니어 Jun에게 배정했습니다.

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

다섯 건 모두 HTTP 201로 생성되었으나 `todo` 상태로 배정된 FIE-3에서는 서버가 즉시 담당 에이전트 깨우기를 시도했고 사전 일시 정지 조치 덕분에 HTTP 409 상태로 차단되었습니다.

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

전역 하트비트 스케줄러 환경변수를 꺼 두더라도 타이머 주기 실행만 멈출 뿐 작업 배정에 연동된 이벤트성 웨이크업은 독립적으로 작동한다는 사실이 입증되었습니다. 실질적인 실행 차단 안전장치는 에이전트 개별의 `paused` 상태뿐이었으며 CLI 실행 이력 조회에서도 실제 런 발생 건수가 0건임을 재확인했습니다.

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

### 대시보드, 조직도, 채팅형 작업 스레드 및 UI 상태 표기 오류 점검

헤드리스 Chromium 1440x900 해상도로 주요 화면을 캡처해 검토했습니다. 메인 대시보드 최상단에는 전체 에이전트가 일시 정지되어 어떠한 작업도 실행되지 않는다는 경고 배너가 노출되고 하단으로 에이전트 가동 현황, 진행 작업 수, 당월 누적 지출 대 예산, 결재 대기 건수, 상태별 작업 분포 차트가 이어집니다.

*[그림] 메인 대시보드 화면입니다. 전원 일시 정지 상태에 따라 상단에 nothing will run 안내 배너가 표시되며 에이전트 3명(0 running, 3 paused), 열린 작업 5개, 당월 지출 $0.00 / $300.00로 집계됩니다.*

Agents 메뉴는 상단 토글 버튼 하나로 테이블 목록 뷰와 트리형 조직도 뷰를 즉시 전환합니다. 목록 뷰는 가동 상태와 연결 하니스, 기본 모델을 요약하고 조직도 뷰는 `reportsTo` 참조를 따라 상하 보고 체계를 시각화합니다.

*[그림] 조직도 뷰 화면입니다. CEO Mina 산하에 Jun과 Sora가 연결되어 있고 각 카드에 HTTP 어댑터 유형과 권한 요약이 표시됩니다.*

*[그림] 목표 계층 트리 화면입니다. 최상위 전사 목표 아래에 두 개의 팀 목표가 하위 노드로 묶여 있습니다.*

개별 작업 상세 화면은 전통적인 이슈 트래커보다 메신저 대화방에 가깝게 설계되어 있습니다. 초기 작업 명세가 우측 첫 말풍선으로 배치되고 하단 메시지 입력창으로 담당 에이전트인 Jun에게 직접 지시나 피드백을 남기는 공식 문서의 Task Threads 구조입니다.

*[그림] todo 상태로 배정한 FIE-3 작업 상세 화면이며 담당 에이전트와의 1대1 대화 스레드 형태로 렌더링됩니다.*

예산 통제 메뉴는 Audit 하위에 위치합니다. 상단 Budget control plane 설명은 에이전트 및 프로젝트별 강제 중단 한도(hard stop)와 회사 예산 80% 도달 시의 사전 경고(soft alert)를 안내합니다. 다만 UI 표시 버그도 발견되었습니다. API로 직접 수동 정지시킨 에이전트들임에도 개별 예산 카드에 예산 차단이 해제될 때까지 하트비트가 중단된다는 경고문이 표시되고 상단 요약 지표 역시 Paused agents 3 하단에 blocked by budget으로 오표기되었습니다.

*[그림] 에이전트 예산 관리 화면입니다. 카드 내부 배지에는 manual pause로 정확히 찍혀 있으나 붉은 안내 상자는 예산 초과 차단(budget block)으로 잘못 설명하고 있습니다.*

*[그림] 개별 에이전트 개요 화면입니다. 누적 실행 0회, 지출 $0.00, 월 예산 $100 중 소진율 0%, 직속 부하 직원 2명(Jun, Sora) 정보가 일목요연하게 표시됩니다.*

신규 에이전트 생성 마법사 2단계에서는 Claude Code, Codex, Cursor, Cursor Cloud, Gemini CLI, Grok Build, Hermes, Kimi Code, OpenCode, Pi, GitHub Copilot 등 지원 어댑터 목록을 선택합니다. 여기서 확인된 주의 동작은 1단계에서 이름만 입력하고 Choose adapter 버튼을 누르는 즉시 DB에 에이전트 레코드가 실제 생성된다는 점입니다. 마법사를 중도 취소하고 닫은 뒤에도 어댑터 `process`, 사유 `pauseReason: setup` 상태의 Preview only 초안 에이전트가 목록에 그대로 잔류했습니다.

*[그림] 신규 에이전트 추가 마법사의 어댑터 선택 단계 화면이며 이 화면 진입과 동시에 미완성 초안 레코드가 생성됩니다.*

### 프로세스 소켓 감시를 통한 오프라인 구동 실증과 기본 텔레메트리 명세

서버 기동부터 종료까지 매 1초 간격으로 `lsof`와 `ps`를 폴링해 서버 프로세스 트리의 열린 네트워크 소켓과 하위 프로세스 생성 여부를 전수 기록하고 브라우저 요청 호스트도 별도 수집했습니다.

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

매초 감시하는 동안 외부 공인 주소로 열린 소켓은 단 한 건도 없었고 브라우저 역시 로컬 `127.0.0.1:5730` 외 외부 웹폰트나 트래킹 스크립트를 전혀 호출하지 않았습니다. 자식 프로세스도 내장 PostgreSQL(`initdb`, `postgres`)과 `esbuild`만 기동되었을 뿐 에이전트 CLI는 실행되지 않았습니다(1초 미만 단발 연결 누락 가능성 제외, 사전 설치 단계에서는 nodejs.org 및 registry.npmjs.org에서 패키지 442개 수신).

래퍼 스크립트로 비활성화해 둔 기본 네트워크 기능들의 실제 발신 대상과 차단 방법을 소스 코드 기준으로 정리했습니다.

| 기능 항목 | 초기 기본값 | 외부 전송 엔드포인트 | 비활성화 설정 방법 |
| --- | --- | --- | --- |
| 익명 사용 통계 텔레메트리 | 활성 | `telemetry.paperclip.ing/ingest`, 연결 실패 또는 HTTP 502, 503, 504 응답 시 AWS API Gateway 백업 주소(`…execute-api.us-east-1.amazonaws.com/ingest`) | 환경변수 `PAPERCLIP_TELEMETRY_DISABLED=1`, `DO_NOT_TRACK=1`, `CI=true` 또는 설정 파일 `telemetry.enabled: false` |
| CLI 신규 버전 확인 | 활성, 일 1회 주기 | `registry.npmjs.org/paperclipai` | 환경변수 `PAPERCLIP_UPDATE_CHECK=0` 또는 설정 파일 `updates.checkEnabled: false` |
| 원격 공지 피드 조회 | 활성 | `pages.paperclip.ing/announcements/v1/current.json` | `PAPERCLIP_ANNOUNCEMENTS_ENABLED=false` |
| OpenTelemetry, Sentry | 비활성 | 사용자 지정 엔드포인트 및 DSN | 관련 환경변수 미설정 시 비활성 유지 |

공식 README 기준 텔레메트리 페이로드에는 개인 식별 정보, 이슈 본문, 프롬프트, 로컬 경로, 시크릿이 제외되며 비공개 저장소 식별자는 인스턴스별 고유 솔트로 해시 처리됩니다. 소스 트리에서 확인된 이벤트 유형은 `agent.created`, `agent.task_completed` 등 총 28종이며 `cli/src/commands/onboard.ts` 확인 결과 기본 온보딩 시 생성되는 설정 파일에는 항상 `telemetry.enabled: true`가 기록됩니다.

### 정상 종료 시 내장 DB 정리 확인

서버 프로세스에 SIGINT 신호를 전송하자 순차 종료 루틴을 거쳐 내장 PostgreSQL 프로세스까지 깔끔하게 함께 내려갔으며 5730~5739 포트 대역에 잔류 리스너가 없음을 확인했습니다. 인스턴스 디렉터리에는 91MB 규모의 DB 데이터와 함께 조직 생성 과정에서 자동 풀린 스킬 패키지 JSON 10개(`skills/<회사 id>/__packages__`)가 기록되었습니다.

## 공식 문서 및 소스 코드로 확인한 하트비트 실행과 예산 한도 구조

API 키와 유료 구독 연결이 필요해 직접 구동하지 않은 런타임 실행 및 과금 통제 메커니즘은 공식 문서와 클론된 소스 코드를 대조해 확인했습니다.

### 원자적 작업 체크아웃을 포함한 5가지 하트비트 웨이크업 체계

문서상 에이전트는 상주 데몬이 아니라 짧은 하트비트 실행 윈도 동안만 깨어나 동작합니다. 웨이크업 트리거는 정기 타이머, 신규 작업 배정, 스레드 댓글 멘션, 보드의 수동 실행 클릭, 결재 완료 통보 등 다섯 가지입니다. 깨어난 에이전트는 자신의 역할 정보를 읽고 배정된 작업 중 하나를 골라 `in_progress`로 전환하는데, 이때 단일 담당자 독점을 보장하는 원자적 체크아웃 잠금이 작동하여 복수 에이전트가 동시 선점을 시도하면 후발 요청은 `409 Conflict`로 거부됩니다.

하트비트 실행 중 발생한 도구 호출과 응답 내역은 해당 작업의 대화 스레드에 순차 누적됩니다. 아래 캡처는 공식 저장소의 실행 복구 문서에 수록된 테스트 픽스처 기반 예시 화면입니다.

*[그림] 작업 스레드 내부에 기록되는 에이전트 도구 실행 및 응답 이력 예시입니다(테스트 픽스처 화면). 출처: Paperclip GitHub doc/assets/execution-recovery*

### 정액 구독 사용량이 $0으로 집계되는 달러 청구액 전용 예산 한도

공식 Costs and Budgets 문서에서 가장 주의 깊게 봐야 할 대목은 예산 집계의 기준 단위입니다. Paperclip의 예산 엔진은 오직 청구 확정 금액인 `billed_cents` 수치만 합산하며 토큰 수량이나 실행 횟수 기반의 상한 설정은 지원하지 않습니다. 따라서 API 키 없이 정액 구독 로그인으로 구동되는 Claude Code나 Codex의 사용량은 `subscription_included`로 분류되어 비용이 항상 $0으로 기록되며 아무리 많이 실행해도 예산 80% 경고나 한도 차단이 작동하지 않습니다.

단 동일 회사나 프로젝트 안에 종량제 API 키 기반 에이전트가 섞여 있어 해당 과금액이 상위 회사 또는 프로젝트 예산 상한에 도달하거나 회차별 사전 예약금(reserve per run)이 잔여 한도를 초과할 때만 산하 구독 에이전트까지 함께 실행이 정지됩니다. 순수 정액 구독 환경에서 사용량을 통제하려면 보드가 에이전트를 직접 수동 정지해야 하며, 회사 및 에이전트 예산은 UTC 월간 단위로, 프로젝트 예산은 전체 기간 누적(lifetime) 단위로 산정됩니다.

### 격리 체험용 test-drive 명령과 네트워크 노출 시 인증 모드 전환

README에 소개된 `test-drive` 하위 명령은 사전 구성된 CEO 에이전트가 포함된 임시 격리 인스턴스를 띄워 주되 백그라운드 서비스 등록이나 초기 작업 자동 생성은 생략합니다. 단 실행 시 `ANTHROPIC_API_KEY`, `OPENAI_API_KEY`, `OPENROUTER_API_KEY` 중 최소 하나가 필수여서 이번 검증에서는 생략했습니다. 외부 접속을 위해 `--bind lan`이나 `--bind tailnet` 옵션을 주면 로그인 인증이 강제되는 authenticated 모드로 전환되며 원격 운영 시에는 Tailscale 사설망이나 Docker 컨테이너 구성을 권장합니다(소스 직접 빌드 시에는 Paperclip Runner용 Rust 툴체인 추가 필요).

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 외부 인프라 의존성 없이 로컬 모드가 신속하게 구동됩니다. 별도 DB 설치 없이 내장 PostgreSQL로 11초 만에 기동되었고 기본 소켓도 루프백 127.0.0.1로 안전하게 격리되어 있습니다.
- 실행 억제 상태가 시각적 배너와 API 상태 코드로 명확히 보장됩니다. 전원 정지 시 상단 배너가 즉시 노출되고 정지된 에이전트의 배정 깨우기 요청을 HTTP 409로 확실하게 차단하며 신규 에이전트의 주기적 타이머도 기본 비활성 상태입니다.
- 웹 UI와 동일한 도메인 모델을 공유하는 REST API 및 CLI가 잘 갖춰져 있어 대규모 목표 및 작업 트리를 스크립트로 일괄 등록하고 실행 이력을 `run list`로 자동 조회하기 편리합니다.
- 텔레메트리, 버전 확인, 공지 피드 각각에 개별 비활성 환경변수가 제공되며 차단 시 런타임 외부 네트워크 통신이 완전히 사라짐을 소켓 감시로 실증했습니다.

### 아쉬운 점과 한계

- 설치 용량이 과도하게 무겁습니다. 에이전트를 전혀 실행하지 않아도 선택 의존성으로 묶인 각사 에이전트 CLI 바이너리 약 820MB가 일괄 설치되어 `node_modules`가 2.5GB를 차지합니다.
- 내장 PostgreSQL 포트 변경용 환경변수가 없고 `onboard --yes`가 설정 생성 즉시 서버를 띄우므로 비표준 포트를 쓰려면 설정 파일부터 수동 작성해야 합니다.
- 외부 사용 통계 전송이 기본 활성화되어 있고 온보딩 명령이 생성하는 설정 파일에도 `telemetry.enabled: true`가 기본 기록됩니다.
- 수동으로 일시 정지한 에이전트임에도 예산 관리 화면과 요약 지표에서 예산 초과 차단(blocked by budget) 상태로 잘못 표기하는 UI 문구 오류가 있습니다.
- 웹 UI의 에이전트 추가 마법사에서 1단계 이름 입력 직후 다음 화면으로 넘어가기만 해도 DB에 미완성 초안 에이전트 레코드가 영구 생성됩니다.

> **주의: 에이전트 생성 및 작업 배정 시점의 즉시 실행 트리거 주의**
>
> 신규 에이전트를 등록하는 순간 어댑터 환경 검증 프로브가 자동 실행되어 Claude Code 어댑터 선택 시 즉시 실제 CLI 호출과 프롬프트 전송이 발생합니다. 전역 스케줄러를 꺼 두어도 작업을 `todo` 상태로 배정하면 곧바로 담당 에이전트를 깨우므로 초기 탐색 시에는 에이전트 생성 직후 일시 정지를 걸고 작업은 `backlog` 상태로 등록해야 합니다. 로컬 기본 모드(`local_trusted`)는 무인증으로 루프백 요청에 최고 권한을 부여하며 정액 구독 계정의 사용량은 예산 한도로 차단되지 않는다는 점도 유의해야 합니다.

## 실무 적용 시나리오

### 대규모 레거시 화면 이관 과제의 목표 및 작업 트리 구조화, 일부 확인

전사 이관 목표 아래 화면 그룹별 팀 목표와 개별 화면 단위 작업을 계층적으로 쪼개고 REST API로 일괄 적재하는 관리 구조를 실증했습니다. 각 작업마다 담당 에이전트 대화 스레드가 자동 연결되나 실제 에이전트 하트비트 위임 실행은 수행하지 않았습니다.

### 다수 터미널에 분산된 로컬 코딩 에이전트의 단일 대시보드 통합, 아이디어

복수의 Claude Code나 Codex 세션을 어댑터로 등록해 작업 배정, 도구 실행 로그, API 과금 추이를 한 화면에서 관제하는 핵심 시나리오입니다. 실제 연동 시 정액 구독분은 예산 차단이 되지 않는 제약을 고려해야 합니다.

### 사내 멀티 에이전트 관제 대시보드 구축 시 UI 패턴 레퍼런스, 직접 확인

이슈 상세를 담당 에이전트와의 채팅 스레드로 풀어낸 구성, 전체 정지 상태를 알리는 상단 고정 배너, 테이블과 조직도를 오가는 뷰 토글, 소비액과 한도를 나란히 대조하는 예산 카드 등은 자체 에이전트 관리 UI 설계에 바로 참고할 만합니다.

### http 웹훅 어댑터를 활용한 사내 기존 자동화 봇의 조직 편입, 아이디어

하트비트 발생 시 지정 URL로 요청을 보내는 `http` 어댑터 특성을 활용해 이관 화면 시각 비교 스크립트 등 기존 사내 웹훅 봇을 일반 직원 에이전트와 동일한 작업판에서 배정 및 관리하는 구상입니다(페이로드 세부 스키마는 별도 확인 필요).

## 검토 결론

Paperclip은 새로운 에이전트를 만드는 프레임워크가 아니라 기존 코딩 에이전트 여럿을 조직도와 목표, 예산 체계 안에서 통제하는 관제 플랫폼입니다. 외부 DB 없이 11초 만에 로컬 서버가 기동되고 에이전트 실행 없이도 전체 관리 흐름을 안전하게 검증할 수 있었으나, 2.5GB에 달하는 설치 용량과 생성 및 배정 시점의 즉시 실행 트리거는 사전 숙지가 필요합니다. 처음 시험할 때는 텔레메트리와 스케줄러 차단 환경변수를 먼저 선언하고 종량제 API 키 기반 단일 에이전트로 예산 상한 동작부터 소규모로 검증하기를 권합니다.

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
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, 공식 릴리스 SHA-256 검증을 거친 작업 폴더 격리 Node 24.22.1 및 npm 11.19.1, 서버 `/api/health` 커밋 c0f1328 기준 paperclipai 2026.1117.0, 내장 PostgreSQL `@embedded-postgres/darwin-arm64` 18.1.0-beta.16, 캡처용 uv 및 헤드리스 Chromium 기반 playwright 1.63.0 |
| 설치 및 초기 기동 시간 | 전체 준비 약 5분 소요: 저장소 클론 10초, Node 바이너리 수신 및 검증, npm 패키지 설치 48초, 사전 설정 작성, 로컬 서버 및 DB 초기화 11초 |
| 라이선스 및 스타 | MIT, 스타 118,599개, 포크 19,755개 (2026-12-01 GitHub API 기준) |
| 클론 및 작업 위치 | 클론 `~/Desktop/Dev/OSS/repos/paperclip` (348MB, `--depth 1`, HEAD 6678554, 2026-12-01). 작업 폴더 `~/Desktop/Dev/OSS/work/paperclip`은 초기 4.6GB(cli/node\_modules 2.5GB, 격리 HOME 내 npm 캐시 1.8GB, 로컬 node 199MB, 인스턴스 DB 등 91MB)였으며 임시 npm 캐시 정리 후 2.8GB 유지 |
| 사용 포트 | 5730번 웹 서버, 5731번 내장 PostgreSQL, 5739번 미개방 http 어댑터 타깃 포트. 검증 종료 후 전체 포트 리스너 해제 확인 |
| 폴더 밖에 남은 것 | 없음. 공용 캐시인 `~/.cache/uv`와 `~/Library/Caches/ms-playwright`만 사용했으며 초기 래퍼 외부 `npm view` 1회 조회로 인한 `~/.npm` 메타데이터 캐시 외 호스트 변경 없음 |
| 이미지 출처 | `00-official-four-pillars.png`는 공식 README MIT 라이선스인 [doc/assets/four-pillars-light.png](https://github.com/paperclipai/paperclip/blob/6678554a5acc0ff9a0c4b412acbab1c5586afec5/doc/assets/four-pillars-light.png)이며 `20-official-run-transcript.png`는 공식 문서 MIT 라이선스 테스트 픽스처인 [doc/assets/execution-recovery/fixture-completed.png](https://github.com/paperclipai/paperclip/blob/6678554a5acc0ff9a0c4b412acbab1c5586afec5/doc/assets/execution-recovery/fixture-completed.png)입니다. 나머지 화면은 모두 로컬 인스턴스 127.0.0.1:5730에서 직접 캡처했습니다. |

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
