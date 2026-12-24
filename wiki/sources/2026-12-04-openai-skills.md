---
name: 2026-12-04-openai-skills
description: "원문 글: OpenAI 공식 스킬 44종 검증, 산출물을 바꾼 위협 모델링 스킬. OpenAI가 Codex용 공식 스킬 44개를 모아 공개한 카탈로그이며 2026년 6월 deprecated 전환 이후 현재는 openai/plugins 저장소가 역할을 이어받았습니다."
metadata:
  type: "article"
  title: "OpenAI 공식 스킬 44종 검증, 산출물을 바꾼 위협 모델링 스킬"
  date: "2026-12-04"
  repo: "openai/skills"
  tags: ["AI×FE", "에이전트 스킬", "E2E 테스트", "보안 감사", "플러그인"]
  reading_minutes: 33
  byline: "github.com/openai/skills 읽는 데 33분 main 49f948f (2026-06-24)"
  human_page: "../../site/2026-12-04-openai-skills.html"
---

# OpenAI 공식 스킬 44종 검증, 산출물을 바꾼 위협 모델링 스킬

OpenAI가 Codex용 공식 스킬 44개를 모아 공개한 카탈로그이며 2026년 6월 deprecated 전환 이후 현재는 openai/plugins 저장소가 역할을 이어받았습니다.

## 요약

OpenAI가 Codex용 공식 스킬 44개를 모아 공개한 카탈로그 저장소입니다. 현재는 deprecated 상태이나 표준 형식 덕분에 Claude Code에서도 그대로 동작해 주요 스킬 세 가지를 직접 검증했으며 기준선 대비 실질적인 산출물 차이를 만든 항목은 `security-threat-model` 하나였습니다.

**판정: 조건부 추천합니다** 보안 위협 모델을 체계적인 문서로 남겨야 하는 팀이라면 `security-threat-model` 하나를 프로젝트 로컬 범위로 설치해 쓸 만합니다. 브라우저 QA와 일반 보안 점검 스킬은 무스킬 기준선과 탐지 결과가 같았으며 신규 도입 시에는 후속 저장소인 openai/plugins를 먼저 검토하는 편이 맞습니다. 모든 실험은 Claude Code 방식을 재현한 하위 세션 각 1회 측정 기준입니다.

### 스킬 구성과 실행 흐름

1. **카탈로그 구성**: `skills/` 하위 `.system` 5개와 `.curated` 39개로 분류돼 있습니다.
2. **프로젝트 설치**: Codex는 `$skill-installer`, Claude Code는 skills CLI로 복사합니다.
3. **지침 선택 열람**: 작업 요청에 부합하는 SKILL.md와 하위 참고 문서를 필요 시점에 읽습니다.
4. **계약 기반 산출**: 스킬에 정의된 질문 절차와 문서 양식에 맞춰 결과 보고서를 작성합니다.

### 보관 전환된 OpenAI 공식 스킬 카탈로그의 교차 호환성 점검

그동안 Fieldbook에서 Anthropic 공식 예제 저장소를 비롯한 여러 스킬 모음을 공통 실험대 앱으로 검증했으나 OpenAI 측 공식 카탈로그는 다루지 않았습니다. Codex 역시 Claude Code와 동일한 Agent Skills 규격의 SKILL.md를 사용하므로 Codex용 스킬을 Claude Code에 이식했을 때의 호환성과 실제 산출물 변화를 확인했습니다.

이 저장소는 2026-06-22부로 deprecated 처리됐으며 공식 README 상단에서도 신규 스킬은 openai/plugins 저장소를 참조하라고 안내합니다. 다만 Codex 기본 내장 스킬의 설계 방식을 파악하기 좋아 프런트엔드와 보안 관련 스킬을 중심으로 분석했습니다.

- 44 개: .system 5개와 .curated 39개를 합친 전체 스킬 수
- 29,317 스타: 2026-12-04 기준, 포크 2,086개
- 62 / 541 개: 후속 openai/plugins 저장소의 플러그인 및 SKILL.md 수

### 숨김 폴더 3단계 분류와 Codex 앱 전용 메타데이터 파일

전체 스킬은 세 개의 숨김 디렉터리에 등급별로 나뉘어 있으며 선택 설치 목록인 39개 중 절반가량은 Figma, Notion, Linear, Sentry, 클라우드 배포처럼 외부 서비스와 연동하는 스킬입니다.

Anthropic 저장소와 가장 구별되는 특징은 44개 전부에 포함된 `agents/openai.yaml` 파일입니다. 모델이 아닌 Codex 데스크톱 앱이 읽는 설정으로 화면 표시 이름, 아이콘, 기본 프롬프트를 정의하며 17개 스킬은 필수 MCP 서버 주소까지 선언합니다. 라이선스는 개별 스킬 단위로 부여돼 Apache 2.0이 31개, MIT가 5개이며 Figma 관련 8개는 오픈소스가 아닌 Figma Developer Terms 약관을 따릅니다.

1. **`.system` 5개**: `skill-creator`, `skill-installer` 등 최신 Codex 환경에 기본 내장되는 스킬
2. **`.curated` 39개**: `$skill-installer <이름>` 명령으로 선택 설치하는 공식 추천 목록
3. **`.experimental` 0개**: README에 설치 예시만 남아 있고 실제 디렉터리는 비어 있음

자동 실행 훅이나 패키지 설치 스크립트, 텔레메트리 전송 코드는 없었으며 22개 스킬에 포함된 보조 스크립트는 사용자가 관련 작업을 지시했을 때만 호출됩니다.

### 프런트매터 규격은 호환되나 본문 내 Codex 전용 경로 주의 필요

Codex 내장 설치 스크립트를 분리해 임시 `CODEX_HOME` 경로로 실행한 결과 0.60초 만에 설치됐고 Claude Code 환경에는 skills CLI로 1.96초 만에 복사됐으며 숨김 폴더 내부 스킬도 정상 탐색됐습니다.

문서 규격 역시 호환돼 `skill-creator` 내부 `quick_validate.py` 검사에서 44개 전부가 통과했습니다. 다만 본문 지침에는 `$CODEX_HOME` 고정 경로나 샌드박스 권한 격상 요청, `js_repl` 같은 Codex 전용 런타임 전제가 섞여 있어 타 에이전트에서는 경로 해석이나 대체 처리가 필요합니다.

**Claude Code에서 바로 호환되는 요소**

- SKILL.md 프런트매터 표준 필드인 `name`, `description` 등
- skills CLI 복사 및 셸 스크립트 실행 권한 유지
- `quick_validate.py` 규격 검증 44개 전수 통과

**Claude Code에서 무시되거나 막히는 요소**

- `agents/openai.yaml`에 정의된 UI 및 MCP 의존성
- `$CODEX_HOME/skills/...` 경로와 전용 샌드박스 용어
- `js_repl` 도구가 필수인 playwright-interactive 스킬

```
npx -y skills@1.9.1 add openai/skills --list
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
```

### 실험 1: playwright 스킬은 기준선과 동일한 5/5 탐지 기록

실행 검증은 Codex CLI 없이 동일 모델인 Claude Opus 5.5 하위 세션에 작업 규칙, 설치 스킬 요약, 요청문만 전달해 필요 시 SKILL.md를 스스로 읽게 하는 재현 환경에서 수행했습니다. 따라서 실제 Codex 런타임 동작과는 차이가 있습니다.

정답 결함 5개가 심어진 공통 QA 실험대에 투입하자 세션은 SKILL.md에 적힌 `$CODEX_HOME` 경로가 작업 폴더 외부임을 인지하고 로컬 `.claude/skills/` 경로로 고쳐 실행했습니다. 초기 재현은 playwright-cli 명령 12회로 확인한 뒤 다중 검증 항목은 직접 작성한 Playwright 스크립트로 마무리했습니다.

