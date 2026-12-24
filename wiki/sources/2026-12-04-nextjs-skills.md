---
name: 2026-12-04-nextjs-skills
description: "원문 글: Next.js 공식 스킬 7종 검증, 실행 화면 재현과 번들 44% 축소. vercel/next.js 저장소의 skills/ 폴더에 수록된 공식 에이전트 스킬 7종입니다. 정적 지식 문서가 아니라 실행 중인 dev 서버와 브라우저를 직접 확인하며 작업하게 만드는 절차서입니다."
metadata:
  type: "article"
  title: "Next.js 공식 스킬 7종 검증, 실행 화면 재현과 번들 44% 축소"
  date: "2026-12-04"
  repo: "vercel/next.js"
  tags: ["AI×FE", "에이전트 스킬", "플러그인", "번들 분석", "성능", "MCP"]
  reading_minutes: 18
  byline: "github.com/vercel/next.js 읽는 데 18분 skills/, 커밋 0b5feee, Next.js 16.5.0"
  human_page: "../../site/2026-12-04-nextjs-skills.html"
---

# Next.js 공식 스킬 7종 검증, 실행 화면 재현과 번들 44% 축소

vercel/next.js 저장소의 skills/ 폴더에 수록된 공식 에이전트 스킬 7종입니다. 정적 지식 문서가 아니라 실행 중인 dev 서버와 브라우저를 직접 확인하며 작업하게 만드는 절차서입니다.

## 요약

Next.js 저장소의 `skills/` 디렉터리에 수록된 공식 에이전트 스킬 7종입니다. 정적 지식 문서가 아니라 실행 중인 dev 서버와 브라우저를 직접 확인하며 작업하게 만드는 절차서이며 버그 수정과 초기 번들 축소 과제를 각 1회씩 검증했습니다.

**판정: 조건부 추천합니다** Next.js 16.3 이상 Turbopack 환경에서 빌드만 통과하고 실제 화면에서는 깨지는 에이전트 수정을 막고 싶을 때 `next-dev-loop` 도입을 권합니다. 단, 필수 도구인 `agent-browser`는 지침의 전역 설치 대신 프로젝트 로컬이나 별도 격리 경로에 두는 편이 안전하며 모든 수치는 하위 세션 재현 각 1회 결과입니다.

### next-dev-loop 실행 절차

1. **사전 조건 점검**: Next.js 16.3+, Turbopack, 기동 중인 `next dev`, `agent-browser` 유무를 확인하고 하나라도 빠지면 중단합니다.
2. **서버 측 상태 조회**: `/_next/mcp` 엔드포인트에 `get_errors`, `get_routes` 같은 도구를 호출해 내부 상태를 읽습니다.
3. **브라우저 측 재현**: `agent-browser`가 headless Chrome으로 실제 화면을 열어 오류 증상을 먼저 재현합니다.
4. **원인 코드 수정**: 양쪽 시점에서 확인한 근거를 바탕으로 소스 코드를 수정합니다.
5. **동일 화면 재검증**: 처음과 같은 순서로 브라우저 동작을 재확인한 뒤 브라우저 세션을 종료합니다.

### 정적 규칙 목록 대신 런타임 검증 절차를 정의한 공식 스킬

앞서 살펴본 vercel-labs/agent-skills 저장소는 `react-best-practices`처럼 에이전트가 코드를 작성할 때 참조하는 정적 규칙 문서가 중심이었습니다. 반면 Next.js 코어 팀이 프레임워크 본 저장소 안에 별도로 구성한 스킬들은 문법 규칙이 아닌 실행 검증 절차에 초점을 맞췄습니다.

프런트엔드 실무에서는 에이전트가 타입 검사와 빌드 통과만 확인하고 작업을 마쳤으나 실제 브라우저에서는 하이드레이션 불일치나 이벤트 동작 불능이 남아 있는 경우가 흔합니다. 이 스킬이 에이전트의 검증 습관을 실제 화면 확인 방식으로 바꾸는지 대조했습니다.

**vercel-labs/agent-skills**

- 지양할 패턴을 정리한 정적 코딩 규칙 문서
- 소스 코드만 읽고 정적으로 반영
- 번들 관련 정적 규칙 6개 포함

