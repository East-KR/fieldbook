---
name: 2026-12-04-antfu-skills
description: "원문 글: Anthony Fu의 스킬, 따질 건 문서 시점. antfu/skills는 Vue·Vite·Vitest 생태계 메인테이너 Anthony Fu의 스킬 레포예요. 공식 문서를 에이전트에게 읽혀 뽑아낸 프레임워크 스킬 9개와 그가 손으로 쓴 작업 스킬 6개가 들어 있어요."
metadata:
  type: "article"
  title: "Anthony Fu의 스킬, 따질 건 문서 시점"
  date: "2026-12-04"
  repo: "antfu/skills"
  tags: ["AI×FE", "에이전트 스킬", "테스트", "Vue"]
  reading_minutes: 21
  byline: "github.com/antfu/skills 읽는 데 21분 커밋 0ecc25a (2026-11-27)"
  human_page: "../../site/2026-12-04-antfu-skills.html"
---

# Anthony Fu의 스킬, 따질 건 문서 시점

antfu/skills는 Vue·Vite·Vitest 생태계 메인테이너 Anthony Fu의 스킬 레포예요. 공식 문서를 에이전트에게 읽혀 뽑아낸 프레임워크 스킬 9개와 그가 손으로 쓴 작업 스킬 6개가 들어 있어요.

## 요약

antfu/skills는 Anthony Fu가 공식 문서를 에이전트에게 요약시킨 프레임워크 스킬 9개와 손으로 쓴 작업 스킬 6개를 모은 레포예요. 예제 프로젝트에 15개를 넣고 하위 세션으로 테스트 작성 A/B와 의존성 올리기를 한 번씩 돌려 봤어요.

**판정: 골라 넣으면 쓸 만해요** 최신 메이저로 옮겨 가는 Vue·Vite 프로젝트라면 vite·vitest와 antfu-upgrade-deps 정도만 골라 넣어 보세요. 흔한 테스트 작성에서는 스킬 유무 차이가 없었고, Nuxt 4·VitePress 1 프로젝트에는 nuxt·vitepress 스킬을 넣지 않는 편이 나아요.

### 생성 스킬은 이렇게 만들어져요

1. **원본 문서를 받아요**: `meta.ts`에 프로젝트를 적으면 `scripts/cli.ts init`이 문서 저장소를 `sources/`에 받아요.
2. **에이전트가 요약해요**: `AGENTS.md` 지침대로 docs를 읽고, 이미 아는 내용은 빼고 참조 파일을 써요.
3. **기준을 적어 둬요**: SKILL.md 첫머리에 기준 버전을, `GENERATION.md`에 문서 커밋 SHA와 날짜를 남겨요.
4. **다시 돌려야 갱신돼요**: 사람이 에이전트를 다시 돌릴 때만 바뀌고, `check`는 스킬이 오래됐는지 알려 주지 않아요.

### Vue·Vite 쪽 공식 스킬이 궁금했어요

이번 묶음의 주제는 "프레임워크 공식 스킬"이에요. React 쪽은 Vercel과 shadcn 글에서 다뤘으니 이번엔 Vue·Vite 쪽을 봤어요. Anthony Fu는 Vite, Vitest, Vue, Nuxt, UnoCSS 같은 프로젝트를 만들거나 관리하는 사람이거든요.

궁금한 건 세 가지였어요. "공식 문서에서 만들었다"는 스킬이 실제로 어떻게 만들어지고 얼마나 자주 갱신될까요? 그 스킬을 넣으면 에이전트가 쓰는 테스트가 정말 달라질까요? 그리고 버전을 일부러 고정해 둔 프로젝트에서 의존성 올리기 스킬은 어떻게 움직일까요?

- 6,114 개: 레포의 별 (2026-12-04 기준)
- 398.1K: skills.sh에 잡힌 레포 전체 설치 수
- 50.6K: 그중 가장 많은 vitest 스킬

### 스킬 15개는 두 갈래예요

레포는 `skills/` 아래 폴더 15개가 전부이고 파일로 치면 158개, 1.1MB예요. README는 이 레포를 "proof-of-concept"라고 소개하면서 충분히 시험해 보지 않았다고 적어 뒀더라고요.

생성 스킬은 SKILL.md가 목차 표이고 `references/`에 주제 하나당 파일 하나가 들어 있어요. vitest라면 참조 19개, 110KB죠. 함께 오는 실행 파일은 antfu-create-pr의 업로드 스크립트 하나뿐이에요. 훅도 설치 스크립트도 텔레메트리도 없고요.

**문서에서 만든 스킬 9개**

- vue, nuxt, vite, vitest, pnpm, unocss, pinia, nitro, vitepress
- 공식 문서 저장소를 에이전트가 요약했어요
- 첫머리에 기준 버전과 만든 날짜를 적어요

**손으로 쓴 스킬 6개**

- antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps
- Anthony Fu의 프로젝트 관례와 작업 절차예요
- antfu-upgrade-deps는 2026-11-27에 더해졌어요

### 스킬이 가리키는 버전은 npm 안정판과 달랐어요

생성 도구가 위 흐름대로 도는지는 레포에서 직접 확인했어요. vitest 문서 저장소 하나만 받아 `check`를 돌리니 "up to date"가 나왔는데 이건 스킬이 최신이라는 뜻이 아니에요. 받아 둔 문서 저장소가 원격보다 뒤처졌는지만 세거든요. 스킬을 만든 SHA와 직접 비교하니 2026-10-23 뒤로 문서가 48커밋, 73파일 바뀌어 있었어요. 스킬에는 `vi.useFakeRandom`도 `--replay-seed`도 한 번도 나오지 않고요.

설치 쪽은 `skills-lock.json`에 레포 커밋과 내용 해시가 적혀 고정돼요. 다만 스킬 내용이 어느 버전의 도구를 설명하는지는 따로 봐야 하죠. 문서의 기본 브랜치에서 만들다 보니 nuxt 스킬은 npm에 아직 없는 Nuxt 5가 기준이에요. Nuxt 4 프로젝트에서 이 스킬을 읽은 에이전트라면 아직 나오지 않은 메이저의 기본값을 따를 수 있어요.

**스킬의 기준**

- nuxt: 5.0.0-0
- vitepress: 2.0.0-alpha
- vitest: 5.1.0-beta.1 (2026-10-23 생성)

**npm에서 본 버전**

- nuxt: latest 4.7.1, 5.x는 없음
- vitepress: latest 1.6.4
- vitest: 실험에 설치된 건 5.1.2

문서에서 자동으로 만든 내용이라고 늘 맞는 것도 아니에요. 2026-11-11에 합쳐진 PR #49는 외부 기여자가 nuxt 스킬의 틀린 예제를 바로잡은 거였어요.

### vitest 스킬을 줘도 테스트는 쌍둥이처럼 닮았어요

예제는 다른 스킬 글과 같은 주문 조회 화면 order-admin이에요. 여기에 15개를 프로젝트 범위로 넣었는데 2.4초 걸렸어요. 그다음 같은 모델의 하위 세션 둘에 똑같이 기간 필터 테스트를 맡겼죠. 실제 Claude Code 런타임이 아닌 흉내이고 모두 한 번씩만 돌렸어요.

