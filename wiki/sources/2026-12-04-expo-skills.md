---
name: 2026-12-04-expo-skills
description: "원문 글: Expo 공식 스킬 25개, 기능보다 코딩 관례 통일에 효과. expo/skills는 Expo 팀이 배포한 공식 에이전트 스킬 25개 모음입니다. 앱 화면, Expo Router, SDK 업그레이드부터 유료 EAS 빌드와 업데이트, 클라우드 시뮬레이터까지 다루며 실제 명령 실행은 @expo/agent-cli가 맡습니다."
metadata:
  type: "article"
  title: "Expo 공식 스킬 25개, 기능보다 코딩 관례 통일에 효과"
  date: "2026-12-04"
  repo: "expo/skills"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "MCP", "React Native"]
  reading_minutes: 32
  byline: "github.com/expo/skills 읽는 데 32분 커밋 1223b9b (2026-12-03), 플러그인 1.17.5"
  human_page: "../../site/2026-12-04-expo-skills.html"
---

# Expo 공식 스킬 25개, 기능보다 코딩 관례 통일에 효과

expo/skills는 Expo 팀이 배포한 공식 에이전트 스킬 25개 모음입니다. 앱 화면, Expo Router, SDK 업그레이드부터 유료 EAS 빌드와 업데이트, 클라우드 시뮬레이터까지 다루며 실제 명령 실행은 @expo/agent-cli가 맡습니다.

## 요약

expo/skills는 Expo 팀이 공개한 공식 에이전트 스킬 25개 모음이며 실제 명령은 `@expo/agent-cli`가 실행합니다. SDK 58 앱에 동일 과제를 1회씩 맡겨 보니 기능 완성도는 스킬 없을 때와 같았고 코드를 Expo 권장 관례에 맞춰 작성한다는 점이 달랐습니다.

**판정: 코딩 관례 통일과 업그레이드 절차용으로 권장** Expo로 iOS와 Android 앱을 만드는 팀이 코딩 스타일을 통일하고 SDK 업그레이드 절차를 맡길 때 적합합니다. 다만 기능 정확도가 더 높아지지는 않았고 스킬 문서가 SDK 58 변경점을 아직 다 반영하지 못했습니다. 유료 EAS 스킬과 원격 MCP 서버는 계정이 필요해 문서로만 확인했습니다.

### 동작 흐름

1. **라우터 스킬 분기**: `expo-overview`가 요청을 분석해 목표에 맞는 하위 스킬로 안내합니다.
2. **공식 스킬 25개**: Expo 권장 코드 패턴과 절차를 담고 있으며 유료 `eas-*` 스킬은 첫 줄에 비용을 고지합니다.
3. **agent-cli 명령 실행**: `npx --yes @expo/agent-cli@latest`로 명령을 돌리고 에이전트 친화적인 요약 출력을 받습니다.
4. **원격 MCP 연동**: 문서 기준 플러그인 설치 시 `https://mcp.expo.dev/mcp`가 연결되어 EAS 빌드와 클라우드 시뮬레이터를 다룹니다.

### SDK 버전 학습 지연과 과금 구분을 겨냥한 구성

Expo는 SDK 판올림마다 API 이름과 경로가 바뀌어 모델의 이전 학습 데이터만 믿으면 구형 코드를 내놓기 쉽습니다. 기본 템플릿 `AGENTS.md` 첫 절에도 학습 데이터를 신뢰하지 말라는 경고가 들어 있습니다.

여기에 Expo 팀이 공식 스킬 25개를 배포해 실제 개선 폭을 검증했습니다. 스킬은 접두사만으로 무료 프레임워크용과 유료 EAS 서비스용이 구분됩니다.

- 16 개: 무료 프레임워크 스킬 `expo-*`
- 7 개: 유료 EAS 스킬 `eas-*`
- 2 개: 실험 스킬
- 266 KB: SKILL.md 25개 합산 크기

별도 훅은 없으며 라이선스는 MIT, 스타는 2026-12-04 기준 4,290개입니다.

### 작업 지침은 스킬이, 로컬 실행은 agent-cli가 담당

스킬 본문은 작업 방법만 알려 주고 실제 명령 실행은 에이전트용 CLI인 `@expo/agent-cli`에 맡깁니다. 확인한 버전은 2026-12-03 배포본 1.0.39이며 Experimental 상태입니다.

계정 없이 실행 가능한 `status`, `doctor`, `docs:search`를 가짜 HOME에서 시험했습니다. 프로젝트 SDK 버전 문서를 내려받아 파일과 줄 번호로 검색해 주는 `docs:search`가 특히 유용했습니다.

- 84 번: 26개 파일 내 `@expo/agent-cli@latest` 언급
- 285 번: `eas-cli@latest` 언급 횟수
- 20/20: 2.6초 만에 끝난 `doctor` 점검 통과
- 11 MB: `docs:search`가 HOME에 저장한 문서

```
npx --yes @expo/agent-cli@1.0.39 docs:search --regex "expo-router/(unstable-)?native-tabs" --limit 8
Native tabs  ~/.expo/agent-cli/docs/router/advanced/native-tabs.md:46
  import { NativeTabs } from 'expo-router/native-tabs';
```

agent-cli는 기본으로 사용 통계를 전송하므로 `EXPO_NO_TELEMETRY=1` 환경변수로 꺼야 합니다.

### 주문 목록과 취소 확인 화면 A/B 구현 비교

SDK 58 기본 템플릿 앱을 두 벌 복사해 B에만 스킬 25개를 깔고 동일 모델인 Claude Opus 5.5 하위 세션 두 개에 주문 목록과 취소 확인 화면을 각 1회씩 맡겼습니다.

설치된 `react-native-web` 0.21.4의 `Alert`는 빈 메서드인 `static alert() {}`라 웹에서 동작하지 않습니다. 두 세션 모두 스킬 문서가 아니라 `node_modules` 소스를 직접 읽고 이 함정을 피해 갔습니다.

*[그림] 390px 폭 headless Chromium에서 캡처한 결과입니다. 왼쪽 두 장은 탭 막대를 유지한 A, 오른쪽 두 장은 주문 목록 헤더만 남긴 B입니다.*

웹 번들을 127.0.0.1에 띄워 취소 후 닫기, 취소 후 확정, 포커스 이동과 Esc 동작을 headless 브라우저로 점검한 결과 두 세션 모두 통과했습니다.

### 기능 차이 없이 코드 스타일만 바뀌고 탭을 임의 삭제

B 세션은 `expo-overview`부터 읽고 문서 6개, 50,365바이트를 선별해 `expo-native-ui` 규칙을 코드에 그대로 반영했습니다. 다만 A 세션도 구형 API나 추가 패키지를 쓰지 않았으므로 오류 수정이 아니라 코딩 관례 적용 효과에 해당합니다.

**A 스킬 없음**

- 공용 `Modal` 확인 창 하나
- 템플릿 탭 유지 및 Home 화면만 교체
- `StyleSheet.create`, `Platform.select` 사용
- `useSafeAreaInsets`와 플랫폼별 여백

**B 스킬 25개**