**vercel/next.js 내부 skills/**

- dev 서버 질의와 브라우저 재현을 강제하는 작업 절차
- 실제 기동 중인 애플리케이션을 보며 수행
- `next analyze`로 실측 후 수정마다 스냅샷 재비교

### 프레임워크 지식은 패키지 내장 문서가, 검증 루프는 스킬이 분담

`skills/` 폴더에는 파일 19개, 총 212KB 분량의 마크다운으로 구성된 스킬 7개가 들어 있으며 별도 훅이나 설치 스크립트, 바이너리는 없습니다. 실행 앱 검증용 `next-dev-loop`, 번들 계측 및 축소용 `next-bundle-optimizer`, 지연 원인 분류용 `next-performance` 세 가지와 Cache Components 및 Partial Prefetching 도입과 최적화 스킬 네 가지입니다.

2026년 6월 기존 vercel-labs/next-skills에서 본 저장소로 통합되면서 모범 사례 성격의 지식 스킬은 폐기되고 Next.js 패키지 내부 번들 문서로 역할이 넘어갔습니다. 내장 안내서 역시 프레임워크 지식은 스킬이 아닌 번들 문서에서 제공한다고 명시합니다.

스킬 문서만 떼어 놓고 보면 절반에 불과하며 스킬이 호출하는 기반 장치들이 Next.js 16.5 런타임에 기본 활성화돼 있습니다.

1. **공식 스킬 7종**: 검증과 계측 순서를 규정한 마크다운 절차서
2. **`/_next/mcp` 서버**: `next dev`가 기본 개방하는 도구 9종, 스킬 문서 표에는 7종만 기재
3. **통합 dev 로그**: 브라우저 콘솔 오류가 `.next/dev/logs/next-development.log`에 함께 기록
4. **내장 문서와 `AGENTS.md`**: 프레임워크 API 사용법과 버전별 변경 지식 담당

### 타입 검사와 프로덕션 빌드를 모두 통과하는 런타임 결함 3종 주입

기존 공통 실험대 앱은 React와 Vite 구성이어서 Next.js 전용 스킬을 적용할 수 없습니다. 이에 `create-next-app@16.5.0`으로 동일한 주문 조회 화면을 이식하고 실무에서 자주 겪는 런타임 결함 세 가지를 심었습니다. 하이드레이션 불일치, 출고 전 주문에 비어 있는 `shipping` 필드를 참조해 죽는 상세 화면, 폼 필드명인 `name="id"`와 Server Action이 읽는 `orderId`가 어긋나 동작하지 않는 취소 기능입니다.

세 결함 모두 `tsc --noEmit`과 `next build`를 오류 없이 통과해 실제 브라우저로 열어야만 드러납니다. 사전 Playwright 검증 스크립트 실행 결과 목록에서 하이드레이션 오류 1건, 상세 화면 10건 중 6건 크래시, 취소 요청 POST 500 실패가 재현됐습니다.

*[그림] 결함을 심은 상세 화면 ORD-1001 접속 결과이며 dev 오류 오버레이가 order.shipping.carrier 참조 줄을 가리킵니다.*

### 수정은 양쪽 모두 성공했으나 검증 완결성에서 차이가 갈림

동일 모델인 Claude Opus 5.5 하위 세션 두 개에 동일한 결함 제보 세 건을 전달했습니다. B 세션에만 스킬 7종 목록과 필수 도구인 `agent-browser` 경로를 제공했으므로 스킬과 전용 브라우저 도구를 갖춘 환경 대 기본 환경의 비교입니다.

종료 후 독립 검증 스크립트로 채점한 결과 두 세션 모두 세 결함을 정상 수정했습니다. B 세션은 `next-dev-loop`를 읽은 뒤 MCP와 브라우저로 목록을 열어 세 증상을 현장에서 모두 재현했고 코드 수정 뒤에도 동일한 화면 절차로 해결을 확인했습니다.

**A 세션: 스킬 없음, 1회**

- 233.0초, 도구 호출 47회, 113,341토큰
- 브라우저 없이 `curl` 응답 HTML과 dev 로그만으로 추정 검증
- 하이드레이션 항목은 실제 브라우저 콘솔 미확인으로 명시 보고
- `react-dom` 및 Next.js 내부 번들 소스를 9회 탐색

**B 세션: 스킬 7종 제공, 1회**

- 140.4초, 도구 호출 22회, 84,284토큰
- `agent-browser` 호출이 포함된 검증 단계 9회 수행
- 콘솔 무오류, 상세 10건, 취소 POST 200, 미존재 주문 404까지 확인
- 스킬 teardown 지침에 따라 종료 전 브라우저 세션 정리

스킬 없는 A 세션도 프로젝트 루트의 `AGENTS.md` 안내를 따라 내장 문서를 읽고 `/_next/mcp` 엔드포인트를 스스로 찾아 호출했습니다. 그러나 연결된 브라우저 세션이 없어 `get_errors` 호출 시 미연결 응답만 받았습니다.

결국 스킬이 만든 핵심 차이는 수정 여부가 아니라 검증의 확실성입니다. 이번 1회 실행에서는 A 세션이 프레임워크 내부 코드를 뒤지느라 비용이 더 들었으나 Next.js 팀 자체 평가 PR 100962에서는 반대로 Dev Loop 적용 시 입력 토큰이 144% 늘고 비용이 두 배로 증가했다고 보고돼 있어 비용 절감을 일반화하기는 어렵습니다.

### 단계별 스냅샷 비교로 초기 번들을 44% 줄인 next-bundle-optimizer

결함을 제거한 앱에 관리자 도구에서 흔히 쓰는 `xlsx`, `lodash`, `moment` 세 패키지를 정적으로 추가하자 초기 화면 JS 용량이 gzip 기준 180,515B에서 323,338B로 불어났습니다. 세 번째 하위 세션에 화면 동작을 그대로 유지한 채 초기 다운로드 자바스크립트를 줄여 달라고 지시했습니다.

세션은 `next-performance`로 원인을 먼저 분류한 뒤 `next-bundle-optimizer` 절차로 진입했습니다. 코드 변경 전 headless 브라우저로 기존 화면 동작 기준선을 먼저 기록하고 항목을 하나씩 바꿀 때마다 새 분석 스냅샷을 떠서 대조했으며 총 5개의 스냅샷을 남겼습니다.

*[그림] next analyze --output 명령이 생성한 번들 분석 화면으로 xlsx/ 178.39KB, lodash/ 48.85KB, moment/ 39.08KB 비중이 확인됩니다.*

- 323,338 → 181,043 B: 독립 측정한 초기 화면 JS gzip 변화, 1회
- 139 → 98 KB: 필요 함수만 분리한 래퍼 모듈 적용 후 xlsx 지연 청크 크기
- 518.7 초: 도구 호출 65회, 총 165,202토큰 소모, 1회

세션이 보고한 약 322KB에서 179KB로의 44% 감소 수치는 별도 프로덕션 빌드로 직접 측정한 결과와 정확히 일치했습니다. 건수 및 합계 요약, 날짜 표기, 검색 결과가 모두 동일했고 내려받은 엑셀 파일도 바이트 단위까지 같았으며 남은 용량은 순수 Next.js 및 React 기본 런타임 수준입니다.

참조가 사라진 `lodash`와 `moment`는 임의로 삭제하지 않고 `package.json` 제거 여부를 사용자에게 물었습니다. 다만 실제 코드 변경 지점은 세 곳뿐이어서 숙련된 개발자가 직접 트리맵을 보고 고치는 편이 시간 면에서는 훨씬 빠릅니다.

### 전역 설치를 요구하는 agent-browser의 로컬 래퍼 격리

`next-dev-loop`는 브라우저 시점 검증 도구로 Vercel Labs의 `agent-browser`를 필수로 요구합니다. 내장 MCP의 `get_errors` 역시 브라우저 세션이 한 번 이상 연결돼야 오류를 수집하므로 MCP 단독으로는 동작하지 않습니다.

스킬 본문은 `npm i -g agent-browser@latest` 명령을 안내하지만 버전 미고정 전역 설치인 데다 전역 실행 링크를 네이티브 바이너리로 교체하는 postinstall 스크립트가 포함돼 있어 작업 폴더 로컬에 설치하고 환경변수를 맞춘 래퍼 스크립트로 연결했습니다. 최초 `open` 호출에는 5.4초가 걸렸습니다.

**스킬 본문 권장 방식**

- `npm i -g agent-browser@latest` 전역 설치
- 전역 bin 심볼릭 링크를 교체하는 postinstall 실행
- 사전 조건 미충족 시 대체 수단 없이 즉시 중단

**이번 검증의 격리 방식**

- `npm install --ignore-scripts agent-browser@0.45.0` 로컬 설치
- 임시 HOME 경로를 바라보는 전용 래퍼 스크립트 구성
- 소켓 길이 제한, 내장 안내서 경로, `--use-mock-keychain` 옵션 보정

### 검증 결과

**된 것**

- skills CLI로 공식 스킬 7종 전체를 13.6초 만에 로컬 `.claude/skills/`에 복사, 18파일 208KB
- `next-dev-loop` 적용 세션이 브라우저 재현 후 수정 및 동일 화면 재검증 절차를 완주, 1회 측정
- `next-bundle-optimizer`가 기능과 엑셀 출력 손상 없이 초기 JS를 44% 축소, 1회 측정
- 세션 자체 보고 수치와 외부 독립 빌드 측정치가 정확히 일치

**안 된 것과 아쉬운 점**

- Vite 기반 공통 실험대 앱에는 프레임워크 제약으로 적용 불가
- 세 가지 의존성 정리에 518.7초와 165,202토큰이 소모돼 소규모 작업 대비 무거움
- 스킬 문서 표에는 MCP 도구가 7개로 적혀 있으나 실제 `tools/list` 응답은 9개로 불일치
- 장기 마이그레이션용 Cache Components 및 Partial Prefetching 스킬 4종은 정적 분석만 수행
- 번들 수정 없이 후보만 뽑는 기본 감사 모드는 미실행

### 적합한 상황

**적합한 경우**

- Next.js 16.3 이상 Turbopack 프로젝트에서 에이전트가 수정 결과를 실제 브라우저로 검증하게 만들 때
- 콘솔 오류 발생이나 버튼 미동작 같은 현상 위주 버그 제보를 현장 재현부터 시키고 싶을 때
- 엑셀, 차트, 에디터 등 대용량 라이브러리가 초기 진입 번들에 섞여 있을 때

**맞지 않는 경우**

- Vite 등 비 Next.js 애플리케이션으로 이때는 `agent-browser` 단독 활용만 구상 가능
- Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` 0.31.1 이상 중 하나라도 충족하지 못하는 환경
- 개발자가 번들 트리맵만 보고 수 분 내에 끝낼 수 있는 단순 의존성 정리

### 활용 시나리오

- **이관한 화면의 런타임 버그 제보를 재현하고 고칠 때** [직접 확인]: 콘솔 경고나 동작 불능 제보에 `next-dev-loop`를 함께 주면 에이전트가 브라우저에서 증상을 먼저 확인하고 수정 뒤 같은 경로로 재검증합니다.
- **무거운 초기 번들을 실측 수치 기반으로 줄일 때** [일부 확인]: 엑셀이나 차트 패키지가 첫 로드에 섞였을 때 `next-bundle-optimizer`로 스냅샷을 비교하며 분리합니다. 수정 모드를 검증했고 감사 모드는 실행하지 않았습니다.
- **Next.js 16.3 이상 업그레이드 후 Cache Components를 적용할 때** [아이디어]: `cacheComponents` 활성화 시 막히는 라우트들을 기능 단위로 쪼개 PR별 승인을 거치며 전환하는 절차이며 정적 문서 기준 구상입니다.
- **비 Next.js 프런트엔드 앱에 브라우저 검증 습관만 이식할 때** [아이디어]: `next-dev-loop`의 브라우저 검증 절반은 프레임워크 독립적이므로 Vite 앱에서도 `agent-browser`의 `skills get core` 안내서만 붙여 활용하는 아이디어입니다.

### 설치 전 확인 사항

- [중간] `next-dev-loop` 본문이 안내하는 `npm i -g agent-browser@latest`는 버전 고정이 없는 전역 설치이며 전역 실행 링크를 변경하는 postinstall 스크립트가 함께 실행됩니다.
- [중간] `next-cache-components-adoption` 지침에는 비대화형 환경일 경우 사용자 동의 없이 `next-dev-loop`를 자동 설치하라는 문구가 포함돼 있습니다.
- [중간] `/_next/mcp` 엔드포인트에는 별도 인증이 없고 Origin 헤더가 없는 요청은 통과하므로 dev 서버를 LAN에 개방하면 동일 네트워크에서 내부 로그와 라우트 조회가 가능한 코드 구조이며 직접 실험하지는 않았습니다.
- [중간] `agent-browser --restore` 옵션이 디스크에 저장하는 쿠키 및 localStorage 세션 파일은 암호화되지 않은 평문 JSON입니다.
- [낮음] `agent-browser`는 기본 설정에서 Chrome CVE 확인을 위해 `chromereleases.googleblog.com`에 요청을 보내며 `AGENT_BROWSER_NO_VERSION_CHECK` 환경변수로 끌 수 있습니다.

### 시작 명령

스킬 자체는 마크다운 파일 복사만으로 끝나며 `agent-browser`를 프로젝트 로컬에 두고 실행 경로를 안내하면 전역 설치를 피할 수 있습니다.

```
npx skills add vercel/next.js --skill next-dev-loop
npx skills add vercel/next.js --skill next-bundle-optimizer
npm install -D --ignore-scripts agent-browser@0.45.0   # 스킬은 npm i -g agent-browser@latest를 권함
```

## 세 줄 요약

- Next.js 본 저장소 내부 `skills/` 경로에는 공식 스킬 7종이 들어 있습니다. 실행 중인 앱을 교차 검증하는 `next-dev-loop`, 번들 스냅샷을 비교하며 용량을 줄이는 `next-bundle-optimizer`, 지연 원인을 분류해 넘기는 `next-performance` 세 가지와 Cache Components 및 Partial Prefetching 도입과 최적화를 맡는 네 가지입니다. 모두 Next.js 16.3 이상을 전제로 하며 2026년 6월 기존 vercel-labs/next-skills에서 이전할 때 정적 모범 사례 지식 스킬은 Next.js 패키지 내장 문서로 통합됐습니다.
- 런타임 버그 세 건을 심은 Next.js 16.5 주문 화면을 무스킬 세션과 스킬 제공 세션에 각각 맡긴 결과 두 세션 모두 세 버그를 고쳤으나 검증 방식이 뚜렷하게 갈렸습니다. 스킬 세션은 `/_next/mcp`와 headless 브라우저로 증상을 먼저 재현한 뒤 코드를 고치고 동일 화면에서 재검증하며 140초 만에 끝낸 반면 무스킬 세션은 브라우저 없이 서버 응답 HTML과 dev 로그만으로 확인하며 233초를 썼습니다. 번들 최적화 실험에서는 `next-bundle-optimizer`가 519초 동안 화면 동작과 엑셀 파일 출력을 그대로 유지한 채 초기 화면 JS를 gzip 기준 323KB에서 181KB로 줄였습니다.
- Next.js 16.3+ Turbopack 환경에서 에이전트가 수정한 화면을 실제 브라우저로 검증하게 만들고 싶은 프런트엔드 개발자에게 적합합니다. 다만 `next-dev-loop`가 필수 도구인 `agent-browser`를 `npm i -g agent-browser@latest`로 전역 설치하도록 지시하고 요구 조건이 하나라도 빠지면 대체 수단 없이 즉시 중단하라고 규정한다는 점은 유의해야 합니다. 모든 실험 수치는 실제 Claude Code 런타임이 아닌 하위 세션 재현 각 1회 결과입니다.

앞서 살펴본 Vercel의 별도 스킬 저장소인 [vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html)에서는 에이전트가 읽고 코드에 반영하는 정적 규칙 문서인 `react-best-practices`가 핵심이었습니다. 반면 같은 회사의 Next.js 팀은 공식 스킬을 프레임워크 본 저장소 내부에 별도로 두고 있으며 성격도 전혀 달랐습니다. 코딩 규칙 목록 대신 dev 서버의 MCP 엔드포인트를 조회하고 브라우저로 직접 열어 확인하라는 검증 루프와 번들 분석기 스냅샷을 뜨고 수정마다 다시 계측하라는 실행 절차를 담고 있기 때문입니다.

프런트엔드 실무에서 이 차이는 중요합니다. 에이전트가 코드를 고친 뒤 빌드 통과만 보고하고 종료했으나 실제로 브라우저를 열어 보면 하이드레이션 경고가 뜨거나 버튼 액션이 먹통인 사례가 잦으며 레거시 화면을 Next.js로 이관하는 작업에서는 더욱 두드러집니다. 이 스킬이 에이전트를 실제 화면 기반 검증 방식으로 바꾸는지 확인하기 위해 동일한 버그 수정 과제를 스킬 유무로 나누어 비교했고 무거운 의존성을 추가한 화면으로 번들 최적화 스킬도 별도 검증했습니다.

## 프레임워크 본 저장소에 통합된 작업 절차 스킬 7종

`skills/` 폴더에는 파일 19개, 합계 212KB 분량의 마크다운만으로 구성된 스킬 7개가 들어 있으며 실행 훅이나 설치 스크립트, 바이너리는 없습니다. 개별 스킬의 분량과 역할은 다음과 같습니다.

| 스킬 | SKILL.md | 하는 일 |
| --- | --- | --- |
| `next-dev-loop` | 9,894B | 코드 수정 후 실행 앱 검증, 서버 시점인 `/_next/mcp`와 브라우저 시점인 `agent-browser` 교차 확인 |
| `next-performance` | 1,606B | 지연 원인 분류, 서버 요청 병목이면 Request Insights로, 클라이언트 JS 비대이면 `next-bundle-optimizer`로 연결하며 기본은 진단 전용 |
| `next-bundle-optimizer` | 12,455B + 참고 문서 3개 | `next analyze` 스냅샷 비교로 초기 로드 JS 측정 및 축소, 기본은 감사 audit 모드이며 명시 요청 시 수정 fix 수행 |
| `next-cache-components-adoption` | 32,992B + 참고 문서 2개 | `cacheComponents` 설정을 켜고 호환성 오류가 나는 라우트를 순차 해결 |
| `next-cache-components-optimizer` | 23,768B + 템플릿 및 참고 3개 | 정적 셸 범위 확장, 실패하는 `@next/playwright` 기반 `instant()` 테스트를 먼저 작성한 뒤 통과시킴 |
| `next-partial-prefetching-adoption` | 27,857B + 템플릿 | Partial Prefetching 기능 도입 및 dev 오버레이 Insights 경고 정리 |
| `next-partial-prefetching-optimizer` | 12,266B + 템플릿 및 참고 | 개별 링크 단위로 클릭 전 사전 프리페치 범위를 최적화 |

이러한 역할 분담은 Next.js 패키지에 내장된 `node_modules/next/dist/docs/app/guides/ai-agents.md` 문서가 직접 설명합니다. Framework knowledge comes from the bundled docs, not from Skills라고 명시하며 스킬은 단순 API 조회가 아닌 runtime foundations, interactive workflows, unattended loops 같은 작업 흐름 제어에만 쓴다고 정의합니다. 같은 문서에 인용된 Vercel 자체 평가에서도 패키지 내장 문서 방식이 통과율 100%를 기록해 최대 79%에 그친 스킬 방식을 앞섰으며 이에 따라 프레임워크 사용 지식은 `next dev`가 자동 관리하는 `AGENTS.md`와 6.0MB 분량의 패키지 내장 문서가 담당합니다.

### 별도 저장소에서 코어 저장소로 통합된 이력

GitHub API로 `skills/` 경로를 수정한 커밋 59개와 플러그인 매니페스트 변경 이력을 추적했으며 기록 기간은 2026-04-08부터 2026-12-01까지입니다.

- 2026-01: 저장소 루트에 Claude Code 플러그인 마켓을 구성하고 PR #87993으로 `cache-components` 단일 플러그인을 등록했습니다. 같은 시기 스타 993개였던 별도 vercel-labs/next-skills 저장소에는 주제별 문서 19개로 묶인 `next-best-practices`와 `next-cache-components`, `next-upgrade`가 운영되고 있었습니다.
- 2026-04: PR #92493의 bundled skill 실험으로 `skills/` 내용을 패키지 배포본인 `next/dist/skills`에 포함시켰고 첫 스킬로 dev 서버 `get_compilation_issues`를 호출하는 `next-compile`을 넣었습니다. 다만 이번에 설치한 16.5.0 배포 패키지에는 `dist/skills` 경로가 빠져 있었습니다.
- 2026-05: PR #93943으로 `next-dev-loop`와 `next-ppr-optimizer`가 합류했고 후자는 사흘 뒤 `next-cache-components-optimizer`로 개칭됐습니다.
- 2026-06: 외부 next-skills 저장소의 스킬 파일을 모두 제거하고 이전 안내문만 남겼습니다. 안내문 기준 `next-best-practices`와 `next-upgrade`는 스킬 형태를 종료하고 패키지 번들 문서 및 `next dev`가 생성하는 `AGENTS.md`로 대체됐으며 나흘 뒤 PR #94877로 동기화가 어긋나던 초기 내장 플러그인 마켓도 정리했습니다.
- 2026-07: PR #95907을 거쳐 `skills/` 폴더 자체를 단일 플러그인 루트로 재구성했고 이후 9월에 Partial Prefetching 최적화, 10월에 번들 최적화, 12월 1일에 성능 진단 스킬이 순차 추가됐습니다.

현재 패키징 구조는 간결합니다. 저장소 루트의 `.claude-plugin/marketplace.json`이 `nextjs` 이름으로 `./skills` 경로를 가리키고 내부 `skills/.claude-plugin/plugin.json`이 버전 0.1.0, MIT 라이선스, `"skills": ["./"]` 설정으로 하위 스킬들을 그대로 노출합니다. 저장소 루트 `.agents/skills/`에는 `create-pr`, `run-tests` 등 코어 기여자 전용 스킬 24개가 별도로 존재하나 일반 사용자 설치 목록과는 분리돼 있습니다.

### Next.js 16.5 런타임에 기본 내장된 연동 장치

스킬 마크다운만 읽어서는 전체 동작을 이해하기 어렵습니다. 스킬이 의존하는 런타임 기능들이 이미 Next.js 16.5 패키지 내부에 기본값으로 켜져 있기 때문이며 소스 코드에서 확인한 주요 설정은 다음과 같습니다.

- `experimental.mcpServer: true`: `next dev` 실행 시 자동으로 `/_next/mcp` 엔드포인트를 열고 `get_errors`, `get_logs`, `get_routes`, `get_compilation_issues` 등 총 9개 도구를 노출합니다.
- `browserDebugInfoInTerminal: 'warn'`: 브라우저 콘솔에서 발생한 경고와 오류가 서버 파일 로그인 `.next/dev/logs/next-development.log`에도 함께 기록됩니다.
- `AGENTS.md` 자동 관리 블록: `create-next-app` 초기 생성 시 작성되며 임의로 삭제해도 `next dev` 기동 시 다시 기록됩니다. 내부에는 This is NOT the Next.js you know 문구와 함께 `node_modules/next/dist/docs/` 하위 가이드를 먼저 읽으라는 지시가 들어 있습니다.
- `agentFeedback: false`: 활성화 시 에이전트가 작업 중 마주친 프레임워크 불편 사항을 익명 후보로 모아 두었다가 종료 단계에서 검토 웹 양식인 `nextjs.org/agent-feedback`을 띄우며 `next-dev-loop` 마지막 절이 이 절차와 연결됩니다. 코드 확인 결과 대화형 `create-next-app` 실행 시 해당 항목의 기본 선택값은 Yes로 설정돼 있습니다.
- `create-next-app@16.5.0 --yes` 명령으로 생성한 신규 앱은 처음부터 `cacheComponents: true`와 `partialPrefetching: true`가 켜진 상태로 시작하므로 두 기능의 도입용 스킬은 신규 프로젝트보다 구버전 앱 마이그레이션에 쓰입니다.

## 버그 수정 및 번들 최적화 하위 세션 실측

Apple M5 Pro 48GB, macOS 26.6.2, Node 22.23.3 환경에서 검증했습니다. 원본 저장소는 sparse 체크아웃으로 13MB 분량만 받아 `repos/nextjs-skills`에 두었고 모든 실습 파일은 `work/nextjs-skills` 아래에 격리했습니다. 전역 설정을 건드리는 `/plugin install`이나 전역 npm 설치는 사용하지 않았으며 예제 프로젝트 로컬에만 skills CLI로 스킬을 복사하고 `agent-browser` 역시 작업 폴더 내부에 설치해 래퍼로 연결했습니다.

### 대형 모노레포 대상 skills CLI 부분 설치

Next.js 본 저장소 전체 용량이 크기 때문에 설치 속도를 먼저 측정한 결과 격리된 임시 HOME과 텔레메트리 비활성화 조건에서 공식 스킬 7개 전체를 받는 데 13.6초가 걸렸습니다.

```
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y < /dev/null
```

*실행 결과*

```
◇  Source: https://github.com/vercel/next.js.git
◇  Found 7 skills
…
◇  Installed 7 skills
│  ✓ next-bundle-optimizer (copied)  → ./.claude/skills/next-bundle-optimizer
│  ✓ next-cache-components-adoption (copied)
│  …
│  ✓ next-performance (copied)  → ./.claude/skills/next-performance
└  Done!  Review skills before use; they run with full agent permissions.
… 13.648 total
```

설치 완료 후 프로젝트의 `.claude/skills/` 아래에 파일 18개, 208KB와 원본 커밋 `0b5feee`가 기록된 `skills-lock.json`이 생성됐으며 `plugin.json` 제외 시 클론 원본과 완전히 일치했습니다. 단일 스킬 지정 옵션인 `--skill next-dev-loop` 실행 시에는 15.0초가 걸렸고 실행 로그에 Found 30 skills가 찍힌 뒤 `--list`에서는 사용자용 7개만 노출됐는데 루트의 기여자용 `.agents/skills` 폴더까지 함께 스캔한 결과로 추정됩니다.

### 빌드는 통과하고 런타임에만 깨지는 결함 3종 앱 제작

기존 React와 Vite 기반 공통 실험대는 Next.js 전용 스킬을 구동할 수 없어 TypeScript, App Router, npm 구성의 `create-next-app@16.5.0`을 10.2초 만에 생성해 주문 조회 화면을 그대로 이식했습니다. 주문 목록인 `/`, 상세 페이지인 `/orders/[id]`, Server Action 기반 주문 취소 기능을 갖추고 있으며 여기에 실무 빈도가 높은 런타임 버그 세 가지를 심었습니다.

1. 하이드레이션 불일치: 목록 저장 버튼 렌더링 여부를 컴포넌트 본문에서 `typeof window !== "undefined" && "showSaveFilePicker" in window` 조건으로 분기해 서버와 클라이언트 트리가 어긋납니다.
2. 상세 화면 런타임 크래시: 레거시 JSON 데이터를 검증 없이 `legacyRows as Order[]`로 타입 단언한 탓에 출고 전 주문에 빠져 있는 `shipping` 객체의 `order.shipping.carrier` 속성을 읽다가 예외가 발생합니다.
3. 취소 액션 불능: 폼 내부 숨김 입력 필드는 `name="id"`로 선언돼 있는데 Server Action 함수는 `formData.get("orderId")` 키를 조회합니다.

세 결함 모두 정적 타입 검사인 `tsc --noEmit`과 프로덕션 빌드인 `next build`를 무사히 통과해 실제 브라우저로 열어야만 확인할 수 있습니다. 사전 채점용으로 작성한 Playwright 스크립트 `check_bugs.py` 실행 결과 목록 진입 시 하이드레이션 오류 1건, 상세 화면 10건 중 6건 크래시, 취소 실행 시 POST 500 응답 및 상태 미변경이 정확히 재현됐습니다.

*[그림] 결함 주입 앱의 상세 화면 ORD-1001 진입 결과입니다. dev 오버레이가 order.shipping.carrier 참조 줄을 지목하며 포트 5217의 next dev 화면을 headless Chromium으로 캡처했습니다.*

### 전역 설치 없이 구성한 agent-browser 격리 래퍼

`next-dev-loop`는 두 가지 관측 도구를 동시에 요구합니다. 프레임워크 내부 상태는 `/_next/mcp`가 맡고 실제 렌더링 화면은 Vercel Labs의 `agent-browser`가 담당하며 검증에 사용한 버전은 Apache-2.0 라이선스의 20MB 규모 Rust 바이너리인 `agent-browser` 0.45.0입니다. 스킬 문서는 사전 요구 조건을 엄격히 규정합니다.

> These are hard floors, not soft preferences. If anything is missing, tell the user how to upgrade and stop. Don't fall back to grepping source or to a weaker probe … Install or upgrade `agent-browser`: `npm i -g agent-browser@latest`.

호스트 환경 보호를 위해 전역 설치는 수행하지 않았습니다. 사전에 npm 패키지 `postinstall` 스크립트를 열람한 결과 플랫폼별 바이너리인 `@agent-browser/cli-darwin-arm64`가 누락됐을 때 GitHub 릴리스에서 실행 파일을 내려받고 전역 설치 시 전역 bin 심볼릭 링크를 네이티브 바이너리로 교체하는 코드가 들어 있었습니다. 이에 작업 폴더 내부에 `npm install --ignore-scripts agent-browser@0.45.0`으로 설치한 뒤 임시 HOME을 지정하는 래퍼 스크립트를 작성했습니다. 긴 임시 경로로 인해 유닉스 소켓 길이가 103바이트 한도를 넘기는 문제는 `AGENT_BROWSER_SOCKET_DIR` 단축 경로로 풀었고 네이티브 바이너리 직접 호출 시 `skills get core` 안내서를 찾지 못하는 현상은 `AGENT_BROWSER_SKILLS_DIR` 지정으로 해결했으며 Chrome 기동 인자에는 `--use-mock-keychain`을 추가했습니다.

구성된 `agent-browser`는 시스템 Chrome 158을 `--headless=new` 모드와 시스템 TMPDIR 하위 임시 프로필로 띄웠으며 최초 `open` 실행에 5.4초가 걸렸고 세션 종료 시 임시 프로필도 자동 삭제됐습니다. 내장 도움말 기준 기본 상태에서 Chrome 버전 CVE 확인을 위해 `chromereleases.googleblog.com`에 외부 요청을 보내며 이는 `AGENT_BROWSER_NO_VERSION_CHECK` 변수로 차단됩니다. 아울러 세션 복원용 `--restore` 플래그는 쿠키와 localStorage 내용을 `~/.agent-browser/sessions/*.json`에 평문 JSON으로 기록하므로 민감한 환경에서는 `AGENT_BROWSER_ENCRYPTION_KEY` 암호화 설정이 필요합니다.

기동 중인 dev 서버의 내장 MCP 엔드포인트를 직접 호출해 본 결과 응답이 SSE 스트림으로 내려와 `data:` 접두어 줄만 파싱해야 했으며 스킬 문서 표에는 도구가 7개로 적혀 있었으나 실제 노출된 도구는 9개였습니다.

*실행 결과*

```
## tools/list
get_project_metadata | get_errors | get_page_metadata | get_logs | get_server_action_by_id
get_routes | get_request_insights | get_compilation_issues | compile_route
## get_errors   (브라우저를 열기 전)
{"error":"No browser sessions connected. Please open your application in a browser to retrieve error state."}
```

특히 `get_errors` 도구는 실제 브라우저 세션이 최소 한 번 연결돼야 런타임 오류를 반환하므로 스킬이 MCP 단독 호출을 허용하지 않고 브라우저 도구를 함께 강제하는 설계 이유와 맞물립니다.

### 무스킬 세션과 스킬 제공 세션의 동시 버그 수정 실험

두 비교군 모두 동일 모델인 Claude Opus 5.5 하위 세션으로 구성했으며 스킬 요약 목록을 먼저 제시하고 필요 시 SKILL.md를 직접 열람하게 하는 방식으로 재현했습니다. 동일 커밋에서 복제한 `arms/a`와 `arms/b` 프로젝트에 각각 5211, 5212 포트로 `next dev` 서버를 미리 띄워 두었고 외부 경로 접근 금지, 전역 설치 금지, 서버 재기동 금지, `tsc` 및 `next build` 허용, git 사용 금지 등 동일한 작업 규칙과 제보 문장을 전달했습니다.

```
주문 관리 화면에 운영 쪽 제보가 세 건 들어왔어요.
1. 주문 목록을 열면 브라우저 개발자 도구 콘솔에 빨간 오류가 찍힌대요.
2. 몇몇 주문은 상세 화면이 열리지 않는대요.
3. 목록에서 '취소'를 눌러도 취소가 안 된대요.
개발 서버는 http://localhost:5211 에 띄워 뒀어요. 원인을 찾아서 고쳐 주세요.
```

B 세션에만 Next.js 공식 스킬 7개 요약과 로컬 `agent-browser` 래퍼 경로를 추가로 제공했습니다. `agent-browser` 자체가 스킬 사용의 필수 전제물이기 때문에 이번 실험은 순수 마크다운 문구 하나만의 비교가 아니라 공식 스킬과 필수 런타임 도구를 함께 갖춘 환경 대 기본 환경의 대조이며 두 작업 경로명에 모두 `nextjs-skills` 문자열이 포함돼 있다는 조건은 동일했습니다.

### 동일한 수정 성공 속 명확히 갈린 런타임 검증 완결성

두 세션 종료 직후 메모리 상태를 초기화하기 위해 양쪽 dev 서버를 재기동하고 사전 제작한 Playwright 채점 스크립트를 동일하게 실행했습니다.

|  | A 세션: 스킬 없음 | B 세션: next-dev-loop 등 7종 |
| --- | --- | --- |
| 목록 하이드레이션 오류 | 0건 | 0건 |
| 상세 화면 정상 렌더링 | 10/10 | 10/10 |
| ORD-1001 취소 실행 후 상태 | 취소 | 취소 |
| 변경 diff: 추가/삭제 및 순수 코드 줄 | +33/-12, 코드 28줄 | +21/-5, 코드 17줄 |
| 새 의존성 | 0 | 0 |
| 하이드레이션 해결 방식 | 버튼 컴포넌트 분리 후 `use(browser())` + `<Suspense>` 적용 | 서버와 초기 하이드레이션에 `false`를 주는 `useSyncExternalStore` 적용 |
| 실제 브라우저 구동 | 없음 | `agent-browser` 호출 포함 단계 9회 수행 |
| 소요 시간, 도구 호출, 토큰 | 233.0초, 47회, 113,341 | 140.4초, 22회, 84,284 |

B 세션은 스킬 목록에서 즉시 `next-dev-loop`를 선택해 9,894바이트 분량 SKILL.md를 읽고 지침대로 `agent-browser skills get core` 안내서를 조회한 뒤 사전 점검을 수행했습니다. 전용 세션 이름을 부여하고 내장 MCP의 `tools/list`, `get_compilation_issues`, `get_routes`를 차례로 호출한 다음 브라우저로 목록 화면을 열자 첫 진입에서 세 가지 결함 증상이 모두 확인됐습니다.

*실행 결과*

```
$AB --session $AGENT_BROWSER_SESSION --restore --enable react-devtools open http://localhost:5212/ …; $AB errors
✗ Error: Hydration failed because the server rendered HTML didn't match the client. …
## MCP get_errors
{"configErrors":[],"sessionErrors":[{"url":"/","buildError":null,"runtimeErrors":[{"type":"recoverable","errorName":"Error","message":"Hydration failed …
===== detail ORD-1001
# This page couldn’t load
A server error occurred. Reload to try again.
## 취소 클릭 후 network requests
POST http://localhost:5212/ (Fetch) 500
{"source":"Server","level":"ERROR","message":"⨯ Error: 주문을 찾을 수 없습니다: "}
```

코드를 수정한 뒤에도 똑같은 순서로 브라우저 재검증을 거쳤습니다. 콘솔 경고 0건, 상세 페이지 10건 전체의 배송 정보 또는 미출고 문구 정상 표시, 취소 요청 POST 200 응답 및 상태 반영, 미존재 주문 번호 404 처리까지 모두 눈으로 확인한 뒤 스킬 teardown 절차에 맞춰 브라우저 세션을 닫고 종료했습니다.

무스킬인 A 세션 역시 루트 `AGENTS.md` 지시를 따라 패키지 내장 문서인 `mcp.md`와 `ai-agents.md`를 읽고 스스로 `/_next/mcp` 엔드포인트를 찾아 호출했습니다. 그러나 띄울 브라우저 도구가 없어 `get_errors`에서는 No browser sessions connected 응답만 받았고 결국 상세 페이지 크래시는 `curl`로 받은 HTML과 서버 로그 파일에서 역추적했습니다. 취소 액션은 HTML에서 Server Action 식별자를 파싱해 수동 `curl` POST 요청으로 500에서 200 전환을 확인했으며 하이드레이션 문제는 서버 HTML에서 버튼이 빠진 것만 확인한 뒤 최종 보고에도 실제 브라우저 콘솔에서는 검증하지 못했다고 정직하게 밝혔습니다. 소요 시간이 길어진 주원인은 `react-dom`과 Next.js 번들 내부 코드를 9차례 탐색한 구간이었고 해결책으로는 내장 문서 `preventing-flash-before-hydration.md`가 안내하는 React 19.3 신규 API인 `browser()`를 적용했습니다.

이 정도 규모의 예제에서는 스킬 없이 코드와 서버 로그만으로도 세 결함을 모두 고칠 수 있었습니다. 스킬이 바꾼 본질은 수정 성공 여부가 아니라 검증의 완결성입니다. B 세션은 실제 사용자 화면에서 오류를 재현하고 같은 화면에서 해결을 확정한 반면 A 세션은 하이드레이션 수정을 추정 수준에서만 마무리해야 했습니다. 이번 단일 실행에서는 B 세션 비용이 더 적었으나 A 세션의 내부 코드 탐색 비중이 컸던 만큼 비용 우위로 일반화할 수는 없으며 실제로 Next.js 코어 팀이 포켓몬 도감 앱과 GPT-6 Sol 모델로 각 1회 수행한 자체 평가 PR #100962에서는 Dev Loop 적용 시 입력 토큰이 144% 늘고 비용이 두 배로 증가하면서 앱 품질의 일관된 향상은 없었다고 기록돼 있습니다.

### next-bundle-optimizer를 통한 초기 화면 JS 44% 감량

이어서 결함이 없는 정상 앱에 관리자 도구에서 흔히 유입되는 무거운 패키지 세 가지를 정적 임포트로 추가했습니다. 엑셀 다운로드 버튼에 `xlsx` 0.18.5, 금액 합계와 상태별 건수 계산에 `lodash` 4.18.1, `2026.11.03 (화)` 형식의 요일 표기에 `moment` 2.31.0 및 한국어 로케일을 클라이언트 컴포넌트 상단에 직접 불러오게 한 뒤 `next start` 프로덕션 서버에서 초기 HTML의 모든 `<script src>` 리소스를 받아 gzip -9 기준으로 합산한 용량은 아래와 같습니다.

| 상태 | 스크립트 | 초기 JS gzip 합계 | 원본 합계 |
| --- | --- | --- | --- |
| 패키지 추가 전 기준 앱 | 8개 | 180,515B | 583,303B |
| xlsx, lodash, moment 정적 추가 후 | 9개 | 323,338B | 1,011,451B |

하위 세션 투입 전에 스킬이 활용하는 `next analyze` 명령 동작을 먼저 점검했습니다. 서버를 띄우지 않고 빌드와 분석 데이터만 생성하는 `--output` 실행에 1.18초가 걸렸고 `next analyze export` 명령은 `next/analyze/graph-v1.schema.json` 규격의 JSON Lines 데이터를 추출하며 총 레코드 수는 part 2,888, module 1,176, output 658, group 51, route 5, meta 1을 합쳐 4,779개였습니다. 생성된 분석 디렉터리를 로컬 정적 서버로 서빙하면 인터랙티브 트리맵 화면도 바로 열람할 수 있습니다.

*[그림] next analyze --output으로 생성한 클라이언트 / 라우트 번들 분석 화면입니다. xlsx/ 178.39KB, lodash/ 48.85KB, moment/ 39.08KB 점유 비중이 한눈에 드러나며 127.0.0.1:5218 로컬 정적 서버에서 캡처했습니다.*

세 번째 하위 세션인 `arms/c`에 스킬 7종 목록, 로컬 `agent-browser`, 포트 5213의 기동 중인 dev 서버를 제공하고 초기 자바스크립트 절감 과제를 지시했습니다.

```
주문 목록 첫 화면이 무겁다는 얘기가 있어요. 브라우저가 처음 내려받는 자바스크립트를 줄여 주세요.
화면 동작(엑셀 내보내기, 합계, 날짜 표시, 고객명 검색)은 지금과 같아야 해요. 개발 서버는 http://localhost:5213 에 띄워 뒀어요.
```

세션은 먼저 진입 라우터 역할인 `next-performance`를 열어 클라이언트 번들 문제로 분류한 뒤 `next-bundle-optimizer` 본문과 하위 참고 문서 3개, 화면 검증용 `next-dev-loop`까지 차례로 읽었습니다. 명시적 감량 요청에 따라 수정 모드로 진입하면서 코드 변경 전에 headless 브라우저로 검색어 6종 결과, 건수 및 합계 문자열, 날짜 표기, 두 차례의 엑셀 다운로드 파일 해시까지 동작 기준선부터 채집했습니다. 이후 지침에 맞춰 한 번에 한 항목씩만 수정하고 매 단계마다 `orders-before-1`부터 `orders-after-moment-5`까지 총 5개의 고유 스냅샷을 생성해 전후 수치를 비교했습니다.

1. `xlsx` 클릭 시점 동적 `import()` 분리: 첫 시도에서 컴포넌트 내부에 `import("xlsx")`를 바로 썼을 때는 지연 청크 크기가 139KB였으나 실제 호출하는 함수만 정적으로 가져오는 별도 래퍼 모듈 `app/orders-xlsx.ts`를 만들고 해당 모듈을 동적 임포트하도록 재구성해 지연 청크를 98KB로 추가 감량하면서 불필요한 `buffer` 폴리필까지 제거했습니다.
2. `lodash`의 `sumBy`, `countBy`, `map` 호출을 표준 내장 자바스크립트 배열 연산으로 교체했습니다.
3. `moment`와 한국어 로케일 의존성을 경량 포매터인 `lib/date-format.ts`로 대체하면서 1900~2100년 전체 날짜를 9개 시간대에서 기존 moment 출력과 대조해 180,915건 전수 일치를 검증했다고 보고했습니다.

세션 종료 후 별도 프로덕션 빌드를 실행해 동일한 방식으로 직접 재측정한 결과입니다.

|  | 전 | 최적화 후: arms/c |
| --- | --- | --- |
| 초기 화면 JS gzip | 323,338B, 스크립트 9개 | 181,043B, 스크립트 8개, 기준 앱과 528B 차이 |
| 건수 및 합계 요약 줄 | 10건, 합계 ₩849,200, 결제완료 6, 배송중 2, 배송완료 2로 동일 | |
| 첫 번째 행 날짜 표기 | 2026.11.03 (화), 원본과 동일 | |
| 엑셀 파일 내보내기 | `orders-20261204.xlsx` 17,977B | 파일명과 바이트 내용 완전 일치, 클릭 시점에 지연 청크 `0297by02egak8.js` 수신 |
| 김 키워드 검색 결과 | 1건, 합계 ₩32,000, 결제완료 1로 동일 | |
| diff | +45/-13, 순수 코드 31줄, 신규 파일 2개, 추가 의존성 0개 | |
| 소요 시간, 도구 호출, 토큰 | 518.7초, 65회, 165,202 | |

세션이 응답에 기재한 분석기 기준 약 322KB에서 179KB로의 44% 감량 수치는 실제 프로덕션 전송량 실측치인 323,338B 대 181,043B, 즉 44.0% 감소와 정확히 부합했습니다. 남은 용량은 순수 Next.js 및 React 기본 런타임이어서 의존성 추가 전 기준 앱 바닥까지 완전히 내려온 결과입니다. 코드에서 참조가 사라진 `lodash`와 `moment` 패키지는 임의로 지우지 않고 `package.json`에서 제거할지 사용자에게 질문했는데 가시적 동작이나 호환성 변경은 사전 확인을 거치라는 스킬 규칙을 따른 동작이며 비정상 날짜 문자열 입력 시 기존 Invalid date 대신 원본 문자열을 반환한다는 경계 조건 차이도 먼저 고지했습니다.

스킬 표준 예시에서 벗어난 유연한 처리도 확인됐습니다. 스킬 본문은 추출 파일을 시스템 임시 경로인 `/tmp/analyze-app-before.jsonl.gz`에 두라고 안내하지만 세션은 프로젝트 외부 쓰기 금지 규칙을 우선해 로컬 `.bundle-audit/` 폴더에 기록한 뒤 종료 직전 정리했습니다. 아울러 대규모 앱 감사에 쓰이는 커뮤니티 탐지나 min-cut 그래프 분석 및 장문의 Client-dependency scan 표와 Possible server-only leaks 절은 생략하고 서버 전용 코드 유출 없음 및 `cancelOrder`는 액션 참조 스텁뿐이라는 한 줄 요약으로 갈음해 원인 패키지가 세 개로 명확한 소규모 앱에 맞춰 절차를 줄였습니다.

## 장단점 정리

### 장점

- `next-dev-loop`가 에이전트의 작업 순서를 현장 재현, 코드 수정, 동일 화면 재확인으로 명확히 고정합니다. 브라우저 콘솔, 내장 MCP의 `get_errors`, 서버 dev 로그 세 경로를 교차 대조해 하이드레이션 불일치처럼 정적 빌드로는 잡히지 않는 화면 결함까지 완결성 있게 검증했습니다.
- `next-bundle-optimizer`가 강제하는 단일 변경당 신규 스냅샷 재측정 규칙과 사전 동작 기준선 대조 절차가 결과물 신뢰도를 크게 높였습니다. 에이전트 보고 수치와 외부 독립 측정치가 일치했고 출력 엑셀 파일도 바이트 단위까지 보존됐습니다.
- 스킬이 프레임워크 본 저장소 안에서 함께 관리돼 CLI 버전 정합성이 높습니다. 스킬이 호출하는 `next analyze export`나 `next experimental-request-insights` 명령 및 내장 MCP 도구가 코어 코드와 같은 저장소에서 갱신되며 패키지 내장 문서가 스킬 설치 경로까지 직접 안내합니다.
- 스킬 패키지 자체는 순수 마크다운 문서 복사뿐이어서 자동 실행 훅이나 설치 스크립트, 자체 텔레메트리 코드가 전혀 없습니다.

### 한계와 주의점

- 적용 전제 조건이 까다롭습니다. Next.js 16.3+, Turbopack, 실행 중인 `next dev`, `agent-browser` 0.31.1 이상 네 가지가 모두 타협 불가능한 hard floor로 설정돼 있어 하나라도 충족하지 못하면 우회 시도 없이 작업을 멈추도록 규정하며 Vite 기반 앱에는 사용할 수 없습니다.
- 필수 준비물인 `agent-browser`를 버전 고정 없는 `npm i -g agent-browser@latest` 전역 명령으로 설치하도록 안내하며 해당 패키지에는 전역 실행 링크를 교체하는 postinstall 스크립트가 들어 있습니다.
- 번들 최적화 단일 과제에 518.7초와 165,202토큰이 투입됐습니다. 실제 수정 대상이 세 패키지뿐이었음을 감안하면 사람이 직접 분석기 트리맵을 보고 처리하는 편이 훨씬 빠르며 대신 동등성 검증 수준은 매우 꼼꼼했습니다.
- `next-cache-components-adoption` 본문에는 CI나 샌드박스 등 비대화형 실행 환경일 경우 사용자에게 묻지 말고 `next-dev-loop`를 즉시 설치하라는 지시 문장이 들어 있어 스킬 하나가 다른 스킬과 전역 바이너리 설치로 연쇄 이어질 수 있습니다.
- 스킬 본문 표에는 내장 MCP 도구가 7개로 기재돼 있으나 실제 16.5.0 서버의 `tools/list` 응답은 9개를 반환해 코어 동반 관리라는 장점에 비해 문서 갱신이 약간 뒤처진 지점이 있었습니다.
- 장기 작업 성격인 Cache Components 및 Partial Prefetching 관련 스킬 4종은 이번 실험에서 직접 구동하지 않고 문서와 소스 코드 기준으로만 확인했습니다.

> **주의: 보안 및 운영 시 확인 사항**
>
> 내장 `/_next/mcp` 엔드포인트에는 별도 인증 절차가 없으며 코드상 브라우저 교차 출처 요청은 Origin 헤더로 차단하지만 `curl`처럼 Origin 헤더가 없는 요청은 그대로 통과합니다. 따라서 개발 서버를 0.0.0.0 등 LAN에 개방하면 동일 망 내부에서 프로젝트 라우트와 오류 로그를 조회 가능한 구조로 확인되며 이번 검증에서는 모든 서버를 127.0.0.1 루프백에 묶어 실행했습니다. 아울러 `agent-browser --restore`가 저장하는 쿠키 및 localStorage 파일은 평문 JSON이고 기본 설정에서 외부 CVE 확인 요청을 보낸다는 점, 그리고 기본 비활성 상태인 `agentFeedback` 기능은 활성화하더라도 PR #98582 명시 내용대로 사용자가 웹 양식에서 직접 제출하기 전에는 외부로 데이터를 자동 전송하지 않는다는 점을 참고해야 합니다.

### 기존 vercel-labs/agent-skills 번들 규칙과의 역할 차이

앞서 분석한 [vercel-labs/agent-skills](2026-12-04-vercel-agent-skills.html) 내부 `vercel-react-best-practices`에도 `bundle-dynamic-imports`, `bundle-barrel-imports` 등 번들 관련 규칙 6개가 들어 있습니다. 해당 규칙들은 코드만 읽고 정적으로 적용하는 지침인 반면 본 저장소의 `next-bundle-optimizer`는 `next analyze`로 그래프를 뽑아 실측하고 수정 후 재계측하는 루프입니다. 이번 과제에서도 단순 동적 임포트 전환 자체는 정적 규칙만으로 떠올릴 수 있었으나 필요 함수만 별도 래퍼 모듈로 분리해야 지연 청크가 139KB에서 98KB로 한 단계 더 줄어든다는 사실은 스냅샷 실측 덕분에 확인됐습니다. 구 next-skills 안내문에서도 일반 React 패턴은 `vercel-react-best-practices`를 함께 쓰라고 권장한 만큼 두 스킬은 중복이 아닌 상호 보완 계층이며 참고로 `agent-browser` 0.45.0 내부에도 `core`, `dogfood`, `modern-web-guidance` 등 자체 안내 문서 10개가 내장돼 있습니다.

## 활용 시나리오

### 이관 완료된 Next.js 화면의 런타임 결함 재현 및 수정

Next.js 스택으로 옮긴 신규 화면에서 콘솔 경고 발생이나 버튼 동작 불능 같은 현상 위주 버그 제보가 접수됐을 때 `next-dev-loop`를 붙여 작업을 맡기는 방식입니다. 에이전트가 실제 브라우저에서 증상을 먼저 재현한 뒤 수정하고 동일 경로로 재검증한 증거를 남기므로 이번 실험에서 확인한 효과가 그대로 발휘됩니다.

### 비대해진 초기 진입 번들의 실측 기반 다이어트

엑셀 추출, 차트, 리치 에디터 같은 대용량 의존성이 첫 화면 번들에 섞여 초기 로딩이 느려졌을 때 `next-bundle-optimizer`로 스냅샷을 대조하며 안전하게 분리하는 용도입니다. 코드 자동 수정이 부담스럽다면 기본값인 감사 모드로 절감 후보 보고서만 먼저 받아 볼 수 있으며 이번 검증에서는 수정 모드만 실행했고 감사 모드는 별도 구동하지 않았습니다.

### Next.js 16.3 이상 업그레이드 직후 Cache Components 단계적 적용

기존 프로젝트 버전을 올리고 `cacheComponents` 옵션을 켰을 때 다수 라우트에서 발생하는 호환성 오류를 기능 단위로 나누어 PR마다 사용자 확인을 거치며 순차 전환하는 구상이며 문서 기준 아이디어로 직접 실행하지는 않았습니다.

### Vite 등 비 Next.js 프로젝트에 브라우저 검증 루프만 단독 차용

`next-dev-loop` 절차 중 브라우저 확인 절반은 특정 프레임워크에 종속되지 않으므로 Vite 기반 화면에서도 `agent-browser` 내장 안내서인 `skills get core`와 `dogfood`만 연결해 동일한 화면 재현 습관을 이식할 수 있는 아이디어입니다.

## 결론

Next.js 공식 스킬은 프레임워크 문법 지식을 가르치는 문서가 아니라 실행 중인 개발 서버와 실제 브라우저 화면을 대조하며 일하게 만드는 절차 통제 도구입니다. 문법과 API 지식은 패키지 내장 문서와 `AGENTS.md`에 맡기고 스킬은 검증과 계측 루프만 전담합니다. 이번 실험에서 버그 수정 자체는 스킬 유무와 무관하게 성공했으나 실제 사용자 화면에서 해결 여부를 증명해 낸 쪽은 스킬 세션뿐이었고 번들 최적화 스킬 역시 시간은 걸려도 감량 수치와 기존 동작 보존을 동시에 달성했습니다. Next.js 16.3+ Turbopack 환경에서 에이전트의 빌드 통과 보고만으로는 안심하기 어려웠던 팀에 도입을 권하며 `agent-browser`는 전역 대신 프로젝트 로컬이나 별도 격리 경로에 두고 연결하기를 권장합니다.

```
npx skills add vercel/next.js --skill next-dev-loop
npx skills add vercel/next.js --skill next-bundle-optimizer
npm install -D --ignore-scripts agent-browser@0.45.0   # 스킬은 npm i -g agent-browser@latest를 권함
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, npm 10.9.9, agent-browser 구동용 Google Chrome 158.0.8127.108, 채점 스크립트용 Playwright 1.63.0 Chromium |
| 대상 | 2026-12-04 기준 vercel/next.js 커밋 0b5feee, `skills/` 7종, 플러그인 0.1.0, Next.js 16.5.0, agent-browser 0.45.0, skills CLI 1.9.1 |
| 설치 및 초기 기동 시간 | skills CLI 7종 설치 13.6초, create-next-app 생성 10.2초, `next build` 2.0초, agent-browser 첫 open 5.4초 |
| 라이선스 및 스타 | MIT, vercel/next.js 스타 143,956개 (2026-12-04), 구 vercel-labs/next-skills 스타 993개 |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/nextjs-skills` (sparse, `--filter=blob:none`, 13MB) |
| 하위 세션 | 각 1회 측정 기준 A 세션 233.0초, 47회, 113,341토큰 / B 세션 140.4초, 22회, 84,284토큰 / C 세션 518.7초, 65회, 165,202토큰. A 단독 실행 후 B와 C 동시 실행, 전사 로그 시작 및 종료 타임스탬프 기준 |
| 폴더 외부 잔류 파일 | 기존 공용 npm 및 uv 캐시 외 잔류 파일 없음. 단축 소켓 폴더 `/tmp/abnx` 내 파일 6개와 실수로 생성된 `/tmp/x`는 검증 종료 시 삭제했고 시스템 TMPDIR의 Chrome 임시 프로필은 세션 종료 시 자동 삭제됐으며 잔류 서버나 브라우저 프로세스 없음 |

```
# 클론(sparse)
git clone --depth 1 --filter=blob:none --sparse https://github.com/vercel/next.js repos/nextjs-skills
git -C repos/nextjs-skills sparse-checkout set skills .claude-plugin .claude .agents docs/01-app/02-guides
# 예제 앱
scripts/cleanenv.sh npx -y create-next-app@16.5.0 app-base --ts --app --no-tailwind --no-eslint \
  --no-react-compiler --no-src-dir --import-alias '@/*' --use-npm --disable-git --agents-md --no-agent-feedback --yes
# (app-base → app-bug: 버그 3개, app-heavy: xlsx·lodash·moment)
# agent-browser(작업 폴더, 스크립트 없이)와 래퍼
npm install --ignore-scripts agent-browser@0.45.0      # tools-ab/
# tools-ab/bin/agent-browser: HOME=tools-ab/home, AGENT_BROWSER_SOCKET_DIR=/tmp/abnx,
#   AGENT_BROWSER_SKILLS_DIR=…/agent-browser/skill-data, AGENT_BROWSER_ARGS=--use-mock-keychain
# 스킬 설치(arms/b, arms/c)
env -i … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 npx -y skills@1.9.1 add vercel/next.js --agent claude-code --skill '*' -y
# dev 서버(모두 127.0.0.1)
NEXT_TELEMETRY_DISABLED=1 npx next dev --hostname 127.0.0.1 --port 5211   # 5212, 5213
# 확인
uv run --quiet --with playwright==1.63.0 python -I scripts/check_bugs.py http://localhost:5211 arm-a
npx next build && npx next start --hostname 127.0.0.1 --port 5215
python3 -I scripts/measure_js.py http://127.0.0.1:5215 / armc-after
uv run --quiet --with playwright==1.63.0 python -I scripts/check_heavy.py http://127.0.0.1:5215 armc-after dl/xlsx
# 분석기
npx next analyze --output --snapshot probe-before
npx next analyze export --snapshot probe-before | gzip > dl/analyze-heavy.jsonl.gz
```
