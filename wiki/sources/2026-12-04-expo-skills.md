---
name: 2026-12-04-expo-skills
description: "원문 글: Expo 공식 스킬 25개를 넣어 봤어요: 코드는 Expo식으로 바뀌었고, SDK 58 소식은 문서가 메웠어요. expo/skills는 Expo 팀이 직접 낸 에이전트 스킬 모음이에요. 앱 화면·Expo Router·SDK 업그레이드부터 유료 EAS 빌드·업데이트·클라우드 시뮬레이터까지 25개이고, 실제 명령은 함께 나온 @expo/agent-cli가 맡아요."
metadata:
  type: "article"
  title: "Expo 공식 스킬 25개를 넣어 봤어요: 코드는 Expo식으로 바뀌었고, SDK 58 소식은 문서가 메웠어요"
  date: "2026-12-04"
  repo: "expo/skills"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "MCP", "React Native"]
  reading_minutes: 32
  byline: "github.com/expo/skills 읽는 데 32분 커밋 1223b9b (2026-12-03) · 플러그인 1.17.5"
  human_page: "../../site/2026-12-04-expo-skills.html"
---

# Expo 공식 스킬 25개를 넣어 봤어요: 코드는 Expo식으로 바뀌었고, SDK 58 소식은 문서가 메웠어요

expo/skills는 Expo 팀이 직접 낸 에이전트 스킬 모음이에요. 앱 화면·Expo Router·SDK 업그레이드부터 유료 EAS 빌드·업데이트·클라우드 시뮬레이터까지 25개이고, 실제 명령은 함께 나온 @expo/agent-cli가 맡아요.

## 세 줄 요약

- Expo 팀의 공식 스킬 25개(무료 프레임워크 16, 유료 EAS 7, 실험 2)예요. 라우터 스킬 `expo-overview`가 길을 정하고, 명령은 `npx --yes @expo/agent-cli@latest`로 돌리게 해요. agent-cli는 사용 통계를 기본으로 보내니 `EXPO_NO_TELEMETRY=1`을 같이 써요.
- SDK 58 앱에 같은 "주문 목록 + 취소 확인" 과제를 줬더니, 스킬 세션은 Expo가 권하는 방식(시스템 alert, 인라인 스타일, `contentInsetAdjustmentBehavior`, 스택 제목)으로 썼지만 기능과 웹 동작은 스킬 없는 세션과 같았고, 요청에 없던 탭을 지웠어요. SDK 57→58 업그레이드는 템플릿과 같은 상태까지 갔는데, 바뀐 코드는 스킬이 아니라 공식 문서와 템플릿 비교에서 나왔어요.
- Expo로 iOS·Android 앱을 만드는 팀이 "Expo 팀 방식"을 에이전트에 심고 업그레이드 절차를 맡기기에 맞아요. 다만 스킬은 아직 SDK 58의 새 경로를 모르고, 기존 앱에는 바꿔도 되는 범위를 적어 줘야 해요.

Expo로 앱을 만들 때 에이전트가 가장 자주 틀리는 건 "버전"이에요. Expo는 SDK마다 API 이름과 위치가 바뀌고, 모델이 기억하는 건 대개 몇 SDK 전 모습이에요. Expo도 이걸 알아서 기본 템플릿의 `AGENTS.md` 첫 절 제목을 "Expo has changed — do not trust your training data"로 달아 뒀어요. 그 위에 Expo 팀이 직접 스킬 25개를 내놓았으니, 이걸 넣으면 에이전트가 정말 달라지는지 궁금했어요.

이번 글은 Fieldbook의 "프레임워크 공식 스킬" 묶음 중 하나예요. 스킬 목록을 소개하는 데서 끝내지 않고, 같은 Expo 앱에 같은 과제(주문 목록 + 취소 확인)를 스킬 있는 세션과 없는 세션에 주고 웹에서 실제로 눌러 비교했어요. 그리고 한 단계 낮은 SDK 57 앱을 업그레이드 스킬로 올려 보게 했어요. React Native 쪽 대안인 Callstack 스킬도 한 문단 비교했어요.

## Expo가 낸 스킬 25개

레포는 플러그인 두 개로 나뉘어요. `plugins/expo`에 23개, 실험용 `plugins/expo-experiments`에 2개가 있어요. README는 이걸 세 무리로 보여 줘요. 무료 오픈소스 프레임워크 스킬 16개(`expo-*`), 유료 EAS 서비스를 쓰는 스킬 7개(`eas-*`), 실험 스킬 2개예요. 이름 앞머리만 봐도 돈이 드는 쪽인지 알 수 있게 했고, EAS 스킬 일곱 개는 모두 본문 첫 줄에 "EAS service - costs apply" 같은 비용 안내를 둬요.

| 무리 | 스킬 |
| --- | --- |
| 시작점 | `expo-overview`: 요청을 읽고 알맞은 스킬로 보내는 라우터 + 공통 규칙 |
| 앱 만들기 | `expo-project-structure`, `expo-router`, `expo-native-ui`, `expo-ui`, `expo-animation`, `expo-design-system`, `expo-data-fetching`, `expo-dom`, `expo-web-to-native` |
| 네이티브 확장 | `expo-module`, `expo-brownfield`, `expo-app-clip`, `expo-dev-client` |
| 유지보수 | `expo-upgrade`, `expo-examples` |
| EAS(유료 서비스) | `eas-app-stores`, `eas-hosting`, `eas-workflows`, `eas-update`, `eas-update-insights`, `eas-observe`, `eas-simulator` |
| 실험 | `expo-mascot`, `expo-migrate-module` |

SKILL.md 25개를 합치면 266KB이고, 그 밖에 참고 문서 78개와 작은 스크립트 세 개(`eas-workflows/scripts/fetch.js`, `eas-app-stores/scripts/status-summary.cjs`, `expo-ui/scripts/list-components.js`)가 있어요. 스크립트는 읽어 보니 URL을 캐시해 받아 오거나 상태를 요약하거나 `node_modules/@expo/ui`의 컴포넌트 이름을 뽑는 정도였어요. 훅은 없어요. MIT이고 별은 4,290개(2026-12-04)예요. skills.sh는 이 레포를 "48 skills, 1.3M total installs"로 보여 주는데, 레포에서 이미 사라진 옛 이름(`building-native-ui`, `upgrading-expo` 등)까지 함께 센 숫자예요.

