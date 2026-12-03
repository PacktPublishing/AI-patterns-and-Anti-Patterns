# Chapter 5: Prompting Patterns

Four listings, plain Python 3.10+, standard library only. Every listing runs
offline; set `OPENAI_API_KEY` (and optionally `MODEL_NAME`) to run against a
real model, see `.env.example`.

| Listing | File | What it shows |
|---|---|---|
| 5.1 | structured_output.py | JSON output validated against a schema, with a bounded repair loop |
| 5.2 | prompt_registry.py | Prompts as versioned files with front matter, environment labels, strict rendering, and a fingerprint |
| 5.3 | prompt_gate.py | Eval gate: promote or block a prompt version against the current one |
| 5.4 | fewshot_order.py | Few-shot order sensitivity across all 24 orderings of four examples |

Support files (not listings): `llm.py` (the model), `prompts/` (three versions of
a triage prompt and `labels.json`), `samples/triage_cases.json`,
`samples/fewshot.json`.

Offline, `llm.py` is a stub that reproduces three documented behaviors so the
listings measure something: it follows routing rules written in the prompt and
lets the later rule win when two conflict; with no matching rule it copies the
label of the last few-shot example (recency bias, Zhao et al., 2021); and its
first JSON reply arrives wrapped in prose and a code fence. It is a teaching
device, not a model; the numbers it produces illustrate the method, not any
real model's accuracy.

Run:
```
python structured_output.py
python prompt_registry.py
python prompt_gate.py production staging    # 1.7 -> 2.0: PROMOTE
python prompt_gate.py staging candidate     # 2.0 -> 2.1: BLOCK
python fewshot_order.py
```
