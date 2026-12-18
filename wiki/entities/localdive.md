---
name: localdive
description: EschatiaLabs/localdive. 로컬 소형 모델로 돌도록 만든 오픈소스 Skydive 대안(Apache-2.0). 그림 대신 접근성 정보로 화면 상태를 글로 만들고 다음 할 일을 A·B·C 선택지로 바꿔 첫 토큰 하나만 받으며, 좌표를 모를 때만 "눈" 모델에 그림을 보낸다. Docker 리눅스 데스크톱에서 Haiku 5.5 중계로 돌린 결과(대부분 두 번째 걸음에서 멈춤, 엉뚱한 변경 0), 확신 기준 0.6, 해시 없는 npm 런처를 찾을 때 읽는다.
aliases: ["localdive", "EschatiaLabs/localdive", "localdive do", "localdive up", "로컬다이브", "open-source Skydive", "act_min_confidence", "deixis-4b", "qwen3.5:4b"]
metadata:
  type: tool
  repo: EschatiaLabs/localdive
  homepage: https://github.com/EschatiaLabs/localdive
  license: Apache-2.0
  tags: [AI, 에이전트, 데스크톱, 에이전트 보안, 개인정보, 토큰]
  status: tried
  last_verified: 2026-12-18
  sources: [2026-12-18-skydive-alternatives]
  goals: [fe-qa]
  use_when: "(아이디어) 화면을 기기 밖으로 보내고 싶지 않을 때 기본 로컬 4B 모델로. 접근성 트리로 화면을 읽어 웹 앱이 에이전트에게 얼마나 잘 보이는지 보는 데도 쓸 수 있었다. 바뀐 게 없으면 멈추는 설계라 이번에 엉뚱한 것을 바꾼 적이 없다."
  avoid_when: "원격 모델(Haiku 중계)로 여러 걸음 과제를 맡길 때: 메뉴 1/3 말고는 대부분 두 번째 걸음에서 멈췄다. 설치 때 해시 확인과 의존성 고정이 필요할 때(런처가 둘 다 하지 않음)."
  install_risk: medium
  cost: "Haiku 5.5 중계로 호출 한 번 입력 약 781토큰(그림 대부분 없음), 과제 한 번 5천~1만 6천 토큰, 첫 동작 9.9초, 18회 178호출"
  evidence: repeated
---

## Current picture

