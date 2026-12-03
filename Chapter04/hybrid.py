"""Listing 4.1: hybrid retrieval with reciprocal rank fusion.
Lexical (BM25) and dense rankings are fused by rank, so neither
retriever's score scale has to be calibrated against the other."""
from textutil import BM25, embed, cosine, load_docs

DOCS = load_docs()
BM = BM25(DOCS)
VECS = [embed(d["text"]) for d in DOCS]

def lexical(query, k):
    scores = [(BM.score(query, i), i) for i in range(len(DOCS))]
    ranked = sorted(scores, key=lambda x: (-x[0], x[1]))
    return [i for s, i in ranked[:k] if s > 0]

def dense(query, k):
    q = embed(query)
    scores = [(cosine(q, v), i) for i, v in enumerate(VECS)]
    ranked = sorted(scores, key=lambda x: (-x[0], x[1]))
    return [i for s, i in ranked[:k] if s > 0]

def rrf(rankings, k=60):
    fused = {}
    for ranking in rankings:
        for rank, i in enumerate(ranking, start=1):
            fused[i] = fused.get(i, 0) + 1 / (k + rank)
    return sorted(fused, key=fused.get, reverse=True)

def hybrid(query, k=5):
    return rrf([lexical(query, k * 2), dense(query, k * 2)])[:k]

if __name__ == "__main__":
    for q in ("What does error E-4410 at sign-in mean?",
              "Can I connect from home?"):
        print(q)
        for name, fn in (("lexical", lexical), ("dense", dense),
                         ("hybrid", hybrid)):
            top = [DOCS[i]["id"] for i in fn(q, 3)]
            print(f"  {name:8} {top}")
