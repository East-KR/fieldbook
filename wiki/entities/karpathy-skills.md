---
name: karpathy-skills
description: andrej-karpathy-skills. Andrej Karpathy의 2026-01-26 X 글(LLM 코딩 실수 관찰)을 제3자(Jiayuan Zhang, forrestchang → multica-ai)가 규칙 네 개로 옮긴 CLAUDE.md 한 장과 같은 내용의 스킬 karpathy-guidelines. 이 규칙이 에이전트 행동을 바꾸는지, 출처·라이선스·관리 상태, Ponytail과의 차이를 확인할 때 읽는다.
aliases: ["andrej-karpathy-skills", "multica-ai/andrej-karpathy-skills", "forrestchang/andrej-karpathy-skills", "karpathy-guidelines", "Karpathy Guidelines", "Karpathy-Inspired Claude Code Guidelines", "카파시 스킬", "카파시 가이드라인", "karpathy-skills 플러그인", "andrej-karpathy-skills@karpathy-skills", "Think Before Coding", "Simplicity First", "Surgical Changes", "Goal-Driven Execution", "karpathy-guidelines.mdc"]
metadata:
  type: agent-skill
  repo: multica-ai/andrej-karpathy-skills
  homepage: none
  license: MIT
  tags: [AI×FE, 에이전트 스킬, LLM 평가]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-karpathy-skills, 2026-12-04-i-have-adhd, 2026-12-04-skills-cli]
  goals: [dev-workflow]
  use_when: "작은 기능 과제에서 요청 밖 기능·새 패키지를 덜 붙이고 가정을 모아 확인받게 하고 싶을 때. 프로젝트 CLAUDE.md의 바탕으로 쓴다."
  avoid_when: "구현 전에 질문하게 하거나 테스트·계획 절차를 강제하고 싶을 때(세 세션 모두 질문 0회, superpowers나 mattpocock-skills의 /grill-me 쪽). LICENSE 파일이 꼭 있어야 하는 저장소."
  install_risk: low
  cost: "설치 2초(텍스트 복사), 과제 1+2 추가 줄 50(기준선 63), 과제 1 43.5초 대 기준선 28.6초(1회)"
  evidence: one-run
---

## Current picture

- 규칙 네 개(Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution)를 담은 `CLAUDE.md`(2,357바이트, 358단어) 한 장이 본체이고, 같은 본문이 스킬 `skills/karpathy-guidelines/SKILL.md`(2,518바이트)와 Cursor 규칙 `.cursor/rules/karpathy-guidelines.mdc`(2,638바이트, `alwaysApply: true`)로 한 벌씩 더 있다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- Karpathy 본인이 만든 것이 아니다. 만든 사람은 Jiayuan Zhang(GitHub `forrestchang`)이고 레포는 `multica-ai` 조직으로 옮겨졌다. 커밋 28개에 Karpathy의 커밋은 없다. README 제목은 "Karpathy-Inspired Claude Code Guidelines". [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 출처 글은 Karpathy의 X 글(2026-01-26 20:25 UTC, "A few random notes from claude coding quite a bit last few weeks.")이고 레포는 7시간 27분 뒤(2026-01-27 03:53 UTC)에 생겼다. 원글은 이 문제들이 "CLAUDE.md에 지시를 넣어 고쳐 보려는 몇 번의 간단한 시도에도 불구하고" 일어난다고 썼다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 훅·명령·스크립트·바이너리·네트워크 코드가 없다. Claude Code 플러그인(`plugin.json`)은 `"skills": ["./skills/karpathy-guidelines"]`뿐이라 README 권장 설치(Option A 플러그인)는 이 규칙을 스킬로 넣는 것이다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 공통 과제 1·2(날짜 필터, 취소 모달)를 스킬 방식 하위 세션에 시키자 기준선과 같은 선택(사내 `Input`의 `type="date"`, 네이티브 `<dialog>`)을 했고 headless 확인 21줄 중 20줄이 같았다. 추가한 줄은 63 → 50(코드 57 → 47). 과제당 1회. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 모호한 과제 3("엑셀 파일로 내려받을 수 있게 버튼")에서 CLAUDE.md 세션은 새 패키지 없이 BOM CSV를 만들고 가정 세 개를 "Please confirm these choices"로 확인받았다. 규칙 없는 세션은 `write-excel-file` 4.1.1을 넣어 JS가 222.58 → 293.72 kB가 됐다. 두 세션 모두 구현 전에 묻지는 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 주의: LICENSE 파일이 없다. README·SKILL.md·plugin.json에 MIT라고만 적혀 있고 GitHub API `license`는 `null`이다. 마지막 커밋 2026-04-20, 열린 PR 110개, 이슈 탭 꺼짐. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Origin and mapping, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 덜 짜게 하는 규칙이다: 같은 과제 1+2에서 추가 줄 50으로 기준선 63보다 적고 [[ponytail]] 33보다 많았으며, 답이 분명한 과제의 구현 선택은 기준선과 같았다(1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) 모호한 요청에서 차이가 컸다: 규칙 세션은 새 패키지 없이 숨은 의도 5/5를 맞췄고 규칙 없는 세션은 `write-excel-file` 패키지를 넣어 JS가 222.58 → 293.72 kB가 됐다(1회). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) "구현 전에 묻게" 하는 용도로는 근거가 없다: 세 세션 모두 질문 0회였고 먼저 구현한 뒤 가정을 확인받았다. 묻기·계획을 강제하려면 [[superpowers]]나 [[mattpocock-skills]] `/grill-me`처럼 절차를 거는 쪽이다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-superpowers | as-of: 2026-12-04] [source: 2026-12-04-mattpocock-skills | as-of: 2026-12-04]
- (판정) install_risk low: 실행 코드·훅·네트워크가 없고 설치는 텍스트 복사다. 주의는 LICENSE 파일 없음([[cautions-low-2]] 355번)뿐이고, 하위 세션의 프로젝트 밖 쓰기(354번)는 규칙과 무관했다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) 영어 규칙을 읽은 세션이 한국어 요청에 영어로 답했으니(추정, 1회) 프로젝트 지침에 답장 언어를 적는다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## What it is

