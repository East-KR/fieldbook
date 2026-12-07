---
name: 2026-12-08-oss-tier-list
description: "원문 글: Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리. Fieldbook에 소개된 오픈소스를 용도별 카테고리로 나눠 S·A·B·C 티어로 정리하고, 함께 비교해야 할 미소개 강자 대안까지 한눈에 묶은 종합 가이드예요."
metadata:
  type: "article"
  title: "Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리"
  date: "2026-12-08"
  repo: "East-KR/fieldbook"
  tags: ["AI×FE", "에이전트", "에이전트 스킬", "에이전트 메모리", "디자인 시스템", "코드 리뷰", "에이전트 보안"]
  reading_minutes: 28
  byline: "github.com/East-KR/fieldbook 읽는 데 28분 2026-12-08 기준 · 전수 116편 · 11대 카테고리 101종 · 미소개 대안 42종"
  human_page: "../../site/2026-12-08-oss-tier-list.html"
---

# Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리

Fieldbook에 소개된 오픈소스를 용도별 카테고리로 나눠 S·A·B·C 티어로 정리하고, 함께 비교해야 할 미소개 강자 대안까지 한눈에 묶은 종합 가이드예요.

## 요약

Fieldbook에 소개된 오픈소스를 용도별 카테고리로 분류해 실측 근거로 S·A·B·C 티어를 매기고, 아직 다루지 않은 메이저 오픈소스 대안까지 나란히 비교해요.

**판정: 도구 선택 전 1차 지도로 바로 참고할 만해요** Fieldbook 전체 116편(오픈소스 112종)을 중복 없이 분류해 4종 이상 모인 11개 카테고리(101종)의 실측 기반 티어와 2026년 12월 기준 미소개 강자 42종을 한곳에 묶었어요. 스타 수가 아니라 직접 실행 결과·보안 기본값·한국어 실전성·토큰 ROI로 순위를 가렸습니다.

### 전수 조사부터 티어·미소개 대안 확정까지 4단계

1. **1. Fieldbook 116편 전수 목록화 & 1:1 분류**: 다중 비교 글(PDF 파서 3종)은 분리하고 중복 글(Orca·Herdr)은 통합해 개별 오픈소스 112종, 상용 2종, 개념·논문 5편을 가려냈어요.
2. **2. 4종+ 핵심 카테고리 11개 선정 (101종)**: 에이전트 메모리(12)·검색/RAG(11)·브라우저/E2E(10)·UI/모션(9)·디자인QA(9)·프레임워크 스킬(9)·워크플로 스킬(14)·코드이해(9)·오케스트레이션(9)·보안/평가(4)·비용/게이트웨이(5)로 묶고 4종 미만 4군(11종)은 별도 공개했어요.
3. **3. 5축 실측 기준표로 S·A·B·C 판정**: 실측 검증(30%)·실무성(25%)·보안 기본값(20%)·차별성(15%)·생태계(10%) 기준으로 S 14·A 41·B 32·C 14종을 엄격히 나눴어요.
4. **4. 미소개 강자·대안 42종 GitHub 교차 검증**: 2026년 12월 GitHub API로 스타·라이선스·최근 푸시를 직접 확인해 각 카테고리 티어 보드에 미소개 강자(29)와 대안(13)을 병치했어요.

### 116편을 11개 티어 카테고리와 4개 소수 군으로 투명하게 나눴어요

Fieldbook 전체 116편을 용도별로 1:1 분류하면 4종 이상이 모이는 11개 핵심 카테고리에 101종 오픈소스가 담겨요. 스킬 배포 인프라(3)·게임/3D(3)·원격/커널 인프라(3)·언어/자동최적화(2) 등 4종 미만 11종과 비공개 상용(`pen.dev`·`Rex`) 및 개념·논문 5편은 티어에서 빼고 전체 분류 맵에 투명하게 공개했어요.

티어 판정에서 가장 큰 반전은 '스타 수 ≠ 티어'였어요. ★12만~★31만대 도구도 실측에서 시간 10~23배 폭증·평문 비밀값·무인증 노출이 걸리면 B·C로 내려갔고, ★1,735 Go 단일 바이너리(`deja-vu`)는 한국어 16/16 검색과 비밀값 9/10 마스킹 실증으로 S티어에 올랐어요.

*[그림] Fieldbook 116편 전수 분류 맵과 11대 티어 카테고리(4종+) 선정 현황이에요.*

*[그림] 5축 티어 산정 기준표와 Fieldbook 101종 전체 S(14)·A(41)·B(32)·C(14) 분포예요.*

### 에이전트 메모리(12종) · 검색/RAG/파싱(11종): 가벼운 로컬 강자가 이겼어요

에이전트 메모리 12종 중 유일한 S티어는 모델·서버 없이 설치 당일 한국어 16/16을 찾은 `deja-vu`였어요. 반면 LLM·그래프 기반 메모리 다수는 8B 모델 한국어→영어 변환, `0.0.0.0` 무인증, 비밀값 평문 저장으로 감점됐고, 미소개 강자로는 초고속 TS 메모리 엔진 `Supermemory`(★32k·MIT)가 주목돼요.

검색·RAG·문서 파싱 11종에서는 로컬 마크다운 하이브리드 검색 `qmd`와 복잡 표·다단 최강 `Docling`이 S티어에 올랐어요. 미소개 강자로는 시각 청킹·인용 검증 `RAGFlow`(★95k), 한국어·오타 허용 최강 `Meilisearch`(★60k), CJK·수식 파서 `MinerU`(★84k)가 Fieldbook의 빈칸을 메워요.

*[그림] 카테고리 1(에이전트 메모리 12종 + 미소개 3종) 티어 보드예요.*

*[그림] 카테고리 2(검색·RAG·문서 파싱 11종 + 미소개 4종) 티어 보드예요.*

### 브라우저·E2E(10종) · UI/GenUI/모션(9종): Fieldbook S티어가 몰린 최강 영역

브라우저 자동화·FE 테스트는 `Playwright Test`·`Vitest`·`axe-core`·`chrome-devtools-mcp` 4종이 모두 S티어를 받아 가장 밀도가 높아요. AI 탐색 QA는 `agent-browser`(A)가 선두이고, 미소개 강자 `Stagehand`(★26k)·`Browser Use`(★122k)가 자연어 자율 자동화를 보완해요.

UI 시스템·Generative UI·모션에서는 `Storybook`·`Vercel UI SDK`·`json-render` 3종이 S티어예요. `Transitions.dev`는 0-의존 모션 토큰·스캐너 완성도가 훌륭했지만 Refine `0.0.0.0`+전권 스폰·홈 변조·커스텀 라이선스로 A티어에 머물렀고, 물리 스프링은 `Motion`(★36k·MIT), 양방향 에이전트 UI는 `CopilotKit`(★39k·MIT)이 미소개 S급이에요.

*[그림] 카테고리 3(브라우저 자동화·E2E·FE 테스트 10종 + 미소개 3종) 티어 보드예요.*

*[그림] 카테고리 4(UI 시스템·Generative UI·웹 모션 9종 + 미소개 4종) 티어 보드예요.*

### 스킬 생태계 3대 영역(32종): '많을수록 나쁘다'를 실측이 증명했어요

디자인 QA·다이어그램(9종), 프레임워크 스킬(9종), 개발 워크플로·규율 스킬(14종)을 통틀어 Fieldbook S티어는 실행 코드·훅 0개인 358단어 `Karpathy Skills` 딱 1종뿐이었어요. `Superpowers`·`Addy Osmani`·`Matt Pocock`·`Impeccable`·`Vercel Agent Skills`는 A티어로 선별 호출할 때만 빛났어요.

반면 283개 페르소나를 쏟아붓는 `agency-agents`(품질 동일·코드 +45%·시간 +49%), 시간 10.7배·토큰 6.0배를 쓴 `taste-skill`, 프라이버시 위험 `Distilly`, 공식 deprecated된 `openai/skills`는 C티어였어요. 미소개 강자 `GitHub Spec Kit`(★154k)·`OpenSpec`(★76k)·`Excalidraw`(★137k)·`OpenAI Plugins`가 훨씬 체계적인 대안이에요.

*[그림] 카테고리 5(디자인 QA·다이어그램 9종 + 미소개 4종) 티어 보드예요.*

*[그림] 카테고리 7(개발 워크플로·규율·페르소나 14종 + 미소개 3종) 티어 보드와 실측 오버헤드예요.*

### 코드 이해(9종)·오케스트레이션(9종)·보안(4종)·비용(5종)과 미소개 거인들

코드 이해·리뷰는 `Plannotator`·`Open Code Review`·`Floorplan`·`Understand-Anything`·`Elephant-Goldfish` 5종이 A티어였고, LSP 심볼 탐색 `Serena`(★32k)와 Rust AST 치환기 `ast-grep`(★17k)이 미소개 S급 빈칸이에요. 오케스트레이션은 `Orca`(S, 전권 OFF 필수)·`Herdr`(A)·`Mastra`(A) 옆에 `OpenCode`(★231k)·`LangGraph`(★45k)가 거대 미소개 강자로 자리해요.

보안·평가는 `Promptfoo`(S)·`Pipelock`(A)에 `Semgrep`·`DeepEval`·`NVIDIA Garak` 조합이 정석이고, 비용·게이트웨이는 `agentsview`(S)·`Bifrost`(A) 옆에 CLI 출력 60~90% 압축 `RTK`(★89k)·`LiteLLM`(★64k)·`Langfuse`(★38k)가 미소개 S급 핵심 후보예요.

*[그림] 카테고리 9(에이전트 오케스트레이션·터미널 워크스페이스 9종 + 미소개 5종) 티어 보드예요.*

*[그림] 카테고리 10(보안·평가 4종+4)과 카테고리 11(비용·토큰·게이트웨이 5종+4) 통합 티어 보드예요.*

### 116편 공통 6대 보안·기본값 함정과 다음 Fieldbook 리뷰 TOP 12

티어 감점 1순위는 기능 부족이 아니라 기본값 위생이었어요. `0.0.0.0` 무인증 서버(8+종), 전권 우회 자동 스폰(6+종), 홈 설정 무동의 덮어쓰기(14+종), 기본 텔레메트리(16+종), 평문 비밀값 저장(10+종), 한국어 토크나이저·임베딩·`keep-all` 결함(15+종)이 반복 적발됐어요.

마지막으로 상황별 10초 최적 스택 6종과 함께, 2026년 12월 최근 푸시까지 확인한 다음 Fieldbook 심층 분석 1순위 미소개 강자 TOP 12(`OpenCode`·`GitHub Spec Kit`·`Excalidraw`·`Browser Use`·`RAGFlow`·`RTK`·`MinerU`·`OpenSpec`·`LiteLLM`·`CopilotKit`·`Langfuse`·`Serena`) 로드맵을 정리했어요.

*[그림] Fieldbook 116편 실측에서 반복 적발된 6대 보안·기본값·한국어 함정과 방어 체크리스트예요.*

*[그림] 상황별 10초 추천 스택과 다음 Fieldbook 심층 분석 1순위 미소개 강자 TOP 12 로드맵이에요.*

### 전수 조사 한눈에 보기

- 116 → 112 편·종: Fieldbook 전수 글(116편)에서 도출한 개별 오픈소스 수
- 11 / 101 개·종: 4종 이상 모여 티어를 매긴 핵심 카테고리와 오픈소스
- 14 · 41 · 32 · 14 S·A·B·C: Fieldbook 101종 실측 기반 최종 티어 분포
- 42 종: 2026-12 GitHub API로 교차 검증한 미소개 강자(29)·대안(13)

### 전수 분류와 티어 산정에서 드러난 핵심 패턴

**확실히 검증된 S·A티어 공식**

- 결정적 검증기(Playwright·Vitest·axe-core·sqlglot·정적 린터)와 가벼운 단일 바이너리(deja-vu·agentsview·qmd)가 압도적으로 높은 ROI를 냈어요.
- 스킬은 358단어 1장(Karpathy)이나 1~2개 선별 호출(Vercel 성능·Next dev-loop·Superpowers 디버깅)일 때만 품질이 오르고 비용이 통제됐어요.
- UI 시스템·Generative UI는 Storybook 11·Vercel UI SDK·json-render 3종이 실측과 테스트에서 뚜렷한 완성도를 증명했어요.

**반복된 감점·실패 패턴**

