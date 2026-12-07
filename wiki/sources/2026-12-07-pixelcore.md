---
name: 2026-12-07-pixelcore
description: "원문 글: pixelcore, 빛을 계산하는 픽셀 아트 스킬. 에이전트에게 WebGL2 엔진과 검사 스크립트를 주고, 정해진 시간 안에 픽셀 아트 게임과 루프 애니메이션을 만들게 하는 Agent Skill이에요."
metadata:
  type: "article"
  title: "pixelcore, 빛을 계산하는 픽셀 아트 스킬"
  date: "2026-12-07"
  repo: "xikhar/pixelcore"
  tags: ["AI×FE", "에이전트 스킬", "픽셀아트", "게임", "애니메이션"]
  reading_minutes: 20
  byline: "github.com/xikhar/pixelcore 읽는 데 20분 0.2.0 (commit d6ed15e)"
  human_page: "../../site/2026-12-07-pixelcore.html"
---

# pixelcore, 빛을 계산하는 픽셀 아트 스킬

에이전트에게 WebGL2 엔진과 검사 스크립트를 주고, 정해진 시간 안에 픽셀 아트 게임과 루프 애니메이션을 만들게 하는 Agent Skill이에요.

## 요약

pixelcore는 에이전트가 픽셀 아트를 그리는 대신 도형·형태·재질을 코드로 짓고 빛을 계산하게 하는 16 MB짜리 Agent Skill이에요. 제가 직접 따라가서 강변 마을 플랫포머와 풍차 6초 루프를 만들어 봤는데, 게임은 끝까지 가고 루프는 이음매가 바이트까지 맞았어요.

**판정: 목적이 맞으면 써 볼 만해요** 빛과 깊이가 맞는 픽셀 아트 장면이나 루프를 재현 가능하게 만들 때 좋아요. 스프라이트 에셋을 뽑아 다른 엔진에 쓰려는 용도와는 맞지 않고, 엔진이 커서 검사 항목을 다 닫으려면 공부가 필요해요.

### 에이전트가 따라가는 순서

1. **예산 시계**: `round.mjs --start --budget 60`으로 계획·첫 판·캡처 시각을 정해요
2. **계획 표**: DECISIONS.md와 brief.json을 `refkit plan`이 평면·램프·광원 계획으로 바꿔요
3. **첫 판**: main.js에 장면을 코드로 쓰면 엔진이 빛을 계산하고 팔레트로 스냅해요
4. **검토 라운드**: `round.mjs`가 수치와 NEXT를 내고, 메모 없는 라운드는 거절해요
5. **캡처와 넘김**: `record.mjs`로 한 번 찍고 `--handover`로만 끝내요

### 스프라이트 대신 코드로 짓고 빛을 계산해요

에이전트에게 픽셀 아트 게임을 시키면 보통 캔버스에 사각형을 칠하고 그라디언트로 빛을 얹어요. 돌아가긴 해도 빛이 어디서 오는지가 그림에 없어서 납작하죠. pixelcore는 이걸 엔진으로 풀어요.

에이전트는 장면을 평면, 도형, 형태, 재질, 빛 연산, 움직임으로 나눠 코드로 써요. 엔진은 albedo·normal·depth 버퍼로 빛을 계산한 뒤 256색 이하 팔레트로 스냅하고요. 스킬 폴더 16 MB 중 10 MB가 갤러리이고, 엔진 모듈 146개와 Node 스크립트 30개가 실제 일을 해요.

*[그림] 스킬 저장소에 든 엔진 제작 루프 두 편의 정지 화면이에요. 출처: pixelcore README.*

*[그림] 클론한 0.2.0의 폴더 구성과 SKILL.md가 시키는 작업 순서예요 (실측 제작).*

README 갤러리 중 `generated/` 열두 장은 이미지 모델로 만든 그림이라 엔진 출력이 아니에요. 기대치는 `made-with-engine/` 쪽으로 잡는 게 맞아요.

### 시간 예산과 계획 표로 시작해요

코드보다 먼저 시계를 켜요. 게임 60분이면 계획은 9분까지, 첫 판은 21~27분, 캡처는 48분부터예요. 참고서 16개는 합쳐 879 KB라 다 읽을 수 없어서, 결과물 종류별로 읽을 절만 골라 줘요. 게임은 65.8 KB였어요.

그다음 프레임 사양을 적고 도형 36개를 표로 채우면 `refkit plan`이 램프 21개·105색 계획을 만들어요. 이 표만 넣어도 첫 페이지가 하늘 띠와 창문 광원을 켠 장면을 그려 줘서 큰 틀이 덜 흔들리더라고요.

*[그림] refkit plan --sheet가 그린 3화면 너비 레벨 계획과 첫 블록아웃이에요 (직접 실행).*

*[그림] 완성한 첫 화면의 디버그 뷰예요. 재질 색은 평평하고 입체감은 normal과 light가 만들어요 (직접 실행).*

### 검토 라운드가 에이전트를 감독해요

시간 대부분은 `round.mjs`에 써요. 화면과 확대 크롭 시트를 만들고, 평평한 영역·평면별 빛의 폭·움직이는 타일 비율 같은 수치를 잰 뒤 NEXT로 다음 할 일을 알려 줘요.

이 도구는 꽤 엄해요. 메모 없이 35초 만에 다시 돌리자 거절했고, 1분 안에 연달아 돌려도 막았어요. 주인공 다리 색을 세 번 바꾸고 다 했다고 선언하자 수치가 안 움직였다며 그것도 거절하더라고요. 에이전트의 '이 정도면 됐다'를 스크립트가 막는 셈이죠.

효과가 가장 컸던 건 라운드 13이에요. 창문 빛 둘레에 밝고 어두운 띠가 번갈아 생겼는데, light.md 14절대로 판자 램프를 창문 광원 세기로 섞은 색 36개를 팔레트에 넣자 경고가 사라졌어요. 빛을 계산해도 그 빛이 만드는 색이 팔레트에 없으면 엉뚱한 가까운 색으로 스냅되는 거죠. 다만 바깥쪽 띠와 한 칸씩 어두워지는 계단은 눈에 보이게 남았어요.

*[그림] 게임 8번째 라운드 출력이에요. 경고와 NEXT 블록이 다음 지렛대와 읽을 절을 알려 줘요 (직접 실행).*

*[그림] 라운드를 21초 만에 다시 부르자 나온 거절 메시지예요 (직접 실행).*

*[그림] 라운드를 거치며 바뀐 첫 화면이에요 (직접 실행).*

*[그림] 첫 집 창문 둘레를 키운 거예요. 왼쪽이 라운드 12, 오른쪽이 램프를 섞은 최종이에요 (직접 실행).*

### 게임은 끝까지 가고, 루프는 이음매가 맞았어요

브라우저 없이 Node에서 틱을 돌리는 `node-run`으로 확인하니, 자동 조종 데모가 틈마다 점프해서 최종판 기준 600틱, 게임 시간 10.00초에 끝 랜턴에 닿았어요. 랜턴은 주인공이 70 px 안에 오면 켜지는 광원이라 주변 판자까지 같이 밝아져요.

풍차 루프에서는 첫 페이지의 회전이 탑까지 같이 돌리는 함정을 밟았어요. 날개를 따로 스프라이트로 만들어 허브에서 돌리니 해결됐고, t=6초 프레임이 t=0초와 바이트까지 같았어요.

끝은 `round.mjs --handover`로만 낼 수 있고, 넘김 줄에 쓴 시간과 열린 항목이 그대로 적혀요. 게임은 48분에 9개, 루프는 32분에 7개 항목이 열린 채로 넘어갔어요. 녹화 검사는 표본을 늘려 주인공을 다시 보는데, 서 있는 주인공의 머리가 16번 모두 강물에 묻혔다고 나왔어요.

