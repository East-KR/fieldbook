---
name: oss-tier-list
description: Fieldbook 전체 116편(2026-12-01~12-07)에 소개된 오픈소스 112종을 용도별로 1:1 분류해 4종 이상 모인 11개 핵심 카테고리(101종)의 S·A·B·C 티어 순위(S 14·A 41·B 32·C 14)와 2026-12-08 GitHub API 실측 기반 미소개 강자·대안 42종을 정리한 종합 지도. 카테고리별 1순위 도구 선택, 6대 보안·기본값 함정, 상황별 10초 추천 스택, 다음 Fieldbook 리뷰 TOP 12 로드맵을 볼 때 읽는다.
aliases: ["Fieldbook 오픈소스 티어 순위", "오픈소스 티어표", "Fieldbook OSS Tier List", "미소개 오픈소스 대안"]
metadata:
  type: concept
  repo: East-KR/fieldbook
  tags: [에이전트, 에이전트 스킬, 에이전트 메모리, 디자인 시스템, 코드 리뷰, 에이전트 보안]
  status: tried
  last_verified: 2026-12-08
  sources: [2026-12-08-oss-tier-list, 2026-12-08-supermemory, 2026-12-11-rtk]
  evidence: repeated
---

## Current picture

- 2026-12-08 기준 Fieldbook `site/` 전수 116편을 1:1 용도 분류하면 개별 오픈소스 112종(`pdf-parsers` 1편→3종 분리, `orca-herdr`+`rex-orca-herdr` 2편→Orca·Herdr 2종 통합), 비공개 상용 2종(`pen.dev`·`Rex`), 개념·논문·벤치마크 5편으로 나뉜다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- 4종 이상 모인 핵심 카테고리는 11개(101종: 실측 90종 · 문서·코드 정리 11종)이며, 5축 기준(실측 30%·실무성 25%·보안 기본값 20%·차별성 15%·생태계 10%)으로 S 14종(13.9%)·A 41종(40.6%)·B 32종(31.7%)·C 14종(13.9%)을 배정했다. 4종 미만 4개 군(11종)은 티어 산정에서 제외하고 분류 맵에 투명하게 공개했다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- Fieldbook S티어 14종: [[deja-vu]](메모리), [[qmd]]·[[docling]](검색·파싱), [[playwright-test]]·[[vitest]]·[[axe-core]]·[[chrome-devtools-mcp]](브라우저·테스트), [[storybook]]·[[vercel-ui]]·[[json-render]](UI·GenUI), [[karpathy-skills]](워크플로 스킬), [[orca]](오케스트레이션, 전권 플래그 OFF 필수), [[promptfoo]](보안·평가, CI 모드), [[agentsview]](비용·관측). [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- 11개 카테고리별 미소개 강자(29종)·대안(13종) 총 42종을 2026-12-08 GitHub API로 실시간 교차 확인했다. 다음 심층 실측 1순위 TOP 12는 `OpenCode`(★231,633)·`GitHub Spec Kit`(★154,370)·`Excalidraw`(★137,061)·`Browser Use`(★122,983)·`RAGFlow`(★95,278)·`RTK`(★89,060)·`MinerU`(★84,841)·`OpenSpec`(★76,625)·`LiteLLM`(★64,688)·`CopilotKit`(★39,170)·`Langfuse`(★38,329)·`Serena`(★32,040)이다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]

다른 섹션: Verdict, Taxonomy, Top findings, Related.

## Verdict

- (판정) 브라우저·E2E 테스트(4/10 S)와 UI·Generative UI(3/9 S)는 실무 표준 기본값이 명확히 확립된 반면, 에이전트 메모리·워크플로 스킬·토큰 압축은 스타 수와 실측 품질의 괴리가 크므로 가벼운 기준선(`deja-vu`·`Karpathy Skills`·`agentsview`)으로 시작해 선별 확장하는 전략이 가장 안전하다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- (판정) 116편을 가로질러 반복 적발된 6대 함정(`0.0.0.0` 무인증 8+종, 전권 우회 스폰 6+종, 홈 설정 무단 수정 14+종, 기본 텔레메트리 16+종, 평문 비밀값 10+종, 한국어 결함 15+종)이 S티어 탈락의 1순위 원인이었다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]

