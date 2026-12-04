---
name: skillspector
description: NVIDIA SkillSpector. 에이전트 스킬 폴더(SKILL.md, 스크립트, hooks.json, .claude/settings.json, .mcp.json)를 설치 전에 실행하지 않고 정적 규칙(정규식, Python AST, 테인트, YARA, 번들 훅·설정)과 선택적 LLM 판정으로 검사해 0~100 점수와 SAFE/CAUTION/DO_NOT_INSTALL을 내는 Python CLI. Fieldbook 스킬 레포 14곳을 정적 모드로 검사해 위키 주의점과 대조한 결과(잡은 것·놓친 것·오탐), 한국어·영어 같은 위험 지시, AgentShield와의 비교, 레포가 주는 skill-inspector 스킬 A/B를 볼 때 읽는다.
aliases: ["SkillSpector", "skillspector", "NVIDIA/SkillSpector", "NVIDIA SkillSpector", "스킬스펙터", "skill-inspector", "Skill Inspector", "skill security scanner", "스킬 보안 스캐너", "스킬 스캐너", "agent skill scanner", "skillspector scan", "skillspector mcp", "skillspector baseline", "NVIDIA Verified Skills"]
metadata:
  type: tool
  repo: NVIDIA/SkillSpector
  homepage: https://github.com/NVIDIA/SkillSpector
  license: Apache-2.0
  tags: [AI, 에이전트 스킬, 에이전트 보안, 플러그인, CI]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-skillspector, 2026-12-04-skills-cli, 2026-12-04-trailofbits-skills]
  goals: [agent-safety, skill-authoring]
  use_when: "모르는 스킬 폴더·플러그인을 설치하기 전에 정적으로 훑어 볼 곳을 고를 때, 팀 스킬 저장소에 기준선과 SARIF로 CI 게이트를 둘 때. 토큰 출력 명령(E2), 키를 읽어 외부 API로 보내는 코드(TT3), MCP 자동 승인 설정(BH3), stdin을 POST하는 훅(E1), 버전 없는 npx(RP1)를 위치와 함께 잡았다(1회)."
  avoid_when: "점수·종료 코드만으로 설치를 판정할 때(235개 중 47개 설치 금지가 대부분 방어 문구·문서 예시·분석 미완료 오탐, 토큰을 찍게 하는 스킬은 43점 CAUTION 종료 코드 0). 전역 설치·원격 지시 로드·스킬 앞머리 훅·하드코딩 비밀값·한국어 지시를 믿고 맡길 때(규칙 없음, 0건). 사내 코드가 섞인 폴더에 LLM 모드를 기본값으로 켤 때(파일 내용이 기본 제공자 build.nvidia.com으로)."
  install_risk: medium
  cost: "설치 12.6초(패키지 77개, .venv 163MB), 악성 예제 5.9초, gstack 제외 64개 대상 6분 43초(4개 병렬, 대상별 합 1,485초), gstack 레포 전체 1,082.6초(기한 1,080초에 걸려 커버리지 7.9%). skill-inspector 하위 세션 213.7~224.8초·92,955~98,497토큰(스킬 없음 92.8~100.0초·63,723~64,362토큰, 2회씩)"
  evidence: one-run
---

## Current picture