*[그림] 자동 조종 녹화에서 뽑은 프레임이에요. 마지막 장에서 끝 랜턴이 켜져요 (직접 실행).*

*[그림] 왼쪽은 탑까지 기울어진 버그 프레임, 오른쪽은 날개만 도는 수정 프레임이에요 (직접 실행).*

*[그림] record.mjs --twice로 뜬 최종 6초 루프예요. 180프레임을 두 번 떠서 모두 같았어요 (직접 실행).*

- 10.00 초: 최종판 자동 조종 완주 게임 시간 (1회)
- 82 ms: 600틱 계산 시간 (1회)
- 38 → 47 %: 숲 윗선 풀 키트로 늘어난 움직이는 타일 비율

### 캐릭터 시트와 그림에서 계획 뽑기

`--kind character` 프로젝트는 첫 페이지만으로 정면, 4분의 3, 측면, 뒷면과 걷기 단계를 한 시트에 그려 줘요. 캐릭터도 스프라이트가 아니라 머리·몸·팔다리 도형과 램프로 짓고 빛을 받게 해요.

참고 그림이 있으면 `refkit plan <그림>`이 평면, 도형, 광원, 램프를 추정해 같은 형식의 계획을 만들어요. 스킬 갤러리의 엔진 렌더 한 장을 넣으니 평면 5개, 도형 28개, 광원 6개, 22색 계획이 나왔어요. 도형은 사물이 아니라 비슷한 색의 영역이니 합치거나 나누라는 한계도 같이 적어 줘요.

*[그림] 캐릭터 프로젝트 첫 페이지 그대로 찍은 시트예요 (직접 실행).*

*[그림] refkit plan에 갤러리 렌더를 넣은 결과예요. 원본, 계획 윤곽과 광원, 블록아웃 순이에요 (직접 실행).*

### 스킬 없이 같은 요청으로 만들면

같은 두 요청을 스킬 없이 캔버스 2D 한 파일로도 만들었어요. 게임 139줄, 루프 83줄이에요. 제가 스킬을 읽은 뒤에 쓴 거라 깨끗한 대조군은 아니지만 차이는 분명했어요.

첫눈에는 스킬 없는 판이 더 깔끔하게 읽혀요. 다만 창문 빛이 집 앞에 얹은 반투명 원이라 면을 따라 번지지 않고, 강물에 비친 모습도 없어요. pixelcore 판은 빛과 반사가 맞는 대신 창문 빛 계단이 무겁고 주인공이 강물에 묻혀요. 같은 `look.mjs`로 재 보니 기준 밖 항목은 10개 중 5개에서 3개로, 색 수는 709·1,035색에서 105·71색으로 줄었어요.

*[그림] 같은 요청의 게임 첫 화면이에요. 위가 pixelcore, 아래가 스킬 없는 판이에요 (직접 실행).*

*[그림] 같은 요청의 풍차 루프 t=0.4초 프레임이에요 (직접 실행).*

*[그림] 두 판을 같은 look.mjs로 잰 값이에요 (실측 제작).*

### 비슷한 도구와는 결과물이 달라요

Aseprite MCP 서버들은 에이전트가 픽셀 아트 편집기를 조작해 스프라이트 에셋을 만들게 하고, PixelLab MCP는 이미지 모델로 캐릭터와 애니메이션을 뽑아요. 둘 다 결과가 다른 엔진에 넣을 에셋이에요. game-creator 같은 게임 스킬은 Phaser·Three.js 엔진 쓰는 법에 집중하고요.

pixelcore는 엔진도 자기 것이고 그림이 코드에서 나와요. 그래서 빛이 맞는 장면을 재현하기엔 좋지만, 결과물을 다른 엔진으로 옮기기는 어려워요.

*[그림] 에이전트로 픽셀 아트를 만드는 방식 비교예요. pixelcore와 기준선만 직접 실행했어요 (실측 제작).*

### 써 보니

**된 것**

- selftest 15개 항목 통과, 수동 복사 설치
- 게임 자동 조종 완주 10.00초, HTML 한 파일(2.57 MB) 빌드
- 루프 이음매 바이트 일치, MP4와 GIF 출력
- 캐릭터 시트, 그림에서 계획 뽑기
- 라운드가 메모 없는 반복과 근거 없는 완료를 거절

**안 된 것 · 아쉬운 것**

- 주인공 다리·강물 한 면·앞 평면 한 톤 경고는 끝까지 열림
- 첫 페이지 회전이 탑까지 돌려 엔진 키트를 직접 찾아야 했음
- 스킬 16 MB, 프로젝트마다 엔진 3.6 MB 복사

### 누구에게 맞을까요

**이럴 때 좋아요**

- 빛과 깊이가 맞는 픽셀 아트 장면·루프를 코드로 재현하고 싶을 때
- 에이전트 감독형 스킬 설계를 참고하고 싶을 때

**이럴 땐 글쎄요**

- 스프라이트 에셋을 뽑아 Phaser·Unity에 넣을 때
- 컨텍스트가 작은 모델로 짧게 끝낼 작업일 때

### 어디에 써먹을 수 있을까

- **게임 프로토타입을 한 파일로 공유할 때** [해 봤어요]: 강변 마을 플랫포머를 60분 예산으로 만들고 `build-single`로 HTML 한 파일을 뽑았어요. 서버 없이 열리지만 pixelcore 엔진 위에서만 돌아요.
- **랜딩·404 화면에 짧은 루프를 넣을 때** [해 봤어요]: 풍차 6초 루프를 MP4와 GIF로 뽑았고 이음매가 바이트까지 맞아 반복해도 튀지 않아요. 40분 예산이라 검사 항목 몇 개는 열린 채였어요.
- **캐릭터 콘셉트를 시트로 맞출 때** [일부만 해 봤어요]: 캐릭터 첫 페이지만으로 회전 뷰와 걷기 시트가 나왔어요. 색과 비율을 바꿔 가며 다듬는 라운드까지는 해 보지 않았어요.
- **내 게임 스크린샷 스타일로 장면을 늘릴 때** [일부만 해 봤어요]: `refkit plan`이 그림에서 평면·광원·팔레트 계획을 뽑아 줘요. 같은 스타일의 새 방을 끝까지 만드는 단계는 확인하지 않았어요.
- **검수형 에이전트 스킬을 설계할 때** [아이디어]: 시간 예산 시계, 라운드마다 차이 세 줄 강제, 수치가 안 움직이면 완료 거절을 리뷰나 화면 비교 스킬에 옮겨 볼 만해요.

### 설치 전에 알아 둘 것

- [낮음] 설치가 갤러리 10 MB 포함 16 MB를 복사하고, `new-project`마다 엔진 3.6 MB가 프로젝트에 들어가요.
- [낮음] 스크립트가 헤드리스 Chrome 프로필과 녹화 임시 폴더를 `os.tmpdir()`에 써요. 서버는 127.0.0.1에만 열려요.

### 바로 시작하려면

머신 점검부터 돌리고, 에이전트에게 크기·분위기·시간 예산을 말로 주면 돼요.

```
git clone --depth 1 https://github.com/xikhar/pixelcore
node pixelcore/skills/pixelcore/scripts/selftest.mjs
npx skills add xikhar/pixelcore
```

## 세 줄 요약

- pixelcore는 SKILL.md 한 장에 WebGL2 엔진(모듈 146개), 참고서 16개, Node 스크립트 30개를 묶은 16 MB짜리 스킬이에요. 스프라이트 시트는 그리지 않아요. 도형·형태·재질을 코드로 짓고 빛을 계산한 다음 팔레트로 스냅하죠.
- 제가 직접 스킬을 따라 강변 수상 마을 플랫포머(60분 예산)와 풍차 6초 루프(40분 예산)를 만들어 봤어요. 게임은 자동 조종으로 시작부터 끝 랜턴까지 10초에 닿았고, 루프는 t=6초와 t=0초 프레임이 바이트까지 같았어요. 검사 항목 몇 개는 끝까지 못 닫았고요.
- "그럴듯한 픽셀 그림 한 장"보다 "빛과 깊이가 맞는 장면을 코드로 재현 가능하게"가 필요한 사람에게 맞아요. 스프라이트 에셋을 뽑아 다른 엔진에 넣으려는 용도라면 Aseprite MCP나 이미지 모델 쪽이 더 가까워요.

