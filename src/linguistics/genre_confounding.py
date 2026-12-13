"""Day 01: genre confounding in weighted average sentence length.

The means are invented for teaching; NOT real measurements.
"""
GENRE_MEANS = {
    "human": {"academic": 24., "news": 12.},
    "ai": {"academic": 26., "news": 14.},
}
DESIGNS = {
    "unmatched": {
        "human": {"academic": 2, "news": 8},
        "ai": {"academic": 8, "news": 2},
    },
    "matched": {
        "human": {"academic": 5, "news": 5},
        "ai": {"academic": 5, "news": 5},
    },
}

def weighted_mean(source: str, counts: dict[str, int]) -> float:
    if source not in GENRE_MEANS or not counts:
        raise ValueError("Unknown source or missing counts")
    if any(genre not in GENRE_MEANS[source] or amount < 0
           for genre, amount in counts.items()):
        raise ValueError("Invalid genre or count")
    total = sum(counts.values())
    if not total:
        raise ValueError("No documents")
    return sum(GENRE_MEANS[source][genre] * count
               for genre, count in counts.items()) / total

def comparison(design: str) -> dict[str, float]:
    if design not in DESIGNS:
        raise ValueError("Unknown design")
    human = weighted_mean("human", DESIGNS[design]["human"])
    ai = weighted_mean("ai", DESIGNS[design]["ai"])
    return {"human": human, "ai": ai, "difference": ai - human}

if __name__ == "__main__":
    for name in DESIGNS:
        print(name, comparison(name))
