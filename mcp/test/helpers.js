import { existsSync, readFileSync } from "node:fs";
import { readFile } from "node:fs/promises";
import { fileURLToPath } from "node:url";
import { Fieldbook, localFetchText } from "../core.js";

export const MCP_DIR = fileURLToPath(new URL("..", import.meta.url));
export const REPO = fileURLToPath(new URL("../..", import.meta.url));
export const HAS_WIKI = existsSync(REPO + "wiki/entities");

// Tests never touch the network: md for show(section) comes from the local checkout.
const offline = async (url) => { throw new Error(`offline test, no fetch for ${url}`); };

export function loadFieldbook(indexPath = MCP_DIR + "index.json") {
  return new Fieldbook(readFileSync(indexPath, "utf8"), { fetchText: localFetchText(REPO, (p) => readFile(p, "utf8"), offline) });
}

export function call(method, params, id = 1) {
  return { jsonrpc: "2.0", id, method, ...(params ? { params } : {}) };
}
