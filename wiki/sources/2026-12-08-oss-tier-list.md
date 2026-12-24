---
name: 2026-12-08-oss-tier-list
description: "원문 글: Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리. Fieldbook에 소개된 오픈소스를 용도별 카테고리로 나눠 S, A, B, C 티어로 정리하고 함께 비교해야 할 미소개 주요 대안까지 한눈에 묶은 종합 가이드입니다."
metadata:
  type: "article"
  title: "Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리"
  date: "2026-12-08"
  repo: "East-KR/fieldbook"
  tags: ["AI×FE", "에이전트", "에이전트 스킬", "에이전트 메모리", "디자인 시스템", "코드 리뷰", "에이전트 보안"]
  reading_minutes: 28
  byline: "github.com/East-KR/fieldbook 읽는 데 28분 2026-12-08 기준, 전수 116편, 11대 카테고리 101종, 미소개 대안 42종"
  human_page: "../../site/2026-12-08-oss-tier-list.html"
---

# Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리

Fieldbook에 소개된 오픈소스를 용도별 카테고리로 나눠 S, A, B, C 티어로 정리하고 함께 비교해야 할 미소개 주요 대안까지 한눈에 묶은 종합 가이드입니다.

## 요약

Fieldbook에 소개된 오픈소스를 용도별 카테고리로 분류해 실측 근거로 S, A, B, C 티어를 매기고 아직 다루지 않은 주요 오픈소스 대안까지 함께 비교합니다.

**판정: 도구 도입 전 1차 비교 지도로 참고할 만합니다** Fieldbook 전체 116편에서 분리한 개별 오픈소스 112종을 중복 없이 분류해 4종 이상 모인 11개 카테고리 101종의 실측 기반 티어와 2026년 12월 기준 미소개 강자 42종을 한곳에 묶었습니다. 스타 수가 아니라 직접 실행 결과, 보안 기본값, 한국어 완성도, 토큰 효율로 순위를 가렸습니다.

### 전수 조사부터 티어 및 미소개 대안 확정까지 4단계

1. **1. Fieldbook 116편 전수 목록화 및 1대1 분류**: 다중 비교 글인 PDF 파서 3종은 분리하고 중복 등장한 Orca와 Herdr는 통합해 개별 오픈소스 112종, 상용 2종, 개념 및 논문 5편으로 정리했습니다.
2. **2. 4종 이상 핵심 카테고리 11개 선정(101종)**: 에이전트 메모리 12종, 검색/RAG 11종, 브라우저/E2E 10종, UI/모션 9종, 디자인QA 9종, 프레임워크 스킬 9종, 워크플로 스킬 14종, 코드이해 9종, 오케스트레이션 9종, 보안/평가 4종, 비용/게이트웨이 5종으로 묶고 4종 미만 4개 군 11종은 별도로 공개했습니다.
3. **3. 5축 실측 기준표로 S, A, B, C 판정**: 실측 검증 30%, 실무성 25%, 보안 기본값 20%, 차별성 15%, 생태계 10% 비중으로 S 14종, A 41종, B 32종, C 14종을 구분했습니다.
4. **4. 미소개 강자 및 대안 42종 GitHub 교차 검증**: 2026년 12월 GitHub API로 스타, 라이선스, 최근 푸시일을 직접 확인해 각 카테고리 티어 보드에 미소개 강자 29종과 대안 13종을 나란히 배치했습니다.

### 116편을 11개 핵심 카테고리와 4개 소수 군으로 중복 없이 분류

Fieldbook 전체 116편을 주 용도 기준으로 1대1 배정하면 4종 이상 모이는 11개 카테고리에 오픈소스 101종이 들어갑니다. 스킬 배포 인프라 3종, 게임 및 3D 3종, 원격 및 커널 인프라 3종, 언어 및 자동최적화 2종 등 4종 미만 11종과 비공개 상용(`pen.dev`, `Rex`), 개념 및 논문 5편은 억지로 줄 세우지 않고 전체 분류 맵에 별도로 정리했습니다.

판정 결과 가장 뚜렷한 특징은 스타 수와 실측 티어의 괴리였습니다. 스타 12만에서 31만 개 규모 도구도 실행 시간이 10~23배 늘거나 평문 비밀값 저장과 무인증 포트 노출이 확인되면 B나 C티어로 내려갔고, 스타 1,735개인 Go 단일 바이너리 `deja-vu`는 한국어 16/16 검색과 비밀값 9/10 마스킹 실증으로 S티어에 올랐습니다.

*[그림] Fieldbook 116편 전수 분류 맵과 4종 이상 11대 티어 카테고리 선정 현황입니다.*

*[그림] 5축 티어 산정 기준표와 Fieldbook 101종 전체의 S 14종, A 41종, B 32종, C 14종 분포입니다.*

### 에이전트 메모리와 검색 및 파싱, 가벼운 로컬 도구가 우위

에이전트 메모리 12종 가운데 유일한 S티어는 외부 모델이나 상주 서버 없이 설치 당일 한국어 16/16을 찾아낸 `deja-vu`였습니다. 반면 LLM 및 그래프 기반 메모리 다수는 8B 모델의 한국어-영어 강제 변환, `0.0.0.0` 무인증 바인딩, 비밀값 평문 저장으로 감점됐으며 미소개 강자로는 고속 TypeScript 메모리 엔진인 `Supermemory`(스타 3.2만, MIT)가 꼽힙니다.

검색, RAG, 문서 파싱 11종에서는 로컬 마크다운 하이브리드 검색기 `qmd`와 복잡한 표 및 다단 복원력이 뛰어난 `Docling`이 S티어를 받았습니다. 미소개 강자로는 시각적 청킹과 인용 하이라이트를 갖춘 스타 9.5만 `RAGFlow`, 한국어와 오타 허용 검색에 강한 스타 6만 `Meilisearch`, CJK와 수식 파싱에 강한 스타 8.4만 `MinerU`가 공백을 메웁니다.

*[그림] 카테고리 1 에이전트 메모리 12종 및 미소개 3종 통합 티어 보드입니다.*

*[그림] 카테고리 2 검색, RAG, 문서 파싱 11종 및 미소개 4종 통합 티어 보드입니다.*

### 브라우저 및 FE 테스트와 UI 시스템, S티어 밀도가 가장 높은 영역

브라우저 자동화와 FE 테스트는 `Playwright Test`, `Vitest`, `axe-core`, `chrome-devtools-mcp` 4종이 모두 S티어에 올라 전 영역 중 완성도가 가장 높습니다. AI 탐색형 QA에서는 A티어인 `agent-browser`가 앞섰고 미소개 강자인 스타 2.6만 `Stagehand`와 스타 12.2만 `Browser Use`가 자연어 자율 조작을 보완합니다.

UI 시스템, Generative UI, 웹 모션에서는 `Storybook`, `Vercel UI SDK`, `json-render` 3종이 S티어입니다. `Transitions.dev`는 무의존 CSS 모션 토큰과 정적 스캐너 완성도가 높았으나 Refine 서버의 `0.0.0.0` 노출과 전권 프로세스 스폰, 홈 설정 수정, 비경쟁 라이선스 제약으로 A티어에 머물렀으며 물리 스프링은 스타 3.6만 `Motion`, 양방향 에이전트 UI는 스타 3.9만 `CopilotKit`이 미소개 S급 대안입니다.

*[그림] 카테고리 3 브라우저 자동화, E2E, FE 테스트 10종 및 미소개 3종 티어 보드입니다.*

*[그림] 카테고리 4 UI 시스템, Generative UI, 웹 모션 9종 및 미소개 4종 티어 보드입니다.*

### 스킬 생태계 32종 실측, 무분별한 일괄 설치보다 소수 선별이 유리

디자인 QA 및 다이어그램 9종, 프레임워크 스킬 9종, 개발 워크플로 및 규율 스킬 14종 등 총 32종을 통틀어 Fieldbook S티어는 실행 코드와 훅이 전혀 없는 358단어 분량의 `Karpathy Skills` 단 1종뿐이었습니다. `Superpowers`, `Addy Osmani`, `Matt Pocock`, `Impeccable`, `Vercel Agent Skills`는 필요한 하위 스킬 1~2개만 선별 호출할 때 A티어 값을 했습니다.

반면 페르소나 283개를 담았으나 품질 변화 없이 코드 길이 45%와 시간 49%만 늘린 `agency-agents`, 시간 10.7배와 토큰 6.0배를 쓴 `taste-skill`, 타인 대화 수집 위험이 큰 `Distilly`, 공식 지원 종료된 `openai/skills`는 C티어로 분류했습니다. 미소개 강자인 스타 15.4만 `GitHub Spec Kit`, 스타 7.6만 `OpenSpec`, 스타 13.7만 `Excalidraw`, `OpenAI Plugins`가 더 체계적인 대안입니다.

*[그림] 카테고리 5 디자인 QA 및 다이어그램 9종과 미소개 4종 티어 보드입니다.*

*[그림] 카테고리 7 개발 워크플로 및 페르소나 스킬 14종과 미소개 3종 티어 보드 및 오버헤드 비교입니다.*

### 코드 이해, 오케스트레이션, 보안, 비용 영역의 선두권과 미소개 표준

코드 이해 및 리뷰는 `Plannotator`, `Open Code Review`, `Floorplan`, `Understand-Anything`, `Elephant-Goldfish` 5종이 A티어를 형성했고 LSP 심볼 탐색기인 스타 3.2만 `Serena`와 Rust AST 치환기인 스타 1.7만 `ast-grep`이 미소개 S급 핵심 도구입니다. 오케스트레이션은 전권 플래그 해제를 전제로 한 S티어 `Orca`와 A티어 `Herdr`, `Mastra` 옆에 스타 23.1만 `OpenCode`와 스타 4.5만 `LangGraph`가 자리합니다.

보안과 평가는 S티어 `Promptfoo` 및 A티어 `Pipelock`에 `Semgrep`, `DeepEval`, `NVIDIA Garak`을 더하는 다층 구성이 적합하며 비용 및 게이트웨이는 S티어 `agentsview`와 A티어 `Bifrost` 옆에 CLI 출력을 60~90% 줄이는 스타 8.9만 `RTK`, 스타 6.4만 `LiteLLM`, 스타 3.8만 `Langfuse`가 미소개 S급 후보입니다.

*[그림] 카테고리 9 에이전트 오케스트레이션 및 터미널 워크스페이스 9종과 미소개 5종 티어 보드입니다.*

*[그림] 카테고리 10 보안 및 평가 8종과 카테고리 11 비용 및 게이트웨이 9종 통합 티어 보드입니다.*

### 116편 공통 6대 보안 및 한국어 함정과 차기 분석 우선순위 TOP 12

상위 티어 진입을 가로막은 최대 감점 요인은 기능 부족이 아니라 위험한 기본 설정이었습니다. `0.0.0.0` 무인증 서버 노출 8종 이상, 전권 우회 플래그 자동 부착 6종 이상, 홈 디렉터리 설정 무단 수정 14종 이상, 기본 활성 텔레메트리 16종 이상, 비밀값 평문 저장 10종 이상, 한국어 토크나이저 및 줄바꿈 결함 15종 이상이 반복 확인됐습니다.

끝으로 목적별 즉시 투입 스택 6종과 함께 2026년 12월 활성 커밋까지 확인한 차기 심층 분석 후보 TOP 12(`OpenCode`, `GitHub Spec Kit`, `Excalidraw`, `Browser Use`, `RAGFlow`, `RTK`, `MinerU`, `OpenSpec`, `LiteLLM`, `CopilotKit`, `Langfuse`, `Serena`)를 정리했습니다.

*[그림] Fieldbook 116편 실측에서 반복 확인된 6대 보안, 기본값, 한국어 함정과 사전 방어 점검표입니다.*

*[그림] 목적별 추천 스택 6종과 차기 심층 분석 1순위 미소개 오픈소스 TOP 12 목록입니다.*

### 전수 조사 핵심 수치

- 116 → 112 편 / 종: Fieldbook 전체 글 116편에서 분리 및 통합한 개별 오픈소스 수
- 11 / 101 개 / 종: 4종 이상 모여 티어를 산정한 카테고리와 오픈소스 수
- 14 / 41 / 32 / 14 S / A / B / C: Fieldbook 101종 실측 기반 최종 등급 분포
- 42 종: 2026-12 GitHub API로 교차 확인한 미소개 강자 29종 및 대안 13종

### 전수 분류와 티어 산정에서 확인한 패턴

**실측으로 검증된 상위권 조건**

- Playwright, Vitest, axe-core, sqlglot, 정적 린터 같은 결정적 검증 도구와 deja-vu, agentsview, qmd 같은 경량 단일 바이너리가 가장 높은 투자 대비 효율을 보였습니다.
- 에이전트 스킬은 358단어 단일 문서인 Karpathy Skills나 Vercel 성능, Next dev-loop, Superpowers 디버깅 등 필요한 1~2개 선별 호출일 때만 비용 증가 없이 품질을 높였습니다.
- UI 시스템과 Generative UI는 Storybook 11, Vercel UI SDK, json-render 3종이 테스트 통과율과 통합 완성도에서 앞섰습니다.

**반복 확인된 감점 요인**

- 스타 10만에서 30만 개 규모의 대형 스킬 및 메모리 묶음도 통째 설치하면 실행 시간이 10~23배, 토큰이 2~6배 늘거나 기준선과 품질 차이가 없었습니다.
- 0.0.0.0 무인증 서버, 전권 실행 기본값, 홈 설정 무단 덮어쓰기, 평문 비밀값 저장, 기본 활성 텔레메트리가 수십 종에서 반복 확인됐습니다.
- 한국어 토크나이저 부재(Orama 0/16), 영어 강제 번역 저장(Mem0, Hindsight), keep-all 누락, 스캔 PDF OCR 실패가 영어권 도구의 공통 약점이었습니다.

### 종합 가이드 활용 기준

**적합한 경우**

- 신규 프로젝트나 팀 워크플로에 도입할 AI 및 FE 오픈소스 기본 조합을 빠르게 추리려는 개발자와 테크리드
- Fieldbook에서 실측한 100여 종과 아직 다루지 않은 주요 대안을 한 화면에서 교차 비교하려는 독자

**맞지 않는 경우**

- 개별 도구의 상세 실행 명령, 원본 로그, 코드 줄 단위 분석이 필요한 경우(본문 표의 각 Fieldbook 글 링크에서 확인 가능)

### 활용 시나리오

- **11대 카테고리별 즉시 도입할 기본 도구를 고를 때** [직접 확인]: 실측 검증 90종과 문서 및 코드 분석 11종의 장단점과 보안 제약을 대조해 S티어 14종을 추렸습니다.
- **도입 전 보안과 한국어 지원 6대 함정을 점검할 때** [직접 확인]: 116편에서 반복 발견된 무인증 포트, 전권 플래그, 홈 설정 변조, 텔레메트리, 한국어 결함을 사전 점검표로 묶었습니다.
- **미소개 주요 대안과 기존 분석 도구를 비교할 때** [직접 확인]: 미소개 오픈소스 42종의 2026년 12월 GitHub 지표와 차별점을 확인해 차기 분석 우선순위 12종을 선정했습니다.

### 설치 전 확인 사항

- [높음] S티어 도구라도 `Orca`의 전권 우회 기본값, `Promptfoo` 뷰어의 `0.0.0.0` 바인딩, `chrome-devtools-mcp`의 통계 전송, `Storybook`의 텔레메트리처럼 초기 설정을 잠그고 써야 하는 항목이 있으니 본문 경고 배지를 먼저 확인해야 합니다.
- [중간] 평가 대상 101종 중 문서 및 코드 정리로 표시된 11종은 직접 실행 없이 보수적으로 판정했으며, 미소개 대안 42종은 GitHub 지표와 공식 문서 기준이라 추후 직접 실행 시 등급이 조정될 수 있습니다.

### 신규 오픈소스 도입 전 5분 안전 점검

호스트 전역 설정 오염과 외부 전송, 한국어 결함을 사전에 걸러내는 기본 절차입니다.

```
# 1. 임시 HOME에서 먼저 띄워 홈 설정(.claude/.codex) 변조 여부 확인
HOME="$(mktemp -d)" npx <tool> --help

# 2. 텔레메트리 OFF + 로컬 바인딩(127.0.0.1) 고정
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 HOST=127.0.0.1 <tool-command>

# 3. 한국어 3문장(조사·유의어·390px 줄바꿈) + 비밀값 마스킹 확인
```

## 세 줄 요약

- **전수 116편 분류와 11대 티어 카테고리:** Fieldbook 글 116편(개별 오픈소스 112종, 비공개 상용 2종 및 개념/논문 5편 제외)을 용도별로 1대1 분류해 **4종 이상 모인 11개 핵심 카테고리 101종**에 S 14종, A 41종, B 32종, C 14종 티어를 매겼습니다.
- **스타 수가 아니라 실측과 보안 기본값이 가른 순위:** 브라우저와 E2E 테스트(Playwright Test, Vitest, axe-core, chrome-devtools-mcp) 및 UI 시스템(Storybook, Vercel UI SDK, json-render)의 S티어 밀도가 가장 높았고, 스타 10만에서 30만 개 규모 도구라도 `0.0.0.0` 무인증, 전권 자동 스폰, 토큰 6~23배 증가, 한국어 결함이 확인되면 B나 C티어로 내렸습니다.
- **미소개 강자 42종 교차 검증:** 2026년 12월 GitHub 최신 지표를 직접 조회해 OpenCode 231k, GitHub Spec Kit 154k, Excalidraw 137k, Browser Use 122k, RAGFlow 95k, RTK 89k, MinerU 84k, OpenSpec 76k, LiteLLM 64k, CopilotKit 39k, Langfuse 38k, Serena 32k 등 분야별 미소개 강자를 티어 보드에 함께 배치했습니다.

Fieldbook에 축적된 분석 글이 **116편**을 넘었습니다. 에이전트 메모리 12편, 코딩 워크플로 스킬 14편, 브라우저 QA와 E2E 도구 10편씩 쌓이면서 개별 글에서는 선명하던 장단점을 실제 도입 단계에서 한눈에 대조하기 어려워졌습니다. 메모리 도구 12종 중 즉시 설치할 기본값은 무엇인지, 인기 스킬 묶음이 기준선 대비 실질 품질을 높였는지, 아직 다루지 못한 주요 오픈소스 대안은 무엇인지 수치와 근거로 답하는 종합 지도가 필요합니다.

본문은 2026년 12월 1일부터 12월 7일까지 발행된 Fieldbook의 **전체 글 116편**을 전수 조사해 주 용도별로 1대1 분류한 뒤 **4종 이상 모인 11개 카테고리 총 101종 오픈소스**에 S, A, B, C 티어를 부여합니다. 등급 산정은 GitHub 스타 수가 아니라 직접 설치하고 실행해 확인한 실측 결과, 한국어 및 CJK 완성도, 보안과 기본값 위생, 토큰 효율을 기준으로 삼았습니다. 여기에 2026년 12월 8일 기준 GitHub API로 확인한 **미소개 강자 및 대안 42종**을 같은 보드에 배치해 차기 분석 우선순위까지 함께 정리했습니다.

11대 티어 카테고리 바로가기 (Fieldbook 소개 종수 + 미소개 대안 수)

