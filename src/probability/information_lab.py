from math import log2

# 八天的虚构观测：晴六天，雨两天。
distribution = {"晴": 6 / 8, "雨": 2 / 8}
forecast = {"晴": 1 / 2, "雨": 1 / 2}


def cross_entropy(observed, predicted):
    """计算每次观测的平均负对数概率，单位为 bit。"""
    if any(probability < 0 for probability in predicted.values()):
        raise ValueError("预测概率不能为负")
    if abs(sum(predicted.values()) - 1) > 1e-9:
        raise ValueError("预测概率之和必须为 1")
    loss = 0.0
    for outcome, frequency in observed.items():
        if frequency == 0:
            continue
        probability = predicted.get(outcome, 0)
        if probability == 0:
            return float("inf")
        loss -= frequency * log2(probability)
    return loss


entropy = cross_entropy(distribution, distribution)
loss = cross_entropy(distribution, forecast)
print(f"观测熵：{entropy:.4f} bit")
print(f"交叉熵：{loss:.4f} bit")
print(f"困惑度：{2 ** loss:.4f}")
