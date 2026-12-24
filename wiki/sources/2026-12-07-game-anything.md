---
name: 2026-12-07-game-anything
description: "원문 글: Game-Anything, 규칙으로 배우는 5계층 게임 및 RL 하네스. 코딩 에이전트로 학습용 게임과 강화학습 환경을 함께 만드는 HKUDS의 오픈소스 게임 제작 및 RL 하네스입니다."
metadata:
  type: "article"
  title: "Game-Anything, 규칙으로 배우는 5계층 게임 및 RL 하네스"
  date: "2026-12-07"
  repo: "HKUDS/Game-Anything"
  tags: ["게임", "에이전트", "워크플로", "테스트", "에이전트 스킬", "LLM 평가"]
  reading_minutes: 18
  byline: "github.com/HKUDS/Game-Anything 읽는 데 18분, 플레이 5분 v0.1.1, commit 1b7dd04 (2026-12-07)"
  human_page: "../../site/2026-12-07-game-anything.html"
---

# Game-Anything, 규칙으로 배우는 5계층 게임 및 RL 하네스

코딩 에이전트로 학습용 게임과 강화학습 환경을 함께 만드는 HKUDS의 오픈소스 게임 제작 및 RL 하네스입니다.

## 요약

Game-Anything은 객관식 퀴즈를 붙이는 대신 게임 규칙 자체에 지식을 심습니다. 순수 `rules.js` 하나에서 사람이 조작하는 브라우저 게임과 헤드리스 RL 환경을 동시에 뽑고, `ga verify`로 결과를 검증합니다.

**판정: 학습용 인터랙티브 게임과 RL 환경을 함께 만들고 검증할 때 적합합니다** 단일 순수 `rules.js` 커널로 브라우저 게임과 헤드리스 Gymnasium, PettingZoo 환경을 동시에 구동하고, `feel`, `ux`, `notext`, `dominance`, `groundTruth`, `mastery` 6대 자동 검증으로 편법 승리와 규칙 이탈을 수치로 잡아냅니다. 다만 13종 스타일 팩이 모두 `preview` 단계이고, 641 MB 저장소와 293 MB Chromium 캐시, 180초 이상 걸리는 `anim` 지연, `ga trust` 정책 서브프로세스 권한 경계는 미리 확인해야 합니다.

### Game-Anything이 도메인 지식을 플레이 가능한 게임과 RL 환경으로 바꾸는 5계층

1. **1. Skills 핸드북, 36개 디렉터리**: `ga-start`, `ga-domain`, `ga-ux-flow` 등 28개 직무 지침으로 도메인 규칙 `design/knowledge.json`과 요구사항 `requirements.json`을 먼저 확정합니다.
2. **2. Kits와 Schemas, 13 스타일 및 30 장르**: `flat-vector` 같은 CC0 및 OFL 내장 스타일 팩과 `GAKernel` 브라우저, 3D, Godot, Unity 6종 엔진 템플릿으로 기본 구조를 세웁니다.
3. **3. Agent API와 RL, 동일 rules.js 공유**: 브라우저 `window.__GA__`와 JSON Lines 및 HTTP 기반 헤드리스 `ga env`, Python `Gymnasium`이 같은 시드와 규칙을 실행합니다.
4. **4. ga CLI 자동 검증, 65모듈 및 24스위트**: `ga verify`가 Playwright Chromium과 헤드리스 시뮬레이션으로 반응성 `feel`, 비언어 단서 `notext`, 규칙 충실도 `groundTruth`를 판정합니다.
5. **5. GameHub와 ga mod, 16종 런치 및 7개 호스트**: 10개 분야 16종 런치 게임을 격리 오리진으로 호스팅하고, 12월 7일 추가된 `ga mod`로 Minecraft, Civ VI 등 보유 게임용 학습 모드를 생성합니다.

### 규칙에 지식을 심는 5계층 하네스와 16종 런치 게임

`HKUDS/Game-Anything`은 2026-12-06 공개 하루 만에 GitHub 스타 1,632개와 포크 167개를 모은 MIT 라이선스 하네스입니다. Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Copilot, WorkBuddy, nanobot 등 8개 코딩 에이전트에 설치해 쓰며, 수동 퀴즈 대신 게임 규칙 자체에 지식을 넣는 방식을 기본 원칙으로 삼습니다.

641 MB 저장소를 내려받아 1.355초 동안 29개 패키지를 받는 `npm install` 뒤 실행해 보니 정렬 복잡도를 다루는 `Big-O Warehouse`, 화성학을 다루는 `Street Band`, 응급 중증도 ESI v5를 다루는 `Who's Next` 등 10개 분야 16종 런치 게임이 `ga hub`와 `ga serve`로 바로 열렸습니다.

*[그림] 로컬에서 ga hub --root .으로 실행한 GameHub 16종 런치 카탈로그입니다.*

*[그림] 저장소 구조와 65개 CLI 모듈을 분해해 정리한 Game-Anything 5계층 아키텍처입니다.*

`ga init`과 워크스페이스 설치 스크립트는 Unix 셸과 심볼릭 링크를 쓰므로 공식 문서도 Windows 네이티브 대신 WSL 환경을 권고합니다.

### 직접 제작한 192 KB 메타 게임으로 5계층과 6대 검증 확인

이 글의 전체 보기 `#full` 영역에는 `ga init --style flat-vector` 명령으로 직접 제작한 192 KB 정적 HTML5 게임인 하네스 출하 작전(Harness Dispatch)이 실행됩니다.

플레이어는 8스프린트 동안 `Skills`, `Kits`, `Agent API`, `ga CLI`, `GameHub` 5계층 작업대를 눌러 매 턴 발생하는 입력 지연, 텍스트 의존, 편법 독점, 규칙 이탈, 시드 과적합 장애를 해결하고, `ga verify` 봉인 후 GameHub에 2회 출하합니다. 오른쪽 위 도감 및 실측 리포트 버튼으로 14장 분량의 실측 분석 패널을 함께 볼 수 있습니다.

*[그림] ga init --style flat-vector로 직접 제작한 메타 게임 하네스 출하 작전의 1280×800 데스크톱 플레이 화면입니다.*

