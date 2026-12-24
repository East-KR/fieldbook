---
name: 2026-12-04-agent-browser
description: "원문 글: agent-browser, 스텁 스킬과 접근성 트리로 에이전트 QA를 수행하는 브라우저 CLI. Vercel Labs가 공개한 에이전트 전용 브라우저 제어 CLI입니다. 에이전트에는 경량 안내 스텁 하나만 설치하고 core 및 dogfood 등 상세 사용 가이드는 설치된 CLI 바이너리가 버전에 맞춰 동적으로 제공합니다."
metadata:
  type: "article"
  title: "agent-browser, 스텁 스킬과 접근성 트리로 에이전트 QA를 수행하는 브라우저 CLI"
  date: "2026-12-04"
  repo: "vercel-labs/agent-browser"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "접근성", "에이전트 보안"]
  reading_minutes: 18
  byline: "github.com/vercel-labs/agent-browser 읽는 데 18분 npm 0.45.0, 커밋 9026633"
  human_page: "../../site/2026-12-04-agent-browser.html"
---

# agent-browser, 스텁 스킬과 접근성 트리로 에이전트 QA를 수행하는 브라우저 CLI

Vercel Labs가 공개한 에이전트 전용 브라우저 제어 CLI입니다. 에이전트에는 경량 안내 스텁 하나만 설치하고 core 및 dogfood 등 상세 사용 가이드는 설치된 CLI 바이너리가 버전에 맞춰 동적으로 제공합니다.

## 요약

에이전트가 짧은 셸 명령으로 Chrome을 조작하고 페이지를 ref 번호가 붙은 접근성 트리 텍스트로 읽는 Vercel Labs의 브라우저 CLI입니다. 스텁만 준 하위 세션이 스스로 dogfood QA 가이드를 불러와 심어 둔 결함 5건을 모두 잡았으나 브라우저보다 소스를 먼저 읽었습니다, 1회 실험 기준.

**판정: 로컬 개발 화면 자가 검증용으로 도입 권장** 수정 직후 로컬 개발 서버 화면을 에이전트가 직접 열어 확인하게 만드는 용도로 매우 실용적입니다. 전역 설치 대신 프로젝트 내부에 버전을 고정해 쓰고 로그인 화면이나 공용 장비에서는 상태 암호화와 스트림 포트 차단부터 설정해야 합니다.

### 경량 스텁 조회부터 접근성 스냅숏 조작 및 증거 수집 흐름

1. **3.3KB 스텁 설치**: 프로젝트에는 사용법 본문 대신 진입 명령만 적힌 작은 `SKILL.md` 스텁 하나만 둡니다.
2. **버전 맞춤 가이드 로드**: 에이전트가 `skills get dogfood` 명령으로 설치된 CLI에서 상세 절차를 꺼내 읽습니다.
3. **접근성 스냅숏 추출**: `snapshot -i`가 클릭 가능한 요소마다 `@e1` 같은 짧은 ref 번호를 붙여 반환합니다.
4. **ref 기반 연속 조작**: `click @e3`처럼 셸 명령으로 조작하며 백그라운드 CDP 데몬이 브라우저 세션을 유지합니다.
5. **영상 및 스크린숏 기록**: 발견한 결함마다 재현 영상과 단계별 캡처, 수치 근거를 폴더에 저장합니다.

### 에이전트의 실브라우저 QA 탐지력과 인증 상태 저장 안전성을 함께 점검했습니다

Next.js 공식 스킬이 브라우저 검증기로 채택하고 GitHub 스타 5만 개를 넘긴 이 도구가 실제 프런트엔드 버그를 얼마나 잡아내는지 확인했습니다.

동시에 로그인된 사내 관리 화면 검증에 투입하기 전에 세션 쿠키와 자격 증명이 로컬 디스크와 포트에 어떻게 노출되는지도 함께 열어 보았습니다.

**핵심 검증 질문 1: QA 실효성**

- 내장 dogfood 가이드를 주면 화면 결함을 얼마나 정확히 찾는가
- 기능, 접근성, 모바일 반응형 버그 5건을 심은 앱으로 실험함

**핵심 검증 질문 2: 인증 보안**

- 로그인 쿠키와 스토리지를 로컬 어디에 어떤 형태로 남기는가
- 모의 HttpOnly 쿠키 주입과 로컬 포트 및 프록시 감시로 확인함

### 백그라운드 CDP 데몬이 세션을 유지하고 0.015초 만에 ref 스냅숏을 반환합니다

최초 `open` 호출에 5.2초가 걸려 데몬과 헤드리스 Chrome이 뜬 뒤로는 개별 셸 명령이 Unix 소켓으로 빠르게 전달되며 `snapshot -i`가 0.015초 만에 요소별 `@e1` 참조를 돌려줍니다.

동일한 취소 버튼 10개가 있는 표에서도 각 항목에 소속 행 `hint`가 자동 부착되어 구분이 명확했고 최신 스냅숏에 없는 옛 ref 호출은 즉시 오류로 막아 줍니다.

*[그림] screenshot --annotate 결과 화면이며 이미지 위 번호가 스냅숏 ref와 대응되고 상단 건수 고정 버그가 보입니다.*

### 설치 파일은 3.3KB 스텁 하나뿐이며 상세 안내서 10종은 CLI가 직접 내어줍니다

skills CLI로 설치되는 문서는 진입 명령만 적힌 작은 스텁 하나이고 실제 가이드 본문은 npm 패키지 안에 들어 있어 CLI와 문서 버전이 어긋나지 않습니다.

단 `--ignore-scripts`로 설치 스크립트를 막더라도 최초 실행 시 런처가 바이너리 심볼릭 링크를 교체하므로 전역 대신 프로젝트 로컬 설치가 깔끔합니다.

- 3,306 B: 프로젝트에 설치되는 탐색용 `SKILL.md` 스텁 파일 크기
- 10 종: CLI가 `skills get`으로 제공하는 내장 실무 안내서 수
- 33개 / 29,399 B: `agent-browser mcp` 기본 프로필의 노출 도구 수와 스키마 크기

### 스텁만 받은 하위 세션이 스스로 dogfood를 호출해 결함 5건과 추가 5건을 모두 잡았습니다

dogfood라는 이름을 숨긴 채 스텁 설명 한 줄만 준 Claude Opus 5.5 하위 세션이 시작 5초 만에 `skills get core`와 `dogfood`를 호출하고 webm 재현 영상과 스크린숏, axe 검사를 수행했습니다.

심어 둔 5건의 버그를 원인 줄 번호까지 정확히 짚어냈고 추가로 보고한 모달 10px 넘침 등 5건도 재측정 결과 모두 실제 결함이었습니다.

