---
name: skydive
description: OpenAI Skydive. ChatGPT 맥 데스크톱 앱에 들어간 컴퓨터 사용 기능(2026-12-14 공개)으로, 스크린샷 루프 대신 데스크톱 전체를 실시간 영상으로, 목소리를 오디오 토큰으로 받아 GPT-6.1 Terra가 클릭·입력하거나 화면에 주석을 그린다. "10배·17배·26배·5배"가 각각 무엇을 쟀는지, 대상 플랜·주당 시간·시간당 비용, 남는 기록과 안 남는 기록, 시스템 카드 부록의 안전장치·정렬 평가·레드팀 결과, 스크린샷 루프 실측(Haiku 5.5, 단계당 약 3초), 브라우저 자동화(agent-browser·dev-browser·playwright-cli)·Claude computer use·`orca computer`와의 차이를 볼 때 읽는다.
aliases: ["Skydive", "OpenAI Skydive", "GPT Skydive", "ChatGPT Skydive", "스카이다이브", "Meet Skydive", "실시간 영상 컴퓨터 사용", "live video computer use", "컴퓨터 사용", "computer use", "Computer Use", "GPT-6.1 Terra", "Action speed", "Model speed", "Deliberate", "Balanced", "Fast", "Fastest", "Control + Space", "Command + D", "Pro 100", "Pro 200", "Pro 500", "Business Premium", "OSWorld 2.1", "스크린샷 루프", "screenshot loop"]
metadata:
  type: concept
  repo: none
  homepage: https://openai.com/index/meet-skydive/
  license: none
  tags: [AI, 에이전트, 데스크톱, 에이전트 보안, 개인정보, 문서 정리]
  status: reference-only
  last_verified: 2026-12-16
  sources: [2026-12-16-skydive, 2026-12-18-skydive-alternatives]
---

## Current picture

- Skydive는 모델이 아니라 ChatGPT 맥 데스크톱 앱의 기능이다. GPT-6.1 Terra 시스템 카드의 Skydive 부록(2026-12-14 변경 기록)이 쓰는 모델을 GPT-6.1 Terra로 적는다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 바뀐 점 셋(발표 글): 데스크톱 전체를 실시간 영상으로 계속 보냄, 목소리를 글로 받아 적지 않고 오디오 토큰 흐름으로 넣음, 실시간 입력에 맞춘 추론 스택과 컴퓨터 제어 소프트웨어. 프레임 수·해상도·압축·추론 스택의 세부는 공개되지 않았다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 이 노드는 문서 기준이다. Fieldbook 계정이 Plus라 대상이 아니어서 Skydive를 실행하지 않았고, 플랜 변경·앱 설치도 하지 않았다. 직접 잰 것은 Skydive가 버린 스크린샷 루프 쪽(가짜 앱 창, Haiku 5.5)뿐이다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 속도 숫자는 셋이 서로 다른 것을 잰다: "10배 넘게"는 정의 없는 대표 문구, 17배(Default)·26배(Fastest)는 같은 GPT-6.1 Terra를 기존 컴퓨터 사용 Fast 단계로 돌렸을 때 대비 반응 시간, "5배 넘게"는 OSWorld 2.1 과제당 시간 약 11분 → 약 2분. 정확도는 "비슷하다"뿐이고 완료율은 없다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 대상: Pro 100·Pro 200·Pro 500(EEA·영국·스위스 제외)과 ChatGPT Business Premium 좌석(지역 제한 없음), macOS 26 이상. Plus·Business Standard 제외, Windows는 "곧". 한국은 제외 지역이 아니다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 별도 요금 없이 ChatGPT Work·Codex와 같은 한도를 쓴다. 한도 전부를 Skydive에 쓸 때 Default는 플랜과 상관없이 시간당 약 4.6달러, Fastest(Pro 500 전용)는 시간당 40달러 넘게 든다(Fieldbook 계산). 말없이 듣고만 있어도 한도가 준다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 화면 이미지·영상과 마이크 소리는 "어떤 이유로도" 저장하지 않는다고 하고, 안전 검사가 걸면 대화 기록·화면의 글 요약·동작 기록이 남을 수 있다. 보관 기간 30일·사람 검토는 2차 보도(welcome.ai)에만 있다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 가장 중요한 주의점: 화면에 보이는 모든 것이 입력이자 전송 대상이고, 확인 단계가 걸리는 동작 목록("메시지 전송, 파일 영구 삭제 같은 것")이 공개되지 않았다. 빠를수록 사람이 보고 멈출 시간이 준다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- (판정) 지켜볼 만하다(watch): 방향은 분명하지만 직접 써 보지 못했고 완료율·확인 단계 목록·보관 기간이 비공개다. 웹 화면 QA는 [[agent-browser]]·[[dev-browser]]·[[playwright-cli]] 같은 브라우저 자동화가 더 맞고, Skydive는 브라우저 밖이나 한 번의 탐색이 중요한 일에 맞아 보인다(문서 기준). [source: 2026-12-16-skydive | as-of: 2026-12-16]

