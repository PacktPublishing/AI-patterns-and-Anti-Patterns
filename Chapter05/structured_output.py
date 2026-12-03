"""Listing 5.1: structured output with validation and repair. The
reply is parsed and checked against a small schema; on failure
the model is re-asked with the exact errors, a bounded number of
times."""
import json, re
from llm import complete

SCHEMA = {"queue": {"billing", "accounts", "shipping", "legal"},
          "priority": {"low", "normal", "urgent"},
          "reason": str}
RULES = ("Tickets about charges, refunds go to billing. "
         "Tickets about login, passwords go to accounts. "
         "Tickets about delivery go to shipping.")

def validate(text):
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        return None, ["no JSON object found"]
    try:
        data = json.loads(match.group())
    except json.JSONDecodeError as e:
        return None, [f"invalid JSON: {e.msg}"]
    errors = [] if text.strip() == match.group() else [
        "text outside the JSON object"]
    for key, rule in SCHEMA.items():
        if key not in data:
            errors.append(f"missing key {key!r}")
        elif isinstance(rule, set) and data[key] not in rule:
            errors.append(f"{key!r} not in {sorted(rule)}")
    return (None if errors else data), errors

def triage(ticket, retries=2):
    prompt = (f"{RULES}\nReply with JSON only, keys: queue, "
              f"priority, reason.\nTicket: {ticket}")
    for attempt in range(1 + retries):
        data, errors = validate(complete(prompt))
        print(f"attempt {attempt + 1}: {errors or 'valid'}")
        if data:
            return data
        prompt += (f"\nYour previous reply failed validation: "
                   f"{errors}. Reply with the JSON object only."
                   f"\nTicket: {ticket}")
    raise ValueError(f"no valid output after {retries} retries")

if __name__ == "__main__":
    for key, value in triage("Charged twice, order 4410").items():
        print(f"  {key}: {value}")
