---
name: 2026-12-16-tailremote
description: "원문 글: TailRemote 정적 보안 분석, 무인증 tailnet 접속과 출처 증명 누락. 맥 화면을 Tailscale 네트워크 안의 브라우저로 보내는 0.5MB 원격 데스크톱 호스트입니다. 설치하지 않고 소스 코드와 배포 파일로 접속 통제와 공급망 안전성을 점검했습니다."
metadata:
  type: "article"
  title: "TailRemote 정적 보안 분석, 무인증 tailnet 접속과 출처 증명 누락"
  date: "2026-12-16"
  repo: "LewisOrton/tailremote"
  tags: ["AI", "보안 감사", "에이전트 스킬", "성능", "문서 정리"]
  reading_minutes: 42
  byline: "github.com/LewisOrton/tailremote 읽는 데 42분 v2.1.0 릴리스, main 4c511b3"
  human_page: "../../site/2026-12-16-tailremote.html"
---

# TailRemote 정적 보안 분석, 무인증 tailnet 접속과 출처 증명 누락

맥 화면을 Tailscale 네트워크 안의 브라우저로 보내는 0.5MB 원격 데스크톱 호스트입니다. 설치하지 않고 소스 코드와 배포 파일로 접속 통제와 공급망 안전성을 점검했습니다.

## 요약

맥 화면을 Tailscale 네트워크 안의 브라우저로 전송하는 0.5MB 크기의 원격 데스크톱 호스트입니다. 설치나 실행 없이 소스 코드와 릴리스 아티팩트로 접속 통제와 외부 연결을 점검했습니다.

**판정: 인증 보강과 출처 증명 복구 전까지 관찰 필요** 코드 서명과 업데이트 검증, root helper 호출자 확인, 외부 연결 제한은 단정합니다. 그러나 tailnet에서 7443 포트에 도달하면 비밀번호 없이 화면 제어권을 얻고 v2.1.0에는 출처 증명(attestation)이 빠져 있습니다. 개인 맥에서 쓸 때는 Tailscale 정책으로 본인 기기만 허용하고, 업무용 기기라면 조직 보안 규정부터 확인해야 합니다(정적 분석 기준).

### 브라우저에서 호스트 맥까지의 접속 경로

1. **브라우저 접속**: tailnet 내부 기기에서 `https://<기기>.ts.net:7443` 주소를 엽니다.
2. **Tailscale Serve**: HTTPS 요청을 `127.0.0.1:17581`로 전달하면서 발신 기기의 IP 헤더를 덧붙입니다.
3. **TailHTTP**: 발신 IP가 `tailscale status`의 Peer 목록에 있으면 별도 비밀번호 확인 없이 세션을 엽니다.
4. **TailRTC**: 화면 영상과 입력 신호를 중계 서버 없이 P2P UDP로 직접 주고받습니다.

### 설치하지 않고 소스 코드와 릴리스 서명만으로 열 가지 항목을 점검했습니다

TailRemote는 공개 2주 만에 스타 7,325개를 기록한 원격 데스크톱 호스트입니다. 속도 벤치마크와 에이전트용 SKILL.md로 주목받았으나, 원격 데스크톱은 화면과 키보드 권한을 통째로 다루므로 속도보다 접속 통제 경계를 먼저 확인해야 합니다.

앱과 CLI, 설치 스크립트는 실행하지 않았습니다. 소스 코드(main `4c511b3`)를 정적 분석하고 v2.1.0 릴리스 파일은 격리 폴더에 내려받아 해시, 서명, 문자열만 대조했습니다. 본문에서 의심으로 표기한 항목은 코드상 가능성일 뿐 실제 실행으로 재현한 취약점은 아닙니다.

*[그림] 공식 아키텍처 도식입니다. 시그널링은 7443 포트 HTTPS, 영상과 입력은 P2P UDP로 전달됩니다.*

### tailnet 내부에서 7443 포트에 닿으면 비밀번호 없이 화면과 클립보드가 열립니다

호스트는 Tailscale Serve가 전달한 `X-Forwarded-For` IP가 Peer 목록에 있는지만 검사합니다. 별도 PIN이나 기기 승인 절차가 없고 Serve가 붙이는 사용자 신원 헤더도 읽지 않습니다. 기본 정책(모두 허용) 상태인 tailnet에서는 다른 구성원, 태그 서버, 공유받은 외부 사용자도 접근할 수 있습니다.

세션을 열지 않고도 `GET /api/clipboard`로 클립보드를 읽거나 파일을 업로드하는 경로가 열려 있으며 개별 접속자를 확인해 끊는 기능도 아직 없습니다. 개발자는 Tailscale Serve가 인증을 담당한다는 이유로 비밀번호 추가 요청 이슈를 닫았으나, 1인 전용 tailnet이라는 전제가 어긋나면 앱 내부 방어선이 없습니다.

*[그림] 소스 코드를 읽고 정리한 네 갈래 접속 경로입니다(정적 분석 기준).*

동일 맥의 다른 프로세스가 Host 헤더만 맞춰 로컬 요청으로 위장하고 LAN 모드 토큰을 조회할 가능성도 코드에서 확인됩니다. LAN 및 VPN 모드는 `0.0.0.0:7444` 평문 HTTP에서 쿠키로 128비트 토큰을 주고받으므로 같은 무선 네트워크에서 스니핑될 위험이 있습니다.

### root helper 서명 검증과 단일 업데이트 연결 구성은 단정합니다

잠금 화면 입력을 담당하는 root 권한 helper는 연결 프로세스의 코드 서명을 audit token으로 검증하며 맥 비밀번호를 저장하지 않고 기본 비활성화돼 있습니다. 파일 업로드 역시 `..` 경로 탈출과 제어 문자를 차단하고 기존 파일 덮어쓰기를 막습니다.

외부로 나가는 연결은 업데이트 매니페스트 확인 1곳뿐이었습니다. 업데이터는 SHA-256, 코드 서명, Team ID를 모두 검증한 뒤 설치하며 텔레메트리나 크래시 수집 코드는 없었습니다. 다만 첫 실행 시 로그인 항목에 자동 등록돼 재부팅 후에도 상시 대기합니다.

- 1 곳: 외부로 나가는 네트워크 주소 (업데이트 매니페스트 확인)
- 128 비트: LAN 모드 토큰 엔트로피, IP당 60초 내 5회 실패 시 차단
- 0 개: hardened runtime 보호를 완화하는 예외 entitlements 수

### macOS 릴리스 파일은 CI 아티팩트와 일치했으나 출처 증명이 빠져 있습니다

GitHub 릴리스와 R2 미러의 zip, dmg 해시는 SHA256SUMS.txt와 일치했고 Developer ID 서명과 공증, hardened runtime도 정상 통과했습니다. 그러나 Windows 서명 실패로 publish 잡이 건너뛰어지고 수동 업로드가 이뤄지면서 `gh attestation verify` 검증은 404를 반환했습니다.

동일 워크플로 실행의 CI 빌드 아티팩트를 대조한 결과 릴리스 파일과 바이트 단위로 일치했습니다. 다만 CI 아티팩트 대조는 만료일인 2027-03-14까지만 가능하며, 워크플로 코드상 서명 비밀값 부재 시 서명 단계를 생략할 수 있어 버전마다 서명을 직접 확인해야 합니다.

*[그림] GitHub Actions 이력과 해시 대조로 확인한 v2.1.0 macOS 파일 출처입니다.*

