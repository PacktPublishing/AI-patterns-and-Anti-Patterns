# Chapter 3: Data Pipeline Patterns

Four listings, plain Python 3.10+, standard library only, no API key needed.
Run each from this folder; sample inputs live in `samples/`.

| Listing | File | What it shows |
|---|---|---|
| 3.1 | ingest.py | Typed partitioning: elements with type, section path, source hash, ACL, timestamp |
| 3.2 | chunker.py | Fixed-size versus structure-aware chunking of the same policy page |
| 3.3 | index_audit.py | Embedding-version and freshness audit: old model, stale, orphaned, missing |
| 3.4 | redact.py | PII redaction at ingestion with typed placeholders, including its mistakes |

Run: `python ingest.py`, `python chunker.py`, `python index_audit.py`, `python redact.py`.

The regular expressions in `redact.py` are a teaching baseline, not a production
PII detector, and the sample output shows why: an order number is redacted as a
phone number (a false positive that destroys a useful search key) and an employee
number passes through (a miss). For production detection, see Presidio
(https://presidio.dataprivacystack.org/).
