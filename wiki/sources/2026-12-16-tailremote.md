---
name: 2026-12-16-tailremote
description: "원문 글: TailRemote, 내 맥에 깔아도 될까. TailRemote는 맥 화면을 Tailscale 안의 아무 브라우저로 보내 주는 0.5MB짜리 원격 데스크톱 호스트예요. 깔기 전에 누가 들어올 수 있고 무엇이 밖으로 나가는지 코드와 릴리스 파일로 따져 봤어요."
metadata:
  type: "article"
  title: "TailRemote, 내 맥에 깔아도 될까"
  date: "2026-12-16"
  repo: "LewisOrton/tailremote"
  tags: ["AI", "보안 감사", "에이전트 스킬", "성능", "문서 정리"]
  reading_minutes: 42
  byline: "github.com/LewisOrton/tailremote 읽는 데 42분 v2.1.0 릴리스 · main 4c511b3"
  human_page: "../../site/2026-12-16-tailremote.html"
---

# TailRemote, 내 맥에 깔아도 될까

TailRemote는 맥 화면을 Tailscale 안의 아무 브라우저로 보내 주는 0.5MB짜리 원격 데스크톱 호스트예요. 깔기 전에 누가 들어올 수 있고 무엇이 밖으로 나가는지 코드와 릴리스 파일로 따져 봤어요.

## 요약

맥 화면을 Tailscale 안의 아무 브라우저로 보내 주는 0.5MB짜리 원격 데스크톱 호스트예요. 깔기 전에 누가 들어올 수 있고 무엇이 밖으로 나가는지 코드와 릴리스 파일로 따져 봤어요.

**판정: 지금은 기다려 보세요** 서명·업데이트 검증·root helper·밖으로 나가는 연결은 깔끔했어요. 그런데 tailnet에서 7443에 닿으면 비밀번호 없이 화면을 잡을 수 있고, v2.1.0에는 출처 증명이 없어요. 꼭 써야 한다면 개인 맥에서 Tailscale 정책으로 내 기기만 열고, 관리받는 업무용 기기라면 조직 정책부터 확인하세요. 설치·실행 없이 읽은 결과예요.

### 브라우저에서 내 맥까지

1. **브라우저**: tailnet 기기에서 `https://<기기>.ts.net:7443`을 열어요
2. **Tailscale Serve**: HTTPS를 받아 127.0.0.1:17581로 넘기면서 보낸 기기의 IP를 붙여요
3. **TailHTTP**: 그 IP가 `tailscale status`의 Peer면 세션을 열어요. 비밀번호는 묻지 않아요
4. **TailRTC**: 영상과 입력은 P2P UDP로 직접 오가요. 중계 서버는 없어요

### 깔기 전에 먼저 물어본 것

TailRemote는 2주 만에 별 7,325개를 모은 원격 데스크톱 호스트예요. 빠르다는 벤치마크와 에이전트용 SKILL.md로 화제가 됐죠. 그런데 원격 데스크톱은 깔면 화면과 키보드를 통째로 넘기는 물건이라, 속도보다 누가 들어올 수 있는지가 먼저 궁금했어요.

그래서 앱·CLI·설치 스크립트를 하나도 돌리지 않았어요. 소스(main 4c511b3)를 읽고, v2.1.0 릴리스 파일은 격리 폴더에 받아 열지 않은 채 해시·서명·문자열만 봤어요. 아래의 "의심"은 코드로 읽은 가능성이고 재현한 취약점이 아니에요.

*[그림] 공식 아키텍처 그림. 시그널링은 7443 HTTPS, 영상과 입력은 P2P UDP로 오가요.*

### tailnet에 닿으면 비밀번호가 없어요

호스트는 Serve가 붙여 준 `X-Forwarded-For`의 IP가 Peer 목록에 있는지만 봐요. PIN도 기기 승인도 없고, Serve가 붙이는 신원 헤더도 읽지 않아요. 정책을 따로 쓰지 않은 tailnet은 기본이 모두 허용이라 다른 멤버, 태그 기기, 이 맥을 공유받은 사람도 닿을 수 있어요.

세션을 열지 않고 `GET /api/clipboard`로 클립보드를 읽거나 파일을 올리는 길도 열려 있어요. 누가 붙었는지 보고 하나만 끊는 기능은 아직 없고요. 개발자는 비밀번호를 붙여 달라는 이슈를 "Tailscale Serve가 tailnet으로 인증한다"며 닫았어요. 혼자 쓰는 tailnet이라면 맞는 말이지만, 그 전제가 깨지면 남은 문이 없어요.

*[그림] 소스를 읽고 그린 네 갈래 접속 경로예요. 실행해서 확인한 그림은 아니에요.*

같은 맥의 다른 프로세스가 Host 헤더만 맞춰 "local"로 행세하고 LAN 모드 토큰을 얻을 수 있다는 의심도 있어요. LAN·VPN 모드는 0.0.0.0:7444 평문 HTTP에 쿠키 값이 곧 토큰이에요. 토큰은 128비트라 맞히기는 어렵지만 같은 와이파이에서는 주울 수 있어요.

### 잘 만든 곳도 분명해요

root로 도는 잠금 해제 helper는 연결한 프로세스의 코드 서명을 audit token으로 확인하고, 비밀번호는 저장하지 않아요. 기본은 꺼져 있고요. 파일 업로드는 `..`와 제어 문자를 막고 있는 파일을 덮어쓰지 않아요.

밖으로 나가는 연결은 업데이트 확인 하나뿐이었어요. 업데이터는 SHA-256, 서명, Team ID를 다 확인한 뒤에야 설치하고, 분석이나 크래시 수집 코드는 없었어요. 다만 처음 실행하면 로그인 항목에 스스로 등록돼서, 끄지 않으면 로그인할 때마다 떠서 접속을 기다려요.

- 1 곳: 밖으로 나가는 주소 (업데이트 확인)
- 128 비트: LAN 모드 토큰, IP마다 60초에 5번 실패하면 막힘
- 0 개: hardened runtime을 느슨하게 하는 entitlements

### 릴리스 파일은 CI 빌드와 같았지만

GitHub와 R2 미러의 zip·dmg 해시는 SHA256SUMS.txt와 맞았고, Developer ID 서명과 공증, hardened runtime도 정상이었어요. 그런데 `gh attestation verify`는 404였어요. Windows 서명이 실패해 출처 증명을 붙이는 publish 잡이 건너뛰어졌고, 개발자가 파일을 손으로 올렸거든요.

같은 실행의 CI 아티팩트를 받아 보니 릴리스 파일과 바이트까지 같았어요. 다만 이 대조는 아티팩트가 만료되는 2027-03-14까지만 할 수 있어요. 워크플로는 서명 비밀값이 없으면 서명을 건너뛰기도 해서 버전마다 직접 확인해야 해요.

*[그림] Actions 기록과 해시로 맞춰 본 v2.1.0 macOS 파일의 출처예요.*

*[그림] zip을 풀어 실행 없이 읽은 서명과 spctl 평가예요.*

Windows 쪽은 v2.0.0을 친구에게 빌린 EV 인증서로 서명했다고 개발자가 이슈에서 밝혔고, 지금은 SignPath로 옮기는 중이에요. 서명 주체가 버전마다 바뀔 수 있다는 뜻이라 확인이 더 중요해요.

### 직접 짠 C 코드, 그리고 열 가지 결과

libwebrtc 대신 직접 짠 C WebRTC 스택은 STUN 길이 검사와 DTLS 지문 확인을 갖췄어요. 하지만 네트워크 파서 퍼저가 없고, mbedTLS는 3.6.4에 머물러 있어요. 같은 3.6 LTS의 최신은 3.6.8이에요.

레포는 2주 됐고, 커밋 212개를 한 사람이 9일 동안 넣었어요. 외부 PR은 자동으로 닫히고 보안 공지나 외부 검토는 아직 없어요. SKILL.md는 9일에 14번 바뀌었고, 에이전트에게 공유기 설정까지 맡겨요.

확인됨 4, 우려 4, 모름 2예요. 우려는 접속 확인, LAN 모드, 클립보드와 업로드, 공급망이고, 모름은 인증 전 C 코드와 공개 검토예요. root helper, 서명, 밖으로 나가는 연결, 라이선스는 걱정할 게 없었어요.

