# SkillOpt reproduction inputs

Use Python 3.10+ and a local checkout of microsoft/SkillOpt at commit `1729976294d07511131d391063da5fce22353d60` (0.2.0). These scripts exercise `skillopt_sleep`; they are not the research trainer or a reproduction of paper benchmark accuracy.

```sh
python3 site/examples/skillopt/mock_flow.py --repo repos/skillopt --out work/skillopt/repro-mock
python3 site/examples/skillopt/gate_cases.py --repo repos/skillopt
```

The mock output directory must be new/empty. `mock_flow.py` creates its own HOME, TMPDIR, state and throwaway project, supplies six synthetic train/val/test records, checks overlapping versus disjoint input, stages a proposal, adopts it **only in the throwaway project**, and runs again. It never harvests real transcripts or schedules work. The fixed mock backend returns reference strings based on rule tags; its score increase is not an LLM result. `gate_cases.py` uses scripted scores to demonstrate how aggregate improvement differs from per-task no-regression.

If an Ollama server is **already running** on `127.0.0.1:11434` with `qwen3:8b` **already installed**, the small real-model experiment is:

```sh
python3 site/examples/skillopt/local_small.py --repo repos/skillopt --out work/skillopt/repro-local
```

It does not start a server or pull a model. It refuses an absent model and bypasses HTTP proxies for the loopback endpoint. It sends only six synthetic change-classification tasks, the trial skill and training feedback to that local server. It uses a custom `Backend` adapter plus SkillOpt's real consolidation/replay/gate; this adapter is Fieldbook code, not a built-in Ollama backend. The model rewrites one policy inside the protected learned block, validation gates it, and held-out test tasks are scored afterwards. The judge requires the entire response to parse as JSON and match the expected `kind`/`risk`; the target request does not force JSON mode. Sampling is temperature 0, seed 42, think false, max 256 output tokens. One small run cannot establish general optimization gains, and a deliberately weak prose baseline makes this primarily an output-contract experiment. No live skill is adopted in this local-model script.

All prompts, raw replies, model digest, scores and counts are saved under `--out`. Model/token counts are local inference counts and are separate from the coding assistant's account budget. No API key or external paid service is needed.
