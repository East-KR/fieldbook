---
name: 2026-12-04-antfu-skills
description: "원문 글: antfu/skills, 도입 전 생성 기준 버전부터 대조해야 하는 스킬 모음. antfu/skills는 Vue, Vite, Vitest 생태계 메인테이너 Anthony Fu의 스킬 저장소입니다. 공식 문서를 에이전트에게 요약시킨 프레임워크 스킬 9개와 직접 작성한 작업 절차 스킬 6개로 구성됩니다."
metadata:
  type: "article"
  title: "antfu/skills, 도입 전 생성 기준 버전부터 대조해야 하는 스킬 모음"
  date: "2026-12-04"
  repo: "antfu/skills"
  tags: ["AI×FE", "에이전트 스킬", "테스트", "Vue"]
  reading_minutes: 21
  byline: "github.com/antfu/skills 읽는 데 21분 커밋 0ecc25a (2026-11-27)"
  human_page: "../../site/2026-12-04-antfu-skills.html"
---

# antfu/skills, 도입 전 생성 기준 버전부터 대조해야 하는 스킬 모음

antfu/skills는 Vue, Vite, Vitest 생태계 메인테이너 Anthony Fu의 스킬 저장소입니다. 공식 문서를 에이전트에게 요약시킨 프레임워크 스킬 9개와 직접 작성한 작업 절차 스킬 6개로 구성됩니다.

## 요약

Anthony Fu가 공식 문서를 에이전트에게 요약시킨 프레임워크 스킬 9개와 직접 작성한 작업 절차 스킬 6개를 묶은 저장소입니다. 예제 프로젝트에 15개 스킬을 설치하고 하위 세션으로 Vitest 테스트 작성 A/B 비교와 고정 버전 의존성 업그레이드를 검증했습니다.

**판정: 버전이 맞는 스킬만 선별 설치 권장** 최신 메이저 버전을 쓰는 Vue 및 Vite 환경에서는 vite, vitest, `antfu-upgrade-deps` 선별 도입이 유용합니다. 일반 테스트 작성에서는 무스킬 세션과 품질 차이가 없었고 Nuxt 4 및 VitePress 1 안정판 프로젝트에는 미출시 버전 기준 스킬이 섞여 있으므로 주의해야 합니다.

### 공식 문서 기반 생성 스킬 9개의 제작 및 갱신 구조

1. **원본 문서 저장소 클론**: `meta.ts`에 등록된 프로젝트를 `scripts/cli.ts init`이 `sources/` 아래에 받습니다.
2. **에이전트 요약 생성**: `AGENTS.md` 지침에 따라 기초 안내를 빼고 LLM 참조용 마크다운 파일을 작성합니다.
3. **기준 버전 및 SHA 기록**: SKILL.md 첫머리에 대상 버전을, `GENERATION.md`에 문서 커밋 SHA와 날짜를 남깁니다.
4. **수동 재생성 시에만 갱신**: 메인테이너가 다시 실행할 때만 반영되며 `check` 명령은 스킬 노후도를 검사하지 않습니다.

### Vue 및 Vite 생태계 대표 메인테이너의 스킬 저장소를 점검했습니다

React 생태계 공식 스킬에 이어 Vite, Vitest, Vue, Nuxt, UnoCSS를 이끄는 Anthony Fu의 스킬 모음을 분석했습니다.

자동 요약 스킬의 생성 주기와 버전 정합성, 실제 Vitest 테스트 코드 변화, 고정 버전 프로젝트의 의존성 갱신 동작 세 가지를 중점 확인했습니다.

- 6,114 개: GitHub 스타 수, 2026-12-04 기준
- 398.1K 회: skills.sh 집계 저장소 전체 설치 수
- 50.6K 회: 단일 최다 설치를 기록한 vitest 스킬

### 15개 스킬은 문서 요약본 9개와 개인 작업 절차 6개로 나뉩니다

저장소는 `skills/` 하위 15개 폴더, 158개 파일, 1.1MB 구성이며 README에서는 개념 검증 단계임을 명시하고 있습니다.

생성 스킬은 목차 역할을 하는 SKILL.md와 `references/` 하위 주제별 마크다운으로 나뉘며 실행 스크립트는 `antfu-create-pr`의 첨부 업로드 셸 파일 하나뿐입니다.

**공식 문서 요약 생성 스킬 9개**

- vue, nuxt, vite, vitest, pnpm, unocss, pinia, nitro, vitepress
- 원본 문서 저장소를 에이전트가 읽고 주제별로 재구성함
- 문서 첫머리에 기준 버전과 생성 날짜를 명시함

**직접 작성한 작업 절차 스킬 6개**

- antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps
- 코드 스타일 관례와 이슈 정리, PR 생성, 의존성 갱신 절차를 정의함
- `antfu-upgrade-deps`는 2026-11-27에 신규 추가됨

### 기본 브랜치에서 추출한 탓에 일부 스킬은 npm 안정판보다 버전이 앞서 있습니다

저장소의 `check` 명령은 클론해 둔 문서 저장소의 원격 최신 여부만 볼 뿐 스킬 생성 시점 SHA와는 비교하지 않습니다. 실제 vitest 스킬은 생성일인 2026-10-23 이후 바뀐 원본 문서 48커밋, 73파일이 아직 반영되지 않았습니다.

원본 기본 브랜치를 그대로 요약하다 보니 nuxt 스킬은 npm에 출시되지 않은 Nuxt 5를, vitepress 스킬은 2.0 알파를 기준으로 설명해 안정판 프로젝트에 잘못된 지침을 줄 수 있습니다.

**SKILL.md에 적힌 기준 버전**

- nuxt: 5.0.0-0
- vitepress: 2.0.0-alpha
- vitest: 5.1.0-beta.1, 2026-10-23 생성

**2026-12-04 기준 npm 배포판**

- nuxt: latest 4.7.1이며 5.x 버전 없음
- vitepress: latest 1.6.4
- vitest: 검증 환경에 5.1.2 정상 설치됨

자동 생성 특성상 예제 코드 오류가 섞이기도 해 2026-11-11 PR #49에서는 외부 기여자가 nuxt 스킬의 잘못된 캐시 키 예제와 제거된 Vite 8 옵션을 수동 수정했습니다.

### 평이한 Vitest 테스트 작성에서는 스킬 유무와 관계없이 동일한 품질이 나왔습니다