*[그림] 열 가지 항목의 판단과 한 줄 근거예요. 확인됨 4, 우려 4, 모름 2.*

### 깔겠다면 이렇게

TailRemote에 비밀번호가 없으니 Tailscale 정책이 비밀번호 역할을 해요. 웹 UI는 `tcp:7443`, 영상은 포트가 바뀌는 `udp:*`를 쓰니, 이 둘을 내 기기에서 내 기기로만 허용하는 grant를 두는 게 첫 단계예요. 기본 "모두 허용" 규칙이 남아 있으면 이 grant는 아무것도 막지 못하니 그 규칙부터 좁혀야 해요.

예시는 Tailscale 문서의 문법으로 짠 것이고 직접 저장해 보지는 않았어요. 저장한 뒤 다른 사람 기기에서 정말 막히는지 확인해 보세요. 이 맥을 다른 사람에게 공유하는 것도 피하고요.

1. **정책 좁히기**: 7443과 UDP를 `autogroup:self`로만 열어요
2. **LAN 모드 끄기**: 기본값 그대로 두고, 켰다면 토큰도 새로 만들어요
3. **helper 끄기**: 잠금 화면까지 원격 조종이 넓어지지 않게 해요
4. **파일 확인**: 해시와 TeamIdentifier SM85ZMALZ9를 버전마다 봐요
5. **SKILL.md 고정**: 태그의 파일을 읽고 주고, 업무용 기기면 조직 정책부터 봐요

```
{
  "grants": [{
    "src": ["autogroup:member"],
    "dst": ["autogroup:self"],
    "ip":  ["tcp:7443", "udp:*"]
  }]
}
```

### 벤치마크와 다른 도구

9개 앱 비교는 개발자가 도쿄에서 벨기에까지 한 경로(왕복 240ms)에서 잰 것이고 입력 지연은 재지 않았어요. 엔진 비교의 "0.5fps, 120배" 줄은 자세한 표에 없고, "0.49MB"는 압축한 dmg와 압축 안 한 프레임워크를 견준 숫자예요.

RustDesk는 비밀번호, Moonlight는 PIN, Parsec은 계정과 MFA로 접속을 확인해요. TailRemote만 앱 안에 그 단계가 없고 Tailscale 정책에 통째로 맡겨요. 거꾸로 업체 서버도 계정도 없다는 건 TailRemote의 분명한 장점이에요. Moonlight와 Sunshine도 LAN에서는 기본으로 스트림을 암호화하지 않으니 함께 알아 두면 좋아요.

*[그림] 공식 9개 앱 벤치마크 그림(왕복 240ms, 개발자 측정).*

### 어디에 써먹을 수 있을까

- **집에 둔 개인 맥을 밖에서 볼 때** [아이디어]: 혼자 쓰는 tailnet에서 grant로 내 기기만 열고, helper와 LAN 모드는 끈 채 필요할 때만 켜요. 속도는 직접 재 봐야 알아요.
- **원격 접속 도구를 고르기 전에** [아이디어]: 누가 접속하나, 인증 전 파서, helper가 믿는 대상, 출처 증명을 다른 도구에도 물어봐요. 이 넷만 답이 나와도 고르기 쉬워요.
- **WebRTC 내부를 공부할 때** [아이디어]: TailRTC는 STUN·DTLS·SCTP를 작은 C 코드로 구현해 읽기 좋아요. 운영에 쓰려면 퍼저부터 붙여야 하고 AGPL-3.0이에요.
- **에이전트에게 원격 맥 상태를 물을 때** [아이디어]: `tailremote status`가 세션과 권한을 평문으로 보여 줘요. 고정한 SKILL.md를 주고 네트워크 설정 변경은 맡기지 않아요.

### 설치 전에 알아 둘 것

- [높음] tailnet에서 7443에 닿는 기기는 비밀번호 없이 화면과 입력을 잡아요. 정책이 기본(모두 허용)이면 다른 멤버, 태그 기기, 공유받은 사람도 들어가요.
- [중간] 세션 없이도 `GET /api/clipboard`로 클립보드를 읽고 파일을 올릴 수 있어요. 업로드 크기 제한은 찾지 못했어요.
- [중간] LAN·VPN 모드는 0.0.0.0:7444 평문 HTTP이고 쿠키 값이 곧 토큰이에요. 쓰지 않으면 꺼 두세요.
- [중간] v2.0.0과 v2.1.0에는 출처 증명이 없고 워크플로는 서명을 건너뛸 수 있어요. 받을 때마다 TeamIdentifier SM85ZMALZ9를 확인하세요.
- [낮음] 처음 실행하면 로그인 항목에 스스로 등록돼요. `tailscale serve --bg`로 연 7443 설정은 앱을 지워도 남을 수 있어요.

### 깔기 전에 확인할 것

이 글은 TailRemote를 설치·실행하지 않고 코드와 릴리스 파일만 읽었어요.

```
# TailRemote가 접속을 허락하는 기준이 되는 tailnet 기기 목록
tailscale status
# 받은 앱의 서명 주체 확인 (TeamIdentifier=SM85ZMALZ9)
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier'
```

## 세 줄 요약

- TailRemote는 맥·윈도우·리눅스 화면을 Tailscale이나 LAN 안의 브라우저로 120fps까지 보내는 원격 데스크톱 호스트예요. 이 글은 앱을 깔지도 돌리지도 않고, 소스와 v2.1.0 릴리스 파일만 읽어 열 가지를 점검했어요.
- 서명·공증, 업데이트 검증, root helper의 호출자 확인, 밖으로 나가는 연결은 깔끔했어요. 그런데 tailnet에서 7443 포트에 닿는 기기는 비밀번호 없이 바로 화면을 잡을 수 있고, v2.1.0에는 SECURITY.md가 약속한 출처 증명(attestation)이 없었어요.
- 열 가지 중 확인됨 4, 우려 4, 모름 2라서 판정은 "지금은 지켜볼 때"예요. 꼭 써야 한다면 개인 맥에서 Tailscale 정책으로 내 기기만 열어 두고, 관리받는 업무용 기기라면 조직 정책부터 확인하세요.

> **주의: 설치·실행하지 않고 코드와 릴리스 파일만 읽었어요**
>
> TailRemote는 화면 기록과 손쉬운 사용 권한을 받아 돌아가는 앱이에요. 처음 실행하면 로그인 항목에 스스로 등록되고, 원하면 root 권한 helper까지 올려요. "깔아도 괜찮을까"를 묻는 글에서 먼저 깔아 보는 건 순서가 거꾸로라서 앱·CLI·설치 스크립트를 하나도 돌리지 않았어요. 소스(main 4c511b3)를 읽고, v2.1.0 릴리스 파일은 임시 격리 폴더에 받아 열지 않은 채 해시·서명·문자열만 봤어요. 그래서 이 글에서 "의심"이라고 적은 것은 코드로 읽은 가능성일 뿐이고, 재현해 본 취약점이 아니에요.

이 레포는 만들어진 지 2주 만에 별 7,325개를 모았어요(2026-12-16 기준). "가장 빠른 원격 데스크톱", "0.5MB 호스트"라는 소개와 함께 Parsec·Moonlight·RustDesk를 앞섰다는 벤치마크가 돌았고, AI 에이전트가 읽고 설치와 설정을 대신해 주는 SKILL.md도 같이 나왔거든요.

그런데 원격 데스크톱은 깔면 내 화면과 키보드를 통째로 넘기는 물건이에요. 빠르다는 말보다 먼저 궁금했던 건 누가 이 맥에 들어올 수 있는지, 무엇이 밖으로 나가는지, 받은 파일이 정말 공개된 코드에서 나왔는지였어요. 그래서 이번 글은 기능 소개를 배경으로만 깔고 "이 맥에 깔아도 괜찮을까" 하나만 따라가요.

## TailRemote는 이런 구조예요

