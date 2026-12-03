"""Listing 3.3: index freshness and embedding-version audit.
Compares what the index holds with what the sources say today."""
import json
from collections import Counter

EXPECTED_MODEL = "embed-v3"

def audit(index, sources):
    indexed = {}
    for r in index:
        indexed.setdefault(r["doc_id"], set())
        indexed[r["doc_id"]].add(r["source_hash"])
    stale, orphaned = set(), set()
    for doc_id, hashes in indexed.items():
        src = sources.get(doc_id)
        if src is None or src["deleted"]:
            orphaned.add(doc_id)
        elif hashes != {src["hash"]}:
            stale.add(doc_id)
    missing = {d for d, s in sources.items()
               if not s["deleted"] and d not in indexed}
    models = Counter(r["embed_model"] for r in index)
    return models, stale, orphaned, missing

index = json.load(open("samples/index_manifest.json"))
sources = json.load(open("samples/source_catalog.json"))
models, stale, orphaned, missing = audit(index, sources)
old = sum(n for m, n in models.items() if m != EXPECTED_MODEL)
print(f"chunks on an old embedding model: {old}/{len(index)}")
print(f"stale    : {sorted(stale)}")
print(f"orphaned : {sorted(orphaned)}")
print(f"missing  : {sorted(missing)}")