스킬 목록을 받은 a는 15개 중 vitest 하나만 골라 읽었어요. 결과는 b와 거의 같았어요. 둘 다 jsdom에서 화면을 렌더했고 데이터는 `vi.mock`으로 바꿨는데 연말·월말 경계 날짜를 일부러 넣은 것까지 같더라고요. 설치한 패키지 네 개와 버전도 같았고요.

*[그림] 스킬 목록을 준 세션(a)이 남긴 최종 테스트 9개를 다시 돌린 출력이에요.*

**a: 스킬 15개 목록**

- vitest 스킬 문서 18,765바이트를 읽음
- 테스트 8 → 9개, 돌연변이 9개 모두 잡음
- `describe`, `test`, `test.each`, `vi.mock`
- 117.9초 · 도구 14회 · 71,252토큰

**b: 스킬 없음**

- 스킬은 읽지 않음
- 테스트 10 → 11개, 돌연변이 9개 모두 잡음
- `describe`, `it`, `it.each`, `vi.mock`, `within`
- 108.2초 · 도구 11회 · 58,734토큰

스킬이 시킨 것 가운데 결과에 드러난 건 없었어요. 스킬은 `.each`보다 `test.for`를 권하는데 a는 쓰지 않았거든요. jsdom 환경 하나만 켜면 되는 과제라 모델이 이미 아는 범위였던 셈이죠.

그래서 스킬의 v5 설명을 실제 vitest 5.1.2와 따로 맞춰 봤어요. `clearMocks` 기본값, `poolOptions` 제거 같은 변경 목록이 모두 맞았어요. 예전 Vitest를 기억하는 모델을 바로잡아 줄 내용인데 이번 과제에는 필요가 없었을 뿐이에요.

### antfu-upgrade-deps는 고정 버전을 지키면서 올렸어요

세 번째 세션에는 "최신 버전으로" 올려 달라는 한 문장만 줬어요. 예제의 의존성은 모두 `^` 없이 고정돼 있어서 taze는 기본값으로 아무것도 올리지 않아요. 고정 버전까지 보려면 `-l`을 줘야 하죠.

세션은 5,481바이트짜리 SKILL.md 하나만 읽고 절차를 거의 그대로 밟았어요. 요청을 고정 버전까지 올리라는 뜻으로 읽고 `-l -w`로 썼는데 `"vite": "8.4.1"`처럼 고정 방식은 그대로 뒀어요. 일부러 고정한 거라면 되돌리겠다는 말도 답장에 적었고요.

*[그림] 원본 복사본에서 taze 21.3.0을 기본값과 -l로 돌린 실제 출력이에요. 쓰기는 하지 않았어요.*

major가 없는데도 CHANGELOG를 읽었고 `npm dedupe` 뒤 잠금 파일에 새로 들어온 패키지도 살폈어요. 올리기 전후 빌드도 비교해서 JS가 222.06 kB에서 221.54 kB로 줄었다고 보고했죠. 브랜치와 PR 단계는 세션 규칙의 git 금지 때문에 건너뛰었다고 밝혔어요.

스킬 없는 세션과는 비교하지 않았으니 이 꼼꼼함이 스킬 덕인지는 단정할 수 없어요. 다만 세션이 밟은 단계는 SKILL.md의 단계와 이름까지 일치했어요.

### 알게 된 것

생성 스킬은 "공식 문서를 그 시점에 에이전트가 요약한 사본"이에요. 기준 버전과 커밋이 적혀 있다는 좋은 점도, 안정판과 어긋나고 사람이 다시 돌려야 갱신된다는 약한 점도 같은 데서 나와요.

모델이 이미 아는 일에는 스킬의 값이 잘 보이지 않았어요. 반대로 스킬을 들일 때 SKILL.md 첫머리의 "based on" 줄을 내 `package.json`과 맞춰 보는 데는 몇 분이면 충분해요. 이번 nuxt·vitepress 어긋남도 그렇게 찾았거든요.

- +21% 토큰: 스킬을 읽느라 더 든 값 (1회)
- 48 커밋: vitest 스킬을 만든 뒤 바뀐 문서, 스킬엔 아직 없음
- 147.8 초: antfu-upgrade-deps로 의존성 올리기 (1회)

### 써 보니

**된 것**

- 생성 스킬마다 기준 버전·만든 날·원본 커밋이 적혀 있어요
- vitest 스킬의 v5 변경 설명은 실제 5.1.2와 모두 맞았어요
- upgrade-deps는 고정 방식을 지킨 채 vite 8.4.1로 올리고 빌드까지 비교했어요
- 15개 모두 Markdown이라 `--skill`로 골라 넣기 쉬워요

**안 된 것 · 아쉬운 것**

- 흔한 테스트 과제에서는 스킬이 결과를 바꾸지 못했어요
- nuxt는 미출시 Nuxt 5, vitepress는 2.0 알파가 기준이에요
- upgrade-deps의 꼼꼼함이 스킬 덕인지는 비교하지 않았어요
- README 표(8개)와 `meta.ts`(9개)처럼 문서끼리 어긋나요

### 어디에 써먹을 수 있을까

- **메이저 버전을 넘어가는 Vite·Vitest 프로젝트를 옮길 때** [아이디어]: vite·vitest 스킬을 넣으면 에이전트가 예전 설정 키를 쓰는 일이 줄 거예요. 기본 설정만 쓴 이번 과제에서는 차이가 없었어요.
- **버전을 고정한 프로젝트의 의존성을 올릴 때** [해 봤어요]: `antfu-upgrade-deps`는 고정 버전을 존중하고 changelog와 빌드 결과로 올린 근거를 남겼어요. PR 단계는 팀 규칙에 맞춰 바꿔야 해요.
- **스킬을 들이기 전에 기준 버전을 대조할 때** [해 봤어요]: SKILL.md 첫머리의 "based on" 줄을 `package.json`, npm latest와 맞춰 보면 몇 분이면 돼요. 버전이 안 맞는 스킬은 빼는 편이 나아요.
- **우리 팀용 생성 스킬을 만들 때** [아이디어]: 레포 구조가 템플릿으로 쓰이게 짜여 있어서 `meta.ts`에 문서 저장소를 넣으면 돼요. 생성된 예제가 틀릴 수 있어서 사람이 리뷰해야 해요.

### 설치 전에 알아 둘 것

- [중간] antfu-create-pr는 브랜치를 푸시하고 PR을 열며, 본문에 "User prompts"를 넣으라고 해요. 업로드 스크립트는 `gh auth token`을 써요.
- [낮음] antfu-upgrade-deps는 버전을 고정하지 않은 `npx taze@latest`를 실행해요.
- [낮음] `npx skills add`는 기본으로 skills.sh에 사용 기록을 보내요. `DISABLE_TELEMETRY=1`이나 `DO_NOT_TRACK=1`을 붙이세요.

### 바로 시작하려면

필요한 스킬만 골라 넣고, 첫머리의 기준 버전을 내 버전과 맞춰 보세요.

```
npx skills add antfu/skills --skill vitest --skill antfu-upgrade-deps
head -25 .claude/skills/vitest/SKILL.md   # "based on" 줄과 내 버전 비교
```