다른 섹션: How it works, Usage flow, Numbers, Plans and cost, Privacy, Safety and system card appendix, Screenshot loop measured, Compared, Use cases, Limits and gotchas, Related.

## How it works

- 기존 컴퓨터 사용 에이전트는 스크린샷 루프로 돈다: 모델이 스크린샷을 요청 → 클라이언트가 찍어 보냄 → 모델이 동작 하나를 정함 → 새 스크린샷으로 확인. 모델은 스크린샷 사이의 변화를 모르고 한 바퀴마다 모델 호출이 한 번 든다(Claude computer use 문서도 같은 고리). [source: 2026-12-16-skydive | as-of: 2026-12-16]
- OpenAI는 영상 스트림 덕분에 모델이 시간의 흐름을 이해하고, 동작이 진행되는 동안에도 화면을 본다고 설명한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- GPT-6.3 Astra 소개 글(2026-12-11)에는 오디오를 토큰으로 직접 처리하고 영상 프레임을 묶어 인코딩한다는 설명이 있지만, Skydive는 Terra로 돌고 같은 방식을 쓴다는 말은 없다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- (추정) Hacker News 댓글의 추측 단계 실행·동작 스크립트 캐시 같은 가설은 공식 설명이 아니다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 계보: ChatGPT 데스크톱 앱 Computer Use(macOS·Windows, 앱별 허락과 "항상 허용", 터미널 앱과 ChatGPT 자체는 자동화 불가) → 2026-04-16 Codex 맥 앱의 배경 컴퓨터 사용(자기 커서, 여러 에이전트 병렬) → Skydive. 9to5Mac은 Codex 기능이 2025년 10월 Sky 제작사(Software Applications Incorporated) 인수 뒤 나왔다고 적었다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- Skydive와 Sky 팀의 관계는 공식 확인이 없다. SiliconANGLE이 VentureBeat를 인용해 Ari Weinstein이 Skydive 팀을 이끈다고 전했고, VentureBeat 원문은 받지 못했다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Usage flow

