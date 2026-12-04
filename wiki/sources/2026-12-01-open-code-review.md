---
name: 2026-12-01-open-code-review
description: "원문 글: Open Code Review, 리뷰는 내 에이전트가. 알리바바의 오픈소스 코드 리뷰 CLI예요. 리뷰할 파일과 언어별 규칙은 코드가 정하고 줄 단위 지적은 LLM이 맡아요."
metadata:
  type: "article"
  title: "Open Code Review, 리뷰는 내 에이전트가"
  date: "2026-12-01"
  repo: "alibaba/open-code-review"
  tags: ["AI", "코드 리뷰", "에이전트 스킬"]
  reading_minutes: 21
  byline: "github.com/alibaba/open-code-review 읽는 데 21분 v1.14.6 (9791d18)"
  human_page: "../../site/2026-12-01-open-code-review.html"
---

# Open Code Review, 리뷰는 내 에이전트가

알리바바의 오픈소스 코드 리뷰 CLI예요. 리뷰할 파일과 언어별 규칙은 코드가 정하고 줄 단위 지적은 LLM이 맡아요.

## 요약

알리바바의 오픈소스 코드 리뷰 CLI예요. 버그를 심은 브랜치를 키 없는 위임 모드로 돌려 보니 OCR이 리뷰할 파일과 규칙을 정하고 Claude Code가 심어 둔 문제 6종을 모두 잡았어요.

**판정: 위임 모드로 추천해요** 코딩 에이전트를 이미 쓰면서 팀 규칙으로 리뷰 기준을 맞추고 싶은 팀에 맞아요. 다만 지적의 질은 OCR이 아니라 호스트 모델 몫이에요.

### 위임 모드로 리뷰가 흘러가는 순서

1. **팀 규칙 넣기**: `.opencodereview/rule.json`에 적은 FE 보안 규칙이 경로별로 붙어요.
2. **리뷰 대상 고르기**: `ocr delegate preview`가 LLM 없이 13개 중 8개를 고르고 나머지엔 제외 사유를 달아요.
3. **규칙 묶기**: `ocr delegate rule`이 같은 규칙을 쓰는 파일끼리 네 묶음으로 돌려줘요.
4. **에이전트가 리뷰**: Claude Code가 파일마다 diff와 규칙을 읽고 `result.json`에 지적을 적어요.
5. **빠진 파일 확인**: CLI에 검증 명령이 없어 직접 짠 스크립트로 8/8을 확인했어요.

### 무엇을 리뷰하고 무엇을 건너뛸까

AI 코드 리뷰 도구를 볼 때 먼저 확인하고 싶은 게 두 가지 있었어요. 무엇을 리뷰하고 무엇을 건너뛰는지, 그리고 README가 말하는 "내장 규칙"이 실제로 무엇인지요. 리뷰 봇이 lock 파일에 코멘트를 달거나 정작 바뀐 컴포넌트를 건너뛴다면 그 리뷰는 믿기 어렵거든요.

Open Code Review는 알리바바가 사내에서 쓰다가 2026년 5월에 공개한 도구예요. 글을 쓴 날 기준으로 GitHub 스타가 57,555개였고요. `innerHTML`이나 `dangerouslySetInnerHTML` 같은 XSS 지점을 팀 규칙으로 걸러 낼 수 있을지, JSP도 리뷰 대상에 넣을 수 있을지가 궁금했어요.

그래서 버그를 일부러 심은 작은 예제 저장소를 만들고, API 키 없이 할 수 있는 데까지 직접 돌려 봤어요.

- 57,555 개: 글을 쓴 날 기준 GitHub 스타
- 70 개: 언어별 내장 규칙 문서
- 144 개: 지원하는 확장자, `.jsp`는 빠져 있어요
- 30 개: 내장 LLM 제공자

### 파일 고르기는 코드가, 지적은 LLM이 해요

본체는 Go로 짠 바이너리 `ocr` 하나예요. 이 바이너리가 Git diff를 읽어 리뷰할 파일을 고르고, 남은 파일에는 경로에 맞는 규칙 문서를 붙여요. 줄 단위 코멘트는 그다음에 LLM이 달고요.

여기서 알아 둘 게 하나 있어요. 내장 규칙은 정적 분석기가 아니라 LLM에게 건네는 마크다운 체크리스트예요. 돌릴 때마다 같은 결과가 나오는 부분은 파일 선별과 제외 사유, 규칙 매칭까지고, 무엇이 문제인지는 모델이 판단하죠.

모드는 둘인데, 이번에 써 본 건 키가 없어도 되는 위임 모드예요.

**전체(네이티브) 모드**

- OCR이 LLM을 직접 불러 리뷰해요
- 코멘트 위치 보정과 반성 모듈까지 돌아요
- LLM 키가 필요해서 이번엔 돌리지 못했어요

**위임 모드**

- OCR은 파일 목록과 규칙만 넘겨요
- 리뷰는 Claude Code나 Codex가 자기 모델로 해요
- 키가 필요 없고, 이번에 직접 써 본 쪽이에요

### 버그를 심은 브랜치에서 미리 보기

Go를 깔 필요는 없었어요. GitHub 릴리스에서 61MB짜리 darwin-arm64 바이너리를 받아 함께 올라온 `sha256sum.txt`와 해시를 맞춰 봤는데, 받는 데 8초, 설치부터 첫 실행까지는 1분 정도 걸렸어요.

예제는 Express와 React로 된 `sample-shop` 저장소예요. `feature/user-search` 브랜치에 13개 파일, 178줄을 추가하면서 SQL 인젝션, XSS, null 역참조, TS와 Java 양쪽의 재고 차감 레이스를 심어 뒀어요. 걸러 내기가 잘 되는지 보려고 lock 파일, `dist/*.min.js`, 테스트, `.npmrc`, PNG도 같이 넣었고요.

`--preview`는 LLM 없이 돌아요. 노이즈로 넣은 파일은 하나도 남지 않았더라고요. 다만 `*.test.ts` 같은 테스트 파일도 기본으로 빠지니 이 점은 알아 두세요.

- 13 → 8 파일: 추가한 13개 중 리뷰 대상으로 뽑힌 수 (1회)
- 5 개: 제외된 파일, `secret_exclude`·`default_path`·`binary` 사유가 붙어요
- 0.25 초: 키 없이 전체 모드를 돌렸을 때 에러로 끝나기까지 (1회)

전체 모드는 빈 환경에서 바로 에러로 끝났어요. 그런데 이 에러 메시지에 키를 찾는 순서가 그대로 나와요. OCR 환경변수, `~/.opencodereview/config.json`, `ANTHROPIC_*` 순서예요.

### 팀 규칙을 저장소에 넣기

위임 스킬은 실제 홈의 에이전트 설정을 건드리지 않으려고 예제 저장소 안에 프로젝트 범위로만 설치했어요. 설치 뒤에도 `~/.claude`와 `~/.agents`는 그대로였고요.