*[그림] 격리 폴더에서 앱을 실행하지 않고 추출한 코드 서명과 spctl 검증 결과입니다.*

Windows 빌드의 경우 v2.0.0에서 외부 지인의 EV 인증서를 빌려 서명했다고 개발자가 이슈에서 밝혔으며 현재 SignPath 전환이 진행 중입니다.

### 자체 구현 C WebRTC 파서의 퍼저 부재와 10개 항목 종합 판정

libwebrtc 대신 직접 작성한 C11 WebRTC 스택은 STUN 길이 검증과 DTLS 인증서 지문 대조를 갖췄으나 네트워크 파서 퍼저가 없고 mbedTLS 버전이 3.6.4(동일 LTS 최신은 3.6.8)에 고정돼 있습니다.

저장소는 공개 2주 차 1인 프로젝트로 9일간 커밋 212개가 반영됐고 외부 PR은 자동 종료됩니다. 원격 SKILL.md는 9일 동안 14회 변경됐으며 공유기와 방화벽 설정 변경 지침까지 담고 있습니다.

10개 점검 항목 중 확인 완료 4건, 우려 4건, 미확인 2건으로 집계됐습니다. 접속 통제, LAN 평문 모드, 무세션 클립보드 및 업로드, 공급망 증명이 우려 항목이며 인증 전 C 파서와 외부 보안 감사는 미확인 영역입니다.

*[그림] 10개 보안 점검 항목의 판정 결과와 코드 근거 요약입니다(확인 완료 4, 우려 4, 미확인 2).*

### 개인 맥에 설치할 때 적용해야 할 Tailscale 정책과 잠금 설정

앱 내부 비밀번호가 없으므로 Tailscale 접근 정책으로 접속 주체를 제한해야 합니다. 웹 UI용 `tcp:7443`과 영상 스트림용 `udp:*`를 본인 계정 기기(`autogroup:self`) 간에만 허용하는 grant 규칙을 두고 기존의 전체 허용 규칙을 먼저 좁혀야 실제로 차단됩니다.

아래 정책 예시는 Tailscale 공식 문법 기준으로 작성한 구성이며 직접 적용 시험은 하지 않았으므로 저장 후 타 기기 차단 여부를 검증해야 합니다. 기기 공유(Share) 기능도 사용하지 않는 편이 안전합니다.

1. **접근 정책 제한**: 7443 포트와 UDP를 `autogroup:self` 기기로만 좁힙니다.
2. **LAN 모드 비활성화**: 기본 꺼짐 상태를 유지하고 켰던 적이 있으면 토큰을 재발급합니다.
3. **helper 미사용**: 원격 제어 범위가 잠금 화면까지 확장되지 않도록 꺼 둡니다.
4. **서명 주체 확인**: 업데이트마다 해시와 TeamIdentifier SM85ZMALZ9 일치 여부를 점검합니다.
5. **SKILL.md 버전 고정**: 릴리스 태그의 정적 파일을 검토해 전달하고 업무용 기기는 조직 규정부터 확인합니다.

```
{
  "grants": [{
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "ip":  ["tcp:7443", "udp:*"]
  }]
}
```

### 공개 벤치마크 해석 기준과 다른 원격 데스크톱과의 인증 차이

공개된 9개 앱 벤치마크는 도쿄와 벨기에 간 단일 경로(왕복 240ms)에서 개발자가 측정한 수치이며 입력 반응 지연 항목은 빠져 있습니다. 0.49MB 용량 비교 역시 압축된 dmg와 비압축 WebRTC 프레임워크를 대조한 값입니다.

RustDesk는 비밀번호, Moonlight는 페어링 PIN, Parsec은 계정 로그인과 MFA로 접속을 통제하는 반면 TailRemote만 앱 내 인증 없이 Tailscale 정책에 위임합니다. 반대로 외부 중계 서버와 계정이 전혀 필요 없다는 점은 뚜렷한 이점입니다.

*[그림] 공식 9개 원격 데스크톱 벤치마크 도표입니다(왕복 240ms, 개발자 자체 측정).*

### 활용 시나리오

- **1인 전용 tailnet에서 자택 개인 맥에 원격 접속할 때** [아이디어]: grant 규칙으로 본인 기기만 허용하고 helper와 LAN 모드를 끈 채 필요할 때만 호스트를 실행합니다. 체감 지연은 실제 네트워크에서 직접 확인해야 합니다.
- **원격 데스크톱 도구의 도입 전 보안 점검 기준을 세울 때** [아이디어]: 접속 인증 주체, 인증 전 네트워크 파서, 특권 프로세스 검증, 빌드 출처 증명 네 가지를 다른 원격 도구 검토에도 동일하게 적용할 수 있습니다.
- **경량 C 기반 WebRTC 프로토콜 구현을 학습할 때** [아이디어]: TailRTC는 STUN, DTLS, SCTP를 간결한 C 코드로 구현해 libwebrtc보다 구조 파악이 수월합니다. 실서비스 차용 시에는 퍼저 보강과 AGPL-3.0 조건 검토가 필요합니다.
- **코딩 에이전트로 원격 맥의 접속 상태만 조회할 때** [아이디어]: `tailremote status`가 세션과 권한 상태를 평문으로 출력하므로 버전 고정된 SKILL.md와 묶어 상태 확인만 맡기고 네트워크 변경 지시는 제외합니다.

### 설치 전 확인 사항

- [높음] tailnet 내부에서 7443 포트에 접근 가능한 기기는 비밀번호 없이 화면과 입력 제어권을 얻으므로 기본 전체 허용 정책 상태에서는 설치하지 않아야 합니다.
- [중간] 세션 성립 전에도 `GET /api/clipboard` 조회와 파일 업로드가 열려 있으며 전체 업로드 용량 상한은 코드에서 확인되지 않았습니다.
- [중간] LAN 및 VPN 모드는 `0.0.0.0:7444` 평문 HTTP에서 쿠키로 토큰을 전달하므로 사용하지 않을 때는 비활성 상태를 유지합니다.
- [중간] v2.0.0과 v2.1.0 릴리스에는 빌드 출처 증명이 없고 워크플로가 서명을 생략할 수 있으므로 매 버전 TeamIdentifier SM85ZMALZ9를 직접 확인합니다.
- [낮음] 첫 실행 시 로그인 항목에 자동 등록되며 `tailscale serve --bg`로 열린 7443 포트 전달 설정은 앱 삭제 후에도 수동으로 해제해야 합니다.

### 설치 전 기기 목록 및 코드 서명 확인 명령

본문은 TailRemote를 설치하거나 실행하지 않고 소스 코드와 릴리스 파일만 정적 분석해 작성했습니다.

```
# TailRemote가 접속을 허용하는 기준인 tailnet Peer 목록 확인
tailscale status
# 내려받은 앱 번들의 서명 주체 확인 (TeamIdentifier=SM85ZMALZ9)
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier'
```

## 세 줄 요약

- TailRemote는 macOS, Windows, 리눅스 화면을 Tailscale이나 LAN 내부 브라우저로 최대 120fps 전송하는 원격 데스크톱 호스트입니다. 앱을 설치하거나 실행하지 않고 소스 코드와 v2.1.0 배포 파일만으로 10개 보안 항목을 점검했습니다.
- 코드 서명과 공증, 업데이트 검증, root helper 호출자 서명 확인, 단일 외부 연결 구조는 단정했습니다. 반면 tailnet에서 7443 포트에 도달하는 기기는 비밀번호 없이 화면 제어권을 얻으며 v2.1.0 배포본에는 SECURITY.md에 명시된 빌드 출처 증명(attestation)이 빠져 있었습니다.
- 10개 항목 중 확인 완료 4건, 우려 4건, 미확인 2건으로 집계돼 인증 보강 전까지는 도입 유예를 권장합니다. 개인 맥에서 시험할 때는 Tailscale 정책으로 본인 기기만 허용하고 업무용 기기에서는 조직 보안 규정을 먼저 확인해야 합니다.

