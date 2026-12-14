from math import exp, isclose

original = [1, 0, 2]
replacement = 5


def self_attention(x, causal):
    if not x:
        raise ValueError("至少需要一个输入位置")
    result = []
    for i, query in enumerate(x):
        # 只让可见列参加 softmax，再将未来列的权重补为零。
        keys = x[:i + 1] if causal else x
        scores = [query * key for key in keys]
        peak = max(scores)
        mass = [exp(s - peak) for s in scores]
        total = sum(mass)
        weights = [v / total for v in mass] + [0.0] * (len(x) - len(keys))
        assert isclose(sum(weights), 1.0)
        value = sum(w * v for w, v in zip(weights, x))
        result.append(value)
        print(i + 1, "权重", [round(w, 4) for w in weights], "读出", round(value, 4))
    return result


changed = original[:-1] + [replacement]
for causal in (True, False):
    print("因果遮挡" if causal else "无遮挡")
    before = self_attention(original, causal)
    after = self_attention(changed, causal)
    same = all(isclose(a, b) for a, b in zip(before[:-1], after[:-1]))
    print("末位之前的所有读出都不变：", same)
    if causal:
        assert same