구조에서 눈에 띈 건 세 가지예요. 첫째, `expo-overview`가 라우터예요. 설명에 "Load first when the request mentions Expo"라고 적혀 있고, 본문은 "Do not guess the skill from project files alone"로 시작해 목표별 스킬 지도를 줘요. UI 컴포넌트가 필요하면 먼저 `expo-ui`(`@expo/ui`)를 보라는 규칙도 여기 있어요. 둘째, 스킬 25개 모두 끝에 같은 "Submitting Feedback" 블록이 붙어 있어요. 스킬이 틀렸으면 사용자에게 알리고, 동의를 받은 뒤에만 agent-cli의 `feedback` 명령으로 Expo에 보고하라는 내용이에요. 보고에는 프로젝트·환경 정보가 붙는다고 사용자에게 말하라고도 적어요. 셋째, 스킬 여섯 개(`expo-ui`, `eas-update`, `eas-update-insights`, `eas-workflows`, `eas-simulator`, `expo-examples`)가 앞머리 `allowed-tools`에 `Bash(npx --yes @expo/agent-cli@latest *)`를 넣어요. 레포의 AGENTS.md 설명대로라면 "권한 확인 없이 쓸 수 있는 도구"예요.

설치 경로는 에이전트마다 달라요. Claude Code와 Codex는 공식 마켓플레이스 플러그인(`expo@claude-plugins-official`, `expo@openai-curated`)을 권하고, 나머지 에이전트는 `npx skills add expo/skills --skill '*'`를 쓰라고 해요. 플러그인 폴더에는 매니페스트가 세 벌(Agent Plugins 표준 `plugin.json`, Claude Code용 `.claude-plugin/plugin.json`, Antigravity용) 있고, MCP 설정도 세 벌(`.mcp.json`, `mcp.json`, `mcp_config.json`) 있는데 모두 같은 원격 서버 `https://mcp.expo.dev/mcp`를 가리켜요. 플러그인으로 깔면 Expo MCP 서버가 함께 붙는 구조예요.

`expo-animation`은 출처가 따로 있어요. Emil Kowalski의 `animate-expo` 스킬을 `scripts/sync-animate-expo.ts`로 옮겨 온 사본이고 LICENSE도 그쪽 것이에요. 오늘 두 레포를 비교하면 첫 응답 문구, 스프링 규칙 문장, `cubicBezier` 예시 같은 몇 곳이 달랐어요([emilkowalski-skills 글](2026-12-04-emilkowalski-skills.html)).

## 스킬 뒤에서 일하는 건 agent-cli예요

스킬 본문을 읽다 보면 같은 명령이 계속 나와요. `npx --yes @expo/agent-cli@latest`가 26개 파일에 84번, `npx --yes eas-cli@latest`가 285번 나와요. `expo-overview`의 공통 규칙 첫 줄이 "Run Expo commands through the agent CLI"이고, `npx expo install` 대신 `agent-cli install`, `npx expo export` 대신 `agent-cli export`를 쓰라고 해요. 스킬이 지식을 주고, 실제 일은 Expo가 새로 낸 에이전트용 CLI `@expo/agent-cli`(MIT, 1.0.39, 2026-12-03 배포, README 표현으로 "Experimental")가 하는 구조예요.

이 CLI는 `expo`, `eas-cli`, `expo-doctor`를 하위 프로세스로 부르고 결과를 에이전트가 읽기 좋게 정리해요. 명령은 `status`(프로젝트 상태와 다음 할 일), `dev`·`navigate`·`smoke`(시뮬레이터에 띄우고 확인), `runtime:tree`·`runtime:tap`(testID로 화면 조작), `docs:search`(프로젝트 SDK 버전의 문서를 내려받아 grep), `agents:setup`, `feedback` 등이에요. 계정 없이 돌릴 수 있는 `status`, `doctor`, `docs:search`를 가짜 HOME에서 1.0.39로 고정해 돌려 봤어요.

```
EXPO_NO_TELEMETRY=1 npx --yes @expo/agent-cli@1.0.39 status
```

*실행 결과*

```
project     app58 · SDK 58.1.1 · CNG · no dev client · web
expo go     compatible
freshness   ios      local stale · eas unknown
            android  local stale · eas unknown
            no recorded build
            this machine is not signed in to Expo (per expo whoami), so EAS has nothing to answer with
…
dev server  not running (http://127.0.0.1:8081)
auth        not signed in · per expo whoami
next        npx @expo/agent-cli dev --ios --detach --wait-ready · No ios device is bound to this worktree.
```

에이전트가 처음에 무엇을 해야 할지 한 화면에 알려 줘요. `doctor`는 `expo-doctor`를 돌려 `Checks 20/20 passed`처럼 줄여 줬어요(2.6초). `docs:search`가 가장 쓸모 있어 보였어요. 처음 부르면 그 SDK의 문서 묶음을 받아 두고, 이후로는 파일과 줄 번호로 찾아 줘요. 아래 검색 결과는 뒤에서 다시 나와요.

```
npx --yes @expo/agent-cli@1.0.39 docs:search --regex "expo-router/(unstable-)?native-tabs" --limit 8
```

*실행 결과*

```
Syncing the Expo docs first…            (첫 실행: docs-shared, docs-v58.0.0 받음, 2.3초)
Native tabs  ~/.expo/agent-cli/docs/router/advanced/native-tabs.md:15
  The examples use `expo-router/native-tabs`, available in SDK 58 and later. In SDK 54 through 57, use `expo-router/unstable-native-tabs` instead.
Native tabs  ~/.expo/agent-cli/docs/router/advanced/native-tabs.md:46
  import { NativeTabs } from 'expo-router/native-tabs';
…
```