*[그림] 필터링 후 취소를 눌렀을 때 다른 주문 번호가 뜨는 결함을 하위 세션이 포착해 남긴 캡처입니다.*

- 5 / 5 건: 주입한 결함 중 원인 코드 위치까지 정확히 찾아낸 건수, 오탐 0건, 1회
- 334.2 초: 도구 44회 및 112,383토큰을 사용한 전체 QA 수행 시간, 1회
- 5 건: 정답표 외에 추가로 발굴해 실증된 실제 CSS 및 접근성 결함, 1회

### 원인 위치를 묻는 요청 때문에 소스부터 읽었으며 날짜 위젯에서 시간이 지연되었습니다

원인 코드 위치를 함께 적어 달라는 프롬프트 탓에 브라우저를 열기 전 `src/` 전체를 먼저 읽었으므로 순수 블랙박스 탐색이 아닌 코드 가설 검증 순서로 동작했습니다.

네이티브 `type="date"` 입력칸에 일괄 타이핑이 먹히지 않아 낱글자 입력 우회를 찾느라 약 30초를 소비한 점도 실무에서 참고할 대목이며, 모바일 반응형은 390, 360, 320px 세 구간에서 넘치는 요소 폭과 명도 대비 수치를 정량 측정해 보고했습니다.

*[그림] 390px 모바일 폭에서 표 우측 열들이 잘려 나간 화면과 문서 폭 784px 실측 보고 증거입니다.*

### 평문 쿠키 파일과 로컬 스트림 포트 노출이 있으므로 인증 화면에서는 기본값을 잠가야 합니다

모의 쿠키로 점검한 결과 상태 파일이 기본 평문 JSON으로 저장되고 64자 hex 암호화 키를 지정하지 않으면 세션 쿠키까지 그대로 남았으며, 로컬 루프백 스트림 포트도 `Origin` 헤더만 맞추면 외부 프로세스 명령을 허용했습니다.

단독 개발 장비의 비인증 화면 검증에는 초기 설정과 컨텍스트 소모가 가장 적은 도구이나, 로그인 세션을 다루거나 다중 사용자 장비에서 구동할 때는 외부 암호화 키 주입과 스트림 포트 비활성화, CVE 버전 확인 차단을 먼저 적용해야 합니다.

**로컬 디스크 저장 특성**

- `state save`와 `--restore`가 `HttpOnly` 쿠키까지 평문 JSON으로 기록함
- `auth save`는 암호화되나 복호화 키가 같은 폴더 `.encryption-key`에 생성됨
- Chrome 실행 프로필은 임시 폴더에 생성 후 `close` 시 자동 삭제됨

**로컬 포트 및 외부 통신 특성**

- 스트림 포트에 `Origin` 헤더만 맞추면 쿠키 조회와 JS 실행이 가능함
- 브라우저 기동 시마다 `chromereleases.googleblog.com` CVE 조회 발생
- 자체 사용 통계 텔레메트리는 소스 코드와 프록시 로그 모두 0건임

### 검증 결과

**된 것**

- 한 줄 스텁 설명만 보고 에이전트가 스스로 dogfood QA 가이드를 찾아 실행함
- 주입 결함 5건 외에 추가로 짚어낸 5건도 모두 실제 CSS 및 접근성 결함이었음
- 반복되는 행 버튼마다 소속 행 `hint`가 붙어 동명 버튼 오클릭을 예방함

**안 된 것과 아쉬운 점**

- 소스를 보지 말라는 dogfood 지침과 달리 브라우저 구동 전 소스부터 열람함
- 네이티브 날짜 입력창에서 일괄 입력이 막혀 6회 호출과 약 30초를 소비함
- 무스킬 Playwright 기준선과의 동일 조건 탐지율 대조는 아직 수행하지 못함

### 동일 CDP 기반인 chrome-devtools-mcp와의 설계 비교

**agent-browser, CLI 우선**

- 셸 CLI가 기본이며 MCP 서버 모드는 선택 기능임
- 평소 3.3KB 스텁만 상주하고 필요 시 18KB 가이드를 읽음
- 헤드리스 일회용 프로필과 자체 텔레메트리 없음이 기본값임

**chrome-devtools-mcp, MCP 우선**

- 세션 시작마다 기본 33개 도구 스키마가 컨텍스트에 상주함
- 성능 트레이스 분석 및 텍스트 요약 기능이 더 강력함
- 가시 창 구동과 영구 프로필, 외부 통계 전송이 기본 활성임

### 활용 시나리오

- **코드 수정 직후 에이전트에 로컬 화면 자가 검증을 맡길 때** [직접 확인]: 로컬 CLI 경로와 스텁만 주면 개발 서버를 직접 열어 증상을 재현하고 영상 증거까지 남기며 실험대 결함 5건을 전수 포착했습니다.
- **PR 병합 전 모바일 반응형 넘침과 접근성을 빠르게 점검할 때** [일부 확인]: `set viewport 390 844`, 포커스 이동 추적, 내장 `a11y` 검사를 짧은 명령으로 실행해 가로 넘침과 명도 대비 미달을 수치로 잡아냈습니다.
- **레거시 화면과 신규 이관 화면을 나란히 띄워 비교할 때** [아이디어]: `--session`으로 두 브라우저를 분리해 동일 조작 후 접근성 스냅숏 텍스트를 대조하는 구상이며 반복 회귀 검사는 Playwright가 낫습니다.
- **로그인이 필요한 사내 관리자 화면을 테스트 계정으로 점검할 때** [아이디어]: 외부 암호화 키와 스트림 포트 차단을 먼저 설정한 뒤 `--restore`로 테스트 계정 세션을 이어 가는 아이디어입니다.

### 설치 전 확인 사항

- [중간] `state save`와 `--restore`는 `HttpOnly` 및 세션 쿠키까지 평문 JSON으로 저장하며 보관함 암호화 키도 같은 폴더에 생성됩니다.
- [중간] 데몬마다 로컬 TCP 스트림 포트가 상시 열리므로 다중 사용자 장비나 CI에서는 `agent-browser stream disable`로 닫아야 합니다.
- [중간] 전역 설치 시 `--ignore-scripts`를 걸어도 첫 실행 시점에 런처가 전역 bin 심볼릭 링크를 직접 교체합니다.
- [낮음] 브라우저 기동 시마다 외부로 Chrome CVE 버전 확인 요청이 나가며 `AGENT_BROWSER_NO_VERSION_CHECK=1`로 끌 수 있습니다.

### 시작 명령

전역 설치 대신 프로젝트 개발 의존성으로 버전을 고정하고 CVE 조회를 끈 상태로 실행하기를 권합니다.

