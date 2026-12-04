---
name: 2026-12-04-shadcn-skills
description: "원문 글: shadcn 공식 스킬, 기억 대신 CLI로. shadcn/ui 레포에는 에이전트 스킬이 두 개(shadcn, migrate-radix-to-base) 들어 있어요. 둘을 같은 예제 앱에 넣고 스킬 없는 세션과 나란히 돌려 봤어요."
metadata:
  type: "article"
  title: "shadcn 공식 스킬, 기억 대신 CLI로"
  date: "2026-12-04"
  repo: "shadcn-ui/ui"
  tags: ["AI×FE", "에이전트 스킬", "디자인 시스템", "React", "MCP"]
  reading_minutes: 27
  byline: "github.com/shadcn-ui/ui 읽는 데 27분 커밋 4057453 (2026-12-03), shadcn CLI 4.24.0"
  human_page: "../../site/2026-12-04-shadcn-skills.html"
---

# shadcn 공식 스킬, 기억 대신 CLI로

shadcn/ui 레포에는 에이전트 스킬이 두 개(shadcn, migrate-radix-to-base) 들어 있어요. 둘을 같은 예제 앱에 넣고 스킬 없는 세션과 나란히 돌려 봤어요.

## 요약

shadcn/ui 레포에 든 에이전트 스킬 두 개를 같은 예제 앱에 넣고 스킬 없는 세션과 나란히 돌려 봤어요. 스킬 쪽은 CLI로 오늘 기본값인 Base UI를 받았고, 없는 쪽은 기억에 있던 옛 Radix 코드를 옮겨 적었어요.

**판정: shadcn을 쓰는 팀이면 써 볼 만해요** shadcn을 이미 쓰거나 Radix에서 Base UI로 옮길지 고민하는 팀이라면 예제 복사본에 먼저 넣어 보세요. 다만 시간과 의존성이 늘고, 스킬이 `npx shadcn@latest`를 확인 없이 실행하게 허용해요. 에이전트 실행은 Claude Code 런타임을 흉내 낸 하위 세션으로 조건마다 1회씩 했어요.

### shadcn 스킬은 이렇게 움직여요

1. **모델이 알아서 불러요**: `user-invocable: false`라서 사람이 부르지 않고 모델이 설명을 보고 불러요.
2. **프로젝트 정보를 넣어요**: 불러올 때 `npx shadcn@latest info --json` 결과가 맥락에 들어가요.
3. **문서부터 읽게 해요**: 컴포넌트를 만들거나 고치기 전에 `docs`로 문서 URL을 받아 읽으라고 해요.
4. **미리 보고 추가해요**: `add --dry-run`으로 미리 본 뒤 CLI로 레지스트리의 컴포넌트를 받아요.

### 왜 들여다봤나

shadcn/ui는 컴포넌트 소스를 내 프로젝트에 복사해 쓰는 React 컴포넌트 모음이에요. 에이전트에게 화면을 맡기면 가장 자주 나오는 이름이기도 하죠. 그런데 shadcn은 빨리 바뀌어요. 2026년 7월에 기본 프리미티브가 Radix에서 Base UI로 바뀌었고 스타일 이름과 `cn()` 유틸리티도 달라졌거든요.

그러니 모델이 학습한 shadcn과 오늘 레지스트리가 주는 shadcn이 다를 수 있어요. shadcn 팀은 이 간격을 메우려고 레포 안에 에이전트 스킬을 넣어 두었고요. 스킬이 있으면 에이전트가 실제로 무엇을 다르게 하는지, 다른 스킬 글과 같은 예제 앱 `order-admin`에서 확인해 봤어요.

**모델이 기억하는 shadcn**

- 프리미티브는 Radix
- 스타일 이름은 `new-york`
- `cn()`은 `clsx`+`tailwind-merge`

**오늘 레지스트리의 shadcn**

- 기본 프리미티브는 Base UI
- `base-nova` 같은 프리셋
- `cn()`은 `cn` 패키지

### 레포 안에 스킬이 두 개 있어요

스킬은 레포 루트의 `skills/` 폴더에 있고 설치 명령은 `npx skills add shadcn/ui` 하나예요. shadcn CLI가 직접 깔아 주지는 않고 Vercel의 skills CLI에 맡겨요. 예제 복사본에 넣어 보니 3.4초 만에 `.claude/skills/`에 두 스킬이 파일 32개, 420KB로 들어왔어요.

`shadcn` 스킬은 라이브러리를 맞게 쓰는 법을 다뤄요. 원칙 네 개와 `rules/*.md` 7개, 컴포넌트 고르는 표, 작업 순서가 들어 있어요. 레지스트리를 정하지 않은 요청이면 추측하지 말고 물으라는 규칙도 있고요. `migrate-radix-to-base`는 훨씬 절차적인데, Radix 래퍼를 Base UI로 하나씩 옮기면서 컴포넌트마다 `.migration/` 보고서를 남기게 해요.

**shadcn**

- 파일 22개, SKILL.md 299줄
- 불러올 때 `info --json` 결과를 넣어 줘요
- 문서 먼저, `add --dry-run` 먼저, 언제나 CLI로

**migrate-radix-to-base**

- 파일 10개, SKILL.md 173줄
- 레지스트리 원본과 비교해 손댄 곳을 찾아요
- 아직 Radix인 래퍼에 기대면 멈추고 물어요

shadcn CLI에는 MCP 서버도 들어 있어요. stdio로 붙여 보니 도구는 7개였고, 레지스트리에 무엇이 있는지 찾는 쪽을 맡아요. 스킬만 있어도 CLI로 같은 일을 하니까 이번 실험에서는 MCP를 등록하지 않았어요.

### 같은 요청을 두 세션에 줬어요

예제 앱은 React 19.3.1과 Vite 8.3.8로 만든 주문 조회 화면인데 Tailwind는 없어요. 요청은 주문 목록 표를 shadcn/ui 컴포넌트로 바꾸고 취소하기 전에 shadcn/ui로 확인 모달을 띄워 달라는 내용이었어요.

스킬 있는 세션은 첫 도구 호출에서 SKILL.md를 읽고 `info --json`을 돌렸어요. Tailwind v4와 경로 별칭을 붙인 뒤 init을 했는데 첫 시도는 실패했어요. SKILL.md 예시대로 쓴 `--preset base-nova`를 CLI 4.24.0이 기존 프로젝트에서 받지 않았거든요. 세션은 도움말을 보고 바로 `--base base --preset nova`로 고쳤고, 그다음은 스킬이 시킨 순서 그대로였어요.

1. **info**: SKILL.md를 읽고 프로젝트 상태부터 확인
2. **init**: Tailwind v4와 `@/` 별칭을 붙인 뒤 `--base base --preset nova`
3. **docs**: 문서 URL을 받아 `curl`로 읽기
4. **add**: `add --dry-run`으로 미리 본 뒤 추가

문서를 읽은 덕에 Base UI판 `AlertDialogAction`은 눌러도 모달을 스스로 닫지 않는다는 걸 알아챘어요. 그래서 열림 상태를 직접 관리해 취소 뒤 닫게 했고요. init이 넣은 Geist 글꼴에 한글이 없다며 기존 Pretendard로 맞춘 것도 눈에 띄었어요.

스킬 없는 세션은 shadcn CLI를 한 번도 돌리지 않았어요. 세션 규칙의 "패키지는 `npm install --ignore-scripts`로"를 CLI 금지로 읽은 거예요. 그래서 Radix 패키지를 버전 고정으로 깔고 `button`·`table`·`alert-dialog`를 기억으로 써넣었어요. 둘의 차이 일부는 규칙을 읽는 방식에서 온 셈이죠.

### 모달은 둘 다 됐고, 받은 것이 달랐어요

세 결과를 `vite preview`로 띄우고 같은 Playwright 스크립트로 확인했어요. 셋째는 스킬 없이 네이티브 `<dialog>`로 같은 모달을 만든 공통 기준선이에요. 요청한 동작은 셋 다 됐고 차이는 작은 데서 났어요. 스킬 쪽만 주문 취소 뒤 포커스를 그 행으로 돌렸거든요.

