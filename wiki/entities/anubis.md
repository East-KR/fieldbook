---
name: anubis
description: 브라우저에 SHA-256·WebAssembly 작업증명(PoW) 챌린지를 부과해 AI 크롤러의 동적 서버 부하를 차단하는 MIT 오픈소스 Go 리버스 프록시(TecharoHQ/anubis v1.29.1, 1b50fc1). 가중치(WEIGH)·CEL 5단계 정책, 7종 챌린지(3티어 Rust WASM sha256·argon2id·hashx + wasm2js + 무JS metarefresh), 256-샤드 단일 사용 락과 EdDSA JWT 쿠키, 난이도별 Chromium 실측 및 Cloudflare Turnstile·WAF·robots.txt·Nepenthes 비교가 필요할 때 읽는다.
aliases: ["Anubis", "TecharoHQ/anubis", "Techaro Anubis", "anubis-proxy", "robots2policy"]
metadata:
  type: tool
  repo: TecharoHQ/anubis
  homepage: https://anubis.techaro.lol/
  license: MIT
  tags: [AI, 에이전트 보안, 셀프호스팅, 프록시, 성능, WebAssembly]
  status: tried
  last_verified: 2026-12-28
  sources: [2026-12-28-anubis]
  goals: [agent-safety]
  use_when: "동적 렌더링 CPU 비용이 큰 셀프호스팅 웹 서비스(cgit·Gitea·Forgejo·위키·문서 검색) 앞단에 외부 CDN 종속·텔레메트리 없이 AI 크롤러 1차 방어선을 세우려 할 때."
  avoid_when: "CDN 정적 캐싱으로 오리진 부하가 거의 없는 정적 블로그·문서 사이트(RSS·메신저 미리보기·모바일 마찰 손실이 더 큼), 쿠키 비활성 방문자 호환성이 필수일 때, 또는 분산 봇팜·계정 탈취 방어가 최우선인 대규모 상용 SaaS(Turnstile·관리형 WAF 권장)."
  install_risk: low
  cost: "소스 전체 빌드 38s(Go 61 MB 바이너리, WASM 9개 21.8~36.1 KB) · Go 테스트 39패키지 4,632 PASS(18.09s) · 프록시 RSS 42.1→66.0 MB, EdDSA JWT 통과 +0.04 ms(21,393 req/s) · Chromium PoW fast d2 67.3 ms / d4 118.3 ms / d5 1,831.6 ms / WASM sha256 20b 70.7 ms"
  evidence: one-run
---

## Current picture

- `TecharoHQ/anubis` v1.29.1(커밋 `1b50fc1`, 2026-12-20, MIT, 스타 25,191, 포크 876, 오픈 이슈 445)는 총 48,931줄(Go 본체 17,693줄 + Go 테스트 20,188줄 + YAML 정책 71파일 4,832줄 + TS/JS 2,918줄 + 로케일 32파일 2,016줄 + Rust WASM 954줄 + Templ 330줄) 규모의 오픈소스 웹 AI 방화벽 리버스 프록시다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 기사 속 통념("고정 난이도 5 JS SHA-256")과 달리 v1.29.1은 `data/botPolicies.yaml`의 `WEIGH` 누적 + CEL `thresholds` 5단계(기본 브라우저 `fast d=2`, GeoIP/ASN 누적 시 `d=4`·`d=6`)와 7종 챌린지(`fast`, `slow`, `metarefresh`, `preact`, Rust WASM 3티어 `sha256`·`argon2id`·`hashx` + `wasm2js`), `css-load` 확장, 256-샤드 단일 사용 락(`chall.Spent=true`), EdDSA/HS512 JWT 쿠키(7일, `X-Real-IP`·`policyRule` 바인딩)를 제공한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- Apple M4 Pro 로컬 `127.0.0.1` 격리 실측(1회): `SKIP_INTEGRATION=1 go test` 39패키지 4,632 PASS / 0 FAIL(18.09s); Chromium 7워커 중앙값 `fast` d2 67.3ms(솔버 12ms) · d3 66.3ms(15ms) · d4 118.3ms(46ms) · d4 순수 JS 폴백 224.8ms(160ms) · d5 1,831.6ms(1,426ms) vs WASM SIMD128 `sha256` 20비트 70.7ms(솔버 26ms, 54.8배 고속); 3,000건 프록시 부하에서 EdDSA JWT 통과 21,393 req/s(p50 +0.04ms, RSS 42.1→66.0 MB). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 서버측 `wazero` 검증 벤치마크에서 `sha256.wasm`은 1.358 μs, `hashx.wasm`은 52.43 μs인 반면 `argon2id.wasm`은 27.01 ms(19,889배)가 걸려 `wasm/wasm.go`가 4슬롯 세마포어와 512페이지 메모리 캡으로 검증 DoS를 방어한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 주의: HTTP 환경에서 `--cookie-secure=false` 단독 사용 시 CHIPS `Partitioned=true`가 자동 해제되지 않아 Chromium이 쿠키를 폐기하고, 기본 `ai-block-aggressive.yaml`에 `ai-robots-txt.yaml`이 빠져 `Claude-Code/1.0`이 통과하며, `Mozilla` 사칭 RSS 깨짐과 한국어(`ko.json`) 미포함이 확인됐다([[cautions-low-3]] 585·586번). [source: 2026-12-28-anubis | as-of: 2026-12-28]

