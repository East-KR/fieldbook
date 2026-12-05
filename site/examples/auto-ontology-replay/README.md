# Auto Ontology local boundary replay

Eight synthetic rows, two manually authored terms and SQL, no private data. This runs actual upstream `AutoOntologyModelDocument`, `Schema`, `extract_tables_and_columns` and `parse_query_slim`. It executes authored queries separately in our SQLite baseline. It does **not** run Auto Ontology's server, DAL persistence/import, embedding, automatic ontology generation, agent SQL generation, retrieval, certification, MCP or graph path reasoning.

Upstream source SHA `d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755`, pyproject version **1.4.0**, Apache-2.0. Tested macOS arm64, CPython **3.13.14**, SQLite version in result.json. Requirements freeze the 14 installed wheel dependencies for this subset, not the full server. Direct pins match the read upstream uv.lock. No source modifications or full package installation; the runner explicitly adds the checked source path under Python `-I`. Our replay files are MIT; upstream code/dependencies retain their own licenses.

## Reproduce locally

Review replay.py before execution. It writes only a new output folder, makes its own HOME/TMPDIR and re-launches without credentials. Python socket connection calls are denied and recorded; this is not an OS network or sandbox audit. SQLite is a local file, not a replacement for the product's Postgres DAL. The source build backend is Hatchling; no setup hooks were invoked. Docker/Makefile deployment, frontend package scripts, optional vendored Kumo wheels and all model/API configuration were skipped.

```sh
git clone https://github.com/NVIDIA/auto-ontology.git repos/auto-ontology
git -C repos/auto-ontology checkout d1bc33e456f7fbfee792e6e7d2d7c681fc8a6755
uv venv --python 3.13 work/auto-ontology/venv
uv pip install --python work/auto-ontology/venv/bin/python --only-binary :all: -r site/examples/auto-ontology-replay/requirements.txt
work/auto-ontology/venv/bin/python -I site/examples/auto-ontology-replay/replay.py --repo repos/auto-ontology --out work/auto-ontology/repro-new
python3 -I site/examples/auto-ontology-replay/verify.py --run work/auto-ontology/repro-new
```

The checkout above affects the newly cloned analysis repo only. Download this replay directory into the shown site/examples path, or adjust script paths. Do not point it at an existing user database. The runner rejects a nonempty output directory and a different source SHA. No keys or services are required for this narrow path; the official full quickstart needs a model provider and Postgres services.

## Inputs and hand-checked expectation

All units are synthetic integer minor units, not a real currency report. customers has North/South. Orders are North paid12000, North cancelled5000, South paid8000. Refunds are North2000+1000 and South1000. The chosen Net Sales definition is **paid order gross minus refunds first aggregated per order**. Expected North9000, South7000, total16000.

All-order gross is25000; paid gross is20000. A direct one-to-many refund join double counts North gross and yields North21000/South7000, total28000. The correct CTE yields9000/7000. Both actual upstream query graphs contain13 in-memory edges:3table+8column+2join, with the same join endpoints and per-query refs. Graph connectivity is not proof of aggregation grain or business truth. No query was model-generated.

Version2 explicitly renames orders→transactions, customer_id→buyer_id, status→state, order amount_cents→gross_minor and refund amount_cents→refunded_minor. Old SQL fails in SQLite; manually mapped SQL reproduces9000/7000. Auto-reconciliation was not run. The actual parser's recognized-table Boolean remains true for stale SQL because some referenced tables still exist. It is not the full runtime SQL validator.

Typed document construction accepts the valid document, rejects a missing term id, but accepts a dangling represents ID. A misspelled semanticLayer root is ignored and produces zero terms. This checks only Pydantic shape/default behavior. It does not prove the full import endpoint accepts invalid relationships; catalog identity and transaction checks are a separate untested DAL layer.

The plain SQLite LIKE baseline over our authored term descriptions returns term-net for `net sales` and nothing for `ad spend`. It is not product semantic retrieval/check_answerable, and no-hit is not a guarantee that the data cannot answer a question.

Raw input YAML, SQL, fixture.json, result.json and stdout.txt are shipped here. `verify.py` alone checks saved results. `--run` checks fresh logical outcomes; set iteration can change edge output order. Model calls0, new keys0, full services0. Broken SQL returns actual parser/SQLite errors in result.json. Models, expert certification, Postgres import/export, answer quality, search recall, performance and security isolation remain unverified.
