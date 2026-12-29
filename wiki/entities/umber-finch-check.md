---
name: umber-finch-check
description: Claude Desktop에 탑재됐던 암호화 기기 진단·지문 수집 모듈(umber-finch.bin)의 로컬 실행 흔적을 오프라인·읽기 전용으로 점검하는 단일 Python 포렌식 스크립트(LayoutXML/Umber-Finch-check, commit 6c4d2d0). app.asar 바이너리, umber-finch[-2|-3].json 레코드, fcache 원격 스위치(4002574122), .log(.gz) 로그 커버리지 대조 구조, 11종 모의 시나리오 실측, Windows MSIX 20.5529.0 누락·Claude-Data 상위 폴더 오판 사각지대, 그리고 Electron 기반 AI 데스크톱 앱 5계층 통제가 필요할 때 읽는다.
aliases: ["Umber-Finch-check", "LayoutXML/Umber-Finch-check", "umber_finch_check.py", "umber-finch.bin", "Umber Finch", "Claude Desktop device check"]
metadata:
  type: tool
  repo: LayoutXML/Umber-Finch-check
  homepage: https://github.com/LayoutXML/Umber-Finch-check
  license: none
  tags: [AI, 에이전트 보안, 개인정보, 보안 감사, 데스크톱, 역공학]
  status: tried
  last_verified: 2026-12-29
  sources: [2026-12-29-umber-finch-check]
  goals: [agent-safety]
  use_when: "2026년 12월 15~27일 사이 개인 계정(Free·Pro·Max·Ultra)으로 Claude Desktop을 사용했고, 외부 네트워크 호출 없는 253줄 읽기 전용 Python 스크립트로 과거 Umber Finch 실행 단계(IT RAN·ACTIVATED·STARTED·NO TRACE)를 오프라인 점검하려 할 때."
  avoid_when: "로그가 회전됐거나 Windows MSIX 20.5529.0 환경의 NO TRACE FOUND 출력을 100% 미실행 법적 증명으로 쓰려 할 때, 전송된 보고서 본문 복원이 필요할 때, 또는 저자 라이선스 확인 없이 사내 도구로 포크·재배포하려 할 때."
  install_risk: low
  cost: "단일 Python 3.9+ 스크립트 253줄(10,976 B, 외부 의존성 0 · 네트워크 0) · unittest 19/19 PASS(1.226초) · 모의 시나리오 11종 30.1~37.0 ms(시크릿 유출 0건) · 160 MB 모의 app.asar mmap 스캔 중앙값 95.29 ms(1.68 GB/s)"
  evidence: one-run
---

## Current picture