리뷰를 돌리기 전에 팀 규칙부터 넣었어요. 저장소에 `.opencodereview/rule.json`을 두고 경로 패턴과 규칙 문장을 적으면 그 경로의 파일에 리뷰 기준으로 붙거든요. `innerHTML`에는 `DOMPurify.sanitize()`를 거친 값만 넣을 것, URL에 넣는 값은 `encodeURIComponent`로 인코딩할 것, `useEffect` 의존성 배열을 빠뜨리지 말 것, 이렇게 FE 보안 규칙을 적었어요.

`merge_system_rule: true`를 주면 내장 TS 규칙 뒤에 팀 규칙이 이어 붙어요. `ocr rules check`로 확인해 보니 `Source: System built-in`이던 표시가 `Project`로 바뀌었어요.

1. **`--rule` 플래그**: 규칙이 겹칠 때 가장 먼저 적용돼요.
2. **프로젝트 `.opencodereview/rule.json`**: 저장소에 커밋해 두는 팀 규칙이에요.
3. **`~/.opencodereview/rule.json`**: 홈 폴더에 두는 규칙이에요.
4. **내장 규칙**: 언어별 마크다운 체크리스트가 마지막에 와요.

### 8개 파일을 빠짐없이 리뷰하기

여기서부터는 설치된 `SKILL.md`에 적힌 순서를 그대로 따랐어요. `ocr delegate preview`로 리뷰 대상 목록을 받고, `ocr delegate rule`에 8개 파일을 넘기면 같은 규칙을 쓰는 파일끼리 묶어 돌려줘요. 이번에는 기본 규칙, TS/JS 규칙, 팀 규칙, Java 규칙 네 묶음으로 나뉘었어요.

리뷰는 호스트 에이전트인 Claude Code가 diff와 규칙 묶음을 읽으면서 했어요. 커버리지는 8/8이었고 코멘트는 18건 나왔는데, Critical 2건, High 7건, Medium 6건, Low 3건이에요. 심어 둔 문제 6종은 모두 Critical이나 High로 잡혔고요.

*[그림] 위임 모드로 받은 리뷰 결과예요. 파일 선별과 규칙은 OCR CLI가, 지적과 보고서 작성은 Claude Code가 맡았어요.*

심지 않은 문제까지 찾아냈더라고요. Express 4의 async 예외 미처리, `qty` 검증 누락, `useEffect` 의존성 누락 같은 것들이에요. 팀 규칙도 실제 근거로 쓰여서 `search.ts:14` 인코딩 누락 지적이 바로 이 규칙에서 나왔어요.

다만 이 결과는 OCR이 아니라 Claude Code가 판단한 거예요. OCR CLI에는 위임 결과를 검증하는 명령도 없어서, 빠진 파일과 줄 범위를 확인하는 작은 스크립트를 직접 짜서 돌렸어요.

### XSS 지적을 브라우저에서 재현하기

지적이 진짜인지도 확인해 봤어요. `search.ts`를 `tsc`로 변환하고 `127.0.0.1:5461`에 목 서버를 띄웠는데, 이 서버의 검색 API는 `bio`에 HTML이 든 사용자를 돌려줘요. 그 상태에서 `q` 파라미터에 `<img onerror>`를 넣어 헤드리스 브라우저로 열었어요.

제목의 DOM XSS와 목록 `bio`의 저장형 XSS, 양쪽 다 `onerror`가 실행됐어요. 두 지적 모두 실제로 재현되는 문제였던 거죠.

*[그림] search.ts:11과 :17-19 지적을 재현한 화면이에요. 보이는 문구는 onerror 핸들러가 바꿔 넣은 거예요.*

### JSP와 세션 뷰어, 그리고 남은 것

`.jsp`는 지원 확장자에 없어서 기본으로 `unsupported_ext` 처리돼요. `rule.json`에 `"include": ["**/*.jsp"]`를 넣자 리뷰 대상에 들어왔어요. `.vue`와 `.svelte`는 전용 규칙이 없어 일반 규칙인 `default.md`가 적용되고요.

`ocr viewer`는 리뷰 세션을 브라우저로 보여 주는 내장 서버예요. 포트 5460으로 띄워 봤는데 화면이 비어 있었어요. 세션은 전체 모드로 리뷰할 때만 생기거든요.

*[그림] 세션 뷰어 화면이에요. 위임 모드 결과는 뷰어에 나오지 않아 비어 있어요.*

정리하면 무엇을 어떤 기준으로 볼지는 코드가 정하고, 무엇이 문제인지는 LLM에게 맡기는 도구예요. 키 없이 써 본 위임 모드에서는 앞쪽인 파일 선별과 규칙 매칭이 정확하게 동작했어요. 전체 모드의 리뷰 품질과 README의 벤치마크는 키를 넣고 따로 확인해야 해요.

### 써 보니

**된 것**

- LLM 없이 리뷰 대상을 고르고 뺀 파일마다 사유를 붙여요
- lock·빌드 결과물·테스트·비밀·바이너리가 예상대로 빠졌어요
- 팀 규칙이 실제 지적 두 건의 근거가 됐어요
- `include` 한 줄로 `.jsp`도 리뷰 대상에 들어왔어요

**안 된 것 · 아쉬운 것**

- 전체 모드는 키가 없어 돌리지 못했어요
- 내장 규칙은 LLM 체크리스트라 결정적이지 않아요
- 위임 결과 JSON을 CLI가 검증하지 않아요
- 테스트 파일은 기본으로 리뷰하지 않아요

### 누구에게 맞을까요

**이럴 때 좋아요**

- Claude Code나 Codex를 이미 쓰는 팀
- 팀 리뷰 규칙을 저장소에 커밋해 두고 싶을 때
- 리뷰 대상 선별기만 따로 쓰고 싶을 때

**이럴 땐 글쎄요**

- 정적 분석처럼 결정적인 결과가 필요할 때
- 키 없이 PR 자동 리뷰까지 바랄 때

### 어디에 써먹을 수 있을까

- **프론트엔드 코드의 보안 규칙을 점검할 때** [해 봤어요]: DOMPurify나 `encodeURIComponent` 같은 팀 규칙을 `.opencodereview/rule.json`에 커밋해 두면 같은 기준이 붙어요. 예제에서 XSS 3곳을 지적했어요.
- **키 없이 커밋 전에 셀프 리뷰할 때** [해 봤어요]: 위임 스킬을 설치하고 "main 대비 이 브랜치 리뷰해 줘"라고 시키면 돼요. 지적의 질은 호스트 모델에 달려 있어요.
- **리뷰 대상 선별기만 따로 쓸 때** [해 봤어요]: `ocr delegate preview --format json`은 LLM 없이 lock, dist, 테스트, 비밀 파일을 걸러 내고 사유를 JSON으로 줘요.
- **PR을 자동으로 리뷰할 때** [아이디어]: `action.yml`로 PR에 줄 단위 코멘트와 요약 코멘트를 남기고, 다음 커밋에는 새 지적만 덧붙여요. 키가 없어서 해 보지 못했어요.
- **옮긴 화면의 PR을 검토할 때** [일부만 해 봤어요]: 예전 JSP는 `include`로 리뷰 대상에 넣고 새 화면 경로에는 입력 검증을 빠뜨리지 말라는 규칙을 붙여요. JSP include까지만 확인했어요.

