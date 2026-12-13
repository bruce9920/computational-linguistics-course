from collections import Counter
from math import isfinite, log2

training = ["我 喝 茶", "我 喝 茶", "我 喝 水", "你 喝 水", "你 泡 茶"]
test_sentence = "我 泡 茶"
k = 1.0
bigram_weight = 0.75
START, END = "<s>", "</s>"

if not isfinite(k) or k <= 0:
    raise ValueError("k 必须是有限的正数")
if not 0 <= bigram_weight <= 1:
    raise ValueError("二元权重必须在 0 到 1 之间")

unigrams, histories, bigrams = Counter(), Counter(), Counter()
for sentence in training:
    tokens = [START, *sentence.split(), END]
    for history, word in zip(tokens, tokens[1:]):
        unigrams[word] += 1
        histories[history] += 1
        bigrams[history, word] += 1

vocabulary = set(unigrams)
if not set(test_sentence.split()) <= vocabulary - {END}:
    raise ValueError("请输入训练词表中的词，并用空格标明边界")
token_total = sum(unigrams.values())


def add_k(history, word):
    numerator = bigrams[history, word] + k
    denominator = histories[history] + k * len(vocabulary)
    return numerator / denominator


def interpolate(history, word):
    lower = unigrams[word] / token_total
    if histories[history] == 0:
        return lower
    higher = bigrams[history, word] / histories[history]
    return bigram_weight * higher + (1 - bigram_weight) * lower


def mle(history, word):
    return bigrams[history, word] / histories[history] if histories[history] else None


tokens = [START, *test_sentence.split(), END]
print(f"预测词表大小：{len(vocabulary)}")
for label, score in [("频率估计", mle), ("加法平滑", add_k), ("线性插值", interpolate)]:
    print(f"\n{label}")
    probabilities = []
    for history, word in zip(tokens, tokens[1:]):
        probability = score(history, word)
        probabilities.append(probability)
        value = "未定义" if probability is None else f"{probability:.4f}"
        print(f"  {history} → {word}：{value}")
    if any(value is None for value in probabilities):
        print("  缺少上下文计数，无法计算困惑度")
    elif 0 in probabilities:
        print("  困惑度：无穷大")
    else:
        loss = -sum(log2(value) for value in probabilities) / len(probabilities)
        print(f"  困惑度：{2 ** loss:.4f}")