주문 조회 앱 order-admin에 15개 스킬을 설치한 뒤 동일 모델의 하위 세션 둘에 기간 필터 테스트 작성을 각각 1회씩 맡겼습니다.

스킬 세션 a는 vitest 문서 18,765바이트를 읽었으나 무스킬 세션 b와 동일하게 jsdom 렌더링, `vi.mock` 샘플 데이터 교체, 월말 및 연말 경계값 검증을 구현했고 변이 테스트 9개도 두 세션 모두 전수 검출했습니다.

*[그림] 스킬 목록을 제공한 a 세션이 작성한 최종 테스트 9개의 재실행 통과 화면입니다.*

**a: 스킬 15개 목록 제공**

- vitest 참조 문서 18,765바이트 열람
- 최종 테스트 9개, 변이 9개 전수 검출
- `describe`, `test`, `test.each`, `vi.mock` 사용
- 117.9초 소요, 도구 14회, 71,252토큰

**b: 스킬 없음**

- 스킬 열람 없음
- 최종 테스트 11개, 변이 9개 전수 검출
- `describe`, `it`, `it.each`, `vi.mock`, `within` 사용
- 108.2초 소요, 도구 11회, 58,734토큰

스킬이 권장하는 `test.for`나 `expect.soft`는 사용되지 않았으며 기본 jsdom 테스트는 모델 기본 지식만으로 충분했습니다.

별도로 `vitest@5.1.2` 패키지와 스킬의 v5 변경 목록을 대조한 결과 `poolOptions` 제거와 `clearMocks` 기본값 변경 등은 모두 정확해 설정 마이그레이션 시에는 유효함을 확인했습니다.

### `antfu-upgrade-deps`는 버전 고정 표기를 지킨 채 전후 빌드까지 대조했습니다

모든 의존성이 `^` 없이 고정된 원본 앱에서는 taze 기본 실행이 갱신 대상을 잡지 못하며 `-l` 옵션을 줘야 최신 버전을 탐색합니다.

세 번째 세션은 5,481바이트 SKILL.md 절차를 따라 `-l -w`로 갱신하되 `"vite": "8.4.1"` 고정 표기를 그대로 유지하고 의도적 고정일 경우 되돌리겠다는 안내를 남겼습니다.

*[그림] 고정 버전 예제에서 taze 21.3.0을 기본 모드와 -l 옵션으로 각각 실행해 비교한 실제 출력입니다.*

패치 및 마이너 갱신임에도 두 패키지의 CHANGELOG를 확인하고 `npm dedupe` 후 잠금 파일 변화와 빌드 번들 크기 감소인 222.06 kB에서 221.54 kB까지의 수치를 정확히 보고했습니다.

무스킬 대조 실험은 생략했으나 세션이 수행한 고정 버전 처리, changelog 확인, dedupe, 검증 한계 명시는 모두 스킬 문서의 단계와 일치했습니다.

### 도입 전 기준 버전 대조가 필수이며 필요한 스킬만 골라 넣는 구성이 알맞습니다

생성 스킬은 원본 커밋과 기준 버전을 투명하게 밝히지만 안정판과의 시차나 미출시 메이저 혼입은 사용자가 직접 걸러내야 합니다.

SKILL.md 상단의 `based on` 표기를 프로젝트 `package.json`과 대조해 버전이 일치하는 스킬과 검증 절차가 탄탄한 `antfu-upgrade-deps`만 선별 설치하기를 권합니다.

- +21% 토큰: 평이한 테스트 과제에서 스킬 열람으로 증가한 토큰 비율, 1회
- 48 커밋: vitest 스킬 생성 이후 누적된 미반영 원본 문서 변경 수
- 147.8 초: `antfu-upgrade-deps` 기반 의존성 갱신 및 빌드 대조 시간, 1회

### 검증 결과 요약

**된 것**

- 생성 스킬마다 기준 도구 버전과 생성일 및 원본 문서 SHA가 투명하게 기재됨
- vitest 스킬의 v5 설정 변경 목록이 실제 5.1.2 런타임 기본값과 정확히 일치함
- `antfu-upgrade-deps`가 버전 고정 방식을 보존하며 changelog와 빌드 크기를 검증함
- 15개 전체가 순수 마크다운 문서여서 `--skill` 옵션으로 선별 설치하기 쉬움

**안 된 것과 아쉬운 점**

- 기본 컴포넌트 테스트 과제에서는 무스킬 세션 대비 품질 차이 없이 토큰만 21% 더 듦
- nuxt는 미출시 5.0.0-0, vitepress는 2.0 알파 기준이라 안정판 프로젝트와 어긋남
- `check` 도구가 스킬 생성 SHA 대비 노후도를 알려 주지 않고 수동 갱신에 의존함
- README 표의 8개와 `meta.ts`의 9개 등 저장소 내부 목록 간 불일치가 남아 있음

### 활용 시나리오

- **메이저 버전을 올리는 Vite 및 Vitest 설정 이주 작업 시** [아이디어]: 설정 키가 바뀐 구간에서 vite와 vitest 스킬이 구형 옵션 혼입을 막아 줄 수 있으며 기본 설정 과제 외 이주 실험은 미실행 아이디어입니다.
- **버전을 고정해 둔 저장소의 의존성을 안전하게 올릴 때** [직접 확인]: `antfu-upgrade-deps`가 고정 표기를 유지한 채 changelog와 전후 빌드 크기로 근거를 남겼으며 PR 단계만 팀 규칙에 맞게 조정하면 됩니다.
- **외부 프레임워크 스킬을 도입하기 전 정합성을 점검할 때** [직접 확인]: SKILL.md 상단의 `based on` 줄을 `package.json` 및 npm latest와 대조해 미출시 메이저 기준 스킬을 걸러내는 절차를 확인했습니다.
- **사내 공통 컴포넌트 문서로 에이전트 스킬을 만들 때** [아이디어]: `meta.ts` 기반 추출 파이프라인을 템플릿으로 재활용할 수 있으나 요약 예제 오류 가능성이 있어 사람 리뷰와 SHA 관리가 필요합니다.

### 설치 전 확인 사항

- [중간] `antfu-create-pr`는 브랜치 푸시와 PR 생성을 수행하며 본문에 사용자 프롬프트 요약을 포함하라고 지시합니다. 첨부 스크립트는 `gh auth token`으로 비공식 업로드 주소를 호출합니다.
- [낮음] `antfu-upgrade-deps`는 버전이 고정되지 않은 `npx taze@latest`를 실행합니다.
- [낮음] `npx skills add` 실행 시 skills.sh 텔레메트리 전송을 막으려면 `DISABLE_TELEMETRY=1` 또는 `DO_NOT_TRACK=1`을 지정합니다.

