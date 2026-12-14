from math import exp, log, tanh, prod

tail = ["请"]
recurrent = 0.5
forget, write, read, candidate = 0.9, 0.2, 0.8, 0.5
a = log(3)/2
inputs = {"名额": 0, "已满": a, "充足": -a, "请": 0, "各位": 0, "读者": 0}
print("链式连乘", round(prod([0.5, 0.4, 0.8, 0.6, 0.5]), 4))

def run(prefix):
    h = 0.0
    states = []
    for word in prefix:
        h = tanh(inputs[word] + recurrent*h)
        states.append(round(h, 4))
    p = exp(h)/(exp(h)+exp(-h))
    print(" ".join(prefix), states, "候补概率", round(p, 4))
    return p

full = run(["名额", "已满"] + tail)
openings = run(["名额", "充足"] + tail)
print("候补概率差（已满减充足）", round(full - openings, 4))

if not all(0 <= gate <= 1 for gate in (forget, write, read)):
    raise ValueError("门值仅取 0 到 1")
memory = forget*0.5 + write*candidate
print("门控一步：记忆、读出", round(memory, 4), round(read*tanh(memory), 4))
for step in range(1, 4):
    memory = forget*memory  # 后三步令候选内容为 0
    print("停止写入后的步数", step, "记忆", round(memory, 5))