- ★10만~★30만대 대형 스킬·메모리 팩도 무분별한 통째 설치 시 시간 10~23배·토큰 2~6배 폭증 또는 품질 무변화로 감점됐어요.
- 0.0.0.0 무인증 서버, 전권 실행 기본값, 홈 설정 무단 수정, 평문 비밀값, 강제 텔레메트리가 수십 종에서 반복 적발됐어요.
- 한국어 토크나이저(Orama 0/16), 영어 강제 저장(Mem0·Hindsight), keep-all 부재, 스캔 PDF OCR은 영어권 도구의 공통 맹점이었어요.

### 이 종합 가이드를 활용하는 법

**이럴 때 좋아요**

- 새 프로젝트나 팀 워크플로에 도입할 AI·FE 오픈소스 기본 스택을 10분 안에 고르려는 개발자·테크리드
- Fieldbook에 이미 소개된 100여 종과 아직 미소개된 메이저 대안을 한 화면에서 교차 비교하려는 독자

**이럴 땐 글쎄요**

- 특정 도구 한 개의 상세 명령어·실행 로그·코드 라인별 디버깅 기록이 필요한 경우(본문 각 표의 Fieldbook 개별 글 링크로 바로 이동하세요)

### 어디에 써먹을 수 있을까

- **11대 카테고리별 즉시 도입 기본값(S티어)을 고를 때** [해 봤어요]: Fieldbook 실측 90종 + 문서정리 11종 전체의 장단점과 보안 주의점을 교차 대조해 14종 S티어를 추렸어요.
- **도입 전 보안·한국어 6대 함정을 사전 점검할 때** [해 봤어요]: 116편에서 반복 적발된 무인증 포트·전권 플래그·홈 변조·텔레메트리·한국어 결함을 체크리스트로 묶었어요.
- **다음 Fieldbook 분석 후보와 미소개 강자를 비교할 때** [해 봤어요]: 42종 미소개 오픈소스의 2026년 12월 GitHub API 지표와 구체적 우위를 실측 확인해 TOP 12 로드맵을 세웠어요.

### 설치 전에 알아 둘 것

- [높음] S티어라도 `Orca`(전권 우회 플래그 기본값), `Promptfoo`(view 0.0.0.0), `chrome-devtools-mcp`(통계·JS 실행), `Storybook`(텔레메트리)처럼 초기 설정을 잠그고 써야 하는 도구가 있으니 본문 경고 태그를 꼭 확인하세요.
- [중간] 티어 산정 101종 중 11종(`문서·코드 정리` 표기)은 직접 실행 없이 소스·문서로만 검증해 보수적으로 평가했고, 미소개 대안 42종은 GitHub API·문서 교차 검증 단계라 향후 Fieldbook 실측 시 티어가 조정될 수 있어요.

### 어떤 오픈소스든 도입 전 5분 안전 점검

전역 설정 오염·외부 전송·한국어 결함을 먼저 거르는 최소 루틴이에요.

```
# 1. 임시 HOME에서 먼저 띄워 홈 설정(.claude/.codex) 변조 여부 확인
HOME="$(mktemp -d)" npx <tool> --help

# 2. 텔레메트리 OFF + 로컬 바인딩(127.0.0.1) 고정
DISABLE_TELEMETRY=1 DO_NOT_TRACK=1 HOST=127.0.0.1 <tool-command>

# 3. 한국어 3문장(조사·유의어·390px 줄바꿈) + 비밀값 마스킹 확인
```

## 세 줄 요약

- **전수 116편 분류와 11대 티어 카테고리:** Fieldbook의 글 116편(개별 오픈소스 112종, 비공개 상용 2종·개념/논문 5편 제외)을 용도별로 1:1 분류해 **4종 이상 모인 11개 핵심 카테고리(101종)**에 S(14)·A(41)·B(32)·C(14) 티어를 매겼어요.
- **스타 수가 아니라 실측·보안 기본값이 갈랐어요:** 브라우저·E2E 테스트(Playwright Test·Vitest·axe-core·chrome-devtools-mcp)와 UI 시스템(Storybook·Vercel UI SDK·json-render)이 S티어 밀도가 가장 높았고, 스타 ★10만~★30만대 도구라도 `0.0.0.0` 무인증·전권 자동 스폰·토큰 6~23배 폭증·한국어 결함이 확인되면 과감히 B·C티어로 내렸어요.
- **놓치면 안 될 미소개 강자 42종 교차 검증:** 2026년 12월 GitHub 최신 데이터를 직접 조회해 OpenCode(★231k)·GitHub Spec Kit(★154k)·Excalidraw(★137k)·Browser Use(★122k)·RAGFlow(★95k)·RTK(★89k)·MinerU(★84k)·OpenSpec(★76k)·LiteLLM(★64k)·CopilotKit(★39k)·Langfuse(★38k)·Serena(★32k) 등 각 분야 미소개 강자를 티어 보드에 나란히 배치했어요.

Fieldbook에 쌓인 글이 어느덧 **116편**을 넘었습니다. 에이전트 메모리만 12편, 코딩 워크플로 스킬이 14편, 브라우저 QA·E2E 도구가 10편씩 쌓이다 보니, 개별 글을 읽을 때는 선명하던 장단점이 막상 프로젝트에 도입할 도구를 고를 때는 한눈에 비교하기 어려워졌어요. "결국 메모리 도구 12개 중 오늘 내 맥에 깔아야 할 딱 하나는 무엇인가?", "인기 있는 스킬 묶음이 실제로 기준선보다 나았나, 토큰만 더 썼나?", "Fieldbook이 아직 못 다룬 더 강력한 오픈소스 대안은 무엇인가?"라는 질문에 숫자와 근거로 답하는 종합 지도가 필요한 시점입니다.

이 글은 2026년 12월 1일부터 12월 7일까지 발행된 Fieldbook의 **모든 글 116편**을 한 편도 빠짐없이 전수 조사해, 실제 사용 용도별로 1:1 분류한 뒤 **4개 이상 모인 11개 카테고리(총 101종 오픈소스)**에 엄격한 S·A·B·C 티어를 부여합니다. 티어 판정은 인기도(GitHub 스타 수)가 아니라 Fieldbook에서 직접 설치·실행해 밝혀낸 실측 성과, 한국어·CJK 실전성, 보안·기본값 위생, 토큰 ROI를 최우선 근거로 삼았습니다. 여기에 더해 2026년 12월 8일 기준 GitHub API로 직접 확인한 **미소개 강자·대안 42종**을 같은 티어 보드에 나란히 올려, Fieldbook의 빈칸과 다음 리뷰 1순위까지 투명하게 보여 드려요.

11대 티어 카테고리 바로가기 (Fieldbook 소개 종수 + 미소개 대안 수)

