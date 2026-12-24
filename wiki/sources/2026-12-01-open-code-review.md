---
name: 2026-12-01-open-code-review
description: "원문 글: Open Code Review, 리뷰는 내 에이전트가. 알리바바가 공개한 오픈소스 코드 리뷰 CLI입니다. 검토 대상 파일 선별과 경로별 규칙 매칭은 결정론적 코드가 수행하고 실제 줄 단위 결함 지적은 LLM이 담당합니다."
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

알리바바가 공개한 오픈소스 코드 리뷰 CLI입니다. 검토 대상 파일 선별과 경로별 규칙 매칭은 결정론적 코드가 수행하고 실제 줄 단위 결함 지적은 LLM이 담당합니다.

## 요약

알리바바가 공개한 오픈소스 코드 리뷰 CLI입니다. 버그를 심은 브랜치를 API 키 없는 위임 모드로 검증한 결과, OCR이 노이즈 파일을 걸러 내고 경로별 규칙을 매칭한 뒤 호스트 Claude Code가 6종 결함을 전수 포착했습니다.

**판정: 기존 코딩 에이전트와 결합하는 위임 모드로 도입 권장** Claude Code나 Codex를 이미 사용 중이면서 저장소에 커밋한 팀 규칙으로 리뷰 기준을 통일하려는 팀에 적합합니다. 단 위임 모드의 실제 결함 검출 품질은 OCR이 아니라 호스트 모델 역량에 좌우됩니다.

### API 키 없는 위임 모드 리뷰 5단계 흐름

1. **팀 규칙 정의**: `.opencodereview/rule.json`에 경로 패턴별 프런트엔드 보안 규칙을 작성합니다.
2. **검토 대상 선별**: `ocr delegate preview`가 모델 없이 13개 중 소스 8개만 추리고 제외 사유를 기록합니다.
3. **규칙 그룹 묶기**: `ocr delegate rule`이 동일 규칙이 적용되는 파일들을 네 묶음으로 분류해 반환합니다.
4. **호스트 에이전트 리뷰**: Claude Code가 파일별 diff와 매칭 규칙을 읽고 `result.json`에 줄 단위 지적을 적습니다.
5. **커버리지 사후 검증**: 내장 검증기가 없어 자체 스크립트로 대상 파일 8/8 전수 검토 완료를 대조했습니다.

### 노이즈 파일 배제 정확도와 내장 규칙의 실제 동작 방식을 검증했습니다

AI 코드 리뷰 도구가 잠금 파일이나 번들 산출물에 코멘트를 달거나 핵심 컴포넌트를 누락하면 실무에서 쓰기 어렵습니다.

알리바바가 2026년 5월 공개한 Open Code Review를 대상으로 프런트엔드 XSS 방지 규칙 적용과 레거시 JSP 파일 검토 편입 가능성을 API 키 없는 위임 모드로 시험했습니다.

- 57,555 개: 검증 시점 기준 GitHub 스타 수
- 70 개: 언어별로 내장된 마크다운 리뷰 규칙 문서 수
- 144 개: 기본 인식 확장자 수, `.jsp`는 수동 추가 필요
- 30 개: 전체 모드에서 지원하는 내장 LLM 공급자 수

### 파일 선별은 Go 바이너리가 결정론적으로 수행하고 내장 규칙은 프롬프트 문서입니다

단일 바이너리 `ocr`가 Git diff에서 노이즈를 걷어 내고 경로에 맞는 언어별 규칙 문서를 짝지어 주면 이후 줄 단위 결함 판단은 LLM이 맡습니다.

내장 규칙의 실체는 정적 분석기가 아닌 자연어 체크리스트이므로 파일 선별과 규칙 매칭까지만 결정론적으로 동작하며, 이번 검증에서는 키가 불필요한 위임 모드를 구동했습니다.

**전체 네이티브 모드**

- OCR이 직접 LLM API를 호출해 병렬 리뷰 수행
- 줄 번호 위치 보정 및 자체 반성 필터 작동
- 외부 API 키 필수 항목이라 이번 검증에서는 생략

**에이전트 위임 모드**

- OCR은 정제된 대상 파일과 규칙 묶음만 전달
- Claude Code나 Codex가 자체 모델로 코드 검토
- 별도 API 키 없이 동작하며 본문에서 전 과정 검증

### 버그와 노이즈를 섞은 13개 변경 파일 중 소스 8개만 정확히 추려 냈습니다

Express와 React 기반 샘플 브랜치에 SQL 인젝션, XSS, 경쟁 상태 등 결함 6종과 함께 잠금 파일, 압축 번들, `.npmrc`, 테스트, 이미지를 섞어 커밋했습니다.

`--preview` 실행 결과 노이즈 파일 5개가 명확한 사유와 함께 전부 제외되었으며, 격리 환경에서 실행한 전체 모드는 0.25초 만에 키 미설정 오류와 함께 자격 증명 탐색 순서를 출력했습니다.

