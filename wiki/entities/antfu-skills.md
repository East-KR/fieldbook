---
name: antfu-skills
description: antfu/skills. Anthony Fu(Vite·Vitest·Vue·Nuxt 메인테이너)의 에이전트 스킬 15개. 공식 문서에서 에이전트로 생성한 프레임워크 스킬 9개(vue, nuxt, pinia, vite, vitepress, vitest, unocss, pnpm, nitro)와 손으로 쓴 작업 스킬 6개(antfu, antfu-create-pr, antfu-issue-triage, antfu-query, antfu-simplify, antfu-upgrade-deps). 생성 방식(GENERATION.md SHA, instructions/), 스킬 기준 버전과 npm 안정판의 어긋남(Nuxt 5, VitePress 2 알파), vitest 스킬 유무 A/B(테스트 결과 차이 없음), antfu-upgrade-deps를 고정 버전 프로젝트에 돌린 결과를 볼 때 읽는다.
aliases: ["antfu/skills", "Anthony Fu skills", "앤서니 푸 스킬", "@antfu/skills", "antfu/skills-pack", "skills-npm", "skills experimental_sync", "antfu-upgrade-deps", "antfu-create-pr", "antfu-issue-triage", "antfu-query", "antfu-simplify", "vitest skill", "vue skill", "nuxt skill", "GENERATION.md", "taze"]
metadata:
  type: agent-skill
  repo: antfu/skills
  homepage: https://skills.sh/antfu/skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 테스트, Vue]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-antfu-skills, 2026-12-04-skills-cli, 2026-12-04-vitest]
  goals: [framework-skills, dev-workflow]
  use_when: "Vite 8·Vitest 5·Nitro v3·pnpm 12처럼 최신 메이저로 옮기는 Vue·Vite 프로젝트에서 바뀐 설정·API를 에이전트에 알려 줄 때(vitest v5 변경 목록은 5.1.2와 일치). 고정 버전 프로젝트의 의존성 올리기를 근거(changelog, 빌드 비교)와 함께 맡길 때(antfu-upgrade-deps)."
  avoid_when: "모델이 이미 아는 흔한 작업(Vitest 단위 테스트 작성)에 효과를 기대할 때: 스킬 없는 세션과 결과가 같았고 토큰만 21% 더 들었다. Nuxt 4·VitePress 1 같은 안정판 프로젝트에 nuxt·vitepress 스킬을 그대로 넣을 때: 미출시 Nuxt 5, VitePress 2 알파 기준이다."
  install_risk: low
  cost: "skills CLI로 15개 설치 2.4초·158파일 1.1MB. vitest 과제 1턴 스킬 목록 117.9초·71,252토큰 대 스킬 없음 108.2초·58,734토큰(+21%). antfu-upgrade-deps 147.8초·도구 19회·72,744토큰."
  evidence: one-run
---

## Current picture