### 설치 전에 알아 둘 것

- [높음] 설정이 없으면 `ANTHROPIC_*` 환경변수와 `~/.zshrc` 같은 셸 설정 파일의 키까지 찾아 써요. 처음엔 빈 환경에서 돌리거나 `ocr config`로 제공자부터 정하세요.
- [중간] `install.sh`는 기본 경로가 `/usr/local/bin`이고 필요하면 sudo를 써요. 이번엔 릴리스 바이너리를 직접 받았어요.
- [중간] 스킬은 에이전트 권한 그대로 돌아요. 위임 스킬은 프로젝트 범위로만 설치했어요.

### 바로 시작하려면

미리 보기는 키 없이 어떤 파일이 왜 빠지는지 보여 줘요. 셸에 키를 넣어 두었다면 위 주의부터 확인하세요.

```
# 리뷰 대상 미리 보기 (키 필요 없음)
ocr review --preview --from main

# 위임 스킬을 프로젝트에 등록
npx skills add alibaba/open-code-review
```

## 세 줄 요약

- Git diff에서 리뷰할 파일을 골라 파일마다 규칙 문서를 붙인 뒤 LLM에게 넘기는 `ocr`라는 CLI예요. 모드는 LLM을 직접 부르는 전체 모드와 Claude Code 같은 코딩 에이전트에게 리뷰를 맡기는 위임 모드 두 가지예요.
- 버그를 심은 브랜치를 키 없이 위임 모드로 리뷰해 봤더니 8개 파일을 빠짐없이 봤고 심어 둔 SQL 인젝션·XSS·null 역참조·레이스도 모두 잡았어요. 다만 지적은 호스트 에이전트인 Claude Code의 LLM이 한 거예요. 키가 필요한 전체 모드는 돌리지 못했고요.
- 코딩 에이전트를 이미 쓰는 팀, 그중에서도 팀 규칙을 저장소에 넣어 PR 리뷰 기준을 맞추고 싶은 팀에 맞아요.

AI 코드 리뷰 도구를 볼 때 제일 먼저 확인하고 싶은 게 두 가지 있어요. 무엇을 리뷰하고 무엇을 건너뛰는지, 그리고 "내장 규칙"이라는 게 실제로 뭔지요. 리뷰 봇이 lock 파일이나 빌드 결과물에 코멘트를 달거나 정작 바뀐 컴포넌트를 건너뛴다면 그 리뷰는 믿기 어렵거든요.

Open Code Review는 알리바바가 사내에서 쓰던 AI 코드 리뷰 도구예요. 2026년 5월에 공개됐는데, 이 글을 쓰는 날 기준으로 GitHub 스타가 57,555개예요. README에는 NPE, 스레드 안전, XSS, SQL 인젝션을 다루는 내장 규칙이 있다고 적혀 있어요. FE 개발자 입장에서는 innerHTML이나 dangerouslySetInnerHTML 같은 XSS 지점을 팀 규칙으로 걸러 낼 수 있을지가 궁금했어요. 레거시 JSP 화면을 새 스택으로 옮기는 일을 하고 있어서 JSP를 리뷰 대상에 넣을 수 있는지도 보고 싶었고요.

그래서 버그를 일부러 심은 작은 예제 저장소를 만들어 API 키 없이 할 수 있는 데까지 직접 돌려 봤어요.

## 파일 고르기는 코드가, 지적은 LLM이 해요

본체는 Go로 짠 바이너리 `ocr` 하나예요. 이 바이너리가 Git diff를 읽어 리뷰할 파일을 고르는데, lock 파일과 `dist/`, 테스트, `.npmrc` 같은 비밀 파일, 바이너리는 이 단계에서 빠져요. 남은 파일에는 경로에 맞는 규칙 문서가 붙어요. 규칙 문서는 `ts_js_tsx_jsx.md`, `java.md`처럼 언어별로 70개가 들어 있어요. 그다음이 LLM 에이전트 차례예요. 파일을 읽고 코드를 검색하면서 줄 단위 코멘트를 달아요.

여기서 하나 알아 둘 게 있어요. README가 말하는 내장 규칙은 정적 분석기가 아니에요. LLM에게 건네는 마크다운 체크리스트예요. 전용 규칙이 없는 HTML 파일에 어떤 규칙이 붙는지 보면 금방 알 수 있어요.

```
ocr rules check public/search.html
```

*실행 결과*

```
File: public/search.html
Source: System built-in
Pattern: default
Rule:
────────────────────────────────────────
#### Correctness
Is the logic correct? Are there missing boundary conditions?
Are exceptions handled properly?
Is it thread-safe in concurrent scenarios?

#### Security
Are there security vulnerabilities such as SQL injection or XSS?
…
```

보다시피 모델에게 던지는 질문 목록이에요. 키 없이도 결정적으로, 그러니까 돌릴 때마다 같은 결과로 돌아가는 부분은 파일 선별과 제외 사유, 규칙 매칭까지예요. 무엇이 문제인지는 모델이 판단하죠.

모드는 두 가지예요. **전체(네이티브) 모드**에서는 OCR이 LLM을 직접 불러 리뷰하고 코멘트 위치 보정과 반성(reflection) 모듈까지 돌려요. **위임 모드**에서는 OCR이 파일 목록과 규칙만 넘겨요. 리뷰는 Claude Code나 Codex 같은 코딩 에이전트가 자기 모델로 하고요. 에이전트용 스킬도 두 모드에 맞춰 `open-code-review`와 `open-code-review-delegate` 두 개가 들어 있어요. 이번에 써 본 건 키가 없어도 되는 위임 모드예요.

*[그림] 위임 모드로 받은 리뷰 결과예요. 파일 선별과 규칙은 OCR CLI가 맡았고 지적과 보고서 작성은 호스트 에이전트인 Claude Code가 했어요. 형식은 open-code-review-delegate 스킬의 SKILL.md Step 5~6을 따랐어요.*

## 직접 써 봤어요