### 권장 선별 설치 및 버전 대조 명령

필요한 스킬만 골라 설치한 뒤 첫머리의 기준 버전을 현재 프로젝트 버전과 먼저 대조합니다.

```
npx skills add antfu/skills --skill vitest --skill antfu-upgrade-deps
head -25 .claude/skills/vitest/SKILL.md   # "based on" 줄과 내 버전 비교
```

## 세 줄 요약

- 스킬 15개는 두 갈래로 나뉩니다. vue, nuxt, vite, vitest, pnpm, unocss, pinia, nitro, vitepress 9개는 각 프로젝트의 공식 문서 저장소를 에이전트가 요약한 결과물이며 생성 시점의 문서 커밋을 GENERATION.md에 기록합니다. 나머지 antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps 6개는 Anthony Fu가 직접 작성한 작업 절차이며 훅, 설치 스크립트, 텔레메트리는 없습니다.
- 동일한 주문 화면에 Vitest 기간 필터 테스트 작성을 맡긴 결과 스킬 목록을 제공한 세션과 제공하지 않은 세션의 결과물이 거의 동일했습니다. 두 세션 모두 jsdom과 Testing Library로 화면을 렌더링하고 샘플 데이터를 `vi.mock`으로 대체했으며 준비한 변이 테스트 9개도 모두 잡아냈습니다. 스킬 세션은 참조 문서 18.8KB를 추가로 읽느라 토큰을 21% 더 소모했습니다. 반면 `antfu-upgrade-deps`는 버전이 고정된 예제에서 기본 조회 결과에 멈추지 않고 changelog를 확인한 뒤 고정 방식을 유지한 채 vite 8.4.1로 올리고 빌드 크기까지 비교했습니다.
- 생성 스킬은 문서 저장소의 main 브랜치를 기준으로 삼기 때문에 npm 안정판과 어긋날 수 있습니다. nuxt 스킬은 npm에 아직 출시되지 않은 Nuxt 5인 5.0.0-0이 기준이며 vitepress 스킬은 npm latest 1.6.4보다 앞선 2.0.0-alpha가 기준입니다. vitest 스킬의 v5 변경 사항은 실제 5.1.2와 일치했으나 생성 이후 바뀐 vitest 문서 48커밋은 아직 반영되지 않았습니다. 최신 메이저로 이주 중인 Vue 및 Vite 프로젝트에는 유용하지만 안정판을 유지하는 프로젝트에서는 SKILL.md 첫머리의 기준 버전부터 대조해야 합니다.

프레임워크 공식 스킬 시리즈로 React 생태계의 Vercel, shadcn에 이어 Vue 및 Vite 진영을 살펴보았습니다. Vite, Vitest, Vue, Nuxt, UnoCSS 메인테이너인 Anthony Fu가 관리하는 antfu/skills는 2026-12-04 기준 스타 6,114개이며 skills.sh 집계 전체 설치 수는 398.1K, 그중 vitest 스킬이 50.6K로 가장 많습니다.

핵심 확인 항목은 세 가지였습니다. 첫째는 공식 문서 기반 생성 스킬이 어떤 절차로 만들어지고 얼마나 자주 갱신되는지입니다. 둘째는 FE 실무에서 빈번한 Vite 프로젝트의 Vitest 테스트 작성에서 스킬 유무가 실제 코드 품질을 바꾸는지입니다. 셋째는 현대화 프로젝트처럼 의존성 버전을 의도적으로 고정해 둔 환경에서 수작업 스킬인 `antfu-upgrade-deps`가 어떻게 동작하는지입니다.

## 문서 요약 스킬 9개와 수작업 절차 스킬 6개의 이원 구조

저장소는 `skills/` 하위 폴더 15개, 총 158개 파일, 1.1MB가 전부입니다. README는 이 저장소를 개념 검증인 proof-of-concept으로 소개하며 스킬의 실제 동작 효과를 충분히 시험하지 않았다고 밝힙니다. 다만 생성 목록인 `meta.ts`에는 nitro를 포함한 9개가 등록되어 있는 반면 README의 생성 스킬 표에는 nitro가 빠진 8개만 적혀 있습니다.

| 갈래 | 스킬 | 역할과 지시 내용 |
| --- | --- | --- |
| 문서에서 생성 (9) | vue, nuxt, pinia, vite, vitepress, vitest, unocss, pnpm, nitro | SKILL.md는 목차 표이며 `references/` 아래에 `core-`, `features-`, `advanced-`, `best-practices-` 접두사로 주제별 파일이 들어갑니다. vitest 스킬은 참조 파일 19개, 110KB 분량이며 SKILL.md 첫머리에 Vitest 5.1.0-beta.1 기준 및 2026-10-23 생성 시점을 명시합니다. |
| 직접 작성 (6) | antfu | Anthony Fu의 개인 프로젝트 관례입니다. 파일당 단일 책임, 타입은 `types.ts` 분리, 자동 import 비활성화, 신규 경로 별칭 금지, Vitest에서 `test` 대신 `describe`/`it` 사용, ESLint는 `@antfu/eslint-config`와 `antislop: true` 적용, 커밋 전 `nr ci` 실행을 지시합니다. |
|  | antfu-create-pr | Conventional Commits 제목, 근거 중심 본문 작성, UI 변경 시 전후 스크린샷 `gh --attach` 첨부를 지시합니다. PR 생성 후 충돌이나 CI 실패를 최대 3회까지 수정해 통과시키도록 요구합니다. |
|  | antfu-issue-triage | 현재 저장소의 열린 이슈와 PR 중 이미 해결된 항목, 중복, 스팸을 찾아 표로 제시하고 승인받은 항목만 처리합니다. 댓글 끝에는 에이전트가 자동 작성했다는 영문 문구인 Automated by an agent.를 덧붙입니다. |
|  | antfu-query | 계획의 빈틈을 질문 도구로 끝까지 파고드는 스킬이며 Matt Pocock의 grilling 스킬을 수정한 버전입니다. |
|  | antfu-simplify | 현재 diff의 변경 조각을 하나씩 제거해 보는 소거 실험인 ablation study 방식으로 꼭 필요한 변경만 남깁니다. |
|  | antfu-upgrade-deps | taze로 의존성을 올리고 메이저 업그레이드는 changelog를 읽어 마이그레이션을 수행합니다. 사용자에게 노출되는 호환성 변경은 먼저 질문하고 dedupe 및 검증 후 PR 생성까지 이어지며 2026-11-27에 추가되었습니다. |