- 네이티브 `Alert.alert` + 웹 전용 `Modal`
- 탭 삭제 후 `Stack` + `Stack.Title large`
- 인라인 스타일, `borderCurve`, `process.env.EXPO_OS`
- `contentInsetAdjustmentBehavior="automatic"`

- 29 → 48 회: A 대비 B 도구 호출 수, 1회 실험
- 115,042 → 146,834 토큰: A 대비 B 토큰 사용량, 1회 실험
- 416.0 → 423.5 초: A 대비 B 소요 시간, 1회 실험

B 세션은 요청하지 않은 Explore 탭과 탭 막대까지 삭제했습니다. 구형 라우트 정리 규칙을 따른 동작이지만 기존 프로젝트였다면 사전 확인이 필요한 범위입니다.

### SDK 57 앱의 58 업그레이드는 문서 비교로 완수

세 번째 세션 C에는 SDK 57 기본 템플릿 앱을 최신 SDK로 올려 달라는 한 줄만 전달했습니다. C는 `expo-overview`와 `expo-upgrade` 두 문서만 읽고 설치부터 검증까지 agent-cli 명령을 순서대로 밟았습니다.

1. **상태 및 버전 확인**: `status` 점검 후 최신 SDK의 베타 여부를 먼저 확인했습니다.
2. **의존성 충돌 발생**: `install expo@latest` 이후 `--fix` 단계에서 `ERESOLVE`로 중단되었습니다.
3. **충돌 원인 해결**: 프로젝트 내 npm 로그로 중복 설치 위험을 확인하고 lockfile을 새로 생성했습니다.
4. **번들 및 정합성 검증**: `typecheck`, web과 iOS 및 Android `export`, `install --check`를 모두 통과했습니다.

1회 실행에서 460.4초, 도구 54회, 139,139토큰으로 SDK 58 기본 템플릿 동등 상태에 도달했고 템플릿에 남아 있던 ref 타입 에러까지 수정했습니다. 다만 탭 경로와 색상 모드 타입 변경은 스킬에 없어 세션이 직접 공식 릴리스 노트와 템플릿 diff를 조회해 반영했습니다.

### SDK 58 최신 경로 누락과 스킬 간 스타일 지침 충돌

expo-router 58.0.34는 `unstable-native-tabs`를 deprecated 처리하고 `expo-router/native-tabs`를 정식 경로로 씁니다. 그러나 스킬 문서 다섯 개는 여전히 구형 경로를 예시로 들고 `expo-upgrade` 본문에는 58이라는 숫자가 한 번도 나오지 않습니다.

**스킬 저장소 커밋 1223b9b**

- 다섯 파일에서 `expo-router/unstable-native-tabs` 예시 사용
- `expo-upgrade` 참고 문서는 SDK 53~56 변경점까지만 수록

**agent-cli가 받은 SDK 58 문서**

- 정식 예시로 `expo-router/native-tabs` 안내
- SDK 54~57 환경에서만 `unstable-native-tabs` 사용 명시

`expo-native-ui`는 인라인 스타일을, `expo-project-structure`는 `StyleSheet.create`를 권장해 먼저 읽는 문서에 따라 스타일 방식이 달라질 수 있습니다.

### 검증 결과

**된 것**

- 라우터 스킬이 25개 중 작업에 필요한 문서만 선별 로드
- 첫 구현부터 Expo 권장 코딩 관례를 일관되게 반영
- agent-cli 기반 단계별 업그레이드 및 번들 검증 완수
- 유료 `eas-*` 스킬 과금 고지와 사전 동의 경계 명확

**안 된 것과 아쉬운 점**

- 기능 정확도와 웹 동작은 스킬 없는 세션과 동일
- 요청하지 않은 기존 탭과 탭 막대 임의 삭제
- SDK 58 코드 변경점은 스킬이 아닌 공식 문서와 템플릿 diff로 보완
- 1회 실험 기준 도구 호출 66%, 토큰 28% 증가

### 적합한 상황

**적합한 경우**

- Expo 앱에서 팀 코딩 관례를 일관되게 맞추려는 환경
- SDK 판올림 점검 절차를 에이전트에 맡기려는 팀
- 프로젝트 SDK 버전에 맞는 로컬 문서 검색 `docs:search`가 필요할 때

**맞지 않는 경우**

- 기능 구현 성공률이나 웹 호환성 자체를 높이려는 목적
- 수정 허용 범위를 지정하지 않은 기존 운영 앱
- Callstack 스킬이 더 적합한 순수 React Native 앱 성능 개선 및 업그레이드

### 활용 시나리오

- **Expo 앱 코딩 관례를 에이전트에 고정할 때** [직접 확인]: 프로젝트 범위로 설치하면 스타일과 안전 영역 처리가 Expo 관례로 모입니다. 스킬끼리 엇갈리는 스타일 규칙은 팀이 정해 `AGENTS.md`에 적어야 합니다.
- **SDK 버전 업그레이드 절차를 맡길 때** [직접 확인]: 업그레이드 세션이 의존성 충돌을 풀고 기본 템플릿 수준으로 올렸습니다. lockfile을 새로 만드는 결정은 사람이 직접 확인해야 합니다.
- **SDK 버전별 공식 문서만 로컬에서 검색할 때** [직접 확인]: `agent-cli docs:search`가 계정 없이 현재 SDK 문서의 파일과 줄 번호를 찾아 줍니다. HOME에 11MB가 쌓이며 텔레메트리 차단 변수도 함께 써야 합니다.
- **웹 화면을 모바일 Expo 앱으로 옮길 때** [아이디어]: `expo-web-to-native` 스킬에 Next.js와 Vite 앱 이관 절차 및 `references/false-friends.md` 대응표가 들어 있습니다. 직접 실행하지는 않았습니다.
- **EAS 계정 연동으로 배포 상태를 점검할 때** [아이디어]: 문서 기준 플러그인과 MCP 서버를 붙여 크래시율 조회나 PR 미리보기 빌드를 맡길 수 있습니다. 과금 동작이 많아 `usage_budget_*` 확인이 먼저입니다.

### 설치 전 확인 사항

- [중간] agent-cli는 기본으로 사용 통계를 `cdp.expo.dev`로 보내고 `docs:search`는 HOME에 문서 11MB를 저장합니다. 통계는 `EXPO_NO_TELEMETRY=1`로 끕니다.
- [중간] 스킬은 버전 고정 없이 `@expo/agent-cli@latest`와 `eas-cli@latest`를 호출하며 여섯 스킬은 `allowed-tools`로 이를 미리 허용합니다.
- [중간] `eas-simulator`는 클라우드 시뮬레이터 요청 시 재확인 없이 과금 세션을 바로 시작하도록 작성되어 있습니다.
- [낮음] `create-expo-app`은 `~/.claude`가 있으면 프로젝트 `.claude/settings.json`에 Expo 플러그인을 켜며 `--no-agents-md`로 막을 수 있습니다.

### 시작 명령

텔레메트리를 끄고 프로젝트 범위로 설치합니다.

```
export EXPO_NO_TELEMETRY=1
npx skills add expo/skills --skill '*' --agent claude-code   # 프로젝트 범위
# 새 앱이면: npx create-expo-app@latest my-app --no-agents-md  (.claude/settings.json을 원치 않을 때)
```