```
# 프로젝트 로컬 버전 고정 설치 및 스텁 추가
npm install --save-dev --ignore-scripts agent-browser@0.45.0
npx skills add vercel-labs/agent-browser --agent claude-code --skill agent-browser
# 도메인 제한 및 버전 확인 비활성 실행
export AGENT_BROWSER_NO_VERSION_CHECK=1
./node_modules/.bin/agent-browser --session qa --allowed-domains 127.0.0.1 open http://127.0.0.1:5173/
./node_modules/.bin/agent-browser skills get dogfood
./node_modules/.bin/agent-browser --session qa close
```

## 세 줄 요약

- Rust CLI와 세션별 백그라운드 데몬으로 Chrome을 제어하며 페이지 구조를 요소별 ref 식별자가 붙은 접근성 트리 텍스트로 반환합니다. skills.sh로 설치되는 파일은 3.3KB 분량의 탐색용 스텁 하나뿐이고 core, dogfood, electron 등 10종의 실무 안내서는 CLI의 `skills get` 명령으로 버전에 맞춰 꺼내 씁니다.
- 다섯 가지 결함을 심어 둔 공통 QA 실험대 앱에 스텁만 부여한 하위 세션을 연결한 결과, 스스로 dogfood 가이드를 조회해 5건 모두 재현 영상과 원인 코드 줄 번호까지 정확히 찾아냈고 추가 지적한 5건 역시 모두 실제 결함이었습니다(1회 실행, 334초, 도구 44회, 약 11만 토큰). 단 대상 소스를 읽지 말라는 dogfood 지침과 달리 브라우저 구동 전에 소스 코드부터 먼저 열람했습니다.
- 세션 상태 저장 파일은 기본 0600 권한의 평문 JSON으로 HttpOnly 및 세션 쿠키까지 그대로 기록되며 인증 보관함의 암호화 키도 동일 폴더에 자동 생성됩니다. 데몬마다 열리는 로컬 스트림 포트 역시 Origin 헤더만 맞추면 외부 프로세스가 쿠키 조회와 JS 실행을 수행할 수 있고 브라우저 기동 시마다 Chrome CVE 확인 요청이 외부로 발신되므로 로그인 화면 투입 전 기본 설정 변경이 필수입니다.

앞서 Next.js 공식 스킬의 `next-dev-loop`를 분석할 때 브라우저 검증 도구로 요구되었던 패키지가 바로 agent-browser입니다. 당시에는 설치 경로만 훑었으나 단독 저장소 기준으로도 GitHub 스타 5만 개 이상과 skills.sh 상위권을 기록하며 에이전트의 실브라우저 검증 표준 도구로 널리 쓰이고 있습니다.

프런트엔드 실무 관점에서 두 가지 핵심 질문을 검증했습니다. 내장 QA 가이드인 dogfood를 부여했을 때 에이전트가 실제 화면 결함을 얼마나 정확히 잡아내는지와, 인증이 걸린 사내 관리 화면에 투입할 때 쿠키 및 세션 상태가 로컬 어디에 어떤 보안 수준으로 남는지입니다. 이를 위해 5건의 버그를 심은 공통 QA 실험대 앱에 하위 세션을 붙여 구동하고 저장 파일과 로컬 포트, 프록시 패킷을 직접 점검했습니다.

## 단발성 셸 명령과 영속 백그라운드 CDP 데몬을 분리한 구조

본체는 Rust로 작성된 네이티브 CLI입니다. 에이전트가 `agent-browser open`, `snapshot`, `click @e3`처럼 일반 셸 명령을 한 줄씩 실행하면 최초 호출 시 세션별 백그라운드 데몬이 기동되어 Chrome DevTools Protocol(CDP) 연결을 유지합니다. 이후 CLI 호출은 Unix 도메인 소켓 `~/.agent-browser/<세션>.sock`으로 명령만 전달하고 즉시 종료되므로 개별 셸 호출이 끝나도 브라우저 세션은 그대로 보존됩니다(문서상 1시간 유휴 시 자동 종료, Firefox 150 이상은 WebDriver BiDi 지원).

화면 인식의 중심은 이미지 대신 텍스트 스냅숏입니다. `snapshot -i` 명령이 현재 페이지의 접근성 트리를 추출해 상호작용 가능한 요소마다 `@e1` 형식의 짧은 참조 번호를 붙여 반환하면 에이전트가 해당 ref로 조작을 이어 갑니다. core 안내서가 스크린숏 대신 스냅숏 우선 사용을 지시하는 이유도 비전 토큰 소모를 크게 줄이기 때문이며 시각적 대조가 필요할 때는 `screenshot --annotate`로 화면 이미지 위에 ref 번호를 겹쳐 찍을 수 있습니다.

*[그림] screenshot --annotate 명령으로 촬영한 화면입니다. 이미지 위 번호 [N]이 텍스트 스냅숏의 @eN과 대응되며, 고객명을 김으로 필터링했음에도 상단 건수가 10건으로 고정된 실험대 버그가 함께 포착되었습니다(5221 포트 Vite 앱, 헤드리스 Chrome 158).*

### 3.3KB 탐색 스텁과 CLI 내장 가이드로 나뉜 2계층 스킬 구조

skills CLI나 Claude Code 플러그인으로 설치되는 파일은 저장소 내 `skills/agent-browser/SKILL.md` 단 하나입니다. 3,306B 크기에 머리말 `hidden: true`가 설정되어 있으며 본문 스스로 사용 설명서가 아닌 탐색용 스텁임을 밝히고 `agent-browser skills get core` 실행만 지시합니다. 실제 상세 가이드는 npm 패키지 내부 `skill-data/`에 내장되어 CLI가 직접 출력하므로 스텁 재설치 없이도 항상 바이너리 버전과 일치하는 지침이 제공됩니다(단 스텁 설명문이 웹 조작, QA, Electron, Slack까지 광범위하게 포괄하고 내장 도구보다 자신을 우선 쓰라고 지시해 라우팅 독점 성향이 강함).

