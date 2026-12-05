# Beacon local memory replay

Synthetic payloads only. It does not install hooks, start an endpoint daemon,
run Claude/Codex models, register MCP in a harness, collect existing sessions,
or change existing harness settings. MCP clients are simple JSON-RPC fixtures.

## Pinned executable

Beacon1.3.68, build bb827b99 (2026-11-28), source tag:
bb827b99d0ef6089db2e9d6b5c959ed426cc6dd8, MIT.
The initially inspected main was905fe1979e58c345810b041fd9c36257651da773;
the experiment switched to the release tag to match the binary.

macOS arm64 release archive:
https://github.com/Asymptote-Labs/agent-beacon/releases/download/v1.3.68/beacon_1.3.68_darwin_arm64.tar.gz

Archive SHA256:
70a3144a9477c4c3abef39322d8713518d60a9c464598b495507d3e3aa3ae606

We compared it with the release's checksums.txt, then extracted only `beacon`
and `beacon-hooks` into work. No installer or script in the archive was run.
A checksum from the same download source verifies integrity, not independent
publisher provenance. Binaries are not redistributed in this example.

## Reproduce

```sh
mkdir -p work/agent-beacon/replay-bin
tar -xzf work/agent-beacon/deeper/downloads/beacon.tar.gz -C work/agent-beacon/replay-bin beacon beacon-hooks
python3 -I site/examples/agent-beacon-replay/replay.py --binaries work/agent-beacon/replay-bin --out work/agent-beacon/repro-new
python3 -I site/examples/agent-beacon-replay/verify.py work/agent-beacon/repro-new
```

Download and verify the pinned archive yourself if the first path does not
exist. Only use a fresh empty output folder; replay refuses existing data.
The Python driver uses the standard library, observed Python3.14.7.

It creates A/B fake Git metadata with distinct example.invalid remotes, C with
the same remote as A, an empty HOME and local config, and one runtime JSONL.
Every child receives only PATH/HOME/TMPDIR plus BEACON_TELEMETRY=0 and
DO_NOT_TRACK=1. No cloud credentials or existing agent configuration is passed.

The real hook executables normalize three synthetic sessions: Claude A,
Codex A and Codex B. Claude uses prompt-submit and stop; Codex uses direct
prompt-submit input plus the real codex-assistant-response adapter. Calling
the generic prompt adapter does not claim that Codex automatically invokes
that hook in a normal installation. No actual model runtime is launched.

The real CLI creates manually authored candidates with trace/event evidence,
edits at approval time, approves/rejects them, and supersedes an old memory.
It does not run a paid evaluator. `evaluations run --dry-run` only previews
1 call and default estimated$0.00035; actual evaluator/model calls remain0.

## Actual observations and failure boundaries

- 7 normalized events, 3 sessions. Pending candidate is absent from approved
  list; an edited approval is retrieved by both synthetic MCP clients.
- CLI scope counts A2, B1, C2. Project identity uses the remote when present.
  MCP's caller-supplied project path is looked up among known stored paths;
  an unrecorded C path returns0 despite CLI C sharing A's remote identity.
- B's default offline search0, explicitly requesting A returns1, and get_memory
  by A's ID succeeds from B. Project scoping is a search filter, not an ACL.
  Nested A/src matches A; C does not match the stored A path.
- An approved candidate cannot be approved again with new body; rejected
  candidates cannot be approved. Review edits must happen while pending.
- `beacon memory delete <id>` is not supported in1.3.68: it prints help and
  exits0 while leaving the item. MCP delete_memory returns unknown-tool error.
  Do not treat process exit0 as proof that memory was erased.
- Approving a replacement then superseding the old candidate hides old memory
  from active search/get. SQLite still has4 memory rows,1 superseded. This is
  logical replacement, not physical deletion or erasure of the original trace.
- Store mode was0600. This does not turn project filters into per-client
  permissions. Use separate stores/trust boundaries where that is required.

The original runtime log also includes OS user/host metadata and absolute
project paths even with a fake HOME. Original DB/log stay in work only.
Published result.json, commands-redacted.json and runtime-redacted.jsonl
replace run/binary paths with$RUN/$BIN and host/user identifiers with synthetic
labels. Fields marked redacted are not a byte-for-byte raw audit log.
The actual prompt/reply content is wholly synthetic.

MCP local memory methods were tested over stdio. The11 advertised tools also
include activity and Intel features; those external/intel capabilities and
normal daemon collection were not invoked. The repository's interactive
installer can configure cloud forwarding/skills/MCP; this replay never runs it.

verify PASS means these limited observations (including failures) reproduced.
It is not evidence of automatic learning quality, actual app recall, live
background capture, multi-user authorization, physical erasure, or network
packet isolation. No paid API, new keys or global settings are needed here.