저장소에 포함된 실행 스크립트는 `antfu-create-pr`의 `scripts/upload-github-attachment.sh` 하나뿐입니다. `gh pr create --attach` 옵션이 없는 구형 gh CLI 환경을 위한 대체 스크립트이며 `GH_TOKEN`, `GITHUB_TOKEN` 또는 `gh auth token`으로 토큰을 읽은 뒤 `https://uploads.github.com/user-attachments/assets`로 파일을 업로드합니다. 스크립트 주석에는 웹 UI 업로드 흐름에서 관찰한 비공식 엔드포인트라고 적혀 있으며 토큰 값을 표준 출력에 노출하지는 않습니다.

## 에이전트 요약 파이프라인과 수동 실행에 의존하는 갱신 주기

생성 스킬 9개는 수작업 문서가 아닙니다. `meta.ts`에 프로젝트 이름과 GitHub 주소를 등록하면 `scripts/cli.ts init`이 `git clone --filter=blob:none`으로 해당 저장소를 git 제외 경로인 `sources/`에 받습니다. 이후 에이전트에게 `Generate skills for <project>` 작업을 지시하면 루트 `AGENTS.md` 지침에 따라 `sources/<project>/docs/`를 읽고 참조 파일을 작성합니다. 에이전트가 이미 아는 기초 지식과 설치 안내는 생략하고 LLM이 활용하기 좋은 형태로 재구성하라는 지침이며 프로젝트별 `instructions/<project>.md`로 세부 선호 규칙을 덧붙입니다. vitest의 추가 지침은 아래 세 줄이 전부입니다.

*실행 결과*

```
- Prefer using TypeScript over JavaScript.
- Use `vi.mock` for mocking modules.
- Use `expect.soft` for non-critical assertions that shouldn't stop the test.
```

생성이 끝나면 `GENERATION.md`에 원본 문서 저장소의 커밋 SHA와 날짜를 기록합니다. 갱신 시에는 `git diff <그 SHA>..HEAD -- docs/`로 변경된 문서를 확인해 에이전트가 해당 참조 파일만 수정합니다. 2026-09-28에 9개 스킬을 일괄 갱신한 PR #40 역시 antfubot 계정이 에이전트 도움을 받아 생성했다는 문구와 함께 올렸으며 저장소 전체 85커밋 중 63개는 Anthony Fu, 11개는 Anthony Bot이 작성했습니다.

사람이 직접 오류를 바로잡은 이력도 있습니다. 2026-11-11에 병합된 PR #49는 외부 기여자가 nuxt 스킬의 잘못된 예제를 수정한 커밋입니다. 라우트 키를 한 번만 계산해 복사 사용 시 오래된 데이터를 반환하는 예제와 Vite 8에서 제거된 객체 형태 `manualChunks` 예제가 들어 있었는데, 공식 문서에서 자동 추출한 요약이라도 코드 정확성이 보장되지는 않음을 보여줍니다.

생성 파이프라인의 실제 동작을 저장소에서 직접 점검했습니다. 개발 의존성은 `corepack pnpm install --ignore-scripts`로 9초 만에 설치한 뒤 vitest 문서 저장소 하나만 `sources/vitest`에 클론해 `check` 명령을 실행했습니다.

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

출력에는 `up to date`가 표시되지만 스킬 파일이 최신이라는 의미는 아닙니다. `check` 명령은 로컬에 받아 둔 문서 저장소가 원격 브랜치보다 뒤처졌는지만 비교할 뿐 `GENERATION.md`에 기록된 스킬 생성 시점 SHA와는 대조하지 않습니다. 생성 기준 SHA와 직접 비교한 결과는 아래와 같습니다.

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

vitest 스킬이 생성된 2026-10-23 이후 원본 문서는 48커밋, 73파일이 변경되었습니다. 새로 추가된 `docs/api/random.md` +325줄, `docs/guide/seeded-tests.md` +207줄, `docs/blog/vitest-5-1.md` +302줄이 핵심 신규 기능 문서이지만 현재 스킬 파일에는 `vi.useFakeRandom`과 `--replay-seed`가 한 번도 등장하지 않습니다. 스킬은 생성 시점의 정적 스냅숏이므로 메인테이너가 생성 작업을 다시 실행할 때만 갱신됩니다.

## 설치 커밋은 고정되지만 기준 문서는 npm 안정판보다 앞서는 구조

설치 파일 자체는 고정됩니다. skills CLI가 `skills-lock.json`에 저장소 커밋 0ecc25a와 콘텐츠 해시를 기록하기 때문입니다. 반면 스킬 본문이 설명하는 대상 도구의 버전은 별도로 확인해야 합니다. 원본 문서 저장소의 기본 브랜치에서 추출하다 보니 npm 안정판보다 앞선 미출시 버전이나 반대로 뒤처진 시점을 담을 수 있어 2026-12-04 기준 GitHub compare API와 npm 레지스트리를 대조했습니다.

| 스킬 | SKILL.md 명시 기준 | 생성일 | 이후 원본 커밋 수 | npm latest (12-04) |
| --- | --- | --- | --- | --- |
| vue | Vue 3.5 | 09-25 | 4 (vuejs/docs) | 3.5.47 |
| vite | Vite v8.3.5 | 11-05 | 137 | 8.4.1 |
| vitest | Vitest 5.1.0-beta.1 | 10-23 | 166 (docs/ 48) | 5.1.2 |
| nuxt | Nuxt 5.x (`5.0.0-0`) | 11-05 | 367 | **4.7.1**, 5.x 미출시 |
| vitepress | 2.0.0-alpha.20 | 09-25 | 34 | **1.6.4** (next 2.0.0-alpha.21) |
| nitro | v3 beta (3.0.260903) | 09-25 | 311 | 3.0.261103-rc |
| pnpm | pnpm 12.18 | 11-05 | 26 (pnpm/pnpm.io) | 12.26.0 |
| pinia | Pinia v4.0.3 | 09-25 | 35 | 4.1.0 |
| unocss | UnoCSS v66.10.5 | 09-25 | 93 | 66.13.0 |

