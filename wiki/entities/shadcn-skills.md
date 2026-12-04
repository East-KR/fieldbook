---
name: shadcn-skills
description: shadcn/ui 레포(shadcn-ui/ui)에 든 공식 에이전트 스킬 두 개, `shadcn`(CLI·레지스트리·컴포넌트 규칙, 불러올 때 `shadcn info --json` 주입)과 `migrate-radix-to-base`(Radix 래퍼를 Base UI로 점진 이전, `.migration/` 보고서). 같은 예제 앱에서 스킬 있음/없음으로 돌린 shadcn 전환 A/B, Radix→Base UI 이전 실행, Tailwind v4가 `.claude/skills`를 훑어 CSS가 커지는 문제, shadcn MCP 서버와의 관계를 볼 때 읽는다.
aliases: ["shadcn", "shadcn/ui", "shadcn-ui", "shadcn-ui/ui", "shadcn skill", "shadcn 스킬", "shadcn/skills", "shadcn CLI", "npx shadcn@latest", "shadcn info --json", "shadcn docs", "shadcn add --dry-run", "shadcn mcp", "shadcn MCP", "migrate-radix-to-base", "Radix to Base UI", "Radix→Base UI", "Base UI", "@base-ui/react", "base-nova", "radix-nova", "new-york", "components.json", ".migration", "golden pair", "cn package", "npx skills add shadcn/ui"]
metadata:
  type: agent-skill
  repo: shadcn-ui/ui
  homepage: https://ui.shadcn.com/docs/skills
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 디자인 시스템, React, MCP]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-shadcn-skills]
  goals: [framework-skills, ui-design]
  use_when: "화면을 shadcn/ui로 옮기거나 컴포넌트를 더할 때(스킬 세션은 CLI로 지금 레지스트리의 Base UI·`base-nova`를 받았고, 스킬 없는 세션은 기억으로 옛 `new-york`·Radix를 써넣었다). shadcn+Radix 래퍼를 Base UI로 하나씩 옮길 때 `migrate-radix-to-base`(먼저 멈춰 묻고, 팀 수정 폭 448px을 지켰다)."
  avoid_when: "의존성을 늘리지 않을 작은 모달·표 작업(기준선 네이티브 `<dialog>`는 +48줄·의존성 0, shadcn 전환은 +660줄·의존성 8·node_modules 195MB). 기존 앱에 Tailwind를 붙이는 일(스킬이 다루지 않음). 프로젝트 범위에 깔고 Tailwind v4에 `@source not` 설정을 하지 않을 때(CSS +65%)."
  install_risk: medium
  cost: "설치 3.4초·420KB, shadcn 전환 488.6초·150,267토큰·+660줄 대 스킬 없음 387.4초·95,526토큰·+543줄(node_modules 195MB 대 57MB), Radix→Base UI 이전 100.4초+267.6초(각 1회)"
  evidence: one-run
---

## Current picture

