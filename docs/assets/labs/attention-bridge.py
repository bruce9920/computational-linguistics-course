"""第 17–20 讲：一个分母跨位置，另一个分母跨候选词。"""
from math import exp, isclose, isfinite, log, sqrt

CAUSAL = False       # 改成 True：两行当作三位置序列的第 2、3 行
TEMPERATURE = 1.0    # 只影响末尾的选词实验
TOP_P = 0.75

Q = [[2, 0, 0, 0], [0, 2, 0, 0]]
K = [[1, 0, 0, 0], [-1, 0, 0, 0], [0, 1, 0, 0]]
V = [[1, 0], [0, 0], [0, 2]]


def shape(table):
    if not table or not table[0] or any(len(r) != len(table[0]) for r in table):
        raise ValueError("矩阵须非空，且各行等长")
    return len(table), len(table[0])


def multiply(left, right):
    if shape(left)[1] != shape(right)[0]:
        raise ValueError("左表列数和右表行数必须相等")
    columns = list(zip(*right))
    return [[sum(a*b for a, b in zip(row, col)) for col in columns] for row in left]


def softmax(scores, visible):
    if len(scores) != len(visible) or not any(visible):
        raise ValueError("每个分数都应配可见标记，且至少有一项可见")
    m = max(x for x, keep in zip(scores, visible) if keep)
    weights = [exp(x - m) if keep else 0.0 for x, keep in zip(scores, visible)]
    total = sum(weights)
    return [w / total for w in weights]


def read(q, k, v, visible):
    if shape(k)[0] != shape(v)[0] or shape(visible) != (shape(q)[0], shape(k)[0]):
        raise ValueError("请检查键、值的位置数与可见表形状")
    dots = multiply(q, list(zip(*k)))  # K 的行变为列
    scale = sqrt(len(k[0]))
    scores = [[x / scale for x in row] for row in dots]
    weights = [softmax(row, mask) for row, mask in zip(scores, visible)]
    return dots, scores, weights, multiply(weights, v)


def decode(logits, temperature, threshold):
    if not isfinite(temperature) or temperature <= 0 or not 0 < threshold <= 1:
        raise ValueError("温度应为正有限数，top-p 应在 (0, 1] 内")
    visible = [True] * len(logits)
    p = softmax(logits, visible)
    # 先平移再调温，保持最大项为 0。
    m = max(logits)
    adjusted = softmax([(x - m) / temperature for x in logits], visible)
    kept = [0.0] * len(p)
    mass = 0.0
    for i in sorted(range(len(p)), key=adjusted.__getitem__, reverse=True):
        kept[i] = adjusted[i]
        mass += adjusted[i]
        if mass >= threshold or isclose(mass, threshold, rel_tol=1e-14):
            break
    return p, adjusted, [x / mass for x in kept]


if __name__ == "__main__":
    mask = [[True, True, not CAUSAL], [True, True, True]]
    for name, table in zip(("点积", "缩放", "权重", "读出"), read(Q, K, V, mask)):
        print(name, shape(table))
        for row in table:
            print([round(x, 4) for x in row])
    print("另一个例子：给定“图书馆 周六”，候选依次是开放、闭馆、延时")
    result = decode([log(6), log(3), 0], TEMPERATURE, TOP_P)
    for name, row in zip(("原模型 p", "调温后", "截断后 q"), result):
        print(name, [round(x, 4) for x in row])