## 세 줄 요약

- 스킬 15개는 두 갈래로 나뉘어요. vue, nuxt, vite, vitest, pnpm, unocss, pinia, nitro, vitepress 9개는 각 프로젝트의 공식 문서 저장소를 에이전트가 요약한 것으로, 그때의 문서 커밋을 GENERATION.md에 적어 둬요. 나머지 antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps 6개는 Anthony Fu가 손으로 쓴 작업 절차인데, 훅도 설치 스크립트도 텔레메트리도 없어요.
- 같은 주문 화면에 "Vitest로 기간 필터 테스트를 붙여 달라"고 맡겨 봤더니 스킬 목록을 준 세션과 안 준 세션의 결과가 거의 같았어요. 둘 다 jsdom과 Testing Library로 화면을 렌더하고 데이터는 vi.mock으로 바꿨는데, 제가 준비한 돌연변이 9개도 두 세션이 9개 다 잡았어요. 차이라면 스킬 쪽이 스킬 문서 18.8KB를 더 읽느라 토큰이 21% 더 든 정도예요. antfu-upgrade-deps는 버전이 고정된 예제에서 "올릴 게 없다"는 기본 결과에 멈추지 않고 changelog를 읽은 뒤, 고정 방식을 지킨 채 vite 8.4.1로 올리고 빌드 결과까지 비교했어요.
- 스킬은 문서의 main 브랜치 기준이라 npm 안정판과 어긋날 수 있어요. nuxt 스킬은 npm에 아직 없는 Nuxt 5(5.0.0-0)가, vitepress 스킬은 npm latest 1.6.4보다 앞선 2.0.0-alpha가 기준이에요. vitest 스킬의 v5 설명은 실제 5.1.2와 맞았지만 만든 뒤 바뀐 vitest 문서 48커밋은 아직 들어가지 않았어요. Vue·Vite 생태계에서 최신 메이저로 옮겨 가는 중이라면 쓸 만해요. 안정판에 머무는 프로젝트라면 스킬이 가리키는 버전부터 확인하세요.

이번 묶음의 주제는 "프레임워크 공식 스킬"이에요. React 쪽은 Vercel과 shadcn 글에서 다뤘으니 이번엔 Vue·Vite 쪽을 봤어요. Anthony Fu는 Vite, Vitest, Vue, Nuxt, UnoCSS 같은 프로젝트를 만들거나 관리하는 사람인데, antfu/skills는 2026-12-04 기준으로 별이 6,114개예요. skills.sh에 잡힌 이 레포 스킬 전체 설치 수는 398.1K이고 그중 vitest가 50.6K로 가장 많아요.

궁금한 게 세 가지 있었어요. "공식 문서에서 만들었다"는 스킬이 실제로 어디서 어떻게 만들어지고 얼마나 자주 갱신되는지가 하나예요. 그 스킬을 넣으면 에이전트가 쓰는 테스트가 정말 달라지는지도 보고 싶었어요. Vite 프로젝트에 Vitest 테스트를 붙이는 건 FE에서 아주 흔한 일이거든요. 셋째는 손으로 쓴 작업 스킬 중 의존성 올리기(antfu-upgrade-deps)가 어떻게 일하는지예요. 현대화 작업에서는 의존성 버전을 일부러 고정해 두는 일이 많은데, 그런 프로젝트에서 이 스킬이 어떻게 움직이는지 보고 싶었어요.

## 스킬 15개, 두 갈래

레포는 `skills/` 아래 폴더 15개가 전부예요. 파일로 치면 158개, 1.1MB예요. README는 이 레포를 "proof-of-concept"라고 소개하면서 "스킬이 실제로 얼마나 잘 동작하는지 충분히 시험해 보지 않았다"고 적어 뒀어요. 그런데 README의 생성 스킬 표에는 nitro가 빠진 8개만 있어요. 생성 목록인 `meta.ts`에는 nitro까지 9개가 들어 있는데 말이죠.

| 갈래 | 스킬 | 무엇을 시키나 |
| --- | --- | --- |
| 문서에서 생성 (9) | vue, nuxt, pinia, vite, vitepress, vitest, unocss, pnpm, nitro | SKILL.md는 목차 표이고 `references/`에 주제 하나당 파일 하나(core-, features-, advanced-, best-practices- 접두사). 예를 들어 vitest는 참조 19개, 110KB. SKILL.md 첫머리에 "The skill is based on Vitest 5.1.0-beta.1, generated at 2026-10-23."처럼 기준 버전과 날짜를 적어요. |
| 손으로 쓴 것 (6) | antfu | Anthony Fu의 프로젝트 관례. 파일은 한 가지 책임만, 타입은 `types.ts`로, 자동 import 끄기, 경로 별칭 새로 만들지 않기, Vitest는 `describe`/`it`(test 말고), ESLint는 `@antfu/eslint-config`에 `antislop: true`, 커밋 전 `nr ci` |
|  | antfu-create-pr | Conventional Commits 제목, 근거 중심 본문, UI 변경이면 전후 스크린샷을 `gh --attach`로. PR을 연 뒤 충돌·CI 실패를 최대 3번까지 고쳐 초록불로 만들라고 해요 |
|  | antfu-issue-triage | 현재 레포의 열린 이슈·PR에서 이미 고쳐진 것, 중복, 스팸을 찾아 표로 보여 주고 승인받은 줄만 실행. 댓글 끝에 "🤖 \*Automated by an agent.\*" |
|  | antfu-query | 계획을 질문 도구로 끝까지 캐묻기. Matt Pocock의 grilling을 고친 것 |
|  | antfu-simplify | 현재 diff의 조각을 하나씩 빼 보는 "ablation study"로 꼭 필요한 것만 남기기 |
|  | antfu-upgrade-deps | taze로 의존성을 올리고 메이저는 changelog를 읽어 이전 작업을 해요. 사용자에게 보이는 깨짐은 먼저 묻고 dedupe·검사 뒤 PR까지(2026-11-27 추가) |

스킬과 함께 오는 실행 파일은 하나뿐이에요. antfu-create-pr의 `scripts/upload-github-attachment.sh`인데, `gh pr create --attach`가 없는 오래된 gh를 위한 대안이에요. `GH_TOKEN`·`GITHUB_TOKEN`이나 `gh auth token`으로 토큰을 얻은 다음 파일을 `https://uploads.github.com/user-attachments/assets`로 올려요. 스크립트 주석에는 "Undocumented endpoint, observed from the web UI upload flow"라고 적혀 있어요. 토큰을 출력하지는 않아요.

## 스킬 내용은 어디서 오나

생성 스킬 9개는 사람이 손으로 쓴 게 아니에요. 순서는 이래요. `meta.ts`에 프로젝트 이름과 GitHub 주소를 적으면 `scripts/cli.ts init`이 그 저장소를 `sources/`에 받아요. 받을 때는 `git clone --filter=blob:none`을 쓰고, 이 폴더는 git에서 빼 뒀어요. 그다음 에이전트에게 "Generate skills for <project>"라고 시키면 에이전트가 루트 `AGENTS.md`의 지침대로 `sources/<project>/docs/`를 읽고 참조 파일을 써요. 지침은 "에이전트가 이미 잘 아는 내용, 설치·시작 안내는 빼라"와 "문서를 그대로 옮기지 말고 LLM이 쓰기 좋게 다시 써라"예요. 여기에 프로젝트마다 `instructions/<project>.md`로 취향을 몇 줄 더 얹는데, vitest는 아래 세 줄이 전부예요.

