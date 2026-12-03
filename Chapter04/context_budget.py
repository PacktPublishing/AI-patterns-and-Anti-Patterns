"""Listing 4.2: rerank, then fill a context budget. Candidates
are rescored against the query, superseded and duplicate sources
are dropped, and the best chunks go to the edges of the context,
where models attend most."""
from textutil import BM25, embed, cosine, tokens

def rerank(query, docs):
    if not docs:
        return []
    bm, q = BM25(docs), embed(query)
    def score(i):   # stand-in for a cross-encoder reranker
        dense = cosine(q, embed(docs[i]["text"]))
        return bm.score(query, i) + 3 * dense
    return [docs[i] for i in sorted(range(len(docs)), key=score,
                                    reverse=True)]

def fill_budget(query, candidates, budget=60):
    kept, used, seen = [], 0, set()
    for d in rerank(query, candidates):
        cost = len(tokens(d["text"]))
        if d.get("status") == "superseded" or d["text"] in seen:
            continue
        if used + cost > budget:
            continue
        kept.append(d); used += cost; seen.add(d["text"])
    if len(kept) > 2:   # best first, second best last
        kept = [kept[0]] + kept[2:] + [kept[1]]
    return kept, used

if __name__ == "__main__":
    from hybrid import DOCS, hybrid
    q = "How many days of annual leave after 3 years of service?"
    cands = [DOCS[i] for i in hybrid(q, 6)]
    kept, used = fill_budget(q, cands)
    for d in cands:
        print(f"{d['id']:16}", "kept" if d in kept else "dropped")
    print(f"tokens used: {used}")
