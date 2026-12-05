# json-render / A2UI fixed-input replay

Open `index.html` directly. It contains the bundled actual renderers, makes no
model requests and needs no server, key or login. Click **다음 단계** five times,
then edit each memo input. The details panel shows each spec/message and state.
The outer page is Fieldbook's harness; the left card is our React registry,
the right card is A2UI's basic catalog. Styling is not a pixel equality test.

## Frozen dependencies used

- Node 22.23.3; esbuild 0.27.0; React/react-dom 19.2.4.
- npm `@json-render/core` and `@json-render/react` 0.23.2, Zod 4.3.6.
  Source inspected: `vercel-labs/json-render` ef8bbb3f4595ab171885419ce412e81e895f2c92.
  The npm build and that source HEAD are distinct evidence.
- `a2ui-project/a2ui` 780bb6f0803d90a237d47e9bf733d3389680968f,
  `@a2ui/react` and `@a2ui/web_core` 0.16.1, protocol 1.0, Zod 3.25.76.
  We reused the existing built workspace, not a fresh npm registry install.
  A2UI React mounts its core catalog's web components.

The downloaded npm tree was installed with `--ignore-scripts`. For a new
json-render dependency project (this is a setup recipe; the experiment reused
the existing locked project):

```sh
mkdir -p work/json-render/repro-deps
cd work/json-render/repro-deps
npm init -y
npm install --save-exact --ignore-scripts @json-render/core@0.23.2 @json-render/react@0.23.2 react@19.2.4 react-dom@19.2.4 zod@4.3.6 esbuild@0.27.0
```

Retain the generated lockfile. The original experiment's dependency lock is
included as `json-render-package-lock.json`.

The A2UI repo must have `node_modules` workspace links plus built
`typescript/core/web_core/dist` and `typescript/renderers/react/dist`.
On this machine these came from the previously recorded
`corepack yarn install --mode=skip-build` and
`corepack yarn workspace @a2ui/react-explorer build` at the frozen commit.
Review its scripts before a new install; do not run credential helper scripts.
Its repository registry settings are not evidence that independent npm
installation works without authentication. This replay needs no registry at
runtime and changes no registry or account configuration.

From Fieldbook root, with the two built dependency trees available:

```sh
node site/examples/json-render-a2ui/build.mjs work/json-render/demo repos/a2ui work/json-render/repro
uv run --quiet --with playwright==1.63.0 python -I site/examples/json-render-a2ui/replay.py work/json-render/repro/index.html work/json-render/repro-proof
```

`build.mjs` aliases React to one copy but keeps Zod 3 and 4 separate. Bundle
size includes BOTH renderers and is not a per-library size measurement.
It also emits third-party licenses. The prebuilt sample is the easiest path
when you do not have the A2UI build environment.

## Cases and expected observations

`inputs.json` contains equivalent semantic stages, not identical wire payloads:
surface/root only → first card/title → body → replacement body → memo/echo.
Both first show title at stage 2. Two animation frames are allowed after each
batch. This is a logical boundary, not a latency or token benchmark.
Typing `입력한 메모` updates both state models and echoed text.

`result.json` is the actual headless Chromium result. HTTP(S) requests are
intercepted/blocked; recorded request attempts 0, model calls 0, uncaught page
errors 0. It tests:

- json-render catalog validation accepts literal `Text.text:42`; per-component
  `props.safeParse` rejects it. Unknown Script fails catalog validation.
- A2UI rejects literal numeric Text, accepts unknown Script with default
  validation config, rejects it with `validationConfig:{allowUnknownElements:false}`.
- Both render unknown Script as an empty view in this harness. json-render
  logs `No renderer for component type: Script`. No arbitrary code runs.
- Bound state value 42 displays as 42 in both, despite the literal-schema
  behavior. Validate resolved application data separately.
- A2UI update-before-create throws `Surface not found for message: fieldbook-answer`.
- A json-render JSON Patch line split at character 17 applies 0 then 1 patch;
  `{invalid json}\n` applies 0 and does not throw. A2UI receives parsed message
  objects here: transport chunk framing is not compared.
- The minimal A2UI setup warns that no Markdown renderer is configured. It
  displays our plain text; Markdown and action callbacks were not tested.

No generated answers, model instruction compliance, SSE reconnection, mobile
renderers, accessibility or application authorization were tested. A catalog
is not a server permission check. The A2UI action callback here is a no-op;
json-render defines no actions. Never put real secrets into this public demo.

The Fieldbook harness code is CC BY 4.0 as the parent repository. Bundled
upstream code retains its licenses; see THIRD_PARTY_LICENSES.txt and legal
comments in bundle.js. Both main upstream projects are Apache-2.0.