*[그림] notext 게이트를 통과하도록 글자 없이도 구분되는 중반, 에메랄드 체크 승리, 암전 적색 X 패배 상태입니다.*

### 공식 런치 게임도 걸리는 ga verify 24개 스위트와 통과 조건

`ga verify --trusted-package`를 실행해 보니 공식 대표 게임 `games/sorter`조차 상시 캔버스 애니메이션 간섭으로 클릭 인지가 350 ms를 넘긴 `feel` U18, 390px 카드 간격이 기준 8 px보다 좁은 4.0 px인 `ux` U7, 중국어 화면이 기준 80단어를 넘긴 90단어인 `world`, K6 미실행인 `coverage`에서 FAIL이 떴고 `anim`은 180초 이상 멈췄습니다.

`harness/cli/lib/ux.mjs`에서 원인을 확인해 `#hud`와 말풍선에 `data-ga-feedback`을 달고 모바일 2행 터치 그리드와 1턴 선택지 4개 이하 온보딩을 적용했습니다. 그 결과 직접 만든 메타 게임은 `feel` p95 17.7 ms, `notext` 44/44, `world` 17단어, `coverage` 4/4, 오개념 승률 0~6% 대 정상 100%인 `groundTruth` K1~K4, 0.0%에서 100.0%로 오른 `mastery`까지 총 21개 세부 스위트를 통과했습니다.

*[그림] 공식 런치 게임 games/sorter와 직접 만든 메타 게임 harness-dispatch의 ga verify 6대 축 실측 대조표입니다.*

- 17.7 ms: 54회 실측한 메타 게임 `feel` U18 p95 클릭 반응, 기준 100 ms 이하
- 0.0 → 100 %: 메타 게임 `mastery` held-out 64시드 random 대 informed 승률
- 2.76 초: 20,473결정을 거친 Python Q-Learning 768에피소드 학습 시간, 승률 64.1%
- 192 KB: 백엔드 없이 Cloudflare Pages에서 바로 열리는 메타 게임 정적 자산 크기

### 헤드리스 Agent API, Python Q-Learning 재현, 신규 ga mod 확인

`ga arena games/sorter --split heldout --n 64` 명령은 0.729초 만에 192에피소드를 실행해 `informed` 96.9%(62/64), `ablated` 0%(0/64), `random` 1.6%(1/64) 결과를 냈습니다. Python 3.12로 `market` 예제에 Tabular Q-Learning을 768에피소드 동안 2.763초 학습시키자 README 공식 수치와 정확히 일치하는 41/64(64.1%) 대 random 2/64(3.1%) 결과가 재현됐습니다.

2026-12-07 추가된 `ga mod`는 Minecraft Java 1.21.1, Civ VI, Cities: Skylines, GTA V FiveM, Stardew Valley, Terraria, 예정 상태인 Skyrim SE까지 7개 호스트를 정의합니다. README에는 6개, CLI `--help`에는 7개로 적혀 있습니다. `ga mod match`로 도시 교통 주제를 질의하자 1초 안에 `Cities: Skylines / port-congestion`을 1순위로 추천했습니다.

*[그림] ga arena 3종 게임 실측 승률과 Python Q-Learning 학습 및 평가 터미널 로그입니다.*

*[그림] ga mod 7개 게임 호스트 구조와 ga mod match 실행 결과, 문서와 코드 간 차이 실측입니다.*

### 주요 대안 5대 진영 비교와 Game-Anything 선택 기준

비개발자가 웹 채팅으로 3D 프로토타입을 바로 호스팅하려면 무료부터 월 $100 이상 플랜이 있고 코드 다운로드는 월 $50 Pro에서 열리는 `Rosebud AI`가 빠릅니다. 상용 웹 그래픽 자유도는 스타 40,980개 `Phaser`나 스타 120,578개 `Three.js`에 Claude Code나 Codex를 조합하는 방식이 유리하고, 콘솔과 Steam 출시는 스타 121,665개 `Godot`이나 `Unity AI`가 표준입니다.

`World Labs Marble`, `DeepMind Genie 4`, `Decart Oasis` 같은 월드 모델은 실시간 3D 공간을 생성하지만 수식과 규칙 충실도를 결정론적으로 검증할 수 없고, 스타 12,886개 `Gymnasium`과 스타 3,564개 `PettingZoo`는 순수 RL 인터페이스만 제공합니다. 사람이 조작하며 배우는 정적 브라우저 게임과 규칙 기반 자동 검증 및 RL 훈련 환경을 하나로 묶는 영역은 Game-Anything이 맡습니다.

*[그림] 2026-12-07 GitHub API와 공개 문서를 바탕으로 정리한 Game-Anything 대 주요 대안 5대 진영 비교 매트릭스입니다.*

### Apple M4 Pro, Node v24.16, Python 3.12 실측 요약

**좋았던 점**

- 순수 `rules.js` 하나로 브라우저 플레이와 헤드리스 `ga env`, `ga arena`가 결정론적으로 동기화돼 105스텝 오차 0건과 64시드 0.8초 미만 실행을 확인했습니다.
- `ga verify`가 클릭 반응 속도 `feel`, 비언어 단서 `notext`, 단일 편법 차단 `dominance`, 오개념 정책 대조 `groundTruth`를 자동으로 검사합니다.
- MIT 오픈소스이며 `npm install`이 1.355초 만에 끝나고, 빌드된 정적 게임은 192 KB로 Cloudflare Pages 등에 백엔드 없이 배포됩니다.

**아쉬운 점과 미실측**

- 13종 스타일 팩이 모두 `preview` 단계이고, 공식 런치 게임 `sorter`조차 최신 `ga verify`의 `feel`, `ux`, `world`, `coverage` 일부 항목을 통과하지 못했습니다.
- `anim` 스위트가 180초 넘게 지연됐고 `firstlook`과 `blind`는 외부 심사 전 `NOT_RUN`으로 남으며, 저장소 641 MB와 Chromium 293 MB 용량이 큽니다.
- Unity 및 Godot 웹 익스포트, `ga mod` 실제 인게임 플레이, `llm+provider` 유료 LLM 정책 대결, AGX 온라인 아레나는 실행하지 않았습니다.

