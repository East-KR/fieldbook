// Vercel Functions adapter (Node.js runtime, web-standard handlers). With the Vercel project's
// Root Directory set to `mcp`, this answers at /api/mcp, and vercel.json maps /mcp and / here too.
import { readFileSync } from "node:fs";
import { Fieldbook, handleHttp } from "../core.js";

let fb = null;
const get = () => (fb ??= new Fieldbook(readFileSync(new URL("../index.json", import.meta.url), "utf8")));
const handle = (request) => handleHttp(request, get);

export const GET = handle;
export const POST = handle;
export const OPTIONS = handle;
export const DELETE = handle;
