from collections import Counter
from math import exp, log

train = ["阅览室 周一 开放", "阅览室 周二 开放", "体育馆 周三 闭馆",
         "体育馆 周四 闭馆", "讲座 周五 举行", "展览 周六 开幕",
         "阅览室 上午 开放", "体育馆 下午 开放", "讲座 下午 举行"]
dev = ["阅览室 周日 开放", "展览 上午 举行"]
test = ["体育馆 周六 闭馆", "体育馆 周日 闭馆", "讲座 上午 举行",
        "校车 周五 停运", "阅览室 下午 闭馆"]
unk, end, start = "<UNK>", "</s>", "<s>"
freq = Counter(w for row in train for w in row.split())
vocab = {w for w in freq if freq[w] >= 2} | {unk, end}

def encode(row):
    return tuple(w if w in vocab else unk for w in row.split())

def events(rows):
    pairs = []
    for row in rows:
        seq = (start,) + encode(row) + (end,)
        pairs.extend(zip(seq, seq[1:]))
    return pairs

tr, va, te = map(events, (train, dev, test))
print("词表大小和三组目标数：", len(vocab), len(tr), len(va), len(te))
seen = {encode(s) for s in train}
for row in test:
    print(row, "→", " ".join(encode(row)), "训练同形", encode(row) in seen)

# 一元模型把所有条件都折叠成 None，二元模型保留前词。
for order in (1, 2):
    def context(h):
        return h if order == 2 else None

    joint = Counter((context(h), w) for h, w in tr)
    total = Counter(context(h) for h, w in tr)

    def ppl(pairs, a):
        loss = 0.0
        for h, w in pairs:
            c = context(h)
            p = (joint[c, w] + a) / (total[c] + a * len(vocab))
            loss -= log(p)
        return exp(loss / len(pairs))

    scores = [(ppl(va, a), a) for a in (0.1, 0.5, 1.0)]
    _, best = min(scores)
    known = [(h, w) for h, w in te if w not in (unk, end)]
    print(order, "元：α", best, "全部", round(ppl(te, best), 4))
    if known:
        print("已知非句末", len(known), "个，分数", round(ppl(known, best), 4))