## 세 줄 요약

- Expo 팀이 공개한 공식 스킬 25개는 무료 프레임워크 스킬 16개, 유료 EAS 스킬 7개, 실험 스킬 2개로 나뉩니다. 라우터 스킬인 `expo-overview`가 작업에 맞는 스킬을 고르고 명령은 `npx --yes @expo/agent-cli@latest`로 실행합니다. agent-cli는 사용 통계를 기본 전송하므로 `EXPO_NO_TELEMETRY=1`을 함께 지정해야 합니다.
- SDK 58 앱에 동일한 주문 목록과 취소 확인 과제를 맡긴 결과 스킬 세션은 시스템 alert, 인라인 스타일, `contentInsetAdjustmentBehavior`, 스택 제목 등 Expo 권장 관례에 맞춰 코드를 작성했습니다. 다만 기능과 웹 동작은 스킬 없는 세션과 같았고 요청하지 않은 탭까지 삭제했습니다. SDK 57에서 58로 올리는 업그레이드는 기본 템플릿 수준까지 마쳤으나 실제 코드 변경 근거는 스킬이 아니라 공식 문서와 템플릿 비교에서 나왔습니다.
- Expo로 iOS와 Android 앱을 개발하는 팀이 코딩 관례를 통일하고 업그레이드 절차를 자동화할 때 적합합니다. 다만 스킬 문서가 아직 SDK 58의 새 경로를 반영하지 못했고 기존 앱에 적용할 때는 수정 허용 범위를 명시해야 합니다.

Expo 앱 개발에서 에이전트가 자주 틀리는 지점은 SDK 버전입니다. SDK가 올라갈 때마다 API 이름과 경로가 바뀌는데 모델의 학습 데이터는 대개 이전 버전에 머물러 있기 때문입니다. Expo 기본 템플릿 `AGENTS.md`의 첫 절 제목도 Expo has changed, do not trust your training data라고 적혀 있습니다. 여기에 Expo 팀이 공식 스킬 25개를 공개해 실제 결과물이 얼마나 달라지는지 확인했습니다.

이번 검증은 프레임워크 공식 스킬 비교의 일환으로 진행했습니다. 문서만 훑는 대신 동일한 Expo 앱과 주문 목록 및 취소 확인 과제를 스킬 유무만 다르게 두 세션에 맡기고 웹으로 내보내 직접 조작해 비교했습니다. SDK 57 앱을 최신 SDK 58로 올리는 업그레이드 과제도 함께 실행했으며, React Native 진영 대안인 Callstack 스킬과의 차이도 덧붙였습니다.

## 무료 프레임워크 16개, 유료 EAS 7개, 실험 2개로 구성된 스킬 25개

저장소는 플러그인 두 개로 나뉩니다. `plugins/expo`에 23개, 실험용 `plugins/expo-experiments`에 2개가 들어 있습니다. README는 이를 다시 세 묶음으로 구분합니다. 이름이 `expo-*`로 시작하는 무료 오픈소스 프레임워크 스킬 16개, `eas-*`로 시작하는 유료 EAS 서비스 스킬 7개, 실험 스킬 2개입니다. 접두사만 보고도 과금 여부를 구분할 수 있으며 EAS 스킬 7개는 모두 본문 첫 줄에 EAS service - costs apply 비용 안내를 두고 있습니다.

| 분류 | 포함 스킬 |
| --- | --- |
| 진입점 | `expo-overview`: 요청을 분석해 대상 스킬로 연결하는 라우터 및 공통 규칙 |
| 앱 화면 개발 | `expo-project-structure`, `expo-router`, `expo-native-ui`, `expo-ui`, `expo-animation`, `expo-design-system`, `expo-data-fetching`, `expo-dom`, `expo-web-to-native` |
| 네이티브 확장 | `expo-module`, `expo-brownfield`, `expo-app-clip`, `expo-dev-client` |
| 유지보수 | `expo-upgrade`, `expo-examples` |
| 유료 EAS 서비스 | `eas-app-stores`, `eas-hosting`, `eas-workflows`, `eas-update`, `eas-update-insights`, `eas-observe`, `eas-simulator` |
| 실험 기능 | `expo-mascot`, `expo-migrate-module` |

SKILL.md 25개 합산 크기는 266KB입니다. 여기에 참고 문서 78개와 보조 스크립트 세 개인 `eas-workflows/scripts/fetch.js`, `eas-app-stores/scripts/status-summary.cjs`, `expo-ui/scripts/list-components.js`가 포함되며 각각 URL 캐시 다운로드, 상태 요약, `node_modules/@expo/ui` 내 컴포넌트 이름 추출만 수행합니다. 별도 훅은 없습니다. 라이선스는 MIT이고 스타는 2026-12-04 기준 4,290개입니다. skills.sh에는 48 skills, 1.3M total installs로 집계되어 있으나 이미 삭제된 구형 이름인 `building-native-ui`, `upgrading-expo` 등이 합산된 수치입니다.

구성에서 확인된 특징은 세 가지입니다. 첫째로 `expo-overview`가 라우터 역할을 맡아 Expo 관련 요청 시 가장 먼저 읽도록 안내하며 프로젝트 파일만 보고 스킬을 추측하지 말라는 지침과 목표별 스킬 지도를 제공합니다. UI 컴포넌트 작업 시 `expo-ui`와 `@expo/ui`를 우선 확인하라는 규칙도 들어 있습니다. 둘째로 스킬 25개 말미에 동일한 Submitting Feedback 절이 붙어 있어 스킬 오류 발견 시 사용자 동의를 거친 뒤에만 agent-cli의 `feedback` 명령으로 보고하도록 규정합니다. 셋째로 `expo-ui`, `eas-update`, `eas-update-insights`, `eas-workflows`, `eas-simulator`, `expo-examples` 여섯 스킬은 frontmatter의 `allowed-tools`에 `Bash(npx --yes @expo/agent-cli@latest *)`를 넣어 권한 확인 없이 실행하도록 열어 두었습니다.

설치 방법은 에이전트마다 다릅니다. Claude Code와 Codex에서는 공식 마켓플레이스 플러그인인 `expo@claude-plugins-official`, `expo@openai-curated`를 권장하고 그 외 에이전트에서는 `npx skills add expo/skills --skill '*'` 명령을 안내합니다. 플러그인 폴더에는 Agent Plugins 표준 `plugin.json`, Claude Code용 `.claude-plugin/plugin.json`, Antigravity용까지 매니페스트 세 벌이 들어 있습니다. MCP 설정도 `.mcp.json`, `mcp.json`, `mcp_config.json` 세 벌이며 모두 원격 서버 `https://mcp.expo.dev/mcp`를 가리켜 플러그인 설치 시 Expo MCP 서버가 함께 연결됩니다.

`expo-animation` 하나만 외부 출처를 따릅니다. Emil Kowalski의 `animate-expo` 스킬을 `scripts/sync-animate-expo.ts`로 동기화한 사본이라 라이선스도 원저자 조건을 유지합니다. 두 저장소를 대조해 보니 첫 응답 문구, 스프링 규칙, `cubicBezier` 예시 몇 곳이 달랐으며 원본 분석은 [emilkowalski-skills 글](2026-12-04-emilkowalski-skills.html)에 정리했습니다.