에이전트에게 "픽셀 아트 게임 하나 만들어 줘"라고 하면 대개 비슷한 결과가 나와요. 캔버스 2D에 `fillRect`로 하늘을 띠처럼 칠하고 집은 갈색 사각형, 창문은 노란 사각형으로 둔 뒤 방사형 그라디언트로 빛을 덮죠. 돌아가긴 하는데 어딘가 납작해요. 빛이 어디서 오는지, 무엇이 앞에 있고 뒤에 있는지가 그림 안에 없거든요.

pixelcore는 이 문제를 정면으로 다루는 스킬이에요. 공개된 지 사흘 만에 스타가 980개를 넘었고, README 첫 줄부터 "스프라이트 시트 없음, 빛은 칠하지 않고 계산함"이라고 못 박아 뒀어요. FE 개발자로서 저는 두 가지가 궁금했어요. 에이전트가 이 큰 스킬을 실제로 따라갈 수 있을까, 따라가면 스킬 없이 만든 것과 눈에 띄게 달라질까. 그래서 제가 에이전트로서 스킬을 설치하고 게임 하나, 애니메이션 하나를 끝까지 만들어 봤어요.

## pixelcore는 어떤 스킬인가요

보통 스킬은 SKILL.md에 지침을 적는 데서 끝나요. pixelcore는 지침보다 도구가 훨씬 크고요. 에이전트는 `new-project`로 엔진을 프로젝트에 복사한 뒤 `main.js`에 장면을 코드로 써요. 장면의 모든 것은 여섯 가족으로 나뉘는데, 어느 깊이에 있는지(PLANE), 윤곽(SHAPE), 입체(FORM), 표면(MATERIAL), 빛을 다루는 연산(LIGHT OPERATOR), 움직임(MOTION OPERATOR)이에요. 엔진은 이걸로 albedo·normal·depth·occluder 버퍼를 만들어 빛을 계산하고, 마지막에 팔레트 256색 안으로 스냅해요.

*[그림] 그림 1. 스킬 저장소에 들어 있는 엔진 제작 루프 두 편의 정지 화면이에요. 출처: pixelcore README (assets/gallery/made-with-engine, MIT).*

공식 갤러리를 볼 때 알아 둘 게 하나 있어요. `assets/gallery`는 세 폴더로 나뉘는데, `generated/`의 그림 열두 장은 이미지 모델(`google/nano-banana-2.1/edit`)로 만든 거예요. README도 "빛을 계산하지 않은 그림이고 엔진 출력이 아니다"라고 밝혀 뒀고요. 엔진이 실제로 그린 건 `source/`(어느 게임의 실제 프레임)와 `made-with-engine/`(루프 두 편)뿐이라, README 갤러리는 이 구분을 알고 보는 게 좋아요.

### 스킬 폴더를 열어 보면

16 MB 중 10 MB가 갤러리이고, 실제로 일하는 건 엔진(3.4 MB)과 스크립트(1.3 MB)예요. 참고서 16개는 합쳐 879 KB, 10,458줄이라 한 번에 다 읽으면 컨텍스트가 버티지 못해요. 그래서 `ref.mjs --route game`이 결과물 종류별로 읽을 절만 골라 주죠. 게임은 6단계 65.8 KB, 루프는 5단계 61.0 KB, 캐릭터는 39.1 KB였어요. 참고서 전체의 7% 정도만 읽고 시작하는 셈이에요.

*[그림] 그림 2. 클론한 0.2.0(commit d6ed15e)의 스킬 폴더를 du -sh와 wc -l로 잰 구성과, SKILL.md가 시키는 작업 순서예요 (실측 제작).*

SKILL.md가 세운 법칙은 10개예요. 핵심만 옮기면 이래요. 아트 픽셀 1개는 내부 픽셀 1개이고 스프라이트 시트는 쓰지 않아요. 빛은 계산할 뿐 칠하지 않고요. 모든 표면은 도형·형태·재질을 갖고, 깊이는 평면과 그 평면이 화면에서 차지하는 비율로 나타내요. 색은 램프와 팔레트로 256색 이하, 외톨이 픽셀은 화면의 1% 미만으로 둬요. 발광체는 몇 개만 두고, 움직임은 1/60초 틱에 맞춰 정수 픽셀로 끊어요. 그리고 어떤 크기에서든 같은 시드면 같은 그림이 나와야 하죠.

### 설치하면 무엇이 생기나요

설치 방법은 README에 세 줄로 나와 있어요. 저는 이 명령들을 실행하지 않았어요. 제 환경의 에이전트 설정을 바꾸지 않으려고 스킬 폴더를 작업 폴더 안에 손으로 복사해서 썼거든요. README가 말하는 수동 설치와 같은 방식이에요.

```
npx skills add xikhar/pixelcore            # 현재 프로젝트에
npx skills add xikhar/pixelcore -g         # 사용자 전체에
npx skills add xikhar/pixelcore -a claude-code
# 수동: skills/pixelcore/ 폴더를 ~/.claude/skills/pixelcore/ 또는 .agents/skills/pixelcore/로 복사
```

설치 스크립트를 훑어봤는데 걸리는 건 없었어요. `package.json`도 npm 의존성도 없고, 원격 스크립트를 받는 곳도 없어요. 엔진이 네트워크로 읽는 건 프로젝트 안 오디오 목록 파일 하나뿐이에요. 다만 쓰기 시작하면 파일이 꽤 생겨요. 갤러리 10 MB를 포함한 스킬 폴더 16 MB가 통째로 복사되고, `new-project`를 할 때마다 엔진 3.6 MB가 프로젝트에 들어가요. 제 작업은 게임·루프·캐릭터 세 프로젝트였으니 엔진 사본도 세 벌 생겼죠. 스크립트는 헤드리스 Chrome 프로필, 녹화 임시 폴더, selftest 스크린샷, 시간 예산 시계 위치를 모두 `os.tmpdir()`에 써요. 저는 `TMPDIR`을 작업 폴더 안으로 돌려 둔 덕에 홈과 시스템 임시 폴더에 아무것도 남지 않았어요.

> **주의: 로컬 서버와 브라우저**
>
> `serve.mjs`는 127.0.0.1에만 열리고, 포트는 프로젝트 경로 해시로 8100~8899 사이에서 정해요(제 게임은 8178, 루프는 8446). 첫 안내문이 `open http://localhost:8178/`을 권하지만, 스크립트가 모두 헤드리스 Chrome(`--headless=new`, 임시 프로필, `--use-mock-keychain`)으로 돌기 때문에 창을 띄우지 않아도 작업이 끝까지 돼요. Chrome은 Playwright 캐시의 Chromium을 `CHROME` 환경변수로 지정해 썼어요.

## 직접 써 봤어요

환경은 macOS, Apple M5 Pro 48GB, Node 22.23.3, ffmpeg 9.0.1이에요. 이 글을 쓰는 에이전트(Claude Opus 5.5)가 직접 SKILL.md를 읽고 그대로 따라갔고, 다른 에이전트 CLI는 띄우지 않았어요. 요청은 README 예시를 본떠 두 개를 정했어요. 게임은 "480×270 강변 수상 마을, 해 질 녘, 첫 선착장에서 끝 랜턴까지 걷고 뛰는 캐릭터 하나, 공유할 HTML 한 파일, 60분"이고, 루프는 "320×180 언덕 위 나무 풍차, 바람 부는 오후, 날개가 돌고 풀이 흔들리고 구름이 흐르는 6초 무한 루프, MP4와 GIF, 40분"이에요. 같은 요청을 스킬 없이 캔버스 2D로도 만들어 나란히 비교했어요.