- shadcn/ui 레포 `skills/`에 스킬 두 개가 있다: `shadcn`(파일 22개, 마크다운 147,795바이트, SKILL.md 299줄)과 `migrate-radix-to-base`(파일 10개, 176,645바이트). MIT, 별 129,909(2026-12-04), 분석 커밋 4057453. 훅·바이너리·플러그인은 없다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn` 스킬은 `user-invocable: false`, `allowed-tools: Bash(npx shadcn@latest *)` 등이고, 본문 `!`npx shadcn@latest info --json``으로 불러올 때 프로젝트 설정을 주입한다. 컴포넌트 작업 전 `shadcn docs`로 문서 URL을 받아 읽고, `add --dry-run`으로 미리 보고, 레지스트리를 추측하지 말라고 시킨다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- A/B(같은 모델 하위 세션 흉내, 1회씩, `order-admin`에 "표와 취소 확인 모달을 shadcn/ui로"): 스킬 쪽은 shadcn CLI를 9번 돌려 Base UI·`base-nova`를 받았고(488.6초, 도구 47회, 150,267토큰), 스킬 없는 쪽은 CLI 없이 기억으로 `new-york`·Radix 컴포넌트를 써넣었다(387.4초, 23회, 95,526토큰). 모달 동작은 둘 다 같은 headless 시나리오를 통과했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base`는 alert-dialog 이전 요청에 "button이 아직 Radix"라며 먼저 멈춰 물었고, 답을 받은 뒤 button→alert-dialog 순서로 커밋 2개, `git merge-file` 3-way 병합, `.migration/*.md` 보고서를 남겼다. 팀이 바꾼 폭(448px)과 모달 동작이 이전 뒤에도 같았다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: Tailwind v4가 프로젝트의 `.claude/skills/` 마크다운까지 훑어 CSS가 32.11 kB → 53.05 kB(+65%)로 늘었다. `@source not "../.claude";`로 해결된다. 또 스킬은 `npx shadcn@latest`를 확인 없이, 버전 고정 없이 실행하게 허용한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Migration run, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 라이브러리를 지금 판으로 쓰게 하는 효과가 분명했다: 스킬 세션은 shadcn CLI를 9번 돌려 현재 기본인 Base UI·`base-nova`와 `cn` 패키지를 받았고, Base UI `AlertDialogAction`이 모달을 닫지 않는 것을 문서로 확인해 열림 상태를 직접 관리했으며 취소 뒤 포커스를 그 행으로 돌렸다. 스킬 없는 세션은 CLI 없이 기억으로 옛 `new-york`·Radix를 썼다. 모달 동작은 둘 다 같은 headless 시나리오를 통과했다(1회씩). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (판정) `migrate-radix-to-base`는 점진 이전에 맞다: button이 아직 Radix인 것을 보고 변경 없이 먼저 물었고, 답 뒤 컴포넌트별 커밋 2개·`git merge-file` 3-way 병합·`.migration/` 보고서를 남기며 팀 수정 폭 448px과 모달 동작을 지켰다(100.4초 + 267.6초, 1회). changelog의 60개 넘는 컴포넌트 규모 주장과는 견주지 못했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (판정) 무게와 부작용이 있다: shadcn 전환은 기준선 네이티브 `<dialog>`(+48줄, 의존성 0)보다 +660줄·의존성 8·`node_modules` 195MB(CLI 패키지 `shadcn`이 앱 런타임 의존성으로 들어감)이고, 스킬을 `.claude/skills`에 두면 Tailwind v4가 스킬 마크다운의 클래스까지 훑어 CSS가 32.11 → 53.05 kB가 된다(`@source not "../.claude";`로 해결, [[cautions-low-2]] 312번). 스킬 빠른 참조의 `--preset base-nova`는 CLI 4.24.0에서 실패했다(1회). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (판정) 같은 예제 앱의 디자인 스킬과 역할이 다르다: [[anthropic-skills]] frontend-design·[[ui-ux-pro-max]]·[[taste-skill]]이 모양과 범위를 다루는 데 비해 이 스킬은 라이브러리 사용법이고 모양은 레지스트리 프리셋을 따른다. 스킬 세션은 기본 Geist(한글 없음)를 지우고 Pretendard로 맞춰, 한글을 다루지 않은 다른 디자인 스킬들과 달리 한국어 화면을 챙겼다(1회). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04] [source: 2026-12-04-ui-ux-pro-max | as-of: 2026-12-04]
- (판정) install_risk medium(기준 2, 실행 때 `@latest`): 모델이 스스로 부르는 `shadcn` 스킬이 `allowed-tools: Bash(npx shadcn@latest *)`와 로드 때 `npx shadcn@latest info --json` 주입으로 npm 최신 CLI를 버전 고정·확인 없이 실행하고, CLI 안의 `npm install`은 설치 스크립트를 막지 않는다([[cautions-medium-2]] 141번). `owner/repo` GitHub 레지스트리를 쓸 때만 `gh`의 저장된 인증을 쓴다([[cautions-low-2]] 311번). 낮추는 법: 주입·허용 명령을 `npx shadcn@<버전>`으로 고치고 `.npmrc`에 `ignore-scripts=true`(이번 설정), skills CLI 사용 기록은 `DISABLE_TELEMETRY=1`. 스킬 세션이 프로젝트 밖 임시 폴더에 파일 8개를 쓴 것(294번)은 스킬이 시킨 일이 아니었다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (판정) 비용은 스킬 없는 쪽보다 컸다: 488.6초·도구 47회·150,267토큰 대 387.4초·23회·95,526토큰(시간 약 1.3배, 토큰 약 1.6배, 1회). 그 몫으로 문서 확인·`add --dry-run`·현재 레지스트리 판을 얻는다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## What it is