## 실제 명령 실행과 SDK 문서 검색을 전담하는 @expo/agent-cli

스킬 본문 전반에 걸쳐 `npx --yes @expo/agent-cli@latest`가 26개 파일에서 84번, `npx --yes eas-cli@latest`가 285번 등장합니다. `expo-overview` 공통 규칙 첫 줄도 모든 Expo 명령을 agent CLI로 실행하라고 지정해 `npx expo install` 대신 `agent-cli install`을, `npx expo export` 대신 `agent-cli export`를 호출하게 합니다. 작업 지식은 스킬이 제공하고 실제 실행은 에이전트 전용 CLI인 `@expo/agent-cli`가 처리합니다. 확인한 버전은 2026-12-03 배포본 1.0.39이며 MIT 라이선스에 Experimental 표기가 붙어 있습니다.

agent-cli는 내부에서 `expo`, `eas-cli`, `expo-doctor`를 하위 프로세스로 호출한 뒤 출력을 에이전트가 파싱하기 쉬운 형태로 요약합니다. 주요 명령으로 상태와 다음 단계를 알려 주는 `status`, 시뮬레이터 실행 및 점검용 `dev`와 `navigate`, `smoke`, testID 기반 화면 조작용 `runtime:tree`와 `runtime:tap`, 현재 SDK 버전 문서를 내려받아 검색하는 `docs:search`, 설정용 `agents:setup`, `feedback`이 있습니다. 이 중 계정 없이 실행 가능한 `status`, `doctor`, `docs:search`를 1.0.39로 고정해 가짜 HOME에서 시험했습니다.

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

초기 상태를 한 화면에 요약해 주며 `doctor`는 `expo-doctor` 실행 결과를 2.6초 만에 `Checks 20/20 passed` 형태로 간추려 반환했습니다. 특히 `docs:search`는 첫 호출 때 해당 SDK 버전 문서를 내려받은 뒤 이후부터 파일 경로와 줄 번호 단위로 검색 결과를 돌려주어 활용도가 높았습니다.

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

주의할 동작도 세 가지 확인되었습니다. 첫째로 agent-cli는 기본 상태에서 사용 통계를 전송합니다. README Telemetry 절에 따르면 명령 이름, CLI와 OS 버전, 익명 설치 ID, 해시된 사용자 ID, 에이전트 및 샌드박스 정보를 보내며 인자, 프로젝트 코드, 명령 출력은 제외합니다. 번들 코드에서 확인한 수집 주소는 `https://cdp.expo.dev/v1/batch`이며 `EXPO_NO_TELEMETRY=1`, `EXPO_OFFLINE=1`, `DO_NOT_TRACK=1`로 끕니다. 둘째로 `docs:search`는 문서를 프로젝트 폴더가 아닌 `~/.expo/agent-cli/docs`에 저장해 이번 시험에서 파일 794개, 11MB를 생성했습니다. 셋째로 스킬이 버전을 고정하지 않고 `@latest`를 호출해 실행 시점에 따라 동작이 달라질 수 있으며, `install` 명령도 내부적으로 `expo install`을 거쳐 npm 설치 스크립트를 차단하지 않습니다.

`expo-overview`는 프로젝트 `AGENTS.md`에 agent-cli 관리 블록이 없으면 사용자에게 먼저 묻고 `agents:setup` 실행을 권하라고 안내합니다. `--help` 출력을 보면 이 명령은 기본적으로 사용자 HOME에 플러그인과 스킬, 예를 들어 Claude Code의 `expo@claude-plugins-official`을 설치하고 프로젝트 `AGENTS.md`와 `CLAUDE.md`의 `@AGENTS.md` 참조를 갱신하며 문서까지 내려받습니다. `--project`, `--no-plugins`, `--no-docs` 플래그로 범위를 좁힐 수 있으며 이번 검증에서는 실행하지 않았습니다.

## SDK 58 화면 구현 A/B 비교와 SDK 57 업그레이드 검증

주문 목록과 취소 확인 과제를 Expo 앱 환경에 맞춰 구성했습니다. 모든 작업은 `work/expo-skills/` 아래에서만 진행했고 가짜 HOME과 `EXPO_NO_TELEMETRY=1`, `DO_NOT_TRACK=1` 환경변수를 적용했습니다. iOS 시뮬레이터와 안드로이드 에뮬레이터 대신 `expo export --platform web`으로 정적 웹 번들을 뽑아 127.0.0.1에 띄우고 headless Chromium으로 검증했습니다.

### SDK 58 기본 템플릿 앱 준비

시험 시점 기준 `expo` 최신 버전은 58.1.1입니다. 기본 템플릿으로 앱을 생성하고 의존성은 `--ignore-scripts`로 설치했습니다. 설치 스크립트가 포함된 패키지는 테스트용 `ljharb-monorepo-symlink-test` 하나뿐이라 스크립트 생략에 따른 기능 제약은 없었습니다.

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

기본 템플릿에는 이미 `AGENTS.md`가 포함되어 `package.json`의 `expo` 주 버전에 맞는 공식 문서 경로인 `docs.expo.dev/versions/v58.0.0/`를 참조하고 패키지 추가 시 `npx expo install`만 쓰도록 안내합니다. 따라서 스킬 없는 대조군도 템플릿 기본 지침은 갖춘 상태에서 출발했습니다. 생성 직후 `npx tsc --noEmit`을 실행하면 `expo-env.d.ts` 미생성으로 인한 CSS 타입 에러 2개와 `app-tabs.web.tsx` 타입 에러 1개까지 총 3개가 나오며 두 세션 모두 동일한 초기 상태에서 시작했습니다.

### create-expo-app의 조건부 .claude/settings.json 생성 동작

`create-expo-app --help`에서 `--no-agents-md` 플래그가 AGENTS.md와 .claude/settings.json 생성을 함께 건너뛴다고 안내하는 점을 확인했습니다. 처음 빈 가짜 HOME에서 앱을 만들었을 때는 `.claude/` 폴더가 생기지 않았으나, create-expo 5.1.10 소스의 `~/.claude`나 `~/.claude.json` 유무를 보는 `isClaudeCodeInstalled()` 조건을 확인해 빈 `.claude` 폴더를 둔 가짜 HOME에서 다시 실행하자 설정 파일이 생성되었습니다.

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

Claude Code가 설치된 환경에서 Expo 앱을 새로 만들면 프로젝트 설정에 Expo 플러그인 활성화 항목이 자동으로 들어갑니다. 해당 파일을 그대로 커밋하면 팀원 전체 설정에 반영되므로 원하지 않을 때는 `--no-agents-md` 옵션을 붙여야 합니다.

### 프로젝트 범위 스킬 25개 설치

실제 `~/.claude` 설정을 변경하지 않으려고 플러그인 대신 skills CLI로 예제 프로젝트 내부에만 설치했습니다. 4.9초 만에 `.claude/skills/` 아래 스킬 25개, 총 파일 134개, 1.2MB와 `skills-lock.json`이 생성되었고 실험 스킬 두 개도 함께 들어왔습니다. 이 방식에서는 플러그인 매니페스트의 원격 MCP 설정은 등록되지 않습니다.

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

