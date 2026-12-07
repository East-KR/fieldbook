---
name: 2026-12-07-game-anything
description: "원문 글: Game-Anything, 플레이하며 배우는 5계층 게임·RL 하네스. HKUDS의 오픈소스 게임·강화학습 하네스 Game-Anything(v0.1.1 · MIT · ★1,632)을 Apple M4 Pro에서 직접 설치·검증하고, 이 하네스로 직접 제작해 ga verify 21개 스위트를 통과시킨 메타 HTML5 게임 하네스 출하 작전(Harness Dispatch)을 전체 화면(#full)에 탑재했어요. 게임 안에서 5계층·9단계·6대 검증·Agent API를 직접 플레이하고, 인게임 도감 · 실측 리포트 패널에서 14장 실측 자료와 메이저 대안 6종 비교를 함께 확인할 수 있어요."
metadata:
  type: "article"
  title: "Game-Anything, 플레이하며 배우는 5계층 게임·RL 하네스"
  date: "2026-12-07"
  repo: "HKUDS/Game-Anything"
  tags: ["게임", "에이전트", "워크플로", "테스트", "에이전트 스킬", "LLM 평가"]
  reading_minutes: 18
  byline: "github.com/HKUDS/Game-Anything 읽는 데 18분 · 플레이 5분 v0.1.1 · commit 1b7dd04 (2026-12-07)"
  human_page: "../../site/2026-12-07-game-anything.html"
---

# Game-Anything, 플레이하며 배우는 5계층 게임·RL 하네스

