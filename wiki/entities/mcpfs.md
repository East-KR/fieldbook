---
name: mcpfs
description: openai/mcpfs(commit 48b359f, 워크스페이스 0.1.0, Apache-2.0, 2026-12-01 공개). MCP 서버 하나나 여럿을 리눅스 읽기 전용 파일 시스템으로 마운트하는 Rust 개발자 데모. 도구는 `--help`가 붙은 Bash 스크립트(실행하면 ioctl로 데몬에 넘어가 `tools/call`), 리소스·스킬은 `cat`으로 여는 파일, 맨 위 `search`는 목록 검색 스크립트. 로컬은 FUSE(`mcpfs-fusefs`), VM 게스트는 vhost-user virtio-fs(`mcpfs-virtiofs`). 에이전트가 셸 명령(`ls`, `grep`, 파이프)만으로 MCP를 쓰게 하는 방식, 코드 모드·MCP CLI 도구(mcporter, mcp-cli)와의 차이, macOS에서 돌리는 법(Docker 리눅스 VM 컨테이너), 도구 422개 마운트의 토큰 측정, 처음 보는 에이전트 실험, 5초 시간 제한과 자격 증명 주의점을 볼 때 읽는다.
aliases: ["mcpfs", "openai/mcpfs", "MCP Filesystem Tools", "MCP 파일 시스템", "mcpfs-fusefs", "mcpfs-virtiofs", "mcpfs-vfs", "mcpfs-ioctl", "MCP를 파일로", "MCP as files", "MCP FUSE", "virtio-fs MCP", "user.mcp.input_schema", "fusermount3"]
metadata:
  type: tool
  repo: openai/mcpfs
  homepage: https://github.com/openai/mcpfs
  license: Apache-2.0
  tags: [AI, MCP, 코드 모드, 토큰, Rust]
  status: tried
  last_verified: 2026-12-08
  sources: [2026-12-08-mcpfs]
  goals: [mcp-integration, context-cost]
  use_when: "셸 도구만 가진 에이전트(리눅스 호스트나 VM 샌드박스)에게 MCP 서버를 줄 때, 그리고 API 참조처럼 결과가 큰 MCP 도구를 grep·jq로 걸러 읽게 하고 싶을 때. 처음 보는 Sonnet 에이전트가 사용법 설명 없이 명령 7개로 답했다(1회)."
  avoid_when: "macOS·Windows에서 바로 쓸 때(리눅스 전용, macOS 빌드는 fuser에서 멈춤), 5초 넘게 걸리는 도구·대화형 OAuth·프롬프트·샘플링이 필요한 서버, 쓰기 도구가 있는 서버를 탐색하는 에이전트와 같은 마운트에 둘 때."
  install_risk: low
  cost: "리눅스 컨테이너(2 vCPU) 릴리스 빌드 1분 38초, 바이너리 약 11.9 MB, 첫 마운트 0.84초(서버 7개 0.72초), 도구 422개 이름 목록 1,865토큰 대 정의 전체 133,240토큰, 에이전트 실험 명령 7개·28초·49,687토큰(1회)"
  evidence: one-run
---

## Current picture

