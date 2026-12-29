---
name: 2026-12-29-umber-finch-check
description: "원문 글: Umber-Finch-check 해부, Claude Desktop 암호화 기기 진단 모듈 포렌식과 Electron AI 앱 통제. Claude Desktop에 탑재됐던 암호화 기기 진단 모듈(umber-finch.bin)의 실행 흔적을 오프라인으로 점검하는 포렌식 도구 Umber-Finch-check와 Electron AI 앱 통제 방안을 정리했습니다."
metadata:
  type: "article"
  title: "Umber-Finch-check 해부, Claude Desktop 암호화 기기 진단 모듈 포렌식과 Electron AI 앱 통제"
  date: "2026-12-29"
  repo: "LayoutXML/Umber-Finch-check"
  tags: ["AI", "에이전트 보안", "개인정보", "보안 감사", "데스크톱", "역공학"]
  reading_minutes: 26
  byline: "LayoutXML/Umber-Finch-check 읽는 데 26분 commit 6c4d2d0 · 2026-12-29 기준"
  human_page: "../../site/2026-12-29-umber-finch-check.html"
---

# Umber-Finch-check 해부, Claude Desktop 암호화 기기 진단 모듈 포렌식과 Electron AI 앱 통제

Claude Desktop에 탑재됐던 암호화 기기 진단 모듈(umber-finch.bin)의 실행 흔적을 오프라인으로 점검하는 포렌식 도구 Umber-Finch-check와 Electron AI 앱 통제 방안을 정리했습니다.

## 요약

Claude Desktop에 탑재됐던 암호화 기기 진단 모듈(umber-finch.bin)의 실행 흔적을 오프라인으로 점검하는 포렌식 도구 Umber-Finch-check와 Electron AI 앱 통제 방안을 정리했습니다.

