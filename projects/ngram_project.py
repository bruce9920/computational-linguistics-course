from collections import Counter
from math import exp, log

# 每行：集合、通知组 ID、已分词的通知。语料为课程自拟。
DATA = """train A 阅览室 周一 开放
train A 阅览室 周二 开放
train B 体育馆 周三 闭馆
train B 体育馆 周四 闭馆
train C 讲座 周五 举行
train D 展览 周六 开幕
train E 阅览室 上午 开放
train F 体育馆 下午 开放
train G 讲座 下午 举行
dev H 阅览室 周日 开放
dev I 展览 上午 举行
test J 体育馆 周六 闭馆
test J 体育馆 周日 闭馆
test K 讲座 上午 举行
test L 校车 周五 停运
test M 阅览室 下午 闭馆"""
splits = {name: [] for name in ("train", "dev", "test")}
groups = {}
for line in DATA.splitlines():
    split, group, *words = line.split()
    if groups.setdefault(group, split) != split:
        raise ValueError("同一通知组跨集合")
    splits[split].append(words)

frequency = Counter(word for row in splits["train"] for word in row)
vocab = {word for word, count in frequency.items() if count >= 2}
vocab.update(("<UNK>", "</s>"))


def events(rows):
    for row in rows:
        targets = [word if word in vocab else "<UNK>" for word in row]
        targets.append("</s>")
        yield from zip(["<s>"] + targets[:-1], targets)


training = list(events(splits["train"]))
words = Counter(word for _, word in training)
contexts = Counter(prev for prev, _ in training)
pairs = Counter(training)


def probability(order, alpha, prev, word):
    if order == 1:
        count, total = words[word], len(training)
    else:
        count, total = pairs[prev, word], contexts[prev]
    return (count + alpha) / (total + alpha * len(vocab))


def perplexity(order, alpha, sample):
    losses = [-log(probability(order, alpha, prev, word)) for prev, word in sample]
    return exp(sum(losses) / len(losses))


validation = list(events(splits["dev"]))
test = list(events(splits["test"]))
chosen = {}
for order in (1, 2):
    scores = [(perplexity(order, alpha, validation), alpha)
              for alpha in (0.1, 0.5, 1.0)]
    chosen[order] = min(scores)[1]
    print(f"{order}-gram 验证集 (困惑度, α)：{scores}")

for order, alpha in chosen.items():
    print(f"{order}-gram 测试集困惑度：{perplexity(order, alpha, test):.4f}")

print("上下文｜目标词｜Unigram｜Bigram")
for row in splits["test"]:
    print("原文：", " ".join(row))
    for prev, word in events([row]):
        first = probability(1, chosen[1], prev, word)
        second = probability(2, chosen[2], prev, word)
        print(f"{prev}｜{word}｜{first:.4f}｜{second:.4f}")