- `shadcn` 스킬 첫 커밋은 2026-02-26(b9b30a2 "feat: add shadcn skills"), 2026-12-03까지 커밋 32개. 공개 소개는 changelog "March 2026 - shadcn/cli v4"(2026-03-06)와 `/docs/skills`. `allowed-tools`는 2026-03-17(632e2c0)에 들어왔다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base`는 2026-07-03(f3e7de1) 추가, changelog "July 2026 - Base UI as the Default"(2026-07-02)가 "코드모드 대신 스킬"을 택한 이유(사용자가 고친 컴포넌트는 코드모드가 깨뜨림)를 설명한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn` 스킬 구성: SKILL.md, `rules/*.md` 7개(Incorrect/Correct 짝), 참고 문서 6개(`cli.md`, `registry.md`, `customization.md`, `mcp.md`, `design-system.md`, `design-system-page.md`), `evals/evals.json`(문항 10개, 기대 항목 5~12개), `scripts/showcase-coverage.mjs`(53줄, 네트워크 없음), `agents/openai.yml`. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 컴포넌트 선택 표는 확인 모달에 `AlertDialog`를 지정한다(`Overlays | Dialog (modal), Sheet, Drawer, AlertDialog (confirmation)`). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `migrate-radix-to-base` 절차: 사전 점검(`shadcn info --json`, 패키지 매니저, 깨끗한 git·브랜치, 빌드 기준선) → 골든 페어(`https://ui.shadcn.com/r/styles/radix-<style>/<component>.json`와 `base-<style>` 원본 비교, 고친 파일은 `git merge-file user radix-golden base-golden`) → 점진 모드(`<component>-base.tsx` 후 이름 되돌리기, 마지막 래퍼 뒤 `components.json` 전환·Radix 제거) → `.migration/<component>.md`(Changed, Left alone, Behavior changes, Verify by hand). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 규칙: 다른 래퍼가 아직 Radix면 멈추고 그것부터 권한다, cmdk·vaul·sonner·input-otp·react-day-picker·recharts는 건드리지 않는다, 동작 차이는 고치지 말고 표시한다. 매핑 표 9개(overlays, menus, form-controls, disclosure, display-misc, universal-patterns, consumer-props, class-mapping, wrapper-shapes). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- shadcn MCP 서버(`npx shadcn@latest mcp`)는 도구 7개(`get_project_registries`, `list_items_in_registries`, `search_items_in_registries`, `view_items_in_registries`, `get_item_examples_from_registries`, `get_add_command_for_items`, `get_audit_checklist`)로 레지스트리 쪽만 맡고, 프로젝트 설정은 `info`를 쓰라고 스킬이 적는다. [[mcp]] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## How to run

- 설치(문서 명령): `npx skills add shadcn/ui`. 실행한 명령: `env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add shadcn/ui --agent claude-code -y` → 3.4초, `.claude/skills/{shadcn,migrate-radix-to-base}`(파일 32개, 420KB)와 `skills-lock.json`. `--skill` 없이 두 스킬이 다 들어온다. 출력에 `shadcn/ui has moved to shadcn-ui/ui`. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- shadcn CLI는 스킬을 설치하지 않는다(`packages/shadcn/src`, `packages/registry/src`에 스킬 설치 코드·`.claude/` 경로 없음). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- Tailwind 없는 Vite 앱에서 `npx shadcn@latest init -y -b base -p nova`는 `No Tailwind CSS configuration found`와 `Could not find valid path aliases or package imports for init.`로 멈춘다. `-y`만으로는 컴포넌트 라이브러리·프리셋 질문이 남는다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- MCP 확인: stdio로 `initialize`, `tools/list`, `tools/call`을 보냈다. 도구 이름은 접두어 없이 부른다(`shadcn:get_project_registries`는 `-32602 … not found`). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 이전 실험용 Radix 프로젝트: `npx shadcn@latest init --name radix-app --template vite --base radix --preset nova --no-monorepo -y`(26.4초) 후 `add alert-dialog table`. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Observed results

