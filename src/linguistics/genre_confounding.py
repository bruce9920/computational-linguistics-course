"""Day 01: genre confounding in weighted average sentence length.

The means are invented for teaching; NOT real measurements.
"""
GENRE_MEANS = {
    "museum_a": {"exhibits": 24., "visitor_info": 12.},
    "museum_b": {"exhibits": 26., "visitor_info": 14.},
}
DESIGNS = {
    "unmatched": {
        "museum_a": {"exhibits": 2, "visitor_info": 8},
        "museum_b": {"exhibits": 8, "visitor_info": 2},
    },
    "matched": {
        "museum_a": {"exhibits": 5, "visitor_info": 5},
        "museum_b": {"exhibits": 5, "visitor_info": 5},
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
    museum_a = weighted_mean("museum_a", DESIGNS[design]["museum_a"])
    museum_b = weighted_mean("museum_b", DESIGNS[design]["museum_b"])
    return {"museum_a": museum_a, "museum_b": museum_b, "difference": museum_b - museum_a}

if __name__ == "__main__":
    for name in DESIGNS:
        print(name, comparison(name))