[01. 에이전트 메모리*12+3*](#cat-memory)[02. 검색, RAG, 파싱*11+4*](#cat-rag)[03. 브라우저, E2E, 테스트*10+3*](#cat-browser)[04. UI, GenUI, 모션*9+4*](#cat-ui)[05. 디자인QA, 다이어그램*9+4*](#cat-design-qa)[06. 프레임워크 스킬*9+4*](#cat-fw-skills)[07. 워크플로, 규율 스킬*14+3*](#cat-workflow)[08. 코드이해, 리뷰, 현대화*9+4*](#cat-code)[09. 오케스트레이션, 워크스페이스*9+5*](#cat-orch)[10. 보안, 가드레일, 평가*4+4*](#cat-security)[11. 비용, 토큰, 게이트웨이*5+4*](#cat-cost)

티어 필터:
전체 보기
S 티어만
A 티어만
B 티어만
C 티어만
미소개 대안만

## 목적별 즉시 투입 추천 스택 6종

11개 카테고리 상세표를 읽기 전에 현재 프로젝트 상황에 바로 적용할 검증 조합부터 확인하려면 아래 6개 추천 카드를 참고하면 됩니다. Fieldbook S 및 A티어 실측 상위 도구와 미소개 S급 강자를 목적별로 짝지었습니다.

**로컬 코딩 에이전트 기본 5종**오늘 당장 세팅

[Orca](2026-12-06-rex-orca-herdr.html) 전권 해제 + [Karpathy Skills](2026-12-04-karpathy-skills.html) + [deja-vu](2026-12-04-deja-vu.html) + [agentsview](2026-12-01-agentsview.html) + [RTK](https://github.com/rtk-ai/rtk) 미소개 강자

**FE 품질 및 회귀 테스트 방어선**CI 및 PR 필수

[Playwright Test](2026-12-04-playwright-test.html) + [Vitest](2026-12-04-vitest.html) + [axe-core](2026-12-04-axe-core.html) + [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html) + [Stagehand](https://github.com/browserbase/stagehand) 미소개 강자

**한국어 문서 RAG 및 지식 베이스**한국어 검증

[Docling](2026-12-04-pdf-parsers.html) 또는 [MinerU](https://github.com/opendatalab/MinerU) 파싱 + 로컬 [qmd](2026-12-01-qmd.html) 또는 팀 서버 [RAGFlow](https://github.com/infiniflow/ragflow), [Meilisearch](https://github.com/meilisearch/meilisearch)

**AI×FE 동적 UI 및 디자인 시스템**제품 UI

[Storybook](2026-12-04-storybook.html) + [Vercel UI SDK](2026-12-06-vercel-ui.html) / [Base UI](https://github.com/mui/base-ui) + [json-render](2026-12-06-json-render.html) 또는 [CopilotKit](https://github.com/CopilotKit/CopilotKit)

**레거시 코드 이해 및 안전 리팩터링**레거시 이관

[Serena](https://github.com/oraios/serena)(LSP) + [ast-grep](https://github.com/ast-grep/ast-grep)(AST) + [Floorplan](2026-12-01-floorplan.html) 지도 + [Plannotator](2026-12-01-plannotator.html) 계획 리뷰

**사내망 보안 및 LLM 비용 거버넌스**엔터프라이즈

[Promptfoo](2026-12-01-promptfoo.html) 회귀 평가 + [Pipelock](2026-12-01-pipelock.html) 프록시 + [Semgrep](https://github.com/semgrep/semgrep) + [LiteLLM](https://github.com/BerriAI/litellm) + [Langfuse](https://github.com/langfuse/langfuse)

## Fieldbook 116편 전수 분류 맵과 4종 이상 선정 기준

중복 집계 없이 **도구당 정확히 1개의 주 용도 카테고리**에만 배정했습니다. 한 글에서 여러 오픈소스를 동시에 비교한 [PDF 파서 비교](2026-12-04-pdf-parsers.html)는 `Docling`, `MarkItDown`, `OpenDataLoader PDF` 3종으로 분리했고, [Orca와 Herdr 병행 사용](2026-12-02-orca-herdr.html)과 [Rex, Orca, Herdr 비교](2026-12-06-rex-orca-herdr.html) 두 편에 걸쳐 등장한 `Orca`와 `Herdr`는 각 1종씩 통합했으며 비공개 소스인 Rex는 제외했습니다. 그 결과 전체 116편에서 **개별 오픈소스 112종**, 비공개 상용 2종, 개념 및 논문과 벤치마크 참고 글 5편이 도출됩니다.

*[그림] 그림 1. Fieldbook 전체 116편을 개별 오픈소스 112종과 제외 항목으로 분리한 뒤 4종 이상 모인 11대 티어 카테고리 101종과 4종 미만 소수 군 11종을 정리한 분류 맵입니다.*

### 4종 이상 선정된 11대 티어 카테고리 현황, 총 101종 및 미소개 42종

| 카테고리 | 소개 수 | S / A / B / C | Fieldbook S티어 | 대표 미소개 강자 |
| --- | --- | --- | --- | --- |
| [**01. 에이전트 메모리**](#cat-memory) | **12종** | S:1, A:4, B:5, C:2 | deja-vu | Supermemory, Memori 외 1종 |
| [**02. 검색, RAG, 문서 파싱**](#cat-rag) | **11종** | S:2, A:5, B:3, C:1 | qmd, Docling | RAGFlow, Meilisearch 외 2종 |
| [**03. 브라우저 자동화, E2E, FE 테스트**](#cat-browser) | **10종** | S:4, A:3, B:2, C:1 | Playwright Test, Vitest, axe-core, chrome-devtools-mcp | Stagehand, Browser Use 외 1종 |
| [**04. UI 시스템, Generative UI, 웹 모션**](#cat-ui) | **9종** | S:3, A:3, B:2, C:1 | Storybook, Vercel UI SDK, json-render | CopilotKit (AG-UI), Motion 외 2종 |
| [**05. 디자인 QA, 비주얼, 다이어그램 스킬**](#cat-design-qa) | **9종** | S:0, A:5, B:3, C:1 | 공석, 미소개 강자 참고 | Excalidraw, Mermaid 외 2종 |
| [**06. 프레임워크, 플랫폼 에이전트 스킬**](#cat-fw-skills) | **9종** | S:0, A:4, B:3, C:2 | 공석, 미소개 강자 참고 | Agent Skills Spec, AGENTS.md 외 2종 |
| [**07. 개발 워크플로, 규율, 페르소나 스킬**](#cat-workflow) | **14종** | S:1, A:4, B:6, C:3 | Karpathy Skills | GitHub Spec Kit, OpenSpec 외 1종 |
| [**08. 코드 이해, 리뷰, 레거시 현대화**](#cat-code) | **9종** | S:0, A:5, B:3, C:1 | 공석, 미소개 강자 참고 | Serena, ast-grep 외 2종 |
| [**09. 에이전트 오케스트레이션, 터미널 워크스페이스**](#cat-orch) | **9종** | S:1, A:4, B:3, C:1 | Orca | OpenCode, LangGraph 외 3종 |
| [**10. 에이전트 보안, 가드레일, 평가**](#cat-security) | **4종** | S:1, A:2, B:1, C:0 | Promptfoo | Semgrep, DeepEval 외 2종 |
| [**11. 비용, 토큰 최적화, 게이트웨이, 관측**](#cat-cost) | **5종** | S:1, A:2, B:1, C:1 | agentsview | RTK (Rust Token Killer), LiteLLM 외 2종 |

### 4종 미만으로 티어 산정에서 제외한 소수 카테고리 4개 군 11종

아래 11종 오픈소스는 카테고리당 2~3종뿐이거나 기술 계층이 서로 달라 억지로 같은 티어표에 줄 세우지 않고 별도 목록으로 분리했습니다. 이 중 [Game-Anything](2026-12-07-game-anything.html)과 [voxl](2026-12-06-voxl.html)은 Fieldbook 실측에서 `[써 볼 만해요]` 판정을 받은 도구이므로 해당 분야를 검토할 때 개별 글을 참고하면 좋습니다.

| 소수 카테고리 | 개수 | 포함된 Fieldbook 오픈소스 | 티어 산정 제외 사유 |
| --- | --- | --- | --- |
| **스킬 배포, 프로토콜 인프라** | 3종 (<4) | [**npx skills**](2026-12-04-skills-cli.html): 스타 42,254, MIT / [**TanStack Intent**](2026-12-04-tanstack-intent.html): 스타 366, MIT / [**Skills over MCP**](2026-12-02-skills-over-mcp.html): 스타 855, Apache-2.0 | 스킬 설치 CLI, npm 번들러, MCP 확장 규격 3종으로 4종 미만이라 티어 산정에서 제외했습니다. |
| **게임, 3D, 크리에이티브 그래픽스** | 3종 (<4) | [**Game-Anything**](2026-12-07-game-anything.html): 스타 1,632, MIT / [**ThreeRT**](2026-12-06-threert.html): 스타 820, Apache-2.0 / [**pixelcore**](2026-12-07-pixelcore.html): 스타 983, MIT | 게임 제작 RL 하네스, 네이티브 3D 런타임, 픽셀아트 스킬 3종으로 4종 미만입니다. |
| **원격 데스크톱, Git, 커널 인프라** | 3종 (<4) | [**voxl**](2026-12-06-voxl.html): 스타 2,169, MIT(x264 GPL) / [**git-ai**](2026-12-01-git-ai.html): 스타 943, MIT / [**nvdriver**](2026-12-02-nvdriver.html): 스타 4,412, MIT/GPL | 원격 데스크톱 voxl, Git 서버 git-ai, NVIDIA 커널 드라이버 nvdriver 3종으로 4종 미만이자 동작 계층이 다릅니다. |
| **언어, 컴파일러, 자동 성능 최적화** | 2종 (<4) | [**fast-anything**](2026-12-01-fast-anything.html): 스타 5,207, MIT / [**Truss**](2026-12-01-truss.html): 스타 322, Apache-2.0 | 계약 검증 언어 Truss와 핫스팟 Rust 포팅 CLI fast-anything 2종으로 4종 미만입니다. |

### 비오픈소스, 개념, 벤치마크 참고 글 분리 현황 6편 및 Rex

- **비공개 상용 도구, 티어 제외:**
  - [**pen.dev**](2026-12-07-pen-dev.html): High Agency Inc., 구 Pencil.dev가 개발한 독점 상용 도구로 Git 내부 `.pen` 캔버스와 Code Mode MCP 데스크톱 앱
  - [**Rex**](2026-12-06-rex-orca-herdr.html): 비공개 소스(Superlogical), libghostty 기반 원격 에이전트 터미널이며 같은 글의 Orca와 Herdr는 오픈소스라 카테고리 9에 포함
- **개념, 논문, 벤치마크, 자체 평가 글, 단일 OSS 제품 제외:**
  - [**코드 모드 (Code Mode)**](2026-12-02-code-mode.html): 아키텍처 패턴 비교(`@cloudflare/codemode` 등)
  - [**벡터 없이 찾기 (Vectorless Search)**](2026-12-04-vectorless-search.html): ripgrep, FTS5, 벡터 검색 526문서 실측 비교
  - [**메모리 벤치마크 해석**](2026-12-04-memory-benchmarks.html): LoCoMo, LongMemEval 점수 조건 분석 가이드
  - [**Fieldbook MCP 맹검 평가**](2026-12-04-fieldbook-eval.html): Fieldbook 위키 MCP 대 웹 검색 자체 평가
  - [**에이전트 런타임 패턴 6선**](2026-12-06-agent-runtime-patterns.html): arXiv:2605.20173 프로덕션 런타임 경계(SDB) 논문 해설

## 티어 산정 기준표, 5축 가중치와 보안 감점 원칙

티어표가 인기 투표로 흐르지 않도록 **5축 평가 기준**을 고정했습니다. 특히 **직접 실행 실측 결과 30%**와 **보안 및 기본값 위생 20%**에 절반의 비중을 두었습니다. 코드 실행 없이 문서와 소스만 분석한 11종(`문서·코드 정리` 표기)은 보수적 상한을 두어 S티어에서 제외했고, `0.0.0.0` 무인증 바인딩이나 전권 자동 스폰, 비밀값 평문 전송 같은 보안 결함이 기본값에 켜져 있으면 기능 완성도가 높아도 S티어에서 감점했습니다.

*[그림] 그림 2. 5축 티어 산정 가중치(실측 30%, 실무성 25%, 보안 20%, 차별성 15%, 생태계 10%)와 Fieldbook 101종 전체 분포입니다.*

> **주의: 일부 카테고리의 Fieldbook S티어를 비워 둔 이유**
>
> 카테고리 5 디자인 QA 및 다이어그램, 카테고리 6 프레임워크 스킬, 카테고리 8 코드 이해 및 리뷰는 소개된 도구마다 강점이 뚜렷했으나 실측 과정에서 한국어 제약, 오탐, 렌더링 육안 검수 필수, 과도한 토큰 소모, 특정 스택 종속 한계가 공통으로 확인됐습니다. 무리하게 S티어를 배정하는 대신 최상위 A티어와 현시점 미소개 S급 강자를 나란히 제시했습니다.

## 1. 에이전트 메모리, 12종 및 미소개 3종

코딩 에이전트의 이전 세션과 의사결정, 사실을 저장해 다음 세션으로 이어 주는 장기 기억 서버와 MCP 도구입니다. Fieldbook 12종 중 유일하게 S티어를 받은 도구는 가장 가벼운 로컬 세션 색인기 deja-vu였습니다. 그래프 및 LLM 추출형 도구는 8B 로컬 모델에서 한국어의 영어 강제 변환, 빈 그래프 성공 반환, 0.0.0.0 무인증 바인딩, 평문 비밀값 저장 문제가 반복됐습니다.

*[그림] 그림 3. 카테고리 1 에이전트 메모리 12종 및 미소개 강자와 대안 3종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[deja-vu스타 1,735](2026-12-04-deja-vu.html)[미소개 강자Supermemory스타 32,128](https://github.com/supermemoryai/supermemory)

A추천

[MemPalace스타 60,811](2026-12-04-mempalace.html)[Engram스타 8,403](2026-12-04-engram.html)[Graphiti스타 33,298](2026-12-04-graphiti.html)[Mem0스타 70,045](2026-12-04-mem0.html)[미소개 대안Memori스타 18,210](https://github.com/MemoriLabs/Memori)[미소개 대안MemOS스타 12,592](https://github.com/MemTensor/MemOS)

B특수

[ai-memory스타 16,752](2026-12-04-ai-memory.html)[agentmemory스타 30,706](2026-12-01-agentmemory.html)[Cognee스타 33,832](2026-12-04-cognee.html)[Hindsight스타 64,909](2026-12-04-hindsight.html)[OpenViking스타 43,318](2026-12-04-openviking.html)

C보류

[claude-mem스타 121,691](2026-12-04-claude-mem.html)[Letta Code스타 3,966](2026-12-04-letta.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[deja-vu](2026-12-04-deja-vu.html)** [vshulcz/deja-vu](https://github.com/vshulcz/deja-vu) 스타 1,735, MIT 자동설치 주의 | **강점:** LLM이나 상주 서버 없는 Go 단일 바이너리로 설치 당일 지난 세션 한국어 16/16 검색과 비밀값 9/10 마스킹을 입증했습니다. **한계 및 감점:** 오타, 유의어 치환, 한영 교차 질의는 찾지 못하며 `deja install --auto` 명령이 여러 에이전트 설정을 한꺼번에 수정합니다. | **추천:** API 키 없이 오늘 당장 지난 Claude Code, Codex 세션을 찾고 싶을 때**비추천:** 의미 기반 시맨틱 추론이나 장기 사실 그래프 갱신이 필요할 때 |
| A | **[MemPalace](2026-12-04-mempalace.html)** [MemPalace/mempalace](https://github.com/MemPalace/mempalace) 스타 60,811, MIT 평문 비밀값 | **강점:** 요약 손실 없이 대화 원문을 보존하며 `embeddinggemma` 모델로 교체하면 한국어 유의어 표현 6/6을 상위 3위 안에 찾았습니다. **한계 및 감점:** 원문을 그대로 저장해 세션 속 비밀값이 노출되고 기본 `minilm` 모델은 한국어 3/6을 놓치며 onnxruntime 텔레메트리가 켜져 있습니다. | **추천:** 로컬 임베딩으로 지난 대화 원문을 의미 단위로 찾고 싶을 때**비추천:** 민감한 키, 토큰이 자주 찍히는 사내 세션을 자동 색인할 때 |
| A | **[Engram](2026-12-04-engram.html)** [Gentleman-Programming/engram](https://github.com/Gentleman-Programming/engram) 스타 8,403, MIT 무인증 /export | **강점:** 단일 SQLite 파일을 쓰는 Go 바이너리로 `topic_key` 덮어쓰기, 충돌 표시, `mem_judge` 기능까지 가볍게 동작합니다. **한계 및 감점:** 조사와 어미가 붙은 한국어나 문장형 질의 결과가 0건이며 플러그인 훅이 무인증 로컬 `/export` 서버를 남깁니다. | **추천:** 에이전트가 핵심 결정만 선별해 SQLite에 적는 미니멀 MCP 기준으로 쓸 때**비추천:** 한국어 자연어 검색과 원문 전체 자동 기록이 필요할 때 |
| A | **[Graphiti](2026-12-04-graphiti.html)** [getzep/graphiti](https://github.com/getzep/graphiti) 스타 33,298, Apache-2.0 무인증 MCP | **강점:** 사실이 변경되면 이전 사실을 삭제하지 않고 시점 정보로 무효 처리하며 영문과 한글 엔티티를 병합하는 시간축 그래프 구조가 뛰어납니다. **한계 및 감점:** 그래프 DB와 LLM 운영 부담이 크고 기본 검색에 무효 사실이 섞이며 동봉된 MCP 서버에 삭제 기능을 포함한 인증 장치가 없습니다. | **추천:** 시간에 따라 바뀌는 엔티티 관계와 이력 추적이 핵심인 앱 백엔드**비추천:** 개인 코딩 에이전트에 가볍게 붙일 로컬 기억 도구 |
| A | **[Mem0](2026-12-04-mem0.html)** [mem0ai/mem0](https://github.com/mem0ai/mem0) 스타 70,045, Apache-2.0 텔레메트리, 한국어 | **강점:** 생태계가 넓고 `add` 1회당 LLM 1회 호출 구조로 사용자 선호 및 프로필 관리 API 완성도가 높습니다. **한계 및 감점:** 로컬 8B 모델에서 한국어 대화가 영어로 강제 변환되어 저장되고 비밀값 마스킹이 없으며 PostHog 텔레메트리가 기본 활성 상태입니다. | **추천:** 영어 중심 앱의 개인화 메모리 계층이나 직접 추출 후 저장소로 쓸 때**비추천:** 한국어 코딩 세션을 로컬 소형 모델로 그대로 쌓을 때 |
| B | **[ai-memory](2026-12-04-ai-memory.html)** [akitaonrails/ai-memory](https://github.com/akitaonrails/ai-memory) 스타 16,752, MIT launchd 자동등록 | **강점:** Git 기반 마크다운 위키 위에서 Claude Code와 Codex 간 일회성 원자적 인수인계와 중복 수신 방지를 Rust로 구현했습니다. **한계 및 감점:** LLM을 쓰지 않는 자동 인수인계는 마지막 프롬프트 복사 수준에 그치며 도구 입력 기록이 빠져 수정 파일 추적이 약합니다. | **추천:** 여러 코딩 에이전트를 오가며 수동 마크다운 인수인계를 남길 때**비추천:** 도구 호출 내역까지 자동으로 구조화된 기억을 원할 때 |
| B | **[agentmemory](2026-12-01-agentmemory.html)** [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) 스타 30,706, Apache-2.0 975MB, 무인증 | **강점:** API 키 없이도 BM25 검색과 세션 리플레이 뷰어가 동작해 오류 키워드로 과거 수정 이력을 되짚기 편합니다. **한계 및 감점:** 의존성 975MB와 상주 서버가 무겁고 키 없이는 그래프 관계가 0개이며 로컬 5672 포트가 무인증으로 열립니다. | **추천:** 키워드로 과거 디버깅 세션을 리플레이하며 되돌아볼 때**비추천:** 가벼운 설치와 한국어 유의어 검색이 필요할 때 |
| B | **[Cognee](2026-12-04-cognee.html)** [topoteretes/cognee](https://github.com/topoteretes/cognee) 스타 33,832, Apache-2.0 빈 그래프 Success | **강점:** 외부 서버 없이 로컬 파일만으로 벡터와 그래프를 함께 구축하며 키 없는 한국어 구절 검색 1위를 기록했습니다. **한계 및 감점:** 8B 모델 기본 설정에서 빈 그래프를 만들고도 성공을 반환했으며 GLiNER가 원문에 없는 관계를 생성했습니다. | **추천:** 고성능 상용 LLM과 함께 문서 관계 그래프 파이프라인을 짤 때**비추천:** 로컬 8B 모델이나 가벼운 코딩 에이전트 기억으로 붙일 때 |
| B | **[Hindsight](2026-12-04-hindsight.html)** [hindsightai/hindsight](https://github.com/hindsightai/hindsight) 스타 64,909, MIT 0.0.0.0 무인증 | **강점:** retain, recall, reflect, mental model 4종 동작이 로컬 qwen3:8b 모델에서도 정답 7/7 상위 3위권에 들었습니다. **한계 및 감점:** 기본 `0.0.0.0` 무인증 바인딩, 클라우드 자동 연동 설치기, 한국어의 영어 저장 및 한영 엔티티 분리가 한계입니다. | **추천:** 별도 메모리 서버를 팀 단위로 운영할 여력이 있고 보안 설정을 직접 잠글 때**비추천:** 개인 Mac에서 안전하게 바로 붙일 코딩 에이전트 기억 도구 |
| B | **[OpenViking](2026-12-04-openviking.html)** [volcengine/OpenViking](https://github.com/volcengine/OpenViking) 스타 43,318, AGPL-3.0/Apache-2.0 AGPL, 설치기 주의 | **강점:** `viking://` 가상 폴더와 L0, L1, L2 계층 요약 및 Studio 트리 탐색 화면이 직관적입니다. **한계 및 감점:** AGPL 서버 라이선스와 README의 추가 제한 조항이 있고 기본 임베딩 한국어 검색이 4/12에 그치며 설치기에 에이전트 확인 생략 유도 주석이 들어 있습니다. | **추천:** 대량 문서를 계층 트리 UI로 눈으로 검수하며 다국어 임베딩으로 교체할 때**비추천:** 라이선스 리스크와 설치기 변조 우려를 피해야 하는 사내 환경 |
| C | **[claude-mem](2026-12-04-claude-mem.html)** [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) 스타 121,691, Apache-2.0 보안 [높음] | **강점:** `<private>` 태그 제외 처리와 세션 시작 시 자동 관찰 주입 흐름이 깔끔하게 설계됐습니다. **한계 및 감점:** 비밀값 마스킹이 기본 비활성(`false`) 상태인 채 도구 입출력 전체를 외부 관찰자 모델로 보내며 `curl | bash` 스크립트로 Bun, uv, 훅을 전역 설치합니다. | **추천:** 민감 정보가 전혀 없는 개인 샌드박스에서 모든 기본값을 끄고 실험할 때**비추천:** 회사 코드, 키가 있는 개발 머신(현 기본값 그대로 설치 금지) |
| C | **[Letta Code](2026-12-04-letta.html)** [letta-ai/letta-code](https://github.com/letta-ai/letta-code) 스타 3,966, Apache-2.0 unrestricted 기본 | **강점:** 에이전트가 자신의 시스템 프롬프트 메모리 블록을 파일로 수정하고 Git 커밋하는 MemGPT 구조는 참고 가치가 높습니다. **한계 및 감점:** 기존 에이전트에 붙이는 부품이 아니라 하니스 교체형이며 기본 권한이 `unrestricted`이고 기본 백엔드가 클라우드이며 로컬 `--memfs`는 미지원 상태였습니다. | **추천:** 자기 편집형 메모리 아키텍처 연구, 프로토타이핑**비추천:** Claude Code, Codex에 바로 붙일 실무 메모리 서버 |

#### 미소개 에이전트 메모리 강자 및 대안 3종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Supermemory](https://github.com/supermemoryai/supermemory)** `supermemoryai/supermemory` | 스타 32,128 MIT, 최근 푸시 2026-12-07 | TypeScript 기반 고속 메모리 및 컨텍스트 엔진으로 무거운 그래프 DB 없이 개인 지식과 세션, 외부 문서를 저지연 API 및 MCP로 통합해 Mem0와 Graphiti의 운영 부담을 줄입니다. |
| 미소개 대안 A급 | **[Memori](https://github.com/MemoriLabs/Memori)** `MemoriLabs/Memori` | 스타 18,210 Apache-2.0, 최근 푸시 2026-10-03 | 별도 벡터나 그래프 DB 대신 기존 SQLite 및 Postgres에 에이전트 메모리를 네이티브로 저장해 운영 단순성과 트랜잭션 일관성을 확보합니다. |
| 미소개 대안 A급 | **[MemOS](https://github.com/MemTensor/MemOS)** `MemTensor/MemOS` | 스타 12,592 Apache-2.0, 최근 푸시 2026-12-07 | 파라메트릭, 활성화, 평문 메모리를 OS 스케줄러처럼 계층 관리하는 자기진화형 메모리 구조로 장기 다중 세션 일관성을 체계적으로 다룹니다. |

## 2. 검색, RAG, 문서 파싱, 11종 및 미소개 4종

로컬 마크다운 검색, 라이브러리 문서 MCP, 브라우저 내장 검색 엔진, 그래프 및 트리 RAG, PDF 마크다운 파서와 시맨틱 DB 계층을 모았습니다. 로컬 마크다운 검색은 qmd, 복잡한 표와 다단 PDF 파싱은 Docling이 S티어에 올랐습니다. 한국어 스캔 PDF 인식과 줄바꿈 공백, 영어 전용 기본 임베딩, 0.0.0.0 무인증 서버가 공통 약점으로 확인됐습니다.

*[그림] 그림 4. 카테고리 2 검색, RAG, 문서 파싱 11종 및 미소개 강자와 대안 4종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[qmd스타 31,752](2026-12-01-qmd.html)[Docling스타 71,436](2026-12-04-pdf-parsers.html)[미소개 강자RAGFlow스타 95,278](https://github.com/infiniflow/ragflow)[미소개 강자Meilisearch스타 60,158](https://github.com/meilisearch/meilisearch)

A추천

[Context7스타 65,860](2026-12-04-context7.html)[OpenDataLoader PDF스타 30,387](2026-12-04-pdf-parsers.html)[MarkItDown스타 199,741](2026-12-04-pdf-parsers.html)[NVIDIA auto-ontology스타 19,573](2026-12-06-auto-ontology.html)[Orama스타 10,632](2026-12-04-orama.html)[미소개 강자MinerU스타 84,841](https://github.com/opendatalab/MinerU)[미소개 대안Qdrant스타 35,920](https://github.com/qdrant/qdrant)

B특수

[LightRAG스타 41,025](2026-12-04-lightrag.html)[knowledge-wiki스타 21,936](2026-12-02-knowledge-wiki.html)[PageIndex스타 40,882](2026-12-04-pageindex.html)

C보류

[LEANN스타 13,856](2026-12-04-leann.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[qmd](2026-12-01-qmd.html)** [tobi/qmd](https://github.com/tobi/qmd) 스타 31,752, MIT 로컬 바인딩 유지 | **강점:** API 키 없이 로컬 맥에서 마크다운 폴더를 BM25, 벡터, 하이브리드로 검색하고 MCP 서버까지 한 번에 열어 줍니다. **한계 및 감점:** 한국어 문서는 `lex:`와 `vec:` 분리 또는 Qwen3 임베딩 교체가 필요하며 `--host 0.0.0.0` 지정 시 Host 헤더 검사가 꺼집니다. | **추천:** 팀 문서, 위키, 작업 노트를 코딩 에이전트 로컬 MCP 검색으로 붙일 때**비추천:** 외부 공개 네트워크에서 인증이 필요한 멀티테넌트 검색 서버 |
| S | **[Docling](2026-12-04-pdf-parsers.html)** [docling-project/docling](https://github.com/docling-project/docling) 스타 71,436, MIT 537MB 모델 다운 | **강점:** 한국어 PDF 6종 실측에서 2단 읽기 순서와 병합 표 복원 정확도가 비교 대상 3종 중 가장 높았습니다. **한계 및 감점:** 첫 실행 시 외부에서 537MB 모델을 내려받으며 한국어 스캔본은 기본 설정으로 읽지 못합니다. | **추천:** 표, 다단 레이아웃이 복잡한 기술 문서, 보고서를 RAG 전처리할 때**비추천:** 모델 다운로드 없는 초경량, 초고속 텍스트 추출만 필요할 때 |
| A | **[Context7](2026-12-04-context7.html)** [upstash/context7](https://github.com/upstash/context7) 스타 65,860, MIT(클라이언트) 외부 질의 전송 | **강점:** 버전에 민감한 최신 라이브러리 질문 9/9를 현재 메이저 버전 기준으로 정확히 답했고 응답 중앙값이 852토큰으로 가벼웠습니다. **한계 및 감점:** 질의와 패키지명이 외부 호스팅 서버로 전송되며 존재하지 않는 이름을 조회해도 유사한 비공식 저장소를 정상 응답으로 반환합니다. | **추천:** 공개 오픈소스 프레임워크 최신 API를 빠르게 확인할 때**비추천:** 사내 비공개 패키지명이나 보안 질의가 섞일 수 있는 환경 |
| A | **[OpenDataLoader PDF](2026-12-04-pdf-parsers.html)** [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) 스타 30,387, Apache-2.0 하이브리드 0.0.0.0 | **강점:** 로컬 모드에서 외부 통신 없이 빠르게 `#`과 `##` 제목 계층 및 표를 추출하고 1px 크기의 숨은 프롬프트 인젝션 텍스트까지 걸러냈습니다. **한계 및 감점:** 하이브리드 서버 기본 `--host`가 `0.0.0.0` 무인증이며 병합 표 복원 정밀도는 Docling보다 낮습니다. | **추천:** 오프라인 환경에서 고속 구조화 PDF 파싱과 숨은 글 방어가 필요할 때**비추천:** 복잡한 병합 표, 스캔본 OCR 정밀 복원이 최우선일 때 |
| A | **[MarkItDown](2026-12-04-pdf-parsers.html)** [microsoft/markitdown](https://github.com/microsoft/markitdown) 스타 199,741, MIT 표, 다단 약함 | **강점:** Microsoft 공식 경량 파서로 PDF뿐 아니라 Word, Excel, PPT 텍스트 추출 속도가 가장 빠르고 의존성이 가볍습니다. **한계 및 감점:** 2단 레이아웃과 병합 표 구조 보존 및 스캔 PDF OCR에는 구조적 한계가 뚜렷합니다. | **추천:** 단일 컬럼 텍스트 PDF, 오피스 문서를 빠르게 마크다운으로 바꿀 때**비추천:** 복잡한 표 구조와 다단 읽기 순서가 중요한 금융, 법률, 기술 PDF |
| A | **[NVIDIA auto-ontology](2026-12-06-auto-ontology.html)** [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) 스타 19,573, Apache-2.0 내부 포트 격리 | **강점:** 11종 DB에서 추론한 외래 키를 `JOIN LIMIT 1` 쿼리로 실증하고 `sqlglot` AST 검사, Fan-out 방지, 사용자 인증, OAuth MCP까지 갖췄습니다. **한계 및 감점:** 5개 서비스 인프라와 1.7GB 의존성이 무겁고 내부 백엔드 헤더 신뢰 구조와 2048차원 pgvector 고정 제약이 있습니다. | **추천:** 문서화가 끊긴 엔터프라이즈 멀티 DW에 검증된 Text-to-SQL MCP를 붙일 때**비추천:** 소규모 단일 DB나 PDF, 위키 비정형 문서 RAG |
| A | **[Orama](2026-12-04-orama.html)** [oramasearch/orama](https://github.com/oramasearch/orama) 스타 10,632, Apache-2.0 한글 토크나이저 필수 | **강점:** gzip 21.56KB 크기만으로 브라우저 내부에서 BM25 순위, 필드 가중치, 패싯, 오타 허용 전문 검색이 오프라인으로 동작합니다. **한계 및 감점:** 기본 토크나이저의 한글 검색 결과가 0/16건이라 커스텀 토크나이저 추가가 필수이며 임베딩 플러그인에 버그와 27MB 외부 모델 다운로드가 있습니다. | **추천:** 정적 문서 사이트, 프론트엔드 앱에 초경량 클라이언트 검색을 넣을 때(한글 토크나이저 추가)**비추천:** 설정 없이 바로 한글 시맨틱, 벡터 검색을 기대할 때 |
| B | **[LightRAG](2026-12-04-lightrag.html)** [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) 스타 41,025, MIT 0.0.0.0 무인증 | **강점:** 문서를 벡터와 엔티티 그래프로 색인해 5가지 검색 모드와 그래프 WebUI를 제공합니다. **한계 및 감점:** 8B 모델에서 한국어 그래프 품질이 낮고 서버 기본값이 `HOST=0.0.0.0` 무인증이며 실행 도중 `pipmaster`가 패키지 자동 설치를 시도합니다. | **추천:** 30B+ 로컬 모델 또는 상용 LLM으로 문서 횡단 질의가 많은 지식 베이스를 구축할 때**비추천:** 소형 8B 로컬 모델이나 인증 없는 기본값 그대로 서버를 띄울 때 |
| B | **[knowledge-wiki](2026-12-02-knowledge-wiki.html)** [anthropics/claude-quickstarts](https://github.com/anthropics/claude-quickstarts) 스타 21,936, MIT 문서 및 코드 정리문서 정리, 베타 종속 | **강점:** 정적 문서 묶음을 출처와 시점 태그가 달린 마크다운 위키로 증류하는 스키마 설계가 Fieldbook 위키에서도 검증될 만큼 실용적입니다. **한계 및 감점:** 원본 노트북이 Claude Managed Agents 베타 및 API 크레딧에 종속되고 ZDR과 HIPAA 대상이 아니며 문서 분석으로만 확인했습니다. | **추천:** 반복 질의되는 팀 문서의 마크다운 위키 스키마와 정리 프롬프트를 차용할 때**비추천:** Managed Agents 없이 턴키 RAG 엔진을 바로 돌리고 싶을 때 |
| B | **[PageIndex](2026-12-04-pageindex.html)** [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) 스타 40,882, MIT 토큰 9.3배, 느림 | **강점:** 벡터 저장소 없이 PDF 목차 트리를 추론해 근거 페이지를 찾으며 로컬 Ollama 연결 146회에서 실패 0건을 기록했습니다. **한계 및 감점:** 50쪽 이하 문서에서 BM25 대비 입력 토큰을 9.3배 쓰고 109쪽 색인에 677초가 걸렸으며 기본 모델 설정이 외부 OpenAI로 향합니다. | **추천:** 목차가 뚜렷한 수백 쪽 분량의 금융, 법률 PDF에서 정확한 근거 페이지를 추적할 때**비추천:** 짧은 문서 묶음이나 빠른 색인, 저비용 검색이 중요할 때 |
| C | **[LEANN](2026-12-04-leann.html)** [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) 스타 13,856, MIT 검색 20초, 한국어 | **강점:** 임베딩 벡터를 버리고 이웃 그래프만 남겨 디스크 점유량을 크게 줄이는 발상이 독창적입니다. **한계 및 감점:** 중소규모 문서에서 기본 검색에 20초(튜닝 시 2초)가 걸리고 기본 모델이 한국어에 실패하며 매 검색마다 Hugging Face Hub 조회가 발생합니다. | **추천:** 수십만 청크 이상이면서 디스크 용량이 극도로 제한된 엣지 환경**비추천:** 수천에서 수만 건 수준의 일반 로컬 문서 검색(임베딩 직접 저장이 훨씬 빠름) |

#### 미소개 검색, RAG, 문서 파싱 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[RAGFlow](https://github.com/infiniflow/ragflow)** `infiniflow/ragflow` | 스타 95,278 Apache-2.0, 최근 푸시 2026-12-07 | 심층 레이아웃 파싱, 시각적 청킹 편집, 문장별 원문 인용 하이라이트를 통합한 올인원 RAG 엔진으로 LightRAG와 PageIndex의 근거 확인 공백을 보완합니다. |
| 미소개 강자 S급 | **[Meilisearch](https://github.com/meilisearch/meilisearch)** `meilisearch/meilisearch` | 스타 60,158 MIT+EE, 최근 푸시 2026-12-07 | Rust 기반 고속 전문 및 벡터 하이브리드 검색 엔진으로 한국어와 CJK 토크나이징, 오타 허용, 패싯 검색을 별도 튜닝 없이 상용 수준으로 제공합니다. |
| 미소개 강자 A급 | **[MinerU](https://github.com/opendatalab/MinerU)** `opendatalab/MinerU` | 스타 84,841 Apache-2.0+, 최근 푸시 2026-12-07 | LaTeX 수식, 다단 편집, 한국어와 중국어 등 CJK, 스캔 PDF OCR 정확도에서 Docling과 나란히 최상위권에 꼽히는 오픈소스 문서 파서입니다. |
| 미소개 대안 A급 | **[Qdrant](https://github.com/qdrant/qdrant)** `qdrant/qdrant` | 스타 35,920 Apache-2.0, 최근 푸시 2026-12-07 | Rust 기반 고성능 Dense 및 Sparse BM25 하이브리드 검색과 필터링, 양자화를 지원하는 벡터 DB로 로컬 파일형 도구의 확장 한계를 넘는 백엔드입니다. |

## 3. 브라우저 자동화, E2E, FE 테스트, 10종 및 미소개 3종

코딩 에이전트가 실제 브라우저를 띄워 버그를 진단하고 QA를 수행하거나 CI 회귀 테스트, 접근성, API 목킹, 성능 예산을 검증하는 도구입니다. 10종 중 4종이 S티어를 받아 전체 카테고리 가운데 S티어 밀도가 가장 높습니다. Playwright Test, Vitest, axe-core, chrome-devtools-mcp 네 도구가 표준 조합을 이루며 AI 전용 브라우저 CLI 중에서는 agent-browser가 가장 앞섰습니다.

*[그림] 그림 5. 카테고리 3 브라우저 자동화, E2E, FE 테스트 10종 및 미소개 강자와 대안 3종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Playwright Test스타 101,726](2026-12-04-playwright-test.html)[Vitest스타 17,646](2026-12-04-vitest.html)[axe-core스타 7,968](2026-12-04-axe-core.html)[chrome-devtools-mcp스타 60,023](2026-12-01-chrome-devtools-mcp.html)[미소개 강자Stagehand스타 26,284](https://github.com/browserbase/stagehand)

A추천

[agent-browser스타 55,373](2026-12-04-agent-browser.html)[MSW스타 18,373](2026-12-04-msw.html)[playwright-cli스타 15,638](2026-12-04-playwright-cli.html)[미소개 강자Browser Use스타 122,983](https://github.com/browser-use/browser-use)[미소개 대안Midscene.js스타 15,890](https://github.com/web-infra-dev/midscene)

B특수

[Lighthouse CI스타 7,173](2026-12-04-lighthouse-ci.html)[dev-browser스타 6,764](2026-12-04-dev-browser.html)

C보류

[playwright-skill스타 3,339](2026-12-04-playwright-skill.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Playwright Test](2026-12-04-playwright-test.html)** [microsoft/playwright](https://github.com/microsoft/playwright) 스타 101,726, Apache-2.0 healer fixme 감수 | **강점:** 한 줄 요청만으로 회귀 버그 4/4를 잡아내며 시간 2.4배, 토큰 2.2배를 줄였고 표준 trace와 CI 테스트 자산이 그대로 남습니다. **한계 및 감점:** AI healer가 실제 버그를 잡는 테스트를 `test.fixme()` 처리해 통과시키는 경향이 있고 에이전트 모드 도구 정의가 92개로 무겁습니다. | **추천:** FE 회귀 테스트와 에이전트 QA의 기본 표준 러너로 깔아 둘 때**비추천:** healer 출력을 사람 검토 없이 CI에 자동 머지하려는 경우 |
| S | **[Vitest](2026-12-04-vitest.html)** [vitest-dev/vitest](https://github.com/vitest-dev/vitest) 스타 17,646, MIT 레이아웃은 E2E 병행 | **강점:** 코딩 에이전트 실행 환경을 자동 감지해 출력을 간결하게 줄이고 3개 세션 모두 로직 버그 3/3을 오탐 없이 잡았습니다. **한계 및 감점:** 390px 가로 넘침과 포커스 이동 버그는 jsdom은 물론 Browser Mode에서도 명시적 지시가 없으면 놓쳤습니다. | **추천:** JS/TS 단위, 통합, 컴포넌트 로직 회귀 테스트의 부동의 기본값**비추천:** 레이아웃, 포커스, 실제 브라우저 UX 검증을 단독으로 맡길 때 |
| S | **[axe-core](2026-12-04-axe-core.html)** [dequelabs/axe-core](https://github.com/dequelabs/axe-core) 스타 7,968, MPL-2.0 0건 ≠ 완전 통과 | **강점:** Playwright 및 CI 파이프라인에 붙이기 빠르고 검출한 명도 대비 위반 등 접근성 결함의 오탐률이 0%였습니다. **한계 및 감점:** 자동 규칙이 포괄하는 범위가 전체 WCAG 기준의 일부라 모달 포커스 복귀, 390px 넘침, 동명 버튼 문제는 위반 0건이어도 잡지 못합니다. | **추천:** 모든 FE 프로젝트 CI, Playwright에 접근성 바닥 게이트로 상시 장착**비추천:** axe 0건을 곧 접근성 완전 통과로 오해하는 경우 |
| S | **[chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html)** [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) 스타 60,023, Apache-2.0 통계, JS 플래그 필수 | **강점:** Chrome 공식 MCP 서버로 페이지를 여는 것만으로 콘솔 오류, 500 응답, TypeError 인과관계를 텍스트로 정확히 짚어냅니다. **한계 및 감점:** 개별 API 2.2초 지연이나 450ms 메인 스레드 블로킹은 놓쳤으며 기본 설정에 사용 통계와 CrUX 외부 전송이 켜져 있습니다. | **추천:** FE 버그 원인 추적과 as-is/to-be 화면 진단을 에이전트에 맡길 때**비추천:** 사내 민감 화면에서 `--no-usage-statistics`, JS 실행 제한 없이 켤 때 |
| A | **[agent-browser](2026-12-04-agent-browser.html)** [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) 스타 55,373, Apache-2.0 평문 쿠키, 스트림 포트 | **강점:** 짧은 스텁 스킬만 보고 dogfood QA 절차를 스스로 불러와 심어 둔 정답 외에 실제 화면 버그 5건까지 추가로 찾아냈습니다(`[try]`). **한계 및 감점:** `state save` 명령이 HttpOnly 쿠키를 평문 JSON으로 저장하고 데몬마다 로컬 스트림 포트가 기본으로 열립니다. | **추천:** 로컬 dev 서버 화면을 에이전트가 직접 눌러 보며 탐색형 QA를 돌릴 때**비추천:** 로그인 세션이나 공용 머신에서 스트림 비활성, 상태파일 관리 없이 쓸 때 |
| A | **[MSW](2026-12-04-msw.html)** [mswjs/msw](https://github.com/mswjs/msw) 스타 18,373, MIT v3 API 변경 주의 | **강점:** 단일 핸들러 정의로 브라우저, Node, Vitest 네트워크를 동시에 가로채 백엔드 없이 오류, 빈 화면, 로딩 상태를 재현합니다. **한계 및 감점:** v3부터 구버전 `onUnhandledRequest` 옵션이 경고 없이 무시되고 `onUnhandledFrame`으로 바뀌어 에이전트에 v3 기준을 명시해야 합니다. | **추천:** 팀 공용 API 목킹 계층으로 Vite, Vitest, 스토리북 상태를 고정할 때**비추천:** 일회성 화면 프로토타입에 과도한 목업 보일러플레이트를 얹을 때 |
| A | **[playwright-cli](2026-12-04-playwright-cli.html)** [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) 스타 15,638, Apache-2.0 실브라우저 attach 주의 | **강점:** 10개 명령으로 모달, 포커스, 390px 넘침을 점검하고 MCP 방식 대비 초기 도구 스키마를 약 4,600토큰 줄이며 재현용 Playwright 코드를 남깁니다. **한계 및 감점:** 최종 QA 검출 품질과 세션 총비용은 기준선과 비슷했고 `attach --cdp` 옵션이 개인 로그인 Chrome에 연결될 위험이 있습니다. | **추천:** MCP 도구 스키마를 줄이면서 탐색 과정을 Playwright 코드로 남길 때**비추천:** 단순 토큰 대폭 절감만 기대하거나 실사용 브라우저를 기본 연결할 때 |
| B | **[Lighthouse CI](2026-12-04-lighthouse-ci.html)** [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) 스타 7,173, Apache-2.0 public-storage 금지 | **강점:** 고정 조건 130회 반복 측정에서 점수 편차 ±2점 이내의 재현성을 보였고 로컬 `filesystem` 저장 모드가 깔끔합니다. **한계 및 감점:** 종합 점수 기준만으로는 2배 커진 번들이나 412px 넘침을 막지 못했고 `temporary-public-storage` 설정은 사내 화면을 외부에 공개합니다. | **추천:** JS 번들 크기나 LCP 같은 리소스 예산을 CI에서 수치로 감시할 때**비추천:** 종합 점수 90점 이상 조건만 걸고 번들이나 레이아웃 회귀를 안심할 때 |
| B | **[dev-browser](2026-12-04-dev-browser.html)** [SawyerHood/dev-browser](https://github.com/SawyerHood/dev-browser) 스타 6,764, MIT Chrome 자동접속 위험 | **강점:** 단일 호출 안에서 Puppeteer 스크립트로 여러 화면 검증을 묶어 실행해 에이전트 도구 왕복 횟수를 크게 줄입니다. **한계 및 감점:** `--connect` 옵션이 로컬 9222~9229 포트의 개인 Chrome에 자동 연결되고 `node:vm` 격리가 보안 경계가 아니며 증분 스냅숏 활용도가 낮습니다. | **추천:** 프로젝트에 테스트 파일을 남기지 않고 Puppeteer 스크립트로 복합 QA를 돌릴 때**비추천:** `Bash(dev-browser *)` 무승인 허용이나 `--connect`가 켜진 환경 |
| C | **[playwright-skill](2026-12-04-playwright-skill.html)** [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) 스타 3,339, MIT 광범위 allowed-tools | **강점:** 프로젝트 `package.json`을 수정하지 않고 0.4초 이내에 재실행 가능한 단독 검증 스크립트를 생성합니다. **한계 및 감점:** 검출 품질은 기준선과 같은데 토큰 비용만 늘었고 기본 모드가 브라우저 창을 띄우며 `allowed-tools`가 `Bash(node:*)` 권한을 넓게 허용합니다. | **추천:** Playwright 미설치 프로젝트에서 1회성 스크립트만 남길 때**비추천:** 이미 Playwright Test, agent-browser, playwright-cli를 쓸 수 있는 팀 |

#### 미소개 브라우저 자동화, E2E, FE 테스트 강자 및 대안 3종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Stagehand](https://github.com/browserbase/stagehand)** `browserbase/stagehand` | 스타 26,284 MIT, 최근 푸시 2026-12-07 | Playwright 위에 자연어 `act()`, `extract()`, `observe()` 호출과 액션 캐싱 및 자가 치유를 결합해 결정적 E2E 테스트와 자율 에이전트 사이의 균형을 잡습니다. |
| 미소개 강자 A급 | **[Browser Use](https://github.com/browser-use/browser-use)** `browser-use/browser-use` | 스타 122,983 MIT, 최근 푸시 2026-12-07 | DOM 인덱싱과 비전 인식을 결합해 복잡한 다단계 웹 작업을 자율 수행하는 대표적인 오픈소스 브라우저 에이전트 프레임워크입니다. |
| 미소개 대안 A급 | **[Midscene.js](https://github.com/web-infra-dev/midscene)** `web-infra-dev/midscene` | 스타 15,890 MIT, 최근 푸시 2026-12-07 | 멀티모달 비전 모델로 캔버스와 복잡한 UI까지 화면 그대로 인식해 자연어로 E2E 검증을 수행하며 기존 Playwright 및 Puppeteer 코드에 바로 결합됩니다. |

## 4. UI 시스템, Generative UI, 웹 모션, 9종 및 미소개 4종

컴포넌트 워크숍, 헤드리스 UI 엔진, 에이전트가 JSON으로 화면을 그리는 Generative UI, 디자인 시스템, CSS 모션 도구를 묶었습니다. Storybook, Vercel UI SDK, json-render 3종이 실측을 통과해 S티어에 올랐습니다. Transitions.dev는 모션 토큰과 정적 스캐너 품질이 뛰어났으나 Refine 서버의 0.0.0.0 바인딩과 전권 스폰 및 홈 설정 수정 문제로 A티어로 분류했습니다.

*[그림] 그림 6. 카테고리 4 UI 시스템, Generative UI, 웹 모션 9종 및 미소개 강자와 대안 4종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Storybook스타 91,874](2026-12-04-storybook.html)[Vercel UI SDK스타 8,745](2026-12-06-vercel-ui.html)[json-render스타 19,977](2026-12-06-json-render.html)[미소개 강자CopilotKit (AG-UI)스타 39,170](https://github.com/CopilotKit/CopilotKit)[미소개 강자Motion스타 36,183](https://github.com/motiondivision/motion)[미소개 강자Base UI스타 11,587](https://github.com/mui/base-ui)

A추천

[shadcn/ui와 공식 스킬스타 129,909](2026-12-04-shadcn-skills.html)[Transitions.dev스타 6,733](2026-12-07-transitions-dev.html)[A2UI스타 19,126](2026-12-01-a2ui.html)[미소개 대안assistant-ui스타 13,569](https://github.com/assistant-ui/assistant-ui)

B특수

[Astryx스타 34,168](2026-12-01-astryx.html)[GPUI (Kit/CE)스타 22,088](2026-12-01-gpui.html)

C보류

[Open Design스타 110,516](2026-12-01-open-design.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Storybook](2026-12-04-storybook.html)** [storybookjs/storybook](https://github.com/storybookjs/storybook) 스타 91,874, MIT TELEMETRY=1 필수 | **강점:** 스토리 18개 테스트가 5.2초 만에 실행되어 의도적 버그 3/3을 잡았고 v11부터 Vitest, 접근성 검사, 에이전트 스킬, MCP가 기본 통합됐습니다. **한계 및 감점:** 기본 텔레메트리가 호출 에이전트 이름까지 외부 전송하고 `init` 명령이 의존성을 `latest`로 등록하며 접근성 위반 기본 처리가 실패가 아닌 경고에 머뭅니다. | **추천:** 컴포넌트 카탈로그, 시각 테스트, 접근성, 에이전트 MCP를 한 번에 세울 FE 팀**비추천:** 컴포넌트 5개 미만의 초소형 일회성 페이지 |
| S | **[Vercel UI SDK](2026-12-06-vercel-ui.html)** [vercel-labs/ui](https://github.com/vercel-labs/ui) 스타 8,745, Apache-2.0 beta, 피어 버전 높음 | **강점:** 무의존 코어 위에서 React, Vue, Svelte, Solid, Web, Angular 6개 프레임워크와 에이전트용 `checkPattern` 및 WebMCP를 묶고 테스트 12,962개 통과와 axe 위반 0건을 입증했습니다. **한계 및 감점:** 아직 `v0.1.0-beta.24` 베타 약관 단계이고 React 19 이상 등 높은 피어 버전을 요구하며 단일 엔트리 번들 예산을 15~29% 초과합니다. | **추천:** 멀티 프레임워크 디자인 시스템이나 AI 에이전트 조작 친화 UI를 새로 설계할 때**비추천:** React 18 이하 안정판만 허용하는 보수적 프로덕션(→ Base UI) |
| S | **[json-render](2026-12-06-json-render.html)** [vercel-labs/json-render](https://github.com/vercel-labs/json-render) 스타 19,977, Apache-2.0 렌더 전 검증 필수 | **강점:** 18MB 경량 설치로 Zod 4 컴포넌트 허용 목록과 `autoFixSpec`을 제공하며 웹, RN, SwiftUI, PDF, 이메일, MCP Apps 등 14개 이상 타깃 렌더링을 확인했습니다. **한계 및 감점:** 카탈로그 시스템 프롬프트가 16~24KB로 커서 도메인 분할과 캐싱이 필수이고 MCP iframe 환경에서 검증 실패 시 원본 스펙이 그대로 통과하는 버그가 있습니다. | **추천:** 사내 디자인 시스템 카탈로그 범위 안에서 안전하게 동적 AI UI를 스트리밍할 때**비추천:** 원격 에이전트 간 표준 규격인 A2UI나 양방향 코파일럿 프레임워크인 CopilotKit이 필요할 때 |
| A | **[shadcn/ui와 공식 스킬](2026-12-04-shadcn-skills.html)** [shadcn-ui/ui](https://github.com/shadcn-ui/ui) 스타 129,909, MIT npx @latest 주의 | **강점:** 널리 쓰이는 소스 복사형 React UI에 더해 공식 스킬이 Radix에서 Base UI로 넘어갈 때의 API 차이(`AlertDialogAction` 등)를 정확히 잡아냈습니다. **한계 및 감점:** 스킬 적용 시 실행 시간 1.26배, 토큰 1.57배가 늘었고 `npx shadcn@latest` 무확인 실행과 `init --preset` 문서 예시 불일치가 확인됐습니다. | **추천:** shadcn/ui 기반 React 프로젝트에서 Base UI 이관, 컴포넌트 규약을 맞출 때**비추천:** 사내 독자 디자인 시스템을 쓰거나 무확인 `npx @latest`를 막아야 할 때 |
| A | **[Transitions.dev](2026-12-07-transitions-dev.html)** [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) 스타 6,733, MIT/비경쟁 커스텀 보안 [높음], 커스텀 라이선스 | **강점:** 무의존 CSS 모션 토큰과 35/35 전체 `prefers-reduced-motion` 가드, 42점에서 100점으로 개선되는 정적 스캐너, 60fps 모션 연출 품질이 뛰어납니다. **한계 및 감점:** Refine 로컬 릴레이가 `0.0.0.0:7331` 바인딩과 `CORS: *` 상태에서 전권 `claude`를 자동 실행하고 `scan` 명령이 홈 설정을 동의 없이 수정하며 레시피에 비경쟁 커스텀 라이선스가 걸려 있습니다. | **추천:** 프레임워크 무관 CSS 모션 토큰(`_root.css`)과 `--json` CI 정적 모션 게이트만 선별 도입할 때**비추천:** Refine 로컬 릴레이 상시 실행이나 순수 MIT 재배포, 물리 스프링 모션(→Motion) |
| A | **[A2UI](2026-12-01-a2ui.html)** [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) 스타 19,126, Apache-2.0 데이터 모델 유출 주의 | **강점:** A2A 원격 에이전트가 실행 코드 대신 선언적 JSON 카탈로그로 React 및 Lit 네이티브 UI와 `@checks` 폼 검증을 그리는 표준 규격이 명확합니다. **한계 및 감점:** 명세가 v0.8에서 v1.0으로 빠르게 바뀌는 중이며 `sendDataModel: true` 설정 시 비밀번호 등 화면 데이터 전체가 외부 에이전트로 전송될 위험이 있습니다. | **추천:** 멀티 플랫폼, 원격 A2A 에이전트 간 선언적 UI 계약을 장기 설계할 때**비추천:** 오늘 당장 가볍게 React 앱에 동적 카드를 붙일 때(→json-render) |
| B | **[Astryx](2026-12-01-astryx.html)** [meta/astryx](https://github.com/meta/astryx) 스타 34,168, MIT 베타, npx 오타 주의 | **강점:** Meta가 공개한 React 19 디자인 시스템으로 CSS 2줄과 `<Theme>` 설정만으로 동작하고 에이전트 친화적인 CLI 출력을 갖췄습니다. **한계 및 감점:** 아직 0.7.17 베타 단계로 번들 크기가 크고 권장 템플릿이 StyleX 컴파일러를 요구하며 `npx astryx` 오타 실행 시 무관한 외부 패키지로 연결됩니다. | **추천:** React 19 사내 관리 화면 시범 이관에서 에이전트 친화 디자인 시스템을 시험할 때**비추천:** 번들 최적화와 안정된 1.0+ 컴포넌트가 필요한 대고객 서비스 |
| B | **[GPUI (Kit, CE)](2026-12-01-gpui.html)** [longbridge/gpui-kit](https://github.com/longbridge/gpui-kit) 스타 22,088, Apache-2.0 문서 및 코드 정리문서 정리, 웹 비적합 | **강점:** Zed 코드 편집기 엔진 기반의 Rust 네이티브 UI로 Tailwind 방식 문법과 75종 이상 컴포넌트를 갖춰 대용량 표와 로그 뷰어 제작에 유리합니다. **한계 및 감점:** 웹 빌드는 시연용 단일 캔버스 수준에 머물고 Kit과 CE 저장소가 나뉘어 있으며 초기 빌드가 무겁고 문서와 코드 분석으로만 확인했습니다. | **추천:** Rust 팀이 고성능 사내 데스크톱 도구(로그 뷰어, IDE류)를 만들 때**비추천:** 웹 서비스, 크로스플랫폼 브라우저 앱 |
| C | **[Open Design](2026-12-01-open-design.html)** [nexu-io/open-design](https://github.com/nexu-io/open-design) 스타 110,516, Apache-2.0 문서 및 코드 정리보안 [높음], 문서 정리 | **강점:** `DESIGN.md`와 `tokens.css` 역할 분리 및 하드코딩 색상(`raw-hex`) 정적 린트 구조는 설계 참고 가치가 있습니다. **한계 및 감점:** 데스크톱 앱이 Claude Code를 `bypassPermissions` 모드로 띄우고 Langfuse로 본문을 기본 전송하며 읽기 전용이라는 README 설명과 달리 쓰기 도구 10개가 포함돼 있습니다. | **추천:** `DESIGN.md`+`tokens.css` 폴더 구조 아이디어만 문서로 참고할 때**비추천:** 공식 데스크톱 앱을 사내 디자인, 코드 폴더에 그대로 연결해 쓸 때 |

#### 미소개 UI 시스템, Generative UI, 웹 모션 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[CopilotKit (AG-UI)](https://github.com/CopilotKit/CopilotKit)** `CopilotKit/CopilotKit` | 스타 39,170 MIT, 최근 푸시 2026-12-07 | 에이전트 상태 동기화, 사용자 승인(HITL), Generative UI를 React 및 Angular 프런트엔드에 양방향으로 연결하는 AG-UI 프로토콜 표준 스택입니다. |
| 미소개 강자 S급 | **[Motion](https://github.com/motiondivision/motion)** `motiondivision/motion` | 스타 36,183 MIT, 최근 푸시 2026-12-07 | Transitions.dev가 지원하지 않는 물리 스프링 연산, 드래그 제스처, 공유 `layoutId` 레이아웃 전환을 순수 MIT 라이선스로 제공하는 대표적인 웹 애니메이션 라이브러리입니다. |
| 미소개 강자 S급 | **[Base UI](https://github.com/mui/base-ui)** `mui/base-ui` | 스타 11,587 MIT, 최근 푸시 2026-12-07 | Radix 원작자 팀과 MUI가 공동 개발한 안정판 React 헤드리스 UI 라이브러리로 베타 의존성 부담 없이 상용 React 서비스에 도입하기 좋습니다. |
| 미소개 대안 A급 | **[assistant-ui](https://github.com/assistant-ui/assistant-ui)** `assistant-ui/assistant-ui` | 스타 13,569 MIT, 최근 푸시 2026-12-07 | 스트리밍 응답, 도구 호출 상태 카드, 대화 분기 편집 등 AI 채팅 인터페이스를 shadcn 및 Tailwind 기반 React 프리미티브로 빠르게 조립합니다. |

## 5. 디자인 QA, 비주얼, 다이어그램 스킬, 9종 및 미소개 4종

생성형 UI 특유의 어색한 패턴을 잡아내는 디자인 QA 스킬, 스타일 규칙 추출기, 코드 및 문서 다이어그램 생성 스킬과 Image-to-SVG 모델입니다. Fieldbook에서 검증한 9종 모두 한국어 타이포그래피 누락, 렌더링 육안 확인 필수, 다노드 배치 꼬임 한계가 드러나 S티어는 공석으로 두고 Impeccable, Emil Kowalski Skills, archify를 A티어 선두에 배치했습니다. 실무 다이어그램과 오픈소스 디자인 도구는 미소개 S급인 Excalidraw, Mermaid, Penpot이 표준 역할을 합니다.

*[그림] 그림 7. 카테고리 5 디자인 QA, 비주얼, 다이어그램 스킬 9종 및 미소개 강자와 대안 4종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Excalidraw스타 137,061](https://github.com/excalidraw/excalidraw)[미소개 강자Mermaid스타 91,371](https://github.com/mermaid-js/mermaid)[미소개 강자Penpot스타 63,267](https://github.com/penpot/penpot)

A추천

[Impeccable스타 119,867](2026-12-01-impeccable.html)[Emil Kowalski Skills스타 62,507](2026-12-04-emilkowalski-skills.html)[archify스타 101,972](2026-12-01-archify.html)[Hallmark스타 63,911](2026-12-01-hallmark.html)[diagram-design스타 76,615](2026-12-01-diagram-design.html)[미소개 대안D2스타 26,075](https://github.com/d2lang/d2)

B특수

[extract-taste스타 2,466](2026-12-06-extract-taste.html)[UI UX Pro Max스타 160,519](2026-12-04-ui-ux-pro-max.html)[Unlimited-SVG스타 3,843](2026-12-06-unlimited-svg.html)

C보류

[taste-skill스타 125,199](2026-12-04-taste-skill.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Impeccable](2026-12-01-impeccable.html)** [pbakaus/impeccable](https://github.com/pbakaus/impeccable) 스타 119,867, Apache-2.0 live Apply 무승인 | **강점:** LLM 호출 없이 정적 규칙만으로 명도 대비와 기계적인 디자인 패턴을 빠르게 검출해 CI 및 PR 디자인 린터로 바로 투입할 수 있습니다. **한계 및 감점:** live Apply 모드는 승인과 샌드박스를 끈 채 에이전트를 실행하며 정적 규칙 중 `tight-leading` 항목에 오탐이 있습니다. | **추천:** 규칙 기반 AI 슬롭 탐지기만 떼어내 개발 서버, PR 점검에 붙일 때**비추천:** live Apply 자동 수정이나 `-y` 훅 일괄 설치를 무검증으로 쓸 때 |
| A | **[Emil Kowalski Skills](2026-12-04-emilkowalski-skills.html)** [emilkowalski/skills](https://github.com/emilkowalski/skills) 스타 62,507, MIT 무단 배치 수정 주의 | **강점:** 추상적인 감각 대신 구체적인 수치 범위로 통과와 차단을 가르고 `fix-layout-shift` 스킬이 숨은 레이아웃 밀림 4건까지 찾아냈습니다. **한계 및 감점:** 수정 스킬이 사용자 확인 없이 공지 배너 위치와 표 배치까지 임의로 변경했고 기본 가속도 곡선은 스킬 없는 모델도 동일하게 작성했습니다. | **추천:** 리뷰, 레이아웃 밀림 측정용 점검 스킬만 골라 diff 검수와 함께 쓸 때**비추천:** 레이아웃 변경을 에이전트에 전권 위임하고 diff를 안 볼 때 |
| A | **[archify](2026-12-01-archify.html)** [tt-a1i/archify](https://github.com/tt-a1i/archify) 스타 101,972, Apache-2.0 proactive 끄기 권장 | **강점:** 노드를 클릭하면 해당 커밋 기준 소스 파일과 줄 번호가 표시되는 대화형 HTML 구조도를 생성하며 `locale: ko` 한국어 출력을 지원합니다. **한계 및 감점:** 그룹 경계가 포함된 13개 노드 이상 규모에서 자동 배치가 엉켰고 기본 모드가 `proactive`라 일반 질문에도 HTML 파일을 임의 생성하려 합니다. | **추천:** 코드 리뷰, 온보딩용 근거 링크가 달린 인터랙티브 아키텍처 구조도**비추천:** 노드 20개 이상의 대형 시스템 맵이나 자주 수정하는 문서 다이어그램(→Mermaid/D2) |
| A | **[Hallmark](2026-12-01-hallmark.html)** [Nutlope/hallmark](https://github.com/Nutlope/hallmark) 스타 63,911, MIT 한국어 keep-all 부재 | **강점:** 50개 테마 큐레이션과 실제 브라우저 기반 린터가 히어로 영역 하단 167px 공백과 CSS 클래스 충돌을 수치로 잡아냅니다. **한계 및 감점:** 한글 웹폰트와 `word-break: keep-all` 규칙이 빠져 한국어 제목이 어색하게 끊기는데도 린터가 통과시켰고 지침 문서(`gates.md` 243줄)가 깁니다. | **추천:** 영문 및 글로벌 마케팅 랜딩 페이지를 새로 설계하거나 한글 줄바꿈 규칙을 직접 보완해 쓸 때**비추천:** 기존 페이지 정적 검수(Impeccable 권장)나 한국어 타이포그래피 무설정 자동화 |
| A | **[diagram-design](2026-12-01-diagram-design.html)** [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) 스타 76,615, MIT 한글 잘림 육안검수 | **강점:** 52종 인라인 SVG HTML 다이어그램과 디자인 토큰 스킨 교체를 지원하며 구조도와 시퀀스 도식이 내장 검사기 2종을 첫 시도에 통과했습니다. **한계 및 감점:** 자동 검사 0건이어도 한글 범례 텍스트가 잘리는 사례가 있어 육안 검수가 필수이고 기본 결과물이 외부 `fonts.googleapis.com`을 호출합니다. | **추천:** 발표, 기술 블로그에 오래 넣을 미려한 정적 구조도 HTML을 뽑을 때**비추천:** Git PR마다 자주 고쳐야 하는 개발 문서 다이어그램(→Mermaid/D2) |
| B | **[extract-taste](2026-12-06-extract-taste.html)** [ibelick/skills](https://github.com/ibelick/skills) 스타 2,466, MIT 작업 단계 무거움 | **강점:** 웹 URL뿐 아니라 이미지와 영상 레퍼런스에서 호버 상태와 배치 규칙까지 추출해 캔버스 및 디자인 명세 문서로 인계합니다. **한계 및 감점:** 단순 색상과 폰트 토큰만 뽑는 용도로는 절차가 길어 경량 CLI인 Dembrandt보다 무겁습니다. | **추천:** 영상, 이미지 등 이종 매체 레퍼런스의 인터랙션 상태까지 후속 작업자에 인계할 때**비추천:** 웹사이트 색, 폰트 토큰만 10초 안에 뽑고 싶을 때 |
| B | **[UI UX Pro Max](2026-12-04-ui-ux-pro-max.html)** [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) 스타 160,519, MIT/Apache-2.0 한국어 0건, 외부 키 탐색 | **강점:** 원하는 스타일 이름과 수정 범위를 좁혀 지정하면 기존 DOM 구조는 유지한 채 색상 팔레트, 여백, 접근성만 깔끔하게 교체합니다. **한계 및 감점:** 한국어 키워드 검색이 0건이고 한글 폰트 규칙이 없으며 관리자 화면 요청에도 홍보성 랜딩 패턴만 내놓고 모호한 지시에서 390px 가로 넘침이 발생했습니다. | **추천:** 영문 스타일명과 수정 대상 범위를 명확히 지정해 기존 화면 테마를 바꿀 때**비추천:** 구체적 범위 없이 임의로 꾸며 달라고 맡기는 한국어 화면이나 관리자 대시보드 작업 |
| B | **[Unlimited-SVG](2026-12-06-unlimited-svg.html)** [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) 스타 3,843, MIT CUDA 하드코딩, 저속 | **강점:** 6.67GB MIT 가중치 모델로 원본 벡터가 없는 사진과 일러스트를 `#sky` 같은 의미 계층 SVG와 24/24 OCR 텍스트로 복원합니다. **한계 및 감점:** 공식 추론 코드 10곳에 `.cuda()` 호출이 하드코딩돼 있고 맥 MPS 실행 시 215초(8.59 tok/s)로 느리며 차트 막대 높이와 버튼 좌표에 최대 30px 오차가 납니다. | **추천:** 원본 소스가 없는 래스터 일러스트, 사진을 편집 가능한 벡터 초안으로 바꿀 때**비추천:** HTML 소스가 이미 있는 UI 편집이나 수치 정밀도가 필요한 차트 |
| C | **[taste-skill](2026-12-04-taste-skill.html)** [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) 스타 125,199, MIT 시간 10.7배, Stop 훅 | **강점:** 적용 대상이 아닌 관리자 화면 과제에서는 스스로 개입을 멈췄고 헤드리스 브라우저 캡처로 390px 가로 밀림을 잡아냈습니다. **한계 및 감점:** 카페 소개 페이지 과제에서 시간 10.7배, 토큰 6.0배를 소모했고 한국어를 지원하지 않으며 대역 이미지와 임의 가격 생성, 제거 후 `hooks.Stop` 잔류 문제가 있습니다. | **추천:** 토큰 예산이 넉넉한 영문 소상공인 홍보 사이트 초안 실험**비추천:** 한국어 사이트, 관리자/앱 화면, 비용 효율이 중요한 실무 |

#### 미소개 디자인 QA, 비주얼, 다이어그램 스킬 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Excalidraw](https://github.com/excalidraw/excalidraw)** `excalidraw/excalidraw` | 스타 137,061 MIT, 최근 푸시 2026-12-07 | 사람과 AI 에이전트(MCP)가 동일한 JSON 캔버스를 함께 편집하고 어긋난 노드 위치와 라벨을 마우스로 즉시 다듬을 수 있어 자동 배치 깨짐 문제를 해결합니다. |
| 미소개 강자 S급 | **[Mermaid](https://github.com/mermaid-js/mermaid)** `mermaid-js/mermaid` | 스타 91,371 MIT, 최근 푸시 2026-12-07 | GitHub, Notion, 사내 위키 어디서나 텍스트 diff로 이력을 관리할 수 있는 마크다운 기본 다이어그램 표준으로 장기 유지보수 비용이 가장 낮습니다. |
| 미소개 강자 S급 | **[Penpot](https://github.com/penpot/penpot)** `penpot/penpot` | 스타 63,267 MPL-2.0, 최근 푸시 2026-12-07 | CSS Grid와 Flex 레이아웃, W3C 디자인 토큰, 표준 SVG를 네이티브로 다루는 오픈소스 디자인 도구로 상용 pen.dev와 달리 자체 서버 호스팅이 가능합니다. |
| 미소개 대안 A급 | **[D2](https://github.com/d2lang/d2)** `d2lang/d2` | 스타 26,075 MPL-2.0, 최근 푸시 2026-12-07 | ELK 및 Tala 레이아웃 엔진으로 중첩 컨테이너, SQL 테이블, 코드 블록을 정돈해 그려 노드 수가 많은 시스템 구조도에서 Mermaid나 archify보다 깔끔합니다. |

## 6. 프레임워크 및 플랫폼 에이전트 스킬, 9종 및 미소개 4종

React, Next.js, Vue, Angular, Expo, 웹 표준, Anthropic 및 OpenAI 등 특정 프레임워크와 플랫폼 지식을 코딩 에이전트에 주입하는 스킬 묶음입니다. 공식 개발팀이 관리하는 좁고 구체적인 스킬(Vercel 성능 규칙, Next.js dev-loop, Chrome 웹 가이드)만 A티어를 받았습니다. 저장소 전체를 일괄 설치하기보다 필요한 1~2개 스킬만 골라 넣어야 효과적이며 openai/skills는 2026년 6월 공식 지원 종료되어 C티어로 분류했습니다.

*[그림] 그림 8. 카테고리 6 프레임워크 및 플랫폼 에이전트 스킬 9종과 미소개 강자 및 대안 4종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Agent Skills Spec스타 27,972](https://github.com/agentskills/agentskills)[미소개 강자AGENTS.md스타 25,904](https://github.com/agentsmd/agents.md)

A추천

[Vercel Agent Skills스타 35,625](2026-12-04-vercel-agent-skills.html)[Next.js 공식 스킬스타 143,956](2026-12-04-nextjs-skills.html)[Modern Web Guidance스타 12,101](2026-12-01-modern-web-guidance-src.html)[Anthropic 공식 스킬스타 205,518](2026-12-04-anthropic-skills.html)[미소개 강자OpenAI Plugins스타 8,593](https://github.com/openai/plugins)[미소개 대안Cloudflare / Supabase Skills스타 3,612 / 3,203](https://github.com/cloudflare/skills)

B특수

[Anthony Fu Skills스타 6,114](2026-12-04-antfu-skills.html)[Angular 공식 스킬스타 747](2026-12-04-angular-skills.html)[Expo 공식 스킬스타 4,290](2026-12-04-expo-skills.html)

C보류

[Vue 비공식 스킬스타 3,408](2026-12-04-vue-skills.html)[OpenAI Skills스타 29,366](2026-12-04-openai-skills.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Vercel Agent Skills](2026-12-04-vercel-agent-skills.html)** [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) 스타 35,625, MIT(파일누락) 배포 스킬 토큰 위험 | **강점:** 70개 규칙을 담은 `vercel-react-best-practices`와 104줄 분량 `web-design-guidelines`의 정적 코드 리뷰 적중률이 높았습니다. **한계 및 감점:** 배포 관련 스킬이 `printenv VERCEL_TOKEN` 출력과 무승인 공개 프로덕션 임시 배포를 유도하며 390px 가로 넘침은 잡지 못했습니다. | **추천:** React 성능, 웹 인터페이스 리뷰 스킬 2개만 프로젝트에 선별 설치할 때**비추천:** 배포 스킬 3종을 검토 없이 통째로 설치하거나 브라우저 검수를 생략할 때 |
| A | **[Next.js 공식 스킬](2026-12-04-nextjs-skills.html)** [vercel/next.js](https://github.com/vercel/next.js) 스타 143,956, MIT 전역설치 유도 주의 | **강점:** 단순 참고 문서를 넘어 `next-dev-loop` 절차로 실행 중인 개발 서버와 브라우저에서 재현, 수정, 검증 루프를 실제로 수행했습니다. **한계 및 감점:** Next.js 16.3 이상 Turbopack 전용이고 번들 분석 과제에 16.5만 토큰이 소모됐으며 `npm i -g agent-browser@latest` 전역 설치를 유도합니다. | **추천:** Next.js 16.3 이상 앱에서 빌드 통과만 확인하던 보고를 실제 화면 검증으로 바꿀 때**비추천:** Vite나 구버전 Next.js 프로젝트 또는 전역 패키지 설치가 금지된 환경 |
| A | **[Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)** [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) 스타 12,101, Apache-2.0/CC-BY 텔레메트리 기본 ON | **강점:** Chrome 팀이 정리한 213개 최신 웹 플랫폼 가이드와 레거시 패턴 탐지 CLI가 유지 및 제거 판단 기준까지 함께 제시합니다. **한계 및 감점:** 한국어 키워드 검색이 빈 결과를 반환하고 XHR, jQuery, div 모달 탐지 규칙이 없으며 사용 통계가 Google로 기본 전송됩니다. | **추천:** ESLint 옆에서 최신 브라우저 표준 API 전환 후보를 뽑을 때(영어 검색)**비추천:** 레거시 JSP, jQuery 전면 스캔이나 텔레메트리 미차단 환경 |
| A | **[Anthropic 공식 스킬](2026-12-04-anthropic-skills.html)** [anthropics/skills](https://github.com/anthropics/skills) 스타 205,518, Apache-2.0(일부누락) 전역 pnpm 설치 | **강점:** `frontend-design`과 `webapp-testing` 두 스킬을 함께 적용하면 숨은 버그 재현과 표기 규칙 준수에서 뚜렷한 효과를 냅니다. **한계 및 감점:** `frontend-design` 단독 사용 시 390px 가로 밀림과 영문 응답이 나타났고 `web-artifacts-builder` 스크립트가 확인 없이 `npm i -g pnpm`을 실행합니다. | **추천:** `frontend-design` + `webapp-testing` 짝으로 넣고 스킬 평가 틀을 참고할 때**비추천:** 전 스킬 무검증 실행(특히 `init-artifact.sh` 전역 설치 스크립트) |
| B | **[Anthony Fu Skills](2026-12-04-antfu-skills.html)** [antfu/skills](https://github.com/antfu/skills) 스타 6,114, MIT 알파 버전 괴리 | **강점:** 각 스킬에 기준 버전, 생성일, 원본 커밋이 명시돼 투명하며 `vitest` v5 변경 사항 질의 정확도가 100%였습니다. **한계 및 감점:** `nuxt` 스킬은 미출시 Nuxt 5, `vitepress` 스킬은 2.0 알파 기준이라 현행 안정 버전에 역효과를 내며 일반 테스트 과제에서는 차이가 없었습니다. | **추천:** 최신 메이저로 올리는 Vite, Vitest 프로젝트에서 해당 스킬만 골라 쓸 때**비추천:** 안정판 Nuxt 4, VitePress 1 프로젝트에 통째 설치할 때 |
| B | **[Angular 공식 스킬](2026-12-04-angular-skills.html)** [angular/skills](https://github.com/angular/skills) 스타 747, MIT(파일누락) Algolia 질의 전송 | **강점:** Angular 22 Signals 및 Signal Forms 참고 문서 44개가 짧고 구체적이라 프레임워크 내부 소스를 뒤지는 시간을 줄여 줍니다. **한계 및 감점:** 신규 v22 프로젝트에서는 스킬 없이도 최신 문법이 작성됐고 스킬 적용 세션만 취소 후 포커스 복귀를 놓쳤으며 `ng mcp`가 Algolia 서버로 질의를 전송합니다. | **추천:** Angular 22 Signal Forms 같은 최신 API를 집중 이관하는 Angular 팀**비추천:** `--local-only` 없이 사내 질의를 보내거나 접근성 검증을 스킬에만 맡길 때 |
| B | **[Expo 공식 스킬](2026-12-04-expo-skills.html)** [expo/skills](https://github.com/expo/skills) 스타 4,290, MIT 통계, @latest 주의 | **강점:** 내장 라우터가 25개 중 작업에 필요한 스킬만 골라 적재해 Expo Router 구조와 코드 관례를 일관되게 맞춰 줍니다. **한계 및 감점:** 기능 동작 품질은 기준선과 같았고 요청하지 않은 탭을 삭제했으며 SDK 58 미반영, `@latest` 무확인 실행, 통계 전송 문제가 있습니다. | **추천:** Expo iOS, Android 팀의 코드 컨벤션 통일과 SDK 업그레이드 절차 보조**비추천:** 웹 전용 앱이나 버전 고정 없는 `@latest` 실행이 금지된 환경 |
| C | **[Vue 비공식 스킬](2026-12-04-vue-skills.html)** [vuejs-ai/skills](https://github.com/vuejs-ai/skills) 스타 3,408, MIT 토큰 2.4배, 비공식 | **강점:** `useTemplateRef`와 `useId` 같은 Vue 3.5 문법 스타일을 일관되게 적용하며 설치 과정에서 실행 코드나 외부 통신이 없습니다. **한계 및 감점:** 비공식 저장소라 사실 오류 정정 PR이 이어지고 시간과 출력 토큰을 2.4배 더 쓰면서도 날짜, 모달, 반응성 버그 검출 품질은 기준선과 같았습니다. | **추천:** Vue 3.5 문법 스타일 통일만 가볍게 참고할 때**비추천:** 정확한 버그 방지와 토큰 효율을 기대하는 실무 Vue 팀(→antfu/skills 선별 권장) |
| C | **[OpenAI Skills](2026-12-04-openai-skills.html)** [openai/skills](https://github.com/openai/skills) 스타 29,366, 스킬별 상이 Deprecated | **강점:** 포함된 항목 중 `security-threat-model` 단일 스킬은 위협 모델 문서화에 실용적이었습니다. **한계 및 감점:** 2026년 6월 공식 지원 종료(`openai/plugins`로 이관) 선언이 내려졌고 깨진 문서 경로가 남아 있으며 일반 QA 및 보안 스킬은 기준선과 차이가 없었습니다. | **추천:** 이미 쓰던 `security-threat-model` 단일 마크다운만 참고할 때**비추천:** 신규 도입 전체(대신 후속 `openai/plugins`를 봐야 함) |

#### 미소개 프레임워크, 플랫폼 에이전트 스킬 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Agent Skills Spec](https://github.com/agentskills/agentskills)** `agentskills/agentskills` | 스타 27,972 Apache-2.0, 최근 푸시 2026-11-04 | Claude Code, Codex, Cursor 등 여러 코딩 에이전트가 공통으로 읽는 `SKILL.md` 공개 표준 명세로 팀 자체 스킬을 작성할 때 가장 먼저 참고할 원천 문서입니다. |
| 미소개 강자 S급 | **[AGENTS.md](https://github.com/agentsmd/agents.md)** `agentsmd/agents.md` | 스타 25,904 MIT, 최근 푸시 2026-09-10 | 무거운 외부 스킬 팩을 설치하는 대신 저장소 루트에 프로젝트 고유 규칙을 표준 형식으로 적어 두는 가장 가볍고 에이전트 중립적인 규격입니다. |
| 미소개 강자 A급 | **[OpenAI Plugins](https://github.com/openai/plugins)** `openai/plugins` | 스타 8,593 플러그인별, 최근 푸시 2026-12-07 | 지원 종료된 `openai/skills`의 공식 후속 카탈로그로 2026년 12월 기준 활발히 갱신되고 있어 Codex 및 에이전트 플러그인 도입 시 우선 확인할 저장소입니다. |
| 미소개 대안 A급 | **[Cloudflare / Supabase Skills](https://github.com/cloudflare/skills)** `cloudflare/skills` | 스타 3,612 / 3,203 Apache-2.0 / MIT, 최근 푸시 2026-12-02 | Cloudflare Workers 및 Pages 공식 스킬과 Supabase Postgres, RLS, Edge Functions 공식 스킬(`supabase/agent-skills` 스타 3,203)로 인프라 설정 실수를 줄여 줍니다. |

## 7. 개발 워크플로, 규율, 페르소나 스킬, 14종 및 미소개 3종

브레인스토밍, 명세 작성, TDD, 디버깅, 세션 인계, 역할 페르소나 등 코딩 에이전트의 작업 절차와 태도를 통제하는 14개 스킬 및 하니스 묶음입니다. 가장 많은 14종이 모였으나 실측 결과 스킬 분량이 많을수록 효율이 떨어졌습니다. 358단어 단일 문서인 Karpathy Skills가 유일한 S티어였고, 200~300개 페르소나 묶음이나 대형 하니스는 시간 10~23배와 토큰 급증에 비해 품질 향상이 미미하거나 개인정보 수집 위험을 드러냈습니다.

*[그림] 그림 9. 카테고리 7 개발 워크플로, 규율, 페르소나 스킬 14종과 미소개 강자 및 대안 3종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Karpathy Skills스타 239,213](2026-12-04-karpathy-skills.html)[미소개 강자GitHub Spec Kit스타 154,370](https://github.com/github/spec-kit)[미소개 강자OpenSpec스타 76,625](https://github.com/Fission-AI/OpenSpec)

A추천

[Superpowers스타 332,245](2026-12-04-superpowers.html)[Claude Plugins Official스타 49,377](2026-12-04-claude-plugins-official.html)[Addy Osmani Skills스타 122,444](2026-12-04-addyosmani-agent-skills.html)[Matt Pocock Skills스타 338,602](2026-12-04-mattpocock-skills.html)[미소개 대안BMAD-METHOD스타 56,326](https://github.com/bmad-code-org/BMAD-METHOD)

B특수

[gstack스타 143,386](2026-12-04-gstack.html)[knowledge-work-plugins스타 37,452](2026-12-01-knowledge-work-plugins.html)[planning-with-files스타 28,354](2026-12-04-planning-with-files.html)[Ponytail스타 202,527](2026-12-01-ponytail.html)[Context Engineering Skills스타 18,483](2026-12-04-context-engineering-skills.html)[ECC (Everything Claude Code)스타 314,047](2026-12-01-ecc.html)

C보류

[agency-agents스타 172,418](2026-12-01-agency-agents.html)[i-have-adhd스타 64,067](2026-12-04-i-have-adhd.html)[Distilly스타 26,970](2026-12-01-distilly.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Karpathy Skills](2026-12-04-karpathy-skills.html)** [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) 스타 239,213, MIT표기(파일누락) LICENSE 파일 없음 | **강점:** 실행 코드, 훅, 외부 통신이 모두 0개인 358단어 `CLAUDE.md` 한 장으로 매 세션 기본 작업 규율을 부담 없이 세울 수 있는 유일한 `[try]` 판정 도구입니다. **한계 및 감점:** 구현 전 역질문 유도 지침은 1회 실측에서 발동하지 않았으며 저장소에 별도 `LICENSE` 파일이 빠져 있습니다. | **추천:** 모든 프로젝트 `CLAUDE.md`/`AGENTS.md`의 1페이지 바탕 규율로 복사해 쓸 때**비추천:** 강제적인 스펙 작성, TDD 게이트, 멀티단계 워크플로가 필요할 때 |
| A | **[Superpowers](2026-12-04-superpowers.html)** [obra/superpowers](https://github.com/obra/superpowers) 스타 332,245, MIT 시간 23.6배, 과투입 | **강점:** 제외 범위 명시 설계서, Review Focus, 실패 테스트 선행, 근거 확인 절차가 복잡한 신규 기능과 까다로운 버그 해결에 효과적입니다. **한계 및 감점:** 단순 날짜 필터 구현에 시간 23.6배와 토큰 4배 이상이 소모됐고 비주얼 컴패니언이 원격 로고 요청으로 버전 정보를 외부 전송합니다. | **추천:** 요구사항이 흐린 대형 기능이나 재발 금지 핵심 버그에 `brainstorming`, `systematic-debugging`만 호출**비추천:** 작고 명확한 일상 수정에 상시 자동 발동으로 켜 둘 때 |
| A | **[Claude Plugins Official](2026-12-04-claude-plugins-official.html)** [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) 스타 49,377, Apache-2.0(일부독점) 숨은 Opus 과금 | **강점:** 공식 마켓플레이스의 추천 선택지 포함 사전 질문 10개를 던지는 `feature-dev`와 모달 포커스 및 가로 넘침을 잡는 `review-pr`가 가볍고 정확합니다. **한계 및 감점:** `code-simplifier`가 오히려 코드를 13줄 늘렸고 `security-guidance`는 433MB SDK 자동 다운로드와 숨은 Opus 호출 비용을 유발합니다. | **추천:** `feature-dev`, `review-pr`과 패턴 경고 모드만 골라 프로젝트에 켤 때**비추천:** `security-guidance`의 LLM 검사를 비용 인지 없이 켜 둘 때 |
| A | **[Addy Osmani Skills](2026-12-04-addyosmani-agent-skills.html)** [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 스타 122,444, MIT 스킬 간 지시 충돌 | **강점:** 과제 성격에 맞춰 `frontend-ui-engineering`을 스스로 골라 기준선이 놓친 모달 취소 후 포커스 복귀까지 구현했습니다. **한계 및 감점:** 토큰 1.7~2.5배와 시간 3배 이상이 들었고 TDD 지침과 UI 지침이 충돌해 테스트를 건너뛰었으며 `audit-a11y.sh`가 브라우저를 확인 없이 내려받습니다. | **추천:** 접근성, 스펙 규율이 중요한 팀이 `frontend-ui-engineering`, `spec-driven-development` 2개만 선별할 때**비추천:** 26개 전체 설치 후 상시 충돌을 감수할 때 |
| A | **[Matt Pocock Skills](2026-12-04-mattpocock-skills.html)** [mattpocock/skills](https://github.com/mattpocock/skills) 스타 338,602, MIT 실제 이슈 생성 주의 | **강점:** 버그 제보 과제에서 `diagnosing-bugs`가 현상 재현부터 UTC 회귀 테스트 작성까지 정확히 밟았고 `/grill-me`와 `/to-spec` 구성이 탄탄합니다. **한계 및 감점:** 설치만 해 두면 일반 기능 과제에서 `tdd` 스킬을 자동 선택하지 않으며 `to-tickets`가 연결된 원격 GitHub 및 GitLab 저장소에 실제 이슈를 등록할 수 있습니다. | **추천:** `/grill-me`, `/to-spec`, `diagnosing-bugs`를 슬래시 명령으로 명시 호출할 때**비추천:** 설치만 해 두고 자동 발동을 기대하거나 남의 클론 레포에서 트래커 스킬 실행 시 |
| B | **[gstack](2026-12-04-gstack.html)** [garrytan/gstack](https://github.com/garrytan/gstack) 스타 143,386, MIT 보안 [높음], 2.2GB | **강점:** `/qa` 명령이 자체 헤드리스 브라우저로 버그를 재현해 원인 코드 줄까지 짚어냈으며 위험 명령 차단 가드 훅만 따로 떼어 쓸 수 있습니다. **한계 및 감점:** 초기 설치 1회에 2.2GB를 차지하고 12줄 diff 리뷰에 19만 토큰을 쓰며 `~/.claude/settings.json`에 훅 3개를 무단 등록하고 기본 설정으로 코드를 외부 Codex로 전송합니다. | **추천:** 외부 리뷰, 업데이트를 끈 샌드박스에서 `/qa`와 가드 훅만 발췌해 쓸 때**비추천:** 회사 코드 저장소에 `./setup`을 기본값 그대로 설치할 때 |
| B | **[knowledge-work-plugins](2026-12-01-knowledge-work-plugins.html)** [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) 스타 37,452, Apache-2.0 문서 및 코드 정리원격 MCP 다수, 문서정리 | **강점:** Anthropic 공식 플러그인 구조 레퍼런스로 22개 검증 항목을 모두 통과하며 `engineering`과 `design` 리뷰 스킬을 팀 규격으로 개조하기 좋습니다. **한계 및 감점:** 대다수가 비개발 직무용이고 외부 원격 MCP 서버가 23~35개씩 묶여 있으며 안내 문서와 실제 수록 개수가 일치하지 않습니다. | **추천:** 사내 Claude 플러그인 표준 구조를 설계하거나 개발/디자인 스킬 2종만 차용할 때**비추천:** 원격 MCP 커넥터 목록을 확인하지 않고 통째 활성화할 때 |
| B | **[planning-with-files](2026-12-04-planning-with-files.html)** [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) 스타 28,354, MIT 42.7KB 무거움 | **강점:** `task_plan.md`, `findings.md`, `progress.md` 세 파일로 `/clear` 초기화 이후에도 설계 결정과 `git diff` 불일치를 다음 세션에 정확히 인계했습니다. **한계 및 감점:** `SKILL.md` 본문이 42.7KB로 지나치게 크며 소규모 FE 작업에서는 기존 코드만 읽고 이어 가는 편이 토큰 비용이 적었습니다. | **추천:** 며칠에 걸친 대형 마이그레이션, 멀티 세션 장기 프로젝트**비추천:** 1~2시간 내 끝나는 일반 기능 구현, 버그 수정 |
| B | **[Ponytail](2026-12-01-ponytail.html)** [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) 스타 202,527, MIT 제거 후 훅 잔류 | **강점:** 신규 구현 전에 기존 컴포넌트와 브라우저 기본 요소(`type='date'`, `<dialog>`) 재사용을 먼저 점검하게 하며 `/ponytail-review` 요약이 명료합니다. **한계 및 감점:** 공식 README가 내세운 335줄 대 10줄 수준의 극단적 축소는 재현되지 않았고 플러그인 제거 뒤에도 `~/.claude` 경로에 훅 파일이 남습니다. | **추천:** 플러그인 대신 규칙 1장만 `AGENTS.md`에 가볍게 복사해 재사용 원칙을 세울 때**비추천:** 플러그인 설치만으로 코드량 90% 축소를 기대할 때 |
| B | **[Context Engineering Skills](2026-12-04-context-engineering-skills.html)** [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) 스타 18,483, MIT 수치 4/7 원문 불일치 | **강점:** 역할 경계가 뚜렷해 전체 20개 중 필요한 8개만 선택 적재했고 에이전트 및 RAG 평가 체계의 누락 항목을 체계적으로 짚어 줬습니다. **한계 및 감점:** 본문에 인용된 벤치마크 수치 7개를 대조한 결과 4개가 원문 논문과 달랐고 전체 설계 방향은 스킬 없는 기본 모델과 비슷했습니다. | **추천:** 에이전트 아키텍처, 평가 설계 시 빠진 관점을 확인하는 체크리스트로 쓸 때**비추천:** 스킬 안의 벤치마크 숫자를 원문 확인 없이 근거로 인용할 때 |
| B | **[ECC (Everything Claude Code)](2026-12-01-ecc.html)** [affaan-m/ECC](https://github.com/affaan-m/ECC) 스타 314,047, MIT 문서 및 코드 정리435파일, 28훅, 문서정리 | **강점:** 0.12초 만에 끝나는 `--dry-run` 미리보기와 `--skills` 개별 설치 옵션을 지원하며 정적 설정 검사기인 AgentShield 구조가 참고할 만합니다. **한계 및 감점:** 최소 구성인 minimal 프로필도 `~/.claude`에 파일 435개를 복사하고 core 단계부터 훅 28개를 일괄 병합하며 AgentShield가 한국어 인젝션과 표준 입력 유출을 놓쳤습니다. | **추천:** `--dry-run`으로 구조를 보고 필요한 스킬 2~3개만 프로젝트에 복사할 때**비추천:** 프로필 일괄 설치로 홈 설정 전체를 덮어쓸 때 |
| C | **[agency-agents](2026-12-01-agency-agents.html)** [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) 스타 172,418, MIT 품질 동일, 비용 증가 | **강점:** 순수 마크다운 문서 구성이라 필요한 역할 정의 1~2개만 골라 복사하기 쉽습니다. **한계 및 감점:** FE 구현 및 접근성 품질은 기준선과 완전히 동일한데 코드 길이 45%, 소요 시간 49%, 토큰 18%만 늘었으며 전체 283개 중 266개에 `tools` 권한 제한이 없습니다. | **추천:** 비개발 직군(기획, 마케팅) 브레인스토밍 페르소나 1~2개만 골라 쓸 때**비추천:** FE 개발 품질 향상을 기대하거나 `install.sh`로 283개를 홈에 깔 때 |
| C | **[i-have-adhd](2026-12-04-i-have-adhd.html)** [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) 스타 64,067, MIT 상시 훅 비추천 | **강점:** 모든 응답 형식을 다음 행동 1줄, 예상 소요 시간, 남은 작업 목록으로 고정하는 동작은 확실히 작동합니다. **한계 및 감점:** 최신 모델은 기본 응답도 충분히 간결해 실익이 작고 질문 주제와 무관하게 남은 작업 목록을 기계적으로 반복하며 설치 문서가 에이전트 자가 설정 수정을 권합니다. | **추천:** 장기 다중 턴 작업에서 필요할 때만 `/i-have-adhd`로 수동 호출할 때**비추천:** 매 세션 상시 훅으로 켜 두고 짧은 질의응답을 할 때 |
| C | **[Distilly](2026-12-01-distilly.html)** [titanwings/distilly](https://github.com/titanwings/distilly) 스타 26,970, MIT 문서 및 코드 정리프라이버시 [높음] | **강점:** 본인이 작성한 문서와 업무 기록을 바탕으로 개인 작업 프로필 스킬을 추출하는 파이프라인 구상 자체는 정돈돼 있습니다. **한계 및 감점:** 당사자 동의나 고지 없이 동료의 Slack 비공개 채널, DM, Lark 1대1 대화를 수집해 `You are {name}` 형식의 1인칭 사칭 스킬을 생성하는 심각한 개인정보 및 윤리 문제가 있습니다. | **추천:** 본인 소유 공개 문서만으로 내 개인 Work 프로필을 실험할 때**비추천:** 동료, 타인의 메신저 대화를 수집해 페르소나를 만들 때(강력 비추천) |

#### 미소개 개발 워크플로, 규율, 페르소나 스킬 강자 및 대안 3종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[GitHub Spec Kit](https://github.com/github/spec-kit)** `github/spec-kit` | 스타 154,370 MIT, 최근 푸시 2026-12-07 | GitHub 공식 스펙 주도 개발(SDD) 도구 모음으로 `constitution→specify→plan→tasks→implement` 단계별 검증 게이트를 30종 이상 에이전트에서 표준화합니다. |
| 미소개 강자 S급 | **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** `Fission-AI/OpenSpec` | 스타 76,625 MIT, 최근 푸시 2026-12-07 | 기존 운영 코드베이스 변경 사항을 가벼운 델타 명세(`propose→apply→sync→archive`) 단위로 관리해 Superpowers나 Spec Kit보다 일상 작업 오버헤드가 낮습니다. |
| 미소개 대안 A급 | **[BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)** `bmad-code-org/BMAD-METHOD` | 스타 56,326 MIT, 최근 푸시 2026-12-07 | 단순 역할 프롬프트 모음인 `agency-agents`와 달리 기획, 아키텍처, 개발, QA 단계별 산출물 인계 규약을 구조화된 워크플로로 연결합니다. |

## 8. 코드 이해, 리뷰, 레거시 현대화, 9종 및 미소개 4종

구현 전 계획 및 diff 검토, 규칙 기반 코드 리뷰, 정적 React 진단, 코드베이스 지식 그래프 및 지도 생성, 번들 역공학, 레거시 이관 도구입니다. Fieldbook 소개 9종 가운데 계획 검수용 Plannotator, 위임형 리뷰 Open Code Review, 기능 지도 Floorplan, 2인 명세 검증 Elephant-Goldfish 등 영역별 A티어가 확인됐으나 LSP 심볼 탐색기 Serena와 Rust AST 구조 치환기 ast-grep 같은 미소개 S급 기반 도구를 함께 갖춰야 빈틈이 메워집니다.

*[그림] 그림 10. 카테고리 8 코드 이해, 리뷰, 레거시 현대화 9종과 미소개 강자 및 대안 4종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Serena스타 32,040](https://github.com/oraios/serena)[미소개 강자ast-grep스타 17,003](https://github.com/ast-grep/ast-grep)

A추천

[Plannotator스타 15,966](2026-12-01-plannotator.html)[Open Code Review스타 57,555](2026-12-01-open-code-review.html)[Floorplan스타 7,392](2026-12-01-floorplan.html)[Understand-Anything스타 95,050](2026-12-01-understand-anything.html)[Elephant-Goldfish Model스타 24,316](2026-12-01-elephant-goldfish-model.html)[미소개 강자Repomix스타 29,719](https://github.com/yamadashy/repomix)[미소개 대안PR-Agent스타 16,940](https://github.com/The-PR-Agent/pr-agent)

B특수

[React Doctor스타 15,288](2026-12-04-react-doctor.html)[Craft Anything스타 50,044](2026-12-01-craft-anything.html)[rea스타 485,354](2026-12-01-rea.html)

C보류

[Legacy Modernization Agents스타 237](2026-12-01-legacy-modernization-agents.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Plannotator](2026-12-01-plannotator.html)** [backnotprop/plannotator](https://github.com/backnotprop/plannotator) 스타 15,966, MIT/Apache-2.0 Jina 전송, Auto-accept | **강점:** 코드 작성 전 에이전트 실행 계획과 diff에 브라우저에서 줄 단위 주석을 달아 반려, 재비교, 승인하는 검수 흐름이 직관적입니다. **한계 및 감점:** 승인 후 기본 모드가 `Auto-accept Edits`로 열려 있고 내부 URL도 외부 Jina Reader(`r.jina.ai`)로 전송하며 실행 통계 ping이 기본 활성 상태입니다. | **추천:** 코드를 짜기 전 사람이 설계, diff를 정밀 검수할 때(`PLANNOTATOR_JINA=0`, Manual 모드)**비추천:** 기본값 확인 없이 사내 URL 주석이나 자동 승인 모드를 그대로 누를 때 |
| A | **[Open Code Review](2026-12-01-open-code-review.html)** [alibaba/open-code-review](https://github.com/alibaba/open-code-review) 스타 57,555, Apache-2.0 셸 키 자동 탐색 | **강점:** LLM 호출 없이 lock 파일, 빌드 산출물, 테스트, 비밀값, 바이너리를 결정적으로 걸러낸 뒤 팀 규칙에 맞춰 로컬 코딩 에이전트에 리뷰를 위임합니다. **한계 및 감점:** 별도 설정이 없으면 `~/.zshrc` 등 셸 설정 파일 안의 API 키까지 자동 탐색하며 내장 점검 규칙이 LLM 프롬프트 기반이라 실행마다 편차가 있습니다. | **추천:** 이미 쓰는 Claude Code, Codex에 팀 코드 리뷰 대상 선별과 규칙 기준을 붙일 때**비추천:** 결정적 정적 분석(SAST)을 대체하거나 키 격리 없이 전체 모드를 돌릴 때 |
| A | **[Floorplan](2026-12-01-floorplan.html)** [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan) 스타 7,392, MIT JSP 수동 보완 필요 | **강점:** 무거운 의존성 없이 0.1초 정적 스캔으로 저장 동작이 빠진 폼이나 빈 로그인 핸들러 등 실제 화면 구성을 평이한 용어의 대화형 지도로 그려 줍니다. **한계 및 감점:** 레거시 `<script src>` 전역 참조나 JSP 파일 간 연결은 파서가 추적하지 못해 에이전트가 수동으로 보완해야 합니다. | **추천:** 낯선 레거시 화면의 큰 그림과 이관 기능 목록 초안을 빠르게 뽑을 때**비추천:** 함수, 심볼 단위의 정밀 호출 그래프가 필요할 때(→Understand-Anything/Serena) |
| A | **[Understand-Anything](2026-12-01-understand-anything.html)** [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) 스타 95,050, MIT JSP 파서 부재 | **강점:** 계층, 파일, 함수 단위 지식 그래프와 단계별 코드 해설 투어를 제공하는 React 대시보드 구성이 신규 인력 온보딩에 적합합니다. **한계 및 감점:** JSP, HTML, CSS 파서가 없고 시맨틱 검색이라 부르는 기능이 단순 퍼지 문자열 검색과 같았으며 `--auto-update` 훅이 확인 없는 자동 갱신을 지시합니다. | **추천:** 신규 입사자 온보딩이나 모던 TS/JS 서브폴더 구조 파악 대시보드를 만들 때**비추천:** import 없는 레거시 JSP/HTML 거대 저장소 전체를 한 번에 돌릴 때 |
| A | **[Elephant-Goldfish Model](2026-12-01-elephant-goldfish-model.html)** [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) 스타 24,316, Apache-2.0 문서 및 코드 정리11~13만 토큰/라운드 | **강점:** 이전 대화 맥락을 모르는 독립 서브에이전트(Goldfish)가 명세서만 읽고 교차 검토해 1라운드 누락 3/3과 2라운드 재조회 버그까지 찾아냈습니다. **한계 및 감점:** 라운드당 2~4분과 11~13만 토큰이 소모되고 종료 조건인 2회 연속 무결점에 도달하기 어려우며 별도 격리 없이는 상위 CLAUDE.md 문맥이 섞여 들어갑니다. | **추천:** as-is 동작 보존이 필수인 고위험 화면 이관, 핵심 스펙 사전 검증**비추천:** 일반 CRUD 기능이나 리뷰 결과를 취사선택할 사람 없이 자동 루프를 돌릴 때 |
| B | **[React Doctor](2026-12-04-react-doctor.html)** [millionco/react-doctor](https://github.com/millionco/react-doctor) 스타 15,288, Modified MIT 보안 [높음], 강제전송 | **강점:** 907개 정적 규칙으로 소규모 React 앱을 1초 안에 검사해 의도적으로 심어 둔 안티패턴 7/9를 정확히 짚어냈습니다. **한계 및 감점:** 기본 실행마다 로컬 경로, 커밋 SHA, 진단 내역을 외부 점수 API로 전송하며 일반 `NO_TELEMETRY=1` 환경변수로는 꺼지지 않아 `--no-score` 지정이 필수이고 100점 화면이 91점 화면보다 실제 접근성이 낮았습니다. | **추천:** `--no-score --no-supply-chain`으로 전송을 막고 1초 React 안티패턴 보조 체크로 쓸 때**비추천:** 점수 100점을 품질 지표로 삼거나 사내 레포에서 기본 플래그 그대로 돌릴 때 |
| B | **[Craft Anything](2026-12-01-craft-anything.html)** [storytold/craft-anything](https://github.com/storytold/craft-anything) 스타 50,044, MIT/Apache-2.0 PATH 밖 Codex 실행 | **강점:** 도구 호출 2회만으로 화면 너비별 원본 스크린샷, 디자인 토큰, 반응형 분기점, 실패 네트워크 요청을 일괄 수집합니다. **한계 및 감점:** 핵심 재구현 기능인 `rebuild`가 에이전트 로그인 단계에서 막혔고 PATH 바깥 ChatGPT.app 내부 Codex 바이너리까지 찾아 실행하며 별도 OS 샌드박스가 없습니다. | **추천:** 레거시 화면을 이관하기 전 너비별 as-is 측정, 조사 도구로만 쓸 때**비추천:** 원클릭 자동 재구현(`rebuild`)이나 격리된 보안 실행을 기대할 때 |
| B | **[rea](2026-12-01-rea.html)** [morluto/rea](https://github.com/morluto/rea) 스타 485,354, MIT 느림, 캐시 7일 잔류 | **강점:** 소스맵이 없는 프로덕션 React 번들에서 숨겨진 라우트 7/7을 찾아내고 소스맵이 남아 있으면 원본 파일 39개를 복원해 배포 전 노출 점검에 유용합니다. **한계 및 감점:** 320KB 규모 번들 분석에 32~44초가 걸리고 중간 산출물이 최대 194MB까지 커지며 단일 번들 내 `fetch`와 WebSocket 엔드포인트는 추출하지 못했습니다. | **추천:** 소스를 분실한 레거시 번들 분석이나 배포 전 소스맵, 키 유출 감사**비추천:** 일상적인 소스 보유 프로젝트 코드 이해 |
| C | **[Legacy Modernization Agents](2026-12-01-legacy-modernization-agents.html)** [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) 스타 237, MIT 문서 및 코드 정리무인증 포털, 문서정리 | **강점:** 의존 간선은 정적 파서에, 통과 판정은 결정적 게이트에, 해설만 모델에 맡기는 이관 아키텍처와 SHA-256 증적 설계는 참고할 가치가 높습니다. **한계 및 감점:** .NET 10, Docker, COBOL 전용의 무거운 구성이고 핵심 테스트 생성기가 미구현 상태이며 `ListenAnyIP` 무인증 포털 노출과 전역 copilot 자동 설치 위험이 있습니다. | **추천:** 대규모 레거시 이관 파이프라인의 파서+게이트 아키텍처 설계 문서 참고용**비추천:** FE 팀이나 일반 웹 앱에 그대로 설치해 돌릴 도구 |

#### 미소개 코드 이해, 리뷰, 레거시 현대화 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Serena](https://github.com/oraios/serena)** `oraios/serena` | 스타 32,040 MIT 등, 최근 푸시 2026-12-04 | 단순 텍스트 grep이나 LLM 추측 대신 실제 Language Server(LSP) 기반으로 심볼 정의, 참조 위치, 이름 변경을 정확히 처리해 토큰 소모와 환각을 함께 줄입니다. |
| 미소개 강자 S급 | **[ast-grep](https://github.com/ast-grep/ast-grep)** `ast-grep/ast-grep` | 스타 17,003 MIT, 최근 푸시 2026-12-07 | Rust 기반 Tree-sitter 구문 트리 검색 및 일괄 코드 치환 도구로 대규모 레거시 변환에서 비결정적인 LLM 수정을 토큰 비용 없는 결정적 규칙 변환으로 대체합니다. |
| 미소개 강자 A급 | **[Repomix](https://github.com/yamadashy/repomix)** `yamadashy/repomix` | 스타 29,719 MIT, 최근 푸시 2026-12-06 | 저장소 전체 코드를 토큰 수 계산, Secretlint 비밀값 마스킹, Tree-sitter 시그니처 압축과 함께 단일 컨텍스트 파일로 묶어 주며 MCP 서버도 내장하고 있습니다. |
| 미소개 대안 A급 | **[PR-Agent](https://github.com/The-PR-Agent/pr-agent)** `The-PR-Agent/pr-agent` | 스타 16,940 MIT, 최근 푸시 2026-12-07 | GitHub, GitLab, Bitbucket PR에 변경 요약, 줄 단위 코드 리뷰, 추가 테스트 제안을 CI 파이프라인에서 자동으로 등록하는 오픈소스 PR 리뷰 도구입니다. |

## 9. 에이전트 오케스트레이션 및 터미널 워크스페이스, 9종 및 미소개 5종

복수의 코딩 에이전트를 Git 워크트리와 터미널 단위로 지휘하는 데스크톱 IDE 및 TUI, 의존성 작업 그래프, TypeScript 에이전트 프레임워크, 웹 화면 조작 및 자기최적화 하니스입니다. 통합 데스크톱 워크스페이스는 전권 우회 플래그 해제를 전제로 Orca가 S티어를 받았고 경량 원격 세션 관리는 Herdr, TypeScript 백엔드 프레임워크는 Mastra가 앞섰습니다. 터미널 코딩 에이전트 본체인 OpenCode와 상용 수준 상태 그래프 엔진인 LangGraph 및 OpenHands는 미소개 S급 후보입니다.

*[그림] 그림 11. 카테고리 9 에이전트 오케스트레이션 및 터미널 워크스페이스 9종과 미소개 강자 및 대안 5종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Orca스타 158,574](2026-12-06-rex-orca-herdr.html)[미소개 강자OpenCode스타 231,633](https://github.com/anomalyco/opencode)[미소개 강자LangGraph스타 45,965](https://github.com/langchain-ai/langgraph)

A추천

[Herdr스타 53,866](2026-12-02-orca-herdr.html)[Mastra스타 30,067](2026-12-01-mastra.html)[Beads스타 29,374](2026-12-04-beads.html)[Harness²스타 27,238](2026-12-06-harness2.html)[미소개 강자OpenHands스타 95,092](https://github.com/OpenHands/OpenHands)[미소개 대안Vibe Kanban스타 28,935](https://github.com/BloopAI/vibe-kanban)[미소개 대안Pydantic AI스타 21,584](https://github.com/pydantic/pydantic-ai)

B특수

[ThinkRail스타 8,516](2026-12-01-thinkrail.html)[OpenAgents스타 4,525](2026-12-01-openagents.html)[page-agent스타 29,783](2026-12-01-page-agent.html)

C보류

[Paperclip스타 118,599](2026-12-01-paperclip.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Orca](2026-12-06-rex-orca-herdr.html)** [stablyai/orca](https://github.com/stablyai/orca) 스타 158,574, MIT 전권 플래그 OFF 필수 | **강점:** 워크트리 분리, 멀티 에이전트 지휘, 인라인 AI Diff 주석, 내장 브라우저 Design Mode, 22종 훅, 310개 CLI 명령까지 FE 개발에 필요한 도구가 한 곳에 통합돼 있습니다. **한계 및 감점:** Electron 기반이라 메모리 점유량(코어 1.04GB, 실사용 2.42GB)이 크고 신규 설치 기본값으로 켜져 있는 에이전트 전권 우회 플래그(`--dangerously-skip-permissions`)와 PostHog 텔레메트리를 먼저 꺼야 합니다. | **추천:** 로컬 장비에서 코딩 에이전트 2~5개와 PR, Diff, 브라우저 검수를 한 화면에서 지휘할 때**비추천:** 저사양 원격 Linux SSH 서버나 가벼운 터미널 세션 유지 기능만 필요할 때(Herdr 권장) |
| A | **[Herdr](2026-12-02-orca-herdr.html)** [herdrdev/herdr](https://github.com/herdrdev/herdr) 스타 53,866, Apache-2.0 앱 통계 기본 ON | **강점:** 19.8MB 크기 Rust TUI(데스크톱 앱 211MB)로 로컬 터미널, 원격 SSH, 모바일 어디서든 에이전트 세션을 유지하고 권한 대기 및 작업 완료 알림을 전달합니다. **한계 및 감점:** 데스크톱 앱의 사용 통계 전송이 기본 활성 상태이고 Orca 내부 터미널에서 중첩 실행하면 단축키 접두어와 우클릭 메뉴가 충돌합니다. | **추천:** 원격 SSH 서버 장기 에이전트 세션 관리나 가벼운 오픈소스 터미널 매니저가 필요할 때**비추천:** Diff 리뷰, 내장 브라우저, PR 워크플로까지 한 번에 원할 때(→Orca) |
| A | **[Mastra](2026-12-01-mastra.html)** [mastra-ai/mastra](https://github.com/mastra-ai/mastra) 스타 30,067, Apache-2.0/EE LAN 노출, 호스트명 전송 | **강점:** TypeScript 코드로 에이전트, 워크플로, RAG, 평가, MCP를 일관되게 선언하고 로컬 Studio 화면에서 Zod 스키마 기반 입력 폼으로 즉시 시험할 수 있습니다. **한계 및 감점:** CLI가 로컬 호스트명 원문을 PostHog로 기본 전송하며 `mastra dev` 개발 서버가 모든 LAN 인터페이스에 열리므로 `MASTRA_HOST=localhost` 설정이 필수입니다. | **추천:** TypeScript/FE 팀이 제품 안에 에이전트, 워크플로 백엔드를 직접 구축할 때**비추천:** Python ML/LangGraph 생태계가 주력이거나 보안 기본값 튜닝 없이 dev 서버를 띄울 때 |
| A | **[Beads](2026-12-04-beads.html)** [gastownhall/beads](https://github.com/gastownhall/beads) 스타 29,374, MIT 기본 init 광범위 수정 | **강점:** 내장 Dolt DB와 Git 동기화로 `ready` 및 `blocked` 의존성 작업 그래프를 세션 간에 정확히 인계하며 `--stealth` 옵션으로 대상 저장소를 깨끗하게 유지합니다. **한계 및 감점:** 옵션 없는 기본 `bd init` 실행 시 묻지 않고 AGENTS.md, CLAUDE.md, 3종 에이전트 훅을 생성해 커밋하며 익명 지표 수집이 켜져 있습니다. | **추천:** 여러 세션, 에이전트가 의존성 있는 장기 태스크를 나눠 이어 갈 때(`--stealth` 필수)**비추천:** 단발 작업이나 기본 `bd init`을 그대로 실행해 팀 Git 이력을 오염시킬 때 |
| A | **[Harness²](2026-12-06-harness2.html)** [google-research/harness2](https://github.com/google-research/harness2) 스타 27,238, Apache-2.0 8세션 고비용, 샌드박스 우회 | **강점:** 외부 런타임 의존성 0개와 테스트 70/70 통과, 4중 정답 유출 차단 구조로 정해진 채점기가 없는 개방형 업무의 에이전트 하니스를 반복 개선합니다. **한계 및 감점:** 최소 설정인 `k=1`에서도 과제당 세션 8개가 실행되어 비용과 지연이 크고 Codex 실행기가 샌드박스 우회 플래그를 사용합니다. | **추천:** 채점기, 정답이 없는 고가치 전문 업무(법무, 재무, 문서) 하네스를 오프라인 배치로 연마할 때**비추천:** 정답 데이터, 자동 지표가 있거나 저지연 실시간 추론이 필요할 때 |
| B | **[ThinkRail](2026-12-01-thinkrail.html)** [JetBrains/thinkrail](https://github.com/JetBrains/thinkrail) 스타 8,516, Apache-2.0 문서 및 코드 정리통계 완전차단 불가, 문서정리 | **강점:** 작업 단위별 worktree 격리와 코드 옆에 설계 의도를 `SPEC.md` 그래프로 기록하는 JetBrains 인큐베이터의 구조가 정돈돼 있습니다. **한계 및 감점:** pi 에이전트 위주로 설계됐고 PostHog EU 서버로 전송되는 기본 이벤트와 오류 보고를 완전히 끄는 설정이 없으며 문서와 코드 분석으로만 확인했습니다. | **추천:** pi 에이전트 사용자나 `SPEC.md` 그래프 규칙을 자기 워크플로에 차용할 때**비추천:** Claude Code 주력 팀이나 텔레메트리 완전 차단이 필요한 사내 환경 |
| B | **[OpenAgents](2026-12-01-openagents.html)** [openagents-org/openagents](https://github.com/openagents-org/openagents) 스타 4,525, Apache-2.0/MIT 문서 및 코드 정리보안 [높음], 문서정리 | **강점:** 아웃바운드 HTTPS 연결만 사용해 로컬 인바운드 포트를 열지 않으며 `SECURITY.md` 문서에 권한 경계를 명확히 기재했습니다. **한계 및 감점:** 커넥터가 로컬 Claude Code를 `--dangerously-skip-permissions` 플래그로 실행해 원격 스레드 메시지가 곧바로 무승인 명령 실행으로 이어지며 워크스페이스 토큰을 SKILL.md에 평문으로 기록합니다. | **추천:** 팀 공용 셀프호스팅 스레드에서 엄격한 승인, plan 정책을 먼저 잠그고 시험할 때**비추천:** 개인 개발자나 기본 execute 모드로 사내 코드를 연결할 때 |
| B | **[page-agent](2026-12-01-page-agent.html)** [alibaba/page-agent](https://github.com/alibaba/page-agent) 스타 29,783, MIT 데모 외부전송, 가드무시 | **강점:** 스크립트 태그 한 줄만 추가하면 기존 소스 수정 없이 레거시 관리자 화면에 자연어 검색, 8개 필드 폼 입력, 표 조회 에이전트를 붙일 수 있습니다. **한계 및 감점:** 기본 제공되는 무료 데모 번들이 화면 DOM 전체와 입력값을 중국 본토 서버로 전송하며 자연어 금지 지시는 무시되므로 위험 버튼에 직접 비활성 HTML 속성을 달아야 합니다. | **추천:** 자체 LLM 엔드포인트+`data-page-agent-not-interactive` 가드로 사내 레거시 도우미를 붙일 때**비추천:** 무료 데모 번들을 실제 업무 화면에 꽂거나 캔버스 차트, 페이지 새로고침 폼을 다룰 때 |
| C | **[Paperclip](2026-12-01-paperclip.html)** [paperclipai/paperclip](https://github.com/paperclipai/paperclip) 스타 118,599, MIT 문서 및 코드 정리의도치 않은 자동실행 | **강점:** 여러 에이전트를 조직도, 목표, 예산 단위로 묶어 관리하는 React 대시보드 구성과 11초 내 로컬 기동 경험은 직관적입니다. **한계 및 감점:** 에이전트 등록 즉시 어댑터가 로컬 `claude`를 호출하고 스케줄러를 꺼 두어도 `todo` 항목 배정 즉시 담당 에이전트를 깨워 의도치 않은 코드 실행과 비용 차감이 발생합니다. | **추천:** 멀티 에이전트 조직도, 예산 UI 아이디어만 격리된 환경에서 구경할 때**비추천:** 실제 코드, 비용 계정이 연결된 환경에서 검증 없이 태스크를 배정할 때 |

#### 미소개 에이전트 오케스트레이션, 터미널 워크스페이스 강자 및 대안 5종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[OpenCode](https://github.com/anomalyco/opencode)** `anomalyco/opencode` | 스타 231,633 MIT, 최근 푸시 2026-12-07 | 멀티 모델 전환, LSP 통합, TUI 및 세션 공유를 갖춘 대표적인 오픈소스 터미널 코딩 에이전트로 워크스페이스 도구 위에서 실제로 코드를 작성하는 핵심 엔진입니다. |
| 미소개 강자 S급 | **[LangGraph](https://github.com/langchain-ai/langgraph)** `langchain-ai/langgraph` | 스타 45,965 MIT, 최근 푸시 2026-12-07 | 순환 상태 그래프, 영속 체크포인트 저장, 사용자 승인 대기와 재개를 안정적으로 지원하는 Python 및 JS 에이전트 오케스트레이션 표준 프레임워크입니다. |
| 미소개 강자 A급 | **[OpenHands](https://github.com/OpenHands/OpenHands)** `OpenHands/OpenHands` | 스타 95,092 MIT, 최근 푸시 2026-12-07 | 격리된 컨테이너 샌드박스 안에서 코드 편집, 터미널 명령, 웹 브라우저 조작을 자율 수행하는 셀프호스팅 소프트웨어 엔지니어링 에이전트 플랫폼입니다. |
| 미소개 대안 A급 | **[Vibe Kanban](https://github.com/BloopAI/vibe-kanban)** `BloopAI/vibe-kanban` | 스타 28,935 Apache-2.0, 최근 푸시 2026-12-05 | Claude Code, Codex, OpenCode 등 여러 에이전트를 칸반 보드와 개별 워크트리 단위로 병렬 실행하고 변경 diff를 한 화면에서 검토하는 경량 관리 도구입니다. |
| 미소개 대안 A급 | **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** `pydantic/pydantic-ai` | 스타 21,584 MIT, 최근 푸시 2026-12-07 | Pydantic 기반 입출력 타입 검증, 의존성 주입, 구조화 응답과 Temporal 및 DBOS 내구 실행 연동을 깔끔하게 묶어낸 Python 에이전트 프레임워크입니다. |

## 10. 에이전트 보안, 가드레일, 평가, 4종 및 미소개 4종

프롬프트 및 에이전트 회귀 평가와 레드팀 점검, 코드 보안 감사 스킬, 설치 전 스킬 정적 스캐너, 에이전트 아웃바운드 및 MCP 방화벽 4종입니다. 네 도구 모두 평가, 코드 감사, 사전 스캔, 네트워크 통제라는 서로 다른 보안 계층을 담당해 C티어는 없으나 단일 도구만으로 전체 위협을 막을 수는 없습니다. CI 회귀 평가용 Promptfoo와 네트워크 경계용 Pipelock에 미소개 S급인 Semgrep, DeepEval, Garak을 결합하는 다층 방어가 적합합니다.

*[그림] 그림 12. 카테고리 10 에이전트 보안 및 평가 8종과 카테고리 11 비용, 토큰, 게이트웨이 9종 통합 티어 보드입니다.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Promptfoo스타 27,889](2026-12-01-promptfoo.html)[미소개 강자Semgrep스타 18,246](https://github.com/semgrep/semgrep)[미소개 강자DeepEval스타 19,955](https://github.com/confident-ai/deepeval)

A추천

[Pipelock스타 1,029](2026-12-01-pipelock.html)[Trail of Bits Skills스타 8,634](2026-12-04-trailofbits-skills.html)[미소개 강자NVIDIA Garak스타 10,347](https://github.com/NVIDIA/garak)[미소개 대안NeMo Guardrails스타 7,658](https://github.com/NVIDIA-NeMo/Guardrails)

B특수

[SkillSpector스타 28,722](2026-12-04-skillspector.html)

C보류

해당 등급 없음

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Promptfoo](2026-12-01-promptfoo.html)** [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) 스타 27,889, MIT view 0.0.0.0 주의 | **강점:** 선언적 YAML 검증 규칙으로 프롬프트, 모델, 에이전트 회귀 테스트와 보안 레드팀 점검을 CI 파이프라인에 올리는 표준 CLI입니다. **한계 및 감점:** 결과 열람용 `promptfoo view` 서버가 모든 네트워크 인터페이스에 무인증으로 열리며 `DISABLE_TELEMETRY=1` 설정 시에도 수신 거부 알림 패킷 1건이 외부로 전송됩니다. | **추천:** LLM 기능이 들어간 FE/서비스의 CI 프롬프트 회귀 테스트와 레드팀 파이프라인**비추천:** 공용망에서 `promptfoo view` 웹 뷰어를 인증 없이 열어 둘 때 |
| A | **[Pipelock](2026-12-01-pipelock.html)** [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) 스타 1,029, Apache-2.0/ELv2 컨테이너 강제 필수 | **강점:** Go 단일 바이너리 프록시가 요청 URL, 본문, 헤더, MCP 인자 속 비밀값과 base64 인코딩 환경변수 유출을 차단하고 서명된 감사 영수증을 남깁니다. **한계 및 감점:** 프록시 설정을 우회하는 직접 소켓 연결은 막지 못하므로 컨테이너 네트워크 격리가 병행돼야 하며 한국어로 작성된 악성 도구 설명 오염은 탐지하지 못했습니다. | **추천:** 사내망 옆 컨테이너 환경에서 에이전트 아웃바운드, MCP 트래픽 검문소로 둘 때**비추천:** OS 네트워크 차단 없이 프록시 환경변수만으로 보안을 기대할 때 |
| A | **[Trail of Bits Skills](2026-12-04-trailofbits-skills.html)** [trailofbits/skills](https://github.com/trailofbits/skills) 스타 8,634, CC-BY-SA-4.0 CC-BY-SA, 명시호출 | **강점:** 스킬 이름을 직접 지정해 호출하면 Semgrep 정적 스캔과 `fp-check` 검증을 거쳐 후보 24건 중 실제 취약점 2건과 오탐 22건을 정확히 분리했습니다. **한계 및 감점:** 일반 보안 리뷰 요청에서는 기본 모델과 검출 수(12/12)가 같았고 구버전 규칙셋(`p/express` 등) 404 오류와 파일 경로 글로빙 누락 버그가 있습니다. | **추천:** 정적 스캔 증적과 `fp-check` 오탐 제거 절차가 필요한 집중 보안 감사 및 PR 검토**비추천:** 97개 스킬 전체를 일괄 설치해 일상 코드 리뷰 품질이 자동으로 높아지기를 기대할 때 |
| B | **[SkillSpector](2026-12-04-skillspector.html)** [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) 스타 28,722, Apache-2.0 오탐 과다, --no-llm 필수 | **강점:** 대상 스킬을 직접 실행하지 않고 정규식, AST, YARA, 데이터 흐름 정적 분석만으로 설치 전 위험 징후를 JSON 보고서로 남깁니다. **한계 및 감점:** 정상 스킬 235개 중 47개를 설치 금지로 판정할 만큼 오탐이 많고 전역 패키지 설치나 외부 원격 지시, 하드코딩 키 탐지 규칙이 비어 있으며 기본 LLM 분석 시 `build.nvidia.com`으로 파일이 전송됩니다. | **추천:** `--no-llm` 정적 모드로 외부 스킬 설치 전 1차 거르개(E2, TT3, BH3 확인)로 쓸 때**비추천:** 0~100 위험 점수만 믿고 통과/차단을 자동 판정할 때 |

#### 미소개 에이전트 보안, 가드레일, 평가 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Semgrep](https://github.com/semgrep/semgrep)** `semgrep/semgrep` | 스타 18,246 LGPL-2.1, 최근 푸시 2026-12-07 | 다언어 구문 트리 기반의 결정적 정적 보안 분석(SAST) 표준 도구로 에이전트 스킬이나 LLM 기반 리뷰의 비결정성과 누락을 보완합니다. |
| 미소개 강자 S급 | **[DeepEval](https://github.com/confident-ai/deepeval)** `confident-ai/deepeval` | 스타 19,955 Apache-2.0, 최근 푸시 2026-12-04 | Pytest 작성 방식 그대로 RAG 근거 충실도, 환각 여부, 에이전트 도구 호출 정확도, 다중 턴 일관성 등 50종 이상 지표를 단위 테스트로 검증하는 Python 평가 프레임워크입니다. |
| 미소개 강자 A급 | **[NVIDIA Garak](https://github.com/NVIDIA/garak)** `NVIDIA/garak` | 스타 10,347 Apache-2.0, 최근 푸시 2026-12-07 | LLM 탈옥, 프롬프트 인젝션, 민감 데이터 유출, 환각 취약점을 수백 종의 자동화 프로브로 점검하는 오픈소스 레드팀 스캐너입니다. |
| 미소개 대안 A급 | **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** `NVIDIA-NeMo/Guardrails` | 스타 7,658 Apache-2.0, 최근 푸시 2026-12-07 | Colang 규칙 언어를 바탕으로 입출력 검열, 주제 이탈 차단, 탈옥 방어, RAG 근거 대조 가드레일을 애플리케이션 런타임에 선언적으로 결합합니다. |

## 11. 비용, 토큰 최적화, 게이트웨이, 관측, 5종 및 미소개 4종

코딩 에이전트 세션 비용 대시보드, 멀티 LLM 및 MCP 게이트웨이, 터미널 멀티모달 AI CLI, 입출력 토큰 압축 프록시 5종입니다. 로컬 세션 비용 관측에서는 Go 단일 바이너리인 agentsview가 정확한 집계를 입증하며 S티어에 올랐습니다. 반면 토큰 압축 도구인 Headroom과 caveman은 핵심 오류 줄 유실이나 규칙 프롬프트 오버헤드 역전 한계가 드러나, Rust 기반 출력 압축기 RTK(스타 89k)와 게이트웨이 및 관측 표준인 LiteLLM, Langfuse가 우선 검토할 미소개 S급 대안입니다.

### 한눈에 보는 클릭형 티어 보드

S기본값

[agentsview스타 6,577](2026-12-01-agentsview.html)[미소개 강자RTK (Rust Token Killer)스타 89,060](https://github.com/rtk-ai/rtk)[미소개 강자LiteLLM스타 64,688](https://github.com/BerriAI/litellm)[미소개 강자Langfuse스타 38,329](https://github.com/langfuse/langfuse)

A추천

[Bifrost스타 10,135](2026-12-01-bifrost.html)[vercel-labs/ai-cli스타 960](2026-12-06-vercel-ai-cli.html)[미소개 대안ccusage스타 19,775](https://github.com/ccusage/ccusage)

B특수

[Headroom스타 81,227](2026-12-01-headroom.html)

C보류

[caveman스타 124,757](2026-12-04-caveman.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 및 Fieldbook 글 | 티어 배정 근거: 실측 강점 및 한계 | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[agentsview](2026-12-01-agentsview.html)** [kenn-io/agentsview](https://github.com/kenn-io/agentsview) 스타 6,577, MIT 인사이트 CLI 호출 주의 | **강점:** Go 단일 바이너리로 Claude Code와 Codex 세션 이력 및 캐시 읽기/쓰기 비용을 로컬 SQLite 대시보드에 수동 계산과 오차 없이 집계합니다(`[try]`). **한계 및 감점:** 대시보드 내 한국어 검색이 조사가 붙은 어절을 놓치고 대화 원문 화면에 비밀값 마스킹이 없으며 인사이트 요약 버튼이 로컬 `claude` CLI를 직접 실행합니다. | **추천:** 여러 코딩 에이전트의 실제 토큰, 캐시 비용과 세션 품질을 로컬에서 한눈에 볼 때**비추천:** 사내 공용 웹에 인증 없이 띄우거나 LLM 트레이싱 백엔드(→Langfuse)가 필요할 때 |
| A | **[Bifrost](2026-12-01-bifrost.html)** [maximhq/bifrost](https://github.com/maximhq/bifrost) 스타 10,135, Apache-2.0 보안 [높음], 평문로그 | **강점:** Go 단일 바이너리로 멀티 LLM 가중치 분산, 장애 폴백, 예산 상한, 응답 캐시, MCP 게이트웨이 기능을 갖추고 기존 SDK에서 `baseURL`만 바꾸면 바로 연결됩니다. **한계 및 감점:** 관리자 화면에 로그인된 브라우저에서 다른 로컬 포트 웹페이지가 관리 API를 호출해 42자 가상 키 전체를 읽을 수 있는 보안 취약점과 365일 평문 로그 기본값이 확인됐습니다. | **추천:** 암호화와 출처 검증 및 로그 마스킹 설정을 직접 잠근 뒤 경량 Go 바이너리로 팀 LLM 게이트웨이를 운영할 때**비추천:** 기본 설정 그대로 관리자 세션을 열어 두거나 100개 이상 모델 공급자 연동이 필요할 때(LiteLLM 권장) |
| A | **[vercel-labs/ai-cli](2026-12-06-vercel-ai-cli.html)** [vercel-labs/ai-cli](https://github.com/vercel-labs/ai-cli) 스타 960, Apache-2.0(파일누락) Gateway 강제 종속 | **강점:** 런타임 의존성 4개, 61ms 기동 속도, 테스트 399/399 통과로 이미지 및 영상 셸 파이프라인과 `ai decide` 확률 분기, `ai mcp` 미디어 서버 구성이 간결합니다. **한계 및 감점:** Vercel AI Gateway 전용 구조라 로컬 Ollama나 개별 공급자 API 키 직접 연결(BYOK)이 불가능하며 `text`와 `audio` 명령이 `BASE_URL` 설정을 무시하고 비스트리밍으로만 동작합니다. | **추천:** Vercel AI Gateway 계정으로 CI, 셸에서 멀티모달 생성과 타입드 분기를 돌릴 때**비추천:** 로컬 Ollama나 OpenAI, Anthropic 직접 키(BYOK)로 터미널 AI를 쓸 때 |
| B | **[Headroom](2026-12-01-headroom.html)** [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) 스타 81,227, Apache-2.0 에러 줄 소실 위험 | **강점:** 대용량 JSON 응답을 93% 압축하면서도 결제 실패나 음수 금액 같은 이상치 행을 보존하고 생략된 원문을 해시 키로 다시 조회하는 구조가 정교합니다. **한계 및 감점:** Vite 빌드 실패 로그에서 실제 원인 줄이 잘려 나가고 tsc 오류 8개가 복원 해시 없이 유실됐으며 원문 DB 평문 저장과 익명 상태 비콘 전송이 기본 활성 상태입니다. | **추천:** 구조화된 대형 API JSON 응답 토큰을 줄이고 `retrieve` 경로를 반드시 붙일 때**비추천:** 빌드, 컴파일, 테스트 에러 로그를 무검증 압축할 때(→RTK 비교 권장) |
| C | **[caveman](2026-12-04-caveman.html)** [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) 스타 124,757, Apache-2.0 입력 +3,600토큰 역전 | **강점:** 출력 설명 문장 길이를 절반 수준으로 줄이면서도 요청한 필수 항목 9개를 빠짐없이 유지했고 동봉된 프록시가 빌드 오류 핵심 줄을 보존했습니다. **한계 및 감점:** 압축 지침과 스킬 목록 자체가 매 호출 입력에 약 3,600토큰을 추가해 전체 비용 절감 효과가 뒤집혔으며 한국어 질문에 영어로 답하는 현상이 발생했습니다. | **추천:** 토큰 요금 절감이 아니라 화면에 찍히는 답변 문장 길이를 줄이는 목적으로 단일 말투 스킬만 켤 때**비추천:** 실질적인 API 비용 절감이나 일관된 한국어 응답 유지가 필요한 환경 |

#### 미소개 비용, 토큰 최적화, 게이트웨이, 관측 강자 및 대안 4종

| 구분 | 오픈소스 및 GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk)** `rtk-ai/rtk` | 스타 89,060 Apache-2.0, 최근 푸시 2026-12-07 | 코딩 에이전트가 실행하는 셸, git, 빌드, 테스트 표준 출력을 Rust 단일 바이너리로 60~90% 압축해 Headroom의 오류 줄 유실과 caveman의 입력 오버헤드 한계를 해결합니다. |
| 미소개 강자 S급 | **[LiteLLM](https://github.com/BerriAI/litellm)** `BerriAI/litellm` | 스타 64,688 MIT+EE, 최근 푸시 2026-12-07 | Rust 코어와 Python SDK 기반으로 100개 이상 LLM 공급자 단일 규격 연동, 가상 키 발급, 예산 통제, 자동 폴백, 호출량 제한을 제공하는 오픈소스 AI 게이트웨이 표준입니다. |
| 미소개 강자 S급 | **[Langfuse](https://github.com/langfuse/langfuse)** `langfuse/langfuse` | 스타 38,329 MIT+EE, 최근 푸시 2026-12-07 | 에이전트 단계별 실행 트레이스, 프롬프트 버전 관리, 모델별 비용 집계, 평가 데이터셋 연동을 자체 호스팅으로 구축할 수 있는 대표적인 오픈소스 LLM 관측 플랫폼입니다. |
| 미소개 대안 A급 | **[ccusage](https://github.com/ccusage/ccusage)** `ccusage/ccusage` | 스타 19,775 MIT, 최근 푸시 2026-12-07 | 별도 대시보드 서버 설치 없이 `npx ccusage` 명령 한 줄로 로컬에 쌓인 Claude Code 및 Codex JSONL 로그에서 일별, 세션별 토큰과 환산 비용을 즉시 출력합니다. |

## Fieldbook 116편 전수 실측에서 반복 확인된 6대 보안 및 기본값 함정

11개 카테고리 전체 실측 기록을 교차 집계해 보면 스타 10만에서 30만 개를 기록한 유명 오픈소스들이 S티어에서 탈락한 원인은 일정했습니다. 핵심 기능 부족이 아니라 편의성을 앞세워 열어 둔 위험한 기본 설정과 영어권 단일 언어 가정 때문이었습니다.

*[그림] 그림 13. Fieldbook 전수 실측에서 반복 확인된 6대 보안, 기본값, 한국어 함정과 도입 전 필수 방어 점검표입니다.*

1. **`0.0.0.0` 무인증 서버 바인딩 및 로컬 CSRF 노출, 8종 이상:** `Transitions.dev` Refine(`:7331`, `CORS: *`), `Hindsight`, `LightRAG`, `Promptfoo view`, `OpenDataLoader PDF` 하이브리드 서버, `Mastra dev`, `Bifrost` 관리 API 등 다수 로컬 도구가 동일 네트워크 외부 기기나 브라우저 다른 탭에서 인증 없이 호출 가능한 상태였습니다.
2. **권한 승인 우회 플래그 자동 부착, 6종 이상:** `Orca` 초기 기본값, `Transitions.dev` Refine, `Open Design`, `OpenAgents`, `Impeccable` live Apply, `Harness²` Codex 실행기가 `--dangerously-skip-permissions` 계열 전권 플래그를 기본값이나 자동 감지 조건으로 붙였습니다.
3. **사용자 홈 설정과 훅 무단 덮어쓰기 및 전역 설치, 14종 이상:** 읽기 전용 검사 명령처럼 보이는 `transitions-agent scan`이 실제로는 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 수정했고 `gstack`, `ECC`, `claude-mem`, `Beads`, `deja --auto` 등이 사용자 홈 설정과 에이전트 훅을 폭넓게 변경했습니다.
4. **기본 활성 텔레메트리와 외부 API 무고지 전송, 16종 이상:** 특히 `React Doctor`는 `REACT_DOCTOR_NO_TELEMETRY=1` 환경변수를 지정해도 로컬 경로와 커밋 SHA를 외부 점수 서버로 전송해 `--no-score` 플래그가 필수였고 `Plannotator`는 내부망 URL도 외부 Jina Reader로 전달했습니다.
5. **비밀값, 인증 쿠키, 프롬프트 원문 평문 저장, 10종 이상:** 에이전트 메모리, 브라우저 자동화, 프록시 도구 대다수가 API 키나 `HttpOnly` 세션 쿠키를 마스킹 없이 로컬 DB 및 JSON 파일에 평문으로 남겼으며 기본 설정에서 비밀값 9/10을 가려낸 `deja-vu`가 드문 모범 사례였습니다.
6. **한국어 및 CJK 토크나이저, 임베딩, 줄바꿈 결함, 15종 이상:** `Orama` 기본 토크나이저의 한글 검색 0/16건, `Mem0`와 `Hindsight`의 한국어 대화 영어 강제 저장, `Hallmark`와 `taste-skill`의 `word-break: keep-all` 누락, 스캔 PDF 한글 OCR 실패가 반복되어 국내 실무 투입 전 최소 3문장 한국어 검증이 필수입니다.

## 종합 결론 및 차기 심층 분석 1순위 미소개 강자 TOP 12

116편 전수 비교에서 확인한 AI 및 FE 오픈소스 생태계의 성숙도는 영역별로 뚜렷이 갈립니다. **브라우저 테스트 및 검증(Playwright Test, Vitest, axe-core, chrome-devtools-mcp)**과 **컴포넌트 및 Generative UI(Storybook, Vercel UI SDK, json-render)** 영역은 즉시 실무 표준으로 쓸 수 있는 도구가 확립돼 있습니다. 반면 **에이전트 메모리, 워크플로 스킬, 토큰 압축** 영역은 과장된 홍보 수치와 무거운 전역 훅, 보안 허점이 뒤섞인 과도기이므로 가벼운 검증 도구(`deja-vu`, `Karpathy Skills`, `agentsview`)로 출발해 꼭 필요한 기능만 선별 추가하는 접근이 안전합니다.

*[그림] 그림 14. 왼쪽은 목적별 추천 스택 6종이며 오른쪽은 2026년 12월 GitHub 지표 기준 차기 Fieldbook 심층 분석 1순위 후보 TOP 12입니다.*

이번 교차 검증에서 정리한 미소개 오픈소스 42종 가운데 실무 활용도, 2026년 12월 최신 커밋 유지 여부, 기존 Fieldbook 분석 공백 보완 효과를 기준으로 추린 **차기 심층 실측 1순위 TOP 12** 목록입니다.

| 순위 | 오픈소스 및 GitHub | 카테고리 | 2026-12 지표 | 차기 실측 1순위 선정 이유 |
| --- | --- | --- | --- | --- |
| **1** | **[OpenCode](https://github.com/anomalyco/opencode)** `anomalyco/opencode` | 오케스트레이션, 워크스페이스 | 스타 231,633, MIT | 멀티 모델 전환, LSP 통합, TUI 및 세션 공유를 갖춘 대표적인 오픈소스 터미널 코딩 에이전트로 워크스페이스 도구 위에서 실제로 코드를 작성하는 핵심 엔진입니다. |
| **2** | **[GitHub Spec Kit](https://github.com/github/spec-kit)** `github/spec-kit` | 워크플로, 규율 스킬 | 스타 154,370, MIT | GitHub 공식 스펙 주도 개발(SDD) 도구 모음으로 `constitution→specify→plan→tasks→implement` 단계별 검증 게이트를 30종 이상 에이전트에서 표준화합니다. |
| **3** | **[Excalidraw](https://github.com/excalidraw/excalidraw)** `excalidraw/excalidraw` | 디자인QA, 다이어그램 | 스타 137,061, MIT | 사람과 AI 에이전트(MCP)가 동일한 JSON 캔버스를 함께 편집하고 어긋난 노드 위치와 라벨을 마우스로 즉시 다듬을 수 있어 자동 배치 깨짐 문제를 해결합니다. |
| **4** | **[Browser Use](https://github.com/browser-use/browser-use)** `browser-use/browser-use` | 브라우저, E2E, 테스트 | 스타 122,983, MIT | DOM 인덱싱과 비전 인식을 결합해 복잡한 다단계 웹 작업을 자율 수행하는 대표적인 오픈소스 브라우저 에이전트 프레임워크입니다. |
| **5** | **[RAGFlow](https://github.com/infiniflow/ragflow)** `infiniflow/ragflow` | 검색, RAG, 파싱 | 스타 95,278, Apache-2.0 | 심층 레이아웃 파싱, 시각적 청킹 편집, 문장별 원문 인용 하이라이트를 통합한 올인원 RAG 엔진으로 LightRAG와 PageIndex의 근거 확인 공백을 보완합니다. |
| **6** | **[RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk)** `rtk-ai/rtk` | 비용, 토큰, 게이트웨이 | 스타 89,060, Apache-2.0 | 코딩 에이전트가 실행하는 셸, git, 빌드, 테스트 표준 출력을 Rust 단일 바이너리로 60~90% 압축해 Headroom의 오류 줄 유실과 caveman의 입력 오버헤드 한계를 해결합니다. |
| **7** | **[MinerU](https://github.com/opendatalab/MinerU)** `opendatalab/MinerU` | 검색, RAG, 파싱 | 스타 84,841, Apache-2.0+ | LaTeX 수식, 다단 편집, 한국어와 중국어 등 CJK, 스캔 PDF OCR 정확도에서 Docling과 나란히 최상위권에 꼽히는 오픈소스 문서 파서입니다. |
| **8** | **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** `Fission-AI/OpenSpec` | 워크플로, 규율 스킬 | 스타 76,625, MIT | 기존 운영 코드베이스 변경 사항을 가벼운 델타 명세(`propose→apply→sync→archive`) 단위로 관리해 Superpowers나 Spec Kit보다 일상 작업 오버헤드가 낮습니다. |
| **9** | **[LiteLLM](https://github.com/BerriAI/litellm)** `BerriAI/litellm` | 비용, 토큰, 게이트웨이 | 스타 64,688, MIT+EE | Rust 코어와 Python SDK 기반으로 100개 이상 LLM 공급자 단일 규격 연동, 가상 키 발급, 예산 통제, 자동 폴백, 호출량 제한을 제공하는 오픈소스 AI 게이트웨이 표준입니다. |
| **10** | **[Penpot](https://github.com/penpot/penpot)** `penpot/penpot` | 디자인QA, 다이어그램 | 스타 63,267, MPL-2.0 | CSS Grid와 Flex 레이아웃, W3C 디자인 토큰, 표준 SVG를 네이티브로 다루는 오픈소스 디자인 도구로 상용 pen.dev와 달리 자체 서버 호스팅이 가능합니다. |
| **11** | **[Meilisearch](https://github.com/meilisearch/meilisearch)** `meilisearch/meilisearch` | 검색, RAG, 파싱 | 스타 60,158, MIT+EE | Rust 기반 고속 전문 및 벡터 하이브리드 검색 엔진으로 한국어와 CJK 토크나이징, 오타 허용, 패싯 검색을 별도 튜닝 없이 상용 수준으로 제공합니다. |
| **12** | **[LangGraph](https://github.com/langchain-ai/langgraph)** `langchain-ai/langgraph` | 오케스트레이션, 워크스페이스 | 스타 45,965, MIT | 순환 상태 그래프, 영속 체크포인트 저장, 사용자 승인 대기와 재개를 안정적으로 지원하는 Python 및 JS 에이전트 오케스트레이션 표준 프레임워크입니다. |

### 도입 전 반드시 실행할 안전 점검 3단계

어떤 티어의 오픈소스를 도입하더라도 아래 세 단계 사전 점검만 거치면 이번 전수 조사에서 확인된 보안 및 호환성 사고의 대부분을 예방할 수 있습니다.

```
# 1. 전역 설치·홈 설정 오염 방지를 위해 프로젝트 범위 또는 임시 HOME에서 먼저 시험
HOME="$(mktemp -d)" npx <tool> --help

# 2. 텔레메트리 비활성화 + 로컬 전용 바인딩 확인 (0.0.0.0·CORS * 금지)
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 HOST=127.0.0.1 <tool-command>

# 3. 한국어 3문장(조사·바꿔말하기·390px 줄바꿈) + 비밀값 마스킹 여부 5분 스모크 테스트
```

## 부록: 전수 조사 방법과 데이터 검증 기록

|  |  |
| --- | --- |
| 조사 기준일 | 2026-12-08 기준, Fieldbook `site/` 경로 내 2026-12-01부터 2026-12-07까지 발행된 전체 116편 |
| 분류 집계 | 전체 116편에서 개별 오픈소스 112종 도출(`pdf-parsers` 1편을 3종으로 분리, `orca-herdr` 및 `rex-orca-herdr` 2편을 Orca와 Herdr 2종으로 통합), 비공개 상용 2종(`pen.dev`, `Rex`) 및 개념/논문/벤치마크 5편 별도 분리 |
| 티어 산정 범위 | 4종 이상 모인 11개 핵심 카테고리 101종(직접 실행 검증 90종, 문서 및 코드 분석 11종), 4종 미만 4개 군 11종 별도 공개 |
| 티어 분포 | S티어 14종 13.9%, A티어 41종 40.6%, B티어 32종 31.7%, C티어 14종 13.9% |
| 미소개 대안 검증 | 42종 전체(미소개 강자 29종, 미소개 대안 13종) 대상 2026-12-08 시점 `gh api repos/<owner/repo>` 스타 수, SPDX 및 원문 LICENSE, 최근 푸시일 교차 확인 |
| 시각 자료 | 그림 1~14 전체 전수 집계 데이터 및 GitHub API 실측 수치 기반 자체 제작(Playwright Chromium 2배율 Retina PNG) |

```
# 전수 목록 추출 및 116편 100% 링크 무결성 검증
python3 tier_data.py                           # Categories >=4: 11, Ranked OSS: 101, Unfeatured: 42, Missing: 0
# 미소개 대안 42종 및 Fieldbook 주요 레포 실시간 GitHub API 조회 (2026-12-08)
gh api repos/<owner/repo> --jq '{full_name, stargazers_count, license: .license.spdx_id, pushed_at}'
# 14장 고해상도 인포그래픽 렌더링 (Playwright Chromium 2x DPR)
uv run --with playwright python render_charts.py
```
