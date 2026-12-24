---
name: 2026-12-07-pixelcore
description: "원문 글: pixelcore, WebGL2 광원 연산과 감독 스크립트를 묶은 픽셀 아트 스킬. 코딩 에이전트에 전용 WebGL2 렌더링 엔진과 정량 검사 스크립트를 제공해 지정된 시간 예산 안에 픽셀 아트 게임과 루프 애니메이션을 제작하게 하는 Agent Skill입니다."
metadata:
  type: "article"
  title: "pixelcore, WebGL2 광원 연산과 감독 스크립트를 묶은 픽셀 아트 스킬"
  date: "2026-12-07"
  repo: "xikhar/pixelcore"
  tags: ["AI×FE", "에이전트 스킬", "픽셀아트", "게임", "애니메이션"]
  reading_minutes: 20
  byline: "github.com/xikhar/pixelcore 읽는 데 20분 0.2.0 (commit d6ed15e)"
  human_page: "../../site/2026-12-07-pixelcore.html"
---

# pixelcore, WebGL2 광원 연산과 감독 스크립트를 묶은 픽셀 아트 스킬

코딩 에이전트에 전용 WebGL2 렌더링 엔진과 정량 검사 스크립트를 제공해 지정된 시간 예산 안에 픽셀 아트 게임과 루프 애니메이션을 제작하게 하는 Agent Skill입니다.

## 요약

pixelcore는 에이전트가 픽셀을 직접 찍는 대신 도형, 형태, 재질을 코드로 구성하고 광원을 계산하게 하는 16 MB 규모 Agent Skill입니다. 절차대로 강변 마을 플랫포머와 풍차 6초 루프를 제작한 결과 게임은 끝까지 진행됐고 루프 시작과 끝 프레임은 바이트 단위로 일치했습니다.

**판정: 재현 가능한 픽셀 장면을 코드로 구성할 때 적합합니다** 광원과 깊이가 계산된 픽셀 아트 장면이나 무한 루프를 결정적으로 생성할 때 강점이 있습니다. 개별 스프라이트 에셋을 뽑아 외부 게임 엔진에 넣는 용도와는 맞지 않으며 내장 검사 항목을 모두 통과하려면 전용 엔진 구조를 파악해야 합니다.

### pixelcore 에이전트 제작 5단계 순서

1. **시간 예산 설정**: `round.mjs --start --budget 60`으로 계획, 첫 구현, 캡처 마감 시각을 고정합니다
2. **계획 표 생성**: DECISIONS.md와 brief.json을 `refkit plan`이 평면, 색상 램프, 광원 계획으로 변환합니다
3. **초안 장면 구현**: main.js에 장면을 코드로 작성하면 엔진이 광원을 계산해 256색 이하 팔레트로 고정합니다
4. **검토 라운드 반복**: `round.mjs`가 정량 지표와 NEXT 과제를 출력하며 변경 메모 없는 호출은 거절합니다
5. **캡처 및 인계**: `record.mjs`로 단 한 번 녹화한 뒤 `--handover` 명령으로만 작업을 종료합니다

### 스프라이트 시트 없이 코드로 장면을 짓고 광원을 계산하는 구조

일반 코딩 에이전트에게 픽셀 아트 게임을 요청하면 대개 캔버스 위에 단색 사각형과 방사형 그라디언트를 겹쳐 그려 광원 방향과 깊이감이 빠진 평면적인 화면이 나옵니다. pixelcore는 전용 WebGL2 렌더링 엔진으로 이 한계를 해결합니다.

에이전트는 장면을 평면, 도형, 입체 형태, 재질, 광원 연산, 움직임 여섯 요소로 나눠 코드로 선언합니다. 엔진은 albedo, normal, depth 버퍼를 바탕으로 조명을 계산한 뒤 256색 이하 팔레트로 양자화합니다. 전체 16 MB 폴더 중 10 MB가 참고 갤러리이며 엔진 모듈 146개와 Node 스크립트 30개가 핵심 동작을 수행합니다.

*[그림] 저장소에 수록된 엔진 제작 루프 두 편의 정지 프레임입니다. 출처: pixelcore README.*

*[그림] 0.2.0 버전의 디렉터리 용량 구성과 SKILL.md가 강제하는 제작 절차입니다.*

공식 갤러리 중 `generated/` 하위 이미지 12장은 외부 이미지 생성 모델 결과물이므로 실제 엔진 출력 수준은 `made-with-engine/` 폴더 기준으로 판단해야 합니다.

### 시간 예산 타이머와 구조화된 계획 시트로 초안 고정

코드 작성에 앞서 시간 예산 타이머부터 기동합니다. 60분 게임 기준 계획은 9분 이내, 첫 구현은 21~27분, 최종 캡처는 48분 이후로 배정됩니다. 전체 879 KB에 달하는 참고 문서 16개 중 작업 유형에 필요한 절만 추려 읽어 게임 기준 65.8 KB만 참조했습니다.

프레임 사양을 문서화하고 도형 36개를 JSON으로 정의하면 `refkit plan`이 색상 램프 21개, 총 105색 팔레트 계획을 산출합니다. 계획 데이터만 연결해도 기본 템플릿이 하늘 색상 띠와 창문 광원이 켜진 블록아웃 화면을 바로 그려 주어 초기 구도가 흔들리지 않습니다.

*[그림] refkit plan --sheet가 생성한 3화면 너비 레벨 도면과 초기 블록아웃 렌더링입니다.*

*[그림] 완성된 첫 화면의 4분할 디버그 뷰이며 평평한 재질 색 위에 normal과 light 버퍼가 입체감을 더합니다.*

### 성급한 종료와 무의미한 반복을 차단하는 검토 스크립트

전체 시간의 대부분은 `round.mjs` 검토 루프에 쓰입니다. 전체 화면과 확대 시트를 생성하고 평탄한 면적 비율, 평면별 명암 폭, 움직이는 타일 비율을 측정해 다음 수정 대상인 NEXT 블록을 제시합니다.

검토 스크립트의 통제는 엄격합니다. 관찰 메모 없이 35초 만에 재호출하거나 1분 이내에 연속 실행하면 즉시 차단하며 주인공 다리 색상을 세 차례 바꾼 뒤 완료 선언을 시도했을 때도 지표 변화가 없다며 거절했습니다.

가장 뚜렷한 개선이 일어난 구간은 13번째 라운드였습니다. 창문 불빛 주변에 밝고 어두운 동심원 띠가 번갈아 나타나던 현상이 참조 문서 안내대로 목재 램프와 광원 강도를 혼합한 색상 36개를 팔레트에 추가하자 해소됐습니다. 다만 바깥쪽 경계 계단 현상은 일부 남았습니다.

*[그림] 게임 8번째 라운드 출력이며 수치 경고와 함께 다음에 읽을 문서 절을 지정합니다.*

*[그림] 이전 라운드 후 21초 만에 재실행했을 때 출력된 차단 메시지입니다.*

*[그림] 초기 계획부터 최종본까지 라운드별 첫 화면 변화 과정입니다.*