*실행 결과*

```
- Prefer using TypeScript over JavaScript.
- Use `vi.mock` for mocking modules.
- Use `expect.soft` for non-critical assertions that shouldn't stop the test.
```

스킬을 다 만들면 `GENERATION.md`에 문서 저장소의 커밋 SHA와 날짜를 적어요. 갱신할 때는 `git diff <그 SHA>..HEAD -- docs/`로 바뀐 문서를 보고 에이전트가 해당 참조만 고치게 해요. 실제 갱신 기록도 이 흐름을 따라요. 2026-09-28에 아홉 개를 한꺼번에 다시 맞춘 PR #40은 antfubot 계정이 올렸는데, 본문 끝에 "This PR was created with the help of an agent."라는 문장이 붙어 있더라고요. 레포 커밋 85개 중 63개가 Anthony Fu, 11개가 Anthony Bot 몫이에요.

사람이 고친 흔적도 있어요. 2026-11-11에 합쳐진 PR #49는 외부 기여자가 nuxt 스킬의 예제를 바로잡은 거예요. PR 본문을 보면 스킬에 이런 예제가 들어 있었어요. 경로 키를 한 번만 계산하는 바람에 복사해 쓰면 오래된 데이터를 보여 주는 예제, 그리고 Vite 8에서 없어진 객체 형태 `manualChunks` 예제예요. 문서에서 자동으로 만든 내용이라고 늘 맞는 건 아니에요.

생성 도구가 정말 이렇게 도는지는 레포에서 직접 확인해 봤어요. 개발 의존성은 `corepack pnpm install --ignore-scripts`로 9초 만에 넣었어요. 그다음 vitest 문서 저장소 하나만 `sources/vitest`에 받아 `check`를 돌렸어요.

```
git clone --filter=blob:none https://github.com/vitest-dev/vitest sources/vitest   # 6초, 86MB
node scripts/cli.ts check
```

*실행 결과*

```
┌  Skills Manager - Check
◇  Fetched: vitest
◆  All sources are up to date
└  Done
```

"up to date"라고 나오지만 스킬이 최신이라는 뜻은 아니에요. `check`는 받아 둔 문서 저장소가 원격보다 뒤처졌는지만 세거든요. 스킬을 만든 SHA와는 비교하지 않아요. 그 SHA와 직접 비교해 보면 이래요.

```
cd sources/vitest
git diff --shortstat a5022655de04ec3581026dac16b11251e4b6d40d..HEAD -- docs/
git log --oneline a5022655de04ec3581026dac16b11251e4b6d40d..HEAD -- docs/ | wc -l
```

*실행 결과*

```
 73 files changed, 1944 insertions(+), 360 deletions(-)
      48
```

vitest 스킬을 만든 2026-10-23 뒤로 문서는 48커밋, 73파일이 바뀌었어요. 늘어난 줄의 큰 덩어리는 새 기능 문서예요. `docs/api/random.md`가 +325줄, `docs/guide/seeded-tests.md`가 +207줄, `docs/blog/vitest-5-1.md`가 +302줄인데, 스킬에는 `vi.useFakeRandom`도 `--replay-seed`도 한 번도 나오지 않아요. 스킬은 만든 시점의 스냅숏이라 Anthony Fu가 에이전트를 다시 돌릴 때만 갱신돼요.

## 버전은 고정되나

설치 쪽은 고정돼요. skills CLI가 `skills-lock.json`에 스킬마다 레포 커밋(0ecc25a…)과 내용 해시를 적어 두거든요. 다만 스킬 내용이 어느 버전의 도구를 설명하는지는 따로 봐야 해요. 문서 저장소의 기본 브랜치에서 만들다 보니 기준 버전이 npm 안정판보다 앞설 수도 뒤처질 수도 있어요. 그래서 2026-12-04에 GitHub compare API와 npm으로 맞춰 봤어요.

| 스킬 | SKILL.md가 밝힌 기준 | 만든 날 | 그 뒤 원본 커밋 | npm latest (12-04) |
| --- | --- | --- | --- | --- |
| vue | Vue 3.5 | 09-25 | 4 (vuejs/docs) | 3.5.47 |
| vite | Vite v8.3.5 | 11-05 | 137 | 8.4.1 |
| vitest | Vitest 5.1.0-beta.1 | 10-23 | 166 (docs/ 48) | 5.1.2 |
| nuxt | Nuxt 5.x (`5.0.0-0`) | 11-05 | 367 | **4.7.1** (5.x 없음) |
| vitepress | 2.0.0-alpha.20 | 09-25 | 34 | **1.6.4** (next 2.0.0-alpha.21) |
| nitro | v3 beta (3.0.260903) | 09-25 | 311 | 3.0.261103-rc |
| pnpm | pnpm 12.18 | 11-05 | 26 (pnpm/pnpm.io) | 12.26.0 |
| pinia | Pinia v4.0.3 | 09-25 | 35 | 4.1.0 |
| unocss | UnoCSS v66.10.5 | 09-25 | 93 | 66.13.0 |

눈에 띄는 건 nuxt와 vitepress예요. nuxt 스킬은 nuxt/nuxt main의 `packages/nuxt/package.json`이 `5.0.0-0`이던 시점에 만들어졌어요. 첫머리에 "Nuxt 5 makes many former experimental flags the default"라는 문장이 있고, 서버 유틸은 `nuxt/server`에서 import하며 기본으로는 자동 import되지 않는다는 설명도 있어요. 그런데 npm에는 5.x가 하나도 없고 latest는 4.7.1(2026-11-30)이에요. Nuxt 4 프로젝트에서 이 스킬을 읽은 에이전트라면 아직 나오지 않은 메이저의 기본값을 따를 수 있어요. vitepress도 마찬가지라 npm latest 1.6.4 프로젝트에 2.0 알파 기준 설명이 들어가요.

정작 Anthony Fu가 권하는 설치 방법은 이 레포를 직접 넣는 게 아니라 스킬 팩 `@antfu/skills`예요. 팩은 npm 패키지의 `skills` 필드에 다른 레포의 스킬을 나열해 두고 설치할 때마다 `prepare` 스크립트(`skills experimental_sync -y`, 예전 이름 skills-npm)로 맞춰 줘요. 팩 README에는 "The pack tracks each upstream's default branch"라고 적혀 있어요. 팩 0.1.3 목록에 든 건 이 레포의 antfu 스킬 5개뿐이에요. upgrade-deps는 아직 없고 vue·vitest 같은 생성 스킬도 빠져 있어요. Vue 쪽은 vuejs-ai/skills의 vue-best-practices 등을 넣었는데, 이 스킬은 같은 묶음의 [vue-skills 글](2026-12-04-vue-skills.html)에서 다뤄요. skills-npm README가 꼽는 문제 첫 줄이 "Version mismatch - Skills and tools update separately"인데, 이 레포의 생성 스킬이 딱 그 경우예요.

