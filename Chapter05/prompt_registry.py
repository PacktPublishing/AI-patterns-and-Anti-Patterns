"""Listing 5.2: prompts as versioned artifacts. A prompt is a file
with front matter, resolved through an environment label, rendered
strictly, and fingerprinted so every call can log what it ran."""
import hashlib, json, string
from dataclasses import dataclass

@dataclass
class Prompt:
    id: str
    version: str
    meta: dict
    template: str
    sha: str

    def render(self, **values):
        # substitute() raises KeyError on any missing variable
        return string.Template(self.template).substitute(values)

def load(ref, root="prompts"):
    if "@" not in ref:              # a label, not a version
        ref = json.load(open(f"{root}/labels.json"))[ref]
    raw = open(f"{root}/{ref}.md").read()
    _, front, body = raw.split("---", 2)
    meta = dict(line.split(": ", 1)
                for line in front.strip().splitlines())
    sha = hashlib.sha256(raw.encode()).hexdigest()[:10]
    return Prompt(meta["id"], meta["version"], meta,
                  body.strip(), sha)

if __name__ == "__main__":
    p = load("production")
    print(f"{p.id}@{p.version} sha={p.sha} "
          f"owner={p.meta['owner']}")
    print(p.render(ticket="I was charged twice").splitlines()[-1])
    try:
        p.render(customer="Maria")
    except KeyError as missing:
        print("refused to render, missing variable:", missing)