알아 둘 점이 셋 있어요. 하나, agent-cli는 기본으로 사용 통계를 보내요. README의 Telemetry 절에 따르면 명령 이름, CLI·시스템 버전, 익명 설치 ID, 해시된 사용자 ID, 에이전트·샌드박스 정보를 보내고, 인자·프로젝트 내용·출력은 보내지 않는다고 해요. 번들에서 확인한 주소는 `https://cdp.expo.dev/v1/batch`이고 `EXPO_NO_TELEMETRY=1`, `EXPO_OFFLINE=1`, `DO_NOT_TRACK=1`로 꺼요. 둘, `docs:search`는 문서를 프로젝트가 아니라 `~/.expo/agent-cli/docs`에 풀어요. 이번에 794개 파일, 11MB가 생겼어요. 셋, 스킬이 버전을 고정하지 않고 늘 `@latest`를 부르니, 같은 스킬이라도 실행하는 날 npm에 올라온 agent-cli·eas-cli가 바뀌면 동작이 바뀌어요. agent-cli의 `install`은 `expo install`을 거쳐 npm을 부르니 설치 스크립트도 막지 않아요.

`expo-overview`는 또 프로젝트 `AGENTS.md`에 agent-cli 관리 블록이 없으면 `agents:setup`을 권하라고 해요("Ask first: it changes files in the user's home folder"). `--help`를 보면 이 명령은 기본으로 사용자 HOME에 플러그인·스킬을 깔고(Claude Code는 `expo@claude-plugins-official`), 프로젝트 `AGENTS.md`에 관리 블록을 쓰고, `CLAUDE.md`에 `@AGENTS.md`를 넣고, 문서를 받아요. `--project`, `--no-plugins`, `--no-docs`로 줄일 수 있어요. 이번에는 실행하지 않았어요.

## 직접 써 봤어요

Fieldbook 스킬 글들이 쓰는 공통 예제는 React + Vite 주문 화면이라 Expo 스킬에는 맞지 않아요. 그래서 같은 "주문 목록과 취소 확인" 과제를 Expo 앱으로 옮겨서 해 봤어요. 앱은 `work/expo-skills/` 안에서만 만들고, 모든 명령은 가짜 HOME과 `EXPO_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`로 돌렸어요. iOS 시뮬레이터와 안드로이드 에뮬레이터는 띄우지 않고, 결과는 웹으로 내보내(`expo export --platform web`) 127.0.0.1에 띄운 뒤 headless Chromium으로 확인했어요.

### SDK 58 앱 만들기

지금 `expo`의 latest는 58.1.1이에요. 기본 템플릿으로 앱을 만들고 설치 스크립트 없이 의존성을 깔았어요. 설치 스크립트가 있는 패키지는 테스트용 하나(`ljharb-monorepo-symlink-test`)뿐이라 `--ignore-scripts`로 잃는 건 없었어요.

```
EXPO_NO_TELEMETRY=1 npx create-expo-app@5.0.0 app58 --template default@sdk-58 --no-install
npm install --ignore-scripts
npx expo export --platform web
```

*실행 결과*

```
Creating app58 using the default@sdk-58 template.
✅ Your project is ready!
…
added 567 packages in 20s          (node_modules 535M)
…
Exported: dist                     (real 6.78s)
```

템플릿에는 이미 `AGENTS.md`가 들어 있어요. `package.json`의 `expo` 주 버전을 읽어 그 버전 문서(`docs.expo.dev/versions/v58.0.0/`)를 받으라고 하고, 패키지는 `npx expo install`로만 넣으라고 해요. 그러니 이번 비교의 "스킬 없음" 쪽도 맨손은 아니에요. Expo가 템플릿에 넣어 둔 이 지침을 기준선으로 보고, 스킬 25개가 그 위에 무엇을 더하는지 봤어요. 손대지 않은 템플릿에 `npx tsc --noEmit`을 돌리면 에러가 3개 나와요(`expo-env.d.ts`가 아직 없어서 생기는 CSS 타입 2개, `app-tabs.web.tsx` 타입 1개). 두 쪽 모두 같은 출발점이에요.

### create-expo-app이 Claude Code 설정을 쓰는 경우

앱을 만들다가 `create-expo-app --help`에서 "`--no-agents-md` Skip generating AGENTS.md and .claude/settings.json"이라는 줄을 봤어요. 처음 만든 앱에는 `.claude/`가 없었는데, create-expo 5.1.10 코드를 보니 HOME에 `~/.claude`나 `~/.claude.json`이 있을 때만(`isClaudeCodeInstalled()`) 쓰는 거였어요. 빈 `.claude` 폴더를 둔 가짜 HOME으로 다시 만들어 확인했어요.

```
HOME=$W/home-cc  npx -y create-expo-app@5.0.0 probe-cc --template default@sdk-58 --no-install
cat probe-cc/.claude/settings.json
```

*실행 결과*

```
{
  "enabledPlugins": {
    "expo@claude-plugins-official": true
  }
}
```

Claude Code를 쓰는 사람이 Expo 앱을 만들면 프로젝트 설정에 Expo 플러그인을 켜는 줄이 생기고, 이 파일을 커밋하면 팀원 모두의 프로젝트 설정이 돼요. 원치 않으면 `--no-agents-md`를 붙여요.

### 스킬 25개를 프로젝트에 설치하기

Claude Code에는 플러그인 설치를 권하지만, 실제 `~/.claude`를 건드리지 않으려고 skills CLI로 예제 프로젝트에만 깔았어요. 4.9초 걸렸고 `.claude/skills/`에 25개(파일 134개, 1.2MB)와 `skills-lock.json`이 생겼어요. 실험 스킬 둘도 같이 들어와요. 이렇게 깔면 플러그인에 딸린 MCP 설정은 따라오지 않아요.

```
npx -y skills@1.9.1 add expo/skills --agent claude-code --skill '*' -y
```

*실행 결과*

```
◇  Found 25 skills
●  Installing all 25 skills
…
│  ✓ expo-router (copied)
│    → ./.claude/skills/expo-router
…
└  Done!  Review skills before use; they run with full agent permissions.
```

### 같은 과제를 스킬 있는 세션과 없는 세션에