HKUDS의 오픈소스 게임·강화학습 하네스 Game-Anything(v0.1.1 · MIT · ★1,632)을 Apple M4 Pro에서 직접 설치·검증하고, 이 하네스로 직접 제작해 ga verify 21개 스위트를 통과시킨 메타 HTML5 게임 하네스 출하 작전(Harness Dispatch)을 전체 화면(#full)에 탑재했어요. 게임 안에서 5계층·9단계·6대 검증·Agent API를 직접 플레이하고, 인게임 도감 · 실측 리포트 패널에서 14장 실측 자료와 메이저 대안 6종 비교를 함께 확인할 수 있어요.

## 요약

**🎮 이 글의 전체 보기는 직접 만든 플레이 가능한 Game-Anything 메타 게임이에요**

`ga init --style flat-vector`로 제작해 `ga verify` 21개 스위트를 통과한 **하네스 출하 작전**을 바로 플레이하고, 인게임 **도감 · 실측 리포트(14장)** 패널을 열어 보세요.

▶ 게임 바로 플레이하기 →

## 세 줄 요약

- **퀴즈 대신 규칙으로 배우는 5계층 하네스:** `HKUDS/Game-Anything`(v0.1.1 · MIT · ★1,632)은 단일 순수 `rules.js`로 사람용 브라우저 게임과 헤드리스 RL 환경(Gymnasium·PettingZoo)을 동시에 구동해요.
- **직접 제작해 검증한 메타 게임 '하네스 출하 작전':** `#full`에 탑재된 192 KB HTML5 게임을 직접 만들고 `ga verify`를 돌려 `feel` p95 **17.7 ms**·`notext` 44/44·`groundTruth`(오개념 0~6% vs 정상 100%)·`mastery` **0%→100%** 등 21개 스위트를 통과시켰어요.
- **현실적 한계와 대안 비교:** 13종 스타일 팩이 모두 `preview`이고 `ga trust` 정책 서브프로세스 권한 경계가 있지만, 교육 시뮬레이션+자동 규칙 검증+RL 훈련을 한 번에 묶는 영역에선 대안 6종 중 독보적이에요.

HKUDS가 공개한 오픈소스 게임 제작·RL 훈련 하네스 `Game-Anything`(v0.1.1 · MIT · ★1,632)을 Apple M4 Pro에서 직접 클론·실행하고, 이 하네스 자체를 플레이하며 배우는 메타 게임 `하네스 출하 작전(Harness Dispatch)`을 직접 만들어 `ga verify` 24개 스위트와 헤드리스 `ga arena`·Python Q-Learning까지 실측한 뒤 메이저 대안 5대 진영(6종)과 비교했어요.

**판정: 학습용 인터랙티브 게임과 RL 환경을 한 번에 만들고 검증하려면 강력해요** 단일 순수 `rules.js` 커널로 브라우저 게임과 헤드리스 Gymnasium·PettingZoo 환경을 동시에 구동하고, `feel`·`ux`·`notext`·`dominance`·`groundTruth`·`mastery` 6대 자동 검증으로 '편법 승리'와 '규칙 이탈'을 수치로 잡아내는 설계가 독보적이에요. 다만 13종 스타일 팩이 전부 `preview` 단계이고, 641 MB 저장소·293 MB Chromium 캐시와 `anim` 180초+ 지연, `ga trust` 정책 서브프로세스 권한 경계는 알고 도입해야 해요.

### Game-Anything이 지식 한 줄을 플레이 가능한 게임과 RL 환경으로 바꾸는 5계층

1. **1. Skills 핸드북 (36개 디렉터리)**: `ga-start`·`ga-domain`·`ga-ux-flow` 등 28개 직무 지침으로 도메인 규칙(`design/knowledge.json`)과 요구사항(`requirements.json`)을 먼저 동결해요.
2. **2. Kits & Schemas (13 스타일 · 30 장르 · 6 엔진)**: `flat-vector` 같은 CC0·OFL 내장 스타일 팩과 `GAKernel` 브라우저·3D·Godot·Unity 템플릿으로 빠르게 뼈대를 세워요.
3. **3. Agent API & RL (동일 rules.js 공유)**: 브라우저 `window.__GA__`와 헤드리스 `ga env`(JSON Lines/HTTP)·Python `Gymnasium`이 같은 시드와 규칙을 실행해요.
4. **4. ga CLI 자동 검증 (65모듈 · 24스위트)**: `ga verify`가 Playwright Chromium과 헤드리스 시뮬레이션으로 반응성(`feel`)·비언어 단서(`notext`)·규칙 충실도(`groundTruth`)를 판정해요.
5. **5. GameHub & ga mod (16종 런치 · 7개 모드 호스트)**: 10개 분야 16종 런치 게임을 격리 오리진으로 호스팅하고, 12월 7일 추가된 `ga mod`로 Minecraft·Civ VI 등 보유 게임용 학습 모드를 생성해요.

### 퀴즈 대신 '규칙에 지식을 심는' 5계층 하네스와 16종 런치 게임

`HKUDS/Game-Anything`은 2026-12-06 공개 하루 만에 GitHub ★1,632·포크 167을 모은 MIT 라이선스 하네스예요. Claude Code·Codex·Cursor·Gemini CLI·OpenCode·Copilot·WorkBuddy·nanobot 8개 코딩 에이전트에 설치해 쓰고, '수동 퀴즈 금지: 지식은 게임 규칙 자체에 녹인다'를 제1원칙으로 삼아요.

저장소(641 MB, `npm install` 1.355초·29개 패키지)를 직접 띄워 보니 `Big-O Warehouse`(정렬 복잡도), `Street Band`(화성학), `Who's Next`(응급 중증도 ESI v5) 등 10개 분야 16종 런치 게임이 `ga hub`와 `ga serve`로 즉시 열렸어요.

*[그림] 로컬에서 ga hub --root .으로 실행한 GameHub 16종 런치 카탈로그예요 (직접 실행).*

*[그림] 저장소 구조와 65개 CLI 모듈을 분해해 정리한 Game-Anything 5계층 아키텍처예요 (실측 제작).*

단, `ga init`과 워크스페이스 설치 스크립트는 Unix 셸·심볼릭 링크를 써서 공식 문서도 Windows 네이티브 대신 WSL 환경을 권고해요.

### 직접 만든 메타 게임 '하네스 출하 작전': 플레이하며 5계층과 6대 검증을 체득해요

이 글의 전체 보기(`#full`)는 단순 텍스트 대신 실제로 `ga init --style flat-vector`로 제작한 플레이 가능한 HTML5 게임 \*\*하네스 출하 작전(Harness Dispatch)\*\*(정적 자산 192 KB)이 풀스크린 중심으로 열려요.

플레이어는 8스프린트 동안 5계층 작업대(`Skills`·`Kits`·`Agent API`·`ga CLI`·`GameHub`)를 눌러 매 턴 발생하는 검증 장애(입력 지연·텍스트 의존·편법 독점·규칙 이탈·시드 과적합)를 해결하고, `ga verify` 봉인 후 GameHub에 2회 출하해야 해요. 우측 상단 '도감 · 실측 리포트' 버튼으로 언제든 14장 실측 분석 패널을 열 수 있어요.

*[그림] ga init --style flat-vector로 직접 제작한 메타 게임 '하네스 출하 작전' 데스크톱(1280×800) 플레이 화면이에요 (직접 제작).*

*[그림] notext 게이트를 통과하도록 텍스트 없이도 구분되는 중반·승리(에메랄드 체크)·패배(암전 적색 X) 상태예요 (직접 실행).*

### ga verify 24개 스위트 정밀 실측: 공식 런치 게임도 걸리는 깐깐한 게이트

실제로 `ga verify --trusted-package`를 돌려 보니 공식 대표작 `games/sorter`조차 `feel` U18(상시 캔버스 애니메이션 간섭으로 클릭 인지 >350 ms), `ux` U7(390px 카드 간격 4.0 px < 8 px), `world`(중국어 화면 90단어 > 80단어), `coverage`(K6 미실행)에서 FAIL이 떴고 `anim`은 180초 이상 멈췄어요.

원인을 `harness/cli/lib/ux.mjs`에서 추적해 `#hud`·말풍선에 `data-ga-feedback`을 달고 모바일 2행 터치 그리드·진보적 온보딩(1턴 선택지 4개 이하)을 적용하자, 우리가 만든 메타 게임은 `feel` p95 \*\*17.7 ms\*\*, `notext` 44/44, `world` 17단어, `coverage` 4/4, `groundTruth` K1–K4(오개념 승률 0~6% vs 정상 100%), `mastery` \*\*0.0% → 100.0%\*\*까지 총 21개 세부 스위트를 통과했어요.

*[그림] 공식 런치 게임 games/sorter와 직접 만든 메타 게임 harness-dispatch의 ga verify 6대 축 실측 대조표예요 (실측 제작).*

- 17.7 ms: 메타 게임 `feel` U18 p95 클릭 반응(54회 실측, 기준 ≤100 ms)
- 0.0 → 100 %: 메타 게임 `mastery` held-out 64시드(random → informed)
- 2.76 초: Python Q-Learning 768에피소드 학습(20,473결정) → 64.1% 승률
- 192 KB: 메타 게임 정적 웹 자산 전체 크기(백엔드 없이 Cloudflare Pages 즉시 실행)

### 헤드리스 Agent API · Python Q-Learning 완전 재현 & 신규 `ga mod` 실측

`ga arena games/sorter --split heldout --n 64`는 0.729초 만에 192에피소드를 돌려 `informed` 96.9%(62/64) vs `ablated` 0%(0/64) vs `random` 1.6%(1/64)를 뽑았어요. Python 3.12로 `market` 예제에 Tabular Q-Learning을 768에피소드(2.763초) 학습시키자 README 공식 수치와 비트 단위로 동일한 41/64(64.1%) vs random 2/64(3.1%)가 재현됐어요.

2026-12-07 추가된 `ga mod`는 Minecraft Java 1.21.1·Civ VI·Cities: Skylines·GTA V FiveM·Stardew Valley·Terraria·Skyrim SE(예정) 7개 호스트를 정의해요(README는 6개, CLI `--help`는 7개 표기). `ga mod match`로 도시 교통 주제를 질의하니 1초 안에 `Cities: Skylines / port-congestion`을 1순위로 추천했어요.

*[그림] ga arena 3종 게임 실측 승률과 Python Q-Learning 학습·평가 터미널 로그예요 (직접 실행).*

*[그림] ga mod 7개 게임 호스트 구조와 ga mod match 실행 결과, 문서-코드 차이 실측이에요 (실측 제작).*

### 메이저 대안 5대 진영(6종) 정면 비교: 언제 Game-Anything을 고를까

비개발자가 웹 채팅으로 3D 프로토타입을 바로 호스팅하려면 `Rosebud AI`($0~$100+/월, 코드 다운로드는 Pro $50/월)가 빠르고, 상용 웹 그래픽 자유도는 `Phaser`(★40,980)·`Three.js`(★120,578)+Claude Code/Codex가, 콘솔·Steam 출시는 `Godot`(★121,665)·`Unity AI`가 기본값이에요.

`World Labs Marble`·`DeepMind Genie 4`·`Decart Oasis` 같은 월드 모델은 실시간 3D 공간 생성엔 놀랍지만 교과 수식·규칙 충실도를 결정론적으로 검증할 수 없고, `Gymnasium`(★12,886)·`PettingZoo`(★3,564)는 순수 RL 인터페이스뿐이에요. \*\*'사람이 재밌게 배우는 정적 브라우저 게임'과 '규칙 기반 자동 검증·RL 훈련 환경'을 한 번에 묶는 자리\*\*에서는 Game-Anything이 유일하게 빈칸을 채워요.

*[그림] 2026-12-07 GitHub API·공개 문서 기반 Game-Anything vs 메이저 대안 5대 진영(6종) 비교 매트릭스예요 (실측 제작).*

### Apple M4 Pro · Node v24.16 · Python 3.12 실측 요약

**좋았던 점**

- 순수 `rules.js` 하나로 브라우저 플레이와 헤드리스 `ga env`/`ga arena`가 100% 결정론적으로 동기화돼요(105스텝 오차 0, 64시드 <0.8초).
- `ga verify`가 클릭 반응 속도(`feel`), 비언어 단서(`notext`), 단일 편법 차단(`dominance`), 오개념 정책 대조(`groundTruth`)까지 자동으로 잡아줘요.
- MIT 오픈소스로 `npm install`이 1.355초 만에 끝나고, 빌드된 정적 게임은 192 KB로 Cloudflare Pages 등에 무백엔드 배포가 가능해요.

**아쉬운 점 · 미실측**

- 13종 스타일 팩이 전부 `preview` 단계이고, 공식 런치 게임(`sorter`)조차 최신 `ga verify`의 `feel`·`ux`·`world`·`coverage` 일부를 통과하지 못했어요.
- `anim` 스위트가 180초 넘게 지연됐고, `firstlook`·`blind`는 외부 사람·모델 심사 전 `NOT_RUN`이며, 저장소(641 MB)+Chromium(293 MB) 용량이 꽤 커요.
- Unity/Godot 웹 익스포트, `ga mod` 실게임 인게임 플레이, `llm+provider` 유료 LLM 정책 대결, AGX 온라인 아레나는 미실측이에요.

### 누구에게 맞을까요

**이럴 때 좋아요**

- 알고리즘·금융·의학·사내 도메인 지식을 퀴즈가 아닌 인터랙티브 HTML5 시뮬레이션 게임으로 만들어 배포하려는 개발자·교육 팀
- 사람용 브라우저 플레이와 동일한 규칙·시드에서 RL 에이전트(Gymnasium·PettingZoo·Q-Learning·PPO)를 함께 벤치마킹하려는 AI 연구자

**이럴 땐 글쎄요**

- 코딩 에이전트·CLI·Playwright 없이 브라우저 채팅만으로 3D 게임을 뽑고 싶은 비개발자(→ Rosebud AI)
- 네이티브 셰이더·고프레임 3D 상용 타이틀을 Steam·모바일 앱스토어에 출시하려는 게임 스튜디오(→ Godot·Unity 직행)

### 어디에 써먹을 수 있을까

- **기술 블로그·제품 소개를 플레이 가능한 인터랙티브 HTML5 메타 게임으로 제작할 때** [해 봤어요]: 이 글의 전체 보기(`#full`)처럼 `ga init` + `flat-vector`로 192 KB 정적 게임을 만들어 `ga verify` 21개 스위트를 통과시키고 Cloudflare Pages에 바로 배포했어요.
- **도메인 규칙이 실제로 승패를 가르는지 오개념 에이전트로 자동 검증할 때** [해 봤어요]: `design/knowledge.json`의 K1–K4 규칙과 `tags()`를 연결해 `groundTruth`에서 오개념 승률 0~6% vs 정상 100%를 2.67초 만에 수치 검증했어요.
- **같은 규칙으로 Python Tabular Q-Learning·PPO 에이전트를 빠르게 훈련·평가할 때** [해 봤어요]: `market` 예제에서 768에피소드(2.763초) 학습 후 64개 held-out 시드 64.1% 승률을 재현했고, `sorter`·메타 게임 `ga arena`를 <0.8초로 확인했어요.
- **보유 중인 PC 게임(Minecraft·Cities: Skylines 등)에 학습 챌린지 모드를 생성할 때** [일부만 해 봤어요]: `ga mod match`로 호스트 매칭과 7개 호스트 매니페스트 구조를 확인했고, 실제 PC 게임 내 모드 실행 검증(`ga mod verify`)은 게임 미보유로 미확인이에요.

### 설치 전에 알아 둘 것

- [높음] `ga arena`·`ga verify`의 외부 정책 파일(`agents/*.mjs`, `*.py`)은 호스트 OS 권한의 서브프로세스로 실행돼요. 기본 차단되며 `ga trust <dir>`로 SHA-256을 검토·승인하거나 커뮤니티 제출물은 격리 컨테이너에서 실행해야 해요.
- [중간] 저장소 클론 641 MB(16종 게임 미디어 포함) + Playwright Chromium 293 MB가 필요하고 `npm install` 시 `esbuild@0.28.2` postinstall 스크립트가 경고돼요. Python RL 어댑터는 Python ≥ 3.10이 필수라 macOS 기본 Python 3.9로는 실행되지 않아요.
- [낮음] 13종 스타일 팩이 모두 `preview` 상태이고, `anim` 스위트는 복합 캔버스에서 180초+ 지연될 수 있어요. Windows 네이티브 설치는 미검증이며 WSL을 권장해요.

### 바로 시작하려면

검토하지 않은 외부 게임 패키지에 `--trusted-package`를 바로 붙이지 말고 먼저 `ga trust <dir> --list`로 정책 파일과 의존성을 확인하세요.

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
하네스 출하 작전 · Game-Anything

9단계 **1/9**
검증 **0/6**
출하 **0/2**

요약 보기
📖 도감 · 실측 리포트 14장
⛶ 전체화면

IN-GAME CODEX · FIELDBOOK REPORT
**Game-Anything 도감 · 심층 실측 리포트**

✕ 게임으로 돌아가기

5계층 구조
9단계 워크플로
메타 게임 제작기
6대 검증 실측
Agent API · ga mod
대안 6종 비교
주의점 · 미실측

## 세 줄 요약

- **퀴즈 대신 규칙으로 배우는 5계층 하네스:** `HKUDS/Game-Anything`(v0.1.1 · MIT · ★1,632)은 36개 스킬·65개 CLI 모듈·13종 스타일 팩·30종 장르 템플릿으로 하나의 순수 `rules.js`에서 사람용 브라우저 게임과 헤드리스 RL 환경(Gymnasium·PettingZoo)을 동시에 뽑아내요.
- **직접 제작해 검증한 메타 게임 '하네스 출하 작전':** 이 페이지 전체 보기(`#full`)에 탑재된 192 KB HTML5 게임을 `ga init --style flat-vector`로 직접 만들고 `ga verify`를 돌려 `feel` p95 **17.7 ms**·`notext` 44/44·`groundTruth`(오개념 0~6% vs 정상 100%)·`mastery` **0%→100%** 등 21개 스위트를 통과시켰어요.
- **현실적 한계와 포지셔닝:** 공식 런치 게임(`games/sorter`)도 최신 `ga verify`의 `feel`·`ux`·`world`·`coverage` 일부에서 걸렸고, `ga trust` 정책 서브프로세스 권한 경계와 641 MB+293 MB 용량 부담이 있지만, 교육 시뮬레이션+RL 벤치마크를 한 번에 자동 검증하는 영역에선 대안 6종 중 독보적이에요.

## 1. Game-Anything이란: 퀴즈 대신 '규칙에 지식을 심는' 5계층 하네스

`HKUDS/Game-Anything`은 홍콩대 데이터 사이언스 연구실(HKUDS)이 2026-12-06 공개한 오픈소스 게임 제작·강화학습(RL) 하네스예요. 공개 하루 만인 2026-12-07 기준 GitHub 스타 **1,632개**, 포크 **167개**, MIT 라이선스로 빠르게 주목받고 있어요. Claude Code·OpenAI Codex·Cursor·Gemini CLI·OpenCode·GitHub Copilot·WorkBuddy·nanobot 등 8개 코딩 에이전트 워크스페이스에 `scripts/install.sh`로 설치해 사용해요.

핵심 철학은 단 한 문장으로 요약돼요. **"No passive quizzes: the knowledge is embedded in the rules of the game."** 객관식 문제에 배경 그래픽만 씌우는 기존 에듀테크 게임과 달리, 알고리즘 비교 횟수·화성 기능·응급실 중증도 분류(ESI v5)·약동학 반감기 같은 도메인 수식과 의사결정 규칙을 순수 자바스크립트 시뮬레이션(`game/rules.js`)에 그대로 구현해요. 그래서 플레이어가 이기려면 어쩔 수 없이 개념을 체득해야 하고, 똑같은 `rules.js` 위에서 AI 에이전트도 헤드리스로 강화학습 훈련을 돌릴 수 있어요.

*[그림] 그림 1. 로컬에서 node harness/cli/ga.mjs hub --root .으로 띄운 GameHub 16종 런치 카탈로그 화면이에요 (직접 실행).*

로컬(Apple M4 Pro, Node v24.16.0, Python 3.12.13)에서 저장소(커밋 `1b7dd04`, 2026-12-07 18:21 +0800)를 클론하니 디스크 크기는 **641 MB**(16종 런치 게임과 스토어 GIF·미디어 포함)였고, `npm install`은 **1.355초** 만에 29개 패키지를 설치했어요. 다만 `esbuild@0.28.2`의 `postinstall` 스크립트 경고가 떴고, 자동 브라우저 검증을 돌리려면 `npx --no-install playwright install chromium`으로 Chromium 159(191.9 MiB + headless shell 100.8 MiB, 총 약 **293 MB**)를 추가로 받아야 해요.

대표 런치 게임인 **Big-O Warehouse**(`games/sorter`)를 `ga serve games/sorter`로 띄워 직접 플레이해 보니, 컨베이어 벨트 위 화물 무게 배열을 보고 삽입 정렬·병합 정렬·퀵 정렬·계수 정렬 카드를 고르는 구조였어요. 각 카드는 실제 알고리즘을 화물 배열에 돌려 나온 **정확한 키 비교 횟수**만큼 로봇 배터리를 차감해요. 정렬이 거의 끝난 트럭에 `O(n log n)` 대신 삽입 정렬을 내야 배터리가 남고, `n`이 커지면 2차 정렬이 배터리를 바닥내며, 병합 정렬은 바닥 슬롯(`Θ(n)` 공간)이 부족하면 쏟아져 벌점을 받아요.

*[그림] 그림 2. ga serve games/sorter로 로컬 실행한 알고리즘 학습 게임 Big-O Warehouse 오프닝 화면이에요 (직접 실행).*

*[그림] 그림 3. 첫 트럭에서 삽입 정렬 카드를 선택해 비교 횟수 6회와 배터리 변화를 실시간 확인한 플레이 화면이에요 (직접 실행).*

*[그림] 그림 4. 10개 학문 분야 스펙트럼을 확인하려고 추가 실행한 화성학 게임 Street Band와 응급 분류(ESI v5) 게임 Who's Next예요 (직접 실행).*

### 5계층 아키텍처 실물 분해

저장소를 열어 내부 구조를 직접 세어 보니 공식 문서가 말하는 5계층이 다음처럼 깔끔하게 분리돼 있었어요.

- **Layer 1 · Skills (`harness/skills/`):** 36개 디렉터리(에이전트 설치 대상 35종 + `ga-roles` 역할 정의). `ga-start`, `ga-domain`, `ga-game-design`, `ga-art-direction`, `ga-ux-flow`, `ga-environment`, `ga-mod`까지 28개 게임 스튜디오 직무를 마크다운 스킬로 코드화했어요.
- **Layer 2 · Kits & Schemas (`harness/kits/`):** 13종 스타일 팩(전부 `preview` 상태: `flat-vector`, `neon-instrument`, `ink-and-paper`, `cozy-pixel` 등), 30종 장르 템플릿(`room-management`, `policy-turns`, `card-roguelite` 등), 6종 엔진 스타터(`browser`, `scene`, `3d`, `realtime`, `starter-godot`, `starter-unity`), 그리고 `ga.json`·`window.__GA__` JSON 스키마를 제공해요.
- **Layer 3 · Agent API (`harness/agent-api/`):** 브라우저의 `GAKernel`과 똑같은 `rules.js`를 Node 헤드리스 프로세스로 래핑해 JSON Lines 또는 Loopback HTTP(`ga env`)로 노출해요. JS 클라이언트, Python `ga-env` 패키지(`Gymnasium`·`PettingZoo`·`Verifiers` 어댑터), 그리고 Random·Greedy·Tabular Q-Learning·PPO·LLM 베이스라인까지 들어 있어요.
- **Layer 4 · `ga` CLI (`harness/cli/`):** 진입점 `ga.mjs`(51.4 KB) 아래 **65개 라이브러리 모듈**과 **124개 단위 테스트**가 자리해요. 스캐폴딩(`init`), 로컬 프리뷰(`serve`), 인간 체크포인트(`checkpoint`), 6대 자동 검증(`verify`), 정책 신뢰 저장소(`trust`), RL 아레나(`arena`·`window`·`evolve`), 스토어 패킹(`pack`·`publish`)을 한 바이너리에서 처리해요.
- **Layer 5 · GameHub & `ga mod` (`gamehub/`, `games/`):** 10개 분야 16종 런치 게임을 격리 오리진과 오프라인 다운로드 번들로 서비스하는 카탈로그 엔진이에요. 2026-12-07에는 기존 보유 PC 게임에 학습 챌린지를 주입하는 `ga mod` 파이프라인이 새로 합류했어요.

*[그림] 그림 5. 실제 저장소 디렉터리와 모듈 수를 분해해 정리한 HKUDS/Game-Anything 5계층 아키텍처예요 (실측 제작).*

## 2. 9단계 제작 워크플로와 인간 체크포인트 설계

일반적인 "프롬프트 한 번에 게임 뽑기" 도구와 Game-Anything을 가르는 두 번째 핵심은 **9단계 제작 파이프라인**이에요. 에이전트가 처음부터 끝까지 혼자 코드를 써 내려가면 규칙은 그럴듯해도 조작이 엉망이거나 아트가 산으로 가기 쉬워요. Game-Anything은 이를 막으려고 2·4·6단계에 인간 승인 게이트(`ga checkpoint`)를, 7단계에 24개 자동 스위트(`ga verify`)를 박아 넣었어요.

1. **Clarify:** 핵심 행동·세계관·지원 기기·언어를 확정해 `requirements.json`에 동결하고, 승패를 가르는 도메인 규칙과 출처를 `design/knowledge.json`에 적은 뒤 `ga spec-check --lint`로 검증해요.
2. **Style Checkpoint (인간 게이트):** 코드를 짜기 전에 데스크톱(1280×800)·모바일(390×844) 언어별 화면 시안을 `ga checkpoint style`로 띄워 오너 승인을 `production/checkpoints.json`에 해시로 기록해요.
3. **Init Template:** `ga init --adopt --template ... --style ...`로 `GAKernel`·`i18n`·스타일 토큰과 CC0 에셋 매니페스트를 생성해요.
4. **Greybox Playtest (인간 게이트):** 첫 2분짜리 그레이박스를 `ga checkpoint greybox`로 열어 초심자가 설명 없이 목표와 첫 행동을 찾는지 확인해요.
5. **Playable Slice:** 오프닝·중반·엔딩·재도전 루프와 아트·피드백을 완성해 `ga serve`로 확인해요.
6. **Revise & Build-ID (인간 게이트):** `ga build-id` 다이제스트로 빌드와 피드백·수정 이력을 결속하며 2~3회 다듬어요.
7. **Verify (자동 게이트):** `ga verify`로 6대 축·24개 세부 스위트를 돌려 `qa/verification.json` 증거를 남깁니다.
8. **Pack & 9. Publish:** `ga pack --gif`로 다국어 커버·GIF를 생성하고 `ga publish`로 GameHub 레지스트리에 등록해요.

*[그림] 그림 6. 인간 체크포인트 3곳과 6대 자동 검증 게이트가 맞물리는 Game-Anything 9단계 워크플로예요 (실측 제작).*

## 3. 직접 만든 메타 게임 '하네스 출하 작전(Harness Dispatch)' 제작기

문서만 읽고 리뷰하는 대신, 실제로 Game-Anything 하네스 명령을 처음부터 끝까지 밟아 **"Game-Anything 자체의 5계층·9단계·6대 검증·Agent API를 플레이하며 체득하는 메타 소개 게임"**을 제작했어요. 지금 보고 계신 전체 화면(`#full`) 뒤에서 돌아가는 게임이 바로 그 결과물이에요.

### 하네스 스캐폴딩부터 규칙 설계까지

먼저 `node harness/cli/ga.mjs init harness-dispatch --id harness-dispatch --title "하네스 출하 작전 · Harness Dispatch" --style flat-vector`를 실행하니 1초도 안 돼 `flat-vector` 스타일 팩(따뜻한 크림 도면 팔레트 `#fbf4da`·`#163346`·`#3a6357`·`#ad402c`, OFL 폰트 `Atkinson Hyperlegible Next`, Kenney CC0 스프라이트·효과음과 SHA-256 출처표 `assets/manifest.json`)이 세팅됐어요.

단순 퀴즈를 피하기 위해 `game/rules.js`에 Game-Anything의 핵심 원리 4가지를 **실제 승패를 가르는 수학적 규칙(K1~K4)**으로 심었어요.

- **K1 (장애-계층 매칭):** 매 스프린트마다 `입력 지연(>100ms)`·`텍스트 의존 UI`·`단일 편법 독점`·`규칙 이탈`·`시드 과적합`·`미검증 패키징` 중 하나의 장애가 발생해요. 원인에 맞는 계층 작업대(1~5번)를 눌러 해결하면 2배 회복과 **예산 +2 환급**을 받고, 무시하고 턴을 넘기면 해당 게이지가 크게 깎여요.
- **K2 (선검증 후출하 게이트):** 4개 게이지(반응성·온보딩·규칙충실·에이전트)를 기준선 이상으로 올린 뒤 **4번 검증 CLI**로 `ga verify` 봉인을 찍어야만 **5번 GameHub** 출하가 성공해요. 미검증 상태로 출하를 누르면 `ga mod verify`·`ga publish`와 똑같이 CI 게이트 거절 벌점을 맞아요.
- **K3 (단일 편법 방지 규칙):** `ga verify --only dominance`를 규칙으로 녹여 같은 작업대를 두 번 연속 누르면 효율이 40% 떨어지고 편법 경고 램프가 꺼져요.
- **K4 (RL 코파일럿 시너지):** 3번 Agent API로 에이전트 게이지를 65 이상으로 끌어올리면 캔버스 위를 순찰하는 **RL 코파일럿 드론**이 가동돼 매 스프린트 규칙 충실도(+6)와 에이전트(+4)를 자동 보강해요. 하단의 **AI 자동 플레이** 버튼을 누르면 실제 `agents/informed.mjs` 정책이 게임을 푸는 과정을 실시간으로 구경할 수도 있어요.

*[그림] 그림 7. ga init --style flat-vector 기반으로 직접 제작한 메타 게임 '하네스 출하 작전'의 데스크톱(1280×800) 오프닝 화면이에요 (직접 제작).*

*[그림] 그림 8. notext 통과를 위해 모든 텍스트를 가려도 구분되게 설계한 중반·출하 성공(Win)·예산 초과(Loss) 3단계 캡처예요 (직접 실행).*

*[그림] 그림 9. 세로 전용 440×820 2행 터치 그리드로 반응형 대응한 모바일(390×844) 한국어(기본)·영어 전환 실측 화면이에요 (직접 실행).*

최종 정적 게임 번들(`site/games/game-anything/`) 크기는 폰트·스프라이트·규칙·한/영 번역 포함 총 **192 KB**예요. 외부 백엔드나 API 키가 전혀 없어 Cloudflare Pages 정적 호스팅에서 즉시 부팅되고, 1280px 데스크톱(마우스·키보드 `1`~`5`/`Space`/`R`/`A`)과 390px 모바일 터치 모두 쾌적하게 돌아가요.

## 4. `ga verify` 6대 검증(24스위트) 정밀 실측: 런치 게임 vs 메타 게임

Game-Anything의 진짜 백미는 `ga verify`예요. 6개 플레이어 관점 아래 총 24개 자동·반자동 스위트가 연결돼 있어요. 공식 대표 런치 게임 `games/sorter`와 우리가 만든 `harness-dispatch`에 똑같이 `ga verify --trusted-package --details`를 돌려 보니, 공식 문서만 봐서는 절대 알 수 없는 실전 특성 4가지가 드러났어요.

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

*[그림] 그림 10. 공식 런치 게임 games/sorter와 직접 제작한 harness-dispatch의 ga verify 6대 검증 축 실측 대조 결과예요 (실측 제작).*

### 실측하며 찾아낸 `ga verify` 내부 메커니즘과 함정 4가지

> **주의: 1) 왜 공식 `games/sorter`도 `feel` U18(>350ms)에서 떨어졌을까?**
>
> `harness/cli/lib/ux.mjs`의 `armLatency()`를 열어 보니, 클릭 전 3프레임 동안 안정(stable) 상태를 유지하는 신호(버튼·`[data-ga-feedback]` 요소·캔버스 해시)를 기준선으로 삼고 클릭 직후 변화까지의 지연(p95 ≤ 100 ms)을 재고 있었어요. 상시 아이들 애니메이션이 도는 캔버스는 3프레임 연속 해시가 달라 기준선에서 탈락하므로, DOM 피드백 요소에 `data-ga-feedback`을 달지 않으면 타임아웃(>350 ms)이 발생해요. 메타 게임에 `data-ga-feedback`을 붙이자 p95가 **>350 ms → 17.7 ms**로 단번에 통과했어요.

