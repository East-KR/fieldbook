# GenOffice isolated document replay

Source **0917fd540c77a4f1dada5820fa9a6136db5ecbf2**, root package0.1.0, CLI package/bundle **0.10.0**. Node **22.23.3**, npm **10.9.9**, Python **3.14.7**. GenOffice code Apache-2.0; see its NOTICE for bundled dependencies. These fixtures are authored synthetic content, not personal Office files.

## Prepare without global installation or user configuration

```
git clone https://github.com/genspark-ai/genoffice.git repos/genoffice
git -C repos/genoffice checkout 0917fd540c77a4f1dada5820fa9a6136db5ecbf2
cd repos/genoffice
npm ci --ignore-scripts --no-audit --no-fund
npm run build -w @genoffice/cli
```

The root postinstall invokes `install-electron`; it was not run. The CLI build bundles locally with esbuild and copies external dependencies into its dist. No app, global CLI, agent skill or MCP registration was installed.

The frozen source contains an absolute symlink at `native/xlsx-engine/target/release` pointing outside the clone. We **unlinked only that symlink inside the analysis clone**, without reading or executing its target. Disable it before replay; the driver refuses if it still exists. No native xlsx sidecar was compiled or supplied in this run. A properly packaged app has additional components and is a different environment.

Return to the Fieldbook root, then:

```
python3 -I site/examples/genoffice-replay/replay.py --bundle repos/genoffice/packages/cli/dist/genoffice.cjs --node /path/to/node --out work/genoffice/repro-new
python3 -I site/examples/genoffice-replay/verify.py
```

Use the actual absolute Node binary path; output must be new/empty. The driver creates fake HOME/TMP/user-data, empty provider settings, a task-local audit log and allowed-root restriction. It explicitly points `GENOFFICE_APP_BIN` at a nonexistent task path so no existing user app is discovered or launched. Thus the render attempt is a controlled missing-renderer environment check, **not a claim that a packaged GenOffice cannot render**.

## Shared task and observed outputs

`inputs/` has a library plan in Markdown, workbook JSON and slide ops. Shared facts are ROOM_ALPHA, opening at nine, Green4/Blue6/Total10 and the quiet room. DOCX edits the room marker to ROOM_BETA; PPTX edits that marker and opening to ten; XLSX attempts Green4→7 but cannot edit without the native engine. Edits are separate format-specific cases, not an identical performance benchmark.

- DOCX: create/read/edit/reopen succeeded;5 blocks and1 table. Decompressed ZIP payloads changed only word/document.xml and docProps/core.xml (6/8 common payloads unchanged).
- PPTX: create/read/setText/reopen succeeded;3 slides,6 native `p:sp` shapes,0 pictures. Only slide1.xml changed (37/38 common payloads unchanged). Existing text was editable by ID. CLI audit returned no findings but explicitly uses heuristic glyph widths; rendered appearance was not checked.
- DOCX batch with a valid edit followed by unknown op exited1 and preserved exact file hash. PPTX slide999 exited1 and preserved hash.
- XLSX: create exited0 with `formulas_not_cached`; B4 has live formula SUM(B2:B3), no cached `<v>`. Read/edit exited3, native sidecar not found. Independent arithmetic says4+6=10; no evaluator produced10 here. No edited XLSX was produced, and the source stayed unchanged.
- `capabilities` reported cloud providers unavailable and app available because an app path was configured. The render attempt then failed exit4/ENOENT at the deliberately absent path. Configured capability is not a launch health check.

`outputs/` contains the5 actual generated files and `commands.json` the exact CLI arguments/responses with local paths replaced by $RUN/$SOURCE. `result.json` stores file hashes, OOXML observations and failed-transaction hashes. `verify.py` verifies these **published saved artifacts**, not a fresh run. IDs, timestamps and file hashes can differ on rerun; inspect structural expectations rather than assuming bit identity.

## Exact-byte AnyDoc comparison

Use a separate local environment with **firecrawl-anydoc0.2.5**, then:

```
python -I site/examples/genoffice-replay/compare_anydoc.py --inputs work/genoffice/repro-new/outputs --out work/genoffice/repro-anydoc
```

No API keys are passed; OCR is `reject`, and the Python audit hook blocks network connects. Five exact input hashes are recorded in `anydoc/comparison.json`. DOCX/PPTX marker edits reach Markdown; native shape geometry is not represented. XLSX Total is blank and the formula itself is not emitted because no formula cache was available. This compares extraction with editing boundaries, not which tool is a better Office suite.

The previously published Open Slide synthetic `library.pptx` was also read, edited by native element ID, and reopened with GenOffice. Five slides and65 native shapes remained; the new marker was present and only slide1.xml payload changed. This is one concrete structural import/edit case, not a new visual-layout, speed or general compatibility benchmark. Run `cross_open_slide.py --node /path/to/node --bundle <bundle> --input site/examples/open-slide-replay/outputs/library.pptx --out <new-dir>` to reproduce. The exact input hash and responses are in `cross/cross-result.json`, and the actual edited PPTX is beside it.

No model/provider calls, new keys, login, real data, security changes or visible apps were used. Normal packaged rendering, native recalculation, visual layout, large/complex documents and provider-driven AI edits remain unverified.
