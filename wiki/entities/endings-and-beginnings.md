---
name: endings-and-beginnings
description: Armin Ronacher의 2026년 연말 에세이 「Endings and Beginnings」(2026-12-27)와 Simon Willison의 코멘터리를 원문 근거로 해부하고, Steve Yegge(Gas Town·소프트웨어 팩토리) 대 Ronacher(워크숍·책임론) 대 Willison(실용적 검증론) 3대 진영을 대조하며, Fieldbook 실측 도구 7편의 데이터로 에이전트 자동화 루프 5계층 장인정신·품질 검증 프레임워크(5L-VQF)와 15대 실전 체크리스트를 정리한 개념 노드. 에이전틱 엔지니어링 전환기 팀 품질 기준·Vibe Slop 방어·시니어 역할 재정의·워크숍 vs 팩토리 의사결정을 검토할 때 읽는다.
aliases: ["Endings and Beginnings", "Armin Ronacher", "Simon Willison", "Vibe Slop", "워크숍 대 소프트웨어 팩토리", "5L-VQF", "Gas Town", "Dark Factory", "에이전틱 엔지니어링", "Blood 언어", "시니어 개발자 이탈"]
metadata:
  type: concept
  repo: none
  homepage: https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/
  license: none
  tags: [AI, 에이전트, 워크플로, 코드 리뷰, 에이전트 보안, LLM 평가]
  status: tried
  last_verified: 2026-12-28
  sources: [2026-12-28-endings-and-beginnings]
---

## Current picture

- Armin Ronacher의 2026년 12월 27일 연말 에세이 「Endings and Beginnings」(2,483단어, `lucumr.pocoo.org`)와 Simon Willison의 같은 날 코멘터리(`simonwillison.net`), Ronacher의 2026년 연작 7편(`The Final Bottleneck` · `The Center Has a Bias` · `Communities of Not` · `Americans Only` · `The Coming Loop` · `Better Models: Worse Tools` · `A Language For Nobody`)을 1차 원문 그대로 교차 검증한 개념 노드다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- 2026년 개발 병목은 전통 코드 작성 → 2월 인간 PR 리뷰 적체(OpenClaw 오픈 PR 2,500+ 욕조 과부하) → 6월 하네스 바깥 루프 → 12월 밀리초·초 단위로 줄여야 할 시스템 검증 지연으로 이동했으며, 에이전트가 두 달 만에 150만 줄로 작성한 `Blood`와 압축 문서가 비사용자를 밀어내는 사건의 지평선이 열렸다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- Ronacher와 Simon Willison은 Rust(RFC 합의·책임) 대 Blood(속도) 충돌 속에서 원칙적 이유로 이탈하는 시니어 개발자들의 경험이 오픈소스 무관화와 2개국 폐쇄 독점을 막을 방향타에 가장 절실하다고 한목소리로 호소했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- Fieldbook의 [[epoch-eci-laptop-gap]] 및 [[mistral-vibe]] 실측과 대조하면 프론티어 상단($180~$720/월) 장벽은 실재하지만, 오픈웨이트 코딩 시차(5.0~6.4개월)와 `Mistral 5 Nano + Vibe`($7.2/월, +11점)·`Muse Ember 1.1`($6.3/월)이 월 $200 접근 장벽을 허물기 시작했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- Steve Yegge(Gas Town `steveyegge/gastown` 19,207★·소프트웨어 팩토리), Ronacher(워크숍·책임론), Willison(실용적 검증론) 3대 진영 모두 2026년 말 무제약 생성의 붕괴를 막는 결정적 기계 게이트로 수렴했으며, Fieldbook 6종 실측([[mistral-vibe]], [[harness2]], [[claw-code]], [[open-code-review]], [[demolab]], [[slopsans]])을 통합해 L1~L4 무키 결정적 검증과 L5 인간 책임 앵커로 구성된 5계층 프레임워크(5L-VQF)와 15대 실전 체크리스트를 도출했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

다른 섹션: 2026 bottleneck arc, Three competing schools, Vibe Slop four layers, 5L-VQF framework and 15 gates, Open questions, Related.

## 2026 bottleneck arc