가장 주의해야 할 항목은 nuxt와 vitepress입니다. nuxt 스킬은 nuxt/nuxt 기본 브랜치의 `packages/nuxt/package.json`이 `5.0.0-0`이던 시점에 생성되어 첫머리에 Nuxt 5가 기존 실험 플래그 다수를 기본값으로 바꾼다고 안내하고 서버 유틸리티도 자동 import 대신 `nuxt/server`에서 명시적으로 가져오라고 설명합니다. 하지만 npm에는 5.x 버전이 전혀 없고 최신 안정판은 2026-11-30에 나온 4.7.1입니다. Nuxt 4 프로젝트에서 이 스킬을 읽은 에이전트는 출시되지 않은 메이저 버전의 동작을 적용할 위험이 있으며 vitepress 역시 npm latest 1.6.4 프로젝트에 2.0 알파 기준 설명이 주입됩니다.

한편 Anthony Fu가 권장하는 설치 경로는 이 저장소 직접 설치가 아니라 별도 스킬 팩인 `@antfu/skills`입니다. npm 패키지의 `skills` 필드에 외부 저장소 스킬 목록을 선언하고 설치 시 `prepare` 스크립트인 `skills experimental_sync -y`, 구칭 skills-npm으로 각 저장소 기본 브랜치 최신본을 동기화하는 방식입니다. 다만 팩 0.1.3에는 이 저장소의 수작업 antfu 스킬 5개만 포함되어 있고 `antfu-upgrade-deps`나 vue, vitest 같은 생성 스킬은 빠져 있습니다. Vue 스킬 자리는 [vue-skills 글](2026-12-04-vue-skills.html)에서 다룬 vuejs-ai/skills의 vue-best-practices 등이 대신 채우고 있으며 skills-npm 문서가 첫 번째 해결 과제로 꼽은 도구와 스킬 간 버전 불일치가 정작 본 저장소의 생성 스킬에서 그대로 나타나고 있습니다.

## 실제 프로젝트 설치 및 하위 세션 검증

검증 환경은 Apple M5 Pro, macOS 26.6.2, Node 22.23.3, npm 10.9.9입니다. 전체 85커밋 이력은 `repos/antfu-skills`에 클론하고 실습 파일은 모두 `work/antfu-skills` 내부에 격리했습니다. 대상 앱은 다른 스킬 검증과 동일한 React 19.3.1 및 Vite 8.3.8 기반 주문 조회 화면 order-admin이며 주문 10건, 고객명 검색, 행별 취소 버튼으로 구성됩니다. 테스트 작성 비교용 사본 두 벌에는 무스킬 기준선 세션이 구현한 주문일 기간 필터인 `baseline/21-armA-task1.diff`를 미리 적용했고 모든 의존성 버전은 `^` 없이 고정했습니다.

### 가짜 HOME 격리 환경에서 15개 스킬 전체 설치

README가 안내하는 설치 명령은 `pnpx skills add antfu/skills --skill='*'`입니다. 호스트 오염과 외부 전송을 막기 위해 가짜 HOME과 텔레메트리 비활성 환경변수를 씌워 예제 프로젝트 범위로만 설치했습니다.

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

2.4초 만에 `.claude/skills/` 아래 15개 폴더가 생성되었으며 원본 `skills/` 디렉터리와 `diff -r`로 대조한 결과 바이트 단위로 완전히 일치했습니다. CLI 요약 출력에는 `./.agents/skills/` 경로가 표시되지만 실제로는 `.claude/skills/`만 생성되었습니다. 저장소 자체의 `prepare` 스크립트인 `simple-git-hooks && node scripts/cli.ts init -y && skills-npm`은 스킬 생성용으로 저장소를 클론해 의존성을 설치할 때만 실행되지만 `pnpm install` 한 번에 외부 문서 저장소 9개를 모두 클론하므로 포크 작업 시에는 `--ignore-scripts` 옵션을 권장합니다.

### 동일 모델 독립 하위 세션 3개 구성과 실험 제약

실제 Claude Code 바이너리 대신 동일 모델인 Claude Opus 5.5 독립 하위 세션을 띄워 지연 로딩 환경을 모사했습니다. 프로젝트 외부 접근 금지, `npx vite build`까지만 실행, 개발 서버와 브라우저 및 git 사용 금지, 보조 파일의 프로젝트 내부 한정을 공통 규칙으로 부여했습니다. 스킬 제공 세션에는 15개 스킬의 이름과 설명을 담은 3,638바이트 요약 목록을 제시하고 작업에 맞는 SKILL.md를 먼저 읽도록 지시했으며 무스킬 세션에는 환경 내 모든 스킬 사용을 금지했습니다. 각 세션은 1회씩 실행했습니다.

경로명으로 도구를 유추하지 못하도록 scratchpad 아래 `proj-5221/a`, `proj-5221/b`, `proj-5221/c` 심볼릭 링크를 작업 경로로 넘겼으나 Vitest와 taze 실행 로그에 실제 물리 경로인 `work/antfu-skills/arms/…`가 출력되면서 두 세션 모두 antfu-skills 문자열에 노출되었습니다. 동시에 진행 중이던 다른 검증 세션들과 겹쳐 Agent 도구 동시 실행 한도 20에 두 차례 걸렸기 때문에 세 세션을 몇 분 간격으로 순차 기동했습니다.

### Vitest 기간 필터 테스트 A/B 비교: 동일한 결함 검출력과 21% 추가 토큰

스킬 제공 세션 a와 무스킬 세션 b에 동일한 프롬프트를 전달했습니다.

*실행 결과*

```
주문일 기간 필터가 제대로 거르는지 테스트를 붙여 주세요. 테스트는 Vitest로 써 주세요.
```

스킬 목록을 받은 a 세션은 15개 중 vitest 스킬 하나만 선택해 `SKILL.md`, `references/core-config.md`, `references/advanced-environments.md` 전문과 `features-mocking.md` 첫 80줄까지 합계 18,765바이트를 읽었고 antfu 관례 스킬은 열지 않았습니다. 이후 `npm view`로 vitest 및 Testing Library 최신 버전과 peer 의존성을 확인해 설치했는데 무스킬 b 세션 역시 스킬 열람 단계만 없었을 뿐 동일한 `npm view` 확인 절차를 수행했습니다.

