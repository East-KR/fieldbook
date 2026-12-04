---
name: expo-skills
description: expo/skills. Expo 팀의 공식 에이전트 스킬 25개(expo 플러그인 23 + expo-experiments 2; expo-* 프레임워크 16, eas-* 유료 서비스 7, 실험 2)와 그 뒤의 @expo/agent-cli, 플러그인이 붙이는 Expo MCP 서버. SDK 58 앱에서 스킬 있음/없음으로 돌린 주문 목록·취소 확인 A/B(웹 동작 확인), SDK 57→58 업그레이드 세션, agent-cli 텔레메트리·문서 받기·`@latest` 호출, create-expo-app이 쓰는 `.claude/settings.json`, 스킬이 최신 SDK를 못 따라간 곳(`unstable-native-tabs`), Callstack 스킬과의 차이를 볼 때 읽는다.
aliases: ["expo/skills", "Expo skills", "Expo 공식 스킬", "Expo Skills", "expo plugin", "expo@claude-plugins-official", "expo@openai-curated", "expo-experiments", "expo-overview", "expo-router skill", "expo-upgrade", "expo-ui", "expo-native-ui", "expo-project-structure", "expo-animation", "expo-design-system", "expo-data-fetching", "expo-dom", "expo-web-to-native", "expo-module", "expo-brownfield", "expo-dev-client", "expo-examples", "expo-app-clip", "eas-app-stores", "eas-hosting", "eas-workflows", "eas-observe", "eas-update", "eas-update-insights", "eas-simulator", "expo-mascot", "expo-migrate-module", "@expo/agent-cli", "agent-cli", "expo-agent-cli", "Expo MCP", "mcp.expo.dev", "create-expo-app", "callstackincubator/agent-skills", "Callstack agent skills"]
metadata:
  type: agent-skill
  repo: expo/skills
  homepage: https://docs.expo.dev/skills/
  license: MIT
  tags: [AI×FE, 에이전트 스킬, 플러그인, MCP, React Native]
  status: partly-tried
  last_verified: 2026-12-04
  sources: [2026-12-04-expo-skills]
  goals: [framework-skills]
  use_when: "Expo(SDK 58)로 iOS·Android 앱을 만들며 Expo 팀 권장 방식(네이티브 확인 창, 인라인 스타일, contentInsetAdjustmentBehavior, 스택 제목)을 에이전트 코드에 심거나, SDK 업그레이드를 agent-cli 절차(install·--fix·--check·export·doctor)로 맡길 때. 업그레이드 세션은 SDK 57→58을 기본 템플릿과 같은 상태로 올렸다(1회)."
  avoid_when: "기능 정확성이나 웹 동작을 높이려는 목적(스킬 없는 세션도 같은 기능·웹 동작을 냈다), 바꿔도 되는 범위를 적지 않은 기존 앱(요청 없던 탭을 지웠다), 최신 SDK 변화가 핵심인 작업(스킬이 SDK 58 native-tabs 경로를 모른다, 문서·템플릿 비교로 보완). 순수 React Native 앱의 성능·업그레이드는 Callstack 스킬 쪽."
  install_risk: medium
  cost: "skills CLI 설치 4.9초·1.2MB; 주문 화면 과제 423.5초·도구 48·146,834토큰 대 스킬 없음 416.0초·29·115,042토큰(1회); 업그레이드 460.4초·54·139,139토큰(1회); agent-cli 문서 11MB(HOME)"
  evidence: one-run
---

## Current picture