*[그림] 창문 주변 2배 확대 비교이며 좌측 라운드 12 대비 우측 혼합 팔레트를 넣은 최종본에서 교차 띠가 줄었습니다.*

### 플랫포머 10초 자동 완주와 풍차 6초 루프 바이트 일치

브라우저 없이 Node에서 틱을 진행하는 `node-run` 검증 결과 자동 조종 캐릭터가 발판 틈을 뛰어넘어 최종판 기준 600틱, 게임 시간 10.00초 만에 도착점 랜턴에 도달했습니다. 랜턴은 반경 70 px 이내 접근 시 켜지는 동적 광원이라 주변 판자 표면까지 함께 밝아집니다.

풍차 루프 작업에서는 기본 회전 연산이 날개와 겹친 탑 몸체까지 함께 기울이는 문제를 겪었으나 날개를 별도 스프라이트 부품으로 분리해 해결했고 6초 시점 프레임이 0초 프레임과 바이트 단위로 완전히 일치했습니다.

작업 종료는 `round.mjs --handover`로만 가능하며 소요 시간과 미해결 항목 수가 인계 문장에 그대로 기록됩니다. 게임은 48분 시점에 9개 항목이, 루프는 32분 시점에 7개 항목이 열린 상태로 마감됐고 녹화 검증에서는 정지 상태 주인공 머리가 강물 명도와 겹친다는 지적이 남았습니다.

*[그림] 자동 조종 녹화에서 추출한 진행 프레임이며 마지막 화면에서 도착점 랜턴이 점등됩니다.*

*[그림] 좌측 탑까지 함께 기울어진 초기 회전 오류와 우측 날개 부품만 분리해 수정한 프레임 비교입니다.*

*[그림] record.mjs --twice로 180프레임 바이트 일치를 검증한 최종 6초 루프 애니메이션입니다.*

- 10.00 초: 최종 플랫포머 자동 조종 완주 게임 시간, 1회 측정
- 82 ms: Node 헤드리스 600틱 시뮬레이션 연산 시간
- 38 → 47 %: 숲 상단 풀 배치 후 상승한 화면 내 동적 타일 비율

### 캐릭터 다각도 시트 생성과 참조 이미지 역추출

`--kind character` 템플릿은 기본 실행만으로 정면, 4분의 3 각도, 측면, 후면 회전 뷰와 보행 프레임을 한 시트에 렌더링하며 신체 부위별 도형과 램프에 실시간 광원을 적용합니다.

참조 이미지가 있을 때는 `refkit plan <그림>` 명령으로 평면, 도형, 광원, 색상 램프를 역추정해 계획 파일을 생성합니다. 내장 갤러리 이미지를 입력하자 평면 5개, 도형 28개, 광원 6개, 22색 계획이 도출됐으며 색상 영역 기반 분할이라 수동 병합이 필요하다는 안내도 함께 출력됐습니다.

*[그림] 캐릭터 프로젝트 초기 템플릿이 생성한 다각도 회전 및 보행 시트입니다.*

*[그림] 갤러리 렌더링 이미지를 refkit plan에 입력해 얻은 윤곽선 및 블록아웃 결과입니다.*

### 스킬 미적용 순수 캔버스 2D 구현과의 정량 비교

동일한 두 요구사항을 스킬 없이 단일 파일 캔버스 2D 코드(게임 139줄, 루프 83줄)로도 작성해 비교했습니다. 스킬 구조를 파악한 직후 작성해 완전한 독립 대조군은 아니나 결과물 특성은 뚜렷이 갈렸습니다.

단순 시인성은 면이 깔끔한 캔버스 2D 판이 오히려 편했으나 창문 불빛이 반투명 원형 덧칠에 그치고 수면 반사가 없었습니다. pixelcore 판은 광원 감쇠와 수면 반사가 물리적으로 맞물리는 대신 광원 경계 계단이 두드러졌고, 동일 `look.mjs` 측정에서 기준 이탈 항목 수는 10개 중 5개에서 3개로, 사용 색상 수는 709색 및 1,035색에서 105색 및 71색으로 정돈됐습니다.

*[그림] 동일 요구사항으로 구현한 플랫포머 첫 화면 비교이며 상단이 pixelcore, 하단이 순수 캔버스 2D입니다.*

*[그림] 동일 요구사항의 풍차 루프 0.4초 시점 프레임 비교입니다.*

*[그림] 양쪽 최종 프레임을 look.mjs 정량 지표로 대조한 결과입니다.*

### 외부 에셋 생성형 MCP 도구들과의 역할 구분

Aseprite MCP 계열은 외부 픽셀 편집기를 원격 조작해 스프라이트 파일을 내보내고 PixelLab MCP는 이미지 생성 모델로 캐릭터 시트를 뽑아내며 일반 게임 스킬은 Phaser나 Three.js 코드 작성을 돕습니다.

반면 pixelcore는 자체 렌더링 엔진 위에서 모든 장면을 코드로 합성하므로 광원 일관성과 재현성은 높지만 개별 이미지 에셋을 추출해 타 엔진으로 이식하는 작업에는 적합하지 않습니다.

*[그림] 에이전트 기반 픽셀 아트 제작 도구 비교표이며 pixelcore와 기본 캔버스 2D만 직접 실행했습니다.*

### 검증 결과

**된 것**

- 내장 selftest 15개 항목 전원 통과 및 전역 설정 오염 없는 수동 복사 실행
- 플랫포머 자동 조종 10.00초 완주 검증 및 2.57 MB 단일 HTML 번들 생성
- 6초 루프 첫 프레임과 끝 프레임 바이트 완전 일치 및 MP4, GIF 출력
- 캐릭터 회전 및 보행 시트 생성과 참조 이미지 기반 계획 역추출 동작 확인
- 변경 메모 누락 호출과 수치 개선 없는 임의 완료 선언을 차단하는 감독 스크립트

**안 된 것과 아쉬운 점**

- 주인공 다리 명도 대비, 단조로운 수면, 전경 평면 톤 부족 경고는 마감까지 미해결
- 루프 기본 회전 연산이 인접 건물까지 기울여 엔진 내부 키트 소스를 직접 확인해야 했음
- 스킬 본체 16 MB에 더해 신규 프로젝트마다 3.6 MB 엔진 코드가 중복 복사됨

### 적합한 상황

**적합한 경우**

- 광원과 깊이감이 일관된 픽셀 아트 장면이나 무한 루프 영상을 코드로 재현하려 할 때
- 에이전트의 성급한 완료 선언을 정량 지표로 통제하는 하니스 설계를 참고할 때

**맞지 않는 경우**

- 개별 PNG 스프라이트 시트를 뽑아 Phaser, Godot, Unity 등 외부 엔진에 넣으려 할 때
- 컨텍스트 창이 작거나 수 분 내에 가볍게 끝내야 하는 단발성 작업

### 활용 시나리오

