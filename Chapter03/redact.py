"""Listing 3.4: PII redaction at ingestion, before chunking and
embedding. Typed placeholders keep the text useful downstream."""
import re

PATTERNS = {
    "CARD": r"\b(?:\d[ -]?){12,15}\d\b",
    "EMAIL": r"[\w.+-]+@[\w-]+\.[\w.]+",
    "PHONE": r"\+?\d[\d ()-]{7,}\d",
}

def luhn_ok(digits):
    d = [int(c) for c in digits][::-1]
    odd = sum(sum(divmod(2 * x, 10)) for x in d[1::2])
    return (sum(d[0::2]) + odd) % 10 == 0

def redact(text):
    counts = {}
    def replacer(kind):
        def repl(m):
            digits = re.sub(r"\D", "", m[0])
            if kind == "CARD" and not luhn_ok(digits):
                return m[0]
            counts[kind] = counts.get(kind, 0) + 1
            return f"[{kind}]"
        return repl
    for kind, pattern in PATTERNS.items():
        text = re.sub(pattern, replacer(kind), text)
    return text, counts

for ticket in open("samples/tickets.txt").read().split("\n---\n"):
    clean, found = redact(ticket)
    print(found)
    print("   ", clean.strip()[:58])