맥에 깔리는 호스트 앱이 ScreenCaptureKit으로 화면을 잡고, VideoToolbox로 HEVC 인코딩한 뒤 WebRTC로 브라우저에 보내요. 보는 쪽에는 앱이 필요 없어요. 같은 tailnet 안 기기에서 `https://<기기 이름>.ts.net:7443`을 열면 끝이죠. 이 주소는 호스트가 `tailscale serve`로 열어 두는 HTTPS 입구이고, 뒤쪽은 127.0.0.1:17581에만 뜬 작은 웹 서버로 이어져요.

*[그림] 공식 소개 그림. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

눈에 띄는 건 거의 모든 부품을 직접 만들었다는 점이에요. 웹 서버 TailHTTP는 Network.framework 위에 Swift로 짰고, WebRTC 스택 TailRTC는 구글 libwebrtc 대신 C11로 새로 썼어요. STUN·ICE, DTLS-SRTP, SCTP 데이터 채널까지 다 들어 있어요. 암호 처리는 mbedTLS 3.6.4를 최소 설정으로 빌드해 쓰는데, AES·SHA·타원곡선 연산은 애플 CommonCrypto로 넘기는 1,072줄짜리 접착 코드 `apple_alt.c`를 붙였고요. 호스트 패키지가 0.5MB 안팎으로 작은 이유가 이거예요.

*[그림] 공식 아키텍처 그림. 시그널링은 7443 HTTPS, 영상·입력은 P2P UDP로 직접 오가요. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

브라우저 쪽 코드도 `iceServers: []`로 STUN·TURN 서버를 하나도 쓰지 않아요(`web/session.js:358`). 중계 서버가 없으니 영상은 tailnet이나 LAN 안에서만 오가는데, 보안 쪽에서는 좋은 출발점이죠.

이 밖에 가상 디스플레이, 잠금 화면 원격 해제, 파일 끌어 놓기, 클립보드 동기화, 다른 기기 깨우기 같은 기능이 있고 `tailremote` CLI와 에이전트용 SKILL.md가 붙어 있어요. 기능 이야기는 여기까지 하고, 지금부터는 깔았을 때 내 맥에 생기는 일을 볼게요.

## 어떻게 살펴봤나

레포를 전체 이력까지 클론해서 macOS 호스트 코드와 TailRTC C 코드, 웹 뷰어, 릴리스 워크플로를 읽었어요. 글에 나오는 `파일:줄`은 main 4c511b3 기준이고, 경로를 따로 적지 않은 Swift 파일은 `macos/Sources/TailRemote/` 아래에 있어요. 이슈와 공개 토론, 공식 사이트 문서, Tailscale 문서도 함께 봤고요.

릴리스 파일은 v2.1.0 macOS용 zip·dmg·tar.xz를 GitHub 릴리스와 공식 R2 미러에서 따로 받아 격리 폴더에 두었어요. 거기서 한 일은 해시 비교, `gh attestation verify`, `codesign -dvvv`, `spctl` 평가, `otool -L`, plist와 `strings` 읽기뿐이에요. 앱은 열지 않았고 격리 속성(quarantine)도 그대로 뒀어요. dmg는 마운트하지 않았고, zip만 `ditto`로 풀어 번들 안을 들여다봤어요. 다 본 뒤 폴더는 지웠고요.

하지 않은 것도 적어 둘게요. 설치 스크립트 `macos/install.sh`, 빌드, 레포의 테스트와 벤치마크는 돌리지 않았어요. 원격 SKILL.md를 에이전트에게 읽히지 않았고, Tailscale 설정이나 macOS 권한도 손대지 않았어요. 코드를 실행하는 퍼저나 시험 하네스도 만들지 않았으니, 아래 판단은 어디까지나 "코드가 이렇게 쓰여 있다"까지예요.

## 누가 내 맥에 들어올 수 있나

원격 데스크톱 보안은 결국 이 질문으로 모여요. 코드를 따라가 보니 TailRemote에 닿는 길은 네 가지였어요.

*[그림] 소스를 읽고 직접 그린 접속 경로 그림이에요. 실행해서 확인한 그림은 아니에요.*

### tailnet 안이면 비밀번호가 없어요

기본인 Tailscale 모드에서 바깥 요청은 Tailscale Serve를 거쳐 들어와요. Serve는 요청을 127.0.0.1:17581로 넘기면서 `X-Forwarded-For`에 보낸 기기의 tailnet IP를 붙이는데, 호스트는 이 헤더로 원격 요청을 가려내요.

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

먼저 Funnel, 즉 Tailscale의 인터넷 공개 기능을 거쳐 온 요청은 403으로 막아요. 공용 인터넷에서 곧바로 들어오는 길은 코드에서 닫혀 있는 셈이에요. 그다음 Host가 `<기기>.ts.net:7443`이고 X-Forwarded-For가 있으면 원격 요청으로 받아요. 화면 세션을 여는 `/api/offer`는 그 IP가 `tailscale status`의 Peer 목록에 있는지만 확인하고요(`HostController.swift:286-290`, `TSAccess.swift:198`). 비밀번호도 PIN도, 호스트에서 "이 기기를 들일까요?" 하고 묻는 단계도 없어요.

문제는 tailnet의 Peer가 생각보다 넓다는 거예요. Tailscale 문서에 따르면 정책 파일에 접근 규칙을 따로 쓰지 않은 tailnet은 기본이 모두 허용이에요. 내 기기만이 아니라 같은 tailnet의 다른 멤버, 태그를 단 서버, 내가 이 맥을 공유해 준 바깥 사람도 7443에 닿을 수 있어요. Serve는 요청에 `Tailscale-User-Login` 같은 신원 헤더를 붙여 주는데, TailRemote 코드에서 이 헤더를 읽는 곳은 한 군데도 없었어요. 그러니 "내 계정의 기기만"처럼 사람을 가려 받을 방법이 앱 안에는 없죠.

이건 개발자가 일부러 고른 설계예요. 비밀번호를 붙여 달라는 이슈 #80에 개발자는 "Tailscale Serve authenticates through your tailnet automatically"라고 답하고 not planned로 닫았어요. 틀린 말은 아니에요. 나 혼자 쓰는 tailnet이고 공유도 태그 기기도 없다면 Tailscale 로그인 자체가 인증이 되거든요. 다만 그 전제가 깨지는 순간 TailRemote 쪽에는 남은 문이 없어요.

들어온 사람을 알아채기도 어려워요. 접속 수는 메뉴 막대 아이콘을 눌러 메뉴를 열어야 보이고(`App.swift:298`), 누가 붙었는지 목록을 보고 하나만 끊는 기능은 아직 없어요. 그 기능을 요청한 이슈 #81은 열려 있고요.

### 세션을 열지 않아도 닿는 API

화면 세션은 Peer 확인을 거치지만, 그 확인 없이 Serve 관문만 넘으면 닿는 API도 있어요. `GET /api/clipboard`는 세션과 관계없이 맥의 클립보드 텍스트를 돌려줘요(`HostController.swift:388`). 파일 업로드(`Server.swift:561`), 화면 깨우기(`HostController.swift:180`), 받아 둔 업데이트 설치(`HostController.swift:223`)도 마찬가지고요. GET 요청에는 Origin 검사도 없어요. `Server.swift:571`은 GET이 아닌 요청만 보거든요.

```
// HostController.swift:388
case ("GET", "/api/clipboard"):
    response = ["text": transfer.clipboardText()]
```

tailnet 안 누군가가 7443에 닿을 수 있다면 화면을 열지 않고도 지금 클립보드에 든 텍스트를 읽어 갈 수 있다는 뜻이에요. 비밀번호 관리자에서 복사한 값이 잠깐 머무는 곳이라 꽤 민감한 자리죠. 업데이트 설치 쪽은 서명 검증을 마치고 받아 둔 파일만 설치해서 위험이 작은 편이에요.

### 같은 맥의 다른 프로그램 (의심)

여기부터는 코드를 읽고 든 의심이에요. 실행해서 확인하지는 않았어요.

호스트는 Host 헤더가 `127.0.0.1:17581`이고 X-Forwarded-For가 없으면 그 요청을 "local"로 봐요(`Server.swift:265`). 확인하는 건 이 두 헤더뿐이고 비밀값은 없어요. 그리고 local 요청은 원격 요청보다 할 수 있는 게 많아요. `/api/status` 응답에는 LAN 모드 토큰이 들어 있고(`HostController.swift:171`), `/api/direct`로는 LAN 모드를 켤 수 있어요(`HostController.swift:229`). 함께 깔리는 CLI도 Origin 헤더 하나만 붙여서 같은 길로 호스트를 다루고요(`CLI.swift:623`).