- **단일 HTML 파일로 공유 가능한 미니게임 프로토타입 제작** [직접 확인]: 60분 예산으로 강변 플랫포머를 구현해 `build-single`로 별도 서버 없이 열리는 단일 HTML 파일을 생성했습니다.
- **랜딩 페이지나 안내 화면용 무결점 픽셀 루프 제작** [직접 확인]: 시작과 끝 프레임이 바이트 단위로 일치하는 6초 풍차 루프를 MP4와 GIF로 추출해 끊김 없는 반복 재생을 확인했습니다.
- **초기 캐릭터 비율과 다각도 시트 빠른 확인** [일부 확인]: 기본 캐릭터 템플릿만으로 4방향 뷰와 보행 시트를 즉시 출력했으며 세부 색상 다듬기 라운드는 생략했습니다.
- **기존 아트워크의 조명과 팔레트 구조 역추출** [일부 확인]: `refkit plan`에 참고 렌더링을 넣어 평면과 광원, 팔레트 계획까지 추출했고 후속 신규 장면 구현은 진행하지 않았습니다.
- **코드 리뷰나 UI 비교용 감독형 에이전트 스킬 설계** [아이디어]: 시간 예산 타이머, 라운드별 3줄 변경 메모 강제, 정량 지표 미개선 시 완료 거부 구조를 타 검증 스킬에 응용할 수 있습니다.

### 설치 전 확인 사항

- [낮음] 갤러리 10 MB를 포함한 16 MB 스킬 폴더가 복사되며 `new-project` 실행마다 대상 폴더에 3.6 MB 엔진 사본이 생성됩니다.
- [낮음] 헤드리스 Chrome 프로필과 녹화 임시 파일이 `os.tmpdir()` 아래 기록되며 로컬 확인 서버는 `127.0.0.1`에만 바인딩됩니다.

### 시작 명령

먼저 selftest로 하드웨어 WebGL2 동작을 확인한 뒤 해상도와 분위기, 목표 시간 예산을 지정해 시작합니다.

```
git clone --depth 1 https://github.com/xikhar/pixelcore
node pixelcore/skills/pixelcore/scripts/selftest.mjs
npx skills add xikhar/pixelcore
```

## 세 줄 요약

- pixelcore는 SKILL.md 지침서 아래 WebGL2 엔진 모듈 146개, 분야별 참고 문서 16개, Node 감독 스크립트 30개를 묶은 16 MB 규모 스킬입니다. 스프라이트 시트를 직접 그리는 대신 도형, 입체 형태, 재질을 코드로 선언하고 광원을 계산한 뒤 팔레트 색상으로 스냅합니다.
- 스킬 절차를 그대로 따라 60분 예산의 강변 수상 마을 플랫포머와 40분 예산의 풍차 6초 루프를 직접 제작했습니다. 플랫포머는 자동 조종 시뮬레이션에서 10초 만에 도착점 랜턴까지 완주했고 루프 영상은 6초 프레임과 0초 프레임이 바이트 단위로 완전히 일치했으나 일부 시각 경고 항목은 마감까지 열려 있었습니다.
- 단발성 일러스트 한 장보다 광원과 깊이감이 일관된 픽셀 장면을 코드로 재현하려는 환경에 적합합니다. 개별 스프라이트 에셋을 뽑아 외부 게임 엔진으로 가져가려는 목적이라면 Aseprite MCP나 전용 이미지 모델이 더 알맞습니다.

일반 코딩 에이전트에 픽셀 아트 게임 제작을 맡기면 대체로 비슷한 화면이 나옵니다. 2D 캔버스에 `fillRect` 호출로 하늘 띠와 갈색 건물 사각형, 노란 창문을 칠한 뒤 반투명 원형 그라디언트로 불빛을 덧입히는 식이라 실행은 되더라도 광원 방향과 전후 깊이감이 없어 평면적으로 보입니다.

공개 사흘 만에 스타 980개를 넘긴 pixelcore는 README 첫 줄부터 스프라이트 시트 배제와 실시간 광원 계산을 내세우며 이 한계를 정면으로 다룹니다. 실제 에이전트가 16 MB 규모의 복합 스킬을 끝까지 수행할 수 있는지, 그리고 스킬 없이 작성한 기본 캔버스 코드와 결과물 차이가 얼마나 나는지 확인하기 위해 직접 스킬 지침을 따라 게임 1편과 루프 애니메이션 1편을 완성했습니다.

## 전용 WebGL2 엔진과 6개 장면 요소로 구성된 내부 구조

단순 텍스트 지침만 담는 일반 스킬과 달리 pixelcore는 실행 도구 비중이 훨씬 큽니다. 에이전트가 `new-project` 스크립트로 엔진 사본을 프로젝트에 복사한 뒤 `main.js`에 장면을 코드로 기술하면 됩니다. 장면 구성 요소는 깊이 평면(PLANE), 외곽 도형(SHAPE), 입체 형태(FORM), 표면 재질(MATERIAL), 광원 연산(LIGHT OPERATOR), 움직임 연산(MOTION OPERATOR) 여섯 가지로 나뉘며 엔진이 이를 바탕으로 albedo, normal, depth, occluder 버퍼를 생성해 조명을 계산하고 최종 출력을 256색 이하 팔레트로 고정합니다.

*[그림] 그림 1. 저장소에 포함된 엔진 제작 루프 두 편의 정지 화면입니다. 출처: pixelcore README (assets/gallery/made-with-engine, MIT).*

공식 README 갤러리를 확인할 때는 폴더 구분을 먼저 봐야 합니다. `assets/gallery` 하위 세 폴더 가운데 `generated/`에 들어 있는 이미지 12장은 외부 이미지 생성 모델(`google/nano-banana-2.1/edit`)로 만든 참고 시안으로 공식 문서 역시 엔진 출력물이 아니라고 밝히고 있습니다. 실제 엔진이 렌더링한 결과물은 `source/`와 `made-with-engine/` 두 폴더뿐이므로 도입 전 기대 수준은 이 두 폴더를 기준으로 삼아야 합니다.

### 컨텍스트 과부하를 막는 경로별 참고서 발췌 읽기

스킬 전체 용량 16 MB 가운데 10 MB가 갤러리 이미지이며 실제 실행 코드는 엔진 3.4 MB와 스크립트 1.3 MB입니다. 동봉된 참고 문서 16개도 합산 879 KB, 10,458줄에 달해 한꺼번에 읽으면 모델 컨텍스트 창을 과도하게 점유하므로 `ref.mjs --route game` 명령이 목표 산출물 유형에 필요한 절만 추려 출력합니다. 실측 결과 게임 경로는 6단계 65.8 KB, 루프는 5단계 61.0 KB, 캐릭터는 39.1 KB로 전체 문서의 약 7%만 읽고 작업을 시작할 수 있었습니다.

*[그림] 그림 2. 클론한 0.2.0 버전(커밋 d6ed15e) 폴더를 du -sh와 wc -l로 집계한 용량 구성 및 SKILL.md가 규정하는 표준 작업 순서입니다.*

