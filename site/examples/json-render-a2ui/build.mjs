import path from "node:path";
import fs from "node:fs";
import { createRequire } from "node:module";
const [jsonProject, a2uiRepo, outDir] = process.argv
  .slice(2)
  .map((x) => path.resolve(x));
if (!jsonProject || !a2uiRepo || !outDir)
  throw new Error(
    "usage: node build.mjs <json-render npm project> <built A2UI repo> <out>",
  );
const require = createRequire(path.join(jsonProject, "package.json"));
const esbuild = require("esbuild");
const src = path.dirname(new URL(import.meta.url).pathname);
fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(path.join(src, "index.html"), path.join(outDir, "index.html"));
const result = await esbuild.build({
  entryPoints: [path.join(src, "app.jsx")],
  outfile: path.join(outDir, "bundle.js"),
  bundle: true,
  minify: true,
  metafile: true,
  format: "iife",
  platform: "browser",
  define: { "process.env.NODE_ENV": '"production"' },
  nodePaths: [
    path.join(jsonProject, "node_modules"),
    path.join(a2uiRepo, "node_modules"),
  ],
  alias: {
    react: path.join(jsonProject, "node_modules/react"),
    "react-dom": path.join(jsonProject, "node_modules/react-dom"),
    "@fieldbook/zod4": path.join(jsonProject, "node_modules/zod/index.js"),
  },
  logLevel: "info",
});
const licenses = new Map();
for (const input of Object.keys(result.metafile.inputs)) {
  let dir = path.dirname(path.resolve(input));
  while (dir !== path.dirname(dir)) {
    const manifest = path.join(dir, "package.json");
    if (fs.existsSync(manifest)) {
      const pkg = JSON.parse(fs.readFileSync(manifest, "utf8"));
      if (pkg.name) {
        let file = [
          "LICENSE",
          "LICENSE.md",
          "LICENSE.txt",
          "license",
          "license.md",
        ]
          .map((f) => path.join(dir, f))
          .find((f) => fs.existsSync(f));
        if (!file && pkg.name.startsWith("@a2ui/"))
          file = path.join(a2uiRepo, "LICENSE");
        if (!file && pkg.name.startsWith("@json-render/"))
          file = path.join(jsonProject, "../../../repos/json-render/LICENSE");
        licenses.set(
          pkg.name + "@" + pkg.version,
          file && fs.existsSync(file)
            ? fs.readFileSync(file, "utf8")
            : "License: " +
                pkg.license +
                "; see bundled legal comments and upstream package.",
        );
        break;
      }
    }
    dir = path.dirname(dir);
  }
}
fs.writeFileSync(
  path.join(outDir, "THIRD_PARTY_LICENSES.txt"),
  [...licenses].map(([name, license]) => name + "\n" + license).join("\n\n"),
);
console.log("Built fixed-input comparison; no server or model endpoint.");
