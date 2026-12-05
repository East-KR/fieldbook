# Pocket TTS CPU replay

All audio files are **AI-generated synthetic speech**, using the official `alba` built-in preset and text authored for this experiment. No personal recording, uploaded voice sample or custom voice cloning was used. Voice attribution: Alba MacKenna, `alba-mackenna/casual`, from [Kyutai's public voice catalog](https://huggingface.co/kyutai/tts-voices), CC BY 4.0. Model weights: Kyutai Pocket TTS without voice cloning, CC BY 4.0. Code: MIT.

## Fixed environment

- Source `kyutai-labs/pocket-tts` **a228e828a41fc919ebc7db15fbb367ea7fc3c35e**, package **4.0.1**.
- Python3.12.13 / torch2.15.0 / numpy2.5.5 / tokenizers0.23.3 / scipy1.18.1 / huggingface-hub2.6.0.
- Apple M5 Pro, Darwin arm64, 48GiB host memory. CPU device, torch intra-op2/inter-op1. No GPU/MPS or quantization.
- English default config, equivalent to english_2026-10; actual fallback weights `kyutai/pocket-tts-without-voice-cloning`, revision **a7056f505a4a8ca72d8b5fb1440071d6f1a35739**. Loaded model reports has_voice_cloning=false, 109,501,826 parameters.
- Preset embeddings revision **0fc18535ef60b43603130f82832a2b6dbbe6b04b**; tokenizer revision **00eac05ed3d16bdc3f6b5d598874019c34a89214**. Weight/embedding/tokenizer blob hashes are in result.json.

## Reproduce from the Fieldbook root

```
git clone https://github.com/kyutai-labs/pocket-tts.git repos/pocket-tts
git -C repos/pocket-tts checkout a228e828a41fc919ebc7db15fbb367ea7fc3c35e
uv venv --python 3.12 work/pocket-tts/repro-venv
uv pip install --python work/pocket-tts/repro-venv/bin/python -r site/examples/pocket-tts-replay/requirements.txt
work/pocket-tts/repro-venv/bin/python -I site/examples/pocket-tts-replay/replay.py --out work/pocket-tts/repro-new
python3 -I site/examples/pocket-tts-replay/verify.py
```

The output directory must be new or empty. `requirements.txt` points the editable install at the pinned clone; run from Fieldbook root. The replay spawns its child with an isolated HOME, HF_HOME and TMPDIR, minimal PATH, no implicit HF token, telemetry opt-out and two torch threads. Public model downloads need internet on the first run. No login or license acceptance was performed; the released loader's public no-cloning fallback was used. The exact caught exception from the primary gated-weight attempt was not logged, so we do not identify its HTTP status.

The runner records each original text, normalized text chunks, seed42, first PCM delivery, total generator time, chunk arrivals, sample count, finite/peak/RMS/clipping checks and WAV hash. Each case has a30-second stop deadline; none reached it. It never plays audio on the host. `verify.py` checks the **published saved samples**, not a new run. New measurements are in the new run's result.json; numerical equality is not promised across environments.

## What the times mean

First PCM means the first generator yield after the API call starts. It excludes Python import, model loading and voice preparation. It does **not** measure sound-device output, first audible phoneme or network/browser playback. Initial model load was7.273s and preset preparation2.205s in one empty isolated HF cache. Python import time was not measured in those values.

The first short case yielded PCM after43.72ms and completed in0.165s for2.00s of audio; repeat20.65ms/0.138s. Long626-character input became4 text chunks and31.60s of audio in2.045s. RTF=generator_seconds/audio_seconds, lower is faster. All are single observations, with one short repeat, not general performance benchmarks.

`cli-check.json` records a separate CLI run using the already-filled HF cache and HF_HUB_OFFLINE=1. It exited0, wall1.868s including process/import/load, logged1.920s audio in0.144s of generation. This CLI did not set seed42 and is not an identical-output comparison to the Python cases.

## Boundaries

- Seven WAVs are PCM16, mono24kHz, nonzero finite signal, no source clipping above1.0. Signal validation is not speech intelligibility or WER evaluation.
- Korean text fed to the **English** model returned a WAV; this is not Korean support. `language=korean` raised FileNotFoundError. Other documented languages were not synthesized here.
- Empty text raised ValueError. The626-character case does not establish an unlimited-length or concurrency guarantee.
- Punctuated and unpunctuated inputs also differ in capitalization; timing/duration differences do not isolate a punctuation-only causal effect.
- The same short seed42 repeat had equal sample counts, but70 PCM16 samples differed by at most1 unit. Bit-identical reproducibility is not established.
- No ASR, listener study, custom voice cloning, real-person impersonation, server or paid API was used. Full generated audio is supplied for readers to inspect directly.
