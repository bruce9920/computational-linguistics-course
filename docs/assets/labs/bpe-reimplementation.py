"""Reimplement the word-internal merges of Sennrich et al. (2016), Algorithm 1."""
from collections import Counter

END = "</w>"
# 论文 Algorithm 1 的四个词及其频数。保留原顺序，便于复查并列。
TRAIN = [("low", 5), ("lower", 2), ("newest", 6), ("widest", 3)]
# Figure 1 的四步演示。把图中的词尾点号写成与上面相同的标记。
FIGURE_RULES = [("r", END), ("l", "o"), ("lo", "w"), ("e", "r" + END)]


def symbols(word):
    if not isinstance(word, str) or not word or any(ch.isspace() for ch in word) or END in word:
        raise ValueError("请输入单个词，不含空白或预留的词尾标记")
    return tuple(word) + (END,)


def merge(seq, pair):
    # 同一位置不能用两次：a a a 中的两对可计数，但只合并左侧一对。
    out = []
    i = 0
    while i < len(seq):
        if seq[i:i+2] == pair:
            out.append(pair[0] + pair[1])
            i += 2
        else:
            out.append(seq[i])
            i += 1
    return tuple(out)


def learn(rows, steps):
    if type(steps) is not int or steps < 0:
        raise ValueError("合并轮数应为非负整数")
    words = []
    for word, freq in rows:
        if type(freq) is not int or freq < 1:
            raise ValueError("词频应为正整数")
        words.append((symbols(word), freq))
    if not words:
        raise ValueError("需要至少一个训练词")
    history = []
    for _ in range(steps):
        counts = Counter()
        for seq, freq in words:
            for pair in zip(seq, seq[1:]):
                counts[pair] += freq
        if not counts:
            break
        # 并列取首次出现者：按词表行序，每行从左向右扫描。
        best = max(counts, key=counts.get)
        history.append((best, counts[best]))
        words = [(merge(seq, best), freq) for seq, freq in words]
    return history


def encode(word, rules):
    seq = symbols(word)
    for pair in rules:
        seq = merge(seq, pair)
    return seq


if __name__ == "__main__":
    steps = 10
    history = learn(TRAIN, steps)
    for n, ((left, right), count) in enumerate(history, 1):
        print(f"{n:02d}  {left} + {right} → {left}{right}  计数 {count}")
    rules = [pair for pair, count in history]
    for word in ("lowest", "lower"):
        print("算法 1 训练规则", word, "→", " / ".join(encode(word, rules)))
    print("图 1 给定规则 lower →", " / ".join(encode("lower", FIGURE_RULES)))
