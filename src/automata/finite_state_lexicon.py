"""A token-level finite-state recognizer for a tiny word list.

Accepted forms: cat, cats, dog, dogs, book, books.
The stem is treated as one lexical input symbol; this is a teaching model,
not a character-level English morphology analyzer.
"""
from __future__ import annotations

STEMS = {"cat", "dog", "book"}


def recognize(word: str) -> tuple[bool, list[str], str]:
    value = word.strip().lower()
    trace = ["q0: start"]
    stem = next((item for item in STEMS if value.startswith(item)), None)

    if stem is None:
        return False, trace, "No known stem transition from q0."

    remainder = value[len(stem):]
    trace.append(f"q1: recognized stem {stem!r} (accepting state)")

    if remainder == "":
        return True, trace, "Accepted at q1: bare stem."
    if remainder == "s":
        trace.append("q2: consumed optional suffix 's' (accepting state)")
        return True, trace, "Accepted at q2: plural form."
    return False, trace, f"Rejected: unexpected remainder {remainder!r}."


if __name__ == "__main__":
    for example in ["cat", "cats", "dog", "dogs", "book", "books", "dogss"]:
        accepted, states, message = recognize(example)
        print(f"{example:8} {'ACCEPT' if accepted else 'REJECT'}")
        print("  " + " -> ".join(states))
        print("  " + message)