### 1단계: 복사하고 selftest

스킬 폴더를 `work/pixelcore/skillcopy/pixelcore/`에 복사하고, 가짜 HOME과 작업 폴더 안 `TMPDIR`로 감싼 다음 `selftest.mjs`를 돌렸어요. 15개 항목이 모두 통과했어요. WebGL2가 하드웨어(ANGLE Metal)로 잡히고, 같은 시간 t를 주면 같은 바이트가 나오는지까지 확인하더라고요.

*[그림] 그림 3. node scripts/selftest.mjs의 실제 출력이에요. 사용자 이름이 든 경로만 ~로 줄였어요 (직접 실행).*

### 2단계: 시간 예산부터 정해요

pixelcore에서 가장 독특한 부분이에요. 코드를 쓰기 전에 `round.mjs --start --budget 60 --kind game`으로 시계부터 켜거든요. 그러면 계획은 언제까지, 첫 판은 언제까지, 캡처는 언제부터인지가 정해져요. 게임 60분이면 계획은 9분까지, 첫 판은 21~27분, 검토 라운드는 48분까지, 캡처는 48~60분이에요.

```
node scripts/new-project.mjs game --kind game --size 480x270
node scripts/round.mjs --start --budget 60 --kind game
```

*실행 결과*

```
round: clock started (~/Desktop/Dev/OSS/work/pixelcore/game/.t0), budget 60 min
ROUTE game, 60 min
  PLAN           by min 9: read: ref.mjs --route game; then the frame spec and the plan
  FIRST VERSION  by min 21–27: complete = every element of the brief at its place and lit, the hero plays from start to goal on the autopilot; then round.mjs --complete. …
  LOOK ROUNDS    until min 48: round.mjs every ~6 min; NEXT names the open item, the lever and the look list (round.mjs --look)
  CAPTURE        min 48–60: capture once, the checks, then round.mjs --handover: its line is the first line of the notes
```

예산을 말하지 않으면 정지 화면과 UI는 45분, 루프·영상·작은 게임은 90분으로 잡는다고 README에 적혀 있어요. "다 됐다"의 기준도 종류마다 문장으로 박혀 있는데, 게임은 "요청한 요소가 모두 제자리에서 빛을 받고, 주인공이 자동 조종으로 시작부터 끝까지 간다"예요.

### 3단계: 말로 쓴 요청을 계획 표로

그다음 `DECISIONS.md`에 프레임 사양을 적어요. 결과물, 크기, 화면에서 꼭 읽혀야 하는 가장 작은 것, 평면 구성, 빛 방향, 팔레트, 범위 밖인 것까지요. 저는 "주인공 얼굴이 가장 작은 단위, 주인공 26 px", "해 지는 쪽 160°에서 오는 주광, 창문 3개와 끝 랜턴이 광원"처럼 썼어요. 이걸 `brief.json`에 도형 36개로 옮기고 `refkit plan --brief`를 돌리면 `plan.json`과 계획 시트가 나와요. 평면별 명도 범위와 램프 21개·105색 팔레트가 여기에 다 들어 있어요.

*실행 결과*

```
plan: 480x270 · planes fore 25-41, play 28-96, mid 25-52, far 41-57, sky 63-87 · 36 shapes · 21 ramps, 105 colours
light: key from 160 deg, elevation 38 · haze 20-60 % · 4 lamp(s) · 1 mirror(s) · 8 thing(s) that would move
```

*[그림] 그림 4. refkit plan --sheet가 그린 계획이에요. 왼쪽은 3화면 너비 레벨의 도형과 광원 반경(점선 원), 오른쪽은 이 계획만으로 빛을 넣은 첫 블록아웃이에요 (직접 실행).*

이 단계에서 이미 화면이 꽤 그럴듯했어요. 계획 표만 넣어도 첫 페이지(`assets/pages/game.js`)가 하늘 띠, 평면별 안개, 창문 광원을 켜서 보여 주거든요. 에이전트가 처음부터 픽셀을 찍는 게 아니라, 표를 채우면 엔진이 그리는 구조예요.

### 4단계: 첫 판과 디버그 뷰

첫 판에는 선착장 사이 틈, 집 세 채와 기둥, 창문 광원, 강물 반사, 갈대, 주인공을 넣었어요. `shot.mjs --view final,prelut,albedo,normal,light,occluder`로 찍으면 최종 화면과 엔진의 중간 버퍼를 한 번에 볼 수 있어요. albedo는 재질 색만, normal은 표면 방향, light는 빛만 담고 있으니 "왜 이 부분이 납작한지"를 눈으로 찾을 수 있더라고요.

*[그림] 그림 5. 완성한 게임 첫 화면을 shot.mjs의 디버그 뷰 네 개로 찍었어요. 재질 색(albedo)은 평평하고, 입체감은 normal과 light 버퍼가 만들어요 (직접 실행).*

### 5단계: 검토 라운드와 거절

시간 대부분은 검토 라운드에 써요. `round.mjs`를 돌리면 화면과 확대 크롭을 담은 시트가 나오고, 평평한 영역 비율, 명도 분포, 평면별 빛의 폭, 움직이는 타일 비율, 사물 복제 비율 같은 수치가 찍혀요. 마지막 NEXT 블록은 "지금 가장 큰 문제, 고칠 지렛대, 읽을 참고서 절, 남은 시간"을 알려 주고요.

*[그림] 그림 6. 게임 8번째 라운드 출력의 앞뒤예요. 주인공 다리가 뒤 배경과 색 거리 0.12로 묻힌다는 경고와, 강물이 한 면으로만 읽힌다는 1번 항목, 다음에 읽을 절(light.md §7, §12)이 보여요 (직접 실행, 가운데 수치 줄은 생략).*

재미있는 건 이 도구가 에이전트를 꽤 엄하게 다룬다는 점이에요. 첫 라운드를 돌리고 35초 만에 다시 돌리자 "라운드 1에 메모가 없다"며 거절했어요. 시트를 열어 보고 차이 세 가지를 `--note`로 적어야 다음 라운드를 열어 주거든요. 1분 안에 라운드를 연달아 돌렸을 때도 "그건 수정 하나마다 라운드를 돌리는 것"이라며 막았고요.

*[그림] 그림 7. 라운드 1~3을 1분 간격 안으로 돌린 뒤 네 번째를 21초 만에 부르자 나온 거절 메시지예요 (직접 실행).*

"이 문제는 손댈 만큼 댔다"고 선언하는 `--done`도 그냥 받아 주지 않아요. 주인공 다리 색을 밝게, 어둡게, 청록으로 세 번 바꿨는데 검사 수치가 0.12에서 0.07 사이를 오갔어요. 그래서 figures 지렛대를 다 썼다고 하자, 수치가 움직이지 않았으니 다 쓴 게 아니라며 거절하더라고요.

*실행 결과*

```
round: refused: figures is not spent — hero [idle]: legs lost in 100 % of its 5 sample(s) (colour distance 0.07 to what is behind it); … open in r11 and not moved since r02 … A spent lever cites a number that moved or a gap that closed: work it (READ characters.md §0, §0.6), run a round, then --done. When it does not apply to this brief at all: round.mjs --done figures --na "why".
```

에이전트가 "대충 됐다"고 넘어가는 걸 막는 장치가 스크립트 안에 들어 있는 셈이죠. 저는 이 부분을 이 스킬에서 가장 배울 만한 설계로 봤어요. 아래는 라운드를 거치며 바뀐 첫 화면이에요.

*[그림] 그림 8. 같은 첫 화면의 변화예요. 계획만 넣은 첫 화면, 라운드 4 뒤(강물 반사·갈대·새·구름 키트), 라운드 7 뒤(빛 채움·주인공 대비), 최종(강물 색, 위쪽 구름 줄, 창문 빛 혼합색)이에요 (직접 실행).*