크게 갈린 건 무엇을 받았느냐예요. 스킬 쪽은 레지스트리의 현재 컴포넌트를 받았고 없는 쪽은 모델이 기억하는 옛 컴포넌트를 손으로 썼어요. 대신 스킬 쪽이 시간 1.26배, 도구 호출 2배를 썼어요.

*[그림] 같은 요청의 세 결과예요(1100px 화면, headless Chromium). 오른쪽 스킬 쪽은 base-nova 프리셋 모양이 그대로 나왔어요.*

- 488.6 / 387.4 초: 세션 시간, 스킬 있음 / 없음 (1회)
- 47 / 23 번: 도구 호출, 스킬 있음 / 없음 (1회)
- 9 / 0 번: shadcn CLI 실행, 스킬 있음 / 없음 (1회)
- 195 / 57 MB: `node_modules`, 스킬 있음 / 없음

스킬 쪽 `node_modules`가 세 배인 이유도 찾았어요. `shadcn init`이 CLI 패키지 `shadcn`을 앱의 런타임 의존성으로 넣는데, 복사본에서 이것만 빼면 126MB로 줄어요.

### 스킬 폴더가 앱 CSS에 섞였어요

빌드 결과에 이상한 점이 있었어요. 스킬 쪽 CSS는 53.05 kB로, 23.59 kB인 스킬 없는 쪽의 두 배가 넘었어요. 컴포넌트 차이만으로는 너무 커서 `.claude` 폴더를 잠시 프로젝트 밖으로 옮기고 다시 빌드해 봤더니 32.11 kB가 나왔어요.

Tailwind v4는 `.gitignore`에 없는 프로젝트 파일을 모두 훑어 클래스 이름을 찾아요. 그러다 보니 `.claude/skills/`의 마크다운 예시에 적힌 클래스까지 CSS가 된 거예요. 그중에는 스킬이 "이렇게 쓰지 마라"고 든 `bg-blue-500`도 있었고요. 스킬을 프로젝트 범위로 설치하고 Tailwind v4를 쓰는 곳이면 어디서나 생길 수 있는 일이라 shadcn 스킬만의 문제는 아니에요.

- 53.05 → 32.11 kB: `@source not` 한 줄을 넣기 전과 뒤의 CSS
- 20.94 kB: 스킬 문서 몫 (65%)

```
@source not "../.claude";
```

### 이전 스킬은 먼저 멈춰서 물었어요

`migrate-radix-to-base`는 Radix로 된 shadcn 프로젝트가 있어야 해서 작은 예제를 따로 준비했어요. 팀이 고친 상황을 흉내 내려고 `alert-dialog.tsx`의 기본 폭을 `sm:max-w-md`로 바꿔 커밋해 두고, alert-dialog를 Base UI로 옮겨 달라고 짧게 요청했어요.

세션은 문서를 읽고 레지스트리 원본과 사용자 파일을 비교한 다음 아무것도 바꾸지 않은 채 멈췄어요. alert-dialog가 아직 Radix인 `button`에 기대니 순서부터 정해 달라는 거였죠. 고친 폭도 비교만으로 찾아냈고요. 답을 주자 나머지를 했어요.

1. **멈추고 묻기**: 100.4초, 도구 호출 14번 동안 읽고 비교만 했어요
2. **button 먼저**: 원본과 한 줄도 다르지 않아 `base-nova` 원본으로 바꾸고 커밋
3. **alert-dialog**: `git merge-file`로 3-way 병합, 충돌 한 곳은 손으로
4. **마무리**: `components.json`을 `base-nova`로 바꾸고 `radix-ui`를 지웠어요

남은 건 커밋 두 개와 `.migration/` 보고서 두 개예요. 옮기기 전과 뒤를 같은 스크립트로 확인했는데 모달 폭은 둘 다 448px이라 팀 수정이 살아 있었어요. 포커스와 Tab 순환, Esc 같은 동작도 모두 같았고요. 컴포넌트 두 개에 실제 작업 시간은 약 6분이었고, 큰 프로젝트에서 얼마나 걸리는지는 확인하지 못했어요.

### 써 보니

**된 것**

- 스킬 세션은 `base-nova`·Base UI·`cn`을 받았어요
- 문서를 먼저 읽어 `AlertDialogAction`이 모달을 닫지 않는 차이를 처리했어요
- 이전 스킬이 멈추고 물었고 팀이 바꾼 폭 448px이 남았어요
- shadcn CLI 소스에 텔레메트리 코드는 없었어요

**안 된 것 · 아쉬운 것**

- 시간 1.26배, 도구 호출 2배, 보고된 토큰 1.57배로 비용이 늘었어요
- SKILL.md의 `init --preset base-nova` 예시가 CLI 4.24.0에서 실패했어요
- 기존 앱에 Tailwind를 붙이는 방법은 스킬에 없어요
- 스킬 폴더가 Tailwind 스캔에 걸려 CSS가 65% 늘었어요
- 스킬 세션이 프로젝트 밖 임시 폴더에 파일 8개를 썼어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- to-be 화면의 표·모달·폼을 shadcn으로 옮기는 팀
- shadcn+Radix 화면을 Base UI로 하나씩 옮기려는 팀
- 사내 레지스트리에 스킬 규칙을 빌려 쓰고 싶은 팀 (아이디어)

**이럴 땐 글쎄요**

- 확인 모달 하나가 목적이면 네이티브 `<dialog>` 쪽이 훨씬 가벼워요
- Tailwind가 없는 앱은 Tailwind와 별칭부터 붙여야 해요

### 어디에 써먹을 수 있을까

- **새 화면을 shadcn으로 옮길 때 스킬을 켜 둘 때** [해 봤어요]: 스킬을 넣으면 에이전트가 기억 속 옛 API 대신 레지스트리의 지금 컴포넌트를 받아요. Tailwind가 없는 화면은 미리 붙여 두는 게 좋아요.
- **Radix에서 Base UI로 컴포넌트를 하나씩 옮길 때** [해 봤어요]: `migrate-radix-to-base`로 하나씩 옮기고 커밋과 `.migration/` 보고서로 리뷰했어요. 큰 프로젝트에서 얼마나 걸리는지는 확인하지 못했어요.
- **스킬을 넣은 프로젝트에서 Tailwind 스캔 범위를 닫을 때** [해 봤어요]: Tailwind v4 CSS 진입 파일에 `@source not "../.claude";`를 넣으면 이번 예제에서 20.94 kB가 줄었어요.
- **팀 디자인 시스템 레지스트리와 스킬을 함께 낼 때** [아이디어]: 스킬의 "추측하지 말고 물어라", "`--dry-run` 먼저" 규칙으로 컴포넌트를 공개 레지스트리와 섞지 않게 할 수 있을 것 같아요.

### 설치 전에 알아 둘 것

- [중간] `allowed-tools`가 `npx shadcn@latest *`를 확인 없이 실행하게 하고, 스킬을 불러올 때마다 버전 고정 없이 최신 shadcn이 에이전트 권한으로 돌아요.
- [중간] CLI가 안에서 돌리는 `npm install`은 설치 스크립트를 막지 않아요. 이번에는 `.npmrc`에 `ignore-scripts=true`를 뒀어요.
- [낮음] `owner/repo` GitHub 레지스트리를 쓰면 CLI가 `gh`의 저장된 인증을 써요.
- [낮음] skills CLI 1.9.1은 기본으로 skills.sh에 설치 기록을 보내요. `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`로 끌 수 있어요.

### 바로 시작하려면

```
npx skills add shadcn/ui        # 프로젝트 안에서, 두 스킬이 .claude/skills/로 들어가요
# Tailwind v4를 쓴다면 CSS 진입 파일에
@source not "../.claude";
```

## 세 줄 요약

