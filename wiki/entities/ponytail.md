---
name: ponytail
description: 코딩 에이전트가 새 코드를 쓰기 전에 기존 컴포넌트·표준 라이브러리·브라우저 기본 기능부터 쓰게 하는 규칙 한 장(SKILL.md)과 `/ponytail-review`·`/ponytail-audit` 등 명령 6개를 20여 개 에이전트에 붙이는 스킬. 에이전트 코드의 군더더기·의존성을 줄이거나, 같은 기준으로 FE 변경을 리뷰할 때 읽는다.
aliases: ["Ponytail", "포니테일", "DietrichGebert/ponytail", "@dietrichgebert/ponytail", "ponytail.dev", "/ponytail", "/ponytail-review", "/ponytail-audit", "/ponytail-debt", "/ponytail-gain", "/ponytail-help", "ponytail-review", "ponytail-audit", "lazy senior dev mode", "게으른 시니어 개발자", "YAGNI 스킬", "ponytail-map.js", "ponytail-activate.js"]
metadata:
  type: agent-skill
  repo: DietrichGebert/ponytail
  homepage: https://ponytail.dev
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 코드 리뷰]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-01-ponytail, 2026-12-01-agency-agents, 2026-12-04-karpathy-skills, 2026-12-04-addyosmani-agent-skills, 2026-12-04-gstack, 2026-12-04-caveman, 2026-12-04-i-have-adhd, 2026-12-04-skills-cli]
  goals: [dev-workflow, code-review]
  use_when: "사내 컴포넌트가 있는 FE 레포에서 에이전트가 기존 컴포넌트·브라우저 기능부터 쓰고 코드를 덜 쓰게 하고 싶을 때(과제 1+2 추가 줄 33 대 기준선 63, 선택은 같음). PR 전에 군더더기·의존성 기준의 싼 리뷰가 필요할 때(headless 확인과 함께)."
  avoid_when: "구현 전 질문·테스트를 강제하거나(테스트 도구가 없다며 건너뜀, superpowers 쪽) 빠진 접근성 처리를 채우고 싶을 때(addyosmani-agent-skills 쪽). 리뷰의 Ship 판정만 믿을 때(같은 포커스 문제를 한쪽에서만 잡음)."
  install_risk: medium
  cost: "skills CLI 설치 2.3초(SKILL.md 6개, 32KB), 과제 1+2 추가 줄 33(기준선 63), 세션 21.2초/87.4초 대 28.6초/109.7초(1회, 누적값 여부 CONFLICT), /ponytail-review 118~160초"
  evidence: one-run
---

## Current picture