게임은 라운드를 16번 돌렸어요(마지막 한 번은 넘기기 전 확인용이에요). 초반에는 먼 언덕과 강둑이 한 톤으로 납작하다는 지적에 형태를 바꿨어요. 라운드 2 뒤에는 강물 거울 반사, 갈대, 새, 구름 키트를 넣었고요. 중반에는 주인공이 해 질 녘 강물과 같은 명도에 묻힌다는 지적을 따라 빛 채움과 다리 색을 바꿨는데, 이건 끝까지 못 닫았어요. 효과가 가장 컸던 건 라운드 13이에요. 창문 빛 둘레에 동심원 띠가 생겼을 때 light.md 14절대로 집 판자 램프를 창문 광원 세기로 섞은 색 36개를 팔레트에 넣었더니 경고가 사라졌어요. 빛을 계산해도 그 빛이 만드는 색이 팔레트에 없으면 엉뚱한 가까운 색으로 스냅된다는 걸 이때 알았죠.

*[그림] 그림 9. 첫 집 창문 둘레를 2배로 키워 본 거예요. 왼쪽 라운드 12는 판자 램프에 없는 색이 끼어 밝았다 어두웠다 하는 띠가 번갈아 생겼어요. 오른쪽 최종은 번갈아 생기던 띠가 줄고 창문에서 멀어질수록 대체로 한 칸씩 어두워지는데, 바깥쪽 회색 기운 띠와 계단은 눈에 보이게 남았어요 (직접 실행).*

### 6단계: 게임이 실제로 끝까지 가는지

그림이 예뻐도 게임이 안 되면 소용없죠. `node-run.mjs`는 브라우저 없이 Node에서 페이지를 굽고 틱 단위로 돌려요. 오른쪽 키만 누르고 있게 하면 주인공은 첫 틈에서 계속 떨어져 처음으로 돌아왔어요. 점프가 없으니 당연한 결과예요. 자동 조종 데모 모드로 돌리면 틈마다 점프해서 끝 랜턴에 닿아요. 라운드 3 직후 처음 돌렸을 때는 720틱(게임 시간 12.00초)이 걸렸어요. 그 뒤 라운드 6에서 주인공이 집 그늘의 어두운 강물에 묻힌다는 지적을 받고 시작 위치를 오른쪽으로 옮겼는데, 캡처 직후 최종판에서는 600틱, 10.00초 만에 닿았어요. 실제 계산은 82 ms면 충분했고요.

```
node scripts/node-run.mjs main.js --params "demo=1" --ticks 1800 --trace 120 --fields x,vx,state,done,stuck --until "s.done"
```

*실행 결과*

```
node-run: main.js loaded in 253.8 ms; scene "level" entered in 0.1 ms, bake 125.1 ms
tick    120  x=479 vx=120 state=run done=false stuck=0
tick    240  x=719 vx=120 state=fall done=false stuck=0
tick    360  x=959 vx=120 state=run done=false stuck=0
tick    480  x=1199 vx=120 state=run done=false stuck=0
tick    600  x=1411 vx=0 state=idle done=true stuck=0
node-run: --until true at tick 600 (10.00 s): x=1411 vx=0 state=idle done=true stuck=0
node-run: 600 ticks (10.0 s of game time) in 82 ms
```

끝 랜턴은 엔진의 `createHanger` 키트에 근접 점등(`proximity`)을 걸어 둔 거예요. 주인공이 70 px 안에 들어오면 불이 켜지고 그 빛이 주변 재질에 번져요. 랜턴 빛도 그림이 아니라 광원이라서, 켜지는 순간 기둥과 선착장 면이 같이 밝아지죠.

*[그림] 그림 10. record.mjs --params demo=1 --mode step --game으로 녹화한 클립에서 뽑은 프레임이에요. 출발, 첫 점프, 세 번째 집 앞, 끝 랜턴이 켜진 순간이에요 (직접 실행).*

### 7단계: 6초 풍차 루프

루프는 같은 흐름에 "이음매" 검사가 더해져요. 6초짜리 루프라면 t=6초 프레임이 t=0초와 같아야 끊김이 없으니까요. 풍차 날개는 3초에 한 바퀴(루프 한 번에 두 바퀴) 돌고, 풀은 바람장에 흔들리고, 구름은 6초 주기로 흐르게 계획했어요. 여기서 첫 페이지의 함정을 하나 밟았어요. 루프 첫 페이지의 회전(`turn`)은 계획의 도형 상자를 통째로 들어 돌리는데, 날개 상자가 탑과 겹쳐 있다 보니 탑과 지붕까지 같이 돌아갔거든요.

*[그림] 그림 11. 왼쪽은 첫 페이지 기본 회전으로 탑까지 같이 돈 t=0.4초 프레임, 오른쪽은 날개를 별도 스프라이트(createSprite + createPart)로 만들어 허브에서 돌린 같은 시각 프레임이에요 (직접 실행).*

앞 평면으로 날개를 옮겨 보기도 했어요. 그런데 앞 평면은 주광을 받지 않아서 날개가 회색 덩어리가 되더라고요. 결국 날개를 따로 칠한 스프라이트로 만들고 `createPart`로 각도 단계를 미리 구워 돌렸어요. 이음매 검사는 바로 통과했고요.

*실행 결과*

```
record: CADENCE OK - 1 region(s) move in held steps of a whole number of frames (6)
record: SEAM OK - t = T is byte-identical to t = 0, so the seam is one more step of the motion
record: --check t=6.000 is byte-identical to t=0.000
```

라운드 8에서는 "가운데 숲이 전혀 움직이지 않는다"는 경고를 고쳤어요. 숲 윗선을 따라 짧은 풀 다발 키트를 숲 평면의 픽셀로 심었더니, 2초 동안 바뀌는 화면 타일 비율이 38%에서 47%로 올라 경고가 사라졌어요.

*[그림] 그림 12. 최종 루프를 1초 간격으로 찍은 프레임이에요. 날개 각도, 풀 끝, 구름 그림자 위치가 바뀌고, 6초 프레임은 0초와 같아요 (직접 실행).*

캡처는 `record.mjs --twice`로 했어요. 같은 클립을 두 번 떠서 180프레임이 모두 바이트 단위로 같은지 보는 방식이에요. 결과물은 내부 해상도의 4배로 키운 1280×720 MP4(161.6 KB)와 2배 GIF(192.6 KB)이고, 아래 움직이는 그림이 그 결과예요.

*[그림] 그림 13. record.mjs --seconds 6 --gif --twice로 뜬 최종 루프예요. 2배 GIF(640×360)를 같은 180프레임의 움직이는 PNG로 바꿔 넣었고, 끝없이 반복돼요 (직접 실행).*

*실행 결과*

```
record: --twice OK: all 180 frames byte-identical
record: mp4 -> …/loop/shots/final/loop.mp4 (1280x720, x4 nearest, 161.6 KB, h264 yuv420p, 180 frames)
record: motion cover 49 % of 16x9 screen tiles changed during the clip (13.9 % of px); no static region
record: STILL MASS - mid (11 % of the frame) barely moves: 4.9 % of its px ever change, 0.6 % in the lower-left
record: SEAM CHECK - the seam is among the biggest steps in the clip (p95 2714 px): watch the loop point in the GIF
```

녹화 쪽 검사도 끝까지 깐깐해요. 마지막 프레임에서 첫 프레임으로 넘어갈 때 바뀌는 픽셀(2,720 px)이 클립 안에서 큰 편이라며 GIF로 이음매를 직접 보라고 하거든요. 날개가 6프레임마다 한 칸씩 끊어 도는 방식이라 한 칸 넘어갈 때마다 이 정도 픽셀이 바뀌어요. 클립 안 상위 5% 값(2,714 px)과 비슷했고 바이트 비교도 이미 통과했으니, 이 경고는 실제 끊김이 아니라 계단식 회전 때문이라고 판단했어요. 숲이 있는 가운데 평면은 여전히 "거의 안 움직인다"(4.9%)는 항목으로 남았어요.