- shadcn/ui 레포의 `skills/`에는 스킬이 두 개 있어요. `shadcn`은 불러올 때 `npx shadcn@latest info --json` 결과를 맥락에 넣어 주는 스킬이에요. 그다음엔 에이전트가 CLI(`init`, `docs`, `add --dry-run`)와 컴포넌트 규칙을 따르게 하죠. `migrate-radix-to-base`는 Radix 래퍼를 Base UI로 하나씩 옮기면서 `.migration/` 보고서를 남기게 하고요.
- "표와 취소 모달을 shadcn/ui로"라고 요청했더니 스킬 있는 세션은 CLI로 지금 기본값(Base UI, base-nova)을 받았어요. 스킬 없는 세션은 CLI 없이 기억에 있던 옛 new-york·Radix 코드를 옮겨 적었고요. 모달 동작은 둘 다 같은 headless 시나리오를 통과했는데 스킬 쪽이 시간 1.26배에 도구 호출 2배를 썼어요. 이전 스킬은 alert-dialog가 Radix button에 기대는 걸 보고 먼저 멈춰 물었고, 그 뒤 팀이 고친 폭을 지킨 채 커밋 두 개로 옮겼어요.
- 주의할 게 하나 있어요. Tailwind v4가 프로젝트 안 `.claude/skills/` 문서까지 훑는 바람에 CSS가 32.11 kB에서 53.05 kB로 늘었거든요. `@source not` 한 줄이면 해결돼요. shadcn을 이미 쓰는 팀이나 Radix에서 Base UI로 옮길지 고민하는 팀에 맞아요.

shadcn/ui는 "라이브러리를 설치하지 말고 컴포넌트 소스를 내 프로젝트에 복사하라"는 방식으로 자리 잡은 React 컴포넌트 모음이에요. 에이전트에게 화면을 맡기면 가장 자주 나오는 이름이기도 하죠. 그런데 shadcn은 빨리 바뀌어요. 2026년 7월에 기본 프리미티브가 Radix에서 Base UI로 바뀌었고 `cn()` 유틸리티는 `clsx`+`tailwind-merge`에서 `cn` 패키지로 옮겨 갔어요. 스타일 이름도 `new-york`에서 `base-nova` 같은 프리셋으로 바뀌었고요. 그러니 모델이 학습한 shadcn과 오늘 레지스트리가 주는 shadcn이 다를 수 있어요.

shadcn 팀은 이 간격을 메우려고 레포 안에 에이전트 스킬을 넣어 두었어요. 이번 글은 Fieldbook 스킬 묶음 두 번째 회차인데, 앞선 글들과 같은 예제 앱(`order-admin`)에 스킬을 넣고 "이 스킬이 있으면 에이전트가 실제로 무엇을 다르게 하나"를 봤어요. 레거시 화면을 새 스택으로 옮길 때 to-be 화면을 shadcn으로 짜는 경우가 많아서 저한테는 꽤 직접 닿는 질문이었거든요.

## shadcn/ui 레포 안의 스킬 두 개

스킬은 레포 루트의 `skills/` 폴더에 있어요. 레포는 MIT 라이선스에 별이 129,909개(2026-12-04)이고, 분석한 커밋은 4057453(2026-12-03)이에요. 레포가 커서 `git clone --depth 1 --filter=blob:none --sparse`로 받은 다음 `skills`, 문서 일부, `packages/shadcn`, `packages/registry`만 체크아웃했더니 12MB였어요.

| 스킬 | 파일 | 마크다운 합계 | SKILL.md | 처음 들어온 날 |
| --- | --- | --- | --- | --- |
| `shadcn` | 22개 (규칙 7, 참고 문서 6, evals 1, 스크립트 1, 그림·예제 5, `agents/openai.yml`) | 147,795바이트 | 299줄, 22,307바이트 | 2026-02-26 (b9b30a2), 커밋 32개 |
| `migrate-radix-to-base` | 10개 (SKILL.md + 매핑 표 9개) | 176,645바이트 | 173줄, 9,313바이트 | 2026-07-03 (f3e7de1) |

공식 문서에서는 `/docs/skills` 페이지와 changelog 두 곳에서 소개해요. 첫 공개는 2026년 3월 "shadcn/cli v4" 글이었는데, "에이전트가 실수를 덜 하고 디자인 시스템에 맞는 코드를 만든다"고 적었어요. Radix→Base UI 이전 스킬은 2026년 7월 2일 "Base UI as the Default" 글에서 "코드모드 대신 스킬을 만든 이유"와 함께 나왔고요. 사용자가 고친 컴포넌트는 코드모드가 깨뜨리니까 바뀐 이름·props·동작을 모두 지식으로 주고, 사용자 변경은 에이전트가 옮겨 심게 하겠다는 설명이에요.

### shadcn 스킬이 에이전트에게 시키는 것

머리말부터 보통 스킬과 달라요.

```
name: shadcn
user-invocable: false
allowed-tools: Bash(npx shadcn@latest *), Bash(pnpm dlx shadcn@latest *), Bash(bunx --bun shadcn@latest *)
…
## Current Project Context

```json
!`npx shadcn@latest info --json`
```
```

`user-invocable: false`라서 사람이 `/shadcn`으로 부르지 않고 모델이 설명을 보고 알아서 불러요. `allowed-tools`는 `npx shadcn@latest …` 명령을 확인 없이 실행하게 허용해요. 본문의 `` !`npx shadcn@latest info --json` ``은 Claude Code가 스킬을 불러올 때 이 명령을 실행해 결과 JSON으로 바꿔 넣는 자리고요. 덕분에 에이전트는 스킬을 읽는 순간 프레임워크, Tailwind 버전, 경로 별칭, 설치된 컴포넌트, `base`(base/radix/aria/ui-sdk), 아이콘 라이브러리를 알고 시작해요. 문서는 이걸 "프로젝트 감지 → 맥락 주입 → 패턴 강제 → 컴포넌트 탐색" 네 단계로 설명하죠.

본문은 원칙 네 개(이미 있는 컴포넌트 먼저, 조합, 내장 variant, 의미 색)로 시작해요. 이어서 항상 지키는 규칙(Incorrect/Correct 짝이 든 `rules/*.md` 7개로 연결), 컴포넌트 고르는 표, 작업 순서가 나와요. 작업 순서에서 눈에 띈 건 세 가지였어요. 컴포넌트를 만들거나 고치기 전에 **항상** `npx shadcn@latest docs <component>`로 문서 URL을 받아 읽으라는 것, 추가 전에 `add --dry-run`·`--diff`로 미리 보라는 것, 레지스트리를 정하지 않은 요청이면 추측하지 말고 물으라는 것이에요. "GitHub에서 원본 파일을 직접 받지 말고 언제나 CLI를 쓰라"는 줄도 있고요. 확인 모달처럼 이번 과제에 닿는 줄은 표 한 칸이었어요.

```
| Overlays | `Dialog` (modal), `Sheet` (side panel), `Drawer` (bottom sheet), `AlertDialog` (confirmation) |
```

함께 오는 파일도 있어요. 참고 문서(`cli.md`, `registry.md`, `customization.md`, `mcp.md`, `design-system.md`, `design-system-page.md`)와 평가 문항 10개가 든 `evals/evals.json`, Codex용 표시 정보 `agents/openai.yml`이에요. `scripts/showcase-coverage.mjs`는 DESIGN.md로 디자인 시스템 페이지를 만들 때 쓰는 53줄짜리 스크립트인데, 설치된 컴포넌트 중 쇼케이스가 안 쓰는 것을 찾아 주고 네트워크는 쓰지 않아요. 훅이나 바이너리는 없어요.

### MCP 서버와는 어떻게 나뉘나

shadcn CLI에는 MCP 서버(`npx shadcn@latest mcp`)도 들어 있어요. 스킬의 `mcp.md`는 이 서버를 "레지스트리 검색·조회·설치용"으로 소개해요. 프로젝트 설정은 MCP에 같은 기능이 없으니 `info`를 쓰라고도 적고요. 직접 stdio로 붙여 도구 목록을 받아 봤어요.

*실행 결과*

```
server: {'name': 'shadcn', 'version': '1.0.0'}
tool: get_project_registries | Get configured registry names from components.json - Returns error if no components.json e
tool: list_items_in_registries | List items from registries (requires components.json - use init_project if missing)
tool: search_items_in_registries | Search for components in registries using fuzzy matching (requires components.json). After
tool: view_items_in_registries | View detailed information about specific registry items including the name, description, t
tool: get_item_examples_from_registries | Find usage examples and demos with their complete code. Search for patterns like 'accordio
tool: get_add_command_for_items | Get the shadcn CLI add command for specific items in a registry. This is useful for adding
tool: get_audit_checklist | After creating new components or generating new code files, use this tool for a quick chec
call 4 -> {"content": [{"type": "text", "text": "npx shadcn@latest add @shadcn/alert-dialog"}]}
```

