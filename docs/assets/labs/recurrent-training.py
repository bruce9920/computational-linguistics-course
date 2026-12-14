"""第十六讲拓展：用完整的时间反向传播训练一维 RNN 和 LSTM。"""
from math import exp, log1p, tanh
from random import Random

STEPS = 160            # 完整数据上的更新次数；可改为 0、20 或 80
RATE = 0.4             # 学习率
SEED = 16              # 改种子时保留其他设置
TRACE = ("名额", "已满", "请")


# 每个模板都有标签相反的两条，空格仅用于划分教学词元。
def pair(noun, tail):
    return [((noun, cue) + tail, y) for cue, y in (("已满", 1), ("充足", 0))]


TRAIN = pair("名额", ("请",)) + pair("席位", ("敬", "请"))
PROBE = pair("名额", ("敬", "请")) + pair("席位", ("请",))
VOCAB = sorted({word for words, _ in TRAIN for word in words})


def sigmoid(z):
    if z >= 0:
        return 1 / (1 + exp(-z))
    e = exp(z)
    return e / (1 + e)


def initial(kind, seed=SEED):
    if kind not in ("RNN", "LSTM"):
        raise ValueError("模型应为 RNN 或 LSTM")
    rng = Random(seed)
    p = {"v": 1.0, "d": 0.0}  # z = v * h_T + d
    for r in ("g" if kind == "RNN" else "gfio"):
        for word in VOCAB:
            p[r + "." + word] = rng.uniform(-0.25, 0.25)
        p[r + ".u"] = 0.5
        p[r + ".b"] = 1.0 if r == "f" else 0.0
    return p


def forward(kind, p, words):
    if not words or kind not in ("RNN", "LSTM"):
        raise ValueError("请提供有效模型和非空前缀")
    h = c = 0.0
    history = []
    for word in words:
        if word not in VOCAB:
            raise ValueError("训练词表外的输入：" + str(word))
        old_h, old_c = h, c

        # 当前词的独热向量乘权重表，等价于取出对应的那一项。
        def affine(r):
            return p[r + "." + word] + p[r + ".u"] * old_h + p[r + ".b"]

        g = tanh(affine("g"))
        if kind == "LSTM":
            f, i, o = [sigmoid(affine(r)) for r in "fio"]
            c = f * old_c + i * g
            h = o * tanh(c)
        else:
            f = i = o = None
            h = g
        history.append((word, old_h, old_c, f, i, o, g, c, h))
    return p["v"] * h + p["d"], history


def objective(kind, p, data, backward=True):
    if not data:
        raise ValueError("至少需要一条样本")
    grad = {k: 0.0 for k in p}
    total = 0.0
    for words, y in data:
        if y not in (0, 1):
            raise ValueError("标签只能取 0 或 1")
        z, history = forward(kind, p, words)
        # 二元交叉熵：数值稳定地计算 log(1 + exp(z)) - y*z。
        total += max(z, 0) - y * z + log1p(exp(-abs(z)))
        if not backward:
            continue
        dz = sigmoid(z) - y
        grad["v"] += dz * history[-1][-1]
        grad["d"] += dz
        dh, dc = dz * p["v"], 0.0

        # 仅末位有监督信号，沿整条序列逆序回传，不截断。
        for word, old_h, old_c, f, i, o, g, c, h in reversed(history):
            if kind == "RNN":
                da = {"g": dh * (1 - h * h)}
            else:
                t = tanh(c)
                dc += dh * o * (1 - t * t)
                da = {
                    "f": dc * old_c * f * (1 - f),
                    "i": dc * g * i * (1 - i),
                    "o": dh * t * o * (1 - o),
                    "g": dc * i * (1 - g * g),
                }
                dc = dc * f
            dh = 0.0
            for r, value in da.items():
                grad[r + "." + word] += value
                grad[r + ".u"] += value * old_h
                grad[r + ".b"] += value
                dh += value * p[r + ".u"]
    return total / len(data), {k: v / len(data) for k, v in grad.items()}


def check_grad(kind, p, data, eps=1e-5):
    _, grad = objective(kind, p, data)
    errors = {}
    for k in p:
        plus, minus = p.copy(), p.copy()
        plus[k] += eps
        minus[k] -= eps
        high = objective(kind, plus, data, False)[0]
        low = objective(kind, minus, data, False)[0]
        errors[k] = abs((high - low) / (2 * eps) - grad[k])
    return max(errors.values())


def train(kind, p, data, steps, rate):
    if not isinstance(steps, int) or not 0 <= steps <= 1000 or not 0 <= rate <= 2:
        raise ValueError("更新次数应为 0 至 1000 的整数，学习率应在 0 至 2 之间")
    curve = []
    for step in range(steps + 1):
        loss, grad = objective(kind, p, data)
        if step in (0, 1, 20, 80, steps):
            curve.append((step, round(loss, 5)))
        if step < steps:
            p = {k: p[k] - rate * grad[k] for k in p}
    return p, curve


def probabilities(kind, p, data):
    return [sigmoid(forward(kind, p, words)[0]) for words, _ in data]


def demo():
    print("探针顺序：", [" ".join(words) for words, _ in PROBE])
    labels = [y for words, y in TRAIN if words[-1] == "请"]
    print("只看末词“请”的训练频率基线：候补概率", sum(labels) / len(labels))
    for kind in ("RNN", "LSTM"):
        start = initial(kind)
        err = check_grad(kind, start, TRAIN)
        assert err < 1e-7
        fit, curve = train(kind, start, TRAIN, STEPS, RATE)
        print(kind, "参数个数", len(start), "梯度最大绝对误差", f"{err:.2e}")
        print("更新次数与训练损失", curve)
        grad = objective(kind, start, TRAIN)[1]
        print("g.u 初值、初始梯度、末值", round(start["g.u"], 5),
              round(grad["g.u"], 7), round(fit["g.u"], 5))
        print("探针平均损失", round(objective(kind, fit, PROBE, False)[0], 5))
        zero_u = {k: 0.0 if k.endswith(".u") else v for k, v in fit.items()}
        for title, p in (("完整前缀", fit), ("只清零 u", zero_u)):
            print(title, "候补概率", [round(q, 5) for q in probabilities(kind, p, PROBE)])
        print("只保留末词", round(sigmoid(forward(kind, fit, ("请",))[0]), 5))
        if kind == "LSTM":
            _, trace = forward(kind, fit, TRACE)
            print("末词", TRACE[-1], "对应的输入权重、循环权重与偏置：")
            for r in "fiog":
                print(r, *(round(fit[r + "." + key], 5) for key in (TRACE[-1], "u", "b")))
            print("训练后：词  旧h  旧c  f  i  o  g  新c  新h")
            for word, *values in trace:
                print(word, *(round(v, 5) for v in values))


if __name__ == "__main__":
    demo()