### 적합한 대상과 아닌 대상

**적합한 경우**

- 알고리즘, 금융, 의학, 사내 도메인 지식을 객관식 퀴즈가 아닌 인터랙티브 HTML5 시뮬레이션 게임으로 만들어 배포하려는 개발자와 교육 팀
- 사람용 브라우저 플레이와 동일한 규칙 및 시드에서 Gymnasium, PettingZoo, Q-Learning, PPO 등 RL 에이전트를 벤치마킹하려는 AI 연구자

**맞지 않는 경우**

- 코딩 에이전트와 CLI, Playwright 없이 브라우저 채팅만으로 3D 게임을 만들려는 비개발자는 Rosebud AI가 적합합니다
- 네이티브 셰이더와 고프레임 3D 상용 타이틀을 Steam이나 모바일 앱스토어에 출시하려는 게임 스튜디오는 Godot이나 Unity가 맞습니다

### 활용 시나리오

- **기술 문서나 제품 소개를 플레이 가능한 HTML5 메타 게임으로 제작할 때** [직접 확인]: 이 글의 전체 보기 `#full`처럼 `ga init`과 `flat-vector`로 192 KB 정적 게임을 만들어 `ga verify` 21개 스위트를 통과시키고 Cloudflare Pages에 배포했습니다.
- **도메인 규칙이 승패를 가르는지 오개념 에이전트로 자동 검증할 때** [직접 확인]: `design/knowledge.json`의 K1~K4 규칙과 `tags()`를 연결해 `groundTruth`에서 오개념 승률 0~6% 대 정상 100% 차이를 2.67초 만에 확인했습니다.
- **동일한 규칙으로 Python Tabular Q-Learning이나 PPO 에이전트를 학습 및 평가할 때** [직접 확인]: `market` 예제에서 2.763초 동안 768에피소드를 학습해 64개 held-out 시드 승률 64.1%를 재현했고, `sorter`와 메타 게임 `ga arena`를 0.8초 미만으로 실행했습니다.
- **보유 중인 Minecraft나 Cities: Skylines 등 PC 게임에 학습 모드를 생성할 때** [일부 확인]: `ga mod match`로 호스트 매칭과 7개 호스트 매니페스트 구조를 확인했고, 실제 PC 게임 내 모드 실행 검증인 `ga mod verify`는 게임 미보유로 미확인 상태입니다.

### 설치 전 확인 사항

- [높음] `ga arena`와 `ga verify`의 외부 정책 파일인 `agents/*.mjs` 및 `*.py`는 호스트 OS 권한의 서브프로세스로 실행됩니다. 기본 차단 상태이므로 `ga trust <dir>`로 SHA-256 해시를 검토한 뒤 승인하거나 외부 제출물은 격리 컨테이너에서 실행해야 합니다.
- [중간] 16종 게임 미디어를 포함한 저장소 클론 641 MB와 Playwright Chromium 293 MB가 필요하며, `npm install` 실행 시 `esbuild@0.28.2` postinstall 스크립트 경고가 뜹니다. Python RL 어댑터는 Python 3.10 이상이 필수라 macOS 기본 Python 3.9로는 동작하지 않습니다.
- [낮음] 13종 스타일 팩이 모두 `preview` 상태이고, `anim` 스위트는 복합 캔버스에서 180초 이상 지연될 수 있습니다. Windows 네이티브 설치는 미검증 상태이며 WSL 환경을 권장합니다.

### 시작 명령

검토하지 않은 외부 게임 패키지에 `--trusted-package`를 바로 붙이지 말고 먼저 `ga trust <dir> --list`로 정책 파일과 의존성을 확인합니다.

```
# 1. 클론 및 의존성 설치 (Node >= 20.10, 약 641 MB + Chromium 293 MB)
git clone --depth 1 https://github.com/HKUDS/Game-Anything.git
cd Game-Anything && npm install
npx --no-install playwright install chromium

# 2. 런치 게임 및 GameHub 로컬 실행
node harness/cli/ga.mjs serve games/sorter
node harness/cli/ga.mjs hub --root .

# 3. 새 게임 스캐폴딩 & 헤드리스 아레나·자동 검증
node harness/cli/ga.mjs init my-game --id my-game --title "My Game" --style flat-vector
node harness/cli/ga.mjs verify my-game --trusted-package --only launch,input,feel,notext,groundTruth,mastery
node harness/cli/ga.mjs arena games/sorter --split heldout --n 64 --policies informed,games/sorter/agents/ablated.mjs,random
```

[![](assets/logo.svg)Fieldbook](index.html)
/
하네스 출하 작전, Game-Anything

9단계 **1/9**
검증 **0/6**
출하 **0/2**

요약 보기
도감 및 실측 리포트 14장
전체화면

IN-GAME CODEX / FIELDBOOK REPORT
**Game-Anything 도감 및 심층 실측 리포트**

게임으로 돌아가기

5계층 구조
9단계 워크플로
메타 게임 제작기
6대 검증 실측
Agent API와 ga mod
대안 6종 비교
주의점과 미실측

## 세 줄 요약

- **퀴즈 대신 규칙으로 학습하는 5계층 하네스:** v0.1.1, MIT 라이선스, 스타 1,632개인 `HKUDS/Game-Anything`은 36개 스킬, 65개 CLI 모듈, 13종 스타일 팩, 30종 장르 템플릿으로 하나의 순수 `rules.js`에서 사람용 브라우저 게임과 Gymnasium 및 PettingZoo 헤드리스 RL 환경을 동시에 구동합니다.
- **직접 제작해 검증한 메타 게임 하네스 출하 작전:** 이 페이지 전체 보기 `#full`에 탑재된 192 KB HTML5 게임을 `ga init --style flat-vector`로 직접 만들고 `ga verify`를 실행해 `feel` p95 **17.7 ms**, `notext` 44/44, 오개념 0~6% 대 정상 100%인 `groundTruth`, **0%에서 100%**로 오른 `mastery` 등 21개 스위트를 통과시켰습니다.
- **현실적 한계와 적합한 영역:** 공식 런치 게임 `games/sorter`도 최신 `ga verify`의 `feel`, `ux`, `world`, `coverage` 일부에서 실패했고 `ga trust` 정책 서브프로세스 권한 경계와 641 MB 더하기 293 MB 용량 부담이 있지만, 교육 시뮬레이션과 RL 벤치마크를 한 번에 자동 검증하는 용도에는 대안 6종 중 가장 적합합니다.

