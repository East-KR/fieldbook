---
name: git-ai
description: feder-cr/git-ai(제품 이름 gitai, 코드 안 이름 Graft). Anthropic의 Scion 글을 따라 GitLab Gitaly를 포크한 서버 중심 버전 관리 서버와 sparse 작업 공간 CLI `graft`. 에이전트 여럿이 큰 레포 한 브랜치에 착륙하는 구조, storage core(DB+버킷), Git 호환 범위, worktree·얕은 sparse 클론과의 차이, NOASSERTION 라이선스를 볼 때 읽는다. AI 코드 추적 Git 확장 git-ai-project/git-ai와는 다른 도구다.
aliases: ["git-ai", "gitai", "feder-cr/git-ai", "github.com/feder-cr/git-ai", "Graft", "graft", "graft CLI", "graft clone", "graft sparse", "graft land", "graft-cache", "graft-verify", "graft-resolve", "graft-superfan", "graft-bench", "UserLand", "storage core", "Scion 오픈소스 구현", "에이전트용 Git", "Git designed for AI agents", "Gitaly fork"]
metadata:
  type: tool
  repo: feder-cr/git-ai
  homepage: none
  license: NOASSERTION
  tags: [AI, 버전 관리, Git, 셀프호스팅, 문서 정리]
  status: reference-only
  last_verified: 2026-12-01
  sources: [2026-12-01-git-ai]
  goals: [agent-ops]
  use_when: "(문서 기준) 에이전트 수십 개가 큰 레포 하나의 같은 브랜치에 짧은 변경을 계속 올려 push 경합·머지 큐가 병목일 때. 서버가 rebase·compare-and-swap으로 착륙시키는 구조나 에이전트별 토큰·임시 브랜치 정책을 설계 본보기로 볼 때."
  avoid_when: "(문서 기준) 에이전트가 몇 개뿐일 때(worktree + PR로 충분하다는 원문 판단). 오프라인 작업, 웹 UI·MR·CI가 필요할 때, 라이선스 검토 없이 사내에 들일 때(NOASSERTION, GPL-2.0 Git 포함). AI 코드 추적 도구 git-ai-project/git-ai를 찾을 때(다른 도구)."
  install_risk: medium
  cost: "미측정(실행 안 함), `--depth 1` 클론 50MB·2.54초"
  evidence: docs-only
---

## Current picture

