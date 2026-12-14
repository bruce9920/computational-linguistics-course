"""第 19–20 讲拓展：用自拟材料训练词内 BPE 和一个共享的线性预测器。"""
from collections import Counter
from math import exp, isfinite, log2
from random import Random

# 只改一个设置，观察条件分布或停止位置。
PROMPT = "图书馆 周六"  # 空格是预先给出的词界
SEED = 26
LIMIT = 10
TEMPERATURE, TOP_P = 1.0, 0.75
TRAIN = (
    ("小林 去 银行 办 贷款 。", 4),
    ("小林 去 学校 上 课 。", 4),
    ("图书馆 周六 开放 至 晚上 。", 3),
    ("图书馆 周六 闭馆 。", 2),
    ("图书馆 周日 开放 半天 。", 1),
)
END = "</w>"
BOS, MASK, EOS = "[BOS]", "[MASK]", "[EOS]"


# 同课程的 bpe-reimplementation.py，保留这四个函数以便单文件离线运行。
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


def tokenize(text, rules):
    if not text.split() or any(s in text for s in (BOS, MASK, EOS)):
        raise ValueError("请用空格分词，不要输入特殊标记")
    return tuple(piece for word in text.split() for piece in encode(word, rules))


def context(seq, i, mode):
    """i 为要预测的位置。返回展示用输入和每个位置的归一化权重。"""
    if not seq or seq[0] != BOS or type(i) is not int or not 1 <= i <= len(seq):
        raise ValueError("输入须从 [BOS] 开始，预测位置从 1 数起")
    if mode == "MLM" and i < len(seq):
        visible = tuple(seq[:i]) + (MASK,) + tuple(seq[i + 1:])
    elif mode == "CLM":
        visible = tuple(seq[:i])
    else:
        raise ValueError("MLM 须有可替换的目标；模式只接受 MLM、CLM")
    mass = [0.0 if w == MASK else 2.0 ** -abs(i - j)
            for j, w in enumerate(visible)]
    total = sum(mass)
    return visible, tuple(m / total for m in mass)


def features(seq, i, mode):
    visible, alpha = context(seq, i, mode)
    return [(("左" if j < i else "右", w), a)
            for j, (w, a) in enumerate(zip(visible, alpha)) if a]


def softmax(logits, temperature=1.0):
    if not isfinite(temperature) or temperature <= 0:
        raise ValueError("温度应为正的有限数")
    peak = max(logits.values())
    mass = {w: exp((z - peak) / temperature) for w, z in logits.items()}
    total = sum(mass.values())
    return {w: m / total for w, m in mass.items()}


def nucleus(probs, top_p):
    if not 0 < top_p <= 1:
        raise ValueError("top_p 须在 (0, 1] 内")
    kept = {}
    for w in sorted(probs, key=probs.get, reverse=True):
        kept[w] = probs[w]
        if sum(kept.values()) >= top_p:
            break
    total = sum(kept.values())
    return {w: p / total for w, p in kept.items()}