- 13 → 8 파일: 전체 변경 파일 중 실제 리뷰 대상으로 선별된 소스 수, 1회
- 5 개: `secret_exclude`, `default_path`, `binary` 사유로 배제된 노이즈 수
- 0.25 초: 빈 환경에서 전체 모드 실행 시 키 부재 오류 종료 시간, 1회

### 저장소에 커밋한 팀 보안 규칙이 기본 TS 규칙 뒤에 병합됨을 확인했습니다

호스트 설정을 건드리지 않고 샘플 프로젝트 로컬에만 위임 스킬을 설치한 뒤 `.opencodereview/rule.json`에 DOMPurify 정화, URL 인코딩, `useEffect` 의존성 규칙을 작성했습니다.

`merge_system_rule: true`를 켜고 `ocr rules check`로 조회하자 내장 규칙 뒤에 팀 규칙이 정상 결합되며 출처 표기가 `Project`로 전환되었습니다.

1. **CLI `--rule` 플래그**: 규칙 중복 시 최우선으로 덮어쓰는 실행 인자입니다.
2. **프로젝트 `.opencodereview/rule.json`**: 저장소에 커밋해 팀원 전체가 공유하는 경로별 규칙입니다.
3. **전역 `~/.opencodereview/rule.json`**: 개별 개발자 홈 디렉터리에 두는 개인 규칙입니다.
4. **언어별 내장 규칙 문서**: 별도 지정이 없을 때 기본 매칭되는 70개 체크리스트입니다.

### 4개 규칙 묶음으로 8개 파일을 전수 검토해 심어 둔 결함 6종을 모두 잡았습니다

`ocr delegate rule`이 8개 파일을 기본, TS/JS, 팀 커스텀, Java 네 묶음으로 분류해 주었고 호스트 Claude Code가 이를 읽어 총 18건(Critical 2, High 7 등)의 코멘트를 작성했습니다.

심어 둔 6종 결함 전수에 더해 비동기 예외 누락과 API 응답 필드 불일치까지 잡아냈으며 팀 규칙이 인코딩 누락 지적의 직접 근거로 쓰였습니다. CLI에 결과 검증기가 없어 자체 스크립트로 8/8 커버리지를 확인했습니다.

*[그림] 위임 모드 최종 보고서 화면이며 파일 선별과 규칙 매칭은 OCR이, 결함 판정은 Claude Code가 수행했습니다.*

### 검출된 XSS 지적 2건을 모의 서버와 헤드리스 브라우저에서 실제로 재현했습니다

`search.ts`에서 지적된 DOM XSS와 저장형 XSS가 실제 발현되는지 확인하기 위해 악성 bio를 반환하는 로컬 서버를 띄우고 `<img onerror>` 검색어로 접속했습니다.

상단 검색 제목과 결과 목록 양쪽에서 모두 스크립트 실행이 확인되어 유효한 보안 결함임을 입증했습니다.

*[그림] search.ts의 두 XSS 지적을 헤드리스 브라우저에서 실제 재현해 텍스트가 변조된 화면입니다.*

### 수동 include 설정으로 JSP를 편입시켰으며 세션 뷰어는 전체 모드 전용입니다

기본 제외되던 `.jsp` 파일도 `rule.json`에 `include` 패턴을 추가하자 즉시 검토 대상에 들어오고 전용 규칙이 매핑되었습니다(`.vue`와 `.svelte`는 범용 `default.md` 적용).

로컬 5460 포트로 띄운 `ocr viewer`는 전체 모드 실행 기록만 읽어 들이므로 위임 모드 단독 사용 시에는 빈 화면으로 표시됩니다.

*[그림] 내장 세션 뷰어 화면이며 위임 모드 산출물은 자동 적재되지 않아 목록이 비어 있습니다.*

### 검증 결과

**된 것**

- LLM 없이 잠금 파일, 빌드 산출물, 시크릿, 바이너리를 걸러 내고 제외 사유를 명시함
- 저장소에 커밋한 팀 커스텀 보안 규칙이 실제 인코딩 및 훅 결함 지적의 근거로 작동함
- `include` 설정 한 줄 추가로 기본 미지원인 `.jsp` 파일을 검토 대상에 편입시킴
- 61MB 단일 Go 바이너리와 공식 해시 체크섬 제공으로 별도 런타임 없이 즉시 구동됨

**안 된 것과 아쉬운 점**

- API 키가 필요한 전체 모드를 생략해 공식 벤치마크와 반성 필터 효과는 미검증함
- 내장 규칙이 정적 파서가 아닌 자연어 체크리스트여서 결과가 결정론적이지 않음
- 위임 모드가 생성한 결과 JSON을 CLI가 검증하거나 내장 뷰어에 연동하지 못함
- `*.test.ts` 등 단위 테스트 파일이 기본 설정에서 검토 제외 대상으로 빠짐

### 적합한 상황

**적합한 경우**

