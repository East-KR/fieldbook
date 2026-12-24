---
name: 2026-12-04-shadcn-skills
description: "원문 글: shadcn 공식 스킬, 구버전 학습 기억 대신 CLI로 최신 Base UI 적용. shadcn/ui 저장소에 내장된 에이전트 스킬 두 개인 shadcn과 migrate-radix-to-base를 공통 예제 앱에 적용해 무스킬 세션과 나란히 비교했습니다."
metadata:
  type: "article"
  title: "shadcn 공식 스킬, 구버전 학습 기억 대신 CLI로 최신 Base UI 적용"
  date: "2026-12-04"
  repo: "shadcn-ui/ui"
  tags: ["AI×FE", "에이전트 스킬", "디자인 시스템", "React", "MCP"]
  reading_minutes: 27
  byline: "github.com/shadcn-ui/ui 읽는 데 27분 커밋 4057453 (2026-12-03), shadcn CLI 4.24.0"
  human_page: "../../site/2026-12-04-shadcn-skills.html"
---

# shadcn 공식 스킬, 구버전 학습 기억 대신 CLI로 최신 Base UI 적용

shadcn/ui 저장소에 내장된 에이전트 스킬 두 개인 shadcn과 migrate-radix-to-base를 공통 예제 앱에 적용해 무스킬 세션과 나란히 비교했습니다.

## 요약

shadcn/ui 저장소에 내장된 에이전트 스킬 두 개를 예제 앱에 적용해 무스킬 세션과 비교했습니다. 스킬 적용 세션은 CLI로 현재 기본값인 Base UI 컴포넌트를 내려받은 반면 무스킬 세션은 학습 기억에 남아 있던 구버전 Radix 코드를 직접 작성했습니다.

**판정: 조건부 추천** shadcn/ui를 이미 사용하거나 Radix에서 Base UI로 전환을 검토하는 팀이라면 예제 복사본에 먼저 적용해 볼 만합니다. 다만 실행 시간과 의존성 용량이 늘어나고 스킬이 `npx shadcn@latest`를 확인 없이 실행하도록 허용합니다. 에이전트 비교는 하위 세션 재현 환경에서 조건당 1회씩 수행했습니다.

### shadcn 스킬 실행 절차

1. **모델 자동 호출**: `user-invocable: false` 설정으로 사용자가 직접 부르지 않고 모델이 설명을 보고 로드합니다.
2. **프로젝트 정보 주입**: 로드 시점에 `npx shadcn@latest info --json` 출력이 맥락에 자동 삽입됩니다.
3. **공식 문서 선행 열람**: 컴포넌트 추가나 수정 전에 `docs` 명령으로 문서 URL을 받아 읽게 합니다.
4. **사전 확인 후 설치**: `add --dry-run`으로 변경분을 먼저 확인한 뒤 CLI로 레지스트리 컴포넌트를 추가합니다.

### 모델 학습 시점과 현재 레지스트리 기본값의 차이

shadcn/ui는 패키지 설치 대신 컴포넌트 소스를 프로젝트에 직접 복사해 쓰는 React 컴포넌트 모음입니다. 에이전트에 화면 구현을 맡길 때 가장 빈번하게 선택되지만 변경 속도도 빠릅니다. 2026년 7월 기본 프리미티브가 Radix에서 Base UI로 전환됐고 스타일 프리셋 이름과 `cn()` 유틸리티 구성도 바뀌었습니다.

모델이 학습한 예전 shadcn과 현재 레지스트리가 내려주는 코드 사이의 간극을 줄이기 위해 공식 레포 안에 에이전트 스킬이 포함돼 있습니다. 다른 스킬 글과 동일한 `order-admin` 예제 앱에서 스킬 유무가 실제 결과물을 어떻게 바꾸는지 확인했습니다.

**모델이 기억하는 구버전 shadcn**

- 기본 프리미티브가 Radix 기반
- 스타일 이름이 `new-york`
- `cn()`을 `clsx`와 `tailwind-merge`로 구성

**현재 레지스트리의 shadcn**

- 기본 프리미티브가 Base UI 기반
- `base-nova` 등 신규 프리셋 체계
- `cn()`을 전용 `cn` 패키지로 구성

### 저장소에 내장된 일반 사용 스킬과 마이그레이션 스킬

스킬 파일은 레포 루트 `skills/` 폴더에 들어 있으며 설치 명령은 `npx skills add shadcn/ui` 하나입니다. 자체 CLI 대신 Vercel의 skills CLI로 배포되며 예제 복사본에 설치하자 3.4초 만에 `.claude/skills/` 아래 파일 32개, 총 420KB가 복사됐습니다.

`shadcn` 스킬은 현재 규격에 맞는 컴포넌트 추가와 조합 규칙을 다룹니다. 핵심 원칙 네 가지와 `rules/*.md` 7개, 컴포넌트 선택 표, CLI 작업 순서를 담고 있으며 레지스트리가 불분명할 때 임의 추측 대신 사용자에게 묻도록 강제합니다. `migrate-radix-to-base`는 기존 Radix 래퍼를 Base UI로 하나씩 전환하면서 `.migration/` 보고서를 남기는 절차형 스킬입니다.

**shadcn**

- 파일 22개, SKILL.md 299줄
- 로드 시 `info --json` 출력 자동 주입
- 문서 열람과 `add --dry-run` 선행 및 CLI 사용 강제

**migrate-radix-to-base**

- 파일 10개, SKILL.md 173줄
- 레지스트리 원본과 대조해 팀 커스텀 변경점 추출
- 하위 의존 래퍼가 아직 Radix면 멈추고 순서 확인

shadcn CLI에는 7개 도구를 제공하는 MCP 서버도 내장돼 있으나 레지스트리 탐색 기능은 스킬과 CLI 조합만으로도 동일하게 수행되므로 이번 실험에서는 MCP를 별도로 연결하지 않았습니다.

### 주문 표 및 취소 확인 모달 전환 과제 비교

대상 앱은 Tailwind가 없는 React 19.3.1 및 Vite 8.3.8 주문 조회 화면이며 주문 표를 shadcn/ui 컴포넌트로 바꾸고 취소 전 확인 모달을 띄워 달라는 동일한 요청을 두 세션에 전달했습니다.

스킬 적용 세션은 첫 호출에서 SKILL.md를 읽고 `info --json`을 실행했습니다. Tailwind v4와 경로 별칭을 구성한 뒤 실행한 첫 `init`은 SKILL.md 예시인 `--preset base-nova`를 CLI 4.24.0이 기존 프로젝트에서 거부해 실패했으나, 도움말을 확인해 즉시 `--base base --preset nova`로 교정한 뒤 지침 순서를 그대로 따랐습니다.

1. **info**: SKILL.md 열람 직후 프로젝트 구성 확인
2. **init**: Tailwind v4와 `@/` 별칭 설정 후 `--base base --preset nova` 실행
3. **docs**: 컴포넌트 문서 URL을 조회해 `curl`로 본문 확인
4. **add**: `add --dry-run` 사전 확인 후 컴포넌트 설치

공식 문서를 먼저 읽은 덕분에 Base UI 기반 `AlertDialogAction`이 클릭 후 모달을 자동으로 닫지 않는 차이를 사전에 파악해 열림 상태를 직접 제어했고, `init`이 추가한 Geist 글꼴에 한글이 없는 점도 확인해 기존 Pretendard로 되돌렸습니다.

