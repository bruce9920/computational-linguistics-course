"""Day 03: a small, reproducible corpus experiment (synthetic teaching data)."""
import csv
import random
from collections import Counter, defaultdict
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "datasets" / "day03_demo.csv"
GENRES = ("news", "academic", "social")
LABELS = ("POS", "NEG")

def read_corpus(path=DATA):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    needed = {"doc_id", "source_id", "genre", "text", "annotator_a", "annotator_b"}
    if not rows or not needed.issubset(rows[0]):
        raise ValueError("Missing or empty corpus columns")
    if len({r["doc_id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate document ID")
    if any(not r["text"].strip() or r["genre"] not in GENRES or
           r["annotator_a"] not in LABELS or r["annotator_b"] not in LABELS
           for r in rows):
        raise ValueError("Invalid genre, label or empty text")
    return rows

def stratified_sample(rows, per_genre=2, seed=2026):
    rng = random.Random(seed)
    groups = defaultdict(list)
    for row in rows:
        groups[row["genre"]].append(row)
    if any(len(groups[g]) < per_genre for g in GENRES):
        raise ValueError("Insufficient rows in a stratum")
    return [r for g in GENRES for r in rng.sample(groups[g], per_genre)]

def cohen_kappa(a, b):
    if not a or len(a) != len(b) or set(a+b).difference(LABELS):
        raise ValueError("Invalid annotation sequences")
    ca, cb, n = Counter(a), Counter(b), len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum(ca[label] * cb[label] for label in LABELS) / (n*n)
    if pe == 1:
        raise ValueError("Kappa undefined: expected agreement is one")
    return po, pe, (po - pe) / (1 - pe)

def split_by_source(rows, seed=2026):
    groups = sorted({r["source_id"] for r in rows})
    if len(groups) < 2:
        raise ValueError("Need at least two sources")
    rng = random.Random(seed)
    rng.shuffle(groups)
    n_test = max(1, round(len(groups)*.25))
    test_sources = set(groups[:min(n_test, len(groups)-1)])
    return ([r for r in rows if r["source_id"] not in test_sources],
            [r for r in rows if r["source_id"] in test_sources])

if __name__ == "__main__":
    rows = read_corpus()
    print("Genre counts:", dict(Counter(r["genre"] for r in rows)))
    print("Sample:", [r["doc_id"] for r in stratified_sample(rows)])
    po, pe, k = cohen_kappa([r["annotator_a"] for r in rows],
                             [r["annotator_b"] for r in rows])
    print(f"Po={po:.3f}; Pe={pe:.3f}; Kappa={k:.3f}")
    train, test = split_by_source(rows)
    assert {r["source_id"] for r in train}.isdisjoint({r["source_id"] for r in test})
    print(f"Train={len(train)}, test={len(test)}")