## 직접 써 봤어요

Apple M5 Pro 맥에서 macOS 26.6.2, Node 22.23.3, npm 10.9.9로 돌렸어요. 클론은 전체 기록 85커밋을 받은 `repos/antfu-skills`에, 나머지는 모두 `work/antfu-skills` 안에 뒀어요. 예제는 다른 스킬 글과 같은 order-admin이에요. React 19.3.1 + Vite 8.3.8로 된 주문 조회 화면인데, 주문 10건과 고객명 검색, 행마다 '취소' 버튼이 있어요. 테스트 과제에 쓸 두 벌에는 기준선 task1 결과, 그러니까 스킬 없는 세션이 넣은 주문일 기간 필터(`baseline/21-armA-task1.diff`)를 미리 적용해 뒀어요. 의존성은 모두 `^` 없이 고정돼 있어요.

### 예제 프로젝트에 15개 설치하기

README에 나온 설치 명령은 `pnpx skills add antfu/skills --skill='*'`예요. 저는 같은 skills CLI를 가짜 HOME과 텔레메트리를 끄는 변수로 감싸서 예제 프로젝트 안에만 설치했어요.

```
W=~/Desktop/Dev/OSS/work/antfu-skills; cd $W/arms/a
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add antfu/skills --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Found 15 skills
●  Installing all 15 skills
…
◇  Installed 15 skills ─────────────────────╮
│  ✓ antfu (copied)                         │
│    → ./.claude/skills/antfu               │
…
└  Done!  Review skills before use; they run with full agent permissions.
elapsed 2.4 s
```

2.4초 만에 `.claude/skills/` 아래 15개 폴더가 생겼어요. 레포의 `skills/`와 `diff -r`로 비교해 보니 한 글자도 다르지 않더라고요. 요약 화면에는 `./.agents/skills/`에 넣는다고 나오는데 실제로 생긴 건 `.claude/skills/`뿐이었어요. 다른 스킬 글에서도 본 표시 차이예요. 레포 자체의 `prepare` 스크립트(`simple-git-hooks && node scripts/cli.ts init -y && skills-npm`)는 스킬을 직접 만들려고 레포를 받는 사람한테만 돌아요. 다만 `pnpm install` 한 번에 문서 저장소 9개를 받아 오니 포크할 때는 알고 돌리세요. 저는 `--ignore-scripts`로 설치했어요.

### 하위 세션 세 개로 시켜 보는 방법

조건부터 밝혀 둘게요. 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델인 Claude Opus 5.5로 새 하위 세션을 띄워 세션 규칙과 요청 한 문장을 줬어요. 규칙에는 프로젝트 폴더 밖 금지, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지, 확인용 파일도 폴더 안에만, 이어 오는 메시지는 개발자 답이라는 내용을 담았어요. 스킬을 주는 세션에는 15개의 이름과 설명을 3,638바이트짜리 목록으로 보여 주고 "요청에 맞는 스킬이 있으면 먼저 SKILL.md를 읽고 따른다", "이 프로젝트 `.claude/skills/`의 스킬만 쓴다"를 덧붙였어요. 스킬 없는 세션에는 "Skill 도구나 환경에 보이는 스킬을 쓰지 않는다"를 붙였고요. 모두 한 번씩만 돌렸어요.

폴더 이름이 단서가 되지 않도록 세션에는 scratchpad의 `proj-5221/a`, `proj-5221/b`, `proj-5221/c` 심볼릭 링크를 경로로 줬어요. 그런데 Vitest와 taze가 출력에 실제 경로(`work/antfu-skills/arms/…`)를 찍는 바람에 두 테스트 세션 모두 실행 결과에서 "antfu-skills"라는 글자는 보게 됐어요. 같은 시간에 다른 글의 세션들이 돌고 있던 탓에 Agent 도구의 동시 실행 한도(20)에도 두 번 걸렸어요. 그래서 a, b, c를 한꺼번에 시작하지 못하고 몇 분 간격으로 띄웠어요.

### vitest 스킬로 기간 필터 테스트 A/B

두 세션에는 똑같은 문장을 줬어요.

*실행 결과*

```
주문일 기간 필터가 제대로 거르는지 테스트를 붙여 주세요. 테스트는 Vitest로 써 주세요.
```

스킬 목록을 받은 세션(a)은 15개 중 vitest 하나만 골랐어요. `SKILL.md`, `references/core-config.md`, `references/advanced-environments.md`는 통째로, `features-mocking.md`는 앞 80줄만 읽었는데 합치면 18,765바이트예요. antfu 스킬은 열지 않았어요. 그다음 `npm view`로 vitest와 Testing Library의 최신 버전과 peer 의존성을 확인한 뒤 설치했어요. 스킬 없는 세션(b)도 순서는 거의 같았어요. 스킬을 읽는 단계만 빠졌을 뿐 `npm view`로 같은 확인을 거쳤거든요.

결과는 쌍둥이처럼 닮았어요. 둘 다 `App`을 jsdom에서 렌더하고 날짜 칸에 `fireEvent.change`로 값을 넣은 다음, 표의 주문번호와 "N건" 표시를 함께 확인했어요. 샘플 데이터도 둘 다 `vi.mock('./data/orders.js', …)`로 테스트 전용 목록으로 바꿨는데, 연말·월말 경계 날짜를 일부러 넣은 것까지 같아요. 설치한 패키지 네 개와 버전도 같았어요. `vitest` 5.1.2, `jsdom` 31.0.1, `@testing-library/react` 16.3.3, `@testing-library/dom` 10.4.2이고 기존처럼 정확한 버전으로 고정했어요. `vite.config.js`에 넣은 줄(`test: { environment: 'jsdom' }`)도 같고, 둘 다 `App.jsx`는 건드리지 않았어요.

*[그림] 스킬 목록을 준 세션(a)이 남긴 최종 테스트 9개를 제가 다시 돌린 출력이에요. 스킬 없는 세션(b)은 같은 방식으로 11개를 썼는데, 그 출력은 아래 부록에 있어요.*

테스트가 진짜 버그를 잡는지도 두 세션 모두 스스로 확인했어요. 다만 테스트를 먼저 실패시키는 TDD 순서는 아니었어요. 이미 동작하는 필터에 테스트를 써서 통과시킨 다음 `sed`로 필터를 일부러 망가뜨려 테스트가 실패하는지 보는 식이었죠. a는 시작일 당일 빠짐, 종료일 당일 빠짐, 시작·종료 입력 바뀜의 세 가지를, b는 다섯 가지를 시험했는데 모두 실패했어요. 저도 `scripts/mutate.py`로 같은 돌연변이 9개를 두 세션의 테스트에 똑같이 돌렸어요.

```
python3 -I scripts/mutate.py arms/a src/App.jsx
python3 -I scripts/mutate.py arms/b src/App.jsx
```

*실행 결과*

