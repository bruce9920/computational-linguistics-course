"""Day 01: rule-based demonstration of ambiguity in Chinese segmentation.

The segmentation choices below are manually defined for teaching. They are
not outputs of a trained model or a production-grade tokenizer.
"""

AMBIGUOUS_TEXT = "乒乓球拍卖完了"
INTERPRETATIONS = {
    "shop": {
        "context": "商店里的乒乓球拍卖完了。",
        "tokens": ["乒乓球拍", "卖", "完", "了"],
        "meaning": "The table-tennis paddles have sold out.",
    },
    "auction": {
        "context": "昨晚那场乒乓球拍卖完了。",
        "tokens": ["乒乓球", "拍卖", "完", "了"],
        "meaning": "The table-tennis-ball auction has ended.",
    },
}


def analyze(context: str) -> dict[str, object]:
    """Choose an illustrative reading using explicit context keywords."""
    if "商店" in context:
        return INTERPRETATIONS["shop"]
    if "昨晚" in context or "拍卖会" in context:
        return INTERPRETATIONS["auction"]
    raise ValueError("Context is ambiguous: supply a shop or auction context.")


def main() -> None:
    print("Ambiguous text:", AMBIGUOUS_TEXT)
    for key, item in INTERPRETATIONS.items():
        print(f"\nScenario: {key}")
        print("Context:", item["context"])
        print("Segmentation:", " / ".join(item["tokens"]))
        print("Interpretation:", item["meaning"])
        assert analyze(item["context"]) == item


if __name__ == "__main__":
    main()