다른 섹션: Verdict, What it is, How to run, Observed results, Limits and gotchas, Security and privacy, Use cases, Related.

## Verdict

- (판정) 동적 HTML 렌더링 부하가 큰 셀프호스팅 Git 포지(`cgit`·Gitea·Forgejo)·위키·문서 검색 서버에 상용 CDN 종속 없이 AI 크롤러 1차 방어선을 세울 때 적극 권장한다(1회 실측). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- (판정) CDN 정적 캐싱으로 오리진 부하가 미미한 정적 블로그·문서 사이트에는 전면 도입을 피하고(RSS·OG·모바일 마찰 손실), 대규모 상용 SaaS나 분산 봇팜 방어는 Cloudflare Turnstile·관리형 WAF·레이트 리밋과 병행하는 편이 낫다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- (판정) install_risk low: MIT 단일 바이너리(61 MB), 외부 텔레메트리 0, 256-샤드 단일 사용 락과 상수 시간 해시 검증을 갖췄다. 다만 HTTP 테스트 시 CHIPS `Partitioned` 미해제, 기본 정책의 `Claude-Code` 통과·RSS 깨짐, 한국어 로케일 부재를 사전 점검해야 한다([[cautions-low-3]] 585·586번). [source: 2026-12-28-anubis | as-of: 2026-12-28]

## What it is

- **가중치·CEL 5단계 정책 엔진 (`data/botPolicies.yaml`, `lib/policy/policy.go`):** UA·경로·헤더 정규식, CIDR, MaxMind GeoIP/ASN, JA4H, 서버 부하(`load_1m`) CEL 표현식을 위에서 아래로 평가해 즉시 `ALLOW`/`DENY`/`CHALLENGE`하거나 `WEIGH` 점수를 누적한 뒤 5단계 `thresholds`(`<=0 ALLOW`, `1~9 metarefresh d1`, `10~19 fast d2`, `20~29 fast d4`, `>=30 fast d6`)로 분기한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- **7종 챌린지 + `css-load` 확장:** `fast`(멀티워커 WebCrypto / Firefox·비HTTPS 시 `@aws-crypto/sha256-js`), `slow`(폐기 예정), `metarefresh`(무JS `difficulty*800ms`), `preact`(DOM 렌더), Rust WASM 3종(`sha256`·`argon2id`·`hashx`, `simd128`/`baseline`/`mvp` 3티어 + `wasm2js.mjs` 445.4 KB 폴백, 비트 단위 난이도)을 지원하며 `css-load` 확장으로 CSS `@import` 실제 요청 여부를 검증한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- **단일 사용 락·4종 스토어·JWT 쿠키:** 챌린지(UUIDv7 + 64B 난수, TTL 30분)를 `memory`/`bbolt`/`valkey`/`s3api`에 저장하고 `challengeLocks [256]sync.Mutex` + `chall.Spent = true`로 재사용을 차단하며, 통과 시 7일 유효 EdDSA(기본) 또는 HS512 JWT 쿠키(동적 접미사, `policyRule`·`X-Real-IP` 바인딩)를 발급한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- **의도된 HTTP 200 & 프록시 호환:** 공격적 스크래퍼의 재시도 폭주를 끊기 위해 기본 `status_codes`가 `CHALLENGE: 200`, `DENY: 200`(+ `Cache-Control: no-store`)을 쓰며, `gitweb` 세미콜론(`;`) 쿼리 원형 보존(`#1763`), `X-Anubis-Rule/Action/Status` 헤더 스트리핑 방지, 원 외부 `Referer` 복원 쿠키를 내장한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]

