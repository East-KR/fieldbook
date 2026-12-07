---
name: game-anything
description: HKUDS가 공개한 오픈소스 게임 제작·강화학습(RL) 하네스 Game-Anything(v0.1.1 · MIT · ★1,632). 5계층 구조(Skills 36개·Kits 13스타일/30장르/6엔진·Agent API·ga CLI 65모듈·GameHub 16종 런치 게임 + 신규 ga mod 7호스트)로 하나의 순수 rules.js에서 사람용 브라우저 게임과 헤드리스 Gymnasium·PettingZoo RL 환경을 동시에 생성·검증한다. 9단계 워크플로, ga verify 24개 스위트 실측, 직접 만든 메타 게임 '하네스 출하 작전' 검증, Python Q-Learning 재현, Rosebud AI·Phaser/Three.js·월드 모델·Gymnasium·Godot/Unity 대안 비교를 볼 때 읽는다.
aliases: ["HKUDS/Game-Anything", "Game-Anything", "ga", "ga CLI", "GameHub", "AGX", "ga-env", "ga mod", "하네스 출하 작전", "Harness Dispatch"]
metadata:
  type: tool
  repo: HKUDS/Game-Anything
  homepage: https://agx.cool/
  license: MIT
  tags: [게임, 에이전트, 워크플로, 테스트, 에이전트 스킬, LLM 평가]
  status: tried
  last_verified: 2026-12-07
  sources: [2026-12-07-game-anything]
  goals: [dev-workflow, fe-qa, llm-app]
  use_when: "도메인 지식(알고리즘·의학·금융·엔지니어링 등)을 퀴즈가 아닌 플레이 가능한 정적 HTML5 시뮬레이션 게임으로 만들고, 동일한 rules.js에서 6대 자동 QA(feel·ux·notext·dominance·groundTruth·mastery)와 헤드리스 RL 벤치마크를 함께 돌리려는 개발자·교육 팀·AI 연구자일 때."
  avoid_when: "코딩 에이전트·CLI 없이 웹 채팅만으로 3D 게임을 즉시 호스팅하려는 비개발자(→ Rosebud AI), 상용 Steam·모바일 네이티브 3D 타이틀을 제작하려는 게임 스튜디오(→ Godot·Unity), 또는 934 MB(저장소+Chromium) 로컬 설치·preview 스타일 팩 마찰을 피해야 할 때."
  install_risk: medium
  cost: "저장소 클론 641 MB + `npm install` 1.355초(29패키지, `esbuild` postinstall 경고) + Playwright Chromium 293 MB(16초) · 메타 게임 정적 번들 192 KB · `ga arena` 64시드 0.28~0.73초 · Python Q-Learning 768에피소드 학습 2.763초(1회)"
  evidence: one-run
---

## Current picture