- Claude Code나 Codex를 주력으로 쓰며 추가 API 과금 없이 셀프 리뷰를 돌릴 팀
- 디렉터리별 프런트엔드 보안 및 코딩 규칙을 저장소에 코드로 버전 관리할 때
- 자체 리뷰 봇 앞단에 붙일 결정론적 Git diff 파일 선별기가 필요할 때

**맞지 않는 경우**

- 실행할 때마다 100% 동일한 결과를 보장하는 정적 분석 린터를 찾는 경우
- 별도 LLM API 키 발급 없이 CI 단계의 PR 자동 코멘트 게시까지 기대하는 경우

### 활용 시나리오

- **프런트엔드 보안 규칙을 팀 저장소에 고정해 리뷰할 때** [직접 확인]: DOMPurify나 `encodeURIComponent` 규칙을 `.opencodereview/rule.json`에 커밋해 XSS 3곳과 인코딩 누락을 잡아내고 브라우저 재현까지 확인했습니다.
- **추가 API 키 없이 로컬 커밋 전에 셀프 리뷰를 돌릴 때** [직접 확인]: 위임 스킬을 프로젝트에 설치해 기준 브랜치 대비 누락 파일 없는 전수 리뷰를 수행했으며 검출 품질은 호스트 모델에 좌우됩니다.
- **자체 리뷰 스크립트 앞단의 파일 선별기로만 활용할 때** [직접 확인]: `ocr delegate preview --format json`으로 모델 호출 없이 잠금 파일과 빌드 산출물, 시크릿을 제거한 대상 목록과 제외 사유를 추출했습니다.
- **CI 파이프라인에서 PR마다 자동 인라인 코멘트를 달 때** [아이디어]: 동봉된 `action.yml`이나 GitLab, Gerrit 예시 스크립트로 증분 코멘트와 SARIF 리포트를 올리는 구성이며 API 키가 없어 실행하지 않았습니다.
- **레거시 JSP와 신규 이관 화면이 섞인 PR을 검토할 때** [일부 확인]: `include`로 JSP를 대상에 넣고 신규 경로에 입력 검증 보존 규칙을 붙이는 방식이며 JSP 편입 동작까지만 직접 확인했습니다.

### 설치 전 확인 사항

- [높음] 전용 설정이 없으면 환경변수뿐 아니라 `~/.zshrc` 등 셸 설정 파일까지 직접 파싱해 `ANTHROPIC_*` 키를 사용하므로 초기에는 격리 환경이나 `ocr config` 설정이 필수입니다.
- [중간] 공식 `install.sh`는 `/usr/local/bin` 경로와 sudo 권한을 사용할 수 있으므로 프로젝트 로컬에 릴리스 바이너리를 직접 받아 쓰는 편이 안전합니다.
- [중간] 위임 스킬은 호스트 에이전트 권한으로 동작하므로 전역 대신 대상 프로젝트 범위로만 설치하기를 권합니다.

### 시작 명령

사전 미리 보기는 모델 호출 없이 제외 파일과 사유를 즉시 출력하며, 셸 설정에 API 키가 있다면 상단 주의사항부터 확인해야 합니다.

```
# API 키 없이 현재 브랜치의 리뷰 대상 선별 결과 미리 보기
ocr review --preview --from main

# 프로젝트 로컬에 위임 리뷰 스킬 등록
npx skills add alibaba/open-code-review
```

## 세 줄 요약

- Git diff에서 검토할 소스 파일만 추려 언어 및 경로별 규칙 문서를 결합한 뒤 LLM에 전달하는 `ocr` CLI입니다. 자체적으로 LLM API를 호출하는 전체 모드와 Claude Code 등 호스트 코딩 에이전트에 판단을 넘기는 위임 모드 두 가지를 제공합니다.
- 의도적으로 취약점을 심은 브랜치를 외부 API 키 없이 위임 모드로 검토한 결과 노이즈를 제외한 8개 대상 파일을 빠짐없이 검사했고 SQL 인젝션, XSS, null 역참조, 동시성 경쟁 상태를 모두 포착했습니다. 단 실제 결함 판정은 호스트 에이전트인 Claude Code 모델이 수행한 결과이며 API 키가 필요한 전체 모드는 실행하지 않았습니다.
- 이미 코딩 에이전트를 사용 중이면서 프로젝트 저장소에 커밋된 팀 보안 및 코드 규칙으로 PR 리뷰 기준을 통일하려는 팀에 적합합니다.

AI 코드 리뷰 도구 도입 시 우선 검증할 요소는 검토 대상 필터링의 정확성과 내장 규칙의 실체 두 가지입니다. 잠금 파일이나 빌드 산출물에 불필요한 코멘트를 달거나 정작 핵심 변경 파일을 누락하면 실무 신뢰도가 급격히 떨어지기 때문입니다.

Open Code Review는 알리바바가 사내 운영 도구를 2026년 5월 오픈소스로 공개한 프로젝트로 작성일 기준 GitHub 스타 57,555개를 기록했습니다. 공식 문서는 NPE, 스레드 안전성, XSS, SQL 인젝션 내장 규칙을 강조하는데, 프런트엔드 실무에서 innerHTML이나 dangerouslySetInnerHTML 기반 XSS를 팀 커스텀 규칙으로 통제할 수 있는지와 레거시 JSP 파일을 검토 범위에 포함할 수 있는지를 중점 확인했습니다.

