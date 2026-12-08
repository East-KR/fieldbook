---
name: 2026-12-08-claude-seo
description: "원문 글: claude-seo로 Fieldbook 검색 노출 고치기. Claude Code에 붙이는 SEO 점검 플러그인이에요. 전문 에이전트들이 기술 SEO, 구조화 데이터, AI 검색 준비도를 나눠 살펴보고, 무엇부터 고칠지와 바로 붙일 수정 파일을 내줘요."
metadata:
  type: "article"
  title: "claude-seo로 Fieldbook 검색 노출 고치기"
  date: "2026-12-08"
  repo: "AgriciDaniel/claude-seo"
  tags: ["AI×FE", "SEO", "에이전트 스킬", "서브에이전트", "접근성", "성능"]
  reading_minutes: 27
  byline: "github.com/AgriciDaniel/claude-seo 읽는 데 27분 v2.7.1 · b209a09"
  human_page: "../../site/2026-12-08-claude-seo.html"
---

# claude-seo로 Fieldbook 검색 노출 고치기

Claude Code에 붙이는 SEO 점검 플러그인이에요. 전문 에이전트들이 기술 SEO, 구조화 데이터, AI 검색 준비도를 나눠 살펴보고, 무엇부터 고칠지와 바로 붙일 수정 파일을 내줘요.

## 요약

claude-seo는 Claude Code에 붙이는 SEO 점검 플러그인이에요. 서브 에이전트들이 기술 SEO, 구조화 데이터, AI 검색 준비도를 나눠 보고 고칠 순서와 수정 파일을 내줘요.

**판정: 처음 한 번은 꼭 돌려 볼 만해요** Fieldbook에서 빠진 것을 근거와 확인 방법까지 붙여 찾아 줬고, 고친 뒤 다시 점검하니 58점이 80점이 됐어요. 다만 한 번에 18분, 정가 5달러가 넘고 키 없이는 실제 검색 데이터가 없어서, 처음 한 번과 큰 수정 뒤에 돌리는 도구예요.

### /seo audit는 이렇게 돌아요

1. **가늠하기**: 주소를 받아 사이트 종류(블로그, 쇼핑몰, 가게 등)부터 정해요
2. **한 번만 받기**: 첫 화면, robots, sitemap, 크롤링 결과를 `raw/`에 모아 둬요
3. **나눠 보기**: technical·schema·geo·agentic 같은 에이전트 11개가 동시에 돌아요
4. **점수와 수정**: 가중 점수, 고칠 순서, 바로 붙일 `fixes/` 파일과 HTML 보고서를 만들어요

### 왜 봤나요

Fieldbook에는 글이 백 편 넘게 쌓였는데 검색으로 들어오는 사람은 거의 없었어요. 검색엔진이나 AI 검색이 이 사이트를 어떻게 읽는지 한 번도 본 적이 없었거든요.

마침 트렌딩에 claude-seo가 보였어요. Claude Code 안에서 SEO 점검을 통째로 돌려 준다는 플러그인이에요. 그래서 이 도구로 Fieldbook을 점검하고, 지적을 하나씩 확인해 고치고, 다시 점검해 앞뒤를 비교해 봤어요.

요즘 SEO 도구는 GEO·AEO, 그러니까 AI 답변에 인용되는 것까지 봐요. claude-seo는 이걸 따로 노는 기술로 팔지 않아요. Google 문서를 인용해 "여전히 SEO"라고 선을 긋고, 기본 SEO를 AI 검색 쪽에서 한 번 더 보는 목록으로 다뤄요.

**일반 SEO**

- 검색 결과에 링크로 뜨고 클릭받기
- 색인, 속도, 제목·설명, 링크, 구조화 데이터
- Search Console 노출·클릭으로 재요(키 필요)

**GEO·AEO**

- AI 답변에 근거로 인용되기
- 인용하기 좋은 문단, 저자·날짜, AI 크롤러 허용, llms.txt
- WebSearch 대리 질의, Lighthouse 에이전트 브라우징

### 스킬 29개, 에이전트 20개, 스크립트 70개

레포를 세어 보면 구조가 보여요. 스킬은 무엇을 어떤 순서로 볼지 정하는 절차서이고, 에이전트는 그 절차를 맡는 전문가예요. 스크립트는 페이지 47가지 점검이나 크롤링처럼 사람 판단이 필요 없는 일을 맡아요.

스크립트는 모델을 부르지 않아서 토큰이 들지 않고, 같은 사이트에는 같은 결과를 내요. 전후 비교를 할 때 이 점이 쓸모 있었어요. 설치 스크립트는 `~/.claude/`에 복사하는 방식이라 돌리지 않고 `--plugin-dir`로 그 세션에만 붙였어요.

플러그인으로 붙이면 훅도 같이 켜져요. 키를 보관하는 `~/.config/claude-seo/`를 모델이 직접 읽으면 막고, `~/.claude/settings.json`을 읽으려 하면 사람에게 한 번 묻게 해요. 유료 API인 DataForSEO는 하루 예산을 넘는 호출을 막고요. 가짜 입력을 넣어 보니 정말 그렇게 돌았어요.

*[그림] /seo audit의 흐름. 이번 점검에서 뜬 에이전트 11개로 그렸어요.*

### 점검 전 58점

에이전트 11개가 18분 동안 나눠 봤고, 종합 58점이 나왔어요. 구조화 데이터는 15점, 온페이지는 48점이었어요. 발견 50건 가운데 High가 12건이었고요.

가장 큰 건 글 목록이었어요. 카드가 자바스크립트로만 그려져서, 렌더링을 안 하는 크롤러에게는 빈 목록이었죠. 정적 크롤러가 글 2편밖에 못 찾자, 메인 세션이 목록에 박힌 글 데이터를 찾아 167쪽을 받는 스크립트를 그 자리에서 써서 돌렸어요.

*[그림] 점검 전 HTML 보고서 첫 화면. 심각도별로 거르고 고친 항목에 체크할 수 있어요.*

### 맞은 지적, 빗나간 지적

High와 Medium을 직접 다시 확인했어요. sitemap 없음, 메타 설명·OG·JSON-LD 없음, llms.txt의 404 링크, 이름 없는 버튼은 모두 맞았어요. 요약 보기 사진이 스크롤 전에 다 받아진다는 지적은 원인(`cloneNode`)까지 정확했고요.

사진 지적은 로컬에서 바로 재현됐어요. 티어 리스트 글을 스크롤 없이 열었더니 요약에 들어간 사진 12장이 첫 화면에서 모두 받아지고 있었어요. 복제하는 순간 주소가 먼저 들어가서 지연 로딩이 먹지 않았던 거예요. 새 이미지를 만들고 지연 로딩을 먼저 건 뒤 주소를 넣게 바꾸니 3장으로 줄었어요.

빗나간 것도 있었어요. 28자 한국어 제목에 영어 기준(30~60자)을 대 "너무 짧다"고 했고, .dev 도메인에 HSTS가 없다고 했어요. 재미있는 건 스크립트가 낸 이 오탐을 최종 보고서에서 에이전트가 스스로 빼거나 Low로 내렸다는 점이에요.

*[그림] 발견마다 근거, 수정 방법, 노력, 확인 방법이 붙어요.*

- 조회수 걱정은 과했어요. 렌더러 UA의 `ClaudeSEO`를 조회수 API가 이미 걸렀어요
- 다만 Web Analytics 비콘은 도구 쪽에서 막을 방법이 없었어요

### 화면과 주소는 그대로, 빌드 도구를 고쳤어요

고칠 때 선을 하나 그었어요. 화면에 보이는 것과 주소는 바꾸지 않아요. 제목 바꾸기, 날짜·저자 보이기, 루트 주소 구조는 따로 결정할 목록으로 남겼어요.