## 1. 객관식 퀴즈 대신 게임 규칙에 지식을 심는 5계층 하네스

`HKUDS/Game-Anything`은 홍콩대 데이터 사이언스 연구실(HKUDS)이 2026-12-06 공개한 오픈소스 게임 제작 및 강화학습(RL) 하네스입니다. 공개 하루 뒤인 2026-12-07 기준 GitHub 스타 **1,632개**, 포크 **167개**를 기록했으며 MIT 라이선스로 배포됩니다. Claude Code, OpenAI Codex, Cursor, Gemini CLI, OpenCode, GitHub Copilot, WorkBuddy, nanobot 등 8개 코딩 에이전트 워크스페이스에 `scripts/install.sh`로 설치해 씁니다.

설계 원칙은 수동적인 객관식 퀴즈를 배제하고 게임 규칙 자체에 지식을 넣는 것입니다. 객관식 문제에 배경 그래픽만 씌우는 방식과 달리, 알고리즘 비교 횟수, 화성 기능, 응급실 중증도 분류(ESI v5), 약동학 반감기 같은 도메인 수식과 의사결정 규칙을 순수 자바스크립트 시뮬레이션인 `game/rules.js`에 그대로 구현합니다. 플레이어는 이기기 위해 도메인 개념을 익혀야 하고, 동일한 `rules.js` 위에서 AI 에이전트도 헤드리스로 강화학습 훈련을 수행합니다.

*[그림] 그림 1. 로컬에서 node harness/cli/ga.mjs hub --root .으로 띄운 GameHub 16종 런치 카탈로그 화면입니다.*

Apple M4 Pro, Node v24.16.0, Python 3.12.13 로컬 환경에서 2026-12-07 18:21 +0800 시점 커밋 `1b7dd04` 저장소를 클론하자 16종 런치 게임과 스토어 GIF 및 미디어를 포함한 디스크 크기는 **641 MB**였고, `npm install`은 **1.355초** 만에 29개 패키지를 설치했습니다. 설치 중 `esbuild@0.28.2`의 `postinstall` 스크립트 경고가 떴고, 자동 브라우저 검증을 돌리려면 `npx --no-install playwright install chromium`으로 191.9 MiB 본체와 100.8 MiB headless shell을 합쳐 약 **293 MB**인 Chromium 159를 추가로 내려받아야 합니다.

대표 런치 게임인 `games/sorter` 기반 **Big-O Warehouse**를 `ga serve games/sorter`로 띄워 직접 조작해 보니, 컨베이어 벨트 위 화물 무게 배열을 보고 삽입 정렬, 병합 정렬, 퀵 정렬, 계수 정렬 카드를 고르는 방식이었습니다. 각 카드는 실제 알고리즘을 화물 배열에 실행해 나온 **정확한 키 비교 횟수**만큼 로봇 배터리를 차감합니다. 정렬이 거의 끝난 트럭에는 `O(n log n)` 대신 삽입 정렬을 써야 배터리가 남고, `n`이 커지면 이차 시간 정렬이 배터리를 소진하며, 병합 정렬은 `Θ(n)` 공간인 바닥 슬롯이 부족하면 화물이 쏟아져 감점을 받습니다.

*[그림] 그림 2. ga serve games/sorter로 로컬 실행한 알고리즘 학습 게임 Big-O Warehouse 오프닝 화면입니다.*

*[그림] 그림 3. 첫 트럭에서 삽입 정렬 카드를 선택해 비교 횟수 6회와 배터리 변화를 확인한 플레이 화면입니다.*

*[그림] 그림 4. 10개 학문 분야 구성을 확인하기 위해 추가 실행한 화성학 게임 Street Band와 ESI v5 응급 분류 게임 Who's Next입니다.*

### 저장소 분해로 확인한 5계층 구조

저장소 디렉터리와 파일 수를 직접 세어 확인한 5계층 구성은 아래와 같습니다.

- **1계층 Skills (`harness/skills/`):** 에이전트 설치 대상 35종과 역할 정의인 `ga-roles`를 합쳐 36개 디렉터리가 들어 있습니다. `ga-start`, `ga-domain`, `ga-game-design`, `ga-art-direction`, `ga-ux-flow`, `ga-environment`, `ga-mod`까지 28개 게임 스튜디오 직무를 마크다운 스킬로 정의했습니다.
- **2계층 Kits와 Schemas (`harness/kits/`):** `flat-vector`, `neon-instrument`, `ink-and-paper`, `cozy-pixel` 등 모두 `preview` 상태인 13종 스타일 팩과 `room-management`, `policy-turns`, `card-roguelite` 등 30종 장르 템플릿, `browser`, `scene`, `3d`, `realtime`, `starter-godot`, `starter-unity` 6종 엔진 스타터, `ga.json`과 `window.__GA__` JSON 스키마를 제공합니다.
- **3계층 Agent API (`harness/agent-api/`):** 브라우저의 `GAKernel`과 동일한 `rules.js`를 Node 헤드리스 프로세스로 감싸 JSON Lines나 Loopback HTTP인 `ga env`로 노출합니다. JS 클라이언트와 `Gymnasium`, `PettingZoo`, `Verifiers` 어댑터를 담은 Python `ga-env` 패키지, Random과 Greedy, Tabular Q-Learning, PPO, LLM 베이스라인이 포함돼 있습니다.
- **4계층 `ga` CLI (`harness/cli/`):** 51.4 KB 진입점 `ga.mjs` 아래 **65개 라이브러리 모듈**과 **124개 단위 테스트**가 배치돼 있습니다. 스캐폴딩 `init`, 로컬 프리뷰 `serve`, 인간 체크포인트 `checkpoint`, 6대 자동 검증 `verify`, 정책 신뢰 저장소 `trust`, RL 평가용 `arena`와 `window` 및 `evolve`, 스토어 배포용 `pack`과 `publish`를 단일 바이너리에서 처리합니다.
- **5계층 GameHub와 `ga mod` (`gamehub/`, `games/`):** 10개 분야 16종 런치 게임을 격리 오리진과 오프라인 다운로드 번들로 제공하는 카탈로그 엔진입니다. 2026-12-07에는 보유 중인 PC 게임에 학습 과제를 추가하는 `ga mod` 파이프라인이 들어왔습니다.