### 8단계: 캐릭터 시트와 그림에서 계획 뽑기

게임과 루프 말고도 두 가지를 짧게 돌려 봤어요. `--kind character`로 만든 프로젝트는 첫 페이지만으로 정면, 4분의 3, 측면, 뒷면과 걷기 단계를 한 시트에 그려 줘요. 캐릭터도 스프라이트를 그리지 않고 머리·몸·팔다리 도형과 램프로 지어서 빛을 받게 하고요.

*[그림] 그림 14. new-project --kind character의 첫 페이지 그대로 찍은 시트예요. 위는 회전 뷰, 아래는 걷기 단계예요 (직접 실행).*

참고 그림이 있을 때는 `refkit plan <그림>`이 그림에서 평면, 도형, 광원, 램프를 추정해 같은 형식의 `plan.json`을 만들어요. 스킬 갤러리의 엔진 렌더 한 장을 넣었더니 평면 5개, 도형 28개, 광원 6개, 22색 계획이 나왔어요. 출력에는 한계도 같이 적혀 있었어요. "도형은 사물이 아니라 비슷한 색의 영역이니 합치거나 나눠라", "형태는 가장자리 방향으로 짐작한 것이니 확인하라" 같은 식으로요.

*[그림] 그림 15. refkit plan에 스킬 갤러리의 cave-village-warm-windows(엔진 렌더)를 넣은 결과예요. 원본, 계획 윤곽과 광원, 블록아웃 순이에요 (직접 실행, 원본 그림 출처: pixelcore assets/gallery/source).*

### 9단계: 캡처하고 넘기기

예산의 80%가 되면 라운드가 캡처하라고 알려 줘요. 캡처는 한 번만 하고, 검사를 돌린 뒤 `round.mjs --handover`로만 끝낼 수 있어요. 캡처 시각 전에 넘기려 하면 거절하니 `--early "이유"`를 달아야 하고요. 넘김 줄에는 쓴 시간과 아직 열린 항목이 그대로 적혀서, 이걸 결과 보고 첫 줄로 쓰게 돼 있어요.

게임은 48분에 캡처를 시작했어요. 그 전에 걸린 게 하나 있었는데, 라운드 15에서 바꾼 강물 형태를 되돌리느라 `plan.json`이 마지막 라운드보다 새것이 된 거예요. 도움말에 따르면 이 상태의 `--handover`는 "넘길 것으로 라운드를 한 번 더 돌려라"라며 거절돼요. 그래서 라운드 16을 돌려 되돌린 상태를 확인한 다음 캡처했어요. 디버그 뷰 네 장은 `--strict`로 콘솔 오류 0건이었어요. 녹화는 13초 390프레임(1920×1080 MP4 943 KB, 원래 크기 GIF 2.69 MB)이었고, 카메라를 움직여 배경 빛이 흔들리는지 보는 `rigid.mjs`도 통과했어요. `build-single`은 모듈 148개를 묶어 2.57 MB짜리 HTML 한 파일로 만들어 줬고요.

*실행 결과*

```
record: FIGURE OVER THE CLIP - hero [idle]: head lost in 100 % of its 16 sample(s) (colour distance 0.01 to what is behind it)
record: FIGURE OVER THE CLIP - hero [run]: legs lost in 98 % of its 40 sample(s) (4 with under half of its px showing: it takes the colour of what is beside it)
rigid: PASS worst light 0% on sky (move 8,0), max 0.3%; worst changed 0% on sky (move 8,0), max 7%
build-single: OK dist/stilt-village.html 2.57 MB — 148 modules (1.92 MB source), 0 assets (0 B), 1 warning(s)
```

녹화 검사는 라운드보다 더 많은 표본으로 주인공을 다시 봐요. 서 있을 때 머리는 16번 모두 뒤 배경과 색 거리 0.01로 묻혔다고 나왔어요. 라운드 시트에서는 0.11이었으니, 표본이 많아지자 더 나쁘게 나온 거죠. 두 작업의 넘김 줄은 이랬어요.

*실행 결과*

```
Handed over at min 48 of 60 (81 %), CAPTURE NOW. Open: 9 (two-values region river: its light spans 0.31 stops, a lone face: 97 % of its normals point one way, …; plane-shares the near plane holds 3.9 %, 10 to 20 %; lone-px 1.1 %, limit 1 %; sky-built not ticked; own-shadow not ticked; ground-face not ticked; and 3 more).

Handed over at min 32 of 40 (81 %), CAPTURE NOW. Open: 7 (two-values region trees: its light spans 0.32 stops, …; region hill: 68 % of it sits at one light value, …; plane-shares the near plane is one tone, 2 to 3 tones; sky-built not ticked; reads-at-1x not ticked; ground-face not ticked; cadence not ticked; and 1 more).
```

게임은 아홉 개, 루프는 일곱 개 항목이 열린 채로 넘어갔어요. 강물이 한 면이라는 것, 앞 평면이 너무 좁다는 것, 아직 체크하지 않은 그림 항목들이에요. 스킬이 "다 됐다"를 함부로 주장하지 못하게 해 둔 덕분에 제 보고에서도 이 열린 항목을 숨길 수가 없었어요. 정해진 시간 안에 할 만큼 하고, 못 한 건 그대로 적어서 넘기는 구조예요.

### 스킬 없이 같은 요청으로 만들면

비교를 위해 같은 두 요청을 스킬 없이 캔버스 2D 한 파일로도 만들었어요. 게임은 139줄, 루프는 83줄이에요. 하늘은 색 띠, 집과 선착장은 사각형과 가로줄, 창문 빛은 방사형 그라디언트, 강물은 흘러가는 반투명 가로선으로 그렸어요. 솔직히 이 기준선은 제가 pixelcore를 읽은 뒤에 쓴 거라 완전히 깨끗한 대조군은 아니에요. 그래도 차이는 뚜렷했어요.

*[그림] 그림 16. 같은 요청의 게임 첫 화면이에요. 위는 pixelcore, 아래는 스킬 없이 캔버스 2D로 만든 판이에요 (직접 실행).*

*[그림] 그림 17. 같은 요청의 풍차 루프 t=0.4초 프레임이에요. 왼쪽은 pixelcore, 오른쪽은 스킬 없이 만든 판이에요 (직접 실행).*

스킬 없는 판도 돌아가긴 해요. 게임은 데모 모드에서 13초쯤 끝 랜턴에 닿아 불을 켜고, 루프의 날개도 6초에 맞춰 돌아요. 첫눈에는 오히려 스킬 없는 판이 더 깔끔하게 읽혀요. 면이 단순하고, 주인공도 배경에서 잘 떨어져 보이거든요. 차이는 빛과 짜임새에서 났어요. 스킬 없는 판의 창문 빛은 집 앞에 덮은 반투명 원이라 판자 결이나 기둥과 상관없이 동그랗게 번지고, 강물에 비친 모습도 없어요. pixelcore 판은 창문이 광원이라 판자 면이 빛을 받아 밝아지고, 강물 키트가 기둥과 하늘을 뒤집어 비춰요. 대신 창문 빛 계단이 무겁고 주인공이 해 질 녘 강물에 묻혀요. 앞에서 끝까지 못 닫은 바로 그 항목이죠.

