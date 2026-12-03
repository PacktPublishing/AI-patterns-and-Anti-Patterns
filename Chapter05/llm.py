"""Support code (not a listing): the model. Offline, a stub stands
in for an LLM and reproduces three documented behaviors so the
listings have something real to measure:
  1. it follows routing rules written in the prompt, and when two
     rules conflict the later one wins (recency bias);
  2. with no matching rule it copies the label of the last
     few-shot example (recency bias, Zhao et al., 2021);
  3. its first JSON reply is wrapped in prose and a code fence.
Set OPENAI_API_KEY (and optionally MODEL_NAME) to use a real
model."""
import json, os, re

RULE = re.compile(r"tickets? (?:about|mentioning) ([a-z ,]+?) "
                  r"(?:go|goes) to (\w+)", re.I)
EXAMPLE = re.compile(r"Ticket: (.+)\nQueue: (\w+)")
COMMON = {"i", "my", "the", "a", "to", "for", "was", "is", "it",
          "of", "on", "one", "never", "please", "why", "where"}

def content_words(text):
    return set(re.findall(r"[a-z]+", text.lower())) - COMMON

def complete(prompt):
    if os.environ.get("OPENAI_API_KEY"):
        from openai import OpenAI
        r = OpenAI().chat.completions.create(
            model=os.environ.get("MODEL_NAME", "gpt-4o-mini"),
            messages=[{"role": "user", "content": prompt}])
        return r.choices[0].message.content
    ticket = prompt.rsplit("Ticket:", 1)[-1].lower()
    queue = "unknown"
    for words, target in RULE.findall(prompt):
        stems = [w.strip().rstrip("s") for w in words.split(",")]
        if any(s and s in ticket for s in stems):
            queue = target.lower()          # later rules win
    if queue == "unknown":
        for text, label in EXAMPLE.findall(prompt):
            if content_words(text) & content_words(ticket):
                queue = label
        if queue == "unknown" and EXAMPLE.findall(prompt):
            queue = EXAMPLE.findall(prompt)[-1][1]   # recency
    if "JSON" not in prompt:
        return queue
    reply = json.dumps({"queue": queue, "priority": "normal",
                        "reason": "matched routing rules"})
    if "failed validation" in prompt:
        return reply
    return f"Sure! Here is the JSON:\n```json\n{reply}\n```"