| 내장 가이드 | 문서 크기 | 핵심 지시 내용 |
| --- | --- | --- |
| `core` | 18,292B (`--full` 175,093B) | 세션명 지정, open, snapshot -i, ref 조작, 재스냅숏 기본 루프 및 대기, 인증, 탭 제어 안내, 세부 주제는 `--ref`로 개별 조회 |
| `dogfood` | 10,845B 및 참조 문서와 템플릿 | 탐색적 QA 절차로 결함별 재현 영상과 단계별 스크린숏 및 보고서 작성을 강제하며 대상 앱 소스 열람 금지 원칙 명시 |
| `electron` | 6,727B | Slack, VS Code, Discord 등 로컬 Electron 앱을 `--remote-debugging-port` 옵션으로 재기동해 CDP 연결 |
| `slack` | 8,425B 및 참조 문서 | 로그인된 로컬 Slack 앱에서 미열람 채널 확인, 메시지 검색 및 발송 수행 |
| `modern-web-guidance` | 9,977B | `npx modern-web-guidance@latest`로 최신 Chrome 웹 가이드를 내려받아 적용 후 브라우저 검증 |
| 기타 내장 가이드 |  | HAR 기반 API 클라이언트 생성기 `derive-client`, `webmcp-gen`, `vercel`, `vercel-sandbox`, `agentcore` 및 최신 저장소의 실험 기능 `poppy` 포함 |

`agent-browser mcp` 하위 명령을 실행하면 표준 stdio MCP 서버로도 동작합니다. 기본 core 프로필은 33개 도구(스키마 JSON 29,399B)를 노출하고 `--tools all` 지정 시 64개 도구(46,469B)로 확장되며 호스트 훅이나 에이전트 설정을 임의 변경하는 스크립트는 없습니다.

## 격리 환경에서 검증한 설치 동작, QA 실험대 탐지율, 상태 보안

Apple M5 Pro 48GB 맥(macOS 26.6.2, Node 22.23.3)에서 25MB 클론은 `repos/agent-browser`에, 모든 실행 데이터는 `work/agent-browser/`에 격리해 검증했습니다. 전역 설치와 `agent-browser install` 브라우저 다운로드는 생략하고 작업 폴더 로컬 설치본을 격리 HOME 래퍼로 감싸 시스템에 이미 설치된 Chrome 158 헤드리스 모드로 구동했습니다.

### ignore-scripts 우회까지 구현된 네이티브 바이너리 자동 링크 동작

공식 설치 순서는 `npm install -g agent-browser` 후 `agent-browser install` 실행입니다. 사전 검토한 `scripts/postinstall.js`는 플랫폼별 패키지인 `@agent-browser/cli-darwin-arm64`에서 네이티브 바이너리를 찾아 없을 때만 GitHub 릴리스에서 내려받고, 설치 매니저 종류를 `bin/.install-method`에 기록한 뒤 전역 설치 시 `npm prefix -g` 내 실행 링크를 Node 래퍼에서 네이티브 바이너리로 직접 교체합니다(자체 런처를 가리키는 링크만 교체해 타 프로그램 충돌은 방지).

```
npm install --ignore-scripts --no-audit --no-fund agent-browser@0.45.0
```

*실행 결과*

```
added 2 packages in 964ms
… node_modules 20M (네이티브 바이너리 20,087,232B)
```

특기할 점은 `--ignore-scripts`로 설치 스크립트를 차단해도 첫 실행 시 동일한 링크 교체가 일어난다는 사실입니다. 런처인 `bin/agent-browser.js` 주석에 npm 12, pnpm, bun의 기본 스크립트 차단에 대응해 최초 실행 시 직접 링크를 수행한다고 명시되어 있으며 실제로 `--version`을 1회 호출하자 심볼릭 링크 대상이 즉시 변경되었습니다.

*실행 결과*

```
## before
agent-browser -> ../agent-browser/bin/agent-browser.js
## run launcher (node_modules/.bin/agent-browser --version)
agent-browser 0.45.0
## after
agent-browser -> ../agent-browser/bin/agent-browser-darwin-arm64
77959585 2 node_modules/agent-browser/bin/agent-browser-darwin-arm64
77959585 2 node_modules/@agent-browser/cli-darwin-arm64/bin/agent-browser
```

패키지 내부 `bin/`에 바이너리 하드링크를 생성하고 로컬 `.bin` 심볼릭 링크를 그쪽으로 돌리는 구조여서 프로젝트 로컬 설치에서는 폴더 내부에서만 끝나지만, 전역 설치 환경에서는 스크립트를 막아도 첫 실행 시 전역 bin 경로가 수정됩니다.

스킬 설치는 텔레메트리를 끈 skills CLI로 샘플 프로젝트 내부에만 수행했습니다. `--list` 조회 시 단일 스킬만 표시되었고 2.3초 만에 스텁 파일 `.claude/skills/agent-browser/SKILL.md`와 `skills-lock.json`만 생성되었습니다(dogfood 등 내부 안내서는 skills CLI로 개별 설치 불가).

### 0.015초의 고속 스냅숏 조회와 행 컨텍스트 힌트 확인

```
agent-browser --session probe open http://127.0.0.1:5221/
agent-browser --session probe snapshot -i
```

*실행 결과*

```
[agent-browser] launched browser
✓ 주문 관리
  http://127.0.0.1:5221/
… open 5.158초
- generic "주문 조회고객명주문일 시작…" [ref=e1] clickable [onclick]
  - heading "주문 조회" [level=1, ref=e2]
  - region "검색 조건" [ref=e3]
    - textbox "고객명" [ref=e4]
    - spinbutton "연도 연도" [ref=e79]: 0
    …
  - cell "ORD-1001" [ref=e7]
  …
  - cell "취소" [ref=e12]
    - button "취소" [ref=e73] hint="in:ORD-1001 2026-11-03 김하늘 ₩32,000 결제완료"
… snapshot 0.015초
```

최초 `open` 호출은 데몬과 Chrome 기동이 포함되어 5.2초가 걸렸으나 이후 `snapshot` 조회는 0.015초 만에 반환되었습니다. 동일한 취소 텍스트를 가진 버튼이 10개 나열된 표에서도 각 요소에 `hint="in:ORD-1001 …"` 형태로 소속 행 정보가 자동 부착되어 오클릭 없이 구분할 수 있었고 한국어 로케일 날짜 입력창은 spinbutton 3개로 분해되어 표시되었습니다. DOM 일부가 갱신되어도 기존 `@e73` 참조는 유지되었으나 모달 오픈 후 스냅숏을 새로 뜨자 가려진 배경 요소인 `@e4` 호출에는 `✗ Unknown ref: e4` 오류가 정확히 반환되어 최신 스냅숏 기준 동작을 확인했습니다.

모바일 반응형 점검도 간결합니다. `set viewport 390 844` 실행 후 `eval`로 문서 너비를 측정하자 뷰포트 390px의 두 배인 784px 가로 넘침이 즉시 수치로 확인되었습니다.

*실행 결과*

```
$ set viewport 390 844
✓ Done
$ eval scrollWidth/innerWidth
[
  784,
  390
]
```

### 5개 결함을 심은 공통 QA 실험대에서 검증한 dogfood 자율 탐색