*[그림] 그림 5. 실제 저장소 디렉터리와 모듈 수를 분해해 정리한 HKUDS/Game-Anything 5계층 아키텍처입니다.*

## 2. 인간 승인 게이트 3곳을 포함한 9단계 제작 파이프라인

프롬프트 한 번으로 게임을 끝까지 자동 생성하면 조작감이 깨지거나 그래픽 방향이 어긋나기 쉽습니다. Game-Anything은 이를 막기 위해 **9단계 제작 파이프라인** 중 2, 4, 6단계에 사람 확인 게이트인 `ga checkpoint`를 두고, 7단계에 24개 자동 스위트인 `ga verify`를 배치했습니다.

1. **Clarify:** 핵심 행동, 세계관, 지원 기기, 언어를 정해 `requirements.json`에 고정하고, 승패를 가르는 도메인 규칙과 출처를 `design/knowledge.json`에 적은 뒤 `ga spec-check --lint`로 검사합니다.
2. **Style Checkpoint (사람 확인 게이트):** 코드를 작성하기 전에 1280×800 데스크톱과 390×844 모바일 언어별 화면 시안을 `ga checkpoint style`로 띄워 담당자 승인을 `production/checkpoints.json`에 해시로 기록합니다.
3. **Init Template:** `ga init --adopt --template ... --style ...` 명령으로 `GAKernel`, `i18n`, 스타일 토큰과 CC0 에셋 매니페스트를 생성합니다.
4. **Greybox Playtest (사람 확인 게이트):** 첫 2분 분량의 그레이박스를 `ga checkpoint greybox`로 열어 처음 접하는 플레이어가 설명 없이 목표와 첫 행동을 찾는지 점검합니다.
5. **Playable Slice:** 오프닝, 중반, 엔딩, 재도전 루프와 아트 및 피드백을 완성해 `ga serve`로 확인합니다.
6. **Revise와 Build-ID (사람 확인 게이트):** `ga build-id` 다이제스트로 빌드와 피드백, 수정 이력을 묶으며 2~3회 다듬습니다.
7. **Verify (자동 게이트):** `ga verify`로 6대 축과 24개 세부 스위트를 실행해 `qa/verification.json` 검증 기록을 남깁니다.
8. **Pack과 9단계 Publish:** `ga pack --gif`로 다국어 표지와 GIF를 생성하고 `ga publish`로 GameHub 레지스트리에 등록합니다.

*[그림] 그림 6. 사람 확인 체크포인트 3곳과 6대 자동 검증 게이트가 맞물리는 Game-Anything 9단계 워크플로입니다.*

## 3. 메타 게임 하네스 출하 작전 제작과 규칙 K1~K4 설계

하네스 동작을 직접 검증하기 위해 Game-Anything 명령을 처음부터 끝까지 실행해 **5계층과 9단계, 6대 검증, Agent API를 조작하며 익히는 메타 소개 게임**을 제작했습니다. 현재 전체 화면 `#full` 영역에서 실행되는 게임이 이 결과물입니다.

### flat-vector 스캐폴딩과 승패 결정 규칙 K1~K4 구현

먼저 `node harness/cli/ga.mjs init harness-dispatch --id harness-dispatch --title "하네스 출하 작전 · Harness Dispatch" --style flat-vector` 명령을 실행하자 1초 미만에 `#fbf4da`, `#163346`, `#3a6357`, `#ad402c` 크림 도면 팔레트와 OFL 글꼴 `Atkinson Hyperlegible Next`, Kenney CC0 스프라이트 및 효과음, SHA-256 출처표 `assets/manifest.json`을 갖춘 `flat-vector` 스타일 팩이 준비됐습니다.

객관식 퀴즈를 배제하기 위해 `game/rules.js`에 Game-Anything의 핵심 원리 4가지를 **승패를 가르는 수식 규칙 K1~K4**로 구현했습니다.

- **K1 장애와 계층 매칭:** 매 스프린트마다 `입력 지연(>100ms)`, `텍스트 의존 UI`, `단일 편법 독점`, `규칙 이탈`, `시드 과적합`, `미검증 패키징` 중 하나의 장애가 발생합니다. 원인에 맞는 1~5번 계층 작업대를 눌러 해결하면 2배 회복과 **예산 +2 환급**을 받고, 넘기면 해당 게이지가 크게 깎입니다.
- **K2 선검증 후출하 게이트:** 반응성, 온보딩, 규칙충실, 에이전트 4개 게이지를 기준선 이상으로 올린 뒤 **4번 검증 CLI**로 `ga verify` 봉인을 찍어야 **5번 GameHub** 출하가 통과됩니다. 미검증 상태로 출하를 누르면 `ga mod verify` 및 `ga publish`와 동일하게 CI 게이트 거절 감점을 받습니다.
- **K3 단일 편법 방지 규칙:** `ga verify --only dominance` 검증 기준을 규칙으로 반영해 같은 작업대를 두 번 연속 누르면 효율이 40% 낮아지고 편법 경고등이 켜집니다.
- **K4 RL 코파일럿 시너지:** 3번 Agent API로 에이전트 게이지를 65 이상으로 올리면 캔버스를 순찰하는 **RL 코파일럿 드론**이 가동돼 매 스프린트 규칙 충실도 +6과 에이전트 +4를 자동 보강합니다. 하단의 **AI 자동 플레이** 버튼을 누르면 실제 `agents/informed.mjs` 정책이 게임을 푸는 과정이 실시간으로 재생됩니다.

*[그림] 그림 7. ga init --style flat-vector 기반으로 직접 제작한 메타 게임 하네스 출하 작전의 1280×800 데스크톱 오프닝 화면입니다.*

*[그림] 그림 8. notext 기준을 통과하도록 모든 글자를 가려도 구분되게 설계한 중반, 출하 성공, 예산 초과 3단계 캡처입니다.*

