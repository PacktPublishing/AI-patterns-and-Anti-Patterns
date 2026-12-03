"""Listing 5.3: an eval gate for prompt changes. The candidate
version runs against the same cases as the baseline; it is blocked
if its pass rate drops beyond a tolerance or if any critical case
that used to pass now fails."""
import json, sys
from llm import complete
from prompt_registry import load

TOLERANCE = 0.0   # no drop in overall pass rate is acceptable

def run(prompt, cases):
    return [complete(prompt.render(ticket=c["ticket"])).strip()
            == c["queue"] for c in cases]

def gate(baseline_ref, candidate_ref):
    base, cand = load(baseline_ref), load(candidate_ref)
    cases = json.load(open(base.meta["eval_suite"]))
    b, c = run(base, cases), run(cand, cases)
    rate = lambda r: sum(r) / len(r)
    broken = [x["ticket"] for x, old, new in zip(cases, b, c)
              if x["critical"] and old and not new]
    print(f"{base.version}: {rate(b):.0%}  "
          f"{cand.version}: {rate(c):.0%}")
    if rate(c) < rate(b) - TOLERANCE or broken:
        for t in broken:
            print(f"  critical regression: {t}")
        return "BLOCK"
    return "PROMOTE"

if __name__ == "__main__":
    refs = sys.argv[1:3] or ["production", "staging"]
    print(gate(*refs))
