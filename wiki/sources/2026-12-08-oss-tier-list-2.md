---
name: 2026-12-08-oss-tier-list-2
description: "원문 글(2/2): Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리 — 카테고리 7~11, 6대 보안 함정, 다음 리뷰 TOP 12."
metadata:
  type: "article"
  title: "Fieldbook 오픈소스 유형별 티어 순위와 미소개 대안 총정리 (2/2)"
  date: "2026-12-08"
  repo: "East-KR/fieldbook"
  tags: ["AI×FE", "에이전트", "에이전트 스킬", "코드 리뷰", "에이전트 보안"]
  reading_minutes: 14
  human_page: "../../site/2026-12-08-oss-tier-list.html"
---

> 앞부분(분류 맵·기준표·카테고리 1~6)은 [[2026-12-08-oss-tier-list]]에 있다.

## 7. 개발 워크플로 · 규율 · 페르소나 스킬 (14종 + 미소개 3종)

브레인스토밍·스펙 작성·TDD·디버깅·세션 지속·역할 페르소나 등 코딩 에이전트의 일하는 절차와 태도를 통제하는 14개 스킬·하네스 묶음입니다. 가장 많은 14종이 몰렸지만 Fieldbook 실측은 '스킬은 많을수록 나쁘다'를 증명했습니다. 358단어 텍스트 1장(Karpathy Skills)이 유일한 S티어였고, 200~300개 페르소나·대형 하네스는 시간 10~23배·토큰 폭증 대비 품질 이득이 미미하거나 프라이버시 위험을 동반했습니다.

