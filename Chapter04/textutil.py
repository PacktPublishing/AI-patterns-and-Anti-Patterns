"""Support code (not a listing): tokenizer, BM25, and a stand-in
dense embedder. The stand-in mimics two documented behaviors of
dense retrieval: it matches paraphrases through shared concepts,
and it is weak on exact identifiers such as error codes. Set
OPENAI_API_KEY to use a real embedding model instead."""
import json, math, os, re
from collections import Counter

STOP = set("a an and are at do does for from get gives how i "
           "in is it my of on or the to what when why with you "
           "your can much many long must after".split())
CONCEPTS = {
    "remotely": "remote", "home": "remote", "remote": "remote",
    "holiday": "leave", "vacation": "leave", "leave": "leave",
    "locked": "lock", "lock": "lock", "fast": "time",
    "long": "time", "quickly": "time", "staff": "employee",
    "employees": "employee", "employee": "employee",
    "grandparent": "family", "grandmother": "family"}

def tokens(text):
    return [t for t in re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*",
                                  text.lower()) if t not in STOP]

def load_docs(path="samples/docs.json"):
    return json.load(open(path))

class BM25:
    def __init__(self, docs, k1=1.5, b=0.75):
        self.docs, self.k1, self.b = docs, k1, b
        self.tf = [Counter(tokens(d["text"])) for d in docs]
        total = sum(sum(t.values()) for t in self.tf)
        self.avg = total / len(docs)
        df = Counter(w for t in self.tf for w in t)
        n = len(docs)
        self.idf = {w: math.log(1 + (n - f + .5) / (f + .5))
                    for w, f in df.items()}

    def score(self, query, i):
        tf, dl = self.tf[i], sum(self.tf[i].values())
        s = 0.0
        for w in tokens(query):
            f = tf.get(w, 0)
            if f:
                norm = 1 - self.b + self.b * dl / self.avg
                s += self.idf[w] * f * (self.k1 + 1) / (
                    f + self.k1 * norm)
        return s

def embed(text):
    if os.environ.get("OPENAI_API_KEY"):
        from openai import OpenAI
        r = OpenAI().embeddings.create(
            model="text-embedding-3-small", input=text)
        return dict(enumerate(r.data[0].embedding))
    vec = Counter()
    for t in tokens(text):
        if any(c.isdigit() for c in t):
            continue                      # identifier blindness
        vec[CONCEPTS.get(t, t[:5])] += 1  # crude stemming
    return vec

def cosine(a, b):
    dot = sum(v * b.get(k, 0) for k, v in a.items())
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0