- **2) `ux`·`readability`·`world`의 엄격한 모바일·가독성 기준:** `ux` U7은 390×844 세로뿐 아니라 **844×390 가로 폰**에서도 버튼 크기 44×44px 이상·간격 8px 이상을 강제해요(`games/sorter`도 390px 카드 간격 4.0px로 FAIL). `readability`는 1080p에서 모든 DOM 텍스트 18px 이상을, `world`는 화면 텍스트 중앙값 80단어 이하를 요구해요.
- **3) `groundTruth` 오개념 정책 자동 대조:** `rules.js`의 `tags(S, a)`가 `K1:follow`/`K1:violate`를 내보내면 하네스가 자동으로 '오개념 에이전트(`mis:K1`~`K4`)'를 합성해 돌립니다. 메타 게임은 K1(0%)·K2(0%)·K3(6%)·K4(0%) 대 정상(100%)으로 4개 규칙 모두 승패 결정력을 증명했어요.
- **4) 통과하지 못했거나 미실행(NOT\_RUN)으로 남은 항목(가감 없는 기록):** 메타 게임에서 `copy`는 첫 화면 전용 `[data-ga-copy="title"]` 요소 미배치로, `difficulty`는 `design/levels.json`의 `turnPressure` 세부 포맷 불일치로, `art`는 live A1/A9 참조 보드 미제공으로 실패했고, `ux`는 캔버스 게이지에 DOM `[data-ga-meter]` 미태깅으로 U7 통과 후 `NOT_RUN` 처리됐어요. `firstlook`·`blind`는 외부 사람·모델 심사 전 항상 `NOT_RUN`이며, `anim` 스위트는 `games/sorter`에서 180초를 넘겨 강제 종료해야 했어요.