- `HKUDS/Game-Anything`(v0.1.1, commit `1b7dd04`, MIT, GitHub ★1,632 / Forks 167, 2026-12-06 공개)은 Claude Code·Codex·Cursor·Gemini CLI·OpenCode·Copilot·WorkBuddy·nanobot 8개 코딩 에이전트에 설치해 쓰는 5계층 게임 제작·RL 훈련 하네스다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- "No passive quizzes: knowledge is embedded in the rules" 철학 아래 순수 `game/rules.js`와 `GAKernel`(`window.__GA__`) 하나로 브라우저 플레이와 헤드리스 Node/Python RL 환경(`ga env` JSON Lines/HTTP, `Gymnasium`·`PettingZoo`·`Verifiers`)을 100% 결정론적으로 공유한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- Apple M4 Pro(Node v24.16.0, Python 3.12.13)에서 직접 클론·실행하고 `ga init --style flat-vector`로 메타 소개 게임 **하네스 출하 작전(Harness Dispatch)**(정적 자산 192 KB)을 제작해 `ga verify --trusted-package`를 검증했다(1회): `feel` U18 p95 **17.7 ms**, `notext` 44/44, `world` 17단어, `coverage` 4/4, `groundTruth`(오개념 K1 0%·K2 0%·K3 6%·K4 0% vs 정상 100%), `mastery` **0.0% → 100.0%** 등 21개 세부 스위트를 통과했다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 헤드리스 RL 실측(1회): `ga arena games/sorter --split heldout --n 64`는 0.729초에 `informed` 96.9%(62/64) vs `ablated` 0% vs `random` 1.6%를 냈고, `examples/market` Python Tabular Q-Learning(768에피소드·20,473결정, 2.763초 학습)은 0.733초 평가에서 41/64(64.1%) vs random 2/64(3.1%)로 README 공식 수치를 비트 단위로 재현했다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 가장 중요한 주의점: 외부 정책 파일(`agents/*.mjs`, `*.py`)은 호스트 OS 권한 서브프로세스로 실행되므로 기본 차단되며 `ga trust <dir>`로 SHA-256을 검토·승인해야 한다([[cautions-medium-2]] 240번). 또한 저장소(641 MB)+Chromium(293 MB) 용량, 13종 스타일 팩 전원 `preview` 상태, 공식 런치 게임(`games/sorter`)도 최신 `ga verify`의 `feel`/`ux`/`world`/`coverage` 일부를 통과하지 못한 점과 `anim` 180초+ 지연([[cautions-low-2]] 506번)을 감안해야 한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- `starter-godot`/`starter-unity` 웹 익스포트 빌드, `ga mod` 생성 ZIP의 실게임(Minecraft 등) 인게임 검증, `llm+provider` 유료 LLM 대전, `agx.cool` 온라인 아레나는 미실측이다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) "사람이 플레이하며 개념을 익히는 브라우저 게임"과 "규칙 기반 자동 QA(`feel`·`notext`·`dominance`·`groundTruth`)·헤드리스 RL 훈련 환경"을 단일 `rules.js`로 통합한 구조는 실측 기준 매우 견고하고 재현성이 높다(1회). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- (판정) `install_risk: medium`([[cautions-medium-2]] 240번): `ga arena`/`ga verify`의 외부 정책 서브프로세스는 호스트 OS 권한을 상속하지만 기본 차단 + `ga trust` SHA-256 승인 저장소로 방어돼 있으며, 저장소(641 MB)+Chromium(293 MB)과 `esbuild@0.28.2` postinstall·Python `>=3.10` 요구가 따른다. 낮추는 법: 출처 미확인 패키지에 `--trusted-package`를 쓰지 말고 `ga trust --list`로 먼저 점검하며 커뮤니티 제출물은 컨테이너에 격리한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- (판정) 대안 분기(2026-12-07): 비개발자 노코드 3D 호스팅은 Rosebud AI($0~$100+/월, 코드 다운로드 Pro $50/월), 상용 웹 그래픽 자유도는 Phaser(★40,980)·Three.js(★120,578)+[[claude-code]]/[[codex]], 실시간 3D 공간 생성 연구는 월드 모델(World Labs Marble·DeepMind Genie 4·Decart Oasis), 순수 RL 표준은 Gymnasium(★12,886)·PettingZoo(★3,564), 상용 네이티브 게임 출시는 Godot(★121,665)·Unity AI가 맞고, 교육 시뮬레이션+자동 규칙 검증+RL 동시 구축은 `game-anything`이 1순위다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## What it is

- 5계층 구성: ① `harness/skills/`(36개 디렉터리, 설치 대상 35종, 28개 스튜디오 직무), ② `harness/kits/`(13종 `preview` 스타일 팩, 30종 장르 템플릿, 6종 엔진 스타터 `browser`/`scene`/`3d`/`realtime`/`starter-godot`/`starter-unity`, JSON 스키마), ③ `harness/agent-api/`(JSON Lines·HTTP 프로토콜, JS/Python `ga-env` 클라이언트, Random·Greedy·Tabular Q-Learning·PPO·LLM 베이스라인), ④ `harness/cli/`(`ga.mjs` 51.4 KB + 65개 라이브러리 모듈 + 124개 테스트), ⑤ `gamehub/` & `games/`(10개 학문 분야 16종 런치 게임 + 신규 `ga mod`). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 9단계 제작 워크플로: Clarify(`requirements.json`·`design/knowledge.json`) → Style Checkpoint(인간 승인) → `ga init --adopt` → Greybox Checkpoint(인간 승인) → Playable Slice → Revise & `ga build-id`(인간 승인) → `ga verify`(6대 검증 24스위트) → `ga pack` → `ga publish`. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 2026-12-07 추가된 `ga mod`는 `harness/kits/mods/hosts.json`에 7개 게임 호스트(Minecraft Java 1.21.1 NeoForge+Create, Civilization VI Gathering Storm, Cities: Skylines 1세대, GTA V FiveM, Stardew Valley 1.6 SMAPI+Content Patcher, Terraria tModLoader, Skyrim SE)를 정의하며, Skyrim SE(`village-testimony`)는 `roadmap.json`에서 `stage: "planned"` 상태다. `ga mod verify`는 실게임 1회 플레이 기록이 첨부되기 전까지 `not_run`(exit 1)을 유지한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## How to run

