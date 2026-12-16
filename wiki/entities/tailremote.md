---
name: tailremote
description: TailRemote(LewisOrton/tailremote). 맥·윈도우·리눅스 화면을 Tailscale Serve(:7443)나 LAN 안의 브라우저로 WebRTC P2P로 보내는 0.5MB 안팎의 원격 데스크톱 호스트와 CLI·에이전트용 SKILL.md. 설치·실행 없이 소스(main 4c511b3)와 v2.1.0 릴리스 파일로 "내 맥에 깔아도 되나"를 점검한 노드라, 누가 접속할 수 있는지(tailnet 무인증), LAN 모드, root helper, 출처 증명, 벤치마크 읽는 법, RustDesk·Moonlight·Parsec과의 접속 확인 차이를 볼 때 읽는다.
aliases: ["TailRemote", "tailremote", "LewisOrton/tailremote", "TailRTC", "TailHTTP", "tailremote CLI", "tailremote SKILL.md", "Direct Network", "Remote Unlock", "com.reddawn.tailremote", "테일리모트", "테일리모트 원격 데스크톱"]
metadata:
  type: tool
  repo: LewisOrton/tailremote
  homepage: https://tailremote.com
  license: AGPL-3.0
  tags: [AI, 보안 감사, 에이전트 스킬, 성능, 문서 정리, 원격 데스크톱, Tailscale, WebRTC]
  status: reference-only
  last_verified: 2026-12-16
  sources: [2026-12-16-tailremote]
  goals: []
  use_when: "(문서 기준) 혼자 쓰는 tailnet에 내 기기만 있고, Tailscale grant로 `tcp:7443`·`udp:*`를 `autogroup:self`로 좁힐 수 있는 개인 맥을 밖에서 볼 때. 업체 서버·계정 없이 브라우저로 붙고 싶을 때."
  avoid_when: "(문서 기준) Tailscale 정책이 기본(모두 허용)이거나 다른 멤버·태그 기기·공유받은 사람이 있는 tailnet, 관리받는 업무용 기기, 출처 증명(attestation)을 요구하는 환경, 비밀번호·PIN 같은 앱 쪽 접속 확인이 필요한 경우."
  install_risk: high
  cost: "미측정(설치·실행하지 않음). v2.1.0 앱 실행 파일 1,303,088바이트(arm64), 레포 파일 450개 8.6MB"
  evidence: docs-only
---

## Current picture

- TailRemote는 맥에 깔린 호스트가 ScreenCaptureKit·VideoToolbox HEVC로 화면을 잡아 WebRTC로 브라우저에 보내는 원격 데스크톱 호스트이고, 보는 쪽은 같은 tailnet 기기에서 `https://<기기 이름>.ts.net:7443`을 열면 된다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 이 노드는 설치·실행·빌드 없이 소스 main 4c511b3과 v2.1.0 릴리스 파일(격리 폴더, 열지 않음)만 읽은 결과다. "의심" 표시는 코드로 읽은 가능성이고 재현한 취약점이 아니다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 열 가지 점검 결과는 확인됨 4(root helper, 서명과 macOS 권한, 밖으로 나가는 연결, 라이선스), 우려 4(접속 확인, LAN·VPN 모드, 파일·클립보드, 공급망), 모름 2(인증 전 C 코드, 공개 보안 논의)다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 가장 큰 주의점: tailnet에서 7443에 닿는 기기는 비밀번호·PIN·기기 승인 없이 화면 세션을 연다. 사람을 가리는 일은 전적으로 Tailscale 정책 몫이다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- v2.0.0·v2.1.0은 publish 잡이 건너뛰어져 개발자가 손으로 올렸고 `gh attestation verify`가 404다. macOS 파일은 CI 아티팩트와 바이트까지 같았다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

다른 섹션: Verdict, What it is, How it was checked, Access model, Release integrity, Security and privacy, Benchmarks, Compared, Hardening if installing, Use cases, Related.

## Verdict

