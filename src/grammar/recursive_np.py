"""Day 02: recursive NP groupings with a simple CFG.

Grammar: NP -> NP 的 NP | N, with N -> a noun in the lexicon.
The bracket notation records hierarchy; it is NOT a semantic parser.
"""
NOUNS = ("老师", "学生", "论文", "书籍", "观点")

def group_np(words: tuple[str, ...], association: str = "left") -> str:
    if not 2 <= len(words) <= len(NOUNS):
        raise ValueError("Use 2 to 5 nouns")
    if any(w not in NOUNS for w in words):
        raise ValueError("Unknown noun")
    if association == "left":
        expr = words[0]
        for word in words[1:]:
            expr = f"[{expr} 的 {word}]"
    elif association == "right":
        expr = words[-1]
        for word in reversed(words[:-1]):
            expr = f"[{word} 的 {expr}]"
    else:
        raise ValueError("association must be left or right")
    return expr

def surface(words: tuple[str, ...]) -> str:
    if not 2 <= len(words) <= len(NOUNS):
        raise ValueError("Use 2 to 5 nouns")
    return "的".join(words)

def rule_counts(words: tuple[str, ...]) -> dict[str, int]:
    n = len(words)
    if not 2 <= n <= len(NOUNS):
        raise ValueError("Use 2 to 5 nouns")
    return {"recursive_NP": n-1, "NP_to_N": n, "N_to_word": n}

if __name__ == "__main__":
    for count in range(2, 6):
        words = NOUNS[:count]
        print(surface(words))
        for assoc in ("left", "right"):
            print(assoc, group_np(words, assoc))
        print(rule_counts(words))
