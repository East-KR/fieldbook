-- Fieldbook 조회수·방문자수 (D1 fieldbook-views, 바인딩 VIEWS, functions/api/views.js)
-- 날짜(day)는 한국 시간 기준 'YYYY-MM-DD'. 쿠키도 IP도 저장하지 않는다.
-- 적용: npx wrangler@4 d1 execute fieldbook-views --remote --file migrations/0001_views.sql
--       (로컬 시험은 --remote 대신 --local). 여러 번 돌려도 그대로다.

-- 글별 누적 조회수 (slug = site/ 글 파일 이름에서 .html을 뺀 것)
CREATE TABLE IF NOT EXISTS post_views (
  slug TEXT PRIMARY KEY,
  n    INTEGER NOT NULL DEFAULT 0
);

-- 글별·날짜별 조회수 (기간별로 볼 때 쓴다. 누적은 post_views에도 따로 더한다)
CREATE TABLE IF NOT EXISTS post_views_daily (
  day  TEXT NOT NULL,
  slug TEXT NOT NULL,
  n    INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (day, slug)
) WITHOUT ROWID;

-- 날짜별 방문자수 (전체 방문자수 = 모든 날의 합)
CREATE TABLE IF NOT EXISTS visitors_daily (
  day TEXT PRIMARY KEY,
  n   INTEGER NOT NULL DEFAULT 0
);

-- 오늘 이미 센 것: 하루 단위 해시 h = sha256(오늘의 솔트 | IP | User-Agent) 앞 24자.
-- slug가 ''이면 방문자, 글 이름이면 그 글의 조회. 지난 날짜 줄은 다음 요청 때 지운다.
CREATE TABLE IF NOT EXISTS seen (
  day  TEXT NOT NULL,
  h    TEXT NOT NULL,
  slug TEXT NOT NULL,
  PRIMARY KEY (day, h, slug)
) WITHOUT ROWID;

-- 하루 단위 솔트: 날마다 무작위로 새로 만들고, 지난 날짜 것은 지운다(지운 뒤에는 해시를 되돌려 볼 수 없다).
CREATE TABLE IF NOT EXISTS salt (
  day TEXT PRIMARY KEY,
  v   TEXT NOT NULL
);