이를 위해 보안 취약점과 동시성 버그를 심은 소규모 예제 저장소를 구성하고 외부 API 키 없이 검증 가능한 위임 모드 전 과정을 직접 실행했습니다.

## 결정론적 파일 선별기(Go 바이너리)와 마크다운 체크리스트 규칙의 분리

코어 실행 파일은 단일 Go 바이너리인 `ocr`입니다. 먼저 Git diff를 분석해 잠금 파일, `dist/` 빌드 산출물, 테스트 코드, `.npmrc` 등 민감 설정, 바이너리 파일을 일괄 배제하고 남은 대상 파일에 `ts_js_tsx_jsx.md`, `java.md` 같은 70개 언어별 내장 규칙 문서를 매핑합니다. 이후 LLM 에이전트가 해당 파일과 주변 참조 코드를 읽으며 줄 단위 코멘트를 작성합니다.

유의할 점은 공식 문서가 내세우는 내장 규칙이 AST 정적 분석기가 아니라 LLM에 주입할 마크다운 프롬프트 체크리스트라는 사실입니다. 전용 규칙이 없는 일반 HTML 파일에 매핑되는 기본 문서를 열람하면 구조가 명확히 드러납니다.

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

출력된 내용은 모델에 확인을 지시하는 자연어 질문 목록입니다. API 키 없이 항상 동일한 결과를 보장하는 결정론적 영역은 대상 파일 필터링과 제외 사유 산출, 규칙 문서 매칭까지이며 실제 결함 식별 품질은 전적으로 모델 성능에 좌우됩니다.

구동 방식은 두 갈래로 나뉩니다. **전체(네이티브) 모드**는 OCR 바이너리가 직접 LLM API를 호출하고 줄 번호 보정 및 자체 반성(reflection) 필터까지 수행합니다. 반면 **위임 모드**는 OCR이 대상 목록과 매칭된 규칙 묶음만 생성하고 실제 코드 독해와 코멘트 작성은 Claude Code나 Codex 같은 호스트 에이전트가 자체 모델로 처리합니다. 제공되는 스킬 역시 `open-code-review`와 `open-code-review-delegate`로 분리되어 있으며 이번 검증에서는 무키 구동이 가능한 위임 모드를 집중 시험했습니다.

*[그림] 위임 모드로 생성된 최종 리뷰 보고서 화면입니다. 파일 선별과 규칙 매칭은 OCR CLI가 수행했고 결함 분석과 보고서 작성은 호스트 에이전트인 Claude Code가 open-code-review-delegate 스킬의 SKILL.md Step 5~6 양식에 맞춰 생성했습니다.*

## 격리 래퍼 환경의 위임 모드 전 과정 및 XSS 브라우저 재현 검증

Apple M5 Pro macOS 환경에서 공식 릴리스 바이너리를 내려받아 검증했습니다. 호스트 환경변수와 셸 설정 파일에서 API 키를 자동 탐색하는 동작을 원천 차단하기 위해 모든 `ocr` 실행은 `env -i`로 환경을 비우고 HOME과 OCR\_HOME을 작업 폴더 내부 빈 디렉터리로 격리한 `ocr-sandbox.sh` 래퍼로 수행했습니다.

```
#!/bin/sh
# Run ocr with an empty environment: fake HOME and OCR_HOME inside _work,
# so it cannot pick up API keys from the real env or shell rc files.
W="$HOME/Desktop/Dev/OSS/work/open-code-review"
exec env -i PATH="$W/bin:/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin" \
  HOME="$W/home" OCR_HOME="$W/ocrhome" \
  TERM=xterm-256color LANG=en_US.UTF-8 "$W/bin/ocr" "$@"
```

### 사전 빌드 바이너리 체크섬 검증과 12개 하위 명령 확인

별도 Go 툴체인 설치 없이 GitHub 릴리스에서 darwin-arm64 바이너리를 내려받아 동봉된 `sha256sum.txt` 해시 일치를 확인했습니다. npm 배포 패키지의 postinstall 스크립트 역시 동일한 공식 릴리스 URL에서 바이너리를 받아 체크섬을 대조하는 구조이며 외부 미확인 호스트 통신은 없었습니다.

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

61MB 단일 바이너리 수신에 8초, 설치부터 첫 명령 응답까지 약 1분이 소요되었습니다. 총 12개 하위 명령 중 핵심은 변경분 검토용 `review`, 전체 파일 검토용 `scan`, 무키 위임용 `delegate`(도움말에 `no LLM required` 명시) 및 `rules`, `session`, `viewer`입니다.

### 취약점과 노이즈 파일을 함께 심은 샘플 브랜치의 사전 필터링

