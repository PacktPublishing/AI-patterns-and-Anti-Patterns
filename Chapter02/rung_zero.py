"""Listing 2.1: the rung-zero check. One routing task solved
twice: by a lookup the codebase already has, and by a model."""
import re, time
from llm import complete, cost_of, calls

QUEUES = {"PAY": "billing", "SHP": "shipping", "ACC": "accounts"}
CODE = re.compile(r"\[(PAY|SHP|ACC)-\d+\]")

def route_by_lookup(ticket: str) -> str:
    match = CODE.search(ticket)
    return QUEUES[match.group(1)] if match else "unknown"

def route_by_model(ticket: str) -> str:
    prompt = ("Route this ticket to billing, shipping, or "
              f"accounts. Reply with one word.\n\n{ticket}")
    return complete(prompt).strip().lower()

def measure(route, tickets):
    start = time.perf_counter()
    answers = [route(t) for t in tickets]
    return answers, time.perf_counter() - start

tickets = [f"[PAY-{n}] Charged twice for order {n}"
           for n in range(200)]
lookup, t_lookup = measure(route_by_lookup, tickets)
model, t_model = measure(route_by_model, tickets)
print(f"lookup: {t_lookup * 1000:6.1f} ms, cost $0.0000, "
      f"correct {lookup.count('billing')}/200")
cost = cost_of(calls())
print(f"model : {t_model * 1000:6.1f} ms, cost ${cost:.4f}, "
      f"correct {model.count('billing')}/200")