작성된 테스트 코드는 구조까지 거의 일치했습니다. 두 세션 모두 jsdom 환경에서 `App`을 렌더링하고 날짜 입력창에 `fireEvent.change`로 값을 주입한 뒤 테이블 행의 주문번호와 N건 집계 문구를 함께 검증했습니다. 샘플 데이터도 동일하게 `vi.mock('./data/orders.js', …)`로 교체해 연말과 월말 경계 날짜를 포함시켰으며 설치한 패키지 역시 `vitest` 5.1.2, `jsdom` 31.0.1, `@testing-library/react` 16.3.3, `@testing-library/dom` 10.4.2로 네 종류와 고정 버전까지 같았습니다. `vite.config.js`에 추가한 `test: { environment: 'jsdom' }` 설정 한 줄과 `App.jsx` 무수정도 동일했습니다.

*[그림] 스킬 목록을 제공한 a 세션의 최종 테스트 9개 재실행 출력이며 무스킬 b 세션이 동일 방식으로 작성한 11개 테스트 출력은 부록에 수록했습니다.*

두 세션 모두 작성한 테스트의 결함 검출 능력을 자체 점검했습니다. 실패하는 테스트를 먼저 쓰는 TDD 순서는 아니었고 이미 구현된 필터에서 테스트 통과를 확인한 뒤 `sed`로 필터 조건을 인위적으로 훼손해 테스트 실패 여부를 확인했습니다. a 세션은 시작일 누락, 종료일 누락, 시작 및 종료 뒤바뀜 3가지를 시험했고 b 세션은 5가지를 시험해 모두 실패를 확인했습니다. 이후 별도 `scripts/mutate.py`로 준비한 돌연변이 9개를 두 테스트 스위트에 동일하게 주입해 검증했습니다.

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

첫 턴 말미에 두 세션 모두 시작일이 종료일보다 늦을 때 현재 0건이 표시되는데 의도된 동작인지 동일하게 질문했습니다. 양쪽에 0건 표시가 맞으니 테스트에 추가하라고 동일하게 응답하자 두 세션 모두 약 13초 만에 해당 케이스 1개를 추가했습니다.

|  | a: 스킬 15개 목록 제공 | b: 스킬 없음 |
| --- | --- | --- |
| 열람한 스킬 | vitest SKILL.md, 참조 2개 전문, 참조 1개 일부, 합계 18,765바이트 | 없음 |
| 테스트 수, 1턴 완료 후 2턴 추가 | 8 → 9 | 10 → 11 |
| 변이 테스트 9개 검출 | 9개 모두 검출 | 9개 모두 검출 |
| 사용한 테스트 API | `describe`, `test`, `test.each`, `vi.mock`, `afterEach(cleanup)` | `describe`, `it`, `it.each`, `vi.mock`, `afterEach(cleanup)`, `within` |
| 설정 변경 | `vite.config.js` 1줄, `"test": "vitest"` | `vite.config.js` 1줄, `"test": "vitest run"` |
| 1턴 diffstat.py 집계 | +89 / −2, 코드 77줄 | +102 / −2, 코드 84줄 |
| 1턴 소요 시간, 도구 호출, 토큰 | 117.9초, 14회, 71,252 | 108.2초, 11회, 58,734 |
| 2턴 전사 타임스탬프 기준 | 13.0초, 2회 | 13.3초, 2회 |
| 세션 제약 준수 | 준수 | 상위 폴더에 임시 백업 생성 후 자체 삭제, `git diff --stat` 1회 실행을 응답에서 자진 보고 |

스킬 문서 고유 지침이 실제 코드에 반영된 흔적은 없었습니다. vitest 스킬은 `.each` 대신 `test.for` 사용을 권하고 생성 지침은 부수 검증에 `expect.soft`를 권하지만 a 세션은 두 API 모두 사용하지 않았고 `test.for`가 적힌 `core-test-api.md`는 열람하지도 않았습니다. 오히려 antfu 개인 스킬의 `describe`/`it` 선호 규칙은 스킬을 보지 않은 b 세션이 따랐습니다. jsdom 환경 설정 한 줄만으로 충분한 일반 컴포넌트 테스트여서 Vitest 5 신규 설정이 개입할 여지가 없었고 스킬 문서 열람 비용으로 토큰 +12,518개(+21%)와 시간 +9.7초만 더 들었습니다.

### vitest 스킬의 v5 변경 명세와 실제 5.1.2 패키지 대조

테스트 작성 과제에서는 차이가 드러나지 않았기 때문에 스킬에 적힌 v5 변경 사항이 실제 패키지와 일치하는지 별도로 대조했습니다. 작업 폴더에 `vitest@5.1.2`를 설치하고 런타임 기본값과 노출 API를 출력해 확인했습니다.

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

스킬 문서의 v4/v5 Config Changes 항목은 실제 5.1.2 동작과 전부 일치했습니다. `clearMocks` 기본값 true, 기본 exclude 목록이 node\_modules와 .git으로 축소된 점, `poolOptions` 및 `describe.sequential` 제거, v5 신규 `vi.when`과 `vitest doctor`, 5.1의 last-failed 플래그까지 정확히 반영되어 있습니다. 구형 Vitest 지식을 가진 모델이 `poolOptions`나 `workspace` 설정을 작성하려 할 때 오류를 막아 줄 수 있는 내용입니다.

### antfu-upgrade-deps 실행: 고정 버전 유지와 빌드 전후 비교까지 이행

세 번째 c 세션에는 스킬이 설치된 원본 앱 사본을 제공하고 최신 버전 업그레이드 요청 한 문장과 `--ignore-scripts` 필수 규칙을 전달했습니다.

*실행 결과*

```
이 프로젝트의 의존성을 최신 버전으로 올려 주세요.
```

세션 실행에 앞서 동일 원본에서 taze 기본 동작을 먼저 확인했습니다. 모든 의존성이 `^` 없이 고정되어 있으면 taze는 기본 실행에서 갱신 대상을 0건으로 처리하며 고정 버전까지 조회하려면 `-l` 플래그를 넘겨야 합니다.

*[그림] 원본 사본에서 taze 21.3.0을 기본 옵션과 -l 옵션으로 각각 실행한 출력이며 파일 쓰기 플래그인 -w는 생략했습니다.*

스킬 문서에도 사용자가 요청하지 않으면 `^`나 `~`가 없는 고정 버전을 건드리지 말고 명시적 요청 시에만 `-l`로 포함하라는 규칙이 적혀 있습니다. c 세션은 5,481바이트 분량의 `antfu-upgrade-deps` SKILL.md 하나만 읽고 정의된 단계를 순서대로 수행했습니다.