## 5. 헤드리스 Agent API · Python Q-Learning 실측 & `ga mod` 분석

Game-Anything을 단순 "HTML 게임 생성기"가 아니라 **RL 연구·에이전트 평가 인프라**로 만드는 층이 바로 `harness/agent-api/`예요. `ga env games/sorter`를 표준 입출력(JSON Lines)으로 실행하면 `reset`·`step`·`close` 3개 명령으로 100% 결정론적 환경을 구동할 수 있고, 불법 행동은 즉시 `{"error":{"message":"Illegal action for player"}}`로 차단돼요.

실제로 3개 환경에서 헤드리스 아레나(`ga arena`)와 Python Tabular Q-Learning 학습(`harness/agent-api/baselines/train.py`)을 직접 돌렸어요. macOS 기본 Python 3.9.6은 요구 버전(`>=3.10`) 미달이라 Python 3.12로 실행했고, 결과는 놀라울 만큼 빠르고 정확했어요.

| 환경 (게임) | 실행 조건 | 소요 시간 | 핵심 정책 승률 (Held-out 64시드) | 비고 |
| --- | --- | --- | --- | --- |
| `games/sorter` (Big-O Warehouse) | `ga arena --split heldout --n 64` (3정책 × 64 = 192에피소드) | **0.729초** | `informed` **96.9%** (62/64) `random` 1.6% (1/64) `ablated` 0.0% (0/64) | 오개념 정책은 64판 전패 |
| `examples/market` (Python RL 학습) | `train.py --n 768` (20,473결정) → `ga arena --n 64` | 학습 **2.763초** 평가 **0.733초** | `q-learning.py` **64.1%** (41/64) `random-policy.py` 3.1% (2/64) `greedy.py` 0.0% (0/64) | README 공식 수치(41/64·2/64·0/64)와 100% 동일 재현 |
| `harness-dispatch` (메타 제작 게임) | `ga arena --split heldout --n 64` (3정책 × 64 = 192에피소드) | **0.28초** | `informed` **100.0%** (64/64) `random` 4.7% (3/64) `ablated` 0.0% (0/64) | 브라우저·헤드리스 24스텝 완전 일치 |