- Anthony Fu의 스킬 레포다. `skills/` 15개(파일 158개, 1.1MB)가 전부이고 훅·설치 스크립트·텔레메트리는 없다. 커밋 0ecc25a(2026-11-27), 별 6,114, 포크 343, MIT. README는 "proof-of-concept"이고 실제 성능을 충분히 시험하지 않았다고 적는다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 생성 스킬 9개는 공식 문서 저장소를 `sources/`에 받아 에이전트가 `AGENTS.md` 지침대로 요약해 만든다. 만든 시점의 원본 SHA를 `GENERATION.md`에 적고, 갱신은 `git diff <SHA>..HEAD -- docs/`를 보고 에이전트를 다시 돌릴 때만 일어난다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 기준 버전이 npm 안정판과 어긋난다: nuxt 스킬은 Nuxt 5.x(`5.0.0-0`, npm에 5.x 없음, latest 4.7.1), vitepress 스킬은 2.0.0-alpha.20(npm latest 1.6.4). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- vitest 스킬 A/B(같은 모델 하위 세션 흉내, 각 1회): "주문일 기간 필터가 제대로 거르는지 테스트를 붙여 주세요. 테스트는 Vitest로 써 주세요." 두 세션 모두 jsdom+Testing Library로 `App`을 렌더하고 `vi.mock`으로 데이터를 바꿨고, 같은 의존성 4개·같은 설정 한 줄을 넣었다. 돌연변이 9개를 둘 다 9/9 잡았다. 스킬 쪽은 18,765바이트를 더 읽고 토큰 +21%. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- antfu-upgrade-deps를 의존성이 모두 고정된 예제에 돌리자 taze 기본값(`resolved: []`)과 `-l` 결과를 비교하고, "최신으로"를 고정 버전 포함으로 해석해 vite 8.3.8→8.4.1, `@vitejs/plugin-react` 6.3.0→6.3.1로 올렸다(고정 방식 유지). changelog, dedupe, 빌드 전후 비교까지 했고 git·PR 단계는 세션 규칙 때문에 건너뛰었다고 밝혔다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: 스킬은 내 프로젝트 버전을 보지 않는다. SKILL.md 첫머리 "based on" 줄을 내 package.json과 맞춰 보고 넣는다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Generation and updates, Version drift, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 목표 framework-skills: Vue·Vite 생태계 스킬 중 기준 버전·원본 커밋을 밝히는 드문 형태라 버전 대조가 쉽다. 다만 흔한 Vitest 테스트 과제에서는 스킬 없는 기준과 차이가 없었다(테스트 방식·의존성·설정 동일, 돌연변이 9/9 동일, 1회). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (판정) vitest 스킬의 v5 변경 설명(`clearMocks` 기본 true, `poolOptions`·`describe.sequential` 제거, `vi.when`, `vitest doctor`)은 실제 5.1.2와 맞았다. 설정을 바꾸는 마이그레이션 과제에서 값이 있을 것으로 보지만 이번에는 시험하지 않았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (판정) Nuxt 4·VitePress 1 프로젝트에는 nuxt·vitepress 스킬을 넣지 않는 편이 낫다. 미출시 Nuxt 5와 VitePress 2 알파 기준이다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (판정) 목표 dev-workflow: antfu-upgrade-deps는 짧은 SKILL.md(5,481바이트)로 고정 버전 규칙, changelog 확인, dedupe, 검증 범위 밝히기를 지키게 했다(147.8초, 1회). 스킬 없는 비교는 하지 않아 기준선보다 낫다고 단정할 수는 없다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (판정) Vue 컴포넌트 작업용 스킬 비교는 [[vue-skills]]를 본다. Anthony Fu의 스킬 팩 `@antfu/skills`도 Vue 스킬로 자기 vue 대신 vuejs-ai 쪽을 넣었다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (판정) install_risk low: 설치는 프로젝트 안 Markdown 복사뿐이다. antfu-create-pr는 사용할 때 브랜치 푸시·PR 생성·CI 수정 푸시를 하고 업로드 스크립트가 `gh auth token`을 쓴다. 주의점은 [[cautions-low-2]] 315번(미출시 버전 기준 생성 스킬)·316번(PR 본문의 사용자 요청과 업로드 스크립트)·317번(`npx taze@latest`)·318번(레포 `prepare`, 포크해 고치는 사람만). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## What it is