- 2026-02-13 `The Final Bottleneck`: Ronacher는 OpenClaw 2,500+ 오픈 PR을 욕조 과부하와 스타벅스 모바일 주문 적체에 비유하며 "비지성 기계는 책임을 질 수 없다"고 단언하고 [[pi-coding-agent]]의 신뢰 기여자 외 PR 자동 종료·오픈소스 휴가 같은 입력 배압을 제시했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- 2026-06-23 `The Coming Loop` · 2026-07-04 `Better Models: Worse Tools`: 에이전트 루프 바깥에서 작업 큐와 완료 판정을 돌리는 하네스 루프가 확산됐고, Opus 4.8·Sonnet 5 같은 SOTA 모델도 `Pi` 편집 도구에 미정의 필드를 발명하는 툴 스키마 이탈을 보였다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- 2026-12-13 `A Language For Nobody` · 2026-12-27 `Endings and Beginnings`: 컴파일 타임 검증이 강한 Rust(Anthropic Python API 서버 자동 이관)와 에이전트가 2개월간 150만 줄로 짠 `Blood`(`blood-lang.org`)가 부상했고, Ronacher 본인도 3개월간 `earendil-works/djs`(Rust, 401★)·`mitsuhiko/tvpipe`(TS, 279★)·커스텀 펌웨어·자작 OS·Photoshop/Premiere 대체 앱을 뽑아냈으나 희소성 붕괴(`Tiny Glade` 클론 범람)로 정작 의미 있는 진전은 `Pi`와 `Roam`뿐이었다고 회고했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

## Three competing schools

- **Steve Yegge (Gas Town · Gas City · Dark Factory):** `steveyegge/gastown`(Go, 19,207★)으로 20~30개 병렬 에이전트를 Git worktree·영속 상태 DB 컨트롤 플레인으로 묶었으나, *Escape from Trash Mountain*에서 무제약 공장이 쓰레기 산과 코드·문서 속 "이단(heresies)"을 쌓는다는 한계를 인정하고 페이스 게이트·적대적 리뷰 루프(trycycle)로 보완했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **Armin Ronacher (Build the Workshop Before the Software Factory):** Mario Zechner와 "Vibe Slop"·문맥 부채를 경고하며 팩토리 앞서 인간이 통제·일시정지·책임질 수 있는 작업장(`Pi` 4도구·PR 배압)을 우선해야 한다고 주장하되, 연말 에세이에서는 이미 넘은 사건의 지평선 앞에서 시니어의 진정성 있는 개입(`genuine engagement`)을 촉구했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **Simon Willison (Agentic Engineering Patterns · Proof Over Code):** "일탈의 정상화(normalization of deviance)"를 경계하며 사람이 모든 diff 줄을 읽지 못해도 TDD·홀드아웃 시나리오·실행 증명 아티팩트(`Showboat`·`Rodney`)로 품질을 강제하는 실용적 검증론을 정립했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

## Vibe Slop four layers

- **1층 런타임·도구 루프 슬롭:** [[mistral-vibe]] v3.2.9는 Rust 3중 결정적 오류 복구·`r×4/3` 압축·-91.6% 스필·11개 도구 표면으로 가중치 동결 상태에서 Nano를 31→42(+11점)로 끌어올린 반면, [[claw-code]]는 평면 57도구(20.3 KB)·미매칭 시나리오 7분 47초 정지·권한 거부 exit 0 함정을 드러냈다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **2층 코드·보안 리뷰 슬롭:** [[open-code-review]]는 LLM 없이 Go 바이너리로 노이즈를 13→8파일 배제한 뒤 팀 커밋 규칙으로 6/6 결함(XSS 2건 브라우저 재현)을 포착했고, [[mistral-vibe]] `tree-sitter-bash`는 비밀 덤프 5/5를 `HOLD` 차단했다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **3층 UI·시각 디자인 슬롭:** [[demolab]] `gemini-frontend-design`(14개 정량 제약)과 `check-contrast`는 A/B에서 대비 4/9→9/9 PASS와 모바일 390px 넘침 +145px→0px을 달성했으나, 정적 탐지기([[impeccable]])만으로는 관리자 화면 390px 넘침을 놓쳐 실렌더링 QA(11.20초)가 필수다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **4층 문서·문체 슬롭:** [[slopsans]] v3.100은 JS 없이 500단어 1.87 ms 밑줄과 `GPOS ss03` 오차 0 분류를 구현했으나 미지 평가셋(`extra.json`) 완전 일치 55%·비보정 모드 인간 오탐 44.9~53.7% 한계가 있어 퇴고 보조로만 써야 한다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

