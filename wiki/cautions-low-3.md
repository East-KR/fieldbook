---
name: cautions-low-3
description: 위키 주의점 순위의 low 등급 셋째 파일(526번~, 2026-12-16 Decepticon부터). cautions-low-2가 100KB 한도에 닿아 이어 쓴다. 자율 레드팀 도구의 무인증 샌드박스 데몬과 내부망 아닌 네트워크, 작전 사이 데이터 분리, 옛 조직 이름이 남은 설치 스크립트, 코드를 못 따라온 보안 문서 같은 작은 주의점을 담는다. 도구를 설치하기 전에 low 등급까지 훑어볼 때 읽는다.
---

[[cautions-low-2]]에서 이어진다. 번호는 여러 파일에 걸친 전체 순위다: high는 [[cautions]], medium은 [[cautions-medium]]·[[cautions-medium-2]], low는 [[cautions-low]]·[[cautions-low-2]]·이 파일. 2026-12-16 [[decepticon]] 글 때 cautions-low-2가 100KB에 닿아 526번부터 이 파일에 쓴다. 등급 정의는 [[cautions]]에 있다.

## low

526. [[decepticon]] — 샌드박스 HTTP 데몬(9999)은 기본 인증이 없고 토큰(`SANDBOX_TOKEN`)은 선택이다(위협 모델 문서). 데몬 포트는 호스트에 열지 않고 Docker 망 안에서만 닿지만, LangGraph와 Neo4j가 `decepticon-net`·`sandbox-net` 두 망에 다 붙어 있어 위협 모델도 "Neo4j is not the only cross-plane network surface"라 적는다. 피하기: `SANDBOX_TOKEN`을 정하고 실습 VM에서만 돌린다(문서·코드로만 봄). [source: 2026-12-16-decepticon]
527. [[decepticon]] — 작전(엔게이지먼트) 사이 데이터 분리는 위협 모델이 "Open"으로 적는다: Neo4j는 한 사용자로 공유하고, docker 방식에서는 샌드박스 컨테이너를 작전마다 나누지 않는다. 고객이 다른 점검 기록이 한 그래프에 섞일 수 있다. 피하기: 작전마다 스택을 새로 띄우거나 `DECEPTICON_STACK_NAME`을 나눈다(문서로만 봄, 효과 확인 안 함). [source: 2026-12-16-decepticon]
528. [[decepticon]] — `https://decepticon.red/install.ps1`이 주는 파워셸 스크립트는 레포 사본과 CRLF와 한 줄이 달랐고, 그 줄에 옛 조직 이름 `$Repo='PurpleAILAB/Decepticon'`이 남아 있다. 지금은 GitHub가 BitterSecurity로 넘겨 주지만 옛 이름을 누가 다시 차지하면 다른 릴리스를 받게 될 수 있다. 피하기: 레포의 `scripts/install.ps1`을 직접 읽고 쓴다(텍스트로만 받아 비교, 실행 안 함). [source: 2026-12-16-decepticon]
529. [[decepticon]] — 보안 문서가 코드를 못 따라왔다: SECURITY.md는 지원 버전을 v1.4.x로 적고, README는 "16 agents"(langgraph.json은 21개)와 "LangGraph drives the sandbox via the Docker socket"(LangGraph 마운트는 이미 뺐음)을 적으며, 프롬프트 주입 방어 주석은 main에 없는 `SafeCommand`가 바깥 행동을 막는다고 하고, TELEMETRY.md TL;DR은 "raw prompts never transmitted"라면서 research 예시에 사람 입력을 담는다. 피하기: 문서보다 해당 버전의 코드와 CHANGELOG를 본다(코드·문서로만 봄). [source: 2026-12-16-decepticon]
