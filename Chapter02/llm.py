"""Two-function model client used by every listing in this chapter.
complete() calls whichever provider you configure; without an API key it
runs a deterministic stub so the listings execute anywhere. cost_of() prices
a call from token counts using the table below (edit to your provider)."""
import os

PRICE_PER_1K = {"small-model": 0.0002, "frontier-model": 0.0100}
_LOG = []

def complete(prompt: str, model: str = "frontier-model", system: str = "") -> str:
    tokens_in = len((system + prompt).split())
    _LOG.append({"model": model, "tokens_in": tokens_in, "tokens_out": 8})
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return _stub(prompt)
    from openai import OpenAI
    client = OpenAI(api_key=key)
    messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    resp = client.chat.completions.create(model=os.environ.get("MODEL_NAME", "gpt-4o-mini"), messages=messages)
    return resp.choices[0].message.content

def cost_of(calls=None) -> float:
    calls = calls if calls is not None else _LOG
    return sum(PRICE_PER_1K[c["model"]] * (c["tokens_in"] + c["tokens_out"]) / 1000 for c in calls)

def calls():
    return list(_LOG)

KEYWORDS = {
    "billing": ("charged", "refund", "invoice", "billed", "subscription", "vat"),
    "shipping": ("deliver", "parcel", "courier", "tracking", "address", "order", "shipping"),
    "accounts": ("password", "account", "two-factor", "login", "sign in"),
}

def _stub(prompt: str) -> str:
    p = prompt.lower()
    for queue, words in KEYWORDS.items():
        if any(w in p for w in words):
            return queue
    return "unknown"
