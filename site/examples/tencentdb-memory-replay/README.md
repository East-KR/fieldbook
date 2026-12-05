# TencentDB Agent Memory local store replay

Frozen source **b388ad7da4080b0edf1ea26276b0b3727b0ead49** on the repository's observed `feat/server_team` default branch. MemoryCore package **1.0.2-beta.1**, Node **22.23.3**, npm **10.9.9**, tsx **4.23.15**. License: MIT. This is a real Core SQLite/FTS integration test, not a running Memory Hub/Proxy or an actual agent connection.

## Prepare

The snapshot did not contain a usable npm lock in MemoryCore, so the initial npm ci exited EUSAGE. We installed with `--ignore-scripts --legacy-peer-deps` and retained the generated lock here. The package postinstall names an OpenClaw patch script; it was never run. No existing harness settings, user sessions or credentials were accessed.

```
git clone https://github.com/TencentCloud/TencentDB-Agent-Memory.git repos/tencentdb-agent-memory
git -C repos/tencentdb-agent-memory checkout b388ad7da4080b0edf1ea26276b0b3727b0ead49
cp site/examples/tencentdb-memory-replay/package-lock.json repos/tencentdb-agent-memory/MemoryCore/package-lock.json
cd repos/tencentdb-agent-memory/MemoryCore
npm ci --ignore-scripts --legacy-peer-deps --no-audit --no-fund
```

Return to Fieldbook root. Launch Node with a clean environment, fake HOME and this local tsx loader:

```
env -i PATH=/usr/bin:/bin HOME=/path/to/test-home DO_NOT_TRACK=1 /path/to/node --import /absolute/path/to/MemoryCore/node_modules/tsx/dist/loader.mjs site/examples/tencentdb-memory-replay/replay.mts repos/tencentdb-agent-memory/MemoryCore work/tencentdb-agent-memory/repro-new
python3 -I site/examples/tencentdb-memory-replay/verify.py
```

The output must be new or empty. It contains two fresh SQLite DBs, authored document/code fixtures and result.json. The runner sets umask077; the observed600 DB mode is **our driver choice**, not an asserted product default. No HTTP server is started. `dimensions=0/provider=none` is explicitly supported by the upstream store and skips vector tables. No embedding, LLM, paid service, Tencent account, user API key or actual harness is used. A fetch guard records and refuses accidental fetch calls; it is not a full network-packet audit.

## Input and observations

- Three synthetic L0 messages and four manually authored L1 instructions. Document and code facts are entered manually from `library.md` and `format_id.py`; this does not demonstrate automatic extraction, LLM-Wiki or CodeGraph generation.
- projectA has3 L1 rows; projectB has1. A/writer sees2, A/reader sees1. B's library keyword search returns0. An unfiltered trusted-store call sees all4; caller-supplied filters are not proof of gateway authentication or ACL.
- `queryL1Records({recordIds:['a-doc']})` returned all4 rows in this snapshot. The TypeScript filter type declares recordIds, but this concrete method does not apply it. The deletion proof therefore uses a separate SQL read count for the exact ID, not that filter.
- `assertIsolation({teamId:'project-a'})` returns userId/agentId/sessionId=`default`; it did not throw as the nearby interface comment suggests. No authenticated team endpoint was exercised.
- Wrong-scope delete returnedfalse; matching delete returnedtrue; the exact L1 metadata row and its FTS hit disappeared while L0 remained3. Reopen preserved remaining data. Selective clear(A/writer/user) deleted2 L0+1 L1 and retained A/reader and B. Missing agent in clear throws.
- A separate9-row stress DB has8 higher-ranked B rows and one A row. A+limit1 returns0, A+limit2 returns1. Source retrieves limit×5 candidates, then filters; this is a concrete Core FTS false-empty case, not a general retrieval or team-service score.
- Invalid raw FTS returns[] with a warning, while a no-match returns[] without that warning. In none mode, vector search returns[] even though FTS has records. Neither empty result proves the database is empty.
- Logical rows were deleted; secure deletion of WAL, backups and disk remnants was not tested.

`result.json` is the actual saved observation, including sanitized logger output. `verify.py` checks that published snapshot and the authored code fixture, not a fresh DB. Raw DBs stay local. Repeat the runner into a new folder to inspect a new result. Agent-beacon comparison is limited to memory lookup/scoping and supersede-versus-row-deletion behavior, at different integration layers; no quality, latency or authentication ranking is claimed.

The broader product's automatic L0→L1→L2→L3 extraction, Hub assets, skills, Wiki, CodeGraph, proxy injection and service mode remain unverified. Documentation describes standalone SQLite/local files and service dependencies such as Tencent VectorDB/COS/Redis, plus LLM/provider configuration. This replay does not provision those services or establish their cost or availability.