- (판정) 판정은 watch(지금은 기다려 보세요). 코드 품질은 단정했지만 앱 안에 접속 확인이 없고, 최근 릴리스에 출처 증명이 없으며, 2주 된 1인 프로젝트다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (판정) install_risk high: 처음 실행하면 묻지 않고 로그인 항목에 등록되고(`App.swift:69`), `tailscale serve --bg --https=7443`을 스스로 실행해 Tailscale 설정을 바꾸며(`TSAccess.swift:286`), tailnet 전체에 화면 접근이 기본으로 열린다. cautions 265~271번. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (판정) 꼭 써야 한다면 개인 맥에서 Tailscale grant로 내 기기만 열고, LAN 모드와 잠금 해제 helper는 끄고, 버전마다 해시·TeamIdentifier `SM85ZMALZ9`를 확인한다. 관리받는 업무용 기기라면 조직 정책부터 확인한다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (판정) 다시 볼 조건: 출처 증명이 다시 붙고, 접속 확인이나 세션 목록(이슈 #81) 같은 장치가 생기고, 외부 검토가 쌓일 때. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## What it is

- 웹 서버 TailHTTP는 Network.framework 위 Swift, WebRTC 스택 TailRTC는 libwebrtc 대신 C11로 새로 쓴 것(STUN·ICE, DTLS-SRTP, SCTP 데이터 채널)이다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 암호 처리는 mbedTLS 3.6.4 최소 빌드에 AES·SHA·타원곡선 연산을 애플 CommonCrypto로 넘기는 1,072줄 접착 코드 `apple_alt.c`를 붙였다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 브라우저 뷰어는 `iceServers: []`로 STUN·TURN을 쓰지 않는다(`web/session.js:358`). 중계 서버가 없어 영상은 tailnet이나 LAN 안에서만 오간다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 기능: 가상 디스플레이, 잠금 화면 원격 해제(root helper), 파일 끌어 놓기, 클립보드 동기화, 다른 기기 깨우기, `tailremote` CLI(`start`, `status`, `wake`, `display add`, `stop`), 에이전트용 SKILL.md. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 2026-12-16 기준 별 7,325, 포크 599, 레포 생성 2026-12-02, AGPL-3.0. 공개 이력은 2026-12-07 "TailRemote v1.0.0" 커밋에서 시작하고 12-15까지 9일 동안 커밋 212개(하루 최대 49개), 작성자는 한 사람, 서명된 커밋 없음, 릴리스 9개. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## How it was checked

- 소스는 전체 이력까지 클론해 읽기만 했다. 경로를 따로 적지 않은 Swift 파일은 `macos/Sources/TailRemote/` 아래다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 릴리스 파일은 v2.1.0 macOS zip·dmg·tar.xz를 GitHub 릴리스와 R2 미러(`dl.tailremote.com`)에서 받아 해시, `gh attestation verify`, `codesign -dvvv --entitlements -`, `spctl -a -vvv -t exec`(평가만), `otool -L`, `plutil -p`, `strings`로만 봤다. 앱은 열지 않았고 quarantine 속성도 지우지 않았으며 dmg는 마운트하지 않았다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 돌리지 않은 것: `macos/install.sh`, 빌드, 레포 테스트·벤치마크, 원격 SKILL.md를 에이전트에게 읽히기, Tailscale 설정·macOS 권한 변경, 퍼저·하네스. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Access model

- 기본 서버는 127.0.0.1:17581에만 열리고, Tailscale Serve가 `:7443` HTTPS를 받아 넘긴다. `tailscale-funnel-request` 헤더가 있으면 403이라 Funnel(인터넷 공개) 경유는 막힌다(`Server.swift:260-263`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- Host가 `<기기>.ts.net:7443`이고 `X-Forwarded-For`가 있으면 원격 요청이고, clientIP는 그 헤더의 마지막 값이다(`Server.swift:265-273`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 화면 세션 `/api/offer`는 clientIP가 `tailscale status`의 Peer 목록에 있는지만 본다(`HostController.swift:286-290`, `TSAccess.swift:198`). 비밀번호·PIN·호스트 쪽 승인 없음. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- Serve가 붙이는 `Tailscale-User-Login` 같은 신원 헤더를 읽는 코드가 없다. 정책을 쓰지 않은 tailnet은 기본 모두 허용이라 다른 멤버, 태그 기기, 공유받은 사람도 7443에 닿을 수 있다(Tailscale 문서 기준). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 비밀번호 요청 이슈 #80은 "Tailscale Serve authenticates through your tailnet automatically"라는 답과 함께 not planned로 닫혔다. 접속자 목록·개별 끊기 요청 #81은 열려 있고, 접속 수는 메뉴를 열어야 보인다(`App.swift:298`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 세션 없이 Serve 관문만 넘으면 닿는 API: `GET /api/clipboard`(`HostController.swift:388`), 파일 업로드(`Server.swift:561`), 깨우기(`HostController.swift:180`), 받아 둔 업데이트 설치(`HostController.swift:223`). GET에는 Origin 검사도 없다(`Server.swift:571`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (의심) Host `127.0.0.1:17581`이고 `X-Forwarded-For`가 없으면 "local"이고 비밀값 확인이 없다(`Server.swift:265`). local `/api/status`에는 LAN 토큰이 들고(`HostController.swift:171`) `/api/direct`로 LAN 모드를 켤 수 있으며(`HostController.swift:229`), CLI도 Origin 헤더만 붙여 같은 길을 쓴다(`CLI.swift:623`). 같은 맥의 다른 프로세스·사용자가 TailRemote의 화면 기록·손쉬운 사용 권한을 빌릴 수 있다고 읽힌다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- LAN·VPN(Direct Network) 모드는 기본 꺼짐이고, 켜면 0.0.0.0:7444 평문 HTTP다(`Server.swift:209`). 토큰은 `SecRandomCopyBytes` 16바이트(반환값 무시, `DirectNetwork.swift:31-35`), 상수 시간 비교(`DirectNetwork.swift:37-46`), IP마다 60초 5번 실패 제한(`Server.swift:89-90`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- LAN 모드 쿠키 `tr_direct`의 값이 토큰 그 자체이고 Secure 표시가 없다(`HttpOnly; SameSite=Lax; Path=/`, `Server.swift:419-421`). 토큰은 `~/Library/Application Support/TailRemote/settings.json`에 평문 저장(`DirectNetwork.swift:227`). SECURITY.md:8의 "optional TLS"는 낡은 문구(이슈 #61, dev에서 고침). [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Release integrity

- v2.1.0 SHA256SUMS.txt와 받은 zip·tar.xz·dmg 해시가 맞았고, GitHub 릴리스와 R2 미러(latest 포함)가 바이트까지 같았다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- `gh attestation verify`는 zip·dmg·SHA256SUMS.txt 모두 `HTTP 404`. 출처 증명은 publish 잡에서 만드는데(`release.yml:427-433`) v2.1.0 실행 49397870921과 v2.0.0 실행 48918735719에서 Windows SignPath 서명 실패로 publish 잡이 건너뛰어졌고 두 릴리스는 개발자가 손으로 올렸다. v1.2.2는 github-actions[bot]이 만들었다. SECURITY.md의 "GitHub build provenance attestations"와 어긋난다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 같은 실행의 build-macos 아티팩트 macos-arm64(커밋 468951d)의 파일 세 개가 릴리스 파일과 바이트까지 같았다. 태그 v2.1.0(b553371)은 468951d에서 CHANGELOG 한 줄만 다르다. 아티팩트는 2027-03-14 만료. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 서명: Developer ID Application: Red Dawn Digital LLC (SM85ZMALZ9), flags=0x10000(runtime), Notarization Ticket=stapled, entitlements 없음, `spctl` "accepted, source=Notarized Developer ID", `otool -L`은 시스템 프레임워크뿐, 실행 파일 arm64 1,303,088바이트. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 릴리스 워크플로는 서명·공증 비밀값이 없으면 그 단계를 건너뛰고 계속 간다(`release.yml:86-88`, `release.yml:108-110`, 이슈 #62, v2.2에서 고친다는 답). macOS 잡의 `brew install esbuild xz`는 버전 고정이 없다(`release.yml:128`). 액션은 SHA 고정. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- Windows v2.0.0은 친구에게 빌린 EV 인증서로 서명했다고 개발자가 이슈 #31에서 밝혔고 SignPath로 옮기는 중이다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Security and privacy

- 밖으로 나가는 연결은 업데이트 매니페스트 `https://updates.tailremote.com/latest.json` 하나로, 시작 6초 뒤와 하루 한 번 확인한다(`Updater.swift:10`, `Updater.swift:103-113`). 바이너리 문자열의 다른 주소는 문서·안내 링크와 RTP 헤더 확장 이름이다. 분석·크래시 수집 흔적 없음("sEntry" 2건은 `webkitGetAsEntry`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 업데이터는 자동 설치하지 않고, 설치 때 매니페스트 SHA-256, `codesign --verify --deep --strict`, Team ID 일치를 확인한다(`Updater.swift:494-602`). Team ID 비교는 설치된 앱에 진짜 Team ID가 있을 때만 한다(`Updater.swift:582-583`). 이슈 #27: Homebrew 심볼릭 링크로 띄운 뒤 업데이트하면 `/opt/homebrew/bin`이 지워진 버그(v2.1.0에서 고침). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- root helper(원격 잠금 해제)는 같은 바이너리를 `--daemon`으로 LaunchDaemon 등록(RunAtLoad·KeepAlive), 설정에서 켤 때만(`HubViewModel.swift:505`). 소켓 `/var/run/tailremote/input.sock`은 0666이지만 `LOCAL_PEERTOKEN` audit token으로 호출자 코드 서명이 자기 지정 요구 사항과 맞는지 확인한다(`Platform/PrivilegedInputDaemon.swift:322`, `:355-367`). 비밀번호 저장 코드 없음. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- helper가 믿는 대상은 "서명이 맞는 TailRemote"라, helper를 켜면 TailRemote를 원격 조종하는 사람이 잠금 화면에도 키를 넣을 수 있다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 파일 업로드 경로 검사: `..`·`.`·빈 조각·콜론·역슬래시·제어 문자 거부, 깊이 32, 길이 1,024(`Platform/PlatformTransfer.swift:102-127`), `O_EXCL`로 덮어쓰기 없음(`PlatformTransfer.swift:620`). 클립보드 텍스트 2MB 제한, 업로드 전체 크기 제한은 찾지 못함. 세션 중 0.5초마다 클립보드 동기화(`PlatformTransfer.swift:47-59`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 인증 전 C 코드: STUN 속성 길이 검사(`tailrtc/src/ice_stun.c:391-393`), USERNAME·MESSAGE-INTEGRITY 필수(`ice_stun.c:485`), DTLS 지문 불일치 시 실패(`tailrtc/src/dtls.c:499`), CI ASan·UBSan(`ci-checks.yml:47-73`). 네트워크 파서 퍼저(`LLVMFuzzerTestOneInput`) 0건, "fuzz"는 UI 스모크 테스트뿐. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- mbedTLS 3.6.4 고정(`tailrtc/scripts/build_mbedtls_min.sh:9,12`). 같은 3.6 LTS 최신은 3.6.8(2026-11-16)이고 3.6.5~3.6.8에 DTLS·X.509·ECDH 관련을 포함한 보안 공지가 있다. 재협상 기능은 켜져 있지 않다. 웹 응답에 CSP 없음(X-Frame-Options DENY, nosniff는 있음). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- SKILL.md: 원격 `https://tailremote.com/SKILL.md`가 레포 파일과 같았고(sha256 97ce0d50…), 9일 동안 14번 바뀌었다. 공유기 UPnP·IPv6, 방화벽·VPN 경로 변경을 돕게 하며 "개인·가정 네트워크에서만, 묻고 하나씩"이라는 안전 문구가 있다(`SKILL.md:55`). [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- GitHub Security Advisories 공개 0건, CVE 없음, HN·Reddit 보안 토론 못 찾음. 외부 PR은 `close-prs.yml`이 자동으로 닫는다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Benchmarks

- 9개 앱 비교는 개발자 측정, 측정 레포 LewisOrton/remote-desktop-benchmark는 2026-12-13 생성, 도쿄→벨기에 Windows 호스트 왕복 240ms·1440p60 한 경로이고 입력 지연은 재지 않는다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- TailRTC 대 libwebrtc는 Apple M3 Pro에서 같은 libwebrtc 수신기로 잰 엔진 비교(예: 1440p120 HEVC 정상 상태 p99 11.7ms 대 87.3ms, README 주장). README의 "1440p60 H.264 Clean LAN 60.0fps 대 0.5fps(120배)" 줄은 `tailrtc/README.md`의 자세한 표에서 찾지 못했다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- "0.49 MB 대 12.1 MiB"는 압축된 서명 dmg와 압축하지 않은 WebRTC.framework 비교이고, v2.1.0 앱 실행 파일은 1,303,088바이트다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Compared

- 처음 접속할 때 확인: TailRemote 없음(tailnet 접근이 곧 허락, LAN은 토큰), [[rustdesk]] 일회용·고정 비밀번호, [[moonlight]] + Sunshine 처음 짝지을 때 PIN(Sunshine 웹 UI는 관리자 계정), [[parsec]] 계정 로그인·MFA. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 스트림 암호화: TailRemote WebRTC DTLS-SRTP(Tailscale 모드는 WireGuard 위), RustDesk NaCl 종단 간, Sunshine 기본값은 LAN 암호화 끔(`lan_encryption_mode` 0)·WAN은 클라이언트가 지원하면 켬(1), Parsec 256비트 AES 종단 간·웹 세션 DTLS. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 연결 경로: TailRemote P2P 중계 없음, RustDesk 직접 연결이 안 되면 중계 서버(hbbr, 자체 호스팅 가능), Moonlight LAN·VPN 직접, Parsec P2P·팀 요금제 중계 선택. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Hardening if installing

- Tailscale grant 예(문서 문법으로 쓴 것, 저장해 보지 않음): `{"src": ["autogroup:member"], "dst": ["autogroup:self"], "ip": ["tcp:7443", "udp:*"]}`. 기본 "모두 허용" 규칙이 남아 있으면 소용없고, 이 맥을 공유(Share)하지 않는다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- LAN·VPN 모드는 끈 채로 두고, 켰다면 끌 때 토큰을 다시 만든다(이슈 #6). 잠금 해제 helper는 켜지 않는다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 버전마다 `grep arm64 SHA256SUMS.txt | shasum -a 256 -c -`, `codesign -dvvv TailRemote.app`(TeamIdentifier `SM85ZMALZ9`), `spctl -a -vvv -t exec TailRemote.app`, `gh attestation verify`(v2.1.0은 404)를 확인한다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 에이전트에게는 태그에 고정한 SKILL.md(예: `https://raw.githubusercontent.com/LewisOrton/tailremote/v2.1.0/SKILL.md`)를 읽어 본 뒤 주고, 공유기·방화벽 변경은 직접 승인한다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- 지울 때 `tailscale serve status`로 남은 7443 설정을 보고 `tailscale serve --https=7443 off`로 내린다. 코드에서 Serve 설정을 지우는 부분은 찾지 못했다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Use cases

- (아이디어) 혼자 쓰는 tailnet에서 집에 둔 개인 맥을 밖에서 볼 때: grant로 내 기기만 열고 helper·LAN 모드를 끈 채 필요할 때만 켠다. 속도는 직접 재야 안다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (아이디어) 원격 접속 도구를 고르기 전 점검표: 누가 접속하나, 인증 전 파서, 특권 helper가 믿는 대상, 출처 증명. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (아이디어) WebRTC 내부 공부: TailRTC는 STUN·DTLS·SCTP를 작은 C 코드로 구현해 읽기 좋다. 운영에 쓰려면 퍼저부터, AGPL-3.0. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
- (아이디어) 에이전트에게 `tailremote status`(주소·디스플레이·권한·세션)를 읽게 해 원격 맥 상태를 묻는다. 네트워크 설정 변경은 맡기지 않는다. [source: 2026-12-16-tailremote | as-of: 2026-12-16]

## Related

- 같은 화면 기록·손쉬운 사용 권한으로 맥을 다루는 다른 도구: [[skydive]]. 버전 고정 없이 받아 쓰는 스킬 패턴: [[cautions-patterns]], [[agent-skills]]. 주의점: [[cautions-medium-2]] 265~271번. [source: 2026-12-16-tailremote | as-of: 2026-12-16]
