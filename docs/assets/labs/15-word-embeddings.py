from math import exp, log, sqrt

eta, target = 1.0, "小说"
a = log(2)
E = {"读者": (0, 1), "借阅": (1, 0), "小说": (2, 1), "归还": (1, 1)}
U = {"读者": (0, 0), "借阅": (0, a), "小说": (a, 0), "归还": (-a, 0)}

def dot(x, y):
    return sum(i*j for i, j in zip(x, y))

def cosine(x, y):
    norm = sqrt(dot(x, x)*dot(y, y))
    return dot(x, y)/norm if norm else None

def predict(h, table):
    scores = {w: dot(h, u) for w, u in table.items()}
    m = max(scores.values())  # 同减最大值，避免指数溢出
    weights = {w: exp(s-m) for w, s in scores.items()}
    return {w: z/sum(weights.values()) for w, z in weights.items()}

def show(label, p):
    print(label, {w: round(v, 4) for w, v in p.items()})

h = E["借阅"]
context = [(x+y)/2 for x, y in zip(E["读者"], E["小说"])]
p = predict(h, U)
show("Skip-gram", p)
show("CBOW", predict(context, U))
updated = {}
for w, row in U.items():
    delta = eta * (int(w == target) - p[w])
    updated[w] = [u + delta*x for u, x in zip(row, h)]
after = predict(h, updated)
show("更新后的 Skip-gram", after)
print("目标损失（前/后）", round(-log(p[target]), 4), round(-log(after[target]), 4))
print("输入表余弦：借阅与归还", cosine(E["借阅"], E["归还"]))