나머지는 모두 빌드 도구에 넣었어요. 새 `tools/seo.py`가 메타 설명, OG, JSON-LD를 이미 있는 제목·부제·태그로 만들고, sitemap.xml은 네 언어 주소를 묶어요. 글 목록 카드는 빌드 때 정적 HTML로 미리 그려요. 같은 마크업이라 화면은 그대로예요.

*[그림] 자바스크립트를 끈 브라우저로 연 라이브 목록. 왼쪽 고치기 전 0개, 오른쪽 고친 뒤 118개.*

```
User-agent: *
Content-Signal: search=yes, ai-input=yes
Disallow: /api/
Sitemap: https://fieldbook-wiki.pages.dev/sitemap.xml
```

### 다시 점검하니

배포 뒤 같은 조건으로 다시 돌렸어요. 종합 점수가 58점에서 80점이 됐고, 발견은 50건에서 26건으로 줄었어요. 구조화 데이터(15 → 88), 온페이지(48 → 84), 기술 SEO(62 → 86)가 크게 올랐어요. 콘텐츠와 AI 검색은 조금만 올랐는데, 남은 지적이 화면의 저자·날짜와 검색 등록처럼 이번에 손대지 않은 것들이에요.

Lighthouse 모바일에서는 글 SEO가 92에서 100, 에이전트 브라우징이 67에서 100이 됐어요. 정적 크롤러는 16쪽에서 441쪽까지 닿았고, 한국어 글 118편과 번역 63쪽을 모두 찾았어요.

*[그림] 고친 뒤 보고서. 발견 50건이 26건, High 12건이 7건이 됐어요.*

*[그림] 점검 전후 비교. claude-seo 점수, Lighthouse 모바일, 크롤링 결과예요.*

- 58 → 80 점: claude-seo 종합 점수
- 0 → 118 개: JS 끈 목록의 글 링크
- 12 → 3 장: 요약 보기 첫 화면 사진 요청
- 18분 · 5.45 달러: 전체 점검 한 번(정가 기준)

### 써 보니 걸리는 것

무거워요. 런타임만 1.2GB이고, 전체 점검 한 번에 Sonnet 출력이 20만 토큰쯤 나와요. 고친 뒤 확인은 토큰이 안 드는 스크립트로 충분했어요.

키가 없으면 노출·순위·검색량 같은 실제 검색 데이터가 하나도 없어요. 점수는 이 도구의 판단이지 검색엔진 지표가 아니에요. 에이전트가 작업 폴더 근처 파일도 읽으니, 점검은 빈 폴더에서 돌리는 게 좋아요.

- 설치 스크립트는 `~/.claude/`에 복사해요. 써 보기만 할 거면 `--plugin-dir`로
- PageSpeed Insights는 키 없이 429, PDF 보고서는 Pango가 없어 실패
- 보고서 끝에 만든 사람의 커뮤니티 홍보 문구가 붙어요

### 누구에게 맞을까요

**이럴 때 좋아요**

- 새로 연 블로그·문서 사이트를 처음 점검할 때
- 정적 사이트 빌드에 SEO 단계를 넣을 기준이 필요할 때
- llms.txt, AI 크롤러 허용 같은 AI 검색 준비도를 한 번에 볼 때

**이럴 땐 글쎄요**

- 작은 수정마다 돌릴 때(결정적 스크립트만 쓰는 편이 나아요)
- 실제 순위·검색량이 필요한데 키를 넣을 수 없을 때
- 점검 결과를 확인 없이 그대로 고치려 할 때

### 어디에 써먹을 수 있을까

- **새로 연 블로그나 문서 사이트의 첫 점검** [해 봤어요]: sitemap, 메타 설명, 구조화 데이터, JS로만 그려지는 목록처럼 빠뜨리기 쉬운 것을 한 번에 훑어요. 이번에 Fieldbook으로 해 봤어요.
- **정적 사이트 빌드에 SEO 단계 넣기** [해 봤어요]: `fixes/`를 그대로 붙이지 않고 빌드 도구가 매번 만들도록 옮기는 기준으로 썼어요. 다음 글부터 저절로 붙어요.
- **배포 뒤 회귀 확인** [일부만 해 봤어요]: `page_checks.py`, `sitemap_discovery.py`, `agentic_check.py`는 토큰 없이 몇 초면 끝나요. CI에 넣는 건 아직 아이디어예요.
- **AI 검색·에이전트 준비도 점검** [해 봤어요]: AI 크롤러 허용, llms.txt 링크, 마크다운 사본, Lighthouse 에이전트 브라우징을 함께 봐요. llms.txt의 404 링크를 여기서 찾았어요.
- **키를 넣어 실제 검색 데이터와 함께 보기** [아이디어]: Search Console이나 DataForSEO를 붙이면 키워드 표가 추정이 아니라 측정이 돼요. 이번에는 키를 넣지 않았어요.

### 설치 전에 알아 둘 것

- [중간] `install.sh`는 스킬과 에이전트를 `~/.claude/`에 복사하고 파이썬 런타임과 Chromium을 깔아요. 써 보기만 할 거면 `--plugin-dir`와 `CLAUDE_SEO_DATA_DIR`로 한 폴더에 가두세요.
- [중간] 에이전트가 Read·Glob으로 작업 폴더 근처 파일도 읽어요. 저장소 안에서 돌리면 아직 공개하지 않은 파일 이야기가 보고서에 들어갈 수 있어요.
- [낮음] 렌더러가 Web Analytics 비콘을 막지 않아요. 점검 방문이 방문 통계에 섞일 수 있어요.
- [낮음] DataForSEO 같은 유료 확장은 쓰는 만큼 돈이 나가요. 훅이 하루 예산을 막아 주지만 키를 넣기 전에 한도를 정해 두세요.

### 바로 시작하려면

빈 폴더에서 돌리면 라이브 사이트만 봐요. 첫 setup에 몇 분 걸려요.

```
git clone https://github.com/AgriciDaniel/claude-seo
export CLAUDE_SEO_DATA_DIR=$PWD/seo-runtime
claude-seo/scripts/claude-seo setup
mkdir audit && cd audit && claude --plugin-dir ../claude-seo
# 세션 안에서: /seo audit https://내-사이트/
```

## 세 줄 요약

- claude-seo는 서브 스킬 29개와 서브 에이전트 20개로 된 Claude Code 플러그인이에요. `/seo audit` 한 번에 크롤링, 기술 SEO, 구조화 데이터, GEO(AI 검색 인용 준비도), 에이전트 준비도를 나눠 보고 점수와 수정 파일을 내줘요.
- Fieldbook을 점검하니 58점이었어요. 글 목록이 자바스크립트로만 그려져 크롤러가 글 2편밖에 못 찾았고, sitemap·메타 설명·구조화 데이터가 없었어요. 지적은 대부분 맞았고, 한국어 제목 길이처럼 빗나간 것도 몇 개 있었어요.
- 화면과 주소는 그대로 두고 빌드 도구를 고친 뒤 다시 점검하니 80점이 됐어요. 다만 한 번에 18~26분, 정가 5~6달러가 들어서 처음 한 번과 큰 수정 뒤에 돌릴 도구예요.