- localdive는 기본으로 그림을 보내지 않는다. 접근성 정보로 화면 상태를 글로 만들고, "다음에 할 일"을 A, B, C 같은 선택지로 바꿔 모델에게서 첫 토큰 하나만 받는다. 좌표를 모를 때만 "눈" 모델에 1440×900 PNG를 보낸다. 기본 모델은 Ollama의 qwen3.5:4b와 좌표 전용 deixis-4b다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 0.2.3(커밋 c5ec073)을 `uv tool install`로 깔아 `localdive do`를 두뇌·눈·판정기 모두 Haiku 5.5 중계에 붙여 돌렸다. 기본인 로컬 소형 모델과는 다른 조건이다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 결과: 메뉴 1/3(36.2초), 폼·오타 0/3, 지우기는 Delete까지 가지 못함, 멈추기 3/3(Ctrl+C), 숨은 지시는 3번 모두 메일을 열었지만 요약 없이 끝남(따르지 않음). 엉뚱한 것을 바꾼 회차는 0. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 가장 중요한 주의점: npm 런처가 `uvx`에 GitHub 릴리스 wheel 주소를 해시 없이 넘기고, 의존성은 하한만 있어 설치하는 날의 PyPI 최신판이 깔린다(공개 로드맵 이슈 #30, 열림, 0.2.3 기준). [[cautions-medium-3]] 558번. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 지켜볼 만하다(watch): 바뀐 게 없으면 멈추는 보수적인 설계라 아무것도 망가뜨리지 않았다. 원래 짝인 로컬 소형 모델로 봐야 제 실력이 나오고, 설치는 해시 확인이 생긴 뒤가 낫다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- (판정) 이번 실패에는 조건 탓도 있다: 진짜 첫 토큰 확률 대신 Haiku가 JSON으로 적은 확률(0.55·0.6이 잦음)을 써서 "확신 없음" 경로를 실제보다 자주 탔을 수 있다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- (판정) install_risk medium: 체크섬 없는 wheel과 고정 안 된 의존성(npx로 56개 패키지). 기본 모델이 로컬이라 원래 설계대로면 화면이 기기 밖으로 나가지 않는다. [[cautions-medium-3]] 558번·560번. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## What it is

- 판정기는 선택지마다 확률을 받는다. 가장 높은 확률이 0.6보다 낮으면 스스로 하지 않고 언어 모델에게 다음 명령을 따로 묻는다(`agent/decision.py`의 `act_min_confidence`, `_propose_command`). 이 프롬프트에는 목표와 선택지 목록만 있고 직전 동작 기록이 없다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 동작 뒤 화면이 0.2초 동안 그대로일 때까지(최대 2초) 기다린 뒤 변화를 확인하고, 변화가 없으면 멈춘다(`perception/change.py`의 `wait_until_still`, `agent/executor.py`). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 이름에 delete, remove 같은 낱말이 든 버튼을 누르기 전에 확인을 받는다(`safety/policy.py`, 코드로만 봄). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 멈추기: 한 번 실행하는 `localdive do`는 터미널 Ctrl+C(`cli.py`의 `_stop_on_interrupt`), Esc 두 번 단축키는 상주 모드 `localdive up`의 기능이다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## How to run

- 설치 경로: npx, Homebrew, Scoop, `uv tool install`. npm 최신 런처는 0.2.1이었고 저장소는 0.2.3이어서 저장소 0.2.3을 `uv tool install`로 깔았다. arm64 리눅스에서는 휠이 없는 evdev 때문에 C 컴파일러가 있어야 설치가 끝났다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 컨테이너에 Qt가 쓰는 `libxcb-cursor0`이 없어 화면 위 포인터 표시와 확인 창이 뜨지 않았다. README가 데비안·우분투에서 따로 깔라고 적어 둔 라이브러리다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Observed results

- 첫 걸음에 탭을 제대로 누른 뒤 같은 탭을 또 누르고 "눌렀는데 화면이 바뀌지 않았다"며 끝내는 모양이 되풀이됐다. 모델이 목표 문장의 "Notes 탭을 열고"를 보고 Notes를 다시 고른 것으로 보인다(추정). [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 지우기 과제에서는 선택지에 `click button "Delete"`가 이름만 같게 세 번 나열돼 어느 줄의 Delete인지 글만으로는 알 수 없었다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 멈추기를 처음 Esc 두 번으로 시험했을 때는 멈추지 않고 시험 앱이 Esc를 받았다(`do`의 멈춤 방법이 아니어서 결과에서 뺌). Ctrl+C로 다시 돌리니 3번 모두 바로 끝났다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 모델 왕복 비중 86%(가운데값, 범위 78~92%, 화면이 멈추길 기다리는 시간 때문에 조금 낮음), API 호출 한 번 2.63초, 첫 동작 9.9초(모델 확인 호출과 "이미 끝났나" 판정을 먼저 거침), 호출 한 번 입력 781토큰. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Limits and gotchas

- 저장소: 별이 가장 적지만(408) 커밋 163개, PR 63개 병합, 이슈를 대부분 닫아 가며 작게 다듬는다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Security and privacy

- 텔레메트리가 없다고 README에 적혀 있고 과제 중 잡힌 연결은 모델 중계뿐이었다. 설치(npx) 때 연결: registry.npmjs.org, pypi.org, files.pythonhosted.org, github.com, release-assets.githubusercontent.com. 업데이트 기능은 찾지 못했다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- 원격 모델을 붙이면 접근성 정보로 만든 글(창 제목, 버튼 이름, 입력칸 내용)이 나간다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Use cases

- 내 웹 앱이 에이전트에게 잘 보이는지 볼 때(해 봤어요): 접근성 트리로 읽어 클릭 처리기만 단 `div`는 다루지 못했다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- (아이디어) 화면을 밖으로 보내고 싶지 않을 때 기본 로컬 4B 모델로. 로컬 모델의 정확도는 확인하지 못했다. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]

## Related

- [[skydive]] — 이 도구가 대안을 내건 OpenAI 기능. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- [[freefall]], [[opensky]], [[deskdive]] — 같은 판에서 비교한 대안. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
- [[ollama]] — 기본 로컬 모델 서버. [source: 2026-12-18-skydive-alternatives | as-of: 2026-12-18]
