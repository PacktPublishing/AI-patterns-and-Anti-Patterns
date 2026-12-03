"""Listing 2.2: a minimal difficulty router. Easy requests go
to a small model, hard ones to a frontier model; every call
is logged with its cost."""
from llm import complete, cost_of, calls

SMALL, LARGE = "small-model", "frontier-model"
HARD_SIGNALS = ("compare", "why", "across", "trade-off",
                "step by step")

def difficulty(request: str) -> str:
    long_request = len(request.split()) > 120
    text = request.lower()
    reasoning = any(signal in text for signal in HARD_SIGNALS)
    return "hard" if long_request or reasoning else "easy"

def route(request: str) -> str:
    model = LARGE if difficulty(request) == "hard" else SMALL
    return complete(request, model=model)

requests = (
    ["What is your refund window?"] * 70
    + ["Where is my order? Tracking says delivered."] * 25
    + ["Compare the trade-offs of the two shipping plans across "
       "regions and explain why."] * 5
)
for request in requests:
    route(request)

log = calls()
share_small = sum(c["model"] == SMALL for c in log) / len(log)
all_frontier = [dict(c, model=LARGE) for c in log]
print(f"routed to small model: {share_small:.0%} of requests")
print(f"cost routed: ${cost_of(log):.4f}")
print(f"cost if all frontier: ${cost_of(all_frontier):.4f}")
