# OpenResearch public literature replay

OpenResearch CLI **0.2.32**, release source **67fde0c6ce5432fe41e6c44a3d8cf1a64064b5a6**, macOS arm64. Python **3.14.7**, optional PDF inspector **PyMuPDF 1.26.7**. MIT applies to this replay code; original papers keep their own rights. No full paper or generated report is redistributed here.

## Prepare the executable without an installer

Download `openresearch-cli-aarch64-apple-darwin.tar.gz` and its `.sha256` from https://github.com/alphaXiv/OpenResearch/releases/tag/v0.2.32 . The observed archive is 35,890,423 bytes with SHA-256:

`e41ef890fa0aad9a6bc8022244a4ecc690af52fad0a588b0eac405f93f356f58`

Compare the hash, list the archive and extract only `openresearch-cli-aarch64-apple-darwin/orx` into a project-local directory. Do not run the shell installer, install-skills, account login, desktop app or a model agent for this replay. No Gatekeeper/security changes are part of the procedure.

## Reproduce

```
python3 -I site/examples/openresearch-replay/replay.py --binary work/openresearch/deeper/bin/orx --out work/openresearch/repro-base
python3 -I site/examples/openresearch-replay/replay.py --binary work/openresearch/deeper/bin/orx --out work/openresearch/repro-controls --discovery-controls
```

Both output folders must be new or empty. The child environment has a fake HOME, isolated config/data/cache/TMP, `--no-telemetry` and `ORX_NO_UPDATE_CHECK=1`. No inherited API key or coding-agent path is supplied. Only public title queries and paper IDs are sent to alphaXiv. Server-side semantic embedding computation and report-generation history are not measured; zero agent-model calls does not mean no upstream machine learning.

Fetch original reference PDFs from arXiv, preserving versions:

```
curl -fL https://arxiv.org/pdf/1706.03762v1 -o work/openresearch/deeper/downloads/attention-v1.pdf
curl -fL https://arxiv.org/pdf/1706.03762v7 -o work/openresearch/deeper/downloads/attention-v7.pdf
curl -fL https://arxiv.org/pdf/2005.11401v4 -o work/openresearch/deeper/downloads/rag-v4.pdf
uv run --quiet --with pymupdf==1.26.7 python -I site/examples/openresearch-replay/inspect.py --run work/openresearch/repro-base --controls work/openresearch/repro-controls --pdf-dir work/openresearch/deeper/downloads --out work/openresearch/repro-inspection.json
python3 -I site/examples/openresearch-replay/verify.py
```

`inspect.py` reads newly fetched raw outputs. `verify.py` checks the **published saved observation** beside this README, not a newly run directory. Live ranks, lengths and hashes can change. The inspector deliberately has no natural-language entailment model: it finds known strings, while `manual_review` records the author's separate reading and source locations.

## Observations

- Keyword title queries: Attention target rank3, RAG rank1; semantic title queries: neither target in top3. These are two fixed queries, not retrieval benchmarks.
- Controls change both priority and date window: Attention keyword rank1, semantic still absent; RAG semantic rank1. No single cause is isolated.
- Attention full v1 has41.0 but no41.8. v7 abstract/Table2 has41.8 while section6.1 on p8 still says41.0. The report mentioned that discrepancy. The CLI v1 header link removes the version even though the requested text remains v1.
- RAG sequence/token distinction is present. The source says relative qualitative factuality improvement, not elimination of hallucinations. No generated research answer or citation-accuracy evaluation was run.
- limit0 exits2; invalid forced PMID exits1; missing extracted paper exits1. A not-extracted error is not proof a scientific work does not exist.

`manifest.json` and `controls.json` export arguments, observed metadata, sizes, hashes and stderr. Complete response text/PDFs stay in the local `work/` directory. `inspection.json` contains manual claim decisions and deterministic checks. No server was started or account settings changed.