SKILL.md가 강제하는 핵심 원칙은 10가지입니다. 아트 픽셀과 내부 버퍼 픽셀을 1대1로 맞추고 스프라이트 시트와 수동 음영 덧칠을 금지하며 모든 표면에 도형, 형태, 재질을 부여하고 평면별 화면 점유 비율로 깊이를 표현합니다. 색상은 램프와 팔레트를 거쳐 256색 이하로 제한하고 고립된 단일 픽셀 비율은 화면의 1% 미만으로 억제하며 발광체를 소수로 제한하고 모든 움직임을 1/60초 틱 단위 정수 픽셀에 맞추어 동일 시드에서 항상 같은 바이트 결과가 나오도록 요구합니다.

### 설치 시 파일 생성 범위와 로컬 포트 격리

공식 설치 명령 대신 호스트 에이전트 전역 설정을 건드리지 않도록 작업 디렉터리 내부에 스킬 폴더를 직접 복사하는 수동 설치 방식을 택했습니다.

```
npx skills add xikhar/pixelcore            # 현재 프로젝트에
npx skills add xikhar/pixelcore -g         # 사용자 전체에
npx skills add xikhar/pixelcore -a claude-code
# 수동: skills/pixelcore/ 폴더를 ~/.claude/skills/pixelcore/ 또는 .agents/skills/pixelcore/로 복사
```

사전 점검 결과 별도 `package.json`이나 외부 npm 의존성, 원격 스크립트 다운로드 코드는 없었으며 엔진 런타임의 네트워크 요청도 로컬 프로젝트 내부 오디오 매니페스트 조회 한 곳뿐이었습니다. 다만 갤러리 10 MB를 포함한 16 MB 스킬 폴더가 복사되고 `new-project` 실행 때마다 프로젝트마다 3.6 MB 엔진 사본이 생성되어 게임, 루프, 캐릭터 세 프로젝트 기준 총 세 벌의 엔진이 만들어졌습니다. 헤드리스 Chrome 프로필과 녹화 임시 파일, selftest 캡처, 시간 예산 타이머 파일도 모두 `os.tmpdir()` 아래 생성되므로 검증 시에는 `TMPDIR` 환경변수를 작업 폴더 내부로 지정해 시스템 임시 경로 오염을 막았습니다.

> **주의: 로컬 확인 서버와 헤드리스 브라우저 동작**
>
> 내장 서버인 `serve.mjs`는 로컬 루프백 주소인 127.0.0.1에만 바인딩되며 게임 8178번, 루프 8446번처럼 프로젝트 경로 해시를 바탕으로 8100~8899 범위 포트를 할당합니다. 초기 안내 문구에 `open http://localhost:8178/` 실행이 적혀 있으나 모든 검증 및 녹화 스크립트가 헤드리스 Chrome(`--headless=new`, 임시 프로필, `--use-mock-keychain`)으로 동작해 화면에 브라우저 창을 띄우지 않고도 전 과정을 마쳤으며 `CHROME` 환경변수로 기존 Playwright 캐시 내 Chromium을 연결했습니다.

## 플랫포머 게임과 6초 풍차 루프 전 과정 제작 실측

실측 환경은 Apple M5 Pro 48GB 맥, Node 22.23.3, ffmpeg 9.0.1이며 외부 에이전트 CLI를 추가 기동하지 않고 Claude Opus 5.5 세션이 직접 SKILL.md 절차를 수행했습니다. 과제는 공식 예시를 응용해 두 가지를 설정했습니다. 첫째는 480×270 해상도의 해 질 녘 강변 수상 마을에서 출발 선착장부터 끝 랜턴까지 이동하는 캐릭터와 단일 HTML 번들을 60분 예산으로 만드는 게임 과제이고, 둘째는 320×180 해상도의 바람 부는 오후 언덕 위 풍차와 흔들리는 풀, 흐르는 구름을 담은 6초 무한 루프 MP4 및 GIF를 40분 예산으로 만드는 과제이며 동일 요구사항의 순수 캔버스 2D 대조군도 함께 작성했습니다.

### 1단계: 수동 복사 및 하드웨어 selftest 통과

스킬을 `work/pixelcore/skillcopy/pixelcore/` 경로에 복사하고 격리된 HOME과 로컬 `TMPDIR`을 지정한 뒤 `selftest.mjs`를 실행하자 15개 점검 항목이 모두 통과했습니다. 하드웨어 가속 WebGL2(ANGLE Metal) 인식 여부와 동일 시각 입력의 출력 바이트 결정성까지 자동으로 검증합니다.

*[그림] 그림 3. node scripts/selftest.mjs 실행 출력이며 로컬 사용자 경로만 ~로 축약했습니다.*

### 2단계: 코드 작성 전 시간 예산 타이머 가동

작업 시작과 동시에 `round.mjs --start --budget 60 --kind game` 명령으로 예산 시계를 먼저 켭니다. 전체 60분 예산이 설정되면 계획 수립 9분 이내, 초안 완성 21~27분, 반복 검토 48분 이내, 최종 녹화 및 인계 48~60분으로 단계별 마감 시각이 고정됩니다.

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

별도 예산을 지정하지 않으면 정지 이미지와 UI는 45분, 루프 영상과 소형 게임은 90분이 기본 배정되며 산출물 유형마다 완료 판정 기준이 명시돼 있어 게임의 경우 요청된 시각 요소가 모두 조명을 받고 자동 조종 캐릭터가 시작점부터 끝점까지 도달해야 합니다.

### 3단계: 자연어 요구사항을 구조화된 평면 및 팔레트 계획으로 변환

먼저 `DECISIONS.md`에 해상도, 주인공 높이 26 px와 얼굴을 기준으로 한 최소 식별 단위, 평면 분할, 160도 석양광과 창문 3개 및 도착 랜턴 보조광으로 이루어진 주광 각도, 색상 팔레트, 제외 범위를 기록합니다. 이어서 36개 도형 배치를 `brief.json`으로 옮기고 `refkit plan --brief`를 실행하면 평면별 명도 대역과 21개 색상 램프, 총 105색 팔레트가 담긴 `plan.json`과 시각 계획 시트가 생성됩니다.

*실행 결과*

```
plan: 480x270 · planes fore 25-41, play 28-96, mid 25-52, far 41-57, sky 63-87 · 36 shapes · 21 ramps, 105 colours
light: key from 160 deg, elevation 38 · haze 20-60 % · 4 lamp(s) · 1 mirror(s) · 8 thing(s) that would move
```

*[그림] 그림 4. refkit plan --sheet가 출력한 도면으로 좌측은 3화면 너비 레벨의 도형 배치와 점선 광원 반경이고 우측은 계획 데이터만으로 조명을 입힌 초기 블록아웃입니다.*

계획 JSON만 생성해도 기본 엔트리인 `assets/pages/game.js`가 하늘 그라데이션 띠와 평면별 거리 안개, 창문 점광원이 켜진 장면을 곧바로 렌더링해 주어 초기 구도 작업이 빠릅니다.

### 4단계: 초안 구현과 4분할 버퍼 디버그 뷰 점검

