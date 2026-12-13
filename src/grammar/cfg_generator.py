"""A small recursive CFG sentence generator for Day 02.

Run:
    python src/grammar/cfg_generator.py
"""
from __future__ import annotations

import random
from typing import Dict, List

Grammar = Dict[str, List[List[str]]]

GRAMMAR: Grammar = {
    "S": [["NP", "VP"]],
    "NP": [["N"], ["ADJ", "N"]],
    "VP": [["V", "NP"]],
    "N": [["学生"], ["老师"], ["论文"], ["书籍"]],
    "V": [["阅读"], ["研究"]],
    "ADJ": [["优秀的"], ["年轻的"]],
}


def generate(symbol: str, grammar: Grammar, rng: random.Random) -> str:
    """Recursively expand a non-terminal; terminals are returned unchanged."""
    if symbol not in grammar:
        return symbol
    production = rng.choice(grammar[symbol])
    return "".join(generate(part, grammar, rng) for part in production)


def main() -> None:
    rng = random.Random(42)  # Fixed seed makes the demonstration reproducible.
    for index in range(10):
        print(f"{index + 1:02d}. {generate('S', GRAMMAR, rng)}")


if __name__ == "__main__":
    main()
