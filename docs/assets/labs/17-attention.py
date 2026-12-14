from math import exp, sqrt

Q = [(2, 0, 0, 0), (0, 2, 0, 0)]
K = [(1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0)]
V = [(1, 0), (0, 0), (0, 2)]
visible = [True, True, True]
scale = True


def read(q, keys, values, keep):
    if not (len(keys) == len(values) == len(keep) and any(keep)):
        raise ValueError("位置数须一致，每行至少保留一个可见位置")
    if not q or any(len(k) != len(q) for k in keys):
        raise ValueError("查询和每个键必须等长且非空")
    if not values[0] or any(len(v) != len(values[0]) for v in values):
        raise ValueError("每个值向量必须等长且非空")
    divisor = sqrt(len(q)) if scale else 1
    scores = [sum(x * y for x, y in zip(q, k)) / divisor for k in keys]
    peak = max(s for s, ok in zip(scores, keep) if ok)
    # 先减去同一个最大值，避免指数溢出；遮掉的位置不进分母。
    mass = [exp(s - peak) if ok else 0 for s, ok in zip(scores, keep)]
    weights = [m / sum(mass) for m in mass]
    result = [sum(w * x for w, x in zip(weights, col)) for col in zip(*values)]
    return weights, result


for q in Q:
    weights, result = read(q, K, V, visible)
    print("查询", q, "权重", [round(x, 4) for x in weights],
          "读出", [round(x, 4) for x in result])