Apple M5 Pro의 macOS에서 릴리스 바이너리를 받아 썼어요. 키가 없으니 위임 모드를 중심으로 봤고 전체 모드는 키 없이 어디까지 되는지만 확인했어요. 하나 미리 말해 두면, `ocr`는 전부 `ocr-sandbox.sh`라는 작은 래퍼로 실행했어요. `env -i`로 환경변수를 비우고 HOME과 OCR\_HOME을 작업 폴더 안 빈 폴더로 돌리는 스크립트예요. ocr가 환경변수와 셸 설정 파일에서 키를 찾아 쓰거든요. 이 얘기는 아래 "써 보니"에서 다시 할게요.

```
#!/bin/sh
# Run ocr with an empty environment: fake HOME and OCR_HOME inside _work,
# so it cannot pick up API keys from the real env or shell rc files.
W="$HOME/Desktop/Dev/OSS/work/open-code-review"
exec env -i PATH="$W/bin:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin" \
  HOME="$W/home" OCR_HOME="$W/ocrhome" \
  TERM=xterm-256color LANG=en_US.UTF-8 "$W/bin/ocr" "$@"
```

### 릴리스 바이너리 받고 명령 둘러보기

Go를 깔 필요는 없어요. GitHub 릴리스에서 darwin-arm64 바이너리를 받아 함께 올라온 `sha256sum.txt`와 해시를 맞춰 봤어요. npm 패키지도 postinstall에서 같은 릴리스 URL로 바이너리를 받은 뒤 체크섬을 확인해요. 설치 경로 어디에도 예상 밖의 호스트는 없었어요.

```
curl -fsSL -o opencodereview-darwin-arm64 \
  https://github.com/alibaba/open-code-review/releases/download/v1.14.6/opencodereview-darwin-arm64
shasum -a 256 opencodereview-darwin-arm64   # 24d043ee… 일치
ln -s opencodereview-darwin-arm64 ocr
ocr --version && ocr --help
```

*실행 결과*

```
open-code-review v1.14.6 (9791d18) darwin/arm64
built at: 2026-12-01T06:01:19Z
https://github.com/alibaba/open-code-review
…
Available Commands:
  auth        Manage Sign in with ChatGPT authentication
  completion  Generate shell completion scripts
  config      Manage configuration settings
  delegate    Output review spec for host-agent delegation (no LLM required)
  help        Help about any command
  llm         LLM utility commands
  review      Start a diff-based code review
  rules       Inspect and debug review rules
  scan        Scan entire files (no diff required)
  session     List and inspect saved review sessions
  version     Show version information
  viewer      Start the WebUI session viewer
…
```

61MB짜리 바이너리를 받는 데 8초, 설치부터 첫 실행까지는 1분 정도 걸렸어요. 명령은 12개예요. 주로 쓸 건 diff를 리뷰하는 `review`, 파일 전체를 리뷰하는 `scan`, 위임 모드용 `delegate`, 그리고 `rules`, `session`, `viewer`예요. `delegate` 설명에 "no LLM required"라고 붙어 있는 게 눈에 띄네요.

### 버그를 심은 브랜치에서 리뷰 대상 미리 보기

작업 폴더에 Express와 React로 된 `sample-shop` 저장소를 준비했어요. main에는 골격만 두고 `feature/user-search` 브랜치에 13개 파일, 178줄을 추가해 커밋했어요. 심어 둔 문제는 `users.ts`의 SQL 인젝션, `search.ts`와 `UserCard.tsx`에서 innerHTML과 dangerouslySetInnerHTML로 생기는 XSS, null 역참조, TS와 Java 양쪽의 재고 차감 레이스예요. 걸러 내기가 잘 되는지 보려고 lock 파일, `dist/*.min.js`, 테스트, `.npmrc`, PNG도 같이 넣었고요.

```
cd sample-shop
ocr review --preview --from main
```

*실행 결과*

```
Preview: 13 file(s) changed  |  +178  -0

Will review (8):
  [A]  public/search.html                                   +9    -0
  [M]  src/app.ts                                           +8    -0
  [A]  src/client/UserCard.tsx                              +23   -0
  [A]  src/client/search.ts                                 +22   -0
  [M]  src/main/java/com/example/shop/InventoryService.java +24   -0
  [A]  src/routes/users.ts                                  +25   -0
  [A]  src/services/stock.ts                                +22   -0
  [A]  src/services/userRepo.ts                             +30   -0

Excluded from review (5):
  [A]  .npmrc                    (secret_exclude)
  [A]  dist/search.min.js        (default_path)
  [A]  package-lock.json         (default_path)
  [B]  public/logo.png           (binary)
  [A]  src/client/search.test.ts (default_path)
```

`--preview`는 LLM 없이 돌아요. 13개 중 8개가 리뷰 대상으로 뽑혔고 나머지 5개에는 secret\_exclude, default\_path, binary라는 제외 사유가 붙었어요. 노이즈로 넣은 파일은 하나도 남지 않았어요. 다만 `*.test.ts` 같은 테스트 파일도 기본으로 빠지니 이 점은 알아 두세요.

### 키 없이 전체 모드 돌려 보기

전체 모드는 LLM 엔드포인트가 있어야 돌아가요. 빈 환경에서 돌렸더니 0.25초 만에 에러로 끝나더라고요.

```
ocr review --from main --audience agent
```

*실행 결과*

```
Error: resolve LLM endpoint: no valid LLM endpoint configured; one of OCR_LLM_URL/OCR_LLM_TOKEN/OCR_LLM_MODEL, ~/.opencodereview/config.json, or ANTHROPIC_BASE_URL/ANTHROPIC_AUTH_TOKEN/ANTHROPIC_MODEL must be set
exit=1
```

그런데 이 에러 메시지에 키를 찾는 순서가 그대로 나와요. OCR 환경변수, `~/.opencodereview/config.json`, `ANTHROPIC_*` 순서예요. 소스 `internal/llm/resolver.go`를 보면 그다음에 셸 설정 파일까지 읽어요. 키가 있다면 아래처럼 쓰면 되는데, 이번에는 실행하지 않았어요.

```
ocr config provider        # 대화형: 제공자·키·모델 선택 후 연결 테스트
ocr llm test
ocr review --from main --analysis --format json -o result.json
```

전체 모드는 직접 돌려 보지 못했어요. 구조만 보면 파일을 묶어(bundling) 하위 에이전트마다 따로 리뷰하고 큰 파일은 계획(plan) 단계를 먼저 거쳐요. 그 뒤로 코멘트 위치 보정과 반성 필터가 돌아요. `--analysis`를 주면 동작·영향 분석까지 붙고요. 출력은 text, json, sarif 중에서 고를 수 있어요. 세션이 저장돼서 `ocr viewer`로 다시 볼 수도 있어요. 내장 LLM 제공자는 Anthropic, OpenAI, Gemini, Bedrock, DeepSeek, Kimi, 로컬 LiteLLM 등 30개예요. 이 목록을 보여 주는 `ocr llm providers`는 키 없이도 돌아가요.

### 위임 스킬을 예제 프로젝트에만 설치하기