*[그림] 그림 11. 3개 환경의 ga arena 64시드 실측 승률과 Python 3.12 Tabular Q-Learning 2.76초 학습·재현 로그예요 (직접 실행).*

### 2026-12-07 신기능 `ga mod`: 보유 중인 PC 게임을 학습 무대로

발표 다음 날인 2026-12-07에 합류한 `ga mod`는 브라우저 게임을 새로 만드는 대신, 사용자가 이미 소유한 PC 게임(Minecraft, Civilization VI 등)에 학습 챌린지 모드나 월드를 만들어 주는 파이프라인이에요. `ga mod match` → `init` / `remix` → `plan` → `build`(결정론적 ZIP 생성) → `verify` 순서로 동작해요.

특히 흥미로운 점은 **문서와 코드 사이의 미세한 차이**와 **강력한 검증 게이트**였어요. README News에는 "6개 게임 지원"이라 적혀 있지만 `ga mod --help`는 "7개 지원"이라 출력해요. 직접 `harness/kits/mods/hosts.json`과 `roadmap.json`을 열어 보니 7개 호스트(Minecraft Java 1.21.1 + NeoForge + Create 6.0, Civilization VI Gathering Storm, Cities: Skylines 1세대, GTA V FiveM, Stardew Valley 1.6 SMAPI + Content Patcher, Terraria tModLoader, Skyrim SE)가 정의돼 있고, 이 중 **Skyrim SE(`village-testimony`)만 `stage: "planned"`** 상태였어요. 또한 `ga mod verify`는 빌드된 ZIP 바이트 그대로 실제 PC 게임에서 플레이한 기록이 첨부되기 전까지 `not_run`(exit 1)을 반환해 미검증 모드의 GameHub 다운로드를 원천 차단해요.