그렇게 읽으면 이 맥에서 도는 다른 프로세스는 무엇이든 CLI 흉내를 낼 수 있어요. 같은 맥의 다른 사용자 계정이나 화면 기록 권한이 없는 스크립트가 TailRemote를 거쳐 LAN 모드를 켜고 토큰을 얻는 그림이 그려지죠. 그러면 TailRemote가 받아 둔 화면 기록·손쉬운 사용 권한을 남이 빌려 쓰게 돼요. Tailscale 문서도 localhost에만 열어 두면 조작할 수 있는 쪽이 "같은 기기의 다른 서비스"로 좁혀진다고 적는데, 뒤집어 말하면 같은 기기는 막지 못한다는 뜻이에요.

다만 이미 내 맥에서 낯선 코드가 돌고 있다면 그 자체로 꽤 나쁜 상태라는 점은 감안해야 해요. macOS가 권한별로 쳐 둔 칸막이를 TailRemote가 낮춰 주는 문제로 보면 정확해요. 이 맥에 다른 사용자 계정이 없고 정체 모를 프로그램을 돌리지 않는다면 우선순위는 낮아요.

### LAN·VPN 모드는 평문 HTTP예요

Tailscale 없이 같은 공유기나 다른 VPN에서 붙고 싶을 때 쓰는 Direct Network 모드가 있어요. 켜면 0.0.0.0:7444에 평문 HTTP 서버가 열리고(`Server.swift:209`), 접속할 때는 호스트가 만든 토큰을 내야 해요.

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

토큰 자체는 튼튼해요. `SecRandomCopyBytes`로 16바이트, 그러니까 128비트를 뽑고 비교는 상수 시간으로 해요(`DirectNetwork.swift:37-46`). IP마다 60초에 다섯 번 틀리면 막히기도 하고요(`Server.swift:89-90`). 무작위로 맞힐 수는 없는 수준이에요. 반환값을 확인하지 않는 점이 걸리긴 하지만, 실제로 실패할 일은 거의 없는 API예요.

걸리는 건 토큰을 나르는 방식이에요. 로그인하면 `tr_direct` 쿠키에 토큰 그 자체를 담는데 Secure 표시가 없고, 연결도 평문 HTTP예요. 같은 와이파이에서 패킷을 볼 수 있는 사람이라면 토큰을 그대로 주울 수 있고 웹 UI와 시그널링 내용도 볼 수 있어요. 영상은 DTLS-SRTP로 암호화되지만, 그 연결의 인증서 지문이 평문 시그널링에 실려 오니 중간에서 바꿔치기할 여지도 생겨요. 이 마지막 부분은 의심이고 확인하지 않았어요. 토큰은 `~/Library/Application Support/TailRemote/settings.json`에 평문으로 저장돼요(`DirectNetwork.swift:227`).

SECURITY.md는 이 모드에 "optional TLS"가 있다고 적었는데, 이슈 #61에서 개발자가 낡은 문구라고 인정했어요. dev 브랜치에서는 고쳤지만 main의 SECURITY.md 8번째 줄은 아직 그대로예요. 지금은 TLS 선택지가 없다고 보는 게 맞아요. 다행히 이 모드는 기본으로 꺼져 있으니, 쓸 일이 없으면 끈 채로 두면 돼요.

## 인증 전에 열려 있는 C 코드

TailRTC 같은 직접 짠 C 코드에서 가장 무서운 곳은 인증 전에 들어오는 패킷을 읽는 부분이에요. 원격에서 보낸 바이트를 처음 만나는 자리라 경계 검사 하나만 빠져도 메모리 오류로 이어지거든요.

*[그림] 공식 스택 그림. TailRTC와 TailHTTP가 libwebrtc와 웹 프레임워크 자리를 대신해요. 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

읽어 본 범위에서는 기본기가 보였어요. STUN 파서는 속성 길이를 메시지 끝과 비교하고(`tailrtc/src/ice_stun.c:391-393`), USERNAME과 MESSAGE-INTEGRITY가 모두 있어야 요청을 받아요(`ice_stun.c:485`). DTLS는 상대 인증서 지문을 SDP에 적힌 값과 비교해 다르면 연결을 끊어요(`tailrtc/src/dtls.c:499`). 검사에 실패하면 닫히는 쪽, 흔히 말하는 fail closed예요. CI는 TailRTC 단위 테스트를 ASan·UBSan, 즉 메모리 오류와 정의되지 않은 동작을 잡는 도구로 돌리고요(`.github/workflows/ci-checks.yml:47-73`).

그래도 이 항목은 "모름"으로 뒀어요. 우선 네트워크 파서용 퍼저가 없어요. `LLVMFuzzerTestOneInput`을 찾아봤는데 0건이었고, 이름에 fuzz가 붙은 건 UI 스모크 테스트 `tests/macos/ui_smoke_fuzz.py`뿐이었어요. 무작위 패킷을 대량으로 넣어 보는 시험은 아직 없다는 뜻이에요.

mbedTLS 버전도 걸려요. `tailrtc/scripts/build_mbedtls_min.sh:9,12`는 3.6.4를 SHA-256까지 고정해 받는데, 같은 3.6 LTS의 최신은 2026-11-16에 나온 3.6.8이에요. 그 사이 3.6.5부터 3.6.8까지 DTLS·X.509·ECDH 관련을 포함한 보안 공지가 여럿 붙었고요. 최소 설정이라 상당수 기능이 빠져 있을 수 있고 재협상 기능도 켜져 있지 않았지만, 어느 공지가 TailRemote에 닿는지는 하나씩 따져 봐야 알 수 있어요. 암호 연산을 CommonCrypto로 넘기는 1,072줄 접착 코드도 마찬가지예요. 직접 짠 암호 코드는 외부 검토가 필요한 종류인데, 그런 검토 흔적은 찾지 못했어요.

웹 응답에는 CSP 헤더가 없었어요. X-Frame-Options DENY와 nosniff는 있고요. 덧붙이면 이 공격 면은 tailnet이나 LAN 안에서만 닿아요. 인터넷 전체에 열린 파서가 아니니 위험의 크기는 그만큼 줄어요.

## root helper와 macOS 권한

원격 잠금 해제를 켜면 TailRemote는 같은 바이너리를 `--daemon` 옵션으로 root LaunchDaemon에 등록해요. `macos/Packaging/com.reddawn.tailremote.daemon.plist`에 RunAtLoad와 KeepAlive가 켜져 있어서 부팅 때 뜨고 꺼지면 다시 떠요. 잠금 화면에는 일반 앱이 키를 넣을 수 없으니 root 프로세스가 대신 넣는 구조예요.

root로 도는 만큼 누가 helper에게 말을 걸 수 있는지가 중요한데, 여기는 잘 만들어져 있었어요. 소켓 파일 `/var/run/tailremote/input.sock`은 0666 권한이라 누구나 연결은 할 수 있어요(`Platform/PrivilegedInputDaemon.swift:322`). 대신 연결한 쪽의 audit token을 꺼내 그 프로세스의 코드 서명이 helper 자신의 지정 요구 사항(designated requirement)과 맞는지 보고, 아니면 끊어요.

```
// Platform/PrivilegedInputDaemon.swift:355-367 (줄임)
guard getsockopt(fd, SOL_LOCAL, LOCAL_PEERTOKEN, &token, &len) == 0, ... else { return false }
let attrs = [kSecGuestAttributeAudit: tokenData] as CFDictionary
guard SecCodeCopyGuestWithAttributes(nil, attrs, [], &peerCode) == errSecSuccess,
      let peerCode else { return false }
return SecCodeCheckValidity(peerCode, [], requirement) == errSecSuccess
```