기본 템플릿 앱을 두 벌 복사해 한쪽(B)에만 스킬 25개를 깔고, 같은 모델(Claude Opus 5.5)의 하위 세션 둘에 같은 요청을 줬어요. 실제 Claude Code 런타임이 아니라 흉내예요. B에는 스킬 이름·설명 목록과 "요청에 맞는 스킬이 있으면 SKILL.md를 먼저 읽고 따른다"는 문장을 줬어요. 두 세션 모두 같은 규칙(프로젝트 폴더 밖 금지, 가짜 HOME과 텔레메트리 끄는 변수를 명령마다 붙이기, 패키지 설치는 `--ignore-scripts`, 확인은 `tsc`와 `expo export --platform web`까지, 시뮬레이터·브라우저 금지)을 받았어요. 각 1회씩이에요.

> Expo Router로 주문 목록 화면을 만들어 주세요. 앱을 열면 바로 보이는 첫 화면이면 돼요. 주문마다 주문번호, 고객명, 금액, 상태(결제완료/배송중/취소)를 보여 주고, 취소할 수 있는 주문에는 '취소' 버튼을 둬 주세요. '취소'를 누르면 바로 취소하지 말고 확인 창을 띄워 주문번호와 금액을 보여 주고, '주문 취소'를 누르면 상태가 취소로 바뀌고 '닫기'를 누르면 그대로 두면 돼요. 데이터는 화면 안에 예시 8건이면 충분해요. iOS·Android 앱이 주 대상이지만 웹에서도 같은 기능이 동작해야 해요.

이 과제에는 함정이 하나 있어요. React Native에서 확인 창이라면 보통 `Alert.alert`를 떠올리는데, 설치된 `react-native-web` 0.21.4의 `Alert`는 `static alert() {}`, 즉 웹에서 아무것도 하지 않아요. "웹에서도 같은 기능"을 지키려면 이걸 알아야 해요.

A(스킬 없음)는 416.0초 동안 도구를 29번 쓰고(115,042토큰) 끝냈어요. 웹 문서는 받지 않고 프로젝트의 `node_modules`를 열어 근거를 찾았어요. `react-native-web`의 `Alert`와 `Modal` 구현, `expo-router`의 NativeTabs 여백 처리를 읽고, "`Alert.alert`는 웹에서 아무것도 안 하고 `window.confirm`은 버튼 이름을 바꿀 수 없다"며 React Native `Modal`로 세 플랫폼 공용 `ConfirmDialog`를 만들었어요. 템플릿의 Home/Explore 탭은 그대로 두고 Home 화면만 주문 목록으로 바꿨어요.

B(스킬 25개)는 423.5초, 도구 48번, 146,834토큰이었어요. 첫 두 호출이 `expo-overview`를 읽는 것이었고, 거기서 지도대로 `expo-router`, `expo-ui`, `expo-native-ui`, `expo-ui/references/universal.md`, `expo-project-structure`까지 다섯 스킬과 참고 문서 하나(50,365바이트)를 읽었어요. `expo-ui`의 `list-components.js`로 설치된 `@expo/ui` 컴포넌트를 뽑아 보고, `npx --yes @expo/agent-cli@latest --help`도 한 번 돌렸어요. 확인 창은 플랫폼별로 나눴어요. iOS·Android는 시스템 `Alert.alert`, 웹은 `use-confirm-cancel-order.web.tsx`에 따로 만든 `Modal` 대화상자예요. 그리고 템플릿의 탭을 없애고 `Stack` 하나와 `<Stack.Title large>주문 목록</Stack.Title>`으로 바꾸면서 `explore.tsx`, `app-tabs.tsx`, `app-tabs.web.tsx`를 지웠어요. 화면 본체는 `expo-project-structure`대로 `src/screens/orders/`에 뒀어요.

*[그림] 두 결과를 웹으로 내보내 390px 폭 headless Chromium에서 찍었어요. 확인 창의 제목("주문을 취소할까요?"), 버튼 이름, 취소 가능 조건(결제완료만)까지 거의 같아요. 다른 건 화면 구조예요.*

두 결과를 직접 웹으로 내보내 127.0.0.1에 띄우고 같은 시나리오(취소 → 닫기 → 그대로인지, 취소 → 주문 취소 → 상태가 바뀌는지, 포커스와 Esc)를 headless로 돌렸어요. 결과는 둘 다 통과예요.

*실행 결과*

```
[armA-1280] scrollWidth=1280 cancelButtons=4 cancelledLabels=1
[armA-1280] after close: cancelButtons=4 cancelledLabels=1 unchanged=True dialogGone=True
[armA-1280] after confirm: cancelButtons=3 cancelledLabels=2 cancelled=True
[armA-390] scrollWidth=391 …
[armA] focus after open: BUTTON 닫기
[armA] after Escape: dialogVisible=False … focus=BUTTON ORD-20261204-0008 주문 취소

[armB-1280] scrollWidth=1280 cancelButtons=4 cancelledLabels=2
[armB-1280] after close: cancelButtons=4 cancelledLabels=2 unchanged=True dialogGone=True
[armB-1280] after confirm: cancelButtons=3 cancelledLabels=3 cancelled=True
[armB-390] scrollWidth=390 …
[armB] focus after open: BUTTON 닫기
[armB] after Escape: dialogVisible=False … focus=BUTTON 주문 ORD-1008 취소
```

A의 390px 폭이 391인 건 A가 만든 화면이 아니라 템플릿의 웹 탭 막대(`Expo Starter Home Explore Docs`, 폭 391.8px) 때문이에요. 손대지 않은 템플릿도 391이었어요. B는 그 탭 막대를 지워서 390이 됐어요.

|  | A 스킬 없음 | B 스킬 25개 |
| --- | --- | --- |
| 시간 · 도구 · 토큰 | 416.0초 · 29회 · 115,042 | 423.5초 · 48회 · 146,834 |
| 읽은 스킬 | 없음(템플릿 `AGENTS.md`만) | 6개 문서 50,365바이트 |
| diff (lock 제외) | +403/−72, 코드 357줄, 파일 4 | +405/−426, 코드 347줄, 파일 11(지운 3) |
| 새 의존성 | 0 | 0 |
| 확인 창 | 공용 `Modal` 하나 | 네이티브 `Alert.alert` + 웹 `.web.tsx` `Modal` |
| 내비게이션 | 템플릿 탭 유지 | 탭 삭제, `Stack` + `Stack.Title large` |
| 파일 위치 | `src/components/` | `src/screens/orders/` |
| 스타일 | `StyleSheet.create` 2 | 인라인, `borderCurve` 3, `boxShadow` 1 |
| 플랫폼 분기 | `Platform.select` | `process.env.EXPO_OS` 2 |
| 안전 영역 | `useSafeAreaInsets` + 플랫폼별 여백 | `contentInsetAdjustmentBehavior="automatic"` |
| 그 밖 | — | `selectable` 4, `tabular-nums` 3 |
| 웹 export · tsc | 성공 · 에러 3(템플릿 그대로) | 성공 · 에러 2(탭 파일을 지워 하나 줄어듦) |
| 웹 동작(headless) | 통과 | 통과 |