## How to run

- 격리 빌드 및 테스트: `git clone --depth 80 https://github.com/TecharoHQ/anubis.git && cd anubis && npm ci --ignore-scripts && SKIP_INTEGRATION=1 go test -count=1 ./... && go build -o ./var/anubis ./cmd/anubis` [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 로컬 HTTP 테스트 백엔드 앞단 실행: `./var/anubis --use-remote-address --cookie-secure=false --cookie-partitioned=false --target http://127.0.0.1:18080 --bind 127.0.0.1:18923 --metrics-bind 127.0.0.1:19090` [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 내장 해시레이트 벤치마크 UI: `./var/anubis --use-remote-address --cookie-secure=false --cookie-partitioned=false --debug-benchmark-js --target http://127.0.0.1:18080 --bind 127.0.0.1:18928` [source: 2026-12-28-anubis | as-of: 2026-12-28]

## Observed results

- 빌드·테스트(1회, Apple M4 Pro, Go 1.27.5): 전체 소스 빌드 38초(`anubis` 61 MB, `robots2policy` 38 MB, WASM 9개 21.8~36.1 KB); `SKIP_INTEGRATION=1 go test -json -count=1 ./...` 39패키지 4,632 PASS / 0 FAIL / 14 SKIP(18.09s). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 클라이언트 판정 매트릭스(1회, 기본 정책): `curl/8.7.1`·`NetNewsWire/6.1`·`Claude-Code/1.0`은 `weight=0` ALLOW, `GPTBot/1.2`·`ClaudeBot/1.0`·`HeadlessChrome`은 즉시 HTTP 200 DENY(`26301432c34cf028`), 스푸핑 `Googlebot`(사설 IP)과 `Mozilla` UA 사칭 `/feed.rss`는 CHALLENGE(5,455 B HTML), `/robots.txt`는 ALLOW, 커스텀 `path_regex: ^/feed\.rss$` 추가 시 RSS 정상 복구 확인. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- Chromium 1255 난이도·알고리즘 실측(1회, 7워커, 3~5회 중앙값 Wall/Solver): `fast d2` 67.3/12 ms · `d3` 66.3/15 ms · `d4` 118.3/46 ms · `d4 순수JS(Firefox UA)` 224.8/160 ms(3.5× 저속) · `d5` 1,831.6/1,426 ms; WASM `sha256` 12b 64.3/12 ms · 16b 64.6/14 ms · 20b 70.7/26 ms(동일 20비트에서 WebCrypto 대비 54.8× 고속); `hashx 10b` 65.6/12 ms · `argon2id 2b` 124.7/42 ms · `preact d1` 209.6 ms · `metarefresh d1` 2,331.3 ms. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- `go test -bench=. ./wasm` 서버 벤치마크(1회): `SHA256Dispatch` 스칼라 2.879 MH/s vs SIMD128 8.770 MH/s(3.05×), 서버 `wazero` 검증 1건 `sha256.wasm` 1.358 μs / `hashx.wasm` 52.43 μs / `argon2id.wasm` 27.01 ms(19,889×). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 프록시 부하·보안 프로브(1회, 동시성 20, 워밍업 후): 직접 3,000건 22,730 req/s(p50 0.70 ms, p95 1.43 ms) vs Anubis EdDSA JWT 통과 3,000건 21,393 req/s(p50 0.74 ms, +0.04 ms, p95 1.65 ms), PoW 발급 1,000건 12,104 req/s(p50 1.46 ms); RSS 유휴 42.1 MB → 부하 후 66.0 MB, CPU 1.37s; Double-Spend HTTP 500 차단, 변조 해시 HTTP 403 차단, 무쿠키 302→500 차단 확인. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 1차 프로덕션 사례(`git.kernel.org`, Konstantin Ryabitsev 보고): 일 610만 동적 `cgit` 요청 중 약 400만 건 차단, 210만 건(33.6%, 실제 인간 추정 11.7만 건)은 난이도 5에서도 통과해 1차 방어선으로 평가됨. [source: 2026-12-28-anubis | as-of: 2026-12-28]

## Limits and gotchas

- `lib/http.go:154-174`가 `--cookie-secure=false`일 때 `SameSite=None`만 `Lax`로 낮추고 기본 `Partitioned=true`(CHIPS)를 유지해 HTTP 환경에서 Chromium이 쿠키를 폐기하고 `cookies_disabled` 500 오류를 낸다([[cautions-low-3]] 585번). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 기본 `ai-block-aggressive.yaml`이 `ai-robots-txt.yaml`을 임포트하지 않아 `Claude-Code/1.0`이 통과하고, `Mozilla/5.0` 사칭 RSS 피드는 XML 대신 PoW HTML(HTTP 200)을 받아 깨지며, `openGraph.enabled`가 기본 `false`다([[cautions-low-3]] 586번). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 로케일 31개 중 한국어(`ko.json`)가 빠져 영어로 폴백되며, macOS 기본 환경(Bash 3.2, `brotli` 부재)에서는 `web/build.sh`의 `globstar`와 `brotli` 호출 보완이 필요하다. [source: 2026-12-28-anubis | as-of: 2026-12-28]

## Security and privacy

- 외부 클라우드(Google·Cloudflare 등)로 방문자 IP·행동 텔레메트리를 전송하지 않는 100% 셀프호스팅 구조이며, `subtle.ConstantTimeCompare`, 256-샤드 Double-Spend 락, `Connection` 홉바이홉 리스크 헤더 스트리핑 방어, `X-Real-IP` JWT 바인딩을 기본 제공한다. [source: 2026-12-28-anubis | as-of: 2026-12-28]
- 단, 쿠키 비활성 브라우저를 전면 차단하고 7일간 유지되는 고유 UUIDv7 `challenge` ID가 JWT에 들어가므로(GitHub Issue #50), 필수 기능 쿠키 고지(`impressum`)와 다중 노드 시 Ed25519 키·Valkey 스토어 공유가 필요하다. [source: 2026-12-28-anubis | as-of: 2026-12-28]

## Use cases

- 동적 렌더링 비용이 큰 셀프호스팅 Git 포지(`cgit`·Gitea·Forgejo)·위키 앞단의 AI 크롤러 1차 방어선(직접 실행). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- `--debug-benchmark-js`와 WASM `sha256`·`load_1m` 가중치를 활용한 평시 저마찰 / 공격 폭주 시 동적 PoW 강화(직접 실행). [source: 2026-12-28-anubis | as-of: 2026-12-28]
- (아이디어) 접근성 민감 커뮤니티에서 평시 `weight <= 0` 통과 + 부하 급증 시에만 무JS `metarefresh` 챌린지 자동 발동. [source: 2026-12-28-anubis | as-of: 2026-12-28]

## Related

- [[pipelock]] — 아웃바운드 에이전트 트래픽을 막는 Go 프록시 대 인바운드 AI 크롤러를 막는 Anubis의 대칭 구조.
- [[mcp-server-security]] — 로컬 바인딩·프록시 방어 계층 설계의 공통 관점.
- [[demolab]] — 본 분석의 1차 소스 코드 해부·격리 실측·2배율 시각 QA 방법론 출처.