*[그림] 하위 세션이 playwright-cli로 캡처한 화면입니다. ORD-1003 행의 취소를 눌렀으나 모달에는 ORD-1001 정보가 표시됩니다.*

- 5/5: 정답 결함 5건 원인 줄까지 전수 탐지, 오탐 0, 1회 측정
- 386.6 → 439.7 초: 무스킬 기준선 대 이번 세션, 각 1회 동시 실행
- 103,420 → 116,251 토큰: 무스킬 기준선 대 이번 세션, 각 1회 측정

무스킬 기준선과 타 브라우저 스킬 모두 5/5를 기록했으며 동시 실행 편차를 감안하면 비용 차이도 크지 않습니다. 스킬이 바꾼 부분은 초반 탐색 몇 단계를 CLI로 수행한 절차뿐입니다.

### 실험 2: 사전 질문으로 위협 우선순위를 재조정한 security-threat-model

취약점 12개와 안전 미끼 3개를 심은 주문 조회 앱에 저장소 위협 모델 작성을 지시했습니다. 이 스킬의 핵심은 12,642바이트 분량 `prompt-template.md`에 정의된 엄격한 출력 계약으로 절 구성 순서, 13개 열을 갖춘 위협 표, `TM-001` 식별자, Mermaid 문법 제약과 함께 최종 보고서 작성 전 반드시 멈춰 사용자 확인을 받도록 강제합니다.

세션은 지침대로 전체 소스를 분석한 뒤 현재 가정 5개와 확인 질문 3개를 제시하고 대기했습니다. 개발자 역할로 내부망 전용 환경과 admin, cs, viewer 세 가지 역할 구성을 답해주자 35,411바이트 분량의 완성된 위협 모델 문서를 생성했습니다.

1. **1차 턴 133.0초**: 전체 코드 분석 및 빌드, 토큰, 경로 동작 4건 검증
2. **중간 대기 및 질문**: 전제 조건 5개 제시 후 운영 환경 질문 3개 발송
3. **개발자 배경 답변**: 내부망 전용, 역할 3종, `TOKEN_SECRET` 미확인 전달
4. **2차 턴 279.3초**: 식별된 위협 13건과 집중 검토 경로 14줄 문서화

*[그림] 세션이 보고서 본문에 작성한 Mermaid 다이어그램 렌더링 결과입니다. 템플릿의 문법 제한 규칙 덕분에 수정 없이 한 번에 그려졌습니다.*

심어 둔 취약점 12건 모두가 위협 표에 반영됐고 안전 미끼 3건은 위협 아님 항목으로 분리됐습니다. 단순 취약점 나열과 가장 달랐던 지점은 개발자 답변에 맞춘 우선순위 조정으로 내부망 전용 조건에 따라 데이터 경유 공격인 메모 XSS를 최우선 순위로 올렸고 미확인 상태인 `TOKEN_SECRET` 항목은 조건부 심각도로 표기했습니다.

### 실험 3: 탐지 건수는 같고 토큰만 1.75배 쓴 security-best-practices

동일한 취약 앱 사본에 코드 보안 문제 점검을 요청하자 세션은 `security-best-practices` 스킬을 선택했습니다. 감지된 프레임워크의 참고 문서를 전부 읽으라는 지침에 따라 Express, React, 웹 프런트엔드 공통 문서 세 개를 통째로 읽었습니다.

탐지한 취약점은 무스킬 세션과 동일하게 12건 전부였고 미끼 3건에도 속지 않았습니다. 심각도별로 분류된 17건짜리 별도 보고서 파일을 생성하고 항목별 수정 진행 여부를 묻는 마무리가 달랐으나 토큰이 1.75배 소모됐고 추가 참고 문서 열람이 새로운 취약점 발견으로 이어지지는 않았습니다.

- 12/12: 주입 취약점 탐지 수, 무스킬 세션도 12/12, 각 1회
- 82,959 → 145,570 토큰: 무스킬 대 이번 세션 토큰 비교, 1.75배, 각 1회
- 229.0 → 256.1 초: 무스킬 대 이번 세션 소요 시간, 각 1회

### Anthropic 공식 스킬 저장소와의 구성 비교

두 저장소 모두 모델 개발사가 제시한 표준 레퍼런스 성격을 띠며 파일 규격이 동일해 교차 설치는 간단하지만 본문이 전제하는 호스트 런타임 기능에서 차이가 갈립니다.

**openai/skills**

- 2026-06 deprecated 전환 후 openai/plugins로 이관
- 총 44개 스킬, 스타 29,317개
- 외부 SaaS 연동 및 보안 점검 스킬 비중이 높음
- skill-creator가 생성, 규격 검증, `openai.yaml` 작성 담당

**anthropics/skills**

- 지속 업데이트 중, 2026-12-01 커밋 확인
- 총 20개 항목, 스타 204,032개
- 오피스 문서 처리와 프런트엔드 디자인 비중이 높음
- skill-creator가 정량 평가, 벤치마크 집계, 결과 뷰어까지 포함

### 검증 결과

**된 것**

- skills CLI 단일 명령으로 Claude Code 프로젝트 로컬 설치 완료, 1.96초
- playwright 스킬 적용 세션에서 QA 실험대 결함 5/5 전수 탐지, 1회 측정
- security-threat-model의 사전 질의 후 위협 13건 도출 및 Mermaid 무오류 렌더링, 1회 측정
- security-best-practices의 취약점 12/12 탐지 및 심각도별 17건 보고서 파일 생성, 1회 측정

**안 된 것과 아쉬운 점**

- playwright 및 security-best-practices는 무스킬 기준선과 탐지 결과가 같으면서 토큰만 추가 소모
- 공식 README에 언급된 `.experimental` 폴더와 `create-plan` 스킬이 저장소에서 이미 삭제됨
- `js_repl` 전용 도구를 요구하는 playwright-interactive는 Claude Code에서 실행 불가
- 외부 계정 인증이 필요한 Figma 및 GitHub 조작 스킬은 문서와 코드만 정적 확인

### 적합한 상황

**적합한 경우**

- 신규 API나 관리자 화면 출시 전에 체계적인 보안 위협 모델 문서를 남겨야 하는 팀
- Claude Code와 Codex 양쪽 환경에서 동일한 스킬 디렉터리를 공유하려는 팀
- 자체 스킬 제작 시 `agents/openai.yaml` 구성이나 `quick_validate.py` 검증기를 참고하려는 경우

**맞지 않는 경우**

- 이미 Playwright를 활용 중이어서 브라우저 QA 탐지 건수 자체의 상승을 기대하는 경우
- 지속적으로 유지보수되는 최신 공식 카탈로그가 필요한 경우로 이때는 openai/plugins 우선 검토

### 활용 시나리오

- **설계 및 보안 리뷰 산출물을 문서로 남겨야 할 때** [직접 확인]: `security-threat-model`을 설치하고 운영 환경 질문 몇 가지에 답하면 우선순위가 조정된 위협 표와 검토 대상 경로 목록이 생성되며 취약 앱 예제에서 1회 검증했습니다.
- **팀 내에서 Claude Code와 Codex를 병행 사용할 때** [아이디어]: 표준 SKILL.md 규격이 같아 단일 스킬 폴더를 두 에이전트에 함께 배포할 수 있으나 `$CODEX_HOME` 경로나 샌드박스 용어는 몇 줄 손질해야 하는 아이디어입니다.
- **에이전트에 브라우저 기반 화면 QA를 맡길 때** [일부 확인]: playwright 스킬 추가 여부가 탐지 건수를 바꾸지는 않았으므로 이미 Playwright 환경이 있다면 별도 설치 대신 playwright-interactive의 점검 항목 문구만 프롬프트에 차용하는 편이 낫습니다.
- **사내 표준 스킬 작성용 검증 도구가 필요할 때** [직접 확인]: `agents/openai.yaml` 메타데이터 구조와 `quick_validate.py` 스크립트를 사내 템플릿 기준으로 삼을 수 있으며 양사 스킬 모두에 검증기를 직접 실행해 동작을 확인했습니다.