서명이 같은 TailRemote만 입력을 보낼 수 있다는 뜻이에요. 맥 비밀번호를 저장하는 코드도 없었어요. `password`와 `keychain`으로 찾아봐도 화면 문구 말고는 걸리지 않았거든요. helper는 잠금 화면에 키를 넣어 줄 뿐이고, 비밀번호는 원격에서 사람이 직접 쳐야 해요. 이 기능은 설정에서 켜야만 등록되고(`HubViewModel.swift:505`) 기본은 꺼져 있어요.

다만 helper가 믿는 대상은 "서명이 맞는 TailRemote"예요. TailRemote를 원격에서 조종하는 사람은 잠금 화면에도 키를 넣을 수 있다는 뜻이니, helper를 켜면 앞에서 본 접속 범위가 잠금 화면까지 넓어져요. 쓸 일이 없으면 켜지 않는 게 낫죠.

앱이 받는 권한은 원격 데스크톱이라면 원래 필요한 것들이에요. 화면 기록이 있어야 화면을 보내고, 손쉬운 사용이 있어야 입력을 넣죠. 처음 실행하면 로그인 항목에 스스로 등록된다는 점(`App.swift:69`)은 알아 두면 좋아요. 끄지 않으면 로그인할 때마다 떠서 접속을 기다리니까요.

## 파일 전송과 클립보드

브라우저에서 파일을 끌어 놓으면 맥으로 올라가요. 원격에서 보낸 경로를 맥 파일 시스템에 쓰는 부분이라 `../` 같은 경로 조작으로 엉뚱한 곳에 쓰는 버그가 흔히 나는 자리예요. TailRemote는 상대 경로를 조각마다 검사해서 `..`, `.`, 빈 조각, 콜론, 역슬래시, 제어 문자를 거부하고 깊이 32단계, 길이 1,024자로 제한해요(`Platform/PlatformTransfer.swift:102-127`). 파일은 `O_EXCL`로 새로 만들어서 있는 파일을 덮어쓰지 않고요(`PlatformTransfer.swift:620`). 이 부분은 꼼꼼했어요.

아쉬운 건 크기 제한이에요. 클립보드 텍스트는 2MB로 막아 두었는데, 업로드 전체 크기 제한은 찾지 못했어요. 7443에 닿는 누군가가 세션 없이 큰 파일을 계속 올려 디스크를 채울 수 있다는 의심이 남아요.

클립보드는 화면 세션이 있는 동안 0.5초마다 바뀌었는지 보고 브라우저 쪽과 맞춰요(`PlatformTransfer.swift:47-59`). 편하긴 한데, 원격으로 보는 동안 맥에서 복사한 비밀번호가 상대 브라우저로 넘어간다는 뜻이기도 해요. 앞에서 본 대로 `GET /api/clipboard`는 세션 없이도 읽히고요.

## 밖으로 나가는 연결은 한 곳이었어요

SECURITY.md의 "zero telemetry"라는 말은 코드와 바이너리로 확인할 수 있었어요. 앱 실행 파일에서 주소처럼 생긴 문자열을 모두 뽑아 보면 이래요.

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

실제로 접속하는 곳은 업데이트 매니페스트 `https://updates.tailremote.com/latest.json` 하나예요(`Updater.swift:10`). 앱이 뜨고 6초 뒤에 한 번, 그다음엔 하루 한 번 확인해요(`Updater.swift:103-113`). 나머지는 문서 링크, Tailscale 관리 화면 안내 링크, RTP 헤더 확장 이름처럼 접속하지 않는 문자열이에요. 분석·크래시 수집 도구 이름도 찾아봤는데, 걸린 건 "sEntry" 두 건뿐이었어요. 브라우저의 파일 끌어 놓기 API `webkitGetAsEntry` 안의 글자라 Sentry와는 관계없죠. 이 밖에 tailnet 안의 다른 TailRemote 호스트에게 깨우기를 부탁하는 HTTPS 요청이 있지만 tailnet 밖으로는 나가지 않아요.

업데이터도 조심스럽게 짜여 있어요. 새 버전이 있어도 바로 깔지 않고 "있어요" 상태만 보여 줘요. 설치할 때는 받은 파일을 매니페스트의 SHA-256과 비교하고, `codesign --verify --deep --strict`로 서명을 검사한 뒤, 지금 앱과 Team ID가 같은지 확인해요(`Updater.swift:494-602`). 한 가지만 짚으면 Team ID 비교는 지금 설치된 앱에 진짜 Team ID가 있을 때만 해요(`Updater.swift:582-583`). 서명 없는 빌드를 깔았다면 이 검사가 빠지니 공식 서명 빌드를 쓰는 게 좋아요.

업데이터 버그도 하나 있었어요. 이슈 #27에 따르면 Homebrew 심볼릭 링크로 앱을 띄운 상태에서 업데이트하면 `/opt/homebrew/bin` 폴더가 지워지는 일이 있었대요. v2.1.0에서 고쳐졌지만, 파일을 옮기고 지우는 코드에서 난 실수는 이렇게 크게 번질 수 있다는 걸 보여 준 사례예요.

## 릴리스 파일을 열지 않고 확인했어요

코드가 괜찮아도 받은 파일이 그 코드에서 나왔는지는 따로 봐야 해요. v2.1.0 macOS 파일을 GitHub 릴리스와 공식 R2 미러에서 각각 받아 비교했어요.

### 해시는 맞았어요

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

릴리스에 함께 올라온 SHA256SUMS.txt와 받은 zip·tar.xz·dmg의 해시가 맞았고, GitHub와 R2 미러의 파일도 바이트까지 같았어요. 다만 SHA256SUMS.txt도 같은 곳에서 받는 파일이라, 이것만으로는 "올린 사람이 올린 그대로"까지만 알 수 있어요.

### 출처 증명은 없었어요

```
gh attestation verify TailRemote-2.1.0-arm64.zip -R LewisOrton/tailremote
```

*실행 결과*

```
Error: HTTP 404: Not Found (https://api.github.com/repos/LewisOrton/tailremote/attestations/sha256:3f8b22af…?per_page=30&predicate_type=https%3A%2F%2Fslsa.dev%2Fprovenance%2Fv1)
```

SECURITY.md는 공식 릴리스에 "GitHub build provenance attestations"가 붙는다고 적어요. 출처 증명은 이 파일이 어느 레포의 어느 워크플로에서 빌드됐는지 GitHub가 서명해 주는 기록인데, zip·dmg·SHA256SUMS.txt 세 파일 모두 404였어요. 이유는 GitHub Actions 기록에 있었어요. 릴리스 워크플로는 빌드 잡이 끝나면 publish 잡에서 릴리스를 만들고 출처 증명을 붙여요(`.github/workflows/release.yml:427-433`). 그런데 v2.1.0 실행 49397870921에서는 Windows SignPath 서명이 실패해 publish 잡이 통째로 건너뛰어졌어요. v2.0.0 실행 48918735719도 같았고요. 두 릴리스는 개발자가 직접 만들고 파일을 손으로 올렸어요. 그 앞의 v1.2.2는 github-actions[bot]이 만들었고요.

### 그래도 CI 빌드와 같은 파일이었어요

손으로 올렸다면 CI가 만든 파일과 같은지 궁금해지죠. 같은 실행의 build-macos 잡은 성공해서 macos-arm64 아티팩트를 남겼어요. 그 아티팩트를 받아 해시를 보니 릴리스 파일 세 개와 바이트까지 같았어요.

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

그러니 v2.1.0 macOS 파일은 공개 소스 커밋 468951d를 GitHub 호스트 러너에서 빌드한 결과물이 맞아요. 태그 v2.1.0이 가리키는 b553371은 이 커밋에서 CHANGELOG 한 줄만 바뀐 커밋이고요. 아쉬운 건 이 대조가 아티팩트 만료일인 2027-03-14가 지나면 다시 할 수 없다는 점이에요. 출처 증명이 있었다면 언제든 명령 한 줄로 끝났을 일이죠.

*[그림] v2.1.0 macOS 파일이 어디서 왔는지 Actions 기록과 해시로 맞춰 본 흐름이에요.*

### 서명과 공증은 정상이었어요

zip을 `ditto`로 풀고, 앱 번들은 열지 않은 채 서명만 읽었어요.

*[그림] v2.1.0 zip을 풀어 실행 없이 읽은 서명 정보예요. 격리 폴더 경로는 가렸어요.*

