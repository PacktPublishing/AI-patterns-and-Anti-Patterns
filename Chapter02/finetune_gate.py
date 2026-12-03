"""Listing 2.3: the fine-tuning gate. Runs a prompting baseline
over the eval set and reports the pass rate you must fail
before fine-tuning is on the table."""
import json
from llm import complete

THRESHOLD = 0.90  # prompting below this opens the gate

def run_baseline(cases, system_prompt):
    failures = []
    for case in cases:
        answer = complete(case["input"], system=system_prompt)
        if case["expected"].lower() not in answer.lower():
            failures.append({"input": case["input"],
                             "expected": case["expected"],
                             "got": answer})
    return 1 - len(failures) / len(cases), failures

cases = json.load(open("eval_cases.json"))
prompt_v1 = open("prompts/triage_v1.txt").read()
pass_rate, failures = run_baseline(cases, prompt_v1)
print(f"baseline: {pass_rate:.1%} on {len(cases)} cases")

if pass_rate >= THRESHOLD:
    print("gate closed: prompting meets the bar, no fine-tuning")
else:
    print("gate open only if failures are about form, not facts:")
    for f in failures[:5]:
        print(f"  expected {f['expected']!r}, got {f['got']!r}"
              f"  <- {f['input'][:50]}")