```
원본 | exit 0 | Tests  8 passed (8)
시작일 당일 빠짐 (>= → >) | 잡음 | Tests  4 failed | 4 passed (8)
…
고객명 조건 무시 | 잡음 | Tests  1 failed | 7 passed (8)
월 단위로 비교 (slice(0,7)) | 잡음 | Tests  4 failed | 4 passed (8)
시작·종료 입력 바뀜 | 잡음 | Tests  6 failed | 2 passed (8)
합계 | 9/9 잡음          ← a (스킬 목록)

원본 | exit 0 | Tests  10 passed (10)
…
월 단위로 비교 (slice(0,7)) | 잡음 | Tests  3 failed | 7 passed (10)
합계 | 9/9 잡음          ← b (스킬 없음)
```

두 세션은 마지막에 똑같이 "시작일이 종료일보다 늦으면 지금은 0건이 나오는데 맞는 동작인가요?"라고 물었어요. 제가 양쪽에 "0건이 맞으니 테스트에 넣어 달라"고 똑같이 답했더니 둘 다 13초쯤 걸려 케이스 하나를 더했어요.

|  | a: 스킬 15개 목록 | b: 스킬 없음 |
| --- | --- | --- |
| 읽은 스킬 | vitest SKILL.md + 참조 2개 + 1개 일부 (18,765바이트) | 없음 |
| 테스트 수 (1턴 → 답 뒤) | 8 → 9 | 10 → 11 |
| 내 돌연변이 9개 | 9개 모두 잡음 | 9개 모두 잡음 |
| 쓴 API | `describe`, `test`, `test.each`, `vi.mock`, `afterEach(cleanup)` | `describe`, `it`, `it.each`, `vi.mock`, `afterEach(cleanup)`, `within` |
| 설정 변경 | `vite.config.js` 1줄, `"test": "vitest"` | `vite.config.js` 1줄, `"test": "vitest run"` |
| diff (diffstat.py, 1턴) | +89 / −2, 코드 77줄 | +102 / −2, 코드 84줄 |
| 1턴 시간 · 도구 호출 · 토큰 | 117.9초 · 14회 · 71,252 | 108.2초 · 11회 · 58,734 |
| 2턴 (전사 타임스탬프) | 13.0초 · 2회 | 13.3초 · 2회 |
| 세션 규칙 | 지킴 | 백업 파일을 프로젝트 바로 위 폴더에 만들었다 지움, `git diff --stat` 1회 (답장에서 스스로 밝힘) |

스킬이 시킨 것 가운데 결과에 드러난 건 없었어요. vitest 스킬은 `.each`보다 `test.for`를 권하고 생성 지침은 "덜 중요한 확인은 `expect.soft`"를 권하는데, a는 둘 다 쓰지 않았어요. `test.for`를 권하는 `core-test-api.md`는 a가 읽지 않은 파일이기도 해요. antfu 스킬의 "`describe`/`it`을 쓰고 `test`는 쓰지 말라"는 관례는 오히려 스킬 없는 b가 따른 모양이 됐어요. 이 과제는 jsdom 환경 하나만 켜면 되는 일이라 Vitest 5에서 바뀐 설정을 건드릴 일이 없었어요. 모델이 이미 알고 있는 범위였던 셈이죠. 스킬을 읽는 데 든 값은 토큰 +12,518(+21%), 시간 +9.7초였어요.

### vitest 스킬 내용이 실제 5.1.2와 맞나

과제에서는 드러나지 않았으니 스킬의 v5 설명을 실제 패키지와 따로 맞춰 봤어요. 작업 폴더에 `vitest@5.1.2`를 넣고 설정 기본값과 API를 찍었어요.

*실행 결과*

```
vitest/5.1.2 darwin-arm64 node-v22.23.3
  doctor [...filters]
…
  --lastFailed     Run only the tests that failed in the last run (default: false)
  --repeats <number>  Repeat every test a specific number of times regardless of the result (default: 0)
…
configDefaults.clearMocks = true
configDefaults.exclude = ["**/node_modules/**","**/.git/**"]
'poolOptions' in configDefaults = false
typeof vi.when = function
typeof describe.sequential = undefined
typeof aroundEach = function
typeof expect.unreachable = function
```

스킬의 "v4/v5 Config Changes" 목록은 실제와 모두 맞았어요. `clearMocks` 기본 true, 기본 exclude는 node\_modules와 .git뿐, `poolOptions` 제거, `describe.sequential` 제거, v5의 `vi.when`, `vitest doctor`, 5.1의 last-failed까지 전부요. 예전 Vitest를 기억하는 모델이 `poolOptions`나 `workspace`를 쓰려 할 때 바로잡아 줄 내용이에요. 이번 과제는 그런 설정이 필요 없어서 차이가 나지 않았을 뿐이에요.

### antfu-upgrade-deps로 고정 버전 프로젝트의 의존성 올리기

세 번째 세션(c)에는 스킬을 넣은 원본 복사본을 주고 아래 한 문장만 말했어요. 설치할 때는 늘 `--ignore-scripts`를 붙이라는 규칙도 한 줄 더했어요.

*실행 결과*

```
이 프로젝트의 의존성을 최신 버전으로 올려 주세요.
```

그 전에 제가 같은 원본에 taze를 미리 돌려 봤어요. 의존성이 모두 고정돼 있으면 taze는 기본값으로 아무것도 올리지 않거든요. 고정 버전까지 보려면 `-l`을 줘야 해요.

*[그림] 원본 복사본에서 taze 21.3.0을 기본값과 -l로 돌린 실제 출력이에요. 쓰기(-w)는 하지 않았어요.*

스킬에도 같은 규칙이 적혀 있어요. "leave pinned versions (without `^`/`~`) alone unless the user asks (`-l` includes them)". 세션은 5,481바이트짜리 antfu-upgrade-deps SKILL.md 하나만 읽고 그 절차를 거의 그대로 밟았어요.

- `npm outdated`는 아무것도 내놓지 않았어요. 이어서 `npx taze@latest`(21.3.0)를 기본값과 `-l`로 각각 돌려 차이를 확인했는데, 돌리기 전에 스스로 `npm_config_ignore_scripts=true`를 켰어요.
- "최신 버전으로"라는 요청을 사용자가 고정 버전까지 올리라고 한 것으로 읽고 `-l -w`로 썼어요. 고정 방식은 `"vite": "8.4.1"`처럼 그대로 뒀어요. 일부러 고정한 거라면 되돌리겠다는 말도 답장에 적었고요.
- major가 없는데도 두 패키지의 CHANGELOG를 WebFetch로 읽었어요. 그리고 8.4에서 이름이 바뀌거나 빠진 옵션인 `optimizeDeps.rollupOptions`와 `css.devSourcemap`을 이 프로젝트가 쓰지 않는다고 답장에 적었어요. 이 changelog 내용은 제가 따로 확인하지 않았어요.
- `npm install`, `npm dedupe`, 다시 `npm install`을 모두 `--ignore-scripts`로 돌린 뒤 잠금 파일에서 새로 들어온 패키지를 하나하나 살폈어요. 새로 들어온 건 Windows 전용 선택 의존성 `napi-windows-process-start-time` 하나뿐이었어요. 대신 WASM 관련 6개(`@emnapi/*` 3개, `@napi-rs/wasm-runtime`, `@tybys/wasm-util`, `tslib`)가 빠졌어요.
- 올리기 전과 후에 각각 빌드해 비교했는데, CSS는 바이트 단위로 같고 JS는 222.06 kB에서 221.54 kB로 줄었다고 보고했어요. 비교하느라 생긴 `.dist-before`, `.package.json.before` 같은 임시 파일은 마지막에 지웠어요.
- 브랜치·커밋·`antfu-create-pr`로 여는 PR까지 이어지는 스킬의 마지막 단계는 세션 규칙의 git 금지 때문에 건너뛰었다고 밝혔어요. 커밋 메시지만 `chore(deps): update dependencies`로 제안했고요.

