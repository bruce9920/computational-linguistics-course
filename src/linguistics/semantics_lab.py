from collections import Counter
from math import sqrt

# 每行是“目标词、上下文线索、出现次数”。以下数据为自拟。
cooccurrences = {
    "苹果": {"水果": 2, "甜": 1, "手机": 1},
    "梨": {"水果": 3, "甜": 1},
    "手机": {"手机": 3},
}
target = "苹果"
sentence = "我 吃 苹果"
sense_cues = {
    "水果": {"吃", "甜", "水果"},
    "电子品牌": {"手机", "系统", "发布"},
}
delivery = "小林 把 钥匙 交给 小周"


def cosine(first, second):
    length_a = sqrt(sum(n * n for n in first.values()))
    length_b = sqrt(sum(n * n for n in second.values()))
    if not length_a or not length_b:
        return None
    product = sum(value * second.get(key, 0) for key, value in first.items())
    return product / (length_a * length_b)


vector = cooccurrences.get(target, {})
for term, other in cooccurrences.items():
    if term != target:
        value = cosine(vector, other)
        print(f"{target} 与 {term}：", "无可比向量" if value is None else f"{value:.4f}")

# 线索计数基线。并列或全零时输出待判定。
words = set(sentence.split())
scores = Counter({sense: len(words & cues) for sense, cues in sense_cues.items()})
highest = max(scores.values())
winners = [sense for sense, score in scores.items() if score == highest and score]
print("义项线索：", dict(scores))
print("义项预测：", winners[0] if len(winners) == 1 else "待判定")

# 受限句式的角色抽取。用固定槽位展示谓词和参与者的区别。
tokens = delivery.split()
if len(tokens) == 5 and tokens[1] == "把" and tokens[3] == "交给":
    print(f"谓词 交给／施事 {tokens[0]}／转移物 {tokens[2]}／接收者 {tokens[4]}")
else:
    print("该句式未覆盖，未抽取角色")
