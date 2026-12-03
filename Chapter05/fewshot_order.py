"""Listing 5.4: measure few-shot order sensitivity. The same four
examples are tried in every order against the same eval cases;
the spread between the best and worst order is the brittleness
you are shipping if you never test it."""
import json
from itertools import permutations
from statistics import mean
from llm import complete

data = json.load(open("samples/fewshot.json"))
examples = [tuple(e) for e in data["examples"]]

def build(examples, ticket):
    shots = "\n\n".join(f"Ticket: {t}\nQueue: {q}"
                        for t, q in examples)
    return (f"Route the ticket to a queue.\n\n{shots}\n\n"
            f"Ticket: {ticket}\nQueue:")

def accuracy(examples):
    hits = [complete(build(examples, t)).strip() == q
            for t, q in data["cases"]]
    return sum(hits) / len(hits)

scores = {order: accuracy(order)
          for order in permutations(examples)}
worst = min(scores, key=scores.get)
best = max(scores, key=scores.get)
print(f"{len(scores)} orders: min {scores[worst]:.0%}, "
      f"mean {mean(scores.values()):.0%}, max {scores[best]:.0%}")
print("worst order ends with:", worst[-1][0])
print("best order ends with: ", best[-1][0])