같은 `look.mjs`로 재 보면 스킬 없는 판은 게임과 루프 모두 10개 중 5개 항목이 띠 밖이었고, pixelcore 판은 둘 다 3개였어요. 가장 큰 차이는 색 수예요. 스킬 없는 판은 그라디언트와 반투명 겹침이 중간색을 만들어 709색과 1,035색이 나왔는데, pixelcore 판은 팔레트에 스냅해서 105색과 71색이었어요. 외톨이 픽셀도 3.15%·6.92%에서 1.12%·1.37%로 줄었고요. 그래도 두 판 모두 평평한 면 비율과 국소 대비는 일반 기준 밖이었어요. 해 질 녘 하늘 띠와 언덕 같은 넓은 면이 남아 있어서예요. 이 수치들은 "픽셀 아트답게 짜였나"를 재는 거라, 어느 쪽이 더 보기 좋은지는 그림을 보고 판단하는 게 맞아요.

*[그림] 그림 18. 두 판의 최종 프레임을 같은 look.mjs로 잰 값이에요. 기준선은 2배로 뜬 화면을 nearest로 원래 크기까지 줄여서 쟀어요 (실측 제작).*

## 비슷한 도구와 어디가 다른가요

위키에는 아직 픽셀 아트 도구가 없어서, 에이전트로 픽셀 아트나 2D 게임을 만드는 대표적인 길을 찾아 견줘 봤어요. 스타 수와 마지막 push는 2026-12-07에 GitHub API로 확인한 값이고, pixelcore 말고는 직접 실행하지 않았어요.

*[그림] 그림 19. 에이전트로 픽셀 아트를 만드는 방식 비교예요. pixelcore와 캔버스 2D 기준선만 직접 실행했고 나머지는 각 저장소 README와 공식 페이지 기준이에요 (실측 제작).*