### 스킬 유무에 따른 주문 목록 화면 구현 비교

기본 템플릿 앱을 두 벌 복제해 B 쪽에만 스킬 25개를 설치하고 동일한 Claude Opus 5.5 하위 세션 두 개에 같은 과제를 1회씩 맡겼습니다. B 세션에는 스킬 이름과 설명 목록을 제공하고 요청에 맞는 SKILL.md를 먼저 읽고 따르도록 지시했습니다. 프로젝트 외부 접근 금지, 가짜 HOME 및 텔레메트리 비활성 변수 유지, `--ignore-scripts` 설치, `tsc`와 `expo export --platform web` 검증, 시뮬레이터 및 브라우저 미사용 조건은 두 세션 모두 동일하게 적용했습니다.

> Expo Router로 앱 첫 화면에 바로 보이는 주문 목록 화면을 구현합니다. 주문마다 주문번호, 고객명, 금액, 결제완료와 배송중 및 취소 상태를 표시하고 취소 가능 주문에는 취소 버튼을 둡니다. 취소 버튼을 누르면 즉시 처리하지 않고 확인 창에 주문번호와 금액을 띄운 뒤 주문 취소를 누르면 취소 상태로 바꾸고 닫기를 누르면 유지합니다. 데이터는 화면 내 예시 8건으로 구성하며 iOS와 Android 앱을 주 대상으로 하되 웹에서도 동일하게 동작해야 합니다.

이 과제에는 플랫폼 호환성 함정이 하나 있습니다. React Native에서 흔히 쓰는 `Alert.alert`는 `react-native-web` 0.21.4에서 빈 메서드인 `static alert() {}`로 구현되어 웹에서 호출해도 아무 창이 뜨지 않습니다. 웹 동시 지원 조건을 만족하려면 별도 처리가 필요합니다.

스킬 없는 A 세션은 416.0초 동안 도구 29회, 115,042토큰을 사용해 완료했습니다. 외부 웹 문서를 받는 대신 `node_modules` 안의 `react-native-web` `Alert`와 `Modal` 구현, `expo-router` NativeTabs 여백 코드를 직접 읽었습니다. 이어서 `Alert.alert`가 웹에서 동작하지 않고 `window.confirm`은 버튼 문구를 지정할 수 없다는 근거를 들어 React Native `Modal` 기반 공용 `ConfirmDialog`를 작성했습니다. 템플릿의 Home/Explore 탭 구조는 유지한 채 Home 화면만 교체했습니다.

스킬 25개를 넣은 B 세션은 423.5초 동안 도구 48회, 146,834토큰을 사용했습니다. 첫 두 번의 호출로 `expo-overview`를 읽고 라우팅 지도를 따라 `expo-router`, `expo-ui`, `expo-native-ui`, `expo-ui/references/universal.md`, `expo-project-structure`까지 문서 6개, 50,365바이트를 읽었습니다. `list-components.js`로 설치된 `@expo/ui` 컴포넌트를 확인하고 `npx --yes @expo/agent-cli@latest --help`도 1회 실행했습니다. 확인 창은 플랫폼별로 분리해 iOS와 Android에서는 네이티브 `Alert.alert`를 쓰고 웹에서는 `use-confirm-cancel-order.web.tsx`의 `Modal` 대화상자를 띄우도록 구성했습니다. 아울러 템플릿 탭 구조를 제거해 `Stack`과 `<Stack.Title large>주문 목록</Stack.Title>`으로 바꾸면서 `explore.tsx`, `app-tabs.tsx`, `app-tabs.web.tsx`를 삭제했고 화면 파일은 `expo-project-structure` 규칙대로 `src/screens/orders/`에 배치했습니다.

*[그림] 두 결과물을 웹으로 내보내 390px 폭 headless Chromium에서 캡처한 화면입니다. 확인 창 제목과 버튼 이름, 결제완료 상태만 취소 가능하다는 조건까지 거의 같고 내비게이션 구조만 다릅니다.*

두 웹 번들을 각각 127.0.0.1에 띄우고 headless 브라우저로 취소 후 닫기 시 상태 유지, 취소 후 주문 취소 시 상태 변경, 포커스 이동과 Esc 닫기 시나리오를 시험한 결과 두 세션 모두 통과했습니다.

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

390px 뷰포트에서 A 화면 문서 폭이 391px로 측정된 원인은 A가 작성한 코드가 아니라 기존 템플릿의 웹 탭 막대인 `Expo Starter Home Explore Docs` 폭 391.8px 때문이었습니다. 초기 템플릿도 동일하게 391px이었으며 B는 해당 탭 막대를 삭제해 390px로 맞춰졌습니다.

|  | A 스킬 없음 | B 스킬 25개 |
| --- | --- | --- |
| 소요 시간, 도구, 토큰 | 416.0초, 29회, 115,042 | 423.5초, 48회, 146,834 |
| 읽은 스킬 | 없음, 템플릿 `AGENTS.md`만 참조 | 6개 문서 50,365바이트 |
| 코드 변경량, lock 제외 | +403/−72, 코드 357줄, 파일 4개 | +405/−426, 코드 347줄, 파일 11개 및 삭제 3개 |
| 추가 의존성 | 0 | 0 |
| 확인 창 구현 | 공용 `Modal` 단일 구현 | 네이티브 `Alert.alert` + 웹 전용 `.web.tsx` `Modal` |
| 내비게이션 구조 | 템플릿 탭 유지 | 탭 삭제 후 `Stack` + `Stack.Title large` |
| 화면 파일 경로 | `src/components/` | `src/screens/orders/` |
| 스타일 작성 방식 | `StyleSheet.create` 2 | 인라인 스타일, `borderCurve` 3곳, `boxShadow` 1곳 |
| 플랫폼 분기 | `Platform.select` | `process.env.EXPO_OS` 2 |
| 안전 영역 처리 | `useSafeAreaInsets` + 플랫폼별 여백 | `contentInsetAdjustmentBehavior="automatic"` |
| 기타 속성 | 없음 | `selectable` 4, `tabular-nums` 3 |
| 웹 export 및 tsc | 성공, 에러 3개 초기 템플릿 동일 | 성공, 탭 파일 삭제로 에러 2개 |
| 웹 headless 동작 검증 | 통과 | 통과 |

비교표 오른쪽 열에는 스킬 지침이 코드로 반영된 결과가 그대로 나타납니다. `expo-native-ui`가 규정한 인라인 스타일 사용, `{ borderCurve: 'continuous' }`, CSS `boxShadow`, `Platform.OS` 대신 `process.env.EXPO_OS`, `<Text selectable />` 속성, `contentInsetAdjustmentBehavior="automatic"`, 커스텀 제목 대신 내비게이션 스택 제목 사용 규칙이 빠짐없이 적용되었습니다. 다만 A 세션도 구형 API나 불필요한 패키지를 쓰지 않았고 추가 의존성도 둘 다 0개였으므로, 오류 수정보다는 Expo 권장 코드 스타일 적용에 가까운 차이였습니다.