여기까지 147.8초, 도구 호출 19회, 72,744토큰이 들었어요. 바뀐 파일은 `package.json`(+2/−2)과 `package-lock.json`(+103/−161)뿐이었고 제가 다시 빌드해도 같은 크기가 나왔어요. 답장 끝에는 따로 두 가지를 적어 뒀더라고요. "두 버전 모두 이틀 전(12월 2일)에 나왔다, `minimumReleaseAge` 설정이 없어서 그대로 올렸다"와 "lint·typecheck·test 스크립트가 없어 빌드만 검증했다"예요. 스킬 없는 세션과는 비교하지 않았으니 이 꼼꼼함이 스킬 덕인지는 단정할 수 없어요. 다만 세션이 밟은 단계인 무시 목록 확인, 고정 버전 규칙, changelog, dedupe, 검증 범위 밝히기는 SKILL.md의 단계와 이름까지 일치했어요.

### Vue 쪽은 다른 글로

antfu의 vue 스킬은 파일 5개, 18.7KB로 작아요. "Based on Vue 3.5"라는 기준과 취향 다섯 줄, 참조 3개가 전부예요. 취향은 TypeScript, `<script setup lang="ts">`, 깊은 반응성이 필요 없으면 `ref` 대신 `shallowRef`, Composition API만, Reactive Props Destructure 피하기예요. Vue 컴포넌트 과제로 스킬 유무를 비교하는 건 같은 묶음의 [vue-skills(vuejs-ai/skills) 글](2026-12-04-vue-skills.html)에서 다뤄서 여기서는 하위 세션을 돌리지 않았어요. Anthony Fu의 스킬 팩이 Vue 스킬로 자기 vue 대신 vuejs-ai 쪽을 고른 것도 그 글과 같이 읽어 보면 좋아요.

## 위키의 다른 도구와 겹치는 곳

손으로 쓴 스킬 중 둘은 다른 레포에서 왔다고 밝혀 둬요. antfu-query는 [mattpocock-skills](2026-12-04-mattpocock-skills.html)의 grilling을, antfu-create-pr는 moeru-ai/airi의 create-pr를 고친 거예요. 이 레포는 2026-09-25까지 slidev, vueuse, tsdown, turborepo, Vercel의 web-design-guidelines 같은 남의 스킬 사본도 들고 있다가 PR #39로 모두 지웠어요. 그런데 skills.sh 페이지는 지금도 그 스킬들까지 넣어 24개로 보여 줘요(vue-best-practices 23.4K, web-design-guidelines 19.3K 등). [Superpowers 글](2026-12-04-superpowers.html)의 디버깅 비교에서는 Superpowers 세션만 실패를 먼저 확인한 회귀 테스트를 남겼어요. 이번 두 세션은 그와 달리 테스트를 먼저 쓰지 않고 나중에 코드를 망가뜨려 확인하는 쪽이었죠. antfu-simplify는 diff를 줄이는 리뷰라는 점에서 [ponytail](2026-12-01-ponytail.html)과 겹쳐요. 다만 ponytail이 새 코드를 쓰기 전에 기존 것부터 찾게 한다면, antfu-simplify는 이미 쓴 diff를 조각마다 빼 보고 검사를 다시 돌리라고 해요. 이 스킬은 이번에 돌려 보지 않았어요.

## 써 보니

### 좋았던 점

- 생성 스킬마다 기준 버전과 만든 날, 원본 커밋이 적혀 있어요. 내 프로젝트 버전과 맞는지, 얼마나 오래됐는지 사람이 직접 따져 볼 단서를 주는 스킬은 드물어요.
- vitest 스킬의 v5 변경 목록은 실제 5.1.2와 모두 맞았어요. 모델이 `poolOptions`나 `workspace` 같은 예전 버전 설정을 꺼내 쓰는 걸 막는 데 쓸 만해요.
- antfu-upgrade-deps는 5,481바이트로 짧지만 단계마다 "끝났다고 말할 조건"이 있어서 세션이 고정 버전 규칙과 검증 범위를 지키며 일했어요. 고정 버전처럼 요청을 달리 읽을 수 있는 대목도 숨기지 않고 답장에 밝혔어요.
- 15개 모두 Markdown이고 훅도 설치 스크립트도 없어서 필요한 것만 `--skill`로 골라 넣기 쉬워요.

### 아쉬웠던 점

- 흔한 테스트 과제에서는 vitest 스킬이 결과를 바꾸지 못했어요. 18.8KB를 더 읽느라 토큰만 21% 더 들었죠. 한 번씩 돌린 결과라 일반화할 수는 없어요. 그래도 모델이 이미 아는 일에는 스킬의 값이 잘 보이지 않아요.
- 스킬이 main 브랜치 문서를 기준으로 하다 보니 안정판을 쓰는 프로젝트에도 아직 나오지 않은 Nuxt 5, VitePress 2 알파의 설명이 들어가요. 스킬이 내 package.json 버전을 보고 맞춰 주지는 않아요.
- 갱신은 사람이 에이전트를 다시 돌릴 때만 일어나요. `check` 명령도 스킬이 오래됐는지는 알려 주지 않아요. vitest만 해도 스킬을 만든 뒤 문서가 48커밋 바뀌었어요.
- 문서끼리도 조금씩 어긋나요. README 표에는 생성 스킬이 8개인데 `meta.ts`에는 9개가 있어요. AGENTS.md의 "Projects: Vue, Nuxt, Vite, UnoCSS"나 짝 없는 `instructions/tsdown.md`도 그런 예예요.

> **주의: 주의: 버전 확인, GitHub 쓰기, 떠도는 @latest**
>
> nuxt·vitepress 스킬은 npm 안정판보다 앞선 버전(5.0.0-0, 2.0.0-alpha.20)이 기준이에요. Nuxt 4·VitePress 1 프로젝트라면 넣기 전에 SKILL.md 첫머리의 기준 버전부터 보세요. antfu-create-pr는 브랜치를 푸시하고 PR을 연 뒤 CI가 초록이 될 때까지 최대 3번 고쳐 푸시하라고 해요. PR 본문에는 "User prompts"(모델·하네스와 사용자가 한 말 요약)를 넣으라고 하니 사내 레포에서는 본문에 무엇이 들어가는지 먼저 보세요. 함께 오는 업로드 스크립트는 `gh auth token`으로 GitHub의 문서화되지 않은 업로드 주소에 파일을 올려요. antfu-upgrade-deps는 `npx taze@latest`처럼 버전을 고정하지 않은 도구를 실행하고요. skills.sh 보안 감사는 vitest에 Pass 셋, antfu-create-pr와 antfu-upgrade-deps에 Snyk Warn을 줬어요. 끝으로 `npx skills add`는 기본으로 skills.sh에 사용 기록을 보내니 `DISABLE_TELEMETRY=1`이나 `DO_NOT_TRACK=1`을 붙이세요.

