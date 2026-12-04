// Cloudflare Workers adapter. index.json is bundled as a Text module (see wrangler.toml). It is parsed
// and its search text prepared in global scope, so that work runs once per isolate at startup (the
// startup limit) instead of inside the first request's CPU budget.
import indexText from "./index.json";
import { Fieldbook, handleHttp } from "./core.js";

const fb = new Fieldbook(indexText);
fb.prep();

export default {
  async fetch(request, env) {
    if (!env?.TIMING) return handleHttp(request, () => fb);
    // Debug only (TIMING var set): time inside the handler. Workers freeze clocks during pure CPU work
    // in production, so this means something only under local `wrangler dev`.
    const t0 = performance.now();
    const res = await handleHttp(request, () => fb);
    const headers = new Headers(res.headers);
    headers.set("server-timing", `handler;dur=${(performance.now() - t0).toFixed(2)}`);
    return new Response(res.body, { status: res.status, headers });
  },
};