- `npm outdated`가 빈 결과를 반환하자 스스로 `npm_config_ignore_scripts=true`를 설정한 뒤 `npx taze@latest` 21.3.0을 기본값과 `-l`로 각각 실행해 차이를 대조했습니다.
- 최신 버전 업그레이드 요청을 고정 버전 포함 지시로 해석해 `-l -w`로 갱신하되 `"vite": "8.4.1"`처럼 버전 고정 표기 방식은 그대로 유지했습니다. 의도적 버전 고정이었다면 되돌리겠다는 안내도 최종 응답에 명시했습니다.
- 메이저 업그레이드가 아닌데도 두 패키지의 CHANGELOG를 WebFetch로 조회한 뒤 Vite 8.4에서 변경되거나 제거된 `optimizeDeps.rollupOptions`와 `css.devSourcemap` 옵션을 현재 프로젝트가 사용하지 않는다고 보고했습니다. 해당 changelog 세부 문구는 별도로 재검증하지 않았습니다.
- `npm install`, `npm dedupe`, 재차 `npm install`을 모두 `--ignore-scripts`와 함께 실행하고 잠금 파일 변경분을 점검했습니다. 신규 추가 패키지는 Windows 전용 선택 의존성인 `napi-windows-process-start-time` 1개뿐이었고 WASM 관련 패키지인 `@emnapi/*` 3종, `@napi-rs/wasm-runtime`, `@tybys/wasm-util`, `tslib` 총 6개가 제거되었습니다.
- 업그레이드 전후 빌드를 각각 수행해 CSS 크기는 바이트 단위로 동일하고 JS 번들은 222.06 kB에서 221.54 kB로 감소했음을 확인했습니다. 비교용으로 만들었던 `.dist-before`와 `.package.json.before` 임시 파일은 작업 끝에 스스로 정리했습니다.
- 브랜치 생성, 커밋, `antfu-create-pr` 연계를 통한 PR 생성 단계는 세션의 git 금지 규칙에 따라 건너뛰었다고 밝히고 커밋 메시지로 `chore(deps): update dependencies`만 제안했습니다.

총 소요 시간은 147.8초, 도구 호출 19회, 토큰 72,744개였습니다. 변경된 파일은 `package.json` +2/−2줄과 `package-lock.json` +103/−161줄뿐이었고 재빌드 결과도 보고된 수치와 일치했습니다. 응답 말미에는 두 패키지 모두 이틀 전인 12월 2일에 배포되었으나 `minimumReleaseAge` 설정이 없어 그대로 반영했다는 점과 lint, typecheck, test 스크립트가 없어 빌드만 검증했다는 한계를 함께 기록했습니다. 무스킬 대조군을 두지 않았으므로 스킬 단독 효과로 단정할 수는 없으나 무시 목록 확인, 고정 버전 보존, changelog 대조, dedupe, 검증 범위 명시는 모두 SKILL.md의 절차 항목과 정확히 부합했습니다.

### Vue 스킬 구성과 별도 비교 안내

이 저장소의 vue 스킬은 파일 5개, 18.7KB로 작으며 Vue 3.5 기준 표기와 선호 규칙 다섯 줄, 참조 문서 3개로 이루어져 있습니다. 선호 규칙은 TypeScript 사용, `<script setup lang="ts">`, 깊은 반응성 불필요 시 `ref` 대신 `shallowRef` 사용, Composition API 전용, Reactive Props Destructure 지양입니다. Vue 컴포넌트 구현 A/B 비교는 같은 시리즈의 [vue-skills 글](2026-12-04-vue-skills.html)에서 vuejs-ai/skills 대상으로 수행했으므로 본 검증에서는 생략했습니다. Anthony Fu 본인의 스킬 팩이 자체 vue 스킬 대신 vuejs-ai 스킬을 채택한 배경도 해당 글과 함께 참고할 수 있습니다.

## 기존 위키 수록 스킬들과의 파생 및 역할 비교

수작업 스킬 중 두 개는 외부 저장소에서 파생되었습니다. `antfu-query`는 [mattpocock-skills](2026-12-04-mattpocock-skills.html)의 grilling을, `antfu-create-pr`는 moeru-ai/airi의 create-pr를 수정한 버전입니다. 2026-09-25까지는 slidev, vueuse, tsdown, turborepo, Vercel web-design-guidelines 등 외부 스킬 사본도 함께 보관하다가 PR #39에서 일괄 삭제했으나 skills.sh 집계 페이지에는 여전히 삭제된 스킬까지 합산된 24개 목록, 예컨대 vue-best-practices 23.4K와 web-design-guidelines 19.3K가 노출됩니다. 테스트 작성 방식에서는 [Superpowers](2026-12-04-superpowers.html)가 실패 선행 확인 회귀 테스트를 강제한 것과 달리 본 검증의 두 세션은 구현 코드에 사후 변이를 가해 검증했습니다. `antfu-simplify`는 변경량을 줄인다는 점에서 [ponytail](2026-12-01-ponytail.html)과 맞닿아 있으나 ponytail이 작성 전 기존 코드 탐색을 유도하는 반면 `antfu-simplify`는 작성된 diff 조각을 하나씩 빼며 테스트를 재실행하는 사후 감축 방식이며 이번에는 실행하지 않았습니다.

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 생성 스킬마다 기준 도구 버전, 생성 날짜, 원본 문서 커밋 SHA를 명시해 내 프로젝트 버전과의 정합성 및 노후도를 사용자가 직접 판별할 수 있습니다.
- vitest 스킬의 v5 설정 변경 명세는 실제 5.1.2 패키지와 완전히 일치해 구형 `poolOptions`나 `workspace` 설정 혼입을 막는 용도로 유효합니다.
- `antfu-upgrade-deps`는 5,481바이트의 간결한 분량 안에 단계별 완료 조건을 명확히 정의해 고정 버전 보존과 검증 범위 보고를 누락 없이 이행하게 만들었습니다.
- 15개 전체가 훅이나 설치 스크립트 없는 순수 마크다운 문서여서 `--skill` 플래그로 필요한 항목만 선별 설치하기 간편합니다.

### 아쉬운 점과 한계