- Ponytail은 "필요한 만큼만 짜라"는 규칙 한 장(`skills/ponytail/SKILL.md`, 3,496바이트)과 명령 6개(`/ponytail`, `/ponytail-review`, `/ponytail-audit`, `/ponytail-debt`, `/ponytail-gain`, `/ponytail-help`)를 20여 개 에이전트에 붙이는 스킬이다. v5.3.3, 커밋 ebd8654, MIT, 별 202,527개(2026-12-01). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 규칙의 핵심은 6칸 사다리다: 필요한가 → 코드베이스에 있나 → 표준 라이브러리·플랫폼 기능(사내 컴포넌트가 네이티브 위젯보다 먼저) → 설치된 의존성 → 한 줄 → 최소 코드. 검증·데이터 손실 방지·보안·접근성·요청받은 것은 줄이지 않는다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- Claude Code 플러그인의 SessionStart 훅은 규칙 본문, `git ls-files`로 뽑은 폴더별 export 목록("Codebase map"), 상태줄 설정 안내를 컨텍스트로 넣는다. 예제에서는 3,477바이트였고 지도는 `src/components/: Button, Input`을 포함했다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 작은 React 주문 화면에서 날짜 선택기와 취소 확인 모달을 같은 모델(Claude Opus 5.5)의 새 하위 세션 두 개에 같은 문장으로 시켰다(plain / ponytail 훅 출력 첨부). 두 역할 모두 글쓴이(Claude)가 맡았고 과제당 1회다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 두 쪽 모두 사내 `Input`의 `type="date"`와 네이티브 `<dialog>`(`showModal()`)를 골랐고 새 의존성은 0개, headless 동작 확인 21줄이 같았다. 차이는 추가한 줄 63 대 33(코드 줄 57 대 31)이었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- README의 날짜 선택기 예(스킬 없이 335줄 → 10줄)는 이번 조건에서 재현되지 않았다. plain도 처음부터 11줄로 짰다. 원문 실측과 README 주장의 차이이고(README 벤치마크는 5회, 이번은 1회), 원문끼리의 CONFLICT는 아니다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- `/ponytail-review`(SKILL.md 절차를 새 하위 세션이 따름)는 plain 쪽에서 "'주문 취소' 뒤 포커스가 `<body>`로 떨어진다"는 Should fix 1건을 줄 번호와 함께 찾았고 headless 측정과 맞았다. 같은 문제가 있는 ponytail 쪽 리뷰는 "Looks good. Ship."이었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 주의(medium): 플러그인 훅은 `~/.claude/.ponytail-active`, `~/.claude/ponytail-modes/<sha256>`, `~/.claude/.ponytail-statusline-nudged`, `~/.claude/ponytail-statusline.sh`를 쓰고, 첫 세션에 `settings.json` 상태줄 설정을 "Proactively offer"하라고 에이전트에게 지시한다. 제거 전 `node scripts/uninstall.js`가 필요하다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 같은 비교 방법(같은 모델 새 세션 두 개 + 한쪽만 규칙 파일)을 [[agency-agents]] Frontend Developer 페르소나에 쓰자 이번에는 페르소나 쪽 코드가 늘었다(추가 줄 150 대 217). 두 비교 모두 핵심 선택은 같았다([[llm-evals]]). [source: 2026-12-01-agency-agents | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, How to run, Session hook and codebase map, Same-task comparison, Review results, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 덜 짜게 하는 규칙 가운데 줄이는 폭이 가장 컸다: 같은 과제 1+2에서 추가 줄 33으로 기준선 63, [[karpathy-skills]] 50보다 적었고, 선택(사내 `Input`의 `type="date"`, 네이티브 `<dialog>`)과 headless 21줄은 기준선과 같았다(1회). README의 335줄 → 10줄은 이 조건에서 재현되지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) 줄이기만 하고 빠진 것을 채우지는 않는다: 주문 취소 뒤 포커스가 `<body>`로 떨어지는 문제는 기준선과 같이 남았고, 반대 방향인 [[addyosmani-agent-skills]](138줄)는 같은 과제에서 포커스를 행으로 옮겼다. 묻기·수정 범위 규칙은 [[karpathy-skills]]에 있고 이쪽에는 없다(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) 규칙은 분기 있는 새 로직에 테스트나 assert를 요구하지만, 세션은 테스트 도구가 없는 프로젝트라며 건너뛰었다(1회). 테스트를 먼저 쓰게 하려면 [[superpowers]]다. [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-superpowers | as-of: 2026-12-04]
- (판정) `/ponytail-review`는 싸지만 한쪽만 잡았다: plain 쪽에서 취소 뒤 포커스 문제를 줄 번호와 함께 찾았고(160초) 같은 문제가 있는 ponytail 쪽에는 Ship을 냈다(118초). [[gstack]] `/review`(12줄 diff 605.1초)보다 훨씬 싸다는 것이 gstack 원문의 판단이고, 결과는 headless 확인으로 보완한다(1회). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-gstack | as-of: 2026-12-04]
- (판정) install_risk medium: Claude Code 플러그인의 SessionStart 훅이 묻지 않고 `~/.claude`에 상태 파일과 `ponytail-statusline.sh`를 쓰고 플러그인을 지워도 남기며, 첫 대화에서 `settings.json` 상태줄 설정을 먼저 제안하라고 에이전트에게 지시한다(설정 변경 자체는 물음, [[cautions-medium]] 52번). SubagentStart 훅은 모든 하위 에이전트에 규칙을 넣고([[cautions-low]] 248번), band `ledger`는 기본으로 작업 이름·비용을 `~/.config/ponytail/`에 쓴다(코드 기준, [[cautions-low]] 264번). 낮추는 법: 규칙만 필요하면 skills CLI 프로젝트 범위 설치(훅 없음, `DISABLE_TELEMETRY=1`로 skills CLI 전송도 끔, [[cautions-medium]] 102번)나 `AGENTS.md` 복사, 제거 전 `node scripts/uninstall.js`. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## What it is