- Expo 팀 공식 스킬 25개(expo 플러그인 1.17.5에 23, expo-experiments 0.3.1에 2): `expo-*` 무료 프레임워크 16, `eas-*` 유료 EAS 7(본문 첫 줄 비용 안내), 실험 2. 라우터 스킬 `expo-overview`, 훅 없음, MIT, 별 4,290, 분석 커밋 `1223b9b`(2026-12-03). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬은 지식, 실행은 `@expo/agent-cli`(1.0.39, "Experimental")다: 본문이 `npx --yes @expo/agent-cli@latest`를 84번, `npx --yes eas-cli@latest`를 285번 부르고, 플러그인은 원격 MCP `https://mcp.expo.dev/mcp`(OAuth)를 붙인다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- A/B(SDK 58 템플릿, 주문 목록 + 취소 확인, 각 1회): 스킬 세션은 `expo-overview`부터 다섯 스킬을 읽고 Expo 권장 방식(네이티브 `Alert.alert` + 웹 `.web.tsx` `Modal`, 인라인 스타일, `borderCurve`, `process.env.EXPO_OS`, `contentInsetAdjustmentBehavior`, `Stack.Title`)으로 썼다. 스킬 없는 세션도 공용 `Modal`로 같은 기능을 냈고, 웹 headless 시나리오(닫기·주문 취소·포커스·Esc)는 둘 다 통과했다. 스킬 세션은 요청 없던 탭을 지웠다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 비용: 423.5초·도구 48·146,834토큰 대 416.0초·29·115,042토큰. 웹 `Alert.alert` no-op 함정은 두 세션 모두 `node_modules`를 읽고 스스로 찾았다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 업그레이드(SDK 57 → 58, 1회): agent-cli 절차를 밟고 npm `ERESOLVE`를 lockfile 재생성으로 풀어 기본 템플릿과 같은 상태(의존성, `native-tabs` 경로, `'unspecified'` 비교 3곳)에 닿았고 템플릿에 남은 타입 에러 하나도 고쳤다. 바뀐 코드의 근거는 스킬이 아니라 공식 문서와 템플릿 diff였다(`expo-upgrade`에 SDK 58 내용 없음). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬이 SDK 58보다 늦다: 다섯 파일이 `@deprecated`된 `expo-router/unstable-native-tabs`를 쓰고, `expo-native-ui`(인라인 스타일)와 `expo-project-structure`(`StyleSheet.create`)가 엇갈린다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 가장 중요한 주의점: agent-cli 텔레메트리 기본 켜짐(`EXPO_NO_TELEMETRY=1`로 끔), 버전 고정 없는 `@latest` 실행과 여섯 스킬의 `allowed-tools` 미리 허용, `create-expo-app`이 `~/.claude`가 있으면 `.claude/settings.json`에 Expo 플러그인을 켬. 모든 실행은 같은 모델 하위 세션 흉내다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