Developer ID Application 인증서(Red Dawn Digital LLC, Team ID SM85ZMALZ9)로 서명됐고, hardened runtime이 켜져 있고(flags=runtime), 공증 티켓도 붙어 있어요. entitlements는 하나도 없었어요. JIT 허용이나 라이브러리 검증 끄기처럼 hardened runtime을 느슨하게 만드는 예외를 전혀 요청하지 않았다는 뜻이에요. `spctl` 평가는 "Notarized Developer ID"로 통과했고, `otool -L`로 본 링크 대상도 시스템 프레임워크뿐이었어요. 실행 파일은 arm64 하나에 1,303,088바이트였고요.

걸리는 건 릴리스 워크플로가 서명·공증용 비밀값이 없으면 그 단계를 건너뛰고 계속 간다는 점이에요(`release.yml:86-88`, `release.yml:108-110`). 이슈 #62에서 지적됐고 개발자는 v2.2에서 고치겠다고 답했어요. 그때까지는 받는 버전마다 서명을 직접 확인해야 해요. Windows 쪽은 v2.0.0을 친구에게 빌린 EV 인증서로 서명했다고 개발자가 이슈 #31에서 밝혔고, 지금은 SignPath로 옮기는 중이에요.

## 프로젝트 쪽 사정

코드와 파일 말고 프로젝트 자체도 봤어요. 레포는 2026-12-02에 만들어졌고, 공개 이력은 2026-12-07의 "TailRemote v1.0.0" 커밋 하나에서 시작해요. 그 앞의 개발 과정은 레포에 없어요. 12월 15일까지 9일 동안 커밋 212개가 쌓였는데 많은 날은 하루 49개였어요. 작성자는 모두 개발자 한 사람이고 서명된 커밋은 없어요. 외부 PR은 `close-prs.yml` 워크플로가 자동으로 닫아서 0건이고, 같은 기간에 릴리스가 9개 나왔어요.

빠르게 움직이는 건 장점이기도 해요. 이슈를 올리면 금방 답이 달리고 고친 버전이 나오거든요. 하지만 보안 쪽에서 보면 바뀌는 속도를 검토가 따라가기 어렵다는 뜻이에요. 한 사람이 하루 수십 커밋을 넣는 C 네트워크 코드와 업데이터를 다른 누군가 본다는 흔적은 찾지 못했어요. 액션은 모두 SHA로 고정돼 있는데, macOS 빌드 잡의 `brew install esbuild xz`는 버전이 고정돼 있지 않은 것도 눈에 띄었고요(`release.yml:128`). 이슈 #56에는 이런 하드닝 제안이 모여 있어요.

### SKILL.md는 에이전트에게 많은 걸 맡겨요

TailRemote에는 에이전트가 읽고 설치·진단을 대신해 주는 SKILL.md가 있어요. 공식 사이트의 `https://tailremote.com/SKILL.md`와 레포의 SKILL.md는 2026-12-16에 받아 보니 같은 파일이었어요(sha256 97ce0d50…). 그런데 이 파일은 9일 동안 14번 바뀌었어요. 원격 주소를 에이전트에게 그대로 읽히면 다음에 무엇이 쓰여 있을지는 읽는 그 순간에야 알게 돼요.

내용도 가벼운 문서는 아니에요. 연결이 안 되면 공유기 관리 화면을 열어 UPnP나 IPv6를 켜도록 돕게 하고, 방화벽과 VPN 경로를 고치게 해요. "개인·가정 네트워크에서만 바꾸고 회사나 관리 네트워크에서는 하지 말 것", "바꾸기 전에 묻고 하나씩 바꿀 것" 같은 안전 문구가 함께 있는 건 좋았어요(`SKILL.md:55`). 그래도 에이전트에게 네트워크 설정을 맡기는 문서라는 점은 변하지 않아요. 레포에 별을 달아 달라는 부탁은 사용자에게 먼저 물어보라고 적혀 있고요.

### 공개된 보안 이야기와 라이선스

GitHub Security Advisories에 공개된 공지는 0건이고 CVE 검색에도 걸리는 게 없었어요. Hacker News와 Reddit에서도 TailRemote 보안을 따진 글은 찾지 못했고, X에는 소개 글이 대부분이었어요. 2주 된 프로젝트라 자연스러운 일이지만 "문제가 없다"보다는 "아직 아무도 제대로 들여다보지 않았다"에 가까워요. SECURITY.md는 비공개 취약점 신고 창구를 열어 두고 48시간 안에 답하겠다고 적어 두었어요.

라이선스는 AGPL-3.0이에요. 내 맥에 깔아 쓰기만 하면 부담이 거의 없어요. 고쳐서 네트워크 서비스로 남에게 제공하면 소스 공개 의무가 생기는 라이선스라, 제품에 넣으려면 따로 따져 봐야 하고요. 공식 사이트에는 상용 라이선스 문의 메일 주소가 있어요.

## 열 가지를 점검한 결과

여기까지 본 것을 표 하나로 모았어요. 확인됨은 코드와 파일로 봤고 걱정할 게 없었다는 뜻, 우려는 확인한 사실이 위험으로 이어질 수 있다는 뜻, 모름은 판단에 필요한 근거가 정적 분석 밖에 있다는 뜻으로 썼어요.

| 항목 | 판단 | 근거 |
| --- | --- | --- |
| 1. 누가 접속하나 | 우려 | tailnet에서 7443에 닿으면 비밀번호 없이 화면 세션. 신원 헤더 안 읽음, 세션 목록 없음. `Server.swift:265-271`, `HostController.swift:286-290`, 이슈 #80·#81 |
| 2. LAN·VPN 모드 | 우려 | 0.0.0.0:7444 평문 HTTP, 쿠키 값이 곧 토큰. 토큰은 128비트에 실패 제한. `Server.swift:209·419-421`, `DirectNetwork.swift:31-46` |
| 3. 인증 전 공격 면 | 모름 | 경계 검사와 지문 확인은 있음. 퍼저 없음, mbedTLS 3.6.4 고정. `ice_stun.c:391-393·485`, `dtls.c:499` |
| 4. root helper | 확인됨 | 선택 기능, audit token으로 호출자 코드 서명 확인, 비밀번호 저장 없음. `PrivilegedInputDaemon.swift:355-367` |
| 5. 서명과 macOS 권한 | 확인됨 | Developer ID, 공증, hardened runtime, entitlements 없음, spctl 통과 |
| 6. 파일·클립보드 | 우려 | 경로 검사와 덮어쓰기 방지는 탄탄. 세션 없이 클립보드 읽기·업로드가 열림, 업로드 크기 제한 못 찾음. `HostController.swift:388`, `PlatformTransfer.swift:102-127·620` |
| 7. 밖으로 나가는 연결 | 확인됨 | 업데이트 확인 한 곳뿐, 분석·크래시 수집 없음, STUN·TURN 없음. `Updater.swift:10·103-113`, `web/session.js:358` |
| 8. 공급망 | 우려 | macOS 파일은 CI 빌드와 같지만 v2.0.0·v2.1.0 출처 증명 없음, 서명 단계 생략 가능, 2주 된 1인 프로젝트. `release.yml:86-88·427-433`, 이슈 #31·#62 |
| 9. 공개된 보안 이야기 | 모름 | 보안 공지·CVE 0건, 외부 감사나 공개 검토 없음 |
| 10. 라이선스 | 확인됨 | AGPL-3.0, 설치해 쓰기만 하면 부담 거의 없음 |

*[그림] 같은 내용을 한 장으로. 확인됨 4, 우려 4, 모름 2예요.*

## 원격 데스크톱이라서, TailRemote라서

위험을 둘로 나눠 보면 판단이 쉬워져요. 앞쪽은 어떤 원격 데스크톱을 깔아도 생기는 위험이고, 뒤쪽은 TailRemote가 고른 방식 때문에 생기는 위험이에요.

### 어떤 원격 데스크톱이든 생기는 위험

