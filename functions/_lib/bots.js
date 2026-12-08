// 사람이 아닌 방문(검색엔진, 링크 미리보기, 모니터링, 헤드리스 브라우저, 스크립트, AI 크롤러).
// 조회수(api/views.js)는 이들을 세지 않고, 언어 자동 이동(_middleware.js)은 이들을 옮기지 않는다.
// 사람이 쓰는 앱 안 브라우저(카카오톡, 인스타그램 등)는 세게 둔다.
export const BOT =
  /bot\b|bot\/|crawl|spider|slurp|scrap|preview|monitor|uptime|lighthouse|pagespeed|headless|phantom|puppeteer|playwright|selenium|webdriver|curl\/|wget|httpie|python|aiohttp|go-http|java\/|okhttp|axios|node-fetch|undici|libwww|perl|ruby|php\/|facebookexternalhit|embedly|yeti|\bdaum\/|baidu|yandex|petal|semrush|ahrefs|bytespider|ccbot|gptbot|chatgpt|claude|anthropic|perplexity|\+https?:/i;