*[그림] 그림 9. 세로 전용 440×820 2행 터치 그리드로 구성한 390×844 모바일 한국어 기본 화면과 영어 전환 실측 화면입니다.*

완성된 정적 게임 번들인 `site/games/game-anything/` 전체 크기는 글꼴, 스프라이트, 규칙, 한국어 및 영어 번역을 모두 합쳐 **192 KB**입니다. 외부 백엔드나 API 키가 필요 없어 Cloudflare Pages 정적 호스팅에서 바로 열리며, 마우스와 키보드 `1`~`5`/`Space`/`R`/`A`를 쓰는 1280px 데스크톱과 390px 모바일 터치 화면을 모두 지원합니다.

## 4. `ga verify` 6대 검증 실측: 공식 런치 게임과 메타 게임 대조

Game-Anything의 품질 관리는 6개 플레이어 관점 아래 24개 자동 및 반자동 스위트를 묶은 `ga verify`가 맡습니다. 공식 대표 런치 게임 `games/sorter`와 직접 만든 `harness-dispatch`에 동일하게 `ga verify --trusted-package --details`를 실행해 네 가지 내부 동작 특성을 확인했습니다.

```
# 공식 런치 게임 검증 (헤드리스 + 신뢰 정책 + 브라우저 스위트)
node harness/cli/ga.mjs verify games/sorter --trusted-package   --only outcome,difficulty,dominance,coverage,groundTruth,determinism,env,mastery --details

# 메타 게임 '하네스 출하 작전' 최종 검증 (총 21개 세부 스위트 PASS)
node harness/cli/ga.mjs verify harness-dispatch --trusted-package   --only onboarding,spec,feel,outcome,dominance,coverage,groundTruth,determinism,env,mastery --details
```

*실행 결과*

```
✓ launch       PASS    loads, API complete, no errors (1,767 ms)
✓ render       PASS    drawn and alive on supported platforms (4,642 ms)
✓ input        PASS    clicked "run-skills", state changed; all actions clickable (613 ms)
✓ restart      PASS    Player Restart works and reset/snapshot/restore exact (235 ms)
✓ coreLoop     PASS    62 episodes ran clean, 62 reached an ending (1,966 ms)
✓ i18n         PASS    ko and en replay the same runs across supported viewports (11,356 ms)
✓ feel         PASS    desktop: U18 p95 click acknowledgement 17.7 ms across 54 trials
✓ onboarding   PASS    shipped locales show goal, first prompt, confirm, next prompt (1,312 ms)
✓ readability  PASS    17 text elements readable at 1080p (1,498 ms)
✓ notext       PASS    44/44 labels, non-text marks, <300ms world pixel diff, distinct win/loss
✓ assets       PASS    10 asset files (reuse 10, SHA-256 provenance verified)
✓ world        PASS    world 87% of screen, actions in the world, median 17 words
✓ life         PASS    Scene motion visible during idle samples (1,629 ms)
✓ spec         PASS    5 built, 0 missing, 0 broken of 5 (85 ms)
✓ outcome      PASS    informed 100%, random 0%, idle 0%; win in ~18 steps
✓ dominance    PASS    no single action type wins on its own (best: run-skills 0%)
✓ coverage     PASS    4/4 rules exercised in 24 held-out episodes (109 ms)
✓ groundTruth  PASS    every skill rule decides outcome (informed 100%; K1 0%, K2 0%, K3 6%, K4 0%)
✓ determinism  PASS    5 games (105 actions) replayed identically step by step (2,114 ms)
✓ env          PASS    12 tasks verified across diff 1–3, difficulty window passed, no leaks
✓ mastery      PASS    0.0% → 100.0% verified success, 64 held-out seeds, 95% CI [66.0, 100.0] pp
```

*[그림] 그림 10. 공식 런치 게임 games/sorter와 직접 제작한 harness-dispatch의 ga verify 6대 검증 축 실측 대조 결과입니다.*

### `ga verify` 내부 판정 방식과 주의할 함정 4가지

> **주의: 1) 공식 `games/sorter`가 `feel` U18(>350ms)에서 탈락한 원인**
>
> `harness/cli/lib/ux.mjs`의 `armLatency()` 코드를 열어 보니, 클릭 전 3프레임 동안 변하지 않는 버튼, `[data-ga-feedback]` 요소, 캔버스 해시를 기준선으로 삼고 클릭 직후 변화가 일어날 때까지의 지연이 p95 100 ms 이하인지 측정하고 있었습니다. 상시 대기 애니메이션이 도는 캔버스는 3프레임 연속 해시가 달라 기준선에서 제외되므로, DOM 피드백 요소에 `data-ga-feedback`을 달지 않으면 350 ms 초과 타임아웃이 발생합니다. 메타 게임에 `data-ga-feedback`을 추가하자 p95 지연이 **350 ms 초과에서 17.7 ms**로 줄어들며 통과했습니다.

- **2) `ux`, `readability`, `world`의 모바일 및 가독성 기준:** `ux` U7은 390×844 세로 화면뿐 아니라 **844×390 가로 화면**에서도 버튼 크기 44×44px 이상과 간격 8px 이상을 요구하며, `games/sorter`도 390px 카드 간격 4.0px 때문에 실패했습니다. `readability`는 1080p에서 모든 DOM 글자 크기 18px 이상을, `world`는 화면 글자 수 중앙값 80단어 이하를 요구합니다.
- **3) `groundTruth` 오개념 정책 자동 대조:** `rules.js`의 `tags(S, a)` 함수가 `K1:follow`/`K1:violate` 태그를 내보내면 하네스가 자동으로 오개념 에이전트인 `mis:K1`부터 `K4`까지 합성해 실행합니다. 메타 게임은 K1 0%, K2 0%, K3 6%, K4 0% 대 정상 100% 승률로 4개 규칙 모두 승패 결정력을 입증했습니다.
- **4) 미통과 및 미실행(NOT\_RUN) 항목 기록:** 메타 게임에서 `copy`는 첫 화면 전용 `[data-ga-copy="title"]` 요소 미배치로, `difficulty`는 `design/levels.json`의 `turnPressure` 세부 포맷 불일치로, `art`는 라이브 A1/A9 참조 보드 미제공으로 실패했습니다. `ux`는 캔버스 게이지에 DOM `[data-ga-meter]`를 붙이지 않아 U7 통과 뒤 `NOT_RUN`으로 처리됐습니다. `firstlook`과 `blind`는 외부 사람이나 모델 심사 전까지 항상 `NOT_RUN`이며, `anim` 스위트는 `games/sorter`에서 180초를 넘겨 강제 종료했습니다.