> **주의: 정적 분석 범위와 한계**
>
> TailRemote는 화면 기록과 손쉬운 사용 권한으로 동작하며 첫 실행 시 로그인 항목 자동 등록과 선택적 root 권한 helper 설치를 포함합니다. 설치 안전성을 판단하기 위해 앱, CLI, 설치 스크립트는 일절 실행하지 않았습니다. 소스 코드(main 4c511b3)를 읽고 v2.1.0 배포 파일은 임시 격리 폴더에서 해시, 서명, 문자열만 검사한 뒤 삭제했습니다. 따라서 본문에서 의심으로 표기한 사항은 코드 분석상 가능성일 뿐 실제 구동으로 재현한 취약점이 아닙니다.

이 저장소는 공개 2주 만에 스타 7,325개를 기록했습니다(2026-12-16 기준). 0.5MB 크기의 경량 호스트와 Parsec, Moonlight, RustDesk 대비 지연 벤치마크, 에이전트 자동 설정용 SKILL.md가 함께 공개되며 주목받았습니다.

원격 데스크톱은 호스트 화면 열람과 입력 제어 권한을 모두 위임받는 소프트웨어입니다. 성능 수치보다 접속 허용 경계, 외부 통신 대상, 배포 바이너리와 공개 소스의 일치 여부를 먼저 검증했습니다.

## 자체 C11 WebRTC 스택과 Tailscale Serve 기반 아키텍처

macOS 호스트 앱은 ScreenCaptureKit으로 화면을 캡처하고 VideoToolbox로 HEVC 인코딩한 뒤 WebRTC로 브라우저에 전송합니다. 수신 측에는 별도 클라이언트 앱 없이 동일 tailnet 기기에서 `https://<기기 이름>.ts.net:7443`을 열면 되며, 호스트가 `tailscale serve`로 연 HTTPS 진입점이 내부 `127.0.0.1:17581` 웹 서버로 연결됩니다.

*[그림] 공식 구조 소개 도식. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

외부 대형 의존성 대신 핵심 계층을 직접 구현해 용량을 줄였습니다. 웹 서버 TailHTTP는 Network.framework 기반 Swift로 작성했고, WebRTC 스택 TailRTC는 Google libwebrtc 대신 STUN, ICE, DTLS-SRTP, SCTP 데이터 채널을 C11로 직접 작성했습니다. 암호 연산은 mbedTLS 3.6.4 최소 빌드에 Apple CommonCrypto 위임 코드(`apple_alt.c`, 1,072줄)를 결합해 호스트 패키지 크기를 약 0.5MB로 맞췄습니다.

*[그림] 공식 아키텍처 도식. 시그널링은 7443 HTTPS, 영상과 입력은 P2P UDP로 직접 전달됩니다. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

브라우저 클라이언트 코드(`web/session.js:358`) 역시 `iceServers: []`로 외부 STUN이나 TURN 서버를 쓰지 않아 미디어 스트림이 tailnet 또는 LAN 내부에서만 흐릅니다.

부가 기능으로는 가상 디스플레이, 잠금 화면 원격 해제, 파일 드래그 전송, 클립보드 동기화, 원격 기기 깨우기와 `tailremote` CLI, 에이전트용 SKILL.md를 제공합니다.

## 분석 대상과 검증 절차

전체 커밋 이력을 클론해 macOS 호스트 Swift 코드(기본 경로 `macos/Sources/TailRemote/`), TailRTC C 코드, 웹 뷰어, GitHub Actions 릴리스 워크플로를 main 4c511b3 기준 `파일:줄` 표기로 대조했습니다. 공개 이슈와 토론, 공식 문서, Tailscale 공식 문서도 함께 확인했습니다.

v2.1.0 macOS 배포 파일(zip, dmg, tar.xz)은 GitHub 릴리스와 공식 R2 미러에서 각각 격리 폴더로 내려받았습니다. 실행이나 dmg 마운트, 격리 속성(quarantine) 해제 없이 해시 대조, `gh attestation verify`, `ditto` 압축 해제 후 `codesign -dvvv`, `spctl`, `otool -L`, plist 및 `strings` 추출만 수행하고 폴더를 삭제했습니다.

`macos/install.sh` 실행, 로컬 빌드, 테스트 스위트 및 벤치마크 구동, 원격 SKILL.md 에이전트 주입, 시스템 권한 및 Tailscale 설정 변경, 동적 퍼징은 수행하지 않았습니다.

## 네 갈래 접속 경로와 인증 공백

호스트 코드를 추적해 확인한 외부 및 로컬 진입 경로는 네 가지입니다.

*[그림] 소스 코드 정적 분석으로 도출한 접속 경로 도식입니다.*

### tailnet 7443 포트 도달 시 별도 비밀번호 없이 세션 허용

기본 Tailscale 모드에서 외부 요청은 Tailscale Serve를 거쳐 `127.0.0.1:17581`로 전달되며 호스트는 `X-Forwarded-For` 헤더의 tailnet IP로 원격 요청을 식별합니다.

```
// Server.swift:260-273 (줄임)
guard headers["tailscale-funnel-request"] == nil,
      let host = headers["host"] else {
    return .error("Private connection required.", status: 403)
}
let localAuthority = await listeningPort.map { "127.0.0.1:\($0)" }
let local = host == localAuthority && headers["x-forwarded-for"] == nil
let origin = (local ? "http://" : "https://") + host
guard local || (origin == remoteOrigin && headers["x-forwarded-for"] != nil) else {
    return .error("Unknown host.", status: 403)
}
let clientIP = headers["x-forwarded-for"]?.split(separator: ",").last?
    .trimmingCharacters(in: .whitespaces)
```

공용 인터넷 공개 기능인 Tailscale Funnel 경유 요청은 코드에서 403으로 차단합니다. 이후 Host가 `<기기>.ts.net:7443`이고 `X-Forwarded-For`가 존재하면 원격 요청으로 분류하며, 화면 세션을 여는 `/api/offer`는 해당 IP가 `tailscale status`의 Peer 목록에 있는지만 대조합니다(`HostController.swift:286-290`, `TSAccess.swift:198`). 비밀번호나 PIN, 호스트 화면의 연결 승인 프롬프트는 없습니다.

Tailscale 문서상 별도 접근 정책을 작성하지 않은 기본 tailnet은 모든 Peer 간 연결을 허용합니다. 본인 기기뿐 아니라 동일 tailnet의 다른 구성원, 태그 서버, 기기를 공유(Share)받은 외부 사용자도 7443 포트에 도달할 수 있습니다. Serve가 전달하는 `Tailscale-User-Login` 신원 헤더도 호스트 코드에서 읽지 않으므로 앱 수준에서 사용자 계정을 구분하지 못합니다.

비밀번호 추가를 요청한 이슈 #80에서 개발자는 Tailscale Serve가 인증을 대신한다는 이유로 반영하지 않고 닫았습니다. 1인 전용 tailnet에서는 성립하지만 조직이나 공유 환경에서는 앱 내부 방어선이 없는 구조입니다.