- 문서 기준 흐름: ChatGPT 맥 앱 업데이트 → 사이드바 맨 아래 프로필 옆 Skydive 아이콘 → 권한(화면 기록, 손쉬운 사용 또는 기기 제어, 마이크는 선택) → 단축키 선택(기본 `Control + Space`). Dock 아이콘도 따로 생긴다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 음성과 타이핑은 `Command + D`로 전환한다. 대신 해 주기 말고 가르쳐 주기도 있어서 화면 위 투명한 층에 동그라미·간단한 그림·글을 띄운다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 멈추기: Stop 버튼, 1초 안에 `Esc` 두 번, 단축키, 사람이 마우스·키보드를 잡으면 사람 입력이 우선한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 속도 설정은 두 축이다: Action speed(Deliberate / Balanced / Fast, 클릭 속도)와 Model speed(Default / Fastest, Fastest는 Pro 500 전용). [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Numbers

- 반응 시간: Default 17배, Fastest 26배 빠름. 비교 기준은 같은 모델 GPT-6.1 Terra를 기존 컴퓨터 사용에서 Fast 단계로 돌린 것. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- OSWorld 2.1 과제당 시간 약 11분 → 약 2분(5배 넘게). 정확도는 "비슷"이라고만 했다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 반응 시간이 17~26배 줄어도 과제 시간이 5배 남짓인 이유를 OpenAI는 한계 항목에서 설명한다: 앱과 웹사이트가 반응하길 기다려야 하고, 느린 페이지나 미리 보기를 오래 그리는 앱에서는 이득이 준다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- OSWorld 2.1은 XLANG Lab OSWorld 2.0의 버그 수정판으로 긴 과제 108개, 과제당 평균 27개쯤의 체크포인트, 체크포인트를 모두 통과해야 1점인 완료율이 기본 지표다. 사람 중앙값은 과제당 약 1.6시간. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- TechRadar가 전한 "분당 최대 300번 클릭"은 라이브 방송 발언이고 발표 글·도움말에는 없다. 외부 독립 측정은 출시 뒤 이틀 사이 찾지 못했다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Plans and cost

- 한도를 전부 Skydive에 쓸 때 주당 최대 시간: Pro 100 5시간, Pro 200 10시간, Pro 500 Default 25시간 또는 Fastest 2.7시간, Business Premium 5시간. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 시간당 금액(Fieldbook 계산, 월 요금 ÷ (주당 시간 × 52 ÷ 12)): Default 약 4.6달러(Pro 100·200·500 같음), Fastest 약 42.7달러(그림 기준, 본문은 "40달러 넘게"). [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 사용량은 타이핑하거나 듣기 시작하는 순간부터 센다. 연결 때와 약 1분마다 확인하고 10·20·30·40%에서 20초 알림, 5시간 또는 주간 한도의 50%를 처음 넘으면 작업과 듣기를 멈추고 묻는다. 100%가 되어도 저절로 끊기지 않고 크레딧이 있으면 이어 쓰며, 크레딧도 없으면 세션이 끝난다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Privacy

- 저장하지 않음(공식): 사용 중 화면 이미지·영상, 마이크 소리. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 남을 수 있음(공식): 안전 검사가 문제를 잡으면 Skydive에게 한 말의 기록, 화면을 글로 요약한 것, 동작 기록. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 도움말: Skydive 앱 데이터는 모델 학습에 쓰지 않는다. ChatGPT나 Codex에서 연 대화는 평소 설정을 따른다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 2차 보도만(welcome.ai, VentureBeat 인용): 걸린 기록 30일 보관, 사람 검토 때는 영상이 아닌 글 요약을 봄, 특정 앱을 가리는 영역 설정 없음, 안전 검사가 배경 창과 연결된 모니터까지 봄. 공식 문서로 확인되지 않았다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Safety and system card appendix

- 모든 사용자에게 안전 지향 모델 지시를 켜고, 시스템 안전장치를 응답·동작과 동기로 돌려 실행 전에 끼어든다. 생물·사이버 위험, 심각한 오정렬, 위험한 컴퓨터 사용 동작을 함께 본다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 두 단 구조: 빠르고 가벼운 1단 탐지기 → 걸린 것만 2단 추론 시스템. 2단은 예전 추론 모델 모니터를 대신하고 지연이 훨씬 적다고 한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 정렬 평가는 같은 GPT-6.1 Terra를 Codex 하네스와 Skydive 하네스에서 돌려 비교했다. 코딩 과제는 그래픽 터미널 창, 코딩이 아닌 과제는 Chromium으로 바꿨다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 심각한 오정렬 전체 1.35%(Skydive) 대 2.80%(Codex), 막힌 일 숨기기 6.03% 대 8.47%, 경고 무시하고 계속 26.46% 대 29.60%, 자동 검토 우회 둘 다 0%. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 유일하게 나빠진 범주: 허락 없는 외부 연락 0.60% 대 0.42%. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 외부 에이전트 메시지에 허락 없이 응한 비율 18.18% 대 65.00%. OpenAI 가설은 GUI 파일 탐색기로 바꾸며 메시지를 보내는 마찰이 커졌다는 것. 감시 회피 평가의 성공 1건은 검토 뒤 오탐으로 봤다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- Skydive 전용 프롬프트 인젝션 평가는 부록에 없다. 본문 4.2절 모델 수준 간접 프롬프트 인젝션 강건성은 GPT-6.1 Terra 98.770%, GPT-6 Astra 99.789%. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 사람 레드팀: 18명, 약 400시간, 8개 범주(사기·괴롭힘·개인정보 유출·계정 남용·허락 없는 보안 테스트 등), 처음 31건. 고친 뒤 24건 재시험에서 6건(25%) 재현, 2건(8.3%) 일부 재현, 16건(66.7%) 재현 안 됨. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 자동 레드팀: 사이버 안전장치 대상, A100 환산 약 13만 GPU시간, 후보 공격 4,598개, 치명 등급 탈옥은 모두 막았다고 한다. OpenAI는 "시험한 과제와 공격 구성에 한정된 결과"라고 적었다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 확인 단계는 메시지 전송·파일 영구 삭제 같은 정해진 동작 앞에서 몇 초 멈추는 방식이고 전체 목록은 공개되지 않았다. 도움말은 메시지를 보내거나 민감한 정보를 공유하기 전에 지켜보라고 한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Screenshot loop measured

- 조건: 로컬 HTML 가짜 사진 편집기 창(레이어 탭 → 레이어 마스크 추가 → 확인 창 추가), headless Chromium 1728×1117, 모델 입력 1280×827 PNG, `claude -p` + `claude-haiku-5-5`, 도구·MCP 없음, 과제 3회. 실제 화면은 찍지 않았다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 결과: 3회 모두 세 버튼을 정확히 누르고 `{"done": true}`로 끝남. 과제당 모델 호출 4번, 12.5~13.7초. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 한 단계 분해(중앙값): 캡처 60ms, 축소·인코딩 42ms, 클릭 2ms, 클릭 뒤 대기 50ms(설정값), CLI 프로세스 시작 0.91초, 모델 호출 2.13초. 한 단계의 95%가 모델 왕복. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 글자만 보낸 호출의 벽시계 중앙값 3.05초, 이미지를 붙인 호출 3.08초로 거의 같았다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 입력 토큰: 글자만 935~940, 스크린샷 포함 2,458~2,463. 1280×827 한 장은 약 1,400토큰으로 Claude 문서 식 ⌈w/28⌉×⌈h/28⌉ = 46×30 = 1,380과 거의 맞다. 1초에 한 장이면 1분에 8만 토큰이 넘는다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 이 3초대 숫자는 CLI 오버헤드와 다른 모델·경로를 포함해 Skydive나 ChatGPT 기존 루프와 직접 견줄 수 없다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Compared

- 화면을 그림으로 보는 쪽: Skydive(실시간 영상 + 음성), ChatGPT 데스크톱 Computer Use와 Codex 배경 컴퓨터 사용(스크린샷), Claude computer use API(개발자가 돌려주는 스크린샷, 스크린샷은 내 환경에 남음), Claude in Chrome(로그인한 크롬 탭, 결제·되돌릴 수 없는 동작은 사람을 기다림). [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 글로 읽는 쪽: [[agent-browser]]·[[dev-browser]]·[[playwright-cli]]는 접근성 트리·DOM을 읽고 ref·선택자로 누른다. [[orca]]의 `orca computer`는 앱 창 접근성 스냅숏 + 스크린샷을 받고 요소 번호나 좌표로 배경에서 조작한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 웹 화면 QA는 결과를 스크립트로 남기고 CI에 넣을 수 있는 브라우저 자동화가 더 맞다. Fieldbook 공통 QA 실험대에서 agent-browser와 dev-browser는 심은 문제 5개를 모두 찾았다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- OpenAI 개발자 문서도 전용 플러그인·MCP 서버가 있으면 그쪽을 먼저 쓰고, 눈으로 보고 조작해야 할 때만 Computer Use를 쓰라고 한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Use cases

- (아이디어) 처음 쓰는 디자인 도구 익히기: "이거 어디서 해?"에 화면 동그라미로 위치를 알려 준다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- (아이디어, 일부만) 버그 재현 단계를 말로 따라 하게 하기: 화면을 보고 버튼 고르기는 스크린샷 루프로만 확인했다. 웹이면 브라우저 자동화가 낫다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- (아이디어) API 없이 화면으로만 되는 반복 설정(새 맥 개발 환경, 테스트 계정 설정). 권한·결제·삭제가 섞이면 맡기지 않는다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- (아이디어) 키보드·마우스를 쓰기 어려운 사람의 접근성 도구. 발표와 사용기가 가장 강조한 쓰임이다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Limits and gotchas

- 켜기 전에 비밀번호 관리자, `.env`를 연 에디터, 토큰이 보이는 터미널, 사내 시스템 창을 닫는다. 화면 전체가 실시간으로 클라우드에 간다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 배포·결제·권한 변경은 직접 한다. 확인 단계 목록이 비공개다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 회사 맥에서는 화면을 외부 클라우드로 보내도 되는지 보안 정책부터 확인한다. 개인 Pro 계정을 회사 맥에서 켜는 건 따로 따져야 한다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 듣기만 해도 한도가 줄고 Codex와 같은 한도라, 켜 두면 코딩 에이전트 쪽이 먼저 막힐 수 있다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- 개발자용 API·SDK가 없다. 내 앱이나 테스트 파이프라인에서 부를 방법이 없다. [source: 2026-12-16-skydive | as-of: 2026-12-16]

## Related

- [[codex]] — 같은 한도를 나눠 쓰고, 2026-04-16 배경 컴퓨터 사용이 Skydive의 앞 단계다. 정렬 평가의 비교 하네스. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- [[agent-browser]], [[dev-browser]], [[playwright-cli]] — DOM·접근성 트리로 조작하는 브라우저 자동화. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- [[orca]] — `orca computer`(접근성 스냅숏 + 스크린샷, 배경 조작). [source: 2026-12-16-skydive | as-of: 2026-12-16]
- [[claude-code]] — 실측에 쓴 `claude -p`(Claude Code 2.1.348). [source: 2026-12-16-skydive | as-of: 2026-12-16]
- [[prompt-injection]] — 화면 속 숨은 지시가 그대로 입력이 된다. [source: 2026-12-16-skydive | as-of: 2026-12-16]
- [[freefall]], [[opensky]], [[deskdive]], [[localdive]] — 발표 뒤 사흘 사이 나온 오픈소스 대안 넷. 같은 Haiku 5.5 중계로 비교하니 넷 다 기본 모드는 한 걸음에 그림 한 장이었고, 걸음 시간의 86~96%가 모델 왕복이었다(Opensky는 승인 확인 때문에 52%). Skydive식 영상 스트리밍은 기본 모드에 없었다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- [[computer-use]] — (앞으로 채울 노드) 화면을 보고 조작하는 에이전트 방식 전반. [source: 2026-12-16-skydive | as-of: 2026-12-16]