*[그림] 그림 12. hosts.json·roadmap.json 분해 결과와 도시 교통 주제로 ga mod match를 실행한 실측 출력이에요 (실측 제작).*

## 6. 메이저 대안 5대 진영(6종) 정면 비교 및 선택 기준

AI로 게임을 만들거나 에이전트 훈련 환경을 구축하는 방법은 크게 5대 진영으로 갈려요. 2026-12-07 기준 GitHub API 실측과 공식 요금제·문서를 교차 검증해 Game-Anything과 나란히 놓고 비교했어요.

*[그림] 그림 13. 2026-12-07 실측 기반 Game-Anything vs Rosebud AI·Phaser/Three.js+에이전트·월드 모델·Gymnasium/PettingZoo·Godot/Unity AI 정면 비교표예요 (실측 제작).*

- **vs Rosebud AI (브라우저 노코드 AI 게임 빌더):** Rosebud AI는 웹 채팅("Rosie")으로 2D/3D 게임과 스프라이트·스카이박스를 몇 분 만에 생성해 즉시 웹 호스팅해 줘요. 무료(주 10,000크레딧, 공개·비상업)부터 Indie($15/월), 상업 권리 10x Dev($30/월), **코드 다운로드 가능한 Pro($50/월)**까지 크레딧 과금 구조예요. 코딩 환경이 없는 비개발자의 빠른 프로토타이핑엔 Rosebud가 압도적으로 편하지만, 코드 소유·자동 규칙 검증(`groundTruth`)·헤드리스 RL 훈련은 제공하지 않아요.
- **vs Phaser (★40,980) / Three.js (★120,578) + 일반 코딩 에이전트(Claude Code·Codex):** 범용 프론트엔드 게임 엔진과 코딩 에이전트 조합은 그래픽·물리 자유도와 생태계 면에서 여전히 최강이에요. 실제로 Game-Anything도 내부적으로 Phaser·Three.js 엔진 템플릿을 품고 있어요. 다만 일반 에이전트에게 맡기면 DOM과 시뮬레이션이 엉켜 편법 검증·시드 결정론·모바일 터치 간격 QA를 매번 수작업으로 짜야 해요. Game-Anything은 그 **스튜디오 QA·도메인 검증·RL 분리 계층**을 재사용 가능한 하네스로 표준화한 셈이에요.
- **vs 월드 모델 계열 (World Labs Marble · DeepMind Genie 4 · Decart Oasis):** Marble(3D Gaussian Splat/메시 공간 생성)·Genie 4(Gemini 연동 실시간 물리·오디오 시뮬레이션)·Oasis(트랜스포머 프레임 예측)는 기존 게임 엔진 없이 픽셀·3D 세계를 생성하는 차세대 연구예요. 시각적 몰입과 물리 AI 연구에선 혁신적이지만, GPU 추론 비용이 크고 비결정적 환각이 생겨 "정렬 비교 횟수 6회"나 "약물 반감기 용량" 같은 정확한 도메인 규칙을 가르치거나 정적 HTML로 배포할 수 없어요.
- **vs Farama Gymnasium (★12,886) / PettingZoo (★3,564):** 강화학습 환경 API의 업계 표준이에요. Game-Anything은 이를 대체하는 게 아니라 `ga-env` 파이썬 패키지로 Gymnasium·PettingZoo·Verifiers를 그대로 어댑팅해요. 순수 RL 벤치마크만 필요하면 Gymnasium 직행이 가볍고, 사람이 브라우저에서 직접 플레이하며 학습하는 게임과 RL 환경을 한 코드베이스로 묶고 싶을 때 Game-Anything이 빛나요.
- **vs Godot (★121,665) / Unity AI 워크플로 (Godot MCP · Unity Muse/Sentis):** 본격적인 Steam·모바일 상용 타이틀, 복잡한 3D 셰이더·물리·네이티브 성능이 목표라면 Godot/Unity가 정답이에요. Game-Anything은 `starter-godot`·`starter-unity` 웹 익스포트 스타터와 `ga doctor` 엔진 감지로 브리지를 열어 두었지만(실측 PC의 Godot 4.7.2는 자동 감지됨), 주력 무대는 여전히 경량 정적 브라우저 게임과 교육 시뮬레이션이에요.