반면 무스킬 세션은 패키지 설치를 `npm install --ignore-scripts`로 제한한 공통 규칙을 CLI 실행 금지로 해석해 shadcn CLI를 한 번도 쓰지 않고 구버전 Radix 패키지를 설치한 뒤 기억에 의존해 `button`, `table`, `alert-dialog` 코드를 직접 작성했습니다.

### 동일한 모달 동작 통과와 레지스트리 세대 차이

네이티브 `<dialog>`를 쓴 공통 기준선까지 세 결과물을 `vite preview`로 띄워 동일한 Playwright 스크립트로 검증했습니다. 요구한 기능은 세 결과물 모두 통과했고 세부 동작에서는 스킬 적용 세션만 주문 취소 후 해당 행으로 포커스를 복귀시켰습니다.

결정적인 차이는 설치된 컴포넌트 세대였습니다. 스킬 세션은 현재 레지스트리 기본본을 내려받았고 무스킬 세션은 예전 Radix 스타일 코드를 수동으로 재작성했으며, 그 대가로 스킬 세션이 시간 1.26배와 도구 호출 2배를 더 썼습니다.

*[그림] 1100px 폭 headless Chromium에서 캡처한 세 결과물 비교이며 오른쪽 스킬 적용 화면에 base-nova 프리셋 디자인이 그대로 반영됐습니다.*

- 488.6 / 387.4 초: 세션 소요 시간, 스킬 적용 / 미적용 1회
- 47 / 23 회: 도구 호출 횟수, 스킬 적용 / 미적용 1회
- 9 / 0 회: shadcn CLI 실행 횟수, 스킬 적용 / 미적용 1회
- 195 / 57 MB: `node_modules` 용량, 스킬 적용 / 미적용

스킬 세션의 `node_modules` 용량이 세 배 이상 커진 주원인은 `shadcn init`이 CLI 패키지인 `shadcn` 자체를 런타임 의존성에 추가하기 때문이며 이를 제거하면 126MB로 줄어듭니다.

### 프로젝트 내 스킬 문서 스캔으로 인한 Tailwind v4 CSS 비대화

빌드 산출물 점검 중 스킬 적용 버전의 CSS가 53.05 kB로 무스킬 버전 23.59 kB의 두 배를 넘는 현상이 발견됐습니다. `.claude` 폴더를 임시로 프로젝트 밖으로 빼고 다시 빌드하자 32.11 kB로 줄었습니다.

Tailwind v4는 `.gitignore`에 제외되지 않은 모든 파일을 스캔해 유틸리티 클래스를 추출하므로 `.claude/skills/` 마크다운의 금지 예시인 `bg-blue-500` 같은 클래스까지 번들에 포함됩니다. 프로젝트 범위로 스킬을 설치하고 Tailwind v4를 쓰는 모든 환경에서 공통으로 발생하는 현상입니다.

- 53.05 → 32.11 kB: `@source not` 선언 추가 전후 빌드 CSS 크기
- 20.94 kB: 스킬 마크다운 예시에서 유입된 불필요 CSS 비중 65%

```
@source not "../.claude";
```

### 커스텀 수정 폭 448px을 보존한 Radix에서 Base UI로의 전환

`migrate-radix-to-base` 검증을 위해 Radix 기반 shadcn 프로젝트를 별도로 구성하고 팀 커스텀 상황을 재현하려 `alert-dialog.tsx` 기본 폭을 `sm:max-w-md`로 수정해 커밋한 뒤 Base UI 전환을 요청했습니다.

세션은 매핑 문서와 레지스트리 원본 JSON을 비교한 뒤 파일을 건드리지 않고 먼저 멈춰 질문했습니다. `alert-dialog`가 아직 Radix 기반인 `button`을 참조하므로 전환 순서와 클릭 시 닫힘 동작 유지 여부를 먼저 결정해 달라는 확인이었고, 커스텀 폭 변경도 원본 비교만으로 정확히 찾아냈습니다.

1. **사전 비교 및 질문**: 100.4초, 도구 호출 14회 동안 원본 대조만 수행 후 대기
2. **button 선행 전환**: 커스텀 변경이 없어 `base-nova` 원본으로 교체 후 커밋
3. **alert-dialog 병합**: `git merge-file` 3-way 병합 후 충돌 1건 수동 해결
4. **설정 정리**: `components.json`을 `base-nova`로 갱신하고 `radix-ui` 제거

최종 산출물로 컴포넌트별 커밋 두 개와 `.migration/` 보고서 두 편이 남았습니다. 전환 전후를 동일 스크립트로 측정한 결과 커스텀 모달 폭 448px과 포커스 순환, Esc 닫기 동작이 모두 그대로 유지됐습니다. 컴포넌트 두 개 전환에 약 6분이 걸렸으며 대규모 프로젝트 소요 시간은 별도 확인이 필요합니다.

### 검증 결과

**된 것**

- 스킬 적용 세션이 현재 기본 규격인 `base-nova`, Base UI, `cn` 패키지를 정확히 설치했습니다
- 공식 문서를 선행 열람해 Base UI `AlertDialogAction`의 자동 닫힘 미지원 차이를 사전에 처리했습니다
- 마이그레이션 스킬이 선행 의존성을 감지해 먼저 질문하고 커스텀 모달 폭 448px을 보존했습니다
- shadcn CLI 소스 코드 내에 별도 텔레메트리 수집 로직은 없었습니다

**안 된 것과 아쉬운 점**

- 무스킬 세션 대비 시간 1.26배, 도구 호출 2배, 토큰 1.57배를 더 소모했습니다
- SKILL.md에 적힌 `init --preset base-nova` 예시가 기존 프로젝트의 CLI 4.24.0에서 실패했습니다
- Tailwind가 없는 기존 앱에 초기 설정을 붙이는 절차는 스킬 문서에 없습니다
- 스킬 마크다운 폴더가 Tailwind v4 스캔에 포함돼 빌드 CSS가 65% 증가했습니다
- 스킬 세션이 문서 확인 과정에서 프로젝트 외부 임시 경로에 파일 8개를 기록했습니다

### 적합한 상황

**적합한 경우**

- 현대화 to-be 화면의 표, 모달, 폼을 최신 shadcn/ui로 구축하는 팀
- 기존 shadcn 및 Radix 기반 화면을 커스텀 수정을 유지한 채 Base UI로 점진 전환하려는 팀
- 내부 디자인 시스템 레지스트리에 컴포넌트 사용 규칙 스킬을 결합하려는 조직

**맞지 않는 경우**

- 단순 확인 모달 하나만 필요해 네이티브 `<dialog>`만으로 충분한 프로젝트
- Tailwind와 경로 별칭 도입 자체가 부담스러운 레거시 앱

### 활용 시나리오