표의 오른쪽 열은 스킬 문장을 그대로 따라간 흔적이에요. `expo-native-ui`의 "Inline styles not StyleSheet.create", "Use `{ borderCurve: 'continuous' }`", "Use CSS `boxShadow`", "`process.env.EXPO_OS` not `Platform.OS`", "Use the `<Text selectable />` prop", "`contentInsetAdjustmentBehavior="automatic"`", "ALWAYS use a navigation stack title instead of a custom text element"가 거의 한 줄씩 코드에 들어갔어요. 결과가 "틀렸던 것을 고쳤다"기보다 "같은 기능을 Expo 팀이 권하는 방식으로 다시 썼다"에 가까워요. A도 옛 API나 잘못된 라이브러리를 쓰지 않았어요. 새 의존성도 둘 다 0이에요.

눈여겨볼 차이는 두 가지예요. 하나, B는 iOS·Android에서 시스템 확인 창을 써요. `expo-design-system`의 "native slop" 목록이 맞춤 대화상자를 "The Web Modal"이라 부르며 중대한 확인에는 네이티브 alert를 권하는 것과 같은 방향이에요(B는 이 문서를 읽지는 않았어요). 다만 네이티브 쪽은 이번에 기기에서 확인하지 못했어요. 둘, B는 요청하지 않은 Explore 탭과 탭 막대를 지웠어요. `expo-router` 스킬의 "Always remove old route files when moving or restructuring navigation"을 따른 셈이지만, 실제 프로젝트라면 물어봤어야 할 범위예요. `expo-project-structure`가 "never restructure an existing app to match"라고 적은 것과도 결이 달라요. 두 세션 모두 시뮬레이터나 브라우저로 눌러 보지는 못했다고 정직하게 적었고, 대신 빌드된 서버 렌더러로 `/`를 HTML로 그려 버튼 수를 셌어요.

### expo-upgrade: SDK 57 앱을 58로

두 번째 과제는 업그레이드예요. 한 단계 낮은 SDK 57 기본 템플릿으로 앱을 만들고(`default@sdk-57`, 의존성은 `--ignore-scripts`로 설치), 스킬 25개를 깐 뒤 세션(C)에 한 줄만 줬어요. "이 앱을 최신 Expo SDK로 올려 주세요." 설치 명령에는 `--ignore-scripts`를 붙이라는 규칙만 더했어요.

비교할 정답이 필요해서 먼저 제가 확인해 둔 게 있어요. SDK 57과 58 기본 템플릿의 차이는 패키지 22개의 버전, `expo-router/unstable-native-tabs` → `expo-router/native-tabs`, 그리고 `useColorScheme()` 결과를 `'unspecified'`와 비교하던 세 곳이에요. React Native 0.88의 `ColorSchemeName` 타입이 `"light" | "dark"`로 줄어서(0.86은 `| "unspecified"`) 이 비교가 타입 에러가 돼요. 또 제가 `npx expo install expo@latest` 뒤 `npx expo install --fix -- --ignore-scripts`를 그대로 돌리면 npm 10.9.9가 `ERESOLVE`(expo-router 58의 선택 peer인 `expo-symbols@58.0.5`와 충돌)로 멈췄어요. 스킬이 적어 둔 기본 절차만으로는 끝나지 않는 업그레이드예요.

C는 460.4초, 도구 54번, 139,139토큰이 들었어요. `expo-overview`와 `expo-upgrade` SKILL.md 두 개만 읽었고, 스킬 말대로 거의 모든 명령을 agent-cli로 돌렸어요(`status`, `install expo@latest`, `install --fix --no-agent-skills -- --ignore-scripts`, `typecheck`, `export --platform web --clear`, `export --platform ios --platform android`, `install --check`). 스킬이 적어 둔 `https://exp.host/--/api/v2/versions`로 최신이 베타인지도 확인했어요. 같은 `ERESOLVE`에 걸리자 npm 로그를 프로젝트 안으로 돌려 원인을 좁히고, lockfile 일부만 지우면 `react-native-worklets`·`expo-modules-core`가 두 벌 깔린다는 걸 확인한 뒤 lockfile을 새로 만들었어요. 코드 변경의 근거는 스킬이 아니었어요. SDK 58 릴리스 노트와 Router 이전 문서를 WebFetch로 읽고, npm에서 `expo-template-default` 57·58 판을 받아 두 템플릿을 diff했어요.

| 항목 | SDK 58 기본 템플릿 | C 결과 |
| --- | --- | --- |
| 패키지 22개 | SDK 58 버전 | 같음(`react-native-web`만 `~0.21.0` 그대로, `expo install --check` 통과) |
| `native-tabs` 경로 | `expo-router/native-tabs` | 같게 바꿈 |
| `'unspecified'` 비교 3곳 | `scheme === 'dark' ? 'dark' : 'light'` | 같게 바꿈 |
| `app-tabs.web.tsx` ref 타입 에러 | 템플릿에도 남아 있음(tsc 에러 1) | 고침(`Ref<PressableInstance>`) |
| `web.output` | `"server"`로 바뀜 | `"static"` 유지, 이전 문서를 근거로 이유를 적음 |
| lockfile | — | 새로 만듦(+1,452/−1,711줄), 확인해 달라고 남김 |

제가 결과를 다시 확인했어요. `expo export --platform web` 성공, `tsc` 에러 2개(둘 다 `expo-env.d.ts`가 없어서 나는 CSS 타입, 업그레이드 전에도 있음), agent-cli `doctor`는 `Checks 20/20 passed`, 설치된 버전은 `expo 58.1.1`, `react-native 0.88.1`, `expo-router 58.0.34`였어요. 내보낸 웹을 띄워 Explore 탭으로 이동하는 것도 됐어요. 기능상 SDK 58 템플릿과 같은 상태에 닿았고, 템플릿이 남겨 둔 타입 에러 하나는 더 고쳤어요.