- 손으로 쓴 스킬 6개: `antfu`(프로젝트 관례: 파일 단일 책임, `types.ts` 분리, 자동 import 끄기, 경로 별칭 새로 만들지 않기, Vitest는 `describe`/`it`, `@antfu/eslint-config`에 `antislop: true`, 커밋 전 `nr ci`), `antfu-create-pr`, `antfu-issue-triage`, `antfu-query`(mattpocock grilling을 고침), `antfu-simplify`(diff 조각을 빼 보는 ablation study), `antfu-upgrade-deps`(2026-11-27 추가). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 생성 스킬 9개: SKILL.md는 목차 표, `references/`에 주제당 파일 하나(접두사 core-, features-, advanced-, best-practices-). vitest는 참조 19개·110KB, nuxt 18개·148KB, pnpm 19개·151KB, vue 3개·18.7KB. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- README 생성 표는 8개(nitro 빠짐), `meta.ts`는 9개. `AGENTS.md`는 아직 "Projects: Vue, Nuxt, Vite, UnoCSS"라고 적고, 대응하는 소스가 없는 `instructions/tsdown.md`가 남아 있다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 함께 오는 실행 파일은 `antfu-create-pr/scripts/upload-github-attachment.sh` 하나(오래된 gh용 첨부 업로드 대안). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 2026-09-25 PR #39로 남의 스킬 사본(slidev, vueuse, tsdown, turborepo, web-design-guidelines 등)을 지웠다. skills.sh는 2026-12-04에도 24개(398.1K 설치)로 보여 준다: vitest 50.6K, vite 43.6K, vue 37.5K, nuxt 25.3K, pnpm 23.7K, … antfu-upgrade-deps 80. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 권장 설치는 스킬 팩 `@antfu/skills`(skills-npm 또는 `skills experimental_sync -y`를 `prepare`에). 팩 0.1.3은 antfu 스킬 5개(upgrade-deps 없음)와 mattpocock, vuejs-ai, onmax/nuxt-skills, anthropics frontend-design, vercel-labs agent-browser 등을 나열하고 생성 프레임워크 스킬은 넣지 않았다. README: "The pack tracks each upstream's default branch". [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Generation and updates

- `scripts/cli.ts`: `init`(`git clone --filter=blob:none`로 `sources/<project>`), `sync`(`git fetch` 뒤 `git reset --hard origin/HEAD`), `check`(원격보다 몇 커밋 뒤처졌는지), `cleanup`. 레포 `prepare`는 `simple-git-hooks && node scripts/cli.ts init -y && skills-npm`라 `pnpm install`만으로 문서 저장소 9개를 받는다(레포를 포크·클론하는 사람에게만 해당). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 생성은 "Generate skills for <project>"를 에이전트에게 시키는 것이다. `AGENTS.md`: 설치·시작 안내와 LLM이 이미 아는 내용은 빼고, 문서를 그대로 옮기지 말고 다시 쓰고, 파일 끝에 원본 링크를 주석으로. `instructions/vitest.md`는 세 줄(TypeScript 선호, `vi.mock`, `expect.soft`). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- PR #40(2026-09-28, antfubot)이 9개를 한꺼번에 다시 맞췄고 본문에 "This PR was created with the help of an agent."라고 적혔다. 커밋 85개 중 Anthony Fu 63, Anthony Bot 11. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- PR #49(2026-11-11, 외부 기여)는 nuxt 스킬의 틀린 예제(한 번만 계산되는 경로 키, Vite 8에서 없어진 객체 형태 `manualChunks`)를 고쳤다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `node scripts/cli.ts check`는 막 받은 `sources/vitest`에 "All sources are up to date"를 냈다. 받아 둔 사본과 원격만 비교하고 GENERATION.md SHA와는 비교하지 않는다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `git diff --shortstat a5022655de04ec3581026dac16b11251e4b6d40d..HEAD -- docs/` → 73 files, +1944/−360, 48커밋(vitest 스킬 생성 2026-10-23 이후). 스킬에 `vi.useFakeRandom`, `--replay-seed`는 0회. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Version drift

- 2026-12-04 기준 (스킬 기준 / 생성일 / 그 뒤 원본 커밋 / npm latest): vue 3.5 / 09-25 / 4 / 3.5.47; vite v8.3.5 / 11-05 / 137 / 8.4.1; vitest 5.1.0-beta.1 / 10-23 / 166 / 5.1.2; nuxt 5.0.0-0 / 11-05 / 367 / 4.7.1; vitepress 2.0.0-alpha.20 / 09-25 / 34 / 1.6.4; nitro 3.0.260903 / 09-25 / 311 / 3.0.261103-rc; pnpm 12.18 / 11-05 / 26 / 12.26.0; pinia 4.0.3 / 09-25 / 35 / 4.1.0; unocss 66.10.5 / 09-25 / 93 / 66.13.0. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- nuxt 스킬 첫머리: "Nuxt 5 makes many former experimental flags the default", 서버 유틸은 `nuxt/server`에서 import하고 기본 자동 import 없음. nuxt/nuxt main의 `packages/nuxt/package.json`은 `5.0.0-0`. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- skills CLI의 `skills-lock.json`은 스킬마다 레포 커밋(0ecc25a…)과 `computedHash`를 적어 설치를 고정한다. 내용이 설명하는 도구 버전과 내 프로젝트 버전을 맞추는 장치는 없다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## How to run