첫 구현 단계에서 선착장 단절 구간, 수상 가옥 세 채와 기둥, 창문 광원, 수면 반사, 갈대, 주인공 캐릭터를 배치했습니다. `shot.mjs --view final,prelut,albedo,normal,light,occluder` 명령을 실행하면 최종 결과물과 내부 렌더링 버퍼를 나란히 캡처해 입체감이 부족한 원인이 평평한 법선 벡터(normal) 탓인지 광원 도달 범위(light) 탓인지 눈으로 바로 식별할 수 있습니다.

*[그림] 그림 5. 완성된 게임 첫 화면을 shot.mjs의 네 가지 디버그 뷰로 출력한 결과이며 단조로운 재질 색(albedo) 위에 normal과 light 버퍼가 결합돼 입체감이 만들어집니다.*

### 5단계: 정량 지표 기반 검토 라운드와 성급한 진행 차단

이후 작업 시간의 대부분은 `round.mjs` 검토 루프에서 진행됩니다. 실행할 때마다 전체 화면과 주요 부위 확대 크롭 시트를 생성하고 단색 평탄 영역 비율, 명도 분포, 평면별 조명 대비, 동적 타일 비율, 객체 복제율을 수치로 집계한 뒤 최우선 수정 과제와 참조할 문서 절, 잔여 시간을 NEXT 블록에 출력합니다.

*[그림] 그림 6. 게임 8번째 라운드 터미널 출력 발췌본이며 주인공 다리가 배경과 색상 거리 0.12로 겹친다는 경고와 수면 단조로움 지적, 참조 문서 위치(light.md 7절 및 12절)가 제시됩니다.*

특징적인 설계는 에이전트의 형식적인 반복을 막는 강제 게이트입니다. 1차 라운드 직후 35초 만에 재실행하자 이전 시트를 보고 발견한 차이 세 가지를 `--note` 인자로 적지 않았다며 실행을 거부했고 1분 미만의 짧은 간격으로 연속 호출했을 때도 개별 수정마다 라운드를 낭비하지 말라며 차단했습니다.

*[그림] 그림 7. 짧은 간격으로 라운드를 연속 호출한 뒤 21초 만에 네 번째 라운드를 요청했을 때 출력된 거부 메시지입니다.*

특정 지적을 충분히 시도했다고 선언하는 `--done` 플래그 역시 정량 근거를 요구합니다. 주인공 다리 색상을 밝은 톤, 어두운 톤, 청록색으로 세 차례 바꿨으나 색상 거리 지표가 0.12에서 0.07 사이만 오가자 해당 범주 완료 선언을 시도했는데 지표 개선이 확인되지 않았다며 스크립트가 완료 처리를 기각했습니다.

*실행 결과*

```
round: refused: figures is not spent — hero [idle]: legs lost in 100 % of its 5 sample(s) (colour distance 0.07 to what is behind it); … open in r11 and not moved since r02 … A spent lever cites a number that moved or a gap that closed: work it (READ characters.md §0, §0.6), run a round, then --done. When it does not apply to this brief at all: round.mjs --done figures --na "why".
```

에이전트가 임의로 적당히 타협하고 넘어가는 습관을 결정적 스크립트로 제어하는 구성으로 다른 검증 스킬 설계에도 그대로 참고할 만합니다.

*[그림] 그림 8. 동일 첫 화면의 단계별 개선 과정으로 초기 블록아웃, 수면 반사와 갈대 및 새와 구름을 추가한 라운드 4, 보조광과 캐릭터 대비를 조정한 라운드 7, 수면 색감과 창문 혼합색 팔레트를 반영한 최종본 순서입니다.*

게임 과제는 최종 확인용 1회를 포함해 총 16회 라운드를 수행했습니다. 초반에는 원경 언덕과 강둑의 명암 폭 부족을 보완하고 수면 반사와 갈대, 새, 구름 모듈을 추가했으며 중반에는 석양빛 수면과 겹치는 캐릭터 다리 대비를 조정했으나 이 항목은 끝까지 기준치를 넘기지 못했습니다. 가장 큰 시각적 개선은 13번째 라운드에서 나왔습니다. 창문 광원 주변에 명암이 어색하게 교차하는 동심원 띠가 생겼을 때 참조 문서 안내에 따라 외벽 판자 램프와 창문 광원 색상을 단계별로 혼합한 36색을 팔레트에 추가하자 경고가 즉시 해소됐습니다. 물리 광원을 정밀하게 계산하더라도 최종 스냅 대상 팔레트에 중간 혼합색이 빠져 있으면 엉뚱한 인접 색상으로 양자화된다는 원리를 확인한 구간입니다.

*[그림] 그림 9. 첫 번째 가옥 창문 주변 2배 확대 비교입니다. 팔레트에 혼합색이 없던 좌측 라운드 12의 명암 교차 띠가 우측 최종본에서 완화됐으나 외곽 경계의 회색빛 계단은 일부 남았습니다.*

### 6단계: 헤드리스 틱 시뮬레이션을 통한 게임 완주 검증

시각 지표 외에 실제 플레이 가능 여부는 브라우저 없이 Node에서 틱 단위로 물리와 입력을 돌리는 `node-run.mjs`로 검증합니다. 우측 이동 키만 고정 입력하면 첫 발판 틈에서 추락해 시작점으로 복귀하며 자동 조종 데모 모드를 켜면 각 틈 앞에서 점프해 도착점까지 진행합니다. 라운드 3 시점 첫 측정에서는 완주에 게임 시간 12.00초인 720틱이 걸렸고 라운드 6에서 건물 그림자 속 어두운 수면 겹침을 피하려 출발 좌표를 우측으로 조정한 최종판에서는 게임 시간 10.00초인 600틱, 실제 연산 시간 82 ms 만에 도착 랜턴에 닿았습니다.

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

도착점 랜턴은 내장 `createHanger` 모듈에 근접 점등(`proximity`) 조건을 연결한 동적 광원이라 캐릭터가 70 px 안으로 접근하는 순간 불이 켜지며 주변 기둥과 선착장 표면 조도가 실시간으로 함께 올라갑니다.

*[그림] 그림 10. record.mjs --params demo=1 --mode step --game 명령으로 녹화한 자동 완주 영상의 주요 프레임이며 출발, 첫 점프, 세 번째 가옥 통과, 도착 랜턴 점등 장면입니다.*

### 7단계: 6초 풍차 루프 제작과 회전 축 분리 수정

루프 애니메이션 과제에는 시작과 끝의 이음매 일치 검사가 추가됩니다. 6초 주기 루프에서 풍차 날개는 3초당 1회전(전체 2회전), 들풀은 바람장 주기 흔들림, 구름은 6초 주기 이동으로 설계했습니다. 초안 실행 직후 기본 템플릿의 `turn` 회전 연산이 계획 도형 경계 상자 전체를 통째로 돌리는 탓에 날개 영역과 겹쳐 있던 풍차 탑 몸체와 지붕까지 함께 기울어지는 오류를 발견했습니다.

