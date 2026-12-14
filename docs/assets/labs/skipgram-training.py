"""第 15 讲：在自拟语料上训练完整 softmax 的 Skip-gram。"""
from math import exp, isfinite, log, sqrt
from random import Random

RADIUS = 1
EPOCHS = 30
ETA = 0.15
SEED = 7
DIM = 4
CORPUS = [
    "读者 借阅 小说", "读者 归还 小说",
    "学生 借阅 期刊", "学生 归还 期刊",
    "校车 明日 停运", "校车 明日 复运",
    "班车 今日 停运", "班车 今日 复运",
]


def examples(corpus, radius):
    if type(radius) is not int or radius < 1:
        raise ValueError("窗口半径须为正整数")
    pairs = []
    for sentence in corpus:
        words = sentence.split()
        for i, center in enumerate(words):
            for j in range(max(0, i-radius), min(len(words), i+radius+1)):
                if i != j:  # 排除同一位置，不排除另一个位置的同形词
                    pairs.append((center, words[j]))
    if not pairs:
        raise ValueError("至少有一句须包含两个以空格分开的词")
    return pairs


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cosine(x, y):
    norm = sqrt(dot(x, x) * dot(y, y))
    return dot(x, y) / norm if norm else None


def prediction(h, U, target):
    scores = {w: dot(h, u) for w, u in U.items()}
    m = max(scores.values())
    weights = {w: exp(s - m) for w, s in scores.items()}
    total = sum(weights.values())
    # 直接算 -log p，避免极小的目标概率被舍入为 0 后再取对数。
    loss = log(total) - (scores[target] - m)
    return {w: a / total for w, a in weights.items()}, loss


def step(E, U, center, target, eta):
    h = E[center]
    p, _ = prediction(h, U, target)
    error = {w: p[w] - int(w == target) for w in U}
    # 所有梯度都用旧参数：先读完整的旧 U；替换 E 的行，不改动旧 h。
    grad_h = [sum(error[w] * U[w][j] for w in U) for j in range(len(h))]
    E[center] = [x - eta*g for x, g in zip(h, grad_h)]
    for w, row in U.items():
        U[w] = [u - eta*error[w]*x for u, x in zip(row, h)]


def mean_loss(E, U, pairs):
    return sum(prediction(E[c], U, t)[1] for c, t in pairs) / len(pairs)


def train(corpus, radius, epochs, eta, seed, dim):
    if type(epochs) is not int or epochs < 0 or type(dim) is not int or dim < 1:
        raise ValueError("轮数须为非负整数，维度须为正整数")
    if not isfinite(eta) or eta < 0:
        raise ValueError("学习率须是非负有限数")
    corpus = list(corpus)
    pairs = examples(corpus, radius)
    vocab = sorted({w for sentence in corpus for w in sentence.split()})
    rng = Random(seed)

    def init():
        return {w: [rng.uniform(-0.2, 0.2) for _ in range(dim)] for w in vocab}

    E, U = init(), init()
    # 保存两张初始表，用来核对训练究竟改动了哪些向量。
    before = (E.copy(), U.copy())  # step 替换整行，不会原地修改行向量
    history = {0: mean_loss(E, U, pairs)}
    order = pairs.copy()
    for epoch in range(1, epochs+1):
        rng.shuffle(order)
        for center, target in order:
            step(E, U, center, target, eta)
        if epoch in (1, epochs // 2, epochs):
            # 在这一轮结束时固定参数，重新计算所有训练对的损失。
            loss = mean_loss(E, U, pairs)
            if not isfinite(loss):
                raise ValueError("损失不是有限数，请调小学习率")
            history[epoch] = loss
    return pairs, before, (E, U), history


def show():
    pairs, before, after, history = train(CORPUS, RADIUS, EPOCHS, ETA, SEED, DIM)
    print("词表大小", len(after[0]), "每轮词对", len(pairs), "总更新", len(pairs)*EPOCHS)
    print("前四对", pairs[:4])
    for epoch, loss in history.items():
        print(f"第 {epoch} 轮：平均训练损失 {loss:.4f}")
    center, target = pairs[0]
    for label, (E, U) in zip(("训练前", "训练后"), (before, after)):
        p, _ = prediction(E[center], U, target)
        print(label, center, "→", target, f"概率 {p[target]:.4f}")
        print("输入", center, [round(x, 3) for x in E[center]])
        print("输出", target, [round(x, 3) for x in U[target]])
        for a, b in [("停运", "复运"), ("借阅", "归还"), ("停运", "借阅")]:
            if a not in E or b not in E:
                print(a, b, "缺词，跳过")
                continue
            sim = cosine(E[a], E[b])
            print("输入余弦", a, b, f"{sim:.4f}" if sim is not None else "未定义")


if __name__ == "__main__":
    show()
