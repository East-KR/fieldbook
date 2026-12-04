# GitMCP와 비교 (2026-12-04)

같은 질문을 두 MCP 서버로 풀게 하고, 도구 호출 수·시간·토큰을 쟀어요.

질문: "블로그 글 중 FE 검증과 관련된 글의 링크를 알려주고 대충 무슨 내용인지 간단하게 정리해줘"

## 조건

| | GitMCP (이전 측정) | Fieldbook MCP (이번) |
|---|---|---|
| 서버 | `https://gitmcp.io/East-KR/fieldbook` | 이 폴더의 Worker를 `wrangler dev`(workerd)로 로컬에서 띄움, `http://127.0.0.1:5271/mcp` |
| 에이전트 | 하위 세션 | 새 하위 세션(general-purpose, Claude Opus 5.5). 프롬프트에 서버 주소와 "stateless JSON-RPC를 curl로 POST" 설명만 주고, 이 서버 밖의 주소나 로컬 파일은 쓰지 말라고 함 |
| 도구를 부르는 법 | MCP 도구로 직접 | Bash에서 curl로 JSON-RPC(도구 호출 하나가 Bash 호출 하나보다 작을 수 있음) |

## 결과

| | GitMCP | Fieldbook MCP | 차이 |
|---|---:|---:|---|
| 에이전트 도구 호출 | 22회 | **5회**(Bash) | −77% |
| 서버가 받은 MCP 요청 | — | 17건(`tools/list` 1, `search` 4, `list` 3, `show` 9). 서버 쪽 요청 기록과 일치 | |
| 걸린 시간 | 약 9분 | **57초**(하위 세션 기준, 띄우는 시간 포함 벽시계 79초) | 약 1/9 |
| 토큰 | 122,919 | **85,226** | −31% |

하위 세션이 보낸 요청 순서: `tools/list` → `search("FE 검증", type=article, limit=10)` → `list(type=article)` → `list(goal="FE 화면 검증")` → `search("화면 검증", type=article)` → `list(type=guide)` → `search("검증", type=article, tag="E2E 테스트")` → `search("비교", type=article, tag="화면 비교")` → 고른 글 9편에 `show(<글 slug>)` 하나씩.

답은 글 9편을 세 묶음으로 나눠 사람용 글 주소(`https://east-kr.github.io/fieldbook/site/….html`)와 두세 줄 요약을 달았어요.

- 브라우저로 동작 확인: chrome-devtools-mcp, gstack(`/qa`), anthropic-skills(webapp-testing), page-agent
- as-is/to-be 화면 비교: craft-anything
- 디자인·UI 점검: vercel-agent-skills, impeccable, hallmark, taste-skill

그리고 "리뷰나 지침만으로는 폰 폭(390px) 넘침 같은 문제를 놓치고, 실제 브라우저로 열어 봐야 잡힌다"는 여러 글의 공통 결론으로 맺었어요. 링크 9개는 모두 실제 글 주소였고, 요약은 각 글의 세 줄 요약과 맞았어요.

### 읽는 법과 한계

- 한 번씩만 돌렸어요. GitMCP 쪽 숫자는 이전 세션에서 잰 것이라 모델·환경이 완전히 같지는 않아요.
- 토큰 대부분은 하위 세션의 기본 문맥과 `show`로 글 9편의 요약을 하나씩 받은 데서 나왔어요. 서버 응답은 한 번에 0.3~5KB였어요(GitMCP는 90KB `llms.txt`, 91KB `_index.md`를 통째로 읽음).
- 하위 세션은 "FE 검증"에 맞는 가이드가 있는지 `list(type=guide)`로 찾았지만 아직 없었어요. 위키에 `wiki/guides/fe-qa.md`가 생기면 `recommend("화면 검증")`이나 `show("fe-qa")` 한 번으로 줄어들 여지가 있어요.
- 이 측정 뒤에 목표 slug 대응(`화면 검증`→`fe-qa`)과 `list(type=goal)`을 더했어요. 이 질문의 경로(검색과 글 열기)는 바뀌지 않았어요.

## 요청당 CPU 시간

Cloudflare Workers 무료 플랜의 요청당 CPU 10ms 한도를 보려고 쟀어요.

Node 22(Apple Silicon Mac)에서 새 프로세스마다 인덱스 파싱부터 첫 호출까지, 다섯 번의 중앙값이에요(`node test/bench.js`, 인덱스 785KB).

| 호출 | 파싱 | 첫 호출(검색 텍스트 준비 포함) | 처음 합계 | 이후 중앙값 | 이후 p90 |
|---|---:|---:|---:|---:|---:|
| tools/list | 2.3 | 0.1 | 2.4 | 0.00 | 0.00 |
| search "FE 화면 검증" | 2.1 | 7.3 | 9.4 | 1.91 | 4.48 |
| search "토큰 비용 줄이기" | 2.1 | 6.9 | 9.0 | 1.73 | 3.95 |
| search "Kubernetes 오퍼레이터" | 2.1 | 2.9 | 5.0 | 0.32 | 0.85 |
| show "gstack" | 2.1 | 0.2 | 2.3 | 0.00 | 0.03 |
| list | 2.3 | 0.6 | 3.0 | 0.20 | 0.37 |
| cautions "gstack" | 2.1 | 0.6 | 2.7 | 0.09 | 0.38 |
| cautions "텔레메트리" | 2.1 | 1.0 | 3.1 | 0.47 | 1.86 |
| recommend "FE 화면 검증" | 2.1 | 7.2 | 9.3 | 1.82 | 4.32 |

단위는 ms(user+system CPU). 처음 합계에는 JIT 컴파일과 검색 텍스트 준비(약 1ms)가 들어 있어요.

`worker.js`는 파싱과 검색 텍스트 준비를 전역 스코프에서 해서 isolate가 뜰 때 한 번만 하고(Workers의 시작 시간 한도 쪽), 요청에는 검색만 남겨요. workerd(`wrangler dev`)에서는 CPU 중 시계가 멈춰 있어 핸들러 안에서 시간을 잴 수 없었어요. 그래서 curl의 첫 바이트까지 시간에서 `ping`을 뺀 값으로 대신했어요(핸들러에 I/O가 없어 벽시계 ≈ CPU, `sh test/wall.sh`).

| 호출 (workerd) | 다시 띄운 뒤 첫 요청 | 중앙값(15회) |
|---|---:|---:|
| search "FE 화면 검증" | 4.4 | 1.8 |
| search "토큰 비용 줄이기" | 2.5 | 2.4 |
| recommend "FE 화면 검증" | 2.7 | 2.3 |
| cautions "텔레메트리" | 1.0 | 0.3 |
| list | 0.4 | 0.2 |

단위는 ms이고, `ping`의 중앙값 1.7ms를 뺀 값이에요.

판단: 요청 하나는 이 맥에서 2ms 안팎, 처음 요청도 5ms 안쪽이라 10ms 한도 아래예요. 다만 Cloudflare 서버의 CPU는 측정하지 못했어요. 파싱까지 요청에 넣어 세면 첫 요청이 9ms대라 여유가 작아요. 위키가 커지면 `CP_CAP`을 낮추거나 인덱스를 나눠야 해요. 배포 후 대시보드의 CPU 시간 지표로 다시 확인해야 해요.

빌드 크기: `wrangler deploy --dry-run` 기준 839KiB, gzip 268KiB(무료 플랜 한도 3MB 안). 이 측정 때 인덱스는 789KB였어요.