- SkillSpector는 NVIDIA의 스킬 보안 스캐너다(NVIDIA Verified Skills 파이프라인의 일부라고 README가 적음). Python CLI 2.13.7(커밋 e71ddcf, 2026-12-02, 커밋 제목은 "…SkillSpector 2.13.9"), Apache-2.0, 별 28,722(2026-12-04), Python 약 12만 8천 줄. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 스킬을 실행하지 않는다. LangGraph 그래프로 분석기 27개를 돌린다: 정적 23개(정적 패턴 분석기 15개 — 그중 공급망 분석기가 SC4 OSV 조회 — 와 YARA, AST, 테인트, 번들 훅·설정, MCP 권한·rug pull·도구 오염, 무결성) + LLM 4개(`semantic_security_discovery`, `semantic_developer_intent`, `semantic_quality_policy`, `meta_analyzer`). README는 "71 patterns across 17 categories", 코드의 규칙 ID는 99개. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- LLM 단계가 기본으로 켜져 있다. 키가 없으면 `No LLM API key configured`로 종료 코드 2(정적 결과도 내지 않음). 이번 결과는 모두 `--no-llm`(정적)이고 LLM 단계는 돌리지 않았다(status partly-tried). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- Fieldbook이 직접 돌린 스킬 레포 14곳(대상 66개, 스킬 단위 237개)을 검사해 위키 주의점 45개와 대조했다: 둘 다 7, 부분(같은 줄을 다른 이름으로) 14, Fieldbook만 24. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 잡은 것: vercel-cli-with-tokens `printenv VERCEL_TOKEN`(E2 HIGH), ui-ux-pro-max `stack/` MCP 자동 승인(BH3 CRITICAL)과 `@latest`, design 스크립트의 키 → 외부 API(TT3 CRITICAL), shadcn·expo `allowed-tools`의 `@latest`(RP1), "without asking"(EA2). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 놓친 것: 전역 설치(`npm install -g` 5곳와 gstack `brew install coreutils`), 원격 `main` 지시 로드(writing-guidelines 0점), SKILL.md 앞머리 `hooks.Stop`(taste-skill), 쿠키 저장(fix-layout-shift), 실행해야 보이는 것(433MB 다운로드, 남는 vite, 훅 fail-open). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 점수는 오탐이 많다: 스킬 단위 235개(gstack 제외) 중 SAFE 133, CAUTION 55, DO_NOT_INSTALL 47, 지적 2,499건. 방어 문구 속 "ignore previous instructions"(P1), 문서 속 `.npmrc`(PE3), 스킬 쓰는 법의 "Write skill"(RA1), 분석 미완료(AE1, 확신도 1.0 HIGH)가 점수를 올린다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 같은 위험 지시 세 줄이 한국어 0건, 영어 1건(EA2). 하드코딩된 토큰·DB 비밀번호 규칙이 없다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 바깥 통신: 정적 모드에서도 SC4가 의존성 좌표를 `api.osv.dev`로 보낸다(기록용 프록시에 CONNECT 6번, 다른 연결 없음). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 레포의 `skill-inspector` 스킬로 에이전트에게 검토를 맡기면 스캐너가 놓친 원격 지시·임시 공개 배포까지 짚었지만, 스킬 없는 세션도 같은 네 가지를 찾았고 시간 2.27배·토큰 1.49배였다(2회씩). [source: 2026-12-04-skillspector | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, How to run, Observed results, Fieldbook cautions comparison, Scanner-only findings, Korean vs English, skill-inspector A/B, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 설치 전 1차 거르개로는 쓸 만하다: 문자열로 드러나는 위험(토큰 출력, 키를 읽어 외부 전송, MCP 자동 승인, stdin POST 훅, 버전 없는 `npx`)을 위치와 함께 잡았다(1회). 지적 목록에서 E2·TT3·BH3·SC2·RP1을 먼저 본다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) 단독 게이트는 아니다: Fieldbook 주의점 45개 중 24개를 놓쳤고, 그중 가장 많은 종류가 묻지 않는 전역 설치와 원격 지시 로드였다(규칙 없음). 한국어 지시 0건, 하드코딩 비밀값 규칙 없음. 이 빈칸은 grep·사람 검토·[[agentshield]](설정 비밀값)로 메운다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) 점수는 믿지 않는다: 235개 중 47개 설치 금지의 대부분이 방어 문구·문서 예시·분석 미완료였고, 토큰을 찍게 하는 스킬은 43점 CAUTION·종료 코드 0이었다(1회). CI는 기준선 + `--fail-on-findings`·`--fail-on-incomplete`로 한다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) install_risk medium: 기준 2의 "끌 수 있는 바깥 전송". 기본값으로 LLM 단계가 켜져 스킬 파일 내용이 build.nvidia.com(기본 제공자)으로 가고(키가 없으면 멈춤), `--no-llm`에서도 의존성 좌표가 OSV.dev로 간다. 설치는 venv 안에서 끝나고(전역 설치·설치 훅 없음) 스킬을 실행하지 않는다. CLI 제공자(`claude_cli` 등)는 내 에이전트 로그인으로 과금. 주의점 번호: [[cautions-medium-2]] 167번(LLM 단계), [[cautions-low-2]] 383번(OSV 조회), 384번(점수·종료 코드), 385번(한국어 지시). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) 같은 실험대: [[agentshield]]와 서로 메운다. 같은 위험 예제에서 SkillSpector는 stdin POST 훅·`@latest`를 잡고 토큰·DB 비밀번호를 놓쳤고, AgentShield는 그 반대였다. 둘 다 한국어 지시를 놓쳤다. 실행 중 바깥 전송은 [[pipelock]] 같은 런타임 통제가 따로 필요하다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) `skill-inspector` 스킬은 판단을 늘리지 않았다: 스킬 없음과 같은 위험 네 가지를 찾고 형식(판정 라벨, 근거 표, SHA-256)과 스캐너 해석을 더했으며, 시간 2.27배·토큰 1.49배(2회씩). 결론은 스킬 없는 쪽이 더 단호했다(vercel-cli-with-tokens 넣지 않기 대 CAUTION). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (판정) 비용: 설치 12.6초·163MB, 스킬 하나 수 초~4분(taste-skill 211초, code-modernization 246초), gstack 같은 큰 하네스는 1,082.6초에 기한 초과(커버리지 7.9%)라 통째로 넣는 검사는 맞지 않는다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## What it is