도구는 7개이고 설치 도구도 결국 CLI 명령을 돌려줘요. 스킬 문서는 도구 이름을 `shadcn:get_project_registries`처럼 접두어를 붙여 적는데, 서버에 그 이름 그대로 부르면 `Tool shadcn:get_project_registries not found`가 나오더라고요. 클라이언트가 붙이는 표시 이름이라 실제 사용에는 문제없지만 문서를 보고 직접 부를 때는 접두어를 떼야 해요. 정리하면 스킬은 "CLI를 어떻게 쓰고 코드를 어떻게 짜나"를, MCP는 "레지스트리에 무엇이 있나"를 맡아요. 스킬만 있어도 CLI로 같은 일을 하니까 이번 실험에서는 MCP를 등록하지 않았어요.

### migrate-radix-to-base가 시키는 것

이전 스킬은 훨씬 절차적이에요. 사전 점검부터 `shadcn info --json`, 패키지 매니저 확인, 깨끗한 git 트리와 브랜치, 손대기 전 빌드 기준선을 요구하거든요. 전략은 "골든 페어 먼저, 변환 엔진은 그다음"이에요. 사용자의 래퍼 파일을 레지스트리의 원본(`https://ui.shadcn.com/r/styles/radix-<style>/<component>.json`)과 비교해 손댄 곳을 찾은 다음, Base UI판 원본(`base-<style>`)에 그 변경을 다시 옮겨 넣어요. 고친 파일이면 `git merge-file user.tsx radix-golden.tsx base-golden.tsx`로 3-way 병합하라고까지 적혀 있고요.

기본은 점진 모드예요. `<component>-base.tsx`를 옆에 만들고 쓰는 곳을 하나씩 옮긴 뒤 원본을 지우고 이름을 되돌리는 식이죠. `components.json`을 `base-<style>`로 바꾸고 Radix 의존성을 지우는 건 마지막 Radix 래퍼가 끝날 때뿐이에요. 규칙도 분명해요. 옮기려는 컴포넌트가 아직 Radix인 다른 래퍼에 기대면 멈추고 그것부터 하자고 권하라, cmdk·vaul·sonner 같은 비Radix 라이브러리는 건드리지 마라, 컴파일은 되지만 동작이 바뀌는 것은 고치지 말고 표시하라. 결과는 컴포넌트마다 `.migration/<component>.md`에 정해진 네 절(Changed, Left alone, Behavior changes, Verify by hand)로 남겨요. 진행 상태는 따로 저장하지 않고 파일에서 다시 읽고요. 나머지 9개 파일은 오버레이·메뉴·폼 컨트롤 등 가족별 props 매핑 표예요.

### 설치는 skills CLI로만

문서가 안내하는 설치 명령은 `npx skills add shadcn/ui` 하나예요. shadcn CLI가 스킬을 직접 깔아 주는지 궁금해서 소스를 찾아봤는데, `packages/shadcn/src`와 `packages/registry/src` 어디에도 스킬 설치 코드나 `.claude/` 경로가 없더라고요. `shadcn mcp init`이 `.mcp.json` 같은 MCP 설정을 쓰는 것과 달리 스킬은 Vercel의 skills CLI에 맡기는 거죠. 플러그인(`.claude-plugin`)도 없어요.

## 직접 써 봤어요

맥(Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3, npm 10.9.9)에서 했고 모든 파일은 `work/shadcn-skills` 안에 뒀어요. 예제 앱은 다른 스킬 글과 같은 `order-admin`이에요. React 19.3.1과 Vite 8.3.8로 만든 주문 조회 화면인데 Tailwind는 없어요. 사내 공통 컴포넌트 `Button`·`Input`, 주문 10건, 고객명 검색이 있고 '취소' 버튼은 누르면 바로 취소돼요. 원본 빌드는 CSS 1.23 kB, JS 222.06 kB예요.

조건부터 밝혀 둘게요. 에이전트 실행은 실제 Claude Code 런타임이 아니라 흉내예요. 같은 모델(Claude Opus 5.5)의 새 하위 세션에 공통 세션 규칙과 요청 문장을 줬어요. 규칙은 프로젝트 폴더 밖 금지, 패키지는 `npm install --ignore-scripts`로, 확인은 `npx vite build`까지, dev 서버·브라우저·git 금지예요. 스킬 쪽에는 Claude Code처럼 스킬 이름과 설명만 먼저 보여 주고 "맞는 스킬이 있으면 SKILL.md를 읽고 따른다"는 문장을 더했어요. `` !`명령` `` 줄은 "SKILL.md를 읽은 뒤 그 명령을 한 번 실행해 그 자리에 들어간 것으로 본다"고 적어 런타임 동작을 흉내 냈고요. 두 앱에는 모두 `ignore-scripts=true`가 든 `.npmrc`를 넣었어요. shadcn CLI가 안에서 돌리는 `npm install`도 설치 스크립트를 돌리지 않게 하려는 거예요. 각 조건은 한 번씩만 돌렸어요.

### 예제 프로젝트에만 스킬 설치하기

skills CLI를 가짜 HOME과 텔레메트리 끄는 변수로 감싸서 예제 복사본 안에만 넣었어요. 명령에는 문서대로 `shadcn/ui`를 줬고요.

```
W=~/Desktop/Dev/OSS/work/shadcn-skills; cd $W/app-skill
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add shadcn/ui --agent claude-code -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/shadcn/ui.git
◇  Found 2 skills
●  shadcn/ui has moved to shadcn-ui/ui
●  Installing all 2 skills
…
◇  Installed 2 skills ─────────────────────────╮
│  ✓ migrate-radix-to-base (copied)            │
│    → ./.claude/skills/migrate-radix-to-base  │
│  ✓ shadcn (copied)                           │
│    → ./.claude/skills/shadcn                 │
└  Done!  Review skills before use; they run with full agent permissions.
```

3.4초 만에 `.claude/skills/`에 두 스킬(파일 32개, 420KB)이 들어왔고, 출처 커밋을 적은 `skills-lock.json`도 생겼어요. `--skill`을 주지 않으면 두 스킬이 다 들어와요. 레포 주소가 `shadcn-ui/ui`로 옮겨졌다는 안내가 나오지만 설치는 문서 명령 그대로 돼요. 요약 상자에는 `./.agents/skills/`가 찍히는데 실제로는 `.claude/skills/`만 생겼더라고요. 앞선 글들에서도 본 skills CLI의 표시 차이예요.

### Tailwind 없는 앱에서는 init이 먼저 멈춰요

스킬이 불러올 때 넣는 맥락이 무엇인지 보려고 원본 복사본에서 `info --json`을 돌렸어요. `config`가 `null`이고 `tailwindVersion`, `importAlias`도 비어 있었어요. 이어서 `init`을 해 보면 Tailwind와 경로 별칭이 없다고 멈춰요. `-y`를 줘도 컴포넌트 라이브러리와 프리셋은 따로 묻기 때문에, 질문 없이 돌리려면 `-b base -p nova`까지 줘야 했어요.

```
npx -y shadcn@latest init -y -b base -p nova
```

*실행 결과*

```
✔ Verifying framework. Found Vite.
✖ Validating Tailwind CSS.
✖ Validating import alias.

No Tailwind CSS configuration found at ~/Desktop/Dev/OSS/work/shadcn-skills/probe.
It is likely you do not have Tailwind CSS installed or have an invalid configuration.
Install Tailwind CSS then try again.
…
Could not find valid path aliases or package imports for init.
Configure path aliases in tsconfig.json or imports in package.json, then run init again.
```

그러니 이 예제에서 "shadcn/ui로 바꿔 달라"는 요청은 Tailwind v4 설치, Vite 설정, 경로 별칭부터 시작해야 해요. 그런데 스킬의 `cli.md`에는 기존 프로젝트에 Tailwind를 붙이는 방법이 없어요. 이 부분은 스킬이 있든 없든 모델이 아는 대로 해야 하죠.