*[그림] 그림 11. 0.4초 시점 프레임 비교로 기본 회전 연산 때문에 탑 몸체까지 기울어진 좌측 초기 오류와 createSprite 및 createPart로 날개만 별도 부품으로 분리해 중심축에서 회전시킨 우측 수정본입니다.*

날개만 최전경 평면으로 옮기는 시도도 해 봤으나 전경 평면은 주광 연산에서 제외되는 구조라 날개가 단색 회색으로 죽어 버렸습니다. 최종적으로 엔진 소스를 확인해 날개를 독립 스프라이트로 정의하고 `createPart` 함수로 각도별 프레임을 사전 생성해 결합하자 탑 왜곡이 사라지고 이음매 검사도 즉시 통과했습니다.

*실행 결과*

```
record: CADENCE OK - 1 region(s) move in held steps of a whole number of frames (6)
record: SEAM OK - t = T is byte-identical to t = 0, so the seam is one more step of the motion
record: --check t=6.000 is byte-identical to t=0.000
```

8번째 라운드에서는 중경 숲 영역의 움직임이 전무하다는 경고를 해결하기 위해 숲 상단 경계를 따라 짧은 풀 다발 모듈을 배치했고 그 결과 2초간 변화가 일어나는 화면 타일 비율이 38%에서 47%로 상승하며 경고가 닫혔습니다.

*[그림] 그림 12. 완성된 6초 루프를 1초 간격으로 추출한 프레임이며 날개 각도와 풀 끝, 구름 그림자가 변한 뒤 6초 시점에 0초 상태와 정확히 맞물립니다.*

최종 영상 추출은 동일 구간을 두 번 연속 렌더링해 180개 프레임 전체가 바이트 단위로 일치하는지 대조하는 `record.mjs --twice` 옵션을 사용했으며 내부 해상도를 4배 확대한 1280×720 MP4(161.6 KB)와 2배 확대한 GIF(192.6 KB)가 생성됐습니다.

*[그림] 그림 13. record.mjs --seconds 6 --gif --twice로 생성한 최종 6초 무한 루프 결과물입니다(640×360 180프레임 애니메이션 PNG 변환).*

*실행 결과*

```
record: --twice OK: all 180 frames byte-identical
record: mp4 -> …/loop/shots/final/loop.mp4 (1280x720, x4 nearest, 161.6 KB, h264 yuv420p, 180 frames)
record: motion cover 49 % of 16x9 screen tiles changed during the clip (13.9 % of px); no static region
record: STILL MASS - mid (11 % of the frame) barely moves: 4.9 % of its px ever change, 0.6 % in the lower-left
record: SEAM CHECK - the seam is among the biggest steps in the clip (p95 2714 px): watch the loop point in the GIF
```

녹화 스크립트는 바이트 일치 통과 후에도 마지막 프레임에서 첫 프레임 전환 시 변하는 픽셀 수(2,720 px)가 클립 내 평균보다 크다며 육안 확인 경고를 띄웠습니다. 확인 결과 날개가 6프레임마다 한 단계씩 끊어 회전하는 설정이라 단계 전환 프레임마다 발생하는 정상 변화량(클립 상위 5% 기준 2,714 px)과 동일한 수준이었으며 중경 숲 평면 자체의 낮은 변화율(4.9%)만 미해결 항목으로 남았습니다.

### 8단계: 캐릭터 다각도 시트와 참조 이미지 계획 역추출 확인

부가 기능 두 가지도 추가로 실행해 확인했습니다. `--kind character` 옵션으로 생성한 캐릭터 프로젝트는 초기 템플릿 실행만으로 정면, 4분의 3 측면, 완전 측면, 후면 뷰와 보행 동작 단계를 한 장의 시트로 그려 내며 신체 각 부위 도형에 실시간 조명을 입힙니다.

*[그림] 그림 14. new-project --kind character 초기 템플릿을 그대로 렌더링한 상단 회전 뷰 및 하단 보행 단계 시트입니다.*

기존 아트워크에서 구조를 뽑아내는 `refkit plan <그림>` 명령에 내장 갤러리 렌더링 이미지 한 장을 입력하자 평면 5개, 도형 28개, 광원 6개, 22색 팔레트로 구성된 `plan.json`이 생성됐습니다. 출력 로그에는 추출된 도형이 실제 객체 단위가 아니라 유사 색상 군집이므로 사람이 직접 합치거나 쪼개야 하며 입체 형태 역시 외곽선 기울기 추정치라는 한계가 명시됩니다.

*[그림] 그림 15. 내장 갤러리의 cave-village-warm-windows 이미지를 refkit plan에 넣어 얻은 원본, 추출 윤곽 및 광원, 블록아웃 비교입니다(원본 출처: pixelcore assets/gallery/source).*

### 9단계: 마감 캡처와 미해결 항목을 숨기지 못하는 인계 규칙

설정된 시간 예산의 80% 시점에 도달하면 검토 스크립트가 마감 캡처 전환을 알립니다. 최종 녹화 후 `round.mjs --handover`를 실행해야만 작업이 공식 종료되며 지정 시각 이전에 조기 종료하려면 `--early "이유"` 사유를 명시해야 합니다. 출력되는 인계 요약 줄에는 총 소요 시간과 미해결 상태로 남은 경고 항목이 빠짐없이 기록됩니다.

게임 과제는 48분 시점에 마감 절차에 들어갔습니다. 직전 15번째 라운드에서 수정했던 수면 형태를 되돌리면서 `plan.json` 수정 시각이 마지막 라운드 기록보다 최신이 되자 `--handover`가 최종 상태로 라운드를 한 번 더 돌리라며 종료를 거부했고 16번째 확인 라운드를 거친 뒤에야 통과했습니다. 이어진 `--strict` 디버그 캡처 4장에서는 콘솔 오류가 0건이었고 13초 390프레임 녹화(1920×1080 MP4 943 KB, 원본 해상도 GIF 2.69 MB) 및 카메라 이동 시 배경 조명 떨림을 검사하는 `rigid.mjs`도 통과했으며 `build-single` 명령이 모듈 148개를 묶어 2.57 MB 단일 HTML 파일을 생성했습니다.

*실행 결과*

```
record: FIGURE OVER THE CLIP - hero [idle]: head lost in 100 % of its 16 sample(s) (colour distance 0.01 to what is behind it)
record: FIGURE OVER THE CLIP - hero [run]: legs lost in 98 % of its 40 sample(s) (4 with under half of its px showing: it takes the colour of what is beside it)
rigid: PASS worst light 0% on sky (move 8,0), max 0.3%; worst changed 0% on sky (move 8,0), max 7%
build-single: OK dist/stilt-village.html 2.57 MB — 148 modules (1.92 MB source), 0 assets (0 B), 1 warning(s)
```

녹화 단계의 정밀 검사는 일반 라운드보다 촘촘한 프레임 표본으로 캐릭터 가시성을 재측정해 정지 상태 캐릭터 머리 영역이 16회 표본 모두 배경 수면과 색상 거리 0.01로 겹친다는 더 엄격한 수치를 기록했습니다. 최종 생성된 두 과제의 공식 인계 요약은 아래와 같습니다.