작업 폴더 내에 Express 백엔드와 React 프런트엔드로 구성된 `sample-shop` 저장소를 만들고 `feature/user-search` 브랜치에 13개 파일, 178줄 변경을 커밋했습니다. `users.ts`의 SQL 인젝션, `search.ts` 및 `UserCard.tsx`의 innerHTML과 dangerouslySetInnerHTML 기반 XSS, null 역참조, TS 및 Java 양쪽의 재고 차감 경쟁 상태를 심었고 필터링 검증을 위해 잠금 파일, `dist/*.min.js`, 단위 테스트, `.npmrc`, PNG 이미지를 함께 섞었습니다.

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

LLM 호출 없이 동작하는 `--preview` 실행 결과 전체 13개 파일 중 정확히 소스 파일 8개만 검토 대상으로 선별되었고 나머지 5개 노이즈 파일은 secret\_exclude, default\_path, binary 사유와 함께 전부 배제되었습니다. 단 기본 규칙상 `*.test.ts` 같은 테스트 코드도 자동 제외된다는 점은 유의해야 합니다.

### 빈 환경에서 확인한 전체 모드의 자격 증명 탐색 순서

LLM 엔드포인트가 필수인 기본 전체 모드를 격리 환경에서 실행하자 0.25초 만에 키 미설정 오류로 종료되었습니다.

```
ocr review --from main --audience agent
```

*실행 결과*

```
Error: resolve LLM endpoint: no valid LLM endpoint configured; one of OCR_LLM_URL/OCR_LLM_TOKEN/OCR_LLM_MODEL, ~/.opencodereview/config.json, or ANTHROPIC_BASE_URL/ANTHROPIC_AUTH_TOKEN/ANTHROPIC_MODEL must be set
exit=1
```

출력된 오류 메시지와 `internal/llm/resolver.go` 소스 코드를 대조한 결과 자격 증명 탐색 순서는 전용 OCR 환경변수, `~/.opencodereview/config.json`, 호스트 `ANTHROPIC_*` 환경변수, 그리고 마지막으로 사용자 셸 프로필 파일 파싱 순이었습니다(실제 키 주입 실행은 생략).

```
ocr config provider        # 대화형: 제공자·키·모델 선택 후 연결 테스트
ocr llm test
ocr review --from main --analysis --format json -o result.json
```

코드와 문서로 확인한 전체 모드는 파일 번들링 기반 병렬 서브에이전트 리뷰, 대형 파일 사전 계획(plan), 코멘트 줄 번호 보정, 오탐 제거용 반성 필터 및 선택적 영향도 분석(`--analysis`)을 지원하며 text, json, sarif 포맷 출력과 `ocr viewer` 세션 저장 기능을 제공합니다. 키 없이 조회 가능한 `ocr llm providers` 목록에는 Anthropic, OpenAI, Gemini, Bedrock, DeepSeek, Kimi, 로컬 LiteLLM 등 30개 공급자가 등록되어 있습니다.

### 호스트 오염 없는 예제 저장소 로컬 위임 스킬 설치

공식 문서가 안내하는 `npx skills add alibaba/open-code-review` 실행 시 전역 설정 변경을 막기 위해 로컬 클론 경로를 소스로 지정하고 격리 HOME 상태에서 예제 저장소 프로젝트 범위로만 설치했습니다.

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

설치 결과 호스트의 `~/.claude`와 `~/.agents`는 변경 없이 보존되었고 `sample-shop/.claude/skills/open-code-review-delegate/SKILL.md`와 `skills-lock.json`만 깔끔하게 생성되었습니다(Claude Code 플러그인 방식인 `/plugin marketplace add alibaba/open-code-review` 및 `/plugin install open-code-review@open-code-review`를 통한 `/open-code-review:delegate-review` 등록은 문서로만 확인).

### 경로별 프런트엔드 보안 규칙 정의와 내장 규칙 병합 확인

검토 실행에 앞서 프로젝트 루트에 `.opencodereview/rule.json`을 작성해 팀 커스텀 보안 규칙을 주입했습니다. innerHTML 및 dangerouslySetInnerHTML 사용 시 `DOMPurify.sanitize()` 필수 적용, URL 파라미터 결합 시 `encodeURIComponent` 인코딩 강제, useEffect 의존성 배열 누락 금지에 더해 레거시 JSP 검토용 항목을 함께 정의했습니다.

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

설정 내 `merge_system_rule: true`를 지정하면 기본 내장 TS 규칙 하단에 팀 규칙이 결합됩니다. `ocr rules check` 명령으로 매칭 상태를 조회하자 기존 `Source: System built-in` 표기가 즉시 Project로 전환됨을 확인했습니다.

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

규칙 충돌 시 적용 우선순위는 CLI `--rule` 플래그, 프로젝트 로컬 `.opencodereview/rule.json`, 사용자 전역 `~/.opencodereview/rule.json`, 기본 내장 규칙 순서입니다.

### ocr delegate 명령을 통한 대상 파일 및 4개 규칙 그룹 추출