### 같은 요청을 스킬 있는 세션과 없는 세션에

두 세션에 준 요청은 아래 문장이에요. 뒤 절반은 공통 과제 `task2`(취소 확인 모달)의 문장을 그대로 썼어요. 덕분에 스킬 없이 네이티브 `<dialog>`로 같은 모달을 만든 공통 기준선과도 견줄 수 있어요.

```
주문 조회 화면을 shadcn/ui로 옮겨 보려고 해요. 주문 목록 표를 shadcn/ui 컴포넌트로 바꿔 주세요. 그리고 지금은 '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생기니, 취소하기 전에 shadcn/ui로 확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고 '닫기'를 누르면 그대로 두면 돼요.
```

**스킬 있는 세션**은 첫 도구 호출에서 `shadcn` SKILL.md를 읽고 `info --json`을 돌렸어요. 이어서 `cli.md`, `rules/composition.md`, `rules/base-vs-radix.md`, `rules/styling.md`까지 읽었으니 스킬 문서만 56,837바이트를 본 셈이에요. 그다음 Tailwind v4와 `@tailwindcss/vite`를 설치하고 `vite.config.js`와 `jsconfig.json`에 `@/` 별칭을 넣은 뒤 init을 했는데, 첫 시도는 실패했어요.

*실행 결과*

```
$ npx shadcn@latest init --preset base-nova --pointer --no-rtl -y
Invalid preset: base-nova. Available presets: nova, vega, maia, lyra, mira, luma, sera, rhea
$ npx shadcn@latest init --base base --preset nova --pointer --no-rtl -y
✔ Validating Tailwind CSS. Found v4.
✔ Validating import alias.
✔ Writing components.json.
…
✔ Created 1 file:
  - src/lib/utils.js
✔ Updating src/styles.css
```

`--preset base-nova`는 SKILL.md의 빠른 참조에 적힌 예시(`npx shadcn@latest init --preset base-nova`)를 그대로 쓴 거예요. 그런데 CLI 4.24.0은 기존 프로젝트에서 이 이름을 받지 않았어요. 제가 다시 돌려 봐도 같은 메시지가 나왔는데, 정작 `init --help`는 `--defaults`를 "`--preset=base-nova`"라고 설명하더라고요. 세션은 도움말을 보고 바로 `--base base --preset nova`로 고쳤어요.

그다음은 스킬이 시킨 순서 그대로였어요. `docs table alert-dialog button`으로 문서 URL을 받아 `curl`로 읽은 다음, `add --dry-run`으로 미리 보고 나서야 `add`를 했거든요.

*실행 결과*

```
alert-dialog
  - docs      https://ui.shadcn.com/docs/components/base/alert-dialog
  - examples  https://ui.shadcn.com/code/apps/v4/registry/bases/base/examples/alert-dialog-example.tsx
  - api       https://base-ui.com/react/components/alert-dialog.md
…
┌ shadcn add table, alert-dialog, button (dry run)
├ Files (3) +3 new
│ + src/components/ui/table.jsx         create
│ + src/components/ui/button.jsx        create
│ + src/components/ui/alert-dialog.jsx  create
├ Dependencies (1)
│ + cn
```

모달은 스킬 표대로 `AlertDialog`를 골랐어요. 받은 문서에서 Base UI판 `AlertDialogAction`은 눌러도 모달을 스스로 닫지 않는다는 걸 확인하고는 열림 상태를 직접 관리해 취소 뒤 닫게 했어요. 취소하면 그 행의 버튼이 사라져 포커스가 엉뚱한 곳으로 갈 수 있다며 `finalFocus`로 그 행에 포커스를 돌리기도 했는데, 이를 위해 `node_modules/@base-ui/react`의 포커스 관리 코드까지 읽었어요. 눈에 띈 장면이 둘 더 있어요. init이 넣은 Geist 글꼴에 한글이 없다며 패키지를 지우고 기존 Pretendard를 테마 글꼴로 맞췄고, 처음 보는 `cn` 패키지는 `npm view`로 관리자(shadcn)와 저장소를 확인한 뒤 넘어갔어요. 마지막으로 vitest와 jsdom을 잠깐 깔아 시나리오 7개를 돌리고 지웠어요.

이 세션은 shadcn CLI를 9번, `curl`을 5번 실행했어요. 걸린 시간은 488.6초, 도구 호출은 47번이에요. 끝에 "검색 영역도 shadcn으로 옮길까요?", "확인 테스트를 정식으로 넣을까요?" 두 가지를 묻길래 "둘 다 지금은 안 해도 된다"고 답했어요. 세션은 답장만 하고 도구는 더 쓰지 않았어요.

**스킬 없는 세션**은 shadcn CLI를 한 번도 돌리지 않았어요. 이유는 답장에 적혀 있었어요.

*실행 결과*

```
패키지는 정해진 `npm install` 명령으로만 넣어야 해서 shadcn CLI는 돌리지 않았고, shadcn new-york 스타일 원본을 JS로 옮겨 적었습니다.
```

세션 규칙의 "패키지는 `npm install --ignore-scripts`로"를 CLI 금지로 읽은 거예요. 같은 규칙을 받은 스킬 세션은 스킬의 지시(CLI를 쓰라, `allowed-tools`)를 따라 CLI를 썼으니, 둘의 차이 일부는 규칙을 읽는 방식에서 왔어요. 스킬 없는 세션은 `@radix-ui/react-alert-dialog`, `@radix-ui/react-slot`, `clsx`, `tailwind-merge`를 버전 고정으로 깔았어요. 그리고 `button`·`table`·`alert-dialog`를 기억으로 써넣고 `components.json`도 `"style": "new-york"`로 직접 썼어요. 지금 레지스트리에서 `new-york`(Tailwind v3 시절 이름)의 alert-dialog는 실제로 `@radix-ui/react-alert-dialog`에 기대요. 반면 `new-york-v4`와 `base-nova`는 `radix-ui`나 Base UI와 `cn`에 기대고요. 기억 속 shadcn이 옛 스타일이었던 셈이죠. 이 세션도 jsdom으로 18개 항목을 확인한 뒤 지웠고, 실수로 `git status`를 한 번 돌렸다고 스스로 밝혔어요. 시간은 387.4초, 도구 호출은 23번이었어요.

|  | shadcn 스킬 있음 | 스킬 없음 | 공통 기준선 (task2, 스킬 없음) |
| --- | --- | --- | --- |
| 요청 | "shadcn/ui로" 표 + 취소 확인 모달 | | 취소 확인 모달 (task1 날짜 필터 위) |
| shadcn CLI 실행 | 9번 (info·init·docs·add --dry-run·add) | 0번 | - |
| 프리미티브 / 스타일 | Base UI (`@base-ui/react` ^1.9.0) / `base-nova` | Radix (`@radix-ui/react-alert-dialog` 1.2.1) / `new-york` | 네이티브 `<dialog>` |
| 새 의존성 | 8개 (`shadcn`, `lucide-react`, `cn` 포함) | 8개 | 0개 |
| 바뀐·새 파일 (lock 제외) | 10 | 10 | 2 |
| 추가 / 삭제 줄 (코드 줄) | +660 / −27 (613) | +543 / −25 (500) | +48 / −2 |
| 빌드 CSS / JS | 53.05 kB / 313.78 kB (gzip 101.99) | 23.59 kB / 299.14 kB (gzip 94.14) | 1.67 kB / 223.27 kB |
| `node_modules` | 195MB, 패키지 197개 | 57MB, 45개 | 39MB, 22개 (원본) |
| 세션 시간 / 도구 호출 | 488.6초 / 47 | 387.4초 / 23 | 109.7초 / 8 (누적값일 수 있음) |
| 하위 세션이 보고한 토큰 | 150,267 | 95,526 | 56,550 (세션 누적) |