- 레포 `DietrichGebert/ponytail`, npm `@dietrichgebert/ponytail` 5.3.3. 본체는 `skills/ponytail/SKILL.md`이고 나머지 파일은 이 규칙을 에이전트별로 넣는 어댑터다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 규칙 파일만 쓰는 도구(Cursor, Windsurf, Cline, Copilot 등)용 축약판은 `AGENTS.md`(2,721바이트)다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- Claude Code·Codex 플러그인은 Node 훅 세 개(SessionStart, SubagentStart, UserPromptSubmit)를 쓴다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 강도는 lite, full(기본), ultra 세 단계다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 분기·반복·파서·돈·보안이 있는 새 로직에는 작은 테스트나 assert 확인을 남기라고 하고, 답 끝에 건너뛴 것과 확인하지 않은 것을 한두 줄 적게 한다. 한계를 아는 지름길은 `shortcut: <the limit>, <when to upgrade>` 주석으로 남기고 `/ponytail-debt`가 모은다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- `/ponytail-review`(SKILL.md 5,143바이트)는 diff, 바뀐 함수의 호출부, 테스트, README의 사용 규모를 읽고 버그·보안·부하·테스트 누락·속도·줄일 코드 순으로 보며, 항목마다 What this is / Problem / Fix / If we skip it 네 부분을 쉬운 영어로 쓴다. 끝은 `Verdict:`와 `Not checked:`이다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- `/ponytail-audit`는 같은 검사를 레포 전체에 하고 최대 20개, `Lean: -<N> lines, -<M> dependencies possible.`로 요약한다. 이번에는 돌리지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- Claude Code 2.1.290 이상에서는 프롬프트 위에 비용·토큰·재사용률을 보여 주는 band가 붙고, 작업 기록을 `~/.config/ponytail/band/<프로젝트>.csv`에 쓴다(README·코드로 확인, 실행 안 함). [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## How to run

- 예제 프로젝트에 스킬만 프로젝트 범위로 설치했다(가짜 HOME, 텔레메트리 끔). 2.3초, 결과는 `.claude/skills/` 아래 SKILL.md 6개(32KB)와 `skills-lock.json`(출처 커밋 ebd8654와 해시). [source: 2026-12-01-ponytail | as-of: 2026-12-01]

```
W=~/Desktop/Dev/OSS/work/ponytail; cd $W/app-b
env -i PATH="$PATH" HOME=$W/home TERM=dumb XDG_CONFIG_HOME=$W/home/.config XDG_STATE_HOME=$W/home/.state \
    XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add DietrichGebert/ponytail --agent claude-code --skill '*' -y < /dev/null
```

- skills CLI 1.9.1은 기본으로 skills.sh에 사용 기록을 보내고(`https://www.skills.sh/tele/t`, `https://www.skills.sh/tele/audit`, work 로그 `16-skills-cli-telemetry.txt`), `DISABLE_TELEMETRY` 또는 `DO_NOT_TRACK`이 있으면 끈다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 설치 요약 표에는 `./.agents/skills/…`로 나오지만 실제로 남은 것은 `.claude/skills`뿐이었다. skills CLI는 스킬만 복사하고 항상 켜지는 규칙·훅은 넣지 않는다. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]
- SessionStart 훅을 가짜 HOME으로 직접 실행했다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

```
echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i PATH="$PATH" HOME=$W/home \
    XDG_CONFIG_HOME=$W/home/.config CLAUDE_CONFIG_DIR=$W/home/.claude CLAUDE_PROJECT_DIR=$PWD \
    CLAUDE_PLUGIN_ROOT=~/Desktop/Dev/OSS/repos/ponytail node ~/Desktop/Dev/OSS/repos/ponytail/hooks/ponytail-activate.js
```

- 코드베이스 지도만 따로: `node hooks/ponytail-map.js <폴더>`. 예제에서 4줄(`Codebase map …`, `src/components/: Button, Input`, `src/: App`, `src/data/: initialOrders`)이 나왔다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- Claude Code 플러그인 설치 명령(실행 안 함): `/plugin marketplace add DietrichGebert/ponytail` 후 `/plugin install ponytail@ponytail`. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Session hook and codebase map