**판정: Claude Desktop 개인 계정 사용자 오프라인 점검 권장 (사각지대 인지 필수)** 외부 의존성과 네트워크 호출이 0건인 253줄 읽기 전용 Python 스크립트로 `app.asar`·JSON 레코드 3종·`fcache`·`.log(.gz)`를 교차 분석하며 시크릿 노출 없이 4단계 판정을 내립니다. 다만 Windows MSIX `20.5529.0` 로그 누락(Issue #7), Windows `Claude-Data` 상위 폴더 오판(Issue #6), 로그 로테이션 한계와 `LICENSE` 파일 부재를 감안해 `20.3155.2+` 업데이트 및 5계층 통제와 병행해야 합니다.

### 호스트 비접근 격리 환경 5단계 해부·포렌식 검증 흐름

1. **1차 출처 대조**: LiteLoaderCC 복호화 보고서, B1anYu 감사, Anthropic 공식 공지, HN #51080837, `de-claude.net` 사이트맵을 교차 검증했습니다.
2. **253줄 소스 해부**: 외부 의존성·네트워크 0건, `timestamps()` 시크릿 필터, `fcache` 매직 헤더(`CLF\x03\x00\x9a\xb7\xe2`)와 `verdict()` 7분기를 분석했습니다.
3. **모의 아티팩트 11종**: 임시 폴더에 가짜 Claude Desktop 아티팩트 11종과 모의 시크릿을 심어 단위 테스트 19/19 및 시크릿 유출 0건을 실측했습니다.
4. **사각지대·mmap 계측**: MSIX `20.5529.0` 누락(S9)·Windows 상위 폴더 오판(S10)을 재현하고 160 MB 모의 `app.asar` `mmap` 속도(95.29 ms)를 쟀습니다.
5. **Electron 5계층 통제**: Claude Desktop·Cursor·VS Code·Opensky·웹앱을 비교하고 `Pipelock`·MCP 5계층·방화벽 연계 12대 체크리스트를 정리했습니다.

### umber-finch.bin은 설치만으로 실행되지 않고 원격 스위치·서버 grant 키 3중 관문을 거칩니다

Claude Desktop 19.28495.x~20.3155.1(+Windows MSIX 20.5529.0)에 탑재된 `resources/umber-finch.bin`은 AES-256-GCM 암호화 4후보 블록 구조입니다. 1P 개인 계정 로그인 후 원격 스위치 `4002574122`가 켜져 있고 서버가 `POST /device_check_token` 응답으로 32바이트 `grant` 키를 내려줘야만 61.7 KB WASM이 메모리에서 풀립니다.

1차 출처 대조 결과 채팅 본문·개별 키 입력 수집 코드는 없었고(5초 이벤트 총횟수 집계), `de-claude.net`은 AI 연구 제한 반발 허브(영문 뉴스 89편 중 Umber Finch 전용 0편)로 포렌식 1차 원천과는 구분됩니다. 반면 오프라인 하네스의 153회 네이티브 조회 역량과 원격 지연 활성화는 Anthropic도 범위 과도를 인정하고 `20.3155.2`에서 바이트 0건으로 제거했습니다.

*[그림] Claude Desktop umber-finch.bin 원격 해제 체인과 Umber-Finch-check 4종 아티팩트 대조 아키텍처입니다.*

*[그림] 2026년 12월 15~29일 1차 출처 타임라인과 확인된 사실 대 과장·미확인 영역 분리표입니다.*

### umber\_finch\_check.py는 253줄 읽기 전용 코드로 시크릿을 가리고 로그 커버리지까지 대조합니다

`LayoutXML/Umber-Finch-check`는 Python 3.9+ 표준 라이브러리만 쓰며 네트워크·셸 호출이 0건입니다. `timestamps()`가 2023~2030년 구간의 epoch-ms(`1.7e12~1.9e12`)만 출력해 레코드 안의 키·계정 해시 유출을 막고, `fcache` 덮어쓰기 값은 판정에서 제외합니다.

`verdict()` 7분기 트리는 `umber-finch-3.json`(보고 수락) → `-2.json`/`worker forked`(활성화) → `umber-finch.json`(시작) 순으로 평가하며, 미발견 시에도 영향 버전 사용 기간에 다른 헬퍼(`heavy-work`)의 `worker forked`가 찍혔는지 교차 확인해 로그 근거 부족과 정상 미실행을 구분합니다.

*[그림] umber\_finch\_check.py verdict() 7분기 의사결정 트리 및 우선순위입니다.*

*[그림] 253줄 코드 구성, 정적 보안 안전장치 6종, fcache 바이너리 구조와 3대 정규식 해부입니다.*

### 가짜 아티팩트 11종 격리 실측에서 단위 테스트 19/19 통과와 시크릿 유출 0건을 확인했습니다

호스트 개인 폴더에 접근하지 않고 `/tmp/umber-finch-lab`에서 실행한 단위 테스트 19건이 1.226초 만에 전수 통과했습니다. 가짜 아티팩트 11종 시나리오(S1~S11)는 모두 30.1~37.0 ms에 끝났고, 주입한 모의 증명 키·계정 해시는 `stdout`에 단 1건도 새어 나오지 않았습니다.

패치 후 `app.asar`가 `clean`이고 `fcache` 스위치가 `off`로 덮어써진 S6에서도 `umber-finch-3.json`과 로그로 `IT RAN`(Exit 0)을 정확히 포착했고, 하위 폴더 `.log.gz` 압축 로그(S5)와 채팅 문구 내 `[umber-finch]` 오탐 방어(S11)도 정상 동작했습니다.

*[그림] 격리 환경 단위 테스트 19/19 통과와 정상(S1) 대 과거 실행 탐지(S6) 원문 실행 캡처입니다.*

*[그림] 가짜 Claude Desktop 아티팩트 11종 포렌식 시나리오 실측 매트릭스(S1~S11)입니다.*

### Windows MSIX 20.5529.0 누락(S9)과 상위 폴더 오판(S10)은 실측으로 재현된 사각지대입니다

실제 `app.asar` 크기에 맞춘 160 MB 모의 파일 `mmap` 스캔은 Clean 중앙값 95.29 ms(1.68 GB/s), Tail Hit 90.86 ms로 매우 빨랐습니다. LiteLoaderCC 검증상 `20.3155.2` macOS·Windows 패키지는 모두 `umber-finch` 바이트가 0건입니다.

반면 `6c4d2d0` 기준 `VERSION` 정규식이 Windows MSIX `20.5529.0`(실제 `umber-finch.bin` 255,597 B 탑재, Issue #7)을 건너뛰고, `README.txt`+하위 폴더만 있는 Windows `Claude-Data` 상위 폴더에서 Exit 2 대신 Exit 1을 내는 버그(Issue #6)가 S9·S10에서 그대로 재현됐습니다. 저장소 `LICENSE` 파일 부재도 확인됐습니다.

*[그림] 실측으로 확인된 4대 포렌식 사각지대와 160 MB 모의 app.asar mmap 스캔 성능입니다.*

*[그림] Claude Desktop 영향 버전 5개 계열 분포와 20.3155.2 macOS·Windows 바이트 검증 요약입니다.*

### Electron AI 데스크톱 앱은 브라우저 우선 원칙과 5계층 통제로 감싸야 합니다

Umber Finch 사건은 Electron 앱이 가진 OS 사용자 전권, 원격 Feature Flag+암호화 지연 활성화, 1P 엔드포인트 통합(`claude.ai/api/landfill`), 그리고 로컬 MCP 폭발 반경이 겹칠 때 기존 초기 감사가 무력화됨을 보여 줍니다.

일반 대화는 브라우저 웹앱(별도 프로필)을 우선하고, 데스크톱 클라이언트(Claude Desktop·Cursor·VS Code·Opensky)가 필수라면 전용 OS 계정/VM, OS 아웃바운드 방화벽 + `Pipelock`, MCP 5계층(`stdio`·`Host/Origin`·`AgentShield`), `codesign`/ASAR 해시 감시, 사후 포렌식 5계층과 12대 체크리스트를 병행해야 합니다.

*[그림] Electron 기반 AI 데스크톱 앱의 4대 구조적 위협 모델입니다.*

*[그림] Fieldbook 실측 보안 도구(Pipelock·MCP 5계층·Opensky 교훈)를 연계한 5계층 방어 아키텍처입니다.*

### 격리 환경(/tmp/umber-finch-lab) 직접 실측 핵심 수치

- 19 / 19 unittest PASS: 단위 테스트 전수 통과 (1.226초 · 253줄 · 외부 의존성 0)
- 0 / 11건 시크릿 유출: 11종 모의 시나리오(30.1~37.0 ms) 중 모의 키·계정 해시 노출
- 95.29 ms 1.68 GB/s: 160 MB 모의 `app.asar` `mmap` Clean 전체 스캔 중앙값 (7회)
- 153 / 136 쿼리 / 필드: Windows `20.3155.1` 오프라인 복호화 WASM 조회 역량 (LiteLoaderCC)

### Umber-Finch-check (6c4d2d0) 검증 요약

**직접 확인한 핵심 강점**

- 253줄 단일 Python 3.9+ 스크립트에 외부 패키지·네트워크·파일 쓰기가 모두 0건이라 실행 전 5분 안에 전수 코드 감사가 가능합니다.
- `timestamps()`의 epoch-ms(`1.7e12~1.9e12`) 화이트리스트로 11종 모의 시나리오에서 주입한 시크릿 키·계정 해시 유출이 0건이었습니다.
- 업데이트 완료(`app.asar` clean) 및 스위치 `off` 이후에도 잔존 레코드(`umber-finch-3.json`)와 `.log.gz` 압축 로그에서 과거 실행(S5·S6)을 정확히 포착했습니다.
- `mmap.ACCESS_READ` 0-copy 검색으로 160 MB 모의 `app.asar`를 95.29 ms(1.68 GB/s) 만에 스캔하며, 타 헬퍼 `worker forked` 대조군으로 로그 커버리지를 구분합니다.

**실측으로 드러난 사각지대와 한계**

- S9 재현(Issue #7): Windows MSIX `20.5529.0`이 `VERSION` 정규식과 `AFFECTED` 집합에 빠져 업데이트 후 로그 이력 점검에서 누락됩니다.
- S10 재현(Issue #6): Windows `Claude-Data` 상위 폴더에 `README.txt`+하위 폴더만 있을 때 Exit 2 대신 Exit 1(`NO TRACE FOUND`)을 반환하는 오판이 확인됐습니다.
- 레코드·로그 해석 규칙이 macOS 6개 빌드 코드 기반이라 Windows·Linux 실기 `IT RAN` 검증이 부족하고, 로그 로테이션·보고서 본문 복원은 불가능합니다.
- 저장소 루트에 `LICENSE` 파일이 없어(`license: null`) 사내 포크·재배포 전에 저자에게 라이선스 조건 확인이 필요합니다.

### Electron AI 데스크톱 클라이언트 대 브라우저 웹앱·격리 환경 선택 축

**Electron AI 데스크톱 앱 (Claude Desktop · Cursor · Opensky)**

- 로컬 파일·MCP `stdio`·화면 제어 등 네이티브 생산성이 높지만 OS 사용자 전권으로 동작합니다.
- 원격 Feature Flag·자동 업데이트·암호화 동적 모듈 조합 시 초기 감사 이후 행위가 달라질 수 있습니다.
- 전용 OS 계정/VM, OS 아웃바운드 방화벽 + `Pipelock`, MCP 5계층 통제가 반드시 병행돼야 합니다.

**브라우저 웹앱 (전용 프로필) · Linux 컨테이너 CLI**

- 웹앱은 브라우저 샌드박스가 OS 네이티브 조회(`IOKit`·Win32·포트)를 원천 차단하고 DevTools로 전수 관측됩니다.
- API/CLI를 Linux 컨테이너(`netns`·Landlock)에 가두면 `Pipelock` 출구 강제와 계정·권한 분리가 가능합니다.
- 로컬 MCP나 IDE 밀착 통합이 불필요한 민감 업무에서는 1순위 기본값으로 가장 안전합니다.

### 활용 적합성 판단

**적합한 경우**

- 2026년 12월 15~27일 사이 개인(Free·Pro·Max·Ultra) 계정으로 Claude Desktop을 사용했고 실행 흔적을 오프라인 점검할 때
- 사내 보안팀이 외부 네트워크 연결 없는 읽기 전용 스크립트로 macOS·Windows 워크스테이션 잔존 아티팩트를 1차 점검할 때
- Electron AI 데스크톱 앱 도입 전 권한·원격 모듈·MCP 통제 체크리스트를 수립할 때

**맞지 않는 경우**

- `NO TRACE FOUND` 출력을 로그가 회전된 기기나 Windows MSIX `20.5529.0` 기기의 100% 미실행 법적 증명으로 쓰려 할 때
- 실제로 서버에 전송됐던 보고서 본문 내용을 로컬에서 복원하려는 목적일 때
- 저자 라이선스 확인 없이 `Umber-Finch-check` 소스를 사내 상용 도구에 그대로 포크·재배포하려 할 때

### 활용 시나리오

- **Claude Desktop 업데이트 후 내 기기에서 과거 Umber Finch가 실행됐는지 오프라인 점검할 때** [직접 확인]: 253줄 소스를 직접 읽고 `python3 umber_finch_check.py`를 실행해 `IT RAN`·`ACTIVATED`·`STARTED`·`NO TRACE` 4단계를 0.1초 내로 판별합니다.
- **가짜 아티팩트로 포렌식 스크립트의 시크릿 비노출과 사각지대를 사전 검증할 때** [직접 확인]: `--data-dir`·`--log-dir`·`--app` 플래그로 임시 모의 폴더만 지정해 호스트 개인 경로에 손대지 않고 CI나 격리 환경에서 검증합니다.
- **사내 개발자 워크스테이션의 Electron AI 앱과 로컬 MCP 노출을 함께 감사할 때** [일부 확인]: `codesign` 공증 확인, `lsof` 무인증 MCP 포트 점검, OS 아웃바운드 방화벽 + `Pipelock` 출구 통제를 묶어 베이스라인을 적용합니다.
- **MDM/EDR에서 Electron AI 앱 자동 업데이트 이후 신규 동적 모듈 유입을 상시 감시할 때** [아이디어]: `Info.plist`의 `ElectronAsarIntegrity` 해시 변동과 `resources/*.bin`·`.node` 파일 추가를 변경 알림 규칙으로 등록합니다.

### 설치 전 확인 사항

- [중간] 결과를 외부 이슈나 채팅에 공유할 때 출력 경로의 OS 사용자명을 제거하고, `umber-finch.json`·`umber-finch-2.json`·`umber-finch-3.json` 원본 파일은 키와 계정 해시를 담을 수 있으므로 절대 업로드하지 않습니다.
- [중간] 커밋 `6c4d2d0`은 Windows MSIX `20.5529.0` 로그를 누락하고(Issue #7), Windows `Claude-Data` 상위 폴더(`README.txt`만 존재)에서 Exit 2 대신 Exit 1을 반환하므로(Issue #6) Windows MSIX 사용자는 `20.9373.0+` 업데이트와 하위 프로필 경로를 직접 확인해야 합니다.
- [낮음] `LayoutXML/Umber-Finch-check` 저장소 루트에 `LICENSE` 파일이 없어(`license: null`) 개인 점검 외 사내 포크·재배포 전 저자 확인이 필요합니다.

### 소스 검토, 단위 테스트 검증 및 오프라인 로컬 점검

외부 네트워크를 쓰지 않는 253줄 원문을 먼저 확인한 뒤 단위 테스트와 오프라인 점검을 실행합니다.

```
git clone https://github.com/LayoutXML/Umber-Finch-check.git /tmp/umber-finch-check
cd /tmp/umber-finch-check
python3 -m unittest -v
python3 umber_finch_check.py
```

## 세 줄 요약

- **`LayoutXML/Umber-Finch-check`**(253줄 단일 Python 스크립트, 외부 의존성·네트워크 호출 0건)는 2026년 12월 15~27일 Claude Desktop 일부 빌드에 탑재됐던 암호화 기기 진단 모듈(`umber-finch.bin`)이 내 컴퓨터에서 실제로 기동됐는지 **`app.asar` 바이너리, JSON 상태 레코드 3종, `fcache` 원격 스위치, `.log(.gz)` 로그**를 읽기 전용으로 교차 분석해 4단계(미발견 · 시작 · 활성화 · 보고 수락)로 판정하는 오프라인 포렌식 도구입니다.
- 호스트 macOS 개인 경로를 일절 건드리지 않고 격리된 임시 환경에서 **단위 테스트 19/19 통과(1.226초), 가짜 Claude Desktop 아티팩트 11종 시나리오 실측(30.1~37.0 ms, 모의 시크릿 유출 0건), 160 MB 모의 `app.asar` `mmap` 스캔(중앙값 95.29 ms)**을 검증한 결과, 핵심 판정과 시크릿 보호는 탄탄했지만 **Windows MSIX `20.5529.0` 버전 정규식 누락(Issue #7), Windows `Claude-Data` 상위 폴더 오판 통과(Issue #6), `LICENSE` 파일 부재**가 확인됐습니다.
- 1차 출처(LiteLoaderCC 복호화 보고서, B1anYu 3단 감사, Anthropic 공식 공지·Addy Osmani 확인, HN #51080837, `de-claude.net`)를 교차 대조해 사실과 과장을 분리하고, Electron 기반 AI 데스크톱 앱(Claude Desktop·Cursor·VS Code·Opensky)의 로컬 전권과 원격 동적 모듈 위험을 Fieldbook 기존 검증 도구([Pipelock](2026-12-01-pipelock.html)·[MCP 5계층](2026-12-27-mcp-server-security.html)·[Opensky/Freefall](2026-12-25-opensky-vs-freefall.html))와 엮어 5계층 방어 아키텍처와 12대 체크리스트로 정리했습니다.

> **주의: 안전·프라이버시 격리 검증 원칙**
>
> 호스트 macOS 사용자 계정의 개인 디렉터리(`~/Library/Application Support/Claude`, `~/Library/Logs/Claude`, `/Applications/Claude.app`)나 실제 자격 증명·계정 해시·사용자명은 일절 스캔하거나 노출하지 않았습니다. `LayoutXML/Umber-Finch-check` 저장소 클론(커밋 `6c4d2d0`), 단위 테스트, 가짜 Claude Desktop 아티팩트 11종 시나리오 및 160 MB `mmap` 벤치마크는 모두 Fieldbook 저장소 밖 임시 디렉터리(`/tmp/umber-finch-lab/`)에서 `--data-dir`·`--log-dir`·`--app` 플래그를 명시 지정해 100% 격리 실행했습니다.

2026년 12월 말 개발자 커뮤니티를 가장 뜨겁게 달군 보안 이슈 가운데 하나는 Anthropic의 **Claude Desktop** 애플리케이션 내부에서 발견된 암호화 바이너리 `resources/umber-finch.bin`이었습니다. 12월 25일 LiteLoaderCC 팀과 독립 연구자들이 Windows `20.3155.1` 빌드에서 서버 응답으로 내려온 복호화 키(`grant`)를 포착해 암호화된 WebAssembly(WASM) 페이로드를 해독하고, 오프라인 하네스에서 153회 네이티브 시스템 조회와 136개 필드 보고서가 생성되는 과정을 공개하면서 파장이 급속히 번졌습니다.

이틀 뒤인 12월 27일 Anthropic 엔지니어 Addy Osmani가 X를 통해 해당 모듈이 계정 팜과 무단 재판매를 막기 위한 부정사용 방지 테스트였음을 공식 확인하고 테스트 중단을 알렸으며, Anthropic 고객지원 공지와 `20.3155.2`·`19.39161.8` 업데이트로 모듈이 완전히 제거됐습니다. 그러나 패치가 배포된 직후에도 사용자들 앞에는 현실적인 질문 하나가 남았습니다. **"업데이트하기 전에 내 컴퓨터에서 Umber Finch가 실제로 실행됐는가, 그리고 서버가 내 기기 보고서를 수락했는가?"**

이 질문에 답하기 위해 개발자 Rokas Jankunas가 12월 28일 공개한 오픈소스 Python 유틸리티가 바로 **`LayoutXML/Umber-Finch-check`**(작성 시점 2026-12-29 기준 커밋 `6c4d2d0`, GitHub 스타 211개·포크 7개·오픈 이슈 7건)입니다. 이번 글에서는 먼저 Umber Finch 사건의 1차 출처를 교차 대조해 확인된 사실과 과장·추측을 명확히 분리하고, `umber_finch_check.py` 253줄 전체를 해부한 뒤 가짜 아티팩트 11종 시나리오와 160 MB `mmap` 벤치마크로 정확도와 사각지대를 직접 검증합니다. 마지막으로 이 사건이 드러낸 Electron 기반 AI 데스크톱 앱의 구조적 위협을 기존 Fieldbook 보안 검증 글들과 연결해 5계층 방어 체계로 정리합니다.

## Umber Finch의 원격 활성화 구조와 포렌식 대조 아키텍처

`Umber-Finch-check`가 왜 4종류의 로컬 파일을 동시에 훑어야 하는지 이해하려면, 먼저 Claude Desktop 내부에서 `umber-finch.bin`이 깨어나 보고서를 전송하기까지의 전체 연쇄 구조를 파악해야 합니다. LiteLoaderCC가 공개한 Windows `19.39161.4` 정적 역공학 및 `20.3155.1` 동적 포착 보고서와 LayoutXML이 교차 검증한 macOS 6개 빌드 코드를 종합하면, 전체 흐름은 네 단계로 나뉩니다.

*[그림] Claude Desktop의 umber-finch.bin 원격 활성화·실행 체인(좌측 1~2단계)과 Umber-Finch-check의 4종 로컬 아티팩트 오프라인 대조 구조(우측 3~4단계)입니다.*

핵심은 **"앱 설치 폴더에 `umber-finch.bin`이 들어 있었다"는 사실만으로 기기 진단이 실행되지 않았다**는 점입니다. 코드상 모듈이 실제로 깨어나려면 세 개의 자물쇠가 순서대로 열려야 했습니다.

1. **1P 계정·조직 조건 및 원격 스위치(`4002574122`):** 배포 모드가 1P(`type === "1p"`) 개인 계정이어야 하며, 3P(서드파티 중계)·Team·Enterprise·규제 준수(compliance) 플래그나 고객 관리 키(`customerKey`)가 붙은 조직은 초기 단계에서 제외됩니다. 로그인 상태 변화 후 30초(OAuth 직후 약 45초) 타이머가 돌면 앱이 원격 기능 플래그 캐시(`fcache`)에서 스위치 ID `4002574122`가 켜져 있는지 확인합니다.
2. **1차 서버 요청과 `grant` 복호화 키 하달:** 스위치가 켜져 있으면 앱이 첫 번째 로컬 레코드 `umber-finch.json`을 기록한 직후 `POST /api/organizations/{org}/device_check_token`을 호출합니다. 서버가 HTTP 200 응답으로 내려보내는 `grant` 문자열의 앞 32바이트가 바로 로컬 암호화 파일을 여는 AES-256-GCM 대칭키입니다. 즉, 로컬 바이너리에는 복호화 키가 하드코딩돼 있지 않습니다.
3. **암호화 WASM 복호화 및 네이티브 조회:** `resources/umber-finch.bin` 내부에는 상호 배타적인 AES-256-GCM 후보 블록 4개가 들어 있습니다. `heavy-work-worker`가 `grant` 키로 후보 블록을 시도해 인증에 성공하면 descriptor와 61,712바이트 크기의 WebAssembly 바이너리가 메모리에서 풀립니다. 이때 앱 로그에 `[umber-finch] worker forked` 행이 기록되고, macOS에서는 Apple `DeviceCheck`/`AppAttest` 단계에서 두 번째 레코드 `umber-finch-2.json`이 작성됩니다.
4. **최종 보고 수락(HTTP 204):** WASM 모듈이 `claude-native-binding.node`를 통해 기기 정보를 수집해 암호화 페이로드(Windows 오프라인 실측 8,291바이트 고정 길이 버퍼)를 생성하고, 서버가 최종 제출 요청(`a:2`)을 수락해야만 세 번째 로컬 레코드 `umber-finch-3.json`이 저장됩니다.

바로 이 **단계별 부작용(side effect)**이 오프라인 포렌식의 열쇠입니다. 서버 로그나 네트워크 패킷을 사후에 볼 수 없더라도, 세 개의 JSON 파일과 워커 포크 로그의 조합을 역추적하면 내 기기에서 검사가 어디까지 진행됐는지 정밀하게 구분할 수 있습니다.

## 1차 출처 검증: 확인된 사실 대 과장·추측의 경계선

2026년 12월 말 소셜 미디어와 Hacker News(게시물 [#51080837](https://news.ycombinator.com/item?id=51080837), 제목 "Anthropic engineer confirms putting a trojan in Claude Desktop", 2,977점·댓글 784개)에서는 "Claude Desktop에 키로거 트로이목마가 심어졌다"는 자극적인 표현과 "단순 부정사용 방지 기능일 뿐"이라는 옹호가 정면으로 충돌했습니다. 기술적 판단을 내리려면 1차 출처에 직접 들어가 **검증된 사실**과 **과장·미확인 추측**을 칼같이 갈라 내야 합니다.

*[그림] Umber Finch 사건의 1차 출처 타임라인과 검증된 사실 대 과장·미확인 영역 분리표입니다.*

### 1차 출처 4곳 교차 대조 결과

| 1차 출처 | 검증 방식·범위 | 확인된 핵심 사실 | 출처 스스로 밝힌 한계·주의 |
| --- | --- | --- | --- |
| [LiteLoaderCC 보고서](https://github.com/LiteLoaderCC/claude-risk-control-report) | Win `19.39161.4` 정적 분석, Win `20.3155.1` 1P 실캡처·복호화·오프라인 실행, `20.3155.2` macOS/Win 바이트 검증 | AES-256-GCM 4후보 블록 중 1번 블록 복호화(61,712 B WASM), 오프라인 153회 `ask`·136필드·8,291 B 출력, 채팅 본문 미열람, `20.3155.2`에서 마커 0건 제거 확인 | 오프라인 하네스(`node.exe`·자리표시자 입력) 결과는 **실운영 업로드 내용과 동일하지 않음**. 서버 저장·활용 방식 및 macOS 내층 WASM 전수 동일성은 미확인 |
| [B1anYu 3단 감사](https://github.com/B1anYu/claude-telemetry-audit) | macOS Desktop `20.3155.1`(Electron `45.8.2`), CLI `2.1.358` 20조 무외망 동적 캡처, Android APK | macOS `20.3155.1` `IOKit` `IOPlatformUUID` HMAC 읽기 신설, 오류 리포트의 `sentry.io` → 1P `claude.ai/api/landfill/desktop/v1` 이전, `umberFinch` Apple `DeviceCheck`/`AppAttest` 호출 확인 | Desktop 분석은 macOS 범용 빌드 기준이며 Windows 레지스트리·설치 동작은 별도 미검증 |
| Anthropic 공식 입장 ([Addy Osmani](https://x.com/addyosmani/status/2137276318526148657) · 고객지원 공지) | "Removing a fraud prevention test from Claude" 공식 공지 및 엔지니어 공개 답변 | 12월 15~27일 개인(Free·Pro·Max·Ultra) 계정 10% 미만 대상 계정 팜·리셀러 탐지 테스트 인정, Team·Enterprise·API·CLI 미실행, 대화·문서·입력 문구 미열람, **코드 범위가 테스트 목적보다 과도했음 인정**, 테스트 중단·수집 데이터 삭제·앱 업데이트로 제거 | 어떤 계정 코호트에 어떤 기준으로 `grant`를 내려보냈는지, 수집됐던 136필드 중 실제 서버가 저장한 하위 집합 명세는 비공개 |
| [de-claude.net](https://de-claude.net/) (직접 사이트맵·홈 검증) | 2026-12-29 기준 `de-claude.net/sitemap.xml`(전체 892 URL, 영문 `/news/` 89편) 전수 점검 | Anthropic의 AI 연구 제한 정책("Expanding Our Safeguards on AI Research", Opus 5.6 사전학습 제한)에 반발해 출범한 구독 해지·이전 캠페인 허브 | 커뮤니티에서 Umber Finch 1차 기술 분석처로 종종 혼동되나, **실제 영문 뉴스 89편 중 Umber Finch 전용 포렌식 글은 0편**. 기술 원천은 LiteLoaderCC·B1anYu·LayoutXML |

특히 네 번째 행의 `de-claude.net` 교차 검증은 1차 출처 확인의 중요성을 잘 보여 줍니다. 검색 요약이나 2차 기사에서는 "DeClaude 운동과 `de-claude.net`이 Umber Finch 반발과 직접 연결돼 있다"고 뭉뚱그려 서술하는 경우가 많습니다. 그러나 2026년 12월 29일 `https://de-claude.net/sitemap.xml`의 영문 `/news/` 경로 89건을 직접 확인한 결과, `de-claude.net`의 본류는 Opus 5.6 AI 연구 제한 정책과 계정 정지·항소·구독 해지 가이드를 다루는 캠페인 사이트였습니다. 두 사건이 같은 시기(2026년 12월 말)에 겹치며 Claude 생태계 전반의 신뢰 이탈 여론을 증폭시킨 것은 사실이지만, `umber-finch.bin`의 암호화 구조와 바이트 검증의 1차 출처는 어디까지나 LiteLoaderCC·WildVariable·B1anYu·LayoutXML과 Anthropic 공식 공지입니다.

마찬가지로 "키로거(keylogger)"라는 표현도 사실과 정확히 구분해야 합니다. LiteLoaderCC 보고서와 Anthropic 공지 모두 **사용자가 입력한 채팅 본문, 로컬 문서, 개별 키 입력 문자를 수집하는 코드는 발견되지 않았다**는 점에서 일치합니다. 문제가 된 입력 지표는 로그인 후 5초 창(window) 동안 키보드·마우스 이벤트의 총발생 횟수(봇·헤드리스 자동화 여부 판별용)를 집계한 로직이었습니다. 반대로 "별일 아닌 단순 텔레메트리"라는 축소 역시 정확하지 않습니다. 복호화 전에는 사용자도 보안팀도 내용을 감사할 수 없는 **원격 키 해제 암호화 WASM 모듈**이 동의 절차나 개인 opt-out 토글 없이 탑재됐고, 오프라인 실행에서 Frida·MinHook·Sandboxie 같은 로드 모듈 대조, `hosts` 파일 변조, 리스닝 TCP 포트, 프록시 도구(Clash·Sing-box 등), TPM 공개키, BitLocker·Windows Defender 상태까지 153회 네이티브 조회를 수행할 역량을 갖췄다는 점은 Anthropic 스스로도 "테스트에 필요한 범위를 넘어섰다"고 인정한 핵심 실책입니다.

## 코드베이스 해부: `umber_finch_check.py` 253줄의 설계와 안전장치

이제 본론인 `LayoutXML/Umber-Finch-check`(커밋 `6c4d2d0`, 2026-12-29 02:07 UTC)의 소스를 끝까지 해부해 보겠습니다. 보안 감사 도구를 내 컴퓨터에서 실행하기 전에 가장 먼저 확인해야 할 원칙은 **"검사 도구 자체가 안전한가?"**입니다. `umber_finch_check.py`는 단 253줄(10,976바이트)로, 숙련된 개발자라면 5분 안에 전수 코드 리뷰를 마칠 수 있을 만큼 간결하고 투명합니다.

*[그림] umber\_finch\_check.py(253줄)의 모듈 비중, 정적 보안·프라이버시 안전장치, fcache 바이너리 포맷, 그리고 3대 탐지 정규식 구조입니다.*

### 1. 외부 의존성 0 · 네트워크 0 · 읽기 전용 4곳

정적 토큰 스캔으로 확인한 `umber_finch_check.py`의 임포트 목록은 Python 3.9+ 표준 라이브러리 10종(`argparse`, `datetime`, `glob`, `gzip`, `json`, `mmap`, `os`, `re`, `sys`, `zlib`)과 Windows 전용 조건부 임포트 `winreg`뿐입니다. `urllib`, `http.client`, `socket`, `requests`, `subprocess`, `eval`, `exec`는 단 한 번도 등장하지 않으며, 파일 I/O 역시 쓰기 모드 없이 `open()` 3곳과 `gzip.open` 1곳의 **100% 읽기 전용**입니다.

Windows 환경에서 Microsoft Store(MSIX) 설치 경로를 찾는 `store_apps()`(L34-54)의 설계도 영리합니다. `C:\Program Files\WindowsApps` 디렉터리를 직접 열거하려면 관리자 권한이 필요하지만, 이 함수는 `HKEY_CURRENT_USER\Software\Classes\Local Settings\Software\Microsoft\Windows\CurrentVersion\AppModel\Repository\Packages` 레지스트리에서 `Claude_` 또는 `AnthropicPBC.Claude_` 접두사 키의 `PackageRootFolder`만 읽어 관리자 권한 없이 `app/resources/app.asar` 경로를 찾아냅니다.

### 2. 시크릿 비노출 필터(`timestamps()`)와 `fcache` 바이너리 파싱

포렌식 스크립트를 돌린 뒤 결과를 GitHub 이슈나 사내 보안 채널에 공유할 때 가장 흔한 2차 사고는 **레코드 파일 안에 들어 있던 키나 계정 해시가 터미널 출력에 그대로 딸려 나가는 경우**입니다. `umber_finch_check.py`는 이 위험을 코드 수준에서 차단해 두었습니다.

```
# umber_finch_check.py (L84-112)
def timestamps(record):
    """Times stored in a record. Skips everything else, since it can be a key or account hash."""
    return sorted(fmt(v / 1000) for v in record.values()
                  if type(v) in (int, float) and 1.7e12 < v < 1.9e12)

def read_record(path):
    with open(path, encoding="utf-8") as f:
        record = json.load(f)
    if not isinstance(record, dict):
        raise ValueError("not an object")
    record.pop("__internal__", None)
    return record

def switch_state(folder):
    with open(os.path.join(folder, "fcache"), "rb") as f:
        raw = f.read()
    if not raw.startswith(b"CLF\x03\x00\x9a\xb7\xe2"):
        return "unknown (unexpected file format)"
    cache = json.loads(gzip.decompress(raw[len(FCACHE_HEADER):]))
    saved = fmt(cache["timestamp"] / 1000)
    feature = cache["features"].get("4002574122")
    ...
```

- **`timestamps()` 화이트리스트:** JSON 딕셔너리의 키 이름이나 문자열 값(계정 해시, 증명 키 ID 등)을 일절 출력하지 않고, 오직 2023~2030년 구간의 유닉스 밀리초 타임스탬프(`1.7e12 < v < 1.9e12`)에 해당하는 `int`/`float` 값만 날짜 문자열로 변환해 표시합니다.
- **`__internal__` 메타데이터 제거:** Claude Desktop이 내부 버전 관리를 위해 빈 레코드에 남기는 `{"__internal__": {"v": 1}}` 같은 구조는 `pop()`으로 지워 빈 객체로 취급함으로써 오탐을 막습니다.
- **`fcache` 매직 헤더 검증:** 앞 8바이트가 정확히 `CLF\x03\x00\x9a\xb7\xe2`일 때만 뒤쪽 `gzip` 스트림을 해제해 `features["4002574122"].on` 값을 읽습니다. 동시에 이 파일은 앱이 실행될 때마다 최신 서버 상태로 덮어쓰는 캐시이므로, **최종 판정(`verdict()`)에는 절대 반영하지 않고 참고 정보로만 출력**합니다.

### 3. `verdict()` 7분기 의사결정 트리와 로그 커버리지 교차 검증

`Umber-Finch-check`의 가장 뛰어난 포렌식 감각은 **"흔적이 없다고 해서 무조건 안 돌았다고 단정하지 않는다"**는 보수적 판정 로직(`verdict()`, L137-155)에 있습니다.

*[그림] umber\_finch\_check.py:137-155의 verdict() 7분기 의사결정 트리입니다. 강한 증거를 최우선으로 평가하고, 데이터가 손상되거나 폴더를 읽지 못하면 안전한 통과(Exit 1)가 아니라 판정 불가(Exit 2)로 떨어집니다.*

눈여겨볼 대목은 6번과 7번 분기 사이의 **로그 커버리지(coverage) 대조군** 설계입니다. Claude Desktop은 `umber-finch`뿐만 아니라 `heavy-work` 같은 다른 백그라운드 헬퍼를 띄울 때도 똑같은 형식의 `[<helper>] worker forked` 로그를 남깁니다. 따라서 스크립트는 영향 버전(예: `20.3155.1`)이 사용된 날짜 범위(`min(days) <= d <= max(days)`) 안에 **다른 헬퍼의 `worker forked` 기록이 실제로 남아 있는지**(`OTHER_FORK` 정규식) 대조합니다. 그 기간에 로깅이 멀쩡히 작동했고 다른 헬퍼들은 수백 번 포크됐는데 `[umber-finch]`만 0건이라면 "그 기간에는 실행되지 않았을 가능성이 높다"고 보고하고, 로그가 로테이션돼 지워졌거나 타 헬퍼 기록이 비어 있으면 "흔적은 없으나 로그가 부족해 더 단정할 수 없다"고 선을 긋습니다.

또한 채팅 내용이나 디버그 메시지에 `typed [umber-finch] worker forked` 같은 문자열이 섞여 들어가는 오탐을 막기 위해 `UMBER_LINE` 정규식은 반드시 행의 시작(`^`)이 `20\d\d-\d\d-\d\d \d\d:\d\d:\d\d [\w+]` 타임스탬프로 시작하는 경우만 일치시키도록 고정했습니다.

## 격리 환경 직접 실측: 단위 테스트 19/19 · 가짜 아티팩트 11종 · 160 MB `mmap`

코드 리뷰만으로 끝내지 않고, Fieldbook 저장소 밖 임시 폴더(`/tmp/umber-finch-lab/`)에 `LayoutXML/Umber-Finch-check`(`6c4d2d0`)를 클론한 뒤 세 가지 실험을 직접 수행했습니다. 첫째는 내장 단위 테스트 전수 실행, 둘째는 정상·부분 탐지·완전 탐지·손상·알려진 GitHub 이슈 사각지대를 포함한 **가짜 Claude Desktop 아티팩트 11종 시나리오 매트릭스(S1~S11)** 실측, 셋째는 실제 `app.asar`(macOS 157.9 MB · Windows 155.5 MB)와 동등한 **160 MB 모의 바이너리 `mmap` 성능 벤치마크**입니다.

*[그림] 격리 환경(/tmp/umber-finch-lab)에서 직접 실행한 내장 단위 테스트 19/19 통과 결과(상단)와 정상 시나리오 S1 대 완전 탐지 시나리오 S6 원문 출력 대조(하단)입니다.*

내장 테스트(`python3 -m unittest -v`)는 19개 케이스가 **1.226초 만에 실패 0건(19/19 PASS)**으로 통과했습니다. 이어서 모든 모의 시나리오(S1~S11)의 JSON 레코드에 가짜 시크릿 키(`FAKE_SECRET_ATTESTATION_KEY_9f8a7b6c`)와 가짜 계정 해시(`FAKE_ACCOUNT_HASH_deadbeef1234`)를 의도적으로 심은 뒤 `umber_finch_check.py`를 실행해 종료 코드, 판정 문구, 소요 시간, 그리고 `stdout` 시크릿 노출 여부를 자동 검증했습니다.

*[그림] 임시 폴더에 생성한 가짜 Claude Desktop 아티팩트 11종 시나리오(S1~S11) 실측 결과입니다. 11건 모두 30~37 ms 안에 완료됐고 모의 시크릿 노출은 0건이었습니다.*

특히 실무에서 중요한 인사이트를 준 시나리오는 **S5, S6, S9, S10, S11** 다섯 가지입니다.

- **S5 (gzip 회전 로그 탐지):** 일반 `main.log`에는 흔적이 없더라도 하위 디렉터리 `archive/main.2026-12-23.log.gz` 안에 `[umber-finch] worker forked`가 남아 있으면 `scan_logs()`가 재귀 탐색과 `gzip.open`으로 정확히 잡아내 Exit `0`(`IT WAS ACTIVATED`)을 반환했습니다.
- **S6 (패치·스위치 OFF 이후 과거 실행 역추적):** 이미 `20.3155.2`로 업데이트해 `app.asar`가 `clean`이고 Anthropic이 테스트를 꺼 `fcache`의 `4002574122`가 `off`로 덮어써진 상태에서도, 디스크에 남은 `umber-finch-3.json`과 과거 로그 덕분에 **Exit `0`(`IT RAN, and the server accepted a report from this computer.`)**을 정확히 판정했습니다. 이는 실제 macOS 사용자 제보([Issue #2](https://github.com/LayoutXML/Umber-Finch-check/issues/2): `app.asar` clean, `fcache` off, `umber-finch-3.json` 존재 + `worker forked` 2줄)의 동작과 100% 일치합니다.
- **S11 (빈 레코드·채팅 문자열 오탐 방어):** `{}`와 `{"__internal__": {"version": 1}}`만 있는 레코드, 그리고 채팅 로그 본문에 섞인 `user typed [umber-finch] worker forked` 문장은 모두 무시하고 0건 오탐으로 Exit `1`을 반환했습니다.

### 실측으로 입증한 4대 사각지대와 160 MB `mmap` 성능

반면 오픈 이슈들을 가짜 아티팩트로 직접 재현한 **S9**와 **S10**에서는 현재 커밋(`6c4d2d0`)의 명확한 사각지대 두 건이 그대로 재현됐습니다.

*실행 결과*

```
# S9 재현 (Issue #7: Windows MSIX 20.5529.0 로그 버전 누락)
INSTALLED APP
   contains the module: /tmp/.../S9_edge_msix_20_5529_0_missed/app.asar
LOGS
   umber-finch lines: 0, other helper starts: 1
   # ← main.log의 "appVersion: 20.5529.0" 행이 VERSION 정규식에서 완전히 누락됨!
RESULT
   NO TRACE FOUND, but your logs don't cover enough to say more than that. (exit=1)

# S10 재현 (Issue #6: Windows Claude-Data 상위 폴더에 README.txt+하위 폴더만 존재)
SAVED RECORDS
   none in /tmp/.../S10_edge_win_parent_false_pass/data
   remote switch 4002574122: unknown (no saved settings)
RESULT
   NO TRACE FOUND, but your logs don't cover enough to say more than that. (exit=1, 기대값: exit=2 COULD NOT CHECK)
```

*[그림] 실측으로 확인한 6c4d2d0의 4대 포렌식 사각지대(좌)와 160 MB 모의 app.asar mmap 스캔 성능 계측 결과(우)입니다.*

1. **Windows MSIX `20.5529.0` 로그 누락 (S9 · [Issue #7](https://github.com/LayoutXML/Umber-Finch-check/issues/7)):** 커뮤니티 제보자가 Windows x64 MSIX 패키지를 직접 비교한 결과, `20.5529.0`의 `app.asar`(156,817,467 B)에 255,597바이트 크기의 `resources/umber-finch.bin`이 탑재됐고 `20.9373.0`에서 제거됐습니다. 그러나 `umber_finch_check.py:25`의 `VERSION` 정규식은 `19.(28495|39161|56994)`와 `20.3155` 계열만 일치시키므로, MSIX 사용자가 `20.9373.0`으로 업데이트한 뒤 검사하면 과거 `20.5529.0` 사용 이력이 로그 요약에서 통째로 빠집니다.
2. **Windows `Claude-Data` 상위 폴더 오판 통과 (S10 · [Issue #6](https://github.com/LayoutXML/Umber-Finch-check/issues/6)):** Windows 버전 이동 과정에서 상위 `Claude-Data` 폴더에 실제 프로필 데이터 대신 `README.txt`와 하위 프로필 디렉터리만 남는 경우가 있습니다. 현재 코드는 `.user-data-left` 마커만 예외 처리하므로 `README.txt`가 보이면 `readable = True`로 설정해, 실제 데이터를 못 읽었는데도 Exit `2`(`COULD NOT CHECK`) 대신 Exit `1`(`NO TRACE FOUND`)을 출력합니다.
3. **구조적 포렌식 한계와 플랫폼 편차:** `umber-finch-2.json`과 `umber-finch-3.json`은 서버가 해당 단계 응답을 요구했을 때만 생성되며, 레코드·로그 해석 규칙은 macOS 6개 빌드 코드에서 도출돼 Windows·Linux 실기에서 `IT RAN` 케이스가 독립 검증되지 않았습니다. 또한 실제로 전송된 보고서 본문 내용은 로컬에서 복원할 수 없습니다.
4. **`LICENSE` 파일 부재:** GitHub API 확인 결과 저장소 루트에 `LICENSE` 파일이 없어(`license: null`) 저작권 기본값이 적용됩니다. 개인 기기 점검에는 문제가 없으나 사내 포렌식 도구로 포크·재배포하려면 저자에게 라이선스 명시를 확인해야 합니다.

성능 면에서는 `contains()`의 `mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)` 설계가 돋보입니다. 실제 `app.asar` 크기(약 158 MB)에 맞춰 생성한 160 MB 모의 파일 2종을 7회 반복 스캔한 결과, 전체 160 MB에 마커가 없는 Clean 파일이 **중앙값 95.29 ms(1.68 GB/s)**, 파일 말단 64바이트에 마커를 둔 Tail Hit 파일이 **중앙값 90.86 ms(1.76 GB/s)**로 0.1초도 걸리지 않았습니다.

## 영향 버전 매트릭스와 `20.3155.2` 제거 바이트 검증

현재까지 1차 출처(LayoutXML 6개 macOS 빌드 SHA-256 대조, SteamDB·ZeroTB·Sulat·AI Game Dev 설치 파일 추적, Issue #7 Windows MSIX 비교, LiteLoaderCC `20.3155.2` 바이트 검색)로 확인된 영향 버전과 제거 버전을 한눈에 정리하면 아래와 같습니다.

*[그림] Claude Desktop 영향 버전 5개 계열 분포와 LiteLoaderCC가 수행한 20.3155.2 macOS·Windows 공식 설치 패키지 바이트 검증 결과입니다.*

LiteLoaderCC가 2026년 12월 28일 공개한 [`20.3155.2/verification.json`](https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/evidence/umber-finch/20.3155.2/verification.json)에 따르면, 공식 macOS arm64 DMG(279,048,383 B)와 Windows x64 Squirrel 설치 파일(283,837,600 B) 모두 `resources/umber-finch.bin`이 완전히 삭제됐으며 `app.asar`(macOS 2,172파일 157.9 MB / Windows 2,131파일 155.5 MB) 내에서 `umber-finch`, `umberFinch`, `sendUmberFinch`, `umberFinchAsk`, `device_check_token`, `4002574122` 6개 심볼의 바이트 일치 횟수가 모두 **0건**이었습니다(단, 웹 SPA 번들인 `ion-dist.asar`에는 일반 문자열 `device_check_token`이 1건 잔존하지만 `heavy-work-worker` 호출은 0건).

다만 여기서 놓치지 말아야 할 중요한 구분점이 하나 있습니다. B1anYu의 3단 텔레메트리 감사가 지적했듯, `umber-finch.bin` 제거는 어디까지나 그 특정 부정사용 테스트 모듈의 삭제를 뜻합니다. `20.3155.1` 시기 함께 확인된 macOS `IOPlatformUUID` 기반 `machine_id` 파생이나, 크래시·오류 리포트 엔드포인트의 `sentry.io` → 1P `claude.ai/api/landfill/desktop/v1` 이전 같은 **일반 텔레메트리 아키텍처 변화는 별개 사안**이므로, 단순히 `20.3155.2`로 올렸다고 해서 데스크톱 앱의 로컬 접근 권한과 원격 제어면 구조 자체가 사라지는 것은 아닙니다.

## Electron 기반 AI 데스크톱 앱의 4대 구조적 위협 모델

Umber Finch 사건을 Anthropic 한 기업의 실수로만 치부하면 가장 중요한 교훈을 놓치게 됩니다. 이 사건은 **"웹 브라우저 안에 가둬 두던 AI 서비스가 Electron 기반 네이티브 데스크톱 앱으로 내려오면서 어떤 신뢰 경계가 무너졌는가"**를 교과서처럼 드러낸 사례입니다.

*[그림] Electron 기반 AI 데스크톱 앱에서 반복되는 4대 구조적 위협 모델입니다. 원격 동적 활성화와 로컬 OS 전권·MCP 권한이 겹칠 때 기존 보안 감사의 전제가 깨집니다.*

네 가지 위협 축은 서로 맞물려 증폭됩니다.

1. **웹 UI의 친숙함과 OS 사용자 전권의 비대칭:** 사용자 눈에는 브라우저 탭과 다름없는 채팅 창이지만, 뒤쪽의 Electron Main 프로세스와 `.node` 네이티브 애드온은 OS 로그인 사용자와 동일한 전권을 갖습니다. IOKit(`IOPlatformUUID`), Win32(TPM·BitLocker·프로세스 목록), 파일시스템, 그리고 [Opensky 대 Freefall](2026-12-25-opensky-vs-freefall.html)에서 직접 검증했듯 macOS 화면 기록·손쉬운 사용 권한까지 앱 단위로 영구 부여되면 취소하기 전까지 호스트 전체가 잠재적 노출 범위가 됩니다.
2. **원격 Feature Flag + 암호화 지연 활성화로 인한 "감사 시점 ≠ 실행 시점" 괴리:** 기존 기업 보안팀은 앱을 도입할 때 초기 버전을 샌드박스에서 실행해 네트워크 트래픽을 한 번 점검하고 승인합니다. 그러나 `umber-finch.bin`처럼 배포 시점에는 휴면·암호화돼 있다가 며칠 뒤 원격 플래그와 서버 키로만 특정 코호트에서 깨어나는 구조는, 초기 정적 검사와 단발 트래픽 감사를 모두 무력화합니다.
3. **1P 엔드포인트 통합으로 인한 DNS 차단 무력화:** 과거에는 Pi-hole이나 `/etc/hosts`로 `*.ingest.us.sentry.io` 같은 서드파티 텔레메트리 도메인만 막으면 됐습니다. 하지만 오류·진단·기기 점검 트래픽이 핵심 추론·인증 도메인(`claude.ai/api/...`) 아래 경로로 통합되면, 단순 도메인 차단은 서비스 자체를 끊어 버리므로 경로 단위 가시성이 없는 환경에서는 분리가 불가능합니다.
4. **로컬 MCP와 개인/기업 계정 혼용이 키우는 폭발 반경:** 데스크톱 AI 앱이 로컬 셸·파일·클라우드 MCP 서버를 함께 띄우는 순간 위협은 프라이버시를 넘어 호스트 RCE와 클라우드 계정 탈취로 번집니다. Fieldbook이 [실전 MCP 서버 보안 취약점 해부](2026-12-27-mcp-server-security.html)에서 실측한 ByteDance `UI-TARS-desktop`(`::` 전 인터페이스 무인증 RCE 및 DNS Rebinding)과 `AWS Serverless MCP`(로컬 `stdio`에서도 `--allow-write` + Jinja2 템플릿 인젝션으로 IAM 역할 변조)가 바로 이 경계에서 터졌습니다. 게다가 사내 업무용 노트북에서 직원이 개인(Free/Pro/Max) 계정으로 Claude Desktop에 로그인하면, 회사가 계약한 Enterprise 제외 보호막을 스스로 우회해 개인 대상 실험 코호트에 들어가는 거버넌스 공백까지 생깁니다.

## AI 데스크톱 클라이언트 5종 비교와 5계층 방어·통제 아키텍처

그렇다면 개발자와 팀은 Claude Desktop, Cursor, VS Code, 오픈소스 데스크톱 에이전트(Opensky), 그리고 브라우저 웹앱을 어떤 보안 기준으로 골라 쓰고 어떻게 통제해야 할까요? 다섯 가지 클라이언트 유형을 7개 축으로 나란히 비교했습니다.

*[그림] AI 데스크톱 클라이언트 5종의 권한·원격 모듈·텔레메트리·MCP 공격 표면 비교표입니다.*

비교표가 보여 주는 결론은 명확합니다. **로컬 파일시스템이나 로컬 MCP 서버에 직접 붙을 필요가 없는 일반 대화·문서 작업이라면, 브라우저 웹앱(별도 브라우저 프로필 분리)이 모든 Electron 데스크톱 앱보다 구조적으로 월등히 안전합니다.** 브라우저 샌드박스는 웹앱이 `IOPlatformUUID`를 읽거나 `claude-native-binding.node`로 열려 있는 TCP 포트·디버거·안티바이러스 상태를 조회하는 것 자체를 원천 차단하며, 모든 네트워크 요청이 DevTools에 투명하게 드러나기 때문입니다.

반대로 로컬 코드베이스 편집(Cursor·VS Code)이나 로컬 MCP·컴퓨터 제어(Claude Desktop·Opensky) 때문에 네이티브 데스크톱 클라이언트를 써야 한다면, "설정에서 텔레메트리 토글을 끈다"는 1차원 대응 대신 **5계층 심층 통제**로 감싸야 합니다.

*[그림] Fieldbook이 직접 검증한 보안 도구(Pipelock·MCP 5계층·Opensky/Freefall·Umber-Finch-check)를 통합한 5계층 Electron AI 데스크톱 방어 아키텍처입니다.*

각 계층은 서로의 빈칸을 메웁니다. 예를 들어 [Pipelock](2026-12-01-pipelock.html)은 HTTP/MCP 트래픽의 비밀값 유출(DLP)·SSRF·세션 `taint` 차단과 Ed25519 액션 영수증 발급에 매우 강력하지만, Fieldbook 실측에서 확인됐듯 **프록시 환경변수는 협조하는 클라이언트만 따르며 macOS에서는 시스템 프록시 예외(`169.254/16`)로 우회가 발생하고 `sandbox`/`contain`이 Linux 전용**이라는 한계가 있습니다. 따라서 macOS 데스크톱에서는 Little Snitch·LuLu·`pf` 같은 OS 레벨 아웃바운드 방화벽(Layer 2)과 전용 OS 계정·VM 격리(Layer 1)로 직접 연결을 묶고, MCP 경계(Layer 3)에는 `stdio` 우선 + `Pipelock`(`block`) + [AgentShield](2026-12-01-ecc.html)·`MCP-Scan`을 겹쳐야 빈틈이 닫힙니다.

## 개발자·보안팀을 위한 12대 실전 방어 및 포렌식 체크리스트

오늘 당장 워크스테이션과 팀 환경에 적용할 수 있는 12가지 점검 항목을 4단계로 압축했습니다.

*[그림] Umber Finch 사건 이후 개인 개발자와 사내 보안팀이 바로 적용할 수 있는 4단계 12대 방어·포렌식 체크리스트입니다.*

실제 터미널에서 `Umber-Finch-check`를 실행하거나 로컬 MCP·Electron 바이너리 상태를 안전하게 점검하려면 아래 명령을 순서대로 사용합니다. 스크립트를 실행하기 전에는 반드시 253줄 원문을 한 번 훑어보고, 결과를 외부에 공유할 때는 경로의 사용자명을 지우며 `umber-finch*.json` 원본 파일은 절대 첨부하지 마십시오.

```
# 1) 저장소 클론 후 253줄 원문 검토 및 단위 테스트 19건 검증
git clone https://github.com/LayoutXML/Umber-Finch-check.git /tmp/umber-finch-check
cd /tmp/umber-finch-check
python3 -m unittest -v

# 2) 읽기 전용 오프라인 포렌식 점검 (네트워크 호출 0건)
python3 umber_finch_check.py

# 3) macOS 설치 앱 서명·공증 및 로컬 무인증 MCP 리스닝 포트 병행 점검
codesign -dv --verbose=2 /Applications/Claude.app 2>&1 | grep -E 'Authority|Identifier|TeamIdentifier'
lsof -nP -iTCP -sTCP:LISTEN | grep -E 'node|python|uv|mcp|Claude'
```

## 종합 판단: 일회성 패치를 넘어 데스크톱 AI 신뢰 경계를 다시 세울 시점

`LayoutXML/Umber-Finch-check`(`6c4d2d0`)를 코드 레벨과 11종 모의 포렌식 시나리오로 검증한 결론은 분명합니다. **"외부 의존성 0, 네트워크 0, 읽기 전용 253줄, 시크릿 비노출 타임스탬프 필터, 로그 커버리지 대조군까지 갖춘 매우 모범적인 커뮤니티 긴급 포렌식 스크립트"**입니다. 2026년 12월 중순~말 사이 개인 계정으로 Claude Desktop을 사용했다면 `20.3155.2+`(Windows MSIX는 `20.9373.0+`)로 즉시 업데이트한 뒤 한 번 돌려 과거 실행 흔적(`IT RAN`·`ACTIVATED`·`STARTED`)을 점검해 볼 가치가 충분합니다.

다만 두 가지를 함께 기억해야 합니다. 첫째, 현재 커밋(`6c4d2d0`)에는 Windows MSIX `20.5529.0` 로그 누락(Issue #7), Windows `Claude-Data` 상위 폴더 오판(Issue #6), 로그 로테이션 시 미탐지 가능성, 그리고 `LICENSE` 파일 부재가 남아 있으므로 `NO TRACE FOUND`를 "100% 미실행 증명"으로 과신해서는 안 됩니다. 둘째, `umber-finch.bin` 하나가 지워졌다고 해서 Electron 기반 폐쇄형 AI 데스크톱 앱이 가진 **OS 사용자 전권 + 원격 Feature Flag + 동적 모듈 로딩 + 1P 텔레메트리 통합**이라는 구조적 특성이 바뀐 것은 아닙니다. 민감한 작업에는 브라우저 웹앱·전용 OS 계정·OS 아웃바운드 방화벽·MCP 5계층 통제를 기본값으로 두는 습관이야말로 다음 "Umber Finch"를 막는 가장 확실한 방어선입니다.

## 부록: 격리 검증 환경, 1차 출처 메타데이터 및 11종 시나리오 실측 데이터

|  |  |
| --- | --- |
| 검증 환경 | macOS arm64 (Apple M4 Pro), Python 3 (stdlib only), Fieldbook 저장소 밖 임시 격리 폴더(`/tmp/umber-finch-lab/`), 호스트 `~/Library/Application Support/Claude`·`~/Library/Logs/Claude`·`/Applications/Claude.app` 비접근 |
| 대상 저장소 | `LayoutXML/Umber-Finch-check` · 커밋 `6c4d2d0787fa95df8c93997ddabd0f9c2f96133f` (2026-12-29 02:07:52 UTC) · GitHub API 기준 스타 211 · 포크 7 · 오픈 이슈 7건 (#1~#7) · `LICENSE` 없음(`license: null`) |
| 코드·테스트 실측 | `umber_finch_check.py` 253줄(10,976 B) · `test_umber_finch_check.py` 147줄(6,926 B) · `README.md` 123줄(9,761 B) · 정적 토큰 스캔(`urllib`/`socket`/`subprocess`/`eval`/`exec` 모두 0, 읽기 전용 `open()` 3 + `gzip.open` 1) · `python3 -m unittest -v` **19/19 PASS (1.226 s)** |
| 모의 시나리오 11종 | S1 clean\_cov(Exit 1, 36.97 ms) · S2 vuln\_uncov(Exit 1, 31.35 ms) · S3 started(Exit 0, 31.79 ms) · S4 attest(Exit 0, 30.94 ms) · S5 gzip\_log(Exit 0, 31.39 ms) · S6 it\_ran(Exit 0, 31.26 ms) · S7 partly(Exit 1, 32.01 ms) · S8 broken(Exit 2, 31.35 ms) · S9 msix\_20.5529.0(Exit 1, 31.27 ms, 로그 누락 재현) · S10 win\_parent(Exit 1, 30.11 ms, 오판 통과 재현) · S11 fp\_guard(Exit 1, 30.23 ms) · 모의 시크릿 `stdout` 노출 **0 / 11건** |
| 160 MB `mmap` 벤치마크 | 7회 반복 `contains(path, b"umber-finch")`: 160 MB Clean 중앙값 **95.29 ms**(최소 90.39 · 최대 151.20 ms, 1.68 GB/s) · 160 MB Tail Hit 중앙값 **90.86 ms**(최소 90.49 · 최대 93.93 ms, 1.76 GB/s) |
| 1차 출처 대조 | [LiteLoaderCC/claude-risk-control-report](https://github.com/LiteLoaderCC/claude-risk-control-report)(`20.3155.2/verification.json` macOS `app.asar` 157,901,298 B · Win 155,520,904 B 바이트 0건), [B1anYu/claude-telemetry-audit](https://github.com/B1anYu/claude-telemetry-audit), [Addy Osmani 확인](https://x.com/addyosmani/status/2137276318526148657), [HN #51080837](https://news.ycombinator.com/item?id=51080837)(2,977점·784댓글), [de-claude.net](https://de-claude.net/)(`sitemap.xml` 892 URL·영문 뉴스 89편 대조) |

```
# 격리 환경 재현 명령 (호스트 개인 폴더 비접근)
git clone --depth 1 https://github.com/LayoutXML/Umber-Finch-check.git /tmp/umber-finch-lab/repo
cd /tmp/umber-finch-lab/repo
python3 -m unittest -v

# 가짜 아티팩트 디렉터리 지정 실행 예시
python3 umber_finch_check.py \
  --data-dir /tmp/umber-finch-lab/scenarios/S6_ran_report_accepted/data \
  --log-dir  /tmp/umber-finch-lab/scenarios/S6_ran_report_accepted/logs \
  --app      /tmp/umber-finch-lab/scenarios/S6_ran_report_accepted/app.asar
```