두 shadcn 결과는 줄 수와 파일 수가 비슷해요. 크게 갈린 건 무엇을 받았느냐예요. 스킬 쪽은 레지스트리의 현재 컴포넌트를 받았고 없는 쪽은 모델이 기억하는 옛 컴포넌트를 손으로 썼으니까요. 스킬 쪽 `node_modules`가 세 배인 이유도 찾았어요. `shadcn init`이 `@import "shadcn/tailwind.css"`를 쓰려고 CLI 패키지 `shadcn`을 앱의 런타임 의존성으로 넣는데, 복사본에서 이것만 빼면 126MB, 51개로 줄어요. 남은 큰 것은 화면에서 안 쓰는 49MB짜리 `lucide-react`와 21MB짜리 `@base-ui`예요.

### headless로 같은 확인을 돌려 보기

세 결과를 5262·5264·5265 포트에 `vite preview`로 띄우고 같은 Playwright 스크립트로 확인했어요. 공통 `behave.py`는 날짜 필터부터 확인하는 데다 `table.orders` 클래스에 기대서, shadcn `Table`이 그 클래스를 버리면 맞지 않아요. 그래서 역할 기반 선택자로 모달 부분만 옮긴 `scripts/modal_check.py`를 썼어요.

*[그림] 같은 요청의 세 결과(1100px 화면, headless Chromium). 오른쪽 스킬 쪽은 base-nova 프리셋 모양(배경 흐림, 회색 바닥 띠, 옅은 destructive 버튼)이 그대로 나왔어요.*

| 확인 항목 | 기준선 (`<dialog>`) | 스킬 없음 (Radix) | 스킬 있음 (Base UI) |
| --- | --- | --- | --- |
| 역할 | `dialog` | `alertdialog` + 설명 연결 | `alertdialog` + 설명 연결 |
| 열린 뒤 포커스 | 닫기 | 닫기 | 닫기 |
| Tab 순환 (150ms 기다림) | 브라우저 UI로 한 번 나감 | 모달 안에 갇힘 | 모달 안에 갇힘 |
| 배경의 다른 '취소' 클릭 | 막힘 | 막힘 | 막힘 |
| Esc / 닫기 | 닫힘, 상태 그대로 | 닫힘, 상태 그대로 | 닫힘, 상태 그대로 |
| 닫은 뒤 포커스 | 누른 '취소' 버튼 | 누른 '취소' 버튼 | 누른 '취소' 버튼 |
| 주문 취소 뒤 | 취소됨, 포커스 body | 취소됨, 포커스 body | 취소됨, 포커스 그 행 |
| 바깥 클릭 | 안 닫힘 | 안 닫힘 | 안 닫힘 |
| 390px 가로 넘침 / 콘솔 오류 | 없음 / 없음 | 없음 (표만 스크롤) / 없음 | 없음 (표만 스크롤) / 없음 |

요청한 동작은 셋 다 됐고 차이는 작은 데서 났어요. 스킬 쪽만 주문 취소 뒤 포커스를 그 행으로 돌렸고 마지막 열 머리글에 숨긴 "작업" 글자를 넣었어요. 헷갈린 점도 하나 적어 둘게요. 처음에는 Tab을 누르자마자 포커스를 읽었는데 Base UI 쪽은 모달 밖 `SPAN`과 `body`가 찍혔어요. Base UI는 모달 앞뒤에 포커스 가드로 보이는 `span`을 두고, 그곳에 온 포커스를 잠깐 뒤에 모달 안으로 돌려보내는 것으로 보여요. 150ms 기다렸다 읽으니 닫기와 주문 취소만 오갔거든요. 시험 스크립트를 쓸 때 알아 둘 만한 차이예요.

### 스킬 폴더가 앱 CSS에 들어갔어요

표의 CSS 크기에 이상한 점이 있었어요. 스킬 쪽 CSS는 53.05 kB로, 23.59 kB인 스킬 없는 쪽의 두 배가 넘어요. 컴포넌트 차이만으로는 너무 커서 `.claude` 폴더를 잠시 프로젝트 밖으로 옮기고 다시 빌드해 봤어요.

*실행 결과*

```
with .claude/skills in project (as delivered):     dist/assets/index-BQqXcZW5.css   53.05 kB │ gzip:   9.93 kB
.claude moved out of project temporarily:           dist/assets/index-Bp0v5Z7n.css   32.11 kB │ gzip:   6.51 kB
with `@source not "../.claude";` added to styles.css: dist/assets/index-Bp0v5Z7n.css   32.11 kB │ gzip:   6.51 kB
# classes present in the 53.05 kB CSS that only appear in the skill's rule examples (grep -o count):
bg-blue-500 1 / space-y-4 1 / text-emerald-600 1 / w-10 1
```

Tailwind v4는 `.gitignore`에 없는 프로젝트 파일을 모두 훑어 클래스 이름을 찾아요. 그러다 보니 `.claude/skills/`의 마크다운 예시에 적힌 클래스까지 CSS가 됐어요. 그중에는 스킬이 "이렇게 쓰지 마라"고 든 `bg-blue-500`, `space-y-4`, `text-emerald-600`도 있고요. 20.94 kB(65%)가 스킬 문서 몫이었는데, `styles.css`에 `@source not "../.claude";` 한 줄을 넣으니 32.11 kB로 돌아왔어요. 이전 실험의 앱도 같았어요(53.65 kB → 32.78 kB). 스킬을 프로젝트 범위로 설치하고 Tailwind v4를 쓰는 곳이면 어디서나 생길 수 있는 일이라 shadcn 스킬만의 문제는 아니에요.

### migrate-radix-to-base: alert-dialog를 Base UI로 옮기기

이전 스킬은 Radix로 된 shadcn 프로젝트가 있어야 해서 작은 예제를 따로 준비했어요. `shadcn init --name radix-app --template vite --base radix --preset nova`로 Vite+TypeScript 템플릿을 받는 데 26.4초가 걸렸어요. 여기에 `alert-dialog`와 `table`을 더하고 같은 주문 표와 확인 모달을 `<AlertDialogTrigger asChild>`로 짰어요. 팀이 고친 상황을 흉내 내려고 `alert-dialog.tsx`의 기본 폭을 `sm:max-w-sm`에서 `sm:max-w-md`로 바꾸고 주석을 달아 커밋했고요. git은 이 세션에만 허용했어요. 스킬이 브랜치와 컴포넌트별 커밋을 요구하거든요. 요청은 changelog 예시("migrate accordion to base-ui")처럼 짧게 줬어요.

```
주문 목록의 취소 확인 모달에 쓰는 alert-dialog를 Base UI로 옮겨 주세요.
```

세션은 SKILL.md와 매핑 문서 5개(67,343바이트)를 읽었어요. 이어서 `npx --no-install shadcn info --json`, 빌드 기준선, 레지스트리의 `radix-nova`·`base-nova` 원본 JSON 받기, 사용자 파일과 원본 비교까지 하고는 아무것도 바꾸지 않은 채 멈췄어요. 여기까지 100.4초, 도구 호출 14번이었고 답장은 영어였어요.

*실행 결과*

```
I haven't migrated anything yet. `alert-dialog` depends on `button`, which still runs on Radix, so the order needs your call first.
…
- **`alert-dialog.tsx`:** your team made one change to the stock file. The default width went from `sm:max-w-sm` to `sm:max-w-md`, with a comment explaining it. That change will carry over when I move the file to Base UI.
…
1. **Button first, then alert-dialog (recommended).** …
2. **alert-dialog only.** …
…
- **"주문 취소" button:** Base UI has no "Action" part. In the official Base UI version, the confirm button is a plain button that doesn't close the dialog when clicked. … The skill says to flag changes like this rather than patch them, so I'll leave it as is and note it in the report.
```

SKILL.md의 "다른 래퍼가 아직 Radix면 멈추고 그것부터 권하라"는 규칙을 그대로 지킨 거예요. 고친 폭도 비교만으로 찾아냈고요. "1번으로, 주문 취소는 지금처럼 닫히게"라고 답하자 나머지를 했는데 267.6초, 도구 호출 37번이 걸렸어요.