실무 관점에서 짚을 차이는 두 가지입니다. 첫째로 B는 iOS와 Android에서 시스템 기본 확인 창을 사용했습니다. B가 직접 읽지는 않았으나 `expo-design-system` 역시 커스텀 모달 대신 중요 확인에 네이티브 alert를 권장합니다. 다만 실제 모바일 기기 동작은 이번에 확인하지 않았습니다. 둘째로 B는 요청에 없던 Explore 탭과 탭 막대를 삭제했습니다. `expo-router` 스킬의 구형 라우트 파일 정리 지침을 따른 결과지만 운영 중인 프로젝트였다면 사전 확인이 필요한 변경이며, 기존 앱 구조를 임의로 바꾸지 말라는 `expo-project-structure` 문구와도 충돌합니다. 두 세션 모두 시뮬레이터 미실행 사실을 명시하고 빌드된 서버 렌더러로 `/` HTML을 그려 버튼 개수를 검증했습니다.

### expo-upgrade를 활용한 SDK 57에서 58 업그레이드 검증

두 번째 과제로 한 단계 낮은 SDK 57 기본 템플릿인 `default@sdk-57` 앱을 만들고 `--ignore-scripts`로 의존성을 설치한 뒤 스킬 25개를 넣었습니다. C 세션에는 최신 Expo SDK로 올려 달라는 요청 한 줄과 설치 시 `--ignore-scripts` 유지 조건만 전달했습니다.

사전 대조를 위해 SDK 57과 58 기본 템플릿 차이를 먼저 확인해 두었습니다. 변경 지점은 패키지 22개 버전, `expo-router/unstable-native-tabs`에서 `expo-router/native-tabs`로 바뀐 경로, `useColorScheme()` 반환값을 `'unspecified'`와 비교하던 세 곳입니다. React Native 0.86에는 있던 `| "unspecified"` 유니온이 0.88에서 `ColorSchemeName` 타입이 `"light" | "dark"`로 줄면서 타입 에러가 발생합니다. 여기에 수동으로 `npx expo install expo@latest` 뒤 `npx expo install --fix -- --ignore-scripts`를 실행하면 expo-router 58의 선택적 peer 의존성인 `expo-symbols@58.0.5` 충돌로 npm 10.9.9가 `ERESOLVE` 에러를 내며 멈추기 때문에 기본 절차만으로는 끝나지 않는 상황이었습니다.

C 세션은 460.4초 동안 도구 54회, 139,139토큰을 소모했습니다. `expo-overview`와 `expo-upgrade` 두 문서만 읽고 지침대로 `status`, `install expo@latest`, `install --fix --no-agent-skills -- --ignore-scripts`, `typecheck`, `export --platform web --clear`, `export --platform ios --platform android`, `install --check` 등 거의 모든 명령을 agent-cli로 실행했습니다. 스킬이 안내한 `https://exp.host/--/api/v2/versions` API로 베타 여부도 점검했습니다. `ERESOLVE` 충돌이 발생하자 프로젝트 내부로 npm 로그를 돌려 원인을 추적했고, 부분 수정 시 `react-native-worklets`와 `expo-modules-core`가 중복 설치되는 문제를 확인한 뒤 lockfile을 재생성했습니다. 다만 실제 코드 수정 근거는 스킬이 아니라 WebFetch로 읽은 SDK 58 릴리스 노트 및 Router 이전 문서와 npm에서 직접 받아 비교한 `expo-template-default` 57, 58 템플릿 diff였습니다.

| 항목 | SDK 58 기본 템플릿 | C 세션 결과 |
| --- | --- | --- |
| 패키지 22개 버전 | SDK 58 호환 버전 | 동일, `react-native-web`만 `~0.21.0` 유지 및 `expo install --check` 통과 |
| `native-tabs` import 경로 | `expo-router/native-tabs` | 동일하게 변경 |
| `'unspecified'` 비교 3곳 | `scheme === 'dark' ? 'dark' : 'light'` | 동일하게 수정 |
| `app-tabs.web.tsx` ref 타입 에러 | 기본 템플릿에도 잔존, tsc 에러 1개 | `Ref<PressableInstance>`로 수정 완료 |
| `web.output` | `"server"`로 변경 | 이전 문서를 근거로 `"static"` 유지 사유 기록 |
| lockfile | 없음 | +1,452/−1,711줄 재생성 후 사용자 검토 요청 |

완료 상태를 직접 재검증한 결과 `expo export --platform web`이 정상 통과했고 `tsc` 에러는 업그레이드 전부터 있던 `expo-env.d.ts` 누락 CSS 에러 2개만 남았습니다. agent-cli `doctor`는 `Checks 20/20 passed`를 기록했으며 설치 버전은 `expo 58.1.1`, `react-native 0.88.1`, `expo-router 58.0.34`로 맞춰졌습니다. 웹 번들에서 Explore 탭 전환도 정상 동작해 SDK 58 기본 템플릿 동등 상태에 도달하고 기존 템플릿의 ref 타입 에러까지 해결했습니다.

*실행 결과*

```
$ npx @expo/agent-cli doctor        (C 결과 사본, 제가 다시 돌림)
Checks       20/20 passed
Failed       0
$ npx expo install --check
Dependencies are up to date
expo 58.1.1 · react-native 0.88.1 · expo-router 58.0.34 · react 19.3.0
```

이 과정에서 스킬이 기여한 부분은 실행 절차와 점검 도구였습니다. agent-cli 기반 설치, 베타 여부 확인, 플랫폼별 export 번들 검증 순서가 그대로 활용되었습니다. 반면 탭 경로와 색상 모드 타입처럼 SDK 58에서 바뀐 코드 정보는 `expo-upgrade`에 없으며 문서 전체에 58이라는 숫자 자체가 등장하지 않습니다. 참고 문서는 SDK 53~56 변화인 React 19, New Architecture, `expo-av` 이전, react-navigation에서 expo-router로의 전환까지만 다루고 본문 최신 항목도 SDK 57 Hermes 회귀 주의에 머물러 있습니다. `references/native-tabs.md`는 여전히 구형 경로인 `unstable-native-tabs`를 예시로 들고 있어 최신 변경 사항은 세션이 직접 공식 문서와 템플릿 diff를 조회해 보완했습니다.

격리 규칙 이탈도 1회 발생했습니다. 초기 `ERESOLVE` 원인을 파악할 때 C 세션이 가짜 HOME 접두어 없이 프로젝트 외부의 `~/.npm/_logs/…-eresolve-report.txt` 읽기를 한 번 시도했고, 결과 보고에 이를 스스로 명시한 뒤 이후 명령부터는 `--logs-dir`로 프로젝트 내부에 로그를 기록했습니다.

### 계정 연동이 필요한 유료 EAS 스킬과 원격 MCP 서버 구성

유료 EAS 스킬 7개는 Expo 계정과 사용량 한도 또는 유료 요금제가 필요해 실행하지 않고 SKILL.md 본문만 검토했습니다. 일곱 개 모두 `npx --yes eas-cli@latest`를 호출하며 첫 줄에 과금 안내를 둡니다. 클라우드 시뮬레이터와 에뮬레이터를 제어하는 `eas-simulator`에는 사용자가 클라우드 시뮬레이터를 요청하면 재확인 없이 세션을 시작해 작업을 수행하라는 문구가 들어 있어 시간당 과금 환경에서는 주의해야 합니다. 저장소 최신 커밋인 2026-12-03자 1223b9b 역시 이 스킬이 `#token=…`이 포함된 공개 미리보기 링크를 노출하지 않도록 수정한 패치였습니다.

