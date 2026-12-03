"""Listing 2.4: the model scorecard as data. Weighted scoring
across the five axes so the choice is arguable and repeatable."""
WEIGHTS = {"capability": 0.30, "cost": 0.25, "latency": 0.20,
           "hosting": 0.15, "modality": 0.10}

CANDIDATES = {
    "hosted frontier":
        {"capability": 5, "cost": 2, "latency": 3, "hosting": 3,
         "modality": 5},
    "small open-weight, self-hosted":
        {"capability": 3, "cost": 5, "latency": 5, "hosting": 5,
         "modality": 2},
}

def score(candidate: dict) -> float:
    assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9, "weights != 1"
    return sum(WEIGHTS[a] * candidate[a] for a in WEIGHTS)

ranked = sorted(CANDIDATES, key=lambda n: score(CANDIDATES[n]),
                reverse=True)
for name in ranked:
    print(f"{score(CANDIDATES[name]):.2f}  {name}")
print(f"chosen for this workload: {ranked[0]}")
