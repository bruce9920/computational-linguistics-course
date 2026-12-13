from collections import Counter

# 输入已经分词。标签借用 UD 的 UPOS，词典和规则是教学用的。
sentence = "they saw cities"
lexicon = {
    "they": [("they", "PRON", "")],
    "the": [("the", "DET", "")],
    "city": [("city", "NOUN", "Number=Sing")],
    "box": [("box", "NOUN", "Number=Sing")],
    "cat": [("cat", "NOUN", "Number=Sing")],
    "saw": [("see", "VERB", "Tense=Past"), ("saw", "NOUN", "Number=Sing")],
    "went": [("go", "VERB", "Tense=Past")],
    "sleep": [("sleep", "VERB", "")],
}
# 后缀规则产生候选。已知词根验证可以排除部分伪切分。
suffix_rules = (("ies", "y"), ("es", ""), ("s", ""))


def candidates(token):
    forms = list(lexicon.get(token, []))
    for suffix, ending in suffix_rules:
        if token.endswith(suffix):
            lemma = token[:-len(suffix)] + ending
            if any(tag == "NOUN" for _, tag, _ in lexicon.get(lemma, [])):
                forms.append((lemma, "NOUN", "Number=Plur"))
    return forms or [(token, "X", "")]


def analyze(text):
    previous_tag = ""
    rows = []
    for word in text.lower().split():
        options = candidates(word)
        preferred = {"DET": "NOUN", "PRON": "VERB"}.get(previous_tag)
        selected = next((row for row in options if row[1] == preferred), options[0])
        lemma, previous_tag, features = selected
        rows.append((word, lemma, previous_tag, features or "_"))
    return rows


print("词形\t词元\t词性\t特征")
for row in analyze(sentence):
    print("\t".join(row))

# 三句教学对照例，参考标签由人工写定。
gold = [("they saw cities", ["PRON", "VERB", "NOUN"]),
        ("the saw", ["DET", "NOUN"]),
        ("they sleep", ["PRON", "VERB"])]
results = Counter()
for text, tags in gold:
    for row, tag in zip(analyze(text), tags, strict=True):
        results["正确" if row[2] == tag else "错误"] += 1
print(f"教学对照集词性准确率：{results['正确']}/{sum(results.values())}")