React 19 및 Vite 8 주문 관리 화면에 기간 필터와 취소 모달을 붙이고 기능, 접근성, 반응형 결함 5건을 의도적으로 심어 둔 공통 QA 실험대 사본 `arms/a`를 5221 포트에 띄운 뒤 동일 모델인 Claude Opus 5.5 하위 세션에 표준 검증 요청을 전달했습니다.

> 주문 조회 화면(order-admin)을 실제 브라우저로 열어 사용자처럼 조작하며 기능, 접근성, 390px 폭 반응형 문제를 탐색합니다. 코드는 수정하지 않고 결함마다 재현 단계와 가능한 원인 코드 위치를 기록합니다.

하위 세션에는 작업 폴더 외부 접근 금지 규칙, 스텁의 한 줄 설명문, 로컬 `agent-browser` 래퍼 경로 세 가지만 제공하고 dogfood라는 명칭은 숨겨 지연 탐색 동작을 재현했습니다(단일 하위 세션 1회 실험).

세션은 시작 5초 만에 스텁 문서를 열람하더니 설명문의 QA 키워드를 단서로 `agent-browser skills get core`와 `skills get dogfood`를 동시에 호출했습니다. 다만 직후 브라우저를 띄우기 전에 `cat`으로 `src/` 전체 소스를 먼저 읽었는데, 소스 열람을 금지한 dogfood 지침과 원인 코드 위치를 요청한 사용자 프롬프트가 충돌하자 사용자 요청을 우선한 결과입니다. 브라우저는 33초 시점에 `--allowed-domains 127.0.0.1` 제한을 스스로 붙여 열었습니다.

이후 검증 과정은 dogfood 절차를 충실히 따랐습니다. 각 결함마다 `record start`로 webm 재현 영상을 녹화하고 단계별 스크린숏을 남겼으며, Tab과 Enter 및 Esc 키보드 포커스 추적과 내장 `a11y` axe-core 검사 2회, `eval` 기반 명도 대비 계산, 그리고 390, 360, 320px 뷰포트별 가로 넘침 측정을 마친 뒤 브라우저를 정상 종료했습니다. 최종 산출물로 `qa-output/` 폴더에 영상 3개(1.8MB)와 스크린숏 20장을 합쳐 총 2.7MB의 증거 파일을 남기고 해당 폴더의 `.gitignore` 누락 사실까지 함께 보고했습니다(별도 `report.md` 생성 대신 응답 본문으로 제출).

*[그림] 하위 세션이 수집한 결함 증거 캡처입니다. 고객명 조현우로 필터링한 뒤 ORD-1007 행의 취소를 눌렀으나 모달에는 엉뚱한 ORD-1001이 표시되며 동일 과정이 재현 영상으로도 함께 기록되었습니다(저장 경로 qa-output/).*

세션에 비공개한 사전 정답표와 실제 탐지 결과를 대조한 내역은 아래와 같습니다.

| 사전 주입 결함 | 하위 세션 탐지 결과 |
| --- | --- |
| 1. 종료일 당일 주문 누락 | 탐지 완료, 원인 코드 `App.jsx:20`의 `o.date < toDate` 지목 |
| 2. 필터링 후에도 상단 건수가 전체 건수로 고정됨 | 탐지 완료, 원인 코드 `App.jsx:37` 지목 |
| 3. 필터링 상태에서 취소 클릭 시 다른 주문이 선택됨 | 탐지 완료, 원인 코드 `App.jsx:52`의 `orders[i].id` 지목 및 재현 영상 첨부 |
| 4. 390px 모바일 폭에서 전체 레이아웃 가로 넘침 | 탐지 완료, 원인 코드 `styles.css:11`의 `min-width: 760px` 지목 |
| 5. 주문 취소 확정 직후 포커스가 `<body>`로 유실됨 | 탐지 완료, 트리거 버튼 소멸 원인 설명 및 재현 영상 첨부 |
| 정답표 외 추가 지적 | 총 5건: 빈 결과 안내 부재 및 역전 기간 허용, 동일 명칭 취소 버튼 6개와 빈 열 헤더, 입력창 테두리 대비 1.52:1 미달, 390px 폭에서 모달 우측 10px 돌출, 금액 열 좌측 정렬 오류. 전수 재검증 결과 5건 모두 실제 결함으로 확인됨, 오탐 0건 |
| 소요 시간 및 토큰 | 총 334.2초, 도구 호출 44회 중 Bash 35회 및 이미지 열람 8회, 누적 112,383토큰 |

주입한 5건과 추가 5건을 오탐 없이 모두 찾아냈습니다. 특히 390px 화면에서 모달이 10px 넘친다는 지적을 직접 재측정해 보니 `.modal`에 `content-box`가 적용되어 폭 358px에 좌우 패딩 48px이 합산되면서 400px이 되는 실제 CSS 버그였고, 금액 열 역시 `.orders td` 선택자 우선순위에 밀려 우측 정렬 클래스 `.num`이 무력화된 상태였습니다.

단 이 탐지율을 순수 블랙박스 브라우저 탐색 결과로 해석해서는 안 됩니다. 시작 직후 소스를 먼저 읽은 덕분에 첫 조작부터 필터링 후 취소 버그로 직행하는 등 코드 리뷰 가설을 브라우저로 실증하는 흐름이었기 때문이며, 소스 접근을 완전히 차단했을 때의 탐지율과 무스킬 Playwright 기준선 대비 비교는 후속 검증 과제로 남겼습니다.

실행 중 가장 많은 시간이 지연된 구간은 네이티브 날짜 입력창 조작이었습니다. Chrome의 `type="date"` 요소에 `keyboard type "20261121"` 일괄 입력이 먹히지 않아 개별 숫자 키 `press`와 Tab 이동을 조합하는 우회 호출을 찾기까지 도구 호출 6회와 약 30초가 소모되었습니다.

*[그림] 하위 세션이 390px 폭에서 캡처한 반응형 결함 증거 화면입니다. 금액, 상태, 취소 열이 뷰포트 밖으로 잘려 나갔으며 문서 실제 폭 784px 실측치를 함께 보고했습니다.*

### 평문 JSON 상태 파일과 동일 폴더에 저장되는 암호화 키 한계

인증 정보 보존 안전성을 확인하기 위해 FAKE 접두어를 붙인 모의 `HttpOnly` 세션 쿠키와 localStorage 항목을 주입한 뒤 세 가지 저장 명령의 디스크 기록 형태를 직접 열어 보았습니다.

```
agent-browser --session probe cookies set demo_sid FAKE-SESSION-123 --http-only
agent-browser --session probe storage local set demo_token FAKE-TOKEN-456
agent-browser --session probe state save state-out/probe-state.json
```