README는 `npx skills add alibaba/open-code-review`로 설치하라고 권해요. 저는 실제 홈의 에이전트 설정을 건드리고 싶지 않아서 예제 저장소 안에 프로젝트 범위로만 설치했어요. 소스로는 로컬 클론을 지정했고 HOME도 작업 폴더 안 빈 폴더로 돌려 뒀어요.

```
npx skills@1.9.0 add ~/Desktop/Dev/OSS/repos/open-code-review \
  --skill open-code-review-delegate -a claude-code -y --copy
```

*실행 결과*

```
◇  Found 2 skills
│
●  Selected 1 skill: open-code-review-delegate
…
◇  Installed 1 skill ──────────────────────────────╮
│                                                  │
│  ✓ open-code-review-delegate (copied)            │
│    → ./.claude/skills/open-code-review-delegate  │
│                                                  │
├──────────────────────────────────────────────────╯
│
└  Done!  Review skills before use; they run with full agent permissions.
```

설치하고 나니 `sample-shop/.claude/skills/open-code-review-delegate/SKILL.md`와 `skills-lock.json`이 생겼어요. 실제 홈의 `~/.claude`, `~/.agents`는 그대로였고요. 팀 저장소에 등록할 때는 `npx skills add alibaba/open-code-review`를 그대로 쓰면 돼요. Claude Code 플러그인으로 쓰려면 `/plugin marketplace add alibaba/open-code-review`, `/plugin install open-code-review@open-code-review` 순서로 등록해요. 그러면 `/open-code-review:delegate-review` 명령이 생겨요. 다만 플러그인 쪽은 이번에 실행하지 않았어요.

### 팀 FE 보안 규칙을 저장소에 넣기

리뷰를 돌리기 전에 팀 규칙부터 넣었어요. 저장소에 `.opencodereview/rule.json`을 두고 경로 패턴과 규칙 문장을 적어 두면 그 경로의 파일에 리뷰 기준으로 붙거든요. 예제에는 FE 보안 규칙을 넣었어요. innerHTML·dangerouslySetInnerHTML에는 `DOMPurify.sanitize()`를 거친 값만 넣을 것, URL에 넣는 값은 `encodeURIComponent`로 인코딩할 것, useEffect 의존성 배열을 빠뜨리지 말 것. 여기에 레거시 JSP용 규칙도 하나 같이 넣었어요.

```
{
  "include": ["**/*.jsp"],
  "rules": [
    {
      "path": "src/client/**/*.{ts,tsx}",
      "rule": "FE security (team rule):\n- innerHTML / outerHTML / insertAdjacentHTML / dangerouslySetInnerHTML must only receive values passed through DOMPurify.sanitize().\n- Values read from location, URLSearchParams or API responses must be encoded with encodeURIComponent before they go into a URL.\n- useEffect must list every prop it reads in its dependency array.",
      "merge_system_rule": true
    },
    {
      "path": "**/*.jsp",
      "rule": "Legacy JSP: flag <%= %> or ${} output of request parameters without fn:escapeXml or <c:out>."
    }
  ]
}
```

`merge_system_rule: true`를 주면 내장 TS 규칙 뒤에 팀 규칙이 이어 붙어요. 어떤 파일에 어떤 규칙이 붙는지는 `ocr rules check`로 바로 확인할 수 있어요. 규칙 파일을 넣기 전에 `Source: System built-in`이던 표시가 Project로 바뀌었어요.

```
ocr rules check src/client/UserCard.tsx
```

*실행 결과*

```
File: src/client/UserCard.tsx
Source: Project (.opencodereview/rule.json)
Pattern: src/client/**/*.{ts,tsx}
Rule:
────────────────────────────────────────
## System-Specific Rules (Mandatory)

#### Obvious Typos or Spelling Errors
…
#### Code Security Checks
- **XSS Protection**: Verify that user input is properly escaped
- **innerHTML Safety**: Using innerHTML to directly insert user input is prohibited; use textContent or apply XSS protection
…
---

## User-Specific Rules (Mandatory)

FE security (team rule):
- innerHTML / outerHTML / insertAdjacentHTML / dangerouslySetInnerHTML must only receive values passed through DOMPurify.sanitize().
- Values read from location, URLSearchParams or API responses must be encoded with encodeURIComponent before they go into a URL.
- useEffect must list every prop it reads in its dependency array.
────────────────────────────────────────
```

규칙이 겹칠 때 우선순위는 `--rule` 플래그, 프로젝트의 `.opencodereview/rule.json`, `~/.opencodereview/rule.json`, 내장 규칙 순이에요.

### 위임 모드로 리뷰할 파일과 규칙 받기

여기서부터는 설치된 SKILL.md에 적힌 순서를 그대로 따랐어요. 실제로 쓸 때는 이 명령들을 에이전트가 차례로 실행해요. 첫 단계는 `ocr delegate preview`예요. 모드와 merge-base, 리뷰 대상 목록을 받는데, 에이전트가 읽을 거라면 `--format json`을 붙여요.

```
ocr delegate preview --format json --from main
```

*실행 결과*

```
{
  "schema_version": "1",
  "mode": "range",
  …
  "merge_base": "9d461e1064257a6967fc16314fb2c86aa8a56564",
  "total_files": 13,
  "reviewable_count": 8,
  "excluded_count": 5,
  …
  "reviewable_files": [
    {
      "path": "public/search.html",
      "status": "added",
      "insertions": 9,
      "deletions": 0
    },
    …
  ],
  "excluded_files": [
    {
      "path": ".npmrc",
      "status": "added",
      "insertions": 1,
      "deletions": 0,
      "exclude_reason": "secret_exclude"
    },
    …
```

텍스트 형식으로 받으면 제외 파일에 마크다운 취소선이 그어지고 사유가 붙어요. 다음 단계는 `ocr delegate rule`이에요. 리뷰할 8개 파일을 넘기면 같은 규칙을 쓰는 파일끼리 묶어 돌려줘요.

```
ocr delegate rule --format json --from main <8개 경로>
```

*실행 결과*

```
{
  "schema_version": "1",
  "groups": [
    …
    {
      "group_id": 3,
      "source": "project",
      "pattern": "src/client/**/*.{ts,tsx}",
      "files": [
        "src/client/UserCard.tsx",
        "src/client/search.ts"
      ],
      "rule": "## System-Specific Rules (Mandatory)\n\n#### Obvious Typos or Spelling Errors\n…"
    },
    …
```

이번에는 네 묶음으로 나뉘었어요. `public/search.html`에는 기본 규칙, 서버 쪽 TS 파일 4개에는 TS/JS 규칙, `src/client` 아래 2개에는 앞에서 넣은 팀 규칙, Java 파일 1개에는 Java 규칙이 붙었어요. diff는 SKILL.md가 정한 명령으로 파일마다 저장소 밖에 받아 두었다가 리뷰가 끝난 뒤 지웠어요. 8개 모두 exit 0이었어요.