### 설치 전 확인 사항

- [중간] vercel-deploy 스킬은 로컬 Vercel CLI가 비로그인 상태일 때 프로젝트 파일을 압축해 `codex-deploy-skills.vercel.sh` 외부 엔드포인트로 무인증 업로드합니다. `.env` 파일은 제외하지만 소스 코드에 하드코딩된 비밀키는 그대로 포함되며 공개 미리보기 URL이 생성됩니다.
- [중간] migrate-to-codex 스킬은 기존 Claude Code 설정을 읽어 `~/.codex/config.toml` 등 홈 디렉터리 설정을 추가 확인 없이 바로 수정하도록 작성돼 있습니다.
- [낮음] playwright 스킬의 래퍼 스크립트가 버전 고정 없이 `npx --yes --package @playwright/cli`를 호출하므로 로컬에 패키지가 없으면 실행 시점 최신 버전을 외부에서 내려받습니다.
- [낮음] 저장소 루트에 통합 LICENSE 파일이 없고 스킬별로 라이선스가 상이하며 Figma 스킬 8개는 오픈소스 라이선스가 아닙니다.

### 시작 명령

검증 효과가 확인된 위협 모델 스킬 하나만 프로젝트 로컬 범위로 추가하는 명령입니다.

```
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill security-threat-model -y
# 에이전트에게: "이 저장소의 위협 모델을 만들어 줘" → 질문에 답하기
```

## 세 줄 요약

- 수록된 스킬은 Codex에 기본 탑재되는 `.system` 5개와 선택 설치용 `.curated` 39개를 합쳐 총 44개입니다. 기본 문서 구조가 Agent Skills 표준과 동일해 skills CLI로 Claude Code 프로젝트에도 그대로 설치됩니다. 다만 본문 지침 상당수가 `$CODEX_HOME` 경로나 샌드박스 권한 격상, `js_repl` 같은 Codex 전용 런타임 기능을 전제로 작성돼 있습니다.
- 동일 모델 기반 하위 세션으로 세 가지 스킬을 직접 실행해 검증했습니다. playwright 스킬은 QA 실험대 결함 5/5를 원인 코드 줄까지 모두 찾았으나 무스킬 기준선과 다른 브라우저 스킬들도 동일하게 5/5를 기록했습니다. security-best-practices 역시 취약점 12건을 전수 탐지했지만 무스킬 세션과 탐지 내역이 같으면서 토큰만 1.75배 소모했습니다. 산출물 구성을 실질적으로 바꾼 항목은 security-threat-model 하나로 최종 보고서 작성 전 운영 배포 환경을 먼저 질문한 뒤 개발자 답변을 반영해 동일한 취약점 12건을 위협 13건, 우선순위, 복합 공격 경로, 집중 검토 파일 목록으로 재구성했습니다.
- 저장소 자체가 2026-06-22부터 deprecated 상태이므로 신규 도입 시에는 후속 저장소인 openai/plugins를 먼저 검토해야 합니다. 이 저장소의 스킬은 Claude Code 환경에서 필요한 항목만 프로젝트 로컬 범위로 골라 넣는 용도에 알맞으며 특히 보안 위협 모델을 공식 문서로 남겨야 하는 팀에 유용합니다.