## 5. 헤드리스 Agent API, Python Q-Learning 재현, `ga mod` 구조

Game-Anything을 RL 연구와 에이전트 평가 환경으로 연결하는 계층이 `harness/agent-api/`입니다. `ga env games/sorter`를 JSON Lines 표준 입출력으로 실행하면 `reset`, `step`, `close` 3개 명령으로 결정론적 환경을 구동하며, 규칙에 어긋난 행동은 즉시 `{"error":{"message":"Illegal action for player"}}` 응답으로 차단됩니다.

3개 게임 환경에서 헤드리스 평가인 `ga arena`와 Python Tabular Q-Learning 학습 스크립트 `harness/agent-api/baselines/train.py`를 직접 실행했습니다. macOS 기본 Python 3.9.6은 최소 요구 버전인 `>=3.10`보다 낮아 Python 3.12로 실행했습니다.

| 실행 환경 | 실행 조건 | 소요 시간 | 주요 정책 승률, Held-out 64시드 | 비고 |
| --- | --- | --- | --- | --- |
| `games/sorter` (Big-O Warehouse) | `ga arena --split heldout --n 64` 3정책 × 64 = 192에피소드 | **0.729초** | `informed` **96.9%** (62/64) `random` 1.6% (1/64) `ablated` 0.0% (0/64) | 오개념 정책은 64판 전패 |
| `examples/market` Python RL 학습 | `train.py --n 768`, 20,473결정 이후 `ga arena --n 64` | 학습 **2.763초** 평가 **0.733초** | `q-learning.py` **64.1%** (41/64) `random-policy.py` 3.1% (2/64) `greedy.py` 0.0% (0/64) | README 공식 수치인 41/64, 2/64, 0/64와 100% 동일 재현 |
| `harness-dispatch` 메타 제작 게임 | `ga arena --split heldout --n 64` 3정책 × 64 = 192에피소드 | **0.28초** | `informed` **100.0%** (64/64) `random` 4.7% (3/64) `ablated` 0.0% (0/64) | 브라우저와 헤드리스 24스텝 완전 일치 |

*[그림] 그림 11. 3개 환경의 ga arena 64시드 실측 승률과 Python 3.12 Tabular Q-Learning 2.76초 학습 및 재현 로그입니다.*

### 보유 중인 PC 게임에 학습 모드를 만드는 2026-12-07 신규 `ga mod`

공개 다음 날인 2026-12-07에 추가된 `ga mod`는 브라우저 게임을 새로 만드는 대신 사용자가 보유한 Minecraft, Civilization VI 등 PC 게임용 학습 모드나 월드를 만드는 파이프라인입니다. `ga mod match`, `init` 또는 `remix`, `plan`, 결정론적 ZIP을 묶는 `build`, `verify` 순서로 실행됩니다.

확인 과정에서 **문서와 코드 사이의 표기 차이**와 **실행 검증 게이트**가 드러났습니다. README News에는 6개 게임 지원으로 적혀 있지만 `ga mod --help`는 7개 지원으로 출력합니다. `harness/kits/mods/hosts.json`과 `roadmap.json`을 열어 보니 Minecraft Java 1.21.1 + NeoForge + Create 6.0, Civilization VI Gathering Storm, Cities: Skylines 1세대, GTA V FiveM, Stardew Valley 1.6 SMAPI + Content Patcher, Terraria tModLoader, Skyrim SE까지 7개 호스트가 정의돼 있고, 이 중 `village-testimony`가 예시인 **Skyrim SE만 `stage: "planned"`** 상태였습니다. `ga mod verify`는 빌드된 ZIP 바이트 그대로 실제 PC 게임에서 플레이한 기록을 첨부하기 전까지 `not_run`(exit 1)을 반환해 미검증 모드의 GameHub 다운로드를 차단합니다.

*[그림] 그림 12. hosts.json과 roadmap.json 분해 결과 및 도시 교통 주제로 ga mod match를 실행한 실측 출력입니다.*

## 6. 주요 대안 5대 진영 비교와 선택 기준

AI로 게임을 제작하거나 에이전트 훈련 환경을 구축하는 도구는 5대 진영으로 나뉩니다. 2026-12-07 기준 GitHub API 실측 수치와 공식 요금제 및 문서를 기준으로 Game-Anything과 비교했습니다.

*[그림] 그림 13. 2026-12-07 실측을 바탕으로 정리한 Game-Anything 대 Rosebud AI, Phaser/Three.js+에이전트, 월드 모델, Gymnasium/PettingZoo, Godot/Unity AI 비교표입니다.*