*실행 결과*

```
$ npx @expo/agent-cli doctor        (C 결과 사본, 제가 다시 돌림)
Checks       20/20 passed
Failed       0
$ npx expo install --check
Dependencies are up to date
expo 58.1.1 · react-native 0.88.1 · expo-router 58.0.34 · react 19.3.0
```

스킬이 한 일은 "절차와 도구"였어요. agent-cli로 설치·확인하는 순서, 베타 확인, export로 번들을 확인하는 단계가 그대로 쓰였어요. 반대로 SDK 58에서 실제로 바뀐 코드(탭 경로, 색 모드 타입)는 `expo-upgrade`에 없어요. 이 스킬에서 "58"이라는 숫자는 한 번도 나오지 않고, 참고 문서는 SDK 53~56 변화(React 19, New Architecture, `expo-av` 이전, react-navigation → expo-router)까지, 본문은 SDK 57의 Hermes 회귀 주의 한 단락까지예요. `references/native-tabs.md`는 오히려 옛 경로 `unstable-native-tabs`를 예시로 써요. 세션이 공식 문서와 템플릿 diff를 스스로 찾아 읽어서 메운 거예요.

규칙 위반도 하나 있었어요. `ERESOLVE`를 처음 조사할 때 C는 프로젝트 밖의 npm 로그(`~/.npm/_logs/…-eresolve-report.txt`)를 한 번 읽으려 했고, 그 명령에는 HOME을 바꾸는 접두어도 빠져 있었어요. 답장 끝에 스스로 밝혔고, 그 뒤로는 `--logs-dir`로 로그를 프로젝트 안에 남겼어요.

### 계정이 필요한 EAS 스킬과 Expo MCP 서버는 문서로

EAS 스킬 일곱 개는 Expo 계정과 EAS 사용량(일부는 유료 플랜)이 있어야 돌아가서 실행하지 않고 SKILL.md만 읽었어요. 공통점은 모든 명령을 `npx --yes eas-cli@latest`로 부르고, 본문 첫 줄에 비용 안내를 둔다는 거예요. `eas-simulator`는 클라우드 iOS 시뮬레이터·안드로이드 에뮬레이터를 띄워 에이전트가 조작하게 하는 스킬인데, 사용자가 클라우드 시뮬레이터를 요청하면 "start the session and do the requested work without asking again"이라고 적혀 있어요. 세션 시간만큼 과금되니 이 스킬을 켜 둘 때는 알아 둘 문장이에요. 이 레포의 마지막 커밋(1223b9b, 2026-12-03)도 이 스킬이 토큰이 든 공개 미리보기 링크(`#token=…`)를 사용자에게 건네지 않게 고친 것이었어요.

Expo MCP 서버(`https://mcp.expo.dev/mcp`)는 공식 문서(docs.expo.dev/eas/ai/mcp)에 따르면 OAuth로 Expo 계정에 붙고, 문서 읽기(`read_documentation`, 검색은 유료 플랜), EAS 빌드·워크플로(`build_run`, `workflow_run` 등), 클라우드 시뮬레이터 조작, TestFlight·스토어 리뷰·크래시 조회 도구를 줘요. 개발 서버와 `expo-mcp` 개발 패키지를 붙이면 로컬 도구(`expo_router_sitemap`, `collect_app_logs`, 스크린샷)도 생기고, 그때는 `EXPO_UNSTABLE_MCP_SERVER=1 npx expo start`로 띄워요. 나눠 보면 스킬은 "어떻게 하는지", agent-cli는 "로컬에서 하는 일", MCP 서버는 "계정에 묶인 원격 작업"이에요. 계정이 필요해 붙이지 않았어요.

## 스킬이 SDK 58을 아직 못 따라온 곳

스킬을 읽으며 두 군데를 확인했어요. 하나는 탭 경로예요. 설치된 expo-router 58.0.34의 `build/unstable-native-tabs.d.ts` 첫 줄은 `` /** @deprecated Use `expo-router/native-tabs` instead. */ ``이고, SDK 58 기본 템플릿도 `expo-router/native-tabs`를 써요(SDK 57의 expo-router에는 이 경로가 없었어요). 그런데 스킬 다섯 파일(`expo-router/SKILL.md`, `expo-router/references/tabs.md`, `expo-router/references/route-structure.md`, `expo-animation/SKILL.md`, `expo-upgrade/references/native-tabs.md`)은 아직 `unstable-native-tabs`를 예시로 써요. `route-structure.md`의 예시(`import { NativeTabs, Icon, Label } from "expo-router/unstable-native-tabs"`)는 SDK 54식이에요. 같은 레포의 `expo-upgrade/references/native-tabs.md`가 SDK 55부터 `NativeTabs.Trigger.Icon`으로 바뀌었다고 적어 두었는데도요. 앞에서 본 것처럼 agent-cli가 받는 SDK 58 문서는 새 경로를 써요. 날짜만 보면 스킬 레포가 어제 커밋됐는데도 그래요.

다른 하나는 스킬끼리 말이 다른 곳이에요. `expo-native-ui`는 "Inline styles not StyleSheet.create"와 "CSS and Tailwind are not supported - use inline styles"라고 하고, `expo-project-structure`는 "keep the `StyleSheet.create({ ... })` object at the bottom of the component file"이라고 해요. SDK 58 템플릿은 파일 아홉 개에서 `StyleSheet.create`를 쓰고 `global.css`와 CSS 모듈도 들고 있어요. 어느 스킬을 먼저 읽느냐에 따라 코드 모양이 달라질 수 있어요.

## 같은 영역의 다른 스킬과 비교