설치된 위임 스킬 SKILL.md 절차를 그대로 수행했습니다. 1단계인 `ocr delegate preview`에 에이전트 파싱용 `--format json` 플래그를 붙여 기준 merge-base와 검토 대상 목록을 확보했습니다.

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

일반 텍스트 출력 모드에서는 제외 파일에 취소선과 사유가 표기됩니다. 이어 2단계인 `ocr delegate rule`에 선별된 8개 파일 경로를 전달하자 동일한 규칙 조합이 적용되는 파일끼리 그룹화해 반환했습니다.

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

8개 파일은 총 네 묶음으로 분류되었습니다. `public/search.html`에는 일반 기본 규칙이, 백엔드 TS 파일 4개에는 내장 TS/JS 규칙이, 프런트엔드 경로인 `src/client` 하위 2개 파일에는 앞서 병합한 팀 커스텀 규칙이, 그리고 Java 파일 1개에는 Java 규칙이 정확히 배정되었습니다. 파일별 diff는 지침 명령에 따라 저장소 외부 임시 파일로 추출해 검토 후 정리했으며 전 과정 종료 코드 0으로 완료되었습니다.

```
git --no-pager diff --no-ext-diff --no-textconv --no-color \
  --output=<저장소 밖 경로> <merge_base>..HEAD -- "<path>"
```

### 8개 파일 전수 위임 리뷰 수행과 커버리지 검증 스크립트 대조

추출된 8개 파일과 매칭 규칙을 호스트 에이전트인 Claude Code로 순차 검토해 SKILL.md 규격 필드(path, content, start\_line, end\_line, category, severity)에 맞춰 `delegate-review/result.json`을 생성했습니다.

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

보고서 요약에는 파일 커버리지 수치(total, reviewed, skipped, coverage\_rate)와 함께 검색 폼 연결 경로가 404에서 새 검색 페이지로 변경된 점과 무인증 공개 API 3개 신설이라는 주요 동작 변경점 두 가지를 기록했습니다.

다만 OCR CLI 자체에는 위임 모드가 생성한 결과 JSON의 누락 여부를 재검증하는 하위 명령이 없습니다. 이에 사전 preview JSON과 결과 파일을 대조해 파일 누락, 줄 번호 범위, 열거형 값 유효성을 검사하는 보조 스크립트 `tools/check_delegate_result.py`를 직접 작성해 실행했습니다.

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

검증 결과 파일 커버리지 8/8(100%)을 충족했고 총 18건(Critical 2, High 7, Medium 6, Low 3)의 지적이 도출되었습니다. 사전 주입한 SQL 인젝션, DOM XSS, 저장형 XSS 2건, null 역참조, TS 및 Java 경쟁 상태 등 6종 결함 전수가 Critical 또는 High로 적발되었으며, 의도하지 않았던 Express 4 비동기 예외 누락, 수량 검증 부재, useEffect 의존성 누락, 프로필 API의 bio 필드 반환 누락까지 추가로 포착되었습니다. 특히 팀 규칙으로 추가한 인코딩 및 훅 의존성 조항이 search.ts:14와 UserCard.tsx:8-12 지적의 직접적인 근거로 작동했습니다.

단 이 검출 정확도는 호스트 모델인 Claude Code의 추론 능력에서 나온 결과입니다. 위임 모드에서 OCR의 역할은 검토할 파일 8개와 적용 규칙을 확정해 주는 전처리까지이며 코어 엔진의 줄 번호 보정이나 반성 필터는 개입하지 않습니다.

### 검출된 XSS 취약점 2건의 헤드리스 브라우저 실제 발현 검증

네이티브 스킬 지침의 재현성 분류 기준을 참고해 search.ts에서 지적된 XSS 2건의 실제 발현 여부를 검증했습니다. `search.ts`를 tsc로 컴파일한 뒤 악성 HTML이 포함된 사용자 bio를 반환하는 로컬 모의 서버(`tools/mock_server.py`, 127.0.0.1:5461)를 띄우고 검색어 파라미터 q에 `<img onerror>` 페이로드를 주입해 헤드리스 브라우저로 접속했습니다.

```
npx -p typescript@5.6.3 tsc --target es2020 --module es2020 \
  --lib es2020,dom --outDir js search.ts
python3 -I tools/mock_server.py xss-demo 5461
capture.py url 'http://localhost:5461/search.html?q=<img src=x onerror=…>'
```

*[그림] search.ts:11 및 :17-19 지적 사항을 실제 브라우저에서 재현한 캡처 화면입니다. 상단 제목과 목록 모두 주입된 onerror 스크립트가 실행되어 문구가 변조되었습니다.*

검색어 제목의 DOM XSS와 결과 목록 bio의 저장형 XSS 두 지점 모두 스크립트 실행이 확인되어 실제 유효한 취약점임을 입증한 뒤 모의 서버를 종료했습니다.

### rule.json include 설정을 통한 레거시 JSP 파일 검토 포함