class TinyLM:
    def __init__(self, train=TRAIN, merges=21, epochs=80):
        if type(epochs) is not int or epochs < 0:
            raise ValueError("训练轮数应为非负整数")
        train = tuple(train)
        counts = Counter()
        for text, n in train:
            if type(n) is not int or n <= 0:
                raise ValueError("句频应为正整数")
            for word in text.split():
                counts[word] += n
        self.rules = [pair for pair, n in learn(counts.items(), merges)]
        data = [((BOS,) + tokenize(text, self.rules) + (EOS,), n) for text, n in train]
        self.vocab = tuple(dict.fromkeys(w for seq, n in data for w in seq[1:]))
        self.weights = {(side, word): dict.fromkeys(self.vocab, 0.0)
                        for side in ("左", "右") for word in (BOS,) + self.vocab}
        # 每个正文词元各出一道填空题和续写题；句末另出一道预测 EOS 的题。
        examples = []
        for seq, n in data:
            for i in range(1, len(seq)):
                modes = ("CLM",) if seq[i] == EOS else ("MLM", "CLM")
                for mode in modes:
                    examples.append((features(seq, i, mode), seq[i], n))
        total = sum(n for x, gold, n in examples)
        for _ in range(epochs):
            grad = {k: dict.fromkeys(self.vocab, 0.0) for k in self.weights}
            for x, gold, n in examples:
                p = softmax(self.logits(x))
                for key, a in x:
                    row = grad[key]
                    for w in self.vocab:
                        row[w] += n * a * (p[w] - int(w == gold))
            for key, row in grad.items():
                for w in self.vocab:
                    self.weights[key][w] -= 10.0 * row[w] / total

    def prefix(self, text):
        pieces = tokenize(text, self.rules)
        for token in pieces:
            if token not in self.vocab:
                raise ValueError("训练词表未收录：" + token)
        return (BOS,) + pieces

    def logits(self, x):
        z = dict.fromkeys(self.vocab, 0.0)
        for key, a in x:
            for word, value in self.weights[key].items():
                z[word] += a * value
        return z

    def predict(self, seq, i, mode):
        return softmax(self.logits(features(seq, i, mode)))


def generate(model, prompt, strategy, limit=LIMIT, seed=SEED,
             temperature=TEMPERATURE, top_p=TOP_P):
    if strategy not in ("greedy", "sample") or type(limit) is not int or limit < 0:
        raise ValueError("策略为 greedy 或 sample；长度上限须为非负整数")
    if type(seed) is not int:
        raise ValueError("种子应为整数")
    rng = Random(seed)
    seq = model.prefix(prompt)
    trace = []
    for _ in range(limit):
        # 这里既没有标准续文，也不把旧分布拿来重复抽样。
        z = model.logits(features(seq, len(seq), "CLM"))
        p = softmax(z)
        if strategy == "greedy":
            word = max(p, key=p.get)
            q = {word: 1.0}
        else:
            q = nucleus(softmax(z, temperature), top_p)
            word = rng.choices(list(q), weights=list(q.values()))[0]
        trace.append((seq, p, q, word))
        if word == EOS:
            return trace, "EOS"
        seq += (word,)
    return trace, "长度上限"


def demo():
    model = TinyLM()
    print("合并轮数", len(model.rules), "输出词表大小", len(model.vocab))
    print("词元", " / ".join(model.prefix(TRAIN[2][0])))
    answers = {"MLM": [], "CLM": []}
    for text, n in TRAIN[:2]:
        seq = model.prefix(text) + (EOS,)
        for mode in ("MLM", "CLM"):
            visible, alpha = context(seq, 3, mode)
            p = model.predict(seq, 3, mode)
            answers[mode].append(p)
            print(mode, " ".join(visible).replace(END, ""))
            print("权重", *(round(a, 4) for a in alpha))
            print(f"银行 {p['银行'+END]:.4f} 学校 {p['学校'+END]:.4f}",
                  "原词损失（比特）", round(-log2(p[seq[3]]), 4))

    for mode, (left, right) in answers.items():
        diff = max(abs(left[w] - right[w]) for w in model.vocab)
        print(mode, "两次分布的最大绝对差", round(diff, 6))

    for strategy in ("greedy", "sample"):
        trace, stop = generate(model, PROMPT, strategy, LIMIT, SEED, TEMPERATURE, TOP_P)
        print(strategy, "前缀 → 所选词元，原始概率 p，选择概率 q")
        for i, (seq, p, q, w) in enumerate(trace, 1):
            if i <= 2:
                top = sorted(p, key=p.get, reverse=True)[:3]
                print("前三名", *(f"{k}:{p[k]:.4f}" for k in top))
            print("".join(seq[1:]).replace(END, ""), "→", w,
                  f"p={p[w]:.4f} q={q[w]:.4f}")
        result = "".join(w for seq, p, q, w in trace if w != EOS)
        print("续写", result.replace(END, ""), "停止原因", stop)


if __name__ == "__main__":
    demo()
