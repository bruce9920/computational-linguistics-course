from collections import defaultdict

sentence = "I saw the student with a telescope"
lexicon = {
    "I": "NP", "saw": "V", "the": "Det", "a": "Det",
    "student": "N", "telescope": "N", "with": "P",
}
rules = [
    ("S", "NP", "VP"), ("VP", "V", "NP"), ("NP", "Det", "N"),
    ("PP", "P", "NP"), ("VP", "VP", "PP"), ("NP", "NP", "PP"),
]


def cky(words):
    # 区间右端点不包含在内。一个类别可以对应多棵子树。
    chart = defaultdict(lambda: defaultdict(list))
    for index, word in enumerate(words):
        if word not in lexicon:
            raise ValueError(f"词表没有“{word}”")
        category = lexicon[word]
        chart[index, index + 1][category].append(f"({category} {word})")

    for width in range(2, len(words) + 1):
        for left in range(len(words) - width + 1):
            right = left + width
            for middle in range(left + 1, right):
                for parent, first, second in rules:
                    for a in chart[left, middle].get(first, []):
                        for b in chart[middle, right].get(second, []):
                            chart[left, right][parent].append(f"({parent} {a} {b})")
    return chart


words = sentence.split()
if not 1 <= len(words) <= 12:
    raise ValueError("输入须有 1 至 12 个已分好边界的词")
chart = cky(words)
trees = chart[0, len(words)].get("S", [])
print(f"完整 S 分析：{len(trees)} 种")
for tree in trees:
    print(tree)
print("非空区间与可用类别：")
for (left, right), categories in sorted(chart.items()):
    if categories:
        print(f"[{left}, {right}) {' '.join(words[left:right])}：{', '.join(categories)}")