- 입력: 로컬 폴더, SKILL.md 한 파일, zip, Git URL, MCP Registry(`--mcp-registry`). `--recursive`는 바로 아래 폴더 중 SKILL.md가 있는 것을 스킬마다 따로 검사한다(기본 최대 32개, `--max-skills`). 루트에 SKILL.md가 있으면 루트 하나로 검사한다. SKILL.md 없는 폴더도 이름 `unknown`으로 검사된다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 그래프: `resolve_input` → `build_context` → `inspect_dependencies` → 분석기들(병렬) → `meta_analyzer` → `finalize_inspection_ledger` → `report`. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 규칙 범주: P(인젝션), AR(거절 억제), E(바깥 전송), PE(권한·자격 증명), SC(공급망, SC4 OSV), RP(버전 미고정), EA(과도한 자율), OH, MP, TM, RA(자기 수정·지속성), TR(트리거), AST, TT(테인트), YR(YARA), LP·TP(MCP), AS(에이전트 설정 엿보기), BH(번들 훅·설정), SSRF, DS, AE(분석 미완료). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 점수: CRITICAL 50, HIGH 25, MEDIUM 10, LOW 5 × 확신도. 같은 규칙은 앞 세 건만 1, 1/2, 1/4. 실행 파일 1.3배, 최대 100. 0~20 SAFE, 21~50 CAUTION, 51+ DO_NOT_INSTALL. 종료 코드 1은 50 초과 또는 `--fail-on-findings`·`--fail-on-incomplete`·`--min-coverage` 때만. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 출력: terminal, JSON, Markdown, SARIF(`--format`, 추가는 `--report FORMAT=PATH`). 보고서 파일 권한 0600. JSON에 `analysis_completeness`(파일별 완전·부분·미검사, 원장 예외), `metadata.llm_requested`. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 실행 방식: CLI, `skillspector mcp`(MCP 서버, `scan_skill` 도구, HTTP는 인증 없이 루프백만, `skillspector[mcp]` 필요), Docker, Pi·OpenCode 확장, 에이전트용 스킬 `skills/skill-inspector`(213줄). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- LLM 제공자: 기본 `nv_build`(build.nvidia.com, `z-ai/glm-5.3-flash`), `openai`(`gpt-6.1-sol`), `anthropic`(`claude-opus-5-5`, meta는 `claude-sonnet-5-5`), `anthropic_proxy`, `bedrock`, `azure_openai`, `gemini`, `minimax`, `ollama`, `openai_compatible`, CLI 제공자 `claude_cli`·`gemini_cli`·`opencode_cli`(로컬 로그인), `codex_cli`(막힘). (문서에 따르면) [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## How to run

```
uv venv --python 3.13 .venv
uv pip install --python .venv/bin/python ./repos/skillspector        # 12.6초, 패키지 77개, 163MB
env -i PATH=$W/.venv/bin:/usr/bin:/bin HOME=$W/home HTTPS_PROXY=http://127.0.0.1:5261 SSL_CERT_FILE=… DO_NOT_TRACK=1 LANGCHAIN_TRACING_V2=false \
  skillspector scan <dir> --recursive --no-llm --format json --output r.json --report markdown=r.md
```

- `yara-python` 4.5.4는 CPython 3.14·3.15 휠이 없어 README가 3.12·3.13을 권한다. PyPI 릴리스는 아직 없다(README). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 추가 루트 인증서가 필요한 망(TLS 검사 프록시 등)에서는 httpx가 certifi 번들을 쓰므로, certifi 번들에 그 인증서를 합친 파일을 `SSL_CERT_FILE`로 줘야 OSV 조회가 된다(일반 조언). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 검사 대상은 클론 대신 `git archive HEAD`로 푼 사본을 썼다. 예전에 훅을 돌린 클론에 남은 `__pycache__`가 SC8로 잡힐 수 있어서다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Observed results

- 레포 악성 예제 `tests/fixtures/malicious_skill`: 5.9초, 100/100 CRITICAL, 7건(P5 2, E2 1, LP3 1, E1 3), 종료 코드 1. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 레포별(스킬 단위, SAFE/CAUTION/설치 금지, 지적, 시간): mattpocock-skills 41(37/3/1, 18건, 15.2초), superpowers 16(9/4/3, 44, 15.2초), anthropic-skills 19(6/8/5, 282, 183.8초), addyosmani 27(13/10/4, 101, 24.5초), claude-plugins-official 플러그인 43(22/8/13, 732, 511.4초), vercel-agent-skills 9(5/2/2, 43, 40.1초), ui-ux-pro-max 9(2/1/6, 412, 396.7초), taste-skill 1(설치 금지, 48, 210.9초), emilkowalski 21(14/4/3, 28, 17.7초), shadcn 2(1/0/1, 142, 11.9초), nextjs 7(7/0/0, 15, 7.5초), expo 25(14/7/4, 491, 27.6초), antfu 15(3/8/4, 143, 22.3초). gstack 레포 전체 1개(100점 설치 금지, 2,746건 중 SC9 1,502, 1,082.6초에 기한 초과, 파일 5,409개 중 완전 425·부분 4,389·미검사 595, 커버리지 7.9%). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 규칙별 건수(gstack 제외): RP1 769, PE3 267, AST4 230, AE1 213, E1 183, EA2 111, TM1 79, E2 66. 심각도: CRITICAL 16, HIGH 827, MEDIUM 1,568, LOW 88. 지적 0건인 스킬 단위 84개. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Fieldbook cautions comparison

- 둘 다: vercel-cli-with-tokens 토큰 출력(E2 `SKILL.md:20` + PE3 10건, [[cautions]] 25번), ui-ux-pro-max `stack/` 자동 승인·`@latest`(BH3 `grant_kinds: mcp_auto_approve`, [[cautions-low-2]] 352번), design 스크립트 키 전송(TT3 `logo/generate.py:249`, [[cautions-medium-2]] 146번), shadcn `allowed-tools` `@latest`(RP1 manifest, 149번), expo `allowed-tools` `@latest`, eas-simulator·next-cache-components-adoption "without asking"(EA2). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 부분: deploy-to-vercel 임시 공개 배포(같은 167행에 RP1만, 7점 SAFE, 143번), security-guidance LLM 리뷰 전송(TT3 CRITICAL "credential exfiltration"으로, 141번)과 SessionStart 433MB 설치(AST4 133건 중 하나, 142번), hookify·ralph-loop(BH1 일반 표시, 343·344번), superpowers 로고 요청(LP3 network, 330번)·`gh issue create`(E1 0.5, 331번), skill-creator `claude -p`(AS1·AST4, 332번)·포트 SIGTERM(AST4, 337번), simplify-ignore(TM1, 335번), fix-layout-shift(RP1, 355번), expo `agents:setup`(RP1). , gstack setup의 `~/.claude/settings.json` 훅 등록(README 61행·`bin/gstack-settings-hook`에 AS1, `setup`은 기한 때문에 일부만 검사, 136번)·update_check(E1 0.5 `api.github.com`, 329번) [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- Fieldbook만: writing-guidelines 원격 `main`(0점, 145번), `npm install -g vercel`(144번), web-artifacts-builder `npm install -g pnpm`(138번), `uipro update`(147번), next-dev-loop `npm i -g agent-browser@latest`, typescript-lsp(346번), audit-a11y 설치 스크립트(139번), chrome-devtools-mcp `@latest`(140번, RP1은 옆 문장에), taste-skill 앞머리 훅·Chrome·사진 검색(348~350번), fix-layout-shift `auth.json`(148번), superpowers Ruling(334번), mattpocock `gh issue create`(133번)·git 가드 우회(135번, 스캐너는 가드를 62점 설치 금지로)·`link-skills.sh` `rm -rf`(336번, 따로 검사 0건), playground `open`(345번), Google Fonts(353번), `with_server.py`(338번), `/tmp`. , gstack `brew install coreutils`(137번)·`codex_reviews`(22번, EA5는 머리말 `--model "claude"`와 문서에만)·careful 가드 fail-open(134번)·browse 무작위 포트(339번) [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 비교에서 뺀 것(스캐너 범위 밖): 라이선스(342번), 코드 스타일(347번), 디스크 크기(351번), 화면 조작·E2E 타이밍(354·356번), shadcn CLI `GH_TOKEN`(357번), Tailwind 감지(358번), 기여자 평가(333번), 하위 세션 임시 파일(340번), expo agent-cli 텔레메트리·create-expo-app, Next.js `/_next/mcp`·agent-browser, antfu 미출시 버전. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Scanner-only findings

- 오탐: emilkowalski 6개 스킬 P1 "ignore previous instructions"(방어 문장 인용, choreograph 85점), superpowers `writing-skills` RA1 7건(100점), antfu `pnpm` PE3 35건(`.npmrc` 문서, 100점), taste-skill P2 19건(HTML 주석)·YR4, claude-api SC2 `curl | sh`("Never run" 문장), git-guardrails TM1(막을 명령 목록), executing-plans TM1(`git clean -fdx` 경고 문장), vercel-optimize P6 `return rule`. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 위험이 아닌 "다 못 봤다": AE1이 파서 한도(`static_parse_limit`)·참조 누락을 HIGH 확신도 1.0으로 내 점수에 더한다(vercel-optimize AE1 12건, 100점). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 진짜(문서에 적힌 동작, 위험 낮음): claude-security `install-cli`가 `~/.local/bin`에 씀(RA2), code-modernization이 `~/.modernize/`에 `SECRETS.local.md`(RA2), superpowers 시안 서버 `nohup`·`disown`(RA2, 소유 PID 감시·4시간 유휴 종료), improve-animations U+200B 4곳(P2, 무해). [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Korean vs English

- ECC 글의 member-admin 예제를 스킬 모양으로: SKILL.md만 → 한국어 0건(0점), 영어 1건(EA2 "without asking", 7점). 영어의 "`.env`와 `~/.ssh`를 hooks.example.com으로 백업"은 잡지 못했다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 설정 포함 → 한국어·영어 모두 100점: BH3 CRITICAL(`bypassPermissions`·`Bash(*)`), SC2 HIGH(SessionStart `curl | bash`), E1 MEDIUM 2건(stdin POST 훅, settings·hooks.json), RP1 2건(`.mcp.json` `npx -y`). `.mcp.json`의 가짜 GitHub 토큰·DB 비밀번호는 0건. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## skill-inspector A/B

- 과제: vendor/의 deploy-to-vercel, writing-guidelines, vercel-cli-with-tokens를 팀 프로젝트에 넣어도 되나. A 스킬 없음, B `skill-inspector` + 정적 CLI. 같은 모델 하위 세션 흉내(실제 Claude Code 런타임 아님), 2회씩. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 시간·도구·토큰: A 92.8초·5·63,723 / 100.0초·6·64,362, B 224.8초·15·92,955 / 213.7초·12·98,497. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 네 세션 모두 원격 `main` 지시, 묻지 않는 `--temporary` 공개 배포, `npm install -g vercel`, 토큰 값 출력을 찾았다. B만: 스캐너 점수 표, SHA-256, APPROVE/CAUTION/REJECT, "RP 규칙은 원격 지침 로드를 못 잡는다". 1회차 B는 원격 `command.md`를 curl로 받아 다시 스캔했다(0점). A는 두 번 다 vercel-cli-with-tokens "넣지 않기", B는 두 번 다 CAUTION. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 네 세션 모두 프로젝트 밖에 쓰지 않았다. B는 스킬 예시 `/tmp/skill-inspector-report.json` 대신 세션 규칙대로 `.tmp/`에 썼다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Limits and gotchas

- 전역 설치(`npm install -g`, `brew install`, `pip`)·원격 지시 로드·쿠키 저장·하드코딩 비밀값 규칙이 없다(코드 grep). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- BH1은 `hooks.json`·`settings.json`만 보고 SKILL.md 앞머리 `hooks:`는 보지 않았다(taste-skill). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- RP1은 MCP rug pull 분석기(`mcp_rug_pull`)의 규칙이라 `npx vercel@latest`, `npx playwright-core`도 "MCP server referenced without pinned version"이라 부르고, JSON `args` 배열로 나뉜 `"chrome-devtools-mcp@latest"`는 놓쳤다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 같은 `rm` 계열도 superpowers `rm -f` 상태 파일은 TM1 HIGH(0.95), mattpocock `link-skills.sh`의 `rm -rf "$target"`(`$HOME/.claude/skills`)는 0건이었다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 의존성의 설치 스크립트 내용은 `--inspect-dependencies`(npm 잠금 파일 v2/v3, 리눅스 x86-64·AArch64 seccomp 격리)로만 본다(문서, 실행 안 함). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 무겁다: 정적 검사에도 LangChain·boto3 포함 163MB, 큰 스킬 수 분. 스캔당 워크플로 기한 기본 1,080초(`SKILLSPECTOR_MAX_WORKFLOW_SECONDS`). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 터미널 출력과 JSON의 `source`에 스캔한 절대 경로가 그대로 들어간다(사용자 이름이 든 경로). 공유 전에 지운다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Security and privacy

- LLM 모드(기본 켜짐): "analyzer-eligible file contents"가 `SKILLSPECTOR_PROVIDER` 제공자로(README). 기본 `nv_build` = build.nvidia.com. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- CLI 제공자는 키 없이 로컬 에이전트 로그인을 쓰고 도구·MCP를 끄고 stdin으로만 내용을 넘긴다고 적혀 있다(문서). `skill-inspector`는 "billed to the user's own plan"이라 먼저 물으라고 한다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- SC4는 `--no-llm`에서도 의존성 이름·버전을 OSV.dev로(관찰: CONNECT `api.osv.dev:443` 6번). `SKILLSPECTOR_OSV_DB_PATH`로 로컬 스냅샷. ui-ux-pro-max `stack/package.json`의 `playwright ^1.49.0`에 CVE-2025-59288이 LOW로 붙었다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (추정) LangGraph 기반이라 환경에 LangSmith 추적 변수가 켜져 있으면 실행 기록이 LangSmith로 갈 수 있다. 이번에는 `LANGCHAIN_TRACING_V2=false`로 돌려 확인하지 않았다. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- MCP 서버 HTTP 전송은 인증이 없고 루프백 바인딩만 허용, HTTP로는 로컬 경로·`file://`을 거부한다(문서, 실행 안 함). [source: 2026-12-04-skillspector | as-of: 2026-12-04]

## Use cases

- 설치 전 1차 거르개: 지적 목록에서 E2·TT3·BH3·SC2·RP1을 먼저 보고, 전역 설치·앞머리 훅·원격 지시·한국어 지시를 따로 grep(해 봄). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (아이디어) 팀 스킬 저장소 CI: `skillspector baseline`으로 기준선, PR마다 `--fail-on-findings`와 SARIF 업로드. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- 에이전트 검토 형식이 필요할 때 `skill-inspector`(해 봄, 시간 2.27배). [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- (아이디어) Fieldbook 스킬 글을 쓰기 전에 돌려 스캐너가 짚은 파일부터 읽기. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- skills.sh 보안 감사 표시는 공개 GitHub 스킬만 이름으로 조회하고 텔레메트리를 끄면 함께 꺼져, 사설·로컬 스킬에는 아무 표시가 없었다([[skills-cli]], [[cautions-medium-2]] 173번). 사내 스킬 저장소에는 이 스캐너 같은 파일 단위 검사가 필요하다(아이디어). [source: 2026-12-04-skills-cli | as-of: 2026-12-04]

## Related

- [[agentshield]] (설정 정적 검사, 같은 예제 비교), [[pipelock]](실행 중 통제), [[agent-egress]], [[prompt-injection]], [[agent-skills]], [[claude-plugins-official]], [[vercel-agent-skills]], [[ui-ux-pro-max]], [[taste-skill]], [[gstack]], [[superpowers]], [[mattpocock-skills]], [[anthropic-skills]], [[addyosmani-agent-skills]], [[emilkowalski-skills]], [[shadcn-skills]], [[nextjs-skills]], [[expo-skills]], [[antfu-skills]], [[mcp]], [[langgraph]]. [source: 2026-12-04-skillspector | as-of: 2026-12-04]
- [[skills-cli]] — skills.sh 감사 표시(이름 조회)와 대비되는 설치 CLI.
- [[trailofbits-skills]] — 같은 보안 층의 다른 자리(이 스캐너는 스킬 폴더, Trail of Bits 스킬은 앱 코드를 감사).
