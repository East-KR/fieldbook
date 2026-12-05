# AnyDoc / MarkItDown boundary fixtures

All documents are synthetic, macro-free and generated here. No personal files,
model requests, hosted OCR, Office login or Office GUI are needed.

## Versions actually executed

- Python 3.12.13 (macOS arm64).
- firecrawl-anydoc 0.2.5 / import `anydoc`.
- MarkItDown 0.1.10 with plugins disabled.
- python-docx 1.2.0, python-pptx 1.0.2, openpyxl 3.1.5.
- Mammoth 1.13.0, markdownify 1.2.4, pandas 3.1.2.
- AnyDoc source inspected: firecrawl/anydoc
  `6feb6c2aedd69b97fa8af112ffeb187dcf79986e` (MIT).

The experiment reused an existing isolated venv. No reinstall was required.
`requirements-lock.txt` records the actual dependency set. For a new local
environment, this is the pinned setup recipe (not a new clean-install test):

```sh
uv venv --python 3.12 work/anydoc/repro-venv
uv pip install --python work/anydoc/repro-venv/bin/python --only-binary :all: -r site/examples/anydoc-boundaries/requirements-lock.txt
```

Review wheel availability for your platform; do not silently switch to remote
setup scripts or source builds if a wheel is unavailable.

## Reproduce from Fieldbook root

```sh
mkdir -p work/anydoc/repro-home work/anydoc/repro-tmp
work/anydoc/venv/bin/python -I site/examples/anydoc-boundaries/generate.py work/anydoc/repro-inputs
env -i PATH="$PATH" HOME="$PWD/work/anydoc/repro-home" TMPDIR="$PWD/work/anydoc/repro-tmp" NODE_EXTRA_CA_CERTS="$NODE_EXTRA_CA_CERTS" work/anydoc/venv/bin/python -I site/examples/anydoc-boundaries/compare.py work/anydoc/repro-inputs work/anydoc/repro-output
work/anydoc/venv/bin/python -I site/examples/anydoc-boundaries/verify.py work/anydoc/repro-output
work/anydoc/venv/bin/python -I site/examples/anydoc-boundaries/model_html.py work/anydoc/repro-output/docx-document-model.json work/anydoc/repro-output/model.html
```

Use `repro-venv/bin/python` instead of `venv/bin/python` if you made the new
environment. Choose new output folders so prior results remain reviewable.

The executed comparison used `to_markdown_bytes(data, ocr="reject")` and
`MarkItDown(enable_plugins=False).convert(path).text_content`. Each pair's
SHA256 is recorded in `outputs/result.json`. Python socket connect and DNS
audit events are blocked and recorded. This does not observe every native
network packet. A clean environment prevents key/plugin autodiscovery here.

Generation normalizes ZIP timestamps and core author/date metadata. Two
generations on this environment had identical manifests. This does not imply
byte identity across different generator versions or platforms.

## Inputs and observed expectations

- `inputs/nested-merge.docx`: 2 tables including 1 nested table, vertical span2
  and horizontal span3. Both final Markdown outputs contain each marker once
  but neither retains rowspan/colspan. AnyDoc flattens inner rows using `/`
  and `<br>` and escapes `A | B`; MarkItDown puts nested table delimiters
  inside the outer row and does not escape the pipe.
- `inputs/creation-reverse.pptx` and `creation-visual.pptx`: identical text and
  x/y positions, differing creation order only. AnyDoc yields D,B,C,A then
  A,B,C,D; MarkItDown yields A,B,C,D for both. The chosen geometric order is
  top-to-bottom then left-to-right, not a universal semantic reading order.
- `inputs/formula-caches.xlsx`: 3 sheets, identical B3=10, B4=20,
  B5=`SUM(B3:B4)` and merged ranges A1:C1 / A7:B7. Cache is respectively30,
  stale999, or absent. Both output30 /999 /missing and omit the formula.
  Missing is blank in AnyDoc and NaN in MarkItDown. Full-calc-on-load is set;
  neither converter recalculates this fixture.

`verify.py` confirms these observations, including losses. PASS is not a
document-fidelity score or a claim that every file is converted correctly.
It also confirms the same source SHA per converter, Python socket events0,
model calls0. New boundary tests do not measure conversion speed.

## Structure-preserving alternatives actually tried

`outputs/docx-document-model.json` is a minimal dump of the real AnyDoc
Document blocks. It retains the nested Table and span fields. `model_html.py`
is Fieldbook's small escaped HTML proof, not an upstream exporter. It renders
the two tables and span2/span3 in a browser. It omits rich text, assets, links,
lists and unsupported blocks, so do not treat it as a production exporter.

`outputs/docx-mammoth-intermediate.html` is the actual intermediate HTML from
Mammoth, which MarkItDown uses for DOCX. It also retains 2 tables and the spans.
The model approach is not unique to AnyDoc; loss must be located by layer.
For spreadsheet pipelines, `outputs/result.json` keeps the formula, cached
value, input values and merged ranges side by side. It detects the synthetic
999 mismatch using explicit addition, not a general Excel formula engine.

If you need accounting correctness, recalculate and validate in an approved
spreadsheet engine and retain formulas/merge metadata beside extracted text.
Opening a sample in Office may update its cache: compare original hashes first.
For slides, preserve shape coordinates/ids and define the reading policy for
your document type; geometric sorting alone cannot infer column semantics.

`baseline/` preserves the previous three fixtures and outputs, generation
script and single-run timing record. Those times are historical smoke tests,
not a benchmark. The new `inputs/` and `outputs/` are separate.

CC BY 4.0 as the parent Fieldbook repository. Input documents contain only
Fieldbook synthetic data. Upstream libraries keep their own licenses; code
is imported from the local venv and not redistributed in this folder.
