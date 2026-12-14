from math import log2

tokens = "小林 去 银行 办 贷款".split()
masked = {3: 0.5, 5: 0.25}  # 位置从 1 开始，值为原词的示例概率
causal = {2: 0.5, 3: 0.5, 4: 0.25, 5: 0.5}


def evaluate(mode, probs):
    if not probs or not set(probs).issubset(range(1, len(tokens) + 1)):
        raise ValueError("检查目标位置：必须非空，并在句长以内")
    if mode == "CLM" and set(probs) != set(range(2, len(tokens) + 1)):
        raise ValueError("本例从第 2 位逐一预测到末位")
    corrupted = ["[MASK]" if i in probs else w
                 for i, w in enumerate(tokens, 1)]
    costs = []
    for i, p in sorted(probs.items()):
        if not 0 < p <= 1:
            raise ValueError("正确词元的概率应在 (0, 1] 内")
        visible = corrupted if mode == "MLM" else tokens[:i - 1]
        costs.append(-log2(p))
        print(i, " ".join(visible), "→", tokens[i - 1], round(costs[-1], 3))
    print(mode, "目标数", len(costs), "平均比特", round(sum(costs) / len(costs), 3))


evaluate("MLM", masked)
evaluate("CLM", causal)
