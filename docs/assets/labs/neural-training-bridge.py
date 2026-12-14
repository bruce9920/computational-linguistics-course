"""用第 14 讲的两个特征，手核一层隐藏单元的梯度。"""
from math import exp, isfinite, log, log1p

X = (1, 1)             # 有“临时”，有“暂停”
Y = 1                  # 训练标签；试改为 0
ETA = 0.2              # 学习率；试改为 0
PARAMS = (1, -1, 0, 2, -1)  # 顺序：w1, w2, b, v, c
NAMES = ("w1", "w2", "b", "v", "c")


def sigmoid(a):
    t = exp(-abs(a))
    return 1 / (1 + t) if a >= 0 else t / (1 + t)


def forward(params, x, y):
    if y not in (0, 1) or len(x) != 2 or any(a not in (0, 1) for a in x):
        raise ValueError("需要两个二值特征和一个 0/1 标签")
    w1, w2, b, v, c = params
    z = w1*x[0] + w2*x[1] + b
    h = sigmoid(z)
    s = v*h + c
    if not isfinite(z) or not isfinite(s):
        raise ValueError("分数溢出，请减小参数")
    p = sigmoid(s)
    # 等价于正确类别的负对数概率，避免对舍入后的 0 取对数。
    loss = max(s, 0) - y*s + log1p(exp(-abs(s)))
    return z, h, s, p, loss


def gradient(params, x, y):
    z, h, s, p, loss = forward(params, x, y)
    ds = p - y
    dh = ds * params[3]  # 旧的 v
    dz = dh * h * (1 - h)
    return dz*x[0], dz*x[1], dz, ds*h, ds


def differences(params, x, y, eps=1e-5):
    result = []
    for j in range(len(params)):
        plus, minus = list(params), list(params)
        plus[j] += eps
        minus[j] -= eps
        a = forward(plus, x, y)[-1]
        b = forward(minus, x, y)[-1]
        result.append((a - b) / (2 * eps))
    return result


def update(params, x, y, eta):
    if not isfinite(eta) or eta < 0:
        raise ValueError("学习率应为非负有限数")
    grad = gradient(params, x, y)
    return tuple(value - eta*g for value, g in zip(params, grad))


def trace(params, x, y, eta):
    updated = update(params, x, y, eta)
    print("参数   旧值   反向传播   差分核对   新值")
    for row in zip(NAMES, params, gradient(params, x, y),
                   differences(params, x, y), updated):
        name, old, actual, approx, new = row
        print(f"{name} {old:.3f} {actual:.6f} {approx:.6f} {new:.3f}")
    for stage, values in [("更新前", params), ("更新后", updated)]:
        z, h, s, p, loss = forward(values, x, y)
        other = forward(values, x, 1-y)[-1]
        print(stage, f"z={z:.6f} h={h:.6f} s={s:.6f} p(中止)={p:.6f}")
        print(f"标签 {y} 的损失 {loss:.6f} nat = {loss/log(2):.6f} bit")
        print(f"同特征反标签损失 {other:.6f} nat；两例平均 {(loss+other)/2:.6f} nat")


if __name__ == "__main__":
    trace(PARAMS, X, Y, ETA)