## 5L-VQF framework and 15 gates

- **L1 결정적 입력·권한·배압(<50 ms):** ≤15개 상시 도구 압축, `SCRUB_ENV` 21종 + AST 비밀 차단, 컨테이너·방화벽 출구 통제, 노이즈 사전 배제 및 PR 배압. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **L2 결정적 런타임 복구·예산(0.3 μs~4 ms):** 3중 오류 복구, `--max-price`/`--time-limit` 및 [[tern]]형 2,000 ms 스크립트 예산 컷, 대형 출력 스필·`r×4/3` 압축, 권한 거부 시 비-0 종료 코드 강제. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **L3 무키 모의 계약·홀드아웃 E2E(2~35초):** `127.0.0.1` 대본 서버 회귀 CI(`claw-code` 12건 2.16초 · `Mistral Vibe` 40건 32.38초) 및 [[harness2]]형 `core/judge.py` import 차단·4중 Anti-Leak·`runmark` 지문 캐시. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **L4 실렌더링 픽셀·보안 PoC·문체 실증(2~15초):** 데스크톱(1440/1366)·모바일(390px) 넘침 `0px` + WCAG AA 픽셀 대비 감사, 보안 취약점 브라우저/로컬 PoC 재현, 공개 문서 상투어 퇴고. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- **L5 인간 책임 앵커(분 단위 예외 서명):** DB 스키마·인증/신뢰 경계·공개 API 계약·라이선스/귀속·핵심 모듈 경계 5대 위험 영역은 시니어가 실행 증적 패키지를 대조해 명시 서명하며, 하네스 표면 진화는 오프라인 수확 후 운영 1× 고정 배포로 분리한다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

## Open questions

- 비인간 가독성 에이전트 언어(`Blood`형)로 구축된 대형 시스템의 3~5년 뒤 보안 감사·법적 책임 규명 표준이 어떻게 정립될지 미확정이다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]
- 오픈소스 PR 자동 종료 배압 이후 신규 기여자 유입과 메인테이너 보상 모델, 그리고 구문 작성 경험이 축소된 환경에서 차세대 L5 시니어를 양성할 도제 경로는 업계 전체의 미해결 과제다. [source: 2026-12-28-endings-and-beginnings | as-of: 2026-12-28]

## Related

- [[mistral-vibe]] — 5L-VQF L1·L2·L3의 핵심 레퍼런스(Rust 3중 복구·V8 PTC·`tree-sitter` 비밀 차단·Nano +11점).
- [[harness2]] — L3 채점기 격리·4중 Anti-Leak·`SCRUB_ENV` 21종 및 오프라인 표면 수확 → 1× 배포 모델.
- [[claw-code]] — L3 2.16초 무키 목 패리티 패턴 및 57도구·exit 0 함정의 실증 사례.
- [[open-code-review]] — L1 결정적 Go 노이즈 필터(13→8)와 L4 브라우저 XSS PoC 재현 사례.
- [[demolab]] — L4 14개 정량 웹 디자인 규칙·실렌더링 픽셀 대비 QA 및 본 글의 시각화 방법론 출처.
- [[slopsans]] — L4 문서·문체 Vibe Slop 탐지 실측과 정적 휴리스틱 한계(미지 평가셋 55%).
- [[epoch-eci-laptop-gap]] — Ronacher의 월 $200 접근 장벽·오픈웨이트 민주화 주장을 검증한 ECI 원천 재계산.
- [[ai-slop]] — Fieldbook이 정리한 7대 AI 슬롭 정의와 정적 린터 대 브라우저 검사의 경계.
- [[pi-coding-agent]] — Ronacher 워크숍 철학과 PR 배압 모델이 구현된 최소 도구 에이전트.
- [[tern]] — L2 2,000 ms Luau 실행 예산·5초 백오프 강제 차단 실측 레퍼런스.