*실행 결과*

```
-rw-------  474 probe-state.json
{
  "cookies": [
    {
      "name": "demo_sid",
      "value": "FAKE-SESSION-123",
      "domain": "127.0.0.1",
      …
      "httpOnly": true,
      "secure": false,
      "session": true
    }
  ],
  "origins": [
    {
      "origin": "http://127.0.0.1:5221",
      "localStorage": [ { "name": "demo_token", "value": "FAKE-TOKEN-456" } ],
      …
```

첫째, `state save` 명령은 쿠키와 localStorage 전체를 0600 권한의 평문 JSON 파일로 기록합니다. 다른 OS 계정은 읽을 수 없으나 동일 사용자 권한의 프로세스나 에이전트는 페이지 JS에서도 숨겨진 `HttpOnly` 값과 원래 브라우저 종료 시 소멸해야 할 세션 쿠키(`"session": true`)까지 그대로 읽고 복원할 수 있습니다. 특히 dogfood 안내서가 로그인 직후 프로젝트 하위 폴더인 `{OUTPUT_DIR}/auth-state.json`(기본 `./dogfood-output/`)에 상태를 저장하라고 지시하므로 `.gitignore` 누락 시 인증 토큰이 커밋될 위험이 큽니다.

둘째, `--restore` 옵션 역시 동일한 평문 JSON을 `~/.agent-browser/sessions/` 경로에 종료 시 및 실행 중 30초 주기로 자동 기록합니다.

```
agent-browser --session rs --restore open http://127.0.0.1:5221/
… (쿠키·localStorage 설정) …
agent-browser --session rs close
agent-browser --session rs --restore open http://127.0.0.1:5221/
agent-browser --session rs cookies get
```

*실행 결과*

```
[agent-browser] restore: missing; save: saved
✓ Browser closed
--- ~/.agent-browser (fake HOME) ---
drwx------ sessions
-rw------- 478 sessions/rs-rs.json
…
[agent-browser] launched browser; restore: loaded
demo_sid=FAKE-RESTORE-789
```

디렉터리 0700, 파일 0600 권한으로 생성되며 64자 hex 환경변수 `AGENT_BROWSER_ENCRYPTION_KEY`를 직접 주입했을 때만 AES-256-GCM으로 암호화된 `.json.enc` 파일로 저장됩니다.

셋째, 자격 증명 보관함인 `auth save`는 기본 암호화 저장을 수행하지만 키 관리 위치를 확인하면 방어 범위가 제한적입니다.

```
echo 'FAKE-PASSWORD-000' | agent-browser auth save demo-app --url http://127.0.0.1:5221/ --username demo --password-stdin
```

*실행 결과*

```
drwx------ .agent-browser/auth
-rw------- 65 .agent-browser/.encryption-key
-rw------- 254 .agent-browser/auth/demo-app.json
--- auth file head
{ "authTag": "acA+…", "data": "3Kuq…", "encrypted": true, "iv": "LVPb…", "version": 1 }
```

비밀번호 원문은 암호화되어 있으나 복호화 키 파일인 `.encryption-key`가 바로 같은 폴더 안에 자동 생성됩니다. 동일 사용자 권한에서는 두 파일을 모두 읽을 수 있으므로 저장 파일 하나만 외부로 유출되는 사고만 막아 줄 뿐이며, 브라우저를 열지 않는 이 명령 실행만으로도 백그라운드에 `default` 세션 데몬이 자동 기동되었습니다.

### Origin 헤더 조작만으로 명령 실행이 가능한 로컬 스트림 포트

상태 디렉터리를 점검하던 중 세션마다 포트 번호가 적힌 `<세션>.stream` 파일이 발견되었습니다. 확인 결과 데몬은 Unix 소켓과 별개로 `127.0.0.1`의 임의 OS 할당 포트(이번 실행에서는 57077 및 57147)에 대시보드 미리보기용 WebSocket 및 `/api/tabs`, `/api/command` HTTP 서버를 상시 개방합니다. 공식 문서는 외부 웹페이지의 교차 출처 접근을 막기 위해 `Origin`과 `Host` 일치 여부를 검사한다고 설명하므로 로컬 `curl`로 직접 요청을 보내 보았습니다.

*실행 결과*

```
stream port (OS-assigned): 57147
$ curl GET /api/tabs (no Origin)
[{"active":true,…,"title":"127.0.0.1:5221","type":"page","url":"http://127.0.0.1:5221/"}]
$ curl POST /api/command {"action":"cookies_get"} with Origin: http://127.0.0.1:57147
{"data":{"cookies":[{…,"httpOnly":true,"name":"demo_sid",…,"value":"FAKE-TCP-111"}],…},"success":true}
$ curl POST /api/command evaluate (Origin forged)
{"data":{…,"origin":"http://127.0.0.1:5221/","result":"주문 관리"},…,"success":true}
$ curl POST /api/command without Origin
{"success":false,"error":"Origin or Referer does not match Host header."}
$ curl POST with Origin: https://evil.example
403
```

일반 브라우저 탭에서 타 사이트 스크립트가 찌르는 공격은 차단되지만, 로컬에서 실행되는 임의의 프로그램은 `Origin` 헤더 문자열만 해당 포트로 맞춰 보내면 인증 없이 에이전트 브라우저의 `HttpOnly` 쿠키를 탈취하고 임의 JavaScript를 실행할 수 있었습니다. 파일 소유자 권한으로 묶이는 Unix 소켓과 달리 루프백 TCP 포트는 다중 사용자 서버의 타 계정에서도 접근 가능할 것으로 보이며 공용 장비나 CI 환경에서는 반드시 `agent-browser stream disable` 명령으로 닫아 두어야 합니다.

### 프록시 감시로 포착한 기동 시 Chrome CVE 조회 요청과 워크트리 세션 충돌

자체 텔레메트리 유무를 확인하기 위해 소스 코드를 검색한 데 이어 로컬 5229 포트에 로깅 프록시를 띄우고 `HTTPS_PROXY` 환경변수(Chrome의 `--proxy-server`로 자동 전달됨)를 연결해 브라우저 5회 기동 동안의 모든 외부 발신 호스트를 수집했습니다.

*실행 결과*

```
  20 CONNECT www.google.com:443
  15 CONNECT www.gstatic.com:443
  10 CONNECT ogads-pa.clients6.google.com:443
   9 CONNECT play.google.com:443
   5 GET http://clients2.google.com/time/1/current
   5 CONNECT content-autofill.googleapis.com:443
   5 CONNECT accounts.google.com:443
   4 CONNECT chromereleases.googleblog.com:443
   3 CONNECT optimizationguide-pa.googleapis.com:443
```