```
git --no-pager diff --no-ext-diff --no-textconv --no-color \
  --output=<저장소 밖 경로> <merge_base>..HEAD -- "<path>"
```

### 파일별로 리뷰하고 빠진 파일 확인하기

8개 파일을 체크리스트로 놓고 하나씩 리뷰했어요. 리뷰는 호스트 에이전트인 Claude Code가 diff와 규칙 묶음을 읽으면서 했어요. 코멘트는 SKILL.md가 정한 path, content, start\_line, end\_line, category, severity 필드에 맞춰 `delegate-review/result.json`에 적었는데, 그중 한 건은 이렇게 생겼어요.

```
{
  "path": "src/client/search.ts",
  "start_line": 11,
  "end_line": 11,
  "category": "security",
  "severity": "critical",
  "content": "DOM-based XSS: `keyword` comes from `location.search` and is written with `innerHTML`. `/search.html?q=<img src=x onerror=alert(1)>` runs script. Use `textContent` for the title (team rule: innerHTML only through DOMPurify.sanitize())."
}
```

요약에는 total/reviewed/skipped/coverage\_rate를 넣고 동작 변화도 따로 적었어요. 검색 폼이 404에서 새 검색 페이지로 바뀐 것과 인증 없는 공개 API 3개가 추가된 것, 이렇게 두 가지예요.

그런데 OCR CLI에는 위임 결과를 검증하는 명령이 없어요. 그래서 preview JSON과 맞대 보며 빠진 파일, 줄 범위, enum 값을 확인하는 작은 스크립트 `tools/check_delegate_result.py`를 직접 짜서 돌렸어요.

```
python3 -I tools/check_delegate_result.py \
  logs/21-delegate-preview.json delegate-review/result.json sample-shop HEAD
```

*실행 결과*

```
mode=range merge_base=9d461e1  preview: 8 reviewable / 13 total
coverage: reviewed 8/8  skipped 0  rate 100%
comments: 18  critical=2  high=7  medium=6  low=3

[CRITICAL]
  src/routes/users.ts:11-14  (security)  SQL injection
  src/client/search.ts:11-11  (security)  DOM-based XSS
[HIGH]
  src/routes/users.ts:20-23  (bug)  Null dereference
  src/services/userRepo.ts:16-25  (bug)  The return type says `Promise<User>`, but when no row mat...
  src/services/stock.ts:6-12  (bug)  Race condition (check-then-act across awaits)
  src/app.ts:12-15  (bug)  The reserve handler has no error handling
  src/client/search.ts:17-19  (security)  Stored XSS
  src/client/UserCard.tsx:20-20  (security)  Stored XSS
  src/main/java/com/example/shop/InventoryService.java:33-37  (bug)  Thread safety
[MEDIUM]
  src/services/stock.ts:14-16  (bug)  `prev` is read before `await logReservation(...)` and wri...
  src/services/stock.ts:7-7  (bug)  An unknown productId gives an empty result, so `[0].stock...
  src/client/search.ts:14-14  (security)  `keyword` is placed in the URL without `encodeURIComponen...
  src/client/UserCard.tsx:8-12  (bug)  `useEffect` reads `userId` but the dependency array is em...
  src/main/java/com/example/shop/InventoryService.java:24-24  (bug)  NPE
  src/main/java/com/example/shop/InventoryService.java:28-28  (bug)  `pool.submit` discards the Future, so the NPE from `sku.g...
[LOW]
  src/client/search.ts:13-22  (maintainability)  `renderResults()` is called without handling rejection an...
  src/client/UserCard.tsx:6-6  (bug)  Contract mismatch
  public/search.html:7-7  (other)  Uncertain

checks: PASS
```

커버리지는 8/8(100%)이었고 코멘트는 18건 나왔어요. 심각도별로는 Critical 2건, High 7건, Medium 6건, Low 3건이에요. 심어 둔 문제 6종은 SQL 인젝션, DOM XSS, 저장형 XSS 2곳, null 역참조, TS와 Java의 레이스인데 모두 Critical이나 High로 잡혔어요. 심지 않은 문제까지 찾아냈더라고요. Express 4의 async 예외 미처리, qty 검증 누락, useEffect 의존성 누락, profile API가 bio를 돌려주지 않는 계약 불일치예요. 팀 규칙도 실제 근거로 쓰였어요. search.ts:14 인코딩 누락과 UserCard.tsx:8-12 의존성 누락 지적이 바로 이 규칙에서 나왔어요.

다만 이 결과는 OCR이 아니라 Claude Code가 판단한 거예요. OCR은 "이 8개 파일을 이 규칙으로 보라"고 정해 주는 데서 멈춰요. 위임 모드에서는 OCR의 리뷰 에이전트도, 위치 보정도, 반성 모듈도 돌지 않거든요.

### XSS 지적 두 건을 브라우저에서 재현하기

OCR의 네이티브 스킬은 Step 3에서 지적을 "재현됨"과 "불확실"로 나누라고 해요. 이 방식을 빌려 search.ts의 XSS 두 건을 직접 확인해 봤어요. `search.ts`를 tsc로 변환한 다음 127.0.0.1:5461에 목 서버 `tools/mock_server.py`를 띄웠어요. 목 서버의 검색 API는 bio에 HTML이 든 사용자를 돌려줘요. 그 상태에서 q 파라미터에 `<img onerror>`를 넣어 헤드리스 브라우저로 열었어요.

```
npx -p typescript@5.6.3 tsc --target es2020 --module es2020 \
  --lib es2020,dom --outDir js search.ts
python3 -I tools/mock_server.py xss-demo 5461
capture.py url 'http://localhost:5461/search.html?q=<img src=x onerror=…>'
```

*[그림] search.ts:11과 :17-19 지적을 재현한 화면이에요. 보이는 문구는 onerror 핸들러가 바꿔 넣은 거예요.*

제목의 DOM XSS와 목록 bio의 저장형 XSS, 양쪽 다 onerror가 실행됐어요. 두 지적 모두 실제로 재현되는 문제였던 거죠. 확인한 뒤 서버는 껐어요.

### 레거시 JSP를 리뷰 대상에 넣기

지원하는 확장자는 144개예요. `.vue`, `.svelte`, `.html`, `.css`는 있는데 `.jsp`가 없어서 JSP 파일은 기본으로 `unsupported_ext` 처리돼요. 그래서 앞의 rule.json에 `"include": ["**/*.jsp"]`를 넣어 둔 거예요. JSP 파일을 하나 만들어 include를 넣기 전과 후를 워크스페이스 모드로 비교해 봤어요.

```
ocr delegate preview
```

*실행 결과*

```
# [1] .opencodereview/rule.json 을 잠시 치운 상태
$ ocr delegate preview
# Files (0 reviewable / 1 total)