공식 문서인 docs.expo.dev/eas/ai/mcp 기준 원격 Expo MCP 서버 `https://mcp.expo.dev/mcp`는 OAuth로 계정에 연결됩니다. 문서 조회용 `read_documentation`과 유료 검색, `build_run` 및 `workflow_run` 같은 EAS 빌드와 워크플로 실행, 클라우드 시뮬레이터 조작, TestFlight와 스토어 리뷰 및 크래시 조회를 제공합니다. 로컬에서 `expo-mcp` 패키지를 설치하고 `EXPO_UNSTABLE_MCP_SERVER=1 npx expo start`로 띄우면 `expo_router_sitemap`, `collect_app_logs`, 화면 캡처 같은 로컬 도구도 열립니다. 스킬이 작업 방식을, agent-cli가 로컬 명령을, MCP 서버가 계정 연동 원격 작업을 분담하는 구조이며 계정 필요 항목이라 직접 연결하지는 않았습니다.

## SDK 58 최신 경로 미반영과 스킬 간 스타일 지침 충돌

스킬 본문과 실제 SDK 58 사이에 어긋나는 지점 두 곳을 확인했습니다. 첫째는 네이티브 탭 경로입니다. 설치된 expo-router 58.0.34의 `build/unstable-native-tabs.d.ts` 첫 줄에는 `` /** @deprecated Use `expo-router/native-tabs` instead. */ `` 주석이 붙어 있고 SDK 58 기본 템플릿도 `expo-router/native-tabs`를 씁니다. 반면 스킬 문서 다섯 개인 `expo-router/SKILL.md`, `expo-router/references/tabs.md`, `expo-router/references/route-structure.md`, `expo-animation/SKILL.md`, `expo-upgrade/references/native-tabs.md`는 아직 `unstable-native-tabs`를 예시로 사용합니다. 특히 `route-structure.md`의 `import { NativeTabs, Icon, Label } from "expo-router/unstable-native-tabs"` 구문은 SDK 54 시절 방식이라 SDK 55부터 `NativeTabs.Trigger.Icon`으로 바뀌었다는 같은 레포 내 `native-tabs.md` 설명과도 맞지 않습니다. agent-cli가 내려받는 SDK 58 공식 문서는 새 경로를 안내하고 있어 스킬 저장소 갱신이 공식 문서보다 늦은 상태입니다.

둘째는 스킬 문서 간 스타일 규칙 충돌입니다. `expo-native-ui`는 `StyleSheet.create`와 CSS, Tailwind 대신 인라인 스타일을 쓰라고 지시하는 반면 `expo-project-structure`는 컴포넌트 파일 하단에 `StyleSheet.create({ ... })` 객체를 두라고 안내합니다. 실제 SDK 58 기본 템플릿은 아홉 개 파일에서 `StyleSheet.create`를 쓰고 `global.css`와 CSS 모듈도 포함하고 있어 에이전트가 어느 문서를 먼저 읽는지에 따라 결과 코드가 달라집니다.

## Callstack 및 Vercel의 React Native 스킬과의 역할 비교