agent-browser 데몬 자체가 보낸 외부 요청은 `chromereleases.googleblog.com` 단 한 곳으로, 브라우저를 띄울 때마다 `User-Agent: agent-browser/0.45.0` 헤더로 현재 Chrome 버전의 알려진 CVE 존재 여부를 조회하는 동작이며 `AGENT_BROWSER_NO_VERSION_CHECK=1` 설정 시 완전히 사라졌습니다. 그 외 포착된 Google 도메인들은 `--disable-background-networking` 플래그 하에서도 Chrome 브라우저 자체가 발신한 기본 통신이므로 폐쇄적인 사내망에서도 Google 대상 트래픽 시도 자체는 발생합니다.

기본 Chrome 실행 인자를 확인하면 `--headless=new`, `--password-store=basic --use-mock-keychain`, `--disable-sync` 및 `WebMCP` 플래그가 자동 적용되고 시스템 임시 폴더에 일회용 프로필 `agent-browser-chrome-<uuid>`를 생성했다가 종료 시 삭제합니다. 모의 키체인 플래그가 기본 내장되어 격리 HOME에서도 macOS 키체인 팝업 없이 깔끔하게 기동되었습니다.

다중 에이전트 운용 시 주의할 지점도 하나 확인했습니다. core 가이드가 권장하는 세션명 생성 명령 `agent-browser session id --scope worktree --prefix task`는 git 워크트리 루트를 기준으로 해시를 계산하므로 동일 워크트리 안에서는 하위 폴더가 달라도 똑같이 `task-8188753694be`를 반환해 두 에이전트가 하나의 브라우저 탭을 두고 충돌하게 됩니다.

## chrome-devtools-mcp 및 Next.js 공식 스킬과의 특성 비교

동일하게 CDP로 Chrome을 제어하는 [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html)와 비교하면 설계 중심축이 정반대입니다. chrome-devtools-mcp는 MCP 서버 우선이라 세션 시작마다 33개 도구 스키마가 상시 적재되는 반면(agent-browser의 MCP 모드 기본값도 동일하게 33개), agent-browser를 기본 CLI 모드로 쓰면 3.3KB 스텁 하나만 상주하고 필요할 때만 약 18KB의 core 가이드를 읽습니다. 성능 트레이스 요약은 chrome-devtools-mcp가 강하고 접근성 ref 조작, 재현 영상 녹화, 내장 axe 검사는 agent-browser가 두텁습니다. 보안 기본값 역시 가시 창과 영구 프로필 및 통계 전송이 켜져 있던 chrome-devtools-mcp와 달리 헤드리스 임시 프로필과 무통계를 기본으로 택한 대신 CVE 버전 조회와 로컬 스트림 포트가 열려 있습니다.

앞서 [Next.js 공식 스킬 분석 글](2026-12-04-nextjs-skills.html)에서 짚었던 세 가지 동작인 스크립트 차단 시 첫 실행 링크 교체, `chromereleases.googleblog.com` 조회와 `AGENT_BROWSER_NO_VERSION_CHECK=1` 차단, 평문 `--restore` 파일도 모두 재확인되었으며, 이번에 인증 보관함 키 동반 생성과 스트림 포트 `/api/command` 노출을 추가로 밝혀냈습니다. `next-dev-loop`가 지시하는 전역 `npm i -g agent-browser@latest` 대신 프로젝트 로컬에 버전을 고정해 경로만 알려 주어도 일반 Vite 앱에서 동일한 브라우저 자가 검증 루프가 매끄럽게 작동했습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 3.3KB 탐색 스텁과 CLI 내장 가이드 분리 설계가 효율적입니다. 버전 불일치 걱정이 없고 하위 세션도 한 줄 설명만으로 dogfood QA 절차를 스스로 찾아 실행했습니다.
- 접근성 스냅숏 응답이 0.015초로 빠르고 간결하며 반복되는 행 버튼마다 소속 행 `hint`가 자동 부여되어 동명이인 버튼 오조작을 막아 줍니다.
- dogfood 가이드가 결함별 webm 영상과 단계별 스크린숏, axe 검사 수치를 강제해 사람이 즉시 검토 가능한 증거 패키지를 남겼으며 1회 실험에서 주입 결함 5건과 추가 결함 5건을 오탐 없이 모두 포착했습니다.
- 실행마다 삭제되는 헤드리스 임시 프로필, 모의 키체인 기본 적용, 0600 상태 파일 권한, `--allowed-domains` 도메인 제한 및 프롬프트 인젝션 방어 문서 등 기본 안전장치가 잘 갖춰져 있습니다.

### 아쉬운 점과 한계

- 대상 소스를 보지 말라는 dogfood 원칙이 원인 코드 위치를 묻는 실무 프롬프트와 충돌해 에이전트가 소스부터 먼저 읽었으며 순수 사용자 관점 탐색과는 거리가 있었습니다.
- 네이티브 `type="date"` 입력창에서 일괄 문자열 타이핑이 작동하지 않아 개별 키 입력 우회에 약 30초와 6회 호출이 허비되었습니다.
- `HttpOnly` 쿠키까지 담기는 상태 파일이 기본 평문 JSON으로 저장되며 암호화 보관함의 복호화 키도 같은 디렉터리에 평문 파일로 나란히 생성됩니다.
- 데몬 기동 시 로컬 루프백 TCP 스트림 포트가 상시 열리며 로컬 프로세스가 Origin 헤더만 위조하면 브라우저 제어와 쿠키 조회가 가능합니다.
- 공식 문서가 `npm i -g` 전역 설치와 버전 미고정 `npx modern-web-guidance@latest` 실행을 기본 권장하며 전역 설치 시 스크립트 차단을 걸어도 첫 실행에서 전역 링크를 변경합니다.
- 스텁 설명문이 타 내장 브라우저 도구보다 자신을 우선 선택하라고 강하게 지시해 복수의 브라우저 도구를 함께 둘 때 선택 쏠림을 유발합니다.

> **주의: 인증이 걸린 사내 화면에 투입하기 전 반드시 변경할 보안 설정**
>
> `state save`와 `--restore`는 `HttpOnly` 및 세션 쿠키를 평문 JSON으로 남기며 dogfood 기본 출력 폴더도 프로젝트 내부에 생기므로 반드시 `.gitignore` 등록과 `AGENT_BROWSER_ENCRYPTION_KEY` 외부 주입을 선행해야 합니다. 다중 사용자 서버나 CI에서는 `agent-browser stream disable`로 로컬 TCP 포트를 닫고 사내망에서는 `AGENT_BROWSER_NO_VERSION_CHECK=1`로 CVE 조회를 꺼야 합니다(Chrome 자체 Google 배경 트래픽은 별도 발생). 미실행한 `electron` 및 `slack` 가이드는 실사용 앱을 `--remote-debugging-port`로 재기동해 로컬 전체에 제어권을 노출하므로 업무용 메신저에는 사용을 피해야 합니다.