## 7. 실전 주의점 · 보안 경계(`ga trust`) · 한계 및 미실측 제약

도입 전에 반드시 짚어야 할 보안 경계와 현실적 제약 4가지를 실측 근거와 함께 정리했어요.

*[그림] 그림 14. 도입 의사결정 트리와 ga trust 권한 경계·디스크·검증 병목·미실측 항목 요약이에요 (실측 제작).*

1. **외부 정책 파일 실행 권한 (보안 높음):** `ga arena`와 `ga verify`의 `coverage`·`mastery` 스위트는 게임 폴더 안의 정책 파일(`agents/*.mjs`, `*.py`)을 **호스트 OS 권한의 서브프로세스**로 실행해요. 다행히 Game-Anything은 이를 기본 차단해 `NOT_RUN`으로 두고, `ga trust <dir> --list`로 파일과 전이 import를 검토한 뒤 `~/.config/game-anything/trusted-policies.json`에 SHA-256 해시를 기록해야 실행하게 설계했어요. 출처가 불분명한 커뮤니티 게임에 `--trusted-package`를 습관적으로 붙이면 위험해요.
2. **디스크·네트워크·의존성 비용 (중간):** 16종 게임과 스토어 GIF가 함께 담긴 저장소 클론이 641 MB, Playwright Chromium 설치가 293 MB로 합계 **약 934 MB**를 써요. `npm install` 시 `esbuild@0.28.2`의 `postinstall` 스크립트가 실행되고, Python RL 어댑터는 Python ≥ 3.10이 필수예요.
3. **초기 생태계 마찰 (중간):** 13종 스타일 팩이 전부 `preview` 상태이며, 공식 런치 게임(`games/sorter`)조차 최신 `ga verify`에서 `feel`·`ux`·`world`·`coverage`·`art` 일부가 깨지고 `anim`이 180초 이상 멈췄어요. `firstlook`·`blind`는 외부 사람 또는 모델 호스트(`--firstlook-provider`) 심사 없이는 통과 처리되지 않아요.
4. **이번 실측에서 확인하지 못한 범위 (미실측):** ① `starter-godot`·`starter-unity` 실제 웹 익스포트 빌드, ② `ga mod`로 생성한 ZIP을 Minecraft·Cities: Skylines 실제 게임 클라이언트에 넣고 돌리는 `ga mod verify`, ③ `--policies llm+provider` 유료 LLM 실시간 대전, ④ 온라인 플랫폼 `agx.cool` 라이브 아레나와 PR 심사 절차, ⑤ Windows WSL 환경 설치는 이번 범위에서 직접 실행하지 않았어요.