**Aseprite MCP 서버들**([diivi/aseprite-mcp](https://github.com/diivi/aseprite-mcp) ★1,131, MIT, Python)은 에이전트가 Aseprite라는 픽셀 아트 편집기를 원격으로 조작하게 해요. README 기준으로 캔버스, 그리기, 레이어, 애니메이션, 팔레트, 타일맵, 내보내기, 시각 피드백까지 18분류 도구 123개가 있어요. 결과물이 다른 엔진에 넣을 에셋이라는 점이 pixelcore와 정반대예요. Aseprite를 따로 설치해야 하고요. 같은 계열인 [willibrandon/pixel-mcp](https://github.com/willibrandon/pixel-mcp)(Go, ★167)는 마지막 push가 2025-10-18이라 1년 넘게 멈춰 있어요.

**PixelLab MCP**는 픽셀 아트 전용 이미지 모델 서비스를 MCP로 붙이는 방식이에요. 설명이나 참고 스프라이트로 4방향·8방향 캐릭터와 애니메이션을 만들고, 기존 그림을 고치거나 변환해 줘요. 공식 페이지를 보면 일부 기능은 유료 등급이 필요하고요. API 키가 있어야 해서 이번엔 문서만 봤어요. 그림은 빨리 나오지만 빛과 깊이를 계산하지는 않아요. pixelcore 갤러리의 `generated/`가 바로 이 길(이미지 모델 + 그리드 스냅)로 만든 그림이라, 두 방식의 차이를 한 저장소 안에서 볼 수 있어요.

**게임 제작 스킬**로는 [game-creator](https://github.com/PlayableIntelligence/game-creator)(★399, Phaser 2D와 Three.js 3D용 Claude 플러그인)나 Phaser 전용 스킬들이 있어요. 이쪽은 씬 구성, 물리, 입력 같은 게임 엔진 쓰는 법을 알려 주는 데 집중하고, 그림은 에셋으로 받아 오는 걸 전제로 해요. pixelcore는 반대로 엔진도 자기 것이고 그림이 코드에서 나와요. 그래서 Phaser 게임에 그림만 바꾸고 싶다면 pixelcore가 맞지 않아요. pixelcore 결과물은 pixelcore 엔진 위에서만 돌거든요.

그래서 pixelcore는 "그림을 만드는 도구"라기보다 "빛이 맞는 장면을 코드로 짓는 엔진 + 그 엔진을 쓰는 법을 가르치는 교본 + 에이전트를 감독하는 검사기"에 가까워요. 비슷한 스타 수의 다른 픽셀 아트 도구 가운데 검사기까지 갖춘 건 찾지 못했어요.

## 써 보니

### 좋았던 점

- 계획 표만 채워도 첫 판이 빛과 안개가 든 장면으로 나와요. 에이전트가 처음부터 픽셀을 찍지 않으니 큰 틀이 덜 흔들려요.
- 디버그 뷰가 있어서 "왜 납작한가"를 말이 아니라 버퍼로 확인해요. albedo는 평평한데 light만 바꿔서 입체가 생기는 걸 직접 볼 수 있었어요.
- 라운드 거절, 근거 없는 `--done` 거절, 캡처 전 넘김 거절이 에이전트의 "이 정도면 됐다"를 실제로 막았어요. 다른 스킬을 만들 때도 따라 할 만한 장치예요.
- 결과가 결정적이에요. 같은 시드와 같은 t면 같은 바이트가 나와서, 루프 이음매나 회귀를 숫자로 확인할 수 있어요.
- npm 의존성이 없고 네트워크를 쓰지 않아요. 서버도 127.0.0.1에만 열려요.

### 아쉬웠던 점

- 무거워요. 스킬 16 MB에 프로젝트마다 엔진 3.6 MB가 복사되고, 참고서를 경로별로 줄여 읽어도 60 KB 안팎이에요. 컨텍스트가 작은 모델이나 짧은 작업에는 부담이에요.
- 엔진 API를 알아야 고칠 수 있는 곳이 많아요. 날개 회전 버그처럼 첫 페이지 기본값이 맞지 않으면 엔진 소스를 열어 키트 옵션을 찾아야 했어요.
- 검사기가 엄한 만큼 닫기 어려운 항목도 있어요. 주인공 다리 색, 강물 한 면, 앞 평면 한 톤은 세 번씩 손대도 끝까지 열려 있었어요. 앞 평면은 주광을 받지 않는 구조라 패턴만으로는 톤이 늘지 않았어요.
- 결과물이 pixelcore 엔진에 묶여요. 단일 HTML로 뽑을 수는 있지만 스프라이트를 꺼내 다른 엔진에 쓰는 흐름은 아니에요.
- 공개 사흘째인 0.2.0이에요. CHANGELOG도 Node 22는 시험하지 않았다고 적어 뒀는데, 제 환경(Node 22.23.3)에서는 selftest부터 녹화까지 문제없었어요.

> **주의: README 갤러리를 볼 때**
>
> 갤러리의 `generated/` 열두 장은 이미지 모델로 만든 그림이고 엔진 출력이 아니에요. 엔진이 직접 그린 건 `source/`와 `made-with-engine/`뿐이니, 기대치를 잡을 때는 이쪽을 보는 게 맞아요.

## 어디에 써먹을 수 있을까

### 사이드 프로젝트 게임 프로토타입을 HTML 한 파일로

해 봤어요. 강변 마을 플랫포머를 60분 예산으로 만들고 `build-single`로 HTML 한 파일을 뽑았어요. 서버 없이 열리니 공유도 쉬워요. 게임 잼이나 기획 시연처럼 "분위기가 맞는 한 판"을 빨리 보여 줘야 할 때 잘 맞아요.

### 랜딩·로딩·빈 화면에 넣을 짧은 루프

해 봤어요. 풍차 6초 루프를 MP4와 GIF로 뽑았는데, 이음매가 바이트 단위로 맞아서 반복 재생해도 튀지 않아요. 서비스의 404나 점검 화면, 프로모션 페이지에 넣을 픽셀 아트 루프를 만드는 데 쓸 만해요.

### 캐릭터 콘셉트를 시트로 먼저 맞추기

일부만 해 봤어요. 캐릭터 첫 페이지로 회전 뷰와 걷기 시트가 바로 나왔어요. 색과 비율을 몇 번 바꿔 가며 팀과 방향을 맞추는 용도로는 충분해 보여요.

### 기존 게임 스크린샷의 스타일로 새 장면 계획하기

일부만 해 봤어요. `refkit plan`에 그림을 넣으면 평면·광원·팔레트 계획이 나와요. README 예시처럼 내 게임 스크린샷을 주고 같은 스타일의 방을 하나 더 만드는 흐름은 계획 단계까지만 확인했어요.

### 에이전트 스킬 설계의 참고서로

아이디어예요. 시간 예산 시계, 메모 없는 라운드 거절, 수치가 안 움직이면 "다 했다"를 거절하는 방식은 코드 리뷰나 UI 검수 스킬에도 그대로 옮길 수 있어요. 시안과 구현 화면을 비교하는 작업이라면 "비교 라운드마다 차이 세 줄을 적어야 다음으로 넘어간다" 같은 규칙으로 써먹을 만하죠.

## 마치며

pixelcore는 에이전트가 픽셀 아트를 "그리게" 하는 대신 "짓고 검사하게" 만드는 스킬이에요. 직접 따라가 보니 정해진 시간 안에 빛과 깊이가 있는 장면이 나왔어요. 게임은 끝까지 갔고 루프는 이음매가 맞았고요. 다만 첫눈에 보기 좋은 그림까지 보장하지는 않아요. 같은 요청의 스킬 없는 판이 더 깔끔하게 읽히기도 했거든요. 엔진이 크고, 검사기가 여는 항목을 다 닫으려면 엔진을 꽤 알아야 한다는 점도 있어요. 빛이 맞는 픽셀 아트 장면이나 루프를 재현 가능하게 만들고 싶다면 권할 만해요. 에셋을 뽑아 다른 엔진에 넣을 거라면 Aseprite MCP나 이미지 모델 쪽이 맞고요.

바로 해 보려면 먼저 머신 점검부터 돌려 보세요. 그다음 에이전트에게 README 예시처럼 크기, 분위기, 시간 예산을 말로 주면 돼요.

```
git clone --depth 1 https://github.com/xikhar/pixelcore
node pixelcore/skills/pixelcore/scripts/selftest.mjs
npx skills add xikhar/pixelcore            # 현재 프로젝트에 설치
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, ffmpeg 9.0.1, Chrome for Testing(Playwright 캐시의 Chromium), 에이전트 Claude Opus 5.5 |
| 설치·첫 실행까지 | 복사와 selftest까지 1분 안쪽. 게임은 60분 예산(48분에 캡처·넘김, 라운드 16회), 루프는 40분 예산(32분에 캡처·넘김, 라운드 11회) |
| 라이선스 · 스타 | MIT · ★ 983 (2026-12-07), 포크 95 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/pixelcore` (16 MB) |
| 폴더 밖에 남은 것 | 없음. `TMPDIR`을 작업 폴더 안으로, HOME을 빈 가짜 폴더로 두고 돌렸고, 끝난 뒤 가짜 HOME은 0 B, 시스템 임시 폴더에 `pixelcore-*` 없음 |
| 작업 폴더에 생긴 것 | 프로젝트 세 개(game, loop, character) 각각 엔진 사본 3.6 MB, 라운드 시트와 녹화 파일 |

```
# 격리: HOME=work/pixelcore/home(빈 폴더), TMPDIR=work/pixelcore/tmp, CHROME=Playwright 캐시의 Chromium
git clone --depth 1 https://github.com/xikhar/pixelcore repos/pixelcore      # 0.2.0, commit d6ed15e
cp -R repos/pixelcore/skills/pixelcore work/pixelcore/skillcopy/            # 수동 설치(프로젝트 범위)
node $S/scripts/selftest.mjs                                                  # logs/01
node $S/scripts/ref.mjs --route still|loop|game|character                     # logs/02

# 게임 (480x270, 60분 예산, 포트 8178)
node $S/scripts/new-project.mjs game --kind game --size 480x270               # logs/10
node $S/scripts/round.mjs --start --budget 60 --kind game                     # logs/11
node $S/scripts/refkit.mjs plan --template --size 480x270 --kind game > brief.json
node $S/scripts/refkit.mjs plan --brief brief.json --out plan.json --sheet shots/plan.png   # logs/14, 15, 20
node $S/scripts/serve.mjs --port 8178 --detach                                # logs/16
node $S/scripts/shot.mjs index.html --out shots/first.png --view final,prelut,albedo,normal,light,occluder --step 60 --scale 2
node $S/scripts/round.mjs ; node $S/scripts/round.mjs --note "…" "…" "…"      # 라운드 1~15, logs/18~40e
node $S/scripts/node-run.mjs main.js --hold right --ticks 1800 --trace 60 --fields x,vx,state          # logs/28
node $S/scripts/node-run.mjs main.js --params "demo=1" --ticks 1800 --trace 60 --fields x,vx,state,done,stuck --until "s.done"   # 라운드 3 직후, logs/29
node $S/scripts/round.mjs --complete                                          # logs/33
node $S/scripts/round.mjs --done figures "…"                                  # 거절, logs/39b
node $S/scripts/round.mjs                                                     # 라운드 16, 되돌린 상태 확인(logs/40f)
node $S/scripts/shot.mjs index.html --out shots/final/views.png --view final,albedo,normal,light --step 60 --scale 2 --strict   # logs/65a
node $S/scripts/record.mjs index.html --out shots/final/play.mp4 --seconds 13 --fps 30 --mode step --params "demo=1" --game --gif --frames shots/final/play   # logs/65b
node $S/scripts/rigid.mjs index.html                                          # logs/65c
node $S/scripts/build-single.mjs index.html --out dist/stilt-village.html --title "Stilt Village"   # logs/65d
node $S/scripts/node-run.mjs main.js --params "demo=1" --ticks 1800 --trace 120 --fields x,vx,state,done,stuck --until "s.done"   # 최종판, logs/65e
node $S/scripts/shot.mjs index.html --out ../metrics/skill-game.png --view final --step 60 ; node $S/scripts/look.mjs metrics/skill-game.png   # logs/65f, 65
node $S/scripts/round.mjs --handover                                          # logs/66

# 루프 (320x180, 6초, 40분 예산, 포트 8446)
node $S/scripts/new-project.mjs loop --kind loop --size 320x180               # logs/40
node $S/scripts/round.mjs --start --budget 40 --kind loop                     # logs/41
node $S/scripts/refkit.mjs plan --brief brief.json --out plan.json --sheet shots/plan.png   # logs/43
node $S/scripts/record.mjs index.html --out shots/chk.mp4 --seconds 6 --check  # logs/47
node $S/scripts/round.mjs ; node $S/scripts/round.mjs --note "…" "…" "…"      # 라운드 1~11, logs/44~57
node $S/scripts/record.mjs index.html --out shots/final/loop.mp4 --seconds 6 --fps 30 --gif --twice --motion   # logs/58
node $S/scripts/record.mjs index.html --out shots/final/chk.mp4 --seconds 6 --check   # logs/59
node $S/scripts/shot.mjs index.html --out shots/final/t0.4.png --t 0.4 --scale 2 --strict   # logs/62
node $S/scripts/round.mjs --handover                                          # logs/64

# 캐릭터 시트, 그림에서 계획
node $S/scripts/new-project.mjs character --kind character --size 480x270     # logs/50
node $S/scripts/refkit.mjs plan $S/assets/gallery/source/cave-village-warm-windows.png --size 480x270 --out refplan/plan.json --sheet refplan/plan.png   # logs/51

# 기준선(스킬 없음): baseline/game/index.html(139줄), baseline/loop/index.html(83줄), Playwright 헤드리스로 캡처
node $S/scripts/look.mjs metrics/base-game.png ; node $S/scripts/look.mjs metrics/base-loop.png        # logs/60, 61

# 정리
node $S/scripts/serve.mjs --stop --port 8178 ; … --port 8446 ; … --port 8303
```