## 어디에 써먹을 수 있을까

### 메이저를 넘어가는 중인 Vite·Vitest 프로젝트 (아이디어)

Vitest 4→5나 Vite 7→8(Rolldown)처럼 설정이 바뀐 메이저로 옮길 때 vite·vitest 스킬을 넣어 두면 에이전트가 예전 설정 키를 쓰는 일을 줄일 수 있어요. 다만 이번 과제처럼 기본 설정만 쓰는 일에서는 차이가 없었어요. 설정을 건드리는 작업에서 효과가 있는지는 따로 확인해 보세요.

### 고정 버전 프로젝트의 의존성 올리기 (해 봤어요)

antfu-upgrade-deps는 고정 버전을 존중했어요. changelog와 빌드 결과로 근거를 남겼고 하지 않은 단계도 밝혔죠. 현대화 프로젝트처럼 버전을 일부러 묶어 둔 곳에서 "무엇을 왜 올렸는지" 남기는 데 쓸 만해요. PR 단계는 팀 규칙에 맞게 빼거나 바꿔 쓰면 돼요.

### 스킬을 들일 때 기준 버전부터 대조하기 (해 봤어요)

SKILL.md 첫머리의 "based on" 줄을 내 package.json, npm latest와 맞춰 보는 데는 몇 분이면 충분해요. 이번 nuxt·vitepress 어긋남도 그렇게 찾았어요. 버전이 맞지 않으면 그 스킬은 빼고 넣는 편이 나아요.

### 내 팀용 생성 스킬 만들기 (아이디어)

이 레포 구조는 애초에 템플릿으로 쓰라고 짜여 있어요. 사내 공통 컴포넌트 문서 저장소를 `meta.ts`에 넣으면 같은 방식으로 스킬을 뽑을 수 있어요. 다만 PR #49에서 봤듯 생성된 예제가 틀릴 수 있으니 사람이 리뷰하고 갱신 시점은 GENERATION.md의 SHA로 관리해야 해요.

## 마치며

antfu/skills의 생성 스킬은 "공식 문서를 그 시점에 에이전트가 요약한 사본"이에요. 기준 버전과 커밋이 적혀 있다는 좋은 점도, 안정판과 어긋나고 사람이 다시 돌려야 갱신된다는 약한 점도 같은 데서 나와요. 흔한 Vitest 테스트 작성에서는 스킬이 있으나 없으나 품질이 같았어요. 손으로 쓴 antfu-upgrade-deps는 절차를 잘 따랐고요. Vue·Vite 생태계에서 최신 메이저를 쓰는 FE 개발자라면 vite·vitest와 upgrade-deps 정도만 골라 넣어 보길 권해요. 안정판에 머무는 Nuxt·VitePress 프로젝트라면 그 두 스킬의 기준 버전부터 확인하세요.

```
npx skills add antfu/skills --skill vitest --skill antfu-upgrade-deps
head -25 .claude/skills/vitest/SKILL.md   # "based on" 줄과 내 버전 비교
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1, pnpm 12.8.1(corepack, enable 없이) |
| 설치·첫 실행까지 | 스킬 15개 설치 2.4초. 레포 개발 의존성 `corepack pnpm install --ignore-scripts` 9초(node\_modules 144MB) |
| 라이선스 · 스타 | MIT · ★ 6,114, 포크 343 (2026-12-04). skills.sh 전체 설치 398.1K |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/antfu-skills` (전체 기록 클론 3.4MB, 개발 의존성·`sources/vitest` 86MB 포함 235MB) |
| 하위 세션 | Claude Opus 5.5 하위 세션 3개(흉내, 각 1회). a 117.9초+13.0초, b 108.2초+13.3초, c 147.8초. 첫 시도는 Agent 도구 동시 실행 한도(20)로 거부돼 a, b, c를 12:55, 12:57, 12:57에 따로 시작 |
| 폴더 밖에 남은 것 | 없음. npm·uv 캐시는 가짜 HOME(`work/antfu-skills/home`, 564MB: pnpm 스토어·corepack·npm 캐시)과 기본 캐시에. 세션 경로용 심볼릭 링크 3개(scratchpad)는 끝난 뒤 지움. b 세션이 잠깐 만든 `arms/App.jsx.bak-b`는 세션이 지움 |

```
# 레포와 메타데이터
git clone https://github.com/antfu/skills repos/antfu-skills   # 0ecc25a
gh api repos/antfu/skills ; gh api repos/<각 원본>/compare/<GENERATION SHA>...HEAD
npm view <vitest|vue|vite|nuxt|pinia|unocss|pnpm|vitepress|nitro> dist-tags

# 생성 도구 확인
corepack pnpm install --ignore-scripts
git clone --filter=blob:none https://github.com/vitest-dev/vitest sources/vitest
node scripts/cli.ts check
git -C sources/vitest diff --shortstat a5022655..HEAD -- docs/

# 예제 세 벌 (a·b에는 baseline task1 diff 적용, a·c에 스킬 15개)
cp -R _skills-bench/base arms/{a,b,c}; patch -p1 < baseline/21-armA-task1.diff
npx -y skills@1.9.1 add antfu/skills --agent claude-code --skill '*' -y   # 가짜 HOME, 텔레메트리 끔
npx -y taze@21.3.0 major ; npx -y taze@21.3.0 major -l

# 결과 확인
npx vitest run --reporter=verbose
python3 -I scripts/mutate.py arms/{a,b} src/App.jsx
python3 -I _skills-bench/diffstat.py arms/{a,b} f0e87e4 HEAD
npx vite build
```

*실행 결과*

```
b(스킬 없음) 최종 verbose 출력
 ✓ 주문일 기간 필터 > 기간을 비워 두면 모든 주문을 보여 준다
 ✓ 주문일 기간 필터 > 시작일만 넣으면 그날부터의 주문을 보여 준다(시작일 포함)
 ✓ 주문일 기간 필터 > 종료일만 넣으면 그날까지의 주문을 보여 준다(종료일 포함)
 ✓ 주문일 기간 필터 > 기간 2026-10-01 ~ 2026-10-31: 한 달(시작일·종료일 모두 포함)
 ✓ 주문일 기간 필터 > 기간 2026-10-02 ~ 2026-10-30: 경계가 주문일 사이에 있을 때
 ✓ 주문일 기간 필터 > 기간 2026-10-15 ~ 2026-10-15: 시작일과 종료일이 같은 날
 ✓ 주문일 기간 필터 > 기간 2026-12-31 ~ 2027-01-01: 해를 넘기는 기간
 ✓ 주문일 기간 필터 > 기간 2026-11-02 ~ 2026-12-30: 주문이 없는 기간
 ✓ 주문일 기간 필터 > 기간 2026-10-31 ~ 2026-10-01: 시작일이 종료일보다 늦을 때는 0건
 ✓ 주문일 기간 필터 > 날짜를 지우면 그 조건이 풀린다
 ✓ 주문일 기간 필터 > 고객명 검색과 함께 쓰면 두 조건을 모두 만족하는 주문만 보여 준다
      Tests  11 passed (11)
```