- 화면 기록과 손쉬운 사용 권한을 받아요. 접속한 사람은 화면에 보이는 걸 다 보고, 내가 할 수 있는 일을 다 할 수 있어요.
- 접속 경로 하나가 뚫리면 다른 보안 장치는 소용이 없어요. 디스크 암호화도 로그인된 맥 앞에서는 아무 일도 하지 않죠.
- 늘 켜져서 접속을 기다려요. 자동 시작, 깨우기, 잠금 해제 같은 편의 기능은 공격받을 수 있는 시간을 늘려요.
- 클립보드와 파일 동기화는 비밀값이 새는 통로가 될 수 있어요.
- 관리받는 업무용 기기라면 원격 접속 도구 자체가 정책에 걸릴 수 있어요.

### TailRemote라서 생기는 위험

- tailnet에서 7443에 닿는 기기는 비밀번호·PIN·기기 승인 없이 들어와요. 사람을 가리는 일은 전적으로 Tailscale 정책 몫이에요.
- 세션 없이도 클립보드 읽기와 파일 업로드가 열려 있고, 접속자를 보고 하나씩 끊는 화면이 없어요.
- LAN·VPN 모드는 평문 HTTP에 쿠키 값이 곧 토큰이에요.
- 같은 맥의 다른 프로세스가 "local"로 행세할 수 있다는 의심이 있어요.
- 직접 짠 C WebRTC 스택과 암호 접착 코드에 퍼저가 없고, mbedTLS는 3.6.4에 머물러 있어요.
- 최근 두 릴리스는 출처 증명 없이 손으로 올라왔고, 워크플로는 서명을 건너뛸 수 있어요. 2주 된 1인 프로젝트이기도 하고요.

반대로 TailRemote가 다른 도구보다 나은 점도 분명해요. 업체 서버나 중계 서버를 거치지 않고 계정도 없어요. 밖으로 나가는 연결은 업데이트 확인 하나뿐이고요. 인터넷 쪽에 열린 입구가 없다는 건 원격 데스크톱에서 큰 장점이에요.

## 깔겠다면 이렇게

그래도 써 보고 싶다면 아래 순서를 권해요. 개인 맥 기준이에요.

### 1. Tailscale 정책으로 내 기기만 열어요

가장 중요한 단계예요. TailRemote에 비밀번호가 없으니 Tailscale 정책이 비밀번호 역할을 해요. README와 SKILL.md에 따르면 웹 UI는 `tcp:7443`, 영상은 포트가 그때그때 바뀌는 P2P UDP(`udp:*`)를 써요. 이 둘을 내 기기에서 내 기기로만 허용하는 grant를 두면 돼요.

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

`autogroup:self`는 접속하는 사람과 같은 사용자가 로그인한 기기를 뜻해요. 그래서 다른 멤버의 기기나 태그 기기는 여기 걸리지 않아요. 주의할 점이 몇 가지 있어요. 정책 파일에 기본 "모두 허용" 규칙이 남아 있으면 이 grant는 아무것도 막지 못해요. 그 규칙을 좁히면 tailnet의 다른 서비스 접근도 같이 바뀌니, 지금 쓰는 다른 규칙부터 정리해야 해요. 이 맥을 다른 사람에게 공유(Share)하는 것도 피하세요. 공유받은 사람도 그 기기에 닿거든요. 위 예시는 Tailscale 문서의 문법으로 제가 짠 것이고 직접 저장해 보지는 않았어요. 관리 콘솔이 저장할 때 문법을 검사해 주니, 저장한 뒤 다른 기기에서 정말 막히는지 확인해 보세요.

### 2. LAN·VPN 모드는 꺼 둬요

기본으로 꺼져 있어요. 켜면 0.0.0.0:7444에 평문 HTTP가 열리니 Tailscale만 쓴다면 건드리지 않는 게 좋아요. 잠깐 켰다면 끌 때 토큰도 새로 만들어 두세요. 이슈 #6의 답에 따르면 토큰을 다시 만들면 예전 토큰은 더 쓸 수 없어요.

### 3. 잠금 해제 helper는 켜지 않아요

켜면 root LaunchDaemon이 등록돼요. 잘 만들어져 있지만 원격 조종 범위를 잠금 화면까지 넓혀요. 이미 켰다면 앱 설정에서 끄고, 시스템 설정의 로그인 항목 및 확장 프로그램에서 백그라운드 항목이 남아 있지 않은지 확인하세요.

### 4. 받은 파일을 확인하고 열어요

버전을 받을 때마다 아래를 확인해요. TeamIdentifier가 SM85ZMALZ9가 아니거나 서명이 없으면 열지 마세요. 서명 단계를 건너뛸 수 있는 워크플로라 버전마다 달라질 수 있거든요. 출처 증명이 다시 붙으면 마지막 명령도 통과할 거예요. v2.1.0은 지금 404가 나와서, 서명과 공증 확인에서 멈출 수밖에 없어요.

```
grep arm64 SHA256SUMS.txt | shasum -a 256 -c -
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier|flags'
spctl -a -vvv -t exec TailRemote.app
gh attestation verify TailRemote-<버전>-arm64.zip -R LewisOrton/tailremote
```

### 5. 에이전트에게는 고정한 SKILL.md를 줘요

원격 주소 대신, 받은 버전의 태그에 있는 SKILL.md를 내려받아 먼저 읽어 보고 그 파일을 에이전트에게 주세요. v2.1.0이라면 `https://raw.githubusercontent.com/LewisOrton/tailremote/v2.1.0/SKILL.md`예요. 공유기나 방화벽을 바꾸는 단계는 에이전트에게 맡기지 말고 직접 승인하고요.

### 6. 업무용 기기라면 조직 정책부터

회사나 학교가 관리하는 기기라면 원격 접속 도구 설치, 개인 tailnet 연결, 화면 기록 권한 부여가 정책으로 막혀 있거나 허락이 필요한 경우가 많아요. 깔기 전에 그 조직의 보안 규칙부터 확인하세요. 이 글의 조건들도 모두 개인 맥을 기준으로 한 거예요.

### 7. 쓰는 동안과 지울 때

안 쓸 때는 호스트를 끄고(`tailremote stop`) 로그인 항목 자동 시작도 꺼 두면 노출 시간이 줄어요. 메뉴 막대에서 접속 수도 가끔 확인하고요. 지울 때는 앱이 `tailscale serve --bg`로 열어 둔 7443 설정도 내려야 해요. 코드에서 이 설정을 지우는 부분은 찾지 못했어요. `tailscale serve status`로 남아 있는지 보고, Tailscale CLI 문서대로 `tailscale serve --https=7443 off`로 끄면 돼요.

## 벤치마크는 이렇게 읽어요

README의 숫자는 크게 두 묶음이에요. 원격 데스크톱 앱 9개를 견준 실사용 벤치마크와, TailRTC를 구글 libwebrtc와 맞붙인 엔진 벤치마크요. 둘 다 이번에 다시 재 보지 않았고, 공개 자료를 읽은 결과예요.

*[그림] 공식 9개 앱 벤치마크 그림(왕복 240ms). 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

9개 앱 비교는 개발자가 직접 잰 것이고, 측정 레포 LewisOrton/remote-desktop-benchmark는 2026-12-13에 만들어졌어요. 조건은 경로 하나예요. 도쿄에서 벨기에에 있는 Windows 호스트까지 왕복 240ms, 1440p60이요. 측정 항목에 입력 지연은 없어요. 원격 데스크톱의 체감을 크게 좌우하는 게 "눌렀을 때 얼마나 빨리 반응하나"인데, 그건 이 표로 알 수 없어요. 같은 조건을 다른 사람이 다시 잰 결과도 아직 찾지 못했고요.

*[그림] 공식 TailRTC 대 libwebrtc 그림(Apple M3 Pro). 출처: TailRemote 레포 docs/assets (AGPL-3.0)*

엔진 벤치마크는 Apple M3 Pro에서 같은 libwebrtc 수신기를 두고 송신 쪽만 TailRTC와 libwebrtc로 바꿔 잰 결과예요. 1440p120 HEVC 정상 상태 p99 지연이 11.7ms 대 87.3ms로 나와요. 비교 틀은 공정해 보이는데, 읽을 때 걸리는 게 두 가지 있어요.

