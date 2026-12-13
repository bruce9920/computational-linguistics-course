from collections import Counter
from math import log2

# 每个空格已经标出一个词的边界。
corpus = [
    "我 喝 茶", "我 喝 茶", "我 喝 水", "你 喝 水", "你 泡 茶",
]
sentence = "我 喝 茶"
order = 2  # 1 = Unigram，2 = Bigram，3 = Trigram
START, END = "<s>", "</s>"

if order < 1:
    raise ValueError("N 至少为 1")

context_counts, ngram_counts = Counter(), Counter()


def sequence_events(text):
    tokens = [START] * (order - 1) + text.split() + [END]
    for index in range(order - 1, len(tokens)):
        history = tuple(tokens[index - order + 1:index])
        yield history, tokens[index]


for text in corpus:
    for history, word in sequence_events(text):
        context_counts[history] += 1
        ngram_counts[history, word] += 1

probabilities = []
for history, word in sequence_events(sentence):
    prefix = " ".join(history) or "无"
    total = context_counts[history]
    matches = ngram_counts[history, word]
    if total == 0:
        probabilities.append(0.0)
        print(f"上下文 {prefix} 未出现，无法估计 {word} 的条件概率")
    else:
        probabilities.append(matches / total)
        print(f"上下文 {prefix} → {word}：{matches}/{total} = {matches / total:.4f}")

if all(probabilities):
    negative_log = -sum(log2(value) for value in probabilities)
    print(f"序列概率：{2 ** (-negative_log):.6g}")
    print(f"平均损失：{negative_log / len(probabilities):.4f} bit/预测位置")
    print(f"困惑度：{2 ** (negative_log / len(probabilities)):.4f}")
else:
    print("至少一个预测位置无法得到正概率，未平滑模型无法给出有限困惑度。")