- `env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add antfu/skills --agent claude-code --skill '*' -y < /dev/null` → 2.4초, `.claude/skills/` 15개, 레포와 `diff -r` 동일. 요약은 `./.agents/skills/`라고 표시하지만 `.claude/skills/`만 생겼다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- 레포 생성 도구: `corepack pnpm install --ignore-scripts`(pnpm 12.8.1, 9초, node_modules 144MB), `git clone --filter=blob:none https://github.com/vitest-dev/vitest sources/vitest`(6초, 86MB), `node scripts/cli.ts check`. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- vitest 사실 확인: 작업 폴더에 `vitest@5.1.2`를 `--ignore-scripts`로 넣고 `configDefaults`, `vi.when`, `describe.sequential`, `aroundEach`, `expect.unreachable`, `vitest --help`를 찍었다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `npx -y taze@21.3.0 major` → "dependencies are already up-to-date", `-l` → vite 8.3.8→8.4.1(minor), `@vitejs/plugin-react` 6.3.0→6.3.1(patch). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Observed results

- 하위 세션 방식: 같은 모델(Claude Opus 5.5) 하위 세션 흉내, 스킬 15개 이름·설명 목록(3,638바이트)과 "SKILL.md를 읽고 따른다", "이 프로젝트 `.claude/skills/`만 쓴다". 경로는 scratchpad 심볼릭 링크 `proj-5221/a|b|c`로 줬지만 Vitest·taze 출력에 실제 경로 `work/antfu-skills/arms/…`가 보였다. Agent 도구 동시 실행 한도(20)로 두 번 거부돼 세 세션을 따로 시작했다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- vitest A(스킬 목록): vitest만 골라 SKILL.md, `core-config.md`, `advanced-environments.md`, `features-mocking.md` 앞 80줄(18,765바이트)을 읽었다. antfu 스킬은 열지 않았다. 1턴 117.9초, 도구 14회, 71,252토큰, 테스트 8개. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- vitest B(스킬 없음): 1턴 108.2초, 도구 11회, 58,734토큰, 테스트 10개. 백업 파일을 프로젝트 바로 위 폴더에 만들었다 지웠고 `git diff --stat`을 한 번 실행했다(둘 다 답장에서 스스로 밝힘). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 공통: `vitest` 5.1.2, `jsdom` 31.0.1, `@testing-library/react` 16.3.3, `@testing-library/dom` 10.4.2를 정확한 버전으로, `vite.config.js`에 `test: { environment: 'jsdom' }`, `vi.mock('./data/orders.js', …)`로 경계 날짜를 넣은 테스트 데이터, `afterEach(cleanup)`, `App.jsx` 무변경. A는 `test`/`test.each`, B는 `it`/`it.each`. 둘 다 `test.for`(스킬 권장), `expect.soft`(생성 지침)를 쓰지 않았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 실패 확인: 둘 다 TDD 순서가 아니라 통과시킨 뒤 `sed`로 필터를 망가뜨려 실패를 봤다(A 3가지, B 5가지, 모두 실패). `scripts/mutate.py` 돌연변이 9개(경계 `>=`/`<=`, 조건 무시, OR, 월 단위 비교, 입력 바뀜 등)는 둘 다 9/9. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 두 세션 모두 "시작일이 종료일보다 늦으면 0건이 맞나"를 물었고 같은 답("0건이 맞으니 테스트에 넣어 달라")에 13.0초·13.3초로 케이스 하나를 더했다(최종 9개, 11개). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- antfu-upgrade-deps 세션(C): SKILL.md만 읽고 `npm outdated`, `npx taze@latest`(21.3.0) 기본·`-l`, CHANGELOG 2개 WebFetch, `taze major -l -w`, `npm install`/`npm dedupe`/`npm install`(모두 `--ignore-scripts`), 잠금 파일 변화 확인(`napi-windows-process-start-time` 추가, WASM 관련 6개 제거), 빌드 전후 비교(CSS 동일, JS 222.06→221.54 kB), 임시 파일 정리. 147.8초, 도구 19회, 72,744토큰. 바뀐 파일은 `package.json` +2/−2, `package-lock.json` +103/−161. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Limits and gotchas