- `migrate/base-ui` 브랜치를 만들고 `@base-ui/react`를 깔았어요.
- `button`: 원본과 한 줄도 다르지 않았어요. 그래서 `base-nova` 원본을 `button-base.tsx`로 쓰고, 쓰는 곳(`alert-dialog.tsx`)을 옮긴 뒤 이름을 되돌려 커밋했어요.
- `alert-dialog`: `git merge-file`로 3-way 병합해 충돌 한 곳(주석 옆 `Content`가 `Popup`으로 바뀐 줄)을 손으로 풀었어요. `Action`은 개발자 요청대로 `AlertDialogPrimitive.Close` 위에 `Button`을 렌더하게 바꾸고 `우리 팀 수정:` 주석을 달았어요. `App.tsx`는 트리거의 `asChild`를 `render={<Button … />}`로 바꾼 것뿐이에요.
- 마지막 Radix 래퍼였으니 `components.json`을 `base-nova`로 바꾸고 `radix-ui`를 지웠어요. 그런 다음 `grep`으로 남은 Radix를 찾았고 `npm run build`와 `eslint`를 통과시켰어요. jsdom으로 확인한 뒤에는 확인 파일을 지우고 커밋했고요.

남은 건 커밋 두 개와 `.migration/button.md`, `.migration/alert-dialog.md`예요. 보고서는 스킬이 정한 네 절을 그대로 따랐더라고요.

*실행 결과*

```
# alert-dialog

2026-12-04, golden pair with a merge (`git merge-file` of the user's file, the radix-nova golden and the base-nova golden; one conflict resolved by hand; progressive mode). …

## Behavior changes

- Action closing: Radix `AlertDialog.Action` closed the dialog. Base UI has no Action part. The stock base wrapper does not close; this project's wrapper does, at the developer's request. If you later re-sync from the registry with `shadcn add alert-dialog --overwrite`, this change is lost.
- Initial focus: Radix focused Cancel on open. Base UI focuses the first tabbable element, which here is also "닫기" …
- The Base UI `Portal` renders a wrapper `<div>`; Radix rendered nothing extra.
…
## Verify by hand

- Click "취소" on a 결제완료 row: the dialog opens wide enough to fit the order number and amount on one line at sm width and above (max-w-md), …
```

옮기기 전과 뒤를 같은 스크립트로 확인했어요. 모달 폭은 둘 다 448px(`max-w-md`)이라 팀 수정이 살아 있었어요. 열린 뒤 포커스(닫기), Tab 순환, Esc, 닫기, 주문 취소, 바깥 클릭, 콘솔 오류 없음까지 모두 같았고요. diff는 보고서 포함 +98/−49줄이고 JS는 298.27 kB에서 318.47 kB(gzip 96.16 → 103.11)로 늘었어요. changelog는 "Radix 컴포넌트 36개를 약 25분, 컴포넌트당 약 1만 토큰에 옮겼다"고 해요. 이번에는 컴포넌트 두 개에 실제 작업 시간이 약 6분이었어요. 토큰은 하위 세션이 세션 전체 값(138,383)만 알려 줘서 컴포넌트당 값과 견줄 수 없었고요.

### 네트워크와 텔레메트리

shadcn CLI 소스(`packages/shadcn`, `packages/registry`)에서 `telemetry`, `posthog`, `analytics`를 찾아봤는데 수집 코드는 없었어요. 레지스트리 요청은 `https://ui.shadcn.com/r`로 가는데, 이 주소는 환경변수 `REGISTRY_URL`로 바꿀 수 있어요. 요청에는 `User-Agent: shadcn`이 붙고 검색어는 레지스트리에 쿼리 파라미터로 넘어가요. `owner/repo` 꼴 GitHub 레지스트리는 `GH_TOKEN`·`GITHUB_TOKEN`이나 설치된 `gh` CLI의 저장된 github.com 인증을 써요. 실제로 무엇이 나가는지 보려고 5261 포트에 연결 대상만 적는 CONNECT 프록시를 띄우고 CLI를 그 프록시로 돌렸어요.

*실행 결과*

```
info --json (기존 앱)                        registry.npmjs.org ×15 (npx가 shadcn 받기)
init -y -b base -p nova (Tailwind 없는 앱)   registry.npmjs.org ×1, ui.shadcn.com ×2
init --template vite -b radix (새 프로젝트)  github.com ×3, ui.shadcn.com ×4, registry.npmjs.org ×31
add alert-dialog table                       registry.npmjs.org ×1, ui.shadcn.com ×1
```