- 스킬 세션 흐름: SKILL.md·`cli.md`·`rules/composition.md`·`base-vs-radix.md`·`styling.md`(56,837바이트) 읽기 → Tailwind v4·`@tailwindcss/vite`·`jsconfig.json` 별칭 → `init --preset base-nova`가 `Invalid preset: base-nova`로 실패 → `init --base base --preset nova` → `docs table alert-dialog button` + `curl`로 문서 읽기 → `add --dry-run` → `add`. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬 세션은 Base UI `AlertDialogAction`이 모달을 닫지 않는 것을 문서에서 확인해 열림 상태를 직접 관리했고, `finalFocus`로 취소 뒤 포커스를 그 행으로 돌렸고, Geist 글꼴(한글 없음)을 지우고 Pretendard를 테마 글꼴로 맞췄다. `cn` 패키지를 `npm view`로 확인했다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬 없는 세션은 "패키지는 npm install로만" 규칙을 CLI 금지로 읽어 shadcn CLI를 쓰지 않았고, `@radix-ui/react-alert-dialog` 1.2.1·`@radix-ui/react-slot`·`clsx`·`tailwind-merge`와 `"style": "new-york"`로 컴포넌트를 기억으로 썼다. 현재 레지스트리의 `new-york` alert-dialog 의존성과 같은 모양이다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 결과 비교(스킬 / 없음 / 기준선 task2 네이티브 `<dialog>`): 새 의존성 8 / 8 / 0, 파일 10 / 10 / 2, 추가 줄 +660 / +543 / +48, CSS 53.05 / 23.59 / 1.67 kB, JS 313.78 / 299.14 / 223.27 kB, `node_modules` 195MB / 57MB / 39MB(원본). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- headless 모달 확인: 세 결과 모두 열린 뒤 포커스 닫기, 배경 클릭 막힘, Esc·닫기 뒤 상태 그대로, 바깥 클릭에 안 닫힘, 390px 페이지 넘침 없음, 콘솔 오류 없음. 스킬 쪽만 주문 취소 뒤 포커스를 그 행(`tr`)으로 보냈다. 기준선 `<dialog>`는 Tab이 한 번 브라우저 UI로 나갔다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- Base UI 모달은 Tab 직후 포커스가 모달 밖 `SPAN`·`body`로 찍히고 150ms 뒤에는 모달 안 버튼만 오갔다(포커스 가드로 보임). 시험 스크립트는 잠깐 기다린 뒤 읽어야 한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- `shadcn init`이 CLI 패키지 `shadcn`을 앱 런타임 의존성으로 넣는다(`@import "shadcn/tailwind.css"`용). 복사본에서 빼면 `node_modules` 195MB·197개 → 126MB·51개. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Migration run

- 요청 "주문 목록의 취소 확인 모달에 쓰는 alert-dialog를 Base UI로 옮겨 주세요." 1턴(100.4초, 도구 14회): SKILL.md와 매핑 문서 5개(67,343바이트) 읽기, `npx --no-install shadcn info --json`, 빌드 기준선, radix-nova·base-nova 원본 JSON 받기, 팀 수정(폭 `sm:max-w-md`) 찾기 후 변경 없이 질문. 답장은 영어. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 2턴(267.6초, 도구 37회): `migrate/base-ui` 브랜치, `@base-ui/react` ^1.9.0, button(원본 그대로라 base-nova 원본으로 교체), alert-dialog(`git merge-file` 충돌 1곳 수동 해결, 개발자 요청으로 Action을 `AlertDialogPrimitive.Close` 위 Button으로), `App.tsx`는 `asChild`→`render`만, `components.json`을 `base-nova`로, `radix-ui` 제거, build·eslint 통과, 커밋 2개. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 전후 확인: 모달 폭 448px 유지, 포커스·Tab·Esc·닫기·주문 취소·바깥 클릭 같음, 콘솔 오류 없음. diff +98/−49(보고서 포함), JS 298.27 → 318.47 kB(gzip 96.16 → 103.11), CSS 32.68 → 32.78 kB. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- changelog 주장 "60+ components, 36 on Radix, about 25 minutes, roughly 10k tokens per component"는 이번 규모(컴포넌트 2개, 작업 약 6분)로는 견줄 수 없었다. 하위 세션 토큰은 세션 전체 값(138,383)만 나온다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Limits and gotchas