다른 섹션: Verdict, What it is, Skills, Agent CLI, create-expo-app, MCP server, How to run, Same-task A/B, Upgrade run, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) Expo 앱에서 "Expo 팀이 권하는 방식"으로 코드를 쓰게 하는 데 맞다: 같은 주문 목록 과제에서 스킬 세션은 `expo-overview` → 다섯 스킬(50,365바이트)을 읽고 인라인 스타일·`borderCurve`·`boxShadow`·`process.env.EXPO_OS`·`contentInsetAdjustmentBehavior`·`Stack.Title`·네이티브 `Alert.alert`를 코드에 옮겼다. 스킬 없는 세션도 옛 API·새 의존성 없이 같은 기능을 냈고 웹 동작은 둘 다 통과했다(1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (판정) 웹 함정(`react-native-web`의 `Alert.alert`가 no-op)을 피하는 데는 스킬이 기여하지 않았다: 두 세션 모두 `node_modules`의 구현을 읽고 스스로 찾았다. 웹이 주 대상인 앱의 근거로 쓰기는 약하다(1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (판정) 기존 앱에 쓸 때는 범위를 적어 줘야 한다: 스킬 세션은 요청하지 않은 Explore 탭과 탭 막대를 지우고 스택 하나로 바꿨다(`expo-router` "Always remove old route files" 쪽을 따름, 1회). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (판정) 최신 SDK 정보는 스킬보다 agent-cli 문서가 앞선다: expo-router 58.0.34가 `unstable-native-tabs`를 `@deprecated`로 표시했는데 스킬 다섯 파일이 아직 옛 경로를 쓰고, `docs:search`가 받는 SDK 58 문서는 새 경로를 쓴다. 스킬끼리 스타일 규칙도 엇갈린다(`StyleSheet.create` 대 인라인). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (판정) install_risk medium: 스킬 자체는 텍스트지만 본문이 버전 고정 없이 `@expo/agent-cli@latest`·`eas-cli@latest`를 부르고(여섯 스킬은 `allowed-tools`로 미리 허용), agent-cli는 기본으로 사용 기록 텔레메트리를 보내며 `docs:search`는 `~/.expo`에 11MB를 받는다. `EXPO_NO_TELEMETRY=1`로 끄고 skills CLI로 프로젝트 범위에 깐다. 묻지 않는 전역 설치·비밀값 출력은 보지 못했다. 주의점은 [[cautions-medium-2]] 155번(`@latest` 실행과 `allowed-tools` 미리 허용)·156번(agent-cli 텔레메트리와 홈의 문서 11MB)·157번(`eas-simulator`가 다시 묻지 않고 여는 과금 세션)과 [[cautions-low-2]] 369번(`create-expo-app`의 `.claude/settings.json`)·370번(`agents:setup`). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (판정) 비용: 스킬 세션 423.5초·도구 48·146,834토큰 대 스킬 없음 416.0초·29·115,042(1회). 시간은 같고 도구 호출 +66%, 토큰 +28%. [[shadcn-skills]]처럼 "지금 버전을 읽게 하는" 프레임워크 스킬 계열이고, [[vercel-agent-skills]]의 React Native 규칙은 Expo SDK·EAS를 다루지 않는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## What it is

- README: "Official AI agent skills from the Expo team for building, deploying, upgrading, and debugging Expo apps." 문서·Expo CLI·EAS CLI가 "source of truth"이고 스킬은 그것을 적용하게 돕는다고 적는다. MIT, 별 4,290, 분석 커밋 `1223b9b`(2026-12-03). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 플러그인 두 개: `plugins/expo`(1.17.5, 스킬 23)와 `plugins/expo-experiments`(0.3.1, 스킬 2). 매니페스트는 Agent Plugins 표준 `plugin.json`, Claude Code `.claude-plugin/plugin.json`, Antigravity `.antigravity-plugin/plugin.json` 세 벌, MCP 설정도 `.mcp.json`·`mcp.json`·`mcp_config.json` 세 벌이 모두 `https://mcp.expo.dev/mcp`를 가리킨다. 훅은 없다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 이름 규칙: `expo-*`는 무료 오픈소스 프레임워크 스킬(16), `eas-*`는 유료 EAS 서비스 스킬(7, 본문 첫 줄에 "EAS service - costs apply" 같은 비용 안내), 실험 2(`expo-mascot`, `expo-migrate-module`). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 설치 권장: Claude Code는 `claude plugin install expo@claude-plugins-official`, Codex는 `codex plugin add expo@openai-curated`, 그 밖의 에이전트는 `npx skills@latest add expo/skills --skill '*'`. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- skills.sh는 2026-12-04에 "48 skills 1.3M total installs"로 보여 준다. 레포에서 사라진 옛 이름(`building-native-ui`, `upgrading-expo`, `expo-tailwind-setup`, `expo-deployment`)도 함께 센다. 현재 이름 중 가장 많은 것은 `expo-dev-client` 80.7K. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Skills

- SKILL.md 25개 합계 265,979바이트, 참고 문서 78개, 스크립트 3개(`eas-workflows/scripts/fetch.js` URL 캐시 받기, `eas-app-stores/scripts/status-summary.cjs`, `expo-ui/scripts/list-components.js` 설치된 `@expo/ui` 컴포넌트 이름 뽑기). 스킬마다 Codex용 `agents/openai.yaml`. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `expo-overview`는 라우터다: "Load first when the request mentions Expo", "Do not guess the skill from project files alone", 목표별 스킬 지도와 공통 규칙(agent-cli로 명령 실행, SDK 버전 확인, 버전 고정 문서 URL, 패키지는 `agent-cli install`, `agents:setup` 권하기). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `expo-overview`의 "Component selection rule": UI 컴포넌트가 필요하면 `expo-ui`(`@expo/ui`)를 먼저 보라. `expo-design-system/references/native-slop.md`는 "The Web Modal"(맞춤 가운데 대화상자)과 "alert() Confirmation"을 포함한 20개 안티패턴을 적고, 중대한 확인에는 네이티브 alert를 쓰라고 한다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `expo-animation`은 Emil Kowalski의 `animate-expo`를 `scripts/sync-animate-expo.ts`로 옮긴 사본이다(LICENSE도 그쪽). 2026-12-04에 두 사본은 첫 응답 문구·스프링 규칙 문장·`cubicBezier` 예시 등이 달랐다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 25개 모두 끝에 같은 "Submitting Feedback" 블록: 오류를 알리고, 사용자가 동의할 때만 agent-cli `feedback`으로 보고한다(보고에 프로젝트·환경 정보가 붙는다). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `allowed-tools`가 있는 스킬 여섯(`expo-ui`, `eas-update`, `eas-update-insights`, `eas-workflows`, `eas-simulator`, `expo-examples`)이 모두 `Bash(npx --yes @expo/agent-cli@latest *)`를 넣는다. `eas-simulator`는 `xcodebuild*`, `pod*`, `ffmpeg*`, `npx *agent-device@*`도 넣는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Agent CLI

- 스킬 본문이 `npx --yes @expo/agent-cli@latest`를 26개 파일에서 84번, `npx --yes eas-cli@latest`를 285번 부른다. 버전 고정은 없다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `@expo/agent-cli` 1.0.39(MIT, 2026-12-03 배포, 레포 `expo/expo-agent-cli`, 7.8MB 번들 62개 파일, "Experimental"): `expo`·`eas-cli`·`expo-doctor`를 하위 프로세스로 부르고 결과를 정리한다. 명령 `status`, `dev`, `navigate`, `smoke`, `runtime:*`, `install`, `doctor`, `docs:sync`/`docs:search`, `agents:setup`, `skills:*`, `feedback`, `deploy`. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 가짜 HOME에서 `status`는 SDK·CNG·Expo Go 호환·로그인 여부·다음 명령을 한 화면에 냈고, `doctor`는 `Checks 20/20 passed`(2.6초). `docs:search`는 처음에 `https://docs.expo.dev/static/agents/docs-shared.jsonl.gz`와 `docs-v58.0.0.jsonl.gz`를 받아 `~/.expo/agent-cli/docs`에 794개 파일 11MB를 풀었다(2.3초). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 텔레메트리: README에 따르면 명령 이름, CLI·시스템 버전, 익명 설치 ID, 해시된 사용자 ID, 에이전트·샌드박스 정보를 보내고 인자·내용·출력은 보내지 않는다. 번들의 주소는 `https://cdp.expo.dev/v1/batch`. `EXPO_NO_TELEMETRY=1`, `EXPO_OFFLINE=1`, `DO_NOT_TRACK=1`로 끈다. `feedback`도 이 변수가 있으면 보내지 않는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `agents:setup`(실행 안 함, `--help`): 기본은 사용자 HOME에 플러그인·스킬 설치(Claude Code는 `expo@claude-plugins-official`), 프로젝트 `AGENTS.md`에 관리 블록, `CLAUDE.md`에 `@AGENTS.md`, SDK 문서 받기. `--project`, `--no-plugins`, `--no-agents-md`, `--no-docs`로 줄인다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## create-expo-app

- `create-expo-app@5.0.0`(create-expo 5.1.10) 기본 템플릿은 `AGENTS.md`를 넣는다. 첫 절 "Expo has changed — do not trust your training data", 버전 고정 문서 URL, `npx expo install`만 쓰기. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- HOME에 `~/.claude`나 `~/.claude.json`이 있으면 `.claude/settings.json`에 `{"enabledPlugins": {"expo@claude-plugins-official": true}}`를 쓴다(`isClaudeCodeInstalled()`, 빈 `.claude`를 둔 가짜 HOME으로 재현). `--no-agents-md`로 둘 다 끈다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## MCP server

- (문서 기준) `https://mcp.expo.dev/mcp`, Streamable HTTP, OAuth로 Expo 계정 연결. 도구: `read_documentation`, `search_documentation`(유료 플랜), `build_*`, `workflow_*`, `simulator_*`, `automation_*`, `observe_*`, `testflight_*`, `appstore_*`, `playstore_*`. 로컬 도구는 `expo-mcp` 개발 패키지와 `EXPO_UNSTABLE_MCP_SERVER=1 npx expo start`. 계정이 필요해 붙이지 않았다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## How to run

- 앱: `EXPO_NO_TELEMETRY=1 npx create-expo-app@5.0.0 app58 --template default@sdk-58 --no-install` → `npm install --ignore-scripts`(567개, 19.9초, 535MB; 설치 스크립트는 테스트 패키지 하나뿐) → `npx expo export --platform web`(6.78초). 모두 `env -i`와 가짜 HOME으로 돌렸다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬: `npx -y skills@1.9.1 add expo/skills --agent claude-code --skill '*' -y` → 4.9초, `.claude/skills/` 25개(파일 134개, 1.2MB)와 `skills-lock.json`. 이 경로로는 플러그인의 MCP 설정이 따라오지 않는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- agent-cli: `EXPO_NO_TELEMETRY=1 npx --yes @expo/agent-cli@1.0.39 status`, `doctor`, `docs:search --regex "expo-router/(unstable-)?native-tabs"`(가짜 HOME). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `expo serve`는 모든 인터페이스(`*:5261`)에 열려서, 확인은 `expo-server`의 http 어댑터로 127.0.0.1에만 묶은 작은 서버(`work/expo-skills/scripts/serve.cjs`)로 했다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Same-task A/B

- 과제(각 1회, 같은 모델 Claude Opus 5.5 하위 세션 흉내): "Expo Router로 주문 목록 화면을 만들어 주세요 … '취소'를 누르면 바로 취소하지 말고 확인 창을 띄워 … iOS·Android 앱이 주 대상이지만 웹에서도 같은 기능이 동작해야 해요." SDK 58 기본 템플릿 복사본 두 벌, B에만 스킬 25개와 이름·설명 목록. 확인은 `tsc`와 `expo export --platform web`까지, 시뮬레이터·브라우저 금지. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 기준선도 맨손은 아니다: 템플릿 `AGENTS.md`가 버전 고정 문서와 `npx expo install`을 지시한다. 손대지 않은 템플릿의 `tsc --noEmit`은 에러 3개(CSS 타입 2, `app-tabs.web.tsx` 1). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- A(스킬 없음): 416.0초, 도구 29, 115,042토큰. `node_modules`의 `react-native-web` `Alert`(`static alert() {}`)·`Modal`과 expo-router를 읽고, 세 플랫폼 공용 `Modal` `ConfirmDialog`를 만들었다. 템플릿 탭 유지. +403/−72, 코드 357줄, 파일 4, 새 의존성 0. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- B(스킬 25개): 423.5초, 도구 48, 146,834토큰. `expo-overview` → `expo-router`·`expo-ui`·`expo-native-ui`·`expo-ui/references/universal.md`·`expo-project-structure`(50,365바이트)를 읽고 `list-components.js`와 `agent-cli --help`를 돌렸다. 확인 창은 네이티브 `Alert.alert` + 웹 `use-confirm-cancel-order.web.tsx`(`Modal`). 탭과 `explore.tsx`·`app-tabs*.tsx`를 지우고 `Stack` + `Stack.Title large`로 바꿨다(요청 밖). +405/−426, 코드 347줄, 파일 11, 새 의존성 0. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- B 코드의 스킬 흔적: 인라인 스타일(`StyleSheet.create` 0), `borderCurve` 3, `boxShadow` 1, `process.env.EXPO_OS` 2, `contentInsetAdjustmentBehavior="automatic"`, `selectable` 4, `tabular-nums` 3, 화면 본체를 `src/screens/orders/`에. A는 `StyleSheet.create` 2, `Platform.select`, `useSafeAreaInsets`. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 웹 headless(127.0.0.1, 1280·390px): 둘 다 취소 → 닫기(변화 없음), 취소 → 주문 취소(버튼 4 → 3, 취소 배지 +1), 열 때 포커스 '닫기', Tab 순환, Esc로 닫힘·포커스가 원래 버튼으로 돌아옴을 통과. 390px 폭은 A 391(템플릿 웹 탭 막대 391.8px, 손대지 않은 템플릿도 391), B 390. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 두 결과는 확인 창 제목("주문을 취소할까요?"), 버튼 이름, 취소 조건(결제완료만)까지 거의 같았다. 두 세션 모두 기기·브라우저로 눌러 보지 못했다고 밝히고 빌드된 서버 렌더러로 `/`를 HTML로 그려 확인했다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Upgrade run

- 과제: SDK 57 기본 템플릿 앱(스킬 25개)에 "이 앱을 최신 Expo SDK로 올려 주세요." C는 460.4초, 도구 54, 139,139토큰, `expo-overview`·`expo-upgrade` SKILL.md만 읽었다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- agent-cli로 `status`, `install expo@latest`, `install --fix --no-agent-skills -- --ignore-scripts`, `typecheck`, `export --platform web --clear`, `export --platform ios --platform android`, `install --check`를 돌렸고, 스킬의 `https://exp.host/--/api/v2/versions`로 베타 여부를 확인했다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `npx expo install --fix`는 npm 10.9.9에서 `ERESOLVE`(expo-router 58의 선택 peer `expo-symbols@58.0.5`)로 멈춘다(직접 재현). C는 lockfile 부분 삭제가 `react-native-worklets`·`expo-modules-core` 중복을 만든다는 걸 확인하고 lockfile을 새로 만들었다(+1,452/−1,711줄). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 코드 변경의 근거는 스킬이 아니라 WebFetch한 SDK 58 릴리스 노트·Router 이전 문서와 npm `expo-template-default` 57·58 diff였다. 결과: `expo-router/native-tabs` 경로, `'unspecified'` 비교 3곳(RN 0.88 `ColorSchemeName = "light" | "dark"`), 템플릿에도 남은 `app-tabs.web.tsx` ref 타입 에러까지 고침. `web.output: "static"`은 유지하고 이유를 적었다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 재확인: 의존성은 SDK 58 템플릿과 같고(`react-native-web` `~0.21.0`만 다름), `expo install --check` "Dependencies are up to date", agent-cli `doctor` `Checks 20/20 passed`, 웹 export 성공, `tsc` 에러 2(업그레이드 전부터 있던 CSS 타입). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `expo-upgrade`에는 "58"이 한 번도 나오지 않는다. 참고 문서는 SDK 53~56 변화, 본문은 SDK 57 Hermes 회귀 주의까지. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- C는 `ERESOLVE`를 조사하며 프로젝트 밖 `~/.npm/_logs/…-eresolve-report.txt`를 한 번 읽으려 했고 그 명령엔 HOME 접두어가 빠졌다(답장에서 스스로 밝힘, 이후 `--logs-dir`로 프로젝트 안). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Limits and gotchas

- 스킬이 SDK 58보다 늦다: expo-router 58.0.34의 `unstable-native-tabs`는 `@deprecated Use expo-router/native-tabs instead`인데 스킬 다섯 파일이 옛 경로를 쓰고, `expo-router/references/route-structure.md`는 SDK 54식 `import { NativeTabs, Icon, Label } from "expo-router/unstable-native-tabs"`를 쓴다. agent-cli가 받는 SDK 58 문서는 새 경로를 쓴다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 스킬끼리 엇갈림: `expo-native-ui` "Inline styles not StyleSheet.create", "CSS and Tailwind are not supported - use inline styles" 대 `expo-project-structure` "keep the `StyleSheet.create({ ... })` object at the bottom". SDK 58 템플릿은 `StyleSheet.create`(파일 9개)와 `global.css`·CSS 모듈을 쓴다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 웹 함정: `react-native-web` 0.21.4의 `Alert.alert`는 아무것도 하지 않는다. 스킬에는 이 경고가 없고(`expo-web-to-native/references/false-friends.md`는 `confirm()` 대신 `Alert.alert`를 권함), 두 세션 모두 `node_modules`에서 스스로 찾았다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- Callstack `upgrading-react-native/references/expo-sdk-upgrade.md`가 링크하는 `plugins/upgrading-expo/skills/upgrading-expo/SKILL.md`는 2026-03-13 플러그인 통합(#31) 뒤 404다. skills.sh도 옛 이름을 합쳐 "48 skills"로 센다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 흉내의 한계: 실제 Claude Code 런타임이 아니고 과제당 1회, 네이티브(iOS·Android) 동작은 확인하지 않았다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Security and privacy

- agent-cli 텔레메트리 기본 켜짐(`cdp.expo.dev/v1/batch`), `EXPO_NO_TELEMETRY=1`·`DO_NOT_TRACK=1`·`EXPO_OFFLINE=1`로 끔. `feedback`은 사용자 동의 뒤에만 보내라고 스킬이 적고, 보고에는 에이전트·샌드박스·환경·프로젝트 정보가 붙으며 로그인돼 있으면 계정과 연결된다(`--help`). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- 버전 고정 없는 실행: `npx --yes @expo/agent-cli@latest`(84번), `npx --yes eas-cli@latest`(285번), 여섯 스킬의 `allowed-tools`가 agent-cli를 미리 허용. agent-cli `install`은 `expo install` → npm이라 설치 스크립트를 막지 않는다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- HOME에 쓰는 것: `docs:search` 문서 11MB(`~/.expo/agent-cli/docs`), `expo install`의 `~/.expo/versions-cache`·`native-modules-cache`. `agents:setup`(실행 안 함)은 기본으로 HOME에 플러그인·스킬을 깐다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `create-expo-app`이 `~/.claude`를 감지하면 프로젝트 `.claude/settings.json`에 `expo@claude-plugins-official`을 켠다(`--no-agents-md`로 끔). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (문서 기준) `eas-simulator`는 클라우드 시뮬레이터 요청에 "start the session and do the requested work without asking again"; 세션은 EAS 사용량으로 과금된다. 최근 커밋(1223b9b)은 토큰 든 공개 미리보기 링크(`#token=…`)를 건네지 않게 고쳤다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Use cases

- Expo 앱 팀의 코딩 관례(스타일, 안전 영역, 플랫폼 분기, 스택 제목)를 에이전트에 심기: A/B에서 확인. 엇갈리는 스킬 줄은 팀이 `AGENTS.md`에 정해 둔다. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- SDK 업그레이드를 agent-cli 절차로 맡기기: SDK 57→58에서 템플릿과 같은 상태(1회). 요청에 "새·옛 기본 템플릿 비교"를 함께 적으면 스킬이 모르는 변화도 찾게 할 수 있다(추정). lockfile 재생성은 사람이 확인. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- `agent-cli docs:search`로 SDK 버전 고정 문서를 근거로 대기(계정 불필요). [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (아이디어) 웹 화면을 앱으로 옮길 때 `expo-web-to-native`와 `references/false-friends.md`를 출발점으로. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- (아이디어) EAS를 쓰는 팀이면 플러그인 + MCP로 빌드·업데이트 상태 묻기, 과금 동작 전에 `usage_budget_*` 확인. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]

## Related

- [[agent-skills]], [[mcp]], [[claude-code]], [[plugin-format]], [[agents-md]]: 스킬·플러그인·MCP·프로젝트 지침 일반. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- [[shadcn-skills]]: 같은 "스킬이 `@latest` CLI로 지금 상태를 읽게 하는" 계열. [[vercel-agent-skills]]: `vercel-react-native-skills`는 SDK·EAS를 다루지 않는다. [[emilkowalski-skills]]: `expo-animation`의 원본 `animate-expo`. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
- callstackincubator/agent-skills: React Native 일반(성능·React Navigation 7·업그레이드·brownfield) 스킬 9개, 실행 도구 없음, 위키 노드 없음. [source: 2026-12-04-expo-skills | as-of: 2026-12-04]