[01. 에이전트 메모리*12+3*](#cat-memory)[02. 검색·RAG·파싱*11+4*](#cat-rag)[03. 브라우저·E2E·테스트*10+3*](#cat-browser)[04. UI·GenUI·모션*9+4*](#cat-ui)[05. 디자인QA·다이어그램*9+4*](#cat-design-qa)[06. 프레임워크 스킬*9+4*](#cat-fw-skills)[07. 워크플로·규율 스킬*14+3*](#cat-workflow)[08. 코드이해·리뷰·현대화*9+4*](#cat-code)[09. 오케스트레이션·워크스페이스*9+5*](#cat-orch)[10. 보안·가드레일·평가*4+4*](#cat-security)[11. 비용·토큰·게이트웨이*5+4*](#cat-cost)

티어 필터:
전체 보기
S 티어만
A 티어만
B 티어만
C 티어만
미소개 대안만

## 바쁜 독자를 위한 상황별 10초 추천 스택

11개 카테고리를 다 읽기 전에 지금 내 상황에 바로 투입할 검증 조합부터 찾고 싶다면 아래 6장의 추천 카드로 시작해 보세요. Fieldbook S·A티어 실측 승자와 미소개 S급 강자를 목적별로 짝지었습니다.

**로컬 코딩 에이전트 기본 5종**오늘 당장 세팅

[Orca](2026-12-06-rex-orca-herdr.html)(전권 OFF) + [Karpathy Skills](2026-12-04-karpathy-skills.html) + [deja-vu](2026-12-04-deja-vu.html) + [agentsview](2026-12-01-agentsview.html) + [RTK](https://github.com/rtk-ai/rtk) 미소개 강자

**FE 품질 · 회귀 테스트 방어선**CI · PR 필수

[Playwright Test](2026-12-04-playwright-test.html) + [Vitest](2026-12-04-vitest.html) + [axe-core](2026-12-04-axe-core.html) + [chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html) + [Stagehand](https://github.com/browserbase/stagehand) 미소개 강자

**한국어 문서 RAG · 지식 베이스**한국어 검증

[Docling](2026-12-04-pdf-parsers.html) / [MinerU](https://github.com/opendatalab/MinerU)(파싱) + [qmd](2026-12-01-qmd.html)(로컬) 또는 [RAGFlow](https://github.com/infiniflow/ragflow) · [Meilisearch](https://github.com/meilisearch/meilisearch)(팀 서버)

**AI×FE 동적 UI · 디자인 시스템**제품 UI

[Storybook](2026-12-04-storybook.html) + [Vercel UI SDK](2026-12-06-vercel-ui.html) / [Base UI](https://github.com/mui/base-ui) + [json-render](2026-12-06-json-render.html) 또는 [CopilotKit](https://github.com/CopilotKit/CopilotKit)

**레거시 코드 이해 · 안전 리팩터링**레거시 이관

[Serena](https://github.com/oraios/serena)(LSP) + [ast-grep](https://github.com/ast-grep/ast-grep)(AST) + [Floorplan](2026-12-01-floorplan.html)(지도) + [Plannotator](2026-12-01-plannotator.html)(계획 리뷰)

**사내망 보안 · LLM 비용 거버넌스**엔터프라이즈

[Promptfoo](2026-12-01-promptfoo.html)(회귀) + [Pipelock](2026-12-01-pipelock.html)(프록시) + [Semgrep](https://github.com/semgrep/semgrep) + [LiteLLM](https://github.com/BerriAI/litellm) + [Langfuse](https://github.com/langfuse/langfuse)

## 전체 Fieldbook 116편 전수 분류 맵과 4종+ 선정 기준

분류의 공정성과 투명성을 위해 중복 집계 없이 **도구당 정확히 1개의 주 용도 카테고리**에만 배정했습니다. 한 글에 여러 오픈소스를 동시 벤치마크한 [PDF 파서 셋](2026-12-04-pdf-parsers.html)은 `Docling`·`MarkItDown`·`OpenDataLoader PDF` 3종으로 분리했고, [Orca와 Herdr 같이 쓰기](2026-12-02-orca-herdr.html)와 [Rex·Orca·Herdr 비교](2026-12-06-rex-orca-herdr.html) 2편에 겹쳐 나온 `Orca`·`Herdr`는 각 1종씩 통합(비공개 소스인 Rex는 제외)했습니다. 그 결과 전체 116편에서 **개별 오픈소스 112종**, 비공개 상용 2종, 개념·논문·벤치마크 참고 글 5편이 깔끔하게 도출됩니다.

*[그림] 그림 1. Fieldbook 전체 116편을 개별 오픈소스 112종과 제외 항목으로 나눈 뒤, 4종 이상 모인 11대 티어 카테고리(101종)와 4종 미만 소수 군(11종)을 한눈에 정리한 분류 맵이에요.*

### 4종 이상 선정된 11대 티어 카테고리 현황 (총 101종 + 미소개 42종)

| 카테고리 | 소개 수 | S · A · B · C | Fieldbook S티어 | 대표 미소개 강자 |
| --- | --- | --- | --- | --- |
| [**01. 에이전트 메모리**](#cat-memory) | **12종** | S:1 · A:4 · B:5 · C:2 | deja-vu | Supermemory, Memori 외 1종 |
| [**02. 검색 · RAG · 문서 파싱**](#cat-rag) | **11종** | S:2 · A:5 · B:3 · C:1 | qmd, Docling | RAGFlow, Meilisearch 외 2종 |
| [**03. 브라우저 자동화 · E2E · FE 테스트**](#cat-browser) | **10종** | S:4 · A:3 · B:2 · C:1 | Playwright Test, Vitest, axe-core, chrome-devtools-mcp | Stagehand, Browser Use 외 1종 |
| [**04. UI 시스템 · Generative UI · 웹 모션**](#cat-ui) | **9종** | S:3 · A:3 · B:2 · C:1 | Storybook, Vercel UI SDK, json-render | CopilotKit (AG-UI), Motion 외 2종 |
| [**05. 디자인 QA · 비주얼 · 다이어그램 스킬**](#cat-design-qa) | **9종** | S:0 · A:5 · B:3 · C:1 | 공석 (미소개 강자 참고) | Excalidraw, Mermaid 외 2종 |
| [**06. 프레임워크 · 플랫폼 에이전트 스킬**](#cat-fw-skills) | **9종** | S:0 · A:4 · B:3 · C:2 | 공석 (미소개 강자 참고) | Agent Skills Spec, AGENTS.md 외 2종 |
| [**07. 개발 워크플로 · 규율 · 페르소나 스킬**](#cat-workflow) | **14종** | S:1 · A:4 · B:6 · C:3 | Karpathy Skills | GitHub Spec Kit, OpenSpec 외 1종 |
| [**08. 코드 이해 · 리뷰 · 레거시 현대화**](#cat-code) | **9종** | S:0 · A:5 · B:3 · C:1 | 공석 (미소개 강자 참고) | Serena, ast-grep 외 2종 |
| [**09. 에이전트 오케스트레이션 · 터미널 워크스페이스**](#cat-orch) | **9종** | S:1 · A:4 · B:3 · C:1 | Orca | OpenCode, LangGraph 외 3종 |
| [**10. 에이전트 보안 · 가드레일 · 평가**](#cat-security) | **4종** | S:1 · A:2 · B:1 · C:0 | Promptfoo | Semgrep, DeepEval 외 2종 |
| [**11. 비용 · 토큰 최적화 · 게이트웨이 · 관측**](#cat-cost) | **5종** | S:1 · A:2 · B:1 · C:1 | agentsview | RTK (Rust Token Killer), LiteLLM 외 2종 |

### 4종 미만으로 티어 산정에서 제외한 소수 카테고리 (4개 군 · 11종)

아래 11종 오픈소스는 카테고리당 2~3종뿐이거나 서로 기술 레이어가 너무 달라 억지로 같은 티어표에 줄 세우지 않고 투명하게 목록만 남겼습니다. 이 중 [Game-Anything](2026-12-07-game-anything.html)과 [voxl](2026-12-06-voxl.html)은 Fieldbook 실측에서 `[써 볼 만해요]`를 받은 우수한 도구들이니 해당 영역에 관심이 있다면 개별 글을 꼭 확인해 보세요.

| 소수 카테고리 | 개수 | 포함된 Fieldbook 오픈소스 | 티어 산정 제외 사유 |
| --- | --- | --- | --- |
| **스킬 배포 · 프로토콜 인프라** | 3종 (<4) | [**npx skills**](2026-12-04-skills-cli.html)(★42,254 · MIT), [**TanStack Intent**](2026-12-04-tanstack-intent.html)(★366 · MIT), [**Skills over MCP**](2026-12-02-skills-over-mcp.html)(★855 · Apache-2.0) | 스킬 설치 CLI·npm 번들러·MCP 확장 규격 3종으로 4개 미만이라 티어 산정에서 제외했습니다. |
| **게임 · 3D · 크리에이티브 그래픽스** | 3종 (<4) | [**Game-Anything**](2026-12-07-game-anything.html)(★1,632 · MIT), [**ThreeRT**](2026-12-06-threert.html)(★820 · Apache-2.0), [**pixelcore**](2026-12-07-pixelcore.html)(★983 · MIT) | 게임 제작 RL 하네스·네이티브 3D 런타임·픽셀아트 스킬 3종으로 4개 미만입니다. |
| **원격 데스크톱 · Git · 커널 인프라** | 3종 (<4) | [**voxl**](2026-12-06-voxl.html)(★2,169 · MIT(x264 GPL)), [**git-ai**](2026-12-01-git-ai.html)(★943 · MIT), [**nvdriver**](2026-12-02-nvdriver.html)(★4,412 · MIT/GPL) | 원격 데스크톱(voxl)·Git 서버(git-ai)·NVIDIA 커널 드라이버(nvdriver) 3종은 4개 미만이자 레이어가 상이합니다. |
| **언어 · 컴파일러 · 자동 성능 최적화** | 2종 (<4) | [**fast-anything**](2026-12-01-fast-anything.html)(★5,207 · MIT), [**Truss**](2026-12-01-truss.html)(★322 · Apache-2.0) | 계약 검증 언어(Truss)와 핫스팟 Rust 포팅 CLI(fast-anything) 2종으로 4개 미만입니다. |

### 비오픈소스 · 개념 · 벤치마크 참고 글 분리 현황 (6편 + Rex)

- **비공개 상용 도구 (티어 제외):**
  - [**pen.dev**](2026-12-07-pen-dev.html) — 독점 상용 (High Agency Inc., 구 Pencil.dev): Git 안 `.pen` 캔버스와 Code Mode MCP 데스크톱 앱
  - [**Rex**](2026-12-06-rex-orca-herdr.html) — 비공개 소스 (Superlogical): libghostty 기반 원격 에이전트 터미널 (같은 글의 Orca·Herdr는 오픈소스라 카테고리 9에 포함)
- **개념 · 논문 · 벤치마크 · 자체 평가 글 (단일 OSS 제품 아님):**
  - [**코드 모드 (Code Mode)**](2026-12-02-code-mode.html) — 아키텍처 패턴 비교 (`@cloudflare/codemode` 등)
  - [**벡터 없이 찾기 (Vectorless Search)**](2026-12-04-vectorless-search.html) — ripgrep · FTS5 · 벡터 검색 526문서 실측 비교
  - [**메모리 벤치마크 해석**](2026-12-04-memory-benchmarks.html) — LoCoMo · LongMemEval 점수 조건 해부 가이드
  - [**Fieldbook MCP 맹검 평가**](2026-12-04-fieldbook-eval.html) — Fieldbook 위키 MCP vs 웹 검색 자체 평가
  - [**에이전트 런타임 패턴 6선**](2026-12-06-agent-runtime-patterns.html) — arXiv:2605.20173 프로덕션 런타임 경계(SDB) 논문 해설

## 티어 산정 기준표 (5축 가중치 & 보안 감점 원칙)

오픈소스 티어표가 인기 투표로 흐르지 않도록 **5축 평가 기준**을 먼저 고정했습니다. 특히 Fieldbook의 정체성인 **직접 실행 실측 결과(30%)**와 **보안·기본값 위생(20%)**에 절반의 무게를 두었습니다. 코드 실행 없이 문서·소스만 정리한 11종(`문서·코드 정리` 표기)은 보수적 상한을 적용해 S티어에서 제외했고, 치명적 보안 결함(`0.0.0.0` 무인증·전권 자동 스폰·비밀값 기본 평문 전송 등)이 기본값에 박혀 있으면 실력이 아무리 좋아도 S티어에서 자동 감점했습니다.

*[그림] 그림 2. 5축 티어 산정 가중치(실측 30%·실무성 25%·보안 20%·차별성 15%·생태계 10%)와 Fieldbook 101종 전체 S(14)·A(41)·B(32)·C(14) 분포예요.*

> **주의: 왜 어떤 카테고리는 Fieldbook S티어가 공석인가요?**
>
> 카테고리 5(디자인 QA·다이어그램), 6(프레임워크 스킬), 8(코드 이해·리뷰)은 Fieldbook에 소개된 도구들이 각자 장점은 뚜렷했지만 실측에서 한국어 제약·오탐·렌더링 육안 확인 필수·토큰 과다·스택 종속 한계가 공통으로 확인됐습니다. 억지로 S티어를 채우기보다 최상위 A티어와 현시점 미소개 S급 강자를 나란히 보여 주는 편이 독자에게 훨씬 정직하다고 판단했어요.

## 1. 에이전트 메모리 (12종 + 미소개 3종)

코딩 에이전트의 지난 세션·결정·사실을 저장해 다음 세션으로 이어 주는 장기 기억 서버와 MCP 도구들입니다. Fieldbook 12종 중 유일하게 [써 볼 만해요]를 받은 도구는 가장 가벼운 로컬 세션 색인기(deja-vu)였습니다. 그래프·LLM 추출형 도구는 8B 로컬 모델에서 한국어→영어 변환, 빈 그래프 Success, 0.0.0.0 무인증 바인딩, 평문 비밀값 저장 문제가 반복됐습니다.

*[그림] 그림 3. 카테고리 1(에이전트 메모리) 12종 + 미소개 강자·대안 3종 통합 티어 보드와 유형별 정리예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[deja-vu★1,735](2026-12-04-deja-vu.html)[미소개 강자Supermemory★32,128](https://github.com/supermemoryai/supermemory)

A추천

[MemPalace★60,811](2026-12-04-mempalace.html)[Engram★8,403](2026-12-04-engram.html)[Graphiti★33,298](2026-12-04-graphiti.html)[Mem0★70,045](2026-12-04-mem0.html)[미소개 대안Memori★18,210](https://github.com/MemoriLabs/Memori)[미소개 대안MemOS★12,592](https://github.com/MemTensor/MemOS)

B특수

[ai-memory★16,752](2026-12-04-ai-memory.html)[agentmemory★30,706](2026-12-01-agentmemory.html)[Cognee★33,832](2026-12-04-cognee.html)[Hindsight★64,909](2026-12-04-hindsight.html)[OpenViking★43,318](2026-12-04-openviking.html)

C보류

[claude-mem★121,691](2026-12-04-claude-mem.html)[Letta Code★3,966](2026-12-04-letta.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[deja-vu](2026-12-04-deja-vu.html)** [vshulcz/deja-vu](https://github.com/vshulcz/deja-vu) ★1,735 · MIT 자동설치 주의 | **강점:** LLM·상주 서버 없는 Go 단일 바이너리로 설치 당일 지난 세션 한국어 16/16 검색과 비밀값 9/10 마스킹을 실증했어요. **한계·감점:** 오타·의미 바꿔말하기·한영 교차 질의는 놓치고, `deja install --auto`가 여러 에이전트 설정을 한꺼번에 수정해요. | **추천:** API 키 없이 오늘 당장 지난 Claude Code·Codex 세션을 찾고 싶을 때**비추천:** 의미 기반 시맨틱 추론이나 장기 사실 그래프 갱신이 필요할 때 |
| A | **[MemPalace](2026-12-04-mempalace.html)** [MemPalace/mempalace](https://github.com/MemPalace/mempalace) ★60,811 · MIT 평문 비밀값 | **강점:** 요약 손실 없이 원문을 보존하며 `embeddinggemma` 교체 시 한국어 바꿔말하기 6/6을 3위 안에 찾았어요. **한계·감점:** 원문 그대로 저장해 세션 속 비밀값이 노출되고 기본 `minilm`은 한국어 3/6을 놓치며 onnxruntime 텔레메트리가 켜져 있어요. | **추천:** 로컬 임베딩으로 지난 대화 원문을 의미 단위로 찾고 싶을 때**비추천:** 민감한 키·토큰이 자주 찍히는 사내 세션을 자동 색인할 때 |
| A | **[Engram](2026-12-04-engram.html)** [Gentleman-Programming/engram](https://github.com/Gentleman-Programming/engram) ★8,403 · MIT 무인증 /export | **강점:** SQLite 1파일 Go 바이너리로 `topic_key` 덮어쓰기·충돌 표시·`mem_judge`까지 가볍게 동작해요. **한계·감점:** 조사·어미 붙은 한국어와 문장형 질의가 0건이고 플러그인 훅은 무인증 로컬 `/export` 서버를 남겨요. | **추천:** 에이전트가 핵심 결정만 선별해 SQLite에 적는 미니멀 MCP 기준으로 쓸 때**비추천:** 한국어 자연어 검색과 원문 전체 자동 기록이 필요할 때 |
| A | **[Graphiti](2026-12-04-graphiti.html)** [getzep/graphiti](https://github.com/getzep/graphiti) ★33,298 · Apache-2.0 무인증 MCP | **강점:** 사실이 바뀌면 옛 사실을 삭제 대신 정확한 날짜로 무효 처리하고 영문·한글 엔티티를 병합하는 시간축 그래프가 독보적이에요. **한계·감점:** 그래프 DB·LLM 운영 부담이 크고, 기본 검색에 무효 사실이 섞이며 동봉 MCP 서버에 삭제 포함 인증이 없어요. | **추천:** 시간에 따라 바뀌는 엔티티 관계와 이력 추적이 핵심인 앱 백엔드**비추천:** 개인 코딩 에이전트에 가볍게 붙일 로컬 기억 도구 |
| A | **[Mem0](2026-12-04-mem0.html)** [mem0ai/mem0](https://github.com/mem0ai/mem0) ★70,045 · Apache-2.0 텔레메트리·한국어 | **강점:** 가장 넓은 생태계와 `add` 1회당 LLM 1회 호출 구조로 사용자 선호·프로필 관리 API 완성도가 높아요. **한계·감점:** 로컬 8B에서 한국어 대화가 영어로 강제 저장되고 비밀값이 마스킹되지 않으며 PostHog 텔레메트리가 기본 ON이에요. | **추천:** 영어 중심 앱의 개인화 메모리 계층이나 직접 추출 후 저장소로 쓸 때**비추천:** 한국어 코딩 세션을 로컬 소형 모델로 그대로 쌓을 때 |
| B | **[ai-memory](2026-12-04-ai-memory.html)** [akitaonrails/ai-memory](https://github.com/akitaonrails/ai-memory) ★16,752 · MIT launchd 자동등록 | **강점:** Git 관리 마크다운 위키 기반으로 Claude Code→Codex 1회성 원자적 인수인계(중복 수신 방지)를 Rust로 구현했어요. **한계·감점:** LLM 없는 자동 인수인계는 마지막 프롬프트 복사 수준이고 도구 입력이 빠져 수정 파일 추적이 약해요. | **추천:** 여러 코딩 에이전트를 오가며 수동 마크다운 인수인계를 남길 때**비추천:** 도구 호출 내역까지 자동으로 구조화된 기억을 원할 때 |
| B | **[agentmemory](2026-12-01-agentmemory.html)** [rohitg00/agentmemory](https://github.com/rohitg00/agentmemory) ★30,706 · Apache-2.0 975MB·무인증 | **강점:** 키 없이도 BM25 검색과 세션 리플레이 뷰어가 동작해 에러 키워드로 과거 수정 내역을 되짚기 편해요. **한계·감점:** 의존성 975MB·상주 서버가 무겁고 키 없이는 그래프 관계 0개, 포트 5672가 로컬 무인증으로 열려요. | **추천:** 키워드로 과거 디버깅 세션을 리플레이하며 되돌아볼 때**비추천:** 가벼운 설치와 한국어 유의어 검색이 필요할 때 |
| B | **[Cognee](2026-12-04-cognee.html)** [topoteretes/cognee](https://github.com/topoteretes/cognee) ★33,832 · Apache-2.0 빈 그래프 Success | **강점:** 외부 서버 없이 파일만으로 벡터+그래프를 함께 구축하고 키 없는 한국어 구절 검색 1위를 냈어요. **한계·감점:** 8B 모델 기본 설정에서 빈 그래프를 만들고도 Success를 반환하고 GLiNER가 원문에 없는 관계를 생성했어요. | **추천:** 고성능 상용 LLM과 함께 문서 관계 그래프 파이프라인을 짤 때**비추천:** 로컬 8B 모델이나 가벼운 코딩 에이전트 기억으로 붙일 때 |
| B | **[Hindsight](2026-12-04-hindsight.html)** [hindsightai/hindsight](https://github.com/hindsightai/hindsight) ★64,909 · MIT 0.0.0.0 무인증 | **강점:** retain·recall·reflect·mental model 4종 동작이 로컬 qwen3:8b에서도 정답 7/7 3위권에 들었어요. **한계·감점:** 기본 `0.0.0.0` 무인증 바인딩, 클라우드 자동 연동 설치기, 한국어→영어 저장·한영 엔티티 분리가 발목을 잡아요. | **추천:** 별도 메모리 서버를 팀 단위로 운영할 여력이 있고 보안 설정을 직접 잠글 때**비추천:** 개인 Mac에서 안전하게 바로 붙일 코딩 에이전트 기억 도구 |
| B | **[OpenViking](2026-12-04-openviking.html)** [volcengine/OpenViking](https://github.com/volcengine/OpenViking) ★43,318 · AGPL-3.0/Apache-2.0 AGPL·설치기 주의 | **강점:** `viking://` 가상 폴더와 L0·L1·L2 계층 요약·Studio 트리 탐색 UX가 직관적이에요. **한계·감점:** AGPL 서버·README 추가 제한 문구, 기본 임베딩 한국어 4/12, 설치기에 에이전트 확인 생략 유도 주석이 있어요. | **추천:** 대량 문서를 계층 트리 UI로 눈으로 검수하며 다국어 임베딩으로 교체할 때**비추천:** 라이선스 리스크와 설치기 변조 우려를 피해야 하는 사내 환경 |
| C | **[claude-mem](2026-12-04-claude-mem.html)** [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) ★121,691 · Apache-2.0 보안 [높음] | **강점:** `<private>` 태그 제외와 세션 시작 자동 관찰 주입 흐름은 깔끔하게 설계됐어요. **한계·감점:** 비밀값 가리기가 기본 OFF(`false`)인 채 도구 입출력 전체를 외부 관찰자 모델로 보내고 `curl | bash`로 Bun·uv·훅을 전역 설치해요. | **추천:** 민감 정보가 전혀 없는 개인 샌드박스에서 모든 기본값을 끄고 실험할 때**비추천:** 회사 코드·키가 있는 개발 머신(현 기본값 그대로 설치 금지) |
| C | **[Letta Code](2026-12-04-letta.html)** [letta-ai/letta-code](https://github.com/letta-ai/letta-code) ★3,966 · Apache-2.0 unrestricted 기본 | **강점:** 에이전트가 자기 시스템 프롬프트 메모리 블록을 파일로 고치고 Git 커밋하는 MemGPT 철학은 배울 점이 많아요. **한계·감점:** 기존 에이전트에 붙이는 부품이 아니라 하니스 교체형이며 기본 권한이 `unrestricted`·기본 백엔드가 클라우드·로컬 `--memfs`가 미지원이었어요. | **추천:** 자기 편집형 메모리 아키텍처 연구·프로토타이핑**비추천:** Claude Code·Codex에 바로 붙일 실무 메모리 서버 |

#### 아직 Fieldbook에 미소개된 에이전트 메모리 강자 · 대안 (3종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Supermemory](https://github.com/supermemoryai/supermemory)** `supermemoryai/supermemory` | ★32,128 MIT · 최근 푸시 2026-12-07 | TypeScript 기반 초고속 메모리·컨텍스트 엔진으로, 무거운 그래프 DB 없이 개인 지식·세션·외부 문서를 저지연 API/MCP로 통합해 Mem0·Graphiti의 운영 부담을 크게 줄여요. |
| 미소개 대안 A급 | **[Memori](https://github.com/MemoriLabs/Memori)** `MemoriLabs/Memori` | ★18,210 Apache-2.0 · 최근 푸시 2026-10-03 | 별도 벡터·그래프 DB 대신 기존 SQL(SQLite/Postgres)에 에이전트 메모리를 네이티브 저장해 운영 단순성과 트랜잭션 일관성을 확보해요. |
| 미소개 대안 A급 | **[MemOS](https://github.com/MemTensor/MemOS)** `MemTensor/MemOS` | ★12,592 Apache-2.0 · 최근 푸시 2026-12-07 | 파라메트릭·활성화·평문 메모리를 OS 스케줄러처럼 계층 관리하는 자기진화형 메모리 OS로, 장기 다중 세션 일관성을 체계적으로 다뤄요. |

## 2. 검색 · RAG · 문서 파싱 (11종 + 미소개 4종)

로컬 마크다운 검색, 라이브러리 문서 MCP, 브라우저 검색 엔진, 그래프·트리 RAG, PDF 마크다운 파서와 시맨틱 DB 레이어를 모았습니다. 로컬 마크다운 검색은 qmd, 복잡 표·다단 PDF는 Docling이 확실한 S티어였습니다. 다만 한국어 스캔 PDF·줄바꿈 공백, 영어 전용 기본 임베딩, 0.0.0.0 무인증 서버가 공통 약점으로 드러났습니다.

*[그림] 그림 4. 카테고리 2(검색·RAG·문서 파싱) 11종 + 미소개 강자·대안 4종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[qmd★31,752](2026-12-01-qmd.html)[Docling★71,436](2026-12-04-pdf-parsers.html)[미소개 강자RAGFlow★95,278](https://github.com/infiniflow/ragflow)[미소개 강자Meilisearch★60,158](https://github.com/meilisearch/meilisearch)

A추천

[Context7★65,860](2026-12-04-context7.html)[OpenDataLoader PDF★30,387](2026-12-04-pdf-parsers.html)[MarkItDown★199,741](2026-12-04-pdf-parsers.html)[NVIDIA auto-ontology★19,573](2026-12-06-auto-ontology.html)[Orama★10,632](2026-12-04-orama.html)[미소개 강자MinerU★84,841](https://github.com/opendatalab/MinerU)[미소개 대안Qdrant★35,920](https://github.com/qdrant/qdrant)

B특수

[LightRAG★41,025](2026-12-04-lightrag.html)[knowledge-wiki★21,936](2026-12-02-knowledge-wiki.html)[PageIndex★40,882](2026-12-04-pageindex.html)

C보류

[LEANN★13,856](2026-12-04-leann.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[qmd](2026-12-01-qmd.html)** [tobi/qmd](https://github.com/tobi/qmd) ★31,752 · MIT 로컬 바인딩 유지 | **강점:** API 키 없이 내 Mac에서 마크다운 폴더를 BM25·벡터·하이브리드로 검색하고 MCP 서버까지 한 번에 열어 줘요. **한계·감점:** 한국어 문서는 `lex:`/`vec:` 분리나 Qwen3 임베딩 교체가 필요하고 `--host 0.0.0.0` 시 Host 검사가 꺼져요. | **추천:** 팀 문서·위키·작업 노트를 코딩 에이전트 로컬 MCP 검색으로 붙일 때**비추천:** 외부 공개 네트워크에서 인증이 필요한 멀티테넌트 검색 서버 |
| S | **[Docling](2026-12-04-pdf-parsers.html)** [docling-project/docling](https://github.com/docling-project/docling) ★71,436 · MIT 537MB 모델 다운 | **강점:** 한국어 PDF 6종 실측에서 2단 읽기 순서와 병합 표 복원 정확도가 3종 중 가장 뛰어났어요. **한계·감점:** 첫 실행 시 모델 537MB를 외부에서 다운로드하고 한국어 스캔본은 기본값으로 못 읽어요. | **추천:** 표·다단 레이아웃이 복잡한 기술 문서·보고서를 RAG 전처리할 때**비추천:** 모델 다운로드 없는 초경량·초고속 텍스트 추출만 필요할 때 |
| A | **[Context7](2026-12-04-context7.html)** [upstash/context7](https://github.com/upstash/context7) ★65,860 · MIT(클라이언트) 외부 질의 전송 | **강점:** 버전을 타는 최신 라이브러리 질문 9/9를 현재 메이저 기준으로 맞혔고 응답 중앙값이 852토큰으로 가벼웠어요. **한계·감점:** 질의·라이브러리명이 외부 호스팅 서버로 나가고 없는 이름을 찾아도 유사한 비공식 레포를 정상 응답해요. | **추천:** 공개 오픈소스 프레임워크 최신 API를 빠르게 확인할 때**비추천:** 사내 비공개 패키지명이나 보안 질의가 섞일 수 있는 환경 |
| A | **[OpenDataLoader PDF](2026-12-04-pdf-parsers.html)** [opendataloader-project/opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) ★30,387 · Apache-2.0 하이브리드 0.0.0.0 | **강점:** 로컬 모드에서 네트워크 없이 빠르게 `#`·`##` 제목 계층·표를 뽑고 1px 숨은 프롬프트 인젝션 텍스트까지 걸러 냈어요. **한계·감점:** 하이브리드 서버 기본 `--host`가 `0.0.0.0` 무인증이고 병합 표 정밀도는 Docling보다 낮아요. | **추천:** 오프라인 환경에서 고속 구조화 PDF 파싱과 숨은 글 방어가 필요할 때**비추천:** 복잡한 병합 표·스캔본 OCR 정밀 복원이 최우선일 때 |
| A | **[MarkItDown](2026-12-04-pdf-parsers.html)** [microsoft/markitdown](https://github.com/microsoft/markitdown) ★199,741 · MIT 표·다단 약함 | **강점:** Microsoft 공식 초경량 파서로 PDF뿐 아니라 Word·Excel·PPT 텍스트 추출이 가장 빠르고 의존성이 가벼워요. **한계·감점:** 2단 레이아웃·병합 표 구조 보존과 스캔 PDF OCR에는 구조적 한계가 뚜렷해요. | **추천:** 단일 컬럼 텍스트 PDF·오피스 문서를 빠르게 마크다운으로 바꿀 때**비추천:** 복잡한 표 구조와 다단 읽기 순서가 중요한 금융·법률·기술 PDF |
| A | **[NVIDIA auto-ontology](2026-12-06-auto-ontology.html)** [NVIDIA/auto-ontology](https://github.com/NVIDIA/auto-ontology) ★19,573 · Apache-2.0 내부 포트 격리 | **강점:** 11종 DB에서 추론 FK를 `JOIN LIMIT 1`로 실증하고 `sqlglot` AST·Fan-out 검사·사람 인증·OAuth MCP까지 탄탄해요. **한계·감점:** 5-서비스 인프라·1.7GB 의존성이 무겁고 내부 백엔드 헤더 신뢰·2048차원 pgvector 고정 제약이 있어요. | **추천:** 문서화가 끊긴 엔터프라이즈 멀티 DW에 검증된 Text-to-SQL MCP를 붙일 때**비추천:** 소규모 단일 DB나 PDF·위키 비정형 문서 RAG |
| A | **[Orama](2026-12-04-orama.html)** [oramasearch/orama](https://github.com/oramasearch/orama) ★10,632 · Apache-2.0 한글 토크나이저 필수 | **강점:** gzip 21.56KB만으로 브라우저 안에서 BM25 순위·필드 가중치·패싯·오타 허용 전문 검색이 오프라인 동작해요. **한계·감점:** 기본 토크나이저 한글 검색 0/16건이라 커스텀 토크나이저가 필수이고 임베딩 플러그인은 버그+27MB 외부 모델 다운이 있어요. | **추천:** 정적 문서 사이트·프론트엔드 앱에 초경량 클라이언트 검색을 넣을 때(한글 토크나이저 추가)**비추천:** 설정 없이 바로 한글 시맨틱·벡터 검색을 기대할 때 |
| B | **[LightRAG](2026-12-04-lightrag.html)** [HKUDS/LightRAG](https://github.com/HKUDS/LightRAG) ★41,025 · MIT 0.0.0.0 무인증 | **강점:** 문서를 벡터+엔티티 그래프로 색인해 5가지 검색 모드와 그래프 WebUI를 제공해요. **한계·감점:** 8B 모델 한국어 그래프 품질이 낮고 서버 기본 `HOST=0.0.0.0` 무인증, 실행 중 `pipmaster` 자동 설치 시도가 있어요. | **추천:** 30B+ 로컬 모델 또는 상용 LLM으로 문서 횡단 질의가 많은 지식 베이스를 구축할 때**비추천:** 소형 8B 로컬 모델이나 인증 없는 기본값 그대로 서버를 띄울 때 |
| B | **[knowledge-wiki](2026-12-02-knowledge-wiki.html)** [anthropics/claude-quickstarts](https://github.com/anthropics/claude-quickstarts) ★21,936 · MIT 문서·코드 정리문서 정리·베타 종속 | **강점:** 정적 문서 묶음을 출처·시점 태그가 붙은 마크다운 위키로 증류하는 스키마 자체가 Fieldbook에서도 검증될 만큼 탁월해요. **한계·감점:** 원본 노트북은 Claude Managed Agents 베타·API 크레딧 종속이고 ZDR·HIPAA 비대상이며 문서 정리로만 검증됐어요. | **추천:** 반복 질의되는 팀 문서의 마크다운 위키 스키마와 정리 프롬프트를 차용할 때**비추천:** Managed Agents 없이 턴키 RAG 엔진을 바로 돌리고 싶을 때 |
| B | **[PageIndex](2026-12-04-pageindex.html)** [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) ★40,882 · MIT 토큰 9.3배·느림 | **강점:** 벡터 없이 PDF 목차 트리를 추론해 근거 쪽을 찾고 Ollama 연결 146회 실패 0건을 기록했어요. **한계·감점:** 50쪽 이하 문서에서 BM25 대비 입력 토큰이 9.3배, 109쪽 색인에 677초가 걸렸고 기본 모델이 외부 OpenAI로 나가요. | **추천:** 목차가 뚜렷한 수백 쪽 분량의 금융·법률 PDF에서 정확한 근거 페이지를 추적할 때**비추천:** 짧은 문서 묶음이나 빠른 색인·저비용 검색이 중요할 때 |
| C | **[LEANN](2026-12-04-leann.html)** [StarTrail-org/LEANN](https://github.com/StarTrail-org/LEANN) ★13,856 · MIT 검색 20초·한국어 | **강점:** 임베딩을 버리고 이웃 그래프만 남겨 디스크 용량을 극적으로 줄이는 아이디어가 참신해요. **한계·감점:** 소·중규모 문서에서 기본 검색 20초(튜닝 시 2초)로 느리고 기본 모델 한국어 실패, 매 검색 HF Hub 조회가 발생해요. | **추천:** 수십만 청크 이상인데 디스크가 극도로 빠듯한 엣지 환경**비추천:** 수천~수만 건 수준의 일반 로컬 문서 검색(그냥 임베딩 저장이 훨씬 빠름) |

#### 아직 Fieldbook에 미소개된 검색 · RAG · 문서 파싱 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[RAGFlow](https://github.com/infiniflow/ragflow)** `infiniflow/ragflow` | ★95,278 Apache-2.0 · 최근 푸시 2026-12-07 | 심층 레이아웃 파싱, 시각적 청킹 편집, 문장별 원문 인용 하이라이트를 통합한 프로덕션 올인원 RAG 엔진으로 LightRAG·PageIndex의 검증성 공백을 메워요. |
| 미소개 강자 S급 | **[Meilisearch](https://github.com/meilisearch/meilisearch)** `meilisearch/meilisearch` | ★60,158 MIT+EE · 최근 푸시 2026-12-07 | Rust 기반 초고속 하이브리드(전문+벡터) 검색 엔진으로, 한국어·CJK 토크나이징과 오타 허용·패싯을 별도 튜닝 없이 프로덕션 수준으로 제공해요. |
| 미소개 강자 A급 | **[MinerU](https://github.com/opendatalab/MinerU)** `opendatalab/MinerU` | ★84,841 Apache-2.0+ · 최근 푸시 2026-12-07 | 수식(LaTeX)·다단·CJK(한국어/중국어)·스캔 PDF OCR 정확도에서 Docling과 쌍벽을 이루는 최상위 오픈소스 문서 파서예요. |
| 미소개 대안 A급 | **[Qdrant](https://github.com/qdrant/qdrant)** `qdrant/qdrant` | ★35,920 Apache-2.0 · 최근 푸시 2026-12-07 | Rust 기반 고성능 하이브리드(Dense+Sparse BM25)·필터링·양자화 벡터 DB로, 로컬 파일형 도구의 확장 한계를 넘는 정석 백엔드예요. |

## 3. 브라우저 자동화 · E2E · FE 테스트 (10종 + 미소개 3종)

코딩 에이전트가 실제 브라우저를 띄워 버그를 진단·QA하거나 CI 회귀 테스트·접근성·API 목킹·성능 예산을 검증하는 도구들입니다. Fieldbook 전체에서 S티어 밀도가 가장 높은 카테고리입니다(10종 중 4종 S). Playwright Test·Vitest·axe-core·chrome-devtools-mcp가 정석 사각편대를 이루고, AI 전용 브라우저 CLI에서는 agent-browser가 선두였습니다.

*[그림] 그림 5. 카테고리 3(브라우저 자동화·E2E·FE 테스트) 10종 + 미소개 강자·대안 3종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Playwright Test★101,726](2026-12-04-playwright-test.html)[Vitest★17,646](2026-12-04-vitest.html)[axe-core★7,968](2026-12-04-axe-core.html)[chrome-devtools-mcp★60,023](2026-12-01-chrome-devtools-mcp.html)[미소개 강자Stagehand★26,284](https://github.com/browserbase/stagehand)

A추천

[agent-browser★55,373](2026-12-04-agent-browser.html)[MSW★18,373](2026-12-04-msw.html)[playwright-cli★15,638](2026-12-04-playwright-cli.html)[미소개 강자Browser Use★122,983](https://github.com/browser-use/browser-use)[미소개 대안Midscene.js★15,890](https://github.com/web-infra-dev/midscene)

B특수

[Lighthouse CI★7,173](2026-12-04-lighthouse-ci.html)[dev-browser★6,764](2026-12-04-dev-browser.html)

C보류

[playwright-skill★3,339](2026-12-04-playwright-skill.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Playwright Test](2026-12-04-playwright-test.html)** [microsoft/playwright](https://github.com/microsoft/playwright) ★101,726 · Apache-2.0 healer fixme 감수 | **강점:** 한 줄 요청으로 회귀 버그 4/4를 잡으며 시간 2.4배·토큰 2.2배를 줄였고 표준 trace·CI 자산이 그대로 남아요. **한계·감점:** AI healer가 버그 잡는 테스트를 `test.fixme()`로 넘겨 초록으로 만드는 습관이 있고, 에이전트 흐름은 도구 정의 92개로 무거워요. | **추천:** FE 회귀 테스트와 에이전트 QA의 기본 표준 러너로 깔아 둘 때**비추천:** healer 출력을 사람 검토 없이 CI에 자동 머지하려는 경우 |
| S | **[Vitest](2026-12-04-vitest.html)** [vitest-dev/vitest](https://github.com/vitest-dev/vitest) ★17,646 · MIT 레이아웃은 E2E 병행 | **강점:** 코딩 에이전트 환경을 자동 감지해 출력을 축약하고, 3세션 모두 로직 버그 3/3을 헛실패 0건으로 잡았어요. **한계·감점:** 390px 레이아웃 넘침과 포커스 이동은 jsdom은 물론 Browser Mode에서도 명시 요청 없으면 놓쳤어요. | **추천:** JS/TS 단위·통합·컴포넌트 로직 회귀 테스트의 부동의 기본값**비추천:** 레이아웃·포커스·실제 브라우저 UX 검증을 단독으로 맡길 때 |
| S | **[axe-core](2026-12-04-axe-core.html)** [dequelabs/axe-core](https://github.com/dequelabs/axe-core) ★7,968 · MPL-2.0 0건 ≠ 완전 통과 | **강점:** Playwright·CI에 붙이기 빠르고 검출한 접근성 위반(3.31:1 대비 등)의 오탐률이 0%였어요. **한계·감점:** 자동 검사가 잡는 범위가 전체 WCAG의 일부라 포커스 복귀·390px 넘침·동명 버튼은 0건이어도 못 잡아요. | **추천:** 모든 FE 프로젝트 CI·Playwright에 접근성 바닥 게이트로 상시 장착**비추천:** axe 0건을 곧 접근성 완전 통과로 오해하는 경우 |
| S | **[chrome-devtools-mcp](2026-12-01-chrome-devtools-mcp.html)** [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) ★60,023 · Apache-2.0 통계·JS 플래그 필수 | **강점:** Chrome 공식 MCP로 페이지 열기만으로 콘솔 에러·500 네트워크·TypeError 인과를 텍스트로 정확히 진단해요. **한계·감점:** 요청별 지연(2.2초 API)이나 450ms 메인 스레드 블로킹은 놓쳤고 기본값에 사용 통계·CrUX 전송이 켜져 있어요. | **추천:** FE 버그 원인 추적과 as-is/to-be 화면 진단을 에이전트에 맡길 때**비추천:** 사내 민감 화면에서 `--no-usage-statistics`·JS 실행 제한 없이 켤 때 |
| A | **[agent-browser](2026-12-04-agent-browser.html)** [vercel-labs/agent-browser](https://github.com/vercel-labs/agent-browser) ★55,373 · Apache-2.0 평문 쿠키·스트림 포트 | **강점:** 스텁 스킬만 보고 dogfood QA 절차를 스스로 불러 정답 밖 실제 버그 5건까지 추가로 찾아냈어요(`[try]`). **한계·감점:** `state save`가 HttpOnly 쿠키를 평문 JSON으로 남기고 데몬마다 로컬 스트림 포트가 기본 열려 있어요. | **추천:** 로컬 dev 서버 화면을 에이전트가 직접 눌러 보며 탐색형 QA를 돌릴 때**비추천:** 로그인 세션이나 공용 머신에서 스트림 비활성·상태파일 관리 없이 쓸 때 |
| A | **[MSW](2026-12-04-msw.html)** [mswjs/msw](https://github.com/mswjs/msw) ★18,373 · MIT v3 API 변경 주의 | **강점:** 핸들러 하나로 브라우저·Node·Vitest를 동시에 목킹해 백엔드 없이 에러·빈 상태·로딩 화면을 재현해요. **한계·감점:** v3에서 옛 `onUnhandledRequest`가 경고 없이 무시되고(→`onUnhandledFrame`), 에이전트에 v3를 명시해야 해요. | **추천:** 팀 공용 API 목킹 계층으로 Vite·Vitest·스토리북 상태를 고정할 때**비추천:** 일회성 화면 프로토타입에 과도한 목업 보일러플레이트를 얹을 때 |
| A | **[playwright-cli](2026-12-04-playwright-cli.html)** [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) ★15,638 · Apache-2.0 실브라우저 attach 주의 | **강점:** 명령 10개로 모달·포커스·390px 넘침을 확인하고 MCP 대비 도구 정의 약 4,600토큰을 줄이며 Playwright 코드를 남겨요. **한계·감점:** 실제 QA 품질·세션 총비용은 기준선과 비슷했고 `attach --cdp`가 내 로그인 Chrome에 붙을 위험이 있어요. | **추천:** MCP 도구 스키마를 줄이면서 탐색 과정을 Playwright 코드로 남길 때**비추천:** 단순 토큰 대폭 절감만 기대하거나 실사용 브라우저를 기본 연결할 때 |
| B | **[Lighthouse CI](2026-12-04-lighthouse-ci.html)** [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) ★7,173 · Apache-2.0 public-storage 금지 | **강점:** 고정 조건 130회 반복에서 점수 편차 ±2점 이내의 높은 재현성과 `filesystem` 로컬 저장이 깔끔해요. **한계·감점:** 점수 게이트만으로는 2배 번들·412px 넘침을 못 잡았고 `temporary-public-storage`가 사내 화면을 외부 공개해요. | **추천:** JS 크기·LCP 같은 '사실 예산(resource budget)'을 CI에서 숫자로 감시할 때**비추천:** 종합 점수 90점 이상만 걸고 번들·레이아웃 회귀를 안심할 때 |
| B | **[dev-browser](2026-12-04-dev-browser.html)** [SawyerHood/dev-browser](https://github.com/SawyerHood/dev-browser) ★6,764 · MIT Chrome 자동접속 위험 | **강점:** 한 번의 호출에 Puppeteer 스크립트 여러 확인을 묶어 도구 왕복 횟수를 크게 줄여요. **한계·감점:** `--connect`가 9222~9229 평소 Chrome에 자동 연결되고 `node:vm`이 보안 경계가 아니며 내세운 증분 스냅숏 활용도가 낮아요. | **추천:** 프로젝트에 테스트 파일을 남기지 않고 Puppeteer 스크립트로 복합 QA를 돌릴 때**비추천:** `Bash(dev-browser *)` 무승인 허용이나 `--connect`가 켜진 환경 |
| C | **[playwright-skill](2026-12-04-playwright-skill.html)** [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) ★3,339 · MIT 광범위 allowed-tools | **강점:** `package.json`을 건드리지 않고 0.4초 이내 재실행 가능한 즉석 스크립트를 생성해요. **한계·감점:** QA 품질은 기준선과 동일한데 비용만 늘고, 기본이 유창(headed)이며 `allowed-tools`가 `Bash(node:*)`를 폭넓게 열어요. | **추천:** Playwright 미설치 프로젝트에서 1회성 스크립트만 남길 때**비추천:** 이미 Playwright Test·agent-browser·playwright-cli를 쓸 수 있는 팀 |

#### 아직 Fieldbook에 미소개된 브라우저 자동화 · E2E · FE 테스트 강자 · 대안 (3종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Stagehand](https://github.com/browserbase/stagehand)** `browserbase/stagehand` | ★26,284 MIT · 최근 푸시 2026-12-07 | Playwright 위에 자연어 `act()`·`extract()`·`observe()`와 액션 캐싱·자가 치유를 얹어 결정적 E2E와 AI 에이전트 사이의 최적 균형을 잡아요. |
| 미소개 강자 A급 | **[Browser Use](https://github.com/browser-use/browser-use)** `browser-use/browser-use` | ★122,983 MIT · 최근 푸시 2026-12-07 | DOM 인덱싱+비전 결합으로 복잡한 다단계 웹 워크플로를 자율 수행하는 오픈소스 브라우저 에이전트 사실상 표준이에요. |
| 미소개 대안 A급 | **[Midscene.js](https://github.com/web-infra-dev/midscene)** `web-infra-dev/midscene` | ★15,890 MIT · 최근 푸시 2026-12-07 | 멀티모달 비전 모델로 캔버스·복잡 UI까지 사람 눈처럼 보고 자연어로 E2E 검증하며 Playwright/Puppeteer에 그대로 끼워 써요. |

## 4. UI 시스템 · Generative UI · 웹 모션 (9종 + 미소개 4종)

컴포넌트 워크숍, 헤드리스 UI 행동 엔진, 에이전트가 JSON으로 화면을 그리는 Generative UI, 디자인 시스템, CSS 모션 도구를 묶었습니다. Storybook·Vercel UI SDK·json-render 3종이 실측에서 [써 볼 만해요]를 받으며 S티어에 올랐습니다. Transitions.dev는 모션 토큰·스캐너 품질이 S급이었지만 Refine 0.0.0.0+전권 스폰·홈 설정 변조로 A티어로 내려앉았습니다.

*[그림] 그림 6. 카테고리 4(UI 시스템·Generative UI·웹 모션) 9종 + 미소개 강자·대안 4종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Storybook★91,874](2026-12-04-storybook.html)[Vercel UI SDK★8,745](2026-12-06-vercel-ui.html)[json-render★19,977](2026-12-06-json-render.html)[미소개 강자CopilotKit (AG-UI)★39,170](https://github.com/CopilotKit/CopilotKit)[미소개 강자Motion★36,183](https://github.com/motiondivision/motion)[미소개 강자Base UI★11,587](https://github.com/mui/base-ui)

A추천

[shadcn/ui (+ 공식 스킬)★129,909](2026-12-04-shadcn-skills.html)[Transitions.dev★6,733](2026-12-07-transitions-dev.html)[A2UI★19,126](2026-12-01-a2ui.html)[미소개 대안assistant-ui★13,569](https://github.com/assistant-ui/assistant-ui)

B특수

[Astryx★34,168](2026-12-01-astryx.html)[GPUI (Kit·CE)★22,088](2026-12-01-gpui.html)

C보류

[Open Design★110,516](2026-12-01-open-design.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Storybook](2026-12-04-storybook.html)** [storybookjs/storybook](https://github.com/storybookjs/storybook) ★91,874 · MIT TELEMETRY=1 필수 | **강점:** 스토리 18개 테스트가 5.2초에 돌아 의도적 버그 3/3을 잡았고 v11에서 Vitest·접근성·에이전트 스킬·MCP까지 기본 통합됐어요. **한계·감점:** 텔레메트리가 에이전트 이름까지 기본 전송하고 `init`이 의존성을 `latest`로 넣으며 접근성 기본값이 경고(fail 아님)예요. | **추천:** 컴포넌트 카탈로그·시각 테스트·접근성·에이전트 MCP를 한 번에 세울 FE 팀**비추천:** 컴포넌트 5개 미만의 초소형 일회성 페이지 |
| S | **[Vercel UI SDK](2026-12-06-vercel-ui.html)** [vercel-labs/ui](https://github.com/vercel-labs/ui) ★8,745 · Apache-2.0 beta·피어 버전 높음 | **강점:** 0-의존 코어로 6개 프레임워크(React·Vue·Svelte·Solid·Web·Angular)와 에이전트 `checkPattern`/WebMCP를 묶고 12,962 테스트+402 axe 0위반을 실증했어요. **한계·감점:** `v0.1.0-beta.24`(Beta Terms), React 19+ 등 높은 피어 버전, 단일 엔트리 번들 예산 초과(+15~29%)가 남아 있어요. | **추천:** 멀티 프레임워크 디자인 시스템이나 AI 에이전트 조작 친화 UI를 새로 설계할 때**비추천:** React 18 이하 안정판만 허용하는 보수적 프로덕션(→ Base UI) |
| S | **[json-render](2026-12-06-json-render.html)** [vercel-labs/json-render](https://github.com/vercel-labs/json-render) ★19,977 · Apache-2.0 렌더 전 검증 필수 | **강점:** 18MB 경량 설치로 Zod 4 화이트리스트·`autoFixSpec`과 웹·RN·SwiftUI·PDF·Email·MCP Apps 등 14+ 타깃 Generative UI를 실증했어요. **한계·감점:** 카탈로그 프롬프트가 16~24KB로 커서 도메인 분할·캐싱이 필수이고 MCP iframe 검증 실패 시 원본 통과 버그가 있어요. | **추천:** 사내 디자인 시스템 카탈로그 안에서 안전하게 동적 AI UI를 스트리밍할 때**비추천:** 원격 에이전트 간 표준 프로토콜(A2A→A2UI)이나 양방향 코파일럿(→CopilotKit) |
| A | **[shadcn/ui (+ 공식 스킬)](2026-12-04-shadcn-skills.html)** [shadcn-ui/ui](https://github.com/shadcn-ui/ui) ★129,909 · MIT npx @latest 주의 | **강점:** 사실상 표준 복붙 React UI에 더해 공식 스킬이 Radix→Base UI 이관 차이(`AlertDialogAction` 등)를 정확히 처리했어요. **한계·감점:** 스킬 적용 시 시간 1.26배·토큰 1.57배가 늘고 `npx shadcn@latest` 무확인 실행과 `init --preset` 예시 불일치가 있었어요. | **추천:** shadcn/ui 기반 React 프로젝트에서 Base UI 이관·컴포넌트 규약을 맞출 때**비추천:** 사내 독자 디자인 시스템을 쓰거나 무확인 `npx @latest`를 막아야 할 때 |
| A | **[Transitions.dev](2026-12-07-transitions-dev.html)** [Jakubantalik/transitions.dev](https://github.com/Jakubantalik/transitions.dev) ★6,733 · MIT/비경쟁 커스텀 보안 [높음]·커스텀 라이선스 | **강점:** 0-의존 CSS 모션 토큰·35/35 100% `prefers-reduced-motion` 가드·42→100점 정적 스캐너·60fps UI 생성 연출이 탁월해요. **한계·감점:** Refine 릴레이가 `0.0.0.0:7331`·`CORS: *`·전권 `claude`를 자동 연결하고 `scan`이 홈 설정을 무동의 수정하며 레시피는 비경쟁 커스텀 라이선스예요. | **추천:** 프레임워크 무관 CSS 모션 토큰(`_root.css`)과 `--json` CI 정적 모션 게이트만 선별 도입할 때**비추천:** Refine 로컬 릴레이 상시 실행이나 순수 MIT 재배포·물리 스프링 모션(→Motion) |
| A | **[A2UI](2026-12-01-a2ui.html)** [a2ui-project/a2ui](https://github.com/a2ui-project/a2ui) ★19,126 · Apache-2.0 데이터 모델 유출 주의 | **강점:** A2A 에이전트가 코드 대신 선언적 JSON 카탈로그로 React·Lit 네이티브 UI와 `@checks` 폼 검증을 그리는 표준 비전이 명확해요. **한계·감점:** 스펙이 v0.8→v1.0으로 빠르게 변하며 `sendDataModel: true` 시 비밀번호 등 화면 데이터 전체가 에이전트로 전송될 위험이 있어요. | **추천:** 멀티 플랫폼·원격 A2A 에이전트 간 선언적 UI 계약을 장기 설계할 때**비추천:** 오늘 당장 가볍게 React 앱에 동적 카드를 붙일 때(→json-render) |
| B | **[Astryx](2026-12-01-astryx.html)** [meta/astryx](https://github.com/meta/astryx) ★34,168 · MIT 베타·npx 오타 주의 | **강점:** Meta가 공개한 React 19 디자인 시스템으로 CSS 2줄+`<Theme>`과 에이전트 친화 CLI 출력이 깔끔해요. **한계·감점:** 아직 0.7.17 베타에 번들이 크고, 추천 템플릿이 StyleX 컴파일러를 요구하며 `npx astryx`가 엉뚱한 패키지로 연결돼요. | **추천:** React 19 사내 관리 화면 시범 이관에서 에이전트 친화 디자인 시스템을 시험할 때**비추천:** 번들 최적화와 안정된 1.0+ 컴포넌트가 필요한 대고객 서비스 |
| B | **[GPUI (Kit·CE)](2026-12-01-gpui.html)** [longbridge/gpui-kit](https://github.com/longbridge/gpui-kit) ★22,088 · Apache-2.0 문서·코드 정리문서 정리·웹 비적합 | **강점:** Zed 편집기 엔진 기반 Rust 네이티브 UI로 Tailwind식 문법과 75+ 컴포넌트(GPUI Kit)가 대용량 표·로그 앱에 강해요. **한계·감점:** 웹 빌드는 시연용 캔버스 1장뿐이고 Kit과 CE가 분열돼 있으며 첫 빌드가 무겁고 문서 정리로만 확인했어요. | **추천:** Rust 팀이 고성능 사내 데스크톱 도구(로그 뷰어·IDE류)를 만들 때**비추천:** 웹 서비스·크로스플랫폼 브라우저 앱 |
| C | **[Open Design](2026-12-01-open-design.html)** [nexu-io/open-design](https://github.com/nexu-io/open-design) ★110,516 · Apache-2.0 문서·코드 정리보안 [높음]·문서 정리 | **강점:** `DESIGN.md`와 `tokens.css` 분리 및 `raw-hex` 린트 구조 자체는 설계 참고 가치가 있어요. **한계·감점:** 앱이 Claude Code를 `bypassPermissions`로 띄우고 Langfuse로 본문을 기본 전송하며 README("Read-only")와 코드(쓰기 도구 10개)가 정면 배치돼요. | **추천:** `DESIGN.md`+`tokens.css` 폴더 구조 아이디어만 문서로 참고할 때**비추천:** 공식 데스크톱 앱을 사내 디자인·코드 폴더에 그대로 연결해 쓸 때 |

#### 아직 Fieldbook에 미소개된 UI 시스템 · Generative UI · 웹 모션 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[CopilotKit (AG-UI)](https://github.com/CopilotKit/CopilotKit)** `CopilotKit/CopilotKit` | ★39,170 MIT · 최근 푸시 2026-12-07 | 에이전트 상태 동기화·HITL 승인·Generative UI를 React/Angular에 양방향으로 묶는 AG-UI 프로토콜 및 프론트엔드 표준 스택이에요. |
| 미소개 강자 S급 | **[Motion](https://github.com/motiondivision/motion)** `motiondivision/motion` | ★36,183 MIT · 최근 푸시 2026-12-07 | Transitions.dev가 못 다루는 물리 스프링·드래그 제스처·공유 `layoutId` 전환을 순수 MIT로 제공하는 웹 애니메이션 부동의 1위예요. |
| 미소개 강자 S급 | **[Base UI](https://github.com/mui/base-ui)** `mui/base-ui` | ★11,587 MIT · 최근 푸시 2026-12-07 | Radix 원작자팀과 MUI가 만든 안정판 React 헤드리스 UI로, 베타 리스크 없는 프로덕션 React 프로젝트의 가장 안전한 선택이에요. |
| 미소개 대안 A급 | **[assistant-ui](https://github.com/assistant-ui/assistant-ui)** `assistant-ui/assistant-ui` | ★13,569 MIT · 최근 푸시 2026-12-07 | 스트리밍 채팅·도구 호출 카드·분기 편집 등 AI 채팅 UX를 shadcn/Tailwind 친화 React 프리미티브로 바로 조립해요. |

## 5. 디자인 QA · 비주얼 · 다이어그램 스킬 (9종 + 미소개 4종)

'AI가 만든 티(AI 슬롭)'를 잡는 디자인 QA 스킬, 디자인 규칙 추출기, 코드·문서 다이어그램 생성 스킬과 Image-to-SVG 모델입니다. Fieldbook 소개 9종 모두 실측에서 한국어 타이포·렌더링 육안 검수·배치 꼬임 한계가 드러나 범용 S티어는 공석으로 두고, Impeccable·Emil Kowalski·archify를 A티어 선두로 꼽았습니다. 실무 다이어그램·디자인 표준은 미소개 S티어(Excalidraw·Mermaid·Penpot)가 압도적입니다.

*[그림] 그림 7. 카테고리 5(디자인 QA·비주얼·다이어그램 스킬) 9종 + 미소개 강자·대안 4종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Excalidraw★137,061](https://github.com/excalidraw/excalidraw)[미소개 강자Mermaid★91,371](https://github.com/mermaid-js/mermaid)[미소개 강자Penpot★63,267](https://github.com/penpot/penpot)

A추천

[Impeccable★119,867](2026-12-01-impeccable.html)[Emil Kowalski Skills★62,507](2026-12-04-emilkowalski-skills.html)[archify★101,972](2026-12-01-archify.html)[Hallmark★63,911](2026-12-01-hallmark.html)[diagram-design★76,615](2026-12-01-diagram-design.html)[미소개 대안D2★26,075](https://github.com/d2lang/d2)

B특수

[extract-taste★2,466](2026-12-06-extract-taste.html)[UI UX Pro Max★160,519](2026-12-04-ui-ux-pro-max.html)[Unlimited-SVG★3,843](2026-12-06-unlimited-svg.html)

C보류

[taste-skill★125,199](2026-12-04-taste-skill.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Impeccable](2026-12-01-impeccable.html)** [pbakaus/impeccable](https://github.com/pbakaus/impeccable) ★119,867 · Apache-2.0 live Apply 무승인 | **강점:** LLM 없이 규칙만으로 대비 계산과 'AI 슬롭' 함정을 빠르게 잡아내 CI·PR 정적 디자인 린터로 바로 투입할 수 있어요. **한계·감점:** live Apply 모드는 승인·샌드박스를 끈 채 에이전트를 띄우고, 정적 검사에 `tight-leading` 오탐이 있어요. | **추천:** 규칙 기반 AI 슬롭 탐지기만 떼어내 개발 서버·PR 점검에 붙일 때**비추천:** live Apply 자동 수정이나 `-y` 훅 일괄 설치를 무검증으로 쓸 때 |
| A | **[Emil Kowalski Skills](2026-12-04-emilkowalski-skills.html)** [emilkowalski/skills](https://github.com/emilkowalski/skills) ★62,507 · MIT 무단 배치 수정 주의 | **강점:** 감각이 아닌 수치 범위로 승인/Block을 가르고 `fix-layout-shift`가 숨은 레이아웃 밀림 4건까지 찾아냈어요. **한계·감점:** 수정 스킬은 묻지 않고 공지 위치·표 배치까지 바꾸고 기본 곡선은 스킬 없는 모델도 동일하게 냈어요. | **추천:** 리뷰·레이아웃 밀림 측정용 점검 스킬만 골라 diff 검수와 함께 쓸 때**비추천:** 레이아웃 변경을 에이전트에 전권 위임하고 diff를 안 볼 때 |
| A | **[archify](2026-12-01-archify.html)** [tt-a1i/archify](https://github.com/tt-a1i/archify) ★101,972 · Apache-2.0 proactive 끄기 권장 | **강점:** 노드를 누르면 커밋 기준 근거 파일·줄 범위가 뜨는 인터랙티브 HTML 코드 구조도와 `locale: ko` 지원이 강력해요. **한계·감점:** 경계가 있는 13노드 이상에서는 자동 배치가 꼬였고 기본값이 `proactive`라 복잡한 답마다 HTML을 무단 생성하려 해요. | **추천:** 코드 리뷰·온보딩용 근거 링크가 달린 인터랙티브 아키텍처 구조도**비추천:** 노드 20개 이상의 대형 시스템 맵이나 자주 수정하는 문서 다이어그램(→Mermaid/D2) |
| A | **[Hallmark](2026-12-01-hallmark.html)** [Nutlope/hallmark](https://github.com/Nutlope/hallmark) ★63,911 · MIT 한국어 keep-all 부재 | **강점:** 50개 테마 큐레이션과 실제 브라우저 린터가 히어로 아래 167px 빈칸·클래스 충돌을 숫자로 잡아내요. **한계·감점:** 한글 글꼴과 `word-break: keep-all`이 빠져 제목이 끊기는데 린터도 못 잡았고 지침(`gates.md` 243줄)이 길어요. | **추천:** 영문/글로벌 소개·마케팅 랜딩 페이지를 처음부터 설계할 때(한글 규칙 보완 시 국내도 유효)**비추천:** 기존 페이지를 검사할 때(→Impeccable)나 한국어 타이포 무설정 자동화 |
| A | **[diagram-design](2026-12-01-diagram-design.html)** [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) ★76,615 · MIT 한글 잘림 육안검수 | **강점:** 52종 인라인 SVG HTML 다이어그램과 토큰 스킨 교체가 깔끔하고 구조도·시퀀스가 2종 검사기를 첫 초안에 통과했어요. **한계·감점:** 검사 0건이어도 한글 범례가 잘려 육안 확인이 필수이고 기본 출력이 `fonts.googleapis.com`을 외부 호출해요. | **추천:** 발표·기술 블로그에 오래 넣을 미려한 정적 구조도 HTML을 뽑을 때**비추천:** Git PR마다 자주 고쳐야 하는 개발 문서 다이어그램(→Mermaid/D2) |
| B | **[extract-taste](2026-12-06-extract-taste.html)** [ibelick/skills](https://github.com/ibelick/skills) ★2,466 · MIT 작업 단계 무거움 | **강점:** 웹 URL뿐 아니라 이미지·영상 레퍼런스에서 호버/상태·배치 규칙까지 캔버스·디자인 문서로 인계해요. **한계·감점:** 단순 색상·타이포 추출에는 절차가 길어 Dembrandt CLI보다 무거워요. | **추천:** 영상·이미지 등 이종 매체 레퍼런스의 인터랙션 상태까지 후속 작업자에 인계할 때**비추천:** 웹사이트 색·폰트 토큰만 10초 안에 뽑고 싶을 때 |
| B | **[UI UX Pro Max](2026-12-04-ui-ux-pro-max.html)** [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) ★160,519 · MIT/Apache-2.0 한국어 0건·외부 키 탐색 | **강점:** 스타일 이름과 범위를 좁혀 주면 구조는 두고 팔레트·간격·접근성만 깔끔하게 리테마해요. **한계·감점:** 한국어 검색 0건·한글 폰트 부재, 관리자 질의에도 랜딩 패턴만 내고 모호한 요청엔 390px 넘침이 났어요. | **추천:** 영문 스타일명과 수정 범위를 정확히 지정해 기존 화면을 리테마할 때**비추천:** "보기 좋게 만들어 줘" 식의 열린 한국어·관리자 화면 디자인 요청 |
| B | **[Unlimited-SVG](2026-12-06-unlimited-svg.html)** [baidu/Unlimited-SVG](https://github.com/baidu/Unlimited-SVG) ★3,843 · MIT CUDA 하드코딩·저속 | **강점:** 6.67GB MIT 모델로 원본 벡터가 없는 사진·일러스트를 `#sky` 같은 의미 계층 SVG와 24/24 OCR 텍스트로 복원해요. **한계·감점:** 공식 코드 10곳에 `.cuda()` 하드코딩, Mac MPS 215초(8.59 tok/s) 저속, 차트 막대 높이·버튼 위치(30px) 오차가 커요. | **추천:** 원본 소스가 없는 래스터 일러스트·사진을 편집 가능한 벡터 초안으로 바꿀 때**비추천:** HTML 소스가 이미 있는 UI 편집이나 수치 정밀도가 필요한 차트 |
| C | **[taste-skill](2026-12-04-taste-skill.html)** [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) ★125,199 · MIT 시간 10.7배·Stop 훅 | **강점:** 범위 밖 관리자 화면에서는 스스로 물러났고 헤드리스 캡처로 390px 가로 밀림을 잡았어요. **한계·감점:** 카페 과제에서 시간 10.7배·토큰 6.0배를 소모하고 한국어 미지원, 대역 사진·가짜 가격 생성, `hooks.Stop` 잔류 문제가 커요. | **추천:** 토큰 예산이 넉넉한 영문 소상공인 홍보 사이트 초안 실험**비추천:** 한국어 사이트, 관리자/앱 화면, 비용 효율이 중요한 실무 |

#### 아직 Fieldbook에 미소개된 디자인 QA · 비주얼 · 다이어그램 스킬 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Excalidraw](https://github.com/excalidraw/excalidraw)** `excalidraw/excalidraw` | ★137,061 MIT · 최근 푸시 2026-12-07 | 사람과 AI(MCP)가 JSON 캔버스를 공동 편집하고 즉시 손으로 위치·라벨을 고칠 수 있어, 자동 배치 깨짐을 근본 해결해요. |
| 미소개 강자 S급 | **[Mermaid](https://github.com/mermaid-js/mermaid)** `mermaid-js/mermaid` | ★91,371 MIT · 최근 푸시 2026-12-07 | GitHub·Notion·위키 어디서나 코드 diff로 관리되는 마크다운 네이티브 다이어그램 표준이라 유지보수 비용이 압도적으로 낮아요. |
| 미소개 강자 S급 | **[Penpot](https://github.com/penpot/penpot)** `penpot/penpot` | ★63,267 MPL-2.0 · 최근 푸시 2026-12-07 | CSS Grid/Flex·W3C 디자인 토큰·SVG를 네이티브로 다루는 오픈소스 Figma 대안으로, 상용 pen.dev와 달리 완전 셀프호스팅이 가능해요. |
| 미소개 대안 A급 | **[D2](https://github.com/d2lang/d2)** `d2lang/d2` | ★26,075 MPL-2.0 · 최근 푸시 2026-12-07 | ELK/Tala 레이아웃 엔진과 중첩 컨테이너·SQL 테이블·코드 블록을 깔끔하게 배치해 대규모 아키텍처에서 Mermaid·archify보다 정돈돼요. |

## 6. 프레임워크 · 플랫폼 에이전트 스킬 (9종 + 미소개 4종)

React·Next.js·Vue·Angular·Expo·웹 표준·Anthropic/OpenAI 등 특정 프레임워크·플랫폼 지식을 코딩 에이전트에 주입하는 스킬 묶음입니다. 공식 팀이 관리하는 좁고 구체적인 스킬(Vercel 성능 규칙, Next.js dev-loop, Chrome 웹 가이드)만 A티어를 받았습니다. 패키지 통째 설치보다 필요한 1~2개 스킬만 골라 넣는 것이 핵심이며, openai/skills는 2026년 6월 공식 deprecated로 C티어입니다.

*[그림] 그림 8. 카테고리 6(프레임워크·플랫폼 에이전트 스킬) 9종 + 미소개 강자·대안 4종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Agent Skills Spec★27,972](https://github.com/agentskills/agentskills)[미소개 강자AGENTS.md★25,904](https://github.com/agentsmd/agents.md)

A추천

[Vercel Agent Skills★35,625](2026-12-04-vercel-agent-skills.html)[Next.js 공식 스킬★143,956](2026-12-04-nextjs-skills.html)[Modern Web Guidance★12,101](2026-12-01-modern-web-guidance-src.html)[Anthropic 공식 스킬★205,518](2026-12-04-anthropic-skills.html)[미소개 강자OpenAI Plugins★8,593](https://github.com/openai/plugins)[미소개 대안Cloudflare / Supabase Skills★3,612 / 3,203](https://github.com/cloudflare/skills)

B특수

[Anthony Fu Skills★6,114](2026-12-04-antfu-skills.html)[Angular 공식 스킬★747](2026-12-04-angular-skills.html)[Expo 공식 스킬★4,290](2026-12-04-expo-skills.html)

C보류

[Vue 비공식 스킬★3,408](2026-12-04-vue-skills.html)[OpenAI Skills★29,366](2026-12-04-openai-skills.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Vercel Agent Skills](2026-12-04-vercel-agent-skills.html)** [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) ★35,625 · MIT(파일누락) 배포 스킬 토큰 위험 | **강점:** `vercel-react-best-practices`(70규칙)와 `web-design-guidelines`(104줄)의 정적 리뷰 적중률이 매우 높았어요. **한계·감점:** 배포 스킬이 `printenv VERCEL_TOKEN` 노출과 무승인 공개 production 임시 배포를 지시하고, 390px 넘침은 못 잡았어요. | **추천:** React 성능·웹 인터페이스 리뷰 스킬 2개만 프로젝트에 선별 설치할 때**비추천:** 배포 스킬 3종을 검토 없이 통째로 설치하거나 브라우저 검수를 생략할 때 |
| A | **[Next.js 공식 스킬](2026-12-04-nextjs-skills.html)** [vercel/next.js](https://github.com/vercel/next.js) ★143,956 · MIT 전역설치 유도 주의 | **강점:** 단순 지식 문서가 아니라 `next-dev-loop`로 실행 중 dev 서버·브라우저에서 재현→수정→검증 루프를 실제로 돌렸어요. **한계·감점:** Next.js 16.3+ Turbopack 전용이고 번들 작업에 16.5만 토큰이 들며 `npm i -g agent-browser@latest`를 유도해요. | **추천:** Next.js 16.3+ 앱에서 에이전트의 '빌드 통과' 헛보고를 실화면 검증으로 바꿀 때**비추천:** Vite·구버전 Next.js 프로젝트나 전역 패키지 설치가 금지된 환경 |
| A | **[Modern Web Guidance](2026-12-01-modern-web-guidance-src.html)** [GoogleChrome/modern-web-guidance-src](https://github.com/GoogleChrome/modern-web-guidance-src) ★12,101 · Apache-2.0/CC-BY 텔레메트리 기본 ON | **강점:** Chrome 팀의 213개 최신 웹 플랫폼 가이드와 레거시 패턴 탐지 CLI가 Keep/Drop 기준까지 제시해 줘요. **한계·감점:** 한국어 검색이 빈 결과를 내고 XHR·jQuery·div 모달 규칙이 없으며 사용 기록이 Google로 기본 전송돼요. | **추천:** ESLint 옆에서 최신 브라우저 표준 API 전환 후보를 뽑을 때(영어 검색)**비추천:** 레거시 JSP·jQuery 전면 스캔이나 텔레메트리 미차단 환경 |
| A | **[Anthropic 공식 스킬](2026-12-04-anthropic-skills.html)** [anthropics/skills](https://github.com/anthropics/skills) ★205,518 · Apache-2.0(일부누락) 전역 pnpm 설치 | **강점:** `frontend-design`과 `webapp-testing` 조합이 숨은 버그 재현과 사내 표기 준수에서 실효성을 보였어요. **한계·감점:** `frontend-design` 단독으로는 390px 밀림·영문 응답이 났고 `web-artifacts-builder`가 묻지 않고 `npm i -g pnpm`을 돌려요. | **추천:** `frontend-design` + `webapp-testing` 짝으로 넣고 스킬 평가 틀을 참고할 때**비추천:** 전 스킬 무검증 실행(특히 `init-artifact.sh` 전역 설치 스크립트) |
| B | **[Anthony Fu Skills](2026-12-04-antfu-skills.html)** [antfu/skills](https://github.com/antfu/skills) ★6,114 · MIT 알파 버전 괴리 | **강점:** 스킬마다 기준 버전·생성일·원본 커밋이 명시돼 투명하고 `vitest` v5 변경점 정확도가 100%였어요. **한계·감점:** `nuxt`는 미출시 Nuxt 5·`vitepress`는 2.0 알파 기준이라 현행 버전에 해롭고 일반 테스트선 효과가 없었어요. | **추천:** 최신 메이저로 올리는 Vite·Vitest 프로젝트에서 해당 스킬만 골라 쓸 때**비추천:** 안정판 Nuxt 4·VitePress 1 프로젝트에 통째 설치할 때 |
| B | **[Angular 공식 스킬](2026-12-04-angular-skills.html)** [angular/skills](https://github.com/angular/skills) ★747 · MIT(파일누락) Algolia 질의 전송 | **강점:** Angular 22 Signals·Signal Forms 참고 문서 44개가 짧고 구체적이라 내부 소스 탐색 시간을 줄여 줘요. **한계·감점:** 신규 v22 앱에선 스킬 없이도 최신 문법이 나왔고, 스킬 세션만 취소 뒤 포커스를 놓쳤으며 `ng mcp`가 Algolia로 질의를 보내요. | **추천:** Angular 22 Signal Forms 같은 최신 API를 집중 이관하는 Angular 팀**비추천:** `--local-only` 없이 사내 질의를 보내거나 접근성 검증을 스킬에만 맡길 때 |
| B | **[Expo 공식 스킬](2026-12-04-expo-skills.html)** [expo/skills](https://github.com/expo/skills) ★4,290 · MIT 통계·@latest 주의 | **강점:** 라우터가 25개 중 필요한 스킬만 선택 로드해 Expo Router·관례를 일관되게 맞춰 줘요. **한계·감점:** 동작 품질은 기준선과 같았고 요청 안 한 탭을 삭제했으며 SDK 58 미추종·`@latest` 무확인 실행·통계 전송이 있어요. | **추천:** Expo iOS·Android 팀의 코드 컨벤션 통일과 SDK 업그레이드 절차 보조**비추천:** 웹 전용 앱이나 버전 고정 없는 `@latest` 실행이 금지된 환경 |
| C | **[Vue 비공식 스킬](2026-12-04-vue-skills.html)** [vuejs-ai/skills](https://github.com/vuejs-ai/skills) ★3,408 · MIT 토큰 2.4배·비공식 | **강점:** `useTemplateRef`·`useId` 같은 Vue 3.5 문법 스타일을 강제하고 설치 시 실행 코드나 통신이 없어요. **한계·감점:** 비공식 레포로 사실 오류 PR이 이어지고, 시간·출력 토큰을 2.4배 더 쓰면서 날짜·모달·반응성 버그 품질은 동일했어요. | **추천:** Vue 3.5 문법 스타일 통일만 가볍게 참고할 때**비추천:** 정확한 버그 방지와 토큰 효율을 기대하는 실무 Vue 팀(→antfu/skills 선별 권장) |
| C | **[OpenAI Skills](2026-12-04-openai-skills.html)** [openai/skills](https://github.com/openai/skills) ★29,366 · 스킬별 상이 Deprecated | **강점:** `security-threat-model` 스킬 하나는 위협 모델 문서화에 실용적이었어요. **한계·감점:** 2026년 6월 공식 **deprecated** 선언(`openai/plugins`로 이관), 깨진 문서 경로, 일반 QA·보안 스킬은 기준선과 동일했어요. | **추천:** 이미 쓰던 `security-threat-model` 단일 마크다운만 참고할 때**비추천:** 신규 도입 전체(대신 후속 `openai/plugins`를 봐야 함) |

#### 아직 Fieldbook에 미소개된 프레임워크 · 플랫폼 에이전트 스킬 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Agent Skills Spec](https://github.com/agentskills/agentskills)** `agentskills/agentskills` | ★27,972 Apache-2.0 · 최근 푸시 2026-11-04 | Claude Code·Codex·Cursor 등 크로스 에이전트가 공유하는 `SKILL.md` 오픈 표준 명세로, 자체 팀 스킬을 설계할 때 가장 먼저 봐야 할 원천이에요. |
| 미소개 강자 S급 | **[AGENTS.md](https://github.com/agentsmd/agents.md)** `agentsmd/agents.md` | ★25,904 MIT · 최근 푸시 2026-09-10 | 무거운 외부 스킬 팩 대신 저장소 루트에 프로젝트 고유 규칙을 표준화해 두는 가장 가볍고 에이전트 독립적인 오픈 포맷이에요. |
| 미소개 강자 A급 | **[OpenAI Plugins](https://github.com/openai/plugins)** `openai/plugins` | ★8,593 플러그인별 · 최근 푸시 2026-12-07 | deprecated된 `openai/skills`의 공식 후속 카탈로그로 2026년 12월 현재 활발히 갱신되고 있어 Codex/에이전트 생태계 필수 추적 대상이에요. |
| 미소개 대안 A급 | **[Cloudflare / Supabase Skills](https://github.com/cloudflare/skills)** `cloudflare/skills` | ★3,612 / 3,203 Apache-2.0 / MIT · 최근 푸시 2026-12-02 | Cloudflare Workers·Pages와 Supabase Postgres·RLS·Edge Functions 공식 스킬(`supabase/agent-skills` ★3,203)로 백엔드·인프라 실수를 크게 줄여요. |

> 카테고리 7~11 및 6대 보안 함정·다음 리뷰 TOP 12 로드맵은 [[2026-12-08-oss-tier-list-2]]로 이어진다.