- mode: workspace
- total_insertions: 2
- total_deletions: 0

~~- `legacy/userList.jsp` [added] +2/-0 (excluded: unsupported_ext)~~

# [2] rule.json 에 "include": ["**/*.jsp"] 를 둔 상태
$ ocr delegate preview
# Files (2 reviewable / 2 total)

- mode: workspace
- total_insertions: 16
- total_deletions: 0

  - `.opencodereview/rule.json` [added] +14/-0
  - `legacy/userList.jsp` [added] +2/-0
```

include를 넣자 JSP가 리뷰 대상에 들어왔어요. JSP에 맞는 규칙은 rule.json의 두 번째 항목처럼 따로 적어 두면 돼요. `.vue`와 `.svelte`는 전용 규칙이 없어 일반 규칙인 default.md가 적용돼요. 확인을 마치고 JSP 파일은 지웠어요.

### 세션 뷰어 띄워 보기

`ocr viewer`는 JSONL로 남은 리뷰 세션을 브라우저로 보여 주는 내장 서버예요. 지적마다 고침이나 무시로 표시할 수 있어요. 두 세션을 비교할 수도 있고 `ocr session export`로 오프라인에서 열리는 HTML 한 장을 뽑을 수도 있어요. 저는 배정받은 포트 5460으로 띄웠어요.

```
ocr viewer --addr localhost:5460 --open=never
```

*실행 결과*

```
Viewer ready: http://localhost:5460
```

*[그림] 세션은 전체 모드로 리뷰할 때만 생기니 화면이 비어 있어요. 위임 모드 결과는 뷰어에 나오지 않아요.*

## 써 보니

### 좋았던 점

- 리뷰 대상 선별이 결정적이에요. LLM 없이 돌고 뺀 파일마다 사유를 붙여 줘요. 예제에 넣은 lock 파일, 빌드 결과물, 테스트, 비밀 파일, 바이너리도 예상대로 다 빠졌어요.
- 위임 모드는 키가 없어도 돼요. 리뷰할 파일 목록이 미리 정해져 있어서 에이전트가 파일을 건너뛰면 커버리지에 바로 드러나고요.
- 팀 규칙을 경로별로 저장소에 커밋해 둘 수 있어요. 그러면 누가 리뷰를 돌려도 같은 기준이 붙어요. 어떤 규칙이 붙는지는 `ocr rules check`로 확인하면 돼요. 이번에도 팀 규칙이 실제 지적의 근거가 됐어요.
- 바이너리 하나에 체크섬까지 같이 올라와 있어서 설치가 간단해요.

### 아쉬웠던 점

- 전체(네이티브) 모드는 키가 필요해서 돌리지 못했어요. 그래서 README의 벤치마크인 정밀도·F1과 Claude Code 대비 토큰 약 1/9, 그리고 위치 보정·반성 모듈의 효과는 확인하지 못했어요.
- "내장 규칙"의 정체는 LLM 프롬프트예요. NPE, 스레드 안전, XSS, SQL 인젝션 항목이 언어별 마크다운 체크리스트로 적혀 있을 뿐이라 정적 분석처럼 결정적으로 잡아 주지는 않아요. 지적의 질은 결국 모델에 달렸어요.
- 위임 결과를 OCR이 받아 주지 않아요. 결과 JSON은 SKILL.md에 적힌 형식 약속일 뿐이라 CLI가 검증하지도, PR에 올리지도, 뷰어에 저장하지도 않아요. 그래서 커버리지 검사도 직접 짠 스크립트로 했어요.
- 파일 지원 범위에 빈틈이 있어요. `.jsp`는 `include`를 따로 넣어야 하고 `.vue`, `.svelte`에는 전용 규칙이 없어요. 테스트 쪽인 `*.test.ts`, `__tests__/`, `__snapshots__/`도 기본으로는 리뷰하지 않고요.
- 설치 스크립트 `install.sh`는 기본 경로가 `/usr/local/bin`이고 필요하면 sudo를 써요. npm 패키지는 postinstall에서 61MB 바이너리를 받는데, 체크섬은 확인해요. 이번에는 둘 다 쓰지 않고 바이너리를 직접 받았어요.
- 아직 변화가 빨라요. 2026년 5월에 공개됐는데 한 주 사이에 v1.14.4부터 v1.14.6까지 패치 릴리스가 세 번 나왔어요. 스킬과 CLI 버전도 따로 움직여서 SKILL.md에는 `--format`을 지원하지 않는 CLI 버전에 대응하는 절차까지 들어 있어요.

> **주의: 설정이 없으면 환경변수와 ~/.zshrc에서 키를 찾아 써요**
>
> OCR 설정이 없을 때는 `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_MODEL` 환경변수를 먼저 봐요. 그다음에는 `~/.zshrc`, `~/.bashrc`, `~/.bash_profile`, `~/.profile`에 적힌 `export ANTHROPIC_*`까지 읽어서 쓰고요. `internal/llm/resolver.go`에 그렇게 짜여 있어요. 회사 PC라면 셸에 넣어 둔 개인 키가 모르는 사이에 리뷰에 쓰일 수 있어요. 이번에는 `env -i`와 가짜 HOME을 쓰는 `ocr-sandbox.sh`로 막았어요. 키를 찾을 때 OCR 설정을 가장 먼저 보니까, 처음 써 볼 때는 이렇게 빈 환경에서 돌리거나 `ocr config`로 쓸 제공자부터 정해 두는 게 안전해요.

## 어디에 써먹을 수 있을까

### FE 코드의 보안 규칙 점검 (해 봤어요)

innerHTML·dangerouslySetInnerHTML에는 DOMPurify 필수, URL 값에는 encodeURIComponent 필수 같은 팀 규칙을 `.opencodereview/rule.json`으로 저장소에 커밋해 둬요. 그러면 누가 리뷰를 돌려도 같은 기준이 붙어요. 예제에서는 이 기준으로 XSS 3곳과 인코딩 누락 1곳이 지적됐고 그중 2건은 브라우저에서도 재현됐어요.

### 키 없이 커밋 전 셀프 리뷰 (해 봤어요)

Claude Code나 Codex에 위임 스킬을 프로젝트 범위로 설치한 다음 "main 대비 이 브랜치 리뷰해 줘"라고 시키면 돼요. 리뷰할 파일 목록은 OCR이 정해 주니까 에이전트가 파일을 건너뛰면 커버리지에서 드러나요. 다만 지적의 질은 호스트 모델에 달려 있어요.

### 리뷰 대상 선별기만 따로 쓰기 (해 봤어요)

`ocr delegate preview --format json`은 LLM 없이 lock, dist, 테스트, 비밀, 바이너리 파일을 걸러 내고 그 사유까지 JSON으로 돌려줘요. 다른 리뷰 봇이나 사내 스크립트에 넘길 파일 목록이 필요할 때 그대로 가져다 쓸 수 있어요.

### PR 자동 리뷰 (아이디어, 키 필요)

저장소에 든 GitHub Actions용 `action.yml`을 쓰면 PR이 열릴 때 줄 단위 인라인 코멘트와 고정 요약 코멘트를 남기고 다음 커밋에서는 새 지적만 덧붙여요. `examples/`에는 GitLab CI, Gerrit, Bitbucket, Codeup용 게시 스크립트도 있어서 사내 Git 플랫폼에 붙일 때 참고가 돼요. `--format sarif`로 코드 스캐닝 도구에 넘기거나 사내 LLM 게이트웨이를 custom provider로 지정할 수도 있어요. 이번에는 키가 없어서 이쪽은 해 보지 못했어요.

### 현대화(as-is → to-be) 화면의 PR 검토 (아이디어)

레거시 JSP는 `include`로 리뷰 대상에 넣고 to-be 화면 경로에는 "as-is 화면의 입력 검증·권한 체크를 빠뜨리지 말 것" 같은 규칙을 붙여요. 요구사항 문서는 `--background-file`로 넘길 수 있어요. diff가 없는 레거시 폴더는 `ocr scan --path`로 파일 전체를 훑으면 되는데 이건 키가 필요해요. 여기서 확인한 건 JSP include까지이고 나머지는 아이디어예요.

## 마치며

Open Code Review는 무엇을 어떤 기준으로 볼지는 코드로 정하고 무엇이 문제인지는 LLM에게 맡기는 도구예요. 키 없이 써 본 위임 모드에서는 앞쪽, 그러니까 파일 선별과 규칙 매칭이 정확하게 동작했어요. 뒤쪽의 지적은 내가 쓰는 코딩 에이전트의 몫이에요. 코딩 에이전트를 이미 쓰면서 팀 규칙으로 리뷰 기준을 맞추고 싶다면 부담 없이 시작해 볼 만해요. 전체 모드의 리뷰 품질은 키를 넣고 따로 확인해야 해요.

바로 시작하려면 리뷰 대상 미리 보기부터 해 보세요. 키도 필요 없고 어떤 파일이 왜 빠지는지가 한눈에 보여요. 그다음에 위임 스킬을 프로젝트에 등록하고 에이전트에게 리뷰를 맡기면 돼요. 혹시 키를 셸 설정 파일에 넣어 두었다면 위의 주의할 점부터 읽어 주세요.

```
# 리뷰 대상 미리 보기 (키 필요 없음)
ocr review --preview --from main

