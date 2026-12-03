# Chapter 4: Retrieval and RAG Patterns

Four listings, plain Python 3.10+, standard library only. Every listing runs
offline against a small knowledge base in `samples/`. Set `OPENAI_API_KEY`
(and optionally `MODEL_NAME`) to swap the stand-in embedder and answer
generator for real models; see `.env.example`.

| Listing | File | What it shows |
|---|---|---|
| 4.1 | hybrid.py | Lexical (BM25) and dense retrieval fused with reciprocal rank fusion |
| 4.2 | context_budget.py | Rerank, drop superseded and duplicate sources, fill a context budget, edge placement |
| 4.3 | retrieval_gate.py | Skip retrieval for small talk and user-supplied text; rewrite follow-ups |
| 4.4 | rag_diagnose.py | Localize each failing eval case to a failure point (Barnett et al., 2024) |

Support files (not listings): `textutil.py` (tokenizer, BM25, stand-in dense
embedder), `llm.py` (answer generation), `samples/docs.json`,
`samples/eval_cases.json`, `samples/traffic.txt`.

The stand-in embedder deliberately reproduces two documented behaviors of dense
retrieval: it matches paraphrases through shared concepts, and it is weak on
exact identifiers such as error codes. The stand-in generator picks the context
sentence that best overlaps the question, so a stale source that matches the
question's wording wins over the current one. Both are teaching devices, not
models.

Run: `python hybrid.py`, `python context_budget.py`, `python retrieval_gate.py`,
`python rag_diagnose.py -v`.
