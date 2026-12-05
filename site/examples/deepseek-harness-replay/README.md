# deepseek-harness local configuration and plugin replay

Authored synthetic two-file formatting task. No user project, account, model request or provider configuration. The plugins are our deterministic JavaScript, not generated output or autonomous agent work. MIT for these authored replay files; upstream packages retain their licenses.

Observed environment: macOS arm64, Node **24.22.3**, dsh **0.2.3-alpha.4**, Cordis **4.2.0-alpha.3**, Schemastery **3.20.0-alpha.3**, loader/include **1.2.0-alpha.3**. Published npm release and read source SHA `da0d9842537f4ce472691d53ad9467eaa5a0b0a8` are separately identified: npm metadata had no gitHead. See npm-meta.json, package-lock.json and commands.json.

Use a disposable working directory. Review formatter.mjs, consumer.mjs and diagnose.mjs first. They run with the current OS user's access. A fake HOME and a two-file list are not an OS sandbox. No global install or source postinstall is needed. The source root postinstall sets up lefthook; our published-package install skipped lifecycle scripts. Node's native-addon loader extracted a packaged native module under the replay's TMPDIR.

## Reproduce

Use an existing compatible Node, or download Node 24.22.3 for your platform from nodejs.org and check its SHASUMS256.txt. The tested node-v24.22.3-darwin-arm64.tar.gz SHA-256 was `ff6e17d4874b76d272212b908cc020d6e815fba5a6c7eaaa06add725840307fd`. Other platforms were not tested. Upstream engines are `^24.22.3 || >=26.13.1`; Node 22 and 24.18 are below this requirement.

Copy this directory locally, then set absolute paths. RUNTIME and RUN must be separate new directories. NODE_BIN is the directory containing the tested node and npm binaries. The optional existing NODE_EXTRA_CA_CERTS can be passed for the package registry's trust chain; no credential variables are forwarded.

```sh
NODE_BIN=/absolute/path/to/node/bin
RUNTIME=/absolute/path/to/empty/runtime
RUN=/absolute/path/to/new/replay-output
mkdir -p "$RUNTIME" "$RUNTIME/home" "$RUNTIME/tmp"
cp package.json package-lock.json "$RUNTIME/"
cd "$RUNTIME"
env -i PATH="$NODE_BIN:/usr/bin:/bin" HOME="$RUNTIME/home" TMPDIR="$RUNTIME/tmp" DO_NOT_TRACK=1 NODE_EXTRA_CA_CERTS="${NODE_EXTRA_CA_CERTS:-}" npm ci --ignore-scripts --no-audit --no-fund
cd /absolute/path/to/deepseek-harness-replay
python3 -I replay.py --node "$NODE_BIN/node" --runtime "$RUNTIME" --out "$RUN"
python3 -I verify.py --run "$RUN"
```

The runner clears credential variables, supplies its own HOME/DSH_HOME/TMPDIR and rejects a nonempty output folder. It dumps full harness configuration only; it does not launch the agent or web server. The schema dump loads schema modules, emits JSON and exits **1** because completeness is false. Inspect diagnostics instead of assuming no JSON was emitted. The minimal Cordis launcher loads only the three authored local plugins.

## Inputs and expected observations

Input records.json is `{"z":2,"a":1}` with no final newline. NOTES.md bytes are `# Fixture  \r\n\r\nKeep cards tidy.   \r\n`. Normalized JSON is `a` then `z`, indent 2 and a final newline. Markdown uses LF and no trailing spaces. Check mode defaults to write=false and changes no file. Write mode changes both. Repeat changes neither. Consumer-before-provider still completes through dependency injection.

`write` in result.json is an extra baseline check before `write_enabled`, not the writing step. `write_enabled` and `write_repeat` reuse that same fixture folder intentionally. Other cases get separate folders.

Missing provider leaves the consumer PENDING. `indent: wide` makes the formatter FAILED; malformed JSON `{oops` makes the consumer FAILED. All three minimal-launcher processes exited 0 without formatter-result.json and left both input hashes unchanged. diagnose.mjs uses the public fiber.await() API to expose startup errors. Our formatter plans both results before writing; this is our implementation, not a Cordis transaction guarantee. Filesystem failures during writes could still leave partial writes.

Default agent-instructions.maxBytes is 65536. Patch one replaces config with maxBytes=128 and instructionFileCandidates=[FIXTURE.md]. Patch two replaces the entire config with maxBytes=256: the previous explicit candidate list disappears. This checks merged configuration, not whether instructions reach a model.

`python3 -I verify.py` alone checks saved logs shipped here. It does not rerun dsh. `--run` checks newly generated logs. Timing fields are local one-run wall times, not a benchmark. Model quality, provider compatibility, HMR, web UI, approvals, OS isolation and long-running orchestration were not tested. Paid API calls 0, new keys 0.
