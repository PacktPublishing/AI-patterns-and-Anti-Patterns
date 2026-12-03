"""Listing 3.1: typed partitioning with metadata. Splits a source
document into typed elements and stamps each with provenance."""
import hashlib, re
from datetime import datetime, timezone

def partition(text, source, acl):
    elements, path = [], []
    doc_hash = hashlib.sha256(text.encode()).hexdigest()[:12]
    for block in re.split(r"\n\s*\n", text.strip()):
        if block.startswith("#"):
            level = len(block) - len(block.lstrip("#"))
            path = path[:level - 1] + [block.lstrip("# ").strip()]
            kind = "title"
        elif block.startswith("|"):
            kind = "table"
        elif block.startswith("!["):
            kind = "image"
        else:
            kind = "paragraph"
        elements.append({
            "type": kind, "text": block,
            "section": " > ".join(path), "source": source,
            "source_hash": doc_hash, "acl": acl,
            "ingested_at": datetime.now(timezone.utc).isoformat(),
        })
    return elements

if __name__ == "__main__":
    doc = open("samples/leave_policy.md").read()
    for e in partition(doc, "hr/leave_policy.md", ["all-staff"]):
        print(f'{e["type"]:9} {e["section"][:28]:28} '
              f'{e["text"][:22]!r}')