- SessionStart 출력은 세 덩어리다: 강도에 맞춰 거른 SKILL.md 본문(`PONYTAIL MODE ACTIVE — level: full`로 시작), "Codebase map (what already exists; reuse it, read a file only when you need its details):", `STATUSLINE SETUP NEEDED: … Proactively offer to set this up for the user on first interaction.` [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 지도는 `hooks/ponytail-map.js`가 `git ls-files`로 소스를 훑어 정규식으로 export 이름을 뽑는다. 기본 2,000자 예산, 3초 제한, `PONYTAIL_MAP=0`으로 끈다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- export된 이름만 잡아서 파일 안에만 있는 컴포넌트(plain 쪽 `CancelOrderDialog`)는 지도에 나오지 않는다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- SubagentStart 훅은 Agent 도구로 띄우는 모든 하위 에이전트에 같은 규칙을 넣고, `PONYTAIL_SUBAGENT_MATCHER` 정규식으로 범위를 좁힌다(코드 확인, 실행 안 함). [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Same-task comparison

- 예제: React 19.3.1 + Vite 8.3.8, 사내 `Button`·`Input`, 주문 10건 표, 행마다 즉시 취소되는 '취소' 버튼. 같은 커밋을 `app-a`(plain), `app-b`(ponytail 스킬 설치)로 복사했다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 조건: 두 역할 모두 Claude Opus 5.5. 글쓴이가 이미 ponytail 문서를 읽어서, 같은 모델의 새 하위 세션 두 개에 같은 과제 문장과 같은 세션 규칙을 주고 ponytail 쪽에만 SessionStart 훅 출력 전체를 붙였다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 한계: 과제당 1회(README 벤치마크는 5회), 하위 세션 기본 지침에 "don't gold-plate"가 이미 있음, 훅 출력이 시스템 컨텍스트가 아니라 요청 앞 글로 들어감. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 과제 1(날짜 기간 필터): 두 쪽 모두 사내 `Input`에 `type="date"`, 시작일 `max`·종료일 `min`, `YYYY-MM-DD` 문자열 비교. 추가 줄 plain 11, ponytail 8. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 과제 1에서 ponytail 세션은 "테스트 도구가 없는 프로젝트라 테스트도 추가하지 않았습니다"라고 했다(규칙은 분기가 있는 새 로직에 테스트나 assert를 요구). plain 세션은 필터 계산을 샘플 데이터로 따로 돌려 확인했다고 적었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 과제 2(취소 확인 모달): 두 쪽 모두 네이티브 `<dialog>` + `showModal()` + 사내 `Button`, 처음 포커스는 '닫기'. plain은 별도 `CancelOrderDialog`(`useRef`·`useEffect`·`useId`, App.jsx +45줄), ponytail은 인라인 `<dialog>` + 콜백 ref + `<form method="dialog">`(App.jsx +18줄). CSS는 둘 다 +7줄. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 두 쪽 모두 바깥 클릭 닫기는 "요청에 없어서" 넣지 않았고, 직접 만든 `role="dialog"`·포커스 트랩·Esc 핸들러도 쓰지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- CONFLICT: 2026-12-01-ponytail(2026-12-01) says 세션 시간은 plain 28.6초 / 109.7초, ponytail 21.2초 / 87.4초(과제 1 / 과제 2, 하위 세션 보고)다; 2026-12-04-addyosmani-agent-skills(2026-12-04) says 같은 하위 세션을 SendMessage로 이어 쓰면 보고 시간이 첫 시작부터 누적되므로 109.7초는 끝까지의 누적값일 가능성이 크다(과제 2 한 턴 약 81.1초, 작업 기록의 추정); 2026-12-04-karpathy-skills(2026-12-04) says 109.7초가 어느 쪽 값인지 알 수 없다. 이 글의 기준선은 2026-12-04 스킬 글들의 공통 기준선이 됐다([[agent-skills-bench]]의 Same bench comparison, [[llm-evals]]). [source: 2026-12-01-ponytail | as-of: 2026-12-01] [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 같은 과제 1(날짜 필터)에서 말투 스킬 [[caveman]]의 컨텍스트를 붙인 세션 diff는 기준선과 같은 +11/−1이었다(ponytail 8줄). 답을 짧게 하는 규칙은 코드 양을 바꾸지 않았다(1회). [[caveman]] 플러그인의 상태줄 안내도 ponytail과 같은 `STATUSLINE SETUP NEEDED … Proactively offer …` 형식이다. [source: 2026-12-04-caveman | as-of: 2026-12-04]

## Review results

- plain 쪽 리뷰: "Should fix: 1. After a cancel, keyboard focus jumps to the top of the page (`src/App.jsx:L59-66`, comment at `L71`)". 고치는 법은 표에 `tabIndex={-1}`과 ref를 주고 `onClose`에서 `document.activeElement === document.body`면 표로 포커스를 옮기는 세 줄. `Verdict: Ship.` Lean 항목 없음. 6번 도구 호출, 160초. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- ponytail 쪽 리뷰: `Looks good. Ship.` 닫는 경로 세 가지가 `confirming`을 비우는지, `type="submit"` 덮어쓰기, React 19.3.1이 ref 함수 반환값을 무시하는지는 확인했지만 포커스는 보지 않았다. headless로는 같은 포커스 문제가 있었다. 7번 도구 호출, 118초. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 리뷰는 두 번 모두 `Not checked:`에 "브라우저를 열지 못했다, 레포에 테스트가 없다"를 밝혔다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Observed results

- 동작(headless Chromium, 쪽마다 21줄): 11-10~11-20 3건, 같은 날 1건, 뒤집힌 기간 0건, 비움 10건, 배경 클릭 막힘, Esc·닫기는 상태 유지와 트리거 버튼으로 포커스 복귀, 주문 취소 뒤 상태 '취소'와 포커스 `<body>`, 콘솔 경고 없음. 두 쪽 같음. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 네이티브 모달 안 Tab 경로는 '주문 취소' → 페이지 밖(브라우저 UI) → '닫기'로, 페이지의 다른 요소로는 가지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 날짜 필터 캡처는 두 쪽이 바이트까지 같았다(md5 `99a5d96…`). headless Chromium은 페이지 언어와 무관하게 날짜를 mm/dd/yyyy로 보였다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 처음 측정에서 ponytail 쪽만 포커스가 '주문 취소'에 남은 것처럼 나온 것은 close 이벤트 전에 잰 측정 오류였고, 300ms 대기 후 두 쪽이 같았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Limits and gotchas

- 이번 조건에서는 plain도 네이티브 기능을 골라 차이가 코드 양에만 났다. 효과는 모델, 레포 크기, 기본 지침에 따라 달라질 수 있다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- LLM 리뷰는 같은 포커스 문제를 한쪽에서만 잡았다. "Ship"만으로 브라우저 동작을 보증하지 않는다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 리뷰·감사 출력은 SKILL.md가 쉬운 영어로 정해 둔다. 한국어로 받으려면 따로 요청해야 한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Security and privacy

- package.json에 설치 스크립트가 없다. 훅에서 밖으로 나가는 요청은 band webhook 하나이고 `webhookUrl` 기본값이 빈 값이다. https가 아니면 localhost만 허용한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- SessionStart 훅이 가짜 HOME의 `.claude`에 쓴 파일: `.ponytail-active`(4바이트, `full`), `.ponytail-statusline-nudged`(0바이트), `ponytail-modes/<프로젝트 경로 SHA-256>`(4바이트), `ponytail-statusline.sh`(696바이트). 실제 설치에선 `~/.claude`다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 상태줄 설정이 없으면 "첫 대화에서 `settings.json` 상태줄 설정을 먼저 제안하라"는 지시를 에이전트 컨텍스트에 넣는다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- band의 `ledger`(기본 켜짐)는 매 턴 작업 이름·비용·토큰을 `~/.config/ponytail/band/<프로젝트>.csv`에 쓴다(코드·README 확인). [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 플러그인을 지워도 홈 폴더 상태 파일이 남아 README는 제거 전에 `node scripts/uninstall.js`를 돌리라고 한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 이번 실행은 모두 가짜 HOME으로 해서 실제 `~/.claude`, `~/.config/ponytail`, `~/.agents`는 바뀌지 않았다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Use cases

- PR 전에 에이전트가 짠 FE 코드 리뷰(해 봄): `/ponytail-review`가 모달 닫은 뒤 포커스 유실을 줄 번호와 함께 찾았다. headless 테스트와 함께 쓴다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) 현대화 to-be 레포에서 `/ponytail-audit`로 플랫폼이 하는 일을 하는 의존성(날짜·모달 라이브러리 등) 후보를 뽑고 [[modern-web-guidance]]의 `legacy-scan`과 나란히 본다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- to-be 화면 과제의 기본 규칙으로 두기(1회 해 봄): `AGENTS.md` 복사나 플러그인으로 "사내 컴포넌트 → 브라우저 기본 기능 → 설치된 의존성" 순서를 강제한다. 이번엔 코드 양만 줄었다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- 코드베이스 지도만 따로(해 봄): `node hooks/ponytail-map.js <폴더>`로 사내 컴포넌트 목록을 에이전트 첫 컨텍스트에 넣는다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- (아이디어) 무엇을 쓸지는 ponytail, 네이티브 기능을 어떻게 쓸지는 [[modern-web-guidance]] 가이드(예: `closedby="any"`)에 맡긴다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]

## Related

- [[agent-skills]] — Ponytail은 SKILL.md 기반 에이전트 스킬이고 skills CLI(`npx skills add`, [[skills-cli]])로 설치된다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[agents-md]] — 규칙 파일만 읽는 에이전트용으로 `AGENTS.md`를 배포한다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[code-review]] — `/ponytail-review`, `/ponytail-audit`. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[modern-web-guidance]] — 네이티브 `<dialog>` 사용과 짝을 이루는 가이드. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[legacy-modernization]] — to-be 코드 군더더기·의존성 줄이기. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[claude-code]], [[codex]] — 훅 세 개를 쓰는 플러그인의 호스트. SessionStart 훅이 `~/.claude`에 상태 파일을 쓴다. [source: 2026-12-01-ponytail | as-of: 2026-12-01]
- [[cautions]] — 홈 폴더 상태 파일과 "Proactively offer" 지시, band 기록, skills CLI 텔레메트리.
- [[agency-agents]] — 같은 방법(새 세션 두 개 + 한쪽만 역할 파일)으로 비교한 페르소나 모음. engineering의 Minimal Change Engineer("Minimum-viable diffs", "Fixing only what's asked, no scope creep")가 같은 방향이지만 돌려 보지 않았다. [source: 2026-12-01-agency-agents | as-of: 2026-12-01]
- [[llm-evals]] — 스킬·페르소나 효과를 재는 법.
- [[karpathy-skills]] — 같은 예제·같은 과제 1·2에서 추가한 줄 기준선 63, karpathy-guidelines 스킬 50, ponytail 33. 세 쪽 모두 사내 `Input`의 `type="date"`와 네이티브 `<dialog>`를 골랐다. Simplicity First가 ponytail 사다리와 겹치고, 묻기(1번)·수정 범위(3번)는 ponytail에 없다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- [[addyosmani-agent-skills]] — 같은 예제·과제·기준선에서 "빠뜨리지 말라" 방향. 추가 줄 기준선 63 → 138(ponytail은 33), 대신 오류 문구·빈 상태·건수 알림·취소 뒤 포커스 이동이 들어갔다. 둘을 함께 켰을 때는 돌려 보지 않았다. [source: 2026-12-04-addyosmani-agent-skills | as-of: 2026-12-04]
- [[gstack]] — 반대편 스킬 묶음. "덜 짜라" 대신 "Boil the Ocean"을 내세우고 절차·훅·브라우저를 들고 온다. 리뷰만 보면 Ponytail 쪽이 훨씬 싸다는 것이 원문의 판단이다. [source: 2026-12-04-gstack | as-of: 2026-12-04]
- [[caveman]] — 같은 실험대의 말투 스킬(코드 양은 기준선과 같음), 같은 상태줄 안내 형식.
- [[i-have-adhd]] — 답 형식 스킬(무엇을 짜느냐가 아니라 어떻게 말하느냐).