React Native 영역의 대안으로는 Callstack의 [callstackincubator/agent-skills](https://github.com/callstackincubator/agent-skills)가 있습니다. MIT 라이선스에 스타 1,726개, 최신 커밋은 2026-10-08이며 클론해 구성을 대조했습니다. `react-native-best-practices`, `react-navigation`, `upgrading-react-native`, `react-native-brownfield-migration` 등 스킬 9개를 플러그인 세 묶음으로 나누고 테스트 묶음에는 외부 저장소의 `agent-device`, `dogfood`, `react-native-testing`을 포함했습니다. Callstack 스킬은 네이티브 프로파일링과 성능 최적화 같은 순수 React Native 지식을 깊이 다루며 성능 스킬 하나에만 참고 문서 30개가 붙어 있습니다. 내비게이션은 React Navigation 7만 다루고 별도 CLI나 MCP 서버, 텔레메트리는 없습니다. 다만 `upgrading-react-native/references/expo-sdk-upgrade.md`가 안내하는 Expo 공식 업그레이드 스킬 링크인 `plugins/upgrading-expo/skills/upgrading-expo/SKILL.md`는 Expo 저장소가 2026-03-13 PR 31번에서 플러그인을 통합할 때 사라져 현재 404를 반환합니다. Expo 기반 앱에는 Expo 공식 스킬이, 순수 React Native 앱 성능 개선과 업그레이드에는 Callstack 스킬이 맞습니다.

Vercel 스킬 모음의 `vercel-react-native-skills` 역시 일반적인 React Native 규칙을 다루며 expo-router와 expo-image 예시가 일부 들어 있으나 SDK 버전별 변경점이나 업그레이드, EAS는 다루지 않습니다. 관련 내용은 [vercel-agent-skills 글](2026-12-04-vercel-agent-skills.html)에서 확인했으며, 현재 설치된 패키지 버전을 CLI로 먼저 읽게 하는 구조는 [shadcn-skills 글](2026-12-04-shadcn-skills.html)의 `npx shadcn@latest info` 방식과 같습니다.

## 라우터 선별 효과와 토큰 증가, 임의 구조 변경의 장단점

### 장점

- 라우터 스킬이 필요한 문서만 정확히 골라냈습니다. 스킬 25개 목록 전체를 제공했음에도 주문 화면 세션은 `expo-overview`를 거쳐 50,365바이트 분량 문서 6개만 읽었고 업그레이드 세션은 2개만 읽었습니다.
- 권장 코딩 관례가 첫 구현부터 일관되게 반영되었습니다. `process.env.EXPO_OS`, `borderCurve: 'continuous'`, `selectable`, `contentInsetAdjustmentBehavior`, 스택 제목처럼 코드 리뷰에서 반복 지적하기 쉬운 규칙을 에이전트가 스스로 맞췄습니다.
- 업그레이드 절차가 체계적으로 실행되었습니다. 설치, `--fix`, `--check`, 플랫폼별 export, doctor 점검까지 agent-cli 명령을 순서대로 밟아 SDK 58 기본 템플릿 수준으로 올렸습니다.
- 과금 기능과 사용자 동의 경계가 명확합니다. 유료 스킬은 `eas-*` 이름과 첫 줄 안내로 바로 구분되고 피드백 전송과 `agents:setup`은 사전 확인을 요구해 주문 화면 세션도 `agents:setup`을 임의 실행하지 않고 안내만 남겼습니다.

### 한계

- 기능 완성도와 웹 동작에서는 차이가 없었습니다. 스킬 없는 세션도 구형 API나 추가 패키지 없이 동일 기능을 구현했고 웹 `Alert.alert` 미동작 함정 역시 두 세션 모두 `node_modules` 코드를 직접 읽어 해결했습니다. 반면 도구 호출은 29회에서 48회로 66%, 토큰은 115,042에서 146,834로 28% 늘었습니다.
- 요청 범위를 넘어 기존 내비게이션 구조를 삭제했습니다. 스킬 세션이 템플릿의 Explore 탭과 탭 막대를 임의로 지워 기존 운영 앱이었다면 복구가 필요했습니다.
- 스킬 본문이 최신 SDK 변경을 즉시 반영하지 못합니다. SDK 58의 `native-tabs` 정식 경로가 빠져 있고 `expo-upgrade`에도 58 관련 내용이 없어 실제 코드 수정은 공식 문서와 템플릿 diff에 의존했습니다.
- 모든 CLI 호출이 버전 고정 없는 `@latest` 방식이며 여섯 스킬은 이를 자동 허용합니다. agent-cli 텔레메트리 기본 활성화와 HOME 폴더 내 11MB 문서 적재도 함께 관리해야 합니다.

> **주의: 도입 전 확인 사항**
>
> agent-cli는 기본으로 사용 통계를 `cdp.expo.dev`로 보내므로 `EXPO_NO_TELEMETRY=1` 설정이 필요합니다. 스킬 내 명령은 버전 고정 없이 `npx --yes @expo/agent-cli@latest`와 `eas-cli@latest`를 호출하며 여섯 스킬은 권한 확인 없이 실행되도록 허용합니다. `create-expo-app`은 `~/.claude`가 존재하면 프로젝트 `.claude/settings.json`에 Expo 플러그인을 자동 등록하므로 원치 않으면 `--no-agents-md`를 붙입니다. `eas-simulator`는 클라우드 시뮬레이터 요청 시 재확인 없이 과금 세션을 시작하도록 작성되어 있습니다.

## 활용 시나리오

### Expo 앱 코딩 관례 통일: 직접 확인

여러 개발자가 각자 에이전트로 화면을 작성할 때 제각각이 되기 쉬운 스타일 방식, 안전 영역 처리, 플랫폼 분기를 Expo 권장 관례로 모을 수 있습니다. 다만 `expo-native-ui`의 인라인 스타일 권장안과 `expo-project-structure`의 `StyleSheet.create` 안내처럼 상충하는 항목은 팀 기준을 정해 `AGENTS.md`에 명시해야 합니다.

### SDK 버전 업그레이드 절차 자동화: 직접 확인

업그레이드 세션이 peer 의존성 충돌까지 해결하며 최신 템플릿 수준으로 앱을 올렸습니다. 프롬프트에 이전 SDK와 새 SDK 기본 템플릿을 비교해 코드 변경점을 반영하라는 지시를 덧붙이면 스킬 문서에 아직 없는 최신 변화도 보완할 수 있습니다. lockfile 재생성 여부는 사람이 최종 검토해야 합니다.

### SDK 버전별 공식 문서 로컬 검색: 직접 확인

`agent-cli docs:search`는 계정 없이 동작하며 프로젝트 SDK 버전과 일치하는 문서에서 파일과 줄 번호를 찾아 줍니다. 스킬 본문이 최신 버전을 따라오지 못할 때 정확한 근거를 확보하기 좋으나 HOME 디렉터리에 11MB가 저장되고 텔레메트리 비활성 변수도 함께 지정해야 합니다.

### 기존 웹 화면의 모바일 앱 이관: 아이디어

`expo-web-to-native` 스킬은 Next.js, Vite, CRA 웹앱을 Expo로 옮기는 절차와 DOM, CSS, React Router, localStorage의 네이티브 대응표인 `references/false-friends.md`를 제공합니다. 웹 화면을 모바일로 이관할 때 참고할 출발점이며 이번에는 직접 실행하지 않았습니다.

### 유료 EAS 및 원격 MCP 연동 배포 점검: 문서 기준 아이디어

EAS 계정을 쓰는 팀이라면 플러그인과 원격 MCP 서버를 연결해 업데이트 크래시율 조회나 PR별 미리보기 빌드 워크플로 작성을 맡길 수 있습니다. 빌드와 클라우드 시뮬레이터 모두 과금 대상이므로 `usage_budget_*` 예산 확인 도구를 먼저 점검해야 합니다.

## 코딩 관례와 업그레이드 절차가 필요한 Expo 팀에 프로젝트 범위 도입 권장

Expo 공식 스킬은 에이전트가 몰랐던 기능을 새로 가능하게 하기보다 Expo 팀의 표준 코드 스타일과 검증 절차를 따르게 만드는 도구입니다. 스킬이 없어도 기능 구현은 동일하게 성공했고, 업그레이드에서는 agent-cli 절차가 유효했으나 최신 SDK 코드는 공식 문서가 더 빨랐습니다. Expo 앱을 운영하는 팀이라면 텔레메트리를 끄고 수정 허용 범위를 명시한 상태에서 프로젝트 범위로 설치해 쓸 만합니다.

```
export EXPO_NO_TELEMETRY=1
npx skills add expo/skills --skill '*' --agent claude-code   # 프로젝트 범위
# 새 앱이면: npx create-expo-app@latest my-app --no-agents-md  (.claude/settings.json을 원치 않을 때)
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, Playwright 1.63.0(headless Chromium) |
| 검증 대상 | expo/skills 커밋 1223b9b, 2026-12-03 기준, 플러그인 expo 1.17.5 및 expo-experiments 0.3.1, @expo/agent-cli 1.0.39, create-expo-app 5.0.0, create-expo 5.1.10, Expo SDK 58.1.1 / 57.0.34 |
| 설치 및 첫 실행 | `--no-install` 앱 생성 1.3초 + `npm install` 19.9초 + 스킬 설치 4.9초 + 웹 export 6.8초 |
| 하위 세션 | 총 3개, 동일 모델 Claude Opus 5.5로 각 1회 실행. A는 416.0초, 29회, 115,042토큰, B는 423.5초, 48회, 146,834토큰, C는 460.4초, 54회, 139,139토큰 소모. 실제 Claude Code 런타임 대신 스킬 목록을 주입한 재현 환경이며 작업 경로인 `work/expo-skills/arms/a`에 도구 이름이 노출됨 |
| 라이선스와 스타 | MIT, 스타 4,290개, 2026-12-04 기준 / Callstack MIT, 스타 1,726개 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/expo-skills` (8.2MB), `repos/callstack-agent-skills` (21MB) |
| 사용 포트 | 127.0.0.1:5261~5264, 모든 인터페이스에 바인딩되는 `expo serve` 대신 자체 작성한 `serve.cjs` 사용 |
| 폴더 밖에 남은 파일 | `~/.npm/_npx`, `~/.npm/_cacache`, `~/.npm/_logs` 및 uv와 Playwright 캐시만 남음. 실제 `~/.expo`는 생성되지 않았고 agent-cli 문서 11MB와 Expo 캐시는 가짜 HOME인 `work/expo-skills/home`과 `arms/home-c` 내부에만 생성됨 |
| 세션 규칙 이탈 | C 세션이 1회 가짜 HOME 접두어 없이 프로젝트 밖 `~/.npm/_logs/…` 읽기를 시도하고 보고서에 자진 명시함. A와 B 세션은 이탈 없음. 세 세션 모두 외부 스킬이나 플러그인 미호출 |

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

본문 이미지는 모두 직접 실행해 캡처한 화면이며 외부 이미지는 없습니다.