- Tailwind v4 자동 소스 감지가 `.claude/skills/**`를 훑어 스킬 예시 클래스(`bg-blue-500`, `space-y-4`, `text-emerald-600`, 스킬이 "쓰지 마라"고 든 것)까지 CSS에 넣는다. 53.05 → 32.11 kB(`@source not "../.claude";`). 이전 실험 앱도 53.65 → 32.78 kB. 스킬 일반의 문제다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- SKILL.md 빠른 참조의 `npx shadcn@latest init --preset base-nova`는 CLI 4.24.0 기존 프로젝트에서 `Invalid preset: base-nova. Available presets: nova, vega, maia, lyra, mira, luma, sera, rhea`로 실패했다. `init --help`는 `--defaults`를 `--preset=base-nova`로 설명한다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬은 기존 앱에 Tailwind를 붙이는 방법을 다루지 않는다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬 문서 `mcp.md`의 도구 이름(`shadcn:` 접두어)은 클라이언트 표시 이름이라 서버에 그대로 부르면 not found. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬 세션이 세션 규칙을 어기고 프로젝트 밖 세션 임시 폴더에 파일 8개(문서 사본, 백업, 약 276KB)를 썼다. 스킬이 시킨 것은 아니다. [[llm-evals]] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (추정) 스킬 없는 세션의 CLI 미사용에는 세션 규칙을 읽는 방식이 섞여 있다. 각 조건 1회. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Security and privacy

- `allowed-tools: Bash(npx shadcn@latest *)`와 `!`npx shadcn@latest info --json`` 주입은 npm의 최신 shadcn을 버전 고정 없이 받아 확인 없이 실행하게 한다. CLI가 안에서 돌리는 `npm install`은 설치 스크립트를 막지 않는다(이번에는 `.npmrc` `ignore-scripts=true`; 세 앱 의존성 트리에 설치 스크립트 있는 패키지 0). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- shadcn CLI 소스에 텔레메트리 코드 없음. 레지스트리 요청은 `https://ui.shadcn.com/r`(`REGISTRY_URL`로 변경), `User-Agent: shadcn`, 검색어는 쿼리 파라미터. `owner/repo` GitHub 레지스트리는 `GH_TOKEN`·`GITHUB_TOKEN` 또는 `gh` CLI의 저장된 github.com 인증을 쓴다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- CONNECT 프록시로 본 연결: `info --json`은 registry.npmjs.org만(npx 다운로드), `init`(기존 앱)은 ui.shadcn.com 2회, 템플릿 `init`은 github.com 3·ui.shadcn.com 4·npm 31, `add`는 ui.shadcn.com 1. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- skills CLI 1.9.1 텔레메트리는 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`로 껐다. [[skills-cli]] [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Use cases

- to-be 화면을 shadcn으로 옮길 때 프로젝트에 스킬을 넣어 두면 레지스트리의 현재 컴포넌트(Base UI, `cn`)를 받는다. Tailwind·별칭은 미리 붙여 두는 편이 낫다(해 봄). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- shadcn+Radix 화면을 `migrate-radix-to-base`로 컴포넌트 하나씩 Base UI로 옮기고 커밋·`.migration/` 보고서로 리뷰(작게 해 봄). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- 스킬을 프로젝트 범위로 넣고 Tailwind v4를 쓰면 `@source not "../.claude";`(해 봄). [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]
- (아이디어) 사내 디자인 시스템을 shadcn 레지스트리 형식으로 내고, 스킬의 "레지스트리 추측 금지", `--dry-run` 규칙과 `evals/evals.json` 틀을 팀 규칙 시험에 쓴다. [source: 2026-12-04-shadcn-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]] — 같은 예제·기준선으로 비교한 스킬 묶음들.
- [[anthropic-skills]] — `web-artifacts-builder`가 Tailwind 3.4.1·Radix shadcn 컴포넌트 43개를 tarball로 묶어 쓴다(고정 시점), shadcn 스킬은 레지스트리를 실시간으로 받는다.
- [[modern-web-guidance]] — 만든 쪽이 내는 도구 설명서형 스킬.
- [[impeccable]], [[hallmark]] — 모양을 다루는 디자인 스킬(shadcn 스킬은 라이브러리 사용법).
- [[design-systems]] — 레지스트리·프리셋·DESIGN.md 워크플로.
- [[mcp]], [[skills-over-mcp]] — shadcn MCP 서버와 스킬의 역할 나눔.
- [[claude-code]] — `!`명령`` 주입, `allowed-tools`, `user-invocable`.
- [[gpui-kit]] — Base UI·shadcn 층 구분을 Rust로 옮긴 예.