- 생성 스킬은 문서 main 기준 스냅숏이라 안정판보다 앞서거나(Nuxt 5, VitePress 2 알파) 만든 뒤 바뀐 문서를 모른다(vitest docs 48커밋). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `check`는 스킬이 오래됐는지 알려 주지 않는다(원격 대비 받아 둔 사본만 비교). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 자동 생성 예제도 틀릴 수 있다(PR #49). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- antfu-upgrade-deps 규칙 "leave pinned versions … alone unless the user asks (`-l` includes them)" 때문에 고정 버전 프로젝트에서는 요청 해석에 따라 결과가 갈린다. 이번 세션은 "최신으로"를 고정 버전 포함으로 보고 답장에 밝혔다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 한 번씩 돌린 결과이고 실제 Claude Code 런타임이 아니라 흉내다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Security and privacy

- `upload-github-attachment.sh`는 `GH_TOKEN`/`GITHUB_TOKEN` 또는 `gh auth token`으로 파일을 `https://uploads.github.com/user-attachments/assets`에 POST한다(주석: "Undocumented endpoint, observed from the web UI upload flow"). 토큰은 출력하지 않는다. 코드로만 확인. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- antfu-create-pr는 브랜치 푸시, `gh pr create`, CI 실패 시 최대 3번 수정 푸시, PR 본문 "## User prompts"(모델·하네스와 사용자가 한 말 요약, 비밀값은 빼라고 함)를 시킨다. 실행하지 않았다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- antfu-issue-triage는 승인 전 읽기만, 댓글 끝에 "🤖 *Automated by an agent.*". antfu-upgrade-deps는 `npx taze@latest`(버전 고정 없음)를 실행한다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- skills.sh 보안 감사(2026-12-04): vitest Pass/Pass/Pass, antfu-create-pr·antfu-upgrade-deps는 Snyk Warn. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- `antfu` 스킬은 새 프로젝트에 `prepare`로 skills-npm(설치마다 원격 스킬을 받음)과 pre-commit 전체 `ci`를 권한다. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Use cases

- 고정 버전 프로젝트의 의존성 올리기를 근거와 함께 맡기기(해 봤다, antfu-upgrade-deps). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- 스킬을 들이기 전 SKILL.md "based on" 줄과 package.json·npm latest 대조(해 봤다, nuxt·vitepress 어긋남 발견). [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (아이디어) Vitest 4→5, Vite 7→8처럼 설정이 바뀐 메이저 이전에 vite·vitest 스킬 넣기. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- (아이디어) 레포를 템플릿으로 사내 공통 컴포넌트 문서에서 스킬 생성, GENERATION.md SHA로 갱신 관리. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]

## Related

- [[vue-skills]] (Vue 스킬 비교, 팩이 고른 vuejs-ai 스킬), [[mattpocock-skills]] (antfu-query 원본 grilling, 팩에 포함), [[vercel-agent-skills]] (web-design-guidelines 사본을 들고 있다가 지움), [[superpowers]] (TDD 순서 비교), [[ponytail]] (antfu-simplify와 겹치는 diff 줄이기), [[anthropic-skills]] (팩의 frontend-design), [[agent-skills]], [[claude-code]]. [source: 2026-12-04-antfu-skills | as-of: 2026-12-04]
- [[vitest]] — 스킬 없는 세션 셋도 "Vitest로" 한 줄 요청에 같은 조합(jsdom + Testing Library + `vi.mock`)을 스스로 골랐다. 결과를 바꾼 것은 요청 문장(엣지 케이스)과 환경(jsdom 대 Browser Mode)이었다(각 1회). [source: 2026-12-04-vitest | as-of: 2026-12-04]