## Taxonomy

- 11대 티어 카테고리(101종): 1. 에이전트 메모리(12) · 2. 검색·RAG·문서 파싱(11) · 3. 브라우저 자동화·E2E·FE 테스트(10) · 4. UI 시스템·Generative UI·웹 모션(9) · 5. 디자인 QA·비주얼·다이어그램 스킬(9) · 6. 프레임워크·플랫폼 에이전트 스킬(9) · 7. 개발 워크플로·규율·페르소나 스킬(14) · 8. 코드 이해·리뷰·레거시 현대화(9) · 9. 에이전트 오케스트레이션·터미널 워크스페이스(9) · 10. 에이전트 보안·가드레일·평가(4) · 11. 비용·토큰 최적화·게이트웨이·관측(5). [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- 4종 미만 제외 4군(11종): 스킬 배포·프로토콜 인프라(3: `npx skills`, `TanStack Intent`, `Skills over MCP`), 게임·3D·그래픽스(3: `Game-Anything`, `ThreeRT`, `pixelcore`), 원격 데스크톱·Git·커널 인프라(3: `voxl`, `git-ai`, `nvdriver`), 언어·컴파일러·자동 최적화(2: `fast-anything`, `Truss`). [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]

## Top findings

- 디자인 QA·다이어그램(Cat 5), 프레임워크 스킬(Cat 6), 코드 이해·리뷰(Cat 8) 3개 카테고리는 Fieldbook 소개 도구 중 범용 S 충족자가 없어 공석으로 두고, A티어 상위권과 미소개 S급 강자(`Excalidraw`·`Mermaid`·`Penpot`, `Agent Skills Spec`·`AGENTS.md`, `Serena`·`ast-grep`)를 병치했다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- `Transitions.dev`는 0-의존 CSS 모션 토큰·42→100점 정적 스캐너 품질이 S급이지만 Refine `0.0.0.0:7331`+`CORS: *`+전권 스폰·홈 변조·비경쟁 커스텀 라이선스로 A티어에 배치됐다. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]

- 미소개 강자 S급으로 올린 Supermemory를 2026-12-08에 써 봤다([[supermemory]]): 표의 "TypeScript 기반 초고속 메모리·컨텍스트 엔진"과 달리 기억 서버는 저장소에 없고 비공개 Bun 바이너리로 나온다(무료 문서 1만 개). 검색·프로필은 수십 ms로 빨랐고, 기억 품질은 붙인 LLM에 달렸다(1회). [source: 2026-12-08-supermemory | as-of: 2026-12-08]
## Related

- [[cautions-patterns]]: 116편에서 반복 적발된 6대 보안·기본값 함정의 개별 주의점 목록. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[deja-vu]]: 에이전트 메모리 카테고리 유일한 S티어. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[playwright-test]]: 브라우저·E2E 테스트 카테고리 대표 S티어. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[storybook]]: UI 시스템 카테고리 대표 S티어. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[karpathy-skills]]: 개발 워크플로·규율 스킬 14종 중 유일한 S티어. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[orca]]: 에이전트 오케스트레이션·워크스페이스 S티어(전권 플래그 OFF 필수). [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[agentsview]]: 비용·토큰 관측 카테고리 S티어. [source: 2026-12-08-oss-tier-list | as-of: 2026-12-08]
- [[rtk]] — 이 글이 미소개 S급 1순위로 꼽고 "Headroom의 에러 소실·caveman의 오버헤드를 정면 돌파"한다고 적은 판단은 2026-12-11 실측으로 확인되지 않았다: 훅 기본 경로가 원인을 지킨 건 거의 줄이지 않았기 때문(1%)이고, 많이 줄인 `rtk log`는 원인을 잃었으며 Vitest 5에서는 실패 정보가 사라졌다. 조건부(cond)로 본다. [source: 2026-12-11-rtk | as-of: 2026-12-11]
