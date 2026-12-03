"""Support code (not a listing): answer generation. Offline, a
stub picks the context sentence that best overlaps the question,
which reproduces a real failure: when two sources disagree, the
better-matching one wins, whether or not it is current. Set
OPENAI_API_KEY (and optionally MODEL_NAME) to use a real model."""
import os, re
from textutil import tokens

def answer(question, context_docs):
    if os.environ.get("OPENAI_API_KEY"):
        from openai import OpenAI
        ctx = "\n\n".join(d["text"] for d in context_docs)
        r = OpenAI().chat.completions.create(
            model=os.environ.get("MODEL_NAME", "gpt-4o-mini"),
            messages=[{"role": "user", "content":
                       f"Answer only from this context.\n\n{ctx}"
                       f"\n\nQuestion: {question}"}])
        return r.choices[0].message.content
    q = set(tokens(question))
    sentences = [s for d in context_docs
                 for s in re.split(r"(?<=\.)\s+", d["text"])]
    if not sentences:
        return "I don't know."
    return max(sentences, key=lambda s: len(q & set(tokens(s))))