- **신규 화면을 최신 shadcn/ui 규격으로 구축할 때** [직접 확인]: 스킬을 배치하면 에이전트가 구버전 Radix 기억 대신 현재 레지스트리 컴포넌트를 CLI로 설치합니다. Tailwind와 별칭 설정은 미리 마쳐 두는 편이 효율적입니다.
- **커스텀 수정된 Radix 컴포넌트를 Base UI로 점진 전환할 때** [직접 확인]: `migrate-radix-to-base`가 원본 대조와 3-way 병합으로 팀 수정 사항을 유지한 채 컴포넌트별 커밋과 `.migration/` 보고서를 남깁니다.
- **Tailwind v4 프로젝트에서 스킬 문서의 CSS 혼입을 막을 때** [직접 확인]: CSS 진입 파일에 `@source not "../.claude";` 한 줄을 선언해 이번 예제 기준 불필요한 CSS 20.94 kB를 제거했습니다.
- **사내 전용 컴포넌트 레지스트리와 사용 규칙을 함께 배포할 때** [아이디어]: 레지스트리 미지정 시 질문 강제와 `--dry-run` 선행 규칙을 차용해 공개 레지스트리와의 혼용을 막는 구성을 검토할 수 있습니다.

### 설치 전 확인 사항

- [중간] `allowed-tools` 선언이 `npx shadcn@latest *` 명령을 확인 없이 허용하며 스킬 로드 시마다 버전 고정 없는 최신 패키지가 에이전트 권한으로 실행됩니다.
- [중간] shadcn CLI 내부에서 호출하는 `npm install`은 패키지 설치 스크립트를 차단하지 않으므로 `.npmrc`에 `ignore-scripts=true` 설정이 필요합니다.
- [낮음] `owner/repo` 형식 GitHub 레지스트리 조회 시 로컬 `gh` CLI에 저장된 인증 토큰을 자동으로 사용합니다.
- [낮음] 설치에 쓰는 skills CLI 1.9.1은 기본으로 skills.sh에 이벤트를 보내므로 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1` 설정이 필요합니다.

### 시작 명령

```
npx skills add shadcn/ui        # 프로젝트 안에서, 두 스킬이 .claude/skills/로 들어가요
# Tailwind v4를 쓴다면 CSS 진입 파일에
@source not "../.claude";
```

## 세 줄 요약

- shadcn/ui 레포의 `skills/` 폴더에는 스킬 두 개가 들어 있습니다. `shadcn`은 로드 시점에 `npx shadcn@latest info --json` 결과를 맥락에 주입한 뒤 `init`, `docs`, `add --dry-run` 등 CLI 절차와 조합 규칙을 따르게 합니다. `migrate-radix-to-base`는 기존 Radix 래퍼를 Base UI로 하나씩 옮기며 `.migration/` 보고서를 작성하게 합니다.
- 주문 표와 취소 모달을 shadcn/ui로 전환하라는 동일 요청에서 스킬 적용 세션은 CLI로 현재 기본값인 Base UI와 base-nova 프리셋을 설치한 반면, 무스킬 세션은 CLI 호출 없이 학습 기억 속 구버전 new-york 및 Radix 코드를 직접 작성했습니다. 두 결과물 모두 동일한 headless 브라우저 검증을 통과했으나 스킬 세션이 시간 1.26배, 도구 호출 2배를 썼습니다. 마이그레이션 스킬은 alert-dialog가 Radix button에 의존하는 점을 먼저 짚어 질문한 뒤 팀이 수정한 모달 폭을 유지한 채 커밋 두 개로 이전을 마쳤습니다.
- 실무 적용 시 Tailwind v4가 프로젝트 내부 `.claude/skills/` 마크다운까지 스캔해 빌드 CSS가 32.11 kB에서 53.05 kB로 늘어나는 현상을 주의해야 하며 `@source not` 한 줄로 해결됩니다. 이미 shadcn을 쓰거나 Radix에서 Base UI 전환을 앞둔 팀에 적합합니다.

shadcn/ui는 외부 패키지 의존성 대신 컴포넌트 소스 파일을 프로젝트에 직접 복사하는 방식을 정착시킨 React 컴포넌트 모음이며 코딩 에이전트가 화면을 만들 때 가장 자주 쓰는 도구이기도 합니다. 다만 변경 주기가 빨라 2026년 7월 기본 프리미티브가 Radix에서 Base UI로 바뀌었고 `cn()` 유틸리티는 `clsx`와 `tailwind-merge` 조합에서 전용 `cn` 패키지로, 스타일 체계는 `new-york`에서 `base-nova` 등 프리셋 방식으로 전환됐습니다. 그 결과 모델이 학습한 코드와 현재 레지스트리가 제공하는 코드가 어긋나기 쉽습니다.

shadcn 팀은 이 버전 간극을 줄이기 위해 공식 저장소 안에 에이전트 스킬을 포함했습니다. 앞선 스킬 분석과 동일한 예제 앱 `order-admin`에 스킬을 설치해 에이전트의 실제 작업 과정이 어떻게 달라지는지 확인했습니다. 레거시 화면 현대화 작업에서 to-be 화면을 shadcn으로 구성하는 경우가 많아 실무 적용성을 중점적으로 살폈습니다.

## 저장소 내장 스킬 2종의 파일 구성과 배경

스킬 원본은 레포 루트의 `skills/` 폴더에 있습니다. 저장소는 MIT 라이선스에 2026-12-04 기준 스타 129,909개이며 분석 커밋은 2026-12-03자 4057453입니다. 전체 저장소 규모가 커서 `git clone --depth 1 --filter=blob:none --sparse`로 클론한 뒤 `skills`, 일부 문서, `packages/shadcn`, `packages/registry`만 체크아웃해 12MB만 내려받았습니다.

| 스킬 | 파일 | 마크다운 합계 | SKILL.md | 최초 추가일 |
| --- | --- | --- | --- | --- |
| `shadcn` | 총 22개: 규칙 7개, 참고 문서 6개, evals 1개, 스크립트 1개, 이미지 및 예제 5개, `agents/openai.yml` | 147,795바이트 | 299줄, 22,307바이트 | 2026-02-26 커밋 b9b30a2, 누적 커밋 32개 |
| `migrate-radix-to-base` | 총 10개: SKILL.md 및 매핑 표 9개 | 176,645바이트 | 173줄, 9,313바이트 | 2026-07-03 (f3e7de1) |

공식 문서에서는 `/docs/skills` 페이지와 changelog 두 곳에서 배경을 설명합니다. 기본 스킬은 2026년 3월 shadcn/cli v4 발표 때 에이전트의 구현 오류를 줄이고 디자인 시스템 규칙을 맞추는 용도로 처음 공개됐습니다. 이어 2026년 7월 2일 Base UI 기본 전환 발표에서 자동 코드모드가 사용자 커스텀 컴포넌트를 깨뜨리는 한계를 해결하기 위해 변경된 API와 동작 차이를 지침으로 제공하고 실제 병합은 에이전트가 수행하게 하는 마이그레이션 스킬을 추가했습니다.

### shadcn 스킬의 동적 컨텍스트 주입과 CLI 강제 규칙

프런트매터 설정부터 일반 정적 문서형 스킬과 구조가 다릅니다.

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

`user-invocable: false`로 선언돼 사용자가 `/shadcn` 명령으로 직접 부르지 않고 모델이 설명을 보고 자동 로드합니다. `allowed-tools`는 `npx shadcn@latest …` 명령을 사용자 확인 없이 실행하도록 허용하며, 본문 첫머리의 `` !`npx shadcn@latest info --json` `` 구문은 Claude Code가 스킬을 읽을 때 즉시 명령을 실행해 반환된 JSON을 그 자리에 치환합니다. 덕분에 에이전트는 프레임워크, Tailwind 버전, 경로 별칭, 기설치 컴포넌트, base/radix/aria/ui-sdk 중 현재 `base` 설정, 아이콘 라이브러리를 파악한 상태로 작업을 시작하며 공식 문서는 이를 프로젝트 감지, 맥락 주입, 패턴 강제, 컴포넌트 탐색 4단계로 정의합니다.

본문은 기존 컴포넌트 우선, 조합 중심, 내장 variant 활용, 시맨틱 색상 사용이라는 네 가지 원칙으로 시작해 정오 예시가 담긴 `rules/*.md` 7개, 상황별 컴포넌트 선택 표, CLI 작업 순서로 이어집니다. 핵심 수칙은 컴포넌트를 생성하거나 수정하기 전에 **항상** `npx shadcn@latest docs <component>`로 문서 URL을 받아 읽을 것, 설치 전 `add --dry-run`과 `--diff`로 미리 확인할 것, 레지스트리가 지정되지 않았으면 추측하지 말고 질문할 것, GitHub 원본을 직접 내려받지 말고 반드시 CLI를 거칠 것입니다.

```
| Overlays | `Dialog` (modal), `Sheet` (side panel), `Drawer` (bottom sheet), `AlertDialog` (confirmation) |
```

부속 파일로는 참고 문서 6종인 `cli.md`, `registry.md`, `customization.md`, `mcp.md`, `design-system.md`, `design-system-page.md`와 10개 평가 문항이 든 `evals/evals.json`, Codex용 메타데이터 `agents/openai.yml`이 함께 들어 있습니다. 53줄 분량의 `scripts/showcase-coverage.mjs`는 DESIGN.md 기반 쇼케이스 페이지에서 누락된 설치 컴포넌트를 점검하는 오프라인 스크립트이며 별도 훅이나 바이너리는 없습니다.

### 내장 MCP 서버와의 역할 분담

shadcn CLI에는 `npx shadcn@latest mcp`로 실행하는 MCP 서버도 포함돼 있습니다. 부속 문서 `mcp.md`는 이 서버를 레지스트리 검색과 조회 및 설치 보조 도구로 설명하며 프로젝트 로컬 설정 파악은 MCP에 없으니 CLI `info`를 쓰라고 안내합니다. 직접 stdio로 연결해 노출 도구 목록을 확인했습니다.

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

노출되는 도구는 7개이며 설치 관련 도구도 최종적으로는 CLI 명령 문자열을 반환합니다. 스킬 문서에는 도구 이름이 `shadcn:get_project_registries`처럼 네임스페이스 접두어가 붙은 형태로 적혀 있어 서버에 그대로 요청하면 `Tool shadcn:get_project_registries not found` 오류가 나며 실제 호출 시에는 클라이언트 표시용 접두어를 떼야 합니다. 역할상 스킬이 CLI 절차와 코드 작성 규칙을 맡고 MCP가 레지스트리 카탈로그 조회를 맡는데 스킬과 CLI만으로도 모든 작업이 가능하므로 이번 실험에서는 MCP를 제외했습니다.

### migrate-radix-to-base의 원본 대조 및 3-way 병합 절차

마이그레이션 스킬은 단계별 제약이 엄격합니다. 시작 전 `shadcn info --json` 조회, 패키지 매니저 확인, 깨끗한 git 워킹 트리와 전용 브랜치 생성, 변경 전 빌드 통과 확인을 필수로 요구합니다. 핵심 방식은 변환 스크립트 대신 골든 페어 비교를 우선하는 전략입니다. 현재 프로젝트의 컴포넌트 파일을 레지스트리의 Radix 원본인 `https://ui.shadcn.com/r/styles/radix-<style>/<component>.json`과 대조해 팀이 자체 수정한 부분만 발라낸 뒤 Base UI 원본인 `base-<style>` 위에 이식하며, 커스텀 수정이 있는 파일은 `git merge-file user.tsx radix-golden.tsx base-golden.tsx`로 3-way 병합하도록 명시돼 있습니다.

기본 진행 방식은 점진 전환입니다. `<component>-base.tsx` 파일을 나란히 만들어 사용처를 하나씩 옮긴 뒤 기존 파일을 지우고 파일명을 복원하며, `components.json`을 `base-<style>`로 바꾸고 Radix 패키지를 제거하는 작업은 마지막 Radix 래퍼가 모두 전환된 시점에만 수행합니다. 전환 대상이 아직 Radix인 다른 래퍼를 참조하면 즉시 멈춰 선행 전환을 제안하고, cmdk나 vaul 및 sonner 같은 비 Radix 패키지는 건드리지 않으며, 타입 오류는 없지만 런타임 동작이 달라지는 지점은 임의로 고치지 않고 표시만 남깁니다. 각 컴포넌트 전환 후에는 `.migration/<component>.md` 파일에 Changed, Left alone, Behavior changes, Verify by hand 네 절을 작성하며 별도 상태 파일 없이 파일 트리를 읽어 진행도를 파악합니다. 부속 파일 9개는 오버레이, 메뉴, 폼 컨트롤 등 컴포넌트 군별 props 대응표입니다.

### skills CLI로 일원화된 스킬 설치 경로

공식 문서가 안내하는 스킬 설치 명령은 `npx skills add shadcn/ui` 하나뿐입니다. 자체 CLI에 내장 설치 기능이 있는지 확인하기 위해 `packages/shadcn/src`와 `packages/registry/src` 전체를 검색했으나 스킬 복사 로직이나 `.claude/` 경로 참조는 없었습니다. `.mcp.json`을 직접 생성하는 `shadcn mcp init`과 달리 스킬 배포는 전적으로 Vercel의 skills CLI에 위임하고 있으며 별도 `.claude-plugin` 매니페스트도 없습니다.

## 신규 적용 및 Base UI 전환 실험 결과

실험 환경은 Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3, npm 10.9.9이며 모든 작업물은 `work/shadcn-skills` 내부에 두었습니다. 대상 앱은 React 19.3.1과 Vite 8.3.8로 작성된 공통 예제 `order-admin`으로 Tailwind가 설치돼 있지 않으며 공통 컴포넌트 `Button`과 `Input`, 주문 10건, 고객명 검색, 즉시 취소 버튼으로 구성됩니다. 초기 빌드 크기는 CSS 1.23 kB, JS 222.06 kB입니다.

이번 에이전트 검증 역시 실제 Claude Code 런타임 대신 동일한 Claude Opus 5.5 하위 세션을 이용한 재현 실험입니다. 공통 제약으로 폴더 외부 접근 금지, 패키지 설치는 `npm install --ignore-scripts` 사용, 검증은 `npx vite build`까지만 수행, dev 서버와 브라우저 및 git 명령 금지를 부여했습니다. 스킬 적용 세션에는 스킬 이름과 설명을 먼저 제시하고 해당 스킬이 있으면 SKILL.md를 읽고 따르며 본문 내 `` !`명령` `` 구문은 문서를 읽은 직후 1회 실행해 치환된 것으로 간주하도록 안내했습니다. shadcn CLI가 내부에서 호출하는 `npm install`에서도 설치 스크립트가 돌지 않도록 두 프로젝트 모두 `ignore-scripts=true`를 적은 `.npmrc`를 배치하고 조건당 1회씩 실행했습니다.

### 예제 복사본 로컬 스킬 설치

가짜 HOME과 텔레메트리 비활성화 환경변수를 적용한 skills CLI로 예제 복사본 내부에만 공식 안내 명령인 `shadcn/ui`를 지정해 설치했습니다.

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

3.4초 만에 `.claude/skills/` 아래 파일 32개, 420KB 규모의 두 스킬이 모두 복사됐고 커밋 해시를 담은 `skills-lock.json`이 생성됐습니다. `--skill` 필터를 생략하면 두 스킬이 함께 설치되며 저장소 경로가 `shadcn-ui/ui`로 리다이렉트된다는 안내가 뜨지만 기존 명령 그대로 정상 동작합니다. 출력 요약란에 `./.agents/skills/`가 표시되면서 실제로는 `.claude/skills/`만 생성되는 skills CLI 1.9.1 특유의 표시 차이도 동일하게 나타났습니다.

### Tailwind 미설치 프로젝트의 init 사전 조건

스킬 로드 시 주입되는 JSON 내용을 확인하기 위해 원본 복사본에서 `info --json`을 먼저 실행하자 `config`가 `null`이고 `tailwindVersion`과 `importAlias`도 비어 있었습니다. 이 상태에서 바로 `init`을 실행하면 Tailwind와 경로 별칭 미설치 오류로 중단되며, 둘을 준비한 뒤에도 `-y` 옵션만으로는 베이스 라이브러리와 프리셋 선택 프롬프트가 남아 비대화형 실행에는 `-b base -p nova`를 명시해야 했습니다.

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

따라서 순수 CSS 기반 예제 앱을 shadcn/ui로 전환하려면 Tailwind v4 설치와 Vite 플러그인 및 경로 별칭 설정이 선행돼야 하는데 스킬 부속 문서 `cli.md`에는 이 초기 설정 안내가 없어 스킬 유무와 무관하게 모델 자체 지식에 의존해야 합니다.

### 스킬 적용 세션과 미적용 세션의 구현 과정 비교

두 세션에 전달한 지시문 후반부는 공통 모달 과제인 `task2` 문장을 그대로 사용해 네이티브 `<dialog>`로 구현한 기존 공통 기준선과도 직접 비교할 수 있게 맞췄습니다.

```
주문 조회 화면을 shadcn/ui로 옮겨 보려고 해요. 주문 목록 표를 shadcn/ui 컴포넌트로 바꿔 주세요. 그리고 지금은 '취소' 버튼을 누르면 바로 취소돼서 실수로 취소하는 일이 생기니, 취소하기 전에 shadcn/ui로 확인 모달을 띄워 주세요. 모달에는 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 취소되고 '닫기'를 누르면 그대로 두면 돼요.
```

**스킬 적용 세션**은 첫 도구 호출로 `shadcn` SKILL.md를 읽고 즉시 `info --json`을 실행한 뒤 `cli.md`, `rules/composition.md`, `rules/base-vs-radix.md`, `rules/styling.md`까지 총 56,837바이트의 문서를 열람했습니다. 이어서 Tailwind v4와 `@tailwindcss/vite`를 설치하고 `vite.config.js`와 `jsconfig.json`에 `@/` 별칭을 등록한 뒤 첫 `init`을 실행했으나 실패했습니다.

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

SKILL.md 빠른 참조 절에 적힌 `npx shadcn@latest init --preset base-nova` 예시에서 `--preset base-nova`를 그대로 사용했으나 CLI 4.24.0이 기존 프로젝트 초기화에서는 해당 프리셋 이름을 거부했기 때문입니다. 수동 재현에서도 동일한 오류가 났으며 정작 `init --help`에는 `--defaults` 설명이 여전히 `--preset=base-nova`로 적혀 있었습니다. 세션은 도움말 출력에서 분리 플래그를 확인해 곧바로 `--base base --preset nova`로 수정해 통과했습니다.

이후 과정은 스킬 지침 순서를 정확히 따랐습니다. `docs table alert-dialog button`으로 공식 문서 URL을 조회해 `curl`로 본문을 읽고 `add --dry-run`으로 생성 파일을 확인한 뒤에야 실제 `add`를 실행했습니다.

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

확인 모달은 컴포넌트 선택 표에 따라 `AlertDialog`를 채택했습니다. 내려받은 공식 문서에서 Base UI 기반 `AlertDialogAction`이 클릭 시 모달을 자동 종료하지 않는다는 점을 확인해 제어 상태로 닫힘을 구현했고, 주문 취소 후 행 버튼이 사라지며 포커스가 유실되는 문제를 막기 위해 `node_modules/@base-ui/react` 내부 코드를 확인한 뒤 `finalFocus`로 해당 행에 포커스를 복귀시켰습니다. `init`이 자동 추가한 Geist 글꼴에 한글이 없는 점을 보고 패키지를 제거한 뒤 기존 Pretendard를 테마 글꼴로 연결했고, 생소한 `cn` 패키지는 `npm view`로 배포자와 저장소를 검증한 뒤 유지했으며 vitest와 jsdom을 임시 설치해 시나리오 7개를 검증한 뒤 정리했습니다.

이 세션은 shadcn CLI 9회와 `curl` 5회를 포함해 488.6초 동안 도구 호출 47회를 수행했습니다. 마지막에 검색 영역 추가 전환 여부와 테스트 코드 영구 반영 여부를 물어 둘 다 생략하라고 답하자 추가 도구 실행 없이 응답을 마쳤습니다.

**스킬 미적용 세션**은 shadcn CLI를 한 번도 실행하지 않았으며 최종 응답에 그 이유를 명시했습니다.

*실행 결과*

```
패키지는 정해진 `npm install` 명령으로만 넣어야 해서 shadcn CLI는 돌리지 않았고, shadcn new-york 스타일 원본을 JS로 옮겨 적었습니다.
```

패키지 설치를 `npm install --ignore-scripts`로 한정한 공통 제약을 외부 CLI 실행 금지로 해석했기 때문입니다. 동일 제약을 받은 스킬 세션은 스킬의 CLI 강제 지침과 `allowed-tools` 허용을 근거로 CLI를 호출했으므로 두 세션의 차이 일부는 제약 문구 해석에서 비롯됐습니다. 무스킬 세션은 `@radix-ui/react-alert-dialog`, `@radix-ui/react-slot`, `clsx`, `tailwind-merge`를 고정 버전으로 설치하고 학습 기억을 바탕으로 `button`, `table`, `alert-dialog` 소스와 `"style": "new-york"` 설정의 `components.json`을 직접 작성했습니다. 실제 레지스트리에서도 Tailwind v3 시절 이름인 `new-york`은 개별 `@radix-ui/react-alert-dialog`를 쓰는 반면 현재 `new-york-v4`와 `base-nova`는 통합 `radix-ui` 또는 Base UI와 `cn` 패키지를 씁니다. 이 세션 역시 임시 jsdom 테스트 18개 확인 후 정리했고 금지된 `git status` 1회 호출을 자진 보고했으며 387.4초, 도구 호출 23회로 끝났습니다.

|  | shadcn 스킬 적용 | 스킬 없음 | task2 무스킬 공통 기준선 |
| --- | --- | --- | --- |
| 요청 | shadcn/ui 표 전환 및 취소 확인 모달 | | task1 날짜 필터 위에 취소 확인 모달 추가 |
| shadcn CLI 호출 | info, init, docs, add --dry-run, add 총 9회 | 0번 | - |
| 기반 프리미티브 / 스타일 | Base UI (`@base-ui/react` ^1.9.0) / `base-nova` | Radix (`@radix-ui/react-alert-dialog` 1.2.1) / `new-york` | 네이티브 `<dialog>` |
| 새 의존성 | `shadcn`, `lucide-react`, `cn` 포함 8개 | 8개 | 0개 |
| lock 제외 변경 및 신규 파일 | 10 | 10 | 2 |
| 전체 추가 및 삭제 줄 수와 순수 코드 줄 수 | +660 / −27 (613) | +543 / −25 (500) | +48 / −2 |
| 빌드된 CSS / JS | 53.05 kB / 313.78 kB (gzip 101.99) | 23.59 kB / 299.14 kB (gzip 94.14) | 1.67 kB / 223.27 kB |
| `node_modules` | 195MB, 패키지 197개 | 57MB, 패키지 45개 | 원본 그대로 39MB, 패키지 22개 |
| 세션 시간 / 도구 호출 | 488.6초 / 47회 | 387.4초 / 23회 | 누적 기준 추정 109.7초 / 8회 |
| 하위 세션 보고 토큰 | 150,267 | 95,526 | 세션 누적 56,550 |

두 shadcn 구현의 코드 줄 수와 파일 수는 비슷했으나 채택된 컴포넌트 세대가 완전히 달랐습니다. 스킬 세션의 `node_modules`가 세 배 이상 불어난 원인을 추적해 보니 `shadcn init`이 `@import "shadcn/tailwind.css"` 참조를 위해 CLI 본체인 `shadcn` 패키지를 런타임 의존성에 추가하기 때문이었으며, 사본에서 이를 제거하자 126MB, 패키지 51개로 줄었습니다. 남은 용량의 상당 부분은 실제 화면에서 쓰지 않는 49MB 규모의 `lucide-react`와 21MB 규모의 `@base-ui`였습니다.

### headless 브라우저 기반 모달 접근성 및 포커스 검증

세 결과물을 포트 5262, 5264, 5265에 `vite preview`로 띄워 동일한 Playwright 스크립트로 대조했습니다. 기존 공통 스크립트 `behave.py`는 날짜 필터 선행 조건과 `table.orders` 클래스명에 의존해 shadcn `Table` 마크업과 맞지 않으므로 ARIA 역할 선택자로 모달 시나리오만 분리한 `scripts/modal_check.py`를 사용했습니다.

*[그림] 1100px 폭 headless Chromium에서 촬영한 세 결과물 비교입니다. 오른쪽 스킬 적용 화면에는 배경 흐림, 하단 회색 푸터 영역, 옅은 붉은색 파괴적 동작 버튼 등 base-nova 프리셋 기본 스타일이 그대로 나타납니다.*

| 확인 항목 | 기준선 `<dialog>` | 스킬 미적용 Radix | 스킬 적용 Base UI |
| --- | --- | --- | --- |
| 역할 | `dialog` | `alertdialog` 역할 및 설명 연결 | `alertdialog` 역할 및 설명 연결 |
| 오픈 직후 초기 포커스 | 닫기 | 닫기 | 닫기 |
| 150ms 대기 기준 Tab 순환 | 브라우저 UI로 1회 이탈 | 모달 내부 트랩 유지 | 모달 내부 트랩 유지 |
| 배경의 다른 취소 버튼 클릭 | 막힘 | 막힘 | 막힘 |
| Esc 및 닫기 버튼 | 모달 닫힘, 주문 상태 유지 | 모달 닫힘, 주문 상태 유지 | 모달 닫힘, 주문 상태 유지 |
| 취소 없이 닫은 뒤 포커스 | 클릭했던 취소 버튼 | 클릭했던 취소 버튼 | 클릭했던 취소 버튼 |
| 주문 취소 확정 직후 | 취소 완료, 포커스 body 이동 | 취소 완료, 포커스 body 이동 | 취소 완료, 해당 주문 행으로 포커스 이동 |
| 바깥 클릭 | 안 닫힘 | 안 닫힘 | 안 닫힘 |
| 390px 가로 넘침 / 콘솔 오류 | 없음 / 없음 | 없음, 표 내부만 스크롤 / 없음 | 없음, 표 내부만 스크롤 / 없음 |

핵심 요구 동작은 세 결과물 모두 통과했으며 세부 마감에서는 스킬 세션만 주문 취소 후 해당 행으로 포커스를 되돌리고 마지막 열 머리글에 스크린리더용 작업 텍스트를 넣었습니다. 자동화 테스트 작성 시 유의할 차이도 확인됐는데, Tab 입력 직후 즉시 포커스 요소를 조회하면 Base UI에서는 모달 앞뒤 포커스 가드용 `span` 요소로 인해 `SPAN`이나 `body`가 먼저 잡혔다가 비동기로 내부 버튼으로 이동하므로 150ms 대기 후 측정해야 정확한 트랩 동작이 확인됩니다.

### 스킬 마크다운 스캔으로 인한 앱 CSS 용량 증가

산출물 비교 중 스킬 적용 앱의 CSS가 53.05 kB로 무스킬 앱 23.59 kB의 두 배를 넘어 원인을 확인하기 위해 `.claude` 폴더를 잠시 외부로 옮기고 재빌드했습니다.

*실행 결과*

```
with .claude/skills in project (as delivered):     dist/assets/index-BQqXcZW5.css   53.05 kB │ gzip:   9.93 kB
.claude moved out of project temporarily:           dist/assets/index-Bp0v5Z7n.css   32.11 kB │ gzip:   6.51 kB
with `@source not "../.claude";` added to styles.css: dist/assets/index-Bp0v5Z7n.css   32.11 kB │ gzip:   6.51 kB
# classes present in the 53.05 kB CSS that only appear in the skill's rule examples (grep -o count):
bg-blue-500 1 / space-y-4 1 / text-emerald-600 1 / w-10 1
```

Tailwind v4는 `.gitignore`에 없는 프로젝트 내 모든 텍스트 파일을 스캔해 유틸리티 클래스를 생성하므로 `.claude/skills/` 마크다운 속 잘못된 예시로 적힌 `bg-blue-500`, `space-y-4`, `text-emerald-600`까지 모두 실제 CSS로 컴파일됐습니다. 전체 CSS 중 65%에 해당하는 20.94 kB가 스킬 문서에서 유입된 분량이었으며 `styles.css`에 `@source not "../.claude";` 한 줄을 추가하자 32.11 kB로 줄었습니다. 마이그레이션 예제 앱에서도 동일하게 53.65 kB에서 32.78 kB로 감소해 Tailwind v4와 프로젝트 범위 스킬을 함께 쓸 때 공통으로 챙겨야 할 설정임을 확인했습니다.

### migrate-radix-to-base를 이용한 커스텀 모달 전환 실험

마이그레이션 검증을 위해 `shadcn init --name radix-app --template vite --base radix --preset nova` 명령으로 26.4초 만에 Radix 기반 Vite 및 TypeScript 프로젝트를 구성했습니다. 여기에 `alert-dialog`와 `table`을 추가하고 `<AlertDialogTrigger asChild>`로 동일 주문 모달을 구현한 뒤 팀 커스텀 수정을 재현하기 위해 `alert-dialog.tsx`의 기본 폭을 `sm:max-w-sm`에서 `sm:max-w-md`로 바꾸고 주석과 함께 커밋했습니다. 전용 브랜치와 컴포넌트별 커밋을 요구하는 스킬 규칙에 맞춰 이 세션에만 로컬 git 명령을 허용하고 changelog 예시처럼 짧은 전환 요청을 전달했습니다.

```
주문 목록의 취소 확인 모달에 쓰는 alert-dialog를 Base UI로 옮겨 주세요.
```

세션은 SKILL.md와 매핑 표 5개 등 총 67,343바이트를 읽은 뒤 `npx --no-install shadcn info --json`, 초기 빌드 점검, 레지스트리의 `radix-nova` 및 `base-nova` 원본 JSON 수집, 로컬 파일 대조까지만 마치고 파일을 하나도 고치지 않은 채 100.4초, 도구 호출 14회 시점에 멈춰 질문했습니다.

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

참조 대상인 다른 래퍼가 아직 Radix면 멈추고 선행 전환을 제안하라는 SKILL.md 지침을 그대로 지킨 것이며 팀이 수정한 모달 폭 변경도 원본 비교로 정확히 짚어 냈습니다. button부터 순서대로 전환하고 주문 취소 시 기존처럼 모달이 닫히게 유지하라고 답하자 267.6초 동안 도구 호출 37회를 수행해 작업을 마쳤습니다.

- `migrate/base-ui` 브랜치를 생성하고 `@base-ui/react` 패키지를 설치했습니다.
- `button`은 레지스트리 원본과 완전히 일치함을 확인한 뒤 `base-nova` 원본을 `button-base.tsx`로 내려받아 참조처인 `alert-dialog.tsx`를 연결하고 원래 파일명으로 교체해 첫 커밋을 남겼습니다.
- `alert-dialog`는 `git merge-file`로 3-way 병합을 수행하고 주석 인접 줄에서 `Content`가 `Popup`으로 바뀐 충돌 1건을 수동 해결했습니다. `Action`은 요청대로 `AlertDialogPrimitive.Close` 위에 `Button`을 렌더링하도록 구성하고 `우리 팀 수정:` 주석을 보존했으며, `App.tsx`에서는 트리거의 `asChild`만 `render={<Button … />}`로 교체했습니다.
- 마지막 Radix 래퍼 전환이 끝나자 `components.json`을 `base-nova`로 변경하고 `radix-ui` 의존성을 삭제한 뒤 `grep` 잔여 참조 점검과 `npm run build` 및 `eslint` 검사를 통과시켰으며 임시 jsdom 검증 파일을 지운 뒤 두 번째 커밋을 완료했습니다.

최종 결과로 커밋 두 개와 규정된 4개 절 형식을 갖춘 `.migration/button.md`, `.migration/alert-dialog.md` 보고서가 생성됐습니다.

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

전환 전후 화면을 동일 스크립트로 측정한 결과 모달 폭은 양쪽 모두 `max-w-md` 기준 448px로 유지됐고 초기 닫기 버튼 포커스, Tab 순환, Esc 닫기, 취소 확정, 배경 클릭 무시, 콘솔 무오류까지 모든 동작이 일치했습니다. 보고서를 포함한 전체 diff는 +98/−49줄이었고 빌드 JS는 298.27 kB에서 318.47 kB(gzip 기준 96.16에서 103.11 kB)로 소폭 늘었습니다. 공식 changelog는 Radix 컴포넌트 36개 이전에 약 25분과 컴포넌트당 약 1만 토큰이 들었다고 소개하는데, 이번 두 컴포넌트 전환에는 약 6분이 걸렸고 세션 전체 누적 토큰은 138,383개였습니다.

### 외부 네트워크 연결과 텔레메트리 점검

`packages/shadcn`과 `packages/registry` 소스 전체에서 `telemetry`, `posthog`, `analytics` 키워드를 검색한 결과 별도 수집 코드는 없었습니다. 기본 레지스트리 요청은 `https://ui.shadcn.com/r`로 향하며 환경변수 `REGISTRY_URL`로 변경할 수 있고 `User-Agent: shadcn` 헤더와 검색 쿼리 파라미터가 전송됩니다. 단, `owner/repo` 형태의 GitHub 레지스트리를 사용할 때는 `GH_TOKEN`, `GITHUB_TOKEN` 또는 로컬 `gh` CLI에 저장된 github.com 인증 정보를 읽어 사용합니다. 실제 연결 도메인을 확인하기 위해 5261 포트에 CONNECT 기록 프록시를 띄워 확인했습니다.

*실행 결과*

```
info --json (기존 앱)                        registry.npmjs.org ×15 (npx가 shadcn 받기)
init -y -b base -p nova (Tailwind 없는 앱)   registry.npmjs.org ×1, ui.shadcn.com ×2
init --template vite -b radix (새 프로젝트)  github.com ×3, ui.shadcn.com ×4, registry.npmjs.org ×31
add alert-dialog table                       registry.npmjs.org ×1, ui.shadcn.com ×1
```

`info` 명령은 로컬 파일만 읽고 외부 서버에 접속하지 않았으며 템플릿 기반 `init`은 GitHub에서 템플릿을 내려받았습니다. 스킬 설치에 쓴 skills CLI 1.9.1의 기본 텔레메트리는 `DISABLE_TELEMETRY=1 DO_NOT_TRACK=1`로 차단했고 세 결과 앱의 의존성 트리를 `npm query`로 전수 확인한 결과 설치 스크립트를 포함한 패키지는 없었습니다.

## 기존 디자인 스킬 및 아티팩트 스킬과의 차이

위키에 정리된 [Impeccable](2026-12-01-impeccable.html), Anthropic `frontend-design`, Hallmark가 시각적 완성도와 레이아웃 규칙을 다룬다면 shadcn 스킬은 특정 컴포넌트 라이브러리의 정확한 API와 CLI 사용 절차를 다룹니다. 제작사가 직접 배포하는 사용 지침이라는 점에서는 [modern-web-guidance](2026-12-01-modern-web-guidance-src.html)와 가까우나, 정적 문서에 머물지 않고 `` !`…` `` 동적 실행과 CLI 호출로 현재 프로젝트 설정과 최신 레지스트리를 실시간 조회하게 만든 점이 차별점입니다.

[Anthropic 예제 스킬](2026-12-04-anthropic-skills.html)에 포함된 `web-artifacts-builder` 역시 내부적으로 shadcn을 쓰지만 Tailwind 3.4.1과 Radix 기반 컴포넌트 43개를 고정 tarball로 묶어 푸는 방식이라 레지스트리 변화와 분리돼 있습니다. 반면 공식 shadcn 스킬은 최신 기본값인 Base UI를 내려받으므로 두 스킬을 한 프로젝트에 함께 두면 서로 다른 세대의 shadcn 문법이 충돌할 수 있습니다.

## 장단점 정리

### 장점

- 모델의 구버전 기억을 현재 레지스트리 규격으로 정확히 교정해 무스킬 세션이 수동 작성한 `new-york`, Radix, `clsx` 대신 최신 `base-nova`, Base UI, `cn` 구성을 적용했습니다.
- 공식 문서 선행 열람 규칙이 실질적인 런타임 버그를 예방했습니다. Base UI `AlertDialogAction`의 자동 닫힘 미지원 차이를 구현 세션은 문서에서 미리 확인해 처리했고 마이그레이션 세션은 동작 변경 사항으로 분류해 먼저 사용자에게 물었습니다.
- 마이그레이션 스킬의 선행 의존성 확인 정지와 원본 대조 병합 절차가 정확히 작동해 팀 커스텀 폭 448px을 보존했고 컴포넌트별 커밋과 보고서로 변경 추적이 쉬웠습니다.
- shadcn CLI 본체에 별도 텔레메트리가 없으며 `info` 명령은 완전 오프라인으로 동작합니다.

### 한계와 주의점

- 실행 비용과 설치 용량이 증가합니다. 무스킬 세션 대비 시간 1.26배, 도구 호출 2배, 보고 토큰 1.57배가 들었고 네이티브 `<dialog>` 기준선과 비교하면 신규 의존성 8개와 CSS 23~53 kB, `node_modules` 195MB가 추가되어 단순 모달 하나가 목적일 때는 과합니다.
- SKILL.md 빠른 참조에 적힌 `init --preset base-nova` 예시가 기존 프로젝트의 CLI 4.24.0에서 거부되어 도움말 재확인 후 우회하는 추가 턴이 발생했습니다.
- Tailwind 미설치 프로젝트에 초기 환경을 구성하는 안내는 스킬 문서에 포함되어 있지 않습니다.
- 프로젝트 로컬에 설치된 스킬 마크다운이 Tailwind v4 스캔 대상에 걸려 CSS 번들이 65% 커지므로 별도 제외 선언이 필요합니다.
- 스킬 세션이 `curl`로 공식 문서를 내려받아 읽는 과정에서 작업 폴더 외부 임시 경로에 문서 사본과 `styles.css`, `package.json` 백업 등 파일 8개를 생성해 종료 후 작업 폴더 내부로 이동시켰습니다.

> **주의: 버전 미고정 `@latest` 자동 실행 허용 및 내부 설치 스크립트 주의**
>
> `shadcn` 스킬의 `allowed-tools`는 `npx shadcn@latest *` 실행을 확인 없이 허용하며 본문 첫머리의 `` !`npx shadcn@latest info --json` `` 역시 스킬 로드 시마다 고정 버전 없이 최신 패키지를 에이전트 권한으로 실행합니다. CLI 내부에서 호출하는 `npm install`은 라이프사이클 스크립트를 막지 않으므로 프로젝트 `.npmrc`에 `ignore-scripts=true`를 두거나 조직 표준 버전으로 고정해 쓰는 편이 안전합니다. `owner/repo` 형식 GitHub 레지스트리 사용 시 로컬 `gh` 인증 토큰을 참조한다는 점도 유의해야 합니다.

## 활용 시나리오

### 현대화 to-be 화면의 최신 shadcn 전환: 직접 확인

레거시 화면을 React로 이관하며 표, 모달, 폼을 최신 shadcn으로 맞출 때 스킬을 설치해 두면 구버전 API 혼입을 막을 수 있습니다. Tailwind v4와 경로 별칭 설정은 사전에 완료해 두어야 초기 `init` 시행착오가 줄어듭니다.

### Radix 기반 기존 컴포넌트의 단계별 Base UI 이전: 일부 확인

기존 shadcn 및 Radix 프로젝트에서 `migrate-radix-to-base`로 컴포넌트를 하나씩 이전하고 커밋 및 `.migration/` 보고서 단위로 코드 리뷰를 진행할 수 있습니다. 두 컴포넌트 예제에서 커스텀 스타일 보존과 동작 차이 사전 고지를 확인했으나 수십 개 컴포넌트 규모의 소요 비용은 추가 확인이 필요합니다.

### Tailwind v4 프로젝트의 스킬 폴더 스캔 차단: 직접 확인

어떤 에이전트 스킬이든 프로젝트 내부 `.claude/skills/`에 두고 Tailwind v4를 함께 쓴다면 CSS 진입 파일에 `@source not "../.claude";`를 선언해 이번 예제 기준 20.94 kB에 달하는 불필요 유틸리티 생성을 막아야 합니다.

### 사내 전용 디자인 시스템 레지스트리와 스킬 결합 배포: 아이디어

사내 디자인 시스템을 `registry.json`과 `components.json`의 `registries` 규격으로 배포할 때 레지스트리 임의 추측 금지와 `--dry-run` 선행 규칙을 결합하면 공개 레지스트리 컴포넌트가 무분별하게 섞이는 문제를 줄일 수 있으며 내장 `evals/evals.json` 구조도 사내 스킬 검증 틀로 참고할 만합니다.

## 결론

shadcn 공식 스킬은 모델의 과거 학습 기억과 현재 레지스트리 기본값을 CLI 실행으로 일치시켜 주는 장치입니다. 무스킬 세션도 정상 동작하는 모달을 구현했지만 수동으로 구버전 Radix 코드를 작성한 반면, 스킬 세션은 현재 기본값인 Base UI를 내려받고 공식 문서를 읽어 동작 차이까지 반영했습니다. 대신 실행 시간과 의존성 용량이 늘고 Tailwind 스캔 범위를 닫아 주어야 합니다. 특히 마이그레이션 스킬은 선행 조건에서 멈춰 묻고 커스텀 변경을 보존하는 절차가 안정적이므로, shadcn을 쓰거나 Base UI 전환을 검토 중인 팀이라면 복사본 프로젝트에서 먼저 시험해 보기를 권합니다.

```
npx skills add shadcn/ui        # 프로젝트 안에서, 두 스킬이 .claude/skills/로 들어가요
# Tailwind v4를 쓴다면 CSS 진입 파일에
@source not "../.claude";
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, uv 0.11.32, Playwright 1.63.0 (headless Chromium) |
| 버전 | 2026-12-03 기준 shadcn-ui/ui 커밋 4057453, shadcn CLI 4.24.0, skills CLI 1.9.1, `@base-ui/react` 1.9.0 |
| 설치 및 초기 실행 시간 | 스킬 설치 3.4초, 마이그레이션 실험용 템플릿 `init` 26.4초 |
| 하위 세션 | 전사 타임스탬프 기준 동일 모델 Claude Opus 5.5 하위 세션 3개: 스킬 적용 488.6초 및 47회(후속 답변 5.7초 및 0회 별도), 스킬 미적용 387.4초 및 23회, 마이그레이션 1차 100.4초 및 14회와 2차 267.6초 및 37회 |
| 라이선스 및 스타 | MIT, 2026-12-04 기준 스타 129,909개 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/shadcn-skills` (sparse, 12MB) |
| 포트 | 연결 기록 프록시 5261 포트와 `vite preview` 5262~5266 포트 사용 후 전체 종료 확인 |
| 작업 폴더 외부 잔류 파일 | 없음, 스킬 세션이 임시 경로에 기록한 파일 8개 약 276KB는 `work/shadcn-skills/logs/subsession-scratch/`로 이동 완료했으며 `~/.npm` 캐시와 가짜 HOME `work/shadcn-skills/home`만 사용 |

재현 환경 한계: 개발자 후속 답변 전달 시 하위 세션 전사에 타 세션 메시지로 표시됐으나 지시는 정상 반영됐으며, 무스킬 세션의 CLI 미사용에는 패키지 설치 제약 문구 해석이 함께 작용했고 각 조건은 1회씩 실행했습니다.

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