## 부록: 실측 환경 · 커밋 정보 · 오픈소스 라이선스 고지

**측정 환경:** macOS (Apple M4 Pro) · Node.js `v24.16.0` · Python `3.12.13` (시스템 기본 3.9.6은 RL 어댑터 비호환) · Playwright `1.65.1` (Chromium 159.0.8154.6, build v1255).

**대상 저장소:** [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) · version `0.1.1` · commit `1b7dd04342098c56cf0a4713cef7195f0ce27b98` (`2026-12-07 18:21:38 +0800`) · MIT License · GitHub ★1,632 / Forks 167 (2026-12-07 API 실측).

**라이선스 및 자산 출처:** 이 글에 수록된 공식 GameHub·`Big-O Warehouse`·`Street Band`·`Who's Next` 실행 캡처와 CLI 출력은 `HKUDS/Game-Anything`의 MIT 라이선스 및 동봉된 `THIRD_PARTY_NOTICES.md`를 따릅니다. 메타 게임 `하네스 출하 작전`(`site/games/game-anything/`)에 포함된 `Atkinson Hyperlegible Next` 폰트(OFL-1.1, Braille Institute)와 Kenney CC0 자산(Cartography Pack / Impact Sounds)은 각 원저작자 라이선스를 따르며 Fieldbook 본문·다이어그램은 CC BY 4.0으로 공개해요.