- 클론·설치(Node `>=20.10.0`, Chromium 브라우저 검증 포함): `git clone --depth 1 https://github.com/HKUDS/Game-Anything.git && cd Game-Anything && npm install && npx --no-install playwright install chromium`. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 런치 게임·카탈로그 로컬 실행: `node harness/cli/ga.mjs serve games/sorter`, `node harness/cli/ga.mjs hub --root .`. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 새 게임 스캐폴딩·검증: `node harness/cli/ga.mjs init my-game --id my-game --title "My Game" --style flat-vector` 후 `node harness/cli/ga.mjs verify my-game --trusted-package --details`. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 헤드리스 RL 아레나 및 Python Q-Learning(Python `>=3.10` 필수): `node harness/cli/ga.mjs arena games/sorter --split heldout --n 64 --policies informed,games/sorter/agents/ablated.mjs,random`, `python3.12 -B harness/agent-api/baselines/train.py harness/agent-api/examples/market --out model.json --n 768 --features forecast:2,aged:2,fresh:3,price:3,day:7`. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## Observed results

- `npm install`은 1.355초(29패키지, 취약점 0, `esbuild@0.28.2` `allow-scripts` 경고 1건), `playwright install chromium`은 16초(Chromium 159.0.8154.6 191.9 MiB + headless shell 100.8 MiB)가 걸렸다(1회). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 공식 런치 게임 `games/sorter` `ga verify --trusted-package` 실측(1회): `spec`(9/9)·`launch`·`render`·`input`·`restart`·`coreLoop`·`i18n`·`onboarding`·`readability`·`copy`·`notext`(49/49)·`assets`(8/8)·`life`·`outcome`(100/0/0%)·`difficulty`(ρ=1.00)·`dominance`(0%)·`groundTruth`(K1–K5 13~50% vs 100%)·`determinism`(52스텝)·`env`·`mastery`(1.6%→98.4%)는 PASS했으나, `feel`(U18 >350 ms), `ux`(390px 카드 간격 4.0px < 8px), `world`(zh-CN 90단어 > 80단어), `coverage`(K6 미실행), `art`(A1/A9/A15/STYLE004)는 FAIL, `firstlook`/`blind`는 `NOT_RUN`, `anim`은 180초 초과로 중단했다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 직접 제작한 메타 게임 `harness-dispatch`(정적 번들 192 KB) `ga verify --trusted-package` 실측(1회): `data-ga-feedback` 부착으로 `feel` U18 p95 **17.7 ms**(54회)를 달성했고, `launch`·`render`·`input`·`restart`·`coreLoop`(62/62)·`i18n`(ko/en)·`onboarding`·`readability`(17요소)·`notext`(44/44)·`assets`(10/10)·`world`(화면 87%, 17단어)·`life`·`spec`(5/5)·`outcome`(100/0/0%)·`dominance`(0%)·`coverage`(4/4)·`groundTruth`(K1 0%·K2 0%·K3 6%·K4 0% vs 100%)·`determinism`(105스텝)·`env`(난이도 1–3, 누수 0)·`mastery`(0.0%→100.0%, 95% CI [66.0, 100.0] pp) 총 21개 스위트를 통과했다. `copy`(`[data-ga-copy="title"]` 미배치)·`difficulty`(`turnPressure` 스키마)·`art`(A1/A9)는 FAIL, `ux`(U7 통과, DOM `[data-ga-meter]` 미태깅)·`firstlook`·`blind`는 `NOT_RUN`이었다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- `ga mod match`에 도시 교통 주제를 질의하니 1초 안에 `Port Congestion [cities-skylines/i]`·`Mine Dispatch [minecraft/java]`·`Depot Dispatch [gta-v/fivem]`을 순위 출력했다(1회). [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## Limits and gotchas

- `harness/cli/lib/ux.mjs`의 `armLatency()`는 클릭 전 3프레임 연속 안정 신호를 요구하므로, 상시 캔버스 애니메이션만 있고 DOM에 `data-ga-feedback`을 달지 않으면 공식 런치 게임(`sorter`)조차 `feel` U18(>350 ms)에서 실패한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- `ga mod` 지원 게임 수가 README News("6개")와 `ga mod --help`("7개") 사이에 어긋난다(`hosts.json` 7개 중 `skyrim/se`가 `roadmap.json`에서 `planned`). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 13종 스타일 팩 전부가 `preview` 상태이며, `anim` 스위트는 복합 캔버스에서 180초 이상 걸릴 수 있고, `firstlook`/`blind`는 외부 사람·모델 심사 없이는 통과하지 않는다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- Windows 네이티브 설치는 미검증(Unix 셸·심볼릭 링크 의존, WSL 권장)이며, Python RL 어댑터는 Python `>=3.10`이 필수라 macOS 기본 Python 3.9로는 동작하지 않는다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## Security and privacy

- `ga arena`와 `ga verify`의 `coverage`/`mastery`는 로컬 정책 파일(`agents/*.mjs`, `*.py`)을 호스트 OS 권한의 서브프로세스로 실행한다. 기본값은 미승인 정책 차단(`NOT_RUN`)이며, `ga trust <dir>`로 파일·전이 의존성의 SHA-256 해시를 `~/.config/game-anything/trusted-policies.json`에 등록하거나 `--trusted-package`를 명시해야 실행된다([[cautions-medium-2]] 240번). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- `ga serve`와 `ga hub`는 루프백(`127.0.0.1` / `localhost`)에 바인딩하며, 정적 빌드된 게임(예: `site/games/game-anything/` 192 KB)은 외부 백엔드나 텔레메트리 요청 없이 오프라인·정적 호스팅에서 동작한다. [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## Use cases

- 기술 블로그·사내 온보딩·교육 자료를 퀴즈가 아닌 플레이 가능한 정적 HTML5 메타 게임으로 제작·배포한다(직접 실측: `site/2026-12-07-game-anything.html` + `site/games/game-anything/`). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 도메인 규칙이 실제로 승패를 가르는지 `design/knowledge.json`과 `ga verify --only groundTruth,dominance,coverage`로 자동 검증한다(직접 실측). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 동일한 결정론적 시뮬레이션 위에서 Python `Gymnasium`·Tabular Q-Learning·PPO 정책을 초당 수십 에피소드 속도로 훈련·평가한다(직접 실측). [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- 보유 중인 PC 게임(Minecraft·Cities: Skylines 등)에 `ga mod`로 학습 챌린지 모드를 매칭·생성한다(일부 실측: `ga mod match`까지 확인, 실게임 검증은 미실측). [source: 2026-12-07-game-anything | as-of: 2026-12-07]

## Related

- [[agent-skills]]: 35개 설치 가능 스킬(`ga-start`·`ga-domain` 등)을 Claude Code·Codex·Cursor 등 8개 코딩 에이전트에 배포하는 기반 포맷. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- [[pixelcore]]: 브라우저 게임·픽셀 아트 제작을 자동 검증 루프와 결합한 에이전트 스킬 계열 비교 대상. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- [[claude-code]]: `scripts/install.sh --claude`로 Game-Anything 스킬과 CLI를 통합하는 주요 호스트 에이전트. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
- [[codex]]: `scripts/install.sh --codex` 및 `llm+provider` 호스트로 지원하는 코딩 에이전트. [source: 2026-12-07-game-anything | as-of: 2026-12-07]