*실행 결과*

```
Handed over at min 48 of 60 (81 %), CAPTURE NOW. Open: 9 (two-values region river: its light spans 0.31 stops, a lone face: 97 % of its normals point one way, …; plane-shares the near plane holds 3.9 %, 10 to 20 %; lone-px 1.1 %, limit 1 %; sky-built not ticked; own-shadow not ticked; ground-face not ticked; and 3 more).

Handed over at min 32 of 40 (81 %), CAPTURE NOW. Open: 7 (two-values region trees: its light spans 0.32 stops, …; region hill: 68 % of it sits at one light value, …; plane-shares the near plane is one tone, 2 to 3 tones; sky-built not ticked; reads-at-1x not ticked; ground-face not ticked; cadence not ticked; and 1 more).
```

최종적으로 게임은 9개, 루프는 7개 검사 항목이 열린 채 인계됐습니다. 수면 단조로움, 전경 평면 비중 부족, 미확인 시각 점검표 등 해결하지 못한 내역이 인계 문자열에 그대로 박히므로 에이전트가 결함을 숨기고 완벽히 끝났다고 허위 보고할 수 없는 구조입니다.

### 스킬 미사용 순수 캔버스 2D 구현본과의 비교

효과를 객관적으로 대조하기 위해 동일한 두 요구사항을 pixelcore 없이 단일 파일 순수 캔버스 2D 코드(게임 139줄, 루프 83줄)로도 작성했습니다. 하늘 색상 띠, 직사각형 가옥과 가로선 판자, 반투명 원형 그라디언트 창문 빛, 이동하는 반투명 수면 선으로 구성했으며 pixelcore 문서를 읽은 직후 작성해 완전한 맹검 대조군은 아니나 시각적 차이는 분명했습니다.

*[그림] 그림 16. 동일 요구사항으로 제작한 게임 첫 화면 비교로 상단이 pixelcore 엔진 결과물, 하단이 순수 캔버스 2D 결과물입니다.*

*[그림] 그림 17. 동일 요구사항의 풍차 루프 0.4초 시점 프레임 비교로 좌측이 pixelcore, 우측이 순수 캔버스 2D입니다.*

기본 동작 자체는 순수 캔버스 판도 정상 수행하며 데모 모드 13초 시점에 끝 랜턴에 닿고 풍차 날개도 6초 주기로 회전합니다. 첫인상의 깔끔함과 캐릭터 식별성은 오히려 단순 도형으로 그린 캔버스 2D 판이 나았습니다. 결정적인 차이는 조명의 물리적 일관성과 수면 반사였습니다. 캔버스 2D 판의 창문 불빛은 건물 앞에 덧칠한 반투명 원이라 판자 경계나 기둥과 무관하게 퍼지고 수면 반사도 없는 반면 pixelcore 판은 실제 점광원 연산으로 판자 면이 밝아지고 수면에 기둥과 하늘이 반사됩니다. 대신 창문 외곽의 색상 양자화 계단이 거칠고 캐릭터가 어두운 수면과 겹치는 약점이 동반됐습니다.

양쪽 최종 프레임을 동일한 `look.mjs` 정량 검사기로 측정하자 기준 범위를 벗어난 항목 수는 캔버스 2D 판이 게임과 루프 모두 10개 중 5개였던 데 비해 pixelcore 판은 양쪽 모두 3개로 줄었습니다. 가장 큰 격차는 색상 통제력으로, 그라디언트와 알파 블렌딩 때문에 709색과 1,035색으로 불어난 캔버스 2D 판과 달리 pixelcore 판은 팔레트 스냅으로 105색과 71색을 엄격히 지켰고 고립 픽셀 비율도 3.15% 및 6.92%에서 1.12% 및 1.37%로 낮아졌습니다. 다만 넓은 석양 하늘과 언덕 면 때문에 평탄 면적 비율과 국소 대비 항목은 양쪽 모두 일반 기준치를 벗어났습니다.

*[그림] 그림 18. 두 구현본의 최종 프레임을 동일 look.mjs 지표로 비교한 표이며 2배 크기로 그린 기준선 화면은 최근접 보간으로 원본 해상도에 맞춰 측정했습니다.*

## 유사 픽셀 아트 및 게임 제작 에이전트 도구와의 비교

에이전트로 픽셀 아트나 2D 게임을 다루는 주요 오픈소스 및 서비스들과 지향점을 비교했습니다. 스타 수와 최근 커밋일은 2026-12-07 GitHub API 조회 기준이며 pixelcore 외 도구는 공식 문서 기준으로 정리했습니다.

*[그림] 그림 19. 에이전트 기반 픽셀 아트 제작 접근법 비교이며 pixelcore와 캔버스 2D 기준선만 직접 실행했습니다.*