내장 지원 확장자 144개에는 `.vue`, `.svelte`, `.html`, `.css`가 포함된 반면 `.jsp`가 빠져 있어 기본 상태에서는 `unsupported_ext` 사유로 제외됩니다. 이를 해결하기 위해 앞서 작성한 rule.json에 `"include": ["**/*.jsp"]` 설정을 추가하고 테스트용 JSP 파일을 생성해 전후 동작을 비교했습니다.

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

설정을 반영하자 즉시 JSP 파일이 검토 대상 목록에 편입되었고 함께 정의한 JSP 전용 보안 규칙도 정상 매핑되었습니다(참고로 기본 지원되는 `.vue`와 `.svelte`는 전용 언어 문서가 없어 범용 default.md 규칙이 적용됨, 확인 후 임시 JSP 파일 삭제).

### 내장 세션 뷰어 구동과 전체 모드 전용 한계 확인

JSONL 형식의 리뷰 기록을 웹 화면으로 열람하고 항목별 수정 및 무시 상태 표시, 세션 간 비교, 단일 오프라인 HTML 내보내기(`ocr session export`)를 지원하는 `ocr viewer`를 배정 포트 5460번으로 구동했습니다.

```
ocr viewer --addr localhost:5460 --open=never
```

*실행 결과*

```
Viewer ready: http://localhost:5460
```

*[그림] 세션 파일은 전체(네이티브) 모드 실행 시에만 기록되므로 위임 모드만 수행한 상태에서는 뷰어 목록이 비어 있습니다.*

## 검증으로 확인한 강점과 한계

### 확인한 강점

- 리뷰 대상 파일 선별이 완전히 결정론적이고 투명합니다. LLM 호출 없이 잠금 파일, 빌드 산출물, 테스트, 시크릿 설정, 바이너리를 정확히 걸러 내고 개별 제외 사유를 명시합니다.
- 별도 API 키 없이 기존 코딩 에이전트 구독만으로 위임 모드를 즉시 운용할 수 있으며 사전 확정된 파일 목록 덕분에 에이전트의 임의 파일 건너뛰기를 막아 줍니다.
- 경로 패턴별 팀 커스텀 규칙을 저장소 내부에 버전 관리할 수 있고 `ocr rules check`로 적용 여부를 즉시 검증할 수 있어 실무 리뷰 기준 통일에 효과적입니다.
- 외부 런타임 의존성 없는 단일 바이너리와 공식 해시 체크섬이 제공되어 도입 절차가 간결합니다.

### 아쉬운 점과 한계

- API 키가 필수인 전체 모드를 실행하지 못해 공식 README가 제시하는 정밀도 및 F1 수치, Claude Code 단독 대비 약 1/9 토큰 절감 주장, 위치 보정 및 반성 모듈의 실효성은 검증하지 못했습니다.
- 내장 규칙의 실체가 정적 분석 엔진이 아닌 자연어 마크다운 체크리스트여서 결정론적 검출을 보장하지 못하며 최종 리뷰 품질이 모델 역량에 종속됩니다.
- 위임 모드의 산출물 JSON을 OCR CLI가 다시 수집하거나 검증하지 않습니다. 스키마 준수 확인, PR 코멘트 게시, 내장 뷰어 연동을 지원하지 않아 커버리지 대조 스크립트를 별도로 작성해야 했습니다.
- 프런트엔드 및 레거시 파일 지원에 일부 공백이 있습니다. `.jsp`는 수동 `include` 등록이 필요하고 `.vue`와 `.svelte`는 전용 규칙 문서가 없으며 `*.test.ts`, `__tests__/`, `__snapshots__/` 등 테스트 코드가 기본 검토에서 빠집니다.
- 공식 `install.sh`는 `/usr/local/bin` 경로와 필요 시 sudo 권한을 요구하며 npm 패키지는 postinstall 단계에서 61MB 바이너리를 내려받으므로 격리 환경에서는 릴리스 바이너리 직접 배치가 안전합니다.
- 2026년 5월 공개 이후 일주일 사이 v1.14.4에서 v1.14.6까지 세 차례 패치가 나올 만큼 변경이 잦고 스킬 문서 내에도 구버전 CLI의 `--format` 미지원 우회 지침이 혼재해 있습니다.

