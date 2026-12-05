# Open Slide five-page export replay

Synthetic library deck, no real institution, account, usage data or model calls.
Actual runtime: Node22.23.3, @open-slide/core2.6.0, React/react-dom19.2.8,
Vite8.4.1, Playwright1.63.0. Source read:
open-slide/open-slide94bd950352398dff9066ef6962dc7b26428fdf9b.
The npm package's export-html/pdf/pptx source files matched the cloned files.
Core is MIT; bundled Geist font files in exported HTML are SIL OFL1.1.
See UPSTREAM-LICENSE.txt and FONT-LICENSE.txt.

## Reproduce without an agent login or a server

From Fieldbook root, copy this example into a new work folder first:

```sh
cp -R site/examples/open-slide-replay work/open-slide/replay
mkdir -p work/open-slide/replay/shots
cd work/open-slide/replay/project
npm ci --ignore-scripts --no-audit --no-fund
npm run build
cd ..
uv run --quiet --with playwright==1.63.0 python -I export_test.py
uv run --quiet --with playwright==1.63.0 python -I inspect_html.py
uv run --quiet --with python-pptx==1.0.2 python -I inspect_pptx.py
uv run --quiet --with pypdfium2==5.15.2 python -I inspect_pdf.py
python3 -I verify.py
```

The original run used existing Python3.12.13 environments for python-pptx and
pypdfium2; the `uv run --with` commands above are a setup recipe, not a second
clean-install validation. JS install used npm --ignore-scripts and locked118
packages. No initializer, skill synchronization, agent SDK or global install
was executed. config agent.enabled=false; no model provider is used.

The static production build is served inside Playwright's request routing:
`https://open-slide.local/s/library` is intercepted and fulfilled from local
dist files, never sent to DNS/network. The exported HTML test similarly maps
`https://export.local/library.html`. No listening server/port or OS browser
window is opened. External HTTP(S) attempts are blocked and recorded.

HTML/PPTX/image-PPTX use the official Download menu and real downloads. Web PDF
normally prepares a print DOM and opens window.print. In this headless test,
window.print is replaced by a signal, then Chromium page.pdf writes that same
prepared print DOM/CSS and afterprint is dispatched for cleanup. This is an
actual PDF, not a screenshot PDF or a claim to have driven the OS save dialog.
Desktop app printing and PowerPoint GUI are untested.

## Input / output cases

1. Cover: native text, rounded rectangle, pill. Editable output is verified by
   modifying actual native objects with python-pptx, saving, reopening and
   checking OOXML: S1_COVER→S1_EDITED and rectangle fill→24AA73.
2. Order: DOM B_RIGHT before A_LEFT while visually left-first. Extracted
   HTML/PDF/PPTX all retain B before A. Back/front boxes use z-index.
3. HTML table and CSS bars. PPTX has33 native shapes on this page but no
   a:tbl or native chart: individually editable pieces, not a semantic table
   or a data-editable PowerPoint chart.
4. CSS gradient, blur and a plain SVG. PDF print preparation removes the
   gradient; blurred text is visible as raster and absent from extracted text.
   Native PPTX has2 pictures on this page; SVG includes PNG fallback plus SVG
   companion, not native editable path objects. Its simple gradient is OOXML
   gradient fill. No claim of pixel identity in a PowerPoint renderer.
5. Live COUNT_2 is exported as a fresh COUNT_0 in every format. HTML's React
   counter event is not serialized. Off-canvas OVERFLOW_TOKEN is invisible,
   remains native text in PPTX/DOM, but is absent from this PDF extraction.

Outputs:

- `outputs/library-html.zip`, `outputs/html/library.html` and assets: exported
  static HTML, five pages navigable with arrow keys.
- `outputs/library.pdf`: five1440×810pt pages from1920×1080 CSS canvas.
- `outputs/library.pptx`: 5 slides, total65 native p:sp and2 pictures.
- `outputs/library-edited.pptx`: actual text and shape-fill edit proof.
- `outputs/library-image.pptx`: official image export, 1 picture/page, zero
  native shapes; preserves a visual snapshot while losing object editing.
- browser/html/pdf/pptx/image-pptx proof JSON plus verify.txt: raw observations.

verify PASS confirms these limited observations, including losses. It is not
a generic fidelity score. Native PPTX uses6350 EMU per design pixel (a physical
13⅓×7½in deck); do not divide by the usual96dpi9525EMU and misdiagnose scaling.
The first rectangle fill is inset4px from its8px border: CSS110,540,720,220
versus fill114,544,712,212. Text run wrapping and fonts need viewer testing.

The edited file was validated via Python/OOXML, not by opening PowerPoint.
Font substitution, native Office rendering, collaboration, desktop app,
agent generation quality, remote assets and arbitrary React components remain
untested. Full-image PPTX is a separate tradeoff, not evidence that the native
export makes every CSS effect editable. Exported HTML is static output, not a
general React app deployment.