- **Rosebud AI 비교 (브라우저 노코드 AI 게임 빌더):** Rosebud AI는 웹 채팅 Rosie로 2D/3D 게임과 스프라이트, 스카이박스를 몇 분 안에 만들어 바로 웹 호스팅합니다. 주 10,000크레딧을 주는 비상업 공개용 무료 플랜부터 월 $15 Indie, 상업 권리를 주는 월 $30 10x Dev, **코드 다운로드가 열리는 월 $50 Pro**까지 크레딧 과금제로 운영됩니다. 개발 환경이 없는 비개발자의 빠른 시안 제작에는 Rosebud가 편하지만, 로컬 코드 소유와 자동 규칙 검증 `groundTruth`, 헤드리스 RL 훈련은 지원하지 않습니다.
- **스타 40,980개 Phaser 및 스타 120,578개 Three.js + 일반 코딩 에이전트 비교:** 범용 프론트엔드 게임 엔진에 Claude Code나 Codex를 붙이는 방식은 그래픽과 물리 자유도, 생태계 규모에서 가장 앞섭니다. Game-Anything도 내부에 Phaser와 Three.js 엔진 템플릿을 포함하고 있습니다. 다만 일반 에이전트에게 바로 맡기면 DOM과 시뮬레이션 코드가 섞여 편법 검증, 시드 결정론, 모바일 터치 간격 검사를 매번 직접 작성해야 합니다. Game-Anything은 이 **QA와 도메인 검증, RL 분리 계층**을 재사용 가능한 하네스로 묶어 둔 도구입니다.
- **World Labs Marble, DeepMind Genie 4, Decart Oasis 등 월드 모델 비교:** 3D Gaussian Splat과 메시 공간을 만드는 Marble, Gemini 연동 실시간 물리 및 오디오 시뮬레이션인 Genie 4, 트랜스포머 프레임 예측 기반 Oasis는 전통적인 게임 엔진 없이 픽셀과 3D 세계를 생성합니다. 시각 몰입과 물리 AI 연구에 쓰이지만 GPU 추론 비용이 크고 비결정적 오차가 생겨 정렬 비교 횟수 6회나 약물 반감기 용량 같은 정확한 도메인 규칙을 검증하거나 정적 HTML로 배포할 수 없습니다.
- **스타 12,886개 Farama Gymnasium 및 스타 3,564개 PettingZoo 비교:** 강화학습 환경 API의 표준입니다. Game-Anything은 이를 대체하지 않고 `ga-env` 파이썬 패키지로 Gymnasium, PettingZoo, Verifiers 인터페이스를 그대로 연결합니다. 순수 RL 벤치마크만 필요하면 Gymnasium을 바로 쓰는 편이 가볍고, 사람이 브라우저에서 직접 조작하는 학습 게임과 RL 환경을 단일 코드베이스로 유지할 때 Game-Anything이 유리합니다.
- **스타 121,665개 Godot 및 Unity AI 워크플로 비교:** Steam이나 모바일 상용 출시, 복합 3D 셰이더와 물리 연산, 네이티브 성능이 목표라면 Godot이나 Unity를 써야 합니다. Game-Anything은 `starter-godot`과 `starter-unity` 웹 익스포트 스타터 및 실측 PC에서 Godot 4.7.2 자동 감지를 확인한 `ga doctor` 엔진 감지로 연결 통로를 열어 두었으나, 주된 활용처는 가벼운 정적 브라우저 게임과 교육 시뮬레이션입니다.

## 7. `ga trust` 보안 경계, 용량 제약, 미실측 범위

도입 전에 확인해야 할 보안 경계와 운영 제약 4가지를 정리했습니다.

*[그림] 그림 14. 도입 의사결정 기준과 ga trust 권한 경계, 디스크 점유량, 검증 병목, 미실측 항목 요약입니다.*

1. **외부 정책 파일 실행 권한 (보안 위험도 높음):** `ga arena`와 `ga verify`의 `coverage`, `mastery` 스위트는 게임 폴더 안의 정책 파일인 `agents/*.mjs`와 `*.py`를 **호스트 OS 권한의 서브프로세스**로 실행합니다. Game-Anything은 이를 기본 차단해 `NOT_RUN`으로 두고, `ga trust <dir> --list`로 파일과 전이 import를 검토한 뒤 `~/.config/game-anything/trusted-policies.json`에 SHA-256 해시를 등록해야 실행하도록 막아 두었습니다. 출처가 불분명한 외부 게임 패키지에 `--trusted-package` 플래그를 바로 붙이면 위험합니다.
2. **디스크와 의존성 비용 (중간):** 16종 게임과 스토어 GIF가 포함된 저장소 클론이 641 MB, Playwright Chromium 설치가 293 MB로 합계 **약 934 MB**를 차지합니다. `npm install` 실행 시 `esbuild@0.28.2`의 `postinstall` 스크립트가 동작하며, Python RL 어댑터는 Python 3.10 이상이 필수입니다.
3. **초기 생태계 미완성 구간 (중간):** 13종 스타일 팩이 모두 `preview` 상태이며, 공식 런치 게임 `games/sorter`도 최신 `ga verify`에서 `feel`, `ux`, `world`, `coverage`, `art` 일부 항목이 실패하고 `anim`이 180초 이상 멈췄습니다. `firstlook`과 `blind`는 외부 사람이나 `--firstlook-provider` 모델 심사가 없으면 통과 처리되지 않습니다.
4. **이번 검증에서 실행하지 않은 범위 (미실측):** `starter-godot`과 `starter-unity` 실제 웹 익스포트 빌드, `ga mod`로 만든 ZIP을 Minecraft나 Cities: Skylines 클라이언트에 넣어 돌리는 `ga mod verify`, `--policies llm+provider` 유료 LLM 실시간 대전, 온라인 플랫폼 `agx.cool` 라이브 아레나와 PR 심사 절차, Windows WSL 환경 설치는 이번 범위에서 실행하지 않았습니다.

## 부록: 실측 환경, 커밋 정보, 오픈소스 라이선스 고지

**측정 환경:** macOS Apple M4 Pro, Node.js `v24.16.0`, Python `3.12.13`(시스템 기본 3.9.6은 RL 어댑터 비호환), Chromium 159.0.8154.6 build v1255 기반 Playwright `1.65.1`.

**대상 저장소:** [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything), 버전 `0.1.1`, 커밋 `1b7dd04342098c56cf0a4713cef7195f0ce27b98` (`2026-12-07 18:21:38 +0800`), MIT License, 2026-12-07 API 실측 기준 GitHub 스타 1,632개 및 포크 167개.

**라이선스 및 자산 출처:** 이 글에 수록된 공식 GameHub, `Big-O Warehouse`, `Street Band`, `Who's Next` 실행 캡처와 CLI 출력은 `HKUDS/Game-Anything`의 MIT 라이선스 및 동봉된 `THIRD_PARTY_NOTICES.md`를 따릅니다. `site/games/game-anything/`에 배치된 메타 게임 `하네스 출하 작전`의 `Atkinson Hyperlegible Next` 글꼴(OFL-1.1, Braille Institute)과 Kenney CC0 자산(Cartography Pack / Impact Sounds)은 각 원저작자 라이선스를 따르며 Fieldbook 본문과 도표는 CC BY 4.0으로 공개합니다.
