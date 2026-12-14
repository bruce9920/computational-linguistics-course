from math import prod

negation = False
train = [
    ("阅览室 临时 暂停 开放", 1), ("东门 临时 关闭", 1),
    ("借阅 暂停 办理", 1), ("南门 正常 开放", 0),
    ("图书馆 临时 加开 座位", 0), ("咨询 服务 不 暂停", 0),
    ("恢复 供水", 0), ("讲座 如期 举行", 0)
]
dev = [
    ("图书馆 临时 暂停 借书", 1), ("校车 停运 一日", 1),
    ("临时 窗口 不 暂停 办理", 0), ("食堂 正常 营业", 0),
    ("临时 增开 一班", 0), ("门诊 恢复 挂号", 0)
]

def features(text):
    words = text.split()
    pause = any(w == "暂停" and not (negation and i and words[i-1] == "不")
                for i, w in enumerate(words))
    return (int("临时" in words), int(pause))

prior, probs = {}, {}
for c in (0, 1):
    rows = [features(t) for t, y in train if y == c]
    prior[c] = len(rows) / len(train)
    probs[c] = [(sum(col) + 1) / (len(rows) + 2) for col in zip(*rows)]
    print("类别", c, "特征概率", [round(p, 4) for p in probs[c]])

def score(c, x):
    return prior[c] * prod(p if a else 1-p for a, p in zip(x, probs[c]))

guesses = []
for text, gold in dev:
    x = features(text)
    s0, s1 = score(0, x), score(1, x)
    guess = int(s1 > s0)  # 平分时判 0
    guesses.append(guess)
    print(text, x, "预测/参考", guess, gold)

def ratio(num, den):
    return round(num / den, 4) if den else "未定义"

def report(label, pred):
    pairs = [(gold, y) for (_, gold), y in zip(dev, pred)]
    tp, fp, fn, tn = [pairs.count(k) for k in [(1,1), (0,1), (1,0), (0,0)]]
    print(label, "TP/FP/FN/TN", tp, fp, fn, tn,
          "准确率", ratio(tp + tn, len(dev)),
          "正类精确率", ratio(tp, tp + fp), "正类召回率", ratio(tp, tp + fn),
          "正类 F1", ratio(2 * tp, 2 * tp + fp + fn))

report("多数类", [max(prior, key=prior.get)] * len(dev))
report("贝叶斯", guesses)
