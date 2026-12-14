"""第十八讲拓展：一个编码器层、一个解码器层，演示前向计算，不训练。"""
from math import cos, exp, sin, sqrt
from random import Random

# 每次只改一个设置，重新运行。也可以把 WATCH 换成 "cross.2.A" 或 "dec_ff.norm"。
FUTURE = "lent"             # 用它替换解码器输入的第 3 项 gave
SOURCE_POSITION = True      # 只控制源句的位置编码
WATCH = "dec.1.A"           # 要查看的中间矩阵

SOURCE = ("小王", "送", "小李", "书")
TARGET = ("起点", "Wang", "gave")
VOCAB = ("Wang", "gave", "Li", "a", "book", "lent", "flowers")
D, HEADS, WIDTH = 4, 2, 2

# 权重只生成一次；同一脚本内的所有对照共用同一套参数。
rng = Random(18)


def matrix(n, m):
    return [[rng.random() - 0.5 for _ in range(m)] for _ in range(n)]


def attention_params():
    # 每头各有自己的 W_Q、W_K、W_V；两个头共用一次输出投影。
    heads = [(matrix(D, WIDTH), matrix(D, WIDTH), matrix(D, WIDTH))
             for _ in range(HEADS)]
    return heads, matrix(HEADS * WIDTH, D)


tokens = SOURCE + ("花", "起点") + VOCAB
EMBED = dict(zip(tokens, matrix(len(tokens), D)))
ENC, DEC, CROSS = attention_params(), attention_params(), attention_params()
ENC_FF = matrix(D, 8), matrix(8, D)
DEC_FF = matrix(D, 8), matrix(8, D)
OUT = matrix(D, len(VOCAB))


def shape(x):
    return len(x), len(x[0])


def dot(a, b):
    assert len(a) == len(b)
    return sum(x * y for x, y in zip(a, b))


def mm(a, b):
    assert len(a[0]) == len(b)
    cols = list(zip(*b))
    return [[dot(row, col) for col in cols] for row in a]


def softmax(scores):
    peak = max(scores)
    mass = [exp(s - peak) for s in scores]
    total = sum(mass)
    return [v / total for v in mass]


def inputs(words, positions=True):
    if not words:
        raise ValueError("输入序列不能为空")
    rows = []
    for p, word in enumerate(words):
        if word not in EMBED:
            raise ValueError("词表外的输入：" + str(word))
        pe = [sin(p), cos(p), sin(p / 100), cos(p / 100)] if positions else [0] * D
        rows.append([sqrt(D) * x + y for x, y in zip(EMBED[word], pe)])
    return rows


def add_norm(x, update, name, log):
    # Post-LN：先加残差，再在每一行内部计算均值与方差。
    assert shape(x) == shape(update)
    residual = [[a + b for a, b in zip(u, v)] for u, v in zip(x, update)]
    result = []
    for row in residual:
        mean = sum(row) / D
        var = sum((v - mean) ** 2 for v in row) / D
        result.append([(v - mean) / sqrt(var + 1e-5) for v in row])
    log[name + ".sum"] = residual
    log[name + ".norm"] = result
    return result


def attention(x, memory, params, name, log, causal=False):
    heads, wo = params
    outputs = []
    for h, (wq, wk, wv) in enumerate(heads, 1):
        prefix = f"{name}.{h}."
        q, k, v = mm(x, wq), mm(memory, wk), mm(memory, wv)
        log[prefix + "Q"], log[prefix + "K"], log[prefix + "V"] = q, k, v
        weights = []
        for i, query in enumerate(q):
            # 可见部分先归一化，再给未来列补零；不把分数 0 当作掩码。
            visible = k[:i + 1] if causal else k
            scores = [dot(query, key) / sqrt(WIDTH) for key in visible]
            row = softmax(scores) + [0.0] * (len(k) - len(visible))
            assert abs(sum(row) - 1) < 1e-12
            weights.append(row)
        head = mm(weights, v)
        log[prefix + "A"], log[prefix + "H"] = weights, head
        outputs.append(head)
    # 按行拼接两头，列表的 + 连接元素，不做对应坐标相加。
    joined = [left + right for left, right in zip(*outputs)]
    update = mm(joined, wo)
    log[name + ".concat"], log[name + ".out"] = joined, update
    return add_norm(x, update, name, log)


def ffn(x, params, name, log):
    w1, w2 = params
    hidden = [[max(0, v) for v in row] for row in mm(x, w1)]
    update = mm(hidden, w2)
    log[name + ".relu"], log[name + ".out"] = hidden, update
    return add_norm(x, update, name, log)


def forward(source=SOURCE, target=TARGET, *, causal=True, source_position=True):
    log = {}
    src = log["src"] = inputs(source, source_position)
    tgt = log["tgt"] = inputs(target)
    enc = attention(src, src, ENC, "enc", log)
    memory = ffn(enc, ENC_FF, "enc_ff", log)
    dec = attention(tgt, tgt, DEC, "dec", log, causal)
    cross = attention(dec, memory, CROSS, "cross", log)
    final = ffn(cross, DEC_FF, "dec_ff", log)
    log["logits"] = mm(final, OUT)
    log["prob"] = [softmax(row) for row in log["logits"]]
    return log


def delta(a, b):
    """每行最大的逐坐标绝对差，计算前不舍入。"""
    assert shape(a) == shape(b)
    return [max(abs(x - y) for x, y in zip(u, v)) for u, v in zip(a, b)]


def show(row):
    return " ".join(f"{x:.6f}" for x in row)


def demo():
    def run(source=SOURCE, target=TARGET, causal=True):
        return forward(source, target, causal=causal, source_position=SOURCE_POSITION)

    a = run()
    for block in ("enc", "dec", "cross"):
        shapes = [shape(a[block + ".1." + s]) for s in ("Q", "K", "V", "A", "H")]
        print(block, "每头 Q K V A H", *shapes)
        print("  拼接、投影、残差、归一化",
              *(shape(a[block + "." + s]) for s in ("concat", "out", "sum", "norm")))
    for block in ("enc_ff", "dec_ff"):
        print(block, "ReLU、投影、残差、归一化",
              *(shape(a[block + "." + s]) for s in ("relu", "out", "sum", "norm")))
    if WATCH not in a:
        raise ValueError("可选的 WATCH：" + ", ".join(a))
    print(WATCH, shape(a[WATCH]))
    for row in a[WATCH]:
        print(show(row))
    print("词表概率矩阵", shape(a["prob"]), "第 2 行，列顺序：", *VOCAB)
    print(show(a["prob"][1]))

    changed = TARGET[:2] + (FUTURE,)
    b = run(target=changed)
    masked = delta(a["prob"], b["prob"])
    assert max(masked[:2]) < 1e-12
    assert max(delta(a["prob"][:2], run(target=TARGET[:2])["prob"])) < 1e-12
    unmasked = delta(run(causal=False)["prob"], run(target=changed, causal=False)["prob"])
    swap = run(source=("小李", "送", "小王", "书"))
    replace = run(source=("小王", "送", "小李", "花"))
    print("各行词表概率的最大绝对差：")
    print("改未来，有掩码", show(masked))
    print("改未来，无遮挡", show(unmasked))
    print("交换两个人名  ", show(delta(a["prob"], swap["prob"])))
    print("只把书换成花  ", show(delta(a["prob"], replace["prob"])))


if __name__ == "__main__":
    demo()
