---
name: openresearch
description: alphaXiv/OpenResearch의 연구 에이전트 작업 공간과 실제 공개 문헌 CLI. 제목 검색 순위·원문 버전·수동 인용 범위와 무료 실행 경계를 확인할 때 읽는다.
aliases: [OpenResearch, alphaXiv/OpenResearch, orx, openresearch.sh]
metadata:
  type: tool
  repo: alphaXiv/OpenResearch
  homepage: https://openresearch.sh
  license: MIT
  tags: [AI, 문서 검색, 에이전트]
  status: partly-tried
  last_verified: 2026-12-06
  sources: [2026-12-06-openresearch]
  goals: [agent-ops]
  use_when: "공개 문헌을 실제 CLI로 찾고 버전 ID·원문·주장 검토 기록을 분리해 남길 때. 모델 연구 루프는 별도 검증한다."
  avoid_when: "검색 링크나 문자열 검사만으로 인용 정확도를 확정하거나 비공개 연구 질의를 외부 서비스에 보내면 안 될 때."
  install_risk: medium
  cost: "clone39MB·bin88MB·run파일합1,611,325B, agent model 호출0·유료 API비용0, 서버추론 미측정"
  evidence: one-run
---

## Current picture

- 실제 CLI0.2.32·릴리스 소스67fde0c6ce5432fe41e6c44a3d8cf1a64064b5a6을 사용했다. 초기main86d3f4fc와 구분해 태그를 맞췄고 checksum 비교 후 orx만 추출했다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- 고정 제목2개의 keyword/embedding 기본검색4회와 historical+날짜제한 후속3회를 실행했다. Attention 원논문 기본순위는keyword3/embedding없음, RAG는1/없음이었다. top3·각조건1회 관측이며 검색 일반 정확도 점수가 아니다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- paper 기본·full·버전요청5개를 실행하고 arXiv Attention v1/v7·RAG v4 PDF를 대조했다. Attention v1은41.0, v7 표2·초록은41.8/같은p8 본문은41.0이었다. 실제overview도 차이를 언급했다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- 직접 작성한 주장4개를 사람이 원문에 대조했다. 모델이 생성한 답을 평가하지 않았으며 문자열10조건 PASS와 자동 인용·함의 정확도는 별개다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- limit0 exit2, 강제PubMed 잘못된형식 exit1, 0000.00000 full 미추출 exit1이었다. 원문 미추출 메시지를 논문 부재 증명으로 쓰지 않는다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

다른 섹션: Verdict, How to run, Evidence boundaries, Security and privacy, Limits, Related.

## Verdict

- (판정) 조건부: 키 없는 공개 문헌 검색·조회와 버전·표·주장 대조는 확인했다. 연구 에이전트의 결론·자동 인용 검증 성공은 미검증이다. 외부 질의·선택 설치 경계는 [[cautions-medium-2]] 494번을 본다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- (판정) 특정 문헌을 이미 알면 버전ID로 조회하고, 새로운 후보를 찾으면 순위와 식별을 분리한다. 두 유명 논문 결과를 다른 분야·언어·문헌고찰 재현율로 일반화하지 않는다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

## How to run

- 공개 `site/examples/openresearch-replay/replay.py --binary <project-local-orx> --out <new-empty-dir>`는 격리 HOME/config/data/cache/TMP·제한PATH·no-telemetry·ORX_NO_UPDATE_CHECK=1을 사용한다. `--discovery-controls`는 날짜·우선순위 조건3개만 별도 실행한다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- `inspect.py`는 새 실행 원본과 고정PDF를 PyMuPDF1.26.7로 읽고 `verify.py`는 공개된 저장관측을 검사한다. 명령별입력·hash·stderr·크기와 수동판정은 공개했으며 전체논문·overview·바이너리는 재배포하지 않았다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

## Evidence boundaries

- historical과 날짜를 동시에 바꾼 결과 Attention keyword는원논문1위/반환2개, embedding은여전히없음/3개였다. RAG embedding은원논문1위/반환2개였다. 한 옵션의 독립효과는 측정하지 않았다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- 기본 paper는overview 우선·없으면추출문fallback, full은추출문요청이다. 바이트수 Attention25,011/40,157, v1 full37,503, RAG25,291/70,037은 품질점수가 아니다. 표의 열을 PDF로 다시 확인했다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- v1 요청은 실제다른본문·hash를 반환했지만 첫줄alphaXiv링크는버전을제거했다. 요청ID·원문버전·파일hash·절·표를 결과노트에 함께 남긴다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- RAG v4 section2.1의sequence/token차이와section4.2의상대적질적비교를 읽었다. 모든환각제거와버전무관41.8 주장은 거절했다. 수동카드는 OpenResearch생성답변이 아니다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

## Security and privacy

- 공개질의·ID는alphaXiv API/웹으로나간다. agent model호출0·유료API0이며 서버embedding추론·overview생성이력·패킷은미측정이다. 기존키·하네스설정·계정은사용하지 않았다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- (문서·코드) 공식설치기는CARGO_HOME, install-skills는하네스별전역스킬파일경로를쓴다. 이번에는둘다실행하지않고바이너리만추출했다. up·로그인·desktop·보안설정변경·서버실행없음이다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

## Limits

- 모델연구루프·생성답변·자동함의·인용페이지정확도·로컬모델하네스·관리형compute는미검증이다. PubMed는잘못된형식만실행했고OpenAlex/bioRxiv검색은문서·코드범위다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- 라이브검색순위·본문·hash는바뀔수있다. 이번검사는고정입력별1회관측과문자열탐색·별도수동독해이며검색품질벤치마크가아니다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]

## Related

- [[agent-skills]] — 하네스설치경로는코드로만읽었다. 설치없이문헌CLI를실행했다. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
- [[2026-12-06-openresearch]] — 입력·명령·원문버전과주장판정을담은원문. [source: 2026-12-06-openresearch | as-of: 2026-12-06]