- 레포 `multica-ai/andrej-karpathy-skills`, 커밋 2c60614(2026-04-20), 별 238,294·포크 23,649(2026-12-04). 클론 196KB. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- `CLAUDE.md` 맨 위 단서: "These guidelines bias toward caution over speed. For trivial tasks, use judgment." [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 1. Think Before Coding: 가정을 밝히고 불확실하면 묻기, 해석이 여럿이면 보여 주기, 더 단순한 길이 있으면 말하기, 헷갈리면 멈추고 묻기. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 2. Simplicity First: 요청 밖 기능·한 번 쓰는 코드의 추상화·요청 안 한 설정 가능성·일어날 수 없는 경우의 오류 처리 금지, "If you write 200 lines and it could be 50, rewrite it." [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 3. Surgical Changes: 옆 코드·주석·포맷 "개선" 금지, 기존 스타일 따르기, 상관없는 죽은 코드는 "mention it - don't delete it", 내 변경이 만든 고아만 지우기. 시험 기준 "Every changed line should trace directly to the user's request." [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 4. Goal-Driven Execution: 할 일을 검증 가능한 목표로 바꾸기("Fix the bug" → 재현 테스트 작성 후 통과), 여러 단계면 `[Step] → verify: [check]` 형식 계획. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- SKILL.md는 CLAUDE.md 본문에 frontmatter(`name`, `description`, `license: MIT`)와 출처 링크를 더하고 끝의 "These guidelines are working if" 문단을 뺀 것이다. `.mdc`는 frontmatter만 다르다. `CURSOR.md`가 세 파일을 함께 고치라고 적는다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- `EXAMPLES.md`(14,838바이트)는 원칙별 파이썬 예(잘못된 예와 바른 예)이며 규칙 파일에서 불러오지 않는 사람용 문서다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- `CLAUDE.md`는 첫 커밋 8462496(2026-01-27) 이후 바뀌지 않았다(첫 커밋 버전과 비교). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Origin and mapping

- 레포가 옮긴 것은 원글의 "fallibility" 문단과 "Leverage" 문단 두 곳이다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- "wrong assumptions … run along with them without checking", "don't seek clarifications … don't push back" → 1번. "overcomplicate code and APIs, they bloat abstractions" → 2번. "don't clean up dead code after themselves", "change/remove comments and code … orthogonal to the task" → 3번. "looping until they meet specific goals", "give it success criteria", "write tests first" → 4번. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 옮겨지지 않은 것: "a little too sycophantic", 브라우저 MCP와 루프 돌리기, 단순한 알고리즘을 먼저 쓰고 정확성을 지키며 최적화하기. "lightweight inline plan mode"는 4번의 짧은 계획 형식과 비슷하다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- README가 인용 부호 안에 넣은 문장 일부는 원문을 줄인 것이다(예: "implement a bloated construction over 1000 lines when 100 would do"는 원문 그대로가 아님). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 원글 본문은 x.com이 자동 요청에 HTTP 402를 돌려줘서 api.fxtwitter.com으로 받았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- README 맨 위는 지은이의 새 프로젝트 Multica(코딩 에이전트를 돌리고 관리하는 오픈소스 플랫폼) 소개다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- `gh api repos/forrestchang/andrej-karpathy-skills`는 `multica-ai/andrej-karpathy-skills`를 돌려준다. README의 설치 명령은 옛 `forrestchang` 주소를 쓰지만 raw 주소도 200이고 sha256이 클론의 CLAUDE.md와 같았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## How to run

- skills CLI로 예제 프로젝트에만 설치했다(가짜 HOME, 텔레메트리 끔). 2초, 결과는 `.claude/skills/karpathy-guidelines/SKILL.md`와 출처 커밋·해시를 적은 `skills-lock.json`. 요약 표의 `./.agents/skills/…`와 달리 실제 위치는 `.claude/skills`. 이 요약 표시는 skills 1.9.1의 차이이고 1.10.1에서 고쳐졌다(was 요약 `./.agents/skills/…` 대 실제 `.claude/skills` until skills 1.10.1, per 2026-12-04-skills-cli, [[skills-cli]]). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04] [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

```
env -i PATH="$PATH" HOME=$W/home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/home/.config XDG_CACHE_HOME=$W/home/.cache CLAUDE_CONFIG_DIR=$W/home/.claude \
    DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add multica-ai/andrej-karpathy-skills --agent claude-code --skill 'karpathy-guidelines' -y < /dev/null
```

- README Option B: `curl -o CLAUDE.md https://raw.githubusercontent.com/forrestchang/andrej-karpathy-skills/main/CLAUDE.md`(이번에는 클론의 파일을 복사해 같은 결과를 냄). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- README Option A(실행 안 함): `/plugin marketplace add forrestchang/andrej-karpathy-skills`, `/plugin install andrej-karpathy-skills@karpathy-skills`. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 하위 세션 흉내: 스킬 방식은 "Available skills"에 description 한 줄과 "맞으면 SKILL.md를 먼저 읽어라"는 줄, CLAUDE.md 방식은 "Contents of …/CLAUDE.md (project instructions, checked into the codebase):" 아래 전문을 붙였다. 실제 Claude Code 런타임이 아니다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Observed results

- 스킬 방식 세션은 두 번째 도구 호출에서 README·package.json과 함께 `.claude/skills/karpathy-guidelines/SKILL.md`를 읽었고, 같은 세션의 과제 2에서는 다시 읽지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과제 1: 기준선과 같은 구현, 추가 11줄(코드 10)로 같다. 라벨은 "시작일/종료일"(기준선 "주문일 시작/종료"). 답장은 "제가 정한 동작 (다르게 원하시면 말씀해 주세요)" 아래 결정 다섯 개를 모았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과제 2: 컴포넌트를 나누지 않고 `App` 안에 `<dialog>`를 두어 +39줄(기준선은 `CancelOrderDialog` 분리, +52줄). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- headless `behave.py` 21줄 중 20줄이 기준선과 같고, 다른 줄은 모달 제목 id(`cancel-title` 대 `_r_3_`). '주문 취소' 뒤 포커스가 `<body>`로 떨어지는 것도 같으며 세션은 이를 언급하지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과제 3(일부러 모호, 안 쓰는 `toStatusLabel` 함정): CLAUDE.md 세션은 CSV+BOM, 새 의존성 0, 걸러진 목록, 다섯 칸, 금액 숫자로 미리 적어 둔 숨은 의도와 모두 맞았다. 규칙 없는 세션은 xlsx와 `write-excel-file` 4.1.1(+`fflate` 0.8.3)을 골라 "새 패키지는 안 넣었으면" 의도와 어긋났다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과제 3에서 두 세션 모두 `toStatusLabel`을 지우지 않았고, CLAUDE.md 세션만 "I left it alone"이라고 알렸다. 규칙 없는 세션은 기존 `.count` 규칙의 여백을 새 `.toolbar`로 옮겼다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- CLAUDE.md 세션은 CSV 수식 주입(`=`·`+`로 시작하는 이름) 위험을 답장에서 짚었지만 고정 데이터라며 코드는 넣지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- CLAUDE.md 세션은 한국어 과제에 영어로 답했다(영어 규칙 파일의 영향으로 추정). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- headless로 버튼을 눌러 받은 파일: plain `주문목록.xlsx`(금액 셀 int, `#,##0`), CLAUDE.md `주문목록.csv`(BOM 있음), 고객명 "김" 필터 시 둘 다 1행. 실제 엑셀로 열어 보지는 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 재설치 보정 후 과제 3 시간·도구 호출: plain 100.5초·16회, CLAUDE.md 87.9초·7회. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Limits and gotchas

- README가 "효과가 있다는 신호"로 꼽은 "구현 전 질문"은 이번 세 세션에서 한 번도 나오지 않았다. 규칙을 받은 세션은 먼저 구현하고 가정을 확인받았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 답이 분명한 과제(날짜 필터, 모달)에서는 선택이 기준선과 같았고 차이는 코드 양과 답장 형식이었다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 과제당 1회, 하위 세션 기본 지침에 "don't gold-plate"가 있음, 과제 3 두 폴더 경로에 모두 `karpathy-skills`가 들어 있음. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 공통 예제 복사본의 `node_modules`에 vite·rolldown 등의 `dist`가 빠져 세 세션 모두 `npm ci --ignore-scripts`로 다시 설치했다. 비교에서 뺀 재설치 몫: 스킬 과제 1 20.8초·4회, CLAUDE.md 과제 3 14.8초·3회, plain 과제 3 18.2초·4회. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 같은 하위 세션을 SendMessage로 이어 쓰면 Agent 결과의 시간·호출 수·토큰이 첫 시작부터 누적된다(과제 2 보고 171.3초, 전사 기준 한 턴 74.7초). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 마지막 커밋 2026-04-20(7개월 반 커밋 없음), 열린 PR 110개 중 85개가 그 뒤에 올라옴, 병합 PR 12개, `has_issues: false`. 열린 PR #219 "fix: drop duplicate version from marketplace.json entry"가 있으나 플러그인 설치는 시험하지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 두 과제 3 세션 모두 확인용 스크립트를 프로젝트 밖 세션 임시 폴더에 썼다(세션 규칙 위반, 규칙과 무관). [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Security and privacy

- 실행 코드·훅·네트워크 통신이 없어 설치 위험은 에이전트가 텍스트를 지침으로 읽는 것뿐이다. 설치는 텍스트 파일 복사다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- skills CLI는 가짜 HOME과 `DISABLE_TELEMETRY=1`, `DO_NOT_TRACK=1`로 돌렸고 가짜 HOME에는 npx 캐시(9.1MB)만 생겼다. `~/.claude`, `~/.agents`는 바뀌지 않았다. skills CLI의 기본 전송은 [[ponytail]] 원문에 있다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 이름에 Karpathy가 들어가지만 본인 것이 아니고 LICENSE 파일이 없다(GitHub `license: null`). 사내 저장소에 복사할 때 알고 넣어야 한다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Use cases

- 프로젝트 `CLAUDE.md`의 바탕으로 쓰기(과제 3에서 해 봄). README도 `## Project-Specific Guidelines`를 덧붙이라고 한다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (아이디어) 덧붙일 줄: "답장은 한국어로", "새 npm 패키지는 넣기 전에 묻기", "`src/components`는 사내 공통 컴포넌트 자리". 덧붙인 버전은 돌려 보지 않았다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (아이디어) [[legacy-modernization]] 화면 이관에서 옛 죽은 코드를 지우지 않고 알리게 해 as-is/to-be 비교를 쉽게 하기. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- 리뷰할 가정 목록 받기(해 봄): 규칙을 받은 두 세션이 결정을 "다르게 원하시면 말씀해 주세요", "Please confirm these choices"로 묶었다. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (아이디어) [[ponytail]]과 함께: 재사용 순서는 Ponytail 사다리, 묻기와 수정 범위는 이 규칙 1·3번. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]

## Related

- [[ponytail]]: Simplicity First와 겹친다. Ponytail에는 재사용 사다리·줄이지 말 것 목록·코드베이스 지도 훅·리뷰 명령이 있고, 이 규칙에는 묻기(1번)와 수정 범위(3번)가 있다. 과제 1·2 추가 줄: 기준선 63, 이 스킬 50, Ponytail 33. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- [[agents-md]], [[agent-skills]], [[claude-code]], [[llm-evals]]. [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- [[i-have-adhd]] — 겹치지 않는 규칙: karpathy는 무엇을 하느냐(가정·범위·덜 짜기), i-have-adhd는 어떻게 말하느냐를 바꾼다(함께 돌려 보지 않음).
- [[autoresearch]] — 이름만 겹친다: karpathy-skills는 카파시의 X 글로 다른 사람이 만든 `CLAUDE.md` 지침이고, autoresearch(uditgoenka)는 카파시 저장소 karpathy/autoresearch의 실험 루프를 스킬로 넓힌 것이다. [source: 2026-12-16-autoresearch | as-of: 2026-12-16]
