# Fieldbook

직접 써 보고 정리하는 AI·FE 개발 도구 노트예요. 오픈소스 레포, MCP 서버, 에이전트 스킬, 프로토콜, 개념(예: Code Mode), 아키텍처를 다뤄요. 같은 내용을 두 가지 형태로 둬요.

- 사람이 읽는 글: `site/` (블로그 형식 HTML, 라이트 테마) → https://fieldbook-wiki.pages.dev/
- LLM이 읽는 지식 위키: `wiki/` ([knowledge-wiki](https://github.com/anthropics/claude-quickstarts/tree/main/managed-agents/knowledge-wiki)의 Agent Knowledge format) → https://fieldbook-wiki.pages.dev/llms.txt

## 에이전트에 붙이기

클라이언트별 연결법과 도구 소개, 바로 불러 보기는 사이트의 [MCP 연결](https://fieldbook-wiki.pages.dev/site/connect) 페이지에 있어요. 써 보고 정리했으면 하는 도구는 사이트 상단의 "주제 요청"으로 보내 주세요(계정 불필요, 비공개 저장).

Claude Code 플러그인(스킬 + MCP 서버를 한 번에, Claude Code 2.1.275 이상):

```
/plugin install fieldbook --marketplace East-KR/fieldbook
```

또는 마켓을 먼저 등록해서:

```
/plugin marketplace add East-KR/fieldbook
/plugin install fieldbook@fieldbook
```

스킬만 (Claude Code, Cursor, Codex 등 Agent Skills를 읽는 에이전트):

```
npx skills add East-KR/fieldbook --skill fieldbook
```

MCP만 (Fieldbook 전용 서버, 사이트와 같은 Cloudflare Pages의 `/mcp`. 가입·키 불필요):

```
claude mcp add --transport http fieldbook https://fieldbook-wiki.pages.dev/mcp
```

다른 MCP 클라이언트는 `https://fieldbook-wiki.pages.dev/mcp`을 원격(HTTP) 서버로 추가하면 돼요. 도구는 `recommend`(목표에 맞는 후보와 주의점·비용), `search`, `show`, `cautions`, `list` 다섯 개예요. 서버 코드와 배포 방법은 `mcp/README.md`에 있어요.

파일을 직접 열어 보는 범용 서버가 필요하면 [GitMCP](https://github.com/idosal/git-mcp)의 `https://gitmcp.io/East-KR/fieldbook`도 쓸 수 있어요. 웹을 읽을 수 있는 LLM이라면 `llms.txt`부터 읽게 해도 돼요.

## 폴더

```
README.md          이 파일
LICENSE            CC BY 4.0
index.html         사이트 시작 페이지 (site/로 이동). 사이트는 Cloudflare Pages(https://fieldbook-wiki.pages.dev/)가 이 저장소를 그대로 배포해요
functions/mcp.js   Cloudflare Pages Function: 같은 사이트의 /mcp에서 MCP 서버를 돌려요(mcp/core.js 사용)
functions/api/     주제 요청 받기(/api/request): Turnstile 확인 뒤 Cloudflare KV에 저장
                   글 조회수·방문자수(/api/views): Cloudflare D1 fieldbook-views, 쿠키·IP 저장 없음, site/assets/counter.js가 부름
migrations/        D1 표 구조(0001_views.sql)
wrangler.toml      Cloudflare Pages 설정(KV·D1 바인딩). 비밀값은 대시보드에만
site/connect.html  MCP 연결 안내 페이지, site/assets/request.js는 메뉴·주제 요청 팝업
_headers           Cloudflare Pages 응답 헤더(.md는 text/markdown, site/img/와 CSS·JS 버전 이름 파일은 1년 immutable 캐시)
plugins/fieldbook  Claude Code 플러그인: 스킬(skills/fieldbook) + MCP(.mcp.json)
mcp/               Fieldbook 전용 MCP 서버 코어(의존성 없는 JS, Pages Function·Workers·Vercel·stdio 어댑터). 인덱스는 tools/build_mcp_index.py
.claude-plugin/    플러그인 마켓 정보
llms.txt           LLM 입구. 위키의 노드와 글 목록 (tools/build_llms.py가 생성)
sitemap.xml        모든 언어 페이지와 hreflang·lastmod (tools/build_index.py → i18n.py build → tools/seo.py가 생성)
robots.txt         검색엔진·AI 검색 허용, AI 학습은 금지(Content-Signal search=yes, ai-input=yes, ai-train=no), /api/ 제외, Sitemap 줄
<키>.txt           IndexNow 키 파일(tools/indexnow.py용). 보내지 않기로 했어요(2026-12-08), 새 글 절차에도 없어요
404.html           없는 주소 안내(한국어). en/ja/zh 아래에도 같은 이름으로 하나씩, 글자는 HTML에 바로 (tools/i18n.py build가 생성)
llms-full.txt      위키 전체를 한 파일로 (생성)
site/              사람용 글. index.html이 목록(검색, 태그 필터)
site/assets/       공통 CSS·JS. <이름>.<해시 10자>.css|js는 빌드가 만든 버전 이름 사본(tools/assets.py), 고칠 때는 원래 이름 파일을
site/img/<글>/      글 그림과 목록 썸네일 파일. 이름은 내용 해시(<해시 16자>.webp|png|jpg|svg, 썸네일은 t1-<해시>.webp)
wiki/              LLM용 위키
  SKILL.md         위키를 읽는 법. 에이전트는 여기서 시작
  _index.md        Where to start 지도와 노드 목록 (프로토콜·개념 노드 목록은 _index-2.md로 나눔)
  _schema.md       구조와 작성 규칙 (쓰는 에이전트가 먼저 읽음)
  cautions.md      실행하며 찾은 보안·개인정보·디스크 주의점
  entities/        도구·프로토콜·개념 노드. 사실마다 [source | as-of]
  relations/       원문별 관계
  metrics/         원문별 측정값
  open_questions/  원문별 확인 못 한 것
  sources/         원문 글을 마크다운으로 옮긴 것 (근거)
work/<이름>/       분석 작업 기록: logs/, shots/, 예제 프로젝트, 글 초안
repos/<이름>/      분석하려고 받은 클론
tools/             빌드와 검색 스크립트 (목록 필터 카테고리는 tools/categories.json)
```

## LLM에서 쓰기

에이전트에게 이 폴더를 열어 주고 `wiki/SKILL.md`부터 읽게 하면 돼요. 셸이 있으면 검색 도구를 쓰는 게 빨라요.

```bash
python3 tools/wiki.py search "MCP 텔레메트리"    # 노드와 사실 줄을 path:line으로
python3 tools/wiki.py show qmd                   # 노드의 Current picture
python3 tools/wiki.py show qmd --section "How to run"
python3 tools/wiki.py list --type mcp-server
python3 tools/wiki.py links mcp                  # 나가는 링크와 역링크
python3 tools/wiki.py check                      # 형식 검사
```

## 글 하나를 더할 때

1. 분석하고 `site/<YYYY-MM-DD>-<이름>.html`에 글을 써요 (`tools/template.html`, 캡처는 `tools/capture.py`, 그림 넣기는 `tools/embed.py`: 그림을 HTML 안에 넣지 않고 `site/img/<글>/`에 WebP 등 파일로 빼서 경로로 걸어요).
   - 제목 아래 부제(`p.sub`)와 요약 맨 위 한 줄(`p.fs-one`, `summaries/<글>.json`의 `oneliner`)에는 그 도구(또는 글의 주제)가 무엇이고 무엇을 하는지만 1~2문장으로 적어요. 버전·커밋·스타 수·라이선스·실행 환경·테스트 개수·검증 항목 나열은 byline과 본문에 두고요. `tools/summary.py`의 `check`·`render`가 어긋난 곳을 `?`로 알려 줘요.
2. `uv run --with markdownify python -I tools/html2md.py site/<글>.html` 로 `wiki/sources/`에 원문을 만들어요.
3. 원문에서 위키 노드를 뽑고(`wiki/_schema.md` 규칙), 정리 담당이 공유 노드·`_index.md`·`cautions.md`를 갱신해요.
4. `python3 -I tools/build_index.py` (사이트 목록과 썸네일, 번역 페이지, 페이지마다 메타 설명·OG·JSON-LD와 `sitemap.xml`(`tools/seo.py`), 끝에 그림 검사 `tools/check_images.py`), `python3 -I tools/build_llms.py` (llms.txt), `python3 tools/wiki.py check`.

## 버전 관리

`repos/`(외부 클론), `work/`(작업 기록, `backlog.md`만 포함), `wiki/_inbox/`는 `.gitignore`로 뺐어요. 글이나 위키를 바꾸면 빌드와 `wiki.py check` 뒤에 커밋해요.

## 라이선스

글과 위키, 스크립트는 [CC BY 4.0](LICENSE)으로 공개해요. 출처를 밝히면 자유롭게 쓰고 고칠 수 있어요.

글에 들어간 다른 프로젝트의 이미지(공식 README·문서의 스크린샷, 로고, 다이어그램)는 이 라이선스에 포함되지 않아요. 각 이미지는 캡션과 글 부록에 적은 원래 프로젝트의 라이선스를 따라요. 글에 인용한 도구 출력과 코드 조각도 원래 프로젝트의 라이선스를 따라요.
