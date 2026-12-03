"""Listing 3.2: fixed-size versus structure-aware chunking. The
structure-aware chunker never splits a table and prefixes every
chunk with the section path it came from."""
from ingest import partition

def fixed_chunks(text, size=40):
    words = text.split()
    return [" ".join(words[i:i + size])
            for i in range(0, len(words), size)]

def structured_chunks(elements, max_words=80):
    chunks, buf, section = [], [], None
    for e in elements:
        if e["type"] == "title":
            continue
        size = sum(len(b.split()) for b in buf)
        if buf and (e["section"] != section or
                    size + len(e["text"].split()) > max_words):
            chunks.append(f"[{section}]\n" + "\n\n".join(buf))
            buf = []
        section = e["section"]
        buf.append(e["text"])   # a table is one element: unsplit
    if buf:
        chunks.append(f"[{section}]\n" + "\n\n".join(buf))
    return chunks

doc = open("samples/leave_policy.md").read()
fixed = fixed_chunks(doc)
smart = structured_chunks(partition(doc, "hr/leave.md", ["all"]))
for name, chunks in (("fixed", fixed), ("structured", smart)):
    spread = sum("|" in c for c in chunks)
    print(f"{name:10}: {len(chunks)} chunks, table in {spread}")
print(smart[1].splitlines()[0])