- 에이전트 수십 개가 큰 레포 하나의 같은 브랜치에 짧은 변경을 계속 올리는 상황을 겨냥한 서버 중심 버전 관리 서버. GitLab의 Git RPC 서버 Gitaly(MIT)를 포크해 객체 API, 서버 쪽 blame·history, 머지 큐 없는 착륙 `UserLand`, 변경 로그를 더했다. 저장소는 평범한 Git 저장소다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- reference-only: 실행하지 않았다. 빌드에 Go 1.26·C 툴체인·Meson·Ninja가 필요한데 이 맥에 Go·Meson·Ninja가 없고 전역 설치를 하지 않았다. 클론, 문서·코드 읽기, GitHub API 확인, README 배너 GIF 프레임 추출, 직접 그린 구조도 두 장만 했다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- v0.4.2, 커밋 a17ad0f(2026-11-05), 별 931, 포크 94, Go, 레포 생성 2026-10-15, 릴리스 7개 모두 바이너리 없음. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- Anthropic과 관계없는 독립 구현이다. LIMITATIONS.md: "Not a Scion implementation." [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 이름 충돌: GitHub 이름 검색 1위 git-ai-project/git-ai(별 3,025, Apache-2.0)는 AI가 쓴 코드를 추적하는 Git 확장으로 이 도구와 무관하다. JGalego/git-ai도 다른 도구다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 라이선스: GitHub API는 `NOASSERTION`(key `other`). LICENSE 본문은 MIT 전문 + GitLab식 `ee/` 머리말(`ee/` 폴더 없음). `proxy/`는 Apache-2.0. 빌드가 GPL-2.0 Git을 바이너리에 넣고, 이를 다룬 이슈 #5와 PR #8·#11이 열려 있다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 가장 중요한 주의: LLM 충돌 해결기를 켜면 충돌 파일 세 버전과 커밋 메시지가 운영자가 고른 공급자로 가고, 비밀값이 있어도 막지 않는다("Secrets are not a reason"). `paths_deny`로 막아야 한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- worktree·얕은 sparse 클론과 갈리는 점: graft 작업 공간은 `.git`이 없고 이력을 서버에 묻으며, 커밋·rebase·착륙을 서버가 한다. 대신 늘 서버에 붙어 있어야 한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 주의점 순위: [[cautions-medium]] 31·66번, [[cautions-low]] 267·269·270번(문서로만). 일을 나누는 오케스트레이터와의 자리 비교는 [[agent-orchestration]]. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

다른 섹션: Verdict, What it is, Names, Architecture, Landing, Storage core, Git compatibility, Client (graft), How to run, Project benchmarks, License, Limits and gotchas, Security and privacy, Comparison, Use cases, Related.

## Verdict

- (판정) (문서 기준) 결과를 한 브랜치에 넣는 쪽의 도구다: [[paperclip]]이 일을 나누고 깨운다면 gitai는 여러 에이전트의 짧은 변경을 서버가 `UserLand`(rebase·CAS·배치)로 착륙시킨다. 둘을 함께 써 본 적은 없다([[agent-orchestration]]). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (판정) (문서 기준) 효과는 프로젝트가 잰 값뿐이다: 에이전트 50 × 변경 5, 충돌 20%에서 classic(같은 서버, 배치 끔) 착륙 100~106·시도 26.5~28.7 대 gitai 200·시도 1.0이었고 결정적 해결기를 켜면 250개 모두 착륙했다(16코어 한 대, 0.4.0 이후 재측정 없음). 빌드 도구가 없어 Fieldbook은 재지 않았다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (판정) (문서 기준) 고르는 기준은 레포 크기보다 같은 브랜치에 동시에 쓰는 주체 수다: graft 작업 공간은 `.git`이 없고 이력·커밋·착륙을 서버가 해 늘 서버에 붙어 있어야 한다. 에이전트 몇 개나 받아 읽기만 하는 용도에는 git worktree나 얕은·sparse 클론이 맞다는 것이 원문의 판단이고, 1.0 전이라 인터페이스가 바뀔 수 있다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (판정) install_risk medium(기준 2, 문서 기준): 서버는 언어 모델을 부르지 않고 AI는 기본 꺼짐이다. 켜야 생기는 위험으로 `graft-cache`에 `--token`을 주면 캐시에 닿는 모든 클라이언트가 그 토큰의 권한을 얻고(공유 `auth.token`은 관리자 자격, [[cautions-medium]] 31번), 선택 LLM 충돌 해결기는 충돌 파일 세 버전과 커밋 메시지를 비밀값이 있어도 운영자가 고른 공급자로 보낸다(66번, `paths_deny`로 막음). `make build`는 gitlab.com에서 Git 소스를 받아 컴파일하고 Go 1.26·Meson·Ninja가 필요하다. 그 밖에 `gc` 기본 꺼짐([[cautions-low]] 267번), 라이선스 혼재(269번), 이름 충돌(270번). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (판정) 비용은 재지 않았다(실행 안 함, 빌드 도구 없음). 받은 것은 `--depth 1` 클론 50MB(2.54초)뿐이고 릴리스 7개 모두 바이너리가 없어 쓰려면 직접 빌드해야 한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## What it is

- README "Why": 기존 Git 호스팅은 사람이 클론하고 몇 시간 일한 뒤 한 번 push하는 흐름용이고, 에이전트는 파일 몇 개를 건드리는 짧은 작업 수천 개를 몇 초 안에 같은 브랜치에 올리려 하므로 전체 클론, 머지 큐, 클라이언트 쪽 이력 탐색이 병목이 된다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 설계 출처는 Anthropic Engineering 글 "Redesigning source control at Anthropic"(2026-10). 글에 따르면 하루 머지가 2026년 5월 약 2,500건에서 9월 30,000건 넘게 늘었고, main 이력 거의 100GB, 압축 작업 사본 25GB 넘음, CI 체크아웃 하루 2,500만 번 수준. Scion은 공개되지 않았고 "by no means a suitable replacement for git for general use". [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- GitHub 레포 설명은 "in the spirit of Anthropic's Scion and OpenAI's Pando. Not affiliated with either". README 본문에는 Pando가 없고, 레포 안에서는 `doc/graft/design/dbfirst-writes.md`에 채택하지 않은 선택지로만 나온다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 하지 않는 것(LIMITATIONS.md): 웹 UI, 이슈, 머지 리퀘스트 워크플로, CI 없음. GitLab 대체가 아님. 서버는 언어 모델을 부르지 않는다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Names

- 레포 이름 git-ai, README의 제품 이름 gitai, 코드 안 이름 Graft(`[graft]` 설정, `graft` CLI, `internal/graft`, `doc/graft`). 서버 바이너리는 Gitaly에서 물려받은 `gitaly`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 같은 이름의 다른 도구: git-ai-project/git-ai("A Git extension for tracking the AI-generated code in your repos", 별 3,025, Apache-2.0, acunniffe/git-ai가 여기로 이어짐), JGalego/git-ai("Git extension for tracking AI-made changes", MIT), git-ai-project 포크 여럿. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- graft는 Git의 옛 기능 grafts와도 겹친다. 레포 문서(DERIVED.md, CONFIGURATION.md)에도 "shallow commits, grafts or replace refs"처럼 Git 쪽 뜻으로 나온다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 루트 `VERSION` 파일은 Gitaly 쪽 `19.5.0-rc3`이라 README의 0.4.2와 다르다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 구별 주의(위키 규칙): 이 노드 `git-ai`는 feder-cr/git-ai(gitai)다. AI가 쓴 코드를 추적하는 Git 확장 git-ai-project/git-ai와는 관계없는 도구이니 그 도구를 다룰 때는 이 노드에 합치지 말고 소유자를 붙인 다른 slug를 쓰고, 두 노드의 aliases로 서로 가리키게 한다. 이 노드의 aliases에는 git-ai-project 이름을 넣지 않았다. [[cautions-low]] 270번. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Architecture

- 서버: Gitaly에서 물려받은 `gitaly` 바이너리에 `[graft] standalone = true`를 켜면 GitLab 없이 돈다. GitLab이 답하던 접근 검사는 `[[graft.policy]]`(위에서부터, actor 글롭과 ref 글롭이 맞는 첫 규칙)가 답한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 인증: 공유 토큰 `auth.token`(운영자, 어떤 사용자로도 행동 가능)과 에이전트별 토큰 `[[graft.agent]]`. 에이전트 토큰 요청은 보낸 이름과 상관없이 토큰의 에이전트 이름으로 정책 판단·변경 로그 기록. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 에이전트는 허용 목록 RPC만 부를 수 있고, 저장소 삭제·커스텀 훅 설정 같은 관리 RPC는 열어 줄 수도 없다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 더한 서비스: `ObjectService`(`GetObjects` 이어 받기, `GetTree` 재귀), `DerivedDataService`(`Blame`, `PathHistory`, 커밋 ID 키로 저장해 무효화 불필요), `ChangesetService`(1부터 빈틈없는 순번·작업 종류·actor, `Watch`로 실시간 구독), `UserLand`, `SearchService`(서버에서 `git grep`, 인덱스 없음), `ReviewService`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 캐시: `graft-cache`를 노드마다 메모리 캐시(`--tier daemon`), 지역마다 디스크까지 쓰는 캐시(`--tier cache`)로 사슬로 잇는다. 저장할 때 내용으로 객체 ID를 다시 계산해 맞지 않으면 버린다. Anthropic 글의 `scion-daemon`·`scion-cache`와 같은 모양. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 바깥 도구(선택): `graft-verify`(착륙 뒤 브랜치 끝 테스트, bisect, `Graft-Auto-Revert` 트레일러 되돌리기, 시간당 상한), `graft-superfan`(서버 텔레메트리가 아니라 `graft watch --json`으로 변경 로그를 따라가며 컴포넌트 담당자에게 요약 전송, Slack 포함), `graft-resolve`(충돌 해결기). 지원하는 클라이언트 라이브러리는 Go SDK `sdk/` 하나, 다른 언어 바인딩 없음. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Landing

- `UserLand` 흐름(ARCHITECTURE.md): 브랜치 끝 T를 읽고, T가 C의 조상이면 fast-forward, 이미 올라갔으면 `already_landed`, 아니면 C를 T 위로 rebase → 훅·정책 → T에서 새 커밋으로 compare-and-swap → 지면 처음부터 재시도(기본 `max_attempts` 20) → 변경 로그에 `land`와 actor. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 문서에 따르면 2단계 벤치마크(에이전트 20, 브랜치 하나)에서 변경 하나에 시도 약 10번, p99 26초, 20번 넘겨 실패하는 변경이 있어 배치를 넣었다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 배치: 프로세스 안에서 브랜치마다 줄(lane), `window` 기본 10ms, `max_size` 기본 50(최대 100). 모인 요청을 차례로 rebase해 ref 갱신 한 번으로 올린다. standalone 모드에서만. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 충돌 해결: 기본 꺼짐. `[graft.land.resolver]`에 command 또는 URL. `graft-resolve` 전략 `trivial`, `union`, `rerere`, `command`, 선택 `llm`. 모델의 해결은 제안이고 `verify.command`가 실제 트리에서 통과해야 스스로 착륙한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Storage core

- `[graft.storage] mode` 기본 `off`: DB·버킷 없음. 원본은 디스크의 bare Git, 변경 로그 `graft/changesets.jsonl`(파일 잠금·fsync), 파생 데이터 `graft/derived/`. 퀵스타트 예제 설정이 이 모드. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `shadow`: 가져온 저장소의 ref 변경을 팩과 함께 DB에도 기록, DB는 쓰기를 거절하지 않고 오류는 세기만. 검증 용도. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `authoritative`: DB compare-and-swap이 성공해야 ref 변경 커밋. 요청마다 로컬 저장소를 DB 끝까지 따라잡게 하고 로컬 저장소는 어느 노드든 다시 만들 수 있는 캐시. standalone 필수, reftable 저장소만. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- DB는 SQLite(한 노드) 또는 PostgreSQL(여러 노드). 버킷은 gocloud URL `file://`, `s3://`, `gs://`, `azblob://`. 변경마다 새 객체를 팩 하나로 버킷에 먼저 올린 뒤 DB에 커밋. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 전환 절차: shadow로 켜기 → `graft storage import` → `graft storage verify --connectivity`와 오류 카운터가 깨끗하면 authoritative. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 쓰레기 수집 기본 꺼짐(켜기 전까지 버킷은 늘기만). README Status: 여러 노드는 한 머신에서 DB 하나·버킷 하나를 나눠 쓰는 식으로만 테스트, 다른 머신 노드와 S3·GCS·Azure는 테스트 안 됨. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (추정) SQLite·PostgreSQL·gocloud 버킷이 Anthropic 글의 Spanner·blob 저장소 자리를 채운다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Git compatibility

- 문서: "Every repository stays a normal Git repository. Anything that speaks upstream Gitaly RPCs keeps working." authoritative 모드에서는 훅을 거치지 않는 RPC(`CreateFork`, `FetchRemote` 등)가 `FailedPrecondition`으로 거절된다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `graft`는 `git push`·`git pull`용 Git 프로토콜을 말하지 않는다. 작업 공간 안 `git log`처럼 객체 그래프 전체가 필요한 명령은 일반 Git 클론이 있어야 한다(LIMITATIONS.md). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- Git 프로토콜은 Gitaly의 `SSHService`·`SmartHTTPService` RPC로 들어온다. standalone에서 `[gitlab-shell]`은 필요 없다고만 하고, `git clone ssh://…`를 받아 줄 앞단은 문서에 없다. 테스트(`internal/graft/e2e/policy_push_test.go`)는 디스크 경로에서 클론하고 `GIT_SSH_COMMAND`를 `gitaly-ssh receive-pack`으로 바꿔 push한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (추정) 일반 `git` 사용자를 standalone 서버에 붙이려면 SSH·HTTP 앞단을 직접 마련해야 한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `SSHService`는 에이전트 허용 목록에 없다. `agent_rpcs`로 열면 push는 정책 검사는 받지만 `UserLand`의 재시도·충돌 해결은 건너뛴다. 어느 경로든 ref 변경은 reference-transaction 훅이 정책을 다시 보고 변경 로그에 남긴다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Client (graft)

- 환경변수 `GRAFT_ADDRESS`, `GRAFT_TOKEN`, `GRAFT_STORAGE`, `GRAFT_USER`, `GRAFT_AUTHOR`. 명령 19개: `clone` `status` `diff` `commit` `land` `revert` `update` `sparse` `log` `watch` `show` `blame` `history` `cat` `search` `review` `storage` `repo` `policy`(`cmd/graft/main.go`). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `graft clone ADDR REPO DIR --branch main --sparse a/,b/`: 빈 폴더에만. 브랜치를 base 커밋으로 정하고, sparse 경로마다 재귀 트리 목록을 받아, 없는 blob을 한 번에 최대 500개씩 `GetObjects`로 받고 객체 ID를 다시 계산해 맞을 때만 `.graft/objects/`에 넣는다. 끊기면 쓴 것을 지운다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 작업 공간에는 `.git`이 없고 `.graft/state.json`(base 커밋, 브랜치, sparse 경로, 파일별 OID·모드·크기·mtime)과 blob 캐시뿐이다. `status`·`diff`는 로컬, `blame`·`history`·`log`·`search`는 서버 API. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `graft sparse docs/ src/api/`는 범위를 바꾸고, 로컬 변경과 부딪히면 아무것도 쓰지 않고 충돌 경로만 알린다. `graft update`는 바뀐 파일을 로컬에서 고쳤으면 거절한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `graft commit -m`은 `UserCommitFiles`로 서버의 임시 브랜치 `refs/heads/graft/<user>/<random>`에 커밋을 만들고, `--land main`이면 `UserLand`. 정책 거절 메시지 예: `policy denies "builder" to update "refs/heads/main" (rule 2)`. `graft land --abort`, `graft revert`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 예약 경로(`.git`, `.graft`)와 OS에서 안전하지 않은 이름은 받지 않고 경고. 심볼릭 링크는 대상 경로를 담은 일반 파일로 쓴다(`TODO(graft-complete)` 주석). [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## How to run

- 실행하지 않았다. 문서상 출발점(README Quick start): `git clone https://github.com/feder-cr/git-ai.git`, `make build`, `examples/graft/quickstart.sh`(서버, 캐시 데몬, 에이전트 둘, 착륙을 임시 폴더에서), `./_build/bin/graft`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `make build`는 `https://gitlab.com/gitlab-org/git.git`에서 고정 커밋(기본 v2.56.0)의 Git 소스를 받아 Meson으로 컴파일하고 `gitaly` 바이너리에 넣는다. 필요: Linux 또는 macOS, Go 1.26, C 툴체인, Meson, Ninja. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 클론 `git clone --depth 1` 2.54초, 50MB, 추적 파일 3,180개, Go 파일 2,688개(경로에 graft 포함 636개). [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Project benchmarks

- 프로젝트가 잰 값(README·BENCH.md, 16코어 한 대, 2026-10-20 두 번, 커밋 `bf95897`, 0.4.0 이후 재측정 없음): 에이전트 50 × 변경 5, 충돌 20%, 해결기 없음. classic(같은 서버, 배치 끔) 착륙 100~106, 시도 26.5~28.7, 분당 264~385, p99 4.4~5.2초. gitai 착륙 200, 시도 1.0, 분당 1,487~1,944, p99 1.9~2.7초. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 결정적 해결기(`resolve.toml`)를 켜면 250개 모두 착륙(분당 1,245~1,806, p99 2.0~3.4초). README 배너의 "git" 줄은 일반 Git이 아니라 이 classic이다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## License

- GitHub API `repos/feder-cr/git-ai/license`: `"key": "other"`, `"spdx_id": "NOASSERTION"`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `LICENSE`: 저작권 줄 두 개(2026 Federico Elia와 gitai 기여자, 2016~ GitLab Inc.) + "ee/ 안은 ee/LICENSE, 나머지는 MIT" 머리말 + MIT 전문. 커밋 a17ad0f에 `ee/` 없음. README "MIT licensed", PLAN.md "the fork is entirely MIT". [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 하위 라이선스: `proxy/LICENSE.txt` Apache-2.0, `internal/grpc/middleware/panichandler/LICENSE` 다른 저작권자의 MIT, `NOTICE` 1.9MB 서드파티 고지. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 빌드 산출물에 GPL-2.0 Git이 들어간다. 이슈 #5(2026-10-21, Git 파생 코드를 MIT로 바꿀 수 없다는 주장), 기여자 PR #8(번들 Git을 GPL-2.0 별도 프로세스로 LICENSE·README에 명시), 소유자 PR #11(2026-11-22, NOTICE·README에 번들 Git 항목) 모두 열림. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (추정) NOASSERTION은 MIT 본문 앞 머리말 때문에 표준 MIT와 맞지 않아서다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Limits and gotchas

- 서버는 Linux·macOS만, CI는 Linux에서만 테스트. CLI와 SDK는 Windows에서도 빌드·실행. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- README: 1.0 전에 인터페이스가 바뀔 수 있다. 2026-10-15 생성 후 3주 만에 0.4.2. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- `doc/graft` 마크다운 16,841줄, 상당 부분이 `PLAN.md`~`PLAN12.md` 설계서. PLAN.md는 작업 묶음마다 맡은 파일만 고치라고 하고 다른 에이전트와 병렬로 돌려도 된다고 적었다. (추정) 코딩 에이전트 여럿에게 나눠 맡겨 만들었다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (추정) 심볼릭 링크를 쓰는 모노레포는 작업 공간에서 동작이 달라질 수 있다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Security and privacy

- LLM 해결기를 켜면 충돌 파일 세 버전과 커밋 메시지가 운영자가 고른 공급자로 간다. RESOLVE.md "Secrets are not a reason": 비밀값도 보낸다. 락파일, 생성 파일, 압축 파일, 바이너리, 큰 파일은 보내지 않는다. 막을 경로는 `paths_deny`. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 캐시 계층에 `--token`을 주면 자격 없이 그 캐시에 닿는 모든 클라이언트가 그 토큰의 권한을 얻는다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 공유 토큰은 어떤 사용자로도 행동할 수 있는 관리자 자격. standalone에서는 `[[graft.policy]]`가 ref 변경의 유일한 권한 검사라 설정 파일·토큰 파일을 보안 설정으로 다뤄야 한다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 서버 자체는 언어 모델을 부르지 않고 AI는 기본 꺼짐. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Comparison

- git worktree: 공유 `.git`(이력 전부) + 브랜치별 전체 파일, blame·log 로컬, 오프라인 가능, 착륙은 push(경합은 클라이언트의 fetch·rebase·재시도 또는 PR·머지 큐). [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- 얕은·blobless·sparse 클론(Fieldbook 방식, 예: [[archify]] `--depth 1 --filter=blob:none --sparse` 41MB, GitHub 기준 1,974,326KB): 잘린 `.git`, 이력 잘림·없는 blob 지연 받기, 착륙은 일반 클론과 같다. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- graft 작업 공간: `.git` 없음, 이력은 서버 API, 커밋은 서버 임시 브랜치, 착륙은 서버의 rebase·CAS·배치, 오프라인 불가, gitai 서버 필요. 고를 기준은 레포 크기보다 같은 브랜치에 동시에 쓰는 주체 수. [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Use cases

- (아이디어) 레거시 화면 이관을 에이전트 여럿에게 나눌 때 "착륙은 서버가, 자동 해결은 검증 명령 통과한 것만" 규칙을 파이프라인 설계에 차용. 지금 규모(에이전트 몇 개)면 worktree + PR로 충분. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (아이디어) 리뷰·조사 에이전트가 클론 없이 blame·history·search API로만 질문. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- (아이디어) 에이전트별 토큰, `graft/<agent>/**` 임시 브랜치, main은 특정 에이전트만 쓰는 정책을 에이전트 권한 설계의 본보기로. "신원은 요청이 아니라 자격 증명에서." [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- Fieldbook처럼 받아 읽기만 하는 용도에는 얕은·sparse 클론이 계속 맞다(판단). [source: 2026-12-01-git-ai | as-of: 2026-12-01]

## Related

- [[archify]], [[bifrost]], [[astryx]]: Fieldbook이 얕은·sparse 클론을 쓴 사례. [[paperclip]]: 에이전트를 조직도로 묶어 관리(누가 무엇을 맡나), gitai는 결과를 한 브랜치에 넣는 쪽. [[agent-egress]]: LLM 해결기가 코드를 밖으로 보내는 경로. [source: 2026-12-01-git-ai | as-of: 2026-12-01]
- [[agent-orchestration]] — 일을 나누고 깨우는 오케스트레이터(Paperclip, OpenAgents)와 결과를 착륙시키는 gitai의 자리.
- [[cautions-medium]] 31·66번(`graft-cache --token`과 관리자 토큰, LLM 충돌 해결기의 비밀값 전송), [[cautions-low]] 267·269·270번(gc 기본 꺼짐, 섞인 라이선스, 이름 충돌). 모두 문서로만 확인.