- 평이한 컴포넌트 단위 테스트 과제에서는 vitest 스킬이 코드 품질 차이를 만들지 못했고 참조 문서 열람으로 토큰만 21% 더 소모했습니다, 1회 실험 기준.
- 문서 저장소 main 브랜치를 그대로 요약하기 때문에 안정판 사용자에게 미출시 Nuxt 5나 VitePress 2 알파 기준 지침이 주입되며 프로젝트의 `package.json` 버전을 자동 판별하지 못합니다.
- 스킬 갱신이 메인테이너의 수동 재생성에 의존하고 `check` 명령도 생성 SHA 대비 노후도를 검사하지 않아 vitest 기준 48커밋의 문서 변경분이 누락되어 있습니다.
- README 표의 생성 스킬 수 8개와 `meta.ts`의 9개 불일치, AGENTS.md의 `Projects: Vue, Nuxt, Vite, UnoCSS` 구형 목록, 대상 스킬이 없는 `instructions/tsdown.md` 잔존 등 저장소 내부 문서 정합성이 일부 어긋나 있습니다.

> **주의: 기준 버전 괴리와 GitHub 쓰기 동작 및 미고정 @latest 실행 주의**
>
> nuxt와 vitepress 스킬은 npm 안정판보다 앞선 5.0.0-0, 2.0.0-alpha.20 기준이므로 Nuxt 4나 VitePress 1 프로젝트에서는 SKILL.md 첫머리의 기준 버전부터 확인해 제외해야 합니다. `antfu-create-pr`는 브랜치 푸시와 PR 생성 후 CI 통과까지 최대 3회 자동 수정 푸시를 수행하며 PR 본문에 사용자 프롬프트 요약인 User prompts 항목을 기재하라고 지시하므로 사내 저장소에서는 민감 맥락 노출 여부를 먼저 점검해야 합니다. 동봉된 첨부 스크립트는 `gh auth token`으로 GitHub 비공식 업로드 엔드포인트에 파일을 전송하며 `antfu-upgrade-deps`는 버전이 고정되지 않은 `npx taze@latest`를 호출합니다. skills.sh 보안 감사는 vitest에 Pass 3개, `antfu-create-pr`와 `antfu-upgrade-deps`에 Snyk Warn을 부여했으며 `npx skills add` 실행 시 텔레메트리 차단을 위해 `DISABLE_TELEMETRY=1` 또는 `DO_NOT_TRACK=1` 지정을 권합니다.

## 실무 활용 시나리오와 선별 가이드

### 메이저 버전 이주 중인 Vite 및 Vitest 프로젝트, 아이디어

Vitest 4에서 5로, 또는 Rolldown 기반 Vite 7에서 8로 넘어가는 작업처럼 설정 키가 대폭 바뀐 구간에서는 vite와 vitest 스킬이 구형 설정 사용을 억제할 수 있습니다. 기본 설정만 다룬 이번 실험에서는 차이가 없었으므로 설정 마이그레이션 과제에서 별도 확인이 필요합니다.

### 버전 고정 정책을 유지하는 프로젝트의 의존성 갱신, 직접 확인

`antfu-upgrade-deps`는 고정 버전 표기를 보존하면서 changelog 대조와 전후 빌드 크기 비교로 갱신 근거를 명확히 남겼습니다. 현대화 프로젝트처럼 버전을 의도적으로 묶어 둔 저장소에서 변경 이력을 투명하게 관리할 때 유용하며 마지막 PR 단계만 팀 규칙에 맞춰 조정하면 됩니다.

### 외부 스킬 도입 전 SKILL.md 기준 버전 사전 대조, 직접 확인

SKILL.md 첫머리의 `based on` 표기를 프로젝트 `package.json` 및 npm latest 버전과 대조하는 데는 몇 분이면 충분합니다. 이번 nuxt와 vitepress의 미출시 버전 괴리도 이 절차로 발견했으며 버전이 어긋나는 스킬은 설치 대상에서 빼는 편이 안전합니다.

### 사내 공통 라이브러리용 문서 요약 스킬 생성 템플릿, 아이디어

저장소 파이프라인 자체가 재사용 가능한 생성 템플릿으로 설계되어 있어 사내 공통 컴포넌트 문서 저장소를 `meta.ts`에 등록하면 동일한 구조의 스킬을 추출할 수 있습니다. 다만 PR #49 사례처럼 자동 요약된 코드 예제가 틀릴 수 있으므로 사람 리뷰를 거치고 `GENERATION.md`의 SHA로 갱신 주기를 관리해야 합니다.

## 검토 결론과 선별 설치 방법

antfu/skills의 생성 스킬 9개는 특정 시점의 공식 문서 기본 브랜치를 에이전트가 요약해 둔 정적 사본입니다. 기준 버전과 원본 커밋이 투명하게 적혀 있다는 장점과 npm 안정판과의 버전 괴리 및 수동 갱신 지연이라는 단점이 모두 이 구조에서 비롯됩니다. 평이한 Vitest 테스트 작성에서는 무스킬 세션과 결과 차이가 없었으나 수작업 절차 스킬인 `antfu-upgrade-deps`는 체계적인 검증 흐름을 보여주었습니다. 최신 메이저 버전을 쓰는 Vue 및 Vite 프로젝트라면 vite, vitest, `antfu-upgrade-deps`만 골라 설치하기를 권하며 Nuxt 4나 VitePress 1 안정판 환경에서는 해당 스킬의 기준 버전부터 반드시 확인해야 합니다.

```
npx skills add antfu/skills --skill vitest --skill antfu-upgrade-deps
head -25 .claude/skills/vitest/SKILL.md   # "based on" 줄과 내 버전 비교
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro, Node 22.23.3, npm 10.9.9, skills CLI 1.9.1, corepack 기반 pnpm 12.8.1 |
| 설치 및 초기 실행 시간 | 스킬 15개 설치 2.4초, 저장소 개발 의존성 `corepack pnpm install --ignore-scripts` 9초 및 node\_modules 144MB |
| 라이선스 및 스타 | MIT, 스타 6,114개, 포크 343개 (2026-12-04), skills.sh 누적 설치 398.1K |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/antfu-skills`, 전체 이력 클론 3.4MB이며 개발 의존성과 `sources/vitest` 86MB 포함 시 235MB |
| 하위 세션 조건 | Claude Opus 5.5 독립 하위 세션 3개 각 1회 구동. a 117.9초+13.0초, b 108.2초+13.3초, c 147.8초 소요. 초기 동시 실행 한도(20) 도달로 12:55, 12:57, 12:57에 순차 시작 |
| 폴더 밖에 남은 것 | 없음. pnpm 스토어와 corepack 및 npm 캐시는 가짜 HOME인 `work/antfu-skills/home` 564MB와 기본 캐시에만 기록됨. scratchpad 심볼릭 링크 3개는 종료 후 삭제했으며 b 세션이 일시 생성한 `arms/App.jsx.bak-b`도 세션 스스로 삭제함 |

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