- `openai/mcpfs`(commit `48b359f` "Initial public release" 하나, 워크스페이스 0.1.0, Rust edition 2024, Apache-2.0, ★ 3,040, 포크 165, 2026-12-01 공개)는 MCP 서버를 리눅스 읽기 전용 파일 시스템으로 마운트하는 개발자 데모다. README 첫머리가 "developer demo and is not production ready"다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 크레이트 다섯 개: `mcpfs-vfs`(세션·이름·캐시·검색 색인), `mcpfs-fusefs`(FUSE), `mcpfs-virtiofs`(vhost-user virtio-fs), `mcpfs-ioctl`(도구 실행 ABI), `mcpfs`(게스트·셸 도우미). MCP 클라이언트는 `rmcp` =3.6.0. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 직접 해 본 것: macOS에서 `mcpfs-vfs` 테스트 47개 통과·워크스페이스 빌드 실패(`fuser` build.rs), Docker 리눅스 VM 컨테이너(`--device /dev/fuse --cap-add SYS_ADMIN`)에서 릴리스 빌드·테스트 58개 통과·실제 FUSE 테스트 1개 통과, FUSE 예제 둘, OpenAI Docs MCP 마운트, 서버 7개·도구 422개 마운트, Sonnet 서브에이전트 실험. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 핵심 수치(1회): 도구 422개 정의 전체(모델용 JSON) 133,240토큰 대 `ls tools` 1,865토큰, `--help` 하나 394토큰, `./search screenshot` 72토큰. 2,311,678바이트(524,879토큰) 참조 문서를 `grep`으로 걸러 371토큰. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 422개 `--help`를 전부 읽으면 194,416토큰으로 JSON의 1.46배다. 목록을 줄이는 게 아니라 필요한 것만 펼쳐 보게 하는 방식이다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 가장 중요한 주의점: 마운트된 도구를 실행할 수 있는 프로세스는 데몬의 MCP 자격 증명으로 행동할 수 있고(README, VM 게스트 포함), 인자 없는 도구는 실행만 해도 `{}`로 호출된다. 요청마다 5초 시간 제한이 있다. [[cautions-medium-2]] 242번, [[cautions-low-2]] 508번. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

다른 섹션: Verdict, What it is, How to run, Observed results, Agent experiment, Compared with other approaches, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 셸만 가진 에이전트에게 MCP를 줄 때 통한다: 처음 보는 Claude Sonnet 서브에이전트가 마운트 경로만 듣고 `ls`·`file`·`head`·`grep`으로 명령 7개, 28초, 49,687토큰 만에 다섯 필드까지 맞혔다(1회). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- (판정) 큰 결과를 다루는 효과가 크다: 524,879토큰짜리 문서가 파이프 하나로 371토큰이 됐다(1회). 다만 에이전트가 늘 거르지는 않았다(20,035바이트 검색 결과는 그대로 읽음). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- (판정) 지금은 리눅스 전용 데모라 매일 쓰기보다 시험 단계다. 5초 제한(실험에서 한 번 걸림), 마운트 시점에 고정되는 목록, 표준 출력으로 나오는 오류가 걸린다. [[code-mode]]가 TypeScript와 샌드박스로 하는 일을 셸과 마운트로 한다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- (판정) install_risk low: 원격 설치 스크립트·전역 설치·텔레메트리 코드가 없고 빌드는 `cargo build --locked`. 다만 FUSE 장치 권한(또는 `SYS_ADMIN` 컨테이너)이 필요하고, 실행 권한이 곧 MCP 자격 증명 사용 권한이다. [[cautions-medium-2]] 242번. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## What it is

