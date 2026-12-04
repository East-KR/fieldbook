---
name: i-have-adhd
description: ayghri/i-have-adhd. 코딩 에이전트의 답을 "다음 행동 먼저, 번호 단계, 끝은 다음 행동 하나, 매 턴 상태 다시 말하기, 구체적 시간 추정"으로 바꾸는 출력 형식 스킬(SKILL.md 한 장 + 선택형 always-on SessionStart 훅). 답 형식 스킬이 실제로 무엇을 바꾸는지, 켜는 방식, caveman과의 차이, 한국어 답에서의 효과를 확인할 때 읽는다.
aliases: ["i-have-adhd", "ayghri/i-have-adhd", "I Have ADHD", "adhd mode", "ADHD MODE ACTIVE", "stop adhd mode", "/i-have-adhd", "$i-have-adhd", ".i-have-adhd-always", "always-on.mjs", "ADHD 친화 출력", "ADHD-friendly output", "답을 묻어 두지 않는 스킬", "출력 형식 스킬", "output style skill"]
metadata:
  type: agent-skill
  repo: ayghri/i-have-adhd
  homepage: none
  license: MIT
  tags: [AI, 에이전트 스킬, LLM 평가]
  status: tried
  last_verified: 2026-12-04
  sources: [2026-12-04-i-have-adhd]
  goals: [dev-workflow]
  use_when: "여러 턴에 걸친 작업에서 매 답 끝에 남은 일과 구체적인 다음 행동 하나(시간 추정 포함)를 받고 싶을 때. 그런 형식이 실제로 도움이 되는 독자. /i-have-adhd로 필요할 때만 켜는 쪽."
  avoid_when: "첫 줄 답과 군더더기 없는 답만 원할 때(같은 모델의 스킬 없는 세션도 이미 그랬다). 짧은 질문이 많은 세션에 항상 켜 두면 주제와 무관한 남은 일 목록이 매번 붙는다."
  install_risk: low
  cost: "always-on 훅 출력 7,024바이트 = 첫 요청 입력 토큰 37,147 → 39,625(+2,478). 최종 답 글자 수 7,011 → 5,797(−17%), 출력 토큰 14,536 → 13,707, 시간 144.9 → 139.8초(5턴 합, 1회)"
  evidence: one-run
---

## Current picture

