# Chapter 2: The Decision Ladder

Four listings, plain Python, no framework. `llm.py` is the two-function client every
listing imports. Without an API key it runs a deterministic stub, so every listing executes
offline (the timings and costs printed in stub mode are placeholders); set `OPENAI_API_KEY`
(and optionally `MODEL_NAME`) to run against a real model.

| Listing | File | What it shows |
|---|---|---|
| 2.1 | rung_zero.py | The rung-zero check: lookup versus model call, measured |
| 2.2 | router.py | A difficulty router with per-request cost logging |
| 2.3 | finetune_gate.py | The fine-tuning gate: a prompting baseline over eval_cases.json |
| 2.4 | scorecard.py | The model scorecard as weighted data |

Optional: `pip install -r requirements.txt` and copy `.env.example` to `.env` (or export the two variables) to run against a real model; nothing in this folder needs it to execute.

Run: `python rung_zero.py`, `python router.py`, `python finetune_gate.py`, `python scorecard.py`.
