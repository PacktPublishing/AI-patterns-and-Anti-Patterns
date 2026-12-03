"""Listing 4.3: a retrieval gate. Not every turn needs retrieval:
small talk and tasks on text the user supplied skip it, and
elliptical follow-ups are rewritten into standalone queries
before they are sent to the retriever."""
import re

SMALL_TALK = re.compile(
    r"^(hi|hello|thanks|thank you|ok|great)\b", re.I)
SUPPLIED = re.compile(
    r"^(summari[sz]e|translate|rewrite|fix)\b", re.I)
FOLLOW_UP = re.compile(r"^(and|what about|how about)\b", re.I)

def route(turn, last_question):
    if SMALL_TALK.match(turn):
        return "no_retrieval", turn
    if SUPPLIED.match(turn):
        return "no_retrieval", turn    # context is in the turn
    if FOLLOW_UP.match(turn) and last_question:
        # an LLM rewriter in production; a template here
        topic = FOLLOW_UP.sub("", turn).strip(" ?")
        base = last_question.rstrip("?")
        return "rewrite", f"{base} ({topic})?"
    return "retrieve", turn

if __name__ == "__main__":
    last, counts = None, {}
    for turn in open("samples/traffic.txt").read().splitlines():
        action, query = route(turn, last)
        counts[action] = counts.get(action, 0) + 1
        if action == "rewrite":
            print(f"rewrite: {turn}\n   ->   {query}")
        if action != "no_retrieval":
            last = query
    print(counts)