- 마운트 맨 위: `search`(목록 검색 실행 파일)와 내용이 있을 때만 생기는 `tools/`, `resources/`, `skills/`. 리소스 URI `foo://a/b/c`는 `resources/foo/a/b/c`가 된다. 위험한 바이트·`..`는 대문자 퍼센트 인코딩, 빈 구성 요소는 `~empty`, 너무 긴 이름은 SHA-256 이름, 원래 URI는 xattr `user.mcp.uri`(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 도구 파일은 Bash 스크립트다. 맨 위 주석에 NAME·DESCRIPTION·SYNOPSIS·OPTIONS·INPUT SCHEMA·OUTPUT SCHEMA가 있고 `--help`가 같은 내용을 찍는다. 읽기만 해서는 도구가 실행되지 않는다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 실행 경로: 스크립트의 Bash가 옵션을 처리 → `mcpfs invoke`가 JSON 객체 하나로 → 마운트된 스크립트를 읽기 전용으로 열고 ioctl `APPEND`(`_IOW('M', 0x70, char[4096])`)·`RUN`(`_IO('M', 0x71)`)·`NEXT`(`_IOR('M', 0x72, char[4096])`) → 데몬이 inode로 도구를 골라 `tools/call`. 인자 8MiB까지. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 스크립트에는 서버 주소·토큰이 없고 드라이버 경로(`driver='…/mcpfs-fusefs'`)만 있다. 세션과 자격 증명은 데몬이 갖는다. 바이너리를 마운트 동안 같은 경로에 둬야 한다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 리소스는 열 때 `resources/read`. 서버마다 최대 256개·16MiB를 30초 캐시하고 `ttlMs`가 짧으면 그것을 따른다. 도구 호출이 끝나면 그 서버의 리소스·스킬 캐시를 비운다. 구독을 지원하면 최근 읽은 URI 8개를 지켜본다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 스킬은 MCP Skills 확장([[skills-over-mcp]])을 따른다. 매니페스트의 SHA-256과 크기를 열 때 검사하고, 스킬 파일은 실행 권한 없는 데이터다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 대응 파일이 없는 것: 프롬프트, 샘플링, 대화형 elicitation, 대화형 OAuth. 이름 목록은 마운트 때 한 번만 받아 새 도구는 다시 마운트해야 보인다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 여러 서버: `--server NAME URI` 반복. 서버마다 `NAME/tools/`, 맨 위 `tools/`는 합친 보기이고 이름이 겹치면 `docs:search`처럼 접두사. 서버 이름이 `search`·`tools`·`resources`·`skills`면 `~server-` 접두사(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 한도(README): 투영 노드 262,144개, 마운트 전체 목록 예산 64MiB, `--help` 64KiB, Streamable HTTP 응답·SSE 이벤트 16MiB, virtio-fs 연결당 지연 open 8개·도구 호출 8개·열린 파일 1,024개. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 인증: 단일 서버는 `MCPFS_BEARER_TOKEN`, 여러 서버는 서버마다 `--bearer-token-env VAR`. 토큰 갱신은 서버의 인증 클라이언트가 하고 다시 마운트해야 한다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## How to run

- macOS(이 맥, Apple Silicon): `cargo test -p mcpfs-vfs --locked`는 47개 통과(빌드 46.84초). `cargo build --workspace --locked`는 `fuser v0.16.0` 빌드 스크립트에서 `not implemented: Building without libfuse is only supported on Linux`로 실패. macFUSE 같은 시스템 확장은 설치하지 않았다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 리눅스: Docker(Rancher Desktop) VM(Alpine 3.23, 커널 6.18.36, aarch64, 2 vCPU)에 `/dev/fuse`가 있어 `docker run --device /dev/fuse --cap-add SYS_ADMIN rust:1.97-bookworm`에 `fuse3`·`attr`·`jq`만 apt로 더해 마운트했다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 빌드: `cargo build --workspace --locked --release` 1분 38초, 최대 RSS 725,620KB. 바이너리 `mcpfs-fusefs` 11,910,200B, `mcpfs-virtiofs` 11,931,472B, `mcpfs` 893,592B. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 테스트: `cargo test --workspace --locked` 1분 2초, 58 통과(ioctl 5, vfs 47, virtiofs 3, vhost_user 3)·1 무시. 무시된 `cargo test --locked -p mcpfs-fusefs --test linux_mount -- --ignored`는 따로 통과(5.41초). `cargo fmt`·`clippy`는 이미지에 구성 요소가 없어 돌리지 않았다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 마운트: `mcpfs-fusefs mount https://developers.openai.com/mcp /mnt/openai-docs`(포그라운드, 0.84초 만에 준비). 여러 서버는 `mcpfs-fusefs mount /mnt/mcp --server docs https://developers.openai.com/mcp --server rea stdio:// --command python3 replay_server.py tools-rea.json …`. 해제는 `fusermount3 -u`. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- QEMU virtio-fs 예제(`examples/qemu-single/run.sh`)는 x86-64 리눅스 호스트와 호스트 커널 이미지가 필요해 돌리지 못했다. virtio-fs는 VM 없이 vhost-user 큐를 쓰는 통합 테스트 3개만 확인했다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Observed results

- `examples/fuse-single/run.sh` 0.28초 통과(`do_stuff --foo 7` → `{"foo":7}`), `examples/fuse-multi/run.sh` 통과(`tools/alpha:do_stuff`, `tools/beta:do_stuff`, `tools/beta_only`). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- OpenAI Docs MCP(도구 5개, 인증 없음): 맨 위에 `search`와 `tools/`만 생겼고 도구 파일은 3,448~3,877바이트, 권한 `-r-x------`. `--help` 5~9ms, `./search` 세 번 14ms, 빈 검색 결과는 출력 없이 종료 코드 0. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 호출: `search_openai_docs --query "Responses API streaming" --limit=3` 704ms, `fetch_openai_doc`(가이드 7,158B) 343ms, 참조 문서 2,311,678B 받기와 `grep` 2,542ms. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 이 서버는 JSON을 텍스트 블록 하나로 돌려줘서 `--pretty`가 효과가 없었다(주석 없는 텍스트 블록 하나는 본문 그대로 출력, README 규칙대로). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 서버 7개 마운트(OpenAI Docs, Fieldbook MCP, 코드 모드 글에서 저장한 rea·Astryx·Mastra·chrome-devtools-mcp·qmd `tools/list`를 재생하는 가짜 stdio 서버) 0.72초. 합친 `tools/` 422개, 이름이 겹친 `astryx:search`·`fieldbook:search` 2개. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 스키마 → 옵션: 422개 중 408개가 이름 붙은 옵션, 14개는 인자 없음, json-only 대체는 0개. 옵션 2,101개 중 `string` 1,128, `integer` 379, `boolean` 246, `object` 154, `array` 127, `number` 46. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- `additionalProperties: false`인 412개는 모르는 옵션을 로컬에서 막았다(`mcpfs-fusefs: unknown option --fullpage`). OpenAI Docs처럼 막지 않는 스키마는 오타(`--qeury`)가 서버로 넘어가 서버 검증 오류가 났다. 타입 오류(`--limit three`)는 mcpfs가 `--limit expects a JSON value of type integer`로 막았다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 도구·검증 오류 JSON은 표준 출력으로 나오고 종료 코드 1(`2>/dev/null`로도 299바이트 남음). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- Fieldbook MCP(`https://fieldbook-wiki.pages.dev/mcp`)도 마운트됐고 한국어 도움말이 깨지지 않았다. `fieldbook/tools/search --query "code mode"` 결과 11,614바이트. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Agent experiment

- 조건: Claude Sonnet 서브에이전트 1회, "MCP 서버들이 `/mnt/mcp`에 읽기 전용 파일 시스템으로 마운트돼 있다(mcpfs)"와 `docker exec … agent-sh.sh '<명령>'` 형식만 알려 줌, 웹 검색 금지, 래퍼가 명령·시간·출력 크기 기록. 질문: Responses API 스트리밍에서 함수 인자 조각 이벤트 이름과 필드, 공식 문서 인용. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 결과: `response.function_call_arguments.delta`, 필드 `type`·`item_id`·`output_index`·`delta`·`sequence_number`, 인용 "Emitted when there is a partial function-call arguments delta." 원문과 다섯 필드 모두 맞았다. 명령 7개, 28초, 보고 토큰 49,687, 읽은 출력 합 24,830바이트. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 행동: `--help` 대신 `file *`과 `head -c 1500`으로 스크립트 주석을 읽었다. `grep -rl`을 마운트 전체에 돌렸다(67ms, 결과 없음). `--anchor`로 섹션만 받으려다 `{"error":{"message":"request timeout after PT5S"}}`(5,011ms)를 받고, 전체 문서를 `grep -n -A12 … | head -40`으로 걸러 1,046바이트만 읽었다. 검색 결과 20,035바이트는 거르지 않았다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 시간 초과 명령의 기록상 종료 코드는 0이었다(파이프 끝 `head`의 종료 코드). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Compared with other approaches

- [[code-mode]]: 도구를 TypeScript API로 바꾸고 코드 실행 도구 하나를 준다. mcpfs는 도구를 실행 파일로 바꾸고 셸을 언어로 쓴다. 둘 다 중간 결과를 모델 밖에 둔다. Anthropic "Code execution with MCP"(2025-11-04)의 서버별 폴더·도구별 `.ts` 파일 구상을 실제 파일 시스템으로 만든 모양이다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- MCP CLI 도구(mcporter MIT ★5,151, philschmid/mcp-cli MIT ★1,293, f/mcptools MIT ★1,635): 명령 하나가 모든 서버를 감싸고(`list`·`info`·`call` 같은 하위 명령) macOS에서도 돈다. mcpfs는 도구 하나하나가 파일이라 `ls`·`grep -r`·`file`·`getfattr`가 통하고 virtio-fs로 VM 경계를 넘기지만 리눅스 전용이다. 이 도구들은 실행하지 않았다(README 기준). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- Vercel bash-tool·"We removed 80% of our agent's tools"(2025-12-22: 도구 약 17개 → bash, 5문항 토큰 −37%, 4/5 → 5/5)는 데이터를 파일로 두는 쪽이고, mcpfs는 MCP 자체를 파일로 바꾸는 쪽이다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 출력 스키마: OpenAI Docs 도구 5개 모두 "No output schema supplied."였다. 코드 모드 글의 다섯 서버 412개 중 `outputSchema`가 있는 것은 1개였다([[mcp]]). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Limits and gotchas

- 리눅스 전용. macOS 빌드는 `fuser`에서 멈추고, QEMU 예제는 x86-64 리눅스 호스트 전용(`This demo uses an x86-64 Linux guest on an x86-64 Linux host`). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- MCP 리소스 읽기·도구 호출은 5초 응답이 없으면 취소를 시작한다. 실험에서 `--anchor` 요청이 걸렸다. README는 시간이 다 된 도구가 이미 원격 상태를 바꿨을 수 있다고 경고한다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 마운트할 때 모든 서버 목록을 바로 처리해서 느린 서버 하나가 같은 마운트의 다른 서버 시작을 늦춘다(README). 이름·스키마는 다시 마운트해야 갱신된다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 오류 JSON이 표준 출력으로 나오고 파이프 뒤에서는 종료 코드가 가려진다. `tool | jq`는 오류를 데이터로 읽을 수 있다. (아이디어) `set -o pipefail`을 에이전트 셸 기본으로. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- `--help` 전부는 JSON보다 크다(194,416 대 133,240토큰). `for t in tools/*; do $t --help; done`은 손해다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- virtio-fs에서 크기를 열 때 알게 되는 리소스는 `sendfile`을 쓰는 게스트 프로그램에 처음 크기 0으로 보일 수 있다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Security and privacy

- 마운트된 도구를 실행할 수 있는 프로세스는 데몬의 MCP 자격 증명으로 행동할 수 있다(README, virtio-fs 게스트 포함). 토큰 문자열은 스크립트에 없지만 권한은 그대로 쓴다. [[cautions-medium-2]] 242번. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 인자 없는 도구는 터미널에서 실행하거나 빈 표준 입력으로 실행하면 그냥 `{}`로 호출된다(README, `list_api_endpoints`로 확인). 탐색하는 에이전트가 쓰기 도구를 실수로 부를 수 있다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- `http://` 주소에 bearer 토큰을 주면 평문으로 나간다(README). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 텔레메트리·분석 코드는 찾지 못했다(`grep -rniE 'telemetry|analytics|sentry|posthog'`). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Use cases

- 셸만 있는 에이전트에 문서 MCP 붙이기: Sonnet이 일곱 명령 만에 정답(해 봄, 1회). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 큰 도구 결과를 `grep`·`jq`로 줄여 받기: 524,879 → 371토큰(해 봄). (아이디어) 시스템 프롬프트에 "큰 출력은 파일로 받아 grep" 한 줄. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- 여러 MCP 서버의 도구 점검(이름 충돌 `ls tools | grep :`, `./search`, `getfattr`): 422개에서 겹친 `search` 둘을 찾음(해 봄). [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- (아이디어) VM 샌드박스 안 에이전트에게 virtio-fs로 MCP를 주고 자격 증명은 호스트에 두기. QEMU 예제는 돌리지 못했다. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]
- (아이디어) 브라우저 MCP를 마운트해 옛 화면·새 화면의 요청 목록을 `diff`로 맞대는 셸 스크립트. 가짜 서버로 옵션 변환까지만 확인. [source: 2026-12-08-mcpfs | as-of: 2026-12-08]

## Related

- [[mcp]], [[code-mode]], [[skills-over-mcp]], [[chrome-devtools-mcp]], [[rea]], [[astryx]], [[mastra]], [[qmd]], [[context-compression]]