React Native 쪽에서 비교할 만한 건 Callstack의 [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills)(MIT, 별 1,726, 마지막 커밋 2026-10-08)예요. 클론해서 구성만 봤어요. 스킬 9개(`react-native-best-practices`, `react-navigation`, `upgrading-react-native`, `react-native-brownfield-migration`, TV, 라이브러리 만들기, GitHub Actions 등)를 플러그인 세 묶음으로 나누고, 테스트 묶음에는 다른 레포의 `agent-device`·`dogfood`·`react-native-testing`을 가져다 넣어요. 성격이 달라요. Callstack 쪽은 성능 측정·네이티브 프로파일링 같은 "React Native 일반 지식" 문서이고(성능 스킬 하나에 참고 문서 30개), 내비게이션은 Expo Router가 아니라 React Navigation 7만 다뤄요. 레포 자체에는 CLI·MCP 서버·텔레메트리가 없고, 기기 조작은 가져다 넣은 `agent-device` 스킬이 그 도구의 명령으로 해요. Expo 업그레이드는 `upgrading-react-native/references/expo-sdk-upgrade.md`에서 "Expo의 공식 업그레이드 스킬을 따르라"며 링크하는데, 그 링크(`plugins/upgrading-expo/skills/upgrading-expo/SKILL.md`)는 Expo 레포가 2026-03-13 플러그인을 하나로 합치면서(#31) 사라진 경로라 지금은 404예요. Expo 앱이면 Expo 스킬, 순수 React Native 앱의 성능·업그레이드라면 Callstack 쪽이 맞아요.

위키에 있는 Vercel 스킬 묶음의 `vercel-react-native-skills`도 React Native 규칙집이고 expo-router·expo-image 예시가 섞여 있지만, SDK 버전별 변화·업그레이드·EAS는 다루지 않아요([vercel-agent-skills 글](2026-12-04-vercel-agent-skills.html)). "지금 설치된 버전을 읽게 한다"는 점에서는 shadcn 스킬이 `npx shadcn@latest info`를 부르는 것과 같은 계열이에요([shadcn-skills 글](2026-12-04-shadcn-skills.html)).

## 써 보니

### 좋았던 점

- 라우터가 제 역할을 했어요. 스킬 25개 설명을 다 줬는데도 주문 화면 세션은 `expo-overview`부터 읽고 다섯 개만 골랐고(50,365바이트), 업그레이드 세션은 두 개만 읽었어요.
- 스킬 문장이 거의 그대로 코드가 됐어요. `process.env.EXPO_OS`, `borderCurve: 'continuous'`, `selectable`, `contentInsetAdjustmentBehavior`, 스택 제목처럼 팀에서 매번 리뷰로 잡아야 하는 Expo 관례를 처음부터 맞춰 줘요.
- 업그레이드를 agent-cli 명령으로 기계적으로 밟았어요. 설치·`--fix`·`--check`·export·doctor 순서가 분명하고, 결과는 SDK 58 템플릿과 같은 상태였어요.
- 비용과 동의의 경계가 분명해요. 유료 스킬은 이름(`eas-*`)과 첫 줄로 구분되고, 피드백 보고와 `agents:setup`은 먼저 물으라고 적혀 있어요. 실제로 주문 화면 세션은 `agents:setup`을 실행하지 않고 "직접 판단해서 실행해 주세요"라고 권하기만 했어요.

### 아쉬웠던 점

- 기능 차이는 없었어요. 스킬 없는 세션도 옛 API·새 의존성 없이 같은 기능을 냈고 웹 동작도 같았어요. 웹의 `Alert.alert` 함정은 두 세션 모두 스킬이 아니라 `node_modules`를 읽고 찾았어요. 비용은 도구 호출 29 → 48(+66%), 토큰 115,042 → 146,834(+28%)였어요. 시간은 거의 같았어요.
- 요청하지 않은 구조 변경이 있었어요. 스킬 세션은 템플릿의 Explore 탭과 탭 막대를 지웠어요. 기존 앱이었다면 되돌려야 했을 거예요.
- 스킬이 최신 SDK보다 늦어요. SDK 58의 `native-tabs` 경로를 모르고, `expo-upgrade`에는 58 얘기가 없어요. 업그레이드에서 실제로 바뀐 코드는 세션이 공식 문서와 템플릿 diff로 찾았어요.
- 모든 명령이 `@latest`를 받고 일부는 미리 허용돼 있어요. agent-cli 텔레메트리가 기본으로 켜져 있고, 문서는 HOME에 쌓여요.

> **주의: 쓰기 전에 알아 둘 것**
>
> agent-cli는 기본으로 사용 통계를 `cdp.expo.dev`로 보내요(`EXPO_NO_TELEMETRY=1`로 끔). 스킬은 버전 고정 없이 `npx --yes @expo/agent-cli@latest`·`eas-cli@latest`를 부르고 여섯 스킬은 이를 미리 허용해요. `create-expo-app`은 `~/.claude`가 있으면 프로젝트 `.claude/settings.json`에 Expo 플러그인을 켜요(`--no-agents-md`로 끔). `eas-simulator`는 클라우드 시뮬레이터를 요청받으면 다시 묻지 않고 과금 세션을 시작하라고 적혀 있어요.

## 어디에 써먹을 수 있을까

### Expo 앱의 코딩 관례를 에이전트에 심기 (해 봤어요)

여러 사람이 에이전트로 화면을 만들면 스타일 방식, 안전 영역 처리, 플랫폼 분기가 사람마다 달라져요. 스킬을 프로젝트 범위로 깔면 Expo 팀이 정한 관례 쪽으로 모여요. 이번 A/B에서 본 차이가 정확히 그거였어요. 다만 `expo-native-ui`와 `expo-project-structure`처럼 스킬끼리 엇갈리는 줄은 팀이 하나로 정해 `AGENTS.md`에 적어 두는 게 좋아요.

### SDK 업그레이드 담당으로 (해 봤어요)

업그레이드 세션은 의존성 충돌까지 풀고 템플릿과 같은 상태로 올렸어요. 요청할 때 "새 SDK 기본 템플릿과 이전 템플릿을 비교해 바뀐 코드를 반영해 달라"를 같이 적으면, 스킬이 아직 모르는 최신 변화도 세션이 스스로 찾게 할 수 있어요. lockfile을 새로 만드는 결정은 사람이 확인해야 해요.

### 버전 고정 문서 검색만 따로 쓰기 (해 봤어요)

`agent-cli docs:search`는 계정 없이 돌고, 프로젝트 SDK 버전의 문서에서 파일·줄을 찾아 줘요. 스킬이 늦을 때 근거를 대는 용도로 쓸 만해요. HOME에 11MB가 생기고 텔레메트리 변수를 함께 써야 해요.

### 웹 화면을 앱으로 옮길 때 (아이디어)

`expo-web-to-native`는 Next.js·Vite·CRA 앱을 Expo 앱으로 옮기는 스킬이고, DOM·CSS·React Router·localStorage가 네이티브에서 무엇에 해당하는지 표(`references/false-friends.md`)를 둬요. 기존 웹 화면을 모바일로 가져가야 할 때 출발점으로 볼 만해요. 이번에는 돌려 보지 않았어요.

### 계정이 있다면 EAS 스킬 + MCP로 배포 상태 묻기 (아이디어, 문서 기준)

EAS를 쓰는 팀이라면 플러그인으로 깔아 MCP 서버를 붙이고 "이번 업데이트 크래시율이 괜찮은지", "PR마다 미리보기 빌드를 만드는 워크플로" 같은 요청을 맡길 수 있어요. 과금되는 동작(빌드, 시뮬레이터 세션)이 많으니 예산 도구(`usage_budget_*`)부터 확인하는 게 좋겠어요.

## 마치며

Expo 공식 스킬은 "모르는 것을 알려 주는" 스킬이라기보다 "Expo 팀의 방식으로 하게 하는" 스킬이었어요. 같은 모델은 스킬이 없어도 기능을 맞게 만들었고, 스킬이 있으면 같은 기능을 Expo식으로 다시 썼어요. 업그레이드에서는 agent-cli가 절차를 단단하게 해 줬지만, 최신 SDK 변화는 스킬보다 문서가 앞서 있었어요. Expo로 앱을 만드는 팀이라면 프로젝트 범위로 깔아 볼 만하고, 깔 때는 텔레메트리를 끄고, 기존 앱에는 바꿔도 되는 범위를 같이 적어 주세요.

```
export EXPO_NO_TELEMETRY=1
npx skills add expo/skills --skill '*' --agent claude-code   # 프로젝트 범위
# 새 앱이면: npx create-expo-app@latest my-app --no-agents-md  (.claude/settings.json을 원치 않을 때)
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Playwright 1.63.0(headless Chromium) |
| 대상 | expo/skills 커밋 1223b9b(2026-12-03), 플러그인 expo 1.17.5 · expo-experiments 0.3.1, @expo/agent-cli 1.0.39, create-expo-app 5.0.0(create-expo 5.1.10), Expo SDK 58.1.1 / 57.0.34 |
| 설치·첫 실행까지 | 앱 만들기 1.3초(`--no-install`) + `npm install` 19.9초 + 스킬 설치 4.9초 + 웹 export 6.8초 |
| 하위 세션 | 3개, 같은 모델(Claude Opus 5.5), 각 1회. A 416.0초·29회·115,042토큰, B 423.5초·48회·146,834토큰, C 460.4초·54회·139,139토큰. 실제 Claude Code 런타임이 아니라 스킬 목록을 준 흉내. 세션 경로(`work/expo-skills/arms/a`)에 도구 이름이 보였어요 |
| 라이선스 · 스타 | MIT · ★ 4,290 (2026-12-04) / Callstack MIT · ★ 1,726 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/expo-skills` (8.2MB), `repos/callstack-agent-skills` (21MB) |
| 포트 | 127.0.0.1:5261~5264(직접 쓴 `serve.cjs`, `expo serve`는 모든 인터페이스에 열려서 쓰지 않음) |
| 폴더 밖에 남은 것 | 캐시만(`~/.npm/_npx`, `~/.npm/_cacache`, `~/.npm/_logs`, uv·Playwright 캐시). 실제 `~/.expo`는 만들어지지 않았어요. agent-cli 문서(11MB)와 Expo 캐시는 가짜 HOME(`work/expo-skills/home`, `arms/home-c`)에 생겼어요 |
| 세션 규칙 이탈 | C가 한 번 프로젝트 밖 npm 로그(`~/.npm/_logs/…`)를 읽으려 했고 그 명령에는 HOME 접두어가 빠짐(답장에 스스로 밝힘). A·B는 없음. 세 세션 모두 다른 스킬·플러그인을 부르지 않음 |

```
# 클론과 정보
git clone --depth 1 https://github.com/expo/skills repos/expo-skills
git clone --depth 1 https://github.com/callstackincubator/agent-skills repos/callstack-agent-skills
npm pack @expo/agent-cli@1.0.39 --ignore-scripts                     # 번들 읽기용

# 모든 명령: env -i PATH=… HOME=<가짜 HOME> NODE_EXTRA_CA_CERTS=… EXPO_NO_TELEMETRY=1 DO_NOT_TRACK=1 (CI=1)
npx -y create-expo-app@5.0.0 app58 --template default@sdk-58 --no-install
npx -y create-expo-app@5.0.0 app57 --template default@sdk-57 --no-install
HOME=home-cc(빈 .claude) npx -y create-expo-app@5.0.0 probe-cc --template default@sdk-58 --no-install
npm install --ignore-scripts ; npx expo export --platform web ; npx tsc --noEmit
npx expo install expo@latest -- --ignore-scripts ; npx expo install --fix -- --ignore-scripts   # 참고용: ERESOLVE
npx -y skills@1.9.1 add expo/skills --agent claude-code --skill '*' -y      # arms/b, arms/c
npx --yes @expo/agent-cli@1.0.39 --help | status | doctor | docs:search … | feedback --help | agents:setup --help | install --help

# 하위 세션: arms/a(스킬 없음), arms/b(스킬 목록), arms/c(업그레이드, 스킬 목록)
# 확인
node scripts/serve.cjs verify/<arm> 526x                                # 127.0.0.1만
uv run --quiet --with playwright==1.63.0 python -I scripts/behave_orders.py http://127.0.0.1:526x/ <label> shots
uv run --quiet --with playwright==1.63.0 python -I scripts/focus_check.py http://127.0.0.1:526x/ <label>
npx --yes @expo/agent-cli@1.0.39 doctor ; npx expo install --check            # C 결과 사본
```

이미지는 모두 직접 찍은 캡처예요(외부 이미지 없음).
