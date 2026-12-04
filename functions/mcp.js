// Cloudflare Pages Function: the Fieldbook MCP server at /mcp on the same site.
// Same core as mcp/worker.js; the index is bundled as JSON and prepared once per isolate.
import index from "../mcp/index.json";
import { Fieldbook, handleHttp } from "../mcp/core.js";

const fb = new Fieldbook(index);
fb.prep();

export const onRequest = ({ request }) => handleHttp(request, () => fb);