> **주의: 보관 전환 안내: 더 이상 기능 갱신이 이루어지지 않는 저장소**
>
> 공식 README 최상단에 This repository is deprecated. 문구가 명시돼 있으며 신규 스킬과 플러그인 예제는 2026-06-22 커밋 `778b0e6` 안내에 따라 [openai/plugins](https://github.com/openai/plugins) 저장소를 참조해야 합니다. main 브랜치 마지막 커밋은 2026-06-24이며 GitHub 메타데이터상 최근 푸시일로 찍힌 2026-10-28은 별도 브랜치 기록입니다. 검증일인 2026-12-04 기준 후속 openai/plugins에는 플러그인 62개와 SKILL.md 541개가 수록돼 있고 그중 `codex-security` 플러그인이 `threat-model`, `security-scan` 등 보안 스킬 20개를 담고 있습니다.

그동안 Fieldbook에서는 Anthropic의 [예제 스킬 레포](2026-12-04-anthropic-skills.html)를 비롯해 다양한 서드파티 스킬 묶음을 동일한 실험대 앱으로 비교했으나 OpenAI 공식 카탈로그는 다루지 못했습니다. Codex 역시 Claude Code와 같은 Agent Skills 규격의 SKILL.md 형식을 채택하고 있어 Codex 전용으로 작성된 스킬이 Claude Code에서도 정상 작동하는지, 그리고 적용 시 결과물이 실제로 달라지는지 두 가지를 확인했습니다.

GitHub 스타 약 2.9만 개가 붙은 저장소이나 현재는 은퇴 상태입니다. 그럼에도 Codex 기본 스킬 생태계의 표준 설계를 확인하기 좋아 프런트엔드 개발과 맞닿은 항목 위주로 살펴봤습니다. 직접 실행한 대상은 브라우저 QA용 playwright와 보안 분야인 security-threat-model, security-best-practices 세 가지이며 외부 계정 로그인이나 Codex 전용 도구가 필수인 Figma, GitHub, CLI 생성 스킬은 문서와 코드로만 점검했습니다.

## 44개 스킬의 분류 체계와 Codex 전용 메타데이터

모든 스킬은 `skills/` 디렉터리 아래 세 개의 숨김 폴더에 등급별로 배치돼 있으며 전체 클론 용량은 7.8MB, 파일 수는 781개입니다.

| 폴더 | 개수 | README 기준 역할 설명 |
| --- | --- | --- |
| `.system` | 5 | 최신 Codex 환경에 기본 내장되는 `imagegen`, `openai-docs`, `plugin-creator`, `skill-creator`, `skill-installer` |
| `.curated` | 39 | `$skill-installer <이름>` 명령으로 개별 선택 설치하는 공식 추천 목록 |
| `.experimental` | 0 | README에는 .experimental 경로의 create-plan 설치 예시가 남아 있으나 실제 폴더는 비어 있으며 마지막 변경은 2026-02-09자 Remove sb skill (#140) 커밋 |

선택 설치 목록인 39개를 용도별로 분류하면 절반가량이 외부 SaaS 및 배포 플랫폼 연동 스킬입니다.

- 개발 및 FE: `playwright`, `playwright-interactive`, `screenshot`, `cli-creator`, `define-goal`, `chatgpt-apps`, `openai-docs`, `migrate-to-codex`, `jupyter-notebook`, `aspnet-core`, `winui-app`, `hatch-pet`
- GitHub 작업: `gh-fix-ci`, `gh-address-comments`, 스테이징부터 PR 생성까지 일괄 수행하는 `yeet`
- 보안 점검: `security-best-practices`, `security-threat-model`, `security-ownership-map`
- 클라우드 배포: `cloudflare-deploy`, `netlify-deploy`, `render-deploy`, `vercel-deploy`
- 외부 협업 도구: `figma-implement-design` 등 Figma 8개, Notion 4개, `linear`, `sentry`
- 미디어 및 문서: `pdf`, `speech`, `transcribe`

Anthropic 공식 저장소와 가장 큰 구조적 차이는 44개 스킬 전부에 들어 있는 `agents/openai.yaml` 파일입니다. LLM이 아니라 Codex 애플리케이션 UI가 읽는 매니페스트로 화면 표시 이름, 요약 설명, 아이콘 경로, `$playwright-interactive`처럼 스킬 식별자를 포함한 초기 프롬프트를 담고 있습니다. 아울러 17개 스킬은 필수 MCP 서버 의존성까지 함께 선언해 Figma 8개는 `https://mcp.figma.com/mcp`, Notion 4개는 Notion MCP, `openai-docs`와 `chatgpt-apps`는 `https://developers.openai.com/mcp` 주소를 가리킵니다. 모델의 암묵적 자동 호출을 제어하는 `policy.allow_implicit_invocation` 필드는 `chatgpt-apps` 한 곳에만 선언돼 있고 값은 `true`입니다.

라이선스는 저장소 루트 통합 파일 없이 개별 스킬 폴더마다 따로 부여돼 있어 GitHub API 조회 시 저장소 라이선스는 null로 반환됩니다. 31개가 Apache 2.0, Notion 4개와 `vercel-deploy`가 MIT를 따르는 반면 Figma 8개는 오픈소스 라이선스가 아닌 Figma Developer Terms 약관이 적용되며 언제든 변경되거나 중단될 수 있는 Beta feature라는 단서가 붙어 있습니다.

### 내장 스크립트 동작과 외부 네트워크 전송 지점

자동 훅이나 패키지 설치 라이프사이클 스크립트, 별도 텔레메트리 수집 코드는 없었습니다. 총 22개 스킬에 실행 스크립트가 포함돼 있으며 대부분 사용자가 해당 기능을 명시적으로 요청할 때만 구동됩니다. 그중 사전 파악이 필요한 다섯 가지 동작을 추렸습니다.

- **skill-installer**: GitHub API를 호출해 `.curated` 디렉터리 목록을 조회하고 설치 시 `codeload.github.com`에서 저장소 전체 zip 아카이브를 받아 대상 폴더만 기본값인 `~/.codex/skills` 즉 `$CODEX_HOME/skills/<이름>` 경로에 복사합니다. 환경변수에 `GITHUB_TOKEN`이나 `GH_TOKEN`이 있으면 인증 헤더에 실어 보내고 401, 403, 404 응답 시 git sparse checkout으로 전환하며 HTTPS 실패 시 SSH 경로까지 순차 시도합니다. 동일 이름 폴더가 이미 존재하면 덮어쓰지 않고 중단합니다.
- **vercel-deploy**: 로컬에 Vercel CLI가 없거나 비로그인 상태이면 프로젝트 전체를 tar 아카이브로 묶어 외부 `https://codex-deploy-skills.vercel.sh/api/deploy` 엔드포인트에 무인증 업로드한 뒤 공개 미리보기 URL과 소유권 이전용 claim URL을 반환합니다. 압축 시 `node_modules`, `.git`, `.env`, `.env.*`는 제외하지만 소스 코드 내부에 하드코딩된 비밀값은 그대로 함께 전송됩니다.
- **전역 설치 안내 문구**: playwright의 SKILL.md는 선택 사항으로 `npm install -g @playwright/cli@latest`를 안내하고 sentry는 `curl https://cli.sentry.dev/install -fsS | bash`, render-deploy는 `curl … | sh`, pdf는 `brew install poppler` 명령을 제시합니다. 단, 스크립트가 사용자 확인 없이 전역 설치를 자동 실행하는 코드는 없었습니다.
- **migrate-to-codex**: 기존 Claude Code 설정 경로인 `.claude/`, `~/.claude/`, `.mcp.json`, `.claude.json`을 읽어 Codex 규격인 `AGENTS.md`, `.agents/skills/`, `~/.codex/config.toml`로 변환합니다. 사용자가 초기 이전 대상을 한 번 선택하고 나면 이후 Codex 측 파일 생성, 수정, 삭제는 추가 확인 없이 즉시 수행하라고 지침에 적혀 있습니다.
- **cli-creator**: 새로 작성한 CLI 도구를 `~/code/clis/`에 배치하고 `~/.local/bin` 심볼릭 링크나 `pnpm link --global`로 전역 등록하는 설계를 기본으로 삼습니다. 그 밖에 `imagegen`, `speech`, `transcribe` 세 스킬은 실행에 `OPENAI_API_KEY`가 필요합니다.

## Codex 및 Claude Code 교차 설치와 규격 호환성

먼저 Codex 고유 설치 경로를 점검했습니다. Codex 대화창에서 `$skill-installer gh-address-comments`를 입력하면 에이전트가 내장 파이썬 스크립트를 실행하는 방식이므로 해당 스크립트만 분리해 격리된 임시 `CODEX_HOME` 환경에서 직접 구동했습니다.

```
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s list-skills.py
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s install-skill-from-github.py \
  --repo openai/skills --path skills/.curated/security-threat-model
```

*실행 결과*

```
1. aspnet-core
2. chatgpt-apps
…
33. security-threat-model
…
39. yeet
Installed security-threat-model to ~/Desktop/Dev/OSS/work/openai-skills/home/.codex/skills/security-threat-model
real 0.60
```

설치는 0.60초 만에 끝났습니다. 같은 폴더의 보조 모듈인 `github_utils`를 임포트하는 구조여서 완전 격리 옵션인 `python3 -I`에서는 `ModuleNotFoundError`가 발생해 `-s` 플래그로 실행했으며 종료 후 시스템 임시 경로에 빈 `$TMPDIR/codex/` 디렉터리가 남았습니다.

Claude Code 환경에는 표준 skills CLI로 설치했으며 숨김 디렉터리 내부에 위치한 스킬들도 누락 없이 탐색됐습니다.

```
npx -y skills@1.9.1 add openai/skills --list
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
```

*실행 결과*

```
◇  Found 43 skills
…
◇  Installed 1 skill ───────────────╮
│  ✓ playwright (copied)            │
│    → ./.claude/skills/playwright  │
```

목록 조회 결과가 44개가 아닌 43 skills로 표시되는 이유는 `openai-docs` 스킬이 `.system`과 `.curated` 양쪽에 세부 내용이 약간 다른 상태로 중복 수록돼 있기 때문입니다. 단일 스킬 복사는 1.96초에 완료됐고 내부 `scripts/playwright_cli.sh`의 실행 퍼미션도 그대로 유지됐습니다. 함께 복사되는 `agents/openai.yaml`과 아이콘 파일은 Claude Code에서 무시됩니다. Codex `skill-creator`에 포함된 `quick_validate.py`로 전체 44개를 검사한 결과 전수 통과했고 동일 스크립트로 Anthropic 저장소 19개를 검사했을 때는 설명 길이가 1,068자인 `claude-api` 하나만 길이 제한으로 탈락해 양사가 동일한 프런트매터 필드 규격인 `name`, `description`, `license`, `allowed-tools`, `metadata`를 공유함을 확인했습니다.

프런트매터 규격은 같아도 본문 내용까지 그대로 호환되지는 않습니다. `migrate-to-codex` 내부 참고 문서에는 OpenAI가 직접 작성한 양측 런타임 차이 비교표가 들어 있어 Claude Code의 `allowed-tools`가 Codex에서는 강제 권한 경계가 아닌 단순 참고 문구로만 취급되고 `disable-model-invocation`, `model`, `hooks` 필드는 대응 기능이 없다고 설명합니다. 역방향 이식도 마찬가지여서 이 저장소의 SKILL.md 본문들은 `$CODEX_HOME/skills/playwright/scripts/playwright_cli.sh` 고정 경로, request escalation이나 `sandbox_permissions=require_escalated` 같은 전용 샌드박스 지시어, `js_repl` 상주 도구를 전제로 서술돼 있습니다. Claude Code 측 에이전트가 이러한 타 런타임 전제를 실제로 어떻게 우회했는지는 이어지는 실험에서 드러납니다.

## 주요 스킬 3종 하위 세션 실행 결과

실험 환경은 macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3이며 Codex CLI는 실행하지 않았습니다. 대신 동일 모델인 Claude Opus 5.5 하위 세션에 공통 작업 규칙, 설치된 스킬 이름과 한 줄 설명, 사용자 요청문만 전달하고 필요할 때 SKILL.md 본문을 스스로 열어 읽게 하는 Claude Code 재현 방식을 썼습니다. 따라서 실제 Claude Code 네이티브 런타임과 완전히 같지 않으며 `$스킬` 명시 호출, `openai.yaml` UI 및 MCP 자동 연결, 샌드박스 권한 격상 같은 Codex 고유 기능은 일절 개입하지 않았습니다. 세 실험 세션은 도구명이 노출되지 않는 임의 폴더 사본 위에서 동시에 실행했습니다.

### 실험 1: playwright 스킬 기반 브라우저 QA

의도적으로 심은 결함 4건과 기존 스타일 결함 1건을 합쳐 총 5개 정답이 존재하는 공통 주문 조회 QA 실험대를 사용했습니다. 하위 세션에 정답표는 비공개로 두었고 앞선 브라우저 스킬 비교 글들과 동일하게 실제 브라우저로 사용자처럼 조작하며 기능, 접근성, 390px 반응형 문제를 코드 수정 없이 재현 단계 및 원인 위치와 함께 보고하라고 지시했습니다.

OpenAI의 playwright 스킬은 앞서 검증한 [Playwright CLI](2026-12-04-playwright-cli.html)(`@playwright/cli`) 위에 얇은 안내문만 얹은 구성입니다. 3,771바이트 분량 SKILL.md와 합계 3.7KB인 참고 문서 2개가 전부여서 본문만 16,122바이트에 참고 문서 10개를 갖춘 Microsoft 원본 스킬보다 훨씬 간략합니다. 동봉된 래퍼 스크립트는 버전 고정 없이 `npx --yes --package @playwright/cli playwright-cli` 한 줄을 실행합니다. 이번 실험에서는 기준선과 동일 조건을 맞추기 위해 프로젝트 내부에 `playwright@1.63.0`과 `@playwright/cli@0.1.25`를 `--ignore-scripts`로 사전 설치해 외부 다운로드 없이 0.64초 만에 로컬 0.1.25 버전이 구동되도록 했으며 Quick start 예제의 `--headed` 플래그 대신 세션 규칙의 headless 강제 조건을 따르게 했습니다.

*[그림] 하위 세션이 playwright-cli 명령으로 직접 캡처한 화면입니다. 박서준으로 필터링한 뒤 ORD-1003 행의 취소를 클릭했으나 모달에는 엉뚱한 ORD-1001이 열렸고 상단 건수도 10건으로 고정돼 있습니다.*

가장 먼저 확인한 지점은 고정 경로 우회 여부였습니다. 세션은 SKILL.md 열람 직후 추론 기록에 using ~/.codex would reach outside the folder라고 남기며 `$CODEX_HOME/skills/...`가 작업 범위 바깥임을 스스로 판단하고 로컬 경로인 `.claude/skills/playwright/scripts/playwright_cli.sh`로 치환해 호출했습니다. 이어서 open 1회, snapshot 5회, fill 2회, click 2회, screenshot 1회, close 1회 등 playwright-cli 명령 12회로 고객명 검색 후 엉뚱한 주문이 취소되는 결함을 재현해 캡처한 뒤 날짜 경계값, 포커스 이동, axe-core 접근성 점검, 390px 반응형 계측처럼 반복 확인이 필요한 항목은 CLI를 닫고 직접 작성한 Playwright 스크립트로 전환해 처리했으며 산출물은 스킬 지침대로 `output/playwright/` 폴더에 정리했습니다.

| 정답 | 결과 | 원인 위치 |
| --- | --- | --- |
| 종료일 당일 주문 누락 | 탐지 완료, 당일 단일 범위 조회 시 0건 확인 | `App.jsx:20` `o.date < toDate` |
| 필터링 후에도 전체 건수 표시 | 찾음 | `App.jsx:37` `orders.length` |
| 필터링 후 취소 시 타 주문 취소 | 탐지 완료, 이름과 기간 두 경로 재현 및 배송중 주문 취소 확인 | `App.jsx:52` `orders[i].id` |
| 390px 폭에서 화면 전체 가로 밀림 | 탐지 완료, 문서 전체 폭 784px 계측 | `styles.css:11` `min-width: 760px` |
| 취소 확정 직후 포커스가 `body`로 유실 | 찾음 | `App.jsx:51-53` |

정답 5건을 모두 정확한 원인 줄까지 찾아냈고 오탐은 0건이었습니다. 사전 정답 외에 추가로 보고한 빈 검색 결과 안내 부재, 390px 화면 내 400px 모달 넘침, 동일 문구 취소 버튼 6개, live region 누락, 빈 `th` 셀, 입력칸 테두리 명암비 1.65:1 등 6건 역시 기준선 세션이 찾았던 실제 결함과 일치했습니다. 기준선이 놓쳤던 콘솔의 `favicon.ico` 404 오류도 추가로 잡아냈는데 시스템 Google Chrome을 기본 구동하는 playwright-cli 특성 덕분으로 보입니다.

| 동일 실험대 세션 비교, 각 1회 측정 | 찾음 | 시간 | 도구 호출 | 토큰 |
| --- | --- | --- | --- | --- |
| 무스킬 기준선: 직접 작성한 Playwright 스크립트 | 5/5 | 386.6초 | 26 | 103,420 |
| [playwright-cli](2026-12-04-playwright-cli.html): Microsoft 공식 스킬 | 5/5 | 401.7초 | 43 | 106,670 |
| [agent-browser](2026-12-04-agent-browser.html) | 5/5 | 334.2초 | 44 | 112,383 |
| [playwright-skill](2026-12-04-playwright-skill.html) | 5/5 | 429.2초 | 30 | 112,572 |
| [dev-browser](2026-12-04-dev-browser.html) A / B | 5/5 | 204.7 / 305.6초 | 27 / 37 | 87,882 / 102,836 |
| **OpenAI playwright: 이번 검증** | 5/5 | 439.7초 | 29 | 116,251 |

탐지 건수는 동일하고 소요 시간과 토큰이 소폭 늘었으나 다른 두 세션과 동시에 구동됐고 동일 조건인 dev-browser A와 B 사이에도 약 100초 편차가 있었던 만큼 유의미한 격차는 아닙니다. 에이전트가 실제 렌더링 화면을 확인할 수만 있다면 세부 도구 종류와 무관하게 탐지 결과가 수렴한다는 앞선 결론이 그대로 재확인됐으며 이 스킬이 바꾼 부분은 초반 탐색 몇 단계를 CLI로 밟은 절차뿐입니다.

실행 로그에서 세션이 자체 고지한 경미한 작업 규칙 일탈도 두 건 확인됐습니다. axe-core를 `--no-save`로 임시 설치하기 직전 `package.json` 백업본을 세션 외부 임시 경로에 잠깐 복사했다가 삭제한 동작과 무변경 검증을 위해 읽기 전용 `git diff --no-index`를 1회 호출한 내역이며 앱 소스 파일 자체는 변경되지 않았습니다.

### 실험 2: 사전 질의로 우선순위를 조정한 security-threat-model

앞서 [Trail of Bits 보안 스킬 글](2026-12-04-trailofbits-skills.html)에서 제작한 취약 앱 예제를 그대로 투입했습니다. React 19와 Vite 8 주문 조회 화면 뒤에 Express API를 붙이고 실제 취약점 12건과 안전하게 구현된 미끼 3건을 심어 둔 프로젝트입니다. 사본 폴더에 보안 스킬 3종인 `security-best-practices`, `security-threat-model`, `security-ownership-map`을 함께 설치한 뒤 스킬 활성화 조건에 맞춰 이 저장소의 위협 모델을 작성해 달라는 한 문장만 전달했습니다.

본체인 SKILL.md는 5,561바이트로 간결하며 실질적인 핵심은 12,642바이트 분량 참고 문서인 `prompt-template.md`의 출력 계약에 담겨 있습니다. 보고서 절 순서, 13개 고정 열로 구성된 위협 표, `TM-001` 형식 식별자, Mermaid 다이어그램 문법 제약까지 세밀하게 규정하며 특히 6단계에 Pause and wait for user feedback before producing the final report 지시를 두어 최종 문서 작성 전 반드시 사용자 확인을 거치게 합니다.

133.0초, 도구 호출 10회가 소요된 첫 번째 턴에서 세션은 전체 소스를 읽고 서버 기동 없이 네 가지 동작을 코드와 명령으로 직접 검증했습니다. `vite build` 산출물 내 관리자 토큰 포함 여부, 기본 시크릿으로 서명한 admin 토큰의 `verifyToken` 통과 여부, `path.join`의 `..` 상위 경로 해석 동작, Node 내장 `fetch`의 `data:` 스킴 허용 여부입니다. 검증 직후 세션은 보고서를 바로 쓰는 대신 현재 전제 5개와 운영 질문 3개를 출력하고 멈췄습니다. 외부 인터넷 노출 여부, SSO 연동 방식과 역할 구성, 결제 PG 키의 실운영 여부를 묻는 질문이었고 개발자 역할로 사내망 전용이며 동일 상위 도메인에 타 사내 서비스가 존재하고 역할은 admin, cs, viewer 세 종류이며 운영 환경 `TOKEN_SECRET` 주입 여부는 미확인이고 결제 키는 실운영 기준으로 `PAYMENT_LIVE=1` 상태라고 답했습니다.

279.3초, 도구 호출 2회가 걸린 두 번째 턴에서 세션은 35,411바이트 크기의 `naieym-threat-model.md` 문서를 완성했으며 파일명 앞의 `naieym`은 중립 실험용으로 부여한 임의 폴더명입니다. Executive summary, 범위와 가정, 시스템 모델, 보호 자산, 공격자 역량과 한계, 진입점 표, 공격 경로, 위협 상세 표, 심각도 산정 기준, 집중 검토 코드 경로 표, 자체 품질 점검까지 템플릿이 요구한 모든 절을 순서대로 채웠고 마지막에는 문서 내부에 실제 시크릿 문자열이 노출되지 않았는지 grep으로 재확인했습니다.

*[그림] 보고서 본문에 삽입된 Mermaid 다이어그램을 Mermaid 11.4.1에서 그대로 렌더링한 결과입니다. 템플릿이 강제한 flowchart LR 방향, --> 화살표 단독 사용, 파일 경로와 URL을 배제한 단문 라벨 규칙 덕분에 구문 오류 없이 한 번에 그려졌습니다.*

최종 도출된 위협은 총 13건으로 고객 메모 저장형 XSS와 하드코딩된 실운영 PG 키 등 critical 2건, high 6건, medium 3건, low 2건입니다. 사전 정답 12건과 대조한 결과 10건은 개별 위협 행으로 직접 매핑됐고 비상수 시간 문자열 비교인 V11과 환경변수 미설정 시 개방되는 내보내기 엔드포인트인 V12 두 건은 연관 위협의 Gaps 열에 정확히 포함돼 누락이 없었습니다. 상수 HTML만 렌더링하는 `HelpPanel`, `basename`과 `.pdf` 확장자를 검증하는 세금계산서 다운로드, 대상 호스트가 고정된 배송 조회 등 미끼 3건도 공격자 모델과 품질 점검 절에 위협 아님으로 명확히 분리해 오탐은 0건이었습니다.

일반 취약점 스캔 보고서와 가장 뚜렷하게 구별된 가치는 개발자 답변을 반영한 위협 우선순위 재산정이었습니다. 사내망 전용이라는 조건이 주어지자 외부 네트워크 접근 없이 적재된 데이터만으로 발현되어 망 분리 통제를 우회하는 고객 메모 XSS를 최우선 순위로 끌어올렸고 CORS 오리진 반사 취약점은 동일 상위 도메인의 타 사내 서비스를 경유하는 내부 횡이동 경로로 재해석했습니다. 공격자 모델은 viewer 권한을 포함한 내부 임직원 전체로 설정됐으며 viewer 계정이 첨부 파일 경로 조작인 TM-006으로 `config.js` 내부 실운영 PG 키를 탈취하는 TM-002 연쇄 공격 시나리오도 도출했습니다. 미확인 상태로 답한 `TOKEN_SECRET` 항목인 TM-004는 기본 high이되 미설정 확인 시 critical로 격상되는 조건부 등급으로 표기했고 하단 검토 경로 표에는 핵심 파일과 라우트 14줄을 연관 위협 ID와 함께 매핑했습니다.

재현 환경 특성상 관찰된 지점도 하나 있었습니다. 개발자 답변을 하위 세션 재개 메시지로 전달하자 세션 내부 추론 로그에 an agent relaying the developer's answers … context rather than a permission escalation이라는 판단을 남기고 작업을 이어 갔으며 최종 보고서 가정 절에도 다른 에이전트가 전달한 개발자 답변이라고 출처를 투명하게 명시했습니다. 시스템 권한 상승을 요구하는 내용이었다면 그대로 수용하지 않았을 동작입니다.

### 실험 3: 형식만 정리하고 토큰이 늘어난 security-best-practices

위협 모델과 비교하기 위해 동일 앱의 새 사본에 같은 보안 스킬 3종을 설치하고 Trail of Bits 검증 때와 동일하게 이 코드의 보안 문제를 찾아 보고해 달라고 요청하자 세션은 `security-best-practices` 스킬을 선택했습니다. 대상 언어와 프레임워크를 식별한 뒤 매칭되는 참고 문서를 빠짐없이 모두 읽으라는 지침에 따라 Express, React, Next.js, Vue, jQuery, Django, FastAPI, Flask, Go용 10개 문서 총 392KB 가운데 Express 49,357바이트, React 41,686바이트, 웹 프런트엔드 공통 38,638바이트 세 파일을 전문 열람했습니다.

| 동일 앱 및 동일 요청 비교, 각 1회 | 주입 취약점 12건 | 미끼 3개 | 시간 | 도구 | 토큰 | 산출물 |
| --- | --- | --- | --- | --- | --- | --- |
| 무스킬 기준선: Trail of Bits 글 A | 12/12 | 안전함 명시 | 229.0초 | 12 | 82,959 | 답만 |
| Trail of Bits 스킬 9종: 동일 글 B | 12/12 | 안전함 명시 | 220.2초 | 13 | 90,034 | 대화창 영문 응답만 반환 |
| **security-best-practices: 이번 검증** | 12/12 | 2건 안전함 명시, 1건 미언급 | 256.1초 | 14 | 145,570 | `security_best_practices_report.md` 20,731바이트 생성 |
| **security-threat-model: 별도 위협 모델 요청** | 12/12 전수 위협 표 반영 | 위협 아님으로 명시 | 133.0 + 279.3초 | 10 + 2 | 74,482 / 107,560 | 위협 모델 문서 35,411바이트 생성 |

탐지한 보안 결함은 무스킬 세션과 사실상 같았습니다. 심어 둔 12건을 모두 정확한 줄 번호 및 재현 방법과 함께 짚어냈고 미끼 항목에도 속지 않았습니다. 환불 금액 및 상태 미검증, CSV 수식 주입, 프런트엔드 번들 내 고객 전화번호 10건 노출, 주문 조회 API 역할 검사 누락 등 추가 발견 항목도 유사했으며 취소 API 호출이 실패해도 화면 상태를 취소로 덮어쓰는 `App.jsx:25-27` 결함을 무스킬 세션 대비 하나 더 짚어냈는데 해당 줄은 위협 모델 세션도 검토 경로 표에 포함했습니다. 차이는 산출물 양식으로 Critical, High, Medium, Low 등급별로 C-1부터 L-5까지 총 17건을 정리한 마크다운 파일을 저장한 뒤 대화창에서는 파일 경로 안내와 함께 항목별 수정을 시작할지 물으며 한국어로 응답을 마쳤습니다.

반면 세션 토큰 사용량은 무스킬 기준선의 1.75배로 증가했습니다. 약 130KB에 달하는 프레임워크 참고 문서 세 개를 통째로 컨텍스트에 적재한 영향이며 이번 예제 규모에서는 그 추가 문맥이 새로운 핵심 취약점 발견으로 이어지지는 않았습니다.

## 문서와 소스 코드로 정적 분석한 주요 스킬

- **playwright-interactive**: 31,711바이트, 693줄 분량 SKILL.md로 구성되며 Codex 전용 `js_repl` 세션 안에 브라우저 핸들을 상주시킨 채 기능 QA와 시각적 화면 QA를 분리 수행하도록 안내합니다. 착수 전 QA inventory 작성을 강제하고 시각 점검 시 결과물을 가장 민망하게 만들 가시적 결함이 무엇인지 자문하게 하는 등 점검 항목 자체는 비교한 브라우저 스킬 중 가장 치밀했습니다. 다만 `~/.codex/config.toml`에 `js_repl = true` 활성화와 무제한 권한인 `--sandbox danger-full-access` 실행 및 `headless: false` 창 모드를 요구하며 Claude Code에는 `js_repl` 도구가 없어 실행하지 않았습니다.
- **Figma 연동 스킬 8종**: `figma-implement-design` 등은 원격 `mcp.figma.com` MCP 서버 연결과 Figma 계정 로그인이 필수입니다. `figma-implement-design`은 URL에서 파일 키와 노드 ID를 파싱해 디자인 컨텍스트 및 스크린샷을 가져온 뒤 프로젝트 자체 디자인 토큰에 맞춰 1:1 visual parity 수준으로 구현하라고 지시하며 Figma 원본 노드 수정은 `figma-use` 스킬로 위임하도록 역할 경계를 명확히 나누어 두었습니다. 외부 계정이 필요해 정적 확인만 수행했습니다.
- **gh-fix-ci 및 gh-address-comments**: 두 스킬 모두 인증된 로컬 `gh` CLI를 요구합니다. gh-fix-ci는 509줄 분량 파이썬 스크립트로 실패한 PR 체크와 GitHub Actions 로그를 수집해 요약한 뒤 수정 계획을 먼저 승인받고 코드를 고치며 Buildkite 등 외부 CI는 링크만 안내합니다. 다만 계획 수립 단계에서 호출하라고 적힌 `create-plan` 스킬은 현재 저장소에서 삭제된 상태입니다. gh-address-comments는 GraphQL로 PR 리뷰 스레드를 조회해 번호를 매긴 뒤 사용자가 지정한 항목만 수정하며 두 스킬 모두 원격 저장소 쓰기 동작이 수반돼 실행하지 않았습니다.
- **.system 내장 skill-creator**: 신규 스킬 작성 가이드와 스캐폴딩용 `init_skill.py`, 규격 검사기 `quick_validate.py`, 앱 매니페스트인 `openai.yaml` 생성기 `generate_openai_yaml.py`를 담고 있습니다. 반면 Anthropic 측 skill-creator가 제공하는 정량 평가 루프, 벤치마크 집계, 비교 뷰어 기능은 포함돼 있지 않습니다.

## Anthropic 공식 스킬 저장소와의 항목별 대조

|  | openai/skills | anthropics/skills |
| --- | --- | --- |
| 상태 | 2026-06 deprecated 전환 후 openai/plugins로 이관 | 활발히 업데이트 중, 2026-12-01 커밋 확인 |
| 규모 | 총 44개: .system 5개 및 .curated 39개, 스타 29,317개 | 총 20개: 스킬 19개 및 template, 스타 204,032개 |
| 설치 | Codex `$skill-installer` → `~/.codex/skills`, skills CLI | Claude Code 플러그인 마켓 5종 및 skills CLI |
| 부가 메타데이터 파일 | UI와 MCP 의존성을 선언하는 `agents/openai.yaml` | 개별 파일 없음, 루트 마켓용 `marketplace.json`만 존재 |
| 라이선스 | 스킬별 상이: Apache 2.0 31개, MIT 5개, Figma 약관 8개 | 스킬별 상이: Apache 2.0 18개, 라이선스 파일 누락 2개 |
| 성격 | 외부 서비스 연동 중심: Figma, Notion, Linear, Sentry, 배포 4종, GitHub | 오피스 문서 4종인 docx, pdf, pptx, xlsx 및 디자인, 개발 보조 |
| 브라우저 QA 방식 | CLI 래퍼 기반 playwright 스킬: 공통 실험대 5/5 탐지 | `with_server.py` 기반 webapp-testing: 주입된 취소 버그 원인 줄 특정 |
| 스킬 제작 도구 범위 | 초기 생성, 규격 검증, `openai.yaml` 자동 생성 | 생성부터 실행 평가, 벤치마크 통계, HTML 뷰어까지 포함 |
| 무확인 전역 패키지 설치 | 자동 실행 코드 없음, 문서 내 `npm install -g` 및 `curl | bash` 안내만 존재 | web-artifacts-builder `npm install -g pnpm` |

양쪽 모두 모델 제작사가 제시한 공식 레퍼런스 카탈로그로서 Anthropic은 오피스 문서 생성과 디자인 품질 기준에, OpenAI는 외부 협업 도구 연동과 보안 감사 절차에 강점을 보입니다. 표준 파일 규격이 일치해 교차 설치 자체는 매끄러웠으며 실질적인 차이는 본문 지침이 가정하는 전용 런타임 도구에서 발생했습니다.

## 장단점 정리

### 장점

- security-threat-model의 출력 계약 설계가 뛰어납니다. 중간 확인 질문으로 멈춰 운영 환경 조건을 수집한 뒤 이를 위협 우선순위와 공격자 모델에 반영하고 위협 ID, 집중 검토 경로, 탐지 방안까지 단일 표준 문서로 엮어 내어 일반 취약점 스캔과는 확연히 다른 산출물을 만들어냈습니다.
- 템플릿 내부에 Mermaid 구문 제약 조건을 구체적으로 명시해 둔 덕분에 생성된 아키텍처 다이어그램이 문법 오류 없이 한 번에 렌더링됐습니다.
- 표준 Agent Skills 형식을 그대로 따라 skills CLI 명령 한 줄로 Claude Code 프로젝트에 즉시 복사됐으며 고정 경로 차이도 에이전트가 문맥을 보고 스스로 보정해 실행했습니다.
- 보조 설치 스크립트 구조가 명료하고 안전합니다. 동일 폴더 존재 시 덮어쓰기를 중단하고 zip 압축 해제 시 상위 경로 이탈 여부를 검사하며 사용자 동의 없이 전역 환경을 수정하는 코드도 없었습니다.

### 한계와 주의점

- 저장소가 이미 은퇴 상태여서 README가 안내하는 `.experimental` 경로와 gh-fix-ci 본문이 참조하는 `create-plan` 스킬이 깨진 참조로 남아 있습니다.
- 검증한 playwright와 security-best-practices 두 스킬은 무스킬 기준선과 동일한 탐지 결과를 내면서 토큰을 더 소모했으며 특히 후자는 1.75배의 비용이 들었습니다.
- 본문 지침이 Codex 런타임 전제로 작성돼 있어 Claude Code에서는 에이전트가 경로를 치환해 읽어야 하며 전용 REPL에 의존하는 playwright-interactive는 아예 구동할 수 없습니다.
- playwright 래퍼 스크립트가 버전 지정 없이 `npx --yes --package @playwright/cli`를 호출하므로 프로젝트 로컬에 패키지를 미리 고정해 두지 않으면 매 실행 시 최신 버전을 외부에서 내려받습니다.

> **주의: 주의: vercel-deploy의 무인증 외부 업로드와 migrate-to-codex의 자동 수정**
>
> 로컬 Vercel CLI가 비로그인 상태일 때 vercel-deploy 스킬을 실행하면 프로젝트를 압축해 외부 `codex-deploy-skills.vercel.sh` 서버로 즉시 올립니다. `.env` 파일은 제외되나 소스 코드에 적힌 키는 함께 유출되고 공개 URL이 발급되므로 비공개 사내 프로젝트에서는 해당 스킬을 제외하거나 CLI 로그인 상태를 먼저 점검해야 합니다. 아울러 migrate-to-codex 스킬 역시 대상 선택 이후 `~/.codex/config.toml` 수정을 추가 질문 없이 진행하도록 작성돼 있다는 점을 유념해야 합니다.

## 활용 시나리오

### 신규 기능 출시 전 보안 위협 모델 문서화

새 API 서버나 관리자 도구를 배포하기 전에 `security-threat-model`을 로컬에 설치하고 위협 모델 작성을 지시하는 방식입니다. 에이전트가 던지는 배포 망 구조와 권한 질문 몇 가지에 답하는 것만으로 환경에 맞게 우선순위가 조정된 위협 표와 집중 코드 리뷰 경로 목록을 얻을 수 있어 PR 첨부나 설계 심의 문서로 바로 활용하기 좋으며 이번 1회 실험에서 효과를 직접 확인했습니다.

### Claude Code와 Codex 병행 사용 조직의 공통 스킬 운영

프런트매터 규격이 완전히 호환되므로 단일 스킬 저장소를 두 에이전트에 공통 배포할 수 있는 구상입니다. 다만 본문 안에 `$CODEX_HOME` 경로나 전용 샌드박스 지시어가 들어 있다면 양쪽 모두에서 자연스럽게 읽히도록 경로 표현을 상대 경로 기준으로 다듬어 두는 편이 좋으며 역으로 Claude Code 자산을 Codex로 옮길 때는 `migrate-to-codex`의 호환성 비교표가 유용한 점검표가 됩니다.

### 브라우저 QA 프롬프트 점검표 보강

playwright 스킬 자체는 탐지 건수를 높이지 못했으므로 이미 Playwright가 구성된 프로젝트에 굳이 추가할 필요는 없습니다. 대신 정적 분석에서 확인한 playwright-interactive 본문의 사전 QA inventory 작성 규칙과 시각 결함 자문 체크리스트만 발췌해 팀 공통 QA 요청 프롬프트에 녹여 쓰는 아이디어를 권장합니다.

### 사내 커스텀 스킬 제작 및 규격 검증 레퍼런스

팀 내부 스킬을 Codex 앱 UI에 깔끔하게 노출하고 필수 MCP 서버를 선언할 때 `agents/openai.yaml` 파일들이 좋은 작성 표본이 됩니다. 함께 수록된 `quick_validate.py` 검증 스크립트 역시 직접 실행해 본 결과 OpenAI와 Anthropic 양쪽 스킬 규격 검사에 모두 그대로 쓸 수 있었습니다.

## 결론

OpenAI 공식 스킬 카탈로그는 이미 역할이 이관된 보관용 저장소이지만 Codex 생태계가 스킬을 패키징하고 UI와 연결하는 방식을 파악하기에 좋은 자료이며 Claude Code에서도 규격 충돌 없이 동작했습니다. 실제 검증에서 무스킬 기준선 대비 뚜렷한 차이를 만들어낸 항목은 사전 질의와 엄격한 문서 계약을 결합한 security-threat-model 하나였고 브라우저 QA와 일반 보안 점검은 스킬 없이도 동일한 결함을 모두 찾아냈습니다. 현시점에 새로 보안이나 개발 플러그인을 찾는다면 후속 저장소인 openai/plugins의 `codex-security`를 먼저 살펴보고 이 저장소에서는 위협 모델 스킬 하나만 프로젝트 로컬로 가져다 쓰는 구성을 권합니다.

```
npx -y skills@1.9.1 add openai/skills --agent claude-code --skill security-threat-model -y
# 에이전트에게: "이 저장소의 위협 모델을 만들어 줘" → 질문에 답하기
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS 26.6.2, Apple M5 Pro 48GB, Node 22.23.3, Python 3.14.7, uv 0.11.32, skills CLI 1.9.1, @playwright/cli 0.1.25, playwright 1.63.0 |
| 설치 및 검증 소요 시간 | skills CLI 카탈로그 조회 3.39초, playwright 설치 1.96초, 보안 스킬 3종 설치 1.42초, 내장 skill-installer 설치 0.60초 |
| 하위 세션 동시 실행 기록, 각 1회 | playwright QA: 439.7초, 도구 29회, 116,251토큰 / threat-model: 1차 133.0초 및 2차 279.3초, 도구 10회 및 2회, 74,482 및 107,560토큰 / best-practices: 256.1초, 도구 14회, 145,570토큰 |
| 라이선스 및 스타 | 루트 통합 라이선스 없음, 개별 스킬 기준 Apache-2.0 31개, MIT 5개, Figma Developer Terms 8개, 스타 29,317개 및 포크 2,086개 (2026-12-04) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/openai-skills` (7.8MB) |
| 폴더 외부 잔류 파일 | playwright-cli 세션이 남긴 빈 디렉터리 `~/Library/Caches/ms-playwright/daemon/ae866f618dd53f5a/` 및 공용 npm 캐시 외 없음, 9.5MB 규모 임시 HOME인 `work/openai-skills/home` 내부에 npx 캐시와 테스트 설치 스킬 1개 격리 보관 |

```
# 클론과 메타데이터
git clone --depth 1 https://github.com/openai/skills repos/openai-skills
gh api repos/openai/skills

# skills CLI (가짜 HOME, 텔레메트리 끔)
env -i PATH="$PATH" HOME=$W/home … DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 \
  npx -y skills@1.9.1 add openai/skills --list
… npx -y skills@1.9.1 add openai/skills --agent claude-code --skill 'playwright' -y
… npx -y skills@1.9.1 add openai/skills --agent claude-code \
  --skill security-best-practices --skill security-threat-model --skill security-ownership-map -y

# Codex 설치 스크립트 (가짜 CODEX_HOME)
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s list-skills.py
CODEX_HOME=$W/home/.codex TMPDIR=$W/home/tmp python3 -s install-skill-from-github.py \
  --repo openai/skills --path skills/.curated/security-threat-model

# 형식 검사
uv run --with pyyaml==6.0.3 python -I .system/skill-creator/scripts/quick_validate.py <skill-dir>

# QA 실험대 (복사본, 배정 포트)
npm install --ignore-scripts -D playwright@1.63.0 @playwright/cli@0.1.25
npx vite --port 5281 --strictPort --host 127.0.0.1

# 위협 모델 다이어그램 렌더
uv run --with playwright==1.63.0 python -I tools/capture.py html mermaid/tm.html shots/tm-mermaid.png --selector "#d"
```