# 위임 스킬을 프로젝트에 등록
npx skills add alibaba/open-code-review
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Git 2.54.0 (Apple), Node 22.23.3, ocr v1.14.6 darwin/arm64 (릴리스 바이너리), skills CLI 1.9.0, TypeScript 5.6.3, Playwright 1.63.0 (uv) |
| 필요한 것 | Git 2.41+, ocr 바이너리. 위임 모드는 키 없음, 전체 모드는 LLM 키 |
| 실행 결과 | 부분 성공. 위임 모드와 키 없이 되는 기능은 모두 실행했고, 전체 모드는 키가 없어 건너뜀 |
| 설치·첫 실행까지 | 약 1분 (61MB 바이너리 다운로드 8초) |
| 라이선스 · 스타 | Apache-2.0 · ★ 57,555 (2026-12-01) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/open-code-review` (28MB). 작업 폴더 `~/Desktop/Dev/OSS/work/open-code-review` (61MB, 대부분 ocr 바이너리) |
| 폴더 밖에 남은 것 | 캐시뿐이에요. `~/.npm/_npx`(skills@1.9.0, typescript@5.6.3), uv 캐시(playwright). `~/.opencodereview`는 생기지 않았어요(OCR\_HOME을 작업 폴더 work/open-code-review로 지정). 띄운 서버(5460 뷰어, 5461 목 서버)는 모두 껐어요. |
| 위임 모드 산출물 | `work/open-code-review/delegate-review/result.json`, `report.txt`, `logs/40-delegate-session.txt` |

```
# 0. 준비
git clone --depth 1 https://github.com/alibaba/open-code-review ~/Desktop/Dev/OSS/repos/open-code-review
W=~/Desktop/Dev/OSS/work/open-code-review
curl -fsSL -o $W/bin/opencodereview-darwin-arm64 .../releases/download/v1.14.6/opencodereview-darwin-arm64
curl -fsSL -o $W/bin/sha256sum.txt .../releases/download/v1.14.6/sha256sum.txt
shasum -a 256 $W/bin/opencodereview-darwin-arm64        # 체크섬 일치
# ocr-sandbox.sh = env -i PATH=$W/bin:/usr/bin:/bin HOME=$W/home OCR_HOME=$W/ocrhome ocr "$@"

# 1. CLI 확인
ocr --version; ocr --help; ocr <sub> --help
ocr llm providers

# 2. 예제 저장소 (main: 골격 커밋 / feature/user-search: 버그 심은 커밋, 13 files +178)
cd $W/sample-shop
ocr review --preview --from main
ocr review --from main --audience agent                 # 키 없음 → exit 1

# 3. 위임 모드 (SKILL.md 순서)
env -i PATH=... HOME=$W/home npx -y skills@1.9.0 add ~/Desktop/Dev/OSS/repos/open-code-review --list
env -i PATH=... HOME=$W/home npx -y skills@1.9.0 add ~/Desktop/Dev/OSS/repos/open-code-review \
    --skill open-code-review-delegate -a claude-code -y --copy
ocr delegate preview --from main
ocr delegate preview --format json --from main
ocr delegate rule --format json --from main <8 paths>
git --no-pager diff --no-ext-diff --no-textconv --no-color --output=$W/diffs/<f>.diff 9d461e1..HEAD -- "<f>"   # ×8
#   → 파일별 리뷰 → delegate-review/result.json, report.txt → rm -rf $W/diffs
python3 -I tools/check_delegate_result.py logs/21-delegate-preview.json delegate-review/result.json sample-shop HEAD

# 4. 규칙
ocr rules check src/client/UserCard.tsx                 # 내장 규칙
# .opencodereview/rule.json 추가(include **/*.jsp, src/client 팀 규칙)
ocr rules check src/client/UserCard.tsx                 # Project 규칙 병합
ocr delegate preview                                    # legacy/userList.jsp: include 전 unsupported_ext / 후 리뷰 대상

# 5. 재현과 뷰어
npx -y -p typescript@5.6.3 tsc --target es2020 --module es2020 --lib es2020,dom --outDir js search.ts
python3 -I tools/mock_server.py $W/xss-demo 5461 &     # 캡처 후 kill
ocr viewer --addr localhost:5460 --open=never &          # 캡처 후 kill
lsof -i :5460; lsof -i :5461                            # 둘 다 비어 있음
```