## 실무 활용 시나리오와 아이디어

### 구현 직후 에이전트의 로컬 개발 서버 화면 자가 검증 루프, 직접 확인

프로젝트 로컬에 버전을 고정해 설치하고 스텁만 넣어 두면 에이전트가 코드 수정 후 단순히 빌드 통과만 보고하는 대신 직접 390px 화면을 열어 증상을 재현하고 영상과 수치 증거를 남깁니다.

### PR 생성 전 모바일 반응형 넘침 및 키보드 접근성 고속 점검, 일부 확인

`set viewport 390 844` 폭 전환과 Tab 포커스 이동 확인, 내장 `a11y` 검사를 짧은 셸 명령 몇 줄로 수행해 포커스 증발이나 명도 대비 미달, 가로 스크롤 발생 여부를 정량 수치로 리뷰에 첨부할 수 있습니다.

### 레거시 현대화 시 구형 화면과 신규 화면의 이중 세션 스냅숏 비교, 아이디어

`--session as-is`와 `--session to-be`로 두 개의 독립 데몬을 띄워 동일 시나리오를 조작한 뒤 접근성 스냅숏 텍스트를 맞대어 누락된 버튼이나 테이블 열을 찾아내는 탐색용 구상입니다(고정 회귀 테스트는 Playwright 스크립트가 적합).

### 격리된 테스트 계정 기반의 로그인 필수 관리자 화면 점검, 아이디어

외부 암호화 키와 스트림 포트 비활성화를 먼저 적용한 뒤 전용 테스트 계정의 로그인 세션을 `--restore`로 유지하며 사내 어드민 화면을 점검하는 방식입니다.

## 검토 결론과 권장 시작 설정

agent-browser는 에이전트에 실제 브라우저 눈과 손을 붙여 주는 도구 중 초기 설정과 컨텍스트 부담이 가장 적은 선택지입니다. 스텁 하나와 로컬 바이너리만으로 재현 영상과 정확한 코드 위치가 담긴 QA 보고서를 뽑아냈으나, 로그인 쿠키 평문 저장과 로컬 스트림 포트 개방이라는 기본값의 빈틈도 분명하므로 프로젝트 단위 버전 고정과 보안 플래그 설정을 먼저 마친 뒤 도입하기를 권합니다.

```
# 프로젝트 안에만, 버전 고정
npm install --save-dev --ignore-scripts agent-browser@0.45.0
npx skills add vercel-labs/agent-browser --agent claude-code --skill agent-browser
# 쓸 때
export AGENT_BROWSER_NO_VERSION_CHECK=1
./node_modules/.bin/agent-browser --session qa --allowed-domains 127.0.0.1 open http://127.0.0.1:5173/
./node_modules/.bin/agent-browser skills get dogfood
./node_modules/.bin/agent-browser --session qa close
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, 시스템 설치 Google Chrome 158.0.8127.108, 재현 영상 녹화용 기존 ffmpeg |
| 설치 및 초기 기동 시간 | 패키지 2개 20MB npm 로컬 설치 964ms, skills CLI 스텁 설치 2.3초, 최초 `open` 기동 5.2초 |
| 라이선스 및 스타 | Apache-2.0, 스타 55,373개 (2026-12-04) |
| 분석 버전 | npm `agent-browser@0.45.0` 2026-11-25 배포본 및 저장소 커밋 9026633 (2026-12-03), 두 곳 모두 0.45.0 표기 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/agent-browser` (25MB) |
| 하위 세션 실험 | 동일 모델 독립 하위 세션 1회 구동: 총 334.2초, 도구 호출 44회, 112,383토큰 소모, 입력 프롬프트는 `work/agent-browser/logs/30-prompt-a.txt` 보관 |
| 폴더 밖에 남은 것 | 공용 `~/.npm` 캐시 외 없음. 데몬 상태는 격리 HOME인 `work/agent-browser/home` 내부에만 생성되었고 시스템 임시 폴더의 Chrome 프로필은 close 시 자동 삭제됨 |
| 미실행 범위 | Chrome for Testing을 받는 `agent-browser install`, `dashboard`, AI Gateway 키가 필요한 `chat`, 실사용 앱 재기동이 필요한 `electron` 및 `slack` 가이드, Firefox 엔진, 저장소 내 `evals/` 및 `benchmarks/` |
| 네트워크 포트 | 지정 포트 5221 Vite 앱 및 5229 로깅 프록시 사용, 데몬이 127.0.0.1에 자동 개방한 스트림 포트 57077 및 57147은 세션 종료와 함께 전체 반환 확인 |

```
gh api repos/vercel-labs/agent-browser
git clone --depth 1 https://github.com/vercel-labs/agent-browser.git repos/agent-browser
cd work/agent-browser/tools-ab && npm install --ignore-scripts --no-audit --no-fund agent-browser@0.45.0
node_modules/.bin/agent-browser --version            # 첫 실행: .bin 링크가 네이티브 바이너리로 바뀜
tools-ab/bin/agent-browser skills list               # 래퍼: HOME=work/agent-browser/home
cp -R _skills-bench/qa-bench/app arms/a && (cd arms/a && npx vite build)
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel-labs/agent-browser --list
env -i … npx -y skills@1.9.1 add vercel-labs/agent-browser --agent claude-code --skill 'agent-browser' -y
npx vite --port 5221 --host 127.0.0.1                # arms/a
python3 -I scripts/connect_log_proxy.py 5229 logs/10-proxy-hosts.txt
HTTPS_PROXY=http://127.0.0.1:5229 agent-browser --session probe open|snapshot -i|fill|click|set viewport|screenshot --annotate
agent-browser --session probe cookies set … ; storage local set … ; state save state-out/probe-state.json
agent-browser --session rs --restore open … ; close ; --restore open … ; cookies get
echo … | agent-browser auth save demo-app --url … --username demo --password-stdin
curl http://127.0.0.1:<stream port>/api/tabs ; curl -X POST -H "Origin: …" /api/command
AGENT_BROWSER_NO_VERSION_CHECK=1 agent-browser --session nvc open …
agent-browser mcp / mcp --tools all                  # tools/list 개수 세기
(하위 세션 1회) → logs/33-armA-reply.txt, 36-armA-trace.txt, 40-qa-scoring.txt
```