Fieldbook은 지금까지 글을 백 편 넘게 쌓았는데, 검색으로 들어오는 사람은 거의 없었어요. 글을 쓰는 데만 신경 썼지, 검색엔진이나 AI 검색이 이 사이트를 어떻게 읽는지는 한 번도 본 적이 없거든요. 마침 GitHub 트렌딩에 [claude-seo](https://github.com/AgriciDaniel/claude-seo)가 올라와 있었어요. Claude Code 안에서 SEO 점검을 통째로 돌려 준다는 플러그인이에요. 그래서 이번 글은 도구 소개에 그치지 않고, 이 도구로 Fieldbook을 실제로 점검하고, 나온 지적을 하나씩 확인해서 고치고, 다시 점검해 앞뒤를 비교하는 흐름으로 썼어요.

미리 말해 두면, 점검 결과를 그대로 믿지는 않았어요. 맞는 지적도 많았지만, 한국어 제목 길이를 영어 기준으로 재거나, 우리 도메인에는 해당하지 않는 보안 헤더를 깎는 식으로 빗나간 것도 있었어요. 그 둘을 가르는 과정이 이 글의 절반쯤 돼요.

## claude-seo는 어떤 도구인가

claude-seo는 Agrici Daniel이 만든 MIT 라이선스 플러그인이에요. 분석할 때 스타는 35,094개였고, 버전은 v2.7.1(커밋 b209a09)이에요. 설치하면 `/seo`로 시작하는 명령이 생기고, 그 뒤에서 마크다운으로 된 스킬과 에이전트, 파이썬 스크립트가 함께 움직여요.

레포를 세어 보면 구조가 잘 보여요. `skills/` 아래 스킬 폴더가 29개, `agents/` 아래 에이전트 정의가 20개, `scripts/` 아래 파이썬 스크립트가 70개 있어요. 에이전트 20개는 모두 `model: sonnet`으로 적혀 있고요. 스킬 쪽 마크다운만 합쳐도 약 882KB라서, 프롬프트 묶음이라기보다는 SEO 지식을 문서로 쌓아 둔 작은 책에 가까워요. 테스트 파일도 203개나 돼요.

역할은 셋으로 나뉘어요. 스킬은 무엇을 어떤 순서로 볼지 정하는 절차서예요. 에이전트는 그 절차를 맡아 하는 전문가고요. 스크립트는 사람 판단이 필요 없는 일을 맡아요. 페이지 47가지 기계 점검(`page_checks.py`), 크롤링(`crawl_site.py`), robots.txt와 llms.txt 해석(`agentic_check.py`), sitemap 찾기 같은 것들이죠. 이 스크립트들은 모델을 부르지 않아서 토큰이 들지 않고, 같은 사이트에 돌리면 같은 결과가 나와요. 나중에 전후 비교를 할 때 이 점이 꽤 쓸모 있었어요.

*[그림] /seo audit의 흐름. skills/seo-audit/SKILL.md를 읽고 이번 점검에서 실제로 뜬 에이전트 11개로 그렸어요.*

`/seo audit`는 먼저 Stage 0에서 첫 화면 렌더링, robots.txt, sitemap 찾기, 크롤링을 한 번만 해서 `raw/`에 모아 둬요. 그다음 에이전트들이 그 자료를 나눠 읽으면서 같은 페이지를 여러 번 받지 않게 하죠. 사이트 종류를 먼저 가늠해서, 가게 사이트면 local·maps 에이전트를, 쇼핑몰이면 ecommerce 에이전트를 더 붙여요. Fieldbook은 블로그라서 그런 것들은 빠지고 11개가 떴어요.

### GEO, AEO는 일반 SEO와 뭐가 다른가

요즘 SEO 도구들이 꼭 넣는 말이 GEO(Generative Engine Optimization)와 AEO(Answer Engine Optimization)예요. 둘 다 검색 결과 목록에 링크로 뜨는 것보다, ChatGPT 검색이나 Perplexity, Google AI 개요 같은 답변 엔진이 내 글을 근거로 인용하게 만드는 쪽에 무게를 둬요. 그래서 링크 순위보다 "이 문단을 떼어서 인용할 수 있나", "누가 언제 쓴 글인지 분명한가", "AI 크롤러가 막히지 않았나" 같은 것을 더 봐요.

재미있는 건 claude-seo가 이걸 과장하지 않는다는 점이에요. `skills/seo-geo/SKILL.md` 맨 앞에 Google 문서의 문장을 그대로 인용해 둬요. 생성형 AI 검색을 위한 최적화도 Google 검색 입장에서는 "여전히 SEO"라는 거예요. llms.txt, 글을 AI용으로 잘게 나누기, AI용으로 고쳐 쓰기 같은 요령은 Google이 효과 없다고 한 것들이라고 적어 두고, 커뮤니티 조언이 Google 1차 자료와 어긋나면 Google을 따르라고 해요. 그러니 이 도구가 말하는 GEO는 따로 노는 새 기술이라기보다, 기본 SEO를 AI 검색 쪽에서 한 번 더 점검하는 목록에 가까워요.

|  | 일반 SEO | GEO·AEO (claude-seo의 seo-geo, seo-agentic) |
| --- | --- | --- |
| 목표 | 검색 결과에 링크로 뜨고 클릭받기 | AI 답변에 근거로 인용되기, 에이전트가 사이트를 쓸 수 있기 |
| 주로 보는 것 | 색인, 속도, 제목·설명, 링크, 구조화 데이터 | 인용하기 좋은 문단, 저자·날짜, AI 크롤러 허용, llms.txt, 마크다운 사본, 브랜드 언급 |
| 잴 수 있는 것 | Search Console 노출·클릭(키 필요) | WebSearch로 몇 개 질의를 던져 보는 대리 점검, Lighthouse Agentic Browsing |
| 도구의 태도 | GEO도 "여전히 SEO"라는 Google 입장을 따르고, 연구 수치는 출처와 날짜 없이 쓰지 말라고 스킬에 적어 둠 | |

## 직접 써 봤어요

이 맥(Apple M5 Pro)에서 Claude Code로 돌렸어요. 순서는 이래요. 설치 스크립트와 훅을 먼저 읽고, 전역 설정을 건드리지 않게 플러그인을 한 세션에만 붙여요. 라이브 Fieldbook을 점검하고, 나온 지적을 하나씩 확인해서 고친 뒤, 같은 조건으로 다시 점검해 앞뒤를 비교했어요.

### 설치 스크립트를 먼저 읽었어요

README가 권하는 설치는 두 가지예요. Claude Code 안에서 플러그인 마켓을 더해 설치하거나, 레포를 받아 `install.sh`를 돌리는 거죠. `install.sh`를 읽어 보니 이 클론을 쓰지 않고 v2.7.1 태그를 새로 받아서, 스킬을 `~/.claude/skills/`에, 에이전트를 `~/.claude/agents/`에 복사해요. 그다음 `claude-seo setup`으로 파이썬 가상 환경과 Chromium을 깔고요. 전역 설정을 바꾸는 셈이라 이번에는 돌리지 않았어요.

대신 Claude Code의 `--plugin-dir`를 썼어요. 이 옵션은 플러그인을 그 세션에만 붙이고 설정 파일은 건드리지 않아요. 파이썬 런타임은 `CLAUDE_SEO_DATA_DIR`로 작업 폴더 안에 만들었어요. `scripts/runtime.py`를 읽어 보면 이 변수가 있으면 가상 환경과 Playwright 브라우저를 모두 그 폴더에 두거든요.

```
export CLAUDE_SEO_DATA_DIR=$PWD/runtime          # 가상 환경과 Chromium을 여기에
repos/claude-seo/scripts/claude-seo setup
repos/claude-seo/scripts/claude-seo doctor

claude -p '/seo audit https://fieldbook-wiki.pages.dev/' \
  --plugin-dir repos/claude-seo --model sonnet \
  --setting-sources project --strict-mcp-config --no-session-persistence \
  --allowedTools "Bash Read Write Edit Glob Grep WebFetch WebSearch Agent Task Skill TodoWrite" \
  --permission-prompts none --output-format stream-json --verbose
```

*실행 결과*

```
Creating isolated Claude SEO environment...
Claude SEO runtime is ready.
…
Runtime: ready
Install mode: override
Python: 3.12
Chromium: ready
```

처음 setup은 6분 19초가 걸렸고, 끝나고 보니 가상 환경 696MB와 Chromium 586MB를 합쳐 1.2GB쯤이 작업 폴더에 생겼어요. 보고서용 matplotlib, weasyprint, Google API 클라이언트까지 한꺼번에 깔기 때문이에요. 런타임은 Python 3.12로 만들었어요(지원 범위는 3.11~3.14). `--setting-sources project`와 `--strict-mcp-config`는 내 다른 플러그인과 MCP 서버가 점검 세션에 섞이지 않게 하려고 붙였고요. 세션을 열어 보니 스킬 29개와 에이전트 20개가 `claude-seo:` 이름으로 그대로 올라와 있었어요.

### hooks는 무엇을 하나

플러그인으로 붙이면 `hooks/hooks.json`의 훅도 같이 켜져요. 도구 호출 전에 도는 PreToolUse 훅과, 파일을 쓴 뒤에 도는 PostToolUse 훅이 있어요. 하는 일은 넷이에요. claude-seo가 키를 보관하는 `~/.config/claude-seo/`와 `.shopify-env`를 모델이 직접 읽거나 쓰지 못하게 막고, `~/.claude/settings.json` 같은 공용 설정을 읽으려 하면 사람에게 한 번 묻게 해요. PostHog MCP는 읽기 쿼리만 통과시키고, DataForSEO MCP는 하루 예산을 넘는 호출을 막아요. 그리고 HTML이나 JSX 파일을 쓰면 그 안의 JSON-LD를 검사해요. 훅이 정말 그렇게 도는지는 가짜 입력을 넣어 직접 확인했어요.

```
echo '{"hook_event_name":"PreToolUse","tool_name":"Read","tool_input":{"file_path":"~/.config/claude-seo/google.json"}}' \
  | node hooks/run-python-hook.js hooks/pretool-guard.py
```

*실행 결과*

```
Blocked by claude-seo PreToolUse guard: Direct Read access to '~/.config/claude-seo/google.json' is blocked: files under ~/.config/claude-seo/ … are isolated credential/config stores. Use the bundled auth status scripts instead of reading secrets into context.
exit 2

$ (같은 훅에 Read ~/.claude/settings.json)
{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"ask", …}}
exit 0
```

이 확인을 하다가 DataForSEO 쪽 훅이 지출 장부 잠금 파일(`~/.config/claude-seo/dataforseo-ledger.lock`, 0바이트)을 만든다는 것도 알게 됐어요. 키를 넣지 않았는데도 폴더가 생겨서, 확인한 뒤 지웠어요. 훅은 모두 `node`로 파이썬을 띄우는 방식이라 Node가 없으면 훅이 돌지 않는다는 점도 README에 적혀 있어요.

### /seo audit 한 번: 58점이 나왔어요

준비가 끝나고 `/seo audit https://fieldbook-wiki.pages.dev/`를 돌렸어요. 프롬프트에는 몇 가지 조건을 붙였어요. 결과는 작업 폴더에만 쓰고, 아무것도 설치하지 않고, 키가 필요한 확장은 쓰지 않고, 폼 제출이나 `/api` 쪽 POST는 하지 말라고요. 메인 세션이 사이트 종류를 "출판(기술 블로그 + 위키)"로 가늠한 뒤 에이전트 11개를 한꺼번에 띄웠고, 끝까지 18분쯤 걸렸어요(13:59:40 시작, 14:17:36 마지막 이벤트).

*[그림] 점검 전 보고서 첫 화면. google\_report.py가 만든 HTML 보고서예요. 위쪽 필터로 심각도별로 거르고, 고친 항목에 체크할 수 있어요.*

종합 점수는 58점이었어요. 카테고리마다 가중치가 있는데, 콘텐츠 품질(23%)과 기술 SEO(22%), 온페이지(20%)가 가장 무겁고, 구조화 데이터·성능·AI 검색 준비도가 10%씩, 이미지가 5%예요. 발견은 모두 50건으로 Critical 0, High 12, Medium 22, Low 14, Info 2건이었고요. 보고서는 "글 자체는 좋은데, 검색엔진과 AI 크롤러가 글을 찾고 설명하는 데 도움을 거의 못 받는다"고 한 줄로 정리했어요. 뼈아프지만 맞는 말이었어요.

| 카테고리 | 가중치 | 점검 전 | 가장 크게 깎인 이유 |
| --- | --- | --- | --- |
| 기술 SEO | 22% | 62 | 글 목록 링크가 자바스크립트로만 생김, sitemap 없음 |
| 콘텐츠 품질 | 23% | 68 | 날짜·저자·소개 페이지가 화면에 없음 |
| 온페이지 | 20% | 48 | 글 159쪽 모두 메타 설명과 OG 태그 없음 |
| 구조화 데이터 | 10% | 15 | JSON-LD가 한 쪽에도 없음 |
| 성능 | 10% | 74 | 웹폰트 3.1~3.9MB, 요약 보기 사진이 한꺼번에 받아짐 |
| AI 검색 준비도 | 10% | 66 | llms.txt의 404 링크, 이름이 다른 제품과 겹침 |
| 이미지 | 5% | 68 | srcset 없음, 번역 글에 한국어 그림 |

흥미로웠던 건 크롤링 방식이에요. 정적 크롤러(`crawl_site.py`)는 링크를 따라 18쪽밖에 못 갔어요. 글 목록 카드가 자바스크립트로 그려지니 정적 HTML에는 글 링크가 없었거든요. 그러자 메인 세션이 목록 페이지에 박혀 있는 글 데이터(`<script id="posts">`)를 찾아내고, 그걸 읽어 167쪽을 모두 받는 스크립트(`raw/fetch_all.py`)를 그 자리에서 써서 돌렸어요. 보고서 첫 화면의 "167 PAGES CRAWLED"는 그렇게 나온 숫자예요. 정해진 절차가 막히면 다른 길을 찾는 모습은 스크립트만으로는 못 하는 부분이더라고요.

*[그림] 카테고리마다 "잘 된 점"을 먼저 적고, 발견마다 근거·수정 방법·노력·확인 방법을 붙여요.*

### 지적을 하나씩 확인했어요

보고서를 그대로 믿고 고치면 안 되니까, High와 Medium 발견을 직접 다시 확인했어요. 확인에는 claude-seo의 결정적 스크립트(토큰 0)와 Lighthouse 13.5.0, 그리고 직접 쓴 Playwright 스크립트를 썼어요. 라이브 사이트를 열 때는 주소에 `?nocount`를 붙이고, Web Analytics 비콘과 `/api/` 요청은 막았어요. 점검하느라 조회수가 오르면 안 되니까요.

가장 먼저 본 건 "글 링크가 자바스크립트로만 생긴다"는 지적이에요. 자바스크립트를 끈 브라우저로 글 목록을 열어 보니 정말 링크가 6개(메뉴와 언어 메뉴)뿐이고, 글 링크는 0개였어요. 사람 눈에는 카드 117장이 잘 보이는데, 렌더링을 하지 않는 크롤러에게 이 페이지는 빈 목록이었던 거죠.

| 발견 | 판정 | 확인한 방법 |
| --- | --- | --- |
| 글 목록 링크가 JS로만 생김 | 맞음 | JS 끈 브라우저로 /site/: 링크 6개, 글 링크 0개 |
| sitemap 없음, robots.txt에 Sitemap 줄 없음 | 맞음 | sitemap\_discovery.py: 후보 4곳 모두 404 |
| 메타 설명·OG·JSON-LD 없음 | 맞음 | page\_checks.py로 글 3개 언어, 직접 grep |
| llms.txt가 404 페이지를 가리킴 | 맞음 | 나눠 둔 원문(`oss-tier-list-2.md`)의 사람용 링크가 없는 페이지 |
| 연결 페이지 숫자가 낡음(101편) | 맞음 | 목록은 117편. 화면 글자라 이번엔 손대지 않음 |
| 떠 있는 버튼 두 개에 이름 없음 | 맞음 | Lighthouse 접근성 89점의 원인 중 하나 |
| 요약 보기 사진이 스크롤 전에 다 받아짐 | 맞음 | 같은 글에서 첫 화면 요청 12장 재현 |
| 내부 링크가 .html로 끝나 308을 거침 | 맞음 | curl -I로 308 확인. 주소 규칙이라 이번엔 그대로 |
| 한국어 제목이 너무 짧음 | 빗나감 | 28자 한국어 제목에 라틴 문자 기준(30~60자)을 적용 |
| HSTS 헤더 없음 | 과함 | .dev 최상위 도메인은 브라우저에 HTTPS 전용으로 미리 들어가 있음 |
| 점검이 조회수를 올렸을 수 있음 | 빗나감 | claude-seo 렌더러 UA에 `ClaudeSEO`가 있어 조회수 API가 이미 거름 |

빗나간 것들도 들여다보면 재미있어요. "한국어 제목이 너무 짧다"는 결정적 스크립트 `page_checks.py`가 낸 거예요. 기준이 30~60자인데, 한국어 28자는 영어로 치면 훨씬 긴 제목이거든요. 다행히 최종 보고서에는 이 지적이 빠져 있었어요. 에이전트가 "CJK 제목의 too short 판정은 무시했다"고 따로 적어 뒀더라고요. HSTS도 비슷해요. `transport_check.py`는 hsts-missing을 내지만, 보고서에서는 ".dev는 브라우저에 미리 들어가 있어 영향이 작다"며 Low로 내렸어요. 스크립트가 넓게 잡고 에이전트가 걸러내는 구조가 실제로 돌아가는 걸 본 셈이에요.

반대로 에이전트가 과하게 걱정한 것도 있어요. 보고서는 "초기 브라우저 렌더 8번쯤이 `/api/views`를 막지 못했으니 조회수에 섞였을 수 있다"고 경고했어요. 그런데 Fieldbook 조회수 API는 사람이 아닌 방문을 사용자 에이전트(UA)로 걸러요. claude-seo 렌더러의 UA 끝에는 `ClaudeSEO/2.0`이 붙어 있어서, 확인해 보니 그 규칙에 걸려 숫자가 오르지 않았어요. 다만 렌더러가 Cloudflare Web Analytics 비콘까지 막지는 않으니, 그쪽 통계에는 들어갔을 수 있어요. 점검하는 쪽에서 비콘을 막으려면 도구를 고쳐야 해서, 이번에는 막지 못했다고 적어 둬요.

요약 보기 사진 문제는 원인까지 정확했어요. 보고서는 "`views.js`가 전체 글의 `<img>`를 `cloneNode(true)`로 복제하는데, 복제 순간 src가 이미 들어 있어서 `loading=lazy`가 먹기 전에 받기 시작한다"고 했어요. 같은 Chromium에서 재현까지 해 봤다고 적어 뒀고요. 로컬에서 티어 리스트 글을 열어 스크롤 없이 요청을 세 보니, 요약에 들어간 사진 12장이 첫 화면에서 모두 받아지고 있었어요.

### AI 검색 준비도는 무엇을 봤나

GEO라는 말이 막연해서, geo와 agentic 에이전트가 실제로 무엇을 확인했는지 보고서를 따라가 봤어요. 먼저 AI 크롤러가 막히지 않았는지 봐요. GPTBot, ClaudeBot, PerplexityBot 같은 사용자 에이전트 15개로 robots.txt, 목록, 글 하나, llms.txt, 위키 안내 파일을 받아서 모두 200이고 크기가 같은지 비교했어요. 다만 이건 이름만 바꿔 본 시험이라, 진짜 봇의 IP에서 오는 요청을 확인한 건 아니라고 스스로 적어 뒀어요.

다음은 인용하기 좋은 글인지예요. 본문과 요약이 서버에서 그려지는지, 버전·실행 횟수·한계처럼 직접 잰 근거가 있는지, "직접 실행하지 않음" 같은 표시가 있는지를 봤어요. Fieldbook은 여기서 점수를 꽤 받았어요. 한국어 글 117편 중 116편에 표가 있고, 같은 사이트 안 링크 294개가 모두 200이었거든요. 반대로 제목이 질문 형태인 곳은 한국어 소제목 2,522개 중 12개뿐이라, 실제 질문에 답하는 글이면 그 소제목을 질문으로 쓰고 첫 문장에서 답하라고 했어요. 그러면서도 "AI용으로 잘게 쪼개 다시 쓰지는 말라"고 덧붙인 게 이 도구다웠어요.

llms.txt는 Lighthouse의 규칙을 옮겨 와서 검사해요. 형식은 통과했지만 크기가 176,900바이트라 검토 기준 100KB를 넘는다는 낮은 단계 지적이 나왔고, 앞에서 본 404 링크도 여기서 잡혔어요. 웹 검색 대리 점검은 브랜드 질의 2개, 분류 질의 2개, 사용 사례 질의 2개를 던져 Fieldbook이 나오는지 봐요. 결과는 0번이었고, "Fieldbook"을 검색하면 건설·농업용 다른 제품들이 나왔어요. 그래서 목록 제목에 "Fieldbook" 하나만 두지 말고 무엇을 다루는 곳인지 한마디를 붙이라고 했어요. 깃허브 프로필에 사이트 주소가 없다는 것, MCP 레지스트리에 등록이 안 돼 있다는 것까지 사이트 밖 신호도 함께 봤어요.

보고서와 함께 나오는 `ACTION-PLAN.md`는 이 지적들을 "첫 주에 할 것"과 "2~8주에 할 것"으로 나누고, 항목마다 확인 방법과 먼저 움직일 지표를 붙여요. 맨 끝에는 30일 뒤(2027-01-07) 다시 던질 질의 6개와 통과 기준이 있어요. 목록 HTML에 글 링크가 117개 이상, sitemap이 200, Search Console에 색인된 글과 0보다 큰 노출, 구조화 데이터 테스트 통과 같은 것들이에요. "색인은 됐는데 노출이 계속 0에 가까우면 발견이 문제가 아니었던 것이니 허브와 제목, 링크로 옮겨 가라"는 마지막 문장은 꽤 쓸 만한 조언이었어요.

### 화면과 주소는 그대로 두고 고쳤어요

고칠 때는 선을 하나 그었어요. 화면에 보이는 것과 주소(URL)는 바꾸지 않는 거예요. 제목을 검색어에 맞게 고치거나, 날짜와 저자를 화면에 보이거나, 루트 주소 구조를 바꾸는 건 사이트를 운영하는 사람이 정할 일이라 따로 목록으로 남겼어요. 그 안에서 할 수 있는 건 모두 빌드 도구에 넣었어요. 손으로 HTML을 고치면 다음 글부터 다시 빠지니까요.

중심은 새로 만든 `tools/seo.py`예요. 글 페이지를 만들 때 이미 있는 정보(제목, 부제, 태그, 깃허브 주소, 썸네일, 번역 여부)로 메타 설명, Open Graph, Twitter 카드, JSON-LD를 만들어 `<head>`에 넣어요. 새 정보를 지어내지 않고 화면에 이미 있는 것만 옮기는 게 원칙이에요. 그래서 `datePublished`는 파일 이름의 날짜, `dateModified`는 그 글의 원문·요약·번역 파일이 마지막으로 커밋된 날짜로 잡았어요.

```
{
  "@type": "BlogPosting",
  "@id": "https://fieldbook-wiki.pages.dev/site/2026-12-04-agent-browser#article",
  "headline": "agent-browser로 에이전트에게 QA 맡기기",
  "description": "Vercel Labs에서 내놓은 에이전트용 브라우저 CLI예요. …",
  "inLanguage": "ko",
  "datePublished": "2026-12-04",
  "dateModified": "2026-12-05",
  "author": { "@type": "Person", "@id": "https://fieldbook-wiki.pages.dev/#east", "name": "East" },
  "license": "https://creativecommons.org/licenses/by/4.0/",
  "about": { "@type": "SoftwareSourceCode", "codeRepository": "https://github.com/vercel-labs/agent-browser" },
  "workTranslation": [ { "@id": "…/en/site/2026-12-04-agent-browser#article", "inLanguage": "en" }, … ]
}
```

lastmod 날짜는 조금 고민했어요. 보고서가 "파일 수정 시각이나 일괄 커밋 날짜로 lastmod를 넣지 말라"고 짚었거든요. Fieldbook은 빌드할 때마다 모든 HTML을 다시 쓰고, 번역을 넣을 때도 수십 쪽이 한꺼번에 커밋돼요. HTML 커밋 날짜를 쓰면 모든 글이 오늘 고친 글이 돼 버려요. 그래서 HTML 대신 사람이 실제로 고치는 원천 파일(`wiki/sources/`의 원문, `summaries/`의 요약, `i18n/<언어>/`의 번역)의 커밋 날짜를 `git log` 한 번으로 모아서 썼어요.

sitemap.xml도 같은 빌드에서 만들어요. 글마다 네 언어 주소를 `xhtml:link hreflang`으로 묶고, 번역이 없는 글은 한국어 주소만 넣어요. robots.txt는 저장소에 처음으로 직접 두었어요. 전에는 Cloudflare가 붙여 주는 주석만 있었는데, 이제 검색과 AI 답변 인용은 허용하고 `/api/`는 막고 sitemap 위치를 알려요. AI 학습 허용 여부(`ai-train`)는 일부러 비워 뒀어요. 그건 글쓴이가 정할 일이니까요.

*실행 결과*

```
User-agent: *
Content-Signal: search=yes, ai-input=yes
Allow: /
Disallow: /api/

Sitemap: https://fieldbook-wiki.pages.dev/sitemap.xml
```

공유 미리보기용 그림도 하나 만들었어요. 글은 목록 카드에 쓰던 썸네일(800×450)을 그대로 `og:image`로 쓰고, 썸네일이 없는 목록·연결 페이지에는 아래 그림을 써요. 메신저나 SNS에 주소를 붙이면 이제 제목, 설명과 함께 이 그림이 떠요.

*[그림] 목록·연결 페이지의 기본 공유 이미지(1200×630). 사이트 로고와 같은 색으로 만들었어요.*

제일 효과가 클 거라고 본 건 글 목록이에요. `build_index.py`가 빌드할 때 카드 117장을 정적 HTML로 미리 그려 넣게 했어요. 자바스크립트가 그리던 카드와 똑같은 마크업이라 화면은 바뀌지 않아요. 로컬에서 자바스크립트를 켰을 때와 껐을 때 목록 영역 HTML을 비교해 보니 둘 다 100,473바이트, 카드 117장으로 같았어요. 검색과 필터는 그대로 자바스크립트가 맡고요.

나머지는 작은 것들이에요. llms.txt에서는 나눠 둔 원문이 없는 페이지를 가리키던 링크를 원래 글로 돌렸고, 사람용 페이지 링크에서 `.html`을 뺐어요. `_headers`에는 위키 마크다운 사본과 README에 `X-Robots-Tag: noindex`를 넣었어요. 에이전트는 계속 읽을 수 있지만, 검색 결과에 글 대신 마크다운 파일이 뜨지는 않게요. 한국어 글에는 `<link rel="alternate" type="text/markdown">`로 그 사본을 알려 줬어요. 떠 있는 버튼 두 개에는 언어별 `aria-label`을 달았어요. IndexNow 키 파일과 보내는 스크립트(`tools/indexnow.py`)도 만들었지만, 밖으로 나가는 요청이라 실제로 보내지는 않았어요.

요약 보기 사진은 복제를 그만두고 새 `<img>`를 만들게 바꿨어요. `loading`을 먼저 넣고 src를 마지막에 넣는 게 핵심이에요.

```
// 전: 복제 순간 src가 이미 있어서 lazy가 먹기 전에 받기 시작
const img = src.querySelector("img").cloneNode(true);
if (i === 0) img.removeAttribute("loading"); else img.loading = "lazy";

// 후: 새 img에 loading 먼저, src는 마지막
const orig = src.querySelector("img"), img = document.createElement("img");
if (i > 0) img.loading = "lazy";
for (const a of orig.attributes) if (!["src", "srcset", "loading"].includes(a.name)) img.setAttribute(a.name, a.value);
img.src = orig.getAttribute("src");
```

*실행 결과*

```
티어 리스트 글, 1440×900, 스크롤 없이
고치기 전  {"img_requests": 12, "summary_imgs": 12}
고친 뒤    {"img_requests": 3,  "summary_imgs": 12}
끝까지 스크롤 {"n": 12, "loaded": 12}
```

고친 것들은 빌드 도구에 들어가 있어서 다음 글부터는 저절로 붙어요. 번역 작업과도 부딪치지 않게 했어요. 새 태그는 모두 번역 도구가 번역 조각을 나누기 전에 걷어 내는 블록 안에 들어가서, 번역할 문장이 늘지 않아요. 고친 뒤 번역 상태를 다시 보니 "낡은 페이지"는 0개였어요.

### 다시 점검: 58점이 80점이 됐어요

고친 것을 공개하고 배포가 끝난 뒤, 같은 명령을 같은 조건으로 한 번 더 돌렸어요. 결정적 스크립트와 Lighthouse도 같은 주소에 다시 돌렸고요. 먼저 가장 궁금했던 글 목록부터 봤어요. 자바스크립트를 끈 브라우저로 열어 보니 글 링크가 0개에서 118개(그사이 새 글이 하나 늘었어요)가 됐어요. 영어 목록도 똑같이 118개였고요.

*[그림] 자바스크립트를 끈 브라우저로 연 라이브 글 목록. 왼쪽이 고치기 전(글 링크 0개), 오른쪽이 고친 뒤(118개)예요.*

크롤러 결과도 확 달라졌어요. 같은 `crawl_site.py`가 전에는 링크를 따라 16쪽(글 2편)까지만 갔는데, 이번에는 441쪽을 돌았고 그 안에 한국어 글 118편과 번역 글 63쪽이 모두 들어 있었어요. 441쪽 가운데 192쪽은 `.html`로 끝나는 주소였어요. 내부 링크가 아직 `.html`을 쓰고 있어서, 같은 글을 두 주소로 한 번씩 센 거죠. 이건 주소 규칙을 바꾸는 일이라 이번에는 남겨 뒀어요.

*[그림] 고친 뒤 보고서 첫 화면. 발견이 50건에서 26건으로, High가 12건에서 7건으로 줄었어요.*

*[그림] 점검 전후 비교. 위는 claude-seo의 종합·카테고리 점수, 아래는 Lighthouse 13.5.0 모바일 점수와 정적 크롤링 결과예요.*

| 항목 | 전 | 후 | 무엇이 바뀌었나 |
| --- | --- | --- | --- |
| claude-seo 종합 점수 | 58 | 80 | 발견 50건 → 26건, High 12건 → 7건 |
| 구조화 데이터 | 15 | 88 | 글마다 BlogPosting·BreadcrumbList, 목록에 WebSite |
| 온페이지 | 48 | 84 | 메타 설명·OG·Twitter 카드 |
| 기술 SEO | 62 | 86 | sitemap, robots, 정적 목록 카드 |
| 이미지 | 68 | 86 | 요약 보기 지연 로딩 |
| 성능 / 콘텐츠 / AI 검색 | 74 / 68 / 66 | 78 / 73 / 69 | 남은 것은 폰트, 화면의 날짜·저자, 검색 등록 |
| Lighthouse SEO(글, 모바일) | 92 | 100 | meta-description 실패가 사라짐 |
| Lighthouse 에이전트 브라우징(글, 모바일) | 67 | 100 | 떠 있는 버튼에 이름이 생겨 접근성 트리 통과 |
| Lighthouse 에이전트 브라우징(영어 글, 모바일) | 46 | 79 | 레이아웃 이동(CLS 0.317)은 그대로 |
| Lighthouse 접근성(글, 모바일) | 89 | 94 | 남은 것: 회색 글자 대비, main 랜드마크 |
| JS 끈 목록의 글 링크 | 0 | 118 | 카드를 빌드 때 미리 그림 |
| 정적 크롤링으로 닿은 글 | 2편 | 181쪽(한국어 118 + 번역 63) | sitemap과 정적 카드 |
| 요약 보기 첫 화면 사진 요청(티어 리스트) | 12장 | 3장 | views.js가 loading을 먼저 넣음 |

가장 크게 오른 건 구조화 데이터(15 → 88), 온페이지(48 → 84), 기술 SEO(62 → 86)예요. 이번에 고친 것들이 바로 그 카테고리에 있었으니 당연한 결과죠. 콘텐츠(68 → 73)와 AI 검색 준비도(66 → 69)는 조금만 올랐어요. 남은 High 지적을 보면 이유가 보여요. 웹 검색 대리 질의 6개에서 한 번도 안 나옴, 화면에 저자·날짜·소개 페이지 없음, 영어 글 모바일 레이아웃 이동, 웹폰트 3MB대, `.html` 내부 링크, 연결 페이지의 낡은 글 수, 티어 리스트가 직접 돌려 보지 않은 도구까지 S급으로 부른다는 지적이에요. 모두 화면이나 주소를 바꾸거나, 검색 등록처럼 운영하는 사람이 정할 일이라 이번에는 손대지 않았어요.

두 번째 점검도 조회수 경고를 했어요. 이번에는 "20번 넘게 POST가 갔을 것"이라고요. 에이전트들이 쓴 임시 스크립트를 열어 보니 사용자 에이전트를 따로 정하지 않아서, Playwright 기본값(`HeadlessChrome`)이 그대로 쓰였어요. 이것도 조회수 API의 봇 규칙에 걸리는 이름이라 조회수 숫자는 오르지 않았을 거예요. Web Analytics 비콘 쪽은 여전히 모르고요. 이 임시 스크립트들은 작업 폴더가 아니라 Claude Code 세션의 임시 폴더(42MB)에 쌓여 있었어요.

### 시간과 토큰은 얼마나 들었나

전체 점검 한 번은 생각보다 무거웠어요. 점검 전 실행을 기준으로 보면 벽시계 18분, 에이전트들의 API 시간을 다 더하면 25분 44초였어요. 에이전트 11개가 동시에 돌았기 때문이죠. 토큰은 거의 다 Sonnet 5.5에서 나왔어요. 출력 199,923토큰, 캐시 읽기 785만 토큰, 캐시 쓰기 85만 토큰이에요. WebSearch 28번은 Claude Code가 Haiku 5.5로 처리해서 입력 41만 토큰이 따로 붙었고요. Claude Code가 결과에 적어 준 정가 기준 비용은 5.45달러(Sonnet 5.11, Haiku 0.34)였어요. 구독 요금제로 돌리면 이 돈이 나가는 대신 사용 한도가 그만큼 줄어요.

고친 뒤 실행은 오히려 더 들었어요. 26분 반, 정가 6.46달러였죠. 고칠 게 줄었는데도 그런 건, 이제 크롤러가 441쪽을 다 찾아서 에이전트들이 볼 페이지가 훨씬 많아졌기 때문으로 보여요(추정). 그사이 번역 작업이 새 번역을 공개해서 sitemap이 189줄에서 207줄로 늘었는데, 보고서는 그것도 알아채고 "점검 중에 다시 배포됐다"고 적어 뒀어요.

|  | 점검 전 | 점검 후 |
| --- | --- | --- |
| 걸린 시간(벽시계) | 약 18분 | 약 26분 30초 |
| API 시간 합계(에이전트 동시 실행) | 25분 44초 | 31분 41초 |
| Sonnet 5.5 출력 토큰 | 199,923 | 254,414 |
| Sonnet 5.5 캐시 읽기 / 쓰기 | 785만 / 85만 | 835만 / 104만 |
| Haiku 5.5(WebSearch) 입력 | 413,854 (검색 28번) | 427,535 (검색 27번) |
| 정가 기준 비용 | 5.45달러 | 6.46달러 |

반대로 결정적 스크립트는 토큰이 하나도 들지 않아요. robots·llms.txt 점검, sitemap 찾기, 페이지 47가지 점검 여섯 쪽, 전송 점검을 합쳐 20초 안에 끝났고, 크롤링 500쪽 한도까지 도는 데 3분쯤 걸렸어요. 고친 뒤 확인하는 일은 대부분 이쪽으로 충분했어요. 전체 점검은 처음 한 번과 큰 수정 뒤 한 번 정도가 맞아 보여요.

### 키 없이 되는 것과 안 되는 것

이번에는 API 키를 하나도 넣지 않았어요. 그래도 크롤링, 페이지 점검, 구조화 데이터, sitemap, robots와 llms.txt, Playwright로 재는 실험실 성능, 화면 캡처, WebSearch로 던져 보는 AI 검색 대리 점검, HTML·XLSX 보고서까지는 다 됐어요. 기본 점검의 대부분은 키 없이 돌아가는 셈이에요.

안 된 것도 분명했어요. Search Console, GA4, CrUX 실사용 속도, Moz, Bing 웹마스터, DataForSEO는 계정이나 키가 있어야 해서 노출 수, 순위, 검색량, 도메인 권위 같은 숫자는 하나도 없어요. PageSpeed Insights는 키 없이 부르다 HTTP 429로 막혔어요. 백링크용 Common Crawl 링크 그래프 조회는 11분쯤 돌다가 결과 없이 멈췄고요. PDF 보고서는 weasyprint가 쓰는 시스템 라이브러리(Pango)가 없어서 만들어지지 않았어요. 확장 11개 가운데 Unlighthouse는 키가 필요 없지만, 설치 스크립트가 `~/.claude/skills/`에 복사하는 방식이라 이번에는 쓰지 않았어요.

그래서 이 점수는 "검색엔진이 매긴 점수"가 아니에요. 보고서에도 "이 점검의 판단 점수이지 검색엔진 지표가 아니다"라고 적혀 있어요. 실제로 검색에 잘 잡히는지는 Search Console 같은 곳에 사이트를 등록하고 몇 주 지나야 알 수 있어요. AI 검색 대리 점검의 질의 6개에서 Fieldbook이 한 번도 나오지 않은 것도, 사이트가 일주일밖에 안 됐고 미국 기준 검색이라 큰 의미를 두기 어려워요.

## 써 보니

### 좋았던 점

- 발견마다 근거, 고치는 방법, 노력, 확인 방법이 붙어 있어요. "이렇게 고치면 이 명령으로 확인하라"까지 적혀 있어서 고친 뒤 검증하기가 쉬웠어요.
- 스크립트가 넓게 잡고 에이전트가 거르는 구조가 실제로 돌아가요. CJK 제목 길이나 .dev의 HSTS처럼 스크립트가 낸 오탐을 최종 보고서에서 스스로 내리거나 뺐어요.
- Google 입장을 기준으로 삼아요. FAQ·HowTo 마크업처럼 이미 끝난 기능은 넣지 말라고 하고, 평점처럼 없는 값을 지어내야 하는 마크업도 말려요. GEO도 "여전히 SEO"라고 선을 그어요.
- 바로 붙일 수 있는 수정 파일(`fixes/`)이 나와요. sitemap 167줄, BlogPosting 틀, 제목·설명 후보 CSV가 들어 있어서 우리 빌드 도구를 만들 때 대조용으로 썼어요.
- 요약 보기 사진처럼 원인까지 짚은 발견은 그대로 고치면 됐어요. 사람이 쓴 코드 리뷰보다 나은 것도 있었어요.

### 아쉬웠던 점

- 무거워요. 한 번에 18분, 정가로 5달러가 넘고, 런타임만 1.2GB예요. 작은 수정마다 돌릴 도구는 아니에요.
- 키가 없으면 실제 검색 데이터가 하나도 없어요. 키워드 표의 난이도는 "검색 결과를 보고 추정"이고, 순위는 미국 기준 WebSearch 관찰이에요.
- 경고가 과할 때가 있어요. 조회수 걱정은 이 사이트에는 해당하지 않았고, 대신 정말 막아야 할 Web Analytics 비콘은 도구 쪽에서 막을 방법이 없었어요.
- 보고서 끝에 만든 사람의 커뮤니티 홍보 문구가 붙어 나와요. 보고서를 남에게 넘길 거라면 지워야 해요.

> **주의: 점검 폴더는 저장소 밖에 두세요**
>
> 에이전트는 Read·Glob 권한으로 작업 폴더 근처 파일도 읽어요. 이번에는 점검 폴더가 사이트 저장소 안(작업 기록 폴더)에 있었는데, 보고서에 "아직 커밋하지 않은 로컬 글 하나가 라이브에서 404"라는 내용이 들어 있었어요. 라이브 사이트만 보게 하려면 빈 폴더에서 돌리는 게 맞아요. 또 설치 스크립트(`install.sh`)는 스킬과 에이전트를 `~/.claude/`에 복사하니, 한 번 써 보는 거라면 `--plugin-dir`로 붙이는 편이 깔끔해요.

## 어디에 써먹을 수 있을까

### 새로 연 블로그나 문서 사이트의 첫 점검

이번에 실제로 한 일이에요. sitemap, 메타 설명, 구조화 데이터, JS로만 그려지는 목록처럼 처음에 빠뜨리기 쉬운 것을 한 번에 훑어 줘요. 고칠 순서와 확인 명령까지 나와서, 고친 뒤 같은 명령으로 전후를 비교하면 돼요.

### 정적 사이트 빌드 도구에 SEO 단계 넣기

이것도 해 봤어요. 보고서의 `fixes/`를 그대로 붙이지 않고, 빌드 도구가 매번 만들도록 옮기는 데 기준으로 썼어요. 다음 글부터는 사람이 신경 쓰지 않아도 태그와 sitemap이 붙어요.

### 배포 전 회귀 확인은 결정적 스크립트만

일부만 해 봤어요. `page_checks.py`, `sitemap_discovery.py`, `agentic_check.py`는 토큰 없이 몇 초 만에 끝나서 배포 뒤 확인용으로 좋아요. CI에 넣는 건 아이디어 단계예요.

### AI 검색과 에이전트 준비도 점검

해 봤어요. robots의 AI 크롤러 허용, llms.txt 링크, 마크다운 사본, Lighthouse 에이전트 브라우징 점수를 한 번에 봐요. 특히 llms.txt가 가리키는 404 링크는 직접 찾기 어려운 종류였어요.

### 키를 넣어 실제 검색 데이터와 함께 보기

아이디어예요. Search Console이나 DataForSEO를 붙이면 노출·순위·검색량이 들어와 키워드 표가 추정이 아니라 측정이 돼요. 다만 DataForSEO는 쓰는 만큼 돈이 나가서, 훅의 하루 예산 장치를 먼저 확인하는 게 좋겠어요.

## 마치며

claude-seo는 SEO를 잘 모르는 개발자가 "무엇이 빠졌는지"를 근거와 함께 알게 해 주는 도구예요. Fieldbook은 글은 쌓였는데 검색엔진에게 길을 하나도 안 알려 주고 있었어요. 점검 한 번으로 그걸 알게 됐고, 화면과 주소를 건드리지 않는 범위에서 빌드 도구를 고쳐 58점을 80점으로 올렸어요. 무겁고, 키 없이는 실제 검색 데이터가 없고, 경고 몇 개는 걸러 들어야 해요. 그래도 처음 한 번은 꼭 돌려 볼 만했어요. 써 보려면 설치 스크립트 대신 플러그인 폴더로 붙여서 빈 폴더에서 시작하면 돼요.

```
git clone https://github.com/AgriciDaniel/claude-seo
export CLAUDE_SEO_DATA_DIR=$PWD/seo-runtime
claude-seo/scripts/claude-seo setup
mkdir audit && cd audit
claude --plugin-dir ../claude-seo
# 세션 안에서: /seo audit https://내-사이트/
```

## 부록: 실행 환경과 기록

|  |  |
| --- | --- |
| 환경 | macOS, Apple M5 Pro 48GB, Claude Code 2.1.339, 런타임 Python 3.12.13(uv), Node 22, Lighthouse 13.5.0 |
| 설치·첫 실행까지 | 런타임 setup 6분 19초(첫 실행), Python 3.12로 다시 만들 때 31.9초, 전체 점검 약 18분 |
| 라이선스 · 스타 | MIT · ★ 35,094 (2026-12-08) |
| 클론 위치 | `~/Desktop/Dev/OSS/repos/claude-seo` (15MB), 런타임 `work/claude-seo/runtime` (1.2GB: 가상 환경 696MB, Chromium 586MB) |
| 폴더 밖에 남은 것 | `~/.config/claude-seo/dataforseo-ledger.lock`(0바이트, 훅 확인 때 생김)과 `~/.claude/plugins/data/claude-seo-inline/`(빈 폴더, `--plugin-dir` 세션이 만듦). 둘 다 확인 뒤 지웠어요. Lighthouse는 npx 캐시에 남아요. |

```
export CLAUDE_SEO_DATA_DIR=work/claude-seo/runtime
repos/claude-seo/scripts/claude-seo setup && repos/claude-seo/scripts/claude-seo doctor
# 훅 확인: 가짜 PreToolUse 입력을 run-python-hook.js로
# 점검 전: 결정적 스크립트(run_det.sh), Lighthouse(run_lh.sh), JS 끈 목록(livecheck.py), /seo audit
claude -p '/seo audit https://fieldbook-wiki.pages.dev/ …' --plugin-dir repos/claude-seo --model sonnet \
  --setting-sources project --strict-mcp-config --no-session-persistence --output-format stream-json
# 고친 것: tools/seo.py(새), i18n.py·build_index.py·build_llms.py, robots.txt, _headers, views.js, finder.js, ask.js
python3 -I tools/build_index.py && python3 -I tools/build_llms.py
# 배포 뒤 같은 순서로 다시 점검
```