*[그림] 그림 9. 카테고리 7(개발 워크플로·규율·페르소나 스킬) 14종 + 미소개 강자·대안 3종 통합 티어 보드와 오버헤드 실측 비교예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Karpathy Skills★239,213](2026-12-04-karpathy-skills.html)[미소개 강자GitHub Spec Kit★154,370](https://github.com/github/spec-kit)[미소개 강자OpenSpec★76,625](https://github.com/Fission-AI/OpenSpec)

A추천

[Superpowers★332,245](2026-12-04-superpowers.html)[Claude Plugins Official★49,377](2026-12-04-claude-plugins-official.html)[Addy Osmani Skills★122,444](2026-12-04-addyosmani-agent-skills.html)[Matt Pocock Skills★338,602](2026-12-04-mattpocock-skills.html)[미소개 대안BMAD-METHOD★56,326](https://github.com/bmad-code-org/BMAD-METHOD)

B특수

[gstack★143,386](2026-12-04-gstack.html)[knowledge-work-plugins★37,452](2026-12-01-knowledge-work-plugins.html)[planning-with-files★28,354](2026-12-04-planning-with-files.html)[Ponytail★202,527](2026-12-01-ponytail.html)[Context Engineering Skills★18,483](2026-12-04-context-engineering-skills.html)[ECC (Everything Claude Code)★314,047](2026-12-01-ecc.html)

C보류

[agency-agents★172,418](2026-12-01-agency-agents.html)[i-have-adhd★64,067](2026-12-04-i-have-adhd.html)[Distilly★26,970](2026-12-01-distilly.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Karpathy Skills](2026-12-04-karpathy-skills.html)** [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) ★239,213 · MIT표기(파일누락) LICENSE 파일 없음 | **강점:** 실행 코드·훅·통신 0개, 단 358단어 `CLAUDE.md` 1장으로 매 세션 기본 규율을 부담 없이 깔 수 있는 유일한 `[try]`예요. **한계·감점:** 구현 전 질문 유도는 1회 실측에서 발동하지 않았고 저장소에 공식 `LICENSE` 파일이 빠져 있어요. | **추천:** 모든 프로젝트 `CLAUDE.md`/`AGENTS.md`의 1페이지 바탕 규율로 복사해 쓸 때**비추천:** 강제적인 스펙 작성·TDD 게이트·멀티단계 워크플로가 필요할 때 |
| A | **[Superpowers](2026-12-04-superpowers.html)** [obra/superpowers](https://github.com/obra/superpowers) ★332,245 · MIT 시간 23.6배·과투입 | **강점:** '하지 않는 것' 설계 문서·Review Focus·실패 테스트 선행·증거 확인 절차가 고난도 기능·버그에서 탁월해요. **한계·감점:** 단순 날짜 필터에 시간 23.6배·토큰 4배+가 들었고 비주얼 컴패니언이 기본 로고 호출로 버전 텔레메트리를 보내요. | **추천:** 요구사항이 흐린 대형 기능이나 재발 금지 핵심 버그에 `brainstorming`·`systematic-debugging`만 호출**비추천:** 작고 명확한 일상 수정에 상시 자동 발동으로 켜 둘 때 |
| A | **[Claude Plugins Official](2026-12-04-claude-plugins-official.html)** [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) ★49,377 · Apache-2.0(일부독점) 숨은 Opus 과금 | **강점:** 공식 마켓플레이스의 `feature-dev`(추천 답 포함 질문 10개)와 `review-pr`(모달 포커스·넘침 탐지)이 가볍고 정확해요. **한계·감점:** `code-simplifier`가 코드를 오히려 13줄 늘렸고 `security-guidance`는 433MB SDK 자동 다운과 숨은 Opus 호출 비용이 있어요. | **추천:** `feature-dev`·`review-pr`과 패턴 경고 모드만 골라 프로젝트에 켤 때**비추천:** `security-guidance`의 LLM 검사를 비용 인지 없이 켜 둘 때 |
| A | **[Addy Osmani Skills](2026-12-04-addyosmani-agent-skills.html)** [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) ★122,444 · MIT 스킬 간 지시 충돌 | **강점:** `frontend-ui-engineering`을 정확히 선택해 기준선이 놓친 모달 취소 뒤 포커스 복귀까지 챙겼어요. **한계·감점:** 토큰 1.7~2.5배·시간 3배+가 들고 TDD와 UI 지시가 충돌해 테스트를 건너뛰었으며 `audit-a11y.sh`가 크롬을 무단 다운해요. | **추천:** 접근성·스펙 규율이 중요한 팀이 `frontend-ui-engineering`·`spec-driven-development` 2개만 선별할 때**비추천:** 26개 전체 설치 후 상시 충돌을 감수할 때 |
| A | **[Matt Pocock Skills](2026-12-04-mattpocock-skills.html)** [mattpocock/skills](https://github.com/mattpocock/skills) ★338,602 · MIT 실제 이슈 생성 주의 | **강점:** 버그 신고에서 `diagnosing-bugs`가 재현→UTC 회귀 테스트까지 정확히 수행했고 `/grill-me`·`/to-spec` 완성도가 높아요. **한계·감점:** 깔아만 두면 기능 과제에서 `tdd`를 고르지 않고, `to-tickets`가 실제 GitHub/GitLab 레포에 이슈를 올릴 수 있어요. | **추천:** `/grill-me`·`/to-spec`·`diagnosing-bugs`를 슬래시 명령으로 명시 호출할 때**비추천:** 설치만 해 두고 자동 발동을 기대하거나 남의 클론 레포에서 트래커 스킬 실행 시 |
| B | **[gstack](2026-12-04-gstack.html)** [garrytan/gstack](https://github.com/garrytan/gstack) ★143,386 · MIT 보안 [높음]·2.2GB | **강점:** `/qa`가 자체 헤드리스 브라우저로 버그를 재현해 원인 줄까지 찾았고 보안 가드 훅만 분리해 쓸 수 있어요. **한계·감점:** setup 1회에 2.2GB, 12줄 diff 리뷰에 19만 토큰, `~/.claude/settings.json` 훅 3개 무단 등록, 기본 Codex 코드 전송이 위험해요. | **추천:** 외부 리뷰·업데이트를 끈 샌드박스에서 `/qa`와 가드 훅만 발췌해 쓸 때**비추천:** 회사 코드 저장소에 `./setup`을 기본값 그대로 설치할 때 |
| B | **[knowledge-work-plugins](2026-12-01-knowledge-work-plugins.html)** [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) ★37,452 · Apache-2.0 문서·코드 정리원격 MCP 다수·문서정리 | **강점:** Anthropic 공식 플러그인 스키마 레퍼런스로 22개 검증 통과, `engineering`·`design` 리뷰 스킬을 팀 버전으로 고쳐 쓰기 좋아요. **한계·감점:** 대부분 비개발 직무용이고 원격 MCP 서버가 23~35개씩 묶여 있으며 문서와 실제 개수가 어긋나요. | **추천:** 사내 Claude 플러그인 표준 구조를 설계하거나 개발/디자인 스킬 2종만 차용할 때**비추천:** 원격 MCP 커넥터 목록을 확인하지 않고 통째 활성화할 때 |
| B | **[planning-with-files](2026-12-04-planning-with-files.html)** [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) ★28,354 · MIT 42.7KB 무거움 | **강점:** `task_plan.md`·`findings.md`·`progress.md`로 `/clear` 이후 결정 사항과 `git diff` 괴리를 다음 세션에 넘겼어요. **한계·감점:** `SKILL.md`가 42.7KB로 과도하게 크고 작은 FE 과제에선 코드만 보고 이어 가는 편이 더 쌌어요. | **추천:** 며칠에 걸친 대형 마이그레이션·멀티 세션 장기 프로젝트**비추천:** 1~2시간 내 끝나는 일반 기능 구현·버그 수정 |
| B | **[Ponytail](2026-12-01-ponytail.html)** [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) ★202,527 · MIT 제거 후 훅 잔류 | **강점:** 새 코드 작성 전 기존 컴포넌트·브라우저 표준(`type='date'`, `<dialog>`) 재사용을 환기하고 `/ponytail-review`가 읽기 쉬워요. **한계·감점:** README의 '335줄 vs 10줄' 같은 극적 차이는 재현되지 않았고 플러그인 제거 후에도 `~/.claude` 훅 파일이 남아요. | **추천:** 플러그인 대신 규칙 1장만 `AGENTS.md`에 가볍게 복사해 재사용 원칙을 세울 때**비추천:** 플러그인 설치만으로 코드량 90% 축소를 기대할 때 |
| B | **[Context Engineering Skills](2026-12-04-context-engineering-skills.html)** [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) ★18,483 · MIT 수치 4/7 원문 불일치 | **강점:** 스킬 경계가 명확해 20개 중 필요한 8개만 로드했고 에이전트·RAG 평가 설계의 누락 항목을 잘 짚어 줬어요. **한계·감점:** 확인한 인용 수치 7개 중 4개가 원문과 달랐고 설계의 큰 방향은 스킬 없는 모델과 유사했어요. | **추천:** 에이전트 아키텍처·평가 설계 시 빠진 관점을 확인하는 체크리스트로 쓸 때**비추천:** 스킬 안의 벤치마크 숫자를 원문 확인 없이 근거로 인용할 때 |
| B | **[ECC (Everything Claude Code)](2026-12-01-ecc.html)** [affaan-m/ECC](https://github.com/affaan-m/ECC) ★314,047 · MIT 문서·코드 정리435파일·28훅·문서정리 | **강점:** `--dry-run`(0.12초)·`--skills` 선별 설치와 정적 설정 스캐너 AgentShield가 참고 가치가 있어요. **한계·감점:** minimal 프로필조차 `~/.claude`에 파일 435개·core부터 훅 28개를 일괄 병합하며 AgentShield는 한국어 인젝션·stdin 유출을 놓쳤어요. | **추천:** `--dry-run`으로 구조를 보고 필요한 스킬 2~3개만 프로젝트에 복사할 때**비추천:** 프로필 일괄 설치로 홈 설정 전체를 덮어쓸 때 |
| C | **[agency-agents](2026-12-01-agency-agents.html)** [msitarzewski/agency-agents](https://github.com/msitarzewski/agency-agents) ★172,418 · MIT 품질 동일·비용 증가 | **강점:** 평범한 마크다운 파일이라 원하는 역할 1~2개만 복사하기는 쉬워요. **한계·감점:** FE 코드·접근성 품질은 기준선과 완전히 같은데 코드 45%·시간 49%·토큰 18%만 늘었고 283개 중 266개가 `tools` 제한이 없어요. | **추천:** 비개발 직군(기획·마케팅) 브레인스토밍 페르소나 1~2개만 골라 쓸 때**비추천:** FE 개발 품질 향상을 기대하거나 `install.sh`로 283개를 홈에 깔 때 |
| C | **[i-have-adhd](2026-12-04-i-have-adhd.html)** [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) ★64,067 · MIT 상시 훅 비추천 | **강점:** 모든 답변을 '다음 행동 1줄 + 시간 추정 + 남은 일'로 통일하는 데는 확실히 동작해요. **한계·감점:** 최신 모델은 기본값도 이미 간결해 이득이 작고, 주제와 무관하게 남은 일을 기계적으로 되풀이하며 설치 안내가 에이전트 자가 수정을 권해요. | **추천:** 장기 다중 턴 작업에서 필요할 때만 `/i-have-adhd`로 수동 호출할 때**비추천:** 매 세션 상시 훅으로 켜 두고 짧은 질의응답을 할 때 |
| C | **[Distilly](2026-12-01-distilly.html)** [titanwings/distilly](https://github.com/titanwings/distilly) ★26,970 · MIT 문서·코드 정리프라이버시 [높음] | **강점:** 자기 자신의 문서·업무 습관을 스킬로 정리하는 owner Work 파이프라인 발상 자체는 깔끔해요. **한계·감점:** 동의·고지 없이 타인의 Slack 비공개 채널·DM·Lark 1:1까지 긁어 `You are {name}` 1인칭 사칭 스킬을 만드는 심각한 프라이버시·윤리 위험이 있어요. | **추천:** 본인 소유 공개 문서만으로 내 개인 Work 프로필을 실험할 때**비추천:** 동료·타인의 메신저 대화를 수집해 페르소나를 만들 때(강력 비추천) |

#### 아직 Fieldbook에 미소개된 개발 워크플로 · 규율 · 페르소나 스킬 강자 · 대안 (3종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[GitHub Spec Kit](https://github.com/github/spec-kit)** `github/spec-kit` | ★154,370 MIT · 최근 푸시 2026-12-07 | GitHub 공식 스펙 주도 개발(SDD) 툴킷으로 `constitution→specify→plan→tasks→implement` 게이트를 30+ 에이전트에서 표준화해요. |
| 미소개 강자 S급 | **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** `Fission-AI/OpenSpec` | ★76,625 MIT · 최근 푸시 2026-12-07 | 기존 코드베이스(브라운필드) 변경을 델타 스펙(`propose→apply→sync→archive`)으로 가볍게 관리해 Superpowers·Spec Kit보다 일상 투입 비용이 훨씬 낮아요. |
| 미소개 대안 A급 | **[BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)** `bmad-code-org/BMAD-METHOD` | ★56,326 MIT · 최근 푸시 2026-12-07 | 단순 페르소나 나열(`agency-agents`)과 달리 애자일 기획·아키텍트·개발·QA 산출물 핸드오프를 구조화된 워크플로로 묶어요. |

## 8. 코드 이해 · 리뷰 · 레거시 현대화 (9종 + 미소개 4종)

구현 전 계획·diff 리뷰, 규칙 기반 코드 리뷰, 정적 React 채점, 코드베이스 지식 그래프·지도, 번들 역공학, 레거시 이관 도구들입니다. Fieldbook 소개 9종은 계획 리뷰(Plannotator)·위임 리뷰(Open Code Review)·쉬운 말 지도(Floorplan)·2인 명세 검증(Elephant-Goldfish) 등 각 영역 A티어가 뚜렷하지만, LSP 심볼 탐색(Serena)과 Rust AST 구조 변환(ast-grep) 같은 미소개 S티어 기반 도구가 빠져 있습니다.

*[그림] 그림 10. 카테고리 8(코드 이해·리뷰·레거시 현대화) 9종 + 미소개 강자·대안 4종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[미소개 강자Serena★32,040](https://github.com/oraios/serena)[미소개 강자ast-grep★17,003](https://github.com/ast-grep/ast-grep)

A추천

[Plannotator★15,966](2026-12-01-plannotator.html)[Open Code Review★57,555](2026-12-01-open-code-review.html)[Floorplan★7,392](2026-12-01-floorplan.html)[Understand-Anything★95,050](2026-12-01-understand-anything.html)[Elephant-Goldfish Model★24,316](2026-12-01-elephant-goldfish-model.html)[미소개 강자Repomix★29,719](https://github.com/yamadashy/repomix)[미소개 대안PR-Agent★16,940](https://github.com/The-PR-Agent/pr-agent)

B특수

[React Doctor★15,288](2026-12-04-react-doctor.html)[Craft Anything★50,044](2026-12-01-craft-anything.html)[rea★485,354](2026-12-01-rea.html)

C보류

[Legacy Modernization Agents★237](2026-12-01-legacy-modernization-agents.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| A | **[Plannotator](2026-12-01-plannotator.html)** [backnotprop/plannotator](https://github.com/backnotprop/plannotator) ★15,966 · MIT/Apache-2.0 Jina 전송·Auto-accept | **강점:** 구현 전 에이전트 계획·diff를 브라우저에서 인라인 주석 달아 거절→재비교→승인하는 워크플로 UX가 독보적이에요. **한계·감점:** 승인 기본값이 `Auto-accept Edits`이고, 사내 URL도 Jina Reader(`r.jina.ai`)로 보내며 사용 ping이 기본 ON이에요. | **추천:** 코드를 짜기 전 사람이 설계·diff를 정밀 검수할 때(`PLANNOTATOR_JINA=0`·Manual 모드)**비추천:** 기본값 확인 없이 사내 URL 주석이나 자동 승인 모드를 그대로 누를 때 |
| A | **[Open Code Review](2026-12-01-open-code-review.html)** [alibaba/open-code-review](https://github.com/alibaba/open-code-review) ★57,555 · Apache-2.0 셸 키 자동 탐색 | **강점:** LLM 없이 lock·빌드·테스트·비밀·바이너리를 결정적으로 걸러내고 팀 규칙으로 내 코딩 에이전트에 리뷰를 위임해요. **한계·감점:** 설정이 없으면 `~/.zshrc` 셸 파일의 API 키까지 자동 탐색하고 내장 규칙은 LLM 체크리스트라 비결정적이에요. | **추천:** 이미 쓰는 Claude Code·Codex에 팀 코드 리뷰 대상 선별과 규칙 기준을 붙일 때**비추천:** 결정적 정적 분석(SAST)을 대체하거나 키 격리 없이 전체 모드를 돌릴 때 |
| A | **[Floorplan](2026-12-01-floorplan.html)** [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan) ★7,392 · MIT JSP 수동 보완 필요 | **강점:** 설치 부담 없이 0.1초 스캔으로 저장 안 되는 폼·빈 로그인 등 실제 동작을 쉬운 말 대화형 지도로 뽑아 줘요. **한계·감점:** 레거시 `<script src>`·JSP 연결은 파서가 못 잡아 에이전트가 수동 보완해야 해요. | **추천:** 낯선 레거시 화면의 큰 그림과 이관 기능 목록 초안을 빠르게 뽑을 때**비추천:** 함수·심볼 단위의 정밀 호출 그래프가 필요할 때(→Understand-Anything/Serena) |
| A | **[Understand-Anything](2026-12-01-understand-anything.html)** [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) ★95,050 · MIT JSP 파서 부재 | **강점:** 레이어·파일·함수 지식 그래프와 코드 해설 가이드 투어 React 대시보드 완성도가 온보딩용으로 우수해요. **한계·감점:** JSP·HTML·CSS 파서가 없고 '시맨틱' 검색이 퍼지 검색과 동일했으며 `--auto-update` 훅이 무확인 갱신을 지시해요. | **추천:** 신규 입사자 온보딩이나 모던 TS/JS 서브폴더 구조 파악 대시보드를 만들 때**비추천:** import 없는 레거시 JSP/HTML 거대 저장소 전체를 한 번에 돌릴 때 |
| A | **[Elephant-Goldfish Model](2026-12-01-elephant-goldfish-model.html)** [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) ★24,316 · Apache-2.0 문서·코드 정리11~13만 토큰/라운드 | **강점:** 맥락을 모르는 새 서브에이전트(Goldfish)가 명세만 읽고 리뷰해 1라운드 빈틈 3/3과 2라운드 재조회 버그까지 잡았어요. **한계·감점:** 라운드당 2~4분·11~13만 토큰이 들고 종료 조건(2연속 클린)에 못 닿으며 플러그인 격리 없이는 CLAUDE.md가 새어 들어가요. | **추천:** as-is 동작 보존이 필수인 고위험 화면 이관·핵심 스펙 사전 검증**비추천:** 일반 CRUD 기능이나 리뷰 결과를 취사선택할 사람 없이 자동 루프를 돌릴 때 |
| B | **[React Doctor](2026-12-04-react-doctor.html)** [millionco/react-doctor](https://github.com/millionco/react-doctor) ★15,288 · Modified MIT 보안 [높음]·강제전송 | **강점:** 907개 규칙으로 작은 React 앱을 1초 안에 훑어 의도적 안티패턴 7/9를 빠르게 잡아내요. **한계·감점:** 기본 실행마다 경로·커밋 SHA·진단을 점수 API로 보내며 `NO_TELEMETRY=1`로 안 꺼지고(`--no-score` 필수), 100점 앱이 91점 앱보다 접근성이 나빴어요. | **추천:** `--no-score --no-supply-chain`으로 전송을 막고 1초 React 안티패턴 보조 체크로 쓸 때**비추천:** 점수 100점을 품질 지표로 삼거나 사내 레포에서 기본 플래그 그대로 돌릴 때 |
| B | **[Craft Anything](2026-12-01-craft-anything.html)** [storytold/craft-anything](https://github.com/storytold/craft-anything) ★50,044 · MIT/Apache-2.0 PATH 밖 Codex 실행 | **강점:** 도구 2회 호출로 너비별 as-is 스크린샷·디자인 토큰·브레이크포인트·실패 요청을 깔끔하게 채집해요. **한계·감점:** 핵심 `rebuild`가 에이전트 로그인 벽에 막혔고 PATH 밖 ChatGPT.app 안 Codex까지 찾아 실행하며 OS 샌드박스가 없어요. | **추천:** 레거시 화면을 이관하기 전 너비별 as-is 측정·조사 도구로만 쓸 때**비추천:** 원클릭 자동 재구현(`rebuild`)이나 격리된 보안 실행을 기대할 때 |
| B | **[rea](2026-12-01-rea.html)** [morluto/rea](https://github.com/morluto/rea) ★485,354 · MIT 느림·캐시 7일 잔류 | **강점:** 소스맵 없는 React 번들에서 숨은 라우트 7/7을 찾고 소스맵이 있으면 원본 39파일을 복원해 배포 전 유출 점검에 유용해요. **한계·감점:** 320KB 번들에 32~44초·Evidence 최대 194MB로 무겁고 단일 번들의 `fetch`·WebSocket 주소를 하나도 못 뽑았어요. | **추천:** 소스를 분실한 레거시 번들 분석이나 배포 전 소스맵·키 유출 감사**비추천:** 일상적인 소스 보유 프로젝트 코드 이해 |
| C | **[Legacy Modernization Agents](2026-12-01-legacy-modernization-agents.html)** [Azure-Samples/Legacy-Modernization-Agents](https://github.com/Azure-Samples/Legacy-Modernization-Agents) ★237 · MIT 문서·코드 정리무인증 포털·문서정리 | **강점:** '간선은 파서·판정은 게이트·모델은 해설만'이라는 결정적 이관 아키텍처와 SHA-256 추적 설계는 배울 만해요. **한계·감점:** .NET 10+Docker+COBOL 전용 초중량 스택, 테스트 생성기 미구현, `ListenAnyIP` 무인증 포털·전역 copilot 자동 설치 위험이 있어요. | **추천:** 대규모 레거시 이관 파이프라인의 파서+게이트 아키텍처 설계 문서 참고용**비추천:** FE 팀이나 일반 웹 앱에 그대로 설치해 돌릴 도구 |

#### 아직 Fieldbook에 미소개된 코드 이해 · 리뷰 · 레거시 현대화 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Serena](https://github.com/oraios/serena)** `oraios/serena` | ★32,040 MIT 등 · 최근 푸시 2026-12-04 | 텍스트 grep이나 LLM 추측 대신 실제 Language Server(LSP)로 심볼 정의·참조·리팩터링을 정확히 읽고 수정해 토큰과 환각을 동시에 확 줄여요. |
| 미소개 강자 S급 | **[ast-grep](https://github.com/ast-grep/ast-grep)** `ast-grep/ast-grep` | ★17,003 MIT · 최근 푸시 2026-12-07 | Rust 기반 Tree-sitter AST 구조 검색·린트·대규모 코드모드 치환기로, 레거시 현대화에서 LLM 비결정적 치환을 결정적 0-토큰 변환으로 대체해요. |
| 미소개 강자 A급 | **[Repomix](https://github.com/yamadashy/repomix)** `yamadashy/repomix` | ★29,719 MIT · 최근 푸시 2026-12-06 | 저장소 전체를 토큰 수 집계·Secretlint 비밀 필터링·Tree-sitter 압축과 함께 단일 AI 컨텍스트로 패킹하고 MCP 서버로도 제공해요. |
| 미소개 대안 A급 | **[PR-Agent](https://github.com/The-PR-Agent/pr-agent)** `The-PR-Agent/pr-agent` | ★16,940 MIT · 최근 푸시 2026-12-07 | GitHub·GitLab·Bitbucket PR에 자동 요약·인라인 코드 리뷰·테스트 제안을 CI에서 바로 붙이는 검증된 오픈소스 PR 리뷰어예요. |

## 9. 에이전트 오케스트레이션 · 터미널 워크스페이스 (9종 + 미소개 5종)

멀티 코딩 에이전트를 워크트리·터미널로 관리하는 IDE/TUI, 할 일 그래프, TypeScript 에이전트 프레임워크, 웹 GUI·자기최적화 하네스입니다. 올인원 데스크톱 워크스페이스는 Orca(단 전권 플래그 OFF 필수), 경량 SSH 세션은 Herdr, TypeScript 앱 프레임워크는 Mastra가 선두였습니다. 다만 코딩 에이전트 본체(OpenCode)와 프로덕션 상태 그래프(LangGraph·OpenHands)는 미소개 S티어 공백으로 남아 있습니다.

*[그림] 그림 11. 카테고리 9(에이전트 오케스트레이션·터미널 워크스페이스) 9종 + 미소개 강자·대안 5종 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Orca★158,574](2026-12-06-rex-orca-herdr.html)[미소개 강자OpenCode★231,633](https://github.com/anomalyco/opencode)[미소개 강자LangGraph★45,965](https://github.com/langchain-ai/langgraph)

A추천

[Herdr★53,866](2026-12-02-orca-herdr.html)[Mastra★30,067](2026-12-01-mastra.html)[Beads★29,374](2026-12-04-beads.html)[Harness²★27,238](2026-12-06-harness2.html)[미소개 강자OpenHands★95,092](https://github.com/OpenHands/OpenHands)[미소개 대안Vibe Kanban★28,935](https://github.com/BloopAI/vibe-kanban)[미소개 대안Pydantic AI★21,584](https://github.com/pydantic/pydantic-ai)

B특수

[ThinkRail★8,516](2026-12-01-thinkrail.html)[OpenAgents★4,525](2026-12-01-openagents.html)[page-agent★29,783](2026-12-01-page-agent.html)

C보류

[Paperclip★118,599](2026-12-01-paperclip.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Orca](2026-12-06-rex-orca-herdr.html)** [stablyai/orca](https://github.com/stablyai/orca) ★158,574 · MIT 전권 플래그 OFF 필수 | **강점:** 워크트리·멀티에이전트·Annotate AI Diff·내장 브라우저 Design Mode·22종 훅·310 CLI·오케스트레이션까지 FE 개발자용 올인원 완성도가 압도적이에요. **한계·감점:** Electron 무게(코어 1.04GB·실사용 2.42GB)와 새 설치 기본값인 에이전트 전권 우회 플래그(`--dangerously-skip-permissions`)·PostHog 텔레메트리를 반드시 먼저 꺼야 해요. | **추천:** 로컬에서 코딩 에이전트 2~5개와 PR·Diff·브라우저를 한 앱에서 지휘할 때(권한 설정 변경 필수)**비추천:** 저사양 원격 Linux SSH 환경이나 초경량 터미널만 원할 때(→Herdr) |
| A | **[Herdr](2026-12-02-orca-herdr.html)** [herdrdev/herdr](https://github.com/herdrdev/herdr) ★53,866 · Apache-2.0 앱 통계 기본 ON | **강점:** 19.8MB Rust TUI(앱 211MB)로 어느 터미널·SSH·모바일에서든 에이전트 pane을 살려 두고 권한 대기·완료 상태를 알려 줘요. **한계·감점:** Herdr 앱은 사용 통계가 기본 ON이고 Orca 내부에서 중첩 사용 시 접두키·우클릭 충돌 이슈가 보고됐어요. | **추천:** 원격 SSH 서버 장기 에이전트 세션 관리나 가벼운 오픈소스 터미널 매니저가 필요할 때**비추천:** Diff 리뷰·내장 브라우저·PR 워크플로까지 한 번에 원할 때(→Orca) |
| A | **[Mastra](2026-12-01-mastra.html)** [mastra-ai/mastra](https://github.com/mastra-ai/mastra) ★30,067 · Apache-2.0/EE LAN 노출·호스트명 전송 | **강점:** TypeScript 코드로 에이전트·워크플로·RAG·평가·MCP를 정의하고 로컬 Studio가 Zod 스키마로 즉시 실행 폼을 그려 줘요. **한계·감점:** CLI가 호스트명 원문을 PostHog로 기본 전송하고 `mastra dev`가 모든 LAN 인터페이스에 기본 노출돼요(`MASTRA_HOST=localhost` 필수). | **추천:** TypeScript/FE 팀이 제품 안에 에이전트·워크플로 백엔드를 직접 구축할 때**비추천:** Python ML/LangGraph 생태계가 주력이거나 보안 기본값 튜닝 없이 dev 서버를 띄울 때 |
| A | **[Beads](2026-12-04-beads.html)** [gastownhall/beads](https://github.com/gastownhall/beads) ★29,374 · MIT 기본 init 광범위 수정 | **강점:** 임베디드 Dolt DB+Git 동기화로 `ready`/`blocked` 의존성 할 일 그래프를 깔끔하게 이어 받으며 `--stealth`로 레포를 깨끗이 유지해요. **한계·감점:** 기본 `bd init`이 AGENTS.md·CLAUDE.md·3종 에이전트 훅을 묻지 않고 쓰고 커밋하며 익명 지표가 기본 ON이에요. | **추천:** 여러 세션·에이전트가 의존성 있는 장기 태스크를 나눠 이어 갈 때(`--stealth` 필수)**비추천:** 단발 작업이나 기본 `bd init`을 그대로 실행해 팀 Git 이력을 오염시킬 때 |
| A | **[Harness²](2026-12-06-harness2.html)** [google-research/harness2](https://github.com/google-research/harness2) ★27,238 · Apache-2.0 8세션 고비용·샌드박스 우회 | **강점:** 코어 의존성 0개·70/70 테스트 통과·4중 Answer-Free 방벽으로 정답 없는 오픈월드 업무의 에이전트 하네스를 재귀 최적화하는 설계가 독보적이에요. **한계·감점:** 최소 `k=1`에도 태스크당 8세션이 돌아 고비용·고지연이고 Codex 실행기가 샌드박스 우회 플래그를 써요. | **추천:** 채점기·정답이 없는 고가치 전문 업무(법무·재무·문서) 하네스를 오프라인 배치로 연마할 때**비추천:** 정답 데이터·자동 지표가 있거나 저지연 실시간 추론이 필요할 때 |
| B | **[ThinkRail](2026-12-01-thinkrail.html)** [JetBrains/thinkrail](https://github.com/JetBrains/thinkrail) ★8,516 · Apache-2.0 문서·코드 정리통계 완전차단 불가·문서정리 | **강점:** 작업마다 worktree를 나누고 프로젝트 의도를 코드 옆 `SPEC.md` 그래프로 남기는 JetBrains 인큐베이터 발상이 깔끔해요. **한계·감점:** pi 에이전트 중심이고 PostHog EU 오류/기본 이벤트를 완전히 끄는 설정이 없으며 문서 정리로만 확인했어요. | **추천:** pi 에이전트 사용자나 `SPEC.md` 그래프 규칙을 자기 워크플로에 차용할 때**비추천:** Claude Code 주력 팀이나 텔레메트리 완전 차단이 필요한 사내 환경 |
| B | **[OpenAgents](2026-12-01-openagents.html)** [openagents-org/openagents](https://github.com/openagents-org/openagents) ★4,525 · Apache-2.0/MIT 문서·코드 정리보안 [높음]·문서정리 | **강점:** 아웃바운드 HTTPS 연결로 인바운드 포트가 없고 `SECURITY.md`가 권한 한계를 투명하게 밝혀요. **한계·감점:** 커넥터가 Claude Code를 `--dangerously-skip-permissions`로 띄워 스레드 메시지가 곧 실행 지시가 되며 워크스페이스 토큰을 SKILL.md에 평문 기록해요. | **추천:** 팀 공용 셀프호스팅 스레드에서 엄격한 승인·plan 정책을 먼저 잠그고 시험할 때**비추천:** 개인 개발자나 기본 execute 모드로 사내 코드를 연결할 때 |
| B | **[page-agent](2026-12-01-page-agent.html)** [alibaba/page-agent](https://github.com/alibaba/page-agent) ★29,783 · MIT 데모 외부전송·가드무시 | **강점:** 스크립트 태그 1줄로 기존 코드 수정 없이 레거시 관리 화면에 자연어 검색·8칸 등록·표 읽기 GUI 에이전트를 얹어요. **한계·감점:** 무료 데모 번들이 화면 전체와 입력값을 중국 본토 서버로 보내고, 프롬프트 가드는 무시돼 위험 버튼을 HTML 속성으로 직접 숨겨야 해요. | **추천:** 자체 LLM 엔드포인트+`data-page-agent-not-interactive` 가드로 사내 레거시 도우미를 붙일 때**비추천:** 무료 데모 번들을 실제 업무 화면에 꽂거나 캔버스 차트·페이지 새로고침 폼을 다룰 때 |
| C | **[Paperclip](2026-12-01-paperclip.html)** [paperclipai/paperclip](https://github.com/paperclipai/paperclip) ★118,599 · MIT 문서·코드 정리의도치 않은 자동실행 | **강점:** 에이전트를 조직도·목표·예산으로 묶어 관리하는 React 대시보드 컨셉과 11초 로컬 기동은 인상적이에요. **한계·감점:** 생성 즉시 어댑터가 `claude`에 hello를 날리고 스케줄러를 꺼도 `todo` 배정 즉시 담당 에이전트를 깨워 의도치 않은 실행·과금 위험이 커요. | **추천:** 멀티 에이전트 조직도·예산 UI 아이디어만 격리된 환경에서 구경할 때**비추천:** 실제 코드·비용 계정이 연결된 환경에서 검증 없이 태스크를 배정할 때 |

#### 아직 Fieldbook에 미소개된 에이전트 오케스트레이션 · 터미널 워크스페이스 강자 · 대안 (5종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[OpenCode](https://github.com/anomalyco/opencode)** `anomalyco/opencode` | ★231,633 MIT · 최근 푸시 2026-12-07 | 멀티 모델·LSP 통합·TUI/세션 공유를 갖춘 오픈소스 터미널 코딩 에이전트 1위로, 워크스페이스 위에서 실제로 뛰는 핵심 엔진이에요. |
| 미소개 강자 S급 | **[LangGraph](https://github.com/langchain-ai/langgraph)** `langchain-ai/langgraph` | ★45,965 MIT · 최근 푸시 2026-12-07 | 순환 상태 그래프·내구 체크포인팅·Human-in-the-Loop 일시정지/재개를 프로덕션 표준으로 제공하는 Python/JS 에이전트 오케스트레이션 최강자예요. |
| 미소개 강자 A급 | **[OpenHands](https://github.com/OpenHands/OpenHands)** `OpenHands/OpenHands` | ★95,092 MIT · 최근 푸시 2026-12-07 | 컨테이너 샌드박스 안에서 코드·터미널·브라우저를 자율 수행하는 셀프호스팅 SW 엔지니어링 에이전트 플랫폼이에요. |
| 미소개 대안 A급 | **[Vibe Kanban](https://github.com/BloopAI/vibe-kanban)** `BloopAI/vibe-kanban` | ★28,935 Apache-2.0 · 최근 푸시 2026-12-05 | Claude Code·Codex·OpenCode 여러 에이전트를 칸반 보드·워크트리 단위로 병렬 실행하고 diff를 한눈에 관리하는 경량 워크스페이스예요. |
| 미소개 대안 A급 | **[Pydantic AI](https://github.com/pydantic/pydantic-ai)** `pydantic/pydantic-ai` | ★21,584 MIT · 최근 푸시 2026-12-07 | Pydantic 타입 검증·의존성 주입·구조화 출력과 Temporal/DBOS 내구 실행 연동을 가장 깔끔하게 풀어낸 Python 에이전트 프레임워크예요. |

## 10. 에이전트 보안 · 가드레일 · 평가 (4종 + 미소개 4종)

프롬프트·에이전트 회귀 평가 및 레드팀, 보안 감사 스킬, 설치 전 스킬 스캐너, 에이전트 네트워크·MCP 방화벽 4종을 비교합니다. 4종 모두 각자 고유한 보안 계층(평가·코드 감사·스킬 사전검사·네트워크 방화벽)을 맡아 C티어는 없지만, 어느 하나도 단독 방패가 되지 못합니다. Promptfoo(CI 평가) + Pipelock(네트워크 경계) + 미소개 S티어(Semgrep·DeepEval·Garak)의 다층 방어가 정석입니다.

*[그림] 그림 12. 카테고리 10(에이전트 보안·평가) 4종+4 및 카테고리 11(비용·토큰·게이트웨이) 5종+4 통합 티어 보드예요.*

### 한눈에 보는 클릭형 티어 보드

S기본값

[Promptfoo★27,889](2026-12-01-promptfoo.html)[미소개 강자Semgrep★18,246](https://github.com/semgrep/semgrep)[미소개 강자DeepEval★19,955](https://github.com/confident-ai/deepeval)

A추천

[Pipelock★1,029](2026-12-01-pipelock.html)[Trail of Bits Skills★8,634](2026-12-04-trailofbits-skills.html)[미소개 강자NVIDIA Garak★10,347](https://github.com/NVIDIA/garak)[미소개 대안NeMo Guardrails★7,658](https://github.com/NVIDIA-NeMo/Guardrails)

B특수

[SkillSpector★28,722](2026-12-04-skillspector.html)

C보류

해당 등급 없음

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[Promptfoo](2026-12-01-promptfoo.html)** [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) ★27,889 · MIT view 0.0.0.0 주의 | **강점:** YAML 어서션으로 프롬프트·모델·에이전트 회귀 테스트와 레드팀을 CI 게이트에 올리는 업계 사실상 표준 CLI예요. **한계·감점:** `promptfoo view`가 모든 인터페이스에 무인증 노출되고, `DISABLE_TELEMETRY=1`이어도 opt-out 핑 1건이 외부로 나가요. | **추천:** LLM 기능이 들어간 FE/서비스의 CI 프롬프트 회귀 테스트와 레드팀 파이프라인**비추천:** 공용망에서 `promptfoo view` 웹 뷰어를 인증 없이 열어 둘 때 |
| A | **[Pipelock](2026-12-01-pipelock.html)** [pipelab-org/pipelock](https://github.com/pipelab-org/pipelock) ★1,029 · Apache-2.0/ELv2 컨테이너 강제 필수 | **강점:** Go 단일 바이너리 프록시가 URL·본문·헤더·MCP 인자의 비밀값·환경변수(base64 포함) 유출을 막고 서명 영수증을 남겨요. **한계·감점:** 프록시를 우회하는 직접 연결은 못 막아 컨테이너 네트워크 강제가 필수이고 한국어 도구 설명 오염은 놓쳤어요. | **추천:** 사내망 옆 컨테이너 환경에서 에이전트 아웃바운드·MCP 트래픽 검문소로 둘 때**비추천:** OS 네트워크 차단 없이 프록시 환경변수만으로 보안을 기대할 때 |
| A | **[Trail of Bits Skills](2026-12-04-trailofbits-skills.html)** [trailofbits/skills](https://github.com/trailofbits/skills) ★8,634 · CC-BY-SA-4.0 CC-BY-SA·명시호출 | **강점:** 이름을 불러 쓰면 Semgrep 스캔과 `fp-check`로 24건 중 진짜 2건·오탐 22건을 정확히 가르는 전문 감사 절차를 밟아요. **한계·감점:** 평범한 보안 리뷰 요청에선 기준선과 결과(12/12)가 같았고 구 룰셋(`p/express` 등) 404와 글로빙 누락 버그가 있어요. | **추천:** 스캔 증적과 오탐 검증(`fp-check`) 절차가 필요한 보안 감사·PR 리뷰**비추천:** 97개 스킬을 통째 설치해 일반 코드 리뷰 품질이 저절로 오르길 기대할 때 |
| B | **[SkillSpector](2026-12-04-skillspector.html)** [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) ★28,722 · Apache-2.0 오탐 과다·--no-llm 필수 | **강점:** 스킬을 실행하지 않고 정규식·AST·YARA·테인트 정적 검사로 설치 전 1차 위험 신호를 JSON 감사 기록으로 남겨요. **한계·감점:** 235개 중 47개를 설치 금지로 찍는 과잉 오탐이 심하고 전역 설치·원격 지시·하드코딩 키 규칙이 비며 기본 LLM이 `build.nvidia.com`으로 전송돼요. | **추천:** `--no-llm` 정적 모드로 외부 스킬 설치 전 1차 거르개(E2·TT3·BH3 확인)로 쓸 때**비추천:** 0~100 위험 점수만 믿고 통과/차단을 자동 판정할 때 |

#### 아직 Fieldbook에 미소개된 에이전트 보안 · 가드레일 · 평가 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[Semgrep](https://github.com/semgrep/semgrep)** `semgrep/semgrep` | ★18,246 LGPL-2.1 · 최근 푸시 2026-12-07 | 다언어 AST 기반 결정적 정적 보안 분석(SAST) 표준으로, 에이전트 스킬이나 LLM 감사의 환각·비결정성을 원천 보완해요. |
| 미소개 강자 S급 | **[DeepEval](https://github.com/confident-ai/deepeval)** `confident-ai/deepeval` | ★19,955 Apache-2.0 · 최근 푸시 2026-12-04 | Pytest 스타일로 RAG 충실도·환각·에이전트 도구 호출 정확도·대화 일관성까지 50+ 지표를 코드 단위로 평가하는 Python 표준이에요. |
| 미소개 강자 A급 | **[NVIDIA Garak](https://github.com/NVIDIA/garak)** `NVIDIA/garak` | ★10,347 Apache-2.0 · 최근 푸시 2026-12-07 | LLM 탈옥·프롬프트 인젝션·데이터 유출·환각을 수백 종 프로브로 자동 공격하는 전용 오픈소스 레드팀 스캐너예요. |
| 미소개 대안 A급 | **[NeMo Guardrails](https://github.com/NVIDIA-NeMo/Guardrails)** `NVIDIA-NeMo/Guardrails` | ★7,658 Apache-2.0 · 최근 푸시 2026-12-07 | Colang 기반 입출력·주제 이탈·탈옥·RAG 근거 검증 가드레일을 앱 런타임에 선언적으로 끼워 넣어요. |

## 11. 비용 · 토큰 최적화 · 게이트웨이 · 관측 (5종 + 미소개 4종)

코딩 에이전트 세션 비용 대시보드, 멀티 LLM·MCP 게이트웨이, 터미널 멀티모달 AI CLI, 입력/출력 토큰 압축 프록시 5종입니다. 세션 비용 관측은 agentsview가 Go 단일 바이너리로 깔끔한 S티어였습니다. 반면 토큰 절감 프록시(Headroom·caveman)는 에러 줄 소실이나 오버헤드 역전 한계가 드러나, Rust 초고속 압축 프록시 RTK(★89k)와 게이트웨이·관측 표준(LiteLLM·Langfuse)이 미소개 S티어 1순위로 꼽힙니다.

### 한눈에 보는 클릭형 티어 보드

S기본값

[agentsview★6,577](2026-12-01-agentsview.html)[미소개 강자RTK (Rust Token Killer)★89,060](https://github.com/rtk-ai/rtk)[미소개 강자LiteLLM★64,688](https://github.com/BerriAI/litellm)[미소개 강자Langfuse★38,329](https://github.com/langfuse/langfuse)

A추천

[Bifrost★10,135](2026-12-01-bifrost.html)[vercel-labs/ai-cli★960](2026-12-06-vercel-ai-cli.html)[미소개 대안ccusage★19,775](https://github.com/ccusage/ccusage)

B특수

[Headroom★81,227](2026-12-01-headroom.html)

C보류

[caveman★124,757](2026-12-04-caveman.html)

### Fieldbook 소개 오픈소스 상세 티어 근거

| 티어 | 오픈소스 · Fieldbook 글 | 티어 배정 근거 (실측 강점 · 결정적 한계) | 추천 / 비추천 한 줄 판정 |
| --- | --- | --- | --- |
| S | **[agentsview](2026-12-01-agentsview.html)** [kenn-io/agentsview](https://github.com/kenn-io/agentsview) ★6,577 · MIT 인사이트 CLI 호출 주의 | **강점:** Go 단일 바이너리로 Claude Code·Codex 세션과 캐시 읽기/쓰기 비용을 SQLite 로컬 대시보드에 손계산과 일치하게 집계해요(`[try]`). **한계·감점:** 웹 한국어 검색이 조사 붙은 단어를 놓치고, 대화 화면이 비밀값을 가리지 않으며 '인사이트 생성'이 로컬 `claude` CLI를 호출해요. | **추천:** 여러 코딩 에이전트의 실제 토큰·캐시 비용과 세션 품질을 로컬에서 한눈에 볼 때**비추천:** 사내 공용 웹에 인증 없이 띄우거나 LLM 트레이싱 백엔드(→Langfuse)가 필요할 때 |
| A | **[Bifrost](2026-12-01-bifrost.html)** [maximhq/bifrost](https://github.com/maximhq/bifrost) ★10,135 · Apache-2.0 보안 [높음]·평문로그 | **강점:** Go 단일 바이너리로 멀티 LLM 가중치 분산·폴백·예산·캐시와 MCP 게이트웨이까지 SDK `baseURL`만 바꿔 연동해요. **한계·감점:** 로그인된 브라우저에서 localhost 타 포트 페이지가 관리 API로 가상 키 42자 전체를 읽는 심각한 보안 허점과 365일 평문 로그 기본값이 있어요. | **추천:** 가벼운 Go 바이너리로 팀 공용 LLM·MCP 게이트웨이를 운영할 때(암호화·오리진·로그 잠금 필수)**비추천:** 기본값 그대로 로컬 관리자 세션을 열어 두거나 100+ 공급자 생태계(→LiteLLM)가 필요할 때 |
| A | **[vercel-labs/ai-cli](2026-12-06-vercel-ai-cli.html)** [vercel-labs/ai-cli](https://github.com/vercel-labs/ai-cli) ★960 · Apache-2.0(파일누락) Gateway 강제 종속 | **강점:** 의존성 4개·61ms 기동·399/399 테스트 통과로 이미지|영상 파이핑, `ai decide` 확률 분기, `ai mcp` 미디어 서버가 극도로 깔끔해요. **한계·감점:** Vercel AI Gateway 강제 종속이라 Ollama·직접 API 키(BYOK)가 불가하고 `text`/`audio`는 `BASE_URL` 무시·비스트리밍이에요. | **추천:** Vercel AI Gateway 계정으로 CI·셸에서 멀티모달 생성과 타입드 분기를 돌릴 때**비추천:** 로컬 Ollama나 OpenAI·Anthropic 직접 키(BYOK)로 터미널 AI를 쓸 때 |
| B | **[Headroom](2026-12-01-headroom.html)** [headroomlabs-ai/headroom](https://github.com/headroomlabs-ai/headroom) ★81,227 · Apache-2.0 에러 줄 소실 위험 | **강점:** 대형 JSON 응답을 93% 압축하면서도 결제 실패·음수 행을 살리고 버린 원본을 hash로 복원하는 발상이 영리해요. **한계·감점:** Vite 빌드 로그에서 실제 원인 줄이 빠지고 tsc 에러 8개가 hash 없이 사라졌으며 원본 DB 평문 저장·익명 비콘이 기본 ON이에요. | **추천:** 구조화된 대형 API JSON 응답 토큰을 줄이고 `retrieve` 경로를 반드시 붙일 때**비추천:** 빌드·컴파일·테스트 에러 로그를 무검증 압축할 때(→RTK 비교 권장) |
| C | **[caveman](2026-12-04-caveman.html)** [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) ★124,757 · Apache-2.0 입력 +3,600토큰 역전 | **강점:** 설명 문장을 절반으로 줄여도 지정한 9개 항목을 유지했고 프록시가 빌드 로그 원인 줄을 살렸어요. **한계·감점:** 규칙·스킬 목록 자체가 호출마다 입력 약 3,600토큰을 추가해 실제 비용 절감에 역행하고, 한국어 과제에서 영어로 답했어요. | **추천:** 비용 절감이 아니라 '답변 읽기 길이 축약' 목적만으로 말투 스킬 1개만 쓸 때**비추천:** 실질적 토큰 비용 절감이나 한국어 응답 일관성이 중요한 팀 |

#### 아직 Fieldbook에 미소개된 비용 · 토큰 최적화 · 게이트웨이 · 관측 강자 · 대안 (4종)

| 구분 | 오픈소스 · GitHub | 검증 지표 (2026-12) | Fieldbook 소개 도구 대비 구체적 우위 |
| --- | --- | --- | --- |
| 미소개 강자 S급 | **[RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk)** `rtk-ai/rtk` | ★89,060 Apache-2.0 · 최근 푸시 2026-12-07 | 코딩 에이전트의 셸·git·빌드·테스트 출력을 Rust 단일 바이너리로 60~90% 압축해 Headroom의 에러 소실·caveman의 오버헤드 문제를 정면 돌파해요. |
| 미소개 강자 S급 | **[LiteLLM](https://github.com/BerriAI/litellm)** `BerriAI/litellm` | ★64,688 MIT+EE · 최근 푸시 2026-12-07 | Rust 코어+Python SDK로 100+ LLM 공급자 통합·가상키·예산·폴백·속도제한을 제공하는 오픈소스 AI 게이트웨이 업계 표준이에요. |
| 미소개 강자 S급 | **[Langfuse](https://github.com/langfuse/langfuse)** `langfuse/langfuse` | ★38,329 MIT+EE · 최근 푸시 2026-12-07 | 에이전트 실행 트레이스·프롬프트 버전 관리·비용 집계·평가 데이터셋을 셀프호스팅으로 제공하는 LLM 관측성 1위 플랫폼이에요. |
| 미소개 대안 A급 | **[ccusage](https://github.com/ccusage/ccusage)** `ccusage/ccusage` | ★19,775 MIT · 최근 푸시 2026-12-07 | 웹 대시보드 설치 없이 `npx ccusage` 한 줄로 로컬 Claude Code·Codex JSONL 로그의 일별·세션별 토큰과 달러 비용을 즉시 뽑아요. |

## Fieldbook 116편 전수 실측이 밝힌 6대 보안 · 기본값 함정

11개 카테고리를 가로질러 전체 데이터를 집계해 보니, 스타 수 10만~30만 개짜리 인기 오픈소스가 S티어에서 미끄러진 이유는 놀라울 정도로 비슷했습니다. 모델 성능이나 기능 부족이 아니라 **"편의성이라는 이름으로 열어 둔 위험한 기본값"**과 **"영어 전용 가정"** 때문이었어요.

*[그림] 그림 13. Fieldbook 전수 실측에서 반복 적발된 6대 보안·기본값·한국어 함정과 도입 전 필수 방어 체크리스트예요.*

1. **`0.0.0.0` 무인증 서버 및 로컬 CSRF 노출 (8+종):** `Transitions.dev` Refine(`:7331`·`CORS: *`), `Hindsight`, `LightRAG`, `Promptfoo view`, `OpenDataLoader PDF` 하이브리드, `Mastra dev`, `Bifrost` 관리 API까지 로컬 개발 도구 상당수가 같은 네트워크·브라우저 타 탭에서 인증 없이 접근 가능했습니다.
2. **전권 우회 플래그 자동 스폰 (6+종):** `Orca`(기본값), `Transitions.dev` Refine, `Open Design`, `OpenAgents`, `Impeccable` live Apply, `Harness²` Codex 실행기가 `--dangerously-skip-permissions`류 플래그를 기본 또는 자동 탐지로 붙였습니다.
3. **홈 설정·훅 무동의 덮어쓰기와 전역 설치 (14+종):** 읽기 전용인 줄 알았던 `transitions-agent scan`이 `~/.claude/skills`와 `~/.codex/AGENTS.md`를 고쳤고, `gstack`·`ECC`·`claude-mem`·`Beads`·`deja --auto`가 사용자 설정과 훅을 광범위하게 수정했습니다.
4. **기본 텔레메트리 및 외부 API 무고지 전송 (16+종):** 특히 `React Doctor`는 `REACT_DOCTOR_NO_TELEMETRY=1`을 줘도 커밋 SHA·경로를 점수 API로 전송해 `--no-score`가 필수였고, `Plannotator`는 사내 URL도 Jina Reader로 넘겼습니다.
5. **평문 비밀값·쿠키·프롬프트 원문 저장 (10+종):** 메모리·브라우저·프록시 도구 대부분이 API 키나 `HttpOnly` 쿠키를 평문 DB/JSON에 남겼습니다. `deja-vu`(9/10 마스킹)가 예외적으로 잘 막은 사례였어요.
6. **한국어·CJK 토크나이저·임베딩·타이포 결함 (15+종):** `Orama` 기본 한글 0/16건, `Mem0`·`Hindsight`의 한국어→영어 강제 저장, `Hallmark`·`taste-skill`의 `word-break: keep-all` 부재, PDF 스캔본 OCR 한계는 한국어 실무 팀이 도입 전 반드시 3문장 시험을 돌려야 하는 이유입니다.

## 종합 결론 및 다음 Fieldbook 리뷰 1순위 미소개 강자 TOP 12

전수 조사를 마치고 나면 AI·FE 오픈소스 생태계의 현재 지형이 선명해집니다. **테스트·검증(Playwright Test·Vitest·axe-core·chrome-devtools-mcp)**과 **컴포넌트/Generative UI(Storybook·Vercel UI SDK·json-render)**는 이미 실무 기본값이 탄탄히 서 있습니다. 반면 **에이전트 메모리·워크플로 스킬·토큰 압축** 영역은 과장된 마케팅과 무거운 훅·보안 허점이 섞인 과도기라, 가벼운 기준선(`deja-vu`·`Karpathy Skills`·`agentsview`)으로 시작해 꼭 필요한 기능만 얹는 전략이 가장 승률이 높았습니다.

*[그림] 그림 14. 목적별 10초 최적 스택 조합(좌)과 2026년 12월 GitHub API 실측 기반 다음 Fieldbook 심층 분석 최우선 후보 TOP 12(우)예요.*

이번 교차 검증에서 발굴한 미소개 대안 42종 가운데, 현시점 실무 파급력·활성 유지보수(전수 2026년 12월 푸시 확인)·Fieldbook 빈칸 보완 효과를 기준으로 추린 **다음 Fieldbook 심층 실측 1순위 TOP 12**입니다.

| 순위 | 오픈소스 · GitHub | 카테고리 | 2026-12 지표 | 왜 다음 실측 1순위인가 |
| --- | --- | --- | --- | --- |
| **1** | **[OpenCode](https://github.com/anomalyco/opencode)** `anomalyco/opencode` | 오케스트레이션·워크스페이스 | ★231,633 · MIT | 멀티 모델·LSP 통합·TUI/세션 공유를 갖춘 오픈소스 터미널 코딩 에이전트 1위로, 워크스페이스 위에서 실제로 뛰는 핵심 엔진이에요. |
| **2** | **[GitHub Spec Kit](https://github.com/github/spec-kit)** `github/spec-kit` | 워크플로·규율 스킬 | ★154,370 · MIT | GitHub 공식 스펙 주도 개발(SDD) 툴킷으로 `constitution→specify→plan→tasks→implement` 게이트를 30+ 에이전트에서 표준화해요. |
| **3** | **[Excalidraw](https://github.com/excalidraw/excalidraw)** `excalidraw/excalidraw` | 디자인QA·다이어그램 | ★137,061 · MIT | 사람과 AI(MCP)가 JSON 캔버스를 공동 편집하고 즉시 손으로 위치·라벨을 고칠 수 있어, 자동 배치 깨짐을 근본 해결해요. |
| **4** | **[Browser Use](https://github.com/browser-use/browser-use)** `browser-use/browser-use` | 브라우저·E2E·테스트 | ★122,983 · MIT | DOM 인덱싱+비전 결합으로 복잡한 다단계 웹 워크플로를 자율 수행하는 오픈소스 브라우저 에이전트 사실상 표준이에요. |
| **5** | **[RAGFlow](https://github.com/infiniflow/ragflow)** `infiniflow/ragflow` | 검색·RAG·파싱 | ★95,278 · Apache-2.0 | 심층 레이아웃 파싱, 시각적 청킹 편집, 문장별 원문 인용 하이라이트를 통합한 프로덕션 올인원 RAG 엔진으로 LightRAG·PageIndex의 검증성 공백을 메워요. |
| **6** | **[RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk)** `rtk-ai/rtk` | 비용·토큰·게이트웨이 | ★89,060 · Apache-2.0 | 코딩 에이전트의 셸·git·빌드·테스트 출력을 Rust 단일 바이너리로 60~90% 압축해 Headroom의 에러 소실·caveman의 오버헤드 문제를 정면 돌파해요. |
| **7** | **[MinerU](https://github.com/opendatalab/MinerU)** `opendatalab/MinerU` | 검색·RAG·파싱 | ★84,841 · Apache-2.0+ | 수식(LaTeX)·다단·CJK(한국어/중국어)·스캔 PDF OCR 정확도에서 Docling과 쌍벽을 이루는 최상위 오픈소스 문서 파서예요. |
| **8** | **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** `Fission-AI/OpenSpec` | 워크플로·규율 스킬 | ★76,625 · MIT | 기존 코드베이스(브라운필드) 변경을 델타 스펙(`propose→apply→sync→archive`)으로 가볍게 관리해 Superpowers·Spec Kit보다 일상 투입 비용이 훨씬 낮아요. |
| **9** | **[LiteLLM](https://github.com/BerriAI/litellm)** `BerriAI/litellm` | 비용·토큰·게이트웨이 | ★64,688 · MIT+EE | Rust 코어+Python SDK로 100+ LLM 공급자 통합·가상키·예산·폴백·속도제한을 제공하는 오픈소스 AI 게이트웨이 업계 표준이에요. |
| **10** | **[Penpot](https://github.com/penpot/penpot)** `penpot/penpot` | 디자인QA·다이어그램 | ★63,267 · MPL-2.0 | CSS Grid/Flex·W3C 디자인 토큰·SVG를 네이티브로 다루는 오픈소스 Figma 대안으로, 상용 pen.dev와 달리 완전 셀프호스팅이 가능해요. |
| **11** | **[Meilisearch](https://github.com/meilisearch/meilisearch)** `meilisearch/meilisearch` | 검색·RAG·파싱 | ★60,158 · MIT+EE | Rust 기반 초고속 하이브리드(전문+벡터) 검색 엔진으로, 한국어·CJK 토크나이징과 오타 허용·패싯을 별도 튜닝 없이 프로덕션 수준으로 제공해요. |
| **12** | **[LangGraph](https://github.com/langchain-ai/langgraph)** `langchain-ai/langgraph` | 오케스트레이션·워크스페이스 | ★45,965 · MIT | 순환 상태 그래프·내구 체크포인팅·Human-in-the-Loop 일시정지/재개를 프로덕션 표준으로 제공하는 Python/JS 에이전트 오케스트레이션 최강자예요. |

### 오늘 바로 적용하는 안전한 도입 점검 3줄

어떤 티어의 오픈소스를 고르든 아래 세 가지 습관만 지키면 Fieldbook에서 발견한 사고의 90%를 피할 수 있어요.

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
| 조사 기준일 | 2026-12-08 (Fieldbook `site/` 2026-12-01 ~ 2026-12-07 발행 전수 116편) |
| 분류 집계 | 총 116편 → 개별 오픈소스 112종(`pdf-parsers` 1편→3종 분리, `orca-herdr`+`rex-orca-herdr` 2편→Orca·Herdr 2종 통합) + 비공개 상용 2종(`pen.dev`, `Rex`) + 개념·논문·벤치마크 5편 |
| 티어 산정 범위 | 4종 이상 모인 11개 핵심 카테고리 101종 (실측 검증 90종 · 문서·코드 정리 11종) / 4종 미만 4개 군 11종 별도 공개 |
| 티어 분포 | S 14종(13.9%) · A 41종(40.6%) · B 32종(31.7%) · C 14종(13.9%) |
| 미소개 대안 검증 | 42종(미소개 강자 29종 · 미소개 대안 13종) 전수 2026-12-08 `gh api repos/<owner/repo>` 실시간 스타 수·SPDX/원문 LICENSE·최근 푸시일 교차 확인 |
| 시각 자료 | 그림 1~14 전량 전수 집계 데이터 및 GitHub API 실측 수치 기반 자체 제작 (Playwright Chromium 2× Retina PNG) |

```
# 전수 목록 추출 및 116편 100% 링크 무결성 검증
python3 tier_data.py                           # Categories >=4: 11, Ranked OSS: 101, Unfeatured: 42, Missing: 0
# 미소개 대안 42종 및 Fieldbook 주요 레포 실시간 GitHub API 조회 (2026-12-08)
gh api repos/<owner/repo> --jq '{full_name, stargazers_count, license: .license.spdx_id, pushed_at}'
# 14장 고해상도 인포그래픽 렌더링 (Playwright Chromium 2x DPR)
uv run --with playwright python render_charts.py
```