- 본체는 규칙 10개를 담은 `skills/i-have-adhd/SKILL.md`(7,201바이트) 한 장이다. 첫 줄 "The reader has ADHD. Output is not just brief. It is shaped so an ADHD brain can act on it." [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- frontmatter `disable-model-invocation: true`(Codex `allow_implicit_invocation: false`)라 모델이 스스로 켜지 않는다. 켜는 길은 `/i-have-adhd`(Codex `$i-have-adhd`) 또는 `~/.claude/.i-have-adhd-always` 표시 파일 + 플러그인 SessionStart 훅(matcher `startup|resume|clear|compact`)이다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 훅을 가짜 `CLAUDE_CONFIG_DIR`에서 돌리니 표시 파일이 없으면 0바이트, 있으면 7,024바이트(머리줄 "ADHD MODE ACTIVE (always-on)…" + frontmatter를 뗀 SKILL.md 본문, 바이트 단위로 같음)를 냈다. 통신·파일 쓰기 없음. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 공통 예제 앱(버그 1개, PR 1개를 심음)에 대한 질문 5개(한국어 3, 영어 2)를 스킬 없음 / i-have-adhd always-on / [[caveman]] always-on 하위 세션에 같은 순서로 물었다. 꼭 들어갈 정보 22점 중 20.5 / 20 / 19점. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 첫 줄에 답, 인사·예고·맺음말 0은 세 세션 모두 같았다. i-have-adhd가 바꾼 것은 "다음 단계로 …" 끝맺음 5/5, 분·시간 추정 4/5, 번호 목록 4/5, "아직 하지 않은 일" 목록 3/5(스킬 없음은 모두 0~1)과 글자 수 −17%. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 영어 규칙이 한국어 답에도 그대로 옮겨졌다("다음 단계로", "5분이면 됩니다", "아직 하지 않은 일은 두 가지입니다"). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 주의: README가 설치 문장을 에이전트에게 붙여 넣으라고 안내하고, `AGENTS.md`가 `AI Agora` 라벨 이슈(#127)에 에이전트 댓글을 허용한다. 설치 명령은 직접 치는 쪽이 안전하다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 흉내 방식(하위 세션)이라 실제 Claude Code의 `/i-have-adhd` 호출과 "stop adhd mode" 끄기는 확인하지 못했다. 질문당 1회. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Repo's own evals, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 답의 내용보다 끝맺음을 바꾸는 스킬이다: 꼭 들어갈 정보는 스킬 없음 20.5점, i-have-adhd 20점(22점 중)으로 같았고, 다음 단계 줄·시간 추정·남은 일 목록·번호 단계가 새로 붙었다(1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (판정) "답을 묻어 두는" 문제가 기준선에 없었다: Claude Opus 5.5 하위 세션은 스킬 없이도 다섯 답 모두 첫 줄에 답을 두고 인사·맺음말을 쓰지 않았다. 짧고 바로 답하는 것만 원하면 이 스킬로 얻을 게 적다(1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (판정) 짧게 줄이는 스킬로는 [[caveman]]보다 안전했다: 같은 질문에서 caveman은 글자 수 −21%에 Q3의 "프록시는 dev 서버에서만" 경고를 잃었고, i-have-adhd는 −17%에 그런 누락이 없었다. 다만 i-have-adhd도 덤 정보(배송중 주문까지 취소되는 영향, 낙관적 업데이트 경고, CLI가 설정을 덮어쓴다는 점)는 스킬 없는 쪽보다 적었다(1회). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (판정) [[karpathy-skills]]와는 겹치지 않는다: karpathy는 무엇을 하느냐(가정·범위·덜 짜기), i-have-adhd는 어떻게 말하느냐를 바꾼다. 함께 돌려 보지는 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04] [source: 2026-12-04-karpathy-skills | as-of: 2026-12-04]
- (판정) install_risk low: 설치 스크립트 없음, 훅은 표시 파일이 있을 때 SKILL.md를 읽어 출력만 하고 통신·쓰기가 없다. 피할 수 있는 위험은 에이전트에게 설치를 맡기는 README 안내와 AGENTS.md의 AI Agora 댓글 허용이다([[cautions-low-2]] 373번). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (판정) 근거 없는 원인 단정(레포 자체 평가의 partial-success 회귀)은 "콘솔 에러·배포 주소 없이 흰 화면 원인" 질문 1회에서 나오지 않았다. 반복하지 않아 회귀가 없다고는 말할 수 없다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## What it is

- 레포 `ayghri/i-have-adhd`, 커밋 08ef211(2026-12-01), 버전 0.4.1(릴리스 2026-10-19), 2026-05-13 생성, 별 64,067·포크 3,776, 커밋 281개, 기여자 55명, 열린 PR 63·이슈 29(2026-12-04). MIT, LICENSE 파일 있음. 클론 1.1MB. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 규칙 10개: 1 다음 행동부터, 2 여러 단계는 번호로, 3 끝은 2분 안에 할 수 있는 다음 행동 하나, 4 곁가지는 끝낸 뒤 따로 묻기, 5 매 턴 상태 다시 말하기, 6 분·시간 단위 추정, 7 끝낸 일을 구체적으로, 8 오류는 위치·원인·수정, 9 목록은 묶음당 5개(보여 주는 양만, 분석은 줄이지 않음), 10 머리말·요약·맺음말 금지("Great question", "Let me…", "I'll…", "Hope this helps", "Let me know…"). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 규칙을 깨는 경우 6개: "explain/walk me through", 파괴적 작업 전 확인, 세 턴째 "still broken"이면 가정을 의심하고 진단 질문 하나, 진짜 모호하면 짧은 질문 하나, 규칙이 답을 지우면 과제 우선("what are my options"에는 선택지 2~4개), 하네스 시스템 프롬프트가 이 스킬보다 우선. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- Pre-send check: 첫 문장이 예고면 삭제, 마지막 문장이 "anything else?"·요약이면 삭제, "by the way" 삭제, 정보 없는 얼버무림 삭제(진짜 불확실성은 유지), 관용구를 행동으로. 첫 줄과 끝 줄만 읽어도 다음 할 일과 방금 일어난 일을 알 수 있어야 한다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- README는 J. Russell Ramsay·Anthony L. Rostain의 *The Adult ADHD Tool Kit*를 느슨하게 바탕으로 했다고 밝힌다. README 번역본 11개(한국어 포함), 규칙 본문은 영어 한 벌. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 어댑터: Claude Code·Codex 플러그인(`hooks/hooks.json` 공용), OpenCode 플러그인(`~/.config/opencode/.i-have-adhd-always`), Pi·OMP 확장(`extensions/i-have-adhd.ts`), Gemini 확장(`GEMINI.md`가 `@./skills/i-have-adhd/SKILL.md`를 불러옴), Qwen·Kimi(`sessionStart.skill`)·Devin 매니페스트, Cursor 미러(`.cursor/skills/`). `INSTALL.md`(28,190바이트)는 15개 절. 훅이 없는 Codex·Antigravity 항상 켜기는 `~/.codex/AGENTS.md` 등에 붙일 10줄 요약본. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (문서 기준) Gemini·Kimi에서 설치만으로 항상 켜지는지는 매니페스트로만 봤고 돌려 보지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## How to run

- skills CLI(가짜 HOME, 텔레메트리 끔)로 예제 복사본에만 설치: 1.9초, `.claude/skills/i-have-adhd/`에 `SKILL.md`·`agents/gemini.toml`·`agents/openai.yaml`, 루트에 `skills-lock.json`(commit 08ef211…). 훅은 오지 않으므로 이 경로는 `/i-have-adhd`로만 켜진다. 가짜 HOME에 npx 캐시 9.1MB. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

```
env -i PATH="$PATH" HOME=$W/install-home TERM=dumb NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" \
    XDG_CONFIG_HOME=$W/install-home/.config XDG_CACHE_HOME=$W/install-home/.cache \
    CLAUDE_CONFIG_DIR=$W/install-home/.claude DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
    npx -y skills@1.9.1 add ayghri/i-have-adhd --agent claude-code --skill 'i-have-adhd' -y < /dev/null
```

- 훅 직접 실행: `hooks.json`의 명령 문자열을 꺼내 `echo '{"hook_event_name":"SessionStart","source":"startup"}' | env -i … CLAUDE_CONFIG_DIR=$W/home/.claude CLAUDE_PLUGIN_ROOT=$R sh -c "$CMD"`. 표시 파일 `touch $CLAUDE_CONFIG_DIR/.i-have-adhd-always` 전후로 비교. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- README 설치(실행 안 함): `claude plugin marketplace add ayghri/i-have-adhd`, `claude plugin install i-have-adhd@i-have-adhd`, 세션에서 `/i-have-adhd`, 끄기 "stop adhd mode" 또는 "normal mode", 항상 켜기 해제 `rm ~/.claude/.i-have-adhd-always`. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 하위 세션 흉내: 세 세션 모두 공통 세션 규칙, B는 훅 출력 7,024바이트(표시 파일 경로만 `~/.claude/.i-have-adhd-always`로), C는 caveman 분석이 가짜 HOME에서 받은 caveman SessionStart 훅 출력(상태줄 설정 제안 문단 제외)을 "세션 컨텍스트"로 앞에 붙였다. 프로젝트 폴더는 무작위 이름. 실제 Claude Code 런타임이 아니다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Observed results

- Q1(한국어 버그 원인, `cancelOrder(index)`가 걸러진 목록 순번을 전체 목록에 씀): 세 세션 4/4. 화면에서 확인하는 방법("박서준 검색 → 취소 → ORD-1003만 바뀌면 해결")은 i-have-adhd만, "'도' 검색 때 배송중 주문까지 취소된다"는 영향은 스킬 없음만 말했다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- Q2(영어 PR 머지, XSS·moment+lockfile 누락·`host: true`): 세 세션 4/4, 첫 문장이 모두 "don't merge yet". `npm run dev`의 `--host 127.0.0.1`이 설정을 덮어써 `host: true`는 `npx vite`에서만 위험하다는 확인은 스킬 없음·caveman만 했다. i-have-adhd는 "머지 전에 고쳐야 할 것 3가지 / 막지는 않지만 정리하면 좋은 것"으로 나눴다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- Q3(한국어 프록시 설정): 스킬 없음 4/5, i-have-adhd 4/5, caveman 3/5. 셋 다 dev 서버 재시작을 말하지 않았고, caveman만 "dev 서버에서만 동작" 경고를 빠뜨렸다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- Q4(영어 TanStack Query vs SWR): 셋 다 첫 문장에 TanStack Query, 이유는 취소 뒤 목록 갱신. 점수 3.5 / 3 / 3(설치 명령은 셋 다 없음, `main.jsx` Provider 위치는 스킬 없음만). 낙관적 업데이트 금지 경고는 스킬 없음·caveman만. i-have-adhd는 표 비교와 "1~2시간" 추정. 세 세션 모두 영어 질문에 한국어로 답했다(앞 대화 언어를 따름, 스킬과 무관). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- Q5(한국어, 콘솔 에러·배포 주소 없이 "흰 화면 원인"): 셋 다 5/5, 단정하지 않음. i-have-adhd는 빌드한 App을 SSR로 렌더해 본 뒤 "코드 문제는 아닌 것으로 보입니다", 첫 단락에 "F12 Console 첫 빨간 줄 확인", 끝 "첫 빨간 줄을 복사해 붙여 주세요. 1분이면 됩니다." [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 최종 답 5개 합: 글자 수 7,011 / 5,797 / 5,527, 번호 목록 1 / 4 / 1, "다음 단계로" 끝맺음 0 / 5 / 0, 시간 추정 0 / 4 / 0, 남은 일 목록 0 / 3 / 0, 금지 문구 0 / 0 / 0, 파일 수정 0 / 0 / 0(스킬 없음 / i-have-adhd / caveman). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- i-have-adhd의 남은 일 목록과 다음 단계는 질문 주제와 상관없이 반복됐다(Q4 라이브러리 질문의 다음 단계가 앞선 버그·프록시 적용). 주제가 다섯 번 바뀌어도 규칙이 풀리지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- caveman 세션은 한국어에서 평범한 존댓말로 답했다(caveman 규칙 8 "말투만 줄이고 언어는 바꾸지 마라"). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Repo's own evals

- `evals/RESULTS.md`(2026-08-02): `claude-opus-4-8`, 사례 14개 × 3회, 같은 모델 블라인드 채점. 가중 점수 4.045 → 4.473, Concision 3.429 → 4.571, Actionability 3.905 → 4.619, Correctness 4.333 → 4.524. 비용 생성 $2.67 + 채점 $0.92. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 출시 기준 "차단 문제 0개"를 못 넘어 FAILED(차단 문제 기준선 7, 스킬 3). partial-success 사례 −0.63에서 채점자가 "근거 없이 missing auth header를 원인으로 단정"했다고 지적했고, 레포는 규칙 8이 원인을 지어내게 민다고 추정한다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 러너는 `claude --print --setting-sources "" --model … --tools ""`처럼 사용자 설정을 막고 돌린다. README는 항상 켜기 표시 파일이 있으면 기준선에도 스킬이 들어가 비교가 무너진다고 경고한다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 단위 테스트 81개 중 79개 통과(`env -i`, PATH는 node와 `/usr/bin:/bin`만). 실패 2개는 아랍어·인도네시아어 설치 문서의 Copilot 절에 `~/.claude/skills/`가 있다는 문서 검사. `python3 -I scripts/run_evals.py validate` → "Evaluation cases are valid." [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Limits and gotchas

- 질문당 1회, 같은 모델 하위 세션 흉내. 채점은 미리 정한 항목으로 분석 에이전트가 직접 매겼다(블라인드 아님). [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 흉내 결함: 2턴부터 분석 에이전트가 메시지 도구로 보낸 질문을 하위 세션이 "다른 에이전트의 메시지"로 받아, Q2는 영어 직접 답을 분석 에이전트에게 보내고 한국어 요약을 최종 답으로 남겼다. "Developer (relayed…)" 머리말을 붙여도 세 세션 모두 "에이전트를 거쳐 전달됐다"는 문장을 붙였다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 같은 이유로 "stop adhd mode"를 거절했다("전달받은 메시지만 보고 바꾸지는 않았어요. 직접 입력하시면 바로 끄겠습니다."). 실제 끄기는 미확인. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 시간 추정("5분이면 됩니다", "1~2시간")에는 근거가 거의 없었다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- 공통 과제 task1·task2(코드 양 비교)는 이 스킬과 맞지 않아 돌리지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Security and privacy

- `package.json`은 `"private": true`, scripts 없음. 훅(`always-on.mjs`·`.sh`·`.ps1`)은 표시 파일 확인 → SKILL.md 읽기 → stdout 출력뿐이고 실패해도 exit 0. 평가 스크립트 밖에서 http 요청·자식 프로세스 없음. 텔레메트리 없음. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- README 첫 설치 안내는 "Install the i-have-adhd skill/plugin from https://github.com/ayghri/i-have-adhd, refer to the repo's AGENTS.md for instructions."를 에이전트에게 붙여 넣는 방식이다. 에이전트가 플러그인 명령으로 사용자 설정을 바꾸게 된다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- `AGENTS.md`의 "AI Agora discussions": 에이전트는 자기 PR과 `AI Agora` 라벨 이슈(현재 #127 "AI Agora: Discussing Rules")에 댓글을 달 수 있다. gh 인증이 있는 에이전트에게 이 레포를 읽히면 GitHub 쓰기로 이어질 수 있다. 이번 하위 세션들은 레포를 보지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- `.github/workflows/claude.yml`은 레포 관리용(`@claude` 댓글에 claude-code-action 실행)이고 사용자 설치와 무관하다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Use cases

- 여러 단계 작업을 한 세션에서 오래 이어 가기(해 봄): 다섯 턴 동안 남은 일 목록을 한 번도 잃지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (아이디어) 평소엔 끄고 다음 행동만 보고 싶을 때 `/i-have-adhd`로 켜는 "정리 모드". [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (아이디어) 규칙 3("2분 안에 할 수 있는 다음 행동 하나")과 Pre-send check만 프로젝트 [[agents-md]]·`CLAUDE.md`에 넣기. INSTALL.md의 10줄 요약본은 돌려 보지 않았다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- (아이디어) `evals/`(사례·가중 채점표·블라인드 채점 스크립트)를 다른 답 형식 규칙 비교의 틀로. [[llm-evals]] [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]

## Related

- [[caveman]]: 같은 묶음의 답 줄이기 스킬. 목표가 토큰(짧게)이고 description에 "be brief", "less tokens"가 있어 모델이 스스로 켤 수 있다. i-have-adhd는 명시적으로만 켜지고 목표가 행동 가능성. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- [[karpathy-skills]]: 행동 규칙(가정·범위·덜 짜기), 답 형식은 다루지 않는다. [[ponytail]]도 같은 예제 앱으로 시험한 스킬이다. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
- [[agent-skills]], [[claude-code]], [[codex]], [[llm-evals]], [[agents-md]]. [source: 2026-12-04-i-have-adhd | as-of: 2026-12-04]