`info`는 프로젝트 파일만 읽고 shadcn 서버에 가지 않았어요. 템플릿 init은 GitHub에서 템플릿을 받고요. skills CLI 1.9.1은 기본으로 skills.sh에 설치 기록을 보내는데 이번에는 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`로 껐어요. 세 앱의 의존성 트리를 `npm query`로 훑어봐도 설치 스크립트가 있는 패키지는 없었어요.

## 다른 스킬과 무엇이 다른가

위키에 있는 디자인 스킬들([Impeccable](2026-12-01-impeccable.html), Anthropic `frontend-design`, Hallmark)은 "어떻게 보이게 할까"를 다뤄요. shadcn 스킬이 다루는 건 "이 라이브러리를 맞게 쓰는 법"이에요. 어떤 컴포넌트를 고르고 어떤 props를 쓰고 어떤 CLI 플래그를 주는지요. 성격으로는 [modern-web-guidance](2026-12-01-modern-web-guidance-src.html)처럼 만든 쪽이 직접 내는 도구 설명서에 가까워요. 다만 정적인 문서에 그치지 않고 `` !`…` `` 주입과 CLI로 지금 프로젝트와 지금 레지스트리를 읽게 한다는 점이 달라요.

[Anthropic 예제 스킬](2026-12-04-anthropic-skills.html)의 `web-artifacts-builder`도 shadcn을 써요. 다만 그쪽은 Tailwind 3.4.1과 Radix로 만든 shadcn 컴포넌트 43개를 tarball로 묶어 두고 풀어 쓰는 방식이에요. 레지스트리가 바뀌어도 묶음은 그대로죠. shadcn 스킬 쪽은 이번에 본 것처럼 같은 요청에 오늘 기본값(Base UI)을 받아요. 그래서 두 스킬을 한 프로젝트에 같이 넣으면 서로 다른 시점의 shadcn을 말하게 될 수 있어요.

## 써 보니

### 좋았던 점

- 스킬이 모델의 기억을 오늘 레지스트리로 바꿔 줬어요. 같은 요청에 스킬 없는 쪽은 옛 `new-york`·Radix·`clsx`를, 스킬 쪽은 `base-nova`·Base UI·`cn`을 받았거든요.
- "문서를 먼저 받아 읽어라"는 지시가 실제로 버그를 막았어요. Base UI판 `AlertDialogAction`이 모달을 닫지 않는다는 점을 스킬 세션은 문서에서 찾아 처리했어요. 이전 세션은 같은 차이를 동작 변경으로 표시하고 먼저 물었고요.
- 이전 스킬의 "멈추고 물어라", "고친 곳은 비교로 찾아 옮겨라" 규칙이 그대로 작동했어요. 팀이 바꾼 폭이 이전 뒤에도 448px로 남았어요. 보고서와 커밋이 나뉘어 있어 무엇이 바뀌었는지 따라가기도 쉬웠고요.
- shadcn CLI 자체에는 텔레메트리 코드가 없고, `info`는 네트워크를 쓰지 않았어요.

### 아쉬웠던 점

- 비용이 늘었어요. 스킬 쪽은 시간 1.26배, 도구 호출 2배, 보고된 토큰 1.57배였어요. 네이티브 `<dialog>` 기준선과 견주면 새 의존성 8개, CSS 23~53 kB, `node_modules` 195MB가 따라오고요. "shadcn으로"라고 요청한 이상 피할 수 없는 몫이지만, 확인 모달 하나가 목적이면 기준선 쪽이 훨씬 가벼워요.
- SKILL.md의 `init --preset base-nova` 예시가 CLI 4.24.0의 기존 프로젝트에서 "Invalid preset"으로 실패했어요. 세션이 도움말을 보고 고치긴 했지만 한 번 헛걸음한 거죠.
- 기존 앱에 Tailwind를 붙이는 방법은 스킬에 없어요. shadcn을 처음 들이는 레거시 화면이라면 이 부분은 모델 지식에 맡겨야 해요.
- 스킬 폴더가 Tailwind 스캔에 걸려 CSS가 65% 늘었어요. 스킬을 설치한 뒤 빌드 크기를 한 번 보는 게 좋아요.
- 스킬 세션이 확인용 파일 8개를 세션 규칙을 어기고 프로젝트 밖 임시 폴더에 썼어요. 문서 사본과 `styles.css`·`package.json` 백업이에요. 스킬이 시킨 일은 아니지만 문서를 `curl`로 받으라는 지시가 그 계기였어요. 파일은 작업 폴더로 옮겨 두었어요.

> **주의: 주의: 확인 없이 `@latest`를 받아 실행하게 허용해요**
>
> `shadcn` 스킬의 `allowed-tools`는 `npx shadcn@latest *`를 확인 없이 실행하게 해요. 본문의 `` !`npx shadcn@latest info --json` ``도 스킬을 불러올 때마다 npm의 최신 shadcn을 받아(캐시에 없으면) 실행하고요. 버전을 고정하지 않으니 npm에 올라온 그때의 shadcn이 에이전트 권한으로 도는 거예요. CLI가 안에서 돌리는 `npm install`도 설치 스크립트를 막지 않아요. 그러니 이번처럼 프로젝트에 `ignore-scripts=true`를 두거나 사내에서는 CLI 버전을 고정해 쓰는 편이 안전해요. `owner/repo` GitHub 레지스트리를 쓰면 CLI가 `gh`의 저장된 인증을 쓴다는 것도 알아 두세요.

## 어디에 써먹을 수 있을까

### to-be 화면을 shadcn으로 옮길 때 스킬을 켜 두기 (해 봤어요)

레거시 화면을 React로 옮기며 표·모달·폼을 shadcn으로 바꿀 때 스킬을 프로젝트에 넣어 두면, 에이전트가 기억 속 옛 API 대신 레지스트리의 지금 컴포넌트를 받아요. 이번 예제처럼 Tailwind가 없는 화면이라면 Tailwind와 별칭은 미리 붙여 두고 시키는 게 좋아요. init 단계의 헛걸음이 줄거든요.

### Radix에서 Base UI로 한 컴포넌트씩 옮기기 (작게 해 봤어요)

이미 shadcn+Radix로 만든 화면이 있다면 `migrate-radix-to-base`로 하나씩 옮기고 커밋과 `.migration/` 보고서로 리뷰할 수 있어요. 컴포넌트 두 개짜리 예제에서는 팀 수정이 살아남았고 동작 차이는 표시만 하고 물었어요. 다만 큰 프로젝트에서 얼마나 걸리는지는 확인하지 못했어요.

### 스킬을 넣은 프로젝트에서 Tailwind 스캔 범위 닫기 (해 봤어요)

shadcn 스킬이든 다른 스킬이든 `.claude/skills/`를 프로젝트에 두고 Tailwind v4를 쓴다면 CSS 진입 파일에 `@source not "../.claude";`를 넣어 두세요. 이번 예제에서는 이 한 줄로 20.94 kB가 줄었어요.

### 사내 레지스트리와 스킬을 함께 내기 (아이디어)

사내 디자인 시스템을 shadcn 레지스트리 형식(`registry.json`, `components.json`의 `registries`)으로 낸다고 해 볼게요. 여기에 스킬의 "레지스트리를 추측하지 말고 물어라", "추가 전에 `--dry-run`" 규칙을 그대로 쓰면 에이전트가 사내 컴포넌트를 공개 레지스트리와 섞지 않게 할 수 있을 것 같아요. 스킬의 `evals/evals.json`(문항 10개, 기대 항목 5~12개씩)은 팀 규칙을 시험하는 틀로 빌려 쓸 만하고요.

## 마치며

shadcn 스킬은 "shadcn을 잘 아는 모델"과 "오늘의 shadcn" 사이를 CLI로 이어 줘요. 같은 요청에서 스킬 없는 세션도 동작하는 모달을 내놓았지만 받은 것은 몇 세대 전 모양이었어요. 스킬 세션은 CLI로 지금 기본값을 받고 문서를 읽어 Base UI의 차이까지 처리했고요. 대신 시간과 의존성이 늘고 스킬 폴더가 빌드에 섞이는 일이 생겨요. 이전 스킬은 규칙을 지키는 모습이 특히 좋았어요. 멈춰야 할 때 멈추고, 바꾼 것과 바꾸지 않은 것을 파일로 남기거든요. shadcn을 이미 쓰거나 Base UI로 옮길지 고민하는 팀이라면 예제 복사본에 먼저 넣어 보길 권해요.

```
npx skills add shadcn/ui        # 프로젝트 안에서, 두 스킬이 .claude/skills/로 들어가요
# Tailwind v4를 쓴다면 CSS 진입 파일에
@source not "../.claude";
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0 (headless Chromium) |
| 버전 | shadcn-ui/ui 커밋 4057453 (2026-12-03), shadcn CLI 4.24.0, skills CLI 1.9.1, `@base-ui/react` 1.9.0 |
| 설치·첫 실행까지 | 스킬 설치 3.4초, 이전 실험용 템플릿 `init` 26.4초 |
| 하위 세션 | 3개, 모두 Claude Opus 5.5. 스킬 있음 488.6초·47회 (+ 질문 답장 5.7초·0회), 스킬 없음 387.4초·23회, 이전 1차 100.4초·14회 + 2차 267.6초·37회 (전사 타임스탬프로 잰 턴별 값) |
| 라이선스 · 스타 | MIT · ★ 129,909 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/shadcn-skills` (sparse, 12MB) |
| 포트 | 5261 (연결 기록 프록시), 5262~5266 (`vite preview`). 끝나고 모두 닫았어요 |
| 폴더 밖에 남은 것 | 없음. 스킬 세션이 세션 임시 폴더에 쓴 파일 8개(약 276KB)는 `work/shadcn-skills/logs/subsession-scratch/`로 옮겼어요. npx·npm 캐시(`~/.npm`)와 가짜 HOME(`work/shadcn-skills/home`)은 캐시 범위예요 |

하위 세션 흉내의 한계: 개발자 답장은 SendMessage로 보냈는데, 이전 세션의 전사에는 이것이 "Another Claude session sent a message"로 보였어요. 세션은 그래도 답을 따랐어요. 스킬 없는 세션이 CLI를 쓰지 않은 데에는 세션 규칙을 읽는 방식이 섞여 있어요. 각 조건 한 번씩만 돌렸어요.

```
# 준비
git clone --depth 1 --filter=blob:none --sparse https://github.com/shadcn-ui/ui repos/shadcn-skills
git sparse-checkout set skills 'apps/v4/content/docs/(root)' apps/v4/content/docs/changelog apps/v4/content/docs/registry apps/v4/content/docs/installation packages/shadcn packages/registry
cp -R work/_skills-bench/base work/shadcn-skills/app-skill; cp -R … app-plain
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add shadcn/ui --agent claude-code -y   # app-skill, radix-app
printf 'ignore-scripts=true\n' > .npmrc                                                              # 두 앱 모두
python3 -I scripts/logproxy.py 5261 logs/12-proxy-info.txt &                                       # 연결 대상 기록
HTTPS_PROXY=http://127.0.0.1:5261 npx -y shadcn@latest info --json / init … / add …
# 하위 세션 (Agent 도구, general-purpose, 같은 모델)
prompts/20-prompt-skill.txt, prompts/21-prompt-plain.txt, prompts/25-prompt-migrate.txt
# 확인
python3 -I work/_skills-bench/diffstat.py <app> HEAD~1 HEAD
npx vite preview --port 5262|5264|5265|5266
uv run --quiet --with playwright==1.63.0 python -I scripts/modal_check.py http://127.0.0.1:<port>/ <label> shots
uv run --quiet --with playwright==1.63.0 python -I scripts/tab_probe.py … 150
uv run --quiet --with playwright==1.63.0 python -I scripts/scrollw.py|overflow.py …   # 390px
npx -y shadcn@4.24.0 mcp   # stdio로 initialize, tools/list, tools/call
# 기록: logs/00-gh-api.txt … logs/99-ports-free.txt
```