**Aseprite MCP 서버 계열**인 MIT 라이선스 Python 프로젝트로 스타 1,131개를 기록한 [diivi/aseprite-mcp](https://github.com/diivi/aseprite-mcp)는 에이전트가 상용 픽셀 편집기인 Aseprite를 원격 제어해 캔버스 생성, 드로잉, 레이어, 애니메이션, 타일맵, 내보내기 등 18개 분류 123개 도구를 호출하게 합니다. 별도 Aseprite 설치가 필요하고 산출물이 타 엔진에 넣을 표준 이미지 에셋이라는 점에서 pixelcore와 정반대 위치에 있으며 동종 도구인 스타 167개 Go 기반 [willibrandon/pixel-mcp](https://github.com/willibrandon/pixel-mcp)는 2025-10-18 이후 갱신이 멈춘 상태입니다.

**PixelLab MCP**는 픽셀 아트 특화 이미지 생성 모델을 MCP로 연결해 텍스트 설명이나 참조 이미지로부터 4방향 및 8방향 캐릭터 시트와 동작 애니메이션을 빠르게 생성합니다. 일부 기능에 유료 구독과 API 키가 필요해 문서로만 확인했으며 개별 에셋 생성 속도는 빠르나 장면 전체의 3차원 조명과 깊이를 계산하지는 않습니다. 앞서 살핀 pixelcore 갤러리 내 `generated/` 폴더가 바로 이와 같은 이미지 생성 모델 방식의 산출물입니다.

**범용 게임 제작 스킬**인 [game-creator](https://github.com/PlayableIntelligence/game-creator)(스타 399, Phaser 2D 및 Three.js 3D용 플러그인) 등은 기존 상용 및 오픈소스 게임 엔진의 씬 구성, 물리 연산, 입력 처리 코드를 짜는 법을 안내하며 그래픽은 외부 에셋 파일을 불러오는 구조를 전제합니다. 반면 pixelcore는 렌더링 엔진 자체가 내장돼 있고 모든 그래픽이 코드에서 합성되므로 기존 Phaser 프로젝트의 스프라이트만 교체하려는 용도에는 맞지 않습니다.

요컨대 pixelcore는 개별 그림 파일을 그리는 도구가 아니라 실시간 조명 픽셀 엔진과 작성 교본, 정량 감독 스크립트를 하나로 묶은 자체 완결형 제작 하니스에 해당합니다.

## 장단점 및 사용 전 주의사항

### 장점

- 구조화된 계획 JSON만 작성해도 초기 블록아웃 화면에 하늘 그라데이션, 거리 안개, 점광원이 즉시 반영되어 초반 구도가 안정적입니다.
- albedo, normal, light, occluder 4분할 디버그 뷰로 입체감 부족 원인을 추측 대신 렌더링 버퍼 단위로 정확히 진단할 수 있습니다.
- 관찰 메모 없는 재호출 차단, 지표 개선 없는 `--done` 거부, 캡처 전 종료 차단 장치가 에이전트의 성급한 마무리 습관을 실질적으로 제어합니다.
- 동일 시드와 시각 입력에서 바이트 단위의 완전한 결정성을 보장해 무한 루프 이음매와 렌더링 회귀를 수치로 검증할 수 있습니다.
- 외부 npm 패키지 의존성과 원격 네트워크 통신이 전혀 없으며 로컬 서버도 127.0.0.1 루프백 주소에만 열립니다.

### 한계와 아쉬운 점

- 스킬 용량이 16 MB이고 프로젝트 생성마다 3.6 MB 엔진 코드가 중복 복사되며 발췌된 참고 문서도 약 60 KB 분량이라 소형 모델이나 단발 작업에는 무겁습니다.
- 기본 템플릿 동작이 의도와 어긋날 때 수정하려면 풍차 날개 분리 사례처럼 내장 엔진 모듈의 세부 API를 직접 읽고 파악해야 합니다.
- 정량 기준이 까다로워 캐릭터 다리 명도 대비나 수면 단조로움, 주광이 닿지 않는 최전경 평면의 톤 확장처럼 반복 수정에도 닫기 어려운 경고가 남습니다.
- 산출물이 전용 WebGL2 엔진에 종속되어 단일 HTML 번들 배포는 간편하지만 스프라이트 에셋만 따로 추출해 외부 엔진으로 옮기기는 어렵습니다.
- 공개 사흘 차인 초기 0.2.0 버전으로 공식 문서상 Node 22 미검증 안내가 적혀 있으나 실측한 Node 22.23.3 환경에서는 전 과정이 오류 없이 동작했습니다.

> **주의: 공식 갤러리 열람 시 주의점**
>
> README 갤러리의 `generated/` 폴더 이미지 12장은 외부 이미지 생성 모델 산출물이며 실제 엔진 렌더링이 아닙니다. 엔진의 실제 표현 범위는 `source/`와 `made-with-engine/` 폴더 기준으로 판단해야 합니다.

## 실무 활용 방안

### 서버 없이 공유하는 단일 HTML 미니게임 프로토타입 제작

직접 실행해 검증한 활용법입니다. 60분 시간 예산으로 강변 플랫포머를 구현한 뒤 `build-single` 명령으로 2.57 MB 단일 HTML 파일을 추출해 별도 웹 서버 없이 브라우저에서 즉시 실행할 수 있으므로 게임 잼이나 초기 기획 시연에 적합합니다.

### 404 안내나 프로모션 페이지에 삽입할 무결점 루프 영상 제작

직접 실행해 검증한 활용법입니다. 시작과 끝 프레임이 바이트 단위로 일치하는 6초 풍차 루프를 MP4와 GIF로 출력해 반복 재생 시 끊김이 전혀 없으므로 서비스 빈 화면이나 이벤트 페이지의 배경 애니메이션 제작에 유용합니다.

### 초기 캐릭터 비율과 다각도 보행 시트 빠른 시안화

일부 확인한 활용법입니다. 캐릭터 전용 템플릿의 첫 실행만으로 4방향 회전 뷰와 보행 단계가 한 장의 시트로 렌더링되어 초기 아트워크 비율과 조명 반응을 팀원들과 빠르게 맞출 때 활용할 수 있습니다.

### 기존 게임 스크린샷의 평면 및 조명 팔레트 구조 역추출

일부 확인한 활용법입니다. 보유 중인 아트워크나 스크린샷을 `refkit plan`에 입력해 평면 구성과 광원 위치, 색상 램프 계획을 JSON으로 뽑아내는 단계까지 확인했으며 동일 화풍의 신규 스테이지 확장 작업의 출발점으로 쓸 수 있습니다.

### 정량 게이트 기반의 감독형 에이전트 스킬 설계 참고

아이디어 단계의 활용법입니다. 단계별 시간 예산 강제, 이전 결과와의 차이 3줄 기록 요구, 지표 변화 없는 완료 선언 거부 메커니즘은 프런트엔드 시안 대조나 자동 코드 리뷰 스킬의 품질 통제 장치로 그대로 이식할 만합니다.

## 결론 및 시작 안내

pixelcore는 에이전트가 픽셀 그림을 감각에 의존해 덧칠하는 대신 코드로 구조물을 세우고 정량 검사를 거치게 만드는 엔지니어링 중심 스킬입니다. 제한 시간 안에 광원과 수면 반사가 맞물린 완주 가능한 게임과 바이트 일치 루프를 안정적으로 뽑아냈으나 단순 시인성 면에서는 기본 캔버스 코드보다 거친 양자화 계단이 남고 전용 엔진 학습 부담도 따릅니다. 광원 일관성과 결정적 재현이 중요한 독립 웹 장면 제작에 권장하며 외부 엔진용 스프라이트 추출이 목적이라면 Aseprite MCP 계열을 선택하기 바랍니다.

도입 전 내장 selftest 스크립트로 로컬 WebGL2 가속 동작부터 확인한 뒤 원하는 해상도와 분위기, 목표 시간 예산을 에이전트에 지정해 시작하면 됩니다.

```
git clone --depth 1 https://github.com/xikhar/pixelcore
node pixelcore/skills/pixelcore/scripts/selftest.mjs
npx skills add xikhar/pixelcore            # 현재 프로젝트에 설치
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Node 22.23.3, ffmpeg 9.0.1, Chrome for Testing(Playwright 캐시 내 Chromium), 실행 모델 Claude Opus 5.5 |
| 설치 및 실행 소요 시간 | 수동 복사 및 selftest 완료 1분 이내. 플랫포머 과제는 60분 예산 중 총 16라운드를 거쳐 48분 시점에 캡처 및 인계했고, 풍차 루프 과제는 40분 예산 중 총 11라운드를 거쳐 32분 시점에 캡처 및 인계 |
| 라이선스 및 스타 | MIT, 스타 983개, 포크 95개(2026-12-07 기준) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/pixelcore` (16 MB) |
| 폴더 밖에 남은 파일 | 없음. `TMPDIR`을 작업 폴더 내부로 지정하고 격리된 빈 HOME으로 실행해 종료 후 가짜 HOME 점유량 0 B 및 시스템 임시 폴더 내 `pixelcore-*` 잔여 파일 없음 확인 |
| 작업 폴더 내 생성물 | game, loop, character 세 프로젝트 폴더별 엔진 사본 각 3.6 MB 및 라운드 검토 시트와 녹화 산출물 |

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
