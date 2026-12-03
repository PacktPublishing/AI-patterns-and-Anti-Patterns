"""Listing 4.4: localize RAG failures to a pipeline stage. Each
eval case is traced through index, retrieval, context, and answer,
and the first stage that loses the expected source or fact is
reported, using the failure points of Barnett et al. (2024)."""
import json, sys
from collections import Counter
from hybrid import DOCS, dense, hybrid
from context_budget import fill_budget
from llm import answer

def naive(q):            # dense top-4, stuffed in rank order
    docs = [DOCS[i] for i in dense(q, 4)]
    kept, used = [], 0
    for d in docs:
        used += len(d["text"].split())
        if used > 45:
            break
        kept.append(d)
    return docs, kept

def improved(q):         # hybrid, rerank, budget, filters
    docs = [DOCS[i] for i in hybrid(q, 6)]
    return docs, fill_budget(q, docs)[0]

def diagnose(case, pipeline):
    retrieved, context = pipeline(case["q"])
    ids = lambda ds: {d["id"] for d in ds}
    if case["doc"] not in ids(DOCS):
        return "FP1 missing content"
    if case["doc"] not in ids(retrieved):
        return "FP2 missed top-ranked"
    if case["doc"] not in ids(context):
        return "FP3 not in context"
    reply = answer(case["q"], context).lower()
    if case["answer"].lower() not in reply:
        return "FP4 not extracted"
    return "pass"

cases = json.load(open("samples/eval_cases.json"))
for name, pipe in (("naive", naive), ("improved", improved)):
    r = Counter(diagnose(c, pipe) for c in cases)
    fails = " ".join(f"{k.split()[0]}={v}"
                     for k, v in sorted(r.items()) if k != "pass")
    print(f"{name:8} pass {r['pass']}/{len(cases)}  {fails}")
if "-v" in sys.argv:
    for c in cases:
        before, after = diagnose(c, naive), diagnose(c, improved)
        print(f"{before:22} {after:22} {c['q'][:20]}")