> **주의: 미설정 시 호스트 환경변수 및 셸 프로필의 API 키 자동 수집 주의**
>
> `internal/llm/resolver.go` 코드 확인 결과 전용 설정 파일이 없으면 `ANTHROPIC_BASE_URL`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_MODEL` 환경변수를 먼저 읽고, 이어서 사용자 홈의 `~/.zshrc`, `~/.bashrc`, `~/.bash_profile`, `~/.profile` 파일을 직접 파싱해 `export ANTHROPIC_*` 선언값을 추출해 사용합니다. 업무용 PC의 셸 설정에 등록된 개인 또는 타 프로젝트 키가 의도치 않게 호출될 수 있으므로 초기 실행 시에는 `env -i` 격리 래퍼를 쓰거나 `ocr config`로 명시적 공급자 설정부터 먼저 생성해야 합니다.

## 실무 적용 시나리오

### 프런트엔드 보안 및 훅 규칙의 저장소 내재화 리뷰, 직접 확인

DOMPurify 정화 강제나 `encodeURIComponent` 인코딩 같은 팀 필수 규칙을 `.opencodereview/rule.json`으로 커밋해 두면 모든 작업자의 리뷰 세션에 동일 기준이 자동 결합됩니다. 이번 검증에서도 해당 규칙으로 XSS 3건과 인코딩 누락 1건을 잡아내고 브라우저 재현까지 확인했습니다.

### 별도 API 키 없는 로컬 커밋 전 에이전트 셀프 리뷰, 직접 확인

Claude Code나 Codex 프로젝트에 위임 스킬을 설치해 PR 생성 전 기준 브랜치 대비 변경분을 점검하는 용도입니다. OCR이 확정한 대상 목록 덕분에 파일 누락 없는 전수 검토를 유도할 수 있습니다.

### 사내 커스텀 리뷰 파이프라인용 무모델 파일 선별기, 직접 확인

`ocr delegate preview --format json` 명령만 단독 분리해 실행하면 LLM 비용 없이 잠금 파일과 빌드 결과물, 시크릿 파일을 걸러 낸 정제된 검토 대상 목록과 제외 사유 JSON을 얻을 수 있어 자체 리뷰 스크립트의 앞단 필터로 유용합니다.

### CI 파이프라인 연동 PR 인라인 자동 코멘트 게시, 아이디어 및 키 필요

저장소에 동봉된 GitHub Actions용 `action.yml`이나 `examples/` 내 GitLab CI, Gerrit, Bitbucket, Codeup 연동 스크립트에 모델 API 키나 사내 LLM 게이트웨이 custom provider를 붙여 PR마다 인라인 코멘트와 증분 리뷰, `--format sarif` 보안 리포트를 자동 게시하는 구성이며 키 미사용으로 실행하지 않았습니다.

### 레거시 JSP 및 신규 화면 병행 이관 PR의 권한 누락 점검, 일부 확인

`include` 설정으로 구형 JSP를 검토 범위에 넣고 신규 화면 경로에는 기존 입력 검증과 권한 분기 보존 규칙 및 `--background-file` 요구사항 문서를 결합해 이관 누락을 잡는 구상입니다(JSP 대상 편입까지만 직접 확인했으며 무diff 전체 폴더 스캔인 `ocr scan --path`는 키 필요 항목).

## 도입 판단과 시작 방법

Open Code Review는 검토 대상 파일 확정과 경로별 규칙 매칭이라는 결정론적 전처리를 코드로 해결하고 실제 코드 독해는 LLM에 맡기는 역할 분담이 명확합니다. 이미 코딩 에이전트를 쓰는 팀이라면 추가 API 비용 없이 위임 모드와 저장소 내장 `rule.json`만으로 일관된 팀 리뷰 체계를 즉시 구축할 수 있으며 전체 모드의 자체 필터링 성능은 별도 키 환경에서 추가 확인이 필요합니다.

도입 첫 단계로는 API 키 없이 동작하는 `--preview` 명령으로 현재 브랜치의 파일 선별 결과부터 확인하되, 셸 프로필에 환경변수 키가 등록되어 있다면 상단 주의사항을 먼저 점검하기를 권합니다.

```
# 리뷰 대상 미리 보기 (키 필요 없음)
ocr review --preview --from main

# 위임 스킬을 프로젝트에 등록
npx skills add alibaba/open-code-review
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Apple Git 2.54.0, Node 22.23.3, 공식 릴리스 바이너리 ocr v1.14.6 darwin/arm64, skills CLI 1.9.0, TypeScript 5.6.3, uv 기반 Playwright 1.63.0 |
| 요구 사항 | Git 2.41 이상 및 ocr 단일 바이너리. 위임 모드는 외부 API 키 불필요, 전체 모드는 LLM 공급자 API 키 필수 |
| 실행 결과 | 부분 성공: 무키 위임 모드 전 과정 및 부가 기능 실행 완료, 키가 필요한 전체 모드는 생략 |
| 설치 및 첫 실행 | 총 1분 이내, 61MB 릴리스 바이너리 다운로드 8초 소요 |
| 라이선스 및 스타 | Apache-2.0, 스타 57,555개 (2026-12-01) |
| 클론 및 작업 위치 | 클론 `~/Desktop/Dev/OSS/repos/open-code-review` 28MB, 작업 폴더 `~/Desktop/Dev/OSS/work/open-code-review` 61MB(대부분 ocr 바이너리 용량) |
| 폴더 밖에 남은 것 | 공용 캐시인 `~/.npm/_npx`(skills@1.9.0, typescript@5.6.3)와 uv Playwright 캐시 외 없음. OCR\_HOME을 작업 폴더 내부로 격리해 호스트 `~/.opencodereview` 미생성 확인, 구동했던 5460 뷰어 및 5461 모의 서버 프로세스 종료 완료 |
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