하나는 README 표의 "1440p60 H.264 Clean LAN, 60.0fps 대 0.5fps(120배)" 줄이에요. 이 줄은 `tailrtc/README.md`의 자세한 표에서 찾지 못했어요. libwebrtc가 깨끗한 LAN에서 0.5fps라면 설정 문제부터 의심하게 되는 숫자라, 근거를 확인할 수 있을 때까지는 빼고 읽는 게 좋아요. 다른 하나는 "0.49 MB 대 12.1 MiB"예요. 이건 압축된 서명 dmg와 압축하지 않은 WebRTC.framework를 비교한 거예요. 제가 받은 v2.1.0 앱의 실행 파일은 1,303,088바이트, 약 1.3MB였어요. 여전히 작지만 같은 잣대는 아니죠.

정리하면 "TailRemote가 빠르다"는 말은 그럴 수 있지만, 지금 숫자는 개발자가 혼자 잰 경로 하나와 엔진 단위 실험이에요. 내 네트워크에서 입력 지연을 직접 재 보기 전에는 판단을 미루는 게 맞아요. 그리고 이 글의 질문인 "깔아도 되나"에는 속도가 답이 되지 않아요.

## 비슷한 도구와 견주면

README에도 비교표가 있지만 크기와 기능 위주예요. 여기서는 보안과 관련된 칸만 골라 각 도구의 공식 문서로 다시 맞춰 봤어요. TailRemote 칸은 이 글에서 읽은 코드 기준이에요.

|  | TailRemote | RustDesk | Moonlight + Sunshine | Parsec |
| --- | --- | --- | --- | --- |
| 처음 접속할 때 확인 | 없음. tailnet 접근이 곧 허락 (LAN 모드는 토큰) | 일회용 또는 고정 비밀번호 | 처음 짝지을 때 PIN 입력, Sunshine 웹 UI는 관리자 계정 | Parsec 계정 로그인, MFA 지원 |
| 연결 경로 | P2P, 중계 없음 (tailnet·LAN 안) | 직접 연결, 안 되면 중계 서버(hbbr) | LAN 또는 VPN으로 직접 | P2P, 팀 요금제는 중계 선택 가능 |
| 스트림 암호화 | WebRTC DTLS-SRTP, Tailscale 모드는 WireGuard 위 | 종단 간 암호화(NaCl) | Sunshine 기본값: LAN 암호화 끔(0), WAN은 클라이언트가 지원하면 켬(1) | 256비트 AES 종단 간, 웹 세션은 DTLS |
| 서버 운영 | 필요 없음 | ID·중계 서버 자체 호스팅 가능 | 필요 없음 | 업체 서비스 |
| 보는 쪽 | 아무 브라우저 | 전용 앱 | Moonlight 앱 | 전용 앱, 웹 세션 |

표를 보면 TailRemote만 앱 안에 접속 확인 단계가 없어요. 대신 Tailscale이라는 바깥 장치에 그 일을 통째로 맡기죠. 내 tailnet을 내가 관리하고 정책을 좁혀 둘 수 있다면 나쁘지 않은 선택이에요. 반대로 Tailscale 정책을 손대 본 적이 없다면, 비밀번호나 PIN을 요구하는 도구가 실수했을 때 덜 위험해요. Moonlight + Sunshine도 LAN에서는 기본으로 스트림을 암호화하지 않는다는 점은 함께 알아 두면 좋아요.

## 어디에 써먹을 수 있을까

여기 적는 활용은 모두 직접 해 보지 않은 아이디어예요. 이 글에서는 아무것도 설치하지 않았으니까요.

### 집에 둔 개인 맥을 밖에서 잠깐 볼 때 (아이디어)

나 혼자 쓰는 tailnet에 집 맥과 노트북·태블릿만 있다면 TailRemote의 설계 전제가 그대로 맞아요. 앞의 grant로 내 기기만 열고, helper와 LAN 모드는 끈 채 필요할 때만 호스트를 켜는 식이에요. 빠른지는 내 네트워크에서 입력 지연을 직접 재 봐야 알 수 있어요.

### 원격 데스크톱 도구를 고르기 전 점검표로 (아이디어)

이 글의 열 가지 질문은 TailRemote에만 쓰는 게 아니에요. 누가 접속하나, 인증 전에 무엇을 파싱하나, 특권 helper는 누구를 믿나, 릴리스에 출처 증명이 있나를 다른 원격 접속 도구에도 그대로 물어볼 수 있어요. 어느 도구든 이 넷만 답이 나오면 판단이 꽤 쉬워져요.

### WebRTC 내부 구조를 공부할 때 (아이디어)

TailRTC는 STUN·ICE, DTLS-SRTP, SCTP를 작은 C 코드로 구현해서 libwebrtc보다 훨씬 읽기 쉬워요. 프로토콜이 실제로 어떻게 돌아가는지 따라가는 교재로 좋아 보여요. 다만 운영 코드에 가져다 쓰려면 퍼저부터 붙여야 하고, AGPL-3.0이라는 점도 감안해야 해요.

### 에이전트에게 원격 맥 상태를 묻게 할 때 (아이디어)

`tailremote status`는 주소·디스플레이·권한·접속 중인 세션을 평문으로 보여 줘서 에이전트가 읽기 좋아요. 고정한 SKILL.md와 함께 쓰면 "지금 누가 붙어 있나" 같은 질문을 맡길 수 있을 거예요. 네트워크 설정을 바꾸는 단계는 빼고요.

## 마치며

"이 맥에 깔아도 괜찮을까"에 대한 지금의 답은 "기다려 보는 게 좋아요"예요. 코드는 생각보다 단정했어요. 서명과 공증, 업데이트 검증, root helper의 호출자 확인, 밖으로 나가는 연결은 걱정할 게 없었고 파일 경로 검사도 꼼꼼했어요. 그런데 접속 확인을 전부 Tailscale에 맡기는 설계라 tailnet 정책을 좁히지 않은 맥에서는 7443에 닿는 누구나 화면을 잡을 수 있어요. 최근 릴리스는 약속한 출처 증명 없이 올라왔고, 직접 짠 C 네트워크 코드는 아직 아무도 두드려 보지 않았어요. 2주 동안 하루 수십 커밋이 들어간 1인 프로젝트이기도 하고요.

출처 증명이 다시 붙고 접속 확인이나 세션 목록 같은 장치가 생긴 뒤, 바깥의 검토가 몇 번 쌓이면 다시 볼 만해요. 그 전에 꼭 써야 한다면 개인 맥에서 "깔겠다면 이렇게"의 조건을 지키고, 관리받는 업무용 기기라면 조직 정책부터 확인하세요. 깔기 전에 이 두 가지만 확인해 봐도 판단이 훨씬 쉬워져요.

```
# TailRemote가 접속을 허락하는 기준이 되는 tailnet 기기 목록
tailscale status
# 받은 앱의 서명 주체 확인 (TeamIdentifier=SM85ZMALZ9)
codesign -dvvv TailRemote.app 2>&1 | grep -E 'Authority|TeamIdentifier'
```

## 부록: 살펴본 환경과 기록

|  |  |
| --- | --- |
| 분석 환경 | macOS, Apple M5 Pro 48GB. 정적 분석만 했고 TailRemote는 설치·실행·빌드하지 않았어요. |
| 본 버전 | 소스 main 4c511b3 (2026-12-15), 릴리스 v2.1.0 (태그 b553371, 빌드 커밋 468951d) |
| 라이선스 · 스타 | AGPL-3.0 · ★ 7,325 · 포크 599 (2026-12-16) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/tailremote` (파일 450개, 8.6MB, 전체 이력) |
| 폴더 밖에 남은 것 | 없음. 릴리스 파일을 받은 임시 격리 폴더는 다 본 뒤 지웠어요. |
| 그림 출처 | official-\*.svg 다섯 장은 [TailRemote 레포 docs/assets](https://github.com/LewisOrton/tailremote/tree/main/docs/assets)의 라이트 버전 (AGPL-3.0, 공식 README 그림). 접속 경로·릴리스 흐름·점검표 그림과 서명 출력 캡처는 직접 만들었어요. |
| 참고한 문서 | Tailscale Serve·grants·공유 문서, RustDesk·Moonlight·Sunshine·Parsec 공식 문서, TailRemote 이슈 #6·#27·#31·#56·#61·#62·#80·#81 |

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