접속 현황 가시성도 제한적입니다. 연결 수는 메뉴 막대 아이콘을 눌러야 숫자로만 보이며(`App.swift:298`), 접속 기기 목록 확인 및 개별 세션 강제 종료 기능(이슈 #81 열림)은 아직 없습니다.

### 화면 세션 없이 호출 가능한 클립보드 조회와 파일 업로드 API

Serve 관문만 통과하면 세션 생성이나 Peer 대조 없이 호출되는 엔드포인트가 있습니다. `GET /api/clipboard`는 맥의 현재 클립보드 텍스트를 그대로 반환하며(`HostController.swift:388`), 파일 업로드(`Server.swift:561`), 화면 깨우기(`HostController.swift:180`), 검증 완료 업데이트 설치(`HostController.swift:223`)도 동일합니다. `Server.swift:571`의 Origin 검사는 GET 이외의 메서드에만 적용됩니다.

```
// HostController.swift:388
case ("GET", "/api/clipboard"):
    response = ["text": transfer.clipboardText()]
```

따라서 7443 포트에 닿는 기기는 화면 세션을 열지 않고도 비밀번호 관리자 등에서 복사해 둔 클립보드 문자열을 조회할 수 있습니다.

### 동일 기기 내 타 프로세스의 로컬 권한 편승 가능성 (코드상 의심)

아래 항목은 정적 코드 분석에서 확인한 가능성으로 실제 실행 검증은 하지 않았습니다.

호스트는 별도 시크릿 토큰 없이 Host 헤더가 `127.0.0.1:17581`이고 `X-Forwarded-For`가 없으면 로컬 요청으로 신뢰합니다(`Server.swift:265`). 로컬 요청으로 분류되면 `/api/status`에서 LAN 모드 토큰을 읽고(`HostController.swift:171`) `/api/direct`로 LAN 모드를 활성화할 수 있으며(`HostController.swift:229`), 동봉된 CLI 역시 Origin 헤더만 붙여 이 경로를 호출합니다(`CLI.swift:623`).

이 구조에서는 같은 맥의 다른 사용자 계정이나 화면 기록 권한이 없는 로컬 프로세스가 CLI 요청을 모방해 LAN 모드를 켜고 토큰을 획득함으로써 TailRemote가 보유한 화면 기록 및 손쉬운 사용 권한을 우회 활용할 여지가 생깁니다.

단일 사용자 개인 맥에서 출처 불명의 코드를 실행하지 않는 환경이라면 실제 위협 우선순위는 낮으나, macOS의 앱별 권한 격리 경계를 낮춘다는 점은 분명합니다.

### LAN 및 VPN 모드의 평문 HTTP 쿠키 전송

Tailscale 없이 로컬 네트워크나 타 VPN에서 접속하는 Direct Network 모드를 켜면 `0.0.0.0:7444`에 평문 HTTP 서버가 열립니다(`Server.swift:209`).

```
// DirectNetwork.swift:31-35
static func generateToken() -> String {
    var bytes = [UInt8](repeating: 0, count: 16)
    _ = SecRandomCopyBytes(kSecRandomDefault, bytes.count, &bytes)
    return bytes.map { String(format: "%02x", $0) }.joined()
}

// Server.swift:419-421
private func makeDirectCookie(token: String) -> String {
    "\(Self.directCookieName)=\(token); HttpOnly; SameSite=Lax; Path=/"
}
```

토큰 생성 자체는 `SecRandomCopyBytes` 기반 16바이트(128비트) 난수와 상수 시간 비교(`DirectNetwork.swift:37-46`), IP당 60초 내 5회 실패 차단을 갖춰 무차별 대입에는 안전합니다(`Server.swift:89-90`).

취약 지점은 전송 계층입니다. 인증 후 `tr_direct` 쿠키에 Secure 속성 없이 원본 토큰을 담아 평문 HTTP로 주고받으므로 동일 무선 네트워크 스니핑에 토큰과 시그널링 패킷이 노출되며, 평문 시그널링 내 DTLS 인증서 지문 변조 가능성도 배제하기 어렵습니다(미실측). 토큰은 `~/Library/Application Support/TailRemote/settings.json`에 평문 저장됩니다(`DirectNetwork.swift:227`).

main 브랜치 SECURITY.md 8행에는 선택적 TLS 지원이 적혀 있으나 이슈 #61에서 개발자가 오래된 오기재임을 확인했고 dev 브랜치에서만 삭제됐습니다. 기본값은 비활성이므로 사용하지 않을 때는 꺼 두어야 합니다.

## 인증 전 C 네트워크 파서의 경계 검사와 퍼저 부재

자체 구현한 C 네트워크 스택에서는 인증 전 수신 패킷을 처리하는 파서의 메모리 안전성이 핵심입니다.

*[그림] 공식 프로토콜 스택 도식. TailRTC와 TailHTTP가 외부 라이브러리를 대체합니다. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

코드상 기본 방어는 갖춰져 있습니다. STUN 파서는 속성 길이를 메시지 끝 경계와 대조하고(`tailrtc/src/ice_stun.c:391-393`) USERNAME과 MESSAGE-INTEGRITY를 모두 요구하며(`ice_stun.c:485`), DTLS는 SDP 내 인증서 지문 불일치 시 연결을 종료합니다(`tailrtc/src/dtls.c:499`). CI에서도 TailRTC 단위 테스트에 ASan과 UBSan을 적용합니다(`.github/workflows/ci-checks.yml:47-73`).

그럼에도 이 영역을 미확인으로 분류한 이유는 네트워크 파서 대상 퍼저(`LLVMFuzzerTestOneInput`)가 전혀 없기 때문입니다. 저장소 내 fuzz 명칭 파일은 UI 스모크 스크립트(`tests/macos/ui_smoke_fuzz.py`) 하나뿐입니다.

암호 라이브러리 버전도 뒤처져 있습니다. `tailrtc/scripts/build_mbedtls_min.sh:9,12`가 고정한 mbedTLS 3.6.4 이후 동일 LTS의 3.6.8(2026-11-16)까지 DTLS, X.509, ECDH 관련 보안 패치가 다수 공개됐고, CommonCrypto 접착 코드 1,072줄 역시 외부 암호 감사를 거치지 않았습니다.

웹 응답에는 `X-Frame-Options: DENY`와 `nosniff`가 설정돼 있으나 CSP 헤더는 없습니다. 다만 공용 인터넷이 아닌 tailnet 및 LAN 내부로만 노출돼 공격 도달 범위는 제한됩니다.

## root helper의 코드 서명 검증과 자동 시작 권한

원격 잠금 해제를 활성화하면 동일 바이너리가 `--daemon` 인자로 root LaunchDaemon(`macos/Packaging/com.reddawn.tailremote.daemon.plist`, RunAtLoad 및 KeepAlive 활성)에 등록돼 잠금 화면 키 입력을 대행합니다.

유닉스 도메인 소켓 `/var/run/tailremote/input.sock`의 파일 권한은 0666이지만(`Platform/PrivilegedInputDaemon.swift:322`), 연결 시 호출 프로세스의 audit token을 추출해 helper 자신의 지정 코드 서명 요구 사항(designated requirement)과 대조하고 불일치 시 즉시 차단합니다.

```
// Platform/PrivilegedInputDaemon.swift:355-367 (줄임)
guard getsockopt(fd, SOL_LOCAL, LOCAL_PEERTOKEN, &token, &len) == 0, ... else { return false }
let attrs = [kSecGuestAttributeAudit: tokenData] as CFDictionary
guard SecCodeCopyGuestWithAttributes(nil, attrs, [], &peerCode) == errSecSuccess,
      let peerCode else { return false }
return SecCodeCheckValidity(peerCode, [], requirement) == errSecSuccess
```

`password`나 `keychain` 검색에서도 맥 계정 비밀번호를 저장하는 코드는 없었으며 원격 사용자가 직접 키 입력으로 잠금을 해제하는 구조입니다. 기본값은 꺼져 있고 설정에서 명시적으로 켜야 등록됩니다(`HubViewModel.swift:505`).

다만 helper는 서명된 TailRemote 프로세스를 신뢰하므로, 원격 접속자가 곧 잠금 화면 입력 권한까지 갖게 됩니다. 필요하지 않다면 비활성 상태를 유지하는 편이 안전합니다.

앱을 처음 실행할 때 로그인 항목에 자동 등록되는 동작(`App.swift:69`)도 확인해 두어야 합니다. 설정을 끄지 않으면 로그인 때마다 백그라운드에서 접속을 대기합니다.

## 파일 업로드 경로 검증과 클립보드 동기화

브라우저 드래그 업로드 처리기(`Platform/PlatformTransfer.swift:102-127`)는 `../` 같은 경로 조작을 막기 위해 상대 경로 세그먼트마다 `..`, `.`, 빈 문자열, 콜론, 역슬래시, 제어 문자를 거부하고 깊이 32단계 및 길이 1,024자 상한과 `O_EXCL` 생성(`PlatformTransfer.swift:620`)으로 덮어쓰기까지 차단합니다.

반면 클립보드 텍스트에는 2MB 상한이 있는 것과 달리 파일 업로드 전체 용량 제한은 확인되지 않아, 7443 포트 접근자가 세션 없이 대용량 파일을 반복 전송해 디스크를 소진시킬 우려가 있습니다.

클립보드는 세션 연결 중 0.5초 주기로 변경을 감지해 브라우저와 자동 동기화하므로(`PlatformTransfer.swift:47-59`) 원격 세션 중 복사한 민감 문자열이 클라이언트 브라우저로 전달되며 `GET /api/clipboard`는 세션 없이도 읽힙니다.

## 외부 네트워크 통신은 업데이트 확인 1곳으로 한정

SECURITY.md의 텔레메트리 미수집 명시는 소스와 바이너리 문자열 대조로 확인됐습니다.

```
strings -a Contents/MacOS/TailRemote | grep -oE "https?://..." | sort | uniq -c
```

*실행 결과*

```
   1 http://127.0.0.1:17581
   1 http://localhost
   2 http://www.ietf.org/id/draft-holmer-rmcat-transport-wide-cc-extensions-01
   2 http://www.webrtc.org/experiments/rtp-hdrext/playout-delay
   1 https://login.tailscale.com/admin/dns
   1 https://login.tailscale.com/admin/dns).
   1 https://tailremote.com
   3 https://tailremote.com/SKILL.md
   1 https://updates.tailremote.com/latest.json
```

실제 외부 접속 주소는 앱 기동 6초 후 및 24시간 주기로 조회하는 `https://updates.tailremote.com/latest.json` 하나뿐입니다(`Updater.swift:10`, `Updater.swift:103-113`). 바이너리에서 검색된 `sEntry` 문자열 2건도 표준 브라우저 API인 `webkitGetAsEntry` 일부였으며 분석 도구나 외부 STUN 서버 코드는 없었습니다.

업데이터는 자동 설치 대신 알림만 표시하며, 사용자 승인 후 설치할 때 매니페스트 SHA-256 대조와 `codesign --verify --deep --strict`, 현재 앱과의 Team ID 일치를 모두 검사합니다(`Updater.swift:494-602`). 다만 기존 앱이 무서명 빌드면 Team ID 대조를 건너뛰므로(`Updater.swift:582-583`) 공식 서명 빌드를 사용해야 합니다.

이슈 #27에 보고된 과거 사례에서는 Homebrew 심볼릭 링크 실행 중 업데이트 시 `/opt/homebrew/bin` 디렉터리가 삭제되는 버그가 있었고 v2.1.0에서 수정됐습니다.

## v2.1.0 배포 아티팩트 정적 검증

GitHub 릴리스와 공식 R2 미러에서 받은 v2.1.0 macOS 파일들의 무결성과 빌드 출처를 대조했습니다.

### 배포 파일 해시 일치 확인

```
grep arm64 SHA256SUMS.txt | shasum -a 256 -c -
shasum -a 256 gh/*.zip r2/*.zip gh/*.dmg r2/*.dmg r2/latest-TailRemote-arm64.dmg
```

*실행 결과*

```
TailRemote-2.1.0-arm64.dmg: OK
TailRemote-2.1.0-arm64.tar.xz: OK
TailRemote-2.1.0-arm64.zip: OK

3f8b22affcfd2f000ec3422c2941770bf74dd6f224bb820fd319bad13418ad12  <격리폴더>/gh/TailRemote-2.1.0-arm64.zip
3f8b22affcfd2f000ec3422c2941770bf74dd6f224bb820fd319bad13418ad12  <격리폴더>/r2/TailRemote-2.1.0-arm64.zip
12dde582dbfd45ea2687adb7acaba0c936cb2eafc9d14a7f75e5521c4473b69c  <격리폴더>/gh/TailRemote-2.1.0-arm64.dmg
12dde582dbfd45ea2687adb7acaba0c936cb2eafc9d14a7f75e5521c4473b69c  <격리폴더>/r2/TailRemote-2.1.0-arm64.dmg
12dde582dbfd45ea2687adb7acaba0c936cb2eafc9d14a7f75e5521c4473b69c  <격리폴더>/r2/latest-TailRemote-arm64.dmg
```

zip, tar.xz, dmg 세 파일 모두 SHA256SUMS.txt 해시와 일치했고 GitHub 릴리스본과 R2 미러본도 바이트 단위로 동일했습니다.

### Windows 서명 실패로 누락된 GitHub 출처 증명

```
gh attestation verify TailRemote-2.1.0-arm64.zip -R LewisOrton/tailremote
```

*실행 결과*

```
Error: HTTP 404: Not Found (https://api.github.com/repos/LewisOrton/tailremote/attestations/sha256:3f8b22af…?per_page=30&predicate_type=https%3A%2F%2Fslsa.dev%2Fprovenance%2Fv1)
```

SECURITY.md는 GitHub 빌드 출처 증명(provenance attestations) 제공을 명시하지만 v2.1.0 파일 3종 모두 검증 시 404를 반환했습니다. Actions 실행 기록 49397870921과 v2.0.0의 48918735719를 확인한 결과 Windows SignPath 서명 단계 실패로 출처 증명을 생성하는 publish 잡(`.github/workflows/release.yml:427-433`)이 건너뛰어졌고 개발자가 수동으로 릴리스 파일을 올렸기 때문입니다(v1.2.2는 봇 배포).

### CI 빌드 아티팩트와의 바이트 일치 대조

수동 업로드된 파일이 CI 빌드 결과물과 동일한지 확인하기 위해 해당 실행의 `build-macos` 잡이 남긴 `macos-arm64` 아티팩트를 받아 해시를 비교한 결과 3종 모두 바이트 단위로 일치했습니다.

*실행 결과*

```
$ CI 실행 49397870921(build-macos, 커밋 468951d)의 macos-arm64 아티팩트 안 파일 해시
12dde582dbfd45ea2687adb7acaba0c936cb2eafc9d14a7f75e5521c4473b69c  TailRemote-2.1.0-arm64.dmg
fe14e8b396367713ad54ec841f6309928fc28f08f34ef8f2b2151e063d2f7376  TailRemote-2.1.0-arm64.tar.xz
3f8b22affcfd2f000ec3422c2941770bf74dd6f224bb820fd319bad13418ad12  TailRemote-2.1.0-arm64.zip

$ 릴리스 v2.1.0 SHA256SUMS.txt의 macOS 줄
12dde582dbfd45ea2687adb7acaba0c936cb2eafc9d14a7f75e5521c4473b69c  TailRemote-2.1.0-arm64.dmg
fe14e8b396367713ad54ec841f6309928fc28f08f34ef8f2b2151e063d2f7376  TailRemote-2.1.0-arm64.tar.xz
3f8b22affcfd2f000ec3422c2941770bf74dd6f224bb820fd319bad13418ad12  TailRemote-2.1.0-arm64.zip
```

따라서 v2.1.0 macOS 배포본은 공개 커밋 `468951d`(v2.1.0 태그 `b553371`과 CHANGELOG 1줄만 상이)를 GitHub 호스트 러너에서 빌드한 파일임이 확인됐습니다. 다만 아티팩트 보관 기한인 2027-03-14 이후에는 이 수동 대조를 재현할 수 없습니다.

*[그림] Actions 실행 기록과 해시 대조로 추적한 v2.1.0 macOS 바이너리 출처 흐름입니다.*

### Developer ID 서명과 공증 정상 통과

격리 폴더에서 `ditto`로 zip을 풀고 실행 없이 서명 메타데이터만 검사했습니다.

*[그림] 실행 없이 추출한 v2.1.0 앱 번들 서명 정보입니다.*

Red Dawn Digital LLC(Team ID SM85ZMALZ9)의 Developer ID Application 서명과 hardened runtime(`flags=runtime`), 공증 티켓이 정상 적용돼 있고 예외 entitlements는 0개였습니다. `spctl` 평가 통과와 시스템 프레임워크 단독 링크(`otool -L`), 단일 arm64 바이너리(1,303,088바이트) 구성도 확인했습니다.

주의할 점은 릴리스 워크플로에 서명 비밀값이 없으면 서명과 공증을 생략하고 빌드를 계속 진행하는 분기(`release.yml:86-88`, `release.yml:108-110`)가 남아 있다는 사실입니다(이슈 #62에서 v2.2 수정 예고). Windows 빌드의 경우 이슈 #31에 따르면 v2.0.0에서 지인의 EV 인증서를 빌려 서명한 이력이 있어 버전별 서명 주체 확인이 필수입니다.

## 1인 초고속 개발 구조와 원격 SKILL.md 주의점

저장소는 2026-12-02 생성 후 12월 7일 v1.0.0 단일 커밋으로 공개됐으며, 12월 15일까지 9일간 단일 작성자 무서명 커밋 212개(일 최대 49개)와 릴리스 9개가 올라왔습니다. 외부 PR은 `close-prs.yml`이 자동 종료합니다.

이슈 대응은 빠르지만 하루 수십 건씩 변경되는 C 네트워크 코드와 업데이터에 교차 코드 리뷰가 없으며, Actions SHA 고정과 달리 macOS 빌드의 `brew install esbuild xz`(`release.yml:128`)에는 버전 고정이 빠져 있습니다(이슈 #56).

### 9일간 14회 변경된 원격 SKILL.md의 네트워크 설정 지시

2026-12-16 기준 공식 사이트(`https://tailremote.com/SKILL.md`)와 저장소 SKILL.md는 동일 파일(sha256 `97ce0d50...`)이었으나 9일간 14회 수정됐습니다. 원격 URL을 에이전트에 직접 읽히면 열람 시점마다 지침이 달라질 수 있습니다.

문서 내부에는 연결 실패 시 공유기 관리 페이지의 UPnP, IPv6 활성화와 방화벽 및 VPN 경로 수정을 안내하는 절차가 들어 있습니다. 가정망 한정 및 사전 사용자 승인 주의 문구(`SKILL.md:55`)가 포함돼 있더라도 에이전트에 네트워크 장비 변경을 위임하지 않는 편이 안전합니다.

### 외부 보안 감사 부재와 AGPL-3.0 라이선스

공개된 GitHub 보안 공지나 CVE, 외부 보안 감사 보고서는 아직 없습니다. SECURITY.md에는 비공개 취약점 제보 경로와 48시간 내 응답 방침이 적혀 있습니다.

라이선스는 AGPL-3.0으로 개인 기기 단순 설치 사용에는 제약이 없으나 코드를 수정해 네트워크 서비스로 배포할 때는 소스 공개 의무가 발생합니다.

## 10개 보안 항목 점검 요약

정적 코드 및 배포 파일 대조 결과를 이상이 없는 확인 완료, 위험 경로가 확인된 우려, 동적 검증이 필요한 미확인 세 등급으로 정리했습니다.

| 항목 | 판단 | 근거 |
| --- | --- | --- |
| 1. 접속 인증 | 우려 | tailnet에서 7443 도달 시 비밀번호 없이 세션 연결, 신원 헤더 미사용, 세션 목록 없음. `Server.swift:265-271`, `HostController.swift:286-290`, 이슈 #80, #81 |
| 2. LAN 및 VPN 모드 | 우려 | 0.0.0.0:7444 평문 HTTP 및 쿠키 토큰 노출. 토큰은 128비트 난수 및 실패 제한 적용. `Server.swift:209·419-421`, `DirectNetwork.swift:31-46` |
| 3. 인증 전 공격 면 | 모름 | STUN 경계 검사와 DTLS 지문 확인 구비. 파서 퍼저 부재 및 mbedTLS 3.6.4 고정. `ice_stun.c:391-393·485`, `dtls.c:499` |
| 4. root helper | 확인됨 | 선택 활성화, audit token 기반 호출자 코드 서명 검증, 비밀번호 미저장. `PrivilegedInputDaemon.swift:355-367` |
| 5. 서명과 macOS 권한 | 확인됨 | Developer ID 서명, 공증, hardened runtime, 예외 entitlements 0개, spctl 통과 |
| 6. 파일 및 클립보드 | 우려 | 경로 검증과 덮어쓰기 방지 적용. 무세션 클립보드 조회 및 업로드 허용, 전체 업로드 용량 상한 미확인. `HostController.swift:388`, `PlatformTransfer.swift:102-127·620` |
| 7. 외부 네트워크 연결 | 확인됨 | 업데이트 매니페스트 1곳만 조회, 분석 및 크래시 수집 없음, 외부 STUN 및 TURN 미사용. `Updater.swift:10·103-113`, `web/session.js:358` |
| 8. 공급망 검증 | 우려 | macOS 아티팩트는 CI 빌드와 일치하나 v2.0.0 및 v2.1.0 출처 증명 누락, 서명 생략 분기 존재, 2주 차 1인 프로젝트. `release.yml:86-88·427-433`, 이슈 #31, #62 |
| 9. 외부 보안 검토 | 모름 | 보안 공지 및 CVE 0건, 외부 감사 및 공개 보안 리뷰 부재 |
| 10. 라이선스 | 확인됨 | AGPL-3.0, 단순 설치 사용 시 제약 없음 |

*[그림] 10개 항목 판정 요약 도표입니다(확인 완료 4, 우려 4, 미확인 2).*

## 원격 데스크톱 공통 위험과 TailRemote 고유 위험 구분

설치 판단을 명확히 하기 위해 원격 데스크톱 범주의 공통 위험과 TailRemote 설계 고유의 위험을 분리했습니다.

### 원격 데스크톱 공통 위험

- 화면 기록과 손쉬운 사용 권한을 보유하므로 접속자는 사용자와 동일한 열람 및 조작 권한을 갖습니다.
- 접속 인증 하나가 뚫리면 로그인된 세션 위에서 디스크 암호화 같은 하위 보호가 무력화됩니다.
- 자동 시작, 원격 깨우기, 잠금 해제 기능을 켤수록 공격 노출 시간이 늘어납니다.
- 클립보드와 파일 동기화 경로로 인증 토큰이나 비밀값이 유출될 수 있습니다.
- 조직이 관리하는 업무용 기기에서는 원격 제어 도구 설치 자체가 보안 규정 위반이 될 수 있습니다.

### TailRemote 고유 위험

- tailnet에서 7443 포트에 도달하는 기기는 비밀번호나 PIN, 승인 없이 접속하므로 접근 통제가 전적으로 Tailscale 정책에 의존합니다.
- 세션 없이 클립보드 읽기와 파일 업로드가 열려 있고 개별 접속자 차단 UI가 없습니다.
- LAN 및 VPN 모드가 평문 HTTP 쿠키로 인증 토큰을 전송합니다.
- 동일 기기의 타 로컬 프로세스가 헤더 조작만으로 로컬 제어 권한을 얻을 가능성이 있습니다.
- 자체 C WebRTC 파서에 퍼저가 없고 mbedTLS가 3.6.4에 머물러 있습니다.
- 최근 두 릴리스에 출처 증명이 누락됐고 워크플로에 무서명 빌드 분기가 남아 있습니다.

반면 외부 업체 중계 서버나 클라우드 계정을 전혀 거치지 않고 인터넷 직접 노출 포트가 없다는 점은 뚜렷한 보안상 강점입니다.

## 개인 맥 설치 시 필수 잠금 절차 7단계

개인 맥에서 시험 도입할 때 먼저 적용해야 할 최소 보호 절차입니다.

### 1. Tailscale 정책으로 본인 기기(autogroup:self)만 허용

앱 내 비밀번호를 대신해 웹 UI용 `tcp:7443`과 미디어용 `udp:*`를 본인 계정 기기 간에만 여는 grant 규칙을 설정합니다.

```
{
  "grants": [
    {
      "src": ["autogroup:member"],
      "dst": ["autogroup:self"],
      "ip":  ["tcp:7443", "udp:*"]
    }
  ]
}
```

`autogroup:self`는 동일 사용자 로그인 기기만 매칭해 타 구성원이나 태그 서버를 배제합니다. 정책 파일에 기본 전체 허용 규칙이 남아 있으면 제한이 작동하지 않으므로 기존 규칙부터 정비하고 기기 공유(Share)도 피해야 합니다. 위 JSON은 공식 문법 기준 예시로 실제 적용 후 타 기기에서 차단 여부를 확인해야 합니다.

### 2. LAN 및 VPN 모드 비활성화 유지

평문 HTTP 7444 포트를 여는 Direct Network 모드는 기본 꺼짐 상태를 유지하고, 일시적으로 사용했다면 끈 뒤 토큰을 재발급해 기존 토큰을 무효화합니다(이슈 #6).

### 3. 원격 잠금 해제 helper 비활성화

root LaunchDaemon 등록과 잠금 화면 제어 확장을 막기 위해 helper를 켜지 않으며, 활성화한 적이 있다면 앱 설정과 시스템 설정의 백그라운드 항목을 모두 점검합니다.

### 4. 매 버전 서명 주체(TeamIdentifier) 직접 검증

워크플로가 서명을 건너뛸 수 있고 v2.1.0 출처 증명이 404를 반환하므로 실행 전 반드시 TeamIdentifier `SM85ZMALZ9`와 공증 통과 여부를 명령으로 확인합니다.

```
grep arm64 SHA256SUMS.txt | shasum -a 256 -c -
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier|flags'
spctl -a -vvv -t exec TailRemote.app
gh attestation verify TailRemote-<버전>-arm64.zip -R LewisOrton/tailremote
```

### 5. 에이전트에는 태그로 고정된 로컬 SKILL.md만 전달

수시로 바뀌는 원격 URL 대신 릴리스 태그(`https://raw.githubusercontent.com/LewisOrton/tailremote/v2.1.0/SKILL.md`) 사본을 내려받아 검토한 뒤 전달하고 공유기나 방화벽 변경 지시는 제외합니다.

### 6. 업무용 기기는 조직 보안 정책 사전 확인

회사나 기관이 관리하는 기기에서는 원격 제어 호스트 설치와 개인 tailnet 연결, 화면 기록 권한 부여가 금지된 경우가 많으므로 조직 보안 규정부터 확인해야 합니다.

### 7. 미사용 시 호스트 중지 및 삭제 시 Tailscale Serve 정리

사용하지 않을 때는 `tailremote stop`과 로그인 자동 시작 해제로 대기 시간을 줄이고, 앱 삭제 시에는 `tailscale serve --bg`로 열린 설정이 자동 해제되지 않으므로 `tailscale serve status` 확인 후 `tailscale serve --https=7443 off`로 직접 내립니다.

## 공개 벤치마크 수치 해석 시 유의점

README의 9개 앱 비교 벤치마크와 TailRTC 대 libwebrtc 엔진 벤치마크를 문서 기준으로 검토했습니다.

*[그림] 공식 9개 앱 비교 벤치마크 도표(왕복 240ms). 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

2026-12-13 생성된 측정 저장소 기준 9개 앱 비교는 도쿄와 벨기에 Windows 호스트 간 단일 경로(왕복 240ms, 1440p60)에서 개발자가 측정한 값이며 원격 체감의 핵심인 입력 반응 지연(input latency) 항목이 빠져 있습니다.

*[그림] 공식 TailRTC 대 libwebrtc 지연 비교(Apple M3 Pro). 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

Apple M3 Pro에서 동일 수신기로 송신 측만 교체한 엔진 실험에서는 1440p120 HEVC 정상 상태 p99 지연이 11.7ms 대 87.3ms로 보고됐으나 두 가지 수치는 구분해 읽어야 합니다.

첫째로 README 요약표의 1440p60 H.264 Clean LAN 60.0fps 대 0.5fps 120배 격차 항목은 `tailrtc/README.md` 상세 표에 근거가 없습니다. 둘째로 0.49MB 대 12.1MiB 용량 비교는 압축된 dmg와 비압축 WebRTC.framework를 비교한 수치이며, 실제 v2.1.0 실행 바이너리 크기는 1,303,088바이트(약 1.3MB)입니다.

결국 실제 체감 성능은 사용자 네트워크에서 입력 지연까지 직접 측정해 판단해야 하며, 속도 수치가 접속 통제 공백을 대신하지는 않습니다.

## 주요 원격 데스크톱 도구와의 보안 구조 비교

접속 인증과 중계 경로, 암호화 방식을 각 도구의 공식 문서와 TailRemote 코드 기준으로 대조했습니다.

|  | TailRemote | RustDesk | Moonlight + Sunshine | Parsec |
| --- | --- | --- | --- | --- |
| 초기 접속 인증 | 앱 내 인증 없음, tailnet 접근에 위임 (LAN 모드는 토큰) | 일회용 또는 고정 비밀번호 | 초기 페어링 PIN 입력, Sunshine 웹 UI 관리자 계정 | Parsec 계정 로그인 및 MFA 지원 |
| 연결 경로 | P2P 직접 연결, 중계 서버 없음 (tailnet 및 LAN 내부) | P2P 우선, 실패 시 중계 서버(hbbr) | LAN 또는 VPN 직접 연결 | P2P 기본, 팀 요금제 중계 선택 가능 |
| 스트림 암호화 | WebRTC DTLS-SRTP, Tailscale 모드는 WireGuard 중첩 | 종단 간 암호화(NaCl) | Sunshine 기본값: LAN 암호화 비활성(0), WAN 지원 시 활성(1) | 256비트 AES 종단 간 암호화, 웹 세션은 DTLS |
| 서버 운영 | 필요 없음 | ID 및 중계 서버 자체 호스팅 가능 | 필요 없음 | 벤더 클라우드 서비스 |
| 보는 쪽 | 표준 웹 브라우저 | 전용 앱 | Moonlight 클라이언트 앱 | 전용 앱 및 웹 세션 |

비교 대상 중 TailRemote만 앱 내부 인증 단계 없이 Tailscale 정책에 접근 통제를 전담시킵니다. 정책 파일을 직접 통제하는 1인 tailnet에서는 간결하지만, 정책 설정에 익숙하지 않다면 비밀번호나 PIN을 강제하는 도구가 설정 실수에 더 안전합니다.

## 활용 시나리오

이번 분석에서는 설치와 실행을 생략했으므로 아래 항목은 모두 문서와 코드를 바탕으로 정리한 아이디어 단계입니다.

### 1인 전용 tailnet 환경의 자택 개인 맥 원격 접속 (아이디어)

본인 기기만 등록된 개인 tailnet에서 grant 정책으로 `autogroup:self`만 허용하고 helper와 LAN 모드를 끈 채 필요 시에만 호스트를 켜는 구성입니다.

### 원격 제어 소프트웨어 도입 전 보안 점검표 활용 (아이디어)

접속 인증 주체, 인증 전 파서 검증, 특권 데몬의 호출자 확인, 릴리스 출처 증명 네 가지 점검 축은 다른 원격 데스크톱 도구를 평가할 때도 그대로 재사용할 수 있습니다.

### C11 기반 경량 WebRTC 스택 구조 학습 (아이디어)

TailRTC는 STUN, ICE, DTLS-SRTP, SCTP를 작은 C 코드베이스로 구현해 프로토콜 학습용 참조 코드로 읽기 좋으며, 실무 재사용 시에는 퍼저 구축과 AGPL-3.0 라이선스 검토가 선행돼야 합니다.

### 고정된 SKILL.md 기반의 원격 호스트 상태 조회 (아이디어)

`tailremote status`의 평문 출력과 태그 고정 SKILL.md를 결합해 현재 연결 세션과 권한 상태 조회만 에이전트에 맡기는 방식입니다.

## 결론: 앱 내 인증 및 출처 증명 보완 전까지 도입 보류 권장

코드 서명과 공증, 단일 업데이트 통신, root helper의 호출자 서명 대조, 업로드 경로 검증은 깔끔하게 구현돼 있습니다. 그러나 tailnet 정책을 별도로 조이지 않은 환경에서 7443 포트 도달만으로 무인증 화면 제어가 열리고, 최근 릴리스의 출처 증명 누락과 C 네트워크 파서의 퍼저 부재가 겹쳐 현시점에는 도입 보류를 권장합니다.

추후 릴리스 출처 증명 복구와 앱 수준 접속 승인 또는 세션 관리 기능 추가, 외부 보안 검토가 쌓이면 재평가할 가치가 있습니다. 그전에 개인 맥에서 시험한다면 본문의 7단계 잠금 절차를 먼저 적용하고 업무용 기기에서는 조직 보안 정책부터 확인해야 합니다.

```
# TailRemote가 접속을 허락하는 기준이 되는 tailnet 기기 목록
tailscale status
# 받은 앱의 서명 주체 확인 (TeamIdentifier=SM85ZMALZ9)
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier'
```

## 부록: 정적 분석 환경과 기록

|  |  |
| --- | --- |
| 분석 환경 | macOS, Apple M5 Pro 48GB. 정적 코드 및 바이너리 메타데이터 분석만 수행(설치, 실행, 빌드 미수행) |
| 본 버전 | 소스 main 4c511b3 (2026-12-15), 릴리스 v2.1.0 (태그 b553371, 빌드 커밋 468951d) |
| 라이선스 및 스타 | AGPL-3.0, 스타 7,325개, 포크 599개 (2026-12-16 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/tailremote` (파일 450개, 8.6MB, 전체 이력) |
| 폴더 밖에 남은 것 | 없음 (릴리스 검증용 임시 격리 폴더는 검사 직후 삭제) |
| 그림 출처 | official-\*.svg 5장은 [TailRemote 레포 docs/assets](https://github.com/LewisOrton/tailremote/tree/main/docs/assets) 라이트 버전(AGPL-3.0)이며 접속 경로, 릴리스 흐름, 점검표 도식과 서명 검증 캡처는 직접 제작했습니다. |
| 참고 문서 | Tailscale Serve, grants, 공유 공식 문서, RustDesk, Moonlight, Sunshine, Parsec 공식 문서, TailRemote 이슈 #6, #27, #31, #56, #61, #62, #80, #81 |

```
# 소스 (읽기만)
git clone https://github.com/LewisOrton/tailremote ~/Desktop/Dev/OSS/repos/tailremote
git fetch --unshallow                                  # 전체 이력
git log --format='%an <%ae> | %G?' | sort | uniq -c  # 작성자·서명 여부
gh api repos/LewisOrton/tailremote                     # 별·포크·만든 날
gh release list -R LewisOrton/tailremote
git diff --stat 468951d b553371                        # 빌드 커밋과 태그 차이

# 릴리스 파일 (mktemp -d 격리 폴더, 열지 않음)
curl -sSL --fail -o <파일> https://github.com/LewisOrton/tailremote/releases/download/v2.1.0/<파일>
curl -sSL --fail -o <파일> https://dl.tailremote.com/releases/v2.1.0/<파일>   # R2 미러
grep -E "TailRemote-2.1.0-arm64\.(zip|tar\.xz|dmg)$" SHA256SUMS.txt | shasum -a 256 -c -
gh attestation verify <파일> -R LewisOrton/tailremote
gh api repos/LewisOrton/tailremote/actions/artifacts/16811639252/zip > artifact.zip   # CI 아티팩트
ditto -x -k TailRemote-2.1.0-arm64.zip app/            # 풀기만, 실행 안 함
codesign -dvvv --entitlements - app/TailRemote.app
codesign --verify --deep --strict --verbose=2 app/TailRemote.app
codesign -d -r- app/TailRemote.app
spctl -a -vvv -t exec app/TailRemote.app               # 평가만
otool -L app/TailRemote.app/Contents/MacOS/TailRemote
plutil -p app/TailRemote.app/Contents/Info.plist
strings -a app/TailRemote.app/Contents/MacOS/TailRemote | grep -oE 'https?://...' | sort | uniq -c
curl -sSL https://tailremote.com/SKILL.md | diff repos/tailremote/SKILL.md -
rm -rf <격리폴더>
```