- `LayoutXML/Umber-Finch-check`(커밋 `6c4d2d0`, 2026-12-29, 스타 211, 포크 7, 오픈 이슈 7, `license: null`)는 2026년 12월 15~27일 Claude Desktop 일부 빌드(`19.28495.x`, `19.39161.0~7`, `19.56994.x`, `20.3155.0~1` 및 Issue #7 Windows MSIX `20.5529.0`)에 탑재됐던 암호화 기기 진단 모듈(`resources/umber-finch.bin`)의 로컬 실행 흔적을 점검하는 253줄 단일 Python 3.9+ 오프라인 포렌식 스크립트다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 외부 의존성과 네트워크·셸 호출이 모두 0건이며 읽기 전용 `open()` 3곳과 `gzip.open` 1곳만 사용한다. `timestamps()`가 2023~2030년 구간의 epoch-ms(`1.7e12 < v < 1.9e12`)만 출력해 레코드 내부의 증명 키·계정 해시 노출을 차단한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 호스트 macOS 개인 폴더에 접근하지 않은 `/tmp/umber-finch-lab/` 격리 실측(1회): 내장 `unittest` 19/19 PASS(1.226s), 가짜 아티팩트 11종 시나리오(S1~S11) 전량 30.1~37.0 ms 완료 및 모의 시크릿 유출 0/11건, 160 MB 모의 `app.asar` `mmap.ACCESS_READ` 스캔 중앙값 95.29 ms(Clean, 1.68 GB/s) · 90.86 ms(Tail Hit, 1.76 GB/s). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 1차 출처 대조: LiteLoaderCC Windows `20.3155.1` 복호화(AES-256-GCM 4후보 블록 → 61,712 B WASM · 오프라인 153회 `ask` · 136필드 · 8,291 B 출력, 채팅 본문 미열람), Anthropic 공식 확인(12/15~27 개인 계정 10% 미만 부정사용 방지 테스트, 코드 범위 과도 인정, `20.3155.2` 바이트 0건 제거), `de-claude.net` 사이트맵 확인(AI 연구 제한 반발 허브, 영문 뉴스 89편 중 Umber Finch 전용 글 0편). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 주의: `6c4d2d0` 실측에서 Windows MSIX `20.5529.0` 로그 버전 누락(S9 · Issue #7), Windows `Claude-Data` 상위 폴더(`README.txt`만 존재)의 Exit 1 오판 통과(S10 · Issue #6), `umber-finch*.json` 원본 공유 시 키·계정 해시 유출 위험([[cautions-medium-3]] 590번)과 저장소 `LICENSE` 파일 부재([[cautions-low-3]] 591번)가 확인됐다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Claude Desktop 개인 계정 사용자의 1차 오프라인 포렌식 점검 도구로 권장한다: 253줄 원문을 5분 안에 전수 감사할 수 있고 네트워크 0·읽기 전용·시크릿 비노출 필터·로그 커버리지 대조군을 갖췄다(격리 모의 아티팩트 1회 실측). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- (판정) Windows MSIX `20.5529.0` 사용자와 사내 포크·재배포 목적에는 주의가 필요하다: `6c4d2d0`은 `20.5529.0` 로그를 누락하고 `Claude-Data` 상위 폴더 오판 버그와 `LICENSE` 부재가 남아 있으므로 `20.3155.2+`(MSIX `20.9373.0+`) 업데이트와 [[pipelock]]·[[mcp-server-security]] 5계층 통제를 병행해야 한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- (판정) install_risk low: 외부 패키지 설치·파일 쓰기·네트워크 연결이 전혀 없다. 단, 결과 공유 시 OS 사용자명 마스킹과 `umber-finch*.json` 원본 비업로드, Windows 사각지대([[cautions-medium-3]] 590번) 및 라이선스 부재([[cautions-low-3]] 591번)를 확인한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## What it is

- **4종 아티팩트 읽기 전용 스캔:** 설치 `app.asar`(`mmap.ACCESS_READ`로 `b"umber-finch"` 검색), 상태 레코드 3종(`umber-finch.json` 시작 · `umber-finch-2.json` macOS 증명 · `umber-finch-3.json` 보고 수락), 원격 스위치 캐시 `fcache`(8B 매직 헤더 `CLF\x03\x00\x9a\xb7\xe2` + `gzip` + JSON `features["4002574122"].on`, 참고용이며 판정 제외), 재귀 로그 `*.log*`(`.gz` 자동 해제)를 대조한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- **`verdict()` 7분기 판정과 로그 커버리지:** Exit 0(`IT RAN` / `IT WAS ACTIVATED` / `IT STARTED`), Exit 2(`UNCLEAR` 손상 JSON / `COULD NOT CHECK` 폴더 불가), Exit 1(`NO TRACE FOUND` — 전체 커버·부분 커버·근거 부족 3등급)으로 나누며, 영향 버전 기간 내 타 헬퍼 `worker forked`(`OTHER_FORK`) 존재 여부로 로깅 정상 작동을 교차 검증한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- **Electron AI 앱 5계층 통제 연결:** 브라우저 웹앱 우선, 전용 OS 계정/VM, OS 아웃바운드 방화벽 + [[pipelock]], [[mcp-server-security]] 5계층, `codesign`/`ElectronAsarIntegrity` 감시, 사후 포렌식 5계층과 12대 체크리스트로 확장한다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## How to run

- 격리 단위 테스트 및 점검: `git clone https://github.com/LayoutXML/Umber-Finch-check.git /tmp/umber-finch-check && cd /tmp/umber-finch-check && python3 -m unittest -v && python3 umber_finch_check.py` [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 가짜 아티팩트 격리 실행(호스트 비접근): `python3 umber_finch_check.py --data-dir <mock_data> --log-dir <mock_logs> --app <mock_asar>` [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## Observed results

- 코드·단위 테스트(1회, Apple M4 Pro): `umber_finch_check.py` 253줄(10,976 B), `test_umber_finch_check.py` 147줄(6,926 B), `README.md` 123줄(9,761 B), `python3 -m unittest -v` 19/19 PASS(1.226s). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 가짜 아티팩트 11종 실측(1회, S1~S11): S1 clean_cov(Exit 1, 36.97ms), S2 vuln_uncov(Exit 1, 31.35ms), S3 started(Exit 0, 31.79ms), S4 attest(Exit 0, 30.94ms), S5 gzip_log(Exit 0, 31.39ms), S6 it_ran(Exit 0, 31.26ms, `app.asar` clean·`fcache` off 상태에서도 과거 실행 포착), S7 partly(Exit 1, 32.01ms), S8 broken(Exit 2, 31.35ms), S9 msix_20.5529.0(Exit 1, 31.27ms, 로그 누락 재현), S10 win_parent(Exit 1, 30.11ms, 오판 통과 재현), S11 fp_guard(Exit 1, 30.23ms); 모의 시크릿 `stdout` 유출 0/11건. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 160 MB 모의 `app.asar` `mmap` 벤치마크(7회 반복, Apple M4 Pro): Clean 중앙값 95.29 ms(90.39~151.20 ms, 1.68 GB/s), Tail Hit 중앙값 90.86 ms(90.49~93.93 ms, 1.76 GB/s). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## Limits and gotchas

- `VERSION` 정규식(`(?:19\.(?:28495|39161|56994)|20\.3155)\.\d+`)과 `AFFECTED` 집합이 Windows MSIX `20.5529.0`(실제 `umber-finch.bin` 255,597 B 탑재, Issue #7)을 누락한다([[cautions-medium-3]] 590번). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- Windows `Claude-Data` 상위 폴더에 `README.txt`와 하위 프로필 폴더만 있을 때 `readable = True`로 판정해 Exit 2 대신 Exit 1(`NO TRACE FOUND`)을 반환한다(Issue #6, [[cautions-medium-3]] 590번). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 레코드·로그 규칙이 macOS 6개 빌드(`19.28495.1`~`20.3155.1`) 코드 분석 기반이라 Windows·Linux 실기 `IT RAN` 검증이 미완이며, 로그 로테이션·선택적 레코드 미생성·보고서 본문 비복원 한계가 있다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- 저장소 루트에 `LICENSE` 파일이 없어(`license: null`) 재배포 전 저자 확인이 필요하다([[cautions-low-3]] 591번). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## Security and privacy

- 스크립트 자체는 stdlib 전용·네트워크 0·읽기 전용이며 `timestamps()`가 키·계정 해시 문자열 출력을 차단한다. 다만 출력 경로에 OS 사용자명이 포함되므로 외부 공유 전 마스킹해야 하며, `umber-finch*.json` 원본 파일은 절대 업로드하지 않는다([[cautions-medium-3]] 590번). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- Claude Desktop `20.3155.2`에서 `umber-finch.bin`은 제거됐으나, B1anYu 감사에서 확인된 macOS `IOPlatformUUID` `machine_id`와 1P 오류 엔드포인트(`claude.ai/api/landfill/desktop/v1`) 등 일반 텔레메트리 구조는 별개 사안이다. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## Use cases

- Claude Desktop 업데이트(`20.3155.2+` / MSIX `20.9373.0+`) 후 과거 Umber Finch 실행 흔적 오프라인 점검(직접 실행). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- `--data-dir`·`--log-dir`·`--app` 플래그를 활용한 모의 아티팩트 기반 포렌식 회귀 검증(직접 실행). [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]
- (아이디어) MDM/EDR에서 `ElectronAsarIntegrity` 해시 및 신규 `.bin`/`.node` 모듈 추가 알림과 연계한 데스크톱 AI 거버넌스. [source: 2026-12-29-umber-finch-check | as-of: 2026-12-29]

## Related

- [[pipelock]] — Electron AI 앱과 MCP 서버의 출구 트래픽·DLP·SSRF·세션 taint 통제 층(macOS 프록시 우회 한계 보완 대상).
- [[mcp-server-security]] — 로컬 HTTP 바인딩 노출(`UI-TARS-desktop`)과 클라우드 템플릿 인젝션(`AWS Serverless MCP`) 5계층 방어 연계.
- [[opensky]] — Electron 기반 데스크톱 AI 앱의 macOS 화면 기록·손쉬운 사용 영구 권한 및 Developer ID 서명·공증 비교 대상.
- [[demolab]] — 본 분석의 1차 출처·소스 해부·격리 실측·2배율 시각 QA 방법론 출처.
