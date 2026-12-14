from math import exp, log, isclose, isfinite
from random import Random

temperature, top_p, seed = 1.0, 0.75, 7
scores = {"开放": log(6), "闭馆": log(3), "延时": 0.0}
second = {"开放": [0.40, 0.35, 0.25],
          "闭馆": [0.90, 0.05, 0.05],
          "延时": [0.30, 0.60, 0.10]}
endings = ["。", "至", "半天"]


def distribution(t):
    if not (isfinite(t) and t > 0):
        raise ValueError("温度须为正的有限数")
    m = max(scores.values())
    weights = {w: exp((z - m) / t) for w, z in scores.items()}
    return {w: a / sum(weights.values()) for w, a in weights.items()}


def nucleus(probs, p):
    if not 0 < p <= 1:
        raise ValueError("top_p 应在 (0, 1] 内")
    kept = {}
    for word in sorted(probs, key=probs.get, reverse=True):
        kept[word] = probs[word]
        if sum(kept.values()) >= p:
            break
    return {w: a / sum(kept.values()) for w, a in kept.items()}


raw = distribution(temperature)
q = nucleus(raw, top_p)
print("调温后", {w: round(a, 4) for w, a in raw.items()})
print("截断后", {w: round(a, 4) for w, a in q.items()})
print("一次抽样", Random(seed).choices(list(q), weights=list(q.values()))[0])

base = distribution(1.0)
paths = {}
for first, row in second.items():
    assert len(row) == len(endings) and isclose(sum(row), 1) and min(row) >= 0
    for last, p in zip(endings, row):
        paths[first, last] = base[first] * p
assert isclose(sum(paths.values()), 1)
a = max(base, key=base.get)
greedy = (a, endings[second[a].index(max(second[a]))])
for label, pair in [("指定路径", ("开放", "。")), ("逐步贪心", greedy)]:
    print(label, "".join(pair), round(paths[pair], 4))
best_score = max(paths.values())
for pair, score in paths.items():
    if isclose(score, best_score, rel_tol=1e-12):
        print("两步最优", "".join(pair), round(score, 4))
